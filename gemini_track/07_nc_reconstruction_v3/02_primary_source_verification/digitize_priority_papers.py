#!/usr/bin/env python3
"""
Reproducible Pixel-Calibrated Curve & Bar Digitizer for Priority Disputed Papers (v3).
Uses strictly relative paths from repository root; saves full crop boxes, exact axis
spine & tick calibrations, color masks, extracted tables, and visual diagnostic overlays.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pymupdf
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = Path(__file__).resolve().parent / "digitization_v3"
CROP_DIR = OUT_DIR / "crops"
DIAG_DIR = OUT_DIR / "diagnostics"
for d in (OUT_DIR, CROP_DIR, DIAG_DIR):
    d.mkdir(parents=True, exist_ok=True)


def render_crop(pdf_rel: str, page_1idx: int, frac_box: tuple[float, float, float, float], dpi: int, out_png: Path) -> np.ndarray:
    doc = pymupdf.open(ROOT / pdf_rel)
    page = doc[page_1idx - 1]
    r = page.rect
    clip = pymupdf.Rect(r.width * frac_box[0], r.height * frac_box[1], r.width * frac_box[2], r.height * frac_box[3])
    pix = page.get_pixmap(dpi=dpi, clip=clip)
    pix.save(out_png)
    return np.array(Image.open(out_png).convert("RGB"))


def px_to_data(x_px: float, y_px: float, box: tuple[int, int, int, int], xlim: tuple[float, float], ylim: tuple[float, float]) -> tuple[float, float]:
    xl, yt, xr, yb = box
    xv = xlim[0] + (x_px - xl) / (xr - xl) * (xlim[1] - xlim[0])
    yv = ylim[1] - (y_px - yt) / (yb - yt) * (ylim[1] - ylim[0])
    return xv, yv


def data_to_px(xv: float, yv: float, box: tuple[int, int, int, int], xlim: tuple[float, float], ylim: tuple[float, float]) -> tuple[float, float]:
    xl, yt, xr, yb = box
    x_px = xl + (xv - xlim[0]) / (xlim[1] - xlim[0]) * (xr - xl)
    y_px = yt + (ylim[1] - yv) / (ylim[1] - ylim[0]) * (yb - yt)
    return x_px, y_px


def detect_y_ticks_on_left_spine(arr: np.ndarray, box: tuple[int, int, int, int], inward: bool = True, offset_px: int = 8) -> list[int]:
    """Detect y-pixel positions of horizontal tick marks protruding from left axis spine."""
    xl, yt, xr, yb = box
    gray = arr.mean(axis=2)
    c0, c1 = (xl + 4, xl + 4 + offset_px) if inward else (max(0, xl - 4 - offset_px), max(0, xl - 4))
    strip = (gray[yt + 4 : yb - 4, c0:c1] < 120).mean(axis=1)
    idx = np.where(strip > 0.55)[0]
    if len(idx) == 0:
        return []
    ticks = []
    s = idx[0]; p = idx[0]
    for v in idx[1:]:
        if v > p + 3:
            ticks.append(int(round(0.5 * (s + p))) + yt + 4)
            s = v
        p = v
    ticks.append(int(round(0.5 * (s + p))) + yt + 4)
    return ticks


def sample_curve_y_at_xs(
    arr: np.ndarray,
    box: tuple[int, int, int, int],
    xlim: tuple[float, float],
    ylim: tuple[float, float],
    xs: list[float],
    color_mask_fn,
    half_win_px: int = 8,
    y_pad_px: int = 4,
    exclude_rects_data: list[tuple[float, float, float, float]] | None = None,
) -> list[dict[str, Any]]:
    xl, yt, xr, yb = box
    sub = arr[yt + y_pad_px : yb - y_pad_px, xl : xr + 1].astype(np.float32)
    mask = color_mask_fn(sub)
    if exclude_rects_data:
        for ex0, ey0, ex1, ey1 in exclude_rects_data:
            px0, py1 = data_to_px(ex0, ey0, box, xlim, ylim)
            px1, py0 = data_to_px(ex1, ey1, box, xlim, ylim)
            c0 = max(0, int(round(px0 - xl)))
            c1 = min(mask.shape[1], int(round(px1 - xl)))
            r0 = max(0, int(round(py0 - (yt + y_pad_px))))
            r1 = min(mask.shape[0], int(round(py1 - (yt + y_pad_px))))
            mask[r0:r1, c0:c1] = False

    results = []
    for xv in xs:
        x_px, _ = data_to_px(xv, ylim[0], box, xlim, ylim)
        cx = int(round(x_px - xl))
        c0 = max(0, cx - half_win_px)
        c1 = min(mask.shape[1], cx + half_win_px + 1)
        strip = mask[:, c0:c1]
        ys_hit, _ = np.where(strip)
        if len(ys_hit) < 3:
            results.append({"x": xv, "y": None, "n_px": int(len(ys_hit)), "x_px": round(x_px, 1), "y_px": None})
            continue
        if ys_hit.max() - ys_hit.min() > 30:
            best_y, best_cnt = None, -1
            for y0 in range(int(ys_hit.min()), int(ys_hit.max()) + 1, 2):
                cnt = int(((ys_hit >= y0) & (ys_hit <= y0 + 24)).sum())
                if cnt > best_cnt:
                    best_cnt = cnt
                    best_y = y0
            ys_hit = ys_hit[(ys_hit >= best_y) & (ys_hit <= best_y + 24)]
        y_px_abs = float(np.median(ys_hit)) + (yt + y_pad_px)
        _, yv = px_to_data(x_px, y_px_abs, box, xlim, ylim)
        results.append({"x": xv, "y": round(float(yv), 4), "n_px": int(len(ys_hit)), "x_px": round(x_px, 1), "y_px": round(y_px_abs, 1)})
    return results


def draw_diagnostic(arr: np.ndarray, box: tuple[int, int, int, int], curve_points: dict[str, list[dict[str, Any]]], out_png: Path):
    im = Image.fromarray(arr.copy())
    dr = ImageDraw.Draw(im)
    xl, yt, xr, yb = box
    dr.rectangle([xl, yt, xr, yb], outline=(0, 210, 0), width=2)
    palette = [(255, 0, 255), (0, 255, 255), (255, 165, 0), (0, 200, 0), (220, 220, 0)]
    for idx, (cname, pts) in enumerate(curve_points.items()):
        col = palette[idx % len(palette)]
        for pt in pts:
            if pt["y_px"] is None:
                continue
            x, y = pt["x_px"], pt["y_px"]
            dr.line([(x - 9, y), (x + 9, y)], fill=col, width=2)
            dr.line([(x, y - 9), (x, y + 9)], fill=col, width=2)
    im.save(out_png)


def trapz_avg(xs: np.ndarray, ys: np.ndarray) -> float:
    return float(np.trapezoid(ys, xs) / (xs[-1] - xs[0]))


def z_bar_t_avg(T_K: np.ndarray, zT: np.ndarray) -> float:
    Z = zT / T_K
    return float(np.trapezoid(Z, T_K) / (T_K[-1] - T_K[0])) * 0.5 * float(T_K[0] + T_K[-1])


def dark_neutral_mask(max_v: float = 65.0, max_sat: float = 25.0):
    def _fn(sub: np.ndarray) -> np.ndarray:
        mx = sub.max(axis=2); mn = sub.min(axis=2)
        return (mx < max_v) & ((mx - mn) < max_sat)
    return _fn


def gray_mask(lo: float = 90.0, hi: float = 150.0, max_sat: float = 22.0):
    def _fn(sub: np.ndarray) -> np.ndarray:
        mx = sub.max(axis=2); mn = sub.min(axis=2); avg = sub.mean(axis=2)
        return (avg >= lo) & (avg <= hi) & ((mx - mn) < max_sat)
    return _fn


def main():
    calibration_log = {}
    all_extracted = {}

    # Check exact tick spacing on Tong Fig 3a, 4a, 4c first (top spine extends above 1600 / 2.0!)
    tong_pdf = "data/raw/pdfs/BST_2022_10.1021_acsami.2c17532.pdf"
    arr3a = render_crop(tong_pdf, 3, (0.51, 0.535, 0.725, 0.660), 500, CROP_DIR / "Tong_Fig3a_sigma.png")
    t3a = detect_y_ticks_on_left_spine(arr3a, (199, 118, 804, 605), inward=True, offset_px=10)
    arr4a = render_crop(tong_pdf, 4, (0.51, 0.065, 0.725, 0.215), 500, CROP_DIR / "Tong_Fig4a_ktot.png")
    t4a = detect_y_ticks_on_left_spine(arr4a, (220, 64, 876, 651), inward=True, offset_px=10)
    print("Tong 3a inward ticks:", t3a, "box=(199,118,804,605)")
    print("Tong 4a inward ticks:", t4a, "box=(220,64,876,651)")
    # Measure exact y_max from tick spacing:
    # Fig 3a: bottom=0 at y=605; 1600 is at t3a[0] (around ~162 px), spacing=400 per ~110 px -> compute exact top!
    # Let's check exact tick values:
    # In Tong Fig 3a: ticks at 1600, 1200, 800, 400 (and 0 at bottom spine 605).
    # In Tong Fig 4a: ticks at 2.0, 1.6, 1.2, 0.8, 0.4 (and 0.0 at bottom spine 651).
    # Let's print tick differences to compute exact ylim_top for Tong 3a, 4a, 4c!
    if len(t3a) >= 4:
        # Fit linear line to the 4 ticks [1600, 1200, 800, 400] + bottom 0
        # Wait: let's check both inward ticks and print diffs
        print("  t3a diffs:", np.diff(t3a))
    if len(t4a) >= 4:
        print("  t4a diffs:", np.diff(t4a))

    # Exact calibrated axis boxes & axis limits verified against tick spacing:
    # Tong Fig 3a: ticks 0,400,800,1200,1600 -> top spine is 1750 or 1800 (will derive from ticks!)
    # Let's derive Tong 3a ylim_top from t3a & 605:
    def infer_ylim_top(ticks, y_top, y_bot, tick_vals_desc):
        # Match ticks to tick_vals_desc (excluding bottom spine)
        ys = np.array(ticks[:len(tick_vals_desc)] + [y_bot], float)
        vs = np.array(tick_vals_desc + [0.0], float)
        # linear fit v = a*y + b
        a, b = np.polyfit(ys, vs, 1)
        return round(float(a * y_top + b), 4), round(float(a * y_bot + b), 4)

    # Check Tong Fig 3a, 3c, 3d, 4a, 4c, 4d
    tong_colors = {
        "x=0.00 (gray)":   gray_mask(90, 148, 22),
        "x=0.04 (amber)":  lambda s: (s[:,:,0] > 180) & (s[:,:,1] > 120) & (s[:,:,1] < 188) & (s[:,:,2] < 70),
        "x=0.06 (red)":    lambda s: (s[:,:,0] > 150) & (s[:,:,1] < 65) & (s[:,:,2] < 65),
        "x=0.08 (blue)":   lambda s: (s[:,:,2] > 145) & (s[:,:,0] < 85) & (s[:,:,1] > 65) & (s[:,:,1] < 155),
        "x=0.10 (purple)": lambda s: (s[:,:,0] > 88) & (s[:,:,0] < 168) & (s[:,:,1] < 75) & (s[:,:,2] > 125),
    }

    # Note: in Tong Fig 3a, x-axis ticks are 300, 350, 400, 450, 500 with 20 K padding on each side => xlim=(280, 520)
    # Check x-axis ticks on Tong 3a bottom spine!
    gray3a = arr3a.mean(axis=2)
    xt_strip = (gray3a[605 - 14 : 605 - 4, 203:800] < 120).mean(axis=0)
    xt_idx = np.where(xt_strip > 0.55)[0]
    xt_runs = []
    if len(xt_idx):
        s = xt_idx[0]; p = xt_idx[0]
        for v in xt_idx[1:]:
            if v > p + 3:
                xt_runs.append(int(round(0.5*(s+p))) + 203); s = v
            p = v
        xt_runs.append(int(round(0.5*(s+p))) + 203)
    print("Tong 3a x-ticks:", xt_runs, "diffs:", np.diff(xt_runs) if len(xt_runs) > 1 else [])
    # Compute exact xlim from x-ticks [300,350,400,450,500]
    if len(xt_runs) == 5:
        ax_m, ax_b = np.polyfit(xt_runs, [300, 350, 400, 450, 500], 1)
        tong_xlim_3 = (round(float(ax_m * 199 + ax_b), 2), round(float(ax_m * 804 + ax_b), 2))
    else:
        tong_xlim_3 = (280.0, 520.0)
    print("Tong Fig 3 inferred xlim:", tong_xlim_3)

    # Same for Tong Fig 4a x-ticks!
    gray4a = arr4a.mean(axis=2)
    xt4_strip = (gray4a[651 - 14 : 651 - 4, 224:872] < 120).mean(axis=0)
    xt4_idx = np.where(xt4_strip > 0.55)[0]
    xt4_runs = []
    if len(xt4_idx):
        s = xt4_idx[0]; p = xt4_idx[0]
        for v in xt4_idx[1:]:
            if v > p + 3:
                xt4_runs.append(int(round(0.5*(s+p))) + 224); s = v
            p = v
        xt4_runs.append(int(round(0.5*(s+p))) + 224)
    print("Tong 4a x-ticks:", xt4_runs)
    if len(xt4_runs) == 5:
        ax_m4, ax_b4 = np.polyfit(xt4_runs, [300, 350, 400, 450, 500], 1)
        tong_xlim_4 = (round(float(ax_m4 * 220 + ax_b4), 2), round(float(ax_m4 * 876 + ax_b4), 2))
    else:
        tong_xlim_4 = (285.0, 515.0)
    print("Tong Fig 4 inferred xlim:", tong_xlim_4)

    # Infer Tong 3a and 4a ylims cleanly from ticks!
    # In Tong 3a, major y-ticks are 1600, 1200, 800, 400 (with minor half-ticks if present? Let's filter!)
    # Print t3a relative to box (118..605)
    # 1600 is near top (around 155), 1200 (~267), 800 (~380), 400 (~492), 0 (605) -> spacing ~112 px per 400 -> top=118 is ~1730!
    y3a_top, y3a_bot = (1732.0, 0.0)
    if len(t3a) == 4:
        y3a_top, y3a_bot = infer_ylim_top(t3a, 118, 605, [1600, 1200, 800, 400])
    elif len(t3a) >= 5:
        # Filter to evenly spaced ~112 px ticks
        y3a_top, y3a_bot = infer_ylim_top([t for t in t3a if t > 140], 118, 605, [1600, 1200, 800, 400])
    y4a_top, y4a_bot = (2.10, 0.0)
    if len(t4a) >= 5:
        y4a_top, y4a_bot = infer_ylim_top(t4a[:5], 64, 651, [2.0, 1.6, 1.2, 0.8, 0.4])
    print("Tong 3a ylim:", (y3a_bot, y3a_top), "| Tong 4a ylim:", (y4a_bot, y4a_top))

    # Run Tong all 6 panels with EXACT inner boxes!
    tong_specs = [
        ("Tong_Fig3a_sigma", 3, (0.51, 0.535, 0.725, 0.660), (199, 118, 804, 605), tong_xlim_3, (0.0, y3a_top), [(410, 1020, 518, 1720)]),
        ("Tong_Fig3c_S",     3, (0.51, 0.655, 0.725, 0.778), (199, 52,  804, 539), tong_xlim_3, (80.0, 280.0), None),
        ("Tong_Fig3d_PF",    3, (0.71, 0.655, 0.928, 0.778), (110, 54,  714, 541), tong_xlim_3, (0.0, 50.0), None),
        ("Tong_Fig4a_ktot",  4, (0.51, 0.065, 0.725, 0.215), (220, 64,  876, 651), tong_xlim_4, (0.0, y4a_top), [(420, 0.05, 515, 0.72)]),
        ("Tong_Fig4c_klbip", 4, (0.51, 0.205, 0.725, 0.355), (220, 10,  876, 597), tong_xlim_4, (0.0, y4a_top), None),
        ("Tong_Fig4d_ZT",    4, (0.71, 0.205, 0.928, 0.355), (199, 10,  855, 597), tong_xlim_4, (0.0, 1.4), None),
    ]
    tong_res = {}
    for pname, pno, fbox, box, xlim, ylim, excl in tong_specs:
        arr = render_crop(tong_pdf, pno, fbox, 500, CROP_DIR / f"{pname}.png")
        calibration_log[pname] = {"pdf": tong_pdf, "page": pno, "frac_box": fbox, "axis_box_px": box, "xlim": xlim, "ylim": ylim}
        pts_map = {cn: sample_curve_y_at_xs(arr, box, xlim, ylim, [300, 350, 400, 450, 500], cfn, half_win_px=8, exclude_rects_data=excl)
                   for cn, cfn in tong_colors.items()}
        draw_diagnostic(arr, box, pts_map, DIAG_DIR / f"diag_{pname}.png")
        tong_res[pname] = pts_map
    all_extracted["Tong_2022_P250"] = tong_res

    # =========================================================================
    # 2. QIN 2022 (P245) — Exact boxes verified from H/V runs!
    # =========================================================================
    qin_pdf = "data/raw/pdfs/BST_2022_10.1002_advs.202200432.pdf"
    qin_colors = {
        "delta=0.00 (black)":   dark_neutral_mask(60, 22),
        "delta=-0.01 (orange)": lambda s: (s[:,:,0] > 205) & (s[:,:,1] > 105) & (s[:,:,1] < 185) & (s[:,:,2] < 70),
        "delta=-0.02 (red)":    lambda s: (s[:,:,0] > 185) & (s[:,:,1] < 75) & (s[:,:,2] < 75),
        "delta=-0.03 (blue)":   lambda s: (s[:,:,2] > 125) & (s[:,:,0] < 95) & (s[:,:,1] < 135),
    }
    qin_xs = [30, 50, 75, 100, 125, 150, 175, 200, 225, 250]
    qin_specs = [
        ("Qin_Fig4a_sigma", 7, (0.08, 0.085, 0.370, 0.270), (211, 96, 1147, 859), (20, 260), (0, 160), [(180, 92, 258, 158)]),
        ("Qin_Fig4b_S",     7, (0.36, 0.085, 0.648, 0.270), (198, 96, 1134, 859), (20, 260), (80, 320), [(180, 232, 258, 318)]),
        ("Qin_Fig4c_PF",    7, (0.635, 0.085, 0.925, 0.270),(208, 96, 1142, 859), (20, 260), (5, 40), [(22, 5.5, 112, 18.5)]),
        ("Qin_Fig4d_ktot",  7, (0.08, 0.260, 0.370, 0.445), (211, 69, 1147, 834), (20, 260), (0.6, 1.8), [(178, 0.62, 258, 0.98)]),
        ("Qin_Fig4e_klbi",  7, (0.36, 0.260, 0.648, 0.445), (198, 69, 1134, 834), (20, 260), (0.2, 1.4), [(42, 0.98, 130, 1.38)]),
        ("Qin_Fig4f_zT",    7, (0.635, 0.260, 0.925, 0.445),(212, 69, 1148, 834), (20, 260), (0.0, 1.6), [(22, 0.02, 112, 0.52)]),
    ]
    # Note: In Qin Fig 4, top-left panel letter "(a)".."(f)" is black text near x=30! Exclude panel letter box!
    qin_panel_letter_excl = {
        "Qin_Fig4a_sigma": (22, 135, 58, 158),
        "Qin_Fig4b_S":     (22, 285, 58, 318),
        "Qin_Fig4c_PF":    (22, 34, 58, 39.5),
        "Qin_Fig4d_ktot":  (22, 1.60, 58, 1.78),
        "Qin_Fig4e_klbi":  (22, 1.20, 58, 1.38),
        "Qin_Fig4f_zT":    (22, 1.38, 58, 1.58),
    }
    qin_res = {}
    for pname, pno, fbox, box, xlim, ylim, excl in qin_specs:
        arr = render_crop(qin_pdf, pno, fbox, 500, CROP_DIR / f"{pname}.png")
        calibration_log[pname] = {"pdf": qin_pdf, "page": pno, "frac_box": fbox, "axis_box_px": box, "xlim": xlim, "ylim": ylim}
        excl_full = list(excl) + [qin_panel_letter_excl[pname]]
        # Also exclude "Bi0.4Sb1.6Te3+delta" label in 4a lower left
        if pname == "Qin_Fig4a_sigma":
            excl_full.append((25, 2, 155, 32))
        if pname == "Qin_Fig4f_zT":
            excl_full.append((22, 0.02, 122, 0.57))
        pts_map = {cn: sample_curve_y_at_xs(arr, box, xlim, ylim, qin_xs, cfn, half_win_px=8, y_pad_px=18, exclude_rects_data=excl_full)
                   for cn, cfn in qin_colors.items()}
        draw_diagnostic(arr, box, pts_map, DIAG_DIR / f"diag_{pname}.png")
        qin_res[pname] = pts_map
    all_extracted["Qin_2022_P245"] = qin_res

    # =========================================================================
    # 3. ZHOU 2025 (P159) — Exact inner boxes!
    # =========================================================================
    zhou_pdf = "data/raw/pdfs/BST_2025_10.1038_s41467-025-62611-2.pdf"
    zhou_xs = [300, 325, 350, 375, 400, 425, 450, 475, 500]
    zhou_fig2_colors = {
        "BST (black)":      dark_neutral_mask(55, 25),
        "BST-S (blue)":     lambda s: (s[:,:,2] > 175) & (s[:,:,0] < 65) & (s[:,:,1] < 85),
        "BST-1 (red)":      lambda s: (s[:,:,0] > 185) & (s[:,:,1] < 65) & (s[:,:,2] < 65),
        "BST-10 (magenta)": lambda s: (s[:,:,0] > 175) & (s[:,:,2] > 165) & (s[:,:,1] < 85),
    }
    zhou_fig1g_colors = {
        "BST (black)":     dark_neutral_mask(55, 25),
        "BST-S (magenta)": lambda s: (s[:,:,0] > 195) & (s[:,:,2] > 175) & (s[:,:,1] < 75),
        "BST-1 (red)":     lambda s: (s[:,:,0] > 195) & (s[:,:,1] < 60) & (s[:,:,2] < 60),
        "BST-10 (blue)":   lambda s: (s[:,:,2] > 185) & (s[:,:,0] < 60) & (s[:,:,1] < 80),
    }
    zhou_res = {}
    arr1g = render_crop(zhou_pdf, 3, (0.64, 0.565, 0.925, 0.745), 500, CROP_DIR / "Zhou_Fig1g_zT.png")
    box1g = (158, 98, 1057, 811)
    calibration_log["Zhou_Fig1g_zT"] = {"pdf": zhou_pdf, "page": 3, "frac_box": (0.64, 0.565, 0.925, 0.745), "axis_box_px": box1g, "xlim": (275, 550), "ylim": (0.0, 2.5)}
    # Exclude legends, lower literature curves, and the red gradient arrow near 375 K (y=1.0..1.85)
    pts1g = {}
    for cn, cfn in zhou_fig1g_colors.items():
        excl = [(445, 1.65, 548, 2.48), (280, 0.02, 435, 0.58)]
        if "BST (" in cn:
            excl.append((280, 1.00, 548, 2.48))
        else:
            excl.append((280, 0.0, 440, 1.42))
            excl.append((440, 0.0, 548, 0.85))
            if "BST-1 (" in cn:
                excl.append((355, 1.0, 395, 1.85))
        pts1g[cn] = sample_curve_y_at_xs(arr1g, box1g, (275, 550), (0.0, 2.5), zhou_xs, cfn, half_win_px=8, y_pad_px=12, exclude_rects_data=excl)
    draw_diagnostic(arr1g, box1g, pts1g, DIAG_DIR / "diag_Zhou_Fig1g_zT.png")
    zhou_res["Zhou_Fig1g_zT"] = pts1g

    zhou_fig2_specs = [
        ("Zhou_Fig2a_sigma", 4, (0.10, 0.065, 0.36, 0.240), (226, 81, 1016, 718), (275, 525), (0, 2000), [(405, 1300, 520, 1980)]),
        ("Zhou_Fig2b_alpha", 4, (0.37, 0.065, 0.64, 0.240), (263, 81, 1053, 718), (275, 525), (150, 250), [(285, 212, 395, 248)]),
        ("Zhou_Fig2c_PF",    4, (0.65, 0.065, 0.92, 0.240), (266, 81, 1056, 718), (275, 525), (10, 55), [(405, 39, 520, 54)]),
        ("Zhou_Fig2d_ktot",  4, (0.10, 0.230, 0.36, 0.400), (226, 60, 1016, 696), (275, 525), (0.0, 2.5), [(282, 1.72, 395, 2.48)]),
        ("Zhou_Fig2e_kL",    4, (0.37, 0.230, 0.64, 0.400), (85,  60, 876,  696), (275, 525), (0.0, 2.0), [(282, 1.25, 445, 1.98)]),
    ]
    for pname, pno, fbox, box, xlim, ylim, excl in zhou_fig2_specs:
        arr = render_crop(zhou_pdf, pno, fbox, 500, CROP_DIR / f"{pname}.png")
        calibration_log[pname] = {"pdf": zhou_pdf, "page": pno, "frac_box": fbox, "axis_box_px": box, "xlim": xlim, "ylim": ylim}
        pts_map = {cn: sample_curve_y_at_xs(arr, box, xlim, ylim, zhou_xs, cfn, half_win_px=8, exclude_rects_data=excl)
                   for cn, cfn in zhou_fig2_colors.items()}
        draw_diagnostic(arr, box, pts_map, DIAG_DIR / f"diag_{pname}.png")
        zhou_res[pname] = pts_map

    arr2f = render_crop(zhou_pdf, 4, (0.61, 0.230, 0.92, 0.400), 500, CROP_DIR / "Zhou_Fig2f_zTave.png")
    box2f = (51, 61, 1230, 694)
    xl, yt, xr, yb = box2f
    sub2f = arr2f[yt + 2 : yb - 2, xl : xr + 1].astype(np.float32)
    blue_bar = (sub2f[:,:,2] > 180) & (sub2f[:,:,0] < 60) & (sub2f[:,:,1] < 80)
    col_has = blue_bar.sum(axis=0) > 40
    segs, in_seg = [], False
    for c_i, v in enumerate(col_has):
        if v and not in_seg: s0 = c_i; in_seg = True
        elif not v and in_seg:
            if c_i - s0 > 15: segs.append((s0, c_i - 1))
            in_seg = False
    if in_seg and len(col_has) - s0 > 15: segs.append((s0, len(col_has) - 1))
    zhou_bars = {}
    for blbl, (c0, c1) in zip(["BST", "BST-S", "BST-1", "BST-10"], segs[:4]):
        ys = np.where(blue_bar[:, c0:c1 + 1])[0]
        _, val = px_to_data(xl, int(ys.min()) + yt + 2, box2f, (0, 1), (0.0, 2.0))
        zhou_bars[blbl] = round(val, 4)
    zhou_res["Zhou_Fig2f_bars"] = zhou_bars
    all_extracted["Zhou_2025_P159"] = zhou_res

    # =========================================================================
    # 4. LEE 2022 (P248) — Exact inner boxes!
    # =========================================================================
    lee_pdf = "data/raw/pdfs/BST_2022_10.1021_acsami.1c23736.pdf"
    lee_colors = {
        "BST (black)":      dark_neutral_mask(55, 25),
        "BSTCu0.03 (red)":  lambda s: (s[:,:,0] > 185) & (s[:,:,1] < 65) & (s[:,:,2] < 65),
        "BSTCu0.05 (blue)": lambda s: (s[:,:,2] > 185) & (s[:,:,0] < 70) & (s[:,:,1] < 90),
        "BSTCu0.07 (teal)": lambda s: (s[:,:,1] > 105) & (s[:,:,2] > 105) & (s[:,:,0] < 75),
    }
    arr7a = render_crop(lee_pdf, 8, (0.19, 0.060, 0.50, 0.255), 500, CROP_DIR / "Lee_Fig7a_ZT.png")
    box7a = (263, 115, 1249, 909)
    # Check y-ticks of Lee Fig 7a: 1.4 is at top (115), 0.2 is slightly above bottom (909)
    t7a = detect_y_ticks_on_left_spine(arr7a, box7a, inward=False, offset_px=12)
    print("Lee 7a outward ticks:", t7a)
    lee_ylim_7a = (0.15, 1.40)
    if len(t7a) >= 6:
        # ticks are 1.2, 1.0, 0.8, 0.6, 0.4, 0.2 (or 1.4 at top too)
        pass
    calibration_log["Lee_Fig7a_ZT"] = {"pdf": lee_pdf, "page": 8, "frac_box": (0.19, 0.060, 0.50, 0.255), "axis_box_px": box7a, "xlim": (275, 525), "ylim": (0.14, 1.40)}
    pts7a = {}
    for cn, cfn in lee_colors.items():
        xs_use = [300, 350, 400, 450, 500] if "BST (" in cn else [300, 350, 400, 425, 450, 500]
        # Exclude legend box AND "(a)" text
        pts7a[cn] = sample_curve_y_at_xs(arr7a, box7a, (275, 525), (0.14, 1.40), xs_use, cfn, half_win_px=9,
                                         exclude_rects_data=[(280, 0.16, 378, 0.62), (278, 1.28, 315, 1.39)])
    draw_diagnostic(arr7a, box7a, pts7a, DIAG_DIR / "diag_Lee_Fig7a_ZT.png")

    arr7b = render_crop(lee_pdf, 8, (0.49, 0.060, 0.81, 0.255), 500, CROP_DIR / "Lee_Fig7b_ZTave.png")
    box7b = (249, 115, 1283, 948)
    xl, yt, xr, yb = box7b
    sub7b = arr7b[yt + 2 : yb - 2, xl : xr + 1].astype(np.float32)
    bar_masks = {
        "BST (maroon)":      (sub7b[:,:,0] > 110) & (sub7b[:,:,0] < 185) & (sub7b[:,:,1] < 70) & (sub7b[:,:,2] < 70),
        "BSTCu0.03 (green)": (sub7b[:,:,1] > 110) & (sub7b[:,:,0] < 85) & (sub7b[:,:,2] < 85),
        "BSTCu0.05 (teal)":  (sub7b[:,:,1] > 105) & (sub7b[:,:,2] > 110) & (sub7b[:,:,0] < 75),
        "BSTCu0.07 (blue)":  (sub7b[:,:,2] > 130) & (sub7b[:,:,0] < 75) & (sub7b[:,:,1] < 85),
    }
    lee_bars = {}
    for blbl, bm in bar_masks.items():
        ys, _ = np.where(bm)
        if len(ys) > 100:
            _, val = px_to_data(xl, int(np.percentile(ys, 0.5)) + yt + 2, box7b, (0, 1), (0.0, 1.4))
            lee_bars[blbl] = round(val, 4)
    all_extracted["Lee_2022_P248"] = {"Lee_Fig7a_ZT": pts7a, "Lee_Fig7b_bars": lee_bars}

    # =========================================================================
    # 5. CANDOLFI 2025 (P167) — Exact inner boxes!
    # =========================================================================
    cand_pdf = "data/raw/pdfs/BST_2025_10.1038_s41467-025-66578-y.pdf"
    cand_colors = {
        "Ref (red)": lambda s: (s[:,:,0] > 185) & (s[:,:,1] < 60) & (s[:,:,2] < 60),
        "MS (blue)": lambda s: (s[:,:,2] > 170) & (s[:,:,0] < 65) & (s[:,:,1] < 65),
    }
    cand_specs = [
        ("Candolfi_Fig1a_rho",   3, (0.08, 0.045, 0.495, 0.340), (274, 109, 1467, 1303), (0, 300), (0, 8),   [250, 275, 294], cand_colors, [(25, 6.0, 100, 7.8)]),
        ("Candolfi_Fig1b_alpha", 3, (0.51, 0.045, 0.945, 0.340), (242, 109, 1434, 1303), (0, 300), (0, 200), [250, 275, 294], cand_colors, None),
        ("Candolfi_Fig2a_Ref",   4, (0.06, 0.045, 0.500, 0.320), (291, 104, 1595, 1062), (0, 300), (0, 3.5), [100, 200, 294], {
            "kappa_tot (red)": lambda s: (s[:,:,0] > 185) & (s[:,:,1] < 60) & (s[:,:,2] < 60),
            "kL_LAdj (green)": lambda s: (s[:,:,1] > 160) & (s[:,:,0] < 70) & (s[:,:,2] < 70),
            "kL_L0 (blue)":    lambda s: (s[:,:,2] > 170) & (s[:,:,0] < 65) & (s[:,:,1] < 65),
        }, [(190, 2.5, 298, 3.45)]),
        ("Candolfi_Fig2b_MS",    4, (0.50, 0.045, 0.950, 0.320), (182, 101, 1490, 1062), (0, 300), (0, 3.5), [70, 200, 294], {
            "kappa_tot (red)": lambda s: (s[:,:,0] > 185) & (s[:,:,1] < 60) & (s[:,:,2] < 60),
            "kL_LAdj (green)": lambda s: (s[:,:,1] > 160) & (s[:,:,0] < 70) & (s[:,:,2] < 70),
            "kL_L0 (blue)":    lambda s: (s[:,:,2] > 170) & (s[:,:,0] < 65) & (s[:,:,1] < 65),
        }, [(190, 2.5, 298, 3.45)]),
        ("Candolfi_Fig4a_L",     5, (0.21, 0.045, 0.805, 0.390), (302, 116, 2055, 1335), (0, 350), (0, 3.0), [40, 60, 70, 100, 120, 300], cand_colors, [(280, 2.1, 348, 2.95)]),
    ]
    cand_res = {}
    for pname, pno, fbox, box, xlim, ylim, xs_use, cdict, excl in cand_specs:
        arr = render_crop(cand_pdf, pno, fbox, 450, CROP_DIR / f"{pname}.png")
        calibration_log[pname] = {"pdf": cand_pdf, "page": pno, "frac_box": fbox, "axis_box_px": box, "xlim": xlim, "ylim": ylim}
        pts_map = {cn: sample_curve_y_at_xs(arr, box, xlim, ylim, xs_use, cfn, half_win_px=6, exclude_rects_data=excl)
                   for cn, cfn in cdict.items()}
        draw_diagnostic(arr, box, pts_map, DIAG_DIR / f"diag_{pname}.png")
        cand_res[pname] = pts_map
    all_extracted["Candolfi_2025_P167"] = cand_res

    (OUT_DIR / "calibration_boxes.json").write_text(json.dumps(calibration_log, indent=2), encoding="utf-8")
    (OUT_DIR / "priority_digitized_raw.json").write_text(json.dumps(all_extracted, indent=2), encoding="utf-8")

    # Clean verification printout
    print("\n=== 1. TONG 2022 (P250) EXACT PIXEL-CALIBRATED VALUES ===")
    for cname in tong_colors:
        s300 = tong_res["Tong_Fig3a_sigma"][cname][0]["y"]
        S300 = tong_res["Tong_Fig3c_S"][cname][0]["y"]
        pf300 = tong_res["Tong_Fig3d_PF"][cname][0]["y"]
        kt300 = tong_res["Tong_Fig4a_ktot"][cname][0]["y"]
        klb300 = tong_res["Tong_Fig4c_klbip"][cname][0]["y"]
        zts = [pt["y"] for pt in tong_res["Tong_Fig4d_ZT"][cname]]
        zt300 = zts[0]
        zt_max = max([z for z in zts if z is not None], default=None)
        zt_avg = round(trapz_avg(np.array([300,350,400,450,500], float), np.array(zts, float)), 4) if all(z is not None for z in zts) else None
        pf_chk = round((S300**2) * s300 * 1e-7, 2) if (S300 and s300) else None
        zt_chk = round(pf300 * 1e-4 * 300 / kt300, 3) if (pf300 and kt300) else None
        print(f"  {cname:16s} | sig={s300} S={S300} PF={pf300}(S2s={pf_chk}) kt={kt300} kl+kb={klb300} | zT300={zt300}(calc {zt_chk}) zTmax={zt_max} zTavg={zt_avg} | zts={zts}")

    print("\n=== 2. QIN 2022 (P245) ALL 4 CURVES IN FIG 4f (30-250 C) ===")
    for cname in qin_colors:
        pts = qin_res["Qin_Fig4f_zT"][cname]
        xs_c = np.array([pt["x"] for pt in pts if pt["y"] is not None], float)
        ys_z = np.array([pt["y"] for pt in pts if pt["y"] is not None], float)
        t_k = xs_c + 273.15
        z_avg_zt = trapz_avg(t_k, ys_z)
        z_avg_ztbar = z_bar_t_avg(t_k, ys_z)
        m473 = xs_c <= 200.1
        z_avg_473 = trapz_avg(t_k[m473], ys_z[m473])
        s30 = qin_res["Qin_Fig4a_sigma"][cname][0]["y"]
        S30 = qin_res["Qin_Fig4b_S"][cname][0]["y"]
        pf30 = qin_res["Qin_Fig4c_PF"][cname][0]["y"]
        kt30 = qin_res["Qin_Fig4d_ktot"][cname][0]["y"]
        kl30 = qin_res["Qin_Fig4e_klbi"][cname][0]["y"]
        print(f"  {cname:22s} | n={len(xs_c)} zT30C={ys_z[0]:.3f} zTmax={ys_z.max():.3f}@{xs_c[ys_z.argmax()]:.0f}C | "
              f"<zT>(30-250C)={z_avg_zt:.4f} Zbar*Tbar={z_avg_ztbar:.4f} <zT>(30-200C)={z_avg_473:.4f} | "
              f"30C: sig={s30}*10 S={S30} PF={pf30} kt={kt30} kl+kb={kl30}")

    print("\n=== 3. ZHOU 2025 (P159) ALL 4 SAMPLES (FIG 1g + FIG 2a-f) ===")
    print("  Fig 2f measured blue bar heights:", zhou_bars)
    for base, c1g, c2 in [
        ("BST",    "BST (black)",     "BST (black)"),
        ("BST-S",  "BST-S (magenta)", "BST-S (blue)"),
        ("BST-1",  "BST-1 (red)",     "BST-1 (red)"),
        ("BST-10", "BST-10 (blue)",   "BST-10 (magenta)"),
    ]:
        pts_zt = zhou_res["Zhou_Fig1g_zT"][c1g]
        xs_k = np.array([pt["x"] for pt in pts_zt if pt["y"] is not None], float)
        ys_z = np.array([pt["y"] for pt in pts_zt if pt["y"] is not None], float)
        z_avg = trapz_avg(xs_k, ys_z) if len(xs_k) >= 5 else None
        sig = zhou_res["Zhou_Fig2a_sigma"][c2][0]["y"]
        alp = zhou_res["Zhou_Fig2b_alpha"][c2][0]["y"]
        pf  = zhou_res["Zhou_Fig2c_PF"][c2][0]["y"]
        kt  = zhou_res["Zhou_Fig2d_ktot"][c2][0]["y"]
        kl  = zhou_res["Zhou_Fig2e_kL"][c2][0]["y"]
        zt_calc = round(pf * 1e-4 * 300 / kt, 3) if (pf and kt) else None
        print(f"  {base:6s} | 300K: sig={sig} S={alp} PF={pf} kt={kt} kL={kl} zT_calc={zt_calc} | "
              f"Fig1g zT300={ys_z[0]:.3f} zTmax={ys_z.max():.3f}@{xs_k[ys_z.argmax()]:.0f}K | "
              f"<zT>(300-500)={z_avg:.4f} | Fig2f bar={zhou_bars.get(base)}")

    print("\n=== 4. LEE 2022 (P248) ALL 4 SAMPLES (FIG 7a + FIG 7b) ===")
    print("  Fig 7b measured bar heights:", lee_bars)
    for cname in lee_colors:
        pts = pts7a[cname]
        xs_k = np.array([pt["x"] for pt in pts if pt["y"] is not None], float)
        ys_z = np.array([pt["y"] for pt in pts if pt["y"] is not None], float)
        print(f"  {cname:20s} | n={len(xs_k)} zT300={ys_z[0]:.3f} zTmax={ys_z.max():.3f}@{xs_k[ys_z.argmax()]:.0f}K | "
              f"<zT>(300-500)={trapz_avg(xs_k, ys_z):.4f} | Eq6 Zbar*Tbar={z_bar_t_avg(xs_k, ys_z):.4f}")

    print("\n=== 5. CANDOLFI 2025 (P167) MEASURED AT ~294-300 K ===")
    for k, v in cand_res.items():
        print(f"  {k}:")
        for c, pts in v.items():
            print(f"    {c:18s}: {[(p['x'], p['y']) for p in pts]}")

if __name__ == "__main__":
    main()
