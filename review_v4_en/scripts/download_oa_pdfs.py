import os, re, json, requests
from pathlib import Path
import pymupdf

ROOT = Path('/Users/juleyau/code/综述')
OUT_PDF = ROOT / 'review_v4_en/oa_fulltexts/pdfs'
OUT_PDF.mkdir(parents=True, exist_ok=True)

oa = json.load(open(ROOT / 'review_v4_en/data/openalex_oa_candidates.json'))
# Also query OpenAlex specifically for Journal of Materiomics (Elsevier Gold OA) + JMRT + Adv Sci + Nat Commun + Sci Adv + Natl Sci Rev with pdf_url
extra_oa_q = [
    ('Bi0.5Sb1.5Te3', 'is_oa:true,type:article,primary_location.source.issn:2352-8478|2238-7854|2468-2179|2589-0042|2198-3844|2041-1723|2375-2548|2095-5138|2637-9368'),
    ('Bi0.4Sb1.6Te3', 'is_oa:true,type:article,primary_location.source.issn:2352-8478|2238-7854|2468-2179|2589-0042|2198-3844|2041-1723|2375-2548|2095-5138|2637-9368'),
    ('BiSbTe thermoelectric', 'is_oa:true,type:article,primary_location.source.issn:2352-8478|2238-7854|2468-2179|2589-0042|2198-3844|2041-1723|2375-2548|2095-5138|2637-9368'),
    ('(Bi,Sb)2Te3 thermoelectric', 'is_oa:true,type:article,primary_location.source.issn:2352-8478|2238-7854|2468-2179|2589-0042|2198-3844|2041-1723|2375-2548|2095-5138|2637-9368'),
]
by_doi = {x['doi']: x for x in oa}
for q, flt in extra_oa_q:
    r = requests.get('https://api.openalex.org/works',
                     params={'search': q, 'filter': flt, 'per-page': 100,
                             'select': 'doi,title,publication_year,primary_location,best_oa_location,authorships,cited_by_count,ids'}, timeout=25)
    if r.status_code == 200:
        for w in r.json().get('results', []):
            doi = (w.get('doi') or '').replace('https://doi.org/', '').lower().strip()
            if not doi or doi in by_doi: continue
            pdf_url = (w.get('best_oa_location') or {}).get('pdf_url') or ''
            pmcid = ((w.get('ids') or {}).get('pmcid') or '').replace('https://www.ncbi.nlm.nih.gov/pmc/articles/', '').strip('/')
            src = ((w.get('primary_location') or {}).get('source') or {}).get('display_name', '')
            by_doi[doi] = {
                'doi': doi, 'pmcid': pmcid, 'year': w.get('publication_year') or 0,
                'journal': src, 'title': w.get('title', '') or '', 'pdf_url': pdf_url,
                'cites': w.get('cited_by_count', 0), 'in53': False,
                'pub': 'Elsevier' if doi.startswith('10.1016/') else ('Wiley' if doi.startswith('10.1002/') else doi.split('/')[0])
            }

# Filter Elsevier/Wiley/Nature/AAAS/OUP/RSC OA candidates with pdf_url and bulk BST title
targets = []
for v in by_doi.values():
    if v.get('in53'): continue
    tl = (v.get('title') or '').lower()
    if any(b in tl for b in ['review', 'thin film', 'thin-film', 'flexible', 'wearable', 'pedot', 'organic', 'nanowire', 'sputter', 'fiber', 'sensor', 'mg3sb2', 'ag2se', 'snte', 'gete', 'pbte', 'cu2se', 'skutterudite']):
        continue
    if not any(k in tl for k in ['bisbte', 'sb1.', 'sb2-', '(bi,sb)', 'bi-sb-te', 'bismuth antimony', 'bi2te3', 'bismuth telluride']):
        continue
    if v.get('pdf_url') or v.get('pmcid'):
        targets.append(v)

print(f'OA PDF/PMC targets to check: {len(targets)}')
headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
saved = []
for v in sorted(targets, key=lambda x: (x['doi'].startswith('10.1016/') == False and x['doi'].startswith('10.1002/') == False, -int(x['year'])))[:65]:
    safe_doi = re.sub(r'[^a-zA-Z0-9._-]', '_', v['doi'])
    out_p = OUT_PDF / f"{v['year']}_{safe_doi}.pdf"
    if out_p.exists() and out_p.stat().st_size > 30000:
        saved.append((v, out_p))
        continue
    urls = []
    if v.get('pdf_url'): urls.append(v['pdf_url'])
    if v.get('pmcid'):
        pmc = v['pmcid'] if v['pmcid'].startswith('PMC') else f"PMC{v['pmcid']}"
        urls.append(f"https://europepmc.org/backend/ptpmcrender.fcgi?accid={pmc}&blobtype=pdf")
    for u in urls:
        try:
            r = requests.get(u, headers=headers, timeout=18, allow_redirects=True)
            if r.status_code == 200 and r.content[:4] == b'%PDF' and len(r.content) > 30000:
                out_p.write_bytes(r.content)
                saved.append((v, out_p))
                break
        except Exception:
            pass

print(f'Successfully downloaded/cached OA PDFs: {len(saved)}')
for v, p in saved:
    try:
        doc = pymupdf.open(p)
        npg = len(doc)
        doc.close()
    except:
        npg = 0
    print(f"  [{v['year']}] {v['doi']:34s} | {v['journal'][:24]:24s} | {npg:2d}p | {v['title'][:60]}")
