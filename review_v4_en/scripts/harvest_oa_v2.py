import os, re, html, json, time, requests
from pathlib import Path
import pandas as pd

ROOT = Path('/Users/juleyau/code/综述')
OUT_XML = ROOT / 'review_v4_en/oa_fulltexts/xml'
OUT_PDF = ROOT / 'review_v4_en/oa_fulltexts/pdfs'
OUT_XML.mkdir(parents=True, exist_ok=True)
OUT_PDF.mkdir(parents=True, exist_ok=True)

df53 = pd.read_csv(ROOT / 'gemini_track/07_nc_reconstruction_v3/03_reconstructed_database/v3_primary_master_53.csv')
dois53 = set(df53['doi'].dropna().str.lower().str.strip())

def clean_txt(s):
    s = html.unescape(s or '')
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', s).strip()

epmc = {r['doi']: r for r in json.load(open(ROOT / 'review_v4_en/data/epmc_oa_candidates.json'))}

# Also add targeted EuropePMC search for Journal of Materiomics, National Science Review, Adv Sci, Nat Commun, Sci Adv, InfoMat, Carbon Energy, Research
extra_q = [
    '("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "Bi0.48Sb1.52Te3" OR "Bi0.45Sb1.55Te3" OR "Bi0.3Sb1.7Te3" OR "Bi0.35Sb1.65Te3" OR "(Bi,Sb)2Te3" OR "BiSbTe" OR "p-type Bi2Te3") AND "thermoelectric" AND ("ZT" OR "zT") AND OPEN_ACCESS:Y',
    '("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "(Bi,Sb)2Te3" OR "BiSbTe") AND ("conversion efficiency" OR "power generation") AND ("module" OR "unicouple" OR "single-leg" OR "device") AND OPEN_ACCESS:Y',
]
for q in extra_q:
    cursor = '*'
    for _ in range(4):
        r = requests.get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',
                         params={'query': q, 'format': 'json', 'pageSize': 200, 'resultType': 'core', 'cursorMark': cursor}, timeout=25)
        data = r.json()
        recs = data.get('resultList', {}).get('result', [])
        if not recs: break
        for rec in recs:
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
        nc = data.get('nextCursorMark')
        if not nc or nc == cursor: break
        cursor = nc

def dpub(d):
    d = (d or '').lower()
    for p, n in [('10.1016/','Elsevier'),('10.1002/','Wiley'),('10.1038/','Nature'),('10.1126/','AAAS'),
                 ('10.1039/','RSC'),('10.1021/','ACS'),('10.1007/','Springer'),('10.3390/','MDPI'),
                 ('10.1093/','OUP'),('10.34133/','Research'),('10.1088/','IOP'),('10.1063/','AIP')]:
        if d.startswith(p): return n
    return d.split('/')[0]

cands = []
for v in epmc.values():
    tl = clean_txt(v.get('title')).lower()
    ab = clean_txt(v.get('abstract')).lower()
    txt = tl + ' ' + ab
    if not any(k in txt for k in ['bisbte', 'bi0.5sb1.5te3', 'bi0.4sb1.6te3', 'bi0.48sb1.52te3', 'bi0.46sb1.54te3',
                                   'bi0.45sb1.55te3', 'bi0.3sb1.7te3', 'bi0.35sb1.65te3', 'bi0.42sb1.58te3',
                                   '(bi,sb)2te3', 'bi-sb-te', 'bismuth antimony telluride', 'bixsb2-xte3', 'bi2-xsbxte3',
                                   'p-type bi2te3', 'p-type bismuth telluride']):
        continue
    if any(b in tl for b in ['thin film', 'thin-film', 'flexible', 'wearable', 'review', 'pedot', 'organic',
                             'nanowire', 'inkjet', 'screen-print', 'sputter', 'fiber', 'sensor', 'photothermoelectric',
                             'superconductor', 'topological', 'quantum', 'mg3sb2', 'ag2se', 'snte', 'gete', 'pbte',
                             'zintl', 'skutterudite', 'half-heusler', 'cui', 'cu2se', 'mgagsb', 'bi2se3']):
        continue
    v['clean_title'] = clean_txt(v.get('title'))
    v['pub'] = dpub(v['doi'])
    cands.append(v)

print(f'Clean-matched EuropePMC bulk/device BST candidates: {len(cands)} (in53={sum(v["in53"] for v in cands)}, new={sum(not v["in53"] for v in cands)})')
from collections import Counter
print('New by publisher:', Counter(v['pub'] for v in cands if not v['in53']).most_common())

# Download XMLs for all candidates (prioritize non-MDPI + top MDPI up to 110)
to_dl = sorted(cands, key=lambda x: (x['pub'] == 'MDPI', -x['year']))[:110]
ok = []
for v in to_dl:
    pmcid = v['pmcid']
    out = OUT_XML / f'{pmcid}.xml'
    if not out.exists() or out.stat().st_size < 1500:
        try:
            r = requests.get(f'https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML', timeout=15)
            if r.status_code == 200 and len(r.text) > 2000:
                out.write_text(r.text, encoding='utf-8')
        except:
            pass
    if out.exists() and out.stat().st_size > 1500:
        ok.append(v)

print(f'Total full-text XMLs available: {len(ok)}')
with open(ROOT / 'review_v4_en/data/epmc_xml_index.json', 'w') as f:
    json.dump(ok, f, indent=2)

# Screen XMLs for bulk p-type BST paired experiments & G4 device efficiency
bulk_list = []
dev_list = []
for v in ok:
    raw = (OUT_XML / f"{v['pmcid']}.xml").read_text(encoding='utf-8', errors='ignore')
    txt = clean_txt(raw)
    low = txt.lower()
    # Check G4 device efficiency
    eff_hits = []
    for m in re.finditer(r'[^.]*(?:conversion efficiency|maximum efficiency|ηmax|η max|η\s*=|efficiency of|efficiency reached|efficiency up to)[^.]*\d+(?:\.\d+)?\s*%[^.]*\.', txt, re.I):
        s = m.group(0).strip()
        sl = s.lower()
        if any(k in sl for k in ['module', 'unicouple', 'single-leg', 'single leg', 'pair', 'leg', 'device', 'generator', 'couple', 'teg']) and len(s) < 350:
            eff_hits.append(s)
    if eff_hits:
        dev_list.append((v['year'], v['pub'], v['pmcid'], v['doi'], v['clean_title'][:62], eff_hits[0][:190]))
    if not v['in53']:
        has_bulk = any(k in low for k in ['spark plasma', 'sps', 'hot press', 'zone melt', 'melt spin', 'ball mill', 'cold press', 'extrusion', 'liquid-phase', 'hot deformation', 'forging', 'sintered'])
        has_props = ('seebeck' in low) and ('thermal conductivity' in low) and (bool(re.search(r'\bzt\b', low)))
        is_film = sum(low.count(k) for k in ['thin film', 'thin-film', 'flexible film', 'screen-printed', 'printed film']) > 8
        if has_bulk and has_props and not is_film:
            bulk_list.append((v['year'], v['pub'], v['pmcid'], v['doi'], v['journal'][:22], v['clean_title'][:68]))

print(f'\n=== VERIFIED FULL-TEXT XML BULK p-TYPE BST CANDIDATES (NEW, NOT IN 53): {len(bulk_list)} ===')
for b in sorted(bulk_list, key=lambda x: (x[1] not in ('Elsevier','Wiley','Nature','AAAS','OUP','RSC','ACS'), -x[0])):
    print(f'  [{b[0]}] {b[1]:8s} | {b[2]:11s} | {b[3]:30s} | {b[4]:22s} | {b[5]}')

print(f'\n=== VERIFIED FULL-TEXT XML G4 DEVICE EFFICIENCY CANDIDATES: {len(dev_list)} ===')
for d in sorted(dev_list, key=lambda x: -x[0]):
    print(f'  [{d[0]}] {d[1]:8s} | {d[2]:11s} | {d[3]:30s} | {d[4]}')
    print(f'      -> {d[5]}')
