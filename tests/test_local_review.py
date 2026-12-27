import importlib.util
from pathlib import Path

import pymupdf

from bst_review.extraction.pdf_parser import detect_doi_from_filename, extract_pdf_evidence


def test_neighboring_science_papers_do_not_leak(tmp_path):
    path = tmp_path / "BST_2015_10.1126_science.aaa4166.pdf"
    with pymupdf.open() as doc:
        doc.new_page().insert_text((20, 30), "Fig. 77. Other\n10.1126/science.1257340\nFig. 1. Target")
        doc.new_page().insert_text((20, 30), "Fig. 2. Target\n10.1126/science.aaa4166\nFig. 99. Other")
        doc.save(path)
    ev = extract_pdf_evidence(path)
    assert ev["doi"] == "10.1126/science.aaa4166"
    assert [f["caption"] for f in ev["figures"]] == ["Fig. 1. Target", "Fig. 2. Target"]


def test_version_suffix_and_doi_separator(tmp_path):
    assert detect_doi_from_filename(Path("BST_2011_10.1103_physrevb.84.165208_arXiv预印本.pdf")) == "10.1103/physrevb.84.165208"
    path = tmp_path / "BST_2025_10.64589_juri_207994_机构存档稿.pdf"
    with pymupdf.open() as doc:
        doc.new_page().insert_text((20, 30), "DOI: 10.1039/x0xx00000x")
        doc.save(path)
    assert extract_pdf_evidence(path, "10.64589/juri/207994")["doi"] == "10.64589/juri/207994"


def test_zotero_update_scoped_and_idempotent():
    path = Path(__file__).resolve().parents[1] / "scripts/sync_zotero_api.py"
    spec = importlib.util.spec_from_file_location("sync", path)
    sync = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sync)
    row = {"key": "record", "version": 13, "collections": ["personal", "root", "waiting"],
           "tags": [{"tag": "read"}, {"tag": "状态:待获取全文"}],
           "extra": "notes\nCuration_Status: metadata_only"}
    args = ("root", ["available"], {"waiting"}, "pdf_acquired")
    update = sync.status_patch(row, *args)
    assert update["collections"] == ["personal", "root", "available"]
    assert update["tags"] == [{"tag": "read"}, {"tag": "状态:已有全文PDF"}]
    assert update["extra"] == "notes\nCuration_Status: pdf_acquired"
    assert update["version"] == 13
    assert sync.status_patch({**row, **update}, *args) is None
    assert sync.status_patch({**row, "collections": ["personal"]}, *args) is None
