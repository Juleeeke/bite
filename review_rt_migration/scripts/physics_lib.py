#!/usr/bin/env python3
"""
Exact thermoelectric transport & device physics library for Stage 2 calculations.
All formulas use SI CODATA fundamental constants and exact numerical Fermi-Dirac integrals.
"""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

# CODATA SI constants
KB = 1.380649e-23          # J / K
QE = 1.602176634e-19       # C
ME = 9.1093837015e-31      # kg
HP = 6.62607015e-34        # J * s
KB_OVER_E = KB / QE        # V / K (~86.17333262e-6 V/K)
KB_OVER_E_UV = KB_OVER_E * 1e6  # uV / K (~86.17333262)
L0_CONST = 2.45e-8         # W * Ohm / K^2 (degenerate Sommerfeld limit commonly used in literature)


def fermi_dirac(j: float, eta: float) -> float:
    """Complete Fermi-Dirac integral F_j(eta) = int_0^inf x^j / (1 + exp(x - eta)) dx."""
    # Split integration for numerical stability across wide eta in [-20, 60]
    def integrand(x):
        arg = x - eta
        if arg > 500.0:
            return 0.0
        if arg < -500.0:
            return x ** j
        return (x ** j) / (1.0 + math.exp(arg))

    hi = max(eta + 40.0, 50.0)
    val, _ = quad(integrand, 0.0, hi, epsabs=1e-12, epsrel=1e-11, limit=200)
    return val


def seebeck_spb_uVK(eta: float) -> float:
    """Acoustic-phonon scattering (r = -1/2) SPB Seebeck magnitude in uV/K."""
    f0 = fermi_dirac(0.0, eta)
    f1 = fermi_dirac(1.0, eta)
    return KB_OVER_E_UV * (2.0 * f1 / f0 - eta)


def solve_eta_from_seebeck(S_uVK: float) -> float:
    """Invert |S| (in uV/K) to reduced Fermi level eta under SPB (r = -1/2)."""
    s_abs = abs(float(S_uVK))
    if s_abs <= 1.0:
        return 60.0
    # Monotonically decreasing function of eta
    return brentq(lambda e: seebeck_spb_uVK(e) - s_abs, -20.0, 60.0, xtol=1e-10)


def lorenz_spb(S_uVK: float) -> tuple[float, float]:
    """
    Return (eta, L_SPB in W*Ohm/K^2) from exact SPB (r = -1/2) Fermi integrals.
    """
    eta = solve_eta_from_seebeck(S_uVK)
    f0 = fermi_dirac(0.0, eta)
    f1 = fermi_dirac(1.0, eta)
    f2 = fermi_dirac(2.0, eta)
    L = (KB_OVER_E ** 2) * (3.0 * f2 / f0 - (2.0 * f1 / f0) ** 2)
    return eta, L


def weighted_mobility_cm2Vs(S_uVK: float, sigma_Scm: float, T_K: float) -> float:
    """
    Snyder analytical approximation for weighted mobility mu_W [cm^2/(V*s)].
    Snyder et al., Adv. Mater. 32, 2001537 (2020).
    Input: S in uV/K, sigma in S/cm, T in K.
    """
    s_red = abs(float(S_uVK)) / KB_OVER_E_UV
    sigma_Sm = float(sigma_Scm) * 100.0  # S/m
    pref = 3.0 * (HP ** 3) * sigma_Sm / (8.0 * math.pi * QE * ((2.0 * ME * KB * T_K) ** 1.5))
    # Clamp exponents safely
    def safe_exp(x):
        return math.exp(max(min(x, 500.0), -500.0))

    term1 = safe_exp(s_red - 2.0) / (1.0 + safe_exp(-5.0 * (s_red - 1.0)))
    term2 = (3.0 / (math.pi ** 2)) * s_red / (1.0 + safe_exp(5.0 * (s_red - 1.0)))
    mu_w_m2Vs = pref * (term1 + term2)
    return mu_w_m2Vs * 1e4  # cm^2 / (V*s)


def quality_factor_B(mu_W_cm2Vs: float, kappa_res_WmK: float, T_K: float) -> float | None:
    """
    Dimensionless thermoelectric quality factor B = (kB/e)^2 * sigma_E0 * T / kappa_L.
    Returns None if kappa_res_WmK <= 0 (unphysical residual thermal conductivity).
    """
    if kappa_res_WmK is None or kappa_res_WmK <= 0:
        return None
    mu_w_m2Vs = mu_W_cm2Vs * 1e-4
    sigma_E0 = (8.0 * math.pi * QE * ((2.0 * ME * KB * T_K) ** 1.5) / (3.0 * (HP ** 3))) * mu_w_m2Vs
    return (KB_OVER_E ** 2) * sigma_E0 * T_K / kappa_res_WmK


def dos_effective_mass_spb(S_uVK: float, p_H_1e19: float, T_K: float) -> tuple[float, float]:
    """
    Compute SPB Hall factor r_H and density-of-states effective mass m_d* / m_e
    from S (uV/K), Hall carrier concentration p_H (in 10^19 cm^-3), and T (K).
    """
    eta = solve_eta_from_seebeck(S_uVK)
    f0 = fermi_dirac(0.0, eta)
    f_half = fermi_dirac(0.5, eta)
    f_mhalf = fermi_dirac(-0.5, eta)
    r_H = 1.5 * f_half * f_mhalf / (2.0 * (f0 ** 2))
    # True carrier concentration p = p_H * r_H (in m^-3)
    p_m3 = p_H_1e19 * 1e19 * 1e6 * r_H
    # p = 4*pi*(2*m_d*kB*T / h^2)^(3/2) * F_{1/2}(eta)
    pref_m1 = 4.0 * math.pi * ((2.0 * ME * KB * T_K / (HP ** 2)) ** 1.5)
    m_star_ratio = (p_m3 / (pref_m1 * f_half)) ** (2.0 / 3.0)
    return r_H, m_star_ratio


def goldsmid_sharp_eg_eV(S_max_uVK: float | None, T_Smax_K: float | None) -> float | None:
    """
    Strict Goldsmid-Sharp apparent bandgap Eg_GS = 2 * e * |S_max| * T(S_max) [in eV].
    MUST ONLY be called with S(T) peak temperature T(S_max), NEVER T(zT_max).
    Returns None if either input is missing.
    """
    if S_max_uVK is None or T_Smax_K is None:
        return None
    if not (np.isfinite(S_max_uVK) and np.isfinite(T_Smax_K)):
        return None
    return 2.0 * abs(float(S_max_uVK)) * 1e-6 * float(T_Smax_K)


def algebraic_closure(S_uVK: float, sigma_Scm: float, kappa_WmK: float, T_K: float, zT_rep: float | None):
    """
    Compute PF [uW/(cm*K^2)], zT_calc = S^2 * sigma * T / kappa, and relative error vs zT_rep (%).
    """
    # S in V/K, sigma in S/m, kappa in W/(m*K)
    S_VK = float(S_uVK) * 1e-6
    sigma_Sm = float(sigma_Scm) * 100.0
    PF_WmK2 = (S_VK ** 2) * sigma_Sm
    PF_uWcmK2 = PF_WmK2 * 1e4  # 1 W/(m*K^2) = 1e4 uW/(cm*K^2)
    zT_calc = PF_WmK2 * float(T_K) / float(kappa_WmK)
    rel_err_pct = None
    if zT_rep is not None and np.isfinite(zT_rep) and zT_rep > 0:
        rel_err_pct = 100.0 * (zT_calc - float(zT_rep)) / float(zT_rep)
    return PF_uWcmK2, zT_calc, rel_err_pct


def solve_cooling_dT_max(T_h_K: float, zT_couple: float) -> tuple[float, float, float]:
    """
    Self-consistently solve T_h - T_c = 0.5 * Z_couple * T_c^2
    where Z_couple = zT_couple / T_avg and T_avg = 0.5 * (T_h + T_c).
    Returns (T_c_K, dT_max_ideal_K, Z_couple_per_K).
    """
    # Fixed-point iteration converges to <1e-12 K in ~15 iterations
    T_c = T_h_K - 60.0
    for _ in range(100):
        T_avg = 0.5 * (T_h_K + T_c)
        Z = zT_couple / T_avg
        # 0.5 * Z * T_c^2 + T_c - T_h = 0
        T_c_new = (-1.0 + math.sqrt(1.0 + 2.0 * Z * T_h_K)) / Z
        if abs(T_c_new - T_c) < 1e-12:
            T_c = T_c_new
            break
        T_c = T_c_new
    T_avg = 0.5 * (T_h_K + T_c)
    Z = zT_couple / T_avg
    return T_c, T_h_K - T_c, Z


def couple_zT_from_legs(zT_p: float, zT_n: float) -> float:
    """
    Exact matched-geometry p-n couple dimensionless figure of merit under
    equal-magnitude opposite-sign Seebeck assumption (S_p = -S_n = |S|) at
    common reference temperature T:
        (zT)_pair = 4 / (1/sqrt(zT_p) + 1/sqrt(zT_n))^2.
    Derived directly from Z_couple = (S_p - S_n)^2 / (sqrt(rho_p*kappa_p) + sqrt(rho_n*kappa_n))^2
    by substituting sqrt(rho_i*kappa_i) = |S| * sqrt(T / zT_i).
    """
    return 4.0 / ((1.0 / math.sqrt(zT_p) + 1.0 / math.sqrt(zT_n)) ** 2)


if __name__ == '__main__':
    # Self-test against standard textbook benchmarks
    eta, L = lorenz_spb(200.0)
    print(f"SPB self-test at S=200 uV/K: eta={eta:.4f}, L_SPB={L*1e8:.4f}e-8 W*Ohm/K^2")
    mu_w = weighted_mobility_cm2Vs(200.0, 1000.0, 300.0)
    B = quality_factor_B(mu_w, 0.70, 300.0)
    print(f"Weighted mobility at S=200, sigma=1000, T=300: mu_W={mu_w:.2f} cm^2/(V*s), B(kL=0.70)={B:.3f}")
    Tc, dT, Z = solve_cooling_dT_max(300.0, couple_zT_from_legs(1.2, 0.8))
    print(f"Cooling self-test Th=300 K, zTp=1.2, zTn=0.8 -> zT_couple={couple_zT_from_legs(1.2,0.8):.4f}, Tc={Tc:.2f} K, dT_ideal={dT:.2f} K, residual={abs((300.0-Tc)-0.5*Z*Tc**2):.2e}")
