from pathlib import Path as P
import csv,re,sys,hashlib,unicodedata,json,collections
import pymupdf as f
base=P('data/localization/read_all')
out=P('data/processed/fulltext')
def csvrows(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def load():
 rows={}
 papers={e['doi'].lower():e for e in csvrows('data/processed/papers.csv')}
 for file in ['文献索引','后续90篇','增补20篇']:
  for x in csvrows('data/processed/core14/'+file+'.csv'):
   i=x['ID'] if x['ID']!='未映射' else 'Shi'
   assert i not in rows
   p=papers.get(x['DOI'].lower(),{})
   x.update(group=x.get('批次',x.get('建议批次','K 核心'))[0],who=p.get('first_author','Qing Shi'),year=p.get('pub_year','2022'),journal=p.get('journal','ACS Applied Materials & Interfaces'))
   rows[i]=x
 return rows
rows=load()
def extract():
 base.mkdir(parents=True,exist_ok=True)
 seen=set()
 for i,r in rows.items():
  p=P(r['PDF']);sha=hashlib.sha256(p.read_bytes()).hexdigest(); assert sha not in seen
  seen.add(sha)
  with f.open(p) as doc:
   text=[]
   for page in doc:
    t=unicodedata.normalize('NFKC',page.get_text()).replace('\xad','')
    t=re.sub(r'(?<=[a-z])[-‐] *\n *(?=[a-z])','',t)
    text.append(' '.join(t.split()))
  r.update(sha=sha,N=len(text),hits=[j for j,t in enumerate(text,1) if r['DOI'].lower() in t.lower()])
  if i.isdigit() and r['group']=='K':assert sha==r['文件 SHA256']
  (base/f'{i}.json').write_text(json.dumps(text,ensure_ascii=False))
  if not r['hits'] or sum(map(len,text))<500: print(i,len(text),sum(map(len,text)),r['DOI'],text[0][:60])
 (base/'index.json').write_text(json.dumps(rows,ensure_ascii=False))
 print(len(rows),len(seen),sum(x['N'] for x in rows.values()),collections.Counter(x['group'] for x in rows.values()))
 assert {P(r['PDF']).resolve() for r in rows.values()}=={p.resolve() for p in P('data/raw/pdfs').glob('*') if p.suffix.lower()=='.pdf'}
def page(i):return json.loads((base/f'{i}.json').read_text())
if __name__=='__main__':
 if sys.argv[1]=='extract':extract();quit()
 for i in sys.argv[1].split(','):
  r=rows[i];t=page(i);print('---',i,r['who'],r['year'],len(t))
  for j,s in enumerate(t,1):
   if len(sys.argv)>3 and str(j) not in sys.argv[3].split(','):continue
   if len(sys.argv)>2:
    parts=[m[0] for m in re.finditer(sys.argv[2],s,re.I)]
    if parts:print(j,' | '.join(parts))
   else: print(j,len(s),s[:57])
