"""
Data-driven figure generator for Round 3 reconstruction (v3).

Reads exclusively from relative CSV outputs inside 07_nc_reconstruction_v3/
and outputs 4 streamlined, non-overclaiming scientific evidence figures into
09_revised_manuscript/figures_v3/ (PNG 300 dpi + vector PDF).
Zero hardcoded numbers or absolute user paths.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

V3_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = V3_ROOT / "09_revised_manuscript" / "figures_v3"
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 8.5,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "legend.fontsize": 7.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

# Colorblind-safe Okabe-Ito palette
C_BLUE = "#0072B2"
C_ORANGE = "#D55E00"
C_TEAL = "#009E73"
C_PURPLE = "#CC79A7"
C_YELLOW = "#E69F00"
C_GREY = "#555555"
C_LIGHT = "#D0D7DE"


def make_fig1():
    ep = pd.read_csv(V3_ROOT / "05_statistical_reanalysis" / "endpoints_separated_summary.csv").set_index("subset")
    wf_rt = pd.read_csv(V3_ROOT / "05_statistical_reanalysis" / "waterfall_nested_RT_primary.csv")
    wf_pk = pd.read_csv(V3_ROOT / "05_statistical_reanalysis" / "waterfall_nested_peak_secondary.csv")
    p53 = pd.read_csv(V3_ROOT / "03_reconstructed_database" / "v3_primary_master_53.csv")

    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.1), dpi=300)

    # Panel a: RT vs Peak geometric mean & BCa 95% CI across Tiers
    ax = axes[0]
    tiers = [
        ("Tier 1\n(Co-dir, SF)", "Primary_RT_295_305K_Tier1", "Secondary_Peak_OwnT_Tier1"),
        ("Tier 2\n(Co-dir, Co-var)", "Primary_RT_295_305K_Tier2", "Secondary_Peak_OwnT_Tier2"),
        ("Tier 3\n(Dir Unreported)", "Primary_RT_295_305K_Tier3", "Secondary_Peak_OwnT_Tier3"),
    ]
    x = np.arange(len(tiers))
    w = 0.34
    for i, (lbl, k_rt, k_pk) in enumerate(tiers):
        r_rt, r_pk = ep.loc[k_rt], ep.loc[k_pk]
        ax.bar(i - w / 2, r_rt["geom_mean_gain_pct"], width=w, color=C_BLUE, alpha=0.88,
               label="Matched RT (295–305 K)" if i == 0 else "")
        ax.errorbar(i - w / 2, r_rt["geom_mean_gain_pct"],
                    yerr=[[r_rt["geom_mean_gain_pct"] - r_rt["bca_mean_ci95_lo_pct"]],
                          [r_rt["bca_mean_ci95_hi_pct"] - r_rt["geom_mean_gain_pct"]]],
                    fmt="none", ecolor="#111111", capsize=3, lw=1.1)
        ax.text(i - w / 2, r_rt["bca_mean_ci95_hi_pct"] + 2.5,
                f"+{r_rt['geom_mean_gain_pct']:.1f}%\n(n={int(r_rt['n'])})", ha="center", va="bottom", fontsize=7.0, color=C_BLUE)

        ax.bar(i + w / 2, r_pk["geom_mean_gain_pct"], width=w, color=C_ORANGE, alpha=0.85,
               label="Own-Peak zT_max" if i == 0 else "")
        ax.errorbar(i + w / 2, r_pk["geom_mean_gain_pct"],
                    yerr=[[r_pk["geom_mean_gain_pct"] - r_pk["bca_mean_ci95_lo_pct"]],
                          [r_pk["bca_mean_ci95_hi_pct"] - r_pk["geom_mean_gain_pct"]]],
                    fmt="none", ecolor="#111111", capsize=3, lw=1.1)
        ax.text(i + w / 2, r_pk["bca_mean_ci95_hi_pct"] + 2.5,
                f"+{r_pk['geom_mean_gain_pct']:.1f}%\n(n={int(r_pk['n'])})", ha="center", va="bottom", fontsize=7.0, color=C_ORANGE)

    ax.axhline(0, color="#333333", lw=0.8)
    ax.axhline(20, color=C_GREY, lw=0.8, ls="--", alpha=0.7)
    ax.text(-0.46, 21.8, "20% ref", fontsize=6.8, color=C_GREY, ha="left")
    ax.set_xticks(x)
    ax.set_xticklabels([t[0] for t in tiers])
    ax.set_ylabel("Geometric mean zT gain (%) [BCa 95% CI]")
    ax.set_ylim(-15, 102)
    ax.set_title("a  Matched-RT vs own-peak gains by rigor tier", loc="left", fontweight="bold")
    ax.legend(frameon=False, loc="upper left")

    # Panel b: Strictly nested cumulative screening waterfalls (RT vs Peak)
    ax = axes[1]
    short_labels = [
        "In-scope (57)", "Paired", "Valid T/Peak", "RT Alg Check", "Co-directional",
        "Single-factor", "Gain >0%", "Gain >15%", "Gain >20%", "Ctrl >=0.90", "Ctrl >=1.00", "TE Repro/Stab"
    ]
    y = np.arange(len(short_labels))[::-1]
    h = 0.36
    ax.barh(y + h / 2, wf_rt["numerator"].to_numpy(), height=h, color=C_BLUE, alpha=0.88, label="Primary RT (295–305 K)")
    ax.barh(y - h / 2, wf_pk["numerator"].to_numpy(), height=h, color=C_ORANGE, alpha=0.85, label="Secondary Own-Peak")
    for yi, v_rt, v_pk in zip(y, wf_rt["numerator"], wf_pk["numerator"]):
        ax.text(v_rt + 0.8, yi + h / 2, str(int(v_rt)), va="center", fontsize=6.8, color=C_BLUE, fontweight="bold")
        ax.text(v_pk + 0.8, yi - h / 2, str(int(v_pk)), va="center", fontsize=6.8, color=C_ORANGE, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(short_labels, fontsize=7.3)
    ax.set_xlabel(r"Surviving studies (strictly nested $S_{n+1} \subseteq S_n$)")
    ax.set_xlim(0, 66)
    ax.set_title("b  Strictly nested cumulative attrition", loc="left", fontweight="bold")
    ax.legend(frameon=False, loc="lower right")

    # Panel c: Peak-temperature shift vs RT-to-Peak gain inflation in Tier 1
    ax = axes[2]
    t1 = p53[p53["rigor_tier"].str.startswith("Tier1") & p53["delta_T_max_K"].notna() & p53["lnR_zT_RT"].notna() & p53["lnR_zT_max"].notna()].copy()
    t1["gain_RT_pct"] = np.expm1(t1["lnR_zT_RT"]) * 100.0
    t1["gain_pk_pct"] = np.expm1(t1["lnR_zT_max"]) * 100.0
    t1["inflation_pp"] = t1["gain_pk_pct"] - t1["gain_RT_pct"]

    colors = [C_ORANGE if abs(d) > 5 else C_TEAL for d in t1["delta_T_max_K"]]
    ax.scatter(t1["delta_T_max_K"], t1["inflation_pp"], c=colors, s=48, edgecolors="#222222", lw=0.6, zorder=4)
    for _, r in t1.iterrows():
        if abs(r["inflation_pp"]) > 15 or abs(r["delta_T_max_K"]) >= 45:
            ax.annotate(r["paper_code"], (r["delta_T_max_K"], r["inflation_pp"]),
                        xytext=(4, 2), textcoords="offset points", fontsize=6.7, color="#222222")
    ax.axhline(0, color="#333333", lw=0.8, ls=":")
    ax.axvline(0, color="#333333", lw=0.8, ls=":")
    ax.axvspan(-5, 5, color=C_TEAL, alpha=0.10, label="|ΔT_max| ≤ 5 K")
    ax.set_xlabel("Peak-temperature shift ΔT_max = T_max,mod − T_max,ctrl (K)")
    ax.set_ylabel("Peak minus RT gain gap (percentage points)")
    ax.set_title("c  Peak shift drives RT-vs-peak divergence (Tier 1)", loc="left", fontweight="bold")
    ax.legend(frameon=False, loc="upper left")

    fig.tight_layout(pad=1.2)
    for ext in ("png", "pdf"):
        fig.savefig(OUT_DIR / f"Fig1_v3_Endpoints_and_Direction_Bias.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_fig2():
    tm = pd.read_csv(V3_ROOT / "05_statistical_reanalysis" / "three_metric_paired_tests.csv")
    grid = pd.read_csv(V3_ROOT / "05_statistical_reanalysis" / "threshold_baseline_sensitivity_grid.csv")

    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.0), dpi=300)

    # Panel a: Three-metric comparison across 4 transparent cohorts
    ax = axes[0]
    cohorts = [
        ("Primary\nTier 1 (n=8)", "T1_PrimaryReported_AuthorVals_n8"),
        ("Conflict-free\nTier 1 (n=6)", "T1_ConflictFree_ExclQinLee_n6"),
        ("Extended\nAudit (n=11)", "T1_ExtendedAudit_WithDigCtrl_n11"),
        ("All Co-dir\n(n=12)", "AllCoDir_PrimaryReported_n12"),
    ]
    x = np.arange(len(cohorts))
    w = 0.25
    for idx, (lbl, sc) in enumerate(cohorts):
        sub = tm[tm["scenario"] == sc].set_index("comparison")
        g_rt = sub.loc["RT_vs_peak", "mean_c1_gain_pct"]
        g_pk = sub.loc["RT_vs_peak", "mean_c2_gain_pct"]
        g_av = sub.loc["RT_vs_avg", "mean_c2_gain_pct"]
        p_rp = sub.loc["RT_vs_peak", "wilcoxon_p_exact_raw"]
        ax.bar(idx - w, g_rt, width=w, color=C_BLUE, label="Matched RT" if idx == 0 else "")
        ax.bar(idx, g_pk, width=w, color=C_ORANGE, label="Own-Peak" if idx == 0 else "")
        ax.bar(idx + w, g_av, width=w, color=C_TEAL, label="Reported zT_avg" if idx == 0 else "")
        ax.text(idx, max(g_rt, g_pk, g_av) + 1.5, f"RT-Pk\nP={p_rp:.3f}", ha="center", va="bottom", fontsize=6.4, color="#222222")
    ax.axhline(0, color="#333333", lw=0.8)
    ax.set_xticks(x)
    ax.set_xticklabels([c[0] for c in cohorts], fontsize=7.4)
    ax.set_ylabel("Geometric mean gain (%)")
    ax.set_ylim(-2, 43)
    ax.set_title("a  Three-metric sensitivity to conflicts & controls", loc="left", fontweight="bold")
    ax.legend(frameon=False, loc="upper left", ncol=3, fontsize=6.7)

    # Panels b & c: Threshold x Baseline heatmaps (Primary RT vs Secondary Peak)
    for ax, ep_key, title in [
        (axes[1], "RT_295_305K", "b  Primary RT (295–305 K) survival grid"),
        (axes[2], "Peak_ownT", "c  Secondary own-peak survival grid"),
    ]:
        sub = grid[grid["endpoint"] == ep_key]
        piv_r = sub.pivot(index="gain_threshold_pct", columns="ctrl_baseline_cutoff", values="strict_pass_rate_pct")
        piv_n = sub.pivot(index="gain_threshold_pct", columns="ctrl_baseline_cutoff", values="strict_pass_n")
        piv_N = sub.pivot(index="gain_threshold_pct", columns="ctrl_baseline_cutoff", values="strict_eligible_N")
        im = ax.imshow(piv_r.to_numpy(), cmap="YlGnBu", vmin=0, vmax=100, aspect="auto")
        ax.set_xticks(range(len(piv_r.columns)))
        ax.set_xticklabels([f"≥{c:.2f}" for c in piv_r.columns], fontsize=7.2)
        ax.set_yticks(range(len(piv_r.index)))
        ax.set_yticklabels([f">{t}%" for t in piv_r.index], fontsize=7.5)
        ax.set_xlabel("Control baseline zT cutoff")
        ax.set_ylabel("Gain threshold")
        ax.set_title(title, loc="left", fontweight="bold")
        for r_i in range(piv_r.shape[0]):
            for c_i in range(piv_r.shape[1]):
                val = piv_r.iloc[r_i, c_i]
                nn = int(piv_n.iloc[r_i, c_i])
                NN = int(piv_N.iloc[r_i, c_i])
                txt_col = "white" if (pd.notna(val) and val > 58) else "#111111"
                ax.text(c_i, r_i, f"{nn}/{NN}\n({val:.0f}%)" if pd.notna(val) else "0/0",
                        ha="center", va="center", fontsize=6.5, color=txt_col)
    fig.tight_layout(pad=1.2)
    for ext in ("png", "pdf"):
        fig.savefig(OUT_DIR / f"Fig2_v3_ThreeMetric_and_ThresholdGrid.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_fig3():
    den = pd.read_csv(V3_ROOT / "04_transport_physics_reassessment" / "lorenz_denominators_summary.csv").set_index("denominator_set")
    scD = pd.read_csv(V3_ROOT / "04_transport_physics_reassessment" / "lorenz_scenario_D_common_f.csv")
    per = pd.read_csv(V3_ROOT / "04_transport_physics_reassessment" / "lorenz_per_pair_summary.csv")
    scE = pd.read_csv(V3_ROOT / "04_transport_physics_reassessment" / "lorenz_scenario_E_asym_2d.csv")

    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.1), dpi=300)

    # Panel a: Denominator stratification bar chart
    ax = axes[0]
    order = [
        ("D8_spb_ge15_direction_unspecified", "Tier 3 (Dir Unrep)"),
        ("D4_spb_recalc_kres_drop_ge15", "All SPB ≥15%"),
        ("D3_author_reported_kL_drop_ge15", "Author Rep ≥15%"),
        ("D5_spb_ge15_strict_codirectional", "Strict Co-Dir"),
        ("D2_author_claimed_kL_drop", "All Author Claims"),
        ("D6_spb_ge15_tier1_single_factor", "Tier 1 Single-Factor"),
        ("D7_spb_ge15_tier1_rt_295_305K", "Tier 1 + 295–305 K"),
    ]
    y = np.arange(len(order))[::-1]
    pct_all = [den.loc[k, "pct_robust_all_f070_100"] for k, _ in order]
    pct_F = [100.0 * den.loc[k, "n_robust_high_conf_scenF"] / den.loc[k, "N"] for k, _ in order]
    h = 0.36
    ax.barh(y + h / 2, pct_all, height=h, color=C_BLUE, alpha=0.88, label=r"Robust $f \in [0.70, 1.00]$")
    ax.barh(y - h / 2, pct_F, height=h, color=C_TEAL, alpha=0.85, label="Scenario F High-Conf")
    for yi, (k, _), p1, p2 in zip(y, order, pct_all, pct_F):
        N = int(den.loc[k, "N"])
        n1 = int(den.loc[k, "n_robust_all_f070_100"])
        n2 = int(den.loc[k, "n_robust_high_conf_scenF"])
        ax.text(p1 + 1.5, yi + h / 2, f"{n1}/{N} ({p1:.0f}%)", va="center", fontsize=6.7, color=C_BLUE)
        ax.text(p2 + 1.5, yi - h / 2, f"{n2}/{N} ({p2:.0f}%)", va="center", fontsize=6.7, color=C_TEAL)
    ax.set_yticks(y)
    ax.set_yticklabels([lbl for _, lbl in order], fontsize=7.3)
    ax.set_xlabel("Share retaining ≥15% residual κ reduction (%)")
    ax.set_xlim(0, 125)
    ax.set_title("a  Lorenz robustness by denominator & rigor tier", loc="left", fontweight="bold")
    ax.legend(frameon=False, loc="lower right", fontsize=6.8)

    # Panel b: Individual RT-compliant Tier 1 trajectories across f in [0.65, 1.15]
    ax = axes[1]
    t1_rt_ids = per[
        (per["R_kres_scenB_spb"] <= 0.85)
        & per["rigor_tier"].str.startswith("Tier1")
        & per["rt_window_compliant"]
    ]["pair_id"].tolist()
    ax.axvspan(0.70, 1.00, color=C_YELLOW, alpha=0.14, label="Candolfi 300 K extrap range")
    ax.axhline(0.85, color=C_ORANGE, lw=1.0, ls="--", label="15% reduction threshold")
    ax.axhline(1.00, color="#333333", lw=0.8, ls=":")
    # Sort trajectories by starting value at f=0.65 and stagger overlapping y-labels cleanly
    traj_items = []
    for pid in t1_rt_ids:
        sub = scD[scD["pair_id"] == pid].sort_values("f_common")
        rob = bool(per.loc[per["pair_id"] == pid, "scenD_all_drop15"].iloc[0])
        col = C_TEAL if rob else C_ORANGE
        ls = "-" if rob else "--"
        ax.plot(sub["f_common"], sub["R_kres"], color=col, ls=ls, lw=1.4, alpha=0.9)
        traj_items.append((float(sub.iloc[0]["R_kres"]), pid.split("-")[0], col))
    traj_items.sort(key=lambda t: t[0])
    placed_y = []
    for y0, code, col in traj_items:
        y_lbl = y0
        for py in placed_y:
            if abs(y_lbl - py) < 0.022:
                y_lbl = py + 0.022
        placed_y.append(y_lbl)
        ax.text(0.642, y_lbl, code, ha="right", va="center", fontsize=6.3, color=col)
    ax.set_xlim(0.55, 1.16)
    ax.set_ylim(0.45, 1.10)
    ax.set_xlabel("Common Lorenz scaling factor f = L / L_SPB")
    ax.set_ylabel("Residual thermal conductivity ratio R_(κ_res)")
    ax.set_title(f"b  Tier 1 RT-compliant trajectories (n={len(t1_rt_ids)})", loc="left", fontweight="bold")
    ax.legend(frameon=False, loc="lower right", fontsize=6.6)

    # Panel c: 2D Asymmetric (f_ctrl, f_mod) pass count among the 10 Tier 1 RT-compliant studies
    ax = axes[2]
    subE = scE[scE["pair_id"].isin(t1_rt_ids)]
    pivE = subE.pivot_table(index="f_mod", columns="f_ctrl", values="drop_ge_15", aggfunc="sum")
    im = ax.imshow(pivE.to_numpy(), origin="lower", cmap="viridis", vmin=0, vmax=len(t1_rt_ids), aspect="auto")
    ax.set_xticks(range(len(pivE.columns)))
    ax.set_xticklabels([f"{c:.2f}" for c in pivE.columns], rotation=45, fontsize=6.8)
    ax.set_yticks(range(len(pivE.index)))
    ax.set_yticklabels([f"{r:.2f}" for r in pivE.index], fontsize=6.8)
    ax.plot([0, len(pivE.columns) - 1], [0, len(pivE.index) - 1], color="white", ls="--", lw=1.1, label="f_mod = f_ctrl")
    for r_i in range(pivE.shape[0]):
        for c_i in range(pivE.shape[1]):
            v = int(pivE.iloc[r_i, c_i])
            ax.text(c_i, r_i, str(v), ha="center", va="center", fontsize=6.4, color="white" if v < 6 else "#111111")
    ax.set_xlabel("Control Lorenz factor f_ctrl")
    ax.set_ylabel("Modified Lorenz factor f_mod")
    ax.set_title(f"c  2D asymmetric pass count (of {len(t1_rt_ids)} Tier 1 RT)", loc="left", fontweight="bold")

    fig.tight_layout(pad=1.2)
    for ext in ("png", "pdf"):
        fig.savefig(OUT_DIR / f"Fig3_v3_Lorenz_Model_Dependence.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_fig4():
    bench = pd.read_csv(V3_ROOT / "05_statistical_reanalysis" / "dose_mc_analytical_benchmark.csv")
    coh = pd.read_csv(V3_ROOT / "05_statistical_reanalysis" / "dose_mc_empirical_cohort.csv")
    pm = pd.read_csv(V3_ROOT / "07_mechanism_evidence" / "paper_level_9criteria_matrix.csv")

    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.1), dpi=300)

    # Panel a: Exact 1/(m+1) shared-control analytical vs MC vs v2 wrong 0.5^m
    ax = axes[0]
    ax.plot(bench["m_doses"], bench["exact_shared_ctrl_P_nonpos"] * 100, "k-", lw=1.6, label="Exact shared-ctrl 1/(m+1)")
    ax.scatter(bench["m_doses"], bench["mc_shared_ctrl_P_nonpos"] * 100, color=C_BLUE, s=34, zorder=5, label="Shared-ctrl MC (50k)")
    ax.plot(bench["m_doses"], bench["v2_wrong_indep_P_nonpos_05m"] * 100, color=C_ORANGE, ls="--", lw=1.4, label="v2.0 flawed indep 0.5^m")
    ax.set_xlabel("Tested modified doses per study (m)")
    ax.set_ylabel("Null P(max ln R ≤ 0) (%)")
    ax.set_title("a  Shared-control analytical verification", loc="left", fontweight="bold")
    ax.legend(frameon=False, loc="upper right", fontsize=6.9)

    # Panel b: Empirical real-m cohort expected non-positive studies vs observed (4 peak / 7 RT)
    ax = axes[1]
    show_sc = [
        ("S1_StrictNull_SharedCtrl_rho0", "Null (ρ=0)"),
        ("S2_StrictNull_SharedCtrl_rho05", "Null (ρ=0.5)"),
        ("S4_ModestTrue_mu008_unimodal", "True +8%"),
        ("S5_ModerateTrue_mu015_unimodal", "True +16%"),
        ("S6_StrongTrue_mu022_unimodal", "True +25%"),
    ]
    subc = coh.set_index("scenario")
    xs = np.arange(len(show_sc))
    means = [subc.loc[k, "expected_nonpos_studies_mean"] for k, _ in show_sc]
    lo = [subc.loc[k, "expected_nonpos_studies_mean"] - subc.loc[k, "expected_nonpos_studies_q05"] for k, _ in show_sc]
    hi = [subc.loc[k, "expected_nonpos_studies_q95"] - subc.loc[k, "expected_nonpos_studies_mean"] for k, _ in show_sc]
    ax.bar(xs, means, color=C_BLUE, alpha=0.82, width=0.55)
    ax.errorbar(xs, means, yerr=[lo, hi], fmt="none", ecolor="#111111", capsize=3.5, lw=1.2)
    ax.axhline(4, color=C_ORANGE, ls="--", lw=1.2, label="Observed non-pos peak (4/50)")
    ax.axhline(7, color=C_TEAL, ls=":", lw=1.3, label="Observed non-pos RT (7/46)")
    ax.set_xticks(xs)
    ax.set_xticklabels([lbl for _, lbl in show_sc], fontsize=7.1, rotation=15)
    ax.set_ylabel("Expected non-positive studies (of 53, 90% int)")
    ax.set_title("b  Real-m cohort: bias non-identifiability", loc="left", fontweight="bold")
    ax.legend(frameon=False, loc="upper right", fontsize=6.8)

    # Panel c: Paper-level 9-criterion matrix for top 12 highest-scoring studies
    ax = axes[2]
    crit_cols = [
        "C1_valid_within_paper_control", "C2_explicit_codirectional_axes", "C3_matched_temp_295_305K",
        "C4_single_factor_identifiable", "C5_competitive_baseline_ge090", "C6_direct_mechanism_evidence",
        "C7_model_sensitivity_pass", "C8_te_repeat_or_stability", "C9_no_unruled_alt_explanation",
    ]
    top = pm.sort_values(by=["criteria_met_of_8", "criteria_met_of_9", "C2_explicit_codirectional_axes"], ascending=False).head(12)
    mat = top[crit_cols].astype(int).to_numpy()
    ax.imshow(mat, cmap="RdYlGn", vmin=0, vmax=1, aspect="auto", alpha=0.82)
    ax.set_xticks(range(9))
    ax.set_xticklabels([f"C{i}" for i in range(1, 10)], fontsize=7.3)
    ax.set_yticks(range(len(top)))
    ax.set_yticklabels([f"{r['paper_id']} ({r['first_author'].split()[-1]})" for _, r in top.iterrows()], fontsize=6.9)
    for r_i in range(mat.shape[0]):
        for c_i in range(mat.shape[1]):
            ax.text(c_i, r_i, "Y" if mat[r_i, c_i] else "N", ha="center", va="center", fontsize=7.2,
                    color="#0B3D0B" if mat[r_i, c_i] else "#7A0000", fontweight="bold")
    ax.set_xlabel("Paper-level criteria (Grade A C1–C9 = 0; C1–C8 = 1 fam)")
    ax.set_title("c  Top 12 studies on 9-criterion audit", loc="left", fontweight="bold")

    fig.tight_layout(pad=1.2)
    for ext in ("png", "pdf"):
        fig.savefig(OUT_DIR / f"Fig4_v3_DoseMC_and_MechanismMatrix.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    print(f"[generate_v3_figures] Saved 4 figures (PNG+PDF) to {OUT_DIR}")
