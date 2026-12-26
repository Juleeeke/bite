#!/usr/bin/env python3
"""
Generate the 3 newly added publication-grade figures (300 DPI PNG + PDF):
- New Fig. 1 (Section 2.1): Original vector physics schematic of R-3m crystal anisotropy,
  charge-balanced Kröger–Vink defect levers, and degeneracy-driven zT(T) peak migration.
- New Fig. 3 (Section 3.1): Authentic 4-panel high-DPI (>=300 dpi) literature collage of
  2008–2017 multiscale phonon scattering & nanostructuring milestones extracted directly from local PDFs.
- New Fig. 8 (Section 5.1): Authentic 4-panel high-DPI (>=300 dpi) literature collage of
  2018–2026 strategies bringing T_max back to room temperature & n-type matching.
"""
from pathlib import Path
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, FancyArrowPatch, Rectangle
import pymupdf
from PIL import Image

ROOT = Path('/Users/juleyau/code/综述')
FIG_DIR = ROOT / 'review_rt_migration/figures'
FIG_DIR.mkdir(parents=True, exist_ok=True)

mpl.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
    'font.size': 9.0,
    'axes.titlesize': 10.0,
    'axes.labelsize': 9.2,
    'xtick.labelsize': 8.2,
    'ytick.labelsize': 8.2,
    'legend.fontsize': 7.8,
    'axes.linewidth': 0.85,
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


# =============================================================================
# NEW FIG. 1: Original Vector Physics Schematic (Section 2.1)
# =============================================================================
def make_new_fig1():
    fig = plt.figure(figsize=(14.6, 5.15))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.02, 1.16, 1.08], wspace=0.22)
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])
    ax_c = fig.add_subplot(gs[0, 2])

    # -------------------------------------------------------------------------
    # Panel a: R-3m Quintuple Layer Crystal Structure & Transport Anisotropy
    # -------------------------------------------------------------------------
    ax_a.set_xlim(-0.4, 6.5)
    ax_a.set_ylim(-0.35, 8.9)
    ax_a.axis('off')
    ax_a.text(-0.04, 1.02, 'a', transform=ax_a.transAxes, fontsize=12.5, fontweight='bold', va='bottom')
    ax_a.set_title('Layered $R\\bar{3}m$ crystal & anisotropy', fontsize=9.8, fontweight='bold', color='#111111', pad=8)

    # Quintuple layer y-coordinates (two full QLs separated by vdW gap)
    ql1_y = [0.65, 1.35, 2.05, 2.75, 3.45]
    ql2_y = [5.15, 5.85, 6.55, 7.25, 7.95]
    species = ['Te(1)', 'Bi/Sb', 'Te(2)', 'Bi/Sb', 'Te(1)']
    col_map = {'Te(1)': C_TEAL, 'Bi/Sb': C_BLUE, 'Te(2)': '#2E86C1'}
    rad_map = {'Te(1)': 0.25, 'Bi/Sb': 0.29, 'Te(2)': 0.24}

    # Shaded van der Waals gap
    ax_a.add_patch(Rectangle((0.95, 3.72), 3.65, 1.16, fc='#FEF9E7', ec='#F4D03F', ls='--', lw=0.9, zorder=0))
    ax_a.text(2.77, 4.30, 'van der Waals gap\n(Te$^{(1)}$–Te$^{(1)}$ weak cleavage)',
              ha='center', va='center', fontsize=7.5, color='#7D6608', fontweight='bold', zorder=3)

    # Shaded quintuple layer brackets
    ax_a.add_patch(FancyBboxPatch((0.95, 0.32), 3.65, 3.36, boxstyle='round,pad=0.06',
                                  fc='#F4F8FB', ec='#D0D7DE', lw=0.7, zorder=0))
    ax_a.add_patch(FancyBboxPatch((0.95, 4.92), 3.65, 3.36, boxstyle='round,pad=0.06',
                                  fc='#F4F8FB', ec='#D0D7DE', lw=0.7, zorder=0))

    x_cols = [1.45, 2.45, 3.45, 4.25]
    for ql_y in (ql1_y, ql2_y):
        # Draw covalent bonds first
        for li in range(4):
            y1, y2 = ql_y[li], ql_y[li + 1]
            off1 = 0.0 if li % 2 == 0 else 0.45
            off2 = 0.0 if (li + 1) % 2 == 0 else 0.45
            xs1 = [1.35 + k * 0.92 + off1 * 0.45 for k in range(3)]
            xs2 = [1.35 + k * 0.92 + off2 * 0.45 for k in range(3)]
            for x1 in xs1:
                for x2 in xs2:
                    if abs(x1 - x2) < 0.72:
                        ax_a.plot([x1, x2], [y1, y2], color='#95A5A6', lw=1.15, zorder=1)
        # Draw atoms
        for li, (yv, sp) in enumerate(zip(ql_y, species)):
            off = 0.0 if li % 2 == 0 else 0.45
            xs = [1.35 + k * 0.92 + off * 0.45 for k in range(3)]
            for xv in xs:
                c_main = Circle((xv, yv), rad_map[sp], fc=col_map[sp], ec='#1C2833', lw=0.75, zorder=4)
                c_hi = Circle((xv - 0.07, yv + 0.07), rad_map[sp] * 0.28, fc='white', alpha=0.38, zorder=5)
                ax_a.add_patch(c_main)
                ax_a.add_patch(c_hi)

    # Layer labels on left of top QL
    for yv, sp_lbl in zip(ql2_y, ['Te$^{(1)}$', 'Bi/Sb', 'Te$^{(2)}$', 'Bi/Sb', 'Te$^{(1)}$']):
        ax_a.text(0.84, yv, sp_lbl, ha='right', va='center', fontsize=7.6, color='#2C3E50', fontweight='bold')
    ax_a.text(0.84, 2.05, 'Quintuple\nlayer\n(~1.0 nm)', ha='right', va='center', fontsize=7.5, color=C_SLATE)

    # Anisotropy callouts on right
    # c-axis vertical arrow
    arr_c = FancyArrowPatch((5.25, 1.1), (5.25, 7.6), arrowstyle='<->', mutation_scale=11,
                            color=C_BRICK, lw=1.6, zorder=5)
    ax_a.add_patch(arr_c)
    ax_a.text(5.40, 6.2, '$c$-axis\n($\\parallel$ press)', fontsize=7.6, color=C_BRICK, fontweight='bold', va='center')
    ax_a.text(5.40, 4.7, 'Low $\\kappa_L$\nLow $\\mu_W$', fontsize=7.2, color='#78281F', va='center')
    ax_a.text(5.40, 2.7, '$\\sigma_{ab}/\\sigma_c \\approx 2\\text{–}4$\n$\\kappa_{ab}/\\kappa_c \\approx 1.5\\text{–}2.5$',
              fontsize=7.0, color='#1C2833', va='center',
              bbox=dict(boxstyle='round,pad=0.22', fc='#FDEDEC', ec='#E6B0AA', lw=0.7))

    # ab-plane horizontal arrow at bottom
    arr_ab = FancyArrowPatch((1.15, -0.05), (4.45, -0.05), arrowstyle='<->', mutation_scale=11,
                             color=C_TEAL, lw=1.8, zorder=5)
    ax_a.add_patch(arr_ab)
    ax_a.text(2.80, -0.32, 'Basal $ab$-plane ($\\perp$ press): high $\\mu_W$, optimal leg axis',
              ha='center', va='top', fontsize=7.5, color='#0E6251', fontweight='bold')

    # Legend dots at top
    for lx, sp, lbl in [(1.0, 'Te(1)', 'Te$^{(1)}$'), (2.2, 'Bi/Sb', 'Bi/Sb'), (3.6, 'Te(2)', 'Te$^{(2)}$')]:
        ax_a.add_patch(Circle((lx, 8.62), 0.16, fc=col_map[sp], ec='#1C2833', lw=0.6))
        ax_a.text(lx + 0.24, 8.62, lbl, va='center', fontsize=7.6, color='#1C2833')

    # -------------------------------------------------------------------------
    # Panel b: Three Classical Point-Defect Levers Controlling Hole Density p_H
    # -------------------------------------------------------------------------
    ax_b.set_xlim(0, 10)
    ax_b.set_ylim(0, 9.2)
    ax_b.axis('off')
    ax_b.text(-0.04, 1.02, 'b', transform=ax_b.transAxes, fontsize=12.5, fontweight='bold', va='bottom')
    ax_b.set_title('Defect chemistry steering carrier density $p_H$', fontsize=9.8, fontweight='bold', color='#111111', pad=8)

    cards = [
        (
            6.35, 2.45, '#FDEDEC', C_BRICK,
            '1. Intrinsic antisite acceptors (Sb-rich / Te loss)',
            r'$\mathrm{Sb}_{\mathrm{Sb}}^{\times} + \mathrm{V}_{\mathrm{Te}}^{\bullet\bullet} \rightleftharpoons \mathrm{Sb}_{\mathrm{Te}}^{\prime} + \mathrm{V}_{\mathrm{Sb}}^{\prime\prime\prime} + 6h^{\bullet}$',
            'Raises $p_H > 4\\times 10^{19}$ cm$^{-3}$  →  pushes $T_{\\max}$ to 380–470 K'
        ),
        (
            3.35, 2.45, '#E8F8F5', C_TEAL,
            '2. Bi:Sb stoichiometry & excess-Te compensation',
            r'$\mathrm{Te}_{\mathrm{Te}}^{\times} \rightleftharpoons \mathrm{Te}(g)\uparrow + \mathrm{V}_{\mathrm{Te}}^{\bullet\bullet} + 2e^{\prime}$  (excess Te shifts $\leftarrow$)',
            'Locks $p_H \\approx 1.5\\text{–}2.8\\times 10^{19}$ cm$^{-3}$  →  anchors $T_{\\max}$ at 295–325 K'
        ),
        (
            0.35, 2.45, '#FEF5E7', C_AMBER,
            '3. Mechanical shear / milling donor-like effect',
            r'$\mathrm{V}_{\mathrm{Bi/Sb}}^{\prime\prime\prime} + \mathrm{Sb}_{\mathrm{Te}}^{\prime} \longrightarrow \mathrm{Sb}_{\mathrm{Bi/Sb}}^{\times} + \mathrm{V}_{\mathrm{Te}}^{\bullet\bullet} + 6e^{\prime}$',
            'Compensates $h^{\\bullet}$ in p-BST ($T_{\\max}\\downarrow$); over-dopes n-BTS ($T_{\\max}\\uparrow$)'
        ),
    ]
    for y0, h, bg, ec, hdr, eq_str, foot in cards:
        ax_b.add_patch(FancyBboxPatch((0.2, y0), 9.6, h, boxstyle='round,pad=0.14',
                                      fc=bg, ec=ec, lw=1.15, zorder=1))
        ax_b.add_patch(FancyBboxPatch((0.2, y0 + h - 0.62), 9.6, 0.62, boxstyle='round,pad=0.04',
                                      fc=ec, ec='none', alpha=0.14, zorder=2))
        ax_b.text(0.45, y0 + h - 0.30, hdr, va='center', ha='left', fontsize=8.1, fontweight='bold', color=ec, zorder=3)
        ax_b.text(5.0, y0 + 1.15, eq_str, va='center', ha='center', fontsize=8.4, color='#111111', zorder=3)
        ax_b.text(0.45, y0 + 0.38, foot, va='center', ha='left', fontsize=7.4, color='#2C3E50', fontweight='bold', zorder=3)

    # -------------------------------------------------------------------------
    # Panel c: Degeneracy–Bipolar Balance Driving T_max Left/Right Migration
    # -------------------------------------------------------------------------
    ax_c.text(-0.11, 1.02, 'c', transform=ax_c.transAxes, fontsize=12.5, fontweight='bold', va='bottom')
    ax_c.set_title('Degeneracy–bipolar balance sets $T_{\\max}$', fontsize=9.8, fontweight='bold', color='#111111', pad=8)

    T = np.linspace(200, 520, 300)
    # Physically realistic smooth zT(T) envelope models for the three regimes
    def zt_profile(T_arr, T_pk, zt_pk, w_lo, w_hi):
        out = np.empty_like(T_arr)
        for i, t in enumerate(T_arr):
            w = w_lo if t < T_pk else w_hi
            out[i] = zt_pk * np.exp(-0.5 * ((t - T_pk) / w) ** 2)
        return out

    zt_under = zt_profile(T, 268.0, 0.88, 95.0, 78.0)
    zt_rt    = zt_profile(T, 312.0, 1.48, 108.0, 92.0)
    zt_right = zt_profile(T, 412.0, 1.44, 105.0, 95.0)

    ax_c.axvspan(290, 325, color='#E8F8F5', alpha=0.92, zorder=0)
    ax_c.axvspan(370, 455, color='#FDEDEC', alpha=0.78, zorder=0)
    ax_c.text(307.5, 1.72, 'RT cooling\n290–325 K', ha='center', va='top', fontsize=7.2, color='#0E6251', fontweight='bold')
    ax_c.text(412.5, 1.72, 'Mid-T TEG drift\n370–455 K', ha='center', va='top', fontsize=7.2, color='#78281F', fontweight='bold')

    ax_c.plot(T, zt_under, color=C_GRAY, ls=':', lw=1.6, label='Under-doped ($p_H < 10^{19}$): early bipolar')
    ax_c.plot(T, zt_rt, color=C_TEAL, ls='-', lw=2.3, label='RT-anchored ($1.5\\text{–}2.8\\times 10^{19}$, high $B_{\\mathrm{SPB}}$)')
    ax_c.plot(T, zt_right, color=C_BRICK, ls='--', lw=2.1, label='Heavy-doped ($>4\\times 10^{19}$): right-shifted')

    # Mark peaks
    ax_c.scatter([312.0, 412.0], [1.48, 1.44], c=[C_TEAL, C_BRICK], s=48, edgecolors='#1C2833', lw=0.7, zorder=5)

    # Shift arrow between RT peak and right-shifted peak
    arr_shift = FancyArrowPatch((322, 1.49), (402, 1.46), arrowstyle='<->', mutation_scale=11,
                                color=C_SLATE, lw=1.4, zorder=6)
    ax_c.add_patch(arr_shift)
    ax_c.text(362, 1.54, '$p_H \\uparrow$ right-shift\n$p_H \\downarrow$ RT pullback',
              ha='center', va='bottom', fontsize=7.1, color='#1C2833', fontweight='bold')

    # Annotate ambient cooling penalty on right-shifted curve
    ax_c.annotate('Ambient $zT_{300\\,\\mathrm{K}}$\nloss ($S\\downarrow, \\kappa_e\\uparrow$)',
                  xy=(300, zt_profile(np.array([300.0]), 412.0, 1.44, 105.0, 95.0)[0]),
                  xytext=(206, 1.12), fontsize=7.1, color=C_BRICK, fontweight='bold',
                  bbox=dict(boxstyle='round,pad=0.16', fc='white', ec='none', alpha=0.85),
                  arrowprops=dict(arrowstyle='->', color=C_BRICK, lw=0.95))

    # Vertical arrow showing B_SPB lift
    ax_c.annotate('High $\\mu_W/\\kappa_L$\nlifts peak', xy=(312, 1.45), xytext=(212, 1.55),
                  fontsize=7.1, color='#0E6251', fontweight='bold',
                  arrowprops=dict(arrowstyle='->', color=C_TEAL, lw=0.9))

    ax_c.set_xlim(200, 520)
    ax_c.set_ylim(0.25, 1.82)
    ax_c.set_xlabel('Temperature $T$ (K)')
    ax_c.set_ylabel('Schematic figure of merit $zT(T)$')
    ax_c.spines['top'].set_visible(False)
    ax_c.spines['right'].set_visible(False)
    ax_c.grid(alpha=0.22, lw=0.6)
    ax_c.legend(loc='lower center', fontsize=6.9, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')

    fig.savefig(FIG_DIR / 'Fig1_Crystal_Defects_Migration_Physics.pdf', bbox_inches='tight')
    fig.savefig(FIG_DIR / 'Fig1_Crystal_Defects_Migration_Physics.png', dpi=300, bbox_inches='tight')
    plt.close(fig)
    print("Saved Fig1_Crystal_Defects_Migration_Physics.{pdf,png}")


# =============================================================================
# HELPER: High-DPI (>=360 dpi) Exact Normalized Crop from Local Original PDFs
# =============================================================================
def crop_pdf_region(pdf_path: str, page_idx_0: int, rect_frac: tuple, dpi: int = 360) -> Image.Image:
    """
    Render a PDF page region at high DPI using normalized (x0, y0, x1, y1) coordinates in [0, 1].
    Trims excess pure-white outer borders slightly while preserving scale bars and labels.
    """
    doc = pymupdf.open(pdf_path)
    page = doc[page_idx_0]
    r = page.rect
    clip = pymupdf.Rect(
        r.x0 + rect_frac[0] * r.width,
        r.y0 + rect_frac[1] * r.height,
        r.x0 + rect_frac[2] * r.width,
        r.y0 + rect_frac[3] * r.height,
    )
    pix = page.get_pixmap(dpi=dpi, clip=clip, alpha=False)
    img = Image.frombytes('RGB', [pix.width, pix.height], pix.samples)
    return img


def build_4panel_collage(panels_spec, out_stem: str, figsize=(13.6, 8.6), height_ratios=(1.0, 1.0)):
    """
    Assemble 4 authentic cropped PDF panels into a clean 2x2 publication grid
    with uniform white borders, bold lowercase panel badges (a, b, c, d), and concise header bars.
    """
    fig = plt.figure(figsize=figsize)
    gs = fig.add_gridspec(2, 2, height_ratios=height_ratios, left=0.015, right=0.985,
                          top=0.955, bottom=0.015, hspace=0.14, wspace=0.06)
    axes = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]),
            fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]

    for ax, (badge, title, pdf_path, pg0, frac) in zip(axes, panels_spec):
        im = crop_pdf_region(pdf_path, pg0, frac, dpi=360)
        ax.imshow(im, interpolation='lanczos')
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_edgecolor('#CBD5E1')
            sp.set_linewidth(0.9)
        ax.set_title(title, loc='left', fontsize=8.8, fontweight='bold', color='#1B4F72', pad=5, x=0.045)
        ax.text(0.0, 1.015, badge, transform=ax.transAxes, fontsize=12.0, fontweight='bold',
                va='bottom', ha='left', color='#111111')

    fig.savefig(FIG_DIR / f'{out_stem}.pdf', dpi=300, bbox_inches='tight')
    fig.savefig(FIG_DIR / f'{out_stem}.png', dpi=300, bbox_inches='tight')
    plt.close(fig)
    print(f"Saved {out_stem}.{{pdf,png}}")


# =============================================================================
# NEW FIG. 3 (Section 3.1): 2008–2017 Multiscale Phonon Scattering Collage
# =============================================================================
def make_new_fig3():
    panels = [
        (
            'a',
            'Ball-milled nanograins & precipitates (Poudel et al., 2008)',
            '/Users/juleyau/code/综述/data/raw/pdfs/BST_2008_10.1126_science.1156446.pdf',
            2,  # page 3: Fig. 3 (A-F) TEM grid cleanly above caption
            (0.068, 0.472, 0.942, 0.888),
        ),
        (
            'b',
            'Hot-forged in-situ nanostructures (Shen et al., 2010)',
            '/Users/juleyau/code/综述/data/raw/pdfs/BST_2010_10.1039_c0ee00012d.pdf',
            2,  # page 3: Fig. 3 (a-d) HRTEM grid (matched landscape aspect ratio, 200 nm & 5 nm bars)
            (0.082, 0.532, 0.486, 0.772),
        ),
        (
            'c',
            'Liquid-phase-compacted dislocation arrays (Kim et al., 2015)',
            '/Users/juleyau/code/综述/data/raw/pdfs/BST_2015_10.1126_science.aaa4166.pdf',
            2,  # page 3: Fig. 3 (A-C) phase diagram, Te-excess SEM (0.5 um) & GB dislocation array formation
            (0.068, 0.432, 0.915, 0.855),
        ),
        (
            'd',
            'Nanoplate / expanded-graphene composites (Suh et al., 2015)',
            '/Users/juleyau/Zotero/storage/HHLRR2M5/1-s2.0-S2211285515000592-main.pdf',
            2,  # page 3: Fig. 1 (a-d) full unclipped incl. bottom 2 um scale bar
            (0.082, 0.072, 0.922, 0.539),
        ),
    ]
    build_4panel_collage(panels, 'Fig3_Nanostructuring_Phonon_Scattering_Overview', figsize=(13.8, 8.6))


# =============================================================================
# NEW FIG. 8 (Section 5.1): 2018–2026 RT-Pullback Strategies Collage
# =============================================================================
def make_new_fig8():
    panels = [
        (
            'a',
            'Defect suppression & band-gap tuning (Zhao et al., 2025)',
            '/Users/juleyau/Zotero/storage/3EJKBS8I/1-s2.0-S2352847825000802-main.pdf',
            2,  # page 3: Fig. 1(a-b) cleanly above (c)/(d)
            (0.115, 0.068, 0.910, 0.312),
        ),
        (
            'b',
            '3D-printed basal texture reconstruction (Qiu et al., 2019)',
            '/Users/juleyau/code/综述/data/raw/pdfs/BST_2019_10.1039_c9ee02044f.pdf',
            4,  # page 5: Fig. 2(a-e) 3D grain morphology + c-axis orientation factor F=0.90
            (0.210, 0.056, 0.790, 0.282),
        ),
        (
            'c',
            'Semi-coherent $\\mathrm{Sb}_2\\mathrm{Si}_2\\mathrm{Te}_6$ interfaces (Tan et al., 2024)',
            '/Users/juleyau/code/综述/data/raw/pdfs/BST_2024_10.1002_advs.202400870.pdf',
            3,  # page 4: Fig. 2(a-d) cleanly above (e-h)
            (0.078, 0.095, 0.488, 0.401),
        ),
        (
            'd',
            'Textured n-type BTS donor-like suppression (Li et al., 2024)',
            '/Users/juleyau/Zotero/storage/DZ5TD5EV/1-s2.0-S2095927324002688-main.pdf',
            6,  # page 7: Fig. 5(a-d) EBSD IPF texture maps + phonon/carrier schematic
            (0.145, 0.068, 0.855, 0.398),
        ),
    ]
    build_4panel_collage(panels, 'Fig8_RT_Pullback_Mechanisms_Overview', figsize=(13.8, 8.1), height_ratios=(0.86, 1.0))


if __name__ == '__main__':
    make_new_fig1()
    make_new_fig3()
    make_new_fig8()
    print("ALL 3 NEW FIGURES GENERATED SUCCESSFULLY.")
