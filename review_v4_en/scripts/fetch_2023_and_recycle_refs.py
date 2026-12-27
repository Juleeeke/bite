import json, requests
from pathlib import Path

ROOT = Path('/Users/juleyau/code/综述')

# Use OpenAlex to get clean, high-citation verified 2023 BST papers + Bi2Te3 recycling/LCA + competing reviews
queries = [
    ("bst_2023", "Bi0.5Sb1.5Te3 thermoelectric", "publication_year:2023,type:article", 15),
    ("bst_2023", "Bi0.4Sb1.6Te3 thermoelectric", "publication_year:2023,type:article", 12),
    ("bst_2023", "BiSbTe thermoelectric module", "publication_year:2023,type:article", 10),
    ("cost_recycle", "recycling bismuth telluride thermoelectric", "type:article", 10),
    ("cost_recycle", "tellurium scarcity thermoelectric sustainability", "type:article", 8),
    ("review_comp", "bismuth telluride thermoelectric review", "publication_year:2021-2026,type:review", 12),
    ("ntype_pair", "n-type Bi2Te2.7Se0.3 thermoelectric performance", "publication_year:2018-2025,type:article", 10),
]

out = []
seen = set()
for cat, q, flt, n in queries:
    r = requests.get('https://api.openalex.org/works',
                     params={'search': q, 'filter': flt, 'sort': 'cited_by_count:desc', 'per-page': n,
                             'select': 'doi,title,publication_year,primary_location,authorships,biblio,cited_by_count'}, timeout=20)
    if r.status_code != 200: continue
    for w in r.json().get('results', []):
        doi = (w.get('doi') or '').replace('https://doi.org/', '').lower().strip()
        if not doi or doi in seen: continue
        seen.add(doi)
        src = ((w.get('primary_location') or {}).get('source') or {}).get('display_name', '')
        title = w.get('title') or ''
        yr = w.get('publication_year')
        bib = w.get('biblio') or {}
        aus = []
        for a in (w.get('authorships') or [])[:6]:
            nm = (a.get('author') or {}).get('display_name', '')
            if nm:
                parts = nm.split()
                if len(parts) >= 2:
                    aus.append(f"{parts[-1]} {' '.join(p[0] for p in parts[:-1] if p)}")
                else:
                    aus.append(nm)
        out.append({'cat': cat, 'doi': doi, 'year': yr, 'cites': w.get('cited_by_count', 0),
                    'authors': aus, 'title': title, 'journal': src,
                    'volume': bib.get('volume') or '', 'issue': bib.get('issue') or '',
                    'first_page': bib.get('first_page') or '', 'last_page': bib.get('last_page') or ''})

(ROOT / 'review_v4_en/data/openalex_extra_outer_refs.json').write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding='utf-8')
print(f'Fetched {len(out)} verified OpenAlex extra outer refs:')
for x in out:
    print(f"  [{x['cat']:12s}] {x['year']} ({x['cites']:4d}c) | {x['doi']:34s} | {x['journal'][:24]:24s} | {x['title'][:60]}")
