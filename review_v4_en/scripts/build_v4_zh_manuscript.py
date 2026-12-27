#!/usr/bin/env python3
"""
Generate the complete, publication-grade Chinese v4 review manuscript
(BST_Review_v4_ZH_Manuscript.md) in 1-to-1 data parity with the finalized
English v4 manuscript (BST_Review_v4_EN_Manuscript.md):
- Programmatically constructs Table 1 (from v4_bulk_paired_80.csv) and Table 3
  (from v4_g4_device_22.csv), guaranteeing 100% zero data drift.
- Includes Box 1 (competing reviews), Tables 1–4 (including constructive reporting checklist Table 4),
  all 7 redesigned figures with bilingual captions, 5 display equations, and all 219
  Crossref-verified references.
- Enforces strict programmatic assertions:
    * 219/219 exact citation coverage (0 undefined, 0 uncited)
    * 0 internal database IDs (P001, P204, P245, P251, ...) or draft tags (v3, v4)
    * 0 uppercase 'P-type' / 'P-Type' / 'P型'
"""
import json
import re
from pathlib import Path
import pandas as pd

ROOT = Path("/Users/juleyau/code/综述/review_v4_en")
DATA = ROOT / "data"

refs_raw = json.loads((DATA / "v4_outer_refs.json").read_text(encoding="utf-8"))
ref_by_num = {r["num"]: r for r in refs_raw}
df_bulk = pd.read_csv(DATA / "v4_bulk_paired_80.csv")
df_g4c = pd.read_csv(DATA / "v4_g4_device_22_coupled.csv")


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


def fmt_dir_zh(d_raw: str) -> str:
    m = {
        "perp_press": r"$\perp$ 压制",
        "perp_to_press": r"$\perp$ 压制",
        "par_press": r"$\parallel$ 压制",
        "parallel_to_press": r"$\parallel$ 压制",
        "par_growth": r"$\parallel$ 成形",
        "isotropic_verified": "各向同性",
        "unspecified": "未明示",
    }
    return m.get(str(d_raw), str(d_raw))


def get_bulk_row(ref_num: int) -> pd.Series:
    doi = ref_by_num[ref_num]["doi"].lower()
    m = df_bulk[df_bulk["doi"].str.lower() == doi]
    assert len(m) >= 1, f"Ref [{ref_num}] not found in CSV!"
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


def build_table1_zh() -> str:
    specs = [
        ("HDR", "**一、化学计量比与缺陷化学调控**"),
        ("REF_ZM", "Jiang 等 (2005) [8]", r"商用 $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$", "ZM",
         r"$\parallel$ 生长（对照）", r"$\sim 1.00$", r"$1.00$ ($300\;\mathrm{K}$)", r"$0.75$ ($300\text{–}500\;\mathrm{K}$)",
         r"$\sim 0.85$", r"工业基准；抗弯 $<40\;\mathrm{MPa}$ [9]"),
        (53,  "D. Liu 等 (2022) [53]",   r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{3.3}$（过量 Te）", "PBM–SPS", "", "", "", "Te 自补偿与本征缺陷调控"),
        (63,  "Qu 等 (2024) [63]",       r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 0.15\;\mathrm{wt}\%\;\mathrm{AgSbTe}_2$", "熔炼–SPS", "", "", "", "双极抑制与点缺陷散射协同"),
        (62,  "Lee 等 (2022) [62]",      r"$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 0.05\;\mathrm{wt}\%\;\mathrm{Cu}$", "水雾化–SPS", "", r"$^{\text{a}}$", "", r"室温位于 Q-IV；峰温上移 $+125\;\mathrm{K}$"),
        (64,  "Shi 等 (2021) [64]",      r"$\mathrm{Bi}_{0.48}\mathrm{Sb}_{1.52}\mathrm{Te}_3 + 0.3\;\mathrm{wt}\%\;\mathrm{AgBiSe}_2$", "熔炼–SPS", "", "", "", r"$\mu_{\mathrm{W}}$ 升至 $443$ 但室温 $zT$ 略降"),
        (126, "Thoravat 等 (2026) [126]", r"$(\mathrm{BST})_{0.995}(\mathrm{NaCl})_{0.005}$（免切割）", "BM–SPS", "", "", "", r"Wiley OA；31 对免切割器件 $3.4\%$"),

        ("HDR", "**二、纳米晶、共格孪晶与晶界位错阵列**"),
        (11,  "Poudel 等 (2008) [11]",   r"纳米晶 $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$", "BM–HP", "", "", "", "纳米块体奠基工作（对比商用锭）"),
        (38,  "Deng 等 (2018) [38]",     r"$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 25\;\mathrm{wt}\%$ Te（液相烧结）", "MS–LPS", "", "", "", r"文献 [16] 严格同向复现实验"),
        (16,  "S. I. Kim 等 (2015) [16]", r"$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 25\;\mathrm{wt}\%$ Te（液相烧结）", "MS–LPS", r"$^{\text{b}}$", "", "", r"致密晶界位错；$\Delta T_{\max}=81\;\mathrm{K}$ ($300\;\mathrm{K}$)"),
        (24,  "Deng 等 (2018) [24]",     r"$\mathrm{Bi}_{0.46}\mathrm{Sb}_{1.54}\mathrm{Te}_3 + 1.5\;\mathrm{at.}\%\;\mathrm{ZnTe}$", "MS–SPS", r"$^{\text{c}}$", "", "", r"同向位错钉扎；71 对器件 $\eta=5.0\%$"),
        (57,  "H. Qin 等 (2022) [57]",   r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{2.97}$（五层共格孪晶）", "LPS–HD", "", r"$^{\text{d}}$", "", r"室温位于 Q-III；高温峰值（$473\;\mathrm{K}$）与高强"),

        ("HDR", "**三、多尺度纳米复合与界面声子/能带调控**"),
        (68,  "Shin 等 (2018) [68]",     r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 8\;\mathrm{mol}\%\;\mathrm{FeTe}_2$", "BM–SPS", "", "", "", r"**洛伦兹稳健**（全 $f$ 区间 $\le -15\%$）"),
        (22,  "C. Li 等 (2020) [22]",    r"$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 0.15\;\mathrm{wt}\%\;\mathrm{Fe}_3\mathrm{O}_4$", "BM–SPS", "", "", "", r"**室温与洛伦兹标杆**（高基线室温增益 $+34\%$）"),
        (88,  "Tong 等 (2022) [88]",     r"$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 0.08\;\mathrm{wt}\%\;\mathrm{Cu}_8\mathrm{GeSe}_6$", "熔炼–SPS", "", "", "", r"17 对模块 $\eta = 5.3\%$ ($\Delta T = 250\;\mathrm{K}$)"),
        (25,  "Jin 等 (2024) [25]",      r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 0.5\;\mathrm{mol}\%\;\mathrm{CsPbI}_3$", "BM–SPS", "", "", "", r"2 对混合器件 $7.3\%$；制冷 $64\text{–}81\;\mathrm{K}$"),
        (26,  "W. Zhao 等 (2024) [26]",  r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 0.1\;\mathrm{mol}\%$ PW 团簇", "BM–SPS", "", "", "", r"**洛伦兹稳健**；2 对模块 $\eta = 6.0\%$"),
        (84,  "Tan 等 (2024) [84]",      r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 1\;\mathrm{mol}\%\;\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$", "熔炼–SPS", "", "", "", r"单腿器件 $\eta = 5.4\%$ ($\Delta T = 164\;\mathrm{K}$)"),
        (92,  "Park 等 (2026) [92]",     r"$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 0.01\;\mathrm{vol}\%$ 介孔 $\mathrm{SiO}_2$", "BM–SPS", "", "", "", r"**洛伦兹稳健**（$f=0.70$ 仍降 $-39\%$）"),
        (130, "Başar Boz 等 (2026) [130]", r"$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 0.55\;\mathrm{wt}\%\;\mathrm{Si}$", "BM–SPS", "", "", r"$^{\text{e}}$", r"Elsevier OA；$7.6\%$ 效率为公式估算（未入器件库）"),

        ("HDR", "**四、规模化织构重构与快速制备工艺**"),
        (29,  "Zheng 等 (2017) [29]",    r"TIFS–PAS $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$", "TIFS–PAS", "", "", "", r"$20\;\mathrm{min}$ 闪速合成；71 对器件 $5.2\%$"),
        (33,  "Qiu 等 (2019) [33]",      r"SLM 3D 打印退火 BST", "SLM", r"$^{\text{f}}$", "", "", r"$0.2\;\mathrm{mm}$ 微臂无崩边；127 对器件 $4.0\%$"),
        (10,  "Zhuang 等 (2024) [10]",   r"A-HF + $\mathrm{SiC}$ + 过量 Te BST", "A-HF 热锻", "", "", "", r"抗弯 $\sim 140\;\mathrm{MPa}$；$\Delta T_{\max}=89.3\;\mathrm{K}$ ($348\;\mathrm{K}$)"),
        (31,  "Zhou 等 (2025) [31]",     r"超重力重熔 BST", "SG–RM", r"$^{\text{g}}$", "", "", r"127 对器件 $6.4\%$；极低 $\kappa_{\mathrm{lat}}$ 待独立复现"),
    ]

    lines = [
        "| 研究工作（年份） | 组分与改性体系 | 制备工艺 | 测试方向与证据层级 | $zT_{\\mathrm{RT}}$ (对照 $\\to$ 改性) | $zT_{\\max}$ (对照 $\\to$ 改性, $T_{\\max}$) | $zT_{\\mathrm{avg}}$ (温区) | $\\kappa_{\\mathrm{res,RT}}$ ($\\mathrm{W\\,m}^{-1}\\mathrm{K}^{-1}$) | 计量溯源与评注 |",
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
        tier_str = f"{fmt_dir_zh(row['mod_elec_dir'])}，**Tier {int(row['tier_num'])}**{t_sup}"
        if rnum == 31:
            tier_str = r"$\parallel$ 超重力场，**Tier 2**" + t_sup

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


def build_table3_zh() -> str:
    g4_by_id = {r["id"]: r for _, r in df_g4c.iterrows()}

    def g4_row(did: str, study_ref: str, arch_leg: str, barrier: str, rc: str, g5_note: str):
        r = g4_by_id[did]
        if r["n_pairs"] == 0.5:
            zt_col = f"${r['zT_avg_p']:.2f}$（单腿）"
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
        "| 研究工作（年份） | 器件构型与 p/n 腿配对 | 阻挡层 / 界面 | $zT_{\\mathrm{avg,p/n}}$ ($ZT_{\\mathrm{couple}}$) | $T_{\\mathrm{c}} / T_{\\mathrm{h}}$ (K) | $\\eta_{\\mathrm{meas}}$ (%) | $\\mathcal{R}_{\\eta,\\mathrm{couple}}$ (%) | $\\rho_c$ ($\\mu\\Omega\\cdot\\mathrm{cm}^2$) | 器件溯源与老化验证 |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |",
        g4_row("D01", "Tan 等 (2024) [84]", r"单腿器件（$\mathrm{BST}+\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$）", "Ni / Cu", "—", "与 ZEM-3 同棒材直接测试"),
        g4_row("D02", "Chen 等 (2026) [124]", r"单腿器件（$\mathrm{BST}+0.5\;\mathrm{wt}\%\;\mathrm{SnSe}$）", "Cu / Ni", "—", r"有限元 $6.78\%$ vs. 实测 $6.47\%$ ($\Delta T=200\;\mathrm{K}$)"),
        g4_row("D05", "Nozariasbmarz 等 (2020) [52]", r"单对器件（Type II BST / BTS）", "Ni", "—", r"原文印刷 n 腿 $0.84$；$2.1\;\mathrm{W\,cm}^{-2}$"),
        g4_row("D03", "Xin 等 (2026) [122]", r"单对器件（$\mathrm{BST}+\mathrm{PbTiO}_3$ / BTS）", "Ni / Cu", "—", r"腿高 $13.5\;\mathrm{mm}$；$P_{\max} = 13.1\;\mathrm{mW}$"),
        g4_row("D06", "Jin 等 (2024) [25]", r"2 对混合模块（$\mathrm{BST}+\mathrm{CsPbI}_3$ / $\mathrm{Mg}_3(\mathrm{Sb,Bi})_2$）", "Ni / Fe", "—", r"混合 n-$\mathrm{Mg}_3$ 区间 $[1.0, 1.2]$；制冷 $64\text{–}81\;\mathrm{K}$"),
        g4_row("D11", "Li 等 (2026) [123]", r"7 对模块（$\mathrm{BST\text{-}Se}+\mathrm{ZnSb}$ / BTS）", "Ni", "—", r"发电+制冷双功能（制冷 $\Delta T_{\max} \approx 70\;\mathrm{K}$）"),
        g4_row("D15", "Zheng 等 (2017) [29]", r"71 对模块（TIFS BST / TIFS BTS）", "Ni", "—", r"对比 ZM $3.65\%$ ($\mathcal{R}_{\eta,\mathrm{couple}}=49.1\%$，$+8.6\;\mathrm{pp}$)"),
        g4_row("D17", "Deng 等 (2018) [24]", r"71 对模块（$\mathrm{MS\text{-}BST}+\mathrm{ZnTe}$ / ZM BTS）", "Ni", "—", r"对比 ZM $3.6\%$ ($\mathcal{R}_{\eta,\mathrm{couple}}=47.6\%$，$+5.1\;\mathrm{pp}$)"),
        g4_row("D19", "Qiu 等 (2019) [33]", r"127 对模块（SLM BST / ZM BTS）", "Ni", "—", r"对比 ZM $4.0\%$ ($\mathcal{R}_{\eta,\mathrm{couple}}=69.2\%$, $-2.1\;\mathrm{pp}$)"),
        g4_row("D21", "Zhou 等 (2025) [31]", r"127 对模块（SG-RM BST / ZM n-BT）", "Ni", "—", r"对比 ZM $4.2\%$ ($\mathcal{R}_{\eta,\mathrm{couple}}=65.2\%$, $+5.0\;\mathrm{pp}$)"),
        r"| Sun 等 (2023) [143] | 7 对模块（p-BST / n-BTS） | 疏松 $\mathrm{Ti}/\mathrm{TiTe}_2$ | — | $300 / 523$ | $6.2$ | — | $<2$ | 等温老化 $45\;\mathrm{d}$ @ $523\;\mathrm{K}$ ($\rho_c < 5$)；$360\;\mathrm{h}+30$ 次热震 |",
        r"| M. Liu 等 (2024) [106] | 单腿（$\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$） | Ti / Ni | — | $298 / 506$ | $6.2$ | — | $<10$ | 循环电测：$10\;\mathrm{d}$ 内完成 $1{,}860$ 次测量稳定 |",
        r"| Miao 等 (2025) [110] | 多对模块（p-BST / n-BTS） | $\mathrm{Ni}_2\mathrm{SbTe}_2$ (p) / $\mathrm{NiTe}_2$ (n) | — | $296 / 523$ | $7.1$ | — | $<5$ | 等温服役：$523\;\mathrm{K}$ 稳定运行 $200\;\mathrm{h}$ |",
        r"| Yang 等 (2026) [146] | 2 对 NTE 匹配模块（$\mathrm{BST}$ / $\mathrm{Mg}_3(\mathrm{Sb,Bi})_2$） | CTE 匹配 NTE 界面 | — | $300 / 650$ | $8.4$ | — | $<10$ | 热循环：热应力降 $71\%$；$1{,}000\;\mathrm{h}$ 循环几乎零衰减 |",
        r"| Cao 等 (2025) [54] | 工业 ZM（含 $3\;\mathrm{wt}\%$ 过量 Te） | 电镀 Ni | — | $300 / 523$ | — | — | 明显升高 | 等温 $1{,}000\;\mathrm{h}$ @ $523\;\mathrm{K}$：$zT$ 降 $8\%\text{–}12\%$、$R_{\mathrm{in}}$ 升 $\sim 11\%$ |",
        r"| Chen 等 (2026) [111] | 界面专题（**n 型 $\mathrm{Bi}_2\mathrm{Te}_3$**） | $\mathrm{Ni}_2\mathrm{P}$ | — | $523\;\mathrm{K}$ 老化 | — | — | $<5$ | 金属间化合物极薄；**向 p 型 BST 的迁移尚待验证** |",
    ]
    return "\n".join(rows)


def build_zh_manuscript() -> str:
    t1_md = build_table1_zh()
    t3_md = build_table3_zh()

    body = r"""# 从峰值 $zT$ 到服役级模块：p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 块体热电材料全工程链增益保留率评估综述

## 摘要

p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$（BST）是目前唯一实现大规模工业化应用的近室温帕尔帖制冷与中低温废热发电热电材料。近二十年来，纳米结构化、缺陷化学调控、晶界位错工程与非平衡快速烧结将实验室峰值热电优值（$zT_{\max}$）从商用区熔（ZM）基准（$\approx 1.0$）推升至 $1.4\text{–}1.97$。然而，商用器件迄今仍以 ZM 铸锭为主导，凸显了实验室材料峰值纪录与可靠工程模块之间的结构性鸿沟。为系统诊断性能增益在**从实验室峰值 $zT$ 到服役级模块的工程转化链条**中各环节的保留与衰减规律，本文将测量保真度、热导归因与耦合器件转化的**定量数据库评估**与规模化制造、界面服役可靠性的**结构化工程基准评估**有机结合：外环涵盖 219 篇经 Crossref 核验真实 DOI 的全景文献；内环包括 80 篇含同文未改性对照的块体配对数据库（其中 53 篇完整变温曲线数字化核心库用于室温/峰值与洛伦兹复算，27 篇开放获取全文核验扩充研究用于扩展峰值分布与证据层级覆盖）以及 22 组严格原文核验的单级发电效率配对器件数据库。全链条系统评估获得四项核心认识：在**测量规范与室温/峰值基准**方面，严格电/热同向单因素核心同群样本（$n = 16$，$295\text{–}305\;\mathrm{K}$）的各自峰值增益为 $+23.1\%$（95% CI：$+10.6\%$ 至 $+30.3\%$），而匹配室温增益降至 $+11.8\%$ 且其 95% 置信区间跨零（$-6.0\%$ 至 $+22.6\%$；参数配对 $t$ 检验 $p = 0.105$ 未达显著，非参数 Wilcoxon $p = 0.0386$ 呈边缘显著；配对峰/室比值差 $+10.1\%$，Wilcoxon $p = 0.0092$），其分化主要由载流子调控引发的峰温上移驱动（$\Delta T_{\max}$ 与增益差 Spearman $\rho = 0.872$）；在**热导归因与洛伦兹敏感性**方面，声称残余热导率（$\kappa_{\mathrm{res}}$）降幅 $\ge 15\%$ 的严格 Tier 1 研究中，有 4/10 在非弹性洛伦兹数缩放区间 $f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$ 内保持稳健（无约束非对称区间为 3/10）；在**规模化制造与力学强韧性**方面，各向异性热锻与闪烧将抗弯强度从 ZM 的 $<40\;\mathrm{MPa}$ 提升至 $85\text{–}140\;\mathrm{MPa}$，而激光选区熔化（SLM）的核心优势在于 $\sim 91\;\mathrm{MPa}$ 抗压强度（抗弯 $45\text{–}65\;\mathrm{MPa}$）及 $0.2\;\mathrm{mm}$ 微臂无崩边切割，但多批次重复性与大尺寸均匀性仍严重缺位；在**材料到器件的效率转化与长时服役可靠性**方面，以双腿耦合平均优值 $ZT_{\mathrm{couple}}$ 对应的理论效率 $\eta_{\mathrm{theo,couple}}$ 为基准（商用 n 型腿未明示者取 $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ 敏感性区间），p–n 单对原型保留率中位数达 **85.4%**（$n = 3$；单腿原型为 $67.0\%\text{–}67.9\%$，$n = 2$），而多对模块降至 **65.2%**（$n = 17$，Mann–Whitney $p = 0.0070$），17–127 对全尺寸模块进一步降至 **57.1%**（敏感性区间 $55.1\%\text{–}59.3\%$，全区间 $p = 0.0070$）；同时在 3/4 项同文商用模块升级中，真实耦合效率保留率反而提升 $+5.0\text{–}8.6\;\mathrm{pp}$，表明固定商用 n 型腿天花板而非改性 p-BST 失效是限制表观 p 腿利用率的主因。采用低接触电阻率（$\rho_c < 10\;\mu\Omega\cdot\mathrm{cm}^2$）的 $\mathrm{Ti}/\mathrm{TiTe}_2$、$\mathrm{Ni}_2\mathrm{SbTe}_2$ 或热膨胀系数匹配界面替代电镀 Ni，可在分协议评估下将等温老化与热循环稳定性拓展至 $200\text{–}1{,}000\;\mathrm{h}$。最后，本文提出建设性表征与报道规范清单，并构建了**近室温帕尔帖制冷（$250\text{–}320\;\mathrm{K}$）**与**中低温废热发电（$300\text{–}523\;\mathrm{K}$）**双轨工程路线图。

**关键词：**p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$；热电优值；材料—器件转化；测量保真度；洛伦兹数敏感性；规模化制备；耦合模块效率保留率；扩散阻挡层

## Abstract

p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ (BST) remains the sole solid-state thermoelectric material deployed at industrial scale for near-room-temperature Peltier cooling and low-grade waste-heat harvesting. Framing recent advances along **the lab-to-device translation pathway**—combining quantitative database evaluation (measurement fidelity, inelastic Lorenz sensitivity, and coupled device efficiency) with structured engineering benchmarking (scalable manufacturing and interfacial reliability) across 219 Crossref-verified references, 80 verified bulk paired studies (53 full-curve digitized core + 27 open-access full-text additions), and 22 single-stage power-generation demonstrations—this review evaluates gain retention across measurement fidelity ($+23.1\%$ own-peak vs. $+11.8\%$ matched-RT gain, 95% CI $-6.0\%$ to $+22.6\%$, paired $t$-test $p = 0.105$, Wilcoxon $p = 0.0386$; paired gap $+10.1\%$, $p = 0.0092$), inelastic Lorenz thermal attribution (4/10 Tier 1 studies robust across $f \in [0.70, 1.00]$; 3/10 unconstrained asymmetric), scalable mechanics ($85\text{–}140\;\mathrm{MPa}$ flexural in hot forging/flash sintering; $\sim 91\;\mathrm{MPa}$ compressive and chip-free $0.2\;\mathrm{mm}$ dicing in SLM), coupled p–n module efficiency retention ($85.4\%$ p–n unicouple vs. $57.1\%$ full-scale module, Mann–Whitney $p = 0.0070$ across all $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ bounds; $+5.0\text{–}8.6\;\mathrm{pp}$ coupled gain in 3/4 same-paper upgrades), and protocol-separated interface reliability ($\rho_c < 10\;\mu\Omega\cdot\mathrm{cm}^2$ over $200\text{–}1{,}000\;\mathrm{h}$), concluding with constructive reporting standards and a dual-track cooling versus power-generation roadmap.

**Keywords:** p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$; thermoelectric figure of merit; lab-to-device translation; measurement fidelity; Lorenz number sensitivity; scalable manufacturing; coupled module efficiency retention; diffusion barriers

---

## 1. 引言

固态热电（Thermoelectric, TE）技术可在无运动部件、无制冷剂和无噪声条件下实现热能与电能的直接相互转换，在光通信激光器控温、红外探测器制冷、核酸扩增热循环及低品位余热自供电传感等领域具有不可替代的工程价值 [1–5, 151–154]。自 1954 年 Goldsmid 与 Douglas 首次以 $\mathrm{Bi}_2\mathrm{Te}_3$ 实现固态帕尔帖制冷以来 [151]，历经七十余年发展，p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$（BST，$x \approx 0.4\text{–}0.5$）依然是 $200\text{–}500\;\mathrm{K}$ 温区唯一实现大规模商业化量产的 p 型热电半导体 [2, 159, 176]。即便近年来 n 型 $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ [6, 7, 144, 202, 203] 以及无碲硫族化合物 [213, 214] 进展迅速，当前国际上性能领先的近室温制冷与中低温发电器件几乎仍普遍采用 p 型 BST 作为配对 p 腿 [6, 25, 96, 146]。

自 2008 年 Poudel 等 [11] 与 Ma 等 [12] 通过高能球磨-热压（BM–HP）制备纳米晶 BST、将无量纲热电优值 $zT = S^2\sigma T / \kappa_{\mathrm{tot}}$ 在 $373\;\mathrm{K}$ 附近推升至 $\approx 1.4$（较商用区熔 ZM 铸锭基准 $zT \approx 0.95\text{–}1.05$ 提升约 $40\%$ [8, 9]）以来，p 型 BST 块体材料研究进入高速发展期。熔体旋甩（MS）[163–167]、本征点缺陷工程 [41, 42, 170–172]、过量 Te 液相烧结致密晶界位错阵列（$zT_{\max} \approx 1.86$）[16]、深能级与异价掺杂 [18–20]、多尺度纳米复合 [25–28, 75, 84, 122–125]、热变形/热锻再织构 [10, 15, 77, 78, 83] 以及超重力重熔（$zT_{\max} \approx 1.97$）[31] 等策略相继刷新实验室峰值纪录。然而，一个长期困扰产业界与学术界的现实矛盾是：商用帕尔帖制冷器与温差发电器（TEG）至今仍高度依赖室温 $zT \approx 1.0$ 的 ZM 或热挤压铸锭 [2, 13, 14, 54, 181, 183]。

2018–2025 年间已发表多篇高水平 $\mathrm{Bi}_2\mathrm{Te}_3$ 基热电综述与基准研究，从能带物理、缺陷化学、纳米复合、基准组分筛选与制备工艺等维度梳理了领域进展 [2–5, 75, 115, 176–183]；其中 Kumari 等 [115] 近期系统基准化了面向低温发电的 $\mathrm{Bi}_2\mathrm{Te}_3$ 参考组分及热压与 SPS 烧结的各向异性差异。如表 0（综述定位对比）所示，既有综述主要按材料改性机理或参考组分分章，尚未在统一配对基准下系统评估实验室材料增益在穿越测量各向异性、非弹性洛伦兹数模型敏感性、规模化力学加工、双腿耦合多对器件集成与分协议热服役全链条时的保留规律。

| 综述 / 基准研究（年份） | 核心覆盖范围 | 定量配对综合 | 各向异性与室温/峰温分离 | 非弹性洛伦兹数敏感性 | 放大制造与力学基准 | 耦合器件效率保留率与服役 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Hong 等 (2018) [180] | $\mathrm{Bi}_2\mathrm{Te}_3$ 物理基础与纳米结构 | 定性综述 | 定性提及 | 未评估 | 简要概述 | 模块进展定性汇总 |
| Witting 等 (2019, 2020) [176, 177] | p/n 型输运物理与 SPB 建模 | 文献输运数据集 | 深入分析各向异性 | 讨论 SPB $L(S)$ | 未覆盖 | 未覆盖 |
| Pei 等 (2020) [2] | 应用导向 $\mathrm{Bi}_2\mathrm{Te}_3$ 材料与器件 | 汇总峰值 $zT$ | 定性讨论 | 未评估 | 综述 ZM 与粉末冶金力学 | 效率与制冷代表成果汇总 |
| Shi 等 (2022) [178] | 近室温 p 型 $\mathrm{Bi}_2\mathrm{Te}_3$ 机理 | 汇总峰值 $zT$ | 定性区分室温与峰温 | 未评估 | 工艺路线简述 | 制冷与发电应用综述 |
| Zhuang 等 (2025) [75] | $\mathrm{Bi}_2\mathrm{Te}_3$ 纳米复合策略 | 复合体系峰值汇总 | 定性讨论 | 未评估 | 讨论复合力学增强 | 简要列举器件案例 |
| Wong 等 (2025) [179] | $\mathrm{Bi}_2\mathrm{Te}_3$ TEG 合成与应用 | 定性综述 | 未评估 | 未评估 | 制造工艺概述 | TEG 定性综述 |
| Kumari 等 (2025) [115] | 低温发电 $\mathrm{Bi}_2\mathrm{Te}_3$ 参考组分基准 | 参考合金筛选（HP vs. SPS） | 讨论 HP/SPS 烧结各向异性 | 未评估 | 烧结工艺对比 | 未覆盖 |
| **本综述（2026）** | **p 型 BST 从实验室 $zT$ 到服役模块全链条** | **53 篇全曲线 + 27 篇 OA 块体 & 22 组器件配对（219 篇文献）** | **严格 Tier 1–4；同群室温 vs. 峰温 CI 与 $p$ 值** | **全套 $f \in [0.70, 1.00]$ 统一/非对称/蒙特卡洛边界** | **结构化工艺 × 强度 × 微切割矩阵** | **耦合 $\mathcal{R}_{\eta,\mathrm{couple}}$ 单对 vs. 多对检验与分协议老化矩阵** |

为建设性地弥合材料突破与器件落地之间的断层，本文围绕一个统一的科学命题展开——**实验室 p 型 BST 块体的峰值 $zT$ 纪录，在从毫米级实验压片通往可靠热电器件的五个工程转化阶段中各自保留了多少增益？**我们沿**从实验室峰值 $zT$ 到服役级模块的工程转化链条**系统串联六个核心环节（图 1a）：

- **实验室报道峰值（Reported Peak $zT_{\max}$）：**文献报道的峰值 $zT_{\max}$ 及其峰值温度 $T_{\max}$；
- **测量规范与室温/峰值基准（定量评估）：**严格电/热同向测试条件下的真实增益，区分匹配室温（$295\text{–}305\;\mathrm{K}$）增益与因峰温上移（$T_{\max} > 350\;\mathrm{K}$）或跨向配对放大的表观峰值增益；
- **热导归因与洛伦兹敏感性（定量评估）：**在非弹性散射洛伦兹数缩放区间 $f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$ 下，残余热导率 $\kappa_{\mathrm{res}} = \kappa_{\mathrm{tot}} - L\sigma T$ 降幅（$\ge 15\%$）是否依然稳健；
- **规模化制造与力学强韧性（结构化工程基准）：**由实验室毫米级压片放大至厘米级坯体时的微臂抗崩边切割能力、抗弯/抗压强度、微区均匀性与多批次重复性；
- **材料到器件的效率转化（耦合定量评估）：**以双腿耦合平均优值 $ZT_{\mathrm{couple}}$ 计算单级模块实测发电效率保留率（$\mathcal{R}_{\eta,\mathrm{couple}} = \eta_{\mathrm{meas}}/\eta_{\mathrm{theo,couple}}$）以及按热端温度 $T_{\mathrm{h}}$ 严格分层的单级帕尔帖制冷温差 $\Delta T_{\max}$，严格区分单腿、p–n 单对与多对模块；
- **界面稳定性与长时服役可靠性（结构化分协议基准）：**按等温老化、循环电测、热循环与快速热震分协议评估界面接触电阻率（$\rho_c < 10\;\mu\Omega\cdot\mathrm{cm}^2$）与器件输出保持率。

不同于将计量讨论孤立于文末的传统写法，本文将各阶段证据综合无缝嵌入对应技术章节——在电输运与缺陷化学中融入同向测量与室温/峰温分析（第 3 节），在多尺度微结构与声子散射中融入非弹性洛伦兹敏感性评估（第 4 节），在制备放大中系统基准化力学与工艺（第 5 节），在器件界面、n 型配对与碲资源可持续性中定量剖析模块效率转化与服役稳定性（第 6 节），最终在第 7 节给出建设性表征规范表与双轨工程路线图。图 1b 与图 1c 分别展示了 2008–2026 年 80 篇核验块体配对研究按证据层级（Tier 1–4）的演进全景及出版商覆盖扩充分布。

![图 1](figures_v4_en/Fig1_Lab_to_Device_Pathway_and_Evolution_v4.pdf)

*图 1. p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 块体热电材料从实验室峰值 $zT$ 到服役级模块的工程转化链条与定量证据全景。（a）极简横向转化路径图，概括测量规范、热导归因与耦合器件转化的定量评估以及规模化力学、服役可靠性的结构化工程基准；（b）2008–2026 年 80 篇核验块体配对研究按证据层级 Tier 1–4 分层的峰值 $zT_{\max}$ 演进分布（标注 Poudel 2008 [11]、S. I. Kim 2015 [16]、Deng 2018 [24]、C. Li 2020 [22] 与 Zhou 2025 [31]，星号表示超重力场轴向与极低 $\kappa_{\mathrm{lat}}$ 边界样本）；（c）53 篇全温区曲线数字化核心库与扩充后 80 篇核验块体库的出版商分布对比（新增 27 篇以开放获取全文为主，提升 Wiley $3 \to 11$ 与 Elsevier $1 \to 4$ 覆盖率）。*

*Fig. 1. The lab-to-device translation pathway and evidence landscape for p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ bulk thermoelectrics. (a) Minimalist horizontal overview summarizing quantitative transport/device evaluations and structured manufacturing/reliability benchmarks. (b) Chronological evolution (2008–2026) of modified $zT_{\max}$ across 80 verified paired bulk studies stratified by Evidence Tiers 1–4. (c) Publisher distribution comparing the 53-study full-curve digitized core cohort with the expanded 80-study verified bulk cohort.*

---

## 2. 物理基础与定量评估框架

### 2.1 层状晶体结构、各向异性与本征点缺陷化学

p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 属菱方层状四方铋矿结构（tetradymite，空间群 $R\bar{3}m$，$D_{3d}^5$，具三重反轴对称），由沿六方 $c$ 轴堆垛的 $-\mathrm{Te}^{(1)}\text{–}(\mathrm{Bi/Sb})\text{–}\mathrm{Te}^{(2)}\text{–}(\mathrm{Bi/Sb})\text{–}\mathrm{Te}^{(1)}-$ 五原子层（Quintuple Layer, QL）构成 [2, 176, 184]。相邻 QL 之间仅靠约 $0.26\;\mathrm{nm}$ 的弱范德华（vdW）$\mathrm{Te}^{(1)}\text{–}\mathrm{Te}^{(1)}$ 键结合。这一晶体结构特征直接决定了从实验室材料优化到模块工程的核心物理权衡：$ab$ 基面内强共价键赋予其高面内空穴迁移率（$\mu_{ab}/\mu_c \approx 2\text{–}4$）与优异功率因子，而层间弱 vdW 键则导致极易沿基面解理（商用 ZM 抗弯强度不足 $40\;\mathrm{MPa}$ [9, 99]）以及显著的热导各向异性（$\kappa_{\mathrm{lat},ab}/\kappa_{\mathrm{lat},c} \approx 2\text{–}3$）[176, 185]。因此，在强织构多晶中若沿高迁移率 $ab$ 面测电、沿低热导 $c$ 轴测热，可将表观 $zT$ 人为抬高 $25\%\text{–}60\%$ [35, 36, 134]。

在缺陷化学层面，Sb（电负性 $2.05$，原子半径 $1.45\;\text{\AA}$）与 Te（$2.10$，$1.40\;\text{\AA}$）的化学键参数极为接近，使带负电的反位缺陷 $\mathrm{Sb}_{\mathrm{Te}}'$（及少量 $\mathrm{Bi}_{\mathrm{Te}}'$）成为富 Sb 固溶体中形成能最低的本征点缺陷 [170–174, 188–190]。每个 $\mathrm{Sb}_{\mathrm{Te}}'$ 释放一个空穴（$h^\bullet$），赋予 $x = 0.4\text{–}0.5$ 合金典型的室温本征空穴浓度 $p_{\mathrm{H}} \approx 1\text{–}4 \times 10^{19}\;\mathrm{cm}^{-3}$。相反，带双正电的碲空位 $\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$ 起施主作用；破碎、高能球磨或热挤压等塑性变形引入非基面位错与过量阳离子空位，与本征反位缺陷按质量、格点与电荷严格守恒的 Kröger–Vink 方程发生经典“类施主效应”[170, 172]：

$$\mathrm{V}_{\mathrm{Bi/Sb}}''' + (\mathrm{Bi/Sb})_{\mathrm{Te}}' \longrightarrow (\mathrm{Bi/Sb})_{\mathrm{Bi/Sb}}^{\times} + \mathrm{V}_{\mathrm{Te}}^{\bullet\bullet} + 6e'$$

（等式两侧净电荷均为 $-4$ 且阳/阴离子格点数严格 $1:1$ 守恒）。Liu 等 [201] 近期进一步揭示，粉碎后暴露空气吸附的氧在烧结时形成 $\mathrm{Bi}_2\mathrm{TeO}_5$ 杂相，驱动局部缺陷平衡由受主反位向施主 $\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$ 偏移，凸显了粉体全程控氧的关键作用。含自旋-轨道耦合（SOC）的第一性原理密度泛函理论（DFT）计算不仅阐明了其窄间接带隙（$300\;\mathrm{K}$ 下 $E_g \approx 0.13\text{–}0.20\;\mathrm{eV}$，随 Sb 含量增加而展宽）及拓扑绝缘体能带反转特征 [184, 185, 187, 191]，近期高分辨 DFT 结合角分辨光电子能谱（ARPES）更揭示出 $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ 价带顶并非简单的六椭球口袋，而是呈现出**18 重交叠羽状费米口袋（18-fold overlapped feathery Fermi pockets）**[186]，从根源上解释了其高达 $m_d^* \approx 0.9\text{–}1.4\,m_0$ 的态密度有效质量及优异的近室温热电性能。

### 2.2 多谷价带输运、加权迁移率与非弹性洛伦兹数边界

材料在绝对温度 $T$ 下的无量纲热电优值由塞贝克系数 $S$、电导率 $\sigma$ 与总热导率 $\kappa_{\mathrm{tot}}$ 共同决定：

$$zT = \frac{S^2 \sigma T}{\kappa_{\mathrm{tot}}} = \frac{S^2 \sigma T}{\kappa_{\mathrm{e}} + \kappa_{\mathrm{lat}} + \kappa_{\mathrm{bip}}}$$

其中 $\kappa_{\mathrm{e}} = L \sigma T$ 为载流子电子热导率，$\kappa_{\mathrm{lat}}$ 为晶格声子热导率，$\kappa_{\mathrm{bip}}$ 为窄带隙材料在 $\approx 330\text{–}380\;\mathrm{K}$ 以上因少子本征激发引起的双极扩散热导率。鉴于 $S$ 与 $\sigma$ 受载流子浓度强烈反向耦合，本文采用 Snyder 等 [45] 提出的载流子浓度无关指标——**加权迁移率 $\mu_{\mathrm{W}}$**（正比于 $\mu_0 (m_d^*/m_e)^{3/2}$）评估本征电输运品质：

$$\mu_{\mathrm{W}} = \frac{3 h^3 \sigma}{8 \pi e (2 m_e k_{\mathrm{B}} T)^{3/2}} \left[ \frac{\exp\!\left(\frac{|S|}{k_{\mathrm{B}}/e} - 2\right)}{1 + \exp\!\left(-5\left(\frac{|S|}{k_{\mathrm{B}}/e} - 1\right)\right)} + \frac{\frac{3}{\pi^2}\frac{|S|}{k_{\mathrm{B}}/e}}{1 + \exp\!\left(5\left(\frac{|S|}{k_{\mathrm{B}}/e} - 1\right)\right)} \right]$$

式中 $h$ 为普朗克常数，$e$ 为元电荷，$m_e$ 为自由电子质量，$k_{\mathrm{B}}$ 为玻尔兹曼常数。在热输运端，由于常规实验往往无法独立剥离 $\kappa_{\mathrm{lat}}$ 与 $\kappa_{\mathrm{bip}}$，本文统一定义**残余热导率 $\kappa_{\mathrm{res}}$**：

$$\kappa_{\mathrm{res}} = \kappa_{\mathrm{tot}} - L(T)\,\sigma T = \kappa_{\mathrm{lat}} + \kappa_{\mathrm{bip}}$$

热输运归因的核心物理争议源于洛伦兹数 $L(T)$ 的模型选择。绝大多数文献采用弹性声学声子散射（$r = -1/2$）假设下的精确单抛物带（SPB）费米-狄拉克积分 [176] 或 Kim 经验近似式 $L_{\mathrm{Kim}} = 1.5 + \exp(-|S|/116)$（单位 $10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$，$|S|$ 取 $\mu\mathrm{V\,K}^{-1}$）[47]。尽管在弹性单带极限下 $L_{\mathrm{Kim}}$ 与 $L_{\mathrm{SPB}}$ 偏差仅约 $3\%\text{–}5\%$，但 Candolfi 等 [39] 对多晶 **$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$**（对比常规粉碎烧结参考多晶样品 Ref 与熔甩-SPS 多晶样品 MS）开展 $14\;\mathrm{T}$ 直接磁热测量证实，极性光学声子与电子-电子非弹性散射可使真实洛伦兹数较弹性 SPB 值压低 $20\%\text{–}30\%$（$f = L/L_{\mathrm{SPB}} \approx 0.70\text{–}0.80$）。当室温下 $\kappa_{\mathrm{e}}$ 占 $\kappa_{\mathrm{tot}}$ 的 $35\%\text{–}55\%$ 时，高估 $L$ 不仅会压低表观 $\kappa_{\mathrm{res}}$，更会在改性样品 $\sigma$ 高于对照样时放大相对降幅 $\Delta\kappa_{\mathrm{res}} = (\kappa_{\mathrm{res,mod}} - \kappa_{\mathrm{res,ctrl}})/\kappa_{\mathrm{res,ctrl}}$。因此，本文以精确 SPB 积分作为统一基准（$f = 1.00$），在热导归因分析中系统检验 $\Delta\kappa_{\mathrm{res}} \le -15\%$ 在 $f \in [0.70, 1.00]$ 物理敏感区间内的稳健性。

### 2.3 评估框架、证据层级与双环文献架构

为兼顾领域全景视野与严格定量溯源底线，本文采用**双环文献与数据架构**，并明确界定**定量数据库评估**（测量规范、洛伦兹敏感性与耦合器件转化）与**结构化工程基准评估**（规模化制造与界面服役可靠性；完整检索式、筛选流程与全量 D1–D8 敏感性矩阵见英文补充材料）：

1. **外环全景参考文献库（$N = 219$ 篇）：**每篇文献均经 Crossref API 核验真实 DOI（零错误或编造 DOI），覆盖热电奠基理论 [151–162]、2005–2014 年熔甩与点缺陷经典 [163–175]、2018–2025 年竞品综述与基准 [2–5, 75, 115, 176–183]、第一性原理电子结构与缺陷理论 [184–191]、2023–2026 年最新 BST 突破 [122–148, 192–201]、n 型配对材料 [202–208]、碲资源供应与回收 [209–215] 及 Elsevier/Wiley 核心实验全文 [216–219]。外环 219 篇出版商分布总体均衡：Elsevier（48 篇）、Wiley（44 篇）、ACS（25 篇）、Nature Portfolio（18 篇）、RSC（17 篇）、Springer（13 篇）、MDPI（12 篇）、AAAS（11 篇）、AIP（8 篇）、APS（7 篇）及其他（16 篇）。
2. **内环定量数据库（明确区分 53 篇全曲线核心库与 80 篇扩充总库，另设 22 组耦合器件子库）：**
   - **53 篇完整变温曲线数字化核心库（用于室温/峰值与洛伦兹复算）：**对对照与改性样品实施 $(S, \sigma, \kappa_{\mathrm{tot}}, zT)$ 全温区逐值数字化并通过 $\pm 5\%$ 内部代数闭合校验，专供需要全温区电热曲线的室温/峰值同群配对（$n = 16$）与非弹性洛伦兹敏感性复算（$n = 10$）。
   - **新增 27 篇全文核验扩充研究（块体总库 $N = 80$ 篇；其中常压块体 78 篇）：**逐值提取原文印刷的标量端点（$zT_{\max}, T_{\max}, zT_{\mathrm{avg}}$ 及测试方向），未对双曲线进行全温区 $(S, \sigma, \kappa_{\mathrm{tot}})$ 数字化，因此专门用于扩展峰值 $zT$ 演进、证据层级分布与出版商覆盖检查而不混入全曲线复算分母。我们诚实披露：新增 27 篇主要来自金色开放获取（OA）全文，虽显著提高了内环中 Wiley（$3 \to 11$，13.8%）与 Elsevier（$1 \to 4$，5.0%；图 1c）占比，但内环仍存在 **OA 抽样偏倚**，并非全出版商无偏普查。1 篇印刷厚膜研究 [55] 与 1 篇 $1.8\;\mathrm{GPa}$ 高压研究 [74] 在总库中明确标注但不计入常压块体统计。
   - **耦合器件转化子库（$N = 22$ 组配对，来自 17 项独立研究）：**严格限定于同时原文印刷材料平均优值 $zT_{\mathrm{avg,p}}$、同文实测单级发电效率 $\eta_{\mathrm{meas}}$ 及冷热端温度 $(T_{\mathrm{c}}, T_{\mathrm{h}})$ 的研究，按原文印刷 n 腿 $zT_{\mathrm{avg,n}}$ 或商业/混合 n 腿敏感性区间（$zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ / $[1.00, 1.20]$）构建耦合理论效率上限；严格剔除公式估算效率（文献 [130]）及未印刷 p 腿 $zT_{\mathrm{avg}}$ 的文献 [10, 73, 145]。

全部 80 篇块体研究按电热输运测量严谨度划分为四个透明**证据层级（Evidence Tiers）**：**Tier 1**（严格电/热同向测试且相对同工艺对照仅改变单一改性因素；$32/80$，含数字化核心库 $19/53$）、**Tier 2**（电/热同向测试，但工艺/组分多变量耦合变化；$14/80$）、**Tier 3**（电或热测试方向未明示或存在歧义；$30/80$）与 **Tier 4**（明确跨向配对或存在 $>5\%$ 图文代数闭合冲突；$4/80$）。正文坚持统计克制原则：每项核心定量结论仅保留 **1 个主口径 + 至多 2 个敏感性口径**。

---

## 3. 电输运调控、缺陷化学与双极效应抑制

### 3.1 化学计量比、Bi/Sb 比例与碲自补偿

p 型 BST 的室温最优空穴浓度窗口极为狭窄（$p_{\mathrm{opt}} \approx 1.5\text{–}3.5 \times 10^{19}\;\mathrm{cm}^{-3}$），因此化学计量比是调控室温功率因子（$PF = S^2\sigma$）与双极效应起始温度的首要杠杆 [8, 44, 115, 176]。提高 Sb 比例（从 $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ 移向 $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$）可降低 $\mathrm{Sb}_{\mathrm{Te}}'$ 形成能并展宽带隙，使 $p_{\mathrm{H}}$ 升高并将 $T_{\max}$ 由 $300\text{–}340\;\mathrm{K}$ 上移至 $370\text{–}450\;\mathrm{K}$ [48, 50, 52, 131]；反之，富 Bi 组分（$x \approx 0.5\text{–}0.55$）降低 $p_{\mathrm{H}}$，更适用于 $300\;\mathrm{K}$ 以下的近室温与深冷制冷 [49, 50, 192]。

碲化学计量比同样至关重要，因为熔炼与球磨中的 Te 挥发会诱发 $\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$ 施主缺陷并扰动反位平衡 [41, 42, 172]。引入适量过量 Te（$1\text{–}10\;\mathrm{wt}\%$）在高于 $\mathrm{BST}\text{–}\mathrm{Te}$ 共晶点（$\approx 693\;\mathrm{K}$）的液相烧结过程中兼具双重作用：瞬态液相 Te 促进致密化并沿晶界挤出，同时通过自补偿抑制 $\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$ 空位 [16, 41, 42, 53, 56, 114]。在严格 Tier 1 基准下，D. Liu 等 [53] 通过行星球磨-SPS 制备过量 Te 的 $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{3.3}$，将 $zT_{\mathrm{RT}}$ 由 $1.08$ 提升至 $1.22$、$zT_{\max}$ 由 $1.21$ 提升至 $1.40$（$375\;\mathrm{K}$，表 1）；H. Qin 等 [42] 与 Witting 等 [56] 进一步阐明了过量 Te 充分挤出（避免残留高阻晶界膜）时对缺陷平衡与晶界迁移率的协同增益。与此同时，工业 ZM 老化研究警示，过高的残留 Te（$3\;\mathrm{wt}\%$）会在 $523\;\mathrm{K}$ 长期服役中引发 Te 迁移挥发与性能退化 [54]。此外，初始粉体粒径、热处理气氛与非平衡凝固动力学即使在固定名义配比下也会显著改变本征缺陷浓度 [43, 132, 140–142]：Fu 等 [43] 揭示了快凝本征富 Sb 纳米析出相的隐性载流子与声子双重调控作用，Q. Zhao 等 [21] 则通过抑制本征反位无序构建了纯净 $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$ 高性能对照基准。

### 3.2 深能级、异价与两性元素掺杂

在化学计量比基础上，外源掺杂能够更精细地解耦室温电输运优化与中温双极抑制，主要形成三类有效策略：

1. **深能级与带隙展宽掺杂：**引入 IIIA 族元素（In、Ga）或 Cd/Zn/Se 可展宽带隙或构筑深能级陷阱，在 $350\;\mathrm{K}$ 以上选择性捕获热激发少子电子 [18, 19, 59, 60, 138, 174, 195]。Hu 等 [18] 在 $\mathrm{Bi}_2\mathrm{Te}_3\text{–}\mathrm{Sb}_2\mathrm{Te}_3\text{–}\mathrm{In}_2\mathrm{Te}_3$ 体系中协同引入 In 深能级杂质与微量 Cu 浅受主（$\mathrm{Bi}_{0.396}\mathrm{Sb}_{1.525}\mathrm{In}_{0.075}\mathrm{Cu}_{0.004}\mathrm{Te}_3$），有效抑制双极传导并获得 $zT_{\max} \approx 1.61$（$390\;\mathrm{K}$）与宽温区 $zT_{\mathrm{avg}} \approx 1.47$（$300\text{–}500\;\mathrm{K}$）；Yu 等 [20] 近期进一步通过 In/Pb 共掺实现深能级双极抑制与受主载流子优化的协同。
2. **异价与两性间隙/替位掺杂：**Pb [137]、Cd [60] 等重受主可稳定提高 $p_{\mathrm{H}}$ 并将 $T_{\max}$ 推向 $380\text{–}450\;\mathrm{K}$ 发电温区；而微量 Cu [61, 62, 135, 136]、Ag [64, 65]、$\mathrm{AgSbTe}_2$ [63] 及阴阳离子共掺（如 NaCl [126]、$\mathrm{Cu}_2\mathrm{GeSe}_3$ [200]）表现出丰富的两性占位行为——随浓度与热历史分别占据 $(\mathrm{Bi/Sb})$ 替位（受主）或 vdW 层间间隙（施主）。Thiem 等 [61] 系统解析了微量 Cu（$<0.1\;\mathrm{at.}\%$）的两性占位规律，实现载流子浓度精准稳态调控而不牺牲迁移率；Lee 等 [62] 在大尺寸水雾化 Cu 掺杂 BST（$0.05\;\mathrm{wt}\%$ Cu）中将 $zT_{\max}$ 从 $1.02$（$300\;\mathrm{K}$）提升至 $1.31$（$425\;\mathrm{K}$，$zT_{\mathrm{avg}} = 1.18$），但正如第 3.4 节所揭示，强受主掺杂使其室温 $zT_{\mathrm{RT}}$ 由 $1.02$ 回落至 $0.92$。重金属大半径掺杂与过渡金属（Ti、Fe、Ni）亦兼具载流子调节与质量涨落散射效应 [118, 133, 138, 216]。
3. **磁性元素与自旋涨落掺杂：**引入微量铁磁或顺磁物种（如 Co、Fe、$\mathrm{Fe}_3\mathrm{O}_4$、$\mathrm{BaFe}_{12}\mathrm{O}_{19}$、$\mathrm{Co}_{0.5}\mathrm{Ni}_{0.5}\mathrm{Fe}_2\mathrm{O}_4$ 等）可通过磁振子拖曳或自旋熵增强室温 $S$ 并钉扎晶界 [22, 66, 86, 87, 199]。在严格 Tier 1 同向测试中，C. Li 等 [22] 向 $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ 复合 $0.15\;\mathrm{wt}\%$ $\mathrm{Fe}_3\mathrm{O}_4$ 纳米颗粒，将高基线室温 $zT_{\mathrm{RT}}$ 由 $1.02$ 推升至 $1.37$（$+34.3\%$），$zT_{\max}$ 由 $1.13$ 升至 $1.50$（$340\;\mathrm{K}$），并伴随实测制冷性能提升。

### 3.3 界面能量过滤与电子能带对齐

引入金属/半金属 [68, 70, 71, 117]、硫族化合物 [23, 67, 89, 129, 219]、氧化物 [69, 92, 139]、二维 MXene [128]、亚纳米多金属氧酸盐（POM）团簇 [26] 或导电/非晶聚合物 [72, 95] 等纳米第二相，常被寄望于构筑适度价带势垒（$\Delta E_{\mathrm{V}} \approx 0.05\text{–}0.15\;\mathrm{eV} \approx 2\text{–}5\,k_{\mathrm{B}}T$）以选择性散射低能空穴并实现能量过滤 [155, 156]。然而在烧结实践中，势垒过高会导致 $\sigma$ 下降速度快于 $S^2$ 增益，且高温界面反应常使第二相固溶失效 [70, 71]。D. H. Kim 等 [71] 在 MS–SPS BST 中系统筛选了 8 种过渡金属（$x = 0.1$），发现其中 7 种生成碲化物并劣化 $zT$，仅不反应的金属 W 在低基线上取得 $+5.7\%$ 的微弱峰值提升（$0.70 \to 0.74$）。相比之下，化学匹配良好的半共格或界面重构体系——如 $8\;\mathrm{mol}\%$ $\mathrm{FeTe}_2$（Shin 等 [68]，$zT_{\mathrm{RT}}$ 由 $0.96$ 升至 $1.35$，$zT_{\max}$ 达 $1.52$ @ $396\;\mathrm{K}$）、$\mathrm{Bi}_2\mathrm{Te}_3/\mathrm{WSe}_2$ 异质结 [129]、亚纳米磷钨酸 POM 团簇 [26]、动态 vdW 层间修饰 [73, 147] 及精选 $\mathrm{NiTe}_2$ 析出相 [70]——方能在维持高迁移率的同时有效改善热电品质。此外，外加拉应力 [217] 与高压电子拓扑相变（$1.8\;\mathrm{GPa}$）[74] 进一步证实了能谷简并度与能带曲率微调对 $PF$ 的显著放大效应，但高压条件难以直接移植至常压器件。

### 3.4 测量保真度与峰值—室温增益分化

在严格同向测试准则下审视核验块体数据库清晰地表明，**基准测试方向与温度端点的选择对材料改性增益的表观评估具有决定性影响**。图 2a 将全部 $n = 41$ 篇严格满足室温窗口（$295\text{–}305\;\mathrm{K}$）的常压块体研究（Tier 1–3）投影至 $S_{\mathrm{RT}}\text{–}\sigma_{\mathrm{RT}}$ 输运平面：改性 BST 高度汇聚于 $\mu_{\mathrm{W}} \approx 350\text{–}650\;\mathrm{cm}^2\,\mathrm{V}^{-1}\,\mathrm{s}^{-1}$、$PF \approx 3.0\text{–}5.5\;\mathrm{mW\,m}^{-1}\,\mathrm{K}^{-2}$ 的狭窄走廊内。尤为关键的是，图 2b 揭示了室温 $S_{\mathrm{RT}}$ 与峰值温度 $T_{\max}$ 之间的极显著负相关（**Spearman $\rho = -0.635$，$p = 8.32 \times 10^{-6}$，$n = 41$**）：轻掺杂高 $S_{\mathrm{RT}}$ 合金（$215\text{–}260\;\mu\mathrm{V\,K}^{-1}$）峰温落在 $295\text{–}340\;\mathrm{K}$（契合近室温制冷），而重空穴掺杂低 $S_{\mathrm{RT}}$ 合金（$140\text{–}205\;\mu\mathrm{V\,K}^{-1}$）通过抑制双极效应将 $T_{\max}$ 推向 $360\text{–}475\;\mathrm{K}$（契合中低温发电）。

![图 2](figures_v4_en/Fig2_Transport_Plane_and_Measurement_Fidelity_v4.pdf)

*图 2. 常压 p 型 BST 块体室温电输运走廊与测量保真度定量综合。（a）严格满足室温窗口（$295\text{–}305\;\mathrm{K}$，Tier 1–3，$n = 41$，剔除 1 篇厚膜 [55] 与 1 篇 $1.8\;\mathrm{GPa}$ 高压研究 [74]）的 $S_{\mathrm{RT}}\text{–}\sigma_{\mathrm{RT}}$ 分布及等功率因子（$PF$）、等加权迁移率（$\mu_{\mathrm{W}}$）曲线；（b）$S_{\mathrm{RT}}$ 与峰温 $T_{\max}$ 的显著负相关（$\rho = -0.635$，$p = 8.32 \times 10^{-6}$），清晰分离近室温制冷与中温发电两类组分窗口；（c）严格 Tier 1 同群样本（$n = 16$）各自峰值增益与匹配室温增益（$295\text{–}305\;\mathrm{K}$）的几何均值配对对比，以及剔除高温孪晶设计 [57]（$n = 15$）与剔除 3 篇 $300\;\mathrm{K}$ 左边界对照样本 [62, 64, 88]（$n = 13$）两项敏感性检验（误差棒为 BCa 95% 置信区间）；（d）同群 $n = 16$ 样本中峰温—室温增益差与峰温位移 $\Delta T_{\max}$ 的强正相关（$\rho = 0.872$，$p = 1.09 \times 10^{-5}$）。*

*Fig. 2. Room-temperature electrical transport corridor and measurement-fidelity synthesis across verified ambient-pressure p-type BST bulk studies ($n = 41$ in panels a–b; strict Tier 1 same-cohort $n = 16$ and sensitivities in panels c–d).*

由于掺杂与缺陷调控普遍导致峰温上移——在 48 篇具有完整变温曲线的常压块体研究中，有 $21/48$ 峰温上移 $>5\;\mathrm{K}$ 而仅 $8/48$ 下移；在严格 Tier 1 室温合规子集（$n = 16$）中更是 **8/16 峰温上移、0/16 下移**——在**完全同一研究群体内**配对比较各自峰值增益与匹配室温增益，即可精准量化实验室峰值增益在常温端的真实保留水平（图 2c）：

- **各自峰值几何平均增益：** **$+23.1\%$**（BCa 95% CI：$+10.6\%$ 至 $+30.3\%$）；
- **匹配室温几何平均增益（$295\text{–}305\;\mathrm{K}$）：** **$+11.8\%$**，其 BCa 95% 置信区间跨零（**$-6.0\%$ 至 $+22.6\%$**），参数配对 $t$ 检验未达显著（$p = 0.105$），非参数 Wilcoxon 检验呈边缘显著（$p = 0.0386$）。这表明虽有个别面向制冷的策略实现了确凿室温提升，但就 Tier 1 总体而言，匹配室温平均增益远较峰值纪录温和且异质性更大；
- **配对峰值/室温比值差：** $\exp\!\big(\overline{\ln(R_{\mathrm{peak}}/R_{\mathrm{RT}})}\big) - 1 = \mathbf{+10.1\%}$（BCa 95% CI：**$+4.0\%$ 至 $+19.5\%$**；$12/16$ 研究在峰值处增益高于室温；精确配对 Wilcoxon **$p = 0.0092$**，配对 $t$ 检验 $p = 0.0163$）。

两项预先设定的敏感性检验进一步印证了该分化的物理来源（图 2c）：剔除特意面向 $473\;\mathrm{K}$ 发电的高温孪晶样本 [57]（$n = 15$）后，匹配室温增益升至 $+17.8\%$、峰值增益为 $+27.2\%$，但配对比值差依然显著（$+8.0\%$，$p = 0.0181$）；而剔除 3 篇对照样峰值恰好位于 $300\;\mathrm{K}$ 测试左边界的研究 [62, 64, 88]（$n = 13$）后，配对比值差收窄至 $+5.3\%$ 并转为边缘非显著（Wilcoxon $p = 0.0681$，配对 $t$ 检验 $p = 0.123$）。结合图 2d 中峰值—室温增益差与峰温位移 $\Delta T_{\max}$ 的强相关性（**Spearman $\rho = 0.872$，$p = 1.09 \times 10^{-5}$**），上述结果表明**载流子驱动的峰温上移是导致峰值—室温增益落差的重要驱动因素**。同等基线筛查更具工程警示意义：在起始对照具备商业竞争力（$zT_{\mathrm{RT,ctrl}} \ge 1.0$，$n = 9$）的 Tier 1 研究中，有 **4/9** 在峰值处实现 $>20\%$ 提升 [22, 62, 84, 88]，但在匹配室温处仅 **1/9** 达成 [22]（放宽至 $zT_{\mathrm{RT,ctrl}} \ge 0.90$ 时为 $5/13$）。

从扩充 80 篇块体库的匿名汇总诊断来看，**30/80（37.5%）**的研究未明示电/热测试方向（Tier 3），**4/80（5.0%）**存在跨向配对或 $>5\%$ 图文代数闭合偏差（Tier 4）；全层级有效峰值配对样本（$n = 64$）的平均峰值增益为 $+24.8\%$，高于严格 Tier 1 样本（$n = 27$）的 $+19.3\%$，凸显了落实同向双端点基准规范的必要性。

---

## 4. 多尺度微结构与声子输运工程

### 4.1 纳米晶粒、双峰织构与共格纳米孪晶

单晶或商用 ZM p 型 BST 的室温晶格热导率（$\kappa_{\mathrm{lat}} \approx 0.7\text{–}1.1\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$）仍约占总热导率的一半，因此构筑覆盖原子点缺陷（$<1\;\mathrm{nm}$）、位错与纳米析出相（$2\text{–}30\;\mathrm{nm}$）及晶界（$50\;\mathrm{nm}\text{–}2\;\mu\mathrm{m}$）的全尺度声子散射中心一直是 2008 年以来的核心主线 [11, 12, 157, 168, 169]。高能球磨-热压（BM–HP）可将晶粒细化至 $10\text{–}100\;\mathrm{nm}$ 并引入致密大角晶界与富 Te 纳米析出相（图 3a），将室温 $\kappa_{\mathrm{res,RT}}$ 从 $0.93$ 压低至 $0.50\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$、推动 $zT_{\max}$ 在 $373\;\mathrm{K}$ 达到 $1.40$ [11, 168]。熔甩-SPS（MS–SPS）[51, 163–167]、激冷铸造-低温球磨 [120]、火花电蚀制粉 [76] 及 $200\;\mathrm{nm}$ 粉体冷压烧结 [131] 亦能构筑多尺度纳米晶并控制氧污染。

然而，无差别细化晶粒会同时散射空穴并因过度球磨诱发类施主补偿 [170, 172, 201]。三类精细化微结构范式有效缓解了电-热掣肘：

1. **双峰晶粒与动态再结晶织构：**对细晶粉体实施可控热变形/热锻可触发动态再结晶，在保留粗大织构晶粒（$5\text{–}20\;\mu\mathrm{m}$）以维持面内迁移率的同时，嵌入纳米再结晶晶粒与析出相散射声子 [77–79, 193]。Shen 等 [77] 早期通过热锻再结晶将表观室温 $zT$ 提升至 $\approx 1.32$（该早期研究采用跨向测量，亦印证了电热同向校验的重要性）。
2. **共格与梯度纳米孪晶：**沿基面 QL 排布的共格孪晶界对空穴势场扰动极小，却可强烈散射中长波声子并阻挡位错滑移，实现力-热电协同增强 [46, 57, 197]。H. Qin 等 [57] 通过缺 Te 液相烧结与热变形在 $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{2.97}$ 中构筑高密度五层共格纳米孪晶（图 3d），在显著强化抗压强度的同时将峰值推向 $473\;\mathrm{K}$（$303\text{–}523\;\mathrm{K}$ 报道 $zT_{\mathrm{avg}} = 1.07$）；Pang 等 [46] 进一步在 $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.496}\mathrm{Cu}_{0.004}\mathrm{Te}_{2.98}$ 中构筑梯度纳米孪晶，实现 $224\;\mathrm{MPa}$ 抗压强度、$58\;\mathrm{MPa}$ 抗弯强度、$zT_{\max} = 1.45$（$350\;\mathrm{K}$）、$zT_{\mathrm{avg}} = 1.20$（$300\text{–}500\;\mathrm{K}$）及 17 对模块 $6.5\%$ 效率（$\Delta T = 200\;\mathrm{K}$）。
3. **选择性溶蚀纳米孔与声学-光学声子耦合：**无杂质纳米多孔网络 [193] 与强化晶格非谐性/声学-光学声子耦合 [197] 为在不引入绝缘杂相的前提下压低 $\kappa_{\mathrm{lat}}$ 提供了补充路径。

### 4.2 晶界位错阵列与晶格应变

嵌入小角度晶界的致密刃型位错阵列精准靶向中频声子（位错核散射 $\tau_{\mathrm{DC}}^{-1} \propto \omega^3$、长程应变场散射 $\tau_{\mathrm{DS}}^{-1} \propto \omega$），填补了点缺陷（$\propto \omega^4$）与晶界（$\propto \omega^0$）之间的频率空白 [16, 81–85]。2015 年 S. I. Kim 等 [16] 在 $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 25\;\mathrm{wt}\%$ 过量 Te 液相烧结挤出过程中构筑了致密晶界位错阵列，报道室温 $\kappa_{\mathrm{res,RT}} = 0.35\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$（$320\;\mathrm{K}$ 为 $0.33\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$）、$zT_{\max} = 1.86$（$320\;\mathrm{K}$）及 $T_{\mathrm{h}} = 300\;\mathrm{K}$ 下单级制冷 $\Delta T_{\max} = 81\;\mathrm{K}$。

随后学界围绕 S. I. Kim 等 [16, 17] 与 Deng 等 [24, 38] 展开的公开学术对话，恰恰体现了严格同向测量与热导归因评估的建设性价值。一方面，文献 [16] 正文未明示电/热测试方向（在本文层级中归入 Tier 3），且后续理论工作指出位错核同样会与载流子输运耦合 [17]；另一方面，Deng 等 [38] 在严格同向测试条件下系统复现了过量 Te 液相挤出工艺，测得纯 BST 的 $\kappa_{\mathrm{lat}} \approx 0.50\text{–}0.55\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$、$zT_{\max} = 1.24$（Tier 1，表 1），并进一步引入 $\mathrm{ZnTe}$ 纳米析出相钉扎位错阵列，在严格 Tier 1 同向条件下取得 $zT_{\max} = 1.40$、$zT_{\mathrm{avg}} = 1.20$ 及 71 对工业模块 $5.0\%$ 效率 [24]。该复现并未否定晶界位错的声子散射机理，而是校准了同向测试下的真实增益量级，并指明需借助应变介导点缺陷与第二相钉扎抑制位错在烧结及服役中的回复湮灭 [82, 85]。

另一项需透明审视的边界突破是 Zhou 等 [31] 报道的超重力重熔（SG-RM）工艺，通过极高密度多尺度缺陷与强织构实现了 $zT_{\max} = 1.97$（$375\;\mathrm{K}$，$zT_{\mathrm{avg}} = 1.66$）及 127 对模块 $6.4\%$ 效率（$\Delta T = 184\;\mathrm{K}$）。该工作的测试轴向系参照超重力离心场方向而非传统 SPS 压制轴，且 SPB 估算室温 $\kappa_{\mathrm{res,RT}}$ 低至 $0.19\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$（逼近 Cahill 非晶极限）；开展独立多实验室比对复现 [36, 37] 与直接 $L(T)$ 测量 [39]，将是厘清其声子抑制贡献与各向异性/洛伦兹模型边界的关键。

### 4.3 多尺度纳米复合与界面声子散射

在 BST 基体中构筑热力学稳定的纳米第二相，可在半共格或非共格相界周围诱发局部应变场与错配位错（图 3b–c），实现全尺度分级声子散射 [75, 157]。综合 80 篇核验块体库，四类纳米复合体系表现出最高的重复性：

- **半共格硫族化合物与层状硅酸盐：**$\mathrm{FeTe}_2$（$8\;\mathrm{mol}\%$；Shin 等 [68]，Tier 1，$zT_{\max} = 1.52$ @ $396\;\mathrm{K}$，$\kappa_{\mathrm{res,RT}} = 0.70 \to 0.46\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$）、$\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$（$1\;\mathrm{mol}\%$；Tan 等 [84]，图 3b，Tier 1，$zT_{\max} = 1.35$ @ $373\;\mathrm{K}$，$zT_{\mathrm{avg}} = 1.21$）、$\mathrm{SnSe}$（$0.5\;\mathrm{wt}\%$；Chen 等 [124]，Tier 1，$zT_{\max} = 1.38$）、$\mathrm{Cu}_3\mathrm{SbSe}_3$（$0.04\;\mathrm{wt}\%$；Li 等 [125]，Tier 1，$zT_{\max} = 1.45$，$zT_{\mathrm{avg}} = 1.30$）、$\mathrm{Cu}_8\mathrm{GeSe}_6$（$0.08\;\mathrm{wt}\%$；Tong 等 [88]，Tier 1，$zT_{\max} = 1.30$，$zT_{\mathrm{avg}} = 1.13$）以及 $\mathrm{ZnSb}$/$\mathrm{Se}$ 共调控 [123]（$zT_{\max} = 1.51$，$zT_{\mathrm{avg}} = 1.47$）。此类析出相与基体共享 Te/Se 亚晶格或层状对称性，可在钉扎晶界的同时较好保持空穴迁移率。
- **卤化物钙钛矿、铁电体与非晶骨架：**全无机 $\mathrm{CsPbI}_3$（$0.5\;\mathrm{mol}\%$；Jin 等 [25]，图 3c，Tier 1，$zT_{\max} = 1.50$ @ $398\;\mathrm{K}$，$zT_{\mathrm{avg}} = 1.40$）通过几何相位分析（GPA）证实了高密度界面位错与强烈晶格应变；铁电 $\mathrm{PbTiO}_3$ [122]（$zT_{\max} = 1.47$）、钙钛矿 $\mathrm{ZnSnO}_3$ [93]、普鲁士蓝非晶骨架 [96]（$zT_{\mathrm{avg}} = 1.27$）与非晶硼 [27, 28] 均能将 $\kappa_{\mathrm{lat}}$ 压低至 $0.35\text{–}0.50\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$。
- **难熔氧化物、陶瓷与共价 Zener 钉扎相：**在 $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ 中嵌入 $0.01\;\mathrm{vol}\%$ 介孔 $\mathrm{SiO}_2$ 纳米颗粒（Park 等 [92]，Tier 1）可将室温 SPB $\kappa_{\mathrm{res,RT}}$ 大幅压降 $45.6\%$（$0.90 \to 0.49\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$），将 $zT_{\mathrm{RT}}$ 由 $0.78$ 推升至 $1.15$（$zT_{\max} = 1.28$ @ $363\;\mathrm{K}$）；而 $\mathrm{SiC}$ [10, 90, 91]、$\mathrm{MgB}_2$ [127]、单质 $\mathrm{Si}$（Başar Boz 等 [130]，$zT_{\max} = 1.56$ @ $323\;\mathrm{K}$）、$\mathrm{B}_4\mathrm{C}$/氧化物 [69, 94, 139]、玻璃相 [116] 与碳纳米纤维 [121] 在抑制晶粒长大与提升断裂韧性方面尤为有效。
- **范德华层间与亚纳米修饰：**亚纳米磷钨酸 POM 团簇（W. Zhao 等 [26]，Tier 1，$zT_{\max} = 1.46$ @ $348\;\mathrm{K}$，$zT_{\mathrm{avg}} = 1.28$）、晶格平坦化/应变界面 [145] 及波纹化 vdW 层间修饰 [73, 147] 可选择性阻断跨层声子传播而不破坏基面导电通路。

![图 3](figures_v4_en/Fig3_Microstructure_Scattering_Composite_v4.pdf)

*图 3. p 型 BST 块体代表性多尺度声子散射微结构电镜表征。（a）球磨热压 BST 中的 $10\text{–}50\;\mathrm{nm}$ 纳米晶（A）与洁净大角晶界高分辨像（B）（改自 Poudel 等 [11]）；（b）半共格 $(\mathrm{Sb,Bi})_2\mathrm{Si}_2\mathrm{Te}_6$/$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ 过渡界面区（Region 1–2）高分辨 TEM（改自 Tan 等 [84]）；（c）$\mathrm{CsPbI}_3$ 纳米夹杂周围的 HR-TEM、FFT 及几何相位分析（GPA）应变场（$\varepsilon_{xx}$），清晰揭示致密界面位错阵列（改自 Jin 等 [25]）；（d）缺 Te 热变形 BST 中五层结构模型与原子分辨 HAADF-STEM 共格纳米孪晶界（$\mathrm{TB}_1$、$\mathrm{TB}_2$）（改自 H. Qin 等 [57]）。*

*Fig. 3. Representative multiscale phonon-scattering microstructures in p-type BST bulk alloys: (a) nanograins and grain boundaries [11]; (b) semi-coherent $\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$ interface [84]; (c) $\mathrm{CsPbI}_3$ nanoinclusions, dislocations, and GPA $\varepsilon_{xx}$ strain map [25]; (d) coherent QL nanotwins [57].*

### 4.4 $\mu_{\mathrm{W}}$–$\kappa_{\mathrm{res}}$ 解耦平面与洛伦兹数敏感性

多尺度微结构调控的理想目标是实现**电-热输运解耦**——同步提升 $\mu_{\mathrm{W}}$ 并降低 $\kappa_{\mathrm{res}}$，从而放大热电品质因子 $B \propto \mu_{\mathrm{W}}/\kappa_{\mathrm{res}}$。图 4a 在 24 篇严格满足室温窗口（$295\text{–}305\;\mathrm{K}$）且同向测量的核心样本（Tier 1–2）中对该目标进行了系统检验：令人鼓舞的是，**13/24（54.2%）**落入第一象限（Q-I：$\Delta\mu_{\mathrm{W}} > 0$ 且 $\Delta\kappa_{\mathrm{res}} < 0$），**7/24** 改性后比值超过 $\mu_{\mathrm{W}}/\kappa_{\mathrm{res}} > 900\;\mathrm{cm}^2\,\mathrm{V}^{-1}\,\mathrm{s}^{-1}\,(\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1})^{-1}$，**4/24** 同时满足上述两项指标（仅看 Tier 1 单因素研究时，12/16 进入 Q-I、4/16 超过 $900$、3/16 双达标），代表性范例包括 C. Li 等 [22]、W. Zhao 等 [26] 与 Shin 等 [68]。相反，面向中温发电的重掺杂体系在室温下会以部分迁移率换取高温双极抑制：Lee 等 [62] 位于**第四象限（Q-IV）**（$\mu_{\mathrm{W}}$ 由 $406$ 微降至 $397$，$\kappa_{\mathrm{res}}$ 由 $0.65$ 降至 $0.56$，比值反升至 $706$），H. Qin 等 [57] 在 $303\;\mathrm{K}$ 位于**第三象限（Q-III）**而后于 $473\;\mathrm{K}$ 强劲出峰；而 Shi 等 [64] 虽在 $300\;\mathrm{K}$ 提升了 $\mu_{\mathrm{W}}$（$407 \to 443$），却因电子热导同步上升导致 $zT_{\mathrm{RT}}$ 小幅回落（$0.87 \to 0.80$）。

解读图 4a 需牢记两项方法学边界：其一，$\mu_{\mathrm{W}}$ 与 $\kappa_{\mathrm{res}}$ 共享 $(S, \sigma)$ 输入，测量误差会在平面上诱发耦合偏移；其二，**第一象限的数值同步改善并不等同于独立证实的机理解耦**——在 53 篇逐值数字化核心库中，尚无研究（0/53）同时满足全部 9 项严格机理独立验证条件（同向测试、霍尔迁移率直测、实测 $C_p$、非弹性洛伦兹验证、重复性方差与定量显微单变量隔离）。

![图 4](figures_v4_en/Fig4_Decoupling_and_Lorenz_Sensitivity_v4.pdf)

*图 4. 热输运归因敏感性与 $\mu_{\mathrm{W}}\text{–}\kappa_{\mathrm{res}}$ 解耦平面分析。（a）24 篇同向室温（$295\text{–}305\;\mathrm{K}$）研究的 $\Delta\mu_{\mathrm{W}}\text{–}\Delta\kappa_{\mathrm{res}}$ 分布（颜色映射改性后 $\mu_{\mathrm{W}}/\kappa_{\mathrm{res}}$），精准标注 Lee 2022 [62] 位于 Q-IV、H. Qin 2022 [57] 位于 Q-III；（b）严格 Tier 1 且 SPB $\Delta\kappa_{\mathrm{res}} \le -15\%$ 样本集（D7，$n = 10$）在统一非弹性缩放 $f \in [0.70, 1.00]$ 下的演化轨迹：4/10 全程稳健低于 $-15\%$（深海蓝），其余 6/10 在 $f = 0.70$ 处衰减至 $-7.7\%\text{–}-13.1\%$（赭黄）；（c）D7 的二维非对称缩放 $(f_{\mathrm{ctrl}}, f_{\mathrm{mod}})$ 通过数热图（实线示 $f_{\mathrm{mod}}=f_{\mathrm{ctrl}}$，双陶红虚线界定 $|\Delta f| \le 0.15$ 物理带，最低通过数为 3/10，C. Li 2020 [22] 在角点处为 $-14.4\%$）；（d）D1、D4、D7、D8 四类代表分母在统一缩放、全非对称带、蒙特卡洛场景 F 及联合准则下的通过率对比。*

*Fig. 4. Thermal-attribution sensitivity and $\mu_{\mathrm{W}}\text{–}\kappa_{\mathrm{res}}$ decoupling analysis across co-directional RT studies ($n = 24$, panel a) and the strict D7 Lorenz sensitivity cohort ($n = 10$, panels b–d).*

针对 Candolfi 等 [39] 揭示的非弹性洛伦兹数压低效应，图 4b–d 重点检验了最洁净的诊断分母 **D7（$n = 10$：严格 Tier 1、室温合规且精确 SPB 基准下 $\Delta\kappa_{\mathrm{res}} \le -15\%$）**：

- **主口径（统一非弹性缩放，$f_{\mathrm{ctrl}} = f_{\mathrm{mod}} \in [0.70, 1.00]$）：**有 **4/10 项研究** [22, 26, 68, 92] 在全区间内稳健维持 $\Delta\kappa_{\mathrm{res}} \le -15\%$；其余 **6/10 项研究并非失效归零或反转**，而是从 $f = 1.00$ 处的 $-15.5\%\text{–}-21.4\%$ 平滑衰减至 $f = 0.70$ 处的 **$-7.7\%\text{–}-13.1\%$**。
- **敏感性口径 1（无约束非对称物理带，$|f_{\mathrm{mod}} - f_{\mathrm{ctrl}}| \le 0.15$）：**通过数微降至 **3/10** [26, 68, 92]，仅 C. Li 等 [22] 在极限角点 $(f_{\mathrm{ctrl}} = 1.00, f_{\mathrm{mod}} = 0.85)$ 处微退至 $-14.37\%$（图 4c）。
- **敏感性口径 2（迁移率定向约束 + 蒙特卡洛场景 F 联合准则）：**结合文献 [22] 中霍尔迁移率由 $266.2$ 降至 $258.3\;\mathrm{cm}^2\,\mathrm{V}^{-1}\,\mathrm{s}^{-1}$ 的物理方向性约束（$f_{\mathrm{mod}} \ge f_{\mathrm{ctrl}}$）并与 $\pm 4\%$ 随机测量误差联合蒙特卡洛抽样（$P(\Delta\kappa_{\mathrm{res}} \le -15\%) \ge 0.80$），通过数恢复为 **4/10**。

在更宽泛分母中（图 4d；完整 D1–D8 矩阵见英文 SI 表 S2），室温合规且 SPB 降幅 $\ge 15\%$ 的 D5 集合有 **19/25** 通过统一缩放（17/25 通过全非对称带），而方向未明示的 Tier 3 集合（D8）高达 **11/11** 通过——这反映出未明示轴向的研究往往报道更大的表观热导降幅。**表 1** 直接由 80 篇核验块体数据库生成，系统汇总了 22 篇代表性研究（另列商用 ZM 基准）的改性体系、测试方向、**证据层级（Tier 1–4）**及计量溯源评注。

### 表 1. 按改性策略与证据层级分层的代表性 p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 块体研究汇总

""" + t1_md + r"""

> 注：表中全部配对条目均直接取自 80 篇核验块体数据库（具备完整电热输入者统一采用精确 SPB $\kappa_{\mathrm{res,RT}}$）。$^{\text{a}}$文献 [62] 摘要报道 $\mathrm{Cu}_{0.05}$ 的 $zT_{\mathrm{avg}} = 1.24$，而图 7b 柱状图给出 $\mathrm{Cu}_{0.05}$ 为 $1.183$、$\mathrm{Cu}_{0.03}$ 为 $1.232$；$^{\text{b}}$文献 [16] 正文未明示电/热测试方向（归入 Tier 3）；$^{\text{c}}$文献 [24] 在 $300\;\mathrm{K}$ 存在数字化曲线（$+5.4\%$）与代数闭合（$-4.3\%$）的轻微正负敏感性，峰值 $zT$（$1.40$）与 71 对模块（$5.0\%$）不受影响；$^{\text{d}}$文献 [57] 原文报道 $zT_{\mathrm{avg}} = 1.07$（$303\text{–}523\;\mathrm{K}$），曲线数值积分得 $0.90$；$^{\text{e}}$文献 [130] 最低测试温度 $323\;\mathrm{K}$ 下的总热导率；$^{\text{f}}$文献 [33] 仅因图 6g 总热导 $\parallel/\perp$ 图例互换归为 Tier 4，其微臂切割与 127 对模块实测数据独立可靠；$^{\text{g}}$文献 [31] 测试方向参照超重力离心场方向而非单轴压制方向。

---

## 5. 从实验室制备到规模化制造

### 5.1 商用区熔与工业热挤压/热锻再织构

即便材料在 $\varnothing 10\text{–}15\;\mathrm{mm}$ 实验室压片上顺利通过严格同向测量与非弹性洛伦兹检验，若无法承受晶圆级切割或在大尺寸坯体中保持均匀性，仍将被阻挡在产业化门外。传统区熔（ZM）工艺具备极高的 $(00l)$ 基面织构与面内迁移率，在数公斤级铸锭上稳定实现近室温 $zT \approx 1.0$ [8, 13, 14]；但其毫米级粗大柱状晶与弱 vdW 解理面导致抗弯强度仅 $20\text{–}40\;\mathrm{MPa}$、抗压强度 $17\text{–}37\;\mathrm{MPa}$ [9, 33, 99]，当面向高热流微制冷器将晶粒切割至 $0.6\;\mathrm{mm}$ 以下时极易发生严重崩边（图 5a 左）。

工业热挤压（HE）与各向异性热锻（A-HF / 热变形 HD）将细晶粉末冶金与剪切诱发基面再织构有机结合 [10, 15, 77, 78, 80, 83, 97, 98]。在 $723\text{–}793\;\mathrm{K}$ 热变形过程中，基面滑移与动态再结晶促使 $(00l)$ 面垂直于锻压轴定向排列（Lotgering 取向因子 $F \approx 0.4\text{–}0.7$），恢复 $85\%\text{–}95\%$ 的单晶迁移率，同时互锁亚微米晶粒将抗弯强度推升至 $90\text{–}140\;\mathrm{MPa}$、抗压强度突破 $200\;\mathrm{MPa}$ [10, 15, 83, 98]。Zhuang 等 [10] 采用 A-HF 结合微量 $\mathrm{SiC}$ 钉扎与过量 Te，获得 $\sim 140\;\mathrm{MPa}$ 抗弯强度（$>3\times$ ZM）与 $zT_{\max} = 1.50$，直接支撑了高性能微制冷器制造。在物理机理层面，Z. Li 等 [40] 近期揭示了 $\mathrm{Bi}_2\mathrm{Te}_3$ 族晶体通过非基面滑移与 vdW 层间滑移实现本征室温塑性的原子机制，为在不牺牲迁移率的前提下强韧化织构材料奠定了晶体学基础。但大直径坯体（$\varnothing \ge 30\text{–}50\;\mathrm{mm}$）径向织构梯度 [100, 134] 及多道次挤压中的类施主载流子漂移仍是规模化产线质控的核心难点 [98, 201]。

### 5.2 粉末冶金（BM/MS–SPS）、闪烧与超重力快速成形

实验室 BM–SPS 与 MS–SPS 贡献了 80 篇核验块体库中 $60\%$ 以上的 $zT > 1.4$ 成果，抗压强度稳定达 $130\text{–}224\;\mathrm{MPa}$（抗弯 $55\text{–}90\;\mathrm{MPa}$）[30, 46, 58, 99, 125]。然而，传统 SPS 迈向工业量产受制于三大瓶颈：（i）石墨模具直径受限、单炉升降温周期长（$30\text{–}60\;\mathrm{min}$/片）；（ii）$\varnothing \ge 40\;\mathrm{mm}$ 大模具内径向温差引发空间 $\sigma$ 与 $S$ 分布不均 [100]；（iii）长时球磨带来的表面氧化与 Te 损失。

近年来多类快速非平衡工艺直击上述规模化制造痛点：

- **热诱发快速固相合成-等离子体活化烧结（TIFS–PAS）与微波闪烧：**Zheng 等 [29] 将纳米结构 $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ 的合成与致密化压缩至 $\approx 20\;\mathrm{min}$，力学强度达商用 ZM 的 $\sim 5$ 倍，并直接验证了 71 对工业发电模块（$\eta = 5.2\%$ vs. ZM $3.65\%$）。快速固相反应-SPS [119] 与微波烧结 [116] 同样显著压缩热预算并抑制晶粒粗化。
- **超重力重熔（SG-RM）：**Zhou 等 [31] 借助强离心超重力场实现快速定向凝固与高密度缺陷调控，直接制备 127 对发电模块（图 5c），但专用装备的工业放大与多炉批次一致性仍需独立验证。
- **免切割近净成形：**Thoravat 等 [126] 近期采用模具直接成形 $(\mathrm{BST})_{0.995}(\mathrm{NaCl})_{0.005}$ 晶粒组装 31 对 $40 \times 40\;\mathrm{mm}^2$ 模块，避免了传统金刚石线切割高达 $25\%\text{–}40\%$ 的珍贵含 Te 铸锭锯缝损耗。

### 5.3 增材制造（DIW、SLM/LPBF）与微臂抗崩边能力

3D 打印增材制造为曲面共形与组分分段热电器件提供了近零锯缝损耗的新范式 [32–34, 55, 101, 102, 218]：

1. **全无机墨水直写（DIW）：**F. Kim 等 [32] 首创以 $\mathrm{Sb}_2\mathrm{Te}_3$ 基全无机分子胶（$\mathrm{ChaM}$）为黏结剂的 DIW 工艺，在异形件中实现 $zT \approx 0.9\text{–}1.2$ 并拓展出多材料组分分段打印 [101]，近期结合机器学习墨水优化 [102] 与低成本可放大墨水配方进一步提效 [55, 218]；但残留微孔隙（$5\%\text{–}12\%$）仍限制其体电导率与抗弯强度。
2. **激光选区熔化（SLM/LPBF）：**Qiu 等 [33] 利用激光熔池超高温度梯度直接打印出强 $(00l)$ 织构细晶 BST，抗压强度达 $91\;\mathrm{MPa}$（$>2.5\times$ ZM），成功实现 **$0.2 \times 0.2\;\mathrm{mm}^2$ 微臂无崩边切割**（图 5a–b），并同步验证 127 对宏观模块（$\eta = 4.0\%$，持平商用 ZM）与微制冷模块（$\Delta T_{\max} = 61.8\;\mathrm{K}$）。Pindel 等 [34] 对 PECS 与 LPBF 的系统对比进一步表明，打印后退火是消除残余热应力与平衡点缺陷的必需步骤。

![图 5](figures_v4_en/Fig5_Manufacturing_Mechanics_Composite_v4.pdf)

*图 5. 规模化制造、微臂抗崩边切割、力学-热电协同及单级帕尔帖制冷全景。（a）$0.2 \times 0.2\;\mathrm{mm}^2$ 微臂阵列切割对比：商用 ZM 严重崩边（左）vs. SLM 3D 打印完整无缺（右；改自 Qiu 等 [33]）；（b）SLM 宏微观热电模块实拍（改自 Qiu 等 [33]）；（c）超重力重熔 127 对工业构型发电模块实拍（改自 Zhou 等 [31]）；（d）五类规模化制备路线的抗压/抗弯强度与代表性 $zT_{\max}$ 对比 [9, 10, 29, 33, 46, 125]；（e）11 组核验单级帕尔帖制冷温差 $\Delta T_{\max}$ 按热端温度 $T_{\mathrm{h}}$ 严格分层分布（近室温 $T_{\mathrm{h}} = 298\text{–}303\;\mathrm{K}$ 为深海蓝圆点，含 S. I. Kim 2015 [16] 原文 $T_{\mathrm{h}} = 300\;\mathrm{K}$；高温热端 $T_{\mathrm{h}} = 323\text{–}348\;\mathrm{K}$ 为暖陶红菱形，连线示 Zhuang 2024 [10] 与 Jin 2024 [25] 同器件变温曲线）。*

*Fig. 5. Scalable manufacturing, $0.2 \times 0.2\;\mathrm{mm}^2$ micro-leg dicing resilience (a–c), mechanical strength vs. $zT_{\max}$ across fabrication routes (d), and single-stage Peltier cooling $\Delta T_{\max}$ strictly stratified by hot-side temperature $T_{\mathrm{h}}$ (e).*

图 5d 与 **表 2** 综合对比了五类主流规模化工艺的力学性能、微切割表现、批次重复性与放大瓶颈。值得高度重视的是，现有文献中**披露多批次独立合成重复性或厘米级坯体空间微区分布的占比不足五分之一**，而在多对模块中单腿电阻 $\pm 5\%$ 的离散度即会显著劣化输出功率并诱发局部焦耳热点。

### 表 2. p 型 BST 规模化制备路线：力学强度、织构控制、批次重复性与放大瓶颈对比

| 制备工艺路线 | 代表性 $zT_{\max}$ (典型 $zT_{\mathrm{avg}}$) | 抗压 / 抗弯强度 (MPa) | 织构控制与微臂切割表现 | 批次重复性与空间均匀性 | 核心工业放大瓶颈 | 代表文献 |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **区熔法（ZM）** | $0.95\text{–}1.10$ ($0.60\text{–}0.85$) | $17\text{–}37$ / $20\text{–}40$ | 极高 $(00l)$ 织构；$<0.6\;\mathrm{mm}$ 严重崩边 | 轴向工艺成熟，工业品控体系完备 | 基面解理脆性、生长速率慢、$30\%\text{–}40\%$ 切割损耗 | [8, 9, 13, 54] |
| **热挤压 / 热锻（HE / A-HF）** | $1.25\text{–}1.50$ ($1.10\text{–}1.30$) | $180\text{–}224$ / $90\text{–}140$ | 可控 $(00l)$ 再织构（$F=0.4\text{–}0.7$）；微臂良率高 | 致密度高；需管控径向织构梯度与类施主漂移 | 制粉→压制→锻造多步成本、模具磨损与防氧化 | [10, 15, 77, 83, 98] |
| **球磨/熔甩 + SPS（HP）** | $1.30\text{–}1.56$ ($1.15\text{–}1.40$) | $130\text{–}224$ / $55\text{–}90$ | 弱至中等织构（$F<0.3$）；切割抗崩边良好 | 极少报告 $\ge 3$ 批次离散度；$\varnothing > 40\;\mathrm{mm}$ 径向温差大 | 单炉节拍慢（$30\text{–}60\;\mathrm{min}$/片）、球磨氧化与 Te 挥发 | [11, 22, 25, 46, 100, 125] |
| **闪烧 / 超重力（TIFS–PAS、SG-RM）** | $1.15\text{–}1.97^*$ ($1.02\text{–}1.66^*$) | $125\text{–}140$ / $80\text{–}95$ | 中至强织构；TIFS 强度约 ZM 的 $5$ 倍 | 单实验室验证为主，跨实验室独立复现尚缺 | 专用装备投入大、热场/超重力场大尺寸均匀性 | [29, 31, 116, 119] |
| **增材制造（DIW、SLM/LPBF）** | $0.90\text{–}1.20$ ($0.66\text{–}1.00$) | $80\text{–}110$ / $45\text{–}65$ | 近净成形；SLM 实现 $0.2\times 0.2\;\mathrm{mm}^2$ 无崩边 | 对墨水流变性（DIW）或扫描能量/退火敏感 | DIW 残余孔隙、SLM 微裂纹/Te 烧损、$zT_{\mathrm{avg}}$ 偏低 | [32–34, 55, 101, 102] |

> 注：星号（$^*$）对应超重力重熔纪录 [31]，其大尺寸批次一致性与极低热导尚待跨实验室独立验证。

---

## 6. 从材料到器件、界面工程与长期服役

### 6.1 双腿耦合材料→器件效率转化保留率

检验一切 p 型 BST 材料突破的终极试金石，是其在工作器件中将理论热力学上限转化为实测效率的比例。但必须区分两类截然不同的器件物理对象：单腿测试仪仅衡量 p 腿单臂的转换效率，而 **p–n 单对与多对模块实测的是 p 型腿与 n 型腿的耦合输出**。若仅用 p 腿平均优值 $zT_{\mathrm{avg,p}}$ 计算分母 $\eta_{\mathrm{theo}}(zT_{\mathrm{avg,p}})$，所得比值仅为“**表观 p 腿利用率（$\mathcal{U}_{\mathrm{p}}$）**”——当配对 n 腿不变而仅升级 p 腿时，$\mathcal{U}_{\mathrm{p}}$ 必然因分母增大而数学性下降。为将真实**器件效率保留率**与 n 腿失配清晰解耦，本文对单腿器件（$n = 2$）采用精确 $ZT_{\mathrm{couple}} \equiv zT_{\mathrm{avg,p}}$，对全部 20 组 p–n 单对与多对模块采用双腿耦合平均优值 $ZT_{\mathrm{couple}} = \frac{1}{2}(zT_{\mathrm{avg,p}} + zT_{\mathrm{avg,n}})$（或原文给定的双腿等效 $ZT$）计算统一恒定物性耦合理论效率上限 [158, 160]：

$$\eta_{\mathrm{theo,couple}} = \frac{T_{\mathrm{h}} - T_{\mathrm{c}}}{T_{\mathrm{h}}} \cdot \frac{\sqrt{1 + ZT_{\mathrm{couple}}} - 1}{\sqrt{1 + ZT_{\mathrm{couple}}} + T_{\mathrm{c}}/T_{\mathrm{h}}}, \qquad \mathcal{R}_{\eta,\mathrm{couple}} = \frac{\eta_{\mathrm{meas}}}{\eta_{\mathrm{theo,couple}}} \times 100\%$$

凡原文明确印刷 $zT_{\mathrm{avg,n}}$ 者（如 Nozariasbmarz Type II 为 $0.84$ [52]、Vaskuri MXene 电偶 $\sim 1.12$ [128]）均直接采用原文值；凡仅说明“配商用 n 型 $\mathrm{Bi}_2(\mathrm{Te,Se})_3$”而未给具体数值者，则采用商业 n 腿物理敏感性区间 $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$（中值 $0.80$；混合 n-$\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ 取 $[1.00, 1.20]$，中值 $1.10$ [25, 96]）给出完整误差区间（22 组完整耦合数据与 $\mathcal{U}_{\mathrm{p}}$ 对照见英文 SI 表 S3）。

引入耦合口径后，图 6a–c 揭示出两项高度稳健且更具物理洞察力的结论：

- **真正的多对模块规模化衰减跨越全 n 腿敏感性区间保持显著：**
  - *单腿原型（$0.5$ 对，$n = 2$，精确 p 腿）[84, 124]：*$\mathcal{R}_{\eta,\mathrm{couple}} = 67.0\%\text{–}67.9\%$（反映单棒夹具探针的不可忽略热电损耗）。
  - *p–n 单对原型（$1$ 对，$n = 3$）[52, 122]：*中位数高达 **85.4%**（范围 $83.9\%\text{–}90.2\%$；全 n 腿敏感性区间 $83.0\%\text{–}88.1\%$；合并 $\le 1$ 对中位数 $83.9\%$）。
  - *紧凑型多对模块（$2\text{–}8$ 对，$n = 7$）[25, 26, 96, 123, 125, 127, 128]：*中位数 **68.8%**（IQR $60.0\%\text{–}73.7\%$；敏感性区间 $67.0\%\text{–}70.7\%$）。
  - *全尺寸工业模块（$17\text{–}127$ 对，$n = 10$）[24, 29, 31, 33, 88, 126]：*中位数跌至 **57.1%**（IQR $53.4\%\text{–}66.6\%$；敏感性区间 **$55.1\%\text{–}59.3\%$**），较 p–n 单对原型骤降 **28.3 个百分点**（**Mann–Whitney 检验在 $zT_{\mathrm{avg,n}} = 0.70, 0.80, 0.90$ 全部三个边界上均给出一致的 $p = 0.0070$**；全部多对模块 $n = 17$ 中位数 **65.2%**，相对单对 $p = 0.0070$、相对全部 $\le 1$ 对 $p = 0.0310$）。
- **升级 p 型 BST 在真实耦合口径下切实提升了模块效率保留率：**在耦合口径下重算四组同文商用 71/127 对架构由 ZM 升级至改性 BST 的对比案例（图 6b 箭头：Zheng 2017 [29]、Deng 2018 [24]、Qiu 2019 [33]、Zhou 2025 [31]）后，**3/4 项升级的真实耦合保留率反而显著上升 $+5.0\text{–}8.6\;\mathrm{pp}$**（分别由 $49.1\% \to 57.7\%$、$47.6\% \to 52.7\%$、$65.2\% \to 70.3\%$；仅 SLM [33] 略降 $-2.1\;\mathrm{pp}$ 由 $69.2\% \to 67.0\%$），且结论在 $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ 全区间保持方向一致。此前表观 p 腿利用率 $\mathcal{U}_{\mathrm{p}}$ 的下滑仅仅源于未同步升级的商用 n 腿压低了电偶上限。由此可见，模块级效率转化受**双重独立杠杆**制约：（i）$142\text{–}254$ 个焊点接触电阻、陶瓷基板温降（$\Delta T_{\mathrm{leg}} < \Delta T_{\mathrm{ext}}$）与臂间辐射漏热造成单对到全尺寸约 $28\;\mathrm{pp}$ 的规模化损失；（ii）配对 n 腿低 $zT_{\mathrm{avg,n}}$ 限制绝对电偶天花板 $ZT_{\mathrm{couple}}$。在 $523\;\mathrm{K}$ 以上，兼容因子匹配的 BST/GeTe 或 BST/半哈斯勒分段架构可将单对效率推升至 $10\%\text{–}12\%$ [112, 113, 198]。

![图 6](figures_v4_en/Fig6_Device_Translation_and_Reliability_v4.pdf)

*图 6. 22 组严格原文核验单级 BST 发电器件的双腿耦合效率保留率定量分析与分协议服役稳定性基准。（a）实测单级效率 $\eta_{\mathrm{meas}}$ 随工作温差 $\Delta T$ 分布（严格区分单腿 $n=2$、p–n 单对 $n=3$、紧凑 $2\text{–}8$ 对 $n=7$ 与全尺寸 $17\text{–}127$ 对 $n=10$）及恒定物性等 $ZT_{\mathrm{couple}}$ 曲线（$T_{\mathrm{c}} = 300\;\mathrm{K}$）；（b）$\eta_{\mathrm{meas}}$ 与耦合理论上限 $\eta_{\mathrm{theo,couple}}$ 对比（水平误差棒示未明示商用 n 腿 $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ 及混合 n-$\mathrm{Mg}_3$ $[1.00, 1.20]$ 敏感性区间），箭头连接 4 组同文 71/127 对商用升级案例 [24, 29, 31, 33]，在耦合口径下 3/4 项提升 $+5.0\text{–}8.6\;\mathrm{pp}$；（c）耦合保留率 $\mathcal{R}_{\eta,\mathrm{couple}}$ 按构型分层的箱线与散点图（附垂直敏感性区间），证实由 p–n 单对（中位数 $85.4\%$）到全尺寸模块（$57.1\%$，全敏感性区间 Mann–Whitney $p = 0.0070$）的稳健规模化衰减；（d）主流阻挡层在等温老化、循环电测与热循环/热震三类独立协议下的保持率对比 [54, 106, 110, 143, 146]（注明 $\mathrm{Ni}_2\mathrm{P}$ [111] 系在 n 型 $\mathrm{Bi}_2\mathrm{Te}_3$ 上验证）。*

*Fig. 6. Coupled p–n efficiency retention across 22 single-stage BST power-generation demonstrations (a–c) and protocol-separated interfacial service reliability benchmarks (d).*

### 6.2 单级帕尔帖微制冷

热电制冷的最大无负载温差满足 $\Delta T_{\max} = \frac{1}{2} Z T_{\mathrm{c}}^2$，对热端散热温度 $T_{\mathrm{h}}$ 极为敏感：同一器件将 $T_{\mathrm{h}}$ 从 $300\;\mathrm{K}$ 升至 $348\;\mathrm{K}$ 时，$\Delta T_{\max}$ 可自然增加约 $15\text{–}20\;\mathrm{K}$ [3, 10]，因此脱离 $T_{\mathrm{h}}$ 直接比较 $\Delta T_{\max}$ 会引入严重误导。图 5e 将 11 组核验单级制冷数据严格按 $T_{\mathrm{h}}$ 分层对比：

- **近室温热端（$T_{\mathrm{h}} = 298\text{–}303\;\mathrm{K}$）：**商用 ZM 模块实测 $\Delta T_{\max} \approx 63\text{–}66\;\mathrm{K}$（如文献 [33] 为 $63.1\;\mathrm{K}$）；SLM 3D 打印模块达 $61.8\;\mathrm{K}$（微观）与 $64.8\;\mathrm{K}$（宏观）[33]；先进纳米复合/织构 7 对模块达 $64\text{–}70.1\;\mathrm{K}$ [10, 25, 123, 145]；S. I. Kim 等 [16] 报道在 $T_{\mathrm{h}} = 300\;\mathrm{K}$ 达到 $81\;\mathrm{K}$（尚待独立多对模块同温复现）。
- **高温热端（$T_{\mathrm{h}} = 323\text{–}348\;\mathrm{K}$）：**Zhuang 等 [10] 在同一 A-HF 微制冷器上测得 $\Delta T_{\max}$ 随 $T_{\mathrm{h}}$ 从 $69.6\;\mathrm{K}$（$298\;\mathrm{K}$）平滑升至 $79.3\;\mathrm{K}$（$323\;\mathrm{K}$）与 **$89.3\;\mathrm{K}$（$348\;\mathrm{K}$）**，兼顾 $140\;\mathrm{MPa}$ 高抗弯韧性；Jin 等 [25] 的 7 对模块亦由 $64\;\mathrm{K}$（$298\;\mathrm{K}$）升至 $81\;\mathrm{K}$（$347\;\mathrm{K}$）。面向 $250\;\mathrm{K}$ 以下的深冷应用，Wang 等 [49] 与 Zhong 等 [50] 证实降低空穴浓度可将最佳制冷温区有效下移至 $220\;\mathrm{K}$ 以下。

### 6.3 扩散阻挡层、界面接触电阻率与服役可靠性

器件在 $450\text{–}550\;\mathrm{K}$ 长期服役中的主要失效模式并非 BST 块体自身分解，而是**半导体/电极界面的热-化-力耦合退化** [103–105, 149, 150]。商用电镀 Ni 阻挡层虽可胜任近室温制冷，但在 $523\;\mathrm{K}$ 持续热负荷下，Ni–Te 快速互扩散会生长脆性 $\mathrm{NiTe}_2$/$\mathrm{Ni}_3\mathrm{Te}_2$ 反应层与柯肯达尔空洞，使接触电阻率 $\rho_c$ 飙升至 $20\text{–}50\;\mu\Omega\cdot\mathrm{cm}^2$ 以上。Cao 等 [54] 对含 $3\;\mathrm{wt}\%$ 过量 Te 的工业 ZM 模块开展 $523\;\mathrm{K}$ 下 $1{,}000\;\mathrm{h}$ 老化实验，实测 **$zT$ 下降 $8\%\text{–}12\%$、内阻 $R_{\mathrm{in}}$ 上升 $\sim 11\%$**（图 6d）。

近三年来的理性冶金筛选使界面可靠性取得跨越式进展（图 6d 与 **表 3**）：

- **低反应活性 Ti 与 Ti/Ni 双层阻挡层：**Sun 等 [143] 在 p 型 BST 上设计疏松烧结 $\mathrm{Ti}/\mathrm{TiTe}_2$ 欧姆阻挡层，初始 $\rho_c < 2\;\mu\Omega\cdot\mathrm{cm}^2$，$523\;\mathrm{K}$ 老化 $45\;\mathrm{d}$（$1{,}080\;\mathrm{h}$）后仍低于 $5\;\mu\Omega\cdot\mathrm{cm}^2$，7 对模块 $\eta = 6.2\%$ 经 $360\;\mathrm{h}$ 服役与 $30$ 次快速热震无明显漂移。M. Liu 等 [106] 系统筛选了 $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ 的金属阻挡层，优选 $\mathrm{Ti}/\mathrm{Ni}$ 实现单腿效率 $6.2\%$（$506/298\;\mathrm{K}$），并在 $10\;\mathrm{d}$ 内完成 $1{,}860$ 次循环测量保持稳定（需注意与剧烈冷热冲击热震工况加以区分）。
- **热力学匹配碲化物、多层与合金阻挡层：**Miao 等 [110] 基于热-电-力耦合准则，直接在 **p 型 BST 侧匹配 $\mathrm{Ni}_2\mathrm{SbTe}_2$**（n 侧匹配 $\mathrm{NiTe}_2$），实现低界面应变、$\eta = 7.1\%$（$523/296\;\mathrm{K}$）与 $200\;\mathrm{h}$ 稳定服役；$\mathrm{Co\text{–}P/Ni\text{–}P}$ 多层阻挡层 [108]、$\mathrm{Fe\text{–}Ni\text{–}Cr}$ 合金 [107]、Ag 扩散界面调制 [109] 与空气稳健自优化接点 [148] 进一步丰富了工艺选择。需特别指出，Chen 等 [111] 近期报道的超稳 $\mathrm{Ni}_2\mathrm{P}$ 磷化物阻挡层系在 **n 型 $\mathrm{Bi}_2\mathrm{Te}_3$** 上完成验证，其向富 Sb 的 p 型 BST 迁移后的界面反应与 $\rho_c$ 稳定性尚待实验确认。
- **热膨胀系数（CTE）匹配缓解热应力：**Yang 等 [146] 近期将负热膨胀（NTE）颗粒引入 2 对 $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2/\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ 混合模块以匹配热膨胀系数，使界面热应力骤降 **71%**，在 $\Delta T = 350\;\mathrm{K}$ 下取得 **$8.4\%$ 创纪录效率**，并经 **$1{,}000\;\mathrm{h}$（$42\;\mathrm{d}$）连续热循环几乎零衰减**（图 6d）。

### 表 3. 代表性单级器件耦合转化效率与分协议扩散阻挡层服役可靠性基准

""" + t3_md + r"""

> 注：全部发电转化器件数值均直接取自 22 组原文核验单级发电数据库；$^{\dagger}$表示未在原文印刷 n 腿数值的商用 n-BTS 取敏感性中值 $zT_{\mathrm{avg,n}} = 0.80$（$[0.70, 0.90]$）或混合 n-$\mathrm{Mg}_3$ 取 $1.10$（$[1.00, 1.20]$），$\mathcal{R}_{\eta,\mathrm{couple}}$ 括号内给出完整敏感性区间。

### 6.4 n 型配对协同、碲资源约束与可持续性视角

超越单腿材料指标，两项系统级边界正深刻影响 p 型 BST 的产业上限。首先是**n 型配对腿的瓶颈效应**：传统织构 n 型 $\mathrm{Bi}_2(\mathrm{Te,Se})_3$ 各向异性更强且粉末加工类施主退化更剧烈，商用 n 腿 $zT_{\mathrm{avg}}$ 多受限于 $0.7\text{–}0.9$ [175, 177, 204–208]（尽管液相热变形 [206]、类施主抑制 [208] 与微制冷强织构设计 [207] 正逐步缩小差距）；将 p 型 BST 与高优值 n 型 $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$（$zT_{\mathrm{avg}} \approx 1.1\text{–}1.3$）配对可将模块效率推升至 $7.0\%\text{–}8.4\%$ [6, 25, 96, 144, 146, 202, 203]，前提是解决空气封装与异质 CTE 匹配。

其次是**碲元素稀缺性、单位瓦特成本（\$/W）与全生命周期回收** [209–212, 215]。碲几乎全部作为电解精炼铜的副产品回收，地壳丰度与铂相当（$\approx 1\;\mathrm{ppb}$），且面临 CdTe 光伏产业的激烈竞争 [211, 212, 215]。Yee 等 [210] 与 LeBlanc 等 [209] 的技术经济分析表明，在废热发电系统中换热器与基板成本常与热电材料本身相当；因此，通过**超低接触电阻（$\rho_c < 5\;\mu\Omega\cdot\mathrm{cm}^2$）支撑短腿化设计（$0.3\text{–}1.0\;\mathrm{mm}$）**以及**免切割烧结 [126] / 3D 打印 [33, 102] 消除锯缝损耗**，在降低 \$/W 与单位功率耗 Te 量方面远比在 $zT_{\max} > 1.5$ 之后继续追逐边际峰值更有效。同时，建立退役模块 Te/Bi 闭环回收体系并并行发展无碲体系（如 $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ / $\mathrm{MgAgSb}$ [213, 214]），可为吉瓦级热能回收提供长期资源韧性。

---

## 7. 建设性表征规范与双轨工程展望

### 7.1 面向实验作者与审稿人的建设性表征规范

国际多实验室比对（round-robin）研究表明，即使对均匀各向同性标准样品，不同实验室间 $zT$ 合成不确定度仍高达 $\pm 10\%\text{–}15\%$ [35–37]。在强各向异性、多相复合的 BST 块体中，省略测试轴向、未明示比热容 $C_p(T)$ 或忽视非弹性洛伦兹数边界，极易引入与材料真实增益同量级的系统偏差。在不增加不必要发表负担的前提下，采用 **表 4** 所列五项轻量化、建设性的表征与报告规范，将显著提升跨实验室复现率与产学研转化效率。

### 表 4. 面向 p 型 BST 研究作者与审稿人的建设性表征与核验规范清单

| 核心计量维度 | 最低报告要求 | 定量目标 / 诊断校验指标 | 主要规避的混淆风险 |
| :--- | :--- | :--- | :--- |
| **同向测试与双端点基准** | 明确 $S, \sigma, \kappa_{\mathrm{tot}}$ 相对于压制/生长/场方向的精确测试轴（$\parallel$ 或 $\perp$）并给出取向因子 $F$ | 同步报告匹配室温 $zT_{\mathrm{RT}}$（$300 \pm 5\;\mathrm{K}$）、应用温区 $zT_{\mathrm{avg}}$ 及 $\pm 5\%$ 内 $S^2\sigma T/\kappa$ 闭合 | 跨向 $zT$ 虚高（$25\%\text{–}60\%$）及峰温上移偏差（$+10.1\%$ 差值） |
| **透明热输运分解** | 给出原始 $\kappa_{\mathrm{tot}}(T)$、实测密度 $\rho$ 及明确 $C_p(T)$ 来源（DSC 实测 vs. 杜隆-珀蒂近似） | 将 $\kappa_{\mathrm{tot}} - L\sigma T$ 规范记为 $\kappa_{\mathrm{res}}$；当 $\kappa_{\mathrm{e}}/\kappa_{\mathrm{tot}} > 0.35$ 时加报 $L_{\mathrm{SPB}}$ 与 $f = 0.75$ 敏感性 | 非弹性洛伦兹压低（$f \approx 0.70\text{–}0.80$）导致的 $\kappa_{\mathrm{lat}}$ 降幅高估 |
| **规模化制造与力学准备度** | 披露坯体尺寸（$\varnothing \ge 20\;\mathrm{mm}$）、$\ge 2\text{–}3$ 批次离散度、空间微区 $S/\sigma$ 均匀性与力学指标 | 抗弯 $\ge 100\;\mathrm{MPa}$ 或抗压 $\ge 150\;\mathrm{MPa}$；制冷路线附 $\le 0.4\;\mathrm{mm}$ 微臂切割良率 | 实验室小压片不可放大、晶圆崩边与多腿电阻离散 |
| **双腿耦合器件转化指标** | 严格区分单腿、单对与 $N$ 对模块；同步印刷 $zT_{\mathrm{avg,p}}$ 与 $zT_{\mathrm{avg,n}}$、晶臂尺寸与实测 $(T_{\mathrm{c}}, T_{\mathrm{h}})$ | 同步报告 $\eta_{\mathrm{meas}}$、耦合 $\eta_{\mathrm{theo,couple}}$ 与 $\mathcal{R}_{\eta,\mathrm{couple}}$（全尺寸目标 $\ge 70\%$）；制冷须标明 $T_{\mathrm{h}}$ | 混淆表观 p 腿利用率与耦合保留率（$85.4\%$ 单对 vs. $57.1\%$ 全尺寸） |
| **界面与服役可靠性协议** | 明确 p/n 两侧阻挡层体系；测量老化前后 $\rho_c$；严格区分循环测量、慢热循环与快速热震 | 初始及老化后 $\rho_c < 10\;\mu\Omega\cdot\mathrm{cm}^2$；$\ge 200\text{–}1{,}000\;\mathrm{h}$ 老化后 $\Delta R_{\mathrm{in}}$ 与 $\Delta\eta$ 漂移 $< 5\%$ | Ni–Te 互扩散退化（$1{,}000\;\mathrm{h}$ $zT$ 降 $8\%\text{–}12\%$）与 CTE 脱层失效 |

### 7.2 双轨工程路线图

本综述从实验室到器件全链条分析的核心结论在于：**没有任何单一 p 型 BST 组分与微结构能够同时最优化制冷与发电两大应用场景**。图 7a 严格限定于 **Tier 1 与 Tier 2 标杆样品**（刻意排除方向未明示的 Tier 3 纪录作为推荐目标），在工作温度—室温塞贝克系数（$T\text{–}S_{\mathrm{RT}}$，副轴为空穴浓度 $p_{\mathrm{H}}$）平面上定量刻画了这一热力学分界：面向近室温制冷的轻掺杂组分（$S_{\mathrm{RT}} = 215\text{–}250\;\mu\mathrm{V\,K}^{-1}$，$p_{\mathrm{H}} \approx 1.2\text{–}2.2 \times 10^{19}\;\mathrm{cm}^{-3}$；如 Tier 1 标杆 C. Li 2020 [22]、W. Zhao 2024 [26] 及 Tier 2 热锻微制冷器 Zhuang 2024 [10]）峰温低于 $350\;\mathrm{K}$ 但在 $373\;\mathrm{K}$ 以上迅速受双极效应拖累；而面向中温发电的重掺杂合金（$S_{\mathrm{RT}} = 160\text{–}205\;\mu\mathrm{V\,K}^{-1}$，$p_{\mathrm{H}} \approx 2.5\text{–}4.8 \times 10^{19}\;\mathrm{cm}^{-3}$；如 Tier 1 标杆 Shin 2018 [68]、Lee 2022 [62]、H. Qin 2022 [57]）将高优值区延伸至 $450\text{–}523\;\mathrm{K}$，代价是牺牲室温制冷性能。图 7b 则汇总了五个转化阶段的增益保留记分卡，并严格遵从表 4 规范将界面稳定性拆分为等温老化与热循环/热震两项独立协议。据此，未来研究与产业开发应明确拆分为**双轨工程路线图**：

![图 7](figures_v4_en/Fig7_Dual_Track_Roadmap_v4.pdf)

*图 7. p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 双轨设计窗口定量图谱（严格限定 Tier 1–2 标杆）与实验室→器件全链条增益保留记分卡。（a）工作/峰值温度 $T$（$220\text{–}545\;\mathrm{K}$）与室温塞贝克系数 $S_{\mathrm{RT}}$（左轴）及近似空穴浓度 $p_{\mathrm{H}}$（右轴）平面，基于 41 篇常压核验研究（灰点）与 6 项严格 Tier 1 标杆工作温区横条 [22, 25, 26, 57, 62, 68]，定量划定**轨道 A（近室温帕尔帖制冷，$250\text{–}320\;\mathrm{K}$）**与**轨道 B（中低温发电，$300\text{–}523\;\mathrm{K}$）**两类互斥目标窗口；（b）全链条保留率记分卡，直观对照室温端点保真度（$+23.1\%$ 峰值 $\to +11.8\%$ 匹配室温）、洛伦兹稳健性（4/10 稳健 vs. 10/10 声称）与双腿耦合模块转化（$85.4\%$ p–n 单对 $\to 57.1\%$ 全尺寸）的定量衰减，以及抗弯强韧化（$35 \to 140\;\mathrm{MPa}$）与严格分协议的界面稳定性（等温老化：$88\%\text{–}92\%$ Ni vs. $>98\%$ $\mathrm{Ti}/\mathrm{TiTe}_2$；热循环/热震：$>98\%$ NTE 与 $\mathrm{Ti}/\mathrm{TiTe}_2$）的工程跃升。*

*Fig. 7. Quantitative Dual-Track Operating Window Map (strict Tier 1–2 benchmarks only, panel a) and Lab-to-Device Gain-Retention Scorecard with protocol-separated interfacial stability benchmarks (panel b) for p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ bulk thermoelectrics.*

- **轨道 A —— 近室温帕尔帖制冷（$250\text{–}320\;\mathrm{K}$；核心受控于同向室温保真度、微臂力学与低阻界面）：**锁定组分 $x = 0.45\text{–}0.52$（$S_{\mathrm{RT}} \approx 215\text{–}250\;\mu\mathrm{V\,K}^{-1}$，$p_{\mathrm{H}} \approx 1.2\text{–}2.2 \times 10^{19}\;\mathrm{cm}^{-3}$），以**严格同向 Tier 1/2 室温 $zT_{\mathrm{RT}} \ge 1.35\text{–}1.50$**（$295\text{–}305\;\mathrm{K}$ 实测，以 C. Li 2020 [22]、W. Zhao 2024 [26]、Zhuang 2024 [10] 与 Jin 2024 [25] 等严格标杆为基准）为核心指标；围绕高热流（$>50\;\mathrm{W\,cm}^{-2}$）微型制冷器对 $\le 0.4\;\mathrm{mm}$ 微臂阵列的需求，重点推进 **A-HF/热挤压增韧（抗弯 $\ge 100\text{–}140\;\mathrm{MPa}$）** 或 **SLM/免切割无崩边工艺**，耦合超低接触电阻（$\rho_c < 2\;\mu\Omega\cdot\mathrm{cm}^2$）与强织构 n 型 $\mathrm{Bi}_2(\mathrm{Te,Se})_3$ 或 $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$，推动商用单级制冷在 $T_{\mathrm{h}} = 300\;\mathrm{K}$ 突破 $\Delta T_{\max} = 72\text{–}78\;\mathrm{K}$。
- **轨道 B —— 中低温废热发电（$300\text{–}523\;\mathrm{K}$；受控于从材料表征到器件服役的全链条）：**锁定富 Sb 深能级/异价掺杂组分 $x = 0.35\text{–}0.45$（$S_{\mathrm{RT}} \approx 160\text{–}205\;\mu\mathrm{V\,K}^{-1}$，$p_{\mathrm{H}} \approx 2.5\text{–}4.8 \times 10^{19}\;\mathrm{cm}^{-3}$），借助洛伦兹稳健的半共格纳米夹杂或共格纳米孪晶将 $300\text{–}500\;\mathrm{K}$ 温区 **$zT_{\mathrm{avg}}$ 稳定推升至 $1.35\text{–}1.50$**；要将全尺寸（$>30$ 对）模块耦合效率保留率由当前 $57.1\%$ 提升至 **$\mathcal{R}_{\eta,\mathrm{couple}} \ge 70\%\text{–}75\%$**，必须与三项系统工程协同攻坚：（i）将配对 n 腿 $zT_{\mathrm{avg}}$ 提升至 $1.1$ 以上；（ii）以经 $\ge 1{,}000\;\mathrm{h}$ 等温老化与 $\ge 100$ 次热震分别独立验证的 $\mathrm{Ti}/\mathrm{TiTe}_2$、$\mathrm{Ni}_2\mathrm{SbTe}_2$ 或 NTE-CTE 匹配阻挡层取代电镀 Ni；（iii）通过短腿化、免切割制造与闭环回收压低单位功率耗碲量与 \$/W 成本。

唯有将材料探索与从实验室测量到模块服役的全工程链增益保留率深度对齐，p 型 BST 热电领域才能真正跨越“追逐单点峰值 $zT_{\max}$”的阶段，把过去二十年丰硕的科学积累转化为高效率、高可靠、低成本的下一代工业热电模块。

## 数据与代码可用性

本综述所依托的全部核验定量数据库（53 篇全温区曲线数字化块体核心库、80 篇扩充核验块体配对总库、22 组双腿耦合单级发电器件数据库、11 组帕尔帖制冷数据集、完整 D1–D8 洛伦兹数敏感性矩阵以及 219 篇经 Crossref 核验真实 DOI 的参考文献库）及配套 Python 统计分析与作图脚本均归档于补充材料与项目代码库中，将在论文发表后全面开放共享。

## 利益冲突声明

作者声明不存在任何潜在的利益冲突。

## 参考文献

"""
    return body + format_references() + "\n"


def main():
    full_zh = build_zh_manuscript()
    body_part, _ = full_zh.split("## 参考文献", 1)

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

    bad_pt = [m for m in re.findall(r"\b[Pp]-[Tt]ype\b", full_zh) if m != "p-type"]
    bad_pzh = re.findall(r"P\s*型", full_zh)
    visible_body = re.sub(r"\(figures_v4_en/[^)]+\)", "", body_part)
    int_ids = re.findall(r"\b(?:P\d{3}|v[34])\b", visible_body)

    assert "Ag2Te" not in visible_body and "Ag_2" not in visible_body
    assert "Cu–Se" not in visible_body and "Cu-Se" not in visible_body
    assert r"\mathrm{FeTe}_2" in visible_body
    assert r"介孔 $\mathrm{SiO}_2$" in visible_body

    print(f"ZH Citations in body: {len(cited)} / 219 | Undefined: {undef} | Uncited: {missing}")
    print(f"Non-lowercase p-type: {bad_pt} | Uppercase P型: {bad_pzh} | Internal IDs: {int_ids}")
    assert len(undef) == 0 and len(missing) == 0
    assert len(bad_pt) == 0 and len(bad_pzh) == 0 and len(int_ids) == 0

    out_md = ROOT / "BST_Review_v4_ZH_Manuscript.md"
    out_md.write_text(full_zh, encoding="utf-8")
    print(f"Wrote {out_md.name} ({len(body_part)} body chars, 219 refs)")


if __name__ == "__main__":
    main()
