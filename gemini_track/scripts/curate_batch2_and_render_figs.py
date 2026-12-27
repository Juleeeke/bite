#!/usr/bin/env python3
"""Curate Gemini Batch 2A+2B verbatim-verified benchmarks and render Figs. 1, 5, 10.

Strict provenance & zero-fabrication rules:
- Every value comes verbatim from inspected local PDFs in data/raw/pdfs/ or Batch 1 CSV snapshots.
- Missing values are strictly NaN (never imputed or estimated).
- Material forms ('bulk', 'composite') and orthogonal test directions are explicitly preserved.
- Anomalous / unspecified-direction points are transparently flagged (never hidden or mixed cleanly).
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DB_PATH = PROJECT_ROOT / "data" / "processed" / "bst_thermoelectric.db"
OUT_DIR = PROJECT_ROOT / "gemini_track" / "03_data_and_audit"
AUDIT_CSV = PROJECT_ROOT / "gemini_track" / "02_corpus_selection" / "fulltext_104_audit.csv"


def build_batch2_dataframe() -> pd.DataFrame:
    """All rows verified verbatim against local PDFs (status: in_review pending human sign-off)."""
    rows = [
        # --- Batch 2A Classics & Industrial Baselines ---
        {
            "paper_id": 24, "year": 2008, "doi": "10.1126/science.1156446",
            "short_label": "Poudel 2008 (BM-HP NC)", "material_form": "bulk",
            "process_route": "BM-HP", "test_direction": "isotropic_or_unspecified",
            "zt_max": 1.40, "t_peak_k": 373.15, "zt_avg": np.nan, "zt_avg_range": "",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": 86.0, "module_eta_pct": np.nan,
            "source_page": "p. 1, p. 2", "metrology_flag": "classic_anchor_direction_unspecified",
            "note": "ZT=1.2 at RT, peak 1.4 at 100 C, 0.8 at 250 C; cooling dT=86/106/119 C at Th=50/100/150 C",
        },
        {
            "paper_id": 14, "year": 2015, "doi": "10.1126/science.aaa4166",
            "short_label": "Kim 2015 (Te-MS Disloc.)", "material_form": "bulk",
            "process_route": "MS-SPS (Liquid Te)", "test_direction": "isotropic_or_unspecified",
            "zt_max": 1.86, "t_peak_k": 320.0, "zt_avg": np.nan, "zt_avg_range": "",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": 81.0, "module_eta_pct": np.nan,
            "source_page": "p. 3, p. 5", "metrology_flag": "classic_anchor_anisotropy_debated",
            "note": "Mean zT=1.86+/-0.15 at 320 K (max 2.01), k_lat=0.33 W/mK; single-stage Peltier dTmax=81 K (Th=300 K)",
        },
        {
            "paper_id": 11, "year": 2017, "doi": "10.1039/c7ee02677c",
            "short_label": "Zheng 2017 (ZM Control)", "material_form": "bulk",
            "process_route": "Zone Melting (ZM)", "test_direction": "parallel_to_growth",
            "zt_max": 1.00, "t_peak_k": 323.0, "zt_avg": 0.59, "zt_avg_range": "298-523 K",
            "compressive_mpa": 14.0, "bending_mpa": 10.0, "vickers_gpa": 0.45,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 1, p. 12", "metrology_flag": "commercial_zm_control",
            "note": "Commercial ZM ingot baseline: ZTavg=0.59 (298-523 K), compressive=14 MPa, bending=10 MPa, Hv=0.45 GPa",
        },
        {
            "paper_id": 11, "year": 2017, "doi": "10.1039/c7ee02677c",
            "short_label": "Zheng 2017 (TIFS-PAS)", "material_form": "bulk",
            "process_route": "TIFS-PAS", "test_direction": "perpendicular_to_press",
            "zt_max": 1.20, "t_peak_k": 373.0, "zt_avg": 0.86, "zt_avg_range": "298-523 K",
            "compressive_mpa": 80.0, "bending_mpa": 64.0, "vickers_gpa": 0.53,
            "cooling_dt_max_k": np.nan, "module_eta_pct": 5.2,
            "source_page": "p. 1, p. 12", "metrology_flag": "verified_paired_control",
            "note": "TIFS-PAS Bi0.5Sb1.5Te3: ZTmax=1.2 (373 K), ZTavg=0.86, sigma_c=80 MPa, sigma_b=64 MPa, Hv=0.53 GPa, eta=5.2% (dT=250 K)",
        },
        {
            "paper_id": 9, "year": 2018, "doi": "10.1039/c8ta08238c",
            "short_label": "Pakdel 2018 (4wt% Sb2O3)", "material_form": "composite",
            "process_route": "BM-SPS", "test_direction": "isotropic_or_unspecified",
            "zt_max": 1.51, "t_peak_k": 350.0, "zt_avg": np.nan, "zt_avg_range": "",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 7, p. 8", "metrology_flag": "paired_control_24mo_stability",
            "note": "4 wt% Sb2O3/BST peak ZT=1.51 at 350 K (vs pure BST 1.2 at 325 K); 24-month air stability within 6.6%",
        },
        {
            "paper_id": 7, "year": 2018, "doi": "10.1039/c8ee00290h",
            "short_label": "Deng 2018 (ZnTe Comp.)", "material_form": "composite",
            "process_route": "Melt-SPS", "test_direction": "perpendicular_to_press",
            "zt_max": 1.40, "t_peak_k": 373.0, "zt_avg": 1.20, "zt_avg_range": "300-500 K",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 6, p. 21-22", "metrology_flag": "direction_explicit_paired",
            "note": "Batch 1 verified: Bi0.46Sb1.54Te3 + ZnTe, ZTmax=1.40 (373 K), ZTavg=1.20 (300-500 K) perp to press",
        },
        {
            "paper_id": 4, "year": 2019, "doi": "10.1039/c9ee02044f",
            "short_label": "Qiu 2019 (ZM Control)", "material_form": "bulk",
            "process_route": "Zone Melting (ZM)", "test_direction": "parallel_to_growth",
            "zt_max": 1.00, "t_peak_k": 325.0, "zt_avg": np.nan, "zt_avg_range": "",
            "compressive_mpa": 37.0, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 1, p. 8", "metrology_flag": "commercial_zm_control",
            "note": "ZM control compressive strength: 37 MPa parallel / 17 MPa perpendicular",
        },
        {
            "paper_id": 4, "year": 2019, "doi": "10.1039/c9ee02044f",
            "short_label": "Qiu 2019 (SLM 3D Print)", "material_form": "bulk",
            "process_route": "SLM 3D Printing", "test_direction": "parallel_to_growth",
            "zt_max": 1.10, "t_peak_k": 325.0, "zt_avg": np.nan, "zt_avg_range": "",
            "compressive_mpa": 91.0, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": 62.0, "module_eta_pct": np.nan,
            "source_page": "p. 1, p. 6, p. 8", "metrology_flag": "direction_explicit_paired",
            "note": "Annealed SLM Bi0.4Sb1.6Te3 || BD: ZTmax=1.1, F=0.87, sigma_c=91 MPa (||) / 50 MPa (perp), dTmax=62 C",
        },
        {
            "paper_id": 1, "year": 2020, "doi": "10.1039/c9ee03446c",
            "short_label": "Li 2020 (0.15wt% Fe3O4)", "material_form": "composite",
            "process_route": "SPS", "test_direction": "perpendicular_to_press",
            "zt_max": 1.50, "t_peak_k": 340.0, "zt_avg": np.nan, "zt_avg_range": "",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": 5.4, "module_eta_pct": np.nan,
            "source_page": "p. 1, p. 8", "metrology_flag": "direction_explicit_paired",
            "note": "0.15 wt% Fe3O4/Bi0.5Sb1.5Te3 peak ZT=1.5 at 340 K (+32% vs matrix; out-of-plane ZT=1.2 at 350 K); single-leg cooling dT=5.4 K",
        },
        # --- Batch 2B 2021-2026 Core (Mechanics Pareto, Bipolar ZT_avg, Anisotropy, New Manufacturing) ---
        {
            "paper_id": 278, "year": 2021, "doi": "10.1021/acsaem.1c00388",
            "short_label": "BST-0.3wt% AgBiSe2 (2021)", "material_form": "bulk",
            "process_route": "HP", "test_direction": "perpendicular_to_press",
            "zt_max": 1.10, "t_peak_k": 375.0, "zt_avg": 0.94, "zt_avg_range": "300-500 K",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": 0.75,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 2, p. 4, p. 5", "metrology_flag": "verified_paired_control",
            "note": "Bi0.48Sb1.52Te3-0.3 wt% AgBiSe2: ZTmax=1.1 (375 K), ZTavg=0.94 (300-500 K, +57% vs pristine), Hv=0.75 GPa (vs HP 0.55 / ZM 0.50 GPa)",
        },
        {
            "paper_id": 248, "year": 2022, "doi": "10.1021/acsami.1c23736",
            "short_label": "WA-SPS BST-Cu0.05 (2022)", "material_form": "bulk",
            "process_route": "WA-SPS (50 mm Large)", "test_direction": "parallel_to_press",
            "zt_max": 1.31, "t_peak_k": 425.0, "zt_avg": 1.24, "zt_avg_range": "300-500 K",
            "compressive_mpa": 102.0, "bending_mpa": 45.0, "vickers_gpa": 0.598,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 1, p. 2, p. 8, p. 9", "metrology_flag": "all_4_pillars_complete",
            "note": "Large 50 mm WA-SPS BSTCu0.05 || press: ZTmax=1.31 (425 K), ZTavg=1.24 (300-500 K), sigma_c=102 MPa, sigma_b=45 MPa, Hv=61 Hv (0.598 GPa)",
        },
        {
            "paper_id": 245, "year": 2022, "doi": "10.1002/advs.202200432",
            "short_label": "Qin 2022 (Nanotwin Te2.97)", "material_form": "bulk",
            "process_route": "SPS + Hot Deform.", "test_direction": "perpendicular_to_press",
            "zt_max": 1.20, "t_peak_k": 373.0, "zt_avg": 1.07, "zt_avg_range": "303-523 K",
            "compressive_mpa": 250.0, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 1, p. 2, p. 7", "metrology_flag": "pareto_mechanics_record",
            "note": "Nanotwinned Bi0.4Sb1.6Te2.97: sigma_c>250 MPa (234-263 MPa vs stoichiometric 189 MPa), ZTavg=1.07 (30-250 C vs 0.86)",
        },
        {
            "paper_id": 245, "year": 2022, "doi": "10.1002/advs.202200432",
            "short_label": "Qin 2022 (Stoich. Control)", "material_form": "bulk",
            "process_route": "SPS + Hot Deform.", "test_direction": "perpendicular_to_press",
            "zt_max": 1.05, "t_peak_k": 348.0, "zt_avg": 0.86, "zt_avg_range": "303-523 K",
            "compressive_mpa": 189.0, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 2, p. 7", "metrology_flag": "verified_paired_control",
            "note": "Stoichiometric Bi0.4Sb1.6Te3 control: sigma_c=189 MPa (160-195 MPa), ZTavg=0.86 (30-250 C)",
        },
        {
            "paper_id": 261, "year": 2022, "doi": "10.1007/s10853-022-07698-4",
            "short_label": "Gas-Atom. HP (2022, perp)", "material_form": "bulk",
            "process_route": "Gas Atom. + HP (200 g)", "test_direction": "perpendicular_to_press",
            "zt_max": 1.20, "t_peak_k": 350.0, "zt_avg": np.nan, "zt_avg_range": "",
            "compressive_mpa": 106.0, "bending_mpa": np.nan, "vickers_gpa": 0.576,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 1, p. 8, p. 9", "metrology_flag": "all_4_pillars_complete",
            "note": "Large 200 g HP bulk: ZTmax=1.20 at 350 K (perp, >20% higher than parallel); parallel sigma_c=105-106 MPa, Hv=58.75 Hv (0.576 GPa)",
        },
        {
            "paper_id": 202, "year": 2024, "doi": "10.1021/acsnano.4c03926",
            "short_label": "Jin 2024 (0.5% CsPbI3)", "material_form": "composite",
            "process_route": "SPS", "test_direction": "parallel_to_press",
            "zt_max": 1.50, "t_peak_k": 400.0, "zt_avg": 1.40, "zt_avg_range": "298-523 K",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": 64.0, "module_eta_pct": 7.3,
            "source_page": "p. 1, p. 3, p. 5", "metrology_flag": "direction_explicit_paired",
            "note": "0.5 mol% CsPbI3/Bi0.4Sb1.6Te3 || press: ZTmax=1.5 (350-450 K), ZTavg=1.40 (298-523 K), dTmax=64 K (Th=298 K) / 81 K (Th=347 K), eta=7.3% (dT=225 K)",
        },
        {
            "paper_id": 214, "year": 2024, "doi": "10.1021/acs.nanolett.4c01304",
            "short_label": "POM Cluster 0.1% (2024)", "material_form": "composite",
            "process_route": "SPS", "test_direction": "parallel_to_press",
            "zt_max": 1.46, "t_peak_k": 348.0, "zt_avg": 1.28, "zt_avg_range": "298-473 K",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": 6.0,
            "source_page": "p. 1, p. 2, p. 4, p. 7", "metrology_flag": "direction_explicit_paired",
            "note": "0.1 mol% sub-1 nm POM/Bi0.4Sb1.6Te3 || press: ZTmax=1.46 (348 K, +45% vs 1.01), ZTavg=1.28 (298-473 K), eta=6.0% (dT=222 K)",
        },
        {
            "paper_id": 211, "year": 2024, "doi": "10.1021/acsami.4c12307",
            "short_label": "Qu 2024 (0.15% AgSbTe2)", "material_form": "bulk",
            "process_route": "BM-SPS", "test_direction": "perpendicular_to_press",
            "zt_max": 1.35, "t_peak_k": 393.0, "zt_avg": 1.25, "zt_avg_range": "303-483 K",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 1, p. 2, p. 3", "metrology_flag": "direction_explicit_paired",
            "note": "Bi0.4Sb1.6Te3-0.15 wt% AgSbTe2 perp to press: ZTmax=1.35 (393 K, +20.5%), ZTavg=1.25 (303-483 K, +27.6%)",
        },
        {
            "paper_id": 205, "year": 2024, "doi": "10.1002/advs.202400870",
            "short_label": "Tan 2024 (1% Sb2Si2Te6)", "material_form": "composite",
            "process_route": "SPS", "test_direction": "perpendicular_to_press",
            "zt_max": 1.35, "t_peak_k": 373.0, "zt_avg": 1.21, "zt_avg_range": "300-473 K",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 1, p. 7", "metrology_flag": "direction_explicit_paired",
            "note": "Batch 1 verified: Bi0.4Sb1.6Te3 + 1% Sb2Si2Te6 perp to press: ZTmax=1.35 (vs 1.04), ZTavg=1.21 (vs 0.88)",
        },
        {
            "paper_id": 218, "year": 2024, "doi": "10.1021/acsami.3c17859",
            "short_label": "BST/PEEK Polymer (2024)", "material_form": "composite",
            "process_route": "SPS (API Layer)", "test_direction": "isotropic_or_unspecified",
            "zt_max": 1.20, "t_peak_k": 350.0, "zt_avg": 1.03, "zt_avg_range": "300-523 K",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 1, p. 5", "metrology_flag": "paired_control_direction_unspecified",
            "note": "Amorphous PEEK polymer interface on commercial BST: ZTmax=1.20 (350 K), ZTavg=1.03 (300-523 K), ~20% Hv boost",
        },
        {
            "paper_id": 159, "year": 2025, "doi": "10.1038/s41467-025-62611-2",
            "short_label": "Zhou 2025 (Super-Gravity)", "material_form": "bulk",
            "process_route": "Super-Gravity", "test_direction": "parallel_to_growth",
            "zt_max": 1.91, "t_peak_k": 375.0, "zt_avg": 1.63, "zt_avg_range": "300-500 K",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 2, p. 3, p. 7", "metrology_flag": "direction_explicit_paired",
            "note": "Batch 1 verified: Super-gravity processed BST || growth: ZTmax=1.91 (375 K), ZTavg=1.63-1.66 (300-500 K), 127-pair module 5.5 W",
        },
        {
            "paper_id": 168, "year": 2025, "doi": "10.1021/acsami.5c01688",
            "short_label": "Ind. ZM +3wt% Te (2025)", "material_form": "bulk",
            "process_route": "Industrial ZM", "test_direction": "parallel_to_growth",
            "zt_max": 1.11, "t_peak_k": 343.0, "zt_avg": np.nan, "zt_avg_range": "",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 3, p. 5 (Table 1)", "metrology_flag": "industrial_stability_anchor",
            "note": "Industrial ZM Bi0.48Sb1.52Te3 + 3 wt% Te: ZTmax 0.94->1.11 at 343 K (drops 8% after 1000 h at 250 C); p=2.8e19, mu=230.6",
        },
        {
            "paper_id": 176, "year": 2025, "doi": "10.1007/s40243-024-00293-4",
            "short_label": "Bhatt 2025 (Flagged Anom.)", "material_form": "bulk",
            "process_route": "HP (Excess Te)", "test_direction": "isotropic_or_unspecified",
            "zt_max": 2.20, "t_peak_k": 373.0, "zt_avg": 1.35, "zt_avg_range": "303-573 K",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 4, p. 7-9", "metrology_flag": "PHYSICS_AUDIT_FAIL_FLAGGED",
            "note": "Batch 1 physics audit FAILED self-consistency (PF/ZT mismatch + unspecified direction); retained ONLY as metrology warning case!",
        },
        {
            "paper_id": 134, "year": 2026, "doi": "10.26599/nr.2026.94909109",
            "short_label": "Ma 2026 (Amorph. PB)", "material_form": "composite",
            "process_route": "SPS", "test_direction": "isotropic_or_unspecified",
            "zt_max": 1.56, "t_peak_k": 350.0, "zt_avg": 1.27, "zt_avg_range": "300-500 K",
            "compressive_mpa": np.nan, "bending_mpa": np.nan, "vickers_gpa": np.nan,
            "cooling_dt_max_k": np.nan, "module_eta_pct": np.nan,
            "source_page": "p. 1, p. 10", "metrology_flag": "direction_unspecified_warning",
            "note": "Batch 1 verified: Prussian-blue-derived amorphous framework/Bi0.4Sb1.6Te3, ZTmax=1.56 (350 K), ZTavg=1.27 (300-500 K), direction unspecified",
        },
    ]
    df = pd.DataFrame(rows)
    df["zt_retention_ratio"] = (df["zt_avg"] / df["zt_max"]).round(3)
    df["verification_status"] = "in_review"
    return df


def setup_mpl():
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.edgecolor": "#333333",
            "axes.linewidth": 0.9,
            "xtick.direction": "out",
            "ytick.direction": "out",
            "savefig.facecolor": "white",
        }
    )


def render_fig1_corpus_landscape() -> Path:
    setup_mpl()
    with sqlite3.connect(DB_PATH) as conn:
        df_p = pd.read_sql_query("SELECT pub_year, era_category, material_form_primary, pdf_path FROM papers", conn)
    df_audit = pd.read_csv(AUDIT_CSV)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.0), gridspec_kw={"width_ratios": [1.35, 1.0]})

    # Panel A: Annual publication distribution (2008-2026) stacked by form (300-paper DB)
    sub = df_p[df_p["pub_year"].between(2008, 2026)].copy()
    form_map = {
        "bulk": "Bulk",
        "composite": "Composite",
        "thin_film": "Thin Film",
        "device_or_flexible": "Flexible / Device",
        "review": "Review / Other",
        "unclassified": "Review / Other",
    }
    sub["form_grp"] = sub["material_form_primary"].map(form_map).fillna("Review / Other")
    piv = sub.pivot_table(index="pub_year", columns="form_grp", values="era_category", aggfunc="count", fill_value=0)
    years = list(range(2008, 2027))
    piv = piv.reindex(years, fill_value=0)
    order = ["Bulk", "Composite", "Thin Film", "Flexible / Device", "Review / Other"]
    colors = ["#1F618D", "#D35400", "#1E8449", "#7D3C98", "#95A5A6"]
    bottom = np.zeros(len(years))
    for col, c in zip(order, colors):
        if col in piv.columns:
            vals = piv[col].values
            ax1.bar(years, vals, bottom=bottom, label=col, color=c, width=0.72, alpha=0.92)
            bottom += vals

    ax1.axvline(2020.5, color="#C0392B", linestyle="--", linewidth=1.2, alpha=0.8)
    ax1.text(2020.8, bottom.max() * 0.93, "2021–2026\nCore Window", color="#C0392B", fontsize=8.8, fontweight="bold", va="top")
    ax1.set_xticks(range(2008, 2027, 2))
    ax1.set_xlabel("Publication Year", fontsize=10, fontweight="bold")
    ax1.set_ylabel("Curated Papers in Master DB (n = 300)", fontsize=10, fontweight="bold")
    ax1.set_title("(a) Annual Evolution & Form Stratification (2008–2026)", fontsize=11, fontweight="bold", loc="left", pad=10)
    ax1.legend(frameon=False, fontsize=8.5, loc="upper left")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel B: 104 Local Full-Text PDFs Tier Breakdown
    tier_labels = [
        ("Tier 1B: 2021–2026 Core", (df_audit["gemini_tier"] == "Tier1_Recent_Core").sum(), "#1B4F72"),
        ("Tier 1A: Classics (≤2020)", (df_audit["gemini_tier"] == "Tier1_Classic_Anchor").sum(), "#2E86C1"),
        ("Tier 1C: Metrology / Theory / Barrier", df_audit["gemini_tier"].isin(["Tier1_Metrology", "Tier1_Theory", "Tier1_Device_Interface"]).sum(), "#148F77"),
        ("Tier 2: Supporting & Device Demo", df_audit["gemini_tier"].isin(["Tier2_Supporting", "Tier2_Device_Integration"]).sum(), "#D68910"),
        ("Competing Reviews (Benchmark)", (df_audit["gemini_tier"] == "Reference_Review").sum(), "#7D3C98"),
        ("Excluded / Marginal (Isolated)", df_audit["gemini_tier"].isin(["Exclude", "Tier3_Marginal"]).sum(), "#7F8C8D"),
    ]
    tl = [x[0] for x in tier_labels][::-1]
    tv = [int(x[1]) for x in tier_labels][::-1]
    tc = [x[2] for x in tier_labels][::-1]
    y = np.arange(len(tl))
    bars = ax2.barh(y, tv, color=tc, height=0.62, alpha=0.92)
    ax2.set_yticks(y)
    ax2.set_yticklabels(tl, fontsize=9)
    ax2.set_xlim(0, max(tv) + 10)
    ax2.set_xlabel(f"Verified Local Full-Text PDFs in DB (Total n = {len(df_audit)})", fontsize=10, fontweight="bold")
    ax2.set_title("(b) Gemini Track Full-Text PRISMA Tiering", fontsize=11, fontweight="bold", loc="left", pad=10)
    ax2.grid(axis="x", linestyle="--", alpha=0.35)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    for bar, v in zip(bars, tv):
        ax2.text(v + 0.9, bar.get_y() + bar.get_height() / 2, f"{v}", va="center", ha="left", fontsize=9.5, fontweight="bold", color="#222222")

    plt.tight_layout(pad=1.5)
    out = OUT_DIR / "fig1_corpus_landscape.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out


def render_fig5_zt_avg_vs_max(df: pd.DataFrame) -> Path:
    setup_mpl()
    sub = df[df["zt_avg"].notna() & df["zt_max"].notna()].copy()

    fig, ax = plt.subplots(figsize=(9.6, 6.4))
    xs = np.linspace(0.90, 2.32, 200)
    for ratio, ls, lbl, lx in [
        (0.95, ":", "95% retention", 1.64),
        (0.85, "--", "85% retention", 1.98),
        (0.65, "-.", "65% (bipolar penalty)", 2.26),
    ]:
        ys = ratio * xs
        mask = ys <= 1.79
        ax.plot(xs[mask], ys[mask], linestyle=ls, color="#99A3A4", linewidth=1.1, zorder=1)
        ax.text(lx, ratio * lx + 0.015, lbl, fontsize=8.2, color="#616A6B", ha="right", va="bottom", rotation=26)

    dir_marker = {
        "perpendicular_to_press": "o",
        "parallel_to_press": "s",
        "parallel_to_growth": "^",
        "isotropic_or_unspecified": "D",
    }
    form_color = {"bulk": "#1F618D", "composite": "#D35400"}

    for _, r in sub.iterrows():
        m = dir_marker.get(r["test_direction"], "o")
        c = form_color.get(r["material_form"], "#555555")
        is_flagged = r["metrology_flag"] == "PHYSICS_AUDIT_FAIL_FLAGGED"
        is_unspec = r["test_direction"] == "isotropic_or_unspecified"

        if is_flagged:
            ax.scatter(r["zt_max"], r["zt_avg"], s=140, facecolors="none", edgecolors="#C0392B", linewidths=2.2, marker="X", zorder=5)
        elif is_unspec:
            ax.scatter(r["zt_max"], r["zt_avg"], s=95, facecolors="none", edgecolors=c, linewidths=1.8, marker=m, zorder=4)
        else:
            ax.scatter(r["zt_max"], r["zt_avg"], s=95, color=c, edgecolors="white", linewidths=0.8, marker=m, zorder=4, alpha=0.92)

    # Carefully placed non-overlapping absolute (x, y) callout positions
    ann_pos = {
        "Zheng 2017 (ZM Control)":     (1.06, 0.56),
        "Qin 2022 (Stoich. Control)":  (0.95, 0.74),
        "Zheng 2017 (TIFS-PAS)":       (1.27, 0.82),
        "BST-0.3wt% AgBiSe2 (2021)":   (0.94, 0.99),
        "BST/PEEK Polymer (2024)":     (1.28, 0.96),
        "Qin 2022 (Nanotwin Te2.97)":  (0.94, 1.13),
        "WA-SPS BST-Cu0.05 (2022)":    (1.01, 1.29),
        "Qu 2024 (0.15% AgSbTe2)":     (1.42, 1.46),
        "Tan 2024 (1% Sb2Si2Te6)":     (1.37, 1.07),
        "Deng 2018 (ZnTe Comp.)":      (1.48, 1.13),
        "POM Cluster 0.1% (2024)":     (1.54, 1.38),
        "Jin 2024 (0.5% CsPbI3)":      (1.44, 1.56),
        "Ma 2026 (Amorph. PB)":        (1.66, 1.24),
        "Zhou 2025 (Super-Gravity)":   (1.94, 1.67),
        "Bhatt 2025 (Flagged Anom.)":  (1.88, 1.26),
    }
    for _, r in sub.iterrows():
        lbl = r["short_label"]
        tx, ty = ann_pos.get(lbl, (r["zt_max"] + 0.04, r["zt_avg"] + 0.04))
        color_txt = "#C0392B" if r["metrology_flag"] == "PHYSICS_AUDIT_FAIL_FLAGGED" else "#222222"
        weight = "bold" if r["metrology_flag"] in ("PHYSICS_AUDIT_FAIL_FLAGGED", "commercial_zm_control") else "normal"
        ax.annotate(
            lbl,
            xy=(r["zt_max"], r["zt_avg"]),
            xytext=(tx, ty),
            textcoords="data",
            fontsize=8.0,
            color=color_txt,
            fontweight=weight,
            arrowprops=dict(arrowstyle="-", color="#ABB2B9", lw=0.8, shrinkA=1, shrinkB=4),
        )

    handles = [
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#1F618D", markersize=8, label="Bulk (filled = direction stated)"),
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#D35400", markersize=8, label="Composite (filled = direction stated)"),
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#555555", markersize=7, label="⊥ Press (circle)"),
        plt.Line2D([0], [0], marker="s", color="w", markerfacecolor="#555555", markersize=7, label="∥ Press (square)"),
        plt.Line2D([0], [0], marker="^", color="w", markerfacecolor="#555555", markersize=7, label="∥ Growth (triangle)"),
        plt.Line2D([0], [0], marker="D", color="w", markerfacecolor="none", markeredgecolor="#555555", markeredgewidth=1.5, markersize=7, label="Direction Unspecified (hollow)"),
        plt.Line2D([0], [0], marker="X", color="w", markerfacecolor="none", markeredgecolor="#C0392B", markeredgewidth=1.8, markersize=8, label="Physics Audit Flagged Anomaly"),
    ]
    ax.legend(handles=handles, frameon=True, facecolor="white", edgecolor="#D5D8DC", fontsize=7.8, loc="upper left")
    ax.set_xlim(0.90, 2.32)
    ax.set_ylim(0.50, 1.80)
    ax.set_xlabel("Peak Figure of Merit, $ZT_{\\max}$", fontsize=10.5, fontweight="bold")
    ax.set_ylabel("Temperature-Averaged $ZT_{\\mathrm{avg}}$ (300–500 / 523 K)", fontsize=10.5, fontweight="bold")
    ax.set_title("$ZT_{\\mathrm{avg}}$ vs. $ZT_{\\max}$ Bipolar Retention & Metrology Audit", fontsize=11.5, fontweight="bold", loc="left", pad=10)
    ax.grid(linestyle="--", alpha=0.35)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    out = OUT_DIR / "fig5_zt_avg_vs_zt_max_bipolar.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out


def render_fig10_pareto(df: pd.DataFrame) -> Path:
    setup_mpl()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.4))

    # Panel A: ZT_max vs Compressive Strength (MPa)
    sc = df[df["compressive_mpa"].notna() & df["zt_max"].notna()][["short_label", "compressive_mpa", "zt_max"]].copy()
    # Append verbatim Yun Zheng et al., J. Electron. Mater. 2014 (Table I Weibull characteristic strengths, id=90)
    extra_sc = pd.DataFrame([
        {"short_label": "Zheng 2014 (⊥ZM Weibull)", "compressive_mpa": 12.7, "zt_max": 0.75},
        {"short_label": "Zheng 2014 (∥ZM 200°C)",   "compressive_mpa": 31.3, "zt_max": 1.00},
    ])
    sc = pd.concat([sc, extra_sc], ignore_index=True)

    # Add commercial ZM brittle zone shading
    ax1.axvspan(0, 45, color="#FADBD8", alpha=0.38, zorder=0)
    ax1.text(22.5, 1.39, "Brittle ZM\nZone\n(<45 MPa)", color="#922B21", fontsize=8.3, fontweight="bold", ha="center", va="top")

    # Compute Pareto frontier (maximize both compressive_mpa and zt_max)
    pts = sc[["compressive_mpa", "zt_max"]].values
    pareto_idx = []
    for i, (x, y) in enumerate(pts):
        dominated = any((ox >= x and oy >= y and (ox > x or oy > y)) for j, (ox, oy) in enumerate(pts) if j != i)
        if not dominated:
            pareto_idx.append(i)
    pareto_df = sc.iloc[pareto_idx].sort_values("compressive_mpa")
    ax1.plot(pareto_df["compressive_mpa"], pareto_df["zt_max"], color="#C0392B", linestyle="--", linewidth=1.8, zorder=2, label="Observed Pareto Frontier")

    for _, r in sc.iterrows():
        is_zm = ("ZM" in r["short_label"])
        c = "#7F8C8D" if is_zm else "#1F618D"
        m = "s" if is_zm else "o"
        ax1.scatter(r["compressive_mpa"], r["zt_max"], s=100, color=c, edgecolors="white", linewidths=0.9, marker=m, zorder=4)

    ann_a = {
        "Zheng 2014 (⊥ZM Weibull)": (8, -2),
        "Zheng 2017 (ZM Control)": (6, -15),
        "Zheng 2014 (∥ZM 200°C)": (6, 12),
        "Qiu 2019 (ZM Control)": (10, -2),
        "Zheng 2017 (TIFS-PAS)": (-72, 10),
        "Qiu 2019 (SLM 3D Print)": (8, -14),
        "WA-SPS BST-Cu0.05 (2022)": (8, 4),
        "Gas-Atom. HP (2022, perp)": (8, -2),
        "Qin 2022 (Stoich. Control)": (-55, -18),
        "Qin 2022 (Nanotwin Te2.97)": (-115, -24),
    }
    for _, r in sc.iterrows():
        dx, dy = ann_a.get(r["short_label"], (6, 6))
        ax1.annotate(
            r["short_label"],
            xy=(r["compressive_mpa"], r["zt_max"]),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=7.7,
            color="#222222",
            arrowprops=dict(arrowstyle="-", color="#BDC3C7", lw=0.7),
        )

    ax1.set_xlim(0, 275)
    ax1.set_ylim(0.70, 1.43)
    ax1.set_xlabel("Compressive Strength, $\\sigma_c$ (MPa)", fontsize=10, fontweight="bold")
    ax1.set_ylabel("Peak Figure of Merit, $ZT_{\\max}$", fontsize=10, fontweight="bold")
    ax1.set_title("(a) Thermoelectric–Compressive Strength Pareto Frontier ($n=10$)", fontsize=10.6, fontweight="bold", loc="left", pad=10)
    ax1.legend(frameon=False, fontsize=8.5, loc="lower right")
    ax1.grid(linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel B: ZT_max vs Vickers Hardness (GPa)
    hv = df[df["vickers_gpa"].notna() & df["zt_max"].notna()][["short_label", "vickers_gpa", "zt_max"]].copy()
    # Append verbatim Madavali 2021 (id=282: 53.92 HV = 0.529 GPa, ZT=1.26) & Sharief 2021 (id=291: 94.88 HV = 0.930 GPa, ZT=0.95)
    extra_hv = pd.DataFrame([
        {"short_label": "Madavali 2021 (Gas-Atom SPS)", "vickers_gpa": 0.529, "zt_max": 1.257},
        {"short_label": "Sharief 2021 (Direct MA)",     "vickers_gpa": 0.930, "zt_max": 0.950},
    ])
    hv = pd.concat([hv, extra_hv], ignore_index=True)

    ax2.axvspan(0.38, 0.51, color="#FADBD8", alpha=0.38, zorder=0)
    ax2.text(0.445, 1.39, "ZM Soft\nBaseline", color="#922B21", fontsize=8.3, fontweight="bold", ha="center", va="top")

    pts_h = hv[["vickers_gpa", "zt_max"]].values
    p_idx_h = []
    for i, (x, y) in enumerate(pts_h):
        dominated = any((ox >= x and oy >= y and (ox > x or oy > y)) for j, (ox, oy) in enumerate(pts_h) if j != i)
        if not dominated:
            p_idx_h.append(i)
    p_hv = hv.iloc[p_idx_h].sort_values("vickers_gpa")
    ax2.plot(p_hv["vickers_gpa"], p_hv["zt_max"], color="#C0392B", linestyle="--", linewidth=1.8, zorder=2, label="Observed Pareto Frontier")

    for _, r in hv.iterrows():
        c = "#7F8C8D" if "ZM Control" in r["short_label"] else "#1E8449"
        m = "s" if "ZM Control" in r["short_label"] else "D"
        ax2.scatter(r["vickers_gpa"], r["zt_max"], s=100, color=c, edgecolors="white", linewidths=0.9, marker=m, zorder=4)

    ann_b = {
        "Zheng 2017 (ZM Control)": (8, -12),
        "Zheng 2017 (TIFS-PAS)": (-22, -20),
        "Madavali 2021 (Gas-Atom SPS)": (-28, 13),
        "Gas-Atom. HP (2022, perp)": (10, -10),
        "WA-SPS BST-Cu0.05 (2022)": (10, 6),
        "BST-0.3wt% AgBiSe2 (2021)": (-120, -18),
        "Sharief 2021 (Direct MA)": (-115, 14),
    }
    for _, r in hv.iterrows():
        dx, dy = ann_b.get(r["short_label"], (8, 6))
        ax2.annotate(
            r["short_label"],
            xy=(r["vickers_gpa"], r["zt_max"]),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=7.7,
            color="#222222",
            arrowprops=dict(arrowstyle="-", color="#BDC3C7", lw=0.7),
        )

    ax2.set_xlim(0.38, 0.99)
    ax2.set_ylim(0.88, 1.43)
    ax2.set_xlabel("Vickers Hardness, $H_v$ (GPa)", fontsize=10, fontweight="bold")
    ax2.set_ylabel("Peak Figure of Merit, $ZT_{\\max}$", fontsize=10, fontweight="bold")
    ax2.set_title("(b) Thermoelectric–Vickers Hardness Pareto Frontier ($n=7$)", fontsize=10.6, fontweight="bold", loc="left", pad=10)
    ax2.legend(frameon=False, fontsize=8.5, loc="lower left")
    ax2.grid(linestyle="--", alpha=0.35)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    plt.tight_layout(pad=1.6)
    out = OUT_DIR / "fig10_thermoelectric_mechanical_pareto.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    df = build_batch2_dataframe()
    csv_path = OUT_DIR / "gemini_batch2_benchmarks.csv"
    df.to_csv(csv_path, index=False, na_rep="NaN")

    summary = {
        "total_benchmark_rows": len(df),
        "unique_papers": int(df["paper_id"].nunique()),
        "with_zt_avg": int(df["zt_avg"].notna().sum()),
        "with_compressive_strength": int(df["compressive_mpa"].notna().sum()),
        "with_vickers_hardness": int(df["vickers_gpa"].notna().sum()),
        "with_device_cooling_or_eta": int((df["cooling_dt_max_k"].notna() | df["module_eta_pct"].notna()).sum()),
        "flagged_anomalies": int((df["metrology_flag"] == "PHYSICS_AUDIT_FAIL_FLAGGED").sum()),
        "median_zt_retention_verified": round(
            float(df[(df["zt_retention_ratio"].notna()) & (df["metrology_flag"] != "PHYSICS_AUDIT_FAIL_FLAGGED")]["zt_retention_ratio"].median()),
            3,
        ),
    }
    (OUT_DIR / "batch2_audit_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    f1 = render_fig1_corpus_landscape()
    f5 = render_fig5_zt_avg_vs_max(df)
    f10 = render_fig10_pareto(df)
    print("Batch 2 summary:", json.dumps(summary, ensure_ascii=False))
    print("Generated figures:", f1.name, f5.name, f10.name)


if __name__ == "__main__":
    main()
