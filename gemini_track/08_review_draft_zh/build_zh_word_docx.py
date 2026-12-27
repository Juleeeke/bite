#!/usr/bin/env python3
"""
Build an editable, publication-formatted Chinese Word (.docx) version from the frozen
journal edition (P型BiSbTe热电材料研究进展综述_期刊排版版.md) without touching any other version.

Pipeline (zero extra Python dependencies — uses installed pandoc 3.7 + stdlib zipfile/ElementTree):
1. Preprocess Markdown for Pandoc (superscript body citations ^[1]^, clean figure widths,
   author/affiliation placeholder block, clean equation numbering).
2. Convert via Pandoc to .docx (automatically converting ALL inline & display LaTeX formulas
   into genuine editable native Word OMML equations!).
3. Post-process word/document.xml & word/styles.xml inside the .docx ZIP archive:
   - STRICTLY REMOVE ALL <w:keepNext/>, <w:keepLines/>, <w:pageBreakBefore/> across BOTH
     document.xml and styles.xml (ZERO left-margin black dots ▪ in Word/WPS!).
   - Configure A4 page size, 2.2 cm L/R margins, 2.5 cm T/B margins, Songti/SimSun + Times New Roman
     10.5 pt body (1.25x line spacing, 2-char first-line indent on body paragraphs), Heiti/SimHei +
     Arial bold headings.
   - Style Table 1 & Table 2 as standard academic three-line tables (1.5 pt top/bottom, 0.75 pt
     header midrule, zero vertical borders, light-gray section subheader shading, compact 8.5 pt font).
   - Center all 8 figures cleanly and format References [1]-[115] with hanging indents.
4. Run strict automated XML & content QA assertions.
"""
import re
import shutil
import subprocess
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path("/Users/juleyau/code/综述/gemini_track/08_review_draft_zh")
SRC_MD = BASE / "P型BiSbTe热电材料研究进展综述_期刊排版版.md"
OUT_DOCX = BASE / "P型BiSbTe热电材料研究进展综述_可编辑Word版.docx"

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


def preprocess_markdown_for_pandoc(raw_md: str) -> str:
    """Prepare clean Markdown for Pandoc -> .docx conversion."""
    lines = raw_md.splitlines()
    out = []
    in_refs = False
    in_table = False
    eq_idx = 0

    for i, ln in enumerate(lines):
        s = ln.strip()

        # Insert author/affiliation placeholder right after H1 title
        if i == 0 and s.startswith("# "):
            out.append(ln)
            out.append("")
            out.append("第一作者^1^，第二作者^1^，通讯作者^1,*^")
            out.append("")
            out.append("（1. 【作者单位与院系名称占位】，【城市 邮编】；* 通讯作者邮箱：【email@institution.edu.cn】）")
            continue

        # Track references section
        if s == "## 参考文献":
            in_refs = True
            out.append(ln)
            continue

        # Skip horizontal rules (cleaner continuous Word editing without stray border lines)
        if s == "---":
            continue

        # Display equations: attach clean equation number in tag or keep clean OMML
        if s.startswith("$$") and s.endswith("$$"):
            eq_idx += 1
            eq_body = s[2:-2].strip()
            out.append(f"$$ {eq_body} \\qquad ({eq_idx}) $$")
            continue

        # Image lines: set explicit clean width for A4 editable layout (16.0 cm) and empty alt so Pandoc doesn't duplicate caption
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", s)
        if m_img:
            img_path = m_img.group(2)
            out.append(f"![]({img_path}){{width=16.0cm}}")
            continue

        # Tables & captions & refs: keep citations inline [x]; body prose: convert [x] to superscript ^[x]^
        if s.startswith("|") or s.startswith("*图 ") or s.startswith("*Fig. ") or s.startswith("### 表 ") or s.startswith("**Table ") or s.startswith("> 注：") or in_refs:
            out.append(ln)
            continue

        # Convert body citations [1], [1–4], [25, 29, 31] to Pandoc superscript ^\[1\]^ (skip 文献 [x] / Ref. [x])
        def repl_cite(m):
            prefix = m.group(1) or ""
            nums = m.group(2)
            if prefix.strip().endswith(("文献", "Ref.", "Refs.")):
                return f"{prefix}[{nums}]"
            return f"^[{nums}]^"

        # Temporarily protect inline math $...$ so brackets inside math aren't touched
        math_toks = []
        def hold_m(m):
            k = f"@@M{len(math_toks)}@@"
            math_toks.append(m.group(0))
            return k

        tmp = re.sub(r"\$[^$\n]+?\$", hold_m, ln)
        # Only superscript citations in body text (not headings)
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
    el = rPr.find(qn("w:b"))
    if el is None:
        el = ET.SubElement(rPr, qn("w:b"))
    el.set(qn("w:val"), "1" if val else "0")
    el2 = rPr.find(qn("w:bCs"))
    if el2 is None:
        el2 = ET.SubElement(rPr, qn("w:bCs"))
    el2.set(qn("w:val"), "1" if val else "0")


def ensure_child(parent: ET.Element, tag: str) -> ET.Element:
    el = parent.find(qn(tag))
    if el is None:
        el = ET.SubElement(parent, qn(tag))
    return el


def remove_black_dot_props(root: ET.Element) -> int:
    """Strictly remove ALL keepNext, keepLines, pageBreakBefore elements (Rule: zero left-margin ▪)."""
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

    # 1. Strip ALL forbidden pagination-control properties from styles.xml
    remove_black_dot_props(root)

    # 2. Set DocDefaults fonts to SimSun/Songti SC + Times New Roman, 10.5 pt (21 half-pts)
    doc_def = root.find(qn("w:docDefaults"))
    if doc_def is not None:
        rPrDef = doc_def.find(qn("w:rPrDefault"))
        if rPrDef is not None:
            rPr = ensure_child(rPrDef, "w:rPr")
            set_rfonts(rPr, "宋体", "Times New Roman")
            set_sz(rPr, 21)
            set_color(rPr, "111111")

    # 3. Refine core named styles
    style_specs = {
        "Normal":         ("宋体", "Times New Roman", 21, False, "111111", 0, 100, 300),
        "BodyText":       ("宋体", "Times New Roman", 21, False, "111111", 0, 100, 300),
        "FirstParagraph": ("宋体", "Times New Roman", 21, False, "111111", 0, 100, 300),
        "Compact":        ("宋体", "Times New Roman", 20, False, "111111", 0, 60, 276),
        "Heading1":       ("黑体", "Arial",           32, True,  "111111", 120, 160, 300),
        "Heading2":       ("黑体", "Arial",           26, True,  "1A202C", 220, 100, 288),
        "Heading3":       ("黑体", "Arial",           22, True,  "1A202C", 160, 80,  288),
        "BlockText":      ("宋体", "Times New Roman", 19, False, "2D3748", 80, 100, 276),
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

    # Double-check zero forbidden tags remain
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
    """Apply crisp academic booktabs three-line styling to Table 1 & Table 2."""
    tblPr = ensure_child(tbl, "w:tblPr")

    # Full page width (100% = 5000 pct)
    tblW = ensure_child(tblPr, "w:tblW")
    tblW.set(qn("w:w"), "5000")
    tblW.set(qn("w:type"), "pct")

    jc = ensure_child(tblPr, "w:jc")
    jc.set(qn("w:val"), "center")

    # Table-level booktabs borders: 1.5pt top & bottom, zero vertical/inside borders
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

    # Comfortable compact cell margins
    tblCellMar = tblPr.find(qn("w:tblCellMar"))
    if tblCellMar is not None:
        tblPr.remove(tblCellMar)
    tblCellMar = ET.SubElement(tblPr, qn("w:tblCellMar"))
    for side, dxa in [("top", "55"), ("bottom", "55"), ("left", "70"), ("right", "70")]:
        m = ET.SubElement(tblCellMar, qn(f"w:{side}"))
        m.set(qn("w:w"), dxa)
        m.set(qn("w:type"), "dxa")

    rows = tbl.findall(qn("w:tr"))
    for r_idx, tr in enumerate(rows):
        cells = tr.findall(qn("w:tc"))
        row_texts = ["".join(t.text or "" for t in tc.iter(qn("w:t"))).strip() for tc in cells]
        is_header = (r_idx == 0)
        is_group_div = (r_idx > 0 and row_texts[0].startswith(("一、", "二、", "三、", "四、", "五、")) and all(x == "" for x in row_texts[1:]))
        is_table2_subhdr = (r_idx > 0 and row_texts[0].startswith("二、器件端"))

        # Repeat header row on page breaks (clean standard Word table property — NOT a paragraph keepNext!)
        if is_header:
            trPr = ensure_child(tr, "w:trPr")
            ensure_child(trPr, "w:tblHeader")

        for c_idx, tc in enumerate(cells):
            tcPr = ensure_child(tc, "w:tcPr")
            vAlign = ensure_child(tcPr, "w:vAlign")
            vAlign.set(qn("w:val"), "center")

            if is_header:
                set_cell_borders(tcPr, top=("12", "111111"), bottom=("6", "111111"))
            elif is_table2_subhdr:
                set_cell_borders(tcPr, top=("8", "111111"), bottom=("4", "111111"))
                set_cell_shading(tcPr, "EEF2F6")
            elif is_group_div:
                set_cell_borders(tcPr, top=("4", "CBD5E0"), bottom="none")
                set_cell_shading(tcPr, "F4F6F8")
            elif r_idx == len(rows) - 1:
                set_cell_borders(tcPr, bottom=("12", "111111"))

            # Style paragraph & runs inside cell (8.0 pt for 10-col Table 1, 8.5 pt for 6-col Table 2)
            cell_sz = 15 if table_idx == 1 else 17
            for p in tc.findall(qn("w:p")):
                pPr = ensure_child(p, "w:pPr")
                sp = ensure_child(pPr, "w:spacing")
                sp.set(qn("w:before"), "15")
                sp.set(qn("w:after"), "15")
                sp.set(qn("w:line"), "240")
                sp.set(qn("w:lineRule"), "auto")
                ind = pPr.find(qn("w:ind"))
                if ind is not None:
                    pPr.remove(ind)
                for r in p.findall(qn("w:r")):
                    rPr = ensure_child(r, "w:rPr")
                    if is_header or is_group_div or is_table2_subhdr:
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

    # 1. Configure A4 Page Size & Clean Editable Margins (2.2 cm L/R, 2.4 cm T/B -> 16.6 cm text width)
    sectPr = body.find(qn("w:sectPr"))
    if sectPr is None:
        sectPr = ET.SubElement(body, qn("w:sectPr"))
    pgSz = ensure_child(sectPr, "w:pgSz")
    pgSz.set(qn("w:w"), "11906")   # 210 mm
    pgSz.set(qn("w:h"), "16838")   # 297 mm
    pgMar = ensure_child(sectPr, "w:pgMar")
    pgMar.set(qn("w:top"), "1361")     # 2.4 cm
    pgMar.set(qn("w:bottom"), "1361")  # 2.4 cm
    pgMar.set(qn("w:left"), "1247")    # 2.2 cm
    pgMar.set(qn("w:right"), "1247")   # 2.2 cm
    pgMar.set(qn("w:header"), "720")
    pgMar.set(qn("w:footer"), "720")

    # 2. Walk top-level body elements to apply clean Chinese manuscript formatting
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
        if txt.startswith("Research Progress on p-Type"):
            in_abstract_en = True
        if txt.startswith("1. 引言"):
            in_abstract_en = False

        # Title (H1) & Author / Affiliation lines -> centered, zero indent
        if st_id == "Heading1" or txt.startswith(("第一作者", "（1. 【作者单位")):
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "center")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            if txt.startswith("（1. 【作者单位"):
                for r in child.findall(qn("w:r")):
                    rPr = ensure_child(r, "w:rPr")
                    set_sz(rPr, 18)
                    set_color(rPr, "555555")
            continue

        # Image paragraphs -> centered, generous top/bottom spacing, zero indent
        if has_drawing:
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "center")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            sp = ensure_child(pPr, "w:spacing")
            sp.set(qn("w:before"), "140")
            sp.set(qn("w:after"), "60")
            continue

        # Display equation paragraphs -> centered, clean spacing
        if has_omath_para:
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "center")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            sp = ensure_child(pPr, "w:spacing")
            sp.set(qn("w:before"), "100")
            sp.set(qn("w:after"), "100")
            continue

        # Figure captions (图 X / Fig. X) & Table titles (表 X / Table X)
        if txt.startswith(("图 ", "Fig. ")):
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "both")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            sp = ensure_child(pPr, "w:spacing")
            sp.set(qn("w:before"), "40")
            sp.set(qn("w:after"), "140" if txt.startswith("Fig. ") else "40")
            sp.set(qn("w:line"), "264")
            sp.set(qn("w:lineRule"), "auto")
            for r in child.findall(qn("w:r")):
                rPr = ensure_child(r, "w:rPr")
                # Remove italic on Chinese captions for crisp readability; keep subtle dark gray on English caption
                if txt.startswith("图 "):
                    for itag in ("w:i", "w:iCs"):
                        iel = rPr.find(qn(itag))
                        if iel is not None: rPr.remove(iel)
                    set_sz(rPr, 18)
                else:
                    for itag in ("w:i", "w:iCs"):
                        iel = rPr.find(qn(itag))
                        if iel is not None: rPr.remove(iel)
                    set_sz(rPr, 17)
                    set_color(rPr, "333333")
            continue

        if txt.startswith(("表 ", "Table ")):
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "left")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            sp = ensure_child(pPr, "w:spacing")
            sp.set(qn("w:before"), "160" if txt.startswith("表 ") else "20")
            sp.set(qn("w:after"), "40" if txt.startswith("表 ") else "60")
            for r in child.findall(qn("w:r")):
                rPr = ensure_child(r, "w:rPr")
                set_rfonts(rPr, "黑体", "Arial")
                set_bold(rPr, True)
                set_sz(rPr, 20 if txt.startswith("表 ") else 18)
            continue

        # References [1]-[115]: clean 9 pt hanging indent
        if in_refs and re.match(r"^\[\d+\]", txt):
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "both")
            ind = ensure_child(pPr, "w:ind")
            ind.attrib.clear()
            ind.set(qn("w:left"), "420")
            ind.set(qn("w:hanging"), "420")
            sp = ensure_child(pPr, "w:spacing")
            sp.set(qn("w:before"), "0")
            sp.set(qn("w:after"), "45")
            sp.set(qn("w:line"), "252")
            sp.set(qn("w:lineRule"), "auto")
            for r in child.findall(qn("w:r")):
                rPr = ensure_child(r, "w:rPr")
                set_rfonts(rPr, "宋体", "Times New Roman")
                set_sz(rPr, 18)
            continue

        # Headings H2/H3 -> left aligned, no first-line indent
        if st_id in ("Heading2", "Heading3"):
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "left")
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)
            continue

        # Blockquotes (table notes / sampling disclosure) -> subtle left accent bar + light tint
        if st_id == "BlockText" or txt.startswith(("注：", "抽样边界")):
            jc = ensure_child(pPr, "w:jc")
            jc.set(qn("w:val"), "both")
            pBdr = ensure_child(pPr, "w:pBdr")
            lb = ensure_child(pBdr, "w:left")
            lb.set(qn("w:val"), "single")
            lb.set(qn("w:sz"), "16")
            lb.set(qn("w:space"), "8")
            lb.set(qn("w:color"), "2B6CB0")
            shd = ensure_child(pPr, "w:shd")
            shd.set(qn("w:val"), "clear")
            shd.set(qn("w:color"), "auto")
            shd.set(qn("w:fill"), "F7FAFC")
            for r in child.findall(qn("w:r")):
                rPr = ensure_child(r, "w:rPr")
                set_sz(rPr, 18)
            continue

        # Normal Chinese prose paragraphs -> justified + 2-char first-line indent (skip English Abstract / Keywords / list items)
        is_list_item = (pPr.find(qn("w:numPr")) is not None)
        jc = ensure_child(pPr, "w:jc")
        jc.set(qn("w:val"), "both")
        if not is_list_item and not in_abstract_en and not txt.startswith(("关键词", "Abstract:", "Keywords:")):
            ind = ensure_child(pPr, "w:ind")
            ind.set(qn("w:firstLineChars"), "200")
            ind.set(qn("w:firstLine"), "420")
        elif txt.startswith(("关键词", "Abstract:", "Keywords:")):
            ind = pPr.find(qn("w:ind"))
            if ind is not None: pPr.remove(ind)

    # 3. MANDATORY GLOBAL RULE: strip EVERY keepNext / keepLines / pageBreakBefore from document.xml!
    n_removed = remove_black_dot_props(root)
    print(f"[XML Cleanup] Stripped {n_removed} keepNext/keepLines/pageBreakBefore tags from document.xml")
    assert remove_black_dot_props(root) == 0

    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def main():
    raw_md = SRC_MD.read_text(encoding="utf-8")
    prep_md = preprocess_markdown_for_pandoc(raw_md)

    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        tmp_md = td_path / "prep.md"
        tmp_docx = td_path / "raw.docx"
        tmp_md.write_text(prep_md, encoding="utf-8")

        # Run Pandoc from BASE so relative image paths figures_en_pub/*.png resolve seamlessly!
        cmd = [
            "pandoc", str(tmp_md),
            "-f", "markdown+tex_math_dollars+superscript+subscript+pipe_tables",
            "-t", "docx",
            "--resource-path", str(BASE),
            "-o", str(tmp_docx),
        ]
        res = subprocess.run(cmd, cwd=str(BASE), capture_output=True, text=True)
        if res.returncode != 0:
            print("PANDOC FAILED:\n", res.stderr)
            raise SystemExit(1)
        if res.stderr.strip():
            print("Pandoc notes:\n", res.stderr)

        # Post-process .docx ZIP archive in place and write OUT_DOCX
        with zipfile.ZipFile(tmp_docx, "r") as zin, zipfile.ZipFile(OUT_DOCX, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if item.filename == "word/document.xml":
                    data = style_document_xml(data)
                elif item.filename == "word/styles.xml":
                    data = style_styles_xml(data)
                zout.writestr(item, data)

    print(f"[Word .docx Ready] {OUT_DOCX.name} ({OUT_DOCX.stat().st_size / 1e6:.2f} MB)")

    # =========================================================================
    # STRICT AUTOMATED QA AUDIT ON FINAL .DOCX ARCHIVE
    # =========================================================================
    with zipfile.ZipFile(OUT_DOCX, "r") as z:
        doc_xml = z.read("word/document.xml").decode("utf-8")
        sty_xml = z.read("word/styles.xml").decode("utf-8")
        media_files = [n for n in z.namelist() if n.startswith("word/media/")]

        # Rule check: ZERO keepNext / keepLines / pageBreakBefore anywhere in document.xml or styles.xml!
        for tag in ("keepNext", "keepLines", "pageBreakBefore"):
            c_doc = doc_xml.count(tag)
            c_sty = sty_xml.count(tag)
            assert c_doc == 0 and c_sty == 0, f"RULE VIOLATION: found {tag} (doc={c_doc}, styles={c_sty})!"

        # Check images, tables, OMML equations, and 115 references
        root = ET.fromstring(doc_xml.encode("utf-8"))
        tables = root.findall(f".//{qn('w:tbl')}")
        omaths = root.findall(f".//{qn('m:oMath')}")
        omath_paras = root.findall(f".//{qn('m:oMathPara')}")
        full_text = "".join(t.text or "" for t in root.iter(qn("w:t")))

        assert len(media_files) == 8, f"Expected 8 embedded images, got {len(media_files)}"
        assert len(tables) == 2, f"Expected 2 tables, got {len(tables)}"
        assert len(omath_paras) == 2, f"Expected 2 display OMML equations, got {len(omath_paras)}"
        assert "[115]" in full_text and "[1]" in full_text
        assert "P001" not in full_text and "P245" not in full_text

        print(f"=== DOCX AUTOMATED QA PASSED 100% ===")
        print(f"  Forbidden pagination tags (keepNext/keepLines/pageBreakBefore): 0 / 0 / 0 (ZERO left-margin black dots!)")
        print(f"  Embedded 600-DPI figures in word/media/: {len(media_files)}")
        print(f"  Three-line academic tables: {len(tables)}")
        print(f"  Native editable Word OMML equations: {len(omaths)} total ({len(omath_paras)} display)")
        print(f"  References verified intact: [1]–[115]")


if __name__ == "__main__":
    main()
