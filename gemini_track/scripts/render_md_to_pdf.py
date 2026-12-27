#!/usr/bin/env python3
"""Render Markdown architecture blueprint into a publication-grade academic PDF.

Pipeline:
  Markdown -> Pandoc HTML5 (standalone + custom print-optimized CSS) -> Headless Chrome --print-to-pdf.
Supports native macOS CJK typography (PingFang SC / Songti SC), crisp tables, callouts,
and high-DPI embedded matplotlib figures with automatic base-path resolution.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

CHROME_BIN = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
PANDOC_BIN = shutil.which("pandoc") or "/opt/homebrew/bin/pandoc"

ACADEMIC_CSS_TEMPLATE = """
@page {
  size: A4 portrait;
  margin: 18mm 15mm 18mm 15mm;
  @top-left {
    content: "__HEADER_LEFT__";
    font-family: "PingFang SC", "Helvetica Neue", Arial, sans-serif;
    font-size: 7.6pt;
    color: #7f8c8d;
  }
  @top-right {
    content: "__HEADER_RIGHT__";
    font-family: "PingFang SC", "Helvetica Neue", Arial, sans-serif;
    font-size: 7.6pt;
    color: #7f8c8d;
  }
  @bottom-center {
    content: counter(page) " / " counter(pages);
    font-family: "PingFang SC", "Helvetica Neue", Arial, sans-serif;
    font-size: 8.5pt;
    color: #7f8c8d;
  }
}

header#title-block-header { display: none; }

* { box-sizing: border-box; }

body {
  font-family: "PingFang SC", "Hiragino Sans GB", "Songti SC", "Helvetica Neue", Arial, sans-serif;
  font-size: 9.5pt;
  line-height: 1.66;
  color: #1f2937;
  max-width: 100%;
  margin: 0;
  padding: 0;
}

h1 {
  font-size: 16pt;
  line-height: 1.34;
  color: #0f2c4c;
  border-bottom: 2.4px solid #1b4f72;
  padding-bottom: 8px;
  margin-top: 0;
  margin-bottom: 10px;
  letter-spacing: 0.2px;
}

h2 {
  font-size: 12.2pt;
  color: #154360;
  border-left: 4px solid #1f618d;
  padding-left: 9px;
  margin-top: 18px;
  margin-bottom: 8px;
  page-break-after: avoid;
  break-after: avoid;
}

h3 {
  font-size: 10.4pt;
  color: #1f4e79;
  margin-top: 13px;
  margin-bottom: 5px;
  page-break-after: avoid;
  break-after: avoid;
}

p {
  margin: 5px 0 8px 0;
  text-align: justify;
}

.subtitle-en {
  font-size: 11.2pt;
  font-weight: 600;
  color: #24527a;
  line-height: 1.38;
  margin: -4px 0 10px 0;
  text-align: left;
}

.meta-strip {
  font-size: 8.3pt;
  color: #4b5563;
  background: #f3f6f9;
  border: 0.6px solid #d5dfe8;
  border-radius: 4px;
  padding: 7px 11px;
  margin: 8px 0 12px 0;
  line-height: 1.5;
}

.abstract-box {
  background: #f6f9fc;
  border-top: 2px solid #1b4f72;
  border-bottom: 1.5px solid #1b4f72;
  padding: 10px 14px;
  margin: 10px 0 14px 0;
  font-size: 9.1pt;
  line-height: 1.62;
}

.eq-box {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #fafcfd;
  border-left: 2.5px solid #5d8aa8;
  padding: 6px 12px;
  margin: 8px 0 10px 0;
  font-family: "Times New Roman", "Songti SC", Georgia, serif;
  font-size: 10.2pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

.eq-formula {
  flex: 1;
  text-align: center;
}

.eq-num {
  font-family: "PingFang SC", "Helvetica Neue", Arial, sans-serif;
  font-size: 8.5pt;
  color: #566573;
  margin-left: 12px;
}

.fig-block {
  margin: 11px 0 13px 0;
  page-break-inside: avoid;
  break-inside: avoid;
}

.fig-caption {
  font-size: 8.3pt;
  line-height: 1.48;
  color: #374151;
  margin-top: 4px;
  text-align: justify;
}

.table-title {
  font-size: 8.8pt;
  font-weight: 600;
  color: #154360;
  margin: 11px 0 4px 0;
  page-break-after: avoid;
  break-after: avoid;
}

.ref-list {
  font-size: 8.0pt;
  line-height: 1.44;
  color: #374151;
}

.ref-list p {
  margin: 2.5px 0;
  padding-left: 24px;
  text-indent: -24px;
  text-align: left;
}

blockquote {
  margin: 10px 0 13px 0;
  padding: 8px 12px;
  background: #f4f8fb;
  border-left: 3.5px solid #2874a6;
  border-radius: 0 4px 4px 0;
  font-size: 8.9pt;
  color: #2c3e50;
}

blockquote p { margin: 2px 0; text-align: left; }

ul, ol {
  margin: 5px 0 9px 0;
  padding-left: 20px;
}

li { margin-bottom: 3.5px; }

code {
  font-family: "SF Mono", Menlo, Consolas, monospace;
  font-size: 8.0pt;
  background: #eef3f7;
  color: #154360;
  padding: 1px 4px;
  border-radius: 3px;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin: 5px 0 12px 0;
  font-size: 7.9pt;
  line-height: 1.40;
  page-break-inside: auto;
}

thead { display: table-header-group; }
tr { page-break-inside: avoid; break-inside: avoid; }

th {
  background: #1b4f72;
  color: #ffffff;
  font-weight: 600;
  text-align: left;
  padding: 5px 5.5px;
  border: 0.5px solid #1b4f72;
}

td {
  padding: 4.5px 5.5px;
  border: 0.5px solid #d5dbdb;
  vertical-align: top;
}

tbody tr:nth-child(even) { background: #f8fafc; }

img {
  display: block;
  max-width: 100%;
  height: auto;
  margin: 6px auto 4px auto;
  border: 0.6px solid #e5e8e8;
  border-radius: 3px;
  page-break-inside: avoid;
  break-inside: avoid;
}

figure {
  margin: 10px 0 12px 0;
  text-align: center;
  page-break-inside: avoid;
  break-inside: avoid;
}

figcaption {
  font-size: 8.3pt;
  color: #566573;
  margin-top: 4px;
  text-align: center;
}

hr {
  border: none;
  border-top: 1px solid #d5d8dc;
  margin: 12px 0;
}

em { color: #34495e; }
"""


def render_md_to_pdf(
    md_path: Path,
    pdf_path: Path,
    header_left: str = "p-Type BiₓSb₂₋ₓTe₃ Thermoelectric Review Blueprint",
    header_right: str = "Gemini Track (gemini_track/)",
) -> Path:
    md_path = md_path.resolve()
    pdf_path = pdf_path.resolve()
    pdf_path.parent.mkdir(parents=True, exist_ok=True)

    css_text = (
        ACADEMIC_CSS_TEMPLATE
        .replace("__HEADER_LEFT__", header_left.replace('"', '\\"'))
        .replace("__HEADER_RIGHT__", header_right.replace('"', '\\"'))
    )

    with tempfile.TemporaryDirectory(prefix="md2pdf_") as tmp:
        tmp_dir = Path(tmp)
        css_path = tmp_dir / "style.css"
        html_path = tmp_dir / "doc.html"
        css_path.write_text(css_text, encoding="utf-8")

        # Use pandoc to generate clean HTML5, embedding local figures as data URIs
        subprocess.run(
            [
                PANDOC_BIN,
                str(md_path),
                "-f",
                "gfm+raw_html",
                "-t",
                "html5",
                "--standalone",
                "--embed-resources",
                f"--resource-path={md_path.parent}",
                "--css",
                str(css_path),
                "--metadata",
                f"title={md_path.stem}",
                "-o",
                str(html_path),
            ],
            check=True,
        )

        # Render HTML -> PDF via headless Google Chrome (suppress browser default header/footer)
        subprocess.run(
            [
                str(CHROME_BIN),
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_path}",
                html_path.as_uri(),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )

    assert pdf_path.is_file() and pdf_path.stat().st_size > 10_000, "PDF rendering failed!"
    return pdf_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Markdown document to publication-grade PDF.")
    parser.add_argument("md_path", type=Path)
    parser.add_argument("pdf_path", type=Path)
    parser.add_argument("--header-left", default="p-Type BiₓSb₂₋ₓTe₃ Thermoelectric Review Blueprint")
    parser.add_argument("--header-right", default="Gemini Track (gemini_track/)")
    args = parser.parse_args()
    out = render_md_to_pdf(args.md_path, args.pdf_path, args.header_left, args.header_right)
    print(f"Rendered PDF: {out} ({out.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
