from __future__ import annotations

import importlib.util
import sqlite3
import xml.etree.ElementTree as ET
from pathlib import Path

from bst_review.database.schema import init_database

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "export_zotero_rdf.py"


def _load_exporter():
    spec = importlib.util.spec_from_file_location("export_zotero_rdf", SCRIPT_PATH)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_export_zotero_rdf_generates_valid_xml_with_collections_pdf_and_notes(tmp_path: Path) -> None:
    exporter = _load_exporter()

    db_path = tmp_path / "test.db"
    init_database(db_path)

    # Create a dummy PDF and Markdown note inside project-like temp paths
    pdf_file = tmp_path / "sample.pdf"
    pdf_file.write_bytes(b"%PDF-1.4\n%test\n")
    note_file = tmp_path / "sample_note.md"
    note_file.write_text("# 标题\n\n- **DOI**: `10.1000/test.1`\n", encoding="utf-8")

    # Point exporter.PROJECT_ROOT to tmp_path for isolated test
    orig_root = exporter.PROJECT_ROOT
    orig_priority = exporter.PRIORITY_DOIS_PATH
    exporter.PROJECT_ROOT = tmp_path
    exporter.PRIORITY_DOIS_PATH = tmp_path / "missing_priority.txt"
    try:
        with sqlite3.connect(db_path) as conn:
            conn.execute(
                """
                INSERT INTO papers (
                    doi, title, authors, journal, pub_year, pub_date, volume, issue, pages,
                    era_category, material_form_primary, modification_tags, curation_status,
                    pdf_path, notes_path
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    "10.1000/test.1",
                    "Test BST Paper",
                    "Zhang, Wei; Li, Ming",
                    "Science Advances",
                    2024,
                    "2024-05-01",
                    "10",
                    "2",
                    "1-8",
                    "recent_2021_2026",
                    "bulk",
                    "defect_engineering;texture_and_anisotropy",
                    "extracted_unverified",
                    "sample.pdf",
                    "sample_note.md",
                ),
            )
            conn.commit()

        export_dir = tmp_path / "zotero_export"
        summary = exporter.export_zotero_rdf(
            db_path=db_path,
            export_dir=export_dir,
            only_with_pdf=False,
            skip_existing_in_zotero=False,
        )

        assert summary["exported_items"] == 1
        assert summary["pdf_attachments_linked"] == 1
        assert summary["child_notes_embedded"] == 1
        assert "01-已有全文-块体 (Bulk)" in summary["collections"]

        rdf_path = Path(summary["rdf_path"])
        assert rdf_path.is_file()
        root = ET.parse(rdf_path).getroot()
        ns = exporter.NS
        articles = root.findall("bib:Article", ns)
        attachments = root.findall("z:Attachment", ns)
        memos = root.findall("bib:Memo", ns)
        collections = root.findall("z:Collection", ns)

        assert len(articles) == 1
        assert len(attachments) == 1
        assert len(memos) == 1
        assert len(collections) == 1

        att_rel = attachments[0].find("z:path", ns).attrib[f"{{{ns['rdf']}}}resource"]
        assert (export_dir / att_rel).resolve() == pdf_file.resolve()

        memo_html = memos[0].find("rdf:value", ns).text or ""
        assert "<strong>DOI</strong>" in memo_html
        assert "<code>10.1000/test.1</code>" in memo_html
    finally:
        exporter.PROJECT_ROOT = orig_root
        exporter.PRIORITY_DOIS_PATH = orig_priority
