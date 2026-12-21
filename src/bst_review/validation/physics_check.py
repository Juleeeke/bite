"""Physics consistency, unit conversion, provenance, and direction/temperature validation for BST data."""

from __future__ import annotations

import argparse
import json
import math
import sqlite3
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from bst_review.config import DEFAULT_DB_PATH, HV_TO_GPA, PROCESSED_DATA_DIR, load_schema_config


# ---------------------------------------------------------------------------
# Unit conversion helpers (all convert to canonical DB units)
# ---------------------------------------------------------------------------


def convert_temp_to_k(value: float, unit: str) -> float:
    u = unit.strip().lower()
    if u in ("k", "kelvin"):
        return float(value)
    if u in ("c", "°c", "degc", "celsius"):
        return float(value) + 273.15
    raise ValueError(f"Unsupported temperature unit: {unit}")


def convert_seebeck_to_uV_per_K(value: float, unit: str) -> float:
    u = unit.strip().lower().replace("μ", "u").replace("µ", "u").replace(" ", "")
    if u in ("uv/k", "uvk-1"):
        return float(value)
    if u in ("mv/k", "mvk-1"):
        return float(value) * 1e3
    if u in ("v/k", "vk-1"):
        return float(value) * 1e6
    raise ValueError(f"Unsupported Seebeck unit: {unit}")


def convert_conductivity_to_S_per_cm(value: float, unit: str) -> float:
    u = unit.strip().lower().replace(" ", "")
    if u in ("s/cm", "scm-1", "ohm-1cm-1"):
        return float(value)
    if u in ("s/m", "sm-1", "ohm-1m-1"):
        return float(value) * 1e-2
    if u in ("1e3s/m", "ks/m"):
        return float(value) * 10.0
    if u in ("1e4s/m",):
        return float(value) * 100.0
    if u in ("1e5s/m",):
        return float(value) * 1000.0
    raise ValueError(f"Unsupported electrical conductivity unit: {unit}")


def convert_resistivity_to_uOhm_m(value: float, unit: str) -> float:
    u = unit.strip().lower().replace("μ", "u").replace("µ", "u").replace("ω", "ohm").replace("·", "*").replace(" ", "")
    if u in ("uohm*m", "uohmm"):
        return float(value)
    if u in ("mohm*cm", "mohmcm"):
        # 1 mOhm*cm = 1e-3 Ohm * 1e-2 m = 1e-5 Ohm*m = 10 uOhm*m
        return float(value) * 10.0
    if u in ("ohm*cm", "ohmcm"):
        # 1 Ohm*cm = 1e-2 Ohm*m = 1e4 uOhm*m
        return float(value) * 1e4
    if u in ("ohm*m", "ohmm"):
        return float(value) * 1e6
    raise ValueError(f"Unsupported electrical resistivity unit: {unit}")


def convert_pf_to_uW_per_cm_K2(value: float, unit: str) -> float:
    u = unit.strip().lower().replace("μ", "u").replace("µ", "u").replace("·", "*").replace(" ", "")
    if u in ("uw/(cm*k^2)", "uw/(cm*k2)", "uwcm-1k-2"):
        return float(value)
    if u in ("mw/(m*k^2)", "mw/(m*k2)", "mwm-1k-2"):
        # 1 mW/(m*K^2) = 10 uW/(cm*K^2)
        return float(value) * 10.0
    if u in ("w/(m*k^2)", "w/(m*k2)", "wm-1k-2"):
        return float(value) * 1e4
    raise ValueError(f"Unsupported power factor unit: {unit}")


def convert_kappa_to_W_per_mK(value: float, unit: str) -> float:
    u = unit.strip().lower().replace("·", "*").replace(" ", "")
    if u in ("w/(m*k)", "w/mk", "wm-1k-1"):
        return float(value)
    if u in ("mw/(cm*k)", "mw/cmk", "mwcm-1k-1"):
        # 1 mW/(cm*K) = 0.1 W/(m*K)
        return float(value) * 0.1
    if u in ("w/(cm*k)", "w/cmk", "wcm-1k-1"):
        return float(value) * 100.0
    raise ValueError(f"Unsupported thermal conductivity unit: {unit}")


# ---------------------------------------------------------------------------
# Core physical equations (canonical units)
# ---------------------------------------------------------------------------


def _is_finite(val: Any) -> bool:
    if val is None:
        return False
    try:
        f = float(val)
        return not (math.isnan(f) or math.isinf(f))
    except (TypeError, ValueError):
        return False


def calc_sigma_from_rho(rho_uOhm_m: float) -> float:
    """Convert resistivity (uOhm*m) to conductivity (S/cm): sigma * rho = 1e4."""
    return 1e4 / float(rho_uOhm_m)


def calc_power_factor(seebeck_uV_per_K: float, sigma_S_per_cm: float) -> float:
    """Calculate PF [uW/(cm*K^2)] = S [uV/K]^2 * sigma [S/cm] * 1e-6."""
    return (float(seebeck_uV_per_K) ** 2) * float(sigma_S_per_cm) * 1e-6


def calc_zt(pf_uW_per_cm_K2: float, temp_k: float, kappa_total_W_per_mK: float) -> float:
    """Calculate dimensionless ZT = PF [uW/(cm*K^2)] * 1e-4 * T [K] / kappa [W/(m*K)]."""
    return float(pf_uW_per_cm_K2) * 1e-4 * float(temp_k) / float(kappa_total_W_per_mK)


def calc_kappa_e_wf(lorenz_1e8: float, sigma_S_per_cm: float, temp_k: float) -> float:
    """Calculate electronic thermal conductivity via Wiedemann-Franz law: kappa_e = L * sigma * T."""
    # L [1e-8 W*Ohm/K^2] * 1e-8 * (sigma [S/cm] * 100 S/m) * T [K] = L * sigma * T * 1e-6 W/(m*K)
    return float(lorenz_1e8) * float(sigma_S_per_cm) * float(temp_k) * 1e-6


def _rel_diff(a: float, b: float) -> float:
    denom = max(abs(a), abs(b), 1e-12)
    return abs(a - b) / denom


def validate_measurement_row(row: dict[str, Any], schema_cfg: dict[str, Any] | None = None) -> dict[str, Any]:
    """Validate physical consistency, bounds, units, direction, and provenance for one measurement row."""
    cfg = schema_cfg or load_schema_config()
    tol = cfg["physics_tolerances"]
    bounds = cfg["physical_bounds"]
    vocabs = cfg["controlled_vocabularies"]

    fails: list[str] = []
    warnings: list[str] = []
    derived: dict[str, float | None] = {
        "sigma_eff_S_per_cm": None,
        "pf_calc_uW_per_cm_K2": None,
        "pf_rel_diff": None,
        "zt_calc": None,
        "zt_rel_diff": None,
        "kappa_e_wf_W_per_mK": None,
    }

    mtype = row.get("measurement_type")
    direction = row.get("test_direction")
    material_form = row.get("material_form")
    v_status = row.get("verification_status", "unverified")

    # 1. Controlled vocabulary & provenance checks
    if mtype not in vocabs["measurement_type"]:
        fails.append(f"Invalid measurement_type: {mtype}")
    if direction not in vocabs["test_direction"]:
        fails.append(f"Invalid test_direction: {direction}")
    if material_form is not None and str(material_form) not in ("", "nan", "None"):
        if material_form not in vocabs["material_form"]:
            fails.append(f"Invalid material_form: {material_form}")

    if v_status == "unverified":
        warnings.append("UNVERIFIED: Data not yet human-verified against source PDF.")
    elif v_status == "verified":
        if not row.get("doi") or not row.get("source_page") or not row.get("source_figure_or_table"):
            fails.append("PROVENANCE_MISSING: Verified record must have doi, source_page, and source_figure_or_table.")

    if mtype == "thermoelectric_transport" and direction == "isotropic_or_unspecified":
        if material_form in ("bulk", "composite", None):
            warnings.append(
                "ANISOTROPY_UNSPECIFIED: test_direction is 'isotropic_or_unspecified'; "
                "do not mix with oriented (parallel/perpendicular/in_plane/out_of_plane) data."
            )

    # Extract numeric fields safely
    T = float(row["temperature_k"]) if _is_finite(row.get("temperature_k")) else None
    S = float(row["seebeck_uV_per_K"]) if _is_finite(row.get("seebeck_uV_per_K")) else None
    sigma = float(row["electrical_conductivity_S_per_cm"]) if _is_finite(row.get("electrical_conductivity_S_per_cm")) else None
    rho = float(row["electrical_resistivity_uOhm_m"]) if _is_finite(row.get("electrical_resistivity_uOhm_m")) else None
    PF = float(row["power_factor_uW_per_cm_K2"]) if _is_finite(row.get("power_factor_uW_per_cm_K2")) else None
    k_tot = float(row["thermal_conductivity_total_W_per_mK"]) if _is_finite(row.get("thermal_conductivity_total_W_per_mK")) else None
    k_e = float(row["thermal_conductivity_elec_W_per_mK"]) if _is_finite(row.get("thermal_conductivity_elec_W_per_mK")) else None
    k_l = float(row["thermal_conductivity_lattice_W_per_mK"]) if _is_finite(row.get("thermal_conductivity_lattice_W_per_mK")) else None
    k_b = float(row["thermal_conductivity_bipolar_W_per_mK"]) if _is_finite(row.get("thermal_conductivity_bipolar_W_per_mK")) else None
    zt_rep = float(row["zt_reported"]) if _is_finite(row.get("zt_reported")) else None
    L_val = float(row["lorenz_number_1e8_W_Ohm_K2"]) if _is_finite(row.get("lorenz_number_1e8_W_Ohm_K2")) else None
    hv = float(row["vickers_hardness_hv"]) if _is_finite(row.get("vickers_hardness_hv")) else None
    hv_gpa = float(row["vickers_hardness_gpa"]) if _is_finite(row.get("vickers_hardness_gpa")) else None

    # 2. Temperature bounds
    if T is not None:
        t_min, t_max = bounds["temperature_k"]
        if not (t_min <= T <= t_max):
            fails.append(f"TEMP_OUT_OF_RANGE: T={T:.2f} K outside [{t_min}, {t_max}] K (check Celsius vs Kelvin).")
        elif T > bounds["temperature_warning_high_k"]:
            warnings.append(f"TEMP_HIGH_WARNING: T={T:.2f} K exceeds {bounds['temperature_warning_high_k']} K for BST.")
    elif mtype == "thermoelectric_transport":
        if zt_rep is not None:
            fails.append("TEMP_MISSING_FOR_ZT: temperature_k is required when zt_reported is provided.")
        else:
            warnings.append("TEMP_MISSING: temperature_k is NaN for thermoelectric_transport row.")

    # 3. Seebeck p-type sign & bounds
    if S is not None:
        if S <= bounds["seebeck_p_type_min_uV_per_K"]:
            fails.append(f"SEEBECK_NOT_PTYPE: S={S:.2f} uV/K <= 0 (expected positive S for p-type Bi_xSb_{{2-x}}Te_3).")
        elif S > bounds["seebeck_warning_max_uV_per_K"]:
            warnings.append(f"SEEBECK_HIGH_WARNING: S={S:.2f} uV/K > {bounds['seebeck_warning_max_uV_per_K']} uV/K.")

    # 4. Conductivity vs Resistivity consistency
    if sigma is not None and sigma <= 0:
        fails.append(f"SIGMA_NONPOSITIVE: sigma={sigma} S/cm <= 0.")
    if rho is not None and rho <= 0:
        fails.append(f"RHO_NONPOSITIVE: rho={rho} uOhm*m <= 0.")

    sigma_eff = None
    if sigma is not None and sigma > 0 and rho is not None and rho > 0:
        sigma_from_rho = calc_sigma_from_rho(rho)
        rd = _rel_diff(sigma, sigma_from_rho)
        if rd > tol["sigma_rho_rel_tol"]:
            fails.append(
                f"SIGMA_RHO_MISMATCH: sigma={sigma:.2f} S/cm vs 1/rho={sigma_from_rho:.2f} S/cm (rel_diff={rd:.1%})."
            )
        sigma_eff = sigma
    elif sigma is not None and sigma > 0:
        sigma_eff = sigma
    elif rho is not None and rho > 0:
        sigma_eff = calc_sigma_from_rho(rho)

    derived["sigma_eff_S_per_cm"] = sigma_eff
    if sigma_eff is not None:
        if not (bounds["sigma_min_S_per_cm"] <= sigma_eff <= bounds["sigma_max_S_per_cm"]):
            warnings.append(
                f"SIGMA_RANGE_WARNING: sigma={sigma_eff:.2f} S/cm outside typical BST range "
                f"[{bounds['sigma_min_S_per_cm']}, {bounds['sigma_max_S_per_cm']}] S/cm."
            )

    # 5. Power Factor consistency: PF = S^2 * sigma
    pf_calc = None
    if S is not None and sigma_eff is not None:
        pf_calc = calc_power_factor(S, sigma_eff)
        derived["pf_calc_uW_per_cm_K2"] = pf_calc
        if PF is not None:
            rd = _rel_diff(PF, pf_calc)
            derived["pf_rel_diff"] = rd
            if rd > tol["pf_rel_tol"]:
                fails.append(
                    f"PF_MISMATCH: PF_reported={PF:.3f} vs S^2*sigma={pf_calc:.3f} uW/(cm*K^2) "
                    f"(rel_diff={rd:.1%}; check uW/(cm*K^2) vs mW/(m*K^2) 10x unit factor)."
                )

    pf_eff = PF if PF is not None else pf_calc
    if PF is not None and PF < 0:
        fails.append(f"PF_NEGATIVE: PF={PF} uW/(cm*K^2) < 0.")

    # 6. Thermal conductivity bounds & decomposition
    if k_tot is not None:
        if k_tot <= 0:
            fails.append(f"KAPPA_NONPOSITIVE: kappa_total={k_tot} W/(m*K) <= 0.")
        elif not (bounds["kappa_total_min_W_per_mK"] <= k_tot <= bounds["kappa_total_max_W_per_mK"]):
            warnings.append(f"KAPPA_RANGE_WARNING: kappa_total={k_tot:.3f} W/(m*K) outside typical BST range.")
    if k_e is not None and k_e < 0:
        fails.append(f"KAPPA_E_NEGATIVE: kappa_e={k_e} < 0.")
    if k_l is not None and k_l < 0:
        fails.append(f"KAPPA_L_NEGATIVE: kappa_L={k_l} < 0.")
    if k_b is not None and k_b < 0:
        fails.append(f"KAPPA_B_NEGATIVE: kappa_b={k_b} < 0.")

    if k_tot is not None and k_e is not None and k_e > k_tot * (1.0 + tol["kappa_sum_rel_tol"]):
        fails.append(f"KAPPA_E_EXCEEDS_TOTAL: kappa_e={k_e:.3f} > kappa_total={k_tot:.3f} W/(m*K).")

    if k_tot is not None and k_e is not None and k_l is not None:
        if k_b is not None:
            k_sum = k_e + k_l + k_b
            rd = _rel_diff(k_tot, k_sum)
            if rd > tol["kappa_sum_rel_tol"]:
                fails.append(
                    f"KAPPA_SUM_MISMATCH: kappa_e+kappa_L+kappa_b={k_sum:.3f} vs kappa_total={k_tot:.3f} (rel_diff={rd:.1%})."
                )
        else:
            k_sum = k_e + k_l
            if k_sum > k_tot * (1.0 + tol["kappa_sum_rel_tol"]):
                fails.append(
                    f"KAPPA_COMPONENTS_EXCEED_TOTAL: kappa_e+kappa_L={k_sum:.3f} > kappa_total={k_tot:.3f} W/(m*K)."
                )
            elif k_tot - k_sum > k_tot * tol["kappa_sum_rel_tol"]:
                warnings.append(
                    f"KAPPA_RESIDUAL_BIPOLAR: kappa_total - (kappa_e+kappa_L) = {k_tot - k_sum:.3f} W/(m*K); "
                    "verify whether bipolar kappa_b accounts for the difference."
                )

    # 7. Wiedemann-Franz consistency (if L, sigma, T, kappa_e all provided)
    if L_val is not None:
        if not (bounds["lorenz_min_1e8"] <= L_val <= bounds["lorenz_max_1e8"]):
            warnings.append(
                f"LORENZ_RANGE_WARNING: L={L_val:.2f}e-8 W*Ohm/K^2 outside [{bounds['lorenz_min_1e8']}, {bounds['lorenz_max_1e8']}]."
            )
    if L_val is not None and sigma_eff is not None and T is not None:
        k_e_wf = calc_kappa_e_wf(L_val, sigma_eff, T)
        derived["kappa_e_wf_W_per_mK"] = k_e_wf
        if k_e is not None:
            rd = _rel_diff(k_e, k_e_wf)
            if rd > tol["wiedemann_franz_rel_tol"]:
                warnings.append(
                    f"WF_MISMATCH: kappa_e_reported={k_e:.3f} vs L*sigma*T={k_e_wf:.3f} W/(m*K) (rel_diff={rd:.1%})."
                )
        if k_tot is not None and k_e_wf > k_tot * (1.0 + tol["kappa_sum_rel_tol"]):
            warnings.append(
                f"WF_KAPPA_E_EXCEEDS_TOTAL: L*sigma*T={k_e_wf:.3f} W/(m*K) > kappa_total={k_tot:.3f} W/(m*K) "
                "(implies negative kappa_L under given L; check anisotropy direction mismatch or inelastic Lorenz deviation)."
            )

    # 8. ZT consistency: ZT = PF * T / kappa_total (strictly same row -> same T and same test_direction!)
    if pf_eff is not None and T is not None and k_tot is not None and k_tot > 0:
        zt_calc = calc_zt(pf_eff, T, k_tot)
        derived["zt_calc"] = zt_calc
        if zt_rep is not None:
            rd = _rel_diff(zt_rep, zt_calc)
            derived["zt_rel_diff"] = rd
            if rd > tol["zt_rel_tol"]:
                fails.append(
                    f"ZT_MISMATCH: ZT_reported={zt_rep:.3f} vs PF*T/kappa={zt_calc:.3f} (rel_diff={rd:.1%}; "
                    "check anisotropy direction mismatch between PF and kappa, or unit error)."
                )

    if zt_rep is not None:
        if zt_rep < bounds["zt_min"]:
            fails.append(f"ZT_NEGATIVE: ZT={zt_rep:.3f} < 0.")
        elif zt_rep > bounds["zt_warning_high"]:
            warnings.append(
                f"ZT_HIGH_WARNING: ZT={zt_rep:.3f} > {bounds['zt_warning_high']} for BST; "
                "re-verify anisotropy measurement directions and original data."
            )

    # 9. Mechanical Hv <-> GPa consistency
    if hv is not None and hv <= 0:
        fails.append(f"HV_NONPOSITIVE: vickers_hardness_hv={hv} <= 0.")
    if hv_gpa is not None and hv_gpa <= 0:
        fails.append(f"HV_GPA_NONPOSITIVE: vickers_hardness_gpa={hv_gpa} <= 0.")
    if hv is not None and hv_gpa is not None and hv > 0 and hv_gpa > 0:
        expected_gpa = hv * HV_TO_GPA
        rd = _rel_diff(hv_gpa, expected_gpa)
        if rd > tol["hv_gpa_rel_tol"]:
            fails.append(
                f"HV_GPA_MISMATCH: Hv={hv:.1f} -> {expected_gpa:.3f} GPa vs reported {hv_gpa:.3f} GPa (rel_diff={rd:.1%})."
            )

    if fails:
        status = "fail"
    elif warnings:
        status = "warning"
    else:
        status = "pass"

    return {
        "measurement_id": row.get("measurement_id"),
        "sample_id": row.get("sample_id"),
        "doi": row.get("doi"),
        "material_form": material_form,
        "temperature_k": T,
        "test_direction": direction,
        "verification_status": v_status,
        "physics_check_status": status,
        "fails": fails,
        "warnings": warnings,
        "derived": derived,
    }


def detect_cross_direction_anisotropy_risks(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Audit sample-level records to detect mixed directions at the same temperature."""
    issues: list[dict[str, Any]] = []
    if df.empty:
        return issues

    te_df = df[df["measurement_type"] == "thermoelectric_transport"].copy()
    if te_df.empty:
        return issues

    for (sample_id, temp_k), grp in te_df.groupby(["sample_id", "temperature_k"], dropna=True):
        dirs = sorted(set(grp["test_direction"].dropna().astype(str)))
        if len(dirs) <= 1:
            continue
        # Check if one direction has only electrical properties and another has only thermal conductivity
        elec_only_dirs = []
        therm_only_dirs = []
        for d, dgrp in grp.groupby("test_direction"):
            has_elec = dgrp[["seebeck_uV_per_K", "electrical_conductivity_S_per_cm", "power_factor_uW_per_cm_K2"]].notna().any().any()
            has_kappa = dgrp["thermal_conductivity_total_W_per_mK"].notna().any()
            if has_elec and not has_kappa:
                elec_only_dirs.append(d)
            if has_kappa and not has_elec:
                therm_only_dirs.append(d)

        if elec_only_dirs and therm_only_dirs:
            issues.append(
                {
                    "sample_id": sample_id,
                    "temperature_k": float(temp_k),
                    "issue_type": "CROSS_DIRECTION_PF_KAPPA_SPLIT",
                    "elec_only_directions": elec_only_dirs,
                    "kappa_only_directions": therm_only_dirs,
                    "message": (
                        f"Sample {sample_id} at T={temp_k} K has electrical transport in {elec_only_dirs} "
                        f"and kappa in {therm_only_dirs}. NEVER combine PF and kappa across different directions to compute ZT."
                    ),
                }
            )
    return issues


def validate_dataframe(df: pd.DataFrame) -> dict[str, Any]:
    """Run row-level physics consistency checks and cross-row anisotropy audits on a DataFrame."""
    cfg = load_schema_config()
    row_results = [validate_measurement_row(row.to_dict(), schema_cfg=cfg) for _, row in df.iterrows()]
    anisotropy_risks = detect_cross_direction_anisotropy_risks(df)

    counts = {"pass": 0, "warning": 0, "fail": 0}
    for r in row_results:
        counts[r["physics_check_status"]] += 1

    return {
        "summary": {
            "total_measurements": len(row_results),
            "pass": counts["pass"],
            "warning": counts["warning"],
            "fail": counts["fail"],
            "cross_direction_risks": len(anisotropy_risks),
            "unverified_count": int(sum(1 for r in row_results if r["verification_status"] != "verified")),
        },
        "cross_direction_anisotropy_risks": anisotropy_risks,
        "row_results": row_results,
    }


def run_database_validation(
    db_path: Path = DEFAULT_DB_PATH,
    report_path: Path = PROCESSED_DATA_DIR / "validation_report.json",
    write_back_status: bool = True,
) -> dict[str, Any]:
    """Validate all measurements in SQLite DB, optionally writing status back to measurements table."""
    with sqlite3.connect(db_path) as conn:
        df = pd.read_sql_query("SELECT * FROM v_all_measurements_full", conn)

    report = validate_dataframe(df)

    if write_back_status and report["row_results"]:
        with sqlite3.connect(db_path) as conn:
            cur = conn.cursor()
            for r in report["row_results"]:
                notes = "; ".join(r["fails"] + r["warnings"])
                cur.execute(
                    """
                    UPDATE measurements
                    SET physics_check_status = ?, physics_check_notes = ?
                    WHERE measurement_id = ?
                    """,
                    (r["physics_check_status"], notes or "OK", r["measurement_id"]),
                )
            conn.commit()

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Run physics consistency and unit validation on BST database.")
    parser.add_argument("--db-path", type=Path, default=DEFAULT_DB_PATH, help="Path to SQLite DB.")
    parser.add_argument(
        "--report-path",
        type=Path,
        default=PROCESSED_DATA_DIR / "validation_report.json",
        help="Path to output JSON validation report.",
    )
    parser.add_argument("--no-write-back", action="store_true", help="Do not update physics_check_status in DB.")
    args = parser.parse_args()

    report = run_database_validation(
        db_path=args.db_path,
        report_path=args.report_path,
        write_back_status=not args.no_write_back,
    )
    print(json.dumps(report["summary"], indent=2, ensure_ascii=False))
    print(f"Full report saved to: {args.report_path}")


if __name__ == "__main__":
    main()
