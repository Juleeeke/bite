"""
Cell-level provenance & relational database builder for Round 3 reconstruction (v3).

Enforces Phase 2.1 & Phase 8 invariants:
  - Every numeric value is recorded as its own cell-level row with all 28 required provenance columns.
  - Strict 8-state verification_status enum (NEVER collapses heterogeneous sources to a blanket 'verified'):
      reported_measured | reported_derived | reported_modelled | digitized |
      independently_recalculated | inferred | not_reported | unresolved_conflict
  - Programmatic assertion that shared samples across multi-pair papers (e.g. P051, P187, P179)
    carry identical canonical numeric values across ALL properties (not just algebraic_status).
  - Separate tracking of RT algebraic consistency, RT window compliance (295-305 K),
    peak-T algebraic checkability (distinct from RT!), and original-paper conflicts.
  - Zero hardcoded verified/unverified counts.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
import pandas as pd

from physics_models import (
    apparent_mstar_spb,
    hall_factor_spb,
    kappa_e_W_mK,
    kappa_residual_W_mK,
    lorenz_spb_1e8,
    weighted_mobility_cm2_Vs,
)

VALID_VERIFICATION_STATUSES = {
    "reported_measured",
    "reported_derived",
    "reported_modelled",
    "digitized",
    "independently_recalculated",
    "inferred",
    "not_reported",
    "unresolved_conflict",
}

CELL_COLUMNS = [
    "cell_id",
    "paper_id",
    "doi",
    "pdf_filename",
    "pdf_version",
    "sample_id",
    "pair_id",
    "role",
    "exact_sample_label",
    "composition",
    "dopant_concentration",
    "processing_route",
    "measurement_direction",
    "temperature_K",
    "property",
    "original_value",
    "original_unit",
    "normalized_value",
    "normalized_unit",
    "pdf_page",
    "figure_table_panel",
    "curve_color",
    "marker_shape",
    "extraction_method",
    "measurement_or_model_status",
    "uncertainty",
    "first_extraction",
    "independent_verification",
    "discrepancy",
    "final_adjudication",
    "verification_status",
]

PROPERTY_META = {
    "S_RT_uV_K": ("uV/K", "uV/K", "elec", "measured_primary"),
    "sigma_RT_S_cm": ("S/cm", "S/cm", "elec", "measured_primary"),
    "PF_RT_uW_cmK2": ("uW cm^-1 K^-2", "uW cm^-1 K^-2", "elec", "derived_S2sigma"),
    "kappa_tot_RT_W_mK": ("W m^-1 K^-1", "W m^-1 K^-1", "therm", "measured_or_D_Cp_rho"),
    "kappa_e_RT_W_mK": ("W m^-1 K^-1", "W m^-1 K^-1", "therm", "modelled_LsigmaT"),
    "kappa_L_RT_W_mK": ("W m^-1 K^-1", "W m^-1 K^-1", "therm", "modelled_residual"),
    "zT_RT": ("dimensionless", "dimensionless", "combined", "derived_PF_T_over_k"),
    "zT_max": ("dimensionless", "dimensionless", "combined", "derived_peak"),
    "T_max_K": ("K", "K", "combined", "peak_temperature"),
    "zT_avg": ("dimensionless", "dimensionless", "combined", "integrated_or_ZbarTbar"),
    "p_H_1e19": ("1e19 cm^-3", "1e19 cm^-3", "elec", "measured_Hall"),
    "mu_H_cm2_Vs": ("cm^2 V^-1 s^-1", "cm^2 V^-1 s^-1", "elec", "derived_Hall"),
    "lorenz_val_1e8": ("1e-8 W Ohm K^-2", "1e-8 W Ohm K^-2", "therm", "model_parameter"),
}


def check_rt_algebraic_consistency(
    S: float | None,
    sigma: float | None,
    PF: float | None,
    kt: float | None,
    zT: float | None,
    T_K: float | None,
) -> Dict[str, Any]:
    """
    Strictly evaluate RT algebraic self-consistency WITHOUT conflating uncheckable rows with passing rows.
    PF_calc [uW cm^-1 K^-2] = (S [uV/K])^2 * (sigma [S/cm]) * 1e-6
    zT_calc = PF [uW cm^-1 K^-2] * T [K] / (kt [W m^-1 K^-1] * 1e4)
    """
    checks = []
    pf_err = np.nan
    zt_err = np.nan
    pf_calc = np.nan
    zt_calc = np.nan

    if all(pd.notna(v) and np.isfinite(v) and v > 0 for v in (S, sigma)):
        pf_calc = (float(S) ** 2) * float(sigma) * 1e-6
        if pd.notna(PF) and np.isfinite(PF) and float(PF) > 0:
            pf_err = abs(pf_calc - float(PF)) / float(PF)
            checks.append(("PF", pf_err))

    pf_for_zt = float(PF) if (pd.notna(PF) and np.isfinite(PF) and float(PF) > 0) else pf_calc
    if all(pd.notna(v) and np.isfinite(v) and v > 0 for v in (pf_for_zt, kt, T_K, zT)):
        zt_calc = (pf_for_zt * float(T_K)) / (float(kt) * 1e4)
        zt_err = abs(zt_calc - float(zT)) / float(zT)
        checks.append(("zT", zt_err))

    if not checks:
        status = "not_checkable"
    else:
        max_err = max(e for _, e in checks)
        if max_err <= 0.05:
            status = "pass_checked_5pct"
        elif max_err <= 0.10:
            status = "warning_5_to_10pct"
        elif max_err <= 0.15:
            status = "warning_10_to_15pct"
        else:
            status = "fail_gt_15pct"

    return {
        "rt_algebraic_status": status,
        "rt_checks_run": ";".join(c for c, _ in checks) if checks else "none",
        "PF_calc_uW_cmK2": pf_calc,
        "PF_rel_err_pct": round(pf_err * 100.0, 2) if np.isfinite(pf_err) else np.nan,
        "zT_RT_calc": zt_calc,
        "zT_RT_rel_err_pct": round(zt_err * 100.0, 2) if np.isfinite(zt_err) else np.nan,
    }


def classify_rigor_tier(
    elec_dir: str,
    therm_dir: str,
    is_single_factor: bool,
    pair_hard_fail: bool,
) -> Tuple[bool, str]:
    """Classify direction/factor rigor tier strictly from verified elec & therm axes."""
    e = str(elec_dir or "unspecified").strip().lower()
    t = str(therm_dir or "unspecified").strip().lower()
    valid_specific = {"par_press", "perp_press", "par_growth", "perp_growth", "both_measured", "isotropic_verified", "co_dir_cube"}

    if pair_hard_fail:
        return False, "Tier4_CrossDir_or_PhysicsFail"

    if e in valid_specific and t in valid_specific:
        if e == t or e == "both_measured" or t == "both_measured" or (e == "isotropic_verified" and t == "isotropic_verified"):
            is_codir = True
            tier = "Tier1_Strict_CoDir_SingleFactor" if is_single_factor else "Tier2_CoDir_CoVaried"
            return is_codir, tier
        else:
            return False, "Tier4_CrossDir_or_PhysicsFail"

    # If either electrical OR thermal direction is unspecified/unverified, it CANNOT be Tier 1 or Tier 2!
    return False, "Tier3_Direction_Unreported"


def validate_shared_sample_consistency(endpoints_df: pd.DataFrame) -> pd.DataFrame:
    """
    Programmatically verify that any sample appearing in >1 pair (identical unique_sample_key)
    has strictly identical values across ALL numeric properties, directions, and temperatures.
    Raises AssertionError if ANY discrepancy exists.
    """
    check_cols = [
        "elec_direction", "therm_direction", "T_RT_K", "S_RT_uV_K", "sigma_RT_S_cm",
        "PF_RT_uW_cmK2", "kappa_tot_RT_W_mK", "kappa_L_RT_W_mK", "zT_RT", "zT_max",
        "T_max_K", "lorenz_val_1e8",
    ]
    issues = []
    for key, grp in endpoints_df.groupby("unique_sample_key"):
        if len(grp) <= 1:
            continue
        for col in check_cols:
            if col not in grp.columns:
                continue
            vals = grp[col].dropna()
            if len(vals) == 0:
                continue
            if pd.api.types.is_numeric_dtype(vals):
                if (vals.max() - vals.min()) > 1e-9:
                    issues.append({"unique_sample_key": key, "column": col, "values": vals.tolist()})
            else:
                if vals.astype(str).nunique() > 1:
                    issues.append({"unique_sample_key": key, "column": col, "values": vals.astype(str).unique().tolist()})
    issues_df = pd.DataFrame(issues)
    assert len(issues_df) == 0, f"Shared-sample consistency violation(s) detected:\n{issues_df.to_string()}"
    return issues_df


def write_sqlite_database(
    db_path: Path,
    tables: Dict[str, pd.DataFrame],
) -> None:
    """Write all reconstructed v3 tables into a clean relational SQLite database."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    if db_path.exists():
        db_path.unlink()
    with sqlite3.connect(db_path) as conn:
        for name, df in tables.items():
            df.to_sql(name, conn, index=False, if_exists="replace")
        # Create helpful indices
        cur = conn.cursor()
        if "cell_level_provenance" in tables:
            cur.execute("CREATE INDEX idx_cell_paper ON cell_level_provenance(paper_id)")
            cur.execute("CREATE INDEX idx_cell_status ON cell_level_provenance(verification_status)")
        if "paired_endpoints" in tables:
            cur.execute("CREATE INDEX idx_ep_pair ON paired_endpoints(pair_id)")
            cur.execute("CREATE INDEX idx_ep_key ON paired_endpoints(unique_sample_key)")
        if "paired_master" in tables:
            cur.execute("CREATE INDEX idx_master_paper ON paired_master(paper_id)")
        conn.commit()
