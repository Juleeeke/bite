"""PDF text, caption, table, and property-snippet extractor with page/figure/table provenance."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import pymupdf
import pdfplumber

from bst_review.literature.clients import normalize_doi

DOI_INLINE_RE = re.compile(r"\b(10\.\d{4,9}/[-._;()/:A-Za-z0-9]+)\b")
FIG_CAPTION_RE = re.compile(r"((?:Fig\.|Figure)\s*[S]?\d+[a-zA-Z]?\b[^\n]{0,240})", re.IGNORECASE)
TABLE_CAPTION_RE = re.compile(r"((?:Table|Tab\.)\s*[S]?\d+\b[^\n]{0,240})", re.IGNORECASE)

PROPERTY_PATTERNS: dict[str, re.Pattern[str]] = {
    "zt": re.compile(r"\bZT\s*(?:max|avg|average|peak)?\s*(?:of|=|≈|~|reaches?|up to)?\s*\d+(?:\.\d+)?", re.IGNORECASE),
    "power_factor": re.compile(
        r"(?:power\s+factor|PF)\s*(?:of|=|≈|~|reaches?)?\s*\d+(?:\.\d+)?\s*(?:mW|µW|uW|μW)", re.IGNORECASE
    ),
    "seebeck": re.compile(
        r"(?:Seebeck\s+coefficient|thermopower)\s*(?:of|=|≈|~)?\s*[-+]?\d+(?:\.\d+)?\s*(?:µV|uV|μV)", re.IGNORECASE
    ),
    "thermal_conductivity": re.compile(
        r"(?:thermal\s+conductivity|κ_?L|κ_?tot|κ)\s*(?:of|=|≈|~)?\s*\d+(?:\.\d+)?\s*W\s*[·\s/]*m", re.IGNORECASE
    ),
    "mechanical": re.compile(
        r"(?:Vickers\s+hardness|hardness|compressive\s+strength|flexural\s+strength|fracture\s+toughness|Young'?s\s+modulus)"
        r"[^\n.;]{0,80}(?:\d+(?:\.\d+)?\s*(?:HV|GPa|MPa))",
        re.IGNORECASE,
    ),
    "anisotropy_direction": re.compile(
        r"(?:parallel\s+to|perpendicular\s+to|in-plane|out-of-plane|Lotgering\s+factor|pressing\s+direction|growth\s+direction)"
        r"[^\n.;]{0,90}",
        re.IGNORECASE,
    ),
}


# Some journal issue scans contain part of a different paper on each edge.
# Only trim when both closing DOI anchors are present, in order.
ISSUE_BOUNDARIES = {
    "10.1126/science.aaa4166": "10.1126/science.1257340",
    "10.1126/science.1156446": "10.1126/science.1155140",
}


def detect_doi_from_filename(pdf_path: Path) -> str | None:
    """Detect DOI encoded in filename such as BST_2025_10.1038_s41467-025-62611-2.pdf."""
    m = re.search(r"(10\.\d{4,9})_(.+?)(?:_扫描版|_机构存档稿|_作者稿|_arXiv预印本)?\.pdf$", pdf_path.name, flags=re.IGNORECASE)
    if not m:
        return None
    prefix, suffix = m.group(1), m.group(2)
    return normalize_doi(f"{prefix}/{suffix}")


def detect_doi_from_pdf(doc: pymupdf.Document, fallback_doi: str | None = None, pdf_path: Path | None = None) -> str | None:
    """Detect normalized DOI from PDF metadata, first three pages, or filename."""
    expected = normalize_doi(fallback_doi)
    filename_doi = detect_doi_from_filename(pdf_path) if pdf_path else None
    expected = expected or filename_doi
    # Issue scans may open with the preceding article’s closing DOI.
    if expected and filename_doi == expected and expected.startswith("10.1126/science."):
        for page in doc:
            if any(normalize_doi(hit) == expected for hit in DOI_INLINE_RE.findall(page.get_text())):
                return expected
    meta = doc.metadata or {}
    for val in meta.values():
        if isinstance(val, str):
            m = DOI_INLINE_RE.search(val)
            if m:
                norm = normalize_doi(m.group(1))
                if norm and norm != "10.1039/x0xx00000x":
                    return norm

    for page_idx in range(min(3, len(doc))):
        text = doc[page_idx].get_text("text") or ""
        m = DOI_INLINE_RE.search(text)
        if m:
            norm = normalize_doi(m.group(1))
            if norm and norm != "10.1039/x0xx00000x":
                return norm

    if pdf_path is not None:
        fn_doi = detect_doi_from_filename(pdf_path)
        if fn_doi:
            if expected and fn_doi == expected.replace("/", "_").replace("_", "/", 1):
                return expected
            return fn_doi

    return normalize_doi(fallback_doi)


def extract_pdf_evidence(pdf_path: Path, fallback_doi: str | None = None) -> dict[str, Any]:
    """Extract page-anchored captions, tables, and candidate property snippets from a PDF."""
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    doc = pymupdf.open(pdf_path)
    doi = detect_doi_from_pdf(doc, fallback_doi=fallback_doi, pdf_path=pdf_path)
    num_pages = len(doc)

    figures: list[dict[str, Any]] = []
    tables_captions: list[dict[str, Any]] = []
    property_snippets: list[dict[str, Any]] = []

    page_texts = [page.get_text("text") or "" for page in doc]
    previous = ISSUE_BOUNDARIES.get(doi)
    partial_pages = set()
    if previous and previous in page_texts[0] and any(doi in t for t in page_texts[1:]):
        page_texts[0] = page_texts[0].split(previous, 1)[1]
        end = next(i for i, text in enumerate(page_texts[1:], 1) if doi in text)
        page_texts[end] = page_texts[end].split(doi, 1)[0]
        page_texts = page_texts[:end + 1]
        partial_pages = {1, end + 1}

    for page_num, text in enumerate(page_texts, 1):
        flat_text = re.sub(r"[ \t]+", " ", text)

        for match in FIG_CAPTION_RE.finditer(flat_text):
            figures.append(
                {
                    "doi": doi,
                    "source_page": f"p. {page_num}",
                    "caption": match.group(1).strip(),
                }
            )

        for match in TABLE_CAPTION_RE.finditer(flat_text):
            tables_captions.append(
                {
                    "doi": doi,
                    "source_page": f"p. {page_num}",
                    "caption": match.group(1).strip(),
                }
            )

        for prop_name, pattern in PROPERTY_PATTERNS.items():
            for match in pattern.finditer(flat_text):
                start = max(0, match.start() - 80)
                end = min(len(flat_text), match.end() + 100)
                snippet = re.sub(r"\s+", " ", flat_text[start:end]).strip()
                property_snippets.append(
                    {
                        "doi": doi,
                        "source_page": f"p. {page_num}",
                        "property_category": prop_name,
                        "matched_text": match.group(0).strip(),
                        "context_snippet": snippet,
                        "verification_status": "unverified",
                    }
                )
    doc.close()

    # Extract raw tables via pdfplumber with exact page provenance
    extracted_tables: list[dict[str, Any]] = []
    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            if page_num in partial_pages or page_num > len(page_texts):
                continue
            raw_tables = page.extract_tables() or []
            for t_idx, raw_table in enumerate(raw_tables, start=1):
                cleaned_rows = [
                    [(cell.strip() if isinstance(cell, str) else "") for cell in row]
                    for row in raw_table
                    if any(cell and str(cell).strip() for cell in row)
                ]
                if len(cleaned_rows) >= 2:
                    extracted_tables.append(
                        {
                            "doi": doi,
                            "source_page": f"p. {page_num}",
                            "table_index_on_page": t_idx,
                            "rows": cleaned_rows,
                        }
                    )

    return {
        "pdf_filename": pdf_path.name,
        "pdf_path": str(pdf_path),
        "doi": doi,
        "num_pages": num_pages,
        "figures": figures,
        "table_captions": tables_captions,
        "extracted_tables": extracted_tables,
        "property_snippets": property_snippets,
    }


def save_evidence_json(evidence: dict[str, Any], out_path: Path) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(evidence, indent=2, ensure_ascii=False), encoding="utf-8")
    return out_path
