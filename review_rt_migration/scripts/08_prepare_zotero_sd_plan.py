#!/usr/bin/env python3
"""Prepare and verify metadata + collection mapping for the 84 unique ScienceDirect PDFs in ~/Downloads/文献."""
import hashlib
import json
import os
import re
import time
import urllib.parse
import urllib.request
import pandas as pd
import requests

ZOT = "http://127.0.0.1:23119/api/users/0/"
s = requests.Session()
s.trust_env = False

# Load Zotero items & collections
items = []
while True:
    page = s.get(f"{ZOT}items?limit=100&start={len(items)}", timeout=15).json()
    if not page:
        break
    items.extend(page)
    if len(page) < 100:
        break

cols = {c["data"]["key"]: c["data"] for c in s.get(f"{ZOT}collections?limit=100", timeout=15).json()}
col_by_name = {d["name"]: k for k, d in cols.items()}

ROOT_KEY = col_by_name["01E-P型碲化铋综述"]
DEST_KEYS = {
    "bulk": col_by_name["01-已有全文-块体 (Bulk)"],
    "composite": col_by_name["02-已有全文-复合材料 (Composite)"],
    "thin_film": col_by_name["03-已有全文-薄膜与柔性 (Thin Film)"],
    "other": col_by_name["04-已有全文-综述与参考"],
}
WAIT_KEYS = {
    col_by_name["07-待获取全文-奠基经典 (<=2020)"],
    col_by_name["08-待获取全文-2021-2026块体"],
    col_by_name["09-待获取全文-2021-2026复合材料"],
    col_by_name["10-待获取全文-2021-2026薄膜与柔性"],
    col_by_name["11-待获取全文-其他与早期文献"],
}

z_by_doi = {}
z_children = {}
for it in items:
    d = it["data"]
    if d.get("parentItem"):
        z_children.setdefault(d["parentItem"], []).append(d)
    doi = (d.get("DOI") or "").lower().strip()
    if doi:
        z_by_doi.setdefault(doi, []).append(d)

papers = pd.read_csv("data/processed/papers.csv")
papers_by_doi = {str(r["doi"]).lower().strip(): r for _, r in papers.iterrows() if pd.notna(r["doi"])}
priority = set(open("configs/priority_dois.txt").read().split()) if os.path.exists("configs/priority_dois.txt") else set()

scan = pd.read_csv("review_rt_migration/data/interim/downloads_sd_scan.csv").fillna("")
scan.loc[scan["file"] == "1-s2.0-S0025540896001493-main.pdf", "doi"] = "10.1016/s0025-5408(96)00149-3"
uniq = scan[scan["dup_of"] == ""].copy()

HEADERS = {"User-Agent": "BST-Review-Zotero-Import/1.0 (mailto:bst.review.audit@gmail.com)"}


def fetch_crossref(doi):
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi)}"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode()).get("message", {})


def classify_form(title, doi):
    if doi in papers_by_doi:
        form = str(papers_by_doi[doi].get("material_form_primary") or "")
        if doi in priority:
            return "other"
        if form == "bulk":
            return "bulk"
        if form == "composite":
            return "composite"
        if form in ("thin_film", "device_or_flexible"):
            return "thin_film"
        return "other"
    tl = (title or "").lower()
    if any(k in tl for k in ["review", "progress", "advances", "perspective", "roadmap", "challenges"]):
        return "other"
    if any(k in tl for k in ["thin film", "thin-film", "flexible", "wearable", "printed", "textile", "device", "module", "cooler", "generator"]):
        return "thin_film"
    if any(k in tl for k in ["composite", "nanocomposite", "nanoparticle", "graphene", "cnt", "nanotube", "sic", "al2o3", "sio2", "mxene", "incorporated", "embedded", "addition", "decorated"]):
        return "composite"
    return "bulk"


plan = {"existing_attach": [], "new_create": [], "skipped_duplicates": int((scan["dup_of"] != "").sum())}

for _, row in uniq.iterrows():
    fname = row["file"]
    fpath = os.path.expanduser(f"~/Downloads/文献/{fname}")
    doi = row["doi"].lower().strip()
    with open(fpath, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()

    if doi in z_by_doi:
        # Pick primary item inside 01E if multiple
        candidates = z_by_doi[doi]
        zd = next((c for c in candidates if ROOT_KEY in c.get("collections", [])), candidates[0])
        kids = z_children.get(zd["key"], [])
        has_pdf = any(k.get("contentType") == "application/pdf" for k in kids)
        form_cat = classify_form(zd.get("title", ""), doi)
        dest_col = DEST_KEYS[form_cat]
        plan["existing_attach"].append({
            "doi": doi,
            "file": fname,
            "path": fpath,
            "sha256": sha,
            "item_key": zd["key"],
            "item_version": zd["version"],
            "already_has_pdf": has_pdf,
            "current_collections": zd.get("collections", []),
            "dest_col": dest_col,
            "dest_col_name": cols[dest_col]["name"],
            "tags": zd.get("tags", []),
            "extra": zd.get("extra", ""),
        })
    else:
        cr = fetch_crossref(doi)
        title = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", (cr.get("title") or [""])[0])).strip()
        journal = re.sub(r"\s+", " ", (cr.get("container-title") or [""])[0]).strip()
        yr = ""
        for k in ["published-print", "published-online", "issued", "created"]:
            dp = (cr.get(k) or {}).get("date-parts")
            if dp and dp[0] and dp[0][0]:
                yr = str(dp[0][0])
                break
        creators = []
        for au in cr.get("author") or []:
            creators.append({
                "creatorType": "author",
                "firstName": au.get("given", ""),
                "lastName": au.get("family", ""),
            })
        form_cat = classify_form(title, doi)
        dest_col = DEST_KEYS[form_cat]
        abstract = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", cr.get("abstract") or "")).strip()
        plan["new_create"].append({
            "doi": doi,
            "file": fname,
            "path": fpath,
            "sha256": sha,
            "title": title,
            "journal": journal,
            "year": yr,
            "volume": str(cr.get("volume") or ""),
            "issue": str(cr.get("issue") or ""),
            "pages": str(cr.get("page") or ""),
            "abstract": abstract,
            "creators": creators,
            "dest_col": dest_col,
            "dest_col_name": cols[dest_col]["name"],
        })
        time.sleep(0.08)

with open("review_rt_migration/data/interim/zotero_sd_import_plan.json", "w") as f:
    json.dump(plan, f, ensure_ascii=False, indent=2)

print(f"Plan ready: existing_attach={len(plan['existing_attach'])}, new_create={len(plan['new_create'])}, skipped_duplicates={plan['skipped_duplicates']}")
for nc in plan["new_create"]:
    print(f"  NEW: [{nc['year']}] {nc['doi']} -> {nc['dest_col_name']} | {nc['title'][:65]}")
