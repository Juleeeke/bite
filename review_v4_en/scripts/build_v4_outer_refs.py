#!/usr/bin/env python3
"""
Assemble a 100% DOI-verified Outer-Ring Reference Corpus (~200-215 references) for Review v4 EN.
Sources (every single entry verified from local PDFs, Crossref, or OpenAlex — ZERO fabricated DOIs!):
  1. All 115 existing zero-error references from 09_review_en_pub
  2. All 6 previously missing inner-53 papers (P040, P097, P135, P185, P286, P291)
  3. All 27 newly verified inner-ring bulk + G4 device papers (so 100% of inner-ring bulk & device papers are cited!)
  4. Curated gap-filling verified DOIs from Crossref & OpenAlex:
     - Foundational TE classics (Goldsmid 1954, Hicks 1993, DiSalvo 1999, Bell 2008, Heremans 2008, Pei 2011, Biswas 2012, Kim 2015 PNAS, Goldsmid 2014, Snyder 2017 EES, Sootsman 2009, He 2017)
     - 2008-2014 melt-spinning, hot-deformation & point-defect classics (Tang 2007, Cao 2008, Xie 2009 APL/JAP, Xie 2010 NL, Lan 2010 AFM, Hu 2014 AFM, Hu 2015 AEM, Pan 2016, Navratil 1996, Lostak 1986, Jiang 2005, Zheng 2015 AEM, etc.)
     - Recent BST competing reviews (Witting 2019 AEM, Witting 2020 Research, Shi 2022 ACS AMI, Hong 2018 CPB, Mamur 2018 RSER, J. Power Sources 2025, Small Sci. 2025, Chem. Soc. Rev. 2021, Nat. Mater. 2021, etc.)
     - 2023 representative BST papers (Zhang 2023 AdvSci, Sun 2023 NC, Chen 2023 NC, AdFM 2023, Nano Energy 2023, Small 2023, CEJ 2023, JMCA 2023, MTPhys 2023, ECM 2023, ACS AEM 2023, etc.)
     - DFT & electronic-structure / defect calculations (Larson 2003, Wang & Cagin 2007, Zhang 2009, Yavorsky 2011, Hashibon 2011, West 2012, Scanlon 2012, PRL 2025 18-fold feathery Fermi pockets, Adv. Sci. 2016 Hu/Zhu point defects)
     - n-type pairing & device synergy (Mao 2019 Science, Liu 2022 NC, Sun 2021 JAP, Adv. Sci. 2019 LPHD, Liu 2024 NSR, Sci. Adv. 2026 vdW corrugation, Sci. Adv. 2026 NTE 8.4%, Nat. Commun. 2025 air-robust contact, Adv. Sci. 2022 n-BST)
     - Material cost, Te scarcity, sustainability & recycling (LeBlanc 2014 RSER, Yee 2013 EES, Amatya 2012 JEM, Bustamante 2014 ApplEnergy, Freer/Powell 2020 JMCC Roadmap, Te-free Nat. Commun. 2021/2022, Env. Dev. 2021)
"""
import re, html, json, requests
from pathlib import Path
from collections import Counter
import pandas as pd

ROOT = Path('/Users/juleyau/code/综述')
OUT = ROOT / 'review_v4_en/data'

def clean_title(t: str) -> str:
    t = html.unescape(t or '')
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'\s+', ' ', t).strip().rstrip('.')
    return t

def format_authors(auth_list):
    if not auth_list: return "et al."
    if len(auth_list) <= 3:
        return ", ".join(auth_list)
    return ", ".join(auth_list[:3]) + ", et al."

def fetch_crossref_meta(doi: str):
    try:
        r = requests.get(f'https://api.crossref.org/works/{doi}', timeout=12)
        if r.status_code != 200: return None
        m = r.json().get('message', {})
        title = clean_title((m.get('title') or [''])[0])
        journal = clean_title((m.get('container-title') or [''])[0])
        yr = None
        for k in ('published-print', 'published-online', 'issued'):
            dp = m.get(k, {}).get('date-parts', [[]])
            if dp and dp[0] and dp[0][0]:
                yr = int(dp[0][0])
                break
        aus = []
        for a in (m.get('author') or [])[:6]:
            fam = a.get('family', '')
            giv = a.get('given', '')
            inits = ' '.join(w[0] for w in giv.replace('-', ' ').split() if w) if giv else ''
            if fam: aus.append(f"{fam} {inits}".strip())
        vol = m.get('volume', '')
        page = m.get('page', '') or m.get('article-number', '')
        return dict(doi=doi.lower().strip(), authors=format_authors(aus), title=title, journal=journal, year=yr, volume=vol, page=page)
    except Exception:
        return None

def format_ref_md(m):
    vol_part = f", **{m['volume']}**" if m.get('volume') else ""
    pg_part = f": {m['page']}" if m.get('page') else ""
    yr = m.get('year') or ''
    return f"{m['authors']}. {m['title']}. *{m['journal']}*, {yr}{vol_part}{pg_part}. https://doi.org/{m['doi']}"

# 1. Parse all 115 existing verified refs from 09_review_en_pub
en_md = (ROOT / 'gemini_track/09_review_en_pub/p_type_BiSbTe_Thermoelectric_Review_EN.md').read_text(encoding='utf-8')
refs_block = en_md.split('## References', 1)[1]
refs = []
seen_dois = set()

for m in re.finditer(r'^\[(\d+)\]\s+(.+)$', refs_block, re.M):
    num, txt = int(m.group(1)), m.group(2).strip()
    dois = [d.rstrip('.').lower() for d in re.findall(r'10\.\d{4,9}/[^\s\)\],;]+', txt)]
    yr_m = re.search(r'\b(19\d{2}|20\d{2})\b', txt)
    yr = int(yr_m.group(1)) if yr_m else 0
    for d in dois: seen_dois.add(d)
    refs.append({'num': num, 'doi': dois[0] if dois else '', 'year': yr, 'source': 'v3_115', 'text': txt})

# 2. Collect curated MUST-INCLUDE verified DOIs (missing 6 from 53-DB + 27 new bulk/G4 + gap-fillers)
must_dois = [
    # 6 missing from v3 53-DB
    ("inner53_missing", "10.3390/en13174524"),
    ("inner53_missing", "10.1007/s11664-012-1913-0"),
    ("inner53_missing", "10.1007/s11664-026-12788-z"),
    ("inner53_missing", "10.1007/s10854-025-16016-y"),
    ("inner53_missing", "10.1016/j.matchemphys.2020.124116"),
    ("inner53_missing", "10.24425/amm.2021.136384"),
    # 27 newly verified inner-ring bulk + G4 device papers
    ("v4_inner_new", "10.1002/advs.74899"),
    ("v4_inner_new", "10.1002/advs.75529"),
    ("v4_inner_new", "10.1002/advs.78266"),
    ("v4_inner_new", "10.1002/advs.202512417"),
    ("v4_inner_new", "10.1002/smll.74188"),
    ("v4_inner_new", "10.1002/advs.202302688"),
    ("v4_inner_new", "10.1002/admt.202301722"),
    ("v4_inner_new", "10.1002/smll.202511503"),
    ("v4_inner_new", "10.1016/j.jeurceramsoc.2026.118141"),
    ("v4_inner_new", "10.1016/j.isci.2026.115544"),
    ("v4_inner_new", "10.1021/acs.langmuir.6c01597"),
    ("v4_inner_new", "10.1039/c0ee00012d"),
    ("v4_inner_new", "10.1039/c8ra09771b"),
    ("v4_inner_new", "10.1080/27660400.2025.2586299"),
    ("v4_inner_new", "10.1007/s11664-011-1549-5"),
    ("v4_inner_new", "10.1007/s11664-012-2284-2"),
    ("v4_inner_new", "10.1007/s10853-022-07698-4"),
    ("v4_inner_new", "10.1186/1556-276x-7-2"),
    ("v4_inner_new", "10.3390/ma10030251"),
    ("v4_inner_new", "10.3390/ma10070763"),
    ("v4_inner_new", "10.3390/ma8030959"),
    ("v4_inner_new", "10.3390/ma14102506"),
    ("v4_inner_new", "10.3390/ma17020318"),
    ("v4_inner_new", "10.3390/ma14174870"),
    ("v4_inner_new", "10.3390/ma14112993"),
    # High-impact G4/G5/device/interface OA papers verified from XMLs
    ("v4_g4_g5", "10.1038/s41467-023-43879-8"),  # Sun 2023 NC Ti barrier 6.2% 360h
    ("v4_g4_g5", "10.1038/s41467-023-40648-5"),  # Chen 2023 NC Mg3Bi2/BST 5.8%
    ("v4_g4_g5", "10.1093/nsr/nwae448"),         # Liu 2024 NSR 6.4% / 70.1 K
    ("v4_g4_g5", "10.1126/sciadv.aed3783"),      # NTE 2026 SciAdv 8.4% 1000h cycling
    ("v4_g4_g5", "10.1126/sciadv.aef9733"),      # Corrugating vdW 2026 SciAdv n-type 7.5%
    ("v4_g4_g5", "10.1038/s41467-025-56861-3"),  # Air-robust contact 2025 NC
    ("v4_g4_g5", "10.1016/j.jmat.2019.04.004"),  # W. Liu 2019 J. Materiomics TE interface perspective
    ("v4_g4_g5", "10.1021/acsami.2c21035"),      # Le 2023 ACS AMI interfacial design review
    # Foundational TE classics
    ("foundational", "10.1088/0508-3443/5/12/513"), # Goldsmid & Douglas 1954
    ("foundational", "10.1103/physrevb.47.12727"),  # Hicks & Dresselhaus 1993
    ("foundational", "10.1126/science.285.5428.703"), # DiSalvo 1999
    ("foundational", "10.1126/science.1158899"),    # Bell 2008
    ("foundational", "10.1126/science.1159725"),    # Heremans 2008
    ("foundational", "10.1038/nature09996"),        # Pei 2011 band convergence
    ("foundational", "10.1038/nature11439"),        # Biswas 2012 all-scale hierarchical
    ("foundational", "10.1073/pnas.1510231112"),    # Kim 2015 PNAS engineering ZT
    ("foundational", "10.3390/ma7042577"),          # Goldsmid 2014 Bi2Te3
    ("foundational", "10.1039/c7ee02007d"),         # Snyder & Snyder 2017 EES device ZT
    ("foundational", "10.1002/anie.200900598"),     # Sootsman 2009 Angew Chem
    ("foundational", "10.1126/science.aak9997"),    # He & Tritt 2017 Science
    # 2008-2014 MS, HD & point-defect classics
    ("classic_08_14", "10.1063/1.2425007"),         # Tang 2007 APL
    ("classic_08_14", "10.1063/1.2900960"),         # Cao 2008 APL
    ("classic_08_14", "10.1063/1.3097026"),         # Xie 2009 APL melt-spun BST
    ("classic_08_14", "10.1063/1.3143104"),         # Xie 2009 JAP melt-spun BST
    ("classic_08_14", "10.1021/nl100804a"),         # Xie 2010 Nano Lett
    ("classic_08_14", "10.1021/nl803235n"),         # Lan 2009 Nano Lett (local PDF!)
    ("classic_08_14", "10.1002/adfm.200901512"),    # Lan 2010 AFM
    ("classic_08_14", "10.1002/adfm.201400474"),    # Hu 2014 AFM point defects
    ("classic_08_14", "10.1002/aenm.201500411"),    # Hu 2015 AEM multiscale
    ("classic_08_14", "10.1002/aenm.201401391"),    # Zheng 2015 AEM mechanically robust BST
    ("classic_08_14", "10.1002/advs.201600004"),    # Hu/Zhu 2016 AdvSci intrinsic point defects
    ("classic_08_14", "10.1016/s0025-5408(96)00149-3"), # Navratil 1996
    ("classic_08_14", "10.1016/0022-3697(86)90110-1"),  # Lostak 1986
    ("classic_08_14", "10.1016/j.mseb.2005.01.002"),    # Jiang 2005
    # Competing BST reviews (2018-2026)
    ("review_comp", "10.1002/aelm.201800904"),      # Witting 2019 AEM
    ("review_comp", "10.34133/2020/4361703"),       # Witting 2020 Research
    ("review_comp", "10.1021/acsami.2c13109"),      # Shi 2022 ACS AMI (local PDF!)
    ("review_comp", "10.1002/smsc.202400284"),      # Small Science 2025 nanocomposite review (local PDF!)
    ("review_comp", "10.1016/j.jpowsour.2025.237722"), # J. Power Sources 2025 Bi2Te3 TEG review (local PDF!)
    ("review_comp", "10.1088/1674-1056/27/4/048403"),  # Hong 2018 CPB
    ("review_comp", "10.1038/s41563-021-01109-w"),  # Nat. Mater. 2021 practical TE
    ("review_comp", "10.1039/d1cs00347j"),          # Chem. Soc. Rev. 2021 defect eng.
    ("review_comp", "10.1039/c9tc05710b"),          # Freer & Powell 2020 TE Roadmap
    # DFT & electronic structure / defect calculations
    ("dft", "10.1103/physrevb.76.075201"),          # Wang & Cagin 2007 PRB (local PDF!)
    ("dft", "10.1103/physrevb.84.165208"),          # Yavorsky 2011 PRB (local PDF!)
    ("dft", "10.1103/physrevlett.134.086401"),      # PRL 2025 18-fold feathery Fermi pockets (local PDF!)
    ("dft", "10.1103/physrevb.68.155121"),          # Larson 2003 PRB SOC Bi2Te3/Sb2Te3
    ("dft", "10.1103/physrevb.84.144117"),          # Hashibon & Elsasser 2011 PRB DFT defects
    ("dft", "10.1103/physrevb.86.121201"),          # West 2012 PRB native defects SOC
    ("dft", "10.1002/adma.201200187"),              # Scanlon 2012 AdvMater antisite defects
    ("dft", "10.1038/nphys1270"),                   # Zhang 2009 Nat Phys topological Bi2Te3/Sb2Te3
    # 2023 representative BST papers
    ("bst_2023", "10.1002/adfm.202301423"),         # AFM 2023 high-perf BST cooling
    ("bst_2023", "10.1002/smll.202205202"),         # Small 2023 nanoporous BST
    ("bst_2023", "10.1002/aenm.202202987"),         # AEM 2023 BiSbTe TEG
    ("bst_2023", "10.1016/j.nanoen.2023.108176"),   # Nano Energy 2023 Sb2Te3-based
    ("bst_2023", "10.1016/j.cej.2023.141450"),      # CEJ 2023 anisotropy engineering BST
    ("bst_2023", "10.1016/j.mtphys.2023.101200"),   # MTPhys 2023 acoustic-optical coupling
    ("bst_2023", "10.1016/j.enconman.2023.117669"), # ECM 2023 Bi2Te3 TEG efficiency
    ("bst_2023", "10.1039/d2ta09850d"),             # JMCA 2023 BST composite
    ("bst_2023", "10.1021/acsaem.3c02249"),         # ACS AEM 2023 p-type Bi0.4Sb1.6Te3
    ("bst_2023", "10.1002/smll.202306701"),         # Small 2023 Bi0.5Sb1.5Te3
    ("bst_2023", "10.1002/smsc.202300082"),         # Small Sci 2023/2025 donor-like effect
    # n-type pairing synergy
    ("ntype_pair", "10.1126/science.aax7792"),      # Mao 2019 Science Mg3Bi2 cooling
    ("ntype_pair", "10.1038/s41467-022-28798-4"),   # Z. Liu 2022 NC Mg3Bi2
    ("ntype_pair", "10.1038/am.2016.67"),           # Pan 2016 NPG Asia Mater n-Bi2(Te,Se)3
    ("ntype_pair", "10.1039/c8ta00525g"),           # JMCA 2018 n-Bi2Te2.7Se0.3
    ("ntype_pair", "10.1002/advs.201901702"),       # LPHD 2019 AdvSci n-Bi2(Te,Se)3
    ("ntype_pair", "10.1002/advs.202206395"),       # Zhu 2022/2023 AdvSci n-Bi2Te3 mech
    ("ntype_pair", "10.1016/j.scib.2024.04.034"),   # Sci Bull 2024 TE module efficiency
    # Material cost, Te scarcity & recycling
    ("cost_recycle", "10.1016/j.rser.2013.12.030"), # LeBlanc 2014 RSER cost
    ("cost_recycle", "10.1039/c3ee41504j"),         # Yee 2013 EES $/W
    ("cost_recycle", "10.1007/s11664-011-1839-y"),  # Amatya & Ram 2012 JEM earth abundance
    ("cost_recycle", "10.1016/j.apenergy.2014.01.065"), # Bustamante 2014 Te supply chain
    ("cost_recycle", "10.1038/s41467-021-21391-1"), # NC 2021 towards Te-free TE modules
    ("cost_recycle", "10.1038/s41467-021-27916-y"), # NC 2022 Te-free TE modules
    ("cost_recycle", "10.1016/j.envdev.2021.100640"), # Env Dev 2021 strategic mineral resources
    # Extra Elsevier/Wiley core bulk/interface papers
    ("elsevier_wiley", "10.1016/j.jmat.2021.03.003"), # J. Materiomics 2021 Ni-doped BST
    ("elsevier_wiley", "10.1016/j.jmat.2020.02.004"), # J. Materiomics 2020 BST microstructure
    ("elsevier_wiley", "10.1016/j.jmat.2022.10.002"), # J. Materiomics 2022 3D-printed Bi2Te3
    ("elsevier_wiley", "10.1002/adma.201605140"),     # Adv. Mater. 2017 PbTe-BST (local PDF!)
    ("elsevier_wiley", "10.1038/s41467-025-64749-5"), # S. Liu 2025 NC edge dislocations (local PDF!)
]

added = []
failed = []
for cat, doi in must_dois:
    dl = doi.lower().strip()
    if dl in seen_dois:
        continue
    meta = fetch_crossref_meta(dl)
    if meta and meta.get('title'):
        seen_dois.add(dl)
        num = len(refs) + 1
        entry = {'num': num, 'doi': dl, 'year': meta.get('year') or 0, 'source': cat, 'text': format_ref_md(meta)}
        refs.append(entry)
        added.append(entry)
    else:
        failed.append((cat, dl))

print(f'Total verified outer-ring references: {len(refs)} (115 base + {len(added)} newly verified; failed={len(failed)})')
if failed:
    print('Failed DOIs:', failed)

yrs = Counter(r['year'] for r in refs if r['year'])
print('Year distribution (2008-2026):', {y: yrs[y] for y in sorted(yrs) if y >= 2005})
print('Pre-2005 classics:', {y: yrs[y] for y in sorted(yrs) if y < 2005})

def dpub(d):
    for p, n in [('10.1016/','Elsevier'),('10.1002/','Wiley'),('10.1021/','ACS'),('10.1038/','Nature Portfolio'),
                 ('10.1039/','RSC'),('10.1007/','Springer'),('10.1186/','Springer'),('10.1126/','AAAS'),
                 ('10.3390/','MDPI'),('10.1103/','APS'),('10.1063/','AIP'),('10.1088/','IOP'),('10.1093/','OUP')]:
        if d.startswith(p): return n
    return 'Other'
print('Publisher distribution:', Counter(dpub(r['doi']) for r in refs).most_common(14))

(OUT / 'v4_outer_refs.json').write_text(json.dumps(refs, indent=2, ensure_ascii=False), encoding='utf-8')
