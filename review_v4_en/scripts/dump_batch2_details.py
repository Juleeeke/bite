import re, html, pymupdf
from pathlib import Path

ROOT = Path('/Users/juleyau/code/综述')

def clean(s):
    s = html.unescape(s or '')
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def dump_detailed(path: Path, label: str):
    if not path.exists(): return
    if path.suffix == '.xml':
        raw = path.read_text(encoding='utf-8', errors='ignore')
        body_raw = re.split(r'<ref-list\b', raw, maxsplit=1)[0]
        # Also pull table-wrap contents separately
        tables = [clean(m.group(0)) for m in re.finditer(r'<table-wrap\b.*?</table-wrap>', body_raw, re.S)]
        txt = clean(body_raw)
        doi_m = re.search(r'<article-id pub-id-type="doi">([^<]+)</article-id>', raw)
        doi = doi_m.group(1).strip() if doi_m else ''
    else:
        doc = pymupdf.open(path)
        txt = re.sub(r'\s+', ' ', ' '.join(p.get_text('text') for p in doc))
        doc.close()
        tables = []
        doi_m = re.search(r'10\.\d{4,9}/[^\s,;)\]]+', txt)
        doi = doi_m.group(0).rstrip('.') if doi_m else ''

    sents = re.split(r'(?<=[.!?])\s+', txt)
    print(f'\n==================== {label} ({path.name}) | DOI: {doi} ====================')
    for tag, pat in [
        ('DIR', r'(?:perpendicular|parallel|along)\s+to\s+(?:the\s+)?(?:press|sinter|extrusion|forging|spark|hot|axis|direction)|same\s+direction|both\s+electrical\s+and\s+thermal'),
        ('RT_PROPS', r'(?:300\s*K|303\s*K|room\s+temperature|RT).{0,160}(?:\d+(?:\.\d+)?\s*(?:μV|uV|S\s*cm|S/cm|S\s*m|W\s*m|W/m|mW))|(?:\d+(?:\.\d+)?\s*(?:μV|uV|S\s*cm|S/cm|W\s*m|W/m)).{0,100}(?:300\s*K|303\s*K|room\s+temperature)'),
        ('ZT', r'(?:\bzt\b|figure\s+of\s+merit).{0,160}\d\.\d{1,2}'),
        ('DEV', r'(?:conversion\s+efficiency|maximum\s+efficiency|ΔTmax|ΔT\s*max|single-leg|single\s+leg|unicouple|pair\s+(?:TE|thermoelectric)?\s*(?:module|device)).{0,150}(?:\d+(?:\.\d+)?\s*%|\d{2}(?:\.\d+)?\s*K)'),
    ]:
        hits = [s for s in sents if len(s) < 420 and re.search(pat, s, re.I)]
        if hits:
            print(f'  [{tag}] ({len(hits)}):')
            for h in hits[:4]:
                print('    -', h[:300])
    if tables:
        print(f'  [TABLES] ({len(tables)}):')
        for tb in tables[:2]:
            print('    - TBL:', tb[:320])

batch2 = [
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC6839625.xml', 'Wiley AdvSci 2019 Liquid-phase HD'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC10700503.xml', 'Nature NC 2023 Bi2Te3 TEG'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC10427716.xml', 'Nature NC 2023 Low-T z Mg3Bi2/BST'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC12829564.xml', 'AAAS SciAdv 2026 NTE module'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13232612.xml', 'AAAS SciAdv 2026 Corrugating vdW'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC11495490.xml', 'OUP NSR 2024 Zhuang microcooler'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC12589581.xml', 'Nature NC 2025 Liu edge dislocations'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC9059881.xml', 'RSC Adv 2019 Wei p-type BST'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC5503401.xml', 'MDPI Mat 2017 Hao Cu-BST + 6% module'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC5551806.xml', 'MDPI Mat 2017 Kim Pb-BST'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC5455449.xml', 'MDPI Mat 2015 Mun Fe-BST'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC8151586.xml', 'MDPI Mat 2021 MgO/VO2 BST'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC10820907.xml', 'MDPI Mat 2024 Ioannou particle size'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC8432709.xml', 'MDPI Mat 2021 Madavali water atomization'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC8203093.xml', 'MDPI Mat 2021 Shin powder heat treat'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC3827612.xml', 'Nature SciRep 2013 Puneet interfacial defects'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC5524901.xml', 'Nature SciRep 2017 Serrano-Sanchez BST'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC3265405.xml', 'SpringerOpen NRL 2012 Kim Cu-BST'),
    (ROOT / 'data/raw/pdfs/BST_2022_10.1007_s10853-022-07698-4.pdf', 'Springer JMS 2022 Madavali anisotropy'),
    (ROOT / 'data/raw/pdfs/BST_2017_10.1002_adma.201605140.pdf', 'Wiley AdvMater 2017 PbTe-BST'),
    (ROOT / 'data/raw/pdfs/BST_2025_10.1080_27660400.2025.2586299.pdf', 'T&F STAM 2025 Kumari SPS vs HP'),
    (ROOT / 'review_v4_en/oa_fulltexts/pdfs/2021_10.3390_met11071060.pdf', 'MDPI Metals 2021 Mech+TE BST'),
]
for p, lbl in batch2:
    dump_detailed(p, lbl)
