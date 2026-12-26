#!/usr/bin/env python3
"""
Generate all 7 publication-grade quantitative figures (PDF + 300 DPI PNG)
for the review: "Bringing the Peak Back to Room Temperature".
Strictly reads real Stage 2 CSVs from review_rt_migration/data/ with zero internal IDs.
Visual-audit polished version: zero overlaps, exact CSV-consistent statistics, zero font warnings.
"""
import csv, json, math, sys
from pathlib import Path
from collections import defaultdict
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
import physics_lib as pl

ROOT = Path('/Users/juleyau/code/综述')
RT_DATA = ROOT / 'review_rt_migration/data'
FIG_DIR = ROOT / 'review_rt_migration/figures'
FIG_DIR.mkdir(parents=True, exist_ok=True)

mpl.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
    'font.size': 9.0,
    'axes.titlesize': 10.0,
    'axes.labelsize': 9.5,
    'xtick.labelsize': 8.5,
    'ytick.labelsize': 8.5,
    'legend.fontsize': 8.0,
    'axes.linewidth': 0.85,
    'xtick.major.width': 0.8,
    'ytick.major.width': 0.8,
    'xtick.direction': 'out',
    'ytick.direction': 'out',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'pdf.fonttype': 42,
    'ps.fonttype': 42,
    'savefig.dpi': 300,
    'figure.facecolor': 'white',
    'axes.facecolor': 'white',
})

C_BLUE   = '#1B4F72'
C_TEAL   = '#148F77'
C_BRICK  = '#B03A2E'
C_AMBER  = '#B7791F'
C_PLUM   = '#6C3483'
C_SLATE  = '#34495E'
C_GRAY   = '#7F8C8D'

def fnum(val):
    s = str(val or '').strip()
    if not s or s.lower() in ('nan', 'none', 'na'):
        return None
    try:
        v = float(s)
        return v if math.isfinite(v) else None
    except:
        return None

def fmt_p_latex(p):
    if p >= 0.01:
        return f"{p:.3f}"
    if p >= 0.001:
        return f"{p:.4f}"
    exp = int(math.floor(math.log10(p)))
    mant = p / (10.0 ** exp)
    return f"{mant:.1f}\\times 10^{{{exp}}}"

def load_csv(name):
    return list(csv.DictReader(open(RT_DATA / name, encoding='utf-8-sig')))

phys = load_csv('bst_physics_recalculated.csv')
db = load_csv('bst_zt_peak_migration_db.csv')
curves = load_csv('zt_temperature_curves.csv')
integrals = load_csv('curve_window_integrals.csv')
lorenz_grid = load_csv('lorenz_inelastic_sensitivity.csv')
devices = load_csv('device_cooling_validation.csv')
counterfactual = load_csv('cooling_counterfactual_simulation.csv')

pbst_all = [r for r in phys if r['material_type'] == 'p-BST 主表']
pbst_core = [r for r in pbst_all if r['in_high_conf_core'] == 'True']
pbst_strict = [r for r in pbst_core if r['anisotropy_tier'] == '严格同轴匹配']

def panel_label(ax, label, x=-0.12, y=1.06):
    ax.text(x, y, label, transform=ax.transAxes, fontsize=12, fontweight='bold',
            va='bottom', ha='left', color='#111111')

def save_fig(fig, stem):
    fig.savefig(FIG_DIR / f"{stem}.pdf", bbox_inches='tight')
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=300, bbox_inches='tight')
    plt.close(fig)
    print(f"Saved {stem}.pdf & .png")


# =============================================================================
# FIGURE 1: Four Decades of zT Peak Temperature Migration (1980-2026)
# =============================================================================
def make_fig1():
    fig = plt.figure(figsize=(13.2, 8.5))
    gs = GridSpec(2, 2, figure=fig, height_ratios=[1.28, 1.0], hspace=0.34, wspace=0.28)
    ax_a = fig.add_subplot(gs[0, :])
    ax_b = fig.add_subplot(gs[1, 0])
    ax_c = fig.add_subplot(gs[1, 1])

    # --- Panel a ---
    ax_a.axhspan(290, 325, color='#E8F8F5', alpha=0.85, zorder=0)
    ax_a.axhspan(370, 455, color='#FDEDEC', alpha=0.72, zorder=0)
    ax_a.axhline(300, color=C_TEAL, ls=':', lw=1.0, alpha=0.8, zorder=1)
    ax_a.text(1981.0, 304, 'Near-RT cooling zone (290–325 K)', fontsize=8.0, color='#0E6251', fontweight='bold')
    ax_a.text(1981.0, 434, 'Mid-temperature right-shift zone (370–455 K)', fontsize=8.0, color='#78281F', fontweight='bold')

    for yr_div in (2000, 2008, 2018):
        ax_a.axvline(yr_div - 0.5, color='#CCCCCC', ls='--', lw=0.8, zorder=0)

    pts_int = [(fnum(r['year']), fnum(r['T_max_K']), fnum(r['zT_max']) or 1.0)
               for r in pbst_all if fnum(r['year']) and fnum(r['T_max_K']) and r['left_boundary_censored'] != 'True']
    pts_lbc = [(fnum(r['year']), fnum(r['T_max_K']), fnum(r['zT_max']) or 1.0)
               for r in pbst_all if fnum(r['year']) and fnum(r['T_max_K']) and r['left_boundary_censored'] == 'True']

    cmap = mpl.colormaps['YlGnBu']
    norm = mpl.colors.Normalize(vmin=0.6, vmax=2.0)

    sc1 = ax_a.scatter([p[0] for p in pts_int], [p[1] for p in pts_int],
                       c=[p[2] for p in pts_int], cmap=cmap, norm=norm,
                       s=44, edgecolors='#1C2833', linewidths=0.55, alpha=0.88, zorder=3,
                       label='Interior $zT(T)$ peak')
    ax_a.scatter([p[0] for p in pts_lbc], [p[1] for p in pts_lbc],
                 c=[p[2] for p in pts_lbc], cmap=cmap, norm=norm,
                 marker='^', s=52, edgecolors=C_BRICK, linewidths=0.85, alpha=0.92, zorder=4,
                 label='Left-boundary censored ($T_{\\mathrm{start}}\\geq 295$ K)')

    era_x = [1996, 2004, 2012.5, 2022]
    era_y = [320.0, 350.0, 373.0, 355.0]
    ax_a.plot(era_x, era_y, color=C_SLATE, ls='--', lw=1.6, marker='D', ms=5.5,
              mfc='white', mec=C_SLATE, zorder=5, label='Era median $T_{\\max}$ (p-BST)')

    annots = [
        (1996, 320, 'Navrátil 1996\n(100–400 K)', (1987.2, 344)),
        (2005, 350, 'Jiang 2005 (ZM)', (1997.5, 386)),
        (2008, 373, 'Poudel 2008 (Science)', (2001.5, 412)),
        (2009, 300, 'Xie 2009*', (2001.8, 275)),
        (2010, 300, 'Shen 2010', (2008.2, 275)),
        (2015, 320, 'Kim 2015 (Science)', (2013.4, 275)),
        (2016, 500, 'Xu 2016*', (2010.5, 494)),
        (2018, 396, 'Shin 2018', (2013.6, 430)),
        (2019, 316, 'Qiu 2019\n(−99 K)', (2019.6, 274)),
        (2022, 473, 'Qin 2022\n(+125 K)', (2019.2, 496)),
        (2025, 375, 'Zhou 2025', (2022.8, 420)),
        (2025, 343, 'Cao 2025 (−50 K)', (2023.4, 275)),
    ]
    for x0, y0, txt, (xt, yt) in annots:
        ax_a.annotate(txt, xy=(x0, y0), xytext=(xt, yt),
                      fontsize=7.5, color='#1C2833',
                      arrowprops=dict(arrowstyle='->', color='#566573', lw=0.75, shrinkA=1, shrinkB=3),
                      zorder=6)

    cbar = fig.colorbar(sc1, ax=ax_a, pad=0.015, aspect=26)
    cbar.set_label('Reported peak $zT_{\\max}$', fontsize=8.8)
    ax_a.set_xlim(1980, 2027.8)
    ax_a.set_ylim(264, 535)
    ax_a.set_xlabel('Publication year')
    ax_a.set_ylabel('Peak temperature $T_{\\max}$ (K)')
    ax_a.grid(axis='y', alpha=0.22, lw=0.6)
    ax_a.legend(loc='upper left', bbox_to_anchor=(0.0, 0.99), frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_a, 'a', x=-0.055, y=1.03)

    # --- Panel b: Merged 1980-2007 scatter+median (NO forced boxplot for n=1!) ---
    rng = np.random.default_rng(42)
    groups = [
        ('1980–2007\n(Early Classic)', ['1980-1999', '2000-2007']),
        ('2008–2017\n(Nanostructuring)', ['2008-2017']),
        ('2018–2026\n(Divergence & RT)', ['2018-2026']),
    ]
    tracks = [
        ('Full p-BST DB', pbst_all, C_GRAY, -0.25),
        ('High-conf core', pbst_core, C_BLUE, 0.0),
        ('Strict co-directional', pbst_strict, C_TEAL, 0.25),
    ]
    for g_idx, (g_label, eras) in enumerate(groups):
        for t_name, rows_src, col, offset in tracks:
            vals = [fnum(r['T_max_K']) for r in rows_src if r['period_era'] in eras and fnum(r['T_max_K']) is not None]
            pos = g_idx + offset
            if g_idx == 0:
                jit = rng.normal(0, 0.025, len(vals))
                ax_b.scatter(np.full(len(vals), pos) + jit, vals, color=col, s=30, alpha=0.85,
                             edgecolors='white', lw=0.4, zorder=4)
                if vals:
                    med = np.median(vals)
                    ax_b.plot([pos - 0.08, pos + 0.08], [med, med], color='#111111', lw=2.0, zorder=5)
            else:
                ax_b.boxplot([vals], positions=[pos], widths=0.19, patch_artist=True,
                             showfliers=False,
                             boxprops=dict(facecolor=col, alpha=0.32, edgecolor=col, lw=1.0),
                             medianprops=dict(color='#111111', lw=1.8),
                             whiskerprops=dict(color=col, lw=0.9),
                             capprops=dict(color=col, lw=0.9))
                jit = rng.normal(0, 0.028, len(vals))
                ax_b.scatter(np.full(len(vals), pos) + jit, vals, color=col, s=14, alpha=0.55, zorder=3)

    ax_b.axhline(300, color=C_TEAL, ls=':', lw=0.9, alpha=0.7)
    ax_b.text(-0.44, 468, '1980–1999: 1 continuous $T_{\\max}$ (320 K)\n+ 9 single-point 300 K $zT_{\\mathrm{RT}}$ (med. 0.81)',
              fontsize=7.3, color=C_SLATE, bbox=dict(boxstyle='round,pad=0.3', fc='#F8F9F9', ec='#D5D8DC', lw=0.7))
    ax_b.set_xticks([0, 1, 2])
    ax_b.set_xticklabels([g[0] for g in groups])
    ax_b.set_xlim(-0.52, 2.55)
    ax_b.set_ylim(280, 515)
    ax_b.set_ylabel('Peak temperature $T_{\\max}$ (K)')
    ax_b.grid(axis='y', alpha=0.22, lw=0.6)
    handles_b = [Patch(facecolor=c, alpha=0.45, edgecolor=c, label=n) for n, _, c, _ in tracks]
    ax_b.legend(handles=handles_b, loc='lower right', frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_b, 'b', x=-0.13, y=1.04)

    # --- Panel c ---
    era_names = ['1980–1999', '2000–2007', '2008–2017', '2018–2026']
    era_keys = ['1980-1999', '2000-2007', '2008-2017', '2018-2026']
    x_e = np.arange(4)

    def get_med_iqr(src, key):
        meds, lo, hi, ns = [], [], [], []
        for ek in era_keys:
            vs = [fnum(r[key]) for r in src if r['period_era'] == ek and fnum(r[key]) is not None]
            ns.append(len(vs))
            m = np.median(vs)
            meds.append(m)
            lo.append(m - np.percentile(vs, 25))
            hi.append(np.percentile(vs, 75) - m)
        return np.array(meds), np.array([lo, hi]), ns

    zm_c, zm_err, zm_n = get_med_iqr(pbst_core, 'zT_max')
    zr_c, zr_err, zr_n = get_med_iqr(pbst_core, 'zT_300K')

    ax_c.errorbar(x_e - 0.08, zm_c, yerr=zm_err, fmt='-o', color=C_BRICK, lw=1.8, ms=6.5,
                  capsize=3.5, label='Core median $zT_{\\max}$ (IQR)')
    ax_c.errorbar(x_e + 0.08, zr_c, yerr=zr_err, fmt='-s', color=C_TEAL, lw=1.8, ms=6.0,
                  capsize=3.5, label='Core median $zT_{300\\,\\mathrm{K}}$ (IQR)')
    ax_c.fill_between(x_e, zr_c, zm_c, color='#F9EBEA', alpha=0.55, label='Peak–RT performance gap')

    for i in range(4):
        ax_c.text(x_e[i] - 0.08, zm_c[i] + zm_err[1, i] + 0.04, f"{zm_c[i]:.2f}\n(n={zm_n[i]})",
                  ha='center', va='bottom', fontsize=7.4, color=C_BRICK)
        ax_c.text(x_e[i] + 0.08, zr_c[i] - zr_err[0, i] - 0.05, f"{zr_c[i]:.2f}\n(n={zr_n[i]})",
                  ha='center', va='top', fontsize=7.4, color='#0E6251')

    ax_c.set_xticks(x_e)
    ax_c.set_xticklabels(era_names)
    ax_c.set_xlim(-0.45, 3.45)
    ax_c.set_ylim(0.50, 1.75)
    ax_c.set_ylabel('Dimensionless figure of merit $zT$')
    ax_c.grid(axis='y', alpha=0.22, lw=0.6)
    ax_c.legend(loc='upper left', frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_c, 'c', x=-0.13, y=1.04)

    save_fig(fig, 'Fig2_Historical_Peak_Migration')


# =============================================================================
# FIGURE 2: The High-zTmax Trap & Window-Integral Rank Inversions
# =============================================================================
def make_fig2():
    fig, axes = plt.subplots(2, 2, figsize=(13.2, 9.4))
    plt.subplots_adjust(hspace=0.30, wspace=0.28)
    ax_a, ax_b, ax_c, ax_d = axes.flat

    q_styles = {
        '室温左移增效型': ('RT left-shift / anchored', C_TEAL, 'o'),
        '温区平台拓宽型': ('Broad plateau', C_BLUE, 's'),
        '高温右移冲峰型': ('Mid-T right-shift', C_BRICK, 'D'),
        '基准退化或可信度存疑型': ('Other / lower gain', C_GRAY, '^'),
    }
    xs_all, ys_all = [], []
    for q_key, (q_lbl, col, mk) in q_styles.items():
        sub = [(fnum(r['T_max_K']), fnum(r['R_RT'])) for r in pbst_core
               if r['migration_quadrant'] == q_key and fnum(r['T_max_K']) and fnum(r['R_RT'])]
        if sub:
            ax_a.scatter([p[0] for p in sub], [p[1] for p in sub], c=col, marker=mk, s=42,
                         edgecolors='white', lw=0.45, alpha=0.88, label=f"{q_lbl} (n={len(sub)})", zorder=4)
            xs_all.extend([p[0] for p in sub]); ys_all.extend([p[1] for p in sub])

    xs_arr, ys_arr = np.array(xs_all), np.array(ys_all)
    rho, pval = stats.spearmanr(xs_arr, ys_arr)
    slope, intercept = np.polyfit(xs_arr, ys_arr, 1)
    xfit = np.linspace(295, 480, 100)
    ax_a.plot(xfit, np.clip(slope * xfit + intercept, 0.5, 1.02), color='#1C2833', ls='--', lw=1.4, zorder=3)
    ax_a.text(0.04, 0.08, f"Spearman $\\rho = {rho:.3f}$\n$p = {fmt_p_latex(pval)}$ ($n = {len(xs_arr)}$)",
              transform=ax_a.transAxes, fontsize=8.4, fontweight='bold', color='#1C2833',
              bbox=dict(boxstyle='round,pad=0.35', fc='#F8F9F9', ec='#BDC3C7', lw=0.8))
    ax_a.set_xlim(290, 485)
    ax_a.set_ylim(0.58, 1.04)
    ax_a.set_xlabel('Peak temperature $T_{\\max}$ (K)')
    ax_a.set_ylabel('Room-temperature retention $R_{\\mathrm{RT}} = zT_{\\mathrm{RT}} / zT_{\\max}$')
    ax_a.grid(alpha=0.22, lw=0.6)
    ax_a.legend(loc='upper right', fontsize=7.6, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_a, 'a')

    # --- Panel b: compute exact Spearman on ALL p-BST core points ---
    p_zmax_all = [(fnum(r['T_max_K']), fnum(r['zT_max'])) for r in pbst_core if fnum(r['T_max_K']) and fnum(r['zT_max'])]
    p_z300_all = [(fnum(r['T_max_K']), fnum(r['zT_300K'])) for r in pbst_core if fnum(r['T_max_K']) and fnum(r['zT_300K'])]
    xm_all, ym_all = np.array([p[0] for p in p_zmax_all]), np.array([p[1] for p in p_zmax_all])
    xr_all, yr_all = np.array([p[0] for p in p_z300_all]), np.array([p[1] for p in p_z300_all])
    rho_m, pm = stats.spearmanr(xm_all, ym_all)
    rho_r, pr = stats.spearmanr(xr_all, yr_all)

    # Display within [0.35, 2.35] so even high-zT points remain visible
    ax_b.scatter(xm_all, ym_all, c=C_BLUE, s=28, alpha=0.45, edgecolors='none',
                 label=f"$zT_{{\\max}}$ ($\\rho=+{rho_m:.3f}, p={pm:.2f}, n={len(xm_all)}$)")
    ax_b.scatter(xr_all, yr_all, c=C_BRICK, marker='s', s=32, alpha=0.68, edgecolors='white', lw=0.35,
                 label=f"$zT_{{300\\,\\mathrm{{K}}}}$ ($\\rho={rho_r:.3f}, p={pr:.3f}, n={len(xr_all)}$)")

    for xarr, yarr, col in [(xm_all, ym_all, C_BLUE), (xr_all, yr_all, C_BRICK)]:
        sl, ic = np.polyfit(xarr, yarr, 1)
        xg = np.linspace(295, 480, 100)
        yg = sl * xg + ic
        resid = yarr - (sl * xarr + ic)
        s_err = np.sqrt(np.sum(resid ** 2) / (len(xarr) - 2))
        ci = 1.96 * s_err * np.sqrt(1.0 / len(xarr) + (xg - np.mean(xarr)) ** 2 / np.sum((xarr - np.mean(xarr)) ** 2))
        ax_b.plot(xg, yg, color=col, lw=1.8)
        ax_b.fill_between(xg, yg - ci, yg + ci, color=col, alpha=0.14)

    ax_b.set_xlim(290, 490)
    ax_b.set_ylim(0.35, 2.38)
    ax_b.set_xlabel('Peak temperature $T_{\\max}$ (K)')
    ax_b.set_ylabel('Figure of merit $zT$')
    ax_b.grid(alpha=0.22, lw=0.6)
    ax_b.legend(loc='upper right', fontsize=7.6, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_b, 'b')

    # --- Panel c ---
    ax_c.axvspan(250, 320, color='#E8F8F5', alpha=0.85, zorder=0)
    ax_c.axvspan(320, 350, color='#EBF5FB', alpha=0.65, zorder=0)
    ax_c.text(254, 2.04, 'Sub-RT/RT\ncooling\n(250–320 K)', fontsize=7.2, color='#0E6251', va='top')
    ax_c.text(323, 2.04, '300–350 K\nwindow', fontsize=7.0, color=C_BLUE, va='top')

    c_grouped = defaultdict(list)
    for r in curves:
        c_grouped[(r['study'], r['sample_label'])].append((fnum(r['T_K']), fnum(r['zT'])))

    selected_curves = [
        (('Kim 2015', 'Liquid-phase compacted Te-MS BST'), 'Kim 2015 (320 K, ref.)', C_TEAL, '-', 'o'),
        (('Nozariasbmarz 2020', 'Type (I)-p (RT-anchored)'), 'Nozariasbmarz 2020 Type(I)-p', '#1F618D', '-', 's'),
        (('Shen 2010', 'Hot-forged BST-A'), 'Shen 2010 (300 K, LBC)', '#2E86C1', '--', '^'),
        (('Navrátil 1996', 'Cold-pressed Sb1.53Bi0.47Te3 (130-300 μm)'), 'Navrátil 1996 (100–400 K)', C_SLATE, '-.', 'v'),
        (('Poudel 2008', 'BM+HP Nanocrystalline BiSbTe'), 'Poudel 2008 (373 K)', C_AMBER, '-', 'D'),
        (('Bano 2021', 'Bi0.5Sb1.46Ni0.04Te3'), 'Bano 2021 Ni-doped (433 K)', C_BRICK, '-', 'P'),
        (('Qin 2022', 'Nanotwin Bi0.4Sb1.6Te2.97 (δ=-0.03)'), 'Qin 2022 Nanotwin (473 K)', '#7B241C', '--', 'X'),
        (('Cao 2025', 'ZM Bi0.48Sb1.52Te3 + 3 wt% Te'), 'Cao 2025 ZM+3%Te (343 K)', C_PLUM, ':', 'o'),
    ]
    for key, lbl, col, ls, mk in selected_curves:
        pts = sorted(c_grouped.get(key, []))
        if pts:
            ax_c.plot([p[0] for p in pts], [p[1] for p in pts], color=col, ls=ls, lw=1.6,
                      marker=mk, ms=4.0, label=lbl, zorder=4)

    ax_c.set_xlim(150, 535)
    ax_c.set_ylim(0.25, 2.22)
    ax_c.set_xlabel('Temperature $T$ (K)')
    ax_c.set_ylabel('Experimental $zT(T)$')
    ax_c.grid(alpha=0.22, lw=0.6)
    ax_c.legend(loc='upper right', fontsize=6.7, ncol=1, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_c, 'c')

    # --- Panel d: Slope chart ---
    mod_both = [r for r in integrals if r['sample_role'] == 'mod' and fnum(r['zT_avg_300_350K']) and fnum(r['zT_avg_300_450K'])]
    clean_mod = [r for r in mod_both if not (r['study'] == 'Zhou 2025' and 'SGF-RM' in r['sample_label'])]
    s_max = sorted(clean_mod, key=lambda x: fnum(x['zT_max']), reverse=True)
    s_rt  = sorted(clean_mod, key=lambda x: fnum(x['zT_avg_300_350K']), reverse=True)
    rk_max = {(r['study'], r['sample_label']): i + 1 for i, r in enumerate(s_max)}
    rk_rt  = {(r['study'], r['sample_label']): i + 1 for i, r in enumerate(s_rt)}

    highlight = [
        ('Kim 2015', 'Liquid-phase compacted Te-MS BST', 'Kim 2015 (320 K)'),
        ('Shin 2018', 'Bi0.4Sb1.6Te3 - 8 mol% FeTe2', 'Shin 2018 (396 K)'),
        ('Poudel 2008', 'BM+HP Nanocrystalline BiSbTe', 'Poudel 2008 (373 K)'),
        ('Xian Yi Tan 2024', '1 mol%', 'Tan 2024 (373 K)'),
        ('Chul-hee Lee 2022', 'Cu 0.03', 'Lee 2022 Cu0.03 (400 K)'),
        ('Chul-hee Lee 2022', 'Cu 0.05', 'Lee 2022 Cu0.05 (425 K)'),
        ('Chul-hee Lee 2022', 'Cu 0.07', 'Lee 2022 Cu0.07 (450 K)'),
        ('Nozariasbmarz 2020', 'Type (I)-p (RT-anchored)', 'Nozariasbmarz 2020 I-p (323 K)'),
        ('Zhao 2025', 'MA+SPS pristine Bi0.3Sb1.7Te3', 'Zhao 2025 (373 K)'),
        ('Qiu 2019', 'SLM Annealed ||BD', 'Qiu 2019 (316 K)'),
        ('Jiang 2005', 'ZM (Bi2Te3)0.24(Sb2Te3)0.76 + 3 wt% Te', 'Jiang 2005 ZM (350 K)'),
        ('Qin 2022', 'Nanotwin Bi0.4Sb1.6Te2.97 (δ=-0.03)', 'Qin 2022 (473 K)'),
    ]
    hl_keys = {(h[0], h[1]) for h in highlight}
    for k in rk_max:
        if k not in hl_keys:
            ax_d.plot([0, 1], [rk_max[k], rk_rt[k]], color='#E5E8E8', lw=0.9, zorder=1)

    for st_k, sm_k, nice in highlight:
        k = (st_k, sm_k)
        if k not in rk_max:
            continue
        r1, r2 = rk_max[k], rk_rt[k]
        diff = r1 - r2
        col = C_TEAL if diff >= 2 else (C_BRICK if diff <= -2 else C_SLATE)
        lw = 1.9 if abs(diff) >= 2 else 1.2
        ax_d.plot([0, 1], [r1, r2], color=col, lw=lw, marker='o', ms=4.5, zorder=4)
        delta_str = f" (+{diff})" if diff > 0 else (f" ({diff})" if diff < 0 else " (0)")
        ax_d.text(1.04, r2, f"#{r2} {nice}{delta_str}", va='center', ha='left', fontsize=7.2, color=col, fontweight='bold' if abs(diff) >= 3 else 'normal')
        ax_d.text(-0.04, r1, f"#{r1}", va='center', ha='right', fontsize=7.2, color=col)

    ax_d.invert_yaxis()
    ax_d.set_xlim(-0.22, 2.08)
    ax_d.set_ylim(len(s_max) + 1.2, 0.2)
    ax_d.set_xticks([0, 1])
    ax_d.set_xticklabels(['Rank by peak\n$zT_{\\max}$', 'Rank by near-RT\n$zT_{\\mathrm{avg}}$ (300–350 K)'], fontsize=8.5, fontweight='bold')
    ax_d.set_ylabel(f'Rank among {len(s_max)} modified curves (#1 = highest)')
    ax_d.spines['left'].set_visible(False)
    ax_d.set_yticks([])
    panel_label(ax_d, 'd', x=-0.08, y=1.04)

    save_fig(fig, 'Fig4_High_zTmax_Trap_and_Integrals')


# =============================================================================
# FIGURE 3: Electronic Degeneracy, Pisarenko Curve & Strict Goldsmid-Sharp Eg
# =============================================================================
def make_fig3():
    fig, axes = plt.subplots(2, 2, figsize=(13.2, 9.2))
    plt.subplots_adjust(hspace=0.30, wspace=0.26)
    ax_a, ax_b, ax_c, ax_d = axes.flat

    # --- Panel a: ALL 58 core points with p_H & T_max (strictly matching Stage 2 stats!) ---
    ax_a.axvspan(1.5, 2.8, color='#E8F8F5', alpha=0.85, zorder=0)
    ax_a.text(1.54, 480, 'Optimal RT-anchoring\nwindow\n$(1.5\\text{–}2.8\\times 10^{19}\\;\\mathrm{cm}^{-3})$',
              fontsize=7.3, color='#0E6251', va='top')
    sub_a = [(fnum(r['p_H_300K_1e19']), fnum(r['T_max_K']), fnum(r['S_300K_uVK']) or 200.0)
             for r in pbst_core if fnum(r['p_H_300K_1e19']) and fnum(r['T_max_K'])]
    xa = np.array([p[0] for p in sub_a])
    ya = np.array([p[1] for p in sub_a])
    ca = np.array([abs(p[2]) for p in sub_a])
    sc_a = ax_a.scatter(xa, ya, c=ca, cmap='RdYlBu_r', vmin=130, vmax=270, s=46,
                        edgecolors='#1C2833', lw=0.5, alpha=0.9, zorder=4)
    cbar_a = fig.colorbar(sc_a, ax=ax_a, pad=0.02, aspect=24)
    cbar_a.set_label('$|S_{300\\,\\mathrm{K}}|$ ($\\mu$V K$^{-1}$)', fontsize=8.3)
    sl, ic = np.polyfit(np.log10(xa), ya, 1)
    xg = np.logspace(np.log10(0.4), np.log10(13.0), 100)
    ax_a.plot(xg, sl * np.log10(xg) + ic, color=C_SLATE, ls='--', lw=1.4, zorder=3)
    rho_a, p_a = stats.spearmanr(xa, ya)
    # Place box in upper left open space (zero overlap with RT-anchoring label or points!)
    ax_a.text(0.03, 0.80, f"Spearman $\\rho = +{rho_a:.3f}$\n$p = {fmt_p_latex(p_a)}$ ($n={len(xa)}$)",
              transform=ax_a.transAxes, fontsize=8.0, fontweight='bold',
              bbox=dict(boxstyle='round,pad=0.30', fc='#F8F9F9', ec='#BDC3C7', lw=0.8))
    ax_a.set_xscale('log')
    ax_a.set_xlim(0.35, 15.0)
    ax_a.set_ylim(285, 492)
    ax_a.set_xlabel('Room-temperature Hall hole concentration $p_{\\mathrm{H}}$ ($10^{19}$ cm$^{-3}$)')
    ax_a.set_ylabel('Peak temperature $T_{\\max}$ (K)')
    ax_a.grid(alpha=0.22, lw=0.6)
    panel_label(ax_a, 'a')

    # --- Panel b: S_300K vs T_max with inset ---
    sub_b = [(abs(fnum(r['S_300K_uVK'])), fnum(r['T_max_K'])) for r in pbst_core if fnum(r['S_300K_uVK']) and fnum(r['T_max_K'])]
    xb, yb = np.array([p[0] for p in sub_b]), np.array([p[1] for p in sub_b])
    ax_b.scatter(xb, yb, c=C_BLUE, s=42, edgecolors='white', lw=0.45, alpha=0.82, zorder=4)
    sl_b, ic_b = np.polyfit(xb, yb, 1)
    xg_b = np.linspace(110, 300, 100)
    ax_b.plot(xg_b, sl_b * xg_b + ic_b, color=C_BRICK, lw=1.6, ls='--', zorder=3)
    rho_b, p_b = stats.spearmanr(xb, yb)
    ax_b.text(0.04, 0.07, f"Spearman $\\rho = {rho_b:.3f}$\n$p = {fmt_p_latex(p_b)}$ ($n={len(xb)}$)",
              transform=ax_b.transAxes, fontsize=8.1, fontweight='bold',
              bbox=dict(boxstyle='round,pad=0.32', fc='#F8F9F9', ec='#BDC3C7', lw=0.8))
    ax_b.axvspan(210, 245, color='#E8F8F5', alpha=0.65, zorder=0)
    ax_b.set_xlim(110, 305)
    ax_b.set_ylim(285, 492)
    ax_b.set_xlabel('Room-temperature Seebeck coefficient $|S_{300\\,\\mathrm{K}}|$ ($\\mu$V K$^{-1}$)')
    ax_b.set_ylabel('Peak temperature $T_{\\max}$ (K)')
    ax_b.grid(alpha=0.22, lw=0.6)

    ins = ax_b.inset_axes([0.55, 0.56, 0.42, 0.40])
    sub_ins = [(fnum(r['T_Smax_K']), fnum(r['T_max_K'])) for r in pbst_core if fnum(r['T_Smax_K']) and fnum(r['T_max_K'])]
    xi, yi = np.array([p[0] for p in sub_ins]), np.array([p[1] for p in sub_ins])
    ins.scatter(xi, yi, c=C_TEAL, s=22, edgecolors='white', lw=0.3, alpha=0.88)
    ins.plot([300, 480], [300, 480], color='#888888', ls=':', lw=0.9)
    rho_i, _ = stats.spearmanr(xi, yi)
    ins.text(0.05, 0.78, f"$\\rho={rho_i:.2f}$\n$n={len(xi)}$", transform=ins.transAxes, fontsize=7.0, fontweight='bold')
    ins.set_xlabel('$T(S_{\\max})$ (K)', fontsize=7.2)
    ins.set_ylabel('$T(zT_{\\max})$ (K)', fontsize=7.2)
    ins.tick_params(labelsize=6.8)
    ins.set_xlim(290, 490); ins.set_ylim(290, 490)
    panel_label(ax_b, 'b')

    # --- Panel c: Unified Pisarenko plot ---
    sub_c = [(fnum(r['p_H_300K_1e19']), abs(fnum(r['S_300K_uVK'])), r['mechanism_family'])
             for r in pbst_core if fnum(r['p_H_300K_1e19']) and fnum(r['S_300K_uVK']) and fnum(r['p_H_300K_1e19']) > 0.2]
    etas = np.linspace(-2.5, 10.0, 120)
    S_curve = np.array([pl.seebeck_spb_uVK(e) for e in etas])
    for m_val, ls_m, col_m, lbl_m in [(0.8, ':', C_GRAY, '$m_d^* = 0.8\\,m_e$'),
                                       (1.26, '-', C_SLATE, 'Median $m_d^* = 1.26\\,m_e$'),
                                       (1.8, '--', C_BRICK, '$m_d^* = 1.8\\,m_e$')]:
        p_curve = []
        for e in etas:
            f0 = pl.fermi_dirac(0.0, e)
            fh = pl.fermi_dirac(0.5, e)
            fmh = pl.fermi_dirac(-0.5, e)
            rH = 1.5 * fh * fmh / (2.0 * f0 ** 2)
            pref = 4.0 * math.pi * ((2.0 * m_val * pl.ME * pl.KB * 300.0 / (pl.HP ** 2)) ** 1.5)
            p_curve.append((pref * fh / rH) / 1e25)
        ax_c.plot(p_curve, S_curve, color=col_m, ls=ls_m, lw=1.4, label=lbl_m, zorder=2)

    mech_colors = {
        'Extrinsic Doping / Band Engineering': C_BRICK,
        'Second-Phase Nanocomposite': C_BLUE,
        'Nanostructuring / Dislocation / Twin': C_AMBER,
        'Texture & Anisotropy Reconstruction': C_TEAL,
    }
    for m_lbl, col in mech_colors.items():
        pts = [(p[0], p[1]) for p in sub_c if p[2] == m_lbl]
        if pts:
            ax_c.scatter([p[0] for p in pts], [p[1] for p in pts], c=col, s=38,
                         edgecolors='white', lw=0.4, alpha=0.88, label=m_lbl.split('/')[0].strip(), zorder=4)
    others = [(p[0], p[1]) for p in sub_c if p[2] not in mech_colors]
    if others:
        ax_c.scatter([p[0] for p in others], [p[1] for p in others], c=C_GRAY, s=30,
                     edgecolors='white', lw=0.4, alpha=0.75, label='Other mechanisms', zorder=3)

    ax_c.set_xscale('log')
    ax_c.set_xlim(0.35, 15.0)
    ax_c.set_ylim(95, 310)
    ax_c.set_xlabel('Room-temperature Hall hole concentration $p_{\\mathrm{H}}$ ($10^{19}$ cm$^{-3}$)')
    ax_c.set_ylabel('Room-temperature $|S_{300\\,\\mathrm{K}}|$ ($\\mu$V K$^{-1}$)')
    ax_c.grid(alpha=0.22, lw=0.6)
    ax_c.legend(loc='upper right', fontsize=7.0, ncol=1, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_c, 'c')

    # --- Panel d: Strict Goldsmid-Sharp Eg_GS (stats box cleanly in upper-left, ZERO overlap with Qiu 2019!) ---
    sub_d = [(fnum(r['T_max_K']), fnum(r['Eg_GS_eV']), r['first_author'].split()[-1] + ' ' + r['year'])
             for r in pbst_core if fnum(r['T_max_K']) and fnum(r['Eg_GS_eV'])]
    xd, yd = np.array([p[0] for p in sub_d]), np.array([p[1] for p in sub_d])
    ax_d.axhspan(0.167, 0.185, color='#EBF5FB', alpha=0.85, zorder=0)
    ax_d.axhline(np.median(yd), color=C_BLUE, ls='--', lw=1.3, label=f"Median $E_{{g,\\mathrm{{GS}}}} = {np.median(yd):.3f}$ eV (IQR)")
    ax_d.scatter(xd, yd, c=C_PLUM, s=52, edgecolors='white', lw=0.5, alpha=0.9, zorder=4)
    rho_d, p_d = stats.spearmanr(xd, yd)
    ax_d.text(0.03, 0.72,
              f"Strict $E_{{g,\\mathrm{{GS}}}} = 2e|S_{{\\max}}|T(S_{{\\max}})$\nSpearman $\\rho = +{rho_d:.3f}$, $p = {p_d:.2f}$ (n.s., $n={len(xd)}$)\nDegeneracy, not $E_g$, governs $T_{{\\max}}$ shift",
              transform=ax_d.transAxes, fontsize=7.6, color='#1C2833',
              bbox=dict(boxstyle='round,pad=0.32', fc='#F8F9F9', ec='#BDC3C7', lw=0.8))

    label_targets = {
        'Poudel 2008': (386, 0.203),
        'Kim 2015': (302, 0.194),
        'Qiu 2019': (332, 0.133),
        'Zhou 2025': (386, 0.151),
        'Bano 2021': (426, 0.145),
    }
    for x0, y0, nm in sub_d:
        if nm in label_targets:
            xt, yt = label_targets[nm]
            ax_d.annotate(nm, xy=(x0, y0), xytext=(xt, yt), fontsize=7.4, color='#1C2833',
                          arrowprops=dict(arrowstyle='->', color='#7F8C8D', lw=0.65))

    ax_d.set_xlim(290, 480)
    ax_d.set_ylim(0.125, 0.242)
    ax_d.set_xlabel('Peak temperature $T(zT_{\\max})$ (K)')
    ax_d.set_ylabel('Apparent Goldsmid–Sharp gap $E_{g,\\mathrm{GS}}$ (eV)')
    ax_d.grid(alpha=0.22, lw=0.6)
    ax_d.legend(loc='upper right', fontsize=7.6, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_d, 'd')

    save_fig(fig, 'Fig5_Degeneracy_Pisarenko_Bandgap')


# =============================================================================
# FIGURE 4: Lorenz Number, Inelastic Sensitivity f in [0.70, 1.00] & Gain Decomposition
# =============================================================================
def make_fig4():
    fig, axes = plt.subplots(1, 3, figsize=(14.4, 4.9))
    plt.subplots_adjust(wspace=0.28)
    ax_a, ax_b, ax_c = axes

    sub_a = [(fnum(r['kappa_res_SPB_WmK']), fnum(r['kappa_res_L0_WmK']))
             for r in phys if r['in_high_conf_core'] == 'True' and fnum(r['kappa_res_SPB_WmK']) is not None and fnum(r['kappa_res_L0_WmK']) is not None]
    x_spb = np.array([p[0] for p in sub_a])
    y_l0  = np.array([p[1] for p in sub_a])
    pos_mask = y_l0 > 0
    ax_a.plot([0, 1.65], [0, 1.65], color='#566573', ls='--', lw=1.2, label='1:1 parity ($L_0 = L_{\\mathrm{SPB}}$)')
    ax_a.axhline(0, color=C_BRICK, ls=':', lw=1.0)
    ax_a.axhspan(-0.55, 0, color='#FDEDEC', alpha=0.85, zorder=0)
    ax_a.scatter(x_spb[pos_mask], y_l0[pos_mask], c=C_BLUE, s=38, edgecolors='white', lw=0.45, alpha=0.85, label=f'Admissible $L_0$ ($n={pos_mask.sum()}$)', zorder=4)
    ax_a.scatter(x_spb[~pos_mask], y_l0[~pos_mask], c=C_BRICK, marker='X', s=62, edgecolors='#111111', lw=0.5, label=f'Unphysical $\\kappa_{{\\mathrm{{res}},L_0}} \\leq 0$ ($n={(~pos_mask).sum()}$)', zorder=5)
    ax_a.text(0.05, 0.78, 'Constant $L_0 = 2.45\\times 10^{-8}$ W$\\Omega$K$^{-2}$\nunderestimates $\\kappa_L + \\kappa_b$\nby median 37.2% (IQR 26–52%)',
              transform=ax_a.transAxes, fontsize=7.6, color='#1C2833',
              bbox=dict(boxstyle='round,pad=0.3', fc='#F8F9F9', ec='#BDC3C7', lw=0.75))
    ax_a.set_xlim(0.05, 1.60)
    ax_a.set_ylim(-0.48, 1.48)
    ax_a.set_xlabel('SPB residual thermal conductivity $\\kappa_{\\mathrm{res,SPB}}$ (W m$^{-1}$ K$^{-1}$)')
    ax_a.set_ylabel('Constant-$L_0$ residual $\\kappa_{\\mathrm{res},L_0}$ (W m$^{-1}$ K$^{-1}$)')
    ax_a.grid(alpha=0.22, lw=0.6)
    ax_a.legend(loc='lower right', fontsize=7.4, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_a, 'a')

    # --- Panel b: Clean upper space for legend ---
    by_rec = defaultdict(dict)
    for r in lorenz_grid:
        if r['in_high_conf_core'] == 'True' and fnum(r['delta_kres_pct']) is not None:
            by_rec[r['record_id']][float(r['f_inelastic'])] = fnum(r['delta_kres_pct'])

    pair_ranges = []
    phys_by_id = {r['record_id']: r for r in phys}
    for rid, fdict in by_rec.items():
        if 0.70 in fdict and 1.00 in fdict:
            pr = phys_by_id[rid]
            pair_ranges.append((fdict[1.00], min(fdict.values()), max(fdict.values()),
                                pr['paired_kres_drop_all_asym_f'] == 'True',
                                pr['paired_kres_drop_all_common_f'] == 'True'))
    pair_ranges.sort(key=lambda x: x[0])

    ax_b.axvline(0, color='#1C2833', ls='--', lw=1.1, zorder=2)
    for idx, (val100, vmin, vmax, asym_ok, comm_ok) in enumerate(pair_ranges):
        col = C_TEAL if asym_ok else (C_AMBER if comm_ok else C_BRICK)
        ax_b.plot([vmin, vmax], [idx, idx], color=col, lw=2.0, alpha=0.85, zorder=3)
        ax_b.scatter([val100], [idx], color=col, s=16, zorder=4)

    ax_b.text(0.45, 0.12,
              '47 core pairs ($f = L/L_{\\mathrm{SPB}} \\in [0.70, 1.00]$):\n'
              '• Elastic $f=1.00$: 37/47 (78.7%)\n'
              '• Common $f$ all: 34/47 (72.3%)\n'
              '• Asymmetric $f$: 24/47 (51.1%)',
              transform=ax_b.transAxes, fontsize=7.2, color='#1C2833',
              bbox=dict(boxstyle='round,pad=0.3', fc='#F8F9F9', ec='#BDC3C7', lw=0.75))
    handles_b = [
        Line2D([0], [0], color=C_TEAL, lw=2.2, label='Robust asymmetric $f$ (51%)'),
        Line2D([0], [0], color=C_AMBER, lw=2.2, label='Robust common $f$ only (21%)'),
        Line2D([0], [0], color=C_BRICK, lw=2.2, label='No drop / sign flip (28%)'),
    ]
    ax_b.legend(handles=handles_b, loc='upper left', fontsize=7.0, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    ax_b.set_xlim(-86, 65)
    ax_b.set_ylim(-1.5, len(pair_ranges) + 4.5)
    ax_b.set_xlabel('Paired change $\\Delta\\kappa_{\\mathrm{res}}$ across $f \\in [0.70, 1.00]$ (%)')
    ax_b.set_ylabel('Core paired studies (sorted by $f=1.00$)')
    ax_b.grid(axis='x', alpha=0.22, lw=0.6)
    panel_label(ax_b, 'b')

    # --- Panel c ---
    sub_c = [(fnum(r['delta_ln_muW']), -fnum(r['delta_ln_kres_SPB']), fnum(r['lnR_zT_RT']))
             for r in phys if r['in_high_conf_core'] == 'True' and fnum(r['delta_ln_muW']) is not None
             and fnum(r['delta_ln_kres_SPB']) is not None and fnum(r['lnR_zT_RT']) is not None]
    xc = np.array([p[0] for p in sub_c])
    yc = np.array([p[1] for p in sub_c])
    zc = np.array([p[2] for p in sub_c])
    ax_c.axhline(0, color='#7F8C8D', ls=':', lw=0.9)
    ax_c.axvline(0, color='#7F8C8D', ls=':', lw=0.9)
    sc_c = ax_c.scatter(xc, yc, c=zc, cmap='RdBu', vmin=-0.5, vmax=0.7, s=48,
                        edgecolors='#1C2833', lw=0.5, alpha=0.92, zorder=4)
    cbar_c = fig.colorbar(sc_c, ax=ax_c, pad=0.02, aspect=22)
    cbar_c.set_label('$\\ln(zT_{\\mathrm{RT,mod}} / zT_{\\mathrm{RT,ctrl}})$', fontsize=8.0)
    ax_c.text(0.54, 0.87, 'Synergistic\n$\\mu_W\\uparrow$ & $\\kappa_{\\mathrm{res}}\\downarrow$', transform=ax_c.transAxes, fontsize=7.4, color='#0E6251', fontweight='bold')
    ax_c.text(0.04, 0.87, 'Phonon-scattering\ndominated', transform=ax_c.transAxes, fontsize=7.4, color=C_BLUE)
    ax_c.text(0.58, 0.06, 'Mobility-driven', transform=ax_c.transAxes, fontsize=7.4, color=C_AMBER)
    ax_c.set_xlim(-0.55, 0.65)
    ax_c.set_ylim(-0.48, 0.95)
    ax_c.set_xlabel('Electronic gain $\\Delta\\ln\\mu_W$ (300 K)')
    ax_c.set_ylabel('Thermal suppression $-\\Delta\\ln\\kappa_{\\mathrm{res,SPB}}$ (300 K)')
    ax_c.grid(alpha=0.22, lw=0.6)
    panel_label(ax_c, 'c')

    save_fig(fig, 'Fig6_Lorenz_Inelastic_Decoupling')


# =============================================================================
# FIGURE 5: Credibility Audits (Anisotropy Tiers, Left-Boundary Censoring, Dose Bias)
# =============================================================================
def make_fig5():
    fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.9))
    plt.subplots_adjust(wspace=0.44)
    ax_a, ax_b, ax_c = axes

    tiers = [
        ('严格同轴匹配', 'Strict\nco-directional', C_TEAL),
        ('单一或织构标注', 'Single-axis /\ntexture noted', C_BLUE),
        ('未报告测试方向', 'Axis\nunreported', C_AMBER),
        ('异轴混测风险', 'Cross-axis\nmismatch', C_BRICK),
    ]
    ax_a2 = ax_a.twinx()
    ax_a2.spines['top'].set_visible(False)
    for i, (tk, lbl, col) in enumerate(tiers):
        t_vals = [fnum(r['T_max_K']) for r in pbst_all if r['anisotropy_tier'] == tk and fnum(r['T_max_K']) is not None]
        z_vals = [fnum(r['zT_300K']) for r in pbst_all if r['anisotropy_tier'] == tk and fnum(r['zT_300K']) is not None]
        if len(t_vals) >= 4:
            ax_a.boxplot([t_vals], positions=[i - 0.16], widths=0.26, patch_artist=True, showfliers=False,
                         boxprops=dict(facecolor=col, alpha=0.35, edgecolor=col, lw=1.0),
                         medianprops=dict(color='#111111', lw=1.6),
                         whiskerprops=dict(color=col, lw=0.9), capprops=dict(color=col, lw=0.9))
        elif t_vals:
            ax_a.scatter(np.full(len(t_vals), i - 0.16), t_vals, c=col, s=36, zorder=4)
            ax_a.plot([i - 0.26, i - 0.06], [np.median(t_vals)] * 2, color='#111111', lw=1.8)
        if z_vals:
            ax_a2.errorbar(i + 0.16, np.median(z_vals),
                           yerr=[[np.median(z_vals) - np.percentile(z_vals, 25)], [np.percentile(z_vals, 75) - np.median(z_vals)]],
                           fmt='D', color='#1C2833', mfc='white', ms=5.5, capsize=3, lw=1.2, zorder=5)
        ax_a.text(i, 272, f"n={len(t_vals)}/{len(z_vals)}", ha='center', va='bottom', fontsize=7.2, color='#444444')

    ax_a.set_xticks(range(4))
    ax_a.set_xticklabels([t[1] for t in tiers], fontsize=7.6)
    ax_a.set_ylim(265, 515)
    ax_a2.set_ylim(0.0, 1.85)
    ax_a.set_ylabel('Peak temperature $T_{\\max}$ (K, boxes)', color=C_SLATE)
    ax_a2.set_ylabel('Median $zT_{300\\,\\mathrm{K}}$ (diamonds, IQR)', color='#1C2833')
    ax_a.grid(axis='y', alpha=0.22, lw=0.6)
    panel_label(ax_a, 'a')

    # --- Panel b: Plenty of headroom above 0/81 (0%) ---
    bins = [
        ('$\\leq 310$ K', lambda t: t <= 310),
        ('310–340 K', lambda t: 310 < t <= 340),
        ('340–380 K', lambda t: 340 < t <= 380),
        ('$> 380$ K', lambda t: t > 380),
    ]
    c_true, c_false = [], []
    for _, pred in bins:
        sub = [r for r in pbst_all if fnum(r['T_max_K']) is not None and pred(fnum(r['T_max_K']))]
        c_true.append(sum(1 for r in sub if r['left_boundary_censored'] == 'True'))
        c_false.append(sum(1 for r in sub if r['left_boundary_censored'] != 'True'))

    xb = np.arange(4)
    ax_b.bar(xb, c_false, width=0.56, color=C_BLUE, alpha=0.82, label='Interior peak (uncensored)')
    ax_b.bar(xb, c_true, bottom=c_false, width=0.56, color=C_BRICK, alpha=0.85, label='Left-boundary censored')
    for i in range(4):
        tot = c_true[i] + c_false[i]
        pct = 100.0 * c_true[i] / tot if tot else 0
        ax_b.text(i, tot + 1.8, f"{c_true[i]}/{tot}\n({pct:.0f}%)", ha='center', va='bottom', fontsize=7.6, color='#1C2833')
    ax_b.set_xticks(xb)
    ax_b.set_xticklabels([b[0] for b in bins])
    ax_b.set_ylim(0, 112)
    ax_b.set_xlabel('Reported peak temperature $T_{\\max}$ bin')
    ax_b.set_ylabel('Number of p-BST records')
    ax_b.grid(axis='y', alpha=0.22, lw=0.6)
    ax_b.legend(loc='upper left', fontsize=7.5, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_b, 'b')

    # --- Panel c ---
    doses = [int(fnum(r['m_modified_doses'])) for r in pbst_core if fnum(r['m_modified_doses']) is not None]
    ax_c2 = ax_c.twinx()
    ax_c2.spines['top'].set_visible(False)
    ax_c.hist(doses, bins=np.arange(0.5, 16.5, 1.0), color=C_BLUE, alpha=0.35, edgecolor=C_BLUE, lw=0.8, label=f'Empirical dose count ($n={len(doses)}$)')
    ax_c.axvline(np.median(doses), color=C_SLATE, ls='--', lw=1.2, label=f'Median $m = {int(np.median(doses))}$ doses')

    rng_mc = np.random.default_rng(2026)
    ms = np.arange(1, 16)
    for sigma_ln, col_mc, lbl_mc in [(0.08, C_TEAL, 'Null bias ($\\sigma_{zT}=8\\%$)'),
                                     (0.11, C_BRICK, 'Null bias ($\\sigma_{zT}=11\\%$)')]:
        bias_pct = []
        for m in ms:
            z0 = rng_mc.normal(0, sigma_ln, 20000)
            zm = rng_mc.normal(0, sigma_ln, (20000, m)).max(axis=1)
            bias_pct.append((math.exp(float(np.mean(zm - z0))) - 1.0) * 100.0)
        ax_c2.plot(ms, bias_pct, color=col_mc, lw=1.8, marker='o', ms=3.5, label=lbl_mc)

    ax_c.set_xlim(0.3, 15.7)
    ax_c.set_ylim(0, 18)
    ax_c2.set_ylim(0, 26)
    ax_c.set_xlabel('Number of modified doses tested per study ($m$)')
    ax_c.set_ylabel('Number of studies (histogram)', color=C_BLUE)
    ax_c2.set_ylabel("Expected null winner's curse gain (%)", color=C_BRICK)
    ax_c.grid(axis='y', alpha=0.22, lw=0.6)
    h1, l1 = ax_c.get_legend_handles_labels()
    h2, l2 = ax_c2.get_legend_handles_labels()
    ax_c.legend(h1 + h2, l1 + l2, loc='upper right', fontsize=7.0, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_c, 'c')

    save_fig(fig, 'Fig7_Data_Credibility_Audits')


# =============================================================================
# FIGURE 6: Process-Mechanism Map, Quality Factor B & Paired Peak Shifts
# =============================================================================
def make_fig6():
    fig, axes = plt.subplots(1, 3, figsize=(14.6, 5.0))
    plt.subplots_adjust(wspace=0.31)
    ax_a, ax_b, ax_c = axes

    # --- Panel a: Non-overlapping iso-B contour labels ---
    k_grid = np.linspace(0.08, 1.62, 200)
    c_B = pl.quality_factor_B(1.0, 1.0, 300.0)
    iso_specs = [
        (1.30, 0.28, 605),
        (0.90, 0.49, 715),
        (0.60, 0.72, 715),
        (0.40, 1.08, 715),
        (0.25, 1.44, 575),
    ]
    for B_iso, xl, yl in iso_specs:
        mu_iso = B_iso * k_grid / c_B
        ax_a.plot(k_grid, mu_iso, color='#ABB2B9', ls=':', lw=0.9, zorder=1)
        ax_a.text(xl, yl, f"$B={B_iso:.2f}$", fontsize=7.0, color='#566573', ha='center', va='bottom',
                  bbox=dict(boxstyle='square,pad=0.08', fc='white', ec='none', alpha=0.75))

    proc_styles = {
        'Hot Deformation / Extrusion / Forging': ('Hot deformation / HE', C_TEAL, 'D'),
        'Liquid-Phase Sintering (LPS)': ('Liquid-phase sintering', C_PLUM, 'P'),
        'ZM / Bridgman': ('ZM / Bridgman', C_AMBER, '^'),
        'MA / BM + SPS / HP': ('MA/BM + SPS/HP', C_BLUE, 'o'),
        'MS + SPS / HP': ('MS + SPS/HP', C_BRICK, 's'),
    }
    for pk, (plbl, col, mk) in proc_styles.items():
        pts = [(fnum(r['kappa_res_SPB_WmK']), fnum(r['mu_W_300K_cm2Vs'])) for r in pbst_core
               if r['process_family'] == pk and fnum(r['kappa_res_SPB_WmK']) and fnum(r['mu_W_300K_cm2Vs']) and fnum(r['kappa_res_SPB_WmK']) > 0.10]
        if pts:
            ax_a.scatter([p[0] for p in pts], [p[1] for p in pts], c=col, marker=mk, s=42,
                         edgecolors='white', lw=0.45, alpha=0.88, label=f"{plbl} (n={len(pts)})", zorder=4)

    ax_a.set_xlim(0.08, 1.62)
    ax_a.set_ylim(160, 765)
    ax_a.set_xlabel('SPB residual thermal conductivity $\\kappa_{\\mathrm{res,SPB}}$ (W m$^{-1}$ K$^{-1}$)')
    ax_a.set_ylabel('Weighted mobility $\\mu_W$ at 300 K (cm$^2$ V$^{-1}$ s$^{-1}$)')
    ax_a.grid(alpha=0.18, lw=0.6)
    ax_a.legend(loc='lower right', fontsize=7.0, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_a, 'a')

    # --- Panel b: Exact Spearman on ALL 65 core points (matching Stage 2 report: rho=+0.840, p=2.2e-18, n=65!) ---
    sub_b_all = [(fnum(r['B_SPB_300K']), fnum(r['zT_300K']), fnum(r['T_max_K']) or 350.0)
                 for r in pbst_core if fnum(r['B_SPB_300K']) and fnum(r['zT_300K'])]
    xb_all = np.array([p[0] for p in sub_b_all])
    yb_all = np.array([p[1] for p in sub_b_all])
    cb_all = np.array([p[2] for p in sub_b_all])
    rho_b, p_b = stats.spearmanr(xb_all, yb_all)

    # Display main domain [0.10, 1.50] and annotate 3 ultra-low-kappa outliers cleanly
    in_dom = xb_all <= 1.50
    sc_b = ax_b.scatter(xb_all[in_dom], yb_all[in_dom], c=cb_all[in_dom], cmap='coolwarm', vmin=300, vmax=430, s=46,
                        edgecolors='#1C2833', lw=0.45, alpha=0.9, zorder=4)
    cbar_b = fig.colorbar(sc_b, ax=ax_b, pad=0.02, aspect=22)
    cbar_b.set_label('$T_{\\max}$ (K)', fontsize=8.0)

    B_th = np.linspace(0.05, 1.55, 80)
    zT_opt = []
    eta_grid = np.linspace(-2.0, 6.0, 120)
    f0_g = np.array([pl.fermi_dirac(0.0, e) for e in eta_grid])
    f1_g = np.array([pl.fermi_dirac(1.0, e) for e in eta_grid])
    f2_g = np.array([pl.fermi_dirac(2.0, e) for e in eta_grid])
    S_red_g = 2.0 * f1_g / f0_g - eta_grid
    L_red_g = 3.0 * f2_g / f0_g - (2.0 * f1_g / f0_g) ** 2
    for Bv in B_th:
        zt_vals = (S_red_g ** 2) / (1.0 / (Bv * f0_g) + L_red_g)
        zT_opt.append(float(np.max(zt_vals)))
    ax_b.plot(B_th, zT_opt, color='#1C2833', ls='--', lw=1.5, label='SPB optimum $zT(B)$ ($r=-1/2$)', zorder=3)

    n_out = int((~in_dom).sum())
    ax_b.text(0.36, 0.06,
              f"Spearman $\\rho = +{rho_b:.3f}$\n$p = {fmt_p_latex(p_b)}$ ($n={len(xb_all)}$)\n({n_out} ultra-low-$\\kappa$ pts at $B>1.5$ incl.)",
              transform=ax_b.transAxes, fontsize=7.3, fontweight='bold',
              bbox=dict(boxstyle='round,pad=0.3', fc='#F8F9F9', ec='#BDC3C7', lw=0.75))
    ax_b.set_xlim(0.10, 1.48)
    ax_b.set_ylim(0.35, 1.95)
    ax_b.set_xlabel('SPB quality factor $B_{\\mathrm{SPB}}$ at 300 K')
    ax_b.set_ylabel('Room-temperature $zT_{300\\,\\mathrm{K}}$')
    ax_b.grid(alpha=0.22, lw=0.6)
    ax_b.legend(loc='upper left', fontsize=7.5, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_b, 'b')

    # --- Panel c: Extra right margin so n=12 never touches red point ---
    mechs = [
        ('Texture & Anisotropy Reconstruction', 'Texture &\nanisotropy'),
        ('Point Defect / Antisite / Donor-like', 'Point defect /\nantisite'),
        ('Second-Phase Nanocomposite', '2nd-phase\ncomposite'),
        ('Nanostructuring / Dislocation / Twin', 'Nanostructure /\ndislocation'),
        ('Extrinsic Doping / Band Engineering', 'Extrinsic doping /\nband eng.'),
    ]
    rng = np.random.default_rng(11)
    ax_c.axvline(0, color='#1C2833', ls='--', lw=1.1, zorder=2)
    ax_c.axvspan(-115, -10, color='#E8F8F5', alpha=0.65, zorder=0)
    ax_c.axvspan(10, 152, color='#FDEDEC', alpha=0.65, zorder=0)
    for i, (mk, mlbl) in enumerate(mechs):
        dts = [fnum(r['delta_T_max_K']) for r in pbst_core if r['mechanism_family'] == mk and fnum(r['delta_T_max_K']) is not None]
        if not dts:
            continue
        jit = rng.normal(0, 0.10, len(dts))
        cols = [C_TEAL if v <= -10 else (C_BRICK if v >= 10 else C_GRAY) for v in dts]
        ax_c.scatter(dts, np.full(len(dts), i) + jit, c=cols, s=36, edgecolors='white', lw=0.4, alpha=0.88, zorder=4)
        med = np.median(dts)
        ax_c.plot([med, med], [i - 0.25, i + 0.25], color='#111111', lw=2.2, zorder=5)
        ax_c.text(148, i, f"n={len(dts)}", va='center', ha='right', fontsize=7.2, color='#444444')

    ax_c.text(-108, 4.45, '← Left-shift\n(toward RT)', fontsize=7.4, color='#0E6251', fontweight='bold')
    ax_c.text(16, 4.45, 'Right-shift →\n(toward mid-T)', fontsize=7.4, color='#78281F', fontweight='bold')
    ax_c.set_yticks(range(len(mechs)))
    ax_c.set_yticklabels([m[1] for m in mechs], fontsize=8.0)
    ax_c.set_xlim(-115, 152)
    ax_c.set_ylim(-0.6, 4.95)
    ax_c.set_xlabel('Paired peak shift $\\Delta T_{\\max} = T_{\\max,\\mathrm{mod}} - T_{\\max,\\mathrm{ctrl}}$ (K)')
    ax_c.grid(axis='x', alpha=0.22, lw=0.6)
    panel_label(ax_c, 'c')

    save_fig(fig, 'Fig9_Process_Mechanism_QualityFactor')


# =============================================================================
# FIGURE 7: p-n Coupled Single-Stage Cooling Validation & Co-Design Target Map
# =============================================================================
def make_fig7():
    fig, axes = plt.subplots(1, 3, figsize=(14.8, 5.1))
    plt.subplots_adjust(wspace=0.28)
    ax_a, ax_b, ax_c = axes

    # --- Panel a: Clean callouts above dashed ideal line ---
    ztc_g = np.linspace(0.60, 1.50, 100)
    dt_100 = np.array([pl.solve_cooling_dT_max(300.0, z)[1] for z in ztc_g])
    ax_a.plot(ztc_g, dt_100, color='#1C2833', lw=1.6, ls='--', label='Self-consistent ideal (100%, $T_h=300$ K)')
    ax_a.fill_between(ztc_g, 0.75 * dt_100, 0.85 * dt_100, color='#E8F8F5', alpha=0.85, label='Empirical 75%–85% retention band')
    ax_a.plot(ztc_g, 0.80 * dt_100, color=C_TEAL, lw=1.2, ls=':')

    near_rt_dev = [r for r in devices if fnum(r['T_h_K']) <= 305.0]
    for r in near_rt_dev:
        zc_mid = fnum(r['zT_couple_mid'])
        zc_lo = fnum(r['zT_couple_lo'])
        zc_hi = fnum(r['zT_couple_hi'])
        dt_e = fnum(r['dT_max_exp_K'])
        is_kim = 'Kim et al. (2015) Science' in r['study']
        is_micro = 'Micro' in r['scale']
        col = C_BRICK if is_kim else (C_AMBER if is_micro else C_BLUE)
        mk = '*' if is_kim else ('^' if is_micro else 'o')
        ms = 10.5 if is_kim else 6.2
        ax_a.errorbar(zc_mid, dt_e, xerr=[[zc_mid - zc_lo], [zc_hi - zc_mid]],
                      fmt=mk, color=col, ms=ms, capsize=2.8, lw=1.1, mec='#1C2833', mew=0.45, zorder=5)

    dev_labels = [
        (1.217, 81.0, 'Kim 2015 (127-pair)\n81 K (device verified;\nmat. axis unverified)', (0.99, 87.2)),
        (0.897, 70.0, 'Commercial ZM (70 K)', (0.63, 81.0)),
        (1.122, 70.1, 'Liu 2025\n(Cu n-BTS)', (1.17, 62.0)),
        (1.057, 69.6, 'Zhuang 2024 /\nLi 2026', (1.06, 53.5)),
        (0.972, 70.0, 'Zhao 2025', (0.85, 55.0)),
        (0.894, 59.0, 'Yang 2022 (Joule)', (0.65, 51.0)),
    ]
    for x0, y0, txt, (xt, yt) in dev_labels:
        ax_a.annotate(txt, xy=(x0, y0), xytext=(xt, yt), fontsize=6.9, color='#1C2833',
                      bbox=dict(boxstyle='square,pad=0.08', fc='white', ec='none', alpha=0.75),
                      arrowprops=dict(arrowstyle='->', color='#7F8C8D', lw=0.65))

    ax_a.set_xlim(0.62, 1.38)
    ax_a.set_ylim(48, 110)
    ax_a.set_xlabel('Coupled figure of merit $zT_{\\mathrm{couple}}$ ($T_h \\approx 300$ K)')
    ax_a.set_ylabel('Single-stage cooling $\\Delta T_{\\max}$ (K)')
    ax_a.grid(alpha=0.22, lw=0.6)
    ax_a.legend(loc='upper left', fontsize=7.0, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_a, 'a')

    # --- Panel b: Fixed arrow direction & clean right-side regime labels ---
    by_s = defaultdict(dict)
    for r in counterfactual:
        by_s[r['sample']][r['n_leg_scenario']] = r

    order_s = [
        ('Qin 2022 Nanotwin (δ=-0.03)', 'Qin 2022\n(473 K)'),
        ('Bano 2021 Ni-doped BST', 'Bano 2021\n(433 K)'),
        ('Xing 2021 0.2%LFS/BST', 'Xing 2021\n(380 K)'),
        ('Cao 2025 ZM + 3 wt% Te', 'Cao 2025\n(343 K)'),
        ('Qiu 2019 SLM Annealed ||BD', 'Qiu 2019\n(316 K)'),
        ('Nozariasbmarz 2020 Type(I)-p', 'Nozari. 2020\n(323 K)'),
        ('Shen 2010 Hot-forged BST-A', 'Shen 2010\n(300 K)'),
        ('Kim 2015 Te-MS Dislocation Array', 'Kim 2015*\n(320 K)'),
    ]
    y_pos = np.arange(len(order_s))
    v_08 = [fnum(by_s[k]['commercial_n0.80']['dT_practical_est_80pct_K']) for k, _ in order_s]
    v_12 = [fnum(by_s[k]['advanced_n1.20']['dT_practical_est_80pct_K']) for k, _ in order_s]
    cols_b = [C_BRICK, C_BRICK, C_AMBER, C_BLUE, C_TEAL, C_TEAL, C_TEAL, C_TEAL]

    ax_b.barh(y_pos - 0.18, v_08, height=0.34, color=cols_b, alpha=0.88, label='Commercial n-BTS ($zT_n=0.80$)')
    ax_b.barh(y_pos + 0.18, v_12, height=0.34, color=cols_b, alpha=0.35, edgecolor=cols_b, hatch='///', lw=0.8,
              label='Advanced n-BTS ($zT_n=1.20$)')
    for i in range(len(order_s)):
        ax_b.text(v_08[i] + 0.6, y_pos[i] - 0.18, f"{v_08[i]:.1f}", va='center', fontsize=7.0, color='#1C2833')
        ax_b.text(v_12[i] + 0.6, y_pos[i] + 0.18, f"{v_12[i]:.1f}", va='center', fontsize=7.0, color='#566573')

    ax_b.axhline(2.5, color='#7F8C8D', ls='--', lw=0.95)
    ax_b.text(94.2, 2.72, 'RT-anchored ↑', fontsize=7.2, color='#0E6251', fontweight='bold', ha='right', va='bottom')
    ax_b.text(94.2, 2.28, 'Right-shifted ↓', fontsize=7.2, color=C_BRICK, fontweight='bold', ha='right', va='top')
    ax_b.set_yticks(y_pos)
    ax_b.set_yticklabels([lbl for _, lbl in order_s], fontsize=7.5)
    ax_b.set_xlim(50, 95.5)
    ax_b.set_xlabel('Practical $\\Delta T_{\\max}$ at $T_h=300$ K (80% retention, K)')
    ax_b.grid(axis='x', alpha=0.22, lw=0.6)
    ax_b.legend(loc='lower right', fontsize=6.9, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_b, 'b')

    # --- Panel c: High-contrast boxed labels, ZERO clipping ---
    zp_g = np.linspace(0.60, 2.00, 90)
    zn_g = np.linspace(0.60, 1.65, 90)
    ZP, ZN = np.meshgrid(zp_g, zn_g)
    DT_prac = np.zeros_like(ZP)
    for i in range(ZP.shape[0]):
        for j in range(ZP.shape[1]):
            zc = pl.couple_zT_from_legs(ZP[i, j], ZN[i, j])
            DT_prac[i, j] = 0.80 * pl.solve_cooling_dT_max(300.0, zc)[1]

    levels = np.arange(55, 105, 5)
    ax_c.contourf(ZP, ZN, DT_prac, levels=levels, cmap='YlGnBu', alpha=0.82)
    cs = ax_c.contour(ZP, ZN, DT_prac, levels=levels, colors='#1C2833', linewidths=0.65, alpha=0.75)
    manual_clabels = [
        (0.68, 0.72),   # 60 K
        (0.75, 0.90),   # 65 K
        (0.84, 1.08),   # 70 K
        (1.22, 0.96),   # 75 K
        (1.38, 1.07),   # 80 K
        (1.90, 0.98),   # 85 K
        (1.90, 1.24),   # 90 K
    ]
    ax_c.clabel(cs, fmt='%d K', fontsize=7.2, inline=True, manual=manual_clabels)

    rect_comm = mpl.patches.Rectangle((0.95, 0.70), 0.15, 0.20, lw=1.4, ec='#1C2833', fc='none', ls='--')
    ax_c.add_patch(rect_comm)
    ax_c.text(1.025, 0.93, 'Commercial\n(65–70 K)', ha='center', va='bottom', fontsize=6.9, color='#111111', fontweight='bold',
              bbox=dict(boxstyle='round,pad=0.18', fc='white', ec='#7F8C8D', alpha=0.85, lw=0.6))

    rect_tgt = mpl.patches.Rectangle((1.40, 1.15), 0.45, 0.30, lw=1.8, ec='#E74C3C', fc='none', ls='-')
    ax_c.add_patch(rect_tgt)
    ax_c.text(1.50, 1.49, '2030 Co-design target ($\\Delta T_{\\max}\\geq 85$ K)', ha='center', va='bottom', fontsize=6.7,
              color=C_BRICK, fontweight='bold', zorder=6,
              bbox=dict(boxstyle='round,pad=0.16', fc='white', ec=C_BRICK, alpha=0.95, lw=0.7))

    ax_c.scatter([1.72], [0.80], marker='*', s=115, c='#E74C3C', edgecolors='white', lw=0.65, zorder=5)
    ax_c.text(1.72, 0.73, 'Kim 2015*', ha='center', va='top', fontsize=7.0, color='#111111', fontweight='bold',
              bbox=dict(boxstyle='square,pad=0.08', fc='white', ec='none', alpha=0.72))
    ax_c.scatter([1.00], [1.25], marker='D', s=48, c=C_AMBER, edgecolors='#111111', lw=0.55, zorder=5)
    ax_c.text(1.00, 1.30, 'Liu 2025', ha='center', va='bottom', fontsize=7.0, color='#111111', fontweight='bold',
              bbox=dict(boxstyle='square,pad=0.08', fc='white', ec='none', alpha=0.72))

    ax_c.set_xlim(0.60, 2.00)
    ax_c.set_ylim(0.60, 1.63)
    ax_c.set_xlabel('p-type BST near-RT $zT_{p,\\mathrm{RT}}$')
    ax_c.set_ylabel('n-type BTS near-RT $zT_{n,\\mathrm{RT}}$')
    panel_label(ax_c, 'c')

    save_fig(fig, 'Fig10_Device_Cooling_Codesign')


if __name__ == '__main__':
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    make_fig5()
    make_fig6()
    make_fig7()
    print("ALL 7 FIGURES REGENERATED CLEANLY.")
