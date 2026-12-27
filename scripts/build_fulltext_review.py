"""From project root run read_local_corpus.py extract, review_reference_tables.py,
review_bulk_tables.py and this file. Only curated PSV rows count towards new notes."""
import csv,hashlib,json,re,math
from pathlib import Path
from collections import Counter
from urllib.parse import quote
from openpyxl import Workbook,load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.styles import Alignment,Font,PatternFill
from read_local_corpus import base,out

info=json.loads((base/'index.json').read_text())
notes=Path('notes/fulltext')
notes.mkdir(exist_ok=True,parents=True)
groups={'K':'核心','A':'理论与基准','B':'制备与织构','C':'成分与界面','D':'形态、器件及边界','E':'版本与历史资料'}
exceptions={'19':'预印本，按本地版本页码','7':'作者稿，按本地版本页码','121':'扫描件，按版面核对','242':'项目DOI尾号0454，文件0455，版本关系待核','199':'出版标识模板，按题名核对'}
inventory=Path('data/localization/inventory.csv')
keys={x['doi'].lower():x['zotero_key'] for x in csv.DictReader(inventory.open(encoding='utf-8-sig'))} if inventory.exists() else {}
cards={}
for p in sorted(out.glob('?.psv')):
    for row in csv.reader(p.open(),delimiter='|',quoting=csv.QUOTE_NONE):
        if not row:continue
        i=row[0]
        assert len(row)==9 and all(row) and i not in cards and info[i]['group']==p.stem,(p,row)
        loc=re.findall(r'\bp(\d+)(?:[–-](\d+))?', ' '.join(row[3:7]))
        if not loc:loc=re.findall(r'p(\d+)(?:[–-](\d+))?', ' '.join(row[3:7]))
        assert loc and all(0<int(a)<=int(b or a)<=info[i]['N'] for a,b in loc),(i,loc)
        cards[i]=row[1:]
def link(title,p):return f'[{title}](<{quote(str(p),safe="/:.-_")}>)'
def src(i):return i.zfill(3) if i.isdigit() else i

fields='ID|组|作者与年（索引）|主题|证据|问题|方法与分组|关键证据|复核与解释|使用限制|综述用途|笔记|PDF|Zotero|题名|DOI|版本检查|状态|页数|SHA256'.split('|')
rows=[]
done=Counter()
total=Counter(r['group'] for r in info.values())
assert len(set(r['sha'] for r in info.values()))==len(info)==124
for g,tag in groups.items():
    for i,r in info.items():
        if r['group']!=g:continue
        assert hashlib.sha256(Path(r['PDF']).read_bytes()).hexdigest()==r['sha']
        version='DOI字符串见p'+str(r['hits'][0]) if r['hits'] else exceptions.get(i,'无连续DOI命中，按题名与版面核对')
        author=r.get('作者及印刷年',r['who']+' '+r['year'])
        if i=='242':
            author='Mamadaliyeva 与 Axmedov 2023'
            version+='，作者顺序按PDF首页'
        zot=r.get('Zotero','')
        if keys.get(r['DOI'].lower()):
            url='zotero://select/library/items/'+keys[r['DOI'].lower()]
            assert not zot or zot==url
            zot=url
        name=src(i)
        ready=g=='K' or i in cards
        path=''
        if g=='K':
            path=r['笔记']
            article=Path(path).read_text()
            d=dict(re.findall(r'^\*\*(.*?)\*\*　(.*)$',article,re.M))
            theme,q,e=r['材料'],r['问题'],'核心｜详见分表'
            design=d['制备和分组']+' '+d['测试']
            key=next(iter(d.values()))
            check,limit,use=d['结构证据'],d['引用限制'],r['用途']
        elif ready:
            theme,q,design,key,check,limit,use,e=cards[i]
            path=str(notes/(name+'.md'))
            refs=[link('本地原文','../../'+r['PDF']),link('总目录','../../docs/全库精读.md')]
            if zot:refs.append(f'[Zotero]({zot})')
            refs.extend(link(p.stem,'../../'+str(p)) for p in sorted(out.glob(name+'_*.csv')))
            body=[f'# {name}　{theme}',r['题名'],f'{author}　{r["journal"]}　项目 DOI `{r["DOI"]}`','　'.join(refs),
                  f'**{q}**',
                  '## 方法与比较对象',design,'## 主要证据',key,'## 复核与解释',check,
                  '## 引用边界',limit,'## 综述位置',use,
                  f'{g} {tag}　{e}　{version}。页码按本地 PDF 顺序。AI 复核候选，未人工签字。']
            Path(path).write_text('\n\n'.join(body)+'\n')
        else:
            theme=q=design=key=check=limit=use=e=''
        if ready:
            done[g]+=1
            assert Path(path).exists() and r['DOI'].lower() in Path(path).read_text().lower()
        rows.append([name,g,author,theme,e,q,design,key,check,limit,use,path,r['PDF'],zot,r['题名'],r['DOI'],version,'in_review' if ready else '待精读',r['N'],r['sha']])

with (out/'全库索引.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(fields)
    writer.writerows(rows)
md=['# 本地全文精读目录',f'已有 **{sum(done.values())} / {len(info)}** 篇精读记录。统计以本地唯一 PDF 文件为准，关联研究可能共用样本。','[筛选与复算工作簿](../data/processed/fulltext/全库精读.xlsx)　[索引 CSV](../data/processed/fulltext/全库索引.csv)　[核心数据](核心14篇复核.md)　[文章结构](https://github.com/Juleeeke/bite/blob/764665c6d77634b35fa11d606ab73c808f8f789a/docs/综述结构与推进.md)',
    '点击主题读笔记，点击编号看原文。页码为 PDF 文件顺序。按综述问题提取方法、主要证据和适用边界，选取关键表格与曲线复算。图估用于检查量级，坐标标定与同温插值另注。in_review 为 AI 对照原文后的候选，尚未人工签字。索引保留项目题录和文件指纹。']
md.insert(1,'[阅读结论与证据取舍](https://github.com/Juleeeke/bite/blob/764665c6d77634b35fa11d606ab73c808f8f789a/docs/全库证据与写作决策.md)　[方向与参照图](../data/processed/fulltext/方向与参照.pdf)')
md=['\n\n'.join(md),'']
for g,tag in groups.items():
    md.extend([f'## {g}　{tag}　{done[g]}/{total[g]}','','| 原文 | 作者与年 | 精读主题 | 证据 | 条目 |','|---|---|---|---|---|'])
    for row in rows:
        if row[1]!=g:continue
        topic=link(row[5] if g=='K' else row[3],'../'+row[11]) if row[11] else row[14]
        item=f'[Zotero]({row[13]})' if row[13] else '—'
        md.append(f'| {link(row[0],"../"+row[12])} | {row[2]} | {topic} | {row[4] or "待精读"} | {item} |')
    md.append('')
Path('docs/全库精读.md').write_text('\n'.join(md)+'\n')

wb=Workbook()
wb.remove(wb.active)
def sheet(title,values,widths,freeze='B2',color='144E60'):
    ws=wb.create_sheet(title)
    ws.sheet_view.showGridLines=False
    ws.freeze_panes=freeze
    ws.sheet_properties.tabColor=color
    for j,width in enumerate(widths,1):ws.column_dimensions[get_column_letter(j)].width=width
    for i,row in enumerate(values,1):
        assert len(row)==len(widths)
        lines=1
        for j,v in enumerate(row,1):
            c=ws.cell(i,j,v)
            c.font=Font(name='微软雅黑',size=10,color='FFFFFF' if i==1 else '203749',bold=i==1)
            c.fill=PatternFill('solid',fgColor=color if i==1 else 'EEF6F5' if i%2==0 else 'FFFFFF')
            c.alignment=Alignment(vertical='center',wrap_text=True)
            lines=max(lines,math.ceil(sum(1 if ord(u)<128 else 2 for u in str(v))/(widths[j-1]*.85)))
        ws.row_dimensions[i].height=min(395,19*lines+13)
    ws.auto_filter.ref=ws.dimensions
    return ws
sheet('导读',[['栏目','说明'],['进度','　'.join(f'{g} {done[g]}/{total[g]}' for g in groups)],['精读','按组、证据、章节筛选。原文和笔记为相对路径链接，需保留项目目录。核心14篇数据另见同级上层 core14 工作簿。'],['单位','S 取 μV/K，σ 取 S/cm。PF [mW/(m·K²)] = S²σ × 10⁻⁷。zT = PF × 10⁻³ × T [K] / κ [W/(m·K)]。'],['核查','enμ 用 e=1.602176634×10⁻¹⁹ C。表内多余小数保留用于复算。室温未给 K 时不补300 K。245 图读积分只作一致性检查。'],['状态','in_review 为 AI 复核，图文冲突保留原值。DOI命中只代表字符串匹配。未对原文每个点做数字化。']], [19,90])
ws=sheet('精读',[fields]+rows,[9,7,24,30,19,36,52,58,52,50,39,16,15,16,55,32,26,16,8,38],'D2')
for i,row in enumerate(rows,2):
    for j,t in [(12,'笔记'),(13,'原文'),(14,'Zotero')]:
        p=row[j-1]
        if not p:continue
        c=ws.cell(i,j)
        c.hyperlink=p if j==14 else '../../../'+p
        c.value=t
        c.font=Font(color='086499',underline='single',size=10)
def num(x):return float(x) if re.fullmatch(r'-?\d+(?:\.\d+)?',x) else x
conf=out/'引用复核清单.csv'
if conf.exists():
    vals=list(csv.reader(conf.open(encoding='utf-8-sig')))
    sheet('引用复核清单',vals,[12,20,45,58,35],color='983F28')
for p in sorted(out.glob('[0-9]*_*.csv')):
    data=[list(map(num,row)) for row in csv.reader(p.open(encoding='utf-8-sig'))]
    widths=[min(42,max(14,len(str(k))*1.4+4,max(len(str(r[j]))*1.4 for r in data[1:]))) for j,k in enumerate(data[0])]
    header=data[0]
    if p.stem.startswith('004_') and header[0]=='状态':
        header[0]='试样状态'
    missing=[(k,w) for k,w in [('项目ID',10),('DOI',34),('状态',15)] if k not in header]
    for row in data[1:]:
        pid=row[header.index('项目ID')] if '项目ID' in header else p.stem.split('_')[0]
        meta={'项目ID':pid,'DOI':info[str(int(pid))]['DOI'],'状态':'in_review'}
        row.extend(meta[k] for k,_ in missing)
    header.extend(k for k,_ in missing)
    widths.extend(w for _,w in missing)
    assert len(header)==len(set(header)),p
    sheet(p.stem,data,widths,color='805125')
book=out/'全库精读.xlsx'
wb.save(book)
test=load_workbook(book)
assert test['精读'].max_row==125
for cell in test['精读']['L'][1:]+test['精读']['M'][1:]:
    if cell.hyperlink:assert (out/cell.hyperlink.target).exists()
print(done,len(rows),test.sheetnames)
