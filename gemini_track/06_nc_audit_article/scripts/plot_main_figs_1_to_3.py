#!/usr/bin/env python3
"""
Generate Nature Communications Publication-Grade Main Figures 1, 2, and 3 (300 dpi) — POLISHED.
Zero missing glyphs, proper LaTeX mathtext subscripts, zero label overlaps.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path("/Users/juleyau/code/综述/gemini_track/06_nc_audit_article")
DATA = ROOT / "data"
FIGS = ROOT / "figures"
FIGS.mkdir(parents=True, exist_ok=True)

# Use DejaVu Sans (complete Unicode + crisp Nature-style sans-serif + clean mathtext)
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "mathtext.fontset": "dejavusans",
    "font.size": 8.8,
    "axes.titlesize": 9.8,
    "axes.labelsize": 9.2,
    "xtick.labelsize": 8.3,
    "ytick.labelsize": 8.3,
    "legend.fontsize": 7.8,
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


def style_ax(ax: plt.Axes, grid_axis: str = "x") -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#333333")
    ax.spines["bottom"].set_color("#333333")
    if grid_axis in ("x", "y", "both"):
        ax.grid(axis=grid_axis, linestyle="--", linewidth=0.55, color="#CBD5E1", alpha=0.75, zorder=0)
        ax.set_axisbelow(True)


def panel_label(ax: plt.Axes, letter: str, x: float = -0.14, y: float = 1.07) -> None:
    ax.text(x, y, letter, transform=ax.transAxes, fontsize=13.5, fontweight="bold", va="top", ha="left", color="#111111")


# ===========================================================================
# FIGURE 1: PRISMA Attrition Waterfall, 4-State Physics Validator, Method Gaps
# ===========================================================================
def make_fig1() -> None:
    stats = json.loads((DATA / "nc_audit_master_stats.json").read_text())
    wf = pd.read_csv(DATA / "survival_waterfall.csv")
    papers = pd.read_csv(DATA / "papers_screened_71.csv")
    pairs = pd.read_csv(DATA / "paired_meta_dataset_verified.csv")
    prim = pairs[pairs["is_primary_pair"]].copy()

    fig = plt.figure(figsize=(14.6, 5.6), dpi=300)
    # Explicit exact axes placement so zero y-tick label ever collides with neighboring panels
    ax_a = fig.add_axes([0.195, 0.13, 0.255, 0.74])
    ax_b = fig.add_axes([0.505, 0.13, 0.155, 0.74])
    ax_c = fig.add_axes([0.815, 0.13, 0.165, 0.74])

    # --- Panel a: Cumulative Survival Waterfall ---
    style_ax(ax_a, "x")
    short_labels = [
        "In-scope bulk BST (2008–2026)",
        "Within-paper control present",
        "Positive peak $zT$ gain claimed",
        "Passes 4-state physics check",
        "Explicit co-directional (elec = therm)",
        "Single-factor isolated (Tier 1)",
        "Exceeds 15% uncertainty floor",
        "Exceeds 20% round-robin floor",
        "Non-weak baseline (ctrl $\\geq$ 0.90)",
        "Competitive baseline (ctrl $\\geq$ 1.00)",
        "Also reports stability / repro.",
    ]
    vals = wf["n_papers"].to_numpy()
    pcts = wf["pct_of_in_scope_57"].to_numpy()
    y_pos = np.arange(len(vals))[::-1]
    colors_wf = [C_NAVY, C_NAVY, C_BLUE, C_BLUE, C_TEAL, C_TEAL, C_AMBER, C_AMBER, C_VERM, C_CRIM, C_PLUM]
    ax_a.barh(y_pos, vals, height=0.66, color=colors_wf, alpha=0.90, edgecolor="white", linewidth=0.6, zorder=3)
    ax_a.set_yticks(y_pos)
    ax_a.set_yticklabels(short_labels, fontsize=8.3)
    ax_a.set_xlim(0, 76)
    ax_a.set_xlabel("Primary papers surviving sequential gates (of 57)")
    ax_a.set_title("Sequential attrition of claimed bulk BST gains", fontweight="bold", pad=10, loc="left")

    for yp, v, p in zip(y_pos, vals, pcts):
        ax_a.text(v + 1.2, yp, f"{v} ({p:.1f}%)", va="center", ha="left", fontsize=7.9, fontweight="bold", color="#222222")

    ax_a.annotate(
        "Only 15.8% survive\nstrict pairing + 20% floor\n+ competitive control",
        xy=(25.5, 1.0), xytext=(37.0, 2.7),
        fontsize=7.6, fontweight="bold", color=C_CRIM,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#FFF5F5", edgecolor=C_CRIM, lw=0.8),
        arrowprops=dict(arrowstyle="->", color=C_CRIM, lw=1.0, connectionstyle="arc3,rad=-0.18"),
    )
    panel_label(ax_a, "a", x=-0.70, y=1.10)

    # --- Panel b: 4-State Strict Validator vs Legacy Misleading Pass (M3) ---
    style_ax(ax_b, "y")
    leg_tot = 73
    v2_tot = 136
    v2_counts = stats["validation_v2"]["status_counts"]
    stacks = {
        "Pass (cross-checked)": [2 / leg_tot * 100, v2_counts["pass_checked"] / v2_tot * 100],
        "Warning (dir / sub-Cahill / $L$)": [5 / leg_tot * 100, v2_counts["warning"] / v2_tot * 100],
        "Not checkable (0 checks)": [64 / leg_tot * 100, v2_counts["not_checkable"] / v2_tot * 100],
        "Fail (physics / cross-dir)": [2 / leg_tot * 100, v2_counts["fail"] / v2_tot * 100],
    }
    st_cols = [C_TEAL, C_AMBER, C_LGREY, C_CRIM]
    x_b = np.arange(2)
    bottom = np.zeros(2)
    for (lbl, vals_s), col in zip(stacks.items(), st_cols):
        ax_b.bar(x_b, vals_s, bottom=bottom, width=0.54, color=col, edgecolor="white", linewidth=0.7, label=lbl, zorder=3)
        for xi, (v, b0) in enumerate(zip(vals_s, bottom)):
            if v >= 6.5:
                txt_col = "white" if col in (C_TEAL, C_CRIM) else "#222222"
                ax_b.text(xi, b0 + v / 2, f"{v:.1f}%", ha="center", va="center", fontsize=8.0, fontweight="bold", color=txt_col)
        bottom += np.array(vals_s)

    ax_b.set_xticks(x_b)
    ax_b.set_xticklabels(["Legacy DB\n(n = 73,\n0% verified)", "Audit v2\n(n = 136,\n100% verified)"], fontsize=8.0)
    ax_b.set_ylabel("Share of measurement rows (%)")
    ax_b.set_ylim(0, 146)
    ax_b.set_yticks([0, 20, 40, 60, 80, 100])
    ax_b.set_title("4-state physics audit", fontweight="bold", pad=10, loc="left")
    ax_b.legend(loc="upper center", bbox_to_anchor=(0.50, 1.00), ncol=1, frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=7.2)

    # Clean non-overlapping callout pointing to top red bar of Audit v2
    ax_b.annotate("7 fails (5.1%):\nBhatt ($-\\kappa_L$),\nPindel & Deng (X-dir)",
                  xy=(1.0, 99.5), xytext=(0.45, 108.5),
                  fontsize=6.9, color=C_CRIM, fontweight="bold", ha="center",
                  bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFF5F5", edgecolor=C_CRIM, lw=0.6),
                  arrowprops=dict(arrowstyle="->", color=C_CRIM, lw=0.8, connectionstyle="arc3,rad=0.15"))
    panel_label(ax_b, "b", x=-0.30, y=1.10)

    # --- Panel c: Methodological Reporting Gaps Across 57 In-Scope Papers ---
    style_ax(ax_c, "x")
    in_scope = papers[papers["is_in_scope_bulk_2008_2026"] == True]
    n_in = len(in_scope)
    n_hall = int((in_scope["r_H_assumed"] != "no_Hall").sum())
    items = [
        ("Within-paper control", int(in_scope["has_within_paper_control"].sum()), n_in),
        ("Co-directional (elec = therm)", int(prim["is_codirectional"].sum()), len(prim)),
        ("Single-factor isolated", int(prim["is_single_factor"].sum()), len(prim)),
        ("DSC-measured $C_p$ (not DP)", int((in_scope["cp_method"] == "DSC_measured").sum()), n_in),
        ("Lorenz method disclosed", int((in_scope["lorenz_model"] != "unspecified").sum()), n_in),
        ("Stability / aging tested", int(prim["has_stability_aging"].sum()), len(prim)),
        ("Batch reproducibility stats", int(prim["has_repro_stats"].sum()), len(prim)),
        ("Non-unity Hall factor $r_H$", int((in_scope["r_H_assumed"] == "SPB_calculated").sum()), n_hall),
    ]
    yc = np.arange(len(items))[::-1]
    pct_c = [k / tot * 100.0 for _, k, tot in items]
    cols_c = [C_TEAL if p >= 70 else (C_BLUE if p >= 50 else (C_AMBER if p >= 25 else C_CRIM)) for p in pct_c]
    ax_c.barh(yc, pct_c, height=0.62, color=cols_c, alpha=0.88, edgecolor="white", linewidth=0.6, zorder=3)
    ax_c.set_yticks(yc)
    ax_c.set_yticklabels([it[0] for it in items], fontsize=8.1)
    ax_c.set_xlim(0, 148)
    ax_c.set_xticks([0, 25, 50, 75, 100])
    ax_c.set_xlabel("Compliance rate (%)")
    ax_c.set_title("Metrological reporting compliance", fontweight="bold", pad=10, loc="left")
    for yp, (_, k, tot), p in zip(yc, items, pct_c):
        ax_c.text(p + 2.2, yp, f"{p:.1f}% ({k}/{tot})", va="center", ha="left", fontsize=7.5, fontweight="bold", color="#222222")
    panel_label(ax_c, "c", x=-0.78, y=1.10)

    fig.savefig(FIGS / "Fig1_prisma_attrition_and_validation.png", dpi=300)
    plt.close(fig)
    print("Saved polished Fig1_prisma_attrition_and_validation.png")


# ===========================================================================
# FIGURE 2: Paired Effect Survival Across Tiers, Metrological Floor & Tier 1 Dumbbells
# ===========================================================================
def make_fig2() -> None:
    stats = json.loads((DATA / "nc_audit_master_stats.json").read_text())
    pairs = pd.read_csv(DATA / "paired_meta_dataset_verified.csv")
    prim = pairs[pairs["is_primary_pair"]].copy()

    fig = plt.figure(figsize=(14.4, 6.4), dpi=300)
    ax_a = fig.add_axes([0.125, 0.12, 0.255, 0.74])
    ax_b = fig.add_axes([0.445, 0.12, 0.175, 0.74])
    ax_c = fig.add_axes([0.715, 0.12, 0.265, 0.74])

    # --- Panel a: Effect Size by Rigor Tier + 15-20% Uncertainty Floor ---
    style_ax(ax_a, "x")
    tier_order = [
        ("Tier1_Strict_CoDir_SingleFactor", "Tier 1: Strict\nCo-dir + 1-factor\n(n = 22)", C_TEAL),
        ("Tier2_CoDir_CoVaried", "Tier 2: Co-dir\nCo-varied\n(n = 13)", C_BLUE),
        ("Tier3_Direction_Unreported", "Tier 3: Direction\nUnreported\n(n = 16)", C_VERM),
        ("Tier4_CrossDir_or_PhysicsFail", "Tier 4: Cross-dir /\nPhysics Fail\n(n = 2)", C_CRIM),
    ]
    y_t = np.arange(len(tier_order))[::-1]

    ax_a.axvspan(-math.log(1.20), math.log(1.20), color="#FEF3C7", alpha=0.65, zorder=1, label="$\\pm$20% round-robin floor")
    ax_a.axvspan(-math.log(1.15), math.log(1.15), color="#FDE68A", alpha=0.55, zorder=1, label="$\\pm$15% within-lab floor")
    ax_a.axvline(0.0, color="#333333", linestyle="-", lw=0.9, zorder=2)

    rng = np.random.default_rng(7)
    for idx, (tkey, tlbl, col) in enumerate(tier_order):
        yp = y_t[idx]
        sub = prim[prim["rigor_tier"] == tkey]["lnR_zT_max"].dropna().to_numpy()
        jitter = rng.uniform(-0.15, 0.15, size=len(sub))
        ax_a.scatter(sub, yp + jitter, s=24, color=col, alpha=0.45, edgecolors="white", linewidths=0.4, zorder=3)
        cb = stats["survival_zT_max_primary"]["by_tier"][tkey]["cluster_boot"]
        ax_a.errorbar(
            cb["mean"], yp, xerr=[[cb["mean"] - cb["ci_lo"]], [cb["ci_hi"] - cb["mean"]]],
            fmt="D", color=col, markeredgecolor="#111111", markeredgewidth=0.8,
            markersize=7.0, elinewidth=2.0, capsize=4.0, zorder=5,
        )
        sign = "+" if cb["pct_equiv"] >= 0 else ""
        # Place label neatly above or right of diamond with zero overlap
        tx = cb["ci_hi"] + 0.05 if tkey != "Tier4_CrossDir_or_PhysicsFail" else cb["ci_hi"] + 0.05
        ty = yp + 0.16 if tkey != "Tier4_CrossDir_or_PhysicsFail" else yp + 0.18
        ax_a.text(tx, ty, f"{sign}{cb['pct_equiv']:.1f}%\n[{cb['pct_lo']:+.0f}, {cb['pct_hi']:+.0f}%]",
                  fontsize=7.4, fontweight="bold", color=col, va="center", ha="left")

    ax_a.set_yticks(y_t)
    ax_a.set_yticklabels([t[1] for t in tier_order], fontsize=8.1)
    ax_a.set_xlim(-0.92, 1.48)
    ax_a.set_ylim(-0.78, 3.62)
    ax_a.set_xlabel("Paired peak-$zT$ effect, $\\ln(zT_{\\mathrm{mod}}/zT_{\\mathrm{ctrl}})$")
    ax_a.set_title("Paired $zT_{\\mathrm{max}}$ survival by rigor tier", fontweight="bold", pad=22, loc="left")

    ax_a_top = ax_a.twiny()
    ax_a_top.set_xlim(ax_a.get_xlim())
    pct_ticks = [-50, -20, 0, 20, 50, 100, 200]
    ax_a_top.set_xticks([math.log(1 + p / 100.0) for p in pct_ticks])
    ax_a_top.set_xticklabels([f"{p:+d}%" if p != 0 else "0%" for p in pct_ticks], fontsize=7.4, color="#555555")
    ax_a_top.spines["right"].set_visible(False)
    ax_a_top.spines["top"].set_color("#888888")
    ax_a.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=7.2)
    panel_label(ax_a, "a", x=-0.45, y=1.13)

    # --- Panel b: Tier 1 Peak zT vs Room-Temp zT_RT vs Matched zT_avg ---
    style_ax(ax_b, "y")
    t1 = prim[prim["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor"]
    t1_max_cb = stats["survival_zT_max_primary"]["by_tier"]["Tier1_Strict_CoDir_SingleFactor"]["cluster_boot"]
    t1_rt_cb = stats["survival_zT_RT_primary"]["tier1_only"]
    all_avg_cb = stats["survival_zT_avg_primary"]["overall"]

    metrics_b = [
        ("Tier 1\n$zT_{\\mathrm{RT}}$ (300 K)\n(n = 20)", t1_rt_cb["pct_equiv"], t1_rt_cb["pct_lo"], t1_rt_cb["pct_hi"], C_AMBER),
        ("Tier 1\n$zT_{\\mathrm{max}}$ (peak)\n(n = 22)", t1_max_cb["pct_equiv"], t1_max_cb["pct_lo"], t1_max_cb["pct_hi"], C_TEAL),
        ("All paired\n$zT_{\\mathrm{avg}}$\n(n = 21)", all_avg_cb["pct_equiv"], all_avg_cb["pct_lo"], all_avg_cb["pct_hi"], C_BLUE),
    ]
    xb = np.arange(len(metrics_b))
    ax_b.axhspan(0, 20.0, color="#FEF3C7", alpha=0.65, zorder=1)
    ax_b.axhline(20.0, color=C_VERM, linestyle="--", lw=1.0, zorder=2)
    ax_b.axhline(15.0, color=C_AMBER, linestyle=":", lw=0.9, zorder=2)

    for xi, (lbl, pt, lo, hi, col) in enumerate(metrics_b):
        ax_b.bar(xi, pt, width=0.48, color=col, alpha=0.86, edgecolor="#222222", linewidth=0.7, zorder=3)
        ax_b.errorbar(xi, pt, yerr=[[pt - lo], [hi - pt]], fmt="none", ecolor="#111111", elinewidth=1.4, capsize=4, zorder=4)
        ax_b.text(xi, hi + 1.5, f"+{pt:.1f}%", ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=col)

    # Clean non-overlapping threshold labels with subtle white halo
    ax_b.text(2.42, 21.0, "20% round-robin floor", fontsize=7.0, color=C_VERM, fontweight="bold", ha="right",
              bbox=dict(boxstyle="square,pad=0.1", facecolor="white", edgecolor="none", alpha=0.85))
    ax_b.text(2.42, 13.0, "15% floor", fontsize=6.9, color="#92400E", ha="right",
              bbox=dict(boxstyle="square,pad=0.1", facecolor="#FEF3C7", edgecolor="none", alpha=0.85))

    ax_b.set_xticks(xb)
    ax_b.set_xticklabels([m[0] for m in metrics_b], fontsize=7.9)
    ax_b.set_ylim(0, 62)
    ax_b.set_ylabel("Pooled improvement (%) [95% CI]")
    ax_b.set_title("RT vs peak vs average $zT$", fontweight="bold", pad=22, loc="left")
    ax_b.annotate("RT Peltier gain\nbarely clears noise", xy=(0, 39.5), xytext=(0.40, 53.5),
                  fontsize=7.3, fontweight="bold", color="#92400E", ha="center",
                  bbox=dict(boxstyle="round,pad=0.25", facecolor="#FFFBEB", edgecolor=C_AMBER, lw=0.8),
                  arrowprops=dict(arrowstyle="->", color="#92400E", lw=0.9))
    panel_label(ax_b, "b", x=-0.30, y=1.13)

    # --- Panel c: Individual Tier 1 Paired Dumbbells (n = 22) vs Kumari 2025 Reference ---
    style_ax(ax_c, "x")
    t1_sorted = t1.sort_values("lnR_zT_max", ascending=True).reset_index(drop=True)
    y_c = np.arange(len(t1_sorted))

    ax_c.axvline(0.995, color="#64748B", linestyle=":", lw=1.0, zorder=1)
    ax_c.axvline(1.163, color=C_NAVY, linestyle="--", lw=1.1, zorder=1)
    ax_c.text(0.98, 22.1, "Kumari '25\nSPS-C (1.00)", fontsize=6.9, color="#475569", ha="right", va="bottom")
    ax_c.text(1.18, 22.1, "Kumari '25\nSPS-A (1.16)", fontsize=6.9, color=C_NAVY, ha="left", va="bottom", fontweight="bold")

    labels_c = []
    for i, r in t1_sorted.iterrows():
        c_val = r["zT_max_ctrl"]
        m_val = r["zT_max_mod"]
        lnr = r["lnR_zT_max"]
        gold = (lnr > math.log(1.20)) and (c_val >= 1.00)
        line_col = C_TEAL if gold else (C_CRIM if lnr <= 0 else (C_AMBER if lnr <= math.log(1.20) else C_BLUE))
        ax_c.plot([c_val, m_val], [i, i], color=line_col, lw=1.8, zorder=3)
        ax_c.scatter([c_val], [i], s=23, color="white", edgecolors="#333333", linewidths=1.0, zorder=4)
        ax_c.scatter([m_val], [i], s=32 if gold else 23, color=line_col, edgecolors="#111111" if gold else "white", linewidths=0.6, zorder=5)
        if gold:
            ax_c.scatter([m_val + 0.055], [i], s=34, marker="*", color="#D97706", edgecolors="#78350F", linewidths=0.35, zorder=6)
        surname = str(r["first_author"]).split()[-1]
        labels_c.append(f"{surname} {int(r['pub_year'])}")

    ax_c.set_yticks(y_c)
    ax_c.set_yticklabels(labels_c, fontsize=7.4)
    ax_c.set_xlim(0.28, 1.72)
    ax_c.set_ylim(-1.0, 23.8)
    ax_c.set_xlabel("Peak $zT_{\\mathrm{max}}$ (open: control $\\to$ filled: modified)")
    ax_c.set_title("All 22 strict Tier 1 pairs ($\\star$ = 9 gold survivors)", fontweight="bold", pad=22, loc="left")

    leg_handles = [
        plt.Line2D([0], [0], color=C_TEAL, lw=2, marker="o", ms=4.5, label="Gold (>20%, ctrl $\\geq$ 1.0)"),
        plt.Line2D([0], [0], color=C_BLUE, lw=2, marker="o", ms=4.5, label=">20% (weak ctrl < 1.0)"),
        plt.Line2D([0], [0], color=C_AMBER, lw=2, marker="o", ms=4.5, label="Within 20% noise floor"),
        plt.Line2D([0], [0], color=C_CRIM, lw=2, marker="o", ms=4.5, label="Negative / degraded"),
    ]
    ax_c.legend(handles=leg_handles, loc="center left", bbox_to_anchor=(0.01, 0.62), frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=6.7)
    panel_label(ax_c, "c", x=-0.30, y=1.13)

    fig.savefig(FIGS / "Fig2_paired_effect_survival_and_uncertainty.png", dpi=300)
    plt.close(fig)
    print("Saved polished Fig2_paired_effect_survival_and_uncertainty.png")


# ===========================================================================
# FIGURE 3: Lorenz-Number Sensitivity Stress Test (M5, Candolfi 2025 Anchor)
# ===========================================================================
def make_fig3() -> None:
    grid = pd.read_csv(DATA / "lorenz_stress_grid.csv")
    lsum = pd.read_csv(DATA / "lorenz_stress_summary.csv")
    p_sum = lsum[lsum["is_primary_pair"] == True].copy()
    p_grid = grid[grid["is_primary_pair"] == True].copy()
    claimed_ids = p_sum[p_sum["stress_class"] != "No_kL_Reduction_Claimed"]["pair_id"].tolist()

    fig = plt.figure(figsize=(14.4, 5.6), dpi=300)
    ax_a = fig.add_axes([0.065, 0.13, 0.305, 0.74])
    ax_b = fig.add_axes([0.435, 0.13, 0.215, 0.74])
    ax_c = fig.add_axes([0.755, 0.13, 0.225, 0.74])

    # --- Panel a: Continuous Lorenz Sweep Trajectories L in [1.1, 2.0] ---
    style_ax(ax_a, "both")
    ax_a.axhspan(-math.log(1.15), 0.0, color="#FEF3C7", alpha=0.55, zorder=1)
    ax_a.axhline(0.0, color="#111111", lw=1.0, zorder=2)
    ax_a.axhline(-math.log(1.15), color=C_AMBER, linestyle=":", lw=0.9, zorder=2)
    ax_a.axvline(1.25, color=C_BLUE, linestyle="--", lw=1.2, zorder=2)
    ax_a.axvline(1.65, color=C_SLATE, linestyle="--", lw=1.0, zorder=2)

    class_style = {
        "Robust_Reduction_All_L": (C_TEAL, 0.35, 1.0, 3),
        "Attenuated_Below_15pct_Floor": (C_AMBER, 0.65, 1.3, 4),
        "Sign_Flip_L_Sensitive": (C_CRIM, 0.95, 2.0, 5),
        "Unphysical_Negative_kL": (C_PLUM, 0.95, 2.0, 5),
    }

    flip_info = []
    for pid in claimed_ids:
        sub = p_grid[p_grid["pair_id"] == pid].sort_values("L_1e8")
        sc = p_sum[p_sum["pair_id"] == pid]["stress_class"].iloc[0]
        col, alpha, lw, zo = class_style[sc]
        valid = sub.dropna(subset=["lnR_kL"])
        ax_a.plot(valid["L_1e8"], valid["lnR_kL"], color=col, alpha=alpha, lw=lw, zorder=zo)
        if sc == "Sign_Flip_L_Sensitive" and len(valid):
            r0 = valid.iloc[0]
            r_end = valid.iloc[-1]
            auth = str(r0["first_author"]).split()[-1]
            flip_info.append((pid, f"{auth} {int(r0['pub_year'])}", float(r0["L_1e8"]), float(r0["lnR_kL"]), float(r_end["L_1e8"]), float(r_end["lnR_kL"])))

    # Hand-placed crisp annotations for each of the 4 sign-flip primary papers (zero collision!)
    for pid, lbl, lx0, ly0, lx1, ly1 in flip_info:
        if "Ma" in lbl:
            ax_a.annotate(lbl, xy=(1.10, ly0), xytext=(1.12, 0.30), fontsize=7.4, fontweight="bold", color=C_CRIM,
                          arrowprops=dict(arrowstyle="-", color=C_CRIM, lw=0.7))
        elif "Tong" in lbl:
            ax_a.annotate(lbl, xy=(1.10, ly0), xytext=(1.27, 0.24), fontsize=7.4, fontweight="bold", color=C_CRIM,
                          arrowprops=dict(arrowstyle="-", color=C_CRIM, lw=0.7))
        elif "Shi" in lbl:
            ax_a.annotate(lbl, xy=(1.10, ly0), xytext=(1.12, 0.11), fontsize=7.4, fontweight="bold", color=C_CRIM,
                          arrowprops=dict(arrowstyle="-", color=C_CRIM, lw=0.7))
        else:
            # Nozariasbmarz 2020 rises upward toward right!
            ax_a.annotate(lbl, xy=(1.90, ly1 - 0.01), xytext=(1.50, 0.14), fontsize=7.3, fontweight="bold", color=C_CRIM,
                          arrowprops=dict(arrowstyle="->", color=C_CRIM, lw=0.7))

    ax_a.text(1.265, -1.27, "Candolfi '25\n14 T direct\n($L$ = 1.25)", fontsize=7.3, fontweight="bold", color=C_BLUE, va="bottom")
    ax_a.text(1.665, -1.27, "Typical SPB\n($L$ = 1.65)", fontsize=7.3, fontweight="bold", color=C_SLATE, va="bottom")
    ax_a.text(1.99, 0.29, "Sign-flip zone ($\\kappa_L$ rises)", fontsize=7.3, color=C_CRIM, fontweight="bold", ha="right")
    ax_a.text(1.99, -0.07, "Within 15% floor", fontsize=7.0, color="#92400E", ha="right",
              bbox=dict(boxstyle="square,pad=0.12", facecolor="#FEF3C7", edgecolor="none", alpha=0.88))

    ax_a.set_xlim(1.08, 2.02)
    ax_a.set_ylim(-1.32, 0.39)
    ax_a.set_xlabel("Assumed Lorenz number, $L$ ($\\times 10^{-8}\\ \\mathrm{W\\ \\Omega\\ K^{-2}}$)")
    ax_a.set_ylabel("Recomputed lattice-$\\kappa$ ratio, $\\ln(\\kappa_{L,\\mathrm{mod}}/\\kappa_{L,\\mathrm{ctrl}})$")
    ax_a.set_title("Lorenz stress test of 39 primary $\\kappa_L$-reduction claims", fontweight="bold", pad=10, loc="left")
    panel_label(ax_a, "a", x=-0.18, y=1.10)

    # --- Panel b: Classification Breakdown + Shift Callout ---
    style_ax(ax_b, "y")
    cls_order = [
        ("Robust_Reduction_All_L", "Robust\n(>15%\nall $L$)", C_TEAL),
        ("Attenuated_Below_15pct_Floor", "Attenuated\n(<15%\nfloor)", C_AMBER),
        ("Sign_Flip_L_Sensitive", "Sign flip\n($\\kappa_L$ rises!)", C_CRIM),
        ("Unphysical_Negative_kL", "Unphysical\n($\\kappa_L \\leq 0$)", C_PLUM),
    ]
    n_claim = len(claimed_ids)
    counts_b = [int((p_sum["stress_class"] == k).sum()) for k, _, _ in cls_order]
    pcts_b = [c / n_claim * 100.0 for c in counts_b]
    xb = np.arange(len(cls_order))
    ax_b.bar(xb, pcts_b, width=0.58, color=[c[2] for c in cls_order], alpha=0.90, edgecolor="white", lw=0.7, zorder=3)
    for xi, cnt, pct in zip(xb, counts_b, pcts_b):
        ax_b.text(xi, pct + 1.8, f"{pct:.1f}%\n({cnt}/39)", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#222222")
    ax_b.set_xticks(xb)
    ax_b.set_xticklabels([c[1] for c in cls_order], fontsize=7.5)
    ax_b.set_ylim(0, 78)
    ax_b.set_ylabel("Share of 39 primary $\\kappa_L$ claims (%)")
    ax_b.set_title("41.0% of $\\kappa_L$ claims are $L$-fragile", fontweight="bold", pad=10, loc="left")

    med_dk_all = float(lsum["delta_kL_mod_165_vs_125"].median())
    ax_b.text(
        0.97, 0.96,
        f"Shifting $L$: 1.65 $\\to$ 1.25\nraises inferred $\\kappa_L$ by\nmedian +{med_dk_all:.3f} W m$^{{-1}}$ K$^{{-1}}$\n(+20–30% of BST $\\kappa_L$)",
        transform=ax_b.transAxes, ha="right", va="top", fontsize=7.3, fontweight="bold", color=C_NAVY,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#EFF6FF", edgecolor=C_BLUE, lw=0.8),
    )
    panel_label(ax_b, "b", x=-0.26, y=1.10)

    # --- Panel c: Sub-Cahill Mirage — Recomputed kL at L=1.65 vs Candolfi L=1.25 ---
    style_ax(ax_c, "x")
    low14 = p_sum.sort_values("kL_mod_165", ascending=True).head(14).reset_index(drop=True)
    y_l = np.arange(len(low14))[::-1]

    ax_c.axvline(0.31, color=C_CRIM, linestyle="--", lw=1.1, zorder=2)
    ax_c.axvspan(-0.15, 0.31, color="#FEE2E2", alpha=0.45, zorder=1)
    ax_c.text(0.30, 13.75, "Cahill limit (0.31)", fontsize=7.3, fontweight="bold", color=C_CRIM, ha="right", va="bottom")

    lbls_c = []
    for i, r in low14.iterrows():
        yp = y_l[i]
        k165 = r["kL_mod_165"]
        k125 = r["kL_mod_125"]
        ax_c.plot([k165, k125], [yp, yp], color=C_BLUE, lw=1.7, zorder=3)
        ax_c.scatter([k165], [yp], s=26, color=C_VERM, edgecolors="#222222", lw=0.6, zorder=4, label="SPB ($L$ = 1.65)" if i == 0 else "")
        ax_c.scatter([k125], [yp], s=28, color=C_BLUE, marker="s", edgecolors="#111111", lw=0.6, zorder=5, label="14 T ($L$ = 1.25)" if i == 0 else "")
        surname = str(r["first_author"]).split()[-1]
        lbls_c.append(f"{surname} {int(r['pub_year'])}")

    ax_c.set_yticks(y_l)
    ax_c.set_yticklabels(lbls_c, fontsize=7.7)
    ax_c.set_xlim(-0.12, 0.96)
    ax_c.set_ylim(-0.8, 14.5)
    ax_c.set_xlabel("Inferred $\\kappa_L$ (W m$^{-1}$ K$^{-1}$)")
    ax_c.set_title("Sub-Cahill $\\kappa_L$ shift under 14 T $L$", fontweight="bold", pad=10, loc="left")
    ax_c.legend(loc="center left", bbox_to_anchor=(0.01, 0.22), frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=7.0)
    panel_label(ax_c, "c", x=-0.42, y=1.10)

    fig.savefig(FIGS / "Fig3_lorenz_stress_test_all_pairs.png", dpi=300)
    plt.close(fig)
    print("Saved polished Fig3_lorenz_stress_test_all_pairs.png")


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
