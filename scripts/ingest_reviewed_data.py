#!/usr/bin/env python3
"""Ingest human-reviewed Sample & Measurement sheets (XLSX or CSV) into SQLite DB and run validation."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from bst_review.config import DEFAULT_DB_PATH
from bst_review.extraction.review_workflow import ingest_reviewed_data
from bst_review.validation.physics_check import run_database_validation


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest reviewed BST Sample & Measurement data into SQLite.")
    parser.add_argument("--workbook", type=Path, default=None, help="Reviewed Excel workbook (.xlsx).")
    parser.add_argument("--samples-csv", type=Path, default=None, help="Reviewed samples CSV.")
    parser.add_argument("--measurements-csv", type=Path, default=None, help="Reviewed measurements CSV.")
    parser.add_argument("--db-path", type=Path, default=DEFAULT_DB_PATH, help="SQLite DB path.")
    parser.add_argument("--reviewer", type=str, default=None, help="Reviewer name/initials for audit log.")
    parser.add_argument(
        "--require-verified",
        action="store_true",
        help="Reject ingestion if any row is not marked verification_status='verified'.",
    )
    args = parser.parse_args()

    if not args.workbook and not args.samples_csv and not args.measurements_csv:
        raise SystemExit("Provide either --workbook or --samples-csv/--measurements-csv.")

    ingest_res = ingest_reviewed_data(
        workbook_path=args.workbook,
        samples_csv=args.samples_csv,
        measurements_csv=args.measurements_csv,
        db_path=args.db_path,
        reviewer=args.reviewer,
        require_verified=args.require_verified,
    )
    val_report = run_database_validation(db_path=args.db_path, write_back_status=True)
    print(
        json.dumps(
            {"ingestion": ingest_res, "validation_summary": val_report["summary"]},
            indent=2,
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
