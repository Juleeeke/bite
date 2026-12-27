"""Read the frozen manuscript inputs and print independent checks.
Run 'python -B recheck.py' with numpy, pandas, scipy (>=1.15).
Only --csv writes a file, next to this script. No manuscript code is imported.
"""
from pathlib import Path
import argparse
import json
import re

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
TRACK = HERE.parent / 'gemini_track'
V = TRACK / '07_nc_reconstruction_v3'
DB = V / '03_reconstructed_database'
ZH = TRACK / '08_review_draft_zh'
EN = TRACK / '09_review_en_pub'
FIG = ZH / 'origin_data'


def load_figure(panel):
    return pd.read_csv(next(FIG.glob('Fig' + panel + '_*.csv')))


def ref_map(path, dois):
    refs = re.findall(r'^\[(\d+)\] (.+)$', path.read_text(encoding='utf-8'), re.M)
    assert len(refs) == 115
    return dois.apply(lambda d: ','.join(i for i, line in refs if d.lower() in line.lower()))


def gain(x):
    return 100 * np.expm1(np.mean(x))


def wins(a, n, k):
    print(f'{a} {int(k.sum())}/{int(n.sum())}')


def paired(t, subset, name):
    rt = t.loc[subset, 'log_rt'].to_numpy()
    peak = t.loc[subset, 'log_peak'].to_numpy()
    delta = peak - rt
    rho = stats.spearmanr(t.loc[subset, 'shift'], np.exp(peak) - np.exp(rt))
    print(f'{name} n={len(rt)}, RT {gain(rt):.3f}%, peak {gain(peak):.3f}%, '
          f'difference {gain(peak)-gain(rt):.3f} pp, ratio gain {gain(delta):.3f}%, '
          f'positive {sum(delta>0)}, Wilcoxon p={stats.wilcoxon(delta,method="exact").pvalue:.6f}, '
          f't p={stats.ttest_1samp(delta,0).pvalue:.6f}, rho={rho.statistic:.4f}, p={rho.pvalue:.6g}')
    if name == 'Tier 1 paired':
        ci = stats.bootstrap((delta,), np.mean, method='BCa', n_resamples=50000,
                             rng=np.random.default_rng(20261226)).confidence_interval
        print('Ratio gain BCa 95% in %', 100*np.expm1(ci))
        print('RT alone: Wilcoxon p, t p', stats.wilcoxon(rt, method='exact').pvalue,
              stats.ttest_1samp(rt, 0).pvalue)


def endpoints(t):
    x, y = t.T_RT_ctrl, t.T_RT_mod
    t['rt'] = x.between(295, 305) & y.between(295, 305) & ((y-x).abs() <= 5)
    assert t.rt.equals(t.rt_window_compliant)
    t['rt_pair'] = t.rt & (t.zT_RT_ctrl > 0) & (t.zT_RT_mod > 0)
    t['peak_pair'] = t.has_valid_peak_pair & (t.zT_max_ctrl > 0) & (t.zT_max_mod > 0)
    t['log_rt'] = np.log(t.zT_RT_mod / t.zT_RT_ctrl).where(t.rt_pair)
    t['log_peak'] = np.log(t.zT_max_mod / t.zT_max_ctrl).where(t.peak_pair)
    t['shift'] = (t.T_max_mod - t.T_max_ctrl).where(t.peak_pair)
    t['paired16'] = (t.tier == 1) & t.rt_pair & t.peak_pair
    t['left_edge'] = t.paired16 & (t.zT_max_ctrl == t.zT_RT_ctrl) & (t.T_max_ctrl == t.T_RT_ctrl)
    assert set(t.index[t.left_edge]) == {'P248','P250','P278'}
    print('Tiers', t.tier.value_counts().sort_index().to_dict())
    for key in ['rt', 'peak']:
        keep = t[key + '_pair'] & t.tier.eq(1)
        print('All, then Tier 1', key, t[key + '_pair'].sum(), keep.sum(), gain(t.loc[keep,'log_'+key]))
    paired(t, t.paired16, 'Tier 1 paired')
    paired(t, t.paired16 & (t.index != 'P245'), 'omit P245')
    paired(t, t.paired16 & ~t.left_edge, 'omit three left edges')
    for group, mask in [('All', t.peak_pair), ('Tier 1', t.tier == 1), ('Tier 1 paired', t.paired16)]:
        for kind, test in [('all peaks', t.peak_pair), ('positive gains', t.log_peak > 0)]:
            s = t.loc[mask & test, 'shift'].dropna()
            print(group, kind, 'n/up/down', len(s), (s > 5).sum(), (s < -5).sum())
    for key, base, limit in [('peak',t.zT_max_ctrl,1), ('rt',t.zT_RT_ctrl,1), ('rt',t.zT_RT_ctrl,.9)]:
        keep = t[key+'_pair'] & t.tier.eq(1) & (base >= limit) & t.rt_algebraic_checked_no_fail
        hits = keep & (t['log_'+key] > np.log(1.2))
        wins(f'{key} baseline>={limit}',keep,hits)
    t['same9'] = t.paired16 & (t.zT_RT_ctrl >= 1) & t.rt_algebraic_checked_no_fail
    for key in ['peak','rt']:
        print('Same 9', key, list(t.index[t.same9 & (t['log_'+key] > np.log(1.2))]))
    a = t.loc[(t.tier==3) & t.is_single_factor & t.rt_pair & (t.index!='P222'), 'log_rt']
    b = t.loc[t.paired16 & (t.index!='P245'), 'log_rt']
    test = stats.ttest_ind(a,b,equal_var=False)
    print('Trimmed Tier3 vs Tier1',len(a),len(b),gain(a),gain(b),test.pvalue,
          100*np.expm1(test.confidence_interval()))


def thermal(t):
    for side in ('ctrl','mod'):
        # All non-missing sigma values in this master are in S/cm.
        sig = t['sigma_'+side]
        assert sig.max() < 10000
        t['ke_'+side] = 1e-8*t['L_spb_'+side+'_1e8'] * sig * 100 * t['T_RT_'+side]
        t['kr_'+side] = t['kt_'+side]-t['ke_'+side]
    t['D1'] = t[['kr_ctrl','kr_mod','S_ctrl','S_mod']].notna().all(axis=1)
    t['D4'] = t.D1 & (t.kr_mod / t.kr_ctrl <= .85) & (t.kr_mod > 0)
    t['D7'] = t.D4 & t.paired16
    t['D8'] = t.D4 & t.tier.eq(3)
    rng = np.random.default_rng(20260301)
    t['mu_rule'] = pd.Series(index=t.index, dtype='string')
    for key in ['common','band','directed','drop70','drop100','pF']:
        t[key] = np.nan
    def draw(rho):
        return rng.multivariate_normal([0,0], [[1,rho],[rho,1]], size=5000)
    for pid, r in t[t.D1].iterrows():
        mu = 'mu_H' if pd.notna(r.mu_H_ctrl) and pd.notna(r.mu_H_mod) else 'mu_W'
        lower = r[mu+'_mod'] <= r[mu+'_ctrl']
        t.at[pid,'mu_rule'] = mu + (' fm>=fc' if lower else ' fm<=fc')
        fc, fm = np.meshgrid(np.arange(70,101,5)/100, np.arange(70,101,5)/100)
        band = np.abs(fc-fm) <= .15+1e-9
        kc, km = r.kt_ctrl-fc*r.ke_ctrl, r.kt_mod-fm*r.ke_mod
        ok = (kc>0) & (km>0) & (km/kc <= .85)
        for name, mask in [('common', fc==fm), ('band',band),
                           ('directed', band & ((fm>=fc) if lower else (fm<=fc)))]:
            t.at[pid,name] = int(np.all(ok[mask]))
        t.at[pid,'drop70'] = 100*(1-km[0,0]/kc[0,0])
        t.at[pid,'drop100'] = 100*(1-r.kr_mod/r.kr_ctrl)
        if pid == 'P001':
            print('P001 (1,.85)',kc[3,-1],km[3,-1],100*(1-km[3,-1]/kc[3,-1]))
        kt = np.array([r.kt_ctrl,r.kt_mod])*np.exp(.05*draw(.60))
        ke = np.array([r.ke_ctrl,r.ke_mod])*np.exp(.04*draw(.60))
        k = kt-ke*(.70+.30*stats.norm.cdf(draw(.70)))
        valid = k[(k>0).all(axis=1)]
        t.at[pid,'pF'] = (valid[:,1]/valid[:,0] <= .85).mean()
    t['joint'] = (t.common==1) & (t.directed==1) & (t.pF>=.80)
    for key in ['D1','D4','D7','D8']:
        d = t[t[key]]
        print(key, 'N/RT/common/band/directed/F/joint', len(d), d.rt.sum(), int(d.common.sum()),
              int(d.band.sum()),int(d.directed.sum()),(d.pF>=.8).sum(), d.joint.sum())
    print(t.loc[t.D7,['drop100','drop70','common','band','directed','pF','joint']].round(4).to_string())


def figures(t):
    t['fig1b'] = (t.tier != 4) & t.zT_avg_mod.notna()
    t['fig3b'] = (t.tier != 4) & t.S_mod.notna() & t.sigma_mod.notna() & t.T_max_mod.notna()
    t['fig5a'] = (t.tier != 4) & t[['zT_RT_mod','zT_max_mod','T_max_mod']].notna().all(axis=1)
    t['fig5bc'] = (t.tier <= 2) & t.mu_W_ctrl.notna() & t.mu_W_mod.notna() & (t.kr_ctrl>0) & (t.kr_mod>0)
    for panel, cols in [('1b',{'zT_avg':'zT_avg_mod'}), ('3b',{'S_RT_uVK':'S_mod','T_max_K':'T_max_mod'}),
                        ('5a',{'zT_RT_mod':'zT_RT_mod','zT_max_mod':'zT_max_mod'}),
                        ('5bc',{'muW_mod':'mu_W_mod','muW_ctrl':'mu_W_ctrl'})]:
        g = load_figure(panel)
        d = t[t['fig'+panel]]
        for f, m in cols.items():
            np.testing.assert_allclose(g[f],d[m],atol=.051 if panel=='5bc' else .00001)
        print(panel, len(g), 'outside RT:', list(d.index[~d.rt]))
    print('1b nominal matches', (load_figure('1b').zT_avg_window_K == '300-500').sum())
    assert t.fig3b.equals(t.fig5a)
    t['screen41'] = t.fig3b & t.rt & ~t.index.isin(['P204','P251'])
    for s in [t.fig3b, t.screen41, t.screen41 & t.peak_pair]:
        print('Fig 3b n, rho, p', s.sum(),*stats.spearmanr(t.loc[s,'S_mod'], t.loc[s,'T_max_mod']))
    t['ratio'] = (t.mu_W_mod/t.kr_mod).where(t.fig5bc)
    t['Q1'] = t.fig5bc & (t.mu_W_mod>t.mu_W_ctrl) & (t.kr_mod<t.kr_ctrl)
    for s in [t.fig5bc, t.fig5bc & t.rt, t.fig5bc & t.paired16]:
        print('Fig 5bc n/Q1/>900/both', s.sum(), (s & t.Q1).sum(), (s & (t.ratio>900)).sum(),
              list(t.index[s & (t.ratio>900) & t.Q1]))
    print('Fig 5bc control medians', t[t.fig5bc].groupby('mod_elec_dir').mu_W_ctrl.agg(['size','median']))
    for z in [.7,1.2]:
        def eta(zbar):
            root = np.sqrt(1+zbar)
            return 40*(root-1)/(root+.6)
        print('Fig 6d label/plotted/constant ZTbar at 500/300 K',z,eta(z*400/300),eta(z))


def audit(t):
    src = pd.read_csv(DB/'v3_cell_level_provenance.csv')
    bad = src[src.verification_status=='unresolved_conflict']
    print('Cells',src.verification_status.value_counts().to_dict(), 'papers with conflicts', bad.paper_id.nunique())
    t['conflicts'] = t.paper_id.map(bad.groupby('paper_id').size()).fillna(0).astype(int)
    zmask = ~t.paper_id.isin(bad[bad.property.isin(['zT_RT','zT_max'])].paper_id)
    k_mask = ~t.paper_id.isin(bad[bad.property.isin(['S_RT_uV_K','sigma_RT_S_cm','kappa_tot_RT_W_mK'])].paper_id)
    print('Conflicted fields: zT in 16, thermal inputs in D7',
          list(t.index[~zmask & t.paired16]),list(t.index[~k_mask & t.D7]))
    paired(t, t.paired16 & zmask, 'omit flagged peak / RT zT')
    print('D7 without flagged inputs, N and joint', (t.D7 & k_mask).sum(), (t.D7 & k_mask & t.joint).sum())
    print('At least one direction unspecified',
          (t.mod_elec_dir.eq('unspecified') | t.mod_therm_dir.eq('unspecified')).sum())
    print('Missing DOI (ZH/EN)',list(t.index[t.ref_zh=='']),list(t.index[t.ref_en=='']))
    d = t.loc['P007']
    z = [d['S_'+j]**2*d['sigma_'+j]*1e-10*d['T_RT_'+j]/d['kt_'+j] for j in ['ctrl','mod']]
    print('P007 components', z, 'gain (%)',100*(z[1]/z[0]-1))
    qin = V/'02_primary_source_verification/digitization_v3/priority_digitized_raw.json'
    raw = json.loads(qin.read_text(encoding='utf-8'))['Qin_2022_P245']['Qin_Fig4f_zT']['delta=-0.03 (blue)']
    x,y = np.array([(p['x'],p['y']) for p in raw]).T
    print('P245 digital curve: mean, peak, temperature in K',
          (np.diff(x)*(y[1:]+y[:-1])/2).sum()/(x[-1]-x[0]),y.max(),x[y.argmax()]+273.15)


def save(t):
    data = pd.DataFrame({
        '编号':t.index, '第一作者':t.first_author, '年':t.pub_year, 'DOI':t.doi,
        '中文文献号':t.ref_zh, '英文文献号':t.ref_en, '层级':t.tier,
        '对照温度_K':t.T_RT_ctrl,'改性温度_K':t.T_RT_mod,'温窗合规':t.rt.astype(int),
        'zT室温或近室温_对照':t.zT_RT_ctrl,'zT室温或近室温_改性':t.zT_RT_mod,
        'zT峰值_对照_原库':t.zT_max_ctrl, 'zT峰值_改性_原库':t.zT_max_mod,
        '室温配对增幅_pct':100*np.expm1(t.log_rt),'原库有效峰值配对增幅_pct':100*np.expm1(t.log_peak),
        '峰温差_K':t['shift'], '同批16':t.paired16.astype(int), '同基线9':t.same9.astype(int),
        '双终点增幅差_pp':100*(np.exp(t.log_peak)-np.exp(t.log_rt)).where(t.paired16),
        '双终点比值增幅_pct':100*np.expm1(t.log_peak-t.log_rt).where(t.paired16),
        '16篇中对照峰在左端':t.left_edge.astype(int),
        '图1b温窗_K':t.zT_avg_range.where(t.fig1b),'图3b和5a原图':t.fig3b.astype(int),
        '图3b和5a筛查41':t.screen41.astype(int),'图5bc原图':t.fig5bc.astype(int),
        '图5bc第一象限':t.Q1.where(t.fig5bc).astype('Int64'),'图5bc改性muW比kres':t.ratio,
        'D1':t.D1.astype(int),'D4':t.D4.astype(int),'D7':t.D7.astype(int),
        'SPB降幅_pct':t.drop100,'共同f0.70降幅_pct':t.drop70,
        '共同缩放全通过':t.common.astype('Int64'),'全带全通过':t.band.astype('Int64'),
        '方向假设':t.mu_rule,'加方向约束全通过':t.directed.astype('Int64'),'情景F达标概率':t.pF,
        '联合通过':t.joint.where(t.D1).astype('Int64'),'未消解冲突格数':t.conflicts})
    data.to_csv(HERE/'复算明细.csv', index=False, float_format='%.6f', encoding='utf-8-sig')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--csv', action='store_true', help='Export only the separate review table')
    args = p.parse_args()
    table = pd.read_csv(DB/'v3_primary_master_53.csv').set_index('paper_code')
    assert table.index.is_unique and len(table)==53
    table['tier'] = table.rigor_tier.str[4].astype(int)
    table['ref_zh'] = ref_map(ZH/'P型BiSbTe热电材料研究进展综述_期刊排版版.md', table.doi)
    table['ref_en'] = ref_map(EN/'p_type_BiSbTe_Thermoelectric_Review_EN.md', table.doi)
    endpoints(table)
    thermal(table)
    figures(table)
    audit(table)
    if args.csv:
        save(table)
