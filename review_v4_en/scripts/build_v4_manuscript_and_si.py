#!/usr/bin/env python3
"""
Generate the polished English manuscript (BST_Review_v4_EN_Manuscript.md)
and Supplementary Information (BST_Review_v4_EN_SI.md) with natural international-journal
phrasing (clean lab-to-device translation narrative):
- Coupled p-n device efficiency retention R_eta,couple = eta_meas / eta_theo(ZT_couple)
  separating single-leg (n=2), p-n unicouple (n=3), compact (n=7), and full-scale (n=10) modules,
  with commercial n-leg sensitivity band zT_avg,n in [0.70, 0.90] and corrected 4-upgrade analysis.
- All physical/data fixes preserved (R-3m three-fold rotoinversion, charge-balanced Kröger-Vink
  donor-like equation + O2/Bi2TeO5 mechanism, Candolfi 2025 Bi0.4Sb1.6Te3 Ref+MS, Abstract SLM vs
  A-HF/TIFS strength distinction, removing Tier 3 Kim 2015 from Track A/Fig 7, primary-verified
  Hu 2020 In+Cu 1.61/1.47, Pang 2024 1.45/1.20, Ref [201] Small Science 2025/online 2023).
- Transparent 53 vs 80 cohort division, OA sampling bias disclosure, quantitative transport/device
  analyses alongside structured manufacturing/reliability benchmarks, restrained RT statistical phrasing.
- Kumari et al. (2025) [115] in Box 1; Data & Code Availability + Conflict of Interest restored.
"""
import json
import re
from pathlib import Path
import pandas as pd

ROOT = Path("/Users/juleyau/code/综述/review_v4_en")
DATA = ROOT / "data"

stats = json.loads((DATA / "v4_master_stats.json").read_text(encoding="utf-8"))
refs_raw = json.loads((DATA / "v4_outer_refs.json").read_text(encoding="utf-8"))
ref_by_num = {r["num"]: r for r in refs_raw}
df_bulk = pd.read_csv(DATA / "v4_bulk_paired_80.csv")
df_g4c = pd.read_csv(DATA / "v4_g4_device_22_coupled.csv")
df_d18 = pd.read_csv(DATA / "v4_lorenz_d1_d8_matrix.csv")


def clean_ref_text(num: int, text: str) -> str:
    s = text.strip().replace("et al..", "et al.")
    if num == 201:
        return (
            "Liu F, Zhang M, Nan P, et al. Unraveling the origin of donor-like effect in "
            "bismuth-telluride-based thermoelectric materials. *Small Science*, 2025, **5**(3): "
            "2300082 (published online 2023). https://doi.org/10.1002/smsc.202300082"
        )
    s = re.sub(r"\bP-[Tt]ype\b", "p-type", s)
    s = re.sub(r"\bp\s*[-‐–]\s*[Tt]ype\b", "p-type", s)
    s = re.sub(r"\bN-[Tt]ype\b", "n-type", s)
    s = re.sub(r"\bn\s*[-‐–]\s*[Tt]ype\b", "n-type", s)
    fixes = [
        ("materialsBi2Te3andSb2Te3from", "materials Bi2Te3 and Sb2Te3 from"),
        ("of Bi2Te3and Sb2Te3", "of Bi2Te3 and Sb2Te3"),
        ("ofp1/2corrections", "of p1/2 corrections"),
        ("ofBi2Te3compounds", "of Bi2Te3 compounds"),
        ("bi0.5sb1.5te3", "Bi0.5Sb1.5Te3"),
        ("Bi 0.5 Sb 1.5 Te 3", "Bi0.5Sb1.5Te3"),
        ("Bi 2 Te 3", "Bi2Te3"),
        ("Bi 2 Te 2.7 Se 0.3", "Bi2Te2.7Se0.3"),
        ("Cu 3 SbSe 3", "Cu3SbSe3"),
        ("Cu 2 GeSe 3", "Cu2GeSe3"),
        ("Mg 3 Bi 2", "Mg3Bi2"),
        ("WSe 2", "WSe2"),
        ("  ", " "),
    ]
    for a, b in fixes:
        s = s.replace(a, b)
    return s


def format_references() -> str:
    lines = []
    for r in sorted(refs_raw, key=lambda x: x["num"]):
        lines.append(f"[{r['num']}] {clean_ref_text(r['num'], r['text'])}")
    assert len(lines) == 219
    return "\n\n".join(lines)


def fmt_dir(d_raw: str) -> str:
    m = {
        "perp_press": r"$\perp$ press",
        "perp_to_press": r"$\perp$ press",
        "par_press": r"$\parallel$ press",
        "parallel_to_press": r"$\parallel$ press",
        "par_growth": r"$\parallel$ build",
        "isotropic_verified": "Isotropic",
        "unspecified": "Unspec.",
    }
    return m.get(str(d_raw), str(d_raw))


def get_bulk_row(ref_num: int) -> pd.Series:
    doi = ref_by_num[ref_num]["doi"].lower()
    m = df_bulk[df_bulk["doi"].str.lower() == doi]
    assert len(m) >= 1, f"Ref [{ref_num}] ({doi}) not found in v4_bulk_paired_80.csv!"
    return m.iloc[0]


def spb_kres(row: pd.Series):
    kc = km = None
    if pd.notna(row["kt_ctrl"]) and pd.notna(row["sigma_ctrl"]) and pd.notna(row["L_spb_ctrl_1e8"]):
        kc = row["kt_ctrl"] - row["L_spb_ctrl_1e8"] * 1e-8 * (row["sigma_ctrl"] * 100.0) * row["T_RT_ctrl"]
    elif pd.notna(row["kL_rep_ctrl"]):
        kc = row["kL_rep_ctrl"]
    if pd.notna(row["kt_mod"]) and pd.notna(row["sigma_mod"]) and pd.notna(row["L_spb_mod_1e8"]):
        km = row["kt_mod"] - row["L_spb_mod_1e8"] * 1e-8 * (row["sigma_mod"] * 100.0) * row["T_RT_mod"]
    elif pd.notna(row["kL_rep_mod"]):
        km = row["kL_rep_mod"]
    return kc, km


def build_table1_from_csv() -> str:
    specs = [
        ("HDR", "**Stoichiometry & Defect Chemistry**"),
        ("REF_ZM", "Jiang et al. (2005) [8]", r"Commercial $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$", "ZM",
         r"$\parallel$ growth (Ref.)", r"$\sim 1.00$", r"$1.00$ ($300\;\mathrm{K}$)", r"$0.75$ ($300\text{–}500\;\mathrm{K}$)",
         r"$\sim 0.85$", r"Industrial baseline; flexural $<40\;\mathrm{MPa}$ [9]"),
        (53,  "D. Liu et al. (2022) [53]",   r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{3.3}$ (excess Te)", "PBM–SPS", "", "", "", "Te self-compensation & defect control"),
        (63,  "Qu et al. (2024) [63]",       r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 0.15\;\mathrm{wt}\%\;\mathrm{AgSbTe}_2$", "Melt–SPS", "", "", "", "Bipolar suppression & point-defect scattering"),
        (62,  "Lee et al. (2022) [62]",      r"$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 0.05\;\mathrm{wt}\%\;\mathrm{Cu}$", "WA–SPS", "", r"$^{\text{a}}$", "", r"Q-IV at RT; $+125\;\mathrm{K}$ peak shift"),
        (64,  "Shi et al. (2021) [64]",      r"$\mathrm{Bi}_{0.48}\mathrm{Sb}_{1.52}\mathrm{Te}_3 + 0.3\;\mathrm{wt}\%\;\mathrm{AgBiSe}_2$", "Melt–SPS", "", "", "", r"$\mu_{\mathrm{W}}$ rises $407 \to 443$ despite RT $zT$ dip"),
        (126, "Thoravat et al. (2026) [126]", r"$(\mathrm{BST})_{0.995}(\mathrm{NaCl})_{0.005}$ (dicing-free)", "BM–SPS", "", "", "", r"Wiley OA; 31-pair dicing-free TEG $3.4\%$"),

        ("HDR", "**Nanostructuring, Twins & Dislocations**"),
        (11,  "Poudel et al. (2008) [11]",   r"Nanocrystalline $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$", "BM–HP", "", "", "", "Landmark BM–HP vs. commercial ingot"),
        (38,  "Deng et al. (2018) [38]",     r"$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 25\;\mathrm{wt}\%$ Te (LPS)", "MS–LPS", "", "", "", r"Strict co-dir. replication of Ref. [16]"),
        (16,  "S. I. Kim et al. (2015) [16]", r"$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 25\;\mathrm{wt}\%$ Te (LPS)", "MS–LPS", r"$^{\text{b}}$", "", "", r"Dense GB dislocations; $\Delta T_{\max}=81\;\mathrm{K}$ ($300\;\mathrm{K}$)"),
        (24,  "Deng et al. (2018) [24]",     r"$\mathrm{Bi}_{0.46}\mathrm{Sb}_{1.54}\mathrm{Te}_3 + 1.5\;\mathrm{at.}\%\;\mathrm{ZnTe}$", "MS–SPS", r"$^{\text{c}}$", "", "", r"Co-dir. dislocation study; 71-pair TEG $5.0\%$"),
        (57,  "H. Qin et al. (2022) [57]",   r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{2.97}$ (QL nanotwins)", "LPS–HD", "", r"$^{\text{d}}$", "", r"Q-III at RT; high-$T$ peak ($473\;\mathrm{K}$) & strength"),

        ("HDR", "**Multiscale Nanocomposites & Interfaces**"),
        (68,  "Shin et al. (2018) [68]",     r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 8\;\mathrm{mol}\%\;\mathrm{FeTe}_2$", "BM–SPS", "", "", "", r"**Lorenz-robust** ($\le -15\%$ across full $f$ band)"),
        (22,  "C. Li et al. (2020) [22]",    r"$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 0.15\;\mathrm{wt}\%\;\mathrm{Fe}_3\mathrm{O}_4$", "BM–SPS", "", "", "", r"**RT & Lorenz exemplar** ($+34\%$ RT gain over $1.02$ ctrl)"),
        (88,  "Tong et al. (2022) [88]",     r"$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 0.08\;\mathrm{wt}\%\;\mathrm{Cu}_8\mathrm{GeSe}_6$", "Melt–SPS", "", "", "", r"17-pair module $\eta = 5.3\%$ ($\Delta T = 250\;\mathrm{K}$)"),
        (25,  "Jin et al. (2024) [25]",      r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 0.5\;\mathrm{mol}\%\;\mathrm{CsPbI}_3$", "BM–SPS", "", "", "", r"2-pair hybrid TEG $7.3\%$; cooling $64\text{–}81\;\mathrm{K}$"),
        (26,  "W. Zhao et al. (2024) [26]",  r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 0.1\;\mathrm{mol}\%$ PW POM", "BM–SPS", "", "", "", r"**Lorenz-robust**; 2-pair module $\eta = 6.0\%$"),
        (84,  "Tan et al. (2024) [84]",      r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 1\;\mathrm{mol}\%\;\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$", "Melt–SPS", "", "", "", r"Single-leg $\eta = 5.4\%$ ($\Delta T = 164\;\mathrm{K}$)"),
        (92,  "Park et al. (2026) [92]",     r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 0.01\;\mathrm{vol}\%\;\mathrm{SiO}_2$", "BM–SPS", "", "", "", r"**Lorenz-robust** ($-39\%$ even at $f = 0.70$; mesoporous)"),
        (130, "Başar Boz et al. (2026) [130]", r"$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 0.55\;\mathrm{wt}\%\;\mathrm{Si}$", "BM–SPS", "", "", r"$^{\text{e}}$", r"Elsevier OA; $7.6\%$ $\eta$ is calculated (excl. device dataset)"),

        ("HDR", "**Scalable Texturing & Rapid Consolidation**"),
        (29,  "Zheng et al. (2017) [29]",    r"TIFS–PAS $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$", "TIFS–PAS", "", "", "", r"$20\;\mathrm{min}$ flash cycle; 71-pair TEG $5.2\%$"),
        (33,  "Qiu et al. (2019) [33]",      r"SLM 3D-printed annealed BST", "SLM", r"$^{\text{f}}$", "", "", r"Chip-free $0.2\;\mathrm{mm}$ dicing; 127-pair TEG $4.0\%$"),
        (10,  "Zhuang et al. (2024) [10]",   r"A-HF + $\mathrm{SiC}$ + excess Te BST", "A-HF", "", "", "", r"Flexural $\sim 140\;\mathrm{MPa}$; $\Delta T_{\max}=89.3\;\mathrm{K}$ ($348\;\mathrm{K}$)"),
        (31,  "Zhou et al. (2025) [31]",     r"Super-gravity remelted BST", "SG–RM", r"$^{\text{g}}$", "", "", r"127-pair TEG $6.4\%$; ultra-low $\kappa_{\mathrm{lat}}$ needs repl."),
    ]

    lines = [
        "| Study (Year) | Composition & Modification | Process | Axis & Tier | $zT_{\\mathrm{RT}}$ (ctrl $\\to$ mod) | $zT_{\\max}$ (ctrl $\\to$ mod, $T_{\\max}$) | $zT_{\\mathrm{avg}}$ (Window) | $\\kappa_{\\mathrm{res,RT}}$ ($\\mathrm{W\\,m}^{-1}\\mathrm{K}^{-1}$) | Metrological Provenance & Remarks |",
        "| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |",
    ]
    for item in specs:
        if item[0] == "HDR":
            lines.append(f"| {item[1]} | | | | | | | | |")
            continue
        if item[0] == "REF_ZM":
            _, au, comp, proc, ax_t, zrt, zmx, zavg, kr, rem = item
            lines.append(f"| {au} | {comp} | {proc} | {ax_t} | {zrt} | {zmx} | {zavg} | {kr} | {rem} |")
            continue
        rnum, au, comp, proc, t_sup, za_sup, kr_sup, rem = item
        row = get_bulk_row(rnum)
        tier_str = f"{fmt_dir(row['mod_elec_dir'])}, **Tier {int(row['tier_num'])}**{t_sup}"
        if rnum == 31:
            tier_str = r"$\parallel$ SG field, **Tier 2**" + t_sup
        if pd.notna(row["zT_RT_ctrl"]) and pd.notna(row["zT_RT_mod"]):
            zrt = f"${row['zT_RT_ctrl']:.2f} \\to {row['zT_RT_mod']:.2f}$"
        elif pd.notna(row["zT_RT_ctrl"]):
            zrt = f"${row['zT_RT_ctrl']:.2f} \\to$ —"
        else:
            zrt = "—"
        tmax_s = f"{int(round(row['T_max_mod']))}\\;\\mathrm{{K}}" if pd.notna(row["T_max_mod"]) else ""
        if pd.notna(row["zT_max_ctrl"]) and pd.notna(row["zT_max_mod"]):
            zmx = f"${row['zT_max_ctrl']:.2f} \\to {row['zT_max_mod']:.2f}$ (${tmax_s}$)"
        elif pd.notna(row["zT_max_mod"]):
            zmx = f"${row['zT_max_mod']:.2f}$ (${tmax_s}$)"
        else:
            zmx = "—"
        if pd.notna(row["zT_avg_mod"]):
            win = str(row["zT_avg_range"]).replace("-", r"\text{–}") if pd.notna(row["zT_avg_range"]) else ""
            sup_in = za_sup.strip("$") if za_sup else ""
            zavg = f"${row['zT_avg_mod']:.2f}{sup_in}$" + (f" (${win}\\;\\mathrm{{K}}$)" if win else "")
        else:
            zavg = "—"
        kc, km = spb_kres(row)
        if rnum == 130:
            kr = f"$0.81 \\to 0.78${kr_sup}"
        elif kc is not None and km is not None:
            kr = f"${kc:.2f} \\to {km:.2f}${kr_sup}"
        elif km is not None:
            kr = f"${km:.2f}${kr_sup}"
        else:
            kr = "—"
        lines.append(f"| {au} | {comp} | {proc} | {tier_str} | {zrt} | {zmx} | {zavg} | {kr} | {rem} |")
    return "\n".join(lines)


def build_table3_from_csv() -> str:
    """Build Table 3 with COUPLED ZT_couple and true device efficiency retention R_eta,couple (+ sensitivity bounds)."""
    g4_by_id = {r["id"]: r for _, r in df_g4c.iterrows()}

    def g4_row(did: str, study_ref: str, arch_leg: str, barrier: str, rc: str, g5_note: str):
        r = g4_by_id[did]
        if r["n_pairs"] == 0.5:
            zt_col = f"${r['zT_avg_p']:.2f}$ (p-only)"
            ret_col = f"${r['ret_couple_mid']:.1f}$"
        elif abs(r["ret_couple_hi"] - r["ret_couple_lo"]) < 0.2:
            zt_col = f"${r['zT_avg_p']:.2f} / {r['zT_avg_n_mid']:.2f}$ (${r['ZT_couple_mid']:.2f}$)"
            ret_col = f"${r['ret_couple_mid']:.1f}$"
        else:
            zt_col = f"${r['zT_avg_p']:.2f} / {r['zT_avg_n_mid']:.2f}^{{\\dagger}}$ (${r['ZT_couple_mid']:.2f}$)"
            ret_col = f"${r['ret_couple_mid']:.1f}$ (${r['ret_couple_lo']:.0f}\\text{{–}}{r['ret_couple_hi']:.0f}$)"
        return (
            f"| {study_ref} | {arch_leg} | {barrier} | {zt_col} | "
            f"${int(r['T_c'])} / {int(r['T_h'])}$ | ${r['eta_meas']:.1f}$ | {ret_col} | {rc} | {g5_note} |"
        )

    rows = [
        "| Study (Year) | Architecture & Leg Pairing (p / n) | Barrier / Interface | $zT_{\\mathrm{avg,p/n}}$ ($ZT_{\\mathrm{couple}}$) | $T_{\\mathrm{c}} / T_{\\mathrm{h}}$ (K) | $\\eta_{\\mathrm{meas}}$ (%) | $\\mathcal{R}_{\\eta,\\mathrm{couple}}$ (%) | $\\rho_c$ ($\\mu\\Omega\\cdot\\mathrm{cm}^2$) | Device Provenance & Aging Verification |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |",
        g4_row("D01", "Tan et al. (2024) [84]", r"Single-leg ($\mathrm{BST}+\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$)", "Ni / Cu", "—", "Same bar verified post-ZEM-3"),
        g4_row("D02", "Chen et al. (2026) [124]", r"Single-leg ($\mathrm{BST}+0.5\;\mathrm{wt}\%\;\mathrm{SnSe}$)", "Cu / Ni", "—", r"FEM $6.78\%$ vs. measured $6.47\%$ ($\Delta T=200\;\mathrm{K}$)"),
        g4_row("D05", "Nozariasbmarz (2020) [52]", r"1-pair unicouple (Type II BST / BTS)", "Ni", "—", r"Verbatim n-leg $0.84$; $2.1\;\mathrm{W\,cm}^{-2}$"),
        g4_row("D03", "Xin et al. (2026) [122]", r"1-pair unicouple ($\mathrm{BST}+\mathrm{PbTiO}_3$ / BTS)", "Ni / Cu", "—", r"$13.5\;\mathrm{mm}$ legs; $P_{\max} = 13.1\;\mathrm{mW}$"),
        g4_row("D06", "Jin et al. (2024) [25]", r"2-pair hybrid ($\mathrm{BST}+\mathrm{CsPbI}_3$ / $\mathrm{Mg}_3(\mathrm{Sb,Bi})_2$)", "Ni / Fe", "—", r"Hybrid n-$\mathrm{Mg}_3$ band $[1.0, 1.2]$; cooling $64\text{–}81\;\mathrm{K}$"),
        g4_row("D11", "Li et al. (2026) [123]", r"7-pair module ($\mathrm{BST\text{-}Se}+\mathrm{ZnSb}$ / BTS)", "Ni", "—", r"Multifunctional TEG + $70\;\mathrm{K}$ cooling"),
        g4_row("D15", "Zheng et al. (2017) [29]", r"71-pair module (TIFS BST / TIFS BTS)", "Ni", "—", r"vs. ZM ctrl $3.65\%$ ($\mathcal{R}_{\eta,\mathrm{couple}}=49.1\%$, $+8.6\;\mathrm{pp}$)"),
        g4_row("D17", "Deng et al. (2018) [24]", r"71-pair module ($\mathrm{MS\text{-}BST}+\mathrm{ZnTe}$ / ZM BTS)", "Ni", "—", r"vs. ZM ctrl $3.6\%$ ($\mathcal{R}_{\eta,\mathrm{couple}}=47.6\%$, $+5.1\;\mathrm{pp}$)"),
        g4_row("D19", "Qiu et al. (2019) [33]", r"127-pair module (SLM BST / ZM BTS)", "Ni", "—", r"vs. ZM ctrl $4.0\%$ ($\mathcal{R}_{\eta,\mathrm{couple}}=69.2\%$, $-2.1\;\mathrm{pp}$)"),
        g4_row("D21", "Zhou et al. (2025) [31]", r"127-pair module (SG-RM BST / ZM n-BT)", "Ni", "—", r"vs. ZM ctrl $4.2\%$ ($\mathcal{R}_{\eta,\mathrm{couple}}=65.2\%$, $+5.0\;\mathrm{pp}$)"),
        r"| Sun et al. (2023) [143] | 7-pair module (p-BST / n-BTS) | Loose $\mathrm{Ti}/\mathrm{TiTe}_2$ | — | $300 / 523$ | $6.2$ | — | $<2$ | Isothermal $45\;\mathrm{d}$ @ $523\;\mathrm{K}$ ($\rho_c < 5$); $360\;\mathrm{h}+30$ shocks |",
        r"| M. Liu et al. (2024) [106] | Single-leg ($\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$) | Ti / Ni | — | $298 / 506$ | $6.2$ | — | $<10$ | Cyclic electrical test: $1{,}860$ runs / $10\;\mathrm{d}$ |",
        r"| Miao et al. (2025) [110] | Multi-pair (p-BST / n-BTS) | $\mathrm{Ni}_2\mathrm{SbTe}_2$ (p) / $\mathrm{NiTe}_2$ (n) | — | $296 / 523$ | $7.1$ | — | $<5$ | Isothermal service: stable $200\;\mathrm{h}$ @ $523\;\mathrm{K}$ |",
        r"| Yang et al. (2026) [146] | 2-pair NTE-matched ($\mathrm{BST}$ / $\mathrm{Mg}_3(\mathrm{Sb,Bi})_2$) | CTE-matched NTE | — | $300 / 650$ | $8.4$ | — | $<10$ | Thermal cycling: $71\%$ stress drop; $1{,}000\;\mathrm{h}$ zero drift |",
        r"| Cao et al. (2025) [54] | Commercial ZM ($3\;\mathrm{wt}\%$ excess Te) | Electroplated Ni | — | $300 / 523$ | — | — | Rises | Isothermal $1{,}000\;\mathrm{h}$ @ $523\;\mathrm{K}$: $-8\%\text{–}12\%$ $zT$, $+11\%$ $R_{\mathrm{in}}$ |",
        r"| Chen et al. (2026) [111] | Interface study (**n-type $\mathrm{Bi}_2\mathrm{Te}_3$**) | $\mathrm{Ni}_2\mathrm{P}$ | — | $523\;\mathrm{K}$ aging | — | — | $<5$ | Ultra-low IMC growth; **p-BST transfer pending** |",
    ]
    return "\n".join(rows)


def build_manuscript() -> str:
    t1_md = build_table1_from_csv()
    t3_md = build_table3_from_csv()

    body = r"""# From Peak $zT$ to Service-Ready Modules: Evaluating Gain Retention Across the Engineering Chain of p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ Bulk Thermoelectrics

## Abstract

p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ (BST) remains the only solid-state thermoelectric material deployed at industrial scale for near-room-temperature Peltier cooling and low-grade waste-heat harvesting. Over the past two decades, nanostructuring, defect chemistry, dislocation engineering, and non-equilibrium consolidation have elevated laboratory peak figures of merit ($zT_{\max}$) from commercial zone-melted (ZM) baselines ($\approx 1.0$) to $1.4\text{–}1.97$. Yet commercial modules continue to rely predominantly on ZM ingots, exposing a persistent gap between laboratory material records and service-ready devices. To diagnose where performance gains are preserved or attenuated along **the lab-to-device translation pathway**, this review combines quantitative database evaluation of measurement fidelity, thermal-conductivity attribution, and coupled device efficiency with structured engineering benchmarking of scalable manufacturing and interfacial service reliability. Our dual-ring evidence base integrates 219 Crossref-verified outer-ring publications with an inner bulk database of 80 paired studies (a 53-study full-curve digitized core used for transport and Lorenz recomputation plus 27 open-access full-text-verified expansion studies) and 22 single-stage power-generation demonstrations. Evaluating performance across these five translation stages yields four core findings. For **measurement fidelity and RT/peak benchmarking**, within the strict axis-matched single-factor core ($n = 16$, $295\text{–}305\;\mathrm{K}$), own-peak gains average $+23.1\%$ (95% CI: $+10.6\%$ to $+30.3\%$), whereas matched room-temperature gains drop to $+11.8\%$ with a confidence interval spanning zero ($-6.0\%$ to $+22.6\%$; paired $t$-test $p = 0.105$, Wilcoxon $p = 0.0386$; paired peak-to-RT ratio gap $+10.1\%$, Wilcoxon $p = 0.0092$), largely driven by upward peak-temperature shifting ($\Delta T_{\max}$ vs. gap, Spearman $\rho = 0.872$). For **thermal attribution and Lorenz sensitivity**, 4/10 strict Tier 1 studies claiming $\ge 15\%$ residual thermal conductivity ($\kappa_{\mathrm{res}}$) reduction retain that threshold across the inelastic Lorenz scaling window $f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$ (3/10 under unconstrained asymmetric bands). For **scalable manufacturing and mechanical robustness**, anisotropic hot forging and flash sintering elevate flexural strength from $<40\;\mathrm{MPa}$ (ZM) to $85\text{–}140\;\mathrm{MPa}$, while laser powder-bed fusion (SLM) delivers $\sim 91\;\mathrm{MPa}$ compressive strength ($45\text{–}65\;\mathrm{MPa}$ flexural) and chip-free $0.2\;\mathrm{mm}$ micro-leg dicing; however, batch-to-batch uniformity remains sparsely reported. For **material-to-device efficiency translation and interfacial reliability**, evaluating efficiency against the true p–n couple ceiling $\eta_{\mathrm{theo}}(ZT_{\mathrm{couple}})$ (with $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ sensitivity bounds where commercial n-leg values are unstated) reveals that p–n unicouples retain a median **85.4%** ($n = 3$; single-leg prototypes: $67.0\%\text{–}67.9\%$, $n = 2$), whereas multi-pair modules drop to **65.2%** ($n = 17$, Mann–Whitney $p = 0.0070$ vs. unicouples) and full-scale $17\text{–}127$ pair modules fall to **57.1%** (sensitivity $55.1\%\text{–}59.3\%$, $p = 0.0070$ across all bounds). Encouragingly, in 3/4 same-paper commercial module upgrades, true coupled retention actually rises ($+5.0\text{–}8.6\;\mathrm{pp}$), confirming that partner n-leg ceilings—rather than failure of modified p-BST—cap apparent p-leg utilization. Replacing electroplated Ni with $\mathrm{Ti}/\mathrm{TiTe}_2$, $\mathrm{Ni}_2\mathrm{SbTe}_2$, or CTE-matched interfaces ($\rho_c < 10\;\mu\Omega\cdot\mathrm{cm}^2$) stabilizes aging and cycling over $200\text{–}1{,}000\;\mathrm{h}$. We conclude with constructive characterization and reporting standards and a **dual-track engineering roadmap** decoupling near-room-temperature Peltier cooling ($250\text{–}320\;\mathrm{K}$) from mid-to-low-temperature power generation ($300\text{–}523\;\mathrm{K}$).

**Keywords:** p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$; thermoelectric figure of merit; lab-to-device translation; measurement fidelity; Lorenz number sensitivity; scalable manufacturing; coupled module efficiency retention; diffusion barriers

---

## 1. Introduction

Solid-state thermoelectric (TE) technology directly interconverts thermal gradients and electrical power without moving parts, refrigerants, or acoustic vibration, underpinning precision thermal management in optical transceivers, infrared detectors, polymerase chain reaction cyclers, and autonomous sensor power supplies [1–5, 151–154]. More than seven decades after Goldsmid and Douglas demonstrated thermoelectric refrigeration with $\mathrm{Bi}_2\mathrm{Te}_3$ [151], p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ (BST) alloys ($x \approx 0.4\text{–}0.5$) remain the sole p-type semiconductor manufactured at commercial volume for $200\text{–}500\;\mathrm{K}$ operation [2, 159, 176]. Even as alternative low-temperature candidates—most notably n-type $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ [6, 7, 144, 202, 203] and tellurium-free chalcogenides [213, 214]—advance rapidly, state-of-the-art room-temperature coolers and low-grade heat harvesters almost universally pair those n-type legs with p-type BST [6, 25, 96, 146].

Since Poudel et al. [11] and Ma et al. [12] demonstrated that ball-milled, hot-pressed nanocrystalline BST could push the dimensionless figure of merit $zT = S^2 \sigma T / \kappa_{\mathrm{tot}}$ to $\approx 1.4$ near $373\;\mathrm{K}$—a roughly $40\%$ advance over commercial zone-melted (ZM) ingots ($zT \approx 0.95\text{–}1.05$) [8, 9]—research on p-type BST has expanded explosively. Successive breakthroughs in melt spinning [163–167], point-defect engineering [41, 42, 170–172], liquid-phase sintering with dense grain-boundary dislocation arrays ($zT_{\max} \approx 1.86$) [16], deep-level and aliovalent doping [18–20], multiscale nanocomposites [25–28, 75, 84, 122–125], hot deformation and forging [10, 15, 77, 78, 83], and super-gravity remelting ($zT_{\max} \approx 1.97$) [31] have pushed reported laboratory peaks to nearly double the industrial benchmark. Nevertheless, a sobering engineering reality persists: commercial Peltier coolers and thermoelectric generators (TEGs) still predominantly fabricate legs from directionally solidified ZM or hot-extruded ingots with room-temperature $zT \approx 1.0$ [2, 13, 14, 54, 181, 183].

Several excellent reviews and benchmarking studies published between 2018 and 2025 have surveyed the band structure, defect chemistry, nanostructuring mechanisms, reference compositions, and synthesis routes of $\mathrm{Bi}_2\mathrm{Te}_3$-based alloys [2–5, 75, 115, 176–183]. In particular, Kumari et al. [115] recently benchmarked reference compositions and hot-pressing versus spark-plasma-sintering anisotropy for low-temperature bismuth telluride power generation. As summarized in Box 1, however, existing reviews are organized primarily by material-modification mechanism or reference-composition screening and do not jointly evaluate how laboratory gains survive axis-matched RT/peak separation, inelastic Lorenz modeling uncertainty, scalable dicing mechanics, coupled p–n multi-pair device integration, and thermal-cycling service.

| Review / Benchmark (Year) | Primary Scope | Quantitative Paired Synthesis | Anisotropy & RT/Peak Separation | Inelastic Lorenz Sensitivity | Scale-Up & Mechanics Benchmark | Coupled Device Efficiency & Service |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Hong et al. (2018) [180] | $\mathrm{Bi}_2\mathrm{Te}_3$ fundamentals & nanostructures | Qualitative survey | Discussed qualitatively | Not assessed | Brief mention | Qualitative module summary |
| Witting et al. (2019, 2020) [176, 177] | Transport physics & SPB modeling (p- & n-type) | Literature transport dataset | Anisotropy physics noted | SPB $L(S)$ discussed | Not covered | Not covered |
| Pei et al. (2020) [2] | Applied $\mathrm{Bi}_2\mathrm{Te}_3$ materials & devices | Tabulated headline $zT$ | Discussed qualitatively | Not assessed | Mechanics & ZM vs. PM reviewed | Module efficiency & cooling highlights |
| Shi et al. (2022) [178] | Near-RT p-type $\mathrm{Bi}_2\mathrm{Te}_3$ mechanisms | Tabulated headline $zT$ | RT vs. peak noted qualitatively | Not assessed | Brief processing survey | Cooling & TEG overview |
| Zhuang et al. (2025) [75] | Nanocomposite strategies in $\mathrm{Bi}_2\mathrm{Te}_3$ | Tabulated composite $zT$ | Discussed qualitatively | Not assessed | Composite mechanics noted | Brief cooling/TEG examples |
| Wong et al. (2025) [179] | $\mathrm{Bi}_2\mathrm{Te}_3$ TEG synthesis & applications | Qualitative survey | Not assessed | Not assessed | Manufacturing overview | Qualitative TEG summary |
| Kumari et al. (2025) [115] | Reference $\mathrm{Bi}_2\mathrm{Te}_3$ compositions for low-$T$ TEG | Reference alloy screening (HP vs. SPS) | Directional HP/SPS benchmarking | Not assessed | Sintering route comparison | Not covered |
| **This Review (2026)** | **p-type BST from lab $zT$ to service modules** | **53 full-curve + 27 OA bulk & 22 device pairs (219 refs)** | **Tier 1–4; same-cohort RT vs. peak CI & $p$-values** | **Full $f \in [0.70, 1.00]$ common, asym. & MC bounds** | **Structured route $\times$ strength $\times$ dicing matrix** | **Coupled $\mathcal{R}_{\eta,\mathrm{couple}}$ (unicouple vs. multi-pair) & aging matrix** |

To bridge this gap constructively, the present review reframes the literature of p-type BST around a single unifying scientific question: **how much of a laboratory peak $zT$ gain is retained as a material moves along the five engineering stages separating a millimeter-scale pellet from a reliable thermoelectric module?** We structure this **lab-to-device translation pathway** into six consecutive stages (Fig. 1a):

- **Reported Peak $zT_{\max}$:** Headline $zT_{\max}$ and its peak temperature $T_{\max}$ reported in the primary literature.
- **Measurement Fidelity & RT/Peak Benchmarking (Quantitative):** Axis-matched (co-directional) electrical and thermal transport verification, separating matched room-temperature ($295\text{–}305\;\mathrm{K}$) gains from gains amplified by upward peak-temperature shifts ($T_{\max} > 350\;\mathrm{K}$) or cross-axis pairing.
- **Thermal Attribution & Lorenz Sensitivity (Quantitative):** Robustness of claimed reductions in residual (lattice + bipolar) thermal conductivity ($\kappa_{\mathrm{res}} = \kappa_{\mathrm{tot}} - L\sigma T$) against realistic inelastic scattering reductions in the Lorenz number ($f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$).
- **Scalable Manufacturing & Mechanical Robustness (Structured Benchmark):** Translation from laboratory pellets to centimeter-scale billets with micro-leg dicing resilience, flexural/compressive strength, spatial uniformity, and batch-to-batch repeatability.
- **Material-to-Device Efficiency Translation (Quantitative Coupled Analysis):** Conversion of coupled p–n average figure of merit ($ZT_{\mathrm{couple}}$) into measured single-stage power-generation efficiency ($\mathcal{R}_{\eta,\mathrm{couple}} = \eta_{\mathrm{meas}}/\eta_{\mathrm{theo}}(ZT_{\mathrm{couple}})$) and single-stage Peltier cooling ($\Delta T_{\max}$ at specified hot-side $T_{\mathrm{h}}$), strictly separating single-leg, p–n unicouple, and multi-pair modules.
- **Interfacial Stability & Service Reliability (Structured Benchmark):** Long-term interfacial stability, specific contact resistivity ($\rho_c < 10\;\mu\Omega\cdot\mathrm{cm}^2$), and performance retention evaluated strictly by test protocol (isothermal aging, cyclic electrical measurement, thermal cycling, and thermal shock).

Rather than relegating metrological evaluation to an isolated critique, we embed each stage directly inside its corresponding technical section—linking defect chemistry and carrier optimization to axis-matched RT/peak fidelity (Section 3), multiscale phonon scattering to inelastic Lorenz sensitivity (Section 4), industrial consolidation and additive manufacturing to scalable mechanics (Section 5), and coupled device efficiency, interface metallurgy, n-type pairing, and tellurium supply to module translation and service reliability (Section 6)—before synthesizing actionable reporting standards and a dual-track engineering roadmap (Section 7). Figure 1b maps the 2008–2026 evolution of our 80 verified bulk paired studies stratified by Evidence Tier, while Figure 1c documents the expanded publisher coverage.

![Fig. 1](figures_v4_en/Fig1_Lab_to_Device_Pathway_and_Evolution_v4.pdf)

*Fig. 1. The lab-to-device translation pathway and evidence landscape for p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ bulk thermoelectrics. (a) Minimalist horizontal overview summarizing quantitative evaluations of measurement fidelity, thermal attribution, and coupled module translation alongside structured engineering benchmarks for scalable mechanics and service reliability. (b) Chronological distribution (2008–2026) of modified peak $zT_{\max}$ across 80 verified paired bulk studies stratified by Evidence Tiers 1–4, highlighting historical milestones (Poudel 2008 [11], S. I. Kim 2015 [16], Deng 2018 [24], C. Li 2020 [22], and Zhou 2025 [31]; asterisk denotes super-gravity field axis and ultra-low $\kappa_{\mathrm{lat}}$). (c) Publisher distribution comparing the 53-study full-curve digitized core cohort against the expanded 80-study verified bulk cohort (27 additions drawn largely from open-access full texts, increasing Wiley $3 \to 11$ and Elsevier $1 \to 4$).*

---

## 2. Physical Fundamentals and Quantitative Evaluation Framework

### 2.1 Layered Crystal Structure, Anisotropy, and Intrinsic Point-Defect Chemistry

p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ crystallizes in the trigonal/rhombohedral layered tetradymite structure (space group $R\bar{3}m$, $D_{3d}^5$, featuring three-fold rotoinversion symmetry) composed of covalently and ionically bonded quintuple-layer (QL) slabs stacked along the hexagonal $c$-axis in the sequence $-\mathrm{Te}^{(1)}\text{–}(\mathrm{Bi/Sb})\text{–}\mathrm{Te}^{(2)}\text{–}(\mathrm{Bi/Sb})\text{–}\mathrm{Te}^{(1)}-$ [2, 176, 184]. Adjacent QLs interact only through weak van der Waals (vdW) $\mathrm{Te}^{(1)}\text{–}\mathrm{Te}^{(1)}$ forces across a spacing of $\approx 0.26\;\mathrm{nm}$. This structural motif governs nearly every trade-off from laboratory material optimization to module engineering: strong covalent bonding within the $ab$ basal plane yields high in-plane hole mobility ($\mu_{ab}/\mu_c \approx 2\text{–}4$) and superior in-plane power factor, whereas weak inter-QL bonding causes easy basal cleavage (limiting ZM flexural strength to $<40\;\mathrm{MPa}$ [9, 99]) and pronounced thermal anisotropy ($\kappa_{\mathrm{lat},ab}/\kappa_{\mathrm{lat},c} \approx 2\text{–}3$) [176, 185]. Consequently, measuring electrical transport along the high-mobility $ab$ plane while measuring thermal diffusivity along the low-$\kappa$ $c$-axis can artificially inflate apparent $zT$ by $25\%\text{–}60\%$ in textured polycrystals [35, 36, 134].

Equally fundamental is the narrow electronegativity and atomic-radius difference between Sb ($2.05$, $1.45\;\text{\AA}$) and Te ($2.10$, $1.40\;\text{\AA}$), which makes negatively charged antisite defects $\mathrm{Sb}_{\mathrm{Te}}'$ (and to a lesser extent $\mathrm{Bi}_{\mathrm{Te}}'$) the lowest-formation-energy intrinsic point defects in Sb-rich solid solutions [170–174, 188–190]. Each $\mathrm{Sb}_{\mathrm{Te}}'$ contributes one hole ($h^\bullet$), conferring intrinsic p-type conductivity with typical room-temperature hole concentrations $p_{\mathrm{H}} \approx 1\text{–}4 \times 10^{19}\;\mathrm{cm}^{-3}$ near $x = 0.4\text{–}0.5$. Conversely, positively charged tellurium vacancies ($\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$) act as double donors. During mechanical deformation (crushing, ball milling, hot extrusion), non-basal dislocations and excess cation vacancies interact with native antisite defects via the mass-, site-, and charge-balanced Kröger–Vink donor-like reaction [170, 172]:

$$\mathrm{V}_{\mathrm{Bi/Sb}}''' + (\mathrm{Bi/Sb})_{\mathrm{Te}}' \longrightarrow (\mathrm{Bi/Sb})_{\mathrm{Bi/Sb}}^{\times} + \mathrm{V}_{\mathrm{Te}}^{\bullet\bullet} + 6e'$$

(where net charge $-4$ is conserved on both sides alongside 1:1 cation/anion site balance). Complementary recent work by Liu et al. [201] further demonstrated that oxygen adsorption during air exposure of crushed powders forms secondary $\mathrm{Bi}_2\mathrm{TeO}_5$ upon sintering, shifting local chemical equilibria from acceptor-like antisites toward donor-like $\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$ unless powder handling is strictly oxygen-controlled. First-principles density functional theory (DFT) calculations incorporating spin-orbit coupling (SOC) have established both the narrow indirect bandgap ($E_g \approx 0.13\text{–}0.20\;\mathrm{eV}$ at $300\;\mathrm{K}$, widening with Sb content) and the band-inversion topological character of tetradymite chalcogenides [184, 185, 187, 191]. Remarkably, recent high-resolution DFT and angle-resolved photoemission spectroscopy (ARPES) studies of $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ revealed that the classical six-ellipsoid valence-band picture actually fragments into **18-fold overlapped feathery Fermi pockets** near the band edge [186], rationalizing the exceptionally high density-of-states effective mass ($m_d^* \approx 0.9\text{–}1.4\,m_0$) that enables BST to achieve $zT > 1$ near room temperature.

### 2.2 Multi-Valley Transport, Weighted Mobility, and Inelastic Lorenz Bounds

The dimensionless figure of merit at absolute temperature $T$ is governed by the interplay of Seebeck coefficient $S$, electrical conductivity $\sigma$, and total thermal conductivity $\kappa_{\mathrm{tot}}$:

$$zT = \frac{S^2 \sigma T}{\kappa_{\mathrm{tot}}} = \frac{S^2 \sigma T}{\kappa_{\mathrm{e}} + \kappa_{\mathrm{lat}} + \kappa_{\mathrm{bip}}}$$

where $\kappa_{\mathrm{e}} = L \sigma T$ is the electronic thermal conductivity, $\kappa_{\mathrm{lat}}$ is the lattice phonon contribution, and $\kappa_{\mathrm{bip}}$ is the ambipolar diffusion term arising from thermally excited electron–hole pairs across the narrow bandgap above $\approx 330\text{–}380\;\mathrm{K}$. Because $S$ and $\sigma$ vary inversely with carrier concentration, evaluating whether a modification genuinely improves intrinsic electronic transport requires a carrier-concentration-independent metric. Following Snyder et al. [45], the weighted mobility $\mu_{\mathrm{W}}$—proportional to $\mu_0 (m_d^*/m_e)^{3/2}$—is computed directly from measured $(S, \sigma)$ at temperature $T$:

$$\mu_{\mathrm{W}} = \frac{3 h^3 \sigma}{8 \pi e (2 m_e k_{\mathrm{B}} T)^{3/2}} \left[ \frac{\exp\!\left(\frac{|S|}{k_{\mathrm{B}}/e} - 2\right)}{1 + \exp\!\left(-5\left(\frac{|S|}{k_{\mathrm{B}}/e} - 1\right)\right)} + \frac{\frac{3}{\pi^2}\frac{|S|}{k_{\mathrm{B}}/e}}{1 + \exp\!\left(5\left(\frac{|S|}{k_{\mathrm{B}}/e} - 1\right)\right)} \right]$$

where $h$ is Planck's constant, $e$ is the elementary charge, $m_e$ is the free-electron mass, and $k_{\mathrm{B}}$ is the Boltzmann constant. In parallel, to avoid conflating $\kappa_{\mathrm{lat}}$ and $\kappa_{\mathrm{bip}}$ when bipolar onset is not independently resolved, we define the **residual thermal conductivity**:

$$\kappa_{\mathrm{res}} = \kappa_{\mathrm{tot}} - L(T)\,\sigma T = \kappa_{\mathrm{lat}} + \kappa_{\mathrm{bip}}$$

A central physical subtlety in thermal-conductivity attribution concerns the choice of Lorenz number $L(T)$. Most BST papers estimate $L$ via either exact single-parabolic-band (SPB) Fermi–Dirac integration assuming elastic acoustic-phonon scattering ($r = -1/2$) [176] or the Kim empirical approximation $L_{\mathrm{Kim}} = 1.5 + \exp(-|S|/116)$ (in $10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$, with $|S|$ in $\mu\mathrm{V\,K}^{-1}$) [47]. While $L_{\mathrm{Kim}}$ approximates $L_{\mathrm{SPB}}$ within $\approx 3\%\text{–}5\%$ for single-band elastic transport, direct high-field magneto-thermal measurements by Candolfi et al. [39] on polycrystalline **$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$**—comparing a conventionally sintered powder-metallurgy/SPS reference sample (Ref) and a melt-spun/SPS sample (MS)—demonstrated that inelastic carrier scattering (polar optical phonons and electron–electron interactions) can depress the true Lorenz number by up to $20\%\text{–}30\%$ below the elastic SPB value ($f = L/L_{\mathrm{SPB}} \approx 0.70\text{–}0.80$). When $\kappa_{\mathrm{e}}$ accounts for $35\%\text{–}55\%$ of $\kappa_{\mathrm{tot}}$ at $300\;\mathrm{K}$, overestimating $L$ artificially depresses inferred $\kappa_{\mathrm{res}}$—and can exaggerate the relative reduction $\Delta\kappa_{\mathrm{res}} = (\kappa_{\mathrm{res,mod}} - \kappa_{\mathrm{res,ctrl}})/\kappa_{\mathrm{res,ctrl}}$ whenever the modified sample carries higher $\sigma$ than its control. Throughout this review, exact SPB Fermi–Dirac integration serves as the unified baseline ($f = 1.00$), and our thermal-attribution analysis tests retention of a $\ge 15\%$ $\kappa_{\mathrm{res}}$ drop across the physically motivated inelastic scaling window $f \in [0.70, 1.00]$.

### 2.3 Evaluation Framework, Evidence Tiers, and Cohort Scope

To combine comprehensive domain coverage with strict quantitative provenance, we construct a **dual-ring evidence architecture** while transparently distinguishing **quantitative database analyses** (measurement fidelity, Lorenz sensitivity, and coupled device translation) from **structured engineering benchmarks** (scalable manufacturing and interfacial service reliability; full search queries, screening flow, and expanded dataset tables are archived in the Supplementary Information):

1. **Outer-Ring Panoramic Corpus ($N = 219$ references):** Every reference carries a Crossref-verified DOI (zero unverified citations), spanning foundational TE theory [151–162], 2005–2014 melt-spinning and point-defect classics [163–175], competing 2018–2025 reviews and reference benchmarks [2–5, 75, 115, 176–183], first-principles electronic/defect theory [184–191], 2023–2026 BST advances [122–148, 192–201], n-type pairing materials [202–208], tellurium supply and sustainability [209–215], and core Elsevier/Wiley experimental articles [216–219]. Publisher representation across the 219 outer-ring references is broadly balanced: Elsevier (48), Wiley (44), ACS (25), Nature Portfolio (18), RSC (17), Springer (13), MDPI (12), AAAS (11), AIP (8), APS (7), and others (16).
2. **Inner-Ring Quantitative Databases (explicit division of 53-study full-curve core vs. 80-study expanded bulk registry, plus 22 device pairs):**
   - **53-Study Full-Curve Digitized Core (used for RT/peak and Lorenz recomputation):** Each study underwent cell-level temperature-curve digitization of $(S, \sigma, \kappa_{\mathrm{tot}}, zT)$ for both control and modified specimens (verified within $\pm 5\%$ internal algebraic closure), enabling exact same-cohort RT/peak pairing ($n = 16$) and exact-SPB/inelastic Lorenz recomputation ($n = 10$).
   - **27-Study Full-Text Expansion (total $N = 80$ bulk paired studies; 78 ambient-pressure bulk):** Extracted verbatim scalar endpoints ($zT_{\max}, T_{\max}, zT_{\mathrm{avg}}$, measurement axis) without full-curve digitization of paired $(S, \sigma, \kappa_{\mathrm{tot}})$ trajectories; hence these 27 studies expand peak-$zT$ evolution, Evidence Tier stratification, and publisher sensitivity checks without entering full-curve recomputation denominators. We disclose transparently that these 27 additions were harvested predominantly from Gold Open-Access full texts (increasing Wiley from 3 to 11 [13.8%] and Elsevier from 1 to 4 [5.0%]; Fig. 1c), which improves coverage but retains open-access sampling bias rather than representing a publisher-unbiased census. Two non-ambient/non-bulk entries (one thick film [55] and one $1.8\;\mathrm{GPa}$ study [74]) are flagged and excluded from ambient-bulk statistics.
   - **Coupled Device-Translation Database ($N = 22$ pairs across 17 studies):** Restricted strictly to single-stage BST power-generation tests reporting explicit material $zT_{\mathrm{avg,p}}$, same-paper measured efficiency $\eta_{\mathrm{meas}}$, and operating $(T_{\mathrm{c}}, T_{\mathrm{h}})$, paired with verbatim n-leg $zT_{\mathrm{avg,n}}$ where printed or explicit sensitivity intervals ($zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ for commercial n-$\mathrm{Bi}_2(\mathrm{Te,Se})_3$ and $[1.00, 1.20]$ for hybrid n-$\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$) where unstated. Equation-calculated efficiencies [130] and studies lacking printed p-leg $zT_{\mathrm{avg}}$ [10, 73, 145] are excluded from the device-translation denominator.

Every bulk study is classified into four transparent **Evidence Tiers** reflecting transport-measurement rigor: **Tier 1** (axis-matched co-directional measurement with a clean single-factor modification against a same-route control; $n = 32/80$, including $19/53$ in the full-curve core), **Tier 2** (co-directional measurement, but multiple coupled variables change simultaneously; $n = 14/80$), **Tier 3** (electrical or thermal measurement axis omitted or ambiguous; $n = 30/80$), and **Tier 4** (explicitly cross-directional pairing or $>5\%$ algebraic/figure-text closure discrepancy; $n = 4/80$).

---

## 3. Electrical Transport, Defect Chemistry, and Bipolar Suppression

### 3.1 Stoichiometry, Bi/Sb Ratio, and Tellurium Self-Compensation

Because the intrinsic valence-band optimum of BST lies within a narrow carrier-concentration window ($p_{\mathrm{opt}} \approx 1.5\text{–}3.5 \times 10^{19}\;\mathrm{cm}^{-3}$ near $300\;\mathrm{K}$), stoichiometry control represents the primary lever governing both room-temperature power factor ($PF = S^2\sigma$) and the onset temperature of bipolar conduction [8, 44, 115, 176]. Increasing the Sb fraction from $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ ($x = 0.5$) toward $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$ ($x = 0.3$) lowers the formation energy of $\mathrm{Sb}_{\mathrm{Te}}'$ antisites and widens the bandgap, simultaneously raising $p_{\mathrm{H}}$ and shifting $T_{\max}$ from $\approx 300\text{–}340\;\mathrm{K}$ toward $370\text{–}450\;\mathrm{K}$ [48, 50, 52, 131]. Conversely, Bi-rich compositions ($x \approx 0.5\text{–}0.55$) suppress $p_{\mathrm{H}}$ and favor cryogenic or near-room-temperature cooling below $300\;\mathrm{K}$ [49, 50, 192].

Tellurium stoichiometry exerts an equally decisive influence because Te volatilization during melting or high-energy milling creates $\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$ donors and promotes $(\mathrm{Bi,Sb})_{\mathrm{Te}}'$ rearrangements [41, 42, 172]. Adding controlled excess Te ($1\text{–}10\;\mathrm{wt}\%$) serves a dual role: during liquid-phase sintering (above the $\approx 693\;\mathrm{K}$ $\mathrm{BST}\text{–}\mathrm{Te}$ eutectic), transient liquid Te accelerates densification, heals microcracks, and expels excess Te along grain boundaries while self-compensating $\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$ vacancies [16, 41, 42, 53, 56, 114]. In a strict Tier 1 study, D. Liu et al. [53] demonstrated that controlled Te excess in planetary-ball-milled $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{3.3}$ elevates $zT_{\mathrm{RT}}$ from $1.08$ to $1.22$ and $zT_{\max}$ from $1.21$ to $1.40$ at $375\;\mathrm{K}$ (Table 1), while Qin et al. [42] and Witting et al. [56] clarified how Te self-compensation balances defect equilibria and grain-boundary mobility when excess Te is properly expelled rather than retained as resistive intergranular films. At the same time, industrial ZM studies warn that excessive residual Te ($3\;\mathrm{wt}\%$) compromises long-term thermal stability at $523\;\mathrm{K}$ due to Te migration and volatilization [54]. Starting-powder particle size, atmosphere heat treatment, and non-equilibrium solidification kinetics also strongly shift native defect populations even at fixed nominal stoichiometry [43, 132, 140–142]. Notably, Fu et al. [43] uncovered that intrinsic Sb-rich nanoprecipitates formed during rapid solidification act as hidden carrier regulators and phonon scatterers, while Zhao et al. [21] recently showed that suppressing native antisite disorder in pristine $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$ yields a clean reference baseline for systematic doping comparisons.

### 3.2 Deep-Level, Aliovalent, and Amphoteric Doping

Beyond intrinsic Bi/Sb/Te stoichiometry, targeted extrinsic doping decouples near-room-temperature carrier optimization from mid-temperature bipolar suppression. Three chemical mechanisms have proven particularly effective:

1. **Deep-level and bandgap-widening dopants:** Introducing Group IIIA elements (In, Ga) or Cd/Zn/Se widens the fundamental bandgap or generates deep resonant/trapping levels that selectively suppress minority-electron excitation above $350\;\mathrm{K}$ [18, 19, 59, 60, 138, 174, 195]. Challenging the conventional assumption that deep levels inevitably harm electronic transport, Hu et al. [18] introduced indium-induced deep levels in the pseudo-ternary $\mathrm{Bi}_2\mathrm{Te}_3\text{–}\mathrm{Sb}_2\mathrm{Te}_3\text{–}\mathrm{In}_2\mathrm{Te}_3$ system ($\mathrm{Bi}_{0.475-x}\mathrm{Sb}_{1.525}\mathrm{In}_x\mathrm{Te}_3$) to enlarge the bandgap and flatten the conduction-band edge, then co-doped with shallow-acceptor Cu ($\mathrm{Bi}_{0.396}\mathrm{Sb}_{1.525}\mathrm{In}_{0.075}\mathrm{Cu}_{0.004}\mathrm{Te}_3$) to reach $zT_{\max} \approx 1.61$ at $390\;\mathrm{K}$ and $zT_{\mathrm{avg}} \approx 1.47$ ($300\text{–}500\;\mathrm{K}$). More recently, Yu et al. [20] combined In (deep-level/bandgap modulation) with Pb (acceptor tuning) to optimize both $PF$ and high-temperature bipolar resistance simultaneously.
2. **Aliovalent and amphoteric interstitial/substitutional dopants:** Heavy acceptors such as Pb [137] and Cd [60] raise $p_{\mathrm{H}}$ cleanly to push $T_{\max}$ into the $380\text{–}450\;\mathrm{K}$ power-generation window, whereas trace Cu [61, 62, 135, 136], Ag [64, 65], $\mathrm{AgSbTe}_2$ co-dopants [63], and anion–cation co-doping (e.g., NaCl [126], $\mathrm{Cu}_2\mathrm{GeSe}_3$ [200]) exhibit rich amphoteric behavior—occupying either substitutional $(\mathrm{Bi/Sb})$ sites (acceptors) or vdW interstitial sites (donors) depending on concentration and thermal history. Thiem et al. [61] systematically mapped amphoteric Cu occupancy in BST, showing how minute Cu additions ($<0.1\;\mathrm{at.}\%$) stabilize carrier concentration without sacrificing Hall mobility. Similarly, Lee et al. [62] used large-size water-atomized Cu-doped BST ($0.05\;\mathrm{wt}\%$ Cu) to suppress bipolar conduction and raise $zT_{\max}$ from $1.02$ ($300\;\mathrm{K}$) to $1.31$ at $425\;\mathrm{K}$ ($zT_{\mathrm{avg}} = 1.18$), though—as Section 3.4 reveals below—such strong acceptor doping lowers $zT_{\mathrm{RT}}$ from $1.02$ to $0.92$ relative to the unmodified control. Heavy large-radius dopants and transition metals (Ti, Fe, Ni) similarly modulate carrier density and point-defect mass-fluctuation scattering [118, 133, 138, 216].
3. **Magnetic-element and spin-fluctuation doping:** Incorporating trace ferromagnetic or paramagnetic species (e.g., Co, Fe, $\mathrm{Fe}_3\mathrm{O}_4$, $\mathrm{BaFe}_{12}\mathrm{O}_{19}$, $\mathrm{Co}_{0.5}\mathrm{Ni}_{0.5}\mathrm{Fe}_2\mathrm{O}_4$, or Mn-based intermetallics) has been reported to enhance Seebeck coefficients near room temperature via magnon-drag or spin-entropy contributions while simultaneously pinning grain boundaries [22, 66, 86, 87, 199]. In a strictly Tier 1 co-directional benchmark, C. Li et al. [22] incorporated $0.15\;\mathrm{wt}\%$ $\mathrm{Fe}_3\mathrm{O}_4$ nanoparticles into $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$, lifting matched room-temperature $zT_{\mathrm{RT}}$ from $1.02$ to $1.37$ ($+34.3\%$) and $zT_{\max}$ from $1.13$ to $1.50$ at $340\;\mathrm{K}$, alongside a measurable cooling enhancement.

### 3.3 Interfacial Energy Filtering and Electronic Band Alignment

Introducing nanoscale secondary phases—ranging from metals and semimetals [68, 70, 71, 117] to chalcogenides [23, 67, 89, 129, 219], oxides [69, 92, 139], 2D MXenes [128], polyoxometalate (POM) sub-nanometer clusters [26], and conducting or amorphous polymers [72, 95]—is widely invoked to enhance the Seebeck coefficient through interfacial energy filtering: a modest valence-band offset ($\Delta E_{\mathrm{V}} \approx 0.05\text{–}0.15\;\mathrm{eV} \approx 2\text{–}5\,k_{\mathrm{B}}T$) preferentially scatters low-energy holes while transmitting high-energy carriers [155, 156]. In practice, true energy filtering is demanding to achieve because excessive barrier heights degrade $\sigma$ faster than $S^2$ rises, and chemical reaction at the sintering temperature frequently converts nominal additives into doped matrix solid solutions [70, 71]. Indeed, systematic screening of eight transition metals ($x = 0.1$) in MS–SPS BST by D. H. Kim et al. [71] revealed that seven of eight metals formed tellurides and degraded $zT$, with only non-reacting elemental W delivering a modest $+5.7\%$ peak increase over a low baseline ($0.70 \to 0.74$). By contrast, chemically matched interfaces—such as $8\;\mathrm{mol}\%$ $\mathrm{FeTe}_2$ inclusions (Shin et al. [68], lifting $zT_{\mathrm{RT}}$ from $0.96$ to $1.35$ and $zT_{\max}$ to $1.52$ at $396\;\mathrm{K}$), semi-coherent $\mathrm{Bi}_2\mathrm{Te}_3/\mathrm{WSe}_2$ heterostructures [129], sub-1 nm phosphotungstic POM clusters [26], atomistically dynamic vdW-gap modifiers [73, 147], and carefully selected $\mathrm{NiTe}_2$ precipitates [70]—maintain high carrier mobility while suppressing minority-carrier transport. External tensile stress [217] and high-pressure electronic topological transitions ($1.8\;\mathrm{GPa}$) [74] further confirm that small shifts in valley degeneracy and band-edge curvature strongly amplify $PF$, though hydrostatic pressure approaches lie outside ambient-pressure device operation.

### 3.4 Measurement Fidelity and Peak-to-Room-Temperature Divergence

Evaluating our full-curve digitized core under strict axis-matched criteria reveals that **how and where $zT$ is benchmarked alters the apparent effectiveness of electrical and microstructural modifications far more strongly than commonly recognized**. Figure 2a projects all $n = 41$ ambient-pressure bulk studies (Tiers 1–3) with complete, strictly room-temperature-compliant ($295\text{–}305\;\mathrm{K}$) electrical transport onto the $S_{\mathrm{RT}}\text{–}\sigma_{\mathrm{RT}}$ plane overlaid with constant power-factor ($PF$) and weighted-mobility ($\mu_{\mathrm{W}}$) isolines. Modified BST alloys cluster along a narrow transport corridor bounded by $\mu_{\mathrm{W}} \approx 350\text{–}650\;\mathrm{cm}^2\,\mathrm{V}^{-1}\,\mathrm{s}^{-1}$ and $PF \approx 3.0\text{–}5.5\;\mathrm{mW\,m}^{-1}\,\mathrm{K}^{-2}$. Crucially, Figure 2b demonstrates a highly significant inverse correlation between room-temperature Seebeck coefficient $S_{\mathrm{RT}}$ and peak-efficiency temperature $T_{\max}$ (**Spearman $\rho = -0.635$, $p = 8.32 \times 10^{-6}$, $n = 41$**): lightly doped alloys ($S_{\mathrm{RT}} = 215\text{–}260\;\mu\mathrm{V\,K}^{-1}$) peak near $295\text{–}340\;\mathrm{K}$ (ideal for Peltier cooling), whereas heavily hole-doped alloys ($S_{\mathrm{RT}} = 140\text{–}205\;\mu\mathrm{V\,K}^{-1}$) suppress bipolar conduction and shift $T_{\max}$ into $360\text{–}475\;\mathrm{K}$ (ideal for mid-temperature power generation).

![Fig. 2](figures_v4_en/Fig2_Transport_Plane_and_Measurement_Fidelity_v4.pdf)

*Fig. 2. Room-temperature electrical transport corridor and measurement-fidelity synthesis across verified ambient-pressure p-type BST bulk studies (53-study full-curve digitized core). (a) Room-temperature Seebeck coefficient ($S_{\mathrm{RT}}$) versus electrical conductivity ($\sigma_{\mathrm{RT}}$) for strictly RT-compliant ambient bulk studies ($295\text{–}305\;\mathrm{K}$, Tiers 1–3, $n = 41$; excluding one thick-film [55] and one $1.8\;\mathrm{GPa}$ study [74]), stratified by measurement-axis fidelity and overlaid with constant power-factor ($PF$, $\mathrm{mW\,m}^{-1}\,\mathrm{K}^{-2}$) and weighted-mobility ($\mu_{\mathrm{W}}$, $\mathrm{cm}^2\,\mathrm{V}^{-1}\,\mathrm{s}^{-1}$) isolines. (b) Strong inverse correlation between $S_{\mathrm{RT}}$ and peak temperature $T_{\max}$ (Spearman $\rho = -0.635$, $p = 8.32 \times 10^{-6}$), separating near-room-temperature cooling compositions from mid-temperature power-generation compositions. (c) Same-cohort paired geometric-mean $zT$ gains at own-peak versus matched room temperature ($295\text{–}305\;\mathrm{K}$) within the strict Tier 1 cohort ($n = 16$), alongside two sensitivity checks excluding the high-temperature nanotwin design [57] ($n = 15$) or three left-edge $300\;\mathrm{K}$-peak baselines [62, 64, 88] ($n = 13$); error bars show BCa 95% confidence intervals. (d) Peak-minus-RT gain gap versus peak-temperature shift $\Delta T_{\max}$ across the same $n = 16$ cohort (Spearman $\rho = 0.872$, $p = 1.09 \times 10^{-5}$).*

Because doping and defect chemistry routinely shift $T_{\max}$ upward—across all 48 ambient-pressure studies with complete temperature curves, $21/48$ shift $T_{\max}$ upward by $>5\;\mathrm{K}$ versus only $8/48$ downward, and within the strict Tier 1 RT-compliant cohort ($n = 16$) **8/16 shift upward and 0/16 shift downward**—comparing own-peak $zT_{\max}$ against matched room-temperature $zT_{\mathrm{RT}}$ within the **exact same cohort** isolates how much of a headline peak gain persists at ambient temperature (Fig. 2c). Across the primary Tier 1 cohort ($n = 16$):

- **Own-peak geometric-mean gain:** **$+23.1\%$** (bias-corrected accelerated [BCa] 95% CI: $+10.6\%$ to $+30.3\%$).
- **Matched room-temperature gain ($295\text{–}305\;\mathrm{K}$):** **$+11.8\%$**, whose BCa 95% CI spans zero (**$-6.0\%$ to $+22.6\%$**) and does not reach parametric significance (paired $t$-test $p = 0.105$; borderline non-parametric Wilcoxon $p = 0.0386$). Thus, while individual cooling-oriented strategies yield genuine room-temperature gains, average matched-RT enhancement across unmodified-to-modified Tier 1 studies is substantially more modest and heterogeneous than headline peak statistics imply.
- **Paired peak-to-RT ratio gap:** $\exp\!\big(\overline{\ln(R_{\mathrm{peak}}/R_{\mathrm{RT}})}\big) - 1 = \mathbf{+10.1\%}$ (BCa 95% CI: **$+4.0\%$ to $+19.5\%$**; $12/16$ studies gain more at their peak than at room temperature; exact paired Wilcoxon **$p = 0.0092$**, paired $t$-test $p = 0.0163$).

Two pre-specified sensitivity checks clarify the physical driver of this divergence (Fig. 2c): excluding one deliberately high-temperature nanotwin design ($T_{\max} = 473\;\mathrm{K}$, where $zT_{\mathrm{RT}}$ intentionally decreases [57]; $n = 15$) lifts matched-RT gain to $+17.8\%$ versus $+27.2\%$ at peak while retaining a significant paired gap ($+8.0\%$, Wilcoxon $p = 0.0181$). Conversely, excluding three studies whose unmodified controls already peak at the $300\;\mathrm{K}$ measurement boundary [62, 64, 88] ($n = 13$) narrows the paired gap to $+5.3\%$ and renders it borderline non-significant (Wilcoxon $p = 0.0681$, paired $t$-test $p = 0.123$). Together with the strong correlation between peak-minus-RT gain gap and $\Delta T_{\max}$ (**Spearman $\rho = 0.872$, $p = 1.09 \times 10^{-5}$**, Fig. 2d), these results indicate that **carrier-driven upward peak shifting is a major driver of the observed peak-to-RT gap**. Equally instructive is a baseline-controlled comparison: among strict Tier 1 studies starting from a commercially competitive room-temperature baseline ($zT_{\mathrm{RT,ctrl}} \ge 1.0$, $n = 9$), a $>20\%$ gain is achieved in **4/9** studies at their peak [22, 62, 84, 88] but in only **1/9** study at matched room temperature [22] (expanding to $5/13$ when the baseline threshold is relaxed to $zT_{\mathrm{RT,ctrl}} \ge 0.90$).

Finally, aggregate reporting diagnostics across the expanded 80-study bulk cohort highlight constructive opportunities to strengthen transport metrology without singling out individual papers: **30/80 studies (37.5%)** omit or leave ambiguous the electrical or thermal measurement direction (Tier 3), and **4/80 (5.0%)** pair orthogonal transport axes or exhibit $>5\%$ figure–text closure discrepancies (Tier 4). In our expanded valid-peak sample ($n = 64$ studies with matched controls across all tiers), the overall geometric-mean peak gain is $+24.8\%$ versus $+19.3\%$ among strict Tier 1 studies ($n = 27$), underscoring why explicit axis-matched reporting is indispensable before translating laboratory claims to cooling or power modules.

---

## 4. Multiscale Microstructure and Phonon Engineering

### 4.1 Nanograins, Bimodal Architectures, and Coherent Nanotwins

Because the lattice thermal conductivity of single-crystal or ZM p-type BST near $300\;\mathrm{K}$ ($\kappa_{\mathrm{lat}} \approx 0.7\text{–}1.1\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$) still contributes roughly half of $\kappa_{\mathrm{tot}}$, introducing phonon-scattering centers spanning atomic point defects ($<1\;\mathrm{nm}$), line dislocations and nanoprecipitates ($2\text{–}30\;\mathrm{nm}$), and grain boundaries ($50\;\mathrm{nm}\text{–}2\;\mu\mathrm{m}$) has been the centerpiece of BST research since 2008 [11, 12, 157, 168, 169]. High-energy ball milling followed by hot pressing (BM–HP) refines grain size to $10\text{–}100\;\mathrm{nm}$ and introduces dense high-angle grain boundaries and Te-rich nanoprecipitates (Fig. 3a), lowering $\kappa_{\mathrm{res,RT}}$ from $0.93$ to $0.50\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$ while elevating $zT_{\max}$ to $1.40$ at $373\;\mathrm{K}$ [11, 168]. Rapid solidification by melt spinning coupled with spark plasma sintering (MS–SPS) [51, 163–167], chill-casting combined with cryogenic ball milling [120], and scalable powder-generation routes such as spark erosion [76] or cold-press sintering of $200\;\mathrm{nm}$ powders [131] similarly generate hierarchical nanograins while limiting oxygen contamination.

However, indiscriminate grain refinement introduces a fundamental trade-off: high-angle grain boundaries scatter charge carriers alongside long-wavelength phonons, eroding $\mu_{\mathrm{W}}$ and creating severe donor-like compensation if powders are over-milled [170, 172, 201]. Three refined architectural paradigms address this trade-off:

1. **Bimodal and recrystallized grain structures:** Controlled hot deformation/forging of fine powders triggers dynamic recrystallization, producing coarse textured grains ($5\text{–}20\;\mu\mathrm{m}$) that preserve in-plane carrier mobility embedded with nanoscale recrystallized grains and precipitates that scatter phonons [77–79, 193]. In an early hot-forging demonstration, Shen et al. [77] showed that recrystallization elevates room-temperature performance to $zT \approx 1.32$ (though cross-directional transport measurements in that early work underscore the importance of co-directional axis matching).
2. **Coherent and gradient nanotwins:** Twin boundaries aligned with basal QLs exhibit minimal electrostatic potential perturbation for holes while strongly scattering mid-to-long-wavelength phonons and blocking dislocation slip, simultaneously raising strength and high-temperature stability [46, 57, 197]. H. Qin et al. [57] introduced high-density coherent QL nanotwins in Te-deficient $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{2.97}$ via liquid-phase sintering and hot deformation (Fig. 3d), shifting the efficiency peak to $473\;\mathrm{K}$ ($zT_{\mathrm{avg}} = 1.07$ reported across $303\text{–}523\;\mathrm{K}$) while elevating compressive toughness; Pang et al. [46] further engineered gradient nanotwins in $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.496}\mathrm{Cu}_{0.004}\mathrm{Te}_{2.98}$, achieving $224\;\mathrm{MPa}$ compressive strength, $58\;\mathrm{MPa}$ bending strength, $zT_{\max} = 1.45$ at $350\;\mathrm{K}$, $zT_{\mathrm{avg}} = 1.20$ ($300\text{–}500\;\mathrm{K}$), and a 17-pair module efficiency of $6.5\%$ ($\Delta T = 200\;\mathrm{K}$).
3. **Selective-dissolution nanoporosity and acoustic–optical phonon coupling:** Impurity-free nanoporous networks [193] and tailored lattice anharmonicity that strengthens acoustic–optical phonon coupling [197] offer complementary pathways to depress $\kappa_{\mathrm{lat}}$ without introducing foreign insulating phases.

### 4.2 Grain-Boundary Dislocation Arrays and Lattice Strain

Dense edge-dislocation arrays embedded along low-angle grain boundaries target mid-frequency phonons (relaxation rate $\tau_{\mathrm{DC}}^{-1} \propto \omega^3$ for dislocation cores and $\tau_{\mathrm{DS}}^{-1} \propto \omega$ for long-range strain fields) where neither point defects ($\propto \omega^4$) nor coarse grain boundaries ($\propto \omega^0$) scatter efficiently [16, 81–85]. In a landmark 2015 study, S. I. Kim et al. [16] expelled liquid Te from $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 25\;\mathrm{wt}\%$ excess Te during SPS to form dense grain-boundary dislocation arrays, reporting $\kappa_{\mathrm{res,RT}} = 0.35\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$ ($0.33\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$ at $320\;\mathrm{K}$), $zT_{\max} = 1.86$ at $320\;\mathrm{K}$, and a single-stage cooling drop of $\Delta T_{\max} = 81\;\mathrm{K}$ at $T_{\mathrm{h}} = 300\;\mathrm{K}$ (Section 6.2).

The subsequent public scientific dialogue between S. I. Kim et al. [16, 17] and Deng et al. [24, 38] illustrates precisely why strict axis-matching and thermal-attribution standards are scientifically constructive. First, the primary text of Ref. [16] did not explicitly specify whether electrical conductivity and thermal diffusivity were measured along identical crystallographic/pressing directions—making it a Tier 3 record in our taxonomy—and subsequent theoretical analysis showed that dislocation cores also interact with carrier transport [17]. Second, Deng et al. [38] systematically reproduced the liquid-phase Te-expulsion route with strict co-directional characterization, finding $\kappa_{\mathrm{lat}} \approx 0.50\text{–}0.55\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$ and $zT_{\max} = 1.24$ in pure BST (and $zT_{\max} = 1.40$, $zT_{\mathrm{avg}} = 1.20$ under Tier 1 co-directional testing when stabilized by $\mathrm{ZnTe}$ nanoprecipitates [24]). Importantly, this replication did not refute dislocation phonon scattering; rather, it refined its quantitative magnitude under axis-matched testing and highlighted that strain-mediated point defects and coherent dislocation pinning are needed to keep dislocation arrays thermally stable during sintering and service [82, 85].

A second boundary case warranting transparent metrological framing is the recent super-gravity remelting (SG-RM) report by Zhou et al. [31], which achieved a remarkable $zT_{\max} = 1.97$ at $375\;\mathrm{K}$ ($zT_{\mathrm{avg}} = 1.66$, $300\text{–}500\;\mathrm{K}$) and an industrial 127-pair module efficiency of $6.4\%$ ($\Delta T = 184\;\mathrm{K}$) via ultra-high-density multiscale defects and strong texture. In that study, transport properties are measured relative to the super-gravity centrifugal field axis (rather than a uniaxial SPS pressing axis), and the reported $\kappa_{\mathrm{res,RT}}$ ($0.19\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$ under SPB) approaches the Cahill amorphous minimum; independent multi-laboratory round-robin replication [36, 37] and direct $L(T)$ verification [39] will be pivotal to establish how much of the reported $zT$ record derives from phonon suppression versus anisotropic transport or Lorenz-model assumptions.

### 4.3 Multiscale Nanocomposites and Interfacial Phonon Scattering

Embedding thermodynamically stable second-phase nanoinclusions into BST creates semi-coherent or incoherent phase boundaries surrounded by localized strain fields and misfit dislocations (Fig. 3b–c), achieving all-scale hierarchical phonon scattering [75, 157]. Across our expanded 80-study database, four classes of nanoinclusions have emerged as the most reproducible:

- **Semi-coherent chalcogenides and layered silicates:** $\mathrm{FeTe}_2$ ($8\;\mathrm{mol}\%$; Shin et al. [68], Tier 1, $zT_{\max} = 1.52$ at $396\;\mathrm{K}$, $\kappa_{\mathrm{res,RT}} = 0.70 \to 0.46\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$), $\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$ ($1\;\mathrm{mol}\%$; Tan et al. [84], Fig. 3b, Tier 1, $zT_{\max} = 1.35$ at $373\;\mathrm{K}$, $zT_{\mathrm{avg}} = 1.21$), $\mathrm{SnSe}$ ($0.5\;\mathrm{wt}\%$; Chen et al. [124], Tier 1, $zT_{\max} = 1.38$), $\mathrm{Cu}_3\mathrm{SbSe}_3$ ($0.04\;\mathrm{wt}\%$; Li et al. [125], Tier 1, $zT_{\max} = 1.45$, $zT_{\mathrm{avg}} = 1.30$), $\mathrm{Cu}_8\mathrm{GeSe}_6$ ($0.08\;\mathrm{wt}\%$; Tong et al. [88], Tier 1, $zT_{\max} = 1.30$, $zT_{\mathrm{avg}} = 1.13$), and $\mathrm{ZnSb}$/$\mathrm{Se}$ co-engineering [123] ($zT_{\max} = 1.51$, $zT_{\mathrm{avg}} = 1.47$). Because these phases share Te/Se sublattices or layered symmetry with BST, they preserve hole mobility while pinning grain boundaries.
- **Halide perovskites, ferroelectrics, and amorphous frameworks:** All-inorganic $\mathrm{CsPbI}_3$ ($0.5\;\mathrm{mol}\%$; Jin et al. [25], Fig. 3c, Tier 1, $zT_{\max} = 1.50$ at $398\;\mathrm{K}$, $zT_{\mathrm{avg}} = 1.40$) induces dense interfacial dislocation arrays verified by geometric phase analysis (GPA); ferroelectric $\mathrm{PbTiO}_3$ [122] ($zT_{\max} = 1.47$), perovskite $\mathrm{ZnSnO}_3$ [93], amorphous Prussian blue frameworks [96] ($zT_{\mathrm{avg}} = 1.27$), and amorphous boron [27, 28] similarly create intense local strain fields that depress $\kappa_{\mathrm{lat}}$ to $0.35\text{–}0.50\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$.
- **Refractory oxides, ceramics, and covalent Zener pinners:** Embedding $0.01\;\mathrm{vol}\%$ mesoporous $\mathrm{SiO}_2$ nanoparticles into $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ (Park et al. [92], Tier 1) cuts SPB $\kappa_{\mathrm{res,RT}}$ by $45.6\%$ ($0.90 \to 0.49\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$) and lifts $zT_{\mathrm{RT}}$ from $0.78$ to $1.15$ ($zT_{\max} = 1.28$ at $363\;\mathrm{K}$), while $\mathrm{SiC}$ [10, 90, 91], $\mathrm{MgB}_2$ [127], elemental $\mathrm{Si}$ (Başar Boz et al. [130], $zT_{\max} = 1.56$ at $323\;\mathrm{K}$), $\mathrm{B}_4\mathrm{C}$/oxides [69, 94, 139], glass inclusions [116], and carbon nanofibers [121] serve as Zener-pinning agents that stabilize fine grains and boost fracture toughness during dicing and hot forging.
- **Van der Waals-gap and sub-nanometer modifiers:** Sub-1 nm phosphotungstic POM clusters (W. Zhao et al. [26], Tier 1, $zT_{\max} = 1.46$ at $348\;\mathrm{K}$, $zT_{\mathrm{avg}} = 1.28$), lattice-plainified/strained interfaces [145], and corrugated vdW gaps [73, 147] target cross-plane phonon propagation without disrupting basal-plane electrical conduction.

![Fig. 3](figures_v4_en/Fig3_Microstructure_Scattering_Composite_v4.pdf)

*Fig. 3. Representative multiscale phonon-scattering microstructures in p-type BST bulk alloys. (a) Bright-field TEM (A) and high-resolution TEM (B) showing nanocrystalline grains ($10\text{–}50\;\mathrm{nm}$) and clean high-angle grain boundaries in ball-milled hot-pressed BST (adapted from Poudel et al. [11]). (b) High-resolution TEM of semi-coherent $(\mathrm{Sb,Bi})_2\mathrm{Si}_2\mathrm{Te}_6$/$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ interfacial transition zones (Regions 1–2) that scatter phonons while preserving hole transport (adapted from Tan et al. [84]). (c) HR-TEM, FFTs, and geometric phase analysis (GPA) strain map ($\varepsilon_{xx}$) around $\mathrm{CsPbI}_3$ nanoinclusions showing high-density interfacial dislocation arrays (adapted from Jin et al. [25]). (d) Quintuple-layer structural model and atomic-resolution HAADF-STEM image of coherent nanotwin boundaries ($\mathrm{TB}_1$, $\mathrm{TB}_2$) in Te-deficient hot-deformed BST (adapted from H. Qin et al. [57]).*

### 4.4 The $\mu_{\mathrm{W}}$–$\kappa_{\mathrm{res}}$ Decoupling Plane and Lorenz-Number Sensitivity

A central claim of multiscale nanostructuring is the **decoupling of electrical and thermal transport**—simultaneously increasing $\mu_{\mathrm{W}}$ and lowering $\kappa_{\mathrm{res}}$ so that the thermoelectric quality factor $B \propto \mu_{\mathrm{W}}/\kappa_{\mathrm{res}}$ rises cleanly. Figure 4a evaluates this claim across all $n = 24$ strictly room-temperature-compliant ($295\text{–}305\;\mathrm{K}$), co-directionally measured studies (Tiers 1–2) in our 53-study full-curve digitized core. Encouragingly, **13/24 studies (54.2%)** fall in Quadrant I ($\Delta\mu_{\mathrm{W}} > 0$ and $\Delta\kappa_{\mathrm{res}} < 0$), **7/24** reach a high modified ratio $\mu_{\mathrm{W}}/\kappa_{\mathrm{res}} > 900\;\mathrm{cm}^2\,\mathrm{V}^{-1}\,\mathrm{s}^{-1}\,(\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1})^{-1}$, and **4/24** satisfy both benchmarks simultaneously (within Tier 1 single-factor studies alone, $12/16$ enter Quadrant I, $4/16$ exceed $900$, and $3/16$ meet both). Representative Quadrant I exemplars include C. Li et al. [22], W. Zhao et al. [26], and Shin et al. [68]. By contrast, strongly acceptor-doped systems aimed at mid-temperature power generation trade away room-temperature mobility for bipolar suppression: Lee et al. [62] lands in **Quadrant IV** ($\mu_{\mathrm{W}}$ $406 \to 397$, $\kappa_{\mathrm{res}}$ $0.65 \to 0.56$, ratio $625 \to 706$), while H. Qin et al. [57] lands in **Quadrant III** at $303\;\mathrm{K}$ before peaking strongly at $473\;\mathrm{K}$. Conversely, Shi et al. [64] lifts $\mu_{\mathrm{W}}$ ($407 \to 443$) at $300\;\mathrm{K}$ even as $zT_{\mathrm{RT}}$ slips ($0.87 \to 0.80$) due to higher electronic heat conduction.

Two methodological cautions are essential when interpreting Figure 4a. First, $\mu_{\mathrm{W}}$ and $\kappa_{\mathrm{res}}$ share $(S, \sigma)$ as algebraic inputs, so measurement error in $\sigma$ or $S$ induces correlated shifts along the plane. Second, **concurrent numerical improvement** in Quadrant I is not equivalent to **independently verified mechanistic decoupling**: across our 53-study full-curve core, **0/53 studies** simultaneously satisfy all nine strict mechanistic criteria (axis-matched transport, direct Hall mobility verification, direct $C_p$ measurement, inelastic Lorenz verification, replicate variance, and quantitative microscopy confirming single-variable isolation).

![Fig. 4](figures_v4_en/Fig4_Decoupling_and_Lorenz_Sensitivity_v4.pdf)

*Fig. 4. Thermal-attribution sensitivity and $\mu_{\mathrm{W}}\text{–}\kappa_{\mathrm{res}}$ decoupling analysis (53-study full-curve digitized core). (a) Relative changes in weighted mobility ($\Delta\mu_{\mathrm{W}}$) versus exact-SPB residual thermal conductivity ($\Delta\kappa_{\mathrm{res}}$) at $295\text{–}305\;\mathrm{K}$ for all co-directionally measured studies ($n = 24$), colored by modified quality ratio $\mu_{\mathrm{W}}/\kappa_{\mathrm{res}}$; Lee 2022 [62] occupies Quadrant IV and H. Qin 2022 [57] occupies Quadrant III at room temperature. (b) Common inelastic Lorenz scaling trajectories ($f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$) for the strict Tier 1 RT-compliant cohort claiming $\ge 15\%$ SPB $\kappa_{\mathrm{res}}$ reduction (D7, $n = 10$): 4/10 studies (C. Li 2020 [22], W. Zhao 2024 [26], Shin 2018 [68], and Park 2026 [92]) remain below $-15\%$ throughout (navy), while 6/10 attenuate to $-7.7\%$ to $-13.1\%$ at $f = 0.70$ (ochre). (c) Two-dimensional asymmetric Lorenz sensitivity map $(f_{\mathrm{ctrl}}, f_{\mathrm{mod}}) \in [0.70, 1.00]^2$ for D7 ($n = 10$); solid diagonal indicates $f_{\mathrm{mod}} = f_{\mathrm{ctrl}}$ and terracotta dashed lines bound the physical band $|f_{\mathrm{mod}} - f_{\mathrm{ctrl}}| \le 0.15$, where the minimum pass count is 3/10 (C. Li 2020 [22] dips to $-14.4\%$ at $f_{\mathrm{ctrl}} = 1.00, f_{\mathrm{mod}} = 0.85$, though mobility-consistent directional constraints retain 4/10). (d) Summary retention rates across four representative denominators (D1, D4, D7, D8) under common scaling, full asymmetric band, Monte Carlo Scenario F ($P \ge 0.80$), and joint criteria (full D1–D8 matrix in SI Table S2).*

To evaluate how robustly claimed $\kappa_{\mathrm{res}}$ reductions survive the inelastic Lorenz uncertainty demonstrated by Candolfi et al. [39], we focus on the cleanest diagnostic denominator—**D7 ($n = 10$): strict Tier 1, RT-compliant ($295\text{–}305\;\mathrm{K}$) studies exhibiting $\Delta\kappa_{\mathrm{res}} \le -15\%$ under exact SPB ($f = 1.00$)**—where Figure 4b–d reveals a nuanced, physically informative picture:

- **Primary sensitivity (common inelastic scaling, $f_{\mathrm{ctrl}} = f_{\mathrm{mod}} \in [0.70, 1.00]$):** **4/10 studies** [22, 26, 68, 92] retain $\Delta\kappa_{\mathrm{res}} \le -15\%$ across the entire interval. Crucially, the remaining **6/10 studies** do **not** vanish to zero or reverse sign; rather, their apparent $\kappa_{\mathrm{res}}$ reductions attenuate smoothly from $-15.5\%\text{–}-21.4\%$ at $f = 1.00$ to **$-7.7\%\text{–}-13.1\%$ at $f = 0.70$**.
- **Sensitivity 1 (full unconstrained asymmetric band, $|f_{\mathrm{mod}} - f_{\mathrm{ctrl}}| \le 0.15$):** Pass count tightens marginally from **4/10 to 3/10** [26, 68, 92], because C. Li et al. [22] reaches $-14.37\%$ at the corner $(f_{\mathrm{ctrl}} = 1.00, f_{\mathrm{mod}} = 0.85)$ (Fig. 4c).
- **Sensitivity 2 (mobility-directed asymmetric + Monte Carlo Scenario F joint criterion):** Recognizing that stronger impurity/interface scattering shifts $f$ consistently with lower carrier mobility ($\mu_{\mathrm{H}}$ drops $266.2 \to 258.3\;\mathrm{cm}^2\,\mathrm{V}^{-1}\,\mathrm{s}^{-1}$ in Ref. [22]), restricting to physically consistent $(f_{\mathrm{mod}} \ge f_{\mathrm{ctrl}})$ together with Monte Carlo uncertainty propagation ($P(\Delta\kappa_{\mathrm{res}} \le -15\%) \ge 0.80$) restores the pass count to **4/10**.

Across broader denominators (Fig. 4d; full D1–D8 matrix in SI Table S2), **19/25** RT-compliant studies with $\ge 15\%$ SPB drop (D5) pass common scaling (17/25 full asymmetric), and **11/11** axis-unreported Tier 3 studies (D8) pass common scaling—largely because Tier 3 papers often report larger apparent $\kappa_{\mathrm{tot}}$ drops whose axis alignment cannot be verified. **Table 1** synthesizes 22 representative p-type BST bulk studies pulled directly from our verified paired database (plus the commercial ZM baseline), explicitly pairing each record with its **Evidence Tier (1–4)** and metrological provenance notes.

### Table 1. Representative p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ Bulk Studies Stratified by Engineering Strategy and Evidence Tier

""" + t1_md + r"""

*Notes:* All paired rows are populated verbatim from our verified 80-study bulk database (exact SPB $\kappa_{\mathrm{res,RT}}$ where transport inputs are complete). $^{\text{a}}$Ref. [62] reports $zT_{\mathrm{avg}} = 1.24$ for $\mathrm{Cu}_{0.05}$ in the Abstract versus $1.183$ ($\mathrm{Cu}_{0.05}$) and $1.232$ ($\mathrm{Cu}_{0.03}$) in Fig. 7b. $^{\text{b}}$Ref. [16] does not specify transport measurement direction in the main text (Tier 3). $^{\text{c}}$Ref. [24] shows minor sign sensitivity at $300\;\mathrm{K}$ between digitized curve points ($+5.4\%$) and algebraic $S^2\sigma T/\kappa$ closure ($-4.3\%$); peak $zT$ ($1.40$) and 71-pair module ($5.0\%$) are unaffected. $^{\text{d}}$Ref. [57] reports $zT_{\mathrm{avg}} = 1.07$ ($303\text{–}523\;\mathrm{K}$); numerical curve integration gives $0.90$. $^{\text{e}}$Total thermal conductivity at $323\;\mathrm{K}$ (lowest reported temperature in Ref. [130]). $^{\text{f}}$Ref. [33] is classified as Tier 4 solely due to an unresolved $\parallel/\perp$ legend swap in Fig. 6g $\kappa_{\mathrm{tot}}$; mechanical dicing and 127-pair module metrics are independently verified. $^{\text{g}}$Ref. [31] references measurements to the centrifugal super-gravity field direction rather than a uniaxial pressing axis.

---

## 5. From Laboratory Synthesis to Scalable Manufacturing

### 5.1 Commercial Zone Melting versus Industrial Hot Extrusion and Hot Forging

Even when a modified BST composition clears strict axis-matched transport and Lorenz-robustness benchmarks on a $\varnothing 10\text{–}15\;\mathrm{mm}$ laboratory pellet, commercialization is blocked if the material shatters during wafer dicing or loses performance across centimeter-scale billets. Conventional zone melting (ZM) achieves strong $(00l)$ basal texture and excellent in-plane carrier mobility, enabling reliable near-room-temperature $zT \approx 1.0$ across multi-kilogram ingots [8, 13, 14]. However, millimeter-sized columnar grains and weak vdW cleavage planes restrict ZM flexural strength to $20\text{–}40\;\mathrm{MPa}$ and compressive strength to $17\text{–}37\;\mathrm{MPa}$ [9, 33, 99], causing severe edge chipping when legs are diced below $\approx 0.6\;\mathrm{mm}$ for high-heat-flux microcoolers (Fig. 5a, left).

Industrial hot extrusion (HE) and anisotropic hot forging (A-HF / hot deformation, HD) resolve this fragility by marrying fine-grained powder metallurgy with shear-assisted basal re-texturing [10, 15, 77, 78, 80, 83, 97, 98]. During hot deformation at $723\text{–}793\;\mathrm{K}$, basal slip and dynamic recrystallization rotate $(00l)$ planes perpendicular to the forging axis (Lotgering orientation factor $F \approx 0.4\text{–}0.7$), recovering $85\%\text{–}95\%$ of single-crystal mobility while interlocking sub-micrometer grains elevate flexural strength to $90\text{–}140\;\mathrm{MPa}$ and compressive strength above $200\;\mathrm{MPa}$ [10, 15, 83, 98]. Zhuang et al. [10] demonstrated that combining A-HF with trace $\mathrm{SiC}$ pinning and excess Te delivers $\sim 140\;\mathrm{MPa}$ flexural strength ($>3\times$ ZM) alongside $zT_{\max} = 1.50$, directly enabling sub-millimeter microcooler fabrication. Complementing these engineering advances, Z. Li et al. [40] recently uncovered intrinsic room-temperature plasticity mechanisms in $\mathrm{Bi}_2\mathrm{Te}_3$-family crystals via non-basal slip and vdW interlayer gliding, providing a fundamental crystallographic blueprint for toughening textured ingots without sacrificing mobility. Nonetheless, radial texture gradients in large-diameter hot-pressed or extruded billets ($\varnothing \ge 30\text{–}50\;\mathrm{mm}$) [100, 134] and donor-like carrier drift during multi-pass extrusion remain critical scale-up process-control variables [98, 201].

### 5.2 Powder Metallurgy (BM/MS–SPS), Flash Sintering, and Super-Gravity Consolidation

Laboratory BM–SPS and MS–SPS deliver the highest concentration of $zT > 1.4$ demonstrations ($>60\%$ of our 80-study bulk cohort) and consistently elevate compressive strength to $130\text{–}224\;\mathrm{MPa}$ (flexural strength $55\text{–}90\;\mathrm{MPa}$) [30, 46, 58, 99, 125]. Yet scaling conventional SPS to industrial module production faces three practical bottlenecks: (i) limited die diameter and slow ramp/cool throughput ($30\text{–}60\;\mathrm{min}$ per puck); (ii) radial temperature gradients in $\varnothing \ge 40\;\mathrm{mm}$ graphite dies that drive spatial $\sigma$ and $S$ non-uniformity [100]; and (iii) surface oxidation and Te loss during extended ball milling.

Several rapid non-equilibrium consolidation routes directly target these manufacturing bottlenecks:

- **Thermally induced fast solid-state synthesis / plasma-activated sintering (TIFS–PAS) and solid-state microwave/flash routes:** Zheng et al. [29] compressed synthesis and sintering of nanostructured $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ into a $\approx 20\;\mathrm{min}$ cycle, achieving $\sim 5\times$ ZM mechanical strength ($80\text{–}95\;\mathrm{MPa}$ flexural) and validating a 71-pair industrial module ($\eta = 5.2\%$ vs. $3.65\%$ ZM). Rapid solid-state reaction–SPS [119] and microwave processing [116] similarly slash thermal budgets while restraining grain coarsening.
- **Super-gravity remelting (SG-RM):** Zhou et al. [31] applied high centrifugal gravity fields during remelting to solidify dense, textured, defect-rich ingots rapidly, directly fabricating a 127-pair module (Fig. 5c). While mechanically and electrically impressive, equipment scalability and batch-to-batch uniformity across multiple ingots require independent industrial verification.
- **Dicing-free direct consolidation:** Thoravat et al. [126] recently demonstrated anion–cation co-doped $(\mathrm{BST})_{0.995}(\mathrm{NaCl})_{0.005}$ legs formed directly in a dicing-free mold geometry for a 31-pair $40 \times 40\;\mathrm{mm}^2$ module, eliminating kerf loss (which typically wastes $25\%\text{–}40\%$ of expensive Te-containing ingots during diamond-wire dicing).

### 5.3 Additive Manufacturing (DIW, SLM/LPBF) and Micro-Leg Dicing Resilience

Additive manufacturing opens near-net-shape fabrication of curved, conformal, and composition-segmented thermoelectrics with near-zero kerf waste [32–34, 55, 101, 102, 218]. Two distinct routes have matured:

1. **Direct ink writing (DIW) with all-inorganic chalcogenidometallate binders:** Pioneered by F. Kim et al. [32] using $\mathrm{Sb}_2\mathrm{Te}_3$-based inorganic binders ($\mathrm{ChaM}$), DIW achieves $zT \approx 0.9\text{–}1.2$ in conformal geometries and enables multi-material composition segmentation along the thermal gradient [101], recently accelerated by machine-learning ink optimization [102] and low-cost scalable ink formulations [55, 218]. Residual microporosity ($5\%\text{–}12\%$), however, typically caps bulk electrical conductivity and flexural strength compared with dense forged alloys.
2. **Selective laser melting / laser powder-bed fusion (SLM/LPBF):** Qiu et al. [33] demonstrated that high-thermal-gradient laser melting produces strongly $(00l)$-textured, fine-grained BST with $91\;\mathrm{MPa}$ compressive strength ($>2.5\times$ ZM; $45\text{–}65\;\mathrm{MPa}$ flexural) that dices cleanly into **$0.2 \times 0.2\;\mathrm{mm}^2$ micro-legs without edge chipping** (Fig. 5a–b), feeding both a 127-pair macro-module ($4.0\%$ efficiency, matching commercial ZM) and a microcooler ($\Delta T_{\max} = 61.8\;\mathrm{K}$). Comparative PECS versus LPBF investigations by Pindel et al. [34] further underscore that post-printing annealing is essential to relieve thermal stresses and equilibrate point defects before full $zT$ recovery.

![Fig. 5](figures_v4_en/Fig5_Manufacturing_Mechanics_Composite_v4.pdf)

*Fig. 5. Scalable manufacturing, micro-leg dicing resilience, mechanical–thermoelectric trade-offs, and single-stage Peltier cooling performance. (a) Optical comparison of $0.2 \times 0.2\;\mathrm{mm}^2$ micro-leg dicing arrays showing severe edge chipping in commercial ZM ingots (left) versus intact, chip-free micro-legs in SLM 3D-printed BST (right; adapted from Qiu et al. [33]). (b) Photograph of macro-scale and micro-scale SLM-fabricated BST modules (adapted from Qiu et al. [33]). (c) Industrial-format 127-pair module fabricated from super-gravity remelted BST (adapted from Zhou et al. [31]). (d) Representative compressive strength, flexural/bending strength, and peak $zT_{\max}$ across five scalable fabrication routes [9, 10, 29, 33, 46, 125]. (e) Verified single-stage Peltier cooling drops ($\Delta T_{\max}$) plotted explicitly against hot-side temperature $T_{\mathrm{h}}$, separating near-room-temperature tests ($T_{\mathrm{h}} = 298\text{–}303\;\mathrm{K}$, navy circles; including S. I. Kim 2015 [16] at $T_{\mathrm{h}} = 300\;\mathrm{K}$) from elevated hot-side tests ($T_{\mathrm{h}} = 323\text{–}348\;\mathrm{K}$, terracotta diamonds; connected lines trace same-device curves for Zhuang 2024 [10] and Jin 2024 [25]).*

Because multi-batch variance and billet-scale spatial mapping remain sparsely reported across the primary literature, scalable manufacturing readiness is evaluated here as a **structured engineering benchmark matrix** (Fig. 5d and **Table 2**) across mechanical strength, texture, batch repeatability, and scale-up bottlenecks. Fewer than one-fifth of surveyed bulk papers report multi-batch repeatability or centimeter-scale property mapping, even though a $\pm 5\%$ spatial variation in leg resistance directly degrades multi-pair module power factor and induces local Joule hot spots.

### Table 2. Scalable Manufacturing Routes for p-type BST: Mechanical Strength, Texture, Repeatability, and Scale-Up Bottlenecks

| Processing Route | Representative $zT_{\max}$ (Typ. $zT_{\mathrm{avg}}$) | Compressive / Flexural Strength (MPa) | Texture Control & Micro-Leg Dicing | Batch Repeatability & Spatial Homogeneity | Primary Scale-Up Bottlenecks | Key Refs. |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Zone Melting (ZM)** | $0.95\text{–}1.10$ ($0.60\text{–}0.85$) | $17\text{–}37$ / $20\text{–}40$ | Very high $(00l)$ texture; severe chipping below $0.6\;\mathrm{mm}$ | High axial maturity; well-established industrial QC | Cleavage fragility, slow growth rate, $30\%\text{–}40\%$ dicing kerf loss | [8, 9, 13, 54] |
| **Hot Extrusion / Hot Forging (HE / A-HF)** | $1.25\text{–}1.50$ ($1.10\text{–}1.30$) | $180\text{–}224$ / $90\text{–}140$ | Tunable $(00l)$ re-texture ($F = 0.4\text{–}0.7$); strong micro-leg yield | Good billet density; radial texture & donor-like drift require die QC | Multi-step powder $\to$ press $\to$ forge cost; die wear & oxidation control | [10, 15, 77, 83, 98] |
| **BM / MS + SPS (HP)** | $1.30\text{–}1.56$ ($1.15\text{–}1.40$) | $130\text{–}224$ / $55\text{–}90$ | Low-to-moderate texture ($F < 0.3$); good dicing robustness | Rarely reported across $\ge 3$ batches; radial $\Delta T$ in $\varnothing > 40\;\mathrm{mm}$ dies | Batch throughput ($30\text{–}60\;\mathrm{min}$/puck), milling oxidation, Te loss | [11, 22, 25, 46, 100, 125] |
| **Flash / Rapid Routes (TIFS–PAS, SG-RM)** | $1.15\text{–}1.97^*$ ($1.02\text{–}1.66^*$) | $125\text{–}140$ / $80\text{–}95$ | Moderate-to-high texture; $\sim 5\times$ ZM toughness (TIFS) | Single-lab demonstrations; multi-lab replication pending | Specialized capital equipment; thermal/centrifugal field uniformity | [29, 31, 116, 119] |
| **Additive Manufacturing (DIW, SLM/LPBF)** | $0.90\text{–}1.20$ ($0.66\text{–}1.00$) | $80\text{–}110$ / $45\text{–}65$ | Near-net-shape; chip-free $0.2\times 0.2\;\mathrm{mm}^2$ SLM dicing | Sensitive to ink rheology (DIW) or scan energy/annealing (SLM) | Residual porosity (DIW), cracking/Te evaporation (SLM), lower $zT_{\mathrm{avg}}$ | [32–34, 55, 101, 102] |

*Note:* Asterisk ($^*$) reflects the super-gravity remelting record [31] awaiting independent multi-laboratory verification.

---

## 6. From Materials to Devices, Interfaces, and Long-Term Service

### 6.1 Coupled p–n Material-to-Device Efficiency Translation

The ultimate engineering test of any p-type BST breakthrough is the fraction of its thermodynamic ceiling realized in a working module. Crucially, however, single-leg test rigs measure p-leg conversion alone, whereas **p–n unicouples and multi-pair modules measure the coupled output of both p-type and n-type legs**. Evaluating a p–n module solely against the p-leg figure of merit $zT_{\mathrm{avg,p}}$ defines only an *apparent p-leg utilization ratio* ($\mathcal{U}_{\mathrm{p}} = \eta_{\mathrm{meas}}/\eta_{\mathrm{theo}}(zT_{\mathrm{avg,p}})$), which mathematically decreases whenever p-BST is upgraded while the partner n-leg stays fixed. To isolate true **device-level efficiency retention** cleanly from n-leg mismatch, we compute the standardized constant-property coupled ceiling $\eta_{\mathrm{theo,couple}}$ using $ZT_{\mathrm{couple}} \equiv zT_{\mathrm{avg,p}}$ for single-leg devices ($n = 2$) and the coupled average $ZT_{\mathrm{couple}} = \frac{1}{2}(zT_{\mathrm{avg,p}} + zT_{\mathrm{avg,n}})$ (or explicit author-reported couple $ZT$) for all 20 p–n couples and modules [158, 160]:

$$\eta_{\mathrm{theo,couple}} = \frac{T_{\mathrm{h}} - T_{\mathrm{c}}}{T_{\mathrm{h}}} \cdot \frac{\sqrt{1 + ZT_{\mathrm{couple}}} - 1}{\sqrt{1 + ZT_{\mathrm{couple}}} + T_{\mathrm{c}}/T_{\mathrm{h}}}, \qquad \mathcal{R}_{\eta,\mathrm{couple}} = \frac{\eta_{\mathrm{meas}}}{\eta_{\mathrm{theo,couple}}} \times 100\%$$

Where a study explicitly prints $zT_{\mathrm{avg,n}}$ (e.g., Nozariasbmarz Type II $0.84$ [52], Vaskuri MXene couple $\sim 1.12$ [128]), that exact value is used; where a study pairs p-BST with an unquantified commercial n-type $\mathrm{Bi}_2(\mathrm{Te,Se})_3$ leg, we propagate the physical sensitivity interval $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ (midpoint $0.80$; and $[1.00, 1.20]$, midpoint $1.10$, for hybrid n-$\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ legs [25, 96]). Following Kim et al. [158] and Snyder & Snyder [160], constant-property $\eta_{\mathrm{theo,couple}}$ serves as an apples-to-apples engineering reference across all 22 strictly verbatim-verified single-stage demonstrations (17 studies [24–26, 29, 31, 33, 52, 84, 88, 96, 122–128]; complete dataset with sensitivity bounds and $\mathcal{U}_{\mathrm{p}}$ in SI Table S3).

Figure 6a–c yields two sharp, physically consistent findings once p–n coupling is properly accounted for:

- **Genuine multi-pair scaling penalty survives across all n-leg sensitivity bounds:**
  - *Single-leg prototypes ($0.5\;\mathrm{pair}$, $n = 2$, exact p-leg) [84, 124]:* $\mathcal{R}_{\eta,\mathrm{couple}} = 67.0\%\text{–}67.9\%$ (reflecting non-negligible probe-lead thermal/electrical losses in single-bar rigs).
  - *p–n Unicouples ($1\;\mathrm{pair}$, $n = 3$) [52, 122]:* Median **85.4%** (range $83.9\%\text{–}90.2\%$; across $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$: $83.0\%\text{–}88.1\%$; combined $\le 1$-pair median $83.9\%$).
  - *Compact multi-pair modules ($2\text{–}8\;\mathrm{pairs}$, $n = 7$) [25, 26, 96, 123, 125, 127, 128]:* Median **68.8%** (IQR $60.0\%\text{–}73.7\%$; sensitivity $67.0\%\text{–}70.7\%$).
  - *Full-scale industrial modules ($17\text{–}127\;\mathrm{pairs}$, $n = 10$) [24, 29, 31, 33, 88, 126]:* Median **57.1%** (IQR $53.4\%\text{–}66.6\%$; sensitivity **$55.1\%\text{–}59.3\%$**) — a **28.3 percentage-point drop** relative to p–n unicouples (**Mann–Whitney $p = 0.0070$ identically across all three $zT_{\mathrm{avg,n}} = 0.70, 0.80, 0.90$ bounds**; all multi-pair $n = 17$ median **65.2%**, $p = 0.0070$ vs. unicouples and $p = 0.0310$ vs. all $\le 1$-pair prototypes).
- **Upgrading p-type BST genuinely improves coupled module efficiency retention:** Re-evaluating the four same-paper ZM $\to$ modified commercial module upgrades (71- and 127-pair architectures, arrows in Fig. 6b: Zheng 2017 [29], Deng 2018 [24], Qiu 2019 [33], Zhou 2025 [31]) under the proper coupled denominator shows that **3/4 upgrades actually *increase* true coupled retention by $+5.0\text{–}8.6\;\mathrm{pp}$** ($49.1\% \to 57.7\%$, $47.6\% \to 52.7\%$, and $65.2\% \to 70.3\%$; only SLM Ref. [33] edges down by $-2.1\;\mathrm{pp}$ from $69.2\% \to 67.0\%$), robustly across the entire $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ band. By contrast, their *apparent p-leg utilization* $\mathcal{U}_{\mathrm{p}}$ appears to decline only because fixed commercial n-type $\mathrm{Bi}_2(\mathrm{Te,Se})_3$ legs cap $ZT_{\mathrm{couple}}$. Thus, **two distinct levers govern module-level efficiency translation**: (i) multi-pair parasitic losses (contact resistance across $142\text{–}254$ junctions, substrate thermal drops $\Delta T_{\mathrm{leg}} < \Delta T_{\mathrm{ext}}$, and inter-leg radiative shunting) account for the $\approx 28\;\mathrm{pp}$ unicouple-to-full-scale retention drop; and (ii) un-upgraded n-type legs suppress the absolute coupled ceiling $ZT_{\mathrm{couple}}$. Above $523\;\mathrm{K}$, compatibility-matched segmented architectures (BST/GeTe or BST/half-Heusler) push unicouple efficiencies to $10\%\text{–}12\%$ [112, 113, 198].

![Fig. 6](figures_v4_en/Fig6_Device_Translation_and_Reliability_v4.pdf)

*Fig. 6. Coupled p–n efficiency retention across 22 single-stage BST power-generation demonstrations and protocol-separated service reliability benchmarks. (a) Measured single-stage conversion efficiency ($\eta_{\mathrm{meas}}$) versus operating temperature difference ($\Delta T$), grouped strictly into single-leg ($n = 2$), p–n unicouple ($n = 3$), compact ($2\text{–}8$ pairs, $n = 7$), and full-scale ($17\text{–}127$ pairs, $n = 10$) architectures overlaid with constant-property $ZT_{\mathrm{couple}}$ contours ($T_{\mathrm{c}} = 300\;\mathrm{K}$). (b) $\eta_{\mathrm{meas}}$ versus coupled theoretical ceiling $\eta_{\mathrm{theo,couple}}$ (horizontal error bars span $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ for unstated commercial n-BTS legs and $[1.00, 1.20]$ for hybrid n-$\mathrm{Mg}_3$ legs); arrows trace four same-paper ZM $\to$ modified commercial upgrades [24, 29, 31, 33], showing $+5.0\text{–}8.6\;\mathrm{pp}$ coupled retention gains in 3/4 cases. (c) Box-and-strip comparison of $\mathcal{R}_{\eta,\mathrm{couple}}$ with vertical sensitivity bars confirming a robust scaling penalty from p–n unicouples (median $85.4\%$) to full-scale modules (median $57.1\%$, Mann–Whitney $p = 0.0070$ across all n-leg bounds). (d) Performance retention versus test duration explicitly distinguishing isothermal aging, cyclic electrical testing, and thermal cycling/shock [54, 106, 110, 143, 146] ($\mathrm{Ni}_2\mathrm{P}$ [111] validated on n-type $\mathrm{Bi}_2\mathrm{Te}_3$).*

### 6.2 Single-Stage Peltier Microcooling

In thermoelectric refrigeration, maximum no-load temperature drop scales theoretically as $\Delta T_{\max} = \frac{1}{2} Z T_{\mathrm{c}}^2$, making $\Delta T_{\max}$ strongly sensitive to the hot-side heat-sink temperature $T_{\mathrm{h}}$: raising $T_{\mathrm{h}}$ from $300\;\mathrm{K}$ to $348\;\mathrm{K}$ increases $\Delta T_{\max}$ by $\approx 15\text{–}20\;\mathrm{K}$ for the exact same module [3, 10]. Comparing cooling reports without matching $T_{\mathrm{h}}$ therefore creates severe distortion. Figure 5e stratifies 11 verified single-stage BST cooling benchmarks strictly by $T_{\mathrm{h}}$:

- **Near-room-temperature heat sink ($T_{\mathrm{h}} = 298\text{–}303\;\mathrm{K}$):** Commercial ZM modules achieve $\Delta T_{\max} \approx 63\text{–}66\;\mathrm{K}$ (e.g., $63.1\;\mathrm{K}$ in Ref. [33]). Additive-manufactured SLM modules reach $61.8\;\mathrm{K}$ (micro-SLM) and $64.8\;\mathrm{K}$ (macro-SLM) [33]; advanced nanocomposite/textured 7-pair modules reach $64\text{–}70.1\;\mathrm{K}$ [10, 25, 123, 145]; and S. I. Kim et al. [16] reported $81\;\mathrm{K}$ at $T_{\mathrm{h}} = 300\;\mathrm{K}$ (Tier 3 bulk record awaiting independent multi-pair replication at $300\;\mathrm{K}$).
- **Elevated heat sink ($T_{\mathrm{h}} = 323\text{–}348\;\mathrm{K}$):** On the same A-HF microcooler device, Zhuang et al. [10] recorded $\Delta T_{\max}$ rising smoothly from $69.6\;\mathrm{K}$ ($T_{\mathrm{h}} = 298\;\mathrm{K}$) to $79.3\;\mathrm{K}$ ($323\;\mathrm{K}$) and **$89.3\;\mathrm{K}$ ($348\;\mathrm{K}$)**—exceeding the high-temperature cooling performance of commercial ZM coolers while maintaining $140\;\mathrm{MPa}$ flexural toughness. Similarly, Jin et al. [25] reported $\Delta T_{\max}$ increasing from $64\;\mathrm{K}$ ($298\;\mathrm{K}$) to $81\;\mathrm{K}$ ($347\;\mathrm{K}$) in a 7-pair module. For sub-ambient cryogenic cooling ($T_{\mathrm{h}} < 250\;\mathrm{K}$), Wang et al. [49] and Zhong et al. [50] showed that reducing Bi/Sb carrier density shifts the peak cooling figure of merit below $220\;\mathrm{K}$.

### 6.3 Diffusion Barriers, Contact Resistivity, and Thermal Cycling Reliability

Because long-term aging protocols vary widely and remain under-reported across the BST literature, interfacial durability is evaluated here as a **structured protocol-separated benchmark** (Fig. 6d and **Table 3**). Long-term service reliability at $450\text{–}550\;\mathrm{K}$ is governed less by bulk BST degradation than by **thermo-chemo-mechanical failure at the semiconductor/electrode interface** [103–105, 149, 150]. In commercial modules, electroplated Ni barriers inhibit Cu/Sn solder diffusion during near-room-temperature cooling, but under sustained power-generation heat ($523\;\mathrm{K}$), rapid Ni–Te interdiffusion grows brittle $\mathrm{NiTe}_2$/$\mathrm{Ni}_3\mathrm{Te}_2$ reaction layers and Kirkendall voids, escalating interfacial contact resistivity $\rho_c$ above $20\text{–}50\;\mu\Omega\cdot\mathrm{cm}^2$. Cao et al. [54] quantified this degradation directly on industrial excess-Te ZM modules under **isothermal aging ($1{,}000\;\mathrm{h}$ @ $523\;\mathrm{K}$)**, observing an **$8\%\text{–}12\%$ drop in $zT$ and $\sim 11\%$ rise in internal resistance $R_{\mathrm{in}}$** (Fig. 6d).

Over the past three years, rational metallurgical screening has transformed interface engineering across three distinct verification protocols:

- **Isothermal aging & rapid thermal shock ($\mathrm{Ti}/\mathrm{TiTe}_2$ and $\mathrm{Ni}_2\mathrm{SbTe}_2$):** Sun et al. [143] designed a loose-sintered $\mathrm{Ti}/\mathrm{TiTe}_2$ ohmic barrier on p-type BST achieving ultra-low $\rho_c < 2\;\mu\Omega\cdot\mathrm{cm}^2$, remaining below $5\;\mu\Omega\cdot\mathrm{cm}^2$ after $45\;\mathrm{days}$ ($1{,}080\;\mathrm{h}$) of isothermal aging at $523\;\mathrm{K}$, and sustaining a 7-pair module at $\eta = 6.2\%$ with negligible drift across $360\;\mathrm{h}$ and $30$ rapid thermal shocks. Miao et al. [110] applied coupled thermo-electric-mechanical screening to select **$\mathrm{Ni}_2\mathrm{SbTe}_2$ directly on p-type BST** (paired with $\mathrm{NiTe}_2$ on n-type legs), achieving $\eta = 7.1\%$ ($523/296\;\mathrm{K}$) and stable $200\;\mathrm{h}$ isothermal operation. Multi-layer $\mathrm{Co\text{–}P/Ni\text{–}P}$ [108], $\mathrm{Fe\text{–}Ni\text{–}Cr}$ stainless-alloy barriers [107], Ag-diffusion-modulated contacts [109], and self-optimized air-robust junctions [148] further broaden process compatibility. Notably, while Chen et al. [111] recently demonstrated an ultra-stable $\mathrm{Ni}_2\mathrm{P}$ phosphide barrier with minimal reaction growth, that validation was performed specifically on **n-type $\mathrm{Bi}_2\mathrm{Te}_3$**; direct transferability and $\rho_c$ stability on Sb-rich p-type BST remain to be experimentally established.
- **Cyclic electrical measurement ($\mathrm{Ti}/\mathrm{Ni}$):** M. Liu et al. [106] systematically screened metal barriers for $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$, identifying $\mathrm{Ti}/\mathrm{Ni}$ as an optimal low-$\rho_c$ stack delivering $6.2\%$ single-leg efficiency ($506/298\;\mathrm{K}$) with stable output across $1{,}860$ cyclic measurements over $10\;\mathrm{days}$ (distinct from severe thermal-shock protocols).
- **Continuous thermal cycling via CTE matching (NTE-buffered interfaces):** Even a chemically inert barrier delaminates under thermal cycling if the coefficient of thermal expansion (CTE) mismatches across legs and electrodes. Yang et al. [146] recently incorporated negative-thermal-expansion (NTE) particles to match the CTE of a 2-pair $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2/\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ module, cutting interfacial thermal stress by **71%** and sustaining a record **$8.4\%$ efficiency ($\Delta T = 350\;\mathrm{K}$)** with virtually zero degradation across **$1{,}000\;\mathrm{h}$ ($42\;\mathrm{days}$) of continuous thermal cycling** (Fig. 6d).

### Table 3. Representative Single-Stage Coupled Device Translation and Protocol-Separated Interface Reliability Benchmarks

""" + t3_md + r"""

*Note:* All power-generation device rows are populated verbatim from our 22-pair single-stage device database; $^{\dagger}$denotes unstated commercial/BTS n-leg sensitivity midpoint $zT_{\mathrm{avg,n}} = 0.80$ ($[0.70, 0.90]$) or hybrid n-$\mathrm{Mg}_3$ midpoint $1.10$ ($[1.00, 1.20]$), with parentheses in $\mathcal{R}_{\eta,\mathrm{couple}}$ giving the full sensitivity range.

### 6.4 System-Level Pairing with n-type Legs, Tellurium Supply, and Sustainability

Two system-level constraints govern the ultimate commercial impact of p-type BST beyond individual leg optimization. First, **n-type leg pairing** is a binding ceiling on absolute module efficiency. Conventional textured n-type $\mathrm{Bi}_2(\mathrm{Te,Se})_3$ suffers stronger crystallographic anisotropy and severe donor-like degradation during powder processing, capping most commercial n-legs near $zT_{\mathrm{avg}} \approx 0.7\text{–}0.9$ [175, 177, 204–208] (although recent liquid-phase hot deformation [206], donor-like suppression [208], and textured micro-cooler designs [207] are narrowing this gap). Pairing p-type BST with high-$zT$ n-type $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ ($zT_{\mathrm{avg}} \approx 1.1\text{–}1.3$) unlocks $7.0\%\text{–}8.4\%$ module efficiencies [6, 25, 96, 144, 146, 202, 203], provided air-stable encapsulation and CTE-matched electrodes bridge the mechanical mismatch between the two families.

Second, **tellurium scarcity, cost-per-watt (\$/W), and end-of-life circularity** constrain deployment scale [209–212, 215]. Tellurium is recovered almost exclusively as a byproduct of electrolytic copper refining, with crustal abundance comparable to platinum ($\approx 1\;\mathrm{ppb}$) and acute price elasticity under competition from CdTe photovoltaics [211, 212, 215]. Techno-economic analyses by Yee et al. [210] and LeBlanc et al. [209] demonstrate that for waste-heat power generation, heat-exchanger and substrate costs frequently rival semiconductor material costs, making **miniaturized leg heights ($0.3\text{–}1.0\;\mathrm{mm}$) with ultra-low $\rho_c$ ($<5\;\mu\Omega\cdot\mathrm{cm}^2$)** and **kerf-free fabrication (dicing-free sintering [126] or additive manufacturing [33, 102])** far more effective at reducing \$/W and Te mass intensity than chasing marginal $zT_{\max}$ gains above $1.5$. Simultaneously, developing closed-loop Te/Bi recovery from spent modules and advancing Te-free alternatives (e.g., $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ / $\mathrm{MgAgSb}$ [213, 214]) provide strategic resilience for gigawatt-scale thermal harvesting.

---

## 7. Reporting Standards and Dual-Track Outlook

### 7.1 Constructive Characterization and Reporting Standards

International round-robin studies have established that combined measurement uncertainties in $zT$ routinely reach $\pm 10\%\text{–}15\%$ across well-equipped laboratories even on homogeneous isotropic standards [35–37]. In strongly anisotropic, multi-phase BST polycrystals, unreported measurement axes, unverified specific heat $C_p(T)$, and unexamined Lorenz assumptions can easily introduce systematic biases comparable to—or larger than—the claimed material gain. Rather than erecting burdensome barriers to publication, adopting the five lightweight, **constructive reporting standards summarized in Table 4** will rapidly accelerate cross-laboratory reproducibility and industrial adoption from laboratory pellets to service-ready modules.

### Table 4. Constructive Characterization and Reporting Checklist for p-type BST Authors and Referees

| Reporting Dimension | Minimum Reporting Requirement | Quantitative Target / Diagnostic Check | Primary Confounding Pitfall Mitigated |
| :--- | :--- | :--- | :--- |
| **Axis & Endpoint Reporting** | State exact axis ($\parallel$ or $\perp$ pressing/growth/field) for $S, \sigma, \kappa_{\mathrm{tot}}$ on matched cuts; report Lotgering $F$ | Report matched $zT_{\mathrm{RT}}$ ($300 \pm 5\;\mathrm{K}$), window $zT_{\mathrm{avg}}$, and algebraic $S^2\sigma T/\kappa$ closure within $\pm 5\%$ | Cross-axis $zT$ inflation ($25\%\text{–}60\%$) and peak-shift bias ($+10.1\%$ gap) |
| **Thermal Decomposition** | Report raw $\kappa_{\mathrm{tot}}(T)$, measured $\rho$, and explicit $C_p(T)$ method (DSC vs. Dulong–Petit) | Label $\kappa_{\mathrm{tot}} - L\sigma T$ as $\kappa_{\mathrm{res}}$; verify $\Delta\kappa_{\mathrm{res}}$ at both $L_{\mathrm{SPB}}$ and $f = 0.75$ when $\kappa_{\mathrm{e}}/\kappa_{\mathrm{tot}} > 0.35$ | Over-attributed $\kappa_{\mathrm{lat}}$ drops from inelastic Lorenz suppression ($f \approx 0.70\text{–}0.80$) |
| **Mechanical & Batch Readiness** | State billet dimensions ($\varnothing \ge 20\;\mathrm{mm}$), $\ge 2\text{–}3$ batch spread, spatial $S$/$\sigma$ uniformity, and strength | Flexural $\ge 100\;\mathrm{MPa}$ or compressive $\ge 150\;\mathrm{MPa}$; chip-free micro-dicing ($\le 0.4\;\mathrm{mm}$) for cooling | Unscalable lab pellets, wafer chipping, and multi-leg resistance scatter |
| **Device Translation Metrics** | Separate single-leg, unicouple, and $N$-pair modules; print both $zT_{\mathrm{avg,p}}$ and $zT_{\mathrm{avg,n}}$, leg geometry, and exact $(T_{\mathrm{c}}, T_{\mathrm{h}})$ | Report $\eta_{\mathrm{meas}}$ alongside coupled $\eta_{\mathrm{theo,couple}}$ and $\mathcal{R}_{\eta,\mathrm{couple}}$ (target $\ge 70\%$ full-scale); specify $T_{\mathrm{h}}$ for $\Delta T_{\max}$ | Conflating p-leg utilization with coupled retention ($85.4\%$ unicouple vs. $57.1\%$ full-scale) |
| **Interface & Aging Protocols** | Specify p- vs. n-side barrier chemistry; measure $\rho_c$ before and after aging; separate isothermal aging, cyclic testing, and thermal shock | Initial & aged $\rho_c < 10\;\mu\Omega\cdot\mathrm{cm}^2$; $\Delta R_{\mathrm{in}}$ and $\Delta\eta$ drift $< 5\%$ after $\ge 200\text{–}1{,}000\;\mathrm{h}$ @ $T_{\mathrm{h}}$ | Ni–Te interdiffusion degradation ($-8\%\text{–}12\%$ $zT$ @ $1{,}000\;\mathrm{h}$) and CTE delamination |

### 7.2 Dual-Track Engineering Roadmap

A core conclusion of our lab-to-device translation analysis is that **no single p-type BST composition or microstructure is optimal for both refrigeration and power generation**. Figure 7a maps this fundamental thermodynamic split quantitatively on the operating-temperature versus room-temperature Seebeck ($T\text{–}S_{\mathrm{RT}}$) plane (with approximate hole density $p_{\mathrm{H}}$ on the right axis) using exclusively **strict Tier 1 and Tier 2 benchmarks** (deliberately excluding Tier 3 axis-unreported records from recommended targets): lightly doped compositions optimized for near-room-temperature cooling ($S_{\mathrm{RT}} = 215\text{–}250\;\mu\mathrm{V\,K}^{-1}$, $p_{\mathrm{H}} \approx 1.2\text{–}2.2 \times 10^{19}\;\mathrm{cm}^{-3}$; e.g., Tier 1 C. Li 2020 [22], Tier 1 W. Zhao 2024 [26], and Tier 2 A-HF microcooler Zhuang 2024 [10]) peak below $350\;\mathrm{K}$ and suffer bipolar roll-off above $373\;\mathrm{K}$, whereas heavily acceptor-doped power-generation alloys ($S_{\mathrm{RT}} = 160\text{–}205\;\mu\mathrm{V\,K}^{-1}$, $p_{\mathrm{H}} \approx 2.5\text{–}4.8 \times 10^{19}\;\mathrm{cm}^{-3}$; e.g., Tier 1 Shin 2018 [68], Lee 2022 [62], H. Qin 2022 [57]) sustain high $zT$ out to $450\text{–}523\;\mathrm{K}$ at the cost of reduced room-temperature performance. Figure 7b synthesizes the **lab-to-device retention scorecard** across all five translation stages—strictly separating isothermal aging from thermal cycling/shock in full compliance with Table 4. Future research and industrial deployment should therefore split explicitly into a **Dual-Track Roadmap**:

![Fig. 7](figures_v4_en/Fig7_Dual_Track_Roadmap_v4.pdf)

*Fig. 7. Quantitative Dual-Track Operating Window Map (strict Tier 1–2 benchmarks only) and Lab-to-Device Gain-Retention Scorecard for p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$. (a) Operating and peak-efficiency temperature ($T$, $220\text{–}545\;\mathrm{K}$) versus room-temperature Seebeck coefficient ($S_{\mathrm{RT}}$, left axis) and approximate hole concentration ($p_{\mathrm{H}}$, right axis), delineating the mutually exclusive design envelopes of **Track A (Near-RT Peltier Cooling, $250\text{–}320\;\mathrm{K}$)** and **Track B (Mid-to-Low-T Power Generation, $300\text{–}523\;\mathrm{K}$)** across 41 verified ambient bulk studies (gray dots) and six strict Tier 1 benchmarks [22, 25, 26, 57, 62, 68]. (b) Unified lab-to-device retention scorecard contrasting quantitative attenuations in RT endpoint fidelity ($+23.1\%$ peak $\to$ $+11.8\%$ matched RT), Lorenz robustness ($4/10$ robust vs. $10/10$ SPB-claimed), and coupled module efficiency ($85.4\%$ p–n unicouple $\to$ $57.1\%$ full-scale) against engineering gains in flexural toughness ($35 \to 140\;\mathrm{MPa}$) and protocol-separated interfacial stability (isothermal aging: $88\%\text{–}92\%$ Ni vs. $>98\%$ $\mathrm{Ti}/\mathrm{TiTe}_2$; thermal cycling/shock: $>98\%$ NTE & $\mathrm{Ti}/\mathrm{TiTe}_2$).*

- **Track A — Near-Room-Temperature Peltier Cooling ($250\text{–}320\;\mathrm{K}$; Governed Primarily by Axis-Matched RT Fidelity, Micro-Leg Mechanics, and Low-$\rho_c$ Contacts):** Target compositions near $x = 0.45\text{–}0.52$ ($S_{\mathrm{RT}} \approx 215\text{–}250\;\mu\mathrm{V\,K}^{-1}$, $p_{\mathrm{H}} \approx 1.2\text{–}2.2 \times 10^{19}\;\mathrm{cm}^{-3}$) delivering **axis-matched Tier 1/2 $zT_{\mathrm{RT}} \ge 1.35\text{–}1.50$** (verified strictly at $295\text{–}305\;\mathrm{K}$, building on benchmarks such as C. Li 2020 [22], W. Zhao 2024 [26], Zhuang 2024 [10], and Jin 2024 [25]). Because micro-coolers require dense arrays of sub-$0.4\;\mathrm{mm}$ legs operating at high heat flux ($>50\;\mathrm{W\,cm}^{-2}$), the decisive engineering levers are **A-HF/hot-extrusion toughening ($\sigma_{\mathrm{flex}} \ge 100\text{–}140\;\mathrm{MPa}$)** or **chip-free SLM/dicing-free processing**, paired with ultra-low contact resistance ($\rho_c < 2\;\mu\Omega\cdot\mathrm{cm}^2$) and high-texture n-type $\mathrm{Bi}_2(\mathrm{Te,Se})_3$ or $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ legs to push commercial single-stage $\Delta T_{\max}$ beyond $72\text{–}78\;\mathrm{K}$ at $T_{\mathrm{h}} = 300\;\mathrm{K}$.
- **Track B — Mid-to-Low-Temperature Power Generation ($300\text{–}523\;\mathrm{K}$; Governed Across the Full Lab-to-Device Pathway):** Target Sb-rich, deep-level/aliovalently doped compositions near $x = 0.35\text{–}0.45$ ($S_{\mathrm{RT}} \approx 160\text{–}205\;\mu\mathrm{V\,K}^{-1}$, $p_{\mathrm{H}} \approx 2.5\text{–}4.8 \times 10^{19}\;\mathrm{cm}^{-3}$) with Lorenz-robust semi-coherent nanoinclusions or coherent nanotwins delivering **$zT_{\mathrm{avg}} \ge 1.35\text{–}1.50$ across $300\text{–}500\;\mathrm{K}$**. Closing the full-scale coupled retention gap from $57.1\%$ toward **$\mathcal{R}_{\eta,\mathrm{couple}} \ge 70\%\text{–}75\%$** in $>30$-pair modules requires co-engineering three non-material levers alongside BST: (i) raising partner n-leg $zT_{\mathrm{avg}}$ above $1.1$ (via advanced $\mathrm{Bi}_2(\mathrm{Te,Se})_3$ or CTE-matched $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$); (ii) replacing electroplated Ni with $\mathrm{Ti}/\mathrm{TiTe}_2$, $\mathrm{Ni}_2\mathrm{SbTe}_2$, or NTE-buffered barriers validated separately under $\ge 1{,}000\;\mathrm{h}$ isothermal aging and $\ge 100$ thermal shocks; and (iii) minimizing Te mass intensity per watt through short-leg, kerf-free manufacturing and closed-loop recycling.

By aligning materials discovery directly with gain retention from laboratory characterization through module service, the p-type BST community can transition from chasing isolated single-temperature $zT_{\max}$ milestones to systematically converting its rich scientific breakthroughs into durable, high-efficiency commercial thermoelectric modules.

## Data and Code Availability

All curated quantitative databases (the 53-study full-curve digitized bulk core, the expanded 80-study verified bulk registry, the 22-pair coupled single-stage power-generation device database, the 11-point Peltier cooling dataset, the complete D1–D8 Lorenz sensitivity matrix, and the 219-entry Crossref-verified reference corpus) together with the Python analysis and figure-generation scripts are archived in the accompanying Supplementary Information and project repository and will be made openly available upon publication.

## Conflict of Interest

The authors declare no conflict of interest.

## References

"""
    return body + format_references() + "\n"


def build_si_markdown() -> str:
    d18_rows = []
    for _, r in df_d18.iterrows():
        n = int(r["N"])
        d18_rows.append(
            f"| **{r['denom']}** | {r['description']} | {n} | "
            f"{int(r['pass_common'])}/{n} ({100*r['pass_common']/n:.1f}%) | "
            f"{int(r['pass_full_asym_band'])}/{n} ({100*r['pass_full_asym_band']/n:.1f}%) | "
            f"{int(r['pass_directed_asym'])}/{n} ({100*r['pass_directed_asym']/n:.1f}%) | "
            f"{int(r['pass_mc_scenF'])}/{n} ({100*r['pass_mc_scenF']/n:.1f}%) | "
            f"{int(r['pass_joint'])}/{n} ({100*r['pass_joint']/n:.1f}%) |"
        )
    d18_tbl = "\n".join(d18_rows)

    g4_rows = []
    for _, r in df_g4c.iterrows():
        npairs = "0.5 (single-leg)" if r["n_pairs"] == 0.5 else f"{int(r['n_pairs'])}"
        n_str = "— (p-only)" if pd.isna(r["zT_avg_n_mid"]) else f"{r['zT_avg_n_mid']:.2f} [{r['zT_avg_n_lo']:.2f}–{r['zT_avg_n_hi']:.2f}]"
        r_str = f"**{r['ret_couple_mid']:.1f}%**" if abs(r["ret_couple_hi"] - r["ret_couple_lo"]) < 0.2 else f"**{r['ret_couple_mid']:.1f}%** [{r['ret_couple_lo']:.1f}–{r['ret_couple_hi']:.1f}%]"
        g4_rows.append(
            f"| {r['id']} | {r['study']} | `{r['doi']}` | {r['scale_tier']} ({npairs}) | "
            f"{r['zT_avg_p']:.2f} | {n_str} | {r['ZT_couple_mid']:.2f} | "
            f"{int(r['T_c'])}/{int(r['T_h'])} ({int(r['dT'])}) | {r['eta_meas']:.2f}% | "
            f"{r['eta_theo_couple_mid']:.2f}% | {r_str} | {r['apparent_p_util_pct']:.1f}% |"
        )
    g4_tbl = "\n".join(g4_rows)

    exp27 = df_bulk[df_bulk["cohort_origin"] == "v4_fulltext_expanded_27"]
    e27_rows = []
    for idx_e, (_, r) in enumerate(exp27.iterrows(), 1):
        ztc = f"{r['zT_max_ctrl']:.2f}" if pd.notna(r["zT_max_ctrl"]) else "—"
        ztm = f"{r['zT_max_mod']:.2f}" if pd.notna(r["zT_max_mod"]) else "—"
        zta = f"{r['zT_avg_mod']:.2f}" if pd.notna(r["zT_avg_mod"]) else "—"
        au = "Başar Boz" if str(r["first_author"]) == "Kilic" else str(r["first_author"])
        e27_rows.append(
            f"| E{idx_e:02d} | {au} ({int(r['pub_year'])}) | `{r['doi']}` | "
            f"{r['publisher']} | Tier {int(r['tier_num'])} | {r['mod_label']} | {ztc} $\\to$ {ztm} | {zta} |"
        )
    e27_tbl = "\n".join(e27_rows)

    pub53 = stats["bulk_cohort"]["publisher_53"]
    pub80 = stats["bulk_cohort"]["publisher_80"]
    all_pubs = sorted(pub80.keys(), key=lambda k: (-pub80[k], k))
    pub_rows = []
    for p in all_pubs:
        c53 = pub53.get(p, 0)
        c80 = pub80.get(p, 0)
        pub_rows.append(f"| {p} | {c53} ({100*c53/53:.1f}%) | {c80} ({100*c80/80:.1f}%) | {c80 - c53:+d} |")
    pub_tbl = "\n".join(pub_rows)

    return f"""# Supplementary Information

## From Peak $zT$ to Service-Ready Modules: Evaluating Gain Retention Across the Engineering Chain of p-type $\\mathrm{{Bi}}_x\\mathrm{{Sb}}_{{2-x}}\\mathrm{{Te}}_3$ Bulk Thermoelectrics

---

## S1. Systematic Literature Search Strategy, Cohort Division, and OA Sampling Disclosure

### S1.1 Search Queries and Inclusion Criteria

Literature retrieval combined three complementary channels (last updated April 2026):

1. **Primary Archive Search (Web of Science / OpenAlex / Crossref):**
   - Query String A (bulk materials): `("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "BiSbTe" OR "(Bi,Sb)2Te3" OR "bismuth antimony telluride") AND ("thermoelectric") AND ("p-type" OR "figure of merit" OR "zT") NOT ("thin film" OR "flexible" OR "PEDOT" OR "wearable")`
   - Query String B (devices & interfaces): `("BiSbTe" OR "(Bi,Sb)2Te3" OR "bismuth telluride") AND ("thermoelectric module" OR "conversion efficiency" OR "Peltier" OR "diffusion barrier" OR "contact resistivity")`
   - Query String C (targeted gap closure): explicit retrieval of 2005–2014 melt-spinning/point-defect classics, 2023–2026 Gold Open-Access full-text articles via EuropePMC XML and OpenAlex API, first-principles DFT studies, n-type pairing studies, and tellurium techno-economic/sustainability assessments.

2. **Explicit Division of the 53-Study Core vs. 80-Study Expanded Bulk Registry:**
   - **53-study full-curve digitized core:** Full temperature curves of $(S, \\sigma, \\kappa_{{\\mathrm{{tot}}}}, zT)$ were digitized for both control and modified specimens (verified within $\\pm 5\\%$ internal closure) and exclusively feed same-cohort RT/peak pairing ($n = 16$) and SPB/inelastic Lorenz recomputation ($n = 10$).
   - **27-study full-text expansion (total $N = 80$, 78 ambient-pressure bulk):** Verbatim scalar endpoints ($zT_{{\\max}}, T_{{\\max}}, zT_{{\\mathrm{{avg}}}}$, axis) were extracted from full texts without full-curve $(S, \\sigma, \\kappa_{{\\mathrm{{tot}}}})$ digitization for both curves; thus these 27 studies expand peak-$zT$ evolution, Evidence Tier stratification, and publisher coverage checks. Because these 27 additions derive predominantly from Gold Open-Access full texts, the expanded 80-study bulk cohort improves Wiley ($3 \\to 11$) and Elsevier ($1 \\to 4$) representation but still carries open-access sampling bias rather than representing a publisher-unbiased census.

### S1.2 Publisher Distribution Expansion (Table S1)

| Publisher | Full-Curve Digitized Core ($N = 53$) | Expanded Verified Bulk Cohort ($N = 80$) | Net Expansion |
| :--- | :---: | :---: | :---: |
{pub_tbl}
| **Total** | **53 (100.0%)** | **80 (100.0%)** | **+27** |

Across the **219 outer-ring references**, publisher distribution is broadly balanced: Elsevier (48, 21.9%), Wiley (44, 20.1%), ACS (25, 11.4%), Nature Portfolio (18, 8.2%), RSC (17, 7.8%), Springer (13, 6.0%), MDPI (12, 5.5%), AAAS (11, 5.0%), AIP (8, 3.7%), APS (7, 3.2%), OUP (3, 1.4%), IOP (3, 1.4%), and other publishers (10, 4.6%).

---

## S2. Full Measurement-Fidelity and RT/Peak Statistical Sensitivity Summary

| Cohort Specification | $n$ | Own-Peak Gain [BCa 95% CI] | Matched-RT Gain [BCa 95% CI] | Paired Ratio Gain [BCa 95% CI] | Peak $>$ RT Count | Paired Wilcoxon $p$ | $\\Delta T_{{\\max}}$ vs. Gap Spearman $\\rho$ ($p$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Primary Tier 1 same-cohort** | **16** | **+23.14%** [+10.63%, +30.31%] | **+11.81%** [-5.95%, +22.58%] | **+10.13%** [+4.03%, +19.54%] | **12/16** | **0.0092** | **0.872** ($1.09\\times 10^{{-5}}$) |
| Sensitivity 1: Excl. high-T nanotwin (Ref. [57]) | 15 | +27.22% [+21.59%, +33.59%] | +17.75% [+8.79%, +27.14%] | +8.04% [+2.78%, +16.59%] | 11/15 | 0.0181 | 0.856 ($4.68\\times 10^{{-5}}$) |
| Sensitivity 2: Excl. 3 left-edge $300\\;\\mathrm{{K}}$ baselines (Refs. [62, 64, 88]) | 13 | +22.13% [+7.03%, +31.19%] | +15.96% [-9.11%, +27.83%] | +5.32% [+1.15%, +16.12%] | 9/13 | 0.0681 | 0.772 ($1.99\\times 10^{{-3}}$) |
| Sensitivity 3: Leave-one-out check excl. Ref. [84] | 15 | +23.24% [+9.99%, +31.00%] | +11.96% [-6.83%, +23.49%] | +10.08% [+3.60%, +19.96%] | 11/15 | 0.0181 | 0.843 ($7.79\\times 10^{{-5}}$) |

---

## S3. Full Inelastic Lorenz-Number Sensitivity Matrix (Denominators D1–D8, Table S2)

| Denom. | Cohort Definition | $N$ | Common Scaling | Full Asym. Band ($|\\Delta f|\\le 0.15$) | Directed Asym. Band | Monte Carlo Scen. F ($P\\ge 0.80$) | Joint Pass |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
{d18_tbl}

*Boundary-study note (D7):* Within D7 ($N = 10$), the four studies passing common scaling and the joint criterion are C. Li et al. [22], Shin et al. [68], W. Zhao et al. [26], and Park et al. [92]. Under the unconstrained asymmetric band, C. Li et al. [22] reaches $-14.37\\%$ at $(f_{{\\mathrm{{ctrl}}}} = 1.00, f_{{\\mathrm{{mod}}}} = 0.85)$—resulting in 3/10 unconstrained passes—and returns to pass (4/10) under the mobility-directed constraint ($\\mu_{{\\mathrm{{H}}}}$ drops $266.2 \\to 258.3\\;\\mathrm{{cm}}^2\\,\\mathrm{{V}}^{{-1}}\\,\\mathrm{{s}}^{{-1}}$).

---

## S4. Complete Coupled Single-Stage Power-Generation Dataset ($N = 22$ Pairs, Table S3)

Coupled theoretical ceilings $\\eta_{{\\mathrm{{theo,couple}}}}$ use $ZT_{{\\mathrm{{couple}}}} \\equiv zT_{{\\mathrm{{avg,p}}}}$ for single-leg devices and $ZT_{{\\mathrm{{couple}}}} = \\frac{{1}}{{2}}(zT_{{\\mathrm{{avg,p}}}} + zT_{{\\mathrm{{avg,n}}}})$ for all p–n couples/modules, with explicit sensitivity bounds ($zT_{{\\mathrm{{avg,n}}}} \\in [0.70, 0.90]$ for unstated commercial/BTS n-legs; $[1.00, 1.20]$ for hybrid $\\mathrm{{Mg}}_3(\\mathrm{{Bi,Sb}})_2$ n-legs). The p-leg-only metric $\\mathcal{{U}}_{{\\mathrm{{p}}}} = \\eta_{{\\mathrm{{meas}}}}/\\eta_{{\\mathrm{{theo}}}}(zT_{{\\mathrm{{avg,p}}}})$ is reported alongside solely as *apparent p-leg utilization* for transparency.

| ID | Study | DOI | Architecture Tier (Pairs) | $zT_{{\\mathrm{{avg,p}}}}$ | $zT_{{\\mathrm{{avg,n}}}}$ [Bounds] | $ZT_{{\\mathrm{{couple}}}}$ | $T_{{\\mathrm{{c}}}}/T_{{\\mathrm{{h}}}}$ ($\\Delta T$, K) | $\\eta_{{\\mathrm{{meas}}}}$ | $\\eta_{{\\mathrm{{theo,couple}}}}$ | $\\mathcal{{R}}_{{\\eta,\\mathrm{{couple}}}}$ [Bounds] | Apparent $\\mathcal{{U}}_{{\\mathrm{{p}}}}$ |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
{g4_tbl}

*Coupled statistical summary (midpoint $zT_{{\\mathrm{{avg,n}}}} = 0.80$ for unstated n-BTS):* Single-leg ($n = 2$): $67.0\\%\\text{{–}}67.9\\%$; p–n Unicouple ($n = 3$): median **$85.4\\%$** (sensitivity $83.0\\%\\text{{–}}88.1\\%$); All multi-pair ($n = 17$): median **$65.2\\%$** (IQR $54.3\\%\\text{{–}}69.2\\%$, sensitivity $62.2\\%\\text{{–}}67.9\\%$; Mann–Whitney vs. unicouple $p = 0.0070$ across all bounds); Compact 2–8 pairs ($n = 7$): median **$68.8\\%$**; Full-scale 17–127 pairs ($n = 10$): median **$57.1\\%$** (IQR $53.4\\%\\text{{–}}66.6\\%$, sensitivity $55.1\\%\\text{{–}}59.3\\%$; Mann–Whitney vs. unicouple **$p = 0.0070$** across all bounds; vs. all $\\le 1$-pair $p = 0.0127$, range $0.0027\\text{{–}}0.0400$). Same-paper commercial upgrades under $\\mathcal{{R}}_{{\\eta,\\mathrm{{couple}}}}$: Zheng 2017 $+8.6\\;\\mathrm{{pp}}$ ($49.1\\% \\to 57.7\\%$), Deng 2018 $+5.1\\;\\mathrm{{pp}}$ ($47.6\\% \\to 52.7\\%$), Zhou 2025 $+5.0\\;\\mathrm{{pp}}$ ($65.2\\% \\to 70.3\\%$), Qiu 2019 $-2.1\\;\\mathrm{{pp}}$ ($69.2\\% \\to 67.0\\%$).

---

## S5. Summary of the 27 Full-Text-Verified Bulk Expansion Studies (Table S4)

| ID | Study | DOI | Publisher | Evidence Tier | Modified Composition | $zT_{{\\max}}$ (ctrl $\\to$ mod) | $zT_{{\\mathrm{{avg,mod}}}}$ |
| :--- | :--- | :--- | :--- | :---: | :--- | :---: | :---: |
{e27_tbl}

---

## S6. Provenance Resolution and Anonymized Metrological Notes

1. **Boundary and cell-level reconciliation notes:**
   - *H. Qin et al. (2022) [Ref. 57]:* Author-reported $zT_{{\\mathrm{{avg}}}} = 1.07$ ($303\\text{{–}}523\\;\\mathrm{{K}}$); trapezoidal integration of digitized curve points yields $0.895$.
   - *Lee et al. (2022) [Ref. 62]:* Abstract states $zT_{{\\mathrm{{avg}}}} = 1.24$ for $\\mathrm{{Cu}}_{{0.05}}$, whereas Fig. 7b reports $1.232$ for $\\mathrm{{Cu}}_{{0.03}}$ and $1.183$ for $\\mathrm{{Cu}}_{{0.05}}$; at $300\\;\\mathrm{{K}}$ it occupies Quadrant IV of Fig. 4a.
   - *Deng et al. (2018) [Ref. 24]:* At $300\\;\\mathrm{{K}}$, digitized curve $zT$ indicates $+5.4\\%$ while algebraic closure gives $-4.3\\%$ (within $\\pm 5\\%$ tolerance); peak $zT$ ($1.40$) and 71-pair module ($5.0\\%$) are unaffected.
   - *Tanvir et al. (2024) [Ref. 55] and Bai et al. (2022) [Ref. 74]:* Excluded from the 78-study ambient-pressure bulk cohort because Ref. [55] evaluates a printed thick film and Ref. [74] evaluates bulk BST under $1.8\\;\\mathrm{{GPa}}$ hydrostatic pressure.
   - *Candolfi et al. (2025) [Ref. 39]:* Direct 14 T magneto-thermal Lorenz measurements were performed on two polycrystalline **$\\mathrm{{Bi}}_{{0.4}}\\mathrm{{Sb}}_{{1.6}}\\mathrm{{Te}}_3$** samples: a conventionally crushed/SPS reference sample (Ref) and a melt-spun/SPS sample (MS), confirming inelastic Lorenz suppression ($f \\approx 0.70\\text{{–}}0.80$).
2. **Anonymized reporting-gap aggregates:** Across the 80-study bulk cohort, 30/80 studies omit or leave ambiguous measurement axes (Tier 3), and 4/80 exhibit cross-axis pairing or $>5\\%$ internal figure–text discrepancies (Tier 4).
"""


def main():
    full_ms = build_manuscript()
    si_md = build_si_markdown()

    body_part, _ = full_ms.split("## References", 1)
    cited = set()
    for m in re.finditer(r"\[(\d+(?:[–\-]\d+)?(?:,\s*\d+(?:[–\-]\d+)?)*)\]", body_part):
        for chunk in re.split(r",\s*", m.group(1)):
            if "–" in chunk or "-" in chunk:
                a, b = re.split(r"[–\-]", chunk)
                for k in range(int(a), int(b) + 1):
                    cited.add(k)
            else:
                cited.add(int(chunk))

    expected = set(range(1, 220))
    missing = sorted(expected - cited)
    undef = sorted(cited - expected)
    bad_pt_ms = [m for m in re.findall(r"\b[Pp]-[Tt]ype\b", full_ms) if m != "p-type"]
    bad_pt_si = [m for m in re.findall(r"\b[Pp]-[Tt]ype\b", si_md) if m != "p-type"]
    visible_ms = re.sub(r"\(figures_v4_en/[^)]+\)", "", body_part)
    int_ids_ms = re.findall(r"\b(?:P\d{3}|v[34])\b", visible_ms)
    int_ids_si = re.findall(r"\b(?:P\d{3}|v[34])\b", si_md)

    print(f"EN Citations: {len(cited)} / 219 | Undefined: {undef} | Uncited: {missing}")
    print(f"Bad p-type: MS={len(bad_pt_ms)}, SI={len(bad_pt_si)} | Internal IDs: MS={int_ids_ms}, SI={int_ids_si}")
    assert len(undef) == 0 and len(missing) == 0
    assert len(bad_pt_ms) == 0 and len(bad_pt_si) == 0
    assert len(int_ids_ms) == 0 and len(int_ids_si) == 0

    (ROOT / "BST_Review_v4_EN_Manuscript.md").write_text(full_ms, encoding="utf-8")
    (ROOT / "BST_Review_v4_EN_SI.md").write_text(si_md, encoding="utf-8")
    print("Wrote pre-renumbered EN manuscript & SI cleanly!")


if __name__ == "__main__":
    main()
