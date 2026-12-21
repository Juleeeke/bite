"""Human-in-the-loop review workbook generator and verified-data ingestion pipeline."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import pandas as pd

from bst_review.config import DEFAULT_DB_PATH, INTERIM_DATA_DIR, PROCESSED_DATA_DIR, load_schema_config
from bst_review.database.manager import MEASUREMENT_COLUMNS, SAMPLE_COLUMNS, DatabaseManager
from bst_review.extraction.pdf_parser import extract_pdf_evidence, save_evidence_json

from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE


def _sanitize_df_for_excel(df: pd.DataFrame) -> pd.DataFrame:
    """Strip XML control characters disallowed in openpyxl worksheets."""
    out = df.copy()
    for col in out.columns:
        if pd.api.types.is_string_dtype(out[col]) or out[col].dtype == object:
            out[col] = out[col].map(
                lambda x: ILLEGAL_CHARACTERS_RE.sub(" ", x) if isinstance(x, str) else x
            )
    return out


INSTRUCTIONS_ROWS = [
    ("原则 1（零虚构）", "严禁凭记忆或猜测补全任何未在原论文中报告的数值；缺失字段一律保留为空或填写 NaN。"),
    ("原则 2（强制溯源）", "每条 Sample 和 Measurement 必须记录 doi、source_page（如 'p. 4'）以及 source_ref / source_figure_or_table（如 'Table 1' 或 'Fig. 3b'）。"),
    ("原则 3（复核状态）", "自动抽取的候选记录默认 verification_status='unverified'；只有经人工对照原文 PDF 核实单位、数值、温度和测试方向后，才可改为 'verified' 并填写 verified_by。"),
    ("原则 4（形态分离）", "material_form 仅允许取值：bulk / thin_film / composite，三者禁止混用。"),
    ("原则 5（方向分离）", "test_direction 仅允许取值：in_plane / out_of_plane / parallel_to_press / perpendicular_to_press / parallel_to_growth / perpendicular_to_growth / isotropic_or_unspecified。"),
    ("原则 6（标准单位）", "T: K; S: uV/K; sigma: S/cm; rho: uOhm*m; PF: uW/(cm*K^2); kappa: W/(m*K); p: cm^-3; mu: cm^2/(V*s); L: 1e-8 W*Ohm/K^2; Hv: HV 或 GPa; sigma_c/sigma_f: MPa; K_IC: MPa*m^0.5。"),
    ("原则 7（图像数字化）", "从曲线图提取的数据必须设 extraction_method='digitized_plot'，并在 digitizer_tool 中注明工具（如 WebPlotDigitizer）。"),
]


def build_review_workbook_from_pdf(
    pdf_path: Path,
    output_dir: Path = INTERIM_DATA_DIR / "pdf_extraction",
    fallback_doi: str | None = None,
) -> dict[str, Any]:
    """Parse a PDF and produce an Excel review workbook + JSON evidence file."""
    output_dir.mkdir(parents=True, exist_ok=True)
    evidence = extract_pdf_evidence(pdf_path, fallback_doi=fallback_doi)
    stem = pdf_path.stem
    evidence_json = save_evidence_json(evidence, output_dir / f"{stem}_evidence.json")

    workbook_path = output_dir / f"{stem}_review_sheet.xlsx"
    doi_val = evidence.get("doi") or "REQUIRED_INSERT_REAL_DOI"

    instructions_df = pd.DataFrame(INSTRUCTIONS_ROWS, columns=["规则项", "说明"])
    snippets_df = pd.DataFrame(
        evidence["property_snippets"]
        or [{"doi": doi_val, "source_page": "", "property_category": "", "matched_text": "", "context_snippet": "", "verification_status": "unverified"}]
    )
    captions_rows = [
        {"doi": doi_val, "type": "figure", "source_page": f["source_page"], "caption": f["caption"]}
        for f in evidence["figures"]
    ] + [
        {"doi": doi_val, "type": "table", "source_page": t["source_page"], "caption": t["caption"]}
        for t in evidence["table_captions"]
    ]
    captions_df = pd.DataFrame(captions_rows or [{"doi": doi_val, "type": "", "source_page": "", "caption": ""}])

    # Create pre-formatted empty review tables (never populated with fabricated values!)
    samples_df = pd.DataFrame(columns=SAMPLE_COLUMNS)
    measurements_df = pd.DataFrame(columns=MEASUREMENT_COLUMNS)

    with pd.ExcelWriter(workbook_path, engine="openpyxl") as writer:
        _sanitize_df_for_excel(instructions_df).to_excel(writer, sheet_name="Instructions", index=False)
        _sanitize_df_for_excel(captions_df).to_excel(writer, sheet_name="Figure_Table_Index", index=False)
        _sanitize_df_for_excel(snippets_df).to_excel(writer, sheet_name="Extracted_Evidence", index=False)
        _sanitize_df_for_excel(samples_df).to_excel(writer, sheet_name="Samples_Review", index=False)
        _sanitize_df_for_excel(measurements_df).to_excel(writer, sheet_name="Measurements_Review", index=False)

    return {
        "pdf": str(pdf_path),
        "detected_doi": evidence.get("doi"),
        "num_pages": evidence["num_pages"],
        "figures_found": len(evidence["figures"]),
        "table_captions_found": len(evidence["table_captions"]),
        "raw_tables_found": len(evidence["extracted_tables"]),
        "property_snippets_found": len(evidence["property_snippets"]),
        "evidence_json": str(evidence_json),
        "review_workbook": str(workbook_path),
    }


def validate_review_frames(
    samples_df: pd.DataFrame,
    measurements_df: pd.DataFrame,
    require_verified: bool = False,
) -> list[str]:
    """Validate controlled vocabularies and mandatory provenance before DB ingestion."""
    cfg = load_schema_config()["controlled_vocabularies"]
    errors: list[str] = []

    if not samples_df.empty:
        for idx, row in samples_df.iterrows():
            form = str(row.get("material_form", "")).strip()
            if form not in cfg["material_form"]:
                errors.append(f"Samples row {idx}: invalid material_form '{form}' (allowed: {cfg['material_form']})")
            status = str(row.get("verification_status", "unverified")).strip()
            if status not in cfg["verification_status"]:
                errors.append(f"Samples row {idx}: invalid verification_status '{status}'")
            if require_verified and status != "verified":
                errors.append(f"Samples row {idx} ({row.get('sample_id')}): verification_status is '{status}', not 'verified'.")

    if not measurements_df.empty:
        for idx, row in measurements_df.iterrows():
            mtype = str(row.get("measurement_type", "")).strip()
            if mtype not in cfg["measurement_type"]:
                errors.append(f"Measurements row {idx}: invalid measurement_type '{mtype}'")
            direction = str(row.get("test_direction", "")).strip()
            if direction not in cfg["test_direction"]:
                errors.append(f"Measurements row {idx}: invalid test_direction '{direction}'")
            status = str(row.get("verification_status", "unverified")).strip()
            if status not in cfg["verification_status"]:
                errors.append(f"Measurements row {idx}: invalid verification_status '{status}'")
            if require_verified and status != "verified":
                errors.append(
                    f"Measurements row {idx} ({row.get('measurement_id')}): verification_status is '{status}', not 'verified'."
                )
            if status == "verified":
                page = row.get("source_page")
                fig_tab = row.get("source_figure_or_table")
                if pd.isna(page) or not str(page).strip() or pd.isna(fig_tab) or not str(fig_tab).strip():
                    errors.append(
                        f"Measurements row {idx} ({row.get('measurement_id')}): verified record requires source_page and source_figure_or_table."
                    )

    return errors


def ingest_reviewed_data(
    workbook_path: Path | None = None,
    samples_csv: Path | None = None,
    measurements_csv: Path | None = None,
    db_path: Path = DEFAULT_DB_PATH,
    reviewer: str | None = None,
    require_verified: bool = False,
) -> dict[str, Any]:
    """Ingest reviewed Sample & Measurement data from Excel workbook or CSV pair into SQLite."""
    if workbook_path is not None:
        samples_df = pd.read_excel(workbook_path, sheet_name="Samples_Review")
        measurements_df = pd.read_excel(workbook_path, sheet_name="Measurements_Review")
    else:
        samples_df = pd.read_csv(samples_csv) if samples_csv and samples_csv.exists() else pd.DataFrame(columns=SAMPLE_COLUMNS)
        measurements_df = (
            pd.read_csv(measurements_csv)
            if measurements_csv and measurements_csv.exists()
            else pd.DataFrame(columns=MEASUREMENT_COLUMNS)
        )

    validation_errors = validate_review_frames(samples_df, measurements_df, require_verified=require_verified)
    if validation_errors:
        raise ValueError("Review sheet validation failed:\n- " + "\n- ".join(validation_errors))

    db = DatabaseManager(db_path)
    sample_res = db.upsert_samples_from_df(samples_df, reviewer=reviewer) if not samples_df.empty else {"inserted": 0, "updated": 0}
    meas_res = (
        db.upsert_measurements_from_df(measurements_df, reviewer=reviewer)
        if not measurements_df.empty
        else {"inserted": 0, "updated": 0}
    )
    exports = db.export_csv_snapshots(PROCESSED_DATA_DIR)
    return {
        "samples_ingested": sample_res,
        "measurements_ingested": meas_res,
        "csv_exports": exports,
    }
