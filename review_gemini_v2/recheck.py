"""Read-only checks of the Gemini v2 tables. Run from anywhere with the project venv."""
from pathlib import Path
from itertools import combinations

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "gemini_track/06_nc_audit_article/data"


def gain(log_values):
    return f"{np.expm1(log_values.mean()):+.2%}"


def compare_metrics(label, rows):
    cols = ["RT", "max", "avg"]
    print(label, len(rows), {c: gain(rows[c]) for c in cols})
    for a, b in combinations(cols, 2):
        test = wilcoxon(rows[a] - rows[b], alternative="two-sided", method="exact")
        print(f"  {a} vs {b}: W={test.statistic:g}, p={test.pvalue:.8f}")


def check_pairs(p):
    for m in ("RT", "max", "avg"):
        p[m] = np.log(p[f"zT_{m}_mod"] / p[f"zT_{m}_ctrl"])
    t = p[p.rigor_tier.str.startswith("Tier1")]
    checked = t[t.pair_physics_checked]
    print("Primary, Tier 1, checked Tier 1", len(p), len(t), len(checked))
    print("Peak gain, Tier 1 / checked / without P222",
          gain(t["max"]), gain(checked["max"]), gain(t.loc[t.paper_id != 222, "max"]))
    print("Thresholds alone, all primary", sum((p["max"] > np.log(1.20)) & (p.zT_max_ctrl >= 1)))
    for cut in (0.90, 1.00, 1.01, 1.05):
        eligible = checked[checked.zT_max_ctrl >= cut]
        winners = eligible[eligible["max"] > np.log(1.20)]
        print("Cutoff / pass / eligible", cut, len(winners), len(eligible))
        if cut == 1.00:
            gold = winners
    for name, x in [("All", p), ("Tier 1", t), ("Table 2", gold)]:
        gap = (x.T_max_mod - x.T_max_ctrl).abs()
        print(name, "peak gap >5K", sum(gap > 5), "/", len(x))
        if name == "Tier 1":
            print("Peak gap <=5K subset", gain(x.loc[gap <= 5, "max"]))
        if name == "Table 2":
            print(x[["pair_id", "T_max_ctrl", "T_max_mod", "T_RT_ctrl", "T_RT_mod"]].to_string(index=False))
    print("Cumulative gates from 4b to 11")
    r = p[(p["max"] > 0) & p.pair_physics_checked]
    print("4b", len(r))
    for gate, condition in [
        ("5", p.is_codirectional), ("6", p.is_single_factor),
        ("7", p["max"] > np.log(1.15)), ("8", p["max"] > np.log(1.20)),
        ("9", p.zT_max_ctrl >= 0.90), ("10", p.zT_max_ctrl >= 1),
        ("11", p.has_stability_aging | p.has_repro_stats),
    ]:
        r = r.loc[condition.reindex(r.index)]
        print(gate, len(r))
    shared = t.dropna(subset=["RT", "max", "avg"]).copy()
    print("Distinct average windows", shared.zT_avg_range.nunique())
    compare_metrics("As supplied", shared)
    compare_metrics("Omit P245 only", shared[shared.paper_id != 245])
    knots = pd.read_csv(DATA / "digitized_curves_dual_pass.csv")
    tong = knots[(knots.pair_id == "P250-01") & (knots.T_K == 300)].set_index("role").zT_consensus
    print("Tong: 300 K, digitized", tong.to_dict(), f"{tong['mod']/tong['ctrl']-1:+.2%}")
    shared.loc[shared.paper_id == 250, "RT"] = np.log(tong["mod"] / tong["ctrl"])
    compare_metrics("Substitute digitized Tong RT only", shared)
    anchors = pd.read_csv(DATA / "digitized_zTavg_anchors_all.csv")
    print("MAPE, all 12 supplied rows in percent", anchors.ape_pct.mean())
    qin = anchors[anchors.paper_id == 245].set_index("curve_role").zT_avg_digitized
    shared.loc[shared.paper_id == 245, "avg"] = np.log(qin["mod"] / qin["ctrl"])
    compare_metrics("Also substitute digitized Qin averages, 303-523 K", shared)


def check_lorenz(p):
    # Use the supplied SPB L values, but recompute the residuals and membership.
    x = p.dropna(subset=[f"{k}_{s}" for k in ("sigma", "kt", "S") for s in ("ctrl", "mod")]).copy()
    for side in ("ctrl", "mod"):
        x[side] = x[f"L_spb_{side}_1e8"] * x[f"sigma_{side}"] * x[f"T_RT_{side}"] * 1e-6
    c, m = x.kt_ctrl - x.ctrl, x.kt_mod - x["mod"]
    a = x[(c > 0) & (m > 0) & (m <= .85*c)].copy()
    print("Complete / SPB >=15%", len(x), len(a))
    print("Of those, missing a reported value", a.loc[a[["kL_rep_mod", "kL_rep_ctrl"]].isna().any(axis=1), "pair_id"].tolist())
    print("Of those, reported drop below 15%", a.loc[a.kL_rep_mod > .85*a.kL_rep_ctrl, "pair_id"].tolist())
    f = .7419
    for fc, fm in [(f, f), (1, f), (f, 1)]:
        ratio = (a.kt_mod - fm*a["mod"]) / (a.kt_ctrl - fc*a.ctrl)
        print("Scenario fc, fm / pass / increase", fc, fm, sum(ratio <= .85), sum(ratio > 1))
        if fc == fm:
            print((ratio <= .85).groupby(a.rigor_tier).agg(["sum", "size"]))
            strict = a.rigor_tier.str.startswith("Tier1") & a.T_RT_ctrl.between(295, 305) & a.T_RT_mod.between(295, 305)
            print("Tier 1 in RT window", sum((ratio <= .85) & strict), sum(strict))
            joint = strict & (ratio <= .85) & (a.zT_max_ctrl >= .90) & (a["max"] > np.log(1.20))
            joint &= a.has_direct_micro_spec & (a.has_repro_stats | a.has_stability_aging)
            print("Illustrative joint evidence filter", a.loc[joint, ["pair_id", "mechanism_family"]])


def check_sources():
    b = pd.read_csv(ROOT / "data/processed/papers.csv")
    first = pd.read_csv(ROOT / "data/interim/retrieved_papers_dedup.csv")
    paths = {ROOT / path for path in b.pdf_path.dropna()}
    files = set((ROOT / "data/raw/pdfs").glob("*.pdf"))
    print("Initial / current bibliographic counts / pre-2008", len(first), len(b), sum(b.pub_year < 2008))
    print("Added DOIs", sorted(set(b.doi) - set(first.doi)))
    print("PDF paths present / PDF files / extra", len(paths & files), len(files), [x.name for x in files - paths])
    acs = b[b.doi.str.startswith("10.1021/")]
    print("ACS linked / ACS total", acs.pdf_path.notna().sum(), len(acs))
    rows = pd.read_csv(DATA / "paired_measurements_verified.csv")
    L = rows.groupby("unique_sample_key").lorenz_val_1e8
    print("Repeated sample keys with different L", L.unique()[L.nunique() > 1].to_dict())


if __name__ == "__main__":
    pairs = pd.read_csv(DATA / "paired_meta_dataset_verified.csv")
    primary = pairs[pairs.is_primary_pair].copy()
    assert primary.paper_id.is_unique
    check_sources()
    check_pairs(primary)
    check_lorenz(primary)
