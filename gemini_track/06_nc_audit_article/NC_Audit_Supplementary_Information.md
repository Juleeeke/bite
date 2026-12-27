<div class="nc-masthead">
  <span class="nc-journal">nature communications &middot; Supplementary Information</span>
  <span style="font-size:8.0pt;color:#475569;">Version 2.0 &middot; Paired Metrological Audit of Bulk p-Type Bi<sub>x</sub>Sb<sub>2&minus;x</sub>Te<sub>3</sub></span>
</div>

# Supplementary Information

<p class="subtitle-zh">Paired metrological audit of p-type bismuth antimony telluride thermoelectrics quantifies surviving performance gains</p>

## Supplementary Note S1 | Scope Boundaries, Non-Final PDF Provenance, and Orthogonal Validation Architecture

This Supplementary Information provides complete audit logs, sample-level matrices, protocol deviation records, and sensitivity analyses supporting the main article. Four scope and provenance notes govern interpretation:

1. **Out-of-scope domains (deferred to dedicated audits):** Thin films and flexible/printed membranes (31 retrieved PDFs), mechanical fracture-toughness Pareto frontiers (reported in &lt;15% of paired bulk studies), and machine-learning surrogate training were excluded from the primary bulk/composite paired meta-analysis to preserve identical physical transport geometry.
2. **Pre-screen attrition from 124 retrieved PDFs to 71 bulk/composite candidates (53 excluded prior to eligibility table):** 31 thin films/coatings, 6 device-modeling/diffusion-barrier studies, 5 review articles, 2 DFT-only studies, 1 external metrology benchmark retained strictly as a physical reference (Kumari et al., 2025), and 8 non-BST-matrix, precursor-ribbon, conference, non-English, or low-metadata files.
3. **Non-final PDF version provenance (3 in-scope files):** Three locally archived PDFs were arXiv preprints or author manuscripts rather than final publisher typeset versions: Fortulan et al. (2024, arXiv preprint), Song et al. (2024, arXiv preprint; unpaired), and Deng et al. (2018, <em>Sci. Adv.</em> author manuscript). The 10&times; power-factor y-axis label typo in Fortulan et al. Fig. 2c is therefore attributed strictly to the arXiv manuscript copy pending version-of-record verification.
4. **Orthogonal four-field sample validator:** Every measurement row (136 pair endpoints; 124 deduplicated unique samples; 0 shared-sample contradictions) is evaluated independently on algebraic consistency, directional consistency, physical plausibility (Cahill amorphous floor harmonized to 0.31 W m<sup>&minus;1</sup> K<sup>&minus;1</sup>; direct 14 T <em>L</em> in Candolfi et al. tagged <code>inelastic_L_measured</code> rather than error), and source-copy provenance.

## Supplementary Figures

<div class="fig-block">
  <img src="file:///Users/juleyau/code/综述/gemini_track/06_nc_audit_article/figures_v2_print/FigS1_LOO_Subgroups_v2.png" alt="Supplementary Figure 1"/>
  <div class="fig-caption"><strong>Supplementary Fig. 1 | Leave-one-out sensitivity and exploratory subgroup meta-analyses.</strong> <strong>a</strong>, Tier-1 leave-one-out pooled peak <em>zT</em> gains with HKSJ 95% CIs (<em>n</em> = 22, range +21.6% to +31.5%). <strong>b</strong>, Unadjusted subgroup means with 10,000-resample BCa 95% CIs across five covariates (CIs suppressed for <em>n</em> &le; 3); after Benjamini&ndash;Hochberg FDR adjustment across all 11 exploratory tests, zero contrasts remain significant at <em>q</em> &lt; 0.05 (Supplementary Table S8).</div>
</div>

<div class="fig-block">
  <img src="file:///Users/juleyau/code/综述/gemini_track/06_nc_audit_article/figures_v2_print/FigS2_Forensic_Cases_v2.png" alt="Supplementary Figure 2"/>
  <div class="fig-caption"><strong>Supplementary Fig. 2 | Primary-PDF forensic case studies.</strong> <strong>a</strong>, Bhatt et al. (2025): substituting the authors' own Table 1 SPB Lorenz values (<em>L</em> = 1.723 and 1.634&times;10<sup>&minus;8</sup> W&middot;&Omega;&middot;K<sup>&minus;2</sup>) into reported &sigma; = 1,667 S cm<sup>&minus;1</sup> yields &kappa;<sub>e</sub> &gt; &kappa;<sub>tot</sub> = 0.80 W m<sup>&minus;1</sup> K<sup>&minus;1</sup> (negative &kappa;<sub>L</sub>), whereas Fig. 4b plots an implicit undisclosed <em>L</em> = 1.11&times;10<sup>&minus;8</sup>. <strong>b</strong>, Deng et al. (2018): cross-direction mixing in sample <em>x</em> = 25 F inflates peak <em>zT</em> from co-directional 1.24 (+14.8%) to verbatim 1.70 (+57.4% above control 1.08; +37.1% above co-directional; digitized Fig. 5D peak 1.72). <strong>c</strong>, Qin et al. (2022): dual-pass trapezoidal integration shows text <em>zT</em><sub>avg</sub> = 1.07 matches the &delta; = &minus;0.02 curve (1.084) rather than &delta; = &minus;0.03 (0.899, maximum 1.02; no published corrigendum identified at audit date).</div>
</div>

<div class="fig-block">
  <img src="file:///Users/juleyau/code/综述/gemini_track/06_nc_audit_article/figures_v2_print/FigS3_Digitization_QA_v2.png" alt="Supplementary Figure 3"/>
  <div class="fig-caption"><strong>Supplementary Fig. 3 | Dual-pass curve digitization repeatability and 12-anchor external validation.</strong> <strong>a</strong>, Parity plot across 188 dual-pass matched knots (Pearson <em>r</em> = 0.9823, median APE = 0.94%). <strong>b</strong>, Bland&ndash;Altman agreement showing nonparametric 2.5th&ndash;97.5th percentiles [&minus;0.037, +0.058] (shaded) and post-outlier LoA [&minus;0.039, +0.034] across 183 non-occluded knots. <strong>c</strong>, External verification against all 12 published <em>zT</em><sub>avg</sub> anchors (11 concordant anchors MAPE = 0.63%; single outlier is Qin et al. 2022 &delta; = &minus;0.03 text swap).</div>
</div>

## Supplementary Tables

<div class="table-title">Supplementary Table S1 | Full-text eligibility exclusions from the 71 screened bulk/composite candidates (<em>n</em> = 14)</div>
<table class="compact-table">
<thead><tr><th>ID</th><th>Lead author (Year)</th><th>DOI</th><th>Primary exclusion reason</th></tr></thead>
<tbody><tr><td>P136</td><td>Clayton Halbert (2026)</td><td><code>10.1103/ks5f-s1hm</code></td><td>structural high pressure only no TE transport</td></tr>
<tr><td>P144</td><td>G. Poojitha (2026)</td><td><code>10.1038/s41598-026-54090-2</code></td><td>Bi rich n to p transition not p type BST</td></tr>
<tr><td>P157</td><td>Siqi Liu (2025)</td><td><code>10.1038/s41467-025-64749-5</code></td><td>microscopy STPM mechanism only no paired bulk zT</td></tr>
<tr><td>P169</td><td>Chenxi Zhao (2025)</td><td><code>10.1103/physrevlett.134.086401</code></td><td>ARPES single crystal physics no paired treatment</td></tr>
<tr><td>P198</td><td>Rui Cheng (2024)</td><td><code>10.1126/sciadv.adn9959</code></td><td>thin film epitaxial ARPES PF only</td></tr>
<tr><td>P212</td><td>Muhammed Yilmaz (2024)</td><td><code>10.1021/acsami.3c19309</code></td><td>paint coating PF only no bulk zT</td></tr>
<tr><td>P215</td><td>Saeed Masoumi (2024)</td><td><code>10.1039/d4tc00881b</code></td><td>thin film PEDOT PSS hybrid PF only</td></tr>
<tr><td>P241</td><td>Do Thi Kim Anh (2023)</td><td><code>10.25073/2588-1124/vnumap.4833</code></td><td>high pressure PF only no kappa or zT</td></tr>
<tr><td>P093</td><td>Svenja Bäßler (2013)</td><td><code>10.1088/0957-4484/24/49/495402</code></td><td>nanowire 1D PF only no bulk zT</td></tr>
<tr><td>P106</td><td>Jekaterina Kuleshova (2010)</td><td><code>10.1021/la101952y</code></td><td>thin film electrodeposited no kappa</td></tr>
<tr><td>P022</td><td>Yucheng Lan (2009)</td><td><code>10.1021/nl803235n</code></td><td>TEM microstructure followup no new paired zT</td></tr>
<tr><td>P110</td><td>Yixin Zhao (2009)</td><td><code>10.1021/am900148d</code></td><td>nanocrystal synthesis XPS only no TE transport</td></tr>
<tr><td>P121</td><td>Kazuhiro Hasezaki (1994)</td><td><code>10.2320/matertrans1989.35.428</code></td><td>pre 2008 and scanned unreadable</td></tr>
<tr><td>P125</td><td>W. M. Yim (1966)</td><td><code>10.1007/bf00549720</code></td><td>pre 2008 classic historical anchor</td></tr></tbody>
</table>

<div class="table-title">Supplementary Table S2 | Complete 53-paper paired audit registry with per-item 8-bit retrospective audit matrix</div>
<p style="font-size:7.1pt;color:#475569;margin-top:-3px;">Bit order (left to right): [1] within-paper control, [2] directions disclosed, [3] co-directional pair, [4] single-factor isolated, [5] measured <em>C</em><sub>p</sub> (DSC) or direct steady-state PPMS, [6] Lorenz model disclosed, [7] explicit physics cross-check pass, [8] stability/cycling or reproducibility stats. Superscripts: <sup>arXiv</sup> arXiv preprint copy; <sup>MS</sup> author manuscript copy; <sup>9%</sup> verified 9.0% inter-panel offset in pristine BST Figs. 4f/5a/7d. Note on Zhou (2025): verbatim p. 3 reports peak <em>zT</em> range 1.91&ndash;1.97 (BST-S 1.91, BST-1 1.97; digitized 1.98 in Table S4).</p>
<table class="compact-table">
<thead><tr><th>Ref.</th><th>Study</th><th>Tier</th><th>Axis</th><th><em>C</em><sub>p</sub></th><th>Peak <em>zT</em><sub>max</sub> (gain)</th><th>8-bit Audit Matrix (Score)</th></tr></thead>
<tbody><tr><td>[16]</td><td>Park (2026)</td><td>Tier 1</td><td>&parallel;</td><td>Unsp.</td><td>0.89&rarr;1.28 (+43.8%)</td><td><code>11110111</code> (7/8)</td></tr>
<tr><td>[23]</td><td>Cao (2025)</td><td>Tier 1</td><td>&parallel;g</td><td>DSC</td><td>0.94&rarr;1.11 (+18.1%)</td><td><code>11111011</code> (7/8)</td></tr>
<tr><td>[25]</td><td>Kumar (2025)</td><td>Tier 1</td><td>&parallel;</td><td>DSC</td><td>1.09&rarr;1.33 (+22.0%)</td><td><code>11111111</code> (8/8)</td></tr>
<tr><td>[31]</td><td>Jin (2024)<sup>9%</sup></td><td>Tier 1</td><td>&parallel;</td><td>DP</td><td>1.00&rarr;1.50 (+50.0%)</td><td><code>11110111</code> (7/8)</td></tr>
<tr><td>[33]</td><td>Tan (2024)</td><td>Tier 1</td><td>&perp;</td><td>DP</td><td>1.04&rarr;1.35 (+29.8%)</td><td><code>11110111</code> (7/8)</td></tr>
<tr><td>[34]</td><td>Qu (2024)</td><td>Tier 1</td><td>&perp;</td><td>Unsp.</td><td>1.22&rarr;1.35 (+10.7%)</td><td><code>11110110</code> (6/8)</td></tr>
<tr><td>[35]</td><td>Zhao (2024)</td><td>Tier 1</td><td>&parallel;</td><td>Unsp.</td><td>1.01&rarr;1.46 (+44.6%)</td><td><code>11110111</code> (7/8)</td></tr>
<tr><td>[37]</td><td>Fortulan (2024)<sup>arXiv</sup></td><td>Tier 1</td><td>&perp;</td><td>DSC</td><td>0.36&rarr;1.39 (+286.1%)</td><td><code>11111110</code> (7/8)</td></tr>
<tr><td>[40]</td><td>Qin (2022)</td><td>Tier 1</td><td>&perp;</td><td>DP</td><td>1.34&rarr;1.01 (-24.6%)</td><td><code>11110111</code> (7/8)</td></tr>
<tr><td>[41]</td><td>Lee (2022)</td><td>Tier 1</td><td>&parallel;</td><td>DSC</td><td>1.02&rarr;1.31 (+28.4%)</td><td><code>11111111</code> (8/8)</td></tr>
<tr><td>[42]</td><td>Tong (2022)</td><td>Tier 1</td><td>&perp;</td><td>DP</td><td>1.00&rarr;1.30 (+30.0%)</td><td><code>11110110</code> (6/8)</td></tr>
<tr><td>[44]</td><td>Liu (2022)</td><td>Tier 1</td><td>&perp;</td><td>DP</td><td>1.20&rarr;1.40 (+16.7%)</td><td><code>11110110</code> (6/8)</td></tr>
<tr><td>[47]</td><td>Shi (2021)</td><td>Tier 1</td><td>&perp;</td><td>DSC</td><td>0.88&rarr;1.10 (+25.0%)</td><td><code>11111110</code> (7/8)</td></tr>
<tr><td>[49]</td><td>Kim (2021)</td><td>Tier 1</td><td>&perp;</td><td>DP</td><td>0.81&rarr;1.00 (+23.5%)</td><td><code>11110110</code> (6/8)</td></tr>
<tr><td>[51]</td><td>Kim (2021)</td><td>Tier 1</td><td>&perp;</td><td>DP</td><td>0.70&rarr;0.74 (+5.7%)</td><td><code>11110110</code> (6/8)</td></tr>
<tr><td>[52]</td><td>Li (2020)</td><td>Tier 1</td><td>&perp;</td><td>DSC</td><td>1.14&rarr;1.50 (+31.6%)</td><td><code>11111111</code> (8/8)</td></tr>
<tr><td>[53]</td><td>Wei (2020)</td><td>Tier 1</td><td>&perp;</td><td>DSC</td><td>0.95&rarr;1.15 (+21.1%)</td><td><code>11111100</code> (6/8)</td></tr>
<tr><td>[56]</td><td>Deng (2018)</td><td>Tier 1</td><td>&perp;</td><td>DSC</td><td>1.06&rarr;1.40 (+32.1%)</td><td><code>11111111</code> (8/8)</td></tr>
<tr><td>[57]</td><td>Deng (2018)<sup>MS</sup></td><td>Tier 1</td><td>&perp;</td><td>DSC</td><td>1.08&rarr;1.24 (+14.8%)</td><td><code>11111111</code> (8/8)</td></tr>
<tr><td>[59]</td><td>Shin (2018)</td><td>Tier 1</td><td>&perp;</td><td>DSC</td><td>1.06&rarr;1.52 (+43.4%)</td><td><code>11111111</code> (8/8)</td></tr>
<tr><td>[63]</td><td>Lee (2012)</td><td>Tier 1</td><td>&perp;</td><td>DSC</td><td>0.98&rarr;1.35 (+37.8%)</td><td><code>11111110</code> (7/8)</td></tr>
<tr><td>[64]</td><td>Keshavarz (2012)</td><td>Tier 1</td><td>&parallel;g</td><td>DSC</td><td>1.04&rarr;0.86 (-17.3%)</td><td><code>11111001</code> (6/8)</td></tr>
<tr><td>[20]</td><td>Zhou (2025)</td><td>Tier 2</td><td>&parallel;</td><td>DSC</td><td>0.90&rarr;1.91 (+112.2%)</td><td><code>11101111</code> (7/8)</td></tr>
<tr><td>[22]</td><td>Candolfi (2025)</td><td>Tier 2</td><td>&perp;</td><td>PPMS</td><td>0.83&rarr;0.71 (-14.5%)</td><td><code>11101111</code> (7/8)</td></tr>
<tr><td>[27]</td><td>Zhu (2025)</td><td>Tier 2</td><td>&parallel;</td><td>DP</td><td>1.22&rarr;0.70 (-42.6%)</td><td><code>11100110</code> (5/8)</td></tr>
<tr><td>[30]</td><td>Qin (2025)</td><td>Tier 2</td><td>&parallel;</td><td>Unsp.</td><td>0.89&rarr;1.30 (+46.1%)</td><td><code>11100110</code> (5/8)</td></tr>
<tr><td>[32]</td><td>Tanvir (2024)</td><td>Tier 2</td><td>&perp;</td><td>DSC</td><td>0.56&rarr;1.33 (+137.5%)</td><td><code>11101111</code> (7/8)</td></tr>
<tr><td>[36]</td><td>Li (2024)</td><td>Tier 2</td><td>&perp;</td><td>Unsp.</td><td>0.98&rarr;1.22 (+24.5%)</td><td><code>11100111</code> (6/8)</td></tr>
<tr><td>[46]</td><td>Dharmaiah (2022)</td><td>Tier 2</td><td>&parallel;</td><td>DSC</td><td>1.13&rarr;1.16 (+2.7%)</td><td><code>11101110</code> (6/8)</td></tr>
<tr><td>[55]</td><td>Qiu (2019)</td><td>Tier 2</td><td>&parallel;g</td><td>DSC</td><td>1.02&rarr;1.10 (+7.8%)</td><td><code>11101001</code> (5/8)</td></tr>
<tr><td>[60]</td><td>Zheng (2017)</td><td>Tier 2</td><td>&perp;</td><td>DSC</td><td>0.98&rarr;1.15 (+17.3%)</td><td><code>11101111</code> (7/8)</td></tr>
<tr><td>[62]</td><td>Nguyen (2012)</td><td>Tier 2</td><td>&parallel;</td><td>DSC</td><td>1.00&rarr;1.36 (+36.0%)</td><td><code>11101110</code> (6/8)</td></tr>
<tr><td>[66]</td><td>Shen (2010)</td><td>Tier 2</td><td>&perp;</td><td>DSC</td><td>0.90&rarr;1.32 (+46.7%)</td><td><code>11101111</code> (7/8)</td></tr>
<tr><td>[67]</td><td>Poudel (2008)</td><td>Tier 2</td><td>&perp;</td><td>DSC</td><td>1.04&rarr;1.42 (+36.5%)</td><td><code>11101011</code> (6/8)</td></tr>
<tr><td>[68]</td><td>Ma (2008)</td><td>Tier 2</td><td>&perp;</td><td>DSC</td><td>1.04&rarr;1.28 (+23.1%)</td><td><code>11101011</code> (6/8)</td></tr>
<tr><td>[17]</td><td>Ma (2026)</td><td>Tier 3</td><td>Unsp.</td><td>Unsp.</td><td>1.20&rarr;1.56 (+30.0%)</td><td><code>10010111</code> (5/8)</td></tr>
<tr><td>[18]</td><td>Boyraz (2026)</td><td>Tier 3</td><td>Unsp.</td><td>DSC</td><td>0.99&rarr;1.12 (+13.1%)</td><td><code>10011010</code> (4/8)</td></tr>
<tr><td>[21]</td><td>Mansoor (2025)</td><td>Tier 3</td><td>Unsp.</td><td>Unsp.</td><td>1.06&rarr;1.54 (+45.3%)</td><td><code>10010111</code> (5/8)</td></tr>
<tr><td>[26]</td><td>Xie (2025)</td><td>Tier 3</td><td>Unsp.</td><td>Unsp.</td><td>0.53&rarr;1.28 (+141.5%)</td><td><code>10010010</code> (3/8)</td></tr>
<tr><td>[28]</td><td>Linghu (2025)</td><td>Tier 3</td><td>Unsp.</td><td>DP</td><td>0.89&rarr;0.96 (+7.9%)</td><td><code>10010110</code> (4/8)</td></tr>
<tr><td>[29]</td><td>Zhong (2025)</td><td>Tier 3</td><td>Unsp.</td><td>DSC</td><td>1.17&rarr;1.31 (+12.0%)</td><td><code>10011110</code> (5/8)</td></tr>
<tr><td>[38]</td><td>Ma (2024)</td><td>Tier 3</td><td>Unsp.</td><td>DP</td><td>1.08&rarr;1.14 (+5.6%)</td><td><code>10010110</code> (4/8)</td></tr>
<tr><td>[39]</td><td>Zhu (2023)</td><td>Tier 3</td><td>Unsp.</td><td>DSC</td><td>0.83&rarr;1.05 (+26.5%)</td><td><code>10001110</code> (4/8)</td></tr>
<tr><td>[43]</td><td>Bai (2022)</td><td>Tier 3</td><td>Unsp.</td><td>DSC</td><td>1.03&rarr;1.60 (+55.3%)</td><td><code>10001010</code> (3/8)</td></tr>
<tr><td>[45]</td><td>Cheng (2022)</td><td>Tier 3</td><td>Unsp.</td><td>Const.</td><td>1.06&rarr;1.31 (+23.6%)</td><td><code>10010110</code> (4/8)</td></tr>
<tr><td>[48]</td><td>Femi (2021)</td><td>Tier 3</td><td>Unsp.</td><td>Unsp.</td><td>0.17&rarr;0.73 (+329.4%)</td><td><code>10000010</code> (2/8)</td></tr>
<tr><td>[50]</td><td>Sharief (2021)</td><td>Tier 3</td><td>Unsp.</td><td>DSC</td><td>0.90&rarr;0.95 (+5.6%)</td><td><code>10011110</code> (5/8)</td></tr>
<tr><td>[54]</td><td>Nozariasbmarz (2020)</td><td>Tier 3</td><td>Unsp.</td><td>DSC</td><td>1.07&rarr;1.24 (+15.9%)</td><td><code>10011010</code> (4/8)</td></tr>
<tr><td>[58]</td><td>Pakdel (2018)</td><td>Tier 3</td><td>Unsp.</td><td>DSC</td><td>1.22&rarr;1.51 (+23.8%)</td><td><code>10011111</code> (6/8)</td></tr>
<tr><td>[61]</td><td>Kim (2015)</td><td>Tier 3</td><td>Unsp.</td><td>Unsp.</td><td>1.28&rarr;1.86 (+45.3%)</td><td><code>10000111</code> (4/8)</td></tr>
<tr><td>[65]</td><td>Shen (2011)</td><td>Tier 3</td><td>Unsp.</td><td>DSC</td><td>0.70&rarr;1.07 (+52.9%)</td><td><code>10001110</code> (4/8)</td></tr>
<tr><td>[19]</td><td>Pindel (2026)</td><td>Tier 4</td><td>&perp;/&parallel;</td><td>DP</td><td>1.10&rarr;0.50 (-54.5%)</td><td><code>11000001</code> (3/8)</td></tr>
<tr><td>[24]</td><td>Bhatt (2025)</td><td>Tier 4</td><td>Unsp.</td><td>DSC</td><td>1.50&rarr;2.20 (+46.7%)</td><td><code>10011101</code> (5/8)</td></tr></tbody>
</table>

<div class="table-title" style="page-break-before: always; break-inside: avoid;">Supplementary Table S3 | Degeneracy-aware Lorenz stress test, <em>T</em> (K), <em>L</em><sub>0</sub> = 2.44, and WF error amplification (<em>n</em> = 48 primary pairs)</div>
<table class="compact-table">
<thead><tr><th>Ref.</th><th>Study</th><th><em>T</em> (K)</th><th><em>L</em><sub>SPB</sub> c/m</th><th>&kappa;<sub>L</sub> at SPB (<em>f</em>=1)</th><th>&kappa;<sub>L</sub> at <em>f</em>=0.742</th><th>&kappa;<sub>L,mod</sub> (<em>L</em><sub>0</sub>=2.44)</th><th>WF amp. (SD%)</th><th>Degeneracy-aware class</th></tr></thead>
<tbody><tr><td>[47]</td><td>Shi (2021)</td><td>300</td><td>1.58/1.69</td><td>0.840&rarr;0.728</td><td>0.920&rarr;0.922</td><td>0.397</td><td>2.03&times; (14.8%)</td><td>Base &lt;15% (flip)</td></tr>
<tr><td>[38]</td><td>Ma (2024)</td><td>300</td><td>1.56/1.65</td><td>0.626&rarr;0.611</td><td>0.683&rarr;0.773</td><td>0.310</td><td>2.03&times; (14.8%)</td><td>Base &lt;15% (flip)</td></tr>
<tr><td>[66]</td><td>Shen (2010)</td><td>300</td><td>1.61/1.56</td><td>0.611&rarr;0.533</td><td>0.696&rarr;0.602</td><td>0.383</td><td>1.5&times; (9.2%)</td><td>Base &lt;15% (stable)</td></tr>
<tr><td>[50]</td><td>Sharief (2021)</td><td>300</td><td>1.57/1.57</td><td>0.810&rarr;0.715</td><td>0.875&rarr;0.777</td><td>0.582</td><td>1.34&times; (7.5%)</td><td>Base &lt;15% (stable)</td></tr>
<tr><td>[22]</td><td>Candolfi (2025)</td><td>300</td><td>1.68/1.72</td><td>0.734&rarr;0.649</td><td>0.932&rarr;0.830</td><td>0.354</td><td>2.08&times; (15.3%)</td><td>Base &lt;15% (stable)</td></tr>
<tr><td>[51]</td><td>Kim (2021)</td><td>300</td><td>1.61/1.63</td><td>1.039&rarr;0.960</td><td>1.135&rarr;1.068</td><td>0.750</td><td>1.44&times; (8.5%)</td><td>Base &lt;15% (stable)</td></tr>
<tr><td>[49]</td><td>Kim (2021)</td><td>300</td><td>1.57/1.56</td><td>0.811&rarr;0.756</td><td>0.868&rarr;0.816</td><td>0.624</td><td>1.31&times; (7.3%)</td><td>Base &lt;15% (stable)</td></tr>
<tr><td>[57]</td><td>Deng (2018)</td><td>300</td><td>1.58/1.59</td><td>0.676&rarr;0.679</td><td>0.757&rarr;0.783</td><td>0.465</td><td>1.59&times; (10.1%)</td><td>No red. at SPB</td></tr>
<tr><td>[54]</td><td>Nozariasbmarz (2020)</td><td>298</td><td>1.67/1.61</td><td>0.417&rarr;0.421</td><td>0.542&rarr;0.511</td><td>0.239</td><td>1.83&times; (12.6%)</td><td>No red. at SPB</td></tr>
<tr><td>[58]</td><td>Pakdel (2018)</td><td>300</td><td>1.65/1.61</td><td>0.417&rarr;0.442</td><td>0.561&rarr;0.571</td><td>0.186</td><td>2.13&times; (15.8%)</td><td>No red. at SPB</td></tr>
<tr><td>[46]</td><td>Dharmaiah (2022)</td><td>300</td><td>1.65/1.64</td><td>0.621&rarr;0.671</td><td>0.750&rarr;0.826</td><td>0.381</td><td>1.89&times; (13.3%)</td><td>No red. at SPB</td></tr>
<tr><td>[40]</td><td>Qin (2022)</td><td>303</td><td>1.56/1.74</td><td>0.595&rarr;0.684</td><td>0.664&rarr;0.871</td><td>0.393</td><td>2.06&times; (15.1%)</td><td>No red. at SPB</td></tr>
<tr><td>[18]</td><td>Boyraz (2026)</td><td>300</td><td>1.57/1.56</td><td>0.379&rarr;0.452</td><td>0.412&rarr;0.498</td><td>0.352</td><td>1.39&times; (8.1%)</td><td>No red. at SPB</td></tr>
<tr><td>[27]</td><td>Zhu (2025)</td><td>300</td><td>1.64/1.63</td><td>0.635&rarr;0.823</td><td>0.781&rarr;0.904</td><td>0.664</td><td>1.39&times; (8.0%)</td><td>No red. at SPB</td></tr>
<tr><td>[23]</td><td>Cao (2025)</td><td>300</td><td>1.74/1.60</td><td>0.731&rarr;0.961</td><td>1.033&rarr;1.085</td><td>0.708</td><td>1.5&times; (9.1%)</td><td>No red. at SPB</td></tr>
<tr><td>[32]</td><td>Tanvir (2024)</td><td>300</td><td>1.81/1.55</td><td>0.386&rarr;0.540</td><td>0.591&rarr;0.599</td><td>0.408</td><td>1.43&times; (8.4%)</td><td>No red. at SPB</td></tr>
<tr><td>[19]</td><td>Pindel (2026)</td><td>300</td><td>1.79/1.83</td><td>0.399&rarr;0.935</td><td>0.593&rarr;1.094</td><td>0.730</td><td>1.66&times; (10.8%)</td><td>No red. at SPB</td></tr>
<tr><td>[34]</td><td>Qu (2024)</td><td>303</td><td>1.60/1.65</td><td>0.719&rarr;0.537</td><td>0.836&rarr;0.718</td><td>0.198</td><td>2.31&times; (17.9%)</td><td>Atten. &lt;15%</td></tr>
<tr><td>[33]</td><td>Tan (2024)</td><td>300</td><td>1.57/1.62</td><td>0.733&rarr;0.578</td><td>0.810&rarr;0.702</td><td>0.332</td><td>1.83&times; (12.6%)</td><td>Atten. &lt;15%</td></tr>
<tr><td>[60]</td><td>Zheng (2017)</td><td>300</td><td>1.59/1.66</td><td>0.853&rarr;0.672</td><td>0.953&rarr;0.827</td><td>0.392</td><td>1.89&times; (13.2%)</td><td>Atten. &lt;15%</td></tr>
<tr><td>[42]</td><td>Tong (2022)</td><td>300</td><td>1.56/1.70</td><td>0.757&rarr;0.602</td><td>0.820&rarr;0.816</td><td>0.239</td><td>2.38&times; (18.6%)</td><td>Atten. &lt;15%</td></tr>
<tr><td>[25]</td><td>Kumar (2025)</td><td>300</td><td>1.59/1.59</td><td>0.648&rarr;0.529</td><td>0.716&rarr;0.620</td><td>0.342</td><td>1.66&times; (10.8%)</td><td>Atten. &lt;15%</td></tr>
<tr><td>[44]</td><td>Liu (2022)</td><td>300</td><td>1.60/1.63</td><td>0.625&rarr;0.523</td><td>0.722&rarr;0.667</td><td>0.246</td><td>2.06&times; (15.2%)</td><td>Atten. &lt;15%</td></tr>
<tr><td>[56]</td><td>Deng (2018)</td><td>300</td><td>1.61/1.63</td><td>0.741&rarr;0.628</td><td>0.846&rarr;0.771</td><td>0.353</td><td>1.88&times; (13.1%)</td><td>Atten. &lt;15%</td></tr>
<tr><td>[41]</td><td>Lee (2022)</td><td>300</td><td>1.61/1.67</td><td>0.647&rarr;0.549</td><td>0.746&rarr;0.704</td><td>0.272</td><td>2.09&times; (15.5%)</td><td>Atten. &lt;15%</td></tr>
<tr><td>[20]</td><td>Zhou (2025)</td><td>300</td><td>1.63/1.64</td><td>0.937&rarr;0.180</td><td>1.069&rarr;0.361</td><td>-0.159</td><td>4.89&times; (47.4%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[37]</td><td>Fortulan (2024)</td><td>300</td><td>1.57/1.56</td><td>1.114&rarr;0.244</td><td>1.147&rarr;0.274</td><td>0.179</td><td>1.47&times; (8.9%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[48]</td><td>Femi (2021)</td><td>300</td><td>1.65/1.65</td><td>1.124&rarr;0.554</td><td>1.149&rarr;0.630</td><td>0.411</td><td>1.53&times; (9.5%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[21]</td><td>Mansoor (2025)</td><td>300</td><td>1.58/1.61</td><td>0.963&rarr;0.506</td><td>1.055&rarr;0.643</td><td>0.227</td><td>2.06&times; (15.1%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[67]</td><td>Poudel (2008)</td><td>298</td><td>1.60/1.64</td><td>0.930&rarr;0.497</td><td>1.051&rarr;0.655</td><td>0.197</td><td>2.23&times; (17.1%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[16]</td><td>Park (2026)</td><td>300</td><td>1.64/1.63</td><td>0.909&rarr;0.497</td><td>1.039&rarr;0.627</td><td>0.245</td><td>2.02&times; (14.7%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[17]</td><td>Ma (2026)</td><td>300</td><td>1.62/1.59</td><td>0.703&rarr;0.386</td><td>0.829&rarr;0.464</td><td>0.222</td><td>1.79&times; (12.2%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[62]</td><td>Nguyen (2012)</td><td>300</td><td>1.60/1.62</td><td>0.854&rarr;0.470</td><td>0.974&rarr;0.599</td><td>0.216</td><td>2.06&times; (15.1%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[61]</td><td>Kim (2015)</td><td>300</td><td>1.58/1.57</td><td>0.574&rarr;0.341</td><td>0.661&rarr;0.431</td><td>0.148</td><td>2.03&times; (14.7%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[65]</td><td>Shen (2011)</td><td>300</td><td>1.55/1.53</td><td>0.780&rarr;0.499</td><td>0.816&rarr;0.530</td><td>0.427</td><td>1.24&times; (6.7%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[59]</td><td>Shin (2018)</td><td>300</td><td>1.65/1.62</td><td>0.698&rarr;0.450</td><td>0.851&rarr;0.599</td><td>0.157</td><td>2.29&times; (17.7%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[68]</td><td>Ma (2008)</td><td>298</td><td>1.59/1.64</td><td>0.940&rarr;0.620</td><td>1.059&rarr;0.780</td><td>0.317</td><td>2.0&times; (14.5%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[63]</td><td>Lee (2012)</td><td>320</td><td>1.58/1.63</td><td>0.630&rarr;0.426</td><td>0.692&rarr;0.540</td><td>0.206</td><td>2.04&times; (14.9%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[39]</td><td>Zhu (2023)</td><td>300</td><td>1.61/1.60</td><td>0.605&rarr;0.437</td><td>0.673&rarr;0.500</td><td>0.310</td><td>1.56&times; (9.7%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[30]</td><td>Qin (2025)</td><td>300</td><td>1.61/1.62</td><td>0.926&rarr;0.694</td><td>1.035&rarr;0.819</td><td>0.449</td><td>1.7&times; (11.2%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[26]</td><td>Xie (2025)</td><td>305</td><td>1.57/1.58</td><td>1.161&rarr;0.875</td><td>1.209&rarr;1.005</td><td>0.599</td><td>1.58&times; (9.9%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[31]</td><td>Jin (2024)</td><td>300</td><td>1.57/1.59</td><td>0.729&rarr;0.552</td><td>0.783&rarr;0.639</td><td>0.370</td><td>1.61&times; (10.3%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[36]</td><td>Li (2024)</td><td>300</td><td>1.61/1.60</td><td>0.726&rarr;0.551</td><td>0.825&rarr;0.636</td><td>0.379</td><td>1.6&times; (10.1%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[35]</td><td>Zhao (2024)</td><td>298</td><td>1.62/1.58</td><td>0.606&rarr;0.470</td><td>0.695&rarr;0.545</td><td>0.311</td><td>1.62&times; (10.3%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[45]</td><td>Cheng (2022)</td><td>300</td><td>1.61/1.60</td><td>0.632&rarr;0.503</td><td>0.742&rarr;0.606</td><td>0.296</td><td>1.79&times; (12.1%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[52]</td><td>Li (2020)</td><td>300</td><td>1.62/1.58</td><td>0.693&rarr;0.556</td><td>0.818&rarr;0.655</td><td>0.347</td><td>1.69&times; (11.1%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[29]</td><td>Zhong (2025)</td><td>300</td><td>1.65/1.63</td><td>0.477&rarr;0.400</td><td>0.617&rarr;0.524</td><td>0.163</td><td>2.2&times; (16.7%)</td><td>Robust &ge;15%</td></tr>
<tr><td>[24]</td><td>Bhatt (2025)</td><td>303</td><td>1.72/1.64</td><td>-0.069&rarr;-0.027</td><td>0.155&rarr;0.186</td><td>-0.432</td><td>&mdash;&times; (&mdash;%)</td><td>Unphysical (&kappa;<sub>L</sub>&le;0)</td></tr></tbody>
</table>

<div class="table-title">Supplementary Table S4a | 10-paper dual-pass curve digitization summary (harmonized 300&ndash;473 K window)</div>
<table class="compact-table">
<thead><tr><th>Ref.</th><th>Study</th><th>Digitized <em>zT</em><sub>max</sub></th><th>Harmonized 300&ndash;473 K <em>zT</em><sub>avg</sub></th><th>&Delta;<em>T</em><sub>peak</sub></th></tr></thead>
<tbody><tr><td>[52]</td><td>Li 2020 (Fe3O4)</td><td>1.14&rarr;1.49 (+30.5%)</td><td>0.981&rarr;1.210 (+23.4%)</td><td>+0 K</td></tr>
<tr><td>[57]</td><td>Deng 2018 (Sci. Adv. Te)</td><td>1.10&rarr;1.24 (+12.7%)</td><td>0.938&rarr;1.050 (+11.9%)</td><td>+25 K</td></tr>
<tr><td>[59]</td><td>Shin 2018 (FeTe2)</td><td>1.06&rarr;1.53 (+44.4%)</td><td>0.952&rarr;1.415 (+48.8%)</td><td>+46 K</td></tr>
<tr><td>[20]</td><td>Zhou 2025 (NC SGF-RM)</td><td>0.89&rarr;1.98 (+124.0%)</td><td>0.750&rarr;1.750 (+133.4%)</td><td>+50 K</td></tr>
<tr><td>[31]</td><td>Jin 2024 (CsPbI3)</td><td>1.00&rarr;1.48 (+48.8%)</td><td>0.914&rarr;1.447 (+58.2%)</td><td>-25 K</td></tr>
<tr><td>[33]</td><td>Tan 2024 (Sb2Si2Te6)</td><td>1.04&rarr;1.35 (+29.5%)</td><td>0.883&rarr;1.237 (+40.1%)</td><td>+50 K</td></tr>
<tr><td>[34]</td><td>Qu 2024 (AgSbTe2)</td><td>1.22&rarr;1.35 (+10.8%)</td><td>1.070&rarr;1.260 (+17.8%)</td><td>+30 K</td></tr>
<tr><td>[35]</td><td>Zhao 2024 (POM)</td><td>1.03&rarr;1.46 (+42.2%)</td><td>0.950&rarr;1.286 (+35.4%)</td><td>+0 K</td></tr>
<tr><td>[40]</td><td>Qin 2022 (Nanotwins)</td><td>1.34&rarr;1.00 (-25.4%)</td><td>1.017&rarr;0.870 (-14.5%)</td><td>+150 K</td></tr>
<tr><td>[42]</td><td>Tong 2022 (Cu8GeSe6)</td><td>1.01&rarr;1.27 (+25.0%)</td><td>0.751&rarr;1.175 (+56.5%)</td><td>+50 K</td></tr></tbody>
</table>

<div class="table-title">Supplementary Table S4b | Complete verification of all 12 published <em>zT</em><sub>avg</sub> anchors over exact source windows (11 concordant MAPE = 0.63%)</div>
<table class="compact-table">
<thead><tr><th>Ref.</th><th>Study</th><th>Curve</th><th>Window</th><th>Pub.</th><th>Dig.</th><th>APE</th><th>Verification note</th></tr></thead>
<tbody><tr><td>[20]</td><td>Zhou 2025 (NC SGF-RM)</td><td>BST-1 (SGF-RM)</td><td>300-500 K</td><td>1.66</td><td>1.661</td><td>0.06%</td><td>Concordant</td></tr>
<tr><td>[31]</td><td>Jin 2024 (CsPbI3)</td><td>0.50 mol% CsPbI3/BST</td><td>300-523 K</td><td>1.40</td><td>1.404</td><td>0.29%</td><td>Concordant</td></tr>
<tr><td>[33]</td><td>Tan 2024 (Sb2Si2Te6)</td><td>x=0 BST</td><td>300-473 K</td><td>0.88</td><td>0.883</td><td>0.34%</td><td>Concordant</td></tr>
<tr><td>[33]</td><td>Tan 2024 (Sb2Si2Te6)</td><td>x=1% Sb2Si2Te6</td><td>300-473 K</td><td>1.21</td><td>1.237</td><td>2.23%</td><td>Concordant</td></tr>
<tr><td>[34]</td><td>Qu 2024 (AgSbTe2)</td><td>x=0 BM+SPS</td><td>303-483 K</td><td>1.05</td><td>1.050</td><td>0.00%</td><td>Concordant</td></tr>
<tr><td>[34]</td><td>Qu 2024 (AgSbTe2)</td><td>x=0.15 wt% AgSbTe2</td><td>303-483 K</td><td>1.25</td><td>1.250</td><td>0.00%</td><td>Concordant</td></tr>
<tr><td>[35]</td><td>Zhao 2024 (POM)</td><td>0.1 mol% PW/BST</td><td>300-473 K</td><td>1.28</td><td>1.286</td><td>0.47%</td><td>Concordant</td></tr>
<tr><td>[40]</td><td>Qin 2022 (Nanotwins)</td><td>delta=0 (Bi0.4Sb1.6Te3)</td><td>303-523 K</td><td>0.86</td><td>0.870</td><td>1.16%</td><td>Concordant</td></tr>
<tr><td>[40]</td><td>Qin 2022 (Nanotwins)</td><td>delta=-0.03 (nanotwins)</td><td>303-523 K</td><td>1.07</td><td>0.899</td><td>15.98%</td><td>Qin 2022 text attributes delta=-0.02 (1.07) to delta=-0.03 (dig 0.90)</td></tr>
<tr><td>[40]</td><td>Qin 2022 (Nanotwins)</td><td>delta=-0.02 (true zTavg=1.07)</td><td>303-523 K</td><td>1.07</td><td>1.084</td><td>1.31%</td><td>True delta=-0.02 curve matching published 1.07</td></tr>
<tr><td>[42]</td><td>Tong 2022 (Cu8GeSe6)</td><td>x=0 BST</td><td>300-500 K</td><td>0.69</td><td>0.694</td><td>0.58%</td><td>Concordant</td></tr>
<tr><td>[42]</td><td>Tong 2022 (Cu8GeSe6)</td><td>x=0.08 wt% Cu8GeSe6</td><td>300-500 K</td><td>1.13</td><td>1.135</td><td>0.44%</td><td>Concordant</td></tr></tbody>
</table>
<p style="font-size:7.1pt;color:#475569;margin-top:-4px;"><strong>Unmatched Pass-1-only knots (<em>n</em> = 10 of 198, 5.1%, occluded by legends or crossing symbols):</strong> Deng 2018 (Sci. Adv. Te) (ctrl, 300 K), Deng 2018 (Sci. Adv. Te) (ctrl, 325 K), Deng 2018 (Sci. Adv. Te) (ctrl, 350 K), Deng 2018 (Sci. Adv. Te) (ctrl, 375 K), Deng 2018 (Sci. Adv. Te) (ctrl, 400 K), Deng 2018 (Sci. Adv. Te) (mod, 400 K), Zhou 2025 (NC SGF-RM) (ctrl, 300 K), Zhou 2025 (NC SGF-RM) (ctrl, 400 K), Zhou 2025 (NC SGF-RM) (ctrl, 425 K), Qin 2022 (Nanotwins) (mod, 303 K).</p>

<div class="table-title">Supplementary Table S5 | Protocol deviations and post-hoc exploratory additions log (relative to internal locked protocol v1.0)</div>
<table class="compact-table">
<thead><tr><th>Analysis item</th><th>Locked protocol v1.0 specification</th><th>Implemented v2.0 analysis &amp; rationale</th><th>Classification</th></tr></thead>
<tbody>
<tr><td>External registration</td><td>Proposed OSF preregistration</td><td>Locked locally with Git timestamp prior to extraction (no external OSF DOI)</td><td>Disclosed deviation</td></tr>
<tr><td>Baseline split threshold</td><td>Prespecified <em>zT</em><sub>ctrl</sub> &lt; 1.00 vs &ge; 1.00</td><td>Reported both prespecified &lt;1.00 (<em>P</em> = 0.171) and exploratory &lt;0.90 (<em>P</em> = 0.078)</td><td>Prespecified + exploratory</td></tr>
<tr><td>Outlier-trimmed Oldham</td><td>Full-cohort Oldham test</td><td>Added 6-subset outlier-trimmed Oldham &amp; Pitman&ndash;Morgan battery after blind review</td><td>Post-hoc sensitivity</td></tr>
<tr><td>Lorenz stress model</td><td>Uniform <em>L</em> &isin; [1.1, 2.0] + <em>L</em><sub>0</sub> = 2.44</td><td>Primary upgraded to degeneracy-aware <em>f</em>&middot;<em>L</em><sub>SPB</sub>(&eta;<sub><em>i</em></sub>) + WF propagation; uniform &amp; <em>L</em><sub>0</sub>=2.44 retained</td><td>Methodological upgrade</td></tr>
<tr><td>Publication-bias modeling</td><td>Funnel/Egger &amp; selection test</td><td>Classical Egger unassessable (49/53 omit SD); added 100k Optimal-Dose MC + caliper sweep</td><td>Methodological upgrade</td></tr>
<tr><td>Multivariable <em>C</em><sub>p</sub> &amp; FDR</td><td>Unadjusted subgroup comparisons</td><td>Added HC3 multivariable OLS (<em>n</em> = 51) + Benjamini&ndash;Hochberg FDR across 11 exploratory tests</td><td>Post-hoc robustness</td></tr>
</tbody>
</table>

<div class="table-title">Supplementary Table S6 | Complete 53-paper mechanism family assignment and protocol-restored evidence grades</div>
<table class="compact-table">
<thead><tr><th>Ref.</th><th>Study</th><th>Mechanism family</th><th>Tier</th><th>Peak <em>zT</em><sub>max</sub></th><th>Lorenz class</th><th>Grade</th></tr></thead>
<tbody><tr><td>[56]</td><td>Rigui Deng (2018)</td><td>dislocation array defect</td><td>Tier 1</td><td>1.06&rarr;1.40 (+32.1%)</td><td>Atten. &lt;15%</td><td><strong>A</strong></td></tr>
<tr><td>[57]</td><td>Rigui Deng (2018)</td><td>dislocation array defect</td><td>Tier 1</td><td>1.08&rarr;1.24 (+14.8%)</td><td>No red. at SPB</td><td><strong>A</strong></td></tr>
<tr><td>[61]</td><td>Sang Il Kim (2015)</td><td>dislocation array defect</td><td>Tier 3</td><td>1.28&rarr;1.86 (+45.3%)</td><td>Robust &ge;15%</td><td><strong>A</strong></td></tr>
<tr><td>[31]</td><td>Kangpeng Jin (2024)</td><td>dislocation array defect</td><td>Tier 1</td><td>1.00&rarr;1.50 (+50.0%)</td><td>Robust &ge;15%</td><td><strong>A</strong></td></tr>
<tr><td>[33]</td><td>Xian Yi Tan (2024)</td><td>dislocation array defect</td><td>Tier 1</td><td>1.04&rarr;1.35 (+29.8%)</td><td>Atten. &lt;15%</td><td><strong>A</strong></td></tr>
<tr><td>[35]</td><td>Wei Zhao (2024)</td><td>dislocation array defect</td><td>Tier 1</td><td>1.01&rarr;1.46 (+44.6%)</td><td>Robust &ge;15%</td><td><strong>A</strong></td></tr>
<tr><td>[52]</td><td>Cuncheng Li (2020)</td><td>nanocomposite heterointerfaces</td><td>Tier 1</td><td>1.14&rarr;1.50 (+31.6%)</td><td>Robust &ge;15%</td><td><strong>A</strong></td></tr>
<tr><td>[58]</td><td>Amir Pakdel (2018)</td><td>nanocomposite heterointerfaces</td><td>Tier 3</td><td>1.22&rarr;1.51 (+23.8%)</td><td>No red. at SPB</td><td><strong>A</strong></td></tr>
<tr><td>[63]</td><td>Kyu-Hyoung Lee (2012)</td><td>nanocomposite heterointerfaces</td><td>Tier 1</td><td>0.98&rarr;1.35 (+37.8%)</td><td>Robust &ge;15%</td><td><strong>A</strong></td></tr>
<tr><td>[16]</td><td>Jungmin Park (2026)</td><td>nanocomposite heterointerfaces</td><td>Tier 1</td><td>0.89&rarr;1.28 (+43.8%)</td><td>Robust &ge;15%</td><td><strong>A</strong></td></tr>
<tr><td>[17]</td><td>Tianyi Ma (2026)</td><td>nanocomposite heterointerfaces</td><td>Tier 3</td><td>1.20&rarr;1.56 (+30.0%)</td><td>Robust &ge;15%</td><td><strong>A</strong></td></tr>
<tr><td>[25]</td><td>Anil Kumar (2025)</td><td>nanocomposite heterointerfaces</td><td>Tier 1</td><td>1.09&rarr;1.33 (+22.0%)</td><td>Atten. &lt;15%</td><td><strong>A</strong></td></tr>
<tr><td>[27]</td><td>Jiushun Zhu (2025)</td><td>nanocomposite heterointerfaces</td><td>Tier 2</td><td>1.22&rarr;0.70 (-42.6%)</td><td>No red. at SPB</td><td><strong>A</strong></td></tr>
<tr><td>[36]</td><td>Shuankui Li (2024)</td><td>nanocomposite heterointerfaces</td><td>Tier 2</td><td>0.98&rarr;1.22 (+24.5%)</td><td>Robust &ge;15%</td><td><strong>A</strong></td></tr>
<tr><td>[37]</td><td>Raphael Fortulan (2024)</td><td>nanocomposite heterointerfaces</td><td>Tier 1</td><td>0.36&rarr;1.39 (+286.1%)</td><td>Robust &ge;15%</td><td><strong>A</strong></td></tr>
<tr><td>[39]</td><td>Bo Zhu (2023)</td><td>nanocomposite heterointerfaces</td><td>Tier 3</td><td>0.83&rarr;1.05 (+26.5%)</td><td>Robust &ge;15%</td><td><strong>A</strong></td></tr>
<tr><td>[45]</td><td>Yiming Cheng (2022)</td><td>nanocomposite heterointerfaces</td><td>Tier 3</td><td>1.06&rarr;1.31 (+23.6%)</td><td>Robust &ge;15%</td><td><strong>A</strong></td></tr>
<tr><td>[49]</td><td>Hyun-Sik Kim (2021)</td><td>nanocomposite heterointerfaces</td><td>Tier 1</td><td>0.81&rarr;1.00 (+23.5%)</td><td>Base &lt;15% (stable)</td><td><strong>A</strong></td></tr>
<tr><td>[51]</td><td>Dong Ho Kim (2021)</td><td>nanocomposite heterointerfaces</td><td>Tier 1</td><td>0.70&rarr;0.74 (+5.7%)</td><td>Base &lt;15% (stable)</td><td><strong>A</strong></td></tr>
<tr><td>[53]</td><td>Zichen Wei (2020)</td><td>antisite Te stoichiometry</td><td>Tier 1</td><td>0.95&rarr;1.15 (+21.1%)</td><td>Not tested</td><td><strong>B</strong></td></tr>
<tr><td>[54]</td><td>Amin Nozariasbmarz (2020)</td><td>antisite Te stoichiometry</td><td>Tier 3</td><td>1.07&rarr;1.24 (+15.9%)</td><td>No red. at SPB</td><td><strong>B</strong></td></tr>
<tr><td>[18]</td><td>Cihat Boyraz (2026)</td><td>antisite Te stoichiometry</td><td>Tier 3</td><td>0.99&rarr;1.12 (+13.1%)</td><td>No red. at SPB</td><td><strong>B</strong></td></tr>
<tr><td>[23]</td><td>Weiqiang Cao (2025)</td><td>antisite Te stoichiometry</td><td>Tier 1</td><td>0.94&rarr;1.11 (+18.1%)</td><td>No red. at SPB</td><td><strong>B</strong></td></tr>
<tr><td>[24]</td><td>Ranu Bhatt (2025)</td><td>antisite Te stoichiometry</td><td>Tier 4</td><td>1.50&rarr;2.20 (+46.7%)</td><td>Unphysical (&kappa;<sub>L</sub>&le;0)</td><td><strong>B</strong></td></tr>
<tr><td>[26]</td><td>Yu-Kun Xie (2025)</td><td>antisite Te stoichiometry</td><td>Tier 3</td><td>0.53&rarr;1.28 (+141.5%)</td><td>Robust &ge;15%</td><td><strong>B</strong></td></tr>
<tr><td>[29]</td><td>Wenlong Zhong (2025)</td><td>antisite Te stoichiometry</td><td>Tier 3</td><td>1.17&rarr;1.31 (+12.0%)</td><td>Robust &ge;15%</td><td><strong>B</strong></td></tr>
<tr><td>[32]</td><td>A. N. M. Tanvir (2024)</td><td>antisite Te stoichiometry</td><td>Tier 2</td><td>0.56&rarr;1.33 (+137.5%)</td><td>No red. at SPB</td><td><strong>B</strong></td></tr>
<tr><td>[44]</td><td>Duo Liu (2022)</td><td>antisite Te stoichiometry</td><td>Tier 1</td><td>1.20&rarr;1.40 (+16.7%)</td><td>Atten. &lt;15%</td><td><strong>B</strong></td></tr>
<tr><td>[59]</td><td>Weon Ho Shin (2018)</td><td>band convergence alignment</td><td>Tier 1</td><td>1.06&rarr;1.52 (+43.4%)</td><td>Robust &ge;15%</td><td><strong>B</strong></td></tr>
<tr><td>[21]</td><td>Adil Mansoor (2025)</td><td>band convergence alignment</td><td>Tier 3</td><td>1.06&rarr;1.54 (+45.3%)</td><td>Robust &ge;15%</td><td><strong>B</strong></td></tr>
<tr><td>[43]</td><td>Fengxian Bai (2022)</td><td>band convergence alignment</td><td>Tier 3</td><td>1.03&rarr;1.60 (+55.3%)</td><td>Not tested</td><td><strong>B</strong></td></tr>
<tr><td>[34]</td><td>Xiang Qu (2024)</td><td>bipolar suppression</td><td>Tier 1</td><td>1.22&rarr;1.35 (+10.7%)</td><td>Atten. &lt;15%</td><td><strong>B</strong></td></tr>
<tr><td>[38]</td><td>Shifang Ma (2024)</td><td>bipolar suppression</td><td>Tier 3</td><td>1.08&rarr;1.14 (+5.6%)</td><td>Base &lt;15% (flip)</td><td><strong>B</strong></td></tr>
<tr><td>[41]</td><td>Chul-hee Lee (2022)</td><td>bipolar suppression</td><td>Tier 1</td><td>1.02&rarr;1.31 (+28.4%)</td><td>Atten. &lt;15%</td><td><strong>B</strong></td></tr>
<tr><td>[42]</td><td>Yifeng Tong (2022)</td><td>bipolar suppression</td><td>Tier 1</td><td>1.00&rarr;1.30 (+30.0%)</td><td>Atten. &lt;15%</td><td><strong>B</strong></td></tr>
<tr><td>[47]</td><td>Fanfan Shi (2021)</td><td>bipolar suppression</td><td>Tier 1</td><td>0.88&rarr;1.10 (+25.0%)</td><td>Base &lt;15% (flip)</td><td><strong>B</strong></td></tr>
<tr><td>[66]</td><td>Junjie Shen (2010)</td><td>nanotwin grain refinement</td><td>Tier 2</td><td>0.90&rarr;1.32 (+46.7%)</td><td>Base &lt;15% (stable)</td><td><strong>B</strong></td></tr>
<tr><td>[67]</td><td>Bed Poudel (2008)</td><td>nanotwin grain refinement</td><td>Tier 2</td><td>1.04&rarr;1.42 (+36.5%)</td><td>Robust &ge;15%</td><td><strong>B</strong></td></tr>
<tr><td>[68]</td><td>Yi Ma (2008)</td><td>nanotwin grain refinement</td><td>Tier 2</td><td>1.04&rarr;1.28 (+23.1%)</td><td>Robust &ge;15%</td><td><strong>B</strong></td></tr>
<tr><td>[62]</td><td>Phi-Khanh Nguyen (2012)</td><td>nanotwin grain refinement</td><td>Tier 2</td><td>1.00&rarr;1.36 (+36.0%)</td><td>Robust &ge;15%</td><td><strong>B</strong></td></tr>
<tr><td>[64]</td><td>Mohsen K. Keshavarz (2012)</td><td>nanotwin grain refinement</td><td>Tier 1</td><td>1.04&rarr;0.86 (-17.3%)</td><td>Not tested</td><td><strong>B</strong></td></tr>
<tr><td>[65]</td><td>J. J. Shen (2011)</td><td>nanotwin grain refinement</td><td>Tier 3</td><td>0.70&rarr;1.07 (+52.9%)</td><td>Robust &ge;15%</td><td><strong>B</strong></td></tr>
<tr><td>[22]</td><td>Christophe Candolfi (2025)</td><td>nanotwin grain refinement</td><td>Tier 2</td><td>0.83&rarr;0.71 (-14.5%)</td><td>Base &lt;15% (stable)</td><td><strong>B</strong></td></tr>
<tr><td>[40]</td><td>Haixu Qin (2022)</td><td>nanotwin grain refinement</td><td>Tier 1</td><td>1.34&rarr;1.01 (-24.6%)</td><td>No red. at SPB</td><td><strong>B</strong></td></tr>
<tr><td>[46]</td><td>Peyala Dharmaiah (2022)</td><td>nanotwin grain refinement</td><td>Tier 2</td><td>1.13&rarr;1.16 (+2.7%)</td><td>No red. at SPB</td><td><strong>B</strong></td></tr>
<tr><td>[50]</td><td>Pathan Sharief (2021)</td><td>nanotwin grain refinement</td><td>Tier 3</td><td>0.90&rarr;0.95 (+5.6%)</td><td>Base &lt;15% (stable)</td><td><strong>B</strong></td></tr>
<tr><td>[55]</td><td>Junhao Qiu (2019)</td><td>process texture engineering</td><td>Tier 2</td><td>1.02&rarr;1.10 (+7.8%)</td><td>Not tested</td><td><strong>C</strong></td></tr>
<tr><td>[60]</td><td>Gang Zheng (2017)</td><td>process texture engineering</td><td>Tier 2</td><td>0.98&rarr;1.15 (+17.3%)</td><td>Atten. &lt;15%</td><td><strong>C</strong></td></tr>
<tr><td>[19]</td><td>Mateusz Pindel (2026)</td><td>process texture engineering</td><td>Tier 4</td><td>1.10&rarr;0.50 (-54.5%)</td><td>No red. at SPB</td><td><strong>C</strong></td></tr>
<tr><td>[20]</td><td>Min Zhou (2025)</td><td>process texture engineering</td><td>Tier 2</td><td>0.90&rarr;1.91 (+112.2%)</td><td>Robust &ge;15%</td><td><strong>C</strong></td></tr>
<tr><td>[28]</td><td>Man Linghu (2025)</td><td>process texture engineering</td><td>Tier 3</td><td>0.89&rarr;0.96 (+7.9%)</td><td>Not tested</td><td><strong>C</strong></td></tr>
<tr><td>[30]</td><td>Yihan Qin (2025)</td><td>process texture engineering</td><td>Tier 2</td><td>0.89&rarr;1.30 (+46.1%)</td><td>Robust &ge;15%</td><td><strong>C</strong></td></tr>
<tr><td>[48]</td><td>Olu Emmanuel Femi (2021)</td><td>process texture engineering</td><td>Tier 3</td><td>0.17&rarr;0.73 (+329.4%)</td><td>Robust &ge;15%</td><td><strong>C</strong></td></tr></tbody>
</table>

<div class="table-title">Supplementary Table S7 | Complete PRISMA (300 &rarr; 124 &rarr; 71 &rarr; 57 &rarr; 53) and publisher accessibility audit</div>
<table class="compact-table">
<thead><tr><th>Publisher group</th><th>Bibliographic (<em>n</em>=300)</th><th>Retrieved PDFs (<em>n</em>=124)</th><th>Screened (<em>n</em>=71)</th><th>In-scope (<em>n</em>=57)</th><th>Paired (<em>n</em>=53)</th></tr></thead>
<tbody><tr><td><strong>Elsevier</strong></td><td>80 (26.7%)</td><td>6 (7.5%)</td><td>1</td><td>1 (1.8%)</td><td>1 (1.9%)</td></tr>
<tr><td><strong>Wiley</strong></td><td>44 (14.7%)</td><td>7 (15.9%)</td><td>3</td><td>3 (5.3%)</td><td>3 (5.7%)</td></tr>
<tr><td><strong>ACS</strong></td><td>31 (10.3%)</td><td>31 (100.0%)</td><td>20</td><td>16 (28.1%)</td><td>16 (30.2%)</td></tr>
<tr><td><strong>RSC</strong></td><td>31 (10.3%)</td><td>13 (41.9%)</td><td>11</td><td>10 (17.5%)</td><td>9 (17.0%)</td></tr>
<tr><td><strong>Springer</strong></td><td>21 (7.0%)</td><td>15 (71.4%)</td><td>10</td><td>9 (15.8%)</td><td>7 (13.2%)</td></tr>
<tr><td><strong>AIP / APS</strong></td><td>24 (8.0%)</td><td>5 (20.8%)</td><td>3</td><td>1 (1.8%)</td><td>1 (1.9%)</td></tr>
<tr><td><strong>MDPI</strong></td><td>11 (3.7%)</td><td>11 (100.0%)</td><td>5</td><td>5 (8.8%)</td><td>4 (7.5%)</td></tr>
<tr><td><strong>Nature Portfolio</strong></td><td>10 (3.3%)</td><td>10 (100.0%)</td><td>4</td><td>2 (3.5%)</td><td>2 (3.8%)</td></tr>
<tr><td><strong>IOP</strong></td><td>5 (1.7%)</td><td>4 (80.0%)</td><td>2</td><td>1 (1.8%)</td><td>1 (1.9%)</td></tr>
<tr><td><strong>AAAS (Science)</strong></td><td>4 (1.3%)</td><td>4 (100.0%)</td><td>4</td><td>3 (5.3%)</td><td>3 (5.7%)</td></tr>
<tr><td><strong>Other</strong></td><td>39 (13.0%)</td><td>18 (46.2%)</td><td>8</td><td>6 (10.5%)</td><td>6 (11.3%)</td></tr></tbody>
</table>

<div class="table-title">Supplementary Table S8a | DerSimonian&ndash;Laird (&sigma;<sub>single</sub>, &rho;<sub>within</sub>) variance-sensitivity grid</div>
<table class="compact-table">
<thead><tr><th>Subset</th><th>&sigma;<sub>single</sub></th><th>&rho;<sub>within</sub></th><th>Paired SD</th><th>RE Mean [HKSJ 95% CI]</th><th>&tau;<sup>2</sup></th><th><em>I</em><sup>2</sup></th><th>&gt;1 SD paired</th></tr></thead>
<tbody><tr><td>All_Primary_53</td><td>8%</td><td>0.0</td><td>11.3%</td><td>+28.9% [+16.8%, +42.3%]</td><td>0.1149</td><td>90.0%</td><td>77.4%</td></tr>
<tr><td>All_Primary_53</td><td>8%</td><td>0.5</td><td>8.0%</td><td>+28.9% [+16.8%, +42.3%]</td><td>0.1213</td><td>95.0%</td><td>79.2%</td></tr>
<tr><td>All_Primary_53</td><td>8%</td><td>0.8</td><td>5.1%</td><td>+28.9% [+16.8%, +42.3%]</td><td>0.1251</td><td>98.0%</td><td>88.7%</td></tr>
<tr><td>All_Primary_53</td><td>11%</td><td>0.0</td><td>15.6%</td><td>+28.9% [+16.8%, +42.3%]</td><td>0.1035</td><td>81.0%</td><td>71.7%</td></tr>
<tr><td>All_Primary_53</td><td>11%</td><td>0.5</td><td>11.0%</td><td>+28.9% [+16.8%, +42.3%]</td><td>0.1156</td><td>90.5%</td><td>77.4%</td></tr>
<tr><td>All_Primary_53</td><td>11%</td><td>0.8</td><td>7.0%</td><td>+28.9% [+16.8%, +42.3%]</td><td>0.1228</td><td>96.2%</td><td>83.0%</td></tr>
<tr><td>All_Primary_53</td><td>15%</td><td>0.0</td><td>21.2%</td><td>+28.9% [+16.8%, +42.3%]</td><td>0.0827</td><td>64.7%</td><td>62.3%</td></tr>
<tr><td>All_Primary_53</td><td>15%</td><td>0.5</td><td>15.0%</td><td>+28.9% [+16.8%, +42.3%]</td><td>0.1052</td><td>82.4%</td><td>71.7%</td></tr>
<tr><td>All_Primary_53</td><td>15%</td><td>0.8</td><td>9.5%</td><td>+28.9% [+16.8%, +42.3%]</td><td>0.1187</td><td>92.9%</td><td>79.2%</td></tr>
<tr><td>All_Primary_53</td><td>20%</td><td>0.0</td><td>28.3%</td><td>+28.9% [+16.8%, +42.3%]</td><td>0.0477</td><td>37.3%</td><td>47.2%</td></tr>
<tr><td>All_Primary_53</td><td>20%</td><td>0.5</td><td>20.0%</td><td>+28.9% [+16.8%, +42.3%]</td><td>0.0877</td><td>68.7%</td><td>64.2%</td></tr>
<tr><td>All_Primary_53</td><td>20%</td><td>0.8</td><td>12.6%</td><td>+28.9% [+16.8%, +42.3%]</td><td>0.1117</td><td>87.5%</td><td>75.5%</td></tr>
<tr><td>Tier1_22</td><td>8%</td><td>0.0</td><td>11.3%</td><td>+28.2% [+12.3%, +46.2%]</td><td>0.0756</td><td>85.5%</td><td>81.8%</td></tr>
<tr><td>Tier1_22</td><td>8%</td><td>0.5</td><td>8.0%</td><td>+28.2% [+12.3%, +46.2%]</td><td>0.0820</td><td>92.8%</td><td>86.4%</td></tr>
<tr><td>Tier1_22</td><td>8%</td><td>0.8</td><td>5.1%</td><td>+28.2% [+12.3%, +46.2%]</td><td>0.0858</td><td>97.1%</td><td>90.9%</td></tr>
<tr><td>Tier1_22</td><td>11%</td><td>0.0</td><td>15.6%</td><td>+28.2% [+12.3%, +46.2%]</td><td>0.0642</td><td>72.6%</td><td>77.3%</td></tr>
<tr><td>Tier1_22</td><td>11%</td><td>0.5</td><td>11.0%</td><td>+28.2% [+12.3%, +46.2%]</td><td>0.0763</td><td>86.3%</td><td>81.8%</td></tr>
<tr><td>Tier1_22</td><td>11%</td><td>0.8</td><td>7.0%</td><td>+28.2% [+12.3%, +46.2%]</td><td>0.0836</td><td>94.5%</td><td>86.4%</td></tr>
<tr><td>Tier1_22</td><td>15%</td><td>0.0</td><td>21.2%</td><td>+28.2% [+12.3%, +46.2%]</td><td>0.0434</td><td>49.1%</td><td>63.6%</td></tr>
<tr><td>Tier1_22</td><td>15%</td><td>0.5</td><td>15.0%</td><td>+28.2% [+12.3%, +46.2%]</td><td>0.0659</td><td>74.5%</td><td>77.3%</td></tr>
<tr><td>Tier1_22</td><td>15%</td><td>0.8</td><td>9.5%</td><td>+28.2% [+12.3%, +46.2%]</td><td>0.0794</td><td>89.8%</td><td>86.4%</td></tr>
<tr><td>Tier1_22</td><td>20%</td><td>0.0</td><td>28.3%</td><td>+28.2% [+12.3%, +46.2%]</td><td>0.0084</td><td>9.5%</td><td>50.0%</td></tr>
<tr><td>Tier1_22</td><td>20%</td><td>0.5</td><td>20.0%</td><td>+28.2% [+12.3%, +46.2%]</td><td>0.0484</td><td>54.7%</td><td>68.2%</td></tr>
<tr><td>Tier1_22</td><td>20%</td><td>0.8</td><td>12.6%</td><td>+28.2% [+12.3%, +46.2%]</td><td>0.0724</td><td>81.9%</td><td>81.8%</td></tr></tbody>
</table>

<div class="table-title">Supplementary Table S8b | Six-subset outlier-trimmed Oldham &amp; Pitman&ndash;Morgan baseline sensitivity battery</div>
<table class="compact-table">
<thead><tr><th>Subset</th><th><em>n</em></th><th>Pearson <em>r</em> (<em>P</em>)</th><th>Oldham <em>r</em> (<em>P</em>)</th><th>Oldham &rho; (<em>P</em>)</th><th>Pitman&ndash;Morgan VR (<em>t</em>, <em>P</em>)</th></tr></thead>
<tbody><tr><td>Full non-Tier 4 (n=51)</td><td>51</td><td>-0.737 (7.24e-10)</td><td>-0.405 (0.003)</td><td>+0.140 (0.328)</td><td>2.25 (<em>t</em>=+3.10, <em>P</em>=0.003)</td></tr>
<tr><td>Excl. Femi 2021 (n=50)</td><td>50</td><td>-0.640 (5.51e-07)</td><td>-0.087 (0.548)</td><td>+0.209 (0.144)</td><td>1.19 (<em>t</em>=+0.60, <em>P</em>=0.548)</td></tr>
<tr><td>Excl. Femi 2021 &amp; Fortulan 2024 (n=49)</td><td>49</td><td>-0.512 (1.71e-04)</td><td>+0.152 (0.296)</td><td>+0.285 (0.047)</td><td>0.74 (<em>t</em>=-1.06, <em>P</em>=0.296)</td></tr>
<tr><td>zT_ctrl &gt;= 0.60</td><td>47</td><td>-0.285 (5.26e-02)</td><td>+0.447 (0.002)</td><td>+0.437 (0.002)</td><td>0.41 (<em>t</em>=-3.35, <em>P</em>=0.002)</td></tr>
<tr><td>zT_ctrl &gt;= 0.90</td><td>38</td><td>-0.444 (5.21e-03)</td><td>+0.593 (0.000)</td><td>+0.551 (0.000)</td><td>0.26 (<em>t</em>=-4.42, <em>P</em>=0.000)</td></tr>
<tr><td>Co-directional Tier 1+2 (n=35)</td><td>35</td><td>-0.704 (2.40e-06)</td><td>-0.069 (0.695)</td><td>+0.234 (0.177)</td><td>1.15 (<em>t</em>=+0.40, <em>P</em>=0.695)</td></tr></tbody>
</table>

<div class="table-title">Supplementary Table S8c | Benjamini&ndash;Hochberg FDR multiplicity adjustment across all 11 exploratory tests</div>
<table class="compact-table">
<thead><tr><th>Exploratory hypothesis test</th><th>Two-sided raw <em>P</em></th><th>BH-FDR adjusted <em>q</em></th></tr></thead>
<tbody><tr><td>Kruskal-Wallis: Rigor Tiers 1-3</td><td>0.8917</td><td>0.9809</td></tr>
<tr><td>Mann-Whitney: Tier 1 vs Tier 3</td><td>0.7007</td><td>0.9634</td></tr>
<tr><td>Kruskal-Wallis: Cp method (DSC/DP/unspec)</td><td>0.0065</td><td>0.0720</td></tr>
<tr><td>Kruskal-Wallis: Extraction method</td><td>0.6308</td><td>0.9634</td></tr>
<tr><td>Kruskal-Wallis: Publication era</td><td>0.5038</td><td>0.9634</td></tr>
<tr><td>Spearman: Retro Audit Score vs lnR</td><td>0.6006</td><td>0.9634</td></tr>
<tr><td>Spearman: Year vs Retro Audit Score</td><td>0.2115</td><td>0.7755</td></tr>
<tr><td>Spearman: Year vs Control zT_max</td><td>0.9905</td><td>0.9905</td></tr>
<tr><td>Spearman: Year vs Modified zT_max</td><td>0.8128</td><td>0.9809</td></tr>
<tr><td>Spearman: Year vs lnR_zT_max</td><td>0.6773</td><td>0.9634</td></tr>
<tr><td>Spearman: Year vs Co-directionality</td><td>0.1103</td><td>0.6064</td></tr></tbody>
</table>
