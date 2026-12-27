"""Cross-check the assembled tables, references, main plots and standalone HTML."""
from pathlib import Path
import csv, re, math, base64
from collections import Counter
import pymupdf
from openpyxl import load_workbook

d=Path('data/processed')
m=d/'manuscript'
def read(path):
    with path.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def named(n):return read(next(m.glob('表'+str(n)+'_*.csv')))
def core(s):return read(d/'core14'/f'{s}.csv')
def ft(s):return read(d/'fulltext'/f'{s}.csv')
def eq(x,y,tol=1e-5):assert abs(float(x)-float(y))<=tol,(x,y)
a=read(m/'正文引文复核.csv')
idmap={r['项目ID']:r for r in a}
assert len(a)==len(idmap)==len({r['DOI'] for r in a})==36
assert all(r['引用位置'] and r['状态']=='in_review' for r in a)
assert {r['项目ID'] for r in a if r['作者与题录年'][-4:]!=r['引文年']}=={'099','174','196','232'}
assert [r['项目ID'] for r in a if not r['身份核对'].startswith('DOI')]==['007']
wb=load_workbook(m/'正式数据表与引文复核.xlsx')
for j,nrows in enumerate([8,10,13,16],1):
    rs=named(j)
    assert len(rs)==nrows
    ws=wb.worksheets[j]
    assert ws.max_row==nrows+1 and ws.title.startswith('表'+str(j))
    for r,values in zip(rs,list(ws.values)[1:]):
        for k,v in zip(r,values):
            if isinstance(v,(int,float)):eq(v,r[k])
            else:assert (v or '')==r[k],(k,v,r[k])
        if j!=1:
            ref=idmap[r['ID']]
            assert ref['DOI']==r['项目DOI'] and ref['序号']==r['文献序号']
        else:assert r['文献序号']=='、'.join(idmap[i]['序号'] for i in r['例证ID'].split(','))
tr={r['编号']:r for r in core('输运')}
qu=ft('211_基线')
raw={(r['路线'],r['轴']):r for r in ft('300_原表复算') if r['温度 ℃']=='100'}
pairs=[(raw['SPS',x]['原zT'],raw['HP',x]['原zT']) for x in ['A','C']]
pairs.extend((qu[3]['303–483 K平均zT'],qu[n]['303–483 K平均zT']) for n in [0,1])
pairs.extend((tr[l]['zT'],tr[r]['zT']) for l,r in [('147-06','147-05'),('261-03','261-04'),('252-02','252-01'),('252-04','252-02'),('159-08','159-07'),('205-13','205-11')])
pairs.append(('1.21','0.88'))
pairs.extend((r['处理zT'],r['基准zT']) for r in ft('179_跨文献配对') if r['项目ID']=='187' and r['T (K)或原称']=='220')
assert len(pairs)==13
for r,(x,y) in zip(named(3),pairs):
    eq(x,r['比较值']);eq(y,r['参照值']);eq(r['变化 %'],100*(float(x)/float(y)-1),.0051)
dev=named(4)
j=[r for r in dev if r['ID']=='202']
for r,q in zip(j[2:]+j[:2],ft('202_组件')):
    eq(r['热端 K'],q['热端 K']);eq(r['冷端 K'],q['按差推冷端 K']);eq(r['端差 K'],q['温差 K'])
    if r['电流 A']:
        eq(r['电流 A'],q['电流 A']);eq(r['功率 W'] or r['效率 %'],q['数值'])
assert all(r['功率 W']=='' and r['效率 %']=='' for r in dev if r['层级'] in ('老化实测','制冷实测'))
for r in read(m/'图3源数据.csv'):
    eq(float(r['PF比'])/float(r['总热导比']),r['原zT比'],.04 if r['面板']=='B' else .00025)
for r in read(m/'图4源数据.csv'):
    vals=[]
    for method in ['HP','SPS']:
        g=raw[method,('A' if r['方向']=='垂直压轴' else 'C')]
        u=float(g['κ总 W/(m·K)'])-float(g['σ S/cm'])*100*373.15*float(r['L (10⁻⁸ WΩ/K²)'])*1e-8
        eq(u,r[method+' 余项']);vals.append(u)
    eq(vals[1]-vals[0],r['SPS减HP余项 W/(m·K)'])
curve=read(m/'图5源数据.csv')
for i in ['252','159','248']:
    rows=[r for r in curve if r['项目ID']==i]
    v=sum(float(r['至此点梯形面积 K'] or 0) for r in rows)/200
    eq(v,rows[0]['积分均值'])
    assert (abs(v-float(rows[0]['原报或柱高']))>.1)==(i=='248')
article=Path('docs/近室温BiSbTe热电材料综述.html').read_text()
ids=re.findall(r' id="([^"]+)"',article)
assert len(ids)==len(set(ids))
assert set(re.findall('href="#([^"]+)"',article))<=set(ids)
assert set(re.findall('href="https://doi.org/([^"]+)"',article))=={r['DOI'] for r in a}
assert len(re.findall('<table',article))==4
images=re.findall('<img [^>]*?src="data:image/png;base64,([^"]+)"',article)
assert len(images)==6 and '{{' not in article and '[@' not in article
# Compare small PDF renders to PNG foregrounds to catch missing glyphs.
from PIL import Image,ImageChops
combined=pymupdf.open()
for n,img in enumerate(images,1):
    f=m/'figures'/f'图{n}'
    assert base64.b64decode(img)==f.with_suffix('.png').read_bytes()
    with pymupdf.open(f.with_suffix('.pdf')) as doc:
        assert len(doc)==1
        pix=doc[0].get_pixmap(matrix=pymupdf.Matrix(1.1,1.1))
        pdf=Image.frombytes('RGB',(pix.width,pix.height),pix.samples).convert('L')
        png=Image.open(f.with_suffix('.png')).convert('L').resize(pdf.size)
        def dark(im):return sum(im.histogram()[:190])
        assert .68<dark(pdf)/dark(png)<1.5,n
        combined.insert_pdf(doc)
combined.set_toc([[1,'图 '+str(n)+'　'+t,n] for n,t in enumerate(['方向与参照','题录与证据','同温比值','热导分解','温区积分','器件工况'],1)])
combined.save(m/'正文图1–6.pdf',garbage=4,deflate=True)
print('Checked 36 references, 4 tables (47 rows), 13 contrasts, 6 figures and navigation.')
