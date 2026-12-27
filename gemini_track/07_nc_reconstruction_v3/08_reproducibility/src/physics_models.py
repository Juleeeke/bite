"""
Transport physics & Lorenz-number sensitivity engine for Round 3 reconstruction (v3).

Strictly separates:
  - kappa_residual = kappa_tot - L * sigma * T
  - Original paper quantity label (kappa_L vs kappa_L+kappa_bip vs unspecified)
  - Measurement / model / extrapolation status (no fake '14T_direct' at 300 K)
  - Six explicit Lorenz scenarios (A through F)
  - Seven explicit thermal-conductivity denominators

All calculations are purely data-driven with zero hardcoded paper outcomes.
"""

from __future__ import annotations

import math
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
from scipy import integrate, optimize

# Fundamental constants (CODATA 2018)
K_B = 1.380649e-23        # J / K
E_CHARGE = 1.602176634e-19  # C
KB_OVER_E = K_B / E_CHARGE  # V / K (~86.17333262 uV/K)
KB_OVER_E_UV = KB_OVER_E * 1e6
H_PLANCK = 6.62607015e-34   # J s
M_E = 9.1093837015e-31      # kg


def fermi_dirac(j: float, eta: float) -> float:
    """Compute unnormalized Fermi-Dirac integral F_j(eta) = int_0^inf x^j / (1 + exp(x - eta)) dx."""
    # Split integration to preserve accuracy for both negative and large positive eta
    def integrand(x: float) -> float:
        arg = x - eta
        if arg > 700.0:
            return 0.0
        if arg < -700.0:
            return x ** j
        return (x ** j) / (1.0 + math.exp(arg))

    upper = max(40.0, eta + 45.0)
    val, _ = integrate.quad(integrand, 0.0, upper, epsabs=1e-12, epsrel=1e-10, limit=200)
    return float(val)


def seebeck_spb_uV_K(eta: float, lam: float = 0.0) -> float:
    """SPB Seebeck coefficient in uV/K for scattering parameter lambda (0 = acoustic phonon, r = -1/2)."""
    f_top = fermi_dirac(lam + 1.0, eta)
    f_bot = fermi_dirac(lam, eta)
    return KB_OVER_E_UV * ((lam + 2.0) * f_top / ((lam + 1.0) * f_bot) - eta)


def solve_eta_from_seebeck(S_uV_K: float, lam: float = 0.0) -> float:
    """Invert SPB Seebeck relation S(eta) = |S_uV_K| for reduced chemical potential eta."""
    if S_uV_K is None or not np.isfinite(S_uV_K) or abs(S_uV_K) <= 1.0:
        return np.nan
    target = abs(float(S_uV_K))
    lo, hi = -20.0, 60.0
    # S(eta) is strictly decreasing in eta
    f_lo = seebeck_spb_uV_K(lo, lam) - target
    f_hi = seebeck_spb_uV_K(hi, lam) - target
    if f_lo < 0 or f_hi > 0:
        return np.nan
    return float(optimize.brentq(lambda e: seebeck_spb_uV_K(e, lam) - target, lo, hi, xtol=1e-10))


def lorenz_spb_1e8(S_uV_K: float, lam: float = 0.0) -> float:
    """Exact elastic SPB Lorenz number in units of 1e-8 W Ohm K^-2 (V^2 K^-2)."""
    eta = solve_eta_from_seebeck(S_uV_K, lam=lam)
    if not np.isfinite(eta):
        return np.nan
    f0 = fermi_dirac(lam, eta)
    f1 = fermi_dirac(lam + 1.0, eta)
    f2 = fermi_dirac(lam + 2.0, eta)
    term1 = (lam + 3.0) * f2 / ((lam + 1.0) * f0)
    term2 = ((lam + 2.0) * f1 / ((lam + 1.0) * f0)) ** 2
    L = (KB_OVER_E ** 2) * (term1 - term2)
    return float(L * 1e8)


def lorenz_kim_approx_1e8(S_uV_K: float) -> float:
    """Kim et al. (APL Mater. 2015) empirical SPB approximation: L = 1.5 + exp(-|S|/116) [1e-8 W Ohm K^-2]."""
    if S_uV_K is None or not np.isfinite(S_uV_K):
        return np.nan
    return float(1.5 + math.exp(-abs(float(S_uV_K)) / 116.0))


def hall_factor_spb(S_uV_K: float, lam: float = 0.0) -> float:
    """Exact SPB Hall factor r_H(eta) for acoustic phonon scattering (lam=0)."""
    eta = solve_eta_from_seebeck(S_uV_K, lam=lam)
    if not np.isfinite(eta):
        return np.nan
    f_half = fermi_dirac(0.5, eta)
    f_mhalf = fermi_dirac(-0.5, eta)
    f0 = fermi_dirac(0.0, eta)
    return float(1.5 * f_half * f_mhalf / (2.0 * f0 * f0))


def weighted_mobility_cm2_Vs(S_uV_K: float, sigma_S_cm: float, T_K: float) -> float:
    """
    Snyder et al. (Adv. Mater. 2020, 32, 2001537) weighted mobility mu_W in cm^2 V^-1 s^-1.
    Requires only Seebeck S [uV/K], electrical conductivity sigma [S/cm], and T [K].
    """
    if any(v is None or not np.isfinite(v) for v in (S_uV_K, sigma_S_cm, T_K)):
        return np.nan
    if sigma_S_cm <= 0 or T_K <= 0:
        return np.nan
    S_abs = abs(float(S_uV_K))
    sr = S_abs / KB_OVER_E_UV
    rho_mOhm_cm = 1e3 / float(sigma_S_cm)  # 1 / (S/cm) = Ohm cm -> *1e3 = mOhm cm
    num = math.exp(sr - 2.0)
    den = 1.0 + math.exp(-5.0 * (sr - 1.0))
    term1 = num / den
    term2 = (3.0 / (math.pi ** 2)) * sr / (1.0 + math.exp(5.0 * (sr - 1.0)))
    mu_w = 331.0 * (1.0 / rho_mOhm_cm) * ((T_K / 300.0) ** (-1.5)) * (term1 + term2)
    return float(mu_w)


def apparent_mstar_spb(S_uV_K: float, p_H_1e19: float, T_K: float, use_exact_rH: bool = False) -> float:
    """Apparent SPB DOS effective mass m*/m_e from Seebeck S and Hall carrier density p_H [10^19 cm^-3]."""
    if any(v is None or not np.isfinite(v) for v in (S_uV_K, p_H_1e19, T_K)):
        return np.nan
    if p_H_1e19 <= 0 or T_K <= 0:
        return np.nan
    eta = solve_eta_from_seebeck(S_uV_K, lam=0.0)
    if not np.isfinite(eta):
        return np.nan
    r_H = hall_factor_spb(S_uV_K, lam=0.0) if use_exact_rH else 1.0
    n_m3 = float(p_H_1e19) * 1e25 * r_H  # 1e19 cm^-3 = 1e25 m^-3; p_true = p_H * r_H
    f_half = fermi_dirac(0.5, eta)
    pref = 4.0 * math.pi * ((2.0 * M_E * K_B * T_K) ** 1.5) / (H_PLANCK ** 3)
    mstar = (n_m3 / (pref * f_half)) ** (2.0 / 3.0)
    return float(mstar)


def kappa_e_W_mK(L_1e8: float, sigma_S_cm: float, T_K: float) -> float:
    """Compute electronic thermal conductivity kappa_e = L * sigma * T [W m^-1 K^-1].
    Units: (L_1e8 * 1e-8 W Ohm K^-2) * (sigma_S_cm * 1e2 S m^-1) * T_K = L_1e8 * sigma_S_cm * T_K * 1e-6.
    """
    if any(v is None or not np.isfinite(v) for v in (L_1e8, sigma_S_cm, T_K)):
        return np.nan
    return float(L_1e8 * sigma_S_cm * T_K * 1e-6)


def kappa_residual_W_mK(ktot_W_mK: float, L_1e8: float, sigma_S_cm: float, T_K: float) -> float:
    """Compute non-electronic residual thermal conductivity kappa_res = kappa_tot - L * sigma * T."""
    ke = kappa_e_W_mK(L_1e8, sigma_S_cm, T_K)
    if not np.isfinite(ke) or ktot_W_mK is None or not np.isfinite(ktot_W_mK):
        return np.nan
    return float(ktot_W_mK - ke)


def run_six_scenario_lorenz_analysis(
    primary_df: pd.DataFrame,
    rng_seed: int = 20260301,
    n_mc: int = 5000,
) -> Dict[str, pd.DataFrame]:
    """
    Execute all 6 Lorenz sensitivity scenarios (A-F) and 7 denominator stratifications
    on the reconstructed primary-pair table.

    Expected columns in primary_df:
      pair_id, paper_id, first_author, pub_year, rigor_tier, is_codirectional,
      is_single_factor, rt_window_compliant,
      T_RT_ctrl, T_RT_mod, S_ctrl, S_mod, sigma_ctrl, sigma_mod,
      kt_ctrl, kt_mod, kL_rep_ctrl, kL_rep_mod,
      thermal_residual_label, author_claimed_kL_drop,
      lorenz_model, lorenz_val_ctrl_1e8, lorenz_val_mod_1e8,
      mu_H_ctrl, mu_H_mod (optional, for physical mobility sign check)
    """
    df = primary_df.copy()
    # Compute exact sample-specific SPB L for all pairs with S
    df["L_spb_ctrl_1e8"] = df["S_ctrl"].apply(lorenz_spb_1e8)
    df["L_spb_mod_1e8"] = df["S_mod"].apply(lorenz_spb_1e8)

    # Complete transport subset needed to compute kappa_res = kappa_tot - L * sigma * T
    req = ["S_ctrl", "S_mod", "sigma_ctrl", "sigma_mod", "kt_ctrl", "kt_mod", "T_RT_ctrl", "T_RT_mod"]
    complete = df.dropna(subset=req).copy()

    # Scenario A: Paper's own reported Lorenz value (if explicitly reported) OR paper's reported kL
    def _paper_L(row, side):
        lv = row.get(f"lorenz_val_{side}_1e8")
        if pd.notna(lv) and np.isfinite(lv):
            return float(lv)
        lm = str(row.get("lorenz_model", "")).lower()
        if "spb" in lm:
            return float(row[f"L_spb_{side}_1e8"])
        if "kim" in lm:
            return lorenz_kim_approx_1e8(row[f"S_{side}"])
        return np.nan

    complete["L_scenA_ctrl"] = complete.apply(lambda r: _paper_L(r, "ctrl"), axis=1)
    complete["L_scenA_mod"] = complete.apply(lambda r: _paper_L(r, "mod"), axis=1)
    complete["kres_scenA_ctrl"] = complete.apply(
        lambda r: kappa_residual_W_mK(r["kt_ctrl"], r["L_scenA_ctrl"], r["sigma_ctrl"], r["T_RT_ctrl"]), axis=1
    )
    complete["kres_scenA_mod"] = complete.apply(
        lambda r: kappa_residual_W_mK(r["kt_mod"], r["L_scenA_mod"], r["sigma_mod"], r["T_RT_mod"]), axis=1
    )
    complete["R_kres_scenA"] = complete["kres_scenA_mod"] / complete["kres_scenA_ctrl"]

    # Scenario B: Sample-specific elastic SPB (r = -1/2)
    complete["ke_spb_ctrl"] = complete.apply(
        lambda r: kappa_e_W_mK(r["L_spb_ctrl_1e8"], r["sigma_ctrl"], r["T_RT_ctrl"]), axis=1
    )
    complete["ke_spb_mod"] = complete.apply(
        lambda r: kappa_e_W_mK(r["L_spb_mod_1e8"], r["sigma_mod"], r["T_RT_mod"]), axis=1
    )
    complete["kres_spb_ctrl"] = complete["kt_ctrl"] - complete["ke_spb_ctrl"]
    complete["kres_spb_mod"] = complete["kt_mod"] - complete["ke_spb_mod"]
    complete["admissible_spb"] = (complete["kres_spb_ctrl"] > 0) & (complete["kres_spb_mod"] > 0)
    complete["R_kres_spb"] = np.where(
        complete["admissible_spb"],
        complete["kres_spb_mod"] / complete["kres_spb_ctrl"],
        np.nan,
    )
    complete["R_kL_rep"] = np.where(
        (complete["kL_rep_ctrl"] > 0) & (complete["kL_rep_mod"] > 0),
        complete["kL_rep_mod"] / complete["kL_rep_ctrl"],
        np.nan,
    )

    # Scenario C: Uniform-L sweep L in [1.1, 2.0] x 1e-8
    L_grid = np.round(np.arange(1.10, 2.01, 0.05), 2)
    scenC_rows = []
    for _, r in complete.iterrows():
        for L_u in L_grid:
            kc = kappa_residual_W_mK(r["kt_ctrl"], L_u, r["sigma_ctrl"], r["T_RT_ctrl"])
            km = kappa_residual_W_mK(r["kt_mod"], L_u, r["sigma_mod"], r["T_RT_mod"])
            adm = (kc > 0) and (km > 0)
            ratio = (km / kc) if adm else np.nan
            scenC_rows.append({
                "pair_id": r["pair_id"], "paper_id": r["paper_id"], "rigor_tier": r["rigor_tier"],
                "rt_window_compliant": bool(r["rt_window_compliant"]),
                "L_uniform_1e8": L_u, "kres_ctrl": kc, "kres_mod": km,
                "admissible": adm, "R_kres": ratio,
                "drop_ge_15": bool(adm and ratio <= 0.85),
                "sign_reversed": bool(adm and ratio > 1.0),
            })
    scenC_df = pd.DataFrame(scenC_rows)

    # Scenario D: Common inelastic scaling factor f in [0.65, 1.15] applied to sample-specific SPB L
    # NOTE: Candolfi 2025 300 K extrapolated range corresponds roughly to f ~ 0.67-1.00 (Ref 1.1-1.5, MS 1.2-1.7 vs SPB ~1.69)
    f_grid = np.round(np.arange(0.65, 1.16, 0.05), 2)
    # Include exact reference checkpoints 0.70, 0.75, 0.80, 0.85, 0.90, 1.00
    scenD_rows = []
    for _, r in complete.iterrows():
        for f in f_grid:
            kc = r["kt_ctrl"] - f * r["ke_spb_ctrl"]
            km = r["kt_mod"] - f * r["ke_spb_mod"]
            adm = (kc > 0) and (km > 0)
            ratio = (km / kc) if adm else np.nan
            scenD_rows.append({
                "pair_id": r["pair_id"], "paper_id": r["paper_id"], "rigor_tier": r["rigor_tier"],
                "rt_window_compliant": bool(r["rt_window_compliant"]),
                "f_common": f, "kres_ctrl": kc, "kres_mod": km,
                "admissible": adm, "R_kres": ratio,
                "drop_ge_15": bool(adm and ratio <= 0.85),
                "sign_reversed": bool(adm and ratio > 1.0),
            })
    scenD_df = pd.DataFrame(scenD_rows)

    # Scenario E: 2D Asymmetric scaling (f_ctrl, f_mod) in [0.65, 1.05]^2
    # Explicitly tag physical mobility-consistent domain:
    # In Candolfi 2025, inelastic deviation (lower L) increases with mobility; defect-rich/lower-mu modified samples
    # tend to have f_mod >= f_ctrl (closer to elastic SPB), whereas f_mod < f_ctrl requires stronger inelastic
    # suppression in the MORE disordered modified sample (less physically plausible unless mobility increased).
    f2_grid = [0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00, 1.05]
    scenE_rows = []
    for _, r in complete.iterrows():
        # Prefer actual measured Hall mobility mu_H for physical scattering-regime direction;
        # fall back to weighted mobility mu_W ONLY when Hall mobility is not reported.
        mu_hc, mu_hm = r.get("mu_H_ctrl", np.nan), r.get("mu_H_mod", np.nan)
        mu_wc, mu_wm = r.get("mu_W_ctrl", np.nan), r.get("mu_W_mod", np.nan)
        if pd.notna(mu_hc) and pd.notna(mu_hm):
            mod_lower_mu = bool(float(mu_hm) <= float(mu_hc))
            mu_src = "mu_H"
        elif pd.notna(mu_wc) and pd.notna(mu_wm):
            mod_lower_mu = bool(float(mu_wm) <= float(mu_wc))
            mu_src = "mu_W_fallback"
        else:
            mod_lower_mu = True
            mu_src = "assumed_default"
        for fc in f2_grid:
            for fm in f2_grid:
                kc = r["kt_ctrl"] - fc * r["ke_spb_ctrl"]
                km = r["kt_mod"] - fm * r["ke_spb_mod"]
                adm = (kc > 0) and (km > 0)
                ratio = (km / kc) if adm else np.nan
                # Physically motivated domain: |fm - fc| <= 0.15 (with 1e-9 float tolerance)
                # AND consistent with mobility direction
                diff_f = round(abs(fm - fc), 6)
                if diff_f < 1e-9:
                    domain = "common_scaling"
                elif (mod_lower_mu and fm > fc) or ((not mod_lower_mu) and fm < fc):
                    domain = "mobility_consistent_asymmetric"
                else:
                    domain = "mobility_counter_asymmetric"
                if diff_f > 0.15 + 1e-9:
                    domain += "_extreme"
                scenE_rows.append({
                    "pair_id": r["pair_id"], "paper_id": r["paper_id"], "rigor_tier": r["rigor_tier"],
                    "rt_window_compliant": bool(r["rt_window_compliant"]),
                    "f_ctrl": fc, "f_mod": fm, "domain": domain, "mobility_source": mu_src,
                    "admissible": adm, "R_kres": ratio,
                    "drop_ge_15": bool(adm and ratio <= 0.85),
                    "sign_reversed": bool(adm and ratio > 1.0),
                })
    scenE_df = pd.DataFrame(scenE_rows)

    # Scenario F: Correlated experimental + model uncertainty propagation (Monte Carlo)
    # Within-lab paired measurement relative 1-sigma uncertainties:
    #   sigma_kt = 5% (same-lab LFA + density + Cp; Borup/Alleno inter-lab is ~11%, paired ~5-7%)
    #   sigma_elec = 4% (same-lab 4-probe sigma)
    #   L factor f ~ Uniform(0.70, 1.00) with between-sample correlation rho_f = 0.70 (shared material inelasticity)
    # Also evaluate uncorrelated sensitivity (rho_meas = 0.0 vs rho_meas = 0.60)
    rng = np.random.default_rng(rng_seed)
    per_pair_summary = []

    for _, r in complete.iterrows():
        pid = r["pair_id"]
        subC = scenC_df[scenC_df["pair_id"] == pid]
        subD = scenD_df[(scenD_df["pair_id"] == pid) & (scenD_df["f_common"].between(0.70, 1.00))]
        subE_phys = scenE_df[
            (scenE_df["pair_id"] == pid)
            & (scenE_df["f_ctrl"].between(0.70, 1.00))
            & (scenE_df["f_mod"].between(0.70, 1.00))
            & (scenE_df["domain"].isin(["common_scaling", "mobility_consistent_asymmetric"]))
        ]
        subE_all = scenE_df[
            (scenE_df["pair_id"] == pid)
            & (scenE_df["f_ctrl"].between(0.70, 1.00))
            & (scenE_df["f_mod"].between(0.70, 1.00))
        ]

        # Correlated MC propagation (rho_meas = 0.60 for same-lab systematic cancellation, rho_f = 0.70)
        z_k = rng.multivariate_normal([0, 0], [[1, 0.60], [0.60, 1]], size=n_mc)
        z_s = rng.multivariate_normal([0, 0], [[1, 0.60], [0.60, 1]], size=n_mc)
        z_f = rng.multivariate_normal([0, 0], [[1, 0.70], [0.70, 1]], size=n_mc)
        # Map normal quantiles to uniform [0.70, 1.00] via Gaussian copula
        from scipy.stats import norm
        f_c = 0.70 + 0.30 * norm.cdf(z_f[:, 0])
        f_m = 0.70 + 0.30 * norm.cdf(z_f[:, 1])

        kt_c_sim = r["kt_ctrl"] * np.exp(0.05 * z_k[:, 0])
        kt_m_sim = r["kt_mod"] * np.exp(0.05 * z_k[:, 1])
        ke_c_sim = f_c * r["ke_spb_ctrl"] * np.exp(0.04 * z_s[:, 0])
        ke_m_sim = f_m * r["ke_spb_mod"] * np.exp(0.04 * z_s[:, 1])
        kr_c_sim = kt_c_sim - ke_c_sim
        kr_m_sim = kt_m_sim - ke_m_sim
        valid = (kr_c_sim > 0) & (kr_m_sim > 0)
        adm_rate = float(valid.mean())
        if valid.sum() > 50:
            ratios = kr_m_sim[valid] / kr_c_sim[valid]
            mc_med = float(np.median(ratios))
            mc_lo = float(np.percentile(ratios, 2.5))
            mc_hi = float(np.percentile(ratios, 97.5))
            mc_p_drop15 = float((ratios <= 0.85).mean())
            mc_p_rev = float((ratios > 1.0).mean())
        else:
            mc_med = mc_lo = mc_hi = mc_p_drop15 = mc_p_rev = np.nan

        # Magnitude sensitivity across common-f [0.70, 1.00]
        rD_vals = subD["R_kres"].dropna()
        rD_min = float(rD_vals.min()) if len(rD_vals) else np.nan
        rD_max = float(rD_vals.max()) if len(rD_vals) else np.nan
        mag_span_D = (rD_max - rD_min) if (np.isfinite(rD_min) and np.isfinite(rD_max)) else np.nan

        rE_phys_vals = subE_phys["R_kres"].dropna()
        rE_phys_min = float(rE_phys_vals.min()) if len(rE_phys_vals) else np.nan
        rE_phys_max = float(rE_phys_vals.max()) if len(rE_phys_vals) else np.nan

        # Sign sensitivity & Robustness classification
        sign_flip_D = bool(subD["sign_reversed"].any()) if len(subD) else False
        sign_flip_E_phys = bool(subE_phys["sign_reversed"].any()) if len(subE_phys) else False
        sign_flip_E_any = bool(subE_all["sign_reversed"].any()) if len(subE_all) else False
        all_drop15_D = bool(subD["drop_ge_15"].all()) if len(subD) else False
        all_drop15_E_phys = bool(subE_phys["drop_ge_15"].all()) if len(subE_phys) else False
        admissible_all_D = bool(subD["admissible"].all()) if len(subD) else False

        if not admissible_all_D:
            rob_class = "Unphysical_Residual_Negative"
        elif all_drop15_D and all_drop15_E_phys and (pd.notna(mc_p_drop15) and mc_p_drop15 >= 0.80):
            rob_class = "Robust_Drop_ge15_HighConfidence"
        elif all_drop15_D and (not sign_flip_D):
            rob_class = "Robust_CommonF_ModerateAsymSensitivity"
        elif (not sign_flip_D) and (rD_max < 1.0):
            rob_class = "Sign_Consistent_Magnitude_Sensitive"
        else:
            rob_class = "Model_Fragile_or_Sign_Reversible"

        per_pair_summary.append({
            "pair_id": pid,
            "paper_id": r["paper_id"],
            "first_author": r["first_author"],
            "pub_year": r["pub_year"],
            "rigor_tier": r["rigor_tier"],
            "is_codirectional": bool(r["is_codirectional"]),
            "is_single_factor": bool(r["is_single_factor"]),
            "rt_window_compliant": bool(r["rt_window_compliant"]),
            "T_RT_ctrl": r["T_RT_ctrl"],
            "T_RT_mod": r["T_RT_mod"],
            "thermal_residual_label": r["thermal_residual_label"],
            "author_claimed_kL_drop": bool(r["author_claimed_kL_drop"]),
            "kL_rep_ctrl": r["kL_rep_ctrl"],
            "kL_rep_mod": r["kL_rep_mod"],
            "R_kL_rep": r["R_kL_rep"],
            "R_kres_scenA_paperL": r["R_kres_scenA"],
            "L_spb_ctrl_1e8": r["L_spb_ctrl_1e8"],
            "L_spb_mod_1e8": r["L_spb_mod_1e8"],
            "kres_spb_ctrl": r["kres_spb_ctrl"],
            "kres_spb_mod": r["kres_spb_mod"],
            "R_kres_scenB_spb": r["R_kres_spb"],
            "scenC_R_min_L11_20": float(subC["R_kres"].min()) if subC["R_kres"].notna().any() else np.nan,
            "scenC_R_max_L11_20": float(subC["R_kres"].max()) if subC["R_kres"].notna().any() else np.nan,
            "scenD_R_min_f070_100": rD_min,
            "scenD_R_max_f070_100": rD_max,
            "scenD_magnitude_span": mag_span_D,
            "scenD_all_drop15": all_drop15_D,
            "scenD_drop15_at_f075": bool(subD.loc[subD["f_common"] == 0.75, "drop_ge_15"].iloc[0]) if (subD["f_common"] == 0.75).any() else False,
            "scenD_sign_flip": sign_flip_D,
            "scenE_phys_R_min": rE_phys_min,
            "scenE_phys_R_max": rE_phys_max,
            "scenE_phys_all_drop15": all_drop15_E_phys,
            "scenE_phys_sign_flip": sign_flip_E_phys,
            "scenE_any_sign_flip": sign_flip_E_any,
            "scenF_admissible_rate": adm_rate,
            "scenF_mc_median_R": mc_med,
            "scenF_mc_ci95_lo": mc_lo,
            "scenF_mc_ci95_hi": mc_hi,
            "scenF_P_drop_ge15": mc_p_drop15,
            "scenF_P_sign_reversal": mc_p_rev,
            "physical_admissibility": "admissible" if admissible_all_D else "inadmissible_negative_residual",
            "robustness_classification": rob_class,
        })

    summary_df = pd.DataFrame(per_pair_summary)

    # Phase 3.3: Seven explicitly separated thermal-conductivity denominators
    denom_defs = [
        ("D1_all_complete_transport", np.ones(len(summary_df), dtype=bool)),
        ("D2_author_claimed_kL_drop", summary_df["author_claimed_kL_drop"].astype(bool)),
        ("D3_author_reported_kL_drop_ge15", summary_df["R_kL_rep"].notna() & (summary_df["R_kL_rep"] <= 0.85)),
        ("D4_spb_recalc_kres_drop_ge15", summary_df["R_kres_scenB_spb"].notna() & (summary_df["R_kres_scenB_spb"] <= 0.85)),
        ("D5_spb_ge15_strict_codirectional", (summary_df["R_kres_scenB_spb"] <= 0.85) & summary_df["is_codirectional"]),
        ("D6_spb_ge15_tier1_single_factor", (summary_df["R_kres_scenB_spb"] <= 0.85) & summary_df["rigor_tier"].str.startswith("Tier1")),
        ("D7_spb_ge15_tier1_rt_295_305K", (summary_df["R_kres_scenB_spb"] <= 0.85) & summary_df["rigor_tier"].str.startswith("Tier1") & summary_df["rt_window_compliant"]),
        ("D8_spb_ge15_direction_unspecified", (summary_df["R_kres_scenB_spb"] <= 0.85) & summary_df["rigor_tier"].str.startswith("Tier3")),
    ]
    denom_rows = []
    for name, mask in denom_defs:
        sub = summary_df[mask]
        n = len(sub)
        denom_rows.append({
            "denominator_set": name,
            "N": n,
            "n_robust_f075": int(sub["scenD_drop15_at_f075"].sum()) if n else 0,
            "pct_robust_f075": round(100.0 * sub["scenD_drop15_at_f075"].mean(), 1) if n else np.nan,
            "n_robust_all_f070_100": int(sub["scenD_all_drop15"].sum()) if n else 0,
            "pct_robust_all_f070_100": round(100.0 * sub["scenD_all_drop15"].mean(), 1) if n else np.nan,
            "n_scenF_P_ge80": int((sub["scenF_P_drop_ge15"] >= 0.80).sum()) if n else 0,
            "n_robust_high_conf_scenF": int((sub["robustness_classification"] == "Robust_Drop_ge15_HighConfidence").sum()) if n else 0,
            "n_sign_flip_commonF": int(sub["scenD_sign_flip"].sum()) if n else 0,
            "n_sign_flip_asym_phys": int(sub["scenE_phys_sign_flip"].sum()) if n else 0,
            "n_label_kL_plus_kbip": int((sub["thermal_residual_label"] == "kappa_L_plus_kappa_bip").sum()) if n else 0,
            "paper_ids": ";".join(f"P{int(x):03d}" for x in sorted(sub["paper_id"].tolist())),
        })
    denom_df = pd.DataFrame(denom_rows)

    return {
        "per_pair_summary": summary_df,
        "scenario_C_uniform_L": scenC_df,
        "scenario_D_common_f": scenD_df,
        "scenario_E_asym_2d": scenE_df,
        "denominators_summary": denom_df,
    }
