"""End-to-end literature retrieval pipeline using OpenAlex and Crossref with DOI deduplication."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd

from bst_review.config import INTERIM_DATA_DIR, RAW_DATA_DIR, load_search_config
from bst_review.literature.classifier import PaperClassifier
from bst_review.literature.clients import CrossrefClient, OpenAlexClient, normalize_doi


def _title_year_key(record: dict[str, Any]) -> str:
    title = (record.get("title") or "").strip().lower()
    title_clean = "".join(ch for ch in title if ch.isalnum())
    year = str(record.get("pub_year") or "")
    return f"title_year::{title_clean[:120]}::{year}"


def deduplicate_and_merge(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Deduplicate papers by normalized DOI (fallback title+year) and merge metadata."""
    merged: dict[str, dict[str, Any]] = {}

    for rec in records:
        doi = normalize_doi(rec.get("doi"))
        rec = dict(rec)
        rec["doi"] = doi
        key = f"doi::{doi}" if doi else _title_year_key(rec)
        if not key or key == "title_year::::":
            continue

        if key not in merged:
            entry = dict(rec)
            entry["source_apis"] = rec.get("source_api", "")
            entry["matched_queries"] = rec.get("query_id", "")
            merged[key] = entry
        else:
            existing = merged[key]
            # Merge source APIs and matched query IDs
            apis = set(filter(None, existing.get("source_apis", "").split(";")))
            if rec.get("source_api"):
                apis.add(rec["source_api"])
            existing["source_apis"] = ";".join(sorted(apis))

            qids = set(filter(None, existing.get("matched_queries", "").split(";")))
            if rec.get("query_id"):
                qids.add(rec["query_id"])
            existing["matched_queries"] = ";".join(sorted(qids))

            # Prefer non-empty / richer metadata fields
            for field in (
                "openalex_id",
                "title",
                "authors",
                "first_author",
                "journal",
                "pub_date",
                "volume",
                "issue",
                "pages",
                "oa_url",
                "doc_type",
            ):
                if not existing.get(field) and rec.get(field):
                    existing[field] = rec[field]

            # Prefer longer abstract
            if len(str(rec.get("abstract") or "")) > len(str(existing.get("abstract") or "")):
                existing["abstract"] = rec["abstract"]

            # Take max citation count
            c_old = existing.get("cited_by_count")
            c_new = rec.get("cited_by_count")
            if c_new is not None and (c_old is None or int(c_new) > int(c_old)):
                existing["cited_by_count"] = int(c_new)

            # Open access flag OR
            existing["is_open_access"] = bool(existing.get("is_open_access") or rec.get("is_open_access"))

            # Prefer non-null pub_year
            if existing.get("pub_year") is None and rec.get("pub_year") is not None:
                existing["pub_year"] = rec["pub_year"]

    return list(merged.values())


def _write_jsonl(path: Path, items: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        for item in items:
            fh.write(json.dumps(item, ensure_ascii=False) + "\n")


def run_retrieval(
    include_recent: bool = True,
    include_foundational: bool = True,
    only_relevant: bool = True,
    max_per_query_override: int | None = None,
) -> dict[str, Any]:
    """Execute systematic literature retrieval from OpenAlex & Crossref."""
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

    retrieved_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    all_raw_records: list[dict[str, Any]] = []
    api_errors: list[str] = []

    def _run_block(
        block_cfg: dict[str, Any],
        sort_oa: str,
        sort_cr: str,
        use_title_abstract_filter: bool = False,
    ) -> None:
        y_start = int(block_cfg["year_start"])
        y_end = int(block_cfg["year_end"])
        oa_limit = max_per_query_override or int(block_cfg["per_query_limit_openalex"])
        cr_limit = max_per_query_override or int(block_cfg["per_query_limit_crossref"])

        for q in block_cfg["queries"]:
            qid = q["id"]
            # OpenAlex
            try:
                oa_parsed, oa_raw = oa_client.search_works(
                    search_query=q["openalex_search"],
                    year_start=y_start,
                    year_end=y_end,
                    max_results=oa_limit,
                    sort=sort_oa,
                    query_id=qid,
                    use_title_abstract_filter=use_title_abstract_filter,
                )
                _write_jsonl(RAW_DATA_DIR / "openalex" / f"{qid}.jsonl", oa_raw)
                all_raw_records.extend(oa_parsed)
                print(f"[OpenAlex] {qid}: fetched {len(oa_parsed)} records ({y_start}-{y_end})")
            except Exception as exc:
                msg = f"OpenAlex error for {qid}: {exc}"
                api_errors.append(msg)
                print(f"[WARN] {msg}")

            # Crossref
            try:
                cr_parsed, cr_raw = cr_client.search_works(
                    query=q["crossref_query"],
                    year_start=y_start,
                    year_end=y_end,
                    max_results=cr_limit,
                    sort=sort_cr,
                    query_id=qid,
                )
                _write_jsonl(RAW_DATA_DIR / "crossref" / f"{qid}.jsonl", cr_raw)
                all_raw_records.extend(cr_parsed)
                print(f"[Crossref] {qid}: fetched {len(cr_parsed)} records ({y_start}-{y_end})")
            except Exception as exc:
                msg = f"Crossref error for {qid}: {exc}"
                api_errors.append(msg)
                print(f"[WARN] {msg}")

    if include_recent:
        _run_block(
            cfg["recent_queries"],
            sort_oa="relevance_score:desc",
            sort_cr="relevance",
            use_title_abstract_filter=False,
        )
    if include_foundational:
        _run_block(
            cfg["foundational_queries"],
            sort_oa="cited_by_count:desc",
            sort_cr="relevance",
            use_title_abstract_filter=True,
        )

    INTERIM_DATA_DIR.mkdir(parents=True, exist_ok=True)
    raw_df = pd.DataFrame(all_raw_records)
    raw_csv = INTERIM_DATA_DIR / "retrieved_papers_raw.csv"
    raw_df.to_csv(raw_csv, index=False)

    dedup_records = deduplicate_and_merge(all_raw_records)
    classifier = PaperClassifier(cfg)
    classified = []
    for rec in dedup_records:
        c = classifier.classify(rec)
        c["retrieved_at"] = retrieved_at
        classified.append(c)

    dedup_df = pd.DataFrame(classified)
    if not dedup_df.empty:
        # Require valid DOI for curated table or retain with clear flag; sort by era, year, citations
        dedup_df = dedup_df.sort_values(
            by=["is_relevant", "era_category", "pub_year", "cited_by_count"],
            ascending=[False, True, False, False],
            na_position="last",
        ).reset_index(drop=True)

    dedup_all_csv = INTERIM_DATA_DIR / "retrieved_papers_dedup_all.csv"
    dedup_df.to_csv(dedup_all_csv, index=False)

    if only_relevant and not dedup_df.empty:
        curated_df = dedup_df[dedup_df["is_relevant"] & dedup_df["doi"].notna()].copy()
    else:
        curated_df = dedup_df[dedup_df["doi"].notna()].copy() if not dedup_df.empty else dedup_df

    curated_csv = INTERIM_DATA_DIR / "retrieved_papers_dedup.csv"
    curated_df.to_csv(curated_csv, index=False)

    summary = {
        "retrieved_at": retrieved_at,
        "raw_records_count": len(raw_df),
        "dedup_all_count": len(dedup_df),
        "curated_relevant_with_doi_count": len(curated_df),
        "recent_2021_2026_count": int((curated_df["era_category"] == "recent_2021_2026").sum()) if not curated_df.empty else 0,
        "foundational_classic_count": int((curated_df["era_category"] == "foundational_classic").sum()) if not curated_df.empty else 0,
        "historical_other_count": int((curated_df["era_category"] == "historical_other").sum()) if not curated_df.empty else 0,
        "material_form_counts": curated_df["material_form_primary"].value_counts().to_dict() if not curated_df.empty else {},
        "api_errors": api_errors,
        "outputs": {
            "raw_csv": str(raw_csv),
            "dedup_all_csv": str(dedup_all_csv),
            "curated_csv": str(curated_csv),
        },
    }
    summary_path = INTERIM_DATA_DIR / "retrieval_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Retrieve P-type Bi_xSb_{2-x}Te_3 literature from OpenAlex & Crossref.")
    parser.add_argument("--no-recent", action="store_true", help="Skip 2021-2026 queries.")
    parser.add_argument("--no-foundational", action="store_true", help="Skip pre-2021 foundational classic queries.")
    parser.add_argument("--include-low-relevance", action="store_true", help="Keep low-relevance records in curated output.")
    parser.add_argument("--max-per-query", type=int, default=None, help="Override per-query result limit.")
    args = parser.parse_args()

    summary = run_retrieval(
        include_recent=not args.no_recent,
        include_foundational=not args.no_foundational,
        only_relevant=not args.include_low_relevance,
        max_per_query_override=args.max_per_query,
    )
    print("\n=== Retrieval Summary ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
