import re, html, pymupdf
from pathlib import Path

ROOT = Path('/Users/juleyau/code/综述')

# Inspect all local PDFs + downloaded OA XMLs/PDFs that mention conversion efficiency + p-type BiSbTe device
targets_pdf = [
    ('data/raw/pdfs/BST_2017_10.1039_c7ee02677c.pdf', 'Zheng 2017 EES'),
    ('data/raw/pdfs/BST_2018_10.1039_c8ee00290h_作者稿.pdf', 'Deng 2018 EES'),
    ('data/raw/pdfs/BST_2019_10.1039_c9ee02044f.pdf', 'Qiu 2019 EES'),
    ('data/raw/pdfs/BST_2022_10.1021_acsami.2c17532.pdf', 'Tong 2022 ACS AMI'),
    ('data/raw/pdfs/BST_2023_10.1007_s40843-023-2696-1.pdf', 'M. Liu 2024 Sci China Mater'),
    ('data/raw/pdfs/BST_2024_10.1002_advs.202400870.pdf', 'Tan 2024 Adv Sci'),
    ('data/raw/pdfs/BST_2024_10.1021_acs.nanolett.4c01304.pdf', 'W. Zhao 2024 Nano Lett'),
    ('data/raw/pdfs/BST_2024_10.1021_acsnano.4c03926.pdf', 'Jin 2024 ACS Nano'),
    ('data/raw/pdfs/BST_2025_10.1038_s41467-025-62611-2.pdf', 'Zhou 2025 Nat Commun'),
    ('data/raw/pdfs/BST_2025_10.1039_d4ee04930f.pdf', 'Mansoor 2025 EES'),
    ('data/raw/pdfs/BST_2026_10.26599_nr.2026.94909109.pdf', 'T. Ma 2026 Nano Res'),
    ('data/raw/pdfs/BST_2022_10.1021_acsami.1c23736.pdf', 'Lee 2022 ACS AMI'),
    ('data/raw/pdfs/BST_2021_10.1021_acsami.1c19172.pdf', 'Qiu 2021 ACS AMI'),
    ('data/raw/pdfs/BST_2024_10.1021_acsami.4c12307.pdf', 'Qu 2024 ACS AMI'),
    ('data/raw/pdfs/BST_2025_10.1021_acsami.5c01688.pdf', 'Cao 2025 ACS AMI'),
    ('data/raw/pdfs/BST_2024_10.1039_d4ee00866a.pdf', 'Tanvir 2024 EES'),
    ('data/raw/pdfs/BST_2020_10.1039_c9ee03446c.pdf', 'C. Li 2020 EES'),
    ('data/raw/pdfs/BST_2022_10.1002_advs.202200432.pdf', 'H. Qin 2022 Adv Sci'),
    ('review_v4_en/oa_fulltexts/pdfs/2024_10.1002_admt.202301722.pdf', 'MXene 2024 AMT'),
    ('review_v4_en/oa_fulltexts/pdfs/2026_10.1016_j.jeurceramsoc.2026.118141.pdf', 'JECS 2026'),
]

for rel, lbl in targets_pdf:
    p = ROOT / rel
    if not p.exists(): continue
    doc = pymupdf.open(p)
    txt = re.sub(r'\s+', ' ', ' '.join(pg.get_text('text') for pg in doc))
    doc.close()
    # Extract sentences mentioning efficiency, zTavg/average zT, module/unicouple/leg/pair, Tc/Th
    sents = re.split(r'(?<=[.!?])\s+', txt)
    e_s = [s for s in sents if ('efficienc' in s.lower() or 'η' in s) and '%' in s and any(k in s.lower() for k in ['module','unicouple','single','pair','leg','device','teg','generator','couple']) and len(s)<380]
    z_s = [s for s in sents if any(k in s.lower() for k in ['ztave','ztavg','zt_avg','average zt','average figure of merit','zt ave','zt avg']) and len(s)<320]
    if e_s:
        print(f'\n=== {lbl} ({p.name}) ===')
        for s in e_s[:4]: print('  [EFF]', s[:260])
        for s in z_s[:3]: print('  [ZTA]', s[:220])
