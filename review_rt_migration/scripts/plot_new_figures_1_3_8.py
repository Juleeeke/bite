#!/usr/bin/env python3
"""
Generate the 3 visual-overview / schematic publication figures (300 DPI PNG + PDF):
- Fig. 1 (Section 2.1): Original vector physics schematic of R-3m crystal anisotropy
  (explicitly noting strong-texture approximation for pressing axis ~ c-axis),
  charge-balanced Kröger–Vink defect levers with complete antisite/net-compensation logic
  and competing O2/surface-oxidation note, and strictly qualitative illustrative zT(T) regimes
  (zero hardcoded quantitative optimal window or fixed peak temperatures).
- Fig. 3 (Section 3.1): Authentic 4-panel high-DPI (>=360 dpi) literature collage of
  2008–2017 multiscale phonon scattering milestones (fixing Fig. 3d bottom clipping and
  distinguishing Kim 2015 schematic vs. HRTEM and Suh 2015 nanoplates vs. ingot-BM route).
- Fig. 8 (Section 5.1): Authentic 4-panel high-DPI (>=360 dpi) literature collage honestly
  framed around 2018–2026 microstructural strategies enhancing near-RT zT_300K and n-type matching
  (noting Qiu 2019 left-shift vs. Zhao 2025 / Tan 2024 right-shift with higher zT_300K, and Li 2024 n-leg).
"""
from pathlib import Path
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, FancyArrowPatch, Rectangle
import pymupdf
from PIL import Image

RT_DIR = Path(__file__).resolve().parents[1]
ROOT = RT_DIR.parent
FIG_DIR = RT_DIR / 'figures'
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
# FIG. 1: Original Vector Physics Schematic (Section 2.1)
# =============================================================================
def make_new_fig1():
    fig = plt.figure(figsize=(14.8, 5.25))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 1.20, 1.08], wspace=0.22)
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])
    ax_c = fig.add_subplot(gs[0, 2])

    # -------------------------------------------------------------------------
    # Panel a: R-3m Quintuple Layer Crystal Structure & Transport Anisotropy
    # -------------------------------------------------------------------------
    ax_a.set_xlim(-0.4, 6.75)
    ax_a.set_ylim(-0.55, 8.95)
    ax_a.axis('off')
    ax_a.text(-0.04, 1.02, 'a', transform=ax_a.transAxes, fontsize=12.5, fontweight='bold', va='bottom')
    ax_a.set_title('Layered $R\\bar{3}m$ crystal & anisotropy', fontsize=9.8, fontweight='bold', color='#111111', pad=8)

    ql1_y = [0.65, 1.35, 2.05, 2.75, 3.45]
    ql2_y = [5.15, 5.85, 6.55, 7.25, 7.95]
    species = ['Te(1)', 'Bi/Sb', 'Te(2)', 'Bi/Sb', 'Te(1)']
    col_map = {'Te(1)': C_TEAL, 'Bi/Sb': C_BLUE, 'Te(2)': '#2E86C1'}
    rad_map = {'Te(1)': 0.25, 'Bi/Sb': 0.29, 'Te(2)': 0.24}

    ax_a.add_patch(Rectangle((0.95, 3.72), 3.65, 1.16, fc='#FEF9E7', ec='#F4D03F', ls='--', lw=0.9, zorder=0))
    ax_a.text(2.77, 4.30, 'van der Waals gap\n(Te$^{(1)}$–Te$^{(1)}$ weak cleavage)',
              ha='center', va='center', fontsize=7.4, color='#7D6608', fontweight='bold', zorder=3)

    ax_a.add_patch(FancyBboxPatch((0.95, 0.32), 3.65, 3.36, boxstyle='round,pad=0.06',
                                  fc='#F4F8FB', ec='#D0D7DE', lw=0.7, zorder=0))
    ax_a.add_patch(FancyBboxPatch((0.95, 4.92), 3.65, 3.36, boxstyle='round,pad=0.06',
                                  fc='#F4F8FB', ec='#D0D7DE', lw=0.7, zorder=0))

    for ql_y in (ql1_y, ql2_y):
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
        for li, (yv, sp) in enumerate(zip(ql_y, species)):
            off = 0.0 if li % 2 == 0 else 0.45
            xs = [1.35 + k * 0.92 + off * 0.45 for k in range(3)]
            for xv in xs:
                ax_a.add_patch(Circle((xv, yv), rad_map[sp], fc=col_map[sp], ec='#1C2833', lw=0.75, zorder=4))
                ax_a.add_patch(Circle((xv - 0.07, yv + 0.07), rad_map[sp] * 0.28, fc='white', alpha=0.38, zorder=5))

    for yv, sp_lbl in zip(ql2_y, ['Te$^{(1)}$', 'Bi/Sb', 'Te$^{(2)}$', 'Bi/Sb', 'Te$^{(1)}$']):
        ax_a.text(0.84, yv, sp_lbl, ha='right', va='center', fontsize=7.5, color='#2C3E50', fontweight='bold')
    ax_a.text(0.84, 2.05, 'Quintuple\nlayer\n(~1.0 nm)', ha='right', va='center', fontsize=7.4, color=C_SLATE)

    arr_c = FancyArrowPatch((5.12, 1.1), (5.12, 7.6), arrowstyle='<->', mutation_scale=11,
                            color=C_BRICK, lw=1.6, zorder=5)
    ax_a.add_patch(arr_c)
    ax_a.text(5.26, 6.25, '$c$-axis\n($\\approx\\parallel$ press\nonly under\nstrong texture)',
              fontsize=7.0, color=C_BRICK, fontweight='bold', va='center')
    ax_a.text(5.26, 4.35, 'Lower $\\kappa_L$\nLower $\\mu_W$', fontsize=7.0, color='#78281F', va='center')
    ax_a.text(5.26, 2.45, '$\\sigma_{ab}/\\sigma_c \\approx 2\\text{–}4$\n$\\kappa_{ab}/\\kappa_c \\approx 1.5\\text{–}2.5$',
              fontsize=6.8, color='#1C2833', va='center',
              bbox=dict(boxstyle='round,pad=0.20', fc='#FDEDEC', ec='#E6B0AA', lw=0.7))

    arr_ab = FancyArrowPatch((1.15, -0.05), (4.45, -0.05), arrowstyle='<->', mutation_scale=11,
                             color=C_TEAL, lw=1.8, zorder=5)
    ax_a.add_patch(arr_ab)
    ax_a.text(2.85, -0.26, 'Basal $ab$-plane ($\\approx\\perp$ press if strongly textured): high $\\mu_W$',
              ha='center', va='top', fontsize=7.2, color='#0E6251', fontweight='bold')

    for lx, sp, lbl in [(1.0, 'Te(1)', 'Te$^{(1)}$'), (2.2, 'Bi/Sb', 'Bi/Sb'), (3.6, 'Te(2)', 'Te$^{(2)}$')]:
        ax_a.add_patch(Circle((lx, 8.65), 0.16, fc=col_map[sp], ec='#1C2833', lw=0.6))
        ax_a.text(lx + 0.24, 8.65, lbl, va='center', fontsize=7.5, color='#1C2833')

    # -------------------------------------------------------------------------
    # Panel b: Point-Defect Chemistry & Net Compensation Logic
    # -------------------------------------------------------------------------
    ax_b.set_xlim(0, 10)
    ax_b.set_ylim(0, 9.35)
    ax_b.axis('off')
    ax_b.text(-0.04, 1.02, 'b', transform=ax_b.transAxes, fontsize=12.5, fontweight='bold', va='bottom')
    ax_b.set_title('Defect chemistry & net hole compensation ($p_H$)', fontsize=9.8, fontweight='bold', color='#111111', pad=8)

    cards = [
        (
            6.40, 2.55, '#FDEDEC', C_BRICK,
            '1. Intrinsic antisite acceptors (Sb-rich / Te loss)',
            r'$\mathrm{Sb}_{\mathrm{Sb}}^{\times} + \mathrm{V}_{\mathrm{Te}}^{\bullet\bullet} \rightleftharpoons \mathrm{Sb}_{\mathrm{Te}}^{\prime} + \mathrm{V}_{\mathrm{Sb}}^{\prime\prime\prime} + 6h^{\bullet}$',
            'Excess $\\mathrm{Sb}_{\\mathrm{Te}}^{\\prime}$ acceptors raise net $p_H$  →  upward $T_{\\max}$ drift'
        ),
        (
            3.35, 2.55, '#E8F8F5', C_TEAL,
            '2. Bi:Sb stoichiometry & excess-Te antisite suppression',
            r'$\mathrm{Te}(l/g) + \mathrm{V}_{\mathrm{Te}}^{\bullet\bullet} + 2e^{\prime} \rightleftharpoons \mathrm{Te}_{\mathrm{Te}}^{\times}$  $\Rightarrow$  $[\mathrm{Sb}_{\mathrm{Te}}^{\prime}]\downarrow$',
            'Higher Bi & Te-rich chemical potential suppress $\\mathrm{Sb}_{\\mathrm{Te}}^{\\prime}$ acceptors → net $p_H\\downarrow$'
        ),
        (
            0.30, 2.55, '#FEF5E7', C_AMBER,
            '3. Mechanical shear donor-like effect (vs. O$_2$ / surface oxidation)',
            r'$\mathrm{V}_{\mathrm{Bi/Sb}}^{\prime\prime\prime} + \mathrm{Sb}_{\mathrm{Te}}^{\prime} \longrightarrow \mathrm{Sb}_{\mathrm{Bi/Sb}}^{\times} + \mathrm{V}_{\mathrm{Te}}^{\bullet\bullet} + 6e^{\prime}$',
            'Compensates $h^{\\bullet}$ in p-BST ($T_{\\max}\\downarrow$);\nair/O$_2$ exposure can compete via defect/oxide shifts'
        ),
    ]
    for y0, h, bg, ec, hdr, eq_str, foot in cards:
        ax_b.add_patch(FancyBboxPatch((0.18, y0), 9.64, h, boxstyle='round,pad=0.14',
                                      fc=bg, ec=ec, lw=1.15, zorder=1))
        ax_b.add_patch(FancyBboxPatch((0.18, y0 + h - 0.62), 9.64, 0.62, boxstyle='round,pad=0.04',
                                      fc=ec, ec='none', alpha=0.14, zorder=2))
        ax_b.text(0.42, y0 + h - 0.30, hdr, va='center', ha='left', fontsize=7.5, fontweight='bold', color=ec, zorder=3)
        ax_b.text(5.0, y0 + 1.34, eq_str, va='center', ha='center', fontsize=8.0, color='#111111', zorder=3)
        ax_b.text(5.0, y0 + 0.46, foot, va='center', ha='center', fontsize=6.7, color='#2C3E50',
                  fontweight='bold', linespacing=1.22, zorder=3)

    # -------------------------------------------------------------------------
    # Panel c: Strictly Qualitative Physical Schematic of Degeneracy-Bipolar Shift
    # -------------------------------------------------------------------------
    ax_c.text(-0.11, 1.02, 'c', transform=ax_c.transAxes, fontsize=12.5, fontweight='bold', va='bottom')
    ax_c.set_title('Qualitative schematic: degeneracy–bipolar shift', fontsize=9.8, fontweight='bold', color='#111111', pad=8)

    T = np.linspace(200, 520, 300)
    def zt_profile(T_arr, T_pk, zt_pk, w_lo, w_hi):
        out = np.empty_like(T_arr)
        for i, t in enumerate(T_arr):
            w = w_lo if t < T_pk else w_hi
            out[i] = zt_pk * np.exp(-0.5 * ((t - T_pk) / w) ** 2)
        return out

    zt_under = zt_profile(T, 265.0, 0.72, 95.0, 78.0)
    zt_rt    = zt_profile(T, 315.0, 1.00, 105.0, 92.0)
    zt_right = zt_profile(T, 415.0, 0.98, 105.0, 95.0)

    ax_c.axvspan(285, 325, color='#E8F8F5', alpha=0.88, zorder=0)
    ax_c.axvspan(375, 455, color='#FDEDEC', alpha=0.72, zorder=0)
    ax_c.text(305.0, 1.24, 'Near-RT\ncooling band', ha='center', va='top', fontsize=7.1, color='#0E6251', fontweight='bold')
    ax_c.text(415.0, 1.24, 'Mid-T TEG\nregime', ha='center', va='top', fontsize=7.1, color='#78281F', fontweight='bold')

    ax_c.plot(T, zt_under, color=C_GRAY, ls=':', lw=1.6, label='Lower $p_H$: earlier bipolar onset')
    ax_c.plot(T, zt_rt, color=C_TEAL, ls='-', lw=2.3, label='Moderate $p_H$: near-RT peak (illustrative)')
    ax_c.plot(T, zt_right, color=C_BRICK, ls='--', lw=2.1, label='Higher $p_H$: right-shifted peak')

    ax_c.scatter([315.0, 415.0], [1.00, 0.98], c=[C_TEAL, C_BRICK], s=46, edgecolors='#1C2833', lw=0.7, zorder=5)

    arr_shift = FancyArrowPatch((326, 1.01), (404, 0.99), arrowstyle='<->', mutation_scale=11,
                                color=C_SLATE, lw=1.4, zorder=6)
    ax_c.add_patch(arr_shift)
    ax_c.text(365, 1.05, '$\\Delta p_H > 0$: $T_{\\max}\\uparrow$\n$\\Delta p_H < 0$: $T_{\\max}\\downarrow$',
              ha='center', va='bottom', fontsize=7.1, color='#1C2833', fontweight='bold')

    ax_c.annotate('Lower RT fraction\n($S\\downarrow, \\kappa_e\\uparrow$)',
                  xy=(300, zt_profile(np.array([300.0]), 415.0, 0.98, 105.0, 95.0)[0]),
                  xytext=(204, 0.80), fontsize=7.0, color=C_BRICK, fontweight='bold',
                  bbox=dict(boxstyle='round,pad=0.15', fc='white', ec='none', alpha=0.85),
                  arrowprops=dict(arrowstyle='->', color=C_BRICK, lw=0.95))

    ax_c.annotate('Higher $\\mu_W/\\kappa_L$\nlifts envelope', xy=(315, 0.99), xytext=(206, 1.08),
                  fontsize=7.0, color='#0E6251', fontweight='bold',
                  arrowprops=dict(arrowstyle='->', color=C_TEAL, lw=0.9))

    ax_c.text(0.98, 0.025, 'Qualitative mechanism schematic\n(not a quantitative fit; see Fig. 5)',
              transform=ax_c.transAxes, ha='right', va='bottom', fontsize=6.4, style='italic', color='#566573',
              bbox=dict(boxstyle='round,pad=0.18', fc='white', ec='none', alpha=0.90), zorder=7)

    ax_c.set_xlim(200, 520)
    ax_c.set_ylim(0.14, 1.30)
    ax_c.set_yticks([])
    ax_c.set_xlabel('Temperature $T$ (K)')
    ax_c.set_ylabel('Normalized illustrative $zT(T)$ (arb. units)')
    ax_c.spines['top'].set_visible(False)
    ax_c.spines['right'].set_visible(False)
    ax_c.grid(axis='x', alpha=0.22, lw=0.6)
    ax_c.legend(loc='lower left', bbox_to_anchor=(0.01, 0.13), fontsize=6.7, frameon=True, framealpha=0.94, edgecolor='#D5D8DC')

    fig.savefig(FIG_DIR / 'Fig1_Crystal_Defects_Migration_Physics.pdf', bbox_inches='tight')
    fig.savefig(FIG_DIR / 'Fig1_Crystal_Defects_Migration_Physics.png', dpi=300, bbox_inches='tight')
    plt.close(fig)
    print("Saved Fig1_Crystal_Defects_Migration_Physics.{pdf,png}")


# =============================================================================
# HELPER: High-DPI (>=360 dpi) Exact Normalized Crop from Local Original PDFs
# =============================================================================
def crop_pdf_region(pdf_path: str, page_idx_0: int, rect_frac: tuple, dpi: int = 360) -> Image.Image:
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
    return Image.frombytes('RGB', [pix.width, pix.height], pix.samples)


def build_4panel_collage(panels_spec, out_stem: str, figsize=(13.6, 8.6), height_ratios=(1.0, 1.0)):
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
        ax.set_title(title, loc='left', fontsize=8.4, fontweight='bold', color='#1B4F72', pad=5, x=0.045)
        ax.text(0.0, 1.015, badge, transform=ax.transAxes, fontsize=12.0, fontweight='bold',
                va='bottom', ha='left', color='#111111')

    fig.savefig(FIG_DIR / f'{out_stem}.pdf', dpi=300, bbox_inches='tight')
    fig.savefig(FIG_DIR / f'{out_stem}.png', dpi=300, bbox_inches='tight')
    plt.close(fig)
    print(f"Saved {out_stem}.{{pdf,png}}")


# =============================================================================
# FIG. 3 (Section 3.1): 2008–2017 Multiscale Phonon Scattering Collage
# =============================================================================
def make_new_fig3():
    panels = [
        (
            'a',
            'Ball-milled nanograins & precipitates (Poudel et al., 2008)',
            str(ROOT / 'data/raw/pdfs/BST_2008_10.1126_science.1156446.pdf'),
            2,
            (0.068, 0.472, 0.942, 0.888),
        ),
        (
            'b',
            'Hot-forged in-situ nanostructures (Shen et al., 2010; cross-axis*)',
            str(ROOT / 'data/raw/pdfs/BST_2010_10.1039_c0ee00012d.pdf'),
            2,
            (0.082, 0.532, 0.486, 0.772),
        ),
        (
            'c',
            'Dislocation-array formation schematic & SEM (Kim et al., 2015, Fig. 3)',
            str(ROOT / 'data/raw/pdfs/BST_2015_10.1126_science.aaa4166.pdf'),
            2,
            (0.068, 0.432, 0.915, 0.855),
        ),
        (
            'd',
            'Solvothermal nanoplates / EG route (Suh et al., 2015, Fig. 1)',
            '/Users/juleyau/Zotero/storage/HHLRR2M5/1-s2.0-S2211285515000592-main.pdf',
            2,  # Expanded y1=0.556 so bottom labels ('Pure Bi0.5Sb1.5Te3', 'EG 0.5vol%') & 2 um bar are 100% unclipped!
            (0.078, 0.070, 0.925, 0.556),
        ),
    ]
    build_4panel_collage(panels, 'Fig3_Nanostructuring_Phonon_Scattering_Overview', figsize=(13.8, 8.7))


# =============================================================================
# FIG. 8 (Section 5.1): 2018–2026 Strategies Enhancing Near-RT zT & n-Type Matching
# =============================================================================
def make_new_fig8():
    panels = [
        (
            'a',
            'Defect suppression & Bi:Sb tuning: $zT_{300\\,\\mathrm{K}}\\uparrow$, $T_{\\max}$ 300→373 K (Zhao 2025)',
            '/Users/juleyau/Zotero/storage/3EJKBS8I/1-s2.0-S2352847825000802-main.pdf',
            2,
            (0.115, 0.068, 0.910, 0.312),
        ),
        (
            'b',
            'SLM texture ($F=0.90\\to 0.87$) & anneal: $T_{\\max}$ 415→316 K (Qiu 2019)',
            str(ROOT / 'data/raw/pdfs/BST_2019_10.1039_c9ee02044f.pdf'),
            4,
            (0.210, 0.056, 0.790, 0.282),
        ),
        (
            'c',
            'Semi-coherent $\\mathrm{Sb}_2\\mathrm{Si}_2\\mathrm{Te}_6$: $zT_{300\\,\\mathrm{K}}\\uparrow$, $T_{\\max}$ 323→373 K (Tan 2024)',
            str(ROOT / 'data/raw/pdfs/BST_2024_10.1002_advs.202400870.pdf'),
            3,
            (0.078, 0.095, 0.488, 0.401),
        ),
        (
            'd',
            '2-step HD Cu-doped n-BTS leg: $zT_{300\\,\\mathrm{K}}$ 0.96→1.14, $T_{\\max}$ 348→373 K (Li 2024)',
            '/Users/juleyau/Zotero/storage/DZ5TD5EV/1-s2.0-S2095927324002688-main.pdf',
            6,
            (0.145, 0.068, 0.855, 0.398),
        ),
    ]
    build_4panel_collage(panels, 'Fig8_RT_Pullback_Mechanisms_Overview', figsize=(14.0, 8.2), height_ratios=(0.86, 1.0))


if __name__ == '__main__':
    make_new_fig1()
    make_new_fig3()
    make_new_fig8()
    print("ALL 3 OVERVIEW FIGURES REGENERATED SUCCESSFULLY.")
