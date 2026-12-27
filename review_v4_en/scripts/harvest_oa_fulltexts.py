import os, re, json, time, requests, xml.etree.ElementTree as ET
from pathlib import Path
import pandas as pd

ROOT = Path('/Users/juleyau/code/综述')
OUT_XML = ROOT / 'review_v4_en/oa_fulltexts/xml'
OUT_PDF = ROOT / 'review_v4_en/oa_fulltexts/pdfs'
OUT_XML.mkdir(parents=True, exist_ok=True)
OUT_PDF.mkdir(parents=True, exist_ok=True)

df53 = pd.read_csv(ROOT / 'gemini_track/07_nc_reconstruction_v3/03_reconstructed_database/v3_primary_master_53.csv')
dois53 = set(df53['doi'].dropna().str.lower().str.strip())

# Additional focused EuropePMC queries for bulk p-type BST + TEG modules (2015-2026)
extra_queries = [
    '("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "Bi0.48Sb1.52Te3" OR "Bi0.45Sb1.55Te3" OR "Bi0.3Sb1.7Te3" OR "(Bi,Sb)2Te3") AND ("spark plasma sintering" OR "hot pressing" OR "melt spinning" OR "zone melting") AND ("ZT" OR "zT") AND OPEN_ACCESS:Y',
    '("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "Bi0.48Sb1.52Te3" OR "(Bi,Sb)2Te3" OR "BiSbTe") AND ("conversion efficiency") AND ("ZTavg" OR "average ZT" OR "ZTave" OR "zTavg" OR "average zT") AND OPEN_ACCESS:Y',
    '("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "BiSbTe") AND ("unicouple" OR "single-leg" OR "two-pair" OR "7-pair" OR "8-pair" OR "17-pair" OR "18-pair" OR "31-pair" OR "127-pair") AND "efficiency" AND OPEN_ACCESS:Y',
]

epmc = {r['doi']: r for r in json.load(open(ROOT / 'review_v4_en/data/epmc_oa_candidates.json'))}
for q in extra_queries:
    r = requests.get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',
                     params={'query': q, 'format': 'json', 'pageSize': 200, 'resultType': 'core'}, timeout=25)
    for rec in r.json().get('resultList', {}).get('result', []):
        doi = (rec.get('doi') or '').lower().strip()
        pmcid = rec.get('pmcid') or ''
        if not doi or not pmcid: continue
        if doi not in epmc:
            epmc[doi] = {
                'doi': doi, 'pmcid': pmcid, 'year': int(rec.get('pubYear') or 0),
                'journal': rec.get('journalInfo', {}).get('journal', {}).get('title', ''),
                'title': rec.get('title', ''), 'abstract': rec.get('abstractText', '') or '',
                'authors': rec.get('authorString', ''), 'in53': doi in dois53,
            }

# Filter for genuine BST bulk or BST device candidates
def is_candidate(rec):
    tl = (rec.get('title') or '').lower()
    ab = (rec.get('abstract') or '').lower()
    txt = tl + ' ' + ab
    # Must mention BST / BiSbTe / Bi0.xSb...
    if not any(k in txt for k in ['bisbte', 'bi0.5sb1.5te3', 'bi0.4sb1.6te3', 'bi0.48sb1.52te3',
                                   'bi0.45sb1.55te3', 'bi0.3sb1.7te3', 'bi0.35sb1.65te3', 'bi0.42sb1.58te3',
                                   '(bi,sb)2te3', 'bi-sb-te', 'bismuth antimony telluride', 'bixsb2-xte3', 'bi2-xsbxte3']):
        return False
    # Exclude obvious thin films / flexible / wearable / pure reviews / solar cells
    if any(b in tl for b in ['thin film', 'thin-film', 'flexible', 'wearable', 'review', 'pedot', 'organic',
                             'nanowire', 'inkjet', 'screen-print', 'sputter', 'fiber', 'sensor', 'photothermoelectric',
                             'superconductor', 'topological insulator', 'quantum', 'mg3sb2', 'ag2se', 'snte', 'gete', 'pbte']):
        return False
    return True

cands = [v for v in epmc.values() if is_candidate(v)]
print(f'Total filtered EuropePMC BST bulk/device candidates: {len(cands)} (in53={sum(v["in53"] for v in cands)}, new={sum(not v["in53"] for v in cands)})')

# Download full-text XML for all filtered candidates (fast, ~0.3s each)
downloaded = []
for i, v in enumerate(sorted(cands, key=lambda x: (-x['year'], x['doi']))):
    pmcid = v['pmcid']
    out = OUT_XML / f'{pmcid}.xml'
    if not out.exists() or out.stat().st_size < 1000:
        try:
            resp = requests.get(f'https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML', timeout=20)
            if resp.status_code == 200 and len(resp.text) > 2000:
                out.write_text(resp.text, encoding='utf-8')
        except Exception as e:
            continue
    if out.exists() and out.stat().st_size > 2000:
        downloaded.append(v)

print(f'Downloaded/cached {len(downloaded)} EuropePMC full-text XMLs')

# Quick scan of downloaded XMLs for: (a) bulk p-type BST paired experiments, (b) measured conversion efficiency
bulk_hits = []
dev_hits = []
for v in downloaded:
    xml_path = OUT_XML / f"{v['pmcid']}.xml"
    txt = re.sub(r'<[^>]+>', ' ', xml_path.read_text(encoding='utf-8', errors='ignore'))
    txt = re.sub(r'\s+', ' ', txt)
    low = txt.lower()
    # Check device conversion efficiency
    eff_sents = []
    for m in re.finditer(r'[^.]*(?:conversion efficiency|maximum efficiency|ηmax|η max|efficiency of)[^.]*\d+(?:\.\d+)?\s*%[^.]*\.', txt, re.I):
        s = m.group(0).strip()
        if any(k in s.lower() for k in ['module', 'unicouple', 'single-leg', 'single leg', 'pair', 'leg', 'device', 'generator', 'couple', 'teg']) and len(s) < 350:
            eff_sents.append(s)
    ztavg_sents = []
    for m in re.finditer(r'[^.]*(?:ztave|ztavg|average zt|zt avg|zt ave|average figure of merit)[^.]*\d\.\d+[^.]*\.', txt, re.I):
        s = m.group(0).strip()
        if len(s) < 300:
            ztavg_sents.append(s)
    if eff_sents and ztavg_sents:
        dev_hits.append((v['year'], v['doi'], v['pmcid'], v['journal'][:25], v['title'][:65], eff_sents[0][:180], ztavg_sents[0][:140]))
    elif eff_sents:
        dev_hits.append((v['year'], v['doi'], v['pmcid'], v['journal'][:25], v['title'][:65], eff_sents[0][:180], ''))

    # Check bulk paired p-type BST (not in 53)
    if not v['in53']:
        has_bulk = any(k in low for k in ['spark plasma', 'sps', 'hot press', 'zone melt', 'melt spin', 'ball mill', 'cold press', 'extrusion', 'liquid-phase'])
        has_zt = bool(re.search(r'\bzt\b', low)) and ('seebeck' in low) and ('thermal conductivity' in low)
        has_film = sum(low.count(k) for k in ['thin film', 'thin-film', 'flexible film', 'screen-printed']) > 8
        if has_bulk and has_zt and not has_film:
            bulk_hits.append((v['year'], v['doi'], v['pmcid'], v['journal'][:25], v['title'][:70]))

print(f'\n=== EuropePMC XML Bulk p-type BST Candidates (NOT in 53): {len(bulk_hits)} ===')
for b in bulk_hits:
    print(f'  [{b[0]}] {b[2]:11s} | {b[1]:32s} | {b[3]:25s} | {b[4]}')

print(f'\n=== EuropePMC XML Device Efficiency Candidates: {len(dev_hits)} ===')
for d in dev_hits:
    print(f'  [{d[0]}] {d[2]:11s} | {d[1]:32s} | {d[3]:25s} | {d[4]}')
    print(f'      EFF: {d[5]}')
    if d[6]: print(f'      ZTA: {d[6]}')
