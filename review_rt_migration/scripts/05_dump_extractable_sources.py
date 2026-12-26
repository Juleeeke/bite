#!/usr/bin/env python3
"""Dump quantitative excerpts (zT, T_max, RT props, anisotropy, mechanism) from downloaded PDFs, unused XMLs, and abstracts."""
import glob
import os
import re
import xml.etree.ElementTree as ET
import pandas as pd
import pymupdf

vdf = pd.read_csv("review_rt_migration/data/literature_pool_verified.csv")
v4 = pd.read_csv("review_v4_en/data/v4_bulk_paired_80.csv")
v4_dois = set(v4["doi"].str.lower().str.strip())

# 1. Extract text snippets from downloaded PDFs
pdf_files = sorted(glob.glob("review_rt_migration/data/oa_downloads/pdfs/*.pdf"))
pdf_summaries = []
for pf in pdf_files:
    try:
        doc = pymupdf.open(pf)
        pages_text = []
        for i, page in enumerate(doc):
            pages_text.append(f"[p{i+1}] " + page.get_text("text"))
        full_txt = "\n".join(pages_text)
        clean_txt = re.sub(r"\s+", " ", full_txt)
        # Find quantitative sentences
        sents = re.split(r"(?<=[.!?])\s+", clean_txt)
        hits = [s for s in sents if re.search(r"\b(zt|zT|figure of merit|seebeck|thermal conductivity|power factor|carrier|bipolar|peak|300\s*k|room temperature|parallel|perpendicular|pressing direction)\b", s, re.I) and re.search(r"\d", s)]
        pdf_summaries.append({
            "file": os.path.basename(pf),
            "pages": len(doc),
            "text_len": len(clean_txt),
            "preview": clean_txt[:1200],
            "hits": hits[:25],
        })
    except Exception as e:
        pdf_summaries.append({"file": os.path.basename(pf), "error": str(e)})

with open("review_rt_migration/data/interim/oa_pdfs_extracted.txt", "w") as f:
    for item in pdf_summaries:
        f.write(f"\n==================== {item['file']} (pages={item.get('pages')}, len={item.get('text_len')}) ====================\n")
        if "error" in item:
            f.write(f"ERROR: {item['error']}\n")
            continue
        f.write("PREVIEW: " + item["preview"] + "\n")
        f.write("HITS:\n")
        for h in item["hits"]:
            f.write("  - " + h[:350] + "\n")

print(f"Dumped {len(pdf_summaries)} downloaded PDFs to oa_pdfs_extracted.txt")

# 2. Extract text snippets from unused OA XMLs (both dirs)
xml_paths = sorted(glob.glob("review_v4_en/oa_fulltexts/xml/*.xml") + glob.glob("review_rt_migration/data/oa_downloads/xml/*.xml"))
xml_summaries = []
for xp in xml_paths:
    try:
        root = ET.parse(xp).getroot()
        doi = ""
        for aid in root.findall(".//article-id"):
            if aid.attrib.get("pub-id-type") == "doi" and aid.text:
                doi = aid.text.strip().lower()
                break
        if not doi or doi in v4_dois:
            continue
        # Only if in verified pool OR bulk BST/Bi2Te3/BTS
        title = "".join(root.find(".//article-title").itertext()).strip() if root.find(".//article-title") is not None else ""
        yr_el = root.find(".//pub-date/year")
        yr = yr_el.text.strip() if yr_el is not None and yr_el.text else ""
        txt = re.sub(r"\s+", " ", " ".join(root.itertext()))
        low = txt.lower()
        if not any(k in low for k in ["bi0.5sb1.5te3", "bi0.4sb1.6te3", "bi0.48sb1.52te3", "bi0.46sb1.54te3", "bixsb2-xte3", "bi2-xsbxte3", "bi2te2.7se0.3", "(bi,sb)2te3", "bisbte"]):
            continue
        if not any(k in low for k in ["bulk", "sinter", "hot press", "zone melt", "ingot", "bridgman"]):
            continue
        sents = re.split(r"(?<=[.!?])\s+", txt)
        hits = [s for s in sents if re.search(r"\b(zt|figure of merit|seebeck|thermal conductivity|power factor|carrier|bipolar|peak|300\s*k|room temperature|parallel|perpendicular|pressing direction|anisotrop)\b", s, re.I) and re.search(r"\d\.\d+|\d{3}\s*k", s, re.I)]
        if len(hits) >= 2:
            xml_summaries.append({
                "file": os.path.basename(xp),
                "year": yr,
                "doi": doi,
                "title": title,
                "hits": hits[:30],
            })
    except Exception:
        pass

with open("review_rt_migration/data/interim/oa_xmls_extracted.txt", "w") as f:
    for item in xml_summaries:
        f.write(f"\n==================== {item['file']} | {item['year']} | {item['doi']} ====================\n")
        f.write(f"TITLE: {item['title']}\n")
        for h in item["hits"]:
            f.write("  - " + h[:360] + "\n")

print(f"Dumped {len(xml_summaries)} unused bulk XMLs to oa_xmls_extracted.txt")

# 3. Extract quantitative abstracts from verified pool (non-v4)
nv = vdf[~vdf["in_v4_paired"]].copy()
abs_hits = []
for _, r in nv.iterrows():
    ab = str(r.get("abstract") or "")
    if len(ab) < 40:
        continue
    low = ab.lower()
    if re.search(r"(zt|figure of merit|z\s*t)[^.]{0,50}\d\.\d+", low) or (r["year"] <= 2007 and re.search(r"(seebeck|power factor|thermoelectric)[^.]{0,60}\d", low)):
        abs_hits.append(r)

with open("review_rt_migration/data/interim/verified_abstracts_quant.txt", "w") as f:
    for r in abs_hits:
        f.write(f"\n[{r['year']}] {r['doi']} | {r['first_author']} | {r['journal']} | {r['material_type']}\n")
        f.write(f"TITLE: {r['title']}\n")
        f.write(f"ABS: {r['abstract']}\n")

print(f"Dumped {len(abs_hits)} quantitative abstracts to verified_abstracts_quant.txt")
