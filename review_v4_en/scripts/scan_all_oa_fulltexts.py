import re, html, json
from pathlib import Path
import pandas as pd
import pymupdf

ROOT = Path('/Users/juleyau/code/综述')
df53 = pd.read_csv(ROOT / 'gemini_track/07_nc_reconstruction_v3/03_reconstructed_database/v3_primary_master_53.csv')
dois53 = set(df53['doi'].dropna().str.lower().str.strip())

def clean(s):
    s = html.unescape(s or '')
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def dpub(d):
    d = (d or '').lower()
    for p, n in [('10.1016/','Elsevier'),('10.1002/','Wiley'),('10.1038/','Nature'),('10.1126/','AAAS'),
                 ('10.1039/','RSC'),('10.1021/','ACS'),('10.1007/','Springer'),('10.3390/','MDPI'),
                 ('10.1093/','OUP'),('10.34133/','Research'),('10.15541/','JIM'),('10.1098/','RoyalSoc'),
                 ('10.1186/','SpringerOpen'),('10.24425/','PAS')]:
        if d.startswith(p): return n
    return d.split('/')[0]

xmls = sorted((ROOT / 'review_v4_en/oa_fulltexts/xml').glob('*.xml'))
print(f'Total XMLs to scan: {len(xmls)}')

bulk_new = []
dev_all = []
for p in xmls:
    raw = p.read_text(encoding='utf-8', errors='ignore')
    doi_m = re.search(r'<article-id pub-id-type="doi">([^<]+)</article-id>', raw)
    doi = doi_m.group(1).strip().lower() if doi_m else ''
    ti_m = re.search(r'<article-title[^>]*>(.*?)</article-title>', raw, re.S)
    title = clean(ti_m.group(1)) if ti_m else ''
    jn_m = re.search(r'<journal-title[^>]*>(.*?)</journal-title>', raw, re.S)
    journal = clean(jn_m.group(1)) if jn_m else ''
    yr_m = re.search(r'<pub-date[^>]*>.*?<year[^>]*>(\d{4})</year>', raw, re.S)
    year = int(yr_m.group(1)) if yr_m else 0
    au_m = re.search(r'<contrib[^>]*>.*?<surname>([^<]+)</surname>', raw, re.S)
    author = clean(au_m.group(1)) if au_m else ''
    body = clean(re.split(r'<ref-list\b', raw, maxsplit=1)[0])
    low = body.lower()
    tl = title.lower()

    # Check if p-type BiSbTe bulk study
    is_bst_focus = any(k in tl for k in ['bisbte', 'sb1.', 'sb 1.', 'sb2-', 'sb 2', '(bi,sb)', '(bi, sb)', 'bi-sb-te', 'bismuth antimony', 'bi2te3', 'bi 2 te 3', 'bismuth telluride']) or \
                   any(k in low[:3500] for k in ['bi0.5sb1.5te3', 'bi 0.5 sb 1.5 te 3', 'bi0.4sb1.6te3', 'bi 0.4 sb 1.6 te 3', 'bi0.48sb1.52te3', 'bi0.3sb1.7te3', '(bi,sb)2te3', '(bi, sb) 2 te 3'])
    if not is_bst_focus: continue
    if any(b in tl for b in ['thin film', 'thin-film', 'flexible', 'wearable', 'screen-print', 'inkjet', 'pedot', 'organic', 'review', 'n-type', 'mg3(bi', 'mg 3 (bi', 'ag2se', 'ag 2 se', 'snte', 'gete', 'pbte', 'cu2se', 'fiber', 'hydrogel']):
        # Still check if it has a BST p-leg device!
        has_bst_dev = ('bi0.5sb1.5te3' in low or 'bi 0.5 sb 1.5 te 3' in low or 'bi0.4sb1.6te3' in low or 'bi 0.4 sb 1.6 te 3' in low) and 'conversion efficiency' in low
        if not has_bst_dev:
            continue

    sents = re.split(r'(?<=[.!?])\s+', body)
    eff_s = [s for s in sents if ('efficienc' in s.lower() or 'η' in s) and '%' in s and any(k in s.lower() for k in ['module','unicouple','single-leg','single leg','pair','leg','device','generator','couple','teg']) and len(s)<350]
    zt_s = [s for s in sents if re.search(r'\bzt\b', s, re.I) and re.search(r'\d\.\d{1,2}', s) and len(s)<320]
    if eff_s and ('bi 0.5 sb 1.5' in low or 'bi0.5sb1.5' in low or 'bi 0.4 sb 1.6' in low or 'bi0.4sb1.6' in low or 'bisbte' in low or '(bi,sb)2te3' in low or '(bi, sb) 2 te 3' in low or 'bi 0.3 sb 1.7' in low or 'bi 0.48 sb 1.52' in low):
        dev_all.append({'src': p.name, 'year': year, 'pub': dpub(doi), 'doi': doi, 'author': author, 'journal': journal, 'title': title, 'eff': eff_s[0][:200], 'zt': zt_s[0][:180] if zt_s else ''})

    if doi and doi not in dois53 and not any(b in tl for b in ['thin film', 'thin-film', 'flexible', 'wearable', 'review', 'n-type', 'mg3', 'mg 3', 'ag2se', 'ag 2 se', 'snte', 'gete', 'pbte', 'cu2se', 'sensor', 'transistor', 'emulator', 'solar', 'modelling', 'modeling']):
        has_bulk = any(k in low for k in ['spark plasma', 'sps', 'hot press', 'hot-press', 'zone melt', 'melt spin', 'ball mill', 'cold press', 'extrusion', 'hot deformation', 'forging', 'sinter'])
        if has_bulk and ('seebeck' in low) and ('thermal conductivity' in low) and zt_s:
            bulk_new.append({'src': p.name, 'year': year, 'pub': dpub(doi), 'doi': doi, 'author': author, 'journal': journal, 'title': title, 'zt': zt_s[0][:170]})

print(f'\n=== NEW BULK p-TYPE BST CANDIDATES FROM XML ({len(bulk_new)}) ===')
for b in sorted(bulk_new, key=lambda x: (-x['year'], x['pub'])):
    print(f"  [{b['year']}] {b['pub']:10s} | {b['src']:15s} | {b['author']:12s} | {b['doi']:30s} | {b['title'][:58]}")

print(f'\n=== ALL G4 DEVICE EFFICIENCY CANDIDATES FROM XML ({len(dev_all)}) ===')
for d in sorted(dev_all, key=lambda x: (-x['year'], x['pub'])):
    print(f"  [{d['year']}] {d['pub']:10s} | {d['src']:15s} | {d['author']:12s} | {d['doi']:30s} | {d['title'][:55]}")
    print(f"      EFF: {d['eff']}")
