#!/usr/bin/env python3
"""
Step 2 execution (Audited & Idempotent Revision):
1. Fix review-article classification in literature_pool_verified.csv (Drabkin 2013, Darwiche 2024).
2. Backfill RT & control transport parameters strictly by (doi, carrier_type, axis, sample_id)
   — NEVER blindly by DOI alone — and apply primary-PDF-verified corrections for all audited
   records (Kumari 2025, Bai 2022, Tanvir 2024, Song 2024, Shen 2010, Nozariasbmarz 2020,
   Navrátil 1996, Bano 2021, Qin 2022, Zhou 2025, Deng 2018 EES, Bhatt 2025, Jin 2024, Li 2024,
   Zhao 2025, Qiu 2019, Tan 2024, Suh 2015, Xu 2017, Kim 2017, Zhang 2015).
3. Standardize process_family (strict word-boundary regex; no 'he' substring bug, 3D extrusion
   printing routed to Additive), mechanism_family, anisotropy_tier (Shen 2010 moved out of strict
   co-directional), explicit peak_topology (interior / left_boundary / right_boundary / plateau /
   single_point_RT / unknown_start; NEVER guessing left_boundary_censored when T_start_K is missing),
   and pure ΔT_max paired_shift_group (zero circular gain mixing).
4. Perform strict ±5% algebraic closure check on BOTH modified and control sides.
5. Build deduplicated zt_temperature_curves.csv (merging Zhou 2025 BST-1 at the data layer,
   preserving original Navrátil 1996 Z(T) alongside Z*T, and tagging extraction provenance).
"""
import csv, json, math, re, sys
from pathlib import Path
from collections import Counter, defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import physics_lib as pl

RT_DIR = Path(__file__).resolve().parents[1]
ROOT = RT_DIR.parent
RT_DATA = RT_DIR / 'data'
POOL_CSV = RT_DATA / 'literature_pool_verified.csv'
DB_CSV = RT_DATA / 'bst_zt_peak_migration_db.csv'
CURVES_CSV = RT_DATA / 'zt_temperature_curves.csv'
CLOSURE_CSV = RT_DATA / 'interim/closure_flagged.csv'

pool_rows = list(csv.DictReader(open(POOL_CSV, encoding='utf-8-sig')))
pool_cols = list(pool_rows[0].keys())
db_rows = list(csv.DictReader(open(DB_CSV, encoding='utf-8-sig')))
db_cols = list(db_rows[0].keys())

# 1. Fix two review articles misclassified as primary studies in literature_pool_verified.csv
REVIEW_DOIS_FIX = {
    '10.4236/ampc.2013.32018',       # Igor A. Drabkin 2013 (Review)
    '10.1016/j.rineng.2024.103354',  # Mohamad Darwiche 2024 (comprehensive recent review)
}
pool_fixed = 0
for r in pool_rows:
    if r.get('doi', '').strip().lower() in REVIEW_DOIS_FIX and r.get('material_type') != '综述与物理方法参考':
        r['material_type'] = '综述与物理方法参考'
        pool_fixed += 1

with open(POOL_CSV, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=pool_cols)
    w.writeheader()
    w.writerows(pool_rows)
print(f"Pool verified: {len(pool_rows)} DOIs ({pool_fixed} review classifications corrected)")

# 2. Ensure schema columns exist
NEW_COLS = [
    'ctrl_S_300K_uVK', 'ctrl_sigma_300K_Scm', 'ctrl_kappa_300K_WmK',
    'ctrl_carrier_conc_300K', 'ctrl_mu_H_300K',
    'm_modified_doses', 'lorenz_model_reported', 'lorenz_val_rep_1e8',
    'zT_avg_reported', 'zT_avg_range',
    'process_family', 'mechanism_family', 'anisotropy_tier',
    'peak_topology', 'paired_shift_group', 'migration_quadrant',
    'PF_300K_calc_uWcmK2', 'zT_300K_calc', 'closure_err_pct', 'closure_status',
    'ctrl_zT_300K_calc', 'ctrl_closure_err_pct', 'ctrl_closure_status',
    'in_high_conf_core'
]
for c in NEW_COLS:
    if c not in db_cols:
        db_cols.append(c)
for r in db_rows:
    for c in NEW_COLS:
        r.setdefault(c, '')

def fnum(val):
    s = str(val or '').strip()
    if not s or s.lower() in ('nan', 'none', 'na'):
        return None
    try:
        v = float(s)
        return v if math.isfinite(v) else None
    except Exception:
        return None

def parse_pH_1e19(val):
    s = str(val or '').strip()
    if not s or s.lower() in ('nan', 'none', 'na'):
        return None
    m = re.search(r'([+-]?\d+(?:\.\d+)?)\s*(?:[eE]\s*([+-]?\d+)|[×xX\*]\s*10\s*\^?\s*([+-]?\d+))', s)
    if m:
        base = float(m.group(1))
        exp = int(m.group(2) or m.group(3))
        if exp >= 20:
            return base * (10.0 ** (exp - 25))
        return base * (10.0 ** (exp - 19))
    m2 = re.search(r'([+-]?\d+(?:\.\d+)?)', s)
    if m2:
        v = float(m2.group(1))
        if v > 1e15:
            return v / 1e19
        return v
    return None

def infer_carrier_type(material_type: str, S_val) -> str:
    mt = (material_type or '').lower()
    if 'n-bts' in mt or 'n-type' in mt:
        return 'n'
    if 'p-bst' in mt or 'p-type' in mt:
        return 'p'
    sv = fnum(S_val)
    if sv is not None:
        return 'n' if sv < 0 else 'p'
    return 'unknown'

def infer_axis_key(label: str, axis_txt: str = '') -> str:
    s = f"{label or ''} {axis_txt or ''}".lower()
    if 'a-axis' in s or 'a轴' in s:
        return 'a-axis'
    if 'c-axis' in s or 'c轴' in s:
        return 'c-axis'
    if '⊥' in s or 'perp' in s or 'in-plane' in s:
        return 'perp'
    if '∥' in s or '||' in s or 'parallel' in s or 'out-of-plane' in s:
        return 'par'
    return 'any'

def norm_sample_id(s: str) -> str:
    return re.sub(r'[^a-z0-9]+', '', (s or '').lower())

# 3. Safe multi-key backfill from v4_bulk_paired_80.csv (strictly keyed on doi + carrier + axis + sample_id)
v4_path = ROOT / 'review_v4_en/data/v4_bulk_paired_80.csv'
db_doi_counts = Counter(r['doi'].strip().lower() for r in db_rows if r.get('doi'))
if v4_path.exists():
    v4_rows = list(csv.DictReader(open(v4_path, encoding='utf-8-sig')))
    v4_by_doi = defaultdict(list)
    for vr in v4_rows:
        d = vr['doi'].strip().lower()
        v4_by_doi[d].append(vr)

    bf_v4 = 0
    for r in db_rows:
        d = r['doi'].strip().lower()
        if d not in v4_by_doi:
            continue
        # Skip Kumari 2025 from v4 backfill entirely (audited verbatim from primary PDF Tables 1 & 2 below)
        if d == '10.1080/27660400.2025.2586299':
            continue
        cands = v4_by_doi[d]
        r_ctype = infer_carrier_type(r.get('material_type', ''), r.get('S_300K_uVK'))
        r_axis = infer_axis_key(r.get('sample_label', ''), r.get('anisotropy_axis_status', ''))
        r_sid = norm_sample_id(r.get('sample_label', ''))

        matched_vr = None
        if db_doi_counts[d] == 1:
            # Single-record DOI: pick primary pair matching carrier type
            for vr in cands:
                v_ctype = infer_carrier_type(vr.get('material_class', ''), vr.get('S_mod'))
                if v_ctype in (r_ctype, 'unknown') or r_ctype == 'unknown':
                    if matched_vr is None or str(vr.get('is_primary_pair', '')).lower() == 'true':
                        matched_vr = vr
        else:
            # Multi-record DOI: require STRICT match on (carrier_type, axis, sample_id overlap)
            for vr in cands:
                v_ctype = infer_carrier_type(vr.get('material_class', ''), vr.get('S_mod'))
                v_axis = infer_axis_key(vr.get('mod_label', ''), vr.get('mod_elec_dir', ''))
                v_sid = norm_sample_id(vr.get('mod_label', ''))
                if v_ctype == r_ctype and (v_axis == r_axis or v_axis == 'any') and (v_sid == r_sid or (v_sid and v_sid in r_sid) or (r_sid and r_sid in v_sid)):
                    matched_vr = vr
                    break

        if matched_vr is None:
            continue
        mapping = [
            ('S_300K_uVK', 'S_mod'),
            ('sigma_300K_Scm', 'sigma_mod'),
            ('kappa_300K_WmK', 'kt_mod'),
            ('carrier_conc_300K', 'p_H_mod'),
            ('mu_H_300K', 'mu_H_mod'),
            ('zT_300K', 'zT_RT_mod'),
            ('T_rt_K', 'T_RT_mod'),
            ('ctrl_S_300K_uVK', 'S_ctrl'),
            ('ctrl_sigma_300K_Scm', 'sigma_ctrl'),
            ('ctrl_kappa_300K_WmK', 'kt_ctrl'),
            ('ctrl_carrier_conc_300K', 'p_H_ctrl'),
            ('ctrl_mu_H_300K', 'mu_H_ctrl'),
            ('ctrl_zT_300K', 'zT_RT_ctrl'),
            ('ctrl_zT_max', 'zT_max_ctrl'),
            ('ctrl_T_max_K', 'T_max_ctrl'),
            ('m_modified_doses', 'm_modified_doses'),
            ('lorenz_model_reported', 'lorenz_model'),
            ('lorenz_val_rep_1e8', 'lorenz_val_mod_1e8'),
            ('zT_avg_reported', 'zT_avg_mod'),
            ('zT_avg_range', 'zT_avg_range'),
        ]
        for dst, src in mapping:
            if not str(r.get(dst, '')).strip() and str(matched_vr.get(src, '')).strip() not in ('', 'nan', 'None'):
                r[dst] = str(matched_vr[src]).strip()
                bf_v4 += 1
    print(f"Strict multi-key v4 backfill: +{bf_v4} fields")

# 4. Primary-PDF-verified corrections keyed strictly by record_id (idempotent & auditable!)
RECORD_VERIFIED_FIXES = {
    # RT-031: Shen 2010 EES p.1522 left col explicitly states electrical & thermal measured along different directions
    'RT-031': {
        'anisotropy_axis_status': '异轴实测（原文p.1522明确电/热沿不同方向测试；虽以弱织构F=0.24辩护但未做<5%方向差实测）',
    },
    # RT-066: Deng 2018 EES Table 3 & Fig. 16a/d — MS x=0 control at 300 K has kappa=1.27 W/(m*K), zT=1.03 (1.11 was x=0.005)
    'RT-066': {
        'T_start_K': '300.0',
        'ctrl_kappa_300K_WmK': '1.27',
        'ctrl_zT_300K': '1.03',
        'ctrl_zT_max': '1.21',
    },
    # RT-070: Qiu 2019 EES Fig. 6(g) ||BD kappa=1.28; orientation factor F=0.90 (as-printed) -> 0.87 (annealed); macro n-leg=ZM, micro n-leg=SPS
    'RT-070': {
        'kappa_300K_WmK': '1.28',
        'device_note': 'Orientation factor F=0.90 (as-printed) -> 0.87 (annealed); 28-pair micro-SLM (SPS n-leg) dTmax=61.78 K; 127-pair macro-SLM (ZM n-leg) dTmax=64.81 K vs ZM/ZM ref 63.12 K (Th=300 K)',
    },
    # RT-073: Nozariasbmarz 2020 iScience Fig. 2F — Type(I)-p highest visible point is at leftmost ~30°C (303 K, zT=1.32), strictly monotonic drop afterward (left-boundary censored, NOT confirmed 323 K interior peak!)
    'RT-073': {
        'T_rt_K': '303.0',
        'T_start_K': '303.0',
        'T_max_K': '303.0',
        'zT_300K': '1.32',
        'zT_max': '1.32',
        'S_300K_uVK': '259.0',
        'sigma_300K_Scm': '512.0',
        'kappa_300K_WmK': '0.79',
        'ctrl_T_max_K': '348.0',
        'ctrl_zT_max': '1.25',
        'ctrl_zT_300K': '1.23',
        'T_Smax_K': '',   # Fig. 2B cyan curve is flat/decreasing from 30°C (no interior S(T) maximum)
        'S_max_uVK': '',
    },
    # RT-080: Bano 2021 JMat Fig. 8a — x=0.04 red triangle at 313 K is 0.72 (0.82 was x=0.01 blue circle / text-rounded S=130 calc); Fig. 6a/b/d & 7a harmonized at 313 K
    'RT-080': {
        'T_rt_K': '313.0',
        'T_start_K': '313.0',
        'zT_300K': '0.72',
        'S_300K_uVK': '122.0',
        'sigma_300K_Scm': '2400.0',
        'kappa_300K_WmK': '1.50',
        'ctrl_zT_300K': '1.02',
        'device_note': 'Fig. 8a x=0.04 (red triangles) zT(313 K)=0.72 (text rounds S~130 uV/K which gives calculated ~0.82; 0.82 in Fig. 8a is x=0.01); x=0 ctrl zT(313 K)=1.02, zT_max=1.09 @ 323 K; fixed L=1.60e-8 in text',
    },
    # RT-090: Bai 2022 Adv. Sci. Fig. 6a — fixed 300 K pressure sweep (0-5 GPa, optimum 1.8 GPa); withdraw T_max_K & zT_max
    'RT-090': {
        'T_rt_K': '300.0',
        'T_start_K': '',
        'T_max_K': '',
        'zT_max': '',
        'zT_300K': '1.6',
        'delta_T_max_K': '',
        'zT_rt_to_max_ratio': '',
        'shift_direction': '',
        'device_note': 'In-situ DAC high-pressure sweep at fixed 300 K (optimum 1.8 GPa, zT_300K=1.60); no T(zT_max) sweep; peak temperature withdrawn and analyzed separately from ambient-pressure sweeps',
    },
    # RT-091: Qin 2022 Adv. Sci. Fig. 4a-f — delta=0 black diamond peaks at 50°C (323.15 K, zT=1.36; 30°C zT=1.24); delta=-0.03 at 30°C zT=0.61 (S=144.5, sigma=1350, kappa=1.415 -> closure -1.0% PASS)
    'RT-091': {
        'T_rt_K': '303.15',
        'T_start_K': '303.15',
        'T_max_K': '473.15',
        'zT_max': '1.006',
        'zT_300K': '0.61',
        'S_300K_uVK': '144.5',
        'sigma_300K_Scm': '1350.0',
        'kappa_300K_WmK': '1.415',
        'ctrl_T_max_K': '323.15',
        'ctrl_zT_max': '1.36',
        'ctrl_zT_300K': '1.24',
        'ctrl_S_300K_uVK': '254.0',
        'ctrl_sigma_300K_Scm': '547.0',
        'ctrl_kappa_300K_WmK': '0.855',
    },
    # RT-094, RT-096, RT-098: Verified T_start_K from core14 audited curves
    'RT-094': {'T_start_K': '300.0'},
    'RT-095': {'T_rt_K': '323.0'},  # Lemine 2022 p.1709 verified T_rt = 323 K
    'RT-096': {'T_start_K': '300.0'},
    'RT-098': {'T_start_K': '300.0'},
    # RT-116: Tan 2024 Adv. Sci. Fig. 3d & 5a — T_start=300 K; slight mobility drop from ~285 to 281 cm^2/Vs
    'RT-116': {
        'T_start_K': '300.0',
        'device_note': 'Fig. 5a: T_max shifts 323->373 K while zT_300K rises 1.04->1.14; Fig. 3d: Hall mobility drops slightly from ~285 (x=0) to 281 cm^2/(V*s) (x=1%); CC BY 4.0 © 2024 The Authors',
    },
    # RT-123: Jin 2024 ACS Nano p.13933 & Fig. 7d — 0.50 mol% CsPbI3/Bi0.4Sb1.6Te3, T_max=398 K, zT_298K=1.28; 7-pair cooler dTmax=64 K @ 298 K, 71 K @ 323 K, 81 K @ 347 K (+30% over pristine)
    'RT-123': {
        'sample_label': '0.50 mol% CsPbI3/Bi0.4Sb1.6Te3',
        'ctrl_label': 'Pristine Bi0.4Sb1.6Te3 (x = 0.00 mol% CsPbI3)',
        'T_start_K': '298.0',
        'device_note': '7-pair compact cooler (0.50 mol% CsPbI3/Bi0.4Sb1.6Te3, Tmax=398 K + comm. n-BTS): dTmax=64 K @ Th=298 K, 71 K @ 323 K, 81 K @ 347 K (+30% over pristine device)',
    },
    # RT-124: Tanvir 2024 EES Fig. 3 — thermal conductivity & zT measured at RT only; withdraw T_max_K & zT_max
    'RT-124': {
        'T_rt_K': '298.0',
        'T_start_K': '',
        'T_max_K': '',
        'zT_max': '',
        'zT_300K': '1.3',
        'delta_T_max_K': '',
        'zT_rt_to_max_ratio': '',
        'shift_direction': '',
        'device_note': 'Electrical transport swept 25-200°C, but thermal conductivity (0.77 vs 1.18 W/mK) and zT=1.3 measured only at RT (298 K); peak temperature withdrawn',
    },
    # RT-125: Song 2024 JMCA p.5-6 — 3D extrusion printing (Additive), Angstrom kappa=0.68 W/mK and zT=1.30 measured at RT only; withdraw T_max_K & zT_max
    'RT-125': {
        'T_rt_K': '300.0',
        'T_start_K': '',
        'T_max_K': '',
        'zT_max': '',
        'zT_300K': '1.30',
        'delta_T_max_K': '',
        'zT_rt_to_max_ratio': '',
        'shift_direction': '',
        'device_note': '3D extrusion printing (direct ink writing) + sintering; electrical swept 20-200°C, Angstrom kappa=0.68 W/mK and zT=1.30 measured at RT only; peak temperature withdrawn',
    },
    # RT-133: Bhatt 2025 Figs. 4-6 — T_start=303 K; ctrl PF=3.6 mW/mK^2 -> ctrl_sigma=1560 S/cm (closure -1.4% PASS); note BOTH sides still yield unphysical kappa_res_SPB < 0 (internal PDF inconsistency / unreported axis)
    'RT-133': {
        'T_start_K': '303.0',
        'ctrl_sigma_300K_Scm': '1560.0',
        'device_note': 'Melt-grown BST-MG-5Te (axis unreported); Fig. 5b rho~6 uOhm*m conflicts with Fig. 4b kappa_e~0.56 W/mK, yielding unphysical kappa_res_SPB < 0 on both mod (-0.07) and ctrl (-0.02) sides',
    },
    # RT-134: Zhao 2025 JMat Figs. 4c & 5e — exact 7-pair cooling dTmax = 70.4, 78.7, 86.4 K at Th = 300, 325, 350 K; ctrl peaks at 300 K left boundary; license CC BY-NC-ND 4.0
    'RT-134': {
        'T_start_K': '300.0',
        'device_note': '7-pair Peltier cooler (pristine Bi0.3Sb1.7Te3 + comm. n-BTS): dTmax=70.4 K @ 300 K, 78.7 K @ 325 K, 86.4 K @ 350 K; ctrl Bi0.5Sb1.5Te3 peaks at 300 K left boundary; © 2025 The Authors, CC BY-NC-ND 4.0',
    },
    # RT-137: Cao 2025 ACS AMI Fig. 2d — verified 298 K zT = 0.93
    'RT-137': {'zT_300K': '0.93'},
    # RT-138: Zhou 2025 Nat. Commun. Fig. 1g & Fig. 2 — ctrl BST before SGF-RM matches core14 curve (zT_300K=0.85, zT_max=0.87 @ 325 K; ctrl closure -2.2% PASS!)
    'RT-138': {
        'T_start_K': '300.0',
        'ctrl_T_max_K': '325.0',
        'ctrl_zT_max': '0.87',
        'ctrl_zT_300K': '0.85',
    },
    # RT-143..146: Kumari 2025 Tables 1 & 2 verbatim (fixing p-type/n-type & A/C-axis cross-contamination!)
    'RT-143': {
        'T_rt_K': '298.15', 'T_start_K': '298.15', 'T_max_K': '423.15',
        'zT_300K': '0.6567', 'zT_max': '0.9053',
        'S_300K_uVK': '-165.03', 'sigma_300K_Scm': '947.42', 'kappa_300K_WmK': '1.1715',
        'ctrl_T_max_K': '423.15', 'ctrl_zT_300K': '0.5442', 'ctrl_zT_max': '0.7937',
        'ctrl_S_300K_uVK': '-146.34', 'ctrl_sigma_300K_Scm': '1089.46', 'ctrl_kappa_300K_WmK': '1.2782',
    },
    'RT-144': {
        'T_rt_K': '298.15', 'T_start_K': '298.15', 'T_max_K': '423.15',
        'zT_300K': '0.5668', 'zT_max': '0.7546',
        'S_300K_uVK': '-165.93', 'sigma_300K_Scm': '802.99', 'kappa_300K_WmK': '1.1631',
        'ctrl_T_max_K': '423.15', 'ctrl_zT_300K': '0.4972', 'ctrl_zT_max': '0.7135',
        'ctrl_S_300K_uVK': '-147.82', 'ctrl_sigma_300K_Scm': '958.85', 'ctrl_kappa_300K_WmK': '1.2563',
    },
    'RT-145': {
        'T_rt_K': '298.15', 'T_start_K': '298.15', 'T_max_K': '373.15',
        'zT_300K': '1.0953', 'zT_max': '1.1633',
        'S_300K_uVK': '244.78', 'sigma_300K_Scm': '590.86', 'kappa_300K_WmK': '0.9637',
        'ctrl_T_max_K': '323.15', 'ctrl_zT_300K': '1.1342', 'ctrl_zT_max': '1.1881',
        'ctrl_S_300K_uVK': '257.80', 'ctrl_sigma_300K_Scm': '541.35', 'ctrl_kappa_300K_WmK': '0.9458',
        'device_note': 'Table 1 verbatim p-BST A-axis; flat plateau between 50°C (zT=1.1604) and 100°C (zT=1.1633, diff 0.0029 = 0.25%) — nominal +50 K shift is unresolved within measurement noise',
    },
    'RT-146': {
        'T_rt_K': '298.15', 'T_start_K': '298.15', 'T_max_K': '323.15',
        'zT_300K': '0.9482', 'zT_max': '0.9945',
        'S_300K_uVK': '243.21', 'sigma_300K_Scm': '534.91', 'kappa_300K_WmK': '0.9949',
        'ctrl_T_max_K': '323.15', 'ctrl_zT_300K': '1.1016', 'ctrl_zT_max': '1.1445',
        'ctrl_S_300K_uVK': '258.90', 'ctrl_sigma_300K_Scm': '485.85', 'ctrl_kappa_300K_WmK': '0.8814',
        'device_note': 'Table 1 verbatim p-BST C-axis; flat plateau between 50°C (zT=0.9945) and 100°C (zT=0.9908)',
    },
    # RT-166: Navratil 1996 Figs. 3 & 6 — unify main DB and curve integrals via exact Z(T)*T conversion!
    # Cold-pressed x=0.47: Z_max=3.12e-3 K^-1 @ 300 K (zT=0.936); zT=Z*T forms flat plateau 325-350 K (0.9815 at 325 K, 0.9800 at 350 K).
    # Melt-grown bulk ctrl: Z peaks ~350 K (1.92e-3 K^-1), while zT=Z*T rises monotonically to right boundary 380 K (0.7144).
    'RT-166': {
        'T_rt_K': '300.0', 'T_start_K': '100.0',
        'T_max_K': '325.0', 'zT_max': '0.9815', 'zT_300K': '0.9360',
        'ctrl_T_max_K': '380.0', 'ctrl_zT_max': '0.7144', 'ctrl_zT_300K': '0.5460',
        'device_note': 'Harman-method Z(T) converted point-by-point to zT=Z*T (100-400 K): cold-pressed Z_max=3.12e-3 K^-1 @ 300 K, zT plateau 0.982 (325 K) / 0.980 (350 K); melt-grown ctrl zT increases monotonically to 380 K right boundary (0.714)',
    },
    # RT-213: Li 2024 Sci. Bull. — split same-composition Cu0.01Bi2Te2.7Se0.3 HD control (0⊥: zT_max=1.10 @ 348 K, zT_300K=0.96) from separate undoped SPS baseline (zT_max=0.70); add 127-pair TEC results
    'RT-213': {
        'sample_label': 'Cu0.01Bi2Te2.7Se0.3 (2-step HD, 2⊥)',
        'ctrl_label': 'Cu0.01Bi2Te2.7Se0.3 (as-SPS before HD, 0⊥)',
        'T_rt_K': '300.0', 'T_start_K': '300.0', 'T_max_K': '373.0',
        'zT_max': '1.27', 'zT_300K': '1.14',
        'S_300K_uVK': '-195.0', 'sigma_300K_Scm': '1335.0', 'kappa_300K_WmK': '1.35',
        'ctrl_T_max_K': '348.0', 'ctrl_zT_max': '1.10', 'ctrl_zT_300K': '0.96',
        'ctrl_sigma_300K_Scm': '845.0', 'ctrl_kappa_300K_WmK': '1.20',
        'device_note': 'Same-composition HD pair: 0⊥ (zT_max=1.10 @ 348 K, zT_300K=0.96) -> 2⊥ (zT_max=1.27 @ 373 K, zT_300K=1.14); separate undoped SPS Bi2Te2.7Se0.3 baseline zT_max=0.70. 127-pair macro TEC (40x40x4 mm, w/ comm. p-BST): dTmax=65.0 K @ Th=300 K (vs comm. ref 64.3 K), 70.9 K @ 320 K, 83.4 K @ 350 K',
    },
}

# Confirmed non-interior peak topologies from primary PDF inspection
EXPLICIT_TOPOLOGY = {
    'RT-090': 'single_point_RT',
    'RT-124': 'single_point_RT',
    'RT-125': 'single_point_RT',
    'RT-145': 'plateau',
    'RT-146': 'plateau',
    'RT-166': 'plateau',
    'RT-183': 'right_boundary',
}

for r in db_rows:
    rid = r['record_id']
    if rid in RECORD_VERIFIED_FIXES:
        for k, v in RECORD_VERIFIED_FIXES[rid].items():
            r[k] = v
    for ck in ('carrier_conc_300K', 'ctrl_carrier_conc_300K'):
        pv = parse_pH_1e19(r.get(ck))
        if pv is not None and 0.001 < pv < 100.0:
            r[ck] = f"{pv:.3f}"

# 5. Fixed classification rules (word-boundary regex, zero substring bug, zero circular gain mixing)
def classify_process(txt):
    s = (txt or '').lower()
    # Additive / novel FIRST so "3D Extrusion Printing" is NEVER misclassified as Hot Extrusion
    if any(k in s for k in ('3d', 'print', 'slm', 'lpbf', 'additive', 'super-gravity', 'sgf-rm', 'microwave', 'magnetic field', '打印', '增材', '超重力', '微波')):
        return 'Additive / External-Field / Novel'
    if any(k in s for k in ('zone melt', 'bridgman', 'single crystal', 'czochralski', 'unidirectional', '区熔', '定向')) or re.search(r'\bzm\b', s):
        if any(k in s for k in ('hot deform', 'hot forg', 'hot extrud', 'hot-extrud', '热变形', '热锻', '热挤压')) or re.search(r'\b(?:hd|hf|he)\b', s):
            return 'Hot Deformation / Extrusion / Forging'
        return 'ZM / Bridgman'
    if any(k in s for k in ('liquid-phase', 'liquid phase', 'te-excess', '液相烧结', '液相')) or re.search(r'\b(?:lps|lphd)\b', s):
        return 'Liquid-Phase Sintering (LPS)'
    if any(k in s for k in ('hot deform', 'hot forg', 'hot extrud', 'hot-extrud', 'plastic deform', '热锻', '热挤压', '热变形', '挤压')) or re.search(r'\b(?:hd|hf|he)\b', s):
        return 'Hot Deformation / Extrusion / Forging'
    if any(k in s for k in ('melt spin', 'melt-spin', 'rapid solid', 'ms+sps', 'ms-sps', 'ms-pas', 'ms+', '甩带', '熔体旋甩')):
        return 'MS + SPS / HP'
    if any(k in s for k in ('sps', 'ball mill', 'hot press', 'cold press', 'gas atom', '烧结', '热压', '球磨', '粉末', 'solvothermal', 'hydrothermal', 'solution')) or re.search(r'\b(?:ma|bm|hp|hip|pas|hebm|pecs)\b', s):
        return 'MA / BM + SPS / HP'
    return 'Other / Unspecified'

def classify_mechanism(txt):
    s = (txt or '').lower()
    if any(k in s for k in ('texture', 'orient', 'anisotrop', 'columnar', 'extrud', '织构', '取向')):
        return 'Texture & Anisotropy Reconstruction'
    if any(k in s for k in ('composite', 'nanoparticle', 'graphene', 'rgo', 'sic', 'tic', 'znsno3', 'fete2', 'glass', 'oxide', 'pbte', 'y2o3', 'ta2o5', 'b4c', 'agsb', '复合', '纳米颗粒', '石墨烯')):
        return 'Second-Phase Nanocomposite'
    if any(k in s for k in ('dislocation', 'twin', 'grain bound', 'nanostruct', 'nanograin', 'pore', 'porous', '位错', '孪晶', '晶界', '纳米', '孔隙')):
        return 'Nanostructuring / Dislocation / Twin'
    if any(k in s for k in ('band', 'doping', 'dopant', 'substitut', 'pb', 'ni', 'cd', 'mn', 'ca', 'ag', 'cu', 'zn', 'in', 'ga', 'se', 's ', '掺杂', '能带', '共振')):
        return 'Extrinsic Doping / Band Engineering'
    if any(k in s for k in ('antisite', 'vacancy', 'donor-like', 'te-excess', 'excess te', 'te self', 'defect', 'anneal', '反位', '空位', '类施主', '过量te', '退火', '点缺陷')):
        return 'Point Defect / Antisite / Donor-like'
    if any(k in s for k in ('bi/sb', 'bi:sb', 'stoichiom', 'composition', '化学计量', '成分')):
        return 'Stoichiometry & Bi:Sb Tuning'
    return 'Synergistic / Multi-Mechanism'

def classify_anisotropy(txt):
    s = (txt or '').lower()
    if any(k in s for k in ('异轴', '疑似异轴', 'mismatch', 'perp_press, 热:par_press', 'perp_growth, 热:par_growth', '激光闪射沿压轴')) and '明确同轴' not in s and '双向' not in s:
        return '异轴混测风险'
    if any(k in s for k in ('明确同轴', '明确双向', '双向', '各向同性', 'isotropic', 'perpendicular to', 'parallel to', 'in-plane', 'cross-plane', 'out-of-plane', 'same direction', 'both ||', 'measured both', 'disc-plane')):
        if '仅报告热扩散率' in s or '未明确输运测试轴向' in s:
            return '未报告测试方向'
        return '严格同轴匹配'
    if any(k in s for k in ('垂直或平行注明', '织构', '取向', 'hp∥', 'hp⊥')):
        return '单一或织构标注'
    return '未报告测试方向'

closure_flagged = []
for r in db_rows:
    rid = r['record_id']
    z300 = fnum(r.get('zT_300K'))
    zmax = fnum(r.get('zT_max'))
    tm = fnum(r.get('T_max_K'))
    ctm = fnum(r.get('ctrl_T_max_K'))
    cz300 = fnum(r.get('ctrl_zT_300K'))
    czmax = fnum(r.get('ctrl_zT_max'))
    tstart = fnum(r.get('T_start_K'))
    trt = fnum(r.get('T_rt_K')) or 300.0

    # Recompute derived ratios & shift cleanly from scratch
    if z300 is not None and zmax is not None and zmax > 0:
        r['zT_rt_to_max_ratio'] = f"{z300 / zmax:.4f}"
    else:
        r['zT_rt_to_max_ratio'] = ''

    if tm is not None and ctm is not None:
        dt = tm - ctm
        r['delta_T_max_K'] = f"{dt:.1f}"
        if dt <= -10.0:
            r['shift_direction'] = '向室温左移 (<0)'
            r['paired_shift_group'] = 'Left-shifted (ΔT_max <= -10 K)'
        elif dt >= 10.0:
            r['shift_direction'] = '向中高温右移 (>0)'
            r['paired_shift_group'] = 'Right-shifted (ΔT_max >= +10 K)'
        else:
            r['shift_direction'] = '基本持平 (|ΔT|<10K)'
            r['paired_shift_group'] = 'Near-zero shift (|ΔT_max| < 10 K)'
    else:
        r['delta_T_max_K'] = ''
        r['shift_direction'] = ''
        r['paired_shift_group'] = 'Unpaired / missing ΔT_max'

    # Strictly recompute left_boundary_censored AND explicit peak_topology from scratch
    # NEVER guess when T_start_K is missing!
    if rid in EXPLICIT_TOPOLOGY:
        r['peak_topology'] = EXPLICIT_TOPOLOGY[rid]
        if r['peak_topology'] == 'single_point_RT':
            r['left_boundary_censored'] = ''
        elif r['peak_topology'] in ('plateau', 'right_boundary'):
            r['left_boundary_censored'] = 'False'
        elif r['peak_topology'] == 'left_boundary':
            r['left_boundary_censored'] = 'True'
    elif tm is None:
        r['left_boundary_censored'] = ''
        r['peak_topology'] = 'single_point_RT' if z300 is not None else 'no_zT_peak'
    elif tstart is not None:
        if tstart >= 295.0 and tm <= tstart + 3.0:
            r['left_boundary_censored'] = 'True'
            r['peak_topology'] = 'left_boundary'
        else:
            r['left_boundary_censored'] = 'False'
            r['peak_topology'] = 'interior'
    else:
        # T_max_K known, T_start_K MISSING -> strictly unknown_start (do NOT guess or lump into interior!)
        r['left_boundary_censored'] = ''
        r['peak_topology'] = 'unknown_start'

    # Standardized taxonomy
    r['process_family'] = classify_process(r.get('synthesis_process', ''))
    r['mechanism_family'] = classify_mechanism((r.get('modification_strategy', '') or '') + ' ' + (r.get('physical_mechanism_of_shift', '') or ''))
    r['anisotropy_tier'] = classify_anisotropy(r.get('anisotropy_axis_status', ''))

    # Algebraic closure check on modified side
    S = fnum(r.get('S_300K_uVK'))
    sig = fnum(r.get('sigma_300K_Scm'))
    kap = fnum(r.get('kappa_300K_WmK'))
    if S is not None and sig is not None and kap is not None and kap > 0:
        pf_calc, zt_calc, err_pct = pl.algebraic_closure(S, sig, kap, trt, z300)
        r['PF_300K_calc_uWcmK2'] = f"{pf_calc:.2f}"
        r['zT_300K_calc'] = f"{zt_calc:.4f}"
        if err_pct is not None:
            r['closure_err_pct'] = f"{err_pct:.2f}"
            if abs(err_pct) <= 5.0:
                r['closure_status'] = 'PASS_<=5%'
            else:
                r['closure_status'] = 'FLAG_>5%'
                closure_flagged.append({
                    'record_id': r['record_id'], 'doi': r['doi'], 'first_author': r['first_author'],
                    'year': r['year'], 'sample_label': r['sample_label'],
                    'T_rt_K': trt, 'S_300K_uVK': S, 'sigma_300K_Scm': sig, 'kappa_300K_WmK': kap,
                    'PF_calc_uWcmK2': round(pf_calc, 2), 'zT_300K_reported': z300,
                    'zT_300K_calc': round(zt_calc, 4), 'closure_err_pct': round(err_pct, 2),
                    'data_source_type': r['data_source_type'], 'anisotropy_tier': r['anisotropy_tier']
                })
        else:
            r['closure_err_pct'] = ''
            r['closure_status'] = 'CALC_ONLY_NO_REP_ZT300'
    else:
        r['PF_300K_calc_uWcmK2'] = ''
        r['zT_300K_calc'] = ''
        r['closure_err_pct'] = ''
        r['closure_status'] = 'INCOMPLETE'

    # Algebraic closure check on control side (using same-row T_rt_K)
    cS = fnum(r.get('ctrl_S_300K_uVK'))
    csig = fnum(r.get('ctrl_sigma_300K_Scm'))
    ckap = fnum(r.get('ctrl_kappa_300K_WmK'))
    if cS is not None and csig is not None and ckap is not None and ckap > 0:
        _, czt_calc, cerr_pct = pl.algebraic_closure(cS, csig, ckap, trt, cz300)
        r['ctrl_zT_300K_calc'] = f"{czt_calc:.4f}"
        if cerr_pct is not None:
            r['ctrl_closure_err_pct'] = f"{cerr_pct:.2f}"
            r['ctrl_closure_status'] = 'PASS_<=5%' if abs(cerr_pct) <= 5.0 else 'FLAG_>5%'
        else:
            r['ctrl_closure_err_pct'] = ''
            r['ctrl_closure_status'] = 'CALC_ONLY_NO_REP_ZT300'
    else:
        r['ctrl_zT_300K_calc'] = ''
        r['ctrl_closure_err_pct'] = ''
        r['ctrl_closure_status'] = 'INCOMPLETE'

    # High-confidence core gate: fulltext-verified + NOT closure_flagged + NOT explicit cross-axis mismatch
    is_ft = '摘要' not in (r.get('data_source_type') or '')
    no_closure_fail = r['closure_status'] != 'FLAG_>5%'
    no_axis_fail = r['anisotropy_tier'] != '异轴混测风险'
    r['in_high_conf_core'] = 'True' if (is_ft and no_closure_fail and no_axis_fail) else 'False'

    # Keep migration_quadrant synced cleanly to PURE paired_shift_group (zero circular gain mixing!)
    r['migration_quadrant'] = r['paired_shift_group']

with open(DB_CSV, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=db_cols)
    w.writeheader()
    w.writerows(db_rows)

with open(CLOSURE_CSV, 'w', encoding='utf-8-sig', newline='') as f:
    if closure_flagged:
        w = csv.DictWriter(f, fieldnames=list(closure_flagged[0].keys()))
        w.writeheader()
        w.writerows(closure_flagged)
    else:
        f.write('record_id,doi,closure_err_pct\n')

print(f"Closure audit (mod): PASS={sum(1 for r in db_rows if r['closure_status']=='PASS_<=5%')}, FLAG_>5%={len(closure_flagged)}")
print(f"Closure audit (ctrl): PASS={sum(1 for r in db_rows if r['ctrl_closure_status']=='PASS_<=5%')}, FLAG_>5%={sum(1 for r in db_rows if r['ctrl_closure_status']=='FLAG_>5%')}")
print(f"High-conf core rows: {sum(1 for r in db_rows if r['in_high_conf_core']=='True')} / {len(db_rows)}")
print("Anisotropy tiers:", dict(Counter(r['anisotropy_tier'] for r in db_rows)))
print("Peak topology:", dict(Counter(r['peak_topology'] for r in db_rows)))
print("Paired shift groups:", dict(Counter(r['paired_shift_group'] for r in db_rows)))
print("Left-boundary censored (T_start verified only):", dict(Counter(r['left_boundary_censored'] for r in db_rows)))

# 6. Build deduplicated zt_temperature_curves.csv with explicit provenance & Navratil Z(T) preservation
curve_rows = []
def add_curve(doi, author_yr, era, material_type, sample_role, sample_label, axis_status, source_method, pts, z_raw_map=None, explicit_topo=None):
    """pts: list of (T_K, zT) tuples, strictly within experimental measurement range."""
    pts_sorted = sorted(pts, key=lambda x: x[0])
    t_min = pts_sorted[0][0]
    t_end = pts_sorted[-1][0]
    t_max_pt = max(pts_sorted, key=lambda x: x[1])
    lbc = (t_min >= 295.0 and t_max_pt[0] <= t_min + 3.0)
    if explicit_topo:
        topo = explicit_topo
    elif lbc:
        topo = 'left_boundary'
    elif t_max_pt[0] >= t_end - 1.0 and len(pts_sorted) >= 4 and pts_sorted[-1][1] > pts_sorted[-2][1]:
        topo = 'right_boundary'
    else:
        topo = 'interior'
    src_cat = 'core14_digitized_curve' if source_method == 'core14_audited_curve' else 'visual_pdf_digitized'
    for tk, zt in pts_sorted:
        z_raw = z_raw_map.get(tk, '') if z_raw_map else ''
        curve_rows.append({
            'doi': doi.lower(),
            'study': author_yr,
            'period_era': era,
            'material_type': material_type,
            'sample_role': sample_role,
            'sample_label': sample_label,
            'anisotropy_axis': axis_status,
            'T_K': f"{tk:.1f}",
            'zT': f"{zt:.4f}",
            'Z_raw_1e3_perK': f"{z_raw:.3f}" if z_raw != '' else '',
            'T_start_K': f"{t_min:.1f}",
            'left_boundary_censored': str(lbc),
            'peak_topology': topo,
            'source_category': src_cat,
            'source_method': source_method,
        })

# Import audited core14/曲线点.csv (6 studies, 133 points — single canonical source for Zhou 2025 BST & BST-1!)
c14_path = ROOT / 'data/processed/core14/曲线点.csv'
c14_grouped = {}
if c14_path.exists():
    for r in csv.DictReader(open(c14_path, encoding='utf-8-sig')):
        d = (r.get('DOI') or '').strip().lower()
        samp = (r.get('样品') or '').strip()
        tk = fnum(r.get('K'))
        zt = fnum(r.get('zT估读'))
        if d and samp and tk is not None and zt is not None:
            c14_grouped.setdefault((d, samp), []).append((tk, zt))

db_by_doi = {r['doi'].strip().lower(): r for r in db_rows if r.get('doi')}
for (d, samp), pts in sorted(c14_grouped.items()):
    if len(pts) < 4:
        continue
    dr = db_by_doi.get(d, {})
    auth_yr = f"{dr.get('first_author','Unknown')} {dr.get('year','')}"
    era = dr.get('period_era') or '2018-2026'
    mtype = dr.get('material_type') or 'p-BST 主表'
    role = 'ctrl' if (samp.strip().lower() in ('bst', '0 mol%', 'bm x=0', 'pbm x=0') or any(k in samp.lower() for k in ('pristine', 'ctrl', '0%', 'bst-0', 'matrix', 'ingot', 'as-'))) else 'mod'
    add_curve(d, auth_yr, era, mtype, role, samp, dr.get('anisotropy_tier', '严格同轴匹配'), 'core14_audited_curve', pts)

# Visually audited landmark & era curves (read directly from local original PDFs; Zhou 2025 removed here so BST-1 is NEVER duplicated!)
# Navrátil 1996 preserves original Harman Z(T) in 10^-3 K^-1 and converts point-by-point via zT = Z * T
nav_mod_Z = {150: 2.00, 200: 2.55, 250: 2.95, 275: 3.09, 300: 3.12, 325: 3.02, 350: 2.80, 375: 2.52, 400: 2.25}
nav_ctrl_Z = {150: 0.70, 200: 1.15, 250: 1.50, 300: 1.82, 325: 1.90, 350: 1.92, 375: 1.90, 380: 1.88}

LANDMARK_CURVES = [
    # Era 1980-1999: Navratil 1996 (Fig. 6 '+' and Fig. 3 '●', exact Z(T) * T conversion)
    ('10.1016/s0025-5408(96)00149-3', 'Navrátil 1996', '1980-1999', 'p-BST 主表', 'mod',
     'Cold-pressed Sb1.53Bi0.47Te3 (130-300 μm)', '未报告测试方向', 'visual_pdf_fig6_harman',
     [(t, z * t * 1e-3) for t, z in nav_mod_Z.items()], nav_mod_Z, 'plateau'),
    ('10.1016/s0025-5408(96)00149-3', 'Navrátil 1996', '1980-1999', 'p-BST 主表', 'ctrl',
     'Melt-grown bulk Sb1.51Bi0.49Te3 ingot', '未报告测试方向', 'visual_pdf_fig3_harman',
     [(t, z * t * 1e-3) for t, z in nav_ctrl_Z.items()], nav_ctrl_Z, 'right_boundary'),
    # Era 2000-2007: Jiang 2005 (300-500 K, Fig. 4)
    ('10.1016/j.jcrysgro.2004.12.144', 'Jiang 2005', '2000-2007', 'p-BST 主表', 'mod',
     'ZM (Bi2Te3)0.24(Sb2Te3)0.76 + 3 wt% Te', '严格同轴匹配', 'visual_pdf_fig4',
     [(300, 1.00), (325, 1.12), (350, 1.14), (375, 1.06), (400, 0.91), (425, 0.75), (450, 0.61), (475, 0.50), (500, 0.42)], None, 'interior'),
    ('10.1016/j.jcrysgro.2004.12.144', 'Jiang 2005', '2000-2007', 'p-BST 主表', 'ctrl',
     'ZM (Bi2Te3)0.16(Sb2Te3)0.84', '严格同轴匹配', 'visual_pdf_fig4',
     [(300, 0.78), (325, 0.88), (350, 0.95), (375, 0.99), (400, 0.99), (425, 0.93), (450, 0.85), (475, 0.76), (500, 0.65)], None, 'plateau'),
    # Era 2008-2017: Poudel 2008 Science (298-523 K, Fig. 2E)
    ('10.1126/science.1156446', 'Poudel 2008', '2008-2017', 'p-BST 主表', 'mod',
     'BM+HP Nanocrystalline BiSbTe', '严格同轴匹配', 'visual_pdf_fig2E',
     [(298, 1.20), (323, 1.32), (348, 1.38), (373, 1.40), (398, 1.36), (423, 1.26), (448, 1.15), (473, 1.03), (523, 0.80)], None, 'interior'),
    ('10.1126/science.1156446', 'Poudel 2008', '2008-2017', 'p-BST 主表', 'ctrl',
     'SOA Commercial BiSbTe Ingot', '严格同轴匹配', 'visual_pdf_fig2E',
     [(298, 1.00), (323, 1.02), (348, 0.98), (373, 0.89), (398, 0.78), (423, 0.64), (448, 0.51), (473, 0.40), (523, 0.25)], None, 'interior'),
    # Era 2008-2017: Ma 2008 Nano Lett (298-523 K, Fig. 2E)
    ('10.1021/nl8009928', 'Ma 2008', '2008-2017', 'p-BST 主表', 'mod',
     'Elemental BM+HP NC BiSbTe', '严格同轴匹配', 'visual_pdf_fig2E',
     [(298, 1.15), (323, 1.23), (348, 1.29), (373, 1.30), (398, 1.24), (423, 1.14), (448, 1.02), (473, 0.90), (523, 0.70)], None, 'interior'),
    # Era 2008-2017: Shen 2010 EES (300-420 K, Fig. 4f) — UPDATED axis to 异轴混测风险!
    ('10.1039/c0ee00012d', 'Shen 2010', '2008-2017', 'p-BST 主表', 'mod',
     'Hot-forged BST-A', '异轴混测风险', 'visual_pdf_fig4f',
     [(300, 1.32), (325, 1.22), (350, 1.08), (375, 0.95), (400, 0.81), (420, 0.68)], None, 'left_boundary'),
    ('10.1039/c0ee00012d', 'Shen 2010', '2008-2017', 'p-BST 主表', 'ctrl',
     'As-HP BST-O', '异轴混测风险', 'visual_pdf_fig4f',
     [(300, 0.90), (325, 0.84), (350, 0.75), (375, 0.67), (400, 0.59), (420, 0.52)], None, 'left_boundary'),
    # Era 2008-2017: Kim 2015 Science (300-480 K, Fig. 1C) — axis unreported at material level!
    ('10.1126/science.aaa4166', 'Kim 2015', '2008-2017', 'p-BST 主表', 'mod',
     'Liquid-phase compacted Te-MS BST', '未报告测试方向', 'visual_pdf_fig1C',
     [(300, 1.72), (320, 1.86), (340, 1.80), (360, 1.66), (380, 1.48), (400, 1.30), (440, 0.95), (480, 0.70)], None, 'interior'),
    ('10.1126/science.aaa4166', 'Kim 2015', '2008-2017', 'p-BST 主表', 'ctrl',
     'Zone-melted Ingot (Kim 2015 ref)', '未报告测试方向', 'visual_pdf_fig1C',
     [(300, 1.00), (320, 1.04), (340, 1.03), (360, 0.96), (380, 0.85), (400, 0.73), (440, 0.53), (480, 0.37)], None, 'interior'),
    # Era 2018-2026: Shin 2018 ACS AMI (300-473 K, Fig. 6b)
    ('10.1021/acsami.7b18451', 'Shin 2018', '2018-2026', 'p-BST 主表', 'mod',
     'Bi0.4Sb1.6Te3 - 8 mol% FeTe2', '严格同轴匹配', 'visual_pdf_fig6b',
     [(300, 1.35), (325, 1.44), (350, 1.50), (375, 1.515), (396, 1.52), (425, 1.44), (450, 1.32), (473, 1.18)], None, 'interior'),
    ('10.1021/acsami.7b18451', 'Shin 2018', '2018-2026', 'p-BST 主表', 'ctrl',
     'Pristine Bi0.4Sb1.6Te3', '严格同轴匹配', 'visual_pdf_fig6b',
     [(300, 0.97), (325, 1.04), (350, 1.06), (375, 1.03), (400, 0.97), (425, 0.87), (450, 0.76), (473, 0.65)], None, 'interior'),
    # Era 2018-2026: Qiu 2019 EES (300-525 K, Fig. 4h & 6h)
    ('10.1039/c9ee02044f', 'Qiu 2019', '2018-2026', 'p-BST 主表', 'mod',
     'SLM Annealed ||BD', '严格同轴匹配', 'visual_pdf_fig6h',
     [(300, 1.04), (316, 1.10), (350, 1.05), (375, 0.96), (400, 0.86), (450, 0.66), (500, 0.48), (525, 0.40)], None, 'interior'),
    ('10.1039/c9ee02044f', 'Qiu 2019', '2018-2026', 'p-BST 主表', 'ctrl',
     'SLM As-printed ||BD', '严格同轴匹配', 'visual_pdf_fig4h',
     [(300, 0.51), (325, 0.58), (350, 0.64), (375, 0.69), (400, 0.71), (415, 0.72), (450, 0.67), (500, 0.50), (525, 0.39)], None, 'interior'),
    # Era 2018-2026: Nozariasbmarz 2020 iScience (303-523 K, Fig. 2F verified!)
    ('10.1016/j.isci.2020.101340', 'Nozariasbmarz 2020', '2018-2026', 'p-BST 主表', 'mod',
     'Type (I)-p (RT-anchored)', '严格同轴匹配', 'visual_pdf_fig2F',
     [(303, 1.32), (328, 1.22), (348, 1.19), (373, 1.10), (398, 1.01), (423, 0.89), (448, 0.77), (473, 0.63), (498, 0.51), (523, 0.42)], None, 'left_boundary'),
    ('10.1016/j.isci.2020.101340', 'Nozariasbmarz 2020', '2018-2026', 'p-BST 主表', 'ctrl',
     'Type (II)-p (mid-T plateau)', '严格同轴匹配', 'visual_pdf_fig2F',
     [(303, 1.23), (328, 1.24), (348, 1.25), (373, 1.24), (398, 1.22), (423, 1.15), (448, 1.09), (473, 0.97), (498, 0.84), (523, 0.70)], None, 'plateau'),
    # Era 2018-2026: Nozariasbmarz 2020 Energies (298-408 K, Fig. 6e)
    ('10.3390/en13174524', 'Nozariasbmarz 2020 (En)', '2018-2026', 'p-BST 主表', 'mod',
     'SPS-MW-A40 (Bi0.17Sb0.83)2Te3-5%glass', '未报告测试方向', 'visual_pdf_fig6e',
     [(298, 1.20), (313, 1.16), (328, 1.12), (343, 1.06), (358, 1.02), (373, 1.00), (388, 0.99), (408, 0.98)], None, 'left_boundary'),
    ('10.3390/en13174524', 'Nozariasbmarz 2020 (En)', '2018-2026', 'p-BST 主表', 'ctrl',
     'SPS-MW-A0', '未报告测试方向', 'visual_pdf_fig6e',
     [(298, 0.98), (313, 1.00), (328, 1.02), (348, 1.04), (373, 1.04), (388, 1.04), (408, 1.03)], None, 'plateau'),
    # Era 2018-2026: Xing 2021 JMat (300-500 K, Fig. 6d)
    ('10.1016/j.jmat.2021.02.013', 'Xing 2021', '2018-2026', 'p-BST 主表', 'mod',
     '0.2%LFS/Bi0.3Sb1.7Te3', '严格同轴匹配', 'visual_pdf_fig6d',
     [(300, 0.89), (320, 0.99), (340, 1.05), (360, 1.10), (380, 1.11), (400, 1.09), (420, 1.06), (450, 0.98), (500, 0.81)], None, 'interior'),
    ('10.1016/j.jmat.2021.02.013', 'Xing 2021', '2018-2026', 'p-BST 主表', 'ctrl',
     'Pristine Bi0.3Sb1.7Te3', '严格同轴匹配', 'visual_pdf_fig6d',
     [(300, 0.78), (320, 0.86), (340, 0.92), (360, 0.96), (380, 0.99), (400, 1.00), (420, 0.98), (450, 0.92), (500, 0.75)], None, 'interior'),
    # Era 2018-2026: Bano 2021 JMat (313-503 K, Fig. 8a verified — x=0.04 at 313 K = 0.72, x=0 at 313 K = 1.02!)
    ('10.1016/j.jmat.2021.03.003', 'Bano 2021', '2018-2026', 'p-BST 主表', 'mod',
     'Bi0.5Sb1.46Ni0.04Te3', '未报告测试方向', 'visual_pdf_fig8a',
     [(313, 0.72), (333, 0.84), (353, 0.94), (373, 1.06), (393, 1.20), (413, 1.33), (433, 1.38), (453, 1.30), (473, 1.21), (503, 1.00)], None, 'interior'),
    ('10.1016/j.jmat.2021.03.003', 'Bano 2021', '2018-2026', 'p-BST 主表', 'ctrl',
     'Pristine Bi0.5Sb1.5Te3', '未报告测试方向', 'visual_pdf_fig8a',
     [(313, 1.02), (323, 1.09), (343, 1.00), (363, 0.83), (383, 0.62), (403, 0.48), (433, 0.30), (473, 0.17), (503, 0.13)], None, 'interior'),
    # Era 2018-2026: Qin 2022 Adv. Sci. (303-523 K, Fig. 4f verified — delta=0 peaks at 323 K = 1.36; delta=-0.03 at 303 K = 0.61!)
    ('10.1002/advs.202200432', 'Qin 2022', '2018-2026', 'p-BST 主表', 'mod',
     'Nanotwin Bi0.4Sb1.6Te2.97 (δ=-0.03)', '严格同轴匹配', 'visual_pdf_fig4f',
     [(303, 0.61), (323, 0.69), (348, 0.79), (373, 0.89), (398, 0.95), (423, 0.985), (448, 1.002), (473, 1.006), (498, 0.998), (523, 0.95)], None, 'interior'),
    ('10.1002/advs.202200432', 'Qin 2022', '2018-2026', 'p-BST 主表', 'ctrl',
     'Pristine Bi0.4Sb1.6Te3 (δ=0)', '严格同轴匹配', 'visual_pdf_fig4f',
     [(303, 1.24), (323, 1.36), (348, 1.29), (373, 1.20), (398, 0.98), (423, 0.80), (448, 0.63), (473, 0.49), (498, 0.37), (523, 0.27)], None, 'interior'),
    # Era 2018-2026: Cao 2025 ACS AMI (298-523 K, Fig. 2d)
    ('10.1021/acsami.5c01688', 'Cao 2025', '2018-2026', 'p-BST 主表', 'mod',
     'ZM Bi0.48Sb1.52Te3 + 3 wt% Te', '严格同轴匹配', 'visual_pdf_fig2d',
     [(298, 0.93), (323, 0.99), (343, 1.01), (363, 0.99), (383, 0.94), (403, 0.85), (423, 0.74), (448, 0.59), (473, 0.45), (523, 0.23)], None, 'interior'),
    ('10.1021/acsami.5c01688', 'Cao 2025', '2018-2026', 'p-BST 主表', 'ctrl',
     'ZM Bi0.48Sb1.52Te3 undoped', '严格同轴匹配', 'visual_pdf_fig2d',
     [(298, 0.72), (323, 0.80), (343, 0.87), (363, 0.91), (393, 0.94), (423, 0.90), (448, 0.83), (473, 0.72), (523, 0.48)], None, 'interior'),
    # Era 2018-2026: Zhao 2025 JMat (300-473 K, Fig. 4c)
    ('10.1016/j.jmat.2025.101090', 'Zhao 2025', '2018-2026', 'p-BST 主表', 'mod',
     'MA+SPS pristine Bi0.3Sb1.7Te3', '严格同轴匹配', 'visual_pdf_fig4c',
     [(300, 1.16), (325, 1.24), (350, 1.28), (373, 1.29), (400, 1.26), (425, 1.20), (450, 1.12), (473, 1.02)], None, 'interior'),
    ('10.1016/j.jmat.2025.101090', 'Zhao 2025', '2018-2026', 'p-BST 主表', 'ctrl',
     'MA+SPS pristine Bi0.5Sb1.5Te3', '严格同轴匹配', 'visual_pdf_fig4c',
     [(300, 1.04), (325, 1.01), (350, 0.93), (373, 0.80), (400, 0.64), (425, 0.50), (450, 0.37), (473, 0.27)], None, 'left_boundary'),
]
for args in LANDMARK_CURVES:
    add_curve(*args)

with open(CURVES_CSV, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(curve_rows[0].keys()))
    w.writeheader()
    w.writerows(curve_rows)

n_series = len({(r['doi'], r['sample_label']) for r in curve_rows})
src_counts = Counter(r['source_category'] for r in curve_rows)
print(f"Built {CURVES_CSV.name}: {len(curve_rows)} extracted points across {n_series} distinct sample curves ({len({r['doi'] for r in curve_rows})} DOIs) | provenance: {dict(src_counts)}")
