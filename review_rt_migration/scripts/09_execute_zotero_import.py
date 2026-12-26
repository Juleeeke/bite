#!/usr/bin/env python3
"""Idempotently update Zotero items & upload 84 unique ScienceDirect PDFs via official Local Write API."""
import hashlib
import json
import os
import requests

ZOT = "http://127.0.0.1:23119/api"
KEY_CACHE = "review_rt_migration/data/interim/.zotero_local_key"
PLAN_PATH = "review_rt_migration/data/interim/zotero_sd_import_plan.json"

s = requests.Session()
s.trust_env = False

OVERRIDE_DEST = {
    "10.1016/s0025-5408(96)00149-3": "XDXX3G4X",
    "10.1016/j.mseb.2005.01.002": "XDXX3G4X",
    "10.1016/j.jallcom.2018.06.026": "XDXX3G4X",
    "10.1016/j.jmat.2021.03.003": "XDXX3G4X",
    "10.1016/j.actamat.2021.117058": "XDXX3G4X",
    "10.1016/j.nanoen.2023.108176": "XDXX3G4X",
    "10.1016/j.mtphys.2023.101200": "XDXX3G4X",
    "10.1016/j.scib.2024.04.034": "XDXX3G4X",
    "10.1016/j.actamat.2025.121064": "XDXX3G4X",
    "10.1016/j.isci.2020.101340": "XDXX3G4X",
    "10.1016/j.isci.2026.115544": "XDXX3G4X",
    "10.1016/j.jeurceramsoc.2026.118141": "MA65U5EJ",
    "10.1016/j.cej.2023.141450": "J6AUFGE7",
    "10.1016/j.jmat.2020.02.004": "J6AUFGE7",
    "10.1016/j.jmat.2022.10.002": "J6AUFGE7",
    "10.1016/j.jallcom.2024.175101": "J6AUFGE7",
    "10.1016/j.rser.2013.12.030": "TPQAFG75",
    "10.1016/j.apenergy.2014.01.065": "TPQAFG75",
    "10.1016/j.envdev.2021.100640": "TPQAFG75",
    "10.1016/j.jmat.2019.04.004": "TPQAFG75",
    "10.1016/j.matchemphys.2022.126813": "TPQAFG75",
    "10.1016/j.jallcom.2022.167537": "TPQAFG75",
    "10.1016/j.enconman.2023.117669": "TPQAFG75",
    "10.1016/j.joule.2021.03.017": "TPQAFG75",
    "10.1016/j.joule.2021.11.008": "TPQAFG75",
}

ROOT_KEY = "3QEP6H35"
WAIT_KEYS = {"INZEACDK", "D48PIQ2N", "XDFT5CWG", "3BQH84QI", "CNUJKVFD"}


def fetch_zotero_state():
    items = []
    while True:
        r = s.get(f"{ZOT}/users/0/items?limit=100&start={len(items)}", timeout=15)
        r.raise_for_status()
        server_id = r.headers["Zotero-Server-ID"]
        page = r.json()
        if not page:
            break
        items.extend(page)
        if len(page) < 100:
            break
    by_doi = {}
    children = {}
    for it in items:
        d = it["data"]
        if d.get("parentItem"):
            children.setdefault(d["parentItem"], []).append(d)
        doi = (d.get("DOI") or "").lower().strip()
        if doi:
            by_doi.setdefault(doi, []).append(d)
    return server_id, by_doi, children


def get_auth_key(server_id, force=False):
    if not force and os.path.exists(KEY_CACHE):
        k = open(KEY_CACHE).read().strip()
        if k:
            return k
    print("Requesting persistent Zotero local API key — please click '始终允许 / Always Allow' in Zotero popup...")
    r = s.post(
        f"{ZOT}/local/authorize",
        headers={"Zotero-API-Version": "3", "Zotero-Server-ID": server_id},
        json={"appName": "BST Literature Zotero Importer (Batch)"},
        timeout=180,
    )
    r.raise_for_status()
    data = r.json()
    key = data["key"]
    if not data.get("remember"):
        print("  [WARN] Single-use key granted (only 1 write request allowed). If >1 write needed, please select '始终允许 / Always Allow'.")
    else:
        with open(KEY_CACHE, "w") as f:
            f.write(key)
        os.chmod(KEY_CACHE, 0o600)
    return key


def zwrite(method, path, api_key, server_id, **kwargs):
    headers = kwargs.pop("headers", {})
    headers.update({
        "Zotero-API-Version": "3",
        "Zotero-API-Key": api_key,
        "Zotero-Server-ID": server_id,
    })
    r = s.request(method, f"{ZOT}{path}", headers=headers, timeout=60, **kwargs)
    if r.status_code == 401:
        raise PermissionError("401 Unauthorized (single-use key consumed or invalid; please grant 'Always Allow')")
    return r


def upload_pdf_to_attachment(att_key, fpath, api_key, server_id):
    fname = os.path.basename(fpath)
    raw = open(fpath, "rb").read()
    md5 = hashlib.md5(raw).hexdigest()
    fsize = len(raw)
    mtime_ms = int(os.path.getmtime(fpath) * 1000)

    r1 = zwrite(
        "POST",
        f"/users/0/items/{att_key}/file",
        api_key,
        server_id,
        headers={"If-None-Match": "*", "Content-Type": "application/x-www-form-urlencoded"},
        data={
            "md5": md5,
            "filename": fname,
            "filesize": str(fsize),
            "mtime": str(mtime_ms),
            "contentType": "application/pdf",
        },
    )
    if r1.status_code not in (200, 204):
        raise RuntimeError(f"Authorize upload failed ({r1.status_code}): {r1.text}")
    info = r1.json()
    if info.get("exists") == 1:
        return "exists"

    r2 = s.post(info["url"], data=raw, headers={"Content-Type": info.get("contentType", "application/pdf")}, timeout=60)
    if r2.status_code not in (200, 201, 204):
        raise RuntimeError(f"Upload bytes failed ({r2.status_code}): {r2.text}")

    r3 = zwrite(
        "POST",
        f"/users/0/items/{att_key}/file",
        api_key,
        server_id,
        headers={"If-None-Match": "*", "Content-Type": "application/x-www-form-urlencoded"},
        data={"upload": info["uploadKey"]},
    )
    if r3.status_code not in (200, 204):
        raise RuntimeError(f"Register upload failed ({r3.status_code}): {r3.text}")
    return "uploaded"


def main():
    plan = json.load(open(PLAN_PATH))
    server_id, by_doi, children = fetch_zotero_state()

    # Check how many items still need creation, patching, or PDF upload
    to_create = [nc for nc in plan["new_create"] if nc["doi"] not in by_doi]
    print(f"Live Zotero check: {len(by_doi)} DOIs already in Zotero; {len(to_create)} new DOIs still to create.")

    api_key = get_auth_key(server_id)

    created_items = 0
    if to_create:
        for i in range(0, len(to_create), 25):
            batch = to_create[i:i+25]
            payload = []
            for nc in batch:
                dest = OVERRIDE_DEST.get(nc["doi"], nc["dest_col"])
                payload.append({
                    "itemType": "journalArticle",
                    "title": nc["title"],
                    "creators": nc["creators"],
                    "publicationTitle": nc["journal"],
                    "date": nc["year"],
                    "volume": nc["volume"],
                    "issue": nc["issue"],
                    "pages": nc["pages"],
                    "DOI": nc["doi"],
                    "url": f"https://doi.org/{nc['doi']}",
                    "abstractNote": nc["abstract"],
                    "collections": [ROOT_KEY, dest],
                    "tags": [{"tag": "状态:已有全文PDF"}, {"tag": "来源:ScienceDirect补充"}],
                    "extra": "Curation_Status: pdf_acquired",
                })
            r = zwrite("POST", "/users/0/items", api_key, server_id, json=payload)
            if r.status_code not in (200, 201):
                raise RuntimeError(f"Create items failed ({r.status_code}): {r.text}")
            created_items += len(r.json().get("success", {}))
        server_id, by_doi, children = fetch_zotero_state()
        print(f"Created {created_items} new journalArticle items.")

    # Update existing 59 items' collections & tags
    patched_items = 0
    for ex in plan["existing_attach"]:
        cands = by_doi.get(ex["doi"], [])
        if not cands:
            continue
        zd = next((c for c in cands if ROOT_KEY in c.get("collections", [])), cands[0])
        cur_cols = zd.get("collections", [])
        new_cols = list(dict.fromkeys([c for c in cur_cols if c not in WAIT_KEYS] + [ROOT_KEY, ex["dest_col"]]))
        old_tags = zd.get("tags", [])
        new_tags = [t for t in old_tags if t.get("tag") != "状态:待获取全文"]
        if not any(t.get("tag") == "状态:已有全文PDF" for t in new_tags):
            new_tags.append({"tag": "状态:已有全文PDF"})
        old_extra = zd.get("extra") or ""
        new_extra = "\n".join(
            "Curation_Status: pdf_acquired" if line == "Curation_Status: metadata_only" else line
            for line in old_extra.split("\n")
        ) if old_extra else "Curation_Status: pdf_acquired"

        patch = {}
        if set(new_cols) != set(cur_cols):
            patch["collections"] = new_cols
        if new_tags != old_tags:
            patch["tags"] = new_tags
        if new_extra != old_extra:
            patch["extra"] = new_extra
        if patch:
            r = zwrite(
                "PATCH",
                f"/users/0/items/{zd['key']}",
                api_key,
                server_id,
                headers={"If-Unmodified-Since-Version": str(zd["version"])},
                json=patch,
            )
            if r.status_code not in (200, 204):
                print(f"  [WARN] patch {zd['key']} ({ex['doi']}): {r.status_code} {r.text}")
            else:
                patched_items += 1
    print(f"Updated collections/tags on {patched_items} existing items.")

    # Attach & upload all 84 PDFs that don't yet have a PDF attachment
    all_entries = plan["existing_attach"] + plan["new_create"]
    targets = []
    skipped_existing_pdf = 0
    for entry in all_entries:
        doi = entry["doi"]
        cands = by_doi.get(doi, [])
        if not cands:
            raise RuntimeError(f"Parent item missing for {doi}")
        zd = next((c for c in cands if ROOT_KEY in c.get("collections", [])), cands[0])
        kids = children.get(zd["key"], [])
        if any(k.get("contentType") == "application/pdf" for k in kids):
            skipped_existing_pdf += 1
            continue
        targets.append((zd["key"], doi, entry["path"]))

    print(f"PDF attachments to create & upload: {len(targets)} (already attached: {skipped_existing_pdf})")
    attached_pdfs = 0
    for parent_key, doi, fpath in targets:
        fname = os.path.basename(fpath)
        att_payload = [{
            "itemType": "attachment",
            "parentItem": parent_key,
            "linkMode": "imported_file",
            "title": fname,
            "contentType": "application/pdf",
            "filename": fname,
        }]
        r = zwrite("POST", "/users/0/items", api_key, server_id, json=att_payload)
        if r.status_code not in (200, 201):
            raise RuntimeError(f"Create attachment failed for {doi}: {r.status_code} {r.text}")
        att_key = r.json()["success"]["0"]
        status = upload_pdf_to_attachment(att_key, fpath, api_key, server_id)
        attached_pdfs += 1
        if attached_pdfs % 10 == 0 or attached_pdfs == len(targets):
            print(f"  Uploaded PDF {attached_pdfs}/{len(targets)}: {doi} -> {att_key} ({status})")

    print(f"\nALL DONE! created_items={created_items}, patched_items={patched_items}, attached_pdfs={attached_pdfs}, skipped_existing_pdf={skipped_existing_pdf}")


if __name__ == "__main__":
    main()
