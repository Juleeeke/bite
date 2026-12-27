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
    for p, n in [('10.1016/','Elsevier'),('10.1002/','Wiley'),('10.1038/','Nature Portfolio'),('10.1126/','AAAS'),
                 ('10.1039/','RSC'),('10.1021/','ACS'),('10.1007/','Springer'),('10.3390/','MDPI'),
                 ('10.1093/','Oxford Univ Press'),('10.34133/','Research'),('10.15541/','JIM'),
                 ('10.1098/','Royal Society'),('10.1186/','SpringerOpen'),('10.1080/','Taylor & Francis')]:
        if d.startswith(p): return n
    return 'Other'

# Scan ALL XMLs in oa_fulltexts/xml
xmls = sorted((ROOT / 'review_v4_en/oa_fulltexts/xml').glob('*.xml'))
print(f'Scanning {len(xmls)} XMLs...')
new_xml_bst = []
dev_xml = []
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

    # Check device efficiency mentions across ALL XMLs (including in53!)
    sents = re.split(r'(?<=[.!?])\s+', body)
    eff_s = [s for s in sents if ('efficienc' in s.lower() or 'η' in s) and '%' in s and any(k in s.lower() for k in ['module','unicouple','single-leg','single leg','pair','leg','device','generator','couple','teg']) and len(s)<350]
    has_bst = any(k in low for k in ['bi0.5sb1.5te3', 'bi 0.5 sb 1.5 te 3', 'bi0.4sb1.6te3', 'bi 0.4 sb 1.6 te 3', 'bi0.48sb1.52te3', 'bi 0.48 sb 1.52 te 3', 'bi0.46sb1.54te3', 'bi 0.46 sb 1.54 te 3', 'bi0.3sb1.7te3', 'bi 0.3 sb 1.7 te 3', 'bisbte', '(bi,sb)2te3', '(bi, sb) 2 te 3'])
    if eff_s and has_bst and not any(b in tl for b in ['review', 'thin film', 'thin-film', 'flexible', 'wearable', 'screen', 'inkjet', 'pedot', 'organic', 'transistor', 'emulator', 'solar']):
        dev_xml.append((year, dpub(doi), p.name, author, doi, title[:60], eff_s[0][:190]))

    if doi and doi not in dois53 and has_bst:
        if any(b in tl for b in ['review', 'thin film', 'thin-film', 'flexible', 'wearable', 'screen', 'inkjet', 'pedot', 'organic', 'transistor', 'emulator', 'solar', 'n-type', 'ag2se', 'ag 2 se', 'snte', 'gete', 'pbte', 'mg3', 'mg 3', 'biste', 'bisete', 'bi2te2.7se0.3', 'sensor', 'roadmap', 'modelling', 'modeling', 'topology']):
            continue
        has_bulk = any(k in low for k in ['spark plasma', 'sps', 'hot press', 'hot-press', 'zone melt', 'melt spin', 'ball mill', 'cold press', 'extrusion', 'hot deformation', 'forging', 'sinter'])
        if has_bulk and ('seebeck' in low) and ('thermal conductivity' in low) and re.search(r'\bzt\b', low):
            new_xml_bst.append((year, dpub(doi), p.name, author, doi, journal[:22], title[:65]))

print(f'\nNEW XML p-type BST bulk candidates: {len(new_xml_bst)}')
for x in sorted(new_xml_bst, key=lambda t: (-t[0], t[1])):
    print(f'  [{x[0]}] {x[1]:16s} | {x[2]:15s} | {x[3]:12s} | {x[4]:30s} | {x[6]}')

print(f'\nALL XML G4 Device candidates: {len(dev_xml)}')
for x in sorted(dev_xml, key=lambda t: (-t[0], t[1])):
    print(f'  [{x[0]}] {x[1]:16s} | {x[2]:15s} | {x[3]:12s} | {x[4]:30s} | {x[5]}')
    print(f'      -> {x[6]}')
