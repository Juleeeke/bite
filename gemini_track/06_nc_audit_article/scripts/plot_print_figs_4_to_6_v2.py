#!/usr/bin/env python3
"""
Nature Communications Print-Spec Main Figures 4-6 (v2.1 — Zero-Collision Print Polish).

Strict print specifications:
  - Physical width: exact 183 mm (double-column Nature Communications width).
  - Typography: DejaVu Sans / Arial / Helvetica, 5.4-7.5 pt labels, 8.0 pt bold lowercase panel letters,
    Unicode symbols (zero sub-5pt mathtext glyphs).
  - Vector + Raster exports: .svg (svg.fonttype='none'), .pdf (pdf.fonttype=42),
    600 dpi LZW .tiff, and 600 dpi .png.
  - Render-time panel alignment gate: require_matplotlib_panel_alignment() <= 1.5 pt.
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
    "font.size": 6.5,
    "axes.titlesize": 7.1,
    "axes.labelsize": 6.6,
    "xtick.labelsize": 5.9,
    "ytick.labelsize": 5.9,
    "legend.fontsize": 5.6,
    "axes.linewidth": 0.65,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.4,
    "ytick.major.size": 2.4,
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


def style_ax(ax: mpl.axes.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(direction="out")


def add_panel_label(fig: mpl.figure.Figure, ax: mpl.axes.Axes, letter: str, dx_pt: float = -28.0, dy_pt: float = 5.0) -> None:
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
# FIGURE 4: Baseline Compression, Axis-Matched Benchmarks, Dose MC & Caliper
# ---------------------------------------------------------------------------
def build_fig4(stats_d: dict) -> None:
    pairs = pd.read_csv(DATA / "paired_meta_dataset_verified.csv")
    cal_df = pd.read_csv(DATA / "caliper_sensitivity_table.csv")
    mc_df = pd.read_csv(DATA / "optimal_dose_mc_benchmark.csv")

    n_before = len(pairs)
    bw = pairs[(pairs["is_primary_pair"] == True) & (pairs["rigor_tier"] != "Tier4_CrossDir_or_PhysicsFail") & pairs["lnR_zT_max"].notna()].copy()
    n_after = len(bw)
    assert n_after == 51 and n_before >= n_after

    width_mm = 183.0
    height_mm = 118.0
    fig = plt.figure(figsize=(width_mm / 25.4, height_mm / 25.4))
    gs = GridSpec(2, 2, figure=fig, left=0.105, right=0.97, bottom=0.09, top=0.92, wspace=0.30, hspace=0.42)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[1, 0])
    ax4 = fig.add_subplot(gs[1, 1])

    # Panel a: Control zT_max vs ln R with clipped ref lines so top stats are untouched!
    tier_cols = {
        "Tier1_Strict_CoDir_SingleFactor": BLUE,
        "Tier2_CoDir_CoVaried": TEAL,
        "Tier3_Direction_Unreported": ORANGE,
    }
    ax1.axhline(0.0, color=SLATE, linestyle="--", linewidth=0.65)
    ax1.axvline(1.00, ymin=0.0, ymax=0.66, color=NAVY, linestyle=":", linewidth=0.75)
    ax1.axvline(0.90, ymin=0.0, ymax=0.66, color=VERMILION, linestyle=":", linewidth=0.75)
    for tkey, col in tier_cols.items():
        sub = bw[bw["rigor_tier"] == tkey]
        lbl = {"Tier1_Strict_CoDir_SingleFactor": "Tier 1", "Tier2_CoDir_CoVaried": "Tier 2", "Tier3_Direction_Unreported": "Tier 3"}[tkey]
        ax1.scatter(sub["zT_max_ctrl"], sub["lnR_zT_max"], s=17, facecolor=col, edgecolor="white", linewidth=0.35, alpha=0.88, label=lbl, zorder=3)

    bat = stats_d["weak_baseline_confounding_v2"]["sensitivity_battery"]
    xs_full = np.linspace(0.24, 1.38, 80)
    ax1.plot(xs_full, bat["full_non_tier4_n51"]["ols_intercept"] + bat["full_non_tier4_n51"]["ols_slope"] * xs_full,
             color=DARK, linewidth=0.95, zorder=2)
    xs_trim = np.linspace(0.55, 1.38, 60)
    ax1.plot(xs_trim, bat["excl_Femi_and_Fortulan_n49"]["ols_intercept"] + bat["excl_Femi_and_Fortulan_n49"]["ols_slope"] * xs_trim,
             color=VERMILION, linestyle="--", linewidth=0.9, zorder=2)

    femi = bw[bw["first_author"] == "Olu Emmanuel Femi"].iloc[0]
    fort = bw[bw["first_author"] == "Raphael Fortulan"].iloc[0]
    ax1.annotate("Femi 2021", xy=(femi["zT_max_ctrl"], femi["lnR_zT_max"]), xytext=(0.30, 1.58),
                 fontsize=5.3, color=VERMILION, fontweight="bold", arrowprops=dict(arrowstyle="->", color=VERMILION, lw=0.55))
    ax1.annotate("Fortulan 2024", xy=(fort["zT_max_ctrl"], fort["lnR_zT_max"]), xytext=(0.48, 1.00),
                 fontsize=5.3, color=NAVY, arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.55))

    ax1.text(0.98, 0.97, "Oldham r = −0.41 (P = 0.003)\nExcl. 2 tail: r = +0.15 (P = 0.30)\nSplit <1.0 vs ≥1.0: P = 0.171",
             transform=ax1.transAxes, ha="right", va="top", fontsize=5.3, color=SLATE)
    ax1.set_xlim(0.10, 1.48)
    ax1.set_ylim(-0.72, 1.80)
    ax1.set_xlabel("Control peak zTmax,ctrl")
    ax1.set_ylabel("Paired peak gain, ln R")
    ax1.set_title("Tail-driven baseline compression", pad=5, fontweight="bold")
    ax1.legend(loc="lower left", frameon=False, ncol=3, handletextpad=0.2, columnspacing=0.55, fontsize=5.5)
    style_ax(ax1)
    add_panel_label(fig, ax1, "a", dx_pt=-36.0, dy_pt=5.0)

    # Panel b: Axis-matched Kumari 2025 control zT distributions (all text in clean top/bottom bands!)
    perp = bw[bw["elec_direction"].isin(["perp_press", "par_growth"])]["zT_max_ctrl"].sort_values().to_numpy()
    par = bw[bw["elec_direction"].isin(["par_press", "perp_growth"])]["zT_max_ctrl"].sort_values().to_numpy()
    unsp = bw[bw["elec_direction"] == "unspecified"]["zT_max_ctrl"].sort_values().to_numpy()

    groups_b = [
        (perp, "In-plane (⊥)\n(n = 25)", BLUE, 1.163),
        (par, "Cross-plane (∥)\n(n = 10)", TEAL, 0.995),
        (unsp, "Unspecified\n(n = 16)", ORANGE, None),
    ]
    for idx, (arr, _, col, bench) in enumerate(groups_b):
        ord_i = np.arange(len(arr))
        off = ((ord_i % 5) - 2.0) * 0.062 if len(arr) > 4 else np.linspace(-0.12, 0.12, len(arr))
        ax2.scatter(idx + off, arr, s=15, facecolor=col, edgecolor="white", linewidth=0.35, alpha=0.88, zorder=3)
        med = float(np.median(arr))
        q25, q75 = np.percentile(arr, [25, 75])
        ax2.plot([idx - 0.22, idx + 0.22], [med, med], color=DARK, linewidth=1.25, zorder=5)
        ax2.plot([idx, idx], [q25, q75], color=DARK, linewidth=0.95, zorder=4)
        if bench is not None:
            ax2.plot([idx - 0.34, idx + 0.34], [bench, bench], color=VERMILION, linestyle="--", linewidth=0.95, zorder=4)
            pct_below = float((arr < bench).mean() * 100.0)
            ax2.text(idx, 1.50, f"{pct_below:.0f}% < {bench:.3f}", ha="center", va="bottom", fontsize=5.5, color=VERMILION, fontweight="bold")
        else:
            ax2.text(idx, 1.46, "44% < 0.995\n75% < 1.163", ha="center", va="bottom", fontsize=5.3, color=SLATE)

    ax2.set_xticks([0, 1, 2])
    ax2.set_xticklabels([g[1] for g in groups_b])
    ax2.set_xlim(-0.52, 2.52)
    ax2.set_ylim(-0.08, 1.72)
    ax2.set_ylabel("Control peak zTmax,ctrl")
    ax2.set_title("Axis-matched Kumari 2025 benchmarks", pad=5, fontweight="bold")
    ax2.text(0.50, 0.03, "Co-dir (n = 35): 25/35 (71.4%) below axis-matched SPS",
             transform=ax2.transAxes, ha="center", va="bottom", fontsize=5.3, color=SLATE)
    style_ax(ax2)
    add_panel_label(fig, ax2, "b", dx_pt=-32.0, dy_pt=5.0)

    # Panel c: Optimal-Dose Selection Monte Carlo Benchmark (clean spacing, zero stroke crossing!)
    mc0 = mc_df[(mc_df["true_dose_mean_mu0"] == 0.0) & (mc_df["dose_sd_sigma"] == 0.08)].sort_values("n_doses_m")
    mc1 = mc_df[(mc_df["true_dose_mean_mu0"] == 0.10) & (mc_df["dose_sd_sigma"] == 0.08)].sort_values("n_doses_m")

    ax3.plot(mc0["n_doses_m"], mc0["expected_max_pct"], "-o", color=BLUE, markersize=3.8, label="Null effect (μ₀ = 0, σ = 0.08)")
    ax3.plot(mc1["n_doses_m"], mc1["expected_max_pct"], "-s", color=TEAL, markersize=3.6, label="Modest effect (μ₀ = +0.10)")
    # Clean non-overlapping point annotations strictly below blue curve and strictly above teal curve!
    for _, r in mc0.iterrows():
        m_v = int(r["n_doses_m"])
        if m_v == 1:
            ax3.text(1.08, -1.6, "0.0% (≤0: 50%)", ha="left", va="top", fontsize=5.3, color=BLUE)
        elif m_v == 4:
            ax3.text(4.0, 6.2, "+8.6%\n(≤0: 6.3%)", ha="center", va="top", fontsize=5.3, color=BLUE)
        elif m_v == 6:
            ax3.text(6.0, 8.2, "+10.6%\n(≤0: 1.6%)", ha="center", va="top", fontsize=5.3, color=BLUE)
    for _, r in mc1.iterrows():
        m_v = int(r["n_doses_m"])
        if m_v == 1:
            ax3.text(1.0, 12.2, "+10.5%", ha="center", va="bottom", fontsize=5.3, color=TEAL)
        elif m_v == 4:
            ax3.text(4.0, 21.8, "+20.0%", ha="center", va="bottom", fontsize=5.3, color=TEAL)
        elif m_v == 6:
            ax3.text(5.85, 24.0, "+22.3%", ha="center", va="bottom", fontsize=5.3, color=TEAL)

    ax3.set_xticks([1, 3, 4, 5, 6])
    ax3.set_xlim(0.55, 6.55)
    ax3.set_ylim(-6.5, 34.5)
    ax3.set_xlabel("Tested doses per study, m")
    ax3.set_ylabel("Expected best-dose gain (%)")
    ax3.set_title("Optimal-dose order-statistic bias", pad=5, fontweight="bold")
    ax3.legend(loc="upper left", frameon=False, handlelength=1.1, borderpad=0.1, fontsize=5.4)
    style_ax(ax3)
    add_panel_label(fig, ax3, "c", dx_pt=-36.0, dy_pt=5.0)

    # Panel d: Zero-Cliff Caliper Sensitivity (legend at upper left where bars are short!)
    hs = cal_df["caliper_h_lnR"].to_numpy()
    npos = cal_df["n_pos_0_to_h"].to_numpy()
    nneg = cal_df["n_neg_negh_to_0"].to_numpy()
    x_c = np.arange(len(hs))
    bw_c = 0.38

    ax4.bar(x_c - bw_c / 2, npos, width=bw_c, color=BLUE, edgecolor=NAVY, linewidth=0.45, label="Positive (0, +h]")
    ax4.bar(x_c + bw_c / 2, nneg, width=bw_c, color=VERMILION, edgecolor=DARK, linewidth=0.45, label="Negative [−h, 0]")
    for i, (vp, vn) in enumerate(zip(npos, nneg)):
        ax4.text(x_c[i] - bw_c / 2, vp + 0.55, str(int(vp)), ha="center", va="bottom", fontsize=5.3, color=NAVY, fontweight="bold")
        ax4.text(x_c[i] + bw_c / 2, vn + 0.55, str(int(vn)), ha="center", va="bottom", fontsize=5.3, color=VERMILION)

    ax4.axvline(4.5, ymin=0.0, ymax=0.80, color=VERMILION, linestyle="--", linewidth=0.75)
    ax4.text(4.5, 25.0, "Candolfi 2025 (−0.156)", ha="center", va="bottom", fontsize=5.3, color=VERMILION)
    ax4.text(0.03, 0.67, "h = ±0.15: 11 vs 0\nP = 9.8×10⁻⁴ (null: 0.0035)",
             transform=ax4.transAxes, ha="left", va="top", fontsize=5.3, color=SLATE)
    ax4.set_xticks(x_c)
    ax4.set_xticklabels([f"{h:.2f}" for h in hs])
    ax4.set_ylim(0, 29.5)
    ax4.set_xlabel("Caliper half-width, h (ln R units)")
    ax4.set_ylabel("Primary papers in caliper (n)")
    ax4.set_title("Zero-cliff caliper sensitivity", pad=5, fontweight="bold")
    ax4.legend(loc="upper left", frameon=False, handlelength=1.0, borderpad=0.1, fontsize=5.4)
    style_ax(ax4)
    add_panel_label(fig, ax4, "d", dx_pt=-32.0, dy_pt=5.0)

    save_print_figure(fig, "Fig4_Baseline_DoseMC_Caliper_v2", panel_ids=["a", "b", "c", "d"])


# ---------------------------------------------------------------------------
# FIGURE 5: Electronic muW/rH Audit, Cp Confounding & Dual-Pass Digitization
# ---------------------------------------------------------------------------
def build_fig5(stats_d: dict) -> None:
    pairs = pd.read_csv(DATA / "paired_meta_dataset_verified.csv")
    dig = pd.read_csv(DATA / "digitized_curves_summary_10papers.csv")
    dig_m = json.loads((DATA / "digitization_repeatability_metrics.json").read_text(encoding="utf-8"))

    n_before = len(pairs)
    prim = pairs[pairs["is_primary_pair"] == True].copy()
    mw_df = prim.dropna(subset=["lnR_muW", "lnR_zT_RT"]).copy()
    ms_df = prim.dropna(subset=["mstar_r1_mod", "mstar_exact_mod", "lnR_mstar_r1", "lnR_mstar_exact"]).copy()
    n_after = len(mw_df)
    assert n_before >= n_after

    width_mm = 183.0
    height_mm = 118.0
    fig = plt.figure(figsize=(width_mm / 25.4, height_mm / 25.4))
    gs = GridSpec(2, 2, figure=fig, left=0.145, right=0.97, bottom=0.09, top=0.92, wspace=0.33, hspace=0.42)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[1, 0])
    ax4 = fig.add_subplot(gs[1, 1])

    # Panel a: Deduplicated primary-pair lnR_muW vs lnR_zT_RT (clip x=0 line below top stats!)
    el = stats_d["electronic_muW_vs_rH_primary_dedup"]
    ax1.axhline(0, color=SLATE, linestyle="--", linewidth=0.65)
    ax1.axvline(0, ymin=0.0, ymax=0.68, color=SLATE, linestyle="--", linewidth=0.65)
    tcols = {
        "Tier1_Strict_CoDir_SingleFactor": BLUE,
        "Tier2_CoDir_CoVaried": TEAL,
        "Tier3_Direction_Unreported": ORANGE,
        "Tier4_CrossDir_or_PhysicsFail": VERMILION,
    }
    for tk, col in tcols.items():
        sub = mw_df[mw_df["rigor_tier"] == tk]
        if len(sub):
            ax1.scatter(sub["lnR_muW"], sub["lnR_zT_RT"], s=17, facecolor=col, edgecolor="white", linewidth=0.35, alpha=0.88, label=tk.split("_")[0], zorder=3)

    slope, intercept = np.polyfit(mw_df["lnR_muW"], mw_df["lnR_zT_RT"], 1)
    xs = np.linspace(mw_df["lnR_muW"].min(), mw_df["lnR_muW"].max(), 50)
    ax1.plot(xs, intercept + slope * xs, color=DARK, linewidth=0.9, zorder=2)

    sp_rt = el["spearman_lnR_muW_vs_zTRT"]
    ax1.text(0.03, 0.97, f"Primary (n = {sp_rt['n']}): ρ = {sp_rt['rho']:.2f}, P = {sp_rt['p']:.1e}\nvs zTmax: ρ = {el['spearman_lnR_muW_vs_zTmax']['rho']:.2f}",
             transform=ax1.transAxes, ha="left", va="top", fontsize=5.4, color=SLATE)
    ax1.set_ylim(-0.92, 1.55)
    ax1.set_xlabel("Weighted mobility ratio, ln(μW,mod / μW,ctrl)")
    ax1.set_ylabel("300 K gain, ln R (zTRT)")
    ax1.set_title("Hall-independent weighted mobility", pad=5, fontweight="bold")
    ax1.legend(loc="lower right", frameon=False, ncol=2, handletextpad=0.2, columnspacing=0.5, fontsize=5.4)
    style_ax(ax1)
    add_panel_label(fig, ax1, "a", dx_pt=-54.0, dy_pt=5.0)

    # Panel b: Acoustic r_H(eta) impact on single-sample m* vs paired ratio cancellation
    abs_inc = ((ms_df["mstar_exact_mod"] - ms_df["mstar_r1_mod"]) / ms_df["mstar_r1_mod"] * 100.0).sort_values().to_numpy()
    pair_dist = ((np.exp((ms_df["lnR_mstar_exact"] - ms_df["lnR_mstar_r1"]).abs()) - 1.0) * 100.0).sort_values().to_numpy()

    b_data = [abs_inc, pair_dist]
    b_cols = [VERMILION, TEAL]
    b_lbls = [f"Single-sample m*\n(exact rH vs 1)\n(n = {len(ms_df)})", f"Paired m* ratio\n|Δ(m*mod/m*ctrl)|\n(n = {len(ms_df)})"]
    for idx, (arr, col) in enumerate(zip(b_data, b_cols)):
        ord_i = np.arange(len(arr))
        off = ((ord_i % 5) - 2.0) * 0.055
        ax2.scatter(idx + off, arr, s=14, facecolor=col, edgecolor="white", linewidth=0.35, alpha=0.85, zorder=3)
        med = float(np.median(arr))
        q25, q75 = np.percentile(arr, [25, 75])
        ax2.plot([idx - 0.22, idx + 0.22], [med, med], color=DARK, linewidth=1.25, zorder=5)
        ax2.plot([idx, idx], [q25, q75], color=DARK, linewidth=0.95, zorder=4)
        ax2.text(idx + 0.25, med, f"Med\n{med:.2f}%", va="center", ha="left", fontsize=5.5, color=DARK, fontweight="bold")

    ax2.axhline(el["max_theoretical_rH_mstar_increase_pct"], color=SLATE, linestyle=":", linewidth=0.75)
    ax2.text(1.52, el["max_theoretical_rH_mstar_increase_pct"] + 0.3, "Acoustic cap: +11.55%", ha="right", va="bottom", fontsize=5.3, color=SLATE)
    ax2.set_xticks([0, 1])
    ax2.set_xticklabels(b_lbls)
    ax2.set_xlim(-0.46, 1.58)
    ax2.set_ylim(-0.6, 13.6)
    ax2.set_ylabel("SPB m* bias magnitude (%)")
    ax2.set_title("Hall-factor rH(η) bias vs cancellation", pad=5, fontweight="bold")
    style_ax(ax2)
    add_panel_label(fig, ax2, "b", dx_pt=-36.0, dy_pt=5.0)

    # Panel c: Multivariable HC3 OLS regression for Cp method & covariates (n = 51)
    ols_list = stats_d["cp_method_multivariable_and_fdr"]["cp_multivariable_ols_hc3_n51"]
    terms = ols_list[1:]
    t_names = [
        "Cp: Dulong–Petit",
        "Cp: Unspecified",
        "Control zTctrl",
        "Co-directional",
        "Fig. visual read",
    ]
    betas = np.array([t["beta_lnR"] for t in terms])
    ses = np.array([t["se_hc3"] for t in terms])
    pvals = [t["p_two_sided"] for t in terms]
    yc = np.arange(len(t_names))[::-1]

    ax3.axvline(0.0, ymin=0.14, ymax=0.98, color=SLATE, linestyle="--", linewidth=0.75)
    for yv, b, s, pv in zip(yc, betas, ses, pvals):
        col = VERMILION if pv < 0.05 else (ORANGE if pv < 0.10 else BLUE)
        ax3.errorbar(b, yv, xerr=1.96 * s, fmt="o", markersize=4.0, color=col, ecolor=col, elinewidth=0.95, capsize=2.4, zorder=3)
        p_str = f"P = {pv:.3f}" if pv >= 0.001 else f"P = {pv:.1e}"
        # Keep P-values strictly clear of x=0 dashed line and left spine!
        if b + 1.96 * s < -0.05:
            ax3.text(b, yv + 0.30, p_str, va="bottom", ha="center", fontsize=5.4, color=col, fontweight="bold" if pv < 0.05 else "normal")
        else:
            ax3.text(b + 1.96 * s + 0.05, yv, p_str, va="center", ha="left", fontsize=5.4, color=col, fontweight="bold" if pv < 0.05 else "normal")

    ax3.set_yticks(yc)
    ax3.set_yticklabels(t_names)
    ax3.set_xlim(-1.95, 1.15)
    ax3.set_ylim(-0.95, 4.55)
    ax3.set_xlabel("HC3 OLS β in ln R (95% CI, vs DSC)")
    ax3.set_title("Confounding-adjusted Cp model (R² = 0.60)", pad=5, fontweight="bold")
    ax3.text(0.50, 0.03, "Unadj. KW: P = 0.0065 (BH q = 0.072)",
             transform=ax3.transAxes, ha="center", va="bottom", fontsize=5.3, color=SLATE)
    style_ax(ax3)
    add_panel_label(fig, ax3, "c", dx_pt=-54.0, dy_pt=5.0)

    # Panel d: 10-paper dual-pass digitization harmonized 300-473 K zT_avg vs zT_max
    x_max = dig["pct_zT_max_dig"].to_numpy()
    y_avg = dig["pct_zT_avg_300_473"].to_numpy()
    ax4.plot([-32, 138], [-32, 138], color=SLATE, linestyle="--", linewidth=0.75, zorder=1)

    c_pts = [TEAL if dT >= 25 else (VERMILION if dT < 0 else BLUE) for dT in dig["delta_T_peak_K"]]
    ax4.scatter(x_max, y_avg, s=22, facecolor=c_pts, edgecolor=DARK, linewidth=0.45, zorder=3)

    # Carefully placed labels strictly away from the y=x diagonal and other dots!
    ann_abs = {
        "Zhou 2025 (NC SGF-RM)": ("Zhou 2025", (68, 136)),
        "Tong 2022 (Cu8GeSe6)": ("Tong 2022 (+50 K)", (-28, 72)),
        "Jin 2024 (CsPbI3)": ("Jin 2024", (78, 44)),
        "Qin 2022 (Nanotwins)": ("Qin 2022 (+150 K)", (18, -24)),
    }
    for _, r in dig.iterrows():
        if r["study"] in ann_abs:
            lbl, (tx, ty) = ann_abs[r["study"]]
            ax4.annotate(lbl, xy=(r["pct_zT_max_dig"], r["pct_zT_avg_300_473"]),
                         xytext=(tx, ty), fontsize=5.3, color=DARK,
                         arrowprops=dict(arrowstyle="->", color=SLATE, lw=0.55, shrinkA=1, shrinkB=2.5))

    ax4.text(0.03, 0.97, f"300–473 K: +{dig_m['harmonized_300_473_mean_pct_gain']:.1f}% vs Peak: +{dig_m['peak_zT_mean_pct_gain_same10']:.1f}%\nWilcoxon W = 10, P = {dig_m['wilcoxon_harmonized_avg_vs_max_p']:.3f}\n11 anchors MAPE = {dig_m['published_zTavg_anchor_mape_concordant_pct']:.2f}%",
             transform=ax4.transAxes, ha="left", va="top", fontsize=5.3, color=SLATE)
    ax4.set_xlim(-35, 145)
    ax4.set_ylim(-35, 162)
    ax4.set_xlabel("Digitized peak zTmax gain (%)")
    ax4.set_ylabel("300–473 K zTavg gain (%)")
    ax4.set_title("Dual-pass curve digitization (n = 10)", pad=5, fontweight="bold")
    style_ax(ax4)
    add_panel_label(fig, ax4, "d", dx_pt=-36.0, dy_pt=5.0)

    save_print_figure(fig, "Fig5_Electronic_Cp_Digitization_v2", panel_ids=["a", "b", "c", "d"])


# ---------------------------------------------------------------------------
# FIGURE 6: Mechanism Evidence Scorecard & Retrospective Audit Completeness
# ---------------------------------------------------------------------------
def build_fig6(stats_d: dict) -> None:
    mech = pd.read_csv(DATA / "mechanism_evidence_grades.csv")
    mrc = pd.read_csv(DATA / "mrc_retrospective_8pt_matrix.csv")

    width_mm = 183.0
    height_mm = 98.0
    fig = plt.figure(figsize=(width_mm / 25.4, height_mm / 25.4))
    gs = GridSpec(1, 2, figure=fig, width_ratios=[1.15, 1.0], left=0.175, right=0.97, bottom=0.14, top=0.85, wspace=0.52)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])

    disp_map = {
        "nanocomposite_heterointerfaces": "Nanocomposites &\nheterointerfaces",
        "dislocation_array_defect": "Dislocation arrays &\nliquid sintering",
        "bipolar_suppression": "Bipolar suppression\n(high-T unaudited)",
        "antisite_Te_stoichiometry": "Antisite & Te\nstoichiometry",
        "nanotwin_grain_refinement": "Nanotwins & grain\nrefinement",
        "band_convergence_alignment": "Band convergence &\nalignment",
        "process_texture_engineering": "Process & texture\nengineering",
    }
    grade_order = [
        "nanocomposite_heterointerfaces",
        "dislocation_array_defect",
        "bipolar_suppression",
        "antisite_Te_stoichiometry",
        "nanotwin_grain_refinement",
        "band_convergence_alignment",
        "process_texture_engineering",
    ]
    m_ord = mech.set_index("mechanism_family").loc[grade_order].reset_index().iloc[::-1].reset_index(drop=True)
    y_m = np.arange(len(m_ord))

    grade_cols = [TEAL if g.startswith("A") else (ORANGE if g.startswith("B") else VERMILION) for g in m_ord["evidence_grade"]]
    ax1.barh(y_m, m_ord["median_pct_gain"], height=0.60, color=grade_cols, edgecolor=DARK, linewidth=0.45)
    ax1.axvline(20.0, ymin=0.0, ymax=0.86, color=SLATE, linestyle="--", linewidth=0.75)

    for i, r in m_ord.iterrows():
        g_let = r["evidence_grade"][0]
        # Place every text label strictly clear of the x=20 dashed line!
        x_txt = max(float(r["median_pct_gain"]) + 1.5, 22.0)
        ax1.text(x_txt, i, f"Grade {g_let} (T1: {int(r['n_strict_tier1'])}/{int(r['n_primary_papers'])})",
                 va="center", ha="left", fontsize=5.5, color=DARK, fontweight="bold" if g_let == "A" else "normal")

    ax1.set_yticks(y_m)
    ax1.set_yticklabels([disp_map[k] for k in m_ord["mechanism_family"]])
    ax1.set_xlim(0, 74)
    ax1.set_ylim(-0.6, 7.55)
    ax1.set_xlabel("Median paired peak zT gain (%)")
    ax1.set_title("Protocol-restored mechanism grades", pad=6, fontweight="bold")
    handles = [
        mpl.patches.Patch(facecolor=TEAL, edgecolor=DARK, linewidth=0.4, label="Grade A"),
        mpl.patches.Patch(facecolor=ORANGE, edgecolor=DARK, linewidth=0.4, label="Grade B"),
        mpl.patches.Patch(facecolor=VERMILION, edgecolor=DARK, linewidth=0.4, label="Grade C"),
    ]
    ax1.legend(handles=handles, loc="upper left", ncol=3, frameon=False, handlelength=0.9, columnspacing=0.8, handletextpad=0.35, fontsize=5.5)
    style_ax(ax1)
    add_panel_label(fig, ax1, "a", dx_pt=-68.0, dy_pt=6.0)

    # Panel b: Retrospective 8-Point Audit Compliance across 53 Primary Papers
    items = [
        ("mrc_control", "Within-paper control"),
        ("mrc_physics_checked", "Physics-checked pass"),
        ("mrc_lorenz_disclosed", "Lorenz model stated"),
        ("mrc_dir_disclosed", "Directions disclosed"),
        ("mrc_codir", "Co-directional pair"),
        ("mrc_single_factor", "Single-factor isolated"),
        ("mrc_measured_cp_or_ss", "Measured Cp / PPMS"),
        ("mrc_stab_or_repro", "Stability or repro."),
    ]
    rates = [float(mrc[col].mean() * 100.0) for col, _ in items]
    counts_i = [int(mrc[col].sum()) for col, _ in items]
    labels_i = [lbl for _, lbl in items]
    y_i = np.arange(len(items))[::-1]
    bar_cols = [TEAL if r >= 80 else (BLUE if r >= 65 else ORANGE) for r in rates]

    ax2.barh(y_i, rates, height=0.62, color=bar_cols, edgecolor=DARK, linewidth=0.45)
    ax2.axvline(50.0, ymin=0.0, ymax=0.92, color=SLATE, linestyle=":", linewidth=0.7)
    for yv, rt, cnt in zip(y_i, rates, counts_i):
        ax2.text(rt + 1.8, yv, f"{rt:.0f}% ({cnt}/53)", va="center", ha="left", fontsize=5.5, color=DARK)

    retro = stats_d["retrospective_audit_and_temporal"]
    ax2.set_yticks(y_i)
    ax2.set_yticklabels(labels_i)
    ax2.set_xlim(0, 136)
    ax2.set_ylim(-0.6, 8.6)
    ax2.set_xlabel("Compliance (% of n = 53)")
    ax2.set_title("Retrospective 8-point audit compliance", pad=6, fontweight="bold")
    # Put summary cleanly in open top band above top bar (y = 8.15)
    ax2.text(0.02, 0.97, f"Mean {retro['retro_score_mean_of_8']:.2f}/8 (6/53 full 8/8) · Time ρ = {retro['year_vs_retro_spearman_r']:.2f}, P = {retro['year_vs_retro_p']:.2f}",
             transform=ax2.transAxes, ha="left", va="top", fontsize=5.3, color=SLATE)
    style_ax(ax2)
    add_panel_label(fig, ax2, "b", dx_pt=-54.0, dy_pt=6.0)

    save_print_figure(fig, "Fig6_Mechanism_MRC_Audit_v2", panel_ids=["a", "b"])


def main() -> None:
    stats_d = json.loads((DATA / "nc_audit_master_stats.json").read_text(encoding="utf-8"))
    build_fig4(stats_d)
    build_fig5(stats_d)
    build_fig6(stats_d)


if __name__ == "__main__":
    main()
