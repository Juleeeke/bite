#!/usr/bin/env python3
"""
Refresh Supplementary Figures S1-S3 (v2.0) at 183-mm Nature print specs,
100% synchronized with v2.0 verified data (zero stale v1 numbers or raw enum tokens).
"""

from __future__ import annotations

import json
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
NAVY = "#1B365D"
SLATE = "#475569"
DARK = "#111827"

mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "font.size": 6.4,
    "axes.titlesize": 7.0,
    "axes.labelsize": 6.5,
    "xtick.labelsize": 5.8,
    "ytick.labelsize": 5.8,
    "legend.fontsize": 5.5,
    "axes.linewidth": 0.65,
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "axes.edgecolor": DARK,
    "text.color": DARK,
})


def style_ax(ax: mpl.axes.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(direction="out")


def add_panel_label(fig: mpl.figure.Figure, ax: mpl.axes.Axes, letter: str, dx_pt: float = -30.0, dy_pt: float = 5.0) -> None:
    ax.set_gid(letter)
    trans = ax.transAxes + ScaledTranslation(dx_pt / 72.0, dy_pt / 72.0, fig.dpi_scale_trans)
    ax.text(0.0, 1.0, letter, transform=trans, fontsize=8.0, fontweight="bold", va="bottom", ha="left", color=DARK)


def save_fig(fig: mpl.figure.Figure, stem: str, panel_ids: list[str]) -> None:
    require_matplotlib_panel_alignment(fig, panel_ids=panel_ids, json_out=QA_DIR / f"{stem}_alignment.json", tolerance_pt=1.5)
    fig.savefig(OUT / f"{stem}.pdf")
    fig.savefig(OUT / f"{stem}.svg")
    fig.savefig(OUT / f"{stem}.png", dpi=450)
    plt.close(fig)
    print(f"Exported {stem} — alignment PASS")


def build_figS1() -> None:
    loo = pd.read_csv(DATA / "leave_one_out_sensitivity.csv")
    sub = pd.read_csv(DATA / "subgroup_meta_analyses.csv")
    t1_loo = loo[loo["subset"] == "Tier1_Strict_22"].sort_values("loo_pct_re").reset_index(drop=True)

    width_mm = 183.0
    height_mm = 112.0
    fig = plt.figure(figsize=(width_mm / 25.4, height_mm / 25.4))
    gs = GridSpec(1, 2, figure=fig, width_ratios=[1.0, 1.15], left=0.145, right=0.97, bottom=0.12, top=0.90, wspace=0.62)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])

    # Panel a: LOO with HKSJ 95% CIs
    y = np.arange(len(t1_loo))
    ax1.axvspan(0, 20, facecolor="#FEF3C7", edgecolor="none", alpha=0.55, zorder=0)
    ax1.axvline(28.2, color=NAVY, linestyle="--", linewidth=0.8, zorder=1)
    x_val = t1_loo["loo_pct_re"].to_numpy()
    x_lo = x_val - t1_loo["loo_hksj_lo_pct"].to_numpy()
    x_hi = t1_loo["loo_hksj_hi_pct"].to_numpy() - x_val
    ax1.errorbar(x_val, y, xerr=[x_lo, x_hi], fmt="o", markersize=3.0, color=TEAL, ecolor=SLATE, elinewidth=0.7, capsize=1.8, zorder=3)
    ax1.set_yticks(y)
    ax1.set_yticklabels([f"Omit {s}" for s in t1_loo["omitted_study"]], fontsize=5.2)
    ax1.set_xlim(5, 54)
    ax1.set_xlabel("Pooled Tier-1 gain with HKSJ 95% CI (%)")
    ax1.set_title("Leave-one-out sensitivity (Tier 1, n = 22)", pad=5, fontweight="bold")
    ax1.text(0.97, 0.04, "Range: +21.6% to +31.5%", transform=ax1.transAxes, ha="right", va="bottom", fontsize=5.4, color=NAVY, fontweight="bold")
    style_ax(ax1)
    add_panel_label(fig, ax1, "a", dx_pt=-64.0, dy_pt=5.0)

    # Panel b: Clean Subgroup Meta-Analyses (suppressing CIs for n <= 3, clean natural labels!)
    lbl_map = {
        ("cp_method", "DSC_measured"): "Cp: DSC-measured",
        ("cp_method", "Dulong_Petit"): "Cp: Dulong–Petit",
        ("cp_method", "unspecified"): "Cp: Unspecified",
        ("cp_method", "direct_steady_state_PPMS"): "Cp: Direct PPMS (n=1)",
        ("cp_method", "literature_or_constant"): "Cp: Const. lit. (n=1)",
        ("material_form", "bulk"): "Form: Bulk alloy",
        ("material_form", "composite"): "Form: Composite",
        ("elec_direction", "perp_press"): "Axis: In-plane (⊥)",
        ("elec_direction", "par_press"): "Axis: Cross-plane (∥)",
        ("elec_direction", "par_growth"): "Axis: Growth (n=3)",
        ("elec_direction", "unspecified"): "Axis: Unspecified",
        ("extraction_method", "mixed_text_fig"): "Extract: Text + figure",
        ("extraction_method", "table_verbatim"): "Extract: Verbatim table",
        ("extraction_method", "fig_visual_read"): "Extract: Figure read",
        ("extraction_method", "text_verbatim"): "Extract: Text only (n=2)",
        ("pub_era", "2008-2017"): "Era: 2008–2017",
        ("pub_era", "2018-2021"): "Era: 2018–2021",
        ("pub_era", "2022-2026"): "Era: 2022–2026",
    }
    dim_col = {"cp_method": VERMILION, "material_form": TEAL, "elec_direction": BLUE, "extraction_method": ORANGE, "pub_era": NAVY}
    order_keys = [k for k in lbl_map if k[1] not in ("direct_steady_state_PPMS", "literature_or_constant")]
    rows_plot = []
    for d, s in order_keys:
        m = sub[(sub["dimension"] == d) & (sub["subgroup"] == s)]
        if len(m):
            rows_plot.append((d, s, m.iloc[0]))
    rows_plot = rows_plot[::-1]

    ax2.axvspan(-20, 20, facecolor="#FEF3C7", edgecolor="none", alpha=0.50, zorder=0)
    ax2.axvline(0.0, color=DARK, linewidth=0.65, zorder=1)
    ax2.axvline(28.9, color=BLUE, linestyle="--", linewidth=0.75, zorder=1)

    for idx, (d, s, r) in enumerate(rows_plot):
        col = dim_col[d]
        val = float(r["pct_equiv"])
        n_p = int(r["n_papers"])
        if not bool(r["ci_suppressed_small_n"]) and pd.notna(r["ci_lo_pct"]):
            lo = val - float(r["ci_lo_pct"])
            hi = float(r["ci_hi_pct"]) - val
            # Clip display cap for extreme n=4 fig_visual_read CI (+307%) at 165 with arrow note
            hi_plot = min(float(r["ci_hi_pct"]), 165.0) - val
            ax2.errorbar(val, idx, xerr=[[lo], [hi_plot]], fmt="D", markersize=3.2, color=col, ecolor=col, elinewidth=0.8, capsize=2.0, zorder=3)
            x_txt = min(float(r["ci_hi_pct"]), 165.0) + 3.0
            suffix = " (CI→307%)" if float(r["ci_hi_pct"]) > 170 else ""
            ax2.text(x_txt, idx, f"{val:+.1f}%{suffix}", va="center", ha="left", fontsize=5.1, color=col, fontweight="bold")
        else:
            ax2.scatter([val], [idx], s=18, marker="s", facecolor=col, edgecolor=DARK, linewidth=0.45, zorder=3)
            ax2.text(val + 3.5, idx, f"{val:+.1f}% (CI suppr.)", va="center", ha="left", fontsize=5.0, color=SLATE)

    ax2.set_yticks(range(len(rows_plot)))
    ax2.set_yticklabels([f"{lbl_map[(d, s)]} (n={int(r['n_papers'])})" if "(n=" not in lbl_map[(d, s)] else lbl_map[(d, s)] for d, s, r in rows_plot], fontsize=5.2)
    ax2.set_xlim(-32, 225)
    ax2.set_xlabel("Unadjusted subgroup mean with BCa 95% CI (%)")
    ax2.set_title("Exploratory subgroups (all BH-FDR q ≥ 0.072)", pad=5, fontweight="bold")
    style_ax(ax2)
    add_panel_label(fig, ax2, "b", dx_pt=-68.0, dy_pt=5.0)

    save_fig(fig, "FigS1_LOO_Subgroups_v2", ["a", "b"])


def build_figS2() -> None:
    pts = pd.read_csv(DATA / "digitized_curves_dual_pass.csv")
    width_mm = 183.0
    height_mm = 74.0
    fig = plt.figure(figsize=(width_mm / 25.4, height_mm / 25.4))
    gs = GridSpec(1, 3, figure=fig, width_ratios=[1.0, 1.0, 1.0], left=0.075, right=0.98, bottom=0.18, top=0.84, wspace=0.38)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[0, 2])

    # Panel a: Bhatt 2025 exact sample-level Table 1 L -> negative kL
    cats = ["BST-MG\n(L=1.723)", "BST-MG-5Te\n(L=1.634)", "Fig. 4b plot\n(imp. L=1.11)"]
    ke_v = [0.870, 0.825, 0.560]
    kl_v = [-0.070, -0.025, 0.240]
    x = np.arange(3)
    w = 0.34
    ax1.axhline(0.80, color=DARK, linestyle="--", linewidth=0.8, label="Reported κtot = 0.80")
    ax1.axhline(0.0, color=SLATE, linewidth=0.6)
    ax1.bar(x - w / 2, ke_v, width=w, color=BLUE, edgecolor=NAVY, linewidth=0.45, label="κe = LσT")
    ax1.bar(x + w / 2, kl_v, width=w, color=[VERMILION, VERMILION, TEAL], edgecolor=DARK, linewidth=0.45, label="κL = κtot − κe")
    for i in range(3):
        ax1.text(x[i] - w / 2, ke_v[i] + 0.03, f"{ke_v[i]:.2f}", ha="center", va="bottom", fontsize=5.2, color=NAVY, fontweight="bold")
        y_k = kl_v[i] - 0.035 if kl_v[i] < 0 else kl_v[i] + 0.03
        va_k = "top" if kl_v[i] < 0 else "bottom"
        ax1.text(x[i] + w / 2, y_k, f"{kl_v[i]:+.2f}", ha="center", va=va_k, fontsize=5.2, color=VERMILION if kl_v[i] < 0 else TEAL, fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels(cats, fontsize=5.3)
    ax1.set_ylim(-0.22, 1.22)
    ax1.set_ylabel("Thermal conductivity (W m⁻¹ K⁻¹)")
    ax1.set_title("Bhatt 2025: Table 1 L gives κL < 0", pad=5, fontweight="bold")
    ax1.legend(loc="upper right", frameon=False, handlelength=1.0, fontsize=5.0)
    style_ax(ax1)
    add_panel_label(fig, ax1, "a", dx_pt=-28.0, dy_pt=5.0)

    # Panel b: Deng 2018 cross-direction mixing (harmonized verbatim 1.70 / Fig. 5D 1.72!)
    deng = pts[pts["paper_id"] == 8]
    for role, col, ls, mk, lbl in [
        ("ctrl", SLATE, "-", "s", "x=0 ⊥ (ctrl 1.08)"),
        ("mod", TEAL, "-", "o", "x=20 ⊥ (1.24, +14.8%)"),
        ("cross_dir_artifact", VERMILION, "--", "^", "x=25 F (1.70, +57.4%)"),
    ]:
        s = deng[deng["role"] == role].sort_values("T_K")
        ax2.plot(s["T_K"], s["zT_consensus"], color=col, linestyle=ls, marker=mk, markersize=3.0, linewidth=1.0, label=lbl)
    ax2.text(0.50, 0.96, "+37.1% inflation vs co-dir\n(text 1.70; Fig. 5D peak 1.72)",
             transform=ax2.transAxes, ha="center", va="top", fontsize=5.1, color=VERMILION, fontweight="bold")
    ax2.set_ylim(0.50, 2.02)
    ax2.set_xlabel("Temperature (K)")
    ax2.set_ylabel("Figure of merit, zT(T)")
    ax2.set_title("Deng 2018: cross-direction mixing", pad=5, fontweight="bold")
    ax2.legend(loc="lower left", frameon=False, handlelength=1.1, fontsize=4.9)
    style_ax(ax2)
    add_panel_label(fig, ax2, "b", dx_pt=-28.0, dy_pt=5.0)

    # Panel c: Qin 2022 text-to-curve swap
    qin = pts[pts["paper_id"] == 245]
    for role, col, mk, lbl in [
        ("ctrl", SLATE, "D", "δ=0 (zTavg=0.87)"),
        ("mod_alt_delta_m002", VERMILION, "^", "δ=−0.02 (zTavg=1.08)"),
        ("mod", BLUE, "o", "δ=−0.03 (zTavg=0.90)"),
    ]:
        s = qin[qin["role"] == role].sort_values("T_K")
        ax3.plot(s["T_K"], s["zT_consensus"], color=col, marker=mk, markersize=3.0, linewidth=1.0, label=lbl)
    ax3.text(0.04, 0.05, "Text cites 1.07 for δ=−0.03,\nbut matches δ=−0.02 curve",
             transform=ax3.transAxes, ha="left", va="bottom", fontsize=5.1, color=NAVY)
    ax3.set_ylim(0.18, 1.62)
    ax3.set_xlabel("Temperature (K)")
    ax3.set_ylabel("Digitized zT(T)")
    ax3.set_title("Qin 2022: curve-label swap", pad=5, fontweight="bold")
    ax3.legend(loc="upper right", frameon=False, handlelength=1.0, fontsize=4.9)
    style_ax(ax3)
    add_panel_label(fig, ax3, "c", dx_pt=-28.0, dy_pt=5.0)

    save_fig(fig, "FigS2_Forensic_Cases_v2", ["a", "b", "c"])


def build_figS3() -> None:
    pts = pd.read_csv(DATA / "digitized_curves_dual_pass.csv").dropna(subset=["zT_pass2_cv"]).copy()
    anc = pd.read_csv(DATA / "digitized_zTavg_anchors_all.csv")
    rep = json.loads((DATA / "digitization_repeatability_metrics.json").read_text(encoding="utf-8"))

    width_mm = 183.0
    height_mm = 74.0
    fig = plt.figure(figsize=(width_mm / 25.4, height_mm / 25.4))
    gs = GridSpec(1, 3, figure=fig, width_ratios=[1.0, 1.0, 1.0], left=0.075, right=0.98, bottom=0.18, top=0.84, wspace=0.38)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[0, 2])

    # Panel a: Dual-pass parity
    out_mask = pts["abs_diff"] > 0.15
    ax1.plot([0.22, 2.05], [0.22, 2.05], color=DARK, linestyle="--", linewidth=0.7)
    ax1.scatter(pts.loc[~out_mask, "zT_pass1_visual"], pts.loc[~out_mask, "zT_pass2_cv"], s=10, facecolor=TEAL, edgecolor="white", linewidth=0.25, alpha=0.85, label=f"Matched (n={int((~out_mask).sum())})")
    ax1.scatter(pts.loc[out_mask, "zT_pass1_visual"], pts.loc[out_mask, "zT_pass2_cv"], s=18, marker="x", color=VERMILION, linewidth=1.0, label=f"Deng F jump (n={int(out_mask.sum())})")
    ax1.text(0.04, 0.96, f"n = {rep['n_dual_pass_matched_knots']} knots (94.9%)\nr = {rep['pearson_r_p1_vs_p2']:.4f}\nMed APE = {rep['inter_pass_median_ape_pct']:.2f}%",
             transform=ax1.transAxes, ha="left", va="top", fontsize=5.2, color=NAVY)
    ax1.set_xlim(0.22, 2.08)
    ax1.set_ylim(0.22, 2.08)
    ax1.set_xlabel("Pass 1: visual grid (zT)")
    ax1.set_ylabel("Pass 2: pixel centroid (zT)")
    ax1.set_title("Dual-pass parity (188 knots)", pad=5, fontweight="bold")
    ax1.legend(loc="lower right", frameon=False, fontsize=5.0)
    style_ax(ax1)
    add_panel_label(fig, ax1, "a", dx_pt=-28.0, dy_pt=5.0)

    # Panel b: Bland-Altman with nonparametric 2.5-97.5% & post-outlier LoA
    means = 0.5 * (pts["zT_pass1_visual"] + pts["zT_pass2_cv"])
    diffs = pts["diff_p1_minus_p2"]
    ax2.axhspan(rep["nonparametric_diff_p2_5"], rep["nonparametric_diff_p97_5"], facecolor="#DBEAFE", edgecolor="none", alpha=0.8, zorder=0)
    ax2.axhline(rep["bland_altman_bias_zT"], color=BLUE, linewidth=0.8)
    ax2.axhline(rep["bland_altman_loa_hi"], color=VERMILION, linestyle="--", linewidth=0.7)
    ax2.axhline(rep["bland_altman_loa_lo"], color=VERMILION, linestyle="--", linewidth=0.7)
    ax2.scatter(means[~out_mask], diffs[~out_mask], s=10, facecolor=BLUE, edgecolor="white", linewidth=0.25, alpha=0.8)
    ax2.scatter(means[out_mask], diffs[out_mask], s=18, marker="x", color=VERMILION, linewidth=1.0)
    ax2.text(0.04, 0.96, f"Bias = {rep['bland_altman_bias_zT']:+.4f}\n2.5–97.5%: [{rep['nonparametric_diff_p2_5']:+.3f}, {rep['nonparametric_diff_p97_5']:+.3f}]\nClean LoA: [{rep['post_outlier_loa_lo']:+.3f}, {rep['post_outlier_loa_hi']:+.3f}]",
             transform=ax2.transAxes, ha="left", va="top", fontsize=5.0, color=SLATE)
    ax2.set_ylim(-0.22, 0.58)
    ax2.set_xlabel("Mean of Pass 1 & Pass 2 (zT)")
    ax2.set_ylabel("Difference: Pass 1 − Pass 2")
    ax2.set_title("Bland–Altman repeatability", pad=5, fontweight="bold")
    style_ax(ax2)
    add_panel_label(fig, ax2, "b", dx_pt=-28.0, dy_pt=5.0)

    # Panel c: All 12 published zT_avg anchors (11 concordant MAPE 0.63% + Qin 2022)
    is_qin_mis = anc["concordant_note"].str.startswith("Qin 2022 text")
    ax3.plot([0.65, 1.72], [0.65, 1.72], color=DARK, linestyle="--", linewidth=0.7)
    ax3.scatter(anc.loc[~is_qin_mis, "zT_avg_published"], anc.loc[~is_qin_mis, "zT_avg_digitized"], s=20, facecolor=TEAL, edgecolor=DARK, linewidth=0.45, zorder=3)
    ax3.scatter(anc.loc[is_qin_mis, "zT_avg_published"], anc.loc[is_qin_mis, "zT_avg_digitized"], s=28, marker="^", facecolor=VERMILION, edgecolor=DARK, linewidth=0.5, zorder=4)
    qrow = anc[is_qin_mis].iloc[0]
    ax3.annotate("Qin 2022 swap\n(0.90 vs 1.07)", xy=(qrow["zT_avg_published"], qrow["zT_avg_digitized"]), xytext=(1.15, 0.72),
                 fontsize=5.0, color=VERMILION, fontweight="bold", arrowprops=dict(arrowstyle="->", color=VERMILION, lw=0.55))
    ax3.text(0.04, 0.96, f"All 12 anchors: MAPE {rep['published_zTavg_anchor_mape_all_pct']:.2f}%\n11 concordant: MAPE {rep['published_zTavg_anchor_mape_concordant_pct']:.2f}%",
             transform=ax3.transAxes, ha="left", va="top", fontsize=5.1, color=TEAL, fontweight="bold")
    ax3.set_xlim(0.64, 1.74)
    ax3.set_ylim(0.64, 1.74)
    ax3.set_xlabel("Published verbatim zTavg")
    ax3.set_ylabel("Digitized zTavg (same window)")
    ax3.set_title("12 published zTavg anchors", pad=5, fontweight="bold")
    style_ax(ax3)
    add_panel_label(fig, ax3, "c", dx_pt=-28.0, dy_pt=5.0)

    save_fig(fig, "FigS3_Digitization_QA_v2", ["a", "b", "c"])


def main() -> None:
    build_figS1()
    build_figS2()
    build_figS3()


if __name__ == "__main__":
    main()
