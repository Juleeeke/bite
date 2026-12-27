#!/usr/bin/env python3
"""Download legal Open Access PDFs for v4 curated bibliography & extra G4 device candidates.

Sources (strictly legal & open):
  1. Cached OpenAlex OA locations (pdf_url, arXiv, PMC, institutional repositories)
  2. Unpaywall API (repository & gold OA pdf_url)
  3. Europe PMC REST API (PMC OA PDF mirror)
  4. Direct publisher OA links from metadata

Never bypasses paywalls, logins, CAPTCHAs, or anti-bot gates. Validates %PDF- magic header
and minimum size (>= 20 KB), saves to data/raw/pdfs_v4/, and syncs verified paths to SQLite.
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

INTERIM_V4_DIR = ROOT / "data" / "interim" / "v4_expansion"
PDF_OUT_DIR = ROOT / "data" / "raw" / "pdfs_v4"
DB_PATH = ROOT / "data" / "processed" / "bst_thermoelectric.db"
OA_RAW_DIR = ROOT / "data" / "raw" / "openalex_v4"
CONTACT_EMAIL = "research-review@bst-thermoelectric.local"

HEADERS = {
    "User-Agent": f"BST-Thermoelectric-Review-v4/1.0 (mailto:{CONTACT_EMAIL})",
    "Accept": "application/pdf,text/html;q=0.9,*/*;q=0.8",
}

JSON_HEADERS = {
    "User-Agent": f"BST-Thermoelectric-Review-v4/1.0 (mailto:{CONTACT_EMAIL})",
    "Accept": "application/json",
}

# Prefer open repositories and clean PDF hosts before strict publisher gateways
REPO_HOST_PRIORITY = (
    "arxiv.org",
    "europepmc.org",
    "pmc.ncbi.nlm.nih.gov",
    "ncbi.nlm.nih.gov",
    "osti.gov",
    "eprints.",
    "hdl.handle.net",
    "dr.ntu.edu.sg",
    "repositorium.",
    "hal.",
    "zenodo.org",
    "figshare.com",
    "pure.",
    "dspace",
    "repository",
    "nature.com",
    "static-content.springer.com",
    "link.springer.com",
)


def _safe_filename(first_author: str, pub_year: Any, doi: str) -> str:
    surname = re.sub(r"[^A-Za-z0-9]+", "", (first_author or "Unknown").split()[-1])[:20] or "Unknown"
    yr = str(int(float(pub_year))) if pd.notna(pub_year) and str(pub_year).replace(".0", "").isdigit() else "nd"
    slug = re.sub(r"[^A-Za-z0-9._-]+", "_", doi)[:60].strip("_")
    return f"{surname}_{yr}_{slug}.pdf"


def _normalize_candidate_url(url: str) -> list[str]:
    u = (url or "").strip()
    if not u or not u.startswith(("http://", "https://")):
        return []
    out = [u]
    # arXiv abs -> pdf
    m = re.match(r"^https?://arxiv\.org/(?:abs|pdf)/([^?#]+?)(?:\.pdf)?$", u, re.I)
    if m:
        pdf_u = f"https://arxiv.org/pdf/{m.group(1)}.pdf"
        out = [pdf_u]
    # PMC article page -> direct pdf endpoint
    m_pmc = re.search(r"(?:pmc\.ncbi\.nlm\.nih\.gov/articles|ncbi\.nlm\.nih\.gov/pmc/articles)/(PMC\d+)", u, re.I)
    if m_pmc:
        pmcid = m_pmc.group(1).upper()
        out.insert(0, f"https://europepmc.org/articles/{pmcid}?pdf=render")
        out.insert(1, f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/pdf/")
    # Nature article -> direct pdf
    m_nat = re.match(r"^https?://(?:www\.)?nature\.com/articles/([a-z0-9\-]+)$", u, re.I)
    if m_nat:
        out.insert(0, f"https://www.nature.com/articles/{m_nat.group(1)}.pdf")
    # Springer Nature DOI / article -> direct pdf
    m_spr = re.match(r"^https?://link\.springer\.com/article/(10\.\d+/[^?#]+)$", u, re.I)
    if m_spr:
        out.insert(0, f"https://link.springer.com/content/pdf/{m_spr.group(1)}.pdf")
    # Deduplicate preserving order
    dedup = []
    for x in out:
        if x not in dedup:
            dedup.append(x)
    return dedup


def _url_priority(url: str) -> int:
    host = urlparse(url).netloc.lower()
    for i, pat in enumerate(REPO_HOST_PRIORITY):
        if pat in host:
            return i
    if url.lower().endswith(".pdf") or "pdf=render" in url.lower():
        return len(REPO_HOST_PRIORITY)
    return len(REPO_HOST_PRIORITY) + 5


def collect_openalex_mirrors(target_dois: set[str]) -> dict[str, list[str]]:
    mirrors: dict[str, list[str]] = {}
    for p in sorted(OA_RAW_DIR.glob("*.jsonl")):
        with p.open(encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                it = json.loads(line)
                doi = normalize_doi(it.get("doi"))
                if not doi or doi not in target_dois:
                    continue
                bucket = mirrors.setdefault(doi, [])
                for loc in [it.get("best_oa_location")] + (it.get("locations") or []):
                    if not isinstance(loc, dict):
                        continue
                    if not loc.get("is_oa") and not loc.get("pdf_url"):
                        continue
                    for key in ("pdf_url", "landing_page_url"):
                        val = loc.get(key)
                        if not val:
                            continue
                        if key == "landing_page_url" and not any(
                            k in val.lower() for k in ("arxiv.org", "pmc", "europepmc", "osti.gov", "nature.com/articles/", "link.springer.com/article/")
                        ):
                            continue
                        for nu in _normalize_candidate_url(val):
                            if nu not in bucket:
                                bucket.append(nu)
    return mirrors


def query_unpaywall(session: requests.Session, doi: str) -> list[str]:
    urls: list[str] = []
    try:
        r = session.get(
            f"https://api.unpaywall.org/v2/{doi}",
            params={"email": CONTACT_EMAIL},
            headers=JSON_HEADERS,
            timeout=15,
        )
        if r.status_code != 200:
            return urls
        data = r.json()
        locs = [data.get("best_oa_location")] + (data.get("oa_locations") or [])
        for loc in locs:
            if not isinstance(loc, dict):
                continue
            for key in ("url_for_pdf", "url"):
                val = loc.get(key)
                if not val:
                    continue
                if key == "url" and not any(k in val.lower() for k in ("arxiv.org", "pmc", "europepmc", "pdf")):
                    continue
                for nu in _normalize_candidate_url(val):
                    if nu not in urls:
                        urls.append(nu)
    except Exception:
        pass
    return urls


def query_europepmc(session: requests.Session, doi: str) -> list[str]:
    urls: list[str] = []
    try:
        r = session.get(
            "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
            params={"query": f'DOI:"{doi}"', "format": "json", "pageSize": 1},
            headers=JSON_HEADERS,
            timeout=15,
        )
        if r.status_code != 200:
            return urls
        res_list = (r.json().get("resultList") or {}).get("result") or []
        if not res_list:
            return urls
        item = res_list[0]
        pmcid = (item.get("pmcid") or "").upper()
        if pmcid and item.get("isOpenAccess") == "Y":
            urls.append(f"https://europepmc.org/articles/{pmcid}?pdf=render")
            urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/pdf/")
        ft_urls = ((item.get("fullTextUrlList") or {}).get("fullTextUrl")) or []
        for ft in ft_urls:
            if ft.get("availabilityCode") == "OA" and ft.get("documentStyle") == "pdf" and ft.get("url"):
                u = ft["url"]
                if u not in urls:
                    urls.append(u)
    except Exception:
        pass
    return urls


def try_download_pdf(session: requests.Session, url: str, dest: Path) -> tuple[bool, str, int]:
    try:
        with session.get(url, headers=HEADERS, timeout=25, stream=True, allow_redirects=True) as r:
            if r.status_code in (401, 403, 404, 406, 429, 451, 503):
                return False, f"http_{r.status_code}", 0
            if r.status_code != 200:
                return False, f"http_{r.status_code}", 0
            ctype = (r.headers.get("Content-Type") or "").lower()
            chunks: list[bytes] = []
            total = 0
            first_bytes = b""
            for chunk in r.iter_content(chunk_size=32768):
                if not chunk:
                    continue
                if not first_bytes:
                    first_bytes = chunk[:8]
                    # Reject HTML / non-PDF immediately
                    if not first_bytes.startswith(b"%PDF-"):
                        if "html" in ctype or first_bytes.lstrip().startswith((b"<", b"<!")):
                            return False, "html_or_gate_page", 0
                        return False, f"not_pdf_magic({ctype})", 0
                chunks.append(chunk)
                total += len(chunk)
                if total > 80 * 1024 * 1024:
                    return False, "too_large_>80MB", total
            if total < 20_000:
                return False, f"too_small_{total}B", total
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("wb") as fh:
                for c in chunks:
                    fh.write(c)
            return True, "ok", total
    except requests.Timeout:
        return False, "timeout", 0
    except Exception as exc:
        return False, f"err:{type(exc).__name__}", 0


def main() -> None:
    PDF_OUT_DIR.mkdir(parents=True, exist_ok=True)
    cur = pd.read_csv(INTERIM_V4_DIR / "v4_curated_bibliography.csv")
    dev = pd.read_csv(INTERIM_V4_DIR / "v4_device_pairing_candidates.csv")

    cur_oa = cur[(~cur["has_local_pdf"]) & (cur["is_open_access"])].copy()
    cur_oa["target_group"] = "curated_v4"
    dev_oa = dev[(~dev["has_local_pdf"]) & (~dev["in_core53"]) & (dev["is_open_access"])].copy()
    dev_oa = dev_oa[~dev_oa["doi"].isin(cur_oa["doi"])].copy()
    dev_oa["target_group"] = "extra_g4_device"

    common_cols = ["doi", "first_author", "pub_year", "journal", "publisher", "title", "oa_url", "target_group"]
    targets_df = pd.concat([cur_oa[common_cols], dev_oa[common_cols]], ignore_index=True)
    targets_df["doi"] = targets_df["doi"].apply(normalize_doi)
    targets_df = targets_df.dropna(subset=["doi"]).drop_duplicates(subset=["doi"]).reset_index(drop=True)
    print(f"Total unique legal OA targets: {len(targets_df)} (curated={len(cur_oa)}, extra_g4={len(dev_oa)})")

    target_dois = set(targets_df["doi"].tolist())
    oa_mirrors = collect_openalex_mirrors(target_dois)

    session = requests.Session()
    report_rows: list[dict[str, Any]] = []
    downloaded = 0

    for idx, row in targets_df.iterrows():
        doi = row["doi"]
        fname = _safe_filename(str(row.get("first_author") or ""), row.get("pub_year"), doi)
        dest = PDF_OUT_DIR / fname

        # Resume support: skip already verified PDF
        if dest.exists() and dest.stat().st_size >= 20_000:
            with dest.open("rb") as fh:
                if fh.read(5) == b"%PDF-":
                    print(f"[{idx+1:2d}/{len(targets_df)}] CACHED  {doi} -> {fname}")
                    downloaded += 1
                    report_rows.append({
                        "doi": doi,
                        "target_group": row["target_group"],
                        "pub_year": row.get("pub_year"),
                        "publisher": row.get("publisher"),
                        "journal": row.get("journal"),
                        "title": row.get("title"),
                        "status": "downloaded",
                        "local_pdf_path": str(dest.relative_to(ROOT)),
                        "bytes": dest.stat().st_size,
                        "source_url": "cached_local",
                        "attempts": 0,
                        "fail_reasons": "",
                        "fallback_oa_url": str(row.get("oa_url") or ""),
                    })
                    continue

        # Gather all legal OA candidate URLs
        cand_urls: list[str] = []
        for u in oa_mirrors.get(doi, []):
            if u not in cand_urls:
                cand_urls.append(u)
        for u in query_europepmc(session, doi):
            if u not in cand_urls:
                cand_urls.append(u)
        for u in query_unpaywall(session, doi):
            if u not in cand_urls:
                cand_urls.append(u)
        if pd.notna(row.get("oa_url")) and str(row["oa_url"]).strip():
            for u in _normalize_candidate_url(str(row["oa_url"])):
                if u not in cand_urls:
                    cand_urls.append(u)

        cand_urls.sort(key=_url_priority)

        ok = False
        chosen_url = ""
        n_bytes = 0
        fails: list[str] = []
        for u in cand_urls[:6]:
            success, reason, sz = try_download_pdf(session, u, dest)
            if success:
                ok = True
                chosen_url = u
                n_bytes = sz
                break
            host = urlparse(u).netloc
            fails.append(f"{host}:{reason}")
            time.sleep(0.15)

        if ok:
            downloaded += 1
            print(f"[{idx+1:2d}/{len(targets_df)}] OK      {doi} ({n_bytes/1024:.0f} KB) via {urlparse(chosen_url).netloc}")
        else:
            print(f"[{idx+1:2d}/{len(targets_df)}] MISS    {doi} ({row.get('publisher')}) | {'; '.join(fails[:3]) or 'no_urls'}")

        report_rows.append({
            "doi": doi,
            "target_group": row["target_group"],
            "pub_year": row.get("pub_year"),
            "publisher": row.get("publisher"),
            "journal": row.get("journal"),
            "title": row.get("title"),
            "status": "downloaded" if ok else "manual_oa_or_blocked",
            "local_pdf_path": str(dest.relative_to(ROOT)) if ok else "",
            "bytes": n_bytes,
            "source_url": chosen_url,
            "attempts": min(len(cand_urls), 6),
            "fail_reasons": "; ".join(fails),
            "fallback_oa_url": cand_urls[0] if cand_urls else str(row.get("oa_url") or ""),
        })
        time.sleep(0.2)

    rep_df = pd.DataFrame(report_rows)
    rep_csv = INTERIM_V4_DIR / "oa_pdf_download_report.csv"
    rep_df.to_csv(rep_csv, index=False)

    # Sync newly verified PDF paths to SQLite non-destructively
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    synced_db = 0
    with sqlite3.connect(DB_PATH) as con:
        con.execute("PRAGMA foreign_keys = ON;")
        for r in rep_df[rep_df["status"] == "downloaded"].to_dict(orient="records"):
            doi = r["doi"]
            row_db = con.execute("SELECT paper_id, curation_status, pdf_path FROM papers WHERE doi = ?", (doi,)).fetchone()
            if not row_db:
                continue
            pid, cur_stat, cur_pdf = row_db
            if not cur_pdf:
                new_stat = "pdf_acquired" if cur_stat == "metadata_only" else cur_stat
                con.execute(
                    "UPDATE papers SET pdf_path = ?, curation_status = ?, updated_at = ? WHERE paper_id = ?",
                    (r["local_pdf_path"], new_stat, now_iso, pid),
                )
                con.execute(
                    "INSERT INTO review_audit_log (entity_type, entity_id, previous_status, new_status, reviewer, comment) VALUES (?,?,?,?,?,?)",
                    ("paper", str(pid), cur_stat, new_stat, "v4_oa_fetcher", f"Downloaded verified OA PDF from {r['source_url']}"),
                )
                synced_db += 1
        # Update v4_device_pairing_candidates has_local_pdf
        for r in rep_df[rep_df["status"] == "downloaded"].to_dict(orient="records"):
            con.execute("UPDATE v4_device_pairing_candidates SET has_local_pdf = 1 WHERE doi = ?", (r["doi"],))
        con.commit()
        pd.read_sql("SELECT * FROM papers ORDER BY paper_id", con).to_csv(
            ROOT / "data" / "processed" / "papers.csv", index=False
        )

    summary = {
        "fetched_at": now_iso,
        "total_targets": len(rep_df),
        "downloaded_verified_pdf": int((rep_df["status"] == "downloaded").sum()),
        "manual_oa_or_blocked": int((rep_df["status"] != "downloaded").sum()),
        "by_group": rep_df.groupby(["target_group", "status"]).size().unstack(fill_value=0).to_dict(orient="index"),
        "by_publisher_downloaded": rep_df[rep_df["status"] == "downloaded"]["publisher"].value_counts().to_dict(),
        "by_publisher_missed": rep_df[rep_df["status"] != "downloaded"]["publisher"].value_counts().to_dict(),
        "total_size_mb": round(rep_df["bytes"].sum() / (1024 * 1024), 2),
        "db_pdf_paths_synced": synced_db,
    }
    (INTERIM_V4_DIR / "oa_pdf_download_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("\n=== DONE OA PDF DOWNLOAD ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
