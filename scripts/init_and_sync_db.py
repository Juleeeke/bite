#!/usr/bin/env python3
"""Initialize the 3-tier SQLite database, write entry templates, and sync retrieved real papers."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from bst_review.config import DEFAULT_DB_PATH, INTERIM_DATA_DIR, PROCESSED_DATA_DIR
from bst_review.database.manager import DatabaseManager


def main() -> None:
    parser = argparse.ArgumentParser(description="Initialize BST database and sync retrieved papers.")
    parser.add_argument(
        "--papers-csv",
        type=Path,
        default=INTERIM_DATA_DIR / "retrieved_papers_dedup.csv",
        help="Path to deduplicated retrieved papers CSV.",
    )
    parser.add_argument("--db-path", type=Path, default=DEFAULT_DB_PATH, help="SQLite DB file path.")
    args = parser.parse_args()

    db = DatabaseManager(args.db_path)
    templates = db.write_empty_templates()

    upsert_res = None
    if args.papers_csv.exists():
        papers_df = pd.read_csv(args.papers_csv)
        upsert_res = db.upsert_papers_from_df(papers_df)
    else:
        print(f"[WARN] Papers CSV not found at {args.papers_csv}. Database initialized with empty tables.")

    exports = db.export_csv_snapshots(PROCESSED_DATA_DIR)
    stats = db.summary_stats()

    print(
        json.dumps(
            {
                "db_path": str(args.db_path),
                "templates": templates,
                "paper_upsert": upsert_res,
                "csv_exports": exports,
                "db_stats": stats,
            },
            indent=2,
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
