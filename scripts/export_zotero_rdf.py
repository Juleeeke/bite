#!/usr/bin/env python3
"""Export BST thermoelectric review database into a structured Zotero RDF package.

Features:
- 100% standards-compliant Zotero RDF/XML matching Zotero's official RDF.js importer.
- Multi-level collection hierarchy under '01E-P型碲化铋综述' (never mutates zotero.sqlite directly,
  preserving Zotero Cloud Sync integrity).
- Links all local PDFs in data/raw/pdfs/ via ASCII-safe symlinks inside export_dir/files/ so Zotero
  can cleanly copy or link them on import.
- Converts Markdown reading notes in notes/ into Zotero Child Notes (<bib:Memo>).
- Supports read-only deduplication against ~/Zotero/zotero.sqlite so future incremental exports
  never create duplicate items.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import sqlite3
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from bst_review.config import CONFIGS_DIR, DEFAULT_DB_PATH, PROJECT_ROOT, RAW_DATA_DIR
from bst_review.literature.clients import normalize_doi

LOCALIZATION_DIR = PROJECT_ROOT / "data" / "localization"
DEFAULT_EXPORT_DIR = LOCALIZATION_DIR / "zotero_export"
PRIORITY_DOIS_PATH = CONFIGS_DIR / "priority_dois.txt"
ZOTERO_SQLITE_PATH = Path.home() / "Zotero" / "zotero.sqlite"

NS = {
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "z": "http://www.zotero.org/namespaces/export#",
    "dcterms": "http://purl.org/dc/terms/",
    "bib": "http://purl.org/net/biblio#",
    "foaf": "http://xmlns.com/foaf/0.1/",
    "link": "http://purl.org/rss/1.0/modules/link/",
    "dc": "http://purl.org/dc/elements/1.1/",
    "prism": "http://prismstandard.org/namespaces/1.2/basic/",
}

for prefix, uri in NS.items():
    ET.register_namespace(prefix, uri)

ILLEGAL_XML_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")

MOD_TAG_CN = {
    "band_engineering": "改性:能带工程",
    "bipolar_suppression": "改性:双极抑制",
    "compositing": "改性:复合第二相",
    "defect_engineering": "改性:点缺陷调控",
    "dislocation_and_nanostructure": "改性:位错与纳米结构",
    "doping_or_alloying": "改性:掺杂与合金化",
    "mechanical_enhancement": "改性:力学强化",
    "texture_and_anisotropy": "改性:织构与各向异性",
}

FORM_TAG_CN = {
    "bulk": "形态:块体(bulk)",
    "composite": "形态:复合材料(composite)",
    "thin_film": "形态:薄膜(thin_film)",
    "device_or_flexible": "形态:器件与柔性",
    "review": "形态:综述(review)",
    "unclassified": "形态:待细分",
}


def qn(prefix: str, tag: str) -> str:
    return f"{{{NS[prefix]}}}{tag}"


def clean_xml(text: Any) -> str:
    if text is None:
        return ""
    s = str(text).strip()
    if s.lower() in ("nan", "none"):
        return ""
    return ILLEGAL_XML_RE.sub(" ", s)


def read_existing_zotero_dois(zotero_db: Path = ZOTERO_SQLITE_PATH) -> set[str]:
    """Read existing DOIs from ~/Zotero/zotero.sqlite via a read-only temp copy."""
    if not zotero_db.exists():
        return set()
    tmp_dir = Path(tempfile.mkdtemp(prefix="zot_ro_"))
    try:
        copy_path = tmp_dir / "zotero.sqlite"
        shutil.copy2(zotero_db, copy_path)
        with sqlite3.connect(f"file:{copy_path}?mode=ro", uri=True) as conn:
            rows = conn.execute(
                """
                SELECT idv.value
                FROM items i
                JOIN itemData id ON i.itemID = id.itemID
                JOIN fields f ON id.fieldID = f.fieldID
                JOIN itemDataValues idv ON id.valueID = idv.valueID
                WHERE f.fieldName = 'DOI'
                  AND i.itemID NOT IN (SELECT itemID FROM deletedItems)
                """
            ).fetchall()
        return {d for (raw,) in rows if (d := normalize_doi(raw))}
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def parse_authors(authors_str: str, crossref_cache: dict[str, Any] | None = None) -> list[tuple[str, str]]:
    """Return list of (surname, givenName) tuples."""
    if crossref_cache and crossref_cache.get("author"):
        parsed = []
        for a in crossref_cache["author"]:
            family = clean_xml(a.get("family") or a.get("name") or "")
            given = clean_xml(a.get("given") or "")
            if family:
                parsed.append((family, given))
        if parsed:
            return parsed

    res: list[tuple[str, str]] = []
    for raw in clean_xml(authors_str).split(";"):
        name = raw.strip()
        if not name:
            continue
        if "," in name:
            parts = [p.strip() for p in name.split(",", 1)]
            res.append((parts[0], parts[1]))
        else:
            tokens = name.split()
            if len(tokens) == 1:
                res.append((tokens[0], ""))
            else:
                res.append((tokens[-1], " ".join(tokens[:-1])))
    return res


def _inline_md_to_html(text: str) -> str:
    escaped = html.escape(text)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", escaped)
    return escaped


def markdown_note_to_html(md_text: str) -> str:
    """Convert a structured Markdown reading note into clean HTML for Zotero <bib:Memo>."""
    lines = md_text.splitlines()
    html_parts: list[str] = ["<div>"]
    in_list = False
    for line in lines:
        stripped = line.strip()
        if not stripped:
            if in_list:
                html_parts.append("</ul>")
                in_list = False
            continue
        if stripped in ("---", "***", "___"):
            if in_list:
                html_parts.append("</ul>")
                in_list = False
            html_parts.append("<hr/>")
        elif stripped.startswith("# "):
            if in_list:
                html_parts.append("</ul>")
                in_list = False
            html_parts.append(f"<h1>{_inline_md_to_html(stripped[2:])}</h1>")
        elif stripped.startswith("## "):
            if in_list:
                html_parts.append("</ul>")
                in_list = False
            html_parts.append(f"<h2>{_inline_md_to_html(stripped[3:])}</h2>")
        elif stripped.startswith("### "):
            if in_list:
                html_parts.append("</ul>")
                in_list = False
            html_parts.append(f"<h3>{_inline_md_to_html(stripped[4:])}</h3>")
        elif stripped.startswith(("- ", "* ")):
            if not in_list:
                html_parts.append("<ul>")
                in_list = True
            html_parts.append(f"<li>{_inline_md_to_html(stripped[2:])}</li>")
        else:
            if in_list:
                html_parts.append("</ul>")
                in_list = False
            html_parts.append(f"<p>{_inline_md_to_html(stripped)}</p>")
    if in_list:
        html_parts.append("</ul>")
    html_parts.append("</div>")
    return clean_xml("\n".join(html_parts))


def load_crossref_cache(doi: str) -> dict[str, Any] | None:
    cache_path = LOCALIZATION_DIR / (doi.replace("/", "_") + ".json")
    if cache_path.exists():
        try:
            return json.loads(cache_path.read_text(encoding="utf-8"))
        except Exception:
            return None
    return None


def load_all_papers(db_path: Path, include_priority_extras: bool = True) -> list[dict[str, Any]]:
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows = [dict(r) for r in conn.execute("SELECT * FROM papers ORDER BY paper_id")]
        extracted_pids = {r[0] for r in conn.execute("SELECT DISTINCT paper_id FROM samples")}
        sample_counts = dict(conn.execute("SELECT paper_id, COUNT(*) FROM samples GROUP BY paper_id").fetchall())
        meas_counts = dict(conn.execute("SELECT paper_id, COUNT(*) FROM measurements GROUP BY paper_id").fetchall())

    by_doi: dict[str, dict[str, Any]] = {}
    for r in rows:
        doi = normalize_doi(r.get("doi"))
        if not doi:
            continue
        r["doi"] = doi
        r["is_batch_extracted"] = r["paper_id"] in extracted_pids
        r["sample_count"] = sample_counts.get(r["paper_id"], 0)
        r["measurement_count"] = meas_counts.get(r["paper_id"], 0)
        by_doi[doi] = r

    priority_dois = (
        [normalize_doi(x) for x in PRIORITY_DOIS_PATH.read_text(encoding="utf-8").split() if normalize_doi(x)]
        if PRIORITY_DOIS_PATH.exists()
        else []
    )
    priority_set = set(priority_dois)
    for r in by_doi.values():
        r["is_priority"] = r["doi"] in priority_set

    if include_priority_extras:
        for idx, doi in enumerate(priority_dois, start=1):
            if doi in by_doi:
                continue
            cr = load_crossref_cache(doi)
            if not cr:
                continue
            title_list = cr.get("title") or [""]
            container = cr.get("container-title") or [""]
            pub_parts = (cr.get("published") or cr.get("issued") or {}).get("date-parts", [[None]])[0]
            pub_year = pub_parts[0] if pub_parts else None
            by_doi[doi] = {
                "paper_id": f"R{idx}",
                "doi": doi,
                "title": clean_xml(title_list[0]),
                "authors": "",
                "journal": clean_xml(container[0]),
                "pub_year": pub_year,
                "pub_date": str(pub_year or ""),
                "volume": clean_xml(cr.get("volume")),
                "issue": clean_xml(cr.get("issue")),
                "pages": clean_xml(cr.get("page") or cr.get("article-number")),
                "abstract": "",
                "cited_by_count": cr.get("is-referenced-by-count"),
                "era_category": "recent_2021_2026" if (pub_year and int(pub_year) >= 2021) else "historical_other",
                "material_form_primary": "review",
                "modification_tags": "",
                "curation_status": "metadata_only",
                "pdf_path": None,
                "notes_path": None,
                "is_batch_extracted": False,
                "sample_count": 0,
                "measurement_count": 0,
                "is_priority": True,
            }

    return list(by_doi.values())


def export_zotero_rdf(
    db_path: Path = DEFAULT_DB_PATH,
    export_dir: Path = DEFAULT_EXPORT_DIR,
    only_with_pdf: bool = False,
    skip_existing_in_zotero: bool = True,
    wrap_root_collection: bool = False,
) -> dict[str, Any]:
    export_dir.mkdir(parents=True, exist_ok=True)
    files_dir = export_dir / "files"
    if files_dir.exists():
        shutil.rmtree(files_dir)
    files_dir.mkdir(parents=True, exist_ok=True)

    existing_zotero_dois = read_existing_zotero_dois() if skip_existing_in_zotero else set()
    all_papers = load_all_papers(db_path, include_priority_extras=True)

    # Collection buckets (ordered cleanly for Zotero sidebar)
    collection_defs = [
        ("col_pdf_bulk",      "01-已有全文-块体 (Bulk)"),
        ("col_pdf_composite", "02-已有全文-复合材料 (Composite)"),
        ("col_pdf_thinfilm",  "03-已有全文-薄膜与柔性 (Thin Film)"),
        ("col_pdf_other",     "04-已有全文-综述与参考"),
        ("col_batch1",        "05-Batch1已抽取待复核 (含笔记)"),
        ("col_priority",      "06-重点补充题录 (Priority)"),
        ("col_meta_classic",  "07-待获取全文-奠基经典 (<=2020)"),
        ("col_meta_bulk",     "08-待获取全文-2021-2026块体"),
        ("col_meta_comp",     "09-待获取全文-2021-2026复合材料"),
        ("col_meta_film",     "10-待获取全文-2021-2026薄膜与柔性"),
        ("col_meta_other",    "11-待获取全文-其他与早期文献"),
    ]
    col_members: dict[str, list[str]] = {cid: [] for cid, _ in collection_defs}

    root_el = ET.Element(qn("rdf", "RDF"))
    exported_count = 0
    skipped_existing = 0
    pdf_attached = 0
    notes_attached = 0

    for idx, p in enumerate(all_papers, start=1):
        doi = p["doi"]
        if doi in existing_zotero_dois:
            skipped_existing += 1
            continue

        pdf_rel = clean_xml(p.get("pdf_path"))
        pdf_abs = (PROJECT_ROOT / pdf_rel) if pdf_rel else None
        has_pdf = bool(pdf_abs and pdf_abs.is_file())
        if only_with_pdf and not has_pdf:
            continue

        item_uri = f"#item_{idx}"
        cr_cache = load_crossref_cache(doi)

        # Journal Article node
        art = ET.SubElement(root_el, qn("bib", "Article"), {qn("rdf", "about"): item_uri})
        ET.SubElement(art, qn("z", "itemType")).text = "journalArticle"

        # Journal container (<dcterms:isPartOf><bib:Journal>...)
        journal_name = clean_xml(p.get("journal"))
        if not journal_name and cr_cache and cr_cache.get("container-title"):
            journal_name = clean_xml(cr_cache["container-title"][0])
        volume = clean_xml(p.get("volume")) or (clean_xml(cr_cache.get("volume")) if cr_cache else "")
        issue = clean_xml(p.get("issue")) or (clean_xml(cr_cache.get("issue")) if cr_cache else "")

        if journal_name or volume or issue:
            is_part = ET.SubElement(art, qn("dcterms", "isPartOf"))
            j_el = ET.SubElement(is_part, qn("bib", "Journal"))
            if journal_name:
                ET.SubElement(j_el, qn("dc", "title")).text = journal_name
            if volume:
                ET.SubElement(j_el, qn("prism", "volume")).text = volume
            if issue:
                ET.SubElement(j_el, qn("prism", "number")).text = issue

        # Authors
        authors = parse_authors(p.get("authors") or "", crossref_cache=cr_cache)
        if authors:
            bib_authors = ET.SubElement(art, qn("bib", "authors"))
            seq = ET.SubElement(bib_authors, qn("rdf", "Seq"))
            for surname, given in authors:
                li = ET.SubElement(seq, qn("rdf", "li"))
                person = ET.SubElement(li, qn("foaf", "Person"))
                ET.SubElement(person, qn("foaf", "surname")).text = surname
                if given:
                    ET.SubElement(person, qn("foaf", "givenName")).text = given

        # Title, Date, Pages, DOI, URL, Abstract
        ET.SubElement(art, qn("dc", "title")).text = clean_xml(p.get("title")) or doi
        pub_date = clean_xml(p.get("pub_date")) or clean_xml(p.get("pub_year"))
        if pub_date:
            ET.SubElement(art, qn("dc", "date")).text = pub_date
        pages = clean_xml(p.get("pages"))
        if pages:
            ET.SubElement(art, qn("bib", "pages")).text = pages

        # Explicit DOI on article + URL
        ET.SubElement(art, qn("dc", "identifier")).text = f"DOI {doi}"
        url_id = ET.SubElement(art, qn("dc", "identifier"))
        uri_el = ET.SubElement(url_id, qn("dcterms", "URI"))
        ET.SubElement(uri_el, qn("rdf", "value")).text = f"https://doi.org/{doi}"

        abstract = clean_xml(p.get("abstract"))
        if abstract:
            ET.SubElement(art, qn("dcterms", "abstract")).text = abstract

        # Extra field (dc:description for Zotero RDF) -> full traceability back to SQLite DB
        extra_lines = [
            f"BST_Paper_ID: {p.get('paper_id')}",
            f"Era: {p.get('era_category')}",
            f"Material_Form: {p.get('material_form_primary')}",
            f"Curation_Status: {p.get('curation_status')}",
        ]
        if p.get("cited_by_count") is not None and str(p.get("cited_by_count")) not in ("", "None", "nan"):
            extra_lines.append(f"Cited_By: {p.get('cited_by_count')}")
        if p["is_batch_extracted"]:
            extra_lines.append(
                f"Extracted_DB_Records: {p['sample_count']} samples, {p['measurement_count']} measurements (in_review)"
            )
        ET.SubElement(art, qn("dc", "description")).text = "\n".join(extra_lines)

        # Structured Tags
        tags = ["P型碲化铋综述"]
        form = clean_xml(p.get("material_form_primary")) or "unclassified"
        if form in FORM_TAG_CN:
            tags.append(FORM_TAG_CN[form])
        era = clean_xml(p.get("era_category"))
        if era == "recent_2021_2026":
            tags.append("年代:2021-2026")
        elif era == "foundational_classic":
            tags.append("年代:奠基经典")
        else:
            tags.append("年代:早期相关")

        if has_pdf:
            tags.append("状态:已有全文PDF")
        else:
            tags.append("状态:待获取全文")
        if p["is_batch_extracted"]:
            tags.append("状态:Batch1已抽取-in_review")
        if p.get("is_priority"):
            tags.append("重点文献")

        for mt in clean_xml(p.get("modification_tags")).split(";"):
            mt = mt.strip()
            if mt in MOD_TAG_CN:
                tags.append(MOD_TAG_CN[mt])

        for t in dict.fromkeys(tags):
            ET.SubElement(art, qn("dc", "subject")).text = t

        # Local PDF attachment via ASCII-safe symlink inside files/
        if has_pdf and pdf_abs is not None:
            att_uri = f"#att_{idx}"
            safe_slug = re.sub(r"[^A-Za-z0-9._-]+", "_", doi)
            sym_name = f"{idx:03d}_{safe_slug}.pdf"
            sym_path = files_dir / sym_name
            rel_target = os.path.relpath(pdf_abs.resolve(), files_dir.resolve())
            sym_path.symlink_to(rel_target)

            ET.SubElement(art, qn("link", "link"), {qn("rdf", "resource"): att_uri})
            att_el = ET.SubElement(root_el, qn("z", "Attachment"), {qn("rdf", "about"): att_uri})
            ET.SubElement(att_el, qn("z", "itemType")).text = "attachment"
            ET.SubElement(att_el, qn("z", "path"), {qn("rdf", "resource"): f"files/{sym_name}"})
            ET.SubElement(att_el, qn("dc", "title")).text = pdf_abs.name
            ET.SubElement(att_el, qn("link", "type")).text = "application/pdf"
            pdf_attached += 1

        # Markdown reading note -> Zotero Child Note (<bib:Memo>)
        notes_rel = clean_xml(p.get("notes_path"))
        if notes_rel:
            notes_abs = PROJECT_ROOT / notes_rel
            if notes_abs.is_file():
                note_uri = f"#note_{idx}"
                ET.SubElement(art, qn("dcterms", "isReferencedBy"), {qn("rdf", "resource"): note_uri})
                memo = ET.SubElement(root_el, qn("bib", "Memo"), {qn("rdf", "about"): note_uri})
                ET.SubElement(memo, qn("rdf", "value")).text = markdown_note_to_html(
                    notes_abs.read_text(encoding="utf-8")
                )
                notes_attached += 1

        # Assign to primary subcollection + cross-cutting subcollections (no item duplication!)
        if has_pdf:
            if form == "bulk":
                col_members["col_pdf_bulk"].append(item_uri)
            elif form == "composite":
                col_members["col_pdf_composite"].append(item_uri)
            elif form in ("thin_film", "device_or_flexible"):
                col_members["col_pdf_thinfilm"].append(item_uri)
            else:
                col_members["col_pdf_other"].append(item_uri)
        else:
            if era == "foundational_classic":
                col_members["col_meta_classic"].append(item_uri)
            elif era == "recent_2021_2026" and form == "bulk":
                col_members["col_meta_bulk"].append(item_uri)
            elif era == "recent_2021_2026" and form == "composite":
                col_members["col_meta_comp"].append(item_uri)
            elif era == "recent_2021_2026" and form in ("thin_film", "device_or_flexible"):
                col_members["col_meta_film"].append(item_uri)
            else:
                col_members["col_meta_other"].append(item_uri)

        if p["is_batch_extracted"]:
            col_members["col_batch1"].append(item_uri)
        if p.get("is_priority"):
            col_members["col_priority"].append(item_uri)

        exported_count += 1

    # Emit non-empty subcollections.
    # By default, emit them as top-level collections inside '01E-P型碲化铋综述.rdf' so Zotero's
    # default "Place imported collections and items into new collection" option creates a single
    # '01E-P型碲化铋综述' folder containing all items and the 11 subcollections with no double nesting.
    root_col = None
    if wrap_root_collection:
        root_col = ET.SubElement(root_el, qn("z", "Collection"), {qn("rdf", "about"): "#col_root"})
        ET.SubElement(root_col, qn("dc", "title")).text = "01E-P型碲化铋综述"

    collection_counts: dict[str, int] = {}
    for cid, cname in collection_defs:
        members = col_members[cid]
        if not members:
            continue
        collection_counts[cname] = len(members)
        if root_col is not None:
            ET.SubElement(root_col, qn("dcterms", "hasPart"), {qn("rdf", "resource"): f"#{cid}"})
        sub_el = ET.SubElement(root_el, qn("z", "Collection"), {qn("rdf", "about"): f"#{cid}"})
        ET.SubElement(sub_el, qn("dc", "title")).text = cname
        for m_uri in members:
            ET.SubElement(sub_el, qn("dcterms", "hasPart"), {qn("rdf", "resource"): m_uri})

    ET.indent(root_el, space="  ")
    rdf_path = export_dir / "01E-P型碲化铋综述.rdf"
    tree = ET.ElementTree(root_el)
    tree.write(rdf_path, encoding="utf-8", xml_declaration=True)

    # Validate well-formedness by parsing back
    ET.parse(rdf_path)

    return {
        "rdf_path": str(rdf_path),
        "files_dir": str(files_dir),
        "exported_items": exported_count,
        "skipped_existing_in_zotero": skipped_existing,
        "pdf_attachments_linked": pdf_attached,
        "child_notes_embedded": notes_attached,
        "collections": collection_counts,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Export BST review library to a Zotero RDF package.")
    parser.add_argument("--db-path", type=Path, default=DEFAULT_DB_PATH)
    parser.add_argument("--export-dir", type=Path, default=DEFAULT_EXPORT_DIR)
    parser.add_argument("--only-with-pdf", action="store_true", help="Export only items that have local PDFs.")
    parser.add_argument(
        "--include-existing-zotero",
        action="store_true",
        help="Do not filter out DOIs already present in ~/Zotero/zotero.sqlite.",
    )
    parser.add_argument(
        "--wrap-root-collection",
        action="store_true",
        help="Wrap subcollections inside an explicit '01E-P型碲化铋综述' root collection (use when unchecking Zotero's new-collection option).",
    )
    args = parser.parse_args()

    summary = export_zotero_rdf(
        db_path=args.db_path,
        export_dir=args.export_dir,
        only_with_pdf=args.only_with_pdf,
        skip_existing_in_zotero=not args.include_existing_zotero,
        wrap_root_collection=args.wrap_root_collection,
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
