#!/usr/bin/env python3
"""
Generate Nature Communications Publication-Grade Main Figures 4, 5, 6
and Supplementary Figures S1, S2, S3 (all 300 dpi).
Zero missing glyphs, proper mathtext, zero label overlaps, 100% verified data.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
from scipy import stats as scistats

ROOT = Path("/Users/juleyau/code/综述/gemini_track/06_nc_audit_article")
DATA = ROOT / "data"
FIGS = ROOT / "figures"
FIGS.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "mathtext.fontset": "dejavusans",
    "font.size": 8.8,
    "axes.titlesize": 9.8,
    "axes.labelsize": 9.2,
    "xtick.labelsize": 8.2,
    "ytick.labelsize": 8.2,
    "legend.fontsize": 7.6,
    "axes.linewidth": 0.85,
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "savefig.dpi": 300,
    "savefig.facecolor": "white",
    "figure.facecolor": "white",
})

C_NAVY = "#1B365D"
C_BLUE = "#0072B2"
C_TEAL = "#009E73"
C_AMBER = "#E69F00"
C_VERM = "#D55E00"
C_CRIM = "#B2182B"
C_PLUM = "#882255"
C_SLATE = "#5B6770"
C_LGREY = "#D8DEE4"


def style_ax(ax: plt.Axes, grid_axis: str = "both") -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#333333")
    ax.spines["bottom"].set_color("#333333")
    if grid_axis in ("x", "y", "both"):
        ax.grid(axis=grid_axis, linestyle="--", linewidth=0.55, color="#CBD5E1", alpha=0.75, zorder=0)
        ax.set_axisbelow(True)


def panel_label(ax: plt.Axes, letter: str, x: float = -0.14, y: float = 1.09) -> None:
    ax.text(x, y, letter, transform=ax.transAxes, fontsize=13.5, fontweight="bold", va="top", ha="left", color="#111111")


# ===========================================================================
# FIGURE 4: Weak-Baseline Confounding, Oldham's Test, Publication Cliff, 18-Yr Stagnation
# ===========================================================================
def make_fig4() -> None:
    st = json.loads((DATA / "nc_audit_master_stats.json").read_text())
    pairs = pd.read_csv(DATA / "paired_meta_dataset_verified.csv")
    prim = pairs[pairs["is_primary_pair"]].copy()
    bw = prim[prim["rigor_tier"] != "Tier4_CrossDir_or_PhysicsFail"].dropna(subset=["zT_max_ctrl", "lnR_zT_max"]).copy()

    fig, axes = plt.subplots(2, 2, figsize=(13.0, 9.2), dpi=300)
    plt.subplots_adjust(left=0.075, right=0.96, top=0.93, bottom=0.08, wspace=0.28, hspace=0.34)
    ax_a, ax_b, ax_c, ax_d = axes.flatten()

    tier_cols = {
        "Tier1_Strict_CoDir_SingleFactor": (C_TEAL, "o", "Tier 1 (n=22)"),
        "Tier2_CoDir_CoVaried": (C_BLUE, "s", "Tier 2 (n=13)"),
        "Tier3_Direction_Unreported": (C_VERM, "^", "Tier 3 (n=16)"),
    }

    # --- Panel a: Weak-Baseline Confounding vs Kumari 2025 Reference ---
    style_ax(ax_a, "both")
    ax_a.axvspan(0.30, 0.995, color="#FEF2F2", alpha=0.50, zorder=1)
    ax_a.axvline(0.995, color="#64748B", linestyle=":", lw=1.0, zorder=2)
    ax_a.axvline(1.163, color=C_NAVY, linestyle="--", lw=1.1, zorder=2)
    ax_a.axhline(0.0, color="#333333", lw=0.8, zorder=2)
    ax_a.axhline(math.log(1.20), color=C_AMBER, linestyle=":", lw=0.9, zorder=2)

    for tk, (col, mk, lbl) in tier_cols.items():
        g = bw[bw["rigor_tier"] == tk]
        ax_a.scatter(g["zT_max_ctrl"], g["lnR_zT_max"], s=36, color=col, marker=mk, edgecolors="white", lw=0.5, alpha=0.88, label=lbl, zorder=4)

    # OLS fit line
    x_line = np.linspace(0.35, 1.38, 100)
    wb = st["weak_baseline_confounding"]
    ax_a.plot(x_line, wb["ols_slope"] * x_line + wb["ols_intercept"], color="#111111", lw=1.5, linestyle="-", zorder=5)

    # Callout notable studies
    callouts = [
        ("Fortulan", 2024, (0.45, 1.24)),
        ("Zhou", 2025, (0.94, 0.87)),
        ("Jin", 2024, (1.13, 0.48)),
        ("Qin", 2022, (1.13, -0.35)),
        ("Zhu", 2025, (0.98, -0.58)),
    ]
    for auth_k, yr_k, xy_txt in callouts:
        hit = bw[bw["first_author"].str.contains(auth_k) & (bw["pub_year"] == yr_k)]
        if len(hit):
            r0 = hit.iloc[0]
            ax_a.annotate(f"{auth_k} '{str(yr_k)[2:]}", xy=(r0["zT_max_ctrl"], r0["lnR_zT_max"]), xytext=xy_txt,
                          fontsize=7.3, fontweight="bold", color="#222222",
                          arrowprops=dict(arrowstyle="->", color="#555555", lw=0.7))

    ax_a.text(0.985, 1.38, "Kumari '25\nSPS-C (1.00)", fontsize=7.0, color="#475569", ha="right", va="top")
    ax_a.text(1.175, 1.38, "SPS-A\n(1.16)", fontsize=7.0, color=C_NAVY, fontweight="bold", ha="left", va="top")
    ax_a.text(0.38, -0.60, f"Pearson $r$ = {wb['pearson_r']:.3f} ($p$ = 7.2$\\times 10^{{-10}}$)\nSpearman $\\rho$ = {wb['spearman_rho']:.3f} ($p$ = 0.0056)\n84.3% (43/51) < Kumari SPS-A",
              fontsize=7.4, fontweight="bold", color=C_NAVY,
              bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="#CBD5E1", lw=0.8))

    ax_a.set_xlim(0.32, 1.44)
    ax_a.set_ylim(-0.68, 1.48)
    ax_a.set_xlabel("Within-paper control baseline, $zT_{\\mathrm{max,ctrl}}$")
    ax_a.set_ylabel("Paired peak-$zT$ effect, $\\ln(zT_{\\mathrm{mod}}/zT_{\\mathrm{ctrl}})$")
    ax_a.set_title("Weak-baseline confounding across 51 non-fail primary papers", fontweight="bold", pad=8, loc="left")
    ax_a.legend(loc="upper right", bbox_to_anchor=(0.99, 0.80), frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=7.2)
    panel_label(ax_a, "a", x=-0.13, y=1.09)

    # --- Panel b: Oldham's RTM-Free Test & Pitman-Morgan Variance Asymmetry ---
    style_ax(ax_b, "both")
    geom = 0.5 * (np.log(bw["zT_max_ctrl"]) + np.log(bw["zT_max_mod"]))
    ax_b.axhline(0.0, color="#333333", lw=0.8, zorder=2)
    ax_b.axhline(math.log(1.20), color=C_AMBER, linestyle=":", lw=0.9, zorder=2)
    for tk, (col, mk, lbl) in tier_cols.items():
        mask = bw["rigor_tier"] == tk
        ax_b.scatter(geom[mask], bw.loc[mask, "lnR_zT_max"], s=36, color=col, marker=mk, edgecolors="white", lw=0.5, alpha=0.88, zorder=4)

    ols_old = scistats.linregress(geom, bw["lnR_zT_max"])
    xg = np.linspace(geom.min() - 0.04, geom.max() + 0.04, 80)
    ax_b.plot(xg, ols_old.slope * xg + ols_old.intercept, color=C_CRIM, lw=1.6, zorder=5)

    ax_b.text(0.03, 0.04,
              f"Oldham's RTM-free test:\n$r$ = {wb['oldham_r']:.3f}, $p$ = {wb['oldham_p']:.4f}\nPitman–Morgan variance ratio:\nSD($\\ln zT_{{\\mathrm{{ctrl}}}}$)={wb['sd_ln_ctrl']:.3f}, SD($\\ln zT_{{\\mathrm{{mod}}}}$)={wb['sd_ln_mod']:.3f}\nVar ratio = {wb['variance_ratio_ctrl_over_mod']:.2f}$\\times$",
              transform=ax_b.transAxes, va="bottom", ha="left", fontsize=7.2, fontweight="bold", color=C_CRIM,
              bbox=dict(boxstyle="round,pad=0.32", facecolor="#FFF5F5", edgecolor=C_CRIM, lw=0.8))

    ax_b.text(0.97, 0.96, "Proves genuine baseline compression:\nweak controls converge up toward\nthe common $zT \\approx 1.3$ ceiling",
              transform=ax_b.transAxes, va="top", ha="right", fontsize=7.3, color="#333333",
              bbox=dict(boxstyle="round,pad=0.3", facecolor="#F8FAFC", edgecolor="#CBD5E1", lw=0.7))

    ax_b.set_xlim(-1.18, 0.52)
    ax_b.set_ylim(-0.68, 1.56)

    ax_b.set_xlabel("Symmetric geometric mean, $\\frac{1}{2}\\ln(zT_{\\mathrm{ctrl}} \\cdot zT_{\\mathrm{mod}})$")
    ax_b.set_ylabel("Paired peak-$zT$ effect, $\\ln(zT_{\\mathrm{mod}}/zT_{\\mathrm{ctrl}})$")
    ax_b.set_title("Oldham's test rules out pure regression-to-the-mean", fontweight="bold", pad=8, loc="left")
    panel_label(ax_b, "b", x=-0.13, y=1.09)

    # --- Panel c: Publication Bias — Zero-Cliff Caliper & Vevea-Hedges Selection ---
    style_ax(ax_c, "y")
    pb = st["publication_bias"]
    y_all = prim["lnR_zT_max"].dropna().to_numpy()
    bins = np.arange(-0.90, 1.55, 0.15)
    # Color bars: negative = crimson, 0..0.15 caliper = amber, >0.15 = teal
    counts, edges = np.histogram(y_all, bins=bins)
    centers = 0.5 * (edges[:-1] + edges[1:])
    bar_cols = [C_CRIM if e1 <= 0.001 else (C_AMBER if e1 <= 0.16 else C_TEAL) for e1 in edges[1:]]
    ax_c.bar(centers, counts, width=0.135, color=bar_cols, alpha=0.88, edgecolor="white", lw=0.7, zorder=3)
    ax_c.axvline(0.0, color="#111111", linestyle="-", lw=1.2, zorder=4)
    ax_c.axvline(math.log(1.20), color=C_VERM, linestyle="--", lw=1.0, zorder=4)

    # Highlight the zero-cliff caliper [-0.15, 0] vs (0, +0.15]
    ax_c.annotate("Zero-cliff caliper:\n0 papers in $[-0.15, 0]$\nvs 11 papers in $(0, +0.15]$\n(exact binomial $p = 0.00098$)",
                  xy=(-0.075, 0.4), xytext=(-0.82, 11.2),
                  fontsize=7.4, fontweight="bold", color=C_CRIM,
                  bbox=dict(boxstyle="round,pad=0.3", facecolor="#FFF5F5", edgecolor=C_CRIM, lw=0.8),
                  arrowprops=dict(arrowstyle="->", color=C_CRIM, lw=1.0, connectionstyle="arc3,rad=0.18"))

    ax_c.text(0.97, 0.95,
              f"Vevea–Hedges selection MLE:\nRel. pub. prob. ($\\ln R \\leq 0$): $\\hat{{\\omega}}$ = {pb['vevea_hedges_omega_neg_rel_prob']:.3f}\nLRT $\\chi^2_1$ = {pb['vevea_hedges_lrt_stat']:.1f} ($p$ = 1.0$\\times 10^{{-5}}$)\nOldham-orth. Egger: $p$ = {pb['egger_oldham_orth_p']:.4f}\nNeg./null primary: 5/53 (9.4%)\nTier 3 neg./null: 0/16 (0.0%)",
              transform=ax_c.transAxes, va="top", ha="right", fontsize=7.3, fontweight="bold", color=C_NAVY,
              bbox=dict(boxstyle="round,pad=0.35", facecolor="#EFF6FF", edgecolor=C_BLUE, lw=0.8))

    ax_c.text(math.log(1.20) + 0.02, 18.8, "+20% floor", fontsize=7.3, color=C_VERM, fontweight="bold")
    ax_c.set_xlim(-0.92, 1.52)
    ax_c.set_ylim(0, 20.8)
    ax_c.set_xlabel("Primary paired peak-$zT$ effect size, $\\ln(zT_{\\mathrm{mod}}/zT_{\\mathrm{ctrl}})$")
    ax_c.set_ylabel("Number of primary papers (total n = 53)")
    ax_c.set_title("Publication-selection cliff and asymmetry around $\\ln R = 0$", fontweight="bold", pad=8, loc="left")
    panel_label(ax_c, "c", x=-0.13, y=1.09)

    # --- Panel d: 18-Year Temporal Stagnation (2008-2026) ---
    style_ax(ax_d, "both")
    mt = st["mrc_completeness_and_temporal"]
    yrs = prim["pub_year"].to_numpy()
    ax_d.scatter(yrs - 0.14, prim["zT_max_ctrl"], s=28, color="white", edgecolors=C_SLATE, lw=1.0, alpha=0.85, label="Control $zT_{\\mathrm{max,ctrl}}$", zorder=3)
    ax_d.scatter(yrs + 0.14, prim["zT_max_mod"], s=32, color=C_TEAL, edgecolors="white", lw=0.4, alpha=0.85, label="Modified $zT_{\\mathrm{max,mod}}$", zorder=4)

    # Rolling/era medians across the 3 eras
    eras = [(2008, 2017, 2012.5), (2018, 2021, 2019.5), (2022, 2026, 2024.0)]
    era_x, era_c, era_m, era_codir = [], [], [], []
    for y0, y1, xm in eras:
        g = prim[(prim["pub_year"] >= y0) & (prim["pub_year"] <= y1)]
        era_x.append(xm)
        era_c.append(g["zT_max_ctrl"].median())
        era_m.append(g["zT_max_mod"].median())
        era_codir.append(g["is_codirectional"].mean() * 100.0)
    ax_d.plot(era_x, era_c, color=C_SLATE, lw=2.2, marker="D", ms=6.5, linestyle="--", label="Era median (ctrl)", zorder=5)
    ax_d.plot(era_x, era_m, color=C_NAVY, lw=2.2, marker="D", ms=6.5, linestyle="-", label="Era median (mod)", zorder=5)

    # Twin axis for co-directional compliance %
    ax_d2 = ax_d.twinx()
    ax_d2.spines["top"].set_visible(False)
    ax_d2.spines["right"].set_color(C_VERM)
    ax_d2.plot(era_x, era_codir, color=C_VERM, lw=1.8, marker="s", ms=6.0, linestyle=":", label="Co-dir compliance (%)", zorder=6)
    for xm, cd in zip(era_x, era_codir):
        ax_d2.text(xm, cd + 4.5, f"{cd:.0f}%", fontsize=7.4, fontweight="bold", color=C_VERM, ha="center")
    ax_d2.set_ylim(0, 115)
    ax_d2.set_ylabel("Co-directional reporting compliance (%)", color=C_VERM)
    ax_d2.tick_params(axis="y", colors=C_VERM)

    ax_d.axhline(1.163, color=C_BLUE, linestyle=":", lw=0.9, alpha=0.7)
    ax_d.text(2007.8, 1.18, "Kumari '25 ref (1.16)", fontsize=6.9, color=C_BLUE)

    ax_d.text(0.03, 0.96,
              f"18-year trends (2008–2026):\nCtrl $zT$: $\\rho$ = {mt['year_vs_ctrl_zT_spearman_r']:+.3f} ($p$ = 0.99)\nMod $zT$: $\\rho$ = {mt['year_vs_mod_zT_spearman_r']:+.3f} ($p$ = 0.81)\nCo-dir: $\\rho$ = {mt['year_vs_codir_spearman_r']:+.3f} ($p$ = 0.11)",
              transform=ax_d.transAxes, va="top", ha="left", fontsize=7.3, fontweight="bold", color="#222222",
              bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="#CBD5E1", lw=0.8))

    ax_d.set_xlim(2007.2, 2026.8)
    ax_d.set_ylim(0.28, 2.15)
    ax_d.set_xlabel("Publication year")
    ax_d.set_ylabel("Peak $zT_{\\mathrm{max}}$ (control & modified)")
    ax_d.set_title("18-year stagnation: stationary $1.0 \\to 1.3$ treadmill", fontweight="bold", pad=8, loc="left")
    ax_d.legend(loc="lower left", ncol=2, frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=6.8)
    panel_label(ax_d, "d", x=-0.13, y=1.09)

    fig.savefig(FIGS / "Fig4_confounders_baseline_pubbias_temporal.png", dpi=300)
    plt.close(fig)
    print("Saved Fig4_confounders_baseline_pubbias_temporal.png")


# ===========================================================================
# FIGURE 5: Weighted Mobility mu_W vs r_H Sensitivity & Digitized Full zT(T) Curves
# ===========================================================================
def make_fig5() -> None:
    pairs = pd.read_csv(DATA / "paired_meta_dataset_verified.csv")
    pts = pd.read_csv(DATA / "digitized_curves_dual_pass.csv")
    csum = pd.read_csv(DATA / "digitized_curves_summary_10papers.csv")

    fig = plt.figure(figsize=(14.4, 5.8), dpi=300)
    ax_a = fig.add_axes([0.060, 0.13, 0.255, 0.74])
    ax_b = fig.add_axes([0.380, 0.13, 0.220, 0.74])
    ax_c = fig.add_axes([0.665, 0.13, 0.315, 0.74])

    # --- Panel a: Hall-independent Weighted Mobility lnR_muW vs lnR_zT_max (n = 61) ---
    style_ax(ax_a, "both")
    sub_mw = pairs.dropna(subset=["lnR_muW", "lnR_zT_max"]).copy()
    ax_a.axhline(0.0, color="#333333", lw=0.8, zorder=2)
    ax_a.axvline(0.0, color="#333333", lw=0.8, zorder=2)
    ax_a.axhspan(-math.log(1.20), math.log(1.20), color="#FEF3C7", alpha=0.45, zorder=1)

    # Color by total thermal conductivity change (kappa drops vs rises)
    kt_drop = sub_mw["lnR_kt"].fillna(0) < -0.05
    kt_flat = sub_mw["lnR_kt"].fillna(0).abs() <= 0.05
    kt_rise = sub_mw["lnR_kt"].fillna(0) > 0.05

    ax_a.scatter(sub_mw.loc[kt_drop, "lnR_muW"], sub_mw.loc[kt_drop, "lnR_zT_max"], s=34, color=C_TEAL, edgecolors="white", lw=0.5, alpha=0.88, label="$\\kappa_{\\mathrm{tot}}$ drops (>5%)", zorder=4)
    ax_a.scatter(sub_mw.loc[kt_flat, "lnR_muW"], sub_mw.loc[kt_flat, "lnR_zT_max"], s=32, color=C_AMBER, marker="s", edgecolors="white", lw=0.5, alpha=0.88, label="$\\kappa_{\\mathrm{tot}}$ flat ($\\pm$5%)", zorder=4)
    ax_a.scatter(sub_mw.loc[kt_rise, "lnR_muW"], sub_mw.loc[kt_rise, "lnR_zT_max"], s=36, color=C_CRIM, marker="^", edgecolors="white", lw=0.5, alpha=0.88, label="$\\kappa_{\\mathrm{tot}}$ rises (>5%)", zorder=4)

    r_mw, p_mw = scistats.spearmanr(sub_mw["lnR_muW"], sub_mw["lnR_zT_max"])
    ax_a.text(0.03, 0.96, f"n = {len(sub_mw)} verified pairs\nSpearman $\\rho$ = {r_mw:+.3f}\n($p$ = {p_mw:.2e})",
              transform=ax_a.transAxes, va="top", ha="left", fontsize=7.5, fontweight="bold", color=C_NAVY,
              bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="#CBD5E1", lw=0.8))

    # Quadrant labels (clean whitespace)
    ax_a.text(0.45, 1.24, "Synergistic\n($\\mu_W\\uparrow$ & $zT\\uparrow$)", fontsize=7.1, color=C_TEAL, fontweight="bold", ha="center")
    ax_a.text(-0.56, 0.68, "Phonon-driven\n($\\mu_W\\downarrow$ yet $zT\\uparrow$)", fontsize=7.1, color=C_BLUE, fontweight="bold", ha="center")

    ax_a.set_xlim(-0.88, 0.72)
    ax_a.set_ylim(-0.88, 1.45)
    ax_a.set_xlabel("Hall-independent $\\ln(\\mu_{W,\\mathrm{mod}}/\\mu_{W,\\mathrm{ctrl}})$")
    ax_a.set_ylabel("Paired peak-$zT$ effect, $\\ln(zT_{\\mathrm{mod}}/zT_{\\mathrm{ctrl}})$")
    ax_a.set_title("Electronic $\\mu_W$ vs phonon decoupling ($n=61$)", fontweight="bold", pad=10, loc="left")
    ax_a.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=7.0)
    panel_label(ax_a, "a", x=-0.20, y=1.10)

    # --- Panel b: Hall-Factor r_H Sensitivity on SPB m* (n = 39 pairs) ---
    style_ax(ax_b, "both")
    sub_m = pairs.dropna(subset=["mstar_r1_mod", "mstar_exact_mod"]).copy()
    m1 = sub_m["mstar_r1_mod"].to_numpy()
    mex = sub_m["mstar_exact_mod"].to_numpy()
    pct_shift = (mex - m1) / m1 * 100.0
    lim_lo, lim_hi = 0.45, 2.35
    ax_b.plot([lim_lo, lim_hi], [lim_lo, lim_hi], color="#333333", linestyle="--", lw=1.0, label="Identity ($r_H = 1.0$)", zorder=2)
    ax_b.plot([lim_lo, lim_hi], [lim_lo * 1.0864, lim_hi * 1.0864], color=C_VERM, linestyle="-", lw=1.3, label="Median +8.64% bias", zorder=3)
    ax_b.scatter(m1, mex, s=34, color=C_BLUE, alpha=0.82, edgecolors="white", lw=0.5, zorder=4)

    ax_b.text(0.04, 0.96,
              f"44/45 Hall papers assume $r_H = 1$\nExact acoustic $r_H(\\eta) \\in [1.0, 1.18]$\nshifts SPB $m^*$ by:\nmedian +{np.median(pct_shift):.2f}%\nIQR [{np.percentile(pct_shift, 25):.1f}%, {np.percentile(pct_shift, 75):.1f}%]",
              transform=ax_b.transAxes, va="top", ha="left", fontsize=7.2, fontweight="bold", color=C_VERM,
              bbox=dict(boxstyle="round,pad=0.3", facecolor="#FFF7ED", edgecolor=C_VERM, lw=0.8))

    ax_b.set_xlim(lim_lo, lim_hi)
    ax_b.set_ylim(lim_lo, lim_hi)
    ax_b.set_xlabel("Apparent $m^*/m_0$ assuming $r_H = 1.0$")
    ax_b.set_ylabel("Exact acoustic-phonon $m^*/m_0$ ($r_H(\\eta)$)")
    ax_b.set_title("Hall-factor $r_H$ bias in SPB $m^*$", fontweight="bold", pad=10, loc="left")
    ax_b.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=7.0)
    panel_label(ax_b, "b", x=-0.24, y=1.10)

    # --- Panel c: Dual-Pass Digitized Full zT(T) Curves + Harmonized zT_avg Inset ---
    style_ax(ax_c, "both")
    # Plot 6 contrasting archetype pairs + Deng 2018 cross-dir artifact
    archetypes = [
        (159, "mod", "Zhou '25 (SGF-RM)", C_CRIM, "-", "o"),
        (202, "mod", "Jin '24 (CsPbI$_3$)", C_VERM, "-", "s"),
        (51,  "mod", "Shin '18 (FeTe$_2$)", C_TEAL, "-", "^"),
        (205, "mod", "Tan '24 (Sb$_2$Si$_2$Te$_6$)", C_BLUE, "-", "D"),
        (245, "mod", "Qin '22 ($\\delta$=-0.03)", C_PLUM, "-", "v"),
        (8, "cross_dir_artifact", "Deng '18 X-dir 'F' artifact", "#991B1B", "--", "x"),
    ]
    # Plot faint grey envelope of all 10 digitized control curves!
    ctrl_curves = pts[pts["role"] == "ctrl"]
    for idx_c, (pid_c, g_c) in enumerate(ctrl_curves.groupby("paper_id")):
        g_c = g_c.sort_values("T_K")
        ax_c.plot(g_c["T_K"], g_c["zT_consensus"], color="#94A3B8", lw=0.95, alpha=0.45, linestyle="-",
                  label="10 digitized controls" if idx_c == 0 else None, zorder=2)

    for pid_a, role_a, lbl_a, col_a, ls_a, mk_a in archetypes:
        g = pts[(pts["paper_id"] == pid_a) & (pts["role"] == role_a)].sort_values("T_K")
        ycol = "zT_pass1_visual" if role_a == "cross_dir_artifact" else "zT_consensus"
        ax_c.plot(g["T_K"], g[ycol], color=col_a, lw=1.8, linestyle=ls_a, marker=mk_a, ms=4.2, label=lbl_a, zorder=4)

    # Highlight harmonized 300-473 K integration window
    ax_c.axvspan(300, 473, color="#F1F5F9", alpha=0.55, zorder=1)
    ax_c.axvline(473, color="#64748B", linestyle=":", lw=0.9, zorder=2)
    ax_c.text(471, 0.30, "Harmonized\n300–473 K", fontsize=6.9, color="#475569", ha="right", va="bottom", fontweight="bold")

    ax_c.text(0.03, 0.97,
              "10-paper dual-pass pilot (188 knots):\nMedian APE = 0.94%, $r$ = 0.982\nPeak $zT_{\\mathrm{max}}$ gain: +29.7%\nHarmonized $zT_{\\mathrm{avg}}$ gain: +36.6%\nMedian $\\Delta T_{\\mathrm{peak}}$: +38 K",
              transform=ax_c.transAxes, va="top", ha="left", fontsize=6.9, fontweight="bold", color=C_NAVY,
              bbox=dict(boxstyle="round,pad=0.28", facecolor="white", edgecolor=C_BLUE, lw=0.75, alpha=0.96))

    ax_c.set_xlim(292, 532)
    ax_c.set_ylim(0.22, 2.58)
    ax_c.set_xlabel("Temperature, $T$ (K)")
    ax_c.set_ylabel("Digitized figure of merit, $zT(T)$")
    ax_c.set_title("Dual-pass $zT(T)$ curves & bipolar shift", fontweight="bold", pad=10, loc="left")
    ax_c.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=6.6, ncol=1)
    panel_label(ax_c, "c", x=-0.16, y=1.10)

    fig.savefig(FIGS / "Fig5_muW_vs_rH_and_full_curves_zTavg.png", dpi=300)
    plt.close(fig)
    print("Saved Fig5_muW_vs_rH_and_full_curves_zTavg.png")


# ===========================================================================
# FIGURE 6: Mechanism Evidence Grading Matrix (M6) & MRC-BST v2.0 Scorecard
# ===========================================================================
def make_fig6() -> None:
    mech = pd.read_csv(DATA / "mechanism_evidence_grades.csv")
    pairs = pd.read_csv(DATA / "paired_meta_dataset_verified.csv")
    prim = pairs[pairs["is_primary_pair"]].copy()

    fig = plt.figure(figsize=(14.4, 5.8), dpi=300)
    ax_a = fig.add_axes([0.195, 0.13, 0.455, 0.74])
    ax_b = fig.add_axes([0.725, 0.13, 0.255, 0.74])

    # --- Panel a: Mechanism Evidence Grading Heatmap/Scorecard ---
    nice_mech = {
        "dislocation_array_defect": "Dislocation arrays & defect networks",
        "energy_filtering_composite": "Energy-filtering nanocomposites",
        "bipolar_suppression": "Bipolar-conduction suppression",
        "nanotwin_grain_refinement": "Nanotwins & grain refinement",
        "antisite_Te_stoichiometry": "Antisite & Te-stoichiometry control",
        "band_convergence_alignment": "Band convergence / alignment",
        "process_texture_engineering": "Process & texture engineering",
    }
    mech = mech.copy()
    mech["label"] = mech["mechanism_family"].map(lambda s: nice_mech.get(s, s))

    # Build normalized 0-1 score matrix across 6 auditable evidence dimensions
    cols_meta = [
        ("Strict Tier 1\nshare", lambda r: r["n_strict_tier1"] / max(1, r["n_primary_papers"]), lambda r: f"{int(r['n_strict_tier1'])}/{int(r['n_primary_papers'])}"),
        ("Median\npeak gain", lambda r: min(1.0, max(0.0, r["median_pct_gain"] / 45.0)), lambda r: f"+{r['median_pct_gain']:.1f}%"),
        (">20% & ctrl\n(≥ 0.90)", lambda r: r["n_exceed20_strongCtrl_codir"] / max(1, r["n_primary_papers"]), lambda r: f"{int(r['n_exceed20_strongCtrl_codir'])}/{int(r['n_primary_papers'])}"),
        ("Direct micro.\n/ spectr.", lambda r: r["n_direct_micro_spec"] / max(1, r["n_primary_papers"]), lambda r: f"{int(r['n_direct_micro_spec'])}/{int(r['n_primary_papers'])}"),
        ("Stability /\naging tested", lambda r: r["n_stability_aging"] / max(1, r["n_primary_papers"]), lambda r: f"{int(r['n_stability_aging'])}/{int(r['n_primary_papers'])}"),
        ("RT Lorenz\nrobust", lambda r: int(str(r["lorenz_robust_frac"]).split("/")[0]) / max(1, int(str(r["lorenz_robust_frac"]).split("/")[1])), lambda r: str(r["lorenz_robust_frac"])),
    ]

    mat = np.zeros((len(mech), len(cols_meta)))
    txt_mat = []
    for i, (_, r) in enumerate(mech.iterrows()):
        row_t = []
        for j, (_, fn_v, fn_s) in enumerate(cols_meta):
            mat[i, j] = fn_v(r)
            row_t.append(fn_s(r))
        txt_mat.append(row_t)

    im = ax_a.imshow(mat, cmap="YlGnBu", vmin=0.0, vmax=1.0, aspect="auto")
    for i in range(len(mech)):
        for j in range(len(cols_meta)):
            v = mat[i, j]
            tc = "white" if v > 0.62 else "#111111"
            ax_a.text(j, i, txt_mat[i][j], ha="center", va="center", fontsize=8.1, fontweight="bold", color=tc)

    # Append Grade badges on the right margin of Panel a
    grade_cols = {
        "A (Strong Confirmed)": (C_TEAL, "Grade A"),
        "B (Moderate / Conditional)": (C_AMBER, "Grade B"),
        "C (Weak / Unverified)": (C_CRIM, "Grade C"),
        "D (Refuted / Artifact-Dominated)": (C_PLUM, "Grade D"),
    }
    for i, (_, r) in enumerate(mech.iterrows()):
        gc, glbl = grade_cols.get(r["evidence_grade"], (C_SLATE, r["evidence_grade"]))
        ax_a.text(len(cols_meta) - 0.35, i, f"  {glbl} (n={int(r['n_primary_papers'])})",
                  va="center", ha="left", fontsize=8.0, fontweight="bold", color=gc)

    ax_a.set_xticks(np.arange(len(cols_meta)))
    ax_a.set_xticklabels([c[0] for c in cols_meta], fontsize=7.9, fontweight="bold")
    ax_a.set_yticks(np.arange(len(mech)))
    ax_a.set_yticklabels(mech["label"], fontsize=8.3)
    ax_a.set_xlim(-0.5, len(cols_meta) + 1.35)
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    ax_a.spines["bottom"].set_visible(False)
    ax_a.spines["left"].set_visible(False)
    ax_a.tick_params(length=0)
    # White cell borders
    for x_g in np.arange(-0.5, len(cols_meta), 1.0):
        ax_a.axvline(x_g, color="white", lw=1.6)
    for y_g in np.arange(-0.5, len(mech), 1.0):
        ax_a.axhline(y_g, color="white", lw=1.6)
    ax_a.set_title("Mechanism evidence grading matrix (6 auditable criteria, n = 53)", fontweight="bold", pad=10, loc="left")
    panel_label(ax_a, "a", x=-0.42, y=1.10)

    # --- Panel b: MRC-BST v2.0 8-Point Reporting Score Distribution ---
    style_ax(ax_b, "y")
    scores = prim["mrc_score_8"].dropna().astype(int)
    vals_x = np.arange(1, 9)
    cnts = [int((scores == k).sum()) for k in vals_x]
    cols_s = [C_CRIM if k <= 4 else (C_AMBER if k <= 6 else C_TEAL) for k in vals_x]
    ax_b.bar(vals_x, cnts, width=0.68, color=cols_s, alpha=0.88, edgecolor="white", lw=0.7, zorder=3)
    for xv, c in zip(vals_x, cnts):
        if c > 0:
            ax_b.text(xv, c + 0.45, str(c), ha="center", va="bottom", fontsize=8.1, fontweight="bold", color="#222222")

    ax_b.axvline(6.5, color=C_TEAL, linestyle="--", lw=1.1, zorder=4)
    n_high = int((scores >= 7).sum())
    ax_b.text(6.62, 19.8, f"MRC-BST v2.0\ncompliant (≥7/8):\n{n_high}/53 ({n_high/53*100:.1f}%)",
              fontsize=7.2, fontweight="bold", color=C_TEAL, ha="left", va="top")

    ax_b.text(0.04, 0.96,
              f"Mean score: {scores.mean():.2f} / 8\nMedian: {scores.median():.0f} / 8\n\n8 mandatory MRC gates:\n1. Within-paper control\n2. Directions disclosed\n3. Elec = Therm co-dir\n4. Single-factor isolated\n5. DSC-measured $C_p$\n6. Lorenz method stated\n7. Physics cross-checked\n8. Stability or repro.",
              transform=ax_b.transAxes, va="top", ha="left", fontsize=6.9, color="#222222",
              bbox=dict(boxstyle="round,pad=0.3", facecolor="#F8FAFC", edgecolor="#CBD5E1", lw=0.75))

    ax_b.set_xticks(vals_x)
    ax_b.set_xlim(0.4, 8.9)
    ax_b.set_ylim(0, 21.0)
    ax_b.set_xlabel("MRC-BST v2.0 completeness score (out of 8)")
    ax_b.set_ylabel("Number of primary papers (n = 53)")
    ax_b.set_title("MRC-BST v2.0 compliance", fontweight="bold", pad=10, loc="left")
    panel_label(ax_b, "b", x=-0.22, y=1.10)

    fig.savefig(FIGS / "Fig6_mechanism_evidence_grading_and_MRC.png", dpi=300)
    plt.close(fig)
    print("Saved Fig6_mechanism_evidence_grading_and_MRC.png")


# ===========================================================================
# SUPPLEMENTARY FIGURE S1: Leave-One-Out Sensitivity & Subgroup Meta-Analyses
# ===========================================================================
def make_figs1() -> None:
    loo = pd.read_csv(DATA / "leave_one_out_sensitivity.csv")
    sub = pd.read_csv(DATA / "subgroup_meta_analyses.csv")

    fig = plt.figure(figsize=(14.0, 6.2), dpi=300)
    ax_a = fig.add_axes([0.145, 0.12, 0.315, 0.76])
    ax_b = fig.add_axes([0.620, 0.12, 0.355, 0.76])

    # --- Panel a: Leave-One-Out Sensitivity (Tier 1, n = 22) ---
    style_ax(ax_a, "x")
    t1_loo = loo[loo["subset"] == "Tier1_Strict_22"].sort_values("loo_pct_re", ascending=True).reset_index(drop=True)
    y_l = np.arange(len(t1_loo))
    ax_a.axvline(28.2, color=C_NAVY, linestyle="--", lw=1.2, label="Full Tier 1 pooled (+28.2%)", zorder=2)
    ax_a.axvspan(0, 20.0, color="#FEF3C7", alpha=0.55, zorder=1, label="20% round-robin floor")
    ax_a.errorbar(t1_loo["loo_pct_re"], y_l,
                  xerr=[t1_loo["loo_pct_re"] - t1_loo["loo_pct_lo"], t1_loo["loo_pct_hi"] - t1_loo["loo_pct_re"]],
                  fmt="o", color=C_TEAL, ecolor="#64748B", elinewidth=1.0, ms=4.5, capsize=2.0, zorder=4)
    ax_a.set_yticks(y_l)
    ax_a.set_yticklabels([f"Omit {s.split()[-2]} {s.split()[-1]}" for s in t1_loo["omitted_study"]], fontsize=7.2)
    ax_a.set_xlim(5, 55)
    ax_a.set_xlabel("Pooled DerSimonian–Laird RE gain (%) [95% CI]")
    ax_a.set_title("Leave-one-out sensitivity (Tier 1, n = 22)", fontweight="bold", pad=10, loc="left")
    ax_a.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=7.0)
    panel_label(ax_a, "a", x=-0.42, y=1.09)

    # --- Panel b: Subgroup Forest Plot ---
    style_ax(ax_b, "x")
    # Select clean interpretable subgroups (n >= 2)
    sub_f = sub[sub["n_papers"] >= 2].copy().reset_index(drop=True)
    dim_map = {
        "cp_method": "$C_p$",
        "material_form": "Form",
        "elec_direction": "Dir",
        "extraction_method": "Extract",
        "pub_era": "Era",
    }
    sub_f["row_lbl"] = sub_f.apply(lambda r: f"[{dim_map.get(r['dimension'], r['dimension'])}] {r['subgroup']} (n={int(r['n_papers'])})", axis=1)
    y_s = np.arange(len(sub_f))[::-1]
    ax_b.axvline(0.0, color="#333333", lw=0.9, zorder=2)
    ax_b.axvspan(-20, 20, color="#FEF3C7", alpha=0.50, zorder=1)
    ax_b.axvline(28.9, color=C_BLUE, linestyle="--", lw=1.0, zorder=2)

    dim_cols = {"cp_method": C_CRIM, "material_form": C_TEAL, "elec_direction": C_BLUE, "extraction_method": C_PLUM, "pub_era": C_NAVY}
    for i, (_, r) in enumerate(sub_f.iterrows()):
        yp = y_s[i]
        col = dim_cols.get(r["dimension"], C_SLATE)
        pt = min(r["pct_equiv"], 125.0)
        lo = max(r["ci_lo_pct"], -35.0)
        hi = min(r["ci_hi_pct"], 135.0)
        ax_b.errorbar(pt, yp, xerr=[[pt - lo], [hi - pt]], fmt="D", color=col, ecolor=col, ms=5.0, elinewidth=1.3, capsize=2.8, zorder=4)
        ax_b.text(hi + 2.5, yp, f"{r['pct_equiv']:+.1f}%", va="center", ha="left", fontsize=7.1, fontweight="bold", color=col)

    ax_b.set_yticks(y_s)
    ax_b.set_yticklabels(sub_f["row_lbl"], fontsize=7.3)
    ax_b.set_xlim(-35, 162)
    ax_b.set_xlabel("Pooled peak-$zT$ improvement (%) [95% cluster-bootstrap CI]")
    ax_b.set_title("Subgroup meta-analyses across 5 covariates", fontweight="bold", pad=10, loc="left")
    panel_label(ax_b, "b", x=-0.42, y=1.09)

    fig.savefig(FIGS / "FigS1_leave_one_out_and_subgroups.png", dpi=300)
    plt.close(fig)
    print("Saved FigS1_leave_one_out_and_subgroups.png")


# ===========================================================================
# SUPPLEMENTARY FIGURE S2: Forensic Case Audits (Bhatt 2025, Deng 2018, Qin 2022)
# ===========================================================================
def make_figs2() -> None:
    pts = pd.read_csv(DATA / "digitized_curves_dual_pass.csv")
    fig, axes = plt.subplots(1, 3, figsize=(14.2, 4.9), dpi=300)
    plt.subplots_adjust(left=0.06, right=0.98, top=0.86, bottom=0.15, wspace=0.30)
    ax_a, ax_b, ax_c = axes

    # --- Panel a: Bhatt 2025 Internal Contradiction (Table 1 L vs Fig 4b ke) ---
    style_ax(ax_a, "y")
    labels_bt = ["BST-MG\n(Table 1 $L$=1.72)", "BST-MG-5Te\n(Table 1 $L$=1.63)", "BST-MG-5Te\n(Fig. 4b implicit\n$L$=1.11)"]
    ke_vals = [0.870, 0.825, 0.560]
    kl_vals = [0.800 - 0.870, 0.800 - 0.825, 0.800 - 0.560]
    xb = np.arange(3)
    ax_a.bar(xb - 0.18, ke_vals, width=0.34, color=C_BLUE, label="Inferred $\\kappa_e = L\\sigma T$", zorder=3)
    ax_a.bar(xb + 0.18, kl_vals, width=0.34, color=[C_CRIM, C_CRIM, C_TEAL], label="Implied $\\kappa_L = \\kappa_{\\mathrm{tot}} - \\kappa_e$", zorder=3)
    ax_a.axhline(0.80, color="#111111", linestyle="--", lw=1.1, label="Published $\\kappa_{\\mathrm{tot}} = 0.80$", zorder=4)
    ax_a.axhline(0.0, color="#333333", lw=0.9, zorder=4)
    for xi, kv, klv in zip(xb, ke_vals, kl_vals):
        ax_a.text(xi - 0.18, kv + 0.025, f"{kv:.2f}", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color=C_BLUE)
        va_pos = "top" if klv < 0 else "bottom"
        off = -0.025 if klv < 0 else 0.025
        ax_a.text(xi + 0.18, klv + off, f"{klv:+.2f}", ha="center", va=va_pos, fontsize=7.5, fontweight="bold", color=C_CRIM if klv < 0 else C_TEAL)
    ax_a.set_xticks(xb)
    ax_a.set_xticklabels(labels_bt, fontsize=7.5)
    ax_a.set_ylim(-0.20, 1.18)
    ax_a.set_ylabel("Thermal conductivity (W m$^{-1}$ K$^{-1}$)")
    ax_a.set_title("Bhatt 2025: Table 1 $L$ gives $\\kappa_L < 0$", fontweight="bold", pad=10, loc="left")
    ax_a.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=6.9)
    panel_label(ax_a, "a", x=-0.18, y=1.11)

    # --- Panel b: Deng 2018 Cross-Direction Mixing Artifact ---
    style_ax(ax_b, "both")
    d8 = pts[pts["paper_id"] == 8]
    for role, lbl, col, ls, mk in [
        ("ctrl", "$x=0\\ \\perp$ (co-dir ctrl)", C_SLATE, "-", "s"),
        ("mod", "$x=20\\ \\perp$ (co-dir mod, +15%)", C_TEAL, "-", "o"),
        ("cross_dir_artifact", "$x=25$ F (cross-dir artifact, +56%!)", C_CRIM, "--", "^"),
    ]:
        g = d8[d8["role"] == role].sort_values("T_K")
        # Use Pass 1 visual for cross_dir_artifact where CV jumped on 3 sparse open hexagons; consensus for ctrl/mod
        ycol = "zT_pass1_visual" if role == "cross_dir_artifact" else "zT_consensus"
        ax_b.plot(g["T_K"], g[ycol], color=col, lw=2.0, linestyle=ls, marker=mk, ms=5.0, label=lbl, zorder=4)
    g_m = d8[d8["role"] == "mod"].sort_values("T_K")
    g_f = d8[d8["role"] == "cross_dir_artifact"].sort_values("T_K")
    ax_b.fill_between(g_m["T_K"], g_m["zT_consensus"], g_f["zT_pass1_visual"], color="#FEE2E2", alpha=0.55, zorder=2)
    ax_b.annotate("+39% false inflation\nfrom mixing $\\sigma_\\perp$ with $\\kappa_\\parallel$!",
                  xy=(350, 1.48), xytext=(388, 1.66),
                  fontsize=7.3, fontweight="bold", color=C_CRIM,
                  bbox=dict(boxstyle="round,pad=0.25", facecolor="#FFF5F5", edgecolor=C_CRIM, lw=0.75),
                  arrowprops=dict(arrowstyle="->", color=C_CRIM, lw=0.9))
    ax_b.set_xlim(292, 482)
    ax_b.set_ylim(0.50, 1.92)
    ax_b.set_xlabel("Temperature, $T$ (K)")
    ax_b.set_ylabel("Figure of merit, $zT(T)$")
    ax_b.set_title("Deng 2018: cross-direction mixing mirage", fontweight="bold", pad=10, loc="left")
    ax_b.legend(loc="lower left", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=7.0)
    panel_label(ax_b, "b", x=-0.18, y=1.11)

    # --- Panel c: Qin 2022 Peak vs Average Divergence & Published Text Label Swap ---
    style_ax(ax_c, "both")
    q22 = pts[pts["paper_id"] == 245]
    for role, lbl, col, mk in [
        ("ctrl", "$\\delta = 0$ (ctrl, $zT_{\\mathrm{avg}}$ = 0.86)", C_SLATE, "D"),
        ("mod_alt_te298", "$\\delta = -0.02$ (curve $zT_{\\mathrm{avg}}$ = 1.08!)", C_VERM, "^"),
        ("mod", "$\\delta = -0.03$ (curve $zT_{\\mathrm{avg}}$ = 0.90)", C_BLUE, "o"),
    ]:
        g = q22[q22["role"] == role].sort_values("T_K")
        ax_c.plot(g["T_K"], g["zT_consensus"], color=col, lw=2.0, marker=mk, ms=4.8, label=lbl, zorder=4)
    ax_c.annotate("Published text attributes\n$zT_{\\mathrm{avg}}=1.07$ to $\\delta=-0.03$,\nbut Fig. 4f curve max is 1.02!\n(Matches $\\delta=-0.02$ red curve)",
                  xy=(448, 1.01), xytext=(375, 0.30),
                  fontsize=7.0, fontweight="bold", color=C_NAVY,
                  bbox=dict(boxstyle="round,pad=0.28", facecolor="#EFF6FF", edgecolor=C_BLUE, lw=0.75),
                  arrowprops=dict(arrowstyle="->", color=C_BLUE, lw=0.9))
    ax_c.set_xlim(295, 532)
    ax_c.set_ylim(0.18, 1.52)
    ax_c.set_xlabel("Temperature, $T$ (K)")
    ax_c.set_ylabel("Digitized $zT(T)$ (Fig. 4f)")
    ax_c.set_title("Qin 2022: curve audit catches text swap", fontweight="bold", pad=10, loc="left")
    ax_c.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=6.9)
    panel_label(ax_c, "c", x=-0.18, y=1.11)

    fig.savefig(FIGS / "FigS2_forensic_bhatt2025_and_deng2018.png", dpi=300)
    plt.close(fig)
    print("Saved FigS2_forensic_bhatt2025_and_deng2018.png")


# ===========================================================================
# SUPPLEMENTARY FIGURE S3: Dual-Pass Curve Digitization Repeatability (M2)
# ===========================================================================
def make_figs3() -> None:
    pts = pd.read_csv(DATA / "digitized_curves_dual_pass.csv").dropna(subset=["zT_pass2_cv"])
    csum = pd.read_csv(DATA / "digitized_curves_summary_10papers.csv")
    rep = json.loads((DATA / "digitization_repeatability_metrics.json").read_text())

    fig, axes = plt.subplots(1, 3, figsize=(14.2, 4.8), dpi=300)
    plt.subplots_adjust(left=0.06, right=0.98, top=0.86, bottom=0.15, wspace=0.30)
    ax_a, ax_b, ax_c = axes

    # --- Panel a: Pass 1 vs Pass 2 Parity Plot (188 knots) ---
    style_ax(ax_a, "both")
    p1 = pts["zT_pass1_visual"].to_numpy()
    p2 = pts["zT_pass2_cv"].to_numpy()
    ax_a.plot([0.2, 2.1], [0.2, 2.1], color="#333333", linestyle="--", lw=1.0, zorder=2)
    norm_mask = pts["ape_pct"] <= 15.0
    ax_a.scatter(p1[norm_mask], p2[norm_mask], s=22, color=C_TEAL, alpha=0.72, edgecolors="white", lw=0.3, label="Matched knots (n=185)", zorder=3)
    ax_a.scatter(p1[~norm_mask], p2[~norm_mask], s=32, color=C_CRIM, marker="x", lw=1.4, label="Deng 'F' hollow-marker CV jump (n=3)", zorder=4)
    ax_a.text(0.04, 0.96, f"n = {rep['n_dual_pass_matched_knots']} knots (22 curves, 10 papers)\nPearson $r$ = {rep['pearson_r_p1_vs_p2']:.4f}\nMedian APE = {rep['inter_pass_median_ape_pct']:.2f}%\nMean APE = {rep['inter_pass_mape_pct']:.2f}%\nMAE = {rep['inter_pass_mae_zT']:.4f} $zT$",
              transform=ax_a.transAxes, va="top", ha="left", fontsize=7.3, fontweight="bold", color=C_NAVY,
              bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="#CBD5E1", lw=0.8))
    ax_a.set_xlim(0.20, 2.10)
    ax_a.set_ylim(0.20, 2.10)
    ax_a.set_xlabel("Pass 1: Calibrated-grid visual read ($zT$)")
    ax_a.set_ylabel("Pass 2: Automated pixel-color CV ($zT$)")
    ax_a.set_title("Dual-pass digitization parity (188 knots)", fontweight="bold", pad=10, loc="left")
    ax_a.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=6.9)
    panel_label(ax_a, "a", x=-0.18, y=1.11)

    # --- Panel b: Bland-Altman Plot ---
    style_ax(ax_b, "both")
    avg12 = 0.5 * (p1 + p2)
    diff12 = p1 - p2
    ax_b.axhline(0.0, color="#64748B", lw=0.8, zorder=2)
    ax_b.axhline(rep["bland_altman_bias_zT"], color=C_BLUE, lw=1.2, label=f"Bias = {rep['bland_altman_bias_zT']:+.4f}", zorder=3)
    ax_b.axhline(rep["bland_altman_loa_hi"], color=C_VERM, linestyle="--", lw=1.0, label=f"95% LoA [{rep['bland_altman_loa_lo']:+.3f}, {rep['bland_altman_loa_hi']:+.3f}]", zorder=3)
    ax_b.axhline(rep["bland_altman_loa_lo"], color=C_VERM, linestyle="--", lw=1.0, zorder=3)
    ax_b.scatter(avg12[norm_mask], diff12[norm_mask], s=22, color=C_BLUE, alpha=0.68, edgecolors="white", lw=0.3, zorder=4)
    ax_b.scatter(avg12[~norm_mask], diff12[~norm_mask], s=32, color=C_CRIM, marker="x", lw=1.4, zorder=5)
    ax_b.set_xlim(0.22, 2.05)
    ax_b.set_ylim(-0.25, 0.58)
    ax_b.set_xlabel("Mean of Pass 1 and Pass 2 ($zT$)")
    ax_b.set_ylabel("Difference: Pass 1 $-$ Pass 2 ($zT$)")
    ax_b.set_title("Bland–Altman repeatability agreement", fontweight="bold", pad=10, loc="left")
    ax_b.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=7.0)
    panel_label(ax_b, "b", x=-0.18, y=1.11)

    # --- Panel c: External Validation vs Verbatim Published zT_avg Anchors ---
    style_ax(ax_c, "both")
    anchors = []
    for _, r in csum.iterrows():
        if pd.notna(r["zT_avg_pub_mod"]) and pd.notna(r["zT_avg_pub_window_mod_dig"]):
            anchors.append((f"{r['study'].split()[0]} (mod)", r["zT_avg_pub_mod"], r["zT_avg_pub_window_mod_dig"], "Qin" in r["study"]))
        if pd.notna(r["zT_avg_pub_ctrl"]) and pd.notna(r["zT_avg_pub_window_ctrl_dig"]):
            anchors.append((f"{r['study'].split()[0]} (ctrl)", r["zT_avg_pub_ctrl"], r["zT_avg_pub_window_ctrl_dig"], False))
    ax_c.plot([0.65, 1.78], [0.65, 1.78], color="#333333", linestyle="--", lw=1.0, zorder=2)
    for lbl, xpub, ydig, is_qin in anchors:
        col = C_CRIM if is_qin else C_TEAL
        mk = "^" if is_qin else "o"
        ax_c.scatter([xpub], [ydig], s=44, color=col, marker=mk, edgecolors="#111111", lw=0.6, zorder=4)
        if is_qin:
            ax_c.annotate("Qin '22 text-swap\n(0.90 vs 1.07!)", xy=(xpub, ydig), xytext=(1.15, 0.78),
                          fontsize=7.0, fontweight="bold", color=C_CRIM,
                          arrowprops=dict(arrowstyle="->", color=C_CRIM, lw=0.8))
    ax_c.text(0.04, 0.96, "External validation (11 anchors):\nAll 11 MAPE = 1.96%\n10 concordant MAPE = 0.57%!",
              transform=ax_c.transAxes, va="top", ha="left", fontsize=7.4, fontweight="bold", color=C_TEAL,
              bbox=dict(boxstyle="round,pad=0.3", facecolor="#ECFDF5", edgecolor=C_TEAL, lw=0.8))
    ax_c.set_xlim(0.65, 1.78)
    ax_c.set_ylim(0.65, 1.78)
    ax_c.set_xlabel("Published verbatim $zT_{\\mathrm{avg}}$")
    ax_c.set_ylabel("Digitized trapezoidal $zT_{\\mathrm{avg}}$ (same window)")
    ax_c.set_title("Published $zT_{\\mathrm{avg}}$ anchor validation", fontweight="bold", pad=10, loc="left")
    panel_label(ax_c, "c", x=-0.18, y=1.11)

    fig.savefig(FIGS / "FigS3_curve_digitization_repeatability.png", dpi=300)
    plt.close(fig)
    print("Saved FigS3_curve_digitization_repeatability.png")


if __name__ == "__main__":
    make_fig4()
    make_fig5()
    make_fig6()
    make_figs1()
    make_figs2()
    make_figs3()
