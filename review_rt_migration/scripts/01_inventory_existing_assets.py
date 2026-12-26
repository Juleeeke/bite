#!/usr/bin/env python3
"""Inventory existing verified datasets, PDFs, XMLs, and reference pools in the repo."""
import json
import glob
import os
import pandas as pd

os.makedirs("review_rt_migration/data/interim", exist_ok=True)

# 1. Inspect v4_bulk_paired_80.csv
v4 = pd.read_csv("review_v4_en/data/v4_bulk_paired_80.csv")
print("=== v4_bulk_paired_80.csv ===")
print("Total rows:", len(v4), "| Unique DOIs:", v4["doi"].nunique())
print("Year range:", v4["pub_year"].min(), "-", v4["pub_year"].max())
print("Era breakdown:")
for label, cond in [
    ("1980-1999", v4["pub_year"] <= 1999),
    ("2000-2007", (v4["pub_year"] >= 2000) & (v4["pub_year"] <= 2007)),
    ("2008-2017", (v4["pub_year"] >= 2008) & (v4["pub_year"] <= 2017)),
    ("2018-2026", v4["pub_year"] >= 2018),
]:
    print(f"  {label}: {cond.sum()} rows ({v4.loc[cond, 'doi'].nunique()} DOIs)")

print("Non-null counts in v4:")
for col in ["T_max_ctrl", "T_max_mod", "delta_T_max_K", "zT_max_ctrl", "zT_max_mod", "zT_RT_ctrl", "zT_RT_mod", "S_ctrl", "S_mod", "sigma_ctrl", "sigma_mod", "kt_ctrl", "kt_mod", "p_H_ctrl", "p_H_mod"]:
    print(f"  {col}: {v4[col].notna().sum()}")

# 2. Inspect papers.csv
papers = pd.read_csv("data/processed/papers.csv")
print("\n=== data/processed/papers.csv ===")
print("Total rows:", len(papers), "| Unique DOIs:", papers["doi"].nunique())
for label, cond in [
    ("<1980", papers["pub_year"] < 1980),
    ("1980-1999", (papers["pub_year"] >= 1980) & (papers["pub_year"] <= 1999)),
    ("2000-2007", (papers["pub_year"] >= 2000) & (papers["pub_year"] <= 2007)),
    ("2008-2017", (papers["pub_year"] >= 2008) & (papers["pub_year"] <= 2017)),
    ("2018-2026", papers["pub_year"] >= 2018),
]:
    sub = papers.loc[cond]
    print(f"  {label}: {len(sub)} papers | bulk/comp={sub['material_form_primary'].isin(['bulk','composite']).sum()}")

# 3. Inspect XMLs in review_v4_en/oa_fulltexts/xml
xml_files = sorted(glob.glob("review_v4_en/oa_fulltexts/xml/*.xml"))
print(f"\n=== OA XMLs: {len(xml_files)} ===")

# 4. Inspect PDFs in data/raw/pdfs
pdf_files = sorted(glob.glob("data/raw/pdfs/*.pdf"))
print(f"=== Local PDFs: {len(pdf_files)} ===")

# 5. Inspect JSON candidate pools
for name, path in [
    ("epmc_oa_candidates", "review_v4_en/data/epmc_oa_candidates.json"),
    ("openalex_oa_candidates", "review_v4_en/data/openalex_oa_candidates.json"),
    ("crossref_gap_refs", "review_v4_en/data/crossref_gap_refs.json"),
    ("targeted_epmc_bulk_dev", "review_v4_en/data/targeted_epmc_bulk_dev.json"),
    ("v4_outer_refs", "review_v4_en/data/v4_outer_refs.json"),
]:
    with open(path) as f:
        data = json.load(f)
    print(f"{name}: {len(data)} items | sample keys: {list(data[0].keys()) if data else []}")

# 6. Inspect 298_峰温审计.csv and 243_室温与峰值.csv and core14/输运.csv
p298 = pd.read_csv("data/processed/fulltext/298_峰温审计.csv")
print(f"\n298_峰温审计.csv: {len(p298)} rows, years: {p298['原研究年'].min()}-{p298['原研究年'].max()}")
p243 = pd.read_csv("data/processed/fulltext/243_室温与峰值.csv")
print(f"243_室温与峰值.csv: {len(p243)} rows")
c14_tr = pd.read_csv("data/processed/core14/输运.csv")
print(f"core14/输运.csv: {len(c14_tr)} rows, unique IDs: {c14_tr['ID'].nunique()}")

# 7. Check overlap between v4_bulk_paired_80 DOIs and papers.csv DOIs and XMLs
v4_dois = set(v4["doi"].dropna().str.lower().str.strip())
papers_dois = set(papers["doi"].dropna().str.lower().str.strip())
print(f"\nOverlap v4 vs papers.csv: {len(v4_dois & papers_dois)} / {len(v4_dois)}")
print(f"v4 DOIs not in papers.csv: {len(v4_dois - papers_dois)}")
