#!/usr/bin/env python3
"""Targeted search for 1980-2007 BST classics and 2018-2026 RT peak-migration papers across diverse publishers."""
import json
import os
import time
import urllib.parse
import urllib.request
import pandas as pd

HEADERS = {"User-Agent": "BST-RT-Migration-Review/1.0 (mailto:bst.review.audit@gmail.com)"}


def fetch_json(url, timeout=20, retries=3):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:
            if attempt == retries - 1:
                print(f"  [WARN] failed {url[:90]}: {e}")
                return None
            time.sleep(1.5 * (attempt + 1))


def reconstruct_abstract(inv_idx):
    if not inv_idx or not isinstance(inv_idx, dict):
        return ""
    words = [(p, w) for w, ps in inv_idx.items() for p in ps]
    words.sort(key=lambda x: x[0])
    return " ".join(w for _, w in words)


def query_openalex(search_query, year_filter, per_page=60, pages=2, sort="cited_by_count:desc"):
    results = []
    for page in range(1, pages + 1):
        params = urllib.parse.urlencode({
            "search": search_query,
            "filter": f"publication_year:{year_filter},has_doi:true",
            "sort": sort,
            "per-page": per_page,
            "page": page,
        })
        url = f"https://api.openalex.org/works?{params}"
        data = fetch_json(url)
        if not data or not data.get("results"):
            break
        for item in data["results"]:
            doi = (item.get("doi") or "").replace("https://doi.org/", "").strip().lower()
            if not doi:
                continue
            src = (item.get("primary_location") or {}).get("source") or {}
            authorships = item.get("authorships") or []
            first_author = authorships[0].get("author", {}).get("display_name", "") if authorships else ""
            results.append({
                "doi": doi,
                "title": (item.get("title") or "").strip(),
                "year": item.get("publication_year"),
                "first_author": first_author,
                "journal": src.get("display_name") or "",
                "publisher": src.get("host_organization_name") or "",
                "cited_by_count": item.get("cited_by_count", 0),
                "is_oa": (item.get("open_access") or {}).get("is_oa", False),
                "oa_url": (item.get("open_access") or {}).get("oa_url") or "",
                "abstract": reconstruct_abstract(item.get("abstract_inverted_index")),
                "referenced_works": item.get("referenced_works") or [],
                "openalex_id": item.get("id") or "",
                "source_channel": "openalex_targeted",
            })
        time.sleep(0.2)
    return results


extra = []
# 1980-1999 classic physical & process baselines
queries_early = [
    ("Bi2Te3 donor-like plastic deformation telluride", "1980-1999"),
    ("Bi0.5Sb1.5Te3 hot pressed zone melted thermoelectric", "1980-1999"),
    ("Bi2Te3 Sb2Te3 solid solution carrier concentration Seebeck", "1980-1999"),
    ("bismuth telluride Peltier cooler figure of merit ZT", "1980-1999"),
    ("Bi2Te3-xSex thermoelectric n-type zone melting", "1980-1999"),
    # 2000-2007 early MA/SPS/nanocomposite
    ("Bi0.5Sb1.5Te3 excess Te carrier concentration thermoelectric", "2000-2007"),
    ("Bi0.4Sb1.6Te3 thermoelectric bulk sintering", "2000-2007"),
    ("Bi2Te3 nanocomposite hydrothermal spark plasma sintering ZT", "2000-2007"),
    ("Bi2Te2.7Se0.3 zone melting spark plasma sintering thermoelectric", "2000-2007"),
    # 2008-2017 high zT peak shift vs low T_max
    ("Bi0.5Sb1.5Te3 bipolar lattice thermal conductivity peak ZT", "2008-2017"),
    ("Bi0.4Sb1.6Te3 liquid phase sintering dislocation ZT", "2008-2017"),
    ("Bi0.48Sb1.52Te3 thermoelectric bulk", "2008-2017"),
    ("Bi0.5Sb1.5Te3 hot forging texture thermoelectric", "2008-2017"),
    # 2018-2026 RT cooling & peak migration back to RT (Science, Nature, Wiley, Elsevier, ACS, RSC, AIP, APS)
    ("Bi0.5Sb1.5Te3 near room temperature cooling thermoelectric ZT", "2018-2026"),
    ("Bi0.4Sb1.6Te3 room temperature ZT peak shift thermoelectric", "2018-2026"),
    ("BiSbTe band engineering antisite defect room temperature thermoelectric", "2018-2026"),
    ("bismuth antimony telluride thermoelectric cooling Peltier delta Tmax", "2018-2026"),
]

for q, yf in queries_early:
    print(f"Query [{yf}]: {q}")
    extra += query_openalex(q, yf, per_page=50, pages=1)

# Merge with previous raw_search_results.json
prev = pd.read_json("review_rt_migration/data/interim/raw_search_results.json")
df_extra = pd.DataFrame(extra)
merged = pd.concat([prev, df_extra], ignore_index=True).drop_duplicates(subset=["doi"])
print(f"Total unique DOIs after targeted search: {len(merged)} (was {len(prev)})")
merged.to_json("review_rt_migration/data/interim/raw_search_results_v2.json", orient="records", force_ascii=False, indent=2)
