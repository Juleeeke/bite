#!/usr/bin/env python3
"""Directly sync the BST thermoelectric review library to Zotero via official Web API v3.

Safety & idempotency guarantees:
- Uses Zotero's official REST Web API v3 (never writes to ~/Zotero/zotero.sqlite directly),
  keeping Zotero Cloud Sync 100% consistent.
- Reads credentials strictly from the ZOTERO_API_KEY environment variable (never stored on disk).
- Auto-discovers userID via GET /keys/{key}.
- Idempotently finds or creates '01E-P型碲化铋综述' under the populated '01-热电材料' collection
  (default parent key CSDPZWGC) and all 11 ordered subcollections.
- Deduplicates against all existing cloud items by normalized DOI.
- Links existing project PDFs as Zotero 'linked_file' child attachments (zero cloud storage quota used)
  and embeds all 5 Markdown reading notes as HTML child notes.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from bst_review.config import DEFAULT_DB_PATH, PROJECT_ROOT
from bst_review.literature.clients import normalize_doi

LOCALIZATION_DIR = PROJECT_ROOT / "data" / "localization"
DEFAULT_PARENT_COLLECTION_KEY = "CSDPZWGC"  # Populated '01-热电材料'
ROOT_COLLECTION_NAME = "01E-P型碲化铋综述"

COLLECTION_DEFS = [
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


def _load_rdf_helpers():
    script_path = Path(__file__).resolve().parent / "export_zotero_rdf.py"
    spec = importlib.util.spec_from_file_location("export_zotero_rdf", script_path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class ZoteroAPIClient:
    BASE_URL = "https://api.zotero.org"

    def __init__(self, api_key: str, user_id: int | None = None) -> None:
        self.api_key = api_key.strip().rstrip("\\")
        self.headers = {
            "Zotero-API-Version": "3",
            "Zotero-API-Key": self.api_key,
            "Content-Type": "application/json",
            "User-Agent": "BST-Thermoelectric-Review-Sync/1.0",
        }
        if user_id is None:
            info = self.get_json(f"/keys/{urllib.parse.quote(self.api_key)}")
            self.user_id = int(info["userID"])
            self.username = info.get("username", "")
            self.access = info.get("access", {})
        else:
            self.user_id = int(user_id)
            self.username = ""
            self.access = {}

    def _request(self, method: str, path: str, payload: Any = None) -> tuple[Any, dict[str, str]]:
        url = f"{self.BASE_URL}{path}"
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None

        for attempt in range(5):
            req = urllib.request.Request(url, data=data, headers=self.headers, method=method)
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    body = resp.read().decode("utf-8")
                    hdrs = {k.lower(): v for k, v in resp.headers.items()}
                    backoff = hdrs.get("backoff")
                    if backoff:
                        time.sleep(float(backoff))
                    return (json.loads(body) if body else None), hdrs
            except urllib.error.HTTPError as exc:
                err_body = exc.read().decode("utf-8", errors="replace")
                if exc.code in (429, 500, 502, 503, 504) and attempt < 4:
                    retry_after = float(exc.headers.get("Retry-After") or (2 ** (attempt + 1)))
                    time.sleep(retry_after)
                    continue
                raise RuntimeError(f"Zotero API {method} {path} failed ({exc.code}): {err_body}") from exc

        raise RuntimeError(f"Zotero API {method} {path} exhausted retries")

    def get_json(self, path: str) -> Any:
        data, _ = self._request("GET", path)
        return data

    def get_paginated(self, path: str, limit: int = 100) -> list[dict[str, Any]]:
        results: list[dict[str, Any]] = []
        start = 0
        sep = "&" if "?" in path else "?"
        while True:
            page, hdrs = self._request("GET", f"{path}{sep}limit={limit}&start={start}")
            if not page:
                break
            results.extend(page)
            total = int(hdrs.get("total-results", len(results)))
            start += len(page)
            if start >= total:
                break
        return results

    def create_collections(self, collections: list[dict[str, Any]]) -> dict[str, Any]:
        data, _ = self._request("POST", f"/users/{self.user_id}/collections", collections)
        return data

    def create_items(self, items: list[dict[str, Any]]) -> dict[str, Any]:
        data, _ = self._request("POST", f"/users/{self.user_id}/items", items)
        return data


def assign_subcollection_ids(paper: dict[str, Any], has_pdf: bool, clean_xml) -> list[str]:
    form = clean_xml(paper.get("material_form_primary")) or "unclassified"
    era = clean_xml(paper.get("era_category"))
    cids: list[str] = []
    if has_pdf:
        if paper.get("is_priority"):
            cids.append("col_pdf_other")
        elif form == "bulk":
            cids.append("col_pdf_bulk")
        elif form == "composite":
            cids.append("col_pdf_composite")
        elif form in ("thin_film", "device_or_flexible"):
            cids.append("col_pdf_thinfilm")
        else:
            cids.append("col_pdf_other")
    else:
        if era == "foundational_classic":
            cids.append("col_meta_classic")
        elif era == "recent_2021_2026" and form == "bulk":
            cids.append("col_meta_bulk")
        elif era == "recent_2021_2026" and form == "composite":
            cids.append("col_meta_comp")
        elif era == "recent_2021_2026" and form in ("thin_film", "device_or_flexible"):
            cids.append("col_meta_film")
        else:
            cids.append("col_meta_other")

    if paper.get("is_batch_extracted"):
        cids.append("col_batch1")
    if paper.get("is_priority"):
        cids.append("col_priority")
    return cids


def status_patch(data, root_key, destinations, waiting, status):
    """Versioned, partial update for existing project records only."""
    original = data.get("collections", [])
    if root_key not in original or not data.get("version"):
        return None
    collections = list(dict.fromkeys([k for k in original if k not in waiting] + destinations))
    tags = [t for t in data.get("tags", []) if t.get("tag") != "状态:待获取全文"]
    if not any(t.get("tag") == "状态:已有全文PDF" for t in tags):
        tags.append({"tag": "状态:已有全文PDF"})
    old_extra = data.get("extra", "")
    extra = "\n".join(
        f"Curation_Status: {status}" if line == "Curation_Status: metadata_only" else line
        for line in old_extra.split("\n")
    )
    changes = {"collections": collections, "tags": tags, "extra": extra}
    patch = {k: v for k, v in changes.items() if data.get(k, "") != v}
    return {"key": data["key"], "version": data["version"], **patch} if patch else None


def build_article_payload(
    paper: dict[str, Any],
    collection_keys: list[str],
    has_pdf: bool,
    helpers: Any,
) -> dict[str, Any]:
    clean_xml = helpers.clean_xml
    doi = paper["doi"]
    cr_cache = helpers.load_crossref_cache(doi)

    journal_name = clean_xml(paper.get("journal"))
    if not journal_name and cr_cache and cr_cache.get("container-title"):
        journal_name = clean_xml(cr_cache["container-title"][0])
    volume = clean_xml(paper.get("volume")) or (clean_xml(cr_cache.get("volume")) if cr_cache else "")
    issue = clean_xml(paper.get("issue")) or (clean_xml(cr_cache.get("issue")) if cr_cache else "")
    pages = clean_xml(paper.get("pages"))
    pub_date = clean_xml(paper.get("pub_date")) or clean_xml(paper.get("pub_year"))
    abstract = clean_xml(paper.get("abstract"))
    title = clean_xml(paper.get("title")) or doi

    creators = []
    for surname, given in helpers.parse_authors(paper.get("authors") or "", crossref_cache=cr_cache):
        if given:
            creators.append({"creatorType": "author", "firstName": given, "lastName": surname})
        else:
            creators.append({"creatorType": "author", "name": surname})

    extra_lines = [
        f"BST_Paper_ID: {paper.get('paper_id')}",
        f"Era: {paper.get('era_category')}",
        f"Material_Form: {paper.get('material_form_primary')}",
        f"Curation_Status: {paper.get('curation_status')}",
    ]
    if paper.get("cited_by_count") is not None and str(paper.get("cited_by_count")) not in ("", "None", "nan"):
        extra_lines.append(f"Cited_By: {paper.get('cited_by_count')}")
    if paper.get("is_batch_extracted"):
        extra_lines.append(
            f"Extracted_DB_Records: {paper['sample_count']} samples, {paper['measurement_count']} measurements (in_review)"
        )

    tags = ["P型碲化铋综述"]
    form = clean_xml(paper.get("material_form_primary")) or "unclassified"
    if form in helpers.FORM_TAG_CN:
        tags.append(helpers.FORM_TAG_CN[form])
    era = clean_xml(paper.get("era_category"))
    if era == "recent_2021_2026":
        tags.append("年代:2021-2026")
    elif era == "foundational_classic":
        tags.append("年代:奠基经典")
    else:
        tags.append("年代:早期相关")

    tags.append("状态:已有全文PDF" if has_pdf else "状态:待获取全文")
    if paper.get("is_batch_extracted"):
        tags.append("状态:Batch1已抽取-in_review")
    if paper.get("is_priority"):
        tags.append("重点文献")

    for mt in clean_xml(paper.get("modification_tags")).split(";"):
        mt = mt.strip()
        if mt in helpers.MOD_TAG_CN:
            tags.append(helpers.MOD_TAG_CN[mt])

    return {
        "itemType": "journalArticle",
        "title": title,
        "creators": creators,
        "abstractNote": abstract,
        "publicationTitle": journal_name,
        "date": pub_date,
        "volume": volume,
        "issue": issue,
        "pages": pages,
        "DOI": doi,
        "url": f"https://doi.org/{doi}",
        "extra": "\n".join(extra_lines),
        "tags": [{"tag": t} for t in dict.fromkeys(tags)],
        "collections": list(dict.fromkeys(collection_keys)),
    }


def sync_to_zotero(
    api_key: str,
    db_path: Path = DEFAULT_DB_PATH,
    parent_collection_key: str | None = DEFAULT_PARENT_COLLECTION_KEY,
    dry_run: bool = False,
) -> dict[str, Any]:
    helpers = _load_rdf_helpers()
    client = ZoteroAPIClient(api_key=api_key)

    user_access = client.access.get("user", {})
    if user_access and (not user_access.get("write") or not user_access.get("library")):
        raise PermissionError(f"API key lacks required library/write access: {client.access}")

    # 1. Inspect existing collections
    all_collections = client.get_paginated(f"/users/{client.user_id}/collections")
    col_by_key = {c["key"]: c for c in all_collections}
    if parent_collection_key and parent_collection_key not in col_by_key:
        parent_collection_key = None

    # Find or create root collection '01E-P型碲化铋综述'
    root_key = None
    for c in all_collections:
        d = c["data"]
        if d.get("name") == ROOT_COLLECTION_NAME and (
            (parent_collection_key and d.get("parentCollection") == parent_collection_key)
            or (not parent_collection_key and not d.get("parentCollection"))
        ):
            root_key = c["key"]
            break

    created_collections = 0
    if root_key is None:
        if dry_run:
            root_key = "DRYRUN_ROOT"
        else:
            payload = [{"name": ROOT_COLLECTION_NAME, "parentCollection": parent_collection_key or False}]
            resp = client.create_collections(payload)
            if resp.get("failed"):
                raise RuntimeError(f"Failed creating root collection: {resp['failed']}")
            root_key = resp["successful"]["0"]["key"]
            created_collections += 1

    # Find or create all 11 subcollections under root_key
    existing_subcols = {
        c["data"]["name"]: c["key"]
        for c in all_collections
        if c["data"].get("parentCollection") == root_key
    }
    cid_to_zkey: dict[str, str] = {}
    to_create_subcols: list[tuple[str, str]] = []
    for cid, cname in COLLECTION_DEFS:
        if cname in existing_subcols:
            cid_to_zkey[cid] = existing_subcols[cname]
        else:
            to_create_subcols.append((cid, cname))

    if to_create_subcols:
        if dry_run:
            for cid, _ in to_create_subcols:
                cid_to_zkey[cid] = f"DRYRUN_{cid}"
        else:
            payload = [{"name": cname, "parentCollection": root_key} for _, cname in to_create_subcols]
            resp = client.create_collections(payload)
            if resp.get("failed"):
                raise RuntimeError(f"Failed creating subcollections: {resp['failed']}")
            for i, (cid, _) in enumerate(to_create_subcols):
                cid_to_zkey[cid] = resp["successful"][str(i)]["key"]
                created_collections += 1

    # 2. Fetch existing items in Zotero cloud (top-level + children for idempotency)
    existing_items = client.get_paginated(f"/users/{client.user_id}/items")
    doi_to_key: dict[str, str] = {}
    existing_parents = {obj["key"]: obj["data"] for obj in existing_items if obj.get("data", {}).get("DOI")}
    status_updates = []
    existing_child_attachments: set[tuple[str, str]] = set()
    existing_child_notes: set[str] = set()
    for it in existing_items:
        d = it.get("data", {})
        itype = d.get("itemType")
        if itype == "attachment" and d.get("parentItem"):
            existing_child_attachments.add((d["parentItem"], d.get("title", "")))
        elif itype == "note" and d.get("parentItem"):
            existing_child_notes.add(d["parentItem"])
        else:
            norm = normalize_doi(d.get("DOI"))
            if norm:
                doi_to_key[norm] = it["key"]

    # 3. Prepare new journalArticle payloads
    all_papers = helpers.load_all_papers(db_path, include_priority_extras=True)
    new_articles: list[tuple[str, dict[str, Any]]] = []
    skipped_existing = 0

    paper_by_doi: dict[str, dict[str, Any]] = {}
    subcol_counts: dict[str, int] = {cname: 0 for _, cname in COLLECTION_DEFS}
    cid_to_cname = dict(COLLECTION_DEFS)

    for p in all_papers:
        doi = p["doi"]
        paper_by_doi[doi] = p
        pdf_rel = helpers.clean_xml(p.get("pdf_path"))
        pdf_abs = (PROJECT_ROOT / pdf_rel) if pdf_rel else None
        has_pdf = bool(pdf_abs and pdf_abs.is_file())
        cids = assign_subcollection_ids(p, has_pdf=has_pdf, clean_xml=helpers.clean_xml)
        for cid in cids:
            subcol_counts[cid_to_cname[cid]] += 1

        if doi in doi_to_key:
            parent = existing_parents.get(doi_to_key[doi])
            if parent and has_pdf:
                patch = status_patch(
                    parent, root_key, [cid_to_zkey[cid] for cid in cids],
                    {key for cid, key in cid_to_zkey.items() if cid.startswith("col_meta_")},
                    p.get("curation_status") or "pdf_acquired",
                )
                if patch:
                    status_updates.append((doi, patch))
            skipped_existing += 1
            continue

        col_keys = [root_key] + [cid_to_zkey[cid] for cid in cids]
        payload = build_article_payload(p, col_keys, has_pdf=has_pdf, helpers=helpers)
        new_articles.append((doi, payload))

    # 4. Batch-create articles (50 per POST per Zotero API limit)
    created_articles = 0
    failed_articles: list[dict[str, Any]] = []
    if not dry_run:
        for start in range(0, len(new_articles), 50):
            batch = new_articles[start : start + 50]
            resp = client.create_items([payload for _, payload in batch])
            for idx_str, obj in (resp.get("successful") or {}).items():
                doi = batch[int(idx_str)][0]
                doi_to_key[doi] = obj["key"]
                created_articles += 1
            for idx_str, err in (resp.get("failed") or {}).items():
                doi = batch[int(idx_str)][0]
                failed_articles.append({"doi": doi, "error": err})
    else:
        created_articles = len(new_articles)

    # 5. Create child linked_file PDF attachments & HTML child notes
    child_payloads: list[tuple[str, str, dict[str, Any]]] = []
    for doi, p in paper_by_doi.items():
        parent_key = doi_to_key.get(doi)
        if not parent_key and not dry_run:
            continue
        parent_key_eff = parent_key or f"DRYRUN_{doi}"

        pdf_rel = helpers.clean_xml(p.get("pdf_path"))
        if pdf_rel:
            pdf_abs = (PROJECT_ROOT / pdf_rel).resolve()
            if pdf_abs.is_file() and (parent_key_eff, pdf_abs.name) not in existing_child_attachments:
                child_payloads.append(
                    (
                        "attachment",
                        doi,
                        {
                            "itemType": "attachment",
                            "parentItem": parent_key_eff,
                            "linkMode": "linked_file",
                            "title": pdf_abs.name,
                            "path": str(pdf_abs),
                            "contentType": "application/pdf",
                            "tags": [{"tag": "本地PDF"}],
                        },
                    )
                )

        notes_rel = helpers.clean_xml(p.get("notes_path"))
        if notes_rel:
            notes_abs = (PROJECT_ROOT / notes_rel).resolve()
            if notes_abs.is_file() and parent_key_eff not in existing_child_notes:
                note_html = helpers.markdown_note_to_html(notes_abs.read_text(encoding="utf-8"))
                child_payloads.append(
                    (
                        "note",
                        doi,
                        {
                            "itemType": "note",
                            "parentItem": parent_key_eff,
                            "note": note_html,
                            "tags": [{"tag": "精读笔记"}],
                        },
                    )
                )

    created_attachments = 0
    created_notes = 0
    failed_children: list[dict[str, Any]] = []
    if not dry_run:
        for start in range(0, len(child_payloads), 50):
            batch = child_payloads[start : start + 50]
            resp = client.create_items([payload for _, _, payload in batch])
            for idx_str in (resp.get("successful") or {}).keys():
                kind = batch[int(idx_str)][0]
                if kind == "attachment":
                    created_attachments += 1
                else:
                    created_notes += 1
            for idx_str, err in (resp.get("failed") or {}).items():
                kind, doi, _ = batch[int(idx_str)]
                failed_children.append({"kind": kind, "doi": doi, "error": err})
    else:
        created_attachments = sum(1 for k, _, _ in child_payloads if k == "attachment")
        created_notes = sum(1 for k, _, _ in child_payloads if k == "note")

    # Only promote items after the linked file was present or successfully created.
    blocked = {entry["doi"] for entry in failed_children if entry["kind"] == "attachment"}
    patches = [(doi, patch) for doi, patch in status_updates if doi not in blocked]
    updated = 0
    if not dry_run:
        for start in range(0, len(patches), 50):
            batch = patches[start:start + 50]
            response = client.create_items([patch for _, patch in batch])
            updated += len(response.get("successful") or {})
            for idx, error in (response.get("failed") or {}).items():
                failed_articles.append({"doi": batch[int(idx)][0], "error": error})

    report = {
        "planned_status_updates": len(patches),
        "updated_articles": updated,
        "dry_run": dry_run,
        "zotero_user_id": client.user_id,
        "zotero_username": client.username,
        "parent_collection_key": parent_collection_key,
        "root_collection_name": ROOT_COLLECTION_NAME,
        "root_collection_key": root_key,
        "created_collections": created_collections,
        "created_articles": created_articles,
        "skipped_existing_articles": skipped_existing,
        "created_pdf_linked_attachments": created_attachments,
        "created_child_notes": created_notes,
        "failed_articles": failed_articles,
        "failed_children": failed_children,
        "subcollection_counts": subcol_counts,
        "subcollection_keys": {cid_to_cname[cid]: key for cid, key in cid_to_zkey.items()},
    }

    if not dry_run:
        LOCALIZATION_DIR.mkdir(parents=True, exist_ok=True)
        report_path = LOCALIZATION_DIR / "zotero_api_sync_report.json"
        report_path.write_text(
            json.dumps({**report, "doi_to_zotero_key": doi_to_key}, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        report["report_path"] = str(report_path)

    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync BST review library to Zotero via official Web API v3.")
    parser.add_argument("--db-path", type=Path, default=DEFAULT_DB_PATH)
    parser.add_argument(
        "--parent-collection-key",
        default=DEFAULT_PARENT_COLLECTION_KEY,
        help="Zotero parent collection key (default: CSDPZWGC = '01-热电材料'). Pass '' for top-level.",
    )
    parser.add_argument("--dry-run", action="store_true", help="Compute sync plan without writing to Zotero.")
    args = parser.parse_args()

    api_key = os.environ.get("ZOTERO_API_KEY", "").strip()
    if not api_key:
        print("Error: ZOTERO_API_KEY environment variable is required.", file=sys.stderr)
        sys.exit(2)

    parent_key = args.parent_collection_key.strip() or None
    report = sync_to_zotero(
        api_key=api_key,
        db_path=args.db_path,
        parent_collection_key=parent_key,
        dry_run=args.dry_run,
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
