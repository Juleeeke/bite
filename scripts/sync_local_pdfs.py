#!/usr/bin/env python3
"""Sync local PDFs in data/raw/pdfs/ with the SQLite papers table (fetching missing DOIs via Crossref/OpenAlex)."""

from __future__ import annotations

import argparse
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd
import pymupdf

from bst_review.config import DEFAULT_DB_PATH, PROCESSED_DATA_DIR, RAW_DATA_DIR, load_search_config
from bst_review.database.manager import DatabaseManager
from bst_review.extraction.pdf_parser import detect_doi_from_filename, detect_doi_from_pdf
from bst_review.literature.classifier import PaperClassifier
from bst_review.literature.clients import CrossrefClient, OpenAlexClient, normalize_doi
from bst_review.literature.retrieve import deduplicate_and_merge


def resolve_pdf_doi(pdf_path: Path, existing_dois: set[str]) -> str | None:
    fn_doi = detect_doi_from_filename(pdf_path)
    if fn_doi and fn_doi in existing_dois:
        return fn_doi
    doc = pymupdf.open(pdf_path)
    try:
        text_doi = detect_doi_from_pdf(doc, fallback_doi=fn_doi, pdf_path=pdf_path)
    finally:
        doc.close()
    if text_doi and text_doi in existing_dois:
        return text_doi
    return fn_doi or text_doi


def fetch_single_doi_metadata(doi: str, oa_client: OpenAlexClient, cr_client: CrossrefClient) -> dict[str, Any] | None:
    records: list[dict[str, Any]] = []
    # 1. Crossref
    try:
        cr = cr_client.fetch_by_doi(doi)
        if cr:
            records.append(cr)
    except Exception as exc:
        print(f"[WARN] Crossref lookup failed for {doi}: {exc}")

    # 2. OpenAlex direct DOI endpoint
    try:
        payload = oa_client._get_json(f"https://api.openalex.org/works/https://doi.org/{doi}", params={"mailto": oa_client.mailto})
        if payload and payload.get("id"):
            records.append(oa_client._parse_item(payload, query_id="local_pdf_sync"))
    except Exception as exc:
        print(f"[WARN] OpenAlex lookup failed for {doi}: {exc}")

    if not records:
        return None
    merged = deduplicate_and_merge(records)
    return merged[0] if merged else None


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync local PDFs with BST papers table.")
    parser.add_argument("--pdf-dir", type=Path, default=RAW_DATA_DIR / "pdfs")
    parser.add_argument("--db-path", type=Path, default=DEFAULT_DB_PATH)
    args = parser.parse_args()

    cfg = load_search_config()
    api_cfg = cfg["api"]
    oa_client = OpenAlexClient(
        mailto=api_cfg["mailto"],
        user_agent=api_cfg["user_agent"],
        timeout_seconds=api_cfg["timeout_seconds"],
        max_retries=api_cfg["max_retries"],
        backoff_seconds=api_cfg["backoff_seconds"],
        rate_limit_delay=api_cfg["rate_limit_delay_seconds"],
    )
    cr_client = CrossrefClient(
        mailto=api_cfg["mailto"],
        user_agent=api_cfg["user_agent"],
        timeout_seconds=api_cfg["timeout_seconds"],
        max_retries=api_cfg["max_retries"],
        backoff_seconds=api_cfg["backoff_seconds"],
        rate_limit_delay=api_cfg["rate_limit_delay_seconds"],
    )
    classifier = PaperClassifier(cfg)
    db = DatabaseManager(args.db_path)

    with sqlite3.connect(args.db_path) as conn:
        existing_dois = {r[0] for r in conn.execute("SELECT doi FROM papers")}

    pdfs = sorted(list(args.pdf_dir.glob("*.pdf")) + list(args.pdf_dir.glob("*.PDF")))
    pdf_doi_map: list[tuple[Path, str | None]] = []
    missing_dois: list[str] = []

    for pdf in pdfs:
        doi = resolve_pdf_doi(pdf, existing_dois)
        pdf_doi_map.append((pdf, doi))
        if doi and doi not in existing_dois:
            missing_dois.append(doi)

    fetched_records: list[dict[str, Any]] = []
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for doi in sorted(set(missing_dois)):
        meta = fetch_single_doi_metadata(doi, oa_client, cr_client)
        if meta:
            classified = classifier.classify(meta)
            classified["retrieved_at"] = now
            fetched_records.append(classified)
            print(f"[SYNC] Fetched metadata for missing DOI {doi}: {classified.get('title', '')[:80]}")
        else:
            print(f"[WARN] Could not resolve metadata for DOI {doi}")

    upsert_res = {"inserted": 0, "updated": 0, "skipped_no_doi": 0}
    if fetched_records:
        upsert_res = db.upsert_papers_from_df(pd.DataFrame(fetched_records))

    linked = 0
    unlinked: list[str] = []
    with sqlite3.connect(args.db_path) as conn:
        cur = conn.cursor()
        for pdf, doi in pdf_doi_map:
            norm = normalize_doi(doi)
            if not norm:
                unlinked.append(pdf.name)
                continue
            rel_path = str(pdf.relative_to(Path.cwd())) if pdf.is_absolute() and str(pdf).startswith(str(Path.cwd())) else str(pdf)
            cur.execute(
                """
                UPDATE papers
                SET pdf_path = ?,
                    curation_status = CASE WHEN curation_status = 'metadata_only' THEN 'pdf_acquired' ELSE curation_status END,
                    updated_at = ?
                WHERE doi = ?
                """,
                (rel_path, now, norm),
            )
            if cur.rowcount > 0:
                linked += 1
            else:
                unlinked.append(f"{pdf.name} (doi={norm})")
        conn.commit()

    db.export_csv_snapshots(PROCESSED_DATA_DIR)
    print(
        json.dumps(
            {
                "total_pdfs": len(pdfs),
                "missing_dois_fetched": len(fetched_records),
                "upsert_res": upsert_res,
                "linked_in_db": linked,
                "unlinked": unlinked,
                "db_stats": db.summary_stats(),
            },
            indent=2,
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
