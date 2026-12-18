"""Unit tests for the 3-tier SQLite database, NaN preservation, and strict provenance checks."""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from bst_review.database.manager import DatabaseManager


def _seed_paper(db: DatabaseManager) -> None:
    # In-memory test fixture only (never written to production DB)
    papers_df = pd.DataFrame(
        [
            {
                "doi": "10.9999/test.bst.fixture",
                "title": "Test Fixture Paper on Bi0.5Sb1.5Te3",
                "pub_year": 2024,
                "era_category": "recent_2021_2026",
                "material_form_primary": "bulk",
                "relevance_score": 90.0,
            }
        ]
    )
    res = db.upsert_papers_from_df(papers_df)
    assert res["inserted"] == 1


def test_verified_requires_provenance(tmp_path: Path):
    db = DatabaseManager(tmp_path / "test.db")
    _seed_paper(db)

    bad_sample = pd.DataFrame(
        [
            {
                "sample_id": "TEST-S1",
                "doi": "10.9999/test.bst.fixture",
                "sample_label_in_paper": "BST-0",
                "nominal_formula": "Bi0.5Sb1.5Te3",
                "material_form": "bulk",
                "verification_status": "verified",
                "source_page": np.nan,
                "source_ref": np.nan,
            }
        ]
    )
    with pytest.raises(ValueError, match="source_page"):
        db.upsert_samples_from_df(bad_sample)


def test_three_tier_insert_and_nan_roundtrip(tmp_path: Path):
    db = DatabaseManager(tmp_path / "test.db")
    _seed_paper(db)

    samples_df = pd.DataFrame(
        [
            {
                "sample_id": "TEST-S1",
                "doi": "10.9999/test.bst.fixture",
                "sample_label_in_paper": "BST-SPS",
                "nominal_formula": "Bi0.5Sb1.5Te3",
                "bi_x": 0.5,
                "sb_2_minus_x": 1.5,
                "te_y": 3.0,
                "material_form": "bulk",
                "dopant_elements": np.nan,
                "grain_size_um": np.nan,
                "source_page": "p. 2",
                "source_ref": "Section 2.1",
                "verification_status": "verified",
                "verified_by": "TEST",
            }
        ]
    )
    db.upsert_samples_from_df(samples_df, reviewer="TEST")

    meas_df = pd.DataFrame(
        [
            {
                "measurement_id": "TEST-S1-M1",
                "sample_id": "TEST-S1",
                "doi": "10.9999/test.bst.fixture",
                "measurement_type": "thermoelectric_transport",
                "temperature_k": 300.0,
                "test_direction": "perpendicular_to_press",
                "seebeck_uV_per_K": 200.0,
                "electrical_conductivity_S_per_cm": 1000.0,
                "power_factor_uW_per_cm_K2": 40.0,
                "thermal_conductivity_total_W_per_mK": 1.2,
                "zt_reported": 1.0,
                "carrier_concentration_cm_minus3": np.nan,
                "extraction_method": "table_direct",
                "source_page": "p. 4",
                "source_figure_or_table": "Table 1",
                "verification_status": "verified",
                "verified_by": "TEST",
            }
        ]
    )
    db.upsert_measurements_from_df(meas_df, reviewer="TEST")

    verified = db.read_table("v_verified_measurements_full")
    assert len(verified) == 1
    assert pd.isna(verified.loc[0, "carrier_concentration_cm_minus3"])
    assert pd.isna(verified.loc[0, "grain_size_um"])

    audit = db.read_table("review_audit_log")
    assert len(audit) == 2  # 1 sample + 1 measurement audit log entry
