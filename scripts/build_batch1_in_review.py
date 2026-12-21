#!/usr/bin/env python3
"""Build Batch 1 verbatim PDF-extracted Sample & Measurement CSVs (status='in_review', awaiting human sign-off).

Every numerical value in this script was read verbatim from the corresponding PDF text or table
in data/raw/pdfs/. Missing fields are explicitly left as NaN. No plot values were guessed and no
data were fabricated.
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

import pandas as pd

from bst_review.config import INTERIM_DATA_DIR
from bst_review.database.manager import MEASUREMENT_COLUMNS, SAMPLE_COLUMNS

NAN = float("nan")
KB_OVER_E_SQ_1E8 = (1.380649e-23 / 1.602176634e-19) ** 2 * 1e8  # ~0.742584 (in 1e-8 W*Ohm/K^2)


def _sample(**kwargs: Any) -> dict[str, Any]:
    row = {col: NAN for col in SAMPLE_COLUMNS}
    row["verification_status"] = "in_review"
    row["verified_by"] = ""
    row["verified_at"] = ""
    row.update(kwargs)
    return row


def _meas(**kwargs: Any) -> dict[str, Any]:
    row = {col: NAN for col in MEASUREMENT_COLUMNS}
    row["verification_status"] = "in_review"
    row["verified_by"] = ""
    row["verified_at"] = ""
    row["digitizer_tool"] = ""
    row.update(kwargs)
    return row


def build_batch1_records() -> tuple[pd.DataFrame, pd.DataFrame]:
    samples: list[dict[str, Any]] = []
    meas: list[dict[str, Any]] = []

    # -------------------------------------------------------------------------
    # 1. Deng et al. (2018) Science Advances, 10.1126/sciadv.aar5606 [BULK]
    # -------------------------------------------------------------------------
    doi = "10.1126/sciadv.aar5606"
    samples.extend([
        _sample(
            sample_id="BST-2018-DengSciAdv-S01", doi=doi,
            sample_label_in_paper="Bi0.5Sb1.5Te3 (0 wt% excess Te)",
            nominal_formula="Bi0.5Sb1.5Te3", bi_x=0.5, sb_2_minus_x=1.5, te_y=3.0,
            material_form="bulk", matrix_phase="Bi0.5Sb1.5Te3",
            synthesis_method="Melting + Melt spinning", consolidation_method="SPS",
            sintering_temp_k=753.15, sintering_pressure_mpa=70.0, sintering_time_min=3.0,
            relative_density_pct=99.0, lotgering_factor_f=0.0,
            orientation_texture="isotropic (F=0)",
            microstructure_notes="Randomly arranged lamellar grains 10-50 um; no excess Te.",
            source_page="p. 3, p. 6", source_ref="Fig. 2B; Materials and Methods",
            remarks="AI-extracted verbatim from PDF; relative density reported as >99%; awaiting human sign-off.",
        ),
        _sample(
            sample_id="BST-2018-DengSciAdv-S02", doi=doi,
            sample_label_in_paper="Bi0.5Sb1.5Te3 + 20 wt% excess Te (squeezed out)",
            nominal_formula="Bi0.5Sb1.5Te3", bi_x=0.5, sb_2_minus_x=1.5, te_y=3.0,
            material_form="bulk", matrix_phase="Bi0.5Sb1.5Te3",
            synthesis_method="Melting + Melt spinning (20 wt% excess Te)",
            consolidation_method="Liquid-phase SPS (Te expelled)",
            sintering_temp_k=753.15, sintering_pressure_mpa=70.0, sintering_time_min=3.0,
            relative_density_pct=99.0,
            microstructure_notes="Excess Te expelled during SPS; dense grain-boundary dislocations & enhanced texturing.",
            source_page="p. 5, p. 6", source_ref="Fig. 5D; Materials and Methods",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        ),
        _sample(
            sample_id="BST-2018-DengSciAdv-S03", doi=doi,
            sample_label_in_paper="Bi0.5Sb1.5Te3 + 25 wt% excess Te (squeezed out)",
            nominal_formula="Bi0.5Sb1.5Te3", bi_x=0.5, sb_2_minus_x=1.5, te_y=3.0,
            material_form="bulk", matrix_phase="Bi0.5Sb1.5Te3",
            synthesis_method="Melting + Melt spinning (25 wt% excess Te)",
            consolidation_method="Liquid-phase SPS (Te expelled)",
            sintering_temp_k=753.15, sintering_pressure_mpa=70.0, sintering_time_min=3.0,
            relative_density_pct=99.0, lotgering_factor_f=0.17,
            orientation_texture="(00l) preferred perpendicular to press (F=0.17)",
            microstructure_notes="Dense GB dislocation arrays (40 nm Moire pleats); EPMA confirms Bi:Sb:Te ~ 1:3:6 after Te expulsion.",
            source_page="p. 3, p. 6", source_ref="Fig. 2B, Fig. 3; Materials and Methods",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        ),
    ])
    meas.extend([
        _meas(
            measurement_id="BST-2018-DengSciAdv-S01-M01", sample_id="BST-2018-DengSciAdv-S01", doi=doi,
            measurement_type="hall_transport", temperature_k=300.0, test_direction="perpendicular_to_press",
            carrier_mobility_cm2_per_Vs=182.0,
            extraction_method="text_direct", source_page="p. 5", source_figure_or_table="Text p. 5 (fig. S5)",
            remarks="p_H reported as range 2.25-2.40e19 cm^-3 across all samples; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2018-DengSciAdv-S01-M02", sample_id="BST-2018-DengSciAdv-S01", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="parallel_to_press",
            power_factor_uW_per_cm_K2=37.0,
            extraction_method="text_direct", source_page="p. 5", source_figure_or_table="Fig. 5C / Text p. 5",
            remarks="Converted from 3.7 mW/(m*K^2); awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2018-DengSciAdv-S01-M03", sample_id="BST-2018-DengSciAdv-S01", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=350.0, test_direction="perpendicular_to_press",
            thermal_conductivity_total_W_per_mK=0.94,
            extraction_method="text_direct", source_page="p. 4", source_figure_or_table="Fig. 4A / Text p. 4",
            remarks="Minimum kappa_perp at 350 K; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2018-DengSciAdv-S02-M01", sample_id="BST-2018-DengSciAdv-S02", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=350.0, test_direction="perpendicular_to_press",
            zt_reported=1.24,
            extraction_method="text_direct", source_page="p. 5, p. 6", source_figure_or_table="Fig. 5D / Text p. 5-6",
            remarks="Same-direction ZT_perp=1.24 (paper demonstrates erroneous PF_perp+kappa_para mix yields fake 1.7); awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2018-DengSciAdv-S03-M01", sample_id="BST-2018-DengSciAdv-S03", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="perpendicular_to_press",
            electrical_conductivity_S_per_cm=857.0, power_factor_uW_per_cm_K2=42.0,
            carrier_mobility_cm2_per_Vs=230.0,
            extraction_method="text_direct", source_page="p. 5", source_figure_or_table="Fig. 5A, 5C / Text p. 5",
            remarks="PF converted from 4.2 mW/(m*K^2); awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2018-DengSciAdv-S03-M02", sample_id="BST-2018-DengSciAdv-S03", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="parallel_to_press",
            electrical_conductivity_S_per_cm=round(857.0 / 1.6, 1), power_factor_uW_per_cm_K2=31.0,
            extraction_method="text_direct", source_page="p. 5", source_figure_or_table="Fig. 5A, 5C / Text p. 5",
            remarks="Text p. 5 states sigma_para is 1.6x smaller than sigma_perp (857 S/cm) and PF_para=3.1 mW/(m*K^2); awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2018-DengSciAdv-S03-M03", sample_id="BST-2018-DengSciAdv-S03", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=350.0, test_direction="perpendicular_to_press",
            thermal_conductivity_total_W_per_mK=1.03, thermal_conductivity_lattice_W_per_mK=0.65, zt_reported=1.24,
            extraction_method="text_direct", source_page="p. 4, p. 6", source_figure_or_table="Fig. 4A, 4C, 5D / Text p. 4, 6",
            remarks="Strict perpendicular-direction measurement; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2018-DengSciAdv-S03-M04", sample_id="BST-2018-DengSciAdv-S03", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=350.0, test_direction="parallel_to_press",
            thermal_conductivity_total_W_per_mK=0.74,
            extraction_method="text_direct", source_page="p. 4, p. 6", source_figure_or_table="Fig. 4B / Text p. 4, 6",
            remarks="Parallel-direction kappa_tot=0.74 W/(m*K), illustrating strong thermal anisotropy; awaiting human sign-off.",
        ),
    ])

    # -------------------------------------------------------------------------
    # 2. Qin et al. (2022) Advanced Science, 10.1002/advs.202200432 [BULK + MECH]
    # -------------------------------------------------------------------------
    doi = "10.1002/advs.202200432"
    qin_specs = [
        ("S01", "Bi0.4Sb1.6Te2.97", 2.97, "High density of annealing nanotwins (Te-deficient)"),
        ("S02", "Bi0.4Sb1.6Te2.98", 2.98, "High density of annealing nanotwins; cut into 100x100 um bars"),
        ("S03", "Bi0.4Sb1.6Te2.99", 2.99, "Elevated nanotwin density"),
        ("S04", "Bi0.4Sb1.6Te3",    3.00, "Lower nanotwin density (stoichiometric reference)"),
        ("S05", "Bi0.4Sb1.6Te3.01", 3.01, "Scarce nanotwins (Te-compensated)"),
        ("S06", "Bi0.4Sb1.6Te3.02", 3.02, "Scarce nanotwins (Te-compensated)"),
        ("S07", "Bi0.4Sb1.6Te3.03", 3.03, "Scarce nanotwins (Te-compensated)"),
    ]
    for code, label, te_y, micro in qin_specs:
        samples.append(
            _sample(
                sample_id=f"BST-2022-QinAdvSci-{code}", doi=doi,
                sample_label_in_paper=label, nominal_formula=label,
                bi_x=0.4, sb_2_minus_x=1.6, te_y=te_y,
                material_form="bulk", matrix_phase="Bi0.4Sb1.6Te3",
                synthesis_method="Melting (1073 K 10 h) + High-energy ball milling (2 h)",
                consolidation_method="SPS",
                sintering_temp_k=673.15, sintering_pressure_mpa=80.0, sintering_time_min=5.0,
                grain_size_range="0.1-5 um",
                microstructure_notes=micro + "; relative density 95-98% across series.",
                source_page="p. 2, p. 8", source_ref="Fig. 2; Experimental Section",
                remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
            )
        )
    meas.extend([
        _meas(
            measurement_id="BST-2022-QinAdvSci-S01-M01", sample_id="BST-2022-QinAdvSci-S01", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=303.15, test_direction="perpendicular_to_press",
            electrical_conductivity_S_per_cm=1375.0, zt_avg_reported=1.07, zt_avg_t_min_k=303.15, zt_avg_t_max_k=523.15,
            extraction_method="text_direct", source_page="p. 6, p. 7", source_figure_or_table="Fig. 4a, 4f / Text p. 6-7",
            remarks="sigma converted from 137.5e3 S/m; ZT_avg over 30-250 C; note text p. 6 prints '23.3 mW cm^-1 K^-2' (apparent unit typo for uW cm^-1 K^-2), omitted pending human check.",
        ),
        _meas(
            measurement_id="BST-2022-QinAdvSci-S01-M02", sample_id="BST-2022-QinAdvSci-S01", doi=doi,
            measurement_type="mechanical", temperature_k=300.0, test_direction="isotropic_or_unspecified",
            compressive_strength_mpa=250.0,
            extraction_method="text_direct", source_page="p. 1, p. 7", source_figure_or_table="Fig. 5a, Fig. S7 / Text p. 7",
            remarks="Reported as >250 MPa (5 repeated tests range 234-263 MPa); Vickers hardness printed as '156 MPa' on p. 8 (unit ambiguous vs HV/GPa), left NaN pending human check.",
        ),
        _meas(
            measurement_id="BST-2022-QinAdvSci-S02-M01", sample_id="BST-2022-QinAdvSci-S02", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=303.15, test_direction="perpendicular_to_press",
            zt_avg_reported=1.06, zt_avg_t_min_k=303.15, zt_avg_t_max_k=523.15,
            extraction_method="text_direct", source_page="p. 7", source_figure_or_table="Fig. 4f / Text p. 7",
            remarks="ZT_avg over 30-250 C; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2022-QinAdvSci-S02-M02", sample_id="BST-2022-QinAdvSci-S02", doi=doi,
            measurement_type="mechanical", temperature_k=300.0, test_direction="isotropic_or_unspecified",
            compressive_strength_mpa=250.0,
            extraction_method="text_direct", source_page="p. 2", source_figure_or_table="Fig. 5a / Text p. 2",
            remarks="Reported as over 250 MPa; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2022-QinAdvSci-S03-M01", sample_id="BST-2022-QinAdvSci-S03", doi=doi,
            measurement_type="hall_transport", temperature_k=300.0, test_direction="perpendicular_to_press",
            carrier_concentration_cm_minus3=2.48e19, carrier_mobility_cm2_per_Vs=222.0,
            extraction_method="text_direct", source_page="p. 6", source_figure_or_table="Text p. 6 (Table S1)",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2022-QinAdvSci-S04-M01", sample_id="BST-2022-QinAdvSci-S04", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=303.15, test_direction="perpendicular_to_press",
            electrical_conductivity_S_per_cm=547.0, zt_avg_reported=0.86, zt_avg_t_min_k=303.15, zt_avg_t_max_k=523.15,
            extraction_method="text_direct", source_page="p. 6, p. 7", source_figure_or_table="Fig. 4a, 4f / Text p. 6-7",
            remarks="sigma converted from 54.7e3 S/m; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2022-QinAdvSci-S04-M02", sample_id="BST-2022-QinAdvSci-S04", doi=doi,
            measurement_type="mechanical", temperature_k=300.0, test_direction="isotropic_or_unspecified",
            compressive_strength_mpa=189.0,
            extraction_method="text_direct", source_page="p. 2, p. 7", source_figure_or_table="Fig. 5a, Fig. S7 / Text p. 2, 7",
            remarks="5 repeated tests range 160-195 MPa; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2022-QinAdvSci-S05-M01", sample_id="BST-2022-QinAdvSci-S05", doi=doi,
            measurement_type="hall_transport", temperature_k=300.0, test_direction="perpendicular_to_press",
            carrier_concentration_cm_minus3=2.37e19, carrier_mobility_cm2_per_Vs=303.1,
            extraction_method="text_direct", source_page="p. 6", source_figure_or_table="Text p. 6 (Table S1)",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2022-QinAdvSci-S05-M02", sample_id="BST-2022-QinAdvSci-S05", doi=doi,
            measurement_type="mechanical", temperature_k=300.0, test_direction="isotropic_or_unspecified",
            compressive_strength_mpa=140.0,
            extraction_method="text_direct", source_page="p. 7", source_figure_or_table="Fig. 5a / Text p. 7",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2022-QinAdvSci-S06-M01", sample_id="BST-2022-QinAdvSci-S06", doi=doi,
            measurement_type="mechanical", temperature_k=300.0, test_direction="isotropic_or_unspecified",
            compressive_strength_mpa=113.0,
            extraction_method="text_direct", source_page="p. 7", source_figure_or_table="Fig. 5a / Text p. 7",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2022-QinAdvSci-S07-M01", sample_id="BST-2022-QinAdvSci-S07", doi=doi,
            measurement_type="mechanical", temperature_k=300.0, test_direction="isotropic_or_unspecified",
            compressive_strength_mpa=114.0,
            extraction_method="text_direct", source_page="p. 7", source_figure_or_table="Fig. 5a / Text p. 7",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        ),
    ])

    # -------------------------------------------------------------------------
    # 3. Zhou et al. (2025) Nature Communications, 10.1038/s41467-025-62611-2 [BULK]
    # -------------------------------------------------------------------------
    doi = "10.1038/s41467-025-62611-2"
    zhou_table1 = [
        ("S01", "BST",    "Zone melting (commercial ingot)", "As-grown ZM", 1.37e19, 388.98, 11.7, 1e6,   "Dislocation density ~1e5-1e6 cm^-2 (p. 5); ICP-OES Bi8.51Sb28.92Te62.57."),
        ("S02", "BST-S",  "Zone melting + sieved (0.6-1 um) + SGF-RM (1000g, 10 min)", "Super-gravity re-melting", 2.08e19, 279.01, 10.3, NAN, "ICP-OES Bi9.99Sb29.27Te60.74; fine powder 0.6-1 um."),
        ("S03", "BST-1",  "Zone melting + hand-milled + SGF-RM (1000g, 1 min)", "Super-gravity re-melting", 2.42e19, 358.62, 7.2, 7.0e12, "Dislocation density 7e12 cm^-2 (p. 5); micropores + antisite defects; ICP-OES Bi10.20Sb28.45Te61.35."),
        ("S04", "BST-10", "Zone melting + hand-milled + SGF-RM (1000g, 10 min)", "Super-gravity re-melting", 2.69e19, 315.06, 7.4, NAN, "ICP-OES Bi8.57Sb29.12Te62.30."),
    ]
    for code, label, synth, consol, p_val, mu_val, rho_uohm_m, disl, micro in zhou_table1:
        samples.append(
            _sample(
                sample_id=f"BST-2025-ZhouNatComm-{code}", doi=doi,
                sample_label_in_paper=label, nominal_formula="Bi0.48Sb1.52Te3.03",
                bi_x=0.48, sb_2_minus_x=1.52, te_y=3.03,
                material_form="bulk", matrix_phase="Bi0.48Sb1.52Te3.03",
                synthesis_method=synth, consolidation_method=consol,
                dislocation_density_cm_minus2=disl,
                microstructure_notes=micro,
                source_page="p. 3, p. 4, p. 7", source_ref="Table 1; Methods",
                remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
            )
        )
        meas.append(
            _meas(
                measurement_id=f"BST-2025-ZhouNatComm-{code}-M01",
                sample_id=f"BST-2025-ZhouNatComm-{code}", doi=doi,
                measurement_type="hall_transport", temperature_k=300.0,
                test_direction="parallel_to_growth",
                carrier_concentration_cm_minus3=p_val,
                carrier_mobility_cm2_per_Vs=mu_val,
                electrical_resistivity_uOhm_m=rho_uohm_m,
                effective_mass_m0=1.05,
                extraction_method="table_direct", source_page="p. 4, p. 8",
                source_figure_or_table="Table 1 (p. 4); Methods (p. 8)",
                remarks="rho converted from 10^-3 Ohm*cm (1 mOhm*cm = 10 uOhm*m); main transport measured parallel (cross-plane) to super-gravity field direction (p. 8); awaiting human sign-off.",
            )
        )
    # Key peak/avg ZT reported in text for SGF-RM optimized BST-1 (p. 1-3)
    meas.append(
        _meas(
            measurement_id="BST-2025-ZhouNatComm-S03-M02",
            sample_id="BST-2025-ZhouNatComm-S03", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=375.0,
            test_direction="parallel_to_growth",
            zt_reported=1.91, zt_avg_reported=1.63, zt_avg_t_min_k=300.0, zt_avg_t_max_k=500.0,
            extraction_method="text_direct", source_page="p. 2, p. 3",
            source_figure_or_table="Fig. 1g, Fig. 2f / Text p. 2-3",
            remarks="Text reports peak ZT 1.91-1.97 at 375 K, ZT_avg 1.63-1.66 (300-500 K), PF 44.5-48.9 uW/(cm*K^2) at 300 K, kappa_L 0.15-0.25 W/(m*K) at 300 K; conservative lower bound recorded; awaiting human sign-off.",
        )
    )

    # -------------------------------------------------------------------------
    # 4. Candolfi et al. (2025) Nature Communications, 10.1038/s41467-025-66578-y [BULK]
    # -------------------------------------------------------------------------
    doi = "10.1038/s41467-025-66578-y"
    samples.extend([
        _sample(
            sample_id="BST-2025-CandolfiNatComm-S01", doi=doi,
            sample_label_in_paper="Ref (powder metallurgy Bi0.4Sb1.6Te3)",
            nominal_formula="Bi0.4Sb1.6Te3", bi_x=0.4, sb_2_minus_x=1.6, te_y=3.0,
            material_form="bulk", matrix_phase="Bi0.4Sb1.6Te3",
            synthesis_method="Melting (983 K 5 h) + Water quenching + Agate mortar grinding",
            consolidation_method="SPS",
            sintering_temp_k=773.0, sintering_pressure_mpa=30.0, sintering_time_min=5.0,
            relative_density_pct=97.0,
            microstructure_notes="Conventional powder metallurgy reference; phase pure by PXRD.",
            source_page="p. 2, p. 9", source_ref="Results; Methods",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        ),
        _sample(
            sample_id="BST-2025-CandolfiNatComm-S02", doi=doi,
            sample_label_in_paper="MS (melt-spun Bi0.4Sb1.6Te3)",
            nominal_formula="Bi0.4Sb1.6Te3", bi_x=0.4, sb_2_minus_x=1.6, te_y=3.0,
            material_form="bulk", matrix_phase="Bi0.4Sb1.6Te3",
            synthesis_method="Melting + Melt spinning (35 m/s, 10 um ribbons)",
            consolidation_method="SPS",
            sintering_temp_k=773.0, sintering_pressure_mpa=30.0, sintering_time_min=5.0,
            relative_density_pct=97.0,
            microstructure_notes="Finer nano-sized grains and higher dislocation density inherited from melt spinning.",
            source_page="p. 2, p. 9", source_ref="Results; Methods",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        ),
    ])
    meas.extend([
        _meas(
            measurement_id="BST-2025-CandolfiNatComm-S01-M01", sample_id="BST-2025-CandolfiNatComm-S01", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="perpendicular_to_press",
            seebeck_uV_per_K=160.0,
            thermal_conductivity_total_W_per_mK=1.5, thermal_conductivity_lattice_W_per_mK=0.9,
            carrier_concentration_cm_minus3=3.9e19, carrier_mobility_cm2_per_Vs=230.0,
            lorenz_number_1e8_W_Ohm_K2=1.25,
            extraction_method="text_direct", source_page="p. 2, p. 4, p. 8",
            source_figure_or_table="Fig. 1, Fig. 2, Fig. 4 / Text p. 2, 4, 8",
            remarks="High-field (14 T) Debye-Callaway extrapolated kappa_L~0.9 W/(m*K); anomalous inelastic Lorenz L~1.1-1.5e-8 (Landauer/model ~1.25e-8 at S=160 uV/K); awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2025-CandolfiNatComm-S02-M01", sample_id="BST-2025-CandolfiNatComm-S02", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="perpendicular_to_press",
            seebeck_uV_per_K=160.0,
            thermal_conductivity_total_W_per_mK=1.5, thermal_conductivity_lattice_W_per_mK=0.9,
            carrier_concentration_cm_minus3=4.7e19, carrier_mobility_cm2_per_Vs=175.0,
            lorenz_number_1e8_W_Ohm_K2=1.25,
            extraction_method="text_direct", source_page="p. 2, p. 4, p. 8",
            source_figure_or_table="Fig. 1, Fig. 2, Fig. 4 / Text p. 2, 4, 8",
            remarks="Extrapolated kappa_L range 0.8-1.0 W/(m*K) (midpoint 0.9 recorded); parallel-direction kappa_L~0.6-0.7 W/(m*K) for both samples (p. 4); awaiting human sign-off.",
        ),
    ])

    # -------------------------------------------------------------------------
    # 5. Madavali et al. (2021) Materials, 10.3390/ma14174870 [BULK + MECH]
    # -------------------------------------------------------------------------
    doi = "10.3390/ma14174870"
    madavali_rows = [
        ("S01", "32-75 um",  38.84, 2.83e19, 272.0, 53.92, 1.17, NAN,  NAN,   NAN),
        ("S02", "75-125 um", 106.09, 2.69e19, 310.0, NAN,  NAN,  42.2, 1.257, 400.0),
        ("S03", "125-200 um", 169.50, 2.49e19, 330.0, NAN, NAN,  42.0, 1.24,  400.0),
        ("S04", "<200 um",   72.24, 2.86e19, 318.0, NAN,   NAN,  NAN,  NAN,   NAN),
    ]
    for code, label, psa, p_val, mu_val, hv, k_min, pf_val, zt_val, zt_t in madavali_rows:
        samples.append(
            _sample(
                sample_id=f"BST-2021-MadavaliMat-{code}", doi=doi,
                sample_label_in_paper=f"Cu0.07Bi0.5Sb1.5Te3 ({label})",
                nominal_formula="Cu0.07Bi0.5Sb1.5Te3", bi_x=0.5, sb_2_minus_x=1.5, te_y=3.0,
                material_form="bulk", matrix_phase="Bi0.5Sb1.5Te3",
                dopant_elements="Cu", dopant_conc_value=0.07, dopant_conc_unit="wt%",
                synthesis_method=f"Water atomization (powder size {label}, mean {psa} um)",
                consolidation_method="Hot pressing",
                sintering_temp_k=763.15, sintering_pressure_mpa=50.0, sintering_time_min=30.0,
                relative_density_pct=98.0,
                microstructure_notes=f"Single-phase rhombohedral R-3m; relative density >98%; mean powder size {psa} um.",
                source_page="p. 3, p. 4, p. 6", source_ref="Section 2, Fig. 2a, Fig. 4",
                remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
            )
        )
        meas.append(
            _meas(
                measurement_id=f"BST-2021-MadavaliMat-{code}-M01",
                sample_id=f"BST-2021-MadavaliMat-{code}", doi=doi,
                measurement_type="hall_transport", temperature_k=300.0, test_direction="perpendicular_to_press",
                carrier_concentration_cm_minus3=p_val, carrier_mobility_cm2_per_Vs=mu_val,
                extraction_method="table_direct", source_page="p. 3, p. 10",
                source_figure_or_table="Table 1 (p. 10)",
                remarks="All TE transport properties measured perpendicular to pressing (p. 3, 8); awaiting human sign-off.",
            )
        )
        if not math.isnan(hv):
            meas.append(
                _meas(
                    measurement_id=f"BST-2021-MadavaliMat-{code}-M02",
                    sample_id=f"BST-2021-MadavaliMat-{code}", doi=doi,
                    measurement_type="mechanical", temperature_k=300.0, test_direction="isotropic_or_unspecified",
                    vickers_hardness_hv=hv,
                    extraction_method="text_direct", source_page="p. 6, p. 11",
                    source_figure_or_table="Fig. 4d / Text p. 6, 11",
                    remarks="Load 300 gf; awaiting human sign-off.",
                )
            )
        if not math.isnan(zt_val):
            meas.append(
                _meas(
                    measurement_id=f"BST-2021-MadavaliMat-{code}-M03",
                    sample_id=f"BST-2021-MadavaliMat-{code}", doi=doi,
                    measurement_type="thermoelectric_transport", temperature_k=zt_t, test_direction="perpendicular_to_press",
                    zt_reported=zt_val,
                    extraction_method="text_direct", source_page="p. 10, p. 11",
                    source_figure_or_table="Fig. 6c / Text p. 10-11",
                    remarks="Peak ZT at 400 K; awaiting human sign-off.",
                )
            )
        if not math.isnan(pf_val):
            meas.append(
                _meas(
                    measurement_id=f"BST-2021-MadavaliMat-{code}-M04",
                    sample_id=f"BST-2021-MadavaliMat-{code}", doi=doi,
                    measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="perpendicular_to_press",
                    power_factor_uW_per_cm_K2=pf_val,
                    electrical_conductivity_S_per_cm=1457.33 if code == "S03" else NAN,
                    extraction_method="text_direct", source_page="p. 1, p. 8",
                    source_figure_or_table="Fig. 5a, 5c / Text p. 1, 8",
                    remarks="PF converted from 4.22 / 4.20 mW/(m*K^2); awaiting human sign-off.",
                )
            )
    # 32-75 um S_max and k_min
    meas.append(
        _meas(
            measurement_id="BST-2021-MadavaliMat-S01-M03", sample_id="BST-2021-MadavaliMat-S01", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=425.0, test_direction="perpendicular_to_press",
            seebeck_uV_per_K=208.52,
            extraction_method="text_direct", source_page="p. 8", source_figure_or_table="Fig. 5b / Text p. 8",
            remarks="Peak Seebeck at 425 K; kappa_min=1.17 W/(m*K) near 400 K (p. 8); awaiting human sign-off.",
        )
    )

    # -------------------------------------------------------------------------
    # 6. Bai et al. (2022) Advanced Science, 10.1002/advs.202105709 [BULK]
    # -------------------------------------------------------------------------
    doi = "10.1002/advs.202105709"
    samples.append(
        _sample(
            sample_id="BST-2022-BaiAdvSci-S01", doi=doi,
            sample_label_in_paper="Bi0.5Sb1.5Te3 (BM + HP)",
            nominal_formula="Bi0.5Sb1.5Te3", bi_x=0.5, sb_2_minus_x=1.5, te_y=3.0,
            material_form="bulk", matrix_phase="Bi0.5Sb1.5Te3",
            synthesis_method="Melting (1023 K 10 h) + Ball milling (SPEX 8000M, 4 h)",
            consolidation_method="DC hot pressing",
            sintering_temp_k=723.0, sintering_pressure_mpa=50.0, sintering_time_min=2.0,
            grain_size_um=1.0, grain_size_range="<1 um",
            microstructure_notes="Fine grain size <1 um to weaken anisotropy; rhombohedral R-3m up to 10.3 GPa.",
            source_page="p. 6", source_ref="Experimental Section",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        )
    )
    meas.extend([
        _meas(
            measurement_id="BST-2022-BaiAdvSci-S01-M01", sample_id="BST-2022-BaiAdvSci-S01", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="isotropic_or_unspecified",
            seebeck_uV_per_K=233.5, electrical_resistivity_uOhm_m=17.0,
            power_factor_uW_per_cm_K2=31.0, zt_reported=1.0,
            carrier_mobility_cm2_per_Vs=190.0,
            extraction_method="text_direct", source_page="p. 2, p. 3, p. 4",
            source_figure_or_table="Fig. 1d, Fig. 4a, 4c, 4e, 4f / Text p. 2-4",
            remarks="Ambient pressure (0 GPa); PF converted from 3.1 mW/(m*K^2); note S^2/rho = 32.07 uW/(cm*K^2) vs 31.0 (3.3% diff); awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2022-BaiAdvSci-S01-M02", sample_id="BST-2022-BaiAdvSci-S01", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="isotropic_or_unspecified",
            power_factor_uW_per_cm_K2=48.0, thermal_conductivity_total_W_per_mK=0.89, zt_reported=1.6,
            extraction_method="text_direct", source_page="p. 1, p. 2, p. 5",
            source_figure_or_table="Fig. 4f, Fig. 5, Fig. 6a / Text p. 1-2, 5",
            remarks="Measured under hydrostatic high pressure P = 1.8 GPa (pressure-induced ETT); NOT ambient-pressure benchmark; awaiting human sign-off.",
        ),
    ])

    # -------------------------------------------------------------------------
    # 7. Bhatt et al. (2025) Mater. Renew. Sustain. Energy, 10.1007/s40243-024-00293-4
    #    [BULK for BST-BM & BST-MG; COMPOSITE for Te-precipitate MG-2Te/5Te/10Te]
    # -------------------------------------------------------------------------
    doi = "10.1007/s40243-024-00293-4"
    bhatt_rows = [
        ("S01", "BST-BM",     "bulk",      NAN,  1.193e19, 224.0, 281.43, 0.88, 2.13, 22.0, 23.7, 2.0, 0.5,  NAN,  "Ball milling (500 RPM, 30 h) + Vacuum HP (773 K)"),
        ("S02", "BST-MG",     "bulk",      NAN,  5.052e19, 117.0, 168.80, 1.16, 2.32,  6.0, 36.0, 0.8, 1.5,  NAN,  "Melt growth (1023 K 5 h, 773 K anneal 5 h, air-quenched)"),
        ("S03", "BST-MG-2Te", "composite", 2.0,  4.266e19, NAN,   114.90, 1.08, 2.30,  8.0, NAN,  1.5, NAN,  NAN,  "Melt growth + 2 wt% excess Te (Rietveld Te phase 2.97%)"),
        ("S04", "BST-MG-5Te", "composite", 5.0,  3.283e19, NAN,   205.18, 1.26, 2.20,  6.0, 60.0, 0.8, 2.2,  1.35, "Melt growth + 5 wt% excess Te (excess Te at GBs)"),
        ("S05", "BST-MG-10Te","composite", 10.0, 3.547e19, 195.0, 258.73, 1.15, 2.24,  NAN, NAN,  0.8, NAN,  NAN,  "Melt growth + 10 wt% excess Te (Rietveld Te phase 8%)"),
    ]
    for code, label, mform, te_wt, p_val, mu_h, mu_w, m_star, l_kbe2, rho_val, pf_val, k_tot, zt_val, zt_avg, desc in bhatt_rows:
        samples.append(
            _sample(
                sample_id=f"BST-2025-BhattMRSE-{code}", doi=doi,
                sample_label_in_paper=label, nominal_formula="Bi0.5Sb1.5Te3",
                bi_x=0.5, sb_2_minus_x=1.5, te_y=3.0,
                material_form=mform, matrix_phase="Bi0.5Sb1.5Te3",
                secondary_phase="Te" if mform == "composite" else "",
                secondary_phase_content=te_wt, secondary_phase_unit="wt%" if mform == "composite" else "",
                synthesis_method=desc,
                consolidation_method="Vacuum hot pressing" if code == "S01" else "Melt growth + Air quenching",
                sintering_temp_k=773.0,
                grain_size_range="20-100 nm" if mform != "bulk" or code == "S02" else "",
                microstructure_notes=desc + "; isotropic polycrystalline claimed by XRD/SEM (p. 4).",
                source_page="p. 3, p. 4", source_ref="Experimental procedure; Fig. 1-3",
                remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
            )
        )
        meas.append(
            _meas(
                measurement_id=f"BST-2025-BhattMRSE-{code}-M01",
                sample_id=f"BST-2025-BhattMRSE-{code}", doi=doi,
                measurement_type="thermoelectric_transport", temperature_k=303.0,
                test_direction="isotropic_or_unspecified",
                electrical_resistivity_uOhm_m=rho_val,
                power_factor_uW_per_cm_K2=pf_val,
                thermal_conductivity_total_W_per_mK=k_tot,
                zt_reported=zt_val,
                zt_avg_reported=zt_avg,
                zt_avg_t_min_k=303.0 if not math.isnan(zt_avg) else NAN,
                zt_avg_t_max_k=573.0 if not math.isnan(zt_avg) else NAN,
                carrier_concentration_cm_minus3=p_val,
                carrier_mobility_cm2_per_Vs=mu_h,
                effective_mass_m0=m_star,
                weighted_mobility_cm2_per_Vs=mu_w,
                lorenz_number_1e8_W_Ohm_K2=round(l_kbe2 * KB_OVER_E_SQ_1E8, 3),
                extraction_method="table_direct", source_page="p. 4, p. 7, p. 8, p. 9",
                source_figure_or_table="Table 1 (p. 9); Fig. 4-6 / Text p. 4, 7-9",
                remarks=f"Table 1 reports L0={l_kbe2} (kB/e)^2 -> converted to 1e-8 W*Ohm/K^2; direction not explicitly stated; BST-MG-5Te ZT~2.2 requires strict human audit.",
            )
        )

    # -------------------------------------------------------------------------
    # 8. Deng et al. (2018) Energy & Environmental Science, 10.1039/c8ee00290h
    #    [BULK for solid-solution x<0.06 quench & MS x=0; COMPOSITE for ZnTe nanoprecipitates]
    # -------------------------------------------------------------------------
    doi = "10.1039/c8ee00290h"
    ees_table3 = [
        # code, label, form, sec_phase, sec_val, synth, grain_um, sigma_Scm, S_uVK, p_cm3, mu, m_star, pf_text, k_tot, k_l, zt_max, zt_t, zt_avg
        ("S01", "MS x=0",        "bulk",      "",     NAN,   "Melting + Melt spinning (20 m/s)", 7.0,  980.0,  210.0, 3.22e19, 195.0, 1.06, NAN,  NAN,  NAN,  NAN,  NAN,   NAN),
        ("S02", "MS x=0.015",    "composite", "ZnTe", 0.015, "Melting + Melt spinning (20 m/s)", 7.0,  1220.0, 185.0, 3.75e19, 203.0, 1.03, 43.0, NAN,  NAN,  1.40, 373.0, 1.20),
        ("S03", "MS x=0.03",     "composite", "ZnTe", 0.03,  "Melting + Melt spinning (20 m/s)", 7.0,  1560.0, 154.0, 5.20e19, 181.0, 1.08, NAN,  NAN,  NAN,  NAN,  NAN,   NAN),
        ("S04", "MS x=0.06",     "composite", "ZnTe", 0.06,  "Melting + Melt spinning (20 m/s)", 7.0,  2220.0, 119.0, 7.11e19, 140.0, 1.02, NAN,  1.75, NAN,  NAN,  NAN,   NAN),
        ("S05", "quench x=0",    "bulk",      "",     NAN,   "Melting + Salt-water quench + Anneal 673 K 5 d", 15.0, 870.0,  222.0, 2.22e19, 249.0, 0.98, NAN, NAN, NAN, NAN, NAN, NAN),
        ("S06", "quench x=0.015","bulk",      "",     NAN,   "Melting + Salt-water quench + Anneal 673 K 5 d", 15.0, 960.0,  216.0, 2.41e19, 242.0, 0.99, NAN, NAN, NAN, NAN, NAN, NAN),
        ("S07", "quench x=0.03", "bulk",      "",     NAN,   "Melting + Salt-water quench + Anneal 673 K 5 d", 15.0, 1070.0, 209.0, 2.72e19, 238.0, 0.99, NAN, NAN, NAN, NAN, NAN, NAN),
        ("S08", "quench x=0.06", "composite", "ZnTe", 0.06,  "Melting + Salt-water quench + Anneal 673 K 5 d", 15.0, 1280.0, 199.0, 3.16e19, 236.0, 1.01, NAN, NAN, 0.62, 1.20, 373.0, 1.10),
        ("S09", "quench x=0.12", "composite", "ZnTe", 0.12,  "Melting + Salt-water quench + Anneal 673 K 5 d", 15.0, 1420.0, 176.0, 3.72e19, 232.0, 1.02, NAN, 1.50, NAN, NAN, NAN, NAN),
    ]
    for code, label, mform, sec_ph, sec_val, synth, gr_um, sig, seb, p_val, mu, m_st, pf_txt, k_tot, k_l, zt_m, zt_t, zt_av in ees_table3:
        samples.append(
            _sample(
                sample_id=f"BST-2018-DengEES-{code}", doi=doi,
                sample_label_in_paper=label,
                nominal_formula=f"Zn{sec_val if not math.isnan(sec_val) else 0}Bi0.46Sb1.54Te{3 + (sec_val if not math.isnan(sec_val) else 0)}",
                bi_x=0.46, sb_2_minus_x=1.54, te_y=round(3.0 + (sec_val if not math.isnan(sec_val) else 0.0), 4),
                material_form=mform, matrix_phase="Bi0.46Sb1.54Te3",
                dopant_elements="Zn" if "x=0" not in label else "",
                secondary_phase=sec_ph, secondary_phase_content=sec_val,
                secondary_phase_unit="molar_ratio_x" if sec_ph else "",
                synthesis_method=synth, consolidation_method="SPS",
                sintering_temp_k=723.0, sintering_pressure_mpa=30.0, sintering_time_min=5.0,
                grain_size_um=gr_um, relative_density_pct=99.0,
                nanoprecipitate_desc="10-20 nm in-situ ZnTe nanoprecipitates (MS) / submicron-micron ZnTe (quench x>=0.06)" if sec_ph else "",
                source_page="p. 17, p. 24-25, p. 48", source_ref="Experimental Section; Table 3",
                remarks="AI-extracted verbatim from author manuscript PDF; relative density >99%; awaiting human sign-off.",
            )
        )
        meas.append(
            _meas(
                measurement_id=f"BST-2018-DengEES-{code}-M01",
                sample_id=f"BST-2018-DengEES-{code}", doi=doi,
                measurement_type="thermoelectric_transport", temperature_k=300.0,
                test_direction="perpendicular_to_press",
                seebeck_uV_per_K=seb, electrical_conductivity_S_per_cm=sig,
                power_factor_uW_per_cm_K2=pf_txt,
                thermal_conductivity_total_W_per_mK=k_tot,
                thermal_conductivity_lattice_W_per_mK=k_l,
                carrier_concentration_cm_minus3=p_val, carrier_mobility_cm2_per_Vs=mu,
                effective_mass_m0=m_st,
                extraction_method="table_direct", source_page="p. 11, p. 19-20, p. 48",
                source_figure_or_table="Table 3 (p. 48); Text p. 11, 20",
                remarks="Table 3 sigma in 10^4 S/m converted to S/cm; Table 3 header typo '10^-3' verified as 10^19 cm^-3 from text p. 9, 18; awaiting human sign-off.",
            )
        )
        if not math.isnan(zt_m):
            meas.append(
                _meas(
                    measurement_id=f"BST-2018-DengEES-{code}-M02",
                    sample_id=f"BST-2018-DengEES-{code}", doi=doi,
                    measurement_type="thermoelectric_transport", temperature_k=zt_t,
                    test_direction="perpendicular_to_press",
                    zt_reported=zt_m, zt_avg_reported=zt_av, zt_avg_t_min_k=300.0, zt_avg_t_max_k=500.0,
                    extraction_method="text_direct", source_page="p. 6, p. 21-22",
                    source_figure_or_table="Fig. 9c, Fig. 16d, Fig. 17a / Text p. 6, 21-22",
                    remarks="Perpendicular to SPS pressing direction; awaiting human sign-off.",
                )
            )
    # MS x=0.06 min kappa_L at 400 K
    meas.append(
        _meas(
            measurement_id="BST-2018-DengEES-S04-M02", sample_id="BST-2018-DengEES-S04", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=400.0, test_direction="perpendicular_to_press",
            thermal_conductivity_lattice_W_per_mK=0.35,
            extraction_method="text_direct", source_page="p. 20", source_figure_or_table="Fig. 16b / Text p. 20",
            remarks="Approaches Cahill amorphous limit 0.31 W/(m*K); awaiting human sign-off.",
        )
    )

    # -------------------------------------------------------------------------
    # 9. Sharief et al. (2021) Arch. Metall. Mater., 10.24425/amm.2021.136384 [COMPOSITE + MECH]
    # -------------------------------------------------------------------------
    doi = "10.24425/amm.2021.136384"
    sharief_table1 = [
        ("S01", "CNF-0",    "bulk",      "",    NAN,  99.70, 1.667, 0.897, 80.12, NAN,   1.06),
        ("S02", "CNF-0.05", "composite", "CNF", 0.05, 99.59, 1.669, 0.905, 86.74, NAN,   NAN),
        ("S03", "CNF-0.1",  "composite", "CNF", 0.10, 99.24, 1.673, 0.919, 94.88, NAN,   NAN),
        ("S04", "CNF-0.2",  "composite", "CNF", 0.20, 99.13, 1.673, 0.924, 101.8, 485.6, 0.94),
    ]
    for code, label, mform, sec_ph, sec_val, dens, lor, m_st, hv, sig, k_tot in sharief_table1:
        samples.append(
            _sample(
                sample_id=f"BST-2021-ShariefAMM-{code}", doi=doi,
                sample_label_in_paper=label, nominal_formula="Bi0.5Sb1.5Te3",
                bi_x=0.5, sb_2_minus_x=1.5, te_y=3.0,
                material_form=mform, matrix_phase="Bi0.5Sb1.5Te3",
                secondary_phase=sec_ph, secondary_phase_content=sec_val,
                secondary_phase_unit="wt%" if sec_ph else "",
                synthesis_method="Water atomization (<200 um) + Ball milling (800 rpm, 20 min)",
                consolidation_method="SPS",
                sintering_temp_k=673.15, sintering_pressure_mpa=50.0, sintering_time_min=10.0,
                relative_density_pct=dens,
                microstructure_notes="Zener pinning grain refinement with carbon nanofiber dispersion.",
                source_page="p. 2, p. 3", source_ref="Section 2; Table 1",
                remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
            )
        )
        meas.append(
            _meas(
                measurement_id=f"BST-2021-ShariefAMM-{code}-M01",
                sample_id=f"BST-2021-ShariefAMM-{code}", doi=doi,
                measurement_type="thermoelectric_transport", temperature_k=300.0,
                test_direction="isotropic_or_unspecified",
                electrical_conductivity_S_per_cm=sig,
                thermal_conductivity_total_W_per_mK=k_tot,
                effective_mass_m0=m_st, lorenz_number_1e8_W_Ohm_K2=lor,
                extraction_method="table_direct", source_page="p. 3, p. 4",
                source_figure_or_table="Table 1 (p. 3); Fig. 3a, 4a / Text p. 3-4",
                remarks=(
                    "Test direction not specified in paper; "
                    + ("Peak ZT=0.95 reported on p. 5 (exact peak T to be digitized from Fig. 4d); " if code == "S03" else "")
                    + "awaiting human sign-off."
                ),
            )
        )
        meas.append(
            _meas(
                measurement_id=f"BST-2021-ShariefAMM-{code}-M02",
                sample_id=f"BST-2021-ShariefAMM-{code}", doi=doi,
                measurement_type="mechanical", temperature_k=300.0,
                test_direction="isotropic_or_unspecified",
                vickers_hardness_hv=hv,
                extraction_method="table_direct", source_page="p. 3",
                source_figure_or_table="Table 1 (p. 3)",
                remarks="AI-extracted verbatim from Table 1; awaiting human sign-off.",
            )
        )

    # -------------------------------------------------------------------------
    # 10. Tan et al. (2024) Advanced Science, 10.1002/advs.202400870 [COMPOSITE]
    # -------------------------------------------------------------------------
    doi = "10.1002/advs.202400870"
    tan_rows = [
        ("S01", "Bi0.4Sb1.6Te3 (x=0%)",               "bulk",      "",         NAN, 35.80, 1.03, 0.73, 1.04, 0.88),
        ("S02", "Bi0.4Sb1.6Te3 + 0.5 mol% Sb2Si2Te6", "composite", "Sb2Si2Te6", 0.5, 42.07, NAN,  0.66, 1.30, NAN),
        ("S03", "Bi0.4Sb1.6Te3 + 1 mol% Sb2Si2Te6",   "composite", "Sb2Si2Te6", 1.0, 41.09, NAN,  0.59, 1.35, 1.21),
        ("S04", "Bi0.4Sb1.6Te3 + 4 mol% Sb2Si2Te6",   "composite", "Sb2Si2Te6", 4.0, 35.84, NAN,  NAN,  1.21, NAN),
    ]
    for code, label, mform, sec_ph, sec_val, pf300, ktot300, kl300, zt373, zt_avg in tan_rows:
        samples.append(
            _sample(
                sample_id=f"BST-2024-TanAdvSci-{code}", doi=doi,
                sample_label_in_paper=label, nominal_formula="Bi0.4Sb1.6Te3",
                bi_x=0.4, sb_2_minus_x=1.6, te_y=3.0,
                material_form=mform, matrix_phase="Bi0.4Sb1.6Te3",
                secondary_phase=sec_ph, secondary_phase_content=sec_val,
                secondary_phase_unit="mol%" if sec_ph else "",
                synthesis_method="Melting (1273 K 12 h) + Ice quench + Ball milling (SPEX 8000D, 1 h)",
                consolidation_method="PAS (Plasma Activated Sintering)",
                sintering_temp_k=753.0, sintering_pressure_mpa=60.0, sintering_time_min=5.0,
                grain_size_um=2.0, relative_density_pct=97.0,
                nanoprecipitate_desc="Semi-coherent (Sb,Bi)2Si2Te6 precipitates (~300 nm - 1 um) with interface dislocations" if sec_ph else "",
                source_page="p. 3, p. 8", source_ref="Section 2.1; Experimental Section",
                remarks="AI-extracted verbatim from PDF; relative density >97%; awaiting human sign-off.",
            )
        )
        meas.append(
            _meas(
                measurement_id=f"BST-2024-TanAdvSci-{code}-M01",
                sample_id=f"BST-2024-TanAdvSci-{code}", doi=doi,
                measurement_type="thermoelectric_transport", temperature_k=300.0,
                test_direction="perpendicular_to_press",
                power_factor_uW_per_cm_K2=pf300,
                thermal_conductivity_total_W_per_mK=ktot300,
                thermal_conductivity_lattice_W_per_mK=kl300,
                extraction_method="text_direct", source_page="p. 5, p. 6, p. 8",
                source_figure_or_table="Fig. 3c, Fig. 4a, 4c / Text p. 5-7",
                remarks="PF converted from uW/(m*K^2) (1 uW/mK^2 = 0.01 uW/cmK^2); all measurements perpendicular to pressing (p. 8); kappa-kappa_e recorded as kappa_L at 300 K; awaiting human sign-off.",
            )
        )
        meas.append(
            _meas(
                measurement_id=f"BST-2024-TanAdvSci-{code}-M02",
                sample_id=f"BST-2024-TanAdvSci-{code}", doi=doi,
                measurement_type="thermoelectric_transport", temperature_k=373.0,
                test_direction="perpendicular_to_press",
                zt_reported=zt373, zt_avg_reported=zt_avg,
                zt_avg_t_min_k=300.0 if not math.isnan(zt_avg) else NAN,
                zt_avg_t_max_k=473.0 if not math.isnan(zt_avg) else NAN,
                extraction_method="text_direct", source_page="p. 7",
                source_figure_or_table="Fig. 5a, 5b / Text p. 7",
                remarks="Single-leg device efficiency 5.4% at dT=164 K for x=1%; awaiting human sign-off.",
            )
        )

    # -------------------------------------------------------------------------
    # 11. Ma et al. (2026) Nano Research, 10.26599/nr.2026.94909109 [COMPOSITE]
    # -------------------------------------------------------------------------
    doi = "10.26599/nr.2026.94909109"
    samples.extend([
        _sample(
            sample_id="BST-2026-MaNanoRes-S01", doi=doi,
            sample_label_in_paper="Pristine BST (Bi0.4Sb1.6Te3)",
            nominal_formula="Bi0.4Sb1.6Te3", bi_x=0.4, sb_2_minus_x=1.6, te_y=3.0,
            material_form="bulk", matrix_phase="Bi0.4Sb1.6Te3",
            consolidation_method="SPS",
            source_page="p. 2, p. 8", source_ref="Introduction; Fig. 6",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        ),
        _sample(
            sample_id="BST-2026-MaNanoRes-S02", doi=doi,
            sample_label_in_paper="BST/0.8 wt.% 573 K PB",
            nominal_formula="Bi0.4Sb1.6Te3", bi_x=0.4, sb_2_minus_x=1.6, te_y=3.0,
            material_form="composite", matrix_phase="Bi0.4Sb1.6Te3",
            secondary_phase="Amorphous Prussian blue-derived framework (573 K pretreated)",
            secondary_phase_content=0.8, secondary_phase_unit="wt%",
            consolidation_method="SPS",
            nanoprecipitate_desc="Disordered amorphous Fe-C-N framework domains with mesoporosity and Fe2+/Fe3+=75:25.",
            source_page="p. 1, p. 2, p. 6", source_ref="Abstract; Fig. 2, Fig. 4",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        ),
    ])
    meas.extend([
        _meas(
            measurement_id="BST-2026-MaNanoRes-S01-M01", sample_id="BST-2026-MaNanoRes-S01", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="isotropic_or_unspecified",
            thermal_conductivity_lattice_W_per_mK=0.70, zt_avg_reported=1.01, zt_avg_t_min_k=300.0, zt_avg_t_max_k=500.0,
            extraction_method="text_direct", source_page="p. 8, p. 10", source_figure_or_table="Fig. 6g / Text p. 8, 10",
            remarks="Test direction not specified in main text (check ESM); awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2026-MaNanoRes-S02-M01", sample_id="BST-2026-MaNanoRes-S02", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=350.0, test_direction="isotropic_or_unspecified",
            zt_reported=1.56, zt_avg_reported=1.27, zt_avg_t_min_k=300.0, zt_avg_t_max_k=500.0,
            extraction_method="text_direct", source_page="p. 1, p. 10", source_figure_or_table="Fig. 6e / Text p. 1, 10",
            remarks="Peak ZT ~1.56 over 325-375 K (midpoint 350 K recorded); kappa_L at 300 K reduced to ~0.35-0.45 W/(m*K); 2-pair module eta=7.0% at dT=231 K; awaiting human sign-off.",
        ),
    ])

    # -------------------------------------------------------------------------
    # 12. Cheng et al. (2024) Science Advances, 10.1126/sciadv.adn9959 [THIN FILM]
    # -------------------------------------------------------------------------
    doi = "10.1126/sciadv.adn9959"
    cheng_films = [
        ("S01", "Bi0.5Sb1.5Te3 film (Tsub=533 K)", 533.0, 0.95e19, 112.0, NAN,  NAN),
        ("S02", "Bi0.5Sb1.5Te3 film (Tsub=578 K)", 578.0, 7.25e19, NAN,   51.0, 55.0),
        ("S03", "Bi0.5Sb1.5Te3 film (Tsub=613 K)", 613.0, 15.42e19, 86.0, NAN,  NAN),
    ]
    for code, label, t_sub, p_val, mu_val, pf300, pf323 in cheng_films:
        samples.append(
            _sample(
                sample_id=f"BST-2024-ChengSciAdv-{code}", doi=doi,
                sample_label_in_paper=label, nominal_formula="Bi0.5Sb1.5Te3",
                bi_x=0.5, sb_2_minus_x=1.5, te_y=3.0,
                material_form="thin_film", matrix_phase="Bi0.5Sb1.5Te3",
                synthesis_method=f"MBE (Tsub={t_sub:.0f} K)", consolidation_method="As-deposited epitaxial film",
                film_thickness_nm=100.0, substrate="Al2O3 (000l)",
                orientation_texture="single-crystalline (00l) epitaxial",
                microstructure_notes="ARPES-verified Gamma-M valence band convergence + Gamma-K band activation via Sb_Te antisite doping.",
                source_page="p. 5, p. 7", source_ref="Fig. 5; Materials and Methods",
                remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
            )
        )
        meas.append(
            _meas(
                measurement_id=f"BST-2024-ChengSciAdv-{code}-M01",
                sample_id=f"BST-2024-ChengSciAdv-{code}", doi=doi,
                measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="in_plane",
                power_factor_uW_per_cm_K2=pf300,
                carrier_concentration_cm_minus3=p_val, carrier_mobility_cm2_per_Vs=mu_val,
                extraction_method="text_direct", source_page="p. 5", source_figure_or_table="Fig. 5A, 5B, 5E / Text p. 5",
                remarks="PF converted from 5.10 mW/(m*K^2); thermal conductivity not measured (NaN); awaiting human sign-off.",
            )
        )
        if not math.isnan(pf323):
            meas.append(
                _meas(
                    measurement_id=f"BST-2024-ChengSciAdv-{code}-M02",
                    sample_id=f"BST-2024-ChengSciAdv-{code}", doi=doi,
                    measurement_type="thermoelectric_transport", temperature_k=323.0, test_direction="in_plane",
                    power_factor_uW_per_cm_K2=pf323,
                    extraction_method="text_direct", source_page="p. 5", source_figure_or_table="Fig. 5E / Text p. 5",
                    remarks="Record thin-film PF_max=5.50 mW/(m*K^2) at 323 K; awaiting human sign-off.",
                )
            )

    # -------------------------------------------------------------------------
    # 13. Tao et al. (2025) Nature Communications, 10.1038/s41467-024-55279-7 [THIN FILM]
    # -------------------------------------------------------------------------
    doi = "10.1038/s41467-024-55279-7"
    samples.append(
        _sample(
            sample_id="BST-2025-TaoNatComm-S01", doi=doi,
            sample_label_in_paper="4Cu-Bi-Sb-Te (R2R SMT thin film)",
            nominal_formula="Cu-Bi0.5Sb1.5Te3", bi_x=0.5, sb_2_minus_x=1.5, te_y=3.0,
            material_form="thin_film", matrix_phase="Bi-Sb-Te",
            dopant_elements="Cu",
            synthesis_method="Roll-to-roll sputtering + simultaneous Cu evaporation (RT, 25 m/min)",
            consolidation_method="As-deposited flexible film",
            film_thickness_nm=180.0, substrate="Flexible polymer web",
            microstructure_notes="Alternating sub-nm sputtered/evaporated layers; thickness 80-180 nm across series.",
            source_page="p. 2, p. 7", source_ref="Section 2.2; Fig. 3",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        )
    )
    meas.append(
        _meas(
            measurement_id="BST-2025-TaoNatComm-S01-M01", sample_id="BST-2025-TaoNatComm-S01", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="in_plane",
            power_factor_uW_per_cm_K2=10.5,
            extraction_method="text_direct", source_page="p. 7", source_figure_or_table="Fig. 3c / Text p. 7",
            remarks="PF converted from 10.5 +/- 0.5 x 10^-4 W/(m*K^2); p-type transition achieved at feed-rate 4Cu; kappa not measured (NaN); awaiting human sign-off.",
        )
    )

    # -------------------------------------------------------------------------
    # 14. Takizawa et al. (2025/2026) Coatings, 10.3390/coatings16010035 [THIN FILM + MECH + ANISOTROPY]
    # -------------------------------------------------------------------------
    doi = "10.3390/coatings16010035"
    samples.append(
        _sample(
            sample_id="BST-2025-TakizawaCoat-S01", doi=doi,
            sample_label_in_paper="Bi0.5Sb1.5Te3 PGS thin film",
            nominal_formula="Bi0.5Sb1.5Te3", bi_x=0.5, sb_2_minus_x=1.5, te_y=3.0,
            material_form="thin_film", matrix_phase="Bi0.5Sb1.5Te3",
            synthesis_method="RF pressure-gradient sputtering (Bi8Sb31Te61 target, 30 W, 120 min)",
            consolidation_method="As-deposited + Post-annealing",
            post_treatment="Annealing 573 K 1 h in 5% H2 / 95% Ar",
            film_thickness_nm=600.0, substrate="Polished Al2O3 (1 mm)",
            grain_size_um=0.0159, lotgering_factor_f=0.39,
            orientation_texture="weakly oriented nanocrystalline (F=0.39, Ra=3.1 nm)",
            microstructure_notes="EPMA 9.5 at% Bi, 32.3 at% Sb, 58.3 at% Te; Scherrer crystallite size 15.9 nm; phonon MFP 0.19 nm.",
            source_page="p. 4, p. 5, p. 6", source_ref="Table 1; Section 2; Fig. 3",
            remarks="AI-extracted verbatim from PDF; awaiting human sign-off.",
        )
    )
    meas.extend([
        _meas(
            measurement_id="BST-2025-TakizawaCoat-S01-M01", sample_id="BST-2025-TakizawaCoat-S01", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="in_plane",
            seebeck_uV_per_K=213.0, electrical_conductivity_S_per_cm=361.0,
            power_factor_uW_per_cm_K2=16.6, thermal_conductivity_total_W_per_mK=0.51,
            zt_reported=0.98,
            extraction_method="text_direct", source_page="p. 8, p. 9, p. 10",
            source_figure_or_table="Fig. 5a-e, Table 2 / Text p. 8-10",
            remarks="S_ave=213 uV/K (nearly isotropic), sigma_in=361 S/cm & PF_in=16.6 uW/(cm*K^2) measured in-plane; kappa_in=0.51 W/(m*K) derived from 3w cross-plane kappa via F-factor anisotropy model; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2025-TakizawaCoat-S01-M02", sample_id="BST-2025-TakizawaCoat-S01", doi=doi,
            measurement_type="thermoelectric_transport", temperature_k=300.0, test_direction="out_of_plane",
            thermal_conductivity_total_W_per_mK=0.36, zt_reported=0.69,
            extraction_method="text_direct", source_page="p. 2, p. 10",
            source_figure_or_table="Fig. 5d, 5e / Text p. 2, 10",
            remarks="Cross-plane kappa_tot=0.36 W/(m*K) directly measured by 3-omega method; ZT_cross=0.69; awaiting human sign-off.",
        ),
        _meas(
            measurement_id="BST-2025-TakizawaCoat-S01-M03", sample_id="BST-2025-TakizawaCoat-S01", doi=doi,
            measurement_type="mechanical", temperature_k=300.0, test_direction="out_of_plane",
            youngs_modulus_gpa=75.0,
            extraction_method="text_direct", source_page="p. 7",
            source_figure_or_table="Fig. 4a / Text p. 7",
            remarks="Nanoindentation CSM at 1/10 film thickness; shear modulus 30 GPa; awaiting human sign-off.",
        ),
    ])

    samples_df = pd.DataFrame(samples, columns=SAMPLE_COLUMNS)
    meas_df = pd.DataFrame(meas, columns=MEASUREMENT_COLUMNS)
    return samples_df, meas_df


def main() -> None:
    samples_df, meas_df = build_batch1_records()
    INTERIM_DATA_DIR.mkdir(parents=True, exist_ok=True)
    s_path = INTERIM_DATA_DIR / "batch1_samples_in_review.csv"
    m_path = INTERIM_DATA_DIR / "batch1_measurements_in_review.csv"
    samples_df.to_csv(s_path, index=False, na_rep="NaN")
    meas_df.to_csv(m_path, index=False, na_rep="NaN")
    print(f"Wrote {len(samples_df)} samples -> {s_path}")
    print(f"Wrote {len(meas_df)} measurements -> {m_path}")
    print("Samples by material_form:", samples_df["material_form"].value_counts().to_dict())
    print("Measurements by test_direction:", meas_df["test_direction"].value_counts().to_dict())


if __name__ == "__main__":
    main()
