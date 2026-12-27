import sys,json,csv,re,pathlib
p=pathlib.Path('data/localization/research')
r={x['ID']:x for x in csv.DictReader((p/'104篇全文初筛.csv').open(encoding='utf-8-sig')) if x['阅读顺序']=='核心'}
d=json.load((p/'pages.json').open())
if __name__=="__main__":
 for i in sys.argv[1].split(','):
  print('---',i,r[i]['DOI'],len(d[i]))
  for j,s in enumerate(d[i],1):
   if len(sys.argv)>3 and str(j) not in sys.argv[3].split(','):continue
   if len(sys.argv)==2: print(j,len(s),s[:60]);continue
   s=re.split(r'REFERENCES AND NOTES|References 1\.|■REFERENCES|References \[1\]',s)[0]
   s=re.sub(r'(?<=\w)- (?=[a-z])','',s)
   a=[m[0] for m in re.finditer(sys.argv[2],s,re.I)]
   if a: print(j,' | '.join(a))
