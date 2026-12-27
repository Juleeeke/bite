#!/usr/bin/env python3
"""
Compile BST_Review_v4_EN_Manuscript.md into an international top-journal
two-column PDF (BST_Review_v4_EN_Journal.pdf) via Typst 0.15+.
- Strict lowercase 'p-type' everywhere (title, masthead, running headers, prose, tables).
- Booktabs three-line tables (Sec. 1 positioning table + Tables 1, 2, 3) with integrated footnotes.
- Pure-vector + 300-DPI JPEG-92 PDF figures (all 7 figures embedded cleanly, total PDF < 10 MB).
- Superscript citations, numbered display equations, hanging-indent references [1]-[219].
"""
import itertools
import re
import subprocess
from pathlib import Path

_TOK_SEQ = itertools.count()

ROOT = Path("/Users/juleyau/code/综述/review_v4_en")
MD_FILE = ROOT / "BST_Review_v4_EN_Manuscript.md"
TYP_FILE = ROOT / "BST_Review_v4_EN_Journal.typ"
PDF_FILE = ROOT / "BST_Review_v4_EN_Journal.pdf"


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
    inner = inner.replace(r"\text{–}", '"–"').replace(r"\text{-}", '"-"')
    inner = inner.replace("/", '"/"')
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

    # Handle \left, \right, \big, \!, thousand-separator {,}
    s = s.replace("{,}", ",")
    s = s.replace(r"\!", "")
    s = re.sub(r"\\(left|right|big|Big|bigg)\b", "", s)

    # Handle \mathcal{...}, \overline{...}, \sqrt{...}, \mathbf{...}
    for cmd, fn in [
        (r"\mathcal{", "cal"),
        (r"\overline{", "overline"),
        (r"\sqrt{", "sqrt"),
        (r"\mathbf{", "bold"),
    ]:
        while cmd in s:
            idx = s.index(cmd)
            inner, p_end = grab_brace_group(s, idx + len(cmd) - 1)
            s = s[:idx] + f"{fn}({latex_to_typst_math(inner, display=display)})" + s[p_end:]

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
        (r"\varnothing", '"∅"'),
        (r"\AA", '"Å"'),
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
        (r"\longrightarrow", "arrow.r.long"),
        (r"\rightarrow", "arrow.r"),
        (r"\to", "arrow.r"),
        (r"\dagger", "dagger"),
        (r"\qquad", " quad "),
        (r"\equiv", "equiv"),
        (r"\neq", "!="),
        (r"\sim", "tilde.op"),
        (r"\max", '"max"'),
        (r"\min", '"min"'),
        (r"\exp", "exp"),
        (r"\ln", "ln"),
        (r"\Delta", "Delta"),
        (r"\Omega", "Omega"),
        (r"\varepsilon", "epsilon.alt"),
        (r"\epsilon", "epsilon"),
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
        (r"\pi", "pi"),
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
            if st[i] in ("_", "^") and i + 1 < len(st) and st[i + 1] == "{":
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
    s = re.sub(r'(?<![A-Za-z"])xx(?![A-Za-z"])', "x x", s)
    s = re.sub(r'(?<![A-Za-z"])kB(?![A-Za-z"])', "k_B", s)
    s = re.sub(r'(?<![A-Za-z"])Te(?![A-Za-z"])', '"Te"', s)
    s = re.sub(r'(?<![A-Za-z"])Sb(?![A-Za-z"])', '"Sb"', s)
    s = re.sub(r'(?<![A-Za-z"])Bi(?![A-Za-z"])', '"Bi"', s)
    for sub in ["max", "avg", "ave", "tot", "bip", "res", "RT", "opt", "mod", "ctrl", "SPB", "lat", "theo", "meas", "flex"]:
        s = re.sub(rf'_{sub}(?![A-Za-z"])', f'_"{sub}"', s)
    s = s.replace("*/", "* /")
    if not display:
        s = s.replace("/", '"/"')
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
        key = f"\x00T{next(_TOK_SEQ)}\x00"
        tokens.append((key, typ_code))
        return key

    # Protect escaped literal dollar signs \$ BEFORE math matching!
    s = text.replace(r"\$", put(r"\$"))
    # Convert standalone footnote superscripts $^{\text{a}}$, $^{\dagger}$, and $^*$ cleanly to Typst #super[...]
    s = re.sub(r"\$\^\{\\text\{([^}]+)\}\}\$", lambda m: put(f"#super[{esc_typst_text(m.group(1))}];"), s)
    s = s.replace(r"$^{\dagger}$", put(r"#super[†];"))
    s = s.replace(r"$^*$", put(r"#super[\*];"))
    s = re.sub(r"\$([^$\n]+?)\$", lambda m: put(f"${latex_to_typst_math(m.group(1), display=False)}$"), s)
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
                return put(f"{esc_typst_text(prefix)}\\[{nums}\\]")
            return put(f"#super[\\[{nums}\\]];")
        s = re.sub(r"(Refs?\.\s*)?\s*\[(\d+(?:[–\-]\d+)?(?:,\s*\d+(?:[–\-]\d+)?)*)\]", repl_cite, s)

    s = esc_typst_text(s)
    for key, val in reversed(tokens):
        s = s.replace(key, val)
    return s


def parse_md_table(lines: list[str]):
    split_row = lambda ln: [c.strip() for c in ln.strip().strip("|").split("|")]
    header = split_row(lines[0])
    rows = [split_row(ln) for ln in lines[2:] if ln.strip().startswith("|")]
    return header, rows


def build_typst_table(title_en: str, note: str, header: list[str], rows: list[list[str]],
                      col_widths: list[str], aligns: str, font_size: str = "6.8pt",
                      highlight_last_row: bool = False) -> str:
    ncols = len(header)
    cols_spec = "(" + ", ".join(col_widths) + ")"
    lines = [
        "#figure(",
        "  placement: auto,",
        '  scope: "parent",',
        "  caption: none,",
        "  kind: table,",
        "  block(width: 100%, breakable: false, {",
        '    set par(justify: true, leading: 0.43em, first-line-indent: 0pt)',
    ]
    if title_en:
        lines.append(f'    align(left, text(font: "Arial", size: 8.2pt, weight: "bold")[{inline_md_to_typst(title_en, False)}])')
        lines.append("    v(0.32em)")
    lines += [
        f'    set text(font: "Times New Roman", size: {font_size})',
        "    table(",
        f"      columns: {cols_spec},",
        f"      align: {aligns},",
        "      inset: (x: 3.0pt, y: 2.7pt),",
        "      stroke: none,",
        "      table.hline(stroke: 1.15pt + black),",
        "      table.header(",
        "        " + ", ".join(f'[#text(font: "Arial", weight: "bold")[{inline_md_to_typst(c, False)}]]' for c in header) + ",",
        "        table.hline(stroke: 0.55pt + black),",
        "      ),",
    ]
    for r_idx, r in enumerate(rows):
        non_empty = sum(1 for c in r[1:] if c.strip())
        if non_empty == 0 and r[0].startswith("**"):
            lines.append("      table.hline(stroke: 0.35pt + luma(175)),")
            lines.append(f'      table.cell(colspan: {ncols}, fill: luma(244), align: left)[#text(font: "Arial", weight: "bold")[{inline_md_to_typst(r[0], False)}]],')
        elif highlight_last_row and r_idx == len(rows) - 1:
            lines.append("      table.hline(stroke: 0.45pt + rgb(\"#2B6CB0\")),")
            lines.append("      " + ", ".join(f'table.cell(fill: rgb("#EFF6FF"))[{inline_md_to_typst(c, False)}]' for c in r) + ",")
        else:
            lines.append("      " + ", ".join(f"[{inline_md_to_typst(c, False)}]" for c in r) + ",")
    lines.append("      table.hline(stroke: 1.15pt + black),")
    lines.append("    )")
    if note:
        lines.append("    v(0.25em)")
        lines.append(f'    align(left, text(font: "Times New Roman", size: 7.2pt, fill: luma(55))[{inline_md_to_typst(note, False)}])')
    lines.append("  })")
    lines.append(")")
    return "\n".join(lines)


def build_typst_pdf():
    md_text = MD_FILE.read_text(encoding="utf-8")
    lines = md_text.splitlines()
    title_en = lines[0].lstrip("# ").strip()
    idx_ch1 = next(i for i, l in enumerate(lines) if l.startswith("## 1. Introduction"))
    front = "\n".join(lines[1:idx_ch1])

    m_abs = re.search(r"## Abstract\s*\n\n(.+?)\n\n\*\*Keywords:\*\*\s*(.+?)(?:\n\n---|$)", front, re.S)
    assert m_abs, "Could not parse Abstract/Keywords"
    abs_txt = m_abs.group(1).strip()
    kw_txt = m_abs.group(2).strip()

    typ = [f'''#set document(title: "From Peak zT to Service-Ready Modules: Evaluating Gain Retention Across the Engineering Chain of p-type Bi_xSb_{{2-x}}Te_3 Bulk Thermoelectrics")
#set page(
  paper: "a4",
  margin: (top: 19mm, bottom: 19mm, left: 15.5mm, right: 15.5mm),
  header: context {{
    let p = counter(page).get().first()
    if p > 1 {{
      set text(font: "Times New Roman", size: 7.8pt, fill: luma(85))
      if calc.odd(p) {{
        align(right)[#emph[Gain Retention Across the Engineering Chain of p-type Bi#sub[x]Sb#sub[2−x]Te#sub[3] Bulk Thermoelectrics]]
      }} else {{
        align(left)[#strong[Review Article] | p-type Bi#sub[x]Sb#sub[2−x]Te#sub[3] Bulk Thermoelectrics]
      }}
      v(-0.62em)
      line(length: 100%, stroke: 0.45pt + luma(145))
    }}
  }},
  footer: context {{
    set text(font: "Times New Roman", size: 8.3pt, fill: luma(60))
    align(center)[#counter(page).display()]
  }},
)

#set text(
  font: "Times New Roman",
  size: 9.1pt,
  lang: "en",
  hyphenate: true,
  fill: rgb("#111111"),
)
#set par(justify: true, leading: 0.55em, spacing: 0.54em, first-line-indent: (amount: 1.3em, all: false))
#set math.equation(numbering: "(1)")
#show link: set text(fill: rgb("#1A365D"))

#show heading.where(level: 1): it => {{
  set par(first-line-indent: 0pt)
  v(0.9em, weak: true)
  block(sticky: true, text(font: "Arial", size: 10.6pt, weight: "bold", fill: rgb("#0F172A"), it.body))
  v(0.30em, weak: true)
}}
#show heading.where(level: 2): it => {{
  set par(first-line-indent: 0pt)
  v(0.60em, weak: true)
  block(sticky: true, text(font: "Arial", size: 9.4pt, weight: "bold", fill: rgb("#1E293B"), it.body))
  v(0.20em, weak: true)
}}

// FULL-WIDTH JOURNAL MASTHEAD, TITLE & ABSTRACT
#{{
  set par(first-line-indent: 0pt)
  grid(
    columns: (1fr, 1fr),
    align(left, text(font: "Arial", size: 8.4pt, weight: "bold", fill: rgb("#1D4ED8"))[REVIEW ARTICLE]),
    align(right, text(font: "Arial", size: 8.0pt, fill: luma(85))[Thermoelectric Materials · p-type Bi#sub[x]Sb#sub[2−x]Te#sub[3]]),
  )
  v(-0.4em)
  line(length: 100%, stroke: 1.25pt + rgb("#1D4ED8"))
  v(0.60em)

  align(left, text(font: "Arial", size: 14.4pt, weight: "bold", fill: rgb("#0F172A"))[{inline_md_to_typst(title_en, False)}])
  v(0.42em)
  align(left, text(font: "Times New Roman", size: 9.6pt)[First Author#super[1], Second Author#super[1], and Corresponding Author#super[1, \\*]])
  v(0.14em)
  align(left, text(font: "Times New Roman", size: 8.2pt, fill: luma(80))[#super[1] #emph[[Department & Institution], [City, Postal Code, Country]] #h(0.8em) \\* Corresponding email: #emph[[email\\@institution.edu]]])
  v(0.58em)

  block(width: 100%, fill: rgb("#F8FAFC"), stroke: (top: 0.85pt + luma(160), bottom: 0.85pt + luma(160)), inset: (x: 8.5pt, y: 6.5pt), {{
    set text(font: "Times New Roman", size: 8.45pt)
    set par(leading: 0.50em, spacing: 0.42em, justify: true, first-line-indent: 0pt)
    [#text(font: "Arial", weight: "bold")[Abstract: ]{inline_md_to_typst(abs_txt, False)}]
    parbreak()
    [#text(font: "Arial", weight: "bold")[Keywords: ]{inline_md_to_typst(kw_txt, False)}]
  }})
  v(0.65em)
}}

#show: columns.with(2, gutter: 6.0mm)
''']

    i = idx_ch1
    n = len(lines)
    in_refs = False
    # Pre-extract Fig. 7 block so it anchors cleanly at the top of Section 7 (before References!)
    fig7_typ_block = None
    for idx_l, raw_l in enumerate(lines):
        if "Fig7_Dual_Track_Roadmap_v4" in raw_l and raw_l.strip().startswith("!["):
            cap7 = ""
            k7 = idx_l + 1
            while k7 < n and (lines[k7].strip().startswith("*Fig. ") or lines[k7].strip() == ""):
                cs7 = lines[k7].strip()
                if cs7.startswith("*Fig. "):
                    cap7 = cs7[1:-1] if cs7.startswith("*") and cs7.endswith("*") else cs7
                k7 += 1
            m7 = re.match(r"^(Fig\.\s*\d+\.?)\s*(.+)$", cap7)
            cap7_typ = f'#text(font: "Arial", weight: "bold")[{m7.group(1)}] #h(0.35em){inline_md_to_typst(m7.group(2), False)}' if m7 else inline_md_to_typst(cap7, False)
            fig7_typ_block = f'''#figure(
  placement: top,
  scope: "parent",
  caption: none,
  block(width: 100%, breakable: false, {{
    align(center, image("figures_v4_en/Fig7_Dual_Track_Roadmap_v4.pdf", width: 100%))
    v(0.32em)
    set par(justify: true, leading: 0.45em, first-line-indent: 0pt)
    align(left, text(font: "Times New Roman", size: 7.9pt)[{cap7_typ}])
  }})
)'''
            break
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
                typ.append('#{\n  set text(font: "Times New Roman", size: 7.3pt)\n  set par(leading: 0.42em, spacing: 0.30em, first-line-indent: 0pt, hanging-indent: 2.1em, justify: true)')
            else:
                typ.append(f"\n= {inline_md_to_typst(ht, False)}")
                if ht.startswith("7.") and fig7_typ_block:
                    pass
            i += 1
            continue

        if in_refs:
            m_ref = re.match(r"^\[(\d+)\]\s+(.+)$", s)
            if m_ref:
                rnum, rbody = m_ref.group(1), m_ref.group(2)
                typ.append(f'  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.30em)[\\[{rnum}\\] {inline_md_to_typst(rbody, False)}]')
            i += 1
            continue

        # Standalone Section 1 Positioning Table (no ### Table header)
        if s.startswith("| Review / Benchmark (Year)") or s.startswith("| Review (Year)"):
            tbl_lines = []
            while i < n and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i])
                i += 1
            hdr, rows = parse_md_table(tbl_lines)
            widths = ["13.0%", "15.5%", "13.5%", "14.5%", "13.5%", "13.0%", "17.0%"]
            aligns = "(left, left, left, left, left, left, left)"
            typ.append(build_typst_table(
                r"Box 1. Scope Positioning of This Review Against Recent $\mathrm{Bi}_2\mathrm{Te}_3$ / p-type BST Reviews (2018–2025)",
                "", hdr, rows, widths, aligns, font_size="6.8pt", highlight_last_row=True,
            ))
            continue

        # Named Tables 1, 2, 3
        if s.startswith("### Table "):
            t_en = s[4:].strip()
            i += 1
            while i < n and not lines[i].strip().startswith("|"):
                i += 1
            tbl_lines = []
            while i < n and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i])
                i += 1
            # Capture trailing *Notes:* or *Note:* paragraph if present
            t_note = ""
            j = i
            while j < n and lines[j].strip() == "":
                j += 1
            if j < n and (lines[j].strip().startswith("*Note:") or lines[j].strip().startswith("*Notes:")):
                t_note = lines[j].strip()
                i = j + 1
            hdr, rows = parse_md_table(tbl_lines)
            if "Table 1" in t_en:
                widths = ["12.0%", "16.5%", "6.8%", "9.2%", "8.6%", "10.8%", "9.8%", "8.3%", "18.0%"]
                aligns = "(left, left, left, left, center, center, center, center, left)"
                typ.append(build_typst_table(t_en, t_note, hdr, rows, widths, aligns, font_size="6.5pt"))
            elif "Table 2" in t_en:
                widths = ["13.5%", "11.5%", "12.0%", "16.5%", "17.5%", "20.5%", "8.5%"]
                aligns = "(left, center, center, left, left, left, left)"
                typ.append(build_typst_table(t_en, t_note, hdr, rows, widths, aligns, font_size="6.9pt"))
            elif "Table 3" in t_en:
                widths = ["12.0%", "17.2%", "10.3%", "9.2%", "7.2%", "5.4%", "8.0%", "6.2%", "24.5%"]
                aligns = "(left, left, left, center, center, center, center, center, left)"
                typ.append(build_typst_table(t_en, t_note, hdr, rows, widths, aligns, font_size="6.5pt"))
            else:  # Table 4 (4 columns: Dimension | Reporting | Target | Pitfall)
                widths = ["18.0%", "29.0%", "29.0%", "24.0%"]
                aligns = "(left, left, left, left)"
                typ.append(build_typst_table(t_en, t_note, hdr, rows, widths, aligns, font_size="6.9pt"))
            continue

        if s.startswith("### "):
            typ.append(f"\n== {inline_md_to_typst(s[4:].strip(), False)}")
            i += 1
            continue

        if s.startswith("$$") and s.endswith("$$"):
            eq = s[2:-2].strip()
            typ_eq = latex_to_typst_math(eq, display=True)
            # Keep wide weighted-mobility Eq. (2) cleanly inside the 2-column width
            if len(typ_eq) > 110:
                typ.append(f"\n#text(size: 7.2pt)[$ {typ_eq} $]\n")
            else:
                typ.append(f"\n$ {typ_eq} $\n")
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
                    cap_en = cs[1:-1] if cs.startswith("*") and cs.endswith("*") else cs
                i += 1
            if "Fig7_Dual_Track_Roadmap_v4" in pdf_rel and fig7_typ_block:
                typ.append(fig7_typ_block)
                continue
            m_cap = re.match(r"^(Fig\.\s*\d+\.?)\s*(.+)$", cap_en)
            if m_cap:
                cap_typ = f'#text(font: "Arial", weight: "bold")[{m_cap.group(1)}] #h(0.35em){inline_md_to_typst(m_cap.group(2), False)}'
            else:
                cap_typ = inline_md_to_typst(cap_en, False)
            place_mode = "top" if "Fig7_" in pdf_rel else "auto"
            typ.append(f'''#figure(
  placement: {place_mode},
  scope: "parent",
  caption: none,
  block(width: 100%, breakable: false, {{
    align(center, image("{pdf_rel}", width: 100%))
    v(0.32em)
    set par(justify: true, leading: 0.45em, first-line-indent: 0pt)
    align(left, text(font: "Times New Roman", size: 7.9pt)[{cap_typ}])
  }})
)''')
            continue

        if s.startswith("- "):
            typ.append(f'#block(below: 0.36em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em){inline_md_to_typst(s[2:], True)}])')
            i += 1
            continue

        m_num = re.match(r"^(\d+\.)\s+(.+)$", s)
        if m_num:
            typ.append(f'#block(below: 0.36em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[{m_num.group(1)}]; #h(0.2em){inline_md_to_typst(m_num.group(2), True)}])')
            i += 1
            continue

        typ.append(f"\n{inline_md_to_typst(s, True)}\n")
        i += 1

    if in_refs:
        typ.append("}")

    typ_src = "\n".join(typ)
    TYP_FILE.write_text(typ_src, encoding="utf-8")
    print(f"[Typst v4] Wrote {TYP_FILE.name} ({len(typ_src)} chars)")

    res = subprocess.run(
        ["/opt/homebrew/bin/typst", "compile", "--root", str(ROOT), str(TYP_FILE), str(PDF_FILE)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        print("TYPST COMPILE FAILED:\n", res.stderr)
        raise SystemExit(1)
    if res.stderr.strip():
        print("Typst warnings:\n", res.stderr)

    mb = PDF_FILE.stat().st_size / 1e6
    print(f"[PDF v4 Compiled] {PDF_FILE.name} ({mb:.2f} MB)")
    assert mb < 10.0, f"PDF size {mb:.2f} MB exceeds 10 MB limit!"


if __name__ == "__main__":
    build_typst_pdf()
