#!/usr/bin/env python3
"""
1. Append all 115 verified references from the Chinese master edition into
   p_type_BiSbTe_Thermoelectric_Review_EN.md (converting the 3 Chinese papers
   [50], [51], [103] to their verified official English citations + '(in Chinese)').
2. Generate international journal two-column Typst source (.typ) embedding all
   8 English vector PDF figures, booktabs three-line tables, superscript citations,
   numbered display equations, odd/even running headers, and hanging-indent refs.
3. Compile p_type_BiSbTe_Thermoelectric_Review_EN.pdf via Typst 0.15+.
"""
import re
import subprocess
from pathlib import Path

ROOT = Path("/Users/juleyau/code/综述/gemini_track")
ZH_MD = ROOT / "08_review_draft_zh/P型BiSbTe热电材料研究进展综述_期刊排版版.md"
EN_DIR = ROOT / "09_review_en_pub"
EN_MD = EN_DIR / "p_type_BiSbTe_Thermoelectric_Review_EN.md"
TYP_FILE = EN_DIR / "p_type_BiSbTe_Thermoelectric_Review_EN.typ"
PDF_FILE = EN_DIR / "p_type_BiSbTe_Thermoelectric_Review_EN.pdf"

# Ensure clean relative symlink to figures_en_pub
fig_link = EN_DIR / "figures_en_pub"
if not fig_link.exists():
    fig_link.symlink_to("../08_review_draft_zh/figures_en_pub")


def sync_115_references() -> str:
    zh_txt = ZH_MD.read_text(encoding="utf-8")
    _, refs_raw = zh_txt.split("## 参考文献", 1)

    en_refs = []
    for line in refs_raw.strip().splitlines():
        s = line.strip()
        if not s:
            continue
        m = re.match(r"^\[(\d+)\]\s+(.+)$", s)
        if not m:
            continue
        num, body = int(m.group(1)), m.group(2)
        # Convert the 3 verified Chinese-language journal articles cleanly into international English format
        if num == 50:
            body = r"Zhong W L, Li J J, Liu K K, et al. Low-temperature thermoelectric properties of p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_{3-y}\mathrm{Se}_y$-based materials. *Acta Physica Sinica*, 2025, **74**(10): 107103 (in Chinese). https://doi.org/10.7498/aps.74.20250150"
        elif num == 51:
            body = r"Qin Y H, Li J J, Fan J H, et al. Fabrication and thermoelectric properties of highly textured p-type $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ via melt spinning and spark plasma sintering. *Acta Physica Sinica*, 2026, **75**(4): 040802 (in Chinese). https://doi.org/10.7498/aps.75.20251368"
        elif num == 103:
            body = r"Hu X K, Zhang S M, Zhao F, et al. Thermoelectric device: contact interface and interface materials. *Journal of Inorganic Materials*, 2019, **34**(3): 269–278 (in Chinese). https://doi.org/10.15541/jim20180248"
        en_refs.append(f"[{num}] {body}")

    assert len(en_refs) == 115, f"Expected 115 references, got {len(en_refs)}"

    en_txt = EN_MD.read_text(encoding="utf-8")
    body_only = en_txt.split("## References", 1)[0].rstrip()
    full_en = body_only + "\n\n## References\n\n" + "\n\n".join(en_refs) + "\n"
    EN_MD.write_text(full_en, encoding="utf-8")
    print(f"[EN Markdown] Synced 115 verified refs -> {EN_MD.name} ({len(full_en)} chars)")
    return full_en


# =============================================================================
# LATEX-TO-TYPST MATH & INLINE MARKDOWN CONVERTER
# =============================================================================
def grab_brace_group(st: str, p: int):
    assert st[p] == "{", f"Expected '{{' at {p} in {st}"
    depth, i = 0, p
    while i < len(st):
        if st[i] == "{":
            depth += 1
        elif st[i] == "}":
            depth -= 1
            if depth == 0:
                return st[p + 1 : i], i + 1
        i += 1
    raise ValueError(f"Unclosed brace in {st}")


def convert_mathrm_inner(inner: str) -> str:
    inner = inner.replace(r"\,", " thin ").replace(r"\;", " med ").replace(r"\ ", " ")
    inner = inner.replace(r"\Omega", " Omega ").replace(r"\mu", " mu ").replace(r"\%", '"%"')
    out = []
    i = 0
    while i < len(inner):
        ch = inner[i]
        if ch in ("^", "_") and i + 1 < len(inner) and inner[i + 1] == "{":
            sub, nxt = grab_brace_group(inner, i + 1)
            out.append(f"{ch}({convert_mathrm_inner(sub)})")
            i = nxt
        elif ch.isalpha():
            j = i
            while j < len(inner) and inner[j].isalpha():
                j += 1
            word = inner[i:j]
            if word in ("thin", "med", "Omega", "mu"):
                out.append(f" {word} ")
            else:
                out.append(f'"{word}"')
            i = j
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def latex_to_typst_math(expr: str, display: bool = False) -> str:
    s = expr.strip()

    # Handle \mathbf{...} cleanly
    while r"\mathbf{" in s:
        idx = s.index(r"\mathbf{")
        inner, p_end = grab_brace_group(s, idx + 7)
        s = s[:idx] + f"bold({latex_to_typst_math(inner, display=display)})" + s[p_end:]

    for cmd in (r"\mathrm{", r"\text{"):
        while cmd in s:
            idx = s.index(cmd)
            inner, p_end = grab_brace_group(s, idx + len(cmd) - 1)
            rep = f'"{inner}"' if cmd == r"\text{" else convert_mathrm_inner(inner)
            s = s[:idx] + rep + s[p_end:]

    frac_marker = "\x01FRAC\x01"
    while r"\frac{" in s:
        idx = s.index(r"\frac{")
        num, p2 = grab_brace_group(s, idx + 5)
        den, p3 = grab_brace_group(s, p2)
        s = s[:idx] + f"({num}) {frac_marker} ({den})" + s[p3:]

    reps = [
        (r"\bar{3}", "macron(3)"),
        (r"\bullet\bullet", "bullet bullet"),
        (r"\bullet", "bullet"),
        (r"\approx", "approx"),
        (r"\times", "times"),
        (r"\cdot", "dot"),
        (r"\propto", "prop"),
        (r"\subseteq", "subset.eq"),
        (r"\subset", "subset"),
        (r"\in", "in"),
        (r"\ge", ">="),
        (r"\geq", ">="),
        (r"\le", "<="),
        (r"\leq", "<="),
        (r"\ll", "<<"),
        (r"\gg", ">>"),
        (r"\pm", "plus.minus"),
        (r"\perp", "perp"),
        (r"\parallel", "parallel"),
        (r"\uparrow", "arrow.t"),
        (r"\downarrow", "arrow.b"),
        (r"\rightarrow", "arrow.r"),
        (r"\to", "arrow.r"),
        (r"\neq", "!="),
        (r"\sim", "tilde.op"),
        (r"\exp", "exp"),
        (r"\ln", "ln"),
        (r"\Delta", "Delta"),
        (r"\Omega", "Omega"),
        (r"\mu", "mu"),
        (r"\sigma", "sigma"),
        (r"\kappa", "kappa"),
        (r"\rho", "rho"),
        (r"\tau", "tau"),
        (r"\omega", "omega"),
        (r"\eta", "eta"),
        (r"\delta", "delta"),
        (r"\alpha", "alpha"),
        (r"\beta", "beta"),
        (r"\,", " thin "),
        (r"\;", " med "),
        (r"\ ", " "),
        (r"\%", '"%"'),
        (r"\#", '"#"'),
    ]
    for a, b in reps:
        s = s.replace(a, f" {b} " if b[0].isalpha() else b)

    def conv_braces(st):
        out = []
        i = 0
        while i < len(st):
            if st[i] in ("_", "^") and i + 1 < len(st) and st[i+1] == "{":
                inner, nxt = grab_brace_group(st, i + 1)
                out.append(st[i] + "(" + conv_braces(inner) + ")")
                i = nxt
            else:
                out.append(st[i])
                i += 1
        return "".join(out)
    s = conv_braces(s)

    s = re.sub(r'(?<![A-Za-z"])zT(?![A-Za-z"])', "z T", s)
    s = re.sub(r'(?<![A-Za-z"])ZT(?![A-Za-z"])', "Z T", s)
    s = re.sub(r'(?<![A-Za-z"])PF(?![A-Za-z"])', "P F", s)
    s = re.sub(r'(?<![A-Za-z"])ab(?![A-Za-z"])', "a b", s)
    s = re.sub(r'(?<![A-Za-z"])kB(?![A-Za-z"])', "k_B", s)
    s = re.sub(r'(?<![A-Za-z"])Te(?![A-Za-z"])', '"Te"', s)
    s = re.sub(r'(?<![A-Za-z"])Sb(?![A-Za-z"])', '"Sb"', s)
    s = re.sub(r'(?<![A-Za-z"])Bi(?![A-Za-z"])', '"Bi"', s)
    for sub in ["max", "avg", "ave", "tot", "bip", "res", "RT", "opt", "mod", "ctrl", "SPB"]:
        s = re.sub(rf'_{sub}(?![A-Za-z"])', f'_"{sub}"', s)
    s = s.replace("*/", "* /")
    if not display:
        s = s.replace("/", r"\/")
    s = s.replace(frac_marker, "/")
    s = s.replace('""', '" "')
    s = re.sub(r"\s+", " ", s).strip()
    return s


def esc_typst_text(s: str) -> str:
    s = s.replace("\\", "\\\\")
    for ch in ["#", "[", "]", "<", ">", "@", "$", "*", "_", "`", "~"]:
        s = s.replace(ch, "\\" + ch)
    return s


def inline_md_to_typst(text: str, superscript_cites: bool = True) -> str:
    tokens = []
    def put(typ_code):
        key = f"\x00TOK{len(tokens)}\x00"
        tokens.append(typ_code)
        return key

    s = re.sub(r"\$([^$\n]+?)\$", lambda m: put(f"${latex_to_typst_math(m.group(1), display=False)}$"), text)
    s = re.sub(r"`([^`]+?)`", lambda m: put('#raw("' + m.group(1).replace("\\", "\\\\").replace('"', '\\"') + '")'), s)
    s = re.sub(r"\*\*(.+?)\*\*", lambda m: put(f"#strong[{inline_md_to_typst(m.group(1), superscript_cites)}];"), s)
    s = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", lambda m: put(f"#emph[{inline_md_to_typst(m.group(1), superscript_cites)}];"), s)

    def repl_url(m):
        url = m.group(0).rstrip(".)")
        trail = m.group(0)[len(url):]
        disp = url.replace("/", "/\u200b").replace("-", "-\u200b")
        return put(f'#link("{url}")[{esc_typst_text(disp)}];') + trail
    s = re.sub(r"https?://\S+", repl_url, s)

    if superscript_cites:
        def repl_cite(m):
            prefix = m.group(1) or ""
            nums = m.group(2)
            if prefix.strip().endswith(("Ref.", "Refs.")):
                return f"{prefix}\\[{nums}\\]"
            return put(f"#super[\\[{nums}\\]];")
        s = re.sub(r"(Refs?\.\s*)?\s*\[(\d+(?:[–\-]\d+)?(?:,\s*\d+(?:[–\-]\d+)?)*)\]", repl_cite, s)

    s = esc_typst_text(s)
    for i in range(len(tokens) - 1, -1, -1):
        s = s.replace(f"\x00TOK{i}\x00", tokens[i])
    return s


def parse_md_table(lines: list[str]):
    split_row = lambda ln: [c.strip() for c in ln.strip().strip("|").split("|")]
    header = split_row(lines[0])
    rows = [split_row(ln) for ln in lines[2:] if ln.strip().startswith("|")]
    return header, rows


def build_typst_table(title_en: str, note: str, header: list[str], rows: list[list[str]], col_widths: list[str], font_size: str = "7.0pt") -> str:
    ncols = len(header)
    cols_spec = "(" + ", ".join(col_widths) + ")"
    aligns = "(left, left, center, center, center, center, center, center, center, left)" if ncols == 10 else "(left, left, center, left, left, center)"

    lines = [
        "#figure(",
        '  placement: auto,',
        '  scope: "parent",',
        '  caption: none,',
        '  kind: table,',
        "  block(width: 100%, breakable: false, {",
        '    set par(justify: true, leading: 0.44em, first-line-indent: 0pt)',
        f'    align(left, text(font: "Arial", size: 8.3pt, weight: "bold")[{inline_md_to_typst(title_en, False)}])',
        '    v(0.35em)',
        f'    set text(font: "Times New Roman", size: {font_size})',
        '    table(',
        f'      columns: {cols_spec},',
        f'      align: {aligns},',
        '      inset: (x: 3.2pt, y: 2.9pt),',
        '      stroke: none,',
        '      table.hline(stroke: 1.2pt + black),',
        '      table.header(',
        '        ' + ", ".join(f'[#text(font: "Arial", weight: "bold")[{inline_md_to_typst(c, False)}]]' for c in header) + ',',
        '        table.hline(stroke: 0.6pt + black),',
        '      ),',
    ]
    for r in rows:
        non_empty = sum(1 for c in r[1:] if c.strip())
        if non_empty == 0 and r[0].startswith("**"):
            lines.append('      table.hline(stroke: 0.35pt + luma(175)),')
            lines.append(f'      table.cell(colspan: {ncols}, fill: luma(244), align: left)[#text(font: "Arial", weight: "bold")[{inline_md_to_typst(r[0], False)}]],')
        elif r[0].startswith("**II. Device"):
            lines.append('      table.hline(stroke: 0.7pt + black),')
            lines.append('      ' + ", ".join(f'table.cell(fill: luma(242))[#text(font: "Arial", weight: "bold")[{inline_md_to_typst(c, False)}]]' for c in r) + ',')
            lines.append('      table.hline(stroke: 0.45pt + black),')
        else:
            lines.append('      ' + ", ".join(f'[{inline_md_to_typst(c, False)}]' for c in r) + ',')
    lines.append('      table.hline(stroke: 1.2pt + black),')
    lines.append('    )')
    if note:
        lines.append('    v(0.25em)')
        lines.append(f'    align(left, text(font: "Times New Roman", size: 7.3pt, fill: luma(60))[{inline_md_to_typst(note, False)}])')
    lines.append("  })")
    lines.append(")")
    return "\n".join(lines)


def build_typst_en(md_text: str):
    lines = md_text.splitlines()
    title_en = lines[0].lstrip("# ").strip()
    idx_ch1 = next(i for i, l in enumerate(lines) if l.startswith("## 1. Introduction"))
    front = "\n".join(lines[1:idx_ch1])

    m_abs = re.search(r"## Abstract\s*\n\n(.+?)\n\n\*\*Keywords\*\*:\s*(.+?)(?:\n\n---|$)", front, re.S)
    assert m_abs, "Could not parse Abstract/Keywords"
    abs_txt = m_abs.group(1).strip()
    kw_txt = m_abs.group(2).strip()

    typ = [f'''#set document(title: "Research Progress on p-Type BiSbTe Bulk Thermoelectric Materials")
#set page(
  paper: "a4",
  margin: (top: 20mm, bottom: 20mm, left: 16mm, right: 16mm),
  header: context {{
    let p = counter(page).get().first()
    if p > 1 {{
      set text(font: "Times New Roman", size: 8pt, fill: luma(85))
      if calc.odd(p) {{
        align(right)[#emph[Research Progress on p-Type Bi#sub[x]Sb#sub[2−x]Te#sub[3] Bulk Thermoelectric Materials]]
      }} else {{
        align(left)[#strong[Review Article] | p-Type BiSbTe Bulk Thermoelectrics]
      }}
      v(-0.65em)
      line(length: 100%, stroke: 0.45pt + luma(145))
    }}
  }},
  footer: context {{
    set text(font: "Times New Roman", size: 8.5pt, fill: luma(60))
    align(center)[#counter(page).display()]
  }},
)

#set text(
  font: "Times New Roman",
  size: 9.2pt,
  lang: "en",
  hyphenate: true,
  fill: rgb("#111111"),
)
#set par(justify: true, leading: 0.56em, spacing: 0.58em, first-line-indent: (amount: 1.4em, all: false))
#set math.equation(numbering: "(1)")
#show link: set text(fill: rgb("#1A365D"))

// Clean Arial journal headings (sticky to avoid orphan headings)
#show heading.where(level: 1): it => {{
  set par(first-line-indent: 0pt)
  v(0.95em, weak: true)
  block(sticky: true, text(font: "Arial", size: 10.8pt, weight: "bold", fill: rgb("#1A202C"), it.body))
  v(0.32em, weak: true)
}}
#show heading.where(level: 2): it => {{
  set par(first-line-indent: 0pt)
  v(0.62em, weak: true)
  block(sticky: true, text(font: "Arial", size: 9.5pt, weight: "bold", fill: rgb("#1A202C"), it.body))
  v(0.22em, weak: true)
}}

// ============================================================================
// FULL-WIDTH INTERNATIONAL JOURNAL MASTHEAD, TITLE & ABSTRACT
// ============================================================================
#{{
  set par(first-line-indent: 0pt)
  grid(
    columns: (1fr, 1fr),
    align(left, text(font: "Arial", size: 8.5pt, weight: "bold", fill: rgb("#2B6CB0"))[REVIEW ARTICLE]),
    align(right, text(font: "Arial", size: 8.2pt, fill: luma(90))[Thermoelectric Materials · p-Type Bi#sub[x]Sb#sub[2−x]Te#sub[3]]),
  )
  v(-0.4em)
  line(length: 100%, stroke: 1.2pt + rgb("#2B6CB0"))
  v(0.65em)

  align(left, text(font: "Arial", size: 15.0pt, weight: "bold", fill: rgb("#111111"))[{inline_md_to_typst(title_en, False)}])
  v(0.45em)
  align(left, text(font: "Times New Roman", size: 9.8pt)[First Author#super[1], Second Author#super[1], and Corresponding Author#super[1, \\*]])
  v(0.15em)
  align(left, text(font: "Times New Roman", size: 8.3pt, fill: luma(80))[#super[1] #emph[[Department & Institution Placeholder], [City, Postal Code, Country]] #h(0.8em) \\* Corresponding email: #emph[[email\\@institution.edu]]])
  v(0.65em)

  block(width: 100%, fill: rgb("#F8FAFC"), stroke: (top: 0.8pt + luma(160), bottom: 0.8pt + luma(160)), inset: (x: 9pt, y: 7pt), {{
    set text(font: "Times New Roman", size: 8.6pt)
    set par(leading: 0.52em, spacing: 0.45em, justify: true, first-line-indent: 0pt)
    [#text(font: "Arial", weight: "bold")[Abstract: ]{inline_md_to_typst(abs_txt, False)}]
    parbreak()
    [#text(font: "Arial", weight: "bold")[Keywords: ]{inline_md_to_typst(kw_txt, False)}]
  }})
  v(0.7em)
}}

// ============================================================================
// TWO-COLUMN INTERNATIONAL JOURNAL BODY
// ============================================================================
#show: columns.with(2, gutter: 6.5mm)
''']

    i = idx_ch1
    n = len(lines)
    in_refs = False
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if not s or s == "---":
            i += 1
            continue

        if s.startswith("## "):
            ht = s[3:].strip()
            if ht == "References":
                in_refs = True
                typ.append("\n= References\n")
                typ.append('#{\n  set text(font: "Times New Roman", size: 7.5pt)\n  set par(leading: 0.44em, spacing: 0.34em, first-line-indent: 0pt, hanging-indent: 2.0em, justify: true)')
            else:
                typ.append(f"\n= {inline_md_to_typst(ht, False)}")
            i += 1
            continue

        if in_refs:
            m_ref = re.match(r"^\[(\d+)\]\s+(.+)$", s)
            if m_ref:
                rnum, rbody = m_ref.group(1), m_ref.group(2)
                typ.append(f'  par(hanging-indent: 2.0em, first-line-indent: 0pt, spacing: 0.34em)[\\[{rnum}\\] {inline_md_to_typst(rbody, False)}]')
            i += 1
            continue

        if s.startswith("### Table "):
            t_en = s[4:].strip()
            i += 1
            t_note = ""
            while i < n and not lines[i].strip().startswith("|"):
                cs = lines[i].strip()
                if cs.startswith("> Note:"):
                    t_note = cs[2:].strip()
                i += 1
            tbl_lines = []
            while i < n and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i])
                i += 1
            hdr, rows = parse_md_table(tbl_lines)
            if "Table 1" in t_en:
                widths = ["11.8%", "15.0%", "5.5%", "7.8%", "10.0%", "9.4%", "7.2%", "7.2%", "7.6%", "18.5%"]
                typ.append(build_typst_table(t_en, t_note, hdr, rows, widths, font_size="6.7pt"))
            else:
                widths = ["14.5%", "17.5%", "14.5%", "17.5%", "27.5%", "8.5%"]
                typ.append(build_typst_table(t_en, t_note, hdr, rows, widths, font_size="7.1pt"))
            continue

        if s.startswith("### "):
            typ.append(f"\n== {inline_md_to_typst(s[4:].strip(), False)}")
            i += 1
            continue

        if s.startswith("$$") and s.endswith("$$"):
            eq = s[2:-2].strip()
            typ.append(f"\n$ {latex_to_typst_math(eq, display=True)} $\n")
            i += 1
            continue

        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", s)
        if m_img:
            pdf_rel = m_img.group(2).replace(".png", ".pdf")
            cap_en = ""
            i += 1
            while i < n and (lines[i].strip().startswith("*Fig. ") or lines[i].strip() == ""):
                cs = lines[i].strip()
                if cs.startswith("*Fig. "):
                    cap_en = cs.strip("*")
                i += 1
            # Bold 'Fig. X' prefix cleanly
            m_cap = re.match(r"^(Fig\.\s*\d+)\s*(.+)$", cap_en)
            if m_cap:
                cap_typ = f'#text(font: "Arial", weight: "bold")[{m_cap.group(1)}] #h(0.4em){inline_md_to_typst(m_cap.group(2), False)}'
            else:
                cap_typ = inline_md_to_typst(cap_en, False)
            typ.append(f'''#figure(
  placement: auto,
  scope: "parent",
  caption: none,
  block(width: 100%, breakable: false, {{
    align(center, image("{pdf_rel}", width: 100%))
    v(0.35em)
    set par(justify: true, leading: 0.46em, first-line-indent: 0pt)
    align(left, text(font: "Times New Roman", size: 8.0pt)[{cap_typ}])
  }})
)''')
            continue

        if s.startswith("> "):
            bq = []
            while i < n and lines[i].strip().startswith("> "):
                bq.append(lines[i].strip()[2:])
                i += 1
            typ.append(f'''#block(width: 100%, fill: rgb("#F7FAFC"), stroke: (left: 2.2pt + rgb("#2B6CB0")), inset: (left: 7pt, right: 6pt, y: 5pt), {{
  set text(size: 8.3pt)
  set par(leading: 0.50em, first-line-indent: 0pt, justify: true)
  [{inline_md_to_typst(" ".join(bq), True)}]
}})''')
            continue

        if s.startswith("- "):
            typ.append(f'#block(below: 0.40em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em){inline_md_to_typst(s[2:], True)}])')
            i += 1
            continue

        m_num = re.match(r"^(\d+\.)\s+(.+)$", s)
        if m_num:
            typ.append(f'#block(below: 0.40em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[{m_num.group(1)}]; #h(0.2em){inline_md_to_typst(m_num.group(2), True)}])')
            i += 1
            continue

        typ.append(f"\n{inline_md_to_typst(s, True)}\n")
        i += 1

    if in_refs:
        typ.append("}")

    typ_src = "\n".join(typ)
    TYP_FILE.write_text(typ_src, encoding="utf-8")
    print(f"[Typst EN] Wrote {TYP_FILE.name} ({len(typ_src)} chars)")

    res = subprocess.run(
        ["typst", "compile", "--root", str(ROOT), str(TYP_FILE), str(PDF_FILE)],
        cwd=str(EN_DIR),
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        print("TYPST COMPILE FAILED:\n", res.stderr)
        raise SystemExit(1)
    if res.stderr.strip():
        print("Typst warnings:\n", res.stderr)
    print(f"[PDF EN Compiled] {PDF_FILE.name} ({PDF_FILE.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    md = sync_115_references()
    build_typst_en(md)
