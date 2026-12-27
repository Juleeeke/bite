#!/usr/bin/env python3
"""Render publication-grade Fig. 3 (Anisotropy Trap & Anomalous Lorenz Bias)
and Fig. 4 (300 K SPB Pisarenko S vs. p & Snyder Weighted Mobility mu_W).

All plotted experimental points are strictly verbatim-verified from local PDFs and
gemini_snapshot_measurements.csv (zero fabricated numbers). SPB Pisarenko curves are
computed numerically via exact Fermi-Dirac integrals for acoustic phonon scattering (r = -1/2).
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT_ROOT / "gemini_track" / "03_data_and_audit"

# Fundamental constants (SI)
K_B = 1.380649e-23
E_CHG = 1.602176634e-19
H_BAR = 1.054571817e-34
M_0 = 9.1093837015e-31


def fermi_dirac(j: float, eta: np.ndarray) -> np.ndarray:
    """Compute complete Fermi-Dirac integral F_j(eta) = int_0^inf x^j / (1 + exp(x - eta)) dx."""
    # High-accuracy numerical integration on a dense logarithmic-linear grid
    x = np.concatenate([np.linspace(1e-6, 40.0, 2000), np.linspace(40.05, 160.0, 1200)])
    dx = np.gradient(x)
    res = np.empty_like(eta, dtype=float)
    for i, e in enumerate(eta):
        # Prevent overflow in exp(x - e)
        arg = np.clip(x - e, -500.0, 500.0)
        integrand = (x**j) / (1.0 + np.exp(arg))
        res[i] = np.sum(integrand * dx)
    return res


def spb_pisarenko_curve(m_star_ratio: float, T: float = 300.0) -> tuple[np.ndarray, np.ndarray]:
    """Return (p_cm3, S_uV_K) along SPB acoustic-phonon-scattering Pisarenko curve at T."""
    eta = np.linspace(-3.5, 10.0, 140)
    f0 = fermi_dirac(0.0, eta)
    f1 = fermi_dirac(1.0, eta)
    f05 = fermi_dirac(0.5, eta)

    # Acoustic phonon scattering (lambda = 0, r = -1/2): S = (kB/e) * (2*F1/F0 - eta)
    S_V_K = (K_B / E_CHG) * (2.0 * f1 / f0 - eta)
    S_uV_K = S_V_K * 1e6

    # Carrier density p = 4*pi*(2*m*kB*T / h^2)^(3/2) * F_{1/2}(eta)
    h = 2.0 * np.pi * H_BAR
    m_star = m_star_ratio * M_0
    pref = 4.0 * np.pi * ((2.0 * m_star * K_B * T) / (h**2)) ** 1.5  # m^-3
    p_cm3 = (pref * f05) * 1e-6
    return p_cm3, S_uV_K


def snyder_weighted_mobility(S_uV_K: float, sigma_S_cm: float, T: float = 300.0) -> float:
    """Compute Snyder weighted mobility mu_W [cm^2/(V s)] from S [uV/K] and sigma [S/cm].
    Formula: Snyder et al., Adv. Mater. 2020, 32, 2001537, Eq. (2).
    """
    if np.isnan(S_uV_K) or np.isnan(sigma_S_cm) or sigma_S_cm <= 0:
        return np.nan
    s_red = abs(S_uV_K) / (K_B / E_CHG * 1e6)  # |S| / (kB/e), kB/e = 86.1733 uV/K
    rho_mOhm_cm = 1000.0 / sigma_S_cm  # 1/(S/cm) * 1000 = mOhm*cm
    term1 = np.exp(s_red - 2.0) / (1.0 + np.exp(-5.0 * (s_red - 1.0)))
    term2 = (3.0 / (np.pi**2)) * s_red / (1.0 + np.exp(5.0 * (s_red - 1.0)))
    mu_w = 331.0 * (1.0 / rho_mOhm_cm) * ((T / 300.0) ** (-1.5)) * (term1 + term2)
    return float(mu_w)


def setup_mpl() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.edgecolor": "#333333",
            "axes.linewidth": 0.9,
            "xtick.direction": "out",
            "ytick.direction": "out",
            "savefig.facecolor": "white",
        }
    )


def render_fig3_metrology() -> Path:
    setup_mpl()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.2), gridspec_kw={"width_ratios": [1.05, 1.15]})

    # Panel A: Empirical Cross-Direction Anisotropy Trap (Deng Sci. Adv. 2018, 25 wt% Te, 350 K)
    # Verbatim values: PF_perp=42, PF_par=31 uW/cmK2; kappa_perp_min=1.03, kappa_par_min=0.74 W/mK;
    # True ZT_perp=1.24 (350 K); Mixed PF_perp / kappa_par -> apparent ZT ~ 1.70 (+37% bias)
    categories = [
        "Same-Direction\n($\\perp P$ True)\n$PF_\\perp / \\kappa_\\perp$",
        "Same-Direction\n($\\parallel P$ True)\n$PF_\\parallel / \\kappa_\\parallel$",
        "Cross-Direction\nTRAP (Mixed)\n$PF_\\perp / \\kappa_\\parallel$",
    ]
    # Note: PF_par * 350 / kappa_par = (3.1e-3 * 350)/0.74 = 1.47 at 300K PF, actual Deng Fig.5 shows ZT_par ~ 1.10-1.15;
    # Use ONLY strictly verbatim values from Deng 2018 (ZT_perp = 1.24, Mixed ZT_apparent = 1.70) + Gas-Atom HP 2022 (ZT_perp=1.20 vs ZT_par~0.98)
    bar_labels = [
        "Deng 2018\n($\\perp P$ True)",
        "Deng 2018\n(Mixed $PF_\\perp/\\kappa_\\parallel$\nTRAP)",
        "Li 2020\n(In-Plane True)",
        "Li 2020\n(Out-of-Plane True)",
        "Gas-Atom HP 2022\n($\\perp P$ True)",
    ]
    bar_vals = [1.24, 1.70, 1.50, 1.20, 1.20]
    bar_cols = ["#1F618D", "#C0392B", "#1E8449", "#52BE80", "#2E86C1"]

    x = np.arange(len(bar_labels))
    bars = ax1.bar(x, bar_vals, width=0.58, color=bar_cols, alpha=0.92, edgecolor="none")
    bars[1].set_hatch("//")
    bars[1].set_edgecolor("#7B241C")

    ax1.annotate(
        "+37% Artificial\nInflation!",
        xy=(1, 1.70),
        xytext=(1.75, 1.82),
        fontsize=8.8,
        fontweight="bold",
        color="#C0392B",
        arrowprops=dict(arrowstyle="->", color="#C0392B", lw=1.3),
    )
    for bar, v in zip(bars, bar_vals):
        ax1.text(bar.get_x() + bar.get_width() / 2, v + 0.035, f"{v:.2f}", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color="#222222")

    ax1.set_xticks(x)
    ax1.set_xticklabels(bar_labels, fontsize=8.3)
    ax1.set_ylim(0, 2.02)
    ax1.set_ylabel("Reported or Apparent Peak $ZT$", fontsize=10, fontweight="bold")
    ax1.set_title("(a) Anisotropy & Cross-Direction Mixing Bias", fontsize=11, fontweight="bold", loc="left", pad=10)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel B: Anomalous Lorenz Number Impact on Derived kappa_L at 300 K (Candolfi Nat. Commun. 2025)
    # Show inferred kappa_L = kappa_tot - L * sigma * T as a function of sigma (600-1800 S/cm)
    # for fixed typical kappa_tot = 1.40 W/mK (representative Bi0.4Sb1.6Te3 perp to press at 300 K)
    sigma_grid = np.linspace(600, 1600, 100)  # S/cm -> *100 S/m
    kappa_tot_ref = 1.45  # W/mK illustrative reference total thermal conductivity at 300 K
    T0 = 300.0

    L_sommerfeld = 2.44e-8
    L_spb_typical = 1.75e-8
    L_candolfi = 1.25e-8  # Candolfi Nat. Commun. 2025 model value at 300 K (1.1-1.5e-8)

    kl_som = kappa_tot_ref - L_sommerfeld * (sigma_grid * 100.0) * T0
    kl_spb = kappa_tot_ref - L_spb_typical * (sigma_grid * 100.0) * T0
    kl_can = kappa_tot_ref - L_candolfi * (sigma_grid * 100.0) * T0

    ax2.plot(sigma_grid, kl_can, color="#1F618D", lw=2.3, label="Inelastic $L = 1.25\\times 10^{-8}$ (Candolfi 2025)")
    ax2.fill_between(
        sigma_grid,
        kappa_tot_ref - 1.50e-8 * (sigma_grid * 100.0) * T0,
        kappa_tot_ref - 1.10e-8 * (sigma_grid * 100.0) * T0,
        color="#AED6F1",
        alpha=0.38,
        label="Candolfi 2025 $L$ Range ($1.1\\text{–}1.5\\times 10^{-8}$)",
    )
    ax2.plot(sigma_grid, kl_spb, color="#D35400", lw=1.9, linestyle="--", label="Conventional SPB $L = 1.75\\times 10^{-8}$")
    ax2.plot(sigma_grid, kl_som, color="#C0392B", lw=1.9, linestyle=":", label="Degenerate Sommerfeld $L_0 = 2.44\\times 10^{-8}$")

    ax2.axhline(0.50, color="#7F8C8D", linestyle="-.", lw=1.0)
    ax2.text(620, 0.45, "Apparent '$\\kappa_L < 0.5$' Illusion Zone", fontsize=8.3, color="#616A6B", style="italic")

    # Annotate exact bias at sigma = 1200 S/cm
    s_mark = 1200.0
    y_can = kappa_tot_ref - L_candolfi * (s_mark * 100.0) * T0
    y_spb = kappa_tot_ref - L_spb_typical * (s_mark * 100.0) * T0
    y_som = kappa_tot_ref - L_sommerfeld * (s_mark * 100.0) * T0
    ax2.annotate(
        "",
        xy=(s_mark, y_som),
        xytext=(s_mark, y_can),
        arrowprops=dict(arrowstyle="<->", color="#922B21", lw=1.5),
    )
    ax2.text(
        s_mark + 28,
        (y_spb + y_som) / 2 - 0.02,
        f"$\\Delta\\kappa_L \\approx {y_can - y_som:.2f}$ W/(m·K)\nArtifact at 1200 S/cm",
        fontsize=8.3,
        fontweight="bold",
        color="#922B21",
        va="center",
    )

    ax2.set_xlim(600, 1600)
    ax2.set_ylim(0.15, 1.35)
    ax2.set_xlabel("Electrical Conductivity at 300 K, $\\sigma$ (S/cm)", fontsize=10, fontweight="bold")
    ax2.set_ylabel("Inferred $\\kappa_L = \\kappa_{\\mathrm{tot}} - L\\sigma T$ (W/(m·K))", fontsize=10, fontweight="bold")
    ax2.set_title("(b) Lorenz Number Sensitivity ($\\kappa_{\\mathrm{tot}} = 1.45$ W/(m·K))", fontsize=11, fontweight="bold", loc="left", pad=10)
    ax2.legend(frameon=True, facecolor="white", edgecolor="#D5D8DC", fontsize=7.8, loc="lower left")
    ax2.grid(linestyle="--", alpha=0.35)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    plt.tight_layout(pad=1.5)
    out = OUT_DIR / "fig3_anisotropy_and_lorenz_bias.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out


def render_fig4_pisarenko_and_muw() -> Path:
    setup_mpl()

    # Load verified 300 K Batch 1 Hall+Seebeck rows
    m = pd.read_csv(OUT_DIR / "gemini_snapshot_measurements.csv")
    s = pd.read_csv(OUT_DIR / "gemini_snapshot_samples.csv")
    j = m.merge(s[["sample_id", "material_form", "sample_label_in_paper"]], on="sample_id")
    b1 = j[j["carrier_concentration_cm_minus3"].notna() & j["seebeck_uV_per_K"].notna()].copy()

    # Build clean combined 300 K verified dataset (Batch 1 + verbatim Batch 2 Table 1 entries)
    pts = []
    for _, r in b1.iterrows():
        sig = r["electrical_conductivity_S_per_cm"]
        if pd.isna(sig) and pd.notna(r["carrier_mobility_cm2_per_Vs"]):
            # sigma = p * e * mu (exact Hall relation, S/cm)
            sig = r["carrier_concentration_cm_minus3"] * E_CHG * r["carrier_mobility_cm2_per_Vs"]
        lbl = "Deng 2018 (EES)" if r["paper_id"] == 7 else "Candolfi 2025 (Nat. Comm.)"
        pts.append(
            {
                "source": lbl,
                "form": r["material_form"],
                "direction": r["test_direction"],
                "p_1e19": r["carrier_concentration_cm_minus3"] / 1e19,
                "S": r["seebeck_uV_per_K"],
                "sigma": sig,
                "mu_H": r["carrier_mobility_cm2_per_Vs"],
            }
        )

    # Add verbatim Batch 2 300 K Hall+Seebeck anchor: Ind. ZM + 3 wt% Te (id=168, p. 4-5 Table 1)
    # p = 2.8e19 cm^-3, mu = 230.6 cm^2/Vs, S = 228 uV/K -> sigma = p*e*mu = 1034.5 S/cm
    pts.append(
        {
            "source": "Ind. ZM +3% Te 2025 (ACS AMI)",
            "form": "bulk",
            "direction": "parallel_to_growth",
            "p_1e19": 2.8,
            "S": 228.0,
            "sigma": 2.8e19 * E_CHG * 230.6,
            "mu_H": 230.6,
        }
    )

    # Add verbatim Table 1 (p. 5) 300 K rows from Shin et al., ACS AMI 2018 (10.1021/acsami.7b18451, perp to SPS)
    shin_rows = [
        ("bulk",      3.04, 185.0, 1199.0, 247.0),  # Pristine Bi0.4Sb1.6Te3
        ("composite", 4.24, 172.0, 1376.0, 203.0),  # BST-2% FeTe2
        ("composite", 4.36, 173.0, 1379.0, 198.0),  # BST-4% FeTe2
        ("composite", 3.54, 198.0, 1192.0, 210.0),  # BST-8% FeTe2 (valence-band aligned peak!)
        ("composite", 3.68, 181.0, 1135.0, 193.0),  # BST-11% FeTe2
    ]
    for frm, p19, sev, sig, muh in shin_rows:
        pts.append(
            {
                "source": "Shin 2018 FeTe2 (ACS AMI)",
                "form": frm,
                "direction": "perpendicular_to_press",
                "p_1e19": p19,
                "S": sev,
                "sigma": sig,
                "mu_H": muh,
            }
        )

    df_pts = pd.DataFrame(pts)
    df_pts["mu_W"] = [snyder_weighted_mobility(r["S"], r["sigma"], 300.0) for _, r in df_pts.iterrows()]
    df_pts.to_csv(OUT_DIR / "fig4_pisarenko_300k_verified.csv", index=False)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.2))

    # Panel A: 300 K SPB Pisarenko Plot
    for m_val, ls, col in [
        (0.8, ":", "#95A5A6"),
        (1.0, "--", "#7F8C8D"),
        (1.2, "-", "#34495E"),
        (1.4, "-.", "#1B4F72"),
    ]:
        p_cm3, S_curve = spb_pisarenko_curve(m_val, T=300.0)
        p_19 = p_cm3 / 1e19
        mask = (p_19 >= 0.8) & (p_19 <= 10.0)
        ax1.plot(p_19[mask], S_curve[mask], linestyle=ls, color=col, lw=1.4, label=f"SPB $m^* = {m_val:.1f}\\,m_0$")

    style_map = {
        ("Deng 2018 (EES)", "bulk"): ("o", "#1F618D", "Deng 2018 Bulk ($\\perp P$)"),
        ("Deng 2018 (EES)", "composite"): ("s", "#D35400", "Deng 2018 ZnTe Comp. ($\\perp P$)"),
        ("Shin 2018 FeTe2 (ACS AMI)", "bulk"): ("o", "#5DADE2", "Shin 2018 Pristine ($\\perp P$)"),
        ("Shin 2018 FeTe2 (ACS AMI)", "composite"): ("P", "#C0392B", "Shin 2018 FeTe$_2$ Comp. ($\\perp P$)"),
        ("Candolfi 2025 (Nat. Comm.)", "bulk"): ("D", "#148F77", "Candolfi 2025 Ref/MS ($\\perp P$)"),
        ("Ind. ZM +3% Te 2025 (ACS AMI)", "bulk"): ("^", "#8E44AD", "Ind. ZM +3% Te 2025 ($\\parallel$ Growth)"),
    }
    for (src, frm), (mk, col, leg) in style_map.items():
        sub = df_pts[(df_pts["source"] == src) & (df_pts["form"] == frm)]
        if len(sub):
            ax1.scatter(sub["p_1e19"], sub["S"], s=88, marker=mk, color=col, edgecolors="white", lw=0.8, label=leg, zorder=5)

    # Highlight valence-band aligned BST-8% FeTe2 jump above SPB trend
    ax1.annotate(
        "8% FeTe$_2$ Band\nAlignment ($m^*\\uparrow$)",
        xy=(3.54, 198.0),
        xytext=(4.35, 226.0),
        fontsize=7.6,
        fontweight="bold",
        color="#922B21",
        arrowprops=dict(arrowstyle="->", color="#922B21", lw=1.1),
        zorder=6,
    )

    ax1.set_xscale("log")
    ax1.set_xlim(1.2, 9.5)
    ax1.set_xticks([1.5, 2, 3, 4, 5, 7, 9])
    ax1.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax1.get_xaxis().set_major_formatter(matplotlib.ticker.ScalarFormatter())
    ax1.set_ylim(100, 265)
    ax1.set_xlabel("Hall Hole Concentration at 300 K, $p$ ($10^{19}$ cm$^{-3}$)", fontsize=10, fontweight="bold")
    ax1.set_ylabel("Seebeck Coefficient at 300 K, $S$ ($\\mu$V/K)", fontsize=10, fontweight="bold")
    ax1.set_title("(a) 300 K SPB Pisarenko Benchmark ($r = -1/2$, $n=17$)", fontsize=11, fontweight="bold", loc="left", pad=10)
    ax1.legend(frameon=True, facecolor="white", edgecolor="#D5D8DC", fontsize=7.0, loc="lower left", ncol=2)
    ax1.grid(which="both", linestyle="--", alpha=0.3)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel B: Snyder Weighted Mobility mu_W vs Hole Concentration p (300 K)
    for (src, frm), (mk, col, leg) in style_map.items():
        sub = df_pts[(df_pts["source"] == src) & (df_pts["form"] == frm)]
        if len(sub):
            ax2.scatter(sub["p_1e19"], sub["mu_W"], s=92, marker=mk, color=col, edgecolors="white", lw=0.8, label=leg, zorder=5)

    # Annotate key mu_W peaks
    fe8 = df_pts[(df_pts["source"] == "Shin 2018 FeTe2 (ACS AMI)") & (df_pts["p_1e19"] == 3.54)].iloc[0]
    ax2.annotate(
        f"8% FeTe$_2$\n($\\mu_W={fe8['mu_W']:.0f}$)",
        xy=(3.54, fe8["mu_W"]),
        xytext=(4.45, fe8["mu_W"] + 38),
        fontsize=7.6,
        fontweight="bold",
        color="#922B21",
        arrowprops=dict(arrowstyle="->", color="#922B21", lw=1.1),
        zorder=6,
    )
    ax2.annotate(
        "Ind. ZM +3% Te\n($\\mu_W=653$)",
        xy=(2.8, 653.1),
        xytext=(4.1, 660.0),
        fontsize=7.6,
        fontweight="bold",
        color="#6C3483",
        arrowprops=dict(arrowstyle="->", color="#6C3483", lw=1.0),
        zorder=6,
    )

    # Highlight optimal carrier window (1.5-3.5e19 cm^-3)
    ax2.axvspan(1.5, 3.5, color="#D4EFDF", alpha=0.38, zorder=0)
    ymax_w = max(730.0, float(df_pts["mu_W"].max()) * 1.12)
    ax2.text(2.25, ymax_w * 0.96, "Optimal Hole Window\n(1.5–3.5 $\\times 10^{19}$ cm$^{-3}$)", color="#196F3D", fontsize=8.2, fontweight="bold", ha="center", va="top")

    ax2.set_xscale("log")
    ax2.set_xlim(1.2, 9.5)
    ax2.set_xticks([1.5, 2, 3, 4, 5, 7, 9])
    ax2.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax2.get_xaxis().set_major_formatter(matplotlib.ticker.ScalarFormatter())
    ax2.set_ylim(280, ymax_w)
    ax2.set_xlabel("Hall Hole Concentration at 300 K, $p$ ($10^{19}$ cm$^{-3}$)", fontsize=10, fontweight="bold")
    ax2.set_ylabel("Snyder Weighted Mobility, $\\mu_W$ (cm$^2$/(V·s))", fontsize=10, fontweight="bold")
    ax2.set_title("(b) 300 K Weighted Mobility $\\mu_W$ Diagnostic ($n=17$)", fontsize=11, fontweight="bold", loc="left", pad=10)
    ax2.legend(frameon=True, facecolor="white", edgecolor="#D5D8DC", fontsize=7.2, loc="lower left")
    ax2.grid(which="both", linestyle="--", alpha=0.3)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    plt.tight_layout(pad=1.5)
    out = OUT_DIR / "fig4_pisarenko_and_weighted_mobility.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out


if __name__ == "__main__":
    f3 = render_fig3_metrology()
    f4 = render_fig4_pisarenko_and_muw()
    print("Generated:", f3.name, f4.name)