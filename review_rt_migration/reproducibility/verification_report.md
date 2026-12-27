# Independent Numerical Verification Report (Post-Audit Revision)

> **Audit Summary:** **208 / 208 PASS (100.0%)** | **Failed:** `0` | **Generated:** `2026-12-27 09:35:16 UTC`
> **Script:** `reproducibility/verify_all_manuscript_numbers.py` (reads **only** the 8 archival CSV files in `data/` and compiled `manuscript/BST_RT_Migration_Review_EN.md`; zero JSON caches loaded).

## Executive Summary by Domain

| Domain | Checks Run | Passed | Failed | Pass Rate |
| :--- | :---: | :---: | :---: | :---: |
| 1. Corpus & Stratification | 31 | 31 | 0 | 100.0% |
| 2. Era Evolution & Shift Groups (Table 2) | 40 | 40 | 0 | 100.0% |
| 3. Pillar A Paired Gains, Sensitivity & Curves | 50 | 50 | 0 | 100.0% |
| 4. Pillar B Transport & Lorenz Stress Test | 50 | 50 | 0 | 100.0% |
| 5. Metrological Credibility Audits | 15 | 15 | 0 | 100.0% |
| 6. Exact Harmonic Cooling & 300 K Sensitivity | 22 | 22 | 0 | 100.0% |
| **Total** | **208** | **208** | **0** | **100.0%** |

## 1. Corpus & Stratification

| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | Total Crossref/OpenAlex-verified DOIs | Abstract, Sec. 1, Table 1 | `390` | `390` | **PASS** |
| 2 | Primary bulk & device studies in pool | Abstract, Sec. 1, Table 1 | `377` | `377` | **PASS** |
| 3 | Benchmark reviews & methodology DOIs | Abstract, Sec. 1 | `13` | `13` | **PASS** |
| 4 | Unique references cited inline in manuscript | Sec. 1, Table 1 | `340` | `340` | **PASS** |
| 5 | Quantitative DB DOIs cited inline | SI Sec. S1.2, S5.3 | `184` | `184` | **PASS** |
| 6 | Quantitative DB DOIs archived in SI Table S6 | SI Sec. S1.2, Table S6 | `17` | `17` | **PASS** |
| 7 | Verified pool count (1980-1999) | SI Table S1 | `52` | `52` | **PASS** |
| 8 | Verified pool share (1980-1999) | SI Table S1 | `13.3 %` | `13.3 %` | **PASS** |
| 9 | Verified pool count (2000-2007) | SI Table S1 | `61` | `61` | **PASS** |
| 10 | Verified pool share (2000-2007) | SI Table S1 | `15.6 %` | `15.6 %` | **PASS** |
| 11 | Verified pool count (2008-2017) | SI Table S1 | `103` | `103` | **PASS** |
| 12 | Verified pool share (2008-2017) | SI Table S1 | `26.4 %` | `26.4 %` | **PASS** |
| 13 | Verified pool count (2018-2026) | SI Table S1 | `174` | `174` | **PASS** |
| 14 | Verified pool share (2018-2026) | SI Table S1 | `44.6 %` | `44.6 %` | **PASS** |
| 15 | Total extracted quantitative records | Abstract, Sec. 1, Table 1 | `215` | `215` | **PASS** |
| 16 | Unique publications (DOIs) in DB | Abstract, Sec. 1 | `201` | `201` | **PASS** |
| 17 | p-BST primary records | Sec. 1 | `190` | `190` | **PASS** |
| 18 | n-BTS companion records | Sec. 1, Sec. 5.5 | `19` | `19` | **PASS** |
| 19 | Classical binary Bi2Te3 baselines | Sec. 1 | `6` | `6` | **PASS** |
| 20 | Abstract-only / secondary DB rows (all excluded from core) | Sec. 4.3, SI Table S5 | `50` | `50` | **PASS** |
| 21 | High-conf core rule exact 215/215 match | SI Sec. S1.2 | `159 (exact=True)` | `159 (exact=True)` | **PASS** |
| 22 | High-confidence full-text core (total) | Abstract, Sec. 1 | `159` | `159` | **PASS** |
| 23 | High-confidence full-text core (p-BST) | Sec. 1 | `145` | `145` | **PASS** |
| 24 | Strictly co-directional core (total) | Abstract, Sec. 1 | `103` | `103` | **PASS** |
| 25 | Strictly co-directional core (p-BST) | Sec. 1 | `93` | `93` | **PASS** |
| 26 | Deduplicated unextrapolated zT(T) curve series | Abstract, Sec. 3.2 | `46` | `46` | **PASS** |
| 27 | Extracted zT(T) curve points (total) | Abstract, Sec. 3.2 | `383` | `383` | **PASS** |
| 28 | Curve points from multi-study digitized benchmark tables | Sec. 3.2, SI Table S4 | `133` | `133` | **PASS** |
| 29 | Curve points visually digitized directly from primary PDFs | Sec. 3.2, SI Table S4 | `250` | `250` | **PASS** |
| 30 | Experimental single-stage Peltier module tests | Abstract, Sec. 6.2 | `19` | `19` | **PASS** |
| 31 | Static 300 K cooling sensitivity scenarios | Table 1, Sec. 6.3 | `24` | `24` | **PASS** |

## 2. Era Evolution & Shift Groups (Table 2)

| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | 1980–1999 p-BST N (Full) | Sec. 2.1, Table 2 | `10` | `10` | **PASS** |
| 2 | 1980–1999 p-BST N (Core) | Table 2 | `5` | `5` | **PASS** |
| 3 | 1980–1999 p-BST N (Co-Dir) | Table 2 | `4` | `4` | **PASS** |
| 4 | 1980–1999 Navrátil plateau start T_max | Sec. 2.1, Table 2 | `325.0 K` | `325.0 K` | **PASS** |
| 5 | 1980–1999 median zT_300K (Full) | Sec. 2.1, Table 2 | `0.806` | `0.806` | **PASS** |
| 6 | 1980–1999 median zT_300K (Core) | Sec. 2.1, Table 2 | `0.775` | `0.775` | **PASS** |
| 7 | 1980–1999 Navrátil R_RT | Sec. 2.1, Table 2 | `0.954` | `0.954` | **PASS** |
| 8 | 2000–2007 median T_max (Full) | Sec. 2.2, Table 2 | `350.0 K` | `350.0 K` | **PASS** |
| 9 | 2000–2007 median T_max (Core) | Sec. 2.2, Table 2 | `350.0 K` | `350.0 K` | **PASS** |
| 10 | 2000–2007 median T_max (Co-Dir) | Sec. 2.2, Table 2 | `350.0 K` | `350.0 K` | **PASS** |
| 11 | 2000–2007 sparse Hall p_H count (from 2 Jiang studies) | Sec. 2.2, Table 2 | `4` | `4` | **PASS** |
| 12 | 2000–2007 median p_H (Core) | Sec. 2.2, Table 2 | `0.93 ×10^19 cm^-3` | `0.93 ×10^19 cm^-3` | **PASS** |
| 13 | 2008–2017 p-BST N (Full / Core / Co-Dir -> Full) | Table 2 | `50` | `50` | **PASS** |
| 14 | 2008–2017 p-BST N (Core) | Table 2 | `32` | `32` | **PASS** |
| 15 | 2008–2017 p-BST N (Co-Dir) | Table 2 | `19` | `19` | **PASS** |
| 16 | 2008–2017 median T_max (Full) | Abstract, Sec. 3.1, Table 2 | `373.0 K` | `373.0 K` | **PASS** |
| 17 | 2008–2017 median T_max (Core) | Abstract, Sec. 3.1, Table 2 | `373.0 K` | `373.0 K` | **PASS** |
| 18 | 2008–2017 median T_max (Co-Dir) | Abstract, Sec. 3.1, Table 2 | `373.0 K` | `373.0 K` | **PASS** |
| 19 | 2008–2017 median zT_300K (Core) | Table 2 | `1.17` | `1.17` | **PASS** |
| 20 | 2008–2017 median p_H (Core) | Abstract, Sec. 3.1, Table 2 | `2.89 ×10^19 cm^-3` | `2.89 ×10^19 cm^-3` | **PASS** |
| 21 | 2008–2017 median p_H (Co-Dir) | Abstract, Sec. 3.1, Table 2 | `3.00 ×10^19 cm^-3` | `3.00 ×10^19 cm^-3` | **PASS** |
| 22 | 2008–2017 paired ΔT_max median (Full) | Sec. 3.1 | `40.0 K` | `40.0 K` | **PASS** |
| 23 | 2008–2017 paired ΔT_max median (Core) | Sec. 3.1 | `50.0 K` | `50.0 K` | **PASS** |
| 24 | 2018–2026 p-BST N (Full) | Table 2 | `120` | `120` | **PASS** |
| 25 | 2018–2026 p-BST N (Core) | Table 2 | `103` | `103` | **PASS** |
| 26 | 2018–2026 p-BST N (Co-Dir) | Table 2 | `65` | `65` | **PASS** |
| 27 | 2018–2026 median T_max (Full) | Sec. 5, Table 2 | `363.0 K` | `363.0 K` | **PASS** |
| 28 | 2018–2026 median T_max (Core) | Sec. 5, Table 2 | `363.0 K` | `363.0 K` | **PASS** |
| 29 | 2018–2026 median T_max (Co-Dir) | Sec. 5, Table 2 | `373.0 K` | `373.0 K` | **PASS** |
| 30 | 2018–2026 median zT_300K (Core) | Table 2 | `1.08` | `1.08` | **PASS** |
| 31 | 2018–2026 median zT_300K (Co-Dir) | Table 2 | `1.12` | `1.12` | **PASS** |
| 32 | Pure paired group N: Right-shifted (ΔT_max >= +10 K) | Table 2 | `33` | `33` | **PASS** |
| 33 | Pure paired group median T_max: Right-shifted (ΔT_max >= +10 K) | Table 2 | `375.0 K` | `375.0 K` | **PASS** |
| 34 | Pure paired group median R_RT: Right-shifted (ΔT_max >= +10 K) | Table 2 | `0.871` | `0.871` | **PASS** |
| 35 | Pure paired group N: Near-zero shift (|ΔT_max| < 10 K) | Table 2 | `31` | `31` | **PASS** |
| 36 | Pure paired group median T_max: Near-zero shift (|ΔT_max| < 10 K) | Table 2 | `350.0 K` | `350.0 K` | **PASS** |
| 37 | Pure paired group median R_RT: Near-zero shift (|ΔT_max| < 10 K) | Table 2 | `0.925` | `0.925` | **PASS** |
| 38 | Pure paired group N: Left-shifted (ΔT_max <= -10 K) | Table 2 | `16` | `16` | **PASS** |
| 39 | Pure paired group median T_max: Left-shifted (ΔT_max <= -10 K) | Table 2 | `334.0 K` | `334.0 K` | **PASS** |
| 40 | Pure paired group median R_RT: Left-shifted (ΔT_max <= -10 K) | Table 2 | `0.945` | `0.945` | **PASS** |

## 3. Pillar A Paired Gains, Sensitivity & Curves

| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | Complete core p-BST paired records | Sec. 3.2, Fig. 4a | `66` | `66` | **PASS** |
| 2 | Complete core p-BST paired DOIs | Sec. 3.2 | `58` | `58` | **PASS** |
| 3 | Complete pairs with RT zT increased | Sec. 3.2 | `56` | `56` | **PASS** |
| 4 | All paired core geom-mean RT gain | Sec. 3.2 | `23.5 %` | `23.5 %` | **PASS** |
| 5 | All paired core geom-mean peak gain | Sec. 3.2 | `26.9 %` | `26.9 %` | **PASS** |
| 6 | All paired core Wilcoxon p | Sec. 3.2 | `0.175` | `0.175` | **PASS** |
| 7 | Pillar A: Right-shifted pairs (ΔT_max >= +10 K) | Abstract, Sec. 3.2 | `26` | `26` | **PASS** |
| 8 | Pillar A: Right-shifted pairs with RT gain > 0 | Abstract, Sec. 3.2 | `19` | `19` | **PASS** |
| 9 | Pillar A: Right-shifted pairs with RT gain < peak gain | Abstract, Sec. 3.2, Fig. 4a | `26` | `26` | **PASS** |
| 10 | Pillar A: Right-shifted median RT gain | Abstract, Sec. 3.2 | `12.4 %` | `12.4 %` | **PASS** |
| 11 | Pillar A: Right-shifted median peak gain | Abstract, Sec. 3.2 | `26.5 %` | `26.5 %` | **PASS** |
| 12 | Pillar A: Right-shifted median paired deficit | Abstract, Sec. 3.2, Fig. 4a | `-12.5 pp` | `-12.5 pp` | **PASS** |
| 13 | Pillar A (excl. RT-peaked controls): Right-shifted pairs | Abstract, Sec. 3.2 | `16` | `16` | **PASS** |
| 14 | Pillar A (excl. RT-peaked controls): RT gain < peak gain | Abstract, Sec. 3.2, Fig. 4a | `16` | `16` | **PASS** |
| 15 | Pillar A (excl. RT-peaked controls): median deficit | Abstract, Sec. 3.2, Fig. 4a | `-12.2 pp` | `-12.2 pp` | **PASS** |
| 16 | Pillar A (strict co-dir & 295–305 K): RT gain < peak gain | Sec. 3.2 | `16` | `16` | **PASS** |
| 17 | Pillar A (strict co-dir & 295–305 K): median deficit | Sec. 3.2 | `-15.5 pp` | `-15.5 pp` | **PASS** |
| 18 | Near-zero shift pairs (|ΔT_max| < 10 K) | Sec. 3.2, Fig. 4a | `25` | `25` | **PASS** |
| 19 | Near-zero median paired diff | Sec. 3.2 | `+0.6 pp` | `+0.6 pp` | **PASS** |
| 20 | Left-shifted pairs (ΔT_max <= -10 K) | Sec. 3.2, Fig. 4a | `15` | `15` | **PASS** |
| 21 | Left-shifted pairs with RT gain > peak gain | Sec. 3.2, Fig. 4a | `14` | `14` | **PASS** |
| 22 | Left-shifted median paired advantage | Sec. 3.2, Fig. 4a | `+9.5 pp` | `+9.5 pp` | **PASS** |
| 23 | Cross-study T_max vs zT_max n | Sec. 3.2, Fig. 4b | `129` | `129` | **PASS** |
| 24 | Cross-study ρ (T_max vs zT_max) | Sec. 3.2, Fig. 4b | `+0.039` | `+0.039` | **PASS** |
| 25 | Cross-study p (T_max vs zT_max) | Sec. 3.2, Fig. 4b | `0.659` | `0.659` | **PASS** |
| 26 | Cross-study T_max vs R_RT n | Sec. 3.2 | `76` | `76` | **PASS** |
| 27 | Cross-study ρ (T_max vs R_RT) | Sec. 3.2 | `-0.838` | `-0.838` | **PASS** |
| 28 | Cross-study p (T_max vs R_RT) | Sec. 3.2 | `3.72e-21` | `3.72e-21` | **PASS** |
| 29 | Cross-study T_max vs zT_300K (by record) n | Sec. 3.2, Fig. 4b | `76` | `76` | **PASS** |
| 30 | Cross-study ρ (by record) | Sec. 3.2, Fig. 4b | `-0.219` | `-0.219` | **PASS** |
| 31 | Cross-study p (by record) | Sec. 3.2, Fig. 4b | `0.058` | `0.058` | **PASS** |
| 32 | Cross-study T_max vs zT_300K (DOI equal weight) DOIs | Abstract, Sec. 3.2, Fig. 4b | `67` | `67` | **PASS** |
| 33 | Cross-study ρ (DOI equal weight) | Abstract, Sec. 3.2, Fig. 4b | `-0.107` | `-0.107` | **PASS** |
| 34 | Cross-study p (DOI equal weight) | Abstract, Sec. 3.2, Fig. 4b | `0.388` | `0.388` | **PASS** |
| 35 | Cross-study T_max vs zT_300K (strict co-dir) n | Abstract, Sec. 3.2, Fig. 4b | `46` | `46` | **PASS** |
| 36 | Cross-study ρ (strict co-dir) | Abstract, Sec. 3.2, Fig. 4b | `-0.084` | `-0.085` | **PASS** |
| 37 | Cross-study p (strict co-dir) | Abstract, Sec. 3.2, Fig. 4b | `0.577` | `0.577` | **PASS** |
| 38 | Cross-study T_max vs zT_300K (strict co-dir + closure PASS) n | Sec. 3.2 | `37` | `37` | **PASS** |
| 39 | Cross-study ρ (strict co-dir + closure PASS) | Sec. 3.2 | `+0.033` | `+0.033` | **PASS** |
| 40 | Cross-study p (strict co-dir + closure PASS) | Sec. 3.2 | `0.845` | `0.845` | **PASS** |
| 41 | Independent trapezoidal integral check (46 deduplicated curves) | Sec. 3.2, SI Table S4 | `max |Δ| = 5.00e-05` | `< 1.00e-04` | **PASS** |
| 42 | Deduplicated modified curves spanning 300–450 K (zero plot-time hack) | Sec. 3.2, Fig. 4d | `23` | `23` | **PASS** |
| 43 | Curve rank correlation (all 23 modified curves) | Sec. 3.2, Fig. 4d | `+0.929` | `+0.929` | **PASS** |
| 44 | Curve rank correlation (excl. Lee 2022 Cu series) | Sec. 3.2, Fig. 4d | `+0.984` | `+0.984` | **PASS** |
| 45 | Curve rank shift: Chul-hee Lee 2022 (Cu 0.07) | Sec. 3.2, Fig. 4d | `-6` | `-6` | **PASS** |
| 46 | Curve rank shift: Chul-hee Lee 2022 (Cu 0.05) | Sec. 3.2, Fig. 4d | `-6` | `-6` | **PASS** |
| 47 | Curve rank shift: Chul-hee Lee 2022 (Cu 0.03) | Sec. 3.2, Fig. 4d | `-3` | `-3` | **PASS** |
| 48 | Curve rank shift: Qiu 2019 (SLM Annealed ||BD) | Sec. 3.2, Fig. 4d | `3` | `3` | **PASS** |
| 49 | Curve rank shift: Zhao 2025 (MA+SPS pristine Bi0.3Sb1.7Te3) | Sec. 3.2, Fig. 4d | `3` | `3` | **PASS** |
| 50 | Curve rank shift: Nozariasbmarz 2020 (Type (I)-p (RT-anchored)) | Sec. 3.2, Fig. 4d | `1` | `1` | **PASS** |

## 4. Pillar B Transport & Lorenz Stress Test

| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | Independent SPB physics recomputation vs CSV (L_SPB, μ_W, B_SPB, Eg_GS) | Sec. 4.1–4.2, SI Sec. S2 | `max |Δ| = (5.0e-05, 5.0e-03, 4.9e-05, 5.0e-05)` | `all < 1.0e-02` | **PASS** |
| 2 | Pillar B: Within-study Δln p_H vs ΔT_max (Core) n | Abstract, Sec. 4.1, Fig. 5b | `34` | `34` | **PASS** |
| 3 | Pillar B: Within-study ρ (Core) | Abstract, Sec. 4.1, Fig. 5b | `+0.694` | `+0.694` | **PASS** |
| 4 | Pillar B: Within-study p (Core) | Abstract, Sec. 4.1, Fig. 5b | `5.27e-06` | `5.27e-06` | **PASS** |
| 5 | Pillar B: Within-study Δln p_H vs ΔT_max (Strict Co-Dir) n | Abstract, Sec. 4.1, Fig. 5b | `24` | `24` | **PASS** |
| 6 | Pillar B: Within-study ρ (Strict Co-Dir) | Abstract, Sec. 4.1, Fig. 5b | `+0.829` | `+0.829` | **PASS** |
| 7 | Pillar B: Within-study p (Strict Co-Dir) | Abstract, Sec. 4.1, Fig. 5b | `5.50e-07` | `5.50e-07` | **PASS** |
| 8 | Cross-study T_max vs S_300K n | Sec. 4.1, Fig. 5b inset | `72` | `72` | **PASS** |
| 9 | Cross-study ρ (T_max vs S_300K) | Sec. 4.1 | `-0.626` | `-0.626` | **PASS** |
| 10 | Cross-study p (T_max vs S_300K) | Sec. 4.1 | `4.18e-09` | `4.18e-09` | **PASS** |
| 11 | Cross-study T_max vs p_H n | Sec. 4.1, Fig. 5a | `55` | `55` | **PASS** |
| 12 | Cross-study ρ (T_max vs p_H) | Sec. 4.1, Fig. 5a | `+0.401` | `+0.401` | **PASS** |
| 13 | Cross-study p (T_max vs p_H) | Sec. 4.1, Fig. 5a | `0.0024` | `0.0024` | **PASS** |
| 14 | Cross-study T(S_max) vs T_max n | Sec. 4.1 | `25` | `25` | **PASS** |
| 15 | Cross-study ρ (T(S_max) vs T_max) | Sec. 4.1 | `+0.764` | `+0.764` | **PASS** |
| 16 | Pisarenko m_d* core count | Sec. 4.1, Fig. 5c | `48` | `48` | **PASS** |
| 17 | Pisarenko median m_d* / m_e | Sec. 4.1, Fig. 5c | `1.26 m_e` | `1.26 m_e` | **PASS** |
| 18 | Strict Goldsmid–Sharp Eg_GS core count | Sec. 4.1, SI Sec. S2.3 | `22` | `22` | **PASS** |
| 19 | Strict Eg_GS median (all 22 core) | Abstract, Sec. 4.1 | `0.176 eV` | `0.176 eV` | **PASS** |
| 20 | Strict Eg_GS with verified T_max count | Sec. 4.1, Fig. 5d | `21` | `21` | **PASS** |
| 21 | Spearman ρ (Eg_GS vs T_max) | Sec. 4.1, Fig. 5d | `+0.136` | `+0.136` | **PASS** |
| 22 | Spearman p (Eg_GS vs T_max) | Abstract, Sec. 4.1 | `0.558` | `0.558` | **PASS** |
| 23 | Same-subset S_300K vs T_max n | Sec. 4.1, Fig. 5d | `16` | `16` | **PASS** |
| 24 | Same-subset ρ (S_300K vs T_max) | Sec. 4.1, Fig. 5d | `-0.767` | `-0.767` | **PASS** |
| 25 | Same-subset p_H vs T_max n | Sec. 4.1 | `10` | `10` | **PASS** |
| 26 | Same-subset ρ (p_H vs T_max) | Sec. 4.1 | `+0.669` | `+0.669` | **PASS** |
| 27 | Core elastic L_SPB count | Sec. 4.2 | `84` | `84` | **PASS** |
| 28 | Core median L_SPB | Abstract, Sec. 4.2 | `1.625 ×10^-8 W·Ω·K^-2` | `1.625 ×10^-8 W·Ω·K^-2` | **PASS** |
| 29 | Core positive-SPB L0 underestimation count | Sec. 4.2, Fig. 6a | `71` | `71` | **PASS** |
| 30 | Constant-L0 median κ_res underestimation | Abstract, Sec. 4.2, Fig. 6a | `41.2 %` | `41.2 %` | **PASS** |
| 31 | Non-positive κ_res,L0 <= 0 flags (core) | Sec. 4.2, Fig. 6a | `4` | `4` | **PASS** |
| 32 | Negative elastic SPB κ_res diagnostic flag (Bhatt 2025) | Sec. 4.2, Fig. 6a | `1` | `1` | **PASS** |
| 33 | Paired core experiments in Lorenz stress test | Abstract, Sec. 4.2, Fig. 6b | `52` | `52` | **PASS** |
| 34 | Elastic f=1.00 κ_res drops | Sec. 4.2, Fig. 6b | `40` | `40` | **PASS** |
| 35 | Elastic f=1.00 κ_res drop share (all pairs) | Sec. 4.2, Fig. 6b | `76.9 %` | `76.9 %` | **PASS** |
| 36 | All-common f∈[0.70,1.00] robust pairs | Sec. 4.2, Fig. 6b | `36` | `36` | **PASS** |
| 37 | Asymmetric [0.70,1.00]^2 robust pairs | Abstract, Sec. 4.2, Fig. 6b | `25` | `25` | **PASS** |
| 38 | Asymmetric survival share (all pairs) | Abstract, Sec. 4.2, Fig. 6b | `48.1 %` | `48.1 %` | **PASS** |
| 39 | Elastic-drop pairs losing sign robustness | Abstract, Sec. 4.2, Fig. 6b | `15` | `15` | **PASS** |
| 40 | Share of elastic drops losing robustness | Abstract, Sec. 4.2, Fig. 6b | `37.5 %` | `37.5 %` | **PASS** |
| 41 | Strict co-dir + dual-side closed Lorenz pairs | Sec. 4.2, SI Sec. S2.2 | `34` | `34` | **PASS** |
| 42 | Strict co-dir + dual-side closed asymmetric survivors | Sec. 4.2, SI Sec. S2.2 | `15` | `15` | **PASS** |
| 43 | Core median μ_W (all core) | Sec. 5 | `425.8 cm^2 V^-1 s^-1` | `425.8 cm^2 V^-1 s^-1` | **PASS** |
| 44 | p-BST core median μ_W | Sec. 5, Table 4 | `432.0 cm^2 V^-1 s^-1` | `432.0 cm^2 V^-1 s^-1` | **PASS** |
| 45 | p-BST core median B_SPB | Sec. 5, Table 4 | `0.528` | `0.528` | **PASS** |
| 46 | Transport decomposition B_SPB vs zT_300K n | Sec. 5, Fig. 9b | `66` | `66` | **PASS** |
| 47 | Transport decomposition ρ (B_SPB vs zT_300K) | Sec. 5, Fig. 9b | `+0.837` | `+0.837` | **PASS** |
| 48 | Transport decomposition p (B_SPB vs zT_300K) | Sec. 5, Fig. 9b | `2.00e-18` | `2.01e-18` | **PASS** |
| 49 | Cleaned Hot Deformation core p-BST count (regex bug fixed) | Sec. 5 | `5` | `5` | **PASS** |
| 50 | Cleaned Hot Deformation median T_max | Sec. 5 | `348.0 K` | `348.0 K` | **PASS** |

## 5. Metrological Credibility Audits

| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | Anisotropy: Strictly co-directional (Full DB) | Sec. 4.3 | `107` | `107` | **PASS** |
| 2 | Anisotropy: Explicit cross-axis risk (incl. Shen 2010) | Sec. 4.3, Fig. 7a | `5` | `5` | **PASS** |
| 3 | Anisotropy: Unreported orientation | Sec. 4.3 | `90` | `90` | **PASS** |
| 4 | Peak topology (p-BST): verified interior | Sec. 4.3, Fig. 2a | `66` | `66` | **PASS** |
| 5 | Peak topology (p-BST): verified left-boundary | Sec. 4.3, Fig. 2a | `12` | `12` | **PASS** |
| 6 | Peak topology (p-BST): unknown_start (never guessed) | Sec. 4.3, Fig. 2a | `84` | `84` | **PASS** |
| 7 | Peak topology (p-BST): single_point_RT (incl. Bai/Tanvir/Song) | Sec. 4.3 | `16` | `16` | **PASS** |
| 8 | Verified-start p-BST records with T_max <= 310 K | Sec. 4.3, Fig. 7b | `10` | `10` | **PASS** |
| 9 | Verified-start p-BST <= 310 K that are left-boundary | Sec. 4.3, Fig. 7b | `10` | `10` | **PASS** |
| 10 | Mod-side closure PASS (<=5%) | Sec. 4.3, SI Sec. S3 | `75` | `75` | **PASS** |
| 11 | Mod-side closure FLAG (>5%: Hasezaki 1994 only) | Sec. 4.3, SI Table S2 | `1` | `1` | **PASS** |
| 12 | Control-side closure PASS (<=5%) | Sec. 4.3, SI Sec. S3 | `52` | `52` | **PASS** |
| 13 | Control-side closure FLAG (>5%) | Sec. 4.3, SI Sec. S3 | `0` | `0` | **PASS** |
| 14 | Multi-dose studies count (p-BST core) | Sec. 4.3, Fig. 7c | `49` | `49` | **PASS** |
| 15 | Mean modified doses m | Sec. 4.3, Fig. 7c | `4.10` | `4.10` | **PASS** |

## 6. Exact Harmonic Cooling & 300 K Sensitivity

| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | Independent exact harmonic quadratic solver check (19 tests + 24 scenarios) | Sec. 6.1–6.3, SI Sec. S2.4 | `max |ΔT| = (0.0049 K, 0.0049 K)` | `both < 0.010 K` | **PASS** |
| 2 | Near-ambient cooling modules (T_h = 298–303 K) | Abstract, Sec. 6.2, Table 3 | `12` | `12` | **PASS** |
| 3 | Elevated-T_h module tests (323–350 K) | Sec. 6.2 | `7` | `7` | **PASS** |
| 4 | Midpoint retention lower bound (Li 2024) | Abstract, Sec. 6.2, Table 3 | `71.2 %` | `71.2 %` | **PASS** |
| 5 | Midpoint retention upper bound (Kim 2015) | Abstract, Sec. 6.2, Table 3 | `85.7 %` | `85.7 %` | **PASS** |
| 6 | Full zT_n-bracket retention lower bound | Abstract, Sec. 6.2 | `69.6 %` | `69.6 %` | **PASS** |
| 7 | Full zT_n-bracket retention upper bound | Abstract, Sec. 6.2 | `89.9 %` | `89.9 %` | **PASS** |
| 8 | Kim 2015 harmonic (zT)_pair | Table 3 | `1.131` | `1.131` | **PASS** |
| 9 | Kim 2015 harmonic ideal ΔT_max | Sec. 6.2, Table 3 | `94.5 K` | `94.5 K` | **PASS** |
| 10 | Kim 2015 harmonic retention | Sec. 6.2, Table 3 | `85.7 %` | `85.7 %` | **PASS** |
| 11 | Zhao 2025 verbatim ΔT_max at 300 K | Sec. 6.2, Table 3 | `70.4 K` | `70.4 K` | **PASS** |
| 12 | Li 2024 127-pair ΔT_max at 300 K | Sec. 6.2, Table 3 | `65.0 K` | `65.0 K` | **PASS** |
| 13 | Jin 2024 p-leg T_max (0.50 mol% CsPbI3) | Sec. 6.2, Table 3 | `398.0 K` | `398.0 K` | **PASS** |
| 14 | 300 K sensitivity: Qin 2022 (commercial_n0.80) | Sec. 6.3, Fig. 10b | `55.7 K` | `55.7 K` | **PASS** |
| 15 | 300 K sensitivity: Bano 2021 (commercial_n0.80) | Sec. 6.3, Fig. 10b | `59.0 K` | `59.0 K` | **PASS** |
| 16 | 300 K sensitivity: Jin 2024 (commercial_n0.80) | Sec. 6.3, Fig. 10b | `70.2 K` | `70.2 K` | **PASS** |
| 17 | 300 K sensitivity: Shin 2018 (commercial_n0.80) | Sec. 6.3, Fig. 10b | `71.2 K` | `71.2 K` | **PASS** |
| 18 | 300 K sensitivity: Zhou 2025 (commercial_n0.80) | Sec. 6.3, Fig. 10b | `75.1 K` | `75.1 K` | **PASS** |
| 19 | 300 K sensitivity: Nozariasbmarz 2020 (commercial_n0.80) | Sec. 6.3, Fig. 10b | `70.8 K` | `70.8 K` | **PASS** |
| 20 | 300 K sensitivity: Kim 2015 (commercial_n0.80) | Sec. 6.3, Fig. 10b | `75.6 K` | `75.6 K` | **PASS** |
| 21 | 300 K sensitivity: Kim 2015 (advanced_n1.20) | Sec. 6.3, Fig. 10b | `85.9 K` | `85.9 K` | **PASS** |
| 22 | Harmonic n-leg lift (0.80 → 1.20) across 12 p-BST scenarios | Sec. 6.4 | `+7.0 to +10.3 K` | `+7.0–10.3 K` | **PASS** |
