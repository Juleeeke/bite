#!/usr/bin/env python3
"""
Step 3B: Curve window trapezoidal integration + comprehensive migration statistics,
dual-track robustness (Full DB vs High-Conf Core vs Strict Co-directional, incl. Springer sensitivity),
Spearman/Wilcoxon hypothesis tests, and dose-selection bias analysis.
Outputs:
  review_rt_migration/data/curve_window_integrals.csv
  review_rt_migration/data/interim/stage2_statistics_summary.json
"""
import csv, json, math
from pathlib import Path
from collections import Counter, defaultdict
import numpy as np
from scipy import stats

ROOT = Path('/Users/juleyau/code/综述')
RT_DATA = ROOT / 'review_rt_migration/data'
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
    except:
        return None

def trapz_window(pts, t_lo, t_hi, tol=3.5):
    """
    Strictly compute trapezoidal average zT over [t_lo, t_hi] ONLY if measured curve spans
    [t_lo - tol .. t_lo + tol] to [t_hi - tol .. t_hi + tol] — ZERO extrapolation outside measured bounds!
    """
    ts = np.array([p[0] for p in pts], dtype=float)
    zs = np.array([p[1] for p in pts], dtype=float)
    if ts[0] > t_lo + tol or ts[-1] < t_hi - tol:
        return None
    a = max(t_lo, ts[0])
    b = min(t_hi, ts[-1])
    if b - a < (t_hi - t_lo) - 2 * tol:
        return None
    # Build interior grid including exact endpoints via linear interpolation INSIDE measured bounds
    grid_t = [a] + [t for t in ts if a < t < b] + [b]
    grid_t = np.array(sorted(set(grid_t)), dtype=float)
    grid_z = np.interp(grid_t, ts, zs)
    area = np.trapezoid(grid_z, grid_t) if hasattr(np, 'trapezoid') else np.trapz(grid_z, grid_t)
    return float(area / (b - a))

# 1. Curve window integrals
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
    # RT value (within 295-305 K)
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
        'source_method': m['source_method']
    })

with open(INT_CSV, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(int_rows[0].keys()))
    w.writeheader()
    w.writerows(int_rows)

# Check rank inversions among mod curves covering both 300-350 K and 300-450 K
mod_both = [r for r in int_rows if r['sample_role'] == 'mod' and r['zT_avg_300_350K'] and r['zT_avg_300_450K']]
mod_both_sorted_max = sorted(mod_both, key=lambda x: float(x['zT_max']), reverse=True)
mod_both_sorted_rt = sorted(mod_both, key=lambda x: float(x['zT_avg_300_350K']), reverse=True)
rank_max = {r['study'] + ' | ' + r['sample_label']: i+1 for i, r in enumerate(mod_both_sorted_max)}
rank_rt = {r['study'] + ' | ' + r['sample_label']: i+1 for i, r in enumerate(mod_both_sorted_rt)}
rank_shifts = []
for k in rank_max:
    rank_shifts.append({'sample': k, 'rank_by_zTmax': rank_max[k], 'rank_by_300_350K': rank_rt[k], 'shift': rank_max[k] - rank_rt[k]})

# 2. Comprehensive statistical summaries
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

def era_breakdown(rows_subset, mat_filter='p-BST 主表'):
    sub = [r for r in rows_subset if (mat_filter is None or r['material_type'] == mat_filter)]
    out = {}
    for era in ('1980-1999', '2000-2007', '2008-2017', '2018-2026'):
        er = [r for r in sub if r['period_era'] == era]
        out[era] = {
            'total_rows': len(er),
            'T_max_K': summarize_vec([fnum(r['T_max_K']) for r in er]),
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

# Spearman correlations on p-BST core
def spearman_pair(rows, k1, k2):
    xs, ys = [], []
    for r in rows:
        v1, v2 = fnum(r.get(k1)), fnum(r.get(k2))
        if v1 is not None and v2 is not None:
            xs.append(v1); ys.append(v2)
    if len(xs) < 5:
        return {'n': len(xs)}
    rho, pval = stats.spearmanr(xs, ys)
    return {'n': len(xs), 'rho': round(float(rho), 4), 'p': float(f"{pval:.3e}")}

# Paired RT vs Peak log-gain Wilcoxon test
paired_rt_pk = [(fnum(r['lnR_zT_RT']), fnum(r['lnR_zT_max'])) for r in pbst_core if fnum(r['lnR_zT_RT']) is not None and fnum(r['lnR_zT_max']) is not None]
if len(paired_rt_pk) >= 5:
    arr_rt = np.array([x[0] for x in paired_rt_pk])
    arr_pk = np.array([x[1] for x in paired_rt_pk])
    w_stat, w_p = stats.wilcoxon(arr_rt, arr_pk)
    paired_gain_test = {
        'n_pairs': len(paired_rt_pk),
        'geom_gain_RT_pct': round(float((math.exp(np.mean(arr_rt)) - 1.0) * 100.0), 2),
        'geom_gain_max_pct': round(float((math.exp(np.mean(arr_pk)) - 1.0) * 100.0), 2),
        'median_diff_lnR_RT_minus_max': round(float(np.median(arr_rt - arr_pk)), 4),
        'wilcoxon_p': float(f"{w_p:.3e}")
    }
else:
    paired_gain_test = {'n_pairs': len(paired_rt_pk)}

# Strategy / process / anisotropy / quadrant breakdowns on p-BST core
def group_summary(rows, col):
    out = {}
    for val in sorted({r[col] for r in rows if r.get(col)}):
        gr = [r for r in rows if r[col] == val]
        out[val] = {
            'n': len(gr),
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

# Dose selection bias check (m_modified_doses vs lnR_zT_max & lnR_zT_RT)
dose_rows = [(fnum(r['m_modified_doses']), fnum(r['lnR_zT_RT']), fnum(r['lnR_zT_max'])) for r in pbst_core if fnum(r['m_modified_doses']) is not None]
dose_summary = {
    'n_with_dose_count': len(dose_rows),
    'm_doses': summarize_vec([x[0] for x in dose_rows]),
    'spearman_m_vs_lnR_RT': spearman_pair(pbst_core, 'm_modified_doses', 'lnR_zT_RT'),
    'spearman_m_vs_lnR_max': spearman_pair(pbst_core, 'm_modified_doses', 'lnR_zT_max'),
    # Expected null winner's curse under sigma_meas = 0.08 (8% combined zT noise) for median m doses
    'null_winner_curse_note': 'For m=4 doses sharing a common control under 8% single-point zT noise, order-statistic bias inflates apparent peak gain by ~+8–10% even under zero true effect.'
}

# Springer outage sensitivity check: how many abstract-only Springer rows exist?
springer_abs = [r for r in db if '摘要' in (r.get('data_source_type') or '') and ('springer' in (r.get('publisher') or '').lower() or r.get('doi','').lower().startswith(('10.1007/','10.1038/','10.1186/')))]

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
        'abstract_only_rows': sum(1 for r in db if '摘要' in (r.get('data_source_type') or '')),
        'springer_abstract_only_blocked_rows': len(springer_abs),
        'closure_pass_rows': sum(1 for r in db if r['closure_status'] == 'PASS_<=5%'),
        'closure_flagged_rows': sum(1 for r in db if r['closure_status'] == 'FLAG_>5%'),
        'left_boundary_censored_true': sum(1 for r in db if r['left_boundary_censored'] == 'True'),
        'left_boundary_censored_false': sum(1 for r in db if r['left_boundary_censored'] == 'False'),
        'curve_series_count': len(int_rows),
        'curve_points_count': len(curves),
    },
    'era_pbst_full_db': era_breakdown(phys, 'p-BST 主表'),
    'era_pbst_high_conf_core': era_breakdown(core, 'p-BST 主表'),
    'era_pbst_strict_axis': era_breakdown(strict_axis, 'p-BST 主表'),
    'by_process_pbst_core': group_summary(pbst_core, 'process_family'),
    'by_mechanism_pbst_core': group_summary(pbst_core, 'mechanism_family'),
    'by_anisotropy_pbst_all': group_summary(pbst_all, 'anisotropy_tier'),
    'by_quadrant_pbst_all': group_summary(pbst_all, 'migration_quadrant'),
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
        'mu_W_core': summarize_vec([fnum(r['mu_W_300K_cm2Vs']) for r in core]),
        'B_SPB_core': summarize_vec([fnum(r['B_SPB_300K']) for r in core]),
        'mstar_dos_core': summarize_vec([fnum(r['mstar_dos_me']) for r in core]),
        'Eg_GS_eV_strict_core': summarize_vec([fnum(r['Eg_GS_eV']) for r in core]),
        'paired_kres_n': sum(1 for r in core if r['paired_kres_drop_SPB'] != ''),
        'paired_kres_drop_L0_n': sum(1 for r in core if r['paired_kres_drop_L0'] == 'True'),
        'paired_kres_drop_SPB_f100_n': sum(1 for r in core if r['paired_kres_drop_SPB'] == 'True'),
        'paired_kres_drop_f075_n': sum(1 for r in core if r['paired_kres_drop_f075'] == 'True'),
        'paired_kres_drop_all_common_f_n': sum(1 for r in core if r['paired_kres_drop_all_common_f'] == 'True'),
        'paired_kres_drop_all_asym_f_n': sum(1 for r in core if r['paired_kres_drop_all_asym_f'] == 'True'),
    },
    'paired_rt_vs_peak_gain_test': paired_gain_test,
    'dose_selection_bias': dose_summary,
    'curve_rank_shifts_top15': sorted(rank_shifts, key=lambda x: abs(x['shift']), reverse=True)[:15],
}

STATS_JSON.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding='utf-8')
print(f"Wrote {INT_CSV.name} ({len(int_rows)} curves) and {STATS_JSON.name}")
print("Dataset counts:", summary['dataset_counts'])
print("Correlations (p-BST core):", summary['correlations_pbst_core'])
print("Lorenz audit:", summary['lorenz_physics_audit'])
print("Paired RT vs peak test:", summary['paired_rt_vs_peak_gain_test'])
