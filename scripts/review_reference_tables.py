"""Reconcile the p-type table in Kumari and peak matching in Zhuang. Local PDFs only."""
import csv
import re
import unicodedata
from pathlib import Path
import pymupdf

root = Path(__file__).resolve().parents[1]
out = root/'data/processed/fulltext'
out.mkdir(exist_ok=True)
sources = {r['ID']:r for r in csv.DictReader((root/'data/processed/core14/后续90篇.csv').open(encoding='utf-8-sig'))}

def write(file,labels,data):
    with (out/file).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(labels.split('|'))
        w.writerows(data)

def pages(i):
    with pymupdf.open(root/sources[i]['PDF']) as doc:
        return [' '.join(unicodedata.normalize('NFKC',p.get_text()).split()) for p in doc]

def kumari():
    src=pages('300')[31]
    parts=re.split(r' (HP|SPS) ([AC])-axis ',src)
    result=[]
    points={}
    for method,axis,block in zip(parts[1::3],parts[2::3],parts[3::3]):
        seq=re.findall(r'\b(25|50|100|150|200|250|300) '+r' '.join([r'(\d+\.\d+)']*6),block)
        assert len(seq)==7
        for t,*rest in seq:
            t=int(t)
            c,s,k,kp,pf,z=map(float,rest)
            p=s*s*c*1e-7
            zc=p*(273.15+t)/1000/k
            points[method,axis,t]=(pf,k,z)
            result.append([method,axis,'⊥压' if axis=='A' else '∥压',t,round(t+273.15,2),c,s,k,kp,pf,z,round(p,6),round(zc,6),round(100*(p/pf-1),5),round(100*(zc/z-1),5),sources['300']['DOI'],'PDF p32 p型表（表题 Table 1），切向见p16','in_review'])
    assert len(points)==28
    write('300_原表复算.csv','路线|轴|方向|温度 ℃|温度 K|σ S/cm|S μV/K|κ总 W/(m·K)|κPh原表 W/(m·K)|PF mW/(m·K²)|原zT|复算PF|复算zT|PF差%|zT差%|DOI|出处|状态',result)
    print('maximum abs. percent diff',*[max(abs(a[i]) for a in result) for i in (13,14)])
    tests=[]
    for t in sorted({c[2] for c in points}):
        for a,b in [(('HP','A'),('HP','C')),(('SPS','A'),('SPS','C')),(('SPS','A'),('HP','A')),(('SPS','C'),('HP','C'))]:
            u,v=points[*a,t],points[*b,t]
            p,k,z=[x/y for x,y in zip(u,v)]
            tests.append(['-'.join(a),'-'.join(b),t,round(t+273.15,2),u[2],v[2],round(p,5),round(k,5),round(p/k,5),round(z,5),round(100*(z-1),3),'同路线换轴' if a[0]==b[0] else '同轴换路线','300 p32，重复温点非独立样本'])
    write('300_方向与工艺.csv','分子|分母|温度 ℃|温度 K|分子zT|分母zT|PF比|κ总比|PF比除以κ比|zT比|zT变化%|对照|来源',tests)
    for i in range(4):print(tests[i][:2],[a[10] for a in tests[i::4]])

def zhuang():
    src=pages('298')
    data=[]
    for n,(pg,count) in enumerate([(4,9),(8,3),(10,10),(13,9)],1):
        section=src[pg-1].split('Year and references ')[-1].split(' N Bi')[0]
        lines=re.split(r'(?=P Bi0\.)',section)
        assert len(lines)-1==count
        for row in lines[1:]:
            m=re.match(r'P (.+?) (\d+\.\d+) at (\d+) K (\d+\.\d+) at (\d+) K ([\d.]+) (\d+)\[(\d+)\]',row)
            label,z0,t0,z1,t1,inc,year,ref=m.groups()
            label,p_gain,k_decrease=label.replace('\x01','-').rsplit(' ',2)
            delta=int(t1)-int(t0)
            data.append([pg,n,ref,year,label,float(z0),int(t0),float(z1),int(t1),delta,'同温' if not delta else '异温',float(inc),round((float(z1)/float(z0)-1)*100,2),sources['298']['DOI'],'二手峰值，未核原始试样方向',float(p_gain),float(k_decrease)])
    write('298_峰温审计.csv','PDF页|表|综述引文号|原研究年|基体、添加物和尺寸|前峰值|前峰温 K|后峰值|后峰温 K|峰温差 K|峰温|原报增幅%|按表内圆整值复算%|综述DOI|来源限制|原表PF增加 (%)|原表κL降低 (%)',data)
    print('total, different, lower, higher, unique refs',len(data),sum(x[9]!=0 for x in data),sum(x[9]<0 for x in data),sum(x[9]>0 for x in data),len(set(x[2] for x in data)))

if __name__ == '__main__':
    kumari()
    zhuang()
