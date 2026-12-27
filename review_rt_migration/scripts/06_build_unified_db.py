#!/usr/bin/env python3
"""Build unified, Crossref-verified literature pool and quantitative peak-migration database."""
import html
import json
import os
import re
import time
import urllib.parse
import urllib.request
import pandas as pd

os.makedirs("review_rt_migration/data", exist_ok=True)
HEADERS = {"User-Agent": "BST-RT-Migration-Review/1.0 (mailto:bst.review.audit@gmail.com)"}


def verify_crossref(doi):
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi)}"
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as r:
            msg = json.loads(r.read().decode()).get("message", {})
            title = re.sub(r"<[^>]+>", "", (msg.get("title") or [""])[0]).strip()
            yr = None
            for k in ["published-print", "published-online", "issued", "created"]:
                dp = (msg.get(k) or {}).get("date-parts")
                if dp and dp[0] and dp[0][0]:
                    yr = int(dp[0][0])
                    break
            authors = msg.get("author") or []
            fa = f"{authors[0].get('given','')} {authors[0].get('family','')}".strip() if authors else ""
            journal = (msg.get("container-title") or [""])[0]
            publisher = msg.get("publisher") or ""
            return {"doi": doi.lower().strip(), "title": title, "year": yr, "first_author": fa, "journal": journal, "publisher": publisher, "cited_by_count": int(msg.get("is-referenced-by-count") or 0)}
    except Exception:
        return None


def era_of(yr):
    if yr <= 1999:
        return "1980-1999"
    if yr <= 2007:
        return "2000-2007"
    if yr <= 2017:
        return "2008-2017"
    return "2018-2026"


# 1. Ensure literature_pool_verified.csv contains all v4 DOIs + Ivanova 2023 + all quantitative DOIs
vdf = pd.read_csv("review_rt_migration/data/literature_pool_verified.csv")
vdf["doi"] = vdf["doi"].str.lower().str.strip()
existing_dois = set(vdf["doi"])

needed_extra_dois = [
    ("10.26599/nr.2026.94909109", "p-BST", "v4_bulk_paired_80"),
    ("10.31857/s0002337x23020070", "p-BST", "local_pdf_index"),
    ("10.1134/s0020168523020073", "p-BST", "crossref_verified"),
    ("10.1038/s41598-017-05428-4", "p-BST", "oa_xml_fulltext"),
    ("10.1126/sciadv.aef9733", "n-BTS", "oa_xml_fulltext"),
]
extra_rows = []
for d, mt, sc in needed_extra_dois:
    d_l = d.lower().strip()
    if d_l not in existing_dois:
        info = verify_crossref(d_l)
        if info and info["year"]:
            extra_rows.append({
                "doi": d_l,
                "first_author": info["first_author"],
                "year": info["year"],
                "period_era": era_of(info["year"]),
                "journal": info["journal"],
                "publisher": info["publisher"],
                "title": info["title"],
                "material_type": mt,
                "cited_by_count": info["cited_by_count"],
                "is_oa": True,
                "pmcid": "",
                "in_v4_paired": d_l == "10.26599/nr.2026.94909109",
                "rel_score": 100,
                "source_channel": sc,
                "abstract": "",
                "verification_status": "Crossref_Verified",
            })
            existing_dois.add(d_l)
        time.sleep(0.1)

if extra_rows:
    vdf = pd.concat([vdf, pd.DataFrame(extra_rows)], ignore_index=True)

# Clean publisher names slightly? Keep official Crossref publisher names intact, and normalize material_type label
mat_map = {
    "p-BST": "p-BST 主表",
    "经典Bi2Te3基线": "经典 Bi2Te3 基线",
    "n-BTS": "n-BTS 辅表",
    "p-BST 主表": "p-BST 主表",
    "经典 Bi2Te3 基线": "经典 Bi2Te3 基线",
    "n-BTS 辅表": "n-BTS 辅表",
}
vdf["material_type"] = vdf["material_type"].map(lambda x: mat_map.get(str(x), "p-BST 主表"))
vdf["title"] = vdf["title"].fillna("").map(lambda s: re.sub(r"<[^>]+>", "", html.unescape(str(s))).strip())
vdf["journal"] = vdf["journal"].fillna("").map(lambda s: re.sub(r"<[^>]+>", "", html.unescape(str(s))).strip())
vdf = vdf.drop_duplicates(subset=["doi"]).sort_values(["year", "doi"]).reset_index(drop=True)
vdf.to_csv("review_rt_migration/data/literature_pool_verified.csv", index=False)
meta_by_doi = vdf.set_index("doi").to_dict(orient="index")
print(f"Updated literature_pool_verified.csv: {len(vdf)} verified DOIs")


def extract_comp_and_ratio(text):
    t = str(text or "")
    # Match Bi_x Sb_{2-x} Te_3 variants
    m = re.search(r"Bi\s*([0-9.]+)\s*Sb\s*([0-9.]+)\s*Te\s*([0-9.]+)", t, re.I)
    if m:
        bi, sb = float(m.group(1)), float(m.group(2))
        ratio = round(bi / sb, 3) if sb > 0 else None
        return f"Bi{m.group(1)}Sb{m.group(2)}Te{m.group(3)}", ratio
    m2 = re.search(r"\(Bi2Te3\)\s*([0-9.]+)\s*\(Sb2Te3\)\s*([0-9.]+)", t, re.I)
    if m2:
        b, s = float(m2.group(1)), float(m2.group(2))
        return m2.group(0), round(b / s, 3) if s > 0 else None
    m3 = re.search(r"Bi\s*2\s*Te\s*([0-9.]+)\s*Se\s*([0-9.]+)", t, re.I)
    if m3:
        return m3.group(0).replace(" ", ""), None
    if "Bi0.5Sb1.5Te3" in t or "Bi1Sb3Te6" in t:
        return "Bi0.5Sb1.5Te3", 0.333
    if "Bi0.4Sb1.6Te3" in t:
        return "Bi0.4Sb1.6Te3", 0.250
    if "Bi0.48Sb1.52Te3" in t:
        return "Bi0.48Sb1.52Te3", 0.316
    if "Bi0.46Sb1.54Te3" in t:
        return "Bi0.46Sb1.54Te3", 0.299
    if "Bi0.3Sb1.7Te3" in t:
        return "Bi0.3Sb1.7Te3", 0.176
    return "Bi-Sb-Te (unspecified)", None


def map_anisotropy_v4(r):
    ce, ct = str(r.get("ctrl_elec_dir") or "unspecified"), str(r.get("ctrl_therm_dir") or "unspecified")
    me, mt = str(r.get("mod_elec_dir") or "unspecified"), str(r.get("mod_therm_dir") or "unspecified")
    codir = bool(r.get("is_codirectional", False))
    if me == "unspecified" and mt == "unspecified":
        return "未报告测试方向"
    if "isotropic" in me:
        return "明确同轴匹配 (各向同性)"
    if codir and me == mt:
        if "perp" in me:
            return "明确同轴匹配 (垂直压轴 ⊥)"
        if "par" in me:
            return "明确同轴匹配 (平行压轴/生长轴 ∥)"
        return f"明确同轴匹配 ({me})"
    return f"垂直或平行注明 (电:{me}, 热:{mt}; 对照 电:{ce}, 热:{ct})"


def infer_process_v4(r):
    s = f"{r.get('modification_strategy','')} {r.get('mod_label','')} {r.get('changed_factor','')}".lower()
    if "slm" in s or "lpbf" in s or "3d" in s or "printing" in s:
        return "增材制造 (LPBF/SLM)"
    if "forging" in s or "extrusion" in s or "hot_deform" in s or "deform" in s:
        return "热锻/热变形 (HF/HD)"
    if "liquid" in s or "lphd" in s:
        return "液相烧结 (LPHD/LPS)"
    if "ms_" in s or "melt_spun" in s or "melt-spun" in s or "melt_spin" in s:
        return "甩带+SPS (MS-SPS)"
    if "sps" in s or "pas" in s:
        return "SPS/PAS"
    if "hp" in s or "hot_press" in s or "hot-press" in s:
        return "热压 (HP)"
    if "zm" in s or "zone" in s or "bridgman" in s or "melt_growth" in s:
        return "区熔/熔体生长 (ZM)"
    if "cold" in s or "cps" in s:
        return "冷压烧结 (CPS)"
    return "粉末冶金/烧结 (PM/SPS)"


def infer_strategy_v4(r):
    s = f"{r.get('modification_strategy','')} {r.get('material_class','')}".lower()
    tags = []
    if any(k in s for k in ["nanoparticle", "composite", "oxide", "mxene", "pbte", "znte", "sic", "vo2", "mof", "boron", "inclusion", "hetero"]):
        tags.append("纳米复合/第二相")
    if any(k in s for k in ["excess_te", "off_stoich", "defect", "antisite", "nacl", "te_"]):
        tags.append("点缺陷/过量Te调控")
    if any(k in s for k in ["doping", "doped", "alloying", "cu", "se_", "ti", "pb", "fe", "w"]):
        tags.append("元素掺杂/能带调控")
    if any(k in s for k in ["dislocation", "grain_boundary", "twin"]):
        tags.append("位错/晶界工程")
    if any(k in s for k in ["texture", "forging", "anneal", "melt_spin", "slm", "lpbf", "sintering"]):
        tags.append("织构/工艺重构")
    if any(k in s for k in ["ratio", "stoich"]):
        tags.append("Bi:Sb成分比")
    return " + ".join(tags) if tags else str(r.get("modification_strategy") or "工艺与复合调控")


records = []

def make_record(
    doi, material_type, nominal_composition, bi_sb_ratio, synthesis_process, modification_strategy,
    T_max_K, zT_max, zT_300K, T_rt_K, ctrl_T_max_K, ctrl_zT_max, ctrl_zT_300K,
    S_300K_uVK, sigma_300K_Scm, kappa_300K_WmK, carrier_conc_300K, bandgap_or_bipolar_note,
    anisotropy_axis_status, data_source_type, physical_mechanism_of_shift, verification_note,
    sample_label="", ctrl_label=""
):
    d = doi.lower().strip()
    m = meta_by_doi.get(d, {})
    yr = int(m.get("year") or 0)
    ratio_rt = round(zT_300K / zT_max, 4) if (pd.notna(zT_300K) and pd.notna(zT_max) and zT_max and zT_max > 0) else None
    delta_t = round(T_max_K - ctrl_T_max_K, 2) if (pd.notna(T_max_K) and pd.notna(ctrl_T_max_K)) else None
    if delta_t is None:
        shift_dir = "无对照/未测峰温"
    elif delta_t < -5:
        shift_dir = "向室温左移 (<0)"
    elif delta_t > 5:
        shift_dir = "向中高温右移 (>0)"
    else:
        shift_dir = "峰温基本不变 (±5 K)"
    records.append({
        "record_id": "",
        "doi": d,
        "first_author": m.get("first_author", ""),
        "year": yr,
        "journal": m.get("journal", ""),
        "publisher": m.get("publisher", ""),
        "title": m.get("title", ""),
        "period_era": era_of(yr),
        "material_type": material_type,
        "sample_label": sample_label,
        "ctrl_label": ctrl_label,
        "nominal_composition": nominal_composition,
        "bi_sb_ratio": bi_sb_ratio,
        "synthesis_process": synthesis_process,
        "modification_strategy": modification_strategy,
        "T_max_K": round(T_max_K, 2) if pd.notna(T_max_K) else None,
        "zT_max": round(zT_max, 4) if pd.notna(zT_max) else None,
        "zT_300K": round(zT_300K, 4) if pd.notna(zT_300K) else None,
        "T_rt_K": round(T_rt_K, 2) if pd.notna(T_rt_K) else None,
        "zT_rt_to_max_ratio": ratio_rt,
        "ctrl_T_max_K": round(ctrl_T_max_K, 2) if pd.notna(ctrl_T_max_K) else None,
        "ctrl_zT_max": round(ctrl_zT_max, 4) if pd.notna(ctrl_zT_max) else None,
        "ctrl_zT_300K": round(ctrl_zT_300K, 4) if pd.notna(ctrl_zT_300K) else None,
        "delta_T_max_K": delta_t,
        "shift_direction": shift_dir,
        "S_300K_uVK": round(S_300K_uVK, 2) if pd.notna(S_300K_uVK) else None,
        "sigma_300K_Scm": round(sigma_300K_Scm, 2) if pd.notna(sigma_300K_Scm) else None,
        "kappa_300K_WmK": round(kappa_300K_WmK, 4) if pd.notna(kappa_300K_WmK) else None,
        "carrier_conc_300K": carrier_conc_300K if (carrier_conc_300K is not None and str(carrier_conc_300K) != "nan") else None,
        "bandgap_or_bipolar_note": bandgap_or_bipolar_note,
        "anisotropy_axis_status": anisotropy_axis_status,
        "data_source_type": data_source_type,
        "physical_mechanism_of_shift": physical_mechanism_of_shift,
        "verification_status": verification_note,
    })


# --- PART A: Import 80 verified paired records from v4_bulk_paired_80.csv ---
v4 = pd.read_csv("review_v4_en/data/v4_bulk_paired_80.csv")
seen_v4_keys = set()
for idx_i, r in v4.iterrows():
    doi = str(r["doi"]).lower().strip()
    key = (doi, str(r.get("ctrl_label") or "").strip(), str(r.get("mod_label") or "").strip())
    # Check duplicate rows inherited from v4_bulk_paired_80 (Shen 2010, Shen 2011, Keshavarz 2013)
    if idx_i in (66, 69, 70):
        continue
    comp, ratio = extract_comp_and_ratio(f"{r.get('mod_label','')} {r.get('ctrl_label','')} {r.get('changed_factor','')}")
    # Strict 294-305 K RT check
    t_rt = r.get("T_RT_mod")
    zt_rt = r.get("zT_RT_mod") if (pd.notna(t_rt) and 294 <= t_rt <= 305) else None
    t_rt_out = t_rt if (pd.notna(t_rt) and 294 <= t_rt <= 305) else None
    ctrl_t_rt = r.get("T_RT_ctrl")
    ctrl_zt_rt = r.get("zT_RT_ctrl") if (pd.notna(ctrl_t_rt) and 294 <= ctrl_t_rt <= 305) else None

    p_h = r.get("p_H_mod")
    p_str = f"{p_h:.2f}e19 cm^-3" if pd.notna(p_h) else None

    alt = str(r.get("alt_explanation_note") or "").strip()
    mech = str(r.get("claimed_transport_mechanism") or "").replace("_", " ").strip()
    cf = str(r.get("changed_factor") or "").strip()
    phys_note = f"{mech}" + (f" ({cf[:120]})" if cf and cf != "nan" else "")
    bipolar_note = alt if alt and alt != "nan" else ""
    if pd.notna(t_rt) and t_rt > 305 and pd.notna(r.get("zT_RT_mod")):
        extra_note = f"原文最低测试温度为 {t_rt:.2f} K (zT={r['zT_RT_mod']}), 未测至 300 K"
        bipolar_note = (bipolar_note + "; " + extra_note).strip("; ")

    src_type = "全曲线数字化读取" if r.get("cohort_origin") == "v3_cell_digitized_53" else "原文表格或正文直接给出"
    v_note = f"Crossref_Verified; 继承自v4核验主表 ({r.get('rigor_tier','')}; algebraic={r.get('rt_algebraic_checked_no_fail','')})"

    # Skip row if BOTH T_max_mod and zT_300K and zT_max_mod are NaN (row 60 WSe2 had NaNs)
    if pd.isna(r.get("T_max_mod")) and pd.isna(r.get("zT_max_mod")) and pd.isna(zt_rt):
        continue

    make_record(
        doi=doi,
        material_type="p-BST 主表",
        nominal_composition=comp,
        bi_sb_ratio=ratio,
        synthesis_process=infer_process_v4(r),
        modification_strategy=infer_strategy_v4(r),
        T_max_K=r.get("T_max_mod"),
        zT_max=r.get("zT_max_mod"),
        zT_300K=zt_rt,
        T_rt_K=t_rt_out,
        ctrl_T_max_K=r.get("T_max_ctrl"),
        ctrl_zT_max=r.get("zT_max_ctrl"),
        ctrl_zT_300K=ctrl_zt_rt,
        S_300K_uVK=r.get("S_mod") if (pd.notna(t_rt) and 294 <= t_rt <= 305) else None,
        sigma_300K_Scm=r.get("sigma_mod") if (pd.notna(t_rt) and 294 <= t_rt <= 305) else None,
        kappa_300K_WmK=r.get("kt_mod") if (pd.notna(t_rt) and 294 <= t_rt <= 305) else None,
        carrier_conc_300K=p_str,
        bandgap_or_bipolar_note=bipolar_note,
        anisotropy_axis_status=map_anisotropy_v4(r),
        data_source_type=src_type,
        physical_mechanism_of_shift=phys_note,
        verification_note=v_note,
        sample_label=str(r.get("mod_label") or ""),
        ctrl_label=str(r.get("ctrl_label") or ""),
    )

# --- PART B: Additional exact tables from codex_track/08_pn_scope/双型复算.csv & 243_室温与峰值.csv ---
# 1) 10.1080/27660400.2025.2586299 (already has p-BST A-axis in v4; add p-BST C-axis + n-BTS A & C axes!)
pn = pd.read_csv("review_rt_migration/data/inputs/双型复算.csv")
# p-BST C-axis: HP (ctrl) vs SPS (mod)
make_record(
    doi="10.1080/27660400.2025.2586299", material_type="p-BST 主表",
    nominal_composition="Bi0.46Sb1.54Te3", bi_sb_ratio=0.299,
    synthesis_process="SPS vs HP", modification_strategy="致密化工艺与轴向对比",
    T_max_K=323.15, zT_max=0.9945, zT_300K=0.9482, T_rt_K=298.15,
    ctrl_T_max_K=323.15, ctrl_zT_max=1.1445, ctrl_zT_300K=1.1016,
    S_300K_uVK=243.21, sigma_300K_Scm=534.91, kappa_300K_WmK=0.9949, carrier_conc_300K=None,
    bandgap_or_bipolar_note="p32 原表温度为25°C(298.15 K)与50°C(323.15 K)；C轴平行压轴，SPS相对HP室温zT下降",
    anisotropy_axis_status="明确同轴匹配 (平行压轴 C轴)",
    data_source_type="原文表格或正文直接给出",
    physical_mechanism_of_shift="平行压轴方向(C轴)SPS样品总热导升高(0.995 vs 0.881 W/mK)且功率因子略降，导致峰温维持323 K但zT下降",
    verification_note="Crossref_Verified; 核自codex_track/08_pn_scope/双型复算.csv (p32 原表1)",
    sample_label="SPS Bi0.46Sb1.54Te3 (C-axis)", ctrl_label="HP Bi0.46Sb1.54Te3 (C-axis)"
)
# n-BTS A-axis & C-axis
make_record(
    doi="10.1080/27660400.2025.2586299", material_type="n-BTS 辅表",
    nominal_composition="n-type Bi2(Te,Se)3", bi_sb_ratio=None,
    synthesis_process="SPS vs HP", modification_strategy="致密化工艺与轴向对比",
    T_max_K=423.15, zT_max=0.9053, zT_300K=0.6567, T_rt_K=298.15,
    ctrl_T_max_K=423.15, ctrl_zT_max=0.7937, ctrl_zT_300K=0.5442,
    S_300K_uVK=-165.03, sigma_300K_Scm=947.42, kappa_300K_WmK=1.1715, carrier_conc_300K=None,
    bandgap_or_bipolar_note="n型参照，峰温稳定于150°C (423.15 K)，明显高于同工艺p型BST (323–373 K)",
    anisotropy_axis_status="明确同轴匹配 (垂直压轴 A轴)",
    data_source_type="原文表格或正文直接给出",
    physical_mechanism_of_shift="SPS降低n型晶格热导并提升Seebeck系数，A轴室温与峰值zT均优于HP",
    verification_note="Crossref_Verified; 核自codex_track/08_pn_scope/双型复算.csv",
    sample_label="SPS n-BTS (A-axis)", ctrl_label="HP n-BTS (A-axis)"
)
make_record(
    doi="10.1080/27660400.2025.2586299", material_type="n-BTS 辅表",
    nominal_composition="n-type Bi2(Te,Se)3", bi_sb_ratio=None,
    synthesis_process="SPS vs HP", modification_strategy="致密化工艺与轴向对比",
    T_max_K=423.15, zT_max=0.7546, zT_300K=0.5668, T_rt_K=298.15,
    ctrl_T_max_K=423.15, ctrl_zT_max=0.7135, ctrl_zT_300K=0.4972,
    S_300K_uVK=-165.93, sigma_300K_Scm=802.99, kappa_300K_WmK=1.1631, carrier_conc_300K=None,
    bandgap_or_bipolar_note="n型参照，C轴平行压轴方向",
    anisotropy_axis_status="明确同轴匹配 (平行压轴 C轴)",
    data_source_type="原文表格或正文直接给出",
    physical_mechanism_of_shift="C轴平行压轴方向载流子迁移率较低导致n型zT低于A轴，峰温仍位于423.15 K",
    verification_note="Crossref_Verified; 核自codex_track/08_pn_scope/双型复算.csv",
    sample_label="SPS n-BTS (C-axis)", ctrl_label="HP n-BTS (C-axis)"
)

# 2) Ivanova 2023 (10.31857/s0002337x23020070) - 243_室温与峰值.csv (6 comparisons against ingot-milled HP⊥ baseline)
p243 = pd.read_csv("data/processed/fulltext/243_室温与峰值.csv")
ctrl_row_243 = p243[p243["粉末 (rpm)"] == "锭磨"].iloc[0]
ctrl_zt_300_243 = float(ctrl_row_243["室温计算Z (10⁻³/K)"]) * 300.0 / 1000.0
for _, r in p243.iterrows():
    if r["粉末 (rpm)"] == "锭磨":
        continue
    zt_300 = float(r["室温计算Z (10⁻³/K)"]) * 300.0 / 1000.0
    proc_lbl = f"{r['粉末 (rpm)']} + {r['工艺与压轴']}"
    axis_st = "垂直或平行注明 (HP⊥)" if "⊥" in proc_lbl else ("垂直或平行注明 (HP∥)" if "∥" in proc_lbl else "未报告测试方向")
    make_record(
        doi="10.31857/s0002337x23020070", material_type="p-BST 主表",
        nominal_composition="Bi0.5Sb1.5Te3", bi_sb_ratio=0.333,
        synthesis_process=proc_lbl, modification_strategy="制粉与致密化工艺对比 (甩带/机械活化/挤压)",
        T_max_K=float(r["峰温 (K)"]), zT_max=float(r["峰zT"]), zT_300K=zt_300, T_rt_K=300.0,
        ctrl_T_max_K=float(ctrl_row_243["峰温 (K)"]), ctrl_zT_max=float(ctrl_row_243["峰zT"]), ctrl_zT_300K=ctrl_zt_300_243,
        S_300K_uVK=float(r["S (μV/K)"]), sigma_300K_Scm=float(r["σ (S/cm)"]), kappa_300K_WmK=float(r["室温κ (W/mK)"]), carrier_conc_300K=None,
        bandgap_or_bipolar_note="p6 表1实测室温物性与峰温对比；锭磨HP⊥对照峰温392 K",
        anisotropy_axis_status=axis_st,
        data_source_type="原文表格或正文直接给出",
        physical_mechanism_of_shift="不同制粉(甩带转速/机械活化)与热压/SPS/挤压改变晶粒尺寸、剩余Te分布与电导率，调控双极激发与峰温(365–435 K)",
        verification_note="Crossref_Verified; 核自data/processed/fulltext/243_室温与峰值.csv (p6 表1)",
        sample_label=proc_lbl, ctrl_label="锭磨 HP⊥"
    )

# --- PART C: Directly read full-text OA PDFs & XMLs (1994-2026) ---
fulltext_entries = [
    # 1994 Hasezaki PDF
    dict(doi="10.2320/matertrans1989.35.428", mt="p-BST 主表", comp="(Bi0.25Sb0.75)2Te3 + 0.175 mass% Te", ratio=0.333,
         proc="机械合金化+热压 (MA+HP)", strat="机械合金化+过量Te掺杂",
         tmax=None, ztmax=None, zt300=0.60, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=200.0, sig300=480.0, k300=0.90, p300=None,
         bipolar="图6显示S在~420 K附近达到峰值~215 μV/K后随本征激发下降；原文报告RT Z=2.0e-3 K^-1",
         aniso="未报告测试方向", src="原文表格或正文直接给出",
         mech="MA制备1.4 μm均匀粉末后于723 K热压消除宏观偏析并降低晶粒尺寸与热导率",
         vnote="Crossref_Verified; 全文PDF p1-4直接核对 (Z=2.0e-3 K^-1@RT)", sl="MA+HP 723 K", cl=""),
    # 1995 Tokiai 103.1182 PDF
    dict(doi="10.2109/jcersj.103.1182", mt="p-BST 主表", comp="(Bi2Te3)0.25(Sb2Te3)0.75", ratio=0.333,
         proc="PIES+热等静压 (HIP)", strat="行星球磨+HIP各向同性烧结",
         tmax=None, ztmax=None, zt300=0.477, trt=298.15, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="原文报告25°C Z=1.6e-3 K^-1", aniso="明确同轴匹配 (各向同性)", src="原文表格或正文直接给出",
         mech="细晶无取向显微结构消除电传输各向异性并提高抗压强度至9.8 MPa",
         vnote="Crossref_Verified; 全文PDF p1摘要与正文直接核对", sl="Modified PIES-HIP", cl=""),
    # 1995 Tokiai 103.797 PDF
    dict(doi="10.2109/jcersj.103.797", mt="经典 Bi2Te3 基线", comp="p-type Bi-Te", ratio=None,
         proc="球磨元素粉+HIP", strat="溶解-凝聚机制与粉末细化",
         tmax=None, ztmax=None, zt300=0.775, trt=298.15, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="原文报告25°C Z=2.6e-3 K^-1", aniso="明确同轴匹配 (各向同性)", src="原文表格或正文直接给出",
         mech="元素粉体粉碎与HIP溶解-凝聚致密化形成无取向等轴细晶组织",
         vnote="Crossref_Verified; 全文PDF p1直接核对", sl="HIP milled powder", cl=""),
    # 1995 Tokiai 103.917 PDF
    dict(doi="10.2109/jcersj.103.917", mt="n-BTS 辅表", comp="(Bi2Te3)0.95(Bi2Se3)0.05", ratio=None,
         proc="PIES+HIP", strat="单质混合粉体球磨+HIP",
         tmax=None, ztmax=None, zt300=0.537, trt=298.15, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="原文报告25°C Z=1.8e-3 K^-1", aniso="明确同轴匹配 (各向同性)", src="原文表格或正文直接给出",
         mech="细晶粒界声子散射降低热导率，无取向组织消除各向异性",
         vnote="Crossref_Verified; 全文PDF p1直接核对", sl="PIES-HIP n-BTS", cl=""),
    # 1995 Sugihara PDF
    dict(doi="10.2497/jjspm.42.847", mt="经典 Bi2Te3 基线", comp="n-Bi2Te3", ratio=None,
         proc="冷等静压+无压烧结 (CIP+Sinter)", strat="粉末粒度分级混粒织构",
         tmax=None, ztmax=None, zt300=0.617, trt=294.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=0.70, p300=None,
         bipolar="表1报告294 K下κ=0.70 W/mK, 摘要给出Z=2.1e-3 K^-1", aniso="未报告测试方向", src="原文表格或正文直接给出",
         mech="大小颗粒混合粉体烧结降低晶格热导率并改善载流子平均自由程",
         vnote="Crossref_Verified; 全文PDF p1,p5直接核对", sl="CIP+sintered n-Bi2Te3", cl=""),
    # 1996 Tokiai 104.63 PDF
    dict(doi="10.2109/jcersj.104.63", mt="p-BST 主表", comp="(Bi2Te3)0.25(Sb2Te3)0.75", ratio=0.333,
         proc="热压 (HP)", strat="晶粒尺寸与粒界声子散射控制",
         tmax=None, ztmax=None, zt300=0.716, trt=298.15, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="原文报告25°C Z=2.4e-3 K^-1 (5 μm晶粒)", aniso="明确同轴匹配 (各向同性)", src="原文表格或正文直接给出",
         mech="控制晶粒尺寸至5 μm使晶界声子散射最优化而无各向异性",
         vnote="Crossref_Verified; 全文PDF p1直接核对", sl="HP 5um p-BST", cl=""),
    # 1996 Tokiai 104.109 PDF - p-type Table 2
    dict(doi="10.2109/jcersj.104.109", mt="p-BST 主表", comp="(Bi2Te3)0.25(Sb2Te3)0.75 + 2 mass% Te", ratio=0.333,
         proc="球磨+热压 (HP 500°C, 20h vs 0.5h)", strat="固溶反应时间与晶粒生长调控",
         tmax=None, ztmax=None, zt300=0.775, trt=298.0, ctmax=None, cztmax=None, czt300=0.176,
         s300=231.2, sig300=657.9, k300=1.35, p300=None,
         bipolar="表2给出298 K实测Z=2.60e-3 K^-1 (20 h) vs 0.59e-3 K^-1 (0.5 h)", aniso="明确同轴匹配 (各向同性，垂直圆面测试)", src="原文表格或正文直接给出",
         mech="20 h热压完成固溶体合金化并保持~5 μm细晶散射声子，室温Z提升至2.60e-3/K",
         vnote="Crossref_Verified; 全文PDF p3表2直接核对", sl="HP 20h p-BST+2%Te", cl="HP 0.5h p-BST+2%Te"),
    # 1996 Tokiai 104.109 PDF - n-type Table 3
    dict(doi="10.2109/jcersj.104.109", mt="n-BTS 辅表", comp="(Bi2Te3)0.95(Bi2Se3)0.05 + 0.07 mass% HgBr2", ratio=None,
         proc="球磨+热压 (HP 490°C, 10h vs 0.5h)", strat="固溶反应时间与晶粒生长调控",
         tmax=None, ztmax=None, zt300=0.596, trt=298.0, ctmax=None, cztmax=None, czt300=0.179,
         s300=-170.7, sig300=763.4, k300=1.11, p300=None,
         bipolar="表3给出298 K实测Z=2.00e-3 K^-1 (10 h) vs 0.60e-3 K^-1 (0.5 h)", aniso="明确同轴匹配 (各向同性，垂直圆面测试)", src="原文表格或正文直接给出",
         mech="10 h热压完成固溶体生成与9 μm晶粒控制，抑制热导率至1.11 W/mK",
         vnote="Crossref_Verified; 全文PDF p3表3直接核对", sl="HP 10h n-BTS", cl="HP 0.5h n-BTS"),
    # 1996 Tokiai 104.837 PDF (early SPS!)
    dict(doi="10.2109/jcersj.104.837", mt="p-BST 主表", comp="(Bi2Te3)0.25(Sb2Te3)0.75 + 2 mass% Se", ratio=0.333,
         proc="等离子体烧结/SPS (480°C, 19.6 MPa, 5 min)", strat="脉冲电流表面净化与快速致密化",
         tmax=None, ztmax=None, zt300=0.805, trt=298.15, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=1.40, p300=None,
         bipolar="正文p5报告PF=3.8e-3 W/mK^2, κ=1.4 W/mK, Z=2.7e-3 K^-1@25°C", aniso="明确同轴匹配 (各向同性)", src="原文表格或正文直接给出",
         mech="脉冲放电破坏粉体表面氧化膜加速固溶扩散并在5 min内获得~4 μm无取向细晶",
         vnote="Crossref_Verified; 全文PDF p5-6直接核对", sl="SPS 480C 5min", cl=""),
    # 2004 Horio PDF
    dict(doi="10.2320/matertrans.45.3309", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3", ratio=0.333,
         proc="单辊甩带+热压 (MS+HP)", strat="快淬薄带微结构细化",
         tmax=None, ztmax=None, zt300=1.00, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=230.0, sig300=None, k300=1.10, p300=None,
         bipolar="摘要报告最高Z=3.34e-3 K^-1 (若按RT 300 K计zT≈1.00)", aniso="未报告测试方向", src="原文表格或正文直接给出",
         mech="快淬薄带直接热压保留晶界声子散射(κ<1.2 W/mK)同时避免碎粉导致过高电阻率",
         vnote="Crossref_Verified; 全文PDF p1,p3-4直接核对", sl="MS foil HP", cl=""),
    # 2005 Jun Jiang PDF (3 pairs: x=0.16, 0.20, 0.24 ZM vs SPS)
    dict(doi="10.2320/matertrans.46.959", mt="p-BST 主表", comp="(Bi2Te3)0.16(Sb2Te3)0.84 + 3 mass% Te", ratio=0.190,
         proc="区熔+SPS (ZM+SPS) vs ZM", strat="Bi:Sb化学计量比与SPS调控",
         tmax=400.0, ztmax=1.01, zt300=0.75, trt=300.0, ctmax=400.0, cztmax=0.95, czt300=0.68,
         s300=184.0, sig300=None, k300=None, p300="2.09e19 cm^-3",
         bipolar="高Sb比例导致高空穴浓度(2.09e19/cm^3)，峰温位于~400 K",
         aniso="明确同轴匹配 (烧结样⊥压轴 vs 区熔样∥生长轴)", src="全曲线数字化读取",
         mech="高Sb比例抑制双极效应并将zT峰推至400 K；SPS细化晶粒降低κ_L",
         vnote="Crossref_Verified; 全文PDF p2-4图3/5与表1核对", sl="x=0.16 SPS", cl="x=0.16 ZM"),
    dict(doi="10.2320/matertrans.46.959", mt="p-BST 主表", comp="(Bi2Te3)0.20(Sb2Te3)0.80 + 3 mass% Te", ratio=0.250,
         proc="区熔+SPS (ZM+SPS) vs ZM", strat="Bi:Sb化学计量比与SPS调控",
         tmax=350.0, ztmax=1.10, zt300=0.93, trt=300.0, ctmax=350.0, cztmax=0.97, czt300=0.77,
         s300=None, sig300=None, k300=None, p300="1.03e19 cm^-3",
         bipolar="增加Bi2Te3比例至x=0.20降低反位缺陷空穴浓度至1.03e19/cm^3，使T_max左移至350 K",
         aniso="明确同轴匹配 (烧结样⊥压轴 vs 区熔样∥生长轴)", src="全曲线数字化读取",
         mech="随Bi2Te3含量增加反位缺陷减少，空穴浓度下降，峰温向低温移动(400→350 K)",
         vnote="Crossref_Verified; 全文PDF p2-4图5与表1核对", sl="x=0.20 SPS", cl="x=0.20 ZM"),
    dict(doi="10.2320/matertrans.46.959", mt="p-BST 主表", comp="(Bi2Te3)0.24(Sb2Te3)0.76 + 3 mass% Te", ratio=0.316,
         proc="区熔+SPS (ZM+SPS) vs ZM", strat="Bi:Sb化学计量比与SPS调控",
         tmax=350.0, ztmax=1.22, zt300=1.16, trt=300.0, ctmax=350.0, cztmax=1.06, czt300=0.95,
         s300=216.0, sig300=1100.0, k300=1.30, p300="0.82e19 cm^-3",
         bipolar="原文明确指出空穴浓度随x增加降至0.82e19/cm^3，使zT_max左移至~350 K利好室温制冷",
         aniso="明确同轴匹配 (烧结样⊥压轴 vs 区熔样∥生长轴)", src="原文表格或正文直接给出",
         mech="提高Bi2Te3占比降低反位缺陷空穴浓度并优化Seebeck系数，叠加SPS晶界声子散射使zT_max=1.22@350 K且室温zT达1.16",
         vnote="Crossref_Verified; 全文PDF p1,p3-4正文与图5核对", sl="x=0.24 SPS", cl="x=0.24 ZM"),
    # 2013 Sci Rep XML (n-BTS)
    dict(doi="10.1038/srep03212", mt="n-BTS 辅表", comp="Bi2Te2.7Se0.3", ratio=None,
         proc="化学剥离+SPS (CE-SPS)", strat="带电晶界选择性散射与能带占据调控",
         tmax=440.0, ztmax=1.00, zt300=None, trt=None, ctmax=340.0, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="双极效应被推迟至400 K以上，zT峰值右移约100 K并在380-500 K形成~1.0平台",
         aniso="未报告测试方向", src="原文表格或正文直接给出",
         mech="带电晶界界面优先散射与能带占据调控抑制双极导热，使zT峰右移~100 K",
         vnote="Crossref_Verified; 全文XML PMC3827612直接核对", sl="exf8h-SPS n-BTS", cl="Commercial ingot"),
    # 2015 Lin PDF (2 records)
    dict(doi="10.3390/en81112323", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3 + 1 wt% gamma-Al2O3", ratio=0.250,
         proc="机械合金化+真空热压 (MA+HP)", strat="氧化物纳米颗粒弥散",
         tmax=340.0, ztmax=1.22, zt300=1.17, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=1080.0, k300=None, p300=None,
         bipolar="正文p7及表1给出zT_300K=1.17, 峰值1.22在323–348 K(表1标340 K)",
         aniso="未报告测试方向", src="原文表格或正文直接给出",
         mech="Al2O3纳米颗粒增强声子散射同时维持高达1080 S/cm室温电导率",
         vnote="Crossref_Verified; 全文PDF p5-8直接核对", sl="1 wt% Al2O3/BST", cl=""),
    dict(doi="10.3390/en81112323", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3 + 3 wt% gamma-Al2O3", ratio=0.250,
         proc="机械合金化+真空热压 (MA+HP)", strat="氧化物纳米颗粒弥散",
         tmax=398.0, ztmax=1.21, zt300=1.00, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=895.0, k300=None, p300=None,
         bipolar="增加Al2O3至3 wt%将T_max从340 K推高至373–398 K(κ最低1.12 W/mK@373 K)",
         aniso="未报告测试方向", src="原文表格或正文直接给出",
         mech="更高纳米颗粒含量降低室温电导率但增强中温声子散射，峰值向398 K右移",
         vnote="Crossref_Verified; 全文PDF p5-8直接核对", sl="3 wt% Al2O3/BST", cl=""),
    # 2016 Xie PDF
    dict(doi="10.3390/en9040236", mt="p-BST 主表", comp="Bi0.48Sb1.52Te3 + 0.05 wt% graphene", ratio=0.316,
         proc="区熔+SPS (ZM+SPS)", strat="石墨烯纳米复合",
         tmax=320.0, ztmax=1.25, zt300=None, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=204.0, sig300=1150.0, k300=None, p300="3.09e19 cm^-3",
         bipolar="S在~380 K达峰后因少数载流子热激发下降；zT在320 K达1.25",
         aniso="垂直或平行注明 (电学⊥压轴, 热学∥压轴; 异轴!)", src="原文表格或正文直接给出",
         mech="石墨烯提升空穴浓度至3.09e19 cm^-3获4.8 mW/mK^2高PF，相界散射压低κ_L至~0.6 W/mK",
         vnote="Crossref_Verified; 全文PDF p2,p4-6直接核对 (注意异轴测试)", sl="0.05 wt% graphene/BST", cl="Pristine BST"),
    # 2017 Serrano-Sanchez Sci Rep XML
    dict(doi="10.1038/s41598-017-05428-4", mt="p-BST 主表", comp="Bi0.35Sb1.65Te3 (actual Bi0.51Sb1.49Te3)", ratio=0.212,
         proc="电弧熔炼 (Arc-melting)", strat="快速凝固成分优化",
         tmax=380.0, ztmax=1.10, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=285.7, k300=None, p300=None,
         bipolar="PPMS测量至380 K，zT>1.1@380 K (S在395 K达350 μV/K)",
         aniso="未报告测试方向", src="原文表格或正文直接给出",
         mech="电弧熔炼形成多尺度纳米片层结构显著降低热导率并提高Seebeck系数",
         vnote="Crossref_Verified; 全文XML PMC5524901直接核对", sl="Arc-melted Bi0.35Sb1.65Te3", cl=""),
    # 2017 Materials XML
    dict(doi="10.3390/ma10060617", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3", ratio=0.333,
         proc="甩带+快速烧结+573 K退火", strat="过热退火载流子衰减测试",
         tmax=300.0, ztmax=0.75, zt300=0.75, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=294.0, sig300=250.0, k300=None, p300="0.7e19 cm^-3",
         bipolar="573 K长时退火使空穴浓度降至0.7e19 cm^-3，本征激发在350–400 K提前出现，zT峰被压低至300 K",
         aniso="未报告测试方向", src="原文表格或正文直接给出",
         mech="573 K退火引发Te析出/缺陷演化使空穴浓度暴跌，本征激发提前至350 K导致zT_max左移至300 K但峰值降至0.75",
         vnote="Crossref_Verified; 全文XML PMC5553525表1与正文直接核对", sl="MS10-573 annealed", cl="MS10 unannealed"),
    # 2020 Shi Nano Res PDF
    dict(doi="10.1007/s12274-019-2590-6", mt="p-BST 主表", comp="BiSbTe", ratio=None,
         proc="溶液法纳米片+SPS", strat="样品不均匀性与同轴3ω修正",
         tmax=373.0, ztmax=1.18, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="S在395 K达峰215 μV/K；同向3ω测得zT_max=1.18@373 K (混轴高估可达1.88)",
         aniso="明确同轴匹配 (同条状样面内3ω热导匹配面内电输运)", src="原文表格或正文直接给出",
         mech="揭示SPS圆盘径向密度/织构不均会导致跨区混测高估zT，严格同轴实测峰值为1.18@373 K",
         vnote="Crossref_Verified; 全文PDF p1-5直接核对", sl="Homogeneity-corrected bar", cl=""),
    # 2020 Hamawandi Frontiers PDF (4 samples -> 2 pairs)
    dict(doi="10.3389/fmats.2020.569723", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3", ratio=0.333,
         proc="微波辅助溶剂法+SPS vs 机械合金化+SPS", strat="微波快速纳米片合成与织构调控",
         tmax=523.0, ztmax=0.76, zt300=0.15, trt=300.0, ctmax=300.0, cztmax=0.27, czt300=0.27,
         s300=105.0, sig300=400.77, k300=0.856, p300=None,
         bipolar="表2实测：MW样带隙更小且声子散射更强，zT随温度升至523 K达0.76；MA样300 K为0.27而502 K降至0.19",
         aniso="未报告测试方向 (圆盘测热、条样测电疑似异轴)", src="原文表格或正文直接给出",
         mech="MW纳米片细晶强力压低热导(0.856→0.466 W/mK)但伴随高温激活，将峰温推高至523 K",
         vnote="Crossref_Verified; 全文PDF p4表2直接核对", sl="MW-Bi0.5Sb1.5Te3", cl="MA-Bi0.5Sb1.5Te3"),
    dict(doi="10.3389/fmats.2020.569723", mt="经典 Bi2Te3 基线", comp="Bi2Te3 (n-type)", ratio=None,
         proc="微波辅助溶剂法+SPS vs 机械合金化+SPS", strat="微波纳米片合成为细晶",
         tmax=440.0, ztmax=1.04, zt300=0.52, trt=300.0, ctmax=460.0, cztmax=0.74, czt300=0.34,
         s300=-125.0, sig300=1063.56, k300=0.948, p300=None,
         bipolar="表2实测：MW-Bi2Te3带隙0.18 eV大于MA-Bi2Te3 (0.16 eV)，抑制双极并拉低峰温20 K",
         aniso="未报告测试方向", src="原文表格或正文直接给出",
         mech="MW工艺扩大表观带隙(0.18 vs 0.16 eV)并细化晶粒降低κ_tot，zT_max从0.74@460 K左移提升至1.04@440 K",
         vnote="Crossref_Verified; 全文PDF p4表2直接核对", sl="MW-Bi2Te3", cl="MA-Bi2Te3"),
    # 2023 Adv Sci XML (n-BTS)
    dict(doi="10.1002/advs.202206395", mt="n-BTS 辅表", comp="n-type Bi2Te3", ratio=None,
         proc="液相热变形+二次热锻 (LPHD+HF2)", strat="热锻增强(00l)织构与力学性能",
         tmax=323.0, ztmax=0.81, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="最高取向度HF2样品在323 K取得峰值zT=0.81", aniso="垂直或平行注明 ((00l)织构取向)", src="原文表格或正文直接给出",
         mech="二次热锻提升(00l)面内取向因子与迁移率，维持近室温峰温323 K",
         vnote="Crossref_Verified; 全文XML PMC9951298直接核对", sl="x=0.015-HF2", cl=""),
    # 2024 Zhang Small Sci XML (n-BTS)
    dict(doi="10.1002/smsc.202300245", mt="n-BTS 辅表", comp="Bi2Te2.8Se0.2S0.01", ratio=None,
         proc="热挤压+退火", strat="晶粒长大与择优取向恢复迁移率",
         tmax=348.0, ztmax=1.12, zt300=None, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=-196.0, sig300=None, k300=None, p300="4.0e19 cm^-3",
         bipolar="S在370 K以上受双极激发转折；300 K PF达~51 μW/cmK^2，zT_max=1.12@348 K",
         aniso="垂直或平行注明 (热挤压取向)", src="原文表格或正文直接给出",
         mech="热挤压+退火消除位错并促进晶粒生长，迁移率由40.4增至150 cm^2/Vs，近室温PF跃升",
         vnote="Crossref_Verified; 全文XML PMC11935137直接核对", sl="Extruded+annealed n-BTS", cl="SPS n-BTS"),
    # 2025 Liu NSR XML (n-BTS)
    dict(doi="10.1093/nsr/nwae448", mt="n-BTS 辅表", comp="Bi2(Te,Se)3 + 0.2% Cu", ratio=None,
         proc="熔体生长/晶格平坦化 (Cu间隙/替位)", strat="晶格平坦化+能带工程",
         tmax=None, ztmax=None, zt300=1.30, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="300 K zT~1.3, 300-523 K平均zT~1.2, 室温κ_L~0.76 W/mK",
         aniso="未报告测试方向", src="原文表格或正文直接给出",
         mech="Cu占据Bi空位减弱缺陷散射并在vdW层间构建电子通道，300 K迁移率达~285 cm^2/Vs",
         vnote="Crossref_Verified; 全文XML PMC11737397直接核对", sl="BTS + 0.2%Cu", cl="Commercial BTS"),
    # 2026 Zhou Sci Adv XML (n-BTS)
    dict(doi="10.1126/sciadv.aef9733", mt="n-BTS 辅表", comp="Bi1.997Ga0.003Te2.7Se0.3 + 0.08 wt% CuI", ratio=None,
         proc="温度梯度区熔 (ZM)", strat="范德瓦耳斯层间波纹应力电声解耦",
         tmax=350.0, ztmax=1.43, zt300=None, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=1.20, p300=None,
         bipolar="面内方向测得300 K κ_tot=1.2 W/mK, 350 K峰值zT=1.43",
         aniso="明确同轴匹配 (面内方向，附面外对照)", src="原文表格或正文直接给出",
         mech="层间Cu与Ga共掺诱导vdW层微褶皱软化声子色散而不散射电子，350 K峰值zT达1.43",
         vnote="Crossref_Verified; 全文XML PMC13232612直接核对", sl="Bi1.997Ga0.003Te2.7Se0.3+CuI", cl="Ga-free BTS+CuI"),
]

# --- PART D: Verified Quantitative Abstracts across 1994-2026 (strictly tagged 仅摘要或二次引用) ---
abstract_entries = [
    # 1980-1999
    dict(doi="10.1063/1.46813", mt="p-BST 主表", comp="(Bi2Te3)0.2(Sb2Te3)0.8", ratio=0.250,
         proc="PIES", strat="粉末细化与元素混合烧结",
         tmax=None, ztmax=None, zt300=0.825, trt=300.0, ctmax=None, cztmax=None, czt300=0.735,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告室温Z=2.75e-3 K^-1 (对比最佳单晶2.0–2.9e-3 K^-1)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="PIES细晶降低晶格热导率使其室温Z接近优质单晶水平",
         vnote="Crossref_Verified; 核自OpenAlex摘要(Z=2.75e-3/K@RT)", sl="PIES polycrystal", cl="Single crystal"),
    dict(doi="10.1109/ict.1997.666980", mt="p-BST 主表", comp="(Bi2Te3)0.175(Sb2Te3)0.825", ratio=0.212,
         proc="无氧球磨+PIES", strat="无氧工艺抑制氧化",
         tmax=None, ztmax=1.00, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=240.0, sig300=1250.0, k300=None, p300=None,
         bipolar="摘要报告ρ=0.8e-5 Ωm (σ=1250 S/cm), S=240 μV/K, zT_max~1.0", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="无氧常规球磨+PIES避免氧致施主缺陷并维持高电导率与Seebeck系数",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Oxygen-free PIES", cl=""),
    dict(doi="10.1557/proc-478-127", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3 (Te-doped)", ratio=0.333,
         proc="热压 (HP 420°C, 200 MPa)", strat="Te掺杂+高密取向热压",
         tmax=None, ztmax=None, zt300=0.807, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告p型Z=2.69e-3/K (同文n型SbI3掺杂2.35e-3/K)", aniso="垂直或平行注明 (沿垂直c轴解理面择优取向)", src="仅摘要或二次引用",
         mech="420°C高压热压形成高密度择优取向与位错，抑制Te挥发优化载流子",
         vnote="Crossref_Verified; 核自Crossref摘要", sl="Te-doped HP BST", cl=""),
    dict(doi="10.1557/proc-478-139", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3 + 4.0 wt% Te", ratio=0.333,
         proc="热挤压 (Hot extrusion 440°C, 20:1)", strat="过量Te掺杂+热挤压动态再结晶",
         tmax=None, ztmax=None, zt300=0.882, trt=300.0, ctmax=None, cztmax=None, czt300=0.633,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告未掺杂Z=2.11e-3/K，4.0 wt% Te掺杂跃升至2.94e-3/K", aniso="垂直或平行注明 (热挤压择优取向)", src="仅摘要或二次引用",
         mech="动态再结晶形成~1 μm等轴细晶与择优取向，4 wt%过量Te优化空穴浓度",
         vnote="Crossref_Verified; 核自Crossref摘要", sl="4 wt% Te hot-extruded", cl="Undoped hot-extruded"),
    dict(doi="10.1109/ict.1998.740331", mt="经典 Bi2Te3 基线", comp="(Bi,Sb,Te,Se) single crystal", ratio=None,
         proc="移动加热器法 (THM)", strat="单晶生长速率调控",
         tmax=None, ztmax=None, zt300=0.90, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告Zp=3.0e-3 K^-1 (n型~3.0e-3 K^-1)", aniso="垂直或平行注明 (平行解理面生长)", src="仅摘要或二次引用",
         mech="THM单晶保持低位错密度(~1e5 cm^-2)与高迁移率实现经典室温基准",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="THM p-type crystal", cl=""),
    dict(doi="10.1063/1.370589", mt="p-BST 主表", comp="(Sb2Te3)72(Bi2Te3)25(Sb2Se3)3 (Te+I compensated)", ratio=0.347,
         proc="水平Bridgman单晶生长", strat="Te+I补偿掺杂调控载流子",
         tmax=None, ztmax=None, zt300=1.14, trt=300.0, ctmax=None, cztmax=None, czt300=1.08,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="300 K实测：仅Te补偿Z=3.6e-3/K (zT=1.08)，Te+I共补偿Z=3.8e-3/K (zT=1.14)",
         aniso="明确同轴匹配 (垂直c轴/沿自然生长方向测试各向异性)", src="仅摘要或二次引用",
         mech="Te与I协同补偿调节空穴浓度并避免过量Te第二相析出，300 K沿生长轴达1.14",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Bridgman p-type Te+I", cl="Bridgman p-type Te-only"),
    dict(doi="10.1063/1.370589", mt="n-BTS 辅表", comp="(Bi2Te3)90(Sb2Te3)5(Sb2Se3)5", ratio=None,
         proc="水平Bridgman单晶生长", strat="经典制冷级n型固溶体基准",
         tmax=None, ztmax=None, zt300=0.96, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="300 K实测Z=3.2e-3/K (zT=0.96)", aniso="明确同轴匹配 (垂直c轴/沿自然生长方向)", src="仅摘要或二次引用",
         mech="高取向Bridgman单晶沿基面高迁移率实现经典室温n型基准",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Bridgman n-type", cl=""),
    # 2000-2007
    dict(doi="10.4028/www.scientific.net/msf.475-479.1759", mt="p-BST 主表", comp="Bi1Sb3Te6 + 0.03 wt% Au", ratio=0.333,
         proc="机械合金化 (MA)", strat="Au受主掺杂调控反位/载流子",
         tmax=None, ztmax=None, zt300=0.84, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告室温Z=2.8e-3/K (无Au对照S_RT=250 μV/K)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="Au原子作为受主捕获少子并提高空穴浓度，增强功率因子",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="MA BST + 0.03 wt% Au", cl="Au-free BST"),
    dict(doi="10.4028/www.scientific.net/msf.510-511.1122", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3 + 4 wt% Te", ratio=0.333,
         proc="氢还原+SPS (350°C, 2 min)", strat="氢还原除氧+过量Te调控",
         tmax=None, ztmax=None, zt300=1.05, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告最高Z=3.5e-3/K (99.2%致密度)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="氢还原去除表面氧化物降低电阻率并提升Seebeck系数，SPS短时低温烧结",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="H2-reduced SPS BST+4%Te", cl=""),
    dict(doi="10.1063/1.2425007", mt="经典 Bi2Te3 基线", comp="p-type Bi2Te3", ratio=None,
         proc="甩带+SPS (40 m/s)", strat="层状纳米结构与晶界声子散射",
         tmax=300.0, ztmax=1.35, zt300=1.35, trt=300.0, ctmax=None, cztmax=None, czt300=0.78,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告300 K zT=1.35，较同温区熔样提升73% (推算对照约0.78)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="高转速甩带+SPS构筑层状纳米结构大幅降低κ_L并提升电导率，300 K即达峰值",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="MS 40m/s + SPS Bi2Te3", cl="ZM Bi2Te3"),
    dict(doi="10.1063/1.2745413", mt="p-BST 主表", comp="(Cu4Te3)0.025-(Bi0.5Sb1.5Te3)0.975", ratio=0.333,
         proc="SPS", strat="Cu4Te3赝二元合金化/重掺杂",
         tmax=474.0, ztmax=1.26, zt300=None, trt=None, ctmax=318.0, cztmax=0.58, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="明确对比：基体BST峰温318 K (zT=0.58)，Cu4Te3合金化将峰温大幅推高+156 K至474 K (zT=1.26)",
         aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="Cu4Te3大幅提高电导率并抑制中温热激发，将峰值从318 K强力推向474 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="x=0.025 Cu4Te3-BST", cl="Pristine Bi0.5Sb1.5Te3"),
    dict(doi="10.1109/ict.2007.4569414", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3", ratio=0.333,
         proc="甩带+SPS (10 m/s)", strat="5-15 nm纳米晶粒细化",
         tmax=300.0, ztmax=1.20, zt300=1.20, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告300 K下最高zT=1.20", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="甩带诱导5-15 nm纳米晶强烈散射声子降低晶格热导率，300 K实现1.20",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="MS 10m/s + SPS BST", cl=""),
    # 2008-2017
    dict(doi="10.1063/1.2900960", mt="经典 Bi2Te3 基线", comp="Bi2Te3/Sb2Te3 laminated nanocomposite", ratio=None,
         proc="水热合成+热压 (HP)", strat="5-50 nm交替层状纳米复合",
         tmax=None, ztmax=1.47, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告最大zT=1.47", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="水热纳米片叠层结构增强界面声子散射",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Bi2Te3/Sb2Te3 laminated", cl=""),
    dict(doi="10.1021/nl803235n", mt="p-BST 主表", comp="BiSbTe nanograined bulk", ratio=None,
         proc="球磨+热压 (BM+HP)", strat="纳米晶粒与富Bi界面层",
         tmax=373.0, ztmax=1.40, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300="2.5e19 cm^-3",
         bipolar="正文p1-4明确报告p=2.5e19/cm^3, 峰值zT=1.4@100°C (373 K)", aniso="未报告测试方向", src="原文表格或正文直接给出",
         mech="微米-纳米双峰晶粒、4 nm富Bi晶界层与纳米析出相降低κ并保持电导，峰温位于373 K",
         vnote="Crossref_Verified; 本地PDF直接核对", sl="Nanograined BST", cl=""),
    dict(doi="10.1063/1.3097026", mt="p-BST 主表", comp="Bi0.52Sb1.48Te3", ratio=0.351,
         proc="甩带+快速SPS (MS+SPS)", strat="非晶基体嵌5-15 nm共格纳米晶",
         tmax=300.0, ztmax=1.56, zt300=1.56, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告300 K zT~1.56 (高于商用区熔锭50%以上)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="非晶包裹共格纳米晶界强力抑制κ_L同时不破坏载流子迁移率，峰值守住300 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="MS+SPS Bi0.52Sb1.48Te3", cl="Commercial ingot"),
    dict(doi="10.1063/1.3427427", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3 (40 wt% nanoinclusions)", ratio=0.250,
         proc="甩带纳米粉+固相微米粉混烧", strat="多尺度纳米-微米复合",
         tmax=316.0, ztmax=1.80, zt300=1.50, trt=300.0, ctmax=None, cztmax=None, czt300=1.15,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告室温zT>1.5, 峰值1.80@43°C (316 K)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="40 wt%甩带纳米包裹体全谱散射声子并保持良好功率因子，峰值停留在近室温316 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="40 wt% nano/micro BST", cl="Bulk BST"),
    dict(doi="10.1063/1.3541654", mt="p-BST 主表", comp="BiSbTe / 0.75 wt% ZnAlO", ratio=None,
         proc="区熔 (ZM)", strat="ZnAlO纳米氧化物弥散",
         tmax=370.0, ztmax=1.33, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告370 K峰值zT=1.33 (同温较基体提升34%)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="ZnAlO纳米粉提高电导率并降低晶格热导率，峰值位于370 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="BST + 0.75 wt% ZnAlO", cl="Pristine BST"),
    dict(doi="10.1021/nl202935k", mt="n-BTS 辅表", comp="n-type Bi2Te3 nanowires", ratio=None,
         proc="溶液法超细纳米线+SPS", strat="8 nm纳米线高密度界面散射",
         tmax=380.0, ztmax=0.96, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告380 K峰值zT=0.96", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="纳米线SPS块体界面密度极高抑制热导率，峰温位于380 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="n-Bi2Te3 NW-SPS", cl="Commercial n-BTS"),
    dict(doi="10.1002/adfm.201300146", mt="p-BST 主表", comp="Bi0.3Sb1.7Te3 / 0.4 vol% SiC", ratio=0.176,
         proc="球磨+烧结", strat="SiC纳米颗粒共格界面复合",
         tmax=373.0, ztmax=1.33, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告373 K峰值zT=1.33", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="高Sb组分加共格SiC界面协同提高S/σ并降低κ_L，峰值位于373 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="BST + 0.4 vol% SiC", cl="Pristine BST"),
    dict(doi="10.1039/c3ta12764h", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3", ratio=0.333,
         proc="商用区熔锭+热变形 (ZM+HD)", strat="热变形原位纳米化",
         tmax=300.0, ztmax=1.30, zt300=1.30, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告近室温取得zT~1.3 (较ZM提升~50%)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="热变形对商用ZM锭原位引入纳米结构与位错缺陷显著降低κ_L且保留近室温峰",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Hot-deformed ZM BST", cl="ZM ingot"),
    dict(doi="10.1063/1.4817074", mt="p-BST 主表", comp="(Bi2Te3)0.2(Sb2Te3)0.8 + 0.55 vol% a-SiO2", ratio=0.250,
         proc="球磨+烧结", strat="非晶SiO2纳米颗粒能量过滤",
         tmax=363.0, ztmax=1.27, zt300=1.12, trt=303.0, ctmax=363.0, cztmax=1.06, czt300=0.88,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要实测：复合样303 K达1.12、363 K达1.27，对照为0.88@303 K与1.06@363 K",
         aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="非晶SiO2纳米相界面势垒诱导低能载流子能量过滤并散射声子，303-363 K全面抬升",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="0.55 vol% a-SiO2/BST", cl="Pristine BST"),
    dict(doi="10.1007/s11664-013-2850-2", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3 (40% nanograin)", ratio=0.250,
         proc="机械合金化+真空热压 (MA+HP)", strat="纳米-微米双峰复合粉末",
         tmax=373.0, ztmax=1.19, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告373 K峰值zT=1.19，450-575 K维持0.7-1.1", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="微米晶提供高速载流子通道而纳米晶散射声子并展宽中温平台",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="40% nanograin BST", cl="Monolithic BST"),
    dict(doi="10.1038/am.2013.86", mt="p-BST 主表", comp="Bi0.3Sb1.7Te3", ratio=0.176,
         proc="热变形 (HD)", strat="高Sb合金化扩带隙+类施主效应+多尺度缺陷",
         tmax=380.0, ztmax=1.30, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要明确以中低温发电为目标，将T_max主动右移至380 K (zT_av=1.18@300-480 K)",
         aniso="明确同轴匹配 (面内方向测试全参数)", src="仅摘要或二次引用",
         mech="Sb高含量提高空穴浓度并扩大带隙，抑制高温本征激发将最佳工作温区上移至380 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="HD Bi0.3Sb1.7Te3", cl=""),
    dict(doi="10.1002/aenm.201401391", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3", ratio=0.333,
         proc="甩带+等离子体活化烧结 (MS-PAS)", strat="多级分层微结构与原位纳米析出",
         tmax=340.0, ztmax=1.22, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告340 K峰值zT=1.22，较ZM锭提升~40%，力学强度提升6-8倍", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="MS-PAS构造分层微纳结构抑制κ_L同时保持适中空穴浓度，峰值位于340 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="MS-PAS Bi0.5Sb1.5Te3", cl="ZM ingot"),
    dict(doi="10.1039/c5tc01318f", mt="p-BST 主表", comp="BiSbTe + Cu3SbSe4", ratio=None,
         proc="粉末烧结复合", strat="Cu3SbSe4纳米异质结界位垒复合",
         tmax=467.0, ztmax=1.61, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告峰值zT=1.61大幅右移至467 K", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="异质结势垒载流子散射与界面声子散射在高温段收益更大，将峰值推高至467 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="BST + Cu3SbSe4", cl=""),
    dict(doi="10.1002/aenm.201600595", mt="p-BST 主表", comp="BiSbTe (large-size 30-60 mm)", ratio=None,
         proc="甩带+等离子体活化烧结 (MS-PAS)", strat="大尺寸烧结温度场均匀化",
         tmax=373.0, ztmax=1.15, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告373 K峰值zT=1.15 (较商用ZM提升~17%)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="延长烧结时间与石墨模具设计改善大尺寸坯体成分均一性，峰值位于373 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Large-size MS-PAS BST", cl="Commercial ZM"),
    dict(doi="10.1016/j.jmat.2016.08.002", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3 + 0.1 wt% CNTs", ratio=0.250,
         proc="高温高压淬火 (HPHT 4 GPa)", strat="高压快速压淬原位纳米结构+CNT复合",
         tmax=373.0, ztmax=1.42, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告373 K峰值zT=1.42 (κ最低0.74 W/mK@373 K)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="HPHT压淬诱导晶格畸变与纳米晶结合CNT界面能量过滤，峰值位于373 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="HPHT 0.1% CNT/BST", cl=""),
    dict(doi="10.1038/am.2016.134", mt="p-BST 主表", comp="Bi0.3Sb1.625In0.075Te3", ratio=0.185,
         proc="熔融+热变形 (HD)", strat="In掺杂扩带隙+热变形主动上移温区",
         tmax=500.0, ztmax=1.40, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要明确报道通过In掺杂扩带隙将传统近室温材料工作温区刻意上移至中温区，zT_max~1.4@500 K (zT_av~1.3@400-600 K)",
         aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="In替位调控点缺陷并显著增大带隙抑制双极效应，热变形优化载流子浓度将T_max推至500 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="HD Bi0.3Sb1.625In0.075Te3", cl="ZM BST"),
    dict(doi="10.1063/1.4941757", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3 + 0.3 vol% Cu2Se", ratio=0.250,
         proc="烧结复合", strat="Cu2Se纳米相复合抑制少子传输",
         tmax=488.0, ztmax=1.60, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告400 K zT=1.3, 488 K高达1.60 (明显向中温右移)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="Cu2Se纳米相抑制高温少子双极输运并大幅降低488 K晶格热导率60%",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="0.3 vol% Cu2Se/BST", cl=""),
    dict(doi="10.1021/acsami.7b01473", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3", ratio=0.333,
         proc="溶液合成+过量Te液相烧结 (LPS)", strat="异质界面势垒阻挡少数载流子",
         tmax=375.0, ztmax=1.40, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告375 K zT>1.4，明确归因于高温区少子阻挡抑制双极热导", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="液相烧结构筑能带弯曲界面阻挡少子激活并宽频散射声子，峰值在375 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Solution LPS BST", cl="Commercial ingot"),
    dict(doi="10.1166/jnn.2017.14820", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3 + 1-3 wt% Te", ratio=0.250,
         proc="熔融+SPS", strat="过量Te抑制Te空位",
         tmax=300.0, ztmax=1.10, zt300=1.10, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告300 K zT=1.1", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="1-3 wt%过量Te抑制烧结过程中不可控Te空位形成，优化300 K制冷性能",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="SPS BST + 1-3 wt% Te", cl="Stoichiometric BST"),
    # 2018-2026
    dict(doi="10.1007/s12598-018-1005-2", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3-xSex + 3 wt% Te", ratio=0.333,
         proc="区熔 (ZM)", strat="Se点缺陷掺杂与Sb比例再平衡",
         tmax=350.0, ztmax=1.20, zt300=1.10, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要明确指出Se掺杂提高载流子浓度并抑制本征激发导致zT峰右移至350 K (zT=1.2)；随后降低Sb含量重新优化室温zT至1.1@300 K",
         aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="Se掺杂提升空穴浓度使T_max向高温右移，降低Sb含量反过来将性能拉回300 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="ZM Se-doped BST+3%Te", cl="ZM BST+3%Te"),
    dict(doi="10.1021/acsnano.8b03099", mt="n-BTS 辅表", comp="n-type Bi2Te3-xSex", ratio=None,
         proc="胶体纳米晶+过量Te液相热压", strat="晶体学择优取向+TeBi施主",
         tmax=438.0, ztmax=1.31, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告438 K峰值1.31 (320-500 K平均1.15)，双极激发受抑制",
         aniso="明确同轴匹配 (平行压轴/c轴方向因κ剧降反超)", src="仅摘要或二次引用",
         mech="过量Te润滑旋转晶粒促进(00l)重构并引入TeBi施主推高电子浓度，将峰推至438 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Textured n-BTS NC", cl="Commercial ingot"),
    dict(doi="10.1002/aenm.202000757", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3 / amorphous B", ratio=0.333,
         proc="烧结复合", strat="纳米非晶硼复合诱导电声协同位错",
         tmax=375.0, ztmax=1.60, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告375 K峰值zT=1.60", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="非晶B夹杂诱发高密度位错和纳米缺陷显著降热导同时保持载流子输运",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="BST / amorphous B", cl=""),
    dict(doi="10.1016/j.jmat.2021.02.013", mt="p-BST 主表", comp="Bi0.3Sb1.7Te3 / 0.2% LaFeSi", ratio=0.176,
         proc="SPS", strat="磁热LaFeSi界面Te空位调控载流子",
         tmax=380.0, ztmax=1.11, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告380 K峰值zT=1.11 (单偶器件温差4.9 K)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="界面反应产生Te空位降低过高的空穴浓度，提高Seebeck系数并散射声子",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="0.2% LFS/BST", cl="Pristine BST"),
    dict(doi="10.1016/j.jmat.2021.03.003", mt="p-BST 主表", comp="Bi0.5Sb1.46Ni0.04Te3", ratio=0.342,
         proc="烧结掺杂", strat="Ni替位Sb受主掺杂抑制本征激发",
         tmax=433.0, ztmax=1.38, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="题名与摘要明确：Ni掺杂提供额外空穴抑制本征激发，刻意将zT峰值推高至433 K", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="Ni替位Sb引入额外空穴抑制高温双极效应，明确使T_max右移至433 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Bi0.5Sb1.46Ni0.04Te3", cl="Bi0.5Sb1.5Te3"),
    dict(doi="10.1021/acsami.1c19172", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3", ratio=0.333,
         proc="机械剥离+SPS (ME-SPS 20 MPa)", strat="织构保留+高密度位错网络",
         tmax=350.0, ztmax=1.20, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告350 K峰值zT=1.20 (F=0.8, PF=4.8 mW/mK^2)", aniso="垂直或平行注明 (F=0.8强织构)", src="仅摘要或二次引用",
         mech="20 MPa机械剥离SPS同时保留F=0.8高取向和~1e10/cm^2位错，兼具近室温电输运与力学强度",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="ME-SPS 20 MPa", cl="ZM ingot"),
    dict(doi="10.1039/d1ra07138f", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3 + 0.5 wt% PbTe", ratio=0.250,
         proc="纳米复合烧结", strat="PbTe纳米颗粒复合与载流子优化",
         tmax=482.0, ztmax=1.60, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告482 K峰值zT=1.60 (300-500 K平均1.38, κ_L低至0.26 W/mK@429 K)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="PbTe纳米颗粒优化载流子浓度同时通过Callaway界面散射极大压低中温κ_L，峰值推向482 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="BST + 0.5 wt% PbTe", cl="Pristine BST"),
    dict(doi="10.1002/advs.202201353", mt="n-BTS 辅表", comp="n-type Bi2Te2.7Se0.3 + CuI/Cu", ratio=None,
         proc="两步热驱动Cu插层", strat="CuI稳定S + 范德瓦耳斯层间Cu调制掺杂",
         tmax=300.0, ztmax=1.42, zt300=1.42, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告近室温zT=1.42, 300 K PF≈63.5 μW/cmK^2, 300-450 K平均1.36", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="层间插层Cu提供空间分离传导电子(调制掺杂)，实现超高室温PF与近室温1.42",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Cu-intercalated n-BTS", cl="Pristine n-BTS"),
    dict(doi="10.1016/j.jmrt.2021.12.096", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3 + 0.05 wt% GNS", ratio=0.250,
         proc="高能球磨+SPS", strat="单层石墨烯复合",
         tmax=373.0, ztmax=0.801, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告348-398 K区间zT=0.801 (323 K较纯BST提升65%)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="17 nm纳米晶与单层石墨烯复合强化界面声子散射",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="0.05 wt% GNS/BST", cl="Pristine BST"),
    dict(doi="10.54227/mlab.20220026", mt="p-BST 主表", comp="Bi0.35Sb1.65Te3", ratio=0.212,
         proc="粉末烧结", strat="Bi:Sb成分比调优+Sb2Te3析出推迟双极",
         tmax=373.0, ztmax=1.35, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告373 K峰值~1.35 (298-498 K平均1.18)，载流子从1.9增至3.9e19/cm^3",
         aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="提高Sb含量将空穴浓度提至3.9e19/cm^3并用多尺度Sb2Te3析出相推迟双极效应至中温区",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Bi0.35Sb1.65Te3", cl="Bi0.5Sb1.5Te3"),
    dict(doi="10.1002/adfm.202301423", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3 + 0.01 MnO2", ratio=0.250,
         proc="球磨+烧结", strat="原位Sb2O3纳米析出+富Te抑制类施主效应",
         tmax=348.15, ztmax=1.43, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告75°C (348.15 K) zT_max=1.43，31对器件T_h=300 K制冷ΔT_max=70.1 K",
         aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="MnO2原位反应生成Sb2O3与富Te相抑制类施主效应，同时Te挥发孔隙强降κ_L",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="BST + 0.01 MnO2", cl=""),
    dict(doi="10.1016/j.jmat.2022.09.017", mt="n-BTS 辅表", comp="Bi2Te2.79Se0.21", ratio=None,
         proc="区熔+快速热挤压 (ZM+HE)", strat="动态再结晶抑制类施主效应",
         tmax=320.0, ztmax=1.00, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=1.35, p300=None,
         bipolar="摘要明确面向室温制冷：320 K取得zT=1.0 (PF=43.1 μW/cmK^2, κ=1.35 W/mK)",
         aniso="垂直或平行注明 (热挤压择优取向)", src="仅摘要或二次引用",
         mech="快速热挤压动态再结晶抑制类施主效应并保留高迁移率择优取向，峰值稳在320 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Hot-extruded n-BTS", cl="ZM ingot"),
    dict(doi="10.1080/00325899.2023.2251253", mt="p-BST 主表", comp="BiSbTe + expanded graphene", ratio=None,
         proc="水雾化+球磨+SPS", strat="膨胀石墨烯复合",
         tmax=400.0, ztmax=1.10, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告400 K峰值zT=1.1 (κ降至0.8 vs 基体0.9 W/mK)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="二维石墨烯提高电导率并在400 K强化界面声子散射",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="BST + expanded graphene", cl="Pristine BST"),
    dict(doi="10.26599/jac.2023.9220825", mt="n-BTS 辅表", comp="Bi2Te2.7Se0.3 + 1 wt% KCl-treated", ratio=None,
         proc="选择性溶解+SPS", strat="表面氧诱导Bi2TeO5+富Te液相晶粒生长",
         tmax=None, ztmax=0.96, zt300=None, trt=None, ctmax=None, cztmax=0.76, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告zT_max从0.76增至0.96 (κ_L@298 K从0.8降至0.6 W/mK)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="吸附羟基诱发Bi2TeO5与TeBi反位缺陷，调控电子浓度并降低κ_L",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="1 wt% KCl-treated n-BTS", cl="Pristine n-BTS"),
    dict(doi="10.1002/adfm.202315591", mt="p-BST 主表", comp="Bi0.5Sb1.496Cu0.004Te2.98", ratio=0.334,
         proc="微结构与载流子协同调控", strat="梯度纳米孪晶+Cu掺杂提升加权迁移率",
         tmax=350.0, ztmax=1.45, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告350 K峰值zT=1.45 (300-500 K平均1.20，17对器件η=6.5%@ΔT=200 K)",
         aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="梯度纳米孪晶降低κ_L 31%且Cu优化载流子提高加权迁移率24%，350 K达峰",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Bi0.5Sb1.496Cu0.004Te2.98", cl="Pristine BST"),
    dict(doi="10.1002/smll.202306701", mt="p-BST 主表", comp="Bi0.5Sb1.5Te2.94Se0.06 + 0.11 wt% Cu2GeSe3", ratio=0.333,
         proc="球磨+烧结", strat="Cu2GeSe3与Se协同弥补球磨类施主损失并增有效质量",
         tmax=350.0, ztmax=1.41, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告350 K峰值zT=1.41 (300-500 K平均1.23，室温PF=43.6 μW/cmK^2)",
         aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="Cu/Ge补偿球磨引起的空穴偏移并借助Se提升md*，位错阵列降κ_L",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="BST+Cu2GeSe3+Se", cl="Pristine BST"),
    dict(doi="10.1002/smll.202406179", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3 / 0.8 wt% mesoporous SiO2", ratio=0.250,
         proc="有序介孔复合烧结", strat="介孔SiO2抑制空位缺陷与声电解耦",
         tmax=348.0, ztmax=1.50, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告348 K峰值zT=1.50 (ΔT=222.7 K效率6.6%)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="4 nm介孔SiO2缓解本征空位缺陷不良影响并强烈散射声子，348 K达1.5",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="0.8 wt% meso-SiO2/BST", cl=""),
    dict(doi="10.1039/d4ta03062a", mt="p-BST 主表", comp="BiSbTe", ratio=None,
         proc="机器学习辅助3D挤出打印", strat="增材打印工艺室温寻优",
         tmax=300.0, ztmax=1.30, zt300=1.30, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要明确报道在室温取得超高zT=1.3", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="机器学习优化3D挤出打印浆料与烧结窗口实现300 K高zT=1.3",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="ML-3D printed BST", cl=""),
    dict(doi="10.1002/aenm.202404653", mt="n-BTS 辅表", comp="Bi2Te2.79Se0.21I0.004 + 0.3% Ag", ratio=None,
         proc="晶格平坦化+Ag层间插层", strat="Ag占vdW层间抑制Te空位",
         tmax=300.0, ztmax=1.10, zt300=1.10, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告室温zT≈1.1，全尺寸制冷器T_h=300 K ΔT_max=68.3 K", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="Ag进入vdW层抑制Te空位形成并构建电子传输通道，大幅提升室温迁移率",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="BTSI + 0.3% Ag", cl="Commercial n-BTS"),
    dict(doi="10.1016/j.jmat.2025.101090", mt="p-BST 主表", comp="Bi0.3Sb1.7Te3", ratio=0.176,
         proc="机械合金化+SPS (MA+SPS)", strat="原子缺陷抑制+纳米孔隙",
         tmax=300.0, ztmax=1.16, zt300=1.16, trt=300.0, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告无外掺杂本征Bi0.3Sb1.7Te3室温zT_300K=1.16 (300-473 K平均1.21, 7对模块ΔT>70 K@T_h=300 K)",
         aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="抑制SbTe与vSb受主缺陷提升迁移率，微扩带隙至0.24 eV并借分散纳米孔保障高室温zT与206 MPa抗压强度",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Defect-suppressed Bi0.3Sb1.7Te3", cl=""),
    dict(doi="10.1016/j.jmst.2024.06.037", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3 + ALD oxide hollow glass bubbles", ratio=0.333,
         proc="原子层沉积界面修饰多孔烧结", strat="ALD纳米氧化层抑制多孔载流子散射",
         tmax=350.0, ztmax=1.22, zt300=None, trt=None, ctmax=350.0, cztmax=0.99, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告350 K zT从0.99提升至1.22 (+23.2%)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="中空玻璃微球表面ALD纳米氧化层削弱孔隙-基体界面载流子散射同时保留声子散射",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="ALD-oxide porous BST", cl="Unmodified porous BST"),
    dict(doi="10.1039/d4mh00977k", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3 + 0.03 wt% Ag9GaTe6", ratio=0.250,
         proc="粉末烧结", strat="Ag/Ga双掺诱导高密度板条孪晶",
         tmax=350.0, ztmax=1.40, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告350 K峰值zT=1.40 (室温PF=48.8 μW/cmK^2, κ_L=0.50 W/mK@300 K)",
         aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="板条孪晶、三叉晶界与Sb富集析出相协同降κ_L并提升室温功率因子",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="BST + 0.03 wt% Ag9GaTe6", cl="Pristine BST"),
    dict(doi="10.1063/5.0289947", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3 (Sb-doped porous)", ratio=0.333,
         proc="高压合成 (HPS)", strat="Sb掺杂+纳米多孔协同",
         tmax=373.0, ztmax=0.98, zt300=None, trt=None, ctmax=None, cztmax=0.64, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告373 K峰值zT从致密样0.64升至0.98 (+53%)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="Sb掺杂调载流子(贡献1/3)与纳米孔降κ_L至0.31 W/mK@413 K(贡献2/3)协同",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Sb-doped porous BST", cl="Undoped dense BST"),
    dict(doi="10.55766/sujst9078", mt="p-BST 主表", comp="Bi0.4Sb1.6Te3", ratio=0.250,
         proc="真空熔融+真空热压 (HP 523 K)", strat="低温真空热压工艺",
         tmax=329.0, ztmax=0.88, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告329 K峰值zT=0.88 (测试区间325-525 K)", aniso="未报告测试方向", src="仅摘要或二次引用",
         mech="523 K低温热压保持近室温峰温329 K",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="HP 523K Bi0.4Sb1.6Te3", cl=""),
    dict(doi="10.1002/smll.202509653", mt="p-BST 主表", comp="Bi0.5Sb1.5Te3 (Cu-intercalated)", ratio=0.333,
         proc="热驱动Cu插层+SPS织构化", strat="vdW层间Cu插层+基面高度取向",
         tmax=370.0, ztmax=1.60, zt300=None, trt=None, ctmax=None, cztmax=None, czt300=None,
         s300=None, sig300=None, k300=None, p300=None,
         bipolar="摘要报告370 K峰值zT≈1.6 (+70%), PF≈60.6 μW/cmK^2, μ由158升至287 cm^2/Vs",
         aniso="垂直或平行注明 (SPS基面高度取向保留单晶各向异性优势)", src="仅摘要或二次引用",
         mech="热驱动Cu插入vdW间隙避免高温合金化无序，SPS织构保高迁移率同时增强声子散射",
         vnote="Crossref_Verified; 核自OpenAlex摘要", sl="Cu-intercalated SPS BST", cl="Non-intercalated BST"),
]

for e in fulltext_entries + abstract_entries:
    make_record(
        doi=e["doi"], material_type=e["mt"], nominal_composition=e["comp"], bi_sb_ratio=e["ratio"],
        synthesis_process=e["proc"], modification_strategy=e["strat"],
        T_max_K=e["tmax"], zT_max=e["ztmax"], zT_300K=e["zt300"], T_rt_K=e["trt"],
        ctrl_T_max_K=e["ctmax"], ctrl_zT_max=e["cztmax"], ctrl_zT_300K=e["czt300"],
        S_300K_uVK=e["s300"], sigma_300K_Scm=e["sig300"], kappa_300K_WmK=e["k300"], carrier_conc_300K=e["p300"],
        bandgap_or_bipolar_note=e["bipolar"], anisotropy_axis_status=e["aniso"], data_source_type=e["src"],
        physical_mechanism_of_shift=e["mech"], verification_note=e["vnote"],
        sample_label=e["sl"], ctrl_label=e["cl"],
    )

db = pd.DataFrame(records)
# Sort chronologically and assign clean record_id
db = db.sort_values(["year", "doi", "material_type", "sample_label"]).reset_index(drop=True)
db["record_id"] = [f"RT-{i+1:03d}" for i in range(len(db))]

# Verify every DOI in db is in literature_pool_verified
missing = set(db["doi"]) - set(vdf["doi"])
assert not missing, f"Missing DOIs in literature_pool_verified: {missing}"

db.to_csv("review_rt_migration/data/bst_zt_peak_migration_db.csv", index=False)
print(f"\nSaved bst_zt_peak_migration_db.csv: {len(db)} total records across {db['doi'].nunique()} unique DOIs!")
print("\nEra counts in DB:")
print(db["period_era"].value_counts().sort_index())
print("\nMaterial type counts in DB:")
print(db["material_type"].value_counts())
print("\nData source type counts in DB:")
print(db["data_source_type"].value_counts())
print("\nAnisotropy status counts in DB:")
print(db["anisotropy_axis_status"].value_counts())
print("\nNon-null core metrics:")
for c in ["T_max_K", "zT_max", "zT_300K", "zT_rt_to_max_ratio", "ctrl_T_max_K", "delta_T_max_K", "S_300K_uVK", "sigma_300K_Scm", "kappa_300K_WmK", "carrier_conc_300K"]:
    print(f"  {c}: {db[c].notna().sum()}")
