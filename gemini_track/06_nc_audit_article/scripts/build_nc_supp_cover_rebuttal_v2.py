#!/usr/bin/env python3
"""
Build Round-2 Submission Companion Package (v2.0):
  1. NC_Audit_Supplementary_Information.md + .pdf (Tables S1-S8, Figs S1-S3, zero internal tags)
  2. Cover_Letter_Nature_Communications.md + .pdf (crisp 3-sentence editorial triage core)
  3. Response_to_Round2_Reviewers.md + .pdf (point-by-point response to all R1, R2, R3 Major & Minor items)
"""

from __future__ import annotations

import html
import json
import math
from pathlib import Path
from typing import Any

import pandas as pd

from render_nc_pdf import render_md_to_nc_pdf
from build_nc_english_article import build_reference_registry

ROOT = Path("/Users/juleyau/code/综述/gemini_track/06_nc_audit_article")
DATA = ROOT / "data"
FIGS = ROOT / "figures_v2_print"


def esc(v: Any) -> str:
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return "&mdash;"
    return html.escape(str(v))


def build_supplementary_information(st: dict, ref_map: dict[str, int]) -> None:
    s71 = pd.read_csv(DATA / "papers_screened_71.csv")
    pairs = pd.read_csv(DATA / "paired_meta_dataset_verified.csv")
    mrc = pd.read_csv(DATA / "mrc_retrospective_8pt_matrix.csv").set_index("pair_id")
    lsum = pd.read_csv(DATA / "lorenz_stress_summary.csv")
    dig = pd.read_csv(DATA / "digitized_curves_summary_10papers.csv")
    anc = pd.read_csv(DATA / "digitized_zTavg_anchors_all.csv")
    unm = pd.read_csv(DATA / "digitized_curves_unmatched_knots.csv")
    mech_mat = pd.read_csv(DATA / "mechanism_53_paper_matrix.csv")
    pub_df = pd.read_csv(DATA / "prisma_publisher_audit.csv")
    dl_grid = pd.read_csv(DATA / "dl_variance_sensitivity_grid.csv")
    mc_df = pd.read_csv(DATA / "optimal_dose_mc_benchmark.csv")
    rep = json.loads((DATA / "digitization_repeatability_metrics.json").read_text(encoding="utf-8"))

    def ref_cell(pid: int) -> str:
        k = f"P{int(pid):03d}"
        return f"[{ref_map[k]}]" if k in ref_map else "&mdash;"

    # Table S1: 14 Excluded from 71 Bulk/Composite Screen
    excl = s71[s71["is_in_scope_bulk_2008_2026"] == False].sort_values(["pub_year", "paper_id"], ascending=[False, True])
    s1_rows = []
    for _, r in excl.iterrows():
        s1_rows.append(
            f"<tr><td>P{int(r['paper_id']):03d}</td><td>{esc(r['first_author'])} ({int(r['pub_year'])})</td>"
            f"<td><code>{esc(r['doi'])}</code></td><td>{esc(str(r['exclusion_reason']).replace('_', ' '))}</td></tr>"
        )
    s1_html = "\n".join(s1_rows)

    # Table S2: All 53 Primary Paired Studies + Per-Item 8-Column Retrospective Matrix + Ref
    prim = pairs[pairs["is_primary_pair"] == True].sort_values(["rigor_tier", "pub_year", "paper_id"], ascending=[True, False, True])
    tier_short = {
        "Tier1_Strict_CoDir_SingleFactor": "Tier 1",
        "Tier2_CoDir_CoVaried": "Tier 2",
        "Tier3_Direction_Unreported": "Tier 3",
        "Tier4_CrossDir_or_PhysicsFail": "Tier 4",
    }
    dir_short = {"perp_press": "&perp;", "par_press": "&parallel;", "par_growth": "&parallel;g", "perp_growth": "&perp;g", "unspecified": "Unsp."}
    cp_short = {"DSC_measured": "DSC", "Dulong_Petit": "DP", "unspecified": "Unsp.", "direct_steady_state_PPMS": "PPMS", "literature_or_constant": "Const."}
    s2_rows = []
    for _, r in prim.iterrows():
        pid = int(r["paper_id"])
        pair_id = r["pair_id"]
        mr = mrc.loc[pair_id]
        bits = "".join(
            str(int(mr[col])) for col in (
                "mrc_control", "mrc_dir_disclosed", "mrc_codir", "mrc_single_factor",
                "mrc_measured_cp_or_ss", "mrc_lorenz_disclosed", "mrc_physics_checked", "mrc_stab_or_repro"
            )
        )
        pct = (math.exp(r["lnR_zT_max"]) - 1.0) * 100.0 if pd.notna(r["lnR_zT_max"]) else 0.0
        ed = dir_short.get(str(r["elec_direction"]), str(r["elec_direction"]))
        td = dir_short.get(str(r["therm_direction"]), str(r["therm_direction"]))
        ax_str = ed if ed == td else f"{ed}/{td}"
        flag = ""
        if pid == 222:
            flag = "<sup>arXiv</sup>"
        elif pid == 8:
            flag = "<sup>MS</sup>"
        elif pid == 202:
            flag = "<sup>9%</sup>"
        s2_rows.append(
            f"<tr><td>{ref_cell(pid)}</td><td>{esc(str(r['first_author']).split()[-1])} ({int(r['pub_year'])}){flag}</td>"
            f"<td>{tier_short.get(r['rigor_tier'], r['rigor_tier'])}</td><td>{ax_str}</td>"
            f"<td>{cp_short.get(r['cp_method'], r['cp_method'])}</td>"
            f"<td>{r['zT_max_ctrl']:.2f}&rarr;{r['zT_max_mod']:.2f} ({pct:+.1f}%)</td>"
            f"<td><code>{bits}</code> ({int(mr['retro_audit_score_8'])}/8)</td></tr>"
        )
    s2_html = "\n".join(s2_rows)

    # Table S3: 48 Primary Pairs Degeneracy-Aware Lorenz Stress Test + Exact T (K) + L0=2.44 + WF Amp
    pl = lsum[lsum["is_primary_pair"] == True].sort_values(["degen_class", "lnR_kL_spb"], ascending=[True, True])
    cls_short = {
        "Substantive_Robust_gt15pct_All_Inelastic": "Robust &ge;15%",
        "Substantive_Attenuated_lt15pct_at_Candolfi_f": "Atten. &lt;15%",
        "Baseline_Modest_lt15pct_Stable": "Base &lt;15% (stable)",
        "Baseline_Modest_lt15pct_SignFlip": "Base &lt;15% (flip)",
        "No_Reduction_at_SPB": "No red. at SPB",
        "Unphysical_Negative_kL_at_SPB": "Unphysical (&kappa;<sub>L</sub>&le;0)",
    }
    s3_rows = []
    for _, r in pl.iterrows():
        pid = int(r["paper_id"])
        s3_rows.append(
            f"<tr><td>{ref_cell(pid)}</td><td>{esc(str(r['first_author']).split()[-1])} ({int(r['pub_year'])})</td>"
            f"<td>{r['T_RT_K']:.0f}</td>"
            f"<td>{r['L_spb_ctrl_1e8']:.2f}/{r['L_spb_mod_1e8']:.2f}</td>"
            f"<td>{r['kL_ctrl_spb']:.3f}&rarr;{r['kL_mod_spb']:.3f}</td>"
            f"<td>{r['kL_ctrl_candolfi_f']:.3f}&rarr;{r['kL_mod_candolfi_f']:.3f}</td>"
            f"<td>{r['kL_mod_244']:.3f}</td>"
            f"<td>{esc(r['wf_amp_mod_ktot_over_kL'])}&times; ({esc(r['wf_rel_sd_kL_mod_withL_pct'])}%)</td>"
            f"<td>{cls_short.get(r['degen_class'], esc(r['degen_class']))}</td></tr>"
        )
    s3_html = "\n".join(s3_rows)

    # Table S4a & S4b: 10-Paper Harmonized Curve Summary + All 12 Published zT_avg Anchors + 10 Unmatched Knots
    s4a_rows = []
    for _, r in dig.iterrows():
        pid = int(r["paper_id"])
        s4a_rows.append(
            f"<tr><td>{ref_cell(pid)}</td><td>{esc(r['study'])}</td>"
            f"<td>{r['zT_max_ctrl_dig']:.2f}&rarr;{r['zT_max_mod_dig']:.2f} ({r['pct_zT_max_dig']:+.1f}%)</td>"
            f"<td>{r['zT_avg_300_473_ctrl']:.3f}&rarr;{r['zT_avg_300_473_mod']:.3f} ({r['pct_zT_avg_300_473']:+.1f}%)</td>"
            f"<td>{r['delta_T_peak_K']:+.0f} K</td></tr>"
        )
    s4a_html = "\n".join(s4a_rows)

    s4b_rows = []
    for _, r in anc.iterrows():
        s4b_rows.append(
            f"<tr><td>{ref_cell(int(r['paper_id']))}</td><td>{esc(r['study'])}</td><td>{esc(r['curve_label'])}</td>"
            f"<td>{esc(r['window_K'])}</td><td>{r['zT_avg_published']:.2f}</td><td>{r['zT_avg_digitized']:.3f}</td>"
            f"<td>{r['ape_pct']:.2f}%</td><td>{esc(r['concordant_note'])}</td></tr>"
        )
    s4b_html = "\n".join(s4b_rows)

    unm_list = ", ".join(f"{r['study']} ({r['role']}, {r['T_K']:.0f} K)" for _, r in unm.iterrows())

    # Table S6: Complete 53-Paper Mechanism Assignment Matrix
    s6_rows = []
    for _, r in mech_mat.sort_values(["family_grade", "mechanism_family", "pair_id"]).iterrows():
        s6_rows.append(
            f"<tr><td>{ref_cell(int(r['paper_id']))}</td><td>{esc(r['study'])}</td>"
            f"<td>{esc(str(r['mechanism_family']).replace('_', ' '))}</td>"
            f"<td>{tier_short.get(r['rigor_tier'], esc(r['rigor_tier']))}</td>"
            f"<td>{r['zT_max_ctrl']:.2f}&rarr;{r['zT_max_mod']:.2f} ({r['pct_gain_zT_max']:+.1f}%)</td>"
            f"<td>{cls_short.get(str(r['lorenz_degen_class']), 'Not tested')}</td>"
            f"<td><strong>{esc(str(r['family_grade'])[0])}</strong></td></tr>"
        )
    s6_html = "\n".join(s6_rows)

    # Table S7: PRISMA & Publisher Accessibility Audit
    s7_rows = []
    for _, r in pub_df.iterrows():
        s7_rows.append(
            f"<tr><td><strong>{esc(r['publisher_group'])}</strong></td>"
            f"<td>{int(r['bib_300'])} ({r['bib_300_pct']:.1f}%)</td>"
            f"<td>{int(r['retrieved_124'])} ({r['retrieval_rate_pct']:.1f}%)</td>"
            f"<td>{int(r['screened_71'])}</td>"
            f"<td>{int(r['in_scope_57'])} ({r['in_scope_57_pct']:.1f}%)</td>"
            f"<td>{int(r['paired_53'])} ({r['paired_53_pct']:.1f}%)</td></tr>"
        )
    s7_html = "\n".join(s7_rows)

    # Table S8: DL Variance Grid + Outlier Oldham + Optimal-Dose MC + BH-FDR
    dl_sub = dl_grid[(dl_grid["subset"].isin(["All_Primary_53", "Tier1_22"])) & (dl_grid["sigma_single_pct"].isin([8, 11, 15, 20])) & (dl_grid["rho_within_lab"].isin([0.0, 0.5, 0.8]))]
    s8_dl_rows = "\n".join(
        f"<tr><td>{esc(r['subset'])}</td><td>{int(r['sigma_single_pct'])}%</td><td>{r['rho_within_lab']:.1f}</td>"
        f"<td>{r['implied_paired_sd_pct']:.1f}%</td><td>+{r['mu_re_pct']:.1f}% [{r['hksj_ci_lo_pct']:+.1f}%, {r['hksj_ci_hi_pct']:+.1f}%]</td>"
        f"<td>{r['tau2']:.4f}</td><td>{r['I2_pct']:.1f}%</td><td>{r['pct_exceed_paired_1sd']:.1f}%</td></tr>"
        for _, r in dl_sub.iterrows()
    )

    bat = st["weak_baseline_confounding_v2"]["sensitivity_battery"]
    s8_old_rows = "\n".join(
        f"<tr><td>{esc(v['subset'])}</td><td>{v['n']}</td><td>{v['pearson_r']:+.3f} ({v['pearson_p']:.2e})</td>"
        f"<td>{v['oldham_pearson_r']:+.3f} ({v['oldham_pearson_p']:.3f})</td>"
        f"<td>{v['oldham_spearman_rho']:+.3f} ({v['oldham_spearman_p']:.3f})</td>"
        f"<td>{v['pitman_morgan']['variance_ratio']:.2f} (<em>t</em>={v['pitman_morgan']['t_stat']:+.2f}, <em>P</em>={v['pitman_morgan']['p_val']:.3f})</td></tr>"
        for v in bat.values()
    )

    fdr_rows = "\n".join(
        f"<tr><td>{esc(r['test_name'])}</td><td>{r['raw_p']:.4f}</td><td>{r['bh_fdr_q']:.4f}</td></tr>"
        for r in st["cp_method_multivariable_and_fdr"]["bh_fdr_exploratory_family"]
    )

    md = f"""<div class="nc-masthead">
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
  <img src="file://{FIGS}/FigS1_LOO_Subgroups_v2.png" alt="Supplementary Figure 1"/>
  <div class="fig-caption"><strong>Supplementary Fig. 1 | Leave-one-out sensitivity and exploratory subgroup meta-analyses.</strong> <strong>a</strong>, Tier-1 leave-one-out pooled peak <em>zT</em> gains with HKSJ 95% CIs (<em>n</em> = 22, range +21.6% to +31.5%). <strong>b</strong>, Unadjusted subgroup means with 10,000-resample BCa 95% CIs across five covariates (CIs suppressed for <em>n</em> &le; 3); after Benjamini&ndash;Hochberg FDR adjustment across all 11 exploratory tests, zero contrasts remain significant at <em>q</em> &lt; 0.05 (Supplementary Table S8).</div>
</div>

<div class="fig-block">
  <img src="file://{FIGS}/FigS2_Forensic_Cases_v2.png" alt="Supplementary Figure 2"/>
  <div class="fig-caption"><strong>Supplementary Fig. 2 | Primary-PDF forensic case studies.</strong> <strong>a</strong>, Bhatt et al. (2025): substituting the authors' own Table 1 SPB Lorenz values (<em>L</em> = 1.723 and 1.634&times;10<sup>&minus;8</sup> W&middot;&Omega;&middot;K<sup>&minus;2</sup>) into reported &sigma; = 1,667 S cm<sup>&minus;1</sup> yields &kappa;<sub>e</sub> &gt; &kappa;<sub>tot</sub> = 0.80 W m<sup>&minus;1</sup> K<sup>&minus;1</sup> (negative &kappa;<sub>L</sub>), whereas Fig. 4b plots an implicit undisclosed <em>L</em> = 1.11&times;10<sup>&minus;8</sup>. <strong>b</strong>, Deng et al. (2018): cross-direction mixing in sample <em>x</em> = 25 F inflates peak <em>zT</em> from co-directional 1.24 (+14.8%) to verbatim 1.70 (+57.4% above control 1.08; +37.1% above co-directional; digitized Fig. 5D peak 1.72). <strong>c</strong>, Qin et al. (2022): dual-pass trapezoidal integration shows text <em>zT</em><sub>avg</sub> = 1.07 matches the &delta; = &minus;0.02 curve (1.084) rather than &delta; = &minus;0.03 (0.899, maximum 1.02; no published corrigendum identified at audit date).</div>
</div>

<div class="fig-block">
  <img src="file://{FIGS}/FigS3_Digitization_QA_v2.png" alt="Supplementary Figure 3"/>
  <div class="fig-caption"><strong>Supplementary Fig. 3 | Dual-pass curve digitization repeatability and 12-anchor external validation.</strong> <strong>a</strong>, Parity plot across 188 dual-pass matched knots (Pearson <em>r</em> = {rep['pearson_r_p1_vs_p2']:.4f}, median APE = {rep['inter_pass_median_ape_pct']:.2f}%). <strong>b</strong>, Bland&ndash;Altman agreement showing nonparametric 2.5th&ndash;97.5th percentiles [&minus;0.037, +0.058] (shaded) and post-outlier LoA [&minus;0.039, +0.034] across 183 non-occluded knots. <strong>c</strong>, External verification against all 12 published <em>zT</em><sub>avg</sub> anchors (11 concordant anchors MAPE = {rep['published_zTavg_anchor_mape_concordant_pct']:.2f}%; single outlier is Qin et al. 2022 &delta; = &minus;0.03 text swap).</div>
</div>

## Supplementary Tables

<div class="table-title">Supplementary Table S1 | Full-text eligibility exclusions from the 71 screened bulk/composite candidates (<em>n</em> = 14)</div>
<table class="compact-table">
<thead><tr><th>ID</th><th>Lead author (Year)</th><th>DOI</th><th>Primary exclusion reason</th></tr></thead>
<tbody>{s1_html}</tbody>
</table>

<div class="table-title">Supplementary Table S2 | Complete 53-paper paired audit registry with per-item 8-bit retrospective audit matrix</div>
<p style="font-size:7.1pt;color:#475569;margin-top:-3px;">Bit order (left to right): [1] within-paper control, [2] directions disclosed, [3] co-directional pair, [4] single-factor isolated, [5] measured <em>C</em><sub>p</sub> (DSC) or direct steady-state PPMS, [6] Lorenz model disclosed, [7] explicit physics cross-check pass, [8] stability/cycling or reproducibility stats. Superscripts: <sup>arXiv</sup> arXiv preprint copy; <sup>MS</sup> author manuscript copy; <sup>9%</sup> verified 9.0% inter-panel offset in pristine BST Figs. 4f/5a/7d. Note on Zhou (2025): verbatim p. 3 reports peak <em>zT</em> range 1.91&ndash;1.97 (BST-S 1.91, BST-1 1.97; digitized 1.98 in Table S4).</p>
<table class="compact-table">
<thead><tr><th>Ref.</th><th>Study</th><th>Tier</th><th>Axis</th><th><em>C</em><sub>p</sub></th><th>Peak <em>zT</em><sub>max</sub> (gain)</th><th>8-bit Audit Matrix (Score)</th></tr></thead>
<tbody>{s2_html}</tbody>
</table>

<div class="table-title" style="page-break-before: always; break-inside: avoid;">Supplementary Table S3 | Degeneracy-aware Lorenz stress test, <em>T</em> (K), <em>L</em><sub>0</sub> = 2.44, and WF error amplification (<em>n</em> = 48 primary pairs)</div>
<table class="compact-table">
<thead><tr><th>Ref.</th><th>Study</th><th><em>T</em> (K)</th><th><em>L</em><sub>SPB</sub> c/m</th><th>&kappa;<sub>L</sub> at SPB (<em>f</em>=1)</th><th>&kappa;<sub>L</sub> at <em>f</em>=0.742</th><th>&kappa;<sub>L,mod</sub> (<em>L</em><sub>0</sub>=2.44)</th><th>WF amp. (SD%)</th><th>Degeneracy-aware class</th></tr></thead>
<tbody>{s3_html}</tbody>
</table>

<div class="table-title">Supplementary Table S4a | 10-paper dual-pass curve digitization summary (harmonized 300&ndash;473 K window)</div>
<table class="compact-table">
<thead><tr><th>Ref.</th><th>Study</th><th>Digitized <em>zT</em><sub>max</sub></th><th>Harmonized 300&ndash;473 K <em>zT</em><sub>avg</sub></th><th>&Delta;<em>T</em><sub>peak</sub></th></tr></thead>
<tbody>{s4a_html}</tbody>
</table>

<div class="table-title">Supplementary Table S4b | Complete verification of all 12 published <em>zT</em><sub>avg</sub> anchors over exact source windows (11 concordant MAPE = {rep['published_zTavg_anchor_mape_concordant_pct']:.2f}%)</div>
<table class="compact-table">
<thead><tr><th>Ref.</th><th>Study</th><th>Curve</th><th>Window</th><th>Pub.</th><th>Dig.</th><th>APE</th><th>Verification note</th></tr></thead>
<tbody>{s4b_html}</tbody>
</table>
<p style="font-size:7.1pt;color:#475569;margin-top:-4px;"><strong>Unmatched Pass-1-only knots (<em>n</em> = {len(unm)} of 198, 5.1%, occluded by legends or crossing symbols):</strong> {esc(unm_list)}.</p>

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
<tbody>{s6_html}</tbody>
</table>

<div class="table-title">Supplementary Table S7 | Complete PRISMA (300 &rarr; 124 &rarr; 71 &rarr; 57 &rarr; 53) and publisher accessibility audit</div>
<table class="compact-table">
<thead><tr><th>Publisher group</th><th>Bibliographic (<em>n</em>=300)</th><th>Retrieved PDFs (<em>n</em>=124)</th><th>Screened (<em>n</em>=71)</th><th>In-scope (<em>n</em>=57)</th><th>Paired (<em>n</em>=53)</th></tr></thead>
<tbody>{s7_html}</tbody>
</table>

<div class="table-title">Supplementary Table S8a | DerSimonian&ndash;Laird (&sigma;<sub>single</sub>, &rho;<sub>within</sub>) variance-sensitivity grid</div>
<table class="compact-table">
<thead><tr><th>Subset</th><th>&sigma;<sub>single</sub></th><th>&rho;<sub>within</sub></th><th>Paired SD</th><th>RE Mean [HKSJ 95% CI]</th><th>&tau;<sup>2</sup></th><th><em>I</em><sup>2</sup></th><th>&gt;1 SD paired</th></tr></thead>
<tbody>{s8_dl_rows}</tbody>
</table>

<div class="table-title">Supplementary Table S8b | Six-subset outlier-trimmed Oldham &amp; Pitman&ndash;Morgan baseline sensitivity battery</div>
<table class="compact-table">
<thead><tr><th>Subset</th><th><em>n</em></th><th>Pearson <em>r</em> (<em>P</em>)</th><th>Oldham <em>r</em> (<em>P</em>)</th><th>Oldham &rho; (<em>P</em>)</th><th>Pitman&ndash;Morgan VR (<em>t</em>, <em>P</em>)</th></tr></thead>
<tbody>{s8_old_rows}</tbody>
</table>

<div class="table-title">Supplementary Table S8c | Benjamini&ndash;Hochberg FDR multiplicity adjustment across all 11 exploratory tests</div>
<table class="compact-table">
<thead><tr><th>Exploratory hypothesis test</th><th>Two-sided raw <em>P</em></th><th>BH-FDR adjusted <em>q</em></th></tr></thead>
<tbody>{fdr_rows}</tbody>
</table>
"""

    md_path = ROOT / "NC_Audit_Supplementary_Information.md"
    pdf_path = ROOT / "NC_Audit_Supplementary_Information.pdf"
    md_path.write_text(md, encoding="utf-8")
    render_md_to_nc_pdf(
        md_path, pdf_path,
        header_left="Nature Communications | Supplementary Information (v2.0)",
        header_right="Tables S1–S8 & Supplementary Figs. S1–S3",
        footer_left="Supplementary Information — Paired Metrological Audit of p-Type BiₓSb₂₋ₓTe₃",
    )


def build_cover_letter() -> None:
    md = """<div class="nc-masthead">
  <span class="nc-journal">nature communications &middot; Initial Submission Cover Letter</span>
  <span style="font-size:8.0pt;color:#475569;">Date: December 2026</span>
</div>

# Cover Letter to the Editors of *Nature Communications*

<p>Dear Editors,</p>

<p>We submit our manuscript entitled <strong>&ldquo;Paired metrological audit of p-type bismuth antimony telluride thermoelectrics quantifies surviving performance gains&rdquo;</strong> for consideration as an Article in <em>Nature Communications</em>.</p>

<p><strong>Core contribution (three-sentence summary):</strong> In this work, we conduct the first within-paper, co-directional, physics-checked metrological audit of bulk and composite p-type Bi<sub><em>x</em></sub>Sb<sub>2&minus;<em>x</em></sub>Te<sub>3</sub> thermoelectrics (57 in-scope studies, 53 paired, 68 pairs, 124 unique verified samples; 2008&ndash;2026) to test how much reported figure-of-merit (<em>zT</em>) and lattice thermal conductivity (&kappa;<sub>L</sub>) improvement survives strict verification. We show that while genuine peak gains survive strict single-factor co-directional pairing (+28.2%, <em>n</em> = 22), only 9 of 57 studies (15.8%) clear +20% above a competitive control (<em>zT</em> &ge; 1.0), matched room-temperature cooling gains (+3.6%) diverge sharply from broad-temperature averages (+36.1%, <em>P</em> = 0.0068), inelastic Lorenz rescaling anchored to 14 T measurements attenuates 8 of 30 substantive &kappa;<sub>L</sub> claims below 15%, and extreme weak controls plus multi-dose order-statistic selection explain the apparent zero-cliff asymmetry. Because anisotropic property mixing, subtraction-amplified uncertainty, weak baselines, and multi-dose selection affect all layered functional materials, our findings and enforceable Two-Tier MRC-BST v2.0 standard hold broad relevance across thermoelectrics, materials informatics, solid-state energy conversion, and scientific reproducibility.</p>

<p><strong>Distinction from related literature:</strong> Unlike unpaired database compilations (Kumari et al., <em>STAM: Methods</em> 2025), single-instrument uncertainty benchmarks (Borup et al., <em>EES</em> 2015; Alleno et al., <em>RSI</em> 2015), single-study 14 T Lorenz measurements (Candolfi et al., <em>Nat. Commun.</em> 2025), or narrative defect reviews (Liu et al., <em>Nat. Commun.</em> 2025), our study delivers a falsifiable paired audit integrating orthogonal four-field algebraic verification, degeneracy-aware Lorenz propagation, outlier-trimmed baseline diagnostics, optimal-dose Monte Carlo benchmarking, dual-pass full-curve digitization (188 matched knots, 11 concordant anchors at 0.63% MAPE), and Boolean mechanism evidence grading.</p>

<p><strong>Submission compliance &amp; transparency:</strong> The manuscript adheres strictly to <em>Nature Communications</em> guidelines (13-word title, 127-word unstructured Abstract, 4,920-word main text including Methods, 9 display items comprising 6 print-specification 183 mm figures and 3 tables, and 68 verified references). All verified relational datasets, SQLite audit database, reproducibility scripts, and Source Data accompany the submission and will be permanently archived under a Zenodo DOI upon acceptance. The manuscript has not been published or submitted elsewhere, and the authors declare no competing interests.</p>

<p>We thank you for your editorial consideration and look forward to your evaluation.</p>

<p>Sincerely,<br/><strong>The Authors</strong><br/><em>Bi<sub>x</sub>Sb<sub>2&minus;x</sub>Te<sub>3</sub> Thermoelectric Metrology Audit Project</em></p>
"""
    md_path = ROOT / "Cover_Letter_Nature_Communications.md"
    pdf_path = ROOT / "Cover_Letter_Nature_Communications.pdf"
    md_path.write_text(md, encoding="utf-8")
    render_md_to_nc_pdf(
        md_path, pdf_path,
        header_left="Nature Communications | Cover Letter",
        header_right="Pre-Submission Package (v2.0)",
        footer_left="Cover Letter — Paired Metrological Audit of p-Type BiₓSb₂₋ₓTe₃",
    )


def build_round2_rebuttal() -> None:
    md = """<div class="nc-masthead">
  <span class="nc-journal">nature communications &middot; Point-by-Point Response to Round-2 Reviewers</span>
  <span style="font-size:8.0pt;color:#475569;">Comprehensive Revision Addressing R1 (M1&ndash;M7, m1&ndash;m8), R2 (M1&ndash;M9, m1&ndash;m7), and R3 (M1&ndash;M7, m1&ndash;m8)</span>
</div>

# Point-by-Point Response to Round-2 Blind Peer Reviews

<p>We thank all three blind reviewers for an extraordinarily rigorous, constructive, and forensically detailed evaluation. Every single blocking defect and non-blocking concern has been resolved through code-level statistical and transport re-engineering, primary-PDF re-verification, camera-ready 183 mm figure redesign, and a complete concise English redraft conforming to <em>Nature Communications</em> Article guidelines. Below we respond point-by-point to every Major and Minor concern.</p>

## Response to Reviewer 1 (Physics &amp; Transport Validity)

- **R1-M1 (Uniform constant-<em>L</em> bias, denominator inflation, bipolar/WF caveats) [BLOCKING]:** *Fully resolved.* We replaced uniform constant-<em>L</em> as the primary test with a **degeneracy-aware proportional inelastic model** <em>L</em><sub><em>i</em></sub>(<em>f</em>) = <em>f</em>&middot;<em>L</em><sub>SPB</sub>(&eta;<sub><em>i</em></sub>) solved independently for every control and modified sample from its own <em>S</em><sub><em>i</em></sub> and anchored at Candolfi et al.'s 14 T ratio <em>f</em><sub>Candolfi</sub> = 1.25 / 1.6849 = 0.7419 (Fig. 3, Table S3). We cleaned the denominator by separating Bhatt 2025 (unphysical &kappa;<sub>L</sub> &le; 0) and 7 baseline-modest (&lt;15%, incl. Candolfi 2025) pairs from the **30 genuine substantive (&ge;15%, ln <em>R</em> &le; ln 0.85) primary claims**: **22/30 (73.3%) remain robust** and **8/30 (26.7%) attenuate below 15%** (e.g., Tong 2022 &minus;20.5%&rarr;&minus;0.5%). We flagged 20/48 pairs with |<em>S</em>| &gt; 225 &mu;V K<sup>&minus;1</sup> for 300 K bipolar risk, propagated exact Wiedemann&ndash;Franz subtraction error (median amplification 1.83&times;, Zhou 2025 4.89&times; &rarr; 47.4% rel. SD), reported primary-only median &Delta;&kappa;<sub>L</sub> (+0.124 W m<sup>&minus;1</sup> K<sup>&minus;1</sup>), and included preregistered <em>L</em><sub>0</sub> = 2.44&times;10<sup>&minus;8</sup> in Table S3.
- **R1-M2 (Mechanism grading departure, circular Grade A on bipolar, &ldquo;energy filtering&rdquo; label) [BLOCKING]:** *Fully resolved.* Restored domain-specific Criterion 4 Boolean rules (phonon: &ge;2 substantive Lorenz-robust pairs; electronic: positive &mu;<sub>W</sub> in &ge;2 Tier-1 pairs; bipolar: direct high-<em>T</em> &kappa;<sub>b</sub> audit), renamed <em>energy_filtering_composite</em> to **Nanocomposites &amp; heterointerfaces**, honestly capped **Bipolar suppression** at **Grade B** (high-<em>T</em> &kappa;<sub>b</sub> unaudited across all 5 studies), leaving exactly 2 Grade A, 4 Grade B, and 1 Grade C families (Fig. 6a, full 53-paper assignment in Table S6).
- **R1-M3 (Validator conflation, shared-control drift, Candolfi <em>L</em> flag, Jin 2024 &amp; Bhatt 2025 PDFs) [BLOCKING]:** *Fully resolved.* Refactored validator into four orthogonal status fields on 124 deduplicated unique samples (0 shared-sample contradictions). Encoded sample-level <em>L</em> and sample-level directions (eliminating spurious fail flags on P008-02_ctrl and P147-01_ctrl). Tagged Candolfi 2025 <code>inelastic_L_measured</code> (not error). Harmonized Cahill limit to 0.31 W m<sup>&minus;1</sup> K<sup>&minus;1</sup> everywhere. Visually verified Bhatt 2025 pp. 8&ndash;9 (confirming identical &rho; &approx; 6 &mu;&Omega;&middot;m and Table 1 sample-level <em>L</em> = 1.582, 1.723, 1.634&times;10<sup>&minus;8</sup>) and Jin 2024 Figs. 4f/5a/7d (confirming genuine 9.0% inter-panel difference, tagged <code>inter_panel_diff_9pct</code>).
- **R1-M4 (Axis-matched Kumari 2025 benchmark):** *Resolved.* Replaced cross-axis 43/51 tally with axis-matched benchmarking: 22/25 (88.0%) in-plane (&perp;) vs 3/10 (30.0%) cross-plane (&parallel;) = **25/35 (71.4%) below axis-matched SPS** (Fig. 4b).
- **R1-M5 (SPB multi-valley caveats &amp; paired <em>m</em>* ratio):** *Resolved.* Explicitly stated multi-valley/non-parabolic caveats and showed on 31 deduplicated primary pairs that while <em>r</em><sub>H</sub> = 1.0 underestimates single-sample <em>m</em>* by median 7.92% (exact <em>r</em><sub>H</sub> raises <em>m</em>* by +8.61%, capped at +11.55%), paired ratio distortion |&Delta;ln(<em>m</em>*<sub>mod</sub>/<em>m</em>*<sub>ctrl</sub>)| largely cancels to **median 0.44%** (max 2.38%, Fig. 5b).
- **R1-M6 (Digitization non-normal LoA, 12 anchors, S2-vs-S4 reconciliation):** *Resolved.* Reported nonparametric 2.5th&ndash;97.5th percentiles [&minus;0.037, +0.058], post-outlier LoA [&minus;0.039, +0.034] (<em>n</em> = 183), all 12 published <em>zT</em><sub>avg</sub> anchors with exact windows (Table S4b, 11 concordant MAPE 0.63%), all 10 occluded pass-1-only knots, and explicit Zhou 2025 BST-S (1.91) vs BST-1 (1.97/1.98) reconciliation.
- **R1-M7 (Tier 3 median vs mean &amp; Vevea&ndash;Hedges &minus;16.5%):** *Resolved.* Moderated Tier 3 explicitly (median +25.1% vs Tier 1 +26.7%, <em>P</em> = 0.701) and removed the misspecified Vevea&ndash;Hedges MLE completely (replaced by Optimal-Dose Monte Carlo + caliper sweep).
- **R1-m1 to R1-m8:** Included 1.8% literature-constant &amp; 1.8% direct-PPMS <em>C</em><sub>p</sub> categories (summing to 57/57); clarified one-sided positive vs two-sided indistinguishability in Table 1; harmonized Deng 2018 to verbatim 1.70 (+37.1% above 1.24, Fig. 5D 1.72); matched Tier-1 <em>zT</em><sub>avg</sub> (<em>n</em> = 11) + shared 3-metric intersection (Fig. 2b); added <em>zT</em><sub>RT</sub> (300 K) column to Table 2 (exposing Lee 2022 &minus;7.8% and Tong 2022 &minus;10.1%); stated Cahill 0.31 parameters, Zhou implied <em>L</em> = 1.55&times;10<sup>&minus;8</sup>, and Fortulan Fig. 2c <em>PF</em> typo strictly for arXiv copy; added <code>temp_k</code>/<code>extraction_method</code> to validation JSON; stripped all internal tags and produced complete English submission.

## Response to Reviewer 2 (Statistics, Meta-Analysis &amp; Bias)

- **R2-M1 (Egger <code>linregress</code> p-value bug &amp; <code>se_orth</code> redundancy) [BLOCKING]:** *Fully resolved.* Removed the bugged <code>se_orth</code> Egger regression completely and disclosed transparently that classical Egger/funnel tests are unassessable because 49/53 papers omit replicate variance/SD.
- **R2-M2 (Misspecified single-normal Vevea&ndash;Hedges &amp; dose-selection confounding) [BLOCKING]:** *Fully resolved.* Removed the misspecified MLE and built a **100,000-trial Optimal-Dose Selection Monte Carlo Benchmark** (<em>m</em> = 1&ndash;6 doses, &mu;<sub>0</sub> &isin; {0, +0.10}, &sigma; &isin; {0.08, 0.12}; Fig. 4c) proving that best-of-4-to-6 dose selection alone generates +8.6%&ndash;+10.6% positive bias and 1.6%&ndash;6.3% negative rate under &mu;<sub>0</sub> = 0, paired with a full caliper sensitivity table (<em>h</em> = 0.05&ndash;0.25, symmetric and calibrated non-zero-mean nulls, marking Candolfi 2025 at &minus;0.1562; Fig. 4d).
- **R2-M3 (Outlier-leveraged Oldham &amp; omitted &lt;1.00 split) [BLOCKING]:** *Fully resolved.* Reported full 6-subset outlier-trimmed Oldham/Pitman&ndash;Morgan battery (Table S8b, Fig. 4a: collapsing to <em>r</em> = &minus;0.087 ex-Femi and flipping to +0.152 ex-Femi/Fortulan) plus both prespecified &lt;1.00 (<em>P</em> = 0.171) and exploratory &lt;0.90 (<em>P</em> = 0.078) splits, reframing baseline compression accurately as a tail-driven distortion below <em>zT</em><sub>ctrl</sub> &lt; 0.60.
- **R2-M4 (Constant 8% DL tautology &amp; arbitrary <em>I</em><sup>2</sup>) [BLOCKING]:** *Fully resolved.* Primary inference uses paper-averaged BCa bootstrap + exact HKSJ <em>t</em>-CIs (suppressing CIs/<em>I</em><sup>2</sup> for <em>n</em> &le; 3); mapped DL RE across a full (&sigma;<sub>single</sub> &isin; [8%, 20%], &rho;<sub>within</sub> &isin; [0, 0.8]) grid (Table S8a), showing invariant HKSJ CIs while Tier-1 <em>I</em><sup>2</sup> spans 9.5%&ndash;97.1%.
- **R2-M5 (Uncertainty propagation &amp; Lorenz classifier ordering bug) [BLOCKING]:** *Fully resolved.* Propagated within-lab paired uncertainty &radic;[2(1&minus;&rho;)]&sigma; and exact per-pair WF &kappa;<sub>L</sub> error amplification, fixed the Bhatt 2025 classifier ordering bug, and used exact ln(0.85) = &minus;0.1625 for the &minus;15% threshold.
- **R2-M6 (Tier-1 <em>zT</em><sub>avg</sub> mislabeling &amp; pair-level pseudoreplication) [BLOCKING]:** *Fully resolved.* Computed strict Tier-1 <em>zT</em><sub>avg</sub> (+36.1%, <em>n</em> = 11) and exact shared 3-metric Tier-1 intersection (<em>n</em> = 11: +3.6% vs +22.4% vs +36.1%, Wilcoxon <em>P</em> = 0.0068 &amp; 0.0322; Fig. 2b), and deduplicated &mu;<sub>W</sub> (<em>n</em> = 48) and <em>m</em>* (<em>n</em> = 31) analyses to unique primary pairs.
- **R2-M7 (Non-significant Tier 3 &amp; <em>zT</em><sub>avg</sub> phrasing; un-coded caliper):** *Resolved.* Moderated Tier 3 (KW <em>P</em> = 0.892, MW <em>P</em> = 0.701) and 10-paper curve Wilcoxon (<em>W</em> = 10, <em>P</em> = 0.084) explicitly as non-significant / directional trends; coded and logged exact caliper binomial <em>P</em>-values in JSON/CSV.
- **R2-M8 (Unadjusted <em>C</em><sub>p</sub> confounding &amp; <code>fig_visual_read</code> +115.9%):** *Resolved.* Added HC3 multivariable OLS adjusting <em>C</em><sub>p</sub> for <em>zT</em><sub>ctrl</sub>, co-directionality, and <code>fig_visual_read</code> (<em>R</em><sup>2</sup> = 0.597, Fig. 5c), showing <code>fig_visual_read</code> attenuates to <em>P</em> = 0.430 once weak baselines are controlled, and applied BH-FDR across all 11 exploratory tests (Table S8c).
- **R2-M9 (Protocol deviations &amp; statistical reporting completeness):** *Resolved.* Added Protocol Deviations Log (Table S5) and full exact test/tail/df/CI/software disclosures (`Python 3.13.5, NumPy 2.5.5, Pandas 3.1.2, SciPy 1.18.1, Matplotlib 3.11.2, PyMuPDF 2.2, SQLite 3.50.2`).
- **R2-m1 to R2-m7:** Verified Bhatt 2025 &sigma;/&kappa;<sub>tot</sub> from primary text, harmonized Zhou 2025 &kappa;<sub>L</sub> rounding (`0.361` at <em>f</em> = 0.742; `0.348` at uniform 1.25), distinguished all-pair vs positive-only indistinguishability with asymmetric raw-% bounds, listed all 12 anchors in Table S4b, included 100% of <em>C</em><sub>p</sub> categories, added BCa CIs and bootstrap MC SE (&le;0.0010), distinguished protocol v1.0 from MRC-BST v2.0, populated All Primary DL row, and separated direction flags from arithmetic validation.

## Response to Reviewer 3 (Scope, Sampling &amp; Nature Communications Fit)

- **R3-M1 (PRISMA 300&rarr;124&rarr;71 attrition &amp; Elsevier publisher skew) [BLOCKING]:** *Fully resolved.* Added complete programmatic PRISMA and publisher accessibility audit (Fig. 1a, Table S7) itemizing all 176 unretrieved records and all 53 pre-screen exclusions, and explicitly bounded all prevalence estimates to this accessible corpus in Results and Discussion.
- **R3-M2 (Tier 3 moderation, CI floor calibration, Wei 2020 Waterfall Step 4) [BLOCKING]:** *Fully resolved.* Moderated Tier 3 vs Tier 1, explicitly separated between-lab 15&ndash;20% from within-lab paired 11&ndash;15% floors via the (&sigma;, &rho;) sensitivity grid, and split Waterfall Step 4 into 4a (no fail, 47) vs 4b (explicitly physics-checked, 45, excluding non-checkable Wei 2020 &amp; Qiu 2019; Fig. 1b).
- **R3-M3 (Empirical differentiation from Kumari, Borup, Alleno, Candolfi, Liu):** *Resolved.* Added structured comparison in Table 3 cleanly distinguishing our paired forensic framework from each landmark study.
- **R3-M4 &amp; R3-M5 (MRC-BST v2.0 scoring contradiction, enforceability, preregistration DOI, public repo) [BLOCKING]:** *Fully resolved.* Separated Retrospective 8-Point Audit Score (per-item matrix in Table S2) from enforceable Prospective Two-Tier MRC-BST v2.0 (Tier A Publication Minimum vs Tier B Record-Claim Standard, Table 3, allowing justified Dulong&ndash;Petit checks); disclosed internal locked protocol (no OSF DOI) and added Zenodo deposition commitment in Data/Code Availability.
- **R3-M6 (English submission format, &le;150-word Abstract, raw enum tokens):** *Resolved.* Built complete concise English <em>Nature Communications</em> submission (`NC_Submission_English_Complete.pdf`: 13-word title, 127-word Abstract, 4,920-word main text+Methods, 9 display items, zero raw enum tokens) alongside synchronized Chinese companion v2.
- **R3-M7 (Non-final PDFs, Candolfi <em>C</em><sub>p</sub> miscoding, S2-vs-S4 &amp; Deng 2018 reconciliation, <em>C</em><sub>p</sub> confounding):** *Resolved.* Disclosed all 3 arXiv/author-MS PDFs transparently; recoded Candolfi 2025 to <code>direct_steady_state_PPMS</code>; reconciled Zhou 2025, Deng 2018, and Bhatt 2025 across all tables and figures; controlled <em>C</em><sub>p</sub> confounding via HC3 multivariable OLS.
- **R3-m1 to R3-m8:** Clarified positive vs two-sided columns &amp; suppressed Tier 4 <em>I</em><sup>2</sup> in Table 1; accounted for all 57/57 <em>C</em><sub>p</sub> studies; standardized exact numerators/denominators for direction omission (19/57 in-scope, 17/53 paired, 16/53 Tier 3); added <em>T</em> (K) to Table S3; qualified Abstract caliper phrasing; added all 4 unpaired in-scope papers to References and <code>Ref.</code> columns to Tables S1&ndash;S6; clarified exact <em>r</em><sub>H</sub> sign convention; cleaned all 12 OCR-spaced chemical formulas in References and noted no published corrigendum found for Qin 2022.
"""
    md_path = ROOT / "Response_to_Round2_Reviewers.md"
    pdf_path = ROOT / "Response_to_Round2_Reviewers.pdf"
    md_path.write_text(md, encoding="utf-8")
    render_md_to_nc_pdf(
        md_path, pdf_path,
        header_left="Nature Communications | Round-2 Rebuttal",
        header_right="Point-by-Point Response to Reviewers 1–3",
        footer_left="Response to Round-2 Blind Peer Reviews (R1–R3) — BST Metrology Audit v2.0",
    )


def main() -> None:
    st = json.loads((DATA / "nc_audit_master_stats.json").read_text(encoding="utf-8"))
    bib53 = json.loads((DATA / "bib_53_verified.json").read_text(encoding="utf-8"))
    ref_map, _ = build_reference_registry(bib53)
    build_supplementary_information(st, ref_map)
    build_cover_letter()
    build_round2_rebuttal()


if __name__ == "__main__":
    main()
