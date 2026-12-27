#!/usr/bin/env python3
"""
Nature Communications-Styled Academic PDF Renderer & Quality Gate Auditor.

Pipeline:
  Markdown (GFM + raw HTML) -> Pandoc HTML5 -> Headless Chrome --print-to-pdf.
Inspired directly by Nature Communications 2025 typography (Candolfi et al. 2025;
Zhou et al. 2025; Liu et al. 2025): coral masthead bar, clean sans-serif hierarchy,
three-line booktabs tables, crisp figure captions, zero stray Markdown/LaTeX markup.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import pymupdf

CHROME_BIN = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
PANDOC_BIN = shutil.which("pandoc") or "/opt/homebrew/bin/pandoc"

NC_CSS_TEMPLATE = """
@page {
  size: A4 portrait;
  margin: 18mm 15mm 18mm 15mm;
  @top-left {
    content: "__HEADER_LEFT__";
    font-family: "Helvetica Neue", "PingFang SC", Arial, sans-serif;
    font-size: 7.5pt;
    font-weight: 600;
    color: #374151;
    border-bottom: 0.5pt solid #cbd5e1;
    padding-bottom: 3pt;
    margin-bottom: 6pt;
  }
  @top-right {
    content: "__HEADER_RIGHT__";
    font-family: "Helvetica Neue", "PingFang SC", Arial, sans-serif;
    font-size: 7.4pt;
    color: #0072B2;
    border-bottom: 0.5pt solid #cbd5e1;
    padding-bottom: 3pt;
    margin-bottom: 6pt;
  }
  @bottom-left {
    content: "__FOOTER_LEFT__";
    font-family: "Helvetica Neue", "PingFang SC", Arial, sans-serif;
    font-size: 7.4pt;
    color: #0072B2;
    border-top: 0.6pt solid #0072B2;
    padding-top: 3pt;
  }
  @bottom-right {
    content: counter(page);
    font-family: "Helvetica Neue", "PingFang SC", Arial, sans-serif;
    font-size: 8.2pt;
    font-weight: 700;
    color: #111827;
    border-top: 0.6pt solid #0072B2;
    padding-top: 3pt;
  }
}

@page :first {
  @top-left { content: none; border: none; }
  @top-right { content: none; border: none; }
}

header#title-block-header { display: none; }
* { box-sizing: border-box; }

body {
  font-family: "Helvetica Neue", "PingFang SC", "Hiragino Sans GB", Arial, sans-serif;
  font-size: 9.2pt;
  line-height: 1.58;
  color: #1f2937;
  margin: 0;
  padding: 0;
}

.nc-masthead {
  border-top: 3.5px solid #D14124;
  padding-top: 6px;
  margin-bottom: 10px;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  border-bottom: 0.75px solid #cbd5e1;
  padding-bottom: 5px;
}
.nc-journal {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 13.5pt;
  font-weight: 700;
  color: #111827;
  letter-spacing: -0.3px;
}
.nc-badge-row {
  display: flex;
  justify-content: space-between;
  font-size: 8.2pt;
  margin-bottom: 6px;
}
.nc-badge {
  font-weight: 700;
  color: #111827;
}
.nc-doi {
  color: #0072B2;
  font-weight: 600;
}

h1 {
  font-size: 16.5pt;
  line-height: 1.24;
  color: #111827;
  font-weight: 800;
  margin: 4px 0 6px 0;
  letter-spacing: -0.25px;
}

.subtitle-zh {
  font-size: 11.0pt;
  font-weight: 600;
  color: #1B365D;
  line-height: 1.38;
  margin: 0 0 10px 0;
}

.nc-front-grid {
  display: grid;
  grid-template-columns: 27% 70%;
  gap: 3%;
  border-top: 0.8px solid #94a3b8;
  border-bottom: 1.2px solid #1B365D;
  padding: 9px 0 10px 0;
  margin-bottom: 13px;
}
.nc-meta-col {
  font-size: 7.7pt;
  line-height: 1.48;
  color: #475569;
  border-right: 0.6px solid #e2e8f0;
  padding-right: 8px;
}
.nc-meta-col p { margin: 0 0 5px 0; text-align: left; }
.nc-abstract-col {
  font-size: 8.9pt;
  line-height: 1.56;
  color: #111827;
  text-align: justify;
}
.nc-abstract-col p { margin: 0 0 6px 0; }

h2 {
  font-size: 11.8pt;
  font-weight: 700;
  color: #111827;
  border-bottom: 1.2px solid #cbd5e1;
  padding-bottom: 3px;
  margin-top: 15px;
  margin-bottom: 7px;
  page-break-after: avoid;
  break-after: avoid;
}

h3 {
  font-size: 9.8pt;
  font-weight: 700;
  color: #1B365D;
  margin-top: 11px;
  margin-bottom: 4px;
  page-break-after: avoid;
  break-after: avoid;
}

p {
  margin: 4px 0 7px 0;
  text-align: justify;
}

.eq-box {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #f8fafc;
  border-left: 2.5px solid #0072B2;
  padding: 5px 12px;
  margin: 7px 0 9px 0;
  font-family: "Times New Roman", Georgia, "Songti SC", serif;
  font-size: 9.8pt;
  page-break-inside: avoid;
  break-inside: avoid;
}
.eq-formula { flex: 1; text-align: center; }
.eq-num { font-family: "Helvetica Neue", Arial, sans-serif; font-size: 8.2pt; color: #475569; margin-left: 10px; }

.fig-block {
  margin: 10px 0 12px 0;
  page-break-inside: avoid;
  break-inside: avoid;
}
.fig-block img {
  display: block;
  width: 100%;
  height: auto;
  margin: 0 auto 4px auto;
  border: 0.4px solid #e2e8f0;
}
.fig-caption {
  font-size: 8.0pt;
  line-height: 1.45;
  color: #334155;
  text-align: justify;
}

.table-title {
  font-size: 8.6pt;
  font-weight: 700;
  color: #111827;
  margin: 10px 0 4px 0;
  page-break-after: avoid;
  break-after: avoid;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin: 3px 0 11px 0;
  font-size: 7.6pt;
  line-height: 1.38;
  border-top: 1.4px solid #111827;
  border-bottom: 1.4px solid #111827;
}
thead { display: table-header-group; }
tr { page-break-inside: avoid; break-inside: avoid; }
th {
  background: #ECEAE4;
  color: #111827;
  font-weight: 700;
  text-align: left;
  padding: 4.5px 5px;
  border-bottom: 0.9px solid #475569;
}
td {
  padding: 4px 5px;
  border-bottom: 0.4px solid #e2e8f0;
  vertical-align: top;
}
tbody tr:nth-child(even) { background: #FAF9F6; }

blockquote {
  margin: 8px 0 10px 0;
  padding: 7px 11px;
  background: #f8fafc;
  border-left: 3px solid #D14124;
  font-size: 8.5pt;
  color: #334155;
}
blockquote p { margin: 2px 0; text-align: left; }

ul, ol { margin: 4px 0 8px 0; padding-left: 19px; }
li { margin-bottom: 3px; }

code {
  font-family: "SF Mono", Menlo, Consolas, monospace;
  font-size: 7.8pt;
  background: #f1f5f9;
  color: #1B365D;
  padding: 0.5px 3.5px;
  border-radius: 2.5px;
}

.ref-list {
  font-size: 7.5pt;
  line-height: 1.38;
  color: #334155;
}
.ref-list p {
  margin: 2px 0;
  padding-left: 22px;
  text-indent: -22px;
  text-align: left;
}
.compact-table { page-break-inside: avoid; break-inside: avoid; }
.page-break { page-break-before: always; break-before: page; }
"""


def audit_pdf_text(pdf_path: Path) -> dict[str, int]:
    doc = pymupdf.open(pdf_path)
    full_txt = "\n".join(pg.get_text("text") for pg in doc)
    pages = len(doc)
    doc.close()
    stray_dbl_star = len(re.findall(r"\*\*", full_txt))
    stray_dollar = len(re.findall(r"\$", full_txt))
    # Count stray single asterisks excluding valid physical notation like m*, m*0, *, ★, and footnote markers
    cleaned = re.sub(r"m\*", "", full_txt)
    cleaned = re.sub(r"p\s*<\s*0\.\d+\*+", "", cleaned)
    stray_star = len(re.findall(r"(?<!\w)\*(?!\s|$)", cleaned))
    return {
        "pages": pages,
        "stray_double_asterisk": stray_dbl_star,
        "stray_dollar": stray_dollar,
        "stray_single_asterisk": stray_star,
    }


def render_md_to_nc_pdf(
    md_path: Path,
    pdf_path: Path,
    header_left: str,
    header_right: str,
    footer_left: str,
) -> dict[str, int]:
    css = (
        NC_CSS_TEMPLATE
        .replace("__HEADER_LEFT__", header_left)
        .replace("__HEADER_RIGHT__", header_right)
        .replace("__FOOTER_LEFT__", footer_left)
    )
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        css_file = tmp / "nc_style.css"
        html_file = tmp / "doc.html"
        css_file.write_text(css, encoding="utf-8")

        # Rewrite relative image paths to absolute file:// paths relative to md_path.parent
        md_text = md_path.read_text(encoding="utf-8")
        base_dir = md_path.parent.resolve()

        def fix_img_src(match: re.Match) -> str:
            pre, src, post = match.group(1), match.group(2), match.group(3)
            if src.startswith(("http://", "https://", "file://", "/")):
                p = Path(src.replace("file://", "")) if src.startswith("file://") else Path(src)
                if not src.startswith(("http://", "https://")):
                    return f"{pre}file://{p.resolve()}{post}"
                return match.group(0)
            abs_p = (base_dir / src).resolve()
            if not abs_p.exists():
                raise FileNotFoundError(f"Missing embedded image: {abs_p}")
            return f"{pre}file://{abs_p}{post}"

        md_fixed = re.sub(r'(<img[^>]*src=["\'])([^"\']+)(["\'])', fix_img_src, md_text)
        md_tmp = tmp / "input.md"
        md_tmp.write_text(md_fixed, encoding="utf-8")

        subprocess.run(
            [
                PANDOC_BIN,
                str(md_tmp),
                "-f", "gfm+raw_html",
                "-t", "html5",
                "--standalone",
                f"--css={css_file}",
                "-o", str(html_file),
            ],
            check=True,
        )

        subprocess.run(
            [
                str(CHROME_BIN),
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                "--allow-file-access-from-files",
                f"--print-to-pdf={pdf_path.resolve()}",
                "--no-pdf-header-footer",
                f"file://{html_file.resolve()}",
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

    audit = audit_pdf_text(pdf_path)
    print(f"Rendered {pdf_path.name}: {audit['pages']} pages | audit={audit}")
    return audit


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("md", type=Path)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--hl", default="Article")
    ap.add_argument("--hr", default="p-Type BST Paired Metrology Audit (2008–2026)")
    ap.add_argument("--fl", default="Nature Communications-Format Audit Manuscript | Verified 71-PDF Corpus")
    args = ap.parse_args()
    render_md_to_nc_pdf(args.md, args.pdf, args.hl, args.hr, args.fl)
