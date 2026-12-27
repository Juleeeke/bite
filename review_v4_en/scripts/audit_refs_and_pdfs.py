import re, json, pandas as pd
from pathlib import Path
from collections import Counter

ROOT = Path('/Users/juleyau/code/综述')
en_md = (ROOT / 'gemini_track/09_review_en_pub/p_type_BiSbTe_Thermoelectric_Review_EN.md').read_text(encoding='utf-8')
refs_block = en_md.split('## References', 1)[1]
refs = []
for m in re.finditer(r'^\[(\d+)\]\s+(.+)$', refs_block, re.M):
    num, txt = int(m.group(1)), m.group(2).strip()
    dois = re.findall(r'10\.\d{4,9}/[^\s\)\],;]+', txt)
    refs.append({'old_num': num, 'text': txt, 'dois': [d.rstrip('.') for d in dois]})

ref_dois = set(d.lower() for r in refs for d in r['dois'])
print(f'Existing EN refs: {len(refs)}, unique DOIs: {len(ref_dois)}')

inv = pd.read_csv(ROOT / 'data/localization/inventory.csv')
local_inv = inv[inv['status'] == '已有全文'].copy()
print(f'Local PDFs in inventory: {len(local_inv)}')

missing_local = []
for _, r in local_inv.iterrows():
    doi = str(r['doi']).strip().lower() if pd.notna(r['doi']) else ''
    if doi and doi not in ref_dois:
        missing_local.append((int(r['metadata_year']) if pd.notna(r['metadata_year']) else 0, doi, str(r['title'])[:75], str(r['pdf'])))

print(f'Local PDFs NOT in existing 115 refs: {len(missing_local)}')
for x in sorted(missing_local, key=lambda t: -t[0])[:40]:
    print(f'  [{x[0]}] {x[1]:34s} | {x[2]}')

# Also check year distribution of existing 115 refs
yrs = []
for r in refs:
    ms = re.findall(r'\b(19\d{2}|20\d{2})\b', r['text'])
    if ms: yrs.append(int(ms[0]))
print('\nExisting 115 refs year counts:', dict(sorted(Counter(yrs).items())))
