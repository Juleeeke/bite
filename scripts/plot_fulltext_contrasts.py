"""Two checks on baseline dependence. Run from project root."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter
out=Path('data/processed/fulltext')
def rows(title):
    return list(csv.DictReader((out/title).open(encoding='utf-8-sig')))
font=Path('/System/Library/Fonts/Hiragino Sans GB.ttc')
if font.exists():
    font_manager.fontManager.addfont(font)
    plt.rcParams['font.family']=[font_manager.FontProperties(fname=font).get_name(),'DejaVu Sans']
else:plt.rcParams['font.family']=['Noto Sans CJK SC','DejaVu Sans']
ink='#183449'
sub='#455f70'
teal='#00736B'
orange='#AE480D'
fig=plt.figure(figsize=(12.6,6.1),facecolor='white')
def label(x,y,s,size=11,c=ink):fig.text(x,y,s,fontsize=size,color=c,va='center')
label(.055,.91,'同一项性能增益，取决于测量方向和参照样品',20)
label(.055,.84,'左图固定温度和方向比较两种工艺，右图固定样品和温区更换比较基准。各面板均为文内比较。',11,sub)
label(.055,.734,'A   SPS 相对热压的 zT 变化',14)
label(.585,.734,'B   添加 0.15 wt% AgSbTe₂ 的效果',14)
a=fig.add_axes([.094,.275,.414,.38])
b=fig.add_axes([.683,.275,.25,.38])
for ax in (a,b):
    for s in ax.spines.values():s.set_visible(False)
    ax.tick_params(length=0,pad=8,colors=sub,labelsize=10)
    ax.set_axisbelow(True)
    ax.grid(axis='y' if ax is a else 'x',color='#DFE8E9')
a.axhline(0,c=ink,lw=1)
a.yaxis.set_major_formatter(FuncFormatter(lambda y,pos:f'{y:.0f}%'))
a.set_ylim(-18,30)
a.set_xticks([25,50,100,150,200,250,300])
a.set_xlim(16,309)
a.set_xlabel('测量温度 (°C)',color=sub,labelpad=6)
for axis,col,m,off in [('A',teal,'o',3.5),('C',orange,'s',-4.2)]:
    data=[r for r in rows('300_方向与工艺.csv') if r['分子']=='SPS-'+axis and r['分母']=='HP-'+axis]
    assert len(data)==7
    x=[float(r['温度 ℃']) for r in data]
    y=[float(r['zT变化%']) for r in data]
    a.plot(x,y,color=col,marker=m,lw=2,ms=6)
    a.text(100,y[2]+off,f'{y[2]:+.1f}%',color=col,ha='center',fontsize=11)
label(.092,.674,'垂直压轴 (A)',11,teal)
label(.232,.674,'平行压轴 (C)',11,orange)
label(.585,.674,'303–483 K 区间平均 zT',11,sub)
data=rows('211_基线.csv')
v=[float(data[j]['303–483 K平均zT']) for j in [0,1,3]]
assert data[3]['AgSbTe₂ (wt%)']=='0.15'
for j,(n,c) in enumerate(zip(v,['#91A7B0','#597688',teal])):
    b.barh(2-j,n,color=c,height=.53)
    b.text(n+.034,2-j,f'{n:.2f}',va='center',color=ink,fontsize=12)
b.set_xlim(0,1.48)
b.set_ylim(-.58,2.58)
b.set_xticks([0,.4,.8,1.2])
b.set_yticks([2,1,0],['商用直烧','球磨空白','球磨加料'])
label(.585,.173,'相对商用直烧 +27.6%    相对球磨空白 +19.0%',11,teal)
label(.055,.078,'来源   Kumari 等，PDF 第 32 页 p 型表。连线仅引导阅读。',10,sub)
label(.585,.078,'Qu 等，PDF 第 8 页图 10b。按柱顶圆整值计算。',10,sub)
for ext in ('png','pdf'):fig.savefig(out/('方向与参照.'+ext),dpi=170)
fig.savefig('data/localization/read_all/check.png',dpi=85)
