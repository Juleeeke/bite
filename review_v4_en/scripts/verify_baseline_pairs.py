import re, html, pymupdf
from pathlib import Path

ROOT = Path('/Users/juleyau/code/综述')
def clean(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(s or ''))).strip()

# Extract ALL sentences mentioning pristine/undoped/x=0/control ZT or percentage improvement for each new bulk paper
checks = [
    ('Xin2026', ROOT/'review_v4_en/oa_fulltexts/xml/PMC13271610.xml'),
    ('Li2026_ZnSb', ROOT/'review_v4_en/oa_fulltexts/xml/PMC13335580.xml'),
    ('Chen2026_SnSe', ROOT/'review_v4_en/oa_fulltexts/xml/PMC13672693.xml'),
    ('Li2025_Cu3SbSe3', ROOT/'review_v4_en/oa_fulltexts/xml/PMC12622560.xml'),
    ('Thoravat2026_NaCl', ROOT/'review_v4_en/oa_fulltexts/xml/PMC13568885.xml'),
    ('Zhang2023_MgB2', ROOT/'review_v4_en/oa_fulltexts/xml/PMC10502665.xml'),
    ('JECS2026_Si', ROOT/'review_v4_en/oa_fulltexts/pdfs/2026_10.1016_j.jeurceramsoc.2026.118141.pdf'),
    ('Xiong2026_iSci', ROOT/'review_v4_en/oa_fulltexts/xml/PMC13091770.xml'),
    ('Zhuang2024_NSR', ROOT/'review_v4_en/oa_fulltexts/xml/PMC11495490.xml'),
    ('AMT2024_MXene', ROOT/'review_v4_en/oa_fulltexts/pdfs/2024_10.1002_admt.202301722.pdf'),
    ('Wei2019_Ti', ROOT/'review_v4_en/oa_fulltexts/xml/PMC9059881.xml'),
    ('Hao2017_Cu', ROOT/'review_v4_en/oa_fulltexts/xml/PMC5503401.xml'),
    ('Kim2017_Pb', ROOT/'review_v4_en/oa_fulltexts/xml/PMC5551806.xml'),
    ('Mun2015_Fe', ROOT/'review_v4_en/oa_fulltexts/xml/PMC5455449.xml'),
    ('Back2021_MgO', ROOT/'review_v4_en/oa_fulltexts/xml/PMC8151586.xml'),
    ('Ioannou2024_Size', ROOT/'review_v4_en/oa_fulltexts/xml/PMC10820907.xml'),
    ('Madavali2021_WA', ROOT/'review_v4_en/oa_fulltexts/xml/PMC8432709.xml'),
    ('Shin2021_HT', ROOT/'review_v4_en/oa_fulltexts/xml/PMC8203093.xml'),
    ('Kim2012_Cu', ROOT/'review_v4_en/oa_fulltexts/xml/PMC3265405.xml'),
    ('Shen2010_EES', ROOT/'data/raw/pdfs/BST_2010_10.1039_c0ee00012d.pdf'),
    ('Shen2011_JEM', ROOT/'data/raw/pdfs/BST_2011_10.1007_s11664-011-1549-5.pdf'),
    ('Keshavarz2012_JEM', ROOT/'data/raw/pdfs/BST_2012_10.1007_s11664-012-2284-2.pdf'),
    ('Zhu2026_Langmuir', ROOT/'data/raw/pdfs/BST_2026_10.1021_acs.langmuir.6c01597.pdf'),
    ('Madavali2022_JMS', ROOT/'data/raw/pdfs/BST_2022_10.1007_s10853-022-07698-4.pdf'),
    ('Kumari2025_STAM', ROOT/'data/raw/pdfs/BST_2025_10.1080_27660400.2025.2586299.pdf'),
    ('Metals2021_CHCM', ROOT/'review_v4_en/oa_fulltexts/pdfs/2021_10.3390_met11071060.pdf'),
]

for lbl, p in checks:
    if not p.exists(): continue
    if p.suffix == '.xml':
        txt = clean(re.split(r'<ref-list\b', p.read_text(encoding='utf-8', errors='ignore'), maxsplit=1)[0])
    else:
        doc = pymupdf.open(p)
        txt = re.sub(r'\s+', ' ', ' '.join(pg.get_text('text') for pg in doc))
        doc.close()
    sents = re.split(r'(?<=[.!?])\s+', txt)
    hits = [s for s in sents if len(s)<350 and re.search(r'\bzt\b|figure\s+of\s+merit', s, re.I) and re.search(r'\d\.\d', s) and any(k in s.lower() for k in ['pristine','undoped','pure','matrix','x = 0','x=0','sample 1','baseline','reference','from ','to ','%', 'compared', 'zm', 'hp', 'sps', '300 k', '303 k', 'room temperature', 'peak', 'maximum', 'highest'])]
    print(f'=== {lbl} ===')
    for h in hits[:4]:
        print('  ', h[:260])
