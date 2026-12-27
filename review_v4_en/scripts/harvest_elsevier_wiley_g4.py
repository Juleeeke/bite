import re, html, json, requests
from pathlib import Path

ROOT = Path('/Users/juleyau/code/综述')
OUT_XML = ROOT / 'review_v4_en/oa_fulltexts/xml'
existing = {p.stem for p in OUT_XML.glob('*.xml')}

# High-yield queries on EuropePMC for Wiley/Elsevier/Nature/AAAS/OUP/RSC/ACS bulk BST & G4 modules
queries = [
    # Wiley OA journals (Adv Sci, Small, Small Sci, InfoMat, Carbon Energy, EcoMat, SusMat, Adv Mater, Adv Energy Mater, Adv Funct Mater)
    '("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "Bi0.48Sb1.52Te3" OR "Bi0.45Sb1.55Te3" OR "Bi0.3Sb1.7Te3" OR "BiSbTe" OR "(Bi,Sb)2Te3") AND ("spark plasma" OR "hot press" OR "sintering" OR "hot deformation" OR "extrusion") AND (ISSN:2198-3844 OR ISSN:1613-6810 OR ISSN:1613-6829 OR ISSN:2688-4046 OR ISSN:2567-3165 OR ISSN:2637-9368 OR ISSN:1521-4095 OR ISSN:1614-6840 OR ISSN:1616-3028 OR ISSN:2688-4062) AND OPEN_ACCESS:Y',
    # Elsevier OA journals (iScience, Joule, Matter, Cell Rep Phys Sci, Mater Today, Mater Today Phys, Nano Energy, J Materiomics, Acta Mater, J Alloys Compd)
    '("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "Bi0.48Sb1.52Te3" OR "Bi0.45Sb1.55Te3" OR "Bi0.3Sb1.7Te3" OR "BiSbTe" OR "(Bi,Sb)2Te3") AND (ISSN:2589-0042 OR ISSN:2542-4351 OR ISSN:2590-2385 OR ISSN:2666-3864 OR ISSN:1369-7021 OR ISSN:2542-5293 OR ISSN:2211-2855 OR ISSN:2352-8478 OR ISSN:1359-6454 OR ISSN:0925-8388 OR ISSN:1385-8947 OR ISSN:2405-8440) AND OPEN_ACCESS:Y',
    # Nature/AAAS/OUP/Research/Nano-Micro Lett/EES G4 devices with BiSbTe
    '("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "Bi0.48Sb1.52Te3" OR "Bi0.46Sb1.54Te3" OR "BiSbTe" OR "(Bi,Sb)2Te3") AND "conversion efficiency" AND ("thermoelectric module" OR "single-leg" OR "unicouple" OR "power generation") AND (ISSN:2041-1723 OR ISSN:2375-2548 OR ISSN:2095-5138 OR ISSN:2639-5274 OR ISSN:2150-5551 OR ISSN:1754-5692 OR ISSN:2198-3844 OR ISSN:2542-4351 OR ISSN:2589-0042) AND OPEN_ACCESS:Y',
]

found = {}
for qi, q in enumerate(queries):
    r = requests.get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',
                     params={'query': q, 'format': 'json', 'pageSize': 200, 'resultType': 'core'}, timeout=25)
    recs = r.json().get('resultList', {}).get('result', [])
    print(f'Query {qi+1}: {len(recs)} hits')
    for rec in recs:
        pmc = rec.get('pmcid') or ''
        doi = (rec.get('doi') or '').lower().strip()
        if not pmc or not doi: continue
        tl = re.sub(r'<[^>]+>', '', html.unescape(rec.get('title') or ''))
        if any(b in tl.lower() for b in ['review', 'thin film', 'thin-film', 'flexible', 'wearable', 'pedot', 'organic', 'solar', 'sensor', 'fiber', 'inkjet', 'screen-print', 'sputter', 'hydrogel', 'ionic', 'photothermoelectric', 'ag2se', 'snte', 'gete', 'pbte', 'cu2se', 'half-heusler', 'skutterudite', 'zintl']):
            continue
        if pmc not in found:
            found[pmc] = {'pmcid': pmc, 'doi': doi, 'year': int(rec.get('pubYear') or 0),
                          'journal': rec.get('journalInfo', {}).get('journal', {}).get('title', ''), 'title': tl}

new_pmcs = [v for k, v in found.items() if k not in existing]
print(f'Filtered unique hits: {len(found)}, NEW to download: {len(new_pmcs)}')
dl = 0
for v in sorted(new_pmcs, key=lambda x: -x['year']):
    out = OUT_XML / f"{v['pmcid']}.xml"
    try:
        r = requests.get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{v['pmcid']}/fullTextXML", timeout=15)
        if r.status_code == 200 and len(r.text) > 2000:
            out.write_text(r.text, encoding='utf-8')
            dl += 1
            print(f"  [DL] [{v['year']}] {v['pmcid']:11s} | {v['doi']:30s} | {v['journal'][:22]:22s} | {v['title'][:58]}")
    except:
        pass
print(f'Downloaded {dl} new XMLs. Total XMLs now: {len(list(OUT_XML.glob("*.xml")))}')
