#!/usr/bin/env python3
"""
Step 3A: Unified thermoelectric transport physics recalculation.
- Exact SPB (r=-1/2) reduced Fermi level eta & elastic Lorenz number L_SPB(S)
- Constant degenerate L0 = 2.45e-8 W*Ohm/K^2 comparison
- Inelastic scattering scaling sensitivity sweep f = L / L_SPB in [0.70, 1.00]
  (both single-sample admissibility and paired mod-vs-ctrl k_res reduction robustness)
- Snyder weighted mobility mu_W and dimensionless quality factor B
- SPB Hall factor r_H and DOS effective mass m_d* / m_e (Pisarenko dataset)
- STRICT Goldsmid-Sharp apparent bandgap Eg_GS = 2 * e * |S_max| * T(S_max)
  ONLY when T_Smax_K and S_max_uVK are explicitly known (NEVER T(zT_max))
Outputs:
  review_rt_migration/data/bst_physics_recalculated.csv
  review_rt_migration/data/lorenz_inelastic_sensitivity.csv
"""
import csv, math, sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import physics_lib as pl

RT_DIR = Path(__file__).resolve().parents[1]
RT_DATA = RT_DIR / 'data'
DB_CSV = RT_DATA / 'bst_zt_peak_migration_db.csv'
PHYS_CSV = RT_DATA / 'bst_physics_recalculated.csv'
LORENZ_CSV = RT_DATA / 'lorenz_inelastic_sensitivity.csv'

db_rows = list(csv.DictReader(open(DB_CSV, encoding='utf-8-sig')))
F_GRID = [0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00]

def fnum(val):
    s = str(val or '').strip()
    if not s or s.lower() in ('nan', 'none', 'na'):
        return None
    try:
        v = float(s)
        return v if math.isfinite(v) else None
    except:
        import re
        m = re.search(r'([+-]?\d+(?:\.\d+)?)\s*[eE]\s*([+-]?\d+)', s)
        if m:
            base, exp = float(m.group(1)), int(m.group(2))
            return base * (10.0 ** (exp - 19)) if exp >= 15 else base * (10.0 ** exp)
        return None

def fmt(v, nd=4):
    if v is None or not math.isfinite(v):
        return ''
    return f"{v:.{nd}f}"

phys_rows = []
lorenz_rows = []

for r in db_rows:
    trt = fnum(r.get('T_rt_K')) or 300.0
    S = fnum(r.get('S_300K_uVK'))
    sig = fnum(r.get('sigma_300K_Scm'))
    kap = fnum(r.get('kappa_300K_WmK'))
    pH = fnum(r.get('carrier_conc_300K'))
    z300 = fnum(r.get('zT_300K'))
    zmax = fnum(r.get('zT_max'))
    tmax = fnum(r.get('T_max_K'))
    t_smax = fnum(r.get('T_Smax_K'))
    s_max = fnum(r.get('S_max_uVK'))

    cS = fnum(r.get('ctrl_S_300K_uVK'))
    csig = fnum(r.get('ctrl_sigma_300K_Scm'))
    ckap = fnum(r.get('ctrl_kappa_300K_WmK'))
    cpH = fnum(r.get('ctrl_carrier_conc_300K'))
    cz300 = fnum(r.get('ctrl_zT_300K'))
    czmax = fnum(r.get('ctrl_zT_max'))
    ctmax = fnum(r.get('ctrl_T_max_K'))

    out = {
        'record_id': r['record_id'],
        'doi': r['doi'],
        'first_author': r['first_author'],
        'year': r['year'],
        'period_era': r['period_era'],
        'material_type': r['material_type'],
        'sample_label': r['sample_label'],
        'process_family': r.get('process_family', ''),
        'mechanism_family': r.get('mechanism_family', ''),
        'anisotropy_tier': r.get('anisotropy_tier', ''),
        'peak_topology': r.get('peak_topology', ''),
        'paired_shift_group': r.get('paired_shift_group', ''),
        'migration_quadrant': r.get('migration_quadrant', ''),
        'data_source_type': r.get('data_source_type', ''),
        'closure_status': r.get('closure_status', ''),
        'ctrl_closure_status': r.get('ctrl_closure_status', ''),
        'in_high_conf_core': r.get('in_high_conf_core', ''),
        'left_boundary_censored': r.get('left_boundary_censored', ''),
        'T_start_K': r.get('T_start_K', ''),
        'T_rt_K': fmt(trt, 1),
        'T_max_K': fmt(tmax, 1),
        'ctrl_T_max_K': fmt(ctmax, 1),
        'T_shift_from_300K': fmt(tmax - 300.0, 1) if tmax is not None else '',
        'zT_max': fmt(zmax, 4),
        'ctrl_zT_max': fmt(czmax, 4),
        'zT_300K': fmt(z300, 4),
        'ctrl_zT_300K': fmt(cz300, 4),
        'R_RT': fmt(z300 / zmax, 4) if (z300 is not None and zmax is not None and zmax > 0) else '',
        'delta_T_max_K': fmt(tmax - ctmax, 1) if (tmax is not None and ctmax is not None) else '',
        'RT_gain_pct': fmt((z300 / cz300 - 1.0) * 100.0, 2) if (z300 is not None and cz300 is not None and cz300 > 0) else '',
        'peak_gain_pct': fmt((zmax / czmax - 1.0) * 100.0, 2) if (zmax is not None and czmax is not None and czmax > 0) else '',
        'RT_minus_peak_pp': fmt(((z300 / cz300) - (zmax / czmax)) * 100.0, 2) if (z300 is not None and cz300 is not None and cz300 > 0 and zmax is not None and czmax is not None and czmax > 0) else '',
        'lnR_zT_RT': fmt(math.log(z300 / cz300), 4) if (z300 and cz300 and z300 > 0 and cz300 > 0) else '',
        'lnR_zT_max': fmt(math.log(zmax / czmax), 4) if (zmax and czmax and zmax > 0 and czmax > 0) else '',
        'S_300K_uVK': fmt(S, 2),
        'sigma_300K_Scm': fmt(sig, 2),
        'kappa_300K_WmK': fmt(kap, 4),
        'p_H_300K_1e19': fmt(pH, 3),
        'ctrl_p_H_300K_1e19': fmt(cpH, 3),
        'delta_ln_pH': fmt(math.log(pH / cpH), 4) if (pH and cpH and pH > 0 and cpH > 0) else '',
        'T_Smax_K': fmt(t_smax, 1),
        'S_max_uVK': fmt(s_max, 2),
        # STRICT Goldsmid-Sharp: ONLY from T_Smax_K & S_max_uVK
        'Eg_GS_eV': fmt(pl.goldsmid_sharp_eg_eV(s_max, t_smax), 4),
        'eta_SPB': '',
        'L_SPB_1e8': '',
        'kappa_e_L0_WmK': '',
        'kappa_res_L0_WmK': '',
        'kappa_e_SPB_WmK': '',
        'kappa_res_SPB_WmK': '',
        'kappa_res_f080_WmK': '',
        'kappa_res_f070_WmK': '',
        'L0_kres_underest_pct': '',
        'L0_negative_kres_flag': '',
        'SPB_admissible_all_f': '',
        'mu_W_300K_cm2Vs': '',
        'B_SPB_300K': '',
        'B_f080_300K': '',
        'r_H_SPB': '',
        'mstar_dos_me': '',
        'ctrl_mu_W_300K_cm2Vs': '',
        'ctrl_kappa_res_SPB_WmK': '',
        'delta_ln_muW': '',
        'delta_ln_kres_SPB': '',
        'paired_kres_drop_L0': '',
        'paired_kres_drop_SPB': '',
        'paired_kres_drop_f075': '',
        'paired_kres_drop_all_common_f': '',
        'paired_kres_drop_all_asym_f': '',
        'm_modified_doses': r.get('m_modified_doses', ''),
    }

    eta_m = L_m = kres_spb_m = muw_m = None
    if S is not None and abs(S) > 5.0:
        eta_m, L_m = pl.lorenz_spb(S)
        out['eta_SPB'] = fmt(eta_m, 4)
        out['L_SPB_1e8'] = fmt(L_m * 1e8, 4)
        if pH is not None and pH > 0:
            rH, mstar = pl.dos_effective_mass_spb(S, pH, trt)
            out['r_H_SPB'] = fmt(rH, 4)
            out['mstar_dos_me'] = fmt(mstar, 4)
        if sig is not None and sig > 0:
            muw_m = pl.weighted_mobility_cm2Vs(S, sig, trt)
            out['mu_W_300K_cm2Vs'] = fmt(muw_m, 2)
            sig_Sm = sig * 100.0
            ke_L0 = pl.L0_CONST * sig_Sm * trt
            ke_spb = L_m * sig_Sm * trt
            out['kappa_e_L0_WmK'] = fmt(ke_L0, 4)
            out['kappa_e_SPB_WmK'] = fmt(ke_spb, 4)
            if kap is not None and kap > 0:
                kres_L0 = kap - ke_L0
                kres_spb_m = kap - ke_spb
                kres_f080 = kap - 0.80 * ke_spb
                kres_f070 = kap - 0.70 * ke_spb
                out['kappa_res_L0_WmK'] = fmt(kres_L0, 4)
                out['kappa_res_SPB_WmK'] = fmt(kres_spb_m, 4)
                out['kappa_res_f080_WmK'] = fmt(kres_f080, 4)
                out['kappa_res_f070_WmK'] = fmt(kres_f070, 4)
                out['L0_negative_kres_flag'] = 'True' if kres_L0 <= 0 else 'False'
                if kres_spb_m > 0:
                    out['L0_kres_underest_pct'] = fmt(100.0 * (kres_spb_m - kres_L0) / kres_spb_m, 2)
                    B_spb = pl.quality_factor_B(muw_m, kres_spb_m, trt)
                    out['B_SPB_300K'] = fmt(B_spb, 4)
                if kres_f080 > 0:
                    B_080 = pl.quality_factor_B(muw_m, kres_f080, trt)
                    out['B_f080_300K'] = fmt(B_080, 4)
                admis_all = all((kap - f * ke_spb) > 0 for f in F_GRID)
                out['SPB_admissible_all_f'] = 'True' if admis_all else 'False'

                # Control side transport physics if paired
                has_ctrl_tr = (cS is not None and abs(cS) > 5.0 and csig is not None and csig > 0 and ckap is not None and ckap > 0)
                if has_ctrl_tr:
                    _, L_c = pl.lorenz_spb(cS)
                    muw_c = pl.weighted_mobility_cm2Vs(cS, csig, trt)
                    csig_Sm = csig * 100.0
                    cke_L0 = pl.L0_CONST * csig_Sm * trt
                    cke_spb = L_c * csig_Sm * trt
                    ckres_L0 = ckap - cke_L0
                    ckres_spb = ckap - cke_spb
                    out['ctrl_mu_W_300K_cm2Vs'] = fmt(muw_c, 2)
                    out['ctrl_kappa_res_SPB_WmK'] = fmt(ckres_spb, 4)
                    if muw_m > 0 and muw_c > 0:
                        out['delta_ln_muW'] = fmt(math.log(muw_m / muw_c), 4)
                    if kres_spb_m > 0 and ckres_spb > 0:
                        out['delta_ln_kres_SPB'] = fmt(math.log(kres_spb_m / ckres_spb), 4)
                    out['paired_kres_drop_L0'] = 'True' if (kres_L0 > 0 and ckres_L0 > 0 and kres_L0 < ckres_L0) else 'False'
                    out['paired_kres_drop_SPB'] = 'True' if (kres_spb_m > 0 and ckres_spb > 0 and kres_spb_m < ckres_spb) else 'False'
                    kres_m_75 = kap - 0.75 * ke_spb
                    kres_c_75 = ckap - 0.75 * cke_spb
                    out['paired_kres_drop_f075'] = 'True' if (kres_m_75 > 0 and kres_c_75 > 0 and kres_m_75 < kres_c_75) else 'False'
                    # Common f across [0.70, 1.00]
                    common_pass = all(((kap - f * ke_spb) > 0 and (ckap - f * cke_spb) > 0 and (kap - f * ke_spb) < (ckap - f * cke_spb)) for f in F_GRID)
                    out['paired_kres_drop_all_common_f'] = 'True' if common_pass else 'False'
                    # Asymmetric worst-case: f_mod=0.70 (highest kres_mod) vs f_ctrl=1.00 (lowest kres_ctrl)
                    asym_pass = all(((kap - fm * ke_spb) > 0 and (ckap - fc * cke_spb) > 0 and (kap - fm * ke_spb) < (ckap - fc * cke_spb)) for fm in F_GRID for fc in F_GRID)
                    out['paired_kres_drop_all_asym_f'] = 'True' if asym_pass else 'False'

                # Record granular sensitivity grid rows
                for f in F_GRID:
                    km_f = kap - f * ke_spb
                    kc_f = (ckap - f * cke_spb) if has_ctrl_tr else None
                    lorenz_rows.append({
                        'record_id': r['record_id'],
                        'doi': r['doi'],
                        'first_author': r['first_author'],
                        'year': r['year'],
                        'in_high_conf_core': r.get('in_high_conf_core', ''),
                        'anisotropy_tier': r.get('anisotropy_tier', ''),
                        'f_inelastic': f"{f:.2f}",
                        'L_eff_1e8': fmt(f * L_m * 1e8, 4),
                        'kappa_e_mod_WmK': fmt(f * ke_spb, 4),
                        'kappa_res_mod_WmK': fmt(km_f, 4),
                        'admissible_mod': 'True' if km_f > 0 else 'False',
                        'kappa_res_ctrl_WmK': fmt(kc_f, 4) if kc_f is not None else '',
                        'paired_kres_reduced': ('True' if (km_f > 0 and kc_f > 0 and km_f < kc_f) else 'False') if kc_f is not None else '',
                        'delta_kres_pct': fmt(100.0 * (km_f - kc_f) / kc_f, 2) if (kc_f is not None and kc_f > 0) else '',
                    })

    phys_rows.append(out)

with open(PHYS_CSV, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(phys_rows[0].keys()))
    w.writeheader()
    w.writerows(phys_rows)

with open(LORENZ_CSV, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(lorenz_rows[0].keys()))
    w.writeheader()
    w.writerows(lorenz_rows)

n_spb = sum(1 for x in phys_rows if x['kappa_res_SPB_WmK'])
n_l0_neg = sum(1 for x in phys_rows if x['L0_negative_kres_flag'] == 'True')
n_eg = sum(1 for x in phys_rows if x['Eg_GS_eV'])
n_pis = sum(1 for x in phys_rows if x['mstar_dos_me'])
n_pair_l = sum(1 for x in phys_rows if x['paired_kres_drop_SPB'] != '')
n_pair_spb = sum(1 for x in phys_rows if x['paired_kres_drop_SPB'] == 'True')
n_pair_allf = sum(1 for x in phys_rows if x['paired_kres_drop_all_common_f'] == 'True')
n_pair_asym = sum(1 for x in phys_rows if x['paired_kres_drop_all_asym_f'] == 'True')
print(f"Physics recalculation complete: {len(phys_rows)} rows -> {PHYS_CSV.name}")
print(f"  Full (S,sigma,kappa) SPB solved: {n_spb} | L0 negative k_res flags: {n_l0_neg}")
print(f"  Strict Goldsmid-Sharp Eg_GS (using T(S_max) only): {n_eg}")
print(f"  Pisarenko m_d* solved: {n_pis}")
print(f"  Paired Lorenz sensitivity (N={n_pair_l}): k_res drop at f=1.00={n_pair_spb}, robust all common f∈[0.70,1.00]={n_pair_allf}, robust full asymmetric f={n_pair_asym}")
