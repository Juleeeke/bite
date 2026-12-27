# Supplementary analysis and verification notes

## S1. Primary records and provenance

The [primary table](../03_reconstructed_database/v3_primary_master_53.csv) carries one pair per paper. Pair identifiers join the [endpoint table](../03_reconstructed_database/v3_paired_endpoints_136.csv) to the [field ledger](../03_reconstructed_database/v3_cell_level_provenance.csv). The ledger covers 106 primary endpoints and 13 properties each. Missing properties count as rows. The field called independent_verification stores the inherited v3 reading. It does not establish blinded dual extraction. Original values and units in this export may already be normalized by the extraction batches. Consult the batch source string and PDF before transcribing a source value.

The [conflict register](../03_reconstructed_database/conflict_register.csv) contains 55 flagged cells in 16 papers. Visual readings and calibrated extractions share a status and can be distinguished by extraction_method. Fifteen secondary pairs remain descriptive. Shared endpoints reuse primary sample IDs. Other secondary records include legacy readings or explicit overrides pending verification. Missing sample-specific properties were cleared to prevent accidental inheritance from the primary control.

## S2. Priority adjudications

| Record | Evidence and treatment |
|---|---|
| [P167](https://doi.org/10.1038/s41467-025-66578-y) | Use 294 K reconstructed zT of 0.760 and 0.662 only as derived values. Separate field data, thermal extrapolation and Landauer estimates. |
| [P250](https://doi.org/10.1021/acsami.2c17532) | The blue x = 0.08 trace gives about 1271 S/cm in Fig. 3a. Page 3 assigns 1627 S/cm to this composition, consistent instead with the purple x = 0.10 trace. Retain the discrepancy. Fig. 4c includes bipolar conductivity. |
| [P245](https://doi.org/10.1002/advs.202200432) | Keep four compositions distinct. The text and the δ = −0.03 curve disagree. The assignment in supplementary Fig. S6 remains to be checked. |
| [P159](https://doi.org/10.1038/s41467-025-62611-2) | BST-S and BST-10 exchange blue circles and magenta diamonds between Figs. 1g and 2. BST-1 retains red triangles. Use panel-specific legends. |
| [P248](https://doi.org/10.1021/acsami.1c23736) | Preserve the abstract versus Fig. 7b sample discrepancy. The legacy mean 0.724 cannot be recovered from the frozen nodes with the text anchor. For the control use (300, 1.02), (350, 0.9811), (400, 0.7875), (450, 0.4653), (500, 0.2098). Trapezoid area divided by 200 K gives 0.7122. |
| [P222](https://doi.org/10.1063/5.0235499) | Local preprint only. Thermal direction remains unspecified. Exclude the boundary control from own-peak analysis pending publisher-version review. |

[Curve integration outputs](../05_statistical_reanalysis/curve_integrals.csv) include both mean zT and the product of mean Z and mean temperature. [Treatment series](../03_reconstructed_database/v3_all_dose_series.csv) preserve the sampled variants.

## S3. Statistical interpretation

The [endpoint table](../05_statistical_reanalysis/endpoints_separated_summary.csv) distinguishes all Tier 1 peaks (19) from peaks with checkable room-temperature transport (18), peaks separated by at most 5 K (8) and the same papers as the matched analysis (16). Checkability at room temperature conveys no peak-specific validation. [Leave-one-out estimates](../05_statistical_reanalysis/primary_RT_leave_one_out.csv) address leverage. [Threshold grids](../05_statistical_reanalysis/threshold_baseline_sensitivity_grid.csv) separate eligibility, success and coverage. No cutoff is an experimentally established uncertainty floor.

The [paired tests](../05_statistical_reanalysis/three_metric_paired_tests.csv) use source readings, two curve replacements, exclusion of Qin and Lee, two legacy extensions and an expanded aligned-axis cohort. The extensions infer the P278 baseline from a stated percentage and reuse v2 controls for P202 and P252. They must remain sensitivity analyses. The [influence table](../05_statistical_reanalysis/three_metric_leave_one_out.csv) shows unadjusted paired P values. Window heterogeneity precludes interpreting these comparisons as measurements over one common temperature span.

## S4. Thermal and treatment scenarios

The [thermal table](../04_transport_physics_reassessment/lorenz_denominators_summary.csv) includes seven main sets and an additional direction-unspecified subset. With L in units of 10⁻⁸ V² K⁻², conductivity in S/cm and T in K, electronic conductivity in W/(m K) is 10⁻⁶ LσT. Both residuals must be positive. The restricted asymmetric set uses multipliers from 0.70 to 1.00, absolute difference at most 0.20 and a direction conditioned on the weighted mobility change. The [full grid](../04_transport_physics_reassessment/lorenz_scenario_E_asym_2d.csv) also retains contrary assumptions. The Monte Carlo model uses 5,000 draws per pair, log scales of 0.05 and 0.04 for total conductivity and the electronic term, within-pair correlation 0.60, and uniform multipliers coupled by a Gaussian copula with correlation 0.70. These are sensitivity parameters.

[Count reconciliation](../03_reconstructed_database/dose_count_reconciliation.csv) records nine series where listed samples require interpretation. Repeated directions, replicate specimens and additional references can inflate a raw row count. P038 Fig. 12 shows five Pb, six Co and two Fe variants. The three listed Fe samples include the control. The analytic expectation sums 1/(m + 1) across papers. The [simulation benchmark](../05_statistical_reanalysis/dose_mc_analytical_benchmark.csv) uses 50,000 draws per treatment count.

## S5. Evidence grading

The [paper matrix](../07_mechanism_evidence/paper_level_9criteria_matrix.csv) assesses control, direction, temperature, factor isolation, baseline, direct evidence, model sensitivity, stability or repetition, and alternative explanations. The strict joint indicator also requires gain above 15%. Mechanism labels come from the inherited taxonomy. The grading code allows Grade B for one strict study, two peak-sensitivity passes or two studies meeting all criteria except the stability requirement. Evidence from different papers cannot supply missing criteria for a single qualifying row.

## S6. Verification boundary

The [clean rebuild](../10_independent_final_audit/clean_rebuild.json) starts from the frozen extraction tables. It checks the analysis on the installed software environment. The [local PDF audit](../10_independent_final_audit/pdf_inventory.csv) checks identifiers and page counts, without certifying every measurement. P007 and P222 were matched by title. Neither has an embedded target DOI in extracted text. Final claim-level checks, independent human review and publication permissions are outstanding.
