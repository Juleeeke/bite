#!/usr/bin/env python3
"""Multi-era literature search (1980-2026) via OpenAlex and EuropePMC, plus local corpus merge."""
import json
import os
import time
import urllib.parse
import urllib.request
import pandas as pd

os.makedirs("review_rt_migration/data/interim", exist_ok=True)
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
    words = []
    for w, pos_list in inv_idx.items():
        for p in pos_list:
            words.append((p, w))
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
            journal = src.get("display_name") or ""
            publisher = src.get("host_organization_name") or ""
            authorships = item.get("authorships") or []
            first_author = authorships[0].get("author", {}).get("display_name", "") if authorships else ""
            results.append({
                "doi": doi,
                "title": (item.get("title") or "").strip(),
                "year": item.get("publication_year"),
                "first_author": first_author,
                "journal": journal,
                "publisher": publisher,
                "cited_by_count": item.get("cited_by_count", 0),
                "is_oa": (item.get("open_access") or {}).get("is_oa", False),
                "oa_url": (item.get("open_access") or {}).get("oa_url") or "",
                "abstract": reconstruct_abstract(item.get("abstract_inverted_index")),
                "referenced_works": item.get("referenced_works") or [],
                "openalex_id": item.get("id") or "",
                "source_channel": "openalex",
            })
        time.sleep(0.25)
    return results


def fetch_openalex_works_by_ids(oa_ids):
    """Fetch referenced works metadata in batches of 50."""
    results = []
    oa_ids = [x.split("/")[-1] for x in oa_ids if x]
    for i in range(0, len(oa_ids), 50):
        batch = oa_ids[i:i+50]
        flt = "openalex:" + "|".join(batch)
        params = urllib.parse.urlencode({"filter": flt, "per-page": 50})
        url = f"https://api.openalex.org/works?{params}"
        data = fetch_json(url)
        if not data or not data.get("results"):
            continue
        for item in data["results"]:
            doi = (item.get("doi") or "").replace("https://doi.org/", "").strip().lower()
            yr = item.get("publication_year")
            if not doi or not yr or yr < 1980:
                continue
            src = (item.get("primary_location") or {}).get("source") or {}
            authorships = item.get("authorships") or []
            first_author = authorships[0].get("author", {}).get("display_name", "") if authorships else ""
            results.append({
                "doi": doi,
                "title": (item.get("title") or "").strip(),
                "year": yr,
                "first_author": first_author,
                "journal": src.get("display_name") or "",
                "publisher": src.get("host_organization_name") or "",
                "cited_by_count": item.get("cited_by_count", 0),
                "is_oa": (item.get("open_access") or {}).get("is_oa", False),
                "oa_url": (item.get("open_access") or {}).get("oa_url") or "",
                "abstract": reconstruct_abstract(item.get("abstract_inverted_index")),
                "referenced_works": [],
                "openalex_id": item.get("id") or "",
                "source_channel": "openalex_ref_snowball",
            })
        time.sleep(0.25)
    return results


def query_epmc(query_str, page_size=100, pages=2):
    results = []
    cursor = "*"
    for _ in range(pages):
        params = urllib.parse.urlencode({
            "query": query_str,
            "resultType": "core",
            "pageSize": page_size,
            "cursorMark": cursor,
            "format": "json",
        })
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{params}"
        data = fetch_json(url)
        if not data:
            break
        items = (data.get("resultList") or {}).get("result") or []
        if not items:
            break
        for it in items:
            doi = (it.get("doi") or "").strip().lower()
            if not doi:
                continue
            yr = it.get("pubYear")
            try:
                yr = int(yr)
            except Exception:
                continue
            authors = it.get("authorString") or ""
            first_author = authors.split(",")[0].strip() if authors else ""
            results.append({
                "doi": doi,
                "pmcid": it.get("pmcid") or "",
                "title": (it.get("title") or "").strip().rstrip("."),
                "year": yr,
                "first_author": first_author,
                "journal": it.get("journalTitle") or "",
                "publisher": "",
                "cited_by_count": it.get("citedByCount", 0),
                "is_oa": it.get("isOpenAccess") == "Y",
                "oa_url": "",
                "abstract": it.get("abstractText") or "",
                "referenced_works": [],
                "openalex_id": "",
                "source_channel": "europepmc",
            })
        next_cursor = data.get("nextCursorMark")
        if not next_cursor or next_cursor == cursor:
            break
        cursor = next_cursor
        time.sleep(0.25)
    return results


all_records = []

# Era 1: 1980-1999
print("Searching Era 1 (1980-1999)...")
all_records += query_openalex("bismuth antimony telluride thermoelectric", "1980-1999", per_page=60, pages=2)
all_records += query_openalex("Bi2Te3 Sb2Te3 thermoelectric figure of merit", "1980-1999", per_page=60, pages=2)
all_records += query_openalex("Bi0.5Sb1.5Te3 thermoelectric", "1980-1999", per_page=50, pages=1)
all_records += query_openalex("Bi2Te3 zone melting Bridgman hot pressing thermoelectric", "1980-1999", per_page=50, pages=1)

# Era 2: 2000-2007
print("Searching Era 2 (2000-2007)...")
all_records += query_openalex("Bi0.5Sb1.5Te3 thermoelectric", "2000-2007", per_page=60, pages=2)
all_records += query_openalex("bismuth antimony telluride mechanical alloying spark plasma sintering", "2000-2007", per_page=60, pages=1)
all_records += query_openalex("Bi2Te3 Sb2Te3 bulk thermoelectric ZT", "2000-2007", per_page=60, pages=1)

# Era 3: 2008-2017
print("Searching Era 3 (2008-2017)...")
all_records += query_openalex("Bi0.5Sb1.5Te3 thermoelectric dislocation liquid-phase nanostructured", "2008-2017", per_page=60, pages=2)
all_records += query_openalex("Bi0.4Sb1.6Te3 thermoelectric bulk ZT", "2008-2017", per_page=60, pages=1)
all_records += query_openalex("bismuth antimony telluride bulk thermoelectric room temperature ZT", "2008-2017", per_page=60, pages=1)
all_records += query_openalex("Bi2Te2.7Se0.3 thermoelectric bulk ZT", "2008-2017", per_page=40, pages=1)

# Era 4: 2018-2026
print("Searching Era 4 (2018-2026)...")
all_records += query_openalex("Bi0.5Sb1.5Te3 room temperature thermoelectric cooling", "2018-2026", per_page=60, pages=2)
all_records += query_openalex("Bi0.4Sb1.6Te3 thermoelectric near room temperature band texture", "2018-2026", per_page=60, pages=2)
all_records += query_openalex("BiSbTe bulk thermoelectric peak temperature bipolar", "2018-2026", per_page=60, pages=1)
all_records += query_openalex("Bi2Te2.7Se0.3 thermoelectric cooling room temperature", "2018-2026", per_page=40, pages=1)

# EuropePMC OA searches for full-text extractable papers (especially 2008-2026)
print("Searching EuropePMC OA...")
all_records += query_epmc('("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "Bi0.48Sb1.52Te3" OR "Bi0.46Sb1.54Te3") AND "thermoelectric" AND ("zT" OR "ZT") AND OPEN_ACCESS:y', page_size=100, pages=2)
all_records += query_epmc('("Bi2Te2.7Se0.3" OR "Bi2Te3-xSex") AND "thermoelectric" AND ("zT" OR "ZT") AND OPEN_ACCESS:y', page_size=50, pages=1)

# Snowball references from classics (Poudel 2008, Kim 2015, Jeon 1991, Snyder 2008) to catch 1980-2007 landmarks
print("Snowballing classic references from landmark OpenAlex works...")
landmark_dois = [
    "10.1126/science.1156446",
    "10.1126/science.aaa4166",
    "10.1016/0022-3697(91)90151-o",
    "10.1021/nl803235n",
    "10.1016/j.jcrysgro.2004.12.144",
]
ref_ids = set()
for ld in landmark_dois:
    d = fetch_json(f"https://api.openalex.org/works/https://doi.org/{ld}")
    if d and d.get("referenced_works"):
        for r in d["referenced_works"]:
            ref_ids.add(r)
    time.sleep(0.2)
if ref_ids:
    snowballed = fetch_openalex_works_by_ids(list(ref_ids))
    # keep 1980-2007 from snowball
    snowballed_early = [r for r in snowballed if 1980 <= (r.get("year") or 0) <= 2007]
    print(f"  Snowballed early (1980-2007) refs: {len(snowballed_early)} out of {len(snowballed)}")
    all_records += snowballed_early

df = pd.DataFrame(all_records)
print("Raw records collected:", len(df), "Unique DOIs:", df["doi"].nunique())
df.to_json("review_rt_migration/data/interim/raw_search_results.json", orient="records", force_ascii=False, indent=2)
print("Saved raw_search_results.json")
