#!/usr/bin/env python3
"""Build verified, standards-compliant Zotero RDF import bundles for the v4 curated 218 corpus.

Features:
  - Produces TWO clean RDF bundles in data/localization/zotero_export_v4/:
      1. 01E-P型碲化铋综述_v4_incremental.rdf  (skips DOIs already in ~/Zotero/zotero.sqlite WITH a PDF!)
      2. 01E-P型碲化铋综述_v4_all_218.rdf      (complete 218-paper unified collection tree)
  - Never mutates ~/Zotero/zotero.sqlite directly (read-only temp copy for deduplication).
  - Resolves every verified PDF from both workspace data/raw/pdfs_v4/ and main repo data/raw/pdfs/,
    checks %PDF- header + >= 20 KB size, and creates ASCII-safe symlinks in files/ so Zotero imports
    cleanly whether copying into Zotero storage or linking.
  - Also generates morning_remaining_pdfs.html dashboard for 1-click Zotero Connector completion.
"""

from __future__ import annotations

import html
import json
import os
import re
import shutil
import sqlite3
import sys
import tempfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from bst_review.literature.clients import normalize_doi

MAIN_REPO = Path("/Users/juleyau/code/综述")
DB_PATH = ROOT / "data" / "processed" / "bst_thermoelectric.db"
INTERIM_V4_DIR = ROOT / "data" / "interim" / "v4_expansion"
EXPORT_DIR = ROOT / "data" / "localization" / "zotero_export_v4"
ZOTERO_SQLITE = Path.home() / "Zotero" / "zotero.sqlite"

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
for pfx, uri in NS.items():
    ET.register_namespace(pfx, uri)

ILLEGAL_XML_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")

FLAG_EXCLUDE_DOIS = {
    "10.67698/pjpcr.2026.0166": "非同行评审中学生期刊(Princeton Journal of Pre-Collegiate Research)，建议剔除",
    "10.1002/chin.201341211": "ChemInform 文摘重印，原文为 Gaultois 2013 (10.1021/cm400893e)",
}


def qn(pfx: str, tag: str) -> str:
    return f"{{{NS[pfx]}}}{tag}"


def cx(val: Any) -> str:
    if val is None or (isinstance(val, float) and pd.isna(val)):
        return ""
    s = str(val).strip()
    return "" if s.lower() in ("nan", "none") else ILLEGAL_XML_RE.sub(" ", s)


def resolve_pdf(pdf_path_str: str) -> Path | None:
    s = cx(pdf_path_str)
    if not s:
        return None
    p = Path(s)
    cands = [p] if p.is_absolute() else [ROOT / p, MAIN_REPO / p]
    for c in cands:
        if c.is_file() and c.stat().st_size >= 20_000:
            try:
                with c.open("rb") as fh:
                    if fh.read(5) == b"%PDF-":
                        return c.resolve()
            except Exception:
                continue
    return None


def read_zotero_status() -> tuple[set[str], set[str]]:
    """Return (all_dois_in_zotero, dois_with_pdf_in_zotero) via read-only temp copy."""
    if not ZOTERO_SQLITE.exists():
        return set(), set()
    with tempfile.TemporaryDirectory() as td:
        zc = Path(td) / "zotero.sqlite"
        shutil.copy2(ZOTERO_SQLITE, zc)
        with sqlite3.connect(f"file:{zc}?mode=ro", uri=True) as con:
            rows = con.execute(
                """
                SELECT LOWER(TRIM(idv.value)), COUNT(ia.itemID)
                FROM items i
                JOIN itemData id ON i.itemID = id.itemID
                JOIN fields f ON id.fieldID = f.fieldID AND f.fieldName = 'DOI'
                JOIN itemDataValues idv ON id.valueID = idv.valueID
                LEFT JOIN itemAttachments ia ON ia.parentItemID = i.itemID AND ia.contentType = 'application/pdf'
                WHERE i.itemID NOT IN (SELECT itemID FROM deletedItems)
                GROUP BY i.itemID
                """
            ).fetchall()
    any_d, pdf_d = set(), set()
    for raw_d, npdf in rows:
        nd = normalize_doi(raw_d)
        if nd:
            any_d.add(nd)
            if npdf and npdf > 0:
                pdf_d.add(nd)
    return any_d, pdf_d


def parse_authors_list(authors_str: str) -> list[tuple[str, str]]:
    out = []
    for part in cx(authors_str).split(";"):
        name = part.strip()
        if not name:
            continue
        if "," in name:
            fam, giv = [x.strip() for x in name.split(",", 1)]
        else:
            toks = name.split()
            fam = toks[-1]
            giv = " ".join(toks[:-1])
        out.append((fam, giv))
    return out


def assign_subcollection(row: dict[str, Any], has_pdf: bool) -> str:
    b = cx(row.get("v4_bucket"))
    pub = cx(row.get("publisher"))
    if has_pdf:
        if b == "A_core53_primary":
            return "col_pdf_core53"
        if b == "F_device_module_G4_G5":
            return "col_pdf_g4"
        if b == "B_competing_reviews":
            return "col_pdf_reviews"
        if b in ("C_foundational_pre2008", "D_classics_2008_2014", "E_2023_supplement"):
            return "col_pdf_classics_2023"
        return "col_pdf_other"
    else:
        if row["doi"] in FLAG_EXCLUDE_DOIS:
            return "col_flagged"
        if pub == "Elsevier":
            return "col_miss_elsevier"
        if pub == "Wiley":
            return "col_miss_wiley"
        if pub == "ACS":
            return "col_miss_acs"
        return "col_miss_other"


COL_DEFS = [
    ("col_pdf_core53",        "01-已有全文-核心配对53篇"),
    ("col_pdf_g4",            "02-已有全文-G4器件与阻挡层"),
    ("col_pdf_reviews",       "03-已有全文-竞品综述与基准"),
    ("col_pdf_classics_2023", "04-已有全文-经典与2023补充"),
    ("col_pdf_other",         "05-已有全文-其他v4精选"),
    ("col_miss_elsevier",     "06-待补全文-Elsevier (Turnstile)"),
    ("col_miss_wiley",        "07-待补全文-Wiley"),
    ("col_miss_acs",          "08-待补全文-ACS"),
    ("col_miss_other",        "09-待补全文-Springer/AIP/IOP/RSC"),
    ("col_flagged",           "10-质检标记-建议剔除/文摘重印"),
]


def build_rdf(rows: list[dict[str, Any]], files_dir: Path, out_rdf: Path, skip_dois_with_pdf: set[str] | None = None, root_col_name: str = "01E-P型碲化铋综述_v4") -> dict[str, int]:
    root = ET.Element(qn("rdf", "RDF"))
    col_members: dict[str, list[str]] = {cid: [] for cid, _ in COL_DEFS}
    n_items, n_pdfs, n_skipped = 0, 0, 0

    for idx, r in enumerate(rows, 1):
        doi = normalize_doi(r.get("doi"))
        if not doi:
            continue
        if skip_dois_with_pdf and doi in skip_dois_with_pdf:
            n_skipped += 1
            continue

        pdf_abs = resolve_pdf(r.get("pdf_path_db", ""))
        has_pdf = pdf_abs is not None
        item_uri = f"#item_{idx}"
        art = ET.SubElement(root, qn("bib", "Article"), {qn("rdf", "about"): item_uri})
        ET.SubElement(art, qn("z", "itemType")).text = "journalArticle"

        journal = cx(r.get("journal"))
        vol = cx(r.get("volume"))
        iss = cx(r.get("issue"))
        if journal or vol or iss:
            ip = ET.SubElement(art, qn("dcterms", "isPartOf"))
            j_el = ET.SubElement(ip, qn("bib", "Journal"))
            if journal:
                ET.SubElement(j_el, qn("dc", "title")).text = journal
            if vol:
                ET.SubElement(j_el, qn("prism", "volume")).text = vol
            if iss:
                ET.SubElement(j_el, qn("prism", "number")).text = iss

        authors = parse_authors_list(r.get("authors", ""))
        if authors:
            au_el = ET.SubElement(art, qn("bib", "authors"))
            seq = ET.SubElement(au_el, qn("rdf", "Seq"))
            for fam, giv in authors:
                li = ET.SubElement(seq, qn("rdf", "li"))
                per = ET.SubElement(li, qn("foaf", "Person"))
                ET.SubElement(per, qn("foaf", "surname")).text = fam
                if giv:
                    ET.SubElement(per, qn("foaf", "givenName")).text = giv

        ET.SubElement(art, qn("dc", "title")).text = cx(r.get("title")) or doi
        yr = cx(r.get("pub_date")) or (str(int(float(r["pub_year"]))) if pd.notna(r.get("pub_year")) else "")
        if yr:
            ET.SubElement(art, qn("dc", "date")).text = yr
        pages = cx(r.get("pages"))
        if pages:
            ET.SubElement(art, qn("bib", "pages")).text = pages
        ET.SubElement(art, qn("dc", "identifier")).text = f"DOI {doi}"
        ET.SubElement(art, qn("dc", "url")).text = f"https://doi.org/{doi}"
        abst = cx(r.get("abstract"))
        if abst:
            ET.SubElement(art, qn("dcterms", "abstract")).text = abst

        # Tags: bucket, publisher, PDF status, gap topics
        tags = ["v4精选", f"分桶:{cx(r.get('v4_bucket'))}", f"出版商:{cx(r.get('publisher'))}"]
        tags.append("状态:已有全文" if has_pdf else "状态:待补全文")
        if r.get("is_open_access"):
            tags.append("OA:开放获取")
        for gt in cx(r.get("gap_topics")).split(";"):
            if gt:
                tags.append(f"主题:{gt}")
        if doi in FLAG_EXCLUDE_DOIS:
            tags.append("质检:建议剔除")
        for t in tags:
            ET.SubElement(art, qn("dc", "subject")).text = t

        # Flag note if applicable
        if doi in FLAG_EXCLUDE_DOIS:
            note_uri = f"#note_{idx}"
            ET.SubElement(art, qn("dcterms", "isReferencedBy"), {qn("rdf", "resource"): note_uri})
            n_el = ET.SubElement(root, qn("bib", "Memo"), {qn("rdf", "about"): note_uri})
            ET.SubElement(n_el, qn("rdf", "value")).text = f"<p><b>质检警示：</b>{html.escape(FLAG_EXCLUDE_DOIS[doi])}</p>"

        # PDF Attachment
        if has_pdf and pdf_abs is not None:
            safe_link = re.sub(r"[^A-Za-z0-9._-]+", "_", f"{idx:03d}_{doi}.pdf")
            link_path = files_dir / safe_link
            if not link_path.exists():
                os.symlink(pdf_abs, link_path)
            att_uri = f"#att_{idx}"
            ET.SubElement(art, qn("link", "link"), {qn("rdf", "resource"): att_uri})
            att_el = ET.SubElement(root, qn("z", "Attachment"), {qn("rdf", "about"): att_uri})
            ET.SubElement(att_el, qn("z", "itemType")).text = "attachment"
            ET.SubElement(att_el, qn("rdf", "resource"), {qn("rdf", "resource"): f"files/{safe_link}"})
            ET.SubElement(att_el, qn("dc", "title")).text = f"{pdf_abs.name}"
            ET.SubElement(att_el, qn("link", "type")).text = "application/pdf"
            n_pdfs += 1

        col_members[assign_subcollection(r, has_pdf)].append(item_uri)
        n_items += 1

    # Root + subcollections
    root_col = ET.SubElement(root, qn("z", "Collection"), {qn("rdf", "about"): "#col_root"})
    ET.SubElement(root_col, qn("dc", "title")).text = root_col_name
    for cid, label in COL_DEFS:
        if not col_members[cid]:
            continue
        ET.SubElement(root_col, qn("dcterms", "hasPart"), {qn("rdf", "resource"): f"#{cid}"})
        sub_el = ET.SubElement(root, qn("z", "Collection"), {qn("rdf", "about"): f"#{cid}"})
        ET.SubElement(sub_el, qn("dc", "title")).text = label
        for uri in col_members[cid]:
            ET.SubElement(sub_el, qn("dcterms", "hasPart"), {qn("rdf", "resource"): uri})

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(out_rdf, encoding="utf-8", xml_declaration=True)
    # Re-parse to guarantee 100% well-formed XML
    ET.parse(out_rdf)
    return {"exported_items": n_items, "attached_pdfs": n_pdfs, "skipped_already_in_zotero_with_pdf": n_skipped}


def write_morning_html(rows: list[dict[str, Any]], out_html: Path) -> dict[str, int]:
    have, miss = [], []
    for r in rows:
        p = resolve_pdf(r.get("pdf_path_db", ""))
        (have if p else miss).append((r, p))

    pub_order = {"Elsevier": 1, "Wiley": 2, "ACS": 3, "Springer Nature": 4, "AIP": 5, "IOP": 6, "RSC": 7}
    miss.sort(key=lambda x: (
        1 if x[0]["doi"] in FLAG_EXCLUDE_DOIS else 0,
        pub_order.get(cx(x[0].get("publisher")), 99),
        -(int(bool(x[0].get("is_open_access")))),
        -(int(float(x[0]["pub_year"])) if pd.notna(x[0].get("pub_year")) else 0),
    ))

    note_by_pub = {
        "Elsevier": "已登录北航权限；自动化遇 Cloudflare Turnstile / CPE00001，请在浏览器点开用 Zotero Connector 一键保存",
        "Wiley": "前 22 篇已下完，后续触发验证页；正常浏览器打开点 Zotero Connector 即可",
        "ACS": "前 13 篇已下完，后续触发 Cloudflare 验证页；正常浏览器打开点 Zotero Connector 即可",
        "RSC": "首次访问触发 Cloudflare 验证页",
        "AIP": "首次访问触发 Cloudflare 验证页",
        "Springer Nature": "link.springer.com 返回 HTTP 503，nature.com 校外未通",
        "IOP": "iopscience 页面提示当前 IP 无订阅（需校内/VPN）",
    }

    trs = []
    for i, (r, _) in enumerate(miss, 1):
        doi = r["doi"]
        pub = cx(r.get("publisher"))
        oa = "OA" if r.get("is_open_access") else "机构订阅"
        flag = FLAG_EXCLUDE_DOIS.get(doi, "")
        reason = f"⚠️ {flag}" if flag else note_by_pub.get(pub, "待手动下载")
        oa_u = cx(r.get("oa_url"))
        links = f'<a href="https://doi.org/{html.escape(doi)}" target="_blank">DOI 文章页</a>'
        if oa_u and oa_u.startswith("http"):
            links += f' · <a href="{html.escape(oa_u)}" target="_blank">OA 链接</a>'
        trs.append(
            f"<tr><td>{i}</td><td>{html.escape(pub)}</td><td>{oa}</td>"
            f"<td>{int(float(r['pub_year'])) if pd.notna(r.get('pub_year')) else '?'}</td>"
            f"<td>{html.escape(cx(r.get('v4_bucket')))}</td>"
            f"<td>{html.escape(cx(r.get('title')))}<br><small><code>{html.escape(doi)}</code></small></td>"
            f"<td>{links}</td><td><small>{html.escape(reason)}</small></td></tr>"
        )

    doc = f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<title>v4 精选 218 篇早报：待补全文一键 Zotero Connector 清单</title>
<style>
body{{font-family:-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif;margin:24px;line-height:1.45;color:#1f2937}}
table{{border-collapse:collapse;width:100%;font-size:13px;margin-top:12px}}
th,td{{border:1px solid #e5e7eb;padding:7px 9px;vertical-align:top;text-align:left}}
th{{background:#f3f4f6}} code{{font-size:12px;background:#f3f4f6;padding:1px 4px;border-radius:3px}}
</style></head><body>
<h1>v4 精选 218 篇：早报与剩余待补全文清单</h1>
<p>已完成校验并打包至 Zotero RDF：<b>{len(have)} / {len(rows)} 篇</b>（含原 core53 53 篇 + 本次新下/匹配 OA 与北航机构 PDF <b>{len(have)-53} 篇</b>）。<br>
仍待你在正常桌面浏览器用 <b>Zotero Connector</b> 一键补齐：<b>{len(miss)} 篇</b>（其中 2 篇为质检标记建议剔除/文摘重印）。</p>
<table><thead><tr><th>#</th><th>出版商</th><th>类型</th><th>年份</th><th>分桶</th><th>标题 / DOI</th><th>直达链接</th><th>说明</th></tr></thead><tbody>
{''.join(trs)}
</tbody></table></body></html>"""
    out_html.write_text(doc, encoding="utf-8")
    return {"have_pdf": len(have), "missing_pdf": len(miss)}


def main() -> None:
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    files_dir = EXPORT_DIR / "files"
    if files_dir.exists():
        shutil.rmtree(files_dir)
    files_dir.mkdir(parents=True, exist_ok=True)

    cur = pd.read_csv(INTERIM_V4_DIR / "v4_curated_bibliography.csv")
    with sqlite3.connect(DB_PATH) as con:
        pdf_map = dict(con.execute("SELECT doi, pdf_path FROM papers").fetchall())
    cur["doi"] = cur["doi"].apply(normalize_doi)
    cur["pdf_path_db"] = cur["doi"].map(pdf_map).fillna("")
    rows = cur.to_dict(orient="records")

    z_any, z_pdf = read_zotero_status()
    stats_all = build_rdf(rows, files_dir, EXPORT_DIR / "01E-P型碲化铋综述_v4_all_218.rdf", skip_dois_with_pdf=None, root_col_name="01E-P型碲化铋综述_v4")
    stats_inc = build_rdf(rows, files_dir, EXPORT_DIR / "01E-P型碲化铋综述_v4_incremental.rdf", skip_dois_with_pdf=z_pdf, root_col_name="01E-P型碲化铋综述_v4_新增")
    html_stats = write_morning_html(rows, INTERIM_V4_DIR / "morning_remaining_pdfs.html")

    summary = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "zotero_existing_unique_dois": len(z_any),
        "zotero_existing_with_pdf": len(z_pdf),
        "curated_218_pdf_status": html_stats,
        "rdf_all_218": stats_all,
        "rdf_incremental_skip_zotero_pdf": stats_inc,
        "export_dir": str(EXPORT_DIR),
    }
    (EXPORT_DIR / "export_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
