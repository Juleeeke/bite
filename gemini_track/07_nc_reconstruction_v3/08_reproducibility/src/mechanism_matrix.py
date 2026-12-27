"""
Paper-level 9-criterion mechanism evidence matrix engine (Phase 6 — Red-Team Hardened).

Addresses all red-team findings:
  1. Fixes C7 scoring inversion: evaluates actual Lorenz sensitivity (scenD_all_drop15 AND
     no physical-domain sign flip AND admissible residual) uniformly WITHOUT perversely
     penalizing honest authors (e.g., P051, P214) for labeling their high-T plot axis
     'kappa_L + kappa_bip' while letting 'not_reported' or unsubtracted high-T 'kappa_L' pass.
     Bipolar conflation is tracked transparently in its own column!
  2. Consolidates bespoke compound descriptions into 7 canonical primary physical transport
     mechanism families (avoiding 37-way string hyper-fragmentation), while retaining exact
     granular claims.
  3. Reports BOTH:
       - Strict C1-C9 joint qualification (requiring complete decoupling from carrier shifts,
         Cp caveats, and internal source conflicts)
       - Pragmatic C1-C8 joint qualification (objective experimental + model-sensitivity +
         stability criteria without requiring zero carrier-density co-variation)
     explicitly allowing 0 Grade A mechanisms under strict C1-C9 while transparently showing
     what survives under C1-C8!
"""

from __future__ import annotations

from typing import Tuple

import numpy as np
import pandas as pd


def map_primary_mechanism_family(raw_mech: str) -> str:
    """Map granular mechanism descriptions into 7 clean physical transport mechanism families."""
    s = str(raw_mech or "").lower()
    if "interface_phonon" in s or "magnetic" in s or "amorphous_interface" in s or "nanoprecipitate_phonon" in s:
        return "Interface_and_Nanoprecipitate_Phonon_Scattering"
    if "dislocation" in s:
        return "Dislocation_Strain_Phonon_Scattering"
    if "nanograin" in s or "grain_boundary" in s or "nanotwin" in s or "bimodal" in s or "porosity" in s:
        return "Grain_Boundary_and_Nanostructure_Scattering"
    if "bipolar" in s:
        return "Bipolar_Suppression_and_Carrier_Tuning"
    if "band" in s or "energy_filtering" in s or "topological" in s or "inelastic" in s:
        return "Band_Engineering_and_Electronic_Scattering"
    if "antisite" in s or "carrier" in s or "point_defect" in s:
        return "Point_Defect_and_Carrier_Optimization"
    return "Process_and_Texture_Control"


def evaluate_paper_level_mechanism_matrix(
    primary_df: pd.DataFrame,
    lorenz_summary_df: pd.DataFrame,
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Evaluate all 53 papers individually across C1-C9, then aggregate cleanly by primary mechanism family."""
    lor_map = lorenz_summary_df.set_index("paper_id").to_dict(orient="index") if len(lorenz_summary_df) else {}
    paper_rows = []

    for _, r in primary_df.iterrows():
        pid = int(r["paper_id"])
        lor = lor_map.get(pid, {})

        c1 = True  # all rows in primary_df have verified within-paper control
        c2 = bool(r["is_codirectional"])
        c3 = bool(r["rt_window_compliant"]) and pd.notna(r["lnR_zT_RT"])
        c4 = bool(r["is_single_factor"])
        c5_rt_090 = bool(pd.notna(r["zT_RT_ctrl"]) and r["zT_RT_ctrl"] >= 0.90)
        c5_pk_100 = bool(pd.notna(r["zT_max_ctrl"]) and r["zT_max_ctrl"] >= 1.00 and bool(r["has_valid_peak_pair"]))
        c6 = bool(r["has_direct_micro_spec"])

        # C7 (FIXED): Objective model sensitivity check WITHOUT perverse label inversion!
        claims_kL = bool(r["author_claimed_kL_drop"])
        bipolar_labeled = (lor.get("thermal_residual_label", "") == "kappa_L_plus_kappa_bip")
        if claims_kL:
            c7 = bool(
                lor.get("scenD_all_drop15", False)
                and (not lor.get("scenE_phys_sign_flip", True))
                and lor.get("physical_admissibility", "") == "admissible"
            )
            c7_note = (
                f"kL_claim; scenD_all15={lor.get('scenD_all_drop15')}, "
                f"scenF_P={lor.get('scenF_P_drop_ge15', np.nan):.2f}, "
                f"label={lor.get('thermal_residual_label', 'missing')}"
                if pd.notna(lor.get("scenF_P_drop_ge15", np.nan))
                else f"kL_claim; no_complete_RT_data"
            )
        else:
            mu_gain = pd.notna(r.get("mu_W_ctrl")) and pd.notna(r.get("mu_W_mod")) and (r["mu_W_mod"] > r["mu_W_ctrl"])
            pf_gain = pd.notna(r.get("PF_ctrl")) and pd.notna(r.get("PF_mod")) and (r["PF_mod"] > r["PF_ctrl"])
            c7 = bool(mu_gain or pf_gain)
            c7_note = f"electronic_claim; mu_W_up={mu_gain}, PF_up={pf_gain}"

        c8 = bool(r["has_te_stability_or_repro"])

        # C9: Strict complete decoupling from alternative physical explanations AND zero unresolved conflicts
        alt_flags = []
        if not c2:
            alt_flags.append("anisotropy_or_unspecified_direction")
        if not c4:
            alt_flags.append("co_varied_processing_or_composition")
        if bool(r.get("has_unresolved_source_conflict", False)):
            alt_flags.append("unresolved_original_paper_conflict")
        if claims_kL and bipolar_labeled:
            alt_flags.append("residual_labeled_kL_plus_kbip")
        if bool(r.get("alt_explanation_flag", False)):
            alt_flags.append(str(r.get("alt_explanation_note", "carrier_or_methodology_confound")))
        c9 = len(alt_flags) == 0

        score_9 = int(sum([c1, c2, c3, c4, c5_rt_090, c6, c7, c8, c9]))
        score_8 = int(sum([c1, c2, c3, c4, c5_rt_090, c6, c7, c8]))

        # Two transparent qualification tiers (both require positive RT gain >15%)
        rt_gain_gt15 = bool(pd.notna(r["lnR_zT_RT"]) and r["lnR_zT_RT"] > np.log(1.15))
        joint_c1_c8_rt15 = (score_8 == 8) and rt_gain_gt15 and (not bool(r.get("has_unresolved_source_conflict", False)))
        joint_c1_c8_incl_conf = (score_8 == 8) and rt_gain_gt15
        joint_strict_c1_c9_rt15 = (score_9 == 9) and rt_gain_gt15

        prim_fam = map_primary_mechanism_family(str(r["claimed_transport_mechanism"]))

        paper_rows.append({
            "paper_id": f"P{pid:03d}",
            "first_author": r["first_author"],
            "pub_year": r["pub_year"],
            "doi": r["doi"],
            "material_class": r["material_class"],
            "modification_strategy": r["modification_strategy"],
            "primary_mechanism_family": prim_fam,
            "claimed_transport_mechanism": r["claimed_transport_mechanism"],
            "C1_valid_within_paper_control": c1,
            "C2_explicit_codirectional_axes": c2,
            "C3_matched_temp_295_305K": c3,
            "C4_single_factor_identifiable": c4,
            "C5_competitive_baseline_ge090": c5_rt_090,
            "C5_alt_peak_baseline_ge100": c5_pk_100,
            "C6_direct_mechanism_evidence": c6,
            "C7_model_sensitivity_pass": c7,
            "C8_te_repeat_or_stability": c8,
            "C9_no_unruled_alt_explanation": c9,
            "bipolar_labeled_flag": bipolar_labeled,
            "has_unresolved_source_conflict": bool(r.get("has_unresolved_source_conflict", False)),
            "criteria_met_of_8": score_8,
            "criteria_met_of_9": score_9,
            "joint_C1_C8_conflictfree_RT15": joint_c1_c8_rt15,
            "joint_C1_C8_all_RT15": joint_c1_c8_incl_conf,
            "joint_all9_plus_RT_gt15": joint_strict_c1_c9_rt15,
            "C7_detail": c7_note,
            "C9_alternative_explanations": ";".join(alt_flags),
        })

    paper_matrix = pd.DataFrame(paper_rows)

    # Aggregate strictly by the 7 canonical primary mechanism families (NO cross-paper patchwork!)
    mech_rows = []
    for fam, grp in paper_matrix.groupby("primary_mechanism_family", sort=True):
        n_tot = len(grp)
        n_c9 = int(grp["joint_all9_plus_RT_gt15"].sum())
        n_c8_clean = int(grp["joint_C1_C8_conflictfree_RT15"].sum())
        n_c8_all = int(grp["joint_C1_C8_all_RT15"].sum())
        n_c2_c4 = int((grp["C2_explicit_codirectional_axes"] & grp["C4_single_factor_identifiable"]).sum())
        n_c6_c7 = int((grp["C6_direct_mechanism_evidence"] & grp["C7_model_sensitivity_pass"]).sum())
        n_c8_flag = int(grp["C8_te_repeat_or_stability"].sum())

        # Strict Grade A: >=2 independent studies EACH jointly passing C1-C9 + RT >15%
        # Pragmatic Provisional Grade B: >=2 independent studies EACH passing C1-C8 (conflict-free) + RT >15%,
        #   OR >=1 study passing C1-C9
        # Grade C: >=1 study passing C1-C8 OR C2+C4+C6
        # Grade D: none meeting C2+C4+C6
        if n_c9 >= 2:
            grade = "Grade_A_Confirmed_Decoupled"
        elif (n_c9 >= 1) or (n_c8_clean >= 2):
            grade = "Grade_B_Provisional_C1_C8_NotDecoupled"
        elif (n_c8_all >= 1) or int((grp["C2_explicit_codirectional_axes"] & grp["C4_single_factor_identifiable"] & grp["C6_direct_mechanism_evidence"]).sum()) >= 1:
            grade = "Grade_C_Suggestive_Incomplete"
        else:
            grade = "Grade_D_Unverified_or_Confounded"

        mech_rows.append({
            "primary_mechanism_family": fam,
            "n_papers_total": n_tot,
            "n_strict_codir_singlefactor": n_c2_c4,
            "n_direct_micro_AND_model_pass": n_c6_c7,
            "n_te_stability_repro": n_c8_flag,
            "n_joint_C1_C8_all_RT15": n_c8_all,
            "n_joint_C1_C8_conflictfree_RT15": n_c8_clean,
            "n_joint_all9_RT_gt15": n_c9,
            "max_criteria_of_9": int(grp["criteria_met_of_9"].max()),
            "v3_evidence_grade": grade,
            "qualifying_C1_C8_clean_ids": ";".join(grp.loc[grp["joint_C1_C8_conflictfree_RT15"], "paper_id"].tolist()),
            "qualifying_C1_C8_all_ids": ";".join(grp.loc[grp["joint_C1_C8_all_RT15"], "paper_id"].tolist()),
            "all_paper_ids": ";".join(grp["paper_id"].tolist()),
        })

    mech_summary = pd.DataFrame(mech_rows).sort_values(
        by=["n_joint_all9_RT_gt15", "n_joint_C1_C8_conflictfree_RT15", "n_papers_total"],
        ascending=[False, False, False],
    )
    return paper_matrix, mech_summary
