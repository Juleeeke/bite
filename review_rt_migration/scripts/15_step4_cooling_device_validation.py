#!/usr/bin/env python3
"""
Step 4 (Revised Exact Harmonic p-n Coupling Edition):
- Uses the EXACT harmonic matched-geometry p-n coupling formula consistent with |S_p| = |S_n|:
      (zT)_pair = 4 / (1/sqrt(zT_p) + 1/sqrt(zT_n))^2
- Self-consistently solves the quadratic adiabatic ceiling from hot-side T_h:
      T_h - T_c = 0.5 * Z_couple * T_c^2, with Z_couple = (zT)_pair / ((T_h + T_c)/2).
- Primary-PDF-verified device table:
  * Jin 2024 fixed to 0.50 mol% CsPbI3/Bi0.4Sb1.6Te3 (T_max = 398 K, zT_298K = 1.28, zT_347K = 1.47)
  * Zhao 2025 updated to exact verbatim 70.4 K @ 300 K, 78.7 K @ 325 K, 86.4 K @ 350 K
  * Qiu 2019 macro n-legs corrected to ZM Bi2Te2.7Se0.3 (micro remains SPS Bi2Te2.7Se0.3)
  * Li 2024 127-pair macro TEC added (Cu0.01Bi2Te2.7Se0.3 textured n-leg + comm. p-BST:
    65.0 K @ 300 K, 83.4 K @ 350 K)
- Single-point 300 K sensitivity scenarios (cooling_counterfactual_simulation.csv) explicitly
  include BOTH high-RT-zT right-shifted cases (Shin 2018 at 396 K, Jin 2024 at 398 K, Zhou 2025 at 375 K)
  and RT-anchored cases, demonstrating sensitivity to near-RT zT_300K and n-leg matching rather than
  claiming static 300 K inputs isolate a pure peak-temperature shift effect.
Outputs:
  review_rt_migration/data/device_cooling_validation.csv
  review_rt_migration/data/cooling_counterfactual_simulation.csv
"""
import csv, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import physics_lib as pl

RT_DIR = Path(__file__).resolve().parents[1]
RT_DATA = RT_DIR / 'data'
OUT_DEV = RT_DATA / 'device_cooling_validation.csv'
OUT_SIM = RT_DATA / 'cooling_counterfactual_simulation.csv'

DEVICES = [
    {
        'study': 'Kim et al. (2015) Science (Te-MS)', 'doi': '10.1126/science.aaa4166',
        'scale': 'Macro (127-pair)', 'T_h_K': 300.0, 'dT_max_exp_K': 81.0,
        'p_leg': 'Te-MS Bi0.5Sb1.5Te3 (Tmax=320 K; mat. axis unverified)', 'zT_p_rt': 1.72, 'T_max_p_K': 320.0,
        'n_leg': '1 wt% SbI3-doped Bi2Te2.7Se0.3 ingot', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Fig. 1E verbatim Th=300 K; co-axial 127-pair module proof; material-level axis unreported'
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
        'note': 'Table 2 Micro-1#: SPS n-leg (differs from Macro ZM n-leg); R=2.22 Ohm'
    },
    {
        'study': 'Qiu et al. (2019) EES (Macro-SLM)', 'doi': '10.1039/c9ee02044f',
        'scale': 'Macro (127-pair, 40×40 mm²)', 'T_h_K': 300.0, 'dT_max_exp_K': 64.81,
        'p_leg': 'SLM Annealed ||BD Bi0.4Sb1.6Te3', 'zT_p_rt': 1.04, 'T_max_p_K': 316.0,
        'n_leg': 'ZM n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Table 2 Macro-2#: ZM n-leg; R=1.70 Ohm; outperforms ZM/ZM ref (63.12 K)'
    },
    {
        'study': 'Qiu et al. (2019) EES (Macro-ZM Ref)', 'doi': '10.1039/c9ee02044f',
        'scale': 'Macro (127-pair, 40×40 mm²)', 'T_h_K': 300.0, 'dT_max_exp_K': 63.12,
        'p_leg': 'Commercial ZM Bi0.4Sb1.6Te3', 'zT_p_rt': 0.98, 'T_max_p_K': 320.0,
        'n_leg': 'ZM n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Table 2 Macro-1#: ZM p-leg & ZM n-leg reference; R=2.04 Ohm'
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
        'p_leg': '0.50 mol% CsPbI3/Bi0.4Sb1.6Te3', 'zT_p_rt': 1.28, 'T_max_p_K': 398.0,
        'n_leg': 'Commercial n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'p.13933 & Fig. 7d verbatim: right-shifted p-leg (Tmax=398 K, zT_298K=1.28) still improves module dTmax by +30% over pristine'
    },
    {
        'study': 'Jin et al. (2024) ACS Nano (Th=347 K)', 'doi': '10.1021/acsnano.4c03926',
        'scale': 'Compact (7-pair, 10×10 mm²)', 'T_h_K': 347.0, 'dT_max_exp_K': 81.0,
        'p_leg': '0.50 mol% CsPbI3/Bi0.4Sb1.6Te3', 'zT_p_rt': 1.47, 'T_max_p_K': 398.0,
        'n_leg': 'Commercial n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'Same 7-pair cooler at elevated Th=347 K (zT_p~1.47 at 347 K; Tmax=398 K)'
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
        'study': 'Li et al. (2024) Sci. Bull. (Th=300 K)', 'doi': '10.1016/j.scib.2024.04.034',
        'scale': 'Macro (127-pair, 40×40 mm²)', 'T_h_K': 300.0, 'dT_max_exp_K': 65.0,
        'p_leg': 'Commercial p-type (Bi,Sb)2Te3', 'zT_p_rt': 1.00, 'T_max_p_K': 320.0,
        'n_leg': '2-step HD Cu0.01Bi2Te2.7Se0.3 (zT_300K=1.14)', 'zT_n_lo': 1.10, 'zT_n_mid': 1.14, 'zT_n_hi': 1.18,
        'n_leg_source': 'paper_reported_n_leg_exact',
        'note': 'Sec. 3.6 verbatim: 127-pair macro TEC (R=2.67 Ohm vs 2.0 Ohm comm. ref 64.3 K) at Th=300 K'
    },
    {
        'study': 'Li et al. (2024) Sci. Bull. (Th=350 K)', 'doi': '10.1016/j.scib.2024.04.034',
        'scale': 'Macro (127-pair, 40×40 mm²)', 'T_h_K': 350.0, 'dT_max_exp_K': 83.4,
        'p_leg': 'Commercial p-type (Bi,Sb)2Te3', 'zT_p_rt': 1.00, 'T_max_p_K': 320.0,
        'n_leg': '2-step HD Cu0.01Bi2Te2.7Se0.3 (zT_350K=1.25)', 'zT_n_lo': 1.20, 'zT_n_mid': 1.25, 'zT_n_hi': 1.27,
        'n_leg_source': 'paper_reported_n_leg_exact',
        'note': 'Sec. 3.6 verbatim: same 127-pair macro TEC at elevated Th=350 K (70.9 K at Th=320 K)'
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
        'study': 'Zhao et al. (2025) JMat (Th=300 K)', 'doi': '10.1016/j.jmat.2025.101090',
        'scale': 'Compact (7-pair)', 'T_h_K': 300.0, 'dT_max_exp_K': 70.4,
        'p_leg': 'MA+SPS pristine Bi0.3Sb1.7Te3 (zT300=1.16)', 'zT_p_rt': 1.16, 'T_max_p_K': 373.0,
        'n_leg': 'Commercial n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'p.7 verbatim: 70.4 K @ Th=300 K (high-strength Bi0.3Sb1.7Te3 with Tmax=373 K)'
    },
    {
        'study': 'Zhao et al. (2025) JMat (Th=325 K)', 'doi': '10.1016/j.jmat.2025.101090',
        'scale': 'Compact (7-pair)', 'T_h_K': 325.0, 'dT_max_exp_K': 78.7,
        'p_leg': 'MA+SPS pristine Bi0.3Sb1.7Te3 (zT325=1.24)', 'zT_p_rt': 1.24, 'T_max_p_K': 373.0,
        'n_leg': 'Commercial n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'p.7 verbatim: 78.7 K @ Th=325 K'
    },
    {
        'study': 'Zhao et al. (2025) JMat (Th=350 K)', 'doi': '10.1016/j.jmat.2025.101090',
        'scale': 'Compact (7-pair)', 'T_h_K': 350.0, 'dT_max_exp_K': 86.4,
        'p_leg': 'MA+SPS pristine Bi0.3Sb1.7Te3 (zT350=1.28)', 'zT_p_rt': 1.28, 'T_max_p_K': 373.0,
        'n_leg': 'Commercial n-type Bi2Te2.7Se0.3', 'zT_n_lo': 0.70, 'zT_n_mid': 0.80, 'zT_n_hi': 0.90,
        'n_leg_source': 'commercial_nBTS_sensitivity_0.70_0.90',
        'note': 'p.7 verbatim: 86.4 K @ Th=350 K'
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

# Static 300 K sensitivity scenarios (strictly evaluates sensitivity to near-RT zT_p and zT_n;
# explicitly includes BOTH low-RT-zT and high-RT-zT right-shifted cases alongside RT-anchored alloys!)
CASES = [
    ('Right-Shifted (Low RT zT)', 'Qin 2022 Nanotwin (δ=-0.03)', '10.1002/advs.202200432', 473.2, 1.006, 0.610),
    ('Right-Shifted (Low RT zT)', 'Bano 2021 Ni-doped BST (313 K)', '10.1016/j.jmat.2021.03.003', 433.0, 1.380, 0.720),
    ('Right-Shifted (Low RT zT)', 'Xing 2021 0.2%LFS/BST', '10.1016/j.jmat.2021.02.013', 380.0, 1.110, 0.890),
    ('Right-Shifted (High RT zT)', 'Poudel 2008 NC BiSbTe', '10.1126/science.1156446', 373.0, 1.400, 1.200),
    ('Right-Shifted (High RT zT)', 'Jin 2024 CsPbI3/BST (398 K)', '10.1021/acsnano.4c03926', 398.0, 1.500, 1.280),
    ('Right-Shifted (High RT zT)', 'Shin 2018 BST-8%FeTe2 (396 K)', '10.1021/acsami.7b18451', 396.0, 1.520, 1.350),
    ('Right-Shifted (High RT zT)', 'Zhou 2025 SGF-RM BST-1 (375 K)', '10.1038/s41467-025-62611-2', 375.0, 1.970, 1.673),
    ('RT-Anchored / Left-Shifted', 'Cao 2025 ZM + 3 wt% Te', '10.1021/acsami.5c01688', 343.0, 1.110, 0.930),
    ('RT-Anchored / Left-Shifted', 'Qiu 2019 SLM Annealed ||BD', '10.1039/c9ee02044f', 316.0, 1.100, 1.040),
    ('RT-Anchored / Left-Shifted', 'Nozariasbmarz 2020 Type(I)-p (LBC)', '10.1016/j.isci.2020.101340', 303.0, 1.320, 1.320),
    ('RT-Anchored / Left-Shifted', 'Shen 2010 Hot-forged (cross-axis*)', '10.1039/c0ee00012d', 300.0, 1.320, 1.320),
    ('RT-Anchored / Left-Shifted', 'Kim 2015 Te-MS (axis unverified*)', '10.1126/science.aaa4166', 320.0, 1.860, 1.720),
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

print(f"Wrote {OUT_DEV.name} ({len(dev_out)} experimental module tests) and {OUT_SIM.name} ({len(sim_rows)} sensitivity scenarios)")
for r in dev_out:
    if float(r['T_h_K']) <= 305:
        print(f"  {r['study']:42s} | Th={r['T_h_K']} | zTc={r['zT_couple_mid']} | exp={r['dT_max_exp_K']}K | ideal=[{r['dT_max_ideal_lo_K']},{r['dT_max_ideal_mid_K']},{r['dT_max_ideal_hi_K']}]K | ret={r['derating_ratio_mid_pct']}% [{r['derating_ratio_lo_bound_pct']}-{r['derating_ratio_hi_bound_pct']}%]")
