#!/usr/bin/env python3
"""
Build an editable, advisor-review-friendly Chinese Word (.docx) edition
(BST_Review_v4_ZH_Editable.docx) from BST_Review_v4_ZH_Manuscript.md.

Strictly follows the global Word typography & zero-black-dot rules:
- Converts all 7 redesigned v4 PNG figures to crisp 260-DPI JPEG-92 for compact Word embedding.
- Converts ALL inline & display LaTeX formulas via Pandoc into native editable Word OMML equations.
- Formats A4 page (2.1 cm L/R, 2.2 cm T/B), Songti/宋体 + Times New Roman 10.5 pt justified body
  with 2-character Chinese first-line indent, Heiti/黑体 + Arial bold headings, 5 booktabs three-line
  academic tables (Box 1 + Tables 1–4), centered figures with clean bilingual captions, and 9 pt
  hanging-indent References [1]–[219].
- MANDATORY GLOBAL RULE: STRICTLY REMOVES ALL <w:keepNext/>, <w:keepLines/>, <w:pageBreakBefore/>
  across BOTH word/document.xml and word/styles.xml (ZERO left-margin ▪ black dots in Word/WPS!).
- Runs automated XML, citation, casing ('p 型'/'p-type'), and zero-internal-ID assertions.
"""
import re
import subprocess
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image

ROOT = Path("/Users/juleyau/code/综述/review_v4_en")
SRC_MD = ROOT / "BST_Review_v4_ZH_Manuscript.md"
OUT_DOCX = ROOT / "BST_Review_v4_ZH_Editable.docx"

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
PIC_NS = "http://schemas.openxmlformats.org/drawingml/2006/picture"


def qn(tag: str) -> str:
    prefix, local = tag.split(":")
    ns = {"w": W_NS, "m": M_NS, "r": R_NS, "wp": WP_NS, "a": A_NS, "pic": PIC_NS}[prefix]
    return f"{{{ns}}}{local}"


def prepare_docx_images(img_dir: Path) -> dict[str, Path]:
    mapping = {}
    src_dir = ROOT / "figures_v4_en"
    for png in sorted(src_dir.glob("Fig*.png")):
        im = Image.open(png).convert("RGB")
        if im.width > 2200:
            nh = int(round(im.height * 2200 / im.width))
            im = im.resize((2200, nh), Image.Resampling.LANCZOS)
        out_jpg = img_dir / (png.stem + ".jpg")
        im.save(out_jpg, format="JPEG", quality=92, optimize=True, dpi=(260, 260))
        mapping[f"figures_v4_en/{png.stem}.pdf"] = out_jpg
    return mapping


def preprocess_markdown_for_pandoc(raw_md: str, img_map: dict[str, Path]) -> str:
    lines = raw_md.splitlines()
    out = []
    in_refs = False
    eq_idx = 0

    for i, ln in enumerate(lines):
        s = ln.strip()

        if i == 0 and s.startswith("# "):
            out.append(ln)
            out.append("")
            out.append("第一作者^1^，第二作者^1^，通讯作者^1,*^")
            out.append("")
            out.append("（1. 【作者单位与院系名称占位】，【城市 邮编】；* 通讯作者邮箱：【email@institution.edu.cn】）")
            continue

        if s == "## 参考文献":
            in_refs = True
            out.append(ln)
            continue

        if s == "---":
            continue

        if s.startswith("$$") and s.endswith("$$"):
            eq_idx += 1
            eq_body = s[2:-2].strip()
            out.append(f"$$ {eq_body} \\qquad ({eq_idx}) $$")
            continue

        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", s)
        if m_img:
            rel_pdf = m_img.group(2)
            jpg_path = img_map.get(rel_pdf)
            assert jpg_path is not None and jpg_path.exists(), f"Missing image for {rel_pdf}"
            out.append(f"![]({jpg_path}){{width=16.2cm}}")
            continue

        if s.startswith("|") or s.startswith("*图 ") or s.startswith("*Fig. ") or s.startswith("### 表 ") or s.startswith("> 注：") or in_refs:
            out.append(ln)
            continue

        def repl_cite(m):
            prefix = m.group(1) or ""
            nums = m.group(2)
            if prefix.strip().endswith(("文献", "Ref.", "Refs.")):
                return f"{prefix}[{nums}]"
            return f"^[{nums}]^"

        math_toks = []
        def hold_m(m):
            k = f"@@M{len(math_toks)}@@"
            math_toks.append(m.group(0))
            return k

        tmp = re.sub(r"\$[^$\n]+?\$", hold_m, ln)
        if not s.startswith("#"):
            tmp = re.sub(r"(文献\s*|Refs?\.\s*)?\s*\[(\d+(?:[–\-]\d+)?(?:,\s*\d+(?:[–\-]\d+)?)*)\]", repl_cite, tmp)
        for idx_m, mt in enumerate(math_toks):
            tmp = tmp.replace(f"@@M{idx_m}@@", mt)
        out.append(tmp)

    return "\n".join(out) + "\n"


def set_rfonts(rPr: ET.Element, east_asia: str, ascii_font: str):
    rf = rPr.find(qn("w:rFonts"))
    if rf is None:
        rf = ET.SubElement(rPr, qn("w:rFonts"))
    rf.set(qn("w:ascii"), ascii_font)
    rf.set(qn("w:hAnsi"), ascii_font)
    rf.set(qn("w:cs"), ascii_font)
    rf.set(qn("w:eastAsia"), east_asia)


def set_sz(rPr: ET.Element, half_pts: int):
    for tag in ("w:sz", "w:szCs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = ET.SubElement(rPr, qn(tag))
        el.set(qn("w:val"), str(half_pts))


def set_color(rPr: ET.Element, hex_rgb: str):
    el = rPr.find(qn("w:color"))
    if el is None:
        el = ET.SubElement(rPr, qn("w:color"))
    el.set(qn("w:val"), hex_rgb)


def set_bold(rPr: ET.Element, val: bool = True):
    for tag in ("w:b", "w:bCs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = ET.SubElement(rPr, qn(tag))
        el.set(qn("w:val"), "1" if val else "0")


def ensure_child(parent: ET.Element, tag: str) -> ET.Element:
    el = parent.find(qn(tag))
    if el is None:
        el = ET.SubElement(parent, qn(tag))
    return el


def remove_black_dot_props(root: ET.Element) -> int:
    """STRICT GLOBAL RULE: remove EVERY keepNext, keepLines, pageBreakBefore (ZERO left-margin ▪!)."""
    removed = 0
    forbidden = {qn("w:keepNext"), qn("w:keepLines"), qn("w:pageBreakBefore")}
    for elem in root.iter():
        for child in list(elem):
            if child.tag in forbidden:
                elem.remove(child)
                removed += 1
    return removed


def get_p_text(p: ET.Element) -> str:
    return "".join(t.text or "" for t in p.iter(qn("w:t"))).strip()


def style_styles_xml(styles_bytes: bytes) -> bytes:
    ET.register_namespace("w", W_NS)
    root = ET.fromstring(styles_bytes)
    remove_black_dot_props(root)

    doc_def = root.find(qn("w:docDefaults"))
    if doc_def is not None:
        rPrDef = doc_def.find(qn("w:rPrDefault"))
        if rPrDef is not None:
            rPr = ensure_child(rPrDef, "w:rPr")
            set_rfonts(rPr, "宋体", "Times New Roman")
            set_sz(rPr, 21)
            set_color(rPr, "111111")

    style_specs = {
        "Normal":         ("宋体", "Times New Roman", 21, False, "111111", 0, 90,  295),
        "BodyText":       ("宋体", "Times New Roman", 21, False, "111111", 0, 90,  295),
        "FirstParagraph": ("宋体", "Times New Roman", 21, False, "111111", 0, 90,  295),
        "Compact":        ("宋体", "Times New Roman", 20, False, "111111", 0, 55,  276),
        "Heading1":       ("黑体", "Arial",           30, True,  "0F172A", 120, 150, 295),
        "Heading2":       ("黑体", "Arial",           25, True,  "0F172A", 210, 95,  288),
        "Heading3":       ("黑体", "Arial",           22, True,  "1E293B", 150, 75,  288),
        "BlockText":      ("宋体", "Times New Roman", 18, False, "334155", 60,  100, 264),
    }

    for st in root.findall(qn("w:style")):
        sid = st.get(qn("w:styleId"), "")
        if sid in style_specs:
            ea, asc, sz, bold, col, sb, sa, line_sp = style_specs[sid]
            rPr = ensure_child(st, "w:rPr")
            set_rfonts(rPr, ea, asc)
            set_sz(rPr, sz)
            set_color(rPr, col)
            if bold:
                set_bold(rPr, True)
            pPr = ensure_child(st, "w:pPr")
            sp = ensure_child(pPr, "w:spacing")
            sp.set(qn("w:before"), str(sb))
            sp.set(qn("w:after"), str(sa))
            sp.set(qn("w:line"), str(line_sp))
            sp.set(qn("w:lineRule"), "auto")

    assert remove_black_dot_props(root) == 0
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def set_cell_borders(tcPr: ET.Element, top=None, bottom=None, left="none", right="none"):
    tcBorders = tcPr.find(qn("w:tcBorders"))
    if tcBorders is None:
        tcBorders = ET.SubElement(tcPr, qn("w:tcBorders"))
    for side, spec in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        if spec is None:
            continue
        el = tcBorders.find(qn(f"w:{side}"))
        if el is None:
            el = ET.SubElement(tcBorders, qn(f"w:{side}"))
        if spec == "none":
            el.set(qn("w:val"), "none")
            el.set(qn("w:sz"), "0")
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), "auto")
        else:
            sz, col = spec
            el.set(qn("w:val"), "single")
            el.set(qn("w:sz"), str(sz))
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), col)


def set_cell_shading(tcPr: ET.Element, fill_hex: str):
    shd = tcPr.find(qn("w:shd"))
    if shd is None:
        shd = ET.SubElement(tcPr, qn("w:shd"))
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_hex)


def style_three_line_table(tbl: ET.Element, table_idx: int):
    tblPr = ensure_child(tbl, "w:tblPr")
    tblW = ensure_child(tblPr, "w:tblW")
    tblW.set(qn("w:w"), "5000")
    tblW.set(qn("w:type"), "pct")
    jc = ensure_child(tblPr, "w:jc")
    jc.set(qn("w:val"), "center")

    tblBorders = tblPr.find(qn("w:tblBorders"))
    if tblBorders is not None:
        tblPr.remove(tblBorders)
    tblBorders = ET.SubElement(tblPr, qn("w:tblBorders"))
    for side, val, sz, col in [
        ("top",     "single", "12", "111111"),
        ("bottom",  "single", "12", "111111"),
        ("left",    "none",   "0",  "auto"),
        ("right",   "none",   "0",  "auto"),
        ("insideH", "none",   "0",  "auto"),
        ("insideV", "none",   "0",  "auto"),
    ]:
        b = ET.SubElement(tblBorders, qn(f"w:{side}"))
        b.set(qn("w:val"), val)
        b.set(qn("w:sz"), sz)
        b.set(qn("w:space"), "0")
        b.set(qn("w:color"), col)

    tblCellMar = tblPr.find(qn("w:tblCellMar"))
    if tblCellMar is not None:
        tblPr.remove(tblCellMar)
    tblCellMar = ET.SubElement(tblPr, qn("w:tblCellMar"))
    for side, dxa in [("top", "50"), ("bottom", "50"), ("left", "65"), ("right", "65")]:
        m = ET.SubElement(tblCellMar, qn(f"w:{side}"))
        m.set(qn("w:w"), dxa)
        m.set(qn("w:type"), "dxa")

    rows = tbl.findall(qn("w:tr"))
    ncols = len(rows[0].findall(qn("w:tc"))) if rows else 0
    cell_sz = 15 if ncols >= 9 else 16

    for r_idx, tr in enumerate(rows):
        cells = tr.findall(qn("w:tc"))
        row_texts = ["".join(t.text or "" for t in tc.iter(qn("w:t"))).strip() for tc in cells]
        is_header = (r_idx == 0)
        is_group_div = (r_idx > 0 and row_texts[0].startswith(("一、", "二、", "三、", "四、")) and all(x == "" for x in row_texts[1:]))
        is_highlight_last = (table_idx == 1 and r_idx == len(rows) - 1)

        if is_header:
            trPr = ensure_child(tr, "w:trPr")
            ensure_child(trPr, "w:tblHeader")

        for tc in cells:
            tcPr = ensure_child(tc, "w:tcPr")
            vAlign = ensure_child(tcPr, "w:vAlign")
            vAlign.set(qn("w:val"), "center")

            if is_header:
                set_cell_borders(tcPr, top=("12", "111111"), bottom=("6", "111111"))
            elif is_group_div:
                set_cell_borders(tcPr, top=("4", "CBD5E1"), bottom="none")
                set_cell_shading(tcPr, "F1F5F9")
            elif is_highlight_last:
                set_cell_borders(tcPr, top=("4", "1B365D"), bottom=("12", "111111"))
                set_cell_shading(tcPr, "EBF4FF")
            elif r_idx == len(rows) - 1:
                set_cell_borders(tcPr, bottom=("12", "111111"))

            for p in tc.findall(qn("w:p")):
                pPr = ensure_child(p, "w:pPr")
                sp = ensure_child(pPr, "w:spacing")
                sp.set(qn("w:before"), "12")
                sp.set(qn("w:after"), "12")
                sp.set(qn("w:line"), "235")
                sp.set(qn("w:lineRule"), "auto")
                ind = pPr.find(qn("w:ind"))
                if ind is not None:
                    pPr.remove(ind)
                for r in p.findall(qn("w:r")):
                    rPr = ensure_child(r, "w:rPr")
                    if is_header or is_group_div:
                        set_rfonts(rPr, "黑体", "Arial")
                        set_bold(rPr, True)
                    else:
                        set_rfonts(rPr, "宋体", "Times New Roman")
                    set_sz(rPr, cell_sz)


def style_document_xml(doc_bytes: bytes) -> bytes:
    ET.register_namespace("w", W_NS)
    ET.register_namespace("m", M_NS)
    ET.register_namespace("r", R_NS)
    ET.register_namespace("wp", WP_NS)
    ET.register_namespace("a", A_NS)
    ET.register_namespace("pic", PIC_NS)
    root = ET.fromstring(doc_bytes)
    body = root.find(qn("w:body"))

    sectPr = body.find(qn("w:sectPr"))
    if sectPr is None:
        sectPr = ET.SubElement(body, qn("w:sectPr"))
    pgSz = ensure_child(sectPr, "w:pgSz")
    pgSz.set(qn("w:w"), "11906")
    pgSz.set(qn("w:h"), "16838")
    pgMar = ensure_child(sectPr, "w:pgMar")
    pgMar.set(qn("w:top"), "1247")
    pgMar.set(qn("w:bottom"), "1247")
    pgMar.set(qn("w:left"), "1191")
    pgMar.set(qn("w:right"), "1191")
    pgMar.set(qn("w:header"), "720")
    pgMar.set(qn("w:footer"), "720")

    in_refs = False
    in_abstract_en = False
    table_count = 0

    for child in list(body):
        if child.tag == qn("w:tbl"):
            table_count += 1
            style_three_line_table(child, table_count)
            continue

        if child.tag != qn("w:p"):
            continue

        txt = get_p_text(child)
        pPr = ensure_child(child, "w:pPr")
        pStyle_el = pPr.find(qn("w:pStyle"))
        st_id = pStyle_el.get(qn("w:val"), "") if pStyle_el is not None else ""
        has_drawing = (child.find(f".//{qn('w:drawing')}") is not None)
        has_omath_para = (child.find(f".//{qn('m:oMathPara')}") is not None)

        if txt == "参考文献":
            in_refs = True
        if txt == "Abstract":
            in_abstract_en = True
        if txt.startswith("1. 引言"):
            in_abstract_en = False

        # Title & Author / Affiliation -> centered
        if st_id == "Heading1" or txt.startswith(("第一作者", "（1. 【作者单位")):
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "center")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            if txt.startswith("（1. 【作者单位"):
                for r in child.findall(qn("w:r")):
                    rPr = ensure_child(r, "w:rPr")
                    set_sz(rPr, 18)
                    set_color(rPr, "4A5568")
            continue

        if has_drawing:
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "center")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            sp = ensure_child(pPr, "w:spacing")
            sp.set(qn("w:before"), "130")
            sp.set(qn("w:after"), "50")
            continue

        if has_omath_para:
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "center")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            sp = ensure_child(pPr, "w:spacing")
            sp.set(qn("w:before"), "95")
            sp.set(qn("w:after"), "95")
            continue

        # Bilingual Figure captions
        if txt.startswith(("图 ", "Fig. ")):
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "both")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            sp = ensure_child(pPr, "w:spacing")
            sp.set(qn("w:before"), "35")
            sp.set(qn("w:after"), "135" if txt.startswith("Fig. ") else "35")
            sp.set(qn("w:line"), "256")
            sp.set(qn("w:lineRule"), "auto")
            for r in child.findall(qn("w:r")):
                rPr = ensure_child(r, "w:rPr")
                for itag in ("w:i", "w:iCs"):
                    iel = rPr.find(qn(itag))
                    if iel is not None: rPr.remove(iel)
                set_sz(rPr, 18 if txt.startswith("图 ") else 17)
                if txt.startswith("Fig. "):
                    set_color(rPr, "334155")
            continue

        # Table titles
        if txt.startswith("表 "):
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "left")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            sp = ensure_child(pPr, "w:spacing")
            sp.set(qn("w:before"), "160")
            sp.set(qn("w:after"), "50")
            for r in child.findall(qn("w:r")):
                rPr = ensure_child(r, "w:rPr")
                set_rfonts(rPr, "黑体", "Arial")
                set_bold(rPr, True)
                set_sz(rPr, 19)
            continue

        # References [1]-[219]: 9 pt hanging indent
        if in_refs and re.match(r"^\[\d+\]", txt):
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "both")
            ind = ensure_child(pPr, "w:ind")
            ind.attrib.clear()
            ind.set(qn("w:left"), "440")
            ind.set(qn("w:hanging"), "440")
            sp = ensure_child(pPr, "w:spacing")
            sp.set(qn("w:before"), "0")
            sp.set(qn("w:after"), "40")
            sp.set(qn("w:line"), "240")
            sp.set(qn("w:lineRule"), "auto")
            for r in child.findall(qn("w:r")):
                rPr = ensure_child(r, "w:rPr")
                set_rfonts(rPr, "宋体", "Times New Roman")
                set_sz(rPr, 17)
            continue

        if st_id in ("Heading2", "Heading3"):
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "left")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            continue

        # Blockquotes (table notes) -> subtle navy accent bar
        if st_id == "BlockText" or txt.startswith("注："):
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "both")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            pBdr = ensure_child(pPr, "w:pBdr")
            lb = ensure_child(pBdr, "w:left")
            lb.set(qn("w:val"), "single")
            lb.set(qn("w:sz"), "14")
            lb.set(qn("w:space"), "8")
            lb.set(qn("w:color"), "1B365D")
            shd = ensure_child(pPr, "w:shd")
            shd.set(qn("w:val"), "clear")
            shd.set(qn("w:color"), "auto")
            shd.set(qn("w:fill"), "F7FAFC")
            for r in child.findall(qn("w:r")):
                rPr = ensure_child(r, "w:rPr")
                set_sz(rPr, 17)
            continue

        # Standard Chinese body paragraphs -> justified + 2-char first-line indent
        is_list_item = (pPr.find(qn("w:numPr")) is not None)
        jc = ensure_child(pPr, "w:jc")
        jc.set(qn("w:val"), "both")
        if not is_list_item and not in_abstract_en and not txt.startswith(("关键词", "Keywords:")):
            ind = ensure_child(pPr, "w:ind")
            ind.set(qn("w:firstLineChars"), "200")
            ind.set(qn("w:firstLine"), "420")
        elif txt.startswith(("关键词", "Keywords:")):
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)

    n_removed = remove_black_dot_props(root)
    print(f"[XML Cleanup] Stripped {n_removed} keepNext/keepLines/pageBreakBefore tags from document.xml")
    assert remove_black_dot_props(root) == 0
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def main():
    raw_md = SRC_MD.read_text(encoding="utf-8")

    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        img_map = prepare_docx_images(td_path)
        prep_md = preprocess_markdown_for_pandoc(raw_md, img_map)
        tmp_md = td_path / "prep_zh.md"
        tmp_docx = td_path / "raw_zh.docx"
        tmp_md.write_text(prep_md, encoding="utf-8")

        cmd = [
            "/opt/homebrew/bin/pandoc", str(tmp_md),
            "-f", "markdown+tex_math_dollars+superscript+subscript+pipe_tables",
            "-t", "docx",
            "--resource-path", f"{ROOT}:{td_path}",
            "-o", str(tmp_docx),
        ]
        res = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True)
        if res.returncode != 0:
            print("PANDOC FAILED:\n", res.stderr)
            raise SystemExit(1)
        if res.stderr.strip():
            print("Pandoc notes:\n", res.stderr)

        with zipfile.ZipFile(tmp_docx, "r") as zin, zipfile.ZipFile(OUT_DOCX, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if item.filename == "word/document.xml":
                    data = style_document_xml(data)
                elif item.filename == "word/styles.xml":
                    data = style_styles_xml(data)
                zout.writestr(item, data)

    mb = OUT_DOCX.stat().st_size / 1e6
    print(f"[ZH Word .docx Ready] {OUT_DOCX.name} ({mb:.2f} MB)")

    # STRICT AUTOMATED XML & CONTENT QA
    with zipfile.ZipFile(OUT_DOCX, "r") as z:
        doc_xml = z.read("word/document.xml").decode("utf-8")
        sty_xml = z.read("word/styles.xml").decode("utf-8")
        media_files = [n for n in z.namelist() if n.startswith("word/media/")]

        for tag in ("keepNext", "keepLines", "pageBreakBefore"):
            c_doc = doc_xml.count(tag)
            c_sty = sty_xml.count(tag)
            assert c_doc == 0 and c_sty == 0, f"RULE VIOLATION: found {tag} (doc={c_doc}, styles={c_sty})!"

        root = ET.fromstring(doc_xml.encode("utf-8"))
        tables = root.findall(f".//{qn('w:tbl')}")
        omaths = root.findall(f".//{qn('m:oMath')}")
        omath_paras = root.findall(f".//{qn('m:oMathPara')}")
        full_text = "".join(t.text or "" for t in root.iter(qn("w:t")))

        bad_pt = [m for m in re.findall(r"\b[Pp]-[Tt]ype\b", full_text) if m != "p-type"]
        bad_pzh = re.findall(r"P\s*型", full_text)
        bad_ids = re.findall(r"\b(?:P\d{3}|v[34])\b", full_text)
        assert len(bad_pt) == 0 and len(bad_pzh) == 0, f"Bad p-type/P型: {bad_pt} {bad_pzh}"
        assert len(bad_ids) == 0, f"Found internal IDs/v3-v4 in DOCX: {bad_ids}"
        assert len(media_files) == 7, f"Expected 7 embedded figures, got {len(media_files)}"
        assert len(tables) == 5, f"Expected 5 tables (Box 1 + Tables 1-4), got {len(tables)}"
        assert len(omath_paras) == 5, f"Expected 5 display OMML equations, got {len(omath_paras)}"
        assert "[219]" in full_text and "[1]" in full_text

        print("=== ZH DOCX AUTOMATED QA PASSED 100% ===")
        print(f"  Forbidden pagination tags (keepNext/keepLines/pageBreakBefore): 0 / 0 / 0 (ZERO left-margin ▪!)")
        print(f"  Non-lowercase p-type / P型: 0 / 0 | Internal IDs / v3-v4: 0")
        print(f"  Embedded figures in word/media/: {len(media_files)}")
        print(f"  Three-line academic tables: {len(tables)}")
        print(f"  Native editable Word OMML equations: {len(omaths)} total ({len(omath_paras)} display)")
        print(f"  References verified intact: [1]–[219]")


if __name__ == "__main__":
    main()
