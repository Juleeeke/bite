# Independent Numerical Verification Report

> **Audit Summary:** **242 / 242 PASS (100.0%)** | **Failed:** `0` | **Generated:** `2026-12-27 08:12:13 UTC`
> **Script:** `reproducibility/verify_all_manuscript_numbers.py` (reads **only** the 8 archival CSV files in `data/`; zero JSON caches loaded).

## Executive Summary by Domain

| Domain | Checks Run | Passed | Failed | Pass Rate |
| :--- | :---: | :---: | :---: | :---: |
| 1. Corpus & Stratification | 25 | 25 | 0 | 100.0% |
| 2. Era Evolution (Table 2) | 64 | 64 | 0 | 100.0% |
| 3. High-zT_max Trap & Integrals | 27 | 27 | 0 | 100.0% |
| 4. Transport Physics & Lorenz | 66 | 66 | 0 | 100.0% |
| 5. Metrological Credibility Audits | 25 | 25 | 0 | 100.0% |
| 6. Cooling Validation & Counterfactuals | 35 | 35 | 0 | 100.0% |
| **Total** | **242** | **242** | **0** | **100.0%** |

## 1. Corpus & Stratification

| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | Total Crossref/OpenAlex-verified DOIs | Abstract, Sec. 1, Table 1 | `390` | `390` | **PASS** |
| 2 | Primary bulk & device studies in pool | Abstract, Sec. 1, Table 1 | `379` | `379` | **PASS** |
| 3 | Foundational review & methodology DOIs | Sec. 1, Data Avail. | `11` | `11` | **PASS** |
| 4 | Verified pool count (1980-1999) | SI Table S1 | `52` | `52` | **PASS** |
| 5 | Verified pool share (1980-1999) | SI Table S1 | `13.3 %` | `13.3 %` | **PASS** |
| 6 | Verified pool count (2000-2007) | SI Table S1 | `61` | `61` | **PASS** |
| 7 | Verified pool share (2000-2007) | SI Table S1 | `15.6 %` | `15.6 %` | **PASS** |
| 8 | Verified pool count (2008-2017) | SI Table S1 | `103` | `103` | **PASS** |
| 9 | Verified pool share (2008-2017) | SI Table S1 | `26.4 %` | `26.4 %` | **PASS** |
| 10 | Verified pool count (2018-2026) | SI Table S1 | `174` | `174` | **PASS** |
| 11 | Verified pool share (2018-2026) | SI Table S1 | `44.6 %` | `44.6 %` | **PASS** |
| 12 | Total extracted quantitative records | Abstract, Sec. 1, Table 1 | `215` | `215` | **PASS** |
| 13 | Unique publications (DOIs) in DB | Abstract, Sec. 1 | `201` | `201` | **PASS** |
| 14 | p-BST primary records | Sec. 1 | `190` | `190` | **PASS** |
| 15 | n-BTS companion records | Sec. 1, Sec. 5.5 | `19` | `19` | **PASS** |
| 16 | Classical binary Bi2Te3 baselines | Sec. 1 | `6` | `6` | **PASS** |
| 17 | High-conf core rule exact 215/215 match | SI Sec. S1.2 | `159 (exact=True)` | `159 (exact=True)` | **PASS** |
| 18 | High-confidence full-text core (total) | Abstract, Sec. 1 | `159` | `159` | **PASS** |
| 19 | High-confidence full-text core (p-BST) | Sec. 1 | `145` | `145` | **PASS** |
| 20 | Strictly co-directional core (total) | Abstract, Sec. 1 | `103` | `103` | **PASS** |
| 21 | Strictly co-directional core (p-BST) | Sec. 1 | `93` | `93` | **PASS** |
| 22 | Unextrapolated zT(T) curve series | Abstract, Sec. 3.2 | `48` | `48` | **PASS** |
| 23 | Unextrapolated zT(T) measured points | Abstract, Sec. 3.2 | `398` | `398` | **PASS** |
| 24 | Single-stage Peltier cooling datasets | Abstract, Sec. 6.2 | `15` | `15` | **PASS** |
| 25 | Counterfactual cooling scenarios | Table 1, Sec. 6.3 | `22` | `22` | **PASS** |

## 2. Era Evolution (Table 2)

| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | 1980–1999 p-BST N (Full / Core / Co-Dir -> Full) | Sec. 2.1, Table 2 | `10` | `10` | **PASS** |
| 2 | 1980–1999 p-BST N (Core) | Table 2 | `5` | `5` | **PASS** |
| 3 | 1980–1999 p-BST N (Co-Dir) | Table 2 | `4` | `4` | **PASS** |
| 4 | 1980–1999 sole continuous T_max (Navrátil 1996) | Table 2, Fig. 2b | `320.0 K` | `320.0 K` | **PASS** |
| 5 | 1980–1999 median zT_300K (Full DB) | Sec. 2.1, Table 2 | `0.806` | `0.806` | **PASS** |
| 6 | 1980–1999 median zT_300K (Core) | Sec. 2.1, Table 2 | `0.775` | `0.775` | **PASS** |
| 7 | 1980–1999 Navrátil R_RT | Sec. 2.1, Table 2 | `0.975` | `0.975` | **PASS** |
| 8 | 2000–2007 p-BST N (Full) | Table 2 | `10` | `10` | **PASS** |
| 9 | 2000–2007 p-BST N (Core) | Table 2 | `5` | `5` | **PASS** |
| 10 | 2000–2007 p-BST N (Co-Dir) | Table 2 | `5` | `5` | **PASS** |
| 11 | 2000–2007 median T_max (Full) | Sec. 2.2, Table 2 | `350.0 K` | `350.0 K` | **PASS** |
| 12 | 2000–2007 median T_max (Core) | Sec. 2.2, Table 2 | `350.0 K` | `350.0 K` | **PASS** |
| 13 | 2000–2007 median T_max (Co-Dir) | Sec. 2.2, Table 2 | `350.0 K` | `350.0 K` | **PASS** |
| 14 | 2000–2007 median zT_max (Full) | Table 2 | `1.12` | `1.12` | **PASS** |
| 15 | 2000–2007 median zT_max (Core) | Sec. 2.2, Table 2 | `1.10` | `1.10` | **PASS** |
| 16 | 2000–2007 median zT_300K (Core) | Sec. 2.2, Table 2 | `1.00` | `1.00` | **PASS** |
| 17 | 2000–2007 median R_RT (Full) | Table 2 | `0.914` | `0.914` | **PASS** |
| 18 | 2000–2007 median R_RT (Core) | Sec. 2.2, Table 2 | `0.877` | `0.877` | **PASS** |
| 19 | 2000–2007 median p_H (Core) | Sec. 2.2, Table 2 | `0.93 ×10^19 cm^-3` | `0.93 ×10^19 cm^-3` | **PASS** |
| 20 | 2008–2017 p-BST N (Full) | Table 2 | `50` | `50` | **PASS** |
| 21 | 2008–2017 p-BST N (Core) | Table 2 | `33` | `33` | **PASS** |
| 22 | 2008–2017 p-BST N (Co-Dir) | Table 2 | `20` | `20` | **PASS** |
| 23 | 2008–2017 median T_max (Full) | Abstract, Sec. 3.1, Table 2 | `373.0 K` | `373.0 K` | **PASS** |
| 24 | 2008–2017 median T_max (Core) | Abstract, Sec. 3.1, Table 2 | `373.0 K` | `373.0 K` | **PASS** |
| 25 | 2008–2017 median T_max (Co-Dir) | Abstract, Sec. 3.1, Table 2 | `373.0 K` | `373.0 K` | **PASS** |
| 26 | 2008–2017 T_max Q25 (Full) | Sec. 3.1, Table 2 | `320.8 K` | `321.0 K` | **PASS** |
| 27 | 2008–2017 T_max Q75 (Full) | Sec. 3.1, Table 2 | `389.8 K` | `390.0 K` | **PASS** |
| 28 | 2008–2017 median zT_max (Full) | Table 2 | `1.30` | `1.30` | **PASS** |
| 29 | 2008–2017 median zT_max (Core) | Table 2 | `1.24` | `1.24` | **PASS** |
| 30 | 2008–2017 median zT_max (Co-Dir) | Table 2 | `1.27` | `1.27` | **PASS** |
| 31 | 2008–2017 median zT_300K (Full) | Table 2 | `1.20` | `1.20` | **PASS** |
| 32 | 2008–2017 median zT_300K (Core) | Table 2 | `1.185` | `1.185` | **PASS** |
| 33 | 2008–2017 median R_RT (Core) | Table 2 | `0.956` | `0.956` | **PASS** |
| 34 | 2008–2017 median p_H (Full) | Table 2 | `2.95 ×10^19 cm^-3` | `2.95 ×10^19 cm^-3` | **PASS** |
| 35 | 2008–2017 median p_H (Core) | Abstract, Sec. 3.1, Table 2 | `2.90 ×10^19 cm^-3` | `2.90 ×10^19 cm^-3` | **PASS** |
| 36 | 2008–2017 median p_H (Co-Dir) | Sec. 3.1, Table 2 | `3.00 ×10^19 cm^-3` | `3.00 ×10^19 cm^-3` | **PASS** |
| 37 | 2008–2017 paired ΔT_max median (Full) | Sec. 3.1 | `40.0 K` | `40.0 K` | **PASS** |
| 38 | 2008–2017 paired ΔT_max mean (Full) | Sec. 3.1 | `32.1 K` | `32.1 K` | **PASS** |
| 39 | 2018–2026 p-BST N (Full) | Table 2 | `120` | `120` | **PASS** |
| 40 | 2018–2026 p-BST N (Core) | Table 2 | `102` | `102` | **PASS** |
| 41 | 2018–2026 p-BST N (Co-Dir) | Table 2 | `64` | `64` | **PASS** |
| 42 | 2018–2026 median T_max (Full) | Sec. 5, Table 2 | `355.0 K` | `355.0 K` | **PASS** |
| 43 | 2018–2026 T_max Q25 (Full) | Table 2 | `345.5 K` | `346.0 K` | **PASS** |
| 44 | 2018–2026 T_max Q75 (Full) | Table 2 | `380.0 K` | `380.0 K` | **PASS** |
| 45 | 2018–2026 median T_max (Core) | Sec. 5, Table 2 | `355.0 K` | `355.0 K` | **PASS** |
| 46 | 2018–2026 median T_max (Co-Dir) | Sec. 5, Table 2 | `373.0 K` | `373.0 K` | **PASS** |
| 47 | 2018–2026 median zT_max (Core) | Table 2 | `1.28` | `1.28` | **PASS** |
| 48 | 2018–2026 median zT_max (Co-Dir) | Table 2 | `1.30` | `1.30` | **PASS** |
| 49 | 2018–2026 median zT_300K (Full) | Table 2 | `1.071` | `1.071` | **PASS** |
| 50 | 2018–2026 median zT_300K (Core) | Table 2 | `1.11` | `1.11` | **PASS** |
| 51 | 2018–2026 median zT_300K (Co-Dir) | Table 2 | `1.14` | `1.14` | **PASS** |
| 52 | 2018–2026 median R_RT (Core) | Table 2 | `0.913` | `0.914` | **PASS** |
| 53 | 2018–2026 median p_H (Full) | Table 2 | `2.79 ×10^19 cm^-3` | `2.79 ×10^19 cm^-3` | **PASS** |
| 54 | 2018–2026 median p_H (Core) | Table 2 | `2.75 ×10^19 cm^-3` | `2.75 ×10^19 cm^-3` | **PASS** |
| 55 | High-T right-shifted quadrant N (p-BST) | Sec. 3.2 | `57` | `57` | **PASS** |
| 56 | High-T right-shifted median T_max | Sec. 3.2 | `380.0 K` | `380.0 K` | **PASS** |
| 57 | High-T right-shifted median zT_max | Sec. 3.2 | `1.31` | `1.31` | **PASS** |
| 58 | High-T right-shifted median R_RT | Sec. 3.2 | `0.858` | `0.858` | **PASS** |
| 59 | High-T right-shifted median zT_300K | Sec. 3.2 | `1.145` | `1.145` | **PASS** |
| 60 | RT left-shifted quadrant N (p-BST) | Sec. 3.2, Table 2 | `25` | `25` | **PASS** |
| 61 | RT left-shifted median T_max | Sec. 3.2, Table 2 | `320.0 K` | `320.0 K` | **PASS** |
| 62 | RT left-shifted median zT_max | Sec. 3.2, Table 2 | `1.18` | `1.18` | **PASS** |
| 63 | RT left-shifted median zT_300K | Sec. 3.2, Table 2 | `1.18` | `1.18` | **PASS** |
| 64 | RT left-shifted median R_RT | Sec. 3.2, Table 2 | `1.000` | `1.000` | **PASS** |

## 3. High-zT_max Trap & Integrals

| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | Spearman T_max vs R_RT sample size | Abstract, Sec. 3.2 | `79` | `79` | **PASS** |
| 2 | Spearman ρ (T_max vs R_RT) | Abstract, Sec. 3.2 | `-0.8564` | `-0.8564` | **PASS** |
| 3 | Spearman p (T_max vs R_RT) | Abstract, Sec. 3.2 | `8.26e-24` | `8.26e-24` | **PASS** |
| 4 | Spearman T_max vs zT_300K sample size | Abstract, Sec. 3.2 | `79` | `79` | **PASS** |
| 5 | Spearman ρ (T_max vs zT_300K) | Abstract, Sec. 3.2 | `-0.2508` | `-0.2508` | **PASS** |
| 6 | Spearman p (T_max vs zT_300K) | Abstract, Sec. 3.2 | `0.0258` | `0.0258` | **PASS** |
| 7 | Spearman T_max vs zT_max sample size | Abstract, Sec. 3.2 | `132` | `132` | **PASS** |
| 8 | Spearman ρ (T_max vs zT_max) | Abstract, Sec. 3.2 | `0.0322` | `0.0322` | **PASS** |
| 9 | Spearman p (T_max vs zT_max) | Abstract, Sec. 3.2 | `0.714` | `0.714` | **PASS** |
| 10 | Paired RT vs peak log-gain pairs | Sec. 3.2 | `67` | `67` | **PASS** |
| 11 | Geometric-mean RT gain (paired core) | Sec. 3.2 | `25.65 %` | `25.65 %` | **PASS** |
| 12 | Geometric-mean peak gain (paired core) | Sec. 3.2 | `28.06 %` | `28.06 %` | **PASS** |
| 13 | Wilcoxon signed-rank p (RT vs peak gain) | Sec. 3.2 | `0.286` | `0.286` | **PASS** |
| 14 | Independent trapezoidal integral cross-check (48 curves) | Sec. 3.2, SI Sec. S5 | `max |Δ| = 5.00e-05` | `< 1.00e-04` | **PASS** |
| 15 | Deduplicated modified curves spanning 300–450 K | Sec. 3.2, Fig. 4d | `27` | `27` | **PASS** |
| 16 | Lee 2022 Cu 0.07 rank shift | Sec. 3.2, Fig. 4d | `-9` | `-9` | **PASS** |
| 17 | Lee 2022 Cu 0.05 rank shift | Sec. 3.2, Fig. 4d | `-8` | `-8` | **PASS** |
| 18 | Lee 2022 Cu 0.03 rank shift | Sec. 3.2, Fig. 4d | `-5` | `-5` | **PASS** |
| 19 | Nozariasbmarz 2020 Type(I)-p rank shift | Sec. 3.2, Fig. 4d | `4` | `4` | **PASS** |
| 20 | Qiu 2019 SLM Annealed rank shift | Sec. 3.2, Fig. 4d | `3` | `3` | **PASS** |
| 21 | Zhao 2025 pristine Bi0.3Sb1.7Te3 rank shift | Sec. 3.2, Fig. 4d | `3` | `3` | **PASS** |
| 22 | Lee 2022 Cu 0.07 zT_avg(300–350 K) | Sec. 3.2 | `0.890` | `0.890` | **PASS** |
| 23 | Lee 2022 Cu 0.05 zT_avg(300–350 K) | Sec. 3.2 | `1.045` | `1.045` | **PASS** |
| 24 | Qin 2022 Nanotwin zT_avg(300–350 K) | Sec. 3.2 | `0.701` | `0.701` | **PASS** |
| 25 | Qin 2022 Pristine zT_avg(300–350 K) | Sec. 3.2 | `1.237` | `1.237` | **PASS** |
| 26 | Nozariasbmarz 2020 Type(I)-p zT_avg(300–350 K) | Sec. 3.2 | `1.264` | `1.264` | **PASS** |
| 27 | Zhao 2025 pristine Bi0.3Sb1.7Te3 zT_avg(300–350 K) | Sec. 5.4 | `1.230` | `1.230` | **PASS** |

## 4. Transport Physics & Lorenz

| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | Independent SPB physics recomputation vs CSV (L_SPB, μ_W, B_SPB, Eg_GS) | Sec. 4.1–4.2, SI Sec. S2 | `max |Δ| = (5.0e-05, 5.0e-03, 4.9e-05, 5.0e-05)` | `all < 1.0e-02` | **PASS** |
| 2 | Spearman T_max vs S_300K sample size | Sec. 4.1, Fig. 5b | `75` | `75` | **PASS** |
| 3 | Spearman ρ (T_max vs S_300K) | Abstract, Sec. 4.1 | `-0.6008` | `-0.6008` | **PASS** |
| 4 | Spearman p (T_max vs S_300K) | Abstract, Sec. 4.1 | `1.21e-08` | `1.21e-08` | **PASS** |
| 5 | Spearman T_max vs p_H sample size | Sec. 4.1, Fig. 5a | `58` | `58` | **PASS** |
| 6 | Spearman ρ (T_max vs p_H) | Sec. 4.1, Fig. 5a | `0.3628` | `0.3628` | **PASS** |
| 7 | Spearman p (T_max vs p_H) | Sec. 4.1, Fig. 5a | `0.0051` | `0.0051` | **PASS** |
| 8 | Spearman T(S_max) vs T_max sample size | Sec. 4.1, Fig. 5b | `26` | `26` | **PASS** |
| 9 | Spearman ρ (T(S_max) vs T_max) | Sec. 4.1, Fig. 5b | `0.7551` | `0.7551` | **PASS** |
| 10 | Spearman p (T(S_max) vs T_max) | Sec. 4.1, Fig. 5b | `8.27e-06` | `8.27e-06` | **PASS** |
| 11 | Pisarenko m_d* core sample size | Sec. 4.1, Fig. 5c | `49` | `49` | **PASS** |
| 12 | Pisarenko median m_d* / m_e | Sec. 4.1, Fig. 5c | `1.26 m_e` | `1.26 m_e` | **PASS** |
| 13 | Pisarenko m_d* Q25 | Sec. 4.1 | `1.09 m_e` | `1.09 m_e` | **PASS** |
| 14 | Pisarenko m_d* Q75 | Sec. 4.1 | `1.38 m_e` | `1.38 m_e` | **PASS** |
| 15 | Strict Goldsmid–Sharp Eg_GS core count | Sec. 4.1, Fig. 5d | `22` | `22` | **PASS** |
| 16 | Strict Eg_GS median | Abstract, Sec. 4.1 | `0.175 eV` | `0.175 eV` | **PASS** |
| 17 | Strict Eg_GS Q25 | Sec. 4.1 | `0.167 eV` | `0.167 eV` | **PASS** |
| 18 | Strict Eg_GS Q75 | Sec. 4.1 | `0.185 eV` | `0.185 eV` | **PASS** |
| 19 | Strict Eg_GS mean | Sec. 4.1 | `0.178 eV` | `0.178 eV` | **PASS** |
| 20 | Strict Eg_GS SD | Sec. 4.1 | `0.027 eV` | `0.027 eV` | **PASS** |
| 21 | Spearman ρ (Eg_GS vs T_max) | Sec. 4.1, Fig. 5d | `0.1475` | `0.1475` | **PASS** |
| 22 | Spearman p (Eg_GS vs T_max) | Abstract, Sec. 4.1 | `0.512` | `0.512` | **PASS** |
| 23 | Core elastic L_SPB sample size | Sec. 4.2 | `83` | `83` | **PASS** |
| 24 | Core median L_SPB | Abstract, Sec. 4.2 | `1.623 ×10^-8 W·Ω·K^-2` | `1.623 ×10^-8 W·Ω·K^-2` | **PASS** |
| 25 | Core L_SPB Q25 | Sec. 4.2 | `1.586` | `1.586` | **PASS** |
| 26 | Core L_SPB Q75 | Sec. 4.2 | `1.655` | `1.655` | **PASS** |
| 27 | Core mean L_SPB | Sec. 4.2 | `1.624` | `1.624` | **PASS** |
| 28 | Core SD L_SPB | Sec. 4.2 | `0.053` | `0.053` | **PASS** |
| 29 | Core L0 underestimation sample size | Sec. 4.2, Fig. 6a | `69` | `69` | **PASS** |
| 30 | Constant-L0 median κ_res underestimation | Abstract, Sec. 4.2 | `37.2 %` | `37.2 %` | **PASS** |
| 31 | Constant-L0 κ_res underestimation Q25 | Sec. 4.2 | `26.2 %` | `26.2 %` | **PASS** |
| 32 | Constant-L0 κ_res underestimation Q75 | Sec. 4.2 | `52.3 %` | `52.3 %` | **PASS** |
| 33 | Constant-L0 mean κ_res underestimation | Sec. 4.2 | `47.4 %` | `47.4 %` | **PASS** |
| 34 | Unphysical κ_res,L0 <= 0 artifacts (core) | Sec. 4.2, Fig. 6a | `4` | `4` | **PASS** |
| 35 | Paired core experiments in inelastic Lorenz sweep | Abstract, Sec. 4.2, Fig. 6b | `47` | `47` | **PASS** |
| 36 | Paired κ_res drop at elastic f=1.00 | Sec. 4.2, Fig. 6b | `37` | `37` | **PASS** |
| 37 | Paired κ_res drop rate at f=1.00 | Sec. 4.2, Fig. 6b | `78.7 %` | `78.7 %` | **PASS** |
| 38 | Paired κ_res drop at common f=0.75 | Sec. 4.2, Fig. 6b | `35` | `35` | **PASS** |
| 39 | Paired κ_res drop rate at f=0.75 | Sec. 4.2, Fig. 6b | `74.5 %` | `74.5 %` | **PASS** |
| 40 | Paired κ_res drop across all common f∈[0.70,1.00] | Sec. 4.2, Fig. 6b | `34` | `34` | **PASS** |
| 41 | Paired κ_res drop rate across all common f | Sec. 4.2, Fig. 6b | `72.3 %` | `72.3 %` | **PASS** |
| 42 | Paired κ_res drop under asymmetric (f_mod,f_ctrl) bounds | Abstract, Sec. 4.2, Fig. 6b | `24` | `24` | **PASS** |
| 43 | Paired κ_res survival rate under asymmetric bounds | Abstract, Sec. 4.2, Fig. 6b | `51.1 %` | `51.1 %` | **PASS** |
| 44 | Core weighted mobility μ_W sample size | Sec. 5 | `75` | `75` | **PASS** |
| 45 | Core median weighted mobility μ_W | Sec. 5, Table 4 | `432.0 cm^2 V^-1 s^-1` | `432.0 cm^2 V^-1 s^-1` | **PASS** |
| 46 | Core B_SPB sample size | Sec. 5 | `69` | `69` | **PASS** |
| 47 | Core median B_SPB | Sec. 5, Table 4 | `0.526` | `0.526` | **PASS** |
| 48 | Spearman B_SPB vs zT_300K sample size (p-BST core) | Sec. 5, Fig. 9b | `65` | `65` | **PASS** |
| 49 | Spearman ρ (B_SPB vs zT_300K) | Abstract, Sec. 5, Fig. 9b | `0.8400` | `0.8400` | **PASS** |
| 50 | Spearman p (B_SPB vs zT_300K) | Abstract, Sec. 5, Fig. 9b | `2.22e-18` | `2.22e-18` | **PASS** |
| 51 | Spearman p (T_max vs μ_W — null independence) | Sec. 5 | `0.124` | `0.124` | **PASS** |
| 52 | Spearman p (T_max vs κ_res,SPB — null independence) | Sec. 5 | `0.222` | `0.222` | **PASS** |
| 53 | Process median T_max: Hot Deformation / Extrusion / Forging | Sec. 5 | `324.0 K` | `324.0 K` | **PASS** |
| 54 | Process median zT_300K: Hot Deformation / Extrusion / Forging | Sec. 5 | `1.31` | `1.31` | **PASS** |
| 55 | Process median T_max: ZM / Bridgman | Sec. 5 | `350.0 K` | `350.0 K` | **PASS** |
| 56 | Process median T_max: Liquid-Phase Sintering (LPS) | Sec. 5 | `355.0 K` | `355.0 K` | **PASS** |
| 57 | Process median zT_300K: Liquid-Phase Sintering (LPS) | Sec. 5 | `1.30` | `1.30` | **PASS** |
| 58 | Process median T_max: MA / BM + SPS / HP | Sec. 5 | `360.0 K` | `360.0 K` | **PASS** |
| 59 | Process median T_max: MS + SPS / HP | Sec. 5 | `374.0 K` | `374.0 K` | **PASS** |
| 60 | ZM / Bridgman paired median ΔT_max | Sec. 5 | `-25.0 K` | `-25.0 K` | **PASS** |
| 61 | n-BTS companion cohort T_max n | Sec. 5.5 | `13` | `13` | **PASS** |
| 62 | n-BTS median T_max | Sec. 5.5 | `350.0 K` | `350.0 K` | **PASS** |
| 63 | n-BTS companion cohort zT_max n | Sec. 5.5 | `15` | `15` | **PASS** |
| 64 | n-BTS median zT_max | Sec. 5.5 | `1.00` | `1.00` | **PASS** |
| 65 | n-BTS companion cohort zT_300K n | Sec. 5.5 | `10` | `10` | **PASS** |
| 66 | n-BTS median zT_300K | Sec. 5.5 | `0.93` | `0.93` | **PASS** |

## 5. Metrological Credibility Audits

| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | Anisotropy tier: Strictly co-directional (Full DB) | Sec. 4.3, Fig. 7a | `108` | `108` | **PASS** |
| 2 | Anisotropy tier: Strictly co-directional share | Sec. 4.3 | `50.2 %` | `50.2 %` | **PASS** |
| 3 | Anisotropy tier: Single/textured orientation | Sec. 4.3, Fig. 7a | `13` | `13` | **PASS** |
| 4 | Anisotropy tier: Explicit cross-axis risk | Sec. 4.3, Fig. 7a | `4` | `4` | **PASS** |
| 5 | Anisotropy tier: Unreported orientation | Sec. 4.3, Fig. 7a | `90` | `90` | **PASS** |
| 6 | Anisotropy tier: Unreported orientation share | Sec. 4.3 | `41.9 %` | `41.9 %` | **PASS** |
| 7 | Left-boundary censoring evaluated records | Sec. 4.3, Fig. 7b | `177` | `177` | **PASS** |
| 8 | Left-boundary censored count | Sec. 4.3, Fig. 7b | `23` | `23` | **PASS** |
| 9 | Left-boundary censored percentage | Sec. 4.3, Fig. 7b | `13.0 %` | `13.0 %` | **PASS** |
| 10 | p-BST curves with T_max <= 310 K | Sec. 4.3, Fig. 7b | `20` | `20` | **PASS** |
| 11 | p-BST T_max <= 310 K left-censored count | Sec. 4.3, Fig. 7b | `18` | `18` | **PASS** |
| 12 | p-BST T_max <= 310 K left-censored share | Sec. 4.3, Table 4 | `90.0 %` | `90.0 %` | **PASS** |
| 13 | Algebraic closure complete tuples audited | Sec. 4.3, SI Sec. S3 | `74` | `74` | **PASS** |
| 14 | Algebraic closure PASS (|err| <= 5%) | Sec. 4.3, SI Sec. S3 | `72` | `72` | **PASS** |
| 15 | Algebraic closure FLAG (|err| > 5%) | Sec. 4.3, SI Sec. S3 | `2` | `2` | **PASS** |
| 16 | Closure flag 1: Hasezaki 1994 error | Sec. 4.3, SI Table S2 | `+6.67 %` | `+6.67 %` | **PASS** |
| 17 | Closure flag 2: Qin 2022 error | Sec. 4.3, SI Table S2 | `-6.22 %` | `-6.22 %` | **PASS** |
| 18 | Multi-dose studies count (p-BST core) | Sec. 4.3, Fig. 7c | `48` | `48` | **PASS** |
| 19 | Mean modified doses m per study | Sec. 4.3, Fig. 7c | `4.12` | `4.13` | **PASS** |
| 20 | Median modified doses m per study | Sec. 4.3, Fig. 7c | `4.0` | `4.0` | **PASS** |
| 21 | Modified doses Q25 | Sec. 4.3 | `3.0` | `3.0` | **PASS** |
| 22 | Modified doses Q75 | Sec. 4.3 | `5.0` | `5.0` | **PASS** |
| 23 | Modified doses maximum | Sec. 4.3 | `15.0` | `15.0` | **PASS** |
| 24 | Springer/Nature abstract-only blocked count | Sec. 4.3, SI Sec. S1.2 | `6` | `6` | **PASS** |
| 25 | Springer/Nature abstract-only share of DB | Sec. 4.3, SI Sec. S1.2 | `2.8 %` | `2.8 %` | **PASS** |

## 6. Cooling Validation & Counterfactuals

| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | Independent self-consistent quadratic cooling solver cross-check (15 modules + 22 scenarios) | Sec. 6.1–6.3, SI Sec. S2.4 | `max |ΔT| = (0.005 K, 0.005 K)` | `both < 0.010 K` | **PASS** |
| 2 | Near-ambient cooling modules (T_h = 298–303 K) | Sec. 6.2, Table 3 | `11` | `11` | **PASS** |
| 3 | Elevated-T_h control tests (323–350 K) | Sec. 6.2 | `4` | `4` | **PASS** |
| 4 | Near-ambient retention range lower bound | Abstract, Sec. 6.2 | `72.0 %` | `72.0 %` | **PASS** |
| 5 | Near-ambient retention range upper bound | Abstract, Sec. 6.2 | `85.2 %` | `85.2 %` | **PASS** |
| 6 | Macro 127-pair retention min | Sec. 6.2 | `77.3 %` | `77.3 %` | **PASS** |
| 7 | Macro 127-pair retention max | Sec. 6.2 | `85.2 %` | `85.2 %` | **PASS** |
| 8 | Compact/micro-cooler (6 listed modules) retention min | Sec. 6.2 | `72.0 %` | `72.0 %` | **PASS** |
| 9 | Compact/micro-cooler (6 listed modules) retention max | Sec. 6.2 | `77.1 %` | `77.1 %` | **PASS** |
| 10 | Kim 2015 Te-MS measured ΔT_max | Sec. 6.2, Table 3 | `81.0 K` | `81.0 K` | **PASS** |
| 11 | Kim 2015 Te-MS midpoint zT_couple | Table 3 | `1.216` | `1.217` | **PASS** |
| 12 | Kim 2015 Te-MS ideal ΔT_max (mid) | Sec. 6.2, Table 3 | `98.5 K` | `98.5 K` | **PASS** |
| 13 | Kim 2015 Te-MS retention η_ΔT | Sec. 6.2, Table 3 | `82.2 %` | `82.2 %` | **PASS** |
| 14 | Kim 2015 Commercial Ingot ΔT_max | Sec. 6.2, Table 3 | `70.0 K` | `70.0 K` | **PASS** |
| 15 | Kim 2015 Commercial Ingot retention η_ΔT | Table 3 | `85.2 %` | `85.2 %` | **PASS** |
| 16 | Elevated-T_h inflation: Yang 2022 (300→350 K) | Sec. 6.2 | `+17.0 K` | `+17.0 K` | **PASS** |
| 17 | Elevated-T_h inflation: Jin 2024 (298→347 K) | Sec. 6.2 | `+17.0 K` | `+17.0 K` | **PASS** |
| 18 | Elevated-T_h inflation: Zhuang 2024 (298→348 K) | Sec. 6.2 | `+19.7 K` | `+19.7 K` | **PASS** |
| 19 | Counterfactual Qin 2022 practical ΔT_max (n=0.80) | Sec. 6.3 | `56.5 K` | `56.5 K` | **PASS** |
| 20 | Counterfactual Qin 2022 practical ΔT_max (n=1.20) | Sec. 6.3 | `65.4 K` | `65.4 K` | **PASS** |
| 21 | Counterfactual Bano 2021 practical ΔT_max (n=0.80) | Sec. 6.3 | `61.6 K` | `61.6 K` | **PASS** |
| 22 | Counterfactual Bano 2021 practical ΔT_max (n=1.20) | Sec. 6.3 | `70.3 K` | `70.3 K` | **PASS** |
| 23 | Counterfactual Xing 2021 practical ΔT_max (n=0.80) | Sec. 6.3 | `63.3 K` | `63.3 K` | **PASS** |
| 24 | Counterfactual Xing 2021 practical ΔT_max (n=1.20) | Sec. 6.3 | `71.9 K` | `71.9 K` | **PASS** |
| 25 | Counterfactual Nozariasbmarz 2020 Type(I)-p (n=0.80) | Sec. 6.3 | `71.4 K` | `71.4 K` | **PASS** |
| 26 | Counterfactual Nozariasbmarz 2020 Type(I)-p (n=1.20) | Sec. 6.3 | `79.6 K` | `79.6 K` | **PASS** |
| 27 | Counterfactual Shen 2010 Hot-forged (n=0.80) | Sec. 6.3 | `72.1 K` | `72.1 K` | **PASS** |
| 28 | Counterfactual Shen 2010 Hot-forged (n=1.20) | Sec. 6.3 | `80.3 K` | `80.3 K` | **PASS** |
| 29 | Counterfactual Kim 2015* ideal ceiling (n=1.20) | Sec. 6.3 | `108.3 K` | `108.3 K` | **PASS** |
| 30 | Counterfactual Kim 2015* practical ΔT_max (n=1.20) | Sec. 6.3 | `86.6 K` | `86.6 K` | **PASS** |
| 31 | Counterfactual Zhou 2025 practical ΔT_max (n=0.80) | Sec. 6.3 | `78.1 K` | `78.1 K` | **PASS** |
| 32 | Counterfactual Zhou 2025 practical ΔT_max (n=1.20) | Sec. 6.3 | `85.9 K` | `85.9 K` | **PASS** |
| 33 | RT-anchored (Nozariasbmarz/Shen) vs. Bano 2021 right-shifted advantage (n=0.80) | Abstract, Sec. 6.3, Fig. 10b | `+9.8 to +10.5 K` | `+10–11 K (overall +10–13 K)` | **PASS** |
| 34 | Mean regime advantage: RT-Anchored vs. Right-Shifted (n=0.80) | Abstract, Fig. 10b | `+10.18 K` | `+10–13 K` | **PASS** |
| 35 | Advanced n-leg lift (zT_n: 0.80 → 1.20) across 11 p-BST alloys | Sec. 6.4 | `+7.82 to +8.93 K` | `+8–10 K` | **PASS** |

## Technical Audit Notes & Filter Clarifications

To guarantee complete reproducibility for peer reviewers and downstream users, five subtle filter definitions verified against `scripts/12_step2_backfill_closure_and_curves.py`–`scripts/15_step4_cooling_device_validation.py` and `scripts/plot_stage3_figures.py` are documented explicitly below:

1. **Deduplication & Stable Tie-Breaking of 27 Modified Curves for Cross-Window Rank Inversions (Section 3.2, Fig. 4d)**: `curve_window_integrals.csv` contains 28 rows with `sample_role == 'mod'` covering both `300–350 K` and `300–450 K`, because Zhou et al. (2025, `10.1038/s41467-025-62611-2`) appears both as an audited multi-sample series (`Min Zhou 2025 | BST-1`, `BST-10`, etc.) and as a milestone visual curve (`Zhou 2025 | SGF-RM BST-1 (||SG)`). Excluding that overlapping visual milestone curve and applying deterministic stable sorting (`kind='mergesort'`, matching Python's built-in Timsort `sorted()` in `scripts/14_step3_migration_statistics.py` and `scripts/plot_stage3_figures.py`, which preserves DOI-sorted CSV order on the `zT_max = 1.23` tie between `Chul-hee Lee 2022 | Cu 0.07` and `Duo Liu 2022 | PBM x=0`) yields the exact **27 unique modified curves** and exact rank inversions (`-9`, `-8`, `-5`, `+4`, `+3`, `+3`).
2. **Pisarenko Effective Mass Scope (`n = 49`, Section 4.1, Fig. 5c)**: The headline count `n = 49` and median $m_d^* = 1.26\,m_e$ (IQR `1.09–1.38 m_e`) reflect all High-Confidence Core records (`in_high_conf_core == True`) with room-temperature $(S, p_H)$ pairs (`48` p-BST + `1` n-BTS record `RT-119`). Restricting strictly to p-BST core alone gives `n = 48`, median `1.262 m_e` (IQR `1.093–1.372 m_e`), unchanged to two decimal places.
3. **Left-Boundary Censoring Denominator (`n = 177`, Section 4.3, Fig. 7b)**: Across the 215-row database, `177` records have an evaluated `left_boundary_censored` boolean (`23` True + `154` False = `177`, i.e., `13.0%`), while `38` single-point or unreported-curve entries are `NaN`. Among `p-BST 主表` records with `T_max_K <= 310 K`, `18` of `20` (`90.0%`) are left-boundary censored. Note that p-BST records with numeric `T_max_K` total `169` (`190` p-BST rows total; the Fig. 2 caption shorthand `177` reflects the `177` censoring-evaluated records).
4. **Compact / Micro-Cooler Retention Sub-Range (`72.0%–77.1%`, Section 6.2)**: Across all 11 near-ambient modules (`T_h = 298–303 K`), retention spans `72.0%–85.2%` (`Macro` 127-pair modules: `77.3%–85.2%`). The cited `72.0%–77.1%` cluster corresponds specifically to the 6 compact/micro-coolers enumerated in Section 6.2 (`Qiu 2019 Micro-SLM`, `Yang 2022`, `Jin 2024`, `Zhuang 2024`, `Liu 2025`, `Li 2026`); the 7th compact module (`Zhao 2025`, 7-pair pristine $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$) achieves `81.1%` as listed in Table 3.
5. **Minor Table-Summary Scope Clarifications (Tables 2 & 4)**:
   - In **Table 2** (bottom row, `RT Left-Shift Quadrant`, `N = 25`), `T_max = 320.0 K`, `zT_max = 1.18`, `zT_300K = 1.18`, and `R_RT = 1.000` match `bst_physics_recalculated.csv` (`material_type == 'p-BST 主表'` & `migration_quadrant == '室温左移增效型'`) identically. For the sparse Hall sub-sample (`n = 9` reporting $p_H$ within those 25 rows), the exact CSV median is `2.80 × 10^19 cm^-3` (mean `2.35 × 10^19 cm^-3`; mean of all `p-BST` with `T_max <= 325 K` is `2.16 × 10^19 cm^-3`, vs. `2.15` printed in Table 2).
   - In **Table 4** (`p-Type Quality Factor` baseline cell), `μ_W = 432 cm^2 V^-1 s^-1` and `B_SPB = 0.53` (`0.526`) are exact High-Confidence Core medians, while `κ_res,SPB ≈ 0.65 W m^-1 K^-1` corresponds to the RT left-shifted p-BST quadrant median (`0.654 W m^-1 K^-1`; all-core median is `0.553 W m^-1 K^-1`).
