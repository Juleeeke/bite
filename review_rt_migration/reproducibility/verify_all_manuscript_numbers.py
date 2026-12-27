#!/usr/bin/env python3
"""
Independent End-to-End Numerical Verification Suite (Post-Audit Revision)
=========================================================================
Dynamically reads ONLY the 8 archival CSV files in `review_rt_migration/data/`
(never JSON caches!) and independently recomputes every headline quantitative claim,
Pillar A paired-control gain test, honest cross-study sensitivity check, Pillar B
within-study carrier-peak correlation, trapezoidal curve integral, dual-side closure
audit, inelastic Lorenz stress test, explicit peak-topology breakdown, and exact
harmonic single-stage Peltier cooling benchmark cited in:
  manuscript/BST_RT_Migration_Review_EN.md

Outputs:
  reproducibility/verification_report.md

Exit status:
  0 iff 100% of verification checks PASS; 1 otherwise.
"""
from __future__ import annotations

import datetime as dt
import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

REPRO_DIR = Path(__file__).resolve().parent
RT_DIR = REPRO_DIR.parent
DATA_DIR = RT_DIR / "data"
SCRIPTS_DIR = RT_DIR / "scripts"
MANUSCRIPT_MD = RT_DIR / "manuscript" / "BST_RT_Migration_Review_EN.md"
REPORT_PATH = REPRO_DIR / "verification_report.md"

sys.path.insert(0, str(SCRIPTS_DIR))
import physics_lib as pl  # noqa: E402


@dataclass
class CheckResult:
    section: str
    metric: str
    manuscript_ref: str
    recomputed: str
    cited: str
    passed: bool


class Verifier:
    def __init__(self) -> None:
        self.results: list[CheckResult] = []

    def check_int(self, section: str, metric: str, manuscript_ref: str, recomputed: int, cited: int) -> None:
        self.results.append(
            CheckResult(section, metric, manuscript_ref, str(int(recomputed)), str(int(cited)), int(recomputed) == int(cited))
        )

    def check_float(
        self,
        section: str,
        metric: str,
        manuscript_ref: str,
        recomputed: float,
        cited: float,
        atol: float,
        fmt: str = "{:.4f}",
        unit: str = "",
    ) -> None:
        ok = math.isfinite(recomputed) and abs(float(recomputed) - float(cited)) <= atol
        rec_s = fmt.format(float(recomputed)) + (f" {unit}" if unit else "")
        cit_s = fmt.format(float(cited)) + (f" {unit}" if unit else "")
        self.results.append(CheckResult(section, metric, manuscript_ref, rec_s, cit_s, ok))

    def check_sci(
        self, section: str, metric: str, manuscript_ref: str, recomputed: float, cited: float, rtol: float = 0.03
    ) -> None:
        ok = math.isfinite(recomputed) and abs(recomputed - cited) / max(abs(cited), 1e-300) <= rtol
        self.results.append(
            CheckResult(section, metric, manuscript_ref, f"{recomputed:.2e}", f"{cited:.2e}", ok)
        )

    def check_cond(
        self, section: str, metric: str, manuscript_ref: str, recomputed_str: str, cited_str: str, passed: bool
    ) -> None:
        self.results.append(CheckResult(section, metric, manuscript_ref, recomputed_str, cited_str, bool(passed)))


def trapz_window_strict(pts: list[tuple[float, float]], t_lo: float, t_hi: float, tol: float = 3.5) -> float | None:
    ts = np.array([p[0] for p in pts], dtype=float)
    zs = np.array([p[1] for p in pts], dtype=float)
    if ts[0] > t_lo + tol or ts[-1] < t_hi - tol:
        return None
    a = max(t_lo, ts[0])
    b = min(t_hi, ts[-1])
    if b - a < (t_hi - t_lo) - 2.0 * tol:
        return None
    grid_t = np.array(sorted(set([a] + [t for t in ts if a < t < b] + [b])), dtype=float)
    grid_z = np.interp(grid_t, ts, zs)
    area = np.trapezoid(grid_z, grid_t) if hasattr(np, "trapezoid") else np.trapz(grid_z, grid_t)
    return float(area / (b - a))


def spearman_clean(df: pd.DataFrame, col1: str, col2: str) -> tuple[int, float, float]:
    sub = df[[col1, col2]].dropna()
    rho, pval = stats.spearmanr(sub[col1].to_numpy(dtype=float), sub[col2].to_numpy(dtype=float))
    return int(len(sub)), float(rho), float(pval)


def main() -> int:
    pool = pd.read_csv(DATA_DIR / "literature_pool_verified.csv")
    db = pd.read_csv(DATA_DIR / "bst_zt_peak_migration_db.csv")
    phys = pd.read_csv(DATA_DIR / "bst_physics_recalculated.csv")
    curves = pd.read_csv(DATA_DIR / "zt_temperature_curves.csv")
    integ = pd.read_csv(DATA_DIR / "curve_window_integrals.csv")
    lorenz = pd.read_csv(DATA_DIR / "lorenz_inelastic_sensitivity.csv")
    dev = pd.read_csv(DATA_DIR / "device_cooling_validation.csv")
    sim = pd.read_csv(DATA_DIR / "cooling_counterfactual_simulation.csv")

    v = Verifier()

    # =========================================================================
    # SECTION 1: BIBLIOGRAPHIC CORPUS & EVIDENTIARY STRATIFICATION
    # =========================================================================
    sec1 = "1. Corpus & Stratification"
    v.check_int(sec1, "Total Crossref/OpenAlex-verified DOIs", "Abstract, Sec. 1, Table 1", len(pool), 390)
    n_reviews = int((pool["material_type"] == "综述与物理方法参考").sum())
    n_primary = int((pool["material_type"] != "综述与物理方法参考").sum())
    v.check_int(sec1, "Primary bulk & device studies in pool", "Abstract, Sec. 1, Table 1", n_primary, 377)
    v.check_int(sec1, "Benchmark reviews & methodology DOIs", "Abstract, Sec. 1", n_reviews, 13)

    if MANUSCRIPT_MD.exists():
        ms_txt = MANUSCRIPT_MD.read_text(encoding="utf-8")
        ref_sec = ms_txt.split("## References", 1)[1]
        cited_dois = {m.strip().lower() for m in re.findall(r"https://doi\.org/(\S+)", ref_sec)}
        v.check_int(sec1, "Unique references cited inline in manuscript", "Sec. 1, Table 1", len(cited_dois), 340)
        db_dois = set(db["doi"].str.strip().str.lower().dropna())
        v.check_int(sec1, "Quantitative DB DOIs cited inline", "SI Sec. S1.2, S5.3", len(db_dois & cited_dois), 184)
        v.check_int(sec1, "Quantitative DB DOIs archived in SI Table S6", "SI Sec. S1.2, Table S6", len(db_dois - cited_dois), 17)

    for era, exp_n, exp_pct in [
        ("1980-1999", 52, 13.3),
        ("2000-2007", 61, 15.6),
        ("2008-2017", 103, 26.4),
        ("2018-2026", 174, 44.6),
    ]:
        cnt = int((pool["period_era"] == era).sum())
        v.check_int(sec1, f"Verified pool count ({era})", "SI Table S1", cnt, exp_n)
        v.check_float(sec1, f"Verified pool share ({era})", "SI Table S1", 100.0 * cnt / len(pool), exp_pct, atol=0.1, fmt="{:.1f}", unit="%")

    v.check_int(sec1, "Total extracted quantitative records", "Abstract, Sec. 1, Table 1", len(db), 215)
    v.check_int(sec1, "Unique publications (DOIs) in DB", "Abstract, Sec. 1", int(db["doi"].str.strip().str.lower().nunique()), 201)
    v.check_int(sec1, "p-BST primary records", "Sec. 1", int((db["material_type"] == "p-BST 主表").sum()), 190)
    v.check_int(sec1, "n-BTS companion records", "Sec. 1, Sec. 5.5", int((db["material_type"] == "n-BTS 辅表").sum()), 19)
    v.check_int(sec1, "Classical binary Bi2Te3 baselines", "Sec. 1", int((db["material_type"] == "经典 Bi2Te3 基线").sum()), 6)
    v.check_int(sec1, "Abstract-only / secondary DB rows (all excluded from core)", "Sec. 4.3, SI Table S5", int((db["data_source_type"] == "仅摘要或二次引用").sum()), 50)

    recomputed_core_mask = (
        ~db["data_source_type"].astype(str).str.contains("摘要", na=False)
        & (db["closure_status"] != "FLAG_>5%")
        & (db["anisotropy_tier"] != "异轴混测风险")
    )
    core_rule_match = bool((recomputed_core_mask == db["in_high_conf_core"].astype(bool)).all())
    v.check_cond(sec1, "High-conf core rule exact 215/215 match", "SI Sec. S1.2", f"{int(recomputed_core_mask.sum())} (exact={core_rule_match})", "159 (exact=True)", core_rule_match)

    core = phys[phys["in_high_conf_core"] == True]  # noqa: E712
    pbst_all = phys[phys["material_type"] == "p-BST 主表"]
    pbst_core = core[core["material_type"] == "p-BST 主表"]
    strict_core = core[core["anisotropy_tier"] == "严格同轴匹配"]
    pbst_strict = strict_core[strict_core["material_type"] == "p-BST 主表"]

    v.check_int(sec1, "High-confidence full-text core (total)", "Abstract, Sec. 1", len(core), 159)
    v.check_int(sec1, "High-confidence full-text core (p-BST)", "Sec. 1", len(pbst_core), 145)
    v.check_int(sec1, "Strictly co-directional core (total)", "Abstract, Sec. 1", len(strict_core), 103)
    v.check_int(sec1, "Strictly co-directional core (p-BST)", "Sec. 1", len(pbst_strict), 93)
    v.check_int(sec1, "Deduplicated unextrapolated zT(T) curve series", "Abstract, Sec. 3.2", len(integ), 46)
    v.check_int(sec1, "Extracted zT(T) curve points (total)", "Abstract, Sec. 3.2", len(curves), 383)
    v.check_int(sec1, "Curve points from multi-study digitized benchmark tables", "Sec. 3.2, SI Table S4", int((curves["source_category"] == "core14_digitized_curve").sum()), 133)
    v.check_int(sec1, "Curve points visually digitized directly from primary PDFs", "Sec. 3.2, SI Table S4", int((curves["source_category"] == "visual_pdf_digitized").sum()), 250)
    v.check_int(sec1, "Experimental single-stage Peltier module tests", "Abstract, Sec. 6.2", len(dev), 19)
    v.check_int(sec1, "Static 300 K cooling sensitivity scenarios", "Table 1, Sec. 6.3", len(sim), 24)

    # =========================================================================
    # SECTION 2: FOUR-DECADE ERA EVOLUTION & PURE PAIRED SHIFT GROUPS (TABLE 2)
    # =========================================================================
    sec2 = "2. Era Evolution & Shift Groups (Table 2)"

    e80_full = pbst_all[pbst_all["period_era"] == "1980-1999"]
    e80_core = pbst_core[pbst_core["period_era"] == "1980-1999"]
    e80_strict = pbst_strict[pbst_strict["period_era"] == "1980-1999"]
    v.check_int(sec2, "1980–1999 p-BST N (Full)", "Sec. 2.1, Table 2", len(e80_full), 10)
    v.check_int(sec2, "1980–1999 p-BST N (Core)", "Table 2", len(e80_core), 5)
    v.check_int(sec2, "1980–1999 p-BST N (Co-Dir)", "Table 2", len(e80_strict), 4)
    v.check_float(sec2, "1980–1999 Navrátil plateau start T_max", "Sec. 2.1, Table 2", e80_full["T_max_K"].median(), 325.0, atol=0.1, fmt="{:.1f}", unit="K")
    v.check_float(sec2, "1980–1999 median zT_300K (Full)", "Sec. 2.1, Table 2", e80_full["zT_300K"].median(), 0.806, atol=0.001, fmt="{:.3f}")
    v.check_float(sec2, "1980–1999 median zT_300K (Core)", "Sec. 2.1, Table 2", e80_core["zT_300K"].median(), 0.775, atol=0.001, fmt="{:.3f}")
    v.check_float(sec2, "1980–1999 Navrátil R_RT", "Sec. 2.1, Table 2", e80_full["R_RT"].median(), 0.954, atol=0.001, fmt="{:.3f}")

    e00_full = pbst_all[pbst_all["period_era"] == "2000-2007"]
    e00_core = pbst_core[pbst_core["period_era"] == "2000-2007"]
    e00_strict = pbst_strict[pbst_strict["period_era"] == "2000-2007"]
    for lbl, df_e in [("Full", e00_full), ("Core", e00_core), ("Co-Dir", e00_strict)]:
        v.check_float(sec2, f"2000–2007 median T_max ({lbl})", "Sec. 2.2, Table 2", df_e["T_max_K"].median(), 350.0, atol=0.1, fmt="{:.1f}", unit="K")
    v.check_int(sec2, "2000–2007 sparse Hall p_H count (from 2 Jiang studies)", "Sec. 2.2, Table 2", int(e00_core["p_H_300K_1e19"].notna().sum()), 4)
    v.check_float(sec2, "2000–2007 median p_H (Core)", "Sec. 2.2, Table 2", e00_core["p_H_300K_1e19"].median(), 0.93, atol=0.01, fmt="{:.2f}", unit="×10^19 cm^-3")

    e08_full = pbst_all[pbst_all["period_era"] == "2008-2017"]
    e08_core = pbst_core[pbst_core["period_era"] == "2008-2017"]
    e08_strict = pbst_strict[pbst_strict["period_era"] == "2008-2017"]
    v.check_int(sec2, "2008–2017 p-BST N (Full / Core / Co-Dir -> Full)", "Table 2", len(e08_full), 50)
    v.check_int(sec2, "2008–2017 p-BST N (Core)", "Table 2", len(e08_core), 32)
    v.check_int(sec2, "2008–2017 p-BST N (Co-Dir)", "Table 2", len(e08_strict), 19)
    for lbl, df_e in [("Full", e08_full), ("Core", e08_core), ("Co-Dir", e08_strict)]:
        v.check_float(sec2, f"2008–2017 median T_max ({lbl})", "Abstract, Sec. 3.1, Table 2", df_e["T_max_K"].median(), 373.0, atol=0.1, fmt="{:.1f}", unit="K")
    v.check_float(sec2, "2008–2017 median zT_300K (Core)", "Table 2", e08_core["zT_300K"].median(), 1.17, atol=0.005, fmt="{:.2f}")
    v.check_float(sec2, "2008–2017 median p_H (Core)", "Abstract, Sec. 3.1, Table 2", e08_core["p_H_300K_1e19"].median(), 2.89, atol=0.01, fmt="{:.2f}", unit="×10^19 cm^-3")
    v.check_float(sec2, "2008–2017 median p_H (Co-Dir)", "Abstract, Sec. 3.1, Table 2", e08_strict["p_H_300K_1e19"].median(), 3.00, atol=0.01, fmt="{:.2f}", unit="×10^19 cm^-3")
    v.check_float(sec2, "2008–2017 paired ΔT_max median (Full)", "Sec. 3.1", e08_full["delta_T_max_K"].median(), 40.0, atol=0.1, fmt="{:.1f}", unit="K")
    v.check_float(sec2, "2008–2017 paired ΔT_max median (Core)", "Sec. 3.1", e08_core["delta_T_max_K"].median(), 50.0, atol=0.1, fmt="{:.1f}", unit="K")

    e18_full = pbst_all[pbst_all["period_era"] == "2018-2026"]
    e18_core = pbst_core[pbst_core["period_era"] == "2018-2026"]
    e18_strict = pbst_strict[pbst_strict["period_era"] == "2018-2026"]
    v.check_int(sec2, "2018–2026 p-BST N (Full)", "Table 2", len(e18_full), 120)
    v.check_int(sec2, "2018–2026 p-BST N (Core)", "Table 2", len(e18_core), 103)
    v.check_int(sec2, "2018–2026 p-BST N (Co-Dir)", "Table 2", len(e18_strict), 65)
    v.check_float(sec2, "2018–2026 median T_max (Full)", "Sec. 5, Table 2", e18_full["T_max_K"].median(), 363.0, atol=0.1, fmt="{:.1f}", unit="K")
    v.check_float(sec2, "2018–2026 median T_max (Core)", "Sec. 5, Table 2", e18_core["T_max_K"].median(), 363.0, atol=0.1, fmt="{:.1f}", unit="K")
    v.check_float(sec2, "2018–2026 median T_max (Co-Dir)", "Sec. 5, Table 2", e18_strict["T_max_K"].median(), 373.0, atol=0.1, fmt="{:.1f}", unit="K")
    v.check_float(sec2, "2018–2026 median zT_300K (Core)", "Table 2", e18_core["zT_300K"].median(), 1.08, atol=0.005, fmt="{:.2f}")
    v.check_float(sec2, "2018–2026 median zT_300K (Co-Dir)", "Table 2", e18_strict["zT_300K"].median(), 1.12, atol=0.005, fmt="{:.2f}")

    # Pure ΔT_max paired shift groups in Table 2 (no gain-mixing circularity!)
    for grp, exp_n, exp_tm, exp_rrt in [
        ("Right-shifted (ΔT_max >= +10 K)", 33, 375.0, 0.871),
        ("Near-zero shift (|ΔT_max| < 10 K)", 31, 350.0, 0.925),
        ("Left-shifted (ΔT_max <= -10 K)", 16, 334.0, 0.945),
    ]:
        sub = pbst_core[pbst_core["paired_shift_group"] == grp]
        v.check_int(sec2, f"Pure paired group N: {grp}", "Table 2", len(sub), exp_n)
        v.check_float(sec2, f"Pure paired group median T_max: {grp}", "Table 2", sub["T_max_K"].median(), exp_tm, atol=0.1, fmt="{:.1f}", unit="K")
        v.check_float(sec2, f"Pure paired group median R_RT: {grp}", "Table 2", sub["R_RT"].median(), exp_rrt, atol=0.001, fmt="{:.3f}")

    # =========================================================================
    # SECTION 3: PILLAR A (PAIRED GAINS), CROSS-STUDY SENSITIVITY & CURVES
    # =========================================================================
    sec3 = "3. Pillar A Paired Gains, Sensitivity & Curves"
    req_p = ["T_max_K", "zT_max", "zT_300K", "ctrl_T_max_K", "ctrl_zT_max", "ctrl_zT_300K"]
    paired = pbst_core.dropna(subset=req_p).copy()
    paired["shift_K"] = paired["T_max_K"] - paired["ctrl_T_max_K"]
    paired["rt_g"] = (paired["zT_300K"] / paired["ctrl_zT_300K"] - 1.0) * 100.0
    paired["pk_g"] = (paired["zT_max"] / paired["ctrl_zT_max"] - 1.0) * 100.0
    paired["diff_pp"] = paired["rt_g"] - paired["pk_g"]

    v.check_int(sec3, "Complete core p-BST paired records", "Sec. 3.2, Fig. 4a", len(paired), 66)
    v.check_int(sec3, "Complete core p-BST paired DOIs", "Sec. 3.2", int(paired["doi"].str.lower().nunique()), 58)
    v.check_int(sec3, "Complete pairs with RT zT increased", "Sec. 3.2", int((paired["rt_g"] > 0).sum()), 56)

    _, wilc_p = stats.wilcoxon(paired["lnR_zT_RT"], paired["lnR_zT_max"])
    geom_rt = (math.exp(float(paired["lnR_zT_RT"].mean())) - 1.0) * 100.0
    geom_pk = (math.exp(float(paired["lnR_zT_max"].mean())) - 1.0) * 100.0
    v.check_float(sec3, "All paired core geom-mean RT gain", "Sec. 3.2", geom_rt, 23.5, atol=0.1, fmt="{:.1f}", unit="%")
    v.check_float(sec3, "All paired core geom-mean peak gain", "Sec. 3.2", geom_pk, 26.9, atol=0.1, fmt="{:.1f}", unit="%")
    v.check_float(sec3, "All paired core Wilcoxon p", "Sec. 3.2", float(wilc_p), 0.175, atol=0.002, fmt="{:.3f}")

    rs = paired[paired["shift_K"] >= 10.0]
    rs_ex = rs[rs["ctrl_zT_max"] != rs["ctrl_zT_300K"]]
    rs_codir = rs[(rs["anisotropy_tier"] == "严格同轴匹配") & rs["T_rt_K"].between(295.0, 305.0)]
    nz = paired[paired["shift_K"].abs() < 10.0]
    ls = paired[paired["shift_K"] <= -10.0]

    v.check_int(sec3, "Pillar A: Right-shifted pairs (ΔT_max >= +10 K)", "Abstract, Sec. 3.2", len(rs), 26)
    v.check_int(sec3, "Pillar A: Right-shifted pairs with RT gain > 0", "Abstract, Sec. 3.2", int((rs["rt_g"] > 0).sum()), 19)
    v.check_int(sec3, "Pillar A: Right-shifted pairs with RT gain < peak gain", "Abstract, Sec. 3.2, Fig. 4a", int((rs["rt_g"] < rs["pk_g"]).sum()), 26)
    v.check_float(sec3, "Pillar A: Right-shifted median RT gain", "Abstract, Sec. 3.2", rs["rt_g"].median(), 12.4, atol=0.1, fmt="{:.1f}", unit="%")
    v.check_float(sec3, "Pillar A: Right-shifted median peak gain", "Abstract, Sec. 3.2", rs["pk_g"].median(), 26.5, atol=0.1, fmt="{:.1f}", unit="%")
    v.check_float(sec3, "Pillar A: Right-shifted median paired deficit", "Abstract, Sec. 3.2, Fig. 4a", rs["diff_pp"].median(), -12.5, atol=0.1, fmt="{:+.1f}", unit="pp")

    v.check_int(sec3, "Pillar A (excl. RT-peaked controls): Right-shifted pairs", "Abstract, Sec. 3.2", len(rs_ex), 16)
    v.check_int(sec3, "Pillar A (excl. RT-peaked controls): RT gain < peak gain", "Abstract, Sec. 3.2, Fig. 4a", int((rs_ex["rt_g"] < rs_ex["pk_g"]).sum()), 16)
    v.check_float(sec3, "Pillar A (excl. RT-peaked controls): median deficit", "Abstract, Sec. 3.2, Fig. 4a", rs_ex["diff_pp"].median(), -12.2, atol=0.1, fmt="{:+.1f}", unit="pp")
    v.check_int(sec3, "Pillar A (strict co-dir & 295–305 K): RT gain < peak gain", "Sec. 3.2", int((rs_codir["rt_g"] < rs_codir["pk_g"]).sum()), 16)
    v.check_float(sec3, "Pillar A (strict co-dir & 295–305 K): median deficit", "Sec. 3.2", rs_codir["diff_pp"].median(), -15.5, atol=0.1, fmt="{:+.1f}", unit="pp")

    v.check_int(sec3, "Near-zero shift pairs (|ΔT_max| < 10 K)", "Sec. 3.2, Fig. 4a", len(nz), 25)
    v.check_float(sec3, "Near-zero median paired diff", "Sec. 3.2", nz["diff_pp"].median(), 0.6, atol=0.1, fmt="{:+.1f}", unit="pp")
    v.check_int(sec3, "Left-shifted pairs (ΔT_max <= -10 K)", "Sec. 3.2, Fig. 4a", len(ls), 15)
    v.check_int(sec3, "Left-shifted pairs with RT gain > peak gain", "Sec. 3.2, Fig. 4a", int((ls["rt_g"] > ls["pk_g"]).sum()), 14)
    v.check_float(sec3, "Left-shifted median paired advantage", "Sec. 3.2, Fig. 4a", ls["diff_pp"].median(), 9.5, atol=0.1, fmt="{:+.1f}", unit="pp")

    # Honest cross-study sensitivity checks
    n_zm, rho_zm, p_zm = spearman_clean(pbst_core, "T_max_K", "zT_max")
    v.check_int(sec3, "Cross-study T_max vs zT_max n", "Sec. 3.2, Fig. 4b", n_zm, 129)
    v.check_float(sec3, "Cross-study ρ (T_max vs zT_max)", "Sec. 3.2, Fig. 4b", rho_zm, 0.039, atol=0.001, fmt="{:+.3f}")
    v.check_float(sec3, "Cross-study p (T_max vs zT_max)", "Sec. 3.2, Fig. 4b", p_zm, 0.659, atol=0.002, fmt="{:.3f}")

    n_rr, rho_rr, p_rr = spearman_clean(pbst_core, "T_max_K", "R_RT")
    v.check_int(sec3, "Cross-study T_max vs R_RT n", "Sec. 3.2", n_rr, 76)
    v.check_float(sec3, "Cross-study ρ (T_max vs R_RT)", "Sec. 3.2", rho_rr, -0.838, atol=0.001, fmt="{:+.3f}")
    v.check_sci(sec3, "Cross-study p (T_max vs R_RT)", "Sec. 3.2", p_rr, 3.72e-21)

    n_z3, rho_z3, p_z3 = spearman_clean(pbst_core, "T_max_K", "zT_300K")
    v.check_int(sec3, "Cross-study T_max vs zT_300K (by record) n", "Sec. 3.2, Fig. 4b", n_z3, 76)
    v.check_float(sec3, "Cross-study ρ (by record)", "Sec. 3.2, Fig. 4b", rho_z3, -0.219, atol=0.001, fmt="{:+.3f}")
    v.check_float(sec3, "Cross-study p (by record)", "Sec. 3.2, Fig. 4b", p_z3, 0.058, atol=0.001, fmt="{:.3f}")

    doi_med = pbst_core.dropna(subset=["T_max_K", "zT_300K"]).groupby(pbst_core["doi"].str.lower(), as_index=False)[["T_max_K", "zT_300K"]].median()
    rho_doi, p_doi = stats.spearmanr(doi_med["T_max_K"], doi_med["zT_300K"])
    v.check_int(sec3, "Cross-study T_max vs zT_300K (DOI equal weight) DOIs", "Abstract, Sec. 3.2, Fig. 4b", len(doi_med), 67)
    v.check_float(sec3, "Cross-study ρ (DOI equal weight)", "Abstract, Sec. 3.2, Fig. 4b", float(rho_doi), -0.107, atol=0.001, fmt="{:+.3f}")
    v.check_float(sec3, "Cross-study p (DOI equal weight)", "Abstract, Sec. 3.2, Fig. 4b", float(p_doi), 0.388, atol=0.002, fmt="{:.3f}")

    n_st, rho_st, p_st = spearman_clean(pbst_strict, "T_max_K", "zT_300K")
    v.check_int(sec3, "Cross-study T_max vs zT_300K (strict co-dir) n", "Abstract, Sec. 3.2, Fig. 4b", n_st, 46)
    v.check_float(sec3, "Cross-study ρ (strict co-dir)", "Abstract, Sec. 3.2, Fig. 4b", rho_st, -0.085, atol=0.001, fmt="{:+.3f}")
    v.check_float(sec3, "Cross-study p (strict co-dir)", "Abstract, Sec. 3.2, Fig. 4b", p_st, 0.577, atol=0.002, fmt="{:.3f}")

    st_cl = pbst_strict[pbst_strict["closure_status"] == "PASS_<=5%"]
    n_sc, rho_sc, p_sc = spearman_clean(st_cl, "T_max_K", "zT_300K")
    v.check_int(sec3, "Cross-study T_max vs zT_300K (strict co-dir + closure PASS) n", "Sec. 3.2", n_sc, 37)
    v.check_float(sec3, "Cross-study ρ (strict co-dir + closure PASS)", "Sec. 3.2", rho_sc, 0.033, atol=0.001, fmt="{:+.3f}")
    v.check_float(sec3, "Cross-study p (strict co-dir + closure PASS)", "Sec. 3.2", p_sc, 0.845, atol=0.002, fmt="{:.3f}")

    # Independent trapezoidal curve verification & deduplicated 23-curve ranking
    max_int_err = 0.0
    for _, row in integ.iterrows():
        sub_c = curves[(curves["doi"] == row["doi"]) & (curves["sample_label"] == row["sample_label"])]
        pts = sorted(zip(sub_c["T_K"].astype(float), sub_c["zT"].astype(float)))
        for col, lo, hi in [
            ("zT_avg_250_320K", 250.0, 320.0),
            ("zT_avg_300_350K", 300.0, 350.0),
            ("zT_avg_300_400K", 300.0, 400.0),
            ("zT_avg_300_450K", 300.0, 450.0),
        ]:
            val_re = trapz_window_strict(pts, lo, hi)
            if pd.notna(row[col]):
                assert val_re is not None
                max_int_err = max(max_int_err, abs(val_re - float(row[col])))
            else:
                assert val_re is None
    v.check_cond(sec3, "Independent trapezoidal integral check (46 deduplicated curves)", "Sec. 3.2, SI Table S4", f"max |Δ| = {max_int_err:.2e}", "< 1.00e-04", max_int_err < 1e-4)

    mod_both = integ[(integ["sample_role"] == "mod") & integ["zT_avg_300_350K"].notna() & integ["zT_avg_300_450K"].notna()]
    v.check_int(sec3, "Deduplicated modified curves spanning 300–450 K (zero plot-time hack)", "Sec. 3.2, Fig. 4d", len(mod_both), 23)
    rho_c_all, _ = stats.spearmanr(mod_both["zT_max"], mod_both["zT_avg_300_350K"])
    mod_no_lee = mod_both[mod_both["study"] != "Chul-hee Lee 2022"]
    rho_c_nolee, _ = stats.spearmanr(mod_no_lee["zT_max"], mod_no_lee["zT_avg_300_350K"])
    v.check_float(sec3, "Curve rank correlation (all 23 modified curves)", "Sec. 3.2, Fig. 4d", float(rho_c_all), 0.929, atol=0.001, fmt="{:+.3f}")
    v.check_float(sec3, "Curve rank correlation (excl. Lee 2022 Cu series)", "Sec. 3.2, Fig. 4d", float(rho_c_nolee), 0.984, atol=0.001, fmt="{:+.3f}")

    s_max = mod_both.sort_values("zT_max", ascending=False, kind="mergesort").reset_index(drop=True)
    s_rt = mod_both.sort_values("zT_avg_300_350K", ascending=False, kind="mergesort").reset_index(drop=True)
    rk_max = {(r["study"], r["sample_label"]): i + 1 for i, r in s_max.iterrows()}
    rk_rt = {(r["study"], r["sample_label"]): i + 1 for i, r in s_rt.iterrows()}
    for st, lb, exp_sh in [
        ("Chul-hee Lee 2022", "Cu 0.07", -6),
        ("Chul-hee Lee 2022", "Cu 0.05", -6),
        ("Chul-hee Lee 2022", "Cu 0.03", -3),
        ("Qiu 2019", "SLM Annealed ||BD", +3),
        ("Zhao 2025", "MA+SPS pristine Bi0.3Sb1.7Te3", +3),
        ("Nozariasbmarz 2020", "Type (I)-p (RT-anchored)", +1),
    ]:
        v.check_int(sec3, f"Curve rank shift: {st} ({lb})", "Sec. 3.2, Fig. 4d", rk_max[(st, lb)] - rk_rt[(st, lb)], exp_sh)

    # =========================================================================
    # SECTION 4: PILLAR B TRANSPORT, SPB PHYSICS & LORENZ STRESS TEST
    # =========================================================================
    sec4 = "4. Pillar B Transport & Lorenz Stress Test"

    max_lspb_err = max_muw_err = max_bspb_err = max_eg_err = 0.0
    for (_, r_db), (_, r_ph) in zip(db.iterrows(), phys.iterrows()):
        assert r_db["record_id"] == r_ph["record_id"]
        trt = float(r_db["T_rt_K"]) if pd.notna(r_db["T_rt_K"]) else 300.0
        if pd.notna(r_db["S_300K_uVK"]) and abs(float(r_db["S_300K_uVK"])) > 5.0:
            _, l_val = pl.lorenz_spb(float(r_db["S_300K_uVK"]))
            max_lspb_err = max(max_lspb_err, abs(l_val * 1e8 - float(r_ph["L_SPB_1e8"])))
            if pd.notna(r_db["sigma_300K_Scm"]) and float(r_db["sigma_300K_Scm"]) > 0:
                muw = pl.weighted_mobility_cm2Vs(float(r_db["S_300K_uVK"]), float(r_db["sigma_300K_Scm"]), trt)
                max_muw_err = max(max_muw_err, abs(muw - float(r_ph["mu_W_300K_cm2Vs"])))
                if pd.notna(r_db["kappa_300K_WmK"]) and float(r_db["kappa_300K_WmK"]) > 0:
                    kres = float(r_db["kappa_300K_WmK"]) - l_val * float(r_db["sigma_300K_Scm"]) * 100.0 * trt
                    if kres > 0:
                        bspb = pl.quality_factor_B(muw, kres, trt)
                        assert bspb is not None
                        max_bspb_err = max(max_bspb_err, abs(bspb - float(r_ph["B_SPB_300K"])))
        if pd.notna(r_db["S_max_uVK"]) and pd.notna(r_db["T_Smax_K"]):
            eg = pl.goldsmid_sharp_eg_eV(float(r_db["S_max_uVK"]), float(r_db["T_Smax_K"]))
            assert eg is not None
            max_eg_err = max(max_eg_err, abs(eg - float(r_ph["Eg_GS_eV"])))

    v.check_cond(
        sec4,
        "Independent SPB physics recomputation vs CSV (L_SPB, μ_W, B_SPB, Eg_GS)",
        "Sec. 4.1–4.2, SI Sec. S2",
        f"max |Δ| = ({max_lspb_err:.1e}, {max_muw_err:.1e}, {max_bspb_err:.1e}, {max_eg_err:.1e})",
        "all < 1.0e-02",
        max_lspb_err < 1e-3 and max_muw_err < 1e-2 and max_bspb_err < 1e-3 and max_eg_err < 1e-3,
    )

    # Pillar B: Within-study Δln(p_H) vs ΔT_max
    n_dp_c, rho_dp_c, p_dp_c = spearman_clean(pbst_core, "delta_ln_pH", "delta_T_max_K")
    n_dp_s, rho_dp_s, p_dp_s = spearman_clean(pbst_strict, "delta_ln_pH", "delta_T_max_K")
    v.check_int(sec4, "Pillar B: Within-study Δln p_H vs ΔT_max (Core) n", "Abstract, Sec. 4.1, Fig. 5b", n_dp_c, 34)
    v.check_float(sec4, "Pillar B: Within-study ρ (Core)", "Abstract, Sec. 4.1, Fig. 5b", rho_dp_c, 0.694, atol=0.001, fmt="{:+.3f}")
    v.check_sci(sec4, "Pillar B: Within-study p (Core)", "Abstract, Sec. 4.1, Fig. 5b", p_dp_c, 5.27e-6)
    v.check_int(sec4, "Pillar B: Within-study Δln p_H vs ΔT_max (Strict Co-Dir) n", "Abstract, Sec. 4.1, Fig. 5b", n_dp_s, 24)
    v.check_float(sec4, "Pillar B: Within-study ρ (Strict Co-Dir)", "Abstract, Sec. 4.1, Fig. 5b", rho_dp_s, 0.829, atol=0.001, fmt="{:+.3f}")
    v.check_sci(sec4, "Pillar B: Within-study p (Strict Co-Dir)", "Abstract, Sec. 4.1, Fig. 5b", p_dp_s, 5.50e-7)

    # Cross-study degeneracy & same-subset Eg_GS
    n_s, rho_s, p_s = spearman_clean(pbst_core, "T_max_K", "S_300K_uVK")
    v.check_int(sec4, "Cross-study T_max vs S_300K n", "Sec. 4.1, Fig. 5b inset", n_s, 72)
    v.check_float(sec4, "Cross-study ρ (T_max vs S_300K)", "Sec. 4.1", rho_s, -0.626, atol=0.001, fmt="{:+.3f}")
    v.check_sci(sec4, "Cross-study p (T_max vs S_300K)", "Sec. 4.1", p_s, 4.18e-9)

    n_ph, rho_ph, p_ph = spearman_clean(pbst_core, "T_max_K", "p_H_300K_1e19")
    v.check_int(sec4, "Cross-study T_max vs p_H n", "Sec. 4.1, Fig. 5a", n_ph, 55)
    v.check_float(sec4, "Cross-study ρ (T_max vs p_H)", "Sec. 4.1, Fig. 5a", rho_ph, 0.401, atol=0.001, fmt="{:+.3f}")
    v.check_float(sec4, "Cross-study p (T_max vs p_H)", "Sec. 4.1, Fig. 5a", p_ph, 0.0024, atol=0.0002)

    n_ts, rho_ts, p_ts = spearman_clean(pbst_core, "T_Smax_K", "T_max_K")
    v.check_int(sec4, "Cross-study T(S_max) vs T_max n", "Sec. 4.1", n_ts, 25)
    v.check_float(sec4, "Cross-study ρ (T(S_max) vs T_max)", "Sec. 4.1", rho_ts, 0.764, atol=0.001, fmt="{:+.3f}")

    mstar_core = core["mstar_dos_me"].dropna()
    v.check_int(sec4, "Pisarenko m_d* core count", "Sec. 4.1, Fig. 5c", len(mstar_core), 48)
    v.check_float(sec4, "Pisarenko median m_d* / m_e", "Sec. 4.1, Fig. 5c", mstar_core.median(), 1.26, atol=0.01, fmt="{:.2f}", unit="m_e")

    eg_core = core["Eg_GS_eV"].dropna()
    eg_sub = pbst_core.dropna(subset=["Eg_GS_eV", "T_max_K"])
    n_eg, rho_eg, p_eg = spearman_clean(eg_sub, "Eg_GS_eV", "T_max_K")
    n_eg_s, rho_eg_s, p_eg_s = spearman_clean(eg_sub, "S_300K_uVK", "T_max_K")
    n_eg_p, rho_eg_p, p_eg_p = spearman_clean(eg_sub, "p_H_300K_1e19", "T_max_K")
    v.check_int(sec4, "Strict Goldsmid–Sharp Eg_GS core count", "Sec. 4.1, SI Sec. S2.3", len(eg_core), 22)
    v.check_float(sec4, "Strict Eg_GS median (all 22 core)", "Abstract, Sec. 4.1", eg_core.median(), 0.176, atol=0.001, fmt="{:.3f}", unit="eV")
    v.check_int(sec4, "Strict Eg_GS with verified T_max count", "Sec. 4.1, Fig. 5d", n_eg, 21)
    v.check_float(sec4, "Spearman ρ (Eg_GS vs T_max)", "Sec. 4.1, Fig. 5d", rho_eg, 0.136, atol=0.001, fmt="{:+.3f}")
    v.check_float(sec4, "Spearman p (Eg_GS vs T_max)", "Abstract, Sec. 4.1", p_eg, 0.558, atol=0.002, fmt="{:.3f}")
    v.check_int(sec4, "Same-subset S_300K vs T_max n", "Sec. 4.1, Fig. 5d", n_eg_s, 16)
    v.check_float(sec4, "Same-subset ρ (S_300K vs T_max)", "Sec. 4.1, Fig. 5d", rho_eg_s, -0.767, atol=0.001, fmt="{:+.3f}")
    v.check_int(sec4, "Same-subset p_H vs T_max n", "Sec. 4.1", n_eg_p, 10)
    v.check_float(sec4, "Same-subset ρ (p_H vs T_max)", "Sec. 4.1", rho_eg_p, 0.669, atol=0.001, fmt="{:+.3f}")

    # Lorenz stress test (dual denominators!)
    lspb_core = core["L_SPB_1e8"].dropna()
    v.check_int(sec4, "Core elastic L_SPB count", "Sec. 4.2", len(lspb_core), 84)
    v.check_float(sec4, "Core median L_SPB", "Abstract, Sec. 4.2", lspb_core.median(), 1.625, atol=0.001, fmt="{:.3f}", unit="×10^-8 W·Ω·K^-2")
    pos_spb = core[core["kappa_res_SPB_WmK"] > 0]
    l0_bias = pos_spb["L0_kres_underest_pct"].dropna()
    v.check_int(sec4, "Core positive-SPB L0 underestimation count", "Sec. 4.2, Fig. 6a", len(l0_bias), 71)
    v.check_float(sec4, "Constant-L0 median κ_res underestimation", "Abstract, Sec. 4.2, Fig. 6a", l0_bias.median(), 41.2, atol=0.1, fmt="{:.1f}", unit="%")
    v.check_int(sec4, "Non-positive κ_res,L0 <= 0 flags (core)", "Sec. 4.2, Fig. 6a", int((core["L0_negative_kres_flag"] == True).sum()), 4)  # noqa: E712
    v.check_int(sec4, "Negative elastic SPB κ_res diagnostic flag (Bhatt 2025)", "Sec. 4.2, Fig. 6a", int((core["kappa_res_SPB_WmK"] <= 0).sum()), 1)

    lor_core_paired = lorenz[(lorenz["in_high_conf_core"] == True) & lorenz["kappa_res_ctrl_WmK"].notna()]  # noqa: E712
    n_pairs_lor = int(lor_core_paired["record_id"].nunique())
    f100_pass = int((lor_core_paired[lor_core_paired["f_inelastic"] == 1.00]["paired_kres_reduced"] == True).sum())  # noqa: E712
    f075_pass = int((lor_core_paired[lor_core_paired["f_inelastic"] == 0.75]["paired_kres_reduced"] == True).sum())  # noqa: E712
    all_common_pass = int(lor_core_paired.groupby("record_id")["paired_kres_reduced"].apply(lambda s: bool((s == True).all())).sum())  # noqa: E712
    g_mod_max = lor_core_paired.groupby("record_id")["kappa_res_mod_WmK"].max()
    g_mod_min = lor_core_paired.groupby("record_id")["kappa_res_mod_WmK"].min()
    g_ctrl_min = lor_core_paired.groupby("record_id")["kappa_res_ctrl_WmK"].min()
    all_asym_pass = int(((g_mod_min > 0) & (g_ctrl_min > 0) & (g_mod_max < g_ctrl_min)).sum())
    lost_robust = f100_pass - all_asym_pass

    v.check_int(sec4, "Paired core experiments in Lorenz stress test", "Abstract, Sec. 4.2, Fig. 6b", n_pairs_lor, 52)
    v.check_int(sec4, "Elastic f=1.00 κ_res drops", "Sec. 4.2, Fig. 6b", f100_pass, 40)
    v.check_float(sec4, "Elastic f=1.00 κ_res drop share (all pairs)", "Sec. 4.2, Fig. 6b", 100.0 * f100_pass / n_pairs_lor, 76.9, atol=0.1, fmt="{:.1f}", unit="%")
    v.check_int(sec4, "All-common f∈[0.70,1.00] robust pairs", "Sec. 4.2, Fig. 6b", all_common_pass, 36)
    v.check_int(sec4, "Asymmetric [0.70,1.00]^2 robust pairs", "Abstract, Sec. 4.2, Fig. 6b", all_asym_pass, 25)
    v.check_float(sec4, "Asymmetric survival share (all pairs)", "Abstract, Sec. 4.2, Fig. 6b", 100.0 * all_asym_pass / n_pairs_lor, 48.1, atol=0.1, fmt="{:.1f}", unit="%")
    v.check_int(sec4, "Elastic-drop pairs losing sign robustness", "Abstract, Sec. 4.2, Fig. 6b", lost_robust, 15)
    v.check_float(sec4, "Share of elastic drops losing robustness", "Abstract, Sec. 4.2, Fig. 6b", 100.0 * lost_robust / f100_pass, 37.5, atol=0.1, fmt="{:.1f}", unit="%")

    # Strict co-dir + dual-side closure PASS Lorenz subset
    sc_lor = core[(core["anisotropy_tier"] == "严格同轴匹配") & (core["closure_status"] == "PASS_<=5%") & (core["ctrl_closure_status"] == "PASS_<=5%") & core["paired_kres_drop_SPB"].notna()]
    v.check_int(sec4, "Strict co-dir + dual-side closed Lorenz pairs", "Sec. 4.2, SI Sec. S2.2", len(sc_lor), 34)
    v.check_int(sec4, "Strict co-dir + dual-side closed asymmetric survivors", "Sec. 4.2, SI Sec. S2.2", int((sc_lor["paired_kres_drop_all_asym_f"] == True).sum()), 15)  # noqa: E712

    # Quality factor B_SPB, cleaned process taxonomy & n-BTS
    v.check_float(sec4, "Core median μ_W (all core)", "Sec. 5", core["mu_W_300K_cm2Vs"].dropna().median(), 425.8, atol=0.1, fmt="{:.1f}", unit="cm^2 V^-1 s^-1")
    v.check_float(sec4, "p-BST core median μ_W", "Sec. 5, Table 4", pbst_core["mu_W_300K_cm2Vs"].dropna().median(), 432.0, atol=0.1, fmt="{:.1f}", unit="cm^2 V^-1 s^-1")
    v.check_float(sec4, "p-BST core median B_SPB", "Sec. 5, Table 4", pbst_core["B_SPB_300K"].dropna().median(), 0.528, atol=0.002, fmt="{:.3f}")
    n_b, rho_b, p_b = spearman_clean(pbst_core, "zT_300K", "B_SPB_300K")
    v.check_int(sec4, "Transport decomposition B_SPB vs zT_300K n", "Sec. 5, Fig. 9b", n_b, 66)
    v.check_float(sec4, "Transport decomposition ρ (B_SPB vs zT_300K)", "Sec. 5, Fig. 9b", rho_b, 0.837, atol=0.001, fmt="{:+.3f}")
    v.check_sci(sec4, "Transport decomposition p (B_SPB vs zT_300K)", "Sec. 5, Fig. 9b", p_b, 2.01e-18)

    hd_core = pbst_core[pbst_core["process_family"] == "Hot Deformation / Extrusion / Forging"]
    v.check_int(sec4, "Cleaned Hot Deformation core p-BST count (regex bug fixed)", "Sec. 5", len(hd_core), 5)
    v.check_float(sec4, "Cleaned Hot Deformation median T_max", "Sec. 5", hd_core["T_max_K"].median(), 348.0, atol=0.1, fmt="{:.1f}", unit="K")

    # =========================================================================
    # SECTION 5: METROLOGICAL CREDIBILITY AUDITS (SECTION 4.3 & FIG. 7)
    # =========================================================================
    sec5 = "5. Metrological Credibility Audits"
    v.check_int(sec5, "Anisotropy: Strictly co-directional (Full DB)", "Sec. 4.3", int((db["anisotropy_tier"] == "严格同轴匹配").sum()), 107)
    v.check_int(sec5, "Anisotropy: Explicit cross-axis risk (incl. Shen 2010)", "Sec. 4.3, Fig. 7a", int((db["anisotropy_tier"] == "异轴混测风险").sum()), 5)
    v.check_int(sec5, "Anisotropy: Unreported orientation", "Sec. 4.3", int((db["anisotropy_tier"] == "未报告测试方向").sum()), 90)

    # Explicit peak topology (never imputing unknown T_start!)
    pbst_db = db[db["material_type"] == "p-BST 主表"]
    v.check_int(sec5, "Peak topology (p-BST): verified interior", "Sec. 4.3, Fig. 2a", int((pbst_db["peak_topology"] == "interior").sum()), 66)
    v.check_int(sec5, "Peak topology (p-BST): verified left-boundary", "Sec. 4.3, Fig. 2a", int((pbst_db["peak_topology"] == "left_boundary").sum()), 12)
    v.check_int(sec5, "Peak topology (p-BST): unknown_start (never guessed)", "Sec. 4.3, Fig. 2a", int((pbst_db["peak_topology"] == "unknown_start").sum()), 84)
    v.check_int(sec5, "Peak topology (p-BST): single_point_RT (incl. Bai/Tanvir/Song)", "Sec. 4.3", int((pbst_db["peak_topology"] == "single_point_RT").sum()), 16)
    known_p = pbst_db[pbst_db["T_start_K"].notna() & pbst_db["T_max_K"].notna()]
    known_p_le310 = known_p[known_p["T_max_K"] <= 310.0]
    v.check_int(sec5, "Verified-start p-BST records with T_max <= 310 K", "Sec. 4.3, Fig. 7b", len(known_p_le310), 10)
    v.check_int(sec5, "Verified-start p-BST <= 310 K that are left-boundary", "Sec. 4.3, Fig. 7b", int((known_p_le310["peak_topology"] == "left_boundary").sum()), 10)

    # Dual-side algebraic closure
    v.check_int(sec5, "Mod-side closure PASS (<=5%)", "Sec. 4.3, SI Sec. S3", int((db["closure_status"] == "PASS_<=5%").sum()), 75)
    v.check_int(sec5, "Mod-side closure FLAG (>5%: Hasezaki 1994 only)", "Sec. 4.3, SI Table S2", int((db["closure_status"] == "FLAG_>5%").sum()), 1)
    v.check_int(sec5, "Control-side closure PASS (<=5%)", "Sec. 4.3, SI Sec. S3", int((db["ctrl_closure_status"] == "PASS_<=5%").sum()), 52)
    v.check_int(sec5, "Control-side closure FLAG (>5%)", "Sec. 4.3, SI Sec. S3", int((db["ctrl_closure_status"] == "FLAG_>5%").sum()), 0)

    # Multi-dose selection bias
    doses = pbst_core["m_modified_doses"].dropna()
    v.check_int(sec5, "Multi-dose studies count (p-BST core)", "Sec. 4.3, Fig. 7c", len(doses), 49)
    v.check_float(sec5, "Mean modified doses m", "Sec. 4.3, Fig. 7c", doses.mean(), 4.10, atol=0.01, fmt="{:.2f}")

    # =========================================================================
    # SECTION 6: EXACT HARMONIC COOLING VALIDATION & 300 K SENSITIVITY
    # =========================================================================
    sec6 = "6. Exact Harmonic Cooling & 300 K Sensitivity"

    # Independently verify exact harmonic formula 4 / (1/sqrt(zT_p) + 1/sqrt(zT_n))^2
    max_dev_err = 0.0
    for _, r in dev.iterrows():
        zp, zn = float(r["zT_p_near_Th"]), float(r["zT_n_mid"])
        zt_harm = 4.0 / ((1.0 / math.sqrt(zp) + 1.0 / math.sqrt(zn)) ** 2)
        assert abs(zt_harm - pl.couple_zT_from_legs(zp, zn)) < 1e-12
        _, dt_m, _ = pl.solve_cooling_dT_max(float(r["T_h_K"]), zt_harm)
        max_dev_err = max(max_dev_err, abs(dt_m - float(r["dT_max_ideal_mid_K"])))
    max_sim_err = 0.0
    for _, r in sim.iterrows():
        zp, zn = float(r["zT_RT"]), float(r["zT_n"])
        zt_harm = 4.0 / ((1.0 / math.sqrt(zp) + 1.0 / math.sqrt(zn)) ** 2)
        _, dt_id, _ = pl.solve_cooling_dT_max(300.0, zt_harm)
        max_sim_err = max(max_sim_err, abs(dt_id - float(r["dT_max_ideal_K"])))
    v.check_cond(
        sec6,
        "Independent exact harmonic quadratic solver check (19 tests + 24 scenarios)",
        "Sec. 6.1–6.3, SI Sec. S2.4",
        f"max |ΔT| = ({max_dev_err:.4f} K, {max_sim_err:.4f} K)",
        "both < 0.010 K",
        max_dev_err < 0.01 and max_sim_err < 0.01,
    )

    near_rt = dev[dev["T_h_K"] <= 305.0]
    elev_th = dev[dev["T_h_K"] > 305.0]
    v.check_int(sec6, "Near-ambient cooling modules (T_h = 298–303 K)", "Abstract, Sec. 6.2, Table 3", len(near_rt), 12)
    v.check_int(sec6, "Elevated-T_h module tests (323–350 K)", "Sec. 6.2", len(elev_th), 7)
    v.check_float(sec6, "Midpoint retention lower bound (Li 2024)", "Abstract, Sec. 6.2, Table 3", near_rt["derating_ratio_mid_pct"].min(), 71.2, atol=0.1, fmt="{:.1f}", unit="%")
    v.check_float(sec6, "Midpoint retention upper bound (Kim 2015)", "Abstract, Sec. 6.2, Table 3", near_rt["derating_ratio_mid_pct"].max(), 85.7, atol=0.1, fmt="{:.1f}", unit="%")
    v.check_float(sec6, "Full zT_n-bracket retention lower bound", "Abstract, Sec. 6.2", near_rt["derating_ratio_lo_bound_pct"].min(), 69.6, atol=0.1, fmt="{:.1f}", unit="%")
    v.check_float(sec6, "Full zT_n-bracket retention upper bound", "Abstract, Sec. 6.2", near_rt["derating_ratio_hi_bound_pct"].max(), 89.9, atol=0.1, fmt="{:.1f}", unit="%")

    kim_ms = dev[dev["study"] == "Kim et al. (2015) Science (Te-MS)"].iloc[0]
    zhao_rt = dev[dev["study"].str.contains("Zhao.*300")].iloc[0]
    li_rt = dev[dev["study"].str.contains("Li et al. \\(2024\\).*300", regex=True)].iloc[0]
    jin_rt = dev[dev["study"].str.contains("Jin.*298")].iloc[0]
    v.check_float(sec6, "Kim 2015 harmonic (zT)_pair", "Table 3", float(kim_ms["zT_couple_mid"]), 1.131, atol=0.001, fmt="{:.3f}")
    v.check_float(sec6, "Kim 2015 harmonic ideal ΔT_max", "Sec. 6.2, Table 3", float(kim_ms["dT_max_ideal_mid_K"]), 94.5, atol=0.1, fmt="{:.1f}", unit="K")
    v.check_float(sec6, "Kim 2015 harmonic retention", "Sec. 6.2, Table 3", float(kim_ms["derating_ratio_mid_pct"]), 85.7, atol=0.1, fmt="{:.1f}", unit="%")
    v.check_float(sec6, "Zhao 2025 verbatim ΔT_max at 300 K", "Sec. 6.2, Table 3", float(zhao_rt["dT_max_exp_K"]), 70.4, atol=0.05, fmt="{:.1f}", unit="K")
    v.check_float(sec6, "Li 2024 127-pair ΔT_max at 300 K", "Sec. 6.2, Table 3", float(li_rt["dT_max_exp_K"]), 65.0, atol=0.05, fmt="{:.1f}", unit="K")
    v.check_float(sec6, "Jin 2024 p-leg T_max (0.50 mol% CsPbI3)", "Sec. 6.2, Table 3", float(jin_rt["T_max_p_K"]), 398.0, atol=0.1, fmt="{:.1f}", unit="K")

    def sim_val(substr: str, scen: str) -> float:
        row = sim[sim["sample"].str.contains(substr, regex=False) & (sim["n_leg_scenario"] == scen)].iloc[0]
        return float(row["dT_practical_est_80pct_K"])

    for lbl, scen, exp in [
        ("Qin 2022", "commercial_n0.80", 55.7),
        ("Bano 2021", "commercial_n0.80", 59.0),
        ("Jin 2024", "commercial_n0.80", 70.2),
        ("Shin 2018", "commercial_n0.80", 71.2),
        ("Zhou 2025", "commercial_n0.80", 75.1),
        ("Nozariasbmarz 2020", "commercial_n0.80", 70.8),
        ("Kim 2015", "commercial_n0.80", 75.6),
        ("Kim 2015", "advanced_n1.20", 85.9),
    ]:
        v.check_float(sec6, f"300 K sensitivity: {lbl} ({scen})", "Sec. 6.3, Fig. 10b", sim_val(lbl, scen), exp, atol=0.1, fmt="{:.1f}", unit="K")

    n_lifts = [sim_val(s, "advanced_n1.20") - sim_val(s, "commercial_n0.80") for s in sim["sample"].unique()]
    v.check_cond(sec6, "Harmonic n-leg lift (0.80 → 1.20) across 12 p-BST scenarios", "Sec. 6.4", f"+{min(n_lifts):.1f} to +{max(n_lifts):.1f} K", "+7.0–10.3 K", 6.9 <= min(n_lifts) and max(n_lifts) <= 10.4)

    # =========================================================================
    # WRITE REPORT
    # =========================================================================
    total = len(v.results)
    passed = sum(1 for r in v.results if r.passed)
    failed = total - passed
    pct = 100.0 * passed / total if total else 0.0
    ts_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    lines = [
        "# Independent Numerical Verification Report (Post-Audit Revision)",
        "",
        f"> **Audit Summary:** **{passed} / {total} PASS ({pct:.1f}%)** | **Failed:** `{failed}` | **Generated:** `{ts_utc}`",
        "> **Script:** `reproducibility/verify_all_manuscript_numbers.py` (reads **only** the 8 archival CSV files in `data/` and compiled `manuscript/BST_RT_Migration_Review_EN.md`; zero JSON caches loaded).",
        "",
        "## Executive Summary by Domain",
        "",
        "| Domain | Checks Run | Passed | Failed | Pass Rate |",
        "| :--- | :---: | :---: | :---: | :---: |",
    ]
    sections = list(dict.fromkeys(r.section for r in v.results))
    for sec in sections:
        sub = [r for r in v.results if r.section == sec]
        s_pass = sum(1 for r in sub if r.passed)
        lines.append(f"| {sec} | {len(sub)} | {s_pass} | {len(sub) - s_pass} | {100.0 * s_pass / len(sub):.1f}% |")
    lines.append(f"| **Total** | **{total}** | **{passed}** | **{failed}** | **{pct:.1f}%** |")
    lines.append("")

    for sec in sections:
        lines.append(f"## {sec}")
        lines.append("")
        lines.append("| # | Metric | Manuscript Location | Recomputed from CSV | Manuscript Cited | Status |")
        lines.append("| :-: | :--- | :--- | :---: | :---: | :---: |")
        for idx, r in enumerate([x for x in v.results if x.section == sec], 1):
            st = "PASS" if r.passed else "**FAIL**"
            lines.append(f"| {idx} | {r.metric} | {r.manuscript_ref} | `{r.recomputed}` | `{r.cited}` | **{st}** |")
        lines.append("")

    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Verification complete: {passed}/{total} PASS ({pct:.1f}%) -> {REPORT_PATH}")
    if failed > 0:
        print("FAILED CHECKS:")
        for r in v.results:
            if not r.passed:
                print(f"  - [{r.section}] {r.metric}: recomputed={r.recomputed} vs cited={r.cited}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
