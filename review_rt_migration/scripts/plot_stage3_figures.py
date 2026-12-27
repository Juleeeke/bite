#!/usr/bin/env python3
"""
Generate all 7 quantitative publication figures (PDF + 300 DPI PNG) directly from the
audited, deduplicated Stage 2 CSV datasets in review_rt_migration/data/.

Key revisions implemented cleanly:
- Fig. 2: Separates verified interior peaks, left-boundary censored peaks, plateau/right-boundary,
  and unknown-start records (never lumping unknown into interior; removes hardcoded manual era polyline).
- Fig. 4: Panel a foregrounds Pillar A (within-study paired RT vs. peak relative gain stratified
  purely by ΔT_max, with hollow symbols for controls already peaked at RT); Panel b displays honest
  cross-study sensitivity (record-level, DOI-equal-weight, strict co-directional); Panel c & d use
  cleaned deduplicated curves (zero plot-time dedup filter).
- Fig. 5: Removes the 0/21-hit green concentration recommendation band; plots missing |S_300K| as
  clear open gray circles (never fake 200); foregrounds Pillar B (within-study Δln p_H vs. ΔT_max
  with strict co-directional subset) and same-sample Eg_GS comparison.
- Fig. 6: Displays both all-pair (N=52) and elastic-drop loss-of-robustness (15/40 = 37.5%)
  denominators, plus negative elastic SPB diagnostic flag (Bhatt 2025).
- Fig. 7: Panel b stacks interior, left-boundary censored, plateau/right-boundary, and unknown_start
  explicitly across T_max bins.
- Fig. 9: Uses cleaned process taxonomy (no 'he' substring bug); plots missing T_max as open gray
  squares (never fake 350) and labels B_SPB vs. zT_300K transparently as transport decomposition.
- Fig. 10: Uses exact harmonic (zT)_pair = 4 / (1/sqrt(zT_p) + 1/sqrt(zT_n))^2, includes all 12
  near-ambient modules (incl. Li 2024, Zhao 2025 70.4 K, Jin 2024 398 K), and compares both low-RT-zT
  and high-RT-zT right-shifted cases alongside RT-anchored alloys in 300 K sensitivity scenarios.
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

RT_DIR = Path(__file__).resolve().parents[1]
RT_DATA = RT_DIR / 'data'
FIG_DIR = RT_DIR / 'figures'
FIG_DIR.mkdir(parents=True, exist_ok=True)

mpl.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
    'font.size': 9.0,
    'axes.titlesize': 10.0,
    'axes.labelsize': 9.4,
    'xtick.labelsize': 8.4,
    'ytick.labelsize': 8.4,
    'legend.fontsize': 7.8,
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
    except Exception:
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
stats_summary = json.loads((RT_DATA / 'interim/stage2_statistics_summary.json').read_text(encoding='utf-8'))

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
# FIGURE 2: Historical Distribution of zT(T) Peak Temperatures (1980-2026)
# =============================================================================
def make_fig2():
    fig = plt.figure(figsize=(13.4, 8.7))
    gs = GridSpec(2, 2, figure=fig, height_ratios=[1.30, 1.0], hspace=0.34, wspace=0.28)
    ax_a = fig.add_subplot(gs[0, :])
    ax_b = fig.add_subplot(gs[1, 0])
    ax_c = fig.add_subplot(gs[1, 1])

    # --- Panel a: Distinguish interior, left-boundary, plateau/right-boundary, and unknown_start ---
    ax_a.axhspan(290, 325, color='#E8F8F5', alpha=0.85, zorder=0)
    ax_a.axhspan(370, 455, color='#FDEDEC', alpha=0.72, zorder=0)
    ax_a.axhline(300, color=C_TEAL, ls=':', lw=1.0, alpha=0.8, zorder=1)
    ax_a.text(1981.0, 304, 'Near-RT cooling band (290–325 K)', fontsize=8.0, color='#0E6251', fontweight='bold')
    ax_a.text(1981.0, 434, 'Mid-temperature peak zone (370–455 K)', fontsize=8.0, color='#78281F', fontweight='bold')

    for yr_div in (2000, 2008, 2018):
        ax_a.axvline(yr_div - 0.5, color='#CCCCCC', ls='--', lw=0.8, zorder=0)

    def grab_pts(topos):
        return [(fnum(r['year']), fnum(r['T_max_K']), fnum(r['zT_max']) or 1.0)
                for r in pbst_all if fnum(r['year']) and fnum(r['T_max_K']) and r['peak_topology'] in topos]

    pts_int = grab_pts({'interior'})
    pts_lbc = grab_pts({'left_boundary'})
    pts_plt = grab_pts({'plateau', 'right_boundary'})
    pts_unk = grab_pts({'unknown_start'})

    cmap = mpl.colormaps['YlGnBu']
    norm = mpl.colors.Normalize(vmin=0.6, vmax=2.0)

    sc1 = ax_a.scatter([p[0] for p in pts_int], [p[1] for p in pts_int],
                       c=[p[2] for p in pts_int], cmap=cmap, norm=norm,
                       s=46, edgecolors='#1C2833', linewidths=0.6, alpha=0.92, zorder=4,
                       label=f'Verified interior peak (n={len(pts_int)})')
    ax_a.scatter([p[0] for p in pts_lbc], [p[1] for p in pts_lbc],
                 c=[p[2] for p in pts_lbc], cmap=cmap, norm=norm,
                 marker='^', s=54, edgecolors=C_BRICK, linewidths=0.9, alpha=0.94, zorder=5,
                 label=f'Verified left-boundary ($T_{{\\mathrm{{start}}}}\\geq 295$ K, n={len(pts_lbc)})')
    ax_a.scatter([p[0] for p in pts_plt], [p[1] for p in pts_plt],
                 c=[p[2] for p in pts_plt], cmap=cmap, norm=norm,
                 marker='s', s=52, edgecolors=C_PLUM, linewidths=0.95, alpha=0.95, zorder=5,
                 label=f'Plateau / right-boundary (n={len(pts_plt)})')
    ax_a.scatter([p[0] for p in pts_unk], [p[1] for p in pts_unk],
                 facecolors='none', edgecolors='#626D71',
                 marker='o', s=38, linewidths=0.85, alpha=0.72, zorder=3,
                 label=f'Unreported $T_{{\\mathrm{{start}}}}$ (unknown boundary, n={len(pts_unk)})')

    annots = [
        (1996, 325, 'Navrátil 1996\n(325–350 K plateau)', (1985.5, 348)),
        (2005, 350, 'Jiang 2005 (ZM)', (1997.0, 388)),
        (2008, 373, 'Poudel 2008 (Science)', (2000.8, 416)),
        (2009, 300, 'Xie 2009*', (2000.6, 273)),
        (2010, 300, 'Shen 2010†', (2006.0, 273)),
        (2015, 320, 'Kim 2015 (Science)', (2010.2, 273)),
        (2016, 500, 'Xu 2016*', (2010.2, 495)),
        (2018, 396, 'Shin 2018', (2013.2, 434)),
        (2019, 316, 'Qiu 2019\n(−99 K)', (2015.8, 269)),
        (2020, 303, 'Nozari. 2020\n(303 K LBC)', (2020.0, 269)),
        (2022, 473.15, 'Qin 2022\n(+150 K)', (2019.0, 497)),
        (2025, 375, 'Zhou 2025', (2022.5, 422)),
        (2025, 343, 'Cao 2025\n(−50 K)', (2024.6, 269)),
    ]
    for x0, y0, txt, (xt, yt) in annots:
        ax_a.annotate(txt, xy=(x0, y0), xytext=(xt, yt),
                      fontsize=7.3, color='#1C2833',
                      arrowprops=dict(arrowstyle='->', color='#566573', lw=0.72, shrinkA=1, shrinkB=3),
                      zorder=6)

    cbar = fig.colorbar(sc1, ax=ax_a, pad=0.015, aspect=26)
    cbar.set_label('Reported peak $zT_{\\max}$ (verified-start points)', fontsize=8.5)
    ax_a.set_xlim(1980, 2028.0)
    ax_a.set_ylim(262, 535)
    ax_a.set_xlabel('Publication year')
    ax_a.set_ylabel('Peak temperature $T_{\\max}$ (K)')
    ax_a.grid(axis='y', alpha=0.22, lw=0.6)
    ax_a.legend(loc='upper left', bbox_to_anchor=(0.0, 0.99), ncol=2, fontsize=7.3,
                frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_a, 'a', x=-0.055, y=1.03)

    # --- Panel b: Three-track stratification (1980-2007 historical baseline vs 2008-2017 vs 2018-2026) ---
    rng = np.random.default_rng(42)
    groups = [
        ('1980–2007\n(Purposive Baseline)', ['1980-1999', '2000-2007']),
        ('2008–2017\n(Nanostructuring)', ['2008-2017']),
        ('2018–2026\n(Bifurcation)', ['2018-2026']),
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
    ax_b.text(-0.46, 466,
              '1980–2007 sparse early baseline:\n1980–99: 1 curve (325–350 K plateau)\n+ 9 RT pts; 2000–07: 5 core (3 DOIs)',
              fontsize=7.0, color=C_SLATE,
              bbox=dict(boxstyle='round,pad=0.28', fc='#F8F9F9', ec='#D5D8DC', lw=0.7))
    ax_b.set_xticks([0, 1, 2])
    ax_b.set_xticklabels([g[0] for g in groups], fontsize=8.0)
    ax_b.set_xlim(-0.52, 2.55)
    ax_b.set_ylim(280, 515)
    ax_b.set_ylabel('Peak temperature $T_{\\max}$ (K)')
    ax_b.grid(axis='y', alpha=0.22, lw=0.6)
    handles_b = [Patch(facecolor=c, alpha=0.45, edgecolor=c, label=n) for n, _, c, _ in tracks]
    ax_b.legend(handles=handles_b, loc='lower right', fontsize=7.5, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_b, 'b', x=-0.13, y=1.04)

    # --- Panel c: Core medians of zT_max vs zT_300K ---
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
                  ha='center', va='bottom', fontsize=7.3, color=C_BRICK)
        ax_c.text(x_e[i] + 0.08, zr_c[i] - zr_err[0, i] - 0.05, f"{zr_c[i]:.2f}\n(n={zr_n[i]})",
                  ha='center', va='top', fontsize=7.3, color='#0E6251')

    ax_c.set_xticks(x_e)
    ax_c.set_xticklabels(era_names)
    ax_c.set_xlim(-0.45, 3.45)
    ax_c.set_ylim(0.50, 1.75)
    ax_c.set_ylabel('Dimensionless figure of merit $zT$')
    ax_c.grid(axis='y', alpha=0.22, lw=0.6)
    ax_c.legend(loc='upper left', fontsize=7.5, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_c, 'c', x=-0.13, y=1.04)

    save_fig(fig, 'Fig2_Historical_Peak_Migration')


# =============================================================================
# FIGURE 4: Pillar A (Within-Study Paired Gains), Cross-Study Sensitivity & Integrals
# =============================================================================
def make_fig4():
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.6))
    plt.subplots_adjust(hspace=0.31, wspace=0.28)
    ax_a, ax_b, ax_c, ax_d = axes.flat

    # --- Panel a: PILLAR A — Within-study paired Peak gain vs Near-RT gain by pure ΔT_max ---
    paired = [r for r in pbst_core
              if all(fnum(r.get(k)) is not None for k in ('T_max_K', 'zT_max', 'zT_300K', 'ctrl_T_max_K', 'ctrl_zT_max', 'ctrl_zT_300K'))]
    ax_a.plot([-65, 175], [-65, 175], color='#1C2833', ls='--', lw=1.2, zorder=2, label='1:1 parity ($\\Delta zT_{\\mathrm{RT}} = \\Delta zT_{\\max}$)')
    ax_a.axhline(0, color='#ABB2B9', ls=':', lw=0.85, zorder=1)
    ax_a.axvline(0, color='#ABB2B9', ls=':', lw=0.85, zorder=1)

    grp_specs = [
        ('Right-shifted (ΔT_max >= +10 K)', 'Right-shift ($\\Delta T_{\\max} \\geq +10$ K)', C_BRICK, 'D'),
        ('Near-zero shift (|ΔT_max| < 10 K)', 'Near-zero ($|\\Delta T_{\\max}| < 10$ K)', C_BLUE, 's'),
        ('Left-shifted (ΔT_max <= -10 K)', 'Left-shift ($\\Delta T_{\\max} \\leq -10$ K)', C_TEAL, 'o'),
    ]
    for gkey, glbl, col, mk in grp_specs:
        sub = [r for r in paired if r['paired_shift_group'] == gkey]
        int_ctrl = [r for r in sub if abs(fnum(r['ctrl_zT_max']) - fnum(r['ctrl_zT_300K'])) > 1e-6]
        rt_ctrl  = [r for r in sub if abs(fnum(r['ctrl_zT_max']) - fnum(r['ctrl_zT_300K'])) <= 1e-6]
        if int_ctrl:
            ax_a.scatter([fnum(r['peak_gain_pct']) for r in int_ctrl],
                         [fnum(r['RT_gain_pct']) for r in int_ctrl],
                         c=col, marker=mk, s=44, edgecolors='white', lw=0.45, alpha=0.90,
                         label=f"{glbl} (n={len(sub)})", zorder=4)
        if rt_ctrl:
            ax_a.scatter([fnum(r['peak_gain_pct']) for r in rt_ctrl],
                         [fnum(r['RT_gain_pct']) for r in rt_ctrl],
                         facecolors='white', edgecolors=col, marker=mk, s=44, lw=1.25, alpha=0.95, zorder=5)

    # Extra legend cue for hollow boundary-control points
    handles_a, labels_a = ax_a.get_legend_handles_labels()
    handles_a.append(Line2D([0], [0], marker='o', color='w', markerfacecolor='white',
                            markeredgecolor='#34495E', markeredgewidth=1.2, ms=6.2,
                            label='Hollow: control peaked at RT'))
    ax_a.legend(handles=handles_a, loc='upper left', fontsize=6.9, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')

    pa = stats_summary['pillar_a_paired_gains']
    rs = pa['right_shift_ge10K']
    rs_ex = pa['right_shift_excl_ctrl_at_rt']
    ls_s = pa['left_shift_le_neg10K']
    ax_a.text(0.41, 0.04,
              f"Right-shift $\\geq +10$ K ($n={rs['n_pairs']}$, {rs['n_dois']} DOIs):\n"
              f"• RT gain < peak gain: {rs['rt_gain_lt_peak_gain']}/{rs['n_pairs']} (med. {rs['median_diff_pp']:+.1f} pp)\n"
              f"• Excl. RT-peaked ctrl: {rs_ex['rt_gain_lt_peak_gain']}/{rs_ex['n_pairs']} (med. {rs_ex['median_diff_pp']:+.1f} pp)\n"
              f"Left-shift $\\leq -10$ K ($n={ls_s['n_pairs']}$): med. {ls_s['median_diff_pp']:+.1f} pp",
              transform=ax_a.transAxes, fontsize=6.8, color='#1C2833',
              bbox=dict(boxstyle='round,pad=0.30', fc='#F8F9F9', ec='#BDC3C7', lw=0.8))

    ax_a.set_xlim(-60, 165)
    ax_a.set_ylim(-60, 165)
    ax_a.set_xlabel('Within-study peak $zT_{\\max}$ relative gain (%)')
    ax_a.set_ylabel('Within-study near-RT $zT_{\\mathrm{RT}}$ relative gain (%)')
    ax_a.grid(alpha=0.22, lw=0.6)
    panel_label(ax_a, 'a')

    # --- Panel b: Cross-study T_max vs zT_300K & zT_max WITH honest sensitivity table ---
    p_zmax = [(fnum(r['T_max_K']), fnum(r['zT_max'])) for r in pbst_core if fnum(r['T_max_K']) and fnum(r['zT_max'])]
    p_z300 = [(fnum(r['T_max_K']), fnum(r['zT_300K'])) for r in pbst_core if fnum(r['T_max_K']) and fnum(r['zT_300K'])]
    xm, ym = np.array([p[0] for p in p_zmax]), np.array([p[1] for p in p_zmax])
    xr, yr = np.array([p[0] for p in p_z300]), np.array([p[1] for p in p_z300])
    rho_m, pm = stats.spearmanr(xm, ym)
    rho_r, pr = stats.spearmanr(xr, yr)

    ax_b.scatter(xm, ym, c=C_BLUE, s=26, alpha=0.40, edgecolors='none',
                 label=f"Peak $zT_{{\\max}}$ ($\\rho=+{rho_m:.3f}, p={pm:.2f}, n={len(xm)}$)")
    ax_b.scatter(xr, yr, c=C_BRICK, marker='s', s=30, alpha=0.68, edgecolors='white', lw=0.35,
                 label=f"Near-RT $zT_{{300\\,\\mathrm{{K}}}}$ ($\\rho={rho_r:.3f}, p={pr:.3f}, n={len(xr)}$)")

    for xarr, yarr, col in [(xm, ym, C_BLUE), (xr, yr, C_BRICK)]:
        sl, ic = np.polyfit(xarr, yarr, 1)
        xg = np.linspace(295, 480, 100)
        yg = sl * xg + ic
        resid = yarr - (sl * xarr + ic)
        s_err = np.sqrt(np.sum(resid ** 2) / (len(xarr) - 2))
        ci = 1.96 * s_err * np.sqrt(1.0 / len(xarr) + (xg - np.mean(xarr)) ** 2 / np.sum((xarr - np.mean(xarr)) ** 2))
        ax_b.plot(xg, yg, color=col, lw=1.7)
        ax_b.fill_between(xg, yg - ci, yg + ci, color=col, alpha=0.13)

    cs = stats_summary['cross_study_Tmax_vs_zT300_sensitivity']
    ax_b.text(0.03, 0.04,
              "Cross-study $T_{\\max}$ vs. $zT_{300\\,\\mathrm{K}}$ sensitivity:\n"
              f"• By record ($n={cs['pbst_core_by_record']['n']}$): $\\rho={cs['pbst_core_by_record']['rho']:.3f}$, $p={cs['pbst_core_by_record']['p']:.3f}$\n"
              f"• By DOI equal-wt ({cs['pbst_core_by_doi_median']['n_dois']}): $\\rho={cs['pbst_core_by_doi_median']['rho']:.3f}$, $p={cs['pbst_core_by_doi_median']['p']:.3f}$\n"
              f"• Strict co-dir ($n={cs['pbst_strict_codir']['n']}$): $\\rho={cs['pbst_strict_codir']['rho']:.3f}$, $p={cs['pbst_strict_codir']['p']:.3f}$\n"
              f"• DOI boot 95% CI: [{cs['pbst_core_doi_bootstrap_95ci']['ci95_lo']:.3f}, {cs['pbst_core_doi_bootstrap_95ci']['ci95_hi']:+.3f}]",
              transform=ax_b.transAxes, fontsize=6.7, color='#1C2833',
              bbox=dict(boxstyle='round,pad=0.28', fc='#F8F9F9', ec='#BDC3C7', lw=0.8))

    ax_b.set_xlim(290, 490)
    ax_b.set_ylim(0.25, 2.38)
    ax_b.set_xlabel('Peak temperature $T_{\\max}$ (K)')
    ax_b.set_ylabel('Figure of merit $zT$')
    ax_b.grid(alpha=0.22, lw=0.6)
    ax_b.legend(loc='upper right', fontsize=7.3, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_b, 'b')

    # --- Panel c: Cleaned unextrapolated curves ---
    ax_c.axvspan(250, 320, color='#E8F8F5', alpha=0.85, zorder=0)
    ax_c.axvspan(320, 350, color='#EBF5FB', alpha=0.65, zorder=0)
    ax_c.text(254, 2.04, 'Sub-RT/RT\ncooling\n(250–320 K)', fontsize=7.1, color='#0E6251', va='top')
    ax_c.text(323, 2.04, '300–350 K\nscreening', fontsize=6.9, color=C_BLUE, va='top')

    c_grouped = defaultdict(list)
    for r in curves:
        c_grouped[(r['study'], r['sample_label'])].append((fnum(r['T_K']), fnum(r['zT'])))

    selected_curves = [
        (('Kim 2015', 'Liquid-phase compacted Te-MS BST'), 'Kim 2015 (320 K, axis unverified)', C_TEAL, '-', 'o'),
        (('Nozariasbmarz 2020', 'Type (I)-p (RT-anchored)'), 'Nozariasbmarz 2020 I-p (303 K LBC)', '#1F618D', '-', 's'),
        (('Shen 2010', 'Hot-forged BST-A'), 'Shen 2010 (300 K, cross-axis*)', '#2E86C1', '--', '^'),
        (('Navrátil 1996', 'Cold-pressed Sb1.53Bi0.47Te3 (130-300 μm)'), 'Navrátil 1996 (325–350 K plateau)', C_SLATE, '-.', 'v'),
        (('Poudel 2008', 'BM+HP Nanocrystalline BiSbTe'), 'Poudel 2008 (373 K)', C_AMBER, '-', 'D'),
        (('Bano 2021', 'Bi0.5Sb1.46Ni0.04Te3'), 'Bano 2021 Ni-doped (433 K)', C_BRICK, '-', 'P'),
        (('Qin 2022', 'Nanotwin Bi0.4Sb1.6Te2.97 (δ=-0.03)'), 'Qin 2022 Nanotwin (473 K)', '#7B241C', '--', 'X'),
        (('Cao 2025', 'ZM Bi0.48Sb1.52Te3 + 3 wt% Te'), 'Cao 2025 ZM+3%Te (343 K)', C_PLUM, ':', 'o'),
    ]
    for key, lbl, col, ls, mk in selected_curves:
        pts = sorted(c_grouped.get(key, []))
        if pts:
            ax_c.plot([p[0] for p in pts], [p[1] for p in pts], color=col, ls=ls, lw=1.6,
                      marker=mk, ms=3.8, label=lbl, zorder=4)

    ax_c.set_xlim(150, 535)
    ax_c.set_ylim(0.25, 2.22)
    ax_c.set_xlabel('Temperature $T$ (K)')
    ax_c.set_ylabel('Extracted $zT(T)$ (zero extrapolation)')
    ax_c.grid(alpha=0.22, lw=0.6)
    ax_c.legend(loc='upper right', fontsize=6.5, ncol=1, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_c, 'c')

    # --- Panel d: Deduplicated 23 modified curves directly from integrals CSV (zero plot-time dedup hack!) ---
    mod_both = [r for r in integrals if r['sample_role'] == 'mod' and fnum(r['zT_avg_300_350K']) and fnum(r['zT_avg_300_450K'])]
    s_max = sorted(mod_both, key=lambda x: fnum(x['zT_max']), reverse=True)
    s_rt  = sorted(mod_both, key=lambda x: fnum(x['zT_avg_300_350K']), reverse=True)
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
        ('Nozariasbmarz 2020', 'Type (I)-p (RT-anchored)', 'Nozari. 2020 I-p (303 K)'),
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
        ax_d.text(1.04, r2, f"#{r2} {nice}{delta_str}", va='center', ha='left', fontsize=7.0, color=col, fontweight='bold' if abs(diff) >= 3 else 'normal')
        ax_d.text(-0.04, r1, f"#{r1}", va='center', ha='right', fontsize=7.0, color=col)

    cd = stats_summary['curve_ranking_diagnostics']['all_mod_300_450K']
    cd_ex = stats_summary['curve_ranking_diagnostics']['excl_Lee_2022']
    ax_d.text(0.02, 0.02,
              f"Overall rank $\\rho = +{cd['spearman_rho']:.3f}$ ({cd['inversions']}/{cd['non_tied_pairs']} inv., top-5 match {cd['top5_overlap']}/5)\n"
              f"Excl. Lee 2022 Cu series: $\\rho = +{cd_ex['spearman_rho']:.3f}$ ({cd_ex['inversions']}/{cd_ex['non_tied_pairs']} inv.)",
              transform=ax_d.transAxes, fontsize=6.6, color='#34495E',
              bbox=dict(boxstyle='round,pad=0.22', fc='#F8F9F9', ec='#D5D8DC', lw=0.7))

    ax_d.invert_yaxis()
    ax_d.set_xlim(-0.22, 2.15)
    ax_d.set_ylim(len(s_max) + 2.8, 0.2)
    ax_d.set_xticks([0, 1])
    ax_d.set_xticklabels(['Rank by peak\n$zT_{\\max}$', 'Rank by screening\n$zT_{\\mathrm{avg}}$ (300–350 K)'], fontsize=8.3, fontweight='bold')
    ax_d.set_ylabel(f'Rank among {len(s_max)} modified curves ({cd["n_dois"]} DOIs)')
    ax_d.spines['left'].set_visible(False)
    ax_d.set_yticks([])
    panel_label(ax_d, 'd', x=-0.08, y=1.04)

    save_fig(fig, 'Fig4_High_zTmax_Trap_and_Integrals')


# =============================================================================
# FIGURE 5: Pillar B (Within-Study Δln p_H vs ΔT_max), Degeneracy, Pisarenko & Eg_GS
# =============================================================================
def make_fig5():
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.4))
    plt.subplots_adjust(hspace=0.31, wspace=0.27)
    ax_a, ax_b, ax_c, ax_d = axes.flat

    # --- Panel a: Cross-study p_H vs T_max (NO fake green recommendation window; NO fake S=200!) ---
    sub_with_S = [(fnum(r['p_H_300K_1e19']), fnum(r['T_max_K']), abs(fnum(r['S_300K_uVK'])))
                  for r in pbst_core if fnum(r['p_H_300K_1e19']) and fnum(r['T_max_K']) and fnum(r['S_300K_uVK']) is not None]
    sub_no_S   = [(fnum(r['p_H_300K_1e19']), fnum(r['T_max_K']))
                  for r in pbst_core if fnum(r['p_H_300K_1e19']) and fnum(r['T_max_K']) and fnum(r['S_300K_uVK']) is None]
    xa_all = np.array([p[0] for p in sub_with_S] + [p[0] for p in sub_no_S])
    ya_all = np.array([p[1] for p in sub_with_S] + [p[1] for p in sub_no_S])

    sc_a = ax_a.scatter([p[0] for p in sub_with_S], [p[1] for p in sub_with_S],
                        c=[p[2] for p in sub_with_S], cmap='RdYlBu_r', vmin=125, vmax=265, s=46,
                        edgecolors='#1C2833', lw=0.5, alpha=0.92, zorder=4,
                        label=f'$|S_{{300\\,\\mathrm{{K}}}}|$ reported ($n={len(sub_with_S)}$)')
    if sub_no_S:
        ax_a.scatter([p[0] for p in sub_no_S], [p[1] for p in sub_no_S],
                     facecolors='none', edgecolors='#626D71', marker='o', s=44, lw=1.1, alpha=0.85, zorder=3,
                     label=f'$|S_{{300\\,\\mathrm{{K}}}}|$ unreported ($n={len(sub_no_S)}$)')
    cbar_a = fig.colorbar(sc_a, ax=ax_a, pad=0.02, aspect=24)
    cbar_a.set_label('$|S_{300\\,\\mathrm{K}}|$ ($\\mu$V K$^{-1}$)', fontsize=8.2)
    sl, ic = np.polyfit(np.log10(xa_all), ya_all, 1)
    xg = np.logspace(np.log10(0.4), np.log10(13.0), 100)
    ax_a.plot(xg, sl * np.log10(xg) + ic, color=C_SLATE, ls='--', lw=1.4, zorder=2)
    rho_a, p_a = stats.spearmanr(xa_all, ya_all)
    ax_a.text(0.03, 0.82, f"Cross-study Spearman\n$\\rho = +{rho_a:.3f}$, $p = {fmt_p_latex(p_a)}$ ($n={len(xa_all)}$)",
              transform=ax_a.transAxes, fontsize=7.6, fontweight='bold',
              bbox=dict(boxstyle='round,pad=0.28', fc='#F8F9F9', ec='#BDC3C7', lw=0.8))
    ax_a.set_xscale('log')
    ax_a.set_xlim(0.35, 15.0)
    ax_a.set_ylim(285, 492)
    ax_a.set_xlabel('Room-temperature Hall hole concentration $p_{\\mathrm{H}}$ ($10^{19}$ cm$^{-3}$)')
    ax_a.set_ylabel('Peak temperature $T_{\\max}$ (K)')
    ax_a.grid(alpha=0.22, lw=0.6)
    ax_a.legend(loc='upper right', fontsize=7.1, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_a, 'a')

    # --- Panel b: PILLAR B — Within-study Δln(p_H) vs ΔT_max + S_300K inset ---
    pair_ph_strict = [(fnum(r['delta_ln_pH']), fnum(r['delta_T_max_K'])) for r in pbst_strict
                      if fnum(r['delta_ln_pH']) is not None and fnum(r['delta_T_max_K']) is not None]
    pair_ph_other  = [(fnum(r['delta_ln_pH']), fnum(r['delta_T_max_K'])) for r in pbst_core
                      if r['anisotropy_tier'] != '严格同轴匹配' and fnum(r['delta_ln_pH']) is not None and fnum(r['delta_T_max_K']) is not None]
    xb_s = np.array([p[0] for p in pair_ph_strict])
    yb_s = np.array([p[1] for p in pair_ph_strict])
    xb_all = np.array([p[0] for p in pair_ph_strict + pair_ph_other])
    yb_all = np.array([p[1] for p in pair_ph_strict + pair_ph_other])

    ax_b.axhline(0, color='#95A5A6', ls=':', lw=0.9)
    ax_b.axvline(0, color='#95A5A6', ls=':', lw=0.9)
    ax_b.scatter(xb_s, yb_s, c=C_TEAL, marker='o', s=50, edgecolors='#1C2833', lw=0.55, alpha=0.92, zorder=5,
                 label=f'Strict co-directional ($n={len(xb_s)}$)')
    if pair_ph_other:
        ax_b.scatter([p[0] for p in pair_ph_other], [p[1] for p in pair_ph_other],
                     facecolors='white', edgecolors=C_BLUE, marker='D', s=44, lw=1.15, alpha=0.90, zorder=4,
                     label=f'Other full-text core ($n={len(pair_ph_other)}$)')
    sl_b, ic_b = np.polyfit(xb_all, yb_all, 1)
    xg_b = np.linspace(min(xb_all) - 0.1, max(xb_all) + 0.1, 100)
    ax_b.plot(xg_b, sl_b * xg_b + ic_b, color=C_SLATE, ls='--', lw=1.5, zorder=3)

    pb = stats_summary['pillar_b_within_study_transport']
    pc = pb['paired_dlnpH_vs_dTmax_core']
    ps = pb['paired_dlnpH_vs_dTmax_strict_codir']
    ax_b.text(0.03, 0.78,
              f"Within-study $\\Delta\\ln p_H$ vs. $\\Delta T_{{\\max}}$:\n"
              f"• Core ($n={pc['n']}$): $\\rho=+{pc['rho']:.3f}$, $p={fmt_p_latex(pc['p'])}$\n"
              f"• Strict co-dir ($n={ps['n']}$): $\\rho=+{ps['rho']:.3f}$, $p={fmt_p_latex(ps['p'])}$",
              transform=ax_b.transAxes, fontsize=7.2, fontweight='bold', color='#1C2833',
              bbox=dict(boxstyle='round,pad=0.28', fc='#F8F9F9', ec='#BDC3C7', lw=0.8))

    # Inset: S_300K vs T_max (n=72, rho=-0.626)
    ins = ax_b.inset_axes([0.57, 0.11, 0.40, 0.36])
    sub_s = [(abs(fnum(r['S_300K_uVK'])), fnum(r['T_max_K'])) for r in pbst_core if fnum(r['S_300K_uVK']) and fnum(r['T_max_K'])]
    xi, yi = np.array([p[0] for p in sub_s]), np.array([p[1] for p in sub_s])
    ins.scatter(xi, yi, c=C_BLUE, s=16, alpha=0.68, edgecolors='none')
    sl_i, ic_i = np.polyfit(xi, yi, 1)
    ins.plot([120, 290], [sl_i * 120 + ic_i, sl_i * 290 + ic_i], color=C_BRICK, ls='--', lw=1.0)
    rho_i, _ = stats.spearmanr(xi, yi)
    ins.text(0.42, 0.78, f"$\\rho={rho_i:.2f}$\n$n={len(xi)}$", transform=ins.transAxes, fontsize=6.6, fontweight='bold')
    ins.set_xlabel('$|S_{300\\,\\mathrm{K}}|$ ($\\mu$V K$^{-1}$)', fontsize=6.6, labelpad=1.5)
    ins.set_ylabel('$T_{\\max}$ (K)', fontsize=6.6, labelpad=1.5)
    ins.tick_params(labelsize=6.2, pad=1.5)
    ins.set_xlim(110, 300); ins.set_ylim(285, 485)

    ax_b.set_xlim(-1.15, 1.35)
    ax_b.set_ylim(-120, 145)
    ax_b.set_xlabel('Within-study carrier shift $\\Delta\\ln p_{\\mathrm{H}} = \\ln(p_{\\mathrm{H,mod}}/p_{\\mathrm{H,ctrl}})$')
    ax_b.set_ylabel('Within-study peak shift $\\Delta T_{\\max}$ (K)')
    ax_b.grid(alpha=0.22, lw=0.6)
    ax_b.legend(loc='upper right', fontsize=7.0, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_b, 'b')

    # --- Panel c: Unified Pisarenko plot ---
    sub_c = [(fnum(r['p_H_300K_1e19']), abs(fnum(r['S_300K_uVK'])), r['mechanism_family'])
             for r in pbst_core if fnum(r['p_H_300K_1e19']) and fnum(r['S_300K_uVK']) and fnum(r['p_H_300K_1e19']) > 0.2]
    etas = np.linspace(-2.5, 10.0, 120)
    S_curve = np.array([pl.seebeck_spb_uVK(e) for e in etas])
    med_mstar = stats_summary['lorenz_physics_audit']['mstar_dos_core']['median']
    for m_val, ls_m, col_m, lbl_m in [(0.8, ':', C_GRAY, '$m_d^* = 0.8\\,m_e$'),
                                       (med_mstar, '-', C_SLATE, f'Median $m_d^* = {med_mstar:.2f}\\,m_e$'),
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
    ax_c.legend(loc='upper right', fontsize=6.9, ncol=1, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_c, 'c')

    # --- Panel d: Strict Goldsmid-Sharp Eg_GS with same-sample comparison ---
    sub_d = [(fnum(r['T_max_K']), fnum(r['Eg_GS_eV']), r['first_author'].split()[-1] + ' ' + r['year'])
             for r in pbst_core if fnum(r['T_max_K']) and fnum(r['Eg_GS_eV'])]
    xd, yd = np.array([p[0] for p in sub_d]), np.array([p[1] for p in sub_d])
    q25_e, q75_e = np.percentile(yd, [25, 75])
    ax_d.axhspan(q25_e, q75_e, color='#EBF5FB', alpha=0.85, zorder=0)
    ax_d.axhline(np.median(yd), color=C_BLUE, ls='--', lw=1.3, label=f"Median $E_{{g,\\mathrm{{GS}}}} = {np.median(yd):.3f}$ eV (IQR)")
    ax_d.scatter(xd, yd, c=C_PLUM, s=52, edgecolors='white', lw=0.5, alpha=0.9, zorder=4)
    ss_eg = pb['same_sample_Eg_vs_Tmax']
    ss_s  = pb['same_sample_S300_vs_Tmax']
    ax_d.text(0.03, 0.70,
              f"Strict $E_{{g,\\mathrm{{GS}}}} = 2e|S_{{\\max}}|T(S_{{\\max}})$ ($n={ss_eg['n']}$):\n"
              f"• $E_{{g,\\mathrm{{GS}}}}$ vs. $T_{{\\max}}$: $\\rho=+{ss_eg['rho']:.3f}$ ($p={ss_eg['p']:.2f}$)\n"
              f"• Same-subset $S_{{300\\,\\mathrm{{K}}}}$ ($n={ss_s['n']}$): $\\rho={ss_s['rho']:.3f}$ ($p={fmt_p_latex(ss_s['p'])}$)\n"
              f"  (apparent estimator under degeneracy)",
              transform=ax_d.transAxes, fontsize=7.0, color='#1C2833',
              bbox=dict(boxstyle='round,pad=0.28', fc='#F8F9F9', ec='#BDC3C7', lw=0.8))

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
            ax_d.annotate(nm, xy=(x0, y0), xytext=(xt, yt), fontsize=7.3, color='#1C2833',
                          arrowprops=dict(arrowstyle='->', color='#7F8C8D', lw=0.65))

    ax_d.set_xlim(290, 485)
    ax_d.set_ylim(0.125, 0.242)
    ax_d.set_xlabel('Peak temperature $T(zT_{\\max})$ (K)')
    ax_d.set_ylabel('Apparent Goldsmid–Sharp gap $E_{g,\\mathrm{GS}}$ (eV)')
    ax_d.grid(alpha=0.22, lw=0.6)
    ax_d.legend(loc='upper right', fontsize=7.3, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_d, 'd')

    save_fig(fig, 'Fig5_Degeneracy_Pisarenko_Bandgap')


# =============================================================================
# FIGURE 6: Lorenz Number, Inelastic Stress Test & Gain Decomposition
# =============================================================================
def make_fig6():
    fig, axes = plt.subplots(1, 3, figsize=(14.6, 5.0))
    plt.subplots_adjust(wspace=0.29)
    ax_a, ax_b, ax_c = axes

    la = stats_summary['lorenz_physics_audit']
    sub_a = [(fnum(r['kappa_res_SPB_WmK']), fnum(r['kappa_res_L0_WmK']))
             for r in phys if r['in_high_conf_core'] == 'True' and fnum(r['kappa_res_SPB_WmK']) is not None and fnum(r['kappa_res_L0_WmK']) is not None]
    x_spb = np.array([p[0] for p in sub_a])
    y_l0  = np.array([p[1] for p in sub_a])
    pos_both = (y_l0 > 0) & (x_spb > 0)
    neg_l0_only = (y_l0 <= 0) & (x_spb > 0)
    neg_spb = x_spb <= 0

    ax_a.plot([-0.15, 1.65], [-0.15, 1.65], color='#566573', ls='--', lw=1.2, label='1:1 parity ($L_0 = L_{\\mathrm{SPB}}$)')
    ax_a.axhline(0, color=C_BRICK, ls=':', lw=1.0)
    ax_a.axvline(0, color=C_PLUM, ls=':', lw=0.9)
    ax_a.axhspan(-0.60, 0, color='#FDEDEC', alpha=0.82, zorder=0)
    ax_a.scatter(x_spb[pos_both], y_l0[pos_both], c=C_BLUE, s=36, edgecolors='white', lw=0.45, alpha=0.85,
                 label=f'Admissible $L_0$ ($n={pos_both.sum()}$)', zorder=4)
    ax_a.scatter(x_spb[neg_l0_only], y_l0[neg_l0_only], c=C_BRICK, marker='X', s=62, edgecolors='#111111', lw=0.5,
                 label=f'$\\kappa_{{\\mathrm{{res}},L_0}} \\leq 0$ only ($n={neg_l0_only.sum()}$)', zorder=5)
    if neg_spb.any():
        ax_a.scatter(x_spb[neg_spb], y_l0[neg_spb], c=C_PLUM, marker='P', s=70, edgecolors='#111111', lw=0.55,
                     label=f'Negative elastic SPB ($n={neg_spb.sum()}$)', zorder=6)

    u_med = la['L0_kres_underest_pct_core']['median']
    u_q25 = la['L0_kres_underest_pct_core']['q25']
    u_q75 = la['L0_kres_underest_pct_core']['q75']
    ax_a.text(0.04, 0.77,
              f"Constant $L_0 = 2.45\\times 10^{{-8}}$ W$\\Omega$K$^{{-2}}$\nunderestimates $\\kappa_L + \\kappa_b$\nby median {u_med:.1f}% (IQR {u_q25:.0f}–{u_q75:.0f}%)",
              transform=ax_a.transAxes, fontsize=7.3, color='#1C2833',
              bbox=dict(boxstyle='round,pad=0.28', fc='#F8F9F9', ec='#BDC3C7', lw=0.75))
    ax_a.set_xlim(-0.15, 1.60)
    ax_a.set_ylim(-0.55, 1.48)
    ax_a.set_xlabel('SPB residual thermal conductivity $\\kappa_{\\mathrm{res,SPB}}$ (W m$^{-1}$ K$^{-1}$)')
    ax_a.set_ylabel('Constant-$L_0$ residual $\\kappa_{\\mathrm{res},L_0}$ (W m$^{-1}$ K$^{-1}$)')
    ax_a.grid(alpha=0.22, lw=0.6)
    ax_a.legend(loc='lower right', fontsize=6.9, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_a, 'a')

    # --- Panel b: Inelastic Lorenz stress test (clear both denominators!) ---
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
        ax_b.plot([vmin, vmax], [idx, idx], color=col, lw=1.9, alpha=0.85, zorder=3)
        ax_b.scatter([val100], [idx], color=col, s=14, zorder=4)

    n_p = la['paired_kres_n']
    n_f1 = la['paired_kres_drop_SPB_f100_n']
    n_cm = la['paired_kres_drop_all_common_f_n']
    n_as = la['paired_kres_drop_all_asym_f_n']
    n_lost = la['elastic_drop_lost_robustness_n']
    p_lost = la['elastic_drop_lost_robustness_pct']
    ax_b.text(0.39, 0.06,
              f"Stress test ($N={n_p}$ core pairs, $f\\in[0.70,1.00]$):\n"
              f"• Elastic $f=1.00$ drop: {n_f1}/{n_p} ({100*n_f1/n_p:.1f}%)\n"
              f"• All common $f$: {n_cm}/{n_p} ({100*n_cm/n_p:.1f}%)\n"
              f"• Asymmetric $f$: {n_as}/{n_p} ({100*n_as/n_p:.1f}%)\n"
              f"• Elastic drops losing robustness: {n_lost}/{n_f1} ({p_lost:.1f}%)",
              transform=ax_b.transAxes, fontsize=6.7, color='#1C2833',
              bbox=dict(boxstyle='round,pad=0.28', fc='#F8F9F9', ec='#BDC3C7', lw=0.75))
    handles_b = [
        Line2D([0], [0], color=C_TEAL, lw=2.2, label=f'Robust asymmetric $f$ ({n_as}/{n_p})'),
        Line2D([0], [0], color=C_AMBER, lw=2.2, label=f'Robust common $f$ only ({n_cm - n_as}/{n_p})'),
        Line2D([0], [0], color=C_BRICK, lw=2.2, label=f'No elastic drop / sign flip ({n_p - n_cm}/{n_p})'),
    ]
    ax_b.legend(handles=handles_b, loc='upper left', fontsize=6.8, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    ax_b.set_xlim(-88, 65)
    ax_b.set_ylim(-1.5, len(pair_ranges) + 5.0)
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
    sc_c = ax_c.scatter(xc, yc, c=zc, cmap='RdBu', vmin=-0.5, vmax=0.7, s=46,
                        edgecolors='#1C2833', lw=0.5, alpha=0.92, zorder=4)
    cbar_c = fig.colorbar(sc_c, ax=ax_c, pad=0.02, aspect=22)
    cbar_c.set_label('$\\ln(zT_{\\mathrm{RT,mod}} / zT_{\\mathrm{RT,ctrl}})$', fontsize=8.0)
    ax_c.text(0.54, 0.87, 'Synergistic\n$\\mu_W\\uparrow$ & $\\kappa_{\\mathrm{res}}\\downarrow$', transform=ax_c.transAxes, fontsize=7.3, color='#0E6251', fontweight='bold')
    ax_c.text(0.04, 0.87, 'Phonon-scattering\ndominated', transform=ax_c.transAxes, fontsize=7.3, color=C_BLUE)
    ax_c.text(0.58, 0.06, 'Mobility-driven', transform=ax_c.transAxes, fontsize=7.3, color=C_AMBER)
    ax_c.set_xlim(-0.55, 0.65)
    ax_c.set_ylim(-0.48, 0.95)
    ax_c.set_xlabel('Electronic gain $\\Delta\\ln\\mu_W$ (300 K)')
    ax_c.set_ylabel('Thermal suppression $-\\Delta\\ln\\kappa_{\\mathrm{res,SPB}}$ (300 K)')
    ax_c.grid(alpha=0.22, lw=0.6)
    panel_label(ax_c, 'c')

    save_fig(fig, 'Fig6_Lorenz_Inelastic_Decoupling')


# =============================================================================
# FIGURE 7: Credibility Audits (Anisotropy Tiers, Explicit Peak Topology, Dose Bias)
# =============================================================================
def make_fig7():
    fig, axes = plt.subplots(1, 3, figsize=(15.2, 5.0))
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
        ax_a.text(i, 270, f"n={len(t_vals)}/{len(z_vals)}", ha='center', va='bottom', fontsize=7.1, color='#444444')

    ax_a.set_xticks(range(4))
    ax_a.set_xticklabels([t[1] for t in tiers], fontsize=7.6)
    ax_a.set_ylim(265, 515)
    ax_a2.set_ylim(0.0, 1.85)
    ax_a.set_ylabel('Peak temperature $T_{\\max}$ (K, boxes)', color=C_SLATE)
    ax_a2.set_ylabel('Median $zT_{300\\,\\mathrm{K}}$ (diamonds, IQR)', color='#1C2833')
    ax_a.grid(axis='y', alpha=0.22, lw=0.6)
    panel_label(ax_a, 'a')

    # --- Panel b: EXPLICIT 4-category peak topology stack (NEVER lump unknown_start into interior!) ---
    bins = [
        ('$\\leq 310$ K', lambda t: t <= 310),
        ('310–340 K', lambda t: 310 < t <= 340),
        ('340–380 K', lambda t: 340 < t <= 380),
        ('$> 380$ K', lambda t: t > 380),
    ]
    c_int, c_plt, c_lbc, c_unk = [], [], [], []
    for _, pred in bins:
        sub = [r for r in pbst_all if fnum(r['T_max_K']) is not None and pred(fnum(r['T_max_K']))]
        c_int.append(sum(1 for r in sub if r['peak_topology'] == 'interior'))
        c_plt.append(sum(1 for r in sub if r['peak_topology'] in ('plateau', 'right_boundary')))
        c_lbc.append(sum(1 for r in sub if r['peak_topology'] == 'left_boundary'))
        c_unk.append(sum(1 for r in sub if r['peak_topology'] == 'unknown_start'))

    xb = np.arange(4)
    b1 = np.array(c_int)
    b2 = np.array(c_plt)
    b3 = np.array(c_lbc)
    b4 = np.array(c_unk)
    ax_b.bar(xb, b1, width=0.56, color=C_BLUE, alpha=0.86, label='Verified interior peak')
    ax_b.bar(xb, b2, bottom=b1, width=0.56, color=C_PLUM, alpha=0.84, label='Plateau / right-boundary')
    ax_b.bar(xb, b3, bottom=b1 + b2, width=0.56, color=C_BRICK, alpha=0.86, label='Verified left-boundary')
    ax_b.bar(xb, b4, bottom=b1 + b2 + b3, width=0.56, color='#BDC3C7', alpha=0.88, edgecolor='#7F8C8D', hatch='///', lw=0.6,
             label='Unknown $T_{\\mathrm{start}}$')
    for i in range(4):
        tot = int(b1[i] + b2[i] + b3[i] + b4[i])
        ver = int(b1[i] + b2[i] + b3[i])
        ax_b.text(i, tot + 1.8, f"LBC:{b3[i]}/{ver}\n(tot {tot})", ha='center', va='bottom', fontsize=7.0, color='#1C2833')
    ax_b.set_xticks(xb)
    ax_b.set_xticklabels([b[0] for b in bins])
    ax_b.set_ylim(0, 114)
    ax_b.set_xlabel('Reported peak temperature $T_{\\max}$ bin (p-BST)')
    ax_b.set_ylabel('Number of p-BST records')
    ax_b.grid(axis='y', alpha=0.22, lw=0.6)
    ax_b.legend(loc='upper left', fontsize=7.0, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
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
    ax_c.legend(h1 + h2, l1 + l2, loc='upper right', fontsize=6.9, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_c, 'c')

    save_fig(fig, 'Fig7_Data_Credibility_Audits')


# =============================================================================
# FIGURE 9: Process-Mechanism Map, Quality Factor Decomposition & Paired Shifts
# =============================================================================
def make_fig9():
    fig, axes = plt.subplots(1, 3, figsize=(14.8, 5.1))
    plt.subplots_adjust(wspace=0.31)
    ax_a, ax_b, ax_c = axes

    # --- Panel a: Cleaned process taxonomy ---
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
        ax_a.text(xl, yl, f"$B={B_iso:.2f}$", fontsize=6.9, color='#566573', ha='center', va='bottom',
                  bbox=dict(boxstyle='square,pad=0.08', fc='white', ec='none', alpha=0.75))

    proc_styles = {
        'Hot Deformation / Extrusion / Forging': ('Hot deformation / HE', C_TEAL, 'D'),
        'Liquid-Phase Sintering (LPS)': ('Liquid-phase sintering', C_PLUM, 'P'),
        'ZM / Bridgman': ('ZM / Bridgman', C_AMBER, '^'),
        'MA / BM + SPS / HP': ('MA/BM + SPS/HP', C_BLUE, 'o'),
        'MS + SPS / HP': ('MS + SPS/HP', C_BRICK, 's'),
        'Additive / External-Field / Novel': ('Additive / novel', '#2E86C1', '*'),
    }
    for pk, (plbl, col, mk) in proc_styles.items():
        pts = [(fnum(r['kappa_res_SPB_WmK']), fnum(r['mu_W_300K_cm2Vs'])) for r in pbst_core
               if r['process_family'] == pk and fnum(r['kappa_res_SPB_WmK']) and fnum(r['mu_W_300K_cm2Vs']) and fnum(r['kappa_res_SPB_WmK']) > 0.10]
        if pts:
            ax_a.scatter([p[0] for p in pts], [p[1] for p in pts], c=col, marker=mk, s=48 if mk == '*' else 40,
                         edgecolors='white', lw=0.45, alpha=0.88, label=f"{plbl} (n={len(pts)})", zorder=4)

    ax_a.set_xlim(0.08, 1.62)
    ax_a.set_ylim(160, 765)
    ax_a.set_xlabel('SPB residual thermal conductivity $\\kappa_{\\mathrm{res,SPB}}$ (W m$^{-1}$ K$^{-1}$)')
    ax_a.set_ylabel('Weighted mobility $\\mu_W$ at 300 K (cm$^2$ V$^{-1}$ s$^{-1}$)')
    ax_a.grid(alpha=0.18, lw=0.6)
    ax_a.legend(loc='lower right', fontsize=6.7, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_a, 'a')

    # --- Panel b: B_SPB vs zT_300K (NO fake T_max=350 fill! Hollow gray squares for missing T_max) ---
    sub_b_hasT = [(fnum(r['B_SPB_300K']), fnum(r['zT_300K']), fnum(r['T_max_K']))
                  for r in pbst_core if fnum(r['B_SPB_300K']) and fnum(r['zT_300K']) and fnum(r['T_max_K']) is not None]
    sub_b_noT  = [(fnum(r['B_SPB_300K']), fnum(r['zT_300K']))
                  for r in pbst_core if fnum(r['B_SPB_300K']) and fnum(r['zT_300K']) and fnum(r['T_max_K']) is None]
    xb_all = np.array([p[0] for p in sub_b_hasT] + [p[0] for p in sub_b_noT])
    yb_all = np.array([p[1] for p in sub_b_hasT] + [p[1] for p in sub_b_noT])
    rho_b, p_b = stats.spearmanr(xb_all, yb_all)

    in_dom_t = [p for p in sub_b_hasT if p[0] <= 1.50]
    in_dom_nt = [p for p in sub_b_noT if p[0] <= 1.50]
    sc_b = ax_b.scatter([p[0] for p in in_dom_t], [p[1] for p in in_dom_t],
                        c=[p[2] for p in in_dom_t], cmap='coolwarm', vmin=300, vmax=430, s=46,
                        edgecolors='#1C2833', lw=0.45, alpha=0.92, zorder=4)
    if in_dom_nt:
        ax_b.scatter([p[0] for p in in_dom_nt], [p[1] for p in in_dom_nt],
                     facecolors='none', edgecolors='#566573', marker='s', s=46, lw=1.15, alpha=0.90, zorder=5,
                     label=f'$T_{{\\max}}$ unreported / RT-only ($n={len(sub_b_noT)}$)')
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
    ax_b.plot(B_th, zT_opt, color='#1C2833', ls='--', lw=1.5, label='SPB envelope $zT_{\\mathrm{opt}}(B)$', zorder=3)

    n_out = int((xb_all > 1.50).sum())
    ax_b.text(0.32, 0.05,
              f"Transport decomposition ($n={len(xb_all)}$):\n"
              f"$\\rho = +{rho_b:.3f}$, $p = {fmt_p_latex(p_b)}$\n"
              f"(shared $S,\\sigma,\\kappa$; {n_out} pts $B>1.5$ incl.)",
              transform=ax_b.transAxes, fontsize=6.9, fontweight='bold',
              bbox=dict(boxstyle='round,pad=0.28', fc='#F8F9F9', ec='#BDC3C7', lw=0.75))
    ax_b.set_xlim(0.10, 1.48)
    ax_b.set_ylim(0.35, 1.95)
    ax_b.set_xlabel('SPB quality factor $B_{\\mathrm{SPB}}$ at 300 K')
    ax_b.set_ylabel('Room-temperature $zT_{300\\,\\mathrm{K}}$')
    ax_b.grid(alpha=0.22, lw=0.6)
    ax_b.legend(loc='upper left', fontsize=6.9, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_b, 'b')

    # --- Panel c: Paired ΔT_max by mechanism family ---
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
    ax_c.axvspan(10, 185, color='#FDEDEC', alpha=0.65, zorder=0)
    for i, (mk, mlbl) in enumerate(mechs):
        dts = [fnum(r['delta_T_max_K']) for r in pbst_core if r['mechanism_family'] == mk and fnum(r['delta_T_max_K']) is not None]
        if not dts:
            continue
        jit = rng.normal(0, 0.10, len(dts))
        cols = [C_TEAL if v <= -10 else (C_BRICK if v >= 10 else C_GRAY) for v in dts]
        ax_c.scatter(dts, np.full(len(dts), i) + jit, c=cols, s=36, edgecolors='white', lw=0.4, alpha=0.88, zorder=4)
        med = np.median(dts)
        ax_c.plot([med, med], [i - 0.25, i + 0.25], color='#111111', lw=2.2, zorder=5)
        ax_c.text(181, i, f"n={len(dts)}", va='center', ha='right', fontsize=7.1, color='#444444')

    ax_c.text(-108, 4.45, '← Left-shift\n(toward RT)', fontsize=7.3, color='#0E6251', fontweight='bold')
    ax_c.text(16, 4.45, 'Right-shift →\n(toward mid-T)', fontsize=7.3, color='#78281F', fontweight='bold')
    ax_c.set_yticks(range(len(mechs)))
    ax_c.set_yticklabels([m[1] for m in mechs], fontsize=8.0)
    ax_c.set_xlim(-115, 185)
    ax_c.set_ylim(-0.6, 4.95)
    ax_c.set_xlabel('Paired peak shift $\\Delta T_{\\max} = T_{\\max,\\mathrm{mod}} - T_{\\max,\\mathrm{ctrl}}$ (K)')
    ax_c.grid(axis='x', alpha=0.22, lw=0.6)
    panel_label(ax_c, 'c')

    save_fig(fig, 'Fig9_Process_Mechanism_QualityFactor')


# =============================================================================
# FIGURE 10: Exact Harmonic p-n Coupled Cooling Audit & 300 K Sensitivity Scenarios
# =============================================================================
def make_fig10():
    fig, axes = plt.subplots(1, 3, figsize=(15.2, 5.25))
    plt.subplots_adjust(wspace=0.30)
    ax_a, ax_b, ax_c = axes

    # --- Panel a: 12 near-ambient experimental modules under exact harmonic (zT)_pair ---
    ztc_g = np.linspace(0.60, 1.45, 100)
    dt_100 = np.array([pl.solve_cooling_dT_max(300.0, z)[1] for z in ztc_g])
    ax_a.plot(ztc_g, dt_100, color='#1C2833', lw=1.6, ls='--', label='Harmonic ideal ceiling (100%, $T_h=300$ K)')
    ax_a.fill_between(ztc_g, 0.72 * dt_100, 0.86 * dt_100, color='#E8F8F5', alpha=0.85, label='Empirical 72%–86% retention band')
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
        ms = 10.5 if is_kim else 6.0
        ax_a.errorbar(zc_mid, dt_e, xerr=[[zc_mid - zc_lo], [zc_hi - zc_mid]],
                      fmt=mk, color=col, ms=ms, capsize=2.8, lw=1.1, mec='#1C2833', mew=0.45, zorder=5)

    dev_labels = [
        (1.131, 81.0, 'Kim 2015 (127-pair)\n81.0 K (85.7%)', (0.91, 89.2)),
        (0.892, 70.0, 'Comm. ZM (70 K)', (0.63, 79.5)),
        (1.115, 70.1, 'Liu 2025\n(Cu n-BTS)', (1.17, 67.5)),
        (1.067, 65.0, 'Li 2024 (127-pair)', (1.09, 55.5)),
        (1.022, 69.6, 'Zhuang 2024 /\nLi 2026', (0.98, 51.0)),
        (0.955, 70.4, 'Zhao 2025 (70.4 K)', (0.67, 73.5)),
        (0.881, 59.0, 'Yang 2022', (0.65, 51.5)),
    ]
    for x0, y0, txt, (xt, yt) in dev_labels:
        ax_a.annotate(txt, xy=(x0, y0), xytext=(xt, yt), fontsize=6.7, color='#1C2833',
                      bbox=dict(boxstyle='square,pad=0.07', fc='white', ec='none', alpha=0.78),
                      arrowprops=dict(arrowstyle='->', color='#7F8C8D', lw=0.65))

    ax_a.set_xlim(0.62, 1.35)
    ax_a.set_ylim(48, 108)
    ax_a.set_xlabel('Harmonic couple $(zT)_{\\mathrm{pair}}$ ($T_h \\approx 300$ K)')
    ax_a.set_ylabel('Single-stage cooling $\\Delta T_{\\max}$ (K)')
    ax_a.grid(alpha=0.22, lw=0.6)
    ax_a.legend(loc='upper left', fontsize=6.9, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_a, 'a')

    # --- Panel b: Balanced static 300 K sensitivity scenarios (low-RT right-shift, high-RT right-shift, RT-anchored!) ---
    by_s = defaultdict(dict)
    for r in counterfactual:
        by_s[r['sample']][r['n_leg_scenario']] = r

    order_s = [
        ('Qin 2022 Nanotwin (δ=-0.03)', 'Qin 2022 (473 K)', C_BRICK),
        ('Bano 2021 Ni-doped BST (313 K)', 'Bano 2021 (433 K†)', C_BRICK),
        ('Xing 2021 0.2%LFS/BST', 'Xing 2021 (380 K)', C_AMBER),
        ('Jin 2024 CsPbI3/BST (398 K)', 'Jin 2024 (398 K)', C_PLUM),
        ('Shin 2018 BST-8%FeTe2 (396 K)', 'Shin 2018 (396 K)', C_PLUM),
        ('Zhou 2025 SGF-RM BST-1 (375 K)', 'Zhou 2025 (375 K)', C_PLUM),
        ('Qiu 2019 SLM Annealed ||BD', 'Qiu 2019 (316 K)', C_TEAL),
        ('Nozariasbmarz 2020 Type(I)-p (LBC)', 'Nozari. 2020 (303 K)', C_TEAL),
        ('Shen 2010 Hot-forged (cross-axis*)', 'Shen 2010* (300 K)', C_TEAL),
        ('Kim 2015 Te-MS (axis unverified*)', 'Kim 2015* (320 K)', C_TEAL),
    ]
    y_pos = np.arange(len(order_s))
    v_08 = [fnum(by_s[k]['commercial_n0.80']['dT_practical_est_80pct_K']) for k, _, _ in order_s]
    v_12 = [fnum(by_s[k]['advanced_n1.20']['dT_practical_est_80pct_K']) for k, _, _ in order_s]
    cols_b = [c for _, _, c in order_s]

    ax_b.barh(y_pos - 0.18, v_08, height=0.34, color=cols_b, alpha=0.88, label='Commercial n-BTS ($zT_n=0.80$)')
    ax_b.barh(y_pos + 0.18, v_12, height=0.34, color=cols_b, alpha=0.32, edgecolor=cols_b, hatch='///', lw=0.8,
              label='Advanced n-BTS ($zT_n=1.20$)')
    for i in range(len(order_s)):
        ax_b.text(v_08[i] + 0.5, y_pos[i] - 0.18, f"{v_08[i]:.1f}", va='center', fontsize=6.6, color='#1C2833')
        ax_b.text(v_12[i] + 0.5, y_pos[i] + 0.18, f"{v_12[i]:.1f}", va='center', fontsize=6.6, color='#566573')

    ax_b.axhline(2.5, color='#7F8C8D', ls='--', lw=0.85)
    ax_b.axhline(5.5, color='#7F8C8D', ls='--', lw=0.85)
    ax_b.text(92.8, 1.0, 'Right-shift\nlow $zT_{\\mathrm{RT}}$', fontsize=6.5, color=C_BRICK, fontweight='bold', ha='right', va='center')
    ax_b.text(92.8, 4.0, 'Right-shift\nhigh $zT_{\\mathrm{RT}}$', fontsize=6.5, color=C_PLUM, fontweight='bold', ha='right', va='center')
    ax_b.text(92.8, 7.6, 'RT-anchored\n($\\leq 320$ K)', fontsize=6.5, color='#0E6251', fontweight='bold', ha='right', va='center')

    ax_b.set_yticks(y_pos)
    ax_b.set_yticklabels([lbl for _, lbl, _ in order_s], fontsize=7.1)
    ax_b.set_xlim(48, 93.5)
    ax_b.set_xlabel('300 K sensitivity $\\Delta T_{\\max}$ (harmonic, 80% ret., K)')
    ax_b.grid(axis='x', alpha=0.22, lw=0.6)
    ax_b.legend(loc='lower right', fontsize=6.6, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')
    panel_label(ax_b, 'b')

    # --- Panel c: Exact harmonic 2D co-design contours (no arbitrary 2030/2035 deadline) ---
    zp_g = np.linspace(0.60, 2.00, 90)
    zn_g = np.linspace(0.60, 1.65, 90)
    ZP, ZN = np.meshgrid(zp_g, zn_g)
    DT_prac = np.zeros_like(ZP)
    for i in range(ZP.shape[0]):
        for j in range(ZP.shape[1]):
            zc = pl.couple_zT_from_legs(ZP[i, j], ZN[i, j])
            DT_prac[i, j] = 0.80 * pl.solve_cooling_dT_max(300.0, zc)[1]

    levels = np.arange(55, 100, 5)
    ax_c.contourf(ZP, ZN, DT_prac, levels=levels, cmap='YlGnBu', alpha=0.82)
    cs = ax_c.contour(ZP, ZN, DT_prac, levels=levels, colors='#1C2833', linewidths=0.65, alpha=0.75)
    manual_clabels = [
        (0.68, 0.72),   # 60 K
        (0.80, 0.90),   # 65 K
        (0.95, 1.06),   # 70 K
        (1.30, 1.00),   # 75 K
        (1.50, 1.15),   # 80 K
        (1.82, 1.32),   # 85 K
    ]
    ax_c.clabel(cs, fmt='%d K', fontsize=7.1, inline=True, manual=manual_clabels)

    rect_comm = mpl.patches.Rectangle((0.95, 0.70), 0.15, 0.20, lw=1.35, ec='#1C2833', fc='none', ls='--')
    ax_c.add_patch(rect_comm)
    ax_c.text(1.025, 0.93, 'Commercial\n(65–70 K)', ha='center', va='bottom', fontsize=6.7, color='#111111', fontweight='bold',
              bbox=dict(boxstyle='round,pad=0.16', fc='white', ec='#7F8C8D', alpha=0.85, lw=0.6))

    rect_tgt = mpl.patches.Rectangle((1.40, 1.15), 0.45, 0.30, lw=1.75, ec='#E74C3C', fc='none', ls='-')
    ax_c.add_patch(rect_tgt)
    ax_c.text(1.50, 1.49, 'Matched co-design zone ($\\Delta T_{\\max}\\gtrsim 80\\text{–}85$ K)', ha='center', va='bottom', fontsize=6.5,
              color=C_BRICK, fontweight='bold', zorder=6,
              bbox=dict(boxstyle='round,pad=0.15', fc='white', ec=C_BRICK, alpha=0.95, lw=0.7))

    ax_c.scatter([1.72], [0.80], marker='*', s=110, c='#E74C3C', edgecolors='white', lw=0.65, zorder=5)
    ax_c.text(1.72, 0.73, 'Kim 2015*', ha='center', va='top', fontsize=6.8, color='#111111', fontweight='bold',
              bbox=dict(boxstyle='square,pad=0.07', fc='white', ec='none', alpha=0.72))
    ax_c.scatter([1.00], [1.25], marker='D', s=44, c=C_AMBER, edgecolors='#111111', lw=0.55, zorder=5)
    ax_c.text(1.00, 1.30, 'Liu 2025', ha='center', va='bottom', fontsize=6.8, color='#111111', fontweight='bold',
              bbox=dict(boxstyle='square,pad=0.07', fc='white', ec='none', alpha=0.72))
    ax_c.scatter([1.00], [1.14], marker='s', s=40, c=C_TEAL, edgecolors='#111111', lw=0.55, zorder=5)
    ax_c.text(0.84, 1.14, 'Li 2024', ha='right', va='center', fontsize=6.8, color='#111111', fontweight='bold',
              bbox=dict(boxstyle='square,pad=0.07', fc='white', ec='none', alpha=0.72))

    ax_c.set_xlim(0.60, 2.00)
    ax_c.set_ylim(0.60, 1.63)
    ax_c.set_xlabel('p-type BST near-RT $zT_{p,\\mathrm{RT}}$')
    ax_c.set_ylabel('n-type BTS near-RT $zT_{n,\\mathrm{RT}}$')
    panel_label(ax_c, 'c')

    save_fig(fig, 'Fig10_Device_Cooling_Codesign')


if __name__ == '__main__':
    make_fig2()
    make_fig4()
    make_fig5()
    make_fig6()
    make_fig7()
    make_fig9()
    make_fig10()
    print("ALL 7 QUANTITATIVE FIGURES REGENERATED CLEANLY.")
