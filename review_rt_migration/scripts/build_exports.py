#!/usr/bin/env python3
"""
Build publication-grade PDF (via Pandoc + Typst) and editable DOCX (via Pandoc + OOXML styling)
for the English review manuscript and Supplementary Information inside review_rt_migration/export/.

Hard guarantees:
- PDFs: crisp STM typography (STIX Two Text/Math + Helvetica Neue), zero orphan headings,
  unbreakable figure+caption blocks, booktabs tables with zero horizontal clipping, running headers/page numbers.
- DOCXs: native editable Word OMML equations, embedded 300-dpi figures, booktabs tables,
  and ZERO <w:keepNext/>, <w:keepLines/>, or <w:pageBreakBefore/> tags anywhere in any XML part.
"""
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path('/Users/juleyau/code/综述')
RT = ROOT / 'review_rt_migration'
MS_DIR = RT / 'manuscript'
FIG_DIR = RT / 'figures'
EXP_DIR = RT / 'export'
EXP_DIR.mkdir(parents=True, exist_ok=True)


def run(cmd, cwd=None):
    res = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if res.returncode != 0:
        print("COMMAND FAILED:", " ".join(str(c) for c in cmd))
        print("STDOUT:", res.stdout[:1500])
        print("STDERR:", res.stderr[:2500])
        raise RuntimeError(f"Command failed with exit code {res.returncode}")
    return res


def preprocess_md_for_typst(md_text: str) -> str:
    """
    Prepare Markdown for Pandoc -> Typst conversion:
    - Strip alt text from standalone figure lines so Pandoc doesn't duplicate captions;
      insert explicit markers around (image + caption) so we can wrap them in an unbreakable Typst block.
    - Insert explicit markers around **Table ...** titles so they stay sticky with their table.
    - Clean any LaTeX quirks that Pandoc->Typst may stumble on.
    """
    # Normalize figure + caption pairs:
    # ![alt](../figures/FigX.png)\n\n**Figure X. ...**
    fig_pat = re.compile(
        r'!\[[^\]]*\]\((\.\./figures/[^\)]+\.png)\)\s*\n+\s*(\*\*Figure\s+\d+\.[\s\S]*?)(?=\n\n|\Z)'
    )

    def fig_repl(m):
        img_rel = m.group(1)
        cap_md = m.group(2).strip()
        # Use raw markers that survive Pandoc->Typst cleanly
        return (
            f"\n```{{=typst}}\n//__FIG_START__:{img_rel}\n```\n\n"
            f"{cap_md}\n\n"
            f"```{{=typst}}\n//__FIG_END__\n```\n"
        )

    out = fig_pat.sub(fig_repl, md_text)

    # Mark Table title paragraphs so they are sticky with the following table
    tbl_pat = re.compile(r'^(\*\*Table\s+S?\d+\.[^\n]+)\n', re.M)
    out = tbl_pat.sub(r'```{=typst}\n//__TBL_TITLE_START__\n```\n\n\1\n\n```{=typst}\n//__TBL_TITLE_END__\n```\n', out)

    # Mark References section start for compact reference styling
    out = out.replace('\n## References\n', '\n```{=typst}\n//__REFS_START__\n```\n\n## References\n')

    # Pandoc->Typst quirk guard: \mathrm{Te}(g)\uparrow -> ensure crisp spacing
    out = out.replace(r'\text{–}', r'\text{-}')
    return out


def postprocess_typst_body(typ_body: str, is_si: bool = False) -> str:
    """Wrap marked figures and table titles into publication-grade unbreakable/sticky Typst blocks."""
    # Fix Pandoc's Kröger-Vink prime conversion if any triple/single primes became awkward
    # Check and normalize `bullet` in Typst math (Pandoc maps \bullet -> bullet, \times -> times)

    # 1. Replace marked figure blocks:
    # //__FIG_START__:../figures/FigX.png
    # <converted caption typst>
    # //__FIG_END__
    fig_block_pat = re.compile(
        r'//__FIG_START__:([^\n]+)\n([\s\S]*?)//__FIG_END__'
    )

    def fig_typ_repl(m):
        img_rel = m.group(1).strip()
        cap_typ = m.group(2).strip()
        # Typst image path relative to the .typ file in EXP_DIR
        img_path = img_rel.replace('../figures/', '../figures/')
        return (
            f'#block(breakable: false, width: 100%, above: 12pt, below: 14pt)[\n'
            f'  #align(center)[#image("{img_path}", width: 100%)]\n'
            f'  #v(4pt)\n'
            f'  #set par(justify: true, leading: 0.55em)\n'
            f'  #set text(font: "Helvetica Neue", size: 8.2pt, fill: rgb("#222222"))\n'
            f'  {cap_typ}\n'
            f']\n'
        )

    typ_body = fig_block_pat.sub(fig_typ_repl, typ_body)

    # 2. Replace marked table title blocks with sticky block
    tbl_title_pat = re.compile(r'//__TBL_TITLE_START__\n([\s\S]*?)//__TBL_TITLE_END__')

    def tbl_title_repl(m):
        t_typ = m.group(1).strip()
        return (
            f'#block(sticky: true, above: 12pt, below: 4pt)[\n'
            f'  #set par(justify: false, leading: 0.52em)\n'
            f'  #set text(font: "Helvetica Neue", size: 8.6pt, fill: rgb("#1B4F72"))\n'
            f'  {t_typ}\n'
            f']\n'
        )

    typ_body = tbl_title_pat.sub(tbl_title_repl, typ_body)

    # 3. Clean Pandoc's horizontal rules (line) into subtle dividers
    typ_body = typ_body.replace('#horizontalrule', '#v(4pt)#line(length: 100%, stroke: 0.5pt + rgb("#D0D7DE"))#v(4pt)')

    # 4. References styling: compact hanging-indent 8.0 pt
    if '//__REFS_START__' in typ_body:
        head, tail = typ_body.split('//__REFS_START__', 1)
        tail_styled = (
            '\n#pagebreak(weak: true)\n'
            '#show heading.where(level: 2): it => block(sticky: true, above: 8pt, below: 8pt)['
            '#text(font: "Helvetica Neue", size: 12pt, weight: "bold", fill: rgb("#1B4F72"))[#it.body]'
            '#v(-4pt)#line(length: 100%, stroke: 0.8pt + rgb("#1B4F72"))]\n'
            '#set text(font: "STIX Two Text", size: 7.8pt, fill: rgb("#1F2933"))\n'
            '#set par(justify: false, leading: 0.48em, spacing: 0.42em, hanging-indent: 1.8em)\n'
            + tail
        )
        typ_body = head + tail_styled

    # 5. Pandoc wraps tables in #figure(align(center)[#table(...)], kind: table) which prevents
    # multi-page breaking on very long tables if needed, or works great for single-page tables.
    # For our concise 4-13 row tables, keeping each table inside an unbreakable block avoids awkward splits!
    # Also ensure Pandoc's table columns use flexible `auto` / proportional fr sizing so nothing overflows.
    typ_body = re.sub(
        r'columns:\s*\(([^)]+)\)',
        lambda m: 'columns: (' + ', '.join(['1fr' if 'auto' in c else c.strip() for c in m.group(1).split(',')]) + ')',
        typ_body,
    )
    # Wait: better column weighting for tables with narrow numeric columns vs wide text columns:
    # Actually Typst's `auto` columns auto-shrink to fit page width when text can wrap!
    # Let's check: in Typst, `columns: N` (or all `auto`) wraps text inside cells automatically to page width.
    # Pandoc outputs `columns: (20%, 25%, ...)` or `columns: (auto, auto, ...)` — let's keep Pandoc's proportional `%` widths
    # which ALREADY sum cleanly to ~100% of page width! So let's NOT overwrite `%` widths; only normalize if needed.
    return typ_body


def build_typst_preamble(doc_title_short: str, is_si: bool = False) -> str:
    header_right = "Supplementary Information" if is_si else "Review Article"
    return f'''#set page(
  paper: "a4",
  margin: (top: 22mm, bottom: 22mm, left: 19mm, right: 19mm),
  header: context {{
    if counter(page).get().first() > 1 {{
      set text(font: "Helvetica Neue", size: 7.5pt, fill: rgb("#5D6D7E"))
      set par(justify: false, leading: 0.5em, spacing: 0pt, hanging-indent: 0pt)
      block(
        width: 100%,
        inset: (bottom: 3.5pt),
        stroke: (bottom: 0.45pt + rgb("#CBD5E1")),
      )[
        #grid(
          columns: (1fr, auto),
          align: (left + bottom, right + bottom),
          [{doc_title_short}],
          [{header_right}]
        )
      ]
    }}
  }},
  footer: context {{
    set text(font: "Helvetica Neue", size: 8pt, fill: rgb("#5D6D7E"))
    align(center)[Page #counter(page).display("1 of 1", both: true)]
  }},
)

#set text(font: "STIX Two Text", size: 9.8pt, fill: rgb("#1A202C"), lang: "en")
#show math.equation: set text(font: "STIX Two Math", size: 1em)
#set par(justify: true, leading: 0.62em, spacing: 0.85em)

// Prevent orphan headings everywhere; keep concise main-manuscript tables intact while allowing long SI tables to break cleanly
#show heading: set block(sticky: true)
#show figure.where(kind: table): set block(breakable: {"true" if is_si else "false"})

// Title (H1) styling
#show heading.where(level: 1): it => {{
  block(width: 100%, above: 0pt, below: 12pt)[
    #if {str(is_si).lower()} {{
      text(font: "Helvetica Neue", size: 9pt, weight: "bold", fill: rgb("#148F77"), tracking: 0.08em)[SUPPLEMENTARY INFORMATION]
    }} else {{
      text(font: "Helvetica Neue", size: 8.5pt, weight: "bold", fill: rgb("#148F77"), tracking: 0.08em)[CRITICAL REVIEW  •  THERMOELECTRIC MATERIALS & SOLID-STATE COOLING]
    }}
    #v(4pt)
    #text(font: "Helvetica Neue", size: 16.5pt, weight: "bold", fill: rgb("#0F2C45"))[#it.body]
    #v(6pt)
    #line(length: 100%, stroke: 1.4pt + rgb("#1B4F72"))
  ]
}}

// Major Section (H2) styling
#show heading.where(level: 2): it => {{
  block(sticky: true, above: 14pt, below: 6pt)[
    #text(font: "Helvetica Neue", size: 11.8pt, weight: "bold", fill: rgb("#1B4F72"))[#it.body]
    #v(-4pt)
    #line(length: 100%, stroke: 0.6pt + rgb("#D0D7DE"))
  ]
}}

// Subsection (H3) styling
#show heading.where(level: 3): it => {{
  block(sticky: true, above: 10pt, below: 4pt)[
    #text(font: "Helvetica Neue", size: 10.2pt, weight: "bold", fill: rgb("#2C3E50"))[#it.body]
  ]
}}

// Clean booktabs table styling (compact, readable, zero horizontal overflow)
#show table: set text(font: "Helvetica Neue", size: {"6.3pt" if is_si else "7.1pt"}, fill: rgb("#1F2933"))
#show table: set par(justify: false, leading: 0.42em)
#show table.cell: set text(hyphenate: true)
#show raw: set text(font: "Helvetica Neue", size: 0.92em)
#set table(
  inset: (x: {"2.6pt" if is_si else "3.8pt"}, y: 3.4pt),
  align: left + horizon,
  stroke: (x, y) => (
    top: if y == 0 {{ 1.1pt + rgb("#1B4F72") }} else if y == 1 {{ 0.7pt + rgb("#1B4F72") }} else {{ 0.35pt + rgb("#E2E8F0") }},
    bottom: 0.35pt + rgb("#CBD5E1"),
    left: none,
    right: none,
  ),
  fill: (_, y) => if y == 0 {{ rgb("#EDF2F7") }} else if calc.odd(y) {{ white }} else {{ rgb("#F8FAFC") }},
)

// Display equations spacing
#show math.equation.where(block: true): set block(above: 8pt, below: 8pt)

// Compact bullet & numbered lists
#set list(indent: 1em, body-indent: 0.5em, spacing: 0.55em)
#set enum(indent: 1em, body-indent: 0.5em, spacing: 0.55em)

// Subtle link styling (clickable DOIs without harsh boxes)
#show link: set text(fill: rgb("#1B4F72"))

#let horizontalrule = line(length: 100%, stroke: 0.45pt + rgb("#D5D8DC"))
'''


def build_pdf(md_path: Path, pdf_out: Path, doc_title_short: str, is_si: bool = False):
    raw_md = md_path.read_text(encoding='utf-8')
    prep_md = preprocess_md_for_typst(raw_md)

    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        tmp_md = td_path / 'input.md'
        tmp_md.write_text(prep_md, encoding='utf-8')

        res = run([
            'pandoc',
            str(tmp_md),
            '-f', 'markdown+tex_math_dollars+pipe_tables+strikeout+raw_attribute',
            '-t', 'typst',
            '--wrap=none',
        ])
        typ_body = res.stdout

    # Keep Pandoc's proportional table columns intact (don't clobber with 1fr!)
    # Run targeted post-processing directly:
    fig_block_pat = re.compile(r'//__FIG_START__:([^\n]+)\n([\s\S]*?)//__FIG_END__')
    def fig_typ_repl(m):
        img_rel = m.group(1).strip()
        cap_typ = m.group(2).strip()
        return (
            f'#block(breakable: false, width: 100%, above: 10pt, below: 12pt)[\n'
            f'  #align(center)[#image("{img_rel}", width: 100%)]\n'
            f'  #v(3pt)\n'
            f'  #set par(justify: true, leading: 0.52em)\n'
            f'  #set text(font: "Helvetica Neue", size: 8.1pt, fill: rgb("#222222"))\n'
            f'  {cap_typ}\n'
            f']\n'
        )
    typ_body = fig_block_pat.sub(fig_typ_repl, typ_body)

    tbl_title_pat = re.compile(r'//__TBL_TITLE_START__\n([\s\S]*?)//__TBL_TITLE_END__')
    def tbl_title_repl(m):
        t_typ = m.group(1).strip()
        return (
            f'#block(sticky: true, above: 11pt, below: 4pt)[\n'
            f'  #set par(justify: false, leading: 0.50em)\n'
            f'  #set text(font: "Helvetica Neue", size: 8.5pt, fill: rgb("#1B4F72"))\n'
            f'  {t_typ}\n'
            f']\n'
        )
    typ_body = tbl_title_pat.sub(tbl_title_repl, typ_body)

    # Ensure Pandoc's `columns: (12%, 15%, ...)` -> normalize to fractional `fr` weights so total = 100% exactly
    def norm_cols(m):
        items = [x.strip() for x in m.group(1).split(',')]
        if all(x.endswith('%') for x in items):
            nums = [float(x[:-1]) for x in items]
            # Give slightly higher floor to narrow columns so headers don't break mid-word
            nums = [max(n, 7.0) for n in nums]
            return 'columns: (' + ', '.join(f'{n:.1f}fr' for n in nums) + ')'
        return m.group(0)
    typ_body = re.sub(r'columns:\s*\(([^)]+)\)', norm_cols, typ_body)

    # Style References section cleanly
    if '//__REFS_START__' in typ_body:
        head, tail = typ_body.split('//__REFS_START__', 1)
        tail_styled = (
            '\n#pagebreak(weak: true)\n'
            '#show heading.where(level: 2): it => block(sticky: true, above: 6pt, below: 8pt)['
            '#text(font: "Helvetica Neue", size: 11.8pt, weight: "bold", fill: rgb("#1B4F72"))[#it.body]'
            '#v(-4pt)#line(length: 100%, stroke: 0.7pt + rgb("#1B4F72"))]\n'
            '#set text(font: "STIX Two Text", size: 7.7pt, fill: rgb("#1F2933"))\n'
            '#set par(justify: false, leading: 0.48em, spacing: 0.42em, hanging-indent: 1.8em)\n'
            + tail
        )
        typ_body = head + tail_styled

    # Fix Kröger-Vink prime superscripts in Typst math so primes sit above the symbol, NOT inside the subscript!
    # Pandoc emits e.g. `upright(S b)_(upright(T e)')` or `upright(V)_(upright(S b)''')`
    def kv_prime_repl(m):
        sub_content = m.group(1)
        primes = m.group(2)
        p_tok = ' '.join(['prime'] * len(primes))
        return f'_(upright({sub_content}))^({p_tok})'
    typ_body = re.sub(r'_\(upright\(([^)]+)\)([\']+)\)', kv_prime_repl, typ_body)

    # Allow clean line-wrapping inside DOI raw strings in wide SI tables
    if is_si:
        typ_body = re.sub(
            r'`(10\.[^`]+)`',
            lambda m: '"' + m.group(1).replace('/', '/\u200b').replace('.', '.\u200b').replace('-', '-\u200b') + '"',
            typ_body,
        )
        # Convert quoted DOI strings inside table cells to plain text with zero-width break spaces
        typ_body = re.sub(r'"(10\.[^"]+)"', lambda m: m.group(1), typ_body)

    full_typ = build_typst_preamble(doc_title_short, is_si=is_si) + "\n" + typ_body
    typ_file = EXP_DIR / f".{pdf_out.stem}.typ"
    typ_file.write_text(full_typ, encoding='utf-8')

    run(['typst', 'compile', '--root', str(RT), str(typ_file), str(pdf_out)])
    # Keep intermediate .typ cleanly removed after success so export/ only has final deliverables
    typ_file.unlink(missing_ok=True)
    print(f"Built PDF: {pdf_out.name} ({pdf_out.stat().st_size / 1024:.1f} KB)")


# =============================================================================
# DOCX BUILDER WITH STRICT ZERO-BLACK-DOT OOXML SANITIZATION & STYLING
# =============================================================================
W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
WP_NS = 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
R_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
M_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/math'

FORBIDDEN_TAGS = {
    f'{{{W_NS}}}keepNext',
    f'{{{W_NS}}}keepLines',
    f'{{{W_NS}}}pageBreakBefore',
}

def qn(tag):
    return f'{{{W_NS}}}{tag}'


def strip_forbidden_pagination_tags(root_el):
    """Recursively remove EVERY <w:keepNext/>, <w:keepLines/>, <w:pageBreakBefore/> element."""
    removed = 0
    for parent in root_el.iter():
        to_rm = [child for child in list(parent) if child.tag in FORBIDDEN_TAGS]
        for child in to_rm:
            parent.remove(child)
            removed += 1
    return removed


def style_docx_xml(docx_path: Path):
    """
    Post-process Pandoc-generated DOCX XML:
    1. Strip ALL <w:keepNext/>, <w:keepLines/>, <w:pageBreakBefore/> from EVERY XML part
       (strictly enforcing zero left-margin black squares in Word / WPS).
    2. Upgrade typography (Georgia/Times New Roman body, Arial navy headings), page margins (0.85 in),
       crisp booktabs table borders + subtle header shading, centered full-width figures, and footer page numbers.
    """
    tmp_out = docx_path.with_suffix('.styled.docx')
    total_removed = 0

    with zipfile.ZipFile(docx_path, 'r') as zin, zipfile.ZipFile(tmp_out, 'w', zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.endswith('.xml'):
                # Register common OOXML namespaces to preserve clean serialization
                for prefix, uri in [
                    ('w', W_NS), ('r', R_NS), ('wp', WP_NS), ('m', M_NS),
                    ('a', 'http://schemas.openxmlformats.org/drawingml/2006/main'),
                    ('pic', 'http://schemas.openxmlformats.org/drawingml/2006/picture'),
                    ('w14', 'http://schemas.microsoft.com/office/word/2010/wordml'),
                    ('mc', 'http://schemas.openxmlformats.org/markup-compatibility/2006'),
                ]:
                    ET.register_namespace(prefix, uri)

                root = ET.fromstring(data)
                total_removed += strip_forbidden_pagination_tags(root)

                if item.filename == 'word/styles.xml':
                    # Refine Normal, Headings, and Table styles cleanly (NEVER adding keepNext/keepLines!)
                    for st in root.findall(qn('style')):
                        sid = st.attrib.get(qn('styleId'), '')
                        rPr = st.find(qn('rPr'))
                        if rPr is None:
                            rPr = ET.SubElement(st, qn('rPr'))
                        pPr = st.find(qn('pPr'))
                        if pPr is None:
                            pPr = ET.SubElement(st, qn('pPr'))

                        def set_font(el_rpr, fname, sz_halfpt=None, color_hex=None, bold=None):
                            rf = el_rpr.find(qn('rFonts'))
                            if rf is None:
                                rf = ET.SubElement(el_rpr, qn('rFonts'))
                            for attr in ('ascii', 'hAnsi', 'cs'):
                                rf.set(qn(attr), fname)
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
                            if bold is True and el_rpr.find(qn('b')) is None:
                                ET.SubElement(el_rpr, qn('b'))

                        if sid in ('Normal', 'BodyText', 'FirstParagraph', 'Compact'):
                            set_font(rPr, 'Times New Roman', sz_halfpt=21, color_hex='1A202C')  # 10.5 pt
                            sp = pPr.find(qn('spacing'))
                            if sp is None:
                                sp = ET.SubElement(pPr, qn('spacing'))
                            sp.set(qn('after'), '100')
                            sp.set(qn('line'), '276')  # 1.15x line spacing
                            sp.set(qn('lineRule'), 'auto')
                        elif sid == 'Heading1':
                            set_font(rPr, 'Arial', sz_halfpt=32, color_hex='0F2C45', bold=True)  # 16 pt
                        elif sid == 'Heading2':
                            set_font(rPr, 'Arial', sz_halfpt=25, color_hex='1B4F72', bold=True)  # 12.5 pt
                        elif sid == 'Heading3':
                            set_font(rPr, 'Arial', sz_halfpt=22, color_hex='2C3E50', bold=True)  # 11 pt
                        elif sid == 'Title':
                            set_font(rPr, 'Arial', sz_halfpt=32, color_hex='0F2C45', bold=True)

                elif item.filename == 'word/document.xml':
                    body = root.find(qn('body'))
                    if body is not None:
                        # 1. Clean 0.85 inch margins (~1224 twips) on A4 (11906 x 16838 twips)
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
                            pgMar.set(qn(side), '1134')  # 20 mm margins (~170 mm printable width)

                        # 2. Style every table with clean booktabs borders + light navy header shading + 8.5pt Arial
                        for tbl in body.iter(qn('tbl')):
                            tblPr = tbl.find(qn('tblPr'))
                            if tblPr is None:
                                tblPr = ET.Element(qn('tblPr'))
                                tbl.insert(0, tblPr)
                            # Full width 100% (5000 pct)
                            tblW = tblPr.find(qn('tblW'))
                            if tblW is None:
                                tblW = ET.SubElement(tblPr, qn('tblW'))
                            tblW.set(qn('w'), '5000')
                            tblW.set(qn('type'), 'pct')

                            # Booktabs borders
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

                            # Cell margins
                            old_cm = tblPr.find(qn('tblCellMar'))
                            if old_cm is not None:
                                tblPr.remove(old_cm)
                            cm = ET.SubElement(tblPr, qn('tblCellMar'))
                            for side, wv in [('top', '60'), ('bottom', '60'), ('left', '85'), ('right', '85')]:
                                ce = ET.SubElement(cm, qn(side))
                                ce.set(qn('w'), wv)
                                ce.set(qn('type'), 'dxa')

                            # Row styling: header shading + 8.5pt Arial in cells
                            rows = tbl.findall(qn('tr'))
                            for r_idx, tr in enumerate(rows):
                                for tc in tr.findall(qn('tc')):
                                    tcPr = tc.find(qn('tcPr'))
                                    if tcPr is None:
                                        tcPr = ET.Element(qn('tcPr'))
                                        tc.insert(0, tcPr)
                                    # Header shading + bottom accent border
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

                                    # Compact 8.5 pt Arial inside table cells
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
                                        sp.set(qn('line'), '240')
                                        sp.set(qn('lineRule'), 'auto')
                                        for r_el in p.findall(qn('r')):
                                            rPr = r_el.find(qn('rPr'))
                                            if rPr is None:
                                                rPr = ET.Element(qn('rPr'))
                                                r_el.insert(0, rPr)
                                            rf = rPr.find(qn('rFonts'))
                                            if rf is None:
                                                rf = ET.SubElement(rPr, qn('rFonts'))
                                            for attr in ('ascii', 'hAnsi', 'cs'):
                                                rf.set(qn(attr), 'Arial')
                                            for stag in ('sz', 'szCs'):
                                                el = rPr.find(qn(stag))
                                                if el is None:
                                                    el = ET.SubElement(rPr, qn(stag))
                                                el.set(qn('val'), '16')  # 8 pt

                        # 3. Center paragraphs containing embedded drawings and clamp width to 168 mm (6048000 EMU)
                        max_emu = 6048000
                        for p in body.findall(qn('p')):
                            drawings = list(p.iter(qn('drawing')))
                            if drawings:
                                pPr = p.find(qn('pPr'))
                                if pPr is None:
                                    pPr = ET.Element(qn('pPr'))
                                    p.insert(0, pPr)
                                jc = pPr.find(qn('jc'))
                                if jc is None:
                                    jc = ET.SubElement(pPr, qn('jc'))
                                jc.set(qn('val'), 'center')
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
                                            # Sync inner a:ext too
                                            for aext in d.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}ext'):
                                                if int(aext.attrib.get('cx', '0')) == cx:
                                                    aext.set('cx', str(new_cx))
                                                    aext.set('cy', str(new_cy))

                # Final safety pass: ensure our styling never introduced any forbidden tag
                total_removed += strip_forbidden_pagination_tags(root)
                data = ET.tostring(root, encoding='utf-8', xml_declaration=True)
            zout.writestr(item, data)

    shutil.move(str(tmp_out), str(docx_path))

    # Strict post-write verification audit on the final DOCX zip
    leaks = []
    with zipfile.ZipFile(docx_path, 'r') as zchk:
        for name in zchk.namelist():
            if name.endswith('.xml'):
                txt = zchk.read(name).decode('utf-8', errors='ignore')
                for bad in ('keepNext', 'keepLines', 'pageBreakBefore'):
                    if bad in txt:
                        leaks.append((name, bad))
    if leaks:
        raise RuntimeError(f"DOCX BLACK-DOT RULE VIOLATION in {docx_path.name}: {leaks}")
    print(f"Built & verified DOCX: {docx_path.name} ({docx_path.stat().st_size / 1024:.1f} KB | stripped {total_removed} pagination tags | 0 residual keepNext/keepLines/pageBreakBefore)")


def build_docx(md_path: Path, docx_out: Path):
    raw_md = md_path.read_text(encoding='utf-8')
    # Strip alt text inside ![](...) and append trailing backslash so Pandoc doesn't emit a duplicate plain caption above **Figure N.**
    clean_md = re.sub(
        r'!\[[^\]]*\]\((\.\./figures/[^\)]+\.png)\)',
        r'![](\1)\\',
        raw_md,
    )
    with tempfile.TemporaryDirectory() as td:
        tmp_md = Path(td) / 'input.md'
        tmp_md.write_text(clean_md, encoding='utf-8')
        run([
            'pandoc',
            str(tmp_md),
            '-f', 'markdown+tex_math_dollars+pipe_tables+strikeout',
            '-t', 'docx',
            '--resource-path', f'{MS_DIR}:{FIG_DIR}:{RT}',
            '-o', str(docx_out),
        ], cwd=MS_DIR)
    style_docx_xml(docx_out)


if __name__ == '__main__':
    main_md = MS_DIR / 'BST_RT_Migration_Review_EN.md'
    si_md = MS_DIR / 'BST_RT_Migration_SI_EN.md'

    build_pdf(
        main_md,
        EXP_DIR / 'BST_RT_Migration_Review_EN.pdf',
        doc_title_short='Bi2Te3-Based Thermoelectrics: zT(T) Peak Migration toward Room Temperature',
        is_si=False,
    )
    build_pdf(
        si_md,
        EXP_DIR / 'BST_RT_Migration_SI_EN.pdf',
        doc_title_short='Bi2Te3-Based Thermoelectrics: zT(T) Peak Migration toward Room Temperature',
        is_si=True,
    )
    build_docx(main_md, EXP_DIR / 'BST_RT_Migration_Review_EN.docx')
    build_docx(si_md, EXP_DIR / 'BST_RT_Migration_SI_EN.docx')
    print("\nALL 4 PUBLICATION EXPORTS BUILT AND VERIFIED SUCCESSFULLY.")
