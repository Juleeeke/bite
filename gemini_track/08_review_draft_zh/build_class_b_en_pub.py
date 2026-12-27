#!/usr/bin/env python3
"""
Publication-grade Class B English Collages (Fig 2, Fig 4) & Fig 6 Top-Row Assets.
Strict rules:
- Equal-height, dynamic-width rows computed from exact native image aspect ratios
- Zero outer gray borders, zero white dead space, flush 4-sided outer alignment
- Clean local-background masking of ALL residual original panel letters & stray edges
- Uniform Nature/Adv. Mater. lowercase bold panel labels (a, b, c, d)
- Outputs: 600 DPI PNG + PDF in figures_en_pub/
"""
from pathlib import Path
import fitz
import numpy as np
from PIL import Image, ImageDraw
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE = Path("/Users/juleyau/code/综述")
PDF_DIR = BASE / "data/raw/pdfs"
OUT_DIR = BASE / "gemini_track/08_review_draft_zh/figures_en_pub"
CROP_DIR = OUT_DIR / "_clean_crops"
OUT_DIR.mkdir(parents=True, exist_ok=True)
CROP_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "mathtext.fontset": "stixsans",
    "pdf.fonttype": 42,
    "svg.fonttype": "none",
})


def crop_pdf(pdf_name, page_1idx, rel_rect, dpi=450):
    doc = fitz.open(PDF_DIR / pdf_name)
    page = doc[page_1idx - 1]
    r = page.rect
    x0, y0, x1, y1 = rel_rect
    clip = fitz.Rect(r.width * x0, r.height * y0, r.width * x1, r.height * y1)
    pix = page.get_pixmap(clip=clip, dpi=dpi, alpha=False)
    return Image.frombytes("RGB", [pix.width, pix.height], pix.samples)


def extract_pdf_xref(pdf_name, xref):
    doc = fitz.open(PDF_DIR / pdf_name)
    raw = doc.extract_image(xref)["image"]
    from io import BytesIO
    return Image.open(BytesIO(raw)).convert("RGB")


def mask_rect_local(im, rel_box, sample_box=None, solid_rgb=None):
    """Mask a relative (x0, y0, x1, y1) box with either solid_rgb or median color sampled from sample_box."""
    arr = np.array(im, dtype=np.uint8)
    H, W = arr.shape[:2]
    x0, y0, x1, y1 = int(rel_box[0]*W), int(rel_box[1]*H), int(rel_box[2]*W), int(rel_box[3]*H)
    if solid_rgb is not None:
        arr[y0:y1, x0:x1] = solid_rgb
    else:
        sx0, sy0, sx1, sy1 = int(sample_box[0]*W), int(sample_box[1]*H), int(sample_box[2]*W), int(sample_box[3]*H)
        med = np.median(arr[sy0:sy1, sx0:sx1].reshape(-1, 3), axis=0).astype(np.uint8)
        arr[y0:y1, x0:x1] = med
    return Image.fromarray(arr)


def mask_rect_blend_from_neighbor(im, rel_box, shift_xy=(0.0, 0.04)):
    """Copy nearby texture strip into rel_box to cleanly erase letters on textured SEM/TEM."""
    arr = np.array(im, dtype=np.uint8)
    H, W = arr.shape[:2]
    x0, y0, x1, y1 = int(rel_box[0]*W), int(rel_box[1]*H), int(rel_box[2]*W), int(rel_box[3]*H)
    dx, dy = int(shift_xy[0]*W), int(shift_xy[1]*H)
    bw, bh = x1 - x0, y1 - y0
    sx0 = max(0, min(W - bw, x0 + dx))
    sy0 = max(0, min(H - bh, y0 + dy))
    arr[y0:y1, x0:x1] = arr[sy0:sy0+bh, sx0:sx0+bw]
    return Image.fromarray(arr)


def place_badge(ax, letter, dark_bg=True):
    """Uniform Nature/Adv. Mater. lowercase bold panel label at exact top-left."""
    if dark_bg:
        ax.text(0.012, 0.975, letter, transform=ax.transAxes,
                ha="left", va="top", fontsize=12.5, fontweight="bold", color="#111111",
                bbox=dict(boxstyle="square,pad=0.22", facecolor="white", edgecolor="none", alpha=0.94),
                zorder=15)
    else:
        ax.text(0.015, 0.985, letter, transform=ax.transAxes,
                ha="left", va="top", fontsize=13.0, fontweight="bold", color="#111111", zorder=15)


def place_tag(ax, text, xy, ha="right", va="top", dark_bg=True, fontsize=8.8):
    if dark_bg:
        ax.text(xy[0], xy[1], text, transform=ax.transAxes,
                ha=ha, va=va, fontsize=fontsize, fontweight="bold", color="#111111",
                bbox=dict(boxstyle="round,pad=0.20", facecolor="white", edgecolor="none", alpha=0.88),
                zorder=14)
    else:
        ax.text(xy[0], xy[1], text, transform=ax.transAxes,
                ha=ha, va=va, fontsize=fontsize, color="#2D3748", zorder=14)


def layout_two_rows(row1_imgs, row2_imgs, fig_w=13.6, gap_x=0.14, gap_y=0.22, margin=0.12):
    """Compute exact equal-height axis boxes [left, bottom, w, h] in figure fraction so all rows are 100% flush."""
    usable_w = fig_w - 2 * margin
    ar1 = [im.width / im.height for im in row1_imgs]
    ar2 = [im.width / im.height for im in row2_imgs]
    h1 = (usable_w - gap_x * (len(ar1) - 1)) / sum(ar1)
    h2 = (usable_w - gap_x * (len(ar2) - 1)) / sum(ar2)
    fig_h = 2 * margin + h1 + gap_y + h2

    def row_boxes(ars, h_in, y_bottom_in):
        boxes = []
        x = margin
        for ar in ars:
            w_in = ar * h_in
            boxes.append([x / fig_w, y_bottom_in / fig_h, w_in / fig_w, h_in / fig_h])
            x += w_in + gap_x
        return boxes

    boxes_r2 = row_boxes(ar2, h2, margin)
    boxes_r1 = row_boxes(ar1, h1, margin + h2 + gap_y)
    return fig_w, fig_h, boxes_r1, boxes_r2


# =============================================================================
# FIGURE 2: Anisotropy & Inelastic Lorenz Number Experimental Collage
# Layout: Row 1 = panoramic SEM (a, full width); Row 2 = 3 equal-height curves (b, c, d)
# =============================================================================
def build_fig2():
    # a: Deng 2018 Sci. Adv. [38] p.3 Fig. 2E-F (perpendicular vs parallel fracture SEM, preserve 50 um bottom bars)
    im_a = crop_pdf("BST_2018_10.1126_sciadv.aar5606.pdf", 3, (0.510, 0.340, 0.942, 0.446), dpi=480)
    # Cleanly erase original 'E' (top-left of left half) and 'F' (top-left of right half) with adjacent SEM texture
    im_a = mask_rect_blend_from_neighbor(im_a, (0.002, 0.002, 0.062, 0.140), shift_xy=(0.065, 0.0))
    im_a = mask_rect_blend_from_neighbor(im_a, (0.502, 0.002, 0.556, 0.140), shift_xy=(0.060, 0.0))

    # b: Deng 2018 Sci. Adv. [38] p.5 Fig. 5D (co-directional vs cross-directional apparent ZT)
    im_b = crop_pdf("BST_2018_10.1126_sciadv.aar5606.pdf", 5, (0.281, 0.223, 0.486, 0.376), dpi=480)
    # Erase original bold 'D' in top-left with pure white
    im_b = mask_rect_local(im_b, (0.0, 0.0, 0.095, 0.105), solid_rgb=(255, 255, 255))

    # c: Candolfi 2025 Nat. Commun. [39] p.4 Fig. 2a (14 T separation + Debye-Callaway fit)
    im_c = crop_pdf("BST_2025_10.1038_s41467-025-66578-y.pdf", 4, (0.064, 0.056, 0.504, 0.286), dpi=480)
    # Erase original 'a' in top-left with pure white
    im_c = mask_rect_local(im_c, (0.0, 0.0, 0.115, 0.095), solid_rgb=(255, 255, 255))

    # d: Candolfi 2025 Nat. Commun. [39] p.5 Fig. 4a (anomalous room-T Lorenz number L(T))
    im_d = crop_pdf("BST_2025_10.1038_s41467-025-66578-y.pdf", 5, (0.228, 0.056, 0.775, 0.346), dpi=480)
    # Erase original 'a' in top-left with pure white without touching '3.0' tick
    im_d = mask_rect_local(im_d, (0.0, 0.0, 0.068, 0.095), solid_rgb=(255, 255, 255))

    fw, fh, br1, br2 = layout_two_rows([im_a], [im_b, im_c, im_d], fig_w=13.6, gap_x=0.16, gap_y=0.22, margin=0.10)
    fig = plt.figure(figsize=(fw, fh), facecolor="white")

    ax_a = fig.add_axes(br1[0])
    ax_a.imshow(np.asarray(im_a), interpolation="lanczos")
    ax_a.axis("off")
    place_badge(ax_a, "a", dark_bg=True)
    place_tag(ax_a, r"$\perp$ pressing axis (basal plane)", (0.485, 0.965), ha="right", va="top", dark_bg=True, fontsize=9.0)
    place_tag(ax_a, r"$\parallel$ pressing axis (cross-plane)", (0.988, 0.965), ha="right", va="top", dark_bg=True, fontsize=9.0)

    for box, im, ltr in zip(br2, [im_b, im_c, im_d], ["b", "c", "d"]):
        ax = fig.add_axes(box)
        ax.imshow(np.asarray(im), interpolation="lanczos")
        ax.axis("off")
        place_badge(ax, ltr, dark_bg=False)

    stem = "Fig2_Anisotropy_and_Lorenz_Experimental_EN"
    fig.savefig(OUT_DIR / f"{stem}.png", dpi=600)
    fig.savefig(OUT_DIR / f"{stem}.pdf")
    plt.close(fig)
    print(f"Saved {stem} ({fw:.2f}x{fh:.2f} in; ar={[round(x.width/x.height,2) for x in [im_a,im_b,im_c,im_d]]})")


# =============================================================================
# FIGURE 4: Multiscale Phonon-Scattering Microstructure Collage (2x2 Dynamic Flush)
# Row 1: (a) Poudel 2008 nanograins + (b) Tan 2024 semi-coherent Sb2Si2Te6 interface
# Row 2: (c) Jin 2024 CsPbI3 dislocation array & GPA + (d) H. Qin 2022 QL nanotwin HAADF
# =============================================================================
def build_fig4():
    # a: Poudel 2008 Science [11] p.3 Fig. 3A-B (tight inside edges, erase original 'A' and 'B')
    im_a = crop_pdf("BST_2008_10.1126_science.1156446.pdf", 3, (0.072, 0.478, 0.638, 0.643), dpi=480)
    im_a = mask_rect_blend_from_neighbor(im_a, (0.004, 0.010, 0.052, 0.125), shift_xy=(0.055, 0.0))
    im_a = mask_rect_blend_from_neighbor(im_a, (0.506, 0.010, 0.548, 0.125), shift_xy=(0.055, 0.0))

    # b: Tan 2024 Adv. Sci. [84] p.4 Fig. 2d (trim inside purple dashed frame & ABOVE (e)(f)(g)(h), erase '(d)')
    im_b = crop_pdf("BST_2024_10.1002_advs.202400870.pdf", 4, (0.290, 0.256, 0.476, 0.382), dpi=500)
    im_b = mask_rect_blend_from_neighbor(im_b, (0.0, 0.0, 0.165, 0.145), shift_xy=(0.0, 0.16))

    # c: Jin 2024 ACS Nano [25] p.9 Fig. 6b-c (strictly inside panels b+c, zero orange bottom line, full GPA bar & FFT)
    im_c = crop_pdf("BST_2024_10.1021_acsnano.4c03926.pdf", 9, (0.378, 0.089, 0.873, 0.2618), dpi=480)
    # Erase original 'b' (top-left) and 'c' (top-middle) cleanly using local dark TEM texture
    im_c = mask_rect_blend_from_neighbor(im_c, (0.002, 0.002, 0.048, 0.082), shift_xy=(0.052, 0.0))
    im_c = mask_rect_blend_from_neighbor(im_c, (0.502, 0.002, 0.556, 0.088), shift_xy=(0.058, 0.0))

    # d: H. Qin 2022 Adv. Sci. [57] p.5 Fig. 3f-g (atomic-res QL nanotwins, erase '(f)' and '(g)')
    im_d = crop_pdf("BST_2022_10.1002_advs.202200432.pdf", 5, (0.088, 0.506, 0.484, 0.654), dpi=480)
    im_d = mask_rect_local(im_d, (0.0, 0.0, 0.075, 0.135), solid_rgb=(255, 255, 255))
    im_d = mask_rect_blend_from_neighbor(im_d, (0.195, 0.002, 0.270, 0.120), shift_xy=(0.08, 0.0))

    fw, fh, br1, br2 = layout_two_rows([im_a, im_b], [im_c, im_d], fig_w=13.6, gap_x=0.14, gap_y=0.16, margin=0.10)
    fig = plt.figure(figsize=(fw, fh), facecolor="white")

    panels = [
        (br1[0], im_a, "a", "Nanograins & grain boundaries [11]", True),
        (br1[1], im_b, "b", r"Semi-coherent $\mathrm{Sb_2Si_2Te_6}$ [84]", True),
        (br2[0], im_c, "c", r"$\mathrm{CsPbI_3}$ dislocations & GPA [25]", True),
        (br2[1], im_d, "d", "Coherent QL nanotwins [57]", True),
    ]
    for box, im, ltr, tag, dark in panels:
        ax = fig.add_axes(box)
        ax.imshow(np.asarray(im), interpolation="lanczos")
        ax.axis("off")
        place_badge(ax, ltr, dark_bg=dark)
        place_tag(ax, tag, (0.988, 0.968), ha="right", va="top", dark_bg=True, fontsize=8.4)

    stem = "Fig4_Multiscale_Microstructure_Experimental_EN"
    fig.savefig(OUT_DIR / f"{stem}.png", dpi=600)
    fig.savefig(OUT_DIR / f"{stem}.pdf")
    plt.close(fig)
    print(f"Saved {stem} ({fw:.2f}x{fh:.2f} in; ar={[round(x.width/x.height,2) for x in [im_a,im_b,im_c,im_d]]})")


# =============================================================================
# FIGURE 6 Top-Row Clean Photographic Assets (equal-height 3-panel top row!)
# =============================================================================
def crop_fig6_top_assets():
    # a: Qiu 2019 EES [33] p.9 Fig. 9a-b (0.2x0.2 mm2 ZM vs SLM dicing, erase internal '(a)' and '(b)')
    im_6a = crop_pdf("BST_2019_10.1039_c9ee02044f.pdf", 9, (0.522, 0.064, 0.785, 0.135), dpi=500)
    im_6a = mask_rect_blend_from_neighbor(im_6a, (0.002, 0.005, 0.085, 0.240), shift_xy=(0.09, 0.0))
    im_6a = mask_rect_blend_from_neighbor(im_6a, (0.502, 0.005, 0.592, 0.240), shift_xy=(0.09, 0.0))
    im_6a.save(CROP_DIR / "fig6_top_a_dicing.png")

    # b: Qiu 2019 EES [33] p.10 Fig. 10a (Macro 4x4 cm2 & micro 4x4 mm2 SLM modules on ruler, tight borderless)
    im_6b = crop_pdf("BST_2019_10.1039_c9ee02044f.pdf", 10, (0.109, 0.066, 0.275, 0.174), dpi=500)
    im_6b.save(CROP_DIR / "fig6_top_b_slm_module.png")

    # c: Zhou 2025 Nat. Commun. [31] p.7 Fig. 4a FULL embedded module photograph (xref=424, native 1.61:1!)
    im_6c = extract_pdf_xref("BST_2025_10.1038_s41467-025-62611-2.pdf", 424)
    # Trim 2px clean border
    w, h = im_6c.size
    im_6c = im_6c.crop((2, 2, w - 2, h - 2))
    im_6c.save(CROP_DIR / "fig6_top_c_zhou_module.png")

    print("Saved Fig 6 top assets:", [(p.name, Image.open(p).size, round(Image.open(p).size[0]/Image.open(p).size[1], 2))
                                      for p in sorted(CROP_DIR.glob("fig6_top_*.png"))])


if __name__ == "__main__":
    build_fig2()
    build_fig4()
    crop_fig6_top_assets()
    print("ALL CLASS B ENGLISH COLLAGES & FIG 6 ASSETS READY!")
