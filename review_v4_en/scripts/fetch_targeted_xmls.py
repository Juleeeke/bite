import json, re, html, requests
from pathlib import Path

ROOT = Path('/Users/juleyau/code/综述')
OUT_XML = ROOT / 'review_v4_en/oa_fulltexts/xml'
OUT_XML.mkdir(parents=True, exist_ok=True)

# 1. Also query EuropePMC specifically for Elsevier/Wiley/Nature/AAAS/OUP bulk BST & TEG articles
extra_pmc_ids = [
    'PMC7369584',  # Nozariasbmarz 2020 iScience 8% module
    'PMC6839625',  # 2019 Adv Sci liquid-phase hot deformation
    'PMC12829564', # 2026 Sci Adv NTE particles
    'PMC13232612', # 2026 Sci Adv corrugating vdW gaps
    'PMC13271610', # 2026 Adv Sci atomic disorder
    'PMC13335593', # 2026 Adv Sci defect driven electronic structure
    'PMC13335580', # 2026 Adv Sci coupled vacancy
    'PMC13672693', # 2026 Adv Sci interfacial reconstruction
    'PMC13568885', # 2026 Small dicing-free module
    'PMC12622560', # 2025 Adv Sci Cu3SbSe3 alloying
    'PMC13091770', # 2026 iScience cold-press sintering Bi0.3Sb1.7Te3
    'PMC11495490', # 2024 NSR Zhuang microcoolers
    'PMC10427716', # 2023 Nat Commun low-T z
    'PMC10700503', # 2023 Nat Commun Bi2Te3 TEG performance boost
    'PMC7064820',  # 2020 Research electronic transport channel protection
    'PMC12245077', # 2025 Small Sci donor-like effect
    'PMC12589581', # 2025 Nat Commun edge dislocation alignment
    'PMC11122684', # 2024 Sci Adv Cheng electronic origins
    'PMC9059881',  # 2019 RSC Adv p-type BiSbTe
    'PMC5524901',  # 2017 Sci Rep nanostructured (Bi,Sb)2Te3
    'PMC5503401',  # 2017 Materials Cu in Bi0.5Sb1.5Te3
    'PMC5551806',  # 2017 Materials Pb doping bipolar & kL
    'PMC5455449',  # 2015 Materials Fe doping Bi0.48Sb1.52Te3
    'PMC8151586',  # 2021 Materials MgO/VO2 BST
    'PMC10820907', # 2024 Materials particle size BST
    'PMC8432709',  # 2021 Materials water atomization BST
    'PMC7865327',  # 2021 Materials Bi0.5Sb1.5Te3.0
    'PMC8203093',  # 2021 Materials powder heat treatment
    'PMC3265405',  # 2012 NRL Cu-dispersed Bi0.5Sb1.5Te3
    'PMC5553525',  # 2017 Materials thermal stability MS-SPS BST
]

# Also search EuropePMC for ALL Elsevier / Wiley / Nature / AAAS / OUP / RSC / ACS OA articles with "Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "Bi0.48Sb1.52Te3" in full text + "conversion efficiency"
q_elsevier_dev = [
    '(JOURNAL:"iScience" OR JOURNAL:"Matter" OR JOURNAL:"Joule" OR JOURNAL:"Cell Rep Phys Sci" OR JOURNAL:"Mater Today" OR JOURNAL:"Mater Today Phys" OR JOURNAL:"Nano Energy" OR JOURNAL:"J Materiomics" OR JOURNAL:"Acta Mater") AND ("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "BiSbTe" OR "(Bi,Sb)2Te3") AND OPEN_ACCESS:Y',
    '("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "Bi0.48Sb1.52Te3" OR "Bi0.45Sb1.55Te3" OR "(Bi,Sb)2Te3") AND ("conversion efficiency") AND ("5." OR "6." OR "7." OR "8.") AND ("module" OR "unicouple" OR "single-leg") AND OPEN_ACCESS:Y',
]
meta_by_pmc = {}
for q in q_elsevier_dev:
    r = requests.get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',
                     params={'query': q, 'format': 'json', 'pageSize': 200, 'resultType': 'core'}, timeout=25)
    for rec in r.json().get('resultList', {}).get('result', []):
        pmc = rec.get('pmcid') or ''
        doi = (rec.get('doi') or '').lower().strip()
        if not pmc or not doi: continue
        tl = re.sub(r'<[^>]+>', '', html.unescape(rec.get('title') or ''))
        if any(b in tl.lower() for b in ['review', 'thin film', 'thin-film', 'flexible', 'wearable', 'pedot', 'organic', 'solar', 'photothermoelectric', 'sensor']):
            continue
        meta_by_pmc[pmc] = {'pmcid': pmc, 'doi': doi, 'year': rec.get('pubYear'), 'journal': rec.get('journalInfo', {}).get('journal', {}).get('title', ''), 'title': tl}
        if pmc not in extra_pmc_ids:
            extra_pmc_ids.append(pmc)

print(f'Total targeted PMCIDs to ensure downloaded: {len(extra_pmc_ids)}')
dl_ok = 0
for pmc in extra_pmc_ids:
    out = OUT_XML / f'{pmc}.xml'
    if not out.exists() or out.stat().st_size < 1500:
        try:
            r = requests.get(f'https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML', timeout=18)
            if r.status_code == 200 and len(r.text) > 2000:
                out.write_text(r.text, encoding='utf-8')
                dl_ok += 1
        except:
            pass
    else:
        dl_ok += 1

print(f'Ready XML files from targeted list: {dl_ok}/{len(extra_pmc_ids)}')
print('Additional Elsevier/Dev PMC hits discovered:')
for pmc, m in sorted(meta_by_pmc.items(), key=lambda x: str(x[1]['year']), reverse=True)[:35]:
    print(f"  [{m['year']}] {pmc:11s} | {m['doi']:32s} | {m['journal'][:22]:22s} | {m['title'][:64]}")
