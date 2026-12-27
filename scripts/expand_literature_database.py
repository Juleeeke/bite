#!/usr/bin/env python3
"""Systematic PRISMA-grade literature database expansion for p-type Bi_xSb_{2-x}Te_3 review (v4).

Uses legal, open scholarly REST APIs (OpenAlex & Crossref) with full raw JSONL archiving,
publisher extraction, DOI deduplication, peer-review/erratum flagging, gap-topic tagging,
and reproducible PRISMA flow counts. Zero fabrication; preserves all existing DB paper_ids.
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

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from bst_review.config import load_search_config
from bst_review.literature.classifier import PaperClassifier
from bst_review.literature.clients import (
    clean_abstract_text,
    normalize_doi,
    reconstruct_openalex_abstract,
)

RAW_OA_DIR = ROOT / "data" / "raw" / "openalex_v4"
RAW_CR_DIR = ROOT / "data" / "raw" / "crossref_v4"
INTERIM_V4_DIR = ROOT / "data" / "interim" / "v4_expansion"
MAIN_REPO = Path("/Users/juleyau/code/综述")

HEADERS = {
    "User-Agent": "BST-Thermoelectric-Review-v4/1.0 (mailto:research-review@bst-thermoelectric.local)",
    "Accept": "application/json",
}

# Systematic PRISMA OpenAlex queries (all use title_and_abstract.search except noted)
OPENALEX_QUERIES: list[dict[str, Any]] = [
    {
        "id": "S1_core_ta",
        "stage": "core",
        "description": "Core Bi_xSb_{2-x}Te_3 / BiSbTe / bismuth antimony telluride thermoelectrics (all years)",
        "filter": (
            'title_and_abstract.search:("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "Bi0.3Sb1.7Te3" '
            'OR "Bi0.48Sb1.52Te3" OR "BixSb2-xTe3" OR "BiSbTe" OR "Bi-Sb-Te" '
            'OR "bismuth antimony telluride") AND thermoelectric'
        ),
        "sort": "cited_by_count:desc",
        "max_pages": 10,  # ~1488 hits => 8 pages
    },
    {
        "id": "S2_core_parens",
        "stage": "core",
        "description": "Parentheses solid-solution formulas (Bi,Sb)2Te3 / Bi2Te3-Sb2Te3 (all years)",
        "filter": (
            'title_and_abstract.search:("(Bi,Sb)2Te3" OR "Bi2Te3-Sb2Te3" OR "Sb2Te3-Bi2Te3") '
            "AND thermoelectric"
        ),
        "sort": "cited_by_count:desc",
        "max_pages": 4,  # ~405 hits => 3 pages
    },
    {
        "id": "S3_device_module",
        "stage": "device_g4",
        "description": "Device/module efficiency, cooling dTmax, unicouple, barrier layer (G4/G5)",
        "filter": (
            'title_and_abstract.search:("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "BiSbTe" '
            'OR "Bi-Sb-Te" OR "bismuth antimony telluride" OR "Bi2Te3") AND thermoelectric '
            'AND ("conversion efficiency" OR "module efficiency" OR "cooling performance" '
            'OR "maximum temperature difference" OR "unicouple" OR "barrier layer")'
        ),
        "sort": "cited_by_count:desc",
        "max_pages": 5,  # ~655 hits => 4 pages
    },
    {
        "id": "S4_reviews_2018_2026",
        "stage": "reviews",
        "description": "Competing reviews, roadmaps, perspectives on Bi2Te3/BiSbTe (2018-2026)",
        "filter": (
            'title_and_abstract.search:("Bi2Te3" OR "bismuth telluride" OR "bismuth antimony telluride" '
            'OR "BiSbTe") AND thermoelectric AND (review OR roadmap OR perspective),'
            "publication_year:2018-2026"
        ),
        "sort": "cited_by_count:desc",
        "max_pages": 2,  # ~218 hits => 2 pages
    },
    {
        "id": "S5_gap_dft_ml",
        "stage": "gap_dft_ml",
        "description": "DFT, first-principles, Boltzmann transport, machine learning on BST",
        "filter": (
            'title_and_abstract.search:("Bi0.5Sb1.5Te3" OR "BiSbTe" OR "Bi-Sb-Te" '
            'OR "bismuth antimony telluride" OR "(Bi,Sb)2Te3") AND thermoelectric '
            'AND ("first-principles" OR "DFT" OR "density functional" OR "machine learning" '
            'OR "formation energy" OR "Boltzmann")'
        ),
        "sort": "cited_by_count:desc",
        "max_pages": 1,  # ~58 hits => 1 page
    },
    {
        "id": "S6_gap_ntype_pair",
        "stage": "gap_ntype",
        "description": "n-type Bi2Te2.7Se0.3 / Bi2Te3-xSex counterpart pairing for BST modules",
        "filter": (
            'title_and_abstract.search:("Bi2Te2.7Se0.3" OR "Bi2Te2.8Se0.2" OR "Bi2Te3-xSex") '
            'AND ("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "BiSbTe" OR "p-type" OR module OR unicouple) '
            "AND thermoelectric"
        ),
        "sort": "cited_by_count:desc",
        "max_pages": 1,  # ~184 hits => 1 page
    },
    {
        "id": "S7_gap_aging_mech",
        "stage": "gap_g3_g5",
        "description": "Thermal cycling, aging, stability, reliability, flexural/compressive strength",
        "filter": (
            'title_and_abstract.search:("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "BiSbTe" OR "Bi2Te3") '
            'AND thermoelectric AND ("thermal cycling" OR "long-term stability" OR aging OR ageing '
            'OR "service life" OR reliability OR "flexural strength" OR "compressive strength")'
        ),
        "sort": "cited_by_count:desc",
        "max_pages": 2,  # ~295 hits => 2 pages
    },
    {
        "id": "S8a_gap_cost_recycle_top",
        "stage": "gap_cost_recycle",
        "description": "Recycling, sustainability, LCA, cost, Te scarcity (top-cited 200)",
        "filter": (
            'title_and_abstract.search:("bismuth telluride" OR "Bi2Te3" OR "BiSbTe" OR "tellurium") '
            'AND thermoelectric AND (recycling OR recycled OR sustainability OR "life cycle" '
            "OR scarcity OR circular OR recovery)"
        ),
        "sort": "cited_by_count:desc",
        "max_pages": 1,
    },
    {
        "id": "S8b_gap_cost_recycle_recent",
        "stage": "gap_cost_recycle",
        "description": "Recycling, sustainability, LCA, cost, Te scarcity (2021-2026 top-cited 200)",
        "filter": (
            'title_and_abstract.search:("bismuth telluride" OR "Bi2Te3" OR "BiSbTe" OR "tellurium") '
            'AND thermoelectric AND (recycling OR recycled OR sustainability OR "life cycle" '
            "OR scarcity OR circular OR recovery),publication_year:2021-2026"
        ),
        "sort": "cited_by_count:desc",
        "max_pages": 1,
    },
    {
        "id": "S9a_gap_scale_mfg_top",
        "stage": "gap_scale_mfg",
        "description": "Scalable manufacturing, batch, reproducibility, AM/3D printing (top-cited 200)",
        "filter": (
            'title_and_abstract.search:("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "BiSbTe" OR "Bi2Te3") '
            'AND thermoelectric AND ("scalable" OR "batch" OR "reproducibility" OR "industrial" '
            'OR "mass production" OR "large-scale" OR "additive manufacturing" OR "3D printing")'
        ),
        "sort": "cited_by_count:desc",
        "max_pages": 1,
    },
    {
        "id": "S9b_gap_scale_mfg_2023_2026",
        "stage": "gap_scale_mfg",
        "description": "Scalable manufacturing, batch, reproducibility, AM/3D printing (2023-2026)",
        "filter": (
            'title_and_abstract.search:("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "BiSbTe" OR "Bi2Te3") '
            'AND thermoelectric AND ("scalable" OR "batch" OR "reproducibility" OR "industrial" '
            'OR "mass production" OR "large-scale" OR "additive manufacturing" OR "3D printing"),'
            "publication_year:2023-2026"
        ),
        "sort": "cited_by_count:desc",
        "max_pages": 1,
    },
]

# Additional foundational / classic / competing-review Crossref queries (titles/authors to verify real DOIs)
TARGETED_CROSSREF_SEARCHES = [
    ("C_Goldsmid_1954", "The use of semiconductors in thermoelectric refrigeration Goldsmid"),
    ("C_Goldsmid_1958", "The thermal conductivity of bismuth telluride Goldsmid"),
    ("C_Witting_2019", "The Thermoelectric Properties of Bismuth Telluride Witting"),
    ("C_Witting_2020_adv", "Thermoelectric transport enhancement Te-rich bismuth antimony telluride Witting"),
    ("C_Dresselhaus_2007", "New Directions for Low-Dimensional Thermoelectric Materials Dresselhaus"),
    ("C_Heremans_2008", "Enhancement of Thermoelectric Efficiency in PbTe by Distortion of the Electronic Density of States"),
    ("C_Biswas_2012", "High-performance bulk thermoelectrics with all-scale hierarchical architectures"),
    ("C_Poudel_2008", "High-Thermoelectric Performance of Nanostructured Bismuth Antimony Telluride Bulk Alloys"),
    ("C_Ma_2008", "Enhanced Thermoelectric Figure-of-Merit in p-Type Nanostructured Bismuth Antimony Telluride"),
    ("C_Xie_2009", "Unique nanostructures and enhanced thermoelectric performance of melt-spun BiSbTe"),
    ("C_Xie_2010", "Identifying the Specific Nanostructures Responsible for the High Thermoelectric Performance of (Bi,Sb)2Te3"),
    ("C_Tang_2007", "Preparation of bulk Bi2Te3 with layered nanostructures and enhanced thermoelectric properties"),
    ("C_Kim_2015_Sci", "Dense dislocation arrays embedded in grain boundaries for high-performance bulk thermoelectrics"),
    ("C_Kim_2015_PNAS", "Characterization of Lorenz number with Seebeck coefficient measurement Kim"),
    ("C_Hu_2014", "Point defect engineering of high-performance bismuth-telluride-based thermoelectric materials"),
    ("C_Hu_2015_AFM", "Tuning Multiscale Microstructures to Enhance Thermoelectric Performance of n-Type Bismuth-Telluride-Based"),
    ("C_Xie_2013_JMCA", "Beneficial contribution of alloy disorder to electron and phonon transport in BiSbTe"),
    ("C_Snyder_2020_weighted", "Weighted mobility Snyder Kang"),
    ("C_Hong_2018_AdvMater", "High-performance bismuth telluride-based thermoelectric materials Hong"),
    ("C_Zhu_2017_AdvMater", "Compromise and Synergy in High-Efficiency Thermoelectric Materials Zhu"),
    ("C_Hao_2016_EES", "High efficiency Bi2Te3-based materials and devices for thermoelectric power generation"),
    ("C_Boor_2021_thermoelectric", "Development of thermoelectric generators modules Bi2Te3"),
    ("C_Gaultois_2013", "Data-driven review of thermoelectric materials performance and resource scarcity"),
    ("C_Katsura_2019", "Starrydata open dataset thermoelectric"),
    ("C_Amatya_2012", "Economic and scalability analysis thermoelectric bismuth telluride"),
]


def _get_json(session: requests.Session, url: str, params: dict[str, Any] | None = None, retries: int = 3) -> tuple[dict[str, Any], dict[str, str]]:
    last_exc: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            r = session.get(url, params=params, timeout=30)
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (2 ** (attempt - 1)))
                continue
            r.raise_for_status()
            return r.json(), dict(r.headers)
        except Exception as exc:
            last_exc = exc
            time.sleep(1.5 * (2 ** (attempt - 1)))
    raise RuntimeError(f"Failed GET {url}: {last_exc}")


def _write_jsonl(path: Path, items: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        for item in items:
            fh.write(json.dumps(item, ensure_ascii=False) + "\n")


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    items = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                items.append(json.loads(line))
    return items


def normalize_publisher(raw_pub: str | None, journal: str | None = None, doi: str | None = None) -> str:
    """Normalize publisher name from OpenAlex host_organization_name / Crossref publisher / DOI prefix."""
    p = (raw_pub or "").strip()
    pl = p.lower()
    d = (doi or "").lower()
    if "elsevier" in pl or "science direct" in pl or d.startswith("10.1016/"):
        return "Elsevier"
    if "wiley" in pl or d.startswith("10.1002/"):
        return "Wiley"
    if "american chemical society" in pl or d.startswith("10.1021/"):
        return "ACS"
    if "royal society of chemistry" in pl or d.startswith("10.1039/"):
        return "RSC"
    if "springer" in pl or "nature portfolio" in pl or "nature publishing" in pl or d.startswith(("10.1038/", "10.1007/")):
        return "Springer Nature"
    if "american association for the advancement of science" in pl or d.startswith("10.1126/"):
        return "AAAS"
    if "american institute of physics" in pl or "aip publishing" in pl or d.startswith("10.1063/"):
        return "AIP"
    if "american physical society" in pl or d.startswith("10.1103/"):
        return "APS"
    if "institute of physics" in pl or "iop publishing" in pl or d.startswith("10.1088/"):
        return "IOP"
    if "taylor" in pl or "informa" in pl or d.startswith("10.1080/"):
        return "Taylor & Francis"
    if "mdpi" in pl or d.startswith("10.3390/"):
        return "MDPI"
    if "ieee" in pl or d.startswith("10.1109/"):
        return "IEEE"
    if "oxford university press" in pl or d.startswith("10.1093/"):
        return "Oxford University Press"
    if "sage" in pl or d.startswith("10.1177/"):
        return "SAGE"
    if "frontiers" in pl or d.startswith("10.3389/"):
        return "Frontiers"
    if "tsinghua" in pl or d.startswith("10.26599/"):
        return "Tsinghua / SciOpen"
    if "scientific.net" in pl or "trans tech" in pl or d.startswith("10.4028/"):
        return "Trans Tech"
    if "publons" in pl or "publons" in (journal or "").lower():
        return "Publons (peer-review)"
    if p:
        return p
    return "Unknown"


def parse_openalex_item(item: dict[str, Any], query_id: str) -> dict[str, Any]:
    doi = normalize_doi(item.get("doi"))
    authorships = item.get("authorships") or []
    author_names = [
        a.get("author", {}).get("display_name", "").strip()
        for a in authorships
        if isinstance(a, dict) and a.get("author", {}).get("display_name")
    ]
    primary_loc = item.get("primary_location") or {}
    source = primary_loc.get("source") or {}
    biblio = item.get("biblio") or {}
    fp = biblio.get("first_page") or ""
    lp = biblio.get("last_page") or ""
    pages = f"{fp}-{lp}".strip("-") if (fp or lp) else ""
    oa_info = item.get("open_access") or {}
    oa_url = oa_info.get("oa_url") or primary_loc.get("pdf_url") or ""
    journal = source.get("display_name") or ""
    raw_pub = source.get("host_organization_name") or ""
    return {
        "doi": doi,
        "openalex_id": item.get("id") or "",
        "title": clean_abstract_text(item.get("display_name") or item.get("title") or ""),
        "authors": "; ".join(author_names),
        "first_author": author_names[0] if author_names else "",
        "journal": journal,
        "publisher": normalize_publisher(raw_pub, journal, doi),
        "pub_year": item.get("publication_year"),
        "pub_date": item.get("publication_date") or "",
        "volume": str(biblio.get("volume") or ""),
        "issue": str(biblio.get("issue") or ""),
        "pages": pages,
        "abstract": reconstruct_openalex_abstract(item.get("abstract_inverted_index")),
        "cited_by_count": item.get("cited_by_count"),
        "is_open_access": bool(oa_info.get("is_oa", False)),
        "oa_url": oa_url,
        "doc_type": item.get("type") or "",
        "source_api": "openalex",
        "query_id": query_id,
    }


def parse_crossref_item(item: dict[str, Any], query_id: str) -> dict[str, Any]:
    doi = normalize_doi(item.get("DOI"))
    title_list = item.get("title") or []
    title = clean_abstract_text(title_list[0]) if title_list else ""
    container = item.get("container-title") or []
    journal = container[0] if container else ""
    authors = []
    for a in item.get("author") or []:
        g = (a.get("given") or "").strip()
        f = (a.get("family") or "").strip()
        full = f"{g} {f}".strip() or (a.get("name") or "").strip()
        if full:
            authors.append(full)
    pub_year, pub_date = None, ""
    for key in ("published-print", "published-online", "published", "issued", "created"):
        parts = (item.get(key) or {}).get("date-parts")
        if parts and parts[0]:
            ymd = parts[0]
            pub_year = int(ymd[0]) if ymd[0] else None
            m = int(ymd[1]) if len(ymd) > 1 and ymd[1] else 1
            d = int(ymd[2]) if len(ymd) > 2 and ymd[2] else 1
            pub_date = f"{pub_year:04d}-{m:02d}-{d:02d}" if pub_year else ""
            break
    raw_pub = item.get("publisher") or ""
    return {
        "doi": doi,
        "openalex_id": "",
        "title": title,
        "authors": "; ".join(authors),
        "first_author": authors[0] if authors else "",
        "journal": journal,
        "publisher": normalize_publisher(raw_pub, journal, doi),
        "pub_year": pub_year,
        "pub_date": pub_date,
        "volume": str(item.get("volume") or ""),
        "issue": str(item.get("issue") or ""),
        "pages": str(item.get("page") or ""),
        "abstract": clean_abstract_text(item.get("abstract") or ""),
        "cited_by_count": item.get("is-referenced-by-count"),
        "is_open_access": False,
        "oa_url": "",
        "doc_type": item.get("type") or "",
        "source_api": "crossref",
        "query_id": query_id,
    }


def fetch_openalex_queries(session: requests.Session) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    RAW_OA_DIR.mkdir(parents=True, exist_ok=True)
    all_parsed: list[dict[str, Any]] = []
    query_stats: dict[str, Any] = {}
    rem_credits = None

    for q in OPENALEX_QUERIES:
        qid = q["id"]
        cache_path = RAW_OA_DIR / f"{qid}.jsonl"
        if cache_path.exists() and cache_path.stat().st_size > 0:
            raw_items = _read_jsonl(cache_path)
            parsed = [parse_openalex_item(it, qid) for it in raw_items]
            all_parsed.extend(parsed)
            query_stats[qid] = {
                "stage": q["stage"],
                "description": q["description"],
                "filter": q["filter"],
                "fetched_count": len(raw_items),
                "from_cache": True,
            }
            print(f"[OpenAlex CACHE] {qid}: {len(raw_items)} records")
            continue

        raw_items = []
        total_available = None
        for page in range(1, q["max_pages"] + 1):
            params = {
                "filter": q["filter"],
                "sort": q["sort"],
                "per-page": 200,
                "page": page,
            }
            try:
                payload, hdrs = _get_json(session, "https://api.openalex.org/works", params=params)
                rem_credits = hdrs.get("X-RateLimit-Remaining", rem_credits)
                meta = payload.get("meta") or {}
                total_available = meta.get("count")
                results = payload.get("results") or []
                raw_items.extend(results)
                if len(results) < 200:
                    break
                time.sleep(0.2)
            except Exception as exc:
                print(f"[WARN] OpenAlex {qid} page {page}: {exc}")
                break

        _write_jsonl(cache_path, raw_items)
        parsed = [parse_openalex_item(it, qid) for it in raw_items]
        all_parsed.extend(parsed)
        query_stats[qid] = {
            "stage": q["stage"],
            "description": q["description"],
            "filter": q["filter"],
            "total_available": total_available,
            "fetched_count": len(raw_items),
            "remaining_credits": rem_credits,
            "from_cache": False,
        }
        print(f"[OpenAlex LIVE] {qid}: fetched {len(raw_items)} / {total_available} (rem_credits={rem_credits})")

    return all_parsed, query_stats


def collect_known_priority_dois() -> dict[str, set[str]]:
    """Gather all known priority DOIs from workspace & main repo references (for Crossref verification)."""
    doi_tags: dict[str, set[str]] = {}

    def _add(doi: str | None, tag: str) -> None:
        d = normalize_doi(doi)
        if d:
            doi_tags.setdefault(d, set()).add(tag)

    # 1. configs/priority_dois.txt
    pfile = ROOT / "configs" / "priority_dois.txt"
    if pfile.exists():
        for line in pfile.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                _add(line, "priority_competing_review")

    # 2. Existing DB DOIs
    db_path = ROOT / "data" / "processed" / "bst_thermoelectric.db"
    existing_dois: set[str] = set()
    if db_path.exists():
        with sqlite3.connect(db_path) as con:
            for (d,) in con.execute("SELECT doi FROM papers").fetchall():
                existing_dois.add(normalize_doi(d) or "")

    # 3. Main repo verified_supplementary_refs.json (20 missing from DB)
    supp_path = MAIN_REPO / "gemini_track" / "08_review_draft_zh" / "verified_supplementary_refs.json"
    if supp_path.exists():
        supp = json.loads(supp_path.read_text(encoding="utf-8"))
        for d in supp.keys():
            nd = normalize_doi(d)
            if nd:
                _add(nd, "verified_supp_ref")

    # 4. Manuscript 115 reference DOIs
    ms_path = MAIN_REPO / "gemini_track" / "08_review_draft_zh" / "P型BiSbTe热电材料研究进展综述_期刊排版版.md"
    if ms_path.exists():
        text = ms_path.read_text(encoding="utf-8")
        idx = text.find("## 参考文献")
        refs_text = text[idx:] if idx != -1 else text
        for raw_d in re.findall(r"10\.\d{4,9}/[^\s\)\]>\"']+", refs_text):
            nd = normalize_doi(raw_d)
            if nd:
                _add(nd, "manuscript_v3_ref")

    return doi_tags, existing_dois


def fetch_crossref_targeted(
    session: requests.Session,
    doi_tags: dict[str, set[str]],
    existing_dois: set[str],
    already_seen_dois: set[str],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    RAW_CR_DIR.mkdir(parents=True, exist_ok=True)
    cache_doi_path = RAW_CR_DIR / "priority_doi_lookups.jsonl"
    cache_search_path = RAW_CR_DIR / "targeted_classic_searches.jsonl"

    # A. Direct Crossref lookup for priority DOIs not yet fetched by OpenAlex or missing from DB
    need_lookup = sorted(
        d for d in doi_tags.keys()
        if (d not in already_seen_dois) or (d not in existing_dois)
    )
    if cache_doi_path.exists() and cache_doi_path.stat().st_size > 0:
        raw_lookups = _read_jsonl(cache_doi_path)
        print(f"[Crossref CACHE] priority_doi_lookups: {len(raw_lookups)} records")
    else:
        raw_lookups = []
        for d in need_lookup:
            try:
                payload, _ = _get_json(session, f"https://api.crossref.org/works/{d}")
                msg = payload.get("message")
                if msg:
                    msg["_lookup_tags"] = sorted(doi_tags[d])
                    raw_lookups.append(msg)
                time.sleep(0.1)
            except Exception as exc:
                print(f"[WARN] Crossref DOI {d}: {exc}")
        _write_jsonl(cache_doi_path, raw_lookups)
        print(f"[Crossref LIVE] priority_doi_lookups: fetched {len(raw_lookups)} / {len(need_lookup)}")

    # B. Targeted classic Crossref searches
    if cache_search_path.exists() and cache_search_path.stat().st_size > 0:
        raw_searches = _read_jsonl(cache_search_path)
        print(f"[Crossref CACHE] targeted_classic_searches: {len(raw_searches)} records")
    else:
        raw_searches = []
        for qid, query in TARGETED_CROSSREF_SEARCHES:
            try:
                payload, _ = _get_json(
                    session,
                    "https://api.crossref.org/works",
                    params={"query.bibliographic": query, "rows": 5},
                )
                items = (payload.get("message") or {}).get("items") or []
                for it in items:
                    it["_query_id"] = qid
                    raw_searches.append(it)
                time.sleep(0.12)
            except Exception as exc:
                print(f"[WARN] Crossref search {qid}: {exc}")
        _write_jsonl(cache_search_path, raw_searches)
        print(f"[Crossref LIVE] targeted_classic_searches: fetched {len(raw_searches)}")

    parsed_lookups = [parse_crossref_item(it, "cr_priority_doi") for it in raw_lookups]
    parsed_searches = [parse_crossref_item(it, it.get("_query_id", "cr_classic")) for it in raw_searches]
    return parsed_lookups, parsed_searches


def fetch_crossref_for_2023_and_classics(session: requests.Session) -> list[dict[str, Any]]:
    """Supplement Crossref for 2023 and 2008-2014 to cross-check OpenAlex coverage (PRISMA multi-source)."""
    RAW_CR_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = RAW_CR_DIR / "prisma_crossref_supplement.jsonl"
    if cache_path.exists() and cache_path.stat().st_size > 0:
        raw = _read_jsonl(cache_path)
        print(f"[Crossref CACHE] prisma_crossref_supplement: {len(raw)} records")
        return [parse_crossref_item(it, it.get("_query_id", "cr_supp")) for it in raw]

    cr_queries = [
        ("CR_2023_bst", "Bi0.5Sb1.5Te3 Bi0.4Sb1.6Te3 thermoelectric", 2023, 2023, 100),
        ("CR_2008_2014_ms", "BiSbTe melt spinning point defect thermoelectric", 2008, 2014, 100),
        ("CR_module_eff", "Bi0.5Sb1.5Te3 thermoelectric module conversion efficiency", 2018, 2026, 80),
    ]
    raw = []
    for qid, query, y1, y2, rows in cr_queries:
        try:
            payload, _ = _get_json(
                session,
                "https://api.crossref.org/works",
                params={
                    "query.bibliographic": query,
                    "filter": f"from-pub-date:{y1}-01-01,until-pub-date:{y2}-12-31,type:journal-article",
                    "rows": rows,
                    "sort": "relevance",
                },
            )
            items = (payload.get("message") or {}).get("items") or []
            for it in items:
                it["_query_id"] = qid
                raw.append(it)
            print(f"[Crossref LIVE] {qid}: fetched {len(items)}")
            time.sleep(0.2)
        except Exception as exc:
            print(f"[WARN] Crossref {qid}: {exc}")
    _write_jsonl(cache_path, raw)
    return [parse_crossref_item(it, it.get("_query_id", "cr_supp")) for it in raw]


def main() -> None:
    INTERIM_V4_DIR.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update(HEADERS)

    print("=== Step 1: Systematic OpenAlex Retrieval ===")
    oa_records, oa_stats = fetch_openalex_queries(session)
    oa_dois = {r["doi"] for r in oa_records if r.get("doi")}

    print("\n=== Step 2: Crossref Priority DOIs & Targeted Classics ===")
    doi_tags, existing_dois = collect_known_priority_dois()
    cr_lookups, cr_searches = fetch_crossref_targeted(session, doi_tags, existing_dois, oa_dois)

    print("\n=== Step 3: Crossref Multi-Source Supplement (2023, 2008-2014, modules) ===")
    cr_supp = fetch_crossref_for_2023_and_classics(session)

    # Combine raw records
    all_raw = oa_records + cr_lookups + cr_searches + cr_supp
    raw_df = pd.DataFrame(all_raw)
    raw_df.to_csv(INTERIM_V4_DIR / "v4_raw_records.csv", index=False)

    # Save retrieval stats
    stats = {
        "retrieved_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "openalex_total_raw": len(oa_records),
        "openalex_unique_dois": len(oa_dois),
        "crossref_priority_lookups": len(cr_lookups),
        "crossref_classic_searches": len(cr_searches),
        "crossref_supplement": len(cr_supp),
        "combined_raw_records": len(all_raw),
        "openalex_queries": oa_stats,
    }
    (INTERIM_V4_DIR / "v4_retrieval_stats.json").write_text(
        json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("\n=== Done Phase 1 Retrieval ===")
    print(json.dumps({k: v for k, v in stats.items() if k != "openalex_queries"}, indent=2))


if __name__ == "__main__":
    main()
