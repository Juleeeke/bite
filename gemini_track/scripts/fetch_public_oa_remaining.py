#!/usr/bin/env python3
"""Multi-source legal public Open-Access PDF discovery & retrieval for remaining missing BST papers.

Queries strictly public, legal scholarly metadata APIs:
  1. Unpaywall API (v2) - all oa_locations (green/gold/bronze/accepted manuscripts)
  2. Europe PMC REST API - PMCID & PMC OA AWS S3 mirrors
  3. Semantic Scholar Graph API - openAccessPdf links
  4. arXiv API - title-matched legal preprints for top-priority missing papers

Every downloaded PDF is rigorously verified with PyMuPDF (either exact DOI match or
>=75% page-1 title token overlap + first author surname match for preprints/manuscripts)
before saving into data/raw/pdfs/. Never bypasses paywalls, CAPTCHAs, or 403/429 blocks.
"""

from __future__ import annotations

import json
import re
import sqlite3
import time
import urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import pymupdf
import requests

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DB_PATH = PROJECT_ROOT / "data" / "processed" / "bst_thermoelectric.db"
PDF_DIR = PROJECT_ROOT / "data" / "raw" / "pdfs"
LOC_DIR = PROJECT_ROOT / "data" / "localization"
REPORT_PATH = PROJECT_ROOT / "gemini_track" / "03_data_and_audit" / "public_oa_sweep_report.json"

UA = {"User-Agent": "BST-Thermoelectric-Review/1.0 (academic research; mailto:bst-review@example.edu)"}
UNPAYWALL_EMAIL = "bst-review@example.edu"

# Priority extra DOIs (competing reviews / key references) not yet in DB
EXTRA_PRIORITY_DOIS = [
    ("10.1021/acsami.2c13109", 2022, "Shi", "Recent Advances in Near-Room-Temperature p-Type Bismuth Telluride"),
    ("10.1002/cmt2.70009", 2025, "Liu", "Defect Engineering in Bismuth Telluride Thermoelectric Materials"),
    ("10.1016/j.mtelec.2026.100243", 2026, "Hu", "Scalable manufacturing and micro-cooling bismuth telluride"),
]


def norm_words(s: str) -> list[str]:
    stop = {"with", "from", "that", "this", "into", "over", "based", "using", "high", "type", "bulk", "alloy", "alloys", "films", "film", "study", "effect", "properties", "performance", "thermoelectric", "materials"}
    return [w for w in re.findall(r"[a-z0-9]+", (s or "").lower()) if len(w) >= 4 and w not in stop]


def verify_pdf(raw: bytes, doi: str, title: str, first_author: str) -> str | None:
    if not raw.startswith(b"%PDF-"):
        return None
    try:
        with pymupdf.open(stream=raw, filetype="pdf") as doc:
            if doc.needs_pass or len(doc) < 2:
                return None
            header = " ".join(p.get_text() for p in doc.pages(0, min(len(doc), 3)))
            footer = doc[-1].get_text()[-1000:]
            h_clean = re.sub(r"[\u200b\xad\s]+", " ", header.lower())
            f_clean = re.sub(r"[\u200b\xad\s]+", " ", footer.lower())
            if re.search(re.escape(doi.lower()) + r"(?![a-z0-9/_-])", h_clean) or (doi.lower() in f_clean):
                return "doi_verified"

            # Strict manuscript/preprint verification: require BOTH >=75% distinctive title words AND author surname on p.1-2
            p12_text = " ".join(p.get_text() for p in doc.pages(0, min(len(doc), 2))).lower()
            p12_words = set(re.findall(r"[a-z0-9]+", p12_text))
            t_words = norm_words(title)
            surname = ""
            if first_author:
                fa = first_author.strip()
                surname = (fa.split(",")[0] if "," in fa else fa.split()[-1]).lower()
                surname = re.sub(r"[^a-z]", "", surname)
            if len(t_words) >= 4:
                overlap = sum(1 for w in t_words if w in p12_words) / len(t_words)
                if overlap >= 0.75 and (not surname or len(surname) < 3 or surname in p12_text):
                    return "title_author_verified_manuscript"
            return None
    except Exception:
        return None


def query_unpaywall(doi: str) -> list[str]:
    urls: list[str] = []
    try:
        r = requests.get(
            f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi, safe='')}?email={UNPAYWALL_EMAIL}",
            headers=UA,
            timeout=12,
        )
        if not r.ok:
            return urls
        data = r.json()
        for loc in data.get("oa_locations") or []:
            for k in ("url_for_pdf", "url"):
                u = loc.get(k)
                if u and u.startswith("http") and u not in urls:
                    if k == "url_for_pdf" or any(h in u for h in ("arxiv.org/pdf", "osti.gov/servlets/purl", "pmc.ncbi.nlm.nih.gov", "europepmc.org", ".pdf")):
                        urls.append(u)
    except Exception:
        pass
    return urls


def query_europepmc(doi: str) -> list[str]:
    urls: list[str] = []
    try:
        q = urllib.parse.quote(f'DOI:"{doi}"')
        r = requests.get(
            f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={q}&format=json&resultType=core",
            headers=UA,
            timeout=12,
        )
        if not r.ok:
            return urls
        for res in (r.json().get("resultList") or {}).get("result") or []:
            pmcid = res.get("pmcid")
            if pmcid:
                num = re.sub(r"^PMC", "", pmcid, flags=re.I)
                urls.append(f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{num}.1/PMC{num}.1.pdf")
                urls.append(f"https://europepmc.org/articles/PMC{num}?pdf=render")
            for ft in (res.get("fullTextUrlList") or {}).get("fullTextUrl") or []:
                if ft.get("documentStyle") == "pdf" and ft.get("availabilityCode") in ("OA", "F"):
                    u = ft.get("url")
                    if u and u not in urls:
                        urls.append(u)
    except Exception:
        pass
    return urls


def query_semantic_scholar_batch(dois: list[str]) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for i in range(0, len(dois), 100):
        batch = dois[i : i + 100]
        try:
            r = requests.post(
                "https://api.semanticscholar.org/graph/v1/paper/batch?fields=externalIds,openAccessPdf",
                json={"ids": [f"DOI:{d}" for d in batch]},
                headers=UA,
                timeout=20,
            )
            if not r.ok:
                continue
            for doi, item in zip(batch, r.json()):
                if not item:
                    continue
                urls = []
                oap = (item.get("openAccessPdf") or {}).get("url")
                if oap and oap.startswith("http"):
                    urls.append(oap)
                ext = item.get("externalIds") or {}
                if ext.get("ArXiv"):
                    urls.append(f"https://arxiv.org/pdf/{ext['ArXiv']}.pdf")
                if ext.get("PubMedCentral"):
                    num = re.sub(r"^PMC", "", str(ext["PubMedCentral"]), flags=re.I)
                    urls.append(f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{num}.1/PMC{num}.1.pdf")
                if urls:
                    out[doi] = urls
        except Exception:
            pass
        time.sleep(0.5)
    return out


def query_arxiv_by_title(title: str) -> list[str]:
    clean = re.sub(r"[^A-Za-z0-9\s]", " ", title or "")
    words = [w for w in clean.split() if len(w) >= 4][:8]
    if len(words) < 4:
        return []
    q = " AND ".join(f"ti:{w}" for w in words[:6])
    try:
        r = requests.get(
            f"https://export.arxiv.org/api/query?search_query={urllib.parse.quote(q)}&max_results=3",
            headers=UA,
            timeout=15,
        )
        if not r.ok:
            return []
        root = ET.fromstring(r.text)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        urls = []
        for entry in root.findall("a:entry", ns):
            eid = entry.findtext("a:id", "", ns)
            if "/abs/" in eid:
                arxiv_id = eid.split("/abs/")[-1].strip()
                urls.append(f"https://arxiv.org/pdf/{arxiv_id}.pdf")
        return urls
    except Exception:
        return []


def main() -> None:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    LOC_DIR.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        missing = [
            dict(r)
            for r in conn.execute(
                """
                SELECT paper_id, doi, title, first_author, journal, pub_year, cited_by_count, era_category, oa_url
                FROM papers
                WHERE (pdf_path IS NULL OR pdf_path = '')
                  AND doi NOT LIKE '%/review%'
                  AND doi NOT LIKE '%/response%'
                  AND doi NOT LIKE '%/decision%'
                ORDER BY
                  CASE WHEN era_category = 'foundational_classic' THEN 0
                       WHEN era_category = 'recent_2021_2026' THEN 1
                       ELSE 2 END,
                  cited_by_count DESC
                """
            )
        ]

    files_path = LOC_DIR / "files.json"
    files_json = json.loads(files_path.read_text()) if files_path.exists() else {}
    checks_path = LOC_DIR / "version_checks.json"
    checks = json.loads(checks_path.read_text()) if checks_path.exists() else {}

    # Filter out any already in files.json
    targets = [r for r in missing if r["doi"].lower() not in files_json]
    print(f"Scanning {len(targets)} missing real DB papers across Unpaywall, Semantic Scholar, EuropePMC & arXiv...", flush=True)

    # 1. Batch Semantic Scholar lookup (fast: 2 POSTs for ~188 DOIs)
    s2_map = query_semantic_scholar_batch([r["doi"].lower() for r in targets])
    print(f"  Semantic Scholar hits: {len(s2_map)}", flush=True)

    # 2. Parallel Unpaywall + EuropePMC lookup
    cand_urls: dict[str, list[str]] = {r["doi"].lower(): [] for r in targets}
    for d, us in s2_map.items():
        cand_urls[d].extend(us)

    def lookup_one(r: dict[str, Any]) -> tuple[str, list[str]]:
        doi = r["doi"].lower()
        found: list[str] = []
        found.extend(query_unpaywall(doi))
        found.extend(query_europepmc(doi))
        return doi, found

    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(lookup_one, r) for r in targets]
        for fut in as_completed(futs):
            doi, urls = fut.result()
            for u in urls:
                if u not in cand_urls[doi]:
                    cand_urls[doi].append(u)

    # 3. Also query arXiv by title for top-35 highest-citation still-empty classic/recent papers
    arxiv_checked = 0
    for r in targets:
        doi = r["doi"].lower()
        if not cand_urls[doi] and (r["era_category"] == "foundational_classic" or (r["cited_by_count"] or 0) >= 25):
            ax_urls = query_arxiv_by_title(r["title"])
            for u in ax_urls:
                if u not in cand_urls[doi]:
                    cand_urls[doi].append(u)
            arxiv_checked += 1
            time.sleep(0.35)
            if arxiv_checked >= 35:
                break

    with_candidates = [r for r in targets if cand_urls[r["doi"].lower()]]
    print(f"  Total missing papers with >=1 public OA candidate URL: {len(with_candidates)}", flush=True)

    # 4. Polite download & strict verification
    sess = requests.Session()
    sess.headers.update(UA)
    blocked_hosts: set[str] = set()
    downloaded_doi: list[dict[str, Any]] = []
    downloaded_ms: list[dict[str, Any]] = []
    failed_attempts: list[dict[str, Any]] = []

    for r in with_candidates:
        doi = r["doi"].lower()
        urls = cand_urls[doi]
        got = False
        for u in urls:
            host = (urlparse(u).hostname or "").lower()
            if not host or host == "doi.org" or host in blocked_hosts:
                continue
            try:
                resp = sess.get(u, timeout=(6, 22), stream=True, allow_redirects=True)
                if resp.status_code in (401, 403, 429):
                    if host not in ("pmc-oa-opendata.s3.amazonaws.com", "europepmc.org", "arxiv.org", "www.osti.gov"):
                        blocked_hosts.add(host)
                    continue
                if not resp.ok:
                    continue
                buf = bytearray()
                for chunk in resp.iter_content(65536):
                    buf.extend(chunk)
                    if len(buf) > 64 * 1024 * 1024:
                        raise ValueError("oversize")
                raw = bytes(buf)
                verdict = verify_pdf(raw, doi, r["title"], r.get("first_author") or "")
                if verdict == "doi_verified":
                    fname = f"BST_{r['pub_year']}_" + re.sub("[^a-z0-9._-]", "_", doi) + ".pdf"
                    dest = PDF_DIR / fname
                    if not dest.exists():
                        dest.write_bytes(raw)
                    files_json[doi] = fname
                    downloaded_doi.append({"paper_id": r["paper_id"], "doi": doi, "file": fname, "host": host, "url": u})
                    print(f"  [DOI OK] id={r['paper_id']} ({r['pub_year']}) {doi} <- {host}", flush=True)
                    got = True
                    break
                elif verdict == "title_author_verified_manuscript":
                    suffix = "_arXiv预印本.pdf" if "arxiv.org" in host else "_机构存档稿.pdf"
                    fname = f"BST_{r['pub_year']}_" + re.sub("[^a-z0-9._-]", "_", doi) + suffix
                    dest = PDF_DIR / fname
                    if not dest.exists():
                        dest.write_bytes(raw)
                    files_json[doi] = fname
                    checks[doi] = {
                        "name": fname,
                        "sha256": sha256(raw).hexdigest(),
                        "source_url": u,
                        "note": "Verified OA repository/preprint (>=75% distinctive title token match + first-author match).",
                    }
                    downloaded_ms.append({"paper_id": r["paper_id"], "doi": doi, "file": fname, "host": host, "url": u})
                    print(f"  [MS OK]  id={r['paper_id']} ({r['pub_year']}) {doi} <- {host}", flush=True)
                    got = True
                    break
            except Exception:
                continue
            finally:
                time.sleep(0.35)
        if not got:
            failed_attempts.append({"paper_id": r["paper_id"], "doi": doi, "urls_tried": urls[:3]})

    files_path.write_text(json.dumps(files_json, indent=1, ensure_ascii=False), encoding="utf-8")
    checks_path.write_text(json.dumps(checks, indent=2, ensure_ascii=False), encoding="utf-8")

    # Sync newly acquired PDFs directly into SQLite DB (only updating pdf_path & curation_status)
    newly_added = downloaded_doi + downloaded_ms
    with sqlite3.connect(DB_PATH) as conn:
        for item in newly_added:
            conn.execute(
                """
                UPDATE papers
                SET pdf_path = ?,
                    curation_status = CASE WHEN curation_status = 'metadata_only' THEN 'pdf_acquired' ELSE curation_status END,
                    updated_at = strftime('%Y-%m-%dT%H:%M:%SZ', 'now')
                WHERE paper_id = ?
                """,
                (f"data/raw/pdfs/{item['file']}", item["paper_id"]),
            )
        conn.commit()
        total_pdf = conn.execute("SELECT COUNT(*) FROM papers WHERE pdf_path IS NOT NULL AND pdf_path != ''").fetchone()[0]

    report = {
        "targets_scanned": len(targets),
        "with_public_oa_candidates": len(with_candidates),
        "new_doi_verified_count": len(downloaded_doi),
        "new_manuscript_verified_count": len(downloaded_ms),
        "total_newly_downloaded": len(newly_added),
        "total_db_pdfs_now": total_pdf,
        "blocked_hosts_skipped": sorted(blocked_hosts),
        "downloaded_doi": downloaded_doi,
        "downloaded_manuscripts": downloaded_ms,
        "failed_candidate_count": len(failed_attempts),
    }
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nPublic OA sweep complete! New PDFs: {len(newly_added)} (DOI={len(downloaded_doi)}, MS={len(downloaded_ms)}); Total DB PDFs = {total_pdf}")


if __name__ == "__main__":
    main()
