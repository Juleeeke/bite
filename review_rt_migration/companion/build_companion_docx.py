#!/usr/bin/env python3
"""
Compile the complete Chinese deep-reading review manuscript
`companion/BST_RT_Migration_Review_ZH.md` into a supervisor-ready editable Word
document `companion/BST_RT_Migration_Review_ZH.docx` using Pandoc + OOXML styling.

Hard guarantees:
- Refined mixed Chinese/English typography:
  - Body: Source Han Serif SC (East Asian) + Times New Roman (Latin), 10.5 pt, 1.25x line spacing, A4 20 mm margins.
  - Headings: Source Han Sans SC (East Asian) + Arial (Latin), deep ocean navy (#0F2C45 / #1B4F72 / #2C3E50).
  - Booktabs tables with light navy header shading (#EDF2F7), subtle striping (#F8FAFC), 8.5 pt sans-serif text.
  - All 10 figures embedded crisply, centered, clamped to <=168 mm preserving aspect ratio, native Word OMML equations.
- ZERO TOLERANCE GLOBAL WORD RULE:
  - NEVER sets keep_with_next / keep_together / page_break_before.
  - Explicitly strips ALL <w:keepNext/>, <w:keepLines/>, and <w:pageBreakBefore/> from EVERY XML file
    in the final .docx zip archive, followed by an automated zero-leak assertion.
"""
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

RT = Path('/Users/juleyau/code/综述/review_rt_migration')
COMP_DIR = RT / 'companion'
FIG_DIR = RT / 'figures'
PANDOC = '/opt/homebrew/bin/pandoc'

W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
WP_NS = 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
R_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
M_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/math'
A_NS = 'http://schemas.openxmlformats.org/drawingml/2006/main'

FORBIDDEN_TAGS = {
    f'{{{W_NS}}}keepNext',
    f'{{{W_NS}}}keepLines',
    f'{{{W_NS}}}pageBreakBefore',
}

BODY_EA = 'Source Han Serif SC'
BODY_LATIN = 'Times New Roman'
HEAD_EA = 'Source Han Sans SC'
HEAD_LATIN = 'Arial'


def qn(tag: str) -> str:
    return f'{{{W_NS}}}{tag}'


def run(cmd, cwd=None):
    res = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if res.returncode != 0:
        print('COMMAND FAILED:', ' '.join(str(c) for c in cmd))
        print('STDOUT:', res.stdout[:1500])
        print('STDERR:', res.stderr[:2500])
        raise RuntimeError(f'Command failed with exit code {res.returncode}')
    return res


def strip_forbidden_pagination_tags(root_el) -> int:
    """Recursively remove EVERY <w:keepNext/>, <w:keepLines/>, <w:pageBreakBefore/> element."""
    removed = 0
    for parent in root_el.iter():
        to_rm = [child for child in list(parent) if child.tag in FORBIDDEN_TAGS]
        for child in to_rm:
            parent.remove(child)
            removed += 1
    return removed


def set_rpr_font(el_rpr, latin_font: str, ea_font: str, sz_halfpt=None, color_hex=None, bold=None):
    rf = el_rpr.find(qn('rFonts'))
    if rf is None:
        rf = ET.SubElement(el_rpr, qn('rFonts'))
    rf.set(qn('ascii'), latin_font)
    rf.set(qn('hAnsi'), latin_font)
    rf.set(qn('cs'), latin_font)
    rf.set(qn('eastAsia'), ea_font)
    # Remove theme attributes that override explicit font choices in Word
    for theme_attr in ('asciiTheme', 'hAnsiTheme', 'cstheme', 'eastAsiaTheme'):
        if qn(theme_attr) in rf.attrib:
            del rf.attrib[qn(theme_attr)]

    if sz_halfpt is not None:
        for stag in ('sz', 'szCs'):
            el = el_rpr.find(qn(stag))
            if el is None:
                el = ET.SubElement(el_rpr, qn(stag))
            el.set(qn('val'), str(sz_halfpt))
    if color_hex is not None:
        col = el_rpr.find(qn('color'))
        if col is None:
            col = ET.SubElement(el_rpr, qn('color'))
        col.set(qn('val'), color_hex)
        if qn('themeColor') in col.attrib:
            del col.attrib[qn('themeColor')]
    if bold is True and el_rpr.find(qn('b')) is None:
        ET.SubElement(el_rpr, qn('b'))
        if el_rpr.find(qn('bCs')) is None:
            ET.SubElement(el_rpr, qn('bCs'))


def get_para_text(p_el) -> str:
    return ''.join(t.text or '' for t in p_el.iter(qn('t'))).strip()


def style_docx_xml(docx_path: Path):
    tmp_out = docx_path.with_suffix('.styled.docx')
    total_removed = 0
    embedded_drawings = 0
    styled_tables = 0

    with zipfile.ZipFile(docx_path, 'r') as zin, zipfile.ZipFile(tmp_out, 'w', zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.endswith('.xml'):
                for prefix, uri in [
                    ('w', W_NS), ('r', R_NS), ('wp', WP_NS), ('m', M_NS),
                    ('a', A_NS),
                    ('pic', 'http://schemas.openxmlformats.org/drawingml/2006/picture'),
                    ('w14', 'http://schemas.microsoft.com/office/word/2010/wordml'),
                    ('mc', 'http://schemas.openxmlformats.org/markup-compatibility/2006'),
                ]:
                    ET.register_namespace(prefix, uri)

                root = ET.fromstring(data)
                total_removed += strip_forbidden_pagination_tags(root)

                if item.filename == 'word/styles.xml':
                    # Set docDefaults so every unstyled run inherits refined Chinese + Latin serif fonts
                    doc_def = root.find(qn('docDefaults'))
                    if doc_def is None:
                        doc_def = ET.Element(qn('docDefaults'))
                        root.insert(0, doc_def)
                    rpr_def = doc_def.find(qn('rPrDefault'))
                    if rpr_def is None:
                        rpr_def = ET.SubElement(doc_def, qn('rPrDefault'))
                    def_rpr = rpr_def.find(qn('rPr'))
                    if def_rpr is None:
                        def_rpr = ET.SubElement(rpr_def, qn('rPr'))
                    set_rpr_font(def_rpr, BODY_LATIN, BODY_EA, sz_halfpt=21, color_hex='1A202C')

                    for st in root.findall(qn('style')):
                        sid = st.attrib.get(qn('styleId'), '')
                        rPr = st.find(qn('rPr'))
                        if rPr is None:
                            rPr = ET.SubElement(st, qn('rPr'))
                        pPr = st.find(qn('pPr'))
                        if pPr is None:
                            pPr = ET.SubElement(st, qn('pPr'))

                        if sid in ('Normal', 'BodyText', 'FirstParagraph', 'Compact', 'BlockText'):
                            set_rpr_font(rPr, BODY_LATIN, BODY_EA, sz_halfpt=21, color_hex='1A202C')  # 10.5 pt
                            sp = pPr.find(qn('spacing'))
                            if sp is None:
                                sp = ET.SubElement(pPr, qn('spacing'))
                            sp.set(qn('after'), '100')
                            sp.set(qn('line'), '300')  # 1.25x line spacing (240 * 1.25)
                            sp.set(qn('lineRule'), 'auto')
                        elif sid in ('Heading1', 'Title'):
                            set_rpr_font(rPr, HEAD_LATIN, HEAD_EA, sz_halfpt=32, color_hex='0F2C45', bold=True)  # 16 pt
                            sp = pPr.find(qn('spacing'))
                            if sp is None:
                                sp = ET.SubElement(pPr, qn('spacing'))
                            sp.set(qn('before'), '120')
                            sp.set(qn('after'), '180')
                            sp.set(qn('line'), '288')
                            sp.set(qn('lineRule'), 'auto')
                            pBdr = pPr.find(qn('pBdr'))
                            if pBdr is None:
                                pBdr = ET.SubElement(pPr, qn('pBdr'))
                            bt = pBdr.find(qn('bottom'))
                            if bt is None:
                                bt = ET.SubElement(pBdr, qn('bottom'))
                            bt.set(qn('val'), 'single')
                            bt.set(qn('sz'), '12')
                            bt.set(qn('space'), '6')
                            bt.set(qn('color'), '1B4F72')
                        elif sid == 'Heading2':
                            set_rpr_font(rPr, HEAD_LATIN, HEAD_EA, sz_halfpt=26, color_hex='1B4F72', bold=True)  # 13 pt
                            sp = pPr.find(qn('spacing'))
                            if sp is None:
                                sp = ET.SubElement(pPr, qn('spacing'))
                            sp.set(qn('before'), '260')
                            sp.set(qn('after'), '110')
                            sp.set(qn('line'), '276')
                            sp.set(qn('lineRule'), 'auto')
                            pBdr = pPr.find(qn('pBdr'))
                            if pBdr is None:
                                pBdr = ET.SubElement(pPr, qn('pBdr'))
                            bt = pBdr.find(qn('bottom'))
                            if bt is None:
                                bt = ET.SubElement(pBdr, qn('bottom'))
                            bt.set(qn('val'), 'single')
                            bt.set(qn('sz'), '6')
                            bt.set(qn('space'), '4')
                            bt.set(qn('color'), 'D0D7DE')
                        elif sid == 'Heading3':
                            set_rpr_font(rPr, HEAD_LATIN, HEAD_EA, sz_halfpt=22, color_hex='2C3E50', bold=True)  # 11 pt
                            sp = pPr.find(qn('spacing'))
                            if sp is None:
                                sp = ET.SubElement(pPr, qn('spacing'))
                            sp.set(qn('before'), '200')
                            sp.set(qn('after'), '80')
                            sp.set(qn('line'), '276')
                            sp.set(qn('lineRule'), 'auto')
                        elif sid in ('ImageCaption', 'Caption'):
                            set_rpr_font(rPr, HEAD_LATIN, HEAD_EA, sz_halfpt=18, color_hex='222222')

                elif item.filename == 'word/document.xml':
                    body = root.find(qn('body'))
                    if body is not None:
                        # 1. A4 page size with crisp 20 mm margins (1134 twips)
                        sectPr = body.find(qn('sectPr'))
                        if sectPr is None:
                            sectPr = ET.SubElement(body, qn('sectPr'))
                        pgSz = sectPr.find(qn('pgSz'))
                        if pgSz is None:
                            pgSz = ET.SubElement(sectPr, qn('pgSz'))
                        pgSz.set(qn('w'), '11906')
                        pgSz.set(qn('h'), '16838')
                        pgMar = sectPr.find(qn('pgMar'))
                        if pgMar is None:
                            pgMar = ET.SubElement(sectPr, qn('pgMar'))
                        for side in ('top', 'bottom', 'left', 'right'):
                            pgMar.set(qn(side), '1134')  # 20 mm -> 170 mm printable width

                        # 2. Style every table with clean booktabs borders + light navy header shading + 8.5 pt sans
                        for tbl in body.iter(qn('tbl')):
                            styled_tables += 1
                            tblPr = tbl.find(qn('tblPr'))
                            if tblPr is None:
                                tblPr = ET.Element(qn('tblPr'))
                                tbl.insert(0, tblPr)
                            tblW = tblPr.find(qn('tblW'))
                            if tblW is None:
                                tblW = ET.SubElement(tblPr, qn('tblW'))
                            tblW.set(qn('w'), '5000')
                            tblW.set(qn('type'), 'pct')

                            old_bdr = tblPr.find(qn('tblBorders'))
                            if old_bdr is not None:
                                tblPr.remove(old_bdr)
                            bdr = ET.SubElement(tblPr, qn('tblBorders'))
                            for edge, sz, col, val in [
                                ('top', '10', '1B4F72', 'single'),
                                ('bottom', '10', '1B4F72', 'single'),
                                ('insideH', '4', 'D5DCE4', 'single'),
                                ('left', '0', 'auto', 'none'),
                                ('right', '0', 'auto', 'none'),
                                ('insideV', '0', 'auto', 'none'),
                            ]:
                                e = ET.SubElement(bdr, qn(edge))
                                e.set(qn('val'), val)
                                e.set(qn('sz'), sz)
                                e.set(qn('space'), '0')
                                e.set(qn('color'), col)

                            old_cm = tblPr.find(qn('tblCellMar'))
                            if old_cm is not None:
                                tblPr.remove(old_cm)
                            cm = ET.SubElement(tblPr, qn('tblCellMar'))
                            for side, wv in [('top', '65'), ('bottom', '65'), ('left', '85'), ('right', '85')]:
                                ce = ET.SubElement(cm, qn(side))
                                ce.set(qn('w'), wv)
                                ce.set(qn('type'), 'dxa')

                            rows = tbl.findall(qn('tr'))
                            for r_idx, tr in enumerate(rows):
                                for tc in tr.findall(qn('tc')):
                                    tcPr = tc.find(qn('tcPr'))
                                    if tcPr is None:
                                        tcPr = ET.Element(qn('tcPr'))
                                        tc.insert(0, tcPr)
                                    vAlign = tcPr.find(qn('vAlign'))
                                    if vAlign is None:
                                        vAlign = ET.SubElement(tcPr, qn('vAlign'))
                                    vAlign.set(qn('val'), 'center')

                                    if r_idx == 0:
                                        shd = tcPr.find(qn('shd'))
                                        if shd is None:
                                            shd = ET.SubElement(tcPr, qn('shd'))
                                        shd.set(qn('val'), 'clear')
                                        shd.set(qn('color'), 'auto')
                                        shd.set(qn('fill'), 'EDF2F7')
                                        tcBdr = tcPr.find(qn('tcBorders'))
                                        if tcBdr is None:
                                            tcBdr = ET.SubElement(tcPr, qn('tcBorders'))
                                        bt = ET.SubElement(tcBdr, qn('bottom'))
                                        bt.set(qn('val'), 'single')
                                        bt.set(qn('sz'), '8')
                                        bt.set(qn('color'), '1B4F72')
                                    elif r_idx % 2 == 0:
                                        shd = tcPr.find(qn('shd'))
                                        if shd is None:
                                            shd = ET.SubElement(tcPr, qn('shd'))
                                        shd.set(qn('val'), 'clear')
                                        shd.set(qn('color'), 'auto')
                                        shd.set(qn('fill'), 'F8FAFC')

                                    for p in tc.findall(qn('p')):
                                        pPr = p.find(qn('pPr'))
                                        if pPr is None:
                                            pPr = ET.Element(qn('pPr'))
                                            p.insert(0, pPr)
                                        sp = pPr.find(qn('spacing'))
                                        if sp is None:
                                            sp = ET.SubElement(pPr, qn('spacing'))
                                        sp.set(qn('before'), '0')
                                        sp.set(qn('after'), '0')
                                        sp.set(qn('line'), '264')  # 1.1x inside compact cells
                                        sp.set(qn('lineRule'), 'auto')
                                        for r_el in p.findall(qn('r')):
                                            rPr = r_el.find(qn('rPr'))
                                            if rPr is None:
                                                rPr = ET.Element(qn('rPr'))
                                                r_el.insert(0, rPr)
                                            set_rpr_font(
                                                rPr,
                                                HEAD_LATIN,
                                                HEAD_EA,
                                                sz_halfpt=16,  # 8.0 pt crisp fit on A4 wide tables
                                                color_hex='0F2C45' if r_idx == 0 else '1F2933',
                                                bold=True if r_idx == 0 else None,
                                            )

                        # 3. Walk top-level paragraphs: center figures (<=168 mm), style captions & references
                        max_emu = 6048000  # 168 mm
                        in_references = False

                        for p in body.findall(qn('p')):
                            p_txt = get_para_text(p)
                            pPr = p.find(qn('pPr'))
                            pStyle = pPr.find(qn('pStyle')) if pPr is not None else None
                            style_val = pStyle.attrib.get(qn('val'), '') if pStyle is not None else ''

                            if style_val == 'Heading2' and p_txt == 'References':
                                in_references = True
                                continue

                            # Embedded drawings: center & clamp width <= 168 mm
                            drawings = list(p.iter(qn('drawing')))
                            if drawings:
                                embedded_drawings += len(drawings)
                                if pPr is None:
                                    pPr = ET.Element(qn('pPr'))
                                    p.insert(0, pPr)
                                jc = pPr.find(qn('jc'))
                                if jc is None:
                                    jc = ET.SubElement(pPr, qn('jc'))
                                jc.set(qn('val'), 'center')
                                sp = pPr.find(qn('spacing'))
                                if sp is None:
                                    sp = ET.SubElement(pPr, qn('spacing'))
                                sp.set(qn('before'), '120')
                                sp.set(qn('after'), '40')
                                for d in drawings:
                                    for ext in d.iter(f'{{{WP_NS}}}extent'):
                                        cx = int(ext.attrib.get('cx', '0'))
                                        cy = int(ext.attrib.get('cy', '0'))
                                        if cx > max_emu and cx > 0:
                                            scale = max_emu / cx
                                            new_cx = max_emu
                                            new_cy = int(cy * scale)
                                            ext.set('cx', str(new_cx))
                                            ext.set('cy', str(new_cy))
                                            for aext in d.iter(f'{{{A_NS}}}ext'):
                                                if int(aext.attrib.get('cx', '0')) == cx:
                                                    aext.set('cx', str(new_cx))
                                                    aext.set('cy', str(new_cy))
                                continue

                            # Table titles (**表 1.** .. **表 4.**)
                            if re.match(r'^表\s*\d+\.', p_txt):
                                if pPr is None:
                                    pPr = ET.Element(qn('pPr'))
                                    p.insert(0, pPr)
                                sp = pPr.find(qn('spacing'))
                                if sp is None:
                                    sp = ET.SubElement(pPr, qn('spacing'))
                                sp.set(qn('before'), '160')
                                sp.set(qn('after'), '60')
                                sp.set(qn('line'), '276')
                                sp.set(qn('lineRule'), 'auto')
                                for r_el in p.findall(qn('r')):
                                    rPr = r_el.find(qn('rPr'))
                                    if rPr is None:
                                        rPr = ET.Element(qn('rPr'))
                                        r_el.insert(0, rPr)
                                    set_rpr_font(rPr, HEAD_LATIN, HEAD_EA, sz_halfpt=18, color_hex='1B4F72', bold=True)
                                continue

                            # Figure captions (**图 1.** .. **图 10.**)
                            if re.match(r'^图\s*\d+\.', p_txt):
                                if pPr is None:
                                    pPr = ET.Element(qn('pPr'))
                                    p.insert(0, pPr)
                                sp = pPr.find(qn('spacing'))
                                if sp is None:
                                    sp = ET.SubElement(pPr, qn('spacing'))
                                sp.set(qn('before'), '40')
                                sp.set(qn('after'), '160')
                                sp.set(qn('line'), '276')
                                sp.set(qn('lineRule'), 'auto')
                                for r_el in p.findall(qn('r')):
                                    rPr = r_el.find(qn('rPr'))
                                    if rPr is None:
                                        rPr = ET.Element(qn('rPr'))
                                        r_el.insert(0, rPr)
                                    set_rpr_font(rPr, HEAD_LATIN, HEAD_EA, sz_halfpt=18, color_hex='222222')
                                continue

                            # Compact References entries (8.5 pt, hanging indent)
                            if in_references and re.match(r'^\[\d+\]\s', p_txt):
                                if pPr is None:
                                    pPr = ET.Element(qn('pPr'))
                                    p.insert(0, pPr)
                                sp = pPr.find(qn('spacing'))
                                if sp is None:
                                    sp = ET.SubElement(pPr, qn('spacing'))
                                sp.set(qn('before'), '0')
                                sp.set(qn('after'), '50')
                                sp.set(qn('line'), '264')
                                sp.set(qn('lineRule'), 'auto')
                                ind = pPr.find(qn('ind'))
                                if ind is None:
                                    ind = ET.SubElement(pPr, qn('ind'))
                                ind.set(qn('left'), '360')
                                ind.set(qn('hanging'), '360')
                                for r_el in p.iter(qn('r')):
                                    rPr = r_el.find(qn('rPr'))
                                    if rPr is None:
                                        rPr = ET.Element(qn('rPr'))
                                        r_el.insert(0, rPr)
                                    set_rpr_font(rPr, BODY_LATIN, BODY_EA, sz_halfpt=17, color_hex='1F2933')

                # Final safety pass: strip any forbidden pagination tags unconditionally
                total_removed += strip_forbidden_pagination_tags(root)
                data = ET.tostring(root, encoding='utf-8', xml_declaration=True)
            zout.writestr(item, data)

    shutil.move(str(tmp_out), str(docx_path))

    # Strict post-write verification audit across EVERY XML file in the DOCX zip
    leaks = []
    omml_count = 0
    xml_files_checked = 0
    with zipfile.ZipFile(docx_path, 'r') as zchk:
        for name in zchk.namelist():
            if name.endswith('.xml'):
                xml_files_checked += 1
                txt = zchk.read(name).decode('utf-8', errors='ignore')
                for bad in ('keepNext', 'keepLines', 'pageBreakBefore'):
                    if bad in txt:
                        leaks.append((name, bad))
                if name == 'word/document.xml':
                    omml_count = txt.count('<m:oMath')
    if leaks:
        raise RuntimeError(f'DOCX BLACK-DOT RULE VIOLATION in {docx_path.name}: {leaks}')

    print(
        f'Built & verified DOCX: {docx_path}\n'
        f'  Size: {docx_path.stat().st_size / 1024:.1f} KB\n'
        f'  Embedded drawings: {embedded_drawings}, Styled tables: {styled_tables}, OMML math nodes: {omml_count}\n'
        f'  XML parts audited: {xml_files_checked}, Stripped pagination tags: {total_removed}\n'
        f'  Residual keepNext/keepLines/pageBreakBefore across ALL XML parts: 0 (PASS)'
    )


def build_zh_docx():
    md_path = COMP_DIR / 'BST_RT_Migration_Review_ZH.md'
    docx_out = COMP_DIR / 'BST_RT_Migration_Review_ZH.docx'

    raw_md = md_path.read_text(encoding='utf-8')
    # Strip alt text inside ![](...) and append trailing backslash so Pandoc doesn't emit a duplicate plain caption above **图 N.**
    clean_md = re.sub(
        r'!\[[^\]]*\]\((\.\./figures/[^\)]+\.png)\)',
        r'![](\1)\\',
        raw_md,
    )
    with tempfile.TemporaryDirectory() as td:
        tmp_md = Path(td) / 'input_zh.md'
        tmp_md.write_text(clean_md, encoding='utf-8')
        run([
            PANDOC,
            str(tmp_md),
            '-f', 'markdown+tex_math_dollars+pipe_tables+strikeout',
            '-t', 'docx',
            '--resource-path', f'{COMP_DIR}:{FIG_DIR}:{RT}',
            '-o', str(docx_out),
        ], cwd=COMP_DIR)
    style_docx_xml(docx_out)


if __name__ == '__main__':
    build_zh_docx()
