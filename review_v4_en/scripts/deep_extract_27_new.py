import re, html, pymupdf
from pathlib import Path

ROOT = Path('/Users/juleyau/code/综述')

def clean(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(s or ''))).strip()

def get_full_text(p: Path):
    if p.suffix == '.xml':
        raw = p.read_text(encoding='utf-8', errors='ignore')
        body = re.split(r'<ref-list\b', raw, maxsplit=1)[0]
        return clean(body)
    doc = pymupdf.open(p)
    t = re.sub(r'\s+', ' ', ' '.join(pg.get_text('text') for pg in doc))
    doc.close()
    return t

# Deeply inspect the results & experimental sections of key new papers to get exact Ctrl & Mod numbers
papers = [
    ('N01_Xin2026_AdvSci', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13271610.xml'),
    ('N02_Li2026_AdvSci_ZnSb', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13335580.xml'),
    ('N03_Chen2026_AdvSci_SnSe', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13672693.xml'),
    ('N04_Li2025_AdvSci_Cu3SbSe3', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC12622560.xml'),
    ('N05_Thoravat2026_Small_NaCl', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13568885.xml'),
    ('N06_Zhang2023_AdvSci_MgB2', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC10502665.xml'),
    ('N07_JECS2026_SiBST', ROOT / 'review_v4_en/oa_fulltexts/pdfs/2026_10.1016_j.jeurceramsoc.2026.118141.pdf'),
    ('N08_Xiong2026_iSci_CP', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13091770.xml'),
    ('N09_Nozar2020_iSci', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC7369584.xml'),
    ('N10_Zhuang2024_NSR', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC11495490.xml'),
    ('N11_AMT2024_MXene', ROOT / 'review_v4_en/oa_fulltexts/pdfs/2024_10.1002_admt.202301722.pdf'),
    ('N12_Giri2026_Small_WSe2', ROOT / 'data/raw/pdfs/BST_2026_10.1002_smll.202511503.pdf'),
    ('N13_Zhu2026_Langmuir', ROOT / 'data/raw/pdfs/BST_2026_10.1021_acs.langmuir.6c01597.pdf'),
    ('N14_Shen2010_EES', ROOT / 'data/raw/pdfs/BST_2010_10.1039_c0ee00012d.pdf'),
    ('N15_Wei2019_RSCAdv_Ti', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC9059881.xml'),
    ('N16_Kumari2025_STAM', ROOT / 'data/raw/pdfs/BST_2025_10.1080_27660400.2025.2586299.pdf'),
    ('N17_Hao2017_Mat_Cu', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC5503401.xml'),
    ('N18_Kim2017_Mat_Pb', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC5551806.xml'),
    ('N19_Mun2015_Mat_Fe', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC5455449.xml'),
    ('N20_Back2021_Mat_MgO', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC8151586.xml'),
    ('N21_Ioannou2024_Mat_Size', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC10820907.xml'),
    ('N22_Madavali2021_Mat_WA', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC8432709.xml'),
    ('N23_Shin2021_Mat_HT', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC8203093.xml'),
    ('N24_Kim2012_NRL_Cu', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC3265405.xml'),
    ('N25_Shen2011_JEM', ROOT / 'data/raw/pdfs/BST_2011_10.1007_s11664-011-1549-5.pdf'),
    ('N26_Keshavarz2012_JEM', ROOT / 'data/raw/pdfs/BST_2012_10.1007_s11664-012-2284-2.pdf'),
    ('N27_Metals2021_CHCM', ROOT / 'review_v4_en/oa_fulltexts/pdfs/2021_10.3390_met11071060.pdf'),
    ('G4_Sun2023_NC', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC10700503.xml'),
    ('G4_Chen2023_NC', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC10427716.xml'),
    ('G4_NTE2026_SciAdv', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC12829564.xml'),
]

out = []
for code, p in papers:
    if not p.exists(): continue
    txt = get_full_text(p)
    sents = re.split(r'(?<=[.!?])\s+', txt)
    out.append(f'\n*** {code} ***')
    # Find ALL sentences with numbers + electrical/thermal/zT/device terms
    sel = []
    for s in sents:
        if len(s) > 420: continue
        sl = s.lower()
        if any(k in sl for k in ['seebeck', 'electrical conductivity', 'resistivity', 'power factor', 'thermal conductivity', 'κl', 'κ l', 'κtot', 'κ tot', 'zt', 'figure of merit', 'conversion efficiency', 'module', 'single-leg', 'single leg', 'unicouple', 'pressing direction', 'same direction', 'hot-press', 'perpendicular', 'parallel']):
            if re.search(r'\d+(?:\.\d+)?', s) or 'direction' in sl:
                sel.append(s)
    # Deduplicate and keep most informative ~14 sentences
    for s in sel[:16]:
        out.append('  ' + s)

out_file = ROOT / 'review_v4_en/data/deep_27_extract.txt'
out_file.write_text('\n'.join(out), encoding='utf-8')
print(f'Wrote {len(out)} lines -> {out_file}')
