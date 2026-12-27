# Data Dictionary — Core Archival Datasets (`review_rt_migration/data/`)

This document provides the complete, programmatically verified schema reference for all **8 core CSV datasets** (**220 total columns**) accompanying the review manuscript *Bringing the Peak Back to Room Temperature: Four Decades of $zT(T)$ Peak Migration, Transport Re-evaluation, and Cooling Co-Design in $\mathrm{Bi}_2\mathrm{Te}_3$-Based Thermoelectrics*.

All CSV files are UTF-8 encoded (with UTF-8 BOM `utf-8-sig` for Excel compatibility), comma-delimited, and use empty strings (`""`, parsed as `NaN` in `pandas`) to represent genuinely unreported or physically inapplicable quantities—**zero synthetic imputation or curve extrapolation is used anywhere**.

---

## Dataset Inventory & Relational Map

| # | Filename | Rows | Columns | Primary Key / Granularity | Role in Analysis Pipeline |
| :-: | :--- | :---: | :---: | :--- | :--- |
| 1 | [`literature_pool_verified.csv`](#1-literature_pool_verifiedcsv) | 390 | 16 | `doi` (1 row = 1 verified publication) | Master 1980–2026 Crossref/OpenAlex bibliographic corpus |
| 2 | [`bst_zt_peak_migration_db.csv`](#2-bst_zt_peak_migration_dbcsv) | 215 | 59 | `record_id` (1 row = 1 curated bulk/baseline sample record) | Primary extracted thermoelectric & audit database |
| 3 | [`bst_physics_recalculated.csv`](#3-bst_physics_recalculatedcsv) | 215 | 57 | `record_id` (1:1 join with `bst_zt_peak_migration_db.csv`) | Uniform SPB ($r=-1/2$), $\mu_W$, $B_{\mathrm{SPB}}$, $m_d^*$, strict $E_{g,\mathrm{GS}}$, and paired Lorenz flags |
| 4 | [`zt_temperature_curves.csv`](#4-zt_temperature_curvescsv) | 398 | 12 | `(doi, sample_label, T_K)` (1 row = 1 measured $(T, zT)$ point) | 48 unextrapolated temperature-dependent $zT(T)$ curves (1996–2025) |
| 5 | [`curve_window_integrals.csv`](#5-curve_window_integralscsv) | 48 | 22 | `(doi, sample_label)` (1 row = 1 curve series) | Exact trapezoidal window averages ($250\text{–}320$, $300\text{–}350$, $300\text{–}400$, $300\text{–}450\;\mathrm{K}$) |
| 6 | [`lorenz_inelastic_sensitivity.csv`](#6-lorenz_inelastic_sensitivitycsv) | 518 | 14 | `(record_id, f_inelastic)` (74 records $\times$ 7 $f$-levels) | Granular inelastic Lorenz sweep $f = L / L_{\mathrm{SPB}} \in [0.70, 1.00]$ |
| 7 | [`device_cooling_validation.csv`](#7-device_cooling_validationcsv) | 15 | 27 | `study` (1 row = 1 experimental single-stage Peltier module test) | Self-consistent p–n coupled cooling audit ($T_h = 298\text{–}350\;\mathrm{K}$) |
| 8 | [`cooling_counterfactual_simulation.csv`](#8-cooling_counterfactual_simulationcsv) | 22 | 13 | `(sample, n_leg_scenario)` (11 p-BST alloys $\times$ 2 n-legs) | Controlled counterfactual $\Delta T_{\max}$ comparison at $T_h = 300\;\mathrm{K}$ |

---

## Global Stratification & Filtering Rules

The review evaluates every major historical and physical conclusion across **three progressive evidentiary tracks** defined by columns in `bst_zt_peak_migration_db.csv` and `bst_physics_recalculated.csv`:

1. **Full Database (`N = 215`; 201 unique DOIs)**:
   - Composition cohorts (`material_type`):
     - `p-BST 主表`: `N = 190` (p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ primary analysis table)
     - `n-BTS 辅表`: `N = 19` (n-type $\mathrm{Bi}_2\mathrm{Te}_{3-x}\mathrm{Se}_x$ companion table)
     - `经典 Bi2Te3 基线`: `N = 6` (classical binary $\mathrm{Bi}_2\mathrm{Te}_3$ baselines)
2. **High-Confidence Full-Text Core (`in_high_conf_core == True`; `N = 159`; p-BST `N = 145`)**:
   - Constructed deterministically in `scripts/12_step2_backfill_closure_and_curves.py` by requiring ALL three conditions simultaneously:
     1. Full-text verified: `data_source_type != '仅摘要或二次引用'` (excludes 50 abstract-only entries, including 6 Springer/Nature records affected by transient server downtime);
     2. Algebraic closure pass or incomplete: `closure_status != 'FLAG_>5%'` (excludes 2 records exceeding $\pm 5\%$ closure error: `RT-002` Hasezaki 1994 at `+6.67%` and `RT-091` Qin 2022 at `-6.22%`);
     3. No explicit cross-axis anisotropy mismatch: `anisotropy_tier != '异轴混测风险'` (excludes 4 cross-axis-risk records).
3. **Strictly Co-Directional Core (`in_high_conf_core == True` AND `anisotropy_tier == '严格同轴匹配'`; `N = 103`; p-BST `N = 93`)**:
   - Further restricts the High-Confidence Core to specimens whose electrical and thermal properties were explicitly verified along the identical crystallographic/pressing axis or experimentally demonstrated $<5\%$ directional isotropy.
4. **Historical Era Partition (`period_era`)**:
   - `1980-1999`: `year <= 1999`
   - `2000-2007`: `2000 <= year <= 2007`
   - `2008-2017`: `2008 <= year <= 2017`
   - `2018-2026`: `year >= 2018` (note: includes one early-online 2026 *Nano Research* paper `10.26599/nr.2026.94909109` assigned Crossref print-issue year `2027`).

---

## 1. `literature_pool_verified.csv`

- **Shape:** `390` rows $\times$ `16` columns
- **Primary Key / Granularity:** `doi` (unique normalized lowercase DOI; 1 row = 1 Crossref/OpenAlex-verified publication)
- **Stratification:** `379` primary bulk/device studies (`material_type != '综述与物理方法参考'`) + `11` benchmark review & transport-methodology references (`material_type == '综述与物理方法参考'`). Era distribution: `1980-1999` (52), `2000-2007` (61), `2008-2017` (103), `2018-2026` (174).

| Column Name | Data Type | Physical Unit | Allowed Values / Missing Semantics | Description |
| :--- | :--- | :---: | :--- | :--- |
| `doi` | `string` | — | Non-null, 390 unique lowercase DOIs | Digital Object Identifier verified against Crossref/OpenAlex REST APIs. |
| `first_author` | `string` | — | Non-null (325 unique) | First author name as returned by Crossref/OpenAlex metadata. |
| `year` | `int64` | yr | Non-null; range `1980–2027` (1 early-access 2026 paper issue-dated `2027`) | Publication year from Crossref/OpenAlex. |
| `period_era` | `string` | — | Non-null; `{'1980-1999', '2000-2007', '2008-2017', '2018-2026'}` | Historical era bin assigned by `year`. |
| `journal` | `string` | — | Non-null (153 unique venues) | Source journal, proceedings, or technical report venue. |
| `publisher` | `string` | — | Non-null (50 unique publishers) | Normalized publisher organization (e.g., Elsevier BV, Wiley, ACS, Springer Nature). |
| `title` | `string` | — | Non-null (386 unique strings) | Publication title verified via Crossref/OpenAlex. |
| `material_type` | `string` | — | Non-null; `{'p-BST 主表' (294), '经典 Bi2Te3 基线' (58), 'n-BTS 辅表' (27), '综述与物理方法参考' (11)}` | Material/role classification separating primary studies (379) from foundational reviews & methodology papers (11). |
| `cited_by_count` | `int64` | count | Non-null; range `0–11491` | Citation count retrieved at harvest time (`0` for newly published 2026 papers or unindexed proceedings). |
| `is_oa` | `boolean` (nullable) | — | `{True (186), False (193), NaN (11)}` | Open-access availability flag from OpenAlex (`NaN` for the 11 manually appended review/method references). |
| `pmcid` | `string` (nullable) | — | `18` non-null (`PMC...`), `372` `NaN` | PubMed Central identifier when open-access full-text XML is hosted on PMC/EuropePMC. |
| `in_v4_paired` | `boolean` (nullable) | — | `{True (77), False (302), NaN (11)}` | Indicates whether the publication was already tracked in the preliminary paired-study seed list (`NaN` for 11 review/method refs). |
| `rel_score` | `float64` (nullable) | score | `345` non-null; range `30.0–100.0`; `45` `NaN` | Automated topical relevance score from Stage 1 multi-era screening (`NaN` for manually curated local PDFs/reviews). |
| `source_channel` | `string` | — | Non-null; 10 channels (`openalex`, `papers_csv`, `v4_bulk_paired_80`, `Zotero_SD_Fulltext_2026`, `openalex_1980s_supplement`, `openalex_targeted`, `Stage3_Benchmark_Reviews_&_Methods`, `openalex_ref_snowball`, `europepmc`, `oa_xml_fulltext`) | Provenance channel through which the reference entered the verified pool. |
| `abstract` | `string` (nullable) | — | `256` non-null, `134` `NaN` | Plain-text abstract retrieved from OpenAlex/Crossref when available (`NaN` when publisher omits abstract metadata). |
| `verification_status` | `string` | — | Non-null; `{'Crossref_Verified' (356), 'Crossref_Verified+Local_PDF' (34)}` | Verification provenance confirming API DOI check and local full-text PDF archival. |

---

## 2. `bst_zt_peak_migration_db.csv`

- **Shape:** `215` rows $\times$ `59` columns
- **Primary Key / Granularity:** `record_id` (`RT-001` through `RT-215`; 1 row = 1 curated material record across `201` unique DOIs; selected multi-sample studies contribute separate rows for distinct compositions/orientations).
- **Stratification:** Full DB `215` (`190` p-BST, `19` n-BTS, `6` classical $\mathrm{Bi}_2\mathrm{Te}_3$); High-Confidence Core `159` (`145` p-BST); Strictly Co-Directional Core `103` (`93` p-BST).

| Column Name | Data Type | Physical Unit | Allowed Values / Missing Semantics | Description |
| :--- | :--- | :---: | :--- | :--- |
| `record_id` | `string` | — | Non-null, unique (`RT-001`–`RT-215`) | Sequential primary key linking 1:1 with `bst_physics_recalculated.csv` and `lorenz_inelastic_sensitivity.csv`. |
| `doi` | `string` | — | Non-null (201 unique DOIs) | Crossref-verified publication DOI (foreign key to `literature_pool_verified.csv`). |
| `first_author` | `string` | — | Non-null (169 unique) | First author of source publication. |
| `year` | `int64` | yr | Non-null; range `1994–2027` | Publication year (`2027` = early-online 2026 *Nano Research* issue). |
| `journal` | `string` | — | Non-null (82 unique) | Source publication venue. |
| `publisher` | `string` | — | Non-null (27 unique) | Source publisher organization. |
| `title` | `string` | — | Non-null (200 unique) | Verified publication title. |
| `period_era` | `string` | — | Non-null; `{'1980-1999' (15), '2000-2007' (13), '2008-2017' (53), '2018-2026' (134)}` | Historical era classification. |
| `material_type` | `string` | — | Non-null; `{'p-BST 主表' (190), 'n-BTS 辅表' (19), '经典 Bi2Te3 基线' (6)}` | Material system cohort. |
| `sample_label` | `string` | — | Non-null, 215 unique strings | Short descriptor of the optimized/target sample in the source paper. |
| `ctrl_label` | `string` (nullable) | — | `183` non-null, `32` `NaN` | Descriptor of the internal unmodified control/baseline sample (`NaN` if study reports no paired control). |
| `nominal_composition` | `string` | — | Non-null (124 unique) | Nominal chemical formula and additive/dopant loading reported by authors. |
| `bi_sb_ratio` | `string` (nullable) | atomic ratio | `109` non-null (15 distinct strings, e.g. `0.25`, `0.333`), `106` `NaN` | Nominal Bi:Sb stoichiometric ratio $x/(2-x)$ for p-BST alloys when explicitly reported (`NaN` for n-BTS, binary $\mathrm{Bi}_2\mathrm{Te}_3$, or unspecified stoichiometry). |
| `synthesis_process` | `string` | — | Non-null (116 unique free-text labels) | Raw fabrication/consolidation route description (standardized into `process_family`). |
| `modification_strategy` | `string` | — | Non-null (153 unique free-text labels) | Raw doping, defect, nanostructuring, or texturing strategy (standardized into `mechanism_family`). |
| `T_max_K` | `float64` (nullable) | $\mathrm{K}$ | `184` non-null; range `298.0–523.15`; `31` `NaN` | Temperature at which $zT(T)$ attains its reported maximum (`NaN` for single-point $300\;\mathrm{K}$ studies lacking temperature sweeps). |
| `zT_max` | `float64` (nullable) | dimensionless | `195` non-null; range `0.35–2.28`; `20` `NaN` | Reported peak dimensionless figure of merit $zT_{\max}$ (`NaN` when only room-temperature $Z$ or $zT_{300\;\mathrm{K}}$ is reported). |
| `zT_300K` | `float64` (nullable) | dimensionless | `117` non-null; range `0.15–2.28`; `98` `NaN` | Reported near-room-temperature figure of merit measured at `T_rt_K` (`NaN` if authors report only elevated-temperature peak). |
| `T_rt_K` | `float64` (nullable) | $\mathrm{K}$ | `155` non-null; range `294.0–323.15`; `60` `NaN` | Exact measurement temperature of the near-room-temperature transport point (defaults to `300.0 K` in physics calculations when blank). |
| `zT_rt_to_max_ratio` | `float64` (nullable) | dimensionless | `97` non-null; range `0.1974–1.0000`; `118` `NaN` | Room-temperature retention ratio $R_{\mathrm{RT}} = zT_{300\;\mathrm{K}} / zT_{\max}$ (computed strictly when both numerator and denominator exist). |
| `ctrl_T_max_K` | `float64` (nullable) | $\mathrm{K}$ | `92` non-null; range `300.0–475.0`; `123` `NaN` | Peak $zT(T)$ temperature of the paired internal control sample. |
| `ctrl_zT_max` | `float64` (nullable) | dimensionless | `103` non-null; range `0.17–1.49`; `112` `NaN` | Peak $zT_{\max}$ of the paired internal control sample. |
| `ctrl_zT_300K` | `float64` (nullable) | dimensionless | `87` non-null; range `0.17–1.40`; `128` `NaN` | Near-room-temperature $zT_{300\;\mathrm{K}}$ of the paired internal control sample. |
| `delta_T_max_K` | `float64` (nullable) | $\mathrm{K}$ | `91` non-null; range `-99.0–223.0`; `124` `NaN` | Paired peak-temperature shift $\Delta T_{\max} = T_{\max,\mathrm{mod}} - T_{\max,\mathrm{ctrl}}$ ($<0$: left-shift toward RT; $>0$: right-shift to mid-T). |
| `shift_direction` | `string` (nullable) | — | `{'无对照/未测峰温' (86), '基本持平 (\|ΔT\|<10K)' (37), '向中高温右移 (>0)' (36), '向室温左移 (<0)' (18), NaN (38)}` | Categorical sign of $\Delta T_{\max}$ using a $\pm 10\;\mathrm{K}$ deadband (`NaN` for records without control-shift classification). |
| `S_300K_uVK` | `float64` (nullable) | $\mu\mathrm{V\,K}^{-1}$ | `89` non-null; range `-196.0–295.0`; `126` `NaN` | Near-room-temperature Seebeck coefficient $S$ (positive for p-type, negative for n-type). |
| `sigma_300K_Scm` | `float64` (nullable) | $\mathrm{S\,cm}^{-1}$ | `92` non-null; range `247.0–2350.0`; `123` `NaN` | Near-room-temperature electrical conductivity $\sigma$. |
| `kappa_300K_WmK` | `float64` (nullable) | $\mathrm{W\,m^{-1}\,K}^{-1}$ | `84` non-null; range `0.35–2.25`; `131` `NaN` | Near-room-temperature total thermal conductivity $\kappa_{\mathrm{tot}}$. |
| `carrier_conc_300K` | `float64` (nullable) | $10^{19}\;\mathrm{cm}^{-3}$ | `67` non-null; range `0.48–11.5`; `148` `NaN` | Room-temperature Hall carrier concentration $p_H$ (or $n_H$ for n-type) in units of $10^{19}\;\mathrm{cm}^{-3}$. |
| `bandgap_or_bipolar_note` | `string` (nullable) | — | `144` non-null, `71` `NaN` | Free-text audit notes on bipolar onset, $S(T)$ turnover, or author-reported $Z$ / $E_g$ values. |
| `anisotropy_axis_status` | `string` | — | Non-null (67 detailed audit descriptions) | Verbatim axis-measurement provenance extracted from text/methods (standardized into `anisotropy_tier`). |
| `data_source_type` | `string` | — | Non-null; `{'原文表格或正文直接给出' (107), '全曲线数字化读取' (58), '仅摘要或二次引用' (50)}` | Extraction provenance tier: full-text table/prose, full-text digitized figure curve, or abstract-only. |
| `physical_mechanism_of_shift` | `string` (nullable) | — | `195` non-null, `20` `NaN` | Concise physical synthesis explaining why $T_{\max}$ shifted or anchored in the study. |
| `verification_status` | `string` | — | Non-null (42 audit strings) | Crossref + primary-document audit log (page/figure/table source references). |
| `T_start_K` | `float64` (nullable) | $\mathrm{K}$ | `83` non-null; range `2.0–373.0`; `132` `NaN` | Lowest measurement temperature of the reported $zT(T)$ curve (`NaN` if not explicitly reported). |
| `left_boundary_censored` | `boolean` (nullable) | — | `{False (154), True (23), NaN (38)}` | `True` when measurement starts at $T_{\mathrm{start}} \ge 295\;\mathrm{K}$ and $zT(T)$ peaks at the left boundary ($T_{\max} \le T_{\mathrm{start}} + 3\;\mathrm{K}$) without observing sub-ambient turnover; `NaN` when no $T_{\max}$ curve is evaluated. |
| `T_Smax_K` | `float64` (nullable) | $\mathrm{K}$ | `27` non-null; range `300.0–473.15`; `188` `NaN` | Verified interior peak temperature of $|S(T)|$ (strictly blank for monotonic $S(T)$ curves; never substituted with $T(zT_{\max})$). |
| `S_max_uVK` | `float64` (nullable) | $\mu\mathrm{V\,K}^{-1}$ | `26` non-null; range `170.0–350.0`; `189` `NaN` | Peak Seebeck magnitude $|S_{\max}|$ measured at `T_Smax_K`. |
| `mu_H_300K` | `float64` (nullable) | $\mathrm{cm^2\,V^{-1}\,s^{-1}}$ | `50` non-null; range `32.3–1560.0`; `165` `NaN` | Room-temperature Hall carrier mobility $\mu_H$ of the modified/target sample. |
| `device_note` | `string` (nullable) | — | `38` non-null, `177` `NaN` | Notes on any companion cooling (TEC) or power-generation (TEG) module reported in the same study. |
| `ctrl_S_300K_uVK` | `float64` (nullable) | $\mu\mathrm{V\,K}^{-1}$ | `55` non-null; range `117.0–265.0`; `160` `NaN` | Near-room-temperature Seebeck coefficient of the paired control sample. |
| `ctrl_sigma_300K_Scm` | `float64` (nullable) | $\mathrm{S\,cm}^{-1}$ | `56` non-null; range `200.0–2250.0`; `159` `NaN` | Near-room-temperature electrical conductivity of the paired control sample. |
| `ctrl_kappa_300K_WmK` | `float64` (nullable) | $\mathrm{W\,m^{-1}\,K}^{-1}$ | `51` non-null; range `0.52–1.97`; `164` `NaN` | Near-room-temperature total thermal conductivity of the paired control sample. |
| `ctrl_carrier_conc_300K` | `float64` (nullable) | $10^{19}\;\mathrm{cm}^{-3}$ | `41` non-null; range `0.77–7.30`; `174` `NaN` | Room-temperature Hall carrier concentration of the paired control sample. |
| `ctrl_mu_H_300K` | `float64` (nullable) | $\mathrm{cm^2\,V^{-1}\,s^{-1}}$ | `41` non-null; range `117.0–525.0`; `174` `NaN` | Room-temperature Hall carrier mobility of the paired control sample. |
| `m_modified_doses` | `float64` (nullable) | count | `50` non-null (`48` in p-BST core); range `1.0–15.0`; `165` `NaN` | Number of distinct modified composition/doping/process candidates screened against a single shared control in the study (for multi-dose winner's-curse audit). |
| `lorenz_model_reported` | `string` (nullable) | — | `50` non-null (`SPB_exact` 19, `unspecified` 15, `Kim_empirical` 9, `constant_L` 5, `Boltzmann_RTA_model` 1, `14T_lowT_DebyeCallaway_extrap_300K` 1); `165` `NaN` | Lorenz-number convention reported by original authors when partitioning $\kappa_e$ and $\kappa_L$. |
| `lorenz_val_rep_1e8` | `float64` (nullable) | $10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$ | `15` non-null; range `1.40–2.00`; `200` `NaN` | Explicit numerical Lorenz value stated in original text (in $10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$). |
| `zT_avg_reported` | `float64` (nullable) | dimensionless | `32` non-null; range `0.65–1.656`; `183` `NaN` | Author-reported average figure of merit $zT_{\mathrm{avg}}$ over `zT_avg_range`. |
| `zT_avg_range` | `string` (nullable) | $\mathrm{K}$ | `33` non-null (18 distinct intervals, e.g., `300-500`); `182` `NaN` | Temperature interval reported for `zT_avg_reported`. |
| `process_family` | `string` | — | Non-null; 7 standardized classes (`MA / BM + SPS / HP` 136, `MS + SPS / HP` 23, `Hot Deformation / Extrusion / Forging` 15, `ZM / Bridgman` 15, `Liquid-Phase Sintering (LPS)` 11, `Other / Unspecified` 10, `Additive / External-Field / Novel` 5) | Harmonized synthesis/processing route family. |
| `mechanism_family` | `string` | — | Non-null; 7 standardized classes (`Second-Phase Nanocomposite` 63, `Nanostructuring / Dislocation / Twin` 46, `Texture & Anisotropy Reconstruction` 44, `Extrinsic Doping / Band Engineering` 37, `Synergistic / Multi-Mechanism` 12, `Point Defect / Antisite / Donor-like` 10, `Stoichiometry & Bi:Sb Tuning` 3) | Harmonized physical modification mechanism family. |
| `anisotropy_tier` | `string` | — | Non-null; `{'严格同轴匹配' (108), '未报告测试方向' (90), '单一或织构标注' (13), '异轴混测风险' (4)}` | Standardized four-tier crystallographic anisotropy credibility label. |
| `migration_quadrant` | `string` | — | Non-null; `{'基准退化或可信度存疑型' (80), '高温右移冲峰型' (58), '温区平台拓宽型' (49), '室温左移增效型' (28)}` | Four-quadrant peak-migration outcome combining credibility gate, $\Delta T_{\max}$ / $T_{\max}$, and $zT$ gain. |
| `PF_300K_calc_uWcmK2` | `float64` (nullable) | $\mu\mathrm{W\,cm^{-1}\,K}^{-2}$ | `74` non-null; range `4.42–60.18`; `141` `NaN` | Recomputed power factor $\mathrm{PF} = S^2 \sigma$ at `T_rt_K` from extracted $(S, \sigma)$. |
| `zT_300K_calc` | `float64` (nullable) | dimensionless | `74` non-null; range `0.1549–2.3377`; `141` `NaN` | Algebraically reconstructed $zT_{\mathrm{calc}} = S^2 \sigma T_{\mathrm{rt}} / \kappa$ for closure audit. |
| `closure_err_pct` | `float64` (nullable) | $\%$ | `74` non-null; range `-6.22–6.67`; `141` `NaN` | Relative algebraic closure discrepancy $100 \times (zT_{\mathrm{calc}} - zT_{300\;\mathrm{K}}) / zT_{300\;\mathrm{K}}$. |
| `closure_status` | `string` | — | Non-null; `{'INCOMPLETE' (141), 'PASS_<=5%' (72), 'FLAG_>5%' (2)}` | Result of the $\pm 5\%$ algebraic closure gate. |
| `in_high_conf_core` | `boolean` | — | Non-null; `{True (159), False (56)}` | Master inclusion flag for the High-Confidence Full-Text Core tier. |

---

## 3. `bst_physics_recalculated.csv`

- **Shape:** `215` rows $\times$ `57` columns
- **Primary Key / Granularity:** `record_id` (1:1 join with `bst_zt_peak_migration_db.csv`, generated deterministically by `scripts/13_step3_transport_physics.py` using `scripts/physics_lib.py`).
- **Stratification:** Inherits `material_type`, `period_era`, `anisotropy_tier`, `closure_status`, and `in_high_conf_core` directly from `bst_zt_peak_migration_db.csv`.

| Column Name | Data Type | Physical Unit | Allowed Values / Missing Semantics | Description |
| :--- | :--- | :---: | :--- | :--- |
| `record_id` | `string` | — | Non-null, unique (`RT-001`–`RT-215`) | Primary key matching `bst_zt_peak_migration_db.csv`. |
| `doi` | `string` | — | Non-null (201 unique) | Verified publication DOI. |
| `first_author` | `string` | — | Non-null (169 unique) | First author name. |
| `year` | `int64` | yr | Non-null; range `1994–2027` | Publication year. |
| `period_era` | `string` | — | Non-null; 4 historical eras | Historical era bin. |
| `material_type` | `string` | — | Non-null; 3 material cohorts | Material system cohort (`p-BST 主表`, `n-BTS 辅表`, `经典 Bi2Te3 基线`). |
| `sample_label` | `string` | — | Non-null, 215 unique | Sample label inherited from primary DB. |
| `process_family` | `string` | — | Non-null; 7 classes | Harmonized synthesis process family. |
| `mechanism_family` | `string` | — | Non-null; 7 classes | Harmonized modification mechanism family. |
| `anisotropy_tier` | `string` | — | Non-null; 4 tiers | Crystallographic anisotropy credibility tier. |
| `migration_quadrant` | `string` | — | Non-null; 4 quadrants | Four-quadrant migration classification. |
| `data_source_type` | `string` | — | Non-null; 3 tiers | Full-text vs. abstract provenance. |
| `closure_status` | `string` | — | Non-null; 3 states | Algebraic closure gate status (`PASS_<=5%`, `FLAG_>5%`, `INCOMPLETE`). |
| `in_high_conf_core` | `boolean` | — | Non-null; `{True (159), False (56)}` | High-Confidence Core membership flag. |
| `left_boundary_censored` | `boolean` (nullable) | — | `{False (154), True (23), NaN (38)}` | Left-boundary censoring flag inherited from primary DB. |
| `T_rt_K` | `float64` | $\mathrm{K}$ | Non-null; range `294.0–323.1` | Evaluation temperature for RT transport physics (defaults to `300.0 K` if blank in DB). |
| `T_max_K` | `float64` (nullable) | $\mathrm{K}$ | `184` non-null; range `298.0–523.1`; `31` `NaN` | Peak $zT(T)$ temperature. |
| `T_shift_from_300K` | `float64` (nullable) | $\mathrm{K}$ | `184` non-null; range `-2.0–223.1`; `31` `NaN` | Offset of peak temperature above $300\;\mathrm{K}$: $T_{\max} - 300.0$. |
| `zT_max` | `float64` (nullable) | dimensionless | `195` non-null; range `0.35–2.28`; `20` `NaN` | Reported peak figure of merit $zT_{\max}$. |
| `zT_300K` | `float64` (nullable) | dimensionless | `117` non-null; range `0.15–2.28`; `98` `NaN` | Reported near-room-temperature figure of merit $zT_{300\;\mathrm{K}}$. |
| `R_RT` | `float64` (nullable) | dimensionless | `97` non-null; range `0.1974–1.0000`; `118` `NaN` | Room-temperature retention ratio $zT_{300\;\mathrm{K}} / zT_{\max}$. |
| `delta_T_max_K` | `float64` (nullable) | $\mathrm{K}$ | `91` non-null; range `-99.0–223.0`; `124` `NaN` | Paired peak shift $T_{\max,\mathrm{mod}} - T_{\max,\mathrm{ctrl}}$. |
| `lnR_zT_RT` | `float64` (nullable) | log-ratio | `84` non-null; range `-0.6419–1.4824`; `131` `NaN` | Paired log-gain at room temperature: $\ln(zT_{300\;\mathrm{K},\mathrm{mod}} / zT_{300\;\mathrm{K},\mathrm{ctrl}})$. |
| `lnR_zT_max` | `float64` (nullable) | log-ratio | `103` non-null; range `-0.7885–1.4572`; `112` `NaN` | Paired log-gain at peak temperature: $\ln(zT_{\max,\mathrm{mod}} / zT_{\max,\mathrm{ctrl}})$. |
| `S_300K_uVK` | `float64` (nullable) | $\mu\mathrm{V\,K}^{-1}$ | `89` non-null; range `-196.0–295.0`; `126` `NaN` | Extracted near-RT Seebeck coefficient. |
| `sigma_300K_Scm` | `float64` (nullable) | $\mathrm{S\,cm}^{-1}$ | `92` non-null; range `247.0–2350.0`; `123` `NaN` | Extracted near-RT electrical conductivity. |
| `kappa_300K_WmK` | `float64` (nullable) | $\mathrm{W\,m^{-1}\,K}^{-1}$ | `84` non-null; range `0.35–2.25`; `131` `NaN` | Extracted near-RT total thermal conductivity. |
| `p_H_300K_1e19` | `float64` (nullable) | $10^{19}\;\mathrm{cm}^{-3}$ | `67` non-null; range `0.48–11.5`; `148` `NaN` | Extracted room-temperature Hall carrier concentration. |
| `T_Smax_K` | `float64` (nullable) | $\mathrm{K}$ | `27` non-null; range `300.0–473.1`; `188` `NaN` | Verified interior Seebeck peak temperature $T(S_{\max})$. |
| `S_max_uVK` | `float64` (nullable) | $\mu\mathrm{V\,K}^{-1}$ | `26` non-null; range `170.0–350.0`; `189` `NaN` | Peak Seebeck magnitude $|S_{\max}|$ at $T(S_{\max})$. |
| `Eg_GS_eV` | `float64` (nullable) | $\mathrm{eV}$ | `23` non-null (`22` in core); range `0.1373–0.2765`; `192` `NaN` | Strict Goldsmid–Sharp apparent thermal gap $E_{g,\mathrm{GS}} = 2 e |S_{\max}| T(S_{\max})$ (never uses $T(zT_{\max})$). |
| `eta_SPB` | `float64` (nullable) | dimensionless | `89` non-null; range `-1.2996–2.2440`; `126` `NaN` | Exact reduced chemical potential $\eta = E_F / (k_B T)$ inverted from $|S_{300\;\mathrm{K}}|$ under SPB ($r=-1/2$). |
| `L_SPB_1e8` | `float64` (nullable) | $10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$ | `89` non-null (`83` in core); range `1.5299–1.8889`; `126` `NaN` | Exact elastic SPB Lorenz number $L_{\mathrm{SPB}}(\eta)$ in $10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$. |
| `kappa_e_L0_WmK` | `float64` (nullable) | $\mathrm{W\,m^{-1}\,K}^{-1}$ | `81` non-null; range `0.1815–1.8021`; `134` `NaN` | Electronic thermal conductivity under constant Sommerfeld limit: $\kappa_{e,L_0} = L_0 \sigma T_{\mathrm{rt}}$ ($L_0 = 2.45\times 10^{-8}$). |
| `kappa_res_L0_WmK` | `float64` (nullable) | $\mathrm{W\,m^{-1}\,K}^{-1}$ | `74` non-null; range `-0.4575–1.2733`; `141` `NaN` | Residual thermal conductivity $\kappa_{\mathrm{tot}} - \kappa_{e,L_0}$ (negative values flag unphysical $L_0$ over-subtraction). |
| `kappa_e_SPB_WmK` | `float64` (nullable) | $\mathrm{W\,m^{-1}\,K}^{-1}$ | `81` non-null; range `0.1148–1.3152`; `134` `NaN` | Elastic SPB electronic thermal conductivity $\kappa_{e,\mathrm{SPB}} = L_{\mathrm{SPB}} \sigma T_{\mathrm{rt}}$. |
| `kappa_res_SPB_WmK` | `float64` (nullable) | $\mathrm{W\,m^{-1}\,K}^{-1}$ | `74` non-null (`70` in core); range `-0.0465–1.5606`; `141` `NaN` | Elastic SPB residual thermal conductivity $\kappa_{\mathrm{res,SPB}} = \kappa_{\mathrm{tot}} - \kappa_{e,\mathrm{SPB}} = \kappa_L + \kappa_b$. |
| `kappa_res_f080_WmK` | `float64` (nullable) | $\mathrm{W\,m^{-1}\,K}^{-1}$ | `74` non-null; range `0.1188–1.6825`; `141` `NaN` | Inelastic residual thermal conductivity at $f = 0.80$: $\kappa_{\mathrm{tot}} - 0.80 \kappa_{e,\mathrm{SPB}}$. |
| `kappa_res_f070_WmK` | `float64` (nullable) | $\mathrm{W\,m^{-1}\,K}^{-1}$ | `74` non-null; range `0.2014–1.7434`; `141` `NaN` | Inelastic residual thermal conductivity at $f = 0.70$: $\kappa_{\mathrm{tot}} - 0.70 \kappa_{e,\mathrm{SPB}}$. |
| `L0_kres_underest_pct` | `float64` (nullable) | $\%$ | `73` non-null (`69` in core); range `10.73–329.74`; `142` `NaN` | Percentage underestimation of $\kappa_{\mathrm{res}}$ caused by assuming $L_0$: $100 \times (\kappa_{\mathrm{res,SPB}} - \kappa_{\mathrm{res},L_0}) / \kappa_{\mathrm{res,SPB}}$ (requires $\kappa_{\mathrm{res,SPB}} > 0$). |
| `L0_negative_kres_flag` | `boolean` (nullable) | — | `{False (70), True (4), NaN (141)}` | `True` if adopting constant $L_0$ yields an unphysical $\kappa_{\mathrm{res},L_0} \le 0$. |
| `SPB_admissible_all_f` | `boolean` (nullable) | — | `{True (73), False (1), NaN (141)}` | `True` if $\kappa_{\mathrm{tot}} - f \kappa_{e,\mathrm{SPB}} > 0$ across every $f \in [0.70, 1.00]$. |
| `mu_W_300K_cm2Vs` | `float64` (nullable) | $\mathrm{cm^2\,V^{-1}\,s^{-1}}$ | `81` non-null (`75` in core); range `57.74–906.12`; `134` `NaN` | Snyder analytical weighted mobility $\mu_W$ at `T_rt_K` from $(|S|, \sigma, T_{\mathrm{rt}})$. |
| `B_SPB_300K` | `float64` (nullable) | dimensionless | `73` non-null (`69` in core, `65` in p-BST core); range `0.0619–3.2391`; `142` `NaN` | Dimensionless SPB thermoelectric quality factor $B_{\mathrm{SPB}} \propto \mu_W T_{\mathrm{rt}} / \kappa_{\mathrm{res,SPB}}$ (requires $\kappa_{\mathrm{res,SPB}} > 0$). |
| `B_f080_300K` | `float64` (nullable) | dimensionless | `74` non-null; range `0.0577–3.8720`; `141` `NaN` | Thermoelectric quality factor evaluated with inelastic $\kappa_{\mathrm{res}}(f=0.80)$. |
| `r_H_SPB` | `float64` (nullable) | dimensionless | `51` non-null (`49` in core); range `1.0821–1.1615`; `164` `NaN` | Exact SPB Hall scattering factor $r_H(\eta) = \frac{3}{2} F_{1/2}(\eta) F_{-1/2}(\eta) / [2 F_0(\eta)^2]$. |
| `mstar_dos_me` | `float64` (nullable) | $m_e$ | `51` non-null (`49` in core, `48` in p-BST core); range `0.4860–3.1230`; `164` `NaN` | SPB density-of-states effective mass $m_d^* / m_e$ solved from $(S, p_H, T_{\mathrm{rt}})$. |
| `ctrl_mu_W_300K_cm2Vs` | `float64` (nullable) | $\mathrm{cm^2\,V^{-1}\,s^{-1}}$ | `49` non-null; range `76.75–563.75`; `166` `NaN` | Weighted mobility $\mu_W$ of the paired internal control sample. |
| `ctrl_kappa_res_SPB_WmK` | `float64` (nullable) | $\mathrm{W\,m^{-1}\,K}^{-1}$ | `49` non-null; range `-0.0788–1.1600`; `166` `NaN` | Elastic SPB residual thermal conductivity of the paired internal control sample. |
| `delta_ln_muW` | `float64` (nullable) | log-ratio | `49` non-null; range `-0.6644–1.0869`; `166` `NaN` | Paired electronic gain axis: $\Delta \ln \mu_W = \ln(\mu_{W,\mathrm{mod}} / \mu_{W,\mathrm{ctrl}})$. |
| `delta_ln_kres_SPB` | `float64` (nullable) | log-ratio | `48` non-null; range `-1.7487–0.6905`; `167` `NaN` | Paired thermal-transport axis: $\Delta \ln \kappa_{\mathrm{res,SPB}} = \ln(\kappa_{\mathrm{res,mod}} / \kappa_{\mathrm{res,ctrl}})$ (negative = thermal suppression). |
| `paired_kres_drop_L0` | `boolean` (nullable) | — | `{True (37), False (12), NaN (166)}` | `True` if both mod & ctrl have $\kappa_{\mathrm{res},L_0} > 0$ and $\kappa_{\mathrm{res},L_0,\mathrm{mod}} < \kappa_{\mathrm{res},L_0,\mathrm{ctrl}}$. |
| `paired_kres_drop_SPB` | `boolean` (nullable) | — | `{True (37), False (12), NaN (166)}` (`47` non-null in core: `37` True) | `True` if elastic SPB ($f = 1.00$) shows strictly positive $\kappa_{\mathrm{res,mod}} < \kappa_{\mathrm{res,ctrl}}$. |
| `paired_kres_drop_f075` | `boolean` (nullable) | — | `{True (35), False (14), NaN (166)}` (`47` non-null in core: `35` True) | `True` if common inelastic $f = 0.75$ preserves $\kappa_{\mathrm{res,mod}} < \kappa_{\mathrm{res,ctrl}}$. |
| `paired_kres_drop_all_common_f` | `boolean` (nullable) | — | `{True (34), False (15), NaN (166)}` (`47` non-null in core: `34` True) | `True` if $\kappa_{\mathrm{res,mod}}(f) < \kappa_{\mathrm{res,ctrl}}(f)$ holds for EVERY common $f \in \{0.70, 0.75, \dots, 1.00\}$. |
| `paired_kres_drop_all_asym_f` | `boolean` (nullable) | — | `{True (24), False (25), NaN (166)}` (`47` non-null in core: `24` True) | `True` if $\kappa_{\mathrm{res,mod}}(f_{\mathrm{mod}}) < \kappa_{\mathrm{res,ctrl}}(f_{\mathrm{ctrl}})$ holds across ALL asymmetric pairs $(f_{\mathrm{mod}}, f_{\mathrm{ctrl}}) \in [0.70, 1.00]^2$. |
| `m_modified_doses` | `float64` (nullable) | count | `50` non-null (`48` in p-BST core); range `1.0–15.0`; `165` `NaN` | Number of modified candidates tested against a shared control (inherited from DB). |

---

## 4. `zt_temperature_curves.csv`

- **Shape:** `398` rows $\times$ `12` columns
- **Primary Key / Granularity:** `(doi, sample_label, T_K)` — 1 row = 1 unextrapolated measured $(T, zT)$ point across **48 temperature-dependent curves** from 21 unique DOIs (all `p-BST 主表`, spanning 1996–2025).
- **Important Note:** All points strictly reflect published experimental measurements (audited tables or visually verified primary-PDF curve readings) with zero extrapolation outside $[T_{\mathrm{start}}, T_{\mathrm{end}}]$.

| Column Name | Data Type | Physical Unit | Allowed Values / Missing Semantics | Description |
| :--- | :--- | :---: | :--- | :--- |
| `doi` | `string` | — | Non-null (21 unique DOIs) | Verified DOI of the source publication. |
| `study` | `string` | — | Non-null (22 study short labels) | Author-year shorthand label (note: `Zhou 2025` visual milestone curve and `Min Zhou 2025` audited series share DOI `10.1038/s41467-025-62611-2`). |
| `period_era` | `string` | — | Non-null; `{'2018-2026' (308), '2008-2017' (55), '2000-2007' (18), '1980-1999' (17)}` | Historical era of the source curve. |
| `material_type` | `string` | — | Non-null; `{'p-BST 主表' (398)}` | Material cohort (exclusively p-type BST). |
| `sample_role` | `string` | — | Non-null; `{'mod' (264), 'ctrl' (134)}` | Indicates whether the curve belongs to a modified/target sample (`mod`) or baseline control (`ctrl`). |
| `sample_label` | `string` | — | Non-null (47 unique labels; 48 unique `(doi, sample_label)` series) | Specific specimen label within the publication. |
| `anisotropy_axis` | `string` | — | Non-null; `{'严格同轴匹配' (334), '未报告测试方向' (64)}` | Crystallographic anisotropy tier of the curve. |
| `T_K` | `float64` | $\mathrm{K}$ | Non-null; range `150.0–573.0` | Absolute measurement temperature $T$. |
| `zT` | `float64` | dimensionless | Non-null; range `0.12–2.28` | Measured dimensionless figure of merit $zT(T)$ at `T_K`. |
| `T_start_K` | `float64` | $\mathrm{K}$ | Non-null; range `150.0–313.0` | Lowest measured temperature on that curve series. |
| `left_boundary_censored` | `boolean` | — | Non-null; `{False (352), True (46)}` | `True` if the curve starts at $\ge 295\;\mathrm{K}$ and peaks monotonically at its left boundary. |
| `source_method` | `string` | — | Non-null (17 provenance tags, e.g., `core14_audited_curve`, `visual_pdf_fig4f`) | Exact figure/table extraction method verifying point provenance. |

---

## 5. `curve_window_integrals.csv`

- **Shape:** `48` rows $\times$ `22` columns
- **Primary Key / Granularity:** `(doi, sample_label)` — 1 row = 1 curve series aggregated from `zt_temperature_curves.csv` by `scripts/14_step3_migration_statistics.py`.
- **Rank-Inversion Subset Rule:** `28` `mod` rows span both `300–350 K` and `300–450 K`; excluding the single overlapping visual milestone curve `Zhou 2025 | SGF-RM BST-1 (||SG)` (whose underlying series is already represented by `Min Zhou 2025 | BST-1` under the same DOI) yields the **27 unique modified curves** ranked in Section 3.2 and Figure 4d.

| Column Name | Data Type | Physical Unit | Allowed Values / Missing Semantics | Description |
| :--- | :--- | :---: | :--- | :--- |
| `doi` | `string` | — | Non-null (21 unique DOIs) | Verified publication DOI. |
| `study` | `string` | — | Non-null (22 labels) | Study short label. |
| `period_era` | `string` | — | Non-null; `{'2018-2026' (37), '2008-2017' (7), '2000-2007' (2), '1980-1999' (2)}` | Historical era bin. |
| `material_type` | `string` | — | Non-null; `{'p-BST 主表' (48)}` | Material cohort. |
| `sample_role` | `string` | — | Non-null; `{'mod' (32), 'ctrl' (16)}` | Modified vs. control sample designation. |
| `sample_label` | `string` | — | Non-null (47 unique strings; 48 unique `(doi, sample_label)` keys) | Specimen identifier. |
| `anisotropy_axis` | `string` | — | Non-null; `{'严格同轴匹配' (41), '未报告测试方向' (7)}` | Anisotropy verification tier. |
| `n_points` | `int64` | count | Non-null; range `5–13` | Number of measured $(T, zT)$ points in the curve. |
| `T_start_K` | `float64` | $\mathrm{K}$ | Non-null; range `150.0–313.0` | Minimum measured temperature on the curve. |
| `T_end_K` | `float64` | $\mathrm{K}$ | Non-null; range `400.0–573.0` | Maximum measured temperature on the curve. |
| `T_max_K` | `float64` | $\mathrm{K}$ | Non-null; range `298.0–473.0` | Measured temperature at maximum $zT$ along the curve. |
| `zT_max` | `float64` | dimensionless | Non-null; range `0.7200–2.2800` | Peak $zT$ along the curve. |
| `T_rt_K` | `float64` (nullable) | $\mathrm{K}$ | `46` non-null (`298.0–303.0`); `2` `NaN` | Measured temperature inside `[295, 305] K` (`NaN` for curves starting at `313 K`, e.g., Bano 2021). |
| `zT_rt` | `float64` (nullable) | dimensionless | `46` non-null (`0.5100–2.2800`); `2` `NaN` | Measured $zT$ at `T_rt_K`. |
| `R_RT` | `float64` (nullable) | dimensionless | `46` non-null (`0.6179–1.0000`); `2` `NaN` | Curve-level room-temperature retention ratio $zT_{\mathrm{rt}} / zT_{\max}$. |
| `left_boundary_censored` | `boolean` | — | Non-null; `{False (42), True (6)}` | `True` if curve peaks monotonically at $T_{\mathrm{start}} \ge 295\;\mathrm{K}$. |
| `zT_avg_250_320K` | `float64` (nullable) | dimensionless | `2` non-null (`0.5044–0.8730`); `46` `NaN` | Exact unextrapolated trapezoidal average over $250\text{–}320\;\mathrm{K}$ (non-null strictly for sub-ambient curves, i.e., Navrátil 1996). |
| `zT_avg_300_350K` | `float64` (nullable) | dimensionless | `46` non-null (`0.5775–2.1245`); `2` `NaN` | Exact trapezoidal average over the near-room-temperature cooling window $300\text{–}350\;\mathrm{K}$ ($\pm 3.5\;\mathrm{K}$ endpoint tolerance, zero extrapolation). |
| `zT_avg_300_400K` | `float64` (nullable) | dimensionless | `46` non-null (`0.6300–1.9783`); `2` `NaN` | Exact trapezoidal average over $300\text{–}400\;\mathrm{K}$. |
| `zT_avg_300_450K` | `float64` (nullable) | dimensionless | `40` non-null (`0.6537–1.8436`); `8` `NaN` | Exact trapezoidal average over the mid-temperature generation window $300\text{–}450\;\mathrm{K}$ (`NaN` if $T_{\mathrm{end}} < 446.5\;\mathrm{K}$). |
| `window_ratio_300_350_over_max` | `float64` (nullable) | dimensionless | `46` non-null (`0.6968–0.9943`); `2` `NaN` | Ratio $zT_{\mathrm{avg}}(300\text{–}350\;\mathrm{K}) / zT_{\max}$. |
| `source_method` | `string` | — | Non-null (17 provenance tags) | Curve digitization/table provenance tag. |

---

## 6. `lorenz_inelastic_sensitivity.csv`

- **Shape:** `518` rows $\times$ `14` columns
- **Primary Key / Granularity:** `(record_id, f_inelastic)` — `74` records with complete room-temperature $(S, \sigma, \kappa)$ tuples $\times$ `7` inelastic scaling factors $f \in \{0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00\}$.
- **Stratification:** `490` rows (`70` records $\times$ 7 levels) belong to `in_high_conf_core == True`; `343` rows (`49` paired experiments $\times$ 7 levels, of which `47` pairs = `329` rows are in the High-Confidence Core) have paired control transport data.

| Column Name | Data Type | Physical Unit | Allowed Values / Missing Semantics | Description |
| :--- | :--- | :---: | :--- | :--- |
| `record_id` | `string` | — | Non-null (74 unique IDs) | Foreign key to `bst_zt_peak_migration_db.csv`. |
| `doi` | `string` | — | Non-null (65 unique DOIs) | Verified publication DOI. |
| `first_author` | `string` | — | Non-null (62 unique) | First author name. |
| `year` | `int64` | yr | Non-null; range `1994–2027` | Publication year. |
| `in_high_conf_core` | `boolean` | — | Non-null; `{True (490), False (28)}` | High-Confidence Core inclusion flag. |
| `anisotropy_tier` | `string` | — | Non-null; 4 anisotropy tiers | Anisotropy verification tier. |
| `f_inelastic` | `float64` | dimensionless | Non-null; `{0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00}` (74 rows each) | Inelastic Lorenz scaling factor $f = L_{\mathrm{eff}} / L_{\mathrm{SPB}}$. |
| `L_eff_1e8` | `float64` | $10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$ | Non-null; range `1.0728–1.8889` | Effective Lorenz number $L_{\mathrm{eff}} = f \cdot L_{\mathrm{SPB}}$ in $10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$. |
| `kappa_e_mod_WmK` | `float64` | $\mathrm{W\,m^{-1}\,K}^{-1}$ | Non-null; range `0.0809–1.3152` | Modified-sample electronic thermal conductivity $\kappa_e(f) = f \cdot L_{\mathrm{SPB}} \sigma T_{\mathrm{rt}}$. |
| `kappa_res_mod_WmK` | `float64` | $\mathrm{W\,m^{-1}\,K}^{-1}$ | Non-null; range `-0.0465–1.7434` | Modified-sample residual thermal conductivity $\kappa_{\mathrm{tot}} - \kappa_e(f)$. |
| `admissible_mod` | `boolean` | — | Non-null; `{True (516), False (2)}` | `True` if $\kappa_{\mathrm{res,mod}}(f) > 0$ (physically admissible non-negative lattice+bipolar component). |
| `kappa_res_ctrl_WmK` | `float64` (nullable) | $\mathrm{W\,m^{-1}\,K}^{-1}$ | `343` non-null (`-0.0788–1.2170`); `175` `NaN` | Paired control-sample residual thermal conductivity at the same $f$ (`NaN` for unpaired records). |
| `paired_kres_reduced` | `boolean` (nullable) | — | `{True (252), False (91), NaN (175)}` | `True` if both mod and ctrl are admissible ($>0$) and $\kappa_{\mathrm{res,mod}}(f) < \kappa_{\mathrm{res,ctrl}}(f)$. |
| `delta_kres_pct` | `float64` (nullable) | $\%$ | `341` non-null (`-82.60–347.34`); `177` `NaN` | Relative paired residual-conductivity change $100 \times (\kappa_{\mathrm{res,mod}} - \kappa_{\mathrm{res,ctrl}}) / \kappa_{\mathrm{res,ctrl}}$ (`NaN` if unpaired or $\kappa_{\mathrm{res,ctrl}} \le 0$). |

---

## 7. `device_cooling_validation.csv`

- **Shape:** `15` rows $\times$ `27` columns
- **Primary Key / Granularity:** `study` (1 row = 1 experimental single-stage Peltier cooling test point across `8` unique publications; generated by `scripts/15_step4_cooling_device_validation.py`).
- **Stratification:** `11` near-ambient module benchmarks (`T_h_K <= 305.0`, i.e., $T_h \in [298, 303]\;\mathrm{K}$, summarized in Table 3 & Fig. 10a) + `4` elevated-$T_h$ control points (`T_h_K` $\in \{323, 347, 348, 350\}\;\mathrm{K}$) illustrating hot-side temperature inflation.

| Column Name | Data Type | Physical Unit | Allowed Values / Missing Semantics | Description |
| :--- | :--- | :---: | :--- | :--- |
| `study` | `string` | — | Non-null, 15 unique strings | Module study and test-condition identifier. |
| `doi` | `string` | — | Non-null (8 unique DOIs) | Verified publication DOI. |
| `scale` | `string` | — | Non-null (6 architecture classes: Macro 127-pair, Micro 28/18-pair, Compact 7-pair) | Module pair count and physical footprint scale. |
| `T_h_K` | `float64` | $\mathrm{K}$ | Non-null; range `298.0–350.0` | Experimental hot-side heat-sink temperature $T_h$. |
| `dT_max_exp_K` | `float64` | $\mathrm{K}$ | Non-null; range `59.00–89.30` | Experimentally measured maximum no-load cooling differential $\Delta T_{\max,\mathrm{exp}}$. |
| `T_c_exp_K` | `float64` | $\mathrm{K}$ | Non-null; range `219.00–274.00` | Experimental minimum cold-side temperature $T_{c,\mathrm{exp}} = T_h - \Delta T_{\max,\mathrm{exp}}$. |
| `p_leg` | `string` | — | Non-null (10 p-leg materials) | Description of the p-type thermoelectric leg. |
| `T_max_p_K` | `float64` | $\mathrm{K}$ | Non-null; range `316.0–373.0` | Peak $zT(T)$ temperature of the p-type leg. |
| `zT_p_near_Th` | `float64` | dimensionless | Non-null; range `0.98–1.72` | Material $zT$ of the p-type leg evaluated near $T_h$. |
| `n_leg` | `string` | — | Non-null (7 n-leg materials) | Description of the paired n-type thermoelectric leg. |
| `n_leg_source` | `string` | — | Non-null; `{'commercial_nBTS_sensitivity_0.70_0.90' (12), 'paper_reported_Mg3Bi2_RT_range' (1), 'paper_reported_Mg3Bi2_350K_range' (1), 'paper_reported_n_leg_exact' (1)}` | Provenance basis for the n-leg $zT_n$ sensitivity bracket. |
| `zT_n_lo` | `float64` | dimensionless | Non-null; range `0.70–1.15` | Lower-bound n-leg figure of merit $zT_{n,\mathrm{lo}}$. |
| `zT_n_mid` | `float64` | dimensionless | Non-null; range `0.75–1.25` | Midpoint n-leg figure of merit $zT_{n,\mathrm{mid}}$. |
| `zT_n_hi` | `float64` | dimensionless | Non-null; range `0.85–1.30` | Upper-bound n-leg figure of merit $zT_{n,\mathrm{hi}}$. |
| `zT_couple_lo` | `float64` | dimensionless | Non-null; range `0.8341–1.1536` | Coupled couple figure of merit $[(\sqrt{zT_p}+\sqrt{zT_{n,\mathrm{lo}}})/2]^2$. |
| `zT_couple_mid` | `float64` | dimensionless | Non-null; range `0.8877–1.2165` | Midpoint p–n coupled figure of merit $zT_{\mathrm{couple,mid}}$. |
| `zT_couple_hi` | `float64` | dimensionless | Non-null; range `0.9396–1.2771` | Upper-bound p–n coupled figure of merit $zT_{\mathrm{couple,hi}}$. |
| `Z_couple_mid_1e3_perK` | `float64` | $10^{-3}\;\mathrm{K}^{-1}$ | Non-null; range `3.425–4.851` | Self-consistent midpoint dimensional figure of merit $Z_{\mathrm{couple}} = zT_{\mathrm{couple,mid}} / [(T_h + T_{c,\mathrm{ideal}})/2]$. |
| `T_c_ideal_mid_K` | `float64` | $\mathrm{K}$ | Non-null; range `201.51–246.19` | Self-consistent ideal cold-side temperature $T_h / \sqrt{1 + zT_{\mathrm{couple,mid}}}$. |
| `dT_max_ideal_lo_K` | `float64` | $\mathrm{K}$ | Non-null; range `78.48–105.67` | Ideal adiabatic cooling differential at $zT_{\mathrm{couple,lo}}$. |
| `dT_max_ideal_mid_K` | `float64` | $\mathrm{K}$ | Non-null; range `81.65–109.15` | Ideal adiabatic cooling differential at $zT_{\mathrm{couple,mid}}$. |
| `dT_max_ideal_hi_K` | `float64` | $\mathrm{K}$ | Non-null; range `84.59–112.36` | Ideal adiabatic cooling differential at $zT_{\mathrm{couple,hi}}$. |
| `dT_naive_p_only_K` | `float64` | $\mathrm{K}$ | Non-null; range `86.80–127.91` | Naive single-p-leg upper bound (computed solely to quantify the $+10\text{–}20\;\mathrm{K}$ inflation from neglecting the n-leg). |
| `derating_ratio_mid_pct` | `float64` | $\%$ | Non-null; range `72.0–85.2` | Midpoint empirical device retention ratio $\eta_{\Delta T} = 100 \times \Delta T_{\max,\mathrm{exp}} / \Delta T_{\max,\mathrm{ideal,mid}}$. |
| `derating_ratio_lo_bound_pct` | `float64` | $\%$ | Non-null; range `69.4–82.2` | Lower retention bound (evaluated against `dT_max_ideal_hi_K`). |
| `derating_ratio_hi_bound_pct` | `float64` | $\%$ | Non-null; range `73.4–88.6` | Upper retention bound (evaluated against `dT_max_ideal_lo_K`). |
| `note` | `string` | — | Non-null (15 audit notes) | Primary-source figure/table verification and architecture notes. |

---

## 8. `cooling_counterfactual_simulation.csv`

- **Shape:** `22` rows $\times$ `13` columns
- **Primary Key / Granularity:** `(sample, n_leg_scenario)` — `11` representative p-BST benchmarks across 3 peak-temperature regimes $\times$ `2` standardized n-leg tiers (`commercial_n0.80` vs. `advanced_n1.20`), all evaluated identically at $T_h = 300.0\;\mathrm{K}$ and realistic $80\%$ device retention ($\eta_{\Delta T} = 0.80$).

| Column Name | Data Type | Physical Unit | Allowed Values / Missing Semantics | Description |
| :--- | :--- | :---: | :--- | :--- |
| `regime` | `string` | — | Non-null; `{'RT-Anchored / Left-Shifted' (10), 'Right-Shifted (High-T Peak)' (6), 'Mid-T Transition' (6)}` | Peak-temperature regime of the p-type BST alloy. |
| `sample` | `string` | — | Non-null (11 p-BST milestones, 2 rows each) | Benchmark p-type alloy name. |
| `doi` | `string` | — | Non-null (11 unique DOIs) | Verified publication DOI of the p-BST alloy. |
| `T_max_K` | `float64` | $\mathrm{K}$ | Non-null; range `300.0–473.1` | Peak $zT(T)$ temperature of the p-BST alloy. |
| `zT_max` | `float64` | dimensionless | Non-null; range `1.006–1.970` | Headline peak $zT_{\max}$ of the p-BST alloy. |
| `zT_RT` | `float64` | dimensionless | Non-null; range `0.625–1.720` | Near-room-temperature $zT_{\mathrm{RT}}$ used in the $T_h = 300\;\mathrm{K}$ cooling simulation. |
| `R_RT` | `float64` | dimensionless | Non-null; range `0.594–1.000` | Room-temperature retention ratio $zT_{\mathrm{RT}} / zT_{\max}$. |
| `n_leg_scenario` | `string` | — | Non-null; `{'commercial_n0.80' (11), 'advanced_n1.20' (11)}` | Paired n-leg performance scenario. |
| `zT_n` | `float64` | dimensionless | Non-null; `{0.80, 1.20}` | Assigned near-RT figure of merit of the paired n-type leg. |
| `zT_couple` | `float64` | dimensionless | Non-null; range `0.7098–1.4483` | Matched p–n coupled figure of merit $[(\sqrt{zT_{\mathrm{RT}}}+\sqrt{zT_n})/2]^2$. |
| `T_c_ideal_K` | `float64` | $\mathrm{K}$ | Non-null; range `191.73–229.43` | Ideal self-consistent cold-side temperature at $T_h = 300\;\mathrm{K}$. |
| `dT_max_ideal_K` | `float64` | $\mathrm{K}$ | Non-null; range `70.57–108.27` | Ideal adiabatic maximum cooling differential $300.0 - T_{c,\mathrm{ideal}}$. |
| `dT_practical_est_80pct_K` | `float64` | $\mathrm{K}$ | Non-null; range `56.46–86.62` | Realistic single-stage module cooling differential at $80\%$ empirical retention ($0.80 \times \Delta T_{\max,\mathrm{ideal}}$). |
