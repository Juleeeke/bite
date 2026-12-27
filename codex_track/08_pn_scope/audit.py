from pathlib import Path
import csv, hashlib, re
import pymupdf as pdf
base=Path(__file__).resolve().parent
root=base.parents[1]
def write(name,header,rows):
    with (base/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(header.split())
        w.writerows(rows)
def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
with (root/'data/processed/fulltext/全库索引.csv').open(encoding='utf-8-sig') as f:
    old={r['ID']:r for r in csv.DictReader(f)}
seen=set()
inventory=[]
def add(f,code,kind,title,doi):
    h=sha(f)
    assert h not in seen
    seen.add(h)
    with pdf.open(f) as d:
        assert all(page.get_text().strip() or page.get_images() for page in d)
        inventory.append([code,kind,title,doi,len(d),f.relative_to(root),h])
types=dict(Shi='p型专题', **{'298':'纳米复合综述','299':'发电综述','201':'广义热电综述','281':'纤维综述','300':'双型基准实验','111':'双型薄膜','144':'变号实验','242':'双型工序'})
for code,r in old.items():
    add(root/r['PDF'],code,types.get(code,'原库其他'),r['题名'],r['DOI'])
    assert inventory[-1][-1]==r['SHA256']
for line in """5453363|发电综述|10.3390/ma7042577|Bismuth Telluride and Its Alloys as Materials for Thermoelectric Generation
7150672|n型专题综述|10.34133/2020/4361703|The Thermoelectric Properties of n-Type Bismuth Telluride: Bismuth Selenide Alloys Bi2Te3−xSex
8290941|双型观点|10.1093/nsr/nwaa259|Bi2Te3-based applied thermoelectric materials: research advances and new challenges
10488999|n型BST实验|10.3390/ma16175941|The Synthesis and Thermoelectric Properties of the n-Type Solid Solution Bi2−xSbxTe3 (x < 1)
11935137|n型挤压实验|10.1002/smsc.202300245|Thermoelectric Cooling Performance Enhancement in BiSeTe Alloy by Microstructure Modulation via Hot Extrusion""".splitlines():
    num,kind,doi,title=line.split('|')
    add(base/f'fulltext/PMC{num}.pdf','PMC'+num,kind,title,doi)
write('全文清单.csv','编号 本轮用途 题名 DOI 页数 项目相对路径 SHA256',inventory)
r=old['300']
d=pdf.open(root/r['PDF'])
rows=[]
z={}
for typ,page,comp in [('p',32,'Bi0.46Sb1.54Te3'),('n',33,'Bi2Te2.7Se0.3')]:
    s=' '.join(d[page-1].get_text().replace('−','-').split())
    for route,axis,block in re.findall(r'(HP|SPS) ([AC])-axis (.*?)(?=[pn]-type,|$)',s):
        values=re.findall(r'\b(25|50|100|150|200|250|300) ((?:-?\d+\.\d+ ){5}\d+\.\d+)',block)
        assert len(values)==7,block
        for t,nums in values:
            sig,S,k,kph,pf,zt=map(float,nums.split())
            calc=sig*S*S*1e-10*(int(t)+273.15)/k
            z[typ,axis,route,int(t)]=zt
            rows.append([typ,comp,axis,route,t,sig,S,k,kph,pf,zt,round(calc,6),round(100*(calc/zt-1),4),r['DOI'],page,page-31,'in_review'])
assert len(z)==56
write('双型复算.csv','型 成分 轴 工艺 温度°C σ(S/cm) S(μV/K) κ(W/mK) κPh原表 PF(mW/mK²) zT 复算zT 偏差% DOI PDF页 表 in_review状态',rows)
print(len(inventory),max(abs(row[12]) for row in rows))
for typ in 'pn':
    for a in 'AC':
        print(typ,a,[round(100*(z[typ,a,'SPS',t]/z[typ,a,'HP',t]-1),2) for t in (25,50,100)])
