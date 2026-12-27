#!/usr/bin/env python3
"""Render publication-grade Figures 6, 7, 8, and 9 (300 dpi) from verbatim-verified local PDFs.

All numeric points trace strictly to audited PDFs in data/raw/pdfs/ and are exported to
provenance CSVs under gemini_track/03_data_and_audit/.
"""

from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.lines import Line2D

OUT_DIR = Path("/Users/juleyau/code/综述/gemini_track/03_data_and_audit")
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.2,
    "axes.titlesize": 10.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.5,
    "axes.labelweight": "bold",
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 7.8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})


# =============================================================================
# FIG. 6: Full-Spectrum Phonon Scattering Generations & Verified kappa_L Audit
# =============================================================================
def render_fig6() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.9), gridspec_kw={"width_ratios": [1.08, 1.0]})

    # --- Panel (a): Defect Length-Scale vs. Phonon Regime Schematic ---
    ax1.set_xscale("log")
    ax1.set_xlim(0.15, 90000)
    ax1.set_ylim(0, 6.2)

    # Shaded phonon frequency / MFP regimes
    ax1.axvspan(0.15, 1.8, color="#e8f4f8", alpha=0.85, zorder=0)
    ax1.axvspan(1.8, 80, color="#fef9e7", alpha=0.85, zorder=0)
    ax1.axvspan(80, 90000, color="#f4ecf7", alpha=0.75, zorder=0)

    ax1.text(0.52, 5.88, "High-Freq Phonons\n(0.2–2 nm)", ha="center", va="top", fontsize=7.6, color="#1b4f72", fontweight="bold")
    ax1.text(12.0, 5.88, "Mid-Freq Phonons\n(2–80 nm)", ha="center", va="top", fontsize=7.6, color="#7d6608", fontweight="bold")
    ax1.text(2600, 5.88, "Low-Freq Phonons\n(0.1–20 μm)", ha="center", va="top", fontsize=7.6, color="#5b2c6f", fontweight="bold")

    # Carrier MFP decoupling window highlight
    ax1.axvline(5.0, color="#196f3d", linestyle="--", linewidth=1.1, alpha=0.85, zorder=1)
    ax1.text(5.8, 0.22, "Typical hole MFP (~5–15 nm)\nDecoupling threshold", fontsize=7.2, color="#196f3d", style="italic", va="bottom")

    # Horizontal bars representing multiscale defect architectures
    bars = [
        (4.85, 0.22, 0.9,  "#2874a6", "0D Antisite / Alloy Point Defects (Sb'Te, Se, Ag)", "Gen 1–3"),
        (3.95, 0.45, 1.3,  "#c0392b", "Sub-1 nm POM Clusters & vdW Inversion (2024–25)", "Gen 3"),
        (3.05, 1.5,  15.0, "#d35400", "1D GB Dislocation Arrays & Edge Align. (1.6×10¹² cm⁻²)", "Gen 2→3"),
        (2.15, 5.0,  60.0, "#1e8449", "2D Coherent Nanotwins & Amorphous Layers (2022–26)", "Gen 3"),
        (1.25, 18.0, 4500, "#7d3c98", "3D Nanograins, Mixed Grains & Pores (2008–26)", "Gen 1→3"),
    ]
    for y, x0, x1, col, label, gen in bars:
        ax1.hlines(y, x0, x1, color=col, linewidth=10.5, alpha=0.88, capstyle="round", zorder=3)
        ax1.text(x0, y + 0.29, f"{label} [{gen}]", fontsize=7.3, color="#1f2937", fontweight="bold", va="bottom")

    ax1.set_yticks([])
    ax1.set_xlabel("Characteristic Defect Length Scale / Phonon MFP (nm)")
    ax1.set_title("(a) Multiscale Phonon Scattering & Three-Generation Architecture", loc="left", pad=9)
    ax1.grid(axis="x", linestyle=":", alpha=0.5, which="major")

    # --- Panel (b): Verified Reported kappa_L vs. Candolfi 2025 14 T Benchmark ---
    rows = [
        ("Kim 2015 (Te-MS Disloc.)",      2015, 0.33, "Gen 2 (Disloc.)", "unspecified"),
        ("Zheng 2017 (TIFS-PAS)",         2017, 0.65, "Gen 1 (Nanograin)", "perp"),
        ("Deng 2018 (Sci. Adv. ⊥P)",      2018, 0.65, "Gen 2 (Disloc.)", "perp"),
        ("Deng 2018 (ZnTe Comp.)",        2018, 0.62, "Composite", "perp"),
        ("Shi 2021 (AgBiSe2)",            2021, 0.55, "Gen 3 (Alloy/Twin)", "perp"),
        ("Kim 2021 (NiTe2)",              2021, 0.70, "Composite", "perp"),
        ("Liu 2022 (PBM Te3.3)",          2022, 0.52, "Gen 2 (Disloc.)", "perp"),
        ("Tong 2022 (Cu8GeSe6)*",         2022, 0.51, "Composite", "perp"),
        ("Cheng 2022 (BaTiO3)",           2022, 0.50, "Composite", "unspecified"),
        ("Zhu 2023 (SiC LPS)",            2023, 0.33, "Composite", "unspecified"),
        ("Tan 2024 (Sb2Si2Te6)",          2024, 0.59, "Composite", "perp"),
        ("Li 2024 (PEEK API)",            2024, 0.45, "Gen 3 (Amorph./Sub-nm)", "unspecified"),
        ("Candolfi 2025 (14 T ⊥P)",       2025, 0.90, "14 T Direct Meas.", "perp"),
        ("Candolfi 2025 (14 T ∥P)",       2025, 0.65, "14 T Direct Meas.", "para"),
        ("Zhou 2025 (Super-Gravity)",     2025, 0.20, "Gen 3 (Extreme Field)", "growth"),
        ("Ma 2026 (Amorph. PB)",          2026, 0.40, "Gen 3 (Amorph./Sub-nm)", "unspecified"),
    ]
    df6 = pd.DataFrame(rows, columns=["label", "year", "kappa_L", "category", "direction"])
    df6.to_csv(OUT_DIR / "fig6_kappa_L_verified.csv", index=False)

    # Shaded Candolfi 2025 14 T direct separation band (perp 0.8-1.0, para 0.6-0.7)
    ax2.axhspan(0.80, 1.00, color="#d6eaf8", alpha=0.65, zorder=0)
    ax2.axhspan(0.60, 0.70, color="#ebf5fb", alpha=0.65, zorder=0)
    ax2.axhline(0.31, color="#7f8c8d", linestyle="--", linewidth=1.1, zorder=1)
    ax2.text(2014.3, 0.96, "Candolfi 2025 14 T Direct $\\kappa_{L,\\perp}$ (0.8–1.0 W/(m·K))", fontsize=7.4, color="#154360", fontweight="bold", va="top")
    ax2.text(2014.3, 0.675, "14 T Direct $\\kappa_{L,\\parallel}$ (0.6–0.7)", fontsize=7.2, color="#2471a3", va="top")
    ax2.text(2014.3, 0.325, "Cahill Amorphous Limit (~0.31 W/(m·K))", fontsize=7.3, color="#566573", style="italic", va="bottom")

    cat_colors = {
        "Gen 1 (Nanograin)": "#5d6d7e",
        "Gen 2 (Disloc.)": "#1f618d",
        "Composite": "#d35400",
        "Gen 3 (Alloy/Twin)": "#1e8449",
        "Gen 3 (Amorph./Sub-nm)": "#8e44ad",
        "Gen 3 (Extreme Field)": "#b03a2e",
        "14 T Direct Meas.": "#117a65",
    }
    dir_markers = {"perp": "o", "para": "s", "growth": "^", "unspecified": "D"}

    for _, r in df6.iterrows():
        c = cat_colors[r["category"]]
        m = dir_markers[r["direction"]]
        fc = "white" if r["direction"] == "unspecified" else c
        lw = 1.6 if r["direction"] == "unspecified" else 0.7
        ec = c if r["direction"] == "unspecified" else "white"
        sz = 78 if r["category"] == "14 T Direct Meas." else 62
        ax2.scatter(r["year"], r["kappa_L"], marker=m, s=sz, facecolor=fc, edgecolor=ec, linewidth=lw, zorder=4)

    # Selective non-overlapping annotations
    annots = [
        ("Kim 2015 (Te-MS Disloc.)", (2015.0, 0.33), (2014.3, 0.46)),
        ("Deng 2018 (Sci. Adv. ⊥P)", (2018.0, 0.65), (2016.2, 0.75)),
        ("Liu 2022 (PBM Te3.3)",     (2022.0, 0.52), (2018.8, 0.47)),
        ("Zhu 2023 (SiC LPS)",       (2023.0, 0.33), (2020.4, 0.25)),
        ("Tan 2024 (Sb2Si2Te6)",     (2024.0, 0.59), (2021.3, 0.62)),
        ("Candolfi 2025 (14 T ⊥P)",  (2025.0, 0.90), (2020.8, 0.89)),
        ("Zhou 2025 (Super-Gravity)",(2025.0, 0.20), (2021.5, 0.14)),
        ("Ma 2026 (Amorph. PB)",     (2026.0, 0.40), (2023.6, 0.33)),
    ]
    for txt, xy, xytext in annots:
        short = txt.replace(" (Sci. Adv. ⊥P)", " (⊥P)").replace(" (Te-MS Disloc.)", " (Disloc.)")
        ax2.annotate(
            short, xy=xy, xytext=xytext, fontsize=7.0, color="#1f2937",
            arrowprops=dict(arrowstyle="-", color="#7f8c8d", lw=0.7), zorder=5
        )

    ax2.set_xlim(2014.0, 2026.8)
    ax2.set_ylim(0.10, 1.05)
    ax2.set_xlabel("Publication Year")
    ax2.set_ylabel("Reported Lattice Thermal Conductivity, $\\kappa_L$ (W/(m·K))")
    ax2.set_title("(b) Reported $\\kappa_L$ Evolution vs. 14 T Direct Audit", loc="left", pad=9)
    ax2.grid(True, linestyle="--", alpha=0.4)

    handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#1f618d", markersize=6.5, label="⊥P (Direction Stated)"),
        Line2D([0], [0], marker="s", color="w", markerfacecolor="#117a65", markersize=6.5, label="∥P / 14 T Direct"),
        Line2D([0], [0], marker="^", color="w", markerfacecolor="#b03a2e", markersize=6.5, label="∥ Growth"),
        Line2D([0], [0], marker="D", color="w", markerfacecolor="white", markeredgecolor="#566573", markeredgewidth=1.4, markersize=6, label="Direction Unspecified"),
    ]
    ax2.legend(handles=handles, loc="lower left", frameon=True, framealpha=0.92, fontsize=7.2)

    plt.tight_layout(w_pad=2.0)
    plt.savefig(OUT_DIR / "fig6_phonon_generations_and_scales.png", dpi=300, bbox_inches="tight")
    plt.close()


# =============================================================================
# FIG. 7: PF vs. kappa_tot (Iso-ZT) & PF vs. kappa_L (Electronic-Phonon Trade-off)
# =============================================================================
def render_fig7() -> None:
    # Verbatim verified 300-350 K pairs from audited PDFs
    data_tot = [
        ("Deng 2018 (Sci. Adv. ⊥P)",  "bulk",      "perp",        42.0, 1.03, 0.65),
        ("Zheng 2017 (TIFS-PAS)",     "bulk",      "perp",        40.0, 1.00, 0.65),
        ("Candolfi 2025 (Ref 14 T)",  "bulk",      "perp",        36.8, 1.50, 0.90),
        ("Candolfi 2025 (MS 14 T)",   "bulk",      "perp",        33.7, 1.50, 0.90),
        ("Qu 2024 (BM Pure Ctrl)",    "bulk",      "perp",        39.0, 1.17, 0.72),
        ("Tan 2024 (Pure BST Ctrl)",  "bulk",      "perp",        35.8, 1.03, 0.73),
        ("Kim 2021 (Pure BST Ctrl)",  "bulk",      "perp",        26.9, 1.03, 0.81),
        ("Kim 2021 (1% NiTe2)",       "composite", "perp",        31.5, 0.92, 0.70),
        ("Zhao 2024 (0.1% POM)",      "composite", "para",        33.8, 0.73, 0.42),
        ("Bai 2022 (1.8 GPa ETT)",    "bulk",      "unspecified", 48.0, 0.89, np.nan),
        ("Deng 2018 (Overdoped ZnTe)","composite", "perp",        31.4, 1.75, 0.35),
        ("Liu 2022 (PBM Te3.3)",      "bulk",      "perp",        43.4, np.nan, 0.52),
        ("Tong 2022 (Cu8GeSe6)",      "composite", "perp",        42.0, np.nan, 0.51),
        ("Tan 2024 (1% Sb2Si2Te6)",   "composite", "perp",        41.1, np.nan, 0.59),
        ("Shi 2021 (0.3% AgBiSe2)",   "bulk",      "perp",        40.0, np.nan, 0.55),
        ("Deng 2018 (Opt. ZnTe)",     "composite", "perp",        43.0, np.nan, 0.62),
        ("Zhu 2023 (0.6% SiC LPS)",   "composite", "unspecified", 22.5, np.nan, 0.33),
        ("Zhou 2025 (Super-Gravity)", "bulk",      "growth",      46.7, np.nan, 0.20),
    ]
    df7 = pd.DataFrame(data_tot, columns=["label", "form", "direction", "pf_300k", "kappa_tot", "kappa_L"])
    df7.to_csv(OUT_DIR / "fig7_pf_kappa_verified.csv", index=False)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.0))

    form_col = {"bulk": "#1f618d", "composite": "#d35400"}
    dir_mk = {"perp": "o", "para": "s", "growth": "^", "unspecified": "D"}

    # --- Panel (a): PF vs. kappa_tot with 300 K Iso-ZT contours ---
    kt = np.linspace(0.60, 1.90, 200)
    for zt_val in [0.6, 0.8, 1.0, 1.2, 1.4, 1.6]:
        # ZT = PF(uW/cmK2)*1e-4 * T / kappa_tot  => PF = ZT * kappa_tot / (300 * 1e-4) = ZT * kappa_tot / 0.03
        pf_iso = zt_val * kt / 0.03
        ax1.plot(kt, pf_iso, linestyle="--", color="#95a5a6", lw=0.85, alpha=0.75, zorder=1)
        # Put contour label near right or top edge
        if zt_val <= 1.0:
            y_pos = zt_val * 1.82 / 0.03
            if y_pos < 53:
                ax1.text(1.83, y_pos, f"ZT={zt_val:.1f}", fontsize=7.2, color="#616a6b", va="center", ha="right")
        else:
            x_pos = 52.5 * 0.03 / zt_val
            if 0.65 < x_pos < 1.80:
                ax1.text(x_pos, 52.8, f"ZT={zt_val:.1f}", fontsize=7.2, color="#616a6b", ha="center", va="bottom")

    sub_a = df7.dropna(subset=["kappa_tot"])
    for _, r in sub_a.iterrows():
        c = form_col[r["form"]]
        m = dir_mk[r["direction"]]
        fc = "white" if r["direction"] == "unspecified" else c
        ec = c if r["direction"] == "unspecified" else "white"
        lw = 1.6 if r["direction"] == "unspecified" else 0.7
        ax1.scatter(r["kappa_tot"], r["pf_300k"], marker=m, s=74, facecolor=fc, edgecolor=ec, linewidth=lw, zorder=4)

    ann_a = [
        ("Zhao 2024 (0.1% POM)",       (0.73, 33.8), (0.64, 28.0)),
        ("Bai 2022 (1.8 GPa ETT)",     (0.89, 48.0), (1.03, 49.5)),
        ("Deng 2018 (Sci. Adv. ⊥P)",   (1.03, 42.0), (1.14, 44.5)),
        ("Zheng 2017 (TIFS-PAS)",      (1.00, 40.0), (0.67, 41.2)),
        ("Kim 2021 (1% NiTe2)",        (0.92, 31.5), (0.65, 34.0)),
        ("Tan 2024 (Pure BST Ctrl)",   (1.03, 35.8), (1.16, 35.8)),
        ("Qu 2024 (BM Pure Ctrl)",     (1.17, 39.0), (1.28, 39.5)),
        ("Candolfi 2025 (Ref 14 T)",   (1.50, 36.8), (1.42, 41.5)),
        ("Candolfi 2025 (MS 14 T)",    (1.50, 33.7), (1.40, 27.5)),
        ("Deng 2018 (Overdoped ZnTe)", (1.75, 31.4), (1.35, 22.8)),
    ]
    for txt, xy, xytext in ann_a:
        ax1.annotate(txt, xy=xy, xytext=xytext, fontsize=6.9, color="#1f2937",
                     arrowprops=dict(arrowstyle="-", color="#7f8c8d", lw=0.65), zorder=5)

    ax1.set_xlim(0.60, 1.88)
    ax1.set_ylim(20.0, 55.0)
    ax1.set_xlabel("Total Thermal Conductivity, $\\kappa_{\\mathrm{tot}}$ (W/(m·K))")
    ax1.set_ylabel("Power Factor at 300 K, $PF$ ($\\mu$W/(cm·K$^2$))")
    ax1.set_title("(a) $PF$ vs. $\\kappa_{\\mathrm{tot}}$ with 300 K Iso-$ZT$ Contours", loc="left", pad=10)
    ax1.grid(True, linestyle=":", alpha=0.45)

    # --- Panel (b): PF vs. kappa_L (Electronic-Phonon Decoupling Quality Factor) ---
    kl_grid = np.linspace(0.15, 1.02, 200)
    iso_positions = {40: (0.94, 38.6), 60: (0.86, 53.0), 80: (0.64, 53.0), 120: (0.43, 53.0)}
    for ratio in [40, 60, 80, 120]:
        pf_r = ratio * kl_grid
        ax2.plot(kl_grid, pf_r, linestyle="--", color="#95a5a6", lw=0.85, alpha=0.75, zorder=1)
        xl, yl = iso_positions[ratio]
        ax2.text(xl, yl, f"$PF/\\kappa_L={ratio}$", fontsize=6.9, color="#616a6b", ha="center", va="bottom")

    # Shade "Mobility-Penalty Zone" (low kappa_L achieved at severe PF cost) vs "Decoupling Frontier"
    ax2.axhspan(18, 32, xmin=0.0, xmax=0.45, color="#fdedec", alpha=0.55, zorder=0)
    ax2.text(0.19, 19.6, "High-$\\mu$ Penalty Zone\n(Low $\\kappa_L$ but severe $PF$ loss)", fontsize=7.0, color="#922b21", style="italic")

    sub_b = df7.dropna(subset=["kappa_L"])
    for _, r in sub_b.iterrows():
        c = form_col[r["form"]]
        m = dir_mk[r["direction"]]
        fc = "white" if r["direction"] == "unspecified" else c
        ec = c if r["direction"] == "unspecified" else "white"
        lw = 1.6 if r["direction"] == "unspecified" else 0.7
        ax2.scatter(r["kappa_L"], r["pf_300k"], marker=m, s=74, facecolor=fc, edgecolor=ec, linewidth=lw, zorder=4)

    ann_b = [
        ("Zhou 2025 (Super-Gravity)", (0.20, 46.7), (0.17, 51.0)),
        ("Zhu 2023 (0.6% SiC LPS)",   (0.33, 22.5), (0.44, 21.8)),
        ("Deng 2018 (Overdoped ZnTe)",(0.35, 31.4), (0.17, 36.2)),
        ("Zhao 2024 (0.1% POM)",      (0.42, 33.8), (0.45, 29.0)),
        ("Liu 2022 (PBM Te3.3)",      (0.52, 43.4), (0.27, 46.8)),
        ("Tong 2022 (Cu8GeSe6)",      (0.51, 42.0), (0.24, 41.8)),
        ("Shi 2021 (0.3% AgBiSe2)",   (0.55, 40.0), (0.55, 33.8)),
        ("Tan 2024 (1% Sb2Si2Te6)",   (0.59, 41.1), (0.66, 46.5)),
        ("Deng 2018 (Opt. ZnTe)",     (0.62, 43.0), (0.69, 50.2)),
        ("Kim 2021 (1% NiTe2)",       (0.70, 31.5), (0.67, 25.4)),
        ("Candolfi 2025 (14 T Ref)",  (0.90, 36.8), (0.71, 41.5)),
    ]
    for txt, xy, xytext in ann_b:
        ax2.annotate(txt, xy=xy, xytext=xytext, fontsize=6.9, color="#1f2937",
                     arrowprops=dict(arrowstyle="-", color="#7f8c8d", lw=0.65), zorder=5)

    ax2.set_xlim(0.15, 1.02)
    ax2.set_ylim(18.0, 56.0)
    ax2.set_xlabel("Lattice Thermal Conductivity, $\\kappa_L$ (W/(m·K))")
    ax2.set_ylabel("Power Factor at 300 K, $PF$ ($\\mu$W/(cm·K$^2$))")
    ax2.set_title("(b) Electronic–Phonon Decoupling ($PF$ vs. $\\kappa_L$)", loc="left", pad=10)
    ax2.grid(True, linestyle=":", alpha=0.45)

    handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#1f618d", markersize=6.5, label="Bulk (⊥P)"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#d35400", markersize=6.5, label="Composite (⊥P)"),
        Line2D([0], [0], marker="s", color="w", markerfacecolor="#d35400", markersize=6.5, label="Composite (∥P)"),
        Line2D([0], [0], marker="^", color="w", markerfacecolor="#1f618d", markersize=6.5, label="Bulk (∥ Growth)"),
        Line2D([0], [0], marker="D", color="w", markerfacecolor="white", markeredgecolor="#34495e", markeredgewidth=1.4, markersize=6, label="Direction Unspecified"),
    ]
    ax2.legend(handles=handles, loc="lower right", frameon=True, framealpha=0.92, fontsize=7.0)

    plt.tight_layout(w_pad=2.0)
    plt.savefig(OUT_DIR / "fig7_pf_vs_kappa_quality_factor.png", dpi=300, bbox_inches="tight")
    plt.close()


# =============================================================================
# FIG. 8: Cross-Process Performance Envelope & Same-Composition Drift Audit
# =============================================================================
def render_fig8() -> None:
    routes = [
        ("Industrial ZM\n(Zheng17 / Cao25 / Qin25)",        [0.87, 1.00, 1.11], [0.59], "#566573"),
        ("BM / Gas-Atom. + HP\n(Poudel08 / Ma08 / Mad22)",  [1.10, 1.20, 1.26, 1.30, 1.40], [0.94], "#2874a6"),
        ("MS / PBM / TIFS + SPS\n(Kim15 / Deng18 / Lee22 / Zhu26)", [1.20, 1.24, 1.30, 1.31, 1.40, 1.54, 1.86], [0.86, 1.23, 1.24], "#1f618d"),
        ("SPS + Hot Deform.\n(Qin22 Nanotwin)",             [1.20], [1.07], "#1e8449"),
        ("3D Print: SLM/LPBF/ML\n(Qiu19 / Song24 / Pindel26)", [0.45, 1.10, 1.30], [], "#d35400"),
        ("Scalable Ink / Low-T LPS\n(Tanvir24 / Zhu23)",    [1.05, 1.30], [0.87], "#8e44ad"),
        ("Super-Gravity Solidif.\n(Zhou25)",                [1.91], [1.63], "#b03a2e"),
    ]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.0), gridspec_kw={"width_ratios": [1.15, 1.0]})

    # --- Panel (a): Horizontal Range & Dot Plot across Processing Routes ---
    y_pos = np.arange(len(routes))
    for i, (name, zmax_list, zavg_list, col) in enumerate(routes):
        # Range bar for ZT_max
        if len(zmax_list) > 1:
            ax1.hlines(i + 0.14, min(zmax_list), max(zmax_list), color=col, lw=3.2, alpha=0.45, zorder=2)
        ax1.scatter(zmax_list, [i + 0.14] * len(zmax_list), color=col, s=54, zorder=4, edgecolor="white", lw=0.6)
        # ZT_avg squares
        if zavg_list:
            if len(zavg_list) > 1:
                ax1.hlines(i - 0.16, min(zavg_list), max(zavg_list), color="#c0392b", lw=2.2, alpha=0.4, zorder=2)
            ax1.scatter(zavg_list, [i - 0.16] * len(zavg_list), marker="s", color="#c0392b", s=44, zorder=4, edgecolor="white", lw=0.6)

    ax1.axvline(1.0, color="#7f8c8d", linestyle=":", lw=1.0)
    ax1.text(1.02, 6.45, "ZM $ZT=1.0$ Ref", fontsize=7.2, color="#566573", va="bottom")

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels([r[0] for r in routes], fontsize=7.9)
    ax1.invert_yaxis()
    ax1.set_xlim(0.35, 2.08)
    ax1.set_ylim(6.65, -0.55)
    ax1.set_xlabel("Verified Figure of Merit ($ZT_{\\max}$ & $ZT_{\\mathrm{avg}}$)")
    ax1.set_title("(a) Bulk Performance Envelope Across 7 Manufacturing Routes", loc="left", pad=10)
    ax1.grid(axis="x", linestyle="--", alpha=0.45)

    leg_a = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#1f618d", markersize=6.5, label="Verified $ZT_{\\max}$"),
        Line2D([0], [0], marker="s", color="w", markerfacecolor="#c0392b", markersize=6.2, label="Verified $ZT_{\\mathrm{avg}}$ (300–500/523 K)"),
    ]
    ax1.legend(handles=leg_a, loc="upper right", frameon=True, framealpha=0.94, fontsize=7.3)

    # --- Panel (b): Same-Composition Head-to-Head Process Drift (In-Paper Controls) ---
    pairs = [
        ("Pindel 2026\nBi0.5Sb1.5Te3",   "LPBF", 0.45, "PECS",     1.10, "+144%"),
        ("Qin 2025\nBi0.5Sb1.5Te3",      "ZM",   0.87, "MS-SPS",   1.30, "+49%"),
        ("Zheng 2017\nBi0.5Sb1.5Te3",    "ZM",   1.00, "TIFS-PAS", 1.20, "+20%\n(σc 5.7×)"),
        ("Qiu 2019\nBi0.4Sb1.6Te3",      "ZM",   1.00, "SLM 3D",   1.10, "+10%\n(σc 2.5×)"),
        ("Liu 2022\nBi0.4Sb1.6Te3+x",    "BM",   1.00, "PBM+Te",   1.40, "+40%"),
    ]
    x = np.arange(len(pairs))
    w = 0.34
    b1 = ax2.bar(x - w / 2, [p[2] for p in pairs], width=w, color="#95a5a6", edgecolor="white", label="Baseline / Ref Process")
    b2 = ax2.bar(x + w / 2, [p[4] for p in pairs], width=w, color="#1f618d", edgecolor="white", label="Advanced / Target Process")

    for idx, p in enumerate(pairs):
        ax2.text(idx - w / 2, p[2] + 0.03, f"{p[1]}\n{p[2]:.2f}", ha="center", va="bottom", fontsize=7.0, color="#424949")
        ax2.text(idx + w / 2, p[4] + 0.03, f"{p[3]}\n{p[4]:.2f}", ha="center", va="bottom", fontsize=7.0, color="#154360", fontweight="bold")
        top_y = max(p[2], p[4]) + 0.22
        ax2.text(idx, top_y, p[5], ha="center", va="bottom", fontsize=7.3, color="#b03a2e", fontweight="bold")

    ax2.set_xticks(x)
    ax2.set_xticklabels([p[0] for p in pairs], fontsize=6.9)
    ax2.set_ylim(0, 1.82)
    ax2.set_ylabel("In-Paper Paired Peak $ZT_{\\max}$")
    ax2.set_title("(b) Same-Composition Process Drift (Head-to-Head Controls)", loc="left", pad=10)
    ax2.grid(axis="y", linestyle="--", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.4)

    pd.DataFrame(pairs, columns=["study", "base_proc", "base_zt", "adv_proc", "adv_zt", "gain_note"]).to_csv(
        OUT_DIR / "fig8_process_drift_verified.csv", index=False
    )

    plt.tight_layout(w_pad=2.0)
    plt.savefig(OUT_DIR / "fig8_processing_routes_comparison.png", dpi=300, bbox_inches="tight")
    plt.close()


# =============================================================================
# FIG. 9: Independent Thin-Film & Flexible BST Landscape + kappa Metrology Audit
# =============================================================================
def render_fig9() -> None:
    films = [
        # label, route, PF_300K (uW/cmK2), kappa_tier, reported_ZT_or_note
        ("Cheng 2024 (Epitaxial 00l)",         "PVD / Epitaxial / 2D",  51.0, "not_measured", "55.0 @ 323 K"),
        ("Giri 2026 (PLD BST/WSe2)",           "PVD / Epitaxial / 2D",  50.0, "not_measured", "Moiré strain"),
        ("Takashiri 2010 (Flash Evap.)",       "PVD / Epitaxial / 2D",  35.6, "cross_scaled", "3ω κ_cross=0.56"),
        ("Fu 2021 (vdWE Flat / Flex.)",        "PVD / Epitaxial / 2D",  34.0, "cross_scaled", "2ω scaled; ZT≈0.9"),
        ("Tsai 2024 (RF Sputter 0.5 μm)",      "PVD / Epitaxial / 2D",  18.1, "direct_same",  "3ω κ_in≈0.30; ZT=1.86 (400 K)"),
        ("Takizawa 2025 (PGS Nanocryst.)",     "PVD / Epitaxial / 2D",  16.6, "cross_scaled", "3ω ZT_in=0.98 / out=0.69"),
        ("Liu 2024 (W-Doped Sputter PI)",      "PVD / Epitaxial / 2D",  13.8, "not_measured", "6.91 mW/cm² (ΔT=60 K)"),
        ("Shang 2020 (Ag-BST Sputter PI)",     "PVD / Epitaxial / 2D",  12.4, "not_measured", "650 bends r=5 mm; 1.4 mW/cm²"),
        ("Tanvir 2024 (Scalable BST-Te Ink)",  "Printed / Ink",         34.4, "direct_same",  "Direct; ZT=1.3 @ RT"),
        ("Varghese 2019 (Screen-Print BST:T)", "Printed / Ink",         30.0, "direct_same",  "Ångström κ=0.90; ZT≈1.0"),
        ("Mallick 2021 (β-Cu2-δSe Binder)",    "Printed / Ink",         17.5, "pellet_surr",  "Pellet κ surrogate!"),
        ("Yilmaz 2024 (TE Paint, 57°C)",       "Printed / Ink",          1.4, "not_measured", "Paintable TEG"),
        ("Chen 2019 (Inkjet NW + Liq. Metal)", "Printed / Ink",          1.1, "not_measured", "50 tight bends"),
        ("Tao 2025 (Roll-to-Roll Cu-BST)",     "Roll-to-Roll",          10.5, "not_measured", "225-pair wristband"),
        ("Li 2024 (Ferroelectric PZT/BST)",    "Hybrid / Ferroelec.",   20.8, "not_measured", "ΔT=11 K; 1200 bends"),
        ("Masoumi 2025 (Spray PEDOT/BST)",     "Hybrid / Ferroelec.",    0.4, "not_measured", "2.3 @ 100°C; 1000 bends"),
    ]
    df9 = pd.DataFrame(films, columns=["label", "route", "pf_300k", "kappa_tier", "note"])
    df9.to_csv(OUT_DIR / "fig9_thin_films_verified.csv", index=False)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 5.8), gridspec_kw={"width_ratios": [1.38, 1.0]})

    route_colors = {
        "PVD / Epitaxial / 2D": "#1f618d",
        "Printed / Ink": "#d35400",
        "Roll-to-Roll": "#1e8449",
        "Hybrid / Ferroelec.": "#8e44ad",
    }
    tier_style = {
        "direct_same":  dict(marker="o", s=76, lw=0.8),
        "cross_scaled": dict(marker="s", s=72, lw=0.9),
        "pellet_surr":  dict(marker="^", s=84, lw=1.2),
        "not_measured": dict(marker="o", s=72, lw=1.7),
    }

    y = np.arange(len(df9))
    for i, r in df9.iterrows():
        col = route_colors[r["route"]]
        st = tier_style[r["kappa_tier"]]
        ax1.hlines(i, 0, r["pf_300k"], color=col, lw=2.0, alpha=0.65, zorder=2)
        if r["kappa_tier"] == "not_measured":
            ax1.scatter(r["pf_300k"], i, marker=st["marker"], s=st["s"], facecolor="white", edgecolor=col, lw=st["lw"], zorder=4)
        elif r["kappa_tier"] == "pellet_surr":
            ax1.scatter(r["pf_300k"], i, marker=st["marker"], s=st["s"], facecolor="#e74c3c", edgecolor="#78281f", lw=st["lw"], zorder=4)
        else:
            ax1.scatter(r["pf_300k"], i, marker=st["marker"], s=st["s"], facecolor=col, edgecolor="white", lw=st["lw"], zorder=4)
        ax1.text(r["pf_300k"] + 1.0, i, f"{r['pf_300k']:.1f}  ({r['note']})", va="center", ha="left", fontsize=6.7, color="#2c3e50")

    # Visual separators between routes
    for sep in [7.5, 12.5, 13.5]:
        ax1.axhline(sep, color="#d5d8dc", linestyle=":", lw=0.9)

    ax1.set_yticks(y)
    ax1.set_yticklabels(df9["label"], fontsize=7.4)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 86)
    ax1.set_xlabel("In-Plane Power Factor, $PF$ ($\\mu$W/(cm·K$^2$), 300 K unless noted)")
    ax1.set_title("(a) Independent Thin-Film & Flexible $PF$ vs. $\\kappa$ Metrology Tier ($n=16$)", loc="left", pad=10)
    ax1.grid(axis="x", linestyle="--", alpha=0.4)

    # Legend for kappa tiers positioned cleanly in open middle-right whitespace
    leg9 = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#2c3e50", markersize=6.8, label="Same-Direction $\\kappa$ Direct (3/16)"),
        Line2D([0], [0], marker="s", color="w", markerfacecolor="#1f618d", markersize=6.5, label="Cross-Plane $2\\omega/3\\omega$ + Anisotropy Scaled (3/16)"),
        Line2D([0], [0], marker="^", color="w", markerfacecolor="#e74c3c", markeredgecolor="#78281f", markersize=7.2, label="Bulk Pellet $\\kappa$ Surrogate (1/16, Caution!)"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="white", markeredgecolor="#2c3e50", markeredgewidth=1.6, markersize=6.5, label="$\\kappa$ Not Measured ($PF$ Only, 9/16)"),
    ]
    ax1.legend(handles=leg9, loc="center right", bbox_to_anchor=(0.99, 0.27), frameon=True, framealpha=0.95, fontsize=6.7)

    # --- Panel (b): Thin-Film Device & Out-of-Plane Benchmarks + Metrology Breakdown ---
    dev_labels = [
        "Tanvir 2024\n(6-leg Ink, ΔT=97.5°C)",
        "Varghese 2019\n(Screen-Print, ΔT=80°C)",
        "Liu 2024\n(W-BST PI, ΔT=60 K)",
        "Shang 2020\n(Ag-BST PI, ΔT=60 K)",
    ]
    dev_vals = [27.0, 18.8, 6.91, 1.40]
    dev_cols = ["#d35400", "#e67e22", "#1f618d", "#5499c7"]

    y_d = np.arange(len(dev_labels))
    ax2.barh(y_d, dev_vals, height=0.52, color=dev_cols, alpha=0.88, edgecolor="white")
    for i, v in enumerate(dev_vals):
        ax2.text(v + 0.6, i, f"{v:.2f} mW/cm²", va="center", fontsize=7.8, fontweight="bold", color="#1f2937")

    ax2.set_yticks(y_d)
    ax2.set_yticklabels(dev_labels, fontsize=7.8)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 36.5)
    ax2.set_ylim(6.7, -0.6)
    ax2.set_xlabel("Verified Flexible TEG Output Power Density (mW/cm²)")
    ax2.set_title("(b) Flexible TEG Output & Cooling / Metrology Benchmarks", loc="left", pad=10)
    ax2.grid(axis="x", linestyle="--", alpha=0.45)

    box_text = (
        "Verified Out-of-Plane, Fabric & Cooling Milestones:\n"
        "• Bulman 2016 (SL Module): q_max = 258 W/cm² (vs. bulk ~10 W/cm²)\n"
        "• Park 2019 (BT/BST SL): Direct out-of-plane ZT = 1.44 (400 K)\n"
        "• Shin 2017 (Fabric Print): Planarized fiberglass fabric ZT = 0.65\n"
        "• Li 2024 (PZT/PVDF/BST): 7-pair ΔT = 11.0 K (net 2.4 K); 1200 bends\n"
        "• Varghese 2019 / Shang 2020: 1000 bends (+3%) / 650 bends (r=5 mm)\n"
        "• Kim 2026 (Lego TEG): Self-healing PDMS/Ag, bend radius ≈ 3 mm"
    )
    ax2.text(
        0.8, 3.85, box_text, fontsize=7.1, color="#1f2937", va="top", ha="left",
        bbox=dict(boxstyle="round,pad=0.52", facecolor="#f4f8fb", edgecolor="#2874a6", lw=1.0),
        linespacing=1.40
    )

    plt.tight_layout(w_pad=1.8)
    plt.savefig(OUT_DIR / "fig9_thin_film_independent_benchmark.png", dpi=300, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    render_fig6()
    render_fig7()
    render_fig8()
    render_fig9()
    print("Generated: fig6, fig7, fig8, fig9 (300 dpi) + provenance CSVs.")
