import os, re, html, json
from pathlib import Path
import xml.etree.ElementTree as ET
import pymupdf

ROOT = Path('/Users/juleyau/code/综述')
XML_DIR = ROOT / 'review_v4_en/oa_fulltexts/xml'
PDF_DIR = ROOT / 'review_v4_en/oa_fulltexts/pdfs'
LOCAL_DIR = ROOT / 'data/raw/pdfs'

def clean(s):
    s = html.unescape(s or '')
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def extract_xml_summary(p):
    raw = p.read_text(encoding='utf-8', errors='ignore')
    # Parse DOI, title, journal, year
    doi_m = re.search(r'<article-id pub-id-type="doi">([^<]+)</article-id>', raw)
    doi = doi_m.group(1).strip().lower() if doi_m else ''
    ti_m = re.search(r'<article-title[^>]*>(.*?)</article-title>', raw, re.S)
    title = clean(ti_m.group(1)) if ti_m else ''
    jn_m = re.search(r'<journal-title[^>]*>(.*?)</journal-title>', raw, re.S)
    journal = clean(jn_m.group(1)) if jn_m else ''
    yr_m = re.search(r'<pub-date[^>]*>.*?<year[^>]*>(\d{4})</year>', raw, re.S)
    year = int(yr_m.group(1)) if yr_m else 0
    au_m = re.search(r'<contrib contrib-type="author">.*?<surname>([^<]+)</surname>', raw, re.S)
    author = clean(au_m.group(1)) if au_m else ''

    # Remove ref-list before scanning body
    body_raw = re.split(r'<ref-list\b', raw, maxsplit=1)[0]
    body = clean(body_raw)
    low = body.lower()

    # Check if p-type BST bulk
    is_bst = any(k in low for k in ['bi0.5sb1.5te3', 'bi0.4sb1.6te3', 'bi0.48sb1.52te3', 'bi0.45sb1.55te3',
                                     'bi0.3sb1.7te3', 'bi0.35sb1.65te3', 'bi0.46sb1.54te3', 'bi0.42sb1.58te3',
                                     '(bi,sb)2te3', 'bisbte', 'bi-sb-te', 'bi0.52sb1.48te3', 'bixsb2-xte3', 'bi2-xsbxte3', 'bi 0.5 sb 1.5 te 3', 'bi 0.4 sb 1.6 te 3'])
    # Extract key sentences
    sents = re.split(r'(?<=[.!?])\s+', body)
    zt_s = [s for s in sents if re.search(r'\bzt\b', s, re.I) and re.search(r'\d\.\d{2}', s) and len(s)<380]
    eff_s = [s for s in sents if ('efficienc' in s.lower() or 'η' in s) and '%' in s and any(k in s.lower() for k in ['module','unicouple','single-leg','single leg','pair','leg','device','generator','couple','teg']) and len(s)<380]
    dir_s = [s for s in sents if any(k in s.lower() for k in ['parallel to the pressing', 'perpendicular to the pressing', 'pressing direction', 'same direction', 'in-plane', 'out-of-plane', 'along the pressing', 'perpendicular to the sintering', 'parallel to the sintering']) and len(s)<320]
    return {
        'src': p.name, 'doi': doi, 'year': year, 'author': author, 'journal': journal,
        'title': title, 'is_bst': is_bst,
        'zt_hits': zt_s[:6], 'eff_hits': eff_s[:5], 'dir_hits': dir_s[:3]
    }

xml_files = sorted(XML_DIR.glob('*.xml'))
print(f'Scanning {len(xml_files)} XML files...')
results = [extract_xml_summary(p) for p in xml_files]

bst_xml = [r for r in results if r['is_bst'] and (r['zt_hits'] or r['eff_hits'])]
print(f'\n=== BST XMLs with quantitative zT or device efficiency ({len(bst_xml)}) ===')
for r in sorted(bst_xml, key=lambda x: (-x['year'], x['doi'])):
    print(f"\n[{r['year']}] {r['src']} | {r['author']} | {r['doi']} | {r['journal']}")
    print(f"  TITLE: {r['title'][:110]}")
    if r['dir_hits']:
        print(f"  DIR:   {r['dir_hits'][0][:190]}")
    for s in r['zt_hits'][:2]:
        print(f"  ZT:    {s[:220]}")
    for s in r['eff_hits'][:2]:
        print(f"  EFF:   {s[:220]}")
