#!/usr/bin/env python3
"""
Generate publication-grade horizontal vector Table-of-Contents (TOC) / Graphical Abstract
at exact 2:1 physical dimensions: 10.0 cm x 5.0 cm (PDF vector + 600 DPI PNG).

Outputs (written strictly inside submission_kit/):
  - submission_kit/TOC_Graphical_Abstract.pdf  (10.0 cm x 5.0 cm exact vector PDF)
  - submission_kit/TOC_Graphical_Abstract.png  (2362 x 1181 px @ 600 DPI)
"""
from pathlib import Path
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Polygon

OUT_DIR = Path('/Users/juleyau/code/综述/review_rt_migration/submission_kit')
OUT_DIR.mkdir(parents=True, exist_ok=True)

mpl.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
    'mathtext.fontset': 'dejavusans',
    'pdf.fonttype': 42,
    'ps.fonttype': 42,
    'figure.facecolor': 'white',
    'axes.facecolor': 'white',
})

# Manuscript harmonized palette
C_NAVY       = '#0F2C45'
C_BLUE       = '#1B4F72'
C_BLUE_SOFT  = '#EBF5FB'
C_BRICK      = '#B03A2E'
C_BRICK_DARK = '#78281F'
C_BRICK_SOFT = '#FDEDEC'
C_BRICK_EDGE = '#E6B0AA'
C_TEAL       = '#148F77'
C_TEAL_DARK  = '#0E6251'
C_TEAL_SOFT  = '#E8F8F5'
C_TEAL_EDGE  = '#A3E4D7'
C_GOLD       = '#B7791F'
C_GOLD_SOFT  = '#FEF9E7'
C_GOLD_EDGE  = '#F5CBA7'
C_SLATE      = '#2C3E50'


def zt_curve(T, T_pk, zt_pk, w_lo, w_hi):
    """Smooth asymmetric Gaussian-like zT(T) profile matching bulk BST phenomenology."""
    return np.where(
        T < T_pk,
        zt_pk * np.exp(-0.5 * ((T - T_pk) / w_lo) ** 2),
        zt_pk * np.exp(-0.5 * ((T - T_pk) / w_hi) ** 2),
    )


def make_toc_graphical_abstract():
    # Exact physical canvas: 10.0 cm x 5.0 cm (2:1 aspect ratio)
    W_CM, H_CM = 10.0, 5.0
    fig = plt.figure(figsize=(W_CM / 2.54, H_CM / 2.54), dpi=600)

    # Full-bleed master coordinate axis in exact cm units: x in [0, 10], y in [0, 5]
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0.0, W_CM)
    ax.set_ylim(0.0, H_CM)
    ax.axis('off')

    # Crisp pure-white background
    ax.add_patch(Rectangle((0.0, 0.0), W_CM, H_CM, fc='white', ec='none', zorder=0))

    # Balanced 3-zone geometry (cm)
    y_bot, y_top = 0.12, 4.88
    h_card = y_top - y_bot  # 4.76 cm
    h_hdr = 0.60

    x1_l, x1_r = 0.12, 3.16   # Zone 1: width 3.04 cm
    x2_l, x2_r = 3.46, 6.54   # Zone 2: width 3.08 cm
    x3_l, x3_r = 6.84, 9.88   # Zone 3: width 3.04 cm

    def draw_card(xl, xr, header_color, bg_tint, border_col, title, subtitle):
        w = xr - xl
        ax.add_patch(FancyBboxPatch(
            (xl, y_bot), w, h_card,
            boxstyle='round,pad=0.0,rounding_size=0.13',
            fc=bg_tint, ec=border_col, lw=0.85, zorder=1
        ))
        ax.add_patch(FancyBboxPatch(
            (xl, y_top - h_hdr), w, h_hdr,
            boxstyle='round,pad=0.0,rounding_size=0.13',
            fc=header_color, ec='none', zorder=2
        ))
        ax.add_patch(Rectangle(
            (xl, y_top - h_hdr), w, 0.15,
            fc=header_color, ec='none', zorder=2
        ))
        cx = 0.5 * (xl + xr)
        ax.text(cx, y_top - 0.21, title, ha='center', va='center',
                fontsize=6.25, fontweight='bold', color='white', zorder=3)
        ax.text(cx, y_top - 0.44, subtitle, ha='center', va='center',
                fontsize=4.7, color='#EAF2F8', zorder=3)

    # -------------------------------------------------------------------------
    # ZONE 1: Left — The Right-Shift Trap (1980s -> 2008–2017)
    # -------------------------------------------------------------------------
    draw_card(
        x1_l, x1_r, C_BRICK, '#FFFAF9', C_BRICK_EDGE,
        'The Right-Shift Trap', '1980s  →  2008–2017'
    )

    # Bottom takeaway badge inside Zone 1 (well inside margins)
    ax.add_patch(FancyBboxPatch(
        (x1_l + 0.11, y_bot + 0.12), (x1_r - x1_l) - 0.22, 0.72,
        boxstyle='round,pad=0.0,rounding_size=0.09',
        fc=C_BRICK_SOFT, ec=C_BRICK_EDGE, lw=0.7, zorder=2
    ))
    ax.text(0.5 * (x1_l + x1_r), y_bot + 0.62,
            r'$\mathbf{p_H \uparrow\ \rightarrow\ T_{max} = 373\text{–}455\ K}$',
            ha='center', va='center', fontsize=4.6, color=C_BRICK_DARK, zorder=3)
    ax.text(0.5 * (x1_l + x1_r), y_bot + 0.31,
            r'Peltier $\Delta T_{\max}$ stuck at $65\text{–}72\ \mathrm{K}$',
            ha='center', va='center', fontsize=4.35, color=C_SLATE, zorder=3)

    # Mini zT(T) inset axis in Zone 1 — generous left room for y-label inside card
    ax1 = fig.add_axes([
        (x1_l + 0.58) / W_CM,
        (y_bot + 1.34) / H_CM,
        (x1_r - x1_l - 0.72) / W_CM,
        2.64 / H_CM,
    ])
    ax1.set_facecolor('white')
    T = np.linspace(240, 495, 220)
    zt_80s = zt_curve(T, 315.0, 1.02, 118.0, 96.0)
    zt_trap = zt_curve(T, 415.0, 1.46, 118.0, 98.0)

    ax1.axvspan(290, 325, color=C_TEAL_SOFT, alpha=0.95, zorder=0)
    ax1.axvspan(373, 455, color=C_BRICK_SOFT, alpha=0.88, zorder=0)
    ax1.text(307.5, 1.79, 'RT', ha='center', va='top', fontsize=4.5, fontweight='bold', color=C_TEAL_DARK)
    ax1.text(414.0, 1.79, 'Mid-$T$ trap', ha='center', va='top', fontsize=4.4, fontweight='bold', color=C_BRICK_DARK)

    ax1.plot(T, zt_80s, color=C_BLUE, ls='--', lw=1.15, zorder=3)
    ax1.plot(T, zt_trap, color=C_BRICK, ls='-', lw=1.50, zorder=4)
    ax1.scatter([315.0, 415.0], [1.02, 1.46], c=[C_BLUE, C_BRICK], s=13, edgecolors='#1C2833', lw=0.45, zorder=5)

    # Smooth rightward migration arrow (clear of text)
    arr_r = FancyArrowPatch(
        (325, 1.11), (404, 1.45),
        connectionstyle='arc3,rad=-0.12',
        arrowstyle='-|>', mutation_scale=7.0,
        color=C_BRICK, lw=1.1, zorder=6
    )
    ax1.add_patch(arr_r)
    ax1.text(344, 1.46, 'Right-shift', ha='center', va='bottom',
             fontsize=4.45, fontweight='bold', color=C_BRICK,
             bbox=dict(boxstyle='round,pad=0.08', fc='white', ec='none', alpha=0.82))

    # Cleanly positioned 1980s label in open upper-left white space
    ax1.text(245, 1.13, '1980s', ha='left', va='bottom', fontsize=4.35, fontweight='bold', color=C_BLUE)

    # Mark ambient zT gap at 300 K with clean callout below the curves
    z_trap_300 = float(zt_curve(np.array([300.0]), 415.0, 1.46, 118.0, 98.0)[0])
    ax1.scatter([300.0], [z_trap_300], c=C_BRICK, s=9, zorder=5)
    ax1.annotate(r'RT $zT$ lags', xy=(301.0, z_trap_300 - 0.03), xytext=(330, 0.54),
                 ha='center', va='center', fontsize=4.35, fontweight='bold', color=C_BRICK_DARK,
                 bbox=dict(boxstyle='round,pad=0.08', fc='white', ec='none', alpha=0.85),
                 arrowprops=dict(arrowstyle='->', color=C_BRICK_DARK, lw=0.7, shrinkA=1, shrinkB=1))

    ax1.set_xlim(240, 495)
    ax1.set_ylim(0.42, 1.85)
    ax1.set_xticks([300, 400])
    ax1.set_yticks([0.8, 1.4])
    ax1.tick_params(axis='both', which='major', labelsize=4.5, length=2.0, pad=1.6, width=0.6)
    ax1.set_xlabel('Temperature $T$ (K)', fontsize=4.75, labelpad=1.4, color=C_SLATE, fontweight='bold')
    ax1.set_ylabel('$zT(T)$', fontsize=4.85, labelpad=1.4, color=C_SLATE, fontweight='bold')
    ax1.spines['top'].set_visible(False)
    ax1.spines['right'].set_visible(False)
    ax1.spines['left'].set_linewidth(0.65)
    ax1.spines['bottom'].set_linewidth(0.65)
    ax1.grid(alpha=0.22, lw=0.4)

    # -------------------------------------------------------------------------
    # ZONE 2: Center — Unified Physical Re-evaluation Ruler
    # -------------------------------------------------------------------------
    draw_card(
        x2_l, x2_r, C_NAVY, '#F7FAFC', '#B0C4D4',
        'Unified Re-Evaluation', 'Physical Audit & Ruler'
    )

    # Subtle ruler graduation ticks along inner left & right edges (short, non-intrusive)
    for idx, yt in enumerate(np.linspace(y_bot + 0.94, y_top - h_hdr - 0.14, 15)):
        tick_len = 0.075 if idx % 2 == 0 else 0.045
        ax.plot([x2_l + 0.015, x2_l + 0.015 + tick_len], [yt, yt], color='#9FB3C8', lw=0.5, zorder=2)
        ax.plot([x2_r - 0.015 - tick_len, x2_r - 0.015], [yt, yt], color='#9FB3C8', lw=0.5, zorder=2)

    # 3 crisp diagnostic badges stacked vertically — sized to sit well inside card borders
    badges = [
        (
            3.30, 0.80, C_BLUE, C_BLUE_SOFT, '#AED6F1', '1',
            'Anisotropy & Censoring',
            'Co-dir. audit • 13% censored'
        ),
        (
            2.31, 0.80, C_GOLD, C_GOLD_SOFT, C_GOLD_EDGE, '2',
            'SPB & Inelastic Lorenz',
            r'$L_{\mathrm{SPB}}$ vs $L_0$ • $f \in [0.70, 1.00]$'
        ),
        (
            1.32, 0.80, C_TEAL, C_TEAL_SOFT, C_TEAL_EDGE, '3',
            'Degeneracy–Bipolar Balance',
            r'$p_H$ sets $T_{\max}$ • $B_{\mathrm{SPB}}$ lifts $zT$'
        ),
    ]
    bx = x2_l + 0.14
    bw = (x2_r - x2_l) - 0.28  # 2.80 cm
    for by, bh, accent, bg, edge, num, b_title, b_sub in badges:
        ax.add_patch(FancyBboxPatch(
            (bx, by), bw, bh,
            boxstyle='round,pad=0.0,rounding_size=0.09',
            fc=bg, ec=edge, lw=0.75, zorder=3
        ))
        ax.add_patch(FancyBboxPatch(
            (bx + 0.07, by + 0.18), 0.27, bh - 0.36,
            boxstyle='round,pad=0.0,rounding_size=0.06',
            fc=accent, ec='none', zorder=4
        ))
        ax.text(bx + 0.205, by + 0.5 * bh, num, ha='center', va='center',
                fontsize=5.1, fontweight='bold', color='white', zorder=5)
        ax.text(bx + 0.42, by + bh - 0.24, b_title, ha='left', va='center',
                fontsize=4.75, fontweight='bold', color=C_NAVY, zorder=4)
        ax.text(bx + 0.42, by + 0.24, b_sub, ha='left', va='center',
                fontsize=4.15, color=C_SLATE, zorder=4)

    # Compact Data-Scale Pill at bottom of Zone 2
    ax.add_patch(FancyBboxPatch(
        (bx, y_bot + 0.12), bw, 0.72,
        boxstyle='round,pad=0.0,rounding_size=0.09',
        fc=C_NAVY, ec=C_GOLD, lw=0.9, zorder=3
    ))
    ax.text(0.5 * (x2_l + x2_r), y_bot + 0.60, '379 Studies  |  40 Years',
            ha='center', va='center', fontsize=5.1, fontweight='bold', color='#F9E79F', zorder=4)
    ax.text(0.5 * (x2_l + x2_r), y_bot + 0.30, '215 records • 48 curves • 15 modules',
            ha='center', va='center', fontsize=4.0, color='#EBF5FB', zorder=4)

    # -------------------------------------------------------------------------
    # ZONE 3: Right — RT Pullback & Cooling Breakthrough (2018–2026+)
    # -------------------------------------------------------------------------
    draw_card(
        x3_l, x3_r, C_TEAL, '#F7FCFA', C_TEAL_EDGE,
        'RT Pullback & Cooling', '2018–2026+ Co-Design'
    )

    # Upper mini zT(T) Pullback Plot inside Zone 3 — ample gap above lower Peltier box
    ax3 = fig.add_axes([
        (x3_l + 0.58) / W_CM,
        (y_bot + 2.15) / H_CM,
        (x3_r - x3_l - 0.72) / W_CM,
        1.85 / H_CM,
    ])
    ax3.set_facecolor('white')
    zt_pull = zt_curve(T, 312.0, 1.58, 112.0, 96.0)

    ax3.axvspan(290, 325, color=C_TEAL_SOFT, alpha=0.95, zorder=0)
    ax3.text(307.5, 1.91, '300–325 K', ha='center', va='top', fontsize=4.4, fontweight='bold', color=C_TEAL_DARK)

    # Ghost right-shifted curve & bold pulled-back teal curve
    ax3.plot(T, zt_trap, color=C_BRICK_EDGE, ls='--', lw=1.0, zorder=2)
    ax3.plot(T, zt_pull, color=C_TEAL, ls='-', lw=1.55, zorder=4)
    ax3.scatter([415.0], [1.46], c='#F1948A', s=9, edgecolors=C_BRICK, lw=0.4, zorder=3)
    ax3.scatter([312.0], [1.58], c=C_TEAL, s=15, edgecolors=C_NAVY, lw=0.45, zorder=5)

    # Curved precision pullback arrow
    arr_pull = FancyArrowPatch(
        (408, 1.50), (324, 1.60),
        connectionstyle='arc3,rad=0.20',
        arrowstyle='-|>', mutation_scale=7.2,
        color=C_TEAL_DARK, lw=1.15, zorder=6
    )
    ax3.add_patch(arr_pull)
    ax3.text(404, 1.76, 'Pullback', ha='center', va='center',
             fontsize=4.5, fontweight='bold', color=C_TEAL_DARK)

    # Clean vertical B_SPB lift indicator in open space under the left side of teal curve
    arr_up = FancyArrowPatch(
        (308, 0.92), (308, 1.46),
        arrowstyle='-|>', mutation_scale=6.0,
        color=C_TEAL, lw=0.9, zorder=5
    )
    ax3.add_patch(arr_up)
    ax3.text(299, 1.07, r'$B_{\mathrm{SPB}}\uparrow$', ha='right', va='center',
             fontsize=4.35, fontweight='bold', color=C_TEAL_DARK,
             bbox=dict(boxstyle='round,pad=0.06', fc='white', ec='none', alpha=0.82))

    ax3.set_xlim(240, 495)
    ax3.set_ylim(0.45, 1.98)
    ax3.set_xticks([300, 400])
    ax3.set_yticks([0.8, 1.5])
    ax3.tick_params(axis='both', which='major', labelsize=4.45, length=1.8, pad=1.4, width=0.6)
    ax3.set_xlabel('Temperature $T$ (K)', fontsize=4.65, labelpad=1.0, color=C_SLATE, fontweight='bold')
    ax3.set_ylabel('$zT(T)$', fontsize=4.75, labelpad=1.4, color=C_SLATE, fontweight='bold')
    ax3.spines['top'].set_visible(False)
    ax3.spines['right'].set_visible(False)
    ax3.spines['left'].set_linewidth(0.65)
    ax3.spines['bottom'].set_linewidth(0.65)
    ax3.grid(alpha=0.22, lw=0.4)

    # Lower p-n Peltier Cooling Couple Schematic + Target Pill inside Zone 3
    box_y0, box_h = y_bot + 0.12, 1.38
    ax.add_patch(FancyBboxPatch(
        (x3_l + 0.11, box_y0), (x3_r - x3_l) - 0.22, box_h,
        boxstyle='round,pad=0.0,rounding_size=0.09',
        fc='white', ec=C_TEAL_EDGE, lw=0.75, zorder=2
    ))

    # Left half: iconic p-n Peltier leg pair (width 1.24 cm)
    px0 = x3_l + 0.20
    pw = 1.24
    # Cold-side ceramic plate (top)
    ax.add_patch(Rectangle((px0, box_y0 + 0.99), pw, 0.15, fc='#D1F2EB', ec=C_TEAL, lw=0.6, zorder=3))
    ax.text(px0 + 0.5 * pw, box_y0 + 1.24, r'Cold $T_c$ ($Q_c \uparrow$)',
            ha='center', va='center', fontsize=4.2, fontweight='bold', color=C_TEAL_DARK, zorder=4)
    # Top copper bridge
    ax.add_patch(Rectangle((px0 + 0.12, box_y0 + 0.89), pw - 0.24, 0.10, fc='#D4AC0D', ec='#7D6608', lw=0.45, zorder=4))
    # p-BST leg (left, teal)
    ax.add_patch(Rectangle((px0 + 0.15, box_y0 + 0.35), 0.39, 0.54, fc=C_TEAL, ec=C_NAVY, lw=0.5, zorder=4))
    ax.text(px0 + 0.345, box_y0 + 0.62, 'p\nBST', ha='center', va='center',
            fontsize=4.3, fontweight='bold', color='white', linespacing=0.92, zorder=5)
    # n-BTS leg (right, deep ocean blue)
    ax.add_patch(Rectangle((px0 + 0.70, box_y0 + 0.35), 0.39, 0.54, fc=C_BLUE, ec=C_NAVY, lw=0.5, zorder=4))
    ax.text(px0 + 0.895, box_y0 + 0.62, 'n\nBTS', ha='center', va='center',
            fontsize=4.3, fontweight='bold', color='white', linespacing=0.92, zorder=5)
    # Bottom copper pads
    ax.add_patch(Rectangle((px0 + 0.10, box_y0 + 0.25), 0.46, 0.10, fc='#D4AC0D', ec='#7D6608', lw=0.45, zorder=4))
    ax.add_patch(Rectangle((px0 + 0.68, box_y0 + 0.25), 0.46, 0.10, fc='#D4AC0D', ec='#7D6608', lw=0.45, zorder=4))
    # Hot heat-sink plate (bottom) — fits text cleanly inside!
    ax.add_patch(Rectangle((px0, box_y0 + 0.08), pw, 0.17, fc='#FADBD8', ec=C_BRICK, lw=0.6, zorder=3))
    ax.text(px0 + 0.5 * pw, box_y0 + 0.165, r'Hot $T_h = 300\ \mathrm{K}$',
            ha='center', va='center', fontsize=3.85, fontweight='bold', color=C_BRICK_DARK, zorder=5)

    # Right half: high-impact ΔT_max target badge
    tx0 = px0 + pw + 0.11
    tw = (x3_r - 0.18) - tx0  # ~1.31 cm
    ax.add_patch(FancyBboxPatch(
        (tx0, box_y0 + 0.09), tw, box_h - 0.18,
        boxstyle='round,pad=0.0,rounding_size=0.08',
        fc=C_TEAL_SOFT, ec=C_TEAL, lw=0.8, zorder=3
    ))
    tcx = tx0 + 0.5 * tw
    ax.text(tcx, box_y0 + 1.05, 'p–n Co-Design', ha='center', va='center',
            fontsize=4.45, fontweight='bold', color=C_NAVY, zorder=4)
    ax.text(tcx, box_y0 + 0.69, r'$\mathbf{\Delta T_{max} \geq 85\ K}$', ha='center', va='center',
            fontsize=5.2, color=C_TEAL_DARK, zorder=4)
    ax.text(tcx, box_y0 + 0.32, '+10–13 K vs.\nright-shifted', ha='center', va='center',
            fontsize=4.05, fontweight='bold', color=C_BLUE, linespacing=1.08, zorder=4)

    # -------------------------------------------------------------------------
    # FLOW ARROWS BETWEEN ZONES (crisp chevrons centered in 0.30 cm gaps)
    # -------------------------------------------------------------------------
    def draw_chevron(xc, yc, col):
        pts = np.array([
            [xc - 0.10, yc + 0.21],
            [xc + 0.02, yc + 0.21],
            [xc + 0.12, yc],
            [xc + 0.02, yc - 0.21],
            [xc - 0.10, yc - 0.21],
            [xc + 0.00, yc],
        ])
        ax.add_patch(Polygon(pts, closed=True, fc=col, ec='white', lw=0.45, zorder=10))

    draw_chevron(0.5 * (x1_r + x2_l), 2.50, C_BRICK)
    draw_chevron(0.5 * (x2_r + x3_l), 2.50, C_TEAL)

    # Exact 10 cm x 5 cm PDF and 600 DPI PNG
    pdf_out = OUT_DIR / 'TOC_Graphical_Abstract.pdf'
    png_out = OUT_DIR / 'TOC_Graphical_Abstract.png'
    fig.savefig(pdf_out)
    fig.savefig(png_out, dpi=600)
    plt.close(fig)
    print(f"Saved: {pdf_out} and {png_out}")


if __name__ == '__main__':
    make_toc_graphical_abstract()
