#!/usr/bin/env python3
"""Second legal open-science PDF harvest pass via Semantic Scholar batch API & arXiv / open repos.

Checks all remaining curated v4 papers without a local PDF against:
  1. Semantic Scholar Graph API batch endpoint (openAccessPdf + externalIds.ArXiv)
  2. Direct arXiv PDF download for any legal preprint/author manuscript
  3. Clean open-access institutional repositories / PDF hosts (no paywall/CAPTCHA bypass)

Validates %PDF- magic header and >= 20 KB size, saves to data/raw/pdfs_v4/, and syncs SQLite.
"""

from __future__ import annotations

import json
import re
import sqlite3
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from bst_review.literature.clients import normalize_doi

DB_PATH = ROOT / "data" / "processed" / "bst_thermoelectric.db"
INTERIM_V4_DIR = ROOT / "data" / "interim" / "v4_expansion"
PDF_OUT_DIR = ROOT / "data" / "raw" / "pdfs_v4"
CONTACT_EMAIL = "research-review@bst-thermoelectric.local"

HDR = {
    "User-Agent": f"BST-Thermoelectric-Review-v4/1.0 (mailto:{CONTACT_EMAIL})",
    "Accept": "application/pdf,application/json;q=0.9,*/*;q=0.8",
}


def safe_fn(author: str, yr: Any, doi: str) -> str:
    sn = re.sub(r"[^A-Za-z0-9]+", "", str(author or "Unknown").split()[-1])[:20] or "Unknown"
    y = str(int(float(yr))) if pd.notna(yr) and str(yr).replace(".0", "").isdigit() else "nd"
    sl = re.sub(r"[^A-Za-z0-9._-]+", "_", doi)[:60].strip("_")
    return f"{sn}_{y}_{sl}.pdf"


def try_pdf(session: requests.Session, url: str, dest: Path) -> tuple[bool, str, int]:
    try:
        with session.get(url, headers=HDR, timeout=25, stream=True, allow_redirects=True) as r:
            if r.status_code != 200:
                return False, f"http_{r.status_code}", 0
            ctype = (r.headers.get("Content-Type") or "").lower()
            chunks, total, head = [], 0, b""
            for c in r.iter_content(32768):
                if not c:
                    continue
                if not head:
                    head = c[:8]
                    if not head.startswith(b"%PDF-"):
                        return False, f"not_pdf({ctype})", 0
                chunks.append(c)
                total += len(c)
                if total > 80 * 1024 * 1024:
                    return False, "too_large", total
            if total < 20_000:
                return False, f"too_small_{total}", total
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("wb") as fh:
                for c in chunks:
                    fh.write(c)
            return True, "ok", total
    except Exception as exc:
        return False, f"err:{type(exc).__name__}", 0


def main() -> None:
    cur = pd.read_csv(INTERIM_V4_DIR / "v4_curated_bibliography.csv")
    with sqlite3.connect(DB_PATH) as con:
        pdf_map = dict(con.execute("SELECT doi, pdf_path FROM papers").fetchall())
    cur["pdf_now"] = cur["doi"].map(pdf_map).fillna("")
    need = cur[cur["pdf_now"].astype(str).str.strip() == ""].copy().reset_index(drop=True)
    need = need[~need["doi"].str.startswith("10.67698/")].copy().reset_index(drop=True)
    print(f"Checking {len(need)} remaining curated DOIs via Semantic Scholar batch API...")

    session = requests.Session()
    s2_results: dict[str, dict[str, Any]] = {}
    dois = need["doi"].tolist()
    for i in range(0, len(dois), 100):
        batch = [f"DOI:{d}" for d in dois[i : i + 100]]
        for attempt in range(3):
            try:
                r = session.post(
                    "https://api.semanticscholar.org/graph/v1/paper/batch",
                    params={"fields": "externalIds,isOpenAccess,openAccessPdf,title"},
                    json={"ids": batch},
                    headers={"User-Agent": HDR["User-Agent"], "Content-Type": "application/json"},
                    timeout=30,
                )
                if r.status_code == 429:
                    time.sleep(3 * (attempt + 1))
                    continue
                if r.status_code == 200:
                    for req_id, item in zip(dois[i : i + 100], r.json()):
                        if isinstance(item, dict):
                            s2_results[req_id] = item
                else:
                    print(f"  S2 batch {i}: HTTP {r.status_code}")
                break
            except Exception as exc:
                print(f"  S2 batch {i} err: {exc}")
                time.sleep(2)
        time.sleep(1.0)

    print(f"Semantic Scholar matched {len(s2_results)} / {len(dois)} DOIs")

    # Collect new candidate OA URLs (prioritize arXiv + non-403 open repos!)
    candidates = []
    for _, row in need.iterrows():
        doi = row["doi"]
        it = s2_results.get(doi) or {}
        ext = it.get("externalIds") or {}
        oap = it.get("openAccessPdf") or {}
        urls = []
        if ext.get("ArXiv"):
            urls.append(f"https://arxiv.org/pdf/{ext['ArXiv']}.pdf")
        if oap.get("url"):
            u = oap["url"]
            if "arxiv.org/abs/" in u:
                u = u.replace("/abs/", "/pdf/") + ("" if u.endswith(".pdf") else ".pdf")
            if u not in urls:
                urls.append(u)
        if urls:
            candidates.append((doi, row.get("first_author"), row.get("pub_year"), row.get("publisher"), urls))

    print(f"Found {len(candidates)} DOIs with Semantic Scholar OA / arXiv links:")
    downloaded = []
    skipped_known_403 = ("onlinelibrary.wiley.com", "www.sciencedirect.com", "pubs.acs.org", "pubs.rsc.org", "www.nature.com", "www.cell.com", "europepmc.org", "pmc.ncbi.nlm.nih.gov")
    log_rows = []

    for doi, author, yr, pub, urls in candidates:
        dest = PDF_OUT_DIR / safe_fn(str(author or ""), yr, doi)
        ok, chosen, sz, notes = False, "", 0, []
        for u in urls:
            host = urlparse(u).netloc.lower()
            # Skip hosts we already know return automated 403/503 gates unless arXiv/repo
            if any(k in host for k in skipped_known_403):
                notes.append(f"skip_gate:{host}")
                continue
            success, reason, nbytes = try_pdf(session, u, dest)
            if success:
                ok, chosen, sz = True, u, nbytes
                break
            notes.append(f"{host}:{reason}")
            time.sleep(0.15)
        if ok:
            print(f"  OK S2/arXiv {doi} ({sz/1024:.0f} KB) via {urlparse(chosen).netloc}")
            downloaded.append((doi, str(dest.relative_to(ROOT)), chosen, sz))
        log_rows.append({"doi": doi, "publisher": pub, "ok": ok, "url": chosen or urls[0], "notes": "; ".join(notes)})

    # Save report & sync SQLite
    pd.DataFrame(log_rows).to_csv(INTERIM_V4_DIR / "s2_arxiv_oa_attempt_log.csv", index=False)
    if downloaded:
        now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        with sqlite3.connect(DB_PATH) as con:
            for doi, rel_path, url, sz in downloaded:
                row_db = con.execute("SELECT paper_id, curation_status, pdf_path FROM papers WHERE doi = ?", (doi,)).fetchone()
                if row_db and not row_db[2]:
                    pid, cs, _ = row_db
                    ns_ = "pdf_acquired" if cs == "metadata_only" else cs
                    con.execute("UPDATE papers SET pdf_path=?, curation_status=?, updated_at=? WHERE paper_id=?", (rel_path, ns_, now_iso, pid))
                    con.execute(
                        "INSERT INTO review_audit_log (entity_type, entity_id, previous_status, new_status, reviewer, comment) VALUES (?,?,?,?,?,?)",
                        ("paper", str(pid), cs, ns_, "v4_s2_arxiv_fetcher", f"Downloaded verified OA PDF from {url}"),
                    )
                con.execute("UPDATE v4_device_pairing_candidates SET has_local_pdf=1 WHERE doi=?", (doi,))
            con.commit()
            pd.read_sql("SELECT * FROM papers ORDER BY paper_id", con).to_csv(ROOT / "data" / "processed" / "papers.csv", index=False)

    print(f"\nTOTAL NEW PDFs DOWNLOADED VIA S2/arXiv: {len(downloaded)}")


if __name__ == "__main__":
    main()
