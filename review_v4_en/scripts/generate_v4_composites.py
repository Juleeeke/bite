#!/usr/bin/env python3
"""
Rebuild the 2 publication hybrid raster/vector composite figures (Fig 3 & Fig 5)
at strict APR / EES standards:
- ZERO white plaster boxes inside ANY micrograph or photograph!
- Dedicated crisp white header strips placed ABOVE every image frame carrying
  panel letter + short title + reference number.
- Fig 3b trimmed cleanly inside the purple dashed corner with '20 nm' 100% intact.
- Fig 3c trimmed cleanly on left border with 'nanoinclusion' 100% intact.
- Fig 3d trimmed cleanly at top margin with 'Te1', QL model, and nanotwins 100% intact.
- Fig 5a–c photographs 100% intact with dedicated header strips above each frame.
- Fig 5d–e unified to global low-saturation palette, inward ticks, and zero label-line overlaps.
- Embedded raster layer compressed at 300 DPI + JPEG quality=92 so total PDF stays well < 10 MB.
"""
import io
import json
from pathlib import Path
import fitz
import numpy as np
import pandas as pd
from PIL import Image
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "stixsans",
    "axes.linewidth": 0.85,
    "axes.edgecolor": "#2D3748",
    "axes.labelcolor": "#1A202C",
    "xtick.color": "#2D3748",
    "ytick.color": "#2D3748",
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "xtick.major.size": 3.5,
    "ytick.major.size": 3.5,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.7,
    "ytick.labelsize": 7.7,
    "legend.fontsize": 6.8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

C_NAVY  = "#1B365D"
C_BLUE  = "#2B6CB0"
C_TEAL  = "#2C7A7B"
C_TERRA = "#C05621"
C_OCHRE = "#B7791F"
C_CHAR  = "#2D3748"
C_GRAY  = "#4A5568"
BBOX_W  = dict(boxstyle="round,pad=0.16", facecolor="white", edgecolor="none", alpha=0.88)

PDF_DIR = Path("/Users/juleyau/code/综述/data/raw/pdfs")
ROOT    = Path("/Users/juleyau/code/综述/review_v4_en")
DATA    = ROOT / "data"
OUT     = ROOT / "figures_v4_en"
OUT.mkdir(parents=True, exist_ok=True)

REMAP = {int(k): v for k, v in json.loads((DATA / "v4_ref_remap.json").read_text(encoding="utf-8")).items()}
def R(old_num: int) -> int:
    return REMAP[old_num]


def crop_pdf(fname: str, page_1idx: int, rect_frac, dpi: int = 340) -> Image.Image:
    doc = fitz.open(PDF_DIR / fname)
    p = doc[page_1idx - 1]
    r = p.rect
    clip = fitz.Rect(r.width * rect_frac[0], r.height * rect_frac[1],
                     r.width * rect_frac[2], r.height * rect_frac[3])
    pix = p.get_pixmap(dpi=dpi, clip=clip, alpha=False)
    return Image.frombytes("RGB", [pix.width, pix.height], pix.samples)


def extract_pdf_xref(fname: str, xref: int) -> Image.Image:
    doc = fitz.open(PDF_DIR / fname)
    base = doc.extract_image(xref)
    return Image.open(io.BytesIO(base["image"])).convert("RGB")


def save_hybrid_pdf_and_png(fig_w_in: float, fig_h_in: float, placements, overlay_fn, out_stem: str):
    """
    Build clean 300-DPI JPEG-92 raster image placements + crisp vector overlay PDF (via PyMuPDF)
    and a high-res PNG preview.
    """
    # 1. Render vector overlay onto transparent figure
    fig = plt.figure(figsize=(fig_w_in, fig_h_in), facecolor="none")
    overlay_fn(fig)
    buf_ov = io.BytesIO()
    fig.savefig(buf_ov, format="pdf", transparent=True)
    plt.close(fig)
    ov_doc = fitz.open(stream=buf_ov.getvalue(), filetype="pdf")

    # 2. Assemble final PDF page with JPEG-92 images (300 DPI cap) underneath vector overlay
    W_pt, H_pt = fig_w_in * 72.0, fig_h_in * 72.0
    out_doc = fitz.open()
    page = out_doc.new_page(width=W_pt, height=H_pt)
    page.draw_rect(fitz.Rect(0, 0, W_pt, H_pt), color=None, fill=(1, 1, 1))

    for im, box in placements:
        bx, by, bw, bh = box
        # Convert Matplotlib normalized [x, y_bot, w, h] -> PyMuPDF top-down Rect
        x0 = bx * W_pt
        x1 = (bx + bw) * W_pt
        y0 = (1.0 - by - bh) * H_pt
        y1 = (1.0 - by) * H_pt

        # Target 300 DPI pixel size for compact PDF
        tgt_w = max(120, int(round((bw * fig_w_in) * 300)))
        tgt_h = max(120, int(round((bh * fig_h_in) * 300)))
        im_r = im.convert("RGB")
        if im_r.width > tgt_w * 1.15 or im_r.height > tgt_h * 1.15:
            im_r = im_r.resize((tgt_w, tgt_h), Image.Resampling.LANCZOS)
        jbuf = io.BytesIO()
        im_r.save(jbuf, format="JPEG", quality=92, optimize=True)
        page.insert_image(fitz.Rect(x0, y0, x1, y1), stream=jbuf.getvalue(), keep_proportion=False)

    # Stamp pure-vector overlay on top
    page.show_pdf_page(fitz.Rect(0, 0, W_pt, H_pt), ov_doc, 0)

    pdf_path = OUT / f"{out_stem}.pdf"
    out_doc.save(pdf_path, garbage=4, deflate=True)

    # Render crisp 260-DPI PNG preview directly from assembled PDF
    pix = out_doc[0].get_pixmap(dpi=260, alpha=False)
    png_path = OUT / f"{out_stem}.png"
    pix.save(png_path)
    out_doc.close()
    print(f"Saved {out_stem}: PDF={pdf_path.stat().st_size/1024:.0f} KB, PNG={png_path.stat().st_size/1024:.0f} KB")


def draw_header_strip(fig, box, letter: str, title: str, hdr_h: float):
    """Draw a clean dedicated white header strip ABOVE an image box + subtle hairline frame."""
    bx, by, bw, bh = box
    # Subtle 0.6 pt frame around the image itself (zero intrusion inside image!)
    ax_fr = fig.add_axes([bx, by, bw, bh])
    ax_fr.set_xlim(0, 1); ax_fr.set_ylim(0, 1)
    for sp in ax_fr.spines.values():
        sp.set_edgecolor("#94A3B8")
        sp.set_linewidth(0.6)
    ax_fr.set_xticks([]); ax_fr.set_yticks([])
    ax_fr.patch.set_alpha(0.0)

    # Dedicated header bar directly above image
    ax_h = fig.add_axes([bx, by + bh, bw, hdr_h])
    ax_h.set_xlim(0, 1); ax_h.set_ylim(0, 1)
    ax_h.axis("off")
    ax_h.text(0.002, 0.42, letter, transform=ax_h.transAxes, fontsize=10.8, fontweight="bold",
              color="#111111", ha="left", va="center")
    # Small horizontal offset proportional to panel width so spacing looks uniform
    x_off = 0.032 / max(bw, 0.18)
    ax_h.text(min(x_off, 0.14), 0.42, title, transform=ax_h.transAxes, fontsize=7.9,
              fontweight="bold", color=C_NAVY, ha="left", va="center")


# =============================================================================
# FIGURE 3: Multiscale Phonon-Scattering Microstructures (ZERO White Plasters!)
# =============================================================================
def build_fig3():
    # Surgical edge-trimmed source crops preserving 100% of every scale bar & label!
    # a: Poudel 2008 Science p.3 Fig. 3A-B (clean untouched TEM + HR-TEM)
    im_a = crop_pdf("BST_2008_10.1126_science.1156446.pdf", 3, (0.073, 0.480, 0.636, 0.641), dpi=340)
    # b: Tan 2024 Adv. Sci. p.4 Fig. 2d — left trimmed past '(d)' & purple dashed corner, '20 nm' 100% intact!
    im_b = crop_pdf("BST_2024_10.1002_advs.202400870.pdf", 4, (0.324, 0.2555, 0.4715, 0.3785), dpi=360)
    # c: Jin 2024 ACS Nano p.9 Fig. 6b-c — left trimmed cleanly inside orange border, 'nanoinclusion' & 'CsPbI3' 100% intact!
    im_c = crop_pdf("BST_2024_10.1021_acsnano.4c03926.pdf", 9, (0.3792, 0.092, 0.871, 0.2602), dpi=340)
    # d: H. Qin 2022 Adv. Sci. p.5 Fig. 3f-g — top trimmed past '(f)/(g)', 'Te1' & QL model & nanotwins 100% intact!
    im_d = crop_pdf("BST_2022_10.1002_advs.202200432.pdf", 5, (0.083, 0.517, 0.483, 0.652), dpi=340)

    fig_w = 10.6
    margin_x = 0.10
    gap_x = 0.14
    hdr_in = 0.25
    gap_row = 0.14
    margin_y = 0.08
    usable_w = fig_w - 2 * margin_x

    ar1 = [im_a.width / im_a.height, im_b.width / im_b.height]
    ar2 = [im_c.width / im_c.height, im_d.width / im_d.height]
    h1 = (usable_w - gap_x) / sum(ar1)
    h2 = (usable_w - gap_x) / sum(ar2)
    fig_h = 2 * margin_y + h1 + h2 + 2 * hdr_in + gap_row

    def row_boxes(ars, h_in, y_bot_in):
        out, x = [], margin_x
        for ar in ars:
            w_in = ar * h_in
            out.append([x / fig_w, y_bot_in / fig_h, w_in / fig_w, h_in / fig_h])
            x += w_in + gap_x
        return out

    br2 = row_boxes(ar2, h2, margin_y)
    br1 = row_boxes(ar1, h1, margin_y + h2 + hdr_in + gap_row)
    hdr_f = hdr_in / fig_h

    placements = [(im_a, br1[0]), (im_b, br1[1]), (im_c, br2[0]), (im_d, br2[1])]

    def overlay(fig):
        draw_header_strip(fig, br1[0], "a", f"Nanograins & HR-TEM grain boundaries (Poudel 2008 [{R(11)}])", hdr_f)
        draw_header_strip(fig, br1[1], "b", rf"Semi-coherent $\mathrm{{Sb_2Si_2Te_6}}$ (Tan 2024 [{R(84)}])", hdr_f)
        draw_header_strip(fig, br2[0], "c", rf"$\mathrm{{CsPbI_3}}$ nanoinclusions, dislocations & GPA $\varepsilon_{{xx}}$ (Jin 2024 [{R(25)}])", hdr_f)
        draw_header_strip(fig, br2[1], "d", f"Coherent QL nanotwins (H. Qin 2022 [{R(57)}])", hdr_f)

    save_hybrid_pdf_and_png(fig_w, fig_h, placements, overlay, "Fig3_Microstructure_Scattering_Composite_v4")


# =============================================================================
# FIGURE 5: Scalable Manufacturing, Dicing Resilience, Mechanics & Cooling Panorama
# =============================================================================
def build_fig5():
    # Clean untouched source photographs (NO white cutouts inside frames!)
    im_a = crop_pdf("BST_2019_10.1039_c9ee02044f.pdf", 9, (0.523, 0.066, 0.784, 0.134), dpi=360)
    im_b = crop_pdf("BST_2019_10.1039_c9ee02044f.pdf", 10, (0.111, 0.068, 0.274, 0.173), dpi=360)
    im_c = extract_pdf_xref("BST_2025_10.1038_s41467-025-62611-2.pdf", 424)
    im_c = im_c.crop((3, 3, im_c.width - 3, im_c.height - 3))

    fig_w, fig_h = 10.6, 6.55
    margin_x_in = 0.56
    gap_x_in = 0.16
    usable_w_in = fig_w - 2 * margin_x_in
    ars = [im_a.width / im_a.height, im_b.width / im_b.height, im_c.width / im_c.height]
    top_h_in = (usable_w_in - 2 * gap_x_in) / sum(ars)
    hdr_in = 0.24
    y_top_img_in = fig_h - 0.10 - hdr_in - top_h_in

    top_boxes = []
    cx = margin_x_in
    for ar in ars:
        w_in = ar * top_h_in
        top_boxes.append([cx / fig_w, y_top_img_in / fig_h, w_in / fig_w, top_h_in / fig_h])
        cx += w_in + gap_x_in
    hdr_f = hdr_in / fig_h

    placements = [(im_a, top_boxes[0]), (im_b, top_boxes[1]), (im_c, top_boxes[2])]
    df_cool = pd.read_csv(DATA / "v4_cooling_devices.csv")
    y_bot_top = y_top_img_in / fig_h

    def overlay(fig):
        # Clean dedicated white header strips ABOVE all three photographs!
        draw_header_strip(fig, top_boxes[0], "a", f"0.2×0.2 mm² dicing: ZM (chipped) vs. SLM (intact) [{R(33)}]", hdr_f)
        draw_header_strip(fig, top_boxes[1], "b", f"Macro & micro SLM [{R(33)}]", hdr_f)
        draw_header_strip(fig, top_boxes[2], "c", f"127-pair SG-RM [{R(31)}]", hdr_f)

        # --- Panel d: Mechanical Strength vs Representative zT_max ---
        ax_d = fig.add_axes([0.072, 0.10, 0.405, y_bot_top - 0.185])
        ax_d.spines["top"].set_visible(False)
        ax_d.spines["right"].set_visible(False)
        ax_d.tick_params(direction="in")
        ax_d.grid(True, linestyle="--", linewidth=0.5, color="#CBD5E0", alpha=0.45, zorder=0)
        ax_d.text(-0.14, 1.09, "d", transform=ax_d.transAxes, fontsize=11.5, fontweight="bold", color="#111111", va="top")

        names_r  = ["Commercial\nZM", "SLM 3D\nprinting", "TIFS\nflash", "BM/MS–\nSPS", "A-HF hot\nforging"]
        comp_mpa = [37, 91, 130, 188, 224]
        flex_mpa = [35, 50, 85, 58, 140]
        zt_vals  = [1.05, 1.10, 1.15, 1.51, 1.50]
        xr = np.arange(len(names_r))

        ax_d.bar(xr - 0.18, comp_mpa, 0.34, color=C_NAVY, alpha=0.88, label="Compressive strength (MPa)", zorder=3)
        ax_d.bar(xr + 0.18, flex_mpa, 0.34, color=C_TEAL, alpha=0.86, label="Flexural / bending strength (MPa)", zorder=3)
        for i, (cv, fv) in enumerate(zip(comp_mpa, flex_mpa)):
            ax_d.text(i - 0.18, cv + 4, str(cv), ha="center", va="bottom", fontsize=6.9, fontweight="bold", color=C_NAVY)
            ax_d.text(i + 0.18, fv + 4, str(fv), ha="center", va="bottom", fontsize=6.9, fontweight="bold", color=C_TEAL)

        ax_d2 = ax_d.twinx()
        ax_d2.spines["top"].set_visible(False)
        ax_d2.spines["right"].set_color(C_TERRA)
        ax_d2.plot(xr, zt_vals, "-o", color=C_TERRA, lw=1.65, ms=6.0, markeredgecolor="white",
                   markeredgewidth=0.7, label=r"Representative $zT_{\max}$", zorder=5)
        ax_d2.set_ylim(0.80, 1.78)
        ax_d2.set_ylabel(r"Representative $zT_{\max}$", color=C_TERRA, fontsize=8.4)
        ax_d2.tick_params(axis="y", colors=C_TERRA, labelsize=7.7, direction="in")

        ax_d.set_xticks(xr)
        ax_d.set_xticklabels(names_r, fontsize=7.5)
        ax_d.set_ylim(0, 265)
        ax_d.set_ylabel("Mechanical strength (MPa)")
        ax_d.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#CBD5E0", fontsize=6.6)

        # --- Panel e: Verified Single-Stage Peltier Cooling dT_max vs T_h (ZERO line collisions!) ---
        ax_e = fig.add_axes([0.575, 0.10, 0.395, y_bot_top - 0.185])
        ax_e.spines["top"].set_visible(False)
        ax_e.spines["right"].set_visible(False)
        ax_e.tick_params(direction="in")
        ax_e.grid(True, linestyle="--", linewidth=0.5, color="#CBD5E0", alpha=0.45, zorder=0)
        ax_e.text(-0.14, 1.09, "e", transform=ax_e.transAxes, fontsize=11.5, fontweight="bold", color="#111111", va="top")

        near = df_cool[df_cool["T_h"] <= 305]
        elev = df_cool[df_cool["T_h"] > 305]
        ax_e.scatter(near["T_h"], near["dT_max"], s=56, c=C_NAVY, marker="o", edgecolors="white", lw=0.6,
                     label=r"Near-RT $T_{\mathrm{h}} = 298\text{–}303\;\mathrm{K}$", zorder=4)
        ax_e.scatter(elev["T_h"], elev["dT_max"], s=60, c=C_TERRA, marker="D", edgecolors="white", lw=0.6,
                     label=r"Elevated $T_{\mathrm{h}} = 323\text{–}348\;\mathrm{K}$", zorder=4)

        zh = df_cool[df_cool["study"].str.contains("Zhuang")].sort_values("T_h")
        ax_e.plot(zh["T_h"], zh["dT_max"], "-", color=C_TERRA, lw=1.45, zorder=3)
        jn = df_cool[df_cool["study"].str.contains("Jin")].sort_values("T_h")
        ax_e.plot(jn["T_h"], jn["dT_max"], "--", color=C_TEAL, lw=1.25, zorder=3)

        # Clean non-overlapping annotations (Li 2026 / Liu 2025 lifted cleanly ABOVE the teal line!)
        cool_ann = [
            (300, 81.0, f"S. I. Kim 2015 [{R(16)}] (81 K @ 300 K)",              (304.5, 83.2), C_NAVY,  True),
            (348, 89.3, f"Zhuang 2024 [{R(10)}] microcooler\n(69.6→79.3→89.3 K)", (315.5, 88.0), C_TERRA, True),
            (303, 70.1, f"Li 2026 [{R(123)}]\nLiu 2025 [{R(145)}] (~70 K)",            (300.0, 76.2), C_BLUE,  False),
            (347, 81.0, f"Jin 2024 [{R(25)}] 7-pair\n(64→81 K)",                  (336.5, 70.2), C_TEAL,  False),
            (300, 61.8, f"Qiu 2019 [{R(33)}]: micro-SLM 61.8 K,\nZM 63.1 K, macro-SLM 64.8 K", (308.0, 58.6), C_GRAY, False),
        ]
        for x, y, txt, xyt, col, is_b in cool_ann:
            ax_e.annotate(txt, xy=(x, y), xytext=xyt, fontsize=6.4, color=col,
                          fontweight="bold" if is_b else "normal", bbox=BBOX_W,
                          arrowprops=dict(arrowstyle="->", color=col, lw=0.8, shrinkA=1, shrinkB=3),
                          zorder=6)

        ax_e.set_xlim(294, 354)
        ax_e.set_ylim(55.5, 94.5)
        ax_e.set_xlabel(r"Hot-side temperature, $T_{\mathrm{h}}$ (K)")
        ax_e.set_ylabel(r"Single-stage cooling drop, $\Delta T_{\max}$ (K)")
        ax_e.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#CBD5E0", fontsize=6.6)

    save_hybrid_pdf_and_png(fig_w, fig_h, placements, overlay, "Fig5_Manufacturing_Mechanics_Composite_v4")


if __name__ == "__main__":
    build_fig3()
    build_fig5()
    print("BOTH CLEAN HEADER-STRIP COMPOSITES READY!")
