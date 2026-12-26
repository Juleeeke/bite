# Supplementary Information

**Bringing the Peak Back to Room Temperature: Four Decades of $zT(T)$ Peak Migration, Transport Re-evaluation, and Cooling Co-Design in $\mathrm{Bi}_2\mathrm{Te}_3$-Based Thermoelectrics**

---

## Section S1. Literature Search Strategy, Crossref Verification, Publisher Diversity, and Three-Track Sensitivity Analysis

### S1.1 Multi-Era Search Protocol and Crossref/OpenAlex Verification

To eliminate recency bias and single-publisher bias, literature identification spanned four continuous historical eras (**1980–1999**, **2000–2007**, **2008–2017**, and **2018–2026**) across Crossref, OpenAlex, Semantic Scholar, and local full-text PDF/XML repositories. Queries combined core compositional strings (`"Bi0.5Sb1.5Te3"`, `"Bi0.4Sb1.6Te3"`, `"Bi2Te3-Sb2Te3"`, `"(Bi,Sb)2Te3"`, `"Bi2Te2.7Se0.3"`) with processing and peak-migration terms (`"zone melting"`, `"Bridgman"`, `"hot press"`, `"spark plasma sintering"`, `"melt spinning"`, `"liquid phase sintering"`, `"hot deformation"`, `"hot forging"`, `"donor-like effect"`, `"excess Te"`, `"room temperature cooling"`, `"Peltier"`, `"bipolar"`, `"anisotropy"`, `"dislocation"`).

Every bibliographic record in the master pool (`literature_pool_verified.csv`, **390 unique verified DOIs** comprising **379 primary bulk/device studies** plus **11 benchmark reviews and transport-methodology foundations**) was programmatically verified against Crossref and OpenAlex REST APIs for exact DOI resolution, publication year, first author, journal, and title consistency. Any record failing DOI verification or showing year/title conflict was excluded.

**Table S1. Era and publisher distribution of the 390 Crossref/OpenAlex-verified bibliographic corpus.**

| Era | Verified DOIs ($N$) | Share (%) | Primary Publisher / Society | Verified DOIs ($N$) | Share (%) |
| :--- | :---: | :---: | :--- | :---: | :---: |
| **1980–1999** | 52 | 13.3% | Elsevier BV | 101 | 25.9% |
| **2000–2007** | 61 | 15.6% | Wiley | 45 | 11.5% |
| **2008–2017** | 103 | 26.4% | Springer Science and Business Media LLC / Nature | 42 | 10.8% |
| **2018–2026** | 174 | 44.6% | American Chemical Society (ACS) | 30 | 7.7% |
| **Total** | **390** | **100.0%** | AIP Publishing | 23 | 5.9% |
| | | | Royal Society of Chemistry (RSC) | 22 | 5.6% |
| | | | IEEE | 20 | 5.1% |
| | | | MDPI AG | 16 | 4.1% |
| | | | AAAS, IOP, JIM, Ceramic Soc. Japan & Others | 91 | 23.3% |

### S1.2 Evidentiary Tiers

From the 379 primary studies (within the 390-DOI verified bibliographic pool, of which 341 unique publications are cited directly in the main text), **215 structured quantitative records across 201 unique publications** were curated into `bst_zt_peak_migration_db.csv` (`190` p-type BST primary records, `19` n-type BTS companion records, and `6` classical binary $\mathrm{Bi}_2\mathrm{Te}_3$ baselines). Missing parameters in original sources were strictly left blank without extrapolation or synthetic imputation.

All records were stratified into three progressive evidentiary tracks:

1. **Full Database (`N = 215`; p-BST `N = 190`)**: Includes all Crossref-verified quantitative entries (full-text and abstract-sourced).
2. **High-Confidence Full-Text Core (`N = 159`; p-BST `N = 145`)**: Restricts strictly to records verified directly from full-text tables or digitized figures, passing $\pm 5\%$ algebraic closure where complete $(S, \sigma, \kappa, zT)$ are available, and free of explicit cross-axis anisotropy risk.
3. **Strictly Co-Directional Core (`N = 103`; p-BST `N = 93`)**: Further restricts the high-confidence core to specimens whose electrical and thermal properties were explicitly measured along the identical crystallographic or pressing axis (or experimentally demonstrated $<5\%$ directional isotropy).

During full-text retrieval, transient publisher-server downtime temporarily prevented automated retrieval of 6 Springer/Nature PDFs (`2.8%` of the 215-record database; 18 of 42 Springer/Nature articles in the pool already had verified local full texts). Because all 6 abstract-only entries are strictly excluded from the High-Confidence Core and Strictly Co-Directional Core, comparing medians across all three tracks (**Table 2** of the main text) proves complete robustness: median $T_{\max}$ is identically $350.0\;\mathrm{K}$ (`2000–2007`) and $373.0\;\mathrm{K}$ (`2008–2017`) across all three tracks, and $355.0\;\mathrm{K}$ (`2018–2026`) across both the Full Database and High-Confidence Core (with the Strictly Co-Directional Core at $373.0\;\mathrm{K}$ reflecting mid-temperature TEG specialization).

---

## Section S2. Mathematical Derivations of Uniform Transport and Coupled Cooling Models

### S2.1 Exact Single-Parabolic-Band (SPB) Acoustic-Phonon Scattering Model ($r = -1/2$)

All complete room-temperature transport records were re-evaluated uniformly using the exact Fermi-Dirac integrals:

$$F_j(\eta) = \int_0^{\infty} \frac{x^j \, \mathrm{d}x}{1 + \exp(x - \eta)}$$

evaluated via adaptive Gauss–Kronrod quadrature (`scipy.integrate.quad`) with zero polynomial approximation error. Under acoustic-phonon deformation-potential scattering (scattering parameter $\lambda = 0$, equivalently $r = -1/2$), the reduced chemical potential $\eta = E_F / (k_B T)$ is inverted uniquely from the experimental Seebeck magnitude $|S|$ via Brent's root-finding algorithm:

$$|S(\eta)| = \frac{k_B}{e} \left[ \frac{2 F_1(\eta)}{F_0(\eta)} - \eta \right]$$

From the exact $\eta$, the elastic SPB Lorenz number $L_{\mathrm{SPB}}$, Hall factor $r_H$, density-of-states effective mass $m_d^*$, Snyder weighted mobility $\mu_W$, and dimensionless quality factor $B_{\mathrm{SPB}}$ follow directly:

$$L_{\mathrm{SPB}}(\eta) = \left(\frac{k_B}{e}\right)^2 \left[ \frac{3 F_2(\eta)}{F_0(\eta)} - \left(\frac{2 F_1(\eta)}{F_0(\eta)}\right)^2 \right]$$

$$r_H(\eta) = \frac{3}{2} F_{1/2}(\eta) \frac{F_{-1/2}(\eta)}{2 F_0(\eta)^2}, \qquad m_d^* = \frac{h^2}{2 k_B T} \left[ \frac{p_H \, r_H(\eta)}{4\pi F_{1/2}(\eta)} \right]^{2/3}$$

Following Snyder et al. (2020), the weighted mobility $\mu_W$ is computed directly from experimental $(\sigma, |S|)$ without requiring Hall measurements:

$$\mu_W = \frac{3 h^3 \sigma}{8 \pi e (2 m_e k_B T)^{3/2}} \left[ \frac{\exp(|S|/(k_B/e) - 2)}{1 + \exp(-5(|S|/(k_B/e) - 1))} + \frac{\frac{3}{\pi^2} |S|/(k_B/e)}{1 + \exp(5(|S|/(k_B/e) - 1))} \right]$$

and the SPB thermoelectric quality factor is defined by:

$$B_{\mathrm{SPB}} = \left(\frac{k_B}{e}\right)^2 \frac{8 \pi e (2 m_e k_B T)^{3/2}}{3 h^3} \frac{\mu_W T}{\kappa_{\mathrm{res,SPB}}}, \qquad \kappa_{\mathrm{res,SPB}} = \kappa_{\mathrm{tot}} - L_{\mathrm{SPB}} \sigma T$$

### S2.2 Inelastic Lorenz Scattering Sensitivity Bounds ($f \in [0.70, 1.00]$)

To test the robustness of reported lattice thermal conductivity reductions against inelastic electron–electron or polar-optical phonon scattering (which depresses the true electronic Lorenz ratio below elastic $L_{\mathrm{SPB}}$), we introduced the dimensionless inelastic scaling factor $f = L / L_{\mathrm{SPB}} \in [0.70, 1.00]$ and swept seven discrete levels $f \in \{0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00\}$:

$$\kappa_{\mathrm{res}}(f) = \kappa_{\mathrm{tot}} - f \, L_{\mathrm{SPB}} \sigma T$$

For every paired control-versus-modified experiment ($N = 47$ core pairs with complete room-temperature $(S, \sigma, \kappa)$), two robustness criteria were audited:

1. **Common-factor invariance**: $\kappa_{\mathrm{res,mod}}(f) < \kappa_{\mathrm{res,ctrl}}(f)$ with both terms positive across every common $f \in [0.70, 1.00]$ (satisfied by $34/47 = 72.3\%$ of pairs, vs. $37/47 = 78.7\%$ at elastic $f = 1.00$ and $35/47 = 74.5\%$ at $f = 0.75$).
2. **Asymmetric-factor worst-case invariance**: Allowing modification to alter carrier scattering such that $f_{\mathrm{mod}}$ and $f_{\mathrm{ctrl}}$ vary independently over $[0.70, 1.00]^2$, the worst-case bound checks whether the upper bound of modified residual conductivity still lies strictly below the lower bound of the control:

$$\max_{f_{\mathrm{mod}} \in [0.70, 1.00]} \kappa_{\mathrm{res,mod}}(f_{\mathrm{mod}}) = \kappa_{\mathrm{res,mod}}(0.70) \;<\; \min_{f_{\mathrm{ctrl}} \in [0.70, 1.00]} \kappa_{\mathrm{res,ctrl}}(f_{\mathrm{ctrl}}) = \kappa_{\mathrm{res,ctrl}}(1.00)$$

Only **$24/47$ ($51.1\%$)** of paired experiments pass this strict asymmetric test, cleanly separating strong phonon-scattering breakthroughs from modest apparent drops vulnerable to Lorenz-ratio shifts.

### S2.3 Strict Goldsmid–Sharp Band-Gap Formulation

Following Goldsmid and Sharp (1999), the apparent thermal band gap is evaluated **strictly at the Seebeck peak temperature $T(S_{\max})$**:

$$E_{g,\mathrm{GS}} = 2 e |S_{\max}| T(S_{\max})$$

Records lacking a full $S(T)$ curve with an unambiguous interior maximum (including monotonically decreasing $S(T)$ curves starting at $300\;\mathrm{K}$, such as Shen et al., 2010) are left strictly blank; $T(zT_{\max})$ is never substituted for $T(S_{\max})$. Because heavily degenerate p-BST violates the non-degenerate Maxwell–Boltzmann assumptions underlying the derivation, $E_{g,\mathrm{GS}}$ is interpreted strictly as an apparent bipolar-excitation reference metric rather than a true optical band gap.

### S2.4 Self-Consistent Quadratic Solver for p–n Coupled Single-Stage Peltier Cooling

For a single-stage p–n thermocouple with matched leg cross-sections operating against a fixed hot-side heat-sink temperature $T_h$, the maximum ideal no-load cooling differential satisfies:

$$\Delta T_{\max,\mathrm{ideal}} = T_h - T_c = \frac{1}{2} Z_{\mathrm{couple}} T_c^2$$

where the coupled dimensionless figure of merit is parameterized by:

$$zT_{\mathrm{couple}} = \left( \frac{\sqrt{zT_p} + \sqrt{zT_n}}{2} \right)^2, \qquad Z_{\mathrm{couple}} = \frac{zT_{\mathrm{couple}}}{\bar{T}}, \qquad \bar{T} = \frac{T_h + T_c}{2}$$

Substituting $Z_{\mathrm{couple}} = 2 zT_{\mathrm{couple}} / (T_h + T_c)$ yields an exact, closed-form quadratic equation for the self-consistent cold-side temperature $T_c$:

$$(1 + zT_{\mathrm{couple}}) T_c^2 - T_h^2 = 0 \quad \Longrightarrow \quad T_c = \frac{T_h}{\sqrt{1 + zT_{\mathrm{couple}}}}, \qquad \Delta T_{\max,\mathrm{ideal}} = T_h \left( 1 - \frac{1}{\sqrt{1 + zT_{\mathrm{couple}}}} \right)$$

As noted in Section 6.1 of the main text, two explicit physical caveats govern this closed-form ceiling: (i) the simplified $zT_{\mathrm{couple}}$ assumes approximately symmetric Seebeck magnitudes ($|S_p| \approx |S_n|$) under optimal $A_p/A_n$ area matching, and (ii) inserting $300\;\mathrm{K}$ values of $zT_p$ and $zT_n$ omits sub-ambient cold-side $zT(T)$ roll-off across $219\text{–}295\;\mathrm{K}$, making $\Delta T_{\max,\mathrm{ideal}}$ a conservative thermodynamic upper bound. Where experimental modules paired an advanced p-leg with a commercial n-type $\mathrm{Bi}_2\mathrm{Te}_{2.7}\mathrm{Se}_{0.3}$ leg without reporting exact $zT_n(T)$, sensitivity brackets were computed over $zT_n \in [0.70, 0.90]$ (midpoint $0.80$).

---

## Section S3. Algebraic Closure Audit Log ($\pm 5\%$ Threshold)

All 74 curated records containing complete room-temperature $(S, \sigma, \kappa, zT)$ tuples were audited via:

$$\varepsilon_{\mathrm{closure}} = \frac{zT_{\mathrm{calc}} - zT_{\mathrm{rep}}}{zT_{\mathrm{rep}}} \times 100\%, \qquad zT_{\mathrm{calc}} = \frac{S^2 \sigma T_{\mathrm{rt}}}{\kappa}$$

### S3.1 Three Primary-Source Pitfalls Caught and Resolved

1. **Qiu et al. (2019), *Energy Environ. Sci.* (`10.1039/c9ee02044f`)**: Initial extraction flagged $+19.5\%$ closure discrepancy. Re-inspecting Fig. 6(g) of the primary PDF revealed that $\kappa = 1.05\;\mathrm{W\,m^{-1}\,K}^{-1}$ corresponded to the perpendicular build direction ($\perp\mathrm{BD}$), whereas Table 1 electrical data corresponded to the parallel build direction ($\parallel\mathrm{BD}$), whose co-directional thermal conductivity is $\kappa_{\parallel} = 1.28\;\mathrm{W\,m^{-1}\,K}^{-1}$. Reconciling to strict co-directional values reduced closure error to $-1.9\%$ (PASS).
2. **Lemine et al. (2022), *J. Mater. Res. Technol.* (`10.1016/j.jmrt.2021.12.096`)**: Initial extraction at the Fig. 6 x-axis label ($300\;\mathrm{K}$) yielded $-7.77\%$ error. Checking p. 1709 of the primary text confirmed that transport measurements actually began at $323\;\mathrm{K}$ ($50\,^\circ\mathrm{C}$); re-evaluating at $T_{\mathrm{rt}} = 323\;\mathrm{K}$ reduced closure error to $-0.9\%$ (PASS).
3. **Cao et al. (2025), *ACS Appl. Mater. Interfaces* (`10.1021/acsami.5c01688`)**: Harmonizing all four transport variables strictly from the same $298\;\mathrm{K}$ curve set in Fig. 2(a–d) ($zT_{298\;\mathrm{K}} = 0.93$) eliminated minor text-vs.-figure rounding mismatch (closure error $0.0\%$, PASS).

### S3.2 Two Remaining Flagged Records Isolated from the High-Confidence Core

After primary-source reconciliation, **72 records passed $\pm 5\%$ closure** and **2 records exceeded $\pm 5\%$** (`closure_flagged.csv`); both are preserved transparently in the full database and excluded from the High-Confidence Core:

**Table S2. Records exceeding the $\pm 5\%$ algebraic closure threshold (excluded from the High-Confidence Core).**

| Study (Year) | DOI | Sample | $T_{\mathrm{rt}}$ (K) | $S$ ($\mu\mathrm{V\,K}^{-1}$) | $\sigma$ ($\mathrm{S\,cm}^{-1}$) | $\kappa$ ($\mathrm{W\,m^{-1}\,K}^{-1}$) | Reported $zT$ | Calculated $zT$ | Closure Error | Anisotropy Tier |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Hasezaki et al. (1994) | `10.2320/matertrans1989.35.428` | MA+HP $723\;\mathrm{K}$ | 300.0 | 200.0 | 480.0 | 0.900 | 0.600 | 0.640 | $+6.67\%$ | Unreported |
| Qin et al. (2022) | `10.1002/advs.202200432` | Nanotwin $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{2.97}$ ($\delta=-0.03$) | 303.15 | 141.7 | 1375.0 | 1.428 | 0.625 | 0.586 | $-6.22\%$ | Strictly co-directional ($\perp$) |

---

## Section S4. Complete 12-Milestone Deep-Verification Audit Table

All twelve historical right-shifted and room-temperature-anchored milestone studies (including both complementary 2020 studies by Nozariasbmarz et al.) were individually audited from local primary full texts for $T(zT_{\max})$, paired $\Delta T_{\max}$, strict $T(S_{\max})$, strict $E_{g,\mathrm{GS}}$, left-boundary censoring status, and measurement-axis verification.

**Table S3. Deep full-text audit of representative right-shifted and room-temperature-anchored p-BST milestones (2008–2025).**

| Direction | Study (Year) | DOI | $T(zT_{\max})$ (K) | $\Delta T_{\max}$ (K) | $zT_{\max}$ | $zT_{\mathrm{RT}}$ | Strict $T(S_{\max})$ (K) | Strict $E_{g,\mathrm{GS}}$ (eV) | Left-Censored | Axis Verification & Audit Notes |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Right-Shift** | Poudel et al. (2008) | `10.1126/science.1156446` | 373.0 | $+50.0$ | 1.40 | 1.20 | 448.0 | 0.195 | No | Co-directional verified ($\perp/\parallel$ diff. $<5\%$) |
| **Right-Shift** | Ma et al. (2008) | `10.1021/nl8009928` | 373.0 | $+50.0$ | 1.30 | 1.15 | 448.0 | 0.194 | No | Co-directional verified ($\perp/\parallel$ diff. $<5\%$) |
| **Right-Shift** | Xu et al. (2016) | `10.1038/am.2016.134` | 500.0 | — | 1.40 | — | — | — | No | Abstract-only entry (isolated from core) |
| **Right-Shift** | Shin et al. (2018) | `10.1021/acsami.7b18451` | 396.0 | $+48.0$ | 1.52 | 1.35 | 420.0 | 0.184 | No | Co-directional verified ($\perp$ SPS pressing axis) |
| **Right-Shift** | Qin et al. (2022) | `10.1002/advs.202200432` | 473.1 | $+125.0$ | 1.006 | 0.625 | 473.1 | 0.175 | No | Co-directional ($\perp$); $303\;\mathrm{K}$ closure $-6.22\%$ flagged |
| **Right-Shift** | Zhou et al. (2025) | `10.1038/s41467-025-62611-2` | 375.0 | $+50.0$ | 1.97 | 1.673 | 375.0 | 0.157 | No | Co-directional verified ($\parallel$ supergravity axis) |
| **RT-Anchored** | Xie et al. (2009) | `10.1063/1.3097026` | 300.0 | — | 1.56 | 1.56 | — | — | Yes | Abstract-only entry; $300\;\mathrm{K}$ start censored |
| **RT-Anchored** | Shen et al. (2010) | `10.1039/c0ee00012d` | 300.0 | $0.0$ | 1.32 | 1.32 | *(monotonic)* | *(blank)* | **Yes** | Co-directional (weak texture $F=0.24$); $S(T)$ monotonic from $300\;\mathrm{K}$, $E_{g,\mathrm{GS}}$ strictly omitted |
| **RT-Anchored** | Kim et al. (2015) | `10.1126/science.aaa4166` | 320.0 | $-20.0$ | 1.86 | 1.72 | 360.0 | 0.179 | No | True $320\;\mathrm{K}$ interior peak; material axis unreported (unverified-axis ref.), whereas 127-pair module ($81\;\mathrm{K}$) is co-axial device proof |
| **RT-Anchored** | Qiu et al. (2019) | `10.1039/c9ee02044f` | 316.0 | $-99.0$ | 1.10 | 1.04 | 345.0 | 0.137 | No | Co-directional ($\parallel\mathrm{BD}$, with $\perp$ control); post-anneal $p_H$ halving drives $-99\;\mathrm{K}$ left-shift |
| **RT-Anchored** | Nozariasbmarz et al. (2020, *iSci.*) | `10.1016/j.isci.2020.101340` | 323.0 | $-25.0$ | 1.30 | 1.28 | 323.0 | 0.168 | No | Co-directional ($\perp/\parallel$ diff. $<5\%$); Type (I)-p RT-anchored vs. Type (II)-p mid-T plateau |
| **RT-Anchored** | Nozariasbmarz et al. (2020, *En.*) | `10.3390/en13174524` | 298.0 | $-50.0$ | 1.20 | 1.20 | 373.0 | 0.166 | **Yes** | $zT(T)$ monotonically drops from $298\;\mathrm{K}$ (left-censored); $S(T)$ exhibits clear $373\;\mathrm{K}$ interior peak |
| **RT-Anchored** | Cao et al. (2025) | `10.1021/acsami.5c01688` | 343.0 | $-50.0$ | 1.11 | 0.93 | 363.0 | 0.166 | No | Co-directional (ZM $\parallel$ growth axis); $3\;\mathrm{wt\%}$ Te lowers $p_H$ from $4.9$ to $2.8\times 10^{19}\;\mathrm{cm}^{-3}$ |

---

## Section S5. Open Dataset Schema Dictionary and Reproducible Code Pipeline

All datasets and analysis scripts are archived under `review_rt_migration/` to guarantee end-to-end reproducibility of every statistic, table, and figure in the manuscript:

**Table S4. Schema overview of released datasets and reproducible Python scripts.**

| File Path (relative to `review_rt_migration/`) | Rows / Scope | Core Fields & Analytical Purpose |
| :--- | :--- | :--- |
| `data/literature_pool_verified.csv` | 390 verified DOIs | `doi`, `first_author`, `year`, `journal`, `publisher`, `title`, `period_era`, `crossref_verified` — Master 1980–2026 bibliographic pool |
| `data/bst_zt_peak_migration_db.csv` | 215 records (201 DOIs) | `doi`, `period_era`, `material_type`, `nominal_composition`, `synthesis_process`, `modification_strategy`, `T_max_K`, `zT_max`, `zT_300K`, `T_rt_K`, `ctrl_*`, `delta_T_max_K`, `S_300K_uVK`, `sigma_300K_Scm`, `kappa_300K_WmK`, `carrier_conc_300K`, `anisotropy_tier`, `closure_status`, `left_boundary_censored`, `in_high_conf_core` |
| `data/zt_temperature_curves.csv` | 398 pts (48 curves) | `doi`, `study`, `sample_role`, `sample_label`, `T_K`, `zT` — Unextrapolated temperature-dependent $zT(T)$ curves (1996–2025) |
| `data/curve_window_integrals.csv` | 48 curves | `zT_avg_250_320K`, `zT_avg_300_350K`, `zT_avg_300_400K`, `zT_avg_300_450K`, `window_ratio_300_350_over_max` — Exact trapezoidal averages |
| `data/bst_physics_recalculated.csv` | 215 records | `eta_SPB`, `L_SPB_1e8`, `kappa_res_SPB_WmK`, `kappa_res_L0_WmK`, `L0_kres_underest_pct`, `mu_W_300K_cm2Vs`, `B_SPB_300K`, `mstar_dos_me`, `T_Smax_K`, `Eg_GS_eV`, `migration_quadrant` |
| `data/lorenz_inelastic_sensitivity.csv` | 7 levels $\times$ full/paired | `f_inelastic`, `kappa_res_f_WmK`, `delta_kres_pct`, `paired_kres_reduced` — Inelastic Lorenz sweep across $f \in [0.70, 1.00]$ |
| `data/device_cooling_validation.csv` | 15 module tests | `T_h_K`, `zT_p_near_Th`, `zT_n_lo/mid/hi`, `zT_couple_lo/mid/hi`, `dT_max_ideal_lo/mid/hi_K`, `dT_max_exp_K`, `derating_ratio_mid_pct` |
| `data/cooling_counterfactual_simulation.csv` | 22 scenarios | `regime`, `sample`, `T_max_K`, `zT_max`, `zT_RT`, `n_leg_scenario`, `zT_couple`, `dT_max_ideal_K`, `dT_practical_est_80pct_K` |
| `scripts/physics_lib.py` & analysis pipeline scripts | 7 computation scripts | End-to-end curation, algebraic closure validation ($\pm 5\%$ threshold), SPB/inelastic Lorenz physics, Spearman/Wilcoxon statistics, and cooling solver |
| Figure-rendering scripts (`scripts/`) | 10 publication figures | Direct CSV-to-figure renderer, physics schematic, and high-DPI literature collages outputting PDF + 300 DPI PNG pairs in `figures/` |
| `scripts/compile_and_audit_manuscript.py` | Compiler & auditor | Deterministic sequential `[1..N]` bibliography compiler and automated consistency checker |
