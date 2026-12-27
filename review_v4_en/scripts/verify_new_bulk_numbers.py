import re, html, pymupdf
from pathlib import Path

ROOT = Path('/Users/juleyau/code/综述')

def clean(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(s or ''))).strip()

def get_text(p: Path):
    if p.suffix == '.xml':
        raw = p.read_text(encoding='utf-8', errors='ignore')
        body = re.split(r'<ref-list\b', raw, maxsplit=1)[0]
        return clean(body)
    else:
        doc = pymupdf.open(p)
        t = re.sub(r'\s+', ' ', ' '.join(pg.get_text('text') for pg in doc))
        doc.close()
        return t

# Focus on extracting exact Ctrl vs Mod sentences for our high-confidence new bulk p-type BST papers
targets = [
    ('NEW01_Xin2026_AdvSci', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13271610.xml'),
    ('NEW02_Li2026_AdvSci_ZnSb', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13335580.xml'),
    ('NEW03_Chen2026_AdvSci_SnSe', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13672693.xml'),
    ('NEW04_Li2025_AdvSci_Cu3SbSe3', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC12622560.xml'),
    ('NEW05_Thoravat2026_Small_NaCl', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13568885.xml'),
    ('NEW06_Zhang2023_AdvSci_Gibbs', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC10502665.xml'),
    ('NEW07_Abbey2024_AdvSci_Chiral', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC11425292.xml'),
    ('NEW08_JECS2026_SiBST', ROOT / 'review_v4_en/oa_fulltexts/pdfs/2026_10.1016_j.jeurceramsoc.2026.118141.pdf'),
    ('NEW09_Xiong2026_iSci_ColdPress', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13091770.xml'),
    ('NEW10_AMT2024_MXene', ROOT / 'review_v4_en/oa_fulltexts/pdfs/2024_10.1002_admt.202301722.pdf'),
    ('NEW11_Giri2026_Small_WSe2', ROOT / 'data/raw/pdfs/BST_2026_10.1002_smll.202511503.pdf'),
    ('NEW12_Zhuang2024_NSR', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC11495490.xml'),
    ('NEW13_Liu2024_NSR_Plain', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC11737397.xml'),
    ('NEW14_Sun2023_NC_TEG', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC10700503.xml'),
    ('NEW15_Zhu2026_Langmuir', ROOT / 'data/raw/pdfs/BST_2026_10.1021_acs.langmuir.6c01597.pdf'),
    ('NEW16_Shen2010_EES', ROOT / 'data/raw/pdfs/BST_2010_10.1039_c0ee00012d.pdf'),
    ('NEW17_Wei2019_RSCAdv_Ti', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC9059881.xml'),
    ('NEW18_Kumari2025_STAM', ROOT / 'data/raw/pdfs/BST_2025_10.1080_27660400.2025.2586299.pdf'),
    ('NEW19_Puneet2013_SciRep', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC3827612.xml'),
    ('NEW20_Hao2017_Mat_Cu', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC5503401.xml'),
    ('NEW21_Kim2017_Mat_Pb', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC5551806.xml'),
    ('NEW22_Mun2015_Mat_Fe', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC5455449.xml'),
    ('NEW23_Back2021_Mat_MgO', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC8151586.xml'),
    ('NEW24_Ioannou2024_Mat_Size', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC10820907.xml'),
    ('NEW25_Madavali2021_Mat_WA', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC8432709.xml'),
    ('NEW26_Shin2021_Mat_HT', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC8203093.xml'),
    ('NEW27_Kim2012_NRL_Cu', ROOT / 'review_v4_en/oa_fulltexts/xml/PMC3265405.xml'),
    ('NEW28_Metals2021_CHCM', ROOT / 'review_v4_en/oa_fulltexts/pdfs/2021_10.3390_met11071060.pdf'),
]

out_lines = []
for code, p in targets:
    if not p.exists():
        out_lines.append(f'=== {code}: MISSING {p.name} ===')
        continue
    txt = get_text(p)
    sents = re.split(r'(?<=[.!?])\s+', txt)
    out_lines.append(f'\n================ {code} ({p.name}) ================')
    # Extract Experimental/Methods direction sentence
    dir_s = [s for s in sents if len(s)<350 and re.search(r'(?:perpendicular|parallel)\s+to\s+(?:the\s+)?(?:press|sinter|extrusion|forging|spark|hot|axis|direction)|same\s+direction|both\s+electrical\s+and\s+thermal|isotropic', s, re.I)]
    for s in dir_s[:2]: out_lines.append('  [DIR] ' + s)
    # Extract sentences mentioning baseline/pristine/undoped + numbers
    num_s = [s for s in sents if len(s)<380 and re.search(r'(?:pristine|undoped|matrix|pure|unmodified|x\s*=\s*0|baseline|commercial|reference|compared\s+to|increased\s+from|decreased\s+from|drops?\s+from|rises?\s+from|improves?\s+from|from\s+\d)', s, re.I) and re.search(r'(?:\bzt\b|seebeck|conductivity|κ|power factor|μv|s\s*cm|s/cm|w\s*m|w/m)', s, re.I)]
    for s in num_s[:7]: out_lines.append('  [CMP] ' + s)
    # Also peak zT / zTavg / device efficiency
    pk_s = [s for s in sents if len(s)<360 and re.search(r'(?:peak\s+zt|maximum\s+zt|zt\s*max|ztmax|average\s+zt|zt\s*ave|ztavg|zt_avg|conversion\s+efficiency|ΔT\s*max)', s, re.I) and re.search(r'\d\.\d', s)]
    for s in pk_s[:4]: out_lines.append('  [PKD] ' + s)

out_p = ROOT / 'review_v4_en/data/new_28_verbatim_extract.txt'
out_p.write_text('\n'.join(out_lines), encoding='utf-8')
print(f'Wrote {len(out_lines)} lines -> {out_p}')
