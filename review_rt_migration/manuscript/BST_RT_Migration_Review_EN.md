# Bringing the Peak Back to Room Temperature: Four Decades of $zT(T)$ Peak Migration, Transport Re-evaluation, and Cooling Co-Design in $\mathrm{Bi}_2\mathrm{Te}_3$-Based Thermoelectrics

## Abstract

Bismuth telluride alloys—and in particular p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ (BST)—remain the sole commercially viable solid-state thermoelectric refrigerants near ambient temperature. Yet a persistent paradox defines the last two decades of research: while reported peak figures of merit ($zT_{\max}$) in bulk p-type BST have climbed from roughly 1.0 toward 2.0, the maximum cooling temperature differential ($\Delta T_{\max}$) of single-stage commercial Peltier modules operating against a $300\;\mathrm{K}$ heat sink has largely plateaued at $65\text{–}72\;\mathrm{K}$. Here we resolve this disconnect by tracing four decades (1980–2026) of $zT(T)$ peak-temperature ($T_{\max}$) migration across a Crossref-verified corpus of 377 primary studies (390 verified DOIs including 13 benchmark reviews and transport-methodology foundations), a curated quantitative database of 215 records from 201 publications (159 full-text high-confidence core entries and 103 strictly co-directional measurements), 46 deduplicated unextrapolated $zT(T)$ curves (383 extracted points across 21 publications), and 19 experimental single-stage Peltier module tests (12 near-ambient at $T_h = 298\text{–}303\;\mathrm{K}$). Our historical synthesis shows that relative to a purposively curated 1980–2007 classical baseline ($T_{\max} \approx 325\text{–}350\;\mathrm{K}$), the 2008–2017 nanostructuring and heavy-doping wave elevated median room-temperature Hall hole concentrations ($p_H$) to $2.89\text{–}3.00\times 10^{19}\;\mathrm{cm}^{-3}$ and shifted median $T_{\max}$ upward to $373.0\;\mathrm{K}$ across all three evidentiary tracks—inadvertently turning many cooling compositions into mid-temperature power-generation alloys. While cross-study correlations between $T_{\max}$ and absolute $zT_{300\;\mathrm{K}}$ attenuate to non-significance once weighted equally by study (DOI-median $\rho = -0.107$, $p = 0.388$) or restricted to strictly co-directional measurements ($\rho = -0.085$, $p = 0.577$) owing to wide heterogeneity in base quality factor, **within-study paired controls** establish two robust quantitative laws. First, among all 26 core p-BST modification pairs shifting $T_{\max}$ upward by $\ge +10\;\mathrm{K}$ (26 publications), although absolute near-RT $zT$ still increases in 19/26 cases, the relative near-RT gain lags behind the relative peak gain in **26/26 (100%)** pairs by a median of **$-12.5$ percentage points** ($+12.4\%$ vs. $+26.5\%$), persisting in **16/16** pairs ($-12.2\;\mathrm{pp}$) after excluding controls that already peaked at room temperature. Second, within-study peak shifts track carrier-concentration shifts tightly and monotonically ($\Delta\ln p_H$ vs. $\Delta T_{\max}$: $\rho = +0.694$, $p = 5.27\times 10^{-6}$, $n = 34$ in core; $\rho = +0.829$, $p = 5.50\times 10^{-7}$, $n = 24$ in strictly co-directional core), whereas strict $T(S_{\max})$-derived Goldsmid–Sharp gaps ($E_{g,\mathrm{GS}} = 0.176\;\mathrm{eV}$) show no correlation with $T_{\max}$ ($p = 0.558$). Uniform single-parabolic-band (SPB) re-evaluation further reveals that assuming the metallic Lorenz limit ($L_0 = 2.45\times 10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$) underestimates residual thermal conductivity $\kappa_{\mathrm{res}}$ by a median of $41.2\%$ relative to exact elastic $L_{\mathrm{SPB}}$ ($1.625\times 10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$), and an inelastic Lorenz stress test ($f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$) shows that $15/40$ ($37.5\%$) of elastic $\kappa_{\mathrm{res}}$-drop pairs lose sign robustness under asymmetric bounds ($25/52 = 48.1\%$ of all complete core pairs surviving). Finally, an exact harmonic p–n coupled cooling model reconciles all 12 near-ambient experimental modules within a $71.2\%\text{–}85.7\%$ midpoint retention envelope ($69.6\%\text{–}89.9\%$ across commercial $zT_n$ brackets) and demonstrates via static $300\;\mathrm{K}$ sensitivity scenarios that practical $\Delta T_{\max}$ scales jointly with near-ambient $zT_{p,\mathrm{RT}}$ and matched n-leg $zT_{n,\mathrm{RT}}$, establishing a rigorous material–metrology–device co-design framework for next-generation solid-state refrigeration.

**Keywords:** bismuth antimony telluride; thermoelectric cooling; $zT(T)$ peak migration; single-parabolic-band transport; Lorenz number sensitivity; anisotropy verification; Peltier module co-design

---

## 1. Introduction: The Paradox of Record Peak $zT$ and Stagnant Room-Temperature Cooling

Solid-state thermoelectric coolers (TECs) based on V–VI bismuth telluride alloys underpin precision thermal management across optical transceivers, diode lasers, infrared photodetectors, localized microprocessor hot spots, and compact biomedical and wearable refrigeration systems [1–4]. Unlike waste-heat thermoelectric generators (TEGs), which operate across elevated hot-side temperatures ($400\text{–}550\;\mathrm{K}$) where mid-temperature power output dominates [5,6], ambient Peltier refrigeration places strict demands on material transport between roughly $220\;\mathrm{K}$ and $320\;\mathrm{K}$ [7–9]. Because a single-stage cooler rejecting heat at $T_h \approx 300\;\mathrm{K}$ drives its cold junction down to $T_c \approx 220\text{–}240\;\mathrm{K}$, the dimensionless figure of merit $zT = S^2 \sigma T / \kappa$ (where $S$ is the Seebeck coefficient, $\sigma$ is the electrical conductivity, $T$ is the absolute temperature, and $\kappa = \kappa_e + \kappa_L + \kappa_b$ is the total thermal conductivity combining electronic, lattice, and bipolar contributions) must peak near or just above room temperature rather than in the mid-temperature regime [1,10].

Over the past four decades, however, the thermoelectric community has confronted an increasingly visible paradox. Between the late 1980s and the mid-2020s, the headline peak figure of merit ($zT_{\max}$) reported for bulk p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ (BST) rose from $\sim 0.9\text{–}1.1$ in classical zone-melted (ZM) ingots [11–13] to $1.4\text{–}1.5$ in first-generation ball-milled nanocomposites [14–16] and eventually to $1.8\text{–}2.0$ in dislocation-engineered, phase-segregated, and supergravity-solidified bulks [17–19]. Yet over the exact same period, the maximum cooling temperature differential ($\Delta T_{\max}$) of single-stage commercial Peltier modules operating at $T_h = 300\;\mathrm{K}$ remained stubbornly anchored around $65\text{–}72\;\mathrm{K}$, with only rare laboratory modules exceeding $80\;\mathrm{K}$ [8,17,20–22].

A major, under-appreciated origin of this stagnation is the systematic **migration of the $zT(T)$ peak temperature ($T_{\max}$)** away from room temperature during the post-2008 race for record $zT_{\max}$. In narrow-gap ($\sim 0.13\text{–}0.18\;\mathrm{eV}$) bismuth telluride alloys, thermally excited minority electrons degrade $S$ and trigger bipolar thermal conduction ($\kappa_b$) above $320\text{–}360\;\mathrm{K}$ [3,23,24]. Many post-2008 strategies—high-energy mechanical alloying, heavy acceptor doping, tellurium-deficient twinning, and oxidative grain-boundary processing—suppressed mid-temperature bipolar losses by pushing the room-temperature hole concentration ($p_H$) above $3\text{–}6\times 10^{19}\;\mathrm{cm}^{-3}$ [14,25–28]. While elevating carrier degeneracy reliably boosts $zT$ at $380\text{–}470\;\mathrm{K}$, it simultaneously depresses the room-temperature Seebeck coefficient and inflates electronic thermal conductivity ($\kappa_e$), eroding $zT$ right where Peltier coolers operate. Compounding this physical shift are pervasive metrological and analytical biases: cross-axis anisotropy mismatches in rhombohedral $R\bar{3}m$ specimens [29–32], left-boundary censoring from measurements starting at $300\;\mathrm{K}$ rather than cryogenic temperatures [33,34], non-uniform Lorenz number assumptions in thermal conductivity partitioning [35,36], and multi-dose selection bias against shared controls.

Existing high-impact reviews of $\mathrm{Bi}_2\mathrm{Te}_3$-based thermoelectrics have comprehensively covered synthesis routes, defect chemistry, nanocomposite microstructures, band engineering, and power-generation module design [2–5,37–40]. However, none has systematically tracked the four-decade trajectory of $T_{\max}$ migration across stratified credibility tiers, subjected reported $\kappa_L$ reductions to inelastic Lorenz sensitivity bounds, or linked peak-temperature placement directly to self-consistent p–n coupled Peltier cooling limits (**Table 1**).

**Table 1. Scope and methodological positioning of this review relative to landmark $\mathrm{Bi}_2\mathrm{Te}_3$-based thermoelectric reviews.**

| Review (Year) | Primary Focus & Scope | Historical Span & Quantitative Corpus | Anisotropy & Boundary-Censoring Audit | Uniform SPB & Inelastic Lorenz Audit | p–n Coupled Cooling Validation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Hong et al. (2018) [37] | Fundamental defect physics, band structure, and nanostructuring of $\mathrm{Bi}_2\mathrm{Te}_3$ alloys | Narrative synthesis (~2000–2018) | Qualitative warning on texture anisotropy | Qualitative SPB discussion | Brief device overview |
| Witting et al. (2019, 2020) [3,38] | Comprehensive p-type BST and n-type BTS band modeling & Pisarenko benchmarks | Multi-decade property compilations | Highlights crystallographic anisotropy in single crystals & polycrystals | Two-band & SPB modeling (elastic $L_{\mathrm{SPB}}$) | Material-centric ($zT$ & power factor) |
| Pei et al. (2020) [2] | Applied $\mathrm{Bi}_2\mathrm{Te}_3$ bulk processing, mechanical strength, and TEG/TEC engineering | Focus on 2008–2020 applied advances | Discusses texturing & hot deformation | Standard $\kappa_L$ reporting | Qualitative module survey |
| Shi et al. (2022) [4] | Comprehensive classification of p-type $\mathrm{Bi}_2\mathrm{Te}_3$-based modification strategies | 2008–2022 literature summary | Mentions measurement direction sporadically | Literature-reported values | Qualitative TEG/TEC summary |
| Zhuang et al. (2025) [39] | Nanocomposite & second-phase interface engineering in $\mathrm{Bi}_2\mathrm{Te}_3$ alloys | 2010–2024 nanocomposite studies | Not stratified quantitatively | Literature-reported $\kappa_L$ | Focus on material $zT$ & mechanical properties |
| Wong et al. (2025) [5] | $\mathrm{Bi}_2\mathrm{Te}_3$-based thermoelectric generators (synthesis, doping, module integration) | Recent TEG-oriented survey | Discusses leg orientation in TEGs | Literature-reported values | Power generation ($\eta$) focus |
| Kumari et al. (2025) [40] | Reference compositions and reproducibility benchmarks for p- and n-type $\mathrm{Bi}_2\mathrm{Te}_3$ | Experimental inter-laboratory benchmark | Controlled co-directional lab characterization | Standard elastic SPB analysis | Reference material focus |
| **This Review (2026)** | **Four-decade $T_{\max}$ peak migration toward room temperature, transport re-evaluation, and Peltier cooling co-design** | **1980–2026; 377 primary studies (390 verified DOIs; 340 cited), 215 quantitative records, 46 curves (383 extracted pts)** | **Three-track stratification (Full / Core / Strict Co-Dir), dual-side $\pm 5\%$ closure, explicit peak-topology & censoring audit** | **Exact Fermi-Dirac $L_{\mathrm{SPB}}$, $\mu_W$, $B_{\mathrm{SPB}}$, strict $T(S_{\max})$ $E_{g,\mathrm{GS}}$, and inelastic $f \in [0.70, 1.00]$ stress test** | **19 experimental module tests (12 near-ambient) + 24 static $300\;\mathrm{K}$ exact harmonic p–n cooling sensitivity scenarios** |

To place the peak-migration narrative on a reproducible, audit-ready footing, we compiled a Crossref- and OpenAlex-verified corpus of 377 primary bulk and device publications spanning 1980–2026 (390 total verified DOIs when including 13 benchmark reviews and transport-methodology foundations), with broad multi-publisher coverage spanning Elsevier, Wiley, Springer Nature, ACS, AIP, RSC, IEEE, AAAS, IOP, and MDPI; of these 390 verified records, 340 unique publications are cited directly in this review, while all remaining screening, background, and abstract-only quantitative records are mapped transparently in the Supplementary Information and accompanying datasets. From the primary corpus, we extracted 215 structured quantitative records across 201 unique publications—comprising 190 p-type BST primary records, 19 n-type $\mathrm{Bi}_2\mathrm{Te}_{3-x}\mathrm{Se}_x$ (n-BTS) companion records, and 6 classical binary $\mathrm{Bi}_2\mathrm{Te}_3$ baselines—and applied strict evidentiary criteria: full-text verification (isolating 50 abstract-only or secondary records from core analyses), dual-side $\pm 5\%$ algebraic closure ($zT_{\mathrm{calc}} = S^2\sigma T/\kappa$), explicit anisotropy classification, and verified peak-topology tagging. This yields a high-confidence full-text core of 159 records (145 p-BST) and a strictly co-directional core of 103 records (93 p-BST).

Guided by this unified dataset, the review unfolds along a continuous physical arc: **Section 2** reconstructs the purposively curated 1980–2007 historical lineage of single crystals, directional solidification, and early powder metallurgy; **Section 3** dissects the 2008–2017 high-$zT_{\max}$ surge, the resulting peak right-shift, and the paired-control mechanics of room-temperature gain lag; **Section 4** establishes credible characterization boundaries through anisotropy, explicit peak-topology, SPB/inelastic Lorenz stress-test, and Pisarenko re-evaluations; **Section 5** examines four major 2018–2026 physical paradigms for elevating near-room-temperature $zT_{300\;\mathrm{K}}$ and pulling $T_{\max}$ back alongside n-type matching advances; **Section 6** translates material $zT_{\mathrm{RT}}$ into single-stage cooling $\Delta T_{\max}$ through exact harmonic p–n coupled modeling and interface reliability analysis; and **Section 7** defines an actionable material–metrology–device co-design and minimum reporting framework for next-generation ambient refrigeration.

---

## 2. Historical Evolution (1980–2007): The Room-Temperature Baseline of Single Crystals and Early Powder Metallurgy

### 2.1 Crystal Structure, Intrinsic Antisite Defects, and the Classical Cooling Baseline (1980–1999)

The near-room-temperature thermoelectric dominance of $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ originates from its layered tetradymite crystal structure (rhombohedral space group $R\bar{3}m$), built from covalently bonded quintuple slabs stacked along the trigonal $c$-axis in the sequence $\mathrm{Te}^{(1)}\text{–}\mathrm{Bi/Sb}\text{–}\mathrm{Te}^{(2)}\text{–}\mathrm{Bi/Sb}\text{–}\mathrm{Te}^{(1)}$ and coupled across adjacent $\mathrm{Te}^{(1)}\text{–}\mathrm{Te}^{(1)}$ planes by weak van der Waals interactions [3,37,41]. This layered bonding creates pronounced transport anisotropy—charge carrier mobility along the basal $ab$-plane is roughly two to four times higher than along the $c$-axis, while the basal lattice thermal conductivity is also higher [11,29,30,42]—and gives rise to a narrow indirect band gap ($E_g \approx 0.13\text{–}0.18\;\mathrm{eV}$) with six-valley valence and conduction extrema ($N_v = 6$) favorable for a high density-of-states effective mass $m_d^*$ without severe mobility collapse [3,43].

Equally decisive for peak-temperature positioning is intrinsic point-defect chemistry. In $\mathrm{Sb}_2\mathrm{Te}_3$-rich solid solutions, the small electronegativity and atomic-radius difference between Sb and Te yields a remarkably low formation energy for negatively charged antisite defects ($\mathrm{Sb}_{\mathrm{Te}}'$ and $\mathrm{Bi}_{\mathrm{Te}}'$), whereas Te evaporation during melting generates doubly ionized tellurium vacancies ($\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$) that can subsequently interact with cation antisites [3,12]. Using charge-balanced Kröger–Vink notation, stoichiometric deviation and antisite generation in p-type BST obey:

$$\mathrm{Sb}_{\mathrm{Sb}}^{\times} + \mathrm{V}_{\mathrm{Te}}^{\bullet\bullet} \rightleftharpoons \mathrm{Sb}_{\mathrm{Te}}' + \mathrm{V}_{\mathrm{Sb}}''' + 6h^{\bullet}$$

$$\mathrm{Te}_{\mathrm{Te}}^{\times} \rightleftharpoons \mathrm{Te}(g)\uparrow + \mathrm{V}_{\mathrm{Te}}^{\bullet\bullet} + 2e'$$

In undoped, Sb-rich crystals grown near stoichiometric composition, the dominance of $\mathrm{Sb}_{\mathrm{Te}}'$ acceptors naturally produces high p-type hole concentrations ($p_H \gtrsim 4\text{–}10\times 10^{19}\;\mathrm{cm}^{-3}$), pushing $zT$ well below its optimum at $300\;\mathrm{K}$ [12,13]. During the 1980s and 1990s, crystal growers solved this problem through three classical levers tailored explicitly for room-temperature Peltier cooling:

1. **Bi:Sb alloy ratio tuning**: Increasing the $\mathrm{Bi}_2\mathrm{Te}_3$ fraction toward the classic cooling composition $(\mathrm{Bi}_2\mathrm{Te}_3)_{0.25}(\mathrm{Sb}_2\mathrm{Te}_3)_{0.75}$ ($\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$) raises the antisite formation energy relative to pure $\mathrm{Sb}_2\mathrm{Te}_3$, simultaneously reducing $p_H$ into the optimal ambient range and maximizing mass-fluctuation alloy phonon scattering [11,12,44–46].
2. **Excess Te (and minor Se) compensation**: Adding $2\text{–}4\;\mathrm{wt\%}$ excess Te during Bridgman or zone-melting (ZM) growth suppresses $\mathrm{V}_{\mathrm{Te}}^{\bullet\bullet}$ formation and drives the antisite equilibrium backward, lowering $p_H$ toward the ambient optimum and stabilizing basal-plane $zT_{300\;\mathrm{K}} \approx 0.9\text{–}1.1$ [47–51]. Conversely, extrinsic acceptors such as Pb or Ge in $\mathrm{Bi}_2\mathrm{Te}_3$/$\mathrm{Sb}_2\mathrm{Te}_3$ crystals were already recognized by the mid-1980s to push degeneracy upward [52], while sub-ambient Peltier studies established the low-temperature frontier [53–56].
3. **Mechanical pulverization, the donor-like effect, and competing oxidation pathways**: Because unidirectionally solidified ingots cleave readily along $(00l)$ basal planes, early powder metallurgy (cold pressing, hot pressing, and hot extrusion) was introduced in the 1990s to refine grains and improve fracture resistance [57–66]. Classical defect models attributed carrier shifts after heavy grinding and plastic shear to non-basal dislocations and mechanically generated Te vacancies via the **donor-like effect** [13,67,68]:

$$\mathrm{V}_{\mathrm{Bi/Sb}}''' + \mathrm{Sb}_{\mathrm{Te}}' \longrightarrow \mathrm{Sb}_{\mathrm{Bi/Sb}}^{\times} + \mathrm{V}_{\mathrm{Te}}^{\bullet\bullet} + 6e'$$

At the same time, recent controlled-atmosphere experiments have challenged a purely mechanical-vacancy attribution: Liu et al. (2025) [69] demonstrated in bismuth telluride alloys that **ambient oxygen adsorption and surface oxidation** during air-exposed powder handling can play a comparable or even dominant role relative to deformation-induced vacancies in shifting carrier density, underscoring why milling atmosphere and thermal history must be co-controlled alongside strain.

In p-type BST, net donor compensation of native antisite holes shifts $T_{\max}$ downward toward room temperature. **Fig. 1** synthesizes this coupled crystal–defect–transport framework: the layered $R\bar{3}m$ quintuple-slab lattice establishes strong basal-to-$c$-axis anisotropy (where the macroscopic pressing direction approximates the $c$-axis only under strong crystallographic texture, **Fig. 1a**), competing intrinsic antisite, Bi:Sb/excess-Te, and shear/atmosphere pathways steer net room-temperature hole concentration $p_H$ (**Fig. 1b**), and the qualitative balance between electronic degeneracy and minority-carrier bipolar onset governs whether $zT(T)$ peaks inside the near-room-temperature cooling band or drifts into the mid-temperature generation regime (**Fig. 1c**). This physical picture provides the lens through which four decades of historical peak migration can be quantitatively decoded.

![Crystal structure anisotropy, defect chemistry levers, and degeneracy-driven zT peak migration physics](../figures/Fig1_Crystal_Defects_Migration_Physics.png)

**Figure 1. Physical mechanism of $zT(T)$ peak-temperature migration in layered $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$.** **(a)** Schematic cross-section of the rhombohedral $R\bar{3}m$ crystal structure comprising covalently bonded $\mathrm{Te}^{(1)}\text{–}\mathrm{Bi/Sb}\text{–}\mathrm{Te}^{(2)}\text{–}\mathrm{Bi/Sb}\text{–}\mathrm{Te}^{(1)}$ quintuple layers separated by weak $\mathrm{Te}^{(1)}\text{–}\mathrm{Te}^{(1)}$ van der Waals gaps, illustrating the pronounced basal-plane ($ab$, approximating $\perp$ pressing axis only in strongly textured polycrystals) versus cross-plane ($c$, approximating $\parallel$ pressing axis under strong texture) transport anisotropy ($\sigma_{ab}/\sigma_c \approx 2\text{–}4$, $\kappa_{ab}/\kappa_c \approx 1.5\text{–}2.5$). **(b)** Charge-, mass-, and site-balanced Kröger–Vink point-defect pathways governing net room-temperature hole concentration $p_H$: intrinsic $\mathrm{Sb}_{\mathrm{Te}}'$ antisite acceptors (driving over-doping and upward $T_{\max}$ drift), Bi:Sb stoichiometry and excess-Te antisite suppression (lowering net $p_H$), and mechanical shear donor-like electrons alongside competing air/$\mathrm{O}_2$ surface-oxidation effects. **(c)** Qualitative mechanism schematic (illustrative profiles, not a quantitative fit; see **Fig. 5** for empirical scaling) showing how increasing $p_H$ delays bipolar onset and shifts $T_{\max}$ rightward at the cost of ambient $S$ and $\kappa_e$, while higher $\mu_W/\kappa_L$ ($B_{\mathrm{SPB}}$) lifts the overall $zT(T)$ envelope vertically.

A landmark demonstration from this era is the $150\text{–}400\;\mathrm{K}$ continuous Harman-method investigation by Navrátil et al. (1996) [13]: converting their published $Z(T)$ profiles consistently via $zT = ZT$, their melt-grown $\mathrm{Sb}_{1.51}\mathrm{Bi}_{0.49}\mathrm{Te}_3$ ingot was over-doped with holes and climbed monotonically to a right-boundary maximum at $380\;\mathrm{K}$ ($zT = 0.714$, $zT_{300\;\mathrm{K}} = 0.546$), whereas cold-pressing sieved $130\text{–}300\;\mu\mathrm{m}$ powder compensated excess holes via the donor-like effect, creating a broad near-ambient plateau across **$325\text{–}350\;\mathrm{K}$** ($zT_{\max} = 0.982$, $zT_{300\;\mathrm{K}} = 0.936$, $R_{\mathrm{RT}} = 0.954$). Across all 10 purposively curated 1980–1999 p-BST records—comprising Navrátil's sole continuous-temperature benchmark plus 9 classical $300\;\mathrm{K}$ single-point measurements from Bridgman, ZM, hot-pressed, and hot-extruded materials [11,12,45,60,70–74]—room-temperature $zT_{300\;\mathrm{K}}$ settled at a median of $0.806$ (full database) and $0.775$ (high-confidence core), defining a sparse but physically informative historical starting line before bulk nanostructuring. Additional late-1990s studies examined micro-scale diffusion barriers, trace Ag chemistry, and radiation tolerance in layered crystals [75–77].

### 2.2 Early Nanostructuring, SPS, and Deformation Processing (2000–2007)

Between 2000 and 2007, two parallel currents reshaped BST research. On one side, low-dimensional thin-film and superlattice demonstrations—most famously phonon-blocking, electron-transmitting $\mathrm{Bi}_2\mathrm{Te}_3/\mathrm{Sb}_2\mathrm{Te}_3$ superlattices [78–81] and flash-evaporated, pulsed-laser, or wet-chemical nanostructures [82–89]—ignited hope that nanoscale interfaces could decouple phonons from electrons in bulk solids. On the other side, bulk processing transitioned rapidly from slow directional solidification [90–96] toward spark plasma sintering (SPS), rapid mechanical alloying (MA), melt spinning (MS), and severe plastic deformation such as hot extrusion and equal-channel angular extrusion (ECAE) [97–114].

Crucially, the 2000–2007 bulk literature already demonstrated the exact electronic lever controlling $T_{\max}$. In their classic compositional map of zone-melted $(\mathrm{Bi}_2\mathrm{Te}_3)_x(\mathrm{Sb}_2\mathrm{Te}_3)_{1-x}$ crystals, Jiang et al. (2005) [96] showed explicitly that increasing the $\mathrm{Bi}_2\mathrm{Te}_3$ content from $x = 0.16$ to $x = 0.24$ with $3\;\mathrm{wt\%}$ excess Te reduced the hole concentration into the $10^{19}\;\mathrm{cm}^{-3}$ range, pulling $T_{\max}$ leftward from $375\text{–}400\;\mathrm{K}$ down to $350\;\mathrm{K}$ while lifting $zT_{300\;\mathrm{K}}$ from $0.78$ to $1.00$ ($zT_{\max} = 1.14$). Similarly, early Te-compensated hot-extruded and melt-spun/SPS bulks preserved strong $(00l)$ basal alignment or nanoscale lamellar architectures while keeping $T_{\max}$ near $300\text{–}350\;\mathrm{K}$ [98,100,113,115–117], whereas early pseudobinary alloying with $\mathrm{Ga}_2\mathrm{Te}_3$, $\mathrm{Cu}_4\mathrm{Te}_3$, or Ag-Sb-Te began to hint at higher-temperature peaks ($380\text{–}474\;\mathrm{K}$) whenever doping raised carrier density [118–123]. Complementary efforts in this period explored pressure tuning, powder mixing, thick-film centrifugal deposition, and early Peltier modeling [124–131].

Across all three evidentiary tracks (full database, high-confidence core, and strictly co-directional subset), the 2000–2007 p-BST median $T_{\max}$ stood uniformly at **$350.0\;\mathrm{K}$** ($n = 7$ full / $5$ core across $3$ DOIs), with a core median $zT_{\max} = 1.10$, $zT_{300\;\mathrm{K}} = 1.00$, and room-temperature retention $R_{\mathrm{RT}} = 0.877$ (**Fig. 2**). Because continuous-$T$ sweeps and Hall measurements were far sparser in pre-2008 publications—all four 2000–2007 Hall $p_H$ entries (median $0.93\times 10^{19}\;\mathrm{cm}^{-3}$) derive from two zone-melting studies by Jiang et al.—the 1980–2007 cohort should be read as a **purposively selected historical lineage and early baseline** rather than a statistically uniform population sample. Even with that caveat, these early benchmarks clearly establish the classical near-ambient cooling starting line before the post-2008 nanostructuring surge.

![Four-decade historical trajectory of zT(T) peak migration in p-type Bi_xSb_{2-x}Te_3](../figures/Fig2_Historical_Peak_Migration.png)

**Figure 2. Four-decade historical evolution of $zT(T)$ peak migration in p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ (1980–2026).** **(a)** Chronological scatter of peak temperature $T_{\max}$ across 166 p-BST records with reported temperature sweeps, explicitly distinguishing verified interior maxima ($n = 66$, circles colored by $zT_{\max}$), verified left-boundary curves starting at $T_{\mathrm{start}} \ge 295\;\mathrm{K}$ ($n = 12$, triangles), plateau/right-boundary records ($n = 4$, squares), and records with unreported $T_{\mathrm{start}}$ ($n = 84$, hollow gray circles, never guessed as interior or censored). Representative milestones are labeled (asterisks on Xu 2016* and Xie 2009* mark abstract-only records excluded from the core; dagger on Shen 2010† marks cross-axis characterization). Shaded bands denote the near-RT cooling window ($290\text{–}325\;\mathrm{K}$) and mid-temperature zone ($370\text{–}455\;\mathrm{K}$). **(b)** Three-track era stratification comparing the full p-BST database, high-confidence full-text core, and strictly co-directional subset; `1980–2007` is shown as individual scatter points with median bars to reflect the sparse purposive early baseline (`1980–1999`: 1 continuous curve + 9 RT points; `2000–2007`: 5 core entries across 3 DOIs), contrasting with the uniform $373.0\;\mathrm{K}$ median in `2008–2017` and inclusion-sensitive bifurcation in `2018–2026` ($363.0\;\mathrm{K}$ full/core vs. $373.0\;\mathrm{K}$ strictly co-directional). **(c)** Era medians and IQRs of $zT_{\max}$ versus $zT_{300\;\mathrm{K}}$ within the high-confidence p-BST core, illustrating how post-2008 peak elevation widened the gap between $zT_{\max}$ and ambient $zT_{300\;\mathrm{K}}$.


---

## 3. The High-$zT_{\max}$ Wave and Peak Right-Shift (2008–2017): Why Pushing $zT_{\max}$ Often Leaves Room Temperature Behind

### 3.1 The Post-2008 Nanostructuring Boom and Systematic Upward Drift of $T_{\max}$

The year 2008 marked a watershed in bulk thermoelectrics. Poudel et al. [14] demonstrated that high-energy ball milling of commercial p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ ingots followed by DC hot pressing created a dense, nearly isotropic nanocrystalline microstructure rich in nanograins and Sb-rich nanoprecipitates, lifting peak $zT_{\max}$ from $1.02$ in the zone-melted reference ingot to $1.40$. Within months, Ma et al. [15] reproduced $zT_{\max} = 1.30$ directly from elemental powders, and Lan et al. [132] resolved the atomic-scale grain-boundary and precipitate architecture responsible for broadband phonon scattering. Yet a critical thermal detail in both 2008 milestones attracted far less attention than their headline $zT_{\max}$: relative to the zone-melted commercial ingot peaking at $323\;\mathrm{K}$ ($zT_{298\;\mathrm{K}} = 1.00$), the ball-milled nanocrystalline bulks shifted $T_{\max}$ upward by **$+50\;\mathrm{K}$ to $373\;\mathrm{K}$** ($T(S_{\max}) = 448\;\mathrm{K}$), where room-temperature $zT_{298\;\mathrm{K}}$ rose more modestly to $1.20$ (Poudel) and $1.15$ (Ma) [14,15].

Over the ensuing decade (2008–2017), an extraordinary wave of bulk nanostructuring and defect-engineering studies scaled this paradigm across ball milling [133–140], melt spinning followed by SPS [141–147], wet-chemical and polyol nanocrystal consolidation [148–155], and oxide, carbide, chalcogenide, or nanocarbon composite dispersions [156–174]. Simultaneously, heavy acceptor doping (Pb, Cu, excess Sb, or Te evaporation annealing) and explicit mid-temperature bipolar-suppression strategies pushed $T_{\max}$ even further into the $400\text{–}500\;\mathrm{K}$ regime [25,26,175–182]. Although a distinct minority of 2008–2017 studies—including melt-spun nanocomposites [16,183], hot-forged or hot-deformed bulks [33,184,185], liquid-phase-compacted dislocation arrays [17,186], magnetic-field solidification [187], and tailored doping/energy-filtering systems [188–192]—retained peaks near $300\text{–}330\;\mathrm{K}$, the aggregate statistical shift across the field was unmistakable.

Representative 2008–2017 microstructures (**Fig. 3**) illustrate the physical diversity of this multiscale phonon-scattering era: ball-milled nanograins and coherent/incoherent nanoprecipitates (**Fig. 3a**), hot-forging-induced in-situ nanodomains (**Fig. 3b**, noting the cross-axis electrical/thermal characterization discussed in Section 4.3), liquid-phase-compacted eutectic phase behavior and the schematic formation of grain-boundary dislocation arrays (**Fig. 3c**), and microwave-assisted solvothermal nanoplate synthesis with expanded-graphene consolidation (**Fig. 3d**, representing a wet-chemical composite route distinct from melt-ingot ball milling). While each architecture targeted broadband suppression of lattice thermal conductivity $\kappa_L$, their differing impacts on antisite stoichiometry, Te loss, and carrier density produced sharply divergent peak temperatures.

![Representative 2008-2017 multiscale phonon scattering and nanostructuring microstructures](../figures/Fig3_Nanostructuring_Phonon_Scattering_Overview.png)

**Figure 3. Representative 2008–2017 multiscale phonon-scattering and nanostructuring architectures in p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$.** **(a)** Low- and high-resolution TEM images of ball-milled and hot-pressed nanocrystalline BST showing randomly oriented nanograins, clean boundaries, and Sb-rich/Te nanoprecipitates. Adapted from Ref. [14] (permission pending prior to final publication). **(b)** HRTEM microstructures of hot-forged BST revealing dynamic-recrystallization-induced in-situ nanoinclusions and fine nanograins (*cross-axis measurement caveat audited in Section 4.3). Adapted from Ref. [33] (permission pending prior to final publication). **(c)** Eutectic $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3\text{–}\mathrm{Te}$ phase diagram, melt-spun Te-excess SEM micrograph, and schematic formation mechanism of dense grain-boundary dislocation arrays via expelled liquid Te during liquid-phase compaction (original Fig. 3 schematic/SEM, not a direct TEM dislocation micrograph). Adapted from Ref. [17] (permission pending prior to final publication). **(d)** Microwave-assisted solvothermal synthesis of $\mathrm{Bi}_2\mathrm{Te}_3/\mathrm{Sb}_2\mathrm{Te}_3$ nanoplates and expanded-graphene composite consolidation (original Fig. 1). Adapted from Ref. [164] (permission pending prior to final publication).

Across all three evidentiary tracks in our curated database (**Table 2**, **Fig. 2b**), the p-BST median $T_{\max}$ rose from **$350.0\;\mathrm{K}$** in the sparse `2000–2007` baseline to **$373.0\;\mathrm{K}$** in `2008–2017` (full IQR $321\text{–}390\;\mathrm{K}$; core IQR $336\text{–}398\;\mathrm{K}$), accompanied by high room-temperature Hall hole concentrations centering at **$2.89\text{–}3.00\times 10^{19}\;\mathrm{cm}^{-3}$** (substantially above the four 2000–2007 zone-melted Hall benchmarks near $0.93\times 10^{19}\;\mathrm{cm}^{-3}$, though early Hall sparsity precludes extrapolating an industry-wide multiple). Simultaneously, paired control-to-modified shifts ($\Delta T_{\max} = T_{\max,\mathrm{mod}} - T_{\max,\mathrm{ctrl}}$) during 2008–2017 exhibited a strong upward median drift of **$+40.0\;\mathrm{K}$** in the full database and **$+50.0\;\mathrm{K}$** in both the high-confidence and strictly co-directional cores. Additional 2008–2017 efforts explored printed/flexible films, van der Waals epitaxy, and mechanical reliability [193–203].

**Table 2. Three-track historical evolution (1980–2026) and pure paired-shift stratification of p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$.**

| Cohort / Stratification | Evidentiary Track | Records ($N$) | Median $T_{\max}$ (IQR) (K) | Median $zT_{\max}$ | Median $zT_{300\;\mathrm{K}}$ | Median $R_{\mathrm{RT}}$ | Median $p_H(300\;\mathrm{K})$ ($10^{19}\;\mathrm{cm}^{-3}$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1980–1999** *(purposive baseline)* | Full / Core / Co-Dir | 10 / 5 / 4 | 325.0* ($n=1$ plateau) | 0.98 / 0.98 / — | 0.806 / 0.775 / 0.746 | 0.954 | — |
| **2000–2007** *(purposive baseline)* | Full / Core / Co-Dir | 10 / 5 / 5 | **350.0** / **350.0** / **350.0** | 1.12 / 1.10 / 1.10 | 1.00 / 1.00 / 1.00 | 0.914 / 0.877 / 0.877 | 0.93† ($n=4$) |
| **2008–2017** *(nanostructuring)* | Full / Core / Co-Dir | 50 / 32 / 19 | **373.0** (321–390) / **373.0** / **373.0** | 1.30 / 1.24 / 1.24 | 1.20 / 1.17 / 1.17 | 0.957 / 0.940 / 0.904 | 2.95 / 2.89 / 3.00 |
| **2018–2026** *(bifurcation)* | Full / Core / Co-Dir | 120 / 103 / 65 | **363.0** (348–381) / **363.0** / **373.0** | 1.27 / 1.26 / 1.29 | 1.07 / 1.08 / 1.12 | 0.904 / 0.908 / 0.880 | 2.79 / 2.75 / 2.75 |
| **Paired Right-Shift ($\Delta T_{\max} \ge +10\;\mathrm{K}$)** | Core p-BST (33 DOIs) | 33 | **375.0** (IQR 363–400) | 1.31 | 1.15 ($n=26$) | **0.871** | 2.90 ($n=21$) |
| **Paired Near-Zero ($|\Delta T_{\max}| < 10\;\mathrm{K}$)** | Core p-BST (28 DOIs) | 31 | **350.0** (IQR 325–368) | 1.22 | 1.09 ($n=25$) | **0.925** | 2.06 ($n=18$) |
| **Paired Left-Shift ($\Delta T_{\max} \le -10\;\mathrm{K}$)** | Core p-BST (14 DOIs) | 16 | **334.0** (IQR 307–354) | 1.13 | 1.00 ($n=16$) | **0.945** | 2.95 ($n=7$) |

*\*In 1980–1999, Navrátil et al. (1996) provides the sole continuous $150\text{–}400\;\mathrm{K}$ curve (a $325\text{–}350\;\mathrm{K}$ plateau with $zT_{\max} = 0.982$, $zT_{300\;\mathrm{K}} = 0.936$), alongside 9 classical single-point $300\;\mathrm{K}$ baselines. †All four 2000–2007 Hall $p_H$ records originate from two zone-melting papers by Jiang et al. Paired shift groups (bottom three rows) are classified purely by within-study $\Delta T_{\max}$ without mixing gain conditions.*

### 3.2 Within-Study Paired Gain Deficit, Cross-Study Sensitivity, and Screening-Window Rank Shifts

Why did pushing $zT_{\max}$ upward often leave room-temperature cooling behind? Evaluating the curated dataset across both **within-study paired controls** and **cross-study sensitivity checks** yields a far cleaner and more disciplined diagnosis than naive cross-study regressions alone (**Fig. 4a–b**).

**Primary quantitative pillar — within-study paired gain asymmetry (Fig. 4a):** Across all 66 complete high-confidence p-BST modification pairs (58 publications) reporting both near-RT and peak $zT$ for modified and control specimens, absolute near-RT $zT$ rose in 56/66 cases (flat in 1, fell in 9), and the aggregate geometric-mean RT gain ($+23.5\%$) versus peak gain ($+26.9\%$) shows no overall divergence (two-sided Wilcoxon $p = 0.175$) because left-, zero-, and right-shifted modifications cancel when pooled. Stratifying cleanly by **pure within-study peak shift $\Delta T_{\max}$** (with zero gain-based grouping circularity) immediately reveals a striking monotonic asymmetry:

- **Right-shifted pairs ($\Delta T_{\max} \ge +10\;\mathrm{K}$, $n = 26$ pairs across 26 unique DOIs)**: Although absolute near-RT $zT$ still improved in **19/26** cases (flat in 1, declined in 6; only 4 paired a higher peak with lower RT $zT$), **near-RT relative gain fell strictly behind peak relative gain in 26/26 (100%) pairs**—median near-RT gain **$+12.4\%$** versus median peak gain **$+26.5\%$**, for a median paired deficit of **$-12.5$ percentage points** (pp).
- **Robustness against boundary-control, plateau, axis, and threshold artifacts**: Because 10 of those 26 controls already peaked at room temperature ($zT_{\max,\mathrm{ctrl}} = zT_{\mathrm{RT,ctrl}}$), any right-shift mathematically forces $R_{\mathrm{RT,mod}} < R_{\mathrm{RT,ctrl}}$; yet **excluding all 10 RT-peaked controls leaves 16/16 (16 DOIs) still showing RT gain strictly trailing peak gain** (median $+15.1\%$ vs. $+27.0\%$, median difference **$-12.2\;\mathrm{pp}$**). Excluding the plateau entry of Kumari et al. (2025) [40] yields 25/25 ($-12.5\;\mathrm{pp}$; 15/15 and $-12.5\;\mathrm{pp}$ excluding both), restricting to strictly co-directional pairs measured within $T_{\mathrm{rt}} \in [295, 305]\;\mathrm{K}$ yields 16/16 ($-15.5\;\mathrm{pp}$), and raising the shift threshold to $\ge +25\;\mathrm{K}$ (23/23, $-12.5\;\mathrm{pp}$) or $\ge +50\;\mathrm{K}$ (17/17, $-13.8\;\mathrm{pp}$) leaves the deficit unchanged.
- **Near-zero and left-shifted pairs**: Near-zero-shift modifications ($|\Delta T_{\max}| < 10\;\mathrm{K}$, $n = 25$ pairs, 22 DOIs) deliver virtually identical RT ($+21.5\%$) and peak ($+22.0\%$) relative gains (median difference $+0.6\;\mathrm{pp}$), whereas left-shifted pairs ($\Delta T_{\max} \le -10\;\mathrm{K}$, $n = 15$ pairs, 13 DOIs) invert the balance in **14/15** cases, delivering **$+28.2\%$** median near-RT gain versus **$+15.4\%$** peak gain (median advantage **$+9.5\;\mathrm{pp}$**).

**Honest cross-study sensitivity analysis (Fig. 4b):** In cross-study compilations, $T_{\max}$ confers **no statistical advantage in achievable peak $zT_{\max}$** ($\rho = +0.039$, $p = 0.659$, $n = 129$, 120 DOIs). While $T_{\max}$ correlates steeply and negatively with the room-temperature fraction $R_{\mathrm{RT}} = zT_{\mathrm{RT}}/zT_{\max}$ ($\rho = -0.838$, $p = 3.72\times 10^{-21}$, $n = 76$), we emphasize that $R_{\mathrm{RT}}$ is a curve-shape retention descriptor (mechanically anchored at unity whenever $T_{\max} = T_{\mathrm{RT}}$) rather than independent causal proof. Crucially, for **absolute room-temperature $zT_{300\;\mathrm{K}}$**, the weak negative record-level trend in the p-BST core ($\rho = -0.219$, $p = 0.058$, $n = 76$, 67 DOIs) **attenuates to statistical non-significance** under equal weighting by publication (DOI-median $\rho = -0.107$, $p = 0.388$, 67 DOIs; 5,000-resample DOI cluster-bootstrap 95% CI $[-0.449, +0.072]$), under strict co-directional filtering ($\rho = -0.085$, $p = 0.577$, $n = 46$, 42 DOIs), and under strict co-directional plus $\pm 5\%$ closure ($\rho = +0.033$, $p = 0.845$, $n = 37$, 36 DOIs). This cross-study null result makes complete physical sense: different laboratories operate at vastly different base quality factors $B_{\mathrm{SPB}}$, so ultra-high-$B$ right-shifted materials (such as Zhou 2025 at $375\;\mathrm{K}$ or Shin 2018 at $396\;\mathrm{K}$) still achieve high absolute $zT_{300\;\mathrm{K}}$ even while leaving room-temperature fraction on the table. Controlling for that baseline heterogeneity through within-study paired controls (**Fig. 4a**) is therefore what isolates the true ambient opportunity cost of upward peak drift.

To examine full temperature profiles directly without extrapolation, we performed exact trapezoidal numerical integration across our **46 deduplicated unextrapolated $zT(T)$ curves** (**383 extracted points** across 21 publications: 133 points from multi-study digitized benchmark curves and 250 points visually digitized directly from primary PDFs). Because only Navrátil et al. (1996) (2 curves) spans the true sub-ambient cooling band ($250\text{–}320\;\mathrm{K}$), the $300\text{–}350\;\mathrm{K}$ integral serves strictly as a **near-room-temperature screening window** rather than a sub-ambient cold-side metric (**Fig. 4c–d**). Across the **23 deduplicated modified p-BST curves** (17 DOIs) spanning $300\text{–}450\;\mathrm{K}$, overall rank order between $zT_{\max}$ and $zT_{\mathrm{avg}}(300\text{–}350\;\mathrm{K})$ remains strongly correlated ($\rho = +0.929$, $21/250$ non-tied inversions, $5/5$ top-5 overlap), rising to $\rho = +0.984$ ($6/188$ inversions) when excluding Lee et al.'s (2022) [204] heavy-Cu doping series. Thus, dramatic rank inversions are **selective rather than universal**, concentrating where extreme right-shifting ($T_{\max} \ge 400\;\mathrm{K}$) severely erodes ambient performance:

- In Lee et al.'s (2022) [204] Cu-doping gradient, pushing $T_{\max}$ to $425\;\mathrm{K}$ ($\mathrm{Cu}_{0.05}$, $zT_{\max} = 1.31$, $zT_{\mathrm{avg}} = 1.045$) and $450\;\mathrm{K}$ ($\mathrm{Cu}_{0.07}$, $zT_{\max} = 1.23$, $zT_{\mathrm{avg}} = 0.890$) triggers **$-6$ rank** drops in each case ($\mathrm{Cu}_{0.03}$ at $400\;\mathrm{K}$ drops $-3$ ranks).
- In Ni-doped BST (Bano et al., 2021 [27]), $zT_{\max}$ climbs by $+27\%$ from $1.09$ ($323\;\mathrm{K}$) to $1.38$ ($433\;\mathrm{K}$), yet the lowest measured value at $313\;\mathrm{K}$ falls by $-31\%$ from $1.05$ to $0.72$.
- In tellurium-deficient nanotwinned $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{2.97}$ (Qin et al., 2022 [28]), shifting $T_{\max}$ by $+150\;\mathrm{K}$ from $323\;\mathrm{K}$ ($\delta = 0$, $zT_{\max} = 1.36$) to $473\;\mathrm{K}$ ($\delta = -0.03$, $zT_{\max} = 1.006$) halves both near-RT performance ($1.24 \to 0.61$ at $303\;\mathrm{K}$) and $zT_{\mathrm{avg}}(300\text{–}350\;\mathrm{K})$ ($1.313 \to 0.704$).
- Conversely, balanced or RT-anchored profiles gain ground in the $300\text{–}350\;\mathrm{K}$ screening ranking: annealed selective-laser-melted BST (Qiu et al., 2019, $T_{\max} = 316\;\mathrm{K}$) [20], defect-suppressed $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$ (Zhao et al., 2025) [21], and Ma et al. (2008) [15] each rise **$+3$ ranks**, Jiang 2005 [96] and Cao 2025 [205] rise **$+2$ ranks**, and Nozariasbmarz et al.'s (2020) Type (I)-p alloy ($303\;\mathrm{K}$ left-boundary maximum $1.32$, $zT_{\mathrm{avg}} = 1.239$) [206] rises $+1$ rank.

Physically, the mechanism behind this paired gain deficit is transparent: raising $p_H$ above $3.5\text{–}6\times 10^{19}\;\mathrm{cm}^{-3}$ drives the Fermi level deeper into the valence band, suppressing minority-electron bipolar conduction above $400\;\mathrm{K}$ at the expense of lower $S_{300\;\mathrm{K}}$ and higher $\kappa_{e,300\;\mathrm{K}}$. Consequently, many nominally high-$zT_{\max}$ p-BST alloys developed after 2008 are optimized mid-temperature TEG legs rather than dedicated ambient Peltier legs [18,207–209].

![The high-zTmax trap and window-average rank inversions in p-type BST](../figures/Fig4_High_zTmax_Trap_and_Integrals.png)

**Figure 4. Within-study paired gain lag, cross-study sensitivity, and near-RT screening integrals in p-type BST.** **(a)** Within-study near-RT relative $zT_{\mathrm{RT}}$ gain versus peak relative $zT_{\max}$ gain across 66 complete core p-BST modification pairs stratified purely by $\Delta T_{\max}$ (hollow markers denote controls that already peaked at RT). All 26/26 right-shifted pairs ($\Delta T_{\max} \ge +10\;\mathrm{K}$, 26 DOIs) lie strictly below the 1:1 parity line (median $-12.5\;\mathrm{pp}$; 16/16 and $-12.2\;\mathrm{pp}$ excluding RT-peaked controls), whereas 14/15 left-shifted pairs ($\le -10\;\mathrm{K}$) lie above parity ($+9.5\;\mathrm{pp}$). **(b)** Cross-study scatter of peak $zT_{\max}$ ($\rho = +0.039$, $p = 0.66$, $n = 129$) and absolute near-RT $zT_{300\;\mathrm{K}}$ ($\rho = -0.219$, $p = 0.058$, $n = 76$) against $T_{\max}$, with inset reporting honest sensitivity tests showing attenuation to non-significance under equal DOI weighting ($\rho = -0.107$, $p = 0.388$) and strict co-directional filtering ($\rho = -0.085$, $p = 0.577$). **(c)** Representative unextrapolated $zT(T)$ curves spanning 1996–2025 relative to the sub-ambient/RT cooling band ($250\text{–}320\;\mathrm{K}$, covered only by Navrátil 1996) and the $300\text{–}350\;\mathrm{K}$ near-RT screening window. **(d)** Slope chart comparing peak $zT_{\max}$ rank versus $zT_{\mathrm{avg}}(300\text{–}350\;\mathrm{K})$ rank across 23 deduplicated modified curves (17 DOIs, overall $\rho = +0.929$, rising to $+0.984$ excluding the Lee 2022 Cu series), showing selective downward shifts for heavily right-shifted Cu-doped alloys ($-6$ ranks) and upward gains for RT-anchored or balanced curves ($+3$ ranks).

---

## 4. Credible Quantitative Characterization: Auditing Anisotropy, Boundary Censoring, and Transport Decoupling

Drawing reliable design rules from four decades of thermoelectric literature requires separating genuine physical advances from measurement artifacts and inconsistent modeling conventions. We therefore audited our curated corpus across three metrological layers—crystallographic anisotropy, measurement-window boundary censoring, and algebraic/statistical consistency—before re-evaluating all complete transport tuples under a single self-consistent physical framework.

### 4.1 Electronic Degeneracy, Pisarenko Benchmarks, and Strict Goldsmid–Sharp Diagnostics

To decouple what drives peak-temperature migration from what controls absolute room-temperature efficiency, we reconstructed the single-parabolic-band (SPB) acoustic-phonon scattering ($r = -1/2$) transport parameters for every high-confidence record with complete room-temperature $(S, \sigma, \kappa)$ or $(S, p_H)$ data [3,210]. Solving the exact Fermi-Dirac integral relation $S(\eta) = (k_B/e)[2F_1(\eta)/F_0(\eta) - \eta]$ yields the reduced chemical potential $\eta = E_F/(k_B T)$, Hall factor $r_H(\eta)$, density-of-states effective mass $m_d^*$ from $p_H = 4\pi (2 m_d^* k_B T / h^2)^{3/2} F_{1/2}(\eta)/r_H(\eta)$, Snyder weighted mobility $\mu_W$ [210], and SPB thermoelectric quality factor $B_{\mathrm{SPB}} = \left(\frac{k_B}{e}\right)^2 \frac{8\pi e (2 m_e k_B T)^{3/2}}{3 h^3} \frac{\mu_W T}{\kappa_{\mathrm{res,SPB}}}$ (**Fig. 5**).

Three sharp physical conclusions emerge:

1. **Within-study carrier–peak coupling (Pillar B) governs $T_{\max}$**: Controlling for alloy-specific baselines, within-study carrier-density shifts $\Delta\ln p_H = \ln(p_{H,\mathrm{mod}}/p_{H,\mathrm{ctrl}})$ exhibit a remarkably strong monotonic link with peak-temperature shifts $\Delta T_{\max}$ across high-confidence p-BST pairs (**$\rho = +0.694$, $p = 5.27\times 10^{-6}$, $n = 34$, 34 DOIs**) and sharpen further within the strictly co-directional subset (**$\rho = +0.829$, $p = 5.50\times 10^{-7}$, $n = 24$, 24 DOIs**, **Fig. 5b**). Cross-study degeneracy correlations reinforce the same physical lever: $T_{\max}$ correlates strongly negatively with $|S_{300\;\mathrm{K}}|$ (**$\rho = -0.626$, $n = 72$, $p = 4.18\times 10^{-9}$**), positively with $p_H(300\;\mathrm{K})$ (**$\rho = +0.401$, $n = 55$, $p = 0.0024$**, **Fig. 5a**), and closely with the Seebeck peak temperature $T(S_{\max})$ (**$\rho = +0.764$, $n = 25$, $p = 8.71\times 10^{-6}$**). Crucially, however, cross-study scatter in alloy composition, band effective mass, and scattering mechanism is wide enough that **no single universal $p_H$ window (such as $1.5\text{–}2.8\times 10^{19}\;\mathrm{cm}^{-3}$) reliably locks $T_{\max}$ inside $295\text{–}325\;\mathrm{K}$ across unrelated studies**; instead, carrier pullback must be calibrated relative to each alloy's specific Bi:Sb stoichiometry and $S(T)$ profile.
2. **Unified Pisarenko baseline**: Across 48 high-confidence core records (47 p-BST core) with verified room-temperature $(S, p_H)$ pairs, the SPB density-of-states effective mass clusters tightly around a median of **$m_d^* = 1.26\,m_e$** (IQR $1.09\text{–}1.37\,m_e$, **Fig. 5c**), closely matching the classical six-valley valence-band benchmark [3,211]. Outliers lying significantly above the $m_d^* = 1.26\,m_e$ Pisarenko curve—attributed to valence-band convergence, resonant states, electronic topological transitions, or energy filtering [212–214]—improve $S$ at a given $p_H$, yet still obey the same degeneracy rule for $T_{\max}$.
3. **Strict Goldsmid–Sharp band-gap audit on the exact same sample subset**: Goldsmid and Sharp (1999) [23] formulated the thermal band-gap estimator $E_{g,\mathrm{GS}} = 2 e |S_{\max}| T(S_{\max})$ strictly in terms of the **Seebeck peak temperature $T(S_{\max})$**—never $T(zT_{\max})$, which is perturbed by $\kappa(T)$ and $\sigma(T)$ and systematically lies $20\text{–}75\;\mathrm{K}$ below $T(S_{\max})$ in p-BST. Enforcing this strict definition across the 22 high-confidence curves displaying an unambiguous interior $S(T)$ maximum (excluding monotonic curves such as Shen 2010 [33]) yields an apparent gap median of **$E_{g,\mathrm{GS}} = 0.176\;\mathrm{eV}$** (IQR $0.167\text{–}0.185\;\mathrm{eV}$, mean $0.179 \pm 0.027\;\mathrm{eV}$; $0.175\;\mathrm{eV}$ across the $n = 21$ curves with verified $T_{\max}$). Most importantly, **$E_{g,\mathrm{GS}}$ exhibits no statistically significant correlation with $T_{\max}$ ($\rho = +0.136$, $p = 0.558$, $n = 21$, Fig. 5d)**—whereas on that **exact same subset**, both $S_{300\;\mathrm{K}}$ vs. $T_{\max}$ ($n = 16$, $\rho = -0.767$, $p = 5.2\times 10^{-4}$) and $p_H$ vs. $T_{\max}$ ($n = 10$, $\rho = +0.669$, $p = 0.035$) remain strongly significant, ruling out mere small-sample power loss. Because heavily degenerate BST violates the non-degenerate Maxwell–Boltzmann assumptions of the Goldsmid–Sharp derivation, $E_{g,\mathrm{GS}}$ is interpreted strictly as an apparent bipolar-onset reference; empirically, $T_{\max}$ migration across $300\text{–}470\;\mathrm{K}$ is steered overwhelmingly by carrier-density and Fermi-level shifts rather than apparent band-gap changes.

![Electronic degeneracy, Pisarenko relation, and strict Goldsmid-Sharp band-gap diagnostics](../figures/Fig5_Degeneracy_Pisarenko_Bandgap.png)

**Figure 5. Within-study carrier–peak coupling, degeneracy scaling, Pisarenko baseline, and strict Goldsmid–Sharp diagnostics in p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$.** **(a)** Cross-study scaling of $T_{\max}$ with room-temperature Hall hole concentration $p_H(300\;\mathrm{K})$ ($\rho = +0.401$, $p = 0.0024$, $n = 55$), colored by reported $|S_{300\;\mathrm{K}}|$ ($n = 44$) while leaving unreported-$|S_{300\;\mathrm{K}}|$ entries as hollow gray circles ($n = 11$, with no synthetic fill or universal $p_H$ target band). **(b)** Within-study carrier shift $\Delta\ln p_H = \ln(p_{H,\mathrm{mod}}/p_{H,\mathrm{ctrl}})$ versus peak shift $\Delta T_{\max}$, revealing strong monotonic coupling across full-text core pairs ($\rho = +0.694$, $p = 5.3\times 10^{-6}$, $n = 34$) and strictly co-directional pairs ($\rho = +0.829$, $p = 5.5\times 10^{-7}$, $n = 24$); inset shows cross-study $|S_{300\;\mathrm{K}}|$ vs. $T_{\max}$ ($\rho = -0.63$, $n = 72$). **(c)** Unified room-temperature Pisarenko plot across high-confidence p-BST records with SPB ($r = -1/2$) theoretical curves for $m_d^* = 0.8$, $1.26$ (core median), and $1.8\,m_e$. **(d)** Strict Goldsmid–Sharp apparent band gap $E_{g,\mathrm{GS}} = 2 e |S_{\max}| T(S_{\max})$ ($n = 21$ verified-$T_{\max}$ interior $S(T)$ peaks; median $0.175\;\mathrm{eV}$, $0.176\;\mathrm{eV}$ across all $22$ core interior $S(T)$ curves) plotted against $T_{\max}$ ($\rho = +0.136$, $p = 0.56$), alongside strong same-subset degeneracy scaling ($S_{300\;\mathrm{K}}$: $\rho = -0.767$, $p = 5.2\times 10^{-4}$).

### 4.2 Uniform Thermal Decoupling: Constant-$L_0$ Bias and Inelastic Lorenz Methodological Stress Test ($f \in [0.70, 1.00]$)

A recurring methodological flaw across four decades of $\mathrm{Bi}_2\mathrm{Te}_3$ studies is the casual subtraction of electronic thermal conductivity $\kappa_e = L \sigma T$ using the degenerate free-electron Sommerfeld limit $L_0 = 2.45\times 10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$ to claim ultra-low lattice thermal conductivity ($\kappa_L$). As Kim et al. (2015) [35] established, the elastic SPB Lorenz number drops steeply as $|S|$ rises into the non-degenerate regime. Across 84 high-confidence BST records evaluated with exact Fermi integrals, the room-temperature elastic Lorenz number centers tightly at **$L_{\mathrm{SPB}} = 1.625\times 10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$** (IQR $1.587\text{–}1.659\times 10^{-8}$, mean $1.627 \pm 0.055\times 10^{-8}$)—fully one-third below $L_0$.

Applying constant $L_0$ across 71 high-confidence records with positive $\kappa_{\mathrm{res,SPB}}$ systematically **underestimates residual thermal conductivity $\kappa_{\mathrm{res}} = \kappa_{\mathrm{tot}} - \kappa_e$ ($\kappa_L + \kappa_b$) by a median of $41.2\%$** (IQR $26.1\%\text{–}51.1\%$, mean $48.5\%$) and generates **4 non-positive $\kappa_{\mathrm{res},L_0} \le 0$ flags** (**Fig. 6a**): 3 arise purely from $L_0$ over-subtraction, while 1 record (Bhatt et al., 2025 [19]) already produces a negative elastic $\kappa_{\mathrm{res,SPB}} = -0.047\;\mathrm{W\,m^{-1}\,K}^{-1}$ (on both modified and control specimens with unreported measurement axis and discrepant plotted $\kappa$ components), demonstrating how uniform SPB re-evaluation immediately flags physical inconsistencies. Conversely, fixing an artificially low $L = 1.60\times 10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$ in heavily degenerate alloys (e.g., $S = 130\;\mu\mathrm{V\,K}^{-1}$, where exact $L_{\mathrm{SPB}} = 1.806\times 10^{-8}$) [27] biases $\kappa_L$ upward.

Even elastic $L_{\mathrm{SPB}}$ is subject to scattering uncertainty: recent magnetothermal Hall measurements on $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ by Candolfi et al. (2025) [36] reported anomalous downward deviations of the electronic Lorenz ratio attributed to inelastic scattering, although extrapolating low-temperature magnetothermal behavior toward $300\;\mathrm{K}$—where bipolar excitation also intervenes—remains an active research question. Accordingly, rather than asserting that a specific fraction of literature phonon mechanisms are erroneous, we implement a **methodological stress test** by sweeping an inelastic scaling factor $f = L / L_{\mathrm{SPB}} \in [0.70, 1.00]$ across all **52 paired control-versus-modified core experiments** with complete room-temperature transport data (**Fig. 6b**):

- Under uniform elastic SPB ($f = 1.00$), **$40/52$ ($76.9\%$)** pairs exhibit non-negative $\kappa_{\mathrm{res,mod}} < \kappa_{\mathrm{res,ctrl}}$.
- At an intermediate common inelastic factor ($f = 0.75$), **$39/52$ ($75.0\%$)** pairs retain reduced $\kappa_{\mathrm{res}}$, and requiring sign invariance across **every common $f \in [0.70, 1.00]$** leaves **$36/52$ ($69.2\%$)** robust pairs.
- Under the strictest **asymmetric stress-test bound**—allowing modified and control samples to adopt independent factors $(f_{\mathrm{mod}}, f_{\mathrm{ctrl}}) \in [0.70, 1.00]^2$ because defect or grain-boundary tuning alters carrier scattering—**$25/52$ ($48.1\%$ of all complete pairs)** remain unconditionally robust, meaning that **among the 40 pairs showing an elastic $\kappa_{\mathrm{res}}$ reduction, $15/40$ ($37.5\%$) lose sign robustness** under asymmetric Lorenz uncertainty. Restricting further to strictly co-directional pairs passing $\pm 5\%$ closure on both modified and control sides ($n = 34$) yields an essentially identical asymmetric survival fraction (**$15/34 = 44.1\%$**).

Decomposing paired room-temperature gains into orthogonal electronic ($\Delta \ln \mu_W$) and thermal ($-\Delta \ln \kappa_{\mathrm{res,SPB}}$) axes (**Fig. 6c**) further clarifies how real breakthroughs occur: purely electronic mobility gains (via texture restoration or carrier optimization) and strong, stress-test-robust phonon scattering (via dense dislocation arrays or nanoscale precipitates) occupy distinct quadrants, while the highest-performing ambient materials combine both without trading one against the other.

![Uniform SPB thermal conductivity decoupling and inelastic Lorenz sensitivity audit](../figures/Fig6_Lorenz_Inelastic_Decoupling.png)

**Figure 6. Uniform thermal-transport decoupling and inelastic Lorenz methodological stress test.** **(a)** Comparison of residual thermal conductivity $\kappa_{\mathrm{res}}$ computed via degenerate $L_0 = 2.45\times 10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$ versus exact elastic $L_{\mathrm{SPB}}$ (median $1.625\times 10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$, $n = 84$) across 72 complete core records, demonstrating a $41.2\%$ median underestimation under $L_0$ ($n = 71$ positive-SPB entries), three $L_0$-only negative flags, and one negative elastic SPB diagnostic outlier (Bhatt 2025). **(b)** Inelastic Lorenz stress test ($f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$) across 52 complete paired core experiments, distinguishing full-pair survival rates ($40/52 = 76.9\%$ at elastic $f=1.00$, $36/52 = 69.2\%$ across all common $f$, $25/52 = 48.1\%$ under asymmetric $[0.70, 1.00]^2$ bounds) from the fraction of elastic-drop pairs losing sign robustness ($15/40 = 37.5\%$). **(c)** Orthogonal log-ratio decomposition of paired room-temperature enhancements into weighted-mobility gain ($\Delta \ln \mu_W$) versus SPB residual-thermal-conductivity reduction ($-\Delta \ln \kappa_{\mathrm{res,SPB}}$), colored by $\ln(zT_{\mathrm{RT,mod}}/zT_{\mathrm{RT,ctrl}})$.

### 4.3 Metrological Credibility Boundaries: Anisotropy, Peak Topology, Dual-Side Closure, and Selection Bias

Beyond Lorenz assumptions, four metrological boundaries govern whether a reported room-temperature $zT$ is physically trustworthy (**Fig. 7**):

1. **Crystallographic anisotropy stratification**: Because layered $R\bar{3}m$ BST exhibits $\sigma_{ab}/\sigma_c \approx 2\text{–}4$ and $\kappa_{ab}/\kappa_c \approx 1.5\text{–}2.5$ [29–32], pairing basal-plane electrical conductivity with cross-plane thermal conductivity can artificially inflate apparent $zT$ by $30\%\text{–}100\%$. Across our 215 curated records, **$107$ ($49.8\%$)** are verified as strictly co-directional (`103` in the high-confidence core), $13$ report single-axis or texture-specified orientation, **$5$** carry explicit cross-axis risk, and **$90$ ($41.9\%$)** omit measurement orientation entirely (**Fig. 7a**). Importantly, direct primary-text audit of Shen et al. (2010) [33] confirmed that electrical properties were measured perpendicular and thermal diffusivity parallel to the forging direction; despite its weak reported texture ($F = 0.24$), we strictly reclassified Shen 2010 under explicit cross-axis risk and excluded it from the strictly co-directional core. Likewise, influential milestones such as Kim et al. (2015) [17] ($zT_{\mathrm{RT}} = 1.72$, $zT_{\max} = 1.86$) do not report electrical and thermal measurement axes at the material level—requiring material-level $zT_{\mathrm{RT}} = 1.72$ to be flagged as an unverified-axis reference, even though their 127-pair commercial-scale module ($\Delta T_{\max} = 81\;\mathrm{K}$) provides independent co-axial device validation (Section 6).
2. **Explicit peak topology and verified left-boundary censoring**: Standard commercial ZEM/LFA setups typically start at $298\text{–}303\;\mathrm{K}$ (or $323\;\mathrm{K}$). To avoid conflating verified boundary maxima with missing metadata, we classify every record into explicit peak-topology categories rather than inferring censoring when $T_{\mathrm{start}}$ is omitted: across all 215 records (`190` p-BST), we distinguish **verified interior peaks** (`73` / `66`), **verified left-boundary curves** with documented $T_{\mathrm{start}} \ge 295\;\mathrm{K}$ and $T_{\max} \le T_{\mathrm{start}} + 3\;\mathrm{K}$ (`12` / `12`—including Shen 2010 [33] and both 2020 studies by Nozariasbmarz et al., where primary Fig. 2F confirms Type (I)-p peaks at its $303\;\mathrm{K}$ start point [34,206]), **plateaus** (`3` / `3`: Navrátil 1996 across $325\text{–}350\;\mathrm{K}$ and Kumari 2025 across $323\text{–}373\;\mathrm{K}$) and **right-boundary** (`1` / `1`), **single-point RT baselines** (`23` / `16`, retaining ambient $zT_{\mathrm{RT}}$ while strictly withdrawing unmeasured $T_{\max}$ for pressure-sweep or RT-only thermal studies such as Bai et al., 2022 [212], Tanvir et al., 2024 [215], and Song et al., 2024 [216]), **unreported $T_{\mathrm{start}}$** (`92` / `84`, never guessed), and missing peak entries (`11` / `8`). Among p-BST records with verified $T_{\mathrm{start}}$ (`82`), **$12/82$ ($14.6\%$)** are left-boundary censored—including **$10/10$ ($100\%$)** of verified-start p-BST entries nominally peaking at $\le 310\;\mathrm{K}$ (with 8 additional $\le 310\;\mathrm{K}$ entries lacking a reported start temperature, **Fig. 7b**).
3. **Dual-side $\pm 5\%$ algebraic closure audit**: Auditing $zT_{\mathrm{calc}} = S^2 \sigma T / \kappa$ on **both modified (`76` tuples) and control (`52` tuples) sides** resolved primary-source transcription and figure-reading discrepancies back to original PDFs—including Qiu 2019 ($\parallel\mathrm{BD}$ axis harmonization, $-1.9\%$) [20], Lemine 2022 ($323\;\mathrm{K}$ text-stated start, $-0.9\%$) [217], Cao 2025 ($0.0\%$) [205], re-digitized Qin 2022 $\delta = -0.03$ at $303.15\;\mathrm{K}$ ($-1.0\%$, restoring it to the strictly co-directional core) [28], Kumari 2025 p-type Table 1/2 ($0.0\%$) [40], Bano 2021 at $313\;\mathrm{K}$ ($+3.5\%$) [27], and control-side reconciliations for Deng 2018 [218], Zhou 2025 [18], and Bhatt 2025 [19]. After calibration, **75/76 modified tuples and 52/52 control tuples pass $\pm 5\%$ closure**, leaving only 1 flagged record—Hasezaki et al. (1994, $+6.67\%$) [60]—isolated from the high-confidence core (Supplementary Section S3).
4. **Multi-dose selection bias ("winner's curse") and abstract-only transparency**: Across 49 compositional-gradient studies, investigators tested an average of **$m = 4.10$ modified doses** (median $4$, IQR $3\text{–}5$, maximum $15$) against a single shared control (**Fig. 7c**). Under typical combined thermoelectric measurement uncertainty ($\sigma_{zT} \approx 8\%$), selecting the maximum of $m = 4\text{–}5$ candidates against one baseline inflates apparent $zT$ gain by $+8\%\text{–}10\%$ purely via order-statistic selection even under a null physical effect. Finally, **50 of 215 database records ($23.3\%$, across 49 DOIs—including 6 Springer/Nature articles temporarily inaccessible during retrieval)** rely on abstract-only or secondary sources; all 50 are strictly isolated from both the High-Confidence Core (`159`) and Strictly Co-Directional Core (`103`) and cataloged transparently in Supplementary Table S5.

![Metrological credibility audits: anisotropy stratification, left-boundary censoring, and selection bias](../figures/Fig7_Data_Credibility_Audits.png)

**Figure 7. Metrological credibility boundaries in bulk $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ characterization.** **(a)** Distributions of $T_{\max}$ and $zT_{300\;\mathrm{K}}$ across four crystallographic anisotropy tiers in p-BST (strict co-directional $n = 83/53$, single-axis/textured $n = 7/5$, unreported orientation $n = 72/41$, explicit cross-axis risk $n = 4/3$ including Shen 2010), illustrating elevated spread when axis matching is omitted. **(b)** Explicit four-category peak-topology breakdown across p-BST $T_{\max}$ bins, separating verified interior peaks, plateau/right-boundary records, verified left-boundary curves ($T_{\mathrm{start}} \ge 295\;\mathrm{K}$, accounting for $10/10$ verified-start records at $\le 310\;\mathrm{K}$), and records with unreported $T_{\mathrm{start}}$ (hatched gray, never imputed). **(c)** Distribution of tested modification doses per study ($m$, mean $4.10$, median $4$, $n = 49$) overlaid with expected null-effect order-statistic inflation ("winner's curse") curves at $\sigma_{zT} = 8\%$ and $11\%$.

---

## 5. Bringing the Peak Back to Room Temperature (2018–2026): Four Proven Physical Paradigms

Following a decade of peak right-shift, the 2018–2026 era exhibits a clear **bifurcation**. Across the full database and high-confidence core, median $T_{\max}$ edged downward from $373.0\;\mathrm{K}$ to **$363.0\;\mathrm{K}$**, yet the strictly co-directional subset remained at **$373.0\;\mathrm{K}$**—confirming that the aggregate retreat is modest and inclusion-rule sensitive because mid-temperature power-generation studies continued optimizing $375\text{–}450\;\mathrm{K}$ plateaus [18,28,204,209,219–221]. Simultaneously, however, a dedicated cohort of ambient-cooling studies either actively pulled $T_{\max}$ back toward $300\text{–}343\;\mathrm{K}$ or lifted the SPB quality factor sufficiently to elevate $zT_{300\;\mathrm{K}}$ alongside n-type leg advances (**Table 2**, **Fig. 9**).

Our unified SPB transport decomposition clarifies the governing physics (**Fig. 9a–b**): across the high-confidence core (median $\mu_W = 425.8\;\mathrm{cm^2\,V^{-1}\,s^{-1}}$, $n = 76$, or $432.0$ in p-BST core; median $B_{\mathrm{SPB}} = 0.499$, $n = 71$, or $0.528$ in p-BST core), room-temperature $zT_{300\;\mathrm{K}}$ tracks $B_{\mathrm{SPB}} \propto \mu_W / \kappa_{\mathrm{res,SPB}}$ tightly ($\rho = +0.837$, $n = 66$, $p = 2.01\times 10^{-18}$; noting explicitly that this represents a transport decomposition because $B_{\mathrm{SPB}}$ and $zT$ share $S, \sigma, \kappa$, rather than an independent regression), whereas $T_{\max}$ is statistically independent of both $\mu_W$ ($p = 0.123$) and $\kappa_{\mathrm{res,SPB}}$ ($p = 0.399$). This separation supports a clear two-lever design logic: **use within-alloy carrier tuning to position $T_{\max}$ near the operating window, and maximize $\mu_W / \kappa_L$ ($B_{\mathrm{SPB}}$) to raise the $zT(T)$ envelope vertically**. Importantly, once synthesis-family taxonomy is cleaned to eliminate substring-matching artifacts, no single sintering route monopolizes ambient performance (**Fig. 9a**): hot deformation/extrusion/forging in the p-BST core comprises only $n = 5$ records (median $T_{\max} = 348.0\;\mathrm{K}$; only $n = 2$ report $zT_{300\;\mathrm{K}}$, median $0.81$), overlapping broadly with zone melting/Bridgman ($n = 8$, median $T_{\max} = 350.0\;\mathrm{K}$, paired $\Delta T_{\max} = -25\;\mathrm{K}$), liquid-phase sintering ($n = 8$, $360.0\;\mathrm{K}$, $zT_{300\;\mathrm{K}} = 1.30$), ball milling + SPS/HP ($n = 101$, $363.0\;\mathrm{K}$, $zT_{300\;\mathrm{K}} = 1.10$), and melt spinning + SPS ($n = 16$, $373.0\;\mathrm{K}$, $zT_{300\;\mathrm{K}} = 0.84$). Controlling defect chemistry and carrier concentration *within* a process route therefore matters far more than the consolidation equipment label alone.

**Fig. 8** highlights four representative 2018–2026 microstructural strategies for elevating near-room-temperature $zT_{300\;\mathrm{K}}$ and achieving matched n-type cooling performance—deliberately contrasting genuine peak left-shift against quality-factor enhancement with rightward peak drift: defect suppression and Bi:Sb tuning in pristine $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$ (**Fig. 8a**, raising $zT_{300\;\mathrm{K}}$ to $1.16$ and achieving $70.4\;\mathrm{K}$ cooling even as $T_{\max}$ shifts $300 \to 373\;\mathrm{K}$), selective-laser-melted texturing plus post-annealing (**Fig. 8b**, genuine $-99\;\mathrm{K}$ peak left-shift from $415$ to $316\;\mathrm{K}$ with $F_{hk0} = 0.90 \to 0.87$), semi-coherent $(\mathrm{Sb},\mathrm{Bi})_2\mathrm{Si}_2\mathrm{Te}_6$ nanoprecipitate interfaces (**Fig. 8c**, raising $zT_{300\;\mathrm{K}}$ via $\kappa_L$ suppression while $T_{\max}$ shifts $323 \to 373\;\mathrm{K}$ and Hall mobility edges slightly from $285$ to $281\;\mathrm{cm^2\,V^{-1}\,s^{-1}}$), and two-step hot-deformed Cu-doped n-type $\mathrm{Bi}_2\mathrm{Te}_{2.7}\mathrm{Se}_{0.3}$ (**Fig. 8d**, lifting n-leg $zT_{300\;\mathrm{K}}$ from $0.96$ to $1.14$ with $T_{\max}$ $348 \to 373\;\mathrm{K}$). Below, we dissect each paradigm alongside the cross-study quality-factor landscape (**Fig. 9**).

![Representative 2018-2026 microstructural strategies for enhancing near-room-temperature zT_300K and n-type matching](../figures/Fig8_RT_Pullback_Mechanisms_Overview.png)

**Figure 8. Representative 2018–2026 microstructural strategies for enhancing near-room-temperature $zT_{300\;\mathrm{K}}$ and n-type matching.** **(a)** Crystallographic suppression of $\mathrm{Sb}_{\mathrm{Te}}'$ and $\mathrm{V}_{\mathrm{Sb}}'''$ defects coupled with Bi:Sb band-gap modulation in pristine $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$, elevating $zT_{300\;\mathrm{K}}$ to $1.16$ and delivering $\Delta T_{\max} = 70.4\;\mathrm{K}$ at $T_h = 300\;\mathrm{K}$ while $T_{\max}$ shifts from $300$ to $373\;\mathrm{K}$. © 2025 The Authors, CC BY-NC-ND 4.0; adapted from Ref. [21] (permission pending prior to final publication). **(b)** Selective-laser-melted p-type $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ showing 3D columnar FESEM grain alignment, layered crystal orientation, and XRD $(hk0)$ texturing ($F_{hk0} = 0.90$ as-printed, $0.87$ after annealing), where post-print annealing cuts $p_H$ roughly in half and pulls $T_{\max}$ leftward by $-99\;\mathrm{K}$ ($415 \to 316\;\mathrm{K}$). Adapted from Ref. [20] (permission pending prior to final publication). **(c)** Dark-field STEM, EDS elemental mapping, and HRTEM of semi-coherent $(\mathrm{Sb},\mathrm{Bi})_2\mathrm{Si}_2\mathrm{Te}_6$ nanoprecipitate interfaces in p-BST, elevating $zT_{300\;\mathrm{K}}$ ($1.04 \to 1.15$) via strong phonon scattering as $T_{\max}$ shifts $323 \to 373\;\mathrm{K}$. Reproduced under CC BY 4.0 from Ref. [208]. © 2024 The Authors. **(d)** EBSD inverse pole figure orientation maps and transport alignment schematic of two-step hot-deformed Cu-doped n-type $\mathrm{Cu}_{0.01}\mathrm{Bi}_2\mathrm{Te}_{2.7}\mathrm{Se}_{0.3}$ ($zT_{300\;\mathrm{K}}$ rising from $0.96$ to $1.14$, $T_{\max}$ $348 \to 373\;\mathrm{K}$) for matched cooling modules. Adapted from Ref. [222] (permission pending prior to final publication).

### 5.1 Paradigm 1: Precision Hole-Concentration Pullback and Defect Annealing

The most direct lever to reverse peak right-shift is pulling $p_H$ back from over-doped states ($4\text{–}7\times 10^{19}\;\mathrm{cm}^{-3}$) toward each alloy's near-ambient electronic optimum through Te self-compensation, post-printing thermal annealing, controlled inert-atmosphere handling (avoiding uncontrolled air/$\mathrm{O}_2$-driven carrier shifts [69]), or ordered vacancy manipulation [20,205,206,223–229]. Three strictly co-directional benchmarks illustrate its quantitative impact:

- **Qiu et al. (2019)** [20] fabricated textured $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ via selective laser melting (SLM). As-printed material contained high antisite hole densities that pinned $T_{\max}$ at $415\;\mathrm{K}$ ($zT_{300\;\mathrm{K}} = 0.51$); post-print annealing cut $p_H$ roughly in half while preserving strong texture ($F_{hk0} = 0.90 \to 0.87$), pulling $T_{\max}$ leftward by **$-99\;\mathrm{K}$ down to $316\;\mathrm{K}$** and doubling $zT_{300\;\mathrm{K}}$ to $1.04$ ($zT_{\max} = 1.10$ along $\parallel\mathrm{BD}$).
- **Cao et al. (2025)** [205] demonstrated on industrially zone-melted $\mathrm{Bi}_{0.48}\mathrm{Sb}_{1.52}\mathrm{Te}_3$ ($\parallel$ growth axis) that adding $3\;\mathrm{wt\%}$ excess Te reduced $p_H$ from $4.9\times 10^{19}$ to $2.8\times 10^{19}\;\mathrm{cm}^{-3}$, shifting $T_{\max}$ leftward by **$-50\;\mathrm{K}$ from $393\;\mathrm{K}$ to $343\;\mathrm{K}$** and boosting $zT_{298\;\mathrm{K}}$ from $0.72$ to $0.93$.
- **Nozariasbmarz et al. (2020)** [206] explicitly engineered two application-tailored p-BST grades: Type (I)-p anchored its highest measured figure of merit directly at the **$303\;\mathrm{K}$ ($30\,^\circ\mathrm{C}$) left boundary** ($zT = 1.32$, indicating a peak at or below $303\;\mathrm{K}$ requiring sub-ambient verification) for ambient cooling, whereas Type (II)-p targeted a broader mid-temperature plateau ($T_{\max} = 348\;\mathrm{K}$, $zT = 1.25$). Related microwave-sintered glass-inclusion composites similarly shifted $T_{\max}$ downward by $-50\;\mathrm{K}$ to a $298\;\mathrm{K}$ left boundary [34], while excess-Te and donor-compensation tuning in Te-rich and Bi/Sb-adjusted alloys confirmed continuous $T_{\max}$ programmability [230–237].

### 5.2 Paradigm 2: Low-Carrier-Scattering Phonon Engineering (Dislocation Arrays, Mechanistic Debate, and Coherent Nanoinclusions)

Lowering $\kappa_L$ without introducing charged point-defect scatterers or pushing $p_H$ upward requires scattering mid-frequency phonons while preserving basal-plane carrier mean free paths. Kim et al. (2015) [17] pioneered liquid-phase Te extrusion during melt-spinning compaction to generate dense dislocation arrays along low-angle grain boundaries, attributing their ultra-low reported $\kappa_L$ ($T_{\max} = 320\;\mathrm{K}$, $zT_{300\;\mathrm{K}} = 1.72$, $zT_{\max} = 1.86$) primarily to mid-frequency phonon scattering by dislocation strain fields. **Importantly, however, this dislocation-scattering attribution has been directly contested in the literature:** Deng et al. (2018, *Science Advances*) [238] systematically reproduced liquid-phase-compacted $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_{3+x}$ with explicit dual-axis characterization and challenged the claim that grain-boundary dislocation arrays alone accounted for the dramatic $\kappa_L$ suppression, showing instead that strong grain-orientation anisotropy (and potential cross-axis measurement mismatch) alongside point-defect and boundary scattering can explain a large fraction of the apparent reduction. Subsequent liquid-phase sintering and nanocomposite studies [218,239] underscored that dense dislocation networks, crystallographic texture, and Te-mediated point defects act simultaneously—making co-directional tensor verification essential whenever dislocation-driven $\kappa_L$ collapse is claimed.

In 2018–2026, this low-carrier-scattering phonon strategy diversified across four major interface classes: (i) amorphous boron, boride/silicide frameworks, and nanoscale oxides or ceramics ($\mathrm{Sb}_2\mathrm{O}_3$, $\mathrm{HfO}_2$, $\mathrm{MgO/VO}_2$, $\mathrm{ZnSnO}_3$, and mesoporous carbon/ceramic inclusions) [240–249]; (ii) intrinsic Sb-rich nanoprecipitates, core–shell chalcogenides, and complex telluride/selenide dispersions ($\mathrm{PbTe@C}$, $\mathrm{Cu}_8\mathrm{GeSe}_6$, and semi-coherent interfacial phases) [250–262]; (iii) 2D van der Waals heterostructures and halide perovskite modifiers (MXenes, $\mathrm{WSe}_2$, $\mathrm{CsPbI}_3$, and atomistic van der Waals surface dynamics) [263–266]; and (iv) sub-nanometer polyoxometalate clusters, single-atom/1 nm co-modifiers, organic–inorganic hybrids, and magnetocaloric-coupled interfaces [267–273]. Crucially, our inelastic Lorenz stress test shows that **semi-coherent interfaces and dense defect/dislocation networks** (rather than trace insulating oxides that primarily perturb carrier density) account for most pairs whose $\kappa_{\mathrm{res}}$ drop survives asymmetric $f \in [0.70, 1.00]$ bounds.

### 5.3 Paradigm 3: Texture Reconstruction and Basal-Plane Mobility Restoration

Because randomizing grain orientations during conventional ball milling sacrifices roughly $30\%\text{–}45\%$ of basal-plane weighted mobility $\mu_W$, restoring strong $(00l)$ crystallographic texture in fine-grained polycrystals offers a potent, carrier-neutral path to lifting $B_{\mathrm{SPB}}$ at room temperature [274–281]. Hot forging, multi-pass hot extrusion, and repetitive plastic deformation align $(00l)$ planes perpendicular to the forging axis while dynamically recrystallizing fine subgrains and dislocation walls—improving mechanical toughness and basal-plane carrier mobility, provided electrical and thermal properties are verified strictly along the identical axis and carrier concentration is concurrently regulated [7,8,33,185,282–284]. Complementary additive and scalable routes—including SLM/LPBF, direct ink writing, additive screen printing, spark-plasma inhomogeneity control, and mixed-grain-size architectures—increasingly integrate directional grain alignment directly into net-shape leg fabrication [20,215,216,285–292].

### 5.4 Paradigm 4: Moderate Plateau Engineering for Dual-Mode Cooling and Harvesting

Where applications span both ambient refrigeration and moderate waste-heat recovery ($290\text{–}420\;\mathrm{K}$), moderate carrier stabilization coupled with subtle compositional band-gap tuning—such as Sb-rich $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$ [21,293], minor Se substitution [22,294], high-entropy or multi-element alloying [295–300], and defect suppression—creates a broad plateau retaining $zT_{300\;\mathrm{K}} = 1.15\text{–}1.35$ alongside high $zT_{\mathrm{avg}}(300\text{–}450\;\mathrm{K}) \ge 1.25$. In particular, Zhao et al. (2025) [21] achieved $zT_{300\;\mathrm{K}} = 1.16$ and $zT_{\mathrm{avg}}(300\text{–}350\;\mathrm{K}) = 1.23$ in defect-suppressed pristine $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$ ($T_{\max} = 373\;\mathrm{K}$) while delivering $70.4\;\mathrm{K}$ single-stage cooling at $T_h = 300\;\mathrm{K}$. Additional recent studies highlight low-temperature transport extensions, radiation resilience, and machine-learning-assisted composition screening [301–306].

![Process-mechanism synergy and SPB quality factor landscape for room-temperature peak return](../figures/Fig9_Process_Mechanism_QualityFactor.png)

**Figure 9. Process–mechanism landscape and SPB quality factor decomposition in p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$.** **(a)** Room-temperature weighted mobility $\mu_W$ versus SPB residual thermal conductivity $\kappa_{\mathrm{res,SPB}}$ across the high-confidence p-BST core grouped by cleaned synthesis routes (with iso-$B_{\mathrm{SPB}}$ contours $0.25\text{–}1.30$), showing wide intra-route overlap rather than dominance by any single sintering apparatus. **(b)** Transport decomposition of $zT_{300\;\mathrm{K}}$ against $B_{\mathrm{SPB}}(300\;\mathrm{K})$ across 66 complete p-BST core records ($\rho = +0.837$, $p = 2.0\times 10^{-18}$; noting shared $S, \sigma, \kappa$ variables and showing $n = 5$ RT-only/unreported-$T_{\max}$ entries as hollow gray squares rather than imputed temperature fills). **(c)** Strip summary of paired peak-temperature shifts ($\Delta T_{\max}$, left-shift $\le -10\;\mathrm{K}$ in teal vs. right-shift $\ge +10\;\mathrm{K}$ in brick-red, vertical bars marking group medians) across mechanism families.

### 5.5 The Matching n-Type Counterpart: Suppressing the Donor-Like Effect and Texture Loss in $\mathrm{Bi}_2\mathrm{Te}_{3-x}\mathrm{Se}_x$

Because every Peltier couple pairs a p-type BST leg with an n-type leg, progress in p-type room-temperature $zT$ is severely bottlenecked if n-type $\mathrm{Bi}_2\mathrm{Te}_{3-x}\mathrm{Se}_x$ (n-BTS) lags behind or peaks at an incompatible temperature [38]. Across the 19 curated n-BTS companion records in our database (spanning 1995–2026), median $T_{\max}$ sits at **$350.0\;\mathrm{K}$** ($n = 13$), median $zT_{\max} = 1.00$ ($n = 15$), and median $zT_{300\;\mathrm{K}} = 0.93$ ($n = 10$)—consistently $15\%\text{–}25\%$ below state-of-the-art p-BST.

The physical asymmetry is rooted in two intertwined obstacles [30,69,307–310]: first, n-BTS exhibits stronger electronic anisotropy than p-BST (basal-to-$c$ conductivity ratio $\sim 4\text{–}6$), causing random polycrystalline sintering to suffer severe mobility collapse [311–313]; second, the **donor-like effect** during mechanical pulverization and deformation—compounded by air/oxygen-adsorption chemistry in air-processed powders [69]—over-dopes n-BTS with excess donor electrons, collapsing $S_{300\;\mathrm{K}}$ and shoving $T_{\max}$ into the $400\text{–}440\;\mathrm{K}$ range [40,314–316]. Recent 2022–2026 breakthroughs have begun overturning this bottleneck through four coordinated advances: (i) fast extrusion, point-defect mediation, and Cu-stabilized two-step hot deformation—for instance, Li et al. (2024) [222] separated Cu-doped hot-deformed $\mathrm{Cu}_{0.01}\mathrm{Bi}_2\mathrm{Te}_{2.7}\mathrm{Se}_{0.3}$ ($zT_{300\;\mathrm{K}}$ climbing from $0.96$ to $1.14$, $zT_{\max} = 1.27$ at $373\;\mathrm{K}$) from undoped hot-deformed controls while validating a full 127-pair macro cooler ($65.0\;\mathrm{K}$ at $300\;\mathrm{K}$, $83.4\;\mathrm{K}$ at $350\;\mathrm{K}$) [317–319]; (ii) Cu intercalation, lattice plainification, and modulation doping pushing ambient $zT_{300\;\mathrm{K}}$ to **$1.10\text{–}1.42$** at $T_{\max} = 300\text{–}350\;\mathrm{K}$ [320–324]; (iii) van der Waals gap corrugation to decouple heat and charge transport ($zT_{\max} = 1.43$ at $350\;\mathrm{K}$) [325]; and (iv) emerging n-type $\mathrm{Mg}_3(\mathrm{Bi},\mathrm{Sb})_2$ alternatives delivering competitive ambient cooling performance [9,326,327]. Earlier n-type and companion thin-film studies laid essential groundwork for Se alloying and interfacial transport [328–336].

---

## 6. From Material $zT_{\mathrm{RT}}$ to Practical Solid-State Cooling: p–n Coupling, Interface Derating, and Thermal Stability

### 6.1 Exact Harmonic p–n Coupled Cooling Model and Its Physical Premises

Evaluating whether a high-$zT$ p-type BST alloy genuinely advances ambient refrigeration requires translating material-level figures of merit into the maximum no-load cooling differential $\Delta T_{\max} = T_h - T_c$ of a complete p–n thermocouple under fixed heat-sink temperature $T_h \approx 300\;\mathrm{K}$. Estimating module performance from the p-leg $zT_p$ alone systematically overstates cooling capability by $10\text{–}20\;\mathrm{K}$ whenever the paired n-type leg remains near commercial benchmarks ($zT_n \approx 0.70\text{–}0.90$). Under optimal leg cross-sectional area matching ($A_p/A_n = \sqrt{\rho_p \kappa_n / (\rho_n \kappa_p)}$) and approximately symmetric Seebeck magnitudes ($S_p \approx -S_n$, so $|S_p| \approx |S_n|$), the exact thermocouple figure of merit $Z_{\mathrm{pair}} = (S_p - S_n)^2 / (\sqrt{\kappa_p/\sigma_p} + \sqrt{\kappa_n/\sigma_n})^2$ simplifies directly to the **exact harmonic form**:

$$(zT)_{\mathrm{pair}} = \frac{4}{\left(1/\sqrt{(zT)_p} + 1/\sqrt{(zT)_n}\right)^2}$$

and the ideal single-stage maximum cooling differential under a fixed hot-side temperature $T_h$ is determined by solving the **self-consistent quadratic cold-side equation**:

$$\Delta T_{\max,\mathrm{ideal}} = T_h - T_c = \frac{1}{2} Z_{\mathrm{pair}} T_c^2, \qquad Z_{\mathrm{pair}} = \frac{(zT)_{\mathrm{pair}}}{(T_h + T_c)/2}$$

Two explicit physical premises govern this model. First, $(zT)_{\mathrm{pair}}$ is strictly weighted toward the weaker leg—unlike an arithmetic mean of $\sqrt{zT}$, which overstates asymmetric couples—and assumes $|S_p| \approx |S_n|$ under optimal area matching. Second, substituting single-point $300\;\mathrm{K}$ values $(zT)_{p,\mathrm{RT}}$ and $(zT)_{n,\mathrm{RT}}$ omits sub-ambient $zT(T)$ roll-off as the cold junction drops toward $T_c \approx 219\text{–}240\;\mathrm{K}$, making $\Delta T_{\max,\mathrm{ideal}}$ a **static $300\;\mathrm{K}$ thermodynamic ceiling** rather than a full temperature-integrated finite-element simulation. This second premise underscores why routine sub-ambient characterization ($200\text{–}250\;\mathrm{K}$) is essential for cooling materials (Section 7).

### 6.2 Empirical Reconciliation of Single-Stage Peltier Modules and the Kim 2015 Benchmark

Applying this exact harmonic model across **19 experimental single-stage Peltier module tests** (**12 near-ambient tests** at $T_h = 298\text{–}303\;\mathrm{K}$ across 9 publications plus 7 elevated-$T_h$ tests at $323\text{–}350\;\mathrm{K}$; **Table 3**, **Fig. 10a**) reconciles diverse module scales and fabrication routes within a tight physical envelope [8,9,17,20–22,222,263,322]. Where studies paired an advanced p-leg with a commercial n-type $\mathrm{Bi}_2\mathrm{Te}_{2.7}\mathrm{Se}_{0.3}$ leg without reporting exact $zT_n(T)$, we bracket $zT_n \in [0.70, 0.90]$ (midpoint $0.80$).

**Table 3. Exact harmonic p–n coupled audit of 12 experimental single-stage Peltier cooling modules at $T_h = 298\text{–}303\;\mathrm{K}$.**

| Study & Module Architecture | $T_h$ (K) | p-Leg $zT_{p,\mathrm{RT}}$ ($T_{\max}$) | Paired n-Leg $zT_n$ Basis | Midpoint $(zT)_{\mathrm{pair}}$ | Ideal $\Delta T_{\max,\mathrm{ideal}}$ [Bound] (K) | Measured $\Delta T_{\max,\mathrm{exp}}$ (K) | Midpoint Retention $\eta_{\Delta T}$ [Bracket] |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| Kim et al. (2015) Te-MS (127-pair) [17] | 300 | 1.72* (320 K) | Commercial $[0.70, 0.90]$ | 1.131 | **94.5** [90.2–98.3] | **81.0** | **85.7%** [82.4–89.9%] |
| Kim et al. (2015) Commercial Ingot (127-pair) [17] | 300 | 1.00 (320 K) | Commercial $[0.70, 0.90]$ | 0.892 | **81.9** [78.2–85.1] | **70.0** | **85.5%** [82.3–89.5%] |
| Zhao et al. (2025) $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$ (7-pair) [21] | 300 | 1.16 (373 K) | Commercial $[0.70, 0.90]$ | 0.955 | **85.4** [81.6–88.8] | **70.4** | **82.4%** [79.3–86.3%] |
| Zhuang et al. (2024) Micro-TEC (18-pair) [8] | 298 | 1.35 (348 K) | Commercial $[0.70, 0.90]$ | 1.022 | **88.4** [84.4–91.9] | **69.6** | **78.7%** [75.7–82.5%] |
| Qiu et al. (2019) Macro-SLM (127-pair) [20] | 300 | 1.04 (316 K) | ZM n-leg $[0.70, 0.90]$ | 0.908 | **82.8** [79.1–86.1] | **64.8** | **78.2%** [75.3–81.9%] |
| Li et al. (2026) ZnSb-Se BST (7-pair) [22] | 303 | 1.35 (353 K) | Commercial $[0.70, 0.90]$ | 1.022 | **89.9** [85.8–93.5] | **70.0** | **77.9%** [74.9–81.6%] |
| Qiu et al. (2019) Macro-ZM Ref (127-pair) [20] | 300 | 0.98 (320 K) | ZM n-leg $[0.70, 0.90]$ | 0.883 | **81.4** [77.8–84.5] | **63.1** | **77.6%** [74.7–81.2%] |
| Qiu et al. (2019) Micro-SLM (28-pair) [20] | 300 | 1.04 (316 K) | SPS n-leg† $[0.70, 0.90]$ | 0.908 | **82.8** [79.1–86.1] | **61.8** | **74.6%** [71.8–78.1%] |
| Liu et al. (2025) Cu-doped n-BTS (7-pair) [322] | 303 | 1.00 (320 K) | **Measured $1.25$** $[1.15, 1.30]$ | 1.115 | **94.6** [92.5–95.6] | **70.1** | **74.1%** [73.3–75.8%] |
| Jin et al. (2024) $0.50\;\mathrm{mol\%}\;\mathrm{CsPbI}_3$-BST (7-pair) [263] | 298 | 1.28 (398 K) | Commercial $[0.70, 0.90]$ | 0.998 | **87.2** [83.2–90.6] | **64.0** | **73.4%** [70.6–76.9%] |
| Yang et al. (2022) $\mathrm{Mg}_3\mathrm{Bi}_2$ n-leg (7-pair) [9] | 300 | 1.05 (320 K) | Reported $[0.70, 0.85]$ | 0.881 | **81.3** [79.4–84.7] | **59.0** | **72.6%** [69.6–74.4%] |
| Li et al. (2024) 2-step HD Cu-nBTS (127-pair) [222] | 300 | 1.00 (320 K) | **Measured $1.14$** $[1.10, 1.18]$ | 1.067 | **91.3** [90.4–92.2] | **65.0** | **71.2%** [70.5–71.9%] |

*\*Kim et al. (2015) material-level $zT_{\mathrm{RT}} = 1.72$ is flagged as an unverified-axis reference because measurement directions were not reported at the material level; its 127-pair commercial-scale module ($\Delta T_{\max} = 81.0\;\mathrm{K}$ at $T_h = 300\;\mathrm{K}$) inherently passes heat and current co-axially along each leg. †In Qiu et al. (2019), the 28-pair micro-SLM cooler used an SPS n-leg (differing from the ZM n-leg in the 127-pair macro coolers).*

Three quantitative insights emerge directly from **Table 3** and **Fig. 10a**:

1. **Consistent $71.2\%\text{–}85.7\%$ midpoint retention envelope**: Under exact harmonic p–n coupling, all 12 near-ambient modules sit inside a midpoint retention band of $\eta_{\Delta T} = \Delta T_{\max,\mathrm{exp}} / \Delta T_{\max,\mathrm{ideal}} = 71.2\%\text{–}85.7\%$ (full $zT_n$-bracket range $69.6\%\text{–}89.9\%$). Well-matched macro-modules and low-resistance compact coolers (Kim 2015, Zhao 2025, Zhuang 2024, Qiu 2019 Macro-SLM) reach $77.6\%\text{–}85.7\%$, whereas higher-resistance modules (such as Li 2024's $2.67\;\Omega$ prototype vs. $2.0\;\Omega$ commercial reference, Jin 2024, Yang 2022, and Qiu 2019's SPS-n-leg Micro-SLM) cluster near $71.2\%\text{–}74.6\%$ due to elevated contact/internal resistance and parasitic heat leaks.
2. **Distinguishing material-level and device-level evidence in Kim 2015**: Although Kim et al.'s (2015) material-level $zT_{\mathrm{RT}} = 1.72$ remains an unverified-axis reference (Sections 4.3 and 5.2), their **127-pair commercial-scale module achieved $\Delta T_{\max,\mathrm{exp}} = 81.0\;\mathrm{K}$** at $T_h = 300\;\mathrm{K}$—a $+11\;\mathrm{K}$ jump over the $70\;\mathrm{K}$ commercial ingot baseline [17], sitting at $85.7\%$ ($82.4\%\text{–}89.9\%$) of the $94.5\;\mathrm{K}$ harmonic ceiling and providing independent co-axial device validation.
3. **Mandatory $T_h = 300\;\mathrm{K}$ reporting baseline**: Elevating the hot-side heat sink from $298\text{–}300\;\mathrm{K}$ to $347\text{–}350\;\mathrm{K}$ raises measured $\Delta T_{\max}$ by $+16\text{–}20\;\mathrm{K}$ in the identical module—from $59.0\;\mathrm{K}$ to $76.0\;\mathrm{K}$ in Yang et al. (2022) [9], $64.0\;\mathrm{K}$ to $81.0\;\mathrm{K}$ in Jin et al. (2024, whose $0.50\;\mathrm{mol\%}\;\mathrm{CsPbI}_3/\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ leg peaks at $398\;\mathrm{K}$ with $zT_{298\;\mathrm{K}} = 1.28$ and $zT_{347\;\mathrm{K}} = 1.47$) [263], $65.0\;\mathrm{K}$ to $83.4\;\mathrm{K}$ in Li et al. (2024) [222], $70.4\;\mathrm{K}$ to $86.4\;\mathrm{K}$ in Zhao et al. (2025) [21], and $69.6\;\mathrm{K}$ to $89.3\;\mathrm{K}$ in Zhuang et al. (2024) [8]—driven jointly by $T_c^2$ scaling and higher leg $zT$ at elevated $T_h$. Benchmarking ambient refrigeration therefore requires reporting strictly at $T_h = 300\;\mathrm{K}$.

### 6.3 Static 300 K Sensitivity Scenarios: Near-Ambient $zT_{300\;\mathrm{K}}$ and n-Leg Matching Versus Peak Placement

To test how material-level room-temperature performance and n-type matching translate into practical cooling—without over-claiming dynamic sub-ambient causality from a single-point model—we evaluated **24 static $300\;\mathrm{K}$ sensitivity scenarios** at $T_h = 300\;\mathrm{K}$ and representative $80\%$ retention ($\eta_{\Delta T} = 0.80$), pairing three distinct p-BST regimes against commercial ($zT_n = 0.80$) and advanced ($zT_n = 1.20$) n-BTS legs (**Fig. 10b**):

- **Right-shifted alloys with depressed near-RT $zT$**: When pushing $T_{\max}$ upward erodes ambient $zT_{\mathrm{RT}}$, practical cooling drops sharply—Qin 2022 nanotwinned BST ($T_{\max} = 473\;\mathrm{K}$, $zT_{303\;\mathrm{K}} = 0.61$) projects **$55.7\;\mathrm{K}$** with commercial n-BTS ($62.7\;\mathrm{K}$ with advanced n-BTS), Bano 2021 Ni-doped BST ($T_{\max} = 433\;\mathrm{K}$, $zT_{\max} = 1.38$, $zT_{313\;\mathrm{K}} = 0.72$) projects **$59.0\;\mathrm{K}$** ($66.6\;\mathrm{K}$), and Xing 2021 ($380\;\mathrm{K}$, $zT_{\mathrm{RT}} = 0.89$) reaches **$63.2\;\mathrm{K}$** ($71.5\;\mathrm{K}$).
- **Right-shifted alloys with high quality factor ($B_{\mathrm{SPB}}$) and strong $zT_{\mathrm{RT}}$**: Conversely, right-shifting does *not* doom ambient cooling when the entire $zT(T)$ curve is lifted by a superior quality factor—**Jin 2024** ($T_{\max} = 398\;\mathrm{K}$, $zT_{298\;\mathrm{K}} = 1.28$; empirically $+30\%$ higher module $\Delta T_{\max}$ than pristine) projects **$70.2\;\mathrm{K}$** ($79.6\;\mathrm{K}$ with $zT_n = 1.20$), **Shin 2018** ($396\;\mathrm{K}$, $zT_{\mathrm{RT}} = 1.35$) projects **$71.2\;\mathrm{K}$** ($80.8\;\mathrm{K}$), and **Zhou 2025** ($375\;\mathrm{K}$, $zT_{\mathrm{RT}} = 1.673$) [18] reaches **$75.1\;\mathrm{K}$** ($85.3\;\mathrm{K}$).
- **RT-anchored / left-shifted alloys**: Anchoring $T_{\max}$ near ambient maximizes the room-temperature fraction harvested from a given $B_{\mathrm{SPB}}$: Cao 2025 ($343\;\mathrm{K}$, $zT_{\mathrm{RT}} = 0.93$) yields **$64.1\;\mathrm{K}$** ($72.5\;\mathrm{K}$), Qiu 2019 ($316\;\mathrm{K}$, $zT_{\mathrm{RT}} = 1.04$) yields **$66.3\;\mathrm{K}$** ($75.0\;\mathrm{K}$), Nozariasbmarz 2020 Type (I)-p ($303\;\mathrm{K}$ LBC, $zT_{\mathrm{RT}} = 1.32$) and Shen 2010 ($300\;\mathrm{K}$, cross-axis*) each project **$70.8\;\mathrm{K}$** ($80.3\;\mathrm{K}$), and Kim 2015 ($320\;\mathrm{K}$, material axis unverified*, $zT_{\mathrm{RT}} = 1.72$) reaches **$75.6\;\mathrm{K}$** ($85.9\;\mathrm{K}$).

This balanced comparison resolves a critical subtlety: static $300\;\mathrm{K}$ modeling does **not** prove that peak left-shift alone guarantees a fixed cooling increment regardless of $B_{\mathrm{SPB}}$; rather, it demonstrates that **practical $\Delta T_{\max}$ is governed directly by $(zT_{p,\mathrm{RT}}, zT_{n,\mathrm{RT}})$ (plus unmeasured sub-ambient curvature)**—so peak right-shift penalizes refrigeration whenever it sacrifices $zT_{\mathrm{RT}}$, while combining high $B_{\mathrm{SPB}}$ with near-RT peak placement extracts the maximum ambient cooling ceiling from a given material family.

### 6.4 Interfacial Contact Resistance, Mechanical Integrity, and Long-Term Aging Stability

Turning laboratory cooling prototypes into commercial modules also confronts non-material industrial hurdles—manufacturability, cost, mechanical yield, and long-term reliability (longitudinal commercial adoption statistics lie outside the academic publication corpus)—alongside three direct physical bottlenecks:

1. **The harmonic n-leg bottleneck**: Because $(zT)_{\mathrm{pair}}$ weights the weaker leg harmonically (**Fig. 10c**), elevating $zT_{n,\mathrm{RT}}$ from $0.80$ to $1.20$ adds **$+7.0\text{–}10.3\;\mathrm{K}$** of practical $\Delta T_{\max}$ across the p-leg range—often matching or exceeding aggressive p-leg upgrades. Liu et al. (2025) [322] verified this experimentally by pairing a Cu-doped n-BTS leg ($zT_{300\;\mathrm{K}} = 1.30$) with an ordinary commercial p-BST leg ($zT_{300\;\mathrm{K}} \approx 1.0$) to achieve $70.1\;\mathrm{K}$ in a compact 7-pair module, while Li et al. (2024) [222] demonstrated full-scale 127-pair integration with hot-deformed Cu-doped n-BTS.
2. **Contact resistance and diffusion barriers**: Because module derating scales with $1/(1 + 2 \rho_c / (\rho_{\mathrm{leg}} L_{\mathrm{leg}}))$, miniaturized micro-TECs ($L_{\mathrm{leg}} \le 1\;\mathrm{mm}$) demand low specific contact resistivities alongside mechanically sound diffusion barriers such as GeNi, electroplated Ni, or dicing-free direct bonding [290,327,337–340].
3. **Excess-Te aging instability**: A crucial reliability warning emerges from Cao et al. (2025) [205]: while adding $3\;\mathrm{wt\%}$ excess Te successfully pulls $T_{\max}$ leftward by $-50\;\mathrm{K}$ in zone-melted BST, free intergranular Te migrates during $1000\;\mathrm{h}$ thermal aging toward the Ni metallization layer, accelerating the growth of brittle, high-resistance $\mathrm{NiTe}$ intermetallic seams and causing contact-resistance drift. Consequently, **room-temperature peak engineering must avoid relying solely on unbound mobile Te precipitates**, favoring lattice-stabilized stoichiometric tuning, post-annealed antisite control, and inert diffusion barriers.

![p-n coupled single-stage cooling validation, counterfactuals, and 2D co-design contours](../figures/Fig10_Device_Cooling_Codesign.png)

**Figure 10. Translating room-temperature $zT_{\mathrm{RT}}$ into single-stage Peltier cooling $\Delta T_{\max}$ via exact harmonic p–n coupled co-design.** **(a)** Experimental $\Delta T_{\max,\mathrm{exp}}$ versus midpoint harmonic couple figure of merit $(zT)_{\mathrm{pair}}$ across 12 near-ambient modules ($T_h = 298\text{–}303\;\mathrm{K}$, 9 studies), plotted against the self-consistent quadratic ceiling ($100\%$) and empirical $72\%\text{–}86\%$ retention band (exact midpoint range $71.2\%\text{–}85.7\%$); horizontal error bars span the n-leg sensitivity interval (commercial $zT_n \in [0.70, 0.90]$ or reported ranges). **(b)** Static $300\;\mathrm{K}$ sensitivity scenarios ($T_h = 300\;\mathrm{K}$, $80\%$ retention, exact harmonic formula) comparing RT-anchored alloys ($\le 320\;\mathrm{K}$), high-$zT_{\mathrm{RT}}$ right-shifted alloys (Jin 2024, Shin 2018, Zhou 2025), and low-$zT_{\mathrm{RT}}$ right-shifted alloys (Xing 2021, Bano 2021† using $313\;\mathrm{K}$ start, Qin 2022) under commercial ($zT_n = 0.80$) and advanced ($zT_n = 1.20$) n-legs (*flagging material-level axis caveats on Shen 2010 and Kim 2015). **(c)** Two-dimensional practical $\Delta T_{\max}$ contour map over $(zT_{p,\mathrm{RT}}, zT_{n,\mathrm{RT}})$ at $T_h = 300\;\mathrm{K}$ ($80\%$ retention), illustrating commercial baselines ($65\text{–}70\;\mathrm{K}$), recent n-leg prototypes (Li 2024, Liu 2025), Kim 2015*, and the matched p–n co-design zone ($\Delta T_{\max} \ge 80\text{–}85\;\mathrm{K}$).

---

## 7. Outlook and Co-Design Framework for Next-Generation Room-Temperature Thermoelectric Cooling

Four decades of $\mathrm{Bi}_2\mathrm{Te}_3$ research teach a grounded strategic lesson: the stagnation of commercial ambient Peltier cooling around $\Delta T_{\max} \approx 65\text{–}72\;\mathrm{K}$ reflects not a fundamental failure of thermoelectric physics, but a prolonged mismatch between laboratory evaluation criteria and refrigeration physics—prioritizing mid-temperature $zT_{\max}$ at $375\text{–}470\;\mathrm{K}$ while under-investing in near-ambient carrier positioning, matched n-type legs, sub-ambient characterization, and reproducible metrology. Rather than prescribing speculative long-term numerical thresholds, **Table 4** distills an actionable **material–metrology–device co-design and minimum reporting framework** grounded directly in the quantitative diagnostics of this review.

**Table 4. Actionable material, metrology, and device co-design framework for room-temperature thermoelectric cooling.**

| Co-Design Dimension | Observed Field Baseline (This Audit) | Recommended Design Principle & Reporting Standard | Primary Physical & Engineering Levers |
| :--- | :--- | :--- | :--- |
| **p-Type BST Peak & Carrier Positioning** | Core median $T_{\max} = 363\text{–}373\;\mathrm{K}$; right-shifted pairs lag peak gains by $-12.5\;\mathrm{pp}$ at RT | Calibrate $p_H$ **within each alloy system** (leveraging $\Delta\ln p_H \leftrightarrow \Delta T_{\max}$) to maximize integrated cooling-band $zT$ rather than headline $zT_{\max}$ | Stabilized Bi:Sb stoichiometry, inert-atmosphere handling, and post-annealing without mobile unbound Te seams |
| **p-Type Quality Factor ($B_{\mathrm{SPB}}$)** | p-BST core median $\mu_W = 432\;\mathrm{cm^2\,V^{-1}\,s^{-1}}$, $\kappa_{\mathrm{res,SPB}} = 0.55\;\mathrm{W\,m^{-1}\,K}^{-1}$, $B_{\mathrm{SPB}} = 0.53$ | Raise $\mu_W / \kappa_L$ via carrier-benign routes whose $\kappa_{\mathrm{res}}$ reduction survives asymmetric inelastic Lorenz bounds | Basal texture restoration (extrusion/forging/SLM) + semi-coherent interfaces and dislocation/defect engineering |
| **Matching n-Type Leg (n-BTS / $\mathrm{Mg}_3\mathrm{Bi}_2$)** | n-BTS median $zT_{300\;\mathrm{K}} = 0.93$; commercial $zT_n \approx 0.75\text{–}0.85$ bottlenecks harmonic $(zT)_{\mathrm{pair}}$ | Co-develop n-legs matched in both near-ambient $zT(T)$ profile and mechanical strength to unlock $+7\text{–}10\;\mathrm{K}$ couple gains | Donor-like- and oxidation-suppressed extrusion, Cu-intercalated lattice plainification, or $\mathrm{Mg}_3(\mathrm{Bi},\mathrm{Sb})_2$ |
| **Minimum Metrology & Reporting Checklist** | $42\%$ omit axis; $10/10$ verified-start $\le 310\;\mathrm{K}$ peaks left-censored; constant-$L_0$ underestimates $\kappa_{\mathrm{res}}$ by $41\%$ | Report **$200\text{–}400\;\mathrm{K}$ sub-ambient sweeps**, co-axial tensor verification, $\pm 5\%$ closure, $L_{\mathrm{SPB}}$ + $f \in [0.70, 1.00]$ bounds, and replicate variance | Combined PPMS/Harman + ZEM/LFA overlap; machine-readable raw curve archiving |
| **Single-Stage Module Evaluation ($T_h = 300\;\mathrm{K}$)** | Midpoint retention $71.2\%\text{–}85.7\%$; elevated-$T_h$ tests inflate $\Delta T_{\max}$ by $+16\text{–}20\;\mathrm{K}$ | Benchmark strictly at **$T_h = 300\;\mathrm{K}$** alongside fixed-$\Delta T$ cooling power ($Q_c$), COP, specific contact resistivity $\rho_c$, and $>1000\;\mathrm{h}$ aging stability | Matched p–n leg geometry, low-$\rho_c$ GeNi/refractory diffusion barriers suppressing $\mathrm{NiTe}$ growth |

1. **Alloy-specific carrier anchoring paired with stress-tested $B_{\mathrm{SPB}}$ enhancement**: Because cross-study carrier densities vary across Bi:Sb compositions and scattering regimes, cooling-grade p-BST should be tuned via systematic within-study $p_H$ sweeps—verifying that $T_{\max}$ sits inside the intended cooling envelope without sacrificing $S_{300\;\mathrm{K}}$—while elevating $B_{\mathrm{SPB}}$ through basal texture recovery and carrier-benign phonon scattering that remains stable against intergranular Te migration.
2. **Closing the sub-ambient ($200\text{–}250\;\mathrm{K}$) characterization blind spot**: As highlighted by both our explicit peak-topology audit ($10/10$ verified-start p-BST peaks at $\le 310\;\mathrm{K}$ are left-boundary censored at $\ge 295\;\mathrm{K}$, and only Navrátil 1996 among 46 curves covers $250\text{–}320\;\mathrm{K}$) and our Section 6 static ceiling caveat, starting characterization at $300\;\mathrm{K}$ leaves the entire cold-side operating regime unmeasured. Routine $200\text{–}400\;\mathrm{K}$ characterization (integrating cryogenic Harman or PPMS thermal transport with ZEM/LFA sweeps) will eliminate left-boundary ambiguity and enable genuine temperature-integrated cold-side modeling.
3. **Mandatory metrological transparency**: Future manuscripts claiming high ambient $zT_{\mathrm{RT}}$ should report (i) co-directional verification (or complete $\perp$ and $\parallel$ tensors), (ii) algebraic closure within $\pm 5\%$ for both control and modified specimens, (iii) exact elastic $L_{\mathrm{SPB}}$ and inelastic $f \in [0.70, 1.00]$ stress-test bounds whenever $\kappa_L$ suppression is claimed, and (iv) replicate sample statistics alongside full dose series to mitigate multi-dose winner's curse.
4. **Synchronized p–n module and multi-metric device benchmarking**: Because harmonic coupling ties module capability tightly to the weaker leg, advancing real-world Peltier coolers requires co-optimizing p-BST and n-BTS (or $\mathrm{Mg}_3\mathrm{Bi}_2$) legs under matched temperature profiles, evaluating modules at standardized $T_h = 300\;\mathrm{K}$ not only by no-load $\Delta T_{\max}$ but also by cooling power density $Q_c$, COP at finite $\Delta T$, barrier-protected contact resistivity, and $>1000\;\mathrm{h}$ thermal-cycling stability.

By uniting four decades of historical context, paired-control transport re-evaluation, and exact harmonic device modeling, this framework charts a realistic, verifiable path for bismuth telluride thermoelectrics to convert record material physics into durable advances in solid-state room-temperature refrigeration.

---

## Data and Code Availability

All Crossref-verified bibliographic records (390 verified DOIs, comprising 377 primary studies and 13 benchmark reviews/methodology foundations, of which 340 unique references are cited in this review), the curated 215-record peak-migration database, the 46 deduplicated unextrapolated $zT(T)$ curves (383 extracted points across 21 studies, tagged by extraction provenance), the SPB and inelastic Lorenz ($f \in [0.70, 1.00]$) recalculation tables, the 19-test module cooling validation and 24-scenario static $300\;\mathrm{K}$ sensitivity datasets, and the complete Python analysis and figure-generation scripts are openly archived within the repository accompanying this manuscript (see Supplementary Information Section S5 for complete file schemas and reproduction commands).

## Conflict of Interest

The authors declare no competing financial or non-financial interests.


## References

[1] G. Jeffrey Snyder et al. Complex thermoelectric materials. *Nature Materials* (2008). https://doi.org/10.1038/nmat2090

[2] Jun Pei et al. Bi2Te3-based applied thermoelectric materials: research advances and new challenges. *National Science Review* (2020). https://doi.org/10.1093/nsr/nwaa259

[3] Ian T. Witting et al. The Thermoelectric Properties of Bismuth Telluride. *Advanced Electronic Materials* (2019). https://doi.org/10.1002/aelm.201800904

[4] Qing Shi et al. Comprehensive Insight into p -Type Bi 2 Te 3 -Based Thermoelectrics near Room Temperature. *ACS Applied Materials & Interfaces* (2022). https://doi.org/10.1021/acsami.2c13109

[5] Weng Pin Wong et al. Bismuth telluride-based thermoelectric generators: Advances in synthesis, performance enhancement, and device applications. *Journal of Power Sources* (2025). https://doi.org/10.1016/j.jpowsour.2025.237722

[6] Zhongliang Ouyang et al. Modelling of segmented high-performance thermoelectric generators with effects of thermal radiation, electrical and thermal contact resistances. *Scientific Reports* (2016). https://doi.org/10.1038/srep24123

[7] Yuxin Sun et al. High Performance BiSbTe Alloy for Superior Thermoelectric Cooling. *Advanced Functional Materials* (2023). https://doi.org/10.1002/adfm.202301423

[8] Hua-Lu Zhuang et al. Strong and efficient bismuth telluride-based thermoelectrics for Peltier microcoolers. *National Science Review* (2024). https://doi.org/10.1093/nsr/nwae329

[9] Jiawei Yang et al. Next-generation thermoelectric cooling modules based on high-performance Mg3(Bi,Sb)2 material. *Joule* (2022). https://doi.org/10.1016/j.joule.2021.11.008

[10] H. Goldsmid et al. Bismuth Telluride and Its Alloys as Materials for Thermoelectric Generation. *Materials* (2014). https://doi.org/10.3390/ma7042577

[11] J.P. Fleurial et al. Thermal properties of high quality single crystals of bismuth telluride—Part I: Experimental characterization. *Journal of Physics and Chemistry of Solids* (1988). https://doi.org/10.1016/0022-3697(88)90182-5

[12] Hyung-Wook Jeon et al. Electrical and thermoelectrical properties of undoped Bi2Te3-Sb2Te3 and Bi2Te3-Sb2Te3-Sb2Se3 single crystals. *Journal of Physics and Chemistry of Solids* (1991). https://doi.org/10.1016/0022-3697(91)90151-o

[13] J. Navrátil et al. Thermoelectric properties of p-type antimony bismuth telluride alloys prepared by cold pressing. *Materials Research Bulletin* (1996). https://doi.org/10.1016/s0025-5408(96)00149-3

[14] Bed Poudel et al. High-Thermoelectric Performance of Nanostructured Bismuth Antimony Telluride Bulk Alloys. *Science* (2008). https://doi.org/10.1126/science.1156446

[15] Yi Ma et al. Enhanced Thermoelectric Figure-of-Merit in p-Type Nanostructured Bismuth Antimony Tellurium Alloys Made from Elemental Chunks. *Nano Letters* (2008). https://doi.org/10.1021/nl8009928

[16] Wenjie Xie et al. Unique nanostructures and enhanced thermoelectric performance of melt-spun BiSbTe alloys. *Applied Physics Letters* (2009). https://doi.org/10.1063/1.3097026

[17] Sang Il Kim et al. Dense dislocation arrays embedded in grain boundaries for high-performance bulk thermoelectrics. *Science* (2015). https://doi.org/10.1126/science.aaa4166

[18] Min Zhou et al. Ultrahigh thermoelectricity obtained in classical BiSbTe alloy processed under super-gravity. *Nature Communications* (2025). https://doi.org/10.1038/s41467-025-62611-2

[19] Ranu Bhatt et al. Strategic control of excess tellurium to achieve high figure-of-merit in Te-rich Bi0.5Sb1.5Te3. *Materials for Renewable and Sustainable Energy* (2025). https://doi.org/10.1007/s40243-024-00293-4

[20] Junhao Qiu et al. 3D Printing of highly textured bulk thermoelectric materials: mechanically robust BiSbTe alloys with superior performance. *Energy & Environmental Science* (2019). https://doi.org/10.1039/c9ee02044f

[21] Qi Zhao et al. Atomic-defect-suppressed pristine p-type Bi0.3Sb1.7Te3 as robust high-performance thermoelectrics for power generation and cooling. *Journal of Materiomics* (2025). https://doi.org/10.1016/j.jmat.2025.101090

[22] Ruiheng Li et al. Coupled Vacancy and Phonon‐Scattering Engineering Drive Defect Evolution Toward Multifunctional High‐Performance Bi 2 Te 3 Thermoelectrics. *Advanced Science* (2026). https://doi.org/10.1002/advs.75529

[23] H. J. Goldsmid et al. Estimation of the thermal band gap of a semiconductor from seebeck measurements. *Journal of Electronic Materials* (1999). https://doi.org/10.1007/s11664-999-0211-y

[24] M.U. Muzaffar et al. Suppressing bipolar effect to broadening the optimum range of thermoelectric performance for p-type bismuth telluride–based alloys via calcium doping. *Materials Today Physics* (2019). https://doi.org/10.1016/j.mtphys.2019.100130

[25] Li-Peng Hu et al. Shifting up the optimum figure of merit of p-type bismuth telluride-based thermoelectric materials for power generation by suppressing intrinsic conduction. *NPG Asia Materials* (2014). https://doi.org/10.1038/am.2013.86

[26] Zhaojun Xu et al. Attaining high mid-temperature performance in (Bi,Sb)2Te3 thermoelectric materials via synergistic optimization. *NPG Asia Materials* (2016). https://doi.org/10.1038/am.2016.134

[27] Sahiba Bano et al. Enhanced thermoelectric performance of Bi0.5Sb1.5Te3 via Ni-doping: A Shift of peak ZT at elevated temperature via suppressing intrinsic excitation. *Journal of Materiomics* (2021). https://doi.org/10.1016/j.jmat.2021.03.003

[28] Haixu Qin et al. Nanotwins Strengthening High Thermoelectric Performance Bismuth Antimony Telluride Alloys. *Advanced Science* (2022). https://doi.org/10.1002/advs.202200432

[29] A. A. Joraide et al. The effect of anisotropy on the electrical properties of compacted semiconductor (Bi2Te3)25-(Sb2Te3)75 powders. *Journal of Applied Physics* (1993). https://doi.org/10.1063/1.353992

[30] P. J. Taylor et al. Room-temperature anisotropic, thermoelectric, and electrical properties of n-type (Bi2Te3)90 (Sb2Te3)5 (Sb2Se3)5 and compensated p-type (Sb2Te3)72 (Bi2Te3)25 (Sb2Se3)3 semiconductor alloys. *Journal of Applied Physics* (1999). https://doi.org/10.1063/1.370589

[31] L. Han et al. Effects of spark plasma sintering conditions on the anisotropic thermoelectric properties of bismuth antimony telluride. *RSC Advances* (2016). https://doi.org/10.1039/c6ra06688g

[32] Babu Madavali et al. Investigation of anisotropy in microstructure and thermoelectric properties of large-scaled p-type Bi–Sb–Te sintered body made by hot pressing. *Journal of Materials Science* (2022). https://doi.org/10.1007/s10853-022-07698-4

[33] Jun-Jie Shen et al. Recrystallization induced in situ nanostructures in bulk bismuth antimony tellurides: a simple top down route and improved thermoelectric properties. *Energy & Environmental Science* (2010). https://doi.org/10.1039/c0ee00012d

[34] Amin Nozariasbmarz et al. Effect of Microwave Processing and Glass Inclusions on Thermoelectric Properties of P-Type Bismuth Antimony Telluride Alloys for Wearable Applications. *Energies* (2020). https://doi.org/10.3390/en13174524

[35] Hyun-Sik Kim et al. Characterization of Lorenz number with Seebeck coefficient measurement. *APL Materials* (2015). https://doi.org/10.1063/1.4908244

[36] Christophe Candolfi et al. Hidden in plain heat: anomalous Lorenz number in the thermoelectric alloy Bi0.4Sb1.6Te3. *Nature Communications* (2025). https://doi.org/10.1038/s41467-025-66578-y

[37] Min Hong et al. Fundamental and progress of Bi 2 Te 3 -based thermoelectric materials. *Chinese Physics B* (2018). https://doi.org/10.1088/1674-1056/27/4/048403

[38] Ian T. Witting et al. The Thermoelectric Properties of n-Type Bismuth Telluride: Bismuth Selenide Alloys Bi2Te3−xSex. *Research* (2020). https://doi.org/10.34133/2020/4361703

[39] Hua‐Lu Zhuang et al. Nanocomposite Strategy toward Enhanced Thermoelectric Performance in Bismuth Telluride. *Small Science* (2025). https://doi.org/10.1002/smsc.202400284

[40] Nirma Kumari et al. Reference compositions for bismuth telluride thermoelectric materials for low-temperature power generation. *Science and Technology of Advanced Materials: Methods* (2025). https://doi.org/10.1080/27660400.2025.2586299

[41] W. Eichler et al. High Field Galvanomagnetic Transport Properties of Sb2Te3 and p‐Type Bi2Te3. *physica status solidi (b)* (1980). https://doi.org/10.1002/pssb.2221010147

[42] J.P. Fleurial et al. Thermal properties of high quality single crystals of bismuth telluride—Part II: Mixed-scattering model. *Journal of Physics and Chemistry of Solids* (1988). https://doi.org/10.1016/0022-3697(88)90183-7

[43] D.M. Rowe et al. The effect of a multivalley energy band structure on the thermoelectric figure of merit. *Journal de Physique Lettres* (1985). https://doi.org/10.1051/jphyslet:0198500460104900

[44] A. Sher et al. Transport properties of thermoelectric materials for coolers. *Journal of Electronic Materials* (1983). https://doi.org/10.1007/bf02651132

[45] Hyun Soo Shin et al. Thermoelectric properties of 25%Bi2Te3-75%Sb2Te3 solid solution prepared by hot-pressing method. *Journal of Physics and Chemistry of Solids* (1997). https://doi.org/10.1016/s0022-3697(96)00049-2

[46] Hiromasa T. Kaibe et al. Single crystal growth and thermoelectric properties of Bi2Te3 compounds with graded carrier concentration. *IEEJ Transactions on Fundamentals and Materials* (1996). https://doi.org/10.1541/ieejfms1990.116.3_253

[47] T. Durst et al. Production of alloys of bismuth telluride for solar thermoelectric generators. *Solar Energy Materials* (1981). https://doi.org/10.1016/0165-1633(81)90029-0

[48] J P Fleurial et al. Evaluation of the improvement in the figure of merit of Bi2Te3-based alloys with addition of ultrafine scattering centers. *OSTI OAI (U.S. Department of Energy Office of Scientific and Technical Information)* (1993). https://doi.org/10.2172/10166870

[49] J. Seo et al. Microstructural and Thermoelectric Properties of P-Type Te–Doped Bi0.5Sb1.5Te3 And N-Type SbI3-Doped Bi2Te2.85Se0.15 Compounds. *MRS Proceedings* (1997). https://doi.org/10.1557/proc-478-127

[50] F. König et al. Zone Melting of Bi0,5Sb1,5Te3 Crystals under Microgravity. *Crystal Research and Technology* (1998). https://doi.org/10.1002/(sici)1521-4079(1998)33:2<219::aid-crat219>3.0.co;2-3

[51] Dow-Bin Hyun et al. Electrical and thermoelectric properties of 90%Bi2Te3-5% Sb2Te3-5% Sb2Se3 single crystals doped with SbI3. *Scripta Materialia* (1998). https://doi.org/10.1016/s1359-6462(98)00393-5

[52] H. Süssmann et al. Doping properties of Pb and Ge in Bi2Te2 and Sb2Te3. *Physica Status Solidi (a)* (1984). https://doi.org/10.1002/pssa.2210820229

[53] R Radebaugh et al. Thermoelectric refrigeration for temperatures below 100 K: a study of titanium sesquioxide. *NBS Internal Report 82-1665* (1982). https://doi.org/10.6028/nbs.ir.82-1665

[54] N. Abdullaev et al. Electron-Induced Residual Conductivity in Bi2Te3-Sb2Te3 Films. *Physica Status Solidi (a)* (1987). https://doi.org/10.1002/pssa.2211020151

[55] E. K. Iordanishvili et al. Study of the strain-resistance properties of massive samples of Bi2Te3-Sb2Te3 and Bi2Te3-Bi2Se3. *Journal of Engineering Physics* (1989). https://doi.org/10.1007/bf00870465

[56] Alain Giani et al. Thermoelectric microconverters based on [(p)Bi0.5Sb1.5Te3/(n)Bi2Se0.3Te2.7] junctions for use as thermopiles. *High Temperatures-High Pressures* (1997). https://doi.org/10.1068/htec165

[57] M. Desai et al. The effects of plastic bending strain on the thermoelectric properties of bismuth telluride. *Materials Science and Engineering* (1987). https://doi.org/10.1016/0025-5416(87)90341-7

[58] F. A. A. Amin et al. Thermoelectric properties of fine grained (75% Sb2Te3-25% Bi2Te3)p-type and (90% Bi2Te3-5% Sb2Te3-5% Sb2Se3)n-type alloys. *Journal of Materials Science* (1992). https://doi.org/10.1007/bf01142032

[59] Toshitaka Ohta et al. Thermoelectric properties of undoped polycrystal (Bi2Te3)0.2(Sb2Te3)0.8 by PIES method. *AIP Conference Proceedings* (1994). https://doi.org/10.1063/1.46813

[60] K. Hasezaki et al. Mechanical Alloying of BiTe and BiSbTe Thermoelectric Materials. *Materials Transactions, JIM* (1994). https://doi.org/10.2320/matertrans1989.35.428

[61] A. A. Joraide et al. Thermoelectric properties of fine-grained sintered (Bi2Te3)25-(Sb2Te3)75 p-type solid solution. *Journal of Materials Science* (1995). https://doi.org/10.1007/bf00356337

[62] Takeo TOKIAI et al. Microstructure and Thermoelectric Properties of p-Type Bismuth Telluride Prepared by HIPping of Metal Powder Mixture. *Journal of the Ceramic Society of Japan* (1995). https://doi.org/10.2109/jcersj.103.797

[63] Takeo TOKIAI et al. Relationship between Thermoelectric Properties and Microstructure on p-Type (Bi2Te3)0.25(Sb2Te3)0.75 System Using Milled Powder. *Journal of the Ceramic Society of Japan* (1995). https://doi.org/10.2109/jcersj.103.1182

[64] Sunao Sugihara et al. The Effects of Powder Particle Size on Thermoelectric Properties of n- and P-Bi2Te3. *Journal of the Japan Society of Powder and Powder Metallurgy* (1995). https://doi.org/10.2497/jjspm.42.847

[65] Takeo TOKIAI et al. Relationship between Thermoelectric Properties and Microstructure on p-Type (Bi2Te3)0.25(Sb2Te3)0.75 System Using Milled Powder. *Journal of the Ceramic Society of Japan* (1996). https://doi.org/10.2109/jcersj.104.63

[66] Takeo TOKIAI et al. Thermoelectric Properties of p-Type Bismuth Telluride Material Fabricated by Plasma Sintering of Metal Powder Mixture. *Journal of the Ceramic Society of Japan* (1996). https://doi.org/10.2109/jcersj.104.837

[67] J. Seo et al. Microstructure, mechanical properties and thermoelectric properties of p-type Te-doped Bi0.5Sb1.5Te3 compounds fabricated by hot extrusion. *Journal of Materials Science Letters* (1997). https://doi.org/10.1007/bf02765395

[68] J. Seo et al. Effect of extrusion temperature and dopant on thermoelectric properties for hot-extruded p-type Te-doped Bi0.5Sb1.5Te3 and n-type SbI3-doped Bi2Te2.85Se0.15. *Materials Science and Engineering: B* (1998). https://doi.org/10.1016/s0921-5107(97)00285-7

[69] Feng Liu et al. Unraveling the Origin of Donor‐Like Effect in Bismuth–Telluride‐Based Thermoelectric Materials. *Small Science* (2025). https://doi.org/10.1002/smsc.202300082

[70] Doo-Myun Lee et al. Microstructure and thermoelectric properties of p-type Bi0.5Sb1.5Te3 fabricated by hot pressing. *Functionally Graded Materials 1996* (1997). https://doi.org/10.1016/b978-044482548-3/50088-3

[71] Jun-Ho Seo et al. Microstructural and thermoelectric properties of hot-extruded p-type Bi0.5Sb1.5Te3. *Functionally Graded Materials 1996* (1997). https://doi.org/10.1016/b978-044482548-3/50089-5

[72] K. Park et al. Microstructure, Mechanical Properties, and Thermoelectric Properties of Hot-Extruded P-Type Te-Doped Bi0.5Sb1.5Te3 Compounds. *MRS Proceedings* (1997). https://doi.org/10.1557/proc-478-139

[73] R.E. Park et al. Thermoelectric Properties of Bi2Te3-Sb2Te3 Compounds Prepared by Ma-Pulse Discharge Sintering Process. *MRS Proceedings* (1999). https://doi.org/10.1557/proc-581-591

[74] Toshitaka OHTA et al. Research on advanced thermoelectric energy conversion materials at the Electrotechnical Laboratory. *Journal of Advanced Science* (1995). https://doi.org/10.2978/jsas.7.141

[75] II-Ho Kim et al. Diffusion at p/n junctions of thin film Bi0.5Sb1.5Te3/Bi2Te2.4Se0.6 thermoelectrics. *AIP Conference Proceedings* (1994). https://doi.org/10.1063/1.46811

[76] J. Srámková et al. Determination of silver in layered monocrystals of thermoelectric tellurides by graphite furnace atomic absorption spectrometry. *Analusis* (1999). https://doi.org/10.1051/analusis:1999151

[77] K. A. Askerov et al. Influence of ionizing irradiation on the properties of thermoelectric coolers. *SPIE Proceedings* (1999). https://doi.org/10.1117/12.350909

[78] R. Venkatasubramanian et al. Experimental evidence of high power factors and low thermal conductivity in Bi2Te3/Sb2Te3 superlattice thin-films. *Fifteenth International Conference on Thermoelectrics. Proceedings ICT '96* (2002). https://doi.org/10.1109/ict.1996.553526

[79] R. Venkatasubramanian et al. Phonon-blocking electron-transmitting structures. *Eighteenth International Conference on Thermoelectrics. Proceedings, ICT'99 (Cat. No.99TH8407)* (2003). https://doi.org/10.1109/ict.1999.843343

[80] M. N. Touzelbaev et al. Thermal characterization of Bi2Te3/Sb2Te3 superlattices. *Journal of Applied Physics* (2001). https://doi.org/10.1063/1.1374458

[81] U. Ghoshal et al. Enhanced thermoelectric cooling at cold junction interfaces. *Applied Physics Letters* (2002). https://doi.org/10.1063/1.1473233

[82] Il-Ho Kim et al. Electronic transport properties of the flash-evaporated p-type Bi0.5Sb1.5Te3 thermoelectric thin films. *Materials Letters* (2000). https://doi.org/10.1016/s0167-577x(00)00005-7

[83] A. Boulouz et al. Transport properties of V–VI semiconducting thermoelectric BiSbTe alloy thin films and their application to micromodule Peltier devices. *Journal of Applied Physics* (2001). https://doi.org/10.1063/1.1360701

[84] Raghuveer S. Makala et al. Pulsed laser deposition of Bi2Te3-based thermoelectric thin films. *Journal of Applied Physics* (2003). https://doi.org/10.1063/1.1600524

[85] X.B Zhao et al. Thermoelectric properties of Bi0.5Sb1.5Te3/polyaniline hybrids prepared by mechanical blending. *Materials Letters* (2002). https://doi.org/10.1016/s0167-577x(01)00381-0

[86] Ryuta Kusakabe et al. Fabrication of (Bi2Te3)0.25(Sb2Te3)0.75 Thermoelectric Film by Radio Frequency Sputtering Target Prepared by MA-PCS Process. *Journal of the Japan Society of Powder and Powder Metallurgy* (2002). https://doi.org/10.2497/jjspm.49.412

[87] L.M. Goncalves et al. Thermoelectric microstructures of Bi2Te3/Sb2Te3 for a self-calibrated micropyrometer. *The 13th International Conference on Solid-State Sensors, Actuators and Microsystems, 2005. Digest of Technical Papers. TRANSDUCERS '05.* (2005). https://doi.org/10.1109/sensor.2005.1496564

[88] X. B. Zhao et al. Bismuth telluride nanotubes and the effects on the thermoelectric properties of nanotube-containing nanocomposites. *Applied Physics Letters* (2005). https://doi.org/10.1063/1.1863440

[89] Chia-Jyi Liu et al. Thermoelectric characteristics of solvothermally prepared (Bi,Sb)2Te3 mats containing nanosize of sheet-tubes. *2007 26th International Conference on Thermoelectrics* (2007). https://doi.org/10.1109/ict.2007.4569416

[90] L. D. Ivanova et al. Effects of growth-charge purity and perfection of Bi0.5Sb1.5Te3 single crystals on their thermoelectric properties. *Inorganic Materials* (2000). https://doi.org/10.1007/bf02758420

[91] H.C. Kim et al. Thermoelectric properties of the p-type Bi2Te3–Sb2Te3–Sb2Se3 alloys fabricated by mechanical alloying and hot pressing. *Journal of Physics and Chemistry of Solids* (2000). https://doi.org/10.1016/s0022-3697(99)00269-3

[92] V.T. Bublik et al. Influence of growth conditions on structure, composition homogeneity and mechanical properties of thermoelectric crystals for coolers. *XVI ICT '97. Proceedings ICT'97. 16th International Conference on Thermoelectrics (Cat. No.97TH8291)* (2002). https://doi.org/10.1109/ict.1997.666989

[93] O.B. Sokolov et al. Peculiarities of production n-Bi2(Te,Se)3 and p-(Bi,Sb)2Te3 in conditions of structural superplasticity. *XVI ICT '97. Proceedings ICT'97. 16th International Conference on Thermoelectrics (Cat. No.97TH8291)* (2002). https://doi.org/10.1109/ict.1997.666990

[94] H. Scherrer et al. (Bi,Sb,Te,Se) alloys: relationship between elaboration methods and applications. *Seventeenth International Conference on Thermoelectrics. Proceedings ICT98 (Cat. No.98TH8365)* (2002). https://doi.org/10.1109/ict.1998.740331

[95] A.I. Anukhin et al. Thermoelectric properties of (Bi,Sb)2Te3 solid solution with P-type conductivity. *Eighteenth International Conference on Thermoelectrics. Proceedings, ICT'99 (Cat. No.99TH8407)* (2003). https://doi.org/10.1109/ict.1999.843489

[96] Jun Jiang et al. Thermoelectric properties of p-type (Bi2Te3)x(Sb2Te3)1−x crystals prepared via zone melting. *Journal of Crystal Growth* (2005). https://doi.org/10.1016/j.jcrysgro.2004.12.144

[97] J Seo et al. Fabrication and thermoelectric properties of p-type Bi0.5Sb1.5Te3 compounds by ingot extrusion. *Materials Research Bulletin* (2000). https://doi.org/10.1016/s0025-5408(00)00425-6

[98] J Yang et al. Thermoelectric properties of p-type (Bi2Te3)x(Sb2Te3)1−x prepared via bulk mechanical alloying and hot pressing. *Journal of Alloys and Compounds* (2000). https://doi.org/10.1016/s0925-8388(00)01063-x

[99] Raghuveer S. Makala et al. Microstructure and Thermoelectric Properties of p-Type Bi0.5Sb1.5Te3 and n-Type Bi2Te2.7Se0.3 Films Deposited by Pulsed Laser Ablation. *MRS Proceedings* (2001). https://doi.org/10.1557/proc-691-g8.4

[100] K. Park et al. Thermoelectric properties of p-type Te doped Bi0.5Sb1.5Te3 fabricated by powder extrusion. *Materials Science and Engineering: B* (2002). https://doi.org/10.1016/s0921-5107(01)00912-6

[101] O.B. Sokolov et al. Bi0.5Sb1.5Te3 plastic deformation occurring at temperatures below that of recrystallization. *Seventeenth International Conference on Thermoelectrics. Proceedings ICT98 (Cat. No.98TH8365)* (2002). https://doi.org/10.1109/ict.1998.740343

[102] H. Kohri et al. Control of grain size and crystal orientation for Bi-Sb-Te compounds. *Proceedings ICT2001. 20 International Conference on Thermoelectrics (Cat. No.01TH8589)* (2002). https://doi.org/10.1109/ict.2001.979837

[103] H. Kitagawa et al. Thermoelectric properties of Bi2Te3-related materials prepared by pulse-current hot-pressing. *Proceedings ICT2001. 20 International Conference on Thermoelectrics (Cat. No.01TH8589)* (2002). https://doi.org/10.1109/ict.2001.979839

[104] Yuma Horio et al. Microstructure and Thermoelectric Properties of Hot-Pressed p-Type Bi0.5Sb1.5Te3 Alloys Prepared by Rapid Solidification Technique. *MATERIALS TRANSACTIONS* (2004). https://doi.org/10.2320/matertrans.45.3309

[105] Jun Jiang et al. Preparation and Properties of p-Type (Bi2Te3)x(Sb2Te3)1−x Thermoelectric Materials. *MATERIALS TRANSACTIONS* (2005). https://doi.org/10.2320/matertrans.46.959

[106] Yoshinori Morisaki et al. Bi2Te3-Related Thermoelectric Samples with Aligned-Texture Prepared by Plastic Deformation. *MATERIALS TRANSACTIONS* (2005). https://doi.org/10.2320/matertrans.46.2518

[107] Hiroyuki Kitagawa et al. Preparation of Bi2Te3-related Thermoelectric Materials by Plastic Deformation. *Journal of the Japan Institute of Metals* (2005). https://doi.org/10.2320/jinstmet.69.164

[108] D. M. Lee et al. Thermoelectric properties of p-type Bi0.5Sb1.5Te3 compounds fabricated by spark plasma sintering. *Journal of Electroceramics* (2006). https://doi.org/10.1007/s10832-006-6807-1

[109] C.H. Lim et al. Effect of powder mixing on thermoelectric properties in Bi2Te3-based sintered compounds. *Intermetallics* (2006). https://doi.org/10.1016/j.intermet.2005.10.018

[110] S. Ceresara et al. Warm ECAE: a Novel Deformation Process for Optimising Mechanical and Thermoelectric Properties of Chalcogenides. *2006 25th International Conference on Thermoelectrics* (2006). https://doi.org/10.1109/ict.2006.331366

[111] Kazuhiro Hasezaki et al. Correlation between Thermoelectric Properties and Plastic Deformation of p-Type Bi0.5Sb1.5Te3 Thermoelectric Materials. *MATERIALS TRANSACTIONS* (2006). https://doi.org/10.2320/matertrans.47.383

[112] Yoshinori Morisaki et al. Correlation between Thermoelectric Properties and Plastic Deformation of p-Type Bi0.5Sb1.5Te3 Thermoelectric Materials. *Journal of the Japan Institute of Metals* (2006). https://doi.org/10.2320/jinstmet.70.447

[113] Xinfeng Tang et al. Preparation and thermoelectric transport properties of high-performance p-type Bi2Te3 with layered nanostructure. *Applied Physics Letters* (2007). https://doi.org/10.1063/1.2425007

[114] W.J. Xie et al. Nanostructure and thermoelectric properties of p-type Bi0.5Sb1.5Te3 compound prepared by melt spinning technique. *2007 26th International Conference on Thermoelectrics* (2007). https://doi.org/10.1109/ict.2007.4569414

[115] E. G. Djafarov et al. Thermoelectric efficiency of the extruded samples of Bi 0.5 Sb 1.5 Te 3 and Bi 2 Te 2.7 Se 0.3 solid solutions with different grain size. *SPIE Proceedings* (2000). https://doi.org/10.1117/12.407755

[116] B XIAO et al. Effects of hot pressing on electric performances of Bi0.5Sb1.5Te3. *Rare Metals* (2006). https://doi.org/10.1016/s1001-0521(07)60097-7

[117] B XIAO et al. Electric and mechanical performances of Bi0.5 Sb1.5 Te3 prepared by spark plasma sintering. *Rare Metals* (2006). https://doi.org/10.1016/s1001-0521(08)60087-x

[118] J.L. Cui et al. Thermoelectric properties of p-type pseudo-binary (Ag0.365Sb0.558Te)x–(Bi0.5Sb1.5Te3)1−x (x=0–1.0) alloys prepared by spark plasma sintering. *Journal of Solid State Chemistry* (2006). https://doi.org/10.1016/j.jssc.2006.08.016

[119] J.L. Cui et al. Preparation and thermoelectric properties of p-type (Ga2Te3)x–(Bi0.5Sb1.5Te3)1−x (x=0–0.2) alloys prepared by spark plasma sintering. *Intermetallics* (2007). https://doi.org/10.1016/j.intermet.2007.05.004

[120] Jiaolin Cui et al. High thermoelectric properties of p-type pseudobinary (Cu4Te3)x–(Bi0.5Sb1.5Te3)1−x alloys prepared by spark plasma sintering. *Journal of Applied Physics* (2007). https://doi.org/10.1063/1.2745413

[121] J.L. Cui et al. Electrical Properties of P-Type Thermoelectric AgxBi0.5Sb1.5-xTe3 (x=0.05~0.4) Alloys Prepared by Spark Plasma Sintering. *Key Engineering Materials* (2007). https://doi.org/10.4028/www.scientific.net/kem.336-338.868

[122] Hyun Jae Yoo et al. Au as an Acceptor in Thermoelectric Bismuth Antimony Telluride Alloys Prepared by Mechanical Alloying Process. *Materials Science Forum* (2005). https://doi.org/10.4028/www.scientific.net/msf.475-479.1759

[123] M. A. Korzhuev et al. Cu-intercalated (Bi0.5Sb1.5Te3)0.96(Bi2Se3)0.04 single crystals. *Inorganic Materials* (2006). https://doi.org/10.1134/s0020168506070041

[124] S. Nishigori et al. Thermoelectric Measurements on Bi0.5Sb1.5Te3 Under Hydrostatic Pressure. *2006 25th International Conference on Thermoelectrics* (2006). https://doi.org/10.1109/ict.2006.331356

[125] W. Seifert et al. One-dimensional modeling of a Peltier element. *Proceedings ICT2001. 20 International Conference on Thermoelectrics (Cat. No.01TH8589)* (2002). https://doi.org/10.1109/ict.2001.979925

[126] K. Matsubara et al. Perspectives of new materials research for thermoelectric applications. *Seventeenth International Conference on Thermoelectrics. Proceedings ICT98 (Cat. No.98TH8365)* (2002). https://doi.org/10.1109/ict.1998.740307

[127] Cheol Ho Lim et al. Fabrication of Bi-Te Based Thermoelectric Semiconductors by Using Hybrid Powders. *Key Engineering Materials* (2005). https://doi.org/10.4028/www.scientific.net/kem.297-300.875

[128] Won Seung Cho et al. Microstructure and Thermoelectric Properties of P-Type Bi0.5Sb1.5Te3 Compounds Prepared by Spark Plasma Sintering. *Materials Science Forum* (2006). https://doi.org/10.4028/www.scientific.net/msf.510-511.1122

[129] T. Aoki et al. Fabrication of Bi2-xSbxTe3 (x=0-1.5) Thick Film by Centrifugal Deposition. *Materials Science Forum* (2007). https://doi.org/10.4028/www.scientific.net/msf.561-565.519

[130] Sang Seok Kim et al. Experimental and Theoretical Evaluation on Thermoelectricity for SPS-Joined p-n Module in Bi–Te System. *MATERIALS TRANSACTIONS* (2005). https://doi.org/10.2320/matertrans.46.1506

[131] M. Shiozaki et al. Evaluation of flexible Bi 2 Te 2.5 Se 0.5 and Bi 0.5 Sb 1.5 Te 3 thermopile generator. *SPIE Proceedings* (2005). https://doi.org/10.1117/12.638537

[132] Yucheng Lan et al. Structure Study of Bulk Nanograined Thermoelectric Bismuth Antimony Telluride. *Nano Letters* (2009). https://doi.org/10.1021/nl803235n

[133] Xi’an Fan et al. Thermoelectric properties of p-type Te-doped (Bi,Sb)2Te3 alloys by mechanical alloying and plasma activated sintering. *Journal of Alloys and Compounds* (2008). https://doi.org/10.1016/j.jallcom.2006.10.062

[134] J.L. Cui et al. Crystal structure analysis and thermoelectric properties of p-type pseudo-binary (Al2Te3)x–(Bi0.5Sb1.5Te3)1−x (x=0∼0.2) alloys prepared by spark plasma sintering. *Journal of Alloys and Compounds* (2008). https://doi.org/10.1016/j.jallcom.2007.05.063

[135] P K Nguyen et al. Spark erosion: a high production rate method for producing Bi0.5Sb1.5Te3 nanoparticles with enhanced thermoelectric performance. *Nanotechnology* (2012). https://doi.org/10.1088/0957-4484/23/41/415604

[136] Xiaozong Chen et al. Preparation of nano-sized Bi2Te3 thermoelectric material powders by cryogenic grinding. *Progress in Natural Science: Materials International* (2012). https://doi.org/10.1016/j.pnsc.2012.04.006

[137] Peyala Dharmaiah et al. Influence of powder size on thermoelectric properties of p-type 25%Bi2Te375%Sb2Te3 alloys fabricated using gas-atomization and spark-plasma sintering. *Journal of Alloys and Compounds* (2016). https://doi.org/10.1016/j.jallcom.2016.05.340

[138] Babu Madavali et al. Large scale production of high efficient and robust p-type Bi-Sb-Te based thermoelectric materials by powder metallurgy. *Materials & Design* (2016). https://doi.org/10.1016/j.matdes.2016.09.089

[139] B. Madavali et al. Enhanced thermoelectric figure-of-merit in Bi-Sb-Te nanocomposites with homogenously dispersed oxide ceramic ZrO2 nanoparticles. *Journal of Applied Physics* (2017). https://doi.org/10.1063/1.4984914

[140] B. Bochentyn et al. Thermoelectric properties of bismuth antimony telluride alloys obtained by reduction of oxide reagents. *Materials Chemistry and Physics* (2016). https://doi.org/10.1016/j.matchemphys.2016.04.039

[141] Wenjie Xie et al. High thermoelectric performance BiSbTe alloy with unique low-dimensional structure. *Journal of Applied Physics* (2009). https://doi.org/10.1063/1.3143104

[142] Yun Zheng et al. Mechanically Robust BiSbTe Alloys with Superior Thermoelectric Performance: A Case Study of Stable Hierarchical Nanostructured Thermoelectric Materials. *Advanced Energy Materials* (2015). https://doi.org/10.1002/aenm.201401391

[143] Gang Zheng et al. Toward High‐Thermoelectric‐Performance Large‐Size Nanostructured BiSbTe Alloys via Optimization of Sintering‐Temperature Distribution. *Advanced Energy Materials* (2016). https://doi.org/10.1002/aenm.201600595

[144] Gang Zheng et al. High thermoelectric performance of p-BiSbTe compounds prepared by ultra-fast thermally induced reaction. *Energy & Environmental Science* (2017). https://doi.org/10.1039/c7ee02677c

[145] Yun Zheng et al. High-Temperature Mechanical and Thermoelectric Properties of p-Type Bi0.5Sb1.5Te3 Commercial Zone Melting Ingots. *Journal of Electronic Materials* (2014). https://doi.org/10.1007/s11664-013-2938-8

[146] Wan-Ting Zhu et al. Cost-Efficient Preparation and Enhanced Thermoelectric Performance of Bi0.48Sb1.52Te3 Bulk Materials with Micro- and Nanostructures. *Journal of Electronic Materials* (2014). https://doi.org/10.1007/s11664-013-2857-8

[147] Yuki Nagami et al. Preparation and Characterization of Bi0.4Sb1.6Te3 Bulk Thermoelectric Materials. *Journal of Electronic Materials* (2014). https://doi.org/10.1007/s11664-014-3038-0

[148] Yongbin Xu et al. Aqueous chemical synthesis of nanoscale Bi2(Te,Se)3 and (Bi,Sb)2Te3 thermoelectric compounds. *Materials Letters* (2008). https://doi.org/10.1016/j.matlet.2007.06.064

[149] Y. Q. Cao et al. Syntheses and thermoelectric properties of Bi2Te3∕Sb2Te3 bulk nanocomposites with laminated nanostructure. *Applied Physics Letters* (2008). https://doi.org/10.1063/1.2900960

[150] Yixin Zhao et al. Chemical Synthesis of Bi0.5Sb1.5Te3 Nanocrystals and Their Surface Oxidation Properties. *ACS Applied Materials & Interfaces* (2009). https://doi.org/10.1021/am900148d

[151] M. E. Anderson et al. Modified polyol synthesis of bulk-scale nanostructured bismuth antimony telluride. *Journal of Materials Chemistry* (2010). https://doi.org/10.1039/c0jm01424a

[152] Chaohua Zhang et al. Controlled growth of bismuth antimony telluride Bi Sb2−Te3 nanoplatelets and their bulk thermoelectric nanocomposites. *Nano Energy* (2015). https://doi.org/10.1016/j.nanoen.2015.05.022

[153] Chaohua Zhang et al. Enhanced thermoelectric performance of solution-derived bismuth telluride based nanocomposites via liquid-phase Sintering. *Nano Energy* (2016). https://doi.org/10.1016/j.nanoen.2016.10.056

[154] Jae Sung Son et al. All‐Inorganic Nanocrystals as a Glue for BiSbTe Grains: Design of Interfaces in Mesostructured Thermoelectric Materials. *Angewandte Chemie International Edition* (2014). https://doi.org/10.1002/anie.201402026

[155] Biao Xu et al. Nanocomposites from Solution‐Synthesized PbTe‐BiSbTe Nanoheterostructure with Unity Figure of Merit at Low‐Medium Temperatures (500–600 K). *Advanced Materials* (2017). https://doi.org/10.1002/adma.201605140

[156] Ting Zhang et al. Enhanced thermoelectric performance in p-type BiSbTe bulk alloy with nanoinclusion of ZnAlO. *Applied Physics Letters* (2011). https://doi.org/10.1063/1.3541654

[157] Kyu-Hyoung Lee et al. Enhancement of Thermoelectric Figure of Merit for Bi0.5Sb1.5Te3 by Metal Nanoparticle Decoration. *Journal of Electronic Materials* (2012). https://doi.org/10.1007/s11664-012-1913-0

[158] Il-Ho Kim et al. Thermoelectric properties of Cu-dispersed bi0.5sb1.5te3. *Nanoscale Research Letters* (2012). https://doi.org/10.1186/1556-276x-7-2

[159] Jianhui Li et al. BiSbTe‐Based Nanocomposites with High ZT : The Effect of SiC Nanodispersion on Thermoelectric Properties. *Advanced Functional Materials* (2013). https://doi.org/10.1002/adfm.201300146

[160] M. K. Keshavarz et al. p-Type Bismuth Telluride-Based Composite Thermoelectric Materials Produced by Mechanical Alloying and Hot Extrusion. *Journal of Electronic Materials* (2013). https://doi.org/10.1007/s11664-012-2284-2

[161] Hsiu-Cheng Chang et al. Great enhancements in the thermoelectric power factor of BiSbTe nanostructured films with well-ordered interfaces. *Nanoscale* (2013). https://doi.org/10.1039/c3nr01499a

[162] Salvatore Grasso et al. Ultra low thermal conductivity of disordered layered p-type bismuth telluride. *Journal of Materials Chemistry C* (2013). https://doi.org/10.1039/c3tc30152d

[163] Y. C. Dou et al. Enhanced thermopower and thermoelectric performance through energy filtering of carriers in (Bi2Te3)0.2(Sb2Te3)0.8 bulk alloy embedded with amorphous SiO2 nanoparticles. *Journal of Applied Physics* (2013). https://doi.org/10.1063/1.4817074

[164] Daewoo Suh et al. Enhanced thermoelectric performance of Bi0.5Sb1.5Te3-expanded graphene composites by simultaneous modulation of electronic and thermal carrier transport. *Nano Energy* (2015). https://doi.org/10.1016/j.nanoen.2015.02.001

[165] Yuanyue Li et al. Enhanced thermoelectric performance through carrier scattering at heterojunction potentials in BiSbTe based composites with Cu 3 SbSe 4 nanoinclusions. *Journal of Materials Chemistry C* (2015). https://doi.org/10.1039/c5tc01318f

[166] Chung-Kwei Lin et al. Thermoelectric Properties of Alumina-Doped Bi0.4Sb1.6Te3 Nanocomposites Prepared through Mechanical Alloying and Vacuum Hot Pressing. *Energies* (2015). https://doi.org/10.3390/en81112323

[167] Cong Li et al. Simultaneous increase in conductivity and phonon scattering in a graphene nanosheets/(Bi 2 Te 3 ) 0.2 (Sb 2 Te 3 ) 0.8 thermoelectric nanocomposite. *Journal of Alloys and Compounds* (2016). https://doi.org/10.1016/j.jallcom.2015.11.217

[168] Seungki Jo et al. Simultaneous improvement in electrical and thermal properties of interface-engineered BiSbTe nanostructured thermoelectric materials. *Journal of Alloys and Compounds* (2016). https://doi.org/10.1016/j.jallcom.2016.08.033

[169] Yuewen Zhang et al. Enhanced thermoelectric performance of nanostructured CNTs/BiSbTe bulk composite from rapid pressure-quenching induced multi-scale microstructure. *Journal of Materiomics* (2016). https://doi.org/10.1016/j.jmat.2016.08.002

[170] Y. Y. Li et al. Enhanced thermoelectric performance of Cu2Se/Bi0.4Sb1.6Te3 nanocomposites at elevated temperatures. *Applied Physics Letters* (2016). https://doi.org/10.1063/1.4941757

[171] Yuewen Zhang et al. Thermoelectric performance of graphene composited BiSbTe bulks by high pressure synthesis. *Journal of Alloys and Compounds* (2017). https://doi.org/10.1016/j.jallcom.2017.05.004

[172] Weon Ho Shin et al. Enhanced thermoelectric performance of reduced graphene oxide incorporated bismuth-antimony-telluride by lattice thermal conductivity reduction. *Journal of Alloys and Compounds* (2017). https://doi.org/10.1016/j.jallcom.2017.05.204

[173] Yuan Yu et al. Simultaneous optimization of electrical and thermal transport properties of Bi0.5Sb1.5Te3 thermoelectric alloy by twin boundary engineering. *Nano Energy* (2017). https://doi.org/10.1016/j.nanoen.2017.05.031

[174] Chaohua Zhang et al. Minority Carrier Blocking to Enhance the Thermoelectric Performance of Solution-Processed BixSb2–xTe3 Nanocomposites via a Liquid-Phase Sintering Process. *ACS Applied Materials & Interfaces* (2017). https://doi.org/10.1021/acsami.7b01473

[175] Dong Hwan Kim et al. Tellurium-evaporation-annealing for p-type bismuth–antimony–telluride thermoelectric materials. *Journal of Alloys and Compounds* (2013). https://doi.org/10.1016/j.jallcom.2012.08.130

[176] Ye Xiao et al. Improvement of Thermoelectric Properties of Bi0.4Sb1.6Te3 with Addition of Nanoscale Zinc Oxide Particles. *Journal of Electronic Materials* (2016). https://doi.org/10.1007/s11664-015-3991-2

[177] Xi′an Fan et al. Evolution of thermoelectric performance for (Bi,Sb)2Te3 alloys from cutting waste powders to bulks with high figure of merit. *Journal of Solid State Chemistry* (2016). https://doi.org/10.1016/j.jssc.2015.10.030

[178] Feng Hao et al. Roles of Cu in the Enhanced Thermoelectric Properties in Bi0.5Sb1.5Te3. *Materials* (2017). https://doi.org/10.3390/ma10030251

[179] Hyun-sik Kim et al. Effect of Substitutional Pb Doping on Bipolar and Lattice Thermal Conductivity in p-Type Bi0.48Sb1.52Te3. *Materials* (2017). https://doi.org/10.3390/ma10070763

[180] Seung Pil Moon et al. Effect of Pb Doping on the Thermoelectric Properties of Bi0.48Sb1.52Te3. *Journal of Korean Institute of Electrical and Electronic Materials Engineers* (2017). https://doi.org/10.4313/jkem.2017.30.7.454

[181] Binglei Cao et al. Improved thermoelectric performance in p-type Bi 0.48 Sb 1.52 Te 3 bulk material by adding MnSb 2 Se 4. *Chinese Physics B* (2017). https://doi.org/10.1088/1674-1056/26/1/017202

[182] F. Serrano-Sánchez et al. Enhanced figure of merit in nanostructured (Bi,Sb)2Te3 with optimized composition, prepared by a straightforward arc-melting procedure. *Scientific Reports* (2017). https://doi.org/10.1038/s41598-017-05428-4

[183] Shufen Fan et al. p-type Bi0.4Sb1.6Te3 nanocomposites with enhanced figure of merit. *Applied Physics Letters* (2010). https://doi.org/10.1063/1.3427427

[184] J. J. Shen et al. Improved Thermoelectric Performance of p-Type Bismuth Antimony Telluride Bulk Alloys Prepared by Hot Forging. *Journal of Electronic Materials* (2011). https://doi.org/10.1007/s11664-011-1549-5

[185] Tiejun Zhu et al. Hot deformation induced bulk nanostructuring of unidirectionally grown p-type (Bi,Sb)2Te3 thermoelectric materials. *Journal of Materials Chemistry A* (2013). https://doi.org/10.1039/c3ta12764h

[186] Yun Min Kim et al. Enhancement of thermoelectric properties in liquid-phase sintered Te-excess bismuth antimony tellurides prepared by hot-press sintering. *Acta Materialia* (2017). https://doi.org/10.1016/j.actamat.2017.06.036

[187] Yubo Luo et al. Melting and solidification of bismuth antimony telluride under a high magnetic field: A new route to high thermoelectric performance. *Nano Energy* (2015). https://doi.org/10.1016/j.nanoen.2015.05.032

[188] Hyeona Mun et al. Fe-Doping Effect on Thermoelectric Properties of p-Type Bi0.48Sb1.52Te3. *Materials* (2015). https://doi.org/10.3390/ma8030959

[189] Dewen Xie et al. Synergistic Optimization of Thermoelectric Performance in P-Type Bi0.48Sb1.52Te3/Graphene Composite. *Energies* (2016). https://doi.org/10.3390/en9040236

[190] Babu Madavali et al. Enhanced Seebeck coefficient by energy filtering in Bi-Sb-Te based composites with dispersed Y2O3 nanoparticles. *Intermetallics* (2017). https://doi.org/10.1016/j.intermet.2016.11.002

[191] Eun Bin Kim et al. Enhanced thermoelectric performance through carrier scattering at spherical nanoparticles in Bi0.5Sb1.5Te3/Ta2O5 composites. *Journal of Alloys and Compounds* (2017). https://doi.org/10.1016/j.jallcom.2017.01.340

[192] Tae Wan Kim et al. Enhanced Thermoelectric Performance of p-Type Bi0.4Sb1.6Te3 by Excess Te Addition. *Journal of Nanoscience and Nanotechnology* (2017). https://doi.org/10.1166/jnn.2017.14820

[193] Deepa Madan et al. High-Performance Dispenser Printed MA p-Type Bi0.5Sb1.5Te3 Flexible Thermoelectric Generators for Powering Wireless Sensor Networks. *ACS Applied Materials & Interfaces* (2013). https://doi.org/10.1021/am403568t

[194] Sung Hoon Park et al. High-performance shape-engineerable thermoelectric painting. *Nature Communications* (2016). https://doi.org/10.1038/ncomms13403

[195] Sunmi Shin et al. High-Performance Screen-Printed Thermoelectric Films on Fabrics. *Scientific Reports* (2017). https://doi.org/10.1038/s41598-017-07654-2

[196] Eun Sung Kim et al. Graphene Substrate for van der Waals Epitaxy of Layer‐Structured Bismuth Antimony Telluride Thermoelectric Film. *Advanced Materials* (2017). https://doi.org/10.1002/adma.201604899

[197] Z.J. Xu et al. Enhanced thermoelectric and mechanical properties of zone melted p-type (Bi,Sb)2Te3 thermoelectric materials by hot deformation. *Acta Materialia* (2015). https://doi.org/10.1016/j.actamat.2014.10.062

[198] V M Prokhorov et al. Internal cracks distribution in hot-pressed and spark plasma sintered nanostructured Bi2Te3-based thermoelectrics: acoustic microscopy versus optical microscopy. *IOP Conference Series: Materials Science and Engineering* (2012). https://doi.org/10.1088/1757-899x/42/1/012003

[199] Yun Zheng et al. Thermal Stability of P-Type BiSbTe Alloys Prepared by Melt Spinning and Rapid Sintering. *Materials* (2017). https://doi.org/10.3390/ma10060617

[200] Svenja Bäßler et al. Thermoelectric power factor of ternary single-crystalline Sb2Te3- and Bi2Te3-based nanowires. *Nanotechnology* (2013). https://doi.org/10.1088/0957-4484/24/49/495402

[201] Viktoriia Ohorodniichuk et al. Structural and Electrical Properties Characterization of Sb1.52Bi0.48Te3.0 Melt-Spun Ribbons. *Crystals* (2017). https://doi.org/10.3390/cryst7060172

[202] I. A. Drabkin et al. Thermoelectric properties of the (Bi,Sb)2Te3-based material obtained by spark plasma sintering. *Russian Microelectronics* (2013). https://doi.org/10.1134/s1063739713080052

[203] Pee-Yew Lee et al. Thermoelectric Properties of Nano/microstructured p-Type Bi0.4Sb1.6Te3 Powders Fabricated by Mechanical Alloying and Vacuum Hot Pressing. *Journal of Electronic Materials* (2014). https://doi.org/10.1007/s11664-013-2850-2

[204] Chul-hee Lee et al. Synergistic Optimization of the Thermoelectric and Mechanical Properties of Large-Size Homogeneous Bi 0.5 Sb 1.5 Te 3 Bulk Samples via Carrier Engineering for Efficient Energy Harvesting. *ACS Applied Materials & Interfaces* (2022). https://doi.org/10.1021/acsami.1c23736

[205] Weiqiang Cao et al. Thermoelectric Performance and Stability of Industrially Zone-Melted P-Type BiSbTe Alloys with High Te Doping. *ACS Applied Materials & Interfaces* (2025). https://doi.org/10.1021/acsami.5c01688

[206] Amin Nozariasbmarz et al. Bismuth Telluride Thermoelectrics with 8% Module Efficiency for Waste Heat Recovery Application. *iScience* (2020). https://doi.org/10.1016/j.isci.2020.101340

[207] Weon Ho Shin et al. Enhancing Thermoelectric Performances of Bismuth Antimony Telluride via Synergistic Combination of Multiscale Structuring and Band Alignment by FeTe2 Incorporation. *ACS Applied Materials & Interfaces* (2018). https://doi.org/10.1021/acsami.7b18451

[208] Xian Yi Tan et al. Synergistic Combination of Sb 2 Si 2 Te 6 Additives for Enhanced Average ZT and Single‐Leg Device Efficiency of Bi 0.4 Sb 1.6 Te 3 ‐based Composites. *Advanced Science* (2024). https://doi.org/10.1002/advs.202400870

[209] Lin Xing et al. Enhanced thermoelectric performance and atomic-resolution interfacial structures in BiSbTe thermo-electro-magnetic nanocomposites incorporating magnetocaloric LaFeSi nanoparticles. *Journal of Materiomics* (2021). https://doi.org/10.1016/j.jmat.2021.02.013

[210] G. Jeffrey Snyder et al. Weighted Mobility. *Advanced Materials* (2020). https://doi.org/10.1002/adma.202001537

[211] Kwanlae Kim et al. Band engineering and tuning thermoelectric transport properties of p-type Bi0.52Sb1.48Te3 by Pb doping for low-temperature power generation. *Scripta Materialia* (2018). https://doi.org/10.1016/j.scriptamat.2017.10.009

[212] Feng‐Xian Bai et al. Electronic Topological Transition as a Route to Improve Thermoelectric Performance in Bi 0.5 Sb 1.5 Te 3. *Advanced Science* (2022). https://doi.org/10.1002/advs.202105709

[213] Rui Cheng et al. Unraveling electronic origins for boosting thermoelectric performance of p-type (Bi,Sb) 2 Te 3. *Science Advances* (2024). https://doi.org/10.1126/sciadv.adn9959

[214] De Zhang et al. Enhanced thermoelectric performance of BiSbTe alloy: Energy filtering effect of nanoprecipitates and the effect of SiC nanoparticles. *Journal of Alloys and Compounds* (2019). https://doi.org/10.1016/j.jallcom.2019.01.084

[215] Ali Newaz Mohammad Tanvir et al. High-performance thermoelectric composites via scalable and low-cost ink processing. *Energy & Environmental Science* (2024). https://doi.org/10.1039/d4ee00866a

[216] Kaidong Song et al. Machine learning-assisted 3D printing of thermoelectric materials of ultrahigh performances at room temperature. *Journal of Materials Chemistry A* (2024). https://doi.org/10.1039/d4ta03062a

[217] Aicha S. Lemine et al. Experimental and modeling analysis of p-type Bi0.4Sb1.6Te3 and graphene nanocomposites. *Journal of Materials Research and Technology* (2022). https://doi.org/10.1016/j.jmrt.2021.12.096

[218] Rigui Deng et al. High thermoelectric performance in Bi 0.46 Sb 1.54 Te 3 nanostructured with ZnTe. *Energy & Environmental Science* (2018). https://doi.org/10.1039/c8ee00290h

[219] Kaikai Pang et al. Gradient Nanotwins and Enhanced Weighted Mobility Synergistically Upgrade Bi0.5Sb1.5Te3 Thermoelectric and Mechanical Performance. *Advanced Functional Materials* (2024). https://doi.org/10.1002/adfm.202315591

[220] Kaikai Pang et al. High Performance Thermoelectric Power of Bi 0.5 Sb 1.5 Te 3 Through Synergistic Cu 2 GeSe 3 and Se Incorporations. *Small* (2024). https://doi.org/10.1002/smll.202306701

[221] Ruiheng Li et al. Cu 3 SbSe 3 ‐Alloying‐Induced High Thermoelectric Performance and Mechanical Robustness in Bi 2 Te 3 ‐Based Thermoelectric Materials. *Advanced Science* (2025). https://doi.org/10.1002/advs.202512417

[222] Yichen Li et al. Realizing high-efficiency thermoelectric module by suppressing donor-like effect and improving preferred orientation in n-type Bi2(Te, Se)3. *Science Bulletin* (2024). https://doi.org/10.1016/j.scib.2024.04.034

[223] Zichen Wei et al. Precise Regulation of Carrier Concentration in Thermoelectric BiSbTe Alloys via Magnetic Doping. *ACS Applied Materials & Interfaces* (2020). https://doi.org/10.1021/acsami.0c02408

[224] Haixu Qin et al. Critical role of tellurium self-compensation in enhancing the thermoelectric performance of p-Type Bi0.4Sb1.6Te3 alloy. *Chemical Engineering Journal* (2021). https://doi.org/10.1016/j.cej.2021.130670

[225] Jiao Li et al. Vacancy Manipulation by Ordered Mesoporous Induced Optimal Carrier Concentration and Low Lattice Thermal Conductivity in BixSb2−xTe3 Yielding Superior Thermoelectric Performance. *Small* (2024). https://doi.org/10.1002/smll.202406179

[226] Zichen Wei et al. Enhanced room-temperature thermoelectric performance of p-type BiSbTe by reducing carrier concentration. *RSC Advances* (2019). https://doi.org/10.1039/c8ra09771b

[227] Dong-won Shin et al. Effect of Powder Heat Treatment on Chemical Composition and Thermoelectric Properties of Bismuth Antimony Telluride Alloys Fabricated by Combining Water Atomization and Spark Plasma Sintering. *Materials* (2021). https://doi.org/10.3390/ma14112993

[228] Seungki Jo et al. Hot isostatic pressing-driven fine-tuning of electrical properties in p- and n-type (Bi,Sb)2Te3 thermoelectric materials. *Ceramics International* (2025). https://doi.org/10.1016/j.ceramint.2025.08.338

[229] Shifang Ma et al. Modulation of BixSb2−xTe3 Alloy Application Temperature via Optimizing Material Composition. *Materials* (2024). https://doi.org/10.3390/ma17235751

[230] Ian T. Witting et al. Thermoelectric transport enhancement of Te-rich bismuth antimony telluride (Bi0.5Sb1.5Te3+x) through controlled porosity. *Journal of Materiomics* (2020). https://doi.org/10.1016/j.jmat.2020.04.001

[231] Haixu Qin et al. Improved thermoelectric performance of p-type Bi0.5Sb1.5Te3 through Mn doping at elevated temperature. *Materials Today Physics* (2018). https://doi.org/10.1016/j.mtphys.2018.07.002

[232] Xin Niu et al. Effects of AgSnSe2 addition on the thermoelectric properties of Bi0.5Sb1.5Te3. *Journal of Alloys and Compounds* (2023). https://doi.org/10.1016/j.jallcom.2023.170399

[233] Cheng Qin et al. Preparation and thermoelectric properties of ZnTe-doped Bi0.5Sb1.5Te3 single crystal. *Materials Letters* (2021). https://doi.org/10.1016/j.matlet.2021.129619

[234] Huynh Thanh-Nam et al. Enhancement of thermoelectric performance of Bi0.5Sb1.5Te3 alloy by inclusion of LaVO3 Mott insulator. *Chemical Engineering Journal* (2022). https://doi.org/10.1016/j.cej.2022.135460

[235] Jie Cao et al. Synergistic optimization of electrical and thermal transport properties in thermoelectric (Bi,Sb)2Te3 via Ag2Te incorporation. *Journal of Alloys and Compounds* (2026). https://doi.org/10.1016/j.jallcom.2026.192456

[236] Leijia Shan et al. Synergistic carrier concentration and porosity optimization strategies enhancing the thermoelectric performances of Bi0.5Sb1.5Te3 alloys. *Journal of Applied Physics* (2025). https://doi.org/10.1063/5.0289947

[237] Yu-Kun Xie et al. High-performance Bi-Sb-Te thermoelectric materials synthesized via melt spinning and spark plasma sintering for energy harvesting applications. *Energy Materials* (2025). https://doi.org/10.20517/energymater.2025.48

[238] Rigui Deng et al. Thermal conductivity in Bi 0.5 Sb 1.5 Te 3+ x and the role of dense dislocation arrays at grain boundaries. *Science Advances* (2018). https://doi.org/10.1126/sciadv.aar5606

[239] Kyung Tae Kim et al. Strain-mediated point defects in thermoelectric p-type bismuth telluride polycrystalline. *Nano Energy* (2019). https://doi.org/10.1016/j.nanoen.2018.10.069

[240] Guangsai Yang et al. Ultra‐High Thermoelectric Performance in Bulk BiSbTe/Amorphous Boron Composites with Nano‐Defect Architectures. *Advanced Energy Materials* (2020). https://doi.org/10.1002/aenm.202000757

[241] Amir Pakdel et al. Enhanced thermoelectric performance of Bi–Sb–Te/Sb 2 O 3 nanocomposites by energy filtering effect. *Journal of Materials Chemistry A* (2018). https://doi.org/10.1039/c8ta08238c

[242] Peyala Dharmaiah et al. Synergetic effects of co-dispersed Cu and insulating HfO2 nanoparticles enabled high thermoelectric figure of merit in Bi0.5Sb1.5Te3 composites. *Applied Surface Science* (2021). https://doi.org/10.1016/j.apsusc.2021.149783

[243] Song Yi Back et al. Phonon Scattering and Suppression of Bipolar Effect in MgO/VO2 Nanoparticle Dispersed p-Type Bi0.5Sb1.5Te3 Composites. *Materials* (2021). https://doi.org/10.3390/ma14102506

[244] Yongye Ding et al. Composite perovskite-type ZnSnO3 improves the figure of merit and module efficiency of Bi0.4Sb1.6Te3 thermoelectrics. *Materials Today Physics* (2025). https://doi.org/10.1016/j.mtphys.2025.101697

[245] May Likha Lwin et al. Oxide formation mechanism and its effect on the microstructure and thermoelectric properties of p-type Bi0.5Sb1.5Te3 alloys. *Intermetallics* (2018). https://doi.org/10.1016/j.intermet.2018.09.015

[246] Chang Tan et al. Enhanced thermoelectric performance of p-type sintered BiSbTe-based composites with AgSbTe2 addition. *Ceramics International* (2021). https://doi.org/10.1016/j.ceramint.2020.08.182

[247] Seong-Tae Kim et al. Enhanced thermoelectric composite performance from mesoporous carbon additives in a commercial Bi0.5Sb1.5Te3 matrix. *Journal of Materials Science & Technology* (2021). https://doi.org/10.1016/j.jmst.2021.02.072

[248] Reyhan Başar Boz et al. Thermoelectric Performance Optimization of Bi0.5Sb1.5Te3 via Silicon Incorporation and Interface Engineering. *Journal of the European Ceramic Society* (2026). https://doi.org/10.1016/j.jeurceramsoc.2026.118141

[249] Raphael Fortulan et al. Enhanced thermoelectric performance of p-type BiSbTe through incorporation of magnetic CrSb. *Applied Physics Letters* (2024). https://doi.org/10.1063/5.0235499

[250] Liangwei Fu et al. Hidden role of intrinsic Sb-rich nano-precipitates for high-performance Bi2-Sb Te3 thermoelectric alloys. *Acta Materialia* (2021). https://doi.org/10.1016/j.actamat.2021.117058

[251] Bo Xiang et al. Enhanced thermoelectric properties of Bi0.5Sb1.5Te3/PbTe@C nanocomposites. *Journal of Physics and Chemistry of Solids* (2022). https://doi.org/10.1016/j.jpcs.2022.110799

[252] Yifeng Tong et al. Enhanced Thermoelectric Properties of p-Type Bi0.5Sb1.5Te3-Cu8GeSe6 Composite Materials. *ACS Applied Materials & Interfaces* (2022). https://doi.org/10.1021/acsami.2c17532

[253] Mu-Lin Cao et al. Semi-coherent interfaces synergistically optimize thermoelectric performance in Pb-doped Bi0.4Sb1.6Te3. *Journal of Colloid and Interface Science* (2026). https://doi.org/10.1016/j.jcis.2026.140106

[254] Hua‐Lu Zhuang et al. Thermoelectric Performance Enhancement in BiSbTe Alloy by Microstructure Modulation via Cyclic Spark Plasma Sintering with Liquid Phase. *Advanced Functional Materials* (2021). https://doi.org/10.1002/adfm.202009681

[255] Wenhao Xie et al. Synergistic strategy for enhancing the thermoelectric properties of Bi0.5Sb1.5Te3 with excess Te through low-temperature liquid phase sintering method. *Journal of the European Ceramic Society* (2024). https://doi.org/10.1016/j.jeurceramsoc.2024.03.045

[256] Qiang Zhang et al. Commercially scalable (Bi,Sb)2Te3 thermoelectrics via interfacial defects evolution for advanced power generators. *Acta Materialia* (2025). https://doi.org/10.1016/j.actamat.2025.121064

[257] Wenyi Chen et al. Interfacial Reconstruction Enables Enhanced Thermoelectric Performance in Bismuth Telluride‐Based Alloys. *Advanced Science* (2026). https://doi.org/10.1002/advs.78266

[258] Minhaz Morshed et al. Interfacial phases are the key to enhancing thermoelectric figure of merit. *Journal of Applied Physics* (2026). https://doi.org/10.1063/5.0307533

[259] Ying Hu et al. Enhanced thermoelectric properties for p-type BiSbTe by incorporating multiferroic BiFeO3 nanoparticles. *Journal of Alloys and Compounds* (2023). https://doi.org/10.1016/j.jallcom.2023.169850

[260] Bo Zhu et al. High thermoelectric performance in Ag-doped Bi0.5Sb1.5Te3 nanocomposites synthesized via low-temperature liquid phase sintering. *Materials Today Energy* (2024). https://doi.org/10.1016/j.mtener.2024.101717

[261] Reyhan Başar Boz et al. Enhanced thermoelectric performance of Bi0.5Sb1.5Te3 alloys via amorphous glass particle integration. *Materials Science and Engineering: B* (2025). https://doi.org/10.1016/j.mseb.2025.118544

[262] Jungmin Park et al. Enhancing Thermoelectric Properties of Bi 0.4 Sb 1.6 Te 3 by Embedding SiO 2 Nanoparticles. *ACS Applied Energy Materials* (2026). https://doi.org/10.1021/acsaem.5c03890

[263] Kangpeng Jin et al. All-Inorganic Halide Perovskites Boost High-Ranged Figure-of-Merit in Bi 0.4 Sb 1.6 Te 3 for Thermoelectric Cooling and Low-Grade Heat Recovery. *ACS Nano* (2024). https://doi.org/10.1021/acsnano.4c03926

[264] Vaskuri C. S. Theja et al. 2D MXene Interface Engineered Bismuth Telluride Thermoelectric Module with Improved Efficiency for Waste Heat Recovery. *Advanced Materials Technologies* (2024). https://doi.org/10.1002/admt.202301722

[265] Karan Giri et al. Interface‐Engineered Bi 0.5 Sb 1.5 Te 3 /WSe 2 Heterostructures for Enhanced Thermoelectric Performance. *Small* (2026). https://doi.org/10.1002/smll.202511503

[266] Adil Mansoor et al. Introducing atomistic dynamics at van der Waals surfaces for enhancing the thermoelectric performance of layered Bi 0.4 Sb 1.6 Te 3. *Energy & Environmental Science* (2025). https://doi.org/10.1039/d4ee04930f

[267] Wei Zhao et al. Bismuth Telluride Supported Sub-1 nm Polyoxometalate Cluster for High-Efficiency Thermoelectric Energy Conversion. *Nano Letters* (2024). https://doi.org/10.1021/acs.nanolett.4c01304

[268] Yezhen Hua et al. Single‐Atom and 1 nm Cluster Co‐Modified Thermoelectrics. *Angewandte Chemie International Edition* (2026). https://doi.org/10.1002/anie.3547171

[269] Xiaodong Wang et al. Organic/Inorganic Hybrid Design as a Route for Promoting the Bi0.5Sb1.5Te3 for High‐Performance Thermoelectric Power Generation. *Advanced Functional Materials* (2022). https://doi.org/10.1002/adfm.202200307

[270] Shuankui Li et al. Construct Amorphous Polymer Interface to Enhance the Thermoelectric Performance of Commercial Bi0.5Sb1.5Te3 Materials. *ACS Applied Materials & Interfaces* (2024). https://doi.org/10.1021/acsami.3c17859

[271] Jiushun Zhu et al. Engineering the Thermoelectric and Magnetocaloric Performance of Bi0.4Sb1.6Te3–Cr5Te6 Composites. *ACS Applied Energy Materials* (2025). https://doi.org/10.1021/acsaem.5c00443

[272] Chengshan Liu et al. Optimizing Room‐Temperature Thermoelectric and Magnetocaloric Performance via Constructing Multi‐Scale Interfacial Phases in LaFeSi/BiSbTe Thermo‐Electro‐Magnetic Refrigeration Materials. *Advanced Functional Materials* (2025). https://doi.org/10.1002/adfm.202415368

[273] Longzhou Li et al. Optimizing magnetocaloric and thermoelectric performance of MnCoGe/BiSbTe composites by regulating magnetostructural transition and element diffusion. *Materials Characterization* (2023). https://doi.org/10.1016/j.matchar.2023.112760

[274] Bongki Min et al. Texture-induced reduction in electrical resistivity of p-type (Bi,Sb)2Te3 by a hot extrusion. *Journal of Alloys and Compounds* (2018). https://doi.org/10.1016/j.jallcom.2018.06.026

[275] Hao Zhu et al. Strong texture in nanostructured bulk Bi0.5Sb1.5Te3 leads to superior thermoelectric and mechanical performance. *Journal of Materials Science & Technology* (2025). https://doi.org/10.1016/j.jmst.2024.12.086

[276] Junhao Qiu et al. Enhancing the Thermoelectric and Mechanical Properties of Bi0.5Sb1.5Te3 Modulated by the Texture and Dense Dislocation Networks. *ACS Applied Materials & Interfaces* (2021). https://doi.org/10.1021/acsami.1c19172

[277] Bo Zhu et al. Enhanced thermoelectric performance in Bi 0.5 Sb 1.5 Te 3 /SiC composites prepared by low-temperature liquid phase sintering. *Journal of Materials Chemistry A* (2023). https://doi.org/10.1039/d2ta09850d

[278] Ioanna Ioannou et al. Low-cost preparation of highly-efficient thermoelectric BixSb2-xTe3 nanostructured powders via mechanical alloying. *Journal of Solid State Chemistry* (2023). https://doi.org/10.1016/j.jssc.2022.123823

[279] Fangjian Li et al. Realizing high thermoelectric performance of BixSb2-xTe3 by slow hot extrusion. *Journal of Alloys and Compounds* (2026). https://doi.org/10.1016/j.jallcom.2026.187997

[280] Ruifeng Xiong et al. Cold-press sintering and particle-size engineering of Bi0.3Sb1.7Te3 for enhanced thermoelectric performance. *iScience* (2026). https://doi.org/10.1016/j.isci.2026.115544

[281] Hao Zhu et al. Nonequilibrium Solidification Kinetics Engineer Rich Microstructures and Strong Texture in p -Type Bi 0.5 Sb 1.5 Te 3 Ribbons. *Langmuir* (2026). https://doi.org/10.1021/acs.langmuir.6c01597

[282] Chaohua Zhang et al. Gibbs Adsorption and Zener Pinning Enable Mechanically Robust High‐Performance Bi 2 Te 3 ‐Based Thermoelectric Devices. *Advanced Science* (2023). https://doi.org/10.1002/advs.202302688

[283] Fengkai Guo et al. BiSbTe alloy with high thermoelectric and mechanical performance for power generation. *Scripta Materialia* (2022). https://doi.org/10.1016/j.scriptamat.2022.114801

[284] Qianqian Sun et al. High density lath twins lead to high thermoelectric conversion efficiency in Bi 2 Te 3 modules. *Materials Horizons* (2025). https://doi.org/10.1039/d4mh00977k

[285] Enzheng Shi et al. Origin of inhomogeneity in spark plasma sintered bismuth antimony telluride thermoelectric nanocomposites. *Nano Research* (2020). https://doi.org/10.1007/s12274-019-2590-6

[286] Sairam Antharam et al. Milliwatt-scale 3D thermoelectric generators via additive screen printing. *Energy & Environmental Science* (2025). https://doi.org/10.1039/d5ee01151e

[287] Mateusz Pindel et al. Comparative PECS and LPBF Processing of Bi0.5Sb1.5Te3: Microstructure, Texture, and Thermoelectric Performance. *ACS Applied Materials & Interfaces* (2026). https://doi.org/10.1021/acsami.6c14017

[288] Peyala Dharmaiah et al. Optimization of mixed grain size structure for enhancement of thermoelectric figure of merit in p-type BiSbTe-based alloys. *Journal of Materials Science* (2022). https://doi.org/10.1007/s10853-022-07532-x

[289] Man Linghu et al. Microstructure and thermoelectric performance of Bi0.5Sb1.5Te3 rapidly prepared via solid-state reaction. *Journal of Materials Science: Materials in Electronics* (2025). https://doi.org/10.1007/s10854-025-16016-y

[290] Saurabh Thoravat et al. Mechanically Robust Dicing‐Free Thermoelectric Module Fabrication Using Anion‐Cation co‐Doped Bismuth Tellurides. *Small* (2026). https://doi.org/10.1002/smll.74188

[291] Guoying Dong et al. Oriented Bi2Te3-based films enabled high performance planar thermoelectric cooling device for hot spot elimination. *Nature Communications* (2024). https://doi.org/10.1038/s41467-024-54017-3

[292] Shuankui Li et al. Designing cost-performance porous thermoelectric materials by interface engineering through atomic layer deposition. *Journal of Materials Science & Technology* (2025). https://doi.org/10.1016/j.jmst.2024.06.037

[293] Liuwei Zhao et al. Enhanced thermoelectric performance of Bi0.3Sb1.7Te3 based alloys by dispersing TiC ceramic nanoparticles. *Journal of Alloys and Compounds* (2021). https://doi.org/10.1016/j.jallcom.2020.158376

[294] Ren‐Shuang Zhai et al. Thermoelectric performance of p‐type zone‐melted Se‐doped Bi 0.5 Sb 1.5 Te 3 alloys. *Rare Metals* (2018). https://doi.org/10.1007/s12598-018-1005-2

[295] Arun Raphel et al. High entropy phenomena induced low thermal conductivity in BiSbTe1.5Se1.5 thermoelectric alloy through mechanical alloying and spark plasma sintering. *Materials Letters* (2020). https://doi.org/10.1016/j.matlet.2020.127672

[296] Fanfan Shi et al. Improved Thermoelectric Properties of BiSbTe-AgBiSe2 Alloys by Suppressing Bipolar Excitation. *ACS Applied Energy Materials* (2021). https://doi.org/10.1021/acsaem.1c00388

[297] Xiang Qu et al. Synergistic Suppression of Bipolar Effect and Lattice Thermal Conductivity Leading to High Average Figure of Merit in Bi0.4Sb1.6Te3 Materials through Alloying with AgSbTe2. *ACS Applied Materials & Interfaces* (2024). https://doi.org/10.1021/acsami.4c12307

[298] Jiwu Xin et al. Manipulating Atomic Disorder and Mesoscale Architectures for High‐Efficiency Thermoelectric Modules. *Advanced Science* (2026). https://doi.org/10.1002/advs.74899

[299] Duo Liu et al. High Thermoelectric Performance of p-Type Bi 0.4 Sb 1.6 Te 3+ x Synthesized by Plasma-Assisted Ball Milling. *ACS Applied Materials & Interfaces* (2022). https://doi.org/10.1021/acsami.2c16646

[300] Cheng‐Lung Chen et al. Cu‐Intercalated and Structurally Tailored Layered Bi 0.5 Sb 1.5 Te 3 Achieves Enhanced Power Factor and Thermoelectric ZT. *Small* (2026). https://doi.org/10.1002/smll.202509653

[301] Wenlong ZHONG et al. Low-temperature thermoelectric properties of p-type BixSb2–xTe3–ySey-based materials. *Acta Physica Sinica* (2025). https://doi.org/10.7498/aps.74.20250150

[302] Babu Madavali et al. Predicting the thermoelectric figure of merit in p-type BiSbTe-based alloys using artificial neural network modeling. *Materials Today Communications* (2024). https://doi.org/10.1016/j.mtcomm.2024.109396

[303] C. Boyraz et al. Impact of Heavy, Large-Radius Metal Doping on the Performance of BiSbTe Compounds. *Journal of Electronic Materials* (2026). https://doi.org/10.1007/s11664-026-12788-z

[304] Mukesh Kumar et al. Radiation tolerance and transport evolution in BiSbTe 3 and BiSbTe 1.5 Se 1.5 single crystals under 100 MeV Ag + ion irradiation. *Physica Scripta* (2026). https://doi.org/10.1088/1402-4896/aeb448

[305] Zhen Tian et al. Achieving n- and p-type thermoelectric materials with the identical chemical composition BiSbTe1.5Se1.5 by defect structure engineering. *Chemical Engineering Journal* (2024). https://doi.org/10.1016/j.cej.2024.152954

[306] Mohamad Darwiche et al. A comprehensive recent review and practical insights on the usage of advanced materials and enhancement strategies in thermoelectric applications. *Results in Engineering* (2024). https://doi.org/10.1016/j.rineng.2024.103354

[307] D. Ilzycer et al. Controlled segregation of dopant in Bridgman-grown n-type thermoelectric alloys. *Journal of Crystal Growth* (1988). https://doi.org/10.1016/0022-0248(88)90348-x

[308] H. Kaibe et al. Anisotropic galvanomagnetic and thermoelectric properties of n-type Bi2Te3 single crystal with the composition of a useful thermoelectric cooling material. *Journal of Physics and Chemistry of Solids* (1989). https://doi.org/10.1016/0022-3697(89)90045-0

[309] Zdeněk Starý et al. The influence of indium content and pulverization on the thermoelectric properties of cold pressed (Bi2Te3)x(Sb2Te3)y(Bi2Se3)z N-type thermoelectric materials. *AIP Conference Proceedings* (1994). https://doi.org/10.1063/1.46817

[310] Jun Jiang et al. Fabrication and thermoelectric performance of textured n-type Bi2(Te,Se)3 by spark plasma sintering. *Materials Science and Engineering: B* (2005). https://doi.org/10.1016/j.mseb.2005.01.002

[311] Jieun Ko et al. Nanograined thermoelectric Bi2Te2.7Se0.3 with ultralow phonon transport prepared from chemically exfoliated nanoplatelets. *Journal of Materials Chemistry A* (2013). https://doi.org/10.1039/c3ta12623d

[312] Yu Liu et al. High Thermoelectric Performance in Crystallographically Textured n-Type Bi2Te3–xSex Produced from Asymmetric Colloidal Nanocrystals. *ACS Nano* (2018). https://doi.org/10.1021/acsnano.8b03099

[313] Yu‐Ke Zhu et al. Design of N‐Type Textured Bi2Te3 with Robust Mechanical Properties for Thermoelectric Micro‐Refrigeration Application. *Advanced Science* (2023). https://doi.org/10.1002/advs.202206395

[314] Pooja Puneet et al. Preferential Scattering by Interfacial Charged Defects for Enhanced Thermoelectric Performance in Few-layered n-type Bi2Te3. *Scientific Reports* (2013). https://doi.org/10.1038/srep03212

[315] Genqiang Zhang et al. Rational Synthesis of Ultrathin n-Type Bi2Te3 Nanowires with Enhanced Thermoelectric Properties. *Nano Letters* (2012). https://doi.org/10.1021/nl202935k

[316] Ping Zou et al. Effect of high pressure sintering and annealing on microstructure and thermoelectric properties of nanocrystalline Bi2Te2.7Se0.3 doped with Gd. *Progress in Natural Science: Materials International* (2014). https://doi.org/10.1016/j.pnsc.2014.05.009

[317] Yu‐Ke Zhu et al. Mediating Point Defects Endows n‐Type Bi 2 Te 3 with High Thermoelectric Performance and Superior Mechanical Robustness for Power Generation Application. *Small* (2022). https://doi.org/10.1002/smll.202201352

[318] Xusheng Liu et al. Suppressing the donor-like effect via fast extrusion engineering for high thermoelectric performance of polycrystalline Bi2Te2.79Se0.21. *Journal of Materiomics* (2023). https://doi.org/10.1016/j.jmat.2022.09.017

[319] Yu Zhang et al. Thermoelectric Cooling Performance Enhancement in BiSeTe Alloy by Microstructure Modulation via Hot Extrusion. *Small Science* (2024). https://doi.org/10.1002/smsc.202300245

[320] Cheng‐Lung Chen et al. Modulation Doping Enables Ultrahigh Power Factor and Thermoelectric ZT in n‐Type Bi 2 Te 2.7 Se 0.3. *Advanced Science* (2022). https://doi.org/10.1002/advs.202201353

[321] Jiayi Peng et al. Lattice Plainification and Intercalation Advances Power Generation and Thermoelectric Cooling in n‐type Bi2(Te, Se)3. *Advanced Energy Materials* (2025). https://doi.org/10.1002/aenm.202404653

[322] Dongrui Liu et al. Lattice plainification and band engineering lead to high thermoelectric cooling and power generation in n-type Bi2Te3 with mass production. *National Science Review* (2025). https://doi.org/10.1093/nsr/nwae448

[323] Sima Aminorroaya Yamini et al. Room-Temperature Thermoelectric Performance of n-Type Multiphase Pseudobinary Bi2Te3–Bi2S3 Compounds: Synergic Effects of Phonon Scattering and Energy Filtering. *ACS Applied Materials & Interfaces* (2023). https://doi.org/10.1021/acsami.3c01956

[324] Gwang Min Park et al. Understanding secondary phase inclusion and composition variations in the microstructure design of n-type Bi 2Te 3 alloys via selective dissolution of KCl. *Journal of Advanced Ceramics* (2023). https://doi.org/10.26599/jac.2023.9220825

[325] Chuan-Dong Zhou et al. Corrugating van der Waals gaps for decoupling heat and charge transport in layered thermoelectrics. *Science Advances* (2026). https://doi.org/10.1126/sciadv.aef9733

[326] Jun Mao et al. High thermoelectric cooling performance of n-type Mg 3 Bi 2 -based materials. *Science* (2019). https://doi.org/10.1126/science.aax7792

[327] Shaowei Song et al. Reliable metal alloy contact for Mg3+δBi1.5Sb0.5 thermoelectric devices. *Soft Science* (2022). https://doi.org/10.20517/ss.2022.11

[328] Takeo TOKIAI et al. Relationship between Thermoelectric Properties and Microstructure on n-Type (Bi2Te3)0.95(Bi2Se3)0.05 Ceramics Prepared from Mixed Powders. *Journal of the Ceramic Society of Japan* (1995). https://doi.org/10.2109/jcersj.103.917

[329] Takeo TOKIAI et al. Relationship between Thermoelectric Properties and Formation of Microstructure, and Compressive Strength and Grain Size of Bi-Te Materials. *Journal of the Ceramic Society of Japan* (1996). https://doi.org/10.2109/jcersj.104.109

[330] V.A. Kutasov et al. Improved thermoelectric material of n-type based on (Bi,Sb)2Te3 for temperatures below 200 K. *Eighteenth International Conference on Thermoelectrics. Proceedings, ICT'99 (Cat. No.99TH8407)* (1999). https://doi.org/10.1109/ict.1999.843397

[331] Ajay Soni et al. Enhanced Thermoelectric Properties of Solution Grown Bi2Te3–xSex Nanoplatelet Composites. *Nano Letters* (2012). https://doi.org/10.1021/nl2034859

[332] Xinzhi Cai et al. Improved thermoelectric properties of Bi2Te3−xSex alloys by melt spinning and resistance pressing sintering. *Journal of Physics D: Applied Physics* (2014). https://doi.org/10.1088/0022-3727/47/11/115101

[333] Mouna Gharsallah et al. Influence of Doping and Nanostructuration on n-Type Bi2(Te0.8Se0.2)3 Alloys Synthesized by Arc Melting. *Nanoscale Research Letters* (2017). https://doi.org/10.1186/s11671-016-1823-9

[334] Eunsil Lee et al. Thermoelectric Transport Properties of Cu Nanoprecipitates Embedded Bi2Te2.7Se0.3. *Journal of Nanomaterials* (2015). https://doi.org/10.1155/2015/820893

[335] Sung-Jae Joo et al. Thermoelectric properties of Bi2Te2.7Se0.3 nanocomposites embedded with MgO nanoparticles. *Journal of the Korean Physical Society* (2016). https://doi.org/10.3938/jkps.69.1314

[336] Farah M. El-Makaty et al. The effects of structural integrity of graphene on the thermoelectric properties of the n-type bismuth-telluride alloy. *Journal of Alloys and Compounds* (2021). https://doi.org/10.1016/j.jallcom.2021.160198

[337] Erdong Song et al. Highly Effective GeNi Alloy Contact Diffusion Barrier for BiSbTe Long-Term Thermal Exposure. *ACS Omega* (2019). https://doi.org/10.1021/acsomega.9b00551

[338] Weishu Liu et al. Understanding of the contact of nanostructured thermoelectric n-type Bi2Te2.7Se0.3 legs for power generation applications. *Journal of Materials Chemistry A* (2013). https://doi.org/10.1039/c3ta13456c

[339] Cuncheng Li et al. Magnetism-induced huge enhancement of the room-temperature thermoelectric and cooling performance of p-type BiSbTe alloys. *Energy & Environmental Science* (2020). https://doi.org/10.1039/c9ee03446c

[340] Shufang Wang et al. Bi(2-x)SbxTe3 Thermoelectric Composites with High Average zT Values: From Materials to Devices. *Materials Lab* (2022). https://doi.org/10.54227/mlab.20220026

