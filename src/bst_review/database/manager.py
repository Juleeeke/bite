"""Database manager for Paper, Sample, and Measurement ingestion, queries, and CSV export."""

from __future__ import annotations

import math
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd

from bst_review.config import DEFAULT_DB_PATH, PROCESSED_DATA_DIR, TEMPLATES_DIR
from bst_review.database.schema import init_database
from bst_review.literature.clients import normalize_doi

SAMPLE_COLUMNS = [
    "sample_id",
    "doi",
    "sample_label_in_paper",
    "nominal_formula",
    "bi_x",
    "sb_2_minus_x",
    "te_y",
    "material_form",
    "matrix_phase",
    "dopant_elements",
    "dopant_conc_value",
    "dopant_conc_unit",
    "secondary_phase",
    "secondary_phase_content",
    "secondary_phase_unit",
    "synthesis_method",
    "consolidation_method",
    "sintering_temp_k",
    "sintering_pressure_mpa",
    "sintering_time_min",
    "post_treatment",
    "film_thickness_nm",
    "substrate",
    "grain_size_um",
    "grain_size_range",
    "relative_density_pct",
    "lotgering_factor_f",
    "orientation_texture",
    "dislocation_density_cm_minus2",
    "nanoprecipitate_desc",
    "microstructure_notes",
    "source_page",
    "source_ref",
    "verification_status",
    "verified_by",
    "verified_at",
    "remarks",
]

MEASUREMENT_COLUMNS = [
    "measurement_id",
    "sample_id",
    "doi",
    "measurement_type",
    "temperature_k",
    "test_direction",
    "seebeck_uV_per_K",
    "electrical_conductivity_S_per_cm",
    "electrical_resistivity_uOhm_m",
    "power_factor_uW_per_cm_K2",
    "thermal_conductivity_total_W_per_mK",
    "thermal_conductivity_elec_W_per_mK",
    "thermal_conductivity_lattice_W_per_mK",
    "thermal_conductivity_bipolar_W_per_mK",
    "zt_reported",
    "zt_avg_reported",
    "zt_avg_t_min_k",
    "zt_avg_t_max_k",
    "carrier_concentration_cm_minus3",
    "carrier_mobility_cm2_per_Vs",
    "effective_mass_m0",
    "weighted_mobility_cm2_per_Vs",
    "lorenz_number_1e8_W_Ohm_K2",
    "vickers_hardness_hv",
    "vickers_hardness_gpa",
    "compressive_strength_mpa",
    "flexural_strength_mpa",
    "fracture_toughness_mpa_m05",
    "youngs_modulus_gpa",
    "extraction_method",
    "digitizer_tool",
    "source_page",
    "source_figure_or_table",
    "verification_status",
    "verified_by",
    "verified_at",
    "remarks",
]


def _clean_val(val: Any) -> Any:
    """Convert pandas NaN/NaT/empty strings to None (stored as SQL NULL, read back as NaN)."""
    if val is None:
        return None
    if isinstance(val, float) and (math.isnan(val) or math.isinf(val)):
        return None
    if pd.isna(val):
        return None
    if isinstance(val, str):
        stripped = val.strip()
        if stripped == "" or stripped.lower() in ("nan", "null", "none", "n/a", "na"):
            return None
        return stripped
    return val


def _now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class DatabaseManager:
    """High-level interface to the 3-tier BST thermoelectric SQLite database."""

    def __init__(self, db_path: Path | str = DEFAULT_DB_PATH) -> None:
        self.db_path = Path(db_path)
        init_database(self.db_path)

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def upsert_papers_from_df(self, df: pd.DataFrame) -> dict[str, int]:
        """Upsert retrieved papers into the papers table keyed by normalized DOI."""
        inserted = 0
        updated = 0
        skipped_no_doi = 0
        now = _now_utc()

        with self._connect() as conn:
            cur = conn.cursor()
            for _, row in df.iterrows():
                doi = normalize_doi(_clean_val(row.get("doi")))
                title = _clean_val(row.get("title"))
                if not doi or not title:
                    skipped_no_doi += 1
                    continue

                existing = cur.execute("SELECT paper_id FROM papers WHERE doi = ?", (doi,)).fetchone()
                params = {
                    "doi": doi,
                    "openalex_id": _clean_val(row.get("openalex_id")),
                    "title": title,
                    "authors": _clean_val(row.get("authors")),
                    "first_author": _clean_val(row.get("first_author")),
                    "journal": _clean_val(row.get("journal")),
                    "pub_year": int(row["pub_year"]) if _clean_val(row.get("pub_year")) is not None else None,
                    "pub_date": _clean_val(row.get("pub_date")),
                    "volume": _clean_val(row.get("volume")),
                    "issue": _clean_val(row.get("issue")),
                    "pages": _clean_val(row.get("pages")),
                    "abstract": _clean_val(row.get("abstract")),
                    "cited_by_count": int(row["cited_by_count"]) if _clean_val(row.get("cited_by_count")) is not None else None,
                    "is_open_access": 1 if bool(row.get("is_open_access", False)) else 0,
                    "oa_url": _clean_val(row.get("oa_url")),
                    "doc_type": _clean_val(row.get("doc_type")),
                    "source_apis": _clean_val(row.get("source_apis")) or _clean_val(row.get("source_api")),
                    "matched_queries": _clean_val(row.get("matched_queries")) or _clean_val(row.get("query_id")),
                    "era_category": _clean_val(row.get("era_category")) or "historical_other",
                    "material_form_primary": _clean_val(row.get("material_form_primary")) or "unclassified",
                    "modification_tags": _clean_val(row.get("modification_tags")),
                    "relevance_score": float(row["relevance_score"]) if _clean_val(row.get("relevance_score")) is not None else None,
                    "retrieved_at": _clean_val(row.get("retrieved_at")) or now,
                    "updated_at": now,
                }

                if existing is None:
                    cur.execute(
                        """
                        INSERT INTO papers (
                            doi, openalex_id, title, authors, first_author, journal,
                            pub_year, pub_date, volume, issue, pages, abstract,
                            cited_by_count, is_open_access, oa_url, doc_type,
                            source_apis, matched_queries, era_category,
                            material_form_primary, modification_tags, relevance_score,
                            retrieved_at, created_at, updated_at
                        ) VALUES (
                            :doi, :openalex_id, :title, :authors, :first_author, :journal,
                            :pub_year, :pub_date, :volume, :issue, :pages, :abstract,
                            :cited_by_count, :is_open_access, :oa_url, :doc_type,
                            :source_apis, :matched_queries, :era_category,
                            :material_form_primary, :modification_tags, :relevance_score,
                            :retrieved_at, :updated_at, :updated_at
                        )
                        """,
                        params,
                    )
                    inserted += 1
                else:
                    cur.execute(
                        """
                        UPDATE papers SET
                            openalex_id = COALESCE(:openalex_id, openalex_id),
                            title = :title,
                            authors = COALESCE(:authors, authors),
                            first_author = COALESCE(:first_author, first_author),
                            journal = COALESCE(:journal, journal),
                            pub_year = COALESCE(:pub_year, pub_year),
                            pub_date = COALESCE(:pub_date, pub_date),
                            volume = COALESCE(:volume, volume),
                            issue = COALESCE(:issue, issue),
                            pages = COALESCE(:pages, pages),
                            abstract = CASE
                                WHEN :abstract IS NOT NULL AND length(:abstract) > length(COALESCE(abstract, ''))
                                THEN :abstract ELSE abstract END,
                            cited_by_count = CASE
                                WHEN :cited_by_count IS NOT NULL AND :cited_by_count > COALESCE(cited_by_count, -1)
                                THEN :cited_by_count ELSE cited_by_count END,
                            is_open_access = MAX(is_open_access, :is_open_access),
                            oa_url = COALESCE(:oa_url, oa_url),
                            doc_type = COALESCE(:doc_type, doc_type),
                            source_apis = COALESCE(:source_apis, source_apis),
                            matched_queries = COALESCE(:matched_queries, matched_queries),
                            era_category = :era_category,
                            material_form_primary = :material_form_primary,
                            modification_tags = :modification_tags,
                            relevance_score = :relevance_score,
                            retrieved_at = :retrieved_at,
                            updated_at = :updated_at
                        WHERE doi = :doi
                        """,
                        params,
                    )
                    updated += 1
            conn.commit()
        return {"inserted": inserted, "updated": updated, "skipped_no_doi": skipped_no_doi}

    def upsert_samples_from_df(self, df: pd.DataFrame, reviewer: str | None = None) -> dict[str, int]:
        """Upsert samples linked to existing papers by DOI. Strict provenance enforcement for verified rows."""
        inserted = 0
        updated = 0
        now = _now_utc()

        with self._connect() as conn:
            cur = conn.cursor()
            for idx, row in df.iterrows():
                doi = normalize_doi(_clean_val(row.get("doi")))
                if not doi:
                    raise ValueError(f"Sample row {idx}: valid DOI is required.")
                paper_row = cur.execute("SELECT paper_id FROM papers WHERE doi = ?", (doi,)).fetchone()
                if paper_row is None:
                    raise ValueError(
                        f"Sample row {idx}: DOI '{doi}' does not exist in papers table. "
                        "Retrieve and ingest the real paper metadata first."
                    )
                paper_id = int(paper_row["paper_id"])

                sample_id = _clean_val(row.get("sample_id"))
                if not sample_id:
                    raise ValueError(f"Sample row {idx}: sample_id is required.")

                status = _clean_val(row.get("verification_status")) or "unverified"
                source_page = _clean_val(row.get("source_page"))
                source_ref = _clean_val(row.get("source_ref"))
                if status == "verified" and (not source_page or not source_ref):
                    raise ValueError(
                        f"Sample '{sample_id}' cannot be marked 'verified' without both source_page and source_ref."
                    )

                existing = cur.execute(
                    "SELECT verification_status FROM samples WHERE sample_id = ?", (sample_id,)
                ).fetchone()

                record = {col: _clean_val(row.get(col)) for col in SAMPLE_COLUMNS}
                record["doi"] = doi
                record["paper_id"] = paper_id
                record["verification_status"] = status
                if status == "verified":
                    record["verified_by"] = record["verified_by"] or reviewer or "unspecified_reviewer"
                    record["verified_at"] = record["verified_at"] or now
                record["updated_at"] = now

                cols = ["paper_id"] + SAMPLE_COLUMNS + ["updated_at"]
                if existing is None:
                    placeholders = ", ".join(f":{c}" for c in cols)
                    col_list = ", ".join(cols)
                    cur.execute(f"INSERT INTO samples ({col_list}) VALUES ({placeholders})", record)
                    inserted += 1
                    prev_status = None
                else:
                    set_clause = ", ".join(f"{c} = :{c}" for c in cols if c != "sample_id")
                    cur.execute(f"UPDATE samples SET {set_clause} WHERE sample_id = :sample_id", record)
                    updated += 1
                    prev_status = existing["verification_status"]

                if prev_status != status:
                    cur.execute(
                        """
                        INSERT INTO review_audit_log (entity_type, entity_id, previous_status, new_status, reviewer, comment)
                        VALUES ('sample', ?, ?, ?, ?, ?)
                        """,
                        (sample_id, prev_status, status, record.get("verified_by") or reviewer, "Upserted via DatabaseManager"),
                    )
            conn.commit()
        return {"inserted": inserted, "updated": updated}

    def upsert_measurements_from_df(self, df: pd.DataFrame, reviewer: str | None = None) -> dict[str, int]:
        """Upsert measurements linked to existing samples and papers. Enforces provenance for verified rows."""
        inserted = 0
        updated = 0
        now = _now_utc()

        with self._connect() as conn:
            cur = conn.cursor()
            for idx, row in df.iterrows():
                measurement_id = _clean_val(row.get("measurement_id"))
                sample_id = _clean_val(row.get("sample_id"))
                doi = normalize_doi(_clean_val(row.get("doi")))
                if not measurement_id or not sample_id or not doi:
                    raise ValueError(f"Measurement row {idx}: measurement_id, sample_id, and valid doi are required.")

                sample_row = cur.execute(
                    "SELECT sample_id, paper_id, doi FROM samples WHERE sample_id = ?", (sample_id,)
                ).fetchone()
                if sample_row is None:
                    raise ValueError(f"Measurement '{measurement_id}': sample_id '{sample_id}' not found in samples table.")
                if sample_row["doi"] != doi:
                    raise ValueError(
                        f"Measurement '{measurement_id}': DOI '{doi}' mismatches sample DOI '{sample_row['doi']}'."
                    )

                status = _clean_val(row.get("verification_status")) or "unverified"
                source_page = _clean_val(row.get("source_page"))
                source_fig_tab = _clean_val(row.get("source_figure_or_table"))
                if status == "verified" and (not source_page or not source_fig_tab):
                    raise ValueError(
                        f"Measurement '{measurement_id}' cannot be marked 'verified' without both "
                        "source_page and source_figure_or_table."
                    )

                existing = cur.execute(
                    "SELECT verification_status FROM measurements WHERE measurement_id = ?",
                    (measurement_id,),
                ).fetchone()

                record = {col: _clean_val(row.get(col)) for col in MEASUREMENT_COLUMNS}
                record["doi"] = doi
                record["paper_id"] = int(sample_row["paper_id"])
                record["verification_status"] = status
                record["extraction_method"] = record["extraction_method"] or "table_direct"
                if status == "verified":
                    record["verified_by"] = record["verified_by"] or reviewer or "unspecified_reviewer"
                    record["verified_at"] = record["verified_at"] or now
                record["updated_at"] = now

                cols = ["paper_id"] + MEASUREMENT_COLUMNS + ["updated_at"]
                if existing is None:
                    placeholders = ", ".join(f":{c}" for c in cols)
                    col_list = ", ".join(cols)
                    cur.execute(f"INSERT INTO measurements ({col_list}) VALUES ({placeholders})", record)
                    inserted += 1
                    prev_status = None
                else:
                    set_clause = ", ".join(f"{c} = :{c}" for c in cols if c != "measurement_id")
                    cur.execute(
                        f"UPDATE measurements SET {set_clause} WHERE measurement_id = :measurement_id",
                        record,
                    )
                    updated += 1
                    prev_status = existing["verification_status"]

                if prev_status != status:
                    cur.execute(
                        """
                        INSERT INTO review_audit_log (entity_type, entity_id, previous_status, new_status, reviewer, comment)
                        VALUES ('measurement', ?, ?, ?, ?, ?)
                        """,
                        (
                            measurement_id,
                            prev_status,
                            status,
                            record.get("verified_by") or reviewer,
                            "Upserted via DatabaseManager",
                        ),
                    )
            conn.commit()
        return {"inserted": inserted, "updated": updated}

    def read_table(self, table_name: str) -> pd.DataFrame:
        allowed = {"papers", "samples", "measurements", "review_audit_log", "v_verified_measurements_full", "v_all_measurements_full"}
        if table_name not in allowed:
            raise ValueError(f"Unsupported table/view: {table_name}")
        with self._connect() as conn:
            return pd.read_sql_query(f"SELECT * FROM {table_name}", conn)

    def export_csv_snapshots(self, output_dir: Path = PROCESSED_DATA_DIR) -> dict[str, str]:
        """Export Paper, Sample, and Measurement tables to CSV (with explicit NaN representation)."""
        output_dir.mkdir(parents=True, exist_ok=True)
        paths: dict[str, str] = {}
        for table in ("papers", "samples", "measurements"):
            df = self.read_table(table)
            out_path = output_dir / f"{table}.csv"
            df.to_csv(out_path, index=False, na_rep="NaN")
            paths[table] = str(out_path)
        return paths

    @staticmethod
    def write_empty_templates(templates_dir: Path = TEMPLATES_DIR) -> dict[str, str]:
        """Create clean header-only CSV entry templates (never populated with fake data)."""
        templates_dir.mkdir(parents=True, exist_ok=True)
        sample_tpl = templates_dir / "sample_entry_template.csv"
        meas_tpl = templates_dir / "measurement_entry_template.csv"
        pd.DataFrame(columns=SAMPLE_COLUMNS).to_csv(sample_tpl, index=False)
        pd.DataFrame(columns=MEASUREMENT_COLUMNS).to_csv(meas_tpl, index=False)
        return {"sample_template": str(sample_tpl), "measurement_template": str(meas_tpl)}

    def summary_stats(self) -> dict[str, Any]:
        with self._connect() as conn:
            cur = conn.cursor()
            stats = {
                "papers_total": cur.execute("SELECT COUNT(*) FROM papers").fetchone()[0],
                "papers_by_era": dict(cur.execute("SELECT era_category, COUNT(*) FROM papers GROUP BY era_category").fetchall()),
                "papers_by_form": dict(
                    cur.execute("SELECT material_form_primary, COUNT(*) FROM papers GROUP BY material_form_primary").fetchall()
                ),
                "samples_total": cur.execute("SELECT COUNT(*) FROM samples").fetchone()[0],
                "samples_by_status": dict(
                    cur.execute("SELECT verification_status, COUNT(*) FROM samples GROUP BY verification_status").fetchall()
                ),
                "measurements_total": cur.execute("SELECT COUNT(*) FROM measurements").fetchone()[0],
                "measurements_by_status": dict(
                    cur.execute("SELECT verification_status, COUNT(*) FROM measurements GROUP BY verification_status").fetchall()
                ),
            }
        return stats
