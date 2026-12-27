#!/usr/bin/env python3
"""
Master Relational Builder, Orthogonal 4-Field Physics Validator, Hierarchical Paired Meta-Analysis,
Dual-Regime Degeneracy-Aware Lorenz Stress Test + WF Error Propagation, Outlier-Trimmed &
Axis-Matched Baseline Audit, Optimal-Dose Monte Carlo + Zero-Cliff Caliper Sensitivity,
Multivariable Cp Confounding + BH-FDR, Primary-Pair Weighted-Mobility vs r_H SPB Audit,
Protocol-Restored Mechanism Evidence Grader, and Exact PRISMA/Publisher Provenance Auditor (v2.0).
"""

from __future__ import annotations

import json
import math
import platform
import sqlite3
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import scipy
from scipy import integrate, optimize, stats

ROOT = Path("/Users/juleyau/code/综述/gemini_track/06_nc_audit_article")
REPO_ROOT = Path("/Users/juleyau/code/综述")
SCRATCH = ROOT / "scratch_extracts"
DATA = ROOT / "data"
DATA.mkdir(parents=True, exist_ok=True)

KB_OVER_E_UV = 86.17333262  # uV/K
KB = 1.380649e-23
E_CHG = 1.602176634e-19
H_PL = 6.62607015e-34
M_E = 9.1093837015e-31

CAHILL_LIMIT_W_MK = 0.31  # Harmonized amorphous minimum for Bi0.5Sb1.5Te3 (v_L=2800, v_T=1600 m/s, n=2.9e28 m^-3)
PREPRINT_AUTHOR_PAPERS = {
    222: "arXiv_preprint_copy",
    199: "arXiv_preprint_copy",
    8: "author_manuscript_copy",
}


# ---------------------------------------------------------------------------
# Exact Fermi-Dirac SPB & Snyder Weighted Mobility Functions
# ---------------------------------------------------------------------------
def fermi_dirac(j: float, eta: float) -> float:
    """Exact Fermi-Dirac integral F_j(eta) = int_0^inf x^j / (1 + exp(x - eta)) dx."""
    def integrand(x: float) -> float:
        arg = x - eta
        if arg > 500:
            return 0.0
        return (x ** j) / (1.0 + math.exp(arg))
    val, _ = integrate.quad(integrand, 0.0, max(50.0, eta + 45.0), limit=200)
    return float(val)


def spb_seebeck(eta: float) -> float:
    """Exact acoustic-phonon (r = -1/2) SPB Seebeck coefficient in uV/K."""
    return KB_OVER_E_UV * (2.0 * fermi_dirac(1.0, eta) / fermi_dirac(0.0, eta) - eta)


def spb_hall_factor(eta: float) -> float:
    """Exact acoustic-phonon (r = -1/2) Hall factor r_H(eta) in [1.0, 3*pi/8 ≈ 1.178]."""
    f_half = fermi_dirac(0.5, eta)
    f_mhalf = fermi_dirac(-0.5, eta)
    f0 = fermi_dirac(0.0, eta)
    return float(0.75 * f_half * f_mhalf / (f0 * f0))


def spb_lorenz_1e8(eta: float) -> float:
    """Exact acoustic-phonon SPB Lorenz number in 10^-8 W*Ohm/K^2."""
    f0 = fermi_dirac(0.0, eta)
    f1 = fermi_dirac(1.0, eta)
    f2 = fermi_dirac(2.0, eta)
    l_dimless = 3.0 * f2 / f0 - (2.0 * f1 / f0) ** 2
    return float(((KB / E_CHG) ** 2) * l_dimless * 1e8)


def solve_eta_from_seebeck(S_uV_K: float | None) -> float | None:
    if S_uV_K is None or (isinstance(S_uV_K, float) and np.isnan(S_uV_K)) or abs(S_uV_K) <= 15.0 or abs(S_uV_K) > 600.0:
        return None
    try:
        return float(optimize.brentq(lambda e: spb_seebeck(e) - abs(S_uV_K), -8.0, 25.0))
    except Exception:
        return None


def sample_spb_lorenz_1e8(S_uV_K: float | None, fallback: float = 1.65) -> float:
    """Sample-specific elastic acoustic-phonon SPB Lorenz number solved directly from |S|."""
    eta = solve_eta_from_seebeck(S_uV_K)
    if eta is None:
        return fallback
    return round(spb_lorenz_1e8(eta), 4)


def compute_spb_mstar(S_uV_K: float | None, p_H_1e19: float | None, T_K: float = 300.0, use_exact_rH: bool = True) -> tuple[float | None, float | None]:
    """Compute SPB m*/m0 under r_H=1.0 vs exact acoustic-phonon r_H(eta)."""
    eta = solve_eta_from_seebeck(S_uV_K)
    if eta is None or p_H_1e19 is None or np.isnan(p_H_1e19) or p_H_1e19 <= 0:
        return None, None
    rH = spb_hall_factor(eta) if use_exact_rH else 1.0
    p_m3 = p_H_1e19 * 1e25
    f_half = fermi_dirac(0.5, eta)
    m_star = (H_PL ** 2 / (2.0 * KB * T_K)) * ((p_m3 * rH) / (4.0 * math.pi * f_half)) ** (2.0 / 3.0)
    return float(m_star / M_E), float(rH)


def snyder_weighted_mobility(S_uV_K: float | None, sigma_S_cm: float | None, T_K: float = 300.0) -> float | None:
    """Snyder et al. (Adv. Mater. 2020) analytic Hall-independent weighted mobility in cm^2/(V*s)."""
    if S_uV_K is None or sigma_S_cm is None or np.isnan(S_uV_K) or np.isnan(sigma_S_cm):
        return None
    if sigma_S_cm <= 0 or abs(S_uV_K) < 10.0:
        return None
    S_r = abs(S_uV_K) / KB_OVER_E_UV
    sigma_SI = sigma_S_cm * 100.0
    pref = (3.0 * (H_PL ** 3) * sigma_SI) / (16.0 * math.pi * E_CHG * ((2.0 * M_E * KB * T_K) ** 1.5))
    term1 = math.exp(S_r - 2.0) / (1.0 + math.exp(-5.0 * (S_r - 1.0)))
    term2 = (3.0 / (math.pi ** 2)) * S_r / (1.0 + math.exp(5.0 * (S_r - 1.0)))
    mu_w_SI = pref * (term1 + term2)
    return float(mu_w_SI * 1e4)


# ---------------------------------------------------------------------------
# Orthogonal 4-Field Physics & Direction Validator (v2.0 — Fixing R1-M3, R2-m7)
# ---------------------------------------------------------------------------
def validate_measurement_row(
    S: float | None,
    sigma: float | None,
    PF: float | None,
    kappa_tot: float | None,
    kappa_e: float | None,
    kappa_L: float | None,
    zT: float | None,
    T_K: float | None,
    elec_dir: str,
    therm_dir: str,
    lorenz_1e8: float | None,
    lorenz_model: str,
    extraction_method: str,
    paper_id: int,
) -> dict[str, Any]:
    """
    Orthogonal 4-field validator separating:
      1. algebraic_status: pass_checked | warning_diff | fail_algebraic | not_checkable
      2. direction_status: codirectional | unspecified | cross_direction_fail
      3. plausibility_status: normal | sub_cahill_lt031 | inelastic_L_measured | anomalous_L_assumed
      4. source_anomaly_flag: none | arXiv_preprint_copy | author_manuscript_copy | inter_panel_diff_9pct
    Plus composite physics_check_status for backwards-compatible 4-state reporting.
    """
    tol_pass = 0.08 if extraction_method in ("fig_visual_read", "mixed_text_fig") else 0.05
    tol_fail = 0.12 if extraction_method in ("fig_visual_read", "mixed_text_fig") else 0.10

    checks_run = 0
    alg_fails: list[str] = []
    alg_warns: list[str] = []
    plaus_flags: list[str] = []
    derived: dict[str, float | None] = {
        "pf_calc": None,
        "pf_rel_diff": None,
        "zt_calc": None,
        "zt_rel_diff": None,
        "kappa_e_calc_Lrep": None,
        "kappa_L_calc_Lrep": None,
        "L_spb_sample_1e8": None,
        "mu_W_calc": None,
    }

    if S is not None and not np.isnan(S):
        eta = solve_eta_from_seebeck(S)
        if eta is not None:
            derived["L_spb_sample_1e8"] = round(spb_lorenz_1e8(eta), 4)

    # Field 2: Direction status (strictly orthogonal to arithmetic!)
    known_dirs = {"perp_press", "par_press", "par_growth", "perp_growth"}
    if elec_dir in known_dirs and therm_dir in known_dirs and elec_dir != therm_dir:
        direction_status = "cross_direction_fail"
    elif elec_dir in known_dirs and therm_dir in known_dirs and elec_dir == therm_dir:
        direction_status = "codirectional"
    else:
        direction_status = "unspecified"

    # Field 1: Pure algebraic cross-checks
    pf_eff = PF
    if S is not None and sigma is not None and not (np.isnan(S) or np.isnan(sigma)):
        pf_calc = (S ** 2) * sigma * 1e-6
        derived["pf_calc"] = round(pf_calc, 3)
        if PF is not None and not np.isnan(PF) and PF > 0:
            checks_run += 1
            rel = abs(PF - pf_calc) / PF
            derived["pf_rel_diff"] = round(rel, 4)
            if rel > tol_fail:
                alg_fails.append(f"PF_MISMATCH: rep={PF:.2f} vs S2sigma={pf_calc:.2f} ({rel*100:.1f}%)")
            elif rel > tol_pass:
                alg_warns.append(f"PF_ROUNDING_DIFF: rep={PF:.2f} vs S2sigma={pf_calc:.2f} ({rel*100:.1f}%)")
        else:
            pf_eff = pf_calc

    if pf_eff is not None and kappa_tot is not None and T_K is not None:
        if not any(np.isnan(v) for v in (pf_eff, kappa_tot, T_K)) and kappa_tot > 0:
            zt_calc = pf_eff * 1e-4 * T_K / kappa_tot
            derived["zt_calc"] = round(zt_calc, 4)
            if zT is not None and not np.isnan(zT) and zT > 0:
                checks_run += 1
                rel = abs(zT - zt_calc) / zT
                derived["zt_rel_diff"] = round(rel, 4)
                if rel > tol_fail:
                    alg_fails.append(f"ZT_MISMATCH: rep={zT:.3f} vs PF*T/k={zt_calc:.3f} ({rel*100:.1f}%)")
                elif rel > tol_pass:
                    alg_warns.append(f"ZT_ROUNDING_DIFF: rep={zT:.3f} vs PF*T/k={zt_calc:.3f} ({rel*100:.1f}%)")

    if sigma is not None and T_K is not None and kappa_tot is not None:
        if not any(np.isnan(v) for v in (sigma, T_K, kappa_tot)):
            L_use = lorenz_1e8 if (lorenz_1e8 is not None and not np.isnan(lorenz_1e8)) else None
            if L_use is None and derived["L_spb_sample_1e8"] is not None:
                L_use = derived["L_spb_sample_1e8"]
            if L_use is not None:
                ke_calc = (L_use * 1e-8) * (sigma * 100.0) * T_K
                kL_calc = kappa_tot - ke_calc
                derived["kappa_e_calc_Lrep"] = round(ke_calc, 4)
                derived["kappa_L_calc_Lrep"] = round(kL_calc, 4)
                if lorenz_1e8 is not None and not np.isnan(lorenz_1e8):
                    checks_run += 1
                    if ke_calc >= kappa_tot:
                        alg_fails.append(
                            f"NEGATIVE_KAPPA_L: L={lorenz_1e8:.3f}e-8 gives ke={ke_calc:.3f} >= ktot={kappa_tot:.3f}"
                        )
                    elif kL_calc < CAHILL_LIMIT_W_MK:
                        plaus_flags.append(f"SUB_CAHILL_CALC_KL: kL_calc={kL_calc:.3f} < {CAHILL_LIMIT_W_MK} W/(m*K)")
                    if lorenz_model == "14T_direct":
                        plaus_flags.append(f"INELASTIC_L_MEASURED: direct 14T L={lorenz_1e8:.2f}e-8")
                    elif lorenz_1e8 < 1.45 or lorenz_1e8 > 2.50:
                        plaus_flags.append(f"ANOMALOUS_LORENZ_ASSUMED: L={lorenz_1e8:.2f}e-8 outside elastic SPB [1.45, 2.50]")

    if kappa_e is not None and kappa_L is not None and kappa_tot is not None:
        if not any(np.isnan(v) for v in (kappa_e, kappa_L, kappa_tot)) and kappa_tot > 0:
            checks_run += 1
            rel = abs((kappa_e + kappa_L) - kappa_tot) / kappa_tot
            if rel > tol_fail:
                alg_fails.append(f"KAPPA_SUM_MISMATCH: ke+kL={kappa_e+kappa_L:.3f} vs ktot={kappa_tot:.3f}")
            elif rel > tol_pass:
                alg_warns.append(f"KAPPA_SUM_DIFF: ke+kL={kappa_e+kappa_L:.3f} vs ktot={kappa_tot:.3f}")

    if kappa_L is not None and not np.isnan(kappa_L) and kappa_L < CAHILL_LIMIT_W_MK:
        plaus_flags.append(f"REPORTED_KL_SUB_CAHILL: kL_rep={kappa_L:.3f} < {CAHILL_LIMIT_W_MK} W/(m*K)")

    if S is not None and sigma is not None and T_K is not None:
        if not any(np.isnan(v) for v in (S, sigma, T_K)):
            mw = snyder_weighted_mobility(S, sigma, T_K)
            if mw is not None:
                derived["mu_W_calc"] = round(mw, 2)

    if alg_fails:
        algebraic_status = "fail_algebraic"
    elif checks_run == 0:
        algebraic_status = "not_checkable"
    elif alg_warns:
        algebraic_status = "warning_diff"
    else:
        algebraic_status = "pass_checked"

    if any("SUB_CAHILL" in x for x in plaus_flags):
        plausibility_status = "sub_cahill_lt031"
    elif any("INELASTIC_L_MEASURED" in x for x in plaus_flags):
        plausibility_status = "inelastic_L_measured"
    elif any("ANOMALOUS_LORENZ_ASSUMED" in x for x in plaus_flags):
        plausibility_status = "anomalous_L_assumed"
    else:
        plausibility_status = "normal"

    source_anomaly_flag = PREPRINT_AUTHOR_PAPERS.get(paper_id, "none")
    if paper_id == 202 and alg_warns:
        source_anomaly_flag = "inter_panel_diff_9pct"

    # Composite 4-state status (note: inelastic_L_measured on Candolfi 2025 is NOT a warning!)
    fails_all = list(alg_fails)
    if direction_status == "cross_direction_fail":
        fails_all.append(f"CROSS_DIRECTION_MIXING: elec={elec_dir} != therm={therm_dir}")
    warns_all = list(alg_warns)
    if direction_status == "unspecified":
        warns_all.append(f"DIRECTION_UNSPECIFIED: elec={elec_dir}, therm={therm_dir}")
    for pf in plaus_flags:
        if not pf.startswith("INELASTIC_L_MEASURED"):
            warns_all.append(pf)

    if fails_all:
        composite = "fail"
    elif checks_run == 0:
        composite = "not_checkable"
    elif warns_all:
        composite = "warning"
    else:
        composite = "pass_checked"

    return {
        "physics_check_status": composite,
        "algebraic_status": algebraic_status,
        "direction_status": direction_status,
        "plausibility_status": plausibility_status,
        "source_anomaly_flag": source_anomaly_flag,
        "checks_run": checks_run,
        "fails": fails_all,
        "warnings": warns_all,
        "plausibility_notes": plaus_flags,
        "derived": derived,
    }


# ---------------------------------------------------------------------------
# Statistical Meta-Analysis Helpers (v2.0 — BCa + HKSJ/t + Variance Grid)
# ---------------------------------------------------------------------------
def cluster_bootstrap_mean(values: np.ndarray, clusters: np.ndarray, n_boot: int = 10000, seed: int = 42) -> dict[str, Any]:
    """Paper-averaged mean with BCa & percentile bootstrap 95% CIs, exact t/HKSJ CI, and MC SE.
    Suppresses inferential CIs when n_papers <= 3 (reporting individual study values instead)."""
    rng = np.random.default_rng(seed)
    uniq = np.unique(clusters)
    paper_means = np.array([values[clusters == c].mean() for c in uniq], dtype=float)
    n_p = len(uniq)
    pt_est = float(paper_means.mean()) if n_p > 0 else np.nan
    med = float(np.median(paper_means)) if n_p > 0 else np.nan

    if n_p <= 3:
        return {
            "mean": round(pt_est, 4) if n_p else None,
            "pct_equiv": round((math.exp(pt_est) - 1.0) * 100.0, 1) if n_p else None,
            "ci_suppressed_small_n": True,
            "individual_values_lnR": [round(float(x), 4) for x in sorted(paper_means)],
            "individual_values_pct": [round((math.exp(float(x)) - 1.0) * 100.0, 1) for x in sorted(paper_means)],
            "ci_lo": None, "ci_hi": None, "pct_lo": None, "pct_hi": None,
            "bca_lo": None, "bca_hi": None, "bca_pct_lo": None, "bca_pct_hi": None,
            "t_ci_lo": None, "t_ci_hi": None, "t_pct_lo": None, "t_pct_hi": None,
            "boot_mc_se": None,
            "median": round(med, 4) if n_p else None,
            "median_pct": round((math.exp(med) - 1.0) * 100.0, 1) if n_p else None,
            "iqr_lo": round(float(np.percentile(paper_means, 25)), 4) if n_p else None,
            "iqr_hi": round(float(np.percentile(paper_means, 75)), 4) if n_p else None,
            "n_papers": int(n_p), "n_pairs": int(len(values)),
        }

    # Percentile bootstrap
    draws = rng.integers(0, n_p, size=(n_boot, n_p))
    boot_means = paper_means[draws].mean(axis=1)
    p_lo, p_hi = np.percentile(boot_means, [2.5, 97.5])
    boot_se = float(np.std(boot_means, ddof=1))
    mc_se_mean = boot_se / math.sqrt(n_boot)

    # Exact BCa bootstrap via scipy.stats.bootstrap
    try:
        bca_res = stats.bootstrap(
            (paper_means,), np.mean, n_resamples=n_boot, confidence_level=0.95,
            method="BCa", random_state=np.random.default_rng(seed + 1),
        )
        b_lo = float(bca_res.confidence_interval.low)
        b_hi = float(bca_res.confidence_interval.high)
        if np.isnan(b_lo) or np.isnan(b_hi):
            b_lo, b_hi = float(p_lo), float(p_hi)
    except Exception:
        b_lo, b_hi = float(p_lo), float(p_hi)

    # Exact t-distribution (HKSJ for equal-weight studies) 95% CI
    se_emp = float(np.std(paper_means, ddof=1) / math.sqrt(n_p))
    t_crit = float(stats.t.ppf(0.975, df=n_p - 1))
    t_lo, t_hi = pt_est - t_crit * se_emp, pt_est + t_crit * se_emp

    return {
        "mean": round(pt_est, 4),
        "pct_equiv": round((math.exp(pt_est) - 1.0) * 100.0, 1),
        "ci_suppressed_small_n": False,
        "ci_lo": round(float(b_lo), 4),
        "ci_hi": round(float(b_hi), 4),
        "pct_lo": round((math.exp(float(b_lo)) - 1.0) * 100.0, 1),
        "pct_hi": round((math.exp(float(b_hi)) - 1.0) * 100.0, 1),
        "perc_lo": round(float(p_lo), 4),
        "perc_hi": round(float(p_hi), 4),
        "perc_pct_lo": round((math.exp(float(p_lo)) - 1.0) * 100.0, 1),
        "perc_pct_hi": round((math.exp(float(p_hi)) - 1.0) * 100.0, 1),
        "t_ci_lo": round(t_lo, 4),
        "t_ci_hi": round(t_hi, 4),
        "t_pct_lo": round((math.exp(t_lo) - 1.0) * 100.0, 1),
        "t_pct_hi": round((math.exp(t_hi) - 1.0) * 100.0, 1),
        "se_emp": round(se_emp, 4),
        "boot_mc_se": round(mc_se_mean, 5),
        "median": round(med, 4),
        "median_pct": round((math.exp(med) - 1.0) * 100.0, 1),
        "iqr_lo": round(float(np.percentile(paper_means, 25)), 4),
        "iqr_hi": round(float(np.percentile(paper_means, 75)), 4),
        "iqr_pct_lo": round((math.exp(float(np.percentile(paper_means, 25))) - 1.0) * 100.0, 1),
        "iqr_pct_hi": round((math.exp(float(np.percentile(paper_means, 75))) - 1.0) * 100.0, 1),
        "n_papers": int(n_p),
        "n_pairs": int(len(values)),
    }


def dersimonian_laird(y: np.ndarray, vi: np.ndarray) -> dict[str, Any]:
    """DerSimonian-Laird random-effects pooled estimator with HKSJ t-interval, Q, df, tau^2, I^2.
    Suppresses I^2 and CIs when k <= 3."""
    k = len(y)
    if k <= 3:
        m = float(np.mean(y)) if k > 0 else np.nan
        return {
            "mu_re": round(m, 4) if k > 0 else None,
            "pct_re": round((math.exp(m) - 1.0) * 100.0, 1) if k > 0 else None,
            "suppressed_small_k": True,
            "k": int(k), "df": int(max(0, k - 1)),
            "se_re": None, "ci_lo": None, "ci_hi": None, "pct_lo": None, "pct_hi": None,
            "hksj_lo": None, "hksj_hi": None, "hksj_pct_lo": None, "hksj_pct_hi": None,
            "tau2": None, "I2_pct": None, "Q": None,
        }
    w = 1.0 / vi
    mu_fe = float(np.sum(w * y) / np.sum(w))
    Q = float(np.sum(w * ((y - mu_fe) ** 2)))
    c = float(np.sum(w) - np.sum(w ** 2) / np.sum(w))
    tau2 = max(0.0, (Q - (k - 1)) / c) if c > 0 else 0.0
    w_re = 1.0 / (vi + tau2)
    mu_re = float(np.sum(w_re * y) / np.sum(w_re))
    se_re = float(math.sqrt(1.0 / np.sum(w_re)))
    # Hartung-Knapp-Sidik-Jonkman (HKSJ) variance adjustment with t_{k-1}
    q_hksj = float(np.sum(w_re * ((y - mu_re) ** 2)) / (k - 1))
    se_hksj = float(math.sqrt(max(1.0, q_hksj) / np.sum(w_re)))
    t_crit = float(stats.t.ppf(0.975, df=k - 1))
    I2 = max(0.0, (Q - (k - 1)) / Q * 100.0) if Q > 0 else 0.0
    return {
        "mu_re": round(mu_re, 4),
        "se_re": round(se_re, 4),
        "suppressed_small_k": False,
        "ci_lo": round(mu_re - 1.96 * se_re, 4),
        "ci_hi": round(mu_re + 1.96 * se_re, 4),
        "pct_re": round((math.exp(mu_re) - 1.0) * 100.0, 1),
        "pct_lo": round((math.exp(mu_re - 1.96 * se_re) - 1.0) * 100.0, 1),
        "pct_hi": round((math.exp(mu_re + 1.96 * se_re) - 1.0) * 100.0, 1),
        "hksj_lo": round(mu_re - t_crit * se_hksj, 4),
        "hksj_hi": round(mu_re + t_crit * se_hksj, 4),
        "hksj_pct_lo": round((math.exp(mu_re - t_crit * se_hksj) - 1.0) * 100.0, 1),
        "hksj_pct_hi": round((math.exp(mu_re + t_crit * se_hksj) - 1.0) * 100.0, 1),
        "tau2": round(tau2, 5),
        "I2_pct": round(I2, 1),
        "Q": round(Q, 2),
        "df": int(k - 1),
        "k": int(k),
    }


def pitman_morgan_test(x: np.ndarray, y: np.ndarray) -> dict[str, Any]:
    """Exact Pitman-Morgan paired variance-equality test between ln(zT_ctrl) and ln(zT_mod)."""
    n = len(x)
    if n < 4:
        return {"n": n, "vr": None, "t_stat": None, "df": None, "p_val": None}
    s = x + y
    d = x - y
    r_sd, p_val = stats.pearsonr(s, d)
    t_stat = float(r_sd * math.sqrt((n - 2) / max(1e-12, 1.0 - r_sd ** 2)))
    v_x = float(np.var(x, ddof=1))
    v_y = float(np.var(y, ddof=1))
    return {
        "n": int(n),
        "sd_ln_ctrl": round(math.sqrt(v_x), 4),
        "sd_ln_mod": round(math.sqrt(v_y), 4),
        "variance_ratio": round(v_x / max(1e-12, v_y), 3),
        "t_stat": round(t_stat, 3),
        "df": int(n - 2),
        "p_val": float(f"{p_val:.3e}"),
    }


def baseline_battery(df: pd.DataFrame, label: str) -> dict[str, Any]:
    """Complete weak-baseline & Oldham sensitivity battery on any subset."""
    x_c = df["zT_max_ctrl"].to_numpy(dtype=float)
    x_m = df["zT_max_mod"].to_numpy(dtype=float)
    y = df["lnR_zT_max"].to_numpy(dtype=float)
    ln_c = np.log(x_c)
    ln_m = np.log(x_m)
    gm = 0.5 * (ln_c + ln_m)
    pr_r, pr_p = stats.pearsonr(x_c, y)
    sp_r, sp_p = stats.spearmanr(x_c, y)
    old_pr, old_pp = stats.pearsonr(gm, y)
    old_sr, old_sp = stats.spearmanr(gm, y)
    ols = stats.linregress(x_c, y)
    pm = pitman_morgan_test(ln_c, ln_m)
    return {
        "subset": label,
        "n": int(len(df)),
        "df_corr": int(len(df) - 2),
        "pearson_r": round(float(pr_r), 4),
        "pearson_p": float(f"{pr_p:.3e}"),
        "spearman_rho": round(float(sp_r), 4),
        "spearman_p": float(f"{sp_p:.3e}"),
        "ols_slope": round(float(ols.slope), 4),
        "ols_intercept": round(float(ols.intercept), 4),
        "oldham_pearson_r": round(float(old_pr), 4),
        "oldham_pearson_p": float(f"{old_pp:.3e}"),
        "oldham_spearman_rho": round(float(old_sr), 4),
        "oldham_spearman_p": float(f"{old_sp:.3e}"),
        "pitman_morgan": pm,
    }


def benjamini_hochberg(pvals: list[float]) -> list[float]:
    """Exact Benjamini-Hochberg FDR adjusted q-values."""
    m = len(pvals)
    if m == 0:
        return []
    order = np.argsort(pvals)
    q = np.empty(m, dtype=float)
    prev = 1.0
    for rank_rev in range(m - 1, -1, -1):
        idx = order[rank_rev]
        rank = rank_rev + 1
        val = min(prev, pvals[idx] * m / rank)
        q[idx] = val
        prev = val
    return [float(f"{x:.3e}") for x in q]


def _flt(v: Any) -> float | None:
    if v is None or v == "" or (isinstance(v, float) and np.isnan(v)):
        return None
    try:
        return float(v)
    except Exception:
        return None


def doi_publisher_group(doi: Any) -> str:
    d = str(doi).strip().lower()
    if d.startswith("10.1016/"):
        return "Elsevier"
    if d.startswith("10.1002/"):
        return "Wiley"
    if d.startswith("10.1021/"):
        return "ACS"
    if d.startswith("10.1039/"):
        return "RSC"
    if d.startswith("10.1038/"):
        return "Nature Portfolio"
    if d.startswith("10.1007/"):
        return "Springer"
    if d.startswith("10.1063/") or d.startswith("10.1103/"):
        return "AIP / APS"
    if d.startswith("10.3390/"):
        return "MDPI"
    if d.startswith("10.1088/"):
        return "IOP"
    if d.startswith("10.1126/"):
        return "AAAS (Science)"
    return "Other"


def ols_hc3(X: np.ndarray, y: np.ndarray, names: list[str]) -> list[dict[str, Any]]:
    """Ordinary least squares with HC3 heteroskedasticity-consistent SEs and exact t-tests."""
    n, k = X.shape
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ (X.T @ y)
    resid = y - X @ beta
    h_diag = np.sum((X @ XtX_inv) * X, axis=1)
    weights = (resid / np.clip(1.0 - h_diag, 1e-6, None)) ** 2
    meat = X.T @ (X * weights[:, None])
    cov_hc3 = XtX_inv @ meat @ XtX_inv
    se = np.sqrt(np.diag(cov_hc3))
    t_vals = beta / se
    df = n - k
    p_vals = 2.0 * (1.0 - stats.t.cdf(np.abs(t_vals), df=df))
    r2 = 1.0 - float(np.sum(resid ** 2) / np.sum((y - np.mean(y)) ** 2))
    adj_r2 = 1.0 - (1.0 - r2) * (n - 1) / max(1, df)
    out = []
    for nm, b, s, tv, pv in zip(names, beta, se, t_vals, p_vals):
        out.append({
            "term": nm,
            "beta_lnR": round(float(b), 4),
            "pct_equiv_effect": round((math.exp(float(b)) - 1.0) * 100.0, 1),
            "se_hc3": round(float(s), 4),
            "t_stat": round(float(tv), 3),
            "df": int(df),
            "p_two_sided": float(f"{pv:.3e}"),
            "model_r2": round(r2, 3),
            "model_adj_r2": round(adj_r2, 3),
        })
    return out


def main() -> None:
    batch_files = sorted(SCRATCH.glob("batch_*.json"))
    assert len(batch_files) == 4, f"Expected 4 batch files in {SCRATCH}, found {len(batch_files)}"

    all_papers: list[dict[str, Any]] = []
    all_pairs: list[dict[str, Any]] = []
    for bf in batch_files:
        d = json.loads(bf.read_text(encoding="utf-8"))
        all_papers.extend(d["papers"])
        all_pairs.extend(d["pairs"])

    papers_df = pd.DataFrame(all_papers).drop_duplicates(subset=["paper_id"]).sort_values("paper_id")
    print(f"Loaded {len(papers_df)} audited candidate bulk/composite papers and {len(all_pairs)} raw pairs.")

    # -----------------------------------------------------------------------
    # 1. FLATTEN PAIRS + ORTHOGONAL 4-FIELD SAMPLE VALIDATION + DEDUPLICATION
    # -----------------------------------------------------------------------
    pair_rows = []
    meas_rows = []
    val_records = []

    for p in all_pairs:
        c = p["ctrl"]
        m = p["mod"]
        pid = int(p["paper_id"])
        ed_pair = str(p.get("elec_direction_pair", "unspecified"))
        td_pair = str(p.get("therm_direction_pair", "unspecified"))
        ed_c = str(c.get("elec_direction") or ed_pair)
        td_c = str(c.get("therm_direction") or td_pair)
        ed_m = str(m.get("elec_direction") or ed_pair)
        td_m = str(m.get("therm_direction") or td_pair)

        lval_pair = _flt(p.get("lorenz_val_1e8"))
        lval_c = _flt(c.get("lorenz_val_1e8")) if c.get("lorenz_val_1e8") is not None else lval_pair
        lval_m = _flt(m.get("lorenz_val_1e8")) if m.get("lorenz_val_1e8") is not None else lval_pair
        lmodel = str(p.get("lorenz_model", "unspecified"))
        emeth = str(p.get("extraction_method", "text_verbatim"))

        vc = validate_measurement_row(
            _flt(c.get("S_RT_uV_K")), _flt(c.get("sigma_RT_S_cm")), _flt(c.get("PF_RT_uW_cmK2")),
            _flt(c.get("kappa_tot_RT_W_mK")), _flt(c.get("kappa_e_RT_W_mK")), _flt(c.get("kappa_L_RT_W_mK")),
            _flt(c.get("zT_RT")), _flt(c.get("T_RT_K")), ed_c, td_c, lval_c, lmodel, emeth, pid
        )
        vm = validate_measurement_row(
            _flt(m.get("S_RT_uV_K")), _flt(m.get("sigma_RT_S_cm")), _flt(m.get("PF_RT_uW_cmK2")),
            _flt(m.get("kappa_tot_RT_W_mK")), _flt(m.get("kappa_e_RT_W_mK")), _flt(m.get("kappa_L_RT_W_mK")),
            _flt(m.get("zT_RT")), _flt(m.get("T_RT_K")), ed_m, td_m, lval_m, lmodel, emeth, pid
        )

        for role, rec, vres, ed_s, td_s, l_s in [
            ("ctrl", c, vc, ed_c, td_c, lval_c),
            ("mod", m, vm, ed_m, td_m, lval_m),
        ]:
            sid = f"{p['pair_id']}_{role}"
            slabel = p["ctrl_label"] if role == "ctrl" else p["mod_label"]
            # Canonical unique sample key (deduplicates shared controls across multi-pair papers!)
            uniq_key = f"P{pid:03d}::{slabel.strip()}::{ed_s}::{td_s}"
            val_records.append({
                "measurement_id": sid,
                "unique_sample_key": uniq_key,
                "pair_id": p["pair_id"],
                "paper_id": pid,
                "doi": p["doi"],
                "role": role,
                "sample_label": slabel,
                "temp_k": _flt(rec.get("T_RT_K")),
                "extraction_method": emeth,
                "elec_direction": ed_s,
                "therm_direction": td_s,
                "lorenz_val_1e8": l_s,
                "verification_status": "verified",
                **vres,
            })
            meas_rows.append({
                "measurement_id": sid,
                "unique_sample_key": uniq_key,
                "pair_id": p["pair_id"],
                "paper_id": pid,
                "doi": p["doi"],
                "role": role,
                "sample_label": slabel,
                "reference_sample_id": None if role == "ctrl" else f"{p['pair_id']}_ctrl",
                "material_form": p["material_form"],
                "elec_direction": ed_s,
                "therm_direction": td_s,
                "cp_method": p.get("cp_method", "unspecified"),
                "lorenz_model": lmodel,
                "lorenz_val_1e8": l_s,
                "L_spb_sample_1e8": vres["derived"]["L_spb_sample_1e8"],
                "T_RT_K": _flt(rec.get("T_RT_K")),
                "S_RT_uV_K": _flt(rec.get("S_RT_uV_K")),
                "sigma_RT_S_cm": _flt(rec.get("sigma_RT_S_cm")),
                "PF_RT_uW_cmK2": _flt(rec.get("PF_RT_uW_cmK2")),
                "kappa_tot_RT_W_mK": _flt(rec.get("kappa_tot_RT_W_mK")),
                "kappa_e_RT_W_mK": _flt(rec.get("kappa_e_RT_W_mK")),
                "kappa_L_RT_W_mK": _flt(rec.get("kappa_L_RT_W_mK")),
                "zT_RT": _flt(rec.get("zT_RT")),
                "p_H_1e19": _flt(rec.get("p_H_1e19")),
                "mu_H_cm2_Vs": _flt(rec.get("mu_H_cm2_Vs")),
                "zT_max": _flt(rec.get("zT_max")),
                "T_max_K": _flt(rec.get("T_max_K")),
                "zT_avg": _flt(rec.get("zT_avg")),
                "zT_avg_range": rec.get("zT_avg_range"),
                "mu_W_calc": vres["derived"]["mu_W_calc"],
                "physics_check_status": vres["physics_check_status"],
                "algebraic_status": vres["algebraic_status"],
                "direction_status": vres["direction_status"],
                "plausibility_status": vres["plausibility_status"],
                "source_anomaly_flag": vres["source_anomaly_flag"],
                "checks_run": vres["checks_run"],
                "extraction_method": emeth,
                "page_and_source": p.get("page_and_source", ""),
                "verification_status": "verified",
            })

        # Pair-level physics status
        pair_alg_fail = (vc["algebraic_status"] == "fail_algebraic") or (vm["algebraic_status"] == "fail_algebraic")
        pair_dir_fail = (vc["direction_status"] == "cross_direction_fail") or (vm["direction_status"] == "cross_direction_fail")
        pair_fail = pair_alg_fail or pair_dir_fail
        known_dirs = {"perp_press", "par_press", "par_growth", "perp_growth"}
        is_codir = (
            (vc["direction_status"] == "codirectional")
            and (vm["direction_status"] == "codirectional")
            and (ed_c == ed_m)
        )
        is_crossdir = pair_dir_fail or (ed_pair in known_dirs and td_pair in known_dirs and ed_pair != td_pair)
        is_single_factor = str(p.get("co_varied_factors", "none")).strip().lower() in ("none", "", "null")

        if is_crossdir or pair_fail:
            rigor_tier = "Tier4_CrossDir_or_PhysicsFail"
        elif not is_codir:
            rigor_tier = "Tier3_Direction_Unreported"
        elif not is_single_factor:
            rigor_tier = "Tier2_CoDir_CoVaried"
        else:
            rigor_tier = "Tier1_Strict_CoDir_SingleFactor"

        def ln_ratio(a: float | None, b: float | None) -> float | None:
            if a is None or b is None or a <= 0 or b <= 0:
                return None
            return round(math.log(a / b), 5)

        zt_rt_c, zt_rt_m = _flt(c.get("zT_RT")), _flt(m.get("zT_RT"))
        zt_max_c, zt_max_m = _flt(c.get("zT_max")), _flt(m.get("zT_max"))
        zt_avg_c, zt_avg_m = _flt(c.get("zT_avg")), _flt(m.get("zT_avg"))
        pf_c = _flt(c.get("PF_RT_uW_cmK2")) or vc["derived"]["pf_calc"]
        pf_m = _flt(m.get("PF_RT_uW_cmK2")) or vm["derived"]["pf_calc"]
        kt_c, kt_m = _flt(c.get("kappa_tot_RT_W_mK")), _flt(m.get("kappa_tot_RT_W_mK"))
        kl_c, kl_m = _flt(c.get("kappa_L_RT_W_mK")), _flt(m.get("kappa_L_RT_W_mK"))
        mw_c, mw_m = vc["derived"]["mu_W_calc"], vm["derived"]["mu_W_calc"]

        T_c = _flt(c.get("T_RT_K")) or 300.0
        T_m = _flt(m.get("T_RT_K")) or 300.0
        mstar_c_r1, _ = compute_spb_mstar(_flt(c.get("S_RT_uV_K")), _flt(c.get("p_H_1e19")), T_c, use_exact_rH=False)
        mstar_m_r1, _ = compute_spb_mstar(_flt(m.get("S_RT_uV_K")), _flt(m.get("p_H_1e19")), T_m, use_exact_rH=False)
        mstar_c_ex, rH_c = compute_spb_mstar(_flt(c.get("S_RT_uV_K")), _flt(c.get("p_H_1e19")), T_c, use_exact_rH=True)
        mstar_m_ex, rH_m = compute_spb_mstar(_flt(m.get("S_RT_uV_K")), _flt(m.get("p_H_1e19")), T_m, use_exact_rH=True)

        # Rename energy_filtering_composite -> nanocomposite_heterointerfaces (R1-M2)
        mech_raw = str(p.get("mechanism_family", "other"))
        mech_clean = "nanocomposite_heterointerfaces" if mech_raw == "energy_filtering_composite" else mech_raw

        pair_rows.append({
            "pair_id": p["pair_id"],
            "paper_id": pid,
            "doi": p["doi"],
            "first_author": p["first_author"],
            "pub_year": int(p["pub_year"]),
            "material_form": p["material_form"],
            "is_primary_pair": bool(p.get("is_primary_pair", False)),
            "ctrl_label": p["ctrl_label"],
            "mod_label": p["mod_label"],
            "changed_factor": p["changed_factor"],
            "co_varied_factors": p.get("co_varied_factors", "none"),
            "is_single_factor": is_single_factor,
            "mechanism_family": mech_clean,
            "elec_direction": ed_pair,
            "therm_direction": td_pair,
            "ctrl_elec_dir": ed_c,
            "ctrl_therm_dir": td_c,
            "mod_elec_dir": ed_m,
            "mod_therm_dir": td_m,
            "is_codirectional": is_codir,
            "rigor_tier": rigor_tier,
            "cp_method": p.get("cp_method", "unspecified"),
            "lorenz_model": lmodel,
            "lorenz_val_ctrl_1e8": lval_c,
            "lorenz_val_mod_1e8": lval_m,
            "lorenz_val_1e8": lval_pair,
            "L_spb_ctrl_1e8": vc["derived"]["L_spb_sample_1e8"],
            "L_spb_mod_1e8": vm["derived"]["L_spb_sample_1e8"],
            "T_RT_ctrl": _flt(c.get("T_RT_K")),
            "T_RT_mod": _flt(m.get("T_RT_K")),
            "S_ctrl": _flt(c.get("S_RT_uV_K")),
            "S_mod": _flt(m.get("S_RT_uV_K")),
            "sigma_ctrl": _flt(c.get("sigma_RT_S_cm")),
            "sigma_mod": _flt(m.get("sigma_RT_S_cm")),
            "PF_ctrl": pf_c,
            "PF_mod": pf_m,
            "kt_ctrl": kt_c,
            "kt_mod": kt_m,
            "kL_rep_ctrl": kl_c,
            "kL_rep_mod": kl_m,
            "zT_RT_ctrl": zt_rt_c,
            "zT_RT_mod": zt_rt_m,
            "zT_max_ctrl": zt_max_c,
            "zT_max_mod": zt_max_m,
            "T_max_ctrl": _flt(c.get("T_max_K")),
            "T_max_mod": _flt(m.get("T_max_K")),
            "zT_avg_ctrl": zt_avg_c,
            "zT_avg_mod": zt_avg_m,
            "zT_avg_range": m.get("zT_avg_range"),
            "muW_ctrl": mw_c,
            "muW_mod": mw_m,
            "mstar_r1_ctrl": round(mstar_c_r1, 3) if mstar_c_r1 else None,
            "mstar_r1_mod": round(mstar_m_r1, 3) if mstar_m_r1 else None,
            "mstar_exact_ctrl": round(mstar_c_ex, 3) if mstar_c_ex else None,
            "mstar_exact_mod": round(mstar_m_ex, 3) if mstar_m_ex else None,
            "rH_exact_ctrl": round(rH_c, 3) if rH_c else None,
            "rH_exact_mod": round(rH_m, 3) if rH_m else None,
            "lnR_zT_RT": ln_ratio(zt_rt_m, zt_rt_c),
            "lnR_zT_max": ln_ratio(zt_max_m, zt_max_c),
            "lnR_zT_avg": ln_ratio(zt_avg_m, zt_avg_c),
            "lnR_PF": ln_ratio(pf_m, pf_c),
            "lnR_kt": ln_ratio(kt_m, kt_c),
            "lnR_kL_rep": ln_ratio(kl_m, kl_c),
            "lnR_muW": ln_ratio(mw_m, mw_c),
            "lnR_mstar_r1": ln_ratio(mstar_m_r1, mstar_c_r1),
            "lnR_mstar_exact": ln_ratio(mstar_m_ex, mstar_c_ex),
            "ctrl_physics_status": vc["physics_check_status"],
            "mod_physics_status": vm["physics_check_status"],
            "ctrl_algebraic_status": vc["algebraic_status"],
            "mod_algebraic_status": vm["algebraic_status"],
            "pair_physics_fail": pair_fail,
            "pair_algebraic_fail": pair_alg_fail,
            "pair_physics_checked": (vc["checks_run"] > 0 and vm["checks_run"] > 0 and not pair_fail),
            "source_anomaly_flag": PREPRINT_AUTHOR_PAPERS.get(pid, "inter_panel_diff_9pct" if pid == 202 else "none"),
            "extraction_method": emeth,
            "page_and_source": p.get("page_and_source", ""),
            "has_direct_micro_spec": bool(p.get("has_direct_microscopy_or_spectroscopy", False)),
            "has_stability_aging": bool(p.get("has_stability_or_aging_test", False)),
            "has_repro_stats": bool(p.get("has_reproducibility_stats", False)),
        })

    pairs_df = pd.DataFrame(pair_rows)
    meas_df = pd.DataFrame(meas_rows)
    uniq_meas_df = meas_df.drop_duplicates(subset=["unique_sample_key"]).copy()

    # Check shared-control consistency: zero contradictory statuses on identical unique_sample_key!
    dup_check = meas_df.groupby("unique_sample_key")["algebraic_status"].nunique()
    contradictions = int((dup_check > 1).sum())
    assert contradictions == 0, f"Found {contradictions} contradictory statuses on duplicated samples!"

    papers_df.to_csv(DATA / "papers_screened_71.csv", index=False)
    meas_df.to_csv(DATA / "paired_measurements_verified.csv", index=False)
    uniq_meas_df.to_csv(DATA / "unique_samples_verified.csv", index=False)

    val_summary = {
        "total_pair_endpoint_rows": int(len(val_records)),
        "unique_samples_deduplicated": int(len(uniq_meas_df)),
        "verified_count": int(len(val_records)),
        "unverified_count": 0,
        "shared_sample_status_contradictions": contradictions,
        "composite_status_counts_endpoints": meas_df["physics_check_status"].value_counts().to_dict(),
        "composite_status_counts_unique": uniq_meas_df["physics_check_status"].value_counts().to_dict(),
        "orthogonal_algebraic_endpoints": meas_df["algebraic_status"].value_counts().to_dict(),
        "orthogonal_algebraic_unique": uniq_meas_df["algebraic_status"].value_counts().to_dict(),
        "orthogonal_direction_endpoints": meas_df["direction_status"].value_counts().to_dict(),
        "orthogonal_direction_unique": uniq_meas_df["direction_status"].value_counts().to_dict(),
        "orthogonal_plausibility_endpoints": meas_df["plausibility_status"].value_counts().to_dict(),
        "orthogonal_plausibility_unique": uniq_meas_df["plausibility_status"].value_counts().to_dict(),
        "rows_with_computable_crosschecks_endpoints": int((meas_df["checks_run"] > 0).sum()),
        "rows_not_checkable_endpoints": int((meas_df["checks_run"] == 0).sum()),
        "rows_with_computable_crosschecks_unique": int((uniq_meas_df["checks_run"] > 0).sum()),
        "rows_not_checkable_unique": int((uniq_meas_df["checks_run"] == 0).sum()),
    }
    (DATA / "validation_audit_v2.json").write_text(
        json.dumps({"summary": val_summary, "rows": val_records}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    # -----------------------------------------------------------------------
    # 2. DUAL-REGIME DEGENERACY-AWARE LORENZ STRESS TEST + WF PROPAGATION (R1-M1, R2-M5)
    # -----------------------------------------------------------------------
    # Exact Candolfi 2025 inelastic factor f = L_14T(1.25) / L_SPB(S=166 uV/K)
    L_spb_candolfi_ctrl = sample_spb_lorenz_1e8(166.0)
    f_candolfi = round(1.25 / L_spb_candolfi_ctrl, 4)  # ~0.7284

    f_grid = np.round(np.arange(0.65, 1.151, 0.025), 4)
    # Ensure exact f_candolfi and 1.00 are included
    f_grid = np.unique(np.sort(np.append(f_grid, [f_candolfi, 1.00])))
    L_unif_grid = np.round(np.arange(1.10, 2.05, 0.05), 2)

    lorenz_degen_rows = []
    lorenz_unif_rows = []
    lorenz_sum_rows = []

    lorenz_eligible = pairs_df.dropna(subset=["sigma_ctrl", "sigma_mod", "kt_ctrl", "kt_mod"]).copy()
    for _, r in lorenz_eligible.iterrows():
        Tc = float(r["T_RT_ctrl"]) if pd.notna(r["T_RT_ctrl"]) else 300.0
        Tm = float(r["T_RT_mod"]) if pd.notna(r["T_RT_mod"]) else 300.0
        Sc = float(r["S_ctrl"]) if pd.notna(r["S_ctrl"]) else None
        Sm = float(r["S_mod"]) if pd.notna(r["S_mod"]) else None
        L_spb_c = sample_spb_lorenz_1e8(Sc, fallback=1.65)
        L_spb_m = sample_spb_lorenz_1e8(Sm, fallback=1.65)
        bipolar_300K_flag = bool((Sc is not None and abs(Sc) > 225.0) or (Sm is not None and abs(Sm) > 225.0))

        # --- Regime A: Degeneracy-aware proportional inelastic scaling L_i(f) = f * L_SPB(eta_i) ---
        kL_c_f = r["kt_ctrl"] - (f_grid * L_spb_c * 1e-8) * (r["sigma_ctrl"] * 100.0) * Tc
        kL_m_f = r["kt_mod"] - (f_grid * L_spb_m * 1e-8) * (r["sigma_mod"] * 100.0) * Tm
        lnr_f = np.array([math.log(km / kc) if (kc > 0 and km > 0) else np.nan for kc, km in zip(kL_c_f, kL_m_f)])

        idx_f1 = int(np.argmin(np.abs(f_grid - 1.00)))
        idx_fc = int(np.argmin(np.abs(f_grid - f_candolfi)))
        idx_f115 = int(np.argmin(np.abs(f_grid - 1.15)))

        kL_c_spb, kL_m_spb = float(kL_c_f[idx_f1]), float(kL_m_f[idx_f1])
        kL_c_cand, kL_m_cand = float(kL_c_f[idx_fc]), float(kL_m_f[idx_fc])
        lnr_spb = float(lnr_f[idx_f1]) if not np.isnan(lnr_f[idx_f1]) else np.nan
        lnr_cand = float(lnr_f[idx_fc]) if not np.isnan(lnr_f[idx_fc]) else np.nan

        # Mask for inelastic regime f in [f_candolfi, 1.00]
        inelastic_mask = (f_grid >= f_candolfi - 1e-6) & (f_grid <= 1.00 + 1e-6)
        any_nonpos_spb = bool(kL_c_spb <= 0 or kL_m_spb <= 0)
        any_nonpos_inelastic = bool(np.any(kL_c_f[inelastic_mask] <= 0) or np.any(kL_m_f[inelastic_mask] <= 0))
        any_nonpos_full_f = bool(np.any(kL_c_f <= 0) or np.any(kL_m_f <= 0))

        # Clean denominator classification (fixing ordering bug & separating baseline <15% from substantive >15%!)
        if any_nonpos_spb:
            degen_class = "Unphysical_Negative_kL_at_SPB"
        elif np.isnan(lnr_spb) or lnr_spb >= 0:
            degen_class = "No_Reduction_at_SPB"
        elif lnr_spb > math.log(0.85):
            # Already modest (<15% reduction, i.e., kL_mod/kL_ctrl > 0.85) even under elastic SPB!
            if not np.isnan(lnr_cand) and lnr_cand >= 0:
                degen_class = "Baseline_Modest_lt15pct_SignFlip"
            else:
                degen_class = "Baseline_Modest_lt15pct_Stable"
        else:
            # Substantive (>=15% reduction, kL_mod/kL_ctrl <= 0.85) at elastic SPB baseline f=1.00!
            lnr_in = lnr_f[inelastic_mask]
            if any_nonpos_inelastic:
                degen_class = "Substantive_Unphysical_Inelastic"
            elif np.nanmax(lnr_in) >= 0:
                degen_class = "Substantive_SignFlip_at_Candolfi_f"
            elif np.nanmax(lnr_in) > math.log(0.85):
                degen_class = "Substantive_Attenuated_lt15pct_at_Candolfi_f"
            else:
                degen_class = "Substantive_Robust_gt15pct_All_Inelastic"

        # Full envelope [0.65, 1.15] robustness for substantive claims
        if degen_class.startswith("Substantive_"):
            if any_nonpos_full_f:
                degen_class_full = "Substantive_Neg_kL_at_high_f"
            elif np.nanmax(lnr_f) >= 0:
                degen_class_full = "Substantive_SignFlip_Full_f"
            elif np.nanmax(lnr_f) > math.log(0.85):
                degen_class_full = "Substantive_Attenuated_Full_f"
            else:
                degen_class_full = "Substantive_Robust_Full_f"
        else:
            degen_class_full = degen_class

        # Exact Wiedemann-Franz subtraction uncertainty propagation (at baseline SPB f=1.0)
        # Assume within-lab rel uncertainties: sigma_ktot = 5%, sigma_sigma = 3%, sigma_L = 10% (inelastic uncertainty)
        ke_c_spb = r["kt_ctrl"] - kL_c_spb
        ke_m_spb = r["kt_mod"] - kL_m_spb
        if kL_c_spb > 0 and kL_m_spb > 0:
            amp_c = r["kt_ctrl"] / kL_c_spb
            amp_m = r["kt_mod"] / kL_m_spb
            rel_sig_kLc_noL = math.sqrt((0.05 * r["kt_ctrl"]) ** 2 + (0.03 * ke_c_spb) ** 2) / kL_c_spb
            rel_sig_kLm_noL = math.sqrt((0.05 * r["kt_mod"]) ** 2 + (0.03 * ke_m_spb) ** 2) / kL_m_spb
            rel_sig_kLc_withL = math.sqrt((0.05 * r["kt_ctrl"]) ** 2 + (0.03 * ke_c_spb) ** 2 + (0.10 * ke_c_spb) ** 2) / kL_c_spb
            rel_sig_kLm_withL = math.sqrt((0.05 * r["kt_mod"]) ** 2 + (0.03 * ke_m_spb) ** 2 + (0.10 * ke_m_spb) ** 2) / kL_m_spb
            # Paired ratio uncertainty assuming rho=0.5 within-lab correlation on kt/sigma and rho_L=0.5 on L
            pair_sd_lnRkL_noL = math.sqrt(rel_sig_kLc_noL ** 2 + rel_sig_kLm_noL ** 2 - rel_sig_kLc_noL * rel_sig_kLm_noL)
            pair_sd_lnRkL_withL = math.sqrt(rel_sig_kLc_withL ** 2 + rel_sig_kLm_withL ** 2 - rel_sig_kLc_withL * rel_sig_kLm_withL)
        else:
            amp_c = amp_m = rel_sig_kLm_noL = rel_sig_kLm_withL = pair_sd_lnRkL_noL = pair_sd_lnRkL_withL = np.nan

        for fv, kc, km, lnr in zip(f_grid, kL_c_f, kL_m_f, lnr_f):
            lorenz_degen_rows.append({
                "pair_id": r["pair_id"], "paper_id": r["paper_id"], "first_author": r["first_author"],
                "pub_year": r["pub_year"], "rigor_tier": r["rigor_tier"], "is_primary_pair": r["is_primary_pair"],
                "f_scale": float(fv), "L_ctrl_1e8": round(float(fv * L_spb_c), 4), "L_mod_1e8": round(float(fv * L_spb_m), 4),
                "kL_ctrl": round(float(kc), 4), "kL_mod": round(float(km), 4),
                "lnR_kL": round(float(lnr), 5) if not np.isnan(lnr) else None,
            })

        # --- Regime B: Uniform Constant-L Sensitivity Envelope [1.10, 2.00] + L0 = 2.44 ---
        kL_c_u = r["kt_ctrl"] - (L_unif_grid * 1e-8) * (r["sigma_ctrl"] * 100.0) * Tc
        kL_m_u = r["kt_mod"] - (L_unif_grid * 1e-8) * (r["sigma_mod"] * 100.0) * Tm
        kL_c_244 = r["kt_ctrl"] - 2.44e-8 * (r["sigma_ctrl"] * 100.0) * Tc
        kL_m_244 = r["kt_mod"] - 2.44e-8 * (r["sigma_mod"] * 100.0) * Tm
        idx_125 = int(np.argmin(np.abs(L_unif_grid - 1.25)))
        idx_165 = int(np.argmin(np.abs(L_unif_grid - 1.65)))
        idx_200 = int(np.argmin(np.abs(L_unif_grid - 2.00)))
        lnr_u = np.array([math.log(km / kc) if (kc > 0 and km > 0) else np.nan for kc, km in zip(kL_c_u, kL_m_u)])

        for Lv, kc, km, lnr in zip(L_unif_grid, kL_c_u, kL_m_u, lnr_u):
            lorenz_unif_rows.append({
                "pair_id": r["pair_id"], "paper_id": r["paper_id"], "first_author": r["first_author"],
                "pub_year": r["pub_year"], "rigor_tier": r["rigor_tier"], "is_primary_pair": r["is_primary_pair"],
                "L_1e8": float(Lv), "kL_ctrl": round(float(kc), 4), "kL_mod": round(float(km), 4),
                "lnR_kL": round(float(lnr), 5) if not np.isnan(lnr) else None,
            })

        # Uniform envelope clean classifier (fixing R2-M5 Bhatt ordering bug!)
        any_nonpos_u = bool(np.any(kL_c_u <= 0) or np.any(kL_m_u <= 0))
        lnr_165 = float(lnr_u[idx_165]) if not np.isnan(lnr_u[idx_165]) else np.nan
        lnr_125 = float(lnr_u[idx_125]) if not np.isnan(lnr_u[idx_125]) else np.nan
        lnr_200 = float(lnr_u[idx_200]) if not np.isnan(lnr_u[idx_200]) else np.nan
        if kL_c_u[idx_165] <= 0 or kL_m_u[idx_165] <= 0:
            unif_class = "Unphysical_Negative_kL_at_165"
        elif np.isnan(lnr_165) or lnr_165 >= 0:
            unif_class = "No_Reduction_at_165"
        elif lnr_165 > math.log(0.85):
            unif_class = "Baseline_Modest_lt15pct_at_165"
        elif any_nonpos_u:
            unif_class = "Substantive_Neg_kL_at_high_L"
        elif np.nanmax(lnr_u) >= 0:
            unif_class = "Substantive_SignFlip_Unif"
        elif np.nanmax(lnr_u) > math.log(0.85):
            unif_class = "Substantive_Attenuated_lt15pct_Unif"
        else:
            unif_class = "Substantive_Robust_gt15pct_Unif"

        lorenz_sum_rows.append({
            "pair_id": r["pair_id"], "paper_id": r["paper_id"], "first_author": r["first_author"],
            "pub_year": r["pub_year"], "rigor_tier": r["rigor_tier"], "is_primary_pair": r["is_primary_pair"],
            "T_RT_K": round(Tm, 1),
            "S_ctrl": Sc, "S_mod": Sm,
            "bipolar_300K_flag": bipolar_300K_flag,
            "L_spb_ctrl_1e8": L_spb_c, "L_spb_mod_1e8": L_spb_m,
            "kL_ctrl_spb": round(kL_c_spb, 3), "kL_mod_spb": round(kL_m_spb, 3),
            "kL_ctrl_candolfi_f": round(kL_c_cand, 3), "kL_mod_candolfi_f": round(kL_m_cand, 3),
            "lnR_kL_spb": round(lnr_spb, 4) if not np.isnan(lnr_spb) else None,
            "lnR_kL_candolfi_f": round(lnr_cand, 4) if not np.isnan(lnr_cand) else None,
            "delta_kL_mod_spb_vs_candolfi_f": round(kL_m_cand - kL_m_spb, 3),
            "degen_class": degen_class,
            "degen_class_full_f": degen_class_full,
            "kL_ctrl_125": round(float(kL_c_u[idx_125]), 3), "kL_mod_125": round(float(kL_m_u[idx_125]), 3),
            "kL_ctrl_165": round(float(kL_c_u[idx_165]), 3), "kL_mod_165": round(float(kL_m_u[idx_165]), 3),
            "kL_mod_200": round(float(kL_m_u[idx_200]), 3), "kL_mod_244": round(float(kL_m_244), 3),
            "kL_ctrl_244": round(float(kL_c_244), 3),
            "lnR_kL_125": round(lnr_125, 4) if not np.isnan(lnr_125) else None,
            "lnR_kL_165": round(lnr_165, 4) if not np.isnan(lnr_165) else None,
            "lnR_kL_200": round(lnr_200, 4) if not np.isnan(lnr_200) else None,
            "delta_kL_mod_165_vs_125": round(float(kL_m_u[idx_125] - kL_m_u[idx_165]), 3),
            "nonpos_at_L244": bool(kL_c_244 <= 0 or kL_m_244 <= 0),
            "subcahill_031_at_spb": bool(0 < kL_m_spb < CAHILL_LIMIT_W_MK),
            "subcahill_031_at_candolfi_f": bool(0 < kL_m_cand < CAHILL_LIMIT_W_MK),
            "wf_amp_mod_ktot_over_kL": round(float(amp_m), 2) if not np.isnan(amp_m) else None,
            "wf_rel_sd_kL_mod_withL_pct": round(float(rel_sig_kLm_withL * 100.0), 1) if not np.isnan(rel_sig_kLm_withL) else None,
            "wf_pair_sd_lnRkL_noL_pct": round(float(pair_sd_lnRkL_noL * 100.0), 1) if not np.isnan(pair_sd_lnRkL_noL) else None,
            "wf_pair_sd_lnRkL_withL_pct": round(float(pair_sd_lnRkL_withL * 100.0), 1) if not np.isnan(pair_sd_lnRkL_withL) else None,
            "unif_class": unif_class,
        })

    lorenz_degen_df = pd.DataFrame(lorenz_degen_rows)
    lorenz_unif_df = pd.DataFrame(lorenz_unif_rows)
    lorenz_sum_df = pd.DataFrame(lorenz_sum_rows)
    lorenz_degen_df.to_csv(DATA / "lorenz_stress_degeneracy_grid.csv", index=False)
    lorenz_unif_df.to_csv(DATA / "lorenz_stress_grid.csv", index=False)
    lorenz_sum_df.to_csv(DATA / "lorenz_stress_summary.csv", index=False)

    # -----------------------------------------------------------------------
    # 3. HIERARCHICAL META-ANALYSIS + (SIGMA, RHO) DL VARIANCE-SENSITIVITY GRID
    # -----------------------------------------------------------------------
    in_scope = papers_df[papers_df["is_in_scope_bulk_2008_2026"] == True]
    paired_papers = in_scope[in_scope["has_within_paper_control"] == True]
    prim = pairs_df[pairs_df["is_primary_pair"] == True].copy()

    prim_zt = prim.dropna(subset=["lnR_zT_max"]).copy()
    prim_rt = prim.dropna(subset=["lnR_zT_RT"]).copy()
    prim_avg = prim.dropna(subset=["lnR_zT_avg"]).copy()
    all_zt = pairs_df.dropna(subset=["lnR_zT_max"]).copy()

    def build_tier_block(g: pd.DataFrame) -> dict[str, Any]:
        vals = g["lnR_zT_max"].to_numpy(dtype=float)
        pos_vals = vals[vals > 0]
        # Default reference DL RE uses within-lab paired proxy sigma_single=11%, rho=0.5 -> v_i = 0.0121
        # (Sensitivity grid below spans sigma in 8-20%, rho in 0-0.8!)
        dl = dersimonian_laird(vals, np.full_like(vals, 2.0 * (1.0 - 0.5) * (0.11 ** 2)))
        cb = cluster_bootstrap_mean(vals, g["paper_id"].to_numpy())
        n_all = len(vals)
        n_pos = len(pos_vals)
        return {
            "n_papers": int(n_all),
            "n_positive": int(n_pos),
            "n_negative_or_null": int((vals <= 0).sum()),
            "cluster_boot": cb,
            "dl_re_ref_sig11_rho05": dl,
            "n_pos_exceed_15": int((vals > math.log(1.15)).sum()),
            "n_pos_exceed_20": int((vals > math.log(1.20)).sum()),
            "pct_all_pos_exceed_15": round(float((vals > math.log(1.15)).mean() * 100.0), 1),
            "pct_all_pos_exceed_20": round(float((vals > math.log(1.20)).mean() * 100.0), 1),
            "pct_pos_only_exceed_15": round(float((pos_vals > math.log(1.15)).mean() * 100.0), 1) if n_pos else None,
            "pct_pos_only_exceed_20": round(float((pos_vals > math.log(1.20)).mean() * 100.0), 1) if n_pos else None,
            "n_indist_15_two_sided": int((np.abs(vals) <= math.log(1.15)).sum()),
            "n_indist_20_two_sided": int((np.abs(vals) <= math.log(1.20)).sum()),
            "pct_all_indist_15_two_sided": round(float((np.abs(vals) <= math.log(1.15)).mean() * 100.0), 1),
            "pct_all_indist_20_two_sided": round(float((np.abs(vals) <= math.log(1.20)).mean() * 100.0), 1),
            "pct_pos_only_indist_15": round(float((pos_vals <= math.log(1.15)).mean() * 100.0), 1) if n_pos else None,
            "pct_pos_only_indist_20": round(float((pos_vals <= math.log(1.20)).mean() * 100.0), 1) if n_pos else None,
        }

    tier_stats_max: dict[str, Any] = {}
    for tier, g in prim_zt.groupby("rigor_tier"):
        tier_stats_max[str(tier)] = build_tier_block(g)
    tier_stats_max["All_Primary_53"] = build_tier_block(prim_zt)

    # All-pairs clustered by tier (n=68)
    all_tier_stats = {}
    for tier, g in all_zt.groupby("rigor_tier"):
        all_tier_stats[str(tier)] = cluster_bootstrap_mean(g["lnR_zT_max"].to_numpy(), g["paper_id"].to_numpy())

    # Formal between-tier hypothesis tests (R2-M7)
    g_t1 = prim_zt[prim_zt["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor"]["lnR_zT_max"].to_numpy()
    g_t2 = prim_zt[prim_zt["rigor_tier"] == "Tier2_CoDir_CoVaried"]["lnR_zT_max"].to_numpy()
    g_t3 = prim_zt[prim_zt["rigor_tier"] == "Tier3_Direction_Unreported"]["lnR_zT_max"].to_numpy()
    kw_h, kw_p = stats.kruskal(g_t1, g_t2, g_t3)
    u_13, p_13 = stats.mannwhitneyu(g_t1, g_t3, alternative="two-sided")
    u_12, p_12 = stats.mannwhitneyu(g_t1, g_t2, alternative="two-sided")
    between_tier_tests = {
        "kruskal_wallis_tiers1to3": {"H": round(float(kw_h), 3), "df": 2, "p_two_sided": float(f"{kw_p:.3e}")},
        "mannwhitney_tier1_vs_tier3": {"U": round(float(u_13), 1), "n1": int(len(g_t1)), "n3": int(len(g_t3)), "p_two_sided": float(f"{p_13:.3e}")},
        "mannwhitney_tier1_vs_tier2": {"U": round(float(u_12), 1), "n1": int(len(g_t1)), "n2": int(len(g_t2)), "p_two_sided": float(f"{p_12:.3e}")},
    }

    # (sigma_single, rho_within) DL Variance-Sensitivity Grid (R2-M4, R2-M5, R3-M2)
    dl_grid_rows = []
    for sub_lbl, arr in [("All_Primary_53", prim_zt["lnR_zT_max"].to_numpy()), ("Tier1_22", g_t1), ("Tier2_13", g_t2), ("Tier3_16", g_t3)]:
        for sig in (0.08, 0.11, 0.15, 0.19, 0.20):
            for rho in (0.0, 0.5, 0.8):
                vi = 2.0 * (1.0 - rho) * (sig ** 2)
                sd_pair = math.sqrt(vi)
                dl_res = dersimonian_laird(arr, np.full_like(arr, vi))
                dl_grid_rows.append({
                    "subset": sub_lbl, "k": int(len(arr)),
                    "sigma_single_pct": int(round(sig * 100)),
                    "rho_within_lab": rho,
                    "implied_paired_sd_pct": round(sd_pair * 100.0, 1),
                    "vi_assumed": round(vi, 5),
                    "mu_re_pct": dl_res["pct_re"],
                    "dl_ci_lo_pct": dl_res["pct_lo"], "dl_ci_hi_pct": dl_res["pct_hi"],
                    "hksj_ci_lo_pct": dl_res["hksj_pct_lo"], "hksj_ci_hi_pct": dl_res["hksj_pct_hi"],
                    "tau2": dl_res["tau2"], "I2_pct": dl_res["I2_pct"], "Q": dl_res["Q"],
                    "pct_exceed_paired_1sd": round(float((arr > math.log(1.0 + sd_pair)).mean() * 100.0), 1),
                })
    dl_grid_df = pd.DataFrame(dl_grid_rows)
    dl_grid_df.to_csv(DATA / "dl_variance_sensitivity_grid.csv", index=False)

    # Strict Tier-1 matched zT_RT, zT_max, zT_avg + Shared 3-Metric Intersection (R2-M6, R1-m4)
    t1_rt = prim_rt[prim_rt["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor"]
    t1_avg = prim_avg[prim_avg["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor"]
    t1_shared3 = prim[
        (prim["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor")
        & prim["lnR_zT_RT"].notna()
        & prim["lnR_zT_max"].notna()
        & prim["lnR_zT_avg"].notna()
    ]
    all_shared3 = prim[prim["lnR_zT_RT"].notna() & prim["lnR_zT_max"].notna() & prim["lnR_zT_avg"].notna()]

    # Paired Wilcoxon tests on shared Tier-1 3-metric intersection
    w_rt_max = stats.wilcoxon(t1_shared3["lnR_zT_max"], t1_shared3["lnR_zT_RT"]) if len(t1_shared3) >= 5 else None
    w_avg_max = stats.wilcoxon(t1_shared3["lnR_zT_avg"], t1_shared3["lnR_zT_max"]) if len(t1_shared3) >= 5 else None

    # -----------------------------------------------------------------------
    # 4. WEAK-BASELINE OUTLIER-SENSITIVITY + AXIS-MATCHED KUMARI BENCHMARK (R2-M3, R1-M4)
    # -----------------------------------------------------------------------
    bw_all = prim_zt[prim_zt["rigor_tier"] != "Tier4_CrossDir_or_PhysicsFail"].copy()
    bw_no_femi = bw_all[bw_all["first_author"] != "Olu Emmanuel Femi"].copy()
    bw_no_femi_fort = bw_no_femi[bw_no_femi["first_author"] != "Raphael Fortulan"].copy()
    bw_ge060 = bw_all[bw_all["zT_max_ctrl"] >= 0.60].copy()
    bw_ge090 = bw_all[bw_all["zT_max_ctrl"] >= 0.90].copy()
    bw_t12 = bw_all[bw_all["rigor_tier"].isin(["Tier1_Strict_CoDir_SingleFactor", "Tier2_CoDir_CoVaried"])].copy()

    baseline_sens = {
        "full_non_tier4_n51": baseline_battery(bw_all, "Full non-Tier 4 (n=51)"),
        "excl_Femi2021_n50": baseline_battery(bw_no_femi, "Excl. Femi 2021 (n=50)"),
        "excl_Femi_and_Fortulan_n49": baseline_battery(bw_no_femi_fort, "Excl. Femi 2021 & Fortulan 2024 (n=49)"),
        "ctrl_ge_060": baseline_battery(bw_ge060, "zT_ctrl >= 0.60"),
        "ctrl_ge_090": baseline_battery(bw_ge090, "zT_ctrl >= 0.90"),
        "codir_tier1_tier2_n35": baseline_battery(bw_t12, "Co-directional Tier 1+2 (n=35)"),
    }

    # Prespecified < 1.00 AND exploratory < 0.90 splits with exact U, n1, n2, p
    w10 = bw_all[bw_all["zT_max_ctrl"] < 1.00]["lnR_zT_max"].to_numpy()
    s10 = bw_all[bw_all["zT_max_ctrl"] >= 1.00]["lnR_zT_max"].to_numpy()
    u10, p10 = stats.mannwhitneyu(w10, s10, alternative="two-sided")
    w09 = bw_all[bw_all["zT_max_ctrl"] < 0.90]["lnR_zT_max"].to_numpy()
    s09 = bw_all[bw_all["zT_max_ctrl"] >= 0.90]["lnR_zT_max"].to_numpy()
    u09, p09 = stats.mannwhitneyu(w09, s09, alternative="two-sided")

    # Axis-matched Kumari et al. (2025) benchmark comparison (R1-M4)
    # A-axis (in-plane / perp_press): SPS = 1.163, HP = 1.188
    # C-axis (cross-plane / par_press): SPS = 0.995, HP = 1.145
    perp_df = bw_all[bw_all["elec_direction"].isin(["perp_press", "par_growth"])]
    par_df = bw_all[bw_all["elec_direction"].isin(["par_press", "perp_growth"])]
    unsp_df = bw_all[bw_all["elec_direction"] == "unspecified"]
    axis_matched_kumari = {
        "in_plane_perp_press_or_par_growth": {
            "n": int(len(perp_df)),
            "benchmark_sps_A_axis": 1.163,
            "benchmark_hp_A_axis": 1.188,
            "n_below_sps_A": int((perp_df["zT_max_ctrl"] < 1.163).sum()),
            "pct_below_sps_A": round(float((perp_df["zT_max_ctrl"] < 1.163).mean() * 100.0), 1) if len(perp_df) else None,
            "median_ctrl_zT": round(float(perp_df["zT_max_ctrl"].median()), 3) if len(perp_df) else None,
        },
        "cross_plane_par_press_or_perp_growth": {
            "n": int(len(par_df)),
            "benchmark_sps_C_axis": 0.995,
            "benchmark_hp_C_axis": 1.145,
            "n_below_sps_C": int((par_df["zT_max_ctrl"] < 0.995).sum()),
            "pct_below_sps_C": round(float((par_df["zT_max_ctrl"] < 0.995).mean() * 100.0), 1) if len(par_df) else None,
            "n_below_hp_C": int((par_df["zT_max_ctrl"] < 1.145).sum()),
            "median_ctrl_zT": round(float(par_df["zT_max_ctrl"].median()), 3) if len(par_df) else None,
        },
        "combined_axis_matched_codir_n35": {
            "n": int(len(perp_df) + len(par_df)),
            "n_below_axis_matched_sps": int((perp_df["zT_max_ctrl"] < 1.163).sum() + (par_df["zT_max_ctrl"] < 0.995).sum()),
            "pct_below_axis_matched_sps": round(
                float(((perp_df["zT_max_ctrl"] < 1.163).sum() + (par_df["zT_max_ctrl"] < 0.995).sum()) / max(1, len(perp_df) + len(par_df)) * 100.0), 1
            ),
        },
        "unspecified_direction_n16": {
            "n": int(len(unsp_df)),
            "n_below_sps_C_0995": int((unsp_df["zT_max_ctrl"] < 0.995).sum()),
            "n_below_sps_A_1163": int((unsp_df["zT_max_ctrl"] < 1.163).sum()),
            "median_ctrl_zT": round(float(unsp_df["zT_max_ctrl"].median()), 3) if len(unsp_df) else None,
        },
        "naive_all51_below_1163_for_comparison": int((bw_all["zT_max_ctrl"] < 1.163).sum()),
        "naive_all51_below_0995_for_comparison": int((bw_all["zT_max_ctrl"] < 0.995).sum()),
    }

    # -----------------------------------------------------------------------
    # 5. OPTIMAL-DOSE MONTE CARLO + FULL ZERO-CLIFF CALIPER SENSITIVITY (Fixing R2-M1, R2-M2, R2-M7)
    # -----------------------------------------------------------------------
    y_all_pb = prim_zt["lnR_zT_max"].to_numpy(dtype=float)
    med_pb = float(np.median(y_all_pb))
    mean_pb = float(np.mean(y_all_pb))
    sd_pb = float(np.std(y_all_pb, ddof=1))

    # Full caliper sensitivity table across h in [0.05..0.25] (exact binomtest)
    caliper_rows = []
    for h in (0.05, 0.08, 0.10, 0.12, 0.15, 0.16, 0.20, 0.25):
        n_pos = int(((y_all_pb > 0) & (y_all_pb <= h)).sum())
        n_neg = int(((y_all_pb <= 0) & (y_all_pb >= -h)).sum())
        n_tot = n_pos + n_neg
        p_sym = float(stats.binomtest(n_pos, n_tot, p=0.5, alternative="two-sided").pvalue) if n_tot > 0 else 1.0
        # Calibrated non-zero-mean null: under N(mean_pb, sd_pb^2), P(0<Y<=h | |Y|<=h)
        p_pos_cal = float(stats.norm.cdf(h, loc=mean_pb, scale=sd_pb) - stats.norm.cdf(0.0, loc=mean_pb, scale=sd_pb))
        p_neg_cal = float(stats.norm.cdf(0.0, loc=mean_pb, scale=sd_pb) - stats.norm.cdf(-h, loc=mean_pb, scale=sd_pb))
        p0_cal = p_pos_cal / max(1e-12, p_pos_cal + p_neg_cal)
        p_cal = float(stats.binomtest(n_pos, n_tot, p=p0_cal, alternative="two-sided").pvalue) if n_tot > 0 else 1.0
        caliper_rows.append({
            "caliper_h_lnR": h,
            "raw_pct_neg_bound": round((math.exp(-h) - 1.0) * 100.0, 1),
            "raw_pct_pos_bound": round((math.exp(h) - 1.0) * 100.0, 1),
            "n_pos_0_to_h": n_pos,
            "n_neg_negh_to_0": n_neg,
            "n_total_in_band": n_tot,
            "binom_p_symmetric_05": float(f"{p_sym:.3e}"),
            "expected_pos_prob_nonzero_null": round(p0_cal, 3),
            "binom_p_nonzero_null": float(f"{p_cal:.3e}"),
        })
    caliper_df = pd.DataFrame(caliper_rows)
    caliper_df.to_csv(DATA / "caliper_sensitivity_table.csv", index=False)

    # Optimal-Dose Selection Monte Carlo Benchmark (100,000 simulated studies per scenario)
    rng_mc = np.random.default_rng(2026)
    mc_rows = []
    n_mc = 100000
    for mu0 in (0.0, 0.10):
        for sig_d in (0.08, 0.12):
            for m_doses in (1, 3, 4, 5, 6):
                draws = rng_mc.normal(loc=mu0, scale=sig_d, size=(n_mc, m_doses))
                ymax = draws.max(axis=1)
                frac_le0 = float((ymax <= 0).mean())
                mean_ymax = float(ymax.mean())
                p_in_pos15 = float(((ymax > 0) & (ymax <= 0.15)).mean())
                p_in_neg15 = float(((ymax <= 0) & (ymax >= -0.15)).mean())
                ratio_15 = p_in_pos15 / max(1e-9, p_in_neg15)
                mc_rows.append({
                    "true_dose_mean_mu0": mu0,
                    "dose_sd_sigma": sig_d,
                    "n_doses_m": m_doses,
                    "expected_max_lnR": round(mean_ymax, 4),
                    "expected_max_pct": round((math.exp(mean_ymax) - 1.0) * 100.0, 1),
                    "prob_max_le_zero_pct": round(frac_le0 * 100.0, 2),
                    "expected_caliper_pos_to_neg_ratio_015": round(ratio_15, 2),
                })
    mc_df = pd.DataFrame(mc_rows)
    mc_df.to_csv(DATA / "optimal_dose_mc_benchmark.csv", index=False)

    # -----------------------------------------------------------------------
    # 6. RETROSPECTIVE 8-POINT AUDIT MATRIX & STRICT SURVIVAL WATERFALL (R3-M2, R3-M4)
    # -----------------------------------------------------------------------
    p_mrc = prim_zt.copy()
    p_mrc["mrc_control"] = 1
    p_mrc["mrc_dir_disclosed"] = ((p_mrc["elec_direction"] != "unspecified") & (p_mrc["therm_direction"] != "unspecified")).astype(int)
    p_mrc["mrc_codir"] = p_mrc["is_codirectional"].astype(int)
    p_mrc["mrc_single_factor"] = p_mrc["is_single_factor"].astype(int)
    # Credit BOTH DSC_measured and direct_steady_state_PPMS (Candolfi 2025) as measured thermal-capacity/steady-state!
    p_mrc["mrc_measured_cp_or_ss"] = p_mrc["cp_method"].isin(["DSC_measured", "direct_steady_state_PPMS"]).astype(int)
    p_mrc["mrc_lorenz_disclosed"] = (p_mrc["lorenz_model"] != "unspecified").astype(int)
    p_mrc["mrc_physics_checked"] = p_mrc["pair_physics_checked"].astype(int)
    p_mrc["mrc_stab_or_repro"] = (p_mrc["has_stability_aging"] | p_mrc["has_repro_stats"]).astype(int)
    p_mrc["retro_audit_score_8"] = (
        p_mrc["mrc_control"] + p_mrc["mrc_dir_disclosed"] + p_mrc["mrc_codir"] + p_mrc["mrc_single_factor"]
        + p_mrc["mrc_measured_cp_or_ss"] + p_mrc["mrc_lorenz_disclosed"] + p_mrc["mrc_physics_checked"] + p_mrc["mrc_stab_or_repro"]
    )
    mrc_cols = [
        "pair_id", "paper_id", "first_author", "pub_year", "rigor_tier",
        "mrc_control", "mrc_dir_disclosed", "mrc_codir", "mrc_single_factor",
        "mrc_measured_cp_or_ss", "mrc_lorenz_disclosed", "mrc_physics_checked", "mrc_stab_or_repro",
        "retro_audit_score_8",
    ]
    p_mrc[mrc_cols].to_csv(DATA / "mrc_retrospective_8pt_matrix.csv", index=False)

    mrc_corr_r, mrc_corr_p = stats.spearmanr(p_mrc["retro_audit_score_8"], p_mrc["lnR_zT_max"])
    mrc_year_r, mrc_year_p = stats.spearmanr(p_mrc["pub_year"], p_mrc["retro_audit_score_8"])

    pairs_df = pairs_df.merge(p_mrc[["pair_id", "retro_audit_score_8"]], on="pair_id", how="left")
    pairs_df["mrc_score_8"] = pairs_df["retro_audit_score_8"]  # backward-compatible alias
    pairs_df.to_csv(DATA / "paired_meta_dataset_verified.csv", index=False)

    # Save clean SQLite DB
    db_path = DATA / "nc_paired_audit.db"
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(db_path)
    papers_df.to_sql("papers_screened", conn, index=False)
    pairs_df.to_sql("paired_comparisons", conn, index=False)
    meas_df.to_sql("verified_measurements", conn, index=False)
    uniq_meas_df.to_sql("unique_samples", conn, index=False)
    conn.close()

    # Strict Survival Waterfall — explicitly distinguishing Step 4a (no fail) vs Step 4b (verified checked) (R3-M2!)
    n_pos_48 = int((prim_zt["lnR_zT_max"] > 0).sum())
    wf_steps = [
        ("1", "In-scope bulk/composite BST (2008-2026)", int(len(in_scope))),
        ("2", "Within-paper control present", int(len(prim_zt))),
        ("3", "Positive peak zT improvement claimed", n_pos_48),
        ("4a", "No algebraic or cross-direction fail (incl. 2 not_checkable)", int(((prim_zt["lnR_zT_max"] > 0) & (~prim_zt["pair_physics_fail"])).sum())),
        ("4b", "Explicitly physics-checked pass (excl. Wei 2020 & Qiu 2019)", int(((prim_zt["lnR_zT_max"] > 0) & prim_zt["pair_physics_checked"]).sum())),
        ("5", "Explicit co-directional (elec == therm; no fail)", int(((prim_zt["lnR_zT_max"] > 0) & prim_zt["is_codirectional"] & (~prim_zt["pair_physics_fail"])).sum())),
        ("6", "Single-factor isolated (Tier 1; 19 incl. Wei 2020, 18 checked)", int(((prim_zt["lnR_zT_max"] > 0) & (prim_zt["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor")).sum())),
        ("7", "Exceeds +15% floor (Tier 1; 17 total, 16 checked)", int(((prim_zt["lnR_zT_max"] > math.log(1.15)) & (prim_zt["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor")).sum())),
        ("8", "Exceeds +20% floor (Tier 1; 15 total, 14 checked)", int(((prim_zt["lnR_zT_max"] > math.log(1.20)) & (prim_zt["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor")).sum())),
        ("9", "Non-weak control (zT_ctrl >= 0.90; 12 total, 11 checked)", int(((prim_zt["lnR_zT_max"] > math.log(1.20)) & (prim_zt["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor") & (prim_zt["zT_max_ctrl"] >= 0.90)).sum())),
        ("10", "Competitive control (zT_ctrl >= 1.00; 9/9 physics-checked)", int(((prim_zt["lnR_zT_max"] > math.log(1.20)) & (prim_zt["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor") & (prim_zt["zT_max_ctrl"] >= 1.00) & prim_zt["pair_physics_checked"]).sum())),
        ("11", "Also reports stability/aging or reproducibility (8/8 checked)", int(((prim_zt["lnR_zT_max"] > math.log(1.20)) & (prim_zt["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor") & (prim_zt["zT_max_ctrl"] >= 1.00) & prim_zt["pair_physics_checked"] & (prim_zt["has_stability_aging"] | prim_zt["has_repro_stats"])).sum())),
    ]
    wf_df = pd.DataFrame([
        {
            "step_code": code,
            "gate_label": lbl,
            "n_papers": cnt,
            "pct_of_in_scope_57": round(cnt / len(in_scope) * 100.0, 1),
            "pct_of_positive_48": round(cnt / max(1, n_pos_48) * 100.0, 1),
        }
        for code, lbl, cnt in wf_steps
    ])
    wf_df.to_csv(DATA / "survival_waterfall.csv", index=False)

    # -----------------------------------------------------------------------
    # 7. SUBGROUPS + MULTIVARIABLE Cp REGRESSION + BH-FDR + LOO (R2-M8, R2-M9)
    # -----------------------------------------------------------------------
    sub_df = prim_zt.copy()
    sub_df["pub_era"] = pd.cut(sub_df["pub_year"], bins=[2007, 2017, 2021, 2027], labels=["2008-2017", "2018-2021", "2022-2026"]).astype(str)
    subgroup_rows = []
    for dim in ["cp_method", "material_form", "elec_direction", "extraction_method", "pub_era"]:
        for val, g in sub_df.groupby(dim):
            cb = cluster_bootstrap_mean(g["lnR_zT_max"].to_numpy(), g["paper_id"].to_numpy())
            subgroup_rows.append({
                "dimension": dim,
                "subgroup": str(val),
                "n_papers": int(len(g)),
                "mean_lnR": cb["mean"],
                "pct_equiv": cb["pct_equiv"],
                "ci_lo_pct": cb["pct_lo"],
                "ci_hi_pct": cb["pct_hi"],
                "ci_suppressed_small_n": cb["ci_suppressed_small_n"],
                "median_pct": cb["median_pct"],
                "median_ctrl_zT": round(float(g["zT_max_ctrl"].median()), 3),
                "median_mod_zT": round(float(g["zT_max_mod"].median()), 3),
                "pct_dir_unspecified": round(float((g["elec_direction"] == "unspecified").mean() * 100.0), 1),
            })
    subgroup_df = pd.DataFrame(subgroup_rows)
    subgroup_df.to_csv(DATA / "subgroup_meta_analyses.csv", index=False)

    # Multivariable OLS (HC3 SEs) adjusting cp_method for zT_ctrl, co-directionality, and fig_visual_read (R2-M8)
    reg_df = sub_df[sub_df["cp_method"].isin(["DSC_measured", "Dulong_Petit", "unspecified"])].copy()
    # Reference category = DSC_measured
    X_mat = np.column_stack([
        np.ones(len(reg_df)),
        (reg_df["cp_method"] == "Dulong_Petit").astype(float).to_numpy(),
        (reg_df["cp_method"] == "unspecified").astype(float).to_numpy(),
        (reg_df["zT_max_ctrl"] - 1.0).to_numpy(dtype=float),
        (reg_df["is_codirectional"]).astype(float).to_numpy(),
        (reg_df["extraction_method"] == "fig_visual_read").astype(float).to_numpy(),
    ])
    cp_multivar = ols_hc3(
        X_mat,
        reg_df["lnR_zT_max"].to_numpy(dtype=float),
        ["Intercept (DSC, zT_ctrl=1.0)", "cp=Dulong_Petit (vs DSC)", "cp=unspecified (vs DSC)", "zT_ctrl - 1.0", "is_codirectional", "extraction=fig_visual_read"],
    )
    # Unadjusted Kruskal-Wallis across the 3 main Cp groups (n=51: 30 DSC, 11 DP, 10 unspec)
    kw_cp_h, kw_cp_p = stats.kruskal(
        reg_df[reg_df["cp_method"] == "DSC_measured"]["lnR_zT_max"],
        reg_df[reg_df["cp_method"] == "Dulong_Petit"]["lnR_zT_max"],
        reg_df[reg_df["cp_method"] == "unspecified"]["lnR_zT_max"],
    )
    kw_ext_h, kw_ext_p = stats.kruskal(
        *[g["lnR_zT_max"].to_numpy() for _, g in sub_df.groupby("extraction_method") if len(g) >= 3]
    )
    kw_era_h, kw_era_p = stats.kruskal(
        *[g["lnR_zT_max"].to_numpy() for _, g in sub_df.groupby("pub_era")]
    )

    # Temporal trends + BH-FDR across exploratory family of 9 covariate/subgroup/temporal tests
    yr_ctrl_r, yr_ctrl_p = stats.spearmanr(sub_df["pub_year"], sub_df["zT_max_ctrl"])
    yr_mod_r, yr_mod_p = stats.spearmanr(sub_df["pub_year"], sub_df["zT_max_mod"])
    yr_lnr_r, yr_lnr_p = stats.spearmanr(sub_df["pub_year"], sub_df["lnR_zT_max"])
    yr_dir_r, yr_dir_p = stats.spearmanr(sub_df["pub_year"], sub_df["is_codirectional"].astype(int))

    exploratory_tests = [
        ("Kruskal-Wallis: Rigor Tiers 1-3", float(kw_p)),
        ("Mann-Whitney: Tier 1 vs Tier 3", float(p_13)),
        ("Kruskal-Wallis: Cp method (DSC/DP/unspec)", float(kw_cp_p)),
        ("Kruskal-Wallis: Extraction method", float(kw_ext_p)),
        ("Kruskal-Wallis: Publication era", float(kw_era_p)),
        ("Spearman: Retro Audit Score vs lnR", float(mrc_corr_p)),
        ("Spearman: Year vs Retro Audit Score", float(mrc_year_p)),
        ("Spearman: Year vs Control zT_max", float(yr_ctrl_p)),
        ("Spearman: Year vs Modified zT_max", float(yr_mod_p)),
        ("Spearman: Year vs lnR_zT_max", float(yr_lnr_p)),
        ("Spearman: Year vs Co-directionality", float(yr_dir_p)),
    ]
    bh_qs = benjamini_hochberg([p for _, p in exploratory_tests])
    fdr_table = [
        {"test_name": nm, "raw_p": float(f"{pv:.3e}"), "bh_fdr_q": qv}
        for (nm, pv), qv in zip(exploratory_tests, bh_qs)
    ]

    # Leave-One-Out Sensitivity (using paper-averaged mean + exact t/HKSJ CI)
    loo_rows = []
    for subset_name, sdf in [("All_Primary_53", prim_zt), ("Tier1_Strict_22", prim_zt[prim_zt["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor"])]:
        vals = sdf["lnR_zT_max"].to_numpy()
        pids = sdf["paper_id"].to_numpy()
        auths = sdf["first_author"].to_numpy()
        yrs = sdf["pub_year"].to_numpy()
        for i in range(len(sdf)):
            mask = np.ones(len(sdf), dtype=bool)
            mask[i] = False
            dl_loo = dersimonian_laird(vals[mask], np.full(mask.sum(), 2.0 * (1.0 - 0.5) * (0.11 ** 2)))
            loo_rows.append({
                "subset": subset_name,
                "omitted_paper_id": str(pids[i]),
                "omitted_study": f"{auths[i]} ({yrs[i]})",
                "omitted_lnR": round(float(vals[i]), 4),
                "loo_mu_re": dl_loo["mu_re"],
                "loo_pct_re": dl_loo["pct_re"],
                "loo_hksj_lo_pct": dl_loo["hksj_pct_lo"],
                "loo_hksj_hi_pct": dl_loo["hksj_pct_hi"],
                "loo_I2_pct": dl_loo["I2_pct"],
            })
    loo_df = pd.DataFrame(loo_rows)
    loo_df.to_csv(DATA / "leave_one_out_sensitivity.csv", index=False)

    # -----------------------------------------------------------------------
    # 8. ELECTRONIC mu_W & PAIRED m* AUDIT ON DEDUPLICATED PRIMARY PAIRS (R1-M5, R2-M6, R3-m7)
    # -----------------------------------------------------------------------
    prim_mw_rt = prim.dropna(subset=["lnR_muW", "lnR_zT_RT"])
    prim_mw_max = prim.dropna(subset=["lnR_muW", "lnR_zT_max"])
    sp_mw_rt_r, sp_mw_rt_p = stats.spearmanr(prim_mw_rt["lnR_muW"], prim_mw_rt["lnR_zT_RT"])
    pr_mw_rt_r, pr_mw_rt_p = stats.pearsonr(prim_mw_rt["lnR_muW"], prim_mw_rt["lnR_zT_RT"])
    sp_mw_max_r, sp_mw_max_p = stats.spearmanr(prim_mw_max["lnR_muW"], prim_mw_max["lnR_zT_max"])

    # m* sensitivity: single-sample absolute shift AND paired ratio shift!
    prim_mstar = prim.dropna(subset=["mstar_r1_ctrl", "mstar_r1_mod", "mstar_exact_ctrl", "mstar_exact_mod"]).copy()
    # Relative shift when moving from r_H=1.0 to exact r_H(eta): (m*_exact - m*_r1)/m*_r1 = r_H^(2/3) - 1
    abs_shift_mod_pct = ((prim_mstar["mstar_exact_mod"] - prim_mstar["mstar_r1_mod"]) / prim_mstar["mstar_r1_mod"] * 100.0)
    # Equivalent underestimation of assuming r_H=1.0 relative to exact: (m*_r1 - m*_exact)/m*_exact
    underest_r1_pct = ((prim_mstar["mstar_r1_mod"] - prim_mstar["mstar_exact_mod"]) / prim_mstar["mstar_exact_mod"] * 100.0)
    # Paired ratio distortion: delta ln(m*_mod/m*_ctrl) = lnR_mstar_exact - lnR_mstar_r1
    paired_ratio_diff_ln = (prim_mstar["lnR_mstar_exact"] - prim_mstar["lnR_mstar_r1"]).abs()
    paired_ratio_diff_pct = (np.exp(paired_ratio_diff_ln) - 1.0) * 100.0

    # -----------------------------------------------------------------------
    # 9. PROTOCOL-RESTORED MECHANISM EVIDENCE GRADING + FULL 53-PAPER MATRIX (R1-M2)
    # -----------------------------------------------------------------------
    # Mechanism domain type for Criterion 4 physical audit:
    MECH_DOMAIN = {
        "band_convergence_alignment": "electronic",
        "antisite_Te_stoichiometry": "electronic",
        "dislocation_array_defect": "phonon",
        "nanocomposite_heterointerfaces": "phonon",
        "nanotwin_grain_refinement": "phonon",
        "process_texture_engineering": "phonon",
        "bipolar_suppression": "bipolar_highT",
        "other": "other",
    }
    prim_lorenz = lorenz_sum_df[lorenz_sum_df["is_primary_pair"]].set_index("pair_id")
    mech_rows = []
    paper_mech_rows = []
    for mech, g in prim_zt.groupby("mechanism_family"):
        dom = MECH_DOMAIN.get(str(mech), "other")
        n_p = len(g)
        n_codir = int(g["is_codirectional"].sum())
        t1_g = g[g["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor"]
        n_t1 = len(t1_g)
        med_lnr = float(g["lnR_zT_max"].median())
        n_ex20_strong = int(((g["lnR_zT_max"] > math.log(1.20)) & (g["zT_max_ctrl"] >= 0.90) & g["is_codirectional"]).sum())
        n_micro = int(g["has_direct_micro_spec"].sum())
        n_stab = int(g["has_stability_aging"].sum())

        # Criterion 4 domain-specific physical consistency audit (restored from protocol!)
        lg = lorenz_sum_df[lorenz_sum_df["pair_id"].isin(g["pair_id"])]
        n_l_subst_rob = int((lg["degen_class"] == "Substantive_Robust_gt15pct_All_Inelastic").sum())
        n_l_subst_tot = int(lg["degen_class"].str.startswith("Substantive_").sum())
        n_l_tot = int(len(lg))

        mw_valid = g["lnR_muW"].dropna()
        med_lnr_muw = float(mw_valid.median()) if len(mw_valid) else np.nan
        n_t1_muw_pos = int((t1_g["lnR_muW"].dropna() > 0).sum())

        if dom == "phonon":
            crit4_pass = (n_l_subst_rob >= 2)
            crit4_note = f"Phonon: {n_l_subst_rob}/{n_l_subst_tot} substantive kL claims Lorenz-robust (of {n_l_tot} tested)"
        elif dom == "electronic":
            crit4_pass = (not np.isnan(med_lnr_muw) and med_lnr_muw > 0) and (n_t1_muw_pos >= 2)
            crit4_note = f"Electronic: median lnR_muW={med_lnr_muw:+.3f} ({n_t1_muw_pos} Tier 1 with muW gain)" if not np.isnan(med_lnr_muw) else "Electronic: insufficient muW data"
        elif dom == "bipolar_highT":
            # Explicitly honest: RT database lacks direct high-T kappa_b extraction across all 5 papers!
            crit4_pass = False
            crit4_note = "High-T bipolar: direct high-T kappa_b not extracted across all studies (capped at Grade B)"
        else:
            crit4_pass = False
            crit4_note = "Mixed/unclassified mechanism"

        # Formal Boolean Grade A-D rules
        if n_t1 >= 3 and n_ex20_strong >= 2 and n_micro >= 2 and med_lnr >= math.log(1.15) and crit4_pass:
            grade = "A (Strong Confirmed)"
        elif n_t1 >= 1 and (n_ex20_strong >= 1 or med_lnr >= math.log(1.15)) and n_micro >= 1:
            grade = "B (Moderate / Conditional)"
        elif n_p >= 1 and med_lnr > 0:
            grade = "C (Weak / Unverified)"
        else:
            grade = "D (Refuted / Artifact-Dominated)"

        mech_rows.append({
            "mechanism_family": mech,
            "domain_type": dom,
            "n_primary_papers": n_p,
            "n_codirectional": n_codir,
            "n_strict_tier1": n_t1,
            "median_lnR_zT_max": round(med_lnr, 4),
            "median_pct_gain": round((math.exp(med_lnr) - 1.0) * 100.0, 1),
            "n_exceed20_strongCtrl_codir": n_ex20_strong,
            "n_direct_micro_spec": n_micro,
            "n_stability_aging": n_stab,
            "lorenz_robust_substantive": f"{n_l_subst_rob}/{n_l_subst_tot} (of {n_l_tot})",
            "median_lnR_muW": round(med_lnr_muw, 4) if not np.isnan(med_lnr_muw) else None,
            "criterion4_pass": crit4_pass,
            "criterion4_audit": crit4_note,
            "evidence_grade": grade,
        })

        for _, rr in g.iterrows():
            lcls = prim_lorenz.loc[rr["pair_id"], "degen_class"] if rr["pair_id"] in prim_lorenz.index else "not_tested"
            paper_mech_rows.append({
                "pair_id": rr["pair_id"], "paper_id": rr["paper_id"], "study": f"{rr['first_author']} ({rr['pub_year']})",
                "mechanism_family": mech, "rigor_tier": rr["rigor_tier"],
                "zT_max_ctrl": rr["zT_max_ctrl"], "zT_max_mod": rr["zT_max_mod"],
                "pct_gain_zT_max": round((math.exp(rr["lnR_zT_max"]) - 1.0) * 100.0, 1),
                "lnR_muW": rr["lnR_muW"], "lorenz_degen_class": lcls,
                "has_direct_micro_spec": rr["has_direct_micro_spec"],
                "has_stability_aging": rr["has_stability_aging"],
                "family_grade": grade,
            })

    mech_df = pd.DataFrame(mech_rows).sort_values(["evidence_grade", "n_primary_papers"], ascending=[True, False])
    mech_df.to_csv(DATA / "mechanism_evidence_grades.csv", index=False)
    pd.DataFrame(paper_mech_rows).sort_values(["mechanism_family", "pub_year" if "pub_year" in paper_mech_rows[0] else "pair_id"]).to_csv(
        DATA / "mechanism_53_paper_matrix.csv", index=False
    )

    # -----------------------------------------------------------------------
    # 10. EXACT PRISMA 300 -> 124 -> 71 -> 57 -> 53 & PUBLISHER ACCESSIBILITY AUDIT (R3-M1)
    # -----------------------------------------------------------------------
    raw_bib = pd.read_csv(REPO_ROOT / "data/processed/papers.csv")
    raw_bib["publisher_group"] = raw_bib["doi"].map(doi_publisher_group)
    pdf_dir = REPO_ROOT / "data/raw/pdfs"
    local_pdfs = sorted(p.name for p in pdf_dir.glob("*.pdf"))
    s71_df = papers_df.copy()
    s71_df["publisher_group"] = s71_df["doi"].map(doi_publisher_group)
    in_sc_df = s71_df[s71_df["is_in_scope_bulk_2008_2026"] == True]
    pair_53_df = in_sc_df[in_sc_df["has_within_paper_control"] == True]

    # Map each local PDF to publisher via DOI substring in filename
    pdf_pubs = []
    for fn in local_pdfs:
        low = fn.lower()
        if "10.1016_" in low: pub = "Elsevier"
        elif "10.1002_" in low: pub = "Wiley"
        elif "10.1021_" in low: pub = "ACS"
        elif "10.1039_" in low: pub = "RSC"
        elif "10.1038_" in low: pub = "Nature Portfolio"
        elif "10.1007_" in low: pub = "Springer"
        elif "10.1063_" in low or "10.1103_" in low: pub = "AIP / APS"
        elif "10.3390_" in low: pub = "MDPI"
        elif "10.1088_" in low: pub = "IOP"
        elif "10.1126_" in low: pub = "AAAS (Science)"
        else: pub = "Other"
        pdf_pubs.append(pub)
    pdf_pub_s = pd.Series(pdf_pubs).value_counts()

    pub_groups = ["Elsevier", "Wiley", "ACS", "RSC", "Springer", "AIP / APS", "MDPI", "Nature Portfolio", "IOP", "AAAS (Science)", "Other"]
    pub_rows = []
    for pg in pub_groups:
        n300 = int((raw_bib["publisher_group"] == pg).sum())
        n124 = int(pdf_pub_s.get(pg, 0))
        n71 = int((s71_df["publisher_group"] == pg).sum())
        n57 = int((in_sc_df["publisher_group"] == pg).sum())
        n53 = int((pair_53_df["publisher_group"] == pg).sum())
        pub_rows.append({
            "publisher_group": pg,
            "bib_300": n300, "bib_300_pct": round(n300 / 300.0 * 100.0, 1),
            "retrieved_124": n124, "retrieval_rate_pct": round(n124 / max(1, n300) * 100.0, 1),
            "screened_71": n71,
            "in_scope_57": n57, "in_scope_57_pct": round(n57 / 57.0 * 100.0, 1),
            "paired_53": n53, "paired_53_pct": round(n53 / 53.0 * 100.0, 1),
        })
    pub_audit_df = pd.DataFrame(pub_rows)
    pub_audit_df.to_csv(DATA / "prisma_publisher_audit.csv", index=False)

    # -----------------------------------------------------------------------
    # 11. ASSEMBLE MASTER JSON SUMMARY (v2.0)
    # -----------------------------------------------------------------------
    prim_lor = lorenz_sum_df[lorenz_sum_df["is_primary_pair"]]
    subst_all = lorenz_sum_df[lorenz_sum_df["degen_class"].str.startswith("Substantive_")]
    subst_prim = prim_lor[prim_lor["degen_class"].str.startswith("Substantive_")]

    summary = {
        "environment_versions": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "pandas": pd.__version__,
            "scipy": scipy.__version__,
            "sqlite3": sqlite3.sqlite_version,
        },
        "prisma_counts": {
            "bibliographic_corpus": 300,
            "unretrieved_paywall_or_access": 176,
            "local_verified_pdfs": 124,
            "excluded_pre_bulk_screen_53": {
                "thin_films_flexible_coatings": 31,
                "device_modeling_barriers_integration": 6,
                "review_articles": 5,
                "theory_dft_only": 2,
                "external_metrology_benchmark_Kumari2025": 1,
                "non_BST_or_ribbons_or_conference_or_nonEnglish_or_prescreen_excluded": 8,
            },
            "bulk_composite_candidates_screened": int(len(papers_df)),
            "in_scope_bulk_composite_2008_2026": int(len(in_scope)),
            "excluded_from_71": papers_df[papers_df["is_in_scope_bulk_2008_2026"] == False]["exclusion_reason"].value_counts(dropna=False).to_dict(),
            "unpaired_in_scope_4": in_scope[in_scope["has_within_paper_control"] == False][["paper_id", "first_author", "pub_year", "doi"]].to_dict(orient="records"),
            "paired_eligible_papers": int(len(paired_papers)),
            "pairable_rate_of_in_scope_pct": round(len(paired_papers) / max(1, len(in_scope)) * 100.0, 1),
            "papers_with_extracted_pairs": int(pairs_df["paper_id"].nunique()),
            "total_verified_pairs": int(len(pairs_df)),
            "primary_pairs_total": int(len(prim)),
            "strict_tier1_papers": int((prim["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor").sum()),
            "strict_tier1_rate_of_in_scope_pct": round((prim["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor").sum() / max(1, len(in_scope)) * 100.0, 1),
            "non_final_pdf_versions_in_scope": [
                {"paper_id": 222, "study": "Fortulan 2024", "status": "arXiv_preprint_copy", "in_paired_53": True},
                {"paper_id": 199, "study": "Song 2024", "status": "arXiv_preprint_copy", "in_paired_53": False},
                {"paper_id": 8, "study": "Deng 2018 (Sci. Adv.)", "status": "author_manuscript_copy", "in_paired_53": True},
            ],
            "cp_method_in_scope_57": in_scope["cp_method"].value_counts().to_dict(),
            "cp_method_paired_53": prim_zt["cp_method"].value_counts().to_dict(),
            "lorenz_model_in_scope_57": in_scope["lorenz_model"].value_counts().to_dict(),
            "rH_assumed_in_scope_57": in_scope["r_H_assumed"].value_counts().to_dict(),
            "direction_omission_denominators": {
                "in_scope_57_unspecified": int(((in_scope["elec_direction"] == "unspecified") | (in_scope["therm_direction"] == "unspecified")).sum()),
                "paired_53_unspecified": int(((prim["elec_direction"] == "unspecified") | (prim["therm_direction"] == "unspecified")).sum()),
                "paired_53_tier3_only": int((prim["rigor_tier"] == "Tier3_Direction_Unreported").sum()),
                "paired_53_non_codirectional_total": int((~prim["is_codirectional"]).sum()),
            },
        },
        "validation_v2": val_summary,
        "survival_zT_max_primary": {
            "overall_all_tiers": cluster_bootstrap_mean(prim_zt["lnR_zT_max"].to_numpy(), prim_zt["paper_id"].to_numpy()),
            "by_tier": tier_stats_max,
            "all_pairs_clustered_by_tier": all_tier_stats,
            "between_tier_tests": between_tier_tests,
        },
        "survival_zT_RT_primary": {
            "overall": cluster_bootstrap_mean(prim_rt["lnR_zT_RT"].to_numpy(), prim_rt["paper_id"].to_numpy()),
            "tier1_only": cluster_bootstrap_mean(t1_rt["lnR_zT_RT"].to_numpy(), t1_rt["paper_id"].to_numpy()),
        },
        "survival_zT_avg_primary": {
            "overall_all_tiers": cluster_bootstrap_mean(prim_avg["lnR_zT_avg"].to_numpy(), prim_avg["paper_id"].to_numpy()),
            "tier1_only": cluster_bootstrap_mean(t1_avg["lnR_zT_avg"].to_numpy(), t1_avg["paper_id"].to_numpy()),
        },
        "shared_3metric_intersection": {
            "tier1_shared3_n": int(len(t1_shared3)),
            "tier1_shared3_zT_RT": cluster_bootstrap_mean(t1_shared3["lnR_zT_RT"].to_numpy(), t1_shared3["paper_id"].to_numpy()),
            "tier1_shared3_zT_max": cluster_bootstrap_mean(t1_shared3["lnR_zT_max"].to_numpy(), t1_shared3["paper_id"].to_numpy()),
            "tier1_shared3_zT_avg": cluster_bootstrap_mean(t1_shared3["lnR_zT_avg"].to_numpy(), t1_shared3["paper_id"].to_numpy()),
            "tier1_shared3_wilcoxon_max_vs_RT_p": float(f"{w_rt_max.pvalue:.3e}") if w_rt_max else None,
            "tier1_shared3_wilcoxon_avg_vs_max_p": float(f"{w_avg_max.pvalue:.3e}") if w_avg_max else None,
            "all_tiers_shared3_n": int(len(all_shared3)),
            "all_tiers_shared3_zT_RT": cluster_bootstrap_mean(all_shared3["lnR_zT_RT"].to_numpy(), all_shared3["paper_id"].to_numpy()),
            "all_tiers_shared3_zT_max": cluster_bootstrap_mean(all_shared3["lnR_zT_max"].to_numpy(), all_shared3["paper_id"].to_numpy()),
            "all_tiers_shared3_zT_avg": cluster_bootstrap_mean(all_shared3["lnR_zT_avg"].to_numpy(), all_shared3["paper_id"].to_numpy()),
        },
        "lorenz_stress_test_v2": {
            "f_candolfi_anchor": f_candolfi,
            "L_spb_candolfi_ctrl_166uVK": L_spb_candolfi_ctrl,
            "n_pairs_tested_all": int(len(lorenz_sum_df)),
            "n_primary_pairs_tested": int(len(prim_lor)),
            "n_bipolar_300K_flagged_all": int(lorenz_sum_df["bipolar_300K_flag"].sum()),
            "n_bipolar_300K_flagged_primary": int(prim_lor["bipolar_300K_flag"].sum()),
            "degen_class_counts_all": lorenz_sum_df["degen_class"].value_counts().to_dict(),
            "degen_class_counts_primary": prim_lor["degen_class"].value_counts().to_dict(),
            "degen_class_full_f_primary": prim_lor["degen_class_full_f"].value_counts().to_dict(),
            "substantive_claims_gt15pct_at_SPB_all": {
                "total": int(len(subst_all)),
                "robust_at_candolfi_f": int((subst_all["degen_class"] == "Substantive_Robust_gt15pct_All_Inelastic").sum()),
                "attenuated_lt15pct_at_candolfi_f": int((subst_all["degen_class"] == "Substantive_Attenuated_lt15pct_at_Candolfi_f").sum()),
                "sign_flip_at_candolfi_f": int((subst_all["degen_class"] == "Substantive_SignFlip_at_Candolfi_f").sum()),
                "pct_robust": round(float((subst_all["degen_class"] == "Substantive_Robust_gt15pct_All_Inelastic").mean() * 100.0), 1),
            },
            "substantive_claims_gt15pct_at_SPB_primary": {
                "total": int(len(subst_prim)),
                "robust_at_candolfi_f": int((subst_prim["degen_class"] == "Substantive_Robust_gt15pct_All_Inelastic").sum()),
                "attenuated_lt15pct_at_candolfi_f": int((subst_prim["degen_class"] == "Substantive_Attenuated_lt15pct_at_Candolfi_f").sum()),
                "sign_flip_at_candolfi_f": int((subst_prim["degen_class"] == "Substantive_SignFlip_at_Candolfi_f").sum()),
                "pct_robust": round(float((subst_prim["degen_class"] == "Substantive_Robust_gt15pct_All_Inelastic").mean() * 100.0), 1),
            },
            "unif_class_counts_all": lorenz_sum_df["unif_class"].value_counts().to_dict(),
            "unif_class_counts_primary": prim_lor["unif_class"].value_counts().to_dict(),
            "n_nonpos_at_L244_all": int(lorenz_sum_df["nonpos_at_L244"].sum()),
            "n_nonpos_at_L244_primary": int(prim_lor["nonpos_at_L244"].sum()),
            "n_subcahill_031_at_spb_primary": int(prim_lor["subcahill_031_at_spb"].sum()),
            "n_subcahill_031_at_candolfi_f_primary": int(prim_lor["subcahill_031_at_candolfi_f"].sum()),
            "median_delta_kL_spb_vs_candolfi_f_all": round(float(lorenz_sum_df["delta_kL_mod_spb_vs_candolfi_f"].median()), 3),
            "median_delta_kL_spb_vs_candolfi_f_primary": round(float(prim_lor["delta_kL_mod_spb_vs_candolfi_f"].median()), 3),
            "median_delta_kL_165_vs_125_all": round(float(lorenz_sum_df["delta_kL_mod_165_vs_125"].median()), 3),
            "median_delta_kL_165_vs_125_primary": round(float(prim_lor["delta_kL_mod_165_vs_125"].median()), 3),
            "wf_propagation_primary": {
                "median_amp_ktot_over_kL": round(float(prim_lor["wf_amp_mod_ktot_over_kL"].dropna().median()), 2),
                "max_amp_ktot_over_kL": round(float(prim_lor["wf_amp_mod_ktot_over_kL"].dropna().max()), 2),
                "median_mod_kL_rel_sd_with10pctL_pct": round(float(prim_lor["wf_rel_sd_kL_mod_withL_pct"].dropna().median()), 1),
                "median_pair_sd_lnRkL_noL_pct": round(float(prim_lor["wf_pair_sd_lnRkL_noL_pct"].dropna().median()), 1),
                "median_pair_sd_lnRkL_withL_pct": round(float(prim_lor["wf_pair_sd_lnRkL_withL_pct"].dropna().median()), 1),
            },
        },
        "weak_baseline_confounding_v2": {
            "sensitivity_battery": baseline_sens,
            "prespecified_lt100_split": {
                "n_lt100": int(len(w10)), "n_ge100": int(len(s10)),
                "median_lt100_pct": round((math.exp(float(np.median(w10))) - 1.0) * 100.0, 1),
                "median_ge100_pct": round((math.exp(float(np.median(s10))) - 1.0) * 100.0, 1),
                "mannwhitney_U": round(float(u10), 1), "p_two_sided": float(f"{p10:.3e}"),
            },
            "exploratory_lt090_split": {
                "n_lt090": int(len(w09)), "n_ge090": int(len(s09)),
                "median_lt090_pct": round((math.exp(float(np.median(w09))) - 1.0) * 100.0, 1),
                "median_ge090_pct": round((math.exp(float(np.median(s09))) - 1.0) * 100.0, 1),
                "mannwhitney_U": round(float(u09), 1), "p_two_sided": float(f"{p09:.3e}"),
            },
            "axis_matched_kumari2025": axis_matched_kumari,
        },
        "publication_bias_and_dose_selection_v2": {
            "classical_egger_status": "not_assessable_49_of_53_papers_omit_replicate_variances",
            "n_papers_reporting_repro_stats": int(prim_zt["has_repro_stats"].sum()),
            "skewness_lnR": round(float(stats.skew(y_all_pb)), 3),
            "primary_negative_or_null_count": int((y_all_pb <= 0).sum()),
            "tier3_negative_or_null_count": int((g_t3 <= 0).sum()),
            "all_pairs_negative_or_null_count": int((all_zt["lnR_zT_max"].to_numpy() <= 0).sum()),
            "all_pairs_total": int(len(all_zt)),
            "candolfi_2025_lnR_boundary": round(float(prim_zt[prim_zt["paper_id"] == 167]["lnR_zT_max"].iloc[0]), 4),
            "caliper_sensitivity": caliper_rows,
            "optimal_dose_mc_highlights": [r for r in mc_rows if r["n_doses_m"] in (1, 4, 5, 6) and r["dose_sd_sigma"] == 0.08],
        },
        "cp_method_multivariable_and_fdr": {
            "cp_unadjusted_kw_3group_n51": {"H": round(float(kw_cp_h), 3), "df": 2, "p_two_sided": float(f"{kw_cp_p:.3e}")},
            "cp_multivariable_ols_hc3_n51": cp_multivar,
            "fig_visual_read_n4": subgroup_df[(subgroup_df["dimension"] == "extraction_method") & (subgroup_df["subgroup"] == "fig_visual_read")].to_dict(orient="records"),
            "bh_fdr_exploratory_family": fdr_table,
        },
        "retrospective_audit_and_temporal": {
            "retro_score_mean_of_8": round(float(p_mrc["retro_audit_score_8"].mean()), 2),
            "retro_score_median_of_8": float(p_mrc["retro_audit_score_8"].median()),
            "retro_score_max_observed": int(p_mrc["retro_audit_score_8"].max()),
            "retro_score_8_of_8_count": int((p_mrc["retro_audit_score_8"] == 8).sum()),
            "retro_vs_lnR_spearman_r": round(float(mrc_corr_r), 4),
            "retro_vs_lnR_p": float(f"{mrc_corr_p:.3e}"),
            "year_vs_retro_spearman_r": round(float(mrc_year_r), 4),
            "year_vs_retro_p": float(f"{mrc_year_p:.3e}"),
            "year_vs_ctrl_zT_spearman_r": round(float(yr_ctrl_r), 4),
            "year_vs_ctrl_zT_p": float(f"{yr_ctrl_p:.3e}"),
            "year_vs_mod_zT_spearman_r": round(float(yr_mod_r), 4),
            "year_vs_mod_zT_p": float(f"{yr_mod_p:.3e}"),
            "year_vs_lnR_spearman_r": round(float(yr_lnr_r), 4),
            "year_vs_lnR_p": float(f"{yr_lnr_p:.3e}"),
            "year_vs_codir_spearman_r": round(float(yr_dir_r), 4),
            "year_vs_codir_p": float(f"{yr_dir_p:.3e}"),
        },
        "leave_one_out_ranges": {
            "all_primary_53_pct_min": float(loo_df[loo_df["subset"] == "All_Primary_53"]["loo_pct_re"].min()),
            "all_primary_53_pct_max": float(loo_df[loo_df["subset"] == "All_Primary_53"]["loo_pct_re"].max()),
            "tier1_22_pct_min": float(loo_df[loo_df["subset"] == "Tier1_Strict_22"]["loo_pct_re"].min()),
            "tier1_22_pct_max": float(loo_df[loo_df["subset"] == "Tier1_Strict_22"]["loo_pct_re"].max()),
        },
        "survival_waterfall": wf_df.to_dict(orient="records"),
        "electronic_muW_vs_rH_primary_dedup": {
            "n_primary_pairs_with_muW_and_zTRT": int(len(prim_mw_rt)),
            "n_primary_pairs_with_muW_and_zTmax": int(len(prim_mw_max)),
            "spearman_lnR_muW_vs_zTRT": {"rho": round(float(sp_mw_rt_r), 4), "p": float(f"{sp_mw_rt_p:.3e}"), "n": int(len(prim_mw_rt))},
            "pearson_lnR_muW_vs_zTRT": {"r": round(float(pr_mw_rt_r), 4), "p": float(f"{pr_mw_rt_p:.3e}"), "n": int(len(prim_mw_rt))},
            "spearman_lnR_muW_vs_zTmax": {"rho": round(float(sp_mw_max_r), 4), "p": float(f"{sp_mw_max_p:.3e}"), "n": int(len(prim_mw_max))},
            "n_primary_pairs_with_both_mstar": int(len(prim_mstar)),
            "n_all_pairs_with_both_mstar": int(pairs_df["lnR_mstar_exact"].notna().sum()),
            "median_mstar_increase_exact_rH_over_r1_pct": round(float(abs_shift_mod_pct.median()), 2),
            "median_mstar_underest_by_r1_pct": round(float(underest_r1_pct.median()), 2),
            "max_theoretical_rH_mstar_increase_pct": round((1.1781 ** (2.0 / 3.0) - 1.0) * 100.0, 2),
            "median_paired_ratio_distortion_abs_pct": round(float(paired_ratio_diff_pct.median()), 2),
            "max_paired_ratio_distortion_abs_pct": round(float(paired_ratio_diff_pct.max()), 2),
        },
    }

    (DATA / "nc_audit_master_stats.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n=== MASTER NC AUDIT SUMMARY v2.0 ===")
    print("Unique samples:", val_summary["unique_samples_deduplicated"], "| Contradictions:", val_summary["shared_sample_status_contradictions"])
    print("Orthogonal algebraic (unique):", val_summary["orthogonal_algebraic_unique"])
    print("Orthogonal direction (unique):", val_summary["orthogonal_direction_unique"])
    print("Lorenz substantive primary:", summary["lorenz_stress_test_v2"]["substantive_claims_gt15pct_at_SPB_primary"])
    print("Lorenz degen primary classes:", summary["lorenz_stress_test_v2"]["degen_class_counts_primary"])
    print("Tier 1 zT_avg:", summary["survival_zT_avg_primary"]["tier1_only"])
    print("Shared 3-metric Tier 1 (n=%d):" % summary["shared_3metric_intersection"]["tier1_shared3_n"],
          summary["shared_3metric_intersection"]["tier1_shared3_zT_RT"]["pct_equiv"],
          summary["shared_3metric_intersection"]["tier1_shared3_zT_max"]["pct_equiv"],
          summary["shared_3metric_intersection"]["tier1_shared3_zT_avg"]["pct_equiv"])
    print("Between-tier tests:", between_tier_tests)
    print("\n=== MECHANISM EVIDENCE GRADES v2.0 ===")
    print(mech_df[["mechanism_family", "n_primary_papers", "n_strict_tier1", "median_pct_gain", "lorenz_robust_substantive", "criterion4_pass", "evidence_grade"]].to_string(index=False))


if __name__ == "__main__":
    main()
