"""SQLite DDL schema for Paper, Sample, Measurement, and Review Audit Log tables."""

from __future__ import annotations

import sqlite3
from pathlib import Path

SCHEMA_SQL = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS papers (
    paper_id INTEGER PRIMARY KEY AUTOINCREMENT,
    doi TEXT UNIQUE NOT NULL,
    openalex_id TEXT,
    title TEXT NOT NULL,
    authors TEXT,
    first_author TEXT,
    journal TEXT,
    pub_year INTEGER,
    pub_date TEXT,
    volume TEXT,
    issue TEXT,
    pages TEXT,
    abstract TEXT,
    cited_by_count INTEGER,
    is_open_access INTEGER DEFAULT 0,
    oa_url TEXT,
    doc_type TEXT,
    source_apis TEXT,
    matched_queries TEXT,
    era_category TEXT CHECK (era_category IN ('recent_2021_2026', 'foundational_classic', 'historical_other')),
    material_form_primary TEXT CHECK (material_form_primary IN ('bulk', 'thin_film', 'composite', 'device_or_flexible', 'review', 'unclassified')),
    modification_tags TEXT,
    relevance_score REAL,
    curation_status TEXT NOT NULL DEFAULT 'metadata_only'
        CHECK (curation_status IN ('metadata_only', 'pdf_acquired', 'extracted_unverified', 'verified', 'excluded')),
    pdf_path TEXT,
    notes_path TEXT,
    retrieved_at TEXT,
    created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE TABLE IF NOT EXISTS samples (
    sample_id TEXT PRIMARY KEY,
    paper_id INTEGER NOT NULL,
    doi TEXT NOT NULL,
    sample_label_in_paper TEXT NOT NULL,
    nominal_formula TEXT NOT NULL,
    bi_x REAL,
    sb_2_minus_x REAL,
    te_y REAL,
    material_form TEXT NOT NULL CHECK (material_form IN ('bulk', 'thin_film', 'composite')),
    matrix_phase TEXT,
    dopant_elements TEXT,
    dopant_conc_value REAL,
    dopant_conc_unit TEXT,
    secondary_phase TEXT,
    secondary_phase_content REAL,
    secondary_phase_unit TEXT,
    synthesis_method TEXT,
    consolidation_method TEXT,
    sintering_temp_k REAL,
    sintering_pressure_mpa REAL,
    sintering_time_min REAL,
    post_treatment TEXT,
    film_thickness_nm REAL,
    substrate TEXT,
    grain_size_um REAL,
    grain_size_range TEXT,
    relative_density_pct REAL,
    lotgering_factor_f REAL,
    orientation_texture TEXT,
    dislocation_density_cm_minus2 REAL,
    nanoprecipitate_desc TEXT,
    microstructure_notes TEXT,
    source_page TEXT,
    source_ref TEXT,
    verification_status TEXT NOT NULL DEFAULT 'unverified'
        CHECK (verification_status IN ('unverified', 'in_review', 'verified', 'rejected')),
    verified_by TEXT,
    verified_at TEXT,
    remarks TEXT,
    created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    FOREIGN KEY (paper_id) REFERENCES papers(paper_id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS measurements (
    measurement_id TEXT PRIMARY KEY,
    sample_id TEXT NOT NULL,
    paper_id INTEGER NOT NULL,
    doi TEXT NOT NULL,
    measurement_type TEXT NOT NULL
        CHECK (measurement_type IN ('thermoelectric_transport', 'hall_transport', 'mechanical', 'thermal_stability')),
    temperature_k REAL,
    test_direction TEXT NOT NULL
        CHECK (test_direction IN (
            'in_plane',
            'out_of_plane',
            'parallel_to_press',
            'perpendicular_to_press',
            'parallel_to_growth',
            'perpendicular_to_growth',
            'isotropic_or_unspecified'
        )),
    seebeck_uV_per_K REAL,
    electrical_conductivity_S_per_cm REAL,
    electrical_resistivity_uOhm_m REAL,
    power_factor_uW_per_cm_K2 REAL,
    thermal_conductivity_total_W_per_mK REAL,
    thermal_conductivity_elec_W_per_mK REAL,
    thermal_conductivity_lattice_W_per_mK REAL,
    thermal_conductivity_bipolar_W_per_mK REAL,
    zt_reported REAL,
    zt_avg_reported REAL,
    zt_avg_t_min_k REAL,
    zt_avg_t_max_k REAL,
    carrier_concentration_cm_minus3 REAL,
    carrier_mobility_cm2_per_Vs REAL,
    effective_mass_m0 REAL,
    weighted_mobility_cm2_per_Vs REAL,
    lorenz_number_1e8_W_Ohm_K2 REAL,
    vickers_hardness_hv REAL,
    vickers_hardness_gpa REAL,
    compressive_strength_mpa REAL,
    flexural_strength_mpa REAL,
    fracture_toughness_mpa_m05 REAL,
    youngs_modulus_gpa REAL,
    extraction_method TEXT NOT NULL DEFAULT 'table_direct'
        CHECK (extraction_method IN ('table_direct', 'text_direct', 'digitized_plot', 'calculated_from_raw')),
    digitizer_tool TEXT,
    source_page TEXT,
    source_figure_or_table TEXT,
    verification_status TEXT NOT NULL DEFAULT 'unverified'
        CHECK (verification_status IN ('unverified', 'in_review', 'verified', 'rejected')),
    verified_by TEXT,
    verified_at TEXT,
    physics_check_status TEXT NOT NULL DEFAULT 'not_checked'
        CHECK (physics_check_status IN ('not_checked', 'pass', 'warning', 'fail')),
    physics_check_notes TEXT,
    remarks TEXT,
    created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    FOREIGN KEY (sample_id) REFERENCES samples(sample_id) ON DELETE RESTRICT,
    FOREIGN KEY (paper_id) REFERENCES papers(paper_id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS review_audit_log (
    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
    entity_type TEXT NOT NULL CHECK (entity_type IN ('paper', 'sample', 'measurement')),
    entity_id TEXT NOT NULL,
    previous_status TEXT,
    new_status TEXT NOT NULL,
    reviewer TEXT,
    comment TEXT,
    changed_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE INDEX IF NOT EXISTS idx_papers_year ON papers(pub_year);
CREATE INDEX IF NOT EXISTS idx_papers_era ON papers(era_category);
CREATE INDEX IF NOT EXISTS idx_papers_form ON papers(material_form_primary);
CREATE INDEX IF NOT EXISTS idx_samples_paper ON samples(paper_id);
CREATE INDEX IF NOT EXISTS idx_samples_form ON samples(material_form);
CREATE INDEX IF NOT EXISTS idx_samples_verification ON samples(verification_status);
CREATE INDEX IF NOT EXISTS idx_meas_sample ON measurements(sample_id);
CREATE INDEX IF NOT EXISTS idx_meas_temp_dir ON measurements(temperature_k, test_direction);
CREATE INDEX IF NOT EXISTS idx_meas_verification ON measurements(verification_status);

CREATE VIEW IF NOT EXISTS v_verified_measurements_full AS
SELECT
    m.*,
    s.sample_label_in_paper,
    s.nominal_formula,
    s.bi_x,
    s.sb_2_minus_x,
    s.te_y,
    s.material_form,
    s.dopant_elements,
    s.secondary_phase,
    s.synthesis_method,
    s.consolidation_method,
    s.grain_size_um,
    s.relative_density_pct,
    s.lotgering_factor_f,
    p.title AS paper_title,
    p.first_author,
    p.journal,
    p.pub_year,
    p.era_category
FROM measurements m
JOIN samples s ON m.sample_id = s.sample_id
JOIN papers p ON m.paper_id = p.paper_id
WHERE m.verification_status = 'verified'
  AND s.verification_status = 'verified';

CREATE VIEW IF NOT EXISTS v_all_measurements_full AS
SELECT
    m.*,
    s.sample_label_in_paper,
    s.nominal_formula,
    s.bi_x,
    s.sb_2_minus_x,
    s.te_y,
    s.material_form,
    s.dopant_elements,
    s.secondary_phase,
    s.synthesis_method,
    s.consolidation_method,
    s.grain_size_um,
    s.relative_density_pct,
    s.lotgering_factor_f,
    s.verification_status AS sample_verification_status,
    p.title AS paper_title,
    p.first_author,
    p.journal,
    p.pub_year,
    p.era_category
FROM measurements m
JOIN samples s ON m.sample_id = s.sample_id
JOIN papers p ON m.paper_id = p.paper_id;
"""


def init_database(db_path: Path) -> None:
    """Create the SQLite database and all tables, indexes, and views."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        conn.executescript(SCHEMA_SQL)
        conn.commit()
