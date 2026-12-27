#!/usr/bin/env python3
"""Verify and ingest PDFs downloaded by the built-in browser subagent into data/raw/pdfs_v4/.

For every .pdf in browser_sandbox/downloads/:
  - Verifies %PDF- magic header and >= 20 KB size
  - Extracts text from pages 1-2 (and last page) via PyMuPDF
  - Matches normalized DOI directly against v4_curated_bibliography.csv / papers table
    (fallback: title token matching for older scanned PDFs without embedded DOI text)
  - Copies cleanly to data/raw/pdfs_v4/<Author_Year_DOI>.pdf
  - Syncs papers.pdf_path, curation_status, review_audit_log, and v4_device_pairing_candidates
"""

from __future__ import annotations

import re
import shutil
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from bst_review.literature.clients import normalize_doi

DOWNLOAD_DIR = Path("/Users/juleyau/.gemini/antigravity/brain/0c3d14fc-6206-4e93-8fae-209176734347/browser_sandbox/downloads")
PDF_OUT_DIR = ROOT / "data" / "raw" / "pdfs_v4"
DB_PATH = ROOT / "data" / "processed" / "bst_thermoelectric.db"
INTERIM_V4_DIR = ROOT / "data" / "interim" / "v4_expansion"

DOI_FIND_RE = re.compile(r"10\.\d{4,9}/[^\s\"'<>\]\),;]+", re.I)


def safe_fn(author: str, yr: Any, doi: str) -> str:
    sn = re.sub(r"[^A-Za-z0-9]+", "", str(author or "Unknown").split()[-1])[:20] or "Unknown"
    y = str(int(float(yr))) if pd.notna(yr) and str(yr).replace(".0", "").isdigit() else "nd"
    sl = re.sub(r"[^A-Za-z0-9._-]+", "_", doi)[:60].strip("_")
    return f"{sn}_{y}_{sl}.pdf"


def match_pdf_to_doi(pdf_path: Path, known_dois: set[str], title_lookup: list[tuple[str, str]]) -> tuple[str | None, int, str]:
    try:
        doc = pymupdf.open(str(pdf_path))
        npages = len(doc)
        if npages == 0:
            doc.close()
            return None, 0, "empty_pdf"
        texts = [doc[i].get_text() for i in range(min(2, npages))]
        if npages > 2:
            texts.append(doc[-1].get_text())
        doc.close()
        full_sample = "\n".join(texts)
        full_low = full_sample.lower()

        # 1. Exact DOI regex match against known curated/DB DOIs
        for raw_m in DOI_FIND_RE.findall(full_sample):
            nd = normalize_doi(raw_m.rstrip("."))
            if nd and nd in known_dois:
                return nd, npages, "doi_exact"

        # 2. Direct substring search of known DOIs (handles line breaks or trailing punctuation)
        compact = re.sub(r"\s+", "", full_low)
        for d in sorted(known_dois, key=len, reverse=True):
            if len(d) >= 12 and d in compact:
                return d, npages, "doi_substr"

        # 3. Filename slug match
        fn_low = pdf_path.stem.lower()
        for d in sorted(known_dois, key=len, reverse=True):
            slug = d.split("/")[-1].lower()
            if len(slug) >= 7 and slug in fn_low:
                return d, npages, "filename_slug"

        # 4. High-overlap title match on page 1
        p1_norm = re.sub(r"[^a-z0-9]+", " ", texts[0].lower())
        best_doi, best_score = None, 0.0
        for d, t in title_lookup:
            toks = [w for w in re.sub(r"[^a-z0-9]+", " ", t.lower()).split() if len(w) >= 4]
            if len(toks) < 4:
                continue
            hits = sum(1 for w in toks if w in p1_norm)
            sc = hits / len(toks)
            if sc > best_score:
                best_score, best_doi = sc, d
        if best_doi and best_score >= 0.85:
            return best_doi, npages, f"title_match({best_score:.2f})"

        return None, npages, "unmatched"
    except Exception as exc:
        return None, 0, f"err:{type(exc).__name__}"


def main() -> None:
    PDF_OUT_DIR.mkdir(parents=True, exist_ok=True)
    if not DOWNLOAD_DIR.exists():
        print("No downloads directory yet:", DOWNLOAD_DIR)
        return

    with sqlite3.connect(DB_PATH) as con:
        db_rows = con.execute("SELECT paper_id, doi, first_author, pub_year, title, curation_status, pdf_path FROM papers").fetchall()
    db_info = {normalize_doi(r[1]): r for r in db_rows if normalize_doi(r[1])}
    cur = pd.read_csv(INTERIM_V4_DIR / "v4_curated_bibliography.csv")
    cur_dois = set(cur["doi"].dropna().apply(normalize_doi))
    known_dois = cur_dois | set(db_info.keys())
    title_lookup = [(d, str(db_info[d][4] or "")) for d in cur_dois if d in db_info]

    pdfs = sorted(DOWNLOAD_DIR.glob("*.pdf"))
    print(f"Scanning {len(pdfs)} PDFs in {DOWNLOAD_DIR}...")

    ingested = 0
    already = 0
    unmatched = []
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    with sqlite3.connect(DB_PATH) as con:
        con.execute("PRAGMA foreign_keys = ON;")
        for p in pdfs:
            sz = p.stat().st_size
            if sz < 20_000:
                print(f"  SKIP tiny ({sz} B): {p.name}")
                continue
            with p.open("rb") as fh:
                if fh.read(5) != b"%PDF-":
                    print(f"  SKIP bad magic: {p.name}")
                    continue
            # Prefer matching curated DOIs first
            doi, npages, method = match_pdf_to_doi(p, cur_dois, title_lookup)
            if not doi:
                doi, npages, method = match_pdf_to_doi(p, known_dois, title_lookup)
            if not doi:
                unmatched.append((p.name, sz, npages, method))
                print(f"  UNMATCHED ({npages}p, {sz/1024:.0f} KB): {p.name}")
                continue

            info = db_info.get(doi)
            if not info:
                unmatched.append((p.name, sz, npages, f"doi_not_in_db:{doi}"))
                continue
            pid, _, author, yr, title, cs, existing_pdf = info
            if existing_pdf and str(existing_pdf).strip():
                already += 1
                continue

            dest = PDF_OUT_DIR / safe_fn(str(author or ""), yr, doi)
            if not dest.exists():
                shutil.copy2(p, dest)
            rel = str(dest.relative_to(ROOT))
            ns = "pdf_acquired" if cs == "metadata_only" else cs
            con.execute("UPDATE papers SET pdf_path=?, curation_status=?, updated_at=? WHERE paper_id=?", (rel, ns, now_iso, pid))
            con.execute(
                "INSERT INTO review_audit_log (entity_type, entity_id, previous_status, new_status, reviewer, comment) VALUES (?,?,?,?,?,?)",
                ("paper", str(pid), cs, ns, "v4_browser_inst", f"Ingested {p.name} ({npages}p, {method})"),
            )
            con.execute("UPDATE v4_device_pairing_candidates SET has_local_pdf=1 WHERE doi=?", (doi,))
            db_info[doi] = (pid, doi, author, yr, title, ns, rel)
            ingested += 1
            print(f"  INGESTED {doi} ({npages}p, {sz/1024:.0f} KB, {method}) -> {dest.name}")

        con.commit()
        pd.read_sql("SELECT * FROM papers ORDER BY paper_id", con).to_csv(ROOT / "data" / "processed" / "papers.csv", index=False)

        # Updated coverage count
        cur_has = sum(
            1 for d in cur_dois
            if d in db_info and db_info[d][6] and str(db_info[d][6]).strip()
        )

    print(f"\nDONE INGEST: newly_ingested={ingested}, already_had={already}, unmatched={len(unmatched)}")
    print(f"CURATED 218 COVERAGE NOW: {cur_has} / {len(cur_dois)}")


if __name__ == "__main__":
    main()
