#!/usr/bin/env python3
"""Supplement classic 1980-2017 landmarks, select balanced 4-era corpus, and 100% verify DOIs via Crossref/OpenAlex."""
import json
import os
import re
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
        except Exception:
            if attempt == retries - 1:
                return None
            time.sleep(1.2 * (attempt + 1))


def reconstruct_abstract(inv_idx):
    if not inv_idx or not isinstance(inv_idx, dict):
        return ""
    words = [(p, w) for w, ps in inv_idx.items() for p in ps]
    words.sort(key=lambda x: x[0])
    return " ".join(w for _, w in words)


def query_openalex(search_query, year_filter, per_page=40):
    results = []
    params = urllib.parse.urlencode({
        "search": search_query,
        "filter": f"publication_year:{year_filter},has_doi:true",
        "sort": "cited_by_count:desc",
        "per-page": per_page,
    })
    data = fetch_json(f"https://api.openalex.org/works?{params}")
    if not data or not data.get("results"):
        return results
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
            "source_channel": "openalex_classic_supplement",
        })
    time.sleep(0.2)
    return results


print("Running classic milestone supplement queries...")
supp = []
for q, yf in [
    ("Bi2Te3 donor-like effect antisite defect", "1980-2007"),
    ("Bi0.5Sb1.5Te3 Bridgman single crystal", "1980-2005"),
    ("Bi2Te3 Sb2Te3 Fleurial Stary Horak Caillat", "1980-1999"),
    ("Bi0.5Sb1.5Te3 melt spinning Wenjie Xie Tang", "2008-2015"),
    ("Bi0.5Sb1.5Te3 liquid-phase sintered Hu Zhu", "2012-2017"),
    ("bismuth antimony telluride Nature Materials Science thermoelectric", "2008-2026"),
    ("Bi0.5Sb1.5Te3 Advanced Energy Materials Joule Energy Environmental Science", "2015-2026"),
]:
    supp += query_openalex(q, yf, per_page=35)

# Load all candidate sources
v4 = pd.read_csv("review_v4_en/data/v4_bulk_paired_80.csv")
papers = pd.read_csv("data/processed/papers.csv")
raw = pd.read_json("review_rt_migration/data/interim/raw_search_results_v2.json")
with open("review_v4_en/data/v4_outer_refs.json") as f:
    outer_refs = json.load(f)
epmc_cands = json.load(open("review_v4_en/data/epmc_oa_candidates.json"))

pool = {}

def upsert(rec):
    d = str(rec.get("doi") or "").lower().strip()
    if not d or d == "nan" or not d.startswith("10."):
        return
    yr = rec.get("year")
    try:
        yr = int(yr)
    except Exception:
        return
    if yr < 1980 or yr > 2026:
        return
    if d not in pool:
        pool[d] = {
            "doi": d,
            "year": yr,
            "first_author": str(rec.get("first_author") or ""),
            "title": str(rec.get("title") or ""),
            "journal": str(rec.get("journal") or ""),
            "publisher": str(rec.get("publisher") or ""),
            "abstract": str(rec.get("abstract") or ""),
            "cited_by_count": int(rec.get("cited_by_count") or 0),
            "is_oa": bool(rec.get("is_oa", False)),
            "pmcid": str(rec.get("pmcid") or ""),
            "in_v4": bool(rec.get("in_v4", False)),
            "source_channel": str(rec.get("source_channel") or ""),
        }
    else:
        cur = pool[d]
        for k in ["title", "abstract", "journal", "publisher", "first_author", "pmcid"]:
            if not cur.get(k) and rec.get(k):
                cur[k] = str(rec[k])
        cur["cited_by_count"] = max(cur["cited_by_count"], int(rec.get("cited_by_count") or 0))
        cur["is_oa"] = cur["is_oa"] or bool(rec.get("is_oa", False))
        cur["in_v4"] = cur["in_v4"] or bool(rec.get("in_v4", False))


for _, r in v4.drop_duplicates(subset=["doi"]).iterrows():
    upsert({"doi": r["doi"], "year": r["pub_year"], "first_author": r["first_author"], "publisher": r["publisher"], "in_v4": True, "is_oa": True, "source_channel": "v4_bulk_paired_80"})

for _, r in papers.iterrows():
    upsert({"doi": r["doi"], "year": r["pub_year"], "first_author": r.get("first_author",""), "title": r.get("title",""), "journal": r.get("journal",""), "abstract": r.get("abstract",""), "cited_by_count": r.get("cited_by_count",0), "is_oa": r.get("is_open_access",False), "source_channel": "papers_csv"})

for _, r in raw.iterrows():
    upsert(r.to_dict())

for r in supp:
    upsert(r)

for r in epmc_cands:
    upsert({"doi": r.get("doi"), "year": r.get("year"), "title": r.get("title"), "journal": r.get("journal"), "abstract": r.get("abstract"), "pmcid": r.get("pmcid"), "is_oa": True, "publisher": r.get("pub",""), "source_channel": "epmc_oa_candidates"})

# Also include local PDFs from 全库索引.csv
idx = pd.read_csv("data/processed/fulltext/全库索引.csv")
for _, r in idx.iterrows():
    d = str(r.get("DOI") or "").lower().strip()
    m = re.search(r"(19\d\d|20\d\d)", str(r.get("作者与年（索引）") or ""))
    if d and m:
        upsert({"doi": d, "year": int(m.group(1)), "title": r.get("题名",""), "source_channel": "local_pdf_index"})

df = pd.DataFrame(pool.values())
print(f"Total merged unique DOIs (1980-2026): {len(df)}")


def classify_and_score(row):
    t = (str(row.get("title","")) + " " + str(row.get("abstract",""))).lower()
    tl = str(row.get("title","")).lower()
    if row["in_v4"]:
        return 100, "p-BST"
    # Hard exclusions
    if any(b in tl for b in ["topological insulator", "majorana", "quantum hall", "superconduct", "photodetector", "solar cell", "battery", "anode", "cathode", "supercapacitor", "cataly", "spintronic", "quantum anomalous", "weyl", "dirac", "sensor"]):
        if not ("zt" in t and ("bi0.5sb1.5te3" in t or "bi0.4sb1.6te3" in t or "bisbte" in t)):
            return -20, "exclude"
    is_film = any(fk in tl for fk in ["thin film", "thin-film", "flexible", "wearable", "textile", "fabric", "ink", "printed", "electrodeposit", "sputter", "evaporat", "pld", "mocvd", "nanowire", "nanosheet", "superlattice"])
    has_pbst = any(k in t for k in ["bi0.5sb1.5te3", "bi0.4sb1.6te3", "bi0.48sb1.52te3", "bi0.46sb1.54te3", "bi0.3sb1.7te3", "bixsb2-xte3", "bi2-xsbxte3", "(bi,sb)2te3", "bisbte", "bismuth antimony telluride", "bi2te3-sb2te3", "bi2te3)0.25", "sb2te3)0.75", "sb2te3)75"])
    has_nbts = any(k in t for k in ["bi2te2.7se0.3", "bi2te3-xsex", "bi2(te,se)3", "bisete", "n-type bi2te3", "n-type bismuth telluride"])
    has_bi2te3 = any(k in t for k in ["bi2te3", "bismuth telluride", "sb2te3"])
    has_te = any(k in t for k in ["thermoelectric", "seebeck", "figure of merit", "figure-of-merit", "peltier", "zt", "power factor"])
    if not ((has_pbst or has_nbts or has_bi2te3) and has_te):
        return -10, "exclude"
    score = 0
    mat = "经典Bi2Te3基线"
    if has_pbst:
        score += 35
        mat = "p-BST"
    elif has_nbts:
        score += 20
        mat = "n-BTS"
    elif has_bi2te3:
        score += 12
        mat = "经典Bi2Te3基线"
    if any(bk in t for bk in ["bulk", "sinter", "hot press", "hot-press", "zone melt", "zone-melt", "bridgman", "ingot", "mechanical alloy", "ball mill", "melt spin", "forging", "extrusion", "single crystal", "polycrystal", "p-type"]):
        score += 20
    if any(pk in t for pk in ["zt", "figure of merit", "peak", "room temperature", "300 k", "bipolar", "thermal conductivity", "carrier", "donor-like", "antisite", "dislocation"]):
        score += 15
    if row["pmcid"]:
        score += 8
    if is_film:
        if row["year"] <= 2005:
            score -= 10
        else:
            score -= 30
    return score, mat


res = df.apply(classify_and_score, axis=1)
df["rel_score"] = [r[0] for r in res]
df["mat_guess"] = [r[1] for r in res]

# Select balanced candidates per era
cand = df[df["rel_score"] >= 30].copy()
print("Candidates with rel_score >= 30:", len(cand))
for lo, hi, lbl in [(1980, 1999, "1980-1999"), (2000, 2007, "2000-2007"), (2008, 2017, "2008-2017"), (2018, 2026, "2018-2026")]:
    s = cand[(cand["year"]>=lo)&(cand["year"]<=hi)]
    print(f"  {lbl}: {len(s)} (p-BST={(s['mat_guess']=='p-BST').sum()}, n-BTS={(s['mat_guess']=='n-BTS').sum()}, Bi2Te3={(s['mat_guess']=='经典Bi2Te3基线').sum()})")

# Keep all 1980-2017 relevant candidates + top 130 from 2018-2026 (always keeping in_v4 + pmcid + non-MDPI high-impact diverse publishers)
c1 = cand[cand["year"] <= 2017].copy()
c2 = cand[cand["year"] >= 2018].copy()
# Prioritize in_v4, high rel_score, pmcid, non-MDPI diversity, cited_by_count
c2["is_mdpi"] = c2["publisher"].str.lower().str.contains("mdpi", na=False) | c2["doi"].str.startswith("10.3390/")
c2 = c2.sort_values(by=["in_v4", "is_mdpi", "rel_score", "cited_by_count"], ascending=[False, True, False, False]).head(135)
selected = pd.concat([c1, c2], ignore_index=True).drop_duplicates(subset=["doi"])
print(f"Selected for 100% Crossref DOI verification: {len(selected)}")

# Verify every DOI against Crossref API!
verified_rows = []
for idx_i, row in selected.iterrows():
    doi = row["doi"]
    cr = fetch_json(f"https://api.crossref.org/works/{urllib.parse.quote(doi)}", timeout=15, retries=2)
    if cr and cr.get("status") == "ok" and cr.get("message"):
        msg = cr["message"]
        cr_title = (msg.get("title") or [""])[0]
        cr_title = re.sub(r"<[^>]+>", "", cr_title).strip()
        # Extract published year
        yr = None
        for key in ["published-print", "published-online", "issued", "created"]:
            dp = (msg.get(key) or {}).get("date-parts")
            if dp and dp[0] and dp[0][0]:
                yr = int(dp[0][0])
                break
        authors = msg.get("author") or []
        fa = ""
        if authors:
            fa = f"{authors[0].get('given','')} {authors[0].get('family','')}".strip()
        journal = (msg.get("container-title") or [""])[0]
        publisher = msg.get("publisher") or row.get("publisher") or ""
        # Check year conflict (>2 yr difference might be preprint vs print, check carefully)
        if yr and (1980 <= yr <= 2026) and cr_title:
            if yr <= 1999:
                era = "1980-1999"
            elif yr <= 2007:
                era = "2000-2007"
            elif yr <= 2017:
                era = "2008-2017"
            else:
                era = "2018-2026"
            verified_rows.append({
                "doi": doi,
                "first_author": fa or row["first_author"],
                "year": yr,
                "period_era": era,
                "journal": journal or row["journal"],
                "publisher": publisher,
                "title": cr_title,
                "material_type": row["mat_guess"],
                "cited_by_count": max(int(row.get("cited_by_count") or 0), int(msg.get("is-referenced-by-count") or 0)),
                "is_oa": bool(row.get("is_oa", False)),
                "pmcid": row.get("pmcid", ""),
                "in_v4_paired": bool(row.get("in_v4", False)),
                "rel_score": row["rel_score"],
                "source_channel": row["source_channel"],
                "abstract": row.get("abstract", ""),
                "verification_status": "Crossref_Verified",
            })
    else:
        print(f"  [UNVERIFIED/SKIPPED] {doi} | {row['title'][:60]}")
    if len(verified_rows) % 25 == 0:
        print(f"  Verified {len(verified_rows)} / {len(selected)}...")
    time.sleep(0.08)

vdf = pd.DataFrame(verified_rows).drop_duplicates(subset=["doi"]).sort_values(["year", "doi"])
vdf.to_csv("review_rt_migration/data/literature_pool_verified.csv", index=False)
print(f"\nSaved literature_pool_verified.csv: {len(vdf)} verified papers!")
print("Era breakdown:")
print(vdf["period_era"].value_counts().sort_index())
print("\nPublisher top 15:")
print(vdf["publisher"].value_counts().head(15))
print("\nMaterial type:")
print(vdf["material_type"].value_counts())
