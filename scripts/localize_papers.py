"""Read Zotero locally; retrieve public OA PDF links, never send library data to publishers."""

import argparse
import csv
import json
import re
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.parse import unquote, urlparse

import pymupdf
import requests

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/localization"
PDF = ROOT / "data/raw/pdfs"
PRIORITY = (ROOT / "configs/priority_dois.txt").read_text().split()
ZOT = "http://127.0.0.1:23119/api/users/0/"
UA = {"User-Agent": "BST-Review/1.0 (academic literature retrieval)"}


def norm(s):
    return re.sub(
        r"^(?:https?://(?:dx\.)?doi.org/|doi:\s*)", "", (s or "").strip().lower()
    )


def metadata(doi):
    path = OUT / (doi.replace("/", "_") + ".json")
    if not path.exists():
        r = requests.get(
            "https://api.crossref.org/works/" + doi, headers=UA, timeout=18
        )
        r.raise_for_status()
        record = r.json()["message"]
        if norm(record["DOI"]) != doi:
            raise ValueError("DOI mismatch")
        path.write_text(json.dumps(record, ensure_ascii=False, indent=1))
    return json.loads(path.read_text())


def rows():
    with (ROOT / "data/processed/papers.csv").open() as f:
        papers = {norm(p["doi"]): p for p in csv.DictReader(f)}
    for i, d in enumerate(PRIORITY):
        if d in papers:
            continue
        m = metadata(d)
        papers[d] = {
            "doi": d,
            "title": m["title"][0],
            "paper_id": "R" + str(i + 1),
            "pub_year": str(m["published"]["date-parts"][0][0]),
            "doc_type": "article" if i == 1 else "review",
            "oa_url": "",
            "is_open_access": "0",
        }
    return papers


def anchors(doc):
    # Some Science Advances articles place their own DOI at the end.
    header = " ".join(p.get_text() for p in doc.pages(0, min(len(doc), 2)))
    footer = doc[-1].get_text()[-850:]
    return re.sub(r"[\u200b\xad]", "", header.lower()), footer.lower()


def identified(doc, doi):
    header, footer = anchors(doc)
    if re.search(re.escape(doi) + r"(?![a-z0-9/_-])", header):
        return True
    return (
        doi.startswith("10.1126/sciadv.")
        and doi in footer
        and doi.split(".")[-1] in header
    )


def match(raw, doi):
    if not raw.startswith(b"%PDF-"):
        return False
    try:
        with pymupdf.open(stream=raw, filetype="pdf") as doc:
            if doc.needs_pass or len(doc) < 2:
                return False
            return identified(doc, doi)
    except (RuntimeError, ValueError, pymupdf.FileDataError):
        return False


def local(papers):
    found = {}
    for path in sorted(PDF.glob("*.pdf")):
        try:
            with pymupdf.open(path) as doc:
                if doc.needs_pass or len(doc) < 2:
                    continue
                header, footer = anchors(doc)
                hits = [
                    d
                    for d in papers
                    if (d in header or d in footer) and identified(doc, d)
                ]
                if len(hits) == 1:
                    found[hits[0]] = path.name
                elif len(hits) > 1:
                    print("Multiple DOI matches, manual review needed:", path.name)
        except (OSError, RuntimeError, ValueError, pymupdf.FileDataError) as exc:
            print("Unable to check PDF:", path.name, type(exc).__name__)
    # Some author manuscripts and historical scans have no embedded DOI.
    # Use a title/author check only for that specific, manually inspected file.
    checks = OUT / "version_checks.json"
    if checks.exists():
        for d, record in json.loads(checks.read_text()).items():
            path = PDF / Path(record["name"]).name
            if (
                d in papers
                and d not in found
                and path.is_file()
                and sha256(path.read_bytes()).hexdigest() == record["sha256"]
            ):
                found[d] = path.name
    return found


def store(raw, p, found):
    d = norm(p["doi"])
    if not match(raw, d):
        return "not_pdf" if not raw.startswith(b"%PDF-") else "check_doi"
    name = f"BST_{p['pub_year']}_" + re.sub("[^a-z0-9._-]", "_", d) + ".pdf"
    with (PDF / name).open("xb") as f:
        f.write(raw)
    found[d] = name
    return "pdf"


def zotero(papers, found):
    z = requests.Session()
    z.trust_env = False

    def get(route):
        r = z.get(ZOT + route, timeout=12)
        r.raise_for_status()
        return r

    keys = {}
    for start in range(0, 100000, 100):
        records = get(f"items/top?limit=100&start={start}").json()
        for item in records:
            d = norm(item["data"].get("DOI"))
            if d not in papers:
                continue
            k = item["key"]
            keys[d] = k
            if d in found:
                continue
            for ch in get(f"items/{k}/children").json():
                if ch["data"].get("contentType") != "application/pdf":
                    continue
                try:
                    link = (
                        get("items/" + ch["key"] + "/file/view/url")
                        .text.strip()
                        .strip('"')
                    )
                    path = Path(unquote(urlparse(link).path))
                    if (
                        d not in found
                        and link.startswith("file:///")
                        and path.suffix.lower() == ".pdf"
                        and path.is_file()
                    ):
                        print("Zotero", d, store(path.read_bytes(), papers[d], found))
                except (OSError, requests.RequestException) as exc:
                    print("local attachment unavailable", k, type(exc).__name__)
        if len(records) < 100:
            break
    (OUT / "keys.json").write_text(json.dumps(keys, indent=1))
    print("Zotero matches", len(keys))


def download(papers, found, ids):
    by_host = defaultdict(list)
    for d, p in papers.items():
        if d in found or p["paper_id"] not in ids or p["is_open_access"] != "1":
            continue
        url = p["oa_url"].replace("_reference.pdf", ".pdf")
        host = urlparse(url).hostname
        if url.startswith("https://") and host != "doi.org":
            by_host[host].append((p, url))

    def group(entries):
        for p, url in entries:
            try:
                with requests.get(url, headers=UA, timeout=(6, 20), stream=True) as r:
                    result = "http_" + str(r.status_code)
                    if r.ok:
                        buf = bytearray()
                        for chunk in r.iter_content(65536):
                            buf.extend(chunk)
                            if len(buf) > 64 * 1024 * 1024:
                                raise ValueError("oversize")
                        result = store(bytes(buf), p, found)
            except (requests.RequestException, OSError, ValueError) as ex:
                result = type(ex).__name__
            print(p["paper_id"], result, flush=True)
            with (OUT / "download.jsonl").open("a") as f:
                f.write(json.dumps([p["doi"], result, url]) + "\n")
            if result in ("http_403", "http_429", "http_401"):
                break
            time.sleep(2)

    with ThreadPoolExecutor(4) as ex:
        list(ex.map(group, by_host.values()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--zotero", action="store_true")
    parser.add_argument("--oa", nargs="+", default=[])
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    papers = rows()
    found = local(papers)
    if args.zotero:
        zotero(papers, found)
    if args.oa:
        download(papers, found, args.oa)
    (OUT / "files.json").write_text(json.dumps(found, indent=1))
    print("PDF matches", len(found))


if __name__ == "__main__":
    main()
