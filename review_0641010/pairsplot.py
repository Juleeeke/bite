"""Draw paired near-room-temperature and peak zT gains for the BST review.

Run from the repository root, optionally passing a source CSV and an output SVG.
The public function accepts the full, unfiltered bst_zt_peak_migration_db.csv DataFrame.
"""
from pathlib import Path

def plot_pairs(df, path):
    import matplotlib as mpl
    from matplotlib.figure import Figure
    from matplotlib.font_manager import fontManager
    import numpy as np
    import pandas as pd

    c = df.in_high_conf_core.astype(str).str.strip().str.lower().isin(['true', '1'])
    selected = df.loc[(df.material_type=='p-BST 主表') & c].copy()
    vals = ['T_max_K','ctrl_T_max_K','zT_max','zT_300K','ctrl_zT_max','ctrl_zT_300K']
    selected[vals] = selected[vals].apply(pd.to_numeric, errors='coerce')
    pairs = selected.loc[(selected[vals] > 0).all(axis=1) &
                         (selected.T_max_K - selected.ctrl_T_max_K >= 10)].copy()
    pairs['rt'] = 100*(pairs.zT_300K/pairs.ctrl_zT_300K - 1)
    pairs['pk'] = 100*(pairs.zT_max/pairs.ctrl_zT_max - 1)
    pairs = pairs.sort_values(['rt','record_id']).reset_index(drop=True)
    # This figure is tailored to the audited sample. Fail visibly on changed data.
    if (len(pairs)!=25 or pairs.doi.nunique()!=25 or not (pairs.pk>pairs.rt).all() or
        pairs.iloc[-1].record_id!='RT-126' or pairs.pk[:-1].max()>90 or pairs.rt.min()<-25):
        raise ValueError("Check the 25-pair selection and axis limits before reusing this chart.")
    navy, teal, orange, gray = '#122F49','#00796E','#BD4C19','#526A78'
    rule, stem, pale = '#D9E4E8','#93ACB8','#F2F7F8'
    fontnames = {f.name for f in fontManager.ttflist}
    cn = next((f for f in ['Source Han Sans SC','Noto Sans CJK SC','PingFang SC',
                           'Microsoft YaHei','Arial Unicode MS'] if f in fontnames),None)
    if not cn:
        raise RuntimeError("Install Source Han Sans SC or Noto Sans CJK SC to render Chinese labels.")
    style = {'svg.fonttype':'path','svg.hashsalt':'bst-pairs-0641010',
             'font.family':['DejaVu Sans',cn], 'font.size':8.5, 'text.color':navy,
             'axes.unicode_minus':True, 'savefig.bbox':None, 'savefig.transparent':False}
    W,H = 170,67
    with mpl.rc_context(style):
        fig = Figure(figsize=(W/25.4,H/25.4),facecolor='white')
        ax = fig.add_axes([0,0,1,1])
        ax.set_xlim(0,W)
        ax.set_ylim(H,0)
        ax.set_axis_off()
        def label(x,y,msg,sz=8.5,col=navy,ha='left',bold=False):
            ax.text(x,y,msg,fontsize=sz,va='center',ha=ha,color=col,
                    fontweight='bold' if bold else 'normal')
        def dot(x,y,col,peak=False):
            ax.plot(x,y,marker='D' if peak else 'o',markersize=4.25 if peak else 5.35,
                    markerfacecolor='white' if peak else col,markeredgecolor=col if peak else 'white',
                    markeredgewidth=1.12 if peak else .43,linestyle='None',zorder=6 if peak else 5)
        def line(x0,x1,y,col=rule,lw=.5):
            ax.plot([x0,x1],[y,y],color=col,lw=lw,solid_capstyle='butt')
        def Y(v): return 42.8-v*.335
        label(.6,4,'相对各自对照的变化',8.8,navy,bold=True)
        down=int((pairs.rt<0).sum())
        flat=int((pairs.rt==0).sum())
        up=int((pairs.rt>0).sum())
        for x,txt,col,is_pk in ((46,'峰值 zT',navy,True),(69,f'近室温上升 {up} 对',teal,False),
                                (104,f'持平 {flat} 对',gray,False),(131,f'下降 {down} 对',orange,False)):
            dot(x,4,col,is_pk)
            label(x+3.3,4,txt,8.65,col,bold=True)
        xgrid= np.linspace(14,139,24)
        for v in [-20,0,20,40,60,80]:
            label(9.6,Y(v),f'{v}%'.replace('-','−'),7.6,navy if v==0 else gray,'right')
            line(11.5,141.8,Y(v),navy if v==0 else rule,.85 if v==0 else .5)
        for x,row in zip(xgrid,pairs.iloc[:-1].itertuples()):
            ax.plot([x-1.08,x+1.08],[Y(row.pk),Y(row.rt)],color=stem,lw=1.25)
            dot(x+1.08,Y(row.rt),teal if row.rt>0 else (orange if row.rt<0 else gray))
            dot(x-1.08,Y(row.pk),navy,True)
            label(x,54,row.record_id.split('-')[-1],6.6,gray,'center')
        # Display the extreme pair in a separate labelled panel with the same mm/% scale.
        ax.add_patch(mpl.patches.Rectangle((144.5,10),24.9,47,fc=pale,ec='none',zorder=0))
        x=156.95
        tail=pairs.iloc[-1]
        y1=25
        y2=y1+(tail.pk-tail.rt)*.335
        ax.plot([x-1.08,x+1.08],[y1,y2],color=stem,lw=1.25)
        dot(x-1.08,y1,navy,True)
        dot(x+1.08,y2,teal)
        label(x,14,'单列高值',7.75,gray,'center')
        label(x,y1-4.3,f'+{tail.pk:.1f}%',8.1,navy,'center',True)
        label(x,y2+4.8,f'+{tail.rt:.1f}%',8.1,teal,'center',True)
        label(x,54,tail.record_id,7.4,gray,'center')
        label(.6,62.2,'横轴为 RT 编号，按近室温增幅排序。每条线连接同一对样品的峰值增幅与近室温增幅。',8.0,gray)
        fig.savefig(Path(path),format='svg',facecolor='white',metadata={'Date':None})

if __name__ == '__main__':
    import argparse
    import pandas as pd
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv',nargs='?',default='review_rt_migration/data/bst_zt_peak_migration_db.csv')
    p.add_argument('svg',nargs='?',default='pairs.svg')
    args=p.parse_args()
    plot_pairs(pd.read_csv(args.csv),args.svg)
