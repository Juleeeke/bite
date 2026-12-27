"""Plot the two 300 K within-paper orientation contrasts."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

base = Path(__file__).resolve().parents[1] / 'data/processed/core14'
font = Path('/System/Library/Fonts/Hiragino Sans GB.ttc')
if font.exists():
    font_manager.fontManager.addfont(font)
    plt.rcParams['font.family'] = [font_manager.FontProperties(fname=font).get_name(), 'DejaVu Sans']
else:
    plt.rcParams['font.family'] = ['Noto Sans CJK SC','DejaVu Sans']
plt.rcParams['pdf.fonttype'] = 3
with (base / '文内对照.csv').open(encoding='utf-8-sig') as f:
    pairs = {a[0]:a for a in list(csv.reader(f))[1:]}
ink, grey, line = '#123444','#486470','#d7e4e4'
fig=plt.figure(figsize=(11.6,6.1),facecolor='white')
def label(x,y,s,sz=11,col=grey):
    fig.text(x,y,s,fontsize=sz,color=col,va='center')
label(.06,.916,'300 K 下，功率因子的方向增益能否抵消热导率的上升？',20,ink)
label(.06,.835,'各项均为同一研究内的垂直方向值 ÷ 平行方向值。以压制轴为参照，虚线表示两个方向相等。')
for idx,(key,title,color,ref) in enumerate([
        ('147-05','A   Pindel  |  PECS 压坯','#006E74','图 5a–d    /    147-05、147-06'),
        ('261-04','B   Madavali  |  热压块体','#A84E24','图 3c、4a、4d    /    261-04、261-03')]):
    x=.06+.48*idx
    r=pairs[key]
    vals=[float(r[c]) for c in (4,5,7)]
    label(x,.724,title,14,ink)
    ax=fig.add_axes([x+.122,.318,.275,.333])
    ax.set(xlim=(.6,1.85),ylim=(-.55,2.55))
    ax.set_xticks([.6,.8,1,1.2,1.4,1.6,1.8])
    ax.set_yticks([0,1,2],['优值  zT','总热导率  κ','功率因子  PF'])
    ax.tick_params(length=0,pad=9,colors=grey,labelsize=10.5)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.axvline(1,color=ink,ls='--',lw=1,zorder=0)
    for y,v in zip((2,1,0),vals):
        ax.hlines(y,.6,1.8,color=line,lw=1)
        ax.hlines(y,1,v,color=color,lw=4)
        ax.plot(v,y,'o' if y else 'D',ms=9,mec='white',mfc=color)
        ax.text(v+.055 if v>=1 else v-.055,y,f'{v:.2f}',va='center',
                ha='left' if v>=1 else 'right',color=color,fontsize=12,bbox=dict(facecolor='white',edgecolor='none',pad=1))
    label(x,.187,f"垂直方向的 zT 约{'低' if vals[2]<1 else '高'} {abs(float(r[8])):.0f}%",14,color)
    label(x,.125,ref,10)
label(.06,.048,'数据取自两文图中约 300 K 的标记点。A 的 PF 由 S 和 σ 复算，B 的 PF 及两组 zT 均为读图估计。',9.5)
for ext in ('png','pdf'):
    fig.savefig(base / ('方向对照300K.'+ext),dpi=170)
