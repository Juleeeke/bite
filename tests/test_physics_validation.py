"""Unit tests for physics consistency equations, unit conversions, and anisotropy checks."""

import pandas as pd
import pytest

from bst_review.validation.physics_check import (
    calc_kappa_e_wf,
    calc_power_factor,
    calc_sigma_from_rho,
    calc_zt,
    convert_conductivity_to_S_per_cm,
    convert_kappa_to_W_per_mK,
    convert_pf_to_uW_per_cm_K2,
    convert_resistivity_to_uOhm_m,
    convert_seebeck_to_uV_per_K,
    convert_temp_to_k,
    detect_cross_direction_anisotropy_risks,
    validate_measurement_row,
)


def test_unit_conversions():
    assert convert_temp_to_k(26.85, "C") == pytest.approx(300.0)
    assert convert_seebeck_to_uV_per_K(0.21, "mV/K") == pytest.approx(210.0)
    assert convert_conductivity_to_S_per_cm(1e5, "S/m") == pytest.approx(1000.0)
    assert convert_resistivity_to_uOhm_m(1.0, "mOhm*cm") == pytest.approx(10.0)
    assert convert_pf_to_uW_per_cm_K2(4.0, "mW/(m*K^2)") == pytest.approx(40.0)
    assert convert_kappa_to_W_per_mK(12.0, "mW/(cm*K)") == pytest.approx(1.2)


def test_core_physics_formulas():
    assert calc_sigma_from_rho(10.0) == pytest.approx(1000.0)
    assert calc_power_factor(200.0, 1000.0) == pytest.approx(40.0)
    assert calc_zt(40.0, 300.0, 1.2) == pytest.approx(1.0)
    assert calc_kappa_e_wf(2.0, 1000.0, 300.0) == pytest.approx(0.6)


def test_consistent_verified_row_passes():
    row = {
        "measurement_id": "M-PASS",
        "sample_id": "S1",
        "doi": "10.9999/test",
        "material_form": "bulk",
        "measurement_type": "thermoelectric_transport",
        "temperature_k": 300.0,
        "test_direction": "perpendicular_to_press",
        "seebeck_uV_per_K": 200.0,
        "electrical_conductivity_S_per_cm": 1000.0,
        "electrical_resistivity_uOhm_m": 10.0,
        "power_factor_uW_per_cm_K2": 40.0,
        "thermal_conductivity_total_W_per_mK": 1.2,
        "thermal_conductivity_elec_W_per_mK": 0.6,
        "thermal_conductivity_lattice_W_per_mK": 0.6,
        "lorenz_number_1e8_W_Ohm_K2": 2.0,
        "zt_reported": 1.0,
        "vickers_hardness_hv": 80.0,
        "vickers_hardness_gpa": 0.785,
        "source_page": "p. 5",
        "source_figure_or_table": "Table 2",
        "verification_status": "verified",
    }
    res = validate_measurement_row(row)
    assert res["physics_check_status"] == "pass"
    assert res["fails"] == []
    assert res["warnings"] == []


def test_detects_pf_zt_unit_errors_and_negative_seebeck():
    row = {
        "measurement_id": "M-FAIL",
        "sample_id": "S1",
        "doi": "10.9999/test",
        "material_form": "bulk",
        "measurement_type": "thermoelectric_transport",
        "temperature_k": 300.0,
        "test_direction": "perpendicular_to_press",
        "seebeck_uV_per_K": -180.0,  # Wrong sign for p-type BST
        "electrical_conductivity_S_per_cm": 1000.0,
        "power_factor_uW_per_cm_K2": 3.24,  # 10x unit mistake (mW/mK^2 entered as uW/cmK^2)
        "thermal_conductivity_total_W_per_mK": 1.0,
        "zt_reported": 1.35,  # Inconsistent with PF*T/kappa
        "source_page": "p. 4",
        "source_figure_or_table": "Fig. 2",
        "verification_status": "verified",
    }
    res = validate_measurement_row(row)
    assert res["physics_check_status"] == "fail"
    joined = " ".join(res["fails"])
    assert "SEEBECK_NOT_PTYPE" in joined
    assert "PF_MISMATCH" in joined
    assert "ZT_MISMATCH" in joined


def test_cross_direction_anisotropy_risk_detection():
    df = pd.DataFrame(
        [
            {
                "measurement_id": "M1",
                "sample_id": "S-ANISO",
                "measurement_type": "thermoelectric_transport",
                "temperature_k": 300.0,
                "test_direction": "perpendicular_to_press",
                "seebeck_uV_per_K": 210.0,
                "electrical_conductivity_S_per_cm": 900.0,
                "power_factor_uW_per_cm_K2": 39.69,
                "thermal_conductivity_total_W_per_mK": float("nan"),
            },
            {
                "measurement_id": "M2",
                "sample_id": "S-ANISO",
                "measurement_type": "thermoelectric_transport",
                "temperature_k": 300.0,
                "test_direction": "parallel_to_press",
                "seebeck_uV_per_K": float("nan"),
                "electrical_conductivity_S_per_cm": float("nan"),
                "power_factor_uW_per_cm_K2": float("nan"),
                "thermal_conductivity_total_W_per_mK": 0.95,
            },
        ]
    )
    risks = detect_cross_direction_anisotropy_risks(df)
    assert len(risks) == 1
    assert risks[0]["issue_type"] == "CROSS_DIRECTION_PF_KAPPA_SPLIT"


def test_wf_kappa_e_exceeds_total_warning():
    row = {
        "measurement_id": "M-WF-WARN",
        "sample_id": "S1",
        "doi": "10.9999/test",
        "material_form": "bulk",
        "measurement_type": "thermoelectric_transport",
        "temperature_k": 303.0,
        "test_direction": "perpendicular_to_press",
        "electrical_resistivity_uOhm_m": 6.0,
        "lorenz_number_1e8_W_Ohm_K2": 1.723,
        "thermal_conductivity_total_W_per_mK": 0.80,
        "source_page": "p. 9",
        "source_figure_or_table": "Table 1",
        "verification_status": "verified",
    }
    res = validate_measurement_row(row)
    assert res["physics_check_status"] == "warning"
    assert any("WF_KAPPA_E_EXCEEDS_TOTAL" in w for w in res["warnings"])

