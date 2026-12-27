# Supplementary Information

**Bringing the Peak Back to Room Temperature: Four Decades of $zT(T)$ Peak Migration, Transport Re-evaluation, and Cooling Co-Design in $\mathrm{Bi}_2\mathrm{Te}_3$-Based Thermoelectrics**

---

## Section S1. Literature Search Strategy, Crossref Verification, Publisher Diversity, and Evidentiary Stratification

### S1.1 Multi-Era Search Protocol and Crossref/OpenAlex Verification

To achieve broad historical and multi-publisher coverage across four continuous eras (**1980–1999**, **2000–2007**, **2008–2017**, and **2018–2026**), literature identification combined Crossref, OpenAlex, Semantic Scholar, and local full-text PDF/XML repositories. Queries paired compositional strings (`"Bi0.5Sb1.5Te3"`, `"Bi0.4Sb1.6Te3"`, `"Bi2Te3-Sb2Te3"`, `"(Bi,Sb)2Te3"`, `"Bi2Te2.7Se0.3"`) with processing and peak-migration terms (`"zone melting"`, `"Bridgman"`, `"hot press"`, `"spark plasma sintering"`, `"melt spinning"`, `"liquid phase sintering"`, `"hot deformation"`, `"hot forging"`, `"donor-like effect"`, `"excess Te"`, `"room temperature cooling"`, `"Peltier"`, `"bipolar"`, `"anisotropy"`, `"dislocation"`). Because continuous-$T$ sweeps and Hall measurements were far sparser in pre-2008 literature—and database indexing density differs substantially across decades—the `1980–2007` cohort is explicitly treated as a **purposively selected historical lineage and early baseline** rather than a uniform statistical sample.

Every bibliographic record in `literature_pool_verified.csv` (**390 unique verified DOIs**, comprising **377 primary bulk/device studies** plus **13 benchmark reviews and transport-methodology foundations**, after reclassifying review articles by Drabkin 2013 and Darwiche 2024) was programmatically verified against Crossref and OpenAlex REST APIs for exact DOI resolution, publication year, first author, journal, and title consistency.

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

### S1.2 Evidentiary Tiers and Abstract-Only Transparency

From the 377 primary studies (within the 390-DOI verified pool, of which **340 unique publications** are cited inline in the main manuscript), **215 structured quantitative records across 201 unique publications** were curated into `bst_zt_peak_migration_db.csv` (`190` p-type BST primary records, `19` n-type BTS companion records, and `6` classical binary $\mathrm{Bi}_2\mathrm{Te}_3$ baselines). Of these 201 quantitative-database DOIs, **184 are cited directly in the main text** and the remaining **17 are cataloged explicitly in Table S6** below. Missing parameters in original sources were left strictly blank without extrapolation or synthetic imputation.

All records were stratified into three progressive evidentiary tracks:

1. **Full Database (`N = 215`; p-BST `N = 190`)**: Includes all Crossref-verified quantitative entries (full-text plus 50 abstract-only/secondary rows across 49 DOIs).
2. **High-Confidence Full-Text Core (`N = 159`; p-BST `N = 145`)**: Restricts strictly to records verified directly from full-text tables or digitized figures, passing $\pm 5\%$ algebraic closure where complete $(S, \sigma, \kappa, zT)$ are available, and free of explicit cross-axis anisotropy risk.
3. **Strictly Co-Directional Core (`N = 103`; p-BST `N = 93`)**: Further restricts the high-confidence core to specimens whose electrical and thermal properties were explicitly measured along the identical crystallographic or pressing axis (or experimentally demonstrated $<5\%$ directional isotropy).

A total of **50 of 215 records (`23.3%`, across 49 DOIs)**—including 6 Springer/Nature articles temporarily inaccessible during automated PDF retrieval—derive from abstract-only or secondary sources (**Table S5**). Every single abstract-only/secondary entry is excluded from both the High-Confidence Core (`159`) and the Strictly Co-Directional Core (`103`). Comparing medians across all three tracks (**Table 2** of the main text) confirms that `2000–2007` ($350.0\;\mathrm{K}$) and `2008–2017` ($373.0\;\mathrm{K}$) are identical across all three tiers, while `2018–2026` shifts from $363.0\;\mathrm{K}$ (Full DB and Core) to $373.0\;\mathrm{K}$ (Strictly Co-Directional Core), highlighting the inclusion-rule sensitivity of the post-2018 aggregate trend.

---

## Section S2. Mathematical Derivations of Uniform Transport and Exact Harmonic Cooling Models

### S2.1 Exact Single-Parabolic-Band (SPB) Acoustic-Phonon Scattering Model ($r = -1/2$)

All complete room-temperature transport records were re-evaluated uniformly using the exact Fermi-Dirac integrals:

$$F_j(\eta) = \int_0^{\infty} \frac{x^j \, \mathrm{d}x}{1 + \exp(x - \eta)}$$

evaluated via adaptive Gauss–Kronrod quadrature (`scipy.integrate.quad`) with zero polynomial approximation error. Under acoustic-phonon deformation-potential scattering ($\lambda = 0$, equivalently $r = -1/2$), the reduced chemical potential $\eta = E_F / (k_B T)$ is inverted uniquely from the experimental Seebeck magnitude $|S|$ via Brent's root-finding algorithm:

$$|S(\eta)| = \frac{k_B}{e} \left[ \frac{2 F_1(\eta)}{F_0(\eta)} - \eta \right]$$

From exact $\eta$, the elastic SPB Lorenz number $L_{\mathrm{SPB}}$, Hall factor $r_H$, density-of-states effective mass $m_d^*$, Snyder weighted mobility $\mu_W$, and dimensionless quality factor $B_{\mathrm{SPB}}$ follow directly:

$$L_{\mathrm{SPB}}(\eta) = \left(\frac{k_B}{e}\right)^2 \left[ \frac{3 F_2(\eta)}{F_0(\eta)} - \left(\frac{2 F_1(\eta)}{F_0(\eta)}\right)^2 \right]$$

$$r_H(\eta) = \frac{3}{2} F_{1/2}(\eta) \frac{F_{-1/2}(\eta)}{2 F_0(\eta)^2}, \qquad m_d^* = \frac{h^2}{2 k_B T} \left[ \frac{p_H \, r_H(\eta)}{4\pi F_{1/2}(\eta)} \right]^{2/3}$$

Following Snyder et al. (2020), the weighted mobility $\mu_W$ is computed directly from experimental $(\sigma, |S|)$ without requiring Hall measurements:

$$\mu_W = \frac{3 h^3 \sigma}{8 \pi e (2 m_e k_B T)^{3/2}} \left[ \frac{\exp(|S|/(k_B/e) - 2)}{1 + \exp(-5(|S|/(k_B/e) - 1))} + \frac{\frac{3}{\pi^2} |S|/(k_B/e)}{1 + \exp(5(|S|/(k_B/e) - 1))} \right]$$

and the SPB thermoelectric quality factor is defined by:

$$B_{\mathrm{SPB}} = \left(\frac{k_B}{e}\right)^2 \frac{8 \pi e (2 m_e k_B T)^{3/2}}{3 h^3} \frac{\mu_W T}{\kappa_{\mathrm{res,SPB}}}, \qquad \kappa_{\mathrm{res,SPB}} = \kappa_{\mathrm{tot}} - L_{\mathrm{SPB}} \sigma T$$

### S2.2 Inelastic Lorenz Methodological Stress Test ($f \in [0.70, 1.00]$)

Motivated by magnetothermal Hall evidence of anomalous Lorenz deviations in $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ (Candolfi et al., 2025, while noting that extrapolating low-temperature behavior to $300\;\mathrm{K}$ alongside bipolar conduction remains an open question), we formulate a conservative methodological stress test by sweeping a dimensionless inelastic scaling factor $f = L / L_{\mathrm{SPB}} \in \{0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00\}$:

$$\kappa_{\mathrm{res}}(f) = \kappa_{\mathrm{tot}} - f \, L_{\mathrm{SPB}} \sigma T$$

Across all **$N = 52$ complete core pairs** with room-temperature $(S, \sigma, \kappa)$ on both modified and control sides, we distinguish both full-pair and elastic-drop denominators:

1. **Elastic baseline ($f = 1.00$)**: `40/52` (`76.9%`) exhibit positive $\kappa_{\mathrm{res,mod}} < \kappa_{\mathrm{res,ctrl}}$ (`39/52 = 75.0%` at $f = 0.75$).
2. **Common-factor invariance**: `36/52` (`69.2%`) maintain $\kappa_{\mathrm{res,mod}}(f) < \kappa_{\mathrm{res,ctrl}}(f)$ across every common $f \in [0.70, 1.00]$.
3. **Asymmetric-factor worst-case invariance**: Allowing $(f_{\mathrm{mod}}, f_{\mathrm{ctrl}})$ to vary independently over $[0.70, 1.00]^2$:

$$\max_{f_{\mathrm{mod}} \in [0.70, 1.00]} \kappa_{\mathrm{res,mod}}(f_{\mathrm{mod}}) = \kappa_{\mathrm{res,mod}}(0.70) \;<\; \min_{f_{\mathrm{ctrl}} \in [0.70, 1.00]} \kappa_{\mathrm{res,ctrl}}(f_{\mathrm{ctrl}}) = \kappa_{\mathrm{res,ctrl}}(1.00)$$

yields **`25/52` (`48.1%` of all pairs)** surviving—equivalently, **`15/40` (`37.5%`) of the pairs showing an elastic $\kappa_{\mathrm{res}}$ reduction lose sign robustness** under asymmetric Lorenz uncertainty. Restricting further to strictly co-directional pairs passing $\pm 5\%$ algebraic closure on both modified and control sides (`34` pairs) gives **`15/34` (`44.1%`)** surviving asymmetric bounds.

### S2.3 Strict Goldsmid–Sharp Band-Gap Formulation

Following Goldsmid and Sharp (1999), the apparent thermal band gap is evaluated **strictly at the Seebeck peak temperature $T(S_{\max})$**:

$$E_{g,\mathrm{GS}} = 2 e |S_{\max}| T(S_{\max})$$

Records lacking an unambiguous interior $S(T)$ maximum (such as Shen 2010 or Nozariasbmarz 2020 Type (I)-p) are left strictly blank; $T(zT_{\max})$ is never substituted for $T(S_{\max})$. Across the 22 core interior $S(T)$ curves, median $E_{g,\mathrm{GS}} = 0.176\;\mathrm{eV}$ (IQR $0.167\text{–}0.185\;\mathrm{eV}$; $0.175\;\mathrm{eV}$ across the 21 curves also having verified $T_{\max}$). Because heavily degenerate BST violates the non-degenerate Maxwell–Boltzmann premises of the formula, $E_{g,\mathrm{GS}}$ is used strictly as an apparent bipolar-onset reference; crucially, on that exact same small subset, $|S_{300\;\mathrm{K}}|$ ($n = 16$, $\rho = -0.767$, $p = 5.2\times 10^{-4}$) and $p_H$ ($n = 10$, $\rho = +0.669$, $p = 0.035$) still correlate strongly with $T_{\max}$ whereas $E_{g,\mathrm{GS}}$ does not ($\rho = +0.136$, $p = 0.558$).

### S2.4 Exact Harmonic p–n Coupled Formulation for Single-Stage Peltier Cooling

For a single-stage p–n thermocouple with optimal leg cross-sectional area matching $A_p/A_n = \sqrt{\rho_p \kappa_n / (\rho_n \kappa_p)}$, the exact couple figure of merit is:

$$Z_{\mathrm{pair}} = \frac{(S_p - S_n)^2}{\left(\sqrt{\kappa_p/\sigma_p} + \sqrt{\kappa_n/\sigma_n}\right)^2}$$

Under the symmetric-Seebeck-magnitude assumption ($S_p = -S_n = S$, so $|S_p| = |S_n| = |S|$), dividing numerator and denominator by $S^2$ yields the **exact harmonic couple relation** (noting that an arithmetic mean of $\sqrt{zT}$ is algebraically inconsistent with equal $|S|$ and overstates asymmetric couples):

$$Z_{\mathrm{pair}} = \frac{4}{\left(\sqrt{\frac{\kappa_p}{S^2 \sigma_p}} + \sqrt{\frac{\kappa_n}{S^2 \sigma_n}}\right)^2} = \frac{4}{\left(1/\sqrt{Z_p} + 1/\sqrt{Z_n}\right)^2}, \qquad (zT)_{\mathrm{pair}} = \frac{4}{\left(1/\sqrt{(zT)_p} + 1/\sqrt{(zT)_n}\right)^2}$$

Substituting $Z_{\mathrm{pair}} = 2(zT)_{\mathrm{pair}}/(T_h + T_c)$ into the ideal no-load cooling equation $\Delta T_{\max,\mathrm{ideal}} = T_h - T_c = \frac{1}{2} Z_{\mathrm{pair}} T_c^2$ yields the closed-form self-consistent cold-side solution:

$$\left(1 + (zT)_{\mathrm{pair}}\right) T_c^2 - T_h^2 = 0 \quad \Longrightarrow \quad T_c = \frac{T_h}{\sqrt{1 + (zT)_{\mathrm{pair}}}}, \qquad \Delta T_{\max,\mathrm{ideal}} = T_h \left( 1 - \frac{1}{\sqrt{1 + (zT)_{\mathrm{pair}}}} \right)$$

As detailed in Section 6 of the main text, evaluating this equation with single-point $300\;\mathrm{K}$ leg properties provides a **static $300\;\mathrm{K}$ sensitivity ceiling** (omitting sub-ambient $zT(T)$ curvature between $T_c$ and $T_h$) rather than a full temperature-integrated finite-element prediction.

---

## Section S3. Dual-Side Algebraic Closure Audit Log ($\pm 5\%$ Threshold)

All curated records with complete room-temperature $(S, \sigma, \kappa, zT)$ tuples—**76 on the modified side and 52 on the control side**—were audited via:

$$\varepsilon_{\mathrm{closure}} = \frac{zT_{\mathrm{calc}} - zT_{\mathrm{rep}}}{zT_{\mathrm{rep}}} \times 100\%, \qquad zT_{\mathrm{calc}} = \frac{S^2 \sigma T_{\mathrm{rt}}}{\kappa}$$

### S3.1 Primary-Source Reconciliations Resolved Against Original PDFs

1. **Qiu et al. (2019), *Energy Environ. Sci.* (`10.1039/c9ee02044f`)**: Reconciling $\parallel\mathrm{BD}$ thermal conductivity ($\kappa_{\parallel} = 1.28\;\mathrm{W\,m^{-1}\,K}^{-1}$) with Table 1 $\parallel\mathrm{BD}$ electrical data reduced closure error from $+19.5\%$ to $-1.97\%$ (PASS).
2. **Lemine et al. (2022), *J. Mater. Res. Technol.* (`10.1016/j.jmrt.2021.12.096`)**: Evaluating at the text-stated starting temperature $T_{\mathrm{rt}} = 323\;\mathrm{K}$ ($50\,^\circ\mathrm{C}$, p. 1709) reduced closure error from $-7.77\%$ to $-0.9\%$ (PASS).
3. **Cao et al. (2025), *ACS Appl. Mater. Interfaces* (`10.1021/acsami.5c01688`)**: Harmonizing all four transport variables strictly at $298\;\mathrm{K}$ from Fig. 2(a–d) yielded $0.01\%$ error (PASS).
4. **Qin et al. (2022), *Adv. Sci.* (`10.1002/advs.202200432`)**: Direct high-DPI re-digitization of Fig. 4(a–f) at $303.15\;\mathrm{K}$ resolved prior transcription mismatch for both $\delta = -0.03$ ($zT_{303\;\mathrm{K}} = 0.610$, error $-1.0\%$, PASS, restoring it to the strictly co-directional core) and pristine $\delta = 0$ control ($zT_{303\;\mathrm{K}} = 1.24$, $zT_{\max} = 1.36$ at $323.15\;\mathrm{K}$, PASS).
5. **Kumari et al. (2025), *Sci. Technol. Adv. Mater.* (`10.1080/27660400.2025.2586299`)**: Fixed a multi-sample DOI backfill bug that had previously overwritten p-type A-axis electrical conductivity with n-type values; verbatim Tables 1–2 yield $0.0\%$ closure error (PASS) and document a flat $323\text{–}373\;\mathrm{K}$ plateau.
6. **Bano et al. (2021), *J. Materiomics* (`10.1016/j.jmat.2021.03.003`)**: Reconciled Figs. 6–8 at the true $313\;\mathrm{K}$ starting point ($zT_{313\;\mathrm{K}} = 0.72$ for Ni-doped vs. $1.05$ pristine, closure $+3.5\%$, PASS).
7. **Control-side & curve reconciliations (Deng 2018 *EES*, Zhou 2025, Bhatt 2025, Navrátil 1996, Bai 2022, Tanvir 2024, Song 2024)**: Resolved all control-side closure mismatches (`52/52 PASS`, zero control flags), merged duplicate Zhou 2025 BST-1 curves at the data layer, harmonized Navrátil 1996 $zT = ZT$ ($325\text{–}350\;\mathrm{K}$ plateau vs. $380\;\mathrm{K}$ right-boundary ingot), withdrew unmeasured $T_{\max}$ for single-temperature/RT-only studies (Bai 2022, Tanvir 2024, Song 2024), and preserved Bhatt 2025's negative elastic SPB diagnostic ($\kappa_{\mathrm{res,SPB}} = -0.047\;\mathrm{W\,m^{-1}\,K}^{-1}$) transparently in Fig. 6a.

### S3.2 Sole Remaining Flagged Record Isolated from the High-Confidence Core

After primary-source reconciliation, **75/76 modified tuples and 52/52 control tuples pass $\pm 5\%$ closure**, leaving only **1 flagged record** (`closure_flagged.csv`), which is preserved in the full database and strictly excluded from the High-Confidence Core:

**Table S2. Sole record exceeding the $\pm 5\%$ algebraic closure threshold (excluded from the High-Confidence Core).**

| Study (Year) | DOI | Sample | $T_{\mathrm{rt}}$ (K) | $S$ ($\mu\mathrm{V\,K}^{-1}$) | $\sigma$ ($\mathrm{S\,cm}^{-1}$) | $\kappa$ ($\mathrm{W\,m^{-1}\,K}^{-1}$) | Reported $zT$ | Calculated $zT$ | Closure Error | Anisotropy Tier |
| :------------ | :----------------------- | :---------- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--------- |
| Hasezaki et al. (1994) | `10.2320/matertrans1989.35.428` | MA+HP $723\;\mathrm{K}$ | 300.0 | 200.0 | 480.0 | 0.900 | 0.600 | 0.640 | $+6.67\%$ | Unreported |

---

## Section S4. Deep-Verification Audit of Representative Milestones

To keep evidentiary tiers strictly separated, **Table S3** lists the **11 full-text audited milestones** separately from the **2 abstract-only historical reference entries** (Xu 2016 and Xie 2009), reflecting every primary-PDF audit correction (including Shen 2010's cross-axis reclassification, Nozariasbmarz 2020 Type (I)-p's $303\;\mathrm{K}$ left-boundary reading, and Qin 2022's reconciled $+150\;\mathrm{K}$ shift and $-1.0\%$ PASS closure).

**Table S3. Deep full-text audit of 11 representative right-shifted and room-temperature-anchored p-BST milestones (2008–2025), separated from 2 abstract-only reference entries.**

| Tier / Direction | Study (Year) | DOI | $T(zT_{\max})$ (K) | $\Delta T_{\max}$ (K) | $zT_{\max}$ | $zT_{\mathrm{RT}}$ | Strict $T(S_{\max})$ (K) | Strict $E_{g,\mathrm{GS}}$ (eV) | Peak Topology | Axis Verification & Audit Notes |
| :--------- | :-------- | :------------ | :---: | :---: | :---: | :---: | :---: | :---: | :------- | :--------------------------------------------- |
| **Full-Text / Right-Shift** | Poudel et al. (2008) | `10.1126/science.1156446` | 373.0 | $+50.0$ | 1.40 | 1.20 | 448.0 | 0.195 | Interior | Co-directional verified ($\perp/\parallel$ diff. $<5\%$); closure $-2.2\%$ PASS |
| **Full-Text / Right-Shift** | Ma et al. (2008) | `10.1021/nl8009928` | 373.0 | $+50.0$ | 1.30 | 1.15 | 448.0 | 0.194 | Interior | Co-directional verified ($\perp/\parallel$ diff. $<5\%$); closure $-5.0\%$ PASS |
| **Full-Text / Right-Shift** | Shin et al. (2018) | `10.1021/acsami.7b18451` | 396.0 | $+48.0$ | 1.52 | 1.35 | 420.0 | 0.184 | Interior | Co-directional verified ($\perp$ SPS pressing axis); closure $-3.0\%$ PASS |
| **Full-Text / Right-Shift** | Qin et al. (2022) | `10.1002/advs.202200432` | 473.2 | $+150.0$ | 1.006 | 0.610 | 473.2 | 0.175 | Interior | Co-directional ($\perp$); Fig. 4 re-digitization gives $-1.0\%$ PASS (restored to core) |
| **Full-Text / Right-Shift** | Zhou et al. (2025) | `10.1038/s41467-025-62611-2` | 375.0 | $+50.0$ | 1.97 | 1.673 | 375.0 | 0.157 | Interior | Co-directional verified ($\parallel$ supergravity axis); closure $-0.1\%$ PASS; BST-1 deduplicated |
| **Full-Text / RT-Anchored** | Shen et al. (2010) | `10.1039/c0ee00012d` | 300.0 | $0.0$ | 1.32 | 1.32 | *(monotonic)* | *(blank)* | **Left-boundary** | **Explicit cross-axis risk** (p. 1522: $\sigma, S \perp$ vs. $D \parallel$ forging); excluded from strict co-dir core |
| **Full-Text / RT-Anchored** | Kim et al. (2015) | `10.1126/science.aaa4166` | 320.0 | $-20.0$ | 1.86 | 1.72 | 360.0 | 0.179 | Interior | Material axis unreported (contested in Deng 2018); 127-pair module ($81.0\;\mathrm{K}$) is co-axial device proof |
| **Full-Text / RT-Anchored** | Qiu et al. (2019) | `10.1039/c9ee02044f` | 316.0 | $-99.0$ | 1.10 | 1.04 | 345.0 | 0.137 | Interior | Co-directional ($\parallel\mathrm{BD}$, $F_{hk0}=0.90\to 0.87$); post-anneal $p_H$ halving drives $-99\;\mathrm{K}$ shift |
| **Full-Text / RT-Anchored** | Nozariasbmarz et al. (2020, *iSci.*) | `10.1016/j.isci.2020.101340` | 303.0 | $-45.0$ | 1.32 | 1.32 | *(monotonic)* | *(blank)* | **Left-boundary** | Co-directional ($\perp/\parallel$ diff. $<5\%$); primary Fig. 2F confirms $303\;\mathrm{K}$ ($30\,^\circ\mathrm{C}$) left-boundary peak |
| **Full-Text / RT-Anchored** | Nozariasbmarz et al. (2020, *En.*) | `10.3390/en13174524` | 298.0 | $-50.0$ | 1.20 | 1.20 | 373.0 | 0.166 | **Left-boundary** | $zT(T)$ drops monotonically from $298\;\mathrm{K}$; $S(T)$ shows $373\;\mathrm{K}$ interior peak; axis unreported |
| **Full-Text / RT-Anchored** | Cao et al. (2025) | `10.1021/acsami.5c01688` | 343.0 | $-50.0$ | 1.11 | 0.93 | 363.0 | 0.166 | Interior | Co-directional (ZM $\parallel$ growth axis); $3\;\mathrm{wt\%}$ Te lowers $p_H$ $4.9\to 2.8\times 10^{19}\;\mathrm{cm}^{-3}$ |
| **Abstract-Only Reference** | Xu et al. (2016) | `10.1038/am.2016.134` | 500.0 | — | 1.40 | — | — | — | Unknown start | Abstract-only entry (excluded from High-Confidence Core & Strictly Co-Directional Core) |
| **Abstract-Only Reference** | Xie et al. (2009) | `10.1063/1.3097026` | 300.0 | — | 1.56 | 1.56 | — | — | Unknown start | Abstract-only entry (excluded from High-Confidence Core & Strictly Co-Directional Core) |

---

## Section S5. Open Dataset Schema, Abstract-Only Ledger, and Quantitative DOI Mapping

### S5.1 Released Datasets and Reproducible Code Pipeline

All datasets and scripts are archived under `review_rt_migration/` to guarantee end-to-end reproducibility of every number, table, and figure in the manuscript:

**Table S4. Schema overview of released datasets and reproducible Python scripts.**

| File Path (relative to `review_rt_migration/`) | Rows / Scope | Core Fields & Analytical Purpose |
| :--- | :--- | :--- |
| `data/literature_pool_verified.csv` | 390 verified DOIs | 377 primary studies + 13 reviews/methodology foundations (`doi`, `first_author`, `year`, `journal`, `publisher`, `title`, `period_era`, `material_type`) |
| `data/bst_zt_peak_migration_db.csv` | 215 records (201 DOIs) | Curated transport & peak table with strict `(doi, carrier_type, axis, sample_id)` matching, cleaned `process_family`, explicit `peak_topology`, pure `paired_shift_group`, and dual-side `closure_status` / `ctrl_closure_status` |
| `data/zt_temperature_curves.csv` | 383 extracted pts (46 deduplicated curves, 21 DOIs) | Unextrapolated $zT(T)$ points explicitly tagged by extraction provenance: **133** from multi-study digitized benchmark curve tables + **250** visually digitized directly from primary PDFs (plus raw $Z(T)$ preserved for Navrátil 1996) |
| `data/curve_window_integrals.csv` | 46 deduplicated curves | Exact trapezoidal averages over $250\text{–}320\;\mathrm{K}$ (Navrátil 1996 only), $300\text{–}350\;\mathrm{K}$ (near-RT screening), $300\text{–}400\;\mathrm{K}$, and $300\text{–}450\;\mathrm{K}$ |
| `data/bst_physics_recalculated.csv` | 215 records | Exact Fermi-Dirac $\eta$, $L_{\mathrm{SPB}}$, $\kappa_{\mathrm{res,SPB}}$, $\kappa_{\mathrm{res},L_0}$, $\mu_W$, $B_{\mathrm{SPB}}$, $m_d^*$, strict $E_{g,\mathrm{GS}}$, `RT_gain_pct`, `peak_gain_pct`, `RT_minus_peak_pp`, and `delta_ln_pH` |
| `data/lorenz_inelastic_sensitivity.csv` | 7 levels $\times$ full/paired | Inelastic Lorenz stress-test sweep across $f \in [0.70, 1.00]$ for 52 complete core pairs (dual denominators: all pairs vs. elastic-drop subset) |
| `data/device_cooling_validation.csv` | 19 module tests (12 near-ambient) | Exact harmonic $(zT)_{\mathrm{pair}}$, self-consistent ideal cooling ceiling, experimental $\Delta T_{\max}$, and retention brackets across 9 studies |
| `data/cooling_counterfactual_simulation.csv` | 24 static $300\;\mathrm{K}$ scenarios | Exact harmonic $300\;\mathrm{K}$ sensitivity scenarios spanning RT-anchored, high-$zT_{\mathrm{RT}}$ right-shifted, and low-$zT_{\mathrm{RT}}$ right-shifted p-BST alloys |
| `scripts/physics_lib.py` & `scripts/12..15` | 5 core computation scripts | Idempotent curation, dual-side $\pm 5\%$ closure, SPB/inelastic Lorenz physics, Pillar A/B & cross-study sensitivity statistics, and exact harmonic cooling solver |
| `scripts/plot_*.py` & `scripts/compile_and_audit_manuscript.py` | Figures & compiler | Direct CSV-to-figure renderers (10 PDF + 300 DPI PNG pairs) and deterministic `[1..340]` bibliography compiler + auditor |
| `reproducibility/verify_all_manuscript_numbers.py` | Verification suite | End-to-end automated verification script asserting numerical alignment across CSVs, JSON summaries, and compiled manuscript |

### S5.2 Complete Catalog of Abstract-Only / Secondary Records Isolated from Core Tracks

Every one of the **50 abstract-only or secondary records** (`49` unique DOIs) retained in the Full Database (`N = 215`) is excluded from both the High-Confidence Core (`N = 159`) and the Strictly Co-Directional Core (`N = 103`):

**Table S5. Complete list of all 50 abstract-only or secondary entries in `bst_zt_peak_migration_db.csv` (all strictly excluded from core analyses).**

| # | First Author (Year) | DOI | Material Track | Publisher | $T_{\max}$ (K) | $zT_{\max}$ | Main-Text Ref |
| :---: | :--- | :--- | :---: | :--- | :---: | :---: | :---: |
| 1 | Toshitaka Ohta (1994) | `10.1063/1.46813` | p-BST | AIP | — | — | [59] |
| 2 | J. Seo (1997) | `10.1557/proc-478-127` | p-BST | Springer Science and Business Media LLC | — | — | [49] |
| 3 | K. Park (1997) | `10.1557/proc-478-139` | p-BST | Springer Science and Business Media LLC | — | — | [72] |
| 4 | P. J. Taylor (1999) | `10.1063/1.370589` | n-BTS | AIP Publishing | — | — | [30] |
| 5 | P. J. Taylor (1999) | `10.1063/1.370589` | p-BST | AIP Publishing | — | — | [30] |
| 6 | H. Scherrer (2002) | `10.1109/ict.1998.740331` | Binary $\mathrm{Bi}_2\mathrm{Te}_3$ | IEEE | — | — | [94] |
| 7 | S. Kagawa (2002) | `10.1109/ict.1997.666980` | p-BST | IEEE | — | 1.00 | SI-only |
| 8 | Hyun Jae Yoo (2005) | `10.4028/www.scientific.net/msf.475-479.1759` | p-BST | Trans Tech Publications, Ltd. | — | — | [122] |
| 9 | Won Seung Cho (2006) | `10.4028/www.scientific.net/msf.510-511.1122` | p-BST | Trans Tech Publications, Ltd. | — | — | [128] |
| 10 | Jiaolin Cui (2007) | `10.1063/1.2745413` | p-BST | AIP Publishing | 474.0 | 1.26 | [120] |
| 11 | W. J. Xie (2007) | `10.1109/ict.2007.4569414` | p-BST | IEEE | 300.0 | 1.20 | [114] |
| 12 | Xinfeng Tang (2007) | `10.1063/1.2425007` | Binary $\mathrm{Bi}_2\mathrm{Te}_3$ | AIP Publishing | 300.0 | 1.35 | [113] |
| 13 | Y. Q. Cao (2008) | `10.1063/1.2900960` | Binary $\mathrm{Bi}_2\mathrm{Te}_3$ | AIP Publishing | — | 1.47 | [149] |
| 14 | Wenjie Xie (2009) | `10.1063/1.3097026` | p-BST | AIP Publishing | 300.0 | 1.56 | [16] |
| 15 | Shufen Fan (2010) | `10.1063/1.3427427` | p-BST | AIP Publishing | 316.0 | 1.80 | [183] |
| 16 | Ting Zhang (2011) | `10.1063/1.3541654` | p-BST | AIP Publishing | 370.0 | 1.33 | [156] |
| 17 | Genqiang Zhang (2012) | `10.1021/nl202935k` | n-BTS | American Chemical Society (ACS) | 380.0 | 0.96 | [315] |
| 18 | Jianhui Li (2013) | `10.1002/adfm.201300146` | p-BST | Wiley | 373.0 | 1.33 | [159] |
| 19 | Tiejun Zhu (2013) | `10.1039/c3ta12764h` | p-BST | Royal Society of Chemistry (RSC) | 300.0 | 1.30 | [185] |
| 20 | Y. C. Dou (2013) | `10.1063/1.4817074` | p-BST | AIP Publishing | 363.0 | 1.27 | [163] |
| 21 | Li-Peng Hu (2014) | `10.1038/am.2013.86` | p-BST | Springer Science and Business Media LLC | 380.0 | 1.30 | [25] |
| 22 | Pee-Yew Lee (2014) | `10.1007/s11664-013-2850-2` | p-BST | Springer Science and Business Media LLC | 373.0 | 1.19 | [203] |
| 23 | Yuanyue Li (2015) | `10.1039/c5tc01318f` | p-BST | Royal Society of Chemistry (RSC) | 467.0 | 1.61 | [165] |
| 24 | Yun Zheng (2015) | `10.1002/aenm.201401391` | p-BST | Wiley | 340.0 | 1.22 | [142] |
| 25 | Gang Zheng (2016) | `10.1002/aenm.201600595` | p-BST | Wiley | 373.0 | 1.15 | [143] |
| 26 | Y. Y. Li (2016) | `10.1063/1.4941757` | p-BST | AIP Publishing | 488.0 | 1.60 | [170] |
| 27 | Yuewen Zhang (2016) | `10.1016/j.jmat.2016.08.002` | p-BST | Elsevier BV | 373.0 | 1.42 | [169] |
| 28 | Zhaojun Xu (2016) | `10.1038/am.2016.134` | p-BST | Springer Science and Business Media LLC | 500.0 | 1.40 | [26] |
| 29 | Chaohua Zhang (2017) | `10.1021/acsami.7b01473` | p-BST | American Chemical Society (ACS) | 375.0 | 1.40 | [174] |
| 30 | Tae Wan Kim (2017) | `10.1166/jnn.2017.14820` | p-BST | American Scientific Publishers | 300.0 | 1.10 | [192] |
| 31 | Ren-Shuang Zhai (2018) | `10.1007/s12598-018-1005-2` | p-BST | Wiley | 350.0 | 1.20 | [294] |
| 32 | Yu Liu (2018) | `10.1021/acsnano.8b03099` | n-BTS | American Chemical Society (ACS) | 438.0 | 1.31 | [312] |
| 33 | Guangsai Yang (2020) | `10.1002/aenm.202000757` | p-BST | Wiley | 375.0 | 1.60 | [240] |
| 34 | Junhao Qiu (2021) | `10.1021/acsami.1c19172` | p-BST | American Chemical Society (ACS) | 350.0 | 1.20 | [276] |
| 35 | Yuanyue Li (2021) | `10.1039/d1ra07138f` | p-BST | Royal Society of Chemistry (RSC) | 482.0 | 1.60 | SI-only |
| 36 | Cheng-Lung Chen (2022) | `10.1002/advs.202201353` | n-BTS | Wiley | 300.0 | 1.42 | [320] |
| 37 | Shufang Wang (2022) | `10.54227/mlab.20220026` | p-BST | Lab Academic Press | 373.0 | 1.35 | [340] |
| 38 | Eun-Ha Go (2023) | `10.1080/00325899.2023.2251253` | p-BST | SAGE Publications | 400.0 | 1.10 | SI-only |
| 39 | Gwang Min Park (2023) | `10.26599/jac.2023.9220825` | n-BTS | Tsinghua University Press | — | 0.96 | [324] |
| 40 | Xusheng Liu (2023) | `10.1016/j.jmat.2022.09.017` | n-BTS | Elsevier BV | 320.0 | 1.00 | [318] |
| 41 | Yuxin Sun (2023) | `10.1002/adfm.202301423` | p-BST | Wiley | 348.1 | 1.43 | [7] |
| 42 | Jiao Li (2024) | `10.1002/smll.202406179` | p-BST | Wiley | 348.0 | 1.50 | [225] |
| 43 | Kaikai Pang (2024) | `10.1002/adfm.202315591` | p-BST | Wiley | 350.0 | 1.45 | [219] |
| 44 | Kaikai Pang (2024) | `10.1002/smll.202306701` | p-BST | Wiley | 350.0 | 1.41 | [220] |
| 45 | Jiayi Peng (2025) | `10.1002/aenm.202404653` | n-BTS | Wiley | 300.0 | 1.10 | [321] |
| 46 | Leijia Shan (2025) | `10.1063/5.0289947` | p-BST | AIP Publishing | 373.0 | 0.98 | [236] |
| 47 | Qianqian Sun (2025) | `10.1039/d4mh00977k` | p-BST | Royal Society of Chemistry (RSC) | 350.0 | 1.40 | [284] |
| 48 | Shuankui Li (2025) | `10.1016/j.jmst.2024.06.037` | p-BST | Elsevier BV | 350.0 | 1.22 | [292] |
| 49 | Surasak Ruamruk (2025) | `10.55766/sujst9078` | p-BST | Suranaree University of Technology | 329.0 | 0.88 | SI-only |
| 50 | Cheng-Lung Chen (2026) | `10.1002/smll.202509653` | p-BST | Wiley | 370.0 | 1.60 | [300] |

### S5.3 Quantitative Database DOI Mapping (SI-Archived Quantitative Entries)

Of the **201 unique DOIs** in `bst_zt_peak_migration_db.csv`, **184 DOIs** are cited directly in the main text (`340` total main-text references) and the remaining **17 quantitative DOIs** (`12` full-text core, `1` full-text non-core, and `4` abstract-only) are mapped explicitly below so that every single quantitative datapoint in the dataset is fully traceable:

**Table S6. Complete list of the 17 quantitative-database DOIs archived in SI (accounting, together with 184 inline-cited DOIs, for all 201 unique publications in `bst_zt_peak_migration_db.csv`).**

| # | First Author (Year) | DOI | Material Track | Evidentiary Tier | $T_{\max}$ (K) | $zT_{\max}$ |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| 1 | S. Kagawa (2002) | `10.1109/ict.1997.666980` | p-BST | Abstract/Secondary | — | 1.00 |
| 2 | Bejan Hamawandi (2020) | `10.3389/fmats.2020.569723` | p-BST | Full-Text (Non-Core) | 523.0 | 0.76 |
| 3 | Olu Emmanuel Femi (2021) | `10.1016/j.matchemphys.2020.124116` | p-BST | Core (Full-Text) | 304.0 | 0.73 |
| 4 | Zhengkai Zhang (2021) | `10.1016/j.jeurceramsoc.2021.08.041` | p-BST | Core (Full-Text) | 380.0 | 1.31 |
| 5 | Yuanyue Li (2021) | `10.1039/d1ra07138f` | p-BST | Abstract/Secondary | 482.0 | 1.60 |
| 6 | P. Sharief (2021) | `10.24425/amm.2021.136384` | p-BST | Core (Full-Text) | 350.0 | 0.95 |
| 7 | Hyun-Sik Kim (2021) | `10.3390/app11030910` | p-BST | Core (Full-Text) | 320.0 | 1.00 |
| 8 | Babu Madavali (2021) | `10.3390/ma14174870` | p-BST | Core (Full-Text) | 400.0 | 1.26 |
| 9 | Dong Ho Kim (2021) | `10.3390/ma14247567` | p-BST | Core (Full-Text) | 320.0 | 0.74 |
| 10 | Yiming Cheng (2022) | `10.1021/acsami.2c10424` | p-BST | Core (Full-Text) | 363.0 | 1.31 |
| 11 | Eun-Ha Go (2023) | `10.1080/00325899.2023.2251253` | p-BST | Abstract/Secondary | 400.0 | 1.10 |
| 12 | L. D. Ivanova (2023) | `10.31857/s0002337x23020070` | p-BST | Core (Full-Text) | 387.0 | 1.08 |
| 13 | Ioanna Ioannou (2024) | `10.3390/ma17020318` | p-BST | Core (Full-Text) | 350.0 | 1.13 |
| 14 | Anil Kumar (2025) | `10.20517/energymater.2025.22` | p-BST | Core (Full-Text) | 350.0 | 1.33 |
| 15 | Surasak Ruamruk (2025) | `10.55766/sujst9078` | p-BST | Abstract/Secondary | 329.0 | 0.88 |
| 16 | Yihan Qin (2026) | `10.7498/aps.75.20251368` | p-BST | Core (Full-Text) | 398.0 | 1.30 |
| 17 | Tianyi Ma (2027) | `10.26599/nr.2026.94909109` | p-BST | Core (Full-Text) | 350.0 | 1.56 |
