#!/usr/bin/env python3
"""
Step 1 execution:
1. Crossref-verify the 34 included ScienceDirect bulk/composite DOIs from subagent_A_sd_bulk.json
   and merge them into review_rt_migration/data/literature_pool_verified.csv (345 -> 379 DOIs).
2. Upgrade 5 abstract-only DB records with visually verified PDF values.
3. Update all 10 local-PDF milestone records with exact visually verified T(S_max), |S_max|,
   T_start_K, left_boundary_censored, RT transport, Hall, and axis metadata.
4. Append newly extracted early-era (Navratil 1996, Jiang 2005) + C2 modern pool + A_sd_bulk records
   into review_rt_migration/data/bst_zt_peak_migration_db.csv.
"""
import csv, json, re, time, urllib.request, urllib.parse
from pathlib import Path

ROOT = Path('/Users/juleyau/code/综述')
RT_DATA = ROOT / 'review_rt_migration/data'
POOL_CSV = RT_DATA / 'literature_pool_verified.csv'
DB_CSV = RT_DATA / 'bst_zt_peak_migration_db.csv'
CR_CACHE = RT_DATA / 'interim/crossref_step1_cache.json'

pool_rows = list(csv.DictReader(open(POOL_CSV, encoding='utf-8-sig')))
pool_cols = list(pool_rows[0].keys())
db_rows = list(csv.DictReader(open(DB_CSV, encoding='utf-8-sig')))
orig_db_cols = list(db_rows[0].keys())

a_data = json.loads((RT_DATA / 'interim/subagent_A_sd_bulk.json').read_text(encoding='utf-8'))
c2_data = json.loads((RT_DATA / 'interim/subagent_C2_modern_pool.json').read_text(encoding='utf-8'))

def era_of(yr):
    y = int(yr)
    if y <= 1999: return '1980-1999'
    if y <= 2007: return '2000-2007'
    if y <= 2017: return '2008-2017'
    return '2018-2026'

def fetch_crossref(doi, cache):
    d = doi.strip().lower()
    if d in cache:
        return cache[d]
    url = f"https://api.crossref.org/works/{urllib.parse.quote(d, safe='')}"
    req = urllib.request.Request(url, headers={'User-Agent': 'BST-Review-Script/1.0 (mailto:research@example.edu)'})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            j = json.loads(resp.read().decode('utf-8'))['message']
        authors = j.get('author', [])
        fa = f"{authors[0].get('given','')} {authors[0].get('family','')}".strip() if authors else ''
        # Prefer print or published-online year
        yr = None
        for k in ('published-print', 'published-online', 'issued', 'created'):
            dp = j.get(k, {}).get('date-parts', [[]])
            if dp and dp[0] and dp[0][0]:
                yr = int(dp[0][0])
                break
        title = (j.get('title') or [''])[0]
        title = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', title)).strip()
        journal = (j.get('container-title') or [''])[0]
        publisher = j.get('publisher', '')
        cited = j.get('is-referenced-by-count', '')
        res = {
            'doi': d, 'first_author': fa, 'year': yr, 'journal': journal,
            'publisher': publisher, 'title': title, 'cited_by_count': cited,
            'ok': True
        }
    except Exception as e:
        res = {'doi': d, 'ok': False, 'err': str(e)}
    cache[d] = res
    time.sleep(0.12)
    return res

cache = json.loads(CR_CACHE.read_text(encoding='utf-8')) if CR_CACHE.exists() else {}

# 1. Expand literature_pool_verified.csv with included A_sd_bulk DOIs
pool_by_doi = {r['doi'].strip().lower(): r for r in pool_rows if r.get('doi')}
added_pool = 0
for item in a_data:
    if not item.get('include'):
        continue
    d = item['doi'].strip().lower()
    if d in pool_by_doi:
        continue
    cr = fetch_crossref(d, cache)
    if not cr.get('ok'):
        print(f"WARN Crossref failed for {d}: {cr.get('err')}")
        continue
    row = {c: '' for c in pool_cols}
    row['doi'] = d
    row['first_author'] = cr['first_author']
    row['year'] = str(cr['year'])
    row['period_era'] = era_of(cr['year'])
    row['journal'] = cr['journal']
    row['publisher'] = cr['publisher']
    row['title'] = cr['title']
    row['material_type'] = item.get('material_type') or 'p-BST 主表'
    row['cited_by_count'] = str(cr['cited_by_count'])
    row['is_oa'] = 'False'
    row['in_v4_paired'] = 'False'
    row['source_channel'] = 'Zotero_SD_Fulltext_2026'
    row['verification_status'] = 'Crossref_Verified+Local_PDF'
    pool_rows.append(row)
    pool_by_doi[d] = row
    added_pool += 1

CR_CACHE.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding='utf-8')
with open(POOL_CSV, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=pool_cols)
    w.writeheader()
    w.writerows(pool_rows)
print(f"Pool updated: +{added_pool} Crossref-verified SD bulk/composite DOIs -> total {len(pool_rows)}")

# 2. Expand DB schema with new verified columns
EXTRA_COLS = [
    'T_start_K', 'left_boundary_censored', 'T_Smax_K', 'S_max_uVK',
    'mu_H_300K', 'device_note'
]
db_cols = orig_db_cols + [c for c in EXTRA_COLS if c not in orig_db_cols]
for r in db_rows:
    for c in EXTRA_COLS:
        r.setdefault(c, '')

def set_ratio_and_delta(r):
    def fval(k):
        v = str(r.get(k, '')).strip()
        try: return float(v)
        except: return None
    z300 = fval('zT_300K')
    zmax = fval('zT_max')
    if z300 is not None and zmax is not None and zmax > 0:
        r['zT_rt_to_max_ratio'] = f"{z300 / zmax:.4f}"
    tm = fval('T_max_K')
    ctm = fval('ctrl_T_max_K')
    if tm is not None and ctm is not None:
        dt = tm - ctm
        r['delta_T_max_K'] = f"{dt:.1f}"
        if dt <= -10: r['shift_direction'] = '向室温左移 (<0)'
        elif dt >= 10: r['shift_direction'] = '向中高温右移 (>0)'
        else: r['shift_direction'] = '基本持平 (|ΔT|<10K)'

# Visually verified updates to existing DB records (milestones + 5 upgradable abstract-only + Horio 2004)
VISUAL_UPDATES = {
    # 5 upgradable abstract-only papers
    '10.1016/j.jmat.2021.02.013': {
        'sample_label': '0.2%LFS/BST', 'ctrl_label': 'Bi0.3Sb1.7Te3 matrix',
        'nominal_composition': 'Bi0.3Sb1.7Te3 + 0.2 wt% La(Fe0.92Co0.08)11.9Si1.1',
        'synthesis_process': 'SPS', 'T_max_K': '380.0', 'zT_max': '1.11', 'zT_300K': '0.89', 'T_rt_K': '300.0',
        'ctrl_T_max_K': '400.0', 'ctrl_zT_max': '1.00', 'ctrl_zT_300K': '0.78',
        'T_start_K': '300.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '440.0', 'S_max_uVK': '196.0',
        'S_300K_uVK': '165.57', 'sigma_300K_Scm': '1554.0', 'kappa_300K_WmK': '1.44',
        'carrier_conc_300K': '3.60', 'mu_H_300K': '270.39',
        'anisotropy_axis_status': '明确同轴匹配 (面内方向测试全参数)',
        'data_source_type': '原文表格或正文直接给出',
        'physical_mechanism_of_shift': 'LFS与BST界面反应生成Te空位适度降低空穴浓度(3.65→3.60×10^19)并提高迁移率(260.6→270.4)和塞贝克系数，同时界面散射降低晶格热导，使峰值温度由400 K左移至380 K且zT_300K由0.78升至0.89。',
        'device_note': '两腿制冷器件(I=1.4 A)实测ΔT=18.6 K(冷端降ΔTc=4.9 K，较基体3.1 K提升58%)',
        'verification_status': 'Crossref_Verified+Fulltext_PDF_Audited'
    },
    '10.1016/j.jmat.2021.03.003': {
        'sample_label': 'Bi0.5Sb1.46Ni0.04Te3', 'ctrl_label': 'Bi0.5Sb1.5Te3',
        'nominal_composition': 'Bi0.5Sb1.46Ni0.04Te3', 'synthesis_process': 'SPS',
        'T_max_K': '433.0', 'zT_max': '1.38', 'zT_300K': '0.82', 'T_rt_K': '313.0',
        'ctrl_T_max_K': '323.0', 'ctrl_zT_max': '1.09', 'ctrl_zT_300K': '1.05',
        'T_start_K': '313.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '463.0', 'S_max_uVK': '170.0',
        'S_300K_uVK': '130.0', 'sigma_300K_Scm': '2350.0', 'kappa_300K_WmK': '1.50',
        'carrier_conc_300K': '3.80', 'mu_H_300K': '395.0',
        'anisotropy_axis_status': '未报告测试方向',
        'data_source_type': '原文表格或正文直接给出',
        'physical_mechanism_of_shift': 'Ni替位Sb受主掺杂将空穴浓度由0.7×10^19大幅推升至3.8×10^19 cm^-3，强烈抑制高温本征激发使T(Smax)由343 K移至463 K、zT峰值由323 K右移+110 K至433 K(1.38)，但近室温zT(313 K)由1.05反降至0.82。',
        'device_note': '300–503 K平均zT~1.1(vs基体0.51)；原文固定L=1.60e-8存在明显简并偏低风险',
        'verification_status': 'Crossref_Verified+Fulltext_PDF_Audited'
    },
    '10.1016/j.jmat.2025.101090': {
        'sample_label': 'MA+SPS pristine Bi0.3Sb1.7Te3', 'ctrl_label': 'MA+SPS pristine Bi0.5Sb1.5Te3',
        'nominal_composition': 'Bi0.3Sb1.7Te3', 'synthesis_process': 'MA+SPS',
        'T_max_K': '373.0', 'zT_max': '1.29', 'zT_300K': '1.16', 'T_rt_K': '300.0',
        'ctrl_T_max_K': '300.0', 'ctrl_zT_max': '1.04', 'ctrl_zT_300K': '1.04',
        'T_start_K': '300.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '425.0', 'S_max_uVK': '218.0',
        'S_300K_uVK': '195.0', 'sigma_300K_Scm': '1200.0', 'kappa_300K_WmK': '1.18',
        'carrier_conc_300K': '2.93', 'mu_H_300K': '251.9',
        'anisotropy_axis_status': '明确同轴匹配 (平行压轴 ∥)',
        'data_source_type': '原文表格或正文直接给出',
        'physical_mechanism_of_shift': '低温MA+SPS抑制空位与反位缺陷并将Bi含量由0.5降至0.3（增大带隙且将nH由1.07调至2.93×10^19），抑制双极热导使峰值从300 K(1.04)上移至373 K(1.29)同时300 K zT抬升至1.16(300–473 K平均zT=1.21)。',
        'device_note': '7对Peltier制冷模块在Th=300 K下实测最大制冷温差ΔTmax > 70 K（配对n型Mg3SbBi发电模块亦测试）',
        'verification_status': 'Crossref_Verified+Fulltext_PDF_Audited'
    },
    '10.1016/j.jmrt.2021.12.096': {
        'sample_label': '5m-GNS/Bi0.4Sb1.6Te3', 'ctrl_label': 'Pristine Bi0.4Sb1.6Te3',
        'nominal_composition': 'Bi0.4Sb1.6Te3 + 0.05 wt% GNS', 'synthesis_process': 'BM+SPS',
        'T_max_K': '325.0', 'zT_max': '0.801', 'zT_300K': '0.78', 'T_rt_K': '300.0',
        'ctrl_T_max_K': '325.0', 'ctrl_zT_max': '0.48', 'ctrl_zT_300K': '0.47',
        'T_start_K': '300.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '325.0', 'S_max_uVK': '227.0',
        'S_300K_uVK': '224.5', 'sigma_300K_Scm': '344.0', 'kappa_300K_WmK': '0.723',
        'anisotropy_axis_status': '未报告测试方向',
        'data_source_type': '原文表格或正文直接给出',
        'physical_mechanism_of_shift': '球磨最后5分钟加入单层石墨烯维持2D完整结构，提高电导率(231→344 S/cm)并降低热导率(0.85→0.723 W/mK)，使峰值ZT在近室温325 K由0.48提升至0.801（注：正文称测温323–423 K而图6横轴绘300–400 K）。',
        'verification_status': 'Crossref_Verified+Fulltext_PDF_Audited'
    },
    '10.1039/d4ta03062a': {
        'sample_label': 'BO-optimized 3D-printed Bi0.4Sb1.6Te3 + 8 wt% Te', 'ctrl_label': 'Unoptimized printed ink',
        'nominal_composition': 'Bi0.4Sb1.6Te3 + 8 wt% Te', 'synthesis_process': '3D Extrusion Printing + Sintering',
        'T_max_K': '300.0', 'zT_max': '1.30', 'zT_300K': '1.30', 'T_rt_K': '300.0',
        'T_start_K': '293.0', 'left_boundary_censored': 'True',
        'T_Smax_K': '343.0', 'S_max_uVK': '259.0',
        'S_300K_uVK': '250.0', 'sigma_300K_Scm': '475.0', 'kappa_300K_WmK': '0.68',
        'anisotropy_axis_status': '明确同轴匹配 (面内方向，Angstrom热导匹配打印方向)',
        'data_source_type': '原文表格或正文直接给出',
        'physical_mechanism_of_shift': '贝叶斯优化墨水配方与打印参数使过量8 wt% Te烧结后孔隙率降至5.43%并保留低热导0.68 W/mK与高功率因子30 μW/cmK^2，室温zT达1.30（功率因子自20°C起单调下降，左边界截断）。',
        'verification_status': 'Crossref_Verified+Fulltext_PDF_Audited'
    },
    # 10 local-PDF milestones deep audit updates
    '10.1126/science.1156446': {
        'T_max_K': '373.0', 'zT_max': '1.40', 'zT_300K': '1.20', 'T_rt_K': '298.0',
        'ctrl_T_max_K': '323.0', 'ctrl_zT_max': '1.02', 'ctrl_zT_300K': '1.00',
        'T_start_K': '298.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '448.0', 'S_max_uVK': '218.0',
        'anisotropy_axis_status': '明确同轴匹配 (各向同性)',
        'verification_status': 'Crossref_Verified+Milestone_Visual_Audited'
    },
    '10.1021/nl8009928': {
        'T_max_K': '373.0', 'zT_max': '1.30', 'zT_300K': '1.15', 'T_rt_K': '298.0',
        'ctrl_T_max_K': '323.0', 'ctrl_zT_max': '1.02', 'ctrl_zT_300K': '1.00',
        'T_start_K': '298.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '448.0', 'S_max_uVK': '216.0',
        'carrier_conc_300K': '2.90', 'mu_H_300K': '273.0',
        'anisotropy_axis_status': '明确同轴匹配 (各向同性)',
        'verification_status': 'Crossref_Verified+Milestone_Visual_Audited'
    },
    '10.1021/acsami.7b18451': {
        'T_max_K': '396.0', 'zT_max': '1.52', 'zT_300K': '1.35', 'T_rt_K': '300.0',
        'ctrl_T_max_K': '348.0', 'ctrl_zT_max': '1.06',
        'T_start_K': '300.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '420.0', 'S_max_uVK': '219.0',
        'S_300K_uVK': '198.0', 'sigma_300K_Scm': '1192.0', 'kappa_300K_WmK': '1.07',
        'carrier_conc_300K': '3.54', 'mu_H_300K': '210.0',
        'anisotropy_axis_status': '明确同轴匹配 (垂直压轴 ⊥)',
        'verification_status': 'Crossref_Verified+Milestone_Visual_Audited'
    },
    '10.1002/advs.202200432': {
        'T_max_K': '473.15', 'zT_max': '1.006', 'zT_300K': '0.625', 'T_rt_K': '303.15',
        'ctrl_T_max_K': '348.15', 'ctrl_zT_max': '1.28', 'ctrl_zT_300K': '1.17',
        'T_start_K': '303.15', 'left_boundary_censored': 'False',
        'T_Smax_K': '473.15', 'S_max_uVK': '185.0',
        'anisotropy_axis_status': '明确同轴匹配 (垂直压轴 ⊥)',
        'verification_status': 'Crossref_Verified+Milestone_Visual_Audited'
    },
    '10.1038/s41467-025-62611-2': {
        'T_max_K': '375.0', 'zT_max': '1.97', 'zT_300K': '1.673', 'T_rt_K': '300.0',
        'ctrl_T_max_K': '325.0', 'ctrl_zT_max': '1.07', 'ctrl_zT_300K': '1.05',
        'T_start_K': '300.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '375.0', 'S_max_uVK': '209.0',
        'S_300K_uVK': '188.0', 'sigma_300K_Scm': '1389.0',
        'carrier_conc_300K': '2.42', 'mu_H_300K': '358.62',
        'verification_status': 'Crossref_Verified+Milestone_Visual_Audited'
    },
    '10.1039/c0ee00012d': {
        'T_max_K': '300.0', 'zT_max': '1.32', 'zT_300K': '1.32', 'T_rt_K': '300.0',
        'ctrl_T_max_K': '300.0', 'ctrl_zT_max': '0.90', 'ctrl_zT_300K': '0.90',
        'T_start_K': '300.0', 'left_boundary_censored': 'True',
        'T_Smax_K': '', 'S_max_uVK': '',  # monotonically decreasing from 300 K -> no interior S(T) peak!
        'S_300K_uVK': '247.0', 'carrier_conc_300K': '3.00', 'mu_H_300K': '84.9',
        'anisotropy_axis_status': '明确同轴匹配 (各向同性，极图验证弱织构F=0.24)',
        'verification_status': 'Crossref_Verified+Milestone_Visual_Audited'
    },
    '10.1126/science.aaa4166': {
        'T_max_K': '320.0', 'zT_max': '1.86', 'zT_300K': '1.72', 'T_rt_K': '300.0',
        'ctrl_T_max_K': '340.0', 'ctrl_zT_max': '1.25',
        'T_start_K': '300.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '360.0', 'S_max_uVK': '248.0',
        'S_300K_uVK': '235.0', 'sigma_300K_Scm': '705.0', 'kappa_300K_WmK': '0.68',
        'device_note': '127对Peltier制冷模块(配n型1wt%SbI3-Bi2Te2.7Se0.3铸锭)在Th=300 K下实测ΔTmax=81 K(商业基线70 K)',
        'verification_status': 'Crossref_Verified+Milestone_Visual_Audited'
    },
    '10.1039/c9ee02044f': {
        'T_max_K': '316.0', 'zT_max': '1.10', 'zT_300K': '1.04', 'T_rt_K': '300.0',
        'ctrl_T_max_K': '415.0', 'ctrl_zT_max': '0.72',
        'T_start_K': '300.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '345.0', 'S_max_uVK': '199.0',
        'S_300K_uVK': '192.0', 'sigma_300K_Scm': '1180.0',
        'carrier_conc_300K': '3.20', 'mu_H_300K': '233.5',
        'anisotropy_axis_status': '明确同轴匹配 (平行打印生长轴 ∥BD)',
        'device_note': '28对SLM微模块ΔTmax=61.78 K; 127对退火SLM宏模块ΔTmax=64.81 K (Th=300 K)',
        'verification_status': 'Crossref_Verified+Milestone_Visual_Audited'
    },
    '10.1016/j.isci.2020.101340': {
        'sample_label': 'Type (I)-p (RT-anchored)', 'ctrl_label': 'Type (II)-p (mid-T plateau)',
        'T_max_K': '323.0', 'zT_max': '1.30', 'zT_300K': '1.28', 'T_rt_K': '298.0',
        'ctrl_T_max_K': '348.0', 'ctrl_zT_max': '1.25', 'ctrl_zT_300K': '1.21',
        'T_start_K': '298.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '323.0', 'S_max_uVK': '260.0',
        'S_300K_uVK': '255.0', 'sigma_300K_Scm': '510.0', 'kappa_300K_WmK': '0.77',
        'anisotropy_axis_status': '明确同轴匹配 (各向同性，⊥/∥差<5%)',
        'data_source_type': '全曲线数字化读取',
        'physical_mechanism_of_shift': '低掺杂Type(I)-p降低载流子浓度将Seebeck与zT峰值锚定在323 K(zT_298K=1.28, κ=0.77 W/mK)，而重掺Type(II)-p将峰温右移至348 K并在300–423 K形成1.2平台(zTavg=1.08)。',
        'device_note': '18对Type(II)发电模块在ΔT=230 K下实测效率8%',
        'verification_status': 'Crossref_Verified+Milestone_Visual_Audited'
    },
    '10.3390/en13174524': {
        'T_max_K': '298.0', 'zT_max': '1.20', 'zT_300K': '1.20', 'T_rt_K': '298.0',
        'ctrl_T_max_K': '348.0', 'ctrl_zT_max': '1.04', 'ctrl_zT_300K': '0.98',
        'T_start_K': '298.0', 'left_boundary_censored': 'True',
        'T_Smax_K': '373.0', 'S_max_uVK': '223.0',
        'S_300K_uVK': '205.0', 'sigma_300K_Scm': '760.0', 'kappa_300K_WmK': '0.77',
        'verification_status': 'Crossref_Verified+Milestone_Visual_Audited'
    },
    '10.1021/acsami.5c01688': {
        'T_max_K': '343.0', 'zT_max': '1.11', 'zT_300K': '1.03', 'T_rt_K': '298.0',
        'ctrl_T_max_K': '393.0', 'ctrl_zT_max': '0.94', 'ctrl_zT_300K': '0.72',
        'T_start_K': '298.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '363.0', 'S_max_uVK': '228.0',
        'S_300K_uVK': '212.0', 'sigma_300K_Scm': '1000.0', 'kappa_300K_WmK': '1.44',
        'carrier_conc_300K': '2.80', 'mu_H_300K': '230.6',
        'anisotropy_axis_status': '明确同轴匹配 (平行生长轴 ∥)',
        'verification_status': 'Crossref_Verified+Milestone_Visual_Audited'
    },
    # Horio 2004 early-era update
    '10.2320/matertrans.45.3309': {
        'T_max_K': '300.0', 'zT_max': '1.00', 'zT_300K': '1.00', 'T_rt_K': '300.0',
        'T_start_K': '300.0', 'left_boundary_censored': 'True',
        'anisotropy_axis_status': '明确同轴匹配 (平行压轴 ∥)',
        'verification_status': 'Crossref_Verified+Fulltext_PDF_Audited'
    },
}

updated_existing = 0
for r in db_rows:
    d = r['doi'].strip().lower()
    if d in VISUAL_UPDATES:
        for k, v in VISUAL_UPDATES[d].items():
            if v != '' or k in ('T_Smax_K', 'S_max_uVK'):
                r[k] = v
        set_ratio_and_delta(r)
        updated_existing += 1

print(f"Updated {updated_existing} existing DB rows with visual PDF / milestone verification.")

# 3. Append new records: early-era verified (Navratil 1996, Jiang 2005) + C2 modern pool + A_sd_bulk
existing_db_dois = {r['doi'].strip().lower() for r in db_rows if r.get('doi')}
next_id = max(int(re.search(r'(\d+)', r['record_id']).group(1)) for r in db_rows if re.search(r'(\d+)', r.get('record_id',''))) + 1

def make_row(doi, overrides):
    global next_id
    d = doi.strip().lower()
    pr = pool_by_doi.get(d, {})
    r = {c: '' for c in db_cols}
    r['record_id'] = f"RT-{next_id:03d}"
    next_id += 1
    r['doi'] = d
    r['first_author'] = pr.get('first_author', '')
    r['year'] = pr.get('year', '')
    r['journal'] = pr.get('journal', '')
    r['publisher'] = pr.get('publisher', '')
    r['title'] = pr.get('title', '')
    r['period_era'] = pr.get('period_era', '')
    r['material_type'] = overrides.get('material_type') or pr.get('material_type') or 'p-BST 主表'
    for k, v in overrides.items():
        if k in db_cols and v is not None:
            r[k] = str(v)
    set_ratio_and_delta(r)
    return r

new_rows = []
# Navratil 1996 (1980-1999 classic cold-pressed vs ingot baseline, 100-400 K!)
if '10.1016/s0025-5408(96)00149-3' not in existing_db_dois:
    new_rows.append(make_row('10.1016/s0025-5408(96)00149-3', {
        'material_type': 'p-BST 主表',
        'sample_label': 'Cold-pressed Sb1.53Bi0.47Te3 (130-300 μm)',
        'ctrl_label': 'Melt-grown bulk Sb1.51Bi0.49Te3 ingot',
        'nominal_composition': 'Bi0.47Sb1.53Te3', 'bi_sb_ratio': '0.47:1.53',
        'synthesis_process': 'Cold Pressing + Sintering',
        'modification_strategy': '粉末冶金冷压诱发类施主效应降低过剩空穴浓度并优化Bi/Sb化学计量比',
        'T_max_K': '320.0', 'zT_max': '0.96', 'zT_300K': '0.936', 'T_rt_K': '300.0',
        'ctrl_T_max_K': '350.0', 'ctrl_zT_max': '0.67', 'ctrl_zT_300K': '0.55',
        'T_start_K': '100.0', 'left_boundary_censored': 'False',
        'S_300K_uVK': '174.0', 'sigma_300K_Scm': '1090.0',
        'anisotropy_axis_status': '未报告测试方向 (改进Harman法直测Z)',
        'data_source_type': '全曲线数字化读取',
        'physical_mechanism_of_shift': '100–400 K改进Harman直测表明研磨冷压产生的类施主效应抑制过剩空穴，将最优Z峰由铸锭约350 K左移至室温295–300 K（Z=3.12×10^-3 K^-1, zT300K=0.936, zTmax≈0.96@320 K）。',
        'verification_status': 'Crossref_Verified+Fulltext_PDF_Audited'
    }))
    existing_db_dois.add('10.1016/s0025-5408(96)00149-3')

# Jiang 2005 (2000-2007 classic ZM Bi:Sb stoichiometric sweep, 300-500 K!)
if '10.1016/j.jcrysgro.2004.12.144' not in existing_db_dois:
    new_rows.append(make_row('10.1016/j.jcrysgro.2004.12.144', {
        'material_type': 'p-BST 主表',
        'sample_label': 'ZM (Bi2Te3)0.24(Sb2Te3)0.76 + 3 wt% Te',
        'ctrl_label': 'ZM (Bi2Te3)0.16(Sb2Te3)0.84',
        'nominal_composition': 'Bi0.48Sb1.52Te3 + 3 wt% Te', 'bi_sb_ratio': '0.48:1.52',
        'synthesis_process': 'ZM',
        'modification_strategy': 'Bi2Te3/Sb2Te3化学计量比与过量Te调控降低反位缺陷空穴浓度',
        'T_max_K': '350.0', 'zT_max': '1.14', 'zT_300K': '1.00', 'T_rt_K': '300.0',
        'ctrl_T_max_K': '400.0', 'ctrl_zT_max': '0.99', 'ctrl_zT_300K': '0.78',
        'T_start_K': '300.0', 'left_boundary_censored': 'False',
        'T_Smax_K': '375.0', 'S_max_uVK': '235.0',
        'S_300K_uVK': '218.0', 'sigma_300K_Scm': '1050.0', 'kappa_300K_WmK': '1.48',
        'carrier_conc_300K': '0.48', 'mu_H_300K': '1560.0',
        'anisotropy_axis_status': '明确同轴匹配 (平行生长轴 ∥)',
        'data_source_type': '全曲线数字化读取',
        'physical_mechanism_of_shift': '提高Bi2Te3固溶比例(x=0.16→0.24)并加3 wt% Te抑制Sb_Te反位缺陷降低空穴浓度，将峰值ZT由400 K(0.99)左移至350 K(1.14)并把300 K ZT由0.78提至1.00，原文明确指出利于近室温Peltier制冷。',
        'verification_status': 'Crossref_Verified+Fulltext_PDF_Audited'
    }))
    existing_db_dois.add('10.1016/j.jcrysgro.2004.12.144')

# Append C2 modern pool + A_sd_bulk quantitative entries (must have at least zT_max or zT_300K or T_max_K)
def ingest_subagent_list(items, tag):
    cnt = 0
    for it in items:
        if not it.get('include'):
            continue
        d = it['doi'].strip().lower()
        if d in existing_db_dois:
            continue
        if it.get('zT_max') is None and it.get('zT_300K') is None:
            continue
        ov = {
            'material_type': it.get('material_type') or 'p-BST 主表',
            'sample_label': it.get('sample_label') or '',
            'ctrl_label': it.get('ctrl_label') or '',
            'nominal_composition': it.get('nominal_composition') or '',
            'synthesis_process': it.get('synthesis_process') or '',
            'modification_strategy': it.get('modification_strategy') or '',
            'T_max_K': it.get('T_max_K'),
            'zT_max': it.get('zT_max'),
            'zT_300K': it.get('zT_300K'),
            'T_rt_K': it.get('T_rt_K'),
            'ctrl_T_max_K': it.get('ctrl_T_max_K'),
            'ctrl_zT_max': it.get('ctrl_zT_max'),
            'ctrl_zT_300K': it.get('ctrl_zT_300K'),
            'T_start_K': it.get('T_start_K'),
            'left_boundary_censored': it.get('left_boundary_censored'),
            'T_Smax_K': it.get('T_Smax_K'),
            'S_max_uVK': it.get('S_max_uVK'),
            'S_300K_uVK': it.get('S_300K_uVK'),
            'sigma_300K_Scm': it.get('sigma_300K_Scm'),
            'kappa_300K_WmK': it.get('kappa_300K_WmK'),
            'carrier_conc_300K': it.get('carrier_conc_300K'),
            'anisotropy_axis_status': it.get('anisotropy_axis_status') or '未报告测试方向',
            'data_source_type': '原文表格或正文直接给出',
            'physical_mechanism_of_shift': it.get('physical_mechanism_of_shift') or '',
            'device_note': it.get('device_note') or '',
            'verification_status': f'Crossref_Verified+{tag}_Fulltext'
        }
        new_rows.append(make_row(d, ov))
        existing_db_dois.add(d)
        cnt += 1
    return cnt

c2_added = ingest_subagent_list(c2_data, 'Pool_LocalPDF')
a_added = ingest_subagent_list(a_data, 'Zotero_SD_PDF')
db_rows.extend(new_rows)

with open(DB_CSV, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=db_cols)
    w.writeheader()
    w.writerows(db_rows)

print(f"DB expanded: +2 early-era + {c2_added} C2_pool + {a_added} SD_new = +{len(new_rows)} rows -> TOTAL {len(db_rows)} rows across {len({r['doi'].strip().lower() for r in db_rows if r.get('doi')})} unique DOIs.")
