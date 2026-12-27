#!/usr/bin/env python3
"""
Compile the Frozen Round-2 Three-Blind-Reviewer Peer Review & Editorial Forensic Audit Dossier.

Strictly adheres to nature-reviewer/SKILL.md:
  - Preserves Reviewer 1, Reviewer 2, and Reviewer 3 reports 100% verbatim without retroactive editing.
  - Presents a separate Editorial Synthesis & Independent Forensic Consistency Audit section clearly
    distinguishing blind-reviewer findings from primary-PDF forensic checks.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/Users/juleyau/code/综述/gemini_track/06_nc_audit_article")
REV_DIR = Path("/Users/juleyau/.gemini/antigravity/brain/215ca256-3d0d-44af-8186-d213848e9066/scratch/r2_reviews")


def sanitize_verbatim_for_html_md(txt: str) -> str:
    """Keep wording 100% verbatim while escaping raw LaTeX/HTML tokens only if they break Pandoc."""
    # Preserve verbatim text strictly; only normalize bare Windows CRLF
    return txt.replace("\r\n", "\n").strip()


def main() -> None:
    r1 = sanitize_verbatim_for_html_md((REV_DIR / "R1_physics.md").read_text(encoding="utf-8"))
    r2 = sanitize_verbatim_for_html_md((REV_DIR / "R2_stats.md").read_text(encoding="utf-8"))
    r3 = sanitize_verbatim_for_html_md((REV_DIR / "R3_scope.md").read_text(encoding="utf-8"))

    stats_v2 = json.loads((ROOT / "data/nc_audit_master_stats.json").read_text(encoding="utf-8"))

    md = f"""<div class="nc-masthead">
  <span class="nc-journal">nature communications &middot; Peer Review Dossier</span>
  <span style="font-size:8.2pt;color:#475569;">Round 2 &middot; Three Mutually Blind Reviewers + Independent Forensic Audit</span>
</div>

# Round-2 Peer Review Dossier &amp; Independent Editorial Forensic Consistency Audit

<p class="subtitle-zh">Target Manuscript (Round-1 Baseline): Paired Metrology Audit of p-Type Bi<sub>x</sub>Sb<sub>2&minus;x</sub>Te<sub>3</sub> Thermoelectrics (2008&ndash;2026) &middot; Audited Date: 2026-12-22</p>

<div class="callout-box">
<strong>Archival Integrity Notice (per <em>nature-reviewer</em> Isolation Protocol):</strong> Sections 2, 3, and 4 reproduce the complete reports of three genuinely isolated, mutually blind reviewers (Reviewer 1: Physics &amp; Transport Validity; Reviewer 2: Statistics, Meta-Analysis &amp; Bias; Reviewer 3: Scope, Sampling &amp; <em>Nature Communications</em> Fit) <strong>verbatim as frozen at review completion</strong>, without retroactive edits or post-hoc softening. Section 1 provides the separate Editorial Cross-Review Synthesis and Independent Primary-PDF Forensic Consistency Audit, mapping every blocking and non-blocking concern to its verified v2.0 resolution.
</div>

## 1. Editorial Cross-Review Synthesis &amp; Independent Forensic Consistency Audit

### 1.1 Unanimous Verdict &amp; Convergent Blocking Deficiencies

All three blind reviewers independently reached the same assessment: the core research question (how much reported <em>zT</em> and &kappa;<sub>L</sub> gain survives strict within-paper, co-directional, physics-checked pairing) and primary-PDF curation infrastructure have genuine <em>Nature Communications</em> potential, **but the Round-1 manuscript cannot be published as submitted and requires Major Revision** across 12 convergent blocking items spanning physics modeling, statistical inference, sampling transparency, and reporting governance:

<div class="table-title">Table E1. Cross-Reviewer Synthesis Matrix of Blocking Concerns and Verified v2.0 Resolutions</div>

| Synthesis ID | Raised By | Core Defect Identified in Round-1 Baseline | Verified v2.0 Resolution Implemented |
| --- | --- | --- | --- |
| **B1** | R2-M1, R1-m7 | SciPy <code>linregress</code> p-value bug on pseudo-Egger test (paired slope <em>p</em> = 0.0142 with intercept +18.874) and algebraic redundancy (<em>r</em> = &minus;0.945) with Oldham's test. | Removed fabricated <code>se_orth</code> Egger test completely; disclosed classical Egger is unassessable because 49/53 papers omit replicate variance/SD. |
| **B2** | R2-M2, R1-M7, R3-m5 | Misspecified single-normal &ldquo;Vevea&ndash;Hedges&rdquo; MLE hid implausible &mu;&#770; = &minus;16.5% and confounded optimal-dose selection (max of 4&ndash;6 doses) with journal suppression. | Replaced with 100,000-trial Optimal-Dose Order-Statistic Monte Carlo (<em>m</em> = 1&ndash;6 doses) + full zero-cliff caliper sensitivity table (<em>h</em> = 0.05&ndash;0.25 in ln <em>R</em>, flagging Candolfi 2025 at &minus;0.1562). |
| **B3** | R2-M3, R1-M4 | Oldham's <em>r</em> = &minus;0.405 collapses (<em>r</em> = &minus;0.087, <em>p</em> = 0.548) without Femi 2021 and flips positive (<em>r</em> = +0.152) without Fortulan 2024; omitted prespecified &lt;1.00 split (<em>p</em> = 0.171); cross-axis Kumari mismatch. | Reported full 6-subset outlier-trimmed Oldham/Pitman&ndash;Morgan battery, prespecified &lt;1.00 (<em>p</em> = 0.171) + exploratory &lt;0.90 (<em>p</em> = 0.078), and axis-matched Kumari 2025 benchmarking (25/35 = 71.4% below axis-matched SPS). |
| **B4** | R1-M1, R2-M5 | Uniform constant-<em>L</em> sweep forced <em>L</em><sub>mod</sub> = <em>L</em><sub>ctrl</sub> despite large &sigma; shifts; classifier ordering swept Bhatt 2025 (ln <em>R</em> = 0) into claims and miscounted 8 baseline-modest (&lt;15%) pairs as Lorenz-overturned; omitted WF error propagation. | Implemented dual-regime stress test: sample-specific elastic SPB <em>L</em><sub>SPB</sub>(&eta;<sub><em>i</em></sub>) &times; inelastic factor <em>f</em> &isin; [0.65, 1.15] anchored at Candolfi <em>f</em> = 0.7419, clean exact &minus;15% (ln 0.85) substantive denominator (22/30 = 73.3% robust, 8/30 attenuated), 300 K bipolar flags, and exact WF subtraction amplification (median 1.83&times;, max 4.89&times;). |
| **B5** | R2-M4, R3-M2 | Equal-variance 8% DL RE prior tautologically matched unweighted mean and artificially forced <em>I</em><sup>2</sup> = 85.5&ndash;90.8%; Tier 3 vs Tier 1 non-significant (<em>p</em> = 0.701) overstated; Tier 4 (<em>n</em> = 2) reported meaningless CI/<em>I</em><sup>2</sup>. | Primary inference switched to paper-averaged BCa cluster bootstrap + HKSJ <em>t</em>-CIs (suppressing CIs/<em>I</em><sup>2</sup> for <em>n</em> &le; 3); added (&sigma;<sub>single</sub>, &rho;<sub>within</sub>) DL variance-sensitivity grid; formally reported Kruskal&ndash;Wallis <em>p</em> = 0.892 and Tier 1 vs Tier 3 <em>p</em> = 0.701. |
| **B6** | R2-M6, R1-m4 | Fig. 2b &amp; text mislabeled all-tier <em>zT</em><sub>avg</sub> (<em>n</em> = 21) as Tier-1-matched; electronic &mu;<sub>W</sub> and <em>m</em>* analyses pooled 68 non-independent pairs. | Computed strict Tier-1 <em>zT</em><sub>avg</sub> (+36.1%, <em>n</em> = 11) and exact shared 3-metric Tier-1 intersection (<em>n</em> = 11: <em>zT</em><sub>RT</sub> +3.6%, <em>zT</em><sub>max</sub> +22.4%, <em>zT</em><sub>avg</sub> +36.1%; Wilcoxon <em>p</em> = 0.0068 &amp; 0.0322); deduplicated &mu;<sub>W</sub> and paired <em>m</em>* ratio audits to unique primary pairs. |
| **B7** | R1-M2 | Mechanism grading omitted preregistered Criterion 4 (electronic &mu;<sub>W</sub> / phonon Lorenz / high-<em>T</em> &kappa;<sub>b</sub>), awarded circular Grade A to Bipolar Suppression, and used unsupported &ldquo;energy filtering&rdquo; label. | Restored domain-specific Criterion 4 Boolean rules, renamed &ldquo;Nanocomposites &amp; heterointerfaces&rdquo;, honestly capped Bipolar Suppression at Grade B (high-<em>T</em> &kappa;<sub>b</sub> unaudited), and published complete 53-paper matrix (2 Grade A, 4 Grade B, 1 Grade C). |
| **B8** | R1-M3, R3-M2 | Validator conflated direction omission with arithmetic checks, gave shared controls contradictory statuses, flagged Candolfi 2025's 14 T <em>L</em> as error, and let <code>not_checkable</code> Wei 2020 slip past Waterfall Step 4. | Refactored into 4 orthogonal status fields on 124 deduplicated unique samples (0 contradictions), tagged Candolfi 2025 <code>inelastic_L_measured</code>, harmonized Cahill limit to 0.31 W m<sup>&minus;1</sup> K<sup>&minus;1</sup>, and split Waterfall Step 4 into 4a (no fail, 47) vs 4b (physics-checked, 45). |
| **B9** | R3-M1 | Undocumented PRISMA attrition (300 &rarr; 124 &rarr; 71) and severe Elsevier paywall skew (1/57 vs 80/300) threatened corpus generalizability. | Published complete programmatic PRISMA + publisher accessibility audit (Table S7: 176 unretrieved, 53 pre-screen exclusions itemized down to every file) and bounded prevalence claims explicitly as accessible-corpus lower bounds. |
| **B10** | R3-M4, R3-M5 | Retrospective 8/8 scoring contradicted stated MRC-BST v2.0 mandatory items; local-only data/code path; no external preregistration DOI. | Separated Retrospective 8-Point Audit Score (per-item binary matrix in Table S2) from Prospective Two-Tier MRC-BST v2.0 (Tier A Publication Minimum vs Tier B Record-Claim Standard); acknowledged internal timestamped protocol (no external OSF DOI) and added Zenodo deposition placeholder for submission. |
| **B11** | R2-M8, R2-M9 | Unadjusted <code>cp_method</code> confounding, omitted <code>fig_visual_read</code> (+115.9%, <em>n</em> = 4), missing multiplicity adjustment, and undisclosed protocol deviations. | Added HC3 multivariable OLS adjusting <code>cp_method</code> for <em>zT</em><sub>ctrl</sub>, co-directionality, and <code>fig_visual_read</code> (<em>R</em><sup>2</sup> = 0.597), Benjamini&ndash;Hochberg FDR across 11 exploratory tests, and Supplementary Table S5 Protocol Deviations Log. |
| **B12** | R3-M6, R3-M7, R1-m8 | Bilingual Chinese draft exceeded NC English submission requirements; English Abstract was 213 words (&gt;150 limit); raw enum strings &amp; internal tags visible; 3 non-final PDFs &amp; Candolfi <em>C</em><sub>p</sub> miscoding. | Produced full English <em>Nature Communications</em> submission (~4,800 words, &le;150-word Abstract, 9 display items, clean prose) + Chinese companion v2; corrected Candolfi 2025 to <code>direct_steady_state_PPMS</code>; disclosed 3 arXiv/author-MS PDFs; reconciled Zhou 2025, Deng 2018, Jin 2024, Bhatt 2025, and Fortulan 2024 Fig. 2c. |

### 1.2 Independent Primary-PDF Forensic Consistency Audit (Editorial Desk Check)

In addition to the three blind reviews, independent visual verification of primary source PDFs resolved six factual discrepancies before v2.0 reanalysis:

1. **Bhatt et al. (2025, P176, pp. 8&ndash;9, Table 1)**: Visual inspection confirmed that verbatim text genuinely states &rho; &approx; 6 &mu;&Omega;&middot;m (&sigma; = 1,667 S cm<sup>&minus;1</sup>) and &kappa;<sub>tot</sub> &approx; 0.80 W m<sup>&minus;1</sup> K<sup>&minus;1</sup> for *both* <code>BST-MG</code> and <code>BST-MG-5Te</code>, while Table 1 lists distinct sample-level SPB Lorenz numbers: <code>BST-BM</code> = 2.13(<em>k</em><sub>B</sub>/<em>e</em>)<sup>2</sup> (1.582&times;10<sup>&minus;8</sup>), <code>BST-MG</code> = 2.32(<em>k</em><sub>B</sub>/<em>e</em>)<sup>2</sup> (1.723&times;10<sup>&minus;8</sup>), and <code>BST-MG-5Te</code> = 2.20(<em>k</em><sub>B</sub>/<em>e</em>)<sup>2</sup> (1.634&times;10<sup>&minus;8</sup> W&middot;&Omega;&middot;K<sup>&minus;2</sup>). Encoding sample-level <em>L</em> eliminated shared-control drift while confirming both MG samples yield negative &kappa;<sub>L</sub> (&minus;0.069 and &minus;0.027 W m<sup>&minus;1</sup> K<sup>&minus;1</sup>) under their own Table 1 Lorenz values.
2. **Fortulan et al. (2024, P222, arXiv preprint p. 5, Fig. 2c)**: Direct visual inspection verified that the 10&times; unit-label typo resides specifically on the **power factor (<em>PF</em>) y-axis of Fig. 2c** (labeled <code>mW&middot;m<sup>&minus;1</sup>&middot;K<sup>&minus;2</sup></code> with ticks 4&ndash;16 where &alpha;<sup>2</sup>&sigma; = 1.53 mW m<sup>&minus;1</sup> K<sup>&minus;2</sup> = 15.3 &mu;W cm<sup>&minus;1</sup> K<sup>&minus;2</sup>). Because the audited local file is the arXiv preprint copy, v2.0 explicitly restricts attribution to the arXiv manuscript pending version-of-record verification.
3. **Candolfi et al. (2025, P167, pp. 9&ndash;10)**: Direct text inspection verified that &kappa; is measured via **steady-state PPMS Thermal Transport Option (TTO)** without LFA+&rho;<em>C</em><sub>p</sub> conversion (low-<em>T</em> <em>C</em><sub>p</sub> is measured at 0.35&ndash;4 K via PPMS <sup>3</sup>He relaxation). Recoded <code>cp_method</code> to <code>direct_steady_state_PPMS</code> and removed the erroneous Dulong&ndash;Petit attribution.
4. **Jin et al. (2024, P202, pp. 5&ndash;6, Figs. 4, 5, 7)**: Direct visual inspection of Figs. 4f (<em>PF</em> &approx; 2.68 mW m<sup>&minus;1</sup> K<sup>&minus;2</sup>), 5a (&kappa;<sub>tot</sub> &approx; 0.94 W m<sup>&minus;1</sup> K<sup>&minus;1</sup>), and 7d (<em>zT</em> &approx; 0.95 at 298 K) confirmed a genuine ~9% inter-panel algebraic discrepancy in the published pristine BST curves (<em>PF</em>&middot;<em>T</em>/&kappa; = 0.855 vs 0.94&ndash;0.95), now transparently flagged as <code>inter_panel_diff_9pct</code>.
5. **Zhou et al. (2025, P159, p. 3) &amp; Deng et al. (2018, P008, p. 5)**: Reconciled verbatim published ranges (Zhou 2025: <code>BST-S</code> 1.91 / <em>zT</em><sub>avg</sub> 1.63 vs <code>BST-1</code> 1.97 / <em>zT</em><sub>avg</sub> 1.66; Deng 2018: <code>x=20 &perp;</code> 1.24 vs <code>x=25 F</code> verbatim text 1.70 [+37.1% above 1.24, +57.4% above 1.08], Fig. 5D digitized peak 1.72), and restricted the quantitative cross-direction inflation citation strictly to Deng 2018 (removing Pindel 2026 from that claim because Pindel's cross-direction LPBF sample dropped &minus;54.5%).
6. **Software Provenance &amp; Reference Hygiene**: Audited exact runtime versions (Python {stats_v2['environment_versions']['python']}, NumPy {stats_v2['environment_versions']['numpy']}, Pandas {stats_v2['environment_versions']['pandas']}, SciPy {stats_v2['environment_versions']['scipy']}, SQLite {stats_v2['environment_versions']['sqlite3']}, PyMuPDF 2.2), cleaned 12 OCR-spaced chemical formulas in bibliography titles, and added the 4 unpaired in-scope papers to Supplementary References.

<div style="page-break-before: always;"></div>

## 2. Frozen Verbatim Report &mdash; Reviewer 1 (Physics &amp; Transport Validity)

{r1}

<div style="page-break-before: always;"></div>

## 3. Frozen Verbatim Report &mdash; Reviewer 2 (Statistics, Meta-Analysis &amp; Bias)

{r2}

<div style="page-break-before: always;"></div>

## 4. Frozen Verbatim Report &mdash; Reviewer 3 (Scope, Sampling &amp; Nature Communications Fit)

{r3}
"""

    md_path = ROOT / "Round2_Nature_Peer_Review_and_Forensic_Audit.md"
    pdf_path = ROOT / "Round2_Nature_Peer_Review_and_Forensic_Audit.pdf"
    md_path.write_text(md, encoding="utf-8")
    print(f"Wrote {md_path} ({len(md):,} chars)")

    cmd = [
        sys.executable,
        str(ROOT / "scripts/render_nc_pdf.py"),
        str(md_path),
        str(pdf_path),
        "--hl", "Nature Communications | Round-2 Peer Review Dossier",
        "--hr", "Three Blind Reviewers + Forensic Audit",
        "--fl", "Frozen Verbatim Reviews (R1–R3) & Editorial Synthesis | BST Metrology Audit",
    ]
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main()
