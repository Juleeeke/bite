#!/usr/bin/env python3
"""Unified Origin / top-journal visual master script for ALL Class A & Hybrid figures
in p-type BST review final v2 (Fig 1, Fig 3, Fig 5, Fig 6, Fig 7, Fig 8).

Visual Master Standard (anchored to Fig 2 / Fig 5 style):
- Unified academic palette: Steel Blue (#2B6CB0), Brick Orange (#C05621),
  Emerald Green (#2F855A), Indigo Purple (#6B46C1), Crimson Red (#C53030), Slate (#4A5568)
- Consistent black-edged markers (edgecolor='#222222', lw=0.8)
- Consistent font hierarchy, axes linewidth=0.95, top/right spines hidden, delicate dotted grid
- Exports 600 DPI PNG + editable vector PDF + SVG to figures_zh_v2/
- Exports clean OriginPro-importable CSV data tables to origin_data/
"""
import csv
import math
from pathlib import Path
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from scipy import stats

# =============================================================================
# GLOBAL UNIFIED VISUAL MASTER
# =============================================================================
plt.rcParams.update({
    "font.sans-serif": ["Heiti SC", "Arial Unicode MS", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "mathtext.fontset": "stixsans",
    "figure.dpi": 600,
    "savefig.dpi": 600,
    "axes.linewidth": 0.95,
    "xtick.major.width": 0.85,
    "ytick.major.width": 0.85,
    "xtick.labelsize": 8.6,
    "ytick.labelsize": 8.6,
    "axes.labelsize": 9.8,
    "axes.titlesize": 11.0,
    "legend.fontsize": 7.8,
    "legend.framealpha": 0.95,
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
OUT = ROOT / "gemini_track/08_review_draft_zh/figures_zh_v2"
CROPS = OUT / "_crops_350dpi"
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
    ax.grid(axis=grid_axis, ls=":", lw=0.75, color="#CBD5E0", alpha=0.85)


def short_author_year(first_author: str, year: str, pid: str = "") -> str:
    fa = (first_author or "").strip()
    parts = fa.split()
    if fa.upper().startswith("ZHONG"):
        return f"钟文龙({year})"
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
    """Group 53 paired studies into 5 clean review strategy buckets."""
    pid = row["paper_code"]
    ms = (row.get("modification_strategy") or "").lower()
    mc = (row.get("material_class") or "").lower()
    if pid in {"P024", "P025", "P096", "P020", "P102", "P259", "P011", "P159", "P004", "P147", "P196", "P204"}:
        if pid in {"P011", "P159", "P004", "P147", "P196", "P204"}:
            return "非平衡快制与先进工艺"
        return "纳米化与热变形织构"
    if pid in {"P014", "P008", "P202", "P205", "P214", "P245"}:
        return "位错阵列与应变/孪晶"
    if pid in {"P001", "P007", "P009", "P051", "P129", "P134", "P161", "P179", "P183", "P218", "P222", "P231", "P250", "P253", "P287", "P295"}:
        return "纳米复合与界面工程"
    return "本征缺陷与双极抑制"


# =============================================================================
# FIGURE 1 (Ch 1, Class A): 2008-2026 Evolution Timeline & zT_avg vs zT_RT
# =============================================================================
def make_fig1():
    print("\n--- Building Fig 1 ---")
    master = load_csv(V3 / "03_reconstructed_database/v3_primary_master_53.csv")

    # Verified Table 1 / Ch 3-5 top-journal supplement benchmarks (clearly marked as '文献补充标杆')
    supp_landmarks = [
        {"label": "Xu(2015)", "year": 2015, "zT_max": 1.36, "zT_RT": None, "zT_avg": 1.20, "T_max": 400, "cat": "纳米化与热变形织构", "src": "supplement"},
        {"label": "Hu(2020)", "year": 2020, "zT_max": 1.61, "zT_RT": None, "zT_avg": 1.47, "T_max": 390, "cat": "本征缺陷与双极抑制", "src": "supplement"},
        {"label": "Yang(2020)", "year": 2020, "zT_max": 1.60, "zT_RT": None, "zT_avg": None, "T_max": 375, "cat": "纳米复合与界面工程", "src": "supplement"},
        {"label": "Zhuang(2021)", "year": 2021, "zT_max": 1.46, "zT_RT": None, "zT_avg": None, "T_max": 375, "cat": "位错阵列与应变/孪晶", "src": "supplement"},
        {"label": "Pang(2024)", "year": 2024, "zT_max": 1.45, "zT_RT": None, "zT_avg": 1.20, "T_max": 350, "cat": "位错阵列与应变/孪晶", "src": "supplement"},
        {"label": "Zhuang(2024)", "year": 2024, "zT_max": 1.50, "zT_RT": None, "zT_avg": None, "T_max": 348, "cat": "纳米化与热变形织构", "src": "supplement"},
        {"label": "Yu(2026)", "year": 2026, "zT_max": 1.41, "zT_RT": None, "zT_avg": 1.23, "T_max": 323, "cat": "本征缺陷与双极抑制", "src": "supplement"},
    ]

    cat_style = {
        "本征缺陷与双极抑制": ("o", PAL["blue"]),
        "纳米化与热变形织构": ("D", PAL["green"]),
        "位错阵列与应变/孪晶": ("^", PAL["orange"]),
        "纳米复合与界面工程": ("s", PAL["purple"]),
        "非平衡快制与先进工艺": ("P", PAL["red"]),
    }

    rows_1a = []
    rows_1b = []
    for r in master:
        if r["rigor_tier"] == "Tier4_CrossDir_or_PhysicsFail":
            continue
        if not r["zT_max_mod"]:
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
            "study": s["label"], "year": s["year"], "strategy": s["cat"], "source": "supplement_landmark",
            "rigor_tier": "TopReview", "zT_max": s["zT_max"], "zT_RT": "", "zT_avg": s["zT_avg"] or "", "T_max_K": s["T_max"],
        })

    save_origin_csv("Fig1a_BST_Timeline_2008_2026.csv",
                    ["study", "year", "strategy", "source", "rigor_tier", "zT_max", "zT_RT", "zT_avg", "T_max_K"], rows_1a)
    save_origin_csv("Fig1b_BST_zTavg_vs_zTRT.csv",
                    ["study", "year", "strategy", "rigor_tier", "zT_RT", "zT_avg", "zT_avg_window_K", "zT_max", "T_max_K"], rows_1b)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.8, 5.4), facecolor="white",
                                   gridspec_kw={"width_ratios": [1.32, 1.0], "wspace": 0.25})
    plt.subplots_adjust(left=0.06, right=0.98, top=0.88, bottom=0.13)

    # --- Panel (a): Timeline ---
    # Commercial ZM baseline band
    ax1.axhspan(0.90, 1.08, color="#EDF2F7", alpha=0.85, zorder=0)
    ax1.text(2007.4, 0.99, "商用区熔基线\n(~0.95–1.05)", fontsize=7.5, color=PAL["slate"], va="center", ha="left")

    # Deterministic small x-jitter so same-year points stay crisp
    rng = np.random.default_rng(7)
    plotted_cats = set()
    pts_lookup = {}
    for row in rows_1a:
        yr = row["year"]
        zmax = float(row["zT_max"])
        cat = row["strategy"]
        mk, col = cat_style[cat]
        is_supp = row["source"] == "supplement_landmark"
        xj = yr + (0.0 if row["study"] in {"Poudel(2008)", "S.I.Kim(2015)", "Deng(2018,Te)", "C.Li(2020)", "Zhou(2025)"} else rng.uniform(-0.24, 0.24))
        pts_lookup[row["study"]] = (xj, zmax)

        # Vertical stem from RT to peak if paired_53 has RT
        if row["zT_RT"] != "":
            zrt = float(row["zT_RT"])
            ax1.plot([xj, xj], [zrt, zmax], color=col, lw=0.85, alpha=0.40, zorder=2)
            ax1.scatter([xj], [zrt], s=22, facecolors="white", edgecolors=col, lw=0.8, marker=mk, alpha=0.75, zorder=3)

        lbl_leg = cat if cat not in plotted_cats else None
        plotted_cats.add(cat)
        ax1.scatter([xj], [zmax], s=86 if is_supp else 66,
                    color=col, edgecolors=PAL["edge"], lw=1.1 if is_supp else 0.75,
                    marker="*" if is_supp else mk, zorder=5 if is_supp else 4, label=lbl_leg)

    # Highlight Kim 2015 -> Deng 2018 co-directional verification arrow!
    if "S.I.Kim(2015)" in pts_lookup and "Deng(2018,Te)" in pts_lookup:
        x1, y1 = pts_lookup["S.I.Kim(2015)"]
        x2, y2 = pts_lookup["Deng(2018,Te)"]
        ax1.annotate("", xy=(x2, y2 + 0.03), xytext=(x1 + 0.15, y1 - 0.04),
                     arrowprops=dict(arrowstyle="->", color=PAL["red"], lw=1.2, ls="--", connectionstyle="arc3,rad=0.18"), zorder=6)
        ax1.text(2016.9, 1.62, "同向复现\n校正", fontsize=7.2, color=PAL["red"], ha="center", fontweight="bold")

    # Key landmark annotations (zero overlap)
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

    # Legend extras for hollow RT & star supplement
    ax1.scatter([], [], s=24, facecolors="white", edgecolors=PAL["slate"], lw=0.9, marker="o", label="空心点：同文室温 $zT_{\\mathrm{RT}}$")
    ax1.scatter([], [], s=82, color=PAL["slate"], edgecolors=PAL["edge"], lw=0.9, marker="*", label="星形：补充顶刊标杆文献")

    ax1.set_xlim(2007.0, 2027.0)
    ax1.set_ylim(0.55, 2.13)
    ax1.set_xticks(range(2008, 2027, 2))
    ax1.set_xlabel("发表年份", fontsize=9.8)
    ax1.set_ylabel("热电优值（实心：峰值 $zT_{\\max}$；空心：室温 $zT_{\\mathrm{RT}}$）", fontsize=9.6)
    ax1.set_title("(a) 2008–2026 年 p 型 BST 块体性能演进轨迹", fontsize=11.0, fontweight="bold", loc="left", pad=10)
    ax1.legend(loc="lower left", fontsize=7.2, ncol=2, frameon=True)
    style_axes(ax1)

    # --- Panel (b): zT_avg vs zT_RT ---
    diag = np.linspace(0.55, 1.75, 100)
    ax2.plot(diag, diag, color=PAL["gray"], ls="--", lw=1.0, zorder=1)
    ax2.text(1.56, 1.50, "$zT_{\\mathrm{avg}} = zT_{\\mathrm{RT}}$", fontsize=7.8, color=PAL["slate"], rotation=38, ha="center")

    # Shaded dual-high zone
    ax2.axhspan(1.20, 1.78, xmin=(1.05 - 0.55) / (1.78 - 0.55), xmax=1.0, color="#F0FFF4", alpha=0.55, zorder=0)
    ax2.text(1.36, 1.53, "高宽温—高室温\n双优区间", fontsize=7.6, color=PAL["green"], ha="center", fontweight="bold")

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
        "Zhou(2025)": (1.56, 1.71, "right"),
        "Jin(2024)": (1.16, 1.47, "right"),
        "Zhao(2024)": (1.42, 1.36, "left"),
        "T.Ma(2026)": (1.49, 1.18, "left"),
        "Kumar(2025)": (1.35, 1.13, "left"),
        "Liu(2022)": (1.10, 1.32, "right"),
        "Qu(2024)": (1.03, 1.26, "right"),
        "Tan(2024)": (1.16, 1.07, "left"),
        "Lee(2022)": (0.84, 1.24, "right"),
        "Tong(2022)": (0.96, 1.07, "right"),
        "H.Qin(2022)": (0.72, 1.12, "left"),
        "Zhu(2025)": (0.75, 0.64, "left"),
    }
    for st, (tx, ty, ha) in ann_1b.items():
        if st in b_lookup:
            px, py = b_lookup[st]
            ax2.annotate(st, xy=(px, py), xytext=(tx, ty), textcoords="data",
                         fontsize=7.3, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#718096", lw=0.65, shrinkA=1, shrinkB=4), zorder=8)

    ax2.set_xlim(0.55, 1.78)
    ax2.set_ylim(0.55, 1.78)
    ax2.set_xlabel("改性样品室温 $zT_{\\mathrm{RT}}$（295–305 K）", fontsize=9.8)
    ax2.set_ylabel("宽温区平均热电优值 $zT_{\\mathrm{avg}}$（典型温窗 300–500 K）", fontsize=9.6)
    ax2.set_title("(b) 代表性体系的宽温均值 $zT_{\\mathrm{avg}}$ 与室温 $zT_{\\mathrm{RT}}$ 对比", fontsize=11.0, fontweight="bold", loc="left", pad=10)
    style_axes(ax2)

    save_fig_multi(fig, "Fig1_BST_Evolution_Timeline_and_zTavg")


# =============================================================================
# FIGURE 3 (Ch 3, Class A): Electrical Transport S-sigma & T_max vs S_RT
# =============================================================================
def make_fig3():
    print("\n--- Building Fig 3 ---")
    master = load_csv(V3 / "03_reconstructed_database/v3_primary_master_53.csv")

    rows_3a = []
    rows_3b = []
    for r in master:
        if r["rigor_tier"] == "Tier4_CrossDir_or_PhysicsFail":
            continue
        lbl = short_author_year(r["first_author"], r["pub_year"], r["paper_code"])
        if r["S_mod"] and r["sigma_mod"]:
            Sm = float(r["S_mod"])
            sigm = float(r["sigma_mod"])
            sigm_Scm = sigm / 100.0 if sigm > 1e4 else sigm
            pf = (Sm * 1e-6) ** 2 * (sigm_Scm * 100.0) * 1e3  # mW m-1 K-2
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

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.8, 5.4), facecolor="white",
                                   gridspec_kw={"width_ratios": [1.18, 1.0], "wspace": 0.25})
    plt.subplots_adjust(left=0.06, right=0.98, top=0.88, bottom=0.13)

    # --- Panel (a): S vs sigma with PF and mu_W iso-contours ---
    # Shaded cooling & generation windows
    ax1.axvspan(195, 230, color="#EBF8FF", alpha=0.55, zorder=0)
    ax1.text(212.5, 1620, "近室温制冷\n优选窗口\n(195–230)", ha="center", va="top",
             fontsize=7.6, color=PAL["blue"], fontweight="bold")
    ax1.axvspan(130, 175, color="#FFFAF0", alpha=0.65, zorder=0)
    ax1.text(152.5, 1620, "重掺中低温\n发电偏置区\n(<175)", ha="center", va="top",
             fontsize=7.6, color=PAL["orange"], fontweight="bold")

    s_grid = np.linspace(132, 295, 300)
    # PF iso-contours (mW m-1 K-2): PF = S^2 * sigma -> sigma_Scm = PF*1e-3 / ((S*1e-6)^2 * 100) = PF * 1e7 / S^2
    for pf_val, lx in [(2.5, 278), (3.5, 278), (4.5, 260), (5.5, 236)]:
        sig_line = pf_val * 1e7 / (s_grid ** 2)
        mask = (sig_line >= 180) & (sig_line <= 1680)
        ax1.plot(s_grid[mask], sig_line[mask], ls="--", lw=0.9, color=PAL["gray"], zorder=1)
        sy = pf_val * 1e7 / (lx ** 2)
        if 200 <= sy <= 1600:
            ax1.text(lx, sy + 28, f"$PF={pf_val:.1f}$", fontsize=7.2, color=PAL["slate"], ha="center", rotation=-22)

    # mu_W iso-contours (Snyder 2020 at T=300 K): sigma_Scm = mu_W / (331e-3 * term) -> wait:
    # mu_W = 331 * (sigma_Scm / 1000) * term  (since rho_mOhm_cm = 1000 / sigma_Scm)
    kB_e = 86.17333262
    Sr = s_grid / kB_e
    term = (np.exp(Sr - 2.0) / (1.0 + np.exp(-5.0 * (Sr - 1.0)))) + ((3.0 / np.pi**2) * Sr / (1.0 + np.exp(5.0 * (Sr - 1.0))))
    for muw_val, lx, col in [(350, 272, PAL["green"]), (500, 245, PAL["blue"])]:
        sig_mu = (muw_val / (0.331 * term))
        mask = (sig_mu >= 180) & (sig_mu <= 1680)
        ax1.plot(s_grid[mask], sig_mu[mask], ls="-.", lw=1.05, color=col, alpha=0.72, zorder=1)
        idx_l = np.argmin(np.abs(s_grid - lx))
        if 220 <= sig_mu[idx_l] <= 1550:
            ax1.text(lx, sig_mu[idx_l] - 58, f"$\\mu_W={muw_val}$", fontsize=7.3, color=col, ha="center", rotation=-28, fontweight="bold")

    dir_cfg = {
        "perp_press": ("o", PAL["blue"], "严格同向：面内 ($\\perp$)"),
        "par_press": ("^", PAL["orange"], "严格同向：面外 ($\\parallel$)"),
        "isotropic_verified": ("D", PAL["green"], "各向同性验证"),
        "other": ("s", PAL["gray"], "方向未明（层级 3）"),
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
        "Zhou(2025)": (174, 1595, "center"),
        "Qu(2024)": (199, 1480, "left"),
        "Shi(2021)": (156, 1340, "right"),
        "H.Qin(2022)": (148, 1220, "left"),
        "Shin(2018)": (212, 1290, "left"),
        "C.Li(2020)": (246, 860, "left"),
        "Zhao(2024)": (252, 650, "left"),
        "Poudel(2008)": (156, 1125, "right"),
        "Lee(2022)": (160, 1020, "right"),
        "Tanvir(2024)": (270, 560, "center"),
    }
    for st, (tx, ty, ha) in ann_3a.items():
        if st in a_lookup:
            px, py = a_lookup[st]
            ax1.annotate(st, xy=(px, py), xytext=(tx, ty), textcoords="data",
                         fontsize=7.3, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#718096", lw=0.65, shrinkA=1, shrinkB=4), zorder=8)

    ax1.set_xlim(130, 298)
    ax1.set_ylim(180, 1680)
    ax1.set_xlabel("改性样品室温塞贝克系数 $S_{\\mathrm{RT}}$（$\\mu\\mathrm{V\\,K^{-1}}$）", fontsize=9.8)
    ax1.set_ylabel("改性样品室温电导率 $\\sigma_{\\mathrm{RT}}$（$\\mathrm{S\\,cm^{-1}}$）", fontsize=9.8)
    ax1.set_title("(a) 室温 $S$–$\\sigma$ 输运分布与 $PF$/$\\mu_W$ 窗口全景", fontsize=11.0, fontweight="bold", loc="left", pad=10)
    ax1.legend(loc="upper right", fontsize=7.4, frameon=True)
    style_axes(ax1)

    # --- Panel (b): T_max vs S_RT ---
    xs = np.array([r["S_RT_uVK"] for r in rows_3b])
    ys = np.array([r["T_max_K"] for r in rows_3b])
    rho_s, p_s = stats.spearmanr(xs, ys)
    slope, intercept, r_val, _, _ = stats.linregress(xs, ys)
    xfit = np.linspace(135, 290, 100)
    ax2.plot(xfit, slope * xfit + intercept, color=PAL["blue"], ls="--", lw=1.5, alpha=0.82, zorder=2)

    ax2.axhspan(295, 355, color="#EBF8FF", alpha=0.45, zorder=0)
    ax2.axhspan(375, 485, color="#FFFAF0", alpha=0.45, zorder=0)
    ax2.text(288, 349, "近室温制冷温区 ($\\leq 350\\;\\mathrm{K}$)", ha="right", va="center", fontsize=7.6, color=PAL["blue"], fontweight="bold")
    ax2.text(288, 466, "中低温发电温区 ($\\geq 375\\;\\mathrm{K}$)", ha="right", va="center", fontsize=7.6, color=PAL["orange"], fontweight="bold")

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
        "H.Qin(2022)": (156, 470, "left"),
        "Lee(2022)": (186, 434, "left"),
        "Jin(2024)": (242, 405, "left"),
        "Shin(2018)": (215, 412, "left"),
        "Qu(2024)": (164, 404, "right"),
        "Tong(2022)": (164, 370, "right"),
        "C.Li(2020)": (248, 341, "left"),
        "Zhao(2024)": (252, 359, "left"),
        "S.I.Kim(2015)": (264, 330, "left"),
        "Tanvir(2024)": (242, 297, "right"),
    }
    for st, (tx, ty, ha) in ann_3b.items():
        if st in b3_lookup:
            px, py = b3_lookup[st]
            ax2.annotate(st, xy=(px, py), xytext=(tx, ty), textcoords="data",
                         fontsize=7.3, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#718096", lw=0.65, shrinkA=1, shrinkB=4), zorder=8)

    p_str = "P < 0.001" if p_s < 0.001 else f"P = {p_s:.3f}"
    ax2.text(0.04, 0.06, f"有效改性样品 ($n={len(rows_3b)}$)\nSpearman $\\rho = {rho_s:.2f}$ (${p_str}$)\n$S_{{\\mathrm{{RT}}}}$ 越低（重掺），$T_{{\\max}}$ 显著上移",
             transform=ax2.transAxes, va="bottom", ha="left", fontsize=7.6,
             bbox=dict(boxstyle="round,pad=0.26", facecolor="white", edgecolor="#CBD5E0", lw=0.85))

    ax2.set_xlim(130, 298)
    ax2.set_ylim(290, 488)
    ax2.set_xlabel("改性样品室温塞贝克系数 $S_{\\mathrm{RT}}$（$\\mu\\mathrm{V\\,K^{-1}}$）", fontsize=9.8)
    ax2.set_ylabel("改性样品峰值温度 $T_{\\max}$（K）", fontsize=9.8)
    ax2.set_title("(b) 载流子浓度（$S_{\\mathrm{RT}}$ 代理）驱动的峰温调控规律", fontsize=11.0, fontweight="bold", loc="left", pad=10)
    style_axes(ax2)

    save_fig_multi(fig, "Fig3_Electrical_Transport_S_Sigma_and_Tmax")


# =============================================================================
# FIGURE 5 (Ch 4, Class A — 3-Panel Upgraded Master): RT/Peak, muW-kres, 4-Quadrant Decoupling
# =============================================================================
def make_fig5():
    print("\n--- Building Fig 5 ---")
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

    fig = plt.figure(figsize=(16.0, 5.4), facecolor="white")
    gs = fig.add_gridspec(1, 3, width_ratios=[1.12, 1.12, 1.05], wspace=0.29,
                          left=0.048, right=0.985, top=0.87, bottom=0.13)

    # --- Panel (a): zT_RT vs zT_max ---
    ax1 = fig.add_subplot(gs[0, 0])
    diag = np.linspace(0.55, 1.85, 100)
    ax1.plot(diag, diag, color=PAL["gray"], ls="--", lw=1.0, zorder=1)
    ax1.text(1.66, 1.58, "$zT_{\\max}=zT_{\\mathrm{RT}}$", fontsize=7.6, color=PAL["slate"], rotation=36)
    ax1.axvspan(1.15, 1.82, color="#EBF8FF", alpha=0.35, zorder=0)
    ax1.text(1.56, 0.96, "高室温制冷区\n($zT_{\\mathrm{RT}}\\geq 1.15$)", fontsize=7.6, color=PAL["blue"], ha="center", fontweight="bold")
    ax1.text(0.84, 1.58, "中低温发电偏置区\n($zT_{\\max}\\gg zT_{\\mathrm{RT}}$)", fontsize=7.6, color=PAL["orange"], ha="center", fontweight="bold")

    rts = np.array([p["zT_RT_mod"] for p in rows_5a])
    pks = np.array([p["zT_max_mod"] for p in rows_5a])
    tmx = np.array([p["T_max_mod_K"] for p in rows_5a])
    is_co = np.array([p["rigor_tier"] in ("Tier1", "Tier2") for p in rows_5a])

    ax1.scatter(rts[~is_co], pks[~is_co], c=tmx[~is_co], cmap="plasma_r", vmin=300, vmax=475,
                s=52, marker="s", alpha=0.65, edgecolors="#4A5568", lw=0.65, zorder=3, label="方向未明（层级 3）")
    sc2 = ax1.scatter(rts[is_co], pks[is_co], c=tmx[is_co], cmap="plasma_r", vmin=300, vmax=475,
                      s=72, marker="o", alpha=0.95, edgecolors=PAL["edge"], lw=0.85, zorder=4, label="严格同向（层级 1–2）")
    cb = fig.colorbar(sc2, ax=ax1, pad=0.018, fraction=0.044)
    cb.set_label("峰温 $T_{\\max}$（K）", fontsize=8.5)
    cb.ax.tick_params(labelsize=7.6)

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
    ax1.set_xlabel("改性室温 $zT_{\\mathrm{RT}}$（295–305 K）", fontsize=9.4)
    ax1.set_ylabel("改性各自峰值 $zT_{\\max}$", fontsize=9.4)
    ax1.set_title("(a) 室温性能 vs 峰值性能与峰温分化", fontsize=10.6, fontweight="bold", loc="left", pad=10)
    ax1.legend(loc="lower right", fontsize=7.3)
    style_axes(ax1)

    # --- Panel (b): mu_W vs kappa_res (focused 0.37-1.02 + Zhou edge callout) ---
    ax2 = fig.add_subplot(gs[0, 1])
    kgrid = np.linspace(0.37, 1.02, 200)
    for ratio, col, lx, rot in [(500, PAL["gray"], 0.96, 23), (750, PAL["slate"], 0.77, 32), (1000, PAL["blue"], 0.59, 40), (1250, PAL["green"], 0.415, 46)]:
        ax2.plot(kgrid, ratio * kgrid, ls="--", lw=0.85, color=col, alpha=0.75, zorder=1)
        ax2.text(lx, ratio * lx + 6, f"$\\mu_W/\\kappa_{{\\mathrm{{res}}}}={ratio}$", fontsize=7.0, color=col, rotation=rot, ha="center")

    selected_b = {"P001", "P051", "P007", "P024", "P025", "P202", "P214", "P205", "P211",
                  "P252", "P250", "P179", "P129", "P248", "P245", "P183", "P278", "P096"}
    dir_style = {
        "perp_press": ("o", PAL["blue"], "面内（$\\perp$ 压制轴）"),
        "par_press": ("^", PAL["orange"], "面外（$\\parallel$ 压制轴）"),
        "isotropic_verified": ("D", PAL["green"], "各向同性纳米化"),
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
        mk, col, dlbl = dir_style.get(r["direction"], ("o", PAL["slate"], "其他同向"))
        ax2.scatter([r["kres_ctrl"]], [r["muW_ctrl"]], s=32, facecolors="white", edgecolors=col, lw=0.95, marker=mk, alpha=0.8, zorder=3)
        ax2.annotate("", xy=(r["kres_mod"], r["muW_mod"]), xytext=(r["kres_ctrl"], r["muW_ctrl"]),
                     arrowprops=dict(arrowstyle="-|>", color=col, lw=0.95, alpha=0.50, shrinkA=3, shrinkB=4), zorder=2)
        lbl_arg = dlbl if r["direction"] not in used_b else None
        used_b.add(r["direction"])
        ax2.scatter([r["kres_mod"]], [r["muW_mod"]], s=72, color=col, edgecolors=PAL["edge"], lw=0.8, marker=mk, zorder=4, label=lbl_arg)
        if pid in ann_b:
            tx, ty, ha = ann_b[pid]
            ax2.annotate(r["study"], xy=(r["kres_mod"], r["muW_mod"]), xytext=(tx, ty), textcoords="data",
                         fontsize=7.1, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#718096", lw=0.6, shrinkA=1, shrinkB=4), zorder=8)

    ax2.annotate("Zhou(2025) [超重力]\n$\\kappa_{\\mathrm{res}}=0.19,\\;\\mu_W=558$",
                 xy=(0.372, 594), xytext=(0.405, 594), ha="left", va="center", fontsize=7.0,
                 color=PAL["orange"], fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.20", facecolor="#FFFAF0", edgecolor=PAL["amber"], lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=PAL["amber"], lw=1.3), zorder=9)
    ax2.scatter([], [], s=32, facecolors="white", edgecolors=PAL["slate"], lw=0.9, marker="o", label="空心→实心：对照→改性")
    ax2.set_xlim(0.37, 1.02); ax2.set_ylim(195, 628)
    ax2.set_xlabel("室温 SPB 残余热导率 $\\kappa_{\\mathrm{res}}$（$\\mathrm{W\\,m^{-1}\\,K^{-1}}$）", fontsize=9.4)
    ax2.set_ylabel("室温加权迁移率 $\\mu_W$（$\\mathrm{cm^2\\,V^{-1}\\,s^{-1}}$）", fontsize=9.4)
    ax2.set_title("(b) 严格同向体系的 $\\mu_W$–$\\kappa_{\\mathrm{res}}$ 演化矢量", fontsize=10.6, fontweight="bold", loc="left", pad=10)
    ax2.legend(loc="lower right", fontsize=7.1)
    style_axes(ax2)

    # --- Panel (c): 4-Quadrant Electro-Thermal Decoupling (Delta muW% vs -Delta kres%) ---
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.axhline(0, color=PAL["slate"], lw=0.9, ls="--", zorder=1)
    ax3.axvline(0, color=PAL["slate"], lw=0.9, ls="--", zorder=1)
    # Highlight Quadrant I (true synergistic decoupling: muW up AND kres down!)
    ax3.axvspan(0, 86, ymin=(0 - (-55)) / (35 - (-55)), ymax=1.0, color="#F0FFF4", alpha=0.60, zorder=0)
    ax3.text(58, 29, "Ⅰ. 电热协同解耦区\n($\\mu_W\\uparrow$ 且 $\\kappa_{\\mathrm{res}}\\downarrow$)", ha="center", va="center",
             fontsize=7.6, color=PAL["green"], fontweight="bold")
    ax3.text(46, -15, "Ⅳ. 声子散射主导区\n(微损 $\\mu_W$ 换 $\\kappa_{\\mathrm{res}}\\downarrow$)", ha="center", va="center",
             fontsize=7.4, color=PAL["blue"])
    ax3.text(-22, -40, "Ⅲ. 室温权衡/\n过量复合劣化区", ha="center", va="center", fontsize=7.4, color=PAL["red"])

    cat_style = {
        "本征缺陷与双极抑制": ("o", PAL["blue"]),
        "纳米化与热变形织构": ("D", PAL["green"]),
        "位错阵列与应变/孪晶": ("^", PAL["orange"]),
        "纳米复合与界面工程": ("s", PAL["purple"]),
        "非平衡快制与先进工艺": ("P", PAL["red"]),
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
                         fontsize=7.1, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#718096", lw=0.6, shrinkA=1, shrinkB=4), zorder=8)

    ax3.set_xlim(-35, 86); ax3.set_ylim(-55, 36)
    ax3.set_xlabel("室温残余热导降幅 $-\\Delta\\kappa_{\\mathrm{res}}/\\kappa_{\\mathrm{res}}$（%）", fontsize=9.4)
    ax3.set_ylabel("室温加权迁移率变化 $\\Delta\\mu_W/\\mu_W$（%）", fontsize=9.4)
    ax3.set_title("(c) 严格同向体系的四象限电热解耦拆解", fontsize=10.6, fontweight="bold", loc="left", pad=10)
    ax3.legend(loc="lower right", fontsize=6.9)
    style_axes(ax3)

    save_fig_multi(fig, "Fig5_ElectroThermal_Decoupling_Panorama_3Panel")


# =============================================================================
# FIGURE 6 (Ch 5, Hybrid B+A): Manufacturing/Modules Photos + Device Efficiency & Cooling
# =============================================================================
def make_fig6():
    print("\n--- Building Fig 6 ---")
    # Verified device efficiency data (all 100% verified from primary PDFs / verified abstracts in manuscript!)
    gen_data = [
        {"study": "Qiu(2019)",     "ref": "[33]", "dT_K": 170, "eta_pct": 4.0, "type": "单级多对模块", "note": "SLM 3D打印 127对"},
        {"study": "Zheng(2017)",   "ref": "[29]", "dT_K": 250, "eta_pct": 5.2, "type": "单级多对模块", "note": "TIFS-PAS 71对"},
        {"study": "Tan(2024)",     "ref": "[84]", "dT_K": 164, "eta_pct": 5.4, "type": "单腿器件",     "note": "Sb2Si2Te6 复合"},
        {"study": "Liu(2024)",     "ref": "[106]","dT_K": 200, "eta_pct": 6.0, "type": "单腿器件",     "note": "Ti 阻挡层 (>6%)"},
        {"study": "Mansoor(2025)", "ref": "[73]", "dT_K": 200, "eta_pct": 6.1, "type": "单级多对模块", "note": "N-C 插层"},
        {"study": "Zhou(2025)",    "ref": "[31]", "dT_K": 184, "eta_pct": 6.4, "type": "单级多对模块", "note": "超重力 127对"},
        {"study": "Pang(2024)",    "ref": "[46]", "dT_K": 200, "eta_pct": 6.5, "type": "单级多对模块", "note": "梯度纳米孪晶 17对"},
        {"study": "T.Ma(2026)",    "ref": "[96]", "dT_K": 231, "eta_pct": 7.0, "type": "单级多对模块", "note": "普鲁士蓝非晶框架"},
        {"study": "Miao(2025)",    "ref": "[110]","dT_K": 227, "eta_pct": 7.1, "type": "单级多对模块", "note": "Ni2SbTe2 阻挡层"},
        {"study": "Jin(2024)",     "ref": "[25]", "dT_K": 225, "eta_pct": 7.3, "type": "单级多对模块", "note": "CsPbI3 2对"},
        {"study": "Yu(2026)",      "ref": "[20]", "dT_K": 250, "eta_pct": 7.3, "type": "单级多对模块", "note": "(In,Pb)共掺 2对"},
        {"study": "商用ZM基准",    "ref": "[29,31]","dT_K": 250, "eta_pct": 3.65,"type": "商用区熔参照", "note": "ZM对照 3.65%-4.2%"},
    ]
    cool_data = [
        {"study": "商用ZM对照 [33]",    "Th_K": 300, "dTmax_K": 63.1, "cat": "商用基准"},
        {"study": "Qiu(2019) SLM [33]", "Th_K": 300, "dTmax_K": 64.8, "cat": "近室温端 (Th≈300 K)"},
        {"study": "Jin(2024) [25]",     "Th_K": 298, "dTmax_K": 64.0, "cat": "近室温端 (Th≈300 K)"},
        {"study": "Wang(2025) [49]",    "Th_K": 300, "dTmax_K": 68.0, "cat": "近室温端 (Th≈300 K)"},
        {"study": "S.I.Kim(2015) [16]", "Th_K": 343, "dTmax_K": 81.0, "cat": "温热端 (Th≈343–348 K)"},
        {"study": "Jin(2024) [25]",     "Th_K": 347, "dTmax_K": 81.0, "cat": "温热端 (Th≈343–348 K)"},
        {"study": "Zhuang(2024) [10]",  "Th_K": 348, "dTmax_K": 89.3, "cat": "温热端 (Th≈343–348 K)"},
    ]
    save_origin_csv("Fig6b_Device_PowerGen_Efficiency.csv",
                    ["study", "ref", "dT_K", "eta_pct", "type", "note"], gen_data)
    save_origin_csv("Fig6c_Device_Peltier_Cooling_dTmax.csv",
                    ["study", "Th_K", "dTmax_K", "cat"], cool_data)

    # Load Class B cropped images for Panel (a)
    im_dice = Image.open(CROPS / "fig6a_qiu2019_p9_fig9ab.png")
    im_mod1 = Image.open(CROPS / "fig6a_qiu2019_p10_fig10a.png")
    im_mod2 = Image.open(CROPS / "fig6a_zhou2025_p7_module_inset.png")

    fig = plt.figure(figsize=(15.8, 5.6), facecolor="white")
    gs_outer = fig.add_gridspec(1, 3, width_ratios=[1.05, 1.15, 1.0], wspace=0.28,
                                left=0.025, right=0.985, top=0.88, bottom=0.13)

    # --- Panel (a): Real Processing & Module Photos (nested clean 2-row GridSpec) ---
    gs_a = gridspec.GridSpecFromSubplotSpec(2, 2, subplot_spec=gs_outer[0, 0],
                                            height_ratios=[1.0, 1.15], width_ratios=[1.15, 1.0],
                                            hspace=0.18, wspace=0.08)
    axa1 = fig.add_subplot(gs_a[0, :])
    axa1.imshow(np.asarray(im_dice), interpolation="lanczos")
    axa1.set_aspect("equal"); axa1.set_xticks([]); axa1.set_yticks([])
    for sp in axa1.spines.values(): sp.set_edgecolor("#CBD5E0"); sp.set_linewidth(0.8)
    axa1.set_title("(a) 微臂切割抗崩边与实用模块实物（引自文献 [31, 33]）", fontsize=10.4, fontweight="bold", loc="left", pad=8)
    axa1.set_xlabel("0.2×0.2 mm² 微臂切割：左 ZM 解理 vs 右 SLM 3D 打印完好 [33]", fontsize=7.5, color=PAL["slate"], labelpad=3)

    axa2 = fig.add_subplot(gs_a[1, 0])
    axa2.imshow(np.asarray(im_mod1), interpolation="lanczos")
    axa2.set_aspect("equal"); axa2.set_xticks([]); axa2.set_yticks([])
    for sp in axa2.spines.values(): sp.set_edgecolor("#CBD5E0"); sp.set_linewidth(0.8)
    axa2.set_xlabel("SLM 宏/微热电模块 [33]", fontsize=7.5, color=PAL["slate"], labelpad=3)

    axa3 = fig.add_subplot(gs_a[1, 1])
    axa3.imshow(np.asarray(im_mod2), interpolation="lanczos")
    axa3.set_aspect("equal"); axa3.set_xticks([]); axa3.set_yticks([])
    for sp in axa3.spines.values(): sp.set_edgecolor("#CBD5E0"); sp.set_linewidth(0.8)
    axa3.set_xlabel("超重力 127 对发电模块 [31]", fontsize=7.5, color=PAL["slate"], labelpad=3)

    # --- Panel (b): Power Generation Efficiency vs Delta T ---
    ax2 = fig.add_subplot(gs_outer[0, 1])
    # Reference theoretical Carnot-limited ZT_avg = 1.0 and 1.3 guide curves (Tc = 300 K)
    dt_grid = np.linspace(145, 265, 100)
    Tc = 300.0
    for zt_ref, col, lbl_c in [(0.7, PAL["gray"], "$zT_{\\mathrm{avg}}=0.7$ 理论参考"),
                               (1.2, PAL["blue"], "$zT_{\\mathrm{avg}}=1.2$ 理论参考")]:
        Th = Tc + dt_grid
        M = np.sqrt(1.0 + zt_ref * (Th + Tc) / (2.0 * Tc))
        eta = (dt_grid / Th) * (M - 1.0) / (M + Tc / Th) * 100.0
        ax2.plot(dt_grid, eta, ls="--", lw=1.0, color=col, alpha=0.72, zorder=1, label=lbl_c)

    t_style = {
        "单级多对模块": ("o", PAL["blue"]),
        "单腿器件": ("^", PAL["green"]),
        "商用区熔参照": ("s", PAL["gray"]),
    }
    used_t = set()
    ann_6b = {
        "Jin(2024)": (218, 7.68, "right"),   "Yu(2026)": (256, 7.62, "right"),
        "Miao(2025)": (212, 7.06, "right"),  "T.Ma(2026)": (238, 6.72, "left"),
        "Pang(2024)": (194, 6.72, "right"),  "Zhou(2025)": (177, 6.55, "right"),
        "Mansoor(2025)": (208, 6.08, "left"),"Liu(2024)": (205, 5.62, "left"),
        "Tan(2024)": (160, 5.72, "left"),    "Zheng(2017)": (246, 4.92, "right"),
        "Qiu(2019)": (175, 4.02, "left"),    "商用ZM基准": (244, 3.45, "right"),
    }
    for row in gen_data:
        mk, col = t_style[row["type"]]
        lbl_arg = row["type"] if row["type"] not in used_t else None
        used_t.add(row["type"])
        ax2.scatter([row["dT_K"]], [row["eta_pct"]], s=76, color=col, edgecolors=PAL["edge"], lw=0.85, marker=mk, zorder=4, label=lbl_arg)
        tx, ty, ha = ann_6b[row["study"]]
        ax2.annotate(f"{row['study']} {row['ref']}", xy=(row["dT_K"], row["eta_pct"]), xytext=(tx, ty),
                     textcoords="data", fontsize=7.0, ha=ha, va="center", color="#1A202C",
                     arrowprops=dict(arrowstyle="->", color="#718096", lw=0.6, shrinkA=1, shrinkB=4), zorder=8)

    # Segmented benchmark callout at top
    ax2.text(152, 8.15, "注：BST/半哈斯勒宽温分段模块 [113] 效率可达 12%（$\\Delta T>500\\;\\mathrm{K}$）",
             fontsize=7.3, color=PAL["orange"], fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFFAF0", edgecolor=PAL["amber"], lw=0.85))

    ax2.set_xlim(148, 265); ax2.set_ylim(3.0, 8.65)
    ax2.set_xlabel("模块工作温差 $\\Delta T = T_h - T_c$（K）", fontsize=9.4)
    ax2.set_ylabel("实测热电发电转换效率 $\\eta$（%）", fontsize=9.4)
    ax2.set_title("(b) 单级 p 型 BST 发电模块实测转换效率", fontsize=10.6, fontweight="bold", loc="left", pad=10)
    ax2.legend(loc="lower left", fontsize=7.0, ncol=2)
    style_axes(ax2)

    # --- Panel (c): Single-Stage Peltier Cooling Delta T_max ---
    ax3 = fig.add_subplot(gs_outer[0, 2])
    ys = np.arange(len(cool_data))
    cols_c = [PAL["gray"] if r["cat"] == "商用基准" else (PAL["blue"] if "300" in r["cat"] else PAL["orange"]) for r in cool_data]
    bars = ax3.barh(ys, [r["dTmax_K"] for r in cool_data], height=0.58, color=cols_c, edgecolor=PAL["edge"], lw=0.75, zorder=3)
    for y, r in zip(ys, cool_data):
        ax3.text(r["dTmax_K"] + 1.2, y, f"{r['dTmax_K']:.1f} K ($T_h$={r['Th_K']} K)",
                 va="center", ha="left", fontsize=7.2, color="#1A202C", fontweight="bold")

    # Legend proxies using Patch so colors match bars exactly
    from matplotlib.patches import Patch
    handles_c = [
        Patch(facecolor=PAL["orange"], edgecolor=PAL["edge"], lw=0.7, label="热端 $T_h\\approx 343$–$348\\;\\mathrm{K}$"),
        Patch(facecolor=PAL["blue"],   edgecolor=PAL["edge"], lw=0.7, label="热端 $T_h\\approx 300\\;\\mathrm{K}$"),
        Patch(facecolor=PAL["gray"],   edgecolor=PAL["edge"], lw=0.7, label="商用区熔对照"),
    ]

    ax3.set_yticks(ys)
    ax3.set_yticklabels([r["study"] for r in cool_data], fontsize=7.8)
    ax3.set_xlim(0, 134)
    ax3.set_ylim(-0.6, 8.15)
    ax3.set_xlabel("单级制冷最大温差 $\\Delta T_{\\max}$（K）", fontsize=9.4)
    ax3.set_title("(c) 单级帕尔帖微制冷最大温差对比", fontsize=10.6, fontweight="bold", loc="left", pad=10)
    ax3.legend(handles=handles_c, loc="upper left", fontsize=6.9, ncol=2, columnspacing=0.9, handlelength=1.4)
    style_axes(ax3, grid_axis="x")

    save_fig_multi(fig, "Fig6_Processing_and_Device_Translation_Panorama")


# =============================================================================
# FIGURE 7 (Ch 6, Class A — Unified Visual Master): Endpoints, Nested Waterfall & Peak Shift
# =============================================================================
def make_fig7():
    print("\n--- Building Fig 7 ---")
    ep_rows = {r["subset"]: r for r in load_csv(V3 / "05_statistical_reanalysis/endpoints_separated_summary.csv")}
    wf_rt = load_csv(V3 / "05_statistical_reanalysis/waterfall_nested_RT_primary.csv")
    wf_pk = load_csv(V3 / "05_statistical_reanalysis/waterfall_nested_peak_secondary.csv")
    master = load_csv(V3 / "03_reconstructed_database/v3_primary_master_53.csv")

    # Export Origin CSVs for Fig 7a, 7b, 7c
    groups = [
        ("层级 1：同向单因素（全部合格）", "Primary_RT_295_305K_Tier1", "Secondary_Peak_OwnT_Tier1"),
        ("层级 1：同向单因素（去高温偏移极值）", "Sens_RT_295_305K_Tier1_ExclP245", None),
        ("层级 2：同向多因素（工艺/成分共变）", "Primary_RT_295_305K_Tier2", "Secondary_Peak_OwnT_Tier2"),
        ("层级 3：方向未报告（全部未校正）", "Primary_RT_295_305K_Tier3", "Secondary_Peak_OwnT_Tier3"),
        ("层级 3：单因素对照（去边界极值，同类可比）", "Sens_RT_295_305K_Tier3_SF_ExclP222", None),
        ("全部配对研究（汇总基准）", "Primary_RT_295_305K_AllPaired", "Secondary_Peak_OwnT_AllValid"),
    ]
    rows_7a = []
    for glbl, krt, kpk in groups:
        for ep_name, k in [("Matched_RT_295_305K", krt), ("Own_Peak", kpk)]:
            if k and k in ep_rows:
                r = ep_rows[k]
                rows_7a.append({
                    "group": glbl, "endpoint": ep_name, "n": r["n"],
                    "geom_mean_gain_pct": round(float(r["geom_mean_gain_pct"]), 2),
                    "boot_ci95_lo_pct": round(float(r["bca_mean_ci95_lo_pct"]), 2),
                    "boot_ci95_hi_pct": round(float(r["bca_mean_ci95_hi_pct"]), 2),
                })
    save_origin_csv("Fig7a_Tier_Endpoints_Summary.csv",
                    ["group", "endpoint", "n", "geom_mean_gain_pct", "boot_ci95_lo_pct", "boot_ci95_hi_pct"], rows_7a)

    gate_zh = ["入围块体文献", "具备同文对照", "有效终点数据", "室温代数无硬错", "严格电热同向", "单因素可识别",
               "增益 > 0%", "增益 > 15%", "增益 > 20%", "基线 ≥ 0.90", "基线 ≥ 1.00", "具热电重复性"]
    rows_7b = [{"step": i, "gate": g, "n_RT_primary": int(rt["numerator"]), "n_peak_secondary": int(pk["numerator"])}
               for i, (g, rt, pk) in enumerate(zip(gate_zh, wf_rt, wf_pk))]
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

    fig = plt.figure(figsize=(15.8, 5.5), facecolor="white")
    gs = fig.add_gridspec(1, 3, width_ratios=[1.15, 1.10, 1.05], wspace=0.28,
                          left=0.145, right=0.985, top=0.87, bottom=0.14)

    # Panel (a)
    ax1 = fig.add_subplot(gs[0, 0])
    y_pos = np.arange(len(groups))[::-1]
    ax1.axvline(0, color=PAL["slate"], lw=0.95, zorder=1)
    ax1.axvline(20, color=PAL["red"], lw=1.1, ls="--", zorder=1)
    ax1.text(18.5, len(groups) - 0.12, "20% 工程参考线 →", fontsize=7.6, color=PAL["red"], fontweight="bold",
             va="center", ha="right", bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.88))

    ylabels_wrap = [
        "层级 1：同向单因素\n（全部合格）",
        "层级 1：同向单因素\n（去高温偏移极值）",
        "层级 2：同向多因素\n（工艺/成分共变）",
        "层级 3：方向未报告\n（全部未校正）",
        "层级 3：单因素对照\n（去边界极值，同类可比）",
        "全部配对研究\n（汇总基准）",
    ]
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
                         label="固定室温 295–305 K（自助法 95% CI）" if i == 0 else None)
            ax1.text(hi + 1.8, yy, f"+{gm:.1f}% (n={n})", va="center", ha="left", fontsize=7.5, color=PAL["blue"], fontweight="bold")
        if k_pk and k_pk in ep_rows:
            r = ep_rows[k_pk]
            gm, lo, hi, n = float(r["geom_mean_gain_pct"]), float(r["bca_mean_ci95_lo_pct"]), float(r["bca_mean_ci95_hi_pct"]), int(r["n"])
            yy = y - 0.17
            ax1.errorbar(gm, yy, xerr=[[gm - lo], [hi - gm]], fmt="s", color=PAL["orange"], ecolor=PAL["orange"],
                         markeredgecolor=PAL["edge"], markeredgewidth=0.7, elinewidth=1.6, capsize=3.5, markersize=6.0, zorder=4,
                         label="各自峰值 $zT_{\\max}$（自助法 95% CI）" if i == 0 else None)
            ax1.text(hi + 1.8, yy, f"+{gm:.1f}% (n={n})", va="center", ha="left", fontsize=7.5, color=PAL["orange"])

    ax1.set_yticks(y_pos); ax1.set_yticklabels(ylabels_wrap, fontsize=8.0)
    ax1.set_xlim(-15, 122); ax1.set_ylim(-0.65, len(groups) + 0.08)
    ax1.set_xlabel("相对同文对照的 $zT$ 几何平均增幅（%）", fontsize=9.4)
    ax1.set_title("(a) 不同严谨度层级的室温与峰值增幅对比", fontsize=10.8, fontweight="bold", loc="left", pad=10)
    ax1.legend(loc="upper right", fontsize=7.4)
    style_axes(ax1, grid_axis="x")

    # Panel (b)
    ax2 = fig.add_subplot(gs[0, 1])
    n_rt = [r["n_RT_primary"] for r in rows_7b]
    n_pk = [r["n_peak_secondary"] for r in rows_7b]
    xs = np.arange(len(gate_zh))
    ax2.plot(xs, n_pk, marker="s", color=PAL["orange"], markeredgecolor=PAL["edge"], markeredgewidth=0.7, lw=2.0, markersize=6.0, label="次终点：各自峰值 $zT_{\\max}$")
    ax2.plot(xs, n_rt, marker="o", color=PAL["blue"], markeredgecolor=PAL["edge"], markeredgewidth=0.7, lw=2.0, markersize=6.2, label="主终点：固定室温 295–305 K")
    ax2.fill_between(xs, n_rt, n_pk, color="#FEEBC8", alpha=0.35)
    for i, (vr, vp) in enumerate(zip(n_rt, n_pk)):
        if vr == vp:
            ax2.text(i, vp + 1.8, str(vp), ha="center", va="bottom", fontsize=7.6, color="#1A202C", fontweight="bold")
        else:
            dx_p = 0.25 if vp == 26 else 0.0
            ax2.text(i + dx_p, vp + 2.1, str(vp), ha="center", va="bottom", fontsize=7.6, color=PAL["orange"], fontweight="bold")
            ax2.text(i, vr - 2.6, str(vr), ha="center", va="top", fontsize=7.6, color=PAL["blue"], fontweight="bold")
    ax2.set_xticks(xs); ax2.set_xticklabels(gate_zh, rotation=36, ha="right", fontsize=7.7)
    ax2.set_ylim(-5.5, 65)
    ax2.set_ylabel("留存研究篇数（严格嵌套 $S_{n+1}\\subseteq S_n$）", fontsize=9.4)
    ax2.set_title("(b) 严格嵌套累计筛选流程：室温 vs 峰值", fontsize=10.8, fontweight="bold", loc="left", pad=10)
    ax2.legend(loc="upper right", fontsize=7.8)
    style_axes(ax2)

    # Panel (c)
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
    ax3.scatter([], [], s=56, color=PAL["blue"], marker="o", edgecolors=PAL["edge"], lw=0.8, label="室温正增益 ($\\Delta zT_{\\mathrm{RT}} > 0$)")
    ax3.scatter([], [], s=56, color=PAL["red"], marker="v", edgecolors=PAL["edge"], lw=0.8, label="室温权衡下降 ($\\Delta zT_{\\mathrm{RT}} < 0$)")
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
                         textcoords="data", fontsize=7.4, ha=ha, va="center", color="#1A202C",
                         arrowprops=dict(arrowstyle="->", color="#4A5568", lw=0.7, shrinkA=1, shrinkB=4), zorder=8)
    sp_txt = "P < 0.001" if sp_p < 0.001 else f"P = {sp_p:.3f}"
    ax3.text(0.04, 0.94, f"层级 1 合规研究 (n={len(t1_pts)})\nSpearman $\\rho = {rho:.2f}$ (${sp_txt}$)\nPearson $r = {r_val:.2f}$",
             transform=ax3.transAxes, va="top", ha="left", fontsize=7.8,
             bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#CBD5E0", lw=0.85))
    ax3.set_xlim(-15, 168); ax3.set_ylim(-14, 48)
    ax3.set_xlabel("峰温偏移 $\\Delta T_{\\max} = T_{\\max,\\mathrm{mod}} - T_{\\max,\\mathrm{ctrl}}$（K）", fontsize=9.4)
    ax3.set_ylabel("峰值增幅与室温增幅之差（百分点）", fontsize=9.4)
    ax3.set_title("(c) 峰温上移驱动的“峰值—室温”增益背离", fontsize=10.8, fontweight="bold", loc="left", pad=10)
    ax3.legend(loc="lower right", fontsize=7.5)
    style_axes(ax3)

    save_fig_multi(fig, "Fig7_Nested_Waterfall_and_Endpoints_Unified")


# =============================================================================
# FIGURE 8 (Ch 6, Class A — Unified Visual Master): Lorenz Model Sensitivity
# =============================================================================
def make_fig8():
    print("\n--- Building Fig 8 ---")
    denoms = load_csv(V3 / "04_transport_physics_reassessment/lorenz_denominators_summary.csv")
    scenD = load_csv(V3 / "04_transport_physics_reassessment/lorenz_scenario_D_common_f.csv")
    scenE = load_csv(V3 / "04_transport_physics_reassessment/lorenz_scenario_E_asym_2d.csv")
    master = {r["paper_code"]: r for r in load_csv(V3 / "03_reconstructed_database/v3_primary_master_53.csv")}

    denom_labels = {
        "D1_all_complete_transport": "D1 完整室温输运全集",
        "D2_author_claimed_kL_drop": "D2 原文宣称热导下降",
        "D3_author_reported_kL_drop_ge15": "D3 原文报降幅 ≥15%",
        "D4_spb_recalc_kres_drop_ge15": "D4 SPB 重算降幅 ≥15%",
        "D5_spb_ge15_strict_codirectional": "D5 SPB ≥15% 且严格同向",
        "D6_spb_ge15_tier1_single_factor": "D6 SPB ≥15% 且层级 1",
        "D7_spb_ge15_tier1_rt_295_305K": "D7 层级 1 且 295–305 K",
        "D8_spb_ge15_direction_unspecified": "D8 SPB ≥15% 且方向未明",
    }

    # Export Origin CSVs for Fig 8a, 8b, 8c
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

    fig = plt.figure(figsize=(15.6, 5.6), facecolor="white")
    gs = fig.add_gridspec(1, 3, width_ratios=[1.22, 1.18, 1.00], wspace=0.32,
                          left=0.145, right=0.975, top=0.87, bottom=0.13)

    # Panel (a)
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
                 label="共同缩放 $f\\in[0.70, 1.00]$ 均 ≥15%" if i == 0 else None, zorder=3)
        ax1.barh(y - h / 2, p_hc, height=h, color=PAL["green"], edgecolor=PAL["edge"], lw=0.7,
                 label="含相关测量误差情景 F 高置信 ($P\\geq 80\\%$)" if i == 0 else None, zorder=3)
        ax1.text(p_all + 1.5, y + h / 2, f"{n_all}/{N} ({p_all:.0f}%)", va="center", ha="left", fontsize=7.3, color=PAL["blue"], fontweight="bold")
        ax1.text(p_hc + 1.5, y - h / 2, f"{n_hc}/{N} ({p_hc:.0f}%)", va="center", ha="left", fontsize=7.3, color=PAL["green"])

    ax1.set_yticks(ys)
    ax1.set_yticklabels([f"{denom_labels[r['denominator_set']]} (N={r['N']})" for r in denoms], fontsize=8.0)
    ax1.set_xlim(0, 128); ax1.set_ylim(-0.65, 8.75)
    ax1.set_xlabel("维持残余热导降幅 ≥15% 的研究占比（%）", fontsize=9.4)
    ax1.set_title("(a) 全部 8 种分母口径下的模型稳健比例", fontsize=10.8, fontweight="bold", loc="left", pad=10)
    ax1.legend(loc="upper right", fontsize=7.2)
    style_axes(ax1, grid_axis="x")

    # Panel (b)
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.axhline(0.85, color=PAL["red"], ls="--", lw=1.3, zorder=2)
    ax2.text(1.005, 0.905, "15% 降幅阈值\n($R_{\\kappa_{\\mathrm{res}}} = 0.85$)", fontsize=7.6, color=PAL["red"],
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
        if is_rob and not rl: leg, rl = "稳健通过（4/10 篇，全区间 ≥15%）", True
        elif not is_rob and not sl: leg, sl = "模型敏感（6/10 篇，降幅收窄至 <15%）", True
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
        ax2.text(0.689, ya, disp, va="center", ha="right", fontsize=7.3, color=col, fontweight="bold")

    ax2.set_xlim(0.565, 1.015); ax2.set_ylim(0.455, 0.965)
    ax2.set_xticks([0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00])
    ax2.set_xlabel("共同洛伦兹数非弹性缩放因子 $f = L / L_{\\mathrm{SPB}}$", fontsize=9.4)
    ax2.set_ylabel("残余热导率比值 $R_{\\kappa_{\\mathrm{res}}} = \\kappa_{\\mathrm{res,mod}} / \\kappa_{\\mathrm{res,ctrl}}$", fontsize=9.4)
    ax2.set_title("(b) 10 篇合规层级 1 研究的 $R_{\\kappa_{\\mathrm{res}}}(f)$ 演化轨迹", fontsize=10.8, fontweight="bold", loc="left", pad=10)
    ax2.legend(loc="lower right", fontsize=7.5)
    style_axes(ax2)

    # Panel (c)
    ax3 = fig.add_subplot(gs[0, 2])
    im = ax3.imshow(grid, origin="lower", cmap="YlGn", vmin=0, vmax=10, aspect="equal")
    n_f = len(f_vals)
    for iy in range(n_f):
        for ix in range(n_f):
            val = grid[iy, ix]
            ax3.text(ix, iy, str(val), ha="center", va="center", fontsize=8.3,
                     color="white" if val >= 7 else "#1A202C", fontweight="bold")
    ax3.plot([-0.5, n_f - 0.5], [-0.5, n_f - 0.5], color="#1A202C", ls="-", lw=1.3, label="共同缩放 ($f_{\\mathrm{mod}}=f_{\\mathrm{ctrl}}$)")
    ax3.plot([-0.5, n_f - 3.5], [2.5, n_f - 0.5], color=PAL["red"], ls="--", lw=1.2, label="物理容许带 ($|f_{\\mathrm{mod}}-f_{\\mathrm{ctrl}}|\\leq 0.15$)")
    ax3.plot([2.5, n_f - 0.5], [-0.5, n_f - 3.5], color=PAL["red"], ls="--", lw=1.2)
    cb = fig.colorbar(im, ax=ax3, fraction=0.046, pad=0.03)
    cb.set_label("通过 ≥15% 降幅篇数（满分 10 篇）", fontsize=8.5)
    cb.ax.tick_params(labelsize=8.0)
    ax3.set_xticks(range(n_f)); ax3.set_yticks(range(n_f))
    ax3.set_xticklabels([f"{v:.2f}" for v in f_vals], fontsize=8.0, rotation=35)
    ax3.set_yticklabels([f"{v:.2f}" for v in f_vals], fontsize=8.0)
    ax3.set_xlabel("对照样品缩放因子 $f_{\\mathrm{ctrl}}$", fontsize=9.4)
    ax3.set_ylabel("改性样品缩放因子 $f_{\\mathrm{mod}}$", fontsize=9.4)
    ax3.set_title("(c) 二维非对称 $(f_{\\mathrm{ctrl}}, f_{\\mathrm{mod}})$ 稳健篇数", fontsize=10.8, fontweight="bold", loc="left", pad=26)
    ax3.legend(bbox_to_anchor=(0.5, 1.01), loc="lower center", ncol=2, fontsize=6.8, handlelength=1.4, columnspacing=0.8)

    save_fig_multi(fig, "Fig8_Lorenz_Model_Sensitivity_Unified")


if __name__ == "__main__":
    make_fig1()
    make_fig3()
    make_fig5()
    make_fig6()
    make_fig7()
    make_fig8()
    print("\nALL 6 CLASS A / HYBRID FIGURES + ALL ORIGIN CSVs GENERATED SUCCESSFULLY!")
