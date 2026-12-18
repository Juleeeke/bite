#!/usr/bin/env python3
"""Extract page-anchored captions, tables, and review workbooks from PDF files."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from bst_review.config import INTERIM_DATA_DIR, RAW_DATA_DIR
from bst_review.extraction.review_workflow import build_review_workbook_from_pdf


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract candidate evidence and build human review sheets from PDFs.")
    parser.add_argument("--pdf", type=Path, default=None, help="Single PDF path to extract.")
    parser.add_argument("--pdf-dir", type=Path, default=RAW_DATA_DIR / "pdfs", help="Directory containing PDF files.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=INTERIM_DATA_DIR / "pdf_extraction",
        help="Output directory for evidence JSON and review XLSX.",
    )
    parser.add_argument("--doi", type=str, default=None, help="Optional fallback DOI (only for --pdf).")
    args = parser.parse_args()

    pdf_files = [args.pdf] if args.pdf else sorted(list(args.pdf_dir.glob("*.pdf")) + list(args.pdf_dir.glob("*.PDF")))
    if not pdf_files:
        print(
            json.dumps(
                {
                    "status": "no_pdfs_found",
                    "pdf_dir": str(args.pdf_dir),
                    "hint": "Place legally acquired paper PDFs in data/raw/pdfs/ and re-run this script.",
                },
                indent=2,
                ensure_ascii=False,
            )
        )
        return

    results = []
    for pdf_path in pdf_files:
        res = build_review_workbook_from_pdf(
            pdf_path=pdf_path,
            output_dir=args.output_dir,
            fallback_doi=args.doi if args.pdf else None,
        )
        results.append(res)

    print(json.dumps({"processed": len(results), "results": results}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
