# Supplementary Information

## From Peak $zT$ to Service-Ready Modules: Evaluating Gain Retention Across the Engineering Chain of p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ Bulk Thermoelectrics

---

## S1. Systematic Literature Search Strategy, Cohort Division, and OA Sampling Disclosure

### S1.1 Search Queries and Inclusion Criteria

Literature retrieval combined three complementary channels (last updated April 2026):

1. **Primary Archive Search (Web of Science / OpenAlex / Crossref):**
   - Query String A (bulk materials): `("Bi0.5Sb1.5Te3" OR "Bi0.4Sb1.6Te3" OR "BiSbTe" OR "(Bi,Sb)2Te3" OR "bismuth antimony telluride") AND ("thermoelectric") AND ("p-type" OR "figure of merit" OR "zT") NOT ("thin film" OR "flexible" OR "PEDOT" OR "wearable")`
   - Query String B (devices & interfaces): `("BiSbTe" OR "(Bi,Sb)2Te3" OR "bismuth telluride") AND ("thermoelectric module" OR "conversion efficiency" OR "Peltier" OR "diffusion barrier" OR "contact resistivity")`
   - Query String C (targeted gap closure): explicit retrieval of 2005–2014 melt-spinning/point-defect classics, 2023–2026 Gold Open-Access full-text articles via EuropePMC XML and OpenAlex API, first-principles DFT studies, n-type pairing studies, and tellurium techno-economic/sustainability assessments.

2. **Explicit Division of the 53-Study Core vs. 80-Study Expanded Bulk Registry:**
   - **53-study full-curve digitized core:** Full temperature curves of $(S, \sigma, \kappa_{\mathrm{tot}}, zT)$ were digitized for both control and modified specimens (verified within $\pm 5\%$ internal closure) and exclusively feed same-cohort RT/peak pairing ($n = 16$) and SPB/inelastic Lorenz recomputation ($n = 10$).
   - **27-study full-text expansion (total $N = 80$, 78 ambient-pressure bulk):** Verbatim scalar endpoints ($zT_{\max}, T_{\max}, zT_{\mathrm{avg}}$, axis) were extracted from full texts without full-curve $(S, \sigma, \kappa_{\mathrm{tot}})$ digitization for both curves; thus these 27 studies expand peak-$zT$ evolution, Evidence Tier stratification, and publisher coverage checks. Because these 27 additions derive predominantly from Gold Open-Access full texts, the expanded 80-study bulk cohort improves Wiley ($3 \to 11$) and Elsevier ($1 \to 4$) representation but still carries open-access sampling bias rather than representing a publisher-unbiased census.

### S1.2 Publisher Distribution Expansion (Table S1)

| Publisher | Full-Curve Digitized Core ($N = 53$) | Expanded Verified Bulk Cohort ($N = 80$) | Net Expansion |
| :--- | :---: | :---: | :---: |
| ACS | 16 (30.2%) | 17 (21.2%) | +1 |
| MDPI | 4 (7.5%) | 11 (13.8%) | +7 |
| RSC | 9 (17.0%) | 11 (13.8%) | +2 |
| Springer | 7 (13.2%) | 11 (13.8%) | +4 |
| Wiley | 3 (5.7%) | 11 (13.8%) | +8 |
| Elsevier | 1 (1.9%) | 4 (5.0%) | +3 |
| AAAS | 3 (5.7%) | 3 (3.8%) | +0 |
| Acta Phys. Sin. | 2 (3.8%) | 2 (2.5%) | +0 |
| Nature Portfolio | 2 (3.8%) | 2 (2.5%) | +0 |
| OAE | 2 (3.8%) | 2 (2.5%) | +0 |
| AIP | 1 (1.9%) | 1 (1.2%) | +0 |
| IOP | 1 (1.9%) | 1 (1.2%) | +0 |
| Oxford Univ Press | 0 (0.0%) | 1 (1.2%) | +1 |
| PAS | 1 (1.9%) | 1 (1.2%) | +0 |
| TUP/SciOpen | 1 (1.9%) | 1 (1.2%) | +0 |
| Taylor & Francis | 0 (0.0%) | 1 (1.2%) | +1 |
| **Total** | **53 (100.0%)** | **80 (100.0%)** | **+27** |

Across the **219 outer-ring references**, publisher distribution is broadly balanced: Elsevier (48, 21.9%), Wiley (44, 20.1%), ACS (25, 11.4%), Nature Portfolio (18, 8.2%), RSC (17, 7.8%), Springer (13, 6.0%), MDPI (12, 5.5%), AAAS (11, 5.0%), AIP (8, 3.7%), APS (7, 3.2%), OUP (3, 1.4%), IOP (3, 1.4%), and other publishers (10, 4.6%).

---

## S2. Full Measurement-Fidelity and RT/Peak Statistical Sensitivity Summary

| Cohort Specification | $n$ | Own-Peak Gain [BCa 95% CI] | Matched-RT Gain [BCa 95% CI] | Paired Ratio Gain [BCa 95% CI] | Peak $>$ RT Count | Paired Wilcoxon $p$ | $\Delta T_{\max}$ vs. Gap Spearman $\rho$ ($p$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Primary Tier 1 same-cohort** | **16** | **+23.14%** [+10.63%, +30.31%] | **+11.81%** [-5.95%, +22.58%] | **+10.13%** [+4.03%, +19.54%] | **12/16** | **0.0092** | **0.872** ($1.09\times 10^{-5}$) |
| Sensitivity 1: Excl. high-T nanotwin (Ref. [174]) | 15 | +27.22% [+21.59%, +33.59%] | +17.75% [+8.79%, +27.14%] | +8.04% [+2.78%, +16.59%] | 11/15 | 0.0181 | 0.856 ($4.68\times 10^{-5}$) |
| Sensitivity 2: Excl. 3 left-edge $300\;\mathrm{K}$ baselines (Refs. [155, 156, 175]) | 13 | +22.13% [+7.03%, +31.19%] | +15.96% [-9.11%, +27.83%] | +5.32% [+1.15%, +16.12%] | 9/13 | 0.0681 | 0.772 ($1.99\times 10^{-3}$) |
| Sensitivity 3: Leave-one-out check excl. Ref. [44] | 15 | +23.24% [+9.99%, +31.00%] | +11.96% [-6.83%, +23.49%] | +10.08% [+3.60%, +19.96%] | 11/15 | 0.0181 | 0.843 ($7.79\times 10^{-5}$) |

---

## S3. Full Inelastic Lorenz-Number Sensitivity Matrix (Denominators D1–D8, Table S2)

| Denom. | Cohort Definition | $N$ | Common Scaling | Full Asym. Band ($|\Delta f|\le 0.15$) | Directed Asym. Band | Monte Carlo Scen. F ($P\ge 0.80$) | Joint Pass |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **D1** | All transport-complete pairs | 51 | 21/51 (41.2%) | 18/51 (35.3%) | 19/51 (37.3%) | 20/51 (39.2%) | 19/51 (37.3%) |
| **D2** | RT-compliant (295-305 K) transport-complete | 46 | 19/46 (41.3%) | 17/46 (37.0%) | 18/46 (39.1%) | 18/46 (39.1%) | 18/46 (39.1%) |
| **D3** | Author-claimed kappa_L reduction | 38 | 20/38 (52.6%) | 17/38 (44.7%) | 18/38 (47.4%) | 19/38 (50.0%) | 18/38 (47.4%) |
| **D4** | SPB baseline drop >= 15% | 28 | 21/28 (75.0%) | 18/28 (64.3%) | 19/28 (67.9%) | 20/28 (71.4%) | 19/28 (67.9%) |
| **D5** | RT-compliant + SPB drop >= 15% | 25 | 19/25 (76.0%) | 17/25 (68.0%) | 18/25 (72.0%) | 18/25 (72.0%) | 18/25 (72.0%) |
| **D6** | Co-directional (Tier 1-2) + SPB drop >= 15% | 17 | 10/17 (58.8%) | 9/17 (52.9%) | 10/17 (58.8%) | 10/17 (58.8%) | 10/17 (58.8%) |
| **D7** | Tier 1 strict + RT-compliant + SPB drop >= 15% | 10 | 4/10 (40.0%) | 3/10 (30.0%) | 4/10 (40.0%) | 4/10 (40.0%) | 4/10 (40.0%) |
| **D8** | Tier 3 (axis unreported) + SPB drop >= 15% | 11 | 11/11 (100.0%) | 9/11 (81.8%) | 9/11 (81.8%) | 10/11 (90.9%) | 9/11 (81.8%) |

*Boundary-study note (D7):* Within D7 ($N = 10$), the four studies passing common scaling and the joint criterion are C. Li et al. [67], Shin et al. [163], W. Zhao et al. [40], and Park et al. [171]. Under the unconstrained asymmetric band, C. Li et al. [67] reaches $-14.37\%$ at $(f_{\mathrm{ctrl}} = 1.00, f_{\mathrm{mod}} = 0.85)$—resulting in 3/10 unconstrained passes—and returns to pass (4/10) under the mobility-directed constraint ($\mu_{\mathrm{H}}$ drops $266.2 \to 258.3\;\mathrm{cm}^2\,\mathrm{V}^{-1}\,\mathrm{s}^{-1}$).

---

## S4. Complete Coupled Single-Stage Power-Generation Dataset ($N = 22$ Pairs, Table S3)

Coupled theoretical ceilings $\eta_{\mathrm{theo,couple}}$ use $ZT_{\mathrm{couple}} \equiv zT_{\mathrm{avg,p}}$ for single-leg devices and $ZT_{\mathrm{couple}} = \frac{1}{2}(zT_{\mathrm{avg,p}} + zT_{\mathrm{avg,n}})$ for all p–n couples/modules, with explicit sensitivity bounds ($zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ for unstated commercial/BTS n-legs; $[1.00, 1.20]$ for hybrid $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ n-legs). The p-leg-only metric $\mathcal{U}_{\mathrm{p}} = \eta_{\mathrm{meas}}/\eta_{\mathrm{theo}}(zT_{\mathrm{avg,p}})$ is reported alongside solely as *apparent p-leg utilization* for transparency.

| ID | Study | DOI | Architecture Tier (Pairs) | $zT_{\mathrm{avg,p}}$ | $zT_{\mathrm{avg,n}}$ [Bounds] | $ZT_{\mathrm{couple}}$ | $T_{\mathrm{c}}/T_{\mathrm{h}}$ ($\Delta T$, K) | $\eta_{\mathrm{meas}}$ | $\eta_{\mathrm{theo,couple}}$ | $\mathcal{R}_{\eta,\mathrm{couple}}$ [Bounds] | Apparent $\mathcal{U}_{\mathrm{p}}$ |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| D01 | Tan et al. (2024) | `10.1002/advs.202400870` | Single-leg / Unicouple (<=1 pair) (0.5 (single-leg)) | 1.21 | — (p-only) | 1.21 | 300/464 (164) | 5.40% | 8.06% | **67.0%** | 67.0% |
| D02 | Chen et al. (2026) | `10.1002/advs.78266` | Single-leg / Unicouple (<=1 pair) (0.5 (single-leg)) | 1.25 | — (p-only) | 1.25 | 300/500 (200) | 6.47% | 9.52% | **67.9%** | 67.9% |
| D03 | Xin et al. (2026) | `10.1002/advs.74899` | Single-leg / Unicouple (<=1 pair) (1) | 1.43 | 0.80 [0.70–0.90] | 1.11 | 300/480 (180) | 7.00% | 8.19% | **85.4%** [83.0–88.1%] | 72.9% |
| D04 | Nozariasbmarz et al. (2020) I | `10.1016/j.isci.2020.101340` | Single-leg / Unicouple (<=1 pair) (1) | 0.90 | 0.75 [0.70–0.80] | 0.82 | 298/528 (230) | 6.70% | 7.98% | **83.9%** [82.2–85.8%] | 79.0% |
| D05 | Nozariasbmarz et al. (2020) II | `10.1016/j.isci.2020.101340` | Single-leg / Unicouple (<=1 pair) (1) | 1.08 | 0.84 [0.84–0.84] | 0.96 | 298/528 (230) | 8.00% | 8.87% | **90.2%** | 83.3% |
| D06 | Jin et al. (2024) | `10.1021/acsnano.4c03926` | Compact Multi-pair (2-8 pairs) (2) | 1.40 | 1.10 [1.00–1.20] | 1.25 | 298/523 (225) | 7.30% | 10.39% | **70.2%** [68.5–72.1%] | 65.5% |
| D07 | T. Ma et al. (2026) | `10.26599/nr.2026.94909109` | Compact Multi-pair (2-8 pairs) (2) | 1.27 | 1.10 [1.00–1.20] | 1.19 | 300/531 (231) | 7.00% | 10.18% | **68.8%** [67.0–70.7%] | 65.8% |
| D08 | W. Zhao et al. (2024) | `10.1021/acs.nanolett.4c01304` | Compact Multi-pair (2-8 pairs) (2) | 1.28 | 0.80 [0.70–0.90] | 1.04 | 298/520 (222) | 6.00% | 9.14% | **65.7%** [63.7–67.9%] | 57.4% |
| D09 | Vaskuri et al. (2024) | `10.1002/admt.202301722` | Compact Multi-pair (2-8 pairs) (4) | 1.12 | 1.12 [1.05–1.15] | 1.12 | 293/523 (230) | 5.40% | 9.95% | **54.3%** [53.8–55.4%] | 54.3% |
| D10 | Li et al. (2025) | `10.1002/advs.202512417` | Compact Multi-pair (2-8 pairs) (7) | 1.30 | 0.80 [0.70–0.90] | 1.05 | 300/482 (182) | 6.90% | 7.94% | **86.9%** [84.3–89.8%] | 75.7% |
| D11 | Li et al. (2026) | `10.1002/advs.75529` | Compact Multi-pair (2-8 pairs) (7) | 1.47 | 0.80 [0.70–0.90] | 1.14 | 300/508 (208) | 7.10% | 9.20% | **77.1%** [75.0–79.5%] | 65.6% |
| D12 | Zhang et al. (2023) | `10.1002/advs.202302688` | Compact Multi-pair (2-8 pairs) (8) | 1.10 | 0.80 [0.70–0.90] | 0.95 | 283/498 (215) | 4.20% | 8.71% | **48.2%** [46.6–50.0%] | 43.7% |
| D13 | Tong et al. (2022) | `10.1021/acsami.2c17532` | Full-scale Module (17-127 pairs) (17) | 1.13 | 0.80 [0.70–0.90] | 0.96 | 300/550 (250) | 5.30% | 9.38% | **56.5%** [54.6–58.6%] | 50.9% |
| D14 | Thoravat et al. (2026) | `10.1002/smll.74188` | Full-scale Module (17-127 pairs) (31) | 1.40 | 0.80 [0.70–0.90] | 1.10 | 300/425 (125) | 3.40% | 6.13% | **55.5%** [53.9–57.2%] | 47.5% |
| D15 | Zheng et al. (2017) TIFS | `10.1039/c7ee02677c` | Full-scale Module (17-127 pairs) (71) | 1.02 | 0.80 [0.70–0.90] | 0.91 | 300/550 (250) | 5.20% | 9.01% | **57.7%** [55.6–60.0%] | 53.4% |
| D16 | Zheng et al. (2017) ZM ctrl | `10.1039/c7ee02677c` | Full-scale Module (17-127 pairs) (71) | 0.59 | 0.80 [0.70–0.90] | 0.70 | 300/550 (250) | 3.65% | 7.43% | **49.1%** [46.7–51.9%] | 55.6% |
| D17 | Deng et al. (2018) MS-ZnTe | `10.1039/c8ee00290h` | Full-scale Module (17-127 pairs) (71) | 1.20 | 0.80 [0.70–0.90] | 1.00 | 306/556 (250) | 5.00% | 9.48% | **52.7%** [51.0–54.6%] | 46.8% |
| D18 | Deng et al. (2018) ZM ctrl | `10.1039/c8ee00290h` | Full-scale Module (17-127 pairs) (71) | 0.65 | 0.80 [0.70–0.90] | 0.73 | 306/556 (250) | 3.60% | 7.56% | **47.6%** [45.4–50.2%] | 51.6% |
| D19 | Qiu et al. (2019) SLM | `10.1039/c9ee02044f` | Full-scale Module (17-127 pairs) (127) | 0.66 | 0.80 [0.70–0.90] | 0.73 | 300/475 (175) | 4.00% | 5.97% | **67.0%** [63.9–70.7%] | 72.3% |
| D20 | Qiu et al. (2019) ZM ctrl | `10.1039/c9ee02044f` | Full-scale Module (17-127 pairs) (127) | 0.60 | 0.80 [0.70–0.90] | 0.70 | 300/475 (175) | 4.00% | 5.78% | **69.2%** [65.7–73.1%] | 77.7% |
| D21 | Zhou et al. (2025) SG-RM | `10.1038/s41467-025-62611-2` | Full-scale Module (17-127 pairs) (127) | 1.66 | 0.80 [0.70–0.90] | 1.23 | 289/473 (184) | 6.40% | 9.11% | **70.3%** [68.5–72.2%] | 58.5% |
| D22 | Zhou et al. (2025) ZM ctrl | `10.1038/s41467-025-62611-2` | Full-scale Module (17-127 pairs) (127) | 0.68 | 0.80 [0.70–0.90] | 0.74 | 289/473 (184) | 4.20% | 6.44% | **65.2%** [62.2–68.7%] | 69.3% |

*Coupled statistical summary (midpoint $zT_{\mathrm{avg,n}} = 0.80$ for unstated n-BTS):* Single-leg ($n = 2$): $67.0\%\text{–}67.9\%$; p–n Unicouple ($n = 3$): median **$85.4\%$** (sensitivity $83.0\%\text{–}88.1\%$); All multi-pair ($n = 17$): median **$65.2\%$** (IQR $54.3\%\text{–}69.2\%$, sensitivity $62.2\%\text{–}67.9\%$; Mann–Whitney vs. unicouple $p = 0.0070$ across all bounds); Compact 2–8 pairs ($n = 7$): median **$68.8\%$**; Full-scale 17–127 pairs ($n = 10$): median **$57.1\%$** (IQR $53.4\%\text{–}66.6\%$, sensitivity $55.1\%\text{–}59.3\%$; Mann–Whitney vs. unicouple **$p = 0.0070$** across all bounds; vs. all $\le 1$-pair $p = 0.0127$, range $0.0027\text{–}0.0400$). Same-paper commercial upgrades under $\mathcal{R}_{\eta,\mathrm{couple}}$: Zheng 2017 $+8.6\;\mathrm{pp}$ ($49.1\% \to 57.7\%$), Deng 2018 $+5.1\;\mathrm{pp}$ ($47.6\% \to 52.7\%$), Zhou 2025 $+5.0\;\mathrm{pp}$ ($65.2\% \to 70.3\%$), Qiu 2019 $-2.1\;\mathrm{pp}$ ($69.2\% \to 67.0\%$).

---

## S5. Summary of the 27 Full-Text-Verified Bulk Expansion Studies (Table S4)

| ID | Study | DOI | Publisher | Evidence Tier | Modified Composition | $zT_{\max}$ (ctrl $\to$ mod) | $zT_{\mathrm{avg,mod}}$ |
| :--- | :--- | :--- | :--- | :---: | :--- | :---: | :---: |
| E01 | Xin (2026) | `10.1002/advs.74899` | Wiley | Tier 3 | BST + 0.5 mol% PbTiO3 | 1.08 $\to$ 1.47 | 1.43 |
| E02 | Li (2026) | `10.1002/advs.75529` | Wiley | Tier 2 | Bi0.4Sb1.6Te2.97Se0.04 + 0.15% ZnSb | — $\to$ 1.51 | 1.47 |
| E03 | Chen (2026) | `10.1002/advs.78266` | Wiley | Tier 1 | Bi0.4Sb1.6Te3 + 0.5 wt% SnSe | — $\to$ 1.38 | 1.25 |
| E04 | Li (2025) | `10.1002/advs.202512417` | Wiley | Tier 1 | BST + 0.04 wt% Cu3SbSe3 | 1.26 $\to$ 1.45 | 1.30 |
| E05 | Thoravat (2026) | `10.1002/smll.74188` | Wiley | Tier 1 | (BST)0.995(NaCl)0.005 | — $\to$ 1.49 | 1.40 |
| E06 | Zhang (2023) | `10.1002/advs.202302688` | Wiley | Tier 2 | (Bi0.4Sb1.6Te3)0.97(MgB2)0.03 | — $\to$ 1.30 | 1.10 |
| E07 | Vaskuri (2024) | `10.1002/admt.202301722` | Wiley | Tier 3 | 2D MXene/BST composite | 0.83 $\to$ 1.10 | 1.12 |
| E08 | Giri (2026) | `10.1002/smll.202511503` | Wiley | Tier 3 | BST/WSe2 heterostructure | — $\to$ — | — |
| E09 | Başar Boz (2026) | `10.1016/j.jeurceramsoc.2026.118141` | Elsevier | Tier 1 | BST + 0.55 wt% Si (SPS) | 1.37 $\to$ 1.56 | 1.33 |
| E10 | Xiong (2026) | `10.1016/j.isci.2026.115544` | Elsevier | Tier 2 | Cold-press-sintered 200 nm BST (CPS-0.2) | 0.78 $\to$ 1.18 | 1.02 |
| E11 | Nozariasbmarz (2020) | `10.1016/j.isci.2020.101340` | Elsevier | Tier 3 | Type (II)-p Bi0.4Sb1.6Te3 | 1.30 $\to$ 1.25 | 1.08 |
| E12 | Zhuang (2024) | `10.1093/nsr/nwae329` | Oxford Univ Press | Tier 2 | A-HF + SiC + excess Te (Sample 4) | 1.20 $\to$ 1.50 | — |
| E13 | Zhu (2026) | `10.1021/acs.langmuir.6c01597` | ACS | Tier 3 | LDS-4000 textured BST | — $\to$ 1.54 | — |
| E14 | Shen (2010) | `10.1039/c0ee00012d` | RSC | Tier 1 | Hot-forged recrystallized (BST-A) | 0.90 $\to$ 1.32 | — |
| E15 | Wei (2019) | `10.1039/c8ra09771b` | RSC | Tier 1 | Ti0.06Bi0.5Sb1.44Te3 | — $\to$ 1.20 | 1.10 |
| E16 | Kumari (2025) | `10.1080/27660400.2025.2586299` | Taylor & Francis | Tier 1 | SPS Bi0.46Sb1.54Te3 (A-axis) | 1.20 $\to$ 1.20 | — |
| E17 | Shen (2011) | `10.1007/s11664-011-1549-5` | Springer | Tier 3 | Hot-forged 30 MPa (BST-HF30) | 0.70 $\to$ 1.10 | — |
| E18 | Keshavarz (2012) | `10.1007/s11664-012-2284-2` | Springer | Tier 1 | Phase-separated MA+HE composite | 1.04 $\to$ 0.86 | — |
| E19 | Madavali (2022) | `10.1007/s10853-022-07698-4` | Springer | Tier 1 | Large-scale HP BST (perpendicular) | 1.00 $\to$ 1.20 | — |
| E20 | Kim (2012) | `10.1186/1556-276x-7-2` | Springer | Tier 3 | BST + 0.05 wt% Cu(OAc)2 | — $\to$ 1.10 | — |
| E21 | Hao (2017) | `10.3390/ma10030251` | MDPI | Tier 1 | Cu0.005Bi0.5Sb1.495Te3 | 0.80 $\to$ 1.40 | — |
| E22 | Kim (2017) | `10.3390/ma10070763` | MDPI | Tier 3 | Bi0.46Pb0.02Sb1.52Te3 | — $\to$ — | — |
| E23 | Mun (2015) | `10.3390/ma8030959` | MDPI | Tier 3 | 1.0 at% Fe-doped BST | 0.94 $\to$ 1.09 | — |
| E24 | Back (2021) | `10.3390/ma14102506` | MDPI | Tier 1 | BST + 5 mol% VO2 | — $\to$ — | — |
| E25 | Ioannou (2024) | `10.3390/ma17020318` | MDPI | Tier 1 | Fine MA / <=45 um Bi0.3Sb1.7Te3 | — $\to$ 1.13 | 1.02 |
| E26 | Madavali (2021) | `10.3390/ma14174870` | MDPI | Tier 1 | Water-atomized 75-125 um Cu0.07BST | 1.20 $\to$ 1.26 | — |
| E27 | Shin (2021) | `10.3390/ma14112993` | MDPI | Tier 3 | 803 K heat-treated WA BST | — $\to$ 0.92 | — |

---

## S6. Provenance Resolution and Anonymized Metrological Notes

1. **Boundary and cell-level reconciliation notes:**
   - *H. Qin et al. (2022) [Ref. 174]:* Author-reported $zT_{\mathrm{avg}} = 1.07$ ($303\text{–}523\;\mathrm{K}$); trapezoidal integration of digitized curve points yields $0.895$.
   - *Lee et al. (2022) [Ref. 155]:* Abstract states $zT_{\mathrm{avg}} = 1.24$ for $\mathrm{Cu}_{0.05}$, whereas Fig. 7b reports $1.232$ for $\mathrm{Cu}_{0.03}$ and $1.183$ for $\mathrm{Cu}_{0.05}$; at $300\;\mathrm{K}$ it occupies Quadrant IV of Fig. 4a.
   - *Deng et al. (2018) [Ref. 66]:* At $300\;\mathrm{K}$, digitized curve $zT$ indicates $+5.4\%$ while algebraic closure gives $-4.3\%$ (within $\pm 5\%$ tolerance); peak $zT$ ($1.40$) and 71-pair module ($5.0\%$) are unaffected.
   - *Tanvir et al. (2024) [Ref. 139] and Bai et al. (2022) [Ref. 140]:* Excluded from the 78-study ambient-pressure bulk cohort because Ref. [139] evaluates a printed thick film and Ref. [140] evaluates bulk BST under $1.8\;\mathrm{GPa}$ hydrostatic pressure.
   - *Candolfi et al. (2025) [Ref. 85]:* Direct 14 T magneto-thermal Lorenz measurements were performed on two polycrystalline **$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$** samples: a conventionally crushed/SPS reference sample (Ref) and a melt-spun/SPS sample (MS), confirming inelastic Lorenz suppression ($f \approx 0.70\text{–}0.80$).
2. **Anonymized reporting-gap aggregates:** Across the 80-study bulk cohort, 30/80 studies omit or leave ambiguous measurement axes (Tier 3), and 4/80 exhibit cross-axis pairing or $>5\%$ internal figure–text discrepancies (Tier 4).
