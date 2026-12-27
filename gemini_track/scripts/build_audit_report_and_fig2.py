#!/usr/bin/env python3
"""Export isolated Gemini quantitative snapshot and render Fig. 2 (Evidence Completeness Audit).

Reads shared DB read-only and reads gemini_track/03_data_and_audit/fulltext_audit_stats.json.
Outputs strictly inside gemini_track/03_data_and_audit/.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DB_PATH = PROJECT_ROOT / "data" / "processed" / "bst_thermoelectric.db"
OUT_DIR = PROJECT_ROOT / "gemini_track" / "03_data_and_audit"
STATS_JSON = OUT_DIR / "fulltext_audit_stats.json"


def export_isolated_snapshot() -> dict[str, int]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        df_s = pd.read_sql_query("SELECT * FROM samples ORDER BY paper_id, sample_id", conn)
        df_m = pd.read_sql_query("SELECT * FROM measurements ORDER BY paper_id, sample_id, temperature_k", conn)
        df_p = pd.read_sql_query("SELECT paper_id, pub_year, era_category, material_form_primary, pdf_path FROM papers", conn)

    df_s.to_csv(OUT_DIR / "gemini_snapshot_samples.csv", index=False, na_rep="NaN")
    df_m.to_csv(OUT_DIR / "gemini_snapshot_measurements.csv", index=False, na_rep="NaN")
    return {
        "papers_total": len(df_p),
        "papers_with_pdf": int(df_p["pdf_path"].notna().sum()),
        "samples_snapshot": len(df_s),
        "measurements_snapshot": len(df_m),
        "extracted_papers": int(df_s["paper_id"].nunique()),
    }


def render_fig2() -> Path:
    stats = json.loads(STATS_JSON.read_text(encoding="utf-8"))
    sig = stats["signals_all_eligible_bst"]
    gap = stats["bulk_composite_vs_thin_film_gap"]

    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.edgecolor": "#333333",
            "axes.linewidth": 0.9,
            "xtick.direction": "out",
            "ytick.direction": "out",
        }
    )

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.4), gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.patch.set_facecolor("white")

    # Panel A: Full-text reporting rates across 80 eligible experimental P-type BST PDFs
    metrics = [
        ("Full Transport ($S, \\kappa, ZT$)", sig["full_transport_S_kappa_ZT"]["pct"], "#1B4F72"),
        ("Hall Carrier Data ($p, \\mu$)", sig["reports_hall"]["pct"], "#2874A6"),
        ("$\\kappa_L$ Decomposition Reported", sig["reports_kappa_L"]["pct"], "#2E86C1"),
        ("Device / Cooling ($\\Delta T, \\eta$)", sig["reports_device_or_cooling"]["pct"], "#5499C7"),
        ("Anisotropy / Direction Mentioned", sig["mentions_anisotropy_direction"]["pct"], "#D35400"),
        ("Bipolar Conduction Discussed", sig["mentions_bipolar"]["pct"], "#CA6F1E"),
        ("Lorenz / W–F Assumption Stated", sig["mentions_lorenz_wf"]["pct"], "#E67E22"),
        ("In-Paper Pristine Control", sig["has_in_paper_control"]["pct"], "#B9770E"),
        ("Average $ZT_{\\mathrm{avg}}$ Reported", sig["reports_zt_avg"]["pct"], "#C0392B"),
        ("Mechanical Properties ($H_v, \\sigma_c, K_{IC}$)", sig["reports_mechanical"]["pct"], "#922B21"),
        ("All 4 Pillars Simultaneously", sig["all_4_pillars_simultaneous"]["pct"], "#641E16"),
    ]
    labels = [m[0] for m in metrics][::-1]
    vals = [m[1] for m in metrics][::-1]
    colors = [m[2] for m in metrics][::-1]

    y = np.arange(len(labels))
    bars = ax1.barh(y, vals, color=colors, height=0.68, edgecolor="none", alpha=0.92)
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=9.5)
    ax1.set_xlim(0, 114)
    ax1.set_xlabel("Share of Eligible Experimental P-Type BST Full-Text Papers (%)", fontsize=10, fontweight="bold")
    ax1.set_title(f"(a) Full-Text Reporting Completeness Audit (n = {stats['experimental_bst_eligible_n']} PDFs)", fontsize=11, fontweight="bold", loc="left", pad=10)
    ax1.grid(axis="x", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    for bar, v in zip(bars, vals):
        ax1.text(v + 1.5, bar.get_y() + bar.get_height() / 2, f"{v:.1f}%", va="center", ha="left", fontsize=9, fontweight="bold", color="#222222")

    # Panel B: Bulk & Composite (n=55) vs Thin Film (n=25) comparison on critical gaps
    cats = ["Anisotropy /\nDirection", "Average\n$ZT_{\\mathrm{avg}}$", "Mechanical\nProperties", "Device /\nCooling"]
    bulk_vals = [
        gap["bulk_comp_anisotropy"]["pct"],
        gap["bulk_comp_zt_avg"]["pct"],
        gap["bulk_comp_mechanical"]["pct"],
        round(100.0 * (sig["reports_device_or_cooling"]["count"] - gap["films_device"]["count"]) / gap["bulk_comp_kappa"]["total"], 1),
    ]
    film_vals = [
        round(100.0 * (sig["mentions_anisotropy_direction"]["count"] - gap["bulk_comp_anisotropy"]["count"]) / gap["films_kappa"]["total"], 1),
        round(100.0 * (sig["reports_zt_avg"]["count"] - gap["bulk_comp_zt_avg"]["count"]) / gap["films_kappa"]["total"], 1),
        gap["films_mechanical"]["pct"],
        gap["films_device"]["pct"],
    ]

    x = np.arange(len(cats))
    w = 0.35
    b1 = ax2.bar(x - w / 2, bulk_vals, width=w, label=f"Bulk & Composite (n={gap['bulk_comp_kappa']['total']})", color="#2471A3", alpha=0.92)
    b2 = ax2.bar(x + w / 2, film_vals, width=w, label=f"Thin Film & Flexible (n={gap['films_kappa']['total']})", color="#D35400", alpha=0.92)

    ax2.set_xticks(x)
    ax2.set_xticklabels(cats, fontsize=9.5)
    ax2.set_ylim(0, 100)
    ax2.set_ylabel("Reporting Share (%)", fontsize=10, fontweight="bold")
    ax2.set_title("(b) Critical Gap Stratification by Form", fontsize=11, fontweight="bold", loc="left", pad=10)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(frameon=False, fontsize=9, loc="upper left")

    for bars_grp in (b1, b2):
        for bar in bars_grp:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, h + 1.8, f"{h:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#222222")

    plt.tight_layout(pad=1.6)
    out_png = OUT_DIR / "fig2_evidence_completeness_audit.png"
    fig.savefig(out_png, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out_png


if __name__ == "__main__":
    snap = export_isolated_snapshot()
    png = render_fig2()
    print("Exported Gemini snapshot:", json.dumps(snap, ensure_ascii=False))
    print("Rendered Fig 2 prototype:", png)
