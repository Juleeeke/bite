"""
Statistical analysis engine for Round 3 reconstruction (v3).

Strictly implements Phase 4 requirements:
  4.1 Separate four endpoints:
      - Primary: matched-temperature (295-305 K), co-directional zT gain
      - Secondary 1: own-peak zT gain (with explicit |Delta T_max| tracking)
      - Secondary 2: peak-temperature shift (Delta T_max)
      - Secondary 3: common-window integrated zT_avg gain (with dual-track conflict sensitivity)
  4.2 Strictly nested cumulative screening waterfall with programmatic assertion S(n+1) <= S(n),
      explicit included/excluded paper IDs, and simultaneous compound / eligible / threshold denominators.
  4.3 Joint sensitivity grid over gain thresholds (10%, 15%, 20%, 25%) x control cutoffs
      (0.85, 0.90, 0.95, 1.00, 1.01, 1.05).
  4.4 Three-metric paired tests (RT vs peak, RT vs avg, peak vs avg) with exact two-sided Wilcoxon,
      Holm-Bonferroni adjustment, effect sizes, BCa CIs, and complete leave-one-out sensitivity.
  4.5 Shared-control, correlated-error, real-dose-count Monte Carlo analytically verified against 1/(m+1),
      explicitly evaluating publication-bias non-identifiability.
  4.6 Paper-level transparent descriptive + BCa bootstrap inference plus explicit algebraic verification
      of equal-variance HKSJ == ordinary t-interval degeneration.
"""

from __future__ import annotations

from itertools import combinations
from typing import Callable, Dict, List, Tuple

import numpy as np
import pandas as pd
from scipy import stats


def pct_from_ln(x: float) -> float:
    return float(np.expm1(x) * 100.0) if np.isfinite(x) else np.nan


def bca_bootstrap_ci(
    vals: np.ndarray,
    stat_fn: Callable[[np.ndarray], float] = np.mean,
    n_resamples: int = 10000,
    alpha: float = 0.05,
    seed: int = 20260401,
) -> Tuple[float, float]:
    """Compute BCa (or fallback percentile if degenerate) bootstrap CI on 1D finite array."""
    arr = np.asarray(vals, dtype=float)
    arr = arr[np.isfinite(arr)]
    if len(arr) < 3 or np.std(arr, ddof=1) < 1e-12:
        return (np.nan, np.nan)
    rng = np.random.default_rng(seed)
    res = stats.bootstrap(
        (arr,),
        statistic=lambda x: stat_fn(x),
        n_resamples=n_resamples,
        confidence_level=1.0 - alpha,
        method="BCa",
        random_state=rng,
    )
    lo, hi = float(res.confidence_interval.low), float(res.confidence_interval.high)
    if not (np.isfinite(lo) and np.isfinite(hi)):
        res_p = stats.bootstrap(
            (arr,),
            statistic=lambda x: stat_fn(x),
            n_resamples=n_resamples,
            confidence_level=1.0 - alpha,
            method="percentile",
            random_state=np.random.default_rng(seed),
        )
        lo, hi = float(res_p.confidence_interval.low), float(res_p.confidence_interval.high)
    return lo, hi


def paper_level_summary(vals: pd.Series, label: str, seed: int = 20260401) -> Dict:
    """Transparent paper-level descriptive + t-CI + BCa bootstrap summary on log-ratios."""
    arr = vals.dropna().to_numpy(dtype=float)
    n = len(arr)
    if n == 0:
        return {"subset": label, "n": 0}
    mean_ln = float(np.mean(arr))
    med_ln = float(np.median(arr))
    q25_ln, q75_ln = float(np.percentile(arr, 25)), float(np.percentile(arr, 75))
    sd_ln = float(np.std(arr, ddof=1)) if n > 1 else np.nan
    se_ln = sd_ln / np.sqrt(n) if n > 1 else np.nan
    if n > 1 and np.isfinite(se_ln):
        tcrit = float(stats.t.ppf(0.975, df=n - 1))
        t_lo, t_hi = mean_ln - tcrit * se_ln, mean_ln + tcrit * se_ln
        t_p = float(stats.ttest_1samp(arr, 0.0).pvalue)
    else:
        t_lo = t_hi = t_p = np.nan
    if n >= 2 and np.any(np.abs(arr) > 1e-12):
        w_p = float(stats.wilcoxon(arr, alternative="two-sided", method="exact" if n <= 25 else "auto").pvalue)
    else:
        w_p = np.nan
    bca_lo, bca_hi = bca_bootstrap_ci(arr, stat_fn=np.mean, seed=seed)
    med_lo, med_hi = bca_bootstrap_ci(arr, stat_fn=np.median, seed=seed + 1)
    return {
        "subset": label,
        "n": n,
        "mean_lnR": mean_ln,
        "sd_lnR": sd_ln,
        "geom_mean_gain_pct": pct_from_ln(mean_ln),
        "t_ci95_lo_pct": pct_from_ln(t_lo),
        "t_ci95_hi_pct": pct_from_ln(t_hi),
        "t_p_vs_zero": t_p,
        "wilcoxon_p_vs_zero": w_p,
        "bca_mean_ci95_lo_pct": pct_from_ln(bca_lo),
        "bca_mean_ci95_hi_pct": pct_from_ln(bca_hi),
        "median_gain_pct": pct_from_ln(med_ln),
        "iqr_lo_pct": pct_from_ln(q25_ln),
        "iqr_hi_pct": pct_from_ln(q75_ln),
        "bca_med_ci95_lo_pct": pct_from_ln(med_lo),
        "bca_med_ci95_hi_pct": pct_from_ln(med_hi),
        "min_gain_pct": pct_from_ln(float(np.min(arr))),
        "max_gain_pct": pct_from_ln(float(np.max(arr))),
        "n_positive": int((arr > 0).sum()),
        "n_gt_15pct": int((arr > np.log(1.15)).sum()),
        "n_gt_20pct": int((arr > np.log(1.20)).sum()),
    }


def verify_equal_variance_hksj_identity(vals: np.ndarray, v_grid=(0.005, 0.01, 0.02, 0.05)) -> pd.DataFrame:
    """
    Algebraically verify Phase 4.6: when every study is assigned an equal variance v_i = v,
    unmodified HKSJ (Hartung-Knapp-Sidik-Jonkman) reduces identically to the ordinary
    unweighted one-sample t-interval regardless of v or tau^2.
    """
    arr = np.asarray(vals, dtype=float)
    arr = arr[np.isfinite(arr)]
    k = len(arr)
    mean_ord = float(np.mean(arr))
    s2 = float(np.var(arr, ddof=1))
    se_ord = float(np.sqrt(s2 / k))
    tcrit = float(stats.t.ppf(0.975, df=k - 1))
    lo_ord, hi_ord = mean_ord - tcrit * se_ord, mean_ord + tcrit * se_ord

    rows = []
    for v in v_grid:
        # Equal within-study variance -> fixed-effect weights w0 = 1/v
        Q = float(np.sum((arr - mean_ord) ** 2) / v)
        C = float((k - 1) / v)
        tau2_dl = max(0.0, (Q - (k - 1)) / C)
        w = np.full(k, 1.0 / (v + tau2_dl))
        mu_hat = float(np.sum(w * arr) / np.sum(w))
        q_hksj = float(np.sum(w * (arr - mu_hat) ** 2) / (k - 1))
        se_hksj = float(np.sqrt(q_hksj / np.sum(w)))
        lo_hksj, hi_hksj = mu_hat - tcrit * se_hksj, mu_hat + tcrit * se_hksj
        I2 = max(0.0, (Q - (k - 1)) / Q) * 100.0 if Q > 0 else 0.0
        rows.append({
            "assigned_v": v,
            "assigned_sd_lnR": float(np.sqrt(v)),
            "tau2_DL": tau2_dl,
            "I2_pct": I2,
            "mu_HKSJ": mu_hat,
            "se_HKSJ": se_hksj,
            "se_ordinary_t": se_ord,
            "abs_diff_lo": abs(lo_hksj - lo_ord),
            "abs_diff_hi": abs(hi_hksj - hi_ord),
            "exact_identity_holds": bool(abs(lo_hksj - lo_ord) < 1e-12 and abs(hi_hksj - hi_ord) < 1e-12),
        })
    return pd.DataFrame(rows)


def build_strictly_nested_waterfall(
    primary_df: pd.DataFrame,
    n_in_scope_total: int,
    endpoint: str = "RT",
) -> pd.DataFrame:
    """
    Build a strictly nested cumulative screening waterfall where S(n+1) is guaranteed
    to be a subset of S(n) via programmatic set-inclusion assertions.

    endpoint:
      - 'RT': Primary matched-temperature (295-305 K), co-directional endpoint
      - 'peak': Secondary own-peak endpoint (directly comparable to v2 waterfall audit)
    """
    df = primary_df.copy().set_index("paper_id", drop=False)
    all_paired_ids = set(df.index.tolist())

    if endpoint == "RT":
        ln_col = "lnR_zT_RT"
        ctrl_col = "zT_RT_ctrl"
        gates: List[Tuple[str, str, pd.Series]] = [
            ("G0_paired_in_scope", "Within-paper paired bulk p-type BST studies", pd.Series(True, index=df.index)),
            ("G1_has_matched_RT_295_305K", "Both control & modified measured at matched 295-305 K", df["rt_window_compliant"] & df[ln_col].notna()),
            ("G2_rt_algebraic_checked_pass", "RT algebraic self-consistency checkable & no hard fail", df["rt_algebraic_checked_no_fail"]),
            ("G3_strict_codirectional", "Explicitly disclosed co-directional electrical & thermal axes", df["is_codirectional"]),
            ("G4_single_factor", "Single-factor treatment (no co-varied synthesis route)", df["is_single_factor"]),
            ("G5_positive_gain", "Matched-RT zT gain > 0%", df[ln_col] > 0.0),
            ("G6_gain_gt_15pct", "Matched-RT zT gain > 15%", df[ln_col] > np.log(1.15)),
            ("G7_gain_gt_20pct", "Matched-RT zT gain > 20%", df[ln_col] > np.log(1.20)),
            ("G8_ctrl_ge_090", "Control zT_RT >= 0.90", df[ctrl_col] >= 0.90),
            ("G9_ctrl_ge_100", "Control zT_RT >= 1.00", df[ctrl_col] >= 1.00),
            ("G10_thermoelectric_repro_or_stab", "Thermoelectric repeatability or thermal-cycling stability reported", df["has_te_stability_or_repro"]),
        ]
    elif endpoint == "peak":
        ln_col = "lnR_zT_max"
        ctrl_col = "zT_max_ctrl"
        gates = [
            ("G0_paired_in_scope", "Within-paper paired bulk p-type BST studies", pd.Series(True, index=df.index)),
            ("G1_has_reported_peak_pair", "Both control & modified have reported peak zT (not boundary/missing)", df["has_valid_peak_pair"] & df[ln_col].notna()),
            ("G2_rt_algebraic_checked_no_fail", "RT transport algebraically checkable & no hard fail (note: NOT peak-T check)", df["rt_algebraic_checked_no_fail"]),
            ("G3_strict_codirectional", "Explicitly disclosed co-directional electrical & thermal axes", df["is_codirectional"]),
            ("G4_single_factor", "Single-factor treatment (no co-varied synthesis route)", df["is_single_factor"]),
            ("G5_positive_gain", "Own-peak zT gain > 0%", df[ln_col] > 0.0),
            ("G6_gain_gt_15pct", "Own-peak zT gain > 15%", df[ln_col] > np.log(1.15)),
            ("G7_gain_gt_20pct", "Own-peak zT gain > 20%", df[ln_col] > np.log(1.20)),
            ("G8_ctrl_ge_090", "Control zT_max >= 0.90", df[ctrl_col] >= 0.90),
            ("G9_ctrl_ge_100", "Control zT_max >= 1.00", df[ctrl_col] >= 1.00),
            ("G10_thermoelectric_repro_or_stab", "Thermoelectric repeatability or thermal-cycling stability reported", df["has_te_stability_or_repro"]),
        ]
    else:
        raise ValueError(f"Unknown endpoint: {endpoint}")

    rows = []
    # Top row: total in-scope bulk BST (including unpaired)
    rows.append({
        "endpoint": endpoint,
        "step_order": 0,
        "gate_id": "G_scope_total",
        "gate_description": "All in-scope bulk/composite p-type BST papers (2008-2026, paired + unpaired)",
        "numerator": n_in_scope_total,
        "denominator_prev": n_in_scope_total,
        "denominator_in_scope": n_in_scope_total,
        "pct_of_in_scope": 100.0,
        "n_excluded_at_step": 0,
        "included_paper_ids": "ALL_57_IN_SCOPE",
        "excluded_paper_ids": "",
        "exclusion_summary": "",
    })

    prev_set = all_paired_ids.copy()
    for idx, (gid, desc, cond) in enumerate(gates, start=1):
        passed_here = set(df.index[cond.fillna(False).astype(bool)].tolist())
        curr_set = prev_set & passed_here
        # STRICT NESTING ASSERTION: S(n+1) <= S(n)
        assert curr_set.issubset(prev_set), f"Nesting violation at {gid}!"
        excluded = sorted(prev_set - curr_set)
        included = sorted(curr_set)

        # Build concise exclusion reasons
        excl_details = []
        for pid in excluded:
            row = df.loc[pid]
            excl_details.append(f"P{int(pid):03d}({row['first_author']})")

        rows.append({
            "endpoint": endpoint,
            "step_order": idx,
            "gate_id": gid,
            "gate_description": desc,
            "numerator": len(included),
            "denominator_prev": len(prev_set) if idx > 1 else n_in_scope_total,
            "denominator_in_scope": n_in_scope_total,
            "pct_of_in_scope": round(100.0 * len(included) / n_in_scope_total, 2),
            "n_excluded_at_step": len(excluded) if idx > 1 else (n_in_scope_total - len(included)),
            "included_paper_ids": ";".join(f"P{int(x):03d}" for x in included),
            "excluded_paper_ids": ";".join(f"P{int(x):03d}" for x in excluded) if idx > 1 else "4_UNPAIRED_PAPERS",
            "exclusion_summary": ", ".join(excl_details) if idx > 1 else "P090,P199,P238,P261 (no within-paper control)",
        })
        prev_set = curr_set

    return pd.DataFrame(rows)


def build_threshold_baseline_grid(primary_df: pd.DataFrame) -> pd.DataFrame:
    """
    Phase 4.3: Joint sensitivity grid across gain thresholds (10%, 15%, 20%, 25%) and
    control baseline cutoffs (0.85, 0.90, 0.95, 1.00, 1.01, 1.05), reporting BOTH
    compound (x/57), eligible-strict (x/N_elig), and threshold-only (x/N_paired) rates,
    for both Primary RT (295-305 K) and Secondary Peak endpoints.
    """
    rows = []
    for ep, ln_col, ctrl_col, elig_mask in [
        (
            "RT_295_305K",
            "lnR_zT_RT",
            "zT_RT_ctrl",
            primary_df["rt_window_compliant"]
            & primary_df["rt_algebraic_checked_no_fail"]
            & primary_df["is_codirectional"]
            & primary_df["is_single_factor"]
            & primary_df["lnR_zT_RT"].notna(),
        ),
        (
            "Peak_ownT",
            "lnR_zT_max",
            "zT_max_ctrl",
            primary_df["has_valid_peak_pair"]
            & primary_df["rt_algebraic_checked_no_fail"]
            & primary_df["is_codirectional"]
            & primary_df["is_single_factor"]
            & primary_df["lnR_zT_max"].notna(),
        ),
    ]:
        strict_pool = primary_df[elig_mask].copy()
        all_pool = primary_df[primary_df[ln_col].notna() & primary_df[ctrl_col].notna()].copy()
        if ep == "RT_295_305K":
            all_pool = all_pool[all_pool["rt_window_compliant"]]
        else:
            all_pool = all_pool[all_pool["has_valid_peak_pair"]]

        for gain_pct in (10, 15, 20, 25):
            thresh_ln = np.log(1.0 + gain_pct / 100.0)
            for cut in (0.85, 0.90, 0.95, 1.00, 1.01, 1.05):
                elig_sub = strict_pool[strict_pool[ctrl_col] >= cut]
                win_strict = elig_sub[elig_sub[ln_col] > thresh_ln]

                all_elig = all_pool[all_pool[ctrl_col] >= cut]
                win_all = all_elig[all_elig[ln_col] > thresh_ln]

                rows.append({
                    "endpoint": ep,
                    "gain_threshold_pct": gain_pct,
                    "ctrl_baseline_cutoff": cut,
                    "strict_eligible_N": len(elig_sub),
                    "strict_pass_n": len(win_strict),
                    "strict_pass_rate_pct": round(100.0 * len(win_strict) / len(elig_sub), 1) if len(elig_sub) else np.nan,
                    "compound_of_57_pct": round(100.0 * len(win_strict) / 57.0, 1),
                    "all_paired_eligible_N": len(all_elig),
                    "all_paired_pass_n": len(win_all),
                    "all_paired_pass_rate_pct": round(100.0 * len(win_all) / len(all_elig), 1) if len(all_elig) else np.nan,
                    "strict_winning_ids": ";".join(f"P{int(x):03d}" for x in sorted(win_strict["paper_id"].tolist())),
                })
    return pd.DataFrame(rows)


def run_three_metric_paired_tests(
    subset_df: pd.DataFrame,
    scenario_label: str,
    seed: int = 20260405,
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Phase 4.4: Run paired exact two-sided Wilcoxon tests for all 3 pairs
    (RT vs peak, RT vs avg, peak vs avg) with Holm-Bonferroni correction,
    Hodges-Lehmann median difference, Cohen's dz, BCa 95% CIs, and full LOO table.
    """
    df = subset_df.dropna(subset=["lnR_zT_RT", "lnR_zT_max", "lnR_zT_avg"]).copy()
    n = len(df)
    pairs = [
        ("RT_vs_peak", "lnR_zT_RT", "lnR_zT_max"),
        ("RT_vs_avg", "lnR_zT_RT", "lnR_zT_avg"),
        ("peak_vs_avg", "lnR_zT_max", "lnR_zT_avg"),
    ]
    res_rows = []
    raw_pvals = []
    for name, c1, c2 in pairs:
        diff = (df[c2] - df[c1]).to_numpy(dtype=float)
        if n >= 2 and np.any(np.abs(diff) > 1e-12):
            w_res = stats.wilcoxon(diff, alternative="two-sided", method="exact")
            t_res = stats.ttest_rel(df[c2], df[c1])
            dz = float(np.mean(diff) / np.std(diff, ddof=1)) if np.std(diff, ddof=1) > 0 else np.nan
            # Hodges-Lehmann estimator (median of Walsh averages)
            walsh = [(diff[i] + diff[j]) / 2.0 for i in range(n) for j in range(i, n)]
            hl = float(np.median(walsh))
            ci_lo, ci_hi = bca_bootstrap_ci(diff, stat_fn=np.mean, seed=seed)
            pval = float(w_res.pvalue)
            wstat = float(w_res.statistic)
            t_p = float(t_res.pvalue)
        else:
            pval = wstat = t_p = dz = hl = ci_lo = ci_hi = np.nan
        raw_pvals.append(pval)
        res_rows.append({
            "scenario": scenario_label,
            "n_studies": n,
            "n_distinct_avg_windows": int(df["zT_avg_range"].nunique()),
            "comparison": name,
            "mean_c1_gain_pct": pct_from_ln(float(df[c1].mean())) if n else np.nan,
            "mean_c2_gain_pct": pct_from_ln(float(df[c2].mean())) if n else np.nan,
            "mean_diff_lnR": float(np.mean(diff)) if n else np.nan,
            "bca_diff_ci95_lo_lnR": ci_lo,
            "bca_diff_ci95_hi_lnR": ci_hi,
            "hodges_lehmann_lnR": hl,
            "cohens_dz": dz,
            "wilcoxon_W": wstat,
            "wilcoxon_p_exact_raw": pval,
            "paired_t_p": t_p,
        })

    # Holm-Bonferroni adjustment across the 3 pairwise comparisons
    res_df = pd.DataFrame(res_rows)
    valid_idx = res_df["wilcoxon_p_exact_raw"].notna()
    if valid_idx.any():
        p_arr = res_df.loc[valid_idx, "wilcoxon_p_exact_raw"].to_numpy()
        order = np.argsort(p_arr)
        m = len(p_arr)
        adj = np.empty(m)
        running_max = 0.0
        for rank, idx in enumerate(order):
            val = min(1.0, (m - rank) * p_arr[idx])
            running_max = max(running_max, val)
            adj[idx] = running_max
        res_df.loc[valid_idx, "wilcoxon_p_holm"] = adj
    else:
        res_df["wilcoxon_p_holm"] = np.nan

    # Complete Leave-One-Out (LOO) table
    loo_rows = []
    for _, drop_row in df.iterrows():
        pid = int(drop_row["paper_id"])
        sub = df[df["paper_id"] != pid]
        r_rt = pct_from_ln(float(sub["lnR_zT_RT"].mean()))
        r_pk = pct_from_ln(float(sub["lnR_zT_max"].mean()))
        r_av = pct_from_ln(float(sub["lnR_zT_avg"].mean()))
        p_rt_pk = float(stats.wilcoxon(sub["lnR_zT_max"] - sub["lnR_zT_RT"], alternative="two-sided", method="exact").pvalue) if len(sub) >= 2 else np.nan
        p_rt_av = float(stats.wilcoxon(sub["lnR_zT_avg"] - sub["lnR_zT_RT"], alternative="two-sided", method="exact").pvalue) if len(sub) >= 2 else np.nan
        p_pk_av = float(stats.wilcoxon(sub["lnR_zT_avg"] - sub["lnR_zT_max"], alternative="two-sided", method="exact").pvalue) if len(sub) >= 2 else np.nan
        loo_rows.append({
            "scenario": scenario_label,
            "omitted_paper_id": f"P{pid:03d}",
            "omitted_author": drop_row["first_author"],
            "n_remaining": len(sub),
            "RT_gain_pct": round(r_rt, 2),
            "peak_gain_pct": round(r_pk, 2),
            "avg_gain_pct": round(r_av, 2),
            "p_RT_vs_peak": p_rt_pk,
            "p_RT_vs_avg": p_rt_av,
            "p_peak_vs_avg": p_pk_av,
        })
    return res_df, pd.DataFrame(loo_rows)


def run_shared_control_dose_mc(
    dose_counts_m: np.ndarray,
    n_sims: int = 50000,
    seed: int = 20260409,
) -> Dict[str, pd.DataFrame]:
    """
    Phase 4.5: Reconstructed dose-selection & shared-control Monte Carlo.
    1. Analytical benchmark verification: under i.i.d. continuous zero-effect null with shared control,
       P(max_{j=1..m} ln(zT_j / zT_0) <= 0) = 1 / (m + 1) EXACTLY.
    2. Empirical real-m study-level simulation across correlated measurement errors,
       heterogeneous true effects, and unimodal vs monotonic dose-response shapes,
       demonstrating non-identifiability of publication bias from winning-dose signs alone.
    """
    rng = np.random.default_rng(seed)

    # Part 1: Analytical identity verification for m = 1..10
    bench_rows = []
    for m in range(1, 11):
        # Independent continuous N(0, 1) for control + m treatments (shared control!)
        draws = rng.normal(0.0, 1.0, size=(n_sims, m + 1))
        ctrl = draws[:, 0:1]
        trts = draws[:, 1:]
        max_lnR = np.max(trts - ctrl, axis=1)
        p_all_nonpos_mc = float((max_lnR <= 0.0).mean())
        p_all_nonpos_exact = 1.0 / (m + 1.0)
        # Also compare v2's WRONG independent-ratio model (0.5^m)
        bench_rows.append({
            "m_doses": m,
            "exact_shared_ctrl_P_nonpos": p_all_nonpos_exact,
            "mc_shared_ctrl_P_nonpos": p_all_nonpos_mc,
            "abs_error_vs_exact": abs(p_all_nonpos_mc - p_all_nonpos_exact),
            "v2_wrong_indep_P_nonpos_05m": 0.5 ** m,
            "expected_null_winner_gain_sigma011_pct": pct_from_ln(float(np.mean(max_lnR * 0.11 / np.sqrt(2.0)))),
        })
    bench_df = pd.DataFrame(bench_rows)

    # Part 2: Empirical real-m cohort simulation (N studies with actual extracted m_i)
    m_arr = np.asarray([int(x) for x in dose_counts_m if pd.notna(x) and int(x) >= 1], dtype=int)
    n_studies = len(m_arr)

    scenarios = [
        # (name, mu_true, tau_true, shape, sigma_meas, rho_shared_lab)
        ("S1_StrictNull_SharedCtrl_rho0", 0.00, 0.00, "flat", 0.078, 0.00),
        ("S2_StrictNull_SharedCtrl_rho05", 0.00, 0.00, "flat", 0.078, 0.50),
        ("S3_HeteroNull_tau010_rho03", 0.00, 0.10, "flat", 0.078, 0.30),
        ("S4_ModestTrue_mu008_unimodal", 0.08, 0.08, "unimodal", 0.078, 0.30),
        ("S5_ModerateTrue_mu015_unimodal", 0.15, 0.10, "unimodal", 0.078, 0.30),
        ("S6_StrongTrue_mu022_unimodal", 0.22, 0.10, "unimodal", 0.078, 0.30),
        ("S7_ModestTrue_mu010_monotonic", 0.10, 0.08, "monotonic", 0.078, 0.30),
    ]

    cohort_rows = []
    n_cohort_mc = 10000
    for sname, mu_t, tau_t, shape, sig_m, rho in scenarios:
        # Simulate n_cohort_mc cohorts of size n_studies using the exact empirical vector m_arr
        n_neg_per_cohort = np.zeros(n_cohort_mc, dtype=int)
        mean_win_lnR = np.zeros(n_cohort_mc, dtype=float)
        ctrl_gain_corrs = np.zeros(n_cohort_mc, dtype=float)

        # Common lab noise = sqrt(rho)*sig_m, sample-specific noise = sqrt(1-rho)*sig_m
        # Note: common lab additive log-error cancels in ln(zT_j / zT_0); independent sample error = sqrt(1-rho)*sig_m
        sig_indep = sig_m * np.sqrt(1.0 - rho)
        # True baseline variability across labs (e.g. sd ~ 0.18 in ln zT_ctrl)
        sig_base_true = 0.18

        all_ctrl_obs = np.empty((n_cohort_mc, n_studies))
        all_win_lnR = np.empty((n_cohort_mc, n_studies))

        for j, m_i in enumerate(m_arr):
            # True study-level baseline + study-level peak true effect
            base_true = rng.normal(0.0, sig_base_true, size=n_cohort_mc)
            theta_study = rng.normal(mu_t, tau_t, size=n_cohort_mc) if tau_t > 0 else np.full(n_cohort_mc, mu_t)
            # Dose profile across m_i doses
            if shape == "flat" or m_i == 1:
                prof = np.ones((1, m_i))
            elif shape == "unimodal":
                # Peak near middle dose, falling off at over-doping
                pos = np.linspace(0.0, 1.0, m_i)
                prof = (1.0 - 1.6 * (pos - 0.45) ** 2).reshape(1, m_i)
            elif shape == "monotonic":
                prof = np.linspace(0.4, 1.0, m_i).reshape(1, m_i)
            else:
                prof = np.ones((1, m_i))

            e_ctrl = rng.normal(0.0, sig_indep, size=n_cohort_mc)
            e_trts = rng.normal(0.0, sig_indep, size=(n_cohort_mc, m_i))
            obs_ctrl = base_true + e_ctrl
            obs_trts = base_true[:, None] + theta_study[:, None] * prof + e_trts
            obs_lnR = obs_trts - obs_ctrl[:, None]
            win_lnR = np.max(obs_lnR, axis=1)

            all_ctrl_obs[:, j] = obs_ctrl
            all_win_lnR[:, j] = win_lnR
            n_neg_per_cohort += (win_lnR <= 0.0).astype(int)

        mean_win_lnR = np.mean(all_win_lnR, axis=1)
        # Compute regression-to-the-mean spurious correlation between observed control and observed gain
        for c_idx in range(min(2000, n_cohort_mc)):
            ctrl_gain_corrs[c_idx] = np.corrcoef(all_ctrl_obs[c_idx], all_win_lnR[c_idx])[0, 1]

        cohort_rows.append({
            "scenario": sname,
            "n_studies": n_studies,
            "median_m_doses": float(np.median(m_arr)),
            "mean_m_doses": round(float(np.mean(m_arr)), 2),
            "mu_true_lnR": mu_t,
            "tau_true_lnR": tau_t,
            "dose_shape": shape,
            "sigma_meas_ln": sig_m,
            "rho_shared_lab": rho,
            "expected_nonpos_studies_mean": round(float(np.mean(n_neg_per_cohort)), 2),
            "expected_nonpos_studies_q05": int(np.percentile(n_neg_per_cohort, 5)),
            "expected_nonpos_studies_q95": int(np.percentile(n_neg_per_cohort, 95)),
            "P_le_1_nonpos_in_cohort": float((n_neg_per_cohort <= 1).mean()),
            "P_le_2_nonpos_in_cohort": float((n_neg_per_cohort <= 2).mean()),
            "P_le_3_nonpos_in_cohort": float((n_neg_per_cohort <= 3).mean()),
            "expected_winner_gain_pct": round(pct_from_ln(float(np.mean(mean_win_lnR))), 2),
            "spurious_ctrl_vs_gain_r_mean": round(float(np.mean(ctrl_gain_corrs[:2000])), 3),
        })

    return {
        "analytical_benchmark": bench_df,
        "empirical_m_cohort_mc": pd.DataFrame(cohort_rows),
    }
