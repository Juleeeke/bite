import re, html, pymupdf
from pathlib import Path

ROOT = Path('/Users/juleyau/code/综述')

def clean(s):
    s = html.unescape(s or '')
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def dump_source(path: Path, label: str):
    if path.suffix == '.xml':
        raw = path.read_text(encoding='utf-8', errors='ignore')
        body_raw = re.split(r'<ref-list\b', raw, maxsplit=1)[0]
        txt = clean(body_raw)
        doi_m = re.search(r'<article-id pub-id-type="doi">([^<]+)</article-id>', raw)
        doi = doi_m.group(1).strip() if doi_m else ''
    else:
        doc = pymupdf.open(path)
        txt = re.sub(r'\s+', ' ', ' '.join(p.get_text('text') for p in doc))
        doc.close()
        doi_m = re.search(r'10\.\d{4,9}/[^\s,;)\]]+', txt)
        doi = doi_m.group(0).rstrip('.') if doi_m else ''

    sents = re.split(r'(?<=[.!?])\s+', txt)
    # Grab measurement direction, Seebeck, conductivity, thermal conductivity, zT, zTavg, efficiency, cooling
    print(f'\n==================== {label} ({path.name}) | DOI: {doi} ====================')
    for tag, pat in [
        ('DIR', r'(?:perpendicular|parallel)\s+to\s+(?:the\s+)?(?:press|sinter|extrusion|forging|spark|hot|axis|direction)|same\s+direction|anisotrop'),
        ('S_SIG', r'(?:seebeck|electrical conductivity|power factor|σ|μV\s*K|S\s*cm|mW\s*m|W\s*m).{0,120}\d+(?:\.\d+)?'),
        ('KAPPA', r'(?:thermal conductivity|κ\s*tot|κ\s*l|κ\s*lat|lattice thermal).{0,120}\d\.\d+'),
        ('ZT', r'(?:\bzt\b|figure of merit).{0,140}\d\.\d{1,2}'),
        ('DEV', r'(?:conversion efficiency|maximum efficiency|cooling|ΔTmax|ΔT\s*max|module|unicouple|single-leg|single leg).{0,120}(?:\d+(?:\.\d+)?\s*%|\d{2}(?:\.\d+)?\s*K)'),
    ]:
        hits = []
        for s in sents:
            if len(s) > 420: continue
            if re.search(pat, s, re.I):
                if tag == 'S_SIG' and not any(u in s.lower() for u in ['μv', 'uv', 's cm', 's/cm', 's m', 's/m', 'mw m', 'mw/m', 'ω']):
                    continue
                if tag == 'KAPPA' and not any(u in s.lower() for u in ['w m', 'w/m', 'w·m', 'w⋅m']):
                    continue
                hits.append(s)
        if hits:
            print(f'  [{tag}] ({len(hits)} hits):')
            for h in hits[:4]:
                print('    -', h[:300])

sources = [
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13271610.xml', 'Wiley AdvSci 2026 PTO/BST'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13335580.xml', 'Wiley AdvSci 2026 ZnSb/BST'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13672693.xml', 'Wiley AdvSci 2026 SnSe/BST'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC12622560.xml', 'Wiley AdvSci 2025 Cu3SbSe3/BST'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13568885.xml', 'Wiley Small 2026 Dicing-free'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC13091770.xml', 'Elsevier iScience 2026 Cold-press BST'),
    (ROOT / 'review_v4_en/oa_fulltexts/xml/PMC7369584.xml', 'Elsevier iScience 2020 Nozariasbmarz 8%'),
    (ROOT / 'review_v4_en/oa_fulltexts/pdfs/2026_10.1016_j.jeurceramsoc.2026.118141.pdf', 'Elsevier JECS 2026 BST'),
    (ROOT / 'review_v4_en/oa_fulltexts/pdfs/2024_10.1002_admt.202301722.pdf', 'Wiley AMT 2024 MXene BST'),
    (ROOT / 'data/raw/pdfs/BST_2026_10.1002_smll.202511503.pdf', 'Wiley Small 2026 WSe2/BST'),
    (ROOT / 'data/raw/pdfs/BST_2026_10.1021_acs.langmuir.6c01597.pdf', 'ACS Langmuir 2026 Zhu BST'),
    (ROOT / 'data/raw/pdfs/BST_2010_10.1039_c0ee00012d.pdf', 'RSC EES 2010 Shen HD BST'),
]
for p, lbl in sources:
    if p.exists():
        dump_source(p, lbl)
