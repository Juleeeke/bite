#!/usr/bin/env python3
"""
Step 3B (Revised & Honest Sensitivity Edition):
- Curve window trapezoidal integration (deduplicated at data layer, zero extrapolation)
- Pillar A: Within-study paired RT vs peak relative gain differential stratified purely by ΔT_max
  (with explicit boundary-control exclusion and co-directional/near-300 K sensitivity checks)
  + Cross-study T_max vs zT_300K sensitivity (record-level, equal-weight DOI median,
    strictly co-directional, co-directional + closure pass, and 5,000-resample DOI cluster bootstrap)
- Pillar B: Within-study Δln(p_H) vs ΔT_max correlation (core & strict co-directional),
  same-sample Eg_GS vs S_300K / p_H comparison, and Lorenz inelastic stress-test breakdown
  (distinguishing full-pair denominator vs. loss of robustness among elastic-drop pairs)
Outputs:
  review_rt_migration/data/curve_window_integrals.csv
  review_rt_migration/data/interim/stage2_statistics_summary.json
"""
import csv, json, math
from pathlib import Path
from collections import Counter, defaultdict
import numpy as np
from scipy import stats

RT_DIR = Path(__file__).resolve().parents[1]
RT_DATA = RT_DIR / 'data'
PHYS_CSV = RT_DATA / 'bst_physics_recalculated.csv'
DB_CSV = RT_DATA / 'bst_zt_peak_migration_db.csv'
CURVES_CSV = RT_DATA / 'zt_temperature_curves.csv'
INT_CSV = RT_DATA / 'curve_window_integrals.csv'
STATS_JSON = RT_DATA / 'interim/stage2_statistics_summary.json'

phys = list(csv.DictReader(open(PHYS_CSV, encoding='utf-8-sig')))
db = list(csv.DictReader(open(DB_CSV, encoding='utf-8-sig')))
curves = list(csv.DictReader(open(CURVES_CSV, encoding='utf-8-sig')))

def fnum(val):
    s = str(val or '').strip()
    if not s or s.lower() in ('nan', 'none', 'na'):
        return None
    try:
        v = float(s)
        return v if math.isfinite(v) else None
    except Exception:
        return None

def trapz_window(pts, t_lo, t_hi, tol=3.5):
    ts = np.array([p[0] for p in pts], dtype=float)
    zs = np.array([p[1] for p in pts], dtype=float)
    if ts[0] > t_lo + tol or ts[-1] < t_hi - tol:
        return None
    a = max(t_lo, ts[0])
    b = min(t_hi, ts[-1])
    if b - a < (t_hi - t_lo) - 2 * tol:
        return None
    grid_t = np.array(sorted(set([a] + [t for t in ts if a < t < b] + [b])), dtype=float)
    grid_z = np.interp(grid_t, ts, zs)
    area = np.trapezoid(grid_z, grid_t) if hasattr(np, 'trapezoid') else np.trapz(grid_z, grid_t)
    return float(area / (b - a))

# 1. Curve window integrals (deduplicated cleanly at data layer)
grouped = defaultdict(list)
meta = {}
for r in curves:
    key = (r['doi'], r['sample_label'])
    tk, zt = fnum(r['T_K']), fnum(r['zT'])
    if tk is not None and zt is not None:
        grouped[key].append((tk, zt))
        meta[key] = r

int_rows = []
for key, pts in sorted(grouped.items()):
    pts = sorted(pts, key=lambda x: x[0])
    m = meta[key]
    tmax_pt = max(pts, key=lambda x: x[1])
    rt_candidates = [p for p in pts if 295.0 <= p[0] <= 305.0]
    zt_rt = rt_candidates[0][1] if rt_candidates else None
    t_rt = rt_candidates[0][0] if rt_candidates else None
    avg_250_320 = trapz_window(pts, 250.0, 320.0)
    avg_300_350 = trapz_window(pts, 300.0, 350.0)
    avg_300_400 = trapz_window(pts, 300.0, 400.0)
    avg_300_450 = trapz_window(pts, 300.0, 450.0)
    int_rows.append({
        'doi': key[0],
        'study': m['study'],
        'period_era': m['period_era'],
        'material_type': m['material_type'],
        'sample_role': m['sample_role'],
        'sample_label': key[1],
        'anisotropy_axis': m['anisotropy_axis'],
        'peak_topology': m.get('peak_topology', ''),
        'n_points': len(pts),
        'T_start_K': f"{pts[0][0]:.1f}",
        'T_end_K': f"{pts[-1][0]:.1f}",
        'T_max_K': f"{tmax_pt[0]:.1f}",
        'zT_max': f"{tmax_pt[1]:.4f}",
        'T_rt_K': f"{t_rt:.1f}" if t_rt else '',
        'zT_rt': f"{zt_rt:.4f}" if zt_rt is not None else '',
        'R_RT': f"{zt_rt / tmax_pt[1]:.4f}" if (zt_rt is not None and tmax_pt[1] > 0) else '',
        'left_boundary_censored': m['left_boundary_censored'],
        'zT_avg_250_320K': f"{avg_250_320:.4f}" if avg_250_320 is not None else '',
        'zT_avg_300_350K': f"{avg_300_350:.4f}" if avg_300_350 is not None else '',
        'zT_avg_300_400K': f"{avg_300_400:.4f}" if avg_300_400 is not None else '',
        'zT_avg_300_450K': f"{avg_300_450:.4f}" if avg_300_450 is not None else '',
        'window_ratio_300_350_over_max': f"{avg_300_350 / tmax_pt[1]:.4f}" if (avg_300_350 is not None and tmax_pt[1] > 0) else '',
        'source_category': m.get('source_category', ''),
        'source_method': m['source_method'],
    })

with open(INT_CSV, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(int_rows[0].keys()))
    w.writeheader()
    w.writerows(int_rows)

# Rank-inversion diagnostics on deduplicated modified curves covering 300-350 K and 300-450 K
mod_both = [r for r in int_rows if r['sample_role'] == 'mod' and r['zT_avg_300_350K'] and r['zT_avg_300_450K']]
def curve_rank_diag(rows_sub):
    xs = np.array([float(r['zT_max']) for r in rows_sub])
    ys = np.array([float(r['zT_avg_300_350K']) for r in rows_sub])
    rho, p = stats.spearmanr(xs, ys)
    prod = np.triu((xs[:, None] - xs) * (ys[:, None] - ys), 1)
    top5_x = set(np.argsort(-xs)[:5])
    top5_y = set(np.argsort(-ys)[:5])
    return {
        'n_curves': len(rows_sub),
        'n_dois': len({r['doi'] for r in rows_sub}),
        'spearman_rho': round(float(rho), 4),
        'p': float(f"{p:.3e}"),
        'inversions': int((prod < 0).sum()),
        'non_tied_pairs': int((prod != 0).sum()),
        'top5_overlap': len(top5_x & top5_y),
    }

mod_both_sorted_max = sorted(mod_both, key=lambda x: float(x['zT_max']), reverse=True)
mod_both_sorted_rt = sorted(mod_both, key=lambda x: float(x['zT_avg_300_350K']), reverse=True)
rank_max = {r['study'] + ' | ' + r['sample_label']: i + 1 for i, r in enumerate(mod_both_sorted_max)}
rank_rt = {r['study'] + ' | ' + r['sample_label']: i + 1 for i, r in enumerate(mod_both_sorted_rt)}
rank_shifts = [{'sample': k, 'rank_by_zTmax': rank_max[k], 'rank_by_300_350K': rank_rt[k], 'shift': rank_max[k] - rank_rt[k]} for k in rank_max]

# 2. Helper functions
def summarize_vec(vals):
    arr = np.array([v for v in vals if v is not None and math.isfinite(v)], dtype=float)
    if len(arr) == 0:
        return {'n': 0}
    return {
        'n': int(len(arr)),
        'mean': round(float(np.mean(arr)), 4),
        'sd': round(float(np.std(arr, ddof=1)), 4) if len(arr) > 1 else 0.0,
        'median': round(float(np.median(arr)), 4),
        'q25': round(float(np.percentile(arr, 25)), 4),
        'q75': round(float(np.percentile(arr, 75)), 4),
        'min': round(float(np.min(arr)), 4),
        'max': round(float(np.max(arr)), 4),
    }

def spearman_pair(rows, k1, k2):
    pairs = [(fnum(r.get(k1)), fnum(r.get(k2)), r['doi'].strip().lower()) for r in rows]
    pairs = [p for p in pairs if p[0] is not None and p[1] is not None]
    if len(pairs) < 5:
        return {'n': len(pairs), 'n_dois': len({p[2] for p in pairs})}
    xs = [p[0] for p in pairs]
    ys = [p[1] for p in pairs]
    rho, pval = stats.spearmanr(xs, ys)
    return {'n': len(pairs), 'n_dois': len({p[2] for p in pairs}), 'rho': round(float(rho), 4), 'p': float(f"{pval:.3e}")}

def doi_median_spearman(rows, k1, k2):
    by_d = defaultdict(list)
    for r in rows:
        v1, v2 = fnum(r.get(k1)), fnum(r.get(k2))
        if v1 is not None and v2 is not None:
            by_d[r['doi'].strip().lower()].append((v1, v2))
    xs = [float(np.median([p[0] for p in v])) for v in by_d.values()]
    ys = [float(np.median([p[1] for p in v])) for v in by_d.values()]
    rho, pval = stats.spearmanr(xs, ys)
    return {'n_dois': len(xs), 'rho': round(float(rho), 4), 'p': float(f"{pval:.3e}")}

def doi_cluster_bootstrap(rows, k1, k2, n_boot=5000, seed=1203):
    by_d = defaultdict(list)
    for r in rows:
        v1, v2 = fnum(r.get(k1)), fnum(r.get(k2))
        if v1 is not None and v2 is not None:
            by_d[r['doi'].strip().lower()].append([v1, v2])
    clusters = [np.array(v, dtype=float) for v in by_d.values()]
    rng = np.random.RandomState(seed)
    idx_mat = rng.randint(0, len(clusters), size=(n_boot, len(clusters)))
    rhos = []
    for ids in idx_mat:
        mat = np.vstack([clusters[i] for i in ids])
        rk = stats.rankdata(mat, axis=0)
        rhos.append(float(np.corrcoef(rk.T)[0, 1]))
    lo, hi = np.quantile(rhos, [0.025, 0.975])
    return {'n_boot': n_boot, 'ci95_lo': round(float(lo), 4), 'ci95_hi': round(float(hi), 4)}

def era_breakdown(rows_subset, mat_filter='p-BST 主表'):
    sub = [r for r in rows_subset if (mat_filter is None or r['material_type'] == mat_filter)]
    out = {}
    for era in ('1980-1999', '2000-2007', '2008-2017', '2018-2026'):
        er = [r for r in sub if r['period_era'] == era]
        tm_rows = [r for r in er if fnum(r['T_max_K']) is not None]
        out[era] = {
            'total_rows': len(er),
            'total_dois': len({r['doi'].strip().lower() for r in er}),
            'T_max_K': summarize_vec([fnum(r['T_max_K']) for r in er]),
            'T_max_dois': len({r['doi'].strip().lower() for r in tm_rows}),
            'zT_max': summarize_vec([fnum(r['zT_max']) for r in er]),
            'zT_300K': summarize_vec([fnum(r['zT_300K']) for r in er]),
            'R_RT': summarize_vec([fnum(r['R_RT']) for r in er]),
            'delta_T_max_K': summarize_vec([fnum(r['delta_T_max_K']) for r in er]),
            'p_H_1e19': summarize_vec([fnum(r['p_H_300K_1e19']) for r in er]),
            'mu_W': summarize_vec([fnum(r['mu_W_300K_cm2Vs']) for r in er]),
            'kappa_res_SPB': summarize_vec([fnum(r['kappa_res_SPB_WmK']) for r in er]),
            'left_boundary_censored_n': sum(1 for r in er if r['left_boundary_censored'] == 'True'),
        }
    return out

core = [r for r in phys if r['in_high_conf_core'] == 'True']
strict_axis = [r for r in core if r['anisotropy_tier'] == '严格同轴匹配']
pbst_all = [r for r in phys if r['material_type'] == 'p-BST 主表']
pbst_core = [r for r in core if r['material_type'] == 'p-BST 主表']
pbst_strict = [r for r in strict_axis if r['material_type'] == 'p-BST 主表']
pbst_strict_pass = [r for r in pbst_strict if r['closure_status'] == 'PASS_<=5%']

# 3. PILLAR A: Within-study paired RT vs Peak relative gain differential (pure ΔT_max grouping!)
paired_complete = [
    r for r in pbst_core
    if all(fnum(r.get(k)) is not None for k in ('T_max_K', 'zT_max', 'zT_300K', 'ctrl_T_max_K', 'ctrl_zT_max', 'ctrl_zT_300K'))
]
def summarize_paired_subset(sub):
    if not sub:
        return {'n_pairs': 0}
    rts = np.array([fnum(r['RT_gain_pct']) for r in sub], dtype=float)
    pks = np.array([fnum(r['peak_gain_pct']) for r in sub], dtype=float)
    diffs = np.array([fnum(r['RT_minus_peak_pp']) for r in sub], dtype=float)
    ctrl_at_rt = sum(1 for r in sub if abs(fnum(r['ctrl_zT_max']) - fnum(r['ctrl_zT_300K'])) < 1e-6)
    return {
        'n_pairs': len(sub),
        'n_dois': len({r['doi'].strip().lower() for r in sub}),
        'rt_up': int((rts > 0).sum()),
        'rt_flat': int((rts == 0).sum()),
        'rt_down': int((rts < 0).sum()),
        'peak_up_rt_down': int(((pks > 0) & (rts < 0)).sum()),
        'rt_gain_lt_peak_gain': int((rts < pks).sum()),
        'ctrl_peaked_at_rt_n': ctrl_at_rt,
        'median_rt_gain_pct': round(float(np.median(rts)), 2),
        'median_peak_gain_pct': round(float(np.median(pks)), 2),
        'median_diff_pp': round(float(np.median(diffs)), 2),
    }

right_pairs = [r for r in paired_complete if fnum(r['delta_T_max_K']) >= 10.0]
mid_pairs = [r for r in paired_complete if abs(fnum(r['delta_T_max_K'])) < 10.0]
left_pairs = [r for r in paired_complete if fnum(r['delta_T_max_K']) <= -10.0]

pillar_a_paired = {
    'all_complete_pairs': summarize_paired_subset(paired_complete),
    'right_shift_ge10K': summarize_paired_subset(right_pairs),
    'near_zero_lt10K': summarize_paired_subset(mid_pairs),
    'left_shift_le_neg10K': summarize_paired_subset(left_pairs),
    'right_shift_excl_ctrl_at_rt': summarize_paired_subset(
        [r for r in right_pairs if abs(fnum(r['ctrl_zT_max']) - fnum(r['ctrl_zT_300K'])) > 1e-6]
    ),
    'right_shift_excl_plateau': summarize_paired_subset(
        [r for r in right_pairs if r.get('peak_topology') != 'plateau']
    ),
    'right_shift_excl_ctrl_at_rt_and_plateau': summarize_paired_subset(
        [r for r in right_pairs if abs(fnum(r['ctrl_zT_max']) - fnum(r['ctrl_zT_300K'])) > 1e-6 and r.get('peak_topology') != 'plateau']
    ),
    'right_shift_strict_codir_near300K': summarize_paired_subset(
        [r for r in right_pairs if r['anisotropy_tier'] == '严格同轴匹配' and 295.0 <= fnum(r['T_rt_K']) <= 305.0]
    ),
    'right_shift_ge25K': summarize_paired_subset([r for r in paired_complete if fnum(r['delta_T_max_K']) >= 25.0]),
    'right_shift_ge50K': summarize_paired_subset([r for r in paired_complete if fnum(r['delta_T_max_K']) >= 50.0]),
}

# Paired RT vs Peak Wilcoxon across all complete p-BST core pairs
paired_ln = [(fnum(r['lnR_zT_RT']), fnum(r['lnR_zT_max'])) for r in pbst_core if fnum(r['lnR_zT_RT']) is not None and fnum(r['lnR_zT_max']) is not None]
arr_rt = np.array([x[0] for x in paired_ln])
arr_pk = np.array([x[1] for x in paired_ln])
_, w_p = stats.wilcoxon(arr_rt, arr_pk)
paired_gain_test = {
    'n_pairs': len(paired_ln),
    'geom_gain_RT_pct': round(float((math.exp(np.mean(arr_rt)) - 1.0) * 100.0), 2),
    'geom_gain_max_pct': round(float((math.exp(np.mean(arr_pk)) - 1.0) * 100.0), 2),
    'median_diff_lnR_RT_minus_max': round(float(np.median(arr_rt - arr_pk)), 4),
    'wilcoxon_p': float(f"{w_p:.3e}"),
}

# Honest sensitivity analysis for cross-study T_max vs zT_300K
cross_study_sensitivity = {
    'pbst_core_by_record': spearman_pair(pbst_core, 'T_max_K', 'zT_300K'),
    'pbst_core_by_doi_median': doi_median_spearman(pbst_core, 'T_max_K', 'zT_300K'),
    'pbst_core_doi_bootstrap_95ci': doi_cluster_bootstrap(pbst_core, 'T_max_K', 'zT_300K'),
    'pbst_strict_codir': spearman_pair(pbst_strict, 'T_max_K', 'zT_300K'),
    'pbst_strict_codir_closure_pass': spearman_pair(pbst_strict_pass, 'T_max_K', 'zT_300K'),
}

# 4. PILLAR B: Within-study Δln(p_H) vs ΔT_max + same-sample Eg_GS comparison + Lorenz breakdown
eg_same_sample = [r for r in pbst_core if fnum(r['Eg_GS_eV']) is not None and fnum(r['T_max_K']) is not None]
pillar_b_transport = {
    'paired_dlnpH_vs_dTmax_core': spearman_pair(pbst_core, 'delta_ln_pH', 'delta_T_max_K'),
    'paired_dlnpH_vs_dTmax_strict_codir': spearman_pair(pbst_strict, 'delta_ln_pH', 'delta_T_max_K'),
    'same_sample_Eg_vs_Tmax': spearman_pair(eg_same_sample, 'Eg_GS_eV', 'T_max_K'),
    'same_sample_S300_vs_Tmax': spearman_pair(eg_same_sample, 'S_300K_uVK', 'T_max_K'),
    'same_sample_pH_vs_Tmax': spearman_pair(eg_same_sample, 'p_H_300K_1e19', 'T_max_K'),
}

# Lorenz breakdown (core all pairs, elastic-drop loss of robustness, and strict co-dir + both-sides closure pass)
lor_pairs = [r for r in core if r['paired_kres_drop_SPB'] != '']
lor_base_drop = [r for r in lor_pairs if r['paired_kres_drop_SPB'] == 'True']
lor_common = [r for r in lor_pairs if r['paired_kres_drop_all_common_f'] == 'True']
lor_asym = [r for r in lor_pairs if r['paired_kres_drop_all_asym_f'] == 'True']
lor_lost_robust = [r for r in lor_base_drop if r['paired_kres_drop_all_asym_f'] != 'True']
lor_strict_closed = [
    r for r in lor_pairs
    if r['anisotropy_tier'] == '严格同轴匹配' and r['closure_status'] == 'PASS_<=5%' and r['ctrl_closure_status'] == 'PASS_<=5%'
]
lor_strict_closed_asym = [r for r in lor_strict_closed if r['paired_kres_drop_all_asym_f'] == 'True']

def group_summary(rows, col):
    out = {}
    for val in sorted({r[col] for r in rows if r.get(col)}):
        gr = [r for r in rows if r[col] == val]
        out[val] = {
            'n': len(gr),
            'n_dois': len({r['doi'].strip().lower() for r in gr}),
            'T_max_K': summarize_vec([fnum(r['T_max_K']) for r in gr]),
            'zT_max': summarize_vec([fnum(r['zT_max']) for r in gr]),
            'zT_300K': summarize_vec([fnum(r['zT_300K']) for r in gr]),
            'R_RT': summarize_vec([fnum(r['R_RT']) for r in gr]),
            'delta_T_max_K': summarize_vec([fnum(r['delta_T_max_K']) for r in gr]),
            'p_H_1e19': summarize_vec([fnum(r['p_H_300K_1e19']) for r in gr]),
            'mu_W': summarize_vec([fnum(r['mu_W_300K_cm2Vs']) for r in gr]),
            'kappa_res_SPB': summarize_vec([fnum(r['kappa_res_SPB_WmK']) for r in gr]),
        }
    return out

dose_rows = [(fnum(r['m_modified_doses']), fnum(r['lnR_zT_RT']), fnum(r['lnR_zT_max'])) for r in pbst_core if fnum(r['m_modified_doses']) is not None]
springer_abs = [r for r in db if '摘要' in (r.get('data_source_type') or '') and ('springer' in (r.get('publisher') or '').lower() or r.get('doi', '').lower().startswith(('10.1007/', '10.1038/', '10.1186/')))]
curve_prov = dict(Counter(r.get('source_category', '') for r in curves))

summary = {
    'dataset_counts': {
        'total_db_rows': len(db),
        'unique_db_dois': len({r['doi'].strip().lower() for r in db if r.get('doi')}),
        'pbst_rows': len(pbst_all),
        'nbts_rows': sum(1 for r in db if r['material_type'] == 'n-BTS 辅表'),
        'classic_bi2te3_rows': sum(1 for r in db if r['material_type'] == '经典 Bi2Te3 基线'),
        'high_conf_core_rows': len(core),
        'pbst_high_conf_core_rows': len(pbst_core),
        'strict_codirectional_core_rows': len(strict_axis),
        'pbst_strict_codirectional_core_rows': len(pbst_strict),
        'abstract_only_rows': sum(1 for r in db if '摘要' in (r.get('data_source_type') or '')),
        'springer_abstract_only_blocked_rows': len(springer_abs),
        'closure_pass_rows': sum(1 for r in db if r['closure_status'] == 'PASS_<=5%'),
        'closure_flagged_rows': sum(1 for r in db if r['closure_status'] == 'FLAG_>5%'),
        'peak_topology_all': dict(Counter(r['peak_topology'] for r in db)),
        'peak_topology_pbst': dict(Counter(r['peak_topology'] for r in db if r['material_type'] == 'p-BST 主表')),
        'left_boundary_censored_verified_true': sum(1 for r in db if r['left_boundary_censored'] == 'True'),
        'left_boundary_censored_verified_false': sum(1 for r in db if r['left_boundary_censored'] == 'False'),
        'curve_series_count': len(int_rows),
        'curve_points_count': len(curves),
        'curve_points_by_provenance': curve_prov,
    },
    'era_pbst_full_db': era_breakdown(phys, 'p-BST 主表'),
    'era_pbst_high_conf_core': era_breakdown(core, 'p-BST 主表'),
    'era_pbst_strict_axis': era_breakdown(strict_axis, 'p-BST 主表'),
    'pillar_a_paired_gains': pillar_a_paired,
    'paired_rt_vs_peak_gain_test': paired_gain_test,
    'cross_study_Tmax_vs_zT300_sensitivity': cross_study_sensitivity,
    'pillar_b_within_study_transport': pillar_b_transport,
    'by_process_pbst_core': group_summary(pbst_core, 'process_family'),
    'by_mechanism_pbst_core': group_summary(pbst_core, 'mechanism_family'),
    'by_anisotropy_pbst_all': group_summary(pbst_all, 'anisotropy_tier'),
    'by_paired_shift_group_pbst_core': group_summary(pbst_core, 'paired_shift_group'),
    'correlations_pbst_core': {
        'T_max_vs_pH': spearman_pair(pbst_core, 'T_max_K', 'p_H_300K_1e19'),
        'T_max_vs_S300': spearman_pair(pbst_core, 'T_max_K', 'S_300K_uVK'),
        'T_max_vs_R_RT': spearman_pair(pbst_core, 'T_max_K', 'R_RT'),
        'T_max_vs_zT_max': spearman_pair(pbst_core, 'T_max_K', 'zT_max'),
        'T_max_vs_zT_300K': spearman_pair(pbst_core, 'T_max_K', 'zT_300K'),
        'T_max_vs_muW': spearman_pair(pbst_core, 'T_max_K', 'mu_W_300K_cm2Vs'),
        'T_max_vs_kres_SPB': spearman_pair(pbst_core, 'T_max_K', 'kappa_res_SPB_WmK'),
        'zT_300K_vs_B_SPB': spearman_pair(pbst_core, 'zT_300K', 'B_SPB_300K'),
        'T_Smax_vs_T_max': spearman_pair(pbst_core, 'T_Smax_K', 'T_max_K'),
        'Eg_GS_vs_T_max': spearman_pair(pbst_core, 'Eg_GS_eV', 'T_max_K'),
    },
    'lorenz_physics_audit': {
        'n_full_transport_core': sum(1 for r in core if r['kappa_res_SPB_WmK']),
        'L_SPB_1e8_core': summarize_vec([fnum(r['L_SPB_1e8']) for r in core]),
        'L0_kres_underest_pct_core': summarize_vec([fnum(r['L0_kres_underest_pct']) for r in core]),
        'L0_negative_kres_n_core': sum(1 for r in core if r['L0_negative_kres_flag'] == 'True'),
        'SPB_negative_kres_n_core': sum(1 for r in core if fnum(r['kappa_res_SPB_WmK']) is not None and fnum(r['kappa_res_SPB_WmK']) <= 0),
        'mu_W_core': summarize_vec([fnum(r['mu_W_300K_cm2Vs']) for r in core]),
        'B_SPB_core': summarize_vec([fnum(r['B_SPB_300K']) for r in core]),
        'mstar_dos_core': summarize_vec([fnum(r['mstar_dos_me']) for r in core]),
        'Eg_GS_eV_strict_core': summarize_vec([fnum(r['Eg_GS_eV']) for r in core]),
        'paired_kres_n': len(lor_pairs),
        'paired_kres_drop_L0_n': sum(1 for r in lor_pairs if r['paired_kres_drop_L0'] == 'True'),
        'paired_kres_drop_SPB_f100_n': len(lor_base_drop),
        'paired_kres_drop_f075_n': sum(1 for r in lor_pairs if r['paired_kres_drop_f075'] == 'True'),
        'paired_kres_drop_all_common_f_n': len(lor_common),
        'paired_kres_drop_all_asym_f_n': len(lor_asym),
        'elastic_drop_lost_robustness_n': len(lor_lost_robust),
        'elastic_drop_lost_robustness_pct': round(100.0 * len(lor_lost_robust) / len(lor_base_drop), 1) if lor_base_drop else 0.0,
        'strict_codir_both_closed_n': len(lor_strict_closed),
        'strict_codir_both_closed_asym_n': len(lor_strict_closed_asym),
    },
    'dose_selection_bias': {
        'n_with_dose_count': len(dose_rows),
        'm_doses': summarize_vec([x[0] for x in dose_rows]),
        'spearman_m_vs_lnR_RT': spearman_pair(pbst_core, 'm_modified_doses', 'lnR_zT_RT'),
        'spearman_m_vs_lnR_max': spearman_pair(pbst_core, 'm_modified_doses', 'lnR_zT_max'),
    },
    'curve_ranking_diagnostics': {
        'all_mod_300_450K': curve_rank_diag(mod_both),
        'excl_Lee_2022': curve_rank_diag([r for r in mod_both if r['study'] != 'Chul-hee Lee 2022']),
        'strict_span_300_450K': curve_rank_diag([r for r in mod_both if float(r['T_start_K']) <= 300.0 and float(r['T_end_K']) >= 450.0]),
    },
    'curve_rank_shifts_top15': sorted(rank_shifts, key=lambda x: abs(x['shift']), reverse=True)[:15],
}

STATS_JSON.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding='utf-8')
print(f"Wrote {INT_CSV.name} ({len(int_rows)} curves) and {STATS_JSON.name}")
print("Pillar A paired gains:", json.dumps(pillar_a_paired, indent=2))
print("Cross-study sensitivity:", json.dumps(cross_study_sensitivity, indent=2))
print("Pillar B transport:", json.dumps(pillar_b_transport, indent=2))
print("Lorenz audit:", json.dumps(summary['lorenz_physics_audit'], indent=2))
