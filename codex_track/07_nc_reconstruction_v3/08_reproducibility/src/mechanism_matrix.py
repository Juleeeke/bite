"""
Paper-level 9-criterion mechanism evidence matrix engine (Phase 6).

Eliminates v2's cross-paper patchwork grading by requiring EACH paper to be evaluated
independently across all 9 criteria BEFORE aggregating cross-paper replication.
Explicitly separates:
  - material_class (e.g., oxide/carbide nanocomposite, chalcogenide secondary phase, elemental dopant)
  - modification_strategy (e.g., liquid-phase compaction, melt-spinning, point-defect alloying)
  - claimed_transport_mechanism (e.g., dislocation phonon scattering, energy filtering, carrier optimization)

Explicitly allows ZERO Grade A mechanisms if no physical transport mechanism achieves
joint within-paper qualification across >=2 independent studies.
"""

from __future__ import annotations

from typing import Dict, Tuple

import numpy as np
import pandas as pd


CRITERIA_COLS = [
    "C1_valid_within_paper_control",
    "C2_explicit_codirectional_axes",
    "C3_matched_temp_295_305K",
    "C4_single_factor_identifiable",
    "C5_competitive_baseline_ge090",
    "C6_direct_mechanism_evidence",
    "C7_model_sensitivity_pass",
    "C8_te_repeat_or_stability",
    "C9_no_unruled_alt_explanation",
]


def evaluate_paper_level_mechanism_matrix(
    primary_df: pd.DataFrame,
    lorenz_summary_df: pd.DataFrame,
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Evaluate all paired papers individually across C1-C9, then aggregate strictly by
    claimed_transport_mechanism WITHOUT allowing cross-paper patchwork of missing criteria.
    """
    lor_map = lorenz_summary_df.set_index("paper_id").to_dict(orient="index") if len(lorenz_summary_df) else {}
    paper_rows = []

    for _, r in primary_df.iterrows():
        pid = int(r["paper_id"])
        lor = lor_map.get(pid, {})

        c1 = True  # all rows in primary_df have verified within-paper control
        c2 = bool(r["is_codirectional"])
        c3 = bool(r["rt_window_compliant"]) and pd.notna(r["lnR_zT_RT"])
        c4 = bool(r["is_single_factor"])
        # Competitive baseline assessed strictly at matched RT (>=0.90) AND separately reported for peak (>=1.00)
        c5_rt_090 = bool(pd.notna(r["zT_RT_ctrl"]) and r["zT_RT_ctrl"] >= 0.90)
        c5_pk_100 = bool(pd.notna(r["zT_max_ctrl"]) and r["zT_max_ctrl"] >= 1.00 and bool(r["has_valid_peak_pair"]))
        c6 = bool(r["has_direct_micro_spec"])

        # C7: Model sensitivity pass:
        # For thermal-scattering claims, must pass Scenario D common-f [0.70, 1.00] AND no sign flip in physically admissible Scenario E
        # For electronic/carrier-optimization claims (not claiming kL drop as primary mechanism), check positive mu_W or PF consistency
        claims_kL = bool(r["author_claimed_kL_drop"])
        if claims_kL:
            c7 = bool(
                lor.get("scenD_all_drop15", False)
                and (not lor.get("scenE_phys_sign_flip", True))
                and lor.get("physical_admissibility", "") == "admissible"
                and (lor.get("thermal_residual_label", "") != "kappa_L_plus_kappa_bip")
            )
            c7_note = (
                f"kL_claim; scenD_all15={lor.get('scenD_all_drop15')}, "
                f"label={lor.get('thermal_residual_label', 'missing')}, "
                f"rob={lor.get('robustness_classification', 'no_data')}"
            )
        else:
            # Electronic/band/carrier mechanism: check weighted mobility or PF gain at matched RT
            mu_gain = (
                pd.notna(r.get("mu_W_ctrl"))
                and pd.notna(r.get("mu_W_mod"))
                and (r["mu_W_mod"] > r["mu_W_ctrl"])
            )
            pf_gain = (
                pd.notna(r.get("PF_ctrl"))
                and pd.notna(r.get("PF_mod"))
                and (r["PF_mod"] > r["PF_ctrl"])
            )
            c7 = bool(mu_gain or pf_gain)
            c7_note = f"electronic_claim; mu_W_up={mu_gain}, PF_up={pf_gain}"

        c8 = bool(r["has_te_stability_or_repro"])

        # C9: Absence of unruled alternative physical explanation or unresolved conflict
        # Must NOT have: unresolved internal text/fig conflict, unseparated bipolar residual when claiming pure kL,
        # co-varied process confounding, direction omission/mismatch, or pure carrier-density shift explaining the gain
        alt_flags = []
        if not c2:
            alt_flags.append("anisotropy_or_unspecified_direction")
        if not c4:
            alt_flags.append("co_varied_processing_or_composition")
        if bool(r.get("has_unresolved_source_conflict", False)):
            alt_flags.append("unresolved_original_paper_conflict")
        if claims_kL and lor.get("thermal_residual_label", "") == "kappa_L_plus_kappa_bip":
            alt_flags.append("bipolar_conflated_in_residual_kappa")
        if bool(r.get("alt_explanation_flag", False)):
            alt_flags.append(str(r.get("alt_explanation_note", "carrier_or_bipolar_confounding")))
        c9 = len(alt_flags) == 0

        score_9 = int(sum([c1, c2, c3, c4, c5_rt_090, c6, c7, c8, c9]))
        joint_strict_rt = all([c1, c2, c3, c4, c5_rt_090, c6, c7, c8, c9]) and bool(
            pd.notna(r["lnR_zT_RT"]) and r["lnR_zT_RT"] > np.log(1.15)
        )
        # Slightly relaxed sensitivity (peak baseline >= 0.90, peak gain > 20%, regardless of RT gain >15%)
        joint_peak_sens = all([c1, c2, c4, c6, c7, c8, c9]) and bool(
            pd.notna(r["zT_max_ctrl"]) and r["zT_max_ctrl"] >= 0.90
            and pd.notna(r["lnR_zT_max"]) and r["lnR_zT_max"] > np.log(1.20)
            and bool(r["has_valid_peak_pair"])
        )

        paper_rows.append({
            "paper_id": f"P{pid:03d}",
            "first_author": r["first_author"],
            "pub_year": r["pub_year"],
            "doi": r["doi"],
            "material_class": r["material_class"],
            "modification_strategy": r["modification_strategy"],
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
            "criteria_met_of_9": score_9,
            "joint_all9_plus_RT_gt15": joint_strict_rt,
            "joint_peak_sensitivity_pass": joint_peak_sens,
            "C7_detail": c7_note,
            "C9_alternative_explanations": ";".join(alt_flags),
        })

    paper_matrix = pd.DataFrame(paper_rows)

    # Aggregate strictly by claimed_transport_mechanism (NO cross-paper patchwork!)
    mech_rows = []
    for mech, grp in paper_matrix.groupby("claimed_transport_mechanism", sort=True):
        n_tot = len(grp)
        n_joint_rt = int(grp["joint_all9_plus_RT_gt15"].sum())
        n_joint_pk = int(grp["joint_peak_sensitivity_pass"].sum())
        n_c2_c4 = int((grp["C2_explicit_codirectional_axes"] & grp["C4_single_factor_identifiable"]).sum())
        n_c6_c7 = int((grp["C6_direct_mechanism_evidence"] & grp["C7_model_sensitivity_pass"]).sum())
        n_c8 = int(grp["C8_te_repeat_or_stability"].sum())
        max_criteria = int(grp["criteria_met_of_9"].max()) if n_tot else 0

        # Strict paper-level grading rule:
        # Grade A (Confirmed): >=2 independent papers EACH jointly satisfy all 9 criteria + RT gain >15%
        # Grade B (Provisional / Single-study or Peak-only): >=1 paper satisfies all 9 criteria (RT or Peak sensitivity),
        #         OR >=2 papers satisfy C1-C7 + C9 (lacking only independent TE stability/repeatability C8)
        # Grade C (Suggestive / Partially Controlled): >=1 paper satisfies C2+C4+C6 but fails model sensitivity/C9/baseline
        # Grade D (Unverified / Confounded): no paper meets C2+C4+C6 simultaneously
        n_all_except_c8 = int(
            (
                grp["C1_valid_within_paper_control"]
                & grp["C2_explicit_codirectional_axes"]
                & grp["C3_matched_temp_295_305K"]
                & grp["C4_single_factor_identifiable"]
                & grp["C5_competitive_baseline_ge090"]
                & grp["C6_direct_mechanism_evidence"]
                & grp["C7_model_sensitivity_pass"]
                & grp["C9_no_unruled_alt_explanation"]
            ).sum()
        )
        if n_joint_rt >= 2:
            grade = "Grade_A_Confirmed_Replicated"
        elif (n_joint_rt >= 1) or (n_joint_pk >= 2) or (n_all_except_c8 >= 2):
            grade = "Grade_B_Provisional_Limited"
        elif n_c2_c4 >= 1 and int((grp["C2_explicit_codirectional_axes"] & grp["C4_single_factor_identifiable"] & grp["C6_direct_mechanism_evidence"]).sum()) >= 1:
            grade = "Grade_C_Suggestive_Incomplete"
        else:
            grade = "Grade_D_Unverified_or_Confounded"

        mech_rows.append({
            "claimed_transport_mechanism": mech,
            "n_papers_total": n_tot,
            "n_strict_codir_singlefactor": n_c2_c4,
            "n_direct_micro_AND_model_pass": n_c6_c7,
            "n_te_stability_repro": n_c8,
            "n_joint_all9_except_C8": n_all_except_c8,
            "n_joint_all9_RT_gt15": n_joint_rt,
            "n_joint_peak_sens": n_joint_pk,
            "max_criteria_single_paper": max_criteria,
            "v3_evidence_grade": grade,
            "qualifying_RT_paper_ids": ";".join(grp.loc[grp["joint_all9_plus_RT_gt15"], "paper_id"].tolist()),
            "qualifying_peak_paper_ids": ";".join(grp.loc[grp["joint_peak_sensitivity_pass"], "paper_id"].tolist()),
            "all_paper_ids": ";".join(grp["paper_id"].tolist()),
        })

    mech_summary = pd.DataFrame(mech_rows).sort_values(
        by=["n_joint_all9_RT_gt15", "n_joint_peak_sens", "n_papers_total"],
        ascending=[False, False, False],
    )
    return paper_matrix, mech_summary
