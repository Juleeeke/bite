#!/usr/bin/env python3
"""
Nature Communications Print-Spec Main Figures 1-3 (v2.1 — Zero-Collision Print Polish).

Strict print specifications:
  - Physical width: exact 183 mm (double-column Nature Communications width).
  - Typography: DejaVu Sans / Arial / Helvetica, 5.5-7.5 pt labels, 8.0 pt bold lowercase panel letters,
    Unicode symbols (zero sub-5pt mathtext glyphs).
  - Vector + Raster exports: .svg (svg.fonttype='none'), .pdf (pdf.fonttype=42),
    600 dpi LZW .tiff, and 600 dpi .png.
  - Render-time panel alignment gate: require_matplotlib_panel_alignment() <= 1.5 pt.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.transforms import ScaledTranslation
import numpy as np
import pandas as pd

SKILL_SCRIPTS = Path("/Users/juleyau/.gemini/config/skills/nature-figure/scripts")
if str(SKILL_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SKILL_SCRIPTS))
from audit_panel_alignment import require_matplotlib_panel_alignment

ROOT = Path("/Users/juleyau/code/综述/gemini_track/06_nc_audit_article")
DATA = ROOT / "data"
OUT = ROOT / "figures_v2_print"
QA_DIR = OUT / "qa_reports"
OUT.mkdir(parents=True, exist_ok=True)
QA_DIR.mkdir(parents=True, exist_ok=True)

BLUE = "#0072B2"
VERMILION = "#D55E00"
TEAL = "#009E73"
ORANGE = "#E69F00"
PURPLE = "#CC79A7"
SKY = "#56B4E9"
NAVY = "#1B365D"
SLATE = "#475569"
LIGHT_GRAY = "#E2E8F0"
MID_GRAY = "#94A3B8"
DARK = "#111827"

mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "font.size": 6.6,
    "axes.titlesize": 7.2,
    "axes.labelsize": 6.8,
    "xtick.labelsize": 6.0,
    "ytick.labelsize": 6.0,
    "legend.fontsize": 5.8,
    "axes.linewidth": 0.65,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "lines.linewidth": 1.1,
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.edgecolor": DARK,
    "text.color": DARK,
    "axes.labelcolor": DARK,
    "xtick.color": DARK,
    "ytick.color": DARK,
})


def safe_ln(val: float) -> float:
    """Strictly positive log transform with explicit non-positive guard."""
    if not 0 < val:
        raise ValueError(f"Non-positive value passed to log: {val}")
    return math.log(val)


def style_ax(ax: mpl.axes.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(direction="out")


def add_panel_label(fig: mpl.figure.Figure, ax: mpl.axes.Axes, letter: str, dx_pt: float = -24.0, dy_pt: float = 5.0) -> None:
    ax.set_gid(letter)
    trans = ax.transAxes + ScaledTranslation(dx_pt / 72.0, dy_pt / 72.0, fig.dpi_scale_trans)
    ax.text(0.0, 1.0, letter, transform=trans, fontsize=8.0, fontweight="bold", va="bottom", ha="left", color=DARK)


def save_print_figure(fig: mpl.figure.Figure, stem: str, panel_ids: list[str] | None = None) -> None:
    require_matplotlib_panel_alignment(
        fig,
        panel_ids=panel_ids,
        json_out=QA_DIR / f"{stem}_alignment.json",
        tolerance_pt=1.5,
        gutter_tolerance_pt=1.5,
    )
    fig.savefig(OUT / f"{stem}.svg")
    fig.savefig(OUT / f"{stem}.pdf")
    fig.savefig(OUT / f"{stem}.tiff", dpi=600, pil_kwargs={"compression": "tiff_lzw"})
    fig.savefig(OUT / f"{stem}.png", dpi=600)
    plt.close(fig)
    print(f"Exported {stem} (.svg, .pdf, 600-dpi .tiff/.png) — alignment PASS")


# ---------------------------------------------------------------------------
# FIGURE 1: PRISMA Publisher Accessibility & Cumulative Rigor Waterfall
# ---------------------------------------------------------------------------
def build_fig1(stats_d: dict) -> None:
    pub_df = pd.read_csv(DATA / "prisma_publisher_audit.csv")
    wf_df = pd.read_csv(DATA / "survival_waterfall.csv")

    width_mm = 183.0
    height_mm = 104.0
    fig = plt.figure(figsize=(width_mm / 25.4, height_mm / 25.4))
    gs = GridSpec(1, 2, figure=fig, width_ratios=[1.0, 1.12], left=0.13, right=0.97, bottom=0.13, top=0.88, wspace=0.55)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])

    # Panel a: Publisher bibliographic share vs retrieved & in-scope counts
    top_pubs = ["Elsevier", "Wiley", "ACS", "RSC", "Springer", "AIP / APS", "MDPI", "Nature Portfolio", "AAAS (Science)", "Other"]
    p_sub = pub_df.set_index("publisher_group").loc[top_pubs].reset_index()
    iop_row = pub_df[pub_df["publisher_group"] == "IOP"].iloc[0]
    other_idx = p_sub[p_sub["publisher_group"] == "Other"].index[0]
    for col in ("bib_300", "retrieved_124", "in_scope_57"):
        p_sub.loc[other_idx, col] += int(iop_row[col])
    p_sub = p_sub.iloc[::-1].reset_index(drop=True)

    y_pos = np.arange(len(p_sub))
    h = 0.38
    ax1.barh(y_pos + h / 2, p_sub["bib_300"], height=h, color=LIGHT_GRAY, edgecolor=SLATE, linewidth=0.45, label="Bibliographic (n = 300)")
    ax1.barh(y_pos - h / 2, p_sub["retrieved_124"], height=h, color=SKY, edgecolor=BLUE, linewidth=0.45, label="Retrieved PDFs (n = 124)")
    ax1.barh(y_pos - h / 2, p_sub["in_scope_57"], height=h, color=BLUE, edgecolor=NAVY, linewidth=0.45, label="In-scope BST (n = 57)")

    for i, r in p_sub.iterrows():
        x_end = max(r["bib_300"], r["retrieved_124"])
        lbl = f"{int(r['in_scope_57'])}/{int(r['bib_300'])}"
        col_txt = VERMILION if r["publisher_group"] == "Elsevier" else DARK
        fw = "bold" if r["publisher_group"] in ("Elsevier", "ACS", "RSC") else "normal"
        ax1.text(x_end + 1.8, i, lbl, va="center", ha="left", fontsize=5.7, color=col_txt, fontweight=fw)

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(p_sub["publisher_group"])
    ax1.set_xlim(0, 106)
    ax1.set_xlabel("Papers (in-scope / bibliographic)")
    ax1.set_title("Publisher access & PRISMA attrition", pad=6, fontweight="bold")
    # Place legend in open mid-right space strictly right of short middle bars (x > 46, y in 1..4)
    ax1.legend(loc=(0.45, 0.14), frameon=False, handlelength=1.0, borderpad=0.1, labelspacing=0.35, fontsize=5.6)
    style_ax(ax1)
    add_panel_label(fig, ax1, "a", dx_pt=-54.0, dy_pt=6.0)

    # Panel b: Cumulative Rigor Survival Waterfall
    short_labels = [
        "1. In-scope bulk BST",
        "2. Within-paper control",
        "3. Positive peak zT claim",
        "4a. No algebraic/dir fail",
        "4b. Explicitly checked",
        "5. Co-directional pair",
        "6. Single-factor (Tier 1)",
        "7. Exceeds +15% floor",
        "8. Exceeds +20% floor",
        "9. Control zT ≥ 0.90",
        "10. Control zT ≥ 1.00",
        "11. Stability / repro.",
    ]
    counts = wf_df["n_papers"].to_numpy()
    y_wf = np.arange(len(short_labels))[::-1]
    colors_wf = [SLATE, SLATE, ORANGE, SKY, SKY, BLUE, BLUE, TEAL, TEAL, NAVY, VERMILION, VERMILION]
    ax2.barh(y_wf, counts, height=0.66, color=colors_wf, edgecolor=DARK, linewidth=0.45)
    for yv, cnt in zip(y_wf, counts):
        pct57 = cnt / 57.0 * 100.0
        ax2.text(cnt + 1.2, yv, f"{cnt} ({pct57:.1f}%)", va="center", ha="left", fontsize=5.7, color=DARK)

    ax2.set_yticks(y_wf)
    ax2.set_yticklabels(short_labels)
    ax2.set_xlim(0, 76)
    ax2.set_xlabel("Surviving primary papers (n, % of 57)")
    ax2.set_title("Cumulative rigor-gate survival waterfall", pad=6, fontweight="bold")
    style_ax(ax2)
    add_panel_label(fig, ax2, "b", dx_pt=-64.0, dy_pt=6.0)

    save_print_figure(fig, "Fig1_PRISMA_Waterfall_v2", panel_ids=["a", "b"])


# ---------------------------------------------------------------------------
# FIGURE 2: Pairing Rigor Tiers & Matched Multi-Metric Survival
# ---------------------------------------------------------------------------
def build_fig2(stats_d: dict) -> None:
    pairs = pd.read_csv(DATA / "paired_meta_dataset_verified.csv")
    n_before = len(pairs)
    prim = pairs[(pairs["is_primary_pair"] == True) & pairs["lnR_zT_max"].notna()].copy()
    n_after = len(prim)
    assert n_after == 53 and n_before >= n_after

    width_mm = 183.0
    height_mm = 102.0
    fig = plt.figure(figsize=(width_mm / 25.4, height_mm / 25.4))
    gs = GridSpec(1, 2, figure=fig, width_ratios=[1.22, 1.0], left=0.09, right=0.97, bottom=0.16, top=0.86, wspace=0.30)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])

    tiers = [
        ("Tier1_Strict_CoDir_SingleFactor", "Tier 1\nCo-dir, 1-fac.\n(n = 22)", BLUE),
        ("Tier2_CoDir_CoVaried", "Tier 2\nCo-dir, multi\n(n = 13)", TEAL),
        ("Tier3_Direction_Unreported", "Tier 3\nDir. unrep.\n(n = 16)", ORANGE),
        ("Tier4_CrossDir_or_PhysicsFail", "Tier 4\nCross / fail\n(n = 2)", VERMILION),
    ]
    ln15 = safe_ln(1.15)
    ln20 = safe_ln(1.20)
    ax1.axhspan(-ln20, ln20, color="#FEF3C7", alpha=0.55, zorder=0, label="±20% round-robin floor")
    ax1.axhspan(-ln15, ln15, color="#FDE68A", alpha=0.55, zorder=0, label="±15% within-lab band")
    ax1.axhline(0.0, color=SLATE, linestyle="--", linewidth=0.75, zorder=1)

    by_tier = stats_d["survival_zT_max_primary"]["by_tier"]
    for idx, (tkey, _, col) in enumerate(tiers):
        sub = prim[prim["rigor_tier"] == tkey]["lnR_zT_max"].sort_values().to_numpy()
        ord_idx = np.arange(len(sub))
        offsets = ((ord_idx % 5) - 2.0) * 0.068 if len(sub) > 4 else (np.linspace(-0.12, 0.12, len(sub)) if len(sub) > 1 else np.array([0.0]))
        ax1.scatter(idx + offsets, sub, s=15, facecolor=col, edgecolor="white", linewidth=0.4, alpha=0.88, zorder=3)

        tb = by_tier[tkey]["cluster_boot"]
        if not tb["ci_suppressed_small_n"]:
            mean_v, lo_v, hi_v, med_v = tb["mean"], tb["ci_lo"], tb["ci_hi"], tb["median"]
            ax1.errorbar(idx + 0.27, mean_v, yerr=[[mean_v - lo_v], [hi_v - mean_v]],
                         fmt="D", markersize=3.6, color=DARK, ecolor=DARK, elinewidth=0.95, capsize=2.4, zorder=5)
            ax1.plot([idx - 0.17, idx + 0.17], [med_v, med_v], color=DARK, linewidth=1.2, zorder=4)
            ax1.text(idx + 0.27, hi_v + 0.055, f"+{tb['pct_equiv']:.1f}%", ha="center", va="bottom", fontsize=5.7, fontweight="bold", color=DARK)
        else:
            ax1.text(idx, sub[0] - 0.08, "−54.5%", ha="center", va="top", fontsize=5.6, color=VERMILION)
            ax1.text(idx, sub[1] + 0.07, "+46.7%", ha="center", va="bottom", fontsize=5.6, color=VERMILION)

    ax1.set_xticks(range(len(tiers)))
    ax1.set_xticklabels([t[1] for t in tiers])
    ax1.set_xlim(-0.48, 3.55)
    ax1.set_ylim(-1.05, 1.78)  # Generous top headroom so stat text never touches Tier 3 max (1.39)!
    ax1.set_ylabel("Paired peak gain, ln(zTmax,mod / zTmax,ctrl)")
    ax1.set_title("Peak zT survival across rigor tiers", pad=6, fontweight="bold")
    ax1.text(0.02, 0.97, "Tiers 1–3: Kruskal–Wallis H = 0.23, P = 0.892\nTier 1 vs Tier 3: Mann–Whitney P = 0.701",
             transform=ax1.transAxes, va="top", ha="left", fontsize=5.6, color=SLATE)
    ax1.legend(loc="lower left", frameon=False, handlelength=1.0, borderpad=0.1, fontsize=5.6)
    style_ax(ax1)
    add_panel_label(fig, ax1, "a", dx_pt=-32.0, dy_pt=6.0)

    # Panel b: Strict Tier-1 vs Shared 3-Metric Tier-1 Intersection (n = 11)
    rt_t1 = stats_d["survival_zT_RT_primary"]["tier1_only"]
    mx_t1 = stats_d["survival_zT_max_primary"]["by_tier"]["Tier1_Strict_CoDir_SingleFactor"]["cluster_boot"]
    av_t1 = stats_d["survival_zT_avg_primary"]["tier1_only"]
    sh = stats_d["shared_3metric_intersection"]
    sh_rt, sh_mx, sh_av = sh["tier1_shared3_zT_RT"], sh["tier1_shared3_zT_max"], sh["tier1_shared3_zT_avg"]

    metrics_lbl = ["zTRT\n(300 K)", "zTmax\n(Peak)", "zTavg\n(Broad-T)"]
    x_m = np.arange(3)
    w = 0.34

    t1_vals = [rt_t1["pct_equiv"], mx_t1["pct_equiv"], av_t1["pct_equiv"]]
    t1_lo = [rt_t1["pct_equiv"] - rt_t1["pct_lo"], mx_t1["pct_equiv"] - mx_t1["pct_lo"], av_t1["pct_equiv"] - av_t1["pct_lo"]]
    t1_hi = [rt_t1["pct_hi"] - rt_t1["pct_equiv"], mx_t1["pct_hi"] - mx_t1["pct_equiv"], av_t1["pct_hi"] - av_t1["pct_equiv"]]

    sh_vals = [sh_rt["pct_equiv"], sh_mx["pct_equiv"], sh_av["pct_equiv"]]
    sh_lo = [sh_rt["pct_equiv"] - sh_rt["pct_lo"], sh_mx["pct_equiv"] - sh_mx["pct_lo"], sh_av["pct_equiv"] - sh_av["pct_lo"]]
    sh_hi = [sh_rt["pct_hi"] - sh_rt["pct_equiv"], sh_mx["pct_hi"] - sh_mx["pct_equiv"], sh_av["pct_hi"] - sh_av["pct_equiv"]]

    ax2.axhspan(-20, 20, color="#FEF3C7", alpha=0.45, zorder=0)
    ax2.axhline(0, color=SLATE, linestyle="--", linewidth=0.75, zorder=1)
    ax2.bar(x_m - w / 2, t1_vals, width=w, color=BLUE, edgecolor=NAVY, linewidth=0.5, label="All Tier 1 (n = 20, 22, 11)", zorder=2)
    ax2.errorbar(x_m - w / 2, t1_vals, yerr=[t1_lo, t1_hi], fmt="none", ecolor=DARK, elinewidth=0.9, capsize=2.4, zorder=4)

    ax2.bar(x_m + w / 2, sh_vals, width=w, color=TEAL, edgecolor=DARK, linewidth=0.5, label="Shared Tier-1 (n = 11)", zorder=2)
    ax2.errorbar(x_m + w / 2, sh_vals, yerr=[sh_lo, sh_hi], fmt="none", ecolor=DARK, elinewidth=0.9, capsize=2.4, zorder=4)

    for i in range(3):
        off_l = -0.05 if i == 2 else 0.0
        off_r = 0.05 if i == 2 else 0.0
        ax2.text(x_m[i] - w / 2 + off_l, t1_vals[i] + t1_hi[i] + 2.5, f"+{t1_vals[i]:.1f}%", ha="center", va="bottom", fontsize=5.5, color=NAVY, fontweight="bold")
        ax2.text(x_m[i] + w / 2 + off_r, sh_vals[i] + sh_hi[i] + 2.5, f"+{sh_vals[i]:.1f}%", ha="center", va="bottom", fontsize=5.5, color=TEAL, fontweight="bold")

    ax2.set_xticks(x_m)
    ax2.set_xticklabels(metrics_lbl)
    ax2.set_ylim(-30, 82)
    ax2.set_ylabel("Mean relative gain with BCa 95% CI (%)")
    ax2.set_title("Metric divergence in matched Tier 1", pad=6, fontweight="bold")
    # Put legend cleanly at top-left above bars (y > 60) and Wilcoxon stats in open bottom-right below -20%
    ax2.legend(loc="upper left", frameon=False, handlelength=1.0, borderpad=0.1, fontsize=5.6)
    ax2.text(0.98, 0.03, "Shared n = 11: max vs RT P = 0.0068 | avg vs max P = 0.032",
             transform=ax2.transAxes, va="bottom", ha="right", fontsize=5.4, color=SLATE)
    style_ax(ax2)
    add_panel_label(fig, ax2, "b", dx_pt=-32.0, dy_pt=6.0)

    save_print_figure(fig, "Fig2_Tier_Survival_MultiMetric_v2", panel_ids=["a", "b"])


# ---------------------------------------------------------------------------
# FIGURE 3: Degeneracy-Aware Lorenz Stress Test & WF Error Propagation
# ---------------------------------------------------------------------------
def build_fig3(stats_d: dict) -> None:
    grid = pd.read_csv(DATA / "lorenz_stress_degeneracy_grid.csv")
    lsum = pd.read_csv(DATA / "lorenz_stress_summary.csv")
    prim_s = lsum[lsum["is_primary_pair"] == True].copy()
    prim_g = grid[grid["is_primary_pair"] == True].copy()

    width_mm = 183.0
    height_mm = 98.0
    fig = plt.figure(figsize=(width_mm / 25.4, height_mm / 25.4))
    gs = GridSpec(1, 3, figure=fig, width_ratios=[1.0, 1.0, 1.0], left=0.08, right=0.98, bottom=0.16, top=0.86, wspace=0.52)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[0, 2])

    # Panel a: Degeneracy-aware proportional inelastic trajectories f in [0.65, 1.15]
    subst_ids = set(prim_s[prim_s["degen_class"].str.startswith("Substantive_")]["pair_id"])
    f_cand = stats_d["lorenz_stress_test_v2"]["f_candolfi_anchor"]
    ln085 = safe_ln(0.85)

    ax1.axvspan(f_cand, 1.00, facecolor="#EFF6FF", edgecolor="none", linewidth=0.0, alpha=0.90, zorder=0)
    ax1.axhline(0.0, color=SLATE, linestyle="--", linewidth=0.65, zorder=1)
    ax1.axhline(ln085, color=VERMILION, linestyle=":", linewidth=0.75, zorder=1)
    ax1.axvline(f_cand, ymin=0.22, ymax=0.74, color=NAVY, linestyle="--", linewidth=0.7, zorder=1)
    ax1.axvline(1.00, ymin=0.22, ymax=0.74, color=SLATE, linestyle="-", linewidth=0.55, alpha=0.6, zorder=1)

    for pid in subst_ids:
        sub = prim_g[(prim_g["pair_id"] == pid) & prim_g["lnR_kL"].notna()].sort_values("f_scale")
        # Keep strictly above -2.45 (where kL_mod approaches 0 at extreme f=1.15)
        sub_vis = sub[sub["lnR_kL"] >= -2.45]
        cls = prim_s.loc[prim_s["pair_id"] == pid, "degen_class"].iloc[0]
        if cls == "Substantive_Robust_gt15pct_All_Inelastic":
            ax1.plot(sub_vis["f_scale"], sub_vis["lnR_kL"], color=BLUE, alpha=0.35, linewidth=0.75, zorder=2)
        else:
            ax1.plot(sub_vis["f_scale"], sub_vis["lnR_kL"], color=VERMILION, alpha=0.85, linewidth=1.0, zorder=3)

    tong = prim_g[prim_g["pair_id"] == "P250-01"].sort_values("f_scale")
    ax1.plot(tong["f_scale"], tong["lnR_kL"], color=DARK, linewidth=1.35, zorder=4)
    ax1.annotate("Tong 2022 (−20.5→−0.5%)", xy=(0.742, -0.005), xytext=(0.755, 0.22),
                 fontsize=5.2, color=DARK, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=DARK, lw=0.6))

    ax1.text(0.87, 0.48, "f = 0.74–1.00", ha="center", va="top", fontsize=5.3, color=NAVY)
    ax1.text(0.66, -2.02, "Robust ≥15% (22/30)", ha="left", va="top", fontsize=5.2, color=BLUE, fontweight="bold")
    ax1.text(0.66, -2.26, "Atten. <15% (8/30)", ha="left", va="top", fontsize=5.2, color=VERMILION, fontweight="bold")
    ax1.set_xlim(0.64, 1.17)
    ax1.set_ylim(-2.55, 0.56)
    ax1.set_xlabel("Inelastic scaling, f = L / LSPB(η)")
    ax1.set_ylabel("Lattice ratio, ln(κL,mod / κL,ctrl)")
    ax1.set_title("Degeneracy-aware sweep", pad=6, fontweight="bold")
    style_ax(ax1)
    add_panel_label(fig, ax1, "a", dx_pt=-28.0, dy_pt=6.0)

    # Panel b: Clean stratified classification of all 48 primary pairs
    dc = stats_d["lorenz_stress_test_v2"]["degen_class_counts_primary"]
    cat_labels = ["Robust ≥15%", "Atten. <15%", "Base <15%", "No red.", "κL ≤ 0"]
    cat_vals = [
        dc.get("Substantive_Robust_gt15pct_All_Inelastic", 0),
        dc.get("Substantive_Attenuated_lt15pct_at_Candolfi_f", 0),
        dc.get("Baseline_Modest_lt15pct_Stable", 0) + dc.get("Baseline_Modest_lt15pct_SignFlip", 0),
        dc.get("No_Reduction_at_SPB", 0),
        dc.get("Unphysical_Negative_kL_at_SPB", 0),
    ]
    cat_cols = [BLUE, VERMILION, ORANGE, MID_GRAY, DARK]
    y_c = np.arange(len(cat_labels))[::-1]
    ax2.barh(y_c, cat_vals, height=0.60, color=cat_cols, edgecolor=DARK, linewidth=0.45)
    for yv, cnt in zip(y_c, cat_vals):
        ax2.text(cnt + 0.7, yv, f"{cnt} ({cnt/48*100:.0f}%)", va="center", ha="left", fontsize=5.6, color=DARK)
    ax2.set_yticks(y_c)
    ax2.set_yticklabels(cat_labels)
    ax2.set_xlim(0, 34)
    ax2.set_ylim(-0.6, 4.7)
    ax2.set_xlabel("Primary pairs (n = 48)")
    ax2.set_title("Stratified κL survival", pad=6, fontweight="bold")
    ax2.text(0.97, 0.04, "Substantive: 22/30 (73.3%)\nWF amp. med: 1.83×",
             transform=ax2.transAxes, ha="right", va="bottom", fontsize=5.4, color=SLATE)
    style_ax(ax2)
    add_panel_label(fig, ax2, "b", dx_pt=-36.0, dy_pt=6.0)

    # Panel c: Sub-Cahill & inelastic shift kL_mod(SPB) vs kL_mod(Candolfi f=0.742)
    x_spb = prim_s["kL_mod_spb"].to_numpy()
    y_cnd = prim_s["kL_mod_candolfi_f"].to_numpy()
    ax3.axvspan(-0.15, 0.31, facecolor="#FEE2E2", edgecolor="none", linewidth=0.0, alpha=0.50, zorder=0)
    ax3.axhspan(-0.15, 0.31, facecolor="#FEE2E2", edgecolor="none", linewidth=0.0, alpha=0.30, zorder=0)
    ax3.axvline(0.31, ymin=0.0, ymax=0.78, color=VERMILION, linestyle="--", linewidth=0.7, zorder=1)
    ax3.axhline(0.31, xmin=0.0, xmax=0.95, color=VERMILION, linestyle="--", linewidth=0.7, zorder=1)
    ax3.plot([-0.10, 1.32], [-0.10, 1.32], color=SLATE, linestyle=":", linewidth=0.7, zorder=1)

    ax3.scatter(x_spb, y_cnd, s=15, facecolor=BLUE, edgecolor="white", linewidth=0.35, alpha=0.85, zorder=3)
    highlights = [
        ("P159-01", "Zhou 2025", (0.58, 0.12), VERMILION),
        ("P176-01", "Bhatt 2025", (0.58, -0.06), DARK),
        ("P222-01", "Fortulan 2024", (0.58, 0.36), ORANGE),
    ]
    for pid, lbl, xy_txt, hcol in highlights:
        row = prim_s[prim_s["pair_id"] == pid].iloc[0]
        ax3.scatter([row["kL_mod_spb"]], [row["kL_mod_candolfi_f"]], s=24, facecolor=hcol, edgecolor=DARK, linewidth=0.55, zorder=5)
        ax3.annotate(lbl, xy=(row["kL_mod_spb"], row["kL_mod_candolfi_f"]), xytext=xy_txt,
                     fontsize=5.3, color=hcol, fontweight="bold",
                     arrowprops=dict(arrowstyle="->", color=hcol, lw=0.55))

    ax3.text(0.36, 1.50, "Med ΔκL = +0.124\nCahill = 0.31 W m⁻¹ K⁻¹",
             ha="left", va="top", fontsize=5.3, color=SLATE)
    ax3.set_xlim(-0.14, 1.38)
    ax3.set_ylim(-0.14, 1.58)
    ax3.set_xlabel("κL,mod at SPB (W m⁻¹ K⁻¹)")
    ax3.set_ylabel("κL,mod at f = 0.742 (W m⁻¹ K⁻¹)")
    ax3.set_title("Sub-Cahill & inelastic shift", pad=6, fontweight="bold")
    style_ax(ax3)
    add_panel_label(fig, ax3, "c", dx_pt=-28.0, dy_pt=6.0)

    save_print_figure(fig, "Fig3_Lorenz_Stress_Test_v2", panel_ids=["a", "b", "c"])


def main() -> None:
    stats_d = json.loads((DATA / "nc_audit_master_stats.json").read_text(encoding="utf-8"))
    build_fig1(stats_d)
    build_fig2(stats_d)
    build_fig3(stats_d)


if __name__ == "__main__":
    main()
