#!/usr/bin/env python3
"""Render >=350 DPI crops directly from verified local PDFs and compose Class B collages:
- Fig 2: Layered anisotropy (Deng 2018 Sci. Adv. [38]) & anomalous Lorenz number (Candolfi 2025 Nat. Commun. [39])
- Fig 4: Multiscale phonon-scattering microscopy 2x2 collage (Poudel 2008 [11], Jin 2024 [25], Tan 2024 [84], Qin 2022 [57])
- Fig 6a crop asset: 3D printing dicing resilience & practical modules (Qiu 2019 [33], Zhou 2025 [31])

Strictly preserves native aspect ratios (zero stretching!) and saves 600-DPI PNG + PDF + SVG.
"""
from pathlib import Path
import pymupdf
from PIL import Image
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

plt.rcParams["font.sans-serif"] = ["Heiti SC", "Arial Unicode MS", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "stixsans"
plt.rcParams["figure.dpi"] = 600
plt.rcParams["savefig.dpi"] = 600

ROOT = Path(__file__).resolve().parents[2]
PDF_DIR = ROOT / "data/raw/pdfs"
OUT = ROOT / "gemini_track/08_review_draft_zh/figures_zh_v2"
ASSETS = OUT / "_crops_350dpi"
OUT.mkdir(parents=True, exist_ok=True)
ASSETS.mkdir(parents=True, exist_ok=True)


def crop_pdf(pdf_name: str, page_1idx: int, norm_rect: tuple, dpi: int = 400, save_as: str = None) -> Image.Image:
    """Crop normalized rect (x0, y0, x1, y1) from 1-indexed PDF page at high DPI."""
    doc = pymupdf.open(PDF_DIR / pdf_name)
    page = doc[page_1idx - 1]
    r = page.rect
    clip = pymupdf.Rect(
        r.x0 + norm_rect[0] * r.width,
        r.y0 + norm_rect[1] * r.height,
        r.x0 + norm_rect[2] * r.width,
        r.y0 + norm_rect[3] * r.height,
    )
    pix = page.get_pixmap(dpi=dpi, clip=clip, alpha=False)
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    if save_as:
        img.save(ASSETS / save_as)
    doc.close()
    return img


def add_panel_badge(ax, text: str, loc: str = "tl"):
    x, ha = (0.015, "left") if "l" in loc else (0.985, "right")
    y, va = (0.980, "top") if "t" in loc else (0.020, "bottom")
    ax.text(x, y, text, transform=ax.transAxes, ha=ha, va=va,
            fontsize=9.5, fontweight="bold", color="#111111",
            bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#333333", lw=0.8, alpha=0.95),
            zorder=20)


# =============================================================================
# FIGURE 2 (Class B Collage): Anisotropy & Inelastic Lorenz Number Evidence
# =============================================================================
def build_fig2():
    # (a) Deng 2018 Sci. Adv. [38] p.3 Fig. 2E-F: fracture SEM perp vs par to pressing dir (clean, no caption)
    img_a = crop_pdf("BST_2018_10.1126_sciadv.aar5606.pdf", 3, (0.506, 0.340, 0.946, 0.445), dpi=420, save_as="fig2a_deng2018_p3_fig2EF.png")
    # (b) Deng 2018 Sci. Adv. [38] p.5 Fig. 5D: co-directional vs cross-directional ZT (clean top)
    img_b = crop_pdf("BST_2018_10.1126_sciadv.aar5606.pdf", 5, (0.281, 0.223, 0.486, 0.376), dpi=450, save_as="fig2b_deng2018_p5_fig5D.png")
    # (c) Candolfi 2025 Nat. Commun. [39] p.5 Fig. 4a: 14 T magneto-thermal Lorenz number L(T)
    img_c = crop_pdf("BST_2025_10.1038_s41467-025-66578-y.pdf", 5, (0.228, 0.056, 0.775, 0.346), dpi=420, save_as="fig2c_candolfi2025_p5_fig4a.png")
    # (c1) Candolfi 2025 Nat. Commun. [39] p.4 Fig. 2a (full 300 K tick)
    img_c1 = crop_pdf("BST_2025_10.1038_s41467-025-66578-y.pdf", 4, (0.064, 0.056, 0.504, 0.286), dpi=420, save_as="fig2c_candolfi2025_p4_fig2a.png")

    fig = plt.figure(figsize=(13.6, 8.2), facecolor="white")
    gs = gridspec.GridSpec(2, 2, height_ratios=[0.95, 1.15], width_ratios=[1.12, 1.0],
                           wspace=0.08, hspace=0.18, left=0.02, right=0.98, top=0.94, bottom=0.02)

    panels = [
        (gs[0, 0], img_a, "(a) 液相挤出块体垂直（左）与平行（右）压制轴断口织构（引自文献 [38]）"),
        (gs[0, 1], img_c1, "(b) 14 T 强磁场低温热导分离与 Debye–Callaway 外推（引自文献 [39]）"),
        (gs[1, 0], img_b, "(c) 同向（$\\perp/\\parallel$）与跨向错配（$\\neq$）表观 $zT$ 对比（引自文献 [38]）"),
        (gs[1, 1], img_c, "(d) 非弹性散射导致室温有效洛伦兹数 $L$ 低于弹性模型（引自文献 [39]）"),
    ]

    for slot, im, title in panels:
        ax = fig.add_subplot(slot)
        ax.imshow(np.asarray(im), interpolation="lanczos")
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_edgecolor("#CBD5E0")
            sp.set_linewidth(0.9)
        ax.set_title(title, fontsize=9.8, fontweight="bold", loc="left", pad=6, color="#1A202C")

    fig.savefig(OUT / "Fig2_Anisotropy_and_Lorenz_Experimental_Collage.png", dpi=600)
    fig.savefig(OUT / "Fig2_Anisotropy_and_Lorenz_Experimental_Collage.pdf")
    plt.close(fig)
    print("Saved Fig2 (Class B 2x2 collage)")


# =============================================================================
# FIGURE 4 (Class B Collage): Multiscale Phonon Scattering Microscopy (2x2)
# =============================================================================
def build_fig4():
    # (a) Poudel 2008 Science [11] p.3 Fig. 3A-B (nanograins 20 nm + 5 nm HRTEM)
    img_a = crop_pdf("BST_2008_10.1126_science.1156446.pdf", 3, (0.068, 0.476, 0.642, 0.645), dpi=450, save_as="fig4a_poudel2008_p3_fig3AB.png")
    # (b) Jin 2024 ACS Nano [25] p.9 Fig. 6b-c (full GPA color bar & left margin)
    img_b = crop_pdf("BST_2024_10.1021_acsnano.4c03926.pdf", 9, (0.371, 0.088, 0.875, 0.266), dpi=450, save_as="fig4b_jin2024_p9_fig6bc.png")
    # (c) Tan 2024 Adv. Sci. [84] p.4 Fig. 2d (clean top below panel b)
    img_c = crop_pdf("BST_2024_10.1002_advs.202400870.pdf", 4, (0.281, 0.254, 0.488, 0.398), dpi=480, save_as="fig4c_tan2024_p4_fig2d.png")
    # (d) H. Qin 2022 Adv. Sci. [57] p.5 Fig. 3f-g (atomic-resolution QL nanotwin STEM-HAADF)
    img_d = crop_pdf("BST_2022_10.1002_advs.202200432.pdf", 5, (0.086, 0.506, 0.486, 0.656), dpi=450, save_as="fig4d_qin2022_p5_fig3fg.png")

    print(f"Fig4 crop sizes: a={img_a.size}, b={img_b.size}, c={img_c.size}, d={img_d.size}")

    fig = plt.figure(figsize=(13.8, 7.6), facecolor="white")
    gs = gridspec.GridSpec(2, 2, wspace=0.07, hspace=0.18, left=0.02, right=0.98, top=0.94, bottom=0.02)

    panels = [
        (gs[0, 0], img_a, "(a) 球磨纳米晶粒与无序大角度晶界 HRTEM（引自文献 [11]）"),
        (gs[0, 1], img_b, "(b) $\\mathrm{CsPbI_3}$ 诱发致密位错阵列与 GPA 局域应变场（引自文献 [25]）"),
        (gs[1, 0], img_c, "(c) $\\mathrm{Sb_2Si_2Te_6}$ 半共格纳米析出与过渡相界 HRTEM（引自文献 [84]）"),
        (gs[1, 1], img_d, "(d) 五原子层（QL）共格纳米孪晶原子分辨 STEM-HAADF（引自文献 [57]）"),
    ]

    for slot, im, title in panels:
        ax = fig.add_subplot(slot)
        ax.imshow(np.asarray(im), interpolation="lanczos")
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_edgecolor("#CBD5E0")
            sp.set_linewidth(0.9)
        ax.set_title(title, fontsize=9.8, fontweight="bold", loc="left", pad=6, color="#1A202C")

    fig.savefig(OUT / "Fig4_Multiscale_Microstructure_Experimental_Collage.png", dpi=600)
    fig.savefig(OUT / "Fig4_Multiscale_Microstructure_Experimental_Collage.pdf")
    plt.close(fig)
    print("Saved Fig4 (Class B 2x2 collage)")


# =============================================================================
# FIGURE 6a Assets (for Hybrid Fig 6: Real Dicing Resilience & TE Modules)
# =============================================================================
def crop_fig6a_assets():
    # Qiu 2019 EES [33] p.9 Fig. 9a-b (ONLY 0.2x0.2 mm2 ZM vs SLM, recover full 0.2x0.2 & 1 mm)
    crop_pdf("BST_2019_10.1039_c9ee02044f.pdf", 9, (0.518, 0.062, 0.789, 0.136), dpi=450, save_as="fig6a_qiu2019_p9_fig9ab.png")
    # Qiu 2019 EES [33] p.10 Fig. 10a (Macro 4x4 cm2 & Micro 4x4 mm2 3D-printed TE modules)
    crop_pdf("BST_2019_10.1039_c9ee02044f.pdf", 10, (0.104, 0.063, 0.280, 0.175), dpi=480, save_as="fig6a_qiu2019_p10_fig10a.png")
    # Zhou 2025 Nat. Commun. [31] p.7 Fig. 4a inset (clean left edge without axis ticks)
    crop_pdf("BST_2025_10.1038_s41467-025-62611-2.pdf", 7, (0.264, 0.095, 0.360, 0.128), dpi=500, save_as="fig6a_zhou2025_p7_module_inset.png")
    print("Cropped Fig6a assets")


if __name__ == "__main__":
    build_fig2()
    build_fig4()
    crop_fig6a_assets()
    print("ALL CLASS B COLLAGES & ASSETS READY!")
