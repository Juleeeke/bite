#!/usr/bin/env python3
"""Audit consistency, evidence tiers, and compute exact summary statistics for Stage 1 Report."""
import json
import pandas as pd

vdf = pd.read_csv("review_rt_migration/data/literature_pool_verified.csv")
db = pd.read_csv("review_rt_migration/data/bst_zt_peak_migration_db.csv")

# 1. Integrity checks
assert vdf["doi"].is_unique, "Duplicate DOIs in literature_pool_verified.csv"
assert db["record_id"].is_unique, "Duplicate record_ids in bst_zt_peak_migration_db.csv"
assert set(db["doi"]).issubset(set(vdf["doi"])), "DB contains DOI not in verified pool"
assert (vdf["verification_status"] == "Crossref_Verified").all(), "Unverified DOI in pool"

# Algebraic checks
for _, r in db.iterrows():
    if pd.notna(r["T_max_K"]) and pd.notna(r["ctrl_T_max_K"]) and pd.notna(r["delta_T_max_K"]):
        assert abs((r["T_max_K"] - r["ctrl_T_max_K"]) - r["delta_T_max_K"]) < 0.05
    if pd.notna(r["zT_300K"]) and pd.notna(r["zT_max"]) and pd.notna(r["zT_rt_to_max_ratio"]):
        assert abs((r["zT_300K"] / r["zT_max"]) - r["zT_rt_to_max_ratio"]) < 0.002

# 2. Decade & era distribution in literature pool
def decade_of(y):
    if y < 1990:
        return "1980s (1980–1989)"
    if y < 2000:
        return "1990s (1990–1999)"
    if y < 2010:
        return "2000s (2000–2009)"
    if y < 2020:
        return "2010s (2010–2019)"
    return "2020s (2020–2026)"

vdf["decade"] = vdf["year"].map(decade_of)

# Normalize publisher families cleanly for reporting
def norm_pub(p):
    s = str(p or "").lower()
    if "elsevier" in s: return "Elsevier"
    if "wiley" in s: return "Wiley"
    if "springer" in s or "nature" in s: return "Springer / Nature Portfolio"
    if "american chemical society" in s or s == "acs": return "ACS"
    if "royal society of chemistry" in s or s == "rsc": return "RSC"
    if "aip" in s: return "AIP Publishing"
    if "ieee" in s: return "IEEE"
    if "mdpi" in s: return "MDPI"
    if "american physical society" in s or "aps" in s: return "APS"
    if "aaas" in s or "advancement of science" in s: return "AAAS (Science / Sci. Adv.)"
    if "iop" in s: return "IOP Publishing"
    if "oxford" in s: return "Oxford Univ. Press"
    if "japan institute of metals" in s or "ceramic society of japan" in s or "powder" in s or "jsas" in s or "ieej" in s:
        return "Japanese Societies (J-STAGE)"
    if "trans tech" in s: return "Trans Tech Publications"
    if "pleiades" in s or "russian academy" in s: return "Pleiades / Russian Acad. Sci."
    return str(p or "Other")

vdf["pub_group"] = vdf["publisher"].map(norm_pub)

print("=== LITERATURE POOL SUMMARY ===")
print(f"Total verified DOIs: {len(vdf)} (years {vdf['year'].min()}–{vdf['year'].max()})")
print("\nBy decade:")
print(vdf["decade"].value_counts().sort_index().to_string())
print("\nBy period_era:")
print(vdf["period_era"].value_counts().sort_index().to_string())
print("\nBy material_type:")
print(vdf["material_type"].value_counts().to_string())
print("\nBy publisher group:")
print(vdf["pub_group"].value_counts().to_string())
print("\nQuantitative coverage in DB: {} DOIs out of {} ({:.1f}%)".format(
    db["doi"].nunique(), len(vdf), 100.0 * db["doi"].nunique() / len(vdf)
))

# 3. Quantitative DB distributions
print("\n=== QUANTITATIVE DB SUMMARY ===")
print(f"Total records: {len(db)} | Unique DOIs: {db['doi'].nunique()}")
print("\nBy material_type:")
print(db["material_type"].value_counts().to_string())
print("\nBy data_source_type:")
print(db["data_source_type"].value_counts().to_string())
print("\nBy period_era:")
print(db["period_era"].value_counts().sort_index().to_string())

# T_max intervals (all records with T_max_K, and p-BST only)
def tmax_bin(t):
    if pd.isna(t): return "未提供 T_max"
    if t <= 310: return "≤ 310 K"
    if t <= 340: return "310–340 K"
    if t <= 380: return "340–380 K"
    return "> 380 K"

db["tmax_bin"] = db["T_max_K"].map(tmax_bin)
print("\nAll records by T_max_K bin:")
print(db["tmax_bin"].value_counts().to_string())
p_bst = db[db["material_type"] == "p-BST 主表"]
print("\np-BST records by T_max_K bin:")
print(p_bst["tmax_bin"].value_counts().to_string())

# T_max bin by era for p-BST
print("\np-BST T_max_K bin by period_era:")
print(pd.crosstab(p_bst["period_era"], p_bst["tmax_bin"]).to_string())

# T_max_K & zT_max & zT_300K medians by era (p-BST)
print("\np-BST median T_max_K, zT_max, zT_300K, zT_rt_to_max_ratio by era:")
print(p_bst.groupby("period_era")[["T_max_K", "zT_max", "zT_300K", "zT_rt_to_max_ratio"]].agg(["count", "median", "mean"]).to_string())

# Shift direction (paired records with delta_T_max_K)
paired = db[db["delta_T_max_K"].notna()]
print(f"\nPaired records with delta_T_max_K: {len(paired)} (p-BST={len(paired[paired['material_type']=='p-BST 主表'])})")
print(paired["shift_direction"].value_counts().to_string())

# Modification strategy classification (clean main categories)
def strat_group(s):
    sl = str(s or "").lower()
    if "过量te" in sl or "点缺陷" in sl or "空位" in sl or "te" in sl and "反位" in sl:
        return "点缺陷/化学计量比/过量Te"
    if "纳米复合" in sl or "第二相" in sl or "氧化物" in sl or "石墨烯" in sl or "sic" in sl or "介孔" in sl:
        return "纳米复合/第二相界面"
    if "位错" in sl or "晶界" in sl or "孪晶" in sl:
        return "位错/晶界/孪晶工程"
    if "掺杂" in sl or "能带" in sl or "插层" in sl:
        return "元素掺杂/能带工程/插层"
    if "织构" in sl or "热锻" in sl or "热挤压" in sl or "sps" in sl or "甩带" in sl or "打印" in sl or "工艺" in sl or "hp" in sl:
        return "工艺与织构重构 (ZM/HP/SPS/MS/HF/AM)"
    return "其他调控策略"

p_bst_sg = p_bst.copy()
p_bst_sg["strat_group"] = p_bst_sg["modification_strategy"].map(strat_group)
print("\np-BST by modification strategy group & T_max bin:")
print(pd.crosstab(p_bst_sg["strat_group"], p_bst_sg["tmax_bin"]).to_string())

# Anisotropy audit
def aniso_group(a):
    s = str(a or "")
    if s.startswith("明确同轴匹配"):
        return "明确同轴匹配"
    if s.startswith("垂直或平行注明"):
        if "异轴" in s:
            return "明确异轴混测 (需预警)"
        return "仅注明单一方向/织构 (未确认热电全同轴)"
    return "未报告测试方向"

db["aniso_group"] = db["anisotropy_axis_status"].map(aniso_group)
print("\nAnisotropy reporting breakdown (all DB):")
print(db["aniso_group"].value_counts().to_string())
print("\nAnisotropy by era (all DB):")
print(pd.crosstab(db["period_era"], db["aniso_group"]).to_string())

# Key milestone examples: left-shift (delta < -10) vs right-shift (delta > +20)
print("\nTop Left-Shift records (delta_T_max_K < -5):")
print(paired[paired["delta_T_max_K"] < -5].sort_values("delta_T_max_K")[["record_id", "year", "first_author", "doi", "ctrl_T_max_K", "T_max_K", "delta_T_max_K", "ctrl_zT_max", "zT_max", "zT_300K", "sample_label"]].to_string())

print("\nTop Right-Shift records (delta_T_max_K > 15):")
print(paired[paired["delta_T_max_K"] > 15].sort_values("delta_T_max_K", ascending=False)[["record_id", "year", "first_author", "doi", "ctrl_T_max_K", "T_max_K", "delta_T_max_K", "ctrl_zT_max", "zT_max", "zT_300K", "sample_label"]].to_string())

print("\nHigh-zT RT-peaked records (T_max_K <= 315, zT_max >= 1.1):")
print(p_bst[(p_bst["T_max_K"] <= 315) & (p_bst["zT_max"] >= 1.1)].sort_values(["year", "zT_max"], ascending=[True, False])[["record_id", "year", "first_author", "doi", "T_max_K", "zT_max", "zT_300K", "synthesis_process", "sample_label"]].to_string())

print("\nHigh-T_max mid-T shifted milestones (T_max_K >= 370, zT_max >= 1.3):")
print(p_bst[(p_bst["T_max_K"] >= 370) & (p_bst["zT_max"] >= 1.3)].sort_values(["year", "T_max_K"])[["record_id", "year", "first_author", "doi", "T_max_K", "zT_max", "zT_300K", "synthesis_process", "sample_label"]].head(25).to_string())
