"""Assemble a local review from the editable manuscript, evidence ledger, and data."""
import base64, csv, hashlib, html, json, math, re, subprocess
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote
import pymupdf
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Alignment,Font,PatternFill
from openpyxl.utils import get_column_letter
D=Path('data/processed')
M=D/'manuscript'
F=M/'figures'
docs=Path('docs')
name='近室温BiSbTe热电材料综述'
def load(p,sep=','):
    with p.open(encoding='utf-8-sig') as f:
        return list(csv.reader(f,delimiter=sep))
def records(p):
    with p.open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
def save(p,rows):
    with p.open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
inv={r['ID']:r for r in records(D/'fulltext/全库索引.csv')}
papers={r['doi'].lower():r for r in records(D/'papers.csv')}
source=(M/'正文.md.in').read_text()
ledger={r[0]:r[1:] for r in load(M/'引文依据.psv','|')}
assert set(re.findall(r'\[@(\w+)\]',source))==set(ledger) and len(ledger)==36
# Check the actual PDF bytes, cited pages, DOI and source tokens independently of the reading cache.
def clean(s):
    import unicodedata
    s=unicodedata.normalize('NFKC',s).lower()
    return re.sub(r'[\s\xad\u200b]+','',s)
def expand(pages):
    for item in pages.split(','):
        pair=item.split('–')
        yield from range(int(pair[0]),int(pair[-1])+1)
hits={};keycount=0
for i,(pp,fig,what,keys) in ledger.items():
    r=inv[i];pdf=Path(r['PDF'])
    assert hashlib.sha256(pdf.read_bytes()).hexdigest()==r['SHA256']
    with pymupdf.open(pdf) as doc:
        pages=[clean(p.get_text()) for p in doc]
    idx=set(expand(pp))
    assert min(idx)>0 and max(idx)<=len(pages)
    for key in keys.split(';'):
        j,words=key.split(':')
        assert int(j) in idx,(i,key)
        for word in words.split(','):
            assert clean(word) in pages[int(j)-1],(i,j,word)
            keycount+=1
    matches=[j+1 for j,p in enumerate(pages) if clean(r['DOI']) in p]
    assert matches or i=='007',i
    if i=='007':
        assert 'ee-art-01-2018-000290.r1' in pages[0] and 'znte' in pages[0]
    hits[i]='DOI 见第 '+str(matches[0])+' 页' if matches else '作者稿 R1，依题名、稿号及项目 DOI'
years={'099':'2013','196':'2026','232':'2024','174':'2026'}
def citation(i):
    r=inv[i];doi=r['DOI'];m=papers.get(doi.lower())
    year=years.get(i,r['作者与年（索引）'][-4:])
    if i=='Shi':
        authors='Qing Shi, Juan Li, Xuanwei Zhao, et al.';loc='14, 49425–49445'
    else:
        au=m['authors'].split('; ')
        authors=', '.join(au[:3])+(', et al.' if len(au)>3 else '.')
        pages=m['pages'].split('-')
        loc=m['volume']+', '+('–'.join(dict.fromkeys(pages)))
        if i=='196':loc='75, 040802'
        authors={'243':'Л. Д. Иванова, Ю. В. Гранаткина, А. Г. Мальчев, и др.',
                 '211':'Xiang Qu, Xiangbin Chen, Tian Yu, et al.',
                 '099':'M. K. Keshavarz, D. Vasilevskiy, R. A. Masut, et al.',
                 '187':'ZHONG Wenlong, LI Junjie, LIU Keke, et al.',
                 '196':'QIN Yihan, LI Junjie, FAN Jinghui, et al.',
                 '167':'Christophe Candolfi, Bartlomiej Wiendlocha, Viktoriia Ohorodniichuk, et al.'}.get(i,authors)
    title=html.unescape(r['题名'])
    for term in ['Bi','Sb','Te','Si']:
        title=re.sub(term+r' (?=\d)',term,title)
    title=re.sub(r'(?<=\d) (?=Sb|Te|Si|\+ x|‐based)','',title).replace('+ x','+x')
    journal=html.unescape(json.loads((Path('data/localization/read_all')/'index.json').read_text())[i.lstrip('0')]['journal'])
    assert 'NaN' not in loc and re.match(r'^20\d\d$',year),(i,year,loc)
    return f'{authors} {title}. *{journal}* ({year}), {loc}. [doi:{doi}](https://doi.org/{doi})',year
tables={j:load(M/f'表{j}.psv','|') for j in range(1,5)}
for row in tables[3]:
    row.insert(8,'变化 %' if row[0]=='ID' else f'{(float(row[6])/float(row[7])-1)*100:+.2f}')
for row in tables[4][1:]:
    if row[6] and row[7]:assert abs(float(row[6])-float(row[7])-float(row[8]))<.001
def ref(i):return '[@'+i+']'
def mdtable(rows):
    def line(r):return '| '+' | '.join(r)+' |'
    return '\n'.join([line(rows[0]),line(['---']*len(rows[0]))]+[line(r) for r in rows[1:]])
def embed_table(n):
    data=tables[n]
    title=['','数据提取与比较规则','热导率取得方式及分解假设','研究内部的样品对照','器件工况、实测输出与模拟边界'][n]
    note=['','完整的 DOI、页码与原件位置见引文复核表。','DP 为杜隆–珀蒂近似，DSC 为差示扫描量热，SPB 为单抛物带模型，TTO 为热输运测量选件。L 的数值单位为 10⁻⁸ W·Ω/K²。','两列依次为比较组和参照组的值。变化按未提前取整的比值计算，图估数据仅表示量级。x、y 按各原文定义。','端温与端差以 K 计。只列端差时用 ΔT 表示。制冷冷端由热端和端差推算。功率与效率分别取峰值，未假定同一负载。完整条件见数据表。'][n]
    if n==1:
        rows=[data[0][:-1]+['文献']]+[r[:-1]+[''.join(ref(i) for i in r[-1].split(','))] for r in data[1:]]
    if n==2:
        rows=[['文献']+data[0][1:-1]]+[[ref(r[0])]+r[1:-1] for r in data[1:]]
    if n==3:
        rows=[['文献','比较组 / 参照组','方向','条件','比较值 / 参照值','变化 %']]
        for r in data[1:]:
            rows.append([ref(r[0]),r[1]+' / '+r[2],r[3],r[4]+' '+r[5],r[6]+' / '+r[7],r[8]])
    if n==4:
        rows=[['文献','类型与对数','p 腿或配方','热端 / 冷端','结果']]
        for r in data[1:]:
            label=r[1]+(' '+r[4]+' 对' if r[4] else '')
            cond=r[6]+' / '+r[7] if r[6] else 'ΔT '+r[8]
            values=[]
            if r[9]: values.append(r[9]+' W' if float(r[9])>.1 else f'{float(r[9])*1000:g} mW')
            if r[10]:values.append(r[10]+'%')
            if r[11]:values.append(r[11]+' A')
            if r[1]=='制冷实测':values.append('ΔT '+r[8]+' K')
            if r[1]=='老化实测':values.append(r[12])
            rows.append([ref(r[0]),label,r[2],cond,'，'.join(values)])
    return f'**表 {n}　{title}**\n\n'+mdtable(rows)+'\n\n表注　'+note
caps=['','确定性能增益的两种参照。A 按同一方向比较两条烧结路线[@300]。B 在相同温区比较同一处理组与两种空白[@211]。','文献范围与复算计数。上排为本地项目快照，下排为核心研究的首次核算。','同温功率因子比与总热导比。A 来自原表[@300]，B 来自曲线估读[@147][@261]。分面内以相同方向或相同工艺作为参照。','测量尺度和热导模型。A 对比成分梯度与探针分辨率[@157]。B 采用同一假设 L 重新计算余项差[@300]。','三个名义 300–500 K 窗口内的 zT 积分复核。A、B、C 分别对应球磨加 Te[@252]、超重力重熔[@159]和未掺杂块体[@248]。','由材料试样到器件工况的变量。下排分别对应七对制冷与两对发电模块[@202]。']
for n in range(1,7):
    source=source.replace('{{图%d}}'%n,f'![图 {n}](../{F}/图{n}.png)\n\n**图 {n}**　'+caps[n])
    if n<=4:source=source.replace('{{表%d}}'%n,embed_table(n))
order=list(dict.fromkeys(re.findall(r'\[@(\w+)\]',source)))
nums={i:j for j,i in enumerate(order,1)}
assert set(order)==set(ledger)
# Index prose and figure/table callouts with their own reference numbers.
where=defaultdict(list)
section=''
for line in source.splitlines():
    if line.startswith('#'):section=line.strip('# ').split('　')[0]
    if line.startswith('**表 '):table_section=line[2:5]
    here=table_section if line.startswith('|') else line[2:5] if line.startswith('**图 ') else section
    for k in re.findall(r'\[@(\w+)\]',line):
        if here not in where[k]:where[k].append(here)
body=re.sub(r'\[@(\w+)\]',lambda m:f'[〔{nums[m[1]]}〕](#ref-{nums[m[1]]})',source)
refs=[];audit=[['序号','项目ID','作者与题录年','引文年','引用位置','PDF页','图表或方法','证据与使用限制','身份核对','页内检查词','DOI','原文','精读卡','Zotero','状态']]
for i in order:
    j=nums[i];r=inv[i];reftext,yr=citation(i)
    pp,fig,remark,keys=ledger[i]
    refs.append(f'<a id="ref-{j}"></a>〔{j}〕 {reftext}')
    audit.append([j,i,r['作者与年（索引）'][:-4]+papers.get(r['DOI'].lower(),{}).get('pub_year',yr),yr,'、'.join(where[i]),pp,fig,remark,hits[i],keys,r['DOI'],r['PDF'],r['笔记'],r['Zotero'],'in_review'])
body+='\n## 参考文献\n\n'+'\n\n'.join(refs)+'\n'
assert '{{' not in body and '[@' not in body and len(refs)==36
save(M/'正文引文复核.csv',audit)
(docs/(name+'.md')).write_text(body)
print(len(body),len(audit)-1,'references',keycount,'source anchors')
# Workbooks contain stable project IDs and real numeric cells, plus relative file links.
wb=Workbook()
wb.remove(wb.active)
def sheet(title,values,widths=None,freeze='B2',tone='134D61'):
    ws=wb.create_sheet(title)
    ws.sheet_properties.tabColor=tone
    ws.freeze_panes=freeze
    ws.sheet_view.showGridLines=False
    ws.sheet_view.zoomScale=85
    ws.print_title_rows='1:1'
    ws.page_setup.orientation='landscape'
    ws.sheet_properties.pageSetUpPr.fitToPage=True
    ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=0
    def units(v):return sum(1 if ord(c)<128 else 2 for c in str(v))
    if not widths:
        widths=[min(46,max(13,max(units(v) for v in col)+3)) for col in zip(*values)]
    for col,w in enumerate(widths,1):
        ws.column_dimensions[get_column_letter(col)].width=w
    for j,row in enumerate(values,1):
        assert len(row)==len(widths),(title,j,row)
        n=1
        for col,v in enumerate(row,1):
            k=values[0][col-1]
            link=None
            if j>1 and k in ('原文','精读卡','Zotero'):
                link=v if k=='Zotero' else '../../../'+v
                v=k
            if j>1 and k in ('DOI','项目DOI') and str(v).startswith('10.'):link='https://doi.org/'+v
            if j>1 and 'ID' not in k and '页' not in k and k not in ('引文年','来源','引用位置','文献序号') and re.fullmatch(r'[+-]?\d+(?:\.\d+)?',str(v)):
                v=float(v)
            c=ws.cell(j,col,v if v!='' else None)
            if link:c.hyperlink=link
            c.font=Font(name='微软雅黑',size=10,bold=j==1,color='FFFFFF' if j==1 else '096DA5' if link else '18384A',underline='single' if link else None)
            c.alignment=Alignment(vertical='center',wrap_text=True)
            c.fill=PatternFill('solid',fgColor=tone if j==1 else 'EAF3F4' if j%2==0 else 'FFFFFF')
            if isinstance(v,float) and v!=int(v):
                c.number_format='0.0#####'
            n=max(n,math.ceil(units(v)/(.81*widths[col-1])))
        ws.row_dimensions[j].height=max(32,n*17+13)
    ws.auto_filter.ref=ws.dimensions
    return ws
intro=[['近室温 p 型 Bi–Sb–Te','图表与正文的核对方法'],
 ['范围','36 篇正文引文。表 1–4 与正文同源，表 4 保存完整器件边界。每篇的项目 ID 固定，文献序号按本稿首次出现生成。'],
 ['状态','所有取数为 in_review。原表、作者正文、图估、模型与复算保留区别。原件以项目目录为基准，页码按本地 PDF 顺序。'],
 ['表 3','增幅为（比较值 / 参照值 − 1）× 100，百分数按 100 为满值。共享样品与不同温点不可当成独立重复。'],
 ['表 4','空白表示未取、未确认或不适用。端温为 K，ΔT 为 K，功率为 W。两组发电峰值未注明同电流时不推定同时达到。'],
 ['图 4','B 为假设 L 的敏感性分析。单位为 10⁻⁸ W·Ω/K²，σ 以 S/cm 输入。热导余项 = κ总 − L数值 × σ × T × 10⁻⁶。'],
 ['引文','每篇列出 PDF 页码、图表、采用范围与页内关键词。关键词是复查入口，不代表每项数据都由文字直接给出。'],
 ['检查','三项回查保留原表和二次结果。二手引文表仅列候选对应关系，不能统一移动原编号。']]
sheet('导读',intro,[25,102])
widthsets={1:[21,33,35,38,20,18],2:[10,21,29,30,44,28,12,35],3:[10,31,21,17,19,16,13,13,13,25,39,11,36],4:[10,16,27,25,9,32,12,12,12,13,13,12,38,26,12,36]}
for n,label in enumerate(['纳入规则','热导分解','样品对照','器件工况'],1):
    v=tables[n]
    extra=['文献序号'] if n==1 else ['文献序号','项目DOI']
    vr=[v[0]+extra]
    for row in v[1:]:
        if n==1:tail=['、'.join(str(nums[x]) for x in row[-1].split(','))]
        else:tail=[str(nums[row[0]]),inv[row[0]]['DOI']]
        vr.append(row+tail)
    sheet(f'表{n} {label}',vr,widthsets[n],'C2',tone='08665F')
    save(M/f'表{n}_{label}.csv',vr)
sheet('正文引文复核',audit,[9,10,25,10,28,21,27,54,28,42,33,12,12,12,15],'D2','984A26')
sheet('书目',[['文献序号','项目ID','完整引文','DOI']]+[[nums[k],k,citation(k)[0].split(' [doi:')[0].replace('*',''),inv[k]['DOI']] for k in order],[12,12,102,37])
for file in ('300_方向与工艺','211_基线'):
    sheet('图1 '+file,load(D/'fulltext'/(file+'.csv')))
for n in range(2,7):sheet('图'+str(n)+'源数据',load(M/f'图{n}源数据.csv'))
extra=[['项目ID','条件','HP 的 L','SPS 的 L','HP 余项','SPS 余项','余项差 W/(m·K)','位置']]
for r in records(M/'图4源数据.csv'):
    if r['L (10⁻⁸ WΩ/K²)']!='1.6':continue
    for L in [1.2,1.4,1.6,1.8,2.0]:
        a=float(r['HP 余项']);b=float(r['SPS κ总'])-float(r['SPS σ S/cm'])*L*.00037315
        extra.append(['300',r['方向']+' 100 ℃',1.6,L,a,b,b-a,'p32，改变 SPS 的 L，HP 固定'])
assert abs(extra[2][-2]-.0025)<.0001 and extra[3][-2]<0
sheet('图4 独立改变L',extra)
save(M/'图4_独立改变L.csv',extra)
sheet('图4 空间尺度',[['项目ID','对象','长度 μm','出处'],['157','梯度区',4.5,'p3'],['157','扫描热探针分辨率',20,'p7']])
sheet('三项回查',load(D/'core14/三项回查.csv'),tone='984A26')
sheet('二手引文回查',load(D/'fulltext/298_引文回查.csv'),tone='984A26')
book=M/'正式数据表与引文复核.xlsx'
wb.save(book)
test=load_workbook(book)
for ws in test:
    for row in ws:
        for c in row:
            assert c.data_type not in ('f','e'),c
            if c.hyperlink and c.hyperlink.target.startswith('../'):assert (M/c.hyperlink.target).exists()
assert test['正文引文复核'].max_row==37
# Standalone, offline HTML with native navigation and full-size embedded figures.
out=subprocess.run(['pandoc','--from=markdown-implicit_figures-smart','-t','html5','--wrap=none'],input=body,text=True,capture_output=True,check=True).stdout
def embed(m):
    k=int(m[1])
    data=base64.b64encode((F/f'图{k}.png').read_bytes()).decode()
    return f'<img alt="图 {k}" src="data:image/png;base64,{data}" />'
out=re.sub(r'<img [^>]*?src="[^"]*/图(\d)\.png"[^>]*>',embed,out)
assert out.count('data:image/png')==6 and out.count('<table')==4
assert len(set(re.findall('href="#ref-(\\d+)"',out)))==36
out=out.replace('<table','<div class="scroll"><table').replace('</table>','</table></div>')
out=out.replace('<h2 id="参考文献">','<h2 id="参考文献">')
toc=[]
def heading(m):
    j=len(toc)+1
    title=m[1].split('　')[-1]
    toc.append(f'<a href="#s{j}">{title}</a>')
    return f'<h2 id="s{j}">{m[1]}</h2>'
out=re.sub(r'<h2[^>]*>(.*?)</h2>',heading,out)
assert len(toc)==9
css=(M/'阅读版.css').read_text()
web='<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>近室温 p 型 Bi–Sb–Te 热电材料综述</title><style>'+css+'</style><body id="top"><nav><strong>Bi–Sb–Te　/　综述</strong>'+''.join(toc)+'<a href="#top">返回篇首 ↑</a></nav><main><header>热电材料　 /　 批判性综述　 /　 中文初稿</header>'+out+'</main></body></html>'
(docs/(name+'.html')).write_text(web)
print(len(test.sheetnames),'sheets',len(web),'HTML characters',len(re.findall('href="#ref-',out)),'citation links')
