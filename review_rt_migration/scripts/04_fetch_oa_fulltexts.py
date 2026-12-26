#!/usr/bin/env python3
"""Fetch EuropePMC XMLs and OpenAlex OA PDFs for verified pool papers (never touching existing dirs)."""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import pandas as pd
import pymupdf

os.makedirs("review_rt_migration/data/oa_downloads/xml", exist_ok=True)
os.makedirs("review_rt_migration/data/oa_downloads/pdfs", exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; BST-RT-Review/1.0; mailto:bst.review.audit@gmail.com)"}

vdf = pd.read_csv("review_rt_migration/data/literature_pool_verified.csv")
raw = pd.read_json("review_rt_migration/data/interim/raw_search_results_v2.json").drop_duplicates(subset=["doi"])
oa_map = dict(zip(raw["doi"], raw["oa_url"]))
vdf["oa_url"] = vdf["doi"].map(oa_map).fillna("")

# 1. Check EuropePMC for all non-v4 DOIs >= 2006 to get PMCIDs
nv_dois = vdf[(~vdf["in_v4_paired"]) & (vdf["year"] >= 2006)]["doi"].tolist()
doi_to_pmc = {}
for i in range(0, len(nv_dois), 20):
    batch = nv_dois[i:i+20]
    q = " OR ".join(f'DOI:"{d}"' for d in batch)
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode({"query": q, "format": "json", "pageSize": 25})
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as r:
            for it in json.loads(r.read().decode()).get("resultList", {}).get("result", []):
                if it.get("pmcid") and it.get("doi"):
                    doi_to_pmc[it["doi"].lower().strip()] = it["pmcid"].strip()
    except Exception:
        pass
    time.sleep(0.15)

print(f"Found {len(doi_to_pmc)} PMCIDs for non-v4 papers.")

# Download missing XMLs
downloaded_xml = 0
for doi, pmcid in doi_to_pmc.items():
    existing_v4 = f"review_v4_en/oa_fulltexts/xml/{pmcid}.xml"
    target = f"review_rt_migration/data/oa_downloads/xml/{pmcid}.xml"
    if os.path.exists(existing_v4) or os.path.exists(target):
        continue
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=20) as r:
            xml_bytes = r.read()
        if b"<article" in xml_bytes:
            with open(target, "wb") as f:
                f.write(xml_bytes)
            downloaded_xml += 1
            print(f"  [XML OK] {pmcid} ({doi})")
    except Exception as e:
        print(f"  [XML ERR] {pmcid} ({doi}): {e}")
    time.sleep(0.2)
print(f"Newly downloaded XMLs: {downloaded_xml}")

# 2. Download 1980-2007 OA PDFs (J-STAGE, OSTI, EDP, etc.) and key 2008-2026 OA PDFs
pdf_targets = vdf[(~vdf["in_v4_paired"]) & (vdf["oa_url"].str.len() > 5)].copy()
# Prioritize 1980-2007 first, plus jstage / arxiv / osti / scielo / mdpi / rsc / springeropen / nature
downloaded_pdf = 0
for _, row in pdf_targets.iterrows():
    doi = row["doi"]
    yr = int(row["year"])
    url = row["oa_url"]
    if yr > 2007 and not any(h in url.lower() for h in ["jstage", "arxiv", "nature.com", "mdpi.com", "springeropen", "osti.gov", "frontiersin", "rsc.org", "ncbi.nlm.nih.gov", "europepmc"]):
        continue
    safe_doi = re.sub(r"[^a-zA-Z0-9._-]", "_", doi)
    out_pdf = f"review_rt_migration/data/oa_downloads/pdfs/{yr}_{safe_doi}.pdf"
    if os.path.exists(out_pdf) and os.path.getsize(out_pdf) > 5000:
        continue
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=20) as r:
            ctype = r.headers.get("Content-Type", "").lower()
            data = r.read()
        if data[:4] == b"%PDF" or "pdf" in ctype:
            with open(out_pdf, "wb") as f:
                f.write(data)
            downloaded_pdf += 1
            print(f"  [PDF OK] {yr} {doi} ({len(data)//1024} KB)")
        else:
            # skip HTML landing pages
            pass
    except Exception as e:
        print(f"  [PDF ERR] {yr} {doi}: {e}")
    time.sleep(0.2)
print(f"Newly downloaded PDFs: {downloaded_pdf}")
