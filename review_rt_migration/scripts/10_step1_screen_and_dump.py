#!/usr/bin/env python3
"""
Step 1 helper: inspect local PDFs/XMLs for:
  A) 38 SD bulk/composite DOIs not yet in literature_pool_verified.csv
  B) 5 upgradable abstract-only DB DOIs
  C) 46 pool DOIs with local fulltext not yet in DB (1980-2007 first, then 2008-2026)
  D) 12 named milestone DOIs (plus check any alternate filename matches)
Outputs compact primary-source text digests to data/interim/step1_digests/ for exact auditing.
"""
import csv, json, re, urllib.request
from pathlib import Path
import fitz

ROOT = Path('/Users/juleyau/code/综述')
RT_DATA = ROOT / 'review_rt_migration/data'
OUT_DIR = RT_DATA / 'interim/step1_digests'
OUT_DIR.mkdir(parents=True, exist_ok=True)

pool_rows = list(csv.DictReader(open(RT_DATA / 'literature_pool_verified.csv', encoding='utf-8-sig')))
db_rows = list(csv.DictReader(open(RT_DATA / 'bst_zt_peak_migration_db.csv', encoding='utf-8-sig')))
ft_idx = json.loads((RT_DATA / 'interim/local_fulltext_index.json').read_text(encoding='utf-8'))
sd_plan = json.loads((RT_DATA / 'interim/zotero_sd_import_plan.json').read_text(encoding='utf-8'))

pool_by_doi = {r['doi'].strip().lower(): r for r in pool_rows if r.get('doi')}
db_by_doi = {}
for r in db_rows:
    d = r['doi'].strip().lower()
    if d:
        db_by_doi.setdefault(d, []).append(r)

# Fetch Zotero collections for SD 84
zot_items = []
start = 0
while True:
    with urllib.request.urlopen(f"http://127.0.0.1:23119/api/users/0/items?limit=100&start={start}", timeout=5) as resp:
        b = json.loads(resp.read().decode('utf-8'))
    if not b: break
    zot_items.extend(b)
    if len(b) < 100: break
    start += 100
with urllib.request.urlopen("http://127.0.0.1:23119/api/users/0/collections", timeout=5) as resp:
    col_map = {c['key']: c['data']['name'] for c in json.loads(resp.read().decode('utf-8'))}
doi_to_zot = {}
for it in zot_items:
    d = it['data']
    if d.get('itemType') not in ('attachment','note') and d.get('DOI'):
        doi_to_zot[d['DOI'].strip().lower()] = d

def extract_text_from_file(fpath):
    p = Path(fpath)
    if not p.exists():
        return ''
    if p.suffix.lower() == '.xml':
        txt = p.read_text(encoding='utf-8', errors='ignore')
        txt = re.sub(r'<[^>]+>', ' ', txt)
        return re.sub(r'\s+', ' ', txt)
    try:
        doc = fitz.open(str(p))
        pages = []
        for i, page in enumerate(doc):
            pages.append(f"[P{i+1}] " + page.get_text("text"))
        doc.close()
        return "\n".join(pages)
    except Exception as e:
        return f"ERR:{e}"

KEY_RE = re.compile(
    r'(ZT|zT|figure of merit|Seebeck|Hall|carrier concentration|mobility|'
    r'thermal conductivity|lattice thermal|bipolar|anisotrop|perpendicular|parallel|'
    r'pressing direction|growth direction|in-plane|cross-plane|300\s*K|room temperature|'
    r'peak|maximum|µV|μV|W\s*m|S\s*cm|S\s*m|10\s*19|1019|cm\s*[-−]3|Lorenz|Table\s*\d)',
    re.I
)

def digest_paper(doi, meta_str=''):
    files = ft_idx.get(doi, [])
    if not files:
        return f"=== {doi} | NO LOCAL FILE | {meta_str} ===\n"
    # prefer PDF over XML if both exist, or extract first
    pdf_files = [f for f in files if f.lower().endswith('.pdf')]
    fpath = pdf_files[0] if pdf_files else files[0]
    raw = extract_text_from_file(fpath)
    lines = [ln.strip() for ln in raw.splitlines() if ln.strip()]
    # keep first 35 lines (title/abstract) + all lines matching key thermoelectric patterns (capped)
    head = lines[:35]
    hits = []
    for ln in lines[35:]:
        if KEY_RE.search(ln):
            hits.append(ln)
    # deduplicate preserving order and cap length
    seen = set()
    kept = []
    for ln in head + ['--- KEY LINES ---'] + hits:
        if ln not in seen:
            seen.add(ln)
            kept.append(ln)
        if len(kept) >= 160:
            break
    return f"=== {doi} | FILE={Path(fpath).name} | {meta_str} ===\n" + "\n".join(kept) + "\n\n"

# 1. Batch B: 5 upgradable abstract-only DOIs
abs_dois = sorted({r['doi'].strip().lower() for r in db_rows if '摘要' in (r.get('data_source_type') or '') and r.get('doi')})
up_abs = [d for d in abs_dois if d in ft_idx]
with open(OUT_DIR / 'batch_B_upgradable_abs.txt', 'w', encoding='utf-8') as f:
    for d in up_abs:
        r0 = db_by_doi[d][0]
        f.write(digest_paper(d, f"{r0['first_author']} {r0['year']} | {r0['title'][:70]}"))

# 2. Batch C1: 1980-2007 pool with local FT not in DB + 1980-2007 DB with local FT missing T_max_K
early_pool = sorted([d for d, r in pool_by_doi.items() if r['period_era'] in ('1980-1999', '2000-2007') and d in ft_idx and d not in db_by_doi])
early_db_notmax = sorted({r['doi'].strip().lower() for r in db_rows if r['period_era'] in ('1980-1999', '2000-2007') and not str(r.get('T_max_K','')).strip() and r['doi'].strip().lower() in ft_idx})
with open(OUT_DIR / 'batch_C1_early_era.txt', 'w', encoding='utf-8') as f:
    for d in early_pool:
        r = pool_by_doi[d]
        f.write(digest_paper(d, f"POOL_NEW {r['period_era']} {r['year']} {r['material_type']} | {r['title'][:70]}"))
    for d in early_db_notmax:
        r = db_by_doi[d][0]
        f.write(digest_paper(d, f"DB_NO_TMAX {r['period_era']} {r['year']} | {r['title'][:70]}"))

# 3. Batch C2: 2008-2026 pool with local FT not in DB
modern_pool = sorted([d for d, r in pool_by_doi.items() if r['period_era'] in ('2008-2017', '2018-2026') and d in ft_idx and d not in db_by_doi])
with open(OUT_DIR / 'batch_C2_modern_pool.txt', 'w', encoding='utf-8') as f:
    for d in modern_pool:
        r = pool_by_doi[d]
        f.write(digest_paper(d, f"POOL_NEW {r['period_era']} {r['year']} {r['material_type']} | {r['title'][:70]}"))

# 4. Batch A: 38 SD bulk/composite DOIs not yet in pool
sd_all = sd_plan.get('existing_attach', []) + sd_plan.get('new_create', [])
sd_bulk_new = []
for x in sd_all:
    d = x['doi'].strip().lower()
    if d not in pool_by_doi:
        zd = doi_to_zot.get(d, {})
        cols = [col_map.get(c, c) for c in zd.get('collections', [])]
        if any(c.startswith(('01-', '02-')) for c in cols):
            sd_bulk_new.append((d, zd.get('date','')[:4], '|'.join(cols), zd.get('title','')))
sd_bulk_new.sort()
with open(OUT_DIR / 'batch_A_sd_bulk_new.txt', 'w', encoding='utf-8') as f:
    for d, yr, cols, title in sd_bulk_new:
        f.write(digest_paper(d, f"SD_NEW {yr} [{cols}] | {title[:70]}"))

# 5. Batch E: 12 milestones
ms_dois = [
    '10.1126/science.1156446',       # Poudel 2008
    '10.1021/nl8009928',             # Ma 2008
    '10.1038/am.2016.134',           # Xu 2016
    '10.1021/acsami.7b18451',        # Shin 2018
    '10.1002/advs.202200432',        # Qin 2022
    '10.1038/s41467-025-62611-2',    # Zhou 2025
    '10.1063/1.3097026',             # Xie 2009
    '10.1039/c0ee00012d',            # Shen 2010
    '10.1126/science.aaa4166',       # Kim 2015
    '10.1039/c9ee02044f',            # Qiu 2019
    '10.1016/j.isci.2020.101340',    # Nozariasbmarz 2020 iScience
    '10.3390/en13174524',            # Nozariasbmarz 2020 Energies
    '10.1021/acsami.5c01688',        # Cao 2025
]
with open(OUT_DIR / 'batch_E_milestones.txt', 'w', encoding='utf-8') as f:
    for d in ms_dois:
        r = db_by_doi.get(d, [{}])[0]
        f.write(digest_paper(d, f"MILESTONE {r.get('first_author','')} {r.get('year','')} | {r.get('title','')[:70]}"))

print(f"Done digests: B={len(up_abs)}, C1_pool={len(early_pool)}, C1_db={len(early_db_notmax)}, C2={len(modern_pool)}, A_sd_bulk={len(sd_bulk_new)}, E_ms={len(ms_dois)}")
