#!/usr/bin/env python3
"""
Step 4: Room-temperature Peltier cooling device p-n coupling & self-consistent cold-side audit.
- Uses p-n coupled dimensionless figure of merit Z_couple = ((sqrt(zT_p) + sqrt(zT_n))/2)^2
  (when n-leg zT_avg is unreported, brackets with commercial n-BTS sensitivity range zT_n in [0.70, 0.90], mid=0.80).
- Self-consistently solves the quadratic adiabatic limit from hot-side T_h:
    T_h - T_c = 0.5 * Z_couple * T_c^2,  with Z_couple = zT_couple / ((T_h + T_c)/2).
- Computes empirical derating ratio eta_dT = dT_max_exp / dT_max_ideal across [lo, mid, hi].
- Also outputs a controlled counterfactual cooling table comparing Right-Shifted (T_max ~ 400-473 K)
  vs RT-Anchored (T_max ~ 300-325 K) p-BST legs paired with identical commercial n-BTS (zT_n = 0.80) at T_h = 300 K.
Outputs:
  review_rt_migration/data/device_cooling_validation.csv
  review_rt_migration/data/cooling_counterfactual_simulation.csv
"""
import csv, math, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import physics_lib as pl

ROOT = Path('/Users/juleyau/code/综述')
RT_DATA = ROOT / 'review_rt_migration/data'
OUT_DEV = RT_DATA / 'device_cooling_validation.csv'
OUT_SIM = RT_DATA / 'cooling_counterfactual_simulation.csv'

# Verified experimental single-stage Peltier cooling modules (from v4_cooling_devices.csv + newly audited SD/local PDFs)
# Each entry cites exact primary-source T_h, dT_max_exp, p-leg near-RT zT_p, and n-leg zT_n (or commercial [0.70, 0.90] bracket)
DEVICES = [
    {
        'study': 'Kim et al. (2015) Science (Te-MS)', 'doi': '10.1126/science.aaa4166',
        'scale': 'Macro (127-pair)', 'T_h_K': 300.0, 'dT_max_exp_K': 81.0,
        'p_leg': 'Te-MS Bi0.5Sb1.5Te3 (Tmax=320 K)', 'zT_p_rt': 1.72, 'T_max_p_K': 320.0,
        'n_leg': '1 wt% SbI3-doped Bi2Te2.7Se0.3 ingot', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Fig. 1E verbatim Th=300 K; dislocation-array RT-anchored p-leg'
    },
    {
        'study': 'Kim et al. (2015) Commercial Ingot Ref', 'doi': '10.1126/science.aaa4166',
        'scale': 'Macro (127-pair)', 'T_h_K': 300.0, 'dT_max_exp_K': 70.0,
        'p_leg': 'Commercial ZM Bi0.5Sb1.5Te3 ingot', 'zT_p_rt': 1.00, 'T_max_p_K': 320.0,
        'n_leg': 'Commercial n-type Bi2Te2.7Se0.3 ingot', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Commercial Peltier baseline cited in Kim 2015 (64–72 K range, plotted 70 K)'
    },
    {
        'study': 'Qiu et al. (2019) EES (Micro-SLM)', 'doi': '10.1039/c9ee02044f',
        'scale': 'Micro (28-pair, 4×4 mm²)', 'T_h_K': 300.0, 'dT_max_exp_K': 61.78,
        'p_leg': 'SLM Annealed ||BD Bi0.4Sb1.6Te3', 'zT_p_rt': 1.04, 'T_max_p_K': 316.0,
        'n_leg': 'SPS n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Micro-module with higher contact/parasitic loss vs macro'
    },
    {
        'study': 'Qiu et al. (2019) EES (Macro-SLM)', 'doi': '10.1039/c9ee02044f',
        'scale': 'Macro (127-pair, 40×40 mm²)', 'T_h_K': 300.0, 'dT_max_exp_K': 64.81,
        'p_leg': 'SLM Annealed ||BD Bi0.4Sb1.6Te3', 'zT_p_rt': 1.04, 'T_max_p_K': 316.0,
        'n_leg': 'SPS n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Full-size annealed SLM module outperforming ZM reference (63.12 K)'
    },
    {
        'study': 'Qiu et al. (2019) EES (Macro-ZM Ref)', 'doi': '10.1039/c9ee02044f',
        'scale': 'Macro (127-pair, 40×40 mm²)', 'T_h_K': 300.0, 'dT_max_exp_K': 63.12,
        'p_leg': 'Commercial ZM Bi0.4Sb1.6Te3', 'zT_p_rt': 0.98, 'T_max_p_K': 320.0,
        'n_leg': 'SPS n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Commercial ZM reference module built under identical assembly'
    },
    {
        'study': 'Yang et al. (2022) Joule (Th=300 K)', 'doi': '10.1016/j.joule.2021.11.008',
        'scale': 'Compact (7-pair)', 'T_h_K': 300.0, 'dT_max_exp_K': 59.0,
        'p_leg': '(Sb0.75Bi0.25)2(Te0.97Se0.03)3', 'zT_p_rt': 1.05, 'T_max_p_K': 320.0,
        'n_leg': 'Mg3.2Bi1.4975Sb0.5Te0.0025', 'zT_n_lo': 0.70, 'zT_n_mid': 0.75, 'zT_n_hi': 0.85,
        'n_leg_source': 'paper_reported_Mg3Bi2_RT_range',
        'note': '7-pair module with Mg3Bi2-based n-leg; COP_max=8 at dT=5 K'
    },
    {
        'study': 'Yang et al. (2022) Joule (Th=350 K)', 'doi': '10.1016/j.joule.2021.11.008',
        'scale': 'Compact (7-pair)', 'T_h_K': 350.0, 'dT_max_exp_K': 76.0,
        'p_leg': '(Sb0.75Bi0.25)2(Te0.97Se0.03)3', 'zT_p_rt': 1.15, 'T_max_p_K': 320.0,
        'n_leg': 'Mg3.2Bi1.4975Sb0.5Te0.0025', 'zT_n_lo': 0.80, 'zT_n_mid': 0.90, 'zT_n_hi': 1.00,
        'n_leg_source': 'paper_reported_Mg3Bi2_350K_range',
        'note': 'Same 7-pair module operated at elevated hot-side Th=350 K'
    },
    {
        'study': 'Jin et al. (2024) ACS Nano (Th=298 K)', 'doi': '10.1021/acsnano.4c03926',
        'scale': 'Compact (7-pair, 10×10 mm²)', 'T_h_K': 298.0, 'dT_max_exp_K': 64.0,
        'p_leg': 'CsPbI3-modified Bi0.5Sb1.5Te3', 'zT_p_rt': 1.25, 'T_max_p_K': 348.0,
        'n_leg': 'Commercial n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': '7-pair compact cooler at Th=298 K'
    },
    {
        'study': 'Jin et al. (2024) ACS Nano (Th=347 K)', 'doi': '10.1021/acsnano.4c03926',
        'scale': 'Compact (7-pair, 10×10 mm²)', 'T_h_K': 347.0, 'dT_max_exp_K': 81.0,
        'p_leg': 'CsPbI3-modified Bi0.5Sb1.5Te3', 'zT_p_rt': 1.38, 'T_max_p_K': 348.0,
        'n_leg': 'Commercial n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Same 7-pair cooler at Th=347 K (closer to p-leg Tmax=348 K)'
    },
    {
        'study': 'Zhuang et al. (2024) NSR (Th=298 K)', 'doi': '10.1093/nsr/nwae329',
        'scale': 'Micro (18-pair, 2×2 mm²)', 'T_h_K': 298.0, 'dT_max_exp_K': 69.6,
        'p_leg': 'A-HF (Bi,Sb)2Te3 + nano-SiC + Te', 'zT_p_rt': 1.35, 'T_max_p_K': 348.0,
        'n_leg': 'Commercial n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'High-density micro-TEC at Th=298 K'
    },
    {
        'study': 'Zhuang et al. (2024) NSR (Th=323 K)', 'doi': '10.1093/nsr/nwae329',
        'scale': 'Micro (18-pair, 2×2 mm²)', 'T_h_K': 323.0, 'dT_max_exp_K': 79.3,
        'p_leg': 'A-HF (Bi,Sb)2Te3 + nano-SiC + Te', 'zT_p_rt': 1.45, 'T_max_p_K': 348.0,
        'n_leg': 'Commercial n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Same micro-TEC at Th=323 K'
    },
    {
        'study': 'Zhuang et al. (2024) NSR (Th=348 K)', 'doi': '10.1093/nsr/nwae329',
        'scale': 'Micro (18-pair, 2×2 mm²)', 'T_h_K': 348.0, 'dT_max_exp_K': 89.3,
        'p_leg': 'A-HF (Bi,Sb)2Te3 + nano-SiC + Te', 'zT_p_rt': 1.50, 'T_max_p_K': 348.0,
        'n_leg': 'Commercial n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Same micro-TEC at Th=348 K'
    },
    {
        'study': 'Liu et al. (2025) NSR (n-BTS+0.2%Cu)', 'doi': '10.1093/nsr/nwae448',
        'scale': 'Compact (7-pair)', 'T_h_K': 303.0, 'dT_max_exp_K': 70.1,
        'p_leg': 'Commercial p-type (Bi,Sb)2Te3', 'zT_p_rt': 1.00, 'T_max_p_K': 320.0,
        'n_leg': 'ZM Bi2(Te,Se)3 + 0.2% Cu (zT_RT=1.30)', 'zT_n_lo': 1.15, 'zT_n_mid': 1.25, 'zT_n_hi': 1.30,
        'n_leg_source': 'paper_reported_n_leg_exact',
        'note': 'High-zT n-leg paired with commercial p-BST confirms n-leg bottleneck relief'
    },
    {
        'study': 'Zhao et al. (2025) JMat (Defect-suppressed Bi0.3Sb1.7Te3)', 'doi': '10.1016/j.jmat.2025.101090',
        'scale': 'Compact (7-pair)', 'T_h_K': 300.0, 'dT_max_exp_K': 70.0,
        'p_leg': 'MA+SPS pristine Bi0.3Sb1.7Te3 (zT300=1.16)', 'zT_p_rt': 1.16, 'T_max_p_K': 373.0,
        'n_leg': 'Commercial n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Newly audited SD PDF: >70 K cooling at Th=300 K with high mechanical strength'
    },
    {
        'study': 'Li et al. (2026) Adv. Sci. (ZnSb-Se)', 'doi': '10.1002/advs.75529',
        'scale': 'Compact (7-pair, 10×10 mm²)', 'T_h_K': 303.0, 'dT_max_exp_K': 70.0,
        'p_leg': 'Bi0.4Sb1.6Te2.97Se0.04 + 0.15% ZnSb', 'zT_p_rt': 1.35, 'T_max_p_K': 353.0,
        'n_leg': 'Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': '7-pair multifunctional module; Qcmax=1.67 W, COP_max=6.5'
    },
]

dev_out = []
for d in DEVICES:
    Th = d['T_h_K']
    ztp = d['zT_p_rt']
    ztc_lo = pl.couple_zT_from_legs(ztp, d['zT_n_lo'])
    ztc_mid = pl.couple_zT_from_legs(ztp, d['zT_n_mid'])
    ztc_hi = pl.couple_zT_from_legs(ztp, d['zT_n_hi'])
    tc_lo, dt_lo, Z_lo = pl.solve_cooling_dT_max(Th, ztc_lo)
    tc_mid, dt_mid, Z_mid = pl.solve_cooling_dT_max(Th, ztc_mid)
    tc_hi, dt_hi, Z_hi = pl.solve_cooling_dT_max(Th, ztc_hi)
    # Single-p-leg naive bound (ONLY to show how much single-leg overestimates vs true p-n couple!)
    _, dt_p_only, _ = pl.solve_cooling_dT_max(Th, ztp)

    exp_dt = d['dT_max_exp_K']
    dev_out.append({
        'study': d['study'],
        'doi': d['doi'],
        'scale': d['scale'],
        'T_h_K': f"{Th:.1f}",
        'dT_max_exp_K': f"{exp_dt:.2f}",
        'T_c_exp_K': f"{Th - exp_dt:.2f}",
        'p_leg': d['p_leg'],
        'T_max_p_K': f"{d['T_max_p_K']:.1f}",
        'zT_p_near_Th': f"{ztp:.2f}",
        'n_leg': d['n_leg'],
        'n_leg_source': d['n_leg_source'],
        'zT_n_lo': f"{d['zT_n_lo']:.2f}",
        'zT_n_mid': f"{d['zT_n_mid']:.2f}",
        'zT_n_hi': f"{d['zT_n_hi']:.2f}",
        'zT_couple_lo': f"{ztc_lo:.4f}",
        'zT_couple_mid': f"{ztc_mid:.4f}",
        'zT_couple_hi': f"{ztc_hi:.4f}",
        'Z_couple_mid_1e3_perK': f"{Z_mid * 1e3:.3f}",
        'T_c_ideal_mid_K': f"{tc_mid:.2f}",
        'dT_max_ideal_lo_K': f"{dt_lo:.2f}",
        'dT_max_ideal_mid_K': f"{dt_mid:.2f}",
        'dT_max_ideal_hi_K': f"{dt_hi:.2f}",
        'dT_naive_p_only_K': f"{dt_p_only:.2f}",
        'derating_ratio_mid_pct': f"{100.0 * exp_dt / dt_mid:.1f}",
        'derating_ratio_lo_bound_pct': f"{100.0 * exp_dt / dt_hi:.1f}",
        'derating_ratio_hi_bound_pct': f"{100.0 * exp_dt / dt_lo:.1f}",
        'note': d['note']
    })

with open(OUT_DEV, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(dev_out[0].keys()))
    w.writeheader()
    w.writerows(dev_out)

# Controlled counterfactual comparison at T_h = 300 K with identical commercial n-BTS (zT_n = 0.80) and typical derating = 0.82
CASES = [
    ('Right-Shifted (High-T Peak)', 'Qin 2022 Nanotwin (δ=-0.03)', '10.1002/advs.202200432', 473.15, 1.006, 0.625),
    ('Right-Shifted (High-T Peak)', 'Bano 2021 Ni-doped BST', '10.1016/j.jmat.2021.03.003', 433.0, 1.38, 0.82),
    ('Right-Shifted (High-T Peak)', 'Xing 2021 0.2%LFS/BST', '10.1016/j.jmat.2021.02.013', 380.0, 1.11, 0.89),
    ('Mid-T Transition', 'Poudel 2008 NC BiSbTe', '10.1126/science.1156446', 373.0, 1.40, 1.20),
    ('Mid-T Transition', 'Shin 2018 BST-8%FeTe2', '10.1021/acsami.7b18451', 396.0, 1.52, 1.35),
    ('Mid-T Transition', 'Zhou 2025 SGF-RM BST-1', '10.1038/s41467-025-62611-2', 375.0, 1.97, 1.673),
    ('RT-Anchored / Left-Shifted', 'Cao 2025 ZM + 3 wt% Te', '10.1021/acsami.5c01688', 343.0, 1.11, 0.93),
    ('RT-Anchored / Left-Shifted', 'Qiu 2019 SLM Annealed ||BD', '10.1039/c9ee02044f', 316.0, 1.10, 1.04),
    ('RT-Anchored / Left-Shifted', 'Nozariasbmarz 2020 Type(I)-p', '10.1016/j.isci.2020.101340', 323.0, 1.30, 1.28),
    ('RT-Anchored / Left-Shifted', 'Shen 2010 Hot-forged BST-A', '10.1039/c0ee00012d', 300.0, 1.32, 1.32),
    ('RT-Anchored / Left-Shifted', 'Kim 2015 Te-MS Dislocation Array', '10.1126/science.aaa4166', 320.0, 1.86, 1.72),
]

sim_rows = []
for grp, name, doi, tmax, zmax, zrt in CASES:
    for ztn_label, ztn in [('commercial_n0.80', 0.80), ('advanced_n1.20', 1.20)]:
        ztc = pl.couple_zT_from_legs(zrt, ztn)
        tc, dt_ideal, Z = pl.solve_cooling_dT_max(300.0, ztc)
        sim_rows.append({
            'regime': grp, 'sample': name, 'doi': doi,
            'T_max_K': f"{tmax:.1f}", 'zT_max': f"{zmax:.3f}", 'zT_RT': f"{zrt:.3f}",
            'R_RT': f"{zrt / zmax:.3f}",
            'n_leg_scenario': ztn_label, 'zT_n': f"{ztn:.2f}",
            'zT_couple': f"{ztc:.4f}",
            'T_c_ideal_K': f"{tc:.2f}", 'dT_max_ideal_K': f"{dt_ideal:.2f}",
            'dT_practical_est_80pct_K': f"{0.80 * dt_ideal:.2f}",
        })

with open(OUT_SIM, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(sim_rows[0].keys()))
    w.writeheader()
    w.writerows(sim_rows)

print(f"Wrote {OUT_DEV.name} ({len(dev_out)} experimental modules) and {OUT_SIM.name} ({len(sim_rows)} counterfactual scenarios)")
for r in dev_out:
    if float(r['T_h_K']) <= 305:
        print(f"  {r['study']:45s} | Th={r['T_h_K']} | exp={r['dT_max_exp_K']}K | ideal=[{r['dT_max_ideal_lo_K']},{r['dT_max_ideal_mid_K']},{r['dT_max_ideal_hi_K']}]K | ret={r['derating_ratio_mid_pct']}%")
