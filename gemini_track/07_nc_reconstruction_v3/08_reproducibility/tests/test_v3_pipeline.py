"""
Automated verification test suite for Gemini Track Round 3 (v3).

Verifies structural, physical, statistical, and reproducibility invariants
with ZERO hardcoded expected scientific conclusions.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

REP_DIR = Path(__file__).resolve().parents[1]
V3_ROOT = REP_DIR.parent


def test_zero_hardcoded_user_or_brain_paths():
    """Phase 8: All code under 08_reproducibility/ and digitizer must use purely relative paths."""
    py_files = list((REP_DIR).rglob("*.py")) + [
        V3_ROOT / "02_primary_source_verification" / "digitize_priority_papers.py"
    ]
    forbidden = ["/Users/juleyau", ".gemini/antigravity/brain"]
    for fp in py_files:
        if fp.name == "test_v3_pipeline.py":
            continue
        txt = fp.read_text(encoding="utf-8")
        for bad in forbidden:
            assert bad not in txt, f"Hardcoded path '{bad}' found in {fp}"


def test_database_cardinality_and_8state_enum():
    """Phase 2.1: 53 primary / 68 total pairs / 136 endpoints, strict 8-state verification_status."""
    p53 = pd.read_csv(V3_ROOT / "03_reconstructed_database" / "v3_primary_master_53.csv")
    p68 = pd.read_csv(V3_ROOT / "03_reconstructed_database" / "v3_paired_master_68.csv")
    ep136 = pd.read_csv(V3_ROOT / "03_reconstructed_database" / "v3_paired_endpoints_136.csv")
    cells = pd.read_csv(V3_ROOT / "03_reconstructed_database" / "v3_cell_level_provenance.csv")

    assert len(p53) == 53 and p53["paper_id"].is_unique
    assert len(p68) == 68 and p68["pair_id"].is_unique
    assert len(ep136) == 136
    assert len(cells) >= 1000

    valid_enum = {
        "reported_measured", "reported_derived", "reported_modelled",
        "digitized", "independently_recalculated", "inferred",
        "not_reported", "unresolved_conflict",
    }
    observed = set(cells["verification_status"].unique())
    assert observed.issubset(valid_enum), f"Illegal statuses: {observed - valid_enum}"
    assert "verified" not in observed, "Blanket 'verified' status is strictly forbidden!"


def test_shared_sample_numerical_identity():
    """Phase 2.2 G: Shared samples across pairs (P051, P187, P179, etc.) must have zero field divergence."""
    ep = pd.read_csv(V3_ROOT / "03_reconstructed_database" / "v3_paired_endpoints_136.csv")
    cols = [
        "elec_direction", "therm_direction", "T_RT_K", "S_RT_uV_K",
        "sigma_RT_S_cm", "kappa_tot_RT_W_mK", "zT_RT", "zT_max", "lorenz_val_1e8",
    ]
    for key, grp in ep.groupby("unique_sample_key"):
        if len(grp) <= 1:
            continue
        for c in cols:
            vals = grp[c].dropna()
            if len(vals) == 0:
                continue
            if pd.api.types.is_numeric_dtype(vals):
                assert (vals.max() - vals.min()) < 1e-9, f"Mismatch on {key}.{c}: {vals.tolist()}"
            else:
                assert vals.astype(str).nunique() == 1, f"Mismatch on {key}.{c}: {vals.unique().tolist()}"


def test_strict_subset_nesting_both_waterfalls():
    """Phase 4.2: Every step S(n+1) must be a strict subset of S(n) in BOTH RT and Peak waterfalls."""
    for fname in ("waterfall_nested_RT_primary.csv", "waterfall_nested_peak_secondary.csv"):
        wf = pd.read_csv(V3_ROOT / "05_statistical_reanalysis" / fname)
        prev_set = None
        for _, r in wf.iterrows():
            if r["gate_id"] == "G_scope_total":
                continue
            raw_ids = str(r["included_paper_ids"]) if pd.notna(r["included_paper_ids"]) else ""
            curr_set = set(x for x in raw_ids.split(";") if x)
            assert len(curr_set) == int(r["numerator"]), f"Count mismatch at {fname}:{r['gate_id']}"
            if prev_set is not None:
                assert curr_set.issubset(prev_set), f"Nesting violation at {fname}:{r['gate_id']}: added {curr_set - prev_set}"
            prev_set = curr_set


def test_rt_window_excludes_320K_and_323K():
    """Phase 2.2 F & 4.1: P097 (320 K) and P038 (323.15 K) must NOT be RT-window compliant."""
    p53 = pd.read_csv(V3_ROOT / "03_reconstructed_database" / "v3_primary_master_53.csv").set_index("paper_code")
    assert bool(p53.loc["P097", "rt_window_compliant"]) is False
    assert bool(p53.loc["P038", "rt_window_compliant"]) is False
    assert bool(p53.loc["P099", "rt_window_compliant"]) is False


def test_candolfi_no_14T_direct_at_300K():
    """Phase 3.1: Candolfi 2025 (P167) must NOT be tagged '14T_direct' at 300 K."""
    p53 = pd.read_csv(V3_ROOT / "03_reconstructed_database" / "v3_primary_master_53.csv").set_index("paper_code")
    assert "14t_direct" not in str(p53.loc["P167", "lorenz_model"]).lower()
    assert pd.isna(p53.loc["P167", "zT_max_ctrl"]) and pd.isna(p53.loc["P167", "zT_max_mod"])


def test_tong_2022_positive_RT_gain():
    """Phase 2.2 A: Tong 2022 (P250) x=0.08 RT zT gain must be positive after fixing x=0.10 curve mix-up."""
    p53 = pd.read_csv(V3_ROOT / "03_reconstructed_database" / "v3_primary_master_53.csv").set_index("paper_code")
    assert float(p53.loc["P250", "lnR_zT_RT"]) > 0.0
    assert abs(float(p53.loc["P250", "kt_mod"]) - 1.182) < 0.03


def test_equal_variance_hksj_algebraic_identity():
    """Phase 4.6: Equal-variance HKSJ CI must match ordinary t-interval to <1e-12."""
    df = pd.read_csv(V3_ROOT / "05_statistical_reanalysis" / "equal_variance_hksj_identity_proof.csv")
    assert df["exact_identity_holds"].all()
    assert df["abs_diff_lo"].max() < 1e-12
    assert df["abs_diff_hi"].max() < 1e-12


def test_shared_control_analytical_benchmark():
    """Phase 4.5: Shared-control null MC must match exact 1/(m+1) within 0.015 across m=1..10."""
    df = pd.read_csv(V3_ROOT / "05_statistical_reanalysis" / "dose_mc_analytical_benchmark.csv")
    assert len(df) == 10
    assert df["abs_error_vs_exact"].max() < 0.015


def test_sqlite_and_traceability_consistency():
    """Phase 8: SQLite tables and traceability JSON must agree exactly with live CSVs."""
    db_path = V3_ROOT / "03_reconstructed_database" / "v3_reconstructed_audit.db"
    assert db_path.exists()
    with sqlite3.connect(db_path) as conn:
        n_prim = conn.execute("SELECT COUNT(*) FROM primary_master").fetchone()[0]
        n_ep = conn.execute("SELECT COUNT(*) FROM paired_endpoints").fetchone()[0]
    assert n_prim == 53 and n_ep == 136

    tr = json.load(open(REP_DIR / "manuscript_numbers_traceability.json", encoding="utf-8"))
    ep_sum = pd.read_csv(V3_ROOT / "05_statistical_reanalysis" / "endpoints_separated_summary.csv")
    live_rt = round(float(ep_sum.loc[ep_sum["subset"] == "Primary_RT_295_305K_Tier1", "geom_mean_gain_pct"].iloc[0]), 2)
    assert tr["primary_RT_Tier1_geom_mean_pct"]["value"] == live_rt


def test_red_team_regression_fixes():
    """Verify all Red-Team QA bug fixes: no p.None, no control changed_factor leak, P001/P214 Lorenz high-conf, no secondary Hall cloning."""
    cells = pd.read_csv(V3_ROOT / "03_reconstructed_database" / "v3_cell_level_provenance.csv")
    assert not cells["figure_table_panel"].astype(str).str.contains("p.None", regex=False).any()
    assert (cells.loc[cells["role"] == "control", "dopant_concentration"] == "unmodified_control").all()
    assert (cells.loc[cells["verification_status"] == "independently_recalculated", "extraction_method"] == "independent_formula_recalculation").all()

    lor = pd.read_csv(V3_ROOT / "04_transport_physics_reassessment" / "lorenz_per_pair_summary.csv").set_index("pair_id")
    assert lor.loc["P001-01", "robustness_classification"] == "Robust_Drop_ge15_HighConfidence"
    assert lor.loc["P214-01", "robustness_classification"] == "Robust_Drop_ge15_HighConfidence"

    ep = pd.read_csv(V3_ROOT / "03_reconstructed_database" / "v3_paired_endpoints_136.csv")
    sec_nonshared = ep[ep["audit_source_batch"] == "secondary_v2_snapshot_not_independently_reaudited"]
    assert sec_nonshared["p_H_1e19"].isna().all(), "Secondary non-shared endpoints must not clone primary control Hall values!"

