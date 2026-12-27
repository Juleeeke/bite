# Preregistered Protocol: Metrology-Audited Paired Reassessment of p-Type BiₓSb₂₋ₓTe₃ Thermoelectric Gains (2008–2026)

> **Version**: v1.0 (Locked prior to full paired extraction & statistical synthesis)  
> **Target Format**: Data-Driven Research Article (Metrology & Reproducibility Audit — *Nature Communications* Article architecture)  
> **Scope Boundary**: Strictly restricted to **bulk and bulk-composite p-type BiₓSb₂₋ₓTe₃ (BST)** (2008–2026, plus pre-2008 classic anchors excluded from 2008–2026 paired meta-analysis). Thin films, flexible devices, mechanical Pareto frontiers, and machine-learning readiness are deferred outside the primary causal inference scope to preserve falsifiable focus.

---

## 1. Primary Falsifiable Research Question & Coupled Sub-Questions

### Primary Falsifiable Hypothesis (H0 / H1)
> **Under strict within-paper, same-form, same-temperature ($\Delta T \le 5\text{ K}$), and explicitly co-directional (`elec_direction == therm_direction`) pairing, how much of the reported $zT$ and $\kappa_L$ improvement in p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ (2008–2026) actually survives once we account for (i) direction non-disclosure and cross-direction mixing, (ii) the 15–20% combined $zT$ measurement uncertainty floor, (iii) weak control baselines, and (iv) co-varied processing factors?**

- **Falsifiability**: The audit hypothesis is explicitly falsifiable — if the majority of strictly co-directional, single-factor, physics-verified pairs retain pooled $\ln R_{zT} > \ln(1.20)$ independent of control-baseline weakness and Lorenz-number sensitivity, then reported laboratory gains are robust. Conversely, if a substantial fraction collapses under co-directional filtering, falls inside the 15–20% indistinguishability zone, correlates strongly with weak control baselines, or flips sign under Lorenz re-scaling, then field-level benchmarking suffers from systemic metrological inflation.

### Coupled Sub-Question 1: Lorenz-Number Sensitivity Stress Test (M5)
- Anchored to Candolfi et al. (*Nat. Commun.* 2025, `10.1038/s41467-025-66578-y`), who directly separated $\kappa_e$ and $\kappa_L$ in p-type $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ at 300 K via 14 T magnetic suppression and measured an anomalous inelastic Lorenz number $L \approx 1.1\text{–}1.5 \times 10^{-8}\text{ W}\cdot\Omega\cdot\text{K}^{-2}$ (median $\sim 1.25 \times 10^{-8}$), systematically below elastic SPB limits.
- **Test**: Across ALL paired samples with complete 300 K $(\sigma, S, \kappa_{\mathrm{tot}})$ triples, recompute $\kappa_L(L) = \kappa_{\mathrm{tot}} - L\sigma T$ uniformly across $L \in [1.1, 2.0] \times 10^{-8}\text{ W}\cdot\Omega\cdot\text{K}^{-2}$ (and also compare degenerate $L_0 = 2.44 \times 10^{-8}$) and quantify the exact fraction of claimed "$\kappa_L$ reduction" pairs that (a) remain robust ($\ln R_{\kappa_L} < -\ln(1.15)$ across the full band), (b) shrink into the indistinguishable zone, (c) reverse sign ($\kappa_{L,\mathrm{mod}} > \kappa_{L,\mathrm{ctrl}}$), or (d) produce physically impossible $\kappa_L \le 0$ or below the Cahill amorphous minimum ($\sim 0.31\text{ W m}^{-1}\text{K}^{-1}$).

### Coupled Sub-Question 2: Confounders, Electronic Decoupling & Evidence Grading (M4–M6)
1. **Weak-Baseline Confounding**: Quantify the relationship between claimed gain $\ln R_{zT}$ and control baseline strength $zT_{\mathrm{ctrl}}$ relative to reference bulk BST baselines (following Kumari et al. 2025 reference-composition benchmarking).
2. **Process Co-Variation & $C_p$ Method Covariates**: Quantify effect-size divergence between single-factor doping/compositing pairs vs. process-co-varied pairs, and audit specific-heat determination (`DSC_measured` vs. `Dulong_Petit` vs. `unspecified`).
3. **Hall-Independent $\mu_W$ vs. $r_H$-Sensitive SPB $m^*$**: Separate genuine electronic quality gains (via Snyder weighted mobility $\mu_W$ computed solely from $S$ and $\sigma$) from apparent SPB effective-mass shifts under Hall-factor sensitivity ($r_H = 1.0$ vs. acoustic-phonon $r_H(\eta) \in [1.0, 1.18]$).
4. **Formal Mechanism Evidence Grading (Grades A–D)**: Assign every major physical mechanism claim an explicit auditable Evidence Grade rather than uncritical narrative listing.

---

## 2. PRISMA 2020 Screening & Eligibility Rules

1. **Identification**: Local bibliographic corpus ($N = 300$ records in `papers.csv`, 1966–2026) → local full-text verified PDF archive ($N = 124$: 123 indexed PDFs + 1 competitor review PDF).
2. **Full-Text Scope Screening**:
   - Exclude non-bulk/non-experimental categories from primary paired meta-analysis: thin films & thin-film composites, review articles, device-modeling-only papers, pure DFT theory papers, device-interface-only papers, non-English Russian papers, low-tier/preliminary/scanned-unreadable papers, and non-ambient/structural-only papers.
   - Retain eligible bulk & bulk-composite experimental p-type BST PDFs ($N_{\mathrm{bulk}}$).
3. **Paired Eligibility & Pilot Pairable-Rate Audit**:
   - A study is **paired-eligible** iff it reports at least one **within-paper unmodified control sample** (`is_control = True`) and at least one **modified treatment sample** (`reference_sample_id` explicitly linked to that control) of the same `material_form` (`bulk` or `composite`) measured at matched temperatures.
   - **Strict Co-Directional Eligibility** requires explicit disclosure of BOTH electrical measurement direction (`elec_direction`) and thermal diffusivity/conductivity measurement direction (`therm_direction`) with `elec_direction == therm_direction` (`perp_press`, `par_press`, or `par_growth`).

---

## 3. Relational Schema & Strict Physics Verification Protocol (Fixing M3 & M4.1)

### Mandatory Relational Fields
- **Sample-level**: `sample_id`, `paper_id`, `doi`, `first_author`, `pub_year`, `is_control`, `reference_sample_id`, `material_form`, `composition_nominal`, `process_route`, `changed_factor`, `co_varied_factors`, `mechanism_family`, `elec_direction`, `therm_direction`, `is_codirectional`, `cp_method`, `lorenz_model_reported`, `lorenz_val_1e8`.
- **Measurement-level**: `measurement_id`, `sample_id`, `temp_k`, `temp_bucket`, `S_uV_K`, `sigma_S_cm`, `PF_uW_cmK2`, `kappa_tot_W_mK`, `kappa_e_rep`, `kappa_L_rep`, `kappa_b_status` (`not_separated` | `model_fitted` | `direct_14T`), `zT_reported`, `zT_avg_reported`, `zT_avg_range`, `p_H_1e19`, `mu_H_cm2_Vs`, `r_H_assumed`, `extraction_method` (`table_verbatim` | `text_verbatim` | `dual_digitized_fig`), `page_num`, `source_location`, `verification_status`.

### Temperature Alignment Rule (M5)
- Room-temperature (RT) comparisons unify measurements within **$T_{\mathrm{RT}} = 300 \pm 5\text{ K}$** (295–305 K, e.g., 298, 300, 303, 303.15 K), always storing exact `temp_k` and verifying $|\Delta T_{\mathrm{mod-ctrl}}| \le 5\text{ K}$ within every pair.
- Peak comparisons (`paired_peak`) pair each sample's reported $zT_{\max}$ (recording $T_{\max,\mathrm{mod}}$ and $T_{\max,\mathrm{ctrl}}$ separately to expose peak-temperature shifts).
- Average comparisons (`paired_avg`) require **identical temperature integration windows** between control and modified sample.

### Four-State Physics Consistency Validator (Fixing M3)
No row without computable derived quantities may ever be labeled `pass`:
1. **`pass_checked`**: At least one cross-check (`PF vs S²σ`, `zT vs PF·T/κ_tot`, or `κ_e + κ_L vs κ_tot` with `κ_e < κ_tot`) is actually computable AND all computable checks pass within `≤ 5%` (`≤ 8%` for digitized plot readings) AND `κ_e < κ_tot`.
2. **`not_checkable`**: Insufficient co-reported transport variables in the same row to run any cross-check (e.g., paper only reports `zT_max` in text without co-tabulated `PF` and `κ_tot`). Strictly segregated from `pass_checked`.
3. **`warning`**: Cross-check passes with minor discrepancy (`5% < rel_diff ≤ 10%`), OR `elec_direction`/`therm_direction` unspecified, OR `κ_L < 0.31 W/(m·K)` (below Cahill limit), OR anomalous `L` outside `[1.45, 2.50]×10⁻⁸`.
4. **`fail`**: Physical inconsistency `> 10%` in `PF` or `zT` cross-check, OR `κ_e ≥ κ_tot` (negative inferred $\kappa_L$), OR explicit cross-direction mixing (`elec_direction != therm_direction`).

---

## 4. Pairing Rigor Tiers & Statistical Analysis Plan (M4.2–M4.6)

### Four Pairing Rigor Tiers
- **Tier 1 (`Strict Co-Directional Single-Factor`)**: Explicit `elec_direction == therm_direction`, `co_varied_factors == "none"`, and not `fail`.
- **Tier 2 (`Co-Directional Co-Varied`)**: Explicit `elec_direction == therm_direction`, but process route or multiple chemical/microstructural variables co-varied simultaneously.
- **Tier 3 (`Direction-Unreported Paired`)**: Within-paper control present, but `elec_direction` and/or `therm_direction` undisclosed (`unspecified`).
- **Tier 4 (`Cross-Directional / Physics-Fail`)**: Known `elec_direction != therm_direction` OR `physics_check_status == "fail"`.

### Effect Size, Non-Independence & Uncertainty Floor
1. **Effect Size**: Log response ratio $\ln R_Y = \ln(Y_{\mathrm{mod}} / Y_{\mathrm{ctrl}})$ (symmetric around 0; percentage change $= (e^{\ln R} - 1)\times 100\%$).
2. **Non-Independence**: Report BOTH:
   - **Primary Paper-Level Analysis** (one pre-specified primary optimal pair per paper — avoiding shared-control multiplicity), AND
   - **All-Pairs Paper-Clustered Random-Effects Model** (DerSimonian–Laird / paper-clustered hierarchical mean with 10,000-iteration paper-level cluster bootstrap 95% CIs).
3. **Measurement Uncertainty Indistinguishability Floor**:
   - Anchored to **Borup et al. 2015** (*Energy Environ. Sci.* 8, 423–435, DOI: `10.1039/c4ee01320d`, typical combined $zT$ uncertainty $\sim \pm 20\%$) and **Alleno et al. 2015** (*Rev. Sci. Instrum.* 86, 011301, DOI: `10.1063/1.4905250`, multi-lab round-robin relative standard uncertainties: 6% $S$, 8% $\rho$, 11% $\kappa$, **19% $zT$** [17% expanded 95% CL on mean]).
   - Pairs with $|\ln R_{zT}| < \ln(1.15)$ ($\pm 15\%$ conservative floor) and $|\ln R_{zT}| < \ln(1.20)$ ($\pm 20\%$ round-robin floor) are explicitly classified as **metrologically indistinguishable from null** (`indistinguishable_15pct` / `indistinguishable_20pct`).
4. **Weak-Baseline Confounding & Publication Bias**:
   - Regress $\ln R_{zT}$ on $zT_{\mathrm{ctrl}}$ (Pearson $r$, Spearman $\rho$, OLS slope & $p$-value, plus split at median/commercial reference $zT_{\mathrm{ctrl}} = 1.00$).
   - Funnel plot of $\ln R_{zT}$ vs. control precision / study variance proxy with Egger-style regression test and explicit count of null/negative published results ($\ln R_{zT} \le 0$).

---

## 5. Mechanism Evidence Grading Rubric (Fixing M6)

Each physical mechanism claim is graded **A (Strong Confirmed)**, **B (Moderate / Conditional)**, **C (Weak / Unverified)**, or **D (Refuted / Artifact-Dominated)** across six auditable criteria:
1. Within-paper single-factor control present;
2. Explicit co-directional measurement (`elec_direction == therm_direction`);
3. Paired gain exceeds the 15–20% measurement uncertainty floor on non-weak baselines ($zT_{\mathrm{ctrl}} \ge 0.90$);
4. Survives Lorenz sensitivity sweep ($L \in [1.1, 2.0]\times 10^{-8}$) without sign reversal (for thermal claims) OR shows Hall-independent $\mu_W$ gain / direct ARPES/DFT proof (for electronic claims);
5. Direct microstructural/spectroscopic verification (STEM, STPM, ARPES, XRD, 14 T Hall) rather than indirect post-hoc curve fitting;
6. Reproducibility & operational stability check (thermal cycling / aging / multi-sample statistics).
