#!/usr/bin/env python3
"""Pull verified full-text OA PDFs legally from official NCBI PMC AWS Open Data S3 bucket.

Scans all remaining curated v4 DOIs + extra G4 device DOIs via Europe PMC REST API (fast,
polite concurrency), resolves each PMCID to its exact main-article PDF key
(`<PMCID>.<v>/<PMCID>.<v>.pdf`, strictly avoiding mmc1/MOESM/supp files!), validates %PDF-
and >= 20 KB, saves to data/raw/pdfs_v4/, and syncs paths to SQLite & papers.csv.
"""

from __future__ import annotations

import concurrent.futures
import json
import re
import sqlite3
import sys
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from bst_review.literature.clients import normalize_doi

DB_PATH = ROOT / "data" / "processed" / "bst_thermoelectric.db"
INTERIM_V4_DIR = ROOT / "data" / "interim" / "v4_expansion"
PDF_OUT_DIR = ROOT / "data" / "raw" / "pdfs_v4"
NS = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}
HDR = {"User-Agent": "BST-Thermoelectric-Review-v4/1.0 (mailto:research-review@bst-thermoelectric.local)"}


def safe_fn(author: str, yr: Any, doi: str) -> str:
    sn = re.sub(r"[^A-Za-z0-9]+", "", str(author or "Unknown").split()[-1])[:20] or "Unknown"
    y = str(int(float(yr))) if pd.notna(yr) and str(yr).replace(".0", "").isdigit() else "nd"
    sl = re.sub(r"[^A-Za-z0-9._-]+", "_", doi)[:60].strip("_")
    return f"{sn}_{y}_{sl}.pdf"


def lookup_pmcid(row: dict[str, Any]) -> dict[str, Any] | None:
    doi = normalize_doi(row.get("doi"))
    if not doi or doi.startswith("10.67698/"):
        return None
    try:
        r = requests.get(
            "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
            params={"query": f'DOI:"{doi}"', "format": "json", "pageSize": 1},
            headers=HDR,
            timeout=15,
        )
        if r.status_code != 200:
            return None
        res = ((r.json().get("resultList") or {}).get("result") or [None])[0]
        if res and res.get("pmcid"):
            return {
                "doi": doi,
                "pmcid": res["pmcid"].upper(),
                "is_oa": res.get("isOpenAccess"),
                "first_author": row.get("first_author"),
                "pub_year": row.get("pub_year"),
                "publisher": row.get("publisher"),
                "title": row.get("title"),
            }
    except Exception:
        return None
    return None


def find_main_pdf_key(pmcid: str) -> str | None:
    bad_tokens = ("mmc", "moesm", "supp", "-s00", "_s00", "esm", "appendix")
    for ver in (1, 2, 3):
        prefix = f"{pmcid}.{ver}/"
        try:
            r = requests.get(
                f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={prefix}&max-keys=100",
                timeout=15,
            )
            if r.status_code != 200:
                continue
            rt = ET.fromstring(r.text)
            keys = [el.text for el in rt.findall(".//s3:Contents/s3:Key", NS) if el.text]
            pdfs = [
                k for k in keys
                if k.lower().endswith(".pdf") and not any(t in k.lower() for t in bad_tokens)
            ]
            exact = f"{pmcid}.{ver}/{pmcid}.{ver}.pdf"
            if exact in pdfs:
                return exact
            exact2 = f"{pmcid}.{ver}/{pmcid}.pdf"
            if exact2 in pdfs:
                return exact2
            if pdfs:
                pdfs.sort(key=len)
                return pdfs[0]
        except Exception:
            continue
    return None


def main() -> None:
    PDF_OUT_DIR.mkdir(parents=True, exist_ok=True)
    cur = pd.read_csv(INTERIM_V4_DIR / "v4_curated_bibliography.csv")
    dev = pd.read_csv(INTERIM_V4_DIR / "v4_device_pairing_candidates.csv")
    with sqlite3.connect(DB_PATH) as con:
        pdf_map = dict(con.execute("SELECT doi, pdf_path FROM papers").fetchall())

    # Union of curated + extra G4 device candidates missing local PDF
    need_cur = cur[cur["doi"].map(pdf_map).fillna("").astype(str).str.strip() == ""][
        ["doi", "first_author", "pub_year", "publisher", "title"]
    ]
    need_dev = dev[dev["doi"].map(pdf_map).fillna("").astype(str).str.strip() == ""][
        ["doi", "first_author", "pub_year", "publisher", "title"]
    ]
    need = pd.concat([need_cur, need_dev], ignore_index=True).drop_duplicates(subset=["doi"]).reset_index(drop=True)
    print(f"Checking {len(need)} remaining DOIs in Europe PMC (5 workers)...", flush=True)

    found: list[dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        for res in ex.map(lookup_pmcid, need.to_dict(orient="records")):
            if res:
                found.append(res)
                print(f"  PMCID: {res['doi']} -> {res['pmcid']} (OA={res['is_oa']})", flush=True)

    print(f"\nFound {len(found)} DOIs with PMCIDs. Downloading main-article PDFs from official PMC AWS S3...", flush=True)

    downloaded: list[dict[str, Any]] = []
    for item in found:
        doi, pmcid = item["doi"], item["pmcid"]
        key = find_main_pdf_key(pmcid)
        if not key:
            print(f"  NO MAIN PDF in S3: {doi} ({pmcid})", flush=True)
            continue
        url = f"https://pmc-oa-opendata.s3.amazonaws.com/{key}"
        dest = PDF_OUT_DIR / safe_fn(str(item.get("first_author") or ""), item.get("pub_year"), doi)
        try:
            r = requests.get(url, timeout=60)
            if r.status_code == 200 and r.content[:5] == b"%PDF-" and len(r.content) >= 20_000:
                dest.write_bytes(r.content)
                rel = str(dest.relative_to(ROOT))
                print(f"  OK S3 {doi} ({pmcid}) -> {dest.name} ({len(r.content)/1024:.0f} KB)", flush=True)
                downloaded.append({
                    "doi": doi,
                    "pmcid": pmcid,
                    "s3_key": key,
                    "url": url,
                    "local_pdf_path": rel,
                    "bytes": len(r.content),
                    "publisher": item.get("publisher"),
                })
            else:
                print(f"  FAIL {doi} ({pmcid}): HTTP {r.status_code} len={len(r.content)}", flush=True)
        except Exception as exc:
            print(f"  ERR {doi} ({pmcid}): {exc}", flush=True)

    # Save report & sync SQLite
    pd.DataFrame(downloaded).to_csv(INTERIM_V4_DIR / "pmc_aws_s3_downloaded.csv", index=False)
    synced = 0
    if downloaded:
        now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        with sqlite3.connect(DB_PATH) as con:
            con.execute("PRAGMA foreign_keys = ON;")
            for d in downloaded:
                row_db = con.execute("SELECT paper_id, curation_status, pdf_path FROM papers WHERE doi = ?", (d["doi"],)).fetchone()
                if row_db and not row_db[2]:
                    pid, cs, _ = row_db
                    ns_ = "pdf_acquired" if cs == "metadata_only" else cs
                    con.execute("UPDATE papers SET pdf_path=?, curation_status=?, updated_at=? WHERE paper_id=?", (d["local_pdf_path"], ns_, now_iso, pid))
                    con.execute(
                        "INSERT INTO review_audit_log (entity_type, entity_id, previous_status, new_status, reviewer, comment) VALUES (?,?,?,?,?,?)",
                        ("paper", str(pid), cs, ns_, "v4_pmc_aws_s3", f"Downloaded verified main PDF ({d['pmcid']}) from {d['url']}"),
                    )
                    synced += 1
                con.execute("UPDATE v4_device_pairing_candidates SET has_local_pdf=1 WHERE doi=?", (d["doi"],))
            con.commit()
            pd.read_sql("SELECT * FROM papers ORDER BY paper_id", con).to_csv(ROOT / "data" / "processed" / "papers.csv", index=False)

    print(f"\nDONE PMC AWS S3: downloaded={len(downloaded)}, db_synced={synced}, total_MB={sum(x['bytes'] for x in downloaded)/1024/1024:.2f}", flush=True)


if __name__ == "__main__":
    main()
