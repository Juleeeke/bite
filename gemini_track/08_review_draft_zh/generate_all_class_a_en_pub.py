#!/usr/bin/env python3
"""
International Journal Publication-Grade English Class A & Hybrid Figure Suite
(Figs 1, 3, 5, 6, 7, 8) + English-header OriginPro CSV Export.

Grounded 100% in the audited v3 database loaders (identical numbers to v2), upgraded to:
- 100% English labels, Arial/Helvetica sans-serif, editable vector text (pdf.fonttype=42)
- Italic physical quantities, upright subscripts & units
- Inward ticks, 1.05 pt spines, black-edged markers (#222222), consistent lowercase bold a/b/c/d/e
- Fig 5b evolution arrows alpha=0.72 (crisp & uncluttered)
- Fig 6 symmetric 2-row hybrid layout (Row 1: equal-height flush photos a,b,c; Row 2: Origin plots d,e)
- Exports 600 DPI PNG + Vector PDF + Vector SVG to figures_en_pub/ + 14 English CSVs to origin_data/
"""
import csv
import math
from pathlib import Path
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from scipy import stats

# =============================================================================
# GLOBAL PUBLICATION STYLE (Nature / Adv. Mater. / OriginPro)
# =============================================================================
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "mathtext.fontset": "stixsans",
    "pdf.fonttype": 42,
    "svg.fonttype": "none",
    "figure.dpi": 600,
    "savefig.dpi": 600,
    "axes.linewidth": 1.05,
    "axes.edgecolor": "#222222",
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.major.width": 0.95,
    "ytick.major.width": 0.95,
    "xtick.major.size": 4.2,
    "ytick.major.size": 4.2,
    "xtick.labelsize": 8.6,
    "ytick.labelsize": 8.6,
    "axes.labelsize": 9.8,
    "axes.titlesize": 10.6,
    "legend.fontsize": 7.6,
    "legend.frameon": True,
    "legend.framealpha": 0.94,
    "legend.edgecolor": "#CBD5E0",
})

PAL = {
    "blue": "#2B6CB0",
    "orange": "#C05621",
    "amber": "#DD6B20",
    "green": "#2F855A",
    "purple": "#6B46C1",
    "red": "#C53030",
    "slate": "#4A5568",
    "gray": "#A0AEC0",
    "edge": "#222222",
}

ROOT = Path(__file__).resolve().parents[2]
V3 = ROOT / "gemini_track/07_nc_reconstruction_v3"
OUT = ROOT / "gemini_track/08_review_draft_zh/figures_en_pub"
CROPS = OUT / "_clean_crops"
ODATA = ROOT / "gemini_track/08_review_draft_zh/origin_data"
OUT.mkdir(parents=True, exist_ok=True)
ODATA.mkdir(parents=True, exist_ok=True)


def load_csv(path: Path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_origin_csv(filename: str, fieldnames: list, rows: list):
    p = ODATA / filename
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"  [Origin CSV] {p.name} ({len(rows)} rows)")


def save_fig_multi(fig, stem: str):
    fig.savefig(OUT / f"{stem}.png", dpi=600)
    fig.savefig(OUT / f"{stem}.pdf")
    fig.savefig(OUT / f"{stem}.svg")
    plt.close(fig)
    print(f"  [Figure 600dpi PNG+PDF+SVG] {stem}")


def style_axes(ax, grid_axis="both"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#222222")
    ax.spines["bottom"].set_color("#222222")
    ax.tick_params(direction="in", top=False, right=False, length=4.2, width=0.95)
    ax.grid(axis=grid_axis, ls=":", lw=0.70, color="#CBD5E0", alpha=0.85, zorder=0)


def set_panel_title(ax, letter: str, title: str, fontsize: float = 10.2, pad: float = 9.0, y_ltr: float = 1.028):
    ax.set_title(title, fontsize=fontsize, fontweight="bold", loc="left", pad=pad, x=0.052)
    ax.text(0.0, y_ltr, letter, transform=ax.transAxes, ha="left", va="bottom",
            fontsize=12.6, fontweight="bold", color="#111111")


def short_author_year(first_author: str, year: str, pid: str = "") -> str:
    fa = (first_author or "").strip()
    parts = fa.split()
    if fa.upper().startswith("ZHONG"):
        return f"Zhong({year})"
    if pid == "P007": return "Deng(2018,ZnTe)"
    if pid == "P008": return "Deng(2018,Te)"
    if pid == "P287": return "H.S.Kim(2021)"
    if pid == "P295": return "D.H.Kim(2021)"
    if pid == "P014": return "S.I.Kim(2015)"
    if pid == "P001": return "C.Li(2020)"
    if pid == "P218": return "S.Li(2024)"
    if pid == "P225": return "S.Ma(2024)"
    if pid == "P134": return "T.Ma(2026)"
    if pid == "P025": return "Y.Ma(2008)"
    if pid == "P245": return "H.Qin(2022)"
    if pid == "P196": return "Y.Qin(2025)"
    surname = parts[-1] if len(parts) >= 2 else fa
    return f"{surname}({year})"


def strategy_bucket(row: dict) -> str:
    pid = row["paper_code"]
    if pid in {"P024", "P025", "P096", "P020", "P102", "P259", "P011", "P159", "P004", "P147", "P196", "P204"}:
        if pid in {"P011", "P159", "P004", "P147", "P196", "P204"}:
            return "Nonequilibrium & adv. processing"
        return "Nanostructuring & hot deformation"
    if pid in {"P014", "P008", "P202", "P205", "P214", "P245"}:
        return "Dislocation & strain/twin eng."
    if pid in {"P001", "P007", "P009", "P051", "P129", "P134", "P161", "P179", "P183", "P218", "P222", "P231", "P250", "P253", "P287", "P295"}:
        return "Nanocomposites & interfaces"
    return "Point defects & bipolar supp."


# =============================================================================
# FIGURE 1 (Ch 1): 2008-2026 Evolution Timeline & zT_avg vs zT_RT
# =============================================================================
def make_fig1():
    print("\n--- Building Fig 1 (EN) ---")
    master = load_csv(V3 / "03_reconstructed_database/v3_primary_master_53.csv")

    supp_landmarks = [
        {"label": "Xu(2015)",    "year": 2015, "zT_max": 1.36, "zT_RT": None, "zT_avg": 1.20, "T_max": 400, "cat": "Nanostructuring & hot deformation"},
        {"label": "Hu(2020)",    "year": 2020, "zT_max": 1.61, "zT_RT": None, "zT_avg": 1.47, "T_max": 390, "cat": "Point defects & bipolar supp."},
        {"label": "Yang(2020)",  "year": 2020, "zT_max": 1.60, "zT_RT": None, "zT_avg": None, "T_max": 375, "cat": "Nanocomposites & interfaces"},
        {"label": "Zhuang(2021)","year": 2021, "zT_max": 1.46, "zT_RT": None, "zT_avg": None, "T_max": 375, "cat": "Dislocation & strain/twin eng."},
        {"label": "Pang(2024)",  "year": 2024, "zT_max": 1.45, "zT_RT": None, "zT_avg": 1.20, "T_max": 350, "cat": "Dislocation & strain/twin eng."},
        {"label": "Zhuang(2024)","year": 2024, "zT_max": 1.50, "zT_RT": None, "zT_avg": None, "T_max": 348, "cat": "Nanostructuring & hot deformation"},
        {"label": "Yu(2026)",    "year": 2026, "zT_max": 1.41, "zT_RT": None, "zT_avg": 1.23, "T_max": 323, "cat": "Point defects & bipolar supp."},
    ]

    cat_style = {
        "Point defects & bipolar supp.":     ("o", PAL["blue"]),
        "Nanostructuring & hot deformation": ("D", PAL["green"]),
        "Dislocation & strain/twin eng.":    ("^", PAL["orange"]),
        "Nanocomposites & interfaces":       ("s", PAL["purple"]),
        "Nonequilibrium & adv. processing":  ("P", PAL["red"]),
    }

    rows_1a, rows_1b = [], []
    for r in master:
        if r["rigor_tier"] == "Tier4_CrossDir_or_PhysicsFail" or not r["zT_max_mod"]:
            continue
        lbl = short_author_year(r["first_author"], r["pub_year"], r["paper_code"])
        cat = strategy_bucket(r)
        yr = int(r["pub_year"])
        zmax = float(r["zT_max_mod"])
        zrt = float(r["zT_RT_mod"]) if r["zT_RT_mod"] else None
        zavg = float(r["zT_avg_mod"]) if r["zT_avg_mod"] else None
        rows_1a.append({
            "study": lbl, "year": yr, "strategy": cat, "source": "paired_53",
            "rigor_tier": r["rigor_tier"][:5], "zT_max": zmax, "zT_RT": zrt if zrt else "",
            "zT_avg": zavg if zavg else "", "T_max_K": r["T_max_mod"],
        })
        if zrt is not None and zavg is not None:
            rows_1b.append({
                "study": lbl, "year": yr, "strategy": cat, "rigor_tier": r["rigor_tier"][:5],
                "zT_RT": zrt, "zT_avg": zavg, "zT_avg_window_K": r["zT_avg_range"],
                "zT_max": zmax, "T_max_K": r["T_max_mod"],
            })

    for s in supp_landmarks:
        rows_1a.append({
            "study": s["label"], "year": s["year"], "strategy": s["cat"], "source": "benchmark_lit",
            "rigor_tier": "Benchmark", "zT_max": s["zT_max"], "zT_RT": "", "zT_avg": s["zT_avg"] or "", "T_max_K": s["T_max"],
        })

    save_origin_csv("Fig1a_BST_Timeline_2008_2026.csv",
                    ["study", "year", "strategy", "source", "rigor_tier", "zT_max", "zT_RT", "zT_avg", "T_max_K"], rows_1a)
    save_origin_csv("Fig1b_BST_zTavg_vs_zTRT.csv",
                    ["study", "year", "strategy", "rigor_tier", "zT_RT", "zT_avg", "zT_avg_window_K", "zT_max", "T_max_K"], rows_1b)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.4, 5.6), facecolor="white",
                                   gridspec_kw={"width_ratios": [1.35, 1.0], "wspace": 0.23})
    plt.subplots_adjust(left=0.058, right=0.985, top=0.88, bottom=0.12)

    # Panel a
    ax1.axhspan(0.90, 1.08, color="#EDF2F7", alpha=0.85, zorder=0)
    ax1.text(2007.4, 0.99, "Commercial ZM\nbaseline (~0.95–1.05)", fontsize=7.6, color=PAL["slate"], va="center")

    rng = np.random.default_rng(42)
    seen_cats = set()
    pts_lookup = {}
    for row in rows_1a:
        yr = row["year"] + rng.uniform(-0.22, 0.22)
        yp = float(row["zT_max"])
        yrt = float(row["zT_RT"]) if row["zT_RT"] != "" else None
        cat = row["strategy"]
        mk, col = cat_style[cat]
        is_extra = (row["source"] == "benchmark_lit")
        lbl_arg = cat if (cat not in seen_cats and not is_extra) else None
        if not is_extra:
            seen_cats.add(cat)
        if yrt is not None:
            ax1.plot([yr, yr], [yrt, yp], color=col, lw=0.75, alpha=0.45, zorder=2)
            ax1.scatter([yr], [yrt], s=22, facecolors="white", edgecolors=col, lw=0.85, marker=mk, zorder=3)
        ax1.scatter([yr], [yp], s=84 if is_extra else 62, color=col, edgecolors=PAL["edge"],
                    lw=0.85 if is_extra else 0.75, marker="*" if is_extra else mk, zorder=4, label=lbl_arg)
        pts_lookup[row["study"]] = (yr, yp)

    if "S.I.Kim(2015)" in pts_lookup and "Deng(2018,Te)" in pts_lookup:
        x1, y1 = pts_lookup["S.I.Kim(2015)"]
        x2, y2 = pts_lookup["Deng(2018,Te)"]
        ax1.annotate("", xy=(x2, y2 + 0.03), xytext=(x1 + 0.15, y1 - 0.04),
                     arrowprops=dict(arrowstyle="->", color=PAL["red"], lw=1.25, ls="--", connectionstyle="arc3,rad=0.18"), zorder=6)
        ax1.text(2017.0, 1.63, "Co-directional\nre-evaluation", fontsize=7.3, color=PAL["red"], ha="center", fontweight="bold")

    ann_1a = {
        "Poudel(2008)": (2009.0, 1.50, "left"),
        "S.I.Kim(2015)": (2013.7, 1.90, "right"),
        "Deng(2018,Te)": (2015.4, 1.19, "right"),
        "Shin(2018)": (2018.8, 1.68, "center"),
        "C.Li(2020)": (2019.7, 1.33, "right"),
        "Hu(2020)": (2020.4, 1.77, "center"),
        "Jin(2024)": (2022.6, 1.66, "right"),
        "Zhuang(2024)": (2023.4, 1.82, "center"),
        "Zhou(2025)": (2024.3, 2.02, "right"),
        "T.Ma(2026)": (2025.2, 1.73, "right"),
    }
    for st, (tx, ty, ha) in ann_1a.items():
        if st in pts_lookup:
            px, py = pts_lookup[st]
            ax1.annotate(st, xy=(px, py), xytext=(tx, ty), textcoords="data",
                         fontsize=7.4, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#718096", lw=0.65, shrinkA=1, shrinkB=4), zorder=8)

    ax1.scatter([], [], s=24, facecolors="white", edgecolors=PAL["slate"], lw=0.9, marker="o", label=r"Hollow: within-paper $zT_{\mathrm{RT}}$")
    ax1.scatter([], [], s=82, color=PAL["slate"], edgecolors=PAL["edge"], lw=0.9, marker="*", label="Star: benchmark literature")
    ax1.set_xlim(2007.0, 2027.0); ax1.set_ylim(0.55, 2.13)
    ax1.set_xticks(range(2008, 2027, 2))
    ax1.set_xlabel("Publication year", fontsize=9.8)
    ax1.set_ylabel(r"Figure of merit (filled: $zT_{\mathrm{max}}$; hollow: $zT_{\mathrm{RT}}$)", fontsize=9.8)
    set_panel_title(ax1, "a", "Evolution of p-type BST bulk performance (2008–2026)", fontsize=10.4)
    ax1.legend(loc="lower left", fontsize=6.9, ncol=2)
    style_axes(ax1)

    # Panel b
    diag = np.linspace(0.55, 1.75, 100)
    ax2.plot(diag, diag, color=PAL["gray"], ls="--", lw=1.0, zorder=1)
    ax2.text(1.56, 1.50, r"$zT_{\mathrm{avg}} = zT_{\mathrm{RT}}$", fontsize=8.0, color=PAL["slate"], rotation=38, ha="center")
    ax2.axhspan(1.20, 1.78, xmin=(1.05 - 0.55) / (1.78 - 0.55), xmax=1.0, color="#F0FFF4", alpha=0.55, zorder=0)
    ax2.text(1.36, 1.53, "Dual-high regime\n(high $zT_{\\mathrm{avg}}$ & $zT_{\\mathrm{RT}}$)",
             fontsize=7.6, color=PAL["green"], ha="center", fontweight="bold")

    b_lookup = {}
    for row in rows_1b:
        x, y = float(row["zT_RT"]), float(row["zT_avg"])
        cat = row["strategy"]
        mk, col = cat_style[cat]
        is_codir = row["rigor_tier"] in ("Tier1", "Tier2")
        ax2.scatter([x], [y], s=74 if is_codir else 54, color=col,
                    edgecolors=PAL["edge"] if is_codir else "#718096",
                    lw=0.85 if is_codir else 0.65, alpha=0.95 if is_codir else 0.68,
                    marker=mk, zorder=4)
        b_lookup[row["study"]] = (x, y)

    ann_1b = {
        "Zhou(2025)": (1.56, 1.71, "right"), "Jin(2024)": (1.16, 1.47, "right"),
        "Zhao(2024)": (1.42, 1.36, "left"),  "T.Ma(2026)": (1.49, 1.18, "left"),
        "Kumar(2025)": (1.35, 1.13, "left"), "Liu(2022)": (1.10, 1.32, "right"),
        "Qu(2024)": (1.03, 1.26, "right"),   "Tan(2024)": (1.16, 1.07, "left"),
        "Lee(2022)": (0.84, 1.24, "right"),  "Tong(2022)": (0.96, 1.07, "right"),
        "H.Qin(2022)": (0.72, 1.12, "left"), "Zhu(2025)": (0.75, 0.64, "left"),
    }
    for st, (tx, ty, ha) in ann_1b.items():
        if st in b_lookup:
            px, py = b_lookup[st]
            ax2.annotate(st, xy=(px, py), xytext=(tx, ty), textcoords="data",
                         fontsize=7.3, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#718096", lw=0.65, shrinkA=1, shrinkB=4), zorder=8)

    ax2.set_xlim(0.55, 1.78); ax2.set_ylim(0.55, 1.78)
    ax2.set_xlabel(r"Modified room-temperature $zT_{\mathrm{RT}}$ (295–305 K)", fontsize=9.8)
    ax2.set_ylabel(r"Wide-temperature average $zT_{\mathrm{avg}}$ (300–500 K)", fontsize=9.8)
    set_panel_title(ax2, "b", r"Wide-temperature $zT_{\mathrm{avg}}$ vs. room-temperature $zT_{\mathrm{RT}}$", fontsize=10.4)
    style_axes(ax2)

    save_fig_multi(fig, "Fig1_BST_Evolution_Timeline_and_zTavg_EN")


# =============================================================================
# FIGURE 3 (Ch 3): RT S-sigma Transport Window & T_max vs S_RT
# =============================================================================
def make_fig3():
    print("\n--- Building Fig 3 (EN) ---")
    master = load_csv(V3 / "03_reconstructed_database/v3_primary_master_53.csv")

    rows_3a, rows_3b = [], []
    for r in master:
        if r["rigor_tier"] == "Tier4_CrossDir_or_PhysicsFail":
            continue
        lbl = short_author_year(r["first_author"], r["pub_year"], r["paper_code"])
        if r["S_mod"] and r["sigma_mod"]:
            Sm = float(r["S_mod"])
            sigm = float(r["sigma_mod"])
            sigm_Scm = sigm / 100.0 if sigm > 1e4 else sigm
            pf = (Sm * 1e-6) ** 2 * (sigm_Scm * 100.0) * 1e3
            muw = float(r["mu_W_mod"]) if r["mu_W_mod"] else None
            rows_3a.append({
                "study": lbl, "rigor_tier": r["rigor_tier"][:5], "direction": r["mod_elec_dir"],
                "S_RT_uVK": Sm, "sigma_RT_Scm": round(sigm_Scm, 1), "PF_RT_mWmK2": round(pf, 2),
                "muW_RT_cm2Vs": round(muw, 1) if muw else "",
                "zT_RT": r["zT_RT_mod"], "T_max_K": r["T_max_mod"],
            })
            if r["T_max_mod"]:
                rows_3b.append({
                    "study": lbl, "rigor_tier": r["rigor_tier"][:5], "direction": r["mod_elec_dir"],
                    "S_RT_uVK": Sm, "T_max_K": float(r["T_max_mod"]),
                    "zT_max": r["zT_max_mod"], "zT_RT": r["zT_RT_mod"],
                })

    save_origin_csv("Fig3a_RT_Seebeck_vs_Sigma_53DB.csv",
                    ["study", "rigor_tier", "direction", "S_RT_uVK", "sigma_RT_Scm", "PF_RT_mWmK2", "muW_RT_cm2Vs", "zT_RT", "T_max_K"], rows_3a)
    save_origin_csv("Fig3b_Tmax_vs_Seebeck_RT.csv",
                    ["study", "rigor_tier", "direction", "S_RT_uVK", "T_max_K", "zT_max", "zT_RT"], rows_3b)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.0, 5.5), facecolor="white",
                                   gridspec_kw={"width_ratios": [1.18, 1.0], "wspace": 0.24})
    plt.subplots_adjust(left=0.062, right=0.985, top=0.88, bottom=0.13)

    # Panel a
    ax1.axvspan(195, 230, color="#EBF8FF", alpha=0.58, zorder=0)
    ax1.text(212.5, 1620, "RT cooling\nwindow\n(195–230)", ha="center", va="top",
             fontsize=7.6, color=PAL["blue"], fontweight="bold")
    ax1.axvspan(130, 175, color="#FFFAF0", alpha=0.68, zorder=0)
    ax1.text(152.5, 1620, "Heavily doped\ngeneration\n(<175)", ha="center", va="top",
             fontsize=7.6, color=PAL["orange"], fontweight="bold")

    s_grid = np.linspace(132, 295, 300)
    for pf_val, lx in [(2.5, 278), (3.5, 278), (4.5, 260), (5.5, 236)]:
        sig_line = pf_val * 1e7 / (s_grid ** 2)
        mask = (sig_line >= 180) & (sig_line <= 1680)
        ax1.plot(s_grid[mask], sig_line[mask], ls="--", lw=0.9, color=PAL["gray"], zorder=1)
        sy = pf_val * 1e7 / (lx ** 2)
        if 200 <= sy <= 1600:
            ax1.text(lx, sy + 28, f"$PF={pf_val:.1f}$", fontsize=7.2, color=PAL["slate"], ha="center", rotation=-22)

    kB_e = 86.17333262
    Sr = s_grid / kB_e
    term = (np.exp(Sr - 2.0) / (1.0 + np.exp(-5.0 * (Sr - 1.0)))) + ((3.0 / np.pi**2) * Sr / (1.0 + np.exp(5.0 * (Sr - 1.0))))
    for muw_val, lx, col in [(350, 272, PAL["green"]), (500, 245, PAL["blue"])]:
        sig_mu = (muw_val / (0.331 * term))
        mask = (sig_mu >= 180) & (sig_mu <= 1680)
        ax1.plot(s_grid[mask], sig_mu[mask], ls="-.", lw=1.05, color=col, alpha=0.72, zorder=1)
        idx_l = np.argmin(np.abs(s_grid - lx))
        if 220 <= sig_mu[idx_l] <= 1550:
            ax1.text(lx, sig_mu[idx_l] - 58, f"$\\mu_{{\\mathrm{{W}}}}={muw_val}$", fontsize=7.3, color=col, ha="center", rotation=-28, fontweight="bold")

    dir_cfg = {
        "perp_press": ("o", PAL["blue"], r"Co-dir.: in-plane ($\perp$)"),
        "par_press": ("^", PAL["orange"], r"Co-dir.: cross-plane ($\parallel$)"),
        "isotropic_verified": ("D", PAL["green"], "Isotropic verified"),
        "other": ("s", PAL["gray"], "Unreported axis (Tier 3)"),
    }
    used = set()
    a_lookup = {}
    for row in rows_3a:
        d = row["direction"] if row["direction"] in ("perp_press", "par_press", "isotropic_verified") else "other"
        mk, col, dlbl = dir_cfg[d]
        lbl_arg = dlbl if d not in used else None
        used.add(d)
        ax1.scatter([row["S_RT_uVK"]], [row["sigma_RT_Scm"]], s=68 if d != "other" else 48,
                    color=col, edgecolors=PAL["edge"] if d != "other" else "#555555",
                    lw=0.8 if d != "other" else 0.6, alpha=0.94 if d != "other" else 0.65,
                    marker=mk, zorder=4, label=lbl_arg)
        a_lookup[row["study"]] = (row["S_RT_uVK"], row["sigma_RT_Scm"])

    ann_3a = {
        "Zhou(2025)": (174, 1595, "center"), "Qu(2024)": (199, 1480, "left"),
        "Shi(2021)": (156, 1340, "right"),   "H.Qin(2022)": (148, 1220, "left"),
        "Shin(2018)": (212, 1290, "left"),   "C.Li(2020)": (246, 860, "left"),
        "Zhao(2024)": (252, 650, "left"),    "Poudel(2008)": (156, 1125, "right"),
        "Lee(2022)": (160, 1020, "right"),   "Tanvir(2024)": (270, 560, "center"),
    }
    for st, (tx, ty, ha) in ann_3a.items():
        if st in a_lookup:
            px, py = a_lookup[st]
            ax1.annotate(st, xy=(px, py), xytext=(tx, ty), textcoords="data",
                         fontsize=7.3, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#718096", lw=0.65, shrinkA=1, shrinkB=4), zorder=8)

    ax1.set_xlim(130, 298); ax1.set_ylim(180, 1680)
    ax1.set_xlabel(r"Modified RT Seebeck coefficient $S_{\mathrm{RT}}$ ($\mu\mathrm{V\ K^{-1}}$)", fontsize=9.8)
    ax1.set_ylabel(r"Modified RT electrical conductivity $\sigma_{\mathrm{RT}}$ ($\mathrm{S\ cm^{-1}}$)", fontsize=9.8)
    set_panel_title(ax1, "a", r"Room-temperature $S$–$\sigma$ distribution with $PF$ and $\mu_{\mathrm{W}}$ contours", fontsize=10.3)
    ax1.legend(loc="upper right", fontsize=7.3)
    style_axes(ax1)

    # Panel b
    xs = np.array([r["S_RT_uVK"] for r in rows_3b])
    ys = np.array([r["T_max_K"] for r in rows_3b])
    rho_s, p_s = stats.spearmanr(xs, ys)
    slope, intercept, _, _, _ = stats.linregress(xs, ys)
    xfit = np.linspace(135, 290, 100)
    ax2.plot(xfit, slope * xfit + intercept, color=PAL["blue"], ls="--", lw=1.5, alpha=0.82, zorder=2)

    ax2.axhspan(295, 355, color="#EBF8FF", alpha=0.45, zorder=0)
    ax2.axhspan(375, 485, color="#FFFAF0", alpha=0.45, zorder=0)
    ax2.text(288, 349, r"RT cooling regime ($\leq 350\ \mathrm{K}$)", ha="right", va="center", fontsize=7.6, color=PAL["blue"], fontweight="bold")
    ax2.text(288, 466, r"Power-generation regime ($\geq 375\ \mathrm{K}$)", ha="right", va="center", fontsize=7.6, color=PAL["orange"], fontweight="bold")

    b3_lookup = {}
    for row in rows_3b:
        d = row["direction"] if row["direction"] in ("perp_press", "par_press", "isotropic_verified") else "other"
        mk, col, _ = dir_cfg[d]
        ax2.scatter([row["S_RT_uVK"]], [row["T_max_K"]], s=68 if d != "other" else 48,
                    color=col, edgecolors=PAL["edge"] if d != "other" else "#555555",
                    lw=0.8 if d != "other" else 0.6, alpha=0.94 if d != "other" else 0.65,
                    marker=mk, zorder=4)
        b3_lookup[row["study"]] = (row["S_RT_uVK"], row["T_max_K"])

    ann_3b = {
        "H.Qin(2022)": (156, 470, "left"),   "Lee(2022)": (186, 434, "left"),
        "Jin(2024)": (242, 405, "left"),     "Shin(2018)": (215, 412, "left"),
        "Qu(2024)": (164, 404, "right"),     "Tong(2022)": (164, 370, "right"),
        "C.Li(2020)": (248, 341, "left"),    "Zhao(2024)": (252, 359, "left"),
        "S.I.Kim(2015)": (264, 330, "left"), "Tanvir(2024)": (242, 297, "right"),
    }
    for st, (tx, ty, ha) in ann_3b.items():
        if st in b3_lookup:
            px, py = b3_lookup[st]
            ax2.annotate(st, xy=(px, py), xytext=(tx, ty), textcoords="data",
                         fontsize=7.3, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#718096", lw=0.65, shrinkA=1, shrinkB=4), zorder=8)

    p_str = "P < 0.001" if p_s < 0.001 else f"P = {p_s:.3f}"
    ax2.text(0.04, 0.06, f"Valid modified samples ($n={len(rows_3b)}$)\nSpearman $\\rho = {rho_s:.2f}$ (${p_str}$)\nLower $S_{{\\mathrm{{RT}}}}$ drives upward $T_{{\\mathrm{{max}}}}$ shift",
             transform=ax2.transAxes, va="bottom", ha="left", fontsize=7.5,
             bbox=dict(boxstyle="round,pad=0.26", facecolor="white", edgecolor="#CBD5E0", lw=0.85))
    ax2.set_xlim(130, 298); ax2.set_ylim(290, 488)
    ax2.set_xlabel(r"Modified RT Seebeck coefficient $S_{\mathrm{RT}}$ ($\mu\mathrm{V\ K^{-1}}$)", fontsize=9.8)
    ax2.set_ylabel(r"Modified peak temperature $T_{\mathrm{max}}$ (K)", fontsize=9.8)
    set_panel_title(ax2, "b", r"Carrier-concentration ($S_{\mathrm{RT}}$ proxy) control of $T_{\mathrm{max}}$", fontsize=10.3)
    style_axes(ax2)

    save_fig_multi(fig, "Fig3_Electrical_Transport_S_Sigma_and_Tmax_EN")


# =============================================================================
# FIGURE 5 (Ch 4): 3-Panel Electro-Thermal Decoupling (Fig 5b arrows alpha=0.72)
# =============================================================================
def make_fig5():
    print("\n--- Building Fig 5 (EN) ---")
    master = load_csv(V3 / "03_reconstructed_database/v3_primary_master_53.csv")

    rows_5a, rows_5bc = [], []
    for r in master:
        if r["rigor_tier"] == "Tier4_CrossDir_or_PhysicsFail":
            continue
        lbl = short_author_year(r["first_author"], r["pub_year"], r["paper_code"])
        if r["zT_RT_mod"] and r["zT_max_mod"] and r["T_max_mod"]:
            rows_5a.append({
                "pid": r["paper_code"], "study": lbl, "rigor_tier": r["rigor_tier"][:5],
                "zT_RT_mod": float(r["zT_RT_mod"]), "zT_max_mod": float(r["zT_max_mod"]),
                "T_max_mod_K": float(r["T_max_mod"]),
            })
        if r["rigor_tier"].startswith(("Tier1", "Tier2")) and r["mu_W_ctrl"] and r["mu_W_mod"] and r["kt_ctrl"] and r["kt_mod"] and r["L_spb_ctrl_1e8"] and r["L_spb_mod_1e8"]:
            mc, mm = float(r["mu_W_ctrl"]), float(r["mu_W_mod"])
            Tc = float(r["T_RT_ctrl"]) if r["T_RT_ctrl"] else 300.0
            Tm = float(r["T_RT_mod"]) if r["T_RT_mod"] else 300.0
            sigc = float(r["sigma_ctrl"]) * (1.0 if float(r["sigma_ctrl"]) > 1e4 else 100.0)
            sigm = float(r["sigma_mod"]) * (1.0 if float(r["sigma_mod"]) > 1e4 else 100.0)
            kc = float(r["kt_ctrl"]) - float(r["L_spb_ctrl_1e8"]) * 1e-8 * sigc * Tc
            km = float(r["kt_mod"]) - float(r["L_spb_mod_1e8"]) * 1e-8 * sigm * Tm
            if kc > 0 and km > 0:
                rows_5bc.append({
                    "pid": r["paper_code"], "study": lbl, "rigor_tier": r["rigor_tier"][:5],
                    "direction": r["mod_elec_dir"], "strategy": strategy_bucket(r),
                    "muW_ctrl": round(mc, 1), "muW_mod": round(mm, 1),
                    "kres_ctrl": round(kc, 3), "kres_mod": round(km, 3),
                    "d_muW_pct": round((mm / mc - 1.0) * 100.0, 2),
                    "drop_kres_pct": round((1.0 - km / kc) * 100.0, 2),
                })

    save_origin_csv("Fig5a_RT_vs_Peak_Tmax_46Pairs.csv",
                    ["study", "rigor_tier", "zT_RT_mod", "zT_max_mod", "T_max_mod_K"],
                    [{k: r[k] for k in ["study", "rigor_tier", "zT_RT_mod", "zT_max_mod", "T_max_mod_K"]} for r in rows_5a])
    save_origin_csv("Fig5bc_CoDir_MuW_Kres_Decoupling.csv",
                    ["study", "rigor_tier", "direction", "strategy", "muW_ctrl", "muW_mod", "kres_ctrl", "kres_mod", "d_muW_pct", "drop_kres_pct"],
                    [{k: r[k] for k in ["study", "rigor_tier", "direction", "strategy", "muW_ctrl", "muW_mod", "kres_ctrl", "kres_mod", "d_muW_pct", "drop_kres_pct"]} for r in rows_5bc])

    fig = plt.figure(figsize=(16.2, 5.4), facecolor="white")
    gs = fig.add_gridspec(1, 3, width_ratios=[1.12, 1.12, 1.05], wspace=0.29,
                          left=0.048, right=0.985, top=0.87, bottom=0.13)

    # Panel a
    ax1 = fig.add_subplot(gs[0, 0])
    diag = np.linspace(0.55, 1.85, 100)
    ax1.plot(diag, diag, color=PAL["gray"], ls="--", lw=1.0, zorder=1)
    ax1.text(1.66, 1.58, r"$zT_{\mathrm{max}}=zT_{\mathrm{RT}}$", fontsize=7.6, color=PAL["slate"], rotation=36)
    ax1.axvspan(1.15, 1.82, color="#EBF8FF", alpha=0.38, zorder=0)
    ax1.text(1.56, 0.96, "RT cooling regime\n($zT_{\\mathrm{RT}}\\geq 1.15$)", fontsize=7.5, color=PAL["blue"], ha="center", fontweight="bold")
    ax1.text(0.84, 1.58, "Mid-T generation\n($zT_{\\mathrm{max}}\\gg zT_{\\mathrm{RT}}$)", fontsize=7.5, color=PAL["orange"], ha="center", fontweight="bold")

    rts = np.array([p["zT_RT_mod"] for p in rows_5a])
    pks = np.array([p["zT_max_mod"] for p in rows_5a])
    tmx = np.array([p["T_max_mod_K"] for p in rows_5a])
    is_co = np.array([p["rigor_tier"] in ("Tier1", "Tier2") for p in rows_5a])

    ax1.scatter(rts[~is_co], pks[~is_co], c=tmx[~is_co], cmap="plasma_r", vmin=300, vmax=475,
                s=52, marker="s", alpha=0.65, edgecolors="#4A5568", lw=0.65, zorder=3, label="Unreported axis (Tier 3)")
    sc2 = ax1.scatter(rts[is_co], pks[is_co], c=tmx[is_co], cmap="plasma_r", vmin=300, vmax=475,
                      s=72, marker="o", alpha=0.95, edgecolors=PAL["edge"], lw=0.85, zorder=4, label="Co-directional (Tiers 1–2)")
    cb = fig.colorbar(sc2, ax=ax1, pad=0.018, fraction=0.044)
    cb.set_label(r"Peak temperature $T_{\mathrm{max}}$ (K)", fontsize=8.4)
    cb.ax.tick_params(labelsize=7.6, direction="in")

    ann_a = {
        "P159": (1.56, 2.00, "right"), "P014": (1.62, 1.79, "right"), "P134": (1.35, 1.67, "right"),
        "P051": (1.50, 1.57, "left"),  "P001": (1.49, 1.44, "left"),  "P202": (1.19, 1.57, "right"),
        "P214": (1.42, 1.33, "left"),  "P024": (1.10, 1.46, "right"), "P248": (0.85, 1.37, "right"),
        "P245": (0.68, 0.90, "left"),  "P183": (0.61, 0.79, "left"),
    }
    for p in rows_5a:
        if p["pid"] in ann_a:
            tx, ty, ha = ann_a[p["pid"]]
            ax1.annotate(p["study"], xy=(p["zT_RT_mod"], p["zT_max_mod"]), xytext=(tx, ty),
                         textcoords="data", fontsize=7.1, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#718096", lw=0.6, shrinkA=1, shrinkB=4), zorder=8)

    ax1.set_xlim(0.55, 1.82); ax1.set_ylim(0.60, 2.08)
    ax1.set_xlabel(r"Modified RT $zT_{\mathrm{RT}}$ (295–305 K)", fontsize=9.4)
    ax1.set_ylabel(r"Modified own-peak $zT_{\mathrm{max}}$", fontsize=9.4)
    set_panel_title(ax1, "a", r"RT vs. peak $zT$ and $T_{\mathrm{max}}$ divergence", fontsize=10.0)
    ax1.legend(loc="lower right", fontsize=7.1)
    style_axes(ax1)

    # Panel b (evolution arrows alpha=0.72)
    ax2 = fig.add_subplot(gs[0, 1])
    kgrid = np.linspace(0.37, 1.02, 200)
    for ratio, col, lx, rot in [(500, PAL["gray"], 0.96, 23), (750, PAL["slate"], 0.77, 32), (1000, PAL["blue"], 0.59, 40), (1250, PAL["green"], 0.415, 46)]:
        ax2.plot(kgrid, ratio * kgrid, ls="--", lw=0.85, color=col, alpha=0.75, zorder=1)
        ax2.text(lx, ratio * lx + 6, f"$\\mu_{{\\mathrm{{W}}}}/\\kappa_{{\\mathrm{{res}}}}={ratio}$", fontsize=6.9, color=col, rotation=rot, ha="center")

    selected_b = {"P001", "P051", "P007", "P024", "P025", "P202", "P214", "P205", "P211",
                  "P252", "P250", "P179", "P129", "P248", "P245", "P183", "P278", "P096"}
    dir_style = {
        "perp_press": ("o", PAL["blue"], r"In-plane ($\perp$ press axis)"),
        "par_press": ("^", PAL["orange"], r"Cross-plane ($\parallel$ press axis)"),
        "isotropic_verified": ("D", PAL["green"], "Isotropic nanograins"),
    }
    used_b = set()
    ann_b = {
        "P051": (0.450, 556, "left"), "P001": (0.525, 566, "center"), "P211": (0.640, 562, "left"),
        "P252": (0.648, 501, "left"), "P024": (0.455, 488, "right"),  "P205": (0.672, 470, "left"),
        "P129": (0.455, 452, "right"),"P202": (0.590, 434, "left"),   "P214": (0.448, 420, "right"),
        "P179": (0.490, 392, "right"),"P248": (0.585, 372, "left"),   "P245": (0.742, 315, "left"),
        "P183": (0.668, 240, "right"),
    }
    for r in rows_5bc:
        pid = r["pid"]
        if pid not in selected_b: continue
        mk, col, dlbl = dir_style.get(r["direction"], ("o", PAL["slate"], "Other co-dir."))
        ax2.scatter([r["kres_ctrl"]], [r["muW_ctrl"]], s=32, facecolors="white", edgecolors=col, lw=0.95, marker=mk, alpha=0.82, zorder=3)
        ax2.annotate("", xy=(r["kres_mod"], r["muW_mod"]), xytext=(r["kres_ctrl"], r["muW_ctrl"]),
                     arrowprops=dict(arrowstyle="-|>", color=col, lw=0.90, alpha=0.72, shrinkA=3, shrinkB=4), zorder=2)
        lbl_arg = dlbl if r["direction"] not in used_b else None
        used_b.add(r["direction"])
        ax2.scatter([r["kres_mod"]], [r["muW_mod"]], s=72, color=col, edgecolors=PAL["edge"], lw=0.8, marker=mk, zorder=4, label=lbl_arg)
        if pid in ann_b:
            tx, ty, ha = ann_b[pid]
            ax2.annotate(r["study"], xy=(r["kres_mod"], r["muW_mod"]), xytext=(tx, ty), textcoords="data",
                         fontsize=7.0, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#718096", lw=0.58, shrinkA=1, shrinkB=4), zorder=8)

    ax2.annotate("Zhou(2025) [super-gravity]\n$\\kappa_{\\mathrm{res}}=0.19,\\;\\mu_{\\mathrm{W}}=558$",
                 xy=(0.372, 594), xytext=(0.405, 594), ha="left", va="center", fontsize=6.9,
                 color=PAL["orange"], fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.20", facecolor="#FFFAF0", edgecolor=PAL["amber"], lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=PAL["amber"], lw=1.3), zorder=9)
    ax2.scatter([], [], s=32, facecolors="white", edgecolors=PAL["slate"], lw=0.9, marker="o", label="Hollow → filled: ctrl → mod")
    ax2.set_xlim(0.37, 1.02); ax2.set_ylim(195, 628)
    ax2.set_xlabel(r"RT SPB residual $\kappa_{\mathrm{res}}$ ($\mathrm{W\ m^{-1}\ K^{-1}}$)", fontsize=9.4)
    ax2.set_ylabel(r"RT weighted mobility $\mu_{\mathrm{W}}$ ($\mathrm{cm^2\ V^{-1}\ s^{-1}}$)", fontsize=9.4)
    set_panel_title(ax2, "b", r"Co-directional $\mu_{\mathrm{W}}$–$\kappa_{\mathrm{res}}$ evolution vectors", fontsize=10.0)
    ax2.legend(loc="lower right", fontsize=6.9)
    style_axes(ax2)

    # Panel c
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.axhline(0, color=PAL["slate"], lw=0.9, ls="--", zorder=1)
    ax3.axvline(0, color=PAL["slate"], lw=0.9, ls="--", zorder=1)
    ax3.axvspan(0, 86, ymin=(0 - (-55)) / (36 - (-55)), ymax=1.0, color="#F0FFF4", alpha=0.60, zorder=0)
    ax3.text(58, 29, "I. Synergistic decoupling\n($\\mu_{\\mathrm{W}}\\uparrow$ & $\\kappa_{\\mathrm{res}}\\downarrow$)", ha="center", va="center",
             fontsize=7.4, color=PAL["green"], fontweight="bold")
    ax3.text(47, -15, "IV. Phonon-dominated\n(slight $\\mu_{\\mathrm{W}}$ loss)", ha="center", va="center",
             fontsize=7.3, color=PAL["blue"])
    ax3.text(-21, -40, "III. RT trade-off /\nover-doping loss", ha="center", va="center", fontsize=7.3, color=PAL["red"])

    cat_style = {
        "Point defects & bipolar supp.":     ("o", PAL["blue"]),
        "Nanostructuring & hot deformation": ("D", PAL["green"]),
        "Dislocation & strain/twin eng.":    ("^", PAL["orange"]),
        "Nanocomposites & interfaces":       ("s", PAL["purple"]),
        "Nonequilibrium & adv. processing":  ("P", PAL["red"]),
    }
    used_c = set()
    ann_c = {
        "P159": (76, 17, "right"),  "P129": (45, 11, "left"),   "P051": (39, 22, "left"),
        "P001": (39, 17, "left"),   "P214": (21, 30, "center"), "P179": (10, 31, "right"),
        "P252": (-4, 25, "right"),  "P024": (52, -4, "left"),   "P245": (-18, -26, "center"),
        "P183": (-18, -51, "center"), "P248": (16, -9, "left"),
    }
    for r in rows_5bc:
        mk, col = cat_style[r["strategy"]]
        lbl_arg = r["strategy"] if r["strategy"] not in used_c else None
        used_c.add(r["strategy"])
        ax3.scatter([r["drop_kres_pct"]], [r["d_muW_pct"]], s=68, color=col,
                    edgecolors=PAL["edge"], lw=0.8, marker=mk, zorder=4, label=lbl_arg)
        if r["pid"] in ann_c:
            tx, ty, ha = ann_c[r["pid"]]
            ax3.annotate(r["study"], xy=(r["drop_kres_pct"], r["d_muW_pct"]), xytext=(tx, ty), textcoords="data",
                         fontsize=7.0, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#718096", lw=0.6, shrinkA=1, shrinkB=4), zorder=8)

    ax3.set_xlim(-35, 86); ax3.set_ylim(-55, 36)
    ax3.set_xlabel(r"RT $\kappa_{\mathrm{res}}$ reduction $-\Delta\kappa_{\mathrm{res}}/\kappa_{\mathrm{res}}$ (%)", fontsize=9.4)
    ax3.set_ylabel(r"RT $\mu_{\mathrm{W}}$ change $\Delta\mu_{\mathrm{W}}/\mu_{\mathrm{W}}$ (%)", fontsize=9.4)
    set_panel_title(ax3, "c", "Four-quadrant decoupling breakdown", fontsize=10.0)
    ax3.legend(loc="lower right", fontsize=6.6)
    style_axes(ax3)

    save_fig_multi(fig, "Fig5_ElectroThermal_Decoupling_Panorama_3Panel_EN")


# =============================================================================
# FIGURE 6 (Ch 5): Symmetric 2-Row Hybrid Layout
# Row 1: 3 equal-height flush photos (a, b, c); Row 2: 2 Origin data plots (d, e)
# =============================================================================
def make_fig6():
    print("\n--- Building Fig 6 (EN 2-Row Hybrid) ---")
    gen_data = [
        {"study": "Qiu(2019)",     "ref": "[33]",   "dT_K": 170, "eta_pct": 4.0,  "type": "Multi-pair module", "note": "SLM 3D-printed 127-pair"},
        {"study": "Zheng(2017)",   "ref": "[29]",   "dT_K": 250, "eta_pct": 5.2,  "type": "Multi-pair module", "note": "TIFS-PAS 71-pair"},
        {"study": "Tan(2024)",     "ref": "[84]",   "dT_K": 164, "eta_pct": 5.4,  "type": "Single-leg device", "note": "Sb2Si2Te6 composite"},
        {"study": "Liu(2024)",     "ref": "[106]",  "dT_K": 200, "eta_pct": 6.0,  "type": "Single-leg device", "note": "Ti barrier (>6%)"},
        {"study": "Mansoor(2025)", "ref": "[73]",   "dT_K": 200, "eta_pct": 6.1,  "type": "Multi-pair module", "note": "N-C intercalated"},
        {"study": "Zhou(2025)",    "ref": "[31]",   "dT_K": 184, "eta_pct": 6.4,  "type": "Multi-pair module", "note": "Super-gravity 127-pair"},
        {"study": "Pang(2024)",    "ref": "[46]",   "dT_K": 200, "eta_pct": 6.5,  "type": "Multi-pair module", "note": "Gradient nanotwins 17-pair"},
        {"study": "T.Ma(2026)",    "ref": "[96]",   "dT_K": 231, "eta_pct": 7.0,  "type": "Multi-pair module", "note": "Prussian blue framework"},
        {"study": "Miao(2025)",    "ref": "[110]",  "dT_K": 227, "eta_pct": 7.1,  "type": "Multi-pair module", "note": "Ni2SbTe2 barrier"},
        {"study": "Jin(2024)",     "ref": "[25]",   "dT_K": 225, "eta_pct": 7.3,  "type": "Multi-pair module", "note": "CsPbI3 2-pair"},
        {"study": "Yu(2026)",      "ref": "[20]",   "dT_K": 250, "eta_pct": 7.3,  "type": "Multi-pair module", "note": "(In,Pb) co-doped 2-pair"},
        {"study": "Commercial ZM", "ref": "[29,31]","dT_K": 250, "eta_pct": 3.65, "type": "Commercial ZM",     "note": "ZM baseline 3.65-4.2%"},
    ]
    cool_data = [
        {"study": "Commercial ZM [33]",  "Th_K": 300, "dTmax_K": 63.1, "cat": "Commercial ZM"},
        {"study": "Qiu(2019) SLM [33]",  "Th_K": 300, "dTmax_K": 64.8, "cat": "Near-RT Th (~300 K)"},
        {"study": "Jin(2024) [25]",      "Th_K": 298, "dTmax_K": 64.0, "cat": "Near-RT Th (~300 K)"},
        {"study": "Wang(2025) [49]",     "Th_K": 300, "dTmax_K": 68.0, "cat": "Near-RT Th (~300 K)"},
        {"study": "S.I.Kim(2015) [16]",  "Th_K": 343, "dTmax_K": 81.0, "cat": "Warm Th (343-348 K)"},
        {"study": "Jin(2024) [25]",      "Th_K": 347, "dTmax_K": 81.0, "cat": "Warm Th (343-348 K)"},
        {"study": "Zhuang(2024) [10]",   "Th_K": 348, "dTmax_K": 89.3, "cat": "Warm Th (343-348 K)"},
    ]
    save_origin_csv("Fig6b_Device_PowerGen_Efficiency.csv",
                    ["study", "ref", "dT_K", "eta_pct", "type", "note"], gen_data)
    save_origin_csv("Fig6c_Device_Peltier_Cooling_dTmax.csv",
                    ["study", "Th_K", "dTmax_K", "cat"], cool_data)

    im_a = Image.open(CROPS / "fig6_top_a_dicing.png")
    im_b = Image.open(CROPS / "fig6_top_b_slm_module.png")
    im_c = Image.open(CROPS / "fig6_top_c_zhou_module.png")

    fig_w = 13.8
    margin_l, margin_r = 0.72, 0.24
    usable_w = fig_w - margin_l - margin_r
    gap_x = 0.16
    ars = [im.width / im.height for im in (im_a, im_b, im_c)]
    h1 = (usable_w - 2 * gap_x) / sum(ars)  # strictly equal height across all 3 photos!
    h2 = 4.40
    gap_y = 0.74
    margin_b, margin_t = 0.64, 0.22
    fig_h = margin_b + h2 + gap_y + h1 + margin_t

    fig = plt.figure(figsize=(fig_w, fig_h), facecolor="white")

    # Row 1: exact equal-height flush photos (a, b, c)
    y1_bot = (margin_b + h2 + gap_y) / fig_h
    x_cur = margin_l
    photo_specs = [
        (im_a, "a", [(0.015, 0.05, "left", "bottom", "ZM (cleaved)"), (0.515, 0.96, "left", "top", "SLM (intact) [33]")]),
        (im_b, "b", [(0.980, 0.96, "right", "top", "SLM modules [33]")]),
        (im_c, "c", [(0.980, 0.96, "right", "top", "Super-gravity 127-pair [31]")]),
    ]
    for (im, ltr, tags), ar in zip(photo_specs, ars):
        w_in = ar * h1
        ax = fig.add_axes([x_cur / fig_w, y1_bot, w_in / fig_w, h1 / fig_h])
        ax.imshow(np.asarray(im), interpolation="lanczos")
        ax.axis("off")
        ax.text(0.015, 0.972, ltr, transform=ax.transAxes, ha="left", va="top",
                fontsize=12.4, fontweight="bold", color="#111111",
                bbox=dict(boxstyle="square,pad=0.20", facecolor="white", edgecolor="none", alpha=0.94), zorder=15)
        for tx, ty, tha, tva, ttxt in tags:
            ax.text(tx, ty, ttxt, transform=ax.transAxes, ha=tha, va=tva,
                    fontsize=7.9, fontweight="bold", color="#111111",
                    bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.88), zorder=14)
        x_cur += w_in + gap_x

    # Row 2: equal-width side-by-side Origin data plots (d, e)
    row2_gap = 1.72
    w_d = (usable_w - row2_gap) * 0.54
    w_e = (usable_w - row2_gap) * 0.46
    ax2 = fig.add_axes([margin_l / fig_w, margin_b / fig_h, w_d / fig_w, h2 / fig_h])
    ax3 = fig.add_axes([(margin_l + w_d + row2_gap) / fig_w, margin_b / fig_h, w_e / fig_w, h2 / fig_h])

    # Panel d
    dt_grid = np.linspace(145, 265, 100)
    Tc = 300.0
    for zt_ref, col, lbl_c in [(0.7, PAL["gray"], r"$zT_{\mathrm{avg}}=0.7$ guide"),
                               (1.2, PAL["blue"], r"$zT_{\mathrm{avg}}=1.2$ guide")]:
        Th = Tc + dt_grid
        M = np.sqrt(1.0 + zt_ref * (Th + Tc) / (2.0 * Tc))
        eta = (dt_grid / Th) * (M - 1.0) / (M + Tc / Th) * 100.0
        ax2.plot(dt_grid, eta, ls="--", lw=1.0, color=col, alpha=0.72, zorder=1, label=lbl_c)

    t_style = {
        "Multi-pair module": ("o", PAL["blue"]),
        "Single-leg device": ("^", PAL["green"]),
        "Commercial ZM":     ("s", PAL["gray"]),
    }
    used_t = set()
    ann_6d = {
        "Jin(2024)": (217, 7.66, "right"),    "Yu(2026)": (256, 7.62, "right"),
        "Miao(2025)": (211, 7.06, "right"),   "T.Ma(2026)": (238, 6.72, "left"),
        "Pang(2024)": (194, 6.72, "right"),   "Zhou(2025)": (177, 6.55, "right"),
        "Mansoor(2025)": (208, 6.08, "left"), "Liu(2024)": (205, 5.62, "left"),
        "Tan(2024)": (160, 5.72, "left"),     "Zheng(2017)": (245, 4.92, "right"),
        "Qiu(2019)": (176, 4.02, "left"),     "Commercial ZM": (244, 3.45, "right"),
    }
    for row in gen_data:
        mk, col = t_style[row["type"]]
        lbl_arg = row["type"] if row["type"] not in used_t else None
        used_t.add(row["type"])
        ax2.scatter([row["dT_K"]], [row["eta_pct"]], s=76, color=col, edgecolors=PAL["edge"], lw=0.85, marker=mk, zorder=4, label=lbl_arg)
        tx, ty, ha = ann_6d[row["study"]]
        ax2.annotate(f"{row['study']} {row['ref']}", xy=(row["dT_K"], row["eta_pct"]), xytext=(tx, ty),
                     textcoords="data", fontsize=7.2, ha=ha, va="center", color="#1A202C",
                     arrowprops=dict(arrowstyle="->", color="#718096", lw=0.6, shrinkA=1, shrinkB=4), zorder=8)

    ax2.text(152, 8.18, r"Note: BST/half-Heusler segmented module [113] reaches $\eta=12\%$ ($\Delta T>500\ \mathrm{K}$)",
             fontsize=7.3, color=PAL["orange"], fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFFAF0", edgecolor=PAL["amber"], lw=0.85))
    ax2.set_xlim(148, 265); ax2.set_ylim(3.0, 8.65)
    ax2.set_xlabel(r"Operating temperature difference $\Delta T = T_{\mathrm{h}} - T_{\mathrm{c}}$ (K)", fontsize=9.6)
    ax2.set_ylabel(r"Measured conversion efficiency $\eta$ (%)", fontsize=9.6)
    set_panel_title(ax2, "d", "Single-stage p-type BST power-generation efficiency", fontsize=10.2)
    ax2.legend(loc="lower left", fontsize=7.1, ncol=2)
    style_axes(ax2)

    # Panel e
    ys = np.arange(len(cool_data))
    cols_c = [PAL["gray"] if r["cat"] == "Commercial ZM" else (PAL["blue"] if "300" in r["cat"] else PAL["orange"]) for r in cool_data]
    ax3.barh(ys, [r["dTmax_K"] for r in cool_data], height=0.58, color=cols_c, edgecolor=PAL["edge"], lw=0.75, zorder=3)
    for y, r in zip(ys, cool_data):
        ax3.text(r["dTmax_K"] + 1.4, y, f"{r['dTmax_K']:.1f} K ($T_{{\\mathrm{{h}}}}$={r['Th_K']} K)",
                 va="center", ha="left", fontsize=7.5, color="#1A202C", fontweight="bold")

    handles_c = [
        Patch(facecolor=PAL["orange"], edgecolor=PAL["edge"], lw=0.7, label=r"$T_{\mathrm{h}}\approx 343$–$348\ \mathrm{K}$"),
        Patch(facecolor=PAL["blue"],   edgecolor=PAL["edge"], lw=0.7, label=r"$T_{\mathrm{h}}\approx 300\ \mathrm{K}$"),
        Patch(facecolor=PAL["gray"],   edgecolor=PAL["edge"], lw=0.7, label="Commercial ZM"),
    ]
    ax3.set_yticks(ys)
    ax3.set_yticklabels([r["study"] for r in cool_data], fontsize=8.0)
    ax3.set_xlim(0, 134); ax3.set_ylim(-0.6, 8.05)
    ax3.set_xlabel(r"Maximum cooling temperature drop $\Delta T_{\mathrm{max}}$ (K)", fontsize=9.6)
    set_panel_title(ax3, "e", "Single-stage Peltier cooling performance", fontsize=10.2)
    ax3.legend(handles=handles_c, loc="upper left", fontsize=7.2, ncol=2, columnspacing=0.9, handlelength=1.4)
    style_axes(ax3, grid_axis="x")

    save_fig_multi(fig, "Fig6_Processing_and_Device_Translation_EN")


# =============================================================================
# FIGURE 7 (Ch 6): Endpoints, Nested Waterfall & Peak-Shift Divergence
# =============================================================================
def make_fig7():
    print("\n--- Building Fig 7 (EN) ---")
    ep_rows = {r["subset"]: r for r in load_csv(V3 / "05_statistical_reanalysis/endpoints_separated_summary.csv")}
    wf_rt = load_csv(V3 / "05_statistical_reanalysis/waterfall_nested_RT_primary.csv")
    wf_pk = load_csv(V3 / "05_statistical_reanalysis/waterfall_nested_peak_secondary.csv")
    master = load_csv(V3 / "03_reconstructed_database/v3_primary_master_53.csv")

    groups = [
        ("Tier 1: Co-dir. single-factor\n(all eligible)",       "Primary_RT_295_305K_Tier1",              "Secondary_Peak_OwnT_Tier1"),
        ("Tier 1: Co-dir. single-factor\n(excl. high-T shift)", "Sens_RT_295_305K_Tier1_ExclP245",        None),
        ("Tier 2: Co-dir. multi-factor\n(co-varied route)",     "Primary_RT_295_305K_Tier2",              "Secondary_Peak_OwnT_Tier2"),
        ("Tier 3: Unreported axis\n(all unadjusted)",           "Primary_RT_295_305K_Tier3",              "Secondary_Peak_OwnT_Tier3"),
        ("Tier 3: Single-factor subset\n(apples-to-apples)",    "Sens_RT_295_305K_Tier3_SF_ExclP222",     None),
        ("All paired studies\n(pooled benchmark)",              "Primary_RT_295_305K_AllPaired",          "Secondary_Peak_OwnT_AllValid"),
    ]
    rows_7a = []
    for glbl, krt, kpk in groups:
        for ep_name, k in [("Matched_RT_295_305K", krt), ("Own_Peak", kpk)]:
            if k and k in ep_rows:
                r = ep_rows[k]
                rows_7a.append({
                    "group": glbl.replace("\n", " "), "endpoint": ep_name, "n": r["n"],
                    "geom_mean_gain_pct": round(float(r["geom_mean_gain_pct"]), 2),
                    "boot_ci95_lo_pct": round(float(r["bca_mean_ci95_lo_pct"]), 2),
                    "boot_ci95_hi_pct": round(float(r["bca_mean_ci95_hi_pct"]), 2),
                })
    save_origin_csv("Fig7a_Tier_Endpoints_Summary.csv",
                    ["group", "endpoint", "n", "geom_mean_gain_pct", "boot_ci95_lo_pct", "boot_ci95_hi_pct"], rows_7a)

    gate_en = ["Bulk corpus", "Paired ctrl", "Valid endpoint", "RT alg. OK", "Co-directional", "Single-factor",
               "Gain > 0%", "Gain > 15%", "Gain > 20%", "Ctrl ≥ 0.90", "Ctrl ≥ 1.00", "Repeatable"]
    rows_7b = [{"step": i, "gate": g, "n_RT_primary": int(rt["numerator"]), "n_peak_secondary": int(pk["numerator"])}
               for i, (g, rt, pk) in enumerate(zip(gate_en, wf_rt, wf_pk))]
    save_origin_csv("Fig7b_Nested_Waterfall_Counts.csv", ["step", "gate", "n_RT_primary", "n_peak_secondary"], rows_7b)

    t1_pts = []
    for r in master:
        if r["rigor_tier"] == "Tier1_Strict_CoDir_SingleFactor" and r["rt_window_compliant"] == "True":
            if r["delta_T_max_K"] and r["lnR_zT_max"] and r["lnR_zT_RT"]:
                dt = float(r["delta_T_max_K"])
                diff = (math.exp(float(r["lnR_zT_max"])) - math.exp(float(r["lnR_zT_RT"]))) * 100.0
                rtg = (math.exp(float(r["lnR_zT_RT"])) - 1.0) * 100.0
                t1_pts.append({"pid": r["paper_code"], "study": short_author_year(r["first_author"], r["pub_year"], r["paper_code"]),
                               "delta_Tmax_K": dt, "peak_minus_RT_pp": round(diff, 2), "RT_gain_pct": round(rtg, 2)})
    save_origin_csv("Fig7c_Tier1_PeakShift_Divergence.csv",
                    ["study", "delta_Tmax_K", "peak_minus_RT_pp", "RT_gain_pct"],
                    [{k: p[k] for k in ["study", "delta_Tmax_K", "peak_minus_RT_pp", "RT_gain_pct"]} for p in t1_pts])

    fig = plt.figure(figsize=(16.0, 5.5), facecolor="white")
    gs = fig.add_gridspec(1, 3, width_ratios=[1.18, 1.08, 1.04], wspace=0.28,
                          left=0.148, right=0.985, top=0.87, bottom=0.20)

    # Panel a
    ax1 = fig.add_subplot(gs[0, 0])
    y_pos = np.arange(len(groups))[::-1]
    ax1.axvline(0, color=PAL["slate"], lw=0.95, zorder=1)
    ax1.axvline(20, color=PAL["red"], lw=1.1, ls="--", zorder=1)
    ax1.text(18.5, len(groups) - 0.12, "20% ref. →", fontsize=7.5, color=PAL["red"], fontweight="bold",
             va="center", ha="right", bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.88))

    for i, (_, k_rt, k_pk) in enumerate(groups):
        y = y_pos[i]
        if i in (1, 4):
            ax1.axhspan(y - 0.42, y + 0.42, color="#EDF2F7", alpha=0.65, zorder=0)
        if k_rt and k_rt in ep_rows:
            r = ep_rows[k_rt]
            gm, lo, hi, n = float(r["geom_mean_gain_pct"]), float(r["bca_mean_ci95_lo_pct"]), float(r["bca_mean_ci95_hi_pct"]), int(r["n"])
            yy = y + (0.15 if k_pk else 0.0)
            ax1.errorbar(gm, yy, xerr=[[gm - lo], [hi - gm]], fmt="o", color=PAL["blue"], ecolor=PAL["blue"],
                         markeredgecolor=PAL["edge"], markeredgewidth=0.7, elinewidth=1.6, capsize=3.5, markersize=6.4, zorder=4,
                         label="Matched RT 295–305 K (95% CI)" if i == 0 else None)
            ax1.text(hi + 1.8, yy, f"+{gm:.1f}% (n={n})", va="center", ha="left", fontsize=7.4, color=PAL["blue"], fontweight="bold")
        if k_pk and k_pk in ep_rows:
            r = ep_rows[k_pk]
            gm, lo, hi, n = float(r["geom_mean_gain_pct"]), float(r["bca_mean_ci95_lo_pct"]), float(r["bca_mean_ci95_hi_pct"]), int(r["n"])
            yy = y - 0.17
            ax1.errorbar(gm, yy, xerr=[[gm - lo], [hi - gm]], fmt="s", color=PAL["orange"], ecolor=PAL["orange"],
                         markeredgecolor=PAL["edge"], markeredgewidth=0.7, elinewidth=1.6, capsize=3.5, markersize=6.0, zorder=4,
                         label=r"Own peak $zT_{\mathrm{max}}$ (95% CI)" if i == 0 else None)
            ax1.text(hi + 1.8, yy, f"+{gm:.1f}% (n={n})", va="center", ha="left", fontsize=7.4, color=PAL["orange"])

    ax1.set_yticks(y_pos); ax1.set_yticklabels([g[0] for g in groups], fontsize=7.8)
    ax1.set_xlim(-15, 122); ax1.set_ylim(-0.65, len(groups) + 0.08)
    ax1.set_xlabel(r"Geometric mean $zT$ gain vs. within-paper control (%)", fontsize=9.4)
    set_panel_title(ax1, "a", "RT vs. peak gain across rigor tiers", fontsize=10.2)
    ax1.legend(loc="upper right", fontsize=7.1)
    style_axes(ax1, grid_axis="x")

    # Panel b
    ax2 = fig.add_subplot(gs[0, 1])
    n_rt = [r["n_RT_primary"] for r in rows_7b]
    n_pk = [r["n_peak_secondary"] for r in rows_7b]
    xs = np.arange(len(gate_en))
    ax2.plot(xs, n_pk, marker="s", color=PAL["orange"], markeredgecolor=PAL["edge"], markeredgewidth=0.7, lw=2.0, markersize=6.0, label=r"Secondary: own peak $zT_{\mathrm{max}}$")
    ax2.plot(xs, n_rt, marker="o", color=PAL["blue"], markeredgecolor=PAL["edge"], markeredgewidth=0.7, lw=2.0, markersize=6.2, label="Primary: matched RT (295–305 K)")
    ax2.fill_between(xs, n_rt, n_pk, color="#FEEBC8", alpha=0.35)
    for i, (vr, vp) in enumerate(zip(n_rt, n_pk)):
        if vr == vp:
            ax2.text(i, vp + 1.8, str(vp), ha="center", va="bottom", fontsize=7.6, color="#1A202C", fontweight="bold")
        else:
            dx_p = 0.25 if vp == 26 else 0.0
            ax2.text(i + dx_p, vp + 2.1, str(vp), ha="center", va="bottom", fontsize=7.6, color=PAL["orange"], fontweight="bold")
            ax2.text(i, vr - 2.6, str(vr), ha="center", va="top", fontsize=7.6, color=PAL["blue"], fontweight="bold")
    ax2.set_xticks(xs); ax2.set_xticklabels(gate_en, rotation=38, ha="right", fontsize=7.6)
    ax2.set_ylim(-5.5, 65)
    ax2.set_ylabel(r"Retained studies (strictly nested $S_{n+1}\subseteq S_n$)", fontsize=9.4)
    set_panel_title(ax2, "b", "Strictly nested screening waterfall", fontsize=10.2)
    ax2.legend(loc="upper right", fontsize=7.3)
    style_axes(ax2)

    # Panel c
    ax3 = fig.add_subplot(gs[0, 2])
    dts = np.array([p["delta_Tmax_K"] for p in t1_pts])
    diffs = np.array([p["peak_minus_RT_pp"] for p in t1_pts])
    slope, intercept, r_val, _, _ = stats.linregress(dts, diffs)
    rho, sp_p = stats.spearmanr(dts, diffs)
    ax3.axhline(0, color=PAL["gray"], lw=0.85, ls=":"); ax3.axvline(0, color=PAL["gray"], lw=0.85, ls=":")
    xfit = np.linspace(-10, 165, 100)
    ax3.plot(xfit, slope * xfit + intercept, color=PAL["blue"], lw=1.6, ls="--", alpha=0.85)
    for p in t1_pts:
        col = PAL["red"] if p["RT_gain_pct"] < 0 else PAL["blue"]
        mk = "v" if p["RT_gain_pct"] < 0 else "o"
        ax3.scatter([p["delta_Tmax_K"]], [p["peak_minus_RT_pp"]], s=68, color=col, marker=mk, edgecolors=PAL["edge"], lw=0.8, zorder=4)
    ax3.scatter([], [], s=56, color=PAL["blue"], marker="o", edgecolors=PAL["edge"], lw=0.8, label=r"RT gain ($\Delta zT_{\mathrm{RT}} > 0$)")
    ax3.scatter([], [], s=56, color=PAL["red"], marker="v", edgecolors=PAL["edge"], lw=0.8, label=r"RT trade-off ($\Delta zT_{\mathrm{RT}} < 0$)")
    ann_c = {
        "P245": (146, 17.5, "right"), "P248": (116, 40.5, "right"), "P278": (85, 34.8, "left"),
        "P250": (88, 19.5, "left"),   "P202": (48, 27.0, "center"), "P205": (66, 9.2, "left"),
        "P051": (60, 0.8, "left"),    "P007": (4, 17.5, "left"),    "P214": (17, -2.5, "left"),
        "P001": (17, -7.8, "left"),
    }
    for p in t1_pts:
        if p["pid"] in ann_c:
            tx, ty, ha = ann_c[p["pid"]]
            ax3.annotate(p["study"], xy=(p["delta_Tmax_K"], p["peak_minus_RT_pp"]), xytext=(tx, ty),
                         textcoords="data", fontsize=7.2, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#4A5568", lw=0.7, shrinkA=1, shrinkB=4), zorder=8)
    sp_txt = "P < 0.001" if sp_p < 0.001 else f"P = {sp_p:.3f}"
    ax3.text(0.04, 0.94, f"Tier 1 RT-compliant ($n={len(t1_pts)}$)\nSpearman $\\rho = {rho:.2f}$ (${sp_txt}$)\nPearson $r = {r_val:.2f}$",
             transform=ax3.transAxes, va="top", ha="left", fontsize=7.5,
             bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#CBD5E0", lw=0.85))
    ax3.set_xlim(-15, 168); ax3.set_ylim(-14, 48)
    ax3.set_xlabel(r"Peak-temperature shift $\Delta T_{\mathrm{max}} = T_{\mathrm{max,mod}} - T_{\mathrm{max,ctrl}}$ (K)", fontsize=9.2)
    ax3.set_ylabel("Peak gain minus RT gain (pp)", fontsize=9.4)
    set_panel_title(ax3, "c", "Peak-shift-driven endpoint divergence", fontsize=10.2)
    ax3.legend(loc="lower right", fontsize=7.2)
    style_axes(ax3)

    save_fig_multi(fig, "Fig7_Nested_Waterfall_and_Endpoints_EN")


# =============================================================================
# FIGURE 8 (Ch 6): Lorenz-Number Model Sensitivity
# =============================================================================
def make_fig8():
    print("\n--- Building Fig 8 (EN) ---")
    denoms = load_csv(V3 / "04_transport_physics_reassessment/lorenz_denominators_summary.csv")
    scenD = load_csv(V3 / "04_transport_physics_reassessment/lorenz_scenario_D_common_f.csv")
    scenE = load_csv(V3 / "04_transport_physics_reassessment/lorenz_scenario_E_asym_2d.csv")
    master = {r["paper_code"]: r for r in load_csv(V3 / "03_reconstructed_database/v3_primary_master_53.csv")}

    denom_labels = {
        "D1_all_complete_transport":         "D1 Complete RT transport",
        "D2_author_claimed_kL_drop":         "D2 Author-claimed drop",
        "D3_author_reported_kL_drop_ge15":   "D3 Reported drop ≥15%",
        "D4_spb_recalc_kres_drop_ge15":      "D4 SPB recalc ≥15%",
        "D5_spb_ge15_strict_codirectional":  "D5 SPB ≥15% & co-dir.",
        "D6_spb_ge15_tier1_single_factor":   "D6 SPB ≥15% & Tier 1",
        "D7_spb_ge15_tier1_rt_295_305K":     "D7 Tier 1 & 295–305 K",
        "D8_spb_ge15_direction_unspecified": "D8 SPB ≥15% & unrep. axis",
    }

    rows_8a = [{
        "cohort": denom_labels[r["denominator_set"]], "N": int(r["N"]),
        "n_robust_f070_100": int(r["n_robust_all_f070_100"]),
        "pct_robust_f070_100": float(r["pct_robust_all_f070_100"]),
        "n_high_conf_scenF": int(r["n_robust_high_conf_scenF"]),
        "pct_high_conf_scenF": round(100.0 * int(r["n_robust_high_conf_scenF"]) / int(r["N"]), 1),
    } for r in denoms]
    save_origin_csv("Fig8a_Lorenz_8Denominators.csv",
                    ["cohort", "N", "n_robust_f070_100", "pct_robust_f070_100", "n_high_conf_scenF", "pct_high_conf_scenF"], rows_8a)

    d7_pids = [x.strip() for x in [r for r in denoms if r["denominator_set"] == "D7_spb_ge15_tier1_rt_295_305K"][0]["paper_ids"].split(";") if x.strip()]
    traj = {}
    for r in scenD:
        pid = f"P{int(r['paper_id']):03d}"
        fv = float(r["f_common"])
        if pid in d7_pids and 0.699 <= fv <= 1.001:
            traj.setdefault(pid, []).append((round(fv, 2), round(float(r["R_kres"]), 4)))
    rows_8b = []
    for pid in d7_pids:
        m = master[pid]
        disp = short_author_year(m["first_author"], m["pub_year"], pid)
        pts = sorted(traj[pid])
        rob = all(v <= 0.85 for _, v in pts)
        row_d = {"study": disp, "robust_all_f070_100": rob}
        for fv, rv in pts:
            row_d[f"f_{fv:.2f}"] = rv
        rows_8b.append(row_d)
    f_cols = [f"f_{v:.2f}" for v in [0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00]]
    save_origin_csv("Fig8b_D7_Lorenz_Trajectories.csv", ["study", "robust_all_f070_100"] + f_cols, rows_8b)

    f_vals = sorted({round(float(r["f_ctrl"]), 2) for r in scenE if 0.699 <= float(r["f_ctrl"]) <= 1.001})
    f_idx = {v: i for i, v in enumerate(f_vals)}
    grid = np.zeros((len(f_vals), len(f_vals)), dtype=int)
    for r in scenE:
        pid = f"P{int(r['paper_id']):03d}"
        if pid not in d7_pids: continue
        fc, fm = round(float(r["f_ctrl"]), 2), round(float(r["f_mod"]), 2)
        if fc in f_idx and fm in f_idx and r["admissible"] == "True" and r["drop_ge_15"] == "True":
            grid[f_idx[fm], f_idx[fc]] += 1
    rows_8c = [{"f_mod": fm, **{f"f_ctrl_{fc:.2f}": int(grid[iy, ix]) for ix, fc in enumerate(f_vals)}} for iy, fm in enumerate(f_vals)]
    save_origin_csv("Fig8c_D7_2D_Asym_PassCounts.csv", ["f_mod"] + [f"f_ctrl_{fc:.2f}" for fc in f_vals], rows_8c)

    fig = plt.figure(figsize=(16.0, 5.6), facecolor="white")
    gs = fig.add_gridspec(1, 3, width_ratios=[1.22, 1.18, 1.00], wspace=0.31,
                          left=0.165, right=0.975, top=0.87, bottom=0.13)

    # Panel a
    ax1 = fig.add_subplot(gs[0, 0])
    ys = np.arange(len(denoms))[::-1]
    h = 0.36
    for i, r in enumerate(denoms):
        y = ys[i]
        N = int(r["N"])
        p_all = float(r["pct_robust_all_f070_100"])
        n_all = int(r["n_robust_all_f070_100"])
        n_hc = int(r["n_robust_high_conf_scenF"])
        p_hc = 100.0 * n_hc / N
        if r["denominator_set"] == "D7_spb_ge15_tier1_rt_295_305K":
            ax1.axhspan(y - 0.46, y + 0.46, color="#FFF5F5", alpha=0.85, zorder=0)
        ax1.barh(y + h / 2, p_all, height=h, color=PAL["blue"], edgecolor=PAL["edge"], lw=0.7,
                 label=r"Common scaling $f\in[0.70, 1.00]$ ($\geq 15\%$)" if i == 0 else None, zorder=3)
        ax1.barh(y - h / 2, p_hc, height=h, color=PAL["green"], edgecolor=PAL["edge"], lw=0.7,
                 label=r"Correlated-error Scenario F ($P\geq 80\%$)" if i == 0 else None, zorder=3)
        ax1.text(p_all + 1.5, y + h / 2, f"{n_all}/{N} ({p_all:.0f}%)", va="center", ha="left", fontsize=7.2, color=PAL["blue"], fontweight="bold")
        ax1.text(p_hc + 1.5, y - h / 2, f"{n_hc}/{N} ({p_hc:.0f}%)", va="center", ha="left", fontsize=7.2, color=PAL["green"])

    ax1.set_yticks(ys)
    ax1.set_yticklabels([f"{denom_labels[r['denominator_set']]} (N={r['N']})" for r in denoms], fontsize=7.8)
    ax1.set_xlim(0, 130); ax1.set_ylim(-0.65, 8.75)
    ax1.set_xlabel(r"Studies sustaining $\geq 15\%$ $\kappa_{\mathrm{res}}$ reduction (%)", fontsize=9.4)
    set_panel_title(ax1, "a", "Robustness across all 8 denominator cohorts", fontsize=10.2)
    ax1.legend(loc="upper right", fontsize=7.0)
    style_axes(ax1, grid_axis="x")

    # Panel b
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.axhline(0.85, color=PAL["red"], ls="--", lw=1.3, zorder=2)
    ax2.text(1.005, 0.908, "15% drop threshold\n($R_{\\kappa_{\\mathrm{res}}} = 0.85$)", fontsize=7.4, color=PAL["red"],
             fontweight="bold", va="center", ha="right",
             bbox=dict(boxstyle="round,pad=0.20", facecolor="white", edgecolor="#FEB2B2", alpha=0.95))
    ax2.annotate("", xy=(0.96, 0.852), xytext=(0.96, 0.885), arrowprops=dict(arrowstyle="->", color=PAL["red"], lw=1.0))
    ax2.axhspan(0.455, 0.85, color="#F0FFF4", alpha=0.42, zorder=0)
    ax2.axhspan(0.85, 0.965, color="#FFF5F5", alpha=0.38, zorder=0)

    end_pts = []
    rl, sl = False, False
    for pid in d7_pids:
        pts = sorted(traj[pid])
        fs, rs = [p[0] for p in pts], [p[1] for p in pts]
        is_rob = all(v <= 0.85 for v in rs)
        col = PAL["green"] if is_rob else PAL["orange"]
        ls, mk = ("-", "o") if is_rob else ("--", "s")
        leg = None
        if is_rob and not rl: leg, rl = r"Robust (4/10, $\geq 15\%$ across all $f$)", True
        elif not is_rob and not sl: leg, sl = "Model-sensitive (6/10, narrows <15%)", True
        ax2.plot(fs, rs, color=col, ls=ls, lw=1.8, marker=mk, markeredgecolor=PAL["edge"], markeredgewidth=0.6, markersize=4.6, zorder=3, label=leg)
        m = master[pid]
        end_pts.append((rs[0], short_author_year(m["first_author"], m["pub_year"], pid), col, pid))

    end_pts.sort(key=lambda t: t[0])
    rob_pts = [p for p in end_pts if p[2] == PAL["green"]]
    sens_pts = [p for p in end_pts if p[2] != PAL["green"]]
    placed, ry = [], []
    for yr, disp, col, pid in rob_pts:
        ya = yr if not ry else max(yr, ry[-1] + 0.026)
        ry.append(ya); placed.append((yr, disp, col, pid, ya))
    for (yr, disp, col, pid), ya in zip(sens_pts, [0.818, 0.840, 0.868, 0.893, 0.918, 0.943]):
        placed.append((yr, disp, col, pid, ya))
    for yr, disp, col, pid, ya in placed:
        ax2.plot([0.692, 0.700], [ya, yr], color=col, lw=0.75, alpha=0.75)
        ax2.text(0.689, ya, disp, va="center", ha="right", fontsize=7.2, color=col, fontweight="bold")

    ax2.set_xlim(0.560, 1.015); ax2.set_ylim(0.455, 0.965)
    ax2.set_xticks([0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00])
    ax2.set_xlabel(r"Common inelastic Lorenz scaling $f = L / L_{\mathrm{SPB}}$", fontsize=9.4)
    ax2.set_ylabel(r"Residual ratio $R_{\kappa_{\mathrm{res}}} = \kappa_{\mathrm{res,mod}} / \kappa_{\mathrm{res,ctrl}}$", fontsize=9.4)
    set_panel_title(ax2, "b", r"$R_{\kappa_{\mathrm{res}}}(f)$ trajectories for cohort D7 ($n=10$)", fontsize=10.2)
    ax2.legend(loc="lower right", fontsize=7.2)
    style_axes(ax2)

    # Panel c
    ax3 = fig.add_subplot(gs[0, 2])
    im = ax3.imshow(grid, origin="lower", cmap="YlGn", vmin=0, vmax=10, aspect="equal")
    n_f = len(f_vals)
    for iy in range(n_f):
        for ix in range(n_f):
            val = grid[iy, ix]
            ax3.text(ix, iy, str(val), ha="center", va="center", fontsize=8.3,
                     color="white" if val >= 7 else "#1A202C", fontweight="bold")
    ax3.plot([-0.5, n_f - 0.5], [-0.5, n_f - 0.5], color="#1A202C", ls="-", lw=1.3, label=r"Common ($f_{\mathrm{mod}}=f_{\mathrm{ctrl}}$)")
    ax3.plot([-0.5, n_f - 3.5], [2.5, n_f - 0.5], color=PAL["red"], ls="--", lw=1.2, label=r"Admissible ($|\Delta f|\leq 0.15$)")
    ax3.plot([2.5, n_f - 0.5], [-0.5, n_f - 3.5], color=PAL["red"], ls="--", lw=1.2)
    cb = fig.colorbar(im, ax=ax3, fraction=0.046, pad=0.03)
    cb.set_label(r"Studies passing $\geq 15\%$ drop (out of 10)", fontsize=8.3)
    cb.ax.tick_params(labelsize=7.8, direction="in")
    ax3.set_xticks(range(n_f)); ax3.set_yticks(range(n_f))
    ax3.set_xticklabels([f"{v:.2f}" for v in f_vals], fontsize=8.0, rotation=35)
    ax3.set_yticklabels([f"{v:.2f}" for v in f_vals], fontsize=8.0)
    ax3.set_xlabel(r"Control Lorenz scaling $f_{\mathrm{ctrl}}$", fontsize=9.4)
    ax3.set_ylabel(r"Modified Lorenz scaling $f_{\mathrm{mod}}$", fontsize=9.4)
    ax3.set_title("2D asymmetric pass count (D7)", fontsize=10.2, fontweight="bold", loc="left", pad=25, x=0.06)
    ax3.text(0.0, 1.11, "c", transform=ax3.transAxes, ha="left", va="bottom", fontsize=12.6, fontweight="bold", color="#111111")
    ax3.legend(bbox_to_anchor=(0.5, 1.005), loc="lower center", ncol=2, fontsize=6.8, handlelength=1.4, columnspacing=0.7)

    save_fig_multi(fig, "Fig8_Lorenz_Model_Sensitivity_EN")


if __name__ == "__main__":
    make_fig1()
    make_fig3()
    make_fig5()
    make_fig6()
    make_fig7()
    make_fig8()
    print("\nALL 6 ENGLISH CLASS A / HYBRID FIGURES + 14 ORIGIN CSVs READY!")
