# From Peak $zT$ to Service-Ready Modules: Evaluating Gain Retention Across the Engineering Chain of p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ Bulk Thermoelectrics

## Abstract

p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ (BST) remains the only solid-state thermoelectric material deployed at industrial scale for near-room-temperature Peltier cooling and low-grade waste-heat harvesting. Over the past two decades, nanostructuring, defect chemistry, dislocation engineering, and non-equilibrium consolidation have elevated laboratory peak figures of merit ($zT_{\max}$) from commercial zone-melted (ZM) baselines ($\approx 1.0$) to $1.4\text{–}1.97$. Yet commercial modules continue to rely predominantly on ZM ingots, exposing a persistent gap between laboratory material records and service-ready devices. To diagnose where performance gains are preserved or attenuated along **the lab-to-device translation pathway**, this review combines quantitative database evaluation of measurement fidelity, thermal-conductivity attribution, and coupled device efficiency with structured engineering benchmarking of scalable manufacturing and interfacial service reliability. Our dual-ring evidence base integrates 219 Crossref-verified outer-ring publications with an inner bulk database of 80 paired studies (a 53-study full-curve digitized core used for transport and Lorenz recomputation plus 27 open-access full-text-verified expansion studies) and 22 single-stage power-generation demonstrations. Evaluating performance across these five translation stages yields four core findings. For **measurement fidelity and RT/peak benchmarking**, within the strict axis-matched single-factor core ($n = 16$, $295\text{–}305\;\mathrm{K}$), own-peak gains average $+23.1\%$ (95% CI: $+10.6\%$ to $+30.3\%$), whereas matched room-temperature gains drop to $+11.8\%$ with a confidence interval spanning zero ($-6.0\%$ to $+22.6\%$; paired $t$-test $p = 0.105$, Wilcoxon $p = 0.0386$; paired peak-to-RT ratio gap $+10.1\%$, Wilcoxon $p = 0.0092$), largely driven by upward peak-temperature shifting ($\Delta T_{\max}$ vs. gap, Spearman $\rho = 0.872$). For **thermal attribution and Lorenz sensitivity**, 4/10 strict Tier 1 studies claiming $\ge 15\%$ residual thermal conductivity ($\kappa_{\mathrm{res}}$) reduction retain that threshold across the inelastic Lorenz scaling window $f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$ (3/10 under unconstrained asymmetric bands). For **scalable manufacturing and mechanical robustness**, anisotropic hot forging and flash sintering elevate flexural strength from $<40\;\mathrm{MPa}$ (ZM) to $85\text{–}140\;\mathrm{MPa}$, while laser powder-bed fusion (SLM) delivers $\sim 91\;\mathrm{MPa}$ compressive strength ($45\text{–}65\;\mathrm{MPa}$ flexural) and chip-free $0.2\;\mathrm{mm}$ micro-leg dicing; however, batch-to-batch uniformity remains sparsely reported. For **material-to-device efficiency translation and interfacial reliability**, evaluating efficiency against the true p–n couple ceiling $\eta_{\mathrm{theo}}(ZT_{\mathrm{couple}})$ (with $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ sensitivity bounds where commercial n-leg values are unstated) reveals that p–n unicouples retain a median **85.4%** ($n = 3$; single-leg prototypes: $67.0\%\text{–}67.9\%$, $n = 2$), whereas multi-pair modules drop to **65.2%** ($n = 17$, Mann–Whitney $p = 0.0070$ vs. unicouples) and full-scale $17\text{–}127$ pair modules fall to **57.1%** (sensitivity $55.1\%\text{–}59.3\%$, $p = 0.0070$ across all bounds). Encouragingly, in 3/4 same-paper commercial module upgrades, true coupled retention actually rises ($+5.0\text{–}8.6\;\mathrm{pp}$), confirming that partner n-leg ceilings—rather than failure of modified p-BST—cap apparent p-leg utilization. Replacing electroplated Ni with $\mathrm{Ti}/\mathrm{TiTe}_2$, $\mathrm{Ni}_2\mathrm{SbTe}_2$, or CTE-matched interfaces ($\rho_c < 10\;\mu\Omega\cdot\mathrm{cm}^2$) stabilizes aging and cycling over $200\text{–}1{,}000\;\mathrm{h}$. We conclude with constructive characterization and reporting standards and a **dual-track engineering roadmap** decoupling near-room-temperature Peltier cooling ($250\text{–}320\;\mathrm{K}$) from mid-to-low-temperature power generation ($300\text{–}523\;\mathrm{K}$).

**Keywords:** p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$; thermoelectric figure of merit; lab-to-device translation; measurement fidelity; Lorenz number sensitivity; scalable manufacturing; coupled module efficiency retention; diffusion barriers

---

## 1. Introduction

Solid-state thermoelectric (TE) technology directly interconverts thermal gradients and electrical power without moving parts, refrigerants, or acoustic vibration, underpinning precision thermal management in optical transceivers, infrared detectors, polymerase chain reaction cyclers, and autonomous sensor power supplies [1–9]. More than seven decades after Goldsmid and Douglas demonstrated thermoelectric refrigeration with $\mathrm{Bi}_2\mathrm{Te}_3$ [6], p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ (BST) alloys ($x \approx 0.4\text{–}0.5$) remain the sole p-type semiconductor manufactured at commercial volume for $200\text{–}500\;\mathrm{K}$ operation [2, 10, 11]. Even as alternative low-temperature candidates—most notably n-type $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ [12–16] and tellurium-free chalcogenides [17, 18]—advance rapidly, state-of-the-art room-temperature coolers and low-grade heat harvesters almost universally pair those n-type legs with p-type BST [12, 19–21].

Since Poudel et al. [22] and Ma et al. [23] demonstrated that ball-milled, hot-pressed nanocrystalline BST could push the dimensionless figure of merit $zT = S^2 \sigma T / \kappa_{\mathrm{tot}}$ to $\approx 1.4$ near $373\;\mathrm{K}$—a roughly $40\%$ advance over commercial zone-melted (ZM) ingots ($zT \approx 0.95\text{–}1.05$) [24, 25]—research on p-type BST has expanded explosively. Successive breakthroughs in melt spinning [26–30], point-defect engineering [31–35], liquid-phase sintering with dense grain-boundary dislocation arrays ($zT_{\max} \approx 1.86$) [36], deep-level and aliovalent doping [37–39], multiscale nanocomposites [19, 40–48], hot deformation and forging [49–53], and super-gravity remelting ($zT_{\max} \approx 1.97$) [54] have pushed reported laboratory peaks to nearly double the industrial benchmark. Nevertheless, a sobering engineering reality persists: commercial Peltier coolers and thermoelectric generators (TEGs) still predominantly fabricate legs from directionally solidified ZM or hot-extruded ingots with room-temperature $zT \approx 1.0$ [2, 55–59].

Several excellent reviews and benchmarking studies published between 2018 and 2025 have surveyed the band structure, defect chemistry, nanostructuring mechanisms, reference compositions, and synthesis routes of $\mathrm{Bi}_2\mathrm{Te}_3$-based alloys [2–5, 11, 43, 58–65]. In particular, Kumari et al. [60] recently benchmarked reference compositions and hot-pressing versus spark-plasma-sintering anisotropy for low-temperature bismuth telluride power generation. As summarized in Box 1, however, existing reviews are organized primarily by material-modification mechanism or reference-composition screening and do not jointly evaluate how laboratory gains survive axis-matched RT/peak separation, inelastic Lorenz modeling uncertainty, scalable dicing mechanics, coupled p–n multi-pair device integration, and thermal-cycling service.

| Review / Benchmark (Year) | Primary Scope | Quantitative Paired Synthesis | Anisotropy & RT/Peak Separation | Inelastic Lorenz Sensitivity | Scale-Up & Mechanics Benchmark | Coupled Device Efficiency & Service |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Hong et al. (2018) [64] | $\mathrm{Bi}_2\mathrm{Te}_3$ fundamentals & nanostructures | Qualitative survey | Discussed qualitatively | Not assessed | Brief mention | Qualitative module summary |
| Witting et al. (2019, 2020) [11, 61] | Transport physics & SPB modeling (p- & n-type) | Literature transport dataset | Anisotropy physics noted | SPB $L(S)$ discussed | Not covered | Not covered |
| Pei et al. (2020) [2] | Applied $\mathrm{Bi}_2\mathrm{Te}_3$ materials & devices | Tabulated headline $zT$ | Discussed qualitatively | Not assessed | Mechanics & ZM vs. PM reviewed | Module efficiency & cooling highlights |
| Shi et al. (2022) [62] | Near-RT p-type $\mathrm{Bi}_2\mathrm{Te}_3$ mechanisms | Tabulated headline $zT$ | RT vs. peak noted qualitatively | Not assessed | Brief processing survey | Cooling & TEG overview |
| Zhuang et al. (2025) [43] | Nanocomposite strategies in $\mathrm{Bi}_2\mathrm{Te}_3$ | Tabulated composite $zT$ | Discussed qualitatively | Not assessed | Composite mechanics noted | Brief cooling/TEG examples |
| Wong et al. (2025) [63] | $\mathrm{Bi}_2\mathrm{Te}_3$ TEG synthesis & applications | Qualitative survey | Not assessed | Not assessed | Manufacturing overview | Qualitative TEG summary |
| Kumari et al. (2025) [60] | Reference $\mathrm{Bi}_2\mathrm{Te}_3$ compositions for low-$T$ TEG | Reference alloy screening (HP vs. SPS) | Directional HP/SPS benchmarking | Not assessed | Sintering route comparison | Not covered |
| **This Review (2026)** | **p-type BST from lab $zT$ to service modules** | **53 full-curve + 27 OA bulk & 22 device pairs (219 refs)** | **Tier 1–4; same-cohort RT vs. peak CI & $p$-values** | **Full $f \in [0.70, 1.00]$ common, asym. & MC bounds** | **Structured route $\times$ strength $\times$ dicing matrix** | **Coupled $\mathcal{R}_{\eta,\mathrm{couple}}$ (unicouple vs. multi-pair) & aging matrix** |

To bridge this gap constructively, the present review reframes the literature of p-type BST around a single unifying scientific question: **how much of a laboratory peak $zT$ gain is retained as a material moves along the five engineering stages separating a millimeter-scale pellet from a reliable thermoelectric module?** We structure this **lab-to-device translation pathway** into six consecutive stages (Fig. 1a):

- **Reported Peak $zT_{\max}$:** Headline $zT_{\max}$ and its peak temperature $T_{\max}$ reported in the primary literature.
- **Measurement Fidelity & RT/Peak Benchmarking (Quantitative):** Axis-matched (co-directional) electrical and thermal transport verification, separating matched room-temperature ($295\text{–}305\;\mathrm{K}$) gains from gains amplified by upward peak-temperature shifts ($T_{\max} > 350\;\mathrm{K}$) or cross-axis pairing.
- **Thermal Attribution & Lorenz Sensitivity (Quantitative):** Robustness of claimed reductions in residual (lattice + bipolar) thermal conductivity ($\kappa_{\mathrm{res}} = \kappa_{\mathrm{tot}} - L\sigma T$) against realistic inelastic scattering reductions in the Lorenz number ($f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$).
- **Scalable Manufacturing & Mechanical Robustness (Structured Benchmark):** Translation from laboratory pellets to centimeter-scale billets with micro-leg dicing resilience, flexural/compressive strength, spatial uniformity, and batch-to-batch repeatability.
- **Material-to-Device Efficiency Translation (Quantitative Coupled Analysis):** Conversion of coupled p–n average figure of merit ($ZT_{\mathrm{couple}}$) into measured single-stage power-generation efficiency ($\mathcal{R}_{\eta,\mathrm{couple}} = \eta_{\mathrm{meas}}/\eta_{\mathrm{theo}}(ZT_{\mathrm{couple}})$) and single-stage Peltier cooling ($\Delta T_{\max}$ at specified hot-side $T_{\mathrm{h}}$), strictly separating single-leg, p–n unicouple, and multi-pair modules.
- **Interfacial Stability & Service Reliability (Structured Benchmark):** Long-term interfacial stability, specific contact resistivity ($\rho_c < 10\;\mu\Omega\cdot\mathrm{cm}^2$), and performance retention evaluated strictly by test protocol (isothermal aging, cyclic electrical measurement, thermal cycling, and thermal shock).

Rather than relegating metrological evaluation to an isolated critique, we embed each stage directly inside its corresponding technical section—linking defect chemistry and carrier optimization to axis-matched RT/peak fidelity (Section 3), multiscale phonon scattering to inelastic Lorenz sensitivity (Section 4), industrial consolidation and additive manufacturing to scalable mechanics (Section 5), and coupled device efficiency, interface metallurgy, n-type pairing, and tellurium supply to module translation and service reliability (Section 6)—before synthesizing actionable reporting standards and a dual-track engineering roadmap (Section 7). Figure 1b maps the 2008–2026 evolution of our 80 verified bulk paired studies stratified by Evidence Tier, while Figure 1c documents the expanded publisher coverage.

![Fig. 1](figures_v4_en/Fig1_Lab_to_Device_Pathway_and_Evolution_v4.pdf)

*Fig. 1. The lab-to-device translation pathway and evidence landscape for p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ bulk thermoelectrics. (a) Minimalist horizontal overview summarizing quantitative evaluations of measurement fidelity, thermal attribution, and coupled module translation alongside structured engineering benchmarks for scalable mechanics and service reliability. (b) Chronological distribution (2008–2026) of modified peak $zT_{\max}$ across 80 verified paired bulk studies stratified by Evidence Tiers 1–4, highlighting historical milestones (Poudel 2008 [22], S. I. Kim 2015 [36], Deng 2018 [66], C. Li 2020 [67], and Zhou 2025 [54]; asterisk denotes super-gravity field axis and ultra-low $\kappa_{\mathrm{lat}}$). (c) Publisher distribution comparing the 53-study full-curve digitized core cohort against the expanded 80-study verified bulk cohort (27 additions drawn largely from open-access full texts, increasing Wiley $3 \to 11$ and Elsevier $1 \to 4$).*

---

## 2. Physical Fundamentals and Quantitative Evaluation Framework

### 2.1 Layered Crystal Structure, Anisotropy, and Intrinsic Point-Defect Chemistry

p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ crystallizes in the trigonal/rhombohedral layered tetradymite structure (space group $R\bar{3}m$, $D_{3d}^5$, featuring three-fold rotoinversion symmetry) composed of covalently and ionically bonded quintuple-layer (QL) slabs stacked along the hexagonal $c$-axis in the sequence $-\mathrm{Te}^{(1)}\text{–}(\mathrm{Bi/Sb})\text{–}\mathrm{Te}^{(2)}\text{–}(\mathrm{Bi/Sb})\text{–}\mathrm{Te}^{(1)}-$ [2, 11, 68]. Adjacent QLs interact only through weak van der Waals (vdW) $\mathrm{Te}^{(1)}\text{–}\mathrm{Te}^{(1)}$ forces across a spacing of $\approx 0.26\;\mathrm{nm}$. This structural motif governs nearly every trade-off from laboratory material optimization to module engineering: strong covalent bonding within the $ab$ basal plane yields high in-plane hole mobility ($\mu_{ab}/\mu_c \approx 2\text{–}4$) and superior in-plane power factor, whereas weak inter-QL bonding causes easy basal cleavage (limiting ZM flexural strength to $<40\;\mathrm{MPa}$ [25, 69]) and pronounced thermal anisotropy ($\kappa_{\mathrm{lat},ab}/\kappa_{\mathrm{lat},c} \approx 2\text{–}3$) [11, 70]. Consequently, measuring electrical transport along the high-mobility $ab$ plane while measuring thermal diffusivity along the low-$\kappa$ $c$-axis can artificially inflate apparent $zT$ by $25\%\text{–}60\%$ in textured polycrystals [71–73].

Equally fundamental is the narrow electronegativity and atomic-radius difference between Sb ($2.05$, $1.45\;\text{\AA}$) and Te ($2.10$, $1.40\;\text{\AA}$), which makes negatively charged antisite defects $\mathrm{Sb}_{\mathrm{Te}}'$ (and to a lesser extent $\mathrm{Bi}_{\mathrm{Te}}'$) the lowest-formation-energy intrinsic point defects in Sb-rich solid solutions [33–35, 74–78]. Each $\mathrm{Sb}_{\mathrm{Te}}'$ contributes one hole ($h^\bullet$), conferring intrinsic p-type conductivity with typical room-temperature hole concentrations $p_{\mathrm{H}} \approx 1\text{–}4 \times 10^{19}\;\mathrm{cm}^{-3}$ near $x = 0.4\text{–}0.5$. Conversely, positively charged tellurium vacancies ($\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$) act as double donors. During mechanical deformation (crushing, ball milling, hot extrusion), non-basal dislocations and excess cation vacancies interact with native antisite defects via the mass-, site-, and charge-balanced Kröger–Vink donor-like reaction [33, 35]:

$$\mathrm{V}_{\mathrm{Bi/Sb}}''' + (\mathrm{Bi/Sb})_{\mathrm{Te}}' \longrightarrow (\mathrm{Bi/Sb})_{\mathrm{Bi/Sb}}^{\times} + \mathrm{V}_{\mathrm{Te}}^{\bullet\bullet} + 6e'$$

(where net charge $-4$ is conserved on both sides alongside 1:1 cation/anion site balance). Complementary recent work by Liu et al. [79] further demonstrated that oxygen adsorption during air exposure of crushed powders forms secondary $\mathrm{Bi}_2\mathrm{TeO}_5$ upon sintering, shifting local chemical equilibria from acceptor-like antisites toward donor-like $\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$ unless powder handling is strictly oxygen-controlled. First-principles density functional theory (DFT) calculations incorporating spin-orbit coupling (SOC) have established both the narrow indirect bandgap ($E_g \approx 0.13\text{–}0.20\;\mathrm{eV}$ at $300\;\mathrm{K}$, widening with Sb content) and the band-inversion topological character of tetradymite chalcogenides [68, 70, 80, 81]. Remarkably, recent high-resolution DFT and angle-resolved photoemission spectroscopy (ARPES) studies of $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ revealed that the classical six-ellipsoid valence-band picture actually fragments into **18-fold overlapped feathery Fermi pockets** near the band edge [82], rationalizing the exceptionally high density-of-states effective mass ($m_d^* \approx 0.9\text{–}1.4\,m_0$) that enables BST to achieve $zT > 1$ near room temperature.

### 2.2 Multi-Valley Transport, Weighted Mobility, and Inelastic Lorenz Bounds

The dimensionless figure of merit at absolute temperature $T$ is governed by the interplay of Seebeck coefficient $S$, electrical conductivity $\sigma$, and total thermal conductivity $\kappa_{\mathrm{tot}}$:

$$zT = \frac{S^2 \sigma T}{\kappa_{\mathrm{tot}}} = \frac{S^2 \sigma T}{\kappa_{\mathrm{e}} + \kappa_{\mathrm{lat}} + \kappa_{\mathrm{bip}}}$$

where $\kappa_{\mathrm{e}} = L \sigma T$ is the electronic thermal conductivity, $\kappa_{\mathrm{lat}}$ is the lattice phonon contribution, and $\kappa_{\mathrm{bip}}$ is the ambipolar diffusion term arising from thermally excited electron–hole pairs across the narrow bandgap above $\approx 330\text{–}380\;\mathrm{K}$. Because $S$ and $\sigma$ vary inversely with carrier concentration, evaluating whether a modification genuinely improves intrinsic electronic transport requires a carrier-concentration-independent metric. Following Snyder et al. [83], the weighted mobility $\mu_{\mathrm{W}}$—proportional to $\mu_0 (m_d^*/m_e)^{3/2}$—is computed directly from measured $(S, \sigma)$ at temperature $T$:

$$\mu_{\mathrm{W}} = \frac{3 h^3 \sigma}{8 \pi e (2 m_e k_{\mathrm{B}} T)^{3/2}} \left[ \frac{\exp\!\left(\frac{|S|}{k_{\mathrm{B}}/e} - 2\right)}{1 + \exp\!\left(-5\left(\frac{|S|}{k_{\mathrm{B}}/e} - 1\right)\right)} + \frac{\frac{3}{\pi^2}\frac{|S|}{k_{\mathrm{B}}/e}}{1 + \exp\!\left(5\left(\frac{|S|}{k_{\mathrm{B}}/e} - 1\right)\right)} \right]$$

where $h$ is Planck's constant, $e$ is the elementary charge, $m_e$ is the free-electron mass, and $k_{\mathrm{B}}$ is the Boltzmann constant. In parallel, to avoid conflating $\kappa_{\mathrm{lat}}$ and $\kappa_{\mathrm{bip}}$ when bipolar onset is not independently resolved, we define the **residual thermal conductivity**:

$$\kappa_{\mathrm{res}} = \kappa_{\mathrm{tot}} - L(T)\,\sigma T = \kappa_{\mathrm{lat}} + \kappa_{\mathrm{bip}}$$

A central physical subtlety in thermal-conductivity attribution concerns the choice of Lorenz number $L(T)$. Most BST papers estimate $L$ via either exact single-parabolic-band (SPB) Fermi–Dirac integration assuming elastic acoustic-phonon scattering ($r = -1/2$) [11] or the Kim empirical approximation $L_{\mathrm{Kim}} = 1.5 + \exp(-|S|/116)$ (in $10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$, with $|S|$ in $\mu\mathrm{V\,K}^{-1}$) [84]. While $L_{\mathrm{Kim}}$ approximates $L_{\mathrm{SPB}}$ within $\approx 3\%\text{–}5\%$ for single-band elastic transport, direct high-field magneto-thermal measurements by Candolfi et al. [85] on polycrystalline **$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$**—comparing a conventionally sintered powder-metallurgy/SPS reference sample (Ref) and a melt-spun/SPS sample (MS)—demonstrated that inelastic carrier scattering (polar optical phonons and electron–electron interactions) can depress the true Lorenz number by up to $20\%\text{–}30\%$ below the elastic SPB value ($f = L/L_{\mathrm{SPB}} \approx 0.70\text{–}0.80$). When $\kappa_{\mathrm{e}}$ accounts for $35\%\text{–}55\%$ of $\kappa_{\mathrm{tot}}$ at $300\;\mathrm{K}$, overestimating $L$ artificially depresses inferred $\kappa_{\mathrm{res}}$—and can exaggerate the relative reduction $\Delta\kappa_{\mathrm{res}} = (\kappa_{\mathrm{res,mod}} - \kappa_{\mathrm{res,ctrl}})/\kappa_{\mathrm{res,ctrl}}$ whenever the modified sample carries higher $\sigma$ than its control. Throughout this review, exact SPB Fermi–Dirac integration serves as the unified baseline ($f = 1.00$), and our thermal-attribution analysis tests retention of a $\ge 15\%$ $\kappa_{\mathrm{res}}$ drop across the physically motivated inelastic scaling window $f \in [0.70, 1.00]$.

### 2.3 Evaluation Framework, Evidence Tiers, and Cohort Scope

To combine comprehensive domain coverage with strict quantitative provenance, we construct a **dual-ring evidence architecture** while transparently distinguishing **quantitative database analyses** (measurement fidelity, Lorenz sensitivity, and coupled device translation) from **structured engineering benchmarks** (scalable manufacturing and interfacial service reliability; full search queries, screening flow, and expanded dataset tables are archived in the Supplementary Information):

1. **Outer-Ring Panoramic Corpus ($N = 219$ references):** Every reference carries a Crossref-verified DOI (zero unverified citations), spanning foundational TE theory [6–10, 86–92], 2005–2014 melt-spinning and point-defect classics [26–30, 33–35, 74, 75, 93–95], competing 2018–2025 reviews and reference benchmarks [2–5, 11, 43, 58–65], first-principles electronic/defect theory [68, 70, 76–78, 80–82], 2023–2026 BST advances [14, 21, 45–48, 73, 79, 96–124], n-type pairing materials [15, 16, 125–129], tellurium supply and sustainability [17, 18, 130–134], and core Elsevier/Wiley experimental articles [135–138]. Publisher representation across the 219 outer-ring references is broadly balanced: Elsevier (48), Wiley (44), ACS (25), Nature Portfolio (18), RSC (17), Springer (13), MDPI (12), AAAS (11), AIP (8), APS (7), and others (16).
2. **Inner-Ring Quantitative Databases (explicit division of 53-study full-curve core vs. 80-study expanded bulk registry, plus 22 device pairs):**
   - **53-Study Full-Curve Digitized Core (used for RT/peak and Lorenz recomputation):** Each study underwent cell-level temperature-curve digitization of $(S, \sigma, \kappa_{\mathrm{tot}}, zT)$ for both control and modified specimens (verified within $\pm 5\%$ internal algebraic closure), enabling exact same-cohort RT/peak pairing ($n = 16$) and exact-SPB/inelastic Lorenz recomputation ($n = 10$).
   - **27-Study Full-Text Expansion (total $N = 80$ bulk paired studies; 78 ambient-pressure bulk):** Extracted verbatim scalar endpoints ($zT_{\max}, T_{\max}, zT_{\mathrm{avg}}$, measurement axis) without full-curve digitization of paired $(S, \sigma, \kappa_{\mathrm{tot}})$ trajectories; hence these 27 studies expand peak-$zT$ evolution, Evidence Tier stratification, and publisher sensitivity checks without entering full-curve recomputation denominators. We disclose transparently that these 27 additions were harvested predominantly from Gold Open-Access full texts (increasing Wiley from 3 to 11 [13.8%] and Elsevier from 1 to 4 [5.0%]; Fig. 1c), which improves coverage but retains open-access sampling bias rather than representing a publisher-unbiased census. Two non-ambient/non-bulk entries (one thick film [139] and one $1.8\;\mathrm{GPa}$ study [140]) are flagged and excluded from ambient-bulk statistics.
   - **Coupled Device-Translation Database ($N = 22$ pairs across 17 studies):** Restricted strictly to single-stage BST power-generation tests reporting explicit material $zT_{\mathrm{avg,p}}$, same-paper measured efficiency $\eta_{\mathrm{meas}}$, and operating $(T_{\mathrm{c}}, T_{\mathrm{h}})$, paired with verbatim n-leg $zT_{\mathrm{avg,n}}$ where printed or explicit sensitivity intervals ($zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ for commercial n-$\mathrm{Bi}_2(\mathrm{Te,Se})_3$ and $[1.00, 1.20]$ for hybrid n-$\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$) where unstated. Equation-calculated efficiencies [100] and studies lacking printed p-leg $zT_{\mathrm{avg}}$ [49, 113, 141] are excluded from the device-translation denominator.

Every bulk study is classified into four transparent **Evidence Tiers** reflecting transport-measurement rigor: **Tier 1** (axis-matched co-directional measurement with a clean single-factor modification against a same-route control; $n = 32/80$, including $19/53$ in the full-curve core), **Tier 2** (co-directional measurement, but multiple coupled variables change simultaneously; $n = 14/80$), **Tier 3** (electrical or thermal measurement axis omitted or ambiguous; $n = 30/80$), and **Tier 4** (explicitly cross-directional pairing or $>5\%$ algebraic/figure-text closure discrepancy; $n = 4/80$).

---

## 3. Electrical Transport, Defect Chemistry, and Bipolar Suppression

### 3.1 Stoichiometry, Bi/Sb Ratio, and Tellurium Self-Compensation

Because the intrinsic valence-band optimum of BST lies within a narrow carrier-concentration window ($p_{\mathrm{opt}} \approx 1.5\text{–}3.5 \times 10^{19}\;\mathrm{cm}^{-3}$ near $300\;\mathrm{K}$), stoichiometry control represents the primary lever governing both room-temperature power factor ($PF = S^2\sigma$) and the onset temperature of bipolar conduction [11, 24, 60, 142]. Increasing the Sb fraction from $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ ($x = 0.5$) toward $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$ ($x = 0.3$) lowers the formation energy of $\mathrm{Sb}_{\mathrm{Te}}'$ antisites and widens the bandgap, simultaneously raising $p_{\mathrm{H}}$ and shifting $T_{\max}$ from $\approx 300\text{–}340\;\mathrm{K}$ toward $370\text{–}450\;\mathrm{K}$ [101, 143–145]. Conversely, Bi-rich compositions ($x \approx 0.5\text{–}0.55$) suppress $p_{\mathrm{H}}$ and favor cryogenic or near-room-temperature cooling below $300\;\mathrm{K}$ [116, 144, 146].

Tellurium stoichiometry exerts an equally decisive influence because Te volatilization during melting or high-energy milling creates $\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$ donors and promotes $(\mathrm{Bi,Sb})_{\mathrm{Te}}'$ rearrangements [31, 32, 35]. Adding controlled excess Te ($1\text{–}10\;\mathrm{wt}\%$) serves a dual role: during liquid-phase sintering (above the $\approx 693\;\mathrm{K}$ $\mathrm{BST}\text{–}\mathrm{Te}$ eutectic), transient liquid Te accelerates densification, heals microcracks, and expels excess Te along grain boundaries while self-compensating $\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$ vacancies [31, 32, 36, 147–149]. In a strict Tier 1 study, D. Liu et al. [147] demonstrated that controlled Te excess in planetary-ball-milled $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{3.3}$ elevates $zT_{\mathrm{RT}}$ from $1.08$ to $1.22$ and $zT_{\max}$ from $1.21$ to $1.40$ at $375\;\mathrm{K}$ (Table 1), while Qin et al. [32] and Witting et al. [148] clarified how Te self-compensation balances defect equilibria and grain-boundary mobility when excess Te is properly expelled rather than retained as resistive intergranular films. At the same time, industrial ZM studies warn that excessive residual Te ($3\;\mathrm{wt}\%$) compromises long-term thermal stability at $523\;\mathrm{K}$ due to Te migration and volatilization [57]. Starting-powder particle size, atmosphere heat treatment, and non-equilibrium solidification kinetics also strongly shift native defect populations even at fixed nominal stoichiometry [102, 109–111, 150]. Notably, Fu et al. [150] uncovered that intrinsic Sb-rich nanoprecipitates formed during rapid solidification act as hidden carrier regulators and phonon scatterers, while Zhao et al. [151] recently showed that suppressing native antisite disorder in pristine $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$ yields a clean reference baseline for systematic doping comparisons.

### 3.2 Deep-Level, Aliovalent, and Amphoteric Doping

Beyond intrinsic Bi/Sb/Te stoichiometry, targeted extrinsic doping decouples near-room-temperature carrier optimization from mid-temperature bipolar suppression. Three chemical mechanisms have proven particularly effective:

1. **Deep-level and bandgap-widening dopants:** Introducing Group IIIA elements (In, Ga) or Cd/Zn/Se widens the fundamental bandgap or generates deep resonant/trapping levels that selectively suppress minority-electron excitation above $350\;\mathrm{K}$ [37, 38, 75, 107, 119, 152, 153]. Challenging the conventional assumption that deep levels inevitably harm electronic transport, Hu et al. [37] introduced indium-induced deep levels in the pseudo-ternary $\mathrm{Bi}_2\mathrm{Te}_3\text{–}\mathrm{Sb}_2\mathrm{Te}_3\text{–}\mathrm{In}_2\mathrm{Te}_3$ system ($\mathrm{Bi}_{0.475-x}\mathrm{Sb}_{1.525}\mathrm{In}_x\mathrm{Te}_3$) to enlarge the bandgap and flatten the conduction-band edge, then co-doped with shallow-acceptor Cu ($\mathrm{Bi}_{0.396}\mathrm{Sb}_{1.525}\mathrm{In}_{0.075}\mathrm{Cu}_{0.004}\mathrm{Te}_3$) to reach $zT_{\max} \approx 1.61$ at $390\;\mathrm{K}$ and $zT_{\mathrm{avg}} \approx 1.47$ ($300\text{–}500\;\mathrm{K}$). More recently, Yu et al. [39] combined In (deep-level/bandgap modulation) with Pb (acceptor tuning) to optimize both $PF$ and high-temperature bipolar resistance simultaneously.
2. **Aliovalent and amphoteric interstitial/substitutional dopants:** Heavy acceptors such as Pb [106] and Cd [153] raise $p_{\mathrm{H}}$ cleanly to push $T_{\max}$ into the $380\text{–}450\;\mathrm{K}$ power-generation window, whereas trace Cu [104, 105, 154, 155], Ag [156, 157], $\mathrm{AgSbTe}_2$ co-dopants [158], and anion–cation co-doping (e.g., NaCl [96], $\mathrm{Cu}_2\mathrm{GeSe}_3$ [124]) exhibit rich amphoteric behavior—occupying either substitutional $(\mathrm{Bi/Sb})$ sites (acceptors) or vdW interstitial sites (donors) depending on concentration and thermal history. Thiem et al. [154] systematically mapped amphoteric Cu occupancy in BST, showing how minute Cu additions ($<0.1\;\mathrm{at.}\%$) stabilize carrier concentration without sacrificing Hall mobility. Similarly, Lee et al. [155] used large-size water-atomized Cu-doped BST ($0.05\;\mathrm{wt}\%$ Cu) to suppress bipolar conduction and raise $zT_{\max}$ from $1.02$ ($300\;\mathrm{K}$) to $1.31$ at $425\;\mathrm{K}$ ($zT_{\mathrm{avg}} = 1.18$), though—as Section 3.4 reveals below—such strong acceptor doping lowers $zT_{\mathrm{RT}}$ from $1.02$ to $0.92$ relative to the unmodified control. Heavy large-radius dopants and transition metals (Ti, Fe, Ni) similarly modulate carrier density and point-defect mass-fluctuation scattering [103, 107, 135, 159].
3. **Magnetic-element and spin-fluctuation doping:** Incorporating trace ferromagnetic or paramagnetic species (e.g., Co, Fe, $\mathrm{Fe}_3\mathrm{O}_4$, $\mathrm{BaFe}_{12}\mathrm{O}_{19}$, $\mathrm{Co}_{0.5}\mathrm{Ni}_{0.5}\mathrm{Fe}_2\mathrm{O}_4$, or Mn-based intermetallics) has been reported to enhance Seebeck coefficients near room temperature via magnon-drag or spin-entropy contributions while simultaneously pinning grain boundaries [67, 123, 160–162]. In a strictly Tier 1 co-directional benchmark, C. Li et al. [67] incorporated $0.15\;\mathrm{wt}\%$ $\mathrm{Fe}_3\mathrm{O}_4$ nanoparticles into $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$, lifting matched room-temperature $zT_{\mathrm{RT}}$ from $1.02$ to $1.37$ ($+34.3\%$) and $zT_{\max}$ from $1.13$ to $1.50$ at $340\;\mathrm{K}$, alongside a measurable cooling enhancement.

### 3.3 Interfacial Energy Filtering and Electronic Band Alignment

Introducing nanoscale secondary phases—ranging from metals and semimetals [163–166] to chalcogenides [99, 138, 167–169], oxides [108, 170, 171], 2D MXenes [98], polyoxometalate (POM) sub-nanometer clusters [40], and conducting or amorphous polymers [172, 173]—is widely invoked to enhance the Seebeck coefficient through interfacial energy filtering: a modest valence-band offset ($\Delta E_{\mathrm{V}} \approx 0.05\text{–}0.15\;\mathrm{eV} \approx 2\text{–}5\,k_{\mathrm{B}}T$) preferentially scatters low-energy holes while transmitting high-energy carriers [86, 87]. In practice, true energy filtering is demanding to achieve because excessive barrier heights degrade $\sigma$ faster than $S^2$ rises, and chemical reaction at the sintering temperature frequently converts nominal additives into doped matrix solid solutions [164, 165]. Indeed, systematic screening of eight transition metals ($x = 0.1$) in MS–SPS BST by D. H. Kim et al. [165] revealed that seven of eight metals formed tellurides and degraded $zT$, with only non-reacting elemental W delivering a modest $+5.7\%$ peak increase over a low baseline ($0.70 \to 0.74$). By contrast, chemically matched interfaces—such as $8\;\mathrm{mol}\%$ $\mathrm{FeTe}_2$ inclusions (Shin et al. [163], lifting $zT_{\mathrm{RT}}$ from $0.96$ to $1.35$ and $zT_{\max}$ to $1.52$ at $396\;\mathrm{K}$), semi-coherent $\mathrm{Bi}_2\mathrm{Te}_3/\mathrm{WSe}_2$ heterostructures [99], sub-1 nm phosphotungstic POM clusters [40], atomistically dynamic vdW-gap modifiers [114, 141], and carefully selected $\mathrm{NiTe}_2$ precipitates [164]—maintain high carrier mobility while suppressing minority-carrier transport. External tensile stress [136] and high-pressure electronic topological transitions ($1.8\;\mathrm{GPa}$) [140] further confirm that small shifts in valley degeneracy and band-edge curvature strongly amplify $PF$, though hydrostatic pressure approaches lie outside ambient-pressure device operation.

### 3.4 Measurement Fidelity and Peak-to-Room-Temperature Divergence

Evaluating our full-curve digitized core under strict axis-matched criteria reveals that **how and where $zT$ is benchmarked alters the apparent effectiveness of electrical and microstructural modifications far more strongly than commonly recognized**. Figure 2a projects all $n = 41$ ambient-pressure bulk studies (Tiers 1–3) with complete, strictly room-temperature-compliant ($295\text{–}305\;\mathrm{K}$) electrical transport onto the $S_{\mathrm{RT}}\text{–}\sigma_{\mathrm{RT}}$ plane overlaid with constant power-factor ($PF$) and weighted-mobility ($\mu_{\mathrm{W}}$) isolines. Modified BST alloys cluster along a narrow transport corridor bounded by $\mu_{\mathrm{W}} \approx 350\text{–}650\;\mathrm{cm}^2\,\mathrm{V}^{-1}\,\mathrm{s}^{-1}$ and $PF \approx 3.0\text{–}5.5\;\mathrm{mW\,m}^{-1}\,\mathrm{K}^{-2}$. Crucially, Figure 2b demonstrates a highly significant inverse correlation between room-temperature Seebeck coefficient $S_{\mathrm{RT}}$ and peak-efficiency temperature $T_{\max}$ (**Spearman $\rho = -0.635$, $p = 8.32 \times 10^{-6}$, $n = 41$**): lightly doped alloys ($S_{\mathrm{RT}} = 215\text{–}260\;\mu\mathrm{V\,K}^{-1}$) peak near $295\text{–}340\;\mathrm{K}$ (ideal for Peltier cooling), whereas heavily hole-doped alloys ($S_{\mathrm{RT}} = 140\text{–}205\;\mu\mathrm{V\,K}^{-1}$) suppress bipolar conduction and shift $T_{\max}$ into $360\text{–}475\;\mathrm{K}$ (ideal for mid-temperature power generation).

![Fig. 2](figures_v4_en/Fig2_Transport_Plane_and_Measurement_Fidelity_v4.pdf)

*Fig. 2. Room-temperature electrical transport corridor and measurement-fidelity synthesis across verified ambient-pressure p-type BST bulk studies (53-study full-curve digitized core). (a) Room-temperature Seebeck coefficient ($S_{\mathrm{RT}}$) versus electrical conductivity ($\sigma_{\mathrm{RT}}$) for strictly RT-compliant ambient bulk studies ($295\text{–}305\;\mathrm{K}$, Tiers 1–3, $n = 41$; excluding one thick-film [139] and one $1.8\;\mathrm{GPa}$ study [140]), stratified by measurement-axis fidelity and overlaid with constant power-factor ($PF$, $\mathrm{mW\,m}^{-1}\,\mathrm{K}^{-2}$) and weighted-mobility ($\mu_{\mathrm{W}}$, $\mathrm{cm}^2\,\mathrm{V}^{-1}\,\mathrm{s}^{-1}$) isolines. (b) Strong inverse correlation between $S_{\mathrm{RT}}$ and peak temperature $T_{\max}$ (Spearman $\rho = -0.635$, $p = 8.32 \times 10^{-6}$), separating near-room-temperature cooling compositions from mid-temperature power-generation compositions. (c) Same-cohort paired geometric-mean $zT$ gains at own-peak versus matched room temperature ($295\text{–}305\;\mathrm{K}$) within the strict Tier 1 cohort ($n = 16$), alongside two sensitivity checks excluding the high-temperature nanotwin design [174] ($n = 15$) or three left-edge $300\;\mathrm{K}$-peak baselines [155, 156, 175] ($n = 13$); error bars show BCa 95% confidence intervals. (d) Peak-minus-RT gain gap versus peak-temperature shift $\Delta T_{\max}$ across the same $n = 16$ cohort (Spearman $\rho = 0.872$, $p = 1.09 \times 10^{-5}$).*

Because doping and defect chemistry routinely shift $T_{\max}$ upward—across all 48 ambient-pressure studies with complete temperature curves, $21/48$ shift $T_{\max}$ upward by $>5\;\mathrm{K}$ versus only $8/48$ downward, and within the strict Tier 1 RT-compliant cohort ($n = 16$) **8/16 shift upward and 0/16 shift downward**—comparing own-peak $zT_{\max}$ against matched room-temperature $zT_{\mathrm{RT}}$ within the **exact same cohort** isolates how much of a headline peak gain persists at ambient temperature (Fig. 2c). Across the primary Tier 1 cohort ($n = 16$):

- **Own-peak geometric-mean gain:** **$+23.1\%$** (bias-corrected accelerated [BCa] 95% CI: $+10.6\%$ to $+30.3\%$).
- **Matched room-temperature gain ($295\text{–}305\;\mathrm{K}$):** **$+11.8\%$**, whose BCa 95% CI spans zero (**$-6.0\%$ to $+22.6\%$**) and does not reach parametric significance (paired $t$-test $p = 0.105$; borderline non-parametric Wilcoxon $p = 0.0386$). Thus, while individual cooling-oriented strategies yield genuine room-temperature gains, average matched-RT enhancement across unmodified-to-modified Tier 1 studies is substantially more modest and heterogeneous than headline peak statistics imply.
- **Paired peak-to-RT ratio gap:** $\exp\!\big(\overline{\ln(R_{\mathrm{peak}}/R_{\mathrm{RT}})}\big) - 1 = \mathbf{+10.1\%}$ (BCa 95% CI: **$+4.0\%$ to $+19.5\%$**; $12/16$ studies gain more at their peak than at room temperature; exact paired Wilcoxon **$p = 0.0092$**, paired $t$-test $p = 0.0163$).

Two pre-specified sensitivity checks clarify the physical driver of this divergence (Fig. 2c): excluding one deliberately high-temperature nanotwin design ($T_{\max} = 473\;\mathrm{K}$, where $zT_{\mathrm{RT}}$ intentionally decreases [174]; $n = 15$) lifts matched-RT gain to $+17.8\%$ versus $+27.2\%$ at peak while retaining a significant paired gap ($+8.0\%$, Wilcoxon $p = 0.0181$). Conversely, excluding three studies whose unmodified controls already peak at the $300\;\mathrm{K}$ measurement boundary [155, 156, 175] ($n = 13$) narrows the paired gap to $+5.3\%$ and renders it borderline non-significant (Wilcoxon $p = 0.0681$, paired $t$-test $p = 0.123$). Together with the strong correlation between peak-minus-RT gain gap and $\Delta T_{\max}$ (**Spearman $\rho = 0.872$, $p = 1.09 \times 10^{-5}$**, Fig. 2d), these results indicate that **carrier-driven upward peak shifting is a major driver of the observed peak-to-RT gap**. Equally instructive is a baseline-controlled comparison: among strict Tier 1 studies starting from a commercially competitive room-temperature baseline ($zT_{\mathrm{RT,ctrl}} \ge 1.0$, $n = 9$), a $>20\%$ gain is achieved in **4/9** studies at their peak [44, 67, 155, 175] but in only **1/9** study at matched room temperature [67] (expanding to $5/13$ when the baseline threshold is relaxed to $zT_{\mathrm{RT,ctrl}} \ge 0.90$).

Finally, aggregate reporting diagnostics across the expanded 80-study bulk cohort highlight constructive opportunities to strengthen transport metrology without singling out individual papers: **30/80 studies (37.5%)** omit or leave ambiguous the electrical or thermal measurement direction (Tier 3), and **4/80 (5.0%)** pair orthogonal transport axes or exhibit $>5\%$ figure–text closure discrepancies (Tier 4). In our expanded valid-peak sample ($n = 64$ studies with matched controls across all tiers), the overall geometric-mean peak gain is $+24.8\%$ versus $+19.3\%$ among strict Tier 1 studies ($n = 27$), underscoring why explicit axis-matched reporting is indispensable before translating laboratory claims to cooling or power modules.

---

## 4. Multiscale Microstructure and Phonon Engineering

### 4.1 Nanograins, Bimodal Architectures, and Coherent Nanotwins

Because the lattice thermal conductivity of single-crystal or ZM p-type BST near $300\;\mathrm{K}$ ($\kappa_{\mathrm{lat}} \approx 0.7\text{–}1.1\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$) still contributes roughly half of $\kappa_{\mathrm{tot}}$, introducing phonon-scattering centers spanning atomic point defects ($<1\;\mathrm{nm}$), line dislocations and nanoprecipitates ($2\text{–}30\;\mathrm{nm}$), and grain boundaries ($50\;\mathrm{nm}\text{–}2\;\mu\mathrm{m}$) has been the centerpiece of BST research since 2008 [22, 23, 88, 93, 94]. High-energy ball milling followed by hot pressing (BM–HP) refines grain size to $10\text{–}100\;\mathrm{nm}$ and introduces dense high-angle grain boundaries and Te-rich nanoprecipitates (Fig. 3a), lowering $\kappa_{\mathrm{res,RT}}$ from $0.93$ to $0.50\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$ while elevating $zT_{\max}$ to $1.40$ at $373\;\mathrm{K}$ [22, 93]. Rapid solidification by melt spinning coupled with spark plasma sintering (MS–SPS) [26–30, 176], chill-casting combined with cryogenic ball milling [177], and scalable powder-generation routes such as spark erosion [178] or cold-press sintering of $200\;\mathrm{nm}$ powders [101] similarly generate hierarchical nanograins while limiting oxygen contamination.

However, indiscriminate grain refinement introduces a fundamental trade-off: high-angle grain boundaries scatter charge carriers alongside long-wavelength phonons, eroding $\mu_{\mathrm{W}}$ and creating severe donor-like compensation if powders are over-milled [33, 35, 79]. Three refined architectural paradigms address this trade-off:

1. **Bimodal and recrystallized grain structures:** Controlled hot deformation/forging of fine powders triggers dynamic recrystallization, producing coarse textured grains ($5\text{–}20\;\mu\mathrm{m}$) that preserve in-plane carrier mobility embedded with nanoscale recrystallized grains and precipitates that scatter phonons [51, 52, 117, 179]. In an early hot-forging demonstration, Shen et al. [51] showed that recrystallization elevates room-temperature performance to $zT \approx 1.32$ (though cross-directional transport measurements in that early work underscore the importance of co-directional axis matching).
2. **Coherent and gradient nanotwins:** Twin boundaries aligned with basal QLs exhibit minimal electrostatic potential perturbation for holes while strongly scattering mid-to-long-wavelength phonons and blocking dislocation slip, simultaneously raising strength and high-temperature stability [121, 174, 180]. H. Qin et al. [174] introduced high-density coherent QL nanotwins in Te-deficient $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{2.97}$ via liquid-phase sintering and hot deformation (Fig. 3d), shifting the efficiency peak to $473\;\mathrm{K}$ ($zT_{\mathrm{avg}} = 1.07$ reported across $303\text{–}523\;\mathrm{K}$) while elevating compressive toughness; Pang et al. [180] further engineered gradient nanotwins in $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.496}\mathrm{Cu}_{0.004}\mathrm{Te}_{2.98}$, achieving $224\;\mathrm{MPa}$ compressive strength, $58\;\mathrm{MPa}$ bending strength, $zT_{\max} = 1.45$ at $350\;\mathrm{K}$, $zT_{\mathrm{avg}} = 1.20$ ($300\text{–}500\;\mathrm{K}$), and a 17-pair module efficiency of $6.5\%$ ($\Delta T = 200\;\mathrm{K}$).
3. **Selective-dissolution nanoporosity and acoustic–optical phonon coupling:** Impurity-free nanoporous networks [117] and tailored lattice anharmonicity that strengthens acoustic–optical phonon coupling [121] offer complementary pathways to depress $\kappa_{\mathrm{lat}}$ without introducing foreign insulating phases.

### 4.2 Grain-Boundary Dislocation Arrays and Lattice Strain

Dense edge-dislocation arrays embedded along low-angle grain boundaries target mid-frequency phonons (relaxation rate $\tau_{\mathrm{DC}}^{-1} \propto \omega^3$ for dislocation cores and $\tau_{\mathrm{DS}}^{-1} \propto \omega$ for long-range strain fields) where neither point defects ($\propto \omega^4$) nor coarse grain boundaries ($\propto \omega^0$) scatter efficiently [36, 44, 53, 181–183]. In a landmark 2015 study, S. I. Kim et al. [36] expelled liquid Te from $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 25\;\mathrm{wt}\%$ excess Te during SPS to form dense grain-boundary dislocation arrays, reporting $\kappa_{\mathrm{res,RT}} = 0.35\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$ ($0.33\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$ at $320\;\mathrm{K}$), $zT_{\max} = 1.86$ at $320\;\mathrm{K}$, and a single-stage cooling drop of $\Delta T_{\max} = 81\;\mathrm{K}$ at $T_{\mathrm{h}} = 300\;\mathrm{K}$ (Section 6.2).

The subsequent public scientific dialogue between S. I. Kim et al. [36, 184] and Deng et al. [66, 185] illustrates precisely why strict axis-matching and thermal-attribution standards are scientifically constructive. First, the primary text of Ref. [36] did not explicitly specify whether electrical conductivity and thermal diffusivity were measured along identical crystallographic/pressing directions—making it a Tier 3 record in our taxonomy—and subsequent theoretical analysis showed that dislocation cores also interact with carrier transport [184]. Second, Deng et al. [185] systematically reproduced the liquid-phase Te-expulsion route with strict co-directional characterization, finding $\kappa_{\mathrm{lat}} \approx 0.50\text{–}0.55\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$ and $zT_{\max} = 1.24$ in pure BST (and $zT_{\max} = 1.40$, $zT_{\mathrm{avg}} = 1.20$ under Tier 1 co-directional testing when stabilized by $\mathrm{ZnTe}$ nanoprecipitates [66]). Importantly, this replication did not refute dislocation phonon scattering; rather, it refined its quantitative magnitude under axis-matched testing and highlighted that strain-mediated point defects and coherent dislocation pinning are needed to keep dislocation arrays thermally stable during sintering and service [182, 183].

A second boundary case warranting transparent metrological framing is the recent super-gravity remelting (SG-RM) report by Zhou et al. [54], which achieved a remarkable $zT_{\max} = 1.97$ at $375\;\mathrm{K}$ ($zT_{\mathrm{avg}} = 1.66$, $300\text{–}500\;\mathrm{K}$) and an industrial 127-pair module efficiency of $6.4\%$ ($\Delta T = 184\;\mathrm{K}$) via ultra-high-density multiscale defects and strong texture. In that study, transport properties are measured relative to the super-gravity centrifugal field axis (rather than a uniaxial SPS pressing axis), and the reported $\kappa_{\mathrm{res,RT}}$ ($0.19\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$ under SPB) approaches the Cahill amorphous minimum; independent multi-laboratory round-robin replication [72, 186] and direct $L(T)$ verification [85] will be pivotal to establish how much of the reported $zT$ record derives from phonon suppression versus anisotropic transport or Lorenz-model assumptions.

### 4.3 Multiscale Nanocomposites and Interfacial Phonon Scattering

Embedding thermodynamically stable second-phase nanoinclusions into BST creates semi-coherent or incoherent phase boundaries surrounded by localized strain fields and misfit dislocations (Fig. 3b–c), achieving all-scale hierarchical phonon scattering [43, 88]. Across our expanded 80-study database, four classes of nanoinclusions have emerged as the most reproducible:

- **Semi-coherent chalcogenides and layered silicates:** $\mathrm{FeTe}_2$ ($8\;\mathrm{mol}\%$; Shin et al. [163], Tier 1, $zT_{\max} = 1.52$ at $396\;\mathrm{K}$, $\kappa_{\mathrm{res,RT}} = 0.70 \to 0.46\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$), $\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$ ($1\;\mathrm{mol}\%$; Tan et al. [44], Fig. 3b, Tier 1, $zT_{\max} = 1.35$ at $373\;\mathrm{K}$, $zT_{\mathrm{avg}} = 1.21$), $\mathrm{SnSe}$ ($0.5\;\mathrm{wt}\%$; Chen et al. [47], Tier 1, $zT_{\max} = 1.38$), $\mathrm{Cu}_3\mathrm{SbSe}_3$ ($0.04\;\mathrm{wt}\%$; Li et al. [48], Tier 1, $zT_{\max} = 1.45$, $zT_{\mathrm{avg}} = 1.30$), $\mathrm{Cu}_8\mathrm{GeSe}_6$ ($0.08\;\mathrm{wt}\%$; Tong et al. [175], Tier 1, $zT_{\max} = 1.30$, $zT_{\mathrm{avg}} = 1.13$), and $\mathrm{ZnSb}$/$\mathrm{Se}$ co-engineering [46] ($zT_{\max} = 1.51$, $zT_{\mathrm{avg}} = 1.47$). Because these phases share Te/Se sublattices or layered symmetry with BST, they preserve hole mobility while pinning grain boundaries.
- **Halide perovskites, ferroelectrics, and amorphous frameworks:** All-inorganic $\mathrm{CsPbI}_3$ ($0.5\;\mathrm{mol}\%$; Jin et al. [19], Fig. 3c, Tier 1, $zT_{\max} = 1.50$ at $398\;\mathrm{K}$, $zT_{\mathrm{avg}} = 1.40$) induces dense interfacial dislocation arrays verified by geometric phase analysis (GPA); ferroelectric $\mathrm{PbTiO}_3$ [45] ($zT_{\max} = 1.47$), perovskite $\mathrm{ZnSnO}_3$ [187], amorphous Prussian blue frameworks [20] ($zT_{\mathrm{avg}} = 1.27$), and amorphous boron [41, 42] similarly create intense local strain fields that depress $\kappa_{\mathrm{lat}}$ to $0.35\text{–}0.50\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$.
- **Refractory oxides, ceramics, and covalent Zener pinners:** Embedding $0.01\;\mathrm{vol}\%$ mesoporous $\mathrm{SiO}_2$ nanoparticles into $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ (Park et al. [171], Tier 1) cuts SPB $\kappa_{\mathrm{res,RT}}$ by $45.6\%$ ($0.90 \to 0.49\;\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1}$) and lifts $zT_{\mathrm{RT}}$ from $0.78$ to $1.15$ ($zT_{\max} = 1.28$ at $363\;\mathrm{K}$), while $\mathrm{SiC}$ [49, 188, 189], $\mathrm{MgB}_2$ [97], elemental $\mathrm{Si}$ (Başar Boz et al. [100], $zT_{\max} = 1.56$ at $323\;\mathrm{K}$), $\mathrm{B}_4\mathrm{C}$/oxides [108, 170, 190], glass inclusions [191], and carbon nanofibers [192] serve as Zener-pinning agents that stabilize fine grains and boost fracture toughness during dicing and hot forging.
- **Van der Waals-gap and sub-nanometer modifiers:** Sub-1 nm phosphotungstic POM clusters (W. Zhao et al. [40], Tier 1, $zT_{\max} = 1.46$ at $348\;\mathrm{K}$, $zT_{\mathrm{avg}} = 1.28$), lattice-plainified/strained interfaces [113], and corrugated vdW gaps [114, 141] target cross-plane phonon propagation without disrupting basal-plane electrical conduction.

![Fig. 3](figures_v4_en/Fig3_Microstructure_Scattering_Composite_v4.pdf)

*Fig. 3. Representative multiscale phonon-scattering microstructures in p-type BST bulk alloys. (a) Bright-field TEM (A) and high-resolution TEM (B) showing nanocrystalline grains ($10\text{–}50\;\mathrm{nm}$) and clean high-angle grain boundaries in ball-milled hot-pressed BST (adapted from Poudel et al. [22]). (b) High-resolution TEM of semi-coherent $(\mathrm{Sb,Bi})_2\mathrm{Si}_2\mathrm{Te}_6$/$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ interfacial transition zones (Regions 1–2) that scatter phonons while preserving hole transport (adapted from Tan et al. [44]). (c) HR-TEM, FFTs, and geometric phase analysis (GPA) strain map ($\varepsilon_{xx}$) around $\mathrm{CsPbI}_3$ nanoinclusions showing high-density interfacial dislocation arrays (adapted from Jin et al. [19]). (d) Quintuple-layer structural model and atomic-resolution HAADF-STEM image of coherent nanotwin boundaries ($\mathrm{TB}_1$, $\mathrm{TB}_2$) in Te-deficient hot-deformed BST (adapted from H. Qin et al. [174]).*

### 4.4 The $\mu_{\mathrm{W}}$–$\kappa_{\mathrm{res}}$ Decoupling Plane and Lorenz-Number Sensitivity

A central claim of multiscale nanostructuring is the **decoupling of electrical and thermal transport**—simultaneously increasing $\mu_{\mathrm{W}}$ and lowering $\kappa_{\mathrm{res}}$ so that the thermoelectric quality factor $B \propto \mu_{\mathrm{W}}/\kappa_{\mathrm{res}}$ rises cleanly. Figure 4a evaluates this claim across all $n = 24$ strictly room-temperature-compliant ($295\text{–}305\;\mathrm{K}$), co-directionally measured studies (Tiers 1–2) in our 53-study full-curve digitized core. Encouragingly, **13/24 studies (54.2%)** fall in Quadrant I ($\Delta\mu_{\mathrm{W}} > 0$ and $\Delta\kappa_{\mathrm{res}} < 0$), **7/24** reach a high modified ratio $\mu_{\mathrm{W}}/\kappa_{\mathrm{res}} > 900\;\mathrm{cm}^2\,\mathrm{V}^{-1}\,\mathrm{s}^{-1}\,(\mathrm{W\,m}^{-1}\,\mathrm{K}^{-1})^{-1}$, and **4/24** satisfy both benchmarks simultaneously (within Tier 1 single-factor studies alone, $12/16$ enter Quadrant I, $4/16$ exceed $900$, and $3/16$ meet both). Representative Quadrant I exemplars include C. Li et al. [67], W. Zhao et al. [40], and Shin et al. [163]. By contrast, strongly acceptor-doped systems aimed at mid-temperature power generation trade away room-temperature mobility for bipolar suppression: Lee et al. [155] lands in **Quadrant IV** ($\mu_{\mathrm{W}}$ $406 \to 397$, $\kappa_{\mathrm{res}}$ $0.65 \to 0.56$, ratio $625 \to 706$), while H. Qin et al. [174] lands in **Quadrant III** at $303\;\mathrm{K}$ before peaking strongly at $473\;\mathrm{K}$. Conversely, Shi et al. [156] lifts $\mu_{\mathrm{W}}$ ($407 \to 443$) at $300\;\mathrm{K}$ even as $zT_{\mathrm{RT}}$ slips ($0.87 \to 0.80$) due to higher electronic heat conduction.

Two methodological cautions are essential when interpreting Figure 4a. First, $\mu_{\mathrm{W}}$ and $\kappa_{\mathrm{res}}$ share $(S, \sigma)$ as algebraic inputs, so measurement error in $\sigma$ or $S$ induces correlated shifts along the plane. Second, **concurrent numerical improvement** in Quadrant I is not equivalent to **independently verified mechanistic decoupling**: across our 53-study full-curve core, **0/53 studies** simultaneously satisfy all nine strict mechanistic criteria (axis-matched transport, direct Hall mobility verification, direct $C_p$ measurement, inelastic Lorenz verification, replicate variance, and quantitative microscopy confirming single-variable isolation).

![Fig. 4](figures_v4_en/Fig4_Decoupling_and_Lorenz_Sensitivity_v4.pdf)

*Fig. 4. Thermal-attribution sensitivity and $\mu_{\mathrm{W}}\text{–}\kappa_{\mathrm{res}}$ decoupling analysis (53-study full-curve digitized core). (a) Relative changes in weighted mobility ($\Delta\mu_{\mathrm{W}}$) versus exact-SPB residual thermal conductivity ($\Delta\kappa_{\mathrm{res}}$) at $295\text{–}305\;\mathrm{K}$ for all co-directionally measured studies ($n = 24$), colored by modified quality ratio $\mu_{\mathrm{W}}/\kappa_{\mathrm{res}}$; Lee 2022 [155] occupies Quadrant IV and H. Qin 2022 [174] occupies Quadrant III at room temperature. (b) Common inelastic Lorenz scaling trajectories ($f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$) for the strict Tier 1 RT-compliant cohort claiming $\ge 15\%$ SPB $\kappa_{\mathrm{res}}$ reduction (D7, $n = 10$): 4/10 studies (C. Li 2020 [67], W. Zhao 2024 [40], Shin 2018 [163], and Park 2026 [171]) remain below $-15\%$ throughout (navy), while 6/10 attenuate to $-7.7\%$ to $-13.1\%$ at $f = 0.70$ (ochre). (c) Two-dimensional asymmetric Lorenz sensitivity map $(f_{\mathrm{ctrl}}, f_{\mathrm{mod}}) \in [0.70, 1.00]^2$ for D7 ($n = 10$); solid diagonal indicates $f_{\mathrm{mod}} = f_{\mathrm{ctrl}}$ and terracotta dashed lines bound the physical band $|f_{\mathrm{mod}} - f_{\mathrm{ctrl}}| \le 0.15$, where the minimum pass count is 3/10 (C. Li 2020 [67] dips to $-14.4\%$ at $f_{\mathrm{ctrl}} = 1.00, f_{\mathrm{mod}} = 0.85$, though mobility-consistent directional constraints retain 4/10). (d) Summary retention rates across four representative denominators (D1, D4, D7, D8) under common scaling, full asymmetric band, Monte Carlo Scenario F ($P \ge 0.80$), and joint criteria (full D1–D8 matrix in SI Table S2).*

To evaluate how robustly claimed $\kappa_{\mathrm{res}}$ reductions survive the inelastic Lorenz uncertainty demonstrated by Candolfi et al. [85], we focus on the cleanest diagnostic denominator—**D7 ($n = 10$): strict Tier 1, RT-compliant ($295\text{–}305\;\mathrm{K}$) studies exhibiting $\Delta\kappa_{\mathrm{res}} \le -15\%$ under exact SPB ($f = 1.00$)**—where Figure 4b–d reveals a nuanced, physically informative picture:

- **Primary sensitivity (common inelastic scaling, $f_{\mathrm{ctrl}} = f_{\mathrm{mod}} \in [0.70, 1.00]$):** **4/10 studies** [40, 67, 163, 171] retain $\Delta\kappa_{\mathrm{res}} \le -15\%$ across the entire interval. Crucially, the remaining **6/10 studies** do **not** vanish to zero or reverse sign; rather, their apparent $\kappa_{\mathrm{res}}$ reductions attenuate smoothly from $-15.5\%\text{–}-21.4\%$ at $f = 1.00$ to **$-7.7\%\text{–}-13.1\%$ at $f = 0.70$**.
- **Sensitivity 1 (full unconstrained asymmetric band, $|f_{\mathrm{mod}} - f_{\mathrm{ctrl}}| \le 0.15$):** Pass count tightens marginally from **4/10 to 3/10** [40, 163, 171], because C. Li et al. [67] reaches $-14.37\%$ at the corner $(f_{\mathrm{ctrl}} = 1.00, f_{\mathrm{mod}} = 0.85)$ (Fig. 4c).
- **Sensitivity 2 (mobility-directed asymmetric + Monte Carlo Scenario F joint criterion):** Recognizing that stronger impurity/interface scattering shifts $f$ consistently with lower carrier mobility ($\mu_{\mathrm{H}}$ drops $266.2 \to 258.3\;\mathrm{cm}^2\,\mathrm{V}^{-1}\,\mathrm{s}^{-1}$ in Ref. [67]), restricting to physically consistent $(f_{\mathrm{mod}} \ge f_{\mathrm{ctrl}})$ together with Monte Carlo uncertainty propagation ($P(\Delta\kappa_{\mathrm{res}} \le -15\%) \ge 0.80$) restores the pass count to **4/10**.

Across broader denominators (Fig. 4d; full D1–D8 matrix in SI Table S2), **19/25** RT-compliant studies with $\ge 15\%$ SPB drop (D5) pass common scaling (17/25 full asymmetric), and **11/11** axis-unreported Tier 3 studies (D8) pass common scaling—largely because Tier 3 papers often report larger apparent $\kappa_{\mathrm{tot}}$ drops whose axis alignment cannot be verified. **Table 1** synthesizes 22 representative p-type BST bulk studies pulled directly from our verified paired database (plus the commercial ZM baseline), explicitly pairing each record with its **Evidence Tier (1–4)** and metrological provenance notes.

### Table 1. Representative p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ Bulk Studies Stratified by Engineering Strategy and Evidence Tier

| Study (Year) | Composition & Modification | Process | Axis & Tier | $zT_{\mathrm{RT}}$ (ctrl $\to$ mod) | $zT_{\max}$ (ctrl $\to$ mod, $T_{\max}$) | $zT_{\mathrm{avg}}$ (Window) | $\kappa_{\mathrm{res,RT}}$ ($\mathrm{W\,m}^{-1}\mathrm{K}^{-1}$) | Metrological Provenance & Remarks |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Stoichiometry & Defect Chemistry** | | | | | | | | |
| Jiang et al. (2005) [24] | Commercial $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ | ZM | $\parallel$ growth (Ref.) | $\sim 1.00$ | $1.00$ ($300\;\mathrm{K}$) | $0.75$ ($300\text{–}500\;\mathrm{K}$) | $\sim 0.85$ | Industrial baseline; flexural $<40\;\mathrm{MPa}$ [25] |
| D. Liu et al. (2022) [147] | $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{3.3}$ (excess Te) | PBM–SPS | $\perp$ press, **Tier 1** | $1.08 \to 1.22$ | $1.21 \to 1.40$ ($375\;\mathrm{K}$) | $1.23$ ($300\text{–}500\;\mathrm{K}$) | $0.59 \to 0.55$ | Te self-compensation & defect control |
| Qu et al. (2024) [158] | $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 0.15\;\mathrm{wt}\%\;\mathrm{AgSbTe}_2$ | Melt–SPS | $\perp$ press, **Tier 1** | $1.10 \to 1.16$ | $1.22 \to 1.35$ ($393\;\mathrm{K}$) | $1.25$ ($303\text{–}483\;\mathrm{K}$) | $0.72 \to 0.58$ | Bipolar suppression & point-defect scattering |
| Lee et al. (2022) [155] | $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 0.05\;\mathrm{wt}\%\;\mathrm{Cu}$ | WA–SPS | $\parallel$ press, **Tier 1** | $1.02 \to 0.92$ | $1.02 \to 1.31$ ($425\;\mathrm{K}$) | $1.18^{\text{a}}$ ($300\text{–}500\;\mathrm{K}$) | $0.65 \to 0.56$ | Q-IV at RT; $+125\;\mathrm{K}$ peak shift |
| Shi et al. (2021) [156] | $\mathrm{Bi}_{0.48}\mathrm{Sb}_{1.52}\mathrm{Te}_3 + 0.3\;\mathrm{wt}\%\;\mathrm{AgBiSe}_2$ | Melt–SPS | $\perp$ press, **Tier 1** | $0.87 \to 0.80$ | $0.87 \to 1.10$ ($375\;\mathrm{K}$) | $0.94$ ($300\text{–}500\;\mathrm{K}$) | $0.85 \to 0.74$ | $\mu_{\mathrm{W}}$ rises $407 \to 443$ despite RT $zT$ dip |
| Thoravat et al. (2026) [96] | $(\mathrm{BST})_{0.995}(\mathrm{NaCl})_{0.005}$ (dicing-free) | BM–SPS | $\parallel$ press, **Tier 1** | — | $1.49$ ($350\;\mathrm{K}$) | $1.40$ ($300\text{–}425\;\mathrm{K}$) | $0.48 \to 0.45$ | Wiley OA; 31-pair dicing-free TEG $3.4\%$ |
| **Nanostructuring, Twins & Dislocations** | | | | | | | | |
| Poudel et al. (2008) [22] | Nanocrystalline $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ | BM–HP | Isotropic, **Tier 2** | $0.96 \to 1.18$ | $1.04 \to 1.40$ ($373\;\mathrm{K}$) | — | $0.93 \to 0.50$ | Landmark BM–HP vs. commercial ingot |
| Deng et al. (2018) [185] | $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 25\;\mathrm{wt}\%$ Te (LPS) | MS–LPS | $\perp$ press, **Tier 1** | $1.06 \to 1.15$ | $1.10 \to 1.24$ ($350\;\mathrm{K}$) | — | $0.67 \to 0.68$ | Strict co-dir. replication of Ref. [36] |
| S. I. Kim et al. (2015) [36] | $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 25\;\mathrm{wt}\%$ Te (LPS) | MS–LPS | Unspec., **Tier 3**$^{\text{b}}$ | $1.25 \to 1.72$ | $1.29 \to 1.86$ ($320\;\mathrm{K}$) | — | $0.58 \to 0.35$ | Dense GB dislocations; $\Delta T_{\max}=81\;\mathrm{K}$ ($300\;\mathrm{K}$) |
| Deng et al. (2018) [66] | $\mathrm{Bi}_{0.46}\mathrm{Sb}_{1.54}\mathrm{Te}_3 + 1.5\;\mathrm{at.}\%\;\mathrm{ZnTe}$ | MS–SPS | $\perp$ press, **Tier 1**$^{\text{c}}$ | $1.11 \to 1.17$ | $1.22 \to 1.40$ ($373\;\mathrm{K}$) | $1.20$ ($300\text{–}500\;\mathrm{K}$) | $0.64 \to 0.52$ | Co-dir. dislocation study; 71-pair TEG $5.0\%$ |
| H. Qin et al. (2022) [174] | $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{2.97}$ (QL nanotwins) | LPS–HD | $\perp$ press, **Tier 1** | $1.22 \to 0.62$ | $1.33 \to 1.01$ ($473\;\mathrm{K}$) | $1.07^{\text{d}}$ ($303\text{–}523\;\mathrm{K}$) | $0.57 \to 0.70$ | Q-III at RT; high-$T$ peak ($473\;\mathrm{K}$) & strength |
| **Multiscale Nanocomposites & Interfaces** | | | | | | | | |
| Shin et al. (2018) [163] | $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 8\;\mathrm{mol}\%\;\mathrm{FeTe}_2$ | BM–SPS | $\perp$ press, **Tier 1** | $0.96 \to 1.35$ | $1.06 \to 1.52$ ($396\;\mathrm{K}$) | — | $0.70 \to 0.46$ | **Lorenz-robust** ($\le -15\%$ across full $f$ band) |
| C. Li et al. (2020) [67] | $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 0.15\;\mathrm{wt}\%\;\mathrm{Fe}_3\mathrm{O}_4$ | BM–SPS | $\perp$ press, **Tier 1** | $1.02 \to 1.37$ | $1.13 \to 1.50$ ($340\;\mathrm{K}$) | — | $0.71 \to 0.55$ | **RT & Lorenz exemplar** ($+34\%$ RT gain over $1.02$ ctrl) |
| Tong et al. (2022) [175] | $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 0.08\;\mathrm{wt}\%\;\mathrm{Cu}_8\mathrm{GeSe}_6$ | Melt–SPS | $\perp$ press, **Tier 1** | $1.02 \to 1.07$ | $1.02 \to 1.30$ ($375\;\mathrm{K}$) | $1.13$ ($300\text{–}500\;\mathrm{K}$) | $0.74 \to 0.55$ | 17-pair module $\eta = 5.3\%$ ($\Delta T = 250\;\mathrm{K}$) |
| Jin et al. (2024) [19] | $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 0.5\;\mathrm{mol}\%\;\mathrm{CsPbI}_3$ | BM–SPS | $\parallel$ press, **Tier 1** | $0.94 \to 1.28$ | $1.00 \to 1.50$ ($398\;\mathrm{K}$) | $1.40$ ($298\text{–}523\;\mathrm{K}$) | $0.67 \to 0.54$ | 2-pair hybrid TEG $7.3\%$; cooling $64\text{–}81\;\mathrm{K}$ |
| W. Zhao et al. (2024) [40] | $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 0.1\;\mathrm{mol}\%$ PW POM | BM–SPS | $\parallel$ press, **Tier 1** | $0.92 \to 1.32$ | $1.01 \to 1.46$ ($348\;\mathrm{K}$) | $1.28$ ($298\text{–}473\;\mathrm{K}$) | $0.62 \to 0.47$ | **Lorenz-robust**; 2-pair module $\eta = 6.0\%$ |
| Tan et al. (2024) [44] | $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 1\;\mathrm{mol}\%\;\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$ | Melt–SPS | $\perp$ press, **Tier 1** | $1.04 \to 1.14$ | $1.11 \to 1.35$ ($373\;\mathrm{K}$) | $1.21$ ($300\text{–}473\;\mathrm{K}$) | $0.73 \to 0.60$ | Single-leg $\eta = 5.4\%$ ($\Delta T = 164\;\mathrm{K}$) |
| Park et al. (2026) [171] | $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 + 0.01\;\mathrm{vol}\%\;\mathrm{SiO}_2$ | BM–SPS | $\parallel$ press, **Tier 1** | $0.78 \to 1.15$ | $0.90 \to 1.28$ ($363\;\mathrm{K}$) | — | $0.90 \to 0.49$ | **Lorenz-robust** ($-39\%$ even at $f = 0.70$; mesoporous) |
| Başar Boz et al. (2026) [100] | $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3 + 0.55\;\mathrm{wt}\%\;\mathrm{Si}$ | BM–SPS | $\parallel$ press, **Tier 1** | — | $1.37 \to 1.56$ ($323\;\mathrm{K}$) | $1.33$ ($323\text{–}473\;\mathrm{K}$) | $0.81 \to 0.78$$^{\text{e}}$ | Elsevier OA; $7.6\%$ $\eta$ is calculated (excl. device dataset) |
| **Scalable Texturing & Rapid Consolidation** | | | | | | | | |
| Zheng et al. (2017) [193] | TIFS–PAS $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ | TIFS–PAS | $\perp$ press, **Tier 2** | $0.90 \to 0.90$ | $0.98 \to 1.15$ ($373\;\mathrm{K}$) | $1.02$ ($298\text{–}523\;\mathrm{K}$) | $0.67$ | $20\;\mathrm{min}$ flash cycle; 71-pair TEG $5.2\%$ |
| Qiu et al. (2019) [194] | SLM 3D-printed annealed BST | SLM | $\parallel$ build, **Tier 4**$^{\text{f}}$ | $0.53 \to 1.04$ | $0.72 \to 1.10$ ($316\;\mathrm{K}$) | $0.66$ ($300\text{–}525\;\mathrm{K}$) | $0.44 \to 0.47$ | Chip-free $0.2\;\mathrm{mm}$ dicing; 127-pair TEG $4.0\%$ |
| Zhuang et al. (2024) [49] | A-HF + $\mathrm{SiC}$ + excess Te BST | A-HF | $\perp$ press, **Tier 2** | $1.20 \to$ — | $1.20 \to 1.50$ ($348\;\mathrm{K}$) | — | $0.65 \to 0.61$ | Flexural $\sim 140\;\mathrm{MPa}$; $\Delta T_{\max}=89.3\;\mathrm{K}$ ($348\;\mathrm{K}$) |
| Zhou et al. (2025) [54] | Super-gravity remelted BST | SG–RM | $\parallel$ SG field, **Tier 2**$^{\text{g}}$ | $0.83 \to 1.67$ | $0.87 \to 1.97$ ($375\;\mathrm{K}$) | $1.66$ ($300\text{–}500\;\mathrm{K}$) | $0.93 \to 0.19$ | 127-pair TEG $6.4\%$; ultra-low $\kappa_{\mathrm{lat}}$ needs repl. |

*Notes:* All paired rows are populated verbatim from our verified 80-study bulk database (exact SPB $\kappa_{\mathrm{res,RT}}$ where transport inputs are complete). $^{\text{a}}$Ref. [155] reports $zT_{\mathrm{avg}} = 1.24$ for $\mathrm{Cu}_{0.05}$ in the Abstract versus $1.183$ ($\mathrm{Cu}_{0.05}$) and $1.232$ ($\mathrm{Cu}_{0.03}$) in Fig. 7b. $^{\text{b}}$Ref. [36] does not specify transport measurement direction in the main text (Tier 3). $^{\text{c}}$Ref. [66] shows minor sign sensitivity at $300\;\mathrm{K}$ between digitized curve points ($+5.4\%$) and algebraic $S^2\sigma T/\kappa$ closure ($-4.3\%$); peak $zT$ ($1.40$) and 71-pair module ($5.0\%$) are unaffected. $^{\text{d}}$Ref. [174] reports $zT_{\mathrm{avg}} = 1.07$ ($303\text{–}523\;\mathrm{K}$); numerical curve integration gives $0.90$. $^{\text{e}}$Total thermal conductivity at $323\;\mathrm{K}$ (lowest reported temperature in Ref. [100]). $^{\text{f}}$Ref. [194] is classified as Tier 4 solely due to an unresolved $\parallel/\perp$ legend swap in Fig. 6g $\kappa_{\mathrm{tot}}$; mechanical dicing and 127-pair module metrics are independently verified. $^{\text{g}}$Ref. [54] references measurements to the centrifugal super-gravity field direction rather than a uniaxial pressing axis.

---

## 5. From Laboratory Synthesis to Scalable Manufacturing

### 5.1 Commercial Zone Melting versus Industrial Hot Extrusion and Hot Forging

Even when a modified BST composition clears strict axis-matched transport and Lorenz-robustness benchmarks on a $\varnothing 10\text{–}15\;\mathrm{mm}$ laboratory pellet, commercialization is blocked if the material shatters during wafer dicing or loses performance across centimeter-scale billets. Conventional zone melting (ZM) achieves strong $(00l)$ basal texture and excellent in-plane carrier mobility, enabling reliable near-room-temperature $zT \approx 1.0$ across multi-kilogram ingots [24, 55, 56]. However, millimeter-sized columnar grains and weak vdW cleavage planes restrict ZM flexural strength to $20\text{–}40\;\mathrm{MPa}$ and compressive strength to $17\text{–}37\;\mathrm{MPa}$ [25, 69, 194], causing severe edge chipping when legs are diced below $\approx 0.6\;\mathrm{mm}$ for high-heat-flux microcoolers (Fig. 5a, left).

Industrial hot extrusion (HE) and anisotropic hot forging (A-HF / hot deformation, HD) resolve this fragility by marrying fine-grained powder metallurgy with shear-assisted basal re-texturing [49–53, 195–197]. During hot deformation at $723\text{–}793\;\mathrm{K}$, basal slip and dynamic recrystallization rotate $(00l)$ planes perpendicular to the forging axis (Lotgering orientation factor $F \approx 0.4\text{–}0.7$), recovering $85\%\text{–}95\%$ of single-crystal mobility while interlocking sub-micrometer grains elevate flexural strength to $90\text{–}140\;\mathrm{MPa}$ and compressive strength above $200\;\mathrm{MPa}$ [49, 50, 53, 197]. Zhuang et al. [49] demonstrated that combining A-HF with trace $\mathrm{SiC}$ pinning and excess Te delivers $\sim 140\;\mathrm{MPa}$ flexural strength ($>3\times$ ZM) alongside $zT_{\max} = 1.50$, directly enabling sub-millimeter microcooler fabrication. Complementing these engineering advances, Z. Li et al. [198] recently uncovered intrinsic room-temperature plasticity mechanisms in $\mathrm{Bi}_2\mathrm{Te}_3$-family crystals via non-basal slip and vdW interlayer gliding, providing a fundamental crystallographic blueprint for toughening textured ingots without sacrificing mobility. Nonetheless, radial texture gradients in large-diameter hot-pressed or extruded billets ($\varnothing \ge 30\text{–}50\;\mathrm{mm}$) [73, 199] and donor-like carrier drift during multi-pass extrusion remain critical scale-up process-control variables [79, 197].

### 5.2 Powder Metallurgy (BM/MS–SPS), Flash Sintering, and Super-Gravity Consolidation

Laboratory BM–SPS and MS–SPS deliver the highest concentration of $zT > 1.4$ demonstrations ($>60\%$ of our 80-study bulk cohort) and consistently elevate compressive strength to $130\text{–}224\;\mathrm{MPa}$ (flexural strength $55\text{–}90\;\mathrm{MPa}$) [48, 69, 180, 200, 201]. Yet scaling conventional SPS to industrial module production faces three practical bottlenecks: (i) limited die diameter and slow ramp/cool throughput ($30\text{–}60\;\mathrm{min}$ per puck); (ii) radial temperature gradients in $\varnothing \ge 40\;\mathrm{mm}$ graphite dies that drive spatial $\sigma$ and $S$ non-uniformity [199]; and (iii) surface oxidation and Te loss during extended ball milling.

Several rapid non-equilibrium consolidation routes directly target these manufacturing bottlenecks:

- **Thermally induced fast solid-state synthesis / plasma-activated sintering (TIFS–PAS) and solid-state microwave/flash routes:** Zheng et al. [193] compressed synthesis and sintering of nanostructured $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ into a $\approx 20\;\mathrm{min}$ cycle, achieving $\sim 5\times$ ZM mechanical strength ($80\text{–}95\;\mathrm{MPa}$ flexural) and validating a 71-pair industrial module ($\eta = 5.2\%$ vs. $3.65\%$ ZM). Rapid solid-state reaction–SPS [202] and microwave processing [191] similarly slash thermal budgets while restraining grain coarsening.
- **Super-gravity remelting (SG-RM):** Zhou et al. [54] applied high centrifugal gravity fields during remelting to solidify dense, textured, defect-rich ingots rapidly, directly fabricating a 127-pair module (Fig. 5c). While mechanically and electrically impressive, equipment scalability and batch-to-batch uniformity across multiple ingots require independent industrial verification.
- **Dicing-free direct consolidation:** Thoravat et al. [96] recently demonstrated anion–cation co-doped $(\mathrm{BST})_{0.995}(\mathrm{NaCl})_{0.005}$ legs formed directly in a dicing-free mold geometry for a 31-pair $40 \times 40\;\mathrm{mm}^2$ module, eliminating kerf loss (which typically wastes $25\%\text{–}40\%$ of expensive Te-containing ingots during diamond-wire dicing).

### 5.3 Additive Manufacturing (DIW, SLM/LPBF) and Micro-Leg Dicing Resilience

Additive manufacturing opens near-net-shape fabrication of curved, conformal, and composition-segmented thermoelectrics with near-zero kerf waste [137, 139, 194, 203–206]. Two distinct routes have matured:

1. **Direct ink writing (DIW) with all-inorganic chalcogenidometallate binders:** Pioneered by F. Kim et al. [203] using $\mathrm{Sb}_2\mathrm{Te}_3$-based inorganic binders ($\mathrm{ChaM}$), DIW achieves $zT \approx 0.9\text{–}1.2$ in conformal geometries and enables multi-material composition segmentation along the thermal gradient [205], recently accelerated by machine-learning ink optimization [206] and low-cost scalable ink formulations [137, 139]. Residual microporosity ($5\%\text{–}12\%$), however, typically caps bulk electrical conductivity and flexural strength compared with dense forged alloys.
2. **Selective laser melting / laser powder-bed fusion (SLM/LPBF):** Qiu et al. [194] demonstrated that high-thermal-gradient laser melting produces strongly $(00l)$-textured, fine-grained BST with $91\;\mathrm{MPa}$ compressive strength ($>2.5\times$ ZM; $45\text{–}65\;\mathrm{MPa}$ flexural) that dices cleanly into **$0.2 \times 0.2\;\mathrm{mm}^2$ micro-legs without edge chipping** (Fig. 5a–b), feeding both a 127-pair macro-module ($4.0\%$ efficiency, matching commercial ZM) and a microcooler ($\Delta T_{\max} = 61.8\;\mathrm{K}$). Comparative PECS versus LPBF investigations by Pindel et al. [204] further underscore that post-printing annealing is essential to relieve thermal stresses and equilibrate point defects before full $zT$ recovery.

![Fig. 5](figures_v4_en/Fig5_Manufacturing_Mechanics_Composite_v4.pdf)

*Fig. 5. Scalable manufacturing, micro-leg dicing resilience, mechanical–thermoelectric trade-offs, and single-stage Peltier cooling performance. (a) Optical comparison of $0.2 \times 0.2\;\mathrm{mm}^2$ micro-leg dicing arrays showing severe edge chipping in commercial ZM ingots (left) versus intact, chip-free micro-legs in SLM 3D-printed BST (right; adapted from Qiu et al. [194]). (b) Photograph of macro-scale and micro-scale SLM-fabricated BST modules (adapted from Qiu et al. [194]). (c) Industrial-format 127-pair module fabricated from super-gravity remelted BST (adapted from Zhou et al. [54]). (d) Representative compressive strength, flexural/bending strength, and peak $zT_{\max}$ across five scalable fabrication routes [25, 48, 49, 180, 193, 194]. (e) Verified single-stage Peltier cooling drops ($\Delta T_{\max}$) plotted explicitly against hot-side temperature $T_{\mathrm{h}}$, separating near-room-temperature tests ($T_{\mathrm{h}} = 298\text{–}303\;\mathrm{K}$, navy circles; including S. I. Kim 2015 [36] at $T_{\mathrm{h}} = 300\;\mathrm{K}$) from elevated hot-side tests ($T_{\mathrm{h}} = 323\text{–}348\;\mathrm{K}$, terracotta diamonds; connected lines trace same-device curves for Zhuang 2024 [49] and Jin 2024 [19]).*

Because multi-batch variance and billet-scale spatial mapping remain sparsely reported across the primary literature, scalable manufacturing readiness is evaluated here as a **structured engineering benchmark matrix** (Fig. 5d and **Table 2**) across mechanical strength, texture, batch repeatability, and scale-up bottlenecks. Fewer than one-fifth of surveyed bulk papers report multi-batch repeatability or centimeter-scale property mapping, even though a $\pm 5\%$ spatial variation in leg resistance directly degrades multi-pair module power factor and induces local Joule hot spots.

### Table 2. Scalable Manufacturing Routes for p-type BST: Mechanical Strength, Texture, Repeatability, and Scale-Up Bottlenecks

| Processing Route | Representative $zT_{\max}$ (Typ. $zT_{\mathrm{avg}}$) | Compressive / Flexural Strength (MPa) | Texture Control & Micro-Leg Dicing | Batch Repeatability & Spatial Homogeneity | Primary Scale-Up Bottlenecks | Key Refs. |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Zone Melting (ZM)** | $0.95\text{–}1.10$ ($0.60\text{–}0.85$) | $17\text{–}37$ / $20\text{–}40$ | Very high $(00l)$ texture; severe chipping below $0.6\;\mathrm{mm}$ | High axial maturity; well-established industrial QC | Cleavage fragility, slow growth rate, $30\%\text{–}40\%$ dicing kerf loss | [24, 25, 55, 57] |
| **Hot Extrusion / Hot Forging (HE / A-HF)** | $1.25\text{–}1.50$ ($1.10\text{–}1.30$) | $180\text{–}224$ / $90\text{–}140$ | Tunable $(00l)$ re-texture ($F = 0.4\text{–}0.7$); strong micro-leg yield | Good billet density; radial texture & donor-like drift require die QC | Multi-step powder $\to$ press $\to$ forge cost; die wear & oxidation control | [49–51, 53, 197] |
| **BM / MS + SPS (HP)** | $1.30\text{–}1.56$ ($1.15\text{–}1.40$) | $130\text{–}224$ / $55\text{–}90$ | Low-to-moderate texture ($F < 0.3$); good dicing robustness | Rarely reported across $\ge 3$ batches; radial $\Delta T$ in $\varnothing > 40\;\mathrm{mm}$ dies | Batch throughput ($30\text{–}60\;\mathrm{min}$/puck), milling oxidation, Te loss | [19, 22, 48, 67, 180, 199] |
| **Flash / Rapid Routes (TIFS–PAS, SG-RM)** | $1.15\text{–}1.97^*$ ($1.02\text{–}1.66^*$) | $125\text{–}140$ / $80\text{–}95$ | Moderate-to-high texture; $\sim 5\times$ ZM toughness (TIFS) | Single-lab demonstrations; multi-lab replication pending | Specialized capital equipment; thermal/centrifugal field uniformity | [54, 191, 193, 202] |
| **Additive Manufacturing (DIW, SLM/LPBF)** | $0.90\text{–}1.20$ ($0.66\text{–}1.00$) | $80\text{–}110$ / $45\text{–}65$ | Near-net-shape; chip-free $0.2\times 0.2\;\mathrm{mm}^2$ SLM dicing | Sensitive to ink rheology (DIW) or scan energy/annealing (SLM) | Residual porosity (DIW), cracking/Te evaporation (SLM), lower $zT_{\mathrm{avg}}$ | [139, 194, 203–206] |

*Note:* Asterisk ($^*$) reflects the super-gravity remelting record [54] awaiting independent multi-laboratory verification.

---

## 6. From Materials to Devices, Interfaces, and Long-Term Service

### 6.1 Coupled p–n Material-to-Device Efficiency Translation

The ultimate engineering test of any p-type BST breakthrough is the fraction of its thermodynamic ceiling realized in a working module. Crucially, however, single-leg test rigs measure p-leg conversion alone, whereas **p–n unicouples and multi-pair modules measure the coupled output of both p-type and n-type legs**. Evaluating a p–n module solely against the p-leg figure of merit $zT_{\mathrm{avg,p}}$ defines only an *apparent p-leg utilization ratio* ($\mathcal{U}_{\mathrm{p}} = \eta_{\mathrm{meas}}/\eta_{\mathrm{theo}}(zT_{\mathrm{avg,p}})$), which mathematically decreases whenever p-BST is upgraded while the partner n-leg stays fixed. To isolate true **device-level efficiency retention** cleanly from n-leg mismatch, we compute the standardized constant-property coupled ceiling $\eta_{\mathrm{theo,couple}}$ using $ZT_{\mathrm{couple}} \equiv zT_{\mathrm{avg,p}}$ for single-leg devices ($n = 2$) and the coupled average $ZT_{\mathrm{couple}} = \frac{1}{2}(zT_{\mathrm{avg,p}} + zT_{\mathrm{avg,n}})$ (or explicit author-reported couple $ZT$) for all 20 p–n couples and modules [89, 90]:

$$\eta_{\mathrm{theo,couple}} = \frac{T_{\mathrm{h}} - T_{\mathrm{c}}}{T_{\mathrm{h}}} \cdot \frac{\sqrt{1 + ZT_{\mathrm{couple}}} - 1}{\sqrt{1 + ZT_{\mathrm{couple}}} + T_{\mathrm{c}}/T_{\mathrm{h}}}, \qquad \mathcal{R}_{\eta,\mathrm{couple}} = \frac{\eta_{\mathrm{meas}}}{\eta_{\mathrm{theo,couple}}} \times 100\%$$

Where a study explicitly prints $zT_{\mathrm{avg,n}}$ (e.g., Nozariasbmarz Type II $0.84$ [145], Vaskuri MXene couple $\sim 1.12$ [98]), that exact value is used; where a study pairs p-BST with an unquantified commercial n-type $\mathrm{Bi}_2(\mathrm{Te,Se})_3$ leg, we propagate the physical sensitivity interval $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ (midpoint $0.80$; and $[1.00, 1.20]$, midpoint $1.10$, for hybrid n-$\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ legs [19, 20]). Following Kim et al. [89] and Snyder & Snyder [90], constant-property $\eta_{\mathrm{theo,couple}}$ serves as an apples-to-apples engineering reference across all 22 strictly verbatim-verified single-stage demonstrations (17 studies [19, 20, 40, 44–48, 54, 66, 96–98, 145, 175, 193, 194]; complete dataset with sensitivity bounds and $\mathcal{U}_{\mathrm{p}}$ in SI Table S3).

Figure 6a–c yields two sharp, physically consistent findings once p–n coupling is properly accounted for:

- **Genuine multi-pair scaling penalty survives across all n-leg sensitivity bounds:**
  - *Single-leg prototypes ($0.5\;\mathrm{pair}$, $n = 2$, exact p-leg) [44, 47]:* $\mathcal{R}_{\eta,\mathrm{couple}} = 67.0\%\text{–}67.9\%$ (reflecting non-negligible probe-lead thermal/electrical losses in single-bar rigs).
  - *p–n Unicouples ($1\;\mathrm{pair}$, $n = 3$) [45, 145]:* Median **85.4%** (range $83.9\%\text{–}90.2\%$; across $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$: $83.0\%\text{–}88.1\%$; combined $\le 1$-pair median $83.9\%$).
  - *Compact multi-pair modules ($2\text{–}8\;\mathrm{pairs}$, $n = 7$) [19, 20, 40, 46, 48, 97, 98]:* Median **68.8%** (IQR $60.0\%\text{–}73.7\%$; sensitivity $67.0\%\text{–}70.7\%$).
  - *Full-scale industrial modules ($17\text{–}127\;\mathrm{pairs}$, $n = 10$) [54, 66, 96, 175, 193, 194]:* Median **57.1%** (IQR $53.4\%\text{–}66.6\%$; sensitivity **$55.1\%\text{–}59.3\%$**) — a **28.3 percentage-point drop** relative to p–n unicouples (**Mann–Whitney $p = 0.0070$ identically across all three $zT_{\mathrm{avg,n}} = 0.70, 0.80, 0.90$ bounds**; all multi-pair $n = 17$ median **65.2%**, $p = 0.0070$ vs. unicouples and $p = 0.0310$ vs. all $\le 1$-pair prototypes).
- **Upgrading p-type BST genuinely improves coupled module efficiency retention:** Re-evaluating the four same-paper ZM $\to$ modified commercial module upgrades (71- and 127-pair architectures, arrows in Fig. 6b: Zheng 2017 [193], Deng 2018 [66], Qiu 2019 [194], Zhou 2025 [54]) under the proper coupled denominator shows that **3/4 upgrades actually *increase* true coupled retention by $+5.0\text{–}8.6\;\mathrm{pp}$** ($49.1\% \to 57.7\%$, $47.6\% \to 52.7\%$, and $65.2\% \to 70.3\%$; only SLM Ref. [194] edges down by $-2.1\;\mathrm{pp}$ from $69.2\% \to 67.0\%$), robustly across the entire $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ band. By contrast, their *apparent p-leg utilization* $\mathcal{U}_{\mathrm{p}}$ appears to decline only because fixed commercial n-type $\mathrm{Bi}_2(\mathrm{Te,Se})_3$ legs cap $ZT_{\mathrm{couple}}$. Thus, **two distinct levers govern module-level efficiency translation**: (i) multi-pair parasitic losses (contact resistance across $142\text{–}254$ junctions, substrate thermal drops $\Delta T_{\mathrm{leg}} < \Delta T_{\mathrm{ext}}$, and inter-leg radiative shunting) account for the $\approx 28\;\mathrm{pp}$ unicouple-to-full-scale retention drop; and (ii) un-upgraded n-type legs suppress the absolute coupled ceiling $ZT_{\mathrm{couple}}$. Above $523\;\mathrm{K}$, compatibility-matched segmented architectures (BST/GeTe or BST/half-Heusler) push unicouple efficiencies to $10\%\text{–}12\%$ [122, 207, 208].

![Fig. 6](figures_v4_en/Fig6_Device_Translation_and_Reliability_v4.pdf)

*Fig. 6. Coupled p–n efficiency retention across 22 single-stage BST power-generation demonstrations and protocol-separated service reliability benchmarks. (a) Measured single-stage conversion efficiency ($\eta_{\mathrm{meas}}$) versus operating temperature difference ($\Delta T$), grouped strictly into single-leg ($n = 2$), p–n unicouple ($n = 3$), compact ($2\text{–}8$ pairs, $n = 7$), and full-scale ($17\text{–}127$ pairs, $n = 10$) architectures overlaid with constant-property $ZT_{\mathrm{couple}}$ contours ($T_{\mathrm{c}} = 300\;\mathrm{K}$). (b) $\eta_{\mathrm{meas}}$ versus coupled theoretical ceiling $\eta_{\mathrm{theo,couple}}$ (horizontal error bars span $zT_{\mathrm{avg,n}} \in [0.70, 0.90]$ for unstated commercial n-BTS legs and $[1.00, 1.20]$ for hybrid n-$\mathrm{Mg}_3$ legs); arrows trace four same-paper ZM $\to$ modified commercial upgrades [54, 66, 193, 194], showing $+5.0\text{–}8.6\;\mathrm{pp}$ coupled retention gains in 3/4 cases. (c) Box-and-strip comparison of $\mathcal{R}_{\eta,\mathrm{couple}}$ with vertical sensitivity bars confirming a robust scaling penalty from p–n unicouples (median $85.4\%$) to full-scale modules (median $57.1\%$, Mann–Whitney $p = 0.0070$ across all n-leg bounds). (d) Performance retention versus test duration explicitly distinguishing isothermal aging, cyclic electrical testing, and thermal cycling/shock [21, 57, 112, 209, 210] ($\mathrm{Ni}_2\mathrm{P}$ [211] validated on n-type $\mathrm{Bi}_2\mathrm{Te}_3$).*

### 6.2 Single-Stage Peltier Microcooling

In thermoelectric refrigeration, maximum no-load temperature drop scales theoretically as $\Delta T_{\max} = \frac{1}{2} Z T_{\mathrm{c}}^2$, making $\Delta T_{\max}$ strongly sensitive to the hot-side heat-sink temperature $T_{\mathrm{h}}$: raising $T_{\mathrm{h}}$ from $300\;\mathrm{K}$ to $348\;\mathrm{K}$ increases $\Delta T_{\max}$ by $\approx 15\text{–}20\;\mathrm{K}$ for the exact same module [3, 49]. Comparing cooling reports without matching $T_{\mathrm{h}}$ therefore creates severe distortion. Figure 5e stratifies 11 verified single-stage BST cooling benchmarks strictly by $T_{\mathrm{h}}$:

- **Near-room-temperature heat sink ($T_{\mathrm{h}} = 298\text{–}303\;\mathrm{K}$):** Commercial ZM modules achieve $\Delta T_{\max} \approx 63\text{–}66\;\mathrm{K}$ (e.g., $63.1\;\mathrm{K}$ in Ref. [194]). Additive-manufactured SLM modules reach $61.8\;\mathrm{K}$ (micro-SLM) and $64.8\;\mathrm{K}$ (macro-SLM) [194]; advanced nanocomposite/textured 7-pair modules reach $64\text{–}70.1\;\mathrm{K}$ [19, 46, 49, 113]; and S. I. Kim et al. [36] reported $81\;\mathrm{K}$ at $T_{\mathrm{h}} = 300\;\mathrm{K}$ (Tier 3 bulk record awaiting independent multi-pair replication at $300\;\mathrm{K}$).
- **Elevated heat sink ($T_{\mathrm{h}} = 323\text{–}348\;\mathrm{K}$):** On the same A-HF microcooler device, Zhuang et al. [49] recorded $\Delta T_{\max}$ rising smoothly from $69.6\;\mathrm{K}$ ($T_{\mathrm{h}} = 298\;\mathrm{K}$) to $79.3\;\mathrm{K}$ ($323\;\mathrm{K}$) and **$89.3\;\mathrm{K}$ ($348\;\mathrm{K}$)**—exceeding the high-temperature cooling performance of commercial ZM coolers while maintaining $140\;\mathrm{MPa}$ flexural toughness. Similarly, Jin et al. [19] reported $\Delta T_{\max}$ increasing from $64\;\mathrm{K}$ ($298\;\mathrm{K}$) to $81\;\mathrm{K}$ ($347\;\mathrm{K}$) in a 7-pair module. For sub-ambient cryogenic cooling ($T_{\mathrm{h}} < 250\;\mathrm{K}$), Wang et al. [146] and Zhong et al. [144] showed that reducing Bi/Sb carrier density shifts the peak cooling figure of merit below $220\;\mathrm{K}$.

### 6.3 Diffusion Barriers, Contact Resistivity, and Thermal Cycling Reliability

Because long-term aging protocols vary widely and remain under-reported across the BST literature, interfacial durability is evaluated here as a **structured protocol-separated benchmark** (Fig. 6d and **Table 3**). Long-term service reliability at $450\text{–}550\;\mathrm{K}$ is governed less by bulk BST degradation than by **thermo-chemo-mechanical failure at the semiconductor/electrode interface** [212–216]. In commercial modules, electroplated Ni barriers inhibit Cu/Sn solder diffusion during near-room-temperature cooling, but under sustained power-generation heat ($523\;\mathrm{K}$), rapid Ni–Te interdiffusion grows brittle $\mathrm{NiTe}_2$/$\mathrm{Ni}_3\mathrm{Te}_2$ reaction layers and Kirkendall voids, escalating interfacial contact resistivity $\rho_c$ above $20\text{–}50\;\mu\Omega\cdot\mathrm{cm}^2$. Cao et al. [57] quantified this degradation directly on industrial excess-Te ZM modules under **isothermal aging ($1{,}000\;\mathrm{h}$ @ $523\;\mathrm{K}$)**, observing an **$8\%\text{–}12\%$ drop in $zT$ and $\sim 11\%$ rise in internal resistance $R_{\mathrm{in}}$** (Fig. 6d).

Over the past three years, rational metallurgical screening has transformed interface engineering across three distinct verification protocols:

- **Isothermal aging & rapid thermal shock ($\mathrm{Ti}/\mathrm{TiTe}_2$ and $\mathrm{Ni}_2\mathrm{SbTe}_2$):** Sun et al. [112] designed a loose-sintered $\mathrm{Ti}/\mathrm{TiTe}_2$ ohmic barrier on p-type BST achieving ultra-low $\rho_c < 2\;\mu\Omega\cdot\mathrm{cm}^2$, remaining below $5\;\mu\Omega\cdot\mathrm{cm}^2$ after $45\;\mathrm{days}$ ($1{,}080\;\mathrm{h}$) of isothermal aging at $523\;\mathrm{K}$, and sustaining a 7-pair module at $\eta = 6.2\%$ with negligible drift across $360\;\mathrm{h}$ and $30$ rapid thermal shocks. Miao et al. [210] applied coupled thermo-electric-mechanical screening to select **$\mathrm{Ni}_2\mathrm{SbTe}_2$ directly on p-type BST** (paired with $\mathrm{NiTe}_2$ on n-type legs), achieving $\eta = 7.1\%$ ($523/296\;\mathrm{K}$) and stable $200\;\mathrm{h}$ isothermal operation. Multi-layer $\mathrm{Co\text{–}P/Ni\text{–}P}$ [217], $\mathrm{Fe\text{–}Ni\text{–}Cr}$ stainless-alloy barriers [218], Ag-diffusion-modulated contacts [219], and self-optimized air-robust junctions [115] further broaden process compatibility. Notably, while Chen et al. [211] recently demonstrated an ultra-stable $\mathrm{Ni}_2\mathrm{P}$ phosphide barrier with minimal reaction growth, that validation was performed specifically on **n-type $\mathrm{Bi}_2\mathrm{Te}_3$**; direct transferability and $\rho_c$ stability on Sb-rich p-type BST remain to be experimentally established.
- **Cyclic electrical measurement ($\mathrm{Ti}/\mathrm{Ni}$):** M. Liu et al. [209] systematically screened metal barriers for $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$, identifying $\mathrm{Ti}/\mathrm{Ni}$ as an optimal low-$\rho_c$ stack delivering $6.2\%$ single-leg efficiency ($506/298\;\mathrm{K}$) with stable output across $1{,}860$ cyclic measurements over $10\;\mathrm{days}$ (distinct from severe thermal-shock protocols).
- **Continuous thermal cycling via CTE matching (NTE-buffered interfaces):** Even a chemically inert barrier delaminates under thermal cycling if the coefficient of thermal expansion (CTE) mismatches across legs and electrodes. Yang et al. [21] recently incorporated negative-thermal-expansion (NTE) particles to match the CTE of a 2-pair $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2/\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ module, cutting interfacial thermal stress by **71%** and sustaining a record **$8.4\%$ efficiency ($\Delta T = 350\;\mathrm{K}$)** with virtually zero degradation across **$1{,}000\;\mathrm{h}$ ($42\;\mathrm{days}$) of continuous thermal cycling** (Fig. 6d).

### Table 3. Representative Single-Stage Coupled Device Translation and Protocol-Separated Interface Reliability Benchmarks

| Study (Year) | Architecture & Leg Pairing (p / n) | Barrier / Interface | $zT_{\mathrm{avg,p/n}}$ ($ZT_{\mathrm{couple}}$) | $T_{\mathrm{c}} / T_{\mathrm{h}}$ (K) | $\eta_{\mathrm{meas}}$ (%) | $\mathcal{R}_{\eta,\mathrm{couple}}$ (%) | $\rho_c$ ($\mu\Omega\cdot\mathrm{cm}^2$) | Device Provenance & Aging Verification |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Tan et al. (2024) [44] | Single-leg ($\mathrm{BST}+\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$) | Ni / Cu | $1.21$ (p-only) | $300 / 464$ | $5.4$ | $67.0$ | — | Same bar verified post-ZEM-3 |
| Chen et al. (2026) [47] | Single-leg ($\mathrm{BST}+0.5\;\mathrm{wt}\%\;\mathrm{SnSe}$) | Cu / Ni | $1.25$ (p-only) | $300 / 500$ | $6.5$ | $67.9$ | — | FEM $6.78\%$ vs. measured $6.47\%$ ($\Delta T=200\;\mathrm{K}$) |
| Nozariasbmarz (2020) [145] | 1-pair unicouple (Type II BST / BTS) | Ni | $1.08 / 0.84$ ($0.96$) | $298 / 528$ | $8.0$ | $90.2$ | — | Verbatim n-leg $0.84$; $2.1\;\mathrm{W\,cm}^{-2}$ |
| Xin et al. (2026) [45] | 1-pair unicouple ($\mathrm{BST}+\mathrm{PbTiO}_3$ / BTS) | Ni / Cu | $1.43 / 0.80^{\dagger}$ ($1.11$) | $300 / 480$ | $7.0$ | $85.4$ ($83\text{–}88$) | — | $13.5\;\mathrm{mm}$ legs; $P_{\max} = 13.1\;\mathrm{mW}$ |
| Jin et al. (2024) [19] | 2-pair hybrid ($\mathrm{BST}+\mathrm{CsPbI}_3$ / $\mathrm{Mg}_3(\mathrm{Sb,Bi})_2$) | Ni / Fe | $1.40 / 1.10^{\dagger}$ ($1.25$) | $298 / 523$ | $7.3$ | $70.2$ ($69\text{–}72$) | — | Hybrid n-$\mathrm{Mg}_3$ band $[1.0, 1.2]$; cooling $64\text{–}81\;\mathrm{K}$ |
| Li et al. (2026) [46] | 7-pair module ($\mathrm{BST\text{-}Se}+\mathrm{ZnSb}$ / BTS) | Ni | $1.47 / 0.80^{\dagger}$ ($1.14$) | $300 / 508$ | $7.1$ | $77.1$ ($75\text{–}79$) | — | Multifunctional TEG + $70\;\mathrm{K}$ cooling |
| Zheng et al. (2017) [193] | 71-pair module (TIFS BST / TIFS BTS) | Ni | $1.02 / 0.80^{\dagger}$ ($0.91$) | $300 / 550$ | $5.2$ | $57.7$ ($56\text{–}60$) | — | vs. ZM ctrl $3.65\%$ ($\mathcal{R}_{\eta,\mathrm{couple}}=49.1\%$, $+8.6\;\mathrm{pp}$) |
| Deng et al. (2018) [66] | 71-pair module ($\mathrm{MS\text{-}BST}+\mathrm{ZnTe}$ / ZM BTS) | Ni | $1.20 / 0.80^{\dagger}$ ($1.00$) | $306 / 556$ | $5.0$ | $52.7$ ($51\text{–}55$) | — | vs. ZM ctrl $3.6\%$ ($\mathcal{R}_{\eta,\mathrm{couple}}=47.6\%$, $+5.1\;\mathrm{pp}$) |
| Qiu et al. (2019) [194] | 127-pair module (SLM BST / ZM BTS) | Ni | $0.66 / 0.80^{\dagger}$ ($0.73$) | $300 / 475$ | $4.0$ | $67.0$ ($64\text{–}71$) | — | vs. ZM ctrl $4.0\%$ ($\mathcal{R}_{\eta,\mathrm{couple}}=69.2\%$, $-2.1\;\mathrm{pp}$) |
| Zhou et al. (2025) [54] | 127-pair module (SG-RM BST / ZM n-BT) | Ni | $1.66 / 0.80^{\dagger}$ ($1.23$) | $289 / 473$ | $6.4$ | $70.3$ ($68\text{–}72$) | — | vs. ZM ctrl $4.2\%$ ($\mathcal{R}_{\eta,\mathrm{couple}}=65.2\%$, $+5.0\;\mathrm{pp}$) |
| Sun et al. (2023) [112] | 7-pair module (p-BST / n-BTS) | Loose $\mathrm{Ti}/\mathrm{TiTe}_2$ | — | $300 / 523$ | $6.2$ | — | $<2$ | Isothermal $45\;\mathrm{d}$ @ $523\;\mathrm{K}$ ($\rho_c < 5$); $360\;\mathrm{h}+30$ shocks |
| M. Liu et al. (2024) [209] | Single-leg ($\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$) | Ti / Ni | — | $298 / 506$ | $6.2$ | — | $<10$ | Cyclic electrical test: $1{,}860$ runs / $10\;\mathrm{d}$ |
| Miao et al. (2025) [210] | Multi-pair (p-BST / n-BTS) | $\mathrm{Ni}_2\mathrm{SbTe}_2$ (p) / $\mathrm{NiTe}_2$ (n) | — | $296 / 523$ | $7.1$ | — | $<5$ | Isothermal service: stable $200\;\mathrm{h}$ @ $523\;\mathrm{K}$ |
| Yang et al. (2026) [21] | 2-pair NTE-matched ($\mathrm{BST}$ / $\mathrm{Mg}_3(\mathrm{Sb,Bi})_2$) | CTE-matched NTE | — | $300 / 650$ | $8.4$ | — | $<10$ | Thermal cycling: $71\%$ stress drop; $1{,}000\;\mathrm{h}$ zero drift |
| Cao et al. (2025) [57] | Commercial ZM ($3\;\mathrm{wt}\%$ excess Te) | Electroplated Ni | — | $300 / 523$ | — | — | Rises | Isothermal $1{,}000\;\mathrm{h}$ @ $523\;\mathrm{K}$: $-8\%\text{–}12\%$ $zT$, $+11\%$ $R_{\mathrm{in}}$ |
| Chen et al. (2026) [211] | Interface study (**n-type $\mathrm{Bi}_2\mathrm{Te}_3$**) | $\mathrm{Ni}_2\mathrm{P}$ | — | $523\;\mathrm{K}$ aging | — | — | $<5$ | Ultra-low IMC growth; **p-BST transfer pending** |

*Note:* All power-generation device rows are populated verbatim from our 22-pair single-stage device database; $^{\dagger}$denotes unstated commercial/BTS n-leg sensitivity midpoint $zT_{\mathrm{avg,n}} = 0.80$ ($[0.70, 0.90]$) or hybrid n-$\mathrm{Mg}_3$ midpoint $1.10$ ($[1.00, 1.20]$), with parentheses in $\mathcal{R}_{\eta,\mathrm{couple}}$ giving the full sensitivity range.

### 6.4 System-Level Pairing with n-type Legs, Tellurium Supply, and Sustainability

Two system-level constraints govern the ultimate commercial impact of p-type BST beyond individual leg optimization. First, **n-type leg pairing** is a binding ceiling on absolute module efficiency. Conventional textured n-type $\mathrm{Bi}_2(\mathrm{Te,Se})_3$ suffers stronger crystallographic anisotropy and severe donor-like degradation during powder processing, capping most commercial n-legs near $zT_{\mathrm{avg}} \approx 0.7\text{–}0.9$ [61, 95, 125–129] (although recent liquid-phase hot deformation [127], donor-like suppression [129], and textured micro-cooler designs [128] are narrowing this gap). Pairing p-type BST with high-$zT$ n-type $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ ($zT_{\mathrm{avg}} \approx 1.1\text{–}1.3$) unlocks $7.0\%\text{–}8.4\%$ module efficiencies [12, 14–16, 19–21], provided air-stable encapsulation and CTE-matched electrodes bridge the mechanical mismatch between the two families.

Second, **tellurium scarcity, cost-per-watt (\$/W), and end-of-life circularity** constrain deployment scale [130–134]. Tellurium is recovered almost exclusively as a byproduct of electrolytic copper refining, with crustal abundance comparable to platinum ($\approx 1\;\mathrm{ppb}$) and acute price elasticity under competition from CdTe photovoltaics [132–134]. Techno-economic analyses by Yee et al. [131] and LeBlanc et al. [130] demonstrate that for waste-heat power generation, heat-exchanger and substrate costs frequently rival semiconductor material costs, making **miniaturized leg heights ($0.3\text{–}1.0\;\mathrm{mm}$) with ultra-low $\rho_c$ ($<5\;\mu\Omega\cdot\mathrm{cm}^2$)** and **kerf-free fabrication (dicing-free sintering [96] or additive manufacturing [194, 206])** far more effective at reducing \$/W and Te mass intensity than chasing marginal $zT_{\max}$ gains above $1.5$. Simultaneously, developing closed-loop Te/Bi recovery from spent modules and advancing Te-free alternatives (e.g., $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ / $\mathrm{MgAgSb}$ [17, 18]) provide strategic resilience for gigawatt-scale thermal harvesting.

---

## 7. Reporting Standards and Dual-Track Outlook

### 7.1 Constructive Characterization and Reporting Standards

International round-robin studies have established that combined measurement uncertainties in $zT$ routinely reach $\pm 10\%\text{–}15\%$ across well-equipped laboratories even on homogeneous isotropic standards [71, 72, 186]. In strongly anisotropic, multi-phase BST polycrystals, unreported measurement axes, unverified specific heat $C_p(T)$, and unexamined Lorenz assumptions can easily introduce systematic biases comparable to—or larger than—the claimed material gain. Rather than erecting burdensome barriers to publication, adopting the five lightweight, **constructive reporting standards summarized in Table 4** will rapidly accelerate cross-laboratory reproducibility and industrial adoption from laboratory pellets to service-ready modules.

### Table 4. Constructive Characterization and Reporting Checklist for p-type BST Authors and Referees

| Reporting Dimension | Minimum Reporting Requirement | Quantitative Target / Diagnostic Check | Primary Confounding Pitfall Mitigated |
| :--- | :--- | :--- | :--- |
| **Axis & Endpoint Reporting** | State exact axis ($\parallel$ or $\perp$ pressing/growth/field) for $S, \sigma, \kappa_{\mathrm{tot}}$ on matched cuts; report Lotgering $F$ | Report matched $zT_{\mathrm{RT}}$ ($300 \pm 5\;\mathrm{K}$), window $zT_{\mathrm{avg}}$, and algebraic $S^2\sigma T/\kappa$ closure within $\pm 5\%$ | Cross-axis $zT$ inflation ($25\%\text{–}60\%$) and peak-shift bias ($+10.1\%$ gap) |
| **Thermal Decomposition** | Report raw $\kappa_{\mathrm{tot}}(T)$, measured $\rho$, and explicit $C_p(T)$ method (DSC vs. Dulong–Petit) | Label $\kappa_{\mathrm{tot}} - L\sigma T$ as $\kappa_{\mathrm{res}}$; verify $\Delta\kappa_{\mathrm{res}}$ at both $L_{\mathrm{SPB}}$ and $f = 0.75$ when $\kappa_{\mathrm{e}}/\kappa_{\mathrm{tot}} > 0.35$ | Over-attributed $\kappa_{\mathrm{lat}}$ drops from inelastic Lorenz suppression ($f \approx 0.70\text{–}0.80$) |
| **Mechanical & Batch Readiness** | State billet dimensions ($\varnothing \ge 20\;\mathrm{mm}$), $\ge 2\text{–}3$ batch spread, spatial $S$/$\sigma$ uniformity, and strength | Flexural $\ge 100\;\mathrm{MPa}$ or compressive $\ge 150\;\mathrm{MPa}$; chip-free micro-dicing ($\le 0.4\;\mathrm{mm}$) for cooling | Unscalable lab pellets, wafer chipping, and multi-leg resistance scatter |
| **Device Translation Metrics** | Separate single-leg, unicouple, and $N$-pair modules; print both $zT_{\mathrm{avg,p}}$ and $zT_{\mathrm{avg,n}}$, leg geometry, and exact $(T_{\mathrm{c}}, T_{\mathrm{h}})$ | Report $\eta_{\mathrm{meas}}$ alongside coupled $\eta_{\mathrm{theo,couple}}$ and $\mathcal{R}_{\eta,\mathrm{couple}}$ (target $\ge 70\%$ full-scale); specify $T_{\mathrm{h}}$ for $\Delta T_{\max}$ | Conflating p-leg utilization with coupled retention ($85.4\%$ unicouple vs. $57.1\%$ full-scale) |
| **Interface & Aging Protocols** | Specify p- vs. n-side barrier chemistry; measure $\rho_c$ before and after aging; separate isothermal aging, cyclic testing, and thermal shock | Initial & aged $\rho_c < 10\;\mu\Omega\cdot\mathrm{cm}^2$; $\Delta R_{\mathrm{in}}$ and $\Delta\eta$ drift $< 5\%$ after $\ge 200\text{–}1{,}000\;\mathrm{h}$ @ $T_{\mathrm{h}}$ | Ni–Te interdiffusion degradation ($-8\%\text{–}12\%$ $zT$ @ $1{,}000\;\mathrm{h}$) and CTE delamination |

### 7.2 Dual-Track Engineering Roadmap

A core conclusion of our lab-to-device translation analysis is that **no single p-type BST composition or microstructure is optimal for both refrigeration and power generation**. Figure 7a maps this fundamental thermodynamic split quantitatively on the operating-temperature versus room-temperature Seebeck ($T\text{–}S_{\mathrm{RT}}$) plane (with approximate hole density $p_{\mathrm{H}}$ on the right axis) using exclusively **strict Tier 1 and Tier 2 benchmarks** (deliberately excluding Tier 3 axis-unreported records from recommended targets): lightly doped compositions optimized for near-room-temperature cooling ($S_{\mathrm{RT}} = 215\text{–}250\;\mu\mathrm{V\,K}^{-1}$, $p_{\mathrm{H}} \approx 1.2\text{–}2.2 \times 10^{19}\;\mathrm{cm}^{-3}$; e.g., Tier 1 C. Li 2020 [67], Tier 1 W. Zhao 2024 [40], and Tier 2 A-HF microcooler Zhuang 2024 [49]) peak below $350\;\mathrm{K}$ and suffer bipolar roll-off above $373\;\mathrm{K}$, whereas heavily acceptor-doped power-generation alloys ($S_{\mathrm{RT}} = 160\text{–}205\;\mu\mathrm{V\,K}^{-1}$, $p_{\mathrm{H}} \approx 2.5\text{–}4.8 \times 10^{19}\;\mathrm{cm}^{-3}$; e.g., Tier 1 Shin 2018 [163], Lee 2022 [155], H. Qin 2022 [174]) sustain high $zT$ out to $450\text{–}523\;\mathrm{K}$ at the cost of reduced room-temperature performance. Figure 7b synthesizes the **lab-to-device retention scorecard** across all five translation stages—strictly separating isothermal aging from thermal cycling/shock in full compliance with Table 4. Future research and industrial deployment should therefore split explicitly into a **Dual-Track Roadmap**:

![Fig. 7](figures_v4_en/Fig7_Dual_Track_Roadmap_v4.pdf)

*Fig. 7. Quantitative Dual-Track Operating Window Map (strict Tier 1–2 benchmarks only) and Lab-to-Device Gain-Retention Scorecard for p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$. (a) Operating and peak-efficiency temperature ($T$, $220\text{–}545\;\mathrm{K}$) versus room-temperature Seebeck coefficient ($S_{\mathrm{RT}}$, left axis) and approximate hole concentration ($p_{\mathrm{H}}$, right axis), delineating the mutually exclusive design envelopes of **Track A (Near-RT Peltier Cooling, $250\text{–}320\;\mathrm{K}$)** and **Track B (Mid-to-Low-T Power Generation, $300\text{–}523\;\mathrm{K}$)** across 41 verified ambient bulk studies (gray dots) and six strict Tier 1 benchmarks [19, 40, 67, 155, 163, 174]. (b) Unified lab-to-device retention scorecard contrasting quantitative attenuations in RT endpoint fidelity ($+23.1\%$ peak $\to$ $+11.8\%$ matched RT), Lorenz robustness ($4/10$ robust vs. $10/10$ SPB-claimed), and coupled module efficiency ($85.4\%$ p–n unicouple $\to$ $57.1\%$ full-scale) against engineering gains in flexural toughness ($35 \to 140\;\mathrm{MPa}$) and protocol-separated interfacial stability (isothermal aging: $88\%\text{–}92\%$ Ni vs. $>98\%$ $\mathrm{Ti}/\mathrm{TiTe}_2$; thermal cycling/shock: $>98\%$ NTE & $\mathrm{Ti}/\mathrm{TiTe}_2$).*

- **Track A — Near-Room-Temperature Peltier Cooling ($250\text{–}320\;\mathrm{K}$; Governed Primarily by Axis-Matched RT Fidelity, Micro-Leg Mechanics, and Low-$\rho_c$ Contacts):** Target compositions near $x = 0.45\text{–}0.52$ ($S_{\mathrm{RT}} \approx 215\text{–}250\;\mu\mathrm{V\,K}^{-1}$, $p_{\mathrm{H}} \approx 1.2\text{–}2.2 \times 10^{19}\;\mathrm{cm}^{-3}$) delivering **axis-matched Tier 1/2 $zT_{\mathrm{RT}} \ge 1.35\text{–}1.50$** (verified strictly at $295\text{–}305\;\mathrm{K}$, building on benchmarks such as C. Li 2020 [67], W. Zhao 2024 [40], Zhuang 2024 [49], and Jin 2024 [19]). Because micro-coolers require dense arrays of sub-$0.4\;\mathrm{mm}$ legs operating at high heat flux ($>50\;\mathrm{W\,cm}^{-2}$), the decisive engineering levers are **A-HF/hot-extrusion toughening ($\sigma_{\mathrm{flex}} \ge 100\text{–}140\;\mathrm{MPa}$)** or **chip-free SLM/dicing-free processing**, paired with ultra-low contact resistance ($\rho_c < 2\;\mu\Omega\cdot\mathrm{cm}^2$) and high-texture n-type $\mathrm{Bi}_2(\mathrm{Te,Se})_3$ or $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ legs to push commercial single-stage $\Delta T_{\max}$ beyond $72\text{–}78\;\mathrm{K}$ at $T_{\mathrm{h}} = 300\;\mathrm{K}$.
- **Track B — Mid-to-Low-Temperature Power Generation ($300\text{–}523\;\mathrm{K}$; Governed Across the Full Lab-to-Device Pathway):** Target Sb-rich, deep-level/aliovalently doped compositions near $x = 0.35\text{–}0.45$ ($S_{\mathrm{RT}} \approx 160\text{–}205\;\mu\mathrm{V\,K}^{-1}$, $p_{\mathrm{H}} \approx 2.5\text{–}4.8 \times 10^{19}\;\mathrm{cm}^{-3}$) with Lorenz-robust semi-coherent nanoinclusions or coherent nanotwins delivering **$zT_{\mathrm{avg}} \ge 1.35\text{–}1.50$ across $300\text{–}500\;\mathrm{K}$**. Closing the full-scale coupled retention gap from $57.1\%$ toward **$\mathcal{R}_{\eta,\mathrm{couple}} \ge 70\%\text{–}75\%$** in $>30$-pair modules requires co-engineering three non-material levers alongside BST: (i) raising partner n-leg $zT_{\mathrm{avg}}$ above $1.1$ (via advanced $\mathrm{Bi}_2(\mathrm{Te,Se})_3$ or CTE-matched $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$); (ii) replacing electroplated Ni with $\mathrm{Ti}/\mathrm{TiTe}_2$, $\mathrm{Ni}_2\mathrm{SbTe}_2$, or NTE-buffered barriers validated separately under $\ge 1{,}000\;\mathrm{h}$ isothermal aging and $\ge 100$ thermal shocks; and (iii) minimizing Te mass intensity per watt through short-leg, kerf-free manufacturing and closed-loop recycling.

By aligning materials discovery directly with gain retention from laboratory characterization through module service, the p-type BST community can transition from chasing isolated single-temperature $zT_{\max}$ milestones to systematically converting its rich scientific breakthroughs into durable, high-efficiency commercial thermoelectric modules.

## Data and Code Availability

All curated quantitative databases (the 53-study full-curve digitized bulk core, the expanded 80-study verified bulk registry, the 22-pair coupled single-stage power-generation device database, the 11-point Peltier cooling dataset, the complete D1–D8 Lorenz sensitivity matrix, and the 219-entry Crossref-verified reference corpus) together with the Python analysis and figure-generation scripts are archived in the accompanying Supplementary Information and project repository and will be made openly available upon publication.

## Conflict of Interest

The authors declare no conflict of interest.

## References

[1] Snyder G J, Toberer E S. Complex thermoelectric materials. *Nature Materials*, 2008, **7**: 105–114. https://doi.org/10.1038/nmat2090

[2] Pei J, Cai B, Zhuang H-L, et al. $\mathrm{Bi}_2\mathrm{Te}_3$-based applied thermoelectric materials: research advances and new challenges. *National Science Review*, 2020, **7**: 1856–1858. https://doi.org/10.1093/nsr/nwaa259

[3] Mao J, Chen G, Ren Z. Thermoelectric cooling materials. *Nature Materials*, 2021, **20**: 454–461. https://doi.org/10.1038/s41563-020-00852-w

[4] Shi X-L, Zou J, Chen Z-G. Advanced thermoelectric design: from materials and structures to devices. *Chemical Reviews*, 2020, **120**: 7399–7515. https://doi.org/10.1021/acs.chemrev.0c00026

[5] Tan G, Zhao L-D, Kanatzidis M G. Rationally designing high-performance bulk thermoelectric materials. *Chemical Reviews*, 2016, **116**: 12123–12149. https://doi.org/10.1021/acs.chemrev.6b00255

[6] Goldsmid H J, Douglas R W. The use of semiconductors in thermoelectric refrigeration. *British Journal of Applied Physics*, 1954, **5**: 458-458. https://doi.org/10.1088/0508-3443/5/12/513

[7] Hicks L D, Dresselhaus M S. Effect of quantum-well structures on the thermoelectric figure of merit. *Physical Review B*, 1993, **47**: 12727-12731. https://doi.org/10.1103/physrevb.47.12727

[8] DiSalvo F J. Thermoelectric Cooling and Power Generation. *Science*, 1999, **285**: 703-706. https://doi.org/10.1126/science.285.5428.703

[9] Bell L E. Cooling, Heating, Generating Power, and Recovering Waste Heat with Thermoelectric Systems. *Science*, 2008, **321**: 1457-1461. https://doi.org/10.1126/science.1158899

[10] Goldsmid H. Bismuth Telluride and Its Alloys as Materials for Thermoelectric Generation. *Materials*, 2014, **7**: 2577-2592. https://doi.org/10.3390/ma7042577

[11] Witting I T, Chasapis T C, Ricci F, et al. The Thermoelectric Properties of Bismuth Telluride. *Advanced Electronic Materials*, 2019, **5**: 1800904. https://doi.org/10.1002/aelm.201800904

[12] Liu Z, Sato N, Gao W, et al. Demonstration of ultrahigh thermoelectric efficiency of ~7.3% in $\mathrm{Mg}_3\mathrm{Sb}_2$/$\mathrm{MgAgSb}$ module for low-temperature energy harvesting. *Joule*, 2021, **5**: 1196–1208. https://doi.org/10.1016/j.joule.2021.03.017

[13] Yang J, Li G, Zhu H, et al. Next-generation thermoelectric cooling modules based on high-performance $\mathrm{Mg}_3(\mathrm{Bi,Sb})_2$ material. *Joule*, 2022, **6**: 193–204. https://doi.org/10.1016/j.joule.2021.11.008

[14] Chen N, Zhu H, Li G, et al. Improved figure of merit (z) at low temperatures for superior thermoelectric cooling in Mg3(Bi,Sb)2. *Nature Communications*, 2023, **14**: 4932. https://doi.org/10.1038/s41467-023-40648-5

[15] Mao J, Zhu H, Ding Z, et al. High thermoelectric cooling performance of n-type Mg3Bi2 -based materials. *Science*, 2019, **365**: 495-498. https://doi.org/10.1126/science.aax7792

[16] Liu Z, Gao W, Oshima H, et al. Maximizing the performance of n-type Mg3Bi2 based materials for room-temperature power generation and thermoelectric cooling. *Nature Communications*, 2022, **13**: 1120. https://doi.org/10.1038/s41467-022-28798-4

[17] Ying P, He R, Mao J, et al. Towards tellurium-free thermoelectric modules for power generation from low-grade heat. *Nature Communications*, 2021, **12**: 1121. https://doi.org/10.1038/s41467-021-21391-1

[18] Bu Z, Zhang X, Hu Y, et al. A record thermoelectric efficiency in tellurium-free modules for low-grade waste heat recovery. *Nature Communications*, 2022, **13**: 237. https://doi.org/10.1038/s41467-021-27916-y

[19] Jin K, Yang Z, Fu L, et al. All-inorganic halide perovskites boost high-ranged figure-of-merit in $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ for thermoelectric cooling and low-grade heat recovery. *ACS Nano*, 2024, **18**: 13924–13938. https://doi.org/10.1021/acsnano.4c03926

[20] Ma T, Xu P, Yang H, et al. Amorphous framework doping of $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ thermoelectrics via Prussian blue-derived phases. *Nano Research*, 2026, **20**: 94909109. https://doi.org/10.26599/nr.2026.94909109

[21] Yang H, Xu P, Al-Maythalony B A, et al. Negative-thermal-expansion particles enable high-performance and ultradurable thermoelectric modules. *Science Advances*, 2026, **12**: eaed3783. https://doi.org/10.1126/sciadv.aed3783

[22] Poudel B, Hao Q, Ma Y, et al. High-thermoelectric performance of nanostructured bismuth antimony telluride bulk alloys. *Science*, 2008, **320**: 634–638. https://doi.org/10.1126/science.1156446

[23] Ma Y, Hao Q, Poudel B, et al. Enhanced thermoelectric figure-of-merit in p-type nanostructured bismuth antimony tellurium alloys made from elemental chunks. *Nano Letters*, 2008, **8**: 2580–2584. https://doi.org/10.1021/nl8009928

[24] Jiang J, Chen L, Bai S, et al. Thermoelectric properties of p-type $(\mathrm{Bi}_2\mathrm{Te}_3)_x(\mathrm{Sb}_2\mathrm{Te}_3)_{1-x}$ crystals prepared via zone melting. *Journal of Crystal Growth*, 2005, **277**: 258–263. https://doi.org/10.1016/j.jcrysgro.2004.12.144

[25] Zheng Y, Xie H, Shu S, et al. High-temperature mechanical and thermoelectric properties of p-type $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ commercial zone melting ingots. *Journal of Electronic Materials*, 2014, **43**: 2017–2022. https://doi.org/10.1007/s11664-013-2938-8

[26] Tang X, Xie W, Li H, et al. Preparation and thermoelectric transport properties of high-performance p-type Bi2Te3 with layered nanostructure. *Applied Physics Letters*, 2007, **90**: 012102. https://doi.org/10.1063/1.2425007

[27] Cao Y Q, Zhao X B, Zhu T J, et al. Syntheses and thermoelectric properties of Bi2Te3∕Sb2Te3 bulk nanocomposites with laminated nanostructure. *Applied Physics Letters*, 2008, **92**: 143106. https://doi.org/10.1063/1.2900960

[28] Xie W, Tang X, Yan Y, et al. Unique nanostructures and enhanced thermoelectric performance of melt-spun BiSbTe alloys. *Applied Physics Letters*, 2009, **94**: 102111. https://doi.org/10.1063/1.3097026

[29] Xie W, Tang X, Yan Y, et al. High thermoelectric performance BiSbTe alloy with unique low-dimensional structure. *Journal of Applied Physics*, 2009, **105**: 113713. https://doi.org/10.1063/1.3143104

[30] Xie W, He J, Kang H J, et al. Identifying the Specific Nanostructures Responsible for the High Thermoelectric Performance of (Bi,Sb) 2 Te 3 Nanocomposites. *Nano Letters*, 2010, **10**: 3283-3289. https://doi.org/10.1021/nl100804a

[31] Kim Y M, Lydia R, Kim J H, et al. Enhancement of thermoelectric properties in liquid-phase sintered Te-excess bismuth antimony tellurides prepared by hot-press sintering. *Acta Materialia*, 2017, **135**: 297–303. https://doi.org/10.1016/j.actamat.2017.06.036

[32] Qin H, Zhang Y, Cai S, et al. Critical role of tellurium self-compensation in enhancing the thermoelectric performance of p-type $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ alloy. *Chemical Engineering Journal*, 2021, **425**: 130670. https://doi.org/10.1016/j.cej.2021.130670

[33] Hu L, Zhu T, Liu X, et al. Point Defect Engineering of High‐Performance Bismuth‐Telluride‐Based Thermoelectric Materials. *Advanced Functional Materials*, 2014, **24**: 5211-5218. https://doi.org/10.1002/adfm.201400474

[34] Hu L, Wu H, Zhu T, et al. Tuning Multiscale Microstructures to Enhance Thermoelectric Performance of n-type Bismuth‐Telluride‐Based Solid Solutions. *Advanced Energy Materials*, 2015, **5**: 1500411. https://doi.org/10.1002/aenm.201500411

[35] Zhu T, Hu L, Zhao X, et al. New Insights into Intrinsic Point Defects in V2VI3 Thermoelectric Materials. *Advanced Science*, 2016, **3**: 1600004. https://doi.org/10.1002/advs.201600004

[36] Kim S I, Lee K H, Mun H A, et al. Dense dislocation arrays embedded in grain boundaries for high-performance bulk thermoelectrics. *Science*, 2015, **348**: 109–114. https://doi.org/10.1126/science.aaa4166

[37] Hu L, Meng F, Zhou Y, et al. Leveraging deep levels in narrow bandgap $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ for record-high $zT_{\mathrm{ave}}$ near room temperature. *Advanced Functional Materials*, 2020, **30**: 2005202. https://doi.org/10.1002/adfm.202005202

[38] Kim K, Kim G, Lee H, et al. Band engineering and tuning thermoelectric transport properties of p-type $\mathrm{Bi}_{0.52}\mathrm{Sb}_{1.48}\mathrm{Te}_3$ by Pb doping for low-temperature power generation. *Scripta Materialia*, 2018, **145**: 41–44. https://doi.org/10.1016/j.scriptamat.2017.10.009

[39] Yu J H, Wang Y, Wang C Y, et al. Highly enhanced thermoelectric performance in (In, Pb) co-doped BiSbTe alloys via synergistic modulation of carrier concentration and band structure. *Journal of Materiomics*, 2026, **12**: 101115. https://doi.org/10.1016/j.jmat.2025.101115

[40] Zhao W, Jin K, Xu P, et al. Bismuth telluride supported sub-1 nm polyoxometalate cluster for high-efficiency thermoelectric energy conversion. *Nano Letters*, 2024, **24**: 5361–5370. https://doi.org/10.1021/acs.nanolett.4c01304

[41] Yang G, Niu R, Sang L, et al. Ultra-high thermoelectric performance in bulk BiSbTe/amorphous boron composites with nano-defect architectures. *Advanced Energy Materials*, 2020, **10**: 2000757. https://doi.org/10.1002/aenm.202000757

[42] Yang G, Sang L, Yun F F, et al. Significant enhancement of thermoelectric figure of merit in BiSbTe-based composites by incorporating carbon microfiber. *Advanced Functional Materials*, 2021, **31**: 2008851. https://doi.org/10.1002/adfm.202008851

[43] Zhuang H-L, Yu J, Li J-F. Nanocomposite strategy toward enhanced thermoelectric performance in bismuth telluride. *Small Science*, 2025, **5**: 2400284. https://doi.org/10.1002/smsc.202400284

[44] Tan X Y, Dong J, Liu J, et al. Synergistic combination of $\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$ additives for enhanced average ZT and single-leg device efficiency of $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$-based composites. *Advanced Science*, 2024, **11**: 2400870. https://doi.org/10.1002/advs.202400870

[45] Xin J, Wang B, Xu C, et al. Manipulating Atomic Disorder and Mesoscale Architectures for High‐Efficiency Thermoelectric Modules. *Advanced Science*, 2026, **13**: e74899. https://doi.org/10.1002/advs.74899

[46] Li R, Yang M, Ma H, et al. Coupled Vacancy and Phonon‐Scattering Engineering Drive Defect Evolution Toward Multifunctional High‐Performance Bi2Te3 Thermoelectrics. *Advanced Science*, 2026, **13**: e75529. https://doi.org/10.1002/advs.75529

[47] Chen W, Shi X, Li M, et al. Interfacial Reconstruction Enables Enhanced Thermoelectric Performance in Bismuth Telluride‐Based Alloys. *Advanced Science*, 2026: e78266. https://doi.org/10.1002/advs.78266

[48] Li R, Shi X, Zhu J, et al. Cu3SbSe3 ‐Alloying‐Induced High Thermoelectric Performance and Mechanical Robustness in Bi2Te3 ‐Based Thermoelectric Materials. *Advanced Science*, 2025, **12**: e12417. https://doi.org/10.1002/advs.202512417

[49] Zhuang H-L, Cai B, Pan Y, et al. Strong and efficient bismuth telluride-based thermoelectrics for Peltier microcoolers. *National Science Review*, 2024, **11**(10): nwae329. https://doi.org/10.1093/nsr/nwae329

[50] Qiu J, Luo T, Yan Y, et al. Enhancing the thermoelectric and mechanical properties of $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ modulated by the texture and dense dislocation networks. *ACS Applied Materials & Interfaces*, 2021, **13**: 58974–58981. https://doi.org/10.1021/acsami.1c19172

[51] Shen J-J, Zhu T-J, Zhao X-B, et al. Recrystallization induced in situ nanostructures in bulk bismuth antimony tellurides: a simple top down route and improved thermoelectric properties. *Energy & Environmental Science*, 2010, **3**: 1519–1523. https://doi.org/10.1039/c0ee00012d

[52] Shen J J, Zhang S N, Yang S H, et al. Improved thermoelectric performance of p-type bismuth antimony telluride bulk alloys prepared by hot forging. *Journal of Electronic Materials*, 2011, **40**: 1095–1099. https://doi.org/10.1007/s11664-011-1549-5

[53] Zhuang H-L, Pei J, Cai B, et al. Thermoelectric performance enhancement in BiSbTe alloy by microstructure modulation via cyclic spark plasma sintering with liquid phase. *Advanced Functional Materials*, 2021, **31**: 2009681. https://doi.org/10.1002/adfm.202009681

[54] Zhou M, Su H, Pei J, et al. Ultrahigh thermoelectricity obtained in classical BiSbTe alloy processed under super-gravity. *Nature Communications*, 2025, **16**: 7645. https://doi.org/10.1038/s41467-025-62611-2

[55] Xu Z J, Hu L P, Ying P J, et al. Enhanced thermoelectric and mechanical properties of zone melted p-type $(\mathrm{Bi,Sb})_2\mathrm{Te}_3$ thermoelectric materials by hot deformation. *Acta Materialia*, 2015, **84**: 385–392. https://doi.org/10.1016/j.actamat.2014.10.062

[56] Min B, Lim S-S, Jung S-J, et al. Texture-induced reduction in electrical resistivity of p-type $(\mathrm{Bi,Sb})_2\mathrm{Te}_3$ by a hot extrusion. *Journal of Alloys and Compounds*, 2018, **764**: 261–266. https://doi.org/10.1016/j.jallcom.2018.06.026

[57] Cao W, Lyu J, Wang Z, et al. Thermoelectric performance and stability of industrially zone-melted p-type BiSbTe alloys with high Te doping. *ACS Applied Materials & Interfaces*, 2025, **17**: 14301–14311. https://doi.org/10.1021/acsami.5c01688

[58] Yan Q, Kanatzidis M G. High-performance thermoelectrics and challenges for practical devices. *Nature Materials*, 2022, **21**: 503-513. https://doi.org/10.1038/s41563-021-01109-w

[59] Freer R, Powell A V. Realising the potential of thermoelectric technology: a Roadmap. *Journal of Materials Chemistry C*, 2020, **8**: 441-463. https://doi.org/10.1039/c9tc05710b

[60] Kumari N, Chung J, Oh S, et al. Reference compositions for bismuth telluride thermoelectric materials for low-temperature power generation. *Science and Technology of Advanced Materials: Methods*, 2025, **5**: 2586299. https://doi.org/10.1080/27660400.2025.2586299

[61] Witting I T, Ricci F, Chasapis T C, et al. The Thermoelectric Properties of n-type Bismuth Telluride: Bismuth Selenide Alloys Bi2Te3−xSex. *Research*, 2020, **2020**: 2020/4361703. https://doi.org/10.34133/2020/4361703

[62] Shi Q, Li J, Zhao X, et al. Comprehensive Insight into p-type Bi2Te3 -Based Thermoelectrics near Room Temperature. *ACS Applied Materials & Interfaces*, 2022, **14**: 49425-49445. https://doi.org/10.1021/acsami.2c13109

[63] Wong W P, Elsa G, Mustafa M N, et al. Bismuth telluride-based thermoelectric generators: Advances in synthesis, performance enhancement, and device applications. *Journal of Power Sources*, 2025, **653**: 237722. https://doi.org/10.1016/j.jpowsour.2025.237722

[64] Hong M, Chen Z G, Zou J. Fundamental and progress of Bi2Te3 -based thermoelectric materials. *Chinese Physics B*, 2018, **27**: 048403. https://doi.org/10.1088/1674-1056/27/4/048403

[65] Zheng Y, Slade T J, Hu L, et al. Defect engineering in thermoelectric materials: what have we learned?. *Chemical Society Reviews*, 2021, **50**: 9022-9054. https://doi.org/10.1039/d1cs00347j

[66] Deng R, Su X, Hao S, et al. High thermoelectric performance in $\mathrm{Bi}_{0.46}\mathrm{Sb}_{1.54}\mathrm{Te}_3$ nanostructured with ZnTe. *Energy & Environmental Science*, 2018, **11**: 1520–1535. https://doi.org/10.1039/c8ee00290h

[67] Li C, Ma S, Wei P, et al. Magnetism-induced huge enhancement of the room-temperature thermoelectric and cooling performance of p-type BiSbTe alloys. *Energy & Environmental Science*, 2020, **13**: 535–544. https://doi.org/10.1039/c9ee03446c

[68] Wang G, Cagin T. Electronic structure of the thermoelectric materials Bi2Te3 and Sb2Te3 from first-principles calculations. *Physical Review B*, 2007, **76**: 075201. https://doi.org/10.1103/physrevb.76.075201

[69] Zheng Y, Zhang Q, Su X, et al. Mechanically robust BiSbTe alloys with superior thermoelectric performance: a case study of stable hierarchical nanostructured thermoelectric materials. *Advanced Energy Materials*, 2015, **5**: 1401391. https://doi.org/10.1002/aenm.201401391

[70] Yavorsky B Y, Hinsche N F, Mertig I, et al. Electronic structure and transport anisotropy of Bi2Te3 and Sb2Te3. *Physical Review B*, 2011, **84**: 165208. https://doi.org/10.1103/physrevb.84.165208

[71] Borup K A, de Boor J, Wang H, et al. Measuring thermoelectric transport properties of materials. *Energy & Environmental Science*, 2015, **8**: 423–435. https://doi.org/10.1039/c4ee01320d

[72] Alleno E, Bérardan D, Byl C, et al. Invited article: A round robin test of the uncertainty on the measurement of the thermoelectric dimensionless figure of merit of $\mathrm{Co}_{0.97}\mathrm{Ni}_{0.03}\mathrm{Sb}_3$. *Review of Scientific Instruments*, 2015, **86**: 011301. https://doi.org/10.1063/1.4905250

[73] Madavali B, Nguyen V D, Jo S J, et al. Investigation of anisotropy in microstructure and thermoelectric properties of large-scaled p-type Bi–Sb–Te sintered body made by hot pressing. *Journal of Materials Science*, 2022, **57**: 18168-18177. https://doi.org/10.1007/s10853-022-07698-4

[74] Navrátil J, Starý Z, Plechác̆ek T. Thermoelectric properties of p-type antimony bismuth telluride alloys prepared by cold pressing. *Materials Research Bulletin*, 1996, **31**: 1559-1566. https://doi.org/10.1016/s0025-5408(96)00149-3

[75] Lošťák P, Předota M, Horák J, et al. Point defects in Sb2Te3 crystals doped with Cd atoms. *Journal of Physics and Chemistry of Solids*, 1986, **47**: 971-974. https://doi.org/10.1016/0022-3697(86)90110-1

[76] Hashibon A, Elsässer C. First-principles density functional theory study of native point defects in Bi2Te3. *Physical Review B*, 2011, **84**: 144117. https://doi.org/10.1103/physrevb.84.144117

[77] West D, Sun Y Y, Wang H, et al. Native defects in second-generation topological insulators: Effect of spin-orbit interaction on Bi2Se3. *Physical Review B*, 2012, **86**: 121201. https://doi.org/10.1103/physrevb.86.121201

[78] Scanlon D O, King P D C, Singh R P, et al. Controlling Bulk Conductivity in Topological Insulators: Key Role of Anti‐Site Defects. *Advanced Materials*, 2012, **24**: 2154-2158. https://doi.org/10.1002/adma.201200187

[79] Liu F, Zhang M, Nan P, et al. Unraveling the origin of donor-like effect in bismuth-telluride-based thermoelectric materials. *Small Science*, 2025, **5**(3): 2300082 (published online 2023). https://doi.org/10.1002/smsc.202300082

[80] Larson P. Effect of p1/2 corrections in the electronic structure of Bi2Te3 compounds. *Physical Review B*, 2003, **68**: 155121. https://doi.org/10.1103/physrevb.68.155121

[81] Zhang H, Liu C X, Qi X L, et al. Topological insulators in Bi2Se3, Bi2Te3 and Sb2Te3 with a single Dirac cone on the surface. *Nature Physics*, 2009, **5**: 438-442. https://doi.org/10.1038/nphys1270

[82] Zhao C, Cui S, Li T, et al. Unexpected 18-Fold Overlapped Feathery Fermi Pockets in Typical Thermoelectric Bi0.5Sb1.5Te3. *Physical Review Letters*, 2025, **134**: 086401. https://doi.org/10.1103/physrevlett.134.086401

[83] Snyder G J, Snyder A H, Wood M, et al. Weighted mobility. *Advanced Materials*, 2020, **32**: e2001537. https://doi.org/10.1002/adma.202001537

[84] Kim H-S, Gibbs Z M, Tang Y, et al. Characterization of Lorenz number with Seebeck coefficient measurement. *APL Materials*, 2015, **3**: 041506. https://doi.org/10.1063/1.4908244

[85] Candolfi C, Wiendlocha B, Ohorodniichuk V, et al. Hidden in plain heat: anomalous Lorenz number in the thermoelectric alloy $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$. *Nature Communications*, 2025, **16**: 11528. https://doi.org/10.1038/s41467-025-66578-y

[86] Heremans J P, Jovovic V, Toberer E S, et al. Enhancement of Thermoelectric Efficiency in PbTe by Distortion of the Electronic Density of States. *Science*, 2008, **321**: 554-557. https://doi.org/10.1126/science.1159725

[87] Pei Y, Shi X, LaLonde A, et al. Convergence of electronic bands for high performance bulk thermoelectrics. *Nature*, 2011, **473**: 66-69. https://doi.org/10.1038/nature09996

[88] Biswas K, He J, Blum I D, et al. High-performance bulk thermoelectrics with all-scale hierarchical architectures. *Nature*, 2012, **489**: 414-418. https://doi.org/10.1038/nature11439

[89] Kim H S, Liu W, Chen G, et al. Relationship between thermoelectric figure of merit and energy conversion efficiency. *Proceedings of the National Academy of Sciences*, 2015, **112**: 8205-8210. https://doi.org/10.1073/pnas.1510231112

[90] Snyder G J, Snyder A H. Figure of merit ZT of a thermoelectric device defined from materials properties. *Energy & Environmental Science*, 2017, **10**: 2280-2283. https://doi.org/10.1039/c7ee02007d

[91] Sootsman J R, Chung D Y, Kanatzidis M G. New and Old Concepts in Thermoelectric Materials. *Angewandte Chemie International Edition*, 2009, **48**: 8616-8639. https://doi.org/10.1002/anie.200900598

[92] He J, Tritt T M. Advances in thermoelectric materials research: Looking back and moving forward. *Science*, 2017, **357**: eaak9997. https://doi.org/10.1126/science.aak9997

[93] Lan Y, Poudel B, Ma Y, et al. Structure Study of Bulk Nanograined Thermoelectric Bismuth Antimony Telluride. *Nano Letters*, 2009, **9**: 1419-1422. https://doi.org/10.1021/nl803235n

[94] Lan Y, Minnich A J, Chen G, et al. Enhancement of Thermoelectric Figure‐of‐Merit by a Bulk Nanostructuring Approach. *Advanced Functional Materials*, 2010, **20**: 357-376. https://doi.org/10.1002/adfm.200901512

[95] Jiang J, Chen L, Bai S, et al. Fabrication and thermoelectric performance of textured n-type Bi2(Te,Se)3 by spark plasma sintering. *Materials Science and Engineering: B*, 2005, **117**: 334-338. https://doi.org/10.1016/j.mseb.2005.01.002

[96] Thoravat S, Yun J H, Kumar A, et al. Mechanically Robust Dicing‐Free Thermoelectric Module Fabrication Using Anion‐Cation co‐Doped Bismuth Tellurides. *Small*, 2026, **22**: e74188. https://doi.org/10.1002/smll.74188

[97] Zhang C, Lai Q, Wang W, et al. Gibbs Adsorption and Zener Pinning Enable Mechanically Robust High‐Performance Bi2Te3 ‐Based Thermoelectric Devices. *Advanced Science*, 2023, **10**: 2302688. https://doi.org/10.1002/advs.202302688

[98] Theja V C S, Karthikeyan V, Assi D S, et al. 2D MXene Interface Engineered Bismuth Telluride Thermoelectric Module with Improved Efficiency for Waste Heat Recovery. *Advanced Materials Technologies*, 2024, **9**: 2301722. https://doi.org/10.1002/admt.202301722

[99] Giri K, Wang Y, Wu Y, et al. Interface‐Engineered Bi0.5Sb1.5Te3 /WSe2 Heterostructures for Enhanced Thermoelectric Performance. *Small*, 2026, **22**: e11503. https://doi.org/10.1002/smll.202511503

[100] Başar Boz R, Sevik C, Turan S. Thermoelectric Performance Optimization of Bi0.5Sb1.5Te3 via Silicon Incorporation and Interface Engineering. *Journal of the European Ceramic Society*, 2026, **46**: 118141. https://doi.org/10.1016/j.jeurceramsoc.2026.118141

[101] Xiong R, Lemoigne J, Rafferty A, et al. Cold-press sintering and particle-size engineering of Bi0.3Sb1.7Te3 for enhanced thermoelectric performance. *iScience*, 2026, **29**: 115544. https://doi.org/10.1016/j.isci.2026.115544

[102] Zhu H, Hu T, Qu Y, et al. Nonequilibrium Solidification Kinetics Engineer Rich Microstructures and Strong Texture in p-type Bi0.5Sb1.5Te3 Ribbons. *Langmuir*, 2026, **42**: 13938-13946. https://doi.org/10.1021/acs.langmuir.6c01597

[103] Wei Z, Yang Y, Wang C, et al. Enhanced room-temperature thermoelectric performance of p-type BiSbTe by reducing carrier concentration. *RSC Advances*, 2019, **9**: 2252-2257. https://doi.org/10.1039/c8ra09771b

[104] Kim I H, Choi S M, Seo W S, et al. Thermoelectric properties of Cu-dispersed Bi0.5Sb1.5Te3. *Nanoscale Research Letters*, 2012, **7**: 2. https://doi.org/10.1186/1556-276x-7-2

[105] Hao F, Qiu P, Song Q, et al. Roles of Cu in the Enhanced Thermoelectric Properties in Bi0.5Sb1.5Te3. *Materials*, 2017, **10**: 251. https://doi.org/10.3390/ma10030251

[106] Kim H s, Lee K H, Yoo J, et al. Effect of Substitutional Pb Doping on Bipolar and Lattice Thermal Conductivity in p-type Bi0.48Sb1.52Te3. *Materials*, 2017, **10**: 763. https://doi.org/10.3390/ma10070763

[107] Mun H, Lee K, Kim S, et al. Fe-Doping Effect on Thermoelectric Properties of p-type Bi0.48Sb1.52Te3. *Materials*, 2015, **8**: 959-965. https://doi.org/10.3390/ma8030959

[108] Back S Y, Yun J H, Cho H, et al. Phonon Scattering and Suppression of Bipolar Effect in MgO/VO2 Nanoparticle Dispersed p-type Bi0.5Sb1.5Te3 Composites. *Materials*, 2021, **14**: 2506. https://doi.org/10.3390/ma14102506

[109] Ioannou I, Ioannou P S, Kyratsi T, et al. Effect of Starting Powder Particle Size on the Thermoelectric Properties of Hot-Pressed Bi0.3Sb1.7Te3 Alloys. *Materials*, 2024, **17**: 318. https://doi.org/10.3390/ma17020318

[110] Madavali B, Sharief P, Park K T, et al. Development of High-Performance Thermoelectric Materials by Microstructure Control of p-type BiSbTe Based Alloys Fabricated by Water Atomization. *Materials*, 2021, **14**: 4870. https://doi.org/10.3390/ma14174870

[111] Shin D w, Dharmaiah P, Song J W, et al. Effect of Powder Heat Treatment on Chemical Composition and Thermoelectric Properties of Bismuth Antimony Telluride Alloys Fabricated by Combining Water Atomization and Spark Plasma Sintering. *Materials*, 2021, **14**: 2993. https://doi.org/10.3390/ma14112993

[112] Sun Y, Guo F, Feng Y, et al. Performance boost for bismuth telluride thermoelectric generator via barrier layer based on low Young’s modulus and particle sliding. *Nature Communications*, 2023, **14**: 8085. https://doi.org/10.1038/s41467-023-43879-8

[113] Liu D, Bai S, Wen Y, et al. Lattice plainification and band engineering lead to high thermoelectric cooling and power generation in n-type Bi2Te3 with mass production. *National Science Review*, 2025, **12**: nwae448. https://doi.org/10.1093/nsr/nwae448

[114] Zhou C D, Cai J, Yuan M, et al. Corrugating van der Waals gaps for decoupling heat and charge transport in layered thermoelectrics. *Science Advances*, 2026, **12**: eaef9733. https://doi.org/10.1126/sciadv.aef9733

[115] Li A, Wang L, Li J, et al. Self-optimized contact in air-robust thermoelectric junction towards long-lasting heat harvesting. *Nature Communications*, 2025, **16**: 1502. https://doi.org/10.1038/s41467-025-56861-3

[116] Sun Y, Wu H, Dong X, et al. High Performance BiSbTe Alloy for Superior Thermoelectric Cooling. *Advanced Functional Materials*, 2023, **33**: 2301423. https://doi.org/10.1002/adfm.202301423

[117] Lee S, Jung S, Park G M, et al. Selective Dissolution‐Derived Nanoporous Design of Impurity‐Free Bi2Te3 Alloys with High Thermoelectric Performance. *Small*, 2023, **19**: 2205202. https://doi.org/10.1002/smll.202205202

[118] Kim S, Kim J, Park J Y, et al. Boosted Output Voltage of BiSbTe‐Based Thermoelectric Generators via Coupled Effect between Thermoelectric Carriers and Triboelectric Charges. *Advanced Energy Materials*, 2023, **13**: 2202987. https://doi.org/10.1002/aenm.202202987

[119] Sun Y, Qin H, Zhang C, et al. Sb2Te3 based alloy with high thermoelectric and mechanical performance for low-temperature energy harvesting. *Nano Energy*, 2023, **107**: 108176. https://doi.org/10.1016/j.nanoen.2023.108176

[120] Shi J, Wu X, Geng X, et al. Anisotropy engineering in solution-derived nanostructured Bi2Te3 thin films for high-performance flexible thermoelectric devices. *Chemical Engineering Journal*, 2023, **458**: 141450. https://doi.org/10.1016/j.cej.2023.141450

[121] Bai F X, Yu H, Peng D, et al. Strong acoustic-optical phonon coupling in high-performance thermoelectric material Bi0.5Sb1.5Te3. *Materials Today Physics*, 2023, **37**: 101200. https://doi.org/10.1016/j.mtphys.2023.101200

[122] Luo D, Li Y, Yan Y, et al. Realizing ultrahigh ZT value and efficiency of the Bi2Te3 thermoelectric module by periodic heating. *Energy Conversion and Management*, 2023, **296**: 117669. https://doi.org/10.1016/j.enconman.2023.117669

[123] Xie W, Wu X, Chen Z, et al. Enhancement of Thermoelectric Properties of p-type Bi0.4Sb1.6Te3 Incorporated by BaFe12O19 Magnetic Nanoparticles. *ACS Applied Energy Materials*, 2023, **6**: 12013-12021. https://doi.org/10.1021/acsaem.3c02249

[124] Pang K, Yuan M, Zhang Q, et al. High Performance Thermoelectric Power of Bi0.5Sb1.5Te3 Through Synergistic Cu2GeSe3 and Se Incorporations. *Small*, 2024, **20**: 2306701. https://doi.org/10.1002/smll.202306701

[125] Pan Y, Li J F. Thermoelectric performance enhancement in n-type Bi2(TeSe)3 alloys owing to nanoscale inhomogeneity combined with a spark plasma-textured microstructure. *NPG Asia Materials*, 2016, **8**: e275-e275. https://doi.org/10.1038/am.2016.67

[126] Li D, Li J M, Li J C, et al. High thermoelectric performance of n-type Bi2Te2.7Se0.3 via nanostructure engineering. *Journal of Materials Chemistry A*, 2018, **6**: 9642-9649. https://doi.org/10.1039/c8ta00525g

[127] Wu Y, Yu Y, Zhang Q, et al. Liquid‐Phase Hot Deformation to Enhance Thermoelectric Performance of n-type Bismuth‐Telluride‐Based Solid Solutions. *Advanced Science*, 2019, **6**: 1901702. https://doi.org/10.1002/advs.201901702

[128] Zhu Y, Jin Y, Zhu J, et al. Design of N‐Type Textured Bi2Te3 with Robust Mechanical Properties for Thermoelectric Micro‐Refrigeration Application. *Advanced Science*, 2023, **10**: 2206395. https://doi.org/10.1002/advs.202206395

[129] Li Y, Bai S, Wen Y, et al. Realizing high-efficiency thermoelectric module by suppressing donor-like effect and improving preferred orientation in n-type Bi2(Te, Se)3. *Science Bulletin*, 2024, **69**: 1728-1737. https://doi.org/10.1016/j.scib.2024.04.034

[130] LeBlanc S, Yee S K, Scullin M L, et al. Material and manufacturing cost considerations for thermoelectrics. *Renewable and Sustainable Energy Reviews*, 2014, **32**: 313-327. https://doi.org/10.1016/j.rser.2013.12.030

[131] Yee S K, LeBlanc S, Goodson K E, et al. $ per W metrics for thermoelectric power generation: beyond ZT. *Energy Environ. Sci*, 2013, **6**: 2561-2571. https://doi.org/10.1039/c3ee41504j

[132] Amatya R, Ram R J. Trend for Thermoelectric Materials and Their Earth Abundance. *Journal of Electronic Materials*, 2012, **41**: 1011-1019. https://doi.org/10.1007/s11664-011-1839-y

[133] Bustamante M L, Gaustad G. Challenges in assessment of clean energy supply-chains based on byproduct minerals: A case study of tellurium use in thin film photovoltaics. *Applied Energy*, 2014, **123**: 397-414. https://doi.org/10.1016/j.apenergy.2014.01.065

[134] Calvo G, Valero A. Strategic mineral resources: Availability and future estimations for the renewable energy sector. *Environmental Development*, 2022, **41**: 100640. https://doi.org/10.1016/j.envdev.2021.100640

[135] Bano S, Misra D, Tawale J, et al. Enhanced thermoelectric performance of Bi0.5Sb1.5Te3 via Ni-doping: A Shift of peak ZT at elevated temperature via suppressing intrinsic excitation. *Journal of Materiomics*, 2021, **7**: 1264-1274. https://doi.org/10.1016/j.jmat.2021.03.003

[136] Sun M, Tang G, Huang B, et al. Tailoring microstructure and electrical transportation through tensile stress in Bi2Te3 thermoelectric fibers. *Journal of Materiomics*, 2020, **6**: 467-475. https://doi.org/10.1016/j.jmat.2020.02.004

[137] Zhang X, Chen J, Zhang H, et al. Enhanced thermoelectric performance of 3D-printed Bi2Te3-based materials via adding Te/Se. *Journal of Materiomics*, 2023, **9**: 328-337. https://doi.org/10.1016/j.jmat.2022.10.002

[138] Xu B, Agne M T, Feng T, et al. Nanocomposites from Solution‐Synthesized PbTe‐BiSbTe Nanoheterostructure with Unity Figure of Merit at Low‐Medium Temperatures (500–600 K). *Advanced Materials*, 2017, **29**: 1605140. https://doi.org/10.1002/adma.201605140

[139] Tanvir A N M, Bappy M O, Zeng M, et al. High-performance thermoelectric composites via scalable and low-cost ink processing. *Energy & Environmental Science*, 2024, **17**: 4560–4568. https://doi.org/10.1039/d4ee00866a

[140] Bai F, Yu H, Peng Y-K, et al. Electronic topological transition as a route to improve thermoelectric performance in $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$. *Advanced Science*, 2022, **9**: e2105709. https://doi.org/10.1002/advs.202105709

[141] Mansoor A, Jabar B, Shah S S A, et al. Introducing atomistic dynamics at van der Waals surfaces for enhancing the thermoelectric performance of layered $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$. *Energy & Environmental Science*, 2025, **18**: 2485–2498. https://doi.org/10.1039/d4ee04930f

[142] Cheng R, Ge H, Huang S, et al. Unraveling electronic origins for boosting thermoelectric performance of p-type $(\mathrm{Bi,Sb})_2\mathrm{Te}_3$. *Science Advances*, 2024, **10**: eadn9959. https://doi.org/10.1126/sciadv.adn9959

[143] Ma S, Li J, Du D, et al. Modulation of $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ alloy application temperature via optimizing material composition. *Materials*, 2024, **17**: 5751. https://doi.org/10.3390/ma17235751

[144] Zhong W L, Li J J, Liu K K, et al. Low-temperature thermoelectric properties of p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_{3-y}\mathrm{Se}_y$-based materials. *Acta Physica Sinica*, 2025, **74**(10): 107103 (in Chinese). https://doi.org/10.7498/aps.74.20250150

[145] Nozariasbmarz A, Poudel B, Li W, et al. Bismuth telluride thermoelectrics with 8% module efficiency for waste heat recovery application. *iScience*, 2020, **23**: 101340. https://doi.org/10.1016/j.isci.2020.101340

[146] Wang X, Chen Z, Zhang S, et al. Enhanced cryogenic thermoelectric cooling of $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ by carrier optimization. *InfoMat*, 2025, **7**: e12663. https://doi.org/10.1002/inf2.12663

[147] Liu D, Zhu B, Feng J, et al. High thermoelectric performance of p-type $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{3+x}$ synthesized by plasma-assisted ball milling. *ACS Applied Materials & Interfaces*, 2022, **14**: 54044–54050. https://doi.org/10.1021/acsami.2c16646

[148] Witting I T, Grovogui J A, Dravid V P, et al. Thermoelectric transport enhancement of Te-rich bismuth antimony telluride ($\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_{3+x}$) through controlled porosity. *Journal of Materiomics*, 2020, **6**: 532–544. https://doi.org/10.1016/j.jmat.2020.04.001

[149] Bhatt R, Kumar R, Bhatt P, et al. Strategic control of excess tellurium to achieve high figure-of-merit in Te-rich $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$. *Materials for Renewable and Sustainable Energy*, 2025, **14**: 19. https://doi.org/10.1007/s40243-024-00293-4

[150] Fu L, Lee K H, Kim S-I, et al. Hidden role of intrinsic Sb-rich nano-precipitates for high-performance $\mathrm{Bi}_{2-x}\mathrm{Sb}_x\mathrm{Te}_3$ thermoelectric alloys. *Acta Materialia*, 2021, **215**: 117058. https://doi.org/10.1016/j.actamat.2021.117058

[151] Zhao Q, Fan Z, Wang Y, et al. Atomic-defect-suppressed pristine p-type $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$ as robust high-performance thermoelectrics for power generation and cooling. *Journal of Materiomics*, 2025, **11**: 101090. https://doi.org/10.1016/j.jmat.2025.101090

[152] Muzaffar M U, Zhu B, Yang Q, et al. Suppressing bipolar effect to broadening the optimum range of thermoelectric performance for p-type bismuth telluride-based alloys via calcium doping. *Materials Today Physics*, 2019, **9**: 100130. https://doi.org/10.1016/j.mtphys.2019.100130

[153] Qin H, Liu Y, Zhang Z, et al. Improved thermoelectric performance of p-type $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ through Mn doping at elevated temperature. *Materials Today Physics*, 2018, **6**: 31–37. https://doi.org/10.1016/j.mtphys.2018.07.002

[154] Thiem M, Li Z, Heo M, et al. Amphoteric Cu-doping leading to high thermoelectric performance in p-type bismuth antimony telluride. *Advanced Functional Materials*, 2026, e78551. https://doi.org/10.1002/adfm.78551

[155] Lee C-H, Dharmaiah P, Kim D H, et al. Synergistic optimization of the thermoelectric and mechanical properties of large-size homogeneous $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ bulk samples via carrier engineering for efficient energy harvesting. *ACS Applied Materials & Interfaces*, 2022, **14**: 10394–10406. https://doi.org/10.1021/acsami.1c23736

[156] Shi F, Wang H, Zhang Q, et al. Improved thermoelectric properties of BiSbTe–$\mathrm{AgBiSe}_2$ alloys by suppressing bipolar excitation. *ACS Applied Energy Materials*, 2021, **4**: 2944–2950. https://doi.org/10.1021/acsaem.1c00388

[157] Zhu B, Xie W, Huang R, et al. High thermoelectric performance in Ag-doped $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ nanocomposites synthesized via low-temperature liquid phase sintering. *Materials Today Energy*, 2024, **46**: 101717. https://doi.org/10.1016/j.mtener.2024.101717

[158] Qu X, Chen X, Tian Y, et al. Synergistic suppression of bipolar effect and lattice thermal conductivity leading to high average figure of merit in $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ materials through alloying with $\mathrm{AgSbTe}_2$. *ACS Applied Materials & Interfaces*, 2024, **16**: 62347–62357. https://doi.org/10.1021/acsami.4c12307

[159] Boyraz C, Maras T, Ballikaya S. Impact of Heavy, Large-Radius Metal Doping on the Performance of BiSbTe Compounds. *Journal of Electronic Materials*, 2026, **55**: 4088-4098. https://doi.org/10.1007/s11664-026-12788-z

[160] Wei Z, Wang C, Zhang J, et al. Precise regulation of carrier concentration in thermoelectric BiSbTe alloys via magnetic doping. *ACS Applied Materials & Interfaces*, 2020, **12**: 20653–20663. https://doi.org/10.1021/acsami.0c02408

[161] Fortulan R L V, Li S, Reece M J, et al. Enhanced thermoelectric performance of p-type BiSbTe through incorporation of magnetic CrSb. *Applied Physics Letters*, 2024, **125**: 203903. https://doi.org/10.1063/5.0235499

[162] Zhu J, Miao P, Li R, et al. Engineering the thermoelectric and magnetocaloric performance of $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$–$\mathrm{Cr}_5\mathrm{Te}_6$ composites. *ACS Applied Energy Materials*, 2025, **8**: 4759–4766. https://doi.org/10.1021/acsaem.5c00443

[163] Shin W H, Roh J W, Ryu B, et al. Enhancing thermoelectric performances of bismuth antimony telluride via synergistic combination of multiscale structuring and band alignment by $\mathrm{FeTe}_2$ incorporation. *ACS Applied Materials & Interfaces*, 2018, **10**: 3689–3698. https://doi.org/10.1021/acsami.7b18451

[164] Kim H-S, Kim T-W, An J, et al. Segregation of $\mathrm{NiTe}_2$ and $\mathrm{NbTe}_2$ in p-type thermoelectric $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ alloys for carrier energy filtering effect by melt spinning. *Applied Sciences*, 2021, **11**: 910. https://doi.org/10.3390/app11030910

[165] Kim D H, Kim T-W, Lee S W, et al. Investigation of phase segregation in p-type $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ thermoelectric alloys by in situ melt spinning to determine possible carrier filtering effect. *Materials*, 2021, **14**: 7567. https://doi.org/10.3390/ma14247567

[166] Lee K H, Kim H S, Kim S I, et al. Enhancement of Thermoelectric Figure of Merit for Bi0.5Sb1.5Te3 by Metal Nanoparticle Decoration. *Journal of Electronic Materials*, 2012, **41**: 1165-1169. https://doi.org/10.1007/s11664-012-1913-0

[167] Xing L, Cui W, Sang X, et al. Enhanced thermoelectric performance and atomic-resolution interfacial structures in BiSbTe thermo-electro-magnetic nanocomposites incorporating magnetocaloric LaFeSi nanoparticles. *Journal of Materiomics*, 2021, **7**: 998–1006. https://doi.org/10.1016/j.jmat.2021.02.013

[168] Li S, Ma D, Zhang Y, et al. Realizing high performance in commercial $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ thermoelectric material via balancing the magnetic doping and interface engineering. *Advanced Functional Materials*, 2026, **36**: e18429. https://doi.org/10.1002/adfm.202518429

[169] Kumar A, Thoravat S, Yun J H, et al. Improved thermoelectric performance by grain connectivity in bismuth antimony telluride composite with metallic high-entropy alloy nanoparticles. *Energy Materials*, 2025, **5**: 500109. https://doi.org/10.20517/energymater.2025.22

[170] Pakdel A, Guo Q, Nicolosi V, et al. Enhanced thermoelectric performance of Bi–Sb–Te/$\mathrm{Sb}_2\mathrm{O}_3$ nanocomposites by energy filtering effect. *Journal of Materials Chemistry A*, 2018, **6**: 21341–21349. https://doi.org/10.1039/c8ta08238c

[171] Park J, Ye S W, Kim J R, et al. Enhancing thermoelectric properties of $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ by embedding $\mathrm{SiO}_2$ nanoparticles. *ACS Applied Energy Materials*, 2026, **9**: 2288–2295. https://doi.org/10.1021/acsaem.5c03890

[172] Wang X, Cheng J, Yin L, et al. Organic/inorganic hybrid design as a route for promoting the $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ for high-performance thermoelectric power generation. *Advanced Functional Materials*, 2022, **32**: 2200307. https://doi.org/10.1002/adfm.202200307

[173] Li S, Wang L, Ma D, et al. Construct amorphous polymer interface to enhance the thermoelectric performance of commercial $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ materials. *ACS Applied Materials & Interfaces*, 2024, **16**: 3586–3592. https://doi.org/10.1021/acsami.3c17859

[174] Qin H, Qu W, Zhang Y, et al. Nanotwins strengthening high thermoelectric performance bismuth antimony telluride. *Advanced Science*, 2022, **9**: e2200432. https://doi.org/10.1002/advs.202200432

[175] Tong Y, Huang W, Tan X, et al. Enhanced thermoelectric properties of p-type $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$-$\mathrm{Cu}_8\mathrm{GeSe}_6$ composite materials. *ACS Applied Materials & Interfaces*, 2022, **14**: 55780–55786. https://doi.org/10.1021/acsami.2c17532

[176] Qin Y H, Li J J, Fan J H, et al. Fabrication and thermoelectric properties of highly textured p-type $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ via melt spinning and spark plasma sintering. *Acta Physica Sinica*, 2026, **75**(4): 040802 (in Chinese). https://doi.org/10.7498/aps.75.20251368

[177] Femi O E, Elangovan H, Mukherjee S, et al. Thermoelectric properties of BiSbTe-type alloys prepared by chill-casting and cryo-milling. *Materials Chemistry and Physics*, 2021, **260**: 124116. https://doi.org/10.1016/j.matchemphys.2020.124116

[178] Nguyen P-K, Lee K H, Moon J, et al. Spark erosion: a high production rate method for producing $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ nanoparticles with enhanced thermoelectric performance. *Nanotechnology*, 2012, **23**: 415604. https://doi.org/10.1088/0957-4484/23/41/415604

[179] Dharmaiah P, Kim D-H, Kwon J-G, et al. Optimization of mixed grain size structure for enhancement of thermoelectric figure of merit in p-type BiSbTe-based alloys. *Journal of Materials Science*, 2022, **57**: 18131–18141. https://doi.org/10.1007/s10853-022-07532-x

[180] Pang K, Miao L, Zhang Q, et al. Gradient nanotwins and enhanced weighted mobility synergistically upgrade $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ thermoelectric and mechanical performance. *Advanced Functional Materials*, 2024, **34**: 2315591. https://doi.org/10.1002/adfm.202315591

[181] Yu Y, He D-S, Zhang S, et al. Simultaneous optimization of electrical and thermal transport properties of $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ thermoelectric alloy by twin boundary engineering. *Nano Energy*, 2017, **37**: 203–213. https://doi.org/10.1016/j.nanoen.2017.05.031

[182] Kim K T, Min T S, Kim S D, et al. Strain-mediated point defects in thermoelectric p-type bismuth telluride polycrystalline. *Nano Energy*, 2019, **55**: 486–493. https://doi.org/10.1016/j.nanoen.2018.10.069

[183] Liu S, Liu W-D, Lyu W, et al. Alignment of edge dislocations – the reason lying behind composition inhomogeneity induced low thermal conductivity. *Nature Communications*, 2025, **16**: 9775. https://doi.org/10.1038/s41467-025-64749-5

[184] Hwang J-Y, Kim J, Kim H-S, et al. Effect of dislocation arrays at grain boundaries on electronic transport properties of bismuth antimony telluride: unified strategy for high thermoelectric performance. *Advanced Energy Materials*, 2018, **8**: 1800065. https://doi.org/10.1002/aenm.201800065

[185] Deng R, Su X, Zheng Z, et al. Thermal conductivity in $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_{3+x}$ and the role of dense dislocation arrays at grain boundaries. *Science Advances*, 2018, **4**: eaar5606. https://doi.org/10.1126/sciadv.aar5606

[186] Wang H, Porter W D, Böttner H, et al. Transport properties of bulk thermoelectrics—an international round-robin study, Part I & Part II. *Journal of Electronic Materials*, 2013, **42**: 654–664 (https://doi.org/10.1007/s11664-012-2396-8) & 1073–1084 (https://doi.org/10.1007/s11664-013-2516-0).

[187] Ding Y, Chen L, Zhang Q, et al. Composite perovskite-type $\mathrm{ZnSnO}_3$ improves the figure of merit and module efficiency of $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ thermoelectrics. *Materials Today Physics*, 2025, **52**: 101697. https://doi.org/10.1016/j.mtphys.2025.101697

[188] Li J, Tan Q, Li J-F, et al. BiSbTe-based nanocomposites with high ZT: the effect of SiC nanodispersion on thermoelectric properties. *Advanced Functional Materials*, 2013, **23**: 4317–4323. https://doi.org/10.1002/adfm.201300146

[189] Zhu B, Luo Y, Wu H, et al. Enhanced thermoelectric performance in $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$/SiC composites prepared by low-temperature liquid phase sintering. *Journal of Materials Chemistry A*, 2023, **11**: 8912–8921. https://doi.org/10.1039/d2ta09850d

[190] Cheng Y, Yang J, Luo Y, et al. Enhancement of thermoelectric performance in $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ particulate composites including ferroelectric $\mathrm{BaTiO}_3$ nanodots. *ACS Applied Materials & Interfaces*, 2022, **14**: 37204–37212. https://doi.org/10.1021/acsami.2c10424

[191] Nozariasbmarz A, Vashaee D. Effect of Microwave Processing and Glass Inclusions on Thermoelectric Properties of p-type Bismuth Antimony Telluride Alloys for Wearable Applications. *Energies*, 2020, **13**: 4524. https://doi.org/10.3390/en13174524

[192] Sharief P, Madavali B, Sohn Y, et al. Reduction of Thermal Conductivity Through Complex Microstructure by Dispersion of Carbon Nanofiber in p-type Bi0.5Sb1.5Te3 Alloys. *Archives of Metallurgy and Materials*, 2021: 803-808. https://doi.org/10.24425/amm.2021.136384

[193] Zheng G, Su X, Xie H, et al. High thermoelectric performance of p-BiSbTe compounds prepared by ultra-fast thermally induced reaction. *Energy & Environmental Science*, 2017, **10**: 2638–2652. https://doi.org/10.1039/c7ee02677c

[194] Qiu J, Yan Y, Luo T, et al. 3D printing of highly textured bulk thermoelectric materials: mechanically robust BiSbTe alloys with superior performance. *Energy & Environmental Science*, 2019, **12**: 3106–3117. https://doi.org/10.1039/c9ee02044f

[195] Keshavarz M K, Vasilevskiy D, Masut R A, et al. p-type bismuth telluride-based composite thermoelectric materials produced by mechanical alloying and hot extrusion. *Journal of Electronic Materials*, 2013, **42**: 1429–1435. https://doi.org/10.1007/s11664-012-2284-2

[196] Zhu H, Deng Z, Qu Y, et al. Strong texture in nanostructured bulk $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ leads to superior thermoelectric and mechanical performance. *Journal of Materials Science & Technology*, 2025, **232**: 267–275. https://doi.org/10.1016/j.jmst.2024.12.086

[197] Zhang Q, Pan Q, Wang M, et al. Commercially scalable $(\mathrm{Bi,Sb})_2\mathrm{Te}_3$ thermoelectrics via interfacial defects evolution for advanced power generators. *Acta Materialia*, 2025, **292**: 121064. https://doi.org/10.1016/j.actamat.2025.121064

[198] Li Z, Deng T, Qiu P, et al. Plasticity of $\mathrm{Bi}_2\mathrm{Te}_3$-family thermoelectric crystals. *Nature Communications*, 2025, **16**: 5190. https://doi.org/10.1038/s41467-025-60465-2

[199] Zheng G, Su X, Li X, et al. Toward high-thermoelectric-performance large-size nanostructured BiSbTe alloys via optimization of sintering-temperature distribution. *Advanced Energy Materials*, 2016, **6**: 1600595. https://doi.org/10.1002/aenm.201600595

[200] Guo F, Sun Y, Qin H, et al. BiSbTe alloy with high thermoelectric and mechanical performance for power generation. *Scripta Materialia*, 2022, **218**: 114801. https://doi.org/10.1016/j.scriptamat.2022.114801

[201] Xie Y-K, Ramki S, Hsu H-P, et al. High-performance Bi-Sb-Te thermoelectric materials synthesized via melt spinning and spark plasma sintering for energy harvesting applications. *Energy Materials*, 2025, **5**: 500127. https://doi.org/10.20517/energymater.2025.48

[202] Linghu M, Zhao D, Ji Y, et al. Microstructure and thermoelectric performance of Bi0.5Sb1.5Te3 rapidly prepared via solid-state reaction. *Journal of Materials Science: Materials in Electronics*, 2025, **36**: 1930. https://doi.org/10.1007/s10854-025-16016-y

[203] Kim F, Kwon B, Eom Y, et al. 3D printing of shape-conformable thermoelectric materials using all-inorganic $\mathrm{Bi}_2\mathrm{Te}_3$-based inks. *Nature Energy*, 2018, **3**: 301–309. https://doi.org/10.1038/s41560-017-0071-2

[204] Pindel M, Parashchuk T, Ledwiński P, et al. Comparative PECS and LPBF processing of $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$: microstructure, texture, and thermoelectric performance. *ACS Applied Materials & Interfaces*, 2026, **18**: 60680–60693. https://doi.org/10.1021/acsami.6c14017

[205] Yang S E, Kim F, Ejaz F, et al. Composition-segmented BiSbTe thermoelectric generator fabricated by multimaterial 3D printing. *Nano Energy*, 2021, **81**: 105638. https://doi.org/10.1016/j.nanoen.2020.105638

[206] Song K, Xu G, Tanvir A N M, et al. Machine learning-assisted 3D printing of thermoelectric materials of ultrahigh performances at room temperature. *Journal of Materials Chemistry A*, 2024, **12**: 21243–21251. https://doi.org/10.1039/d4ta03062a

[207] Cao J, Tan X Y, Jia N, et al. Designing good compatibility factor in segmented $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$–GeTe thermoelectrics for high power conversion efficiency. *Nano Energy*, 2022, **96**: 107147. https://doi.org/10.1016/j.nanoen.2022.107147

[208] Li W, Poudel B, Nozariasbmarz A, et al. Bismuth telluride/half-Heusler segmented thermoelectric unicouple modules provide 12% conversion efficiency. *Advanced Energy Materials*, 2020, **10**: 2001924. https://doi.org/10.1002/aenm.202001924

[209] Liu M, Li W, Pei Y. Screening metal diffusion barriers for thermoelectric $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$. *Science China Materials*, 2024, **67**: 289–294. https://doi.org/10.1007/s40843-023-2696-1

[210] Miao L, Zhang Q, Yuan M, et al. Thermo-electric-mechanical coupling selects barrier layer for advanced bismuth telluride thermoelectric generator. *Advanced Materials*, 2025, **37**: 2503580. https://doi.org/10.1002/adma.202503580

[211] Chen J, Yu Z, Zhu J, et al. Ultra-stable phosphide barrier layer for thermoelectric bismuth telluride. *Advanced Materials*, 2026, **38**: e75713. https://doi.org/10.1002/adma.75713

[212] Hu X K, Zhang S M, Zhao F, et al. Thermoelectric device: contact interface and interface materials. *Journal of Inorganic Materials*, 2019, **34**(3): 269–278 (in Chinese). https://doi.org/10.15541/jim20180248

[213] Vikhor L M, Anatychuk L I, Gorskyi P V. Electrical resistance of metal contact to $\mathrm{Bi}_2\mathrm{Te}_3$ based thermoelectric legs. *Journal of Applied Physics*, 2019, **126**: 164503. https://doi.org/10.1063/1.5117183

[214] Nguyen Y N, Son I. Diffusion bonding at the interface of $\mathrm{Bi}_2\mathrm{Te}_3$ thermoelectric modules. *Materials Chemistry and Physics*, 2022, **292**: 126813. https://doi.org/10.1016/j.matchemphys.2022.126813

[215] Liu W, Bai S. Thermoelectric interface materials: A perspective to the challenge of thermoelectric power generation module. *Journal of Materiomics*, 2019, **5**: 321-336. https://doi.org/10.1016/j.jmat.2019.04.004

[216] Le W, Yang W, Sheng W, et al. Research Progress of Interfacial Design between Thermoelectric Materials and Electrode Materials. *ACS Applied Materials & Interfaces*, 2023, **15**: 12611-12621. https://doi.org/10.1021/acsami.2c21035

[217] Shui J, Fan X, Hu X, et al. A promising Co–P/Ni–P multi-layer barrier layer for $\mathrm{Bi}_2\mathrm{Te}_3$ based thermoelectric device. *Journal of Alloys and Compounds*, 2025, **1037**: 182056. https://doi.org/10.1016/j.jallcom.2025.182056

[218] Park S H, Kim Y, Jang H, et al. Fe–Ni–Cr diffusion barrier for high-temperature operation of $\mathrm{Bi}_2\mathrm{Te}_3$. *Journal of Alloys and Compounds*, 2023, **932**: 167537. https://doi.org/10.1016/j.jallcom.2022.167537

[219] Liu Z, Shen L, Yan J, et al. Understanding interfacial compounds induced by Ag diffusion on improving interface electrical contact resistivity between the Cu electrode and $\mathrm{Bi}_2\mathrm{Te}_3$ thin film. *Journal of Alloys and Compounds*, 2024, **1001**: 175101. https://doi.org/10.1016/j.jallcom.2024.175101
