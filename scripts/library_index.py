"""Build a private per-DOI inventory, an offline page and a Zotero RIS import file."""

import csv
import json
import re
from collections import Counter
from hashlib import sha256
from html import escape, unescape

import pymupdf
from localize_papers import OUT, PDF, PRIORITY, local, rows


def clean(value):
    text = unescape(re.sub(r"\s*<(?:sub|sup)>\s*", "", str(value)))
    text = re.sub(r"\s*</(?:sub|sup|i)>\s*(?=[‐–−-])", "", text)
    text = " ".join(re.sub("<[^>]+>", "", text).split())
    return re.sub(r"(?<=\d) (?=Sb\d|Si\d|Te\d|/WSe)", "", text).replace("3+ x", "3+x")


def ris(d, p, file):
    cache = OUT / (d.replace("/", "_") + ".json")
    meta = json.loads(cache.read_text()) if cache.exists() else {}
    title = clean(meta.get("title", [p["title"]])[0])
    authors = [
        ", ".join(filter(None, [a.get("family", a.get("name")), a.get("given")]))
        for a in meta.get("author", [])
    ]
    if not any(authors):
        authors = p.get("authors", "").split(";")
    year = meta.get("published", {}).get("date-parts", [[p["pub_year"]]])[0][0]
    journal = meta.get("container-title", [p.get("journal")])[0]
    fields = [
        ("TY", "JOUR"),
        ("TI", title),
        *(("AU", a) for a in authors if a.strip() not in ("", "NaN")),
        ("PY", year),
        ("JF", journal),
        ("VL", meta.get("volume", p.get("volume"))),
        ("IS", meta.get("issue", p.get("issue"))),
        ("SP", meta.get("page") or meta.get("article-number") or p.get("pages")),
        ("DO", d),
        ("UR", "https://doi.org/" + d),
        ("KW", "P型碲化铋综述"),
    ]
    if d in PRIORITY:
        fields.append(("KW", "参考成分研究" if d == PRIORITY[1] else "已有综述"))
    if file:
        fields.append(("L1", str((PDF / file).resolve())))
    return (
        "".join(
            f"{key}  - {clean(val)}\n" for key, val in fields if val and val != "NaN"
        )
        + "ER  -\n\n"
    )


def build():
    OUT.mkdir(exist_ok=True, parents=True)
    papers = rows()
    found = local(papers)
    keys = (
        json.loads((OUT / "keys.json").read_text())
        if (OUT / "keys.json").exists()
        else {}
    )
    results = {}
    if (OUT / "download.jsonl").exists():
        for line in (OUT / "download.jsonl").read_text().splitlines():
            d, result, url = json.loads(line)
            results[d] = result, url
    items, imports, body = [], [], []
    for d in dict.fromkeys(PRIORITY + list(papers)):
        p = papers[d]
        file = found.get(d, "")
        status, source = results.get(d, ("", ""))
        if file and status == "check_doi":
            status = (
                "title_author_checked"
                if file.endswith(("作者稿.pdf", "机构存档稿.pdf", "扫描版.pdf"))
                else "doi_at_end"
            )
        elif file and status != "pdf":
            source = p["oa_url"] if file == "Bhatt_2025_Te.pdf" else "local"
        if p["doc_type"] in ("peer-review", "erratum"):
            group = "评审或勘误"
        elif file:
            group = "已有全文"
        elif status == "check_doi":
            group = "版本待核"
        elif status:
            group = "链接待补"
        elif p["is_open_access"] == "1":
            group = "开放线索"
        else:
            group = "待查全文"
        title = clean(p["title"])
        pages, digest = "", ""
        if file:
            with pymupdf.open(PDF / file) as doc:
                pages = len(doc)
            digest = sha256((PDF / file).read_bytes()).hexdigest()
        if (d in PRIORITY or file) and d not in keys:
            imports.append(ris(d, p, file))
        items.append(
            [
                p["paper_id"],
                d,
                title,
                p["pub_year"],
                group,
                status,
                source,
                keys.get(d, ""),
                file,
                pages,
                digest,
            ]
        )
        edition = next(
            (
                word
                for word in ("作者稿", "机构存档稿", "扫描版")
                if file.endswith(word + ".pdf")
            ),
            "PDF",
        )
        link = (
            f'<a href="../raw/pdfs/{escape(file)}">{edition} · {pages} 页</a>'
            if file
            else ""
        )
        if d in keys:
            link += (
                f' <a href="zotero://select/library/items/{escape(keys[d])}">Zotero</a>'
            )
        flag = "重点" if d in PRIORITY else ""
        body.append(
            f'<tr data-type="{group}" data-focus="{flag}"><td>{flag} {escape(p["pub_year"])}</td><td><a href="https://doi.org/{escape(d)}">{escape(title)}</a><small>{escape(d)}</small></td><td>{group}</td><td>{link}</td></tr>'
        )
    with (OUT / "inventory.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "id",
                "doi",
                "title",
                "metadata_year",
                "status",
                "last_result",
                "source",
                "zotero_key",
                "pdf",
                "pages",
                "sha256",
            ]
        )
        writer.writerows(items)
    (OUT / "BST_Zotero.ris").write_text("".join(imports))
    (OUT / "files.json").write_text(json.dumps(found, indent=1))
    table = "".join(body)
    groups = Counter(row[4] for row in items)
    options = "".join(
        f'<option value="{g}">{g} · {n}</option>' for g, n in groups.items()
    )
    page = (
        """<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>P 型碲化铋 · 全文索引</title><style>
body{margin:4% auto;padding:0 4%;max-width:1120px;font:16px/1.55 system-ui;color:#152f3f;background:#f7fafb}h1{letter-spacing:-1px}a{color:#005f66;text-decoration:none}a:hover{text-decoration:underline}small{display:block;color:#637883}nav{position:sticky;top:0;background:#f7fafb;padding:16px 0;display:flex;flex-wrap:wrap;gap:10px;align-items:center}select,input{padding:9px;border:1px solid #aec5c8;border-radius:6px;background:white;font-size:15px}table{background:white;border-collapse:collapse;width:100%}th,td{text-align:left;padding:14px;border-bottom:1px solid #d7e3e6}td:not(:nth-child(2)){white-space:nowrap;font-size:14px}tr[data-focus="重点"]{background:#e6f5ef}div{overflow:auto}th{font-size:14px}#cnt{color:#36606e}
</style><h1>P 型碲化铋 · 全文索引</h1>
<p>点击题名访问出版社，点击 PDF 阅读本地文件。校外访问可从<a href="https://lib.buaa.edu.cn/db/">北航图书馆</a>登录。开放线索来自元数据，仍需核对具体权限。</p>
<nav><input id="q" type="search" placeholder="查题名、年份或 DOI"><select id="g"><option value="">全部记录</option><option value="重点">重点文献 · 7</option>"""
        + options
        + """</select><span id="cnt"></span></nav>
<div><table><thead><tr><th>年份</th><th>题名与 DOI</th><th>全文状态</th><th>本地阅读</th></tr></thead><tbody>"""
        + table
        + """</tbody></table></div>
<script>
const q=document.querySelector('#q'),g=document.querySelector('#g');
function filterRows(){let n=0;for(const row of document.querySelectorAll('tbody tr')){
row.hidden=!!((g.value && g.value!==row.dataset.type && g.value!==row.dataset.focus)||!row.textContent.toLowerCase().includes(q.value.toLowerCase().trim()));if(!row.hidden)n++}
document.querySelector('#cnt').textContent=n+' 条记录'}
q.oninput=g.onchange=filterRows;filterRows()
</script></html>"""
    )
    (OUT / "index.html").write_text(page)
    print(
        groups,
        "RIS:",
        len(imports),
        "PDF:",
        len(found),
        "priority:",
        len(set(PRIORITY) & found.keys()),
    )


if __name__ == "__main__":
    build()
