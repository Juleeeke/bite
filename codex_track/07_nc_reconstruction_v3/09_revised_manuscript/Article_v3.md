# Temperature matching changes the apparent gain in p-type bismuth antimony telluride

*Retrospective evidence audit | Working manuscript for internal verification*

## Abstract

A thermoelectric material can attain a higher peak figure of merit, zT, while performing worse at the temperature of interest. We examined 53 studies with within-paper controls in a locally available collection of bulk p-type Bi–Sb–Te materials. Sixteen studies supplied a nominally single-factor comparison with aligned electrical and thermal directions near 300 K. In these same studies the geometric mean gain was 11.8% at matched temperature (95% bias-corrected and accelerated bootstrap interval −6.2% to 23.1%) and 23.1% when each material was evaluated at its own peak (10.4% to 30.5%). Of nine eligible comparisons with control zT of at least 1.00 near 300 K, one exceeded a 20% gain. Both the endpoint and the choice of control therefore matter when interpreting an improvement. The estimates describe a selected corpus with unresolved source discrepancies and cannot establish device cooling performance.

## Results

### Which comparisons survive temperature matching?

The retrieval log contained 840 records, 677 after deduplication. Screening retained 297 records and three were added manually. Of 300 records, 123 were linked to local PDFs. One additional review outside this list was screened. Of 124 available texts, 71 reached eligibility assessment, 57 were in scope and 53 had a within-study comparator. Access was uneven across publishers. The 177 unlinked records included 35 marked open access. Absence of a local copy leaves eligibility uncertain.

Of the 53 paired studies, 46 had usable matched-temperature values. Forty-three passed the arithmetic screen allowing warnings, 24 also documented aligned transport directions and 16 also met the single-factor classification. Thirteen of these 16 gains were positive. The median was 11.3% (interquartile range 5.4–34.8%). Omitting each paper in turn gave geometric means from 9.8% to 17.8%. The upper end occurred on removal of [Qin et al.](https://doi.org/10.1002/advs.202200432), whose Te-deficient sample had a substantially lower zT than the control at 303.15 K. Removing both studies with arithmetic warnings gave 18.7% across 14 papers. Removing every study flagged for any source conflict gave 20.5% across 11. These exclusions change the study population and include conflicts in properties other than room-temperature zT.

Across all 19 Tier 1 comparisons with usable own-peak magnitudes the estimated gain was 20.3%. Ten of the 18 with both peak temperatures available differed by more than 5 K. P099 supplied peak magnitudes without the temperatures needed to classify the gap. Restriction to the same 16 studies as the primary analysis gave a peak gain of 23.1%. The intervals in Fig. 1 describe each estimate separately.

![Screening and endpoint sensitivity](figures/Fig1_endpoints.png)

**Fig. 1 | Endpoint choice and screening.** The two cumulative screens use the same room-temperature arithmetic check. This check cannot validate a measurement at a different peak temperature. The right panel shows paper-level bootstrap intervals. The all-Tier 1 peak estimate includes P099, which cannot pass the arithmetic step on the left.

### A strong baseline changes the denominator

Seven of 16 strict room-temperature comparisons exceeded a 20% gain. Requiring a baseline of at least 1.00 left one success among nine eligible studies (P001), equivalent to one of 57 studies in the in-scope collection. Raising the baseline to 1.05 left zero of five. At own peaks, eight of 13 eligible studies passed the 1.00 and 20% criteria and six also documented repeatability or stability. These cutoffs serve as sensitivity settings. They do not quantify within-study measurement error.

### Averaging introduces a second source of disagreement

Eight Tier 1 studies provided three paired metrics across six averaging windows. Exact two-sided signed-rank tests gave Holm-adjusted P values of 0.117 for matched versus peak, 0.156 for matched versus average and 0.313 for peak versus average. The average combines different windows and definitions. Its pooled value has no single operating range.

For Qin, the stated averages of 0.86 and 1.07 differed from integrals of 0.872 and 0.895 over 303.15–523.15 K. The selected modified curve peaked near 1.006. For [Lee et al.](https://doi.org/10.1021/acsami.1c23736), the 0.05 wt% Cu comparison gave bar heights of 1.008 and 1.183. The digitized curves gave mean zT values of 0.712 and 1.168 over 300–500 K. Using mean Z multiplied by mean temperature instead gave 0.772 and 1.187. The control at 300 K came from the text on page 8 because the pixel extraction missed that point. Replacing both papers’ reported averages with the curve means changed the adjusted peak-versus-average P value to 0.156. The conflicting assignments remain unresolved.

### Thermal residuals depend on the electronic model

We use the term residual for κ_tot − LσT. It may include bipolar transport. Of 51 comparisons with complete inputs, 28 showed a reduction of at least 15% under a single-parabolic-band (SPB) calculation. Only ten of the 28 also met Tier 1 and temperature requirements. Four of those ten retained that reduction at every shared multiplier from 0.70 through 1.00 in steps of 0.05. Varying the multipliers separately admitted a reversal in one of the ten under the mobility-based scenario restrictions. Those restrictions are modelling choices.

[Candolfi et al.](https://doi.org/10.1038/s41467-025-66578-y) separated contributions in a magnetic field over a low-temperature range. The room-temperature treatment relied on extrapolation and theory. The value near 1.25 × 10⁻⁸ V² K⁻² cannot calibrate a universal room-temperature multiplier. The reconstructed values at 294 K lie outside our primary window.

![Sensitivity to electronic subtraction and shared controls](figures/Fig2_sensitivity.png)

**Fig. 2 | Model and selection sensitivity.** Left, coloured bars indicate persistent reductions across the common multiplier grid. Grey bars give each denominator. The first four rows describe overlapping sets. Right, one control shared across m independent treatments produces dependent ratios, even when all m + 1 measurements are exchangeable under a continuous null.

## Discussion

The same papers yield different apparent improvements when the evaluation temperature changes. A report intended to guide material selection should identify the control, measurement axis, absolute temperature and treatment series alongside its peak. A separate device comparison needs information about contacts, geometry, current and operating conditions.

The maximum of several treatments is a selected observation. Under an exchangeable continuous null, the control ranks highest with probability 1/(m + 1). Across the recorded treatment counts this gives 12.88 expected nonpositive winners in 53 studies. Restricting P038 to the Fe series changes this to 13.15. Such examples depend on which variants were eligible to win. Publication bias cannot be identified from the observed winners alone.

No mechanism reached Grade A or B under the specified rubric. For example, P001 passed the strict gain and baseline screen while a carrier-density change remained an alternative explanation. A low grade locates missing or ambiguous evidence. It does not rule out the proposed mechanism. The mechanism taxonomy, incomplete retrieval and dependence on graph readings limit generalization.

## Methods

We analysed one selected pair per paper. Fifteen additional comparisons share samples or contain provisional data and were excluded from inference. The primary window required both temperatures within 295–305 K and a within-pair gap of at most 5 K. We screened for aligned electrical and thermal directions, a single changed factor and arithmetic consistency using available power-factor and zT inputs. Deviations exceeding 15% or negative SPB residuals triggered a hard exclusion from Tier 1. The arithmetic screen retained warnings separately. Own-peak ratios, peak-temperature shifts and source-window averages were evaluated separately.

We calculated 100 × (exp(mean(log(zT_modified / zT_control))) − 1) with equal study weights. Bootstrap intervals used 10,000 paper-level resamples. The intervals describe between-study sampling variation conditional on this corpus. They omit error in tracing curves and classifying samples. Three paired tests per scenario were adjusted together using Holm’s procedure. Equal assigned within-study variances reduce the implemented HKSJ interval to the ordinary t interval and offer no additional precision check.

The six thermal scenarios used paper-specific models, SPB estimates, a common absolute L, a common SPB multiplier, separate multipliers and correlated Monte Carlo perturbations. The evidence matrix assessed nine criteria within each paper. Grade A required two papers in the same mechanism category each meeting all nine criteria and exceeding 15% matched gain. The [supplement](Supplement_v3.md) records exclusions and analysis choices.

## Data and transparency

This reconstruction is retrospective. A public preregistration timestamp has not been established. AI-assisted extraction, code development and consistency checks require author review. The [source manifest](../08_reproducibility/01_data_source_manifest.csv), [study data](../03_reconstructed_database/v3_primary_master_53.csv), [bibliographic audit](../06_prisma_and_reference_audit/references_68_full_verified.csv) and [analysis entry point](../08_reproducibility/reproduce_all.py) accompany this draft. Source PDFs are held locally. Author details, declarations, data-release permissions and claim-level references remain subject to verification.
