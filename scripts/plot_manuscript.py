"""Generate the five review figures and their numeric source tables offline."""
import csv
import os
from pathlib import Path
from collections import Counter
from shutil import copyfile

D=Path('data/processed')
M=D/'manuscript'
F=M/'figures'
F.mkdir(parents=True,exist_ok=True)
cache=Path('data/localization/read_all').resolve()
os.environ.setdefault('MPLCONFIGDIR',str(cache/'mpl'))
os.environ.setdefault('XDG_CACHE_HOME',str(cache/'cache'))
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import font_manager
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FormatStrFormatter

def read(p):
    with p.open(encoding='utf-8-sig') as file:
        return list(csv.DictReader(file))

def save(n,header,rows):
    with (M/f'图{n}源数据.csv').open('w',newline='',encoding='utf-8-sig') as file:
        wr=csv.writer(file)
        wr.writerow(header.split('|'))
        for row in rows:
            assert len(row)==len(header.split('|'))
            wr.writerow(row)

font=Path('/System/Library/Fonts/Hiragino Sans GB.ttc')
if font.exists():
    font_manager.fontManager.addfont(font)
    family=font_manager.FontProperties(fname=font).get_name()
else:
    family='Noto Sans CJK SC'
ink='#173348'; light='#DBE6E8'; teal='#00756E'; rust='#AD490D'; blue='#3764A0'; grey='#485F70'
mpl.rcParams.update({'font.family':[family,'DejaVu Sans'],'axes.spines.top':False,'axes.spines.right':False,
 'axes.edgecolor':'#ADC0C7','xtick.color':grey,'ytick.color':grey,'axes.labelcolor':ink,'pdf.fonttype':3,
 'font.size':11,'axes.unicode_minus':False,'lines.linewidth':2,'text.color':ink})
def label(x,y,t,size=11,c=ink,**kw):
    fig.text(x,y,t,fontsize=size,color=c,va='center',**kw)
def start(n,title,sub):
    global fig
    fig=plt.figure(figsize=(12.6,6.65),facecolor='white')
    label(.05,.926,f'{n:02d}',18,teal)
    label(.107,.926,title,19)
    label(.05,.853,sub,11,grey)
def finish(n,note):
    label(.05,.053,note,10,grey)
    for suffix in ['pdf','png']:
        fig.savefig(F/f'图{n}.{suffix}',dpi=215)
    fig.savefig(cache/f'plot{n}.png',dpi=82)
    plt.close(fig)
def axis(box,grid='y'):
    a=fig.add_axes(box)
    a.tick_params(length=0,pad=6,labelsize=10)
    a.grid(axis=grid,color=light,linewidth=.8)
    a.set_axisbelow(True)
    return a
def box(x,y,w,h,txt,sub,col=teal):
    bg={teal:'#E2F3F0',blue:'#E8EFF7',rust:'#FCF0E4',grey:'#F0F4F5'}[col]
    fig.add_artist(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.001,rounding_size=.01',facecolor=bg,edgecolor='none',transform=fig.transFigure,zorder=-1))
    label(x+.014,y+h*.66,txt,13,col)
    label(x+.014,y+h*.28,sub,10,ink)
def arrow(x,y,u,v):
    plt.annotate('',xy=(u,v),xytext=(x,y),xycoords='figure fraction',textcoords='figure fraction',
                 arrowprops=dict(arrowstyle='->',color=grey,lw=1.1,shrinkA=3,shrinkB=3))
def core(k):return read(D/'core14'/(k+'.csv'))
def full(k):return read(D/'fulltext'/(k+'.csv'))
for suffix in ['pdf','png']:copyfile(D/'fulltext'/('方向与参照.'+suffix),F/f'图1.{suffix}')
inventory=read(Path('data/localization/inventory.csv'))
articles=full('全库索引')
counts=Counter(r['status'] for r in inventory)
assert len(inventory)==len(set(r['doi'].lower() for r in inventory))==304
assert {r['DOI'].lower() for r in articles}=={r['doi'].lower() for r in inventory if r['status']=='已有全文'}
papers={l.split('|')[0] for l in (M/'引文依据.psv').read_text().splitlines()}
assert len(papers)==36
coreids={r['ID'] for r in articles if r['组']=='K'}
assert len(coreids)==14 and coreids<=papers
tr=core('输运')
checks=Counter(k for r in tr for k in ['PF差%','zT差%','σ差%'] if r[k])
assert checks=={'PF差%':24,'zT差%':51,'σ差%':10}
assert len(tr)==135 and sum(r['算术']=='有差异' for r in tr)==3
assert sum(r['方向']=='方向未明' and bool(r['zT差%']) for r in tr)==13
save(2,'层级|口径|数量|来源', [('题录',k,v,'inventory.csv') for k,v in counts.items()]+
 [('全文','核心',14,'全库索引'),('全文','扩展',110,'全库索引'),('引用','核心',14,'引文依据'),('引用','扩展',22,'引文依据'),('核心摘录','输运',135,'输运'),('核心摘录','结构力学器件',79,'结构力学器件')]+[('首次对照',k,v,'输运') for k,v in checks.items()]+[('首次对照','超出5%',3,'三项回查'),('zT对照','方向未明',13,'输运')])
start(2,'从本地题录到正文证据','上排按 DOI 与全文文件计数。下排只统计核心研究的取数与复算，同一篇可贡献多条记录。')
fig.add_axes([0,0,1,1]).axis('off')
box(.05,.594,.245,.164,'304 条项目题录','每个 DOI 计一次',blue)
box(.37,.594,.245,.164,'124 份本地全文','14 篇核心研究及 110 篇扩展文献')
box(.69,.594,.26,.164,'36 篇列入正文','14 篇核心研究及 22 篇扩展文献')
arrow(.295,.676,.37,.676);arrow(.615,.676,.69,.676)
label(.05,.54,'180 条无本地全文',11,rust)
label(.05,.49,'待查 135　开放线索 24　链接待补 12　评审或勘误 9',10,grey)
label(.69,.54,'88 份保留在精读目录',11,grey)
label(.69,.49,'选例以可追溯性和研究问题为准',10,grey)
label(.05,.399,'核心 14 篇的取数与复算',14)
box(.05,.19,.245,.154,'135 行输运记录','另有 79 行结构、力学和器件记录',blue)
box(.37,.19,.245,.154,'85 项算术对照','PF 24 项　zT 51 项　电导率 10 项')
box(.69,.19,.26,.154,'3 项初始偏差超过 5%','同温插值后 1 项缩小，2 项保留分歧',rust)
arrow(.295,.266,.37,.266);arrow(.615,.266,.69,.266)
label(.37,.14,'51 项 zT 对照中有 13 项方向未明，仅核算术。',10,grey)
finish(2,'项目快照　题录清单、全文索引及核心输运表。文件数与复算次数均不能作为独立实验数。')
start(3,'功率因子增加时，哪些样品的 zT 仍会下降？','横轴与纵轴均为同温比值。虚线表示两者增幅相等，线上方 zT 提高，线下方 zT 降低。')
label(.06,.766,'A    更换工艺　SPS / 热压',14)
label(.535,.766,'B    更换方向　垂直 / 平行压轴',14)
a=axis([.105,.253,.345,.433],'both');b=axis([.58,.253,.345,.433],'both')
for ax,lo,hi,ticks in [(a,.92,1.22,[.95,1,1.05,1.1,1.15,1.2]),(b,.95,1.78,[1,1.2,1.4,1.6])]:
    ax.set(xlim=(lo,hi),ylim=(lo,hi),xlabel='总热导比',ylabel='功率因子比',xticks=ticks,yticks=ticks)
    ax.plot([lo,hi],[lo,hi],'--',lw=1.2,color=grey)
    ax.axhline(1,color='#A8B9C3',lw=.95);ax.axvline(1,color='#A8B9C3',lw=.95)
    ax.fill_between([lo,hi],[lo,hi],hi,color='#F0F9F6',zorder=-1)
    ax.xaxis.set_major_formatter(FormatStrFormatter('%.2f'))
    ax.yaxis.set_major_formatter(FormatStrFormatter('%.2f'))
rows=[]
for axisid,color,mark,lab in [('A',teal,'o','垂直压轴'),('C',rust,'s','平行压轴')]:
    seq=[r for r in full('300_方向与工艺') if r['分子']=='SPS-'+axisid and r['分母']=='HP-'+axisid]
    x=[float(r['κ总比']) for r in seq];y=[float(r['PF比']) for r in seq]
    a.plot(x,y,marker=mark,ms=6,color=color,lw=1.1,label=lab)
    for j,r in enumerate(seq):
        rows.append(['A','300',r['分子'],r['分母'],r['温度 K'],x[j],y[j],r['zT比'],'原表 p32'])
        if j==2:
            a.annotate('100 ℃',xy=(x[j],y[j]),xytext=(-48,-9) if axisid=='A' else (4,10),textcoords='offset points',color=color,fontsize=10)
for i,(color,mark,lab) in enumerate([(teal,'o','Pindel · PECS'),(blue,'s','Madavali · 热压')]):
    seq=core('文内对照')[2*i:2*i+2]
    x=[float(r['κ总比']) for r in seq];y=[float(r['PF比']) for r in seq]
    b.plot(x,y,marker=mark,ms=7,color=color,lw=1,label=lab)
    for j,r in enumerate(seq):
        rows.append(['B',r['参照'][:3],r['比较'],r['参照'],r['温度 K'],x[j],y[j],r['zT比'],'近邻点图估'])
        b.annotate(r['温度 K']+' K',xy=(x[j],y[j]),xytext=(((5,-16) if i else (-37,-16)) if not j else (4,9)),textcoords='offset points',color=color,fontsize=10)
for ax in (a,b):
    ax.legend(ncol=2,loc='upper center',bbox_to_anchor=(.5,-.204),fontsize=10,frameon=False)
save(3,'面板|项目ID|分子|分母|温度 K|总热导比|PF比|原zT比|来源',rows)
finish(3,'A　Kumari 等，25–300 ℃，线按温度顺序连接。 B　Pindel 图 5、Madavali 图 3–4，温度为约值。跨方向拼接示例不入图。')
start(4,'结构观察与热导分解的证据边界','左图比较空间尺度。右图固定 100 ℃ 的实测电导率与总热导，考察两种工艺使用同一假设 L 时的余项差。')
label(.05,.756,'A    一个测量区域内可包含多段梯度',13)
label(.517,.756,'B    热导余项之差（SPS − 热压）',13)
a=axis([.075,.334,.328,.307],'x')
a.barh([1,0],[20,4.5],height=.36,color=[blue,teal])
a.set(xlim=(0,24),ylim=(-.36,1.72),xticks=[0,5,10,15,20],yticks=[],xlabel='空间尺度 (μm)')
for k,(v,t) in enumerate([(4.5,'成分梯度区宽度'),(20,'扫描热探针空间分辨率')]):
    a.text(.1,k+.30,t,fontsize=11)
    a.text(v+.45,k,str(v),va='center')
label(.065,.194,'约 4.4 倍的尺度差限制了单个梯度区的热阻归因。',10,grey)
b=axis([.61,.27,.32,.394])
b.set(xlim=(1.2,2),ylim=(-.06,.10),xticks=[1.2,1.4,1.6,1.8,2],xlabel='假设 L  (10⁻⁸ W·Ω/K²)',ylabel='余项差  [W/(m·K)]')
b.axhline(0,color=ink,lw=1)
b.yaxis.set_major_formatter(FormatStrFormatter('%.2f'))
raw={(r['路线'],r['轴']):r for r in full('300_原表复算') if r['温度 ℃']=='100'}
rows=[]
for axid,clr,symbol,name in [('A',teal,'o','垂直压轴'),('C',rust,'s','平行压轴')]:
    x=[1.2,1.4,1.6,1.8,2.0];y=[]
    for L in x:
        parts=[]
        for method in ['HP','SPS']:
            r=raw[method,axid]
            k=float(r['κ总 W/(m·K)']);sig=float(r['σ S/cm'])
            parts += [sig,k,k-L*1e-6*sig*373.15]
        y.append(parts[-1]-parts[2])
        rows.append(['300',name,373.15,L,*parts,y[-1],'p32，假设共用 L'])
    b.plot(x,y,color=clr,marker=symbol,label=name,clip_on=False)
    b.text(1.23,y[0]+.011,name,color=clr,fontsize=10)
save(4,'项目ID|方向|T (K)|L (10⁻⁸ WΩ/K²)|HP σ S/cm|HP κ总|HP 余项|SPS σ S/cm|SPS κ总|SPS 余项|SPS减HP余项 W/(m·K)|来源',rows)
finish(4,'A　Siqi Liu 等，图 1–4 与方法。 B　Kumari 等，第 32 页。L 的取值用于敏感性分析，不代表实测区间或置信区间。')
start(5,'相同温区内，曲线积分能否复现论文报告值？','按图中标记估读，阴影为名义 300–500 K 积分范围。各图共用坐标，仅比较同一曲线与对应报告值。')
rows=[]
for j,(i,sample,title,ref,c) in enumerate([('252','PBM x=0.3','A    Liu · PBM，x = 0.3','正文',teal),('159','BST-1','B    Zhou · BST-1','柱图',blue),('248','BST','C    Lee · 未掺杂 BST','柱图',rust)]):
    pts=[r for r in core('曲线点') if r['ID']==i and r['样品']==sample]
    avg=next(r for r in core('积分复核') if r['ID']==i and r['样品']==sample)
    x=[float(r['K']) for r in pts];y=[float(r['zT估读']) for r in pts]
    assert x[0]==300 and x[-1]==500
    areas=[(b-a)*(v+u)*.5 for a,b,u,v in zip(x,x[1:],y,y[1:])]
    m=round(sum(areas)/200,7)
    assert abs(m-float(avg['梯形均值']))<.00006
    value=float(avg['原文或柱高'])
    rows.extend([[i,sample,t,z,area,m,value,ref,avg['PDF出处'],avg['口径']] for t,z,area in zip(x,y,['']+areas)])
    left=.071+j*.319
    label(left-.016,.755,title,13)
    ax=axis([left,.315,.257,.367])
    ax.set(xlim=(291,509),ylim=(0,2.1),xticks=[300,350,400,450,500],yticks=[0,.5,1,1.5,2],xlabel='温度 (K)')
    if j==0:ax.set_ylabel('zT')
    ax.fill_between(x,0,y,color=c,alpha=.10)
    ax.plot(x,y,'o-',ms=5,color=c)
    ax.hlines(value,300,500,color=ink,lw=1.4,linestyles='dashed')
    ax.hlines(m,300,500,color=c,lw=1.4,linestyles='dotted')
    label(left,.162,f'积分  {m:.4f}     {ref}  {value:.2f}',12,c)
    label(left,.113,f'{len(x)} 点     差值  {m-value:+.4f}',10,grey)
save(5,'项目ID|样品|名义温度 K|图估zT|至此点梯形面积 K|积分均值|原报或柱高|依据|定位|限制',rows)
finish(5,'虚线为原报值或柱高，点线为梯形积分均值。A  图 8　B  图 1g、2f　C  图 7a–b。图估位数供复算，C 暂不用于计算增幅。')
start(6,'从热电腿到模块，哪些条件会改变性能判断？','同一 p 型配方用于制冷与发电时，n 腿、对数和测试目标均发生变化。下图以 Jin 等的器件为例。')
fig.add_axes([0,0,1,1]).axis('off')
for j,(head,sub) in enumerate([('01   压坯','配方、成分及烧结批次'),('02   切腿','方向、腿长及横截面积'),('03   接触','阻挡层、接触电阻及老化'),('04   模块','端温、负载、n 腿及对数')]):
    x=.05+j*.233
    box(x,.65,.2,.13,head,sub,blue if j in [0,1] else teal)
    if j<3:arrow(x+.20,.715,x+.233,.715)
label(.05,.57,'A    七对制冷模块',14)
label(.562,.57,'B    两对发电模块',14)
label(.05,.515,'商用 n 型 Bi₂Te₂.₇Se₀.₃　端点之间为最大温差',10,grey)
label(.562,.515,'n 型 Mg₃Sb₀.₈Bi₁.₂　热端 523 K，冷端 298 K',10,grey)
rows=full('202_组件')
ax=axis([.082,.204,.389,.253],'x')
ax.set(xlim=(211,370),ylim=(-.5,2.5),yticks=[],xticks=[220,250,280,310,340,370],xlabel='端温 (K)')
for j,r in enumerate(rows[:3]):
    h=float(r['热端 K']);t=float(r['按差推冷端 K']);dt=h-t
    assert dt==float(r['温差 K'])
    ax.plot([t,h],[2-j]*2,color='#8DA7AF',lw=3,zorder=1)
    for a,clr,direction in [(t,teal,-1),(h,rust,1)]:
        ax.scatter(a,2-j,color=clr,s=55,zorder=2)
        ax.text(a+direction*5,2-j,f'{a:.0f}',color=clr,va='center',ha='right' if direction<0 else 'left',fontsize=11)
    ax.text((t+h)/2,2-j+.18,f'{dt:.0f} K',va='bottom',ha='center',fontsize=10)
for j,r in enumerate(rows[3:]):
    text='最大功率' if j==0 else '最高效率'
    box(.561,.336-j*.163,.386,.126,text+'    '+r['数值']+(' W' if j==0 else '%'),f"工作电流   {float(r['电流 A']):.2f} A",teal if j==0 else blue)
save(6,'|'.join(rows[0]),[list(r.values()) for r in rows])
finish(6,'Jin 等，图 1f、图 8 和第 10–12 页。A  左端为推算冷端，右端为设定热端。B  两个峰值在不同电流下取得。')
