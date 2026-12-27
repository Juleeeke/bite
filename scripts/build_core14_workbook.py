"""Recheck curated local CSV transcriptions and export the offline reading workbook."""
import csv
import hashlib
import math
import re
import unicodedata
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/processed/core14'
BOOK = OUT / '核心14篇数据与复核.xlsx'


def read(name):
    with (OUT / (name + '.csv')).open(encoding='utf-8-sig') as f:
        return list(csv.reader(f))


def number(x):
    if x in ('', 'NaN'):
        return None
    if re.fullmatch(r'-?\d+(\.\d+)?([eE][+-]?\d+)?', x):
        return float(x) if '.' in x or 'e' in x.lower() else int(x)
    return x


def width(s):
    return sum(2 if unicodedata.east_asian_width(x) in 'WFA' else 1 for x in str(s))


def check():
    meta = {a[0]: a for a in read('文献索引')[1:]}
    assert len(meta) == 14
    for a in meta.values():
        assert hashlib.sha256((ROOT / a[12]).read_bytes()).hexdigest() == a[14]
        assert a[8] in (ROOT / a[13]).read_text()
    rows = {a[0]: [number(x) for x in a] for a in read('输运')[1:]}
    assert len(rows) == len(read('输运')) - 1
    pairs = []
    for a in rows.values():
        assert a[29] == meta[str(a[1])][8] and a[30] == 'in_review'
        s, c, pf, k, z, n, mu, rho = a[7:15]
        p = s * s * c / 1e6 if s and c else None
        h = n * 1.602176634 * mu if n and mu else None
        if a[4] == '跨向':
            assert a[22] is None
        b = (pf or p) * a[3] / (10000 * k) if (pf or p) and k and isinstance(a[3], (int,float)) and a[4] != '跨向' else None
        for j, (v, ref, label) in enumerate([(p,pf,'PF'),(b,z,'zT'),(h,c or (10000/rho if rho else None),'σ')]):
            if v is None:
                assert a[21+j] is None
                continue
            assert abs(v-a[21+j]) < 0.000006
            if ref:
                d = (v-ref)*100/ref
                assert abs(d-a[24+j]) < 0.000006
                pairs.append([a[0],a[2],a[3],a[4],label,ref,round(v,4),round(d,2),
                              '回查' if abs(d)>5 else '差≤5%',a[5],a[6]])
    for a in read('旧记录对照')[1:]:
        assert all(rows[x][1] == int(a[1]) for x in a[5].split(' / '))
    pts = read('曲线点')[1:]
    used = 0
    for a in read('积分复核')[1:]:
        seq = [(float(b[2]),float(b[3])) for b in pts if b[:2]==a[:2]]
        assert len(seq)==int(a[4]) and seq[0][0]==float(a[2]) and seq[-1][0]==float(a[3])
        used += len(seq)
        assert all(i[0]<j[0] for i,j in zip(seq,seq[1:]))
        area = math.fsum(y*(seq[min(i+1,len(seq)-1)][0]-seq[max(0,i-1)][0])/2
                         for i,(_,y) in enumerate(seq))
        assert abs(area/(seq[-1][0]-seq[0][0])-float(a[5]))<0.00006
    assert used == len(pts)
    pairs.sort(key=lambda a: -abs(a[7]))
    return [['编号','样品','K / 条件','方向','指标','原值或图估','复算','相对差 %','提示','PDF出处','取值']]+pairs


def contrasts():
    data = {a[0]: [number(v) for v in a] for a in read('输运')[1:]}
    out = [['参照','比较','温度 K','比较因素','PF比','κ总比','PF比/κ比','zT比','zT变化 %','使用边界']]
    specs = [
        ('147-05','147-06','PECS ⊥/∥','同压坯，图读，不能代表打印件'),
        ('147-07','147-08','PECS ⊥/∥','约425 K，两温度点来自同一对试样'),
        ('261-04','261-03','HP ⊥/∥','按子图重读图例，力学另列'),
        ('261-06','261-05','HP ⊥/∥','同一对试样，非独立重复'),
        ('008-06','008-07','20/0 wt% Te','以350 K附近图估为辅，密度和织构共同变'),
        ('008-06','008-08','25/0 wt% Te','同一参照，008-08超出回查线，暂缓'),
        ('252-01','252-02','PBM/BM','固定x=0，首点约读，制备时间待核'),
        ('252-02','252-04','PBM x=0.3/0','共享PBM零添加，首点近似'),
        ('159-07','159-08','10/1 min','同为手磨，成分也有变化，曲线重叠'),
        ('159-13','159-15','10/1 min','同上，不能据小差值排名'),
        ('205-11','205-13','1/0 mol%','跨基体和复合材料，仅示范，分层汇总'),
        ('205-12','205-13','1/0.5 mol%','同为复合材料，邻近剂量差小'),
        ('205-14','205-13','1/2 mol%','同为复合材料，邻近剂量差小')]
    for a,b,key,reason in specs:
        u,v=data[a],data[b]
        assert u[1]==v[1] and u[3]==v[3]
        assert (u[4]==v[4] or {u[4],v[4]}=={'⊥压','∥压'})
        p=(v[9] or v[21])/(u[9] or u[21])
        k=v[10]/u[10]
        z=v[11]/u[11]
        out.append([a,b,u[3],key,round(p,4),round(k,4),round(p/k,4),round(z,4),
                    round((z-1)*100,2),reason])
    return out


def make_sheet(book, title, rows, fixed, sizes):
    sheet = book.create_sheet(title)
    sheet.freeze_panes = fixed
    sheet.sheet_view.showGridLines = False
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.page_setup.orientation = 'landscape'
    sheet.page_setup.fitToWidth = 1
    sheet.page_setup.fitToHeight = 0
    sheet.print_title_rows = '1:1'
    sheet.sheet_properties.tabColor = '11786F' if title in ('读表说明','文献索引','算术复核','积分复核') else '2D5475'
    for j, sz in enumerate(sizes,1):
        sheet.column_dimensions[get_column_letter(j)].width=sz
    for i, line in enumerate(rows,1):
        assert len(line)==len(sizes), (title,i)
        height = 34
        for j,v in enumerate(line,1):
            v = number(v) if isinstance(v,str) else v
            cell = sheet.cell(i,j,v)
            color = '15384F' if i==1 else ('EDF5F6' if i%2==0 else 'FFFFFF')
            ink = 'FFFFFF' if i==1 else '18374A'
            if i>1 and v in ('回查','有差异','禁复算','跨向','方向未明'):
                color,ink = 'FFE5C8','954917'
            if i>1 and title=='文献索引' and j in (12,13,14):
                cell.hyperlink = v if j==12 else '../../../'+v
                cell.value = {12:'Zotero',13:'本机 PDF',14:'精读卡'}[j]
                ink = '087269'
            if isinstance(v,float):
                cell.number_format='0.0#E+00' if abs(v)>1e7 else '0.0###'
            cell.font=Font(name='Microsoft YaHei',size=10,color=ink,bold=i==1)
            cell.fill=PatternFill('solid',fgColor=color)
            cell.alignment=Alignment(vertical='center',wrap_text=True)
            height=max(height,18*math.ceil(width(cell.value)/(sizes[j-1]*.87))+9)
        sheet.row_dimensions[i].height=height
    if title != '读表说明':
        sheet.auto_filter.ref = sheet.dimensions


def second_pass():
    # Coordinates in the embedded p4/p5 figure rasters, origin at top left.
    def interpolate(tick, pt1, pt2, y0, v0, y1, v1):
        x, y = pt1
        xx, yy = pt2
        pixel = y + (tick - x) * (yy - y) / (xx - x)
        return v0 + (pixel - y0) * (v1 - v0) / (y1 - y0)

    k = interpolate(237.5, (234, 172), (276, 165.5), 175.5, 1, 42.5, 1.4)
    pf = interpolate(229.5, (221, 590), (275, 640), 667.5, 3, 556.5, 4)
    z = interpolate(758, (754, 683), (798, 699), 739.5, 1, 637, 1.4)
    calc = pf * .001 * 350 / k
    rows = [['编号','核对位置','核查量','基准','复算','单位','相对差 %','判断','状态']]
    def add(key, loc, prop, ref, value, unit, decision):
        rows.append([key, loc, prop, ref, round(value,6), unit,
                     round((value/ref-1)*100,3) if ref else '', decision, 'in_review'])
    add('261-02','p6 正文及 p7 表2','σ∥',806.82,1.602176634*2.125*282.2,'S/cm',
        '同列原数复现差异。保留正文与Hall推算值，暂不据此解释迁移率。')
    add('248-06','p9 表2','PF',37.11,149**2*1783e-6,'μW/(cm·K²)',
        '按原表末位取整范围仍不重叠。不以复算值覆盖作者原报。')
    add('008-08','p4 图4A','κ⊥，350 K','',k,'W/(m·K)','原图标记中心间线性插值。')
    add('008-08','p5 图5C','PF⊥，350 K','',pf,'mW/(m·K²)','单位与输运表相差十倍。')
    add('008-08','p5 图5D','zT⊥，350 K',round(z,6),calc,'1',
        '基准为图5D插值。复算取图4A与5C插值。p6结论另报1.24，保留首次读数和插值记录。')
    return rows


def main():
    pairs = check()
    book = Workbook()
    book.remove(book.active)
    intro = [
        ['近室温 p 型 Bi–Sb–Te','核心论文复核  /  14 篇','使用边界'],
        ['01  文献索引','按 ID 连接本机 PDF、Zotero 及逐篇精读卡。页码为 PDF 文件页。','原始文件指纹保存在末列。'],
        ['02  算术复核','逐项比对 PF、zT、σ。相对差 = 100 × (复算 / 原值 − 1)。绝对差超过 5% 时提示回查。','5% 仅是复查顺序，不能判定实验真伪。'],
        ['03  输运','PF = S²σ × 10⁻⁶。zT = PF × T × 10⁻⁴ / κ总。优先取同一行原 PF，缺失时用计算 PF。','图估为坐标近似值。图文行按备注区分来源。室温不自动设为 300 K。'],
        ['04  Hall','σ = 1.602176634 × n × μ，n 的表中单位为 10¹⁹ cm⁻³。ρ 换算 σ 用 10000 / ρ。','Hall 关系可由同组数据定义，不构成独立实验验证。'],
        ['05  积分复核','对曲线点作相邻梯形求和并除以温区宽度。差值为复算减原文。','积分和输运有重合点，请勿相加计作独立样本。保留位数供复算。'],
        ['06  结构力学器件','包括局域观测、模型范围和器件条件。相同单位不代表同一物理对象。','器件、单腿、计算结果须分开。'],
        ['07  旧记录对照','保留原始主库，记录本次修订、分拆和不再采用的理由。','本表为静态复核快照。所有数据待人工确认。'],
        ['08  三项回查','列出原告警二次复核结果，008-08 使用同温插值。','坐标及取整范围见 docs/核心14篇复核.md。保留输运表首次读数。']]
    make_sheet(book,'读表说明',intro,'B2',[32,76,49])
    make_sheet(book,'文献索引',read('文献索引'),'C2',[8,23,33,41,10,10,10,49,34,70,31,15,14,14,35])
    make_sheet(book,'文内对照',contrasts(),'C2',[14,14,12,24,11,11,16,12,15,50])
    make_sheet(book,'算术复核',pairs,'C2',[14,23,14,20,10,14,15,14,13,43,12])
    checks = second_pass()
    make_sheet(book,'三项回查',checks,'B2',[14,22,20,14,14,19,14,54,16])
    with (OUT / '三项回查.csv').open('w',newline='',encoding='utf-8-sig') as f:
        csv.writer(f).writerows(checks)
    make_sheet(book,'积分复核',read('积分复核'),'C2',[8,22,11,11,9,14,14,12,24,53])
    make_sheet(book,'曲线点',read('曲线点'),'C2',[9,22,12,14,17,26,38])
    make_sheet(book,'输运',read('输运'),'D2',[14,8,23,14,21,36,10]+[14]*20+[15,54,38,15])
    make_sheet(book,'结构力学器件',read('结构力学器件'),'C2',[9,23,25,29,16,21,27,34,38])
    make_sheet(book,'旧记录对照',read('旧记录对照'),'C2',[38,9,14,11,12,32,22,56,48])
    make_sheet(book,'后续90篇',read('后续90篇'),'D2',[14,14,9,18,30,41,68,35,48,34,26])
    make_sheet(book,'增补20篇',read('增补20篇'),'C2',[16,12,65,35,10,22,49,30])
    with (OUT / '文内对照.csv').open('w',newline='',encoding='utf-8-sig') as f:
        csv.writer(f).writerows(contrasts())
    book.save(BOOK)
    with BOOK.open('rb') as f:
        checkbook=load_workbook(f)
        for row in list(checkbook['文献索引'].rows)[1:]:
            for c in row[12:14]:
                assert (OUT / c.hyperlink.target).resolve().is_file()
        print({w.title:w.max_row-1 for w in checkbook})
        assert all(c.data_type not in ('f','e') for w in checkbook for row in w for c in row)


if __name__=='__main__':
    main()
