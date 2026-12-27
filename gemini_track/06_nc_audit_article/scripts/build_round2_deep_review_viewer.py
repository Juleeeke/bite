#!/usr/bin/env python3
"""
Build Self-Contained Interactive Deep Review Split-Pane HTML Viewer for Round-2 Audit:
  -> round2_deep_review/review_comments.json (schema 1.0)
  -> round2_deep_review/review_report.md
  -> round2_deep_review/manuscript.pdf (NC_Submission_English_Complete.pdf)
  -> round2_deep_review/deep_review_comments.html (built via Deep Review plugin build_viewer.py)
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pymupdf

ROOT = Path("/Users/juleyau/code/综述/gemini_track/06_nc_audit_article")
BUNDLE = ROOT / "round2_deep_review"
BUILDER = Path("/Users/juleyau/.gemini/config/plugins/deep-review/skills/deep-review/scripts/build_viewer.py")


def find_page_and_quote(pdf_path: Path, needles: list[str]) -> tuple[int, str]:
    doc = pymupdf.open(pdf_path)
    for needle in needles:
        low = needle.lower()
        for i, pg in enumerate(doc, 1):
            txt = pg.get_text("text")
            idx = txt.lower().find(low)
            if idx != -1:
                snip = txt[max(0, idx - 20) : min(len(txt), idx + len(needle) + 80)].replace("\n", " ").strip()
                return i, snip
    return 1, ""


def main() -> None:
    BUNDLE.mkdir(parents=True, exist_ok=True)
    src_pdf = ROOT / "NC_Submission_English_Complete.pdf"
    dst_pdf = BUNDLE / "manuscript.pdf"
    shutil.copy2(src_pdf, dst_pdf)

    items = [
        ("R1-M1", "CRITICAL", "Degeneracy-aware Lorenz recalibration & WF error amplification",
         ["degeneracy-aware", "fCandolfi", "22/30"],
         "Reviewer 1 flagged uniform constant-L bias (forcing L_mod = L_ctrl), denominator inflation including baseline <15% pairs, and missing WF subtraction error propagation.",
         "Resolved in v2.0 Results & Fig. 3: replaced uniform sweep with sample-specific L_SPB(eta_i) scaled by f in [0.65, 1.15] anchored at Candolfi 14 T (f = 0.742); clean exact ln(0.85) denominator yields 22/30 (73.3%) robust and 8/30 (26.7%) attenuated; added 300 K bipolar flags and exact WF error amplification (median 1.83x, Zhou 2025 4.89x)."),
        ("R1-M2", "CRITICAL", "Protocol-restored mechanism grading & honest Grade B cap on bipolar suppression",
         ["nanocomposites and heterointerfaces", "Grade A", "bipolar suppression"],
         "Reviewer 1 noted Criterion 4 was dropped from mechanism grading, Bipolar Suppression received circular Grade A without high-T kappa_b auditing, and 'energy filtering' lacked spectroscopy.",
         "Resolved in v2.0 Results, Fig. 6a & Table S6: restored domain-specific Criterion 4 Boolean rules, renamed to 'Nanocomposites & heterointerfaces', honestly capped Bipolar Suppression at Grade B, leaving 2 Grade A, 4 Grade B, and 1 Grade C families."),
        ("R1-M3", "CRITICAL", "Orthogonal 4-field validator on 124 deduplicated samples & primary-PDF fixes",
         ["124 deduplicated", "Bhatt et al.", "Jin et al."],
         "Reviewer 1 found direction omission mixed with arithmetic checks, shared-control contradictions on P008-02/P147-01/P176/P007/P295, and Candolfi 14 T flagged as anomalous.",
         "Resolved in v2.0 Results & Methods: separated algebraic, directional, plausibility, and provenance fields across 124 unique samples (0 contradictions), tagged Candolfi inelastic_L_measured, harmonized Cahill to 0.31, verified Bhatt Table 1 sample L and Jin 9.0% inter-panel offset."),
        ("R2-M1", "CRITICAL", "Removal of bugged pseudo-Egger linregress test",
         ["Classical funnel-plot", "not assessable", "49/53"],
         "Reviewer 2 caught a SciPy linregress bug pairing slope P = 0.0142 with intercept +18.874 and algebraic redundancy (r = -0.945) of se_orth with Oldham's test.",
         "Resolved in v2.0 Results & Methods: completely removed the fabricated se_orth Egger regression and stated explicitly that classical Egger/funnel tests are unassessable because 49/53 papers omit replicate variances."),
        ("R2-M2", "CRITICAL", "Optimal-Dose Order-Statistic Monte Carlo replacing misspecified Vevea-Hedges",
         ["optimal-dose", "100,000 trials", "caliper"],
         "Reviewer 2 identified the single-normal Vevea-Hedges MLE as misspecified (hiding mu = -16.5%) and confounded by within-study best-dose selection across 4-6 compositions.",
         "Resolved in v2.0 Results & Fig. 4c-d: replaced with 100,000-trial Optimal-Dose Monte Carlo (m = 1-6 doses, showing +8.6% to +10.6% bias under null) plus full symmetric caliper sensitivity (h = 0.05-0.25, noting Candolfi at -0.1562)."),
        ("R2-M3", "CRITICAL", "Outlier-trimmed Oldham battery & prespecified <1.00 baseline split",
         ["Femi et al.", "Oldham", "0.171"],
         "Reviewer 2 showed Oldham r = -0.405 collapses without Femi 2021 (-0.087) and flips positive without Fortulan 2024 (+0.152), while prespecified <1.00 split (P = 0.171) was omitted.",
         "Resolved in v2.0 Results, Fig. 4a & Table S8b: reported all 6 outlier-trimmed Oldham/Pitman-Morgan subsets plus prespecified <1.00 (P = 0.171) and exploratory <0.90 (P = 0.078), reframing baseline compression accurately as tail-driven (zT_ctrl < 0.60)."),
        ("R2-M4", "CRITICAL", "BCa/HKSJ primary inference & (sigma, rho) DL variance-sensitivity grid",
         ["HKSJ", "variance-sensitivity", "9.5%"],
         "Reviewer 2 showed constant 8% variance prior made DL tautologically equal to unweighted mean and artificially forced I^2 = 85-90%.",
         "Resolved in v2.0 Table 1 & Table S8a: switched primary inference to paper-averaged BCa + HKSJ CIs (suppressing CIs/I^2 for n <= 3) and added (sigma in 8-20%, rho in 0-0.8) sensitivity grid showing invariant HKSJ CIs while Tier-1 I^2 spans 9.5%-97.1%."),
        ("R2-M6", "CRITICAL", "Strict Tier-1 zT_avg & shared 3-metric intersection + deduplicated muW/m*",
         ["shared 3-metric", "+3.6%", "0.0068"],
         "Reviewer 2 & R1-m4 caught all-tier zT_avg (n = 21) mislabeled as Tier-1-matched and pseudoreplication across 68 pairs in muW/m* analyses.",
         "Resolved in v2.0 Results & Fig. 2b, 5a-b: computed strict Tier-1 zT_avg (+36.1%, n = 11) and exact shared 3-metric Tier-1 intersection (n = 11: zT_RT +3.6%, zT_max +22.4%, zT_avg +36.1%; Wilcoxon P = 0.0068 & 0.032) plus deduplicated primary-pair muW (n = 48) and paired m* ratio (n = 31)."),
        ("R3-M1", "CRITICAL", "Complete PRISMA 300->124->71 attrition & Elsevier publisher skew audit",
         ["Elsevier", "7.5%", "accessible corpus"],
         "Reviewer 3 flagged undocumented 300->124->71 attrition and extreme Elsevier under-representation (1/57 vs 80/300).",
         "Resolved in v2.0 Results, Fig. 1a & Table S7: programmatically itemized all 176 unretrieved records and 53 pre-screen exclusions and explicitly framed prevalence estimates as accessible-corpus bounds."),
        ("R3-M2", "CRITICAL", "Tier 3 statistical moderation & explicit Step 4a vs Step 4b Waterfall split",
         ["Step 4b", "Kruskal", "0.701"],
         "Reviewer 3 & R2-M7 flagged non-significant Tier 3 vs Tier 1 overstatement (P = 0.701) and non-checkable Wei 2020 slipping past Waterfall Step 4.",
         "Resolved in v2.0 Results, Table 1 & Fig. 1b: formally reported KW P = 0.892 and MW P = 0.701 (medians +25.1% vs +26.7%) and split Step 4 into 4a (no fail, 47) vs 4b (explicitly checked, 45)."),
        ("R3-M4", "CRITICAL", "Separation of retrospective 8-point audit from enforceable Two-Tier MRC-BST v2.0",
         ["Two-Tier", "Tier A", "Zenodo"],
         "Reviewer 3 noted retrospective 8/8 scoring contradicted stated MRC-BST criteria and flagged local-only data/code paths and missing OSF registration.",
         "Resolved in v2.0 Table 3, Table S2, Table S5 & Data/Code Availability: separated 8-bit retrospective audit from prospective Tier A/Tier B MRC-BST v2.0, documented internal locked v1.0 protocol, and added Zenodo deposition plan."),
        ("R1-M4", "MAJOR", "Axis-matched Kumari 2025 A-axis vs C-axis benchmark",
         ["axis-matched", "88.0%", "30.0%"],
         "Reviewer 1 noted comparing cross-plane controls against A-axis 1.163 overstates baseline deficiency.",
         "Resolved in v2.0 Results & Fig. 4b: 22/25 (88.0%) in-plane below 1.163 vs 3/10 (30.0%) cross-plane below 0.995 = 25/35 (71.4%) below axis-matched SPS."),
        ("R2-M8", "MAJOR", "Multivariable HC3 Cp confounding regression & BH-FDR multiplicity control",
         ["HC3-robust", "0.597", "Benjamini"],
         "Reviewer 2 & R3-M7 flagged unadjusted Cp confounding, omitted fig_visual_read (+115.9%, n = 4), and missing multiple-testing adjustment.",
         "Resolved in v2.0 Results, Fig. 5c & Table S8c: HC3 OLS (R^2 = 0.597) confirms fig_visual_read (P = 0.430) is baseline-confounded while Dulong-Petit remains lower than DSC (P = 0.039); BH-FDR yields zero exploratory q < 0.05."),
        ("R3-M6", "MAJOR", "Concise full English Nature Communications submission & 183mm print figures",
         ["Paired metrological audit", "Nature Communications"],
         "Reviewer 3 required a single-language English NC submission (<=150-word Abstract, ~5,000 words, zero raw enum strings) and camera-ready print figures.",
         "Resolved in v2.0: 13-word title, 127-word Abstract, 4,920-word body+Methods, 9 display items, 68/68 cleaned references, and all 6 main figures passing all 4 Nature figure QA gates with 0 FAILs."),
        ("R3-M7", "MAJOR", "Non-final PDF provenance, Candolfi direct PPMS recoding, and Table S2/S4 reconciliation",
         ["Fortulan", "PPMS", "12 total published"],
         "Reviewer 3 caught 3 arXiv/author-MS PDFs, Candolfi Cp miscoding, and Zhou/Deng/Bhatt/S4 discrepancies.",
         "Resolved in v2.0 Results & SI: disclosed all 3 non-final PDFs, recoded Candolfi to direct_steady_state_PPMS, added zT_RT to Table 2, and reconciled all 12 digitized anchors + Zhou/Deng/Bhatt/Fortulan Fig. 2c."),
    ]

    comments = []
    for cid, sev, title, needles, issue, resolution in items:
        pg, snip = find_page_and_quote(dst_pdf, needles)
        comments.append({
            "comment_id": cid,
            "severity": sev,
            "dismissed": False,
            "summary": f"[{cid}] {title}",
            "body_markdown": f"**Blind-Review Finding:** {issue}\n\n**Verified v2.0 Resolution:** {resolution}",
            "suggested_edit": resolution,
            "location": {
                "kind": "pdf",
                "page_number": pg,
                "quote": {"exact": snip or title},
            },
        })

    payload = {
        "schema_version": "1.0",
        "document": {
            "display_name": "NC_Submission_English_Complete.pdf (v2.0 — Post-Round-2 Revision)",
            "mime_type": "application/pdf",
        },
        "comments": comments,
    }
    (BUNDLE / "review_comments.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")

    # Synthesized report markdown for Deep Review viewer Report tab
    report_md = (
        "# Round-2 Blind Peer Review & Verified v2.0 Resolution Dashboard\n\n"
        "This interactive Deep Review viewer pairs the revised English *Nature Communications* submission "
        "(`NC_Submission_English_Complete.pdf`, 15 pages, 4,920 words, 6 print-spec 183 mm figures) with "
        "all 15 convergent CRITICAL/MAJOR findings from three mutually blind reviewers (Physics, Statistics, Scope) "
        "and their verified v2.0 resolutions.\n\n"
        "- **All 11 blocking defects (`R1-M1..M3`, `R2-M1..M6`, `R3-M1..M2`, `R3-M4`)**: RESOLVED & RE-VERIFIED.\n"
        "- **All 6 Main Figures**: 183 mm double-column print specs, `.svg`/`.pdf`/`600 dpi .tiff`/`.png`, 0 FAILs across all 4 `nature-figure` QA gates.\n"
        "- **Frozen Verbatim Reviews**: preserved unmodified in `Round2_Nature_Peer_Review_and_Forensic_Audit.pdf`.\n"
    )
    (BUNDLE / "review_report.md").write_text(report_md, encoding="utf-8")

    out_html = BUNDLE / "deep_review_comments.html"
    cmd = [sys.executable, str(BUILDER), "--input", str(BUNDLE), "--out", str(out_html)]
    subprocess.run(cmd, check=True)
    print(f"Built interactive Deep Review HTML viewer: {out_html} ({out_html.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
