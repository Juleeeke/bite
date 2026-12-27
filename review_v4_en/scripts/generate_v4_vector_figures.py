#!/usr/bin/env python3
"""
Generate all 5 pure-vector publication-grade figures (Fig 1, Fig 2, Fig 4, Fig 6, Fig 7)
aligned strictly with Applied Physics Reviews / Energy & Environmental Science standards:
- Unified low-saturation academic palette:
    Deep Navy #1B365D, Steel Blue #2B6CB0, Slate Teal #2C7A7B,
    Warm Terracotta #C05621, Soft Ochre #B7791F, Charcoal #2D3748,
    Mid Gray #4A5568, Soft Grid #CBD5E0.
- Arial / Helvetica typography, inward major ticks (direction='in'), despined top/right,
  subtle dashed grid (alpha=0.35), zero label-line overlaps.
- ZERO internal database IDs (P001, P204, P245, P251) or draft version labels (v3, v4).
- Fig 1a redesigned as a minimalist monochrome-to-terracotta horizontal lab-to-device pathway.
- Fig 7 redesigned as a genuine 2-panel quantitative summary (Dual-Track Operating Window Map
  + Lab-to-Device Gain-Retention Scorecard).
"""
import json
import math
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.lines import Line2D
from scipy import stats as sp_stats

# Global APR / EES typography & axes styling
mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "stixsans",
    "axes.linewidth": 0.85,
    "axes.edgecolor": "#2D3748",
    "axes.labelcolor": "#1A202C",
    "xtick.color": "#2D3748",
    "ytick.color": "#2D3748",
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "xtick.major.size": 3.6,
    "ytick.major.size": 3.6,
    "axes.labelsize": 8.6,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "legend.fontsize": 7.2,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.05,
})

# Unified restrained low-saturation academic palette
C_NAVY   = "#1B365D"
C_BLUE   = "#2B6CB0"
C_TEAL   = "#2C7A7B"
C_TERRA  = "#C05621"
C_OCHRE  = "#B7791F"
C_CHAR   = "#2D3748"
C_GRAY   = "#4A5568"
C_LGRAY  = "#CBD5E0"
C_BG     = "#F7FAFC"
C_PALE_B = "#EBF4FF"
C_PALE_T = "#E6FFFA"
C_PALE_O = "#FFF5F0"

ROOT = Path("/Users/juleyau/code/综述/review_v4_en")
DATA = ROOT / "data"
OUT  = ROOT / "figures_v4_en"
OUT.mkdir(parents=True, exist_ok=True)

df_bulk  = pd.read_csv(DATA / "v4_bulk_paired_80.csv")
df_g4    = pd.read_csv(DATA / "v4_g4_device_22_coupled.csv")
df_d18   = pd.read_csv(DATA / "v4_lorenz_d1_d8_matrix.csv")
mstats   = json.loads((DATA / "v4_master_stats.json").read_text(encoding="utf-8"))
REMAP    = {int(k): v for k, v in json.loads((DATA / "v4_ref_remap.json").read_text(encoding="utf-8")).items()}


def R(old_num: int) -> int:
    return REMAP[old_num]

BBOX_W = dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.88)
BBOX_FRAME = dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#CBD5E0", linewidth=0.7, alpha=0.94)


def style_ax(ax, grid=True):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(direction="in", which="both")
    if grid:
        ax.grid(True, linestyle="--", linewidth=0.5, color="#CBD5E0", alpha=0.45, zorder=0)


def panel_label(ax, letter, x=-0.12, y=1.07):
    ax.text(x, y, letter, transform=ax.transAxes, fontsize=11.5, fontweight="bold",
            color="#111111", va="top", ha="left")


def save_both(fig, stem):
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"{stem}.{ext}", dpi=300)
    plt.close(fig)
    print(f"Generated {stem}")


# =============================================================================
# FIGURE 1: Minimalist Lab-to-Device Pathway + Evidence Timeline + Publisher Mix
# =============================================================================
def build_fig1():
    fig = plt.figure(figsize=(10.6, 6.2), facecolor="white")

    # --- Panel a: Ultra-clean minimalist horizontal lab-to-device pathway (NO rainbow boxes!) ---
    ax_a = fig.add_axes([0.04, 0.72, 0.93, 0.23])
    ax_a.set_xlim(0, 12.0)
    ax_a.set_ylim(0, 2.35)
    ax_a.axis("off")
    ax_a.text(-0.025, 1.06, "a", transform=ax_a.transAxes, fontsize=11.5, fontweight="bold", color="#111111", va="top")
    ax_a.text(0.0, 2.15, r"Lab-to-Device Translation Pathway: Evaluating Retention from Peak $zT$ to Service-Ready Modules",
              fontsize=9.2, fontweight="bold", color=C_NAVY, va="center")

    stages = [
        ("Lab Peak zT",           r"$zT_{\max} = 1.3\text{–}1.97$",    "Headline lab records (N = 80)", "#1B365D"),
        ("Axis-Matched RT/Peak",  "+23.1% peak vs. +11.8% RT",        "n = 16; RT CI spans 0 (gap p = 0.0092)", "#234E7A"),
        (r"Lorenz-Robust $\kappa_{\mathrm{res}}$", r"4/10 robust ($\geq 15\%$ drop)", r"$f \in [0.70, 1.00]$ (3/10 asym.)", "#2B6CB0"),
        ("Scalable Mechanics",    "85–140 MPa (A-HF / TIFS)",         "Benchmark: SLM 0.2 mm dicing", "#2C7A7B"),
        ("Module Translation",    "85.4% vs. 57.1% coupled",          "Unicouple vs. full-scale (p = 0.0070)", "#9C4A1A"),
        ("Service Reliability",   r"$\rho_c < 10\;\mu\Omega\cdot\mathrm{cm}^2$", "Benchmark: protocol-separated", "#C05621"),
    ]

    # Subtle continuous channel rail behind all 6 stages
    ax_a.add_patch(mpatches.FancyBboxPatch((0.02, 0.14), 11.96, 1.72,
                                           boxstyle="round,pad=0.02,rounding_size=0.08",
                                           facecolor="#FAFBFD", edgecolor="#CBD5E0", linewidth=0.75, zorder=1))

    w_col = 11.96 / 6.0
    for idx, (name, metric, sub, col) in enumerate(stages):
        x0 = 0.02 + idx * w_col
        xc = x0 + w_col * 0.5
        # Top monochrome-to-terracotta accent bar (clean thin editorial rule!)
        ax_a.add_patch(mpatches.Rectangle((x0 + 0.06, 1.72), w_col - 0.12, 0.08,
                                          facecolor=col, edgecolor="none", zorder=3))
        # Subtle vertical hairline separator between stages + minimal chevron arrow
        if idx > 0:
            ax_a.plot([x0, x0], [0.24, 1.66], color="#E2E8F0", lw=0.8, zorder=2)
            ax_a.annotate("", xy=(x0 + 0.09, 1.00), xytext=(x0 - 0.09, 1.00),
                          arrowprops=dict(arrowstyle="-|>,head_length=0.35,head_width=0.22",
                                          color="#94A3B8", lw=0.9), zorder=4)
        # Concise self-explanatory stage title
        ax_a.text(xc, 1.48, name, ha="center", va="center",
                  fontsize=7.6, fontweight="bold", color=col, zorder=4)
        # Primary quantitative metric (bold charcoal)
        ax_a.text(xc, 0.98, metric, ha="center", va="center",
                  fontsize=7.7, fontweight="bold", color="#1A202C", zorder=4)
        # Secondary concise evidence line
        ax_a.text(xc, 0.48, sub, ha="center", va="center",
                  fontsize=6.5, color=C_GRAY, zorder=4)

    # --- Panel b: Chronological Evolution of 80 Verified Bulk Studies by Evidence Tier ---
    ax_b = fig.add_axes([0.075, 0.09, 0.495, 0.54])
    style_ax(ax_b)
    panel_label(ax_b, "b", x=-0.12, y=1.07)

    # Commercial ZM reference band
    ax_b.axhspan(0.95, 1.05, color="#E2E8F0", alpha=0.65, zorder=1)
    ax_b.text(2007.4, 1.00, "Commercial ZM\n($zT \\approx 0.95\\text{–}1.05$)", fontsize=6.6,
              color=C_GRAY, va="center", ha="left", zorder=2)

    df_plot = df_bulk[df_bulk["zT_max_mod"].notna()].copy()
    rng = np.random.default_rng(7)
    df_plot["yr_j"] = df_plot["pub_year"] + rng.uniform(-0.18, 0.18, size=len(df_plot))

    tier_cfg = [
        (3, C_OCHRE, "^", 38, "Tier 3: Axis unreported (n = 30)", 0.80, 3),
        (2, C_TEAL,  "s", 42, "Tier 2: Co-dir. co-varied (n = 14)", 0.88, 4),
        (1, C_BLUE,  "o", 46, "Tier 1: Co-dir. single-factor (n = 32)", 0.94, 5),
        (4, C_TERRA, "X", 50, "Tier 4: Cross-dir. / conflict (n = 4)", 0.95, 6),
    ]
    for tnum, col, mk, sz, lbl, alp, zo in tier_cfg:
        sub = df_plot[df_plot["tier_num"] == tnum]
        ax_b.scatter(sub["yr_j"], sub["zT_max_mod"], s=sz, c=col, marker=mk,
                     alpha=alp, edgecolors="#1A202C" if tnum in (1, 2) else "white",
                     linewidths=0.45, label=lbl, zorder=zo)

    # Clean, non-crowded milestone annotations
    milestones = [
        (f"Poudel 2008 [{R(11)}]\n(BM–HP, 1.40)", 2008.0, 1.40, (2008.5, 1.62), "left"),
        (f"S. I. Kim 2015 [{R(16)}]\n(1.86, axis unspec.)", 2015.0, 1.86, (2013.2, 1.97), "center"),
        (f"Deng 2018 [{R(24)}]\n(co-dir., 1.40)", 2018.0, 1.40, (2015.6, 1.24), "center"),
        (f"C. Li 2020 [{R(22)}]\n(Tier 1, 1.50)", 2020.0, 1.50, (2019.0, 1.72), "center"),
        (f"Zhou 2025 [{R(31)}]\n(SG-RM, 1.97*)", 2025.0, 1.97, (2022.4, 2.02), "center"),
    ]
    for txt, x, y, xyt, ha in milestones:
        ax_b.annotate(txt, xy=(x, y), xytext=xyt, ha=ha, va="center",
                      fontsize=6.7, fontweight="bold" if "Kim" in txt or "Zhou" in txt else "normal",
                      color="#1A202C", bbox=BBOX_W,
                      arrowprops=dict(arrowstyle="->", color=C_GRAY, lw=0.75, shrinkA=1, shrinkB=3),
                      zorder=8)

    ax_b.set_xlim(2007.1, 2026.9)
    ax_b.set_ylim(0.60, 2.15)
    ax_b.set_xlabel("Publication year")
    ax_b.set_ylabel(r"Modified peak figure of merit, $zT_{\max}$")
    ax_b.legend(loc="lower left", frameon=True, facecolor="white", edgecolor="#CBD5E0",
                framealpha=0.94, fontsize=6.7, borderpad=0.35)

    # --- Panel c: Publisher Expansion (ZERO v3/v4 version labels!) ---
    ax_c = fig.add_axes([0.665, 0.09, 0.305, 0.54])
    style_ax(ax_c)
    panel_label(ax_c, "c", x=-0.18, y=1.07)

    p53 = mstats["bulk_cohort"]["publisher_53"]
    p80 = mstats["bulk_cohort"]["publisher_80"]
    cats = ["ACS", "Wiley", "RSC", "Springer", "MDPI", "Elsevier", "AAAS", "Nature Portfolio", "Other"]
    v53, v80 = [], []
    for c in cats:
        if c == "Other":
            v53.append(sum(v for k, v in p53.items() if k not in cats[:-1]))
            v80.append(sum(v for k, v in p80.items() if k not in cats[:-1]))
        else:
            v53.append(p53.get(c, 0))
            v80.append(p80.get(c, 0))

    y = np.arange(len(cats))[::-1]
    h = 0.36
    ax_c.barh(y - h / 2, v53, height=h, color="#CBD5E0", edgecolor="#94A3B8", lw=0.4,
              label="Core curve-digitized cohort (N = 53)", zorder=3)
    ax_c.barh(y + h / 2, v80, height=h, color=C_NAVY, alpha=0.90,
              label="Expanded verified bulk cohort (N = 80)", zorder=3)

    for yi, c53, c80, cname in zip(y, v53, v80, cats):
        ax_c.text(c80 + 0.35, yi + h / 2, str(c80), va="center", ha="left",
                  fontsize=7.0, fontweight="bold", color=C_NAVY)
        if cname in ("Wiley", "Elsevier"):
            ax_c.text(c80 + 2.3, yi + h / 2, f"({c53}→{c80})", va="center", ha="left",
                      fontsize=6.7, fontweight="bold", color=C_TERRA)

    ax_c.set_yticks(y)
    ax_c.set_yticklabels(cats, fontsize=7.6)
    ax_c.set_xlim(0, 22.5)
    ax_c.set_xlabel("Verified bulk paired studies (count)")
    ax_c.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#CBD5E0",
                framealpha=0.95, fontsize=6.6)

    save_both(fig, "Fig1_Lab_to_Device_Pathway_and_Evolution_v4")


# =============================================================================
# FIGURE 2: Electrical Transport Plane & Measurement Fidelity (Zero Collisions)
# =============================================================================
def build_fig2():
    fig, axes = plt.subplots(2, 2, figsize=(10.6, 8.2), facecolor="white")
    fig.subplots_adjust(left=0.08, right=0.96, top=0.95, bottom=0.08, wspace=0.28, hspace=0.30)

    # Strictly RT-compliant (295-305 K) ambient-pressure bulk studies (Tiers 1-3, n = 41)
    rt_amb = df_bulk[
        (df_bulk["cohort_origin"] == "v3_cell_digitized_53")
        & (df_bulk["is_ambient_bulk"] == True)
        & (df_bulk["rt_window_compliant"] == True)
        & (df_bulk["tier_num"] < 4)
        & df_bulk["S_mod"].notna()
        & df_bulk["sigma_mod"].notna()
    ].copy()

    # --- Panel a: S_RT vs sigma_RT with cleanly separated PF & mu_W isolines ---
    ax = axes[0, 0]
    style_ax(ax)
    panel_label(ax, "a", x=-0.15, y=1.07)

    sig_grid = np.linspace(220, 2150, 240)
    # PF isolines (terracotta dotted) -> labels cleanly right-aligned near right edge!
    for pf, x_lbl in [(3.0, 2060), (4.5, 2060), (6.0, 2060)]:
        S_pf = np.sqrt((pf * 1e-3) / (sig_grid * 100.0)) * 1e6
        mask = (S_pf >= 122) & (S_pf <= 284)
        ax.plot(sig_grid[mask], S_pf[mask], ":", color=C_TERRA, lw=0.9, alpha=0.72, zorder=1)
        y_r = np.sqrt((pf * 1e-3) / (x_lbl * 100.0)) * 1e6
        ax.text(x_lbl, y_r + 2.5, f"PF = {pf:.1f}", fontsize=6.5, color=C_TERRA,
                ha="right", va="bottom", bbox=BBOX_W, zorder=2)

    # Weighted mobility isolines (slate dashed) -> labels placed cleanly in UPPER-MID segment!
    def calc_muW(S_uV, sig_Scm, T=300.0):
        kB_e = 86.1733
        s_red = abs(S_uV) / kB_e
        e1 = math.exp(s_red - 2.0) / (1.0 + math.exp(-5.0 * (s_red - 1.0)))
        e2 = (3.0 / (math.pi ** 2) * s_red) / (1.0 + math.exp(5.0 * (s_red - 1.0)))
        return 331.0 * (sig_Scm / 1000.0) * ((T / 300.0) ** (-1.5)) * (e1 + e2)

    S_grid = np.linspace(125, 282, 240)
    mu_label_S = {250: 234, 400: 270, 550: 256, 700: 242}
    for mu_val, s_t in mu_label_S.items():
        sig_mu = []
        for sv in S_grid:
            f_val = calc_muW(sv, 1000.0, 300.0)
            sig_mu.append(1000.0 * mu_val / f_val)
        sig_mu = np.array(sig_mu)
        mask = (sig_mu >= 220) & (sig_mu <= 2120)
        ax.plot(sig_mu[mask], S_grid[mask], "--", color="#64748B", lw=0.8, alpha=0.65, zorder=1)
        f_t = calc_muW(s_t, 1000.0, 300.0)
        x_t = 1000.0 * mu_val / f_t
        if 250 <= x_t <= 1850:
            ax.text(x_t + 18, s_t, rf"$\mu_{{\mathrm{{W}}}}$={mu_val}", fontsize=6.4, color="#475569",
                    ha="left", va="center", bbox=BBOX_W, zorder=2)

    # Stratify scatter by axis fidelity
    g_perp = rt_amb[rt_amb["is_codirectional"] & (rt_amb["mod_elec_dir"] == "perp_press")]
    g_par  = rt_amb[rt_amb["is_codirectional"] & (rt_amb["mod_elec_dir"] != "perp_press")]
    g_uns  = rt_amb[~rt_amb["is_codirectional"]]

    ax.scatter(g_perp["sigma_mod"], g_perp["S_mod"], s=44, c=C_NAVY, marker="o",
               edgecolors="white", lw=0.55, label=f"Co-dir. $\\perp$ press (n = {len(g_perp)})", zorder=4)
    ax.scatter(g_par["sigma_mod"], g_par["S_mod"], s=44, c=C_TEAL, marker="s",
               edgecolors="white", lw=0.55, label=f"Co-dir. $\\parallel$ / iso (n = {len(g_par)})", zorder=4)
    ax.scatter(g_uns["sigma_mod"], g_uns["S_mod"], s=42, c=C_OCHRE, marker="^",
               edgecolors="#1A202C", lw=0.4, label=f"Axis unreported (n = {len(g_uns)})", zorder=3)

    ax.text(0.03, 0.04, f"RT-compliant ambient bulk (n = 41)\n295–305 K (excl. thick film [{R(55)}] & 1.8 GPa [{R(74)}])",
            transform=ax.transAxes, fontsize=6.5, color=C_CHAR, bbox=BBOX_FRAME, va="bottom")
    ax.set_xlim(180, 2180)
    ax.set_ylim(120, 286)
    ax.set_xlabel(r"Room-temperature electrical conductivity, $\sigma_{\mathrm{RT}}$ (S cm$^{-1}$)")
    ax.set_ylabel(r"Room-temperature Seebeck coefficient, $S_{\mathrm{RT}}$ ($\mu$V K$^{-1}$)")
    ax.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="#CBD5E0", fontsize=6.7)

    # --- Panel b: S_RT vs T_max with restrained YlGnBu colorbar & crisp dark borders ---
    ax = axes[0, 1]
    style_ax(ax)
    panel_label(ax, "b", x=-0.15, y=1.07)

    # Soft target-regime envelopes
    ax.add_patch(mpatches.Rectangle((155, 355), 53, 118, facecolor=C_PALE_O, edgecolor=C_TERRA,
                                    lw=0.6, ls="--", alpha=0.65, zorder=1))
    ax.text(181.5, 464, "Mid-T power gen.\n(360–475 K)", ha="center", va="top",
            fontsize=6.9, fontweight="bold", color=C_TERRA, zorder=2)
    ax.add_patch(mpatches.Rectangle((212, 295), 48, 60, facecolor=C_PALE_B, edgecolor=C_BLUE,
                                    lw=0.6, ls="--", alpha=0.65, zorder=1))
    ax.text(236, 301, "Near-RT cooling\n(295–340 K)", ha="center", va="bottom",
            fontsize=6.9, fontweight="bold", color=C_NAVY, zorder=2)

    # Regression trendline
    m_slope, b_int = np.polyfit(rt_amb["S_mod"], rt_amb["T_max_mod"], 1)
    xs_line = np.linspace(132, 266, 60)
    ax.plot(xs_line, m_slope * xs_line + b_int, "--", color=C_GRAY, lw=1.1, zorder=2)

    sc = ax.scatter(rt_amb["S_mod"], rt_amb["T_max_mod"], c=rt_amb["zT_max_mod"],
                    cmap="YlGnBu", vmin=0.80, vmax=1.65, s=50,
                    edgecolors="#2D3748", linewidths=0.6, zorder=4)
    cb = fig.colorbar(sc, ax=ax, pad=0.02, fraction=0.046)
    cb.set_label(r"Modified $zT_{\max}$", fontsize=8.0)
    cb.ax.tick_params(labelsize=7.3, direction="in")

    s_stat = mstats["G1_measurement_fidelity"]["S_vs_Tmax_screen41"]
    ax.text(0.97, 0.96, r"Spearman $\rho = -0.635$" + "\n" + r"$p = 8.32 \times 10^{-6}$ (n = 41)",
            transform=ax.transAxes, ha="right", va="top", fontsize=6.9, fontweight="bold",
            color=C_NAVY, bbox=BBOX_FRAME, zorder=5)

    ax.set_xlim(130, 272)
    ax.set_ylim(290, 485)
    ax.set_xlabel(r"Room-temperature Seebeck coefficient, $S_{\mathrm{RT}}$ ($\mu$V K$^{-1}$)")
    ax.set_ylabel(r"Peak-efficiency temperature, $T_{\max}$ (K)")

    # --- Panel c: Same-Cohort Own-Peak vs Matched-RT Gains (ZERO internal IDs!) ---
    ax = axes[1, 0]
    style_ax(ax)
    panel_label(ax, "c", x=-0.15, y=1.07)

    c1 = mstats["G1_measurement_fidelity"]["same_cohort_16"]
    c2 = mstats["G1_measurement_fidelity"]["omit_P245_15"]
    c3 = mstats["G1_measurement_fidelity"]["omit_left3_13"]
    cohorts = [c1, c2, c3]
    xlabels = [
        "Primary Tier 1\n(n = 16)",
        f"Excl. high-T\nnanotwin [{R(57)}] (n = 15)",
        "Excl. 3 left-edge\n300 K ctrls (n = 13)",
    ]

    x = np.arange(3)
    w = 0.34
    pk_vals = [c["peak_gain_pct"] for c in cohorts]
    rt_vals = [c["rt_gain_pct"] for c in cohorts]
    pk_err = [[c["peak_gain_pct"] - c["peak_ci95_pct"][0] for c in cohorts],
              [c["peak_ci95_pct"][1] - c["peak_gain_pct"] for c in cohorts]]
    rt_err = [[c["rt_gain_pct"] - c["rt_ci95_pct"][0] for c in cohorts],
              [c["rt_ci95_pct"][1] - c["rt_gain_pct"] for c in cohorts]]

    ax.axhline(0, color=C_CHAR, lw=0.85, zorder=2)
    ax.bar(x - w / 2, pk_vals, w, yerr=pk_err, color=C_TERRA, alpha=0.88,
           capsize=3.2, error_kw=dict(lw=0.95, ecolor=C_CHAR), label="Own-peak gain", zorder=3)
    ax.bar(x + w / 2, rt_vals, w, yerr=rt_err, color=C_NAVY, alpha=0.88,
           capsize=3.2, error_kw=dict(lw=0.95, ecolor=C_CHAR), label="Matched-RT gain (295–305 K)", zorder=3)

    for i, c in enumerate(cohorts):
        ax.text(i - w / 2, c["peak_ci95_pct"][1] + 1.8, f"+{c['peak_gain_pct']:.1f}%",
                ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=C_TERRA)
        ax.text(i + w / 2, c["rt_ci95_pct"][1] + 1.8, f"+{c['rt_gain_pct']:.1f}%",
                ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=C_NAVY)
        ax.text(i, -16.5, f"$\\Delta$ratio = +{c['ratio_gain_pct']:.1f}%\n$p$ = {c['paired_wilcoxon_p']:.4f}",
                ha="center", va="center", fontsize=6.5, color=C_CHAR,
                bbox=dict(boxstyle="round,pad=0.22", facecolor="#F8FAFC", edgecolor="#CBD5E0", lw=0.6))

    ax.text(0.025, 0.96, "Same baseline ($zT_{\\mathrm{RT,ctrl}} \\geq 1.0$, n = 9):\n>20% gain: 4/9 peak vs. 1/9 matched RT",
            transform=ax.transAxes, ha="left", va="top", fontsize=6.5, color=C_NAVY, bbox=BBOX_FRAME)
    ax.set_xticks(x)
    ax.set_xticklabels(xlabels, fontsize=7.2)
    ax.set_ylim(-23, 52)
    ax.set_ylabel(r"Paired geometric-mean $zT$ gain (%)")
    ax.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="#CBD5E0", fontsize=6.7)

    # --- Panel d: Peak-minus-RT Gap vs Peak-Temperature Shift with clean leader arrows ---
    ax = axes[1, 1]
    style_ax(ax)
    panel_label(ax, "d", x=-0.15, y=1.07)

    t1 = df_bulk[
        (df_bulk["cohort_origin"] == "v3_cell_digitized_53")
        & (df_bulk["tier_num"] == 1)
        & (df_bulk["is_ambient_bulk"] == True)
        & (df_bulk["rt_window_compliant"] == True)
        & df_bulk["zT_RT_ctrl"].notna() & df_bulk["zT_RT_mod"].notna()
        & df_bulk["zT_max_ctrl"].notna() & df_bulk["zT_max_mod"].notna()
    ].copy()
    t1["gap_pp"] = 100.0 * ((t1["zT_max_mod"] / t1["zT_max_ctrl"]) - (t1["zT_RT_mod"] / t1["zT_RT_ctrl"]))
    t1["dT_max"] = t1["T_max_mod"] - t1["T_max_ctrl"]

    left_edge_ids = {248.0, 250.0, 278.0}
    m_le = t1["paper_id"].isin(left_edge_ids)
    ax.axhline(0, color="#94A3B8", lw=0.8, ls="--", zorder=1)
    ax.axvline(0, color="#94A3B8", lw=0.8, ls="--", zorder=1)

    ax.scatter(t1[~m_le]["dT_max"], t1[~m_le]["gap_pp"], s=46, c=C_BLUE, marker="o",
               edgecolors="#1A202C", lw=0.45, label="Interior baseline peak (n = 13)", zorder=4)
    ax.scatter(t1[m_le]["dT_max"], t1[m_le]["gap_pp"], s=58, c=C_TERRA, marker="D",
               edgecolors="white", lw=0.6, label="Left-edge 300 K baseline (n = 3)", zorder=5)

    # Clean non-overlapping annotations WITH crisp leader arrows (C. Li 2020 lifted off y=0!)
    ann_d = [
        (1.0,   f"C. Li 2020 [{R(22)}]",  (14, -7.8)),
        (205.0, f"Tan 2024 [{R(84)}]",    (62, 11.2)),
        (250.0, f"Tong 2022 [{R(88)}]",   (94, 21.0)),
        (278.0, f"Shi 2021 [{R(64)}]",    (43, 35.5)),
        (248.0, f"Lee 2022 [{R(62)}]",    (96, 40.5)),
    ]
    for pid, lbl, xyt in ann_d:
        sub = t1[t1["paper_id"] == pid]
        if len(sub):
            r = sub.iloc[0]
            ax.annotate(lbl, xy=(r["dT_max"], r["gap_pp"]), xytext=xyt,
                        fontsize=6.7, color="#1A202C", bbox=BBOX_W,
                        arrowprops=dict(arrowstyle="->", color=C_GRAY, lw=0.75, shrinkA=1, shrinkB=3),
                        zorder=7)

    ax.text(0.03, 0.96,
            r"Spearman $\rho = 0.872$" + "\n" + r"$p = 1.09 \times 10^{-5}$" + "\n"
            f"12/16 gain more at peak\nBCa 95% CI: +{c1['ratio_ci95_pct'][0]:.1f}% to +{c1['ratio_ci95_pct'][1]:.1f}%",
            transform=ax.transAxes, ha="left", va="top", fontsize=6.6, fontweight="bold",
            color=C_NAVY, bbox=BBOX_FRAME, zorder=6)

    ax.set_xlim(-18, 142)
    ax.set_ylim(-15, 48)
    ax.set_xlabel(r"Peak-temperature shift, $\Delta T_{\max} = T_{\max,\mathrm{mod}} - T_{\max,\mathrm{ctrl}}$ (K)")
    ax.set_ylabel(r"Peak minus RT gain gap, $100 \times (R_{\mathrm{peak}} - R_{\mathrm{RT}})$ (pp)")
    ax.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#CBD5E0", fontsize=6.7)

    save_both(fig, "Fig2_Transport_Plane_and_Measurement_Fidelity_v4")


# =============================================================================
# FIGURE 4: Decoupling Plane & Inelastic Lorenz Sensitivity (YlGnBu, Clean)
# =============================================================================
def build_fig4():
    fig, axes = plt.subplots(2, 2, figsize=(10.6, 8.2), facecolor="white")
    fig.subplots_adjust(left=0.08, right=0.96, top=0.95, bottom=0.08, wspace=0.27, hspace=0.30)

    # Strictly 295-305 K co-directional studies in cell-digitized core (n = 24)
    c24 = df_bulk[
        (df_bulk["cohort_origin"] == "v3_cell_digitized_53")
        & (df_bulk["is_ambient_bulk"] == True)
        & (df_bulk["rt_window_compliant"] == True)
        & (df_bulk["is_codirectional"] == True)
        & df_bulk["mu_W_ctrl"].notna() & df_bulk["mu_W_mod"].notna()
        & df_bulk["kt_ctrl"].notna() & df_bulk["kt_mod"].notna()
    ].copy()
    c24["ke_ctrl"] = c24["L_spb_ctrl_1e8"] * 1e-8 * (c24["sigma_ctrl"] * 100.0) * c24["T_RT_ctrl"]
    c24["ke_mod"]  = c24["L_spb_mod_1e8"]  * 1e-8 * (c24["sigma_mod"]  * 100.0) * c24["T_RT_mod"]
    c24["kres_ctrl"] = c24["kt_ctrl"] - c24["ke_ctrl"]
    c24["kres_mod"]  = c24["kt_mod"]  - c24["ke_mod"]
    c24["dmuW_pct"]  = 100.0 * (c24["mu_W_mod"] / c24["mu_W_ctrl"] - 1.0)
    c24["dkres_pct"] = 100.0 * (c24["kres_mod"] / c24["kres_ctrl"] - 1.0)
    c24["ratio_mod"] = c24["mu_W_mod"] / c24["kres_mod"]

    # --- Panel a: Decoupling Plane with restrained YlGnBu colorbar & crisp edges ---
    ax = axes[0, 0]
    style_ax(ax)
    panel_label(ax, "a", x=-0.15, y=1.07)

    ax.axvspan(-65, 0, ymin=45.0 / 95.0, ymax=1.0, facecolor=C_PALE_T, alpha=0.45, zorder=0)
    ax.axhline(0, color=C_CHAR, lw=0.8, ls="--", zorder=1)
    ax.axvline(0, color=C_CHAR, lw=0.8, ls="--", zorder=1)

    sc = ax.scatter(c24["dkres_pct"], c24["dmuW_pct"], c=c24["ratio_mod"],
                    cmap="YlGnBu", vmin=450, vmax=1200, s=56,
                    edgecolors="#1A202C", linewidths=0.65, zorder=4)
    cb = fig.colorbar(sc, ax=ax, pad=0.02, fraction=0.046)
    cb.set_label(r"Modified $\mu_{\mathrm{W}} / \kappa_{\mathrm{res}}$", fontsize=8.0)
    cb.ax.tick_params(labelsize=7.3, direction="in")

    ann_4a = [
        (214.0, f"W. Zhao 2024 [{R(26)}]",    (-16, 33.5), "center"),
        (1.0,   f"C. Li 2020 [{R(22)}]",      (-32, 23.0), "right"),
        (51.0,  f"Shin 2018 [{R(68)}]",       (-44, 15.0), "right"),
        (129.0, f"Park 2026 [{R(92)}]",       (-44, -15.0), "center"),
        (248.0, f"Lee 2022 [{R(62)}] (Q-IV)", (-20, -21.5), "center"),
        (245.0, f"H. Qin 2022 [{R(57)}] (Q-III)", (11, -24.5), "center"),
    ]
    for pid, lbl, xyt, ha in ann_4a:
        sub = c24[c24["paper_id"] == pid]
        if len(sub):
            r = sub.iloc[0]
            ax.annotate(lbl, xy=(r["dkres_pct"], r["dmuW_pct"]), xytext=xyt, ha=ha, va="center",
                        fontsize=6.5, color="#1A202C", bbox=BBOX_W,
                        arrowprops=dict(arrowstyle="->", color=C_GRAY, lw=0.7, shrinkA=1, shrinkB=3),
                        zorder=6)

    ax.text(-62, 46, "Q-I: Concurrent gain\n13/24 RT co-dir. (4/24 > 900)",
            fontsize=6.7, fontweight="bold", color=C_TEAL, va="top",
            bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor=C_TEAL, lw=0.75))
    ax.text(-62, -41, r"Q-IV: $\kappa_{\mathrm{res}}\downarrow$, $\mu_{\mathrm{W}}\downarrow$", fontsize=6.7, color=C_GRAY)
    ax.text(6, -41, r"Q-III: $\kappa_{\mathrm{res}}\uparrow$, $\mu_{\mathrm{W}}\downarrow$", fontsize=6.7, color=C_GRAY)
    ax.text(6, 42, r"Q-II: $\kappa_{\mathrm{res}}\uparrow$, $\mu_{\mathrm{W}}\uparrow$", fontsize=6.7, color=C_GRAY)

    ax.set_xlim(-65, 34)
    ax.set_ylim(-45, 50)
    ax.set_xlabel(r"SPB residual thermal conductivity change, $\Delta\kappa_{\mathrm{res}}$ (%)")
    ax.set_ylabel(r"Weighted mobility change, $\Delta\mu_{\mathrm{W}}$ (%)")

    # --- Panel b: D7 Common Inelastic Lorenz Scaling Trajectories ---
    ax = axes[0, 1]
    style_ax(ax)
    panel_label(ax, "b", x=-0.15, y=1.07)

    d7 = c24[(c24["tier_num"] == 1) & (c24["dkres_pct"] <= -15.0)].copy()
    f_vals = np.linspace(0.70, 1.00, 31)
    ax.axhline(-15.0, color=C_TERRA, lw=1.15, ls="--", zorder=2)
    ax.axhspan(-15.0, 0.0, facecolor=C_PALE_O, alpha=0.55, zorder=1)
    ax.text(0.706, -13.5, "−15% retention threshold", fontsize=7.0, fontweight="bold", color=C_TERRA)

    lbl_map = {1.0: f"C. Li 2020 [{R(22)}]", 214.0: f"W. Zhao 2024 [{R(26)}]",
               51.0: f"Shin 2018 [{R(68)}]", 129.0: f"Park 2026 [{R(92)}]"}
    robust_cnt = 0
    for _, r in d7.iterrows():
        drops = [100.0 * ((r["kt_mod"] - f * r["ke_mod"]) / (r["kt_ctrl"] - f * r["ke_ctrl"]) - 1.0) for f in f_vals]
        is_rob = all(d <= -15.0 for d in drops)
        if is_rob:
            robust_cnt += 1
        col = C_NAVY if is_rob else C_OCHRE
        lw  = 1.75 if is_rob else 1.1
        alp = 0.92 if is_rob else 0.72
        ax.plot(f_vals, drops, color=col, lw=lw, alpha=alp, zorder=4 if is_rob else 3)
        if is_rob:
            pid = r["paper_id"]
            y_off = 1.6 if pid == 1.0 else (-1.6 if pid == 214.0 else 0.0)
            ax.text(0.692, drops[0] + y_off, lbl_map[pid], ha="right", va="center",
                    fontsize=6.4, fontweight="bold", color=C_NAVY)

    ax.set_xlim(0.575, 1.015)
    ax.set_ylim(-51, -2)
    ax.set_xlabel(r"Common inelastic Lorenz scaling factor, $f = L / L_{\mathrm{SPB}}$")
    ax.set_ylabel(r"Residual thermal conductivity change, $\Delta\kappa_{\mathrm{res}}$ (%)")
    handles = [
        Line2D([0], [0], color=C_NAVY, lw=1.8, label=f"Robust ≤ −15% across [0.70, 1.00] ({robust_cnt}/10)"),
        Line2D([0], [0], color=C_OCHRE, lw=1.2, label=f"Model-sensitive: −7.7% to −13.1% at f = 0.70 ({10-robust_cnt}/10)"),
    ]
    ax.legend(handles=handles, loc="lower right", frameon=True, facecolor="white", edgecolor="#CBD5E0", fontsize=6.6)

    # --- Panel c: Clean 2D Asymmetric Heatmap (NO per-cell orange grid clutter!) ---
    ax = axes[1, 0]
    panel_label(ax, "c", x=-0.15, y=1.07)

    grid_f = np.round(np.arange(0.70, 1.001, 0.05), 2)
    mat = np.zeros((len(grid_f), len(grid_f)), dtype=int)
    for j_m, fm in enumerate(grid_f):
        for i_c, fc in enumerate(grid_f):
            cnt = 0
            for _, r in d7.iterrows():
                kc = r["kt_ctrl"] - fc * r["ke_ctrl"]
                km = r["kt_mod"]  - fm * r["ke_mod"]
                if kc > 0 and 100.0 * (km / kc - 1.0) <= -15.0:
                    cnt += 1
            mat[j_m, i_c] = cnt

    ax.imshow(mat, origin="lower", cmap="YlGnBu", vmin=0, vmax=10.5, aspect="auto", zorder=1)
    # Clean crisp white cell seams
    for k in np.arange(-0.5, len(grid_f), 1.0):
        ax.axhline(k, color="white", lw=0.85, zorder=2)
        ax.axvline(k, color="white", lw=0.85, zorder=2)

    for j_m in range(len(grid_f)):
        for i_c in range(len(grid_f)):
            val = mat[j_m, i_c]
            tc = "white" if val >= 6 else "#1A202C"
            ax.text(i_c, j_m, str(val), ha="center", va="center",
                    fontsize=7.6, fontweight="bold", color=tc, zorder=3)

    # ONLY 3 clean analytical lines: solid diagonal (f_mod = f_ctrl) + 2 dashed |Δf| = 0.15 rails!
    ax.plot([-0.5, 6.5], [-0.5, 6.5], "-", color="#1A202C", lw=1.1, alpha=0.75, zorder=4)
    ax.plot([-0.5, 3.5], [2.5, 6.5], "--", color=C_TERRA, lw=1.25, zorder=4)
    ax.plot([2.5, 6.5], [-0.5, 3.5], "--", color=C_TERRA, lw=1.25, zorder=4)

    # Highlight the (1.00, 0.85) boundary cell cleanly with a single subtle terracotta ring
    ax.scatter([6], [3], s=210, facecolors="none", edgecolors=C_TERRA, linewidths=1.5, zorder=5)
    ax.annotate(f"C. Li 2020 [{R(22)}]: −14.4%\n(3/10 full band vs. 4/10 directed)",
                xy=(5.82, 2.82), xytext=(3.05, 0.85), ha="center", va="center",
                fontsize=6.4, fontweight="bold", color=C_TERRA,
                bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor=C_TERRA, lw=0.8, alpha=0.96),
                arrowprops=dict(arrowstyle="->", color=C_TERRA, lw=1.0), zorder=6)

    ax.set_xticks(range(len(grid_f)))
    ax.set_xticklabels([f"{v:.2f}" for v in grid_f], fontsize=7.3)
    ax.set_yticks(range(len(grid_f)))
    ax.set_yticklabels([f"{v:.2f}" for v in grid_f], fontsize=7.3)
    ax.set_xlim(-0.5, 6.5)
    ax.set_ylim(-0.5, 6.5)
    ax.set_xlabel(r"Control Lorenz scaling, $f_{\mathrm{ctrl}} = L_{\mathrm{ctrl}} / L_{\mathrm{SPB}}$")
    ax.set_ylabel(r"Modified Lorenz scaling, $f_{\mathrm{mod}} = L_{\mathrm{mod}} / L_{\mathrm{SPB}}$")
    ax.set_title(r"D7 pass count / 10 (solid: $f_{\mathrm{mod}}=f_{\mathrm{ctrl}}$; dashed: $|\Delta f|=0.15$)",
                 fontsize=7.6, fontweight="bold", color=C_NAVY, pad=6)

    # --- Panel d: Retention Across Key Denominators (Unified Low-Saturation Palette) ---
    ax = axes[1, 1]
    style_ax(ax)
    panel_label(ax, "d", x=-0.15, y=1.07)

    sub_d = df_d18[df_d18["denom"].isin(["D1", "D4", "D7", "D8"])].reset_index(drop=True)
    xd = np.arange(len(sub_d))
    wd = 0.19
    cols_d = [
        ("pass_common",         "Common scaling ($f_c = f_m$)", C_NAVY),
        ("pass_full_asym_band", r"Full asym. band ($|\Delta f| \leq 0.15$)", C_TEAL),
        ("pass_mc_scenF",       r"Monte Carlo Scen. F ($P \geq 0.80$)", C_OCHRE),
        ("pass_joint",          "Joint (common + directed + F)", C_BLUE),
    ]
    for k, (col_name, lbl, color) in enumerate(cols_d):
        pcts = 100.0 * sub_d[col_name] / sub_d["N"]
        pos = xd + (k - 1.5) * wd
        ax.bar(pos, pcts, wd, color=color, alpha=0.88, label=lbl, zorder=3)
        for p, v_cnt, n_tot, pct in zip(pos, sub_d[col_name], sub_d["N"], pcts):
            ax.text(p, pct + 1.8, f"{int(v_cnt)}/{int(n_tot)}", ha="center", va="bottom",
                    fontsize=6.0, rotation=90, color=C_CHAR)

    ax.set_xticks(xd)
    ax.set_xticklabels([f"{r['denom']}\n(N = {int(r['N'])})" for _, r in sub_d.iterrows()], fontsize=7.5)
    ax.set_ylim(0, 124)
    ax.set_ylabel(r"Studies retaining $\geq 15\%$ $\kappa_{\mathrm{res}}$ drop (%)")
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#CBD5E0", fontsize=6.4)

    save_both(fig, "Fig4_Decoupling_and_Lorenz_Sensitivity_v4")


# =============================================================================
# FIGURE 6: Coupled Module Efficiency Translation & Service Reliability
# =============================================================================
def build_fig6():
    fig, axes = plt.subplots(2, 2, figsize=(10.6, 8.2), facecolor="white")
    fig.subplots_adjust(left=0.08, right=0.96, top=0.95, bottom=0.08, wspace=0.27, hspace=0.30)

    # Strictly separate 4 architecture groups (Single-leg vs p-n Unicouple vs Compact vs Full-scale)
    df_g = df_g4.copy()
    def grp4(r):
        if r["n_pairs"] == 0.5:
            return "Single-leg (0.5 pair)"
        if r["n_pairs"] == 1.0:
            return "p–n Unicouple (1 pair)"
        if r["n_pairs"] <= 8.0:
            return "Compact module (2–8 pairs)"
        return "Full-scale module (17–127 pairs)"
    df_g["grp4"] = df_g.apply(grp4, axis=1)

    g4_styles = [
        ("Single-leg (0.5 pair)",            C_BLUE,  "D", "Single-leg (0.5 pair, n = 2)"),
        ("p–n Unicouple (1 pair)",           C_NAVY,  "o", "p–n Unicouple (1 pair, n = 3)"),
        ("Compact module (2–8 pairs)",       C_TEAL,  "s", "Compact module (2–8 pairs, n = 7)"),
        ("Full-scale module (17–127 pairs)", C_TERRA, "^", "Full-scale module (17–127 pairs, n = 10)"),
    ]

    # --- Panel a: Measured eta vs dT with ZT_couple contours ---
    ax = axes[0, 0]
    style_ax(ax)
    panel_label(ax, "a", x=-0.15, y=1.07)

    dT_g = np.linspace(50, 268, 100)
    T_c_ref = 300.0
    for zbar, ls, col_l in [(0.7, ":", "#94A3B8"), (1.0, "--", "#64748B"), (1.2, "-.", C_BLUE), (1.5, "-", C_NAVY)]:
        M = math.sqrt(1.0 + zbar)
        T_h_g = T_c_ref + dT_g
        eta_g = 100.0 * (dT_g / T_h_g) * ((M - 1.0) / (M + T_c_ref / T_h_g))
        ax.plot(dT_g, eta_g, ls=ls, color=col_l, lw=1.0, alpha=0.82, zorder=2)
        if zbar < 1.4:
            ax.text(270, eta_g[-1], rf"$ZT_{{\mathrm{{c}}}}$={zbar:.1f}", va="center", ha="left",
                    fontsize=6.5, color=col_l, fontweight="bold")
        else:
            idx_15 = int(np.argmin(np.abs(eta_g - 11.4)))
            ax.text(dT_g[idx_15] + 4, 11.45, rf"$ZT_{{\mathrm{{c}}}}$=1.5", va="bottom", ha="left",
                    fontsize=6.5, color=col_l, fontweight="bold")

    for gkey, col, mk, lbl in g4_styles:
        sub = df_g[df_g["grp4"] == gkey]
        ax.scatter(sub["dT"], sub["eta_meas"], s=50, color=col, marker=mk,
                   edgecolors="white", lw=0.55, label=lbl, zorder=4)

    hi = [
        ("D05", f"Nozariasbmarz 2020 [{R(52)}]\n(Unicouple, 8.0%)", (266, 8.75), "center"),
        ("D06", f"Jin 2024 [{R(25)}]\n(2-pair, 7.3%)", (273, 6.10), "center"),
        ("D21", f"Zhou 2025 [{R(31)}]\n(127-pair, 6.4%)", (142, 6.85), "center"),
        ("D14", f"Thoravat 2026 [{R(126)}]\n(31-pair, 3.4%)", (168, 2.75), "center"),
    ]
    for did, txt, xyt, ha in hi:
        r = df_g[df_g["id"] == did].iloc[0]
        ax.annotate(txt, xy=(r["dT"], r["eta_meas"]), xytext=xyt, ha=ha, va="center",
                    fontsize=6.3, color="#1A202C", bbox=BBOX_W,
                    arrowprops=dict(arrowstyle="->", color=C_GRAY, lw=0.75, shrinkA=1, shrinkB=3),
                    zorder=6)

    ax.text(0.97, 0.04, r"Curves: constant-property" + "\n" + r"$M = \sqrt{1+ZT_{\mathrm{couple}}}$, $T_{\mathrm{c}} = 300\;\mathrm{K}$",
            transform=ax.transAxes, ha="right", va="bottom", fontsize=6.2, color=C_GRAY, bbox=BBOX_FRAME)
    ax.set_xlim(110, 306)
    ax.set_ylim(2.0, 12.2)
    ax.set_xlabel(r"Operating temperature difference, $\Delta T = T_{\mathrm{h}} - T_{\mathrm{c}}$ (K)")
    ax.set_ylabel(r"Measured single-stage efficiency, $\eta_{\mathrm{meas}}$ (%)")
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#CBD5E0", fontsize=6.2)

    # --- Panel b: Measured vs COUPLED Theoretical Efficiency + Horizontal Sensitivity Bars ---
    ax = axes[0, 1]
    style_ax(ax)
    panel_label(ax, "b", x=-0.15, y=1.07)

    xr = np.linspace(5.0, 10.9, 50)
    for frac, ls, col_r, (xl, yl) in [
        (1.00, "-",  "#CBD5E0", (8.7, 8.92)),
        (0.85, "--", C_NAVY,    (10.35, 8.92)),
        (0.70, ":",  C_TEAL,    (10.95, 7.62)),
        (0.55, "-.", C_TERRA,   (10.95, 6.00)),
    ]:
        ax.plot(xr, frac * xr, ls=ls, color=col_r, lw=0.95, alpha=0.85, zorder=1)
        ax.text(xl, yl, f"{int(frac*100)}%", fontsize=6.5, color=col_r, fontweight="bold",
                ha="left" if xl > 10.6 else "center")

    for gkey, col, mk, _ in g4_styles:
        sub = df_g[df_g["grp4"] == gkey]
        xerr_lo = sub["eta_theo_couple_mid"] - sub["eta_theo_couple_lo"]
        xerr_hi = sub["eta_theo_couple_hi"] - sub["eta_theo_couple_mid"]
        ax.errorbar(sub["eta_theo_couple_mid"], sub["eta_meas"], xerr=[xerr_lo, xerr_hi],
                    fmt="none", ecolor=col, elinewidth=0.9, capsize=2.0, alpha=0.65, zorder=3)
        ax.scatter(sub["eta_theo_couple_mid"], sub["eta_meas"], s=48, color=col, marker=mk,
                   edgecolors="white", lw=0.55, zorder=4)

    pairs_arrow = [
        ("D22", "D21", "Zhou (+5.0 pp)",  (7.55, 5.95), C_TEAL),
        ("D16", "D15", "Zheng (+8.6 pp)", (7.38, 4.92), C_TEAL),
        ("D18", "D17", "Deng (+5.1 pp)",  (9.35, 4.05), C_TEAL),
        ("D20", "D19", "",                (0, 0),       C_TERRA),
    ]
    for cid, mid, lbl, pos, acol in pairs_arrow:
        rc = df_g[df_g["id"] == cid].iloc[0]
        rm = df_g[df_g["id"] == mid].iloc[0]
        ax.annotate("", xy=(rm["eta_theo_couple_mid"], rm["eta_meas"]),
                    xytext=(rc["eta_theo_couple_mid"], rc["eta_meas"]),
                    arrowprops=dict(arrowstyle="->", color=acol, lw=1.3, shrinkA=3, shrinkB=4), zorder=5)
        if lbl:
            ax.text(pos[0], pos[1], lbl, fontsize=6.3, fontweight="bold", color=acol,
                    ha="center", va="center", bbox=BBOX_W, zorder=6)

    ax.text(0.03, 0.96,
            "Arrows: same-paper ZM→Mod upgrades\n(3/4 gain +5.0–8.6 pp coupled retention!)\nHoriz. bars: $zT_{\\mathrm{avg,n}} \\in [0.70, 0.90]$",
            transform=ax.transAxes, ha="left", va="top", fontsize=6.2, fontweight="bold",
            color=C_TEAL, bbox=dict(boxstyle="round,pad=0.24", facecolor=C_PALE_T, edgecolor=C_TEAL, lw=0.75))
    ax.set_xlim(5.0, 11.6)
    ax.set_ylim(2.9, 9.25)
    ax.set_xlabel(r"Coupled theoretical ceiling, $\eta_{\mathrm{theo,couple}}(ZT_{\mathrm{couple}})$ (%)")
    ax.set_ylabel(r"Measured conversion efficiency, $\eta_{\mathrm{meas}}$ (%)")

    # --- Panel c: Coupled Efficiency Retention across 4 Architecture Groups + Sensitivity Bars ---
    ax = axes[1, 0]
    style_ax(ax)
    panel_label(ax, "c", x=-0.15, y=1.07)

    groups_c = [
        ("Single-leg\n(n = 2)",            "Single-leg (0.5 pair)",            C_BLUE),
        ("p–n Unicouple\n(n = 3)",         "p–n Unicouple (1 pair)",           C_NAVY),
        ("Compact\n2–8p (n = 7)",          "Compact module (2–8 pairs)",       C_TEAL),
        ("Full-scale\n17–127p (n = 10)",   "Full-scale module (17–127 pairs)", C_TERRA),
    ]
    rng = np.random.default_rng(11)
    for idx, (lbl, gkey, col) in enumerate(groups_c):
        sub = df_g[df_g["grp4"] == gkey]
        vals = sub["ret_couple_mid"].values
        if len(vals) >= 3:
            ax.boxplot([vals], positions=[idx], widths=0.46, patch_artist=True, showfliers=False,
                       medianprops=dict(color="#111111", lw=1.8),
                       whiskerprops=dict(color=C_CHAR, lw=0.9),
                       capprops=dict(color=C_CHAR, lw=0.9),
                       boxprops=dict(facecolor=col, edgecolor=col, alpha=0.22, lw=1.05), zorder=3)
        jit = rng.uniform(-0.11, 0.11, size=len(vals))
        xs_j = np.full(len(vals), idx) + jit
        yerr_lo = sub["ret_couple_mid"].values - sub["ret_couple_lo"].values
        yerr_hi = sub["ret_couple_hi"].values - sub["ret_couple_mid"].values
        ax.errorbar(xs_j, vals, yerr=[yerr_lo, yerr_hi], fmt="none", ecolor=col,
                    elinewidth=0.9, capsize=1.8, alpha=0.65, zorder=4)
        ax.scatter(xs_j, vals, s=34, color=col, edgecolors="white", lw=0.5, zorder=5)
        med = float(np.median(vals))
        if idx == 0:
            ax.text(idx, med + 4.8, f"Med:\n{med:.1f}%", ha="center", va="bottom",
                    fontsize=6.9, fontweight="bold", color="#1A202C", bbox=BBOX_W, zorder=6)
        elif idx == 1:
            ax.text(idx, 80.6, f"Med: {med:.1f}%", ha="center", va="top",
                    fontsize=6.9, fontweight="bold", color="#1A202C", bbox=BBOX_W, zorder=6)
        elif idx == 2:
            ax.text(idx, 45.4, f"Med: {med:.1f}%", ha="center", va="top",
                    fontsize=6.9, fontweight="bold", color="#1A202C", bbox=BBOX_W, zorder=6)
        else:
            ax.text(idx, 44.2, f"Med: {med:.1f}%", ha="center", va="top",
                    fontsize=6.9, fontweight="bold", color="#1A202C", bbox=BBOX_W, zorder=6)

    ax.text(0.50, 0.96,
            "p–n Unicouple vs. full-scale (17–127p): Mann–Whitney $p = 0.0070$\n(identical across all $zT_{\\mathrm{avg,n}} \\in [0.70, 0.90]$ bounds)",
            transform=ax.transAxes, ha="center", va="top", fontsize=6.3, fontweight="bold",
            color=C_NAVY, bbox=BBOX_FRAME)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xticklabels([g[0] for g in groups_c], fontsize=7.2)
    ax.set_ylim(38.5, 103.5)
    ax.set_ylabel(r"Coupled efficiency retention, $\mathcal{R}_{\eta,\mathrm{couple}}$ (%)")

    # --- Panel d: Protocol-Separated Interfacial Service Reliability ---
    ax = axes[1, 1]
    style_ax(ax)
    panel_label(ax, "d", x=-0.15, y=1.07)

    ax.axhspan(95.0, 103.8, facecolor=C_PALE_T, alpha=0.45, zorder=0)
    ax.axhline(95.0, color=C_TEAL, lw=1.05, ls="--", zorder=1)
    ax.text(120, 95.4, "95% service retention target", fontsize=6.7, fontweight="bold", color=C_TEAL)

    g5_pts = [
        (200,  98.8, "s", C_BLUE,  rf"[Isothermal] $\mathrm{{Ni_2SbTe_2}}$ [{R(110)}]" + "\n200 h @ 523 K, $\\eta$ = 7.1%",   (205, 92.6), "center"),
        (240,  99.1, "^", C_NAVY,  f"[Cyclic elec.] Ti/Ni [{R(106)}]\n1,860 runs / 10 d",                                          (265, 102.0), "center"),
        (360,  99.0, "D", C_TEAL,  rf"[Iso.+Shock] $\mathrm{{Ti/TiTe_2}}$ [{R(143)}]" + "\n360 h + 30 shocks @ 523 K",             (510, 92.6), "center"),
        (1000, 99.5, "P", C_TEAL,  f"[Thermal cycling] NTE [{R(146)}]\n1,000 h cycling, $\\eta$ = 8.4%",                           (765, 101.6), "center"),
        (1000, 89.5, "o", C_TERRA, f"[Isothermal] Ni (3% Te ZM) [{R(54)}]\n1,000 h @ 523 K: −8–12% $zT$",                         (655, 87.0), "center"),
    ]
    for hrs, ret, mk, col, txt, xyt, ha in g5_pts:
        ax.scatter([hrs], [ret], s=76, marker=mk, color=col, edgecolors="white", lw=0.7, zorder=5)
        ax.annotate(txt, xy=(hrs, ret), xytext=xyt, ha=ha, va="center",
                    fontsize=6.1, fontweight="bold" if col == C_TERRA else "normal",
                    color=col if col != C_NAVY else "#1A202C",
                    bbox=dict(boxstyle="round,pad=0.20", facecolor="white", edgecolor=col, lw=0.7, alpha=0.95),
                    arrowprops=dict(arrowstyle="->", color=col, lw=0.85, shrinkA=1, shrinkB=4), zorder=6)

    ax.text(0.03, 0.04, rf"Note: $\mathrm{{Ni_2P}}$ barrier [{R(111)}] validated on n-$\mathrm{{Bi_2Te_3}}$;" + "\np-type BST transferability pending verification.",
            transform=ax.transAxes, ha="left", va="bottom", fontsize=6.1, color=C_GRAY, bbox=BBOX_FRAME)
    ax.set_xlim(90, 1090)
    ax.set_ylim(84.2, 104.2)
    ax.set_xlabel("Verified test duration — protocol tagged in brackets (h)")
    ax.set_ylabel("Reported device / interface performance retention (%)")

    save_both(fig, "Fig6_Device_Translation_and_Reliability_v4")


# =============================================================================
# FIGURE 7: Tier 1-2 Dual-Track Window Map + Lab-to-Device Retention Scorecard
# =============================================================================
def build_fig7():
    fig = plt.figure(figsize=(10.6, 5.05), facecolor="white")

    # --- Panel a: Dual-Track Operating Window Map (STRICT TIER 1 BENCHMARKS ONLY!) ---
    ax_a = fig.add_axes([0.072, 0.13, 0.425, 0.78])
    style_ax(ax_a)
    panel_label(ax_a, "a", x=-0.14, y=1.08)

    ax_a.add_patch(mpatches.FancyBboxPatch((250, 212), 70, 42,
                                           boxstyle="round,pad=0.0,rounding_size=4",
                                           facecolor=C_PALE_B, edgecolor=C_BLUE, lw=1.1, ls="--", alpha=0.75, zorder=1))
    ax_a.text(285, 250.5, "Track A: Near-RT\nPeltier Cooling\n(250–320 K)", ha="center", va="top",
              fontsize=7.0, fontweight="bold", color=C_NAVY, zorder=2)

    ax_a.add_patch(mpatches.FancyBboxPatch((300, 152), 223, 56,
                                           boxstyle="round,pad=0.0,rounding_size=4",
                                           facecolor=C_PALE_O, edgecolor=C_TERRA, lw=1.1, ls="--", alpha=0.75, zorder=1))
    ax_a.text(448, 204.5, "Track B: Mid-to-Low-T\nPower Generation (300–523 K)", ha="center", va="top",
              fontsize=7.0, fontweight="bold", color=C_TERRA, zorder=2)

    rt_amb = df_bulk[
        (df_bulk["cohort_origin"] == "v3_cell_digitized_53")
        & (df_bulk["is_ambient_bulk"] == True)
        & (df_bulk["rt_window_compliant"] == True)
        & (df_bulk["tier_num"] < 4)
        & df_bulk["S_mod"].notna() & df_bulk["T_max_mod"].notna()
    ]
    ax_a.scatter(rt_amb["T_max_mod"], rt_amb["S_mod"], s=24, c="#94A3B8", alpha=0.45,
                 edgecolors="none", label="Verified ambient bulk cohort (n = 41)", zorder=2)

    # STRICT TIER 1 BENCHMARKS ONLY (Tier 3 S. I. Kim 2015 REMOVED!)
    benchmarks = [
        # (label, T_c, T_max, T_h, S_RT, color, marker, text_xy, ha)
        (f"W. Zhao 2024 [{R(26)}] (T1)", 298, 348, 473, 235.0, C_BLUE,    "o", (450, 251.5), "center"),
        (f"C. Li 2020 [{R(22)}] (T1)",   265, 340, 450, 232.8, C_NAVY,    "o", (455, 238.5), "center"),
        (f"Jin 2024 [{R(25)}] (T1)",     298, 398, 523, 225.0, C_TEAL,    "s", (474, 217.5), "center"),
        (f"Shin 2018 [{R(68)}] (T1)",    300, 396, 480, 198.0, C_OCHRE,   "D", (358, 194.5), "right"),
        (f"Lee 2022 [{R(62)}] (T1)",     300, 425, 500, 173.0, C_TERRA,   "^", (372, 166.0), "right"),
        (f"H. Qin 2022 [{R(57)}] (T1)",  303, 473, 523, 141.7, "#7B341E", "P", (392, 139.0), "right"),
    ]
    for lbl, tc, tmax, th, srt, col, mk, xyt, ha in benchmarks:
        ax_a.plot([tc, th], [srt, srt], "-", color=col, lw=1.6, alpha=0.42, zorder=3)
        ax_a.scatter([tmax], [srt], s=56, color=col, marker=mk, edgecolors="white", lw=0.65, zorder=5)
        ax_a.annotate(lbl, xy=(tmax, srt), xytext=xyt, ha=ha, va="center",
                      fontsize=6.3, fontweight="bold" if ("Li" in lbl or "Zhao" in lbl) else "normal",
                      color="#1A202C", bbox=BBOX_W,
                      arrowprops=dict(arrowstyle="->", color=col, lw=0.75, shrinkA=1, shrinkB=3), zorder=6)

    ax_a.set_xlim(220, 545)
    ax_a.set_ylim(130, 262)
    ax_a.set_xlabel(r"Operating / peak-efficiency temperature, $T$ (K)")
    ax_a.set_ylabel(r"Room-temperature Seebeck coefficient, $S_{\mathrm{RT}}$ ($\mu$V K$^{-1}$)")
    ax_a.set_title("Dual-Track Design Window (Strict Tier 1 Benchmarks)", fontsize=8.3, fontweight="bold", color=C_NAVY, pad=6)

    ax_a2 = ax_a.twinx()
    ax_a2.spines["top"].set_visible(False)
    ax_a2.spines["right"].set_color("#64748B")
    ax_a2.set_ylim(130, 262)
    s_ticks = [145, 175, 205, 235, 255]
    p_labels = ["~6.0", "~3.8", "~2.3", "~1.4", "~1.0"]
    ax_a2.set_yticks(s_ticks)
    ax_a2.set_yticklabels(p_labels, fontsize=7.2, color="#4A5568")
    ax_a2.tick_params(direction="in", colors="#4A5568")
    ax_a2.set_ylabel(r"Approx. hole density, $p_{\mathrm{H}}$ ($10^{19}\;\mathrm{cm}^{-3}$)", fontsize=7.8, color="#4A5568")

    # --- Panel b: Lab-to-Device Scorecard (Coupled Module Ret. + Protocol-Separated Aging!) ---
    ax_b = fig.add_axes([0.635, 0.13, 0.345, 0.78])
    style_ax(ax_b)
    panel_label(ax_b, "b", x=-0.24, y=1.08)

    rows_g = [
        # (Stage label, v_low, v_high, left_txt, right_txt, col_left, col_right, is_upgrade)
        ("RT endpoint\nfidelity (n=16)",         51.0, 100.0, "+11.8% RT\n(CI spans 0)",     "+23.1% peak",              C_NAVY,    C_TERRA, False),
        ("Lorenz-robust\n" + r"$\kappa_{\mathrm{res}}$ (D7)", 40.0, 100.0, "4/10 robust\n(3/10 asym.)",   "10/10 SPB\nclaimed",       C_BLUE,    "#94A3B8", False),
        ("Flexural\ntoughness*",                 25.0, 100.0, "ZM 35 MPa",                   "A-HF 140 MPa",             "#94A3B8", C_TEAL,  True),
        ("Coupled module\neff. retention",       57.1,  85.4, "Full-scale\n57.1%",           "Unicouple\n85.4%",         C_TERRA,   C_NAVY,  False),
        ("Isothermal\naging (523 K)*",           89.5,  99.0, "Ni 88–92%",                   r"$\mathrm{Ti/TiTe_2}$ >98%", C_OCHRE, C_TEAL,  True),
        ("Thermal\ncycling/shock*",              95.0,  99.5, "95% target",                  "NTE/Ti >98%",              "#94A3B8", C_TEAL,  True),
    ]

    ys = np.arange(len(rows_g))[::-1]
    for yi, (glbl, v1, v2, ltxt, rtxt, c1, c2, is_imp) in zip(ys, rows_g):
        ax_b.plot([v1, v2], [yi, yi], "-", color="#CBD5E0", lw=3.6, solid_capstyle="round", zorder=2)
        if is_imp:
            if v2 - v1 > 6:
                ax_b.annotate("", xy=(v2 - 2.0, yi), xytext=(v1 + 2.0, yi),
                              arrowprops=dict(arrowstyle="->,head_width=0.20,head_length=0.32", color=C_TEAL, lw=1.15), zorder=3)
        else:
            ax_b.annotate("", xy=(v1 + 2.5, yi), xytext=(v2 - 2.5, yi),
                          arrowprops=dict(arrowstyle="->,head_width=0.20,head_length=0.32", color=C_TERRA, lw=1.15), zorder=3)

        ax_b.scatter([v1], [yi], s=64, color=c1, edgecolors="white", lw=0.7, zorder=4)
        ax_b.scatter([v2], [yi], s=64, color=c2, edgecolors="white", lw=0.7, zorder=4)

        # Clean left/right placement for narrow aging bars vs wide transport/module bars
        if yi <= 1:
            ax_b.text(v1 - 3.5, yi, ltxt, ha="right", va="center", fontsize=6.1, fontweight="bold",
                      color=c1 if c1 != "#94A3B8" else C_GRAY)
            ax_b.text(v2 + 2.5, yi, rtxt, ha="left", va="center", fontsize=6.1, fontweight="bold", color=c2)
        else:
            ax_b.text(v1, yi - 0.24, ltxt, ha="center", va="top", fontsize=6.0, fontweight="bold",
                      color=c1 if c1 != "#94A3B8" else C_GRAY)
            ax_b.text(v2, yi + 0.21, rtxt, ha="center", va="bottom", fontsize=6.0, fontweight="bold",
                      color=c2 if c2 != "#94A3B8" else C_GRAY)

    ax_b.set_yticks(ys)
    ax_b.set_yticklabels([r[0] for r in rows_g], fontsize=7.0, fontweight="bold", color="#1A202C")
    ax_b.set_xlim(10, 128)
    ax_b.set_ylim(-0.68, 5.75)
    ax_b.set_xticks([25, 50, 75, 100])
    ax_b.set_xticklabels(["25%", "50%", "75%", "100%"])
    ax_b.set_xlabel("Relative retention / benchmark attainment (%)")
    ax_b.set_title("Lab-to-Device Scorecard (*structured benchmarks)", fontsize=7.9, fontweight="bold", color=C_NAVY, pad=6)

    leg_b = [
        Line2D([0], [0], color=C_TERRA, lw=1.4, label="Quantitative attenuation (RT, Lorenz, module)"),
        Line2D([0], [0], color=C_TEAL,  lw=1.4, label="Engineering gain (mechanics & interfaces)"),
    ]
    ax_b.legend(handles=leg_b, loc="lower left", frameon=True, facecolor="white", edgecolor="#CBD5E0", fontsize=5.9)

    save_both(fig, "Fig7_Dual_Track_Roadmap_v4")


if __name__ == "__main__":
    build_fig1()
    build_fig2()
    build_fig4()
    build_fig6()
    build_fig7()
    print("ALL 5 REDESIGNED PURE-VECTOR FIGURES COMPLETE!")
