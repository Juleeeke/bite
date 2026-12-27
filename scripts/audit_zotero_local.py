"""Plan or verify local linked PDFs for the existing BST collection. No cloud requests."""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote, urlparse

import requests

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/localization"
PDF = ROOT / "data/raw/pdfs"
ZOT = "http://127.0.0.1:23119/api/users/0/"
session = requests.Session()
session.trust_env = False


def get(route):
    r = session.get(ZOT + route, timeout=15, allow_redirects=False)
    if r.status_code != 200:
        raise RuntimeError(f"Zotero local API returned {r.status_code}")
    return r


def pages(route):
    result = []
    while True:
        page = get(f"{route}?sort=dateAdded&direction=asc&limit=100&start={len(result)}").json()
        result.extend(it["data"] for it in page)
        if len(page) < 100:
            return result


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_rows(path):
    with path.open(encoding="utf-8-sig") as f:
        return {p["doi"].lower(): p for p in csv.DictReader(f)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", action="store_true", help="Save a local pre-change snapshot and Zotero desktop script")
    args = parser.parse_args()
    report = json.loads((OUT / "zotero_api_sync_report.json").read_text())
    root = report["root_collection_key"]
    collections = {c["key"]: c for c in pages("collections")}
    if collections[root]["name"] != "01E-P型碲化铋综述" or collections[root]["parentCollection"] != report["parent_collection_key"]:
        raise ValueError("Unexpected target library")
    cols = {}
    for name, key in report["subcollection_keys"].items():
        if collections[key]["parentCollection"] != root or collections[key]["name"] != name:
            raise ValueError("Unexpected collection " + name)
        cols[int(name[:2])] = key
    wait = {cols[i] for i in range(7, 12)}
    inventory = load_rows(OUT / "inventory.csv")
    papers = load_rows(ROOT / "data/processed/papers.csv")
    priority = set((ROOT / "configs/priority_dois.txt").read_text().split())
    items = pages("items")
    active = [v for v in items if root in v.get("collections", []) and v.get("DOI", "").lower() in inventory]
    by_doi = {v["DOI"].lower(): v for v in active}
    if len(by_doi) != len(active) or by_doi.keys() != inventory.keys():
        raise ValueError("Check duplicate or missing project DOIs before repair")
    children = defaultdict(list)
    for child in items:
        if child.get("parentItem"):
            children[child["parentItem"]].append(child)
    plan, snapshot, rows = [], {}, []
    for doi, obj in by_doi.items():
        key = obj["key"]
        kids = children[key]
        snapshot[doi] = {"key":key, "collections":obj["collections"],"tags":obj["tags"],"extra":obj.get("extra",""),
                         "children":sorted(k["key"] for k in kids), "notes":{k["key"]:hashlib.sha256(k["note"].encode()).hexdigest() for k in kids if k["itemType"]=="note"}}
        r = inventory[doi]
        if not r["pdf"]:
            continue
        p = papers[doi]
        path = (PDF / r["pdf"]).resolve(strict=True)
        if path.parent != PDF or path.suffix.lower() != ".pdf" or (ROOT / p["pdf_path"]).resolve() != path or digest(path) != r["sha256"]:
            raise ValueError("Local file mismatch " + doi)
        linked = []
        for k in kids:
            if k.get("contentType") != "application/pdf":
                continue
            target = k.get("path")
            if not target or not Path(target).is_absolute():
                uri = get("items/" + k["key"] + "/file/view/url").text.strip().strip('"')
                if not uri.startswith("file:///"):
                    continue
                target = unquote(urlparse(uri).path)
            if Path(target).is_file() and digest(Path(target)) == r["sha256"]:
                linked.append(k["key"])
        if len(linked) > 1:
            raise ValueError("Multiple matching PDFs for " + doi)
        group = {"bulk":1,"composite":2,"thin_film":3,"device_or_flexible":3}.get(p["material_form_primary"],4)
        if doi in priority:
            group = 4
        dest = cols[group]
        stale = sorted(wait.intersection(obj["collections"]))
        tags = {tag["tag"] for tag in obj["tags"]}
        change = bool(stale or dest not in obj["collections"] or "状态:待获取全文" in tags or "状态:已有全文PDF" not in tags or "Curation_Status: metadata_only" in obj.get("extra",""))
        rows.append([doi,key,r["pdf"],",".join(linked),collections[dest]["name"],"待调整" if change else "一致"])
        if change or not linked:
            plan.append(dict(doi=doi,key=key,path=str(path),title=path.name,dest=dest,stale=stale,attach=not linked,status=p["curation_status"]))
    summary = dict(articles=len(by_doi),local_pdfs=len(rows),matched=sum(bool(r[3]) for r in rows),attach=sum(c["attach"] for c in plan),update=sum(r[5]=="待调整" for r in rows),notes=sum(len(v["notes"]) for v in snapshot.values()),groups=dict(Counter(r[4] for r in rows)))
    print(json.dumps(summary,ensure_ascii=False))
    base = OUT / "repair_01E"
    base.mkdir(exist_ok=True)
    before = base/"before.json"
    if args.plan:
        if before.exists():
            raise FileExistsError("Keep the existing backup; use a new repair directory for another batch")
        before.write_text(json.dumps(snapshot,ensure_ascii=False,indent=1))
        task = {"root":root,"plan":plan}
        js = "const task = " + json.dumps(task, ensure_ascii=False) + ";\n" + (ROOT/"scripts/zotero_repair.js").read_text()
        (base/"apply.js").write_text(js)
    elif before.exists():
        previous = json.loads(before.read_text())
        for d,old in previous.items():
            new = snapshot[d]
            if old["key"] != new["key"] or not set(old["children"]).issubset(new["children"]) or old["notes"]!=new["notes"]:
                raise ValueError("Original item, attachment or note changed " + d)
            if not (set(old["collections"])-wait).issubset(new["collections"]):
                raise ValueError("Non-status collection removed " + d)
            if not {t["tag"] for t in old["tags"] if t["tag"]!="状态:待获取全文"}.issubset({t["tag"] for t in new["tags"]}):
                raise ValueError("Non-status tag removed " + d)
        if not plan:
            (OUT/"keys.json").write_text(json.dumps({d:v["key"] for d,v in snapshot.items()},indent=1))
            (base/"verified.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2))
    with (base/("plan.csv" if args.plan else "audit.csv")).open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f)
        w.writerow(["DOI","条目键","项目全文","内容一致的附件键","目标分类","分类与状态"])
        w.writerows(sorted(rows))

if __name__=="__main__":
    main()
