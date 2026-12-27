#!/usr/bin/env python3
"""
Build 16-slide widescreen (16:9) academic presentation PPTX for the Chinese
companion review on Bi2Te3-based thermoelectrics zT(T) peak migration.

Output:
  /Users/juleyau/code/综述/review_rt_migration/companion/BST_RT_Migration_Presentation.pptx
"""

import os
import re
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.xmlchemy import OxmlElement
from pptx.oxml.ns import qn

BASE_DIR = "/Users/juleyau/code/综述/review_rt_migration"
FIG_DIR = os.path.join(BASE_DIR, "figures")
OUT_PPTX = os.path.join(BASE_DIR, "companion", "BST_RT_Migration_Presentation.pptx")

# Slide dimensions (16:9 widescreen)
SLIDE_W = 13.333
SLIDE_H = 7.500

# Color Palette
C_NAVY = RGBColor(0x0F, 0x2C, 0x45)       # Deep Ocean Navy
C_STEEL = RGBColor(0x1B, 0x4F, 0x72)      # Secondary Navy/Steel
C_NAVY_CARD = RGBColor(0x16, 0x3A, 0x59)  # Dark card on cover
C_RED = RGBColor(0xB0, 0x3A, 0x2E)        # Brick Red (warning / right-shift trap)
C_RED_BG = RGBColor(0xFD, 0xED, 0xEC)     # Soft blush background
C_AMBER = RGBColor(0xB7, 0x79, 0x1F)      # Warm Amber
C_AMBER_DARK = RGBColor(0x9C, 0x57, 0x00) # Deeper Amber for text
C_AMBER_BG = RGBColor(0xFE, 0xF5, 0xE7)   # Soft warm background
C_TEAL = RGBColor(0x14, 0x8F, 0x77)       # Teal (RT pullback / positive)
C_TEAL_DARK = RGBColor(0x0E, 0x6B, 0x58)  # Darker Teal for legible text
C_TEAL_BG = RGBColor(0xE8, 0xF6, 0xF3)    # Soft mint background
C_STEEL_BG = RGBColor(0xEB, 0xF3, 0xFA)   # Soft ice-blue background
C_BG = RGBColor(0xF6, 0xF8, 0xFB)         # Canvas light gray-white
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_BORDER = RGBColor(0xD5, 0xDC, 0xE4)
C_TEXT = RGBColor(0x1A, 0x20, 0x2C)       # Primary text
C_TEXT2 = RGBColor(0x4A, 0x55, 0x68)      # Secondary text
C_MUTED = RGBColor(0x71, 0x80, 0x96)      # Muted footer/captions
C_SUB_LIGHT = RGBColor(0xCB, 0xD5, 0xE1)  # Subtitle on dark header
C_PILL_BG = RGBColor(0xE2, 0xE8, 0xF0)    # Footer page pill
C_ROW_ALT = RGBColor(0xF8, 0xFA, 0xFC)    # Alternating table row

FONT_CJK = "Hiragino Sans GB"
FONT_LATIN = "Arial"

COLOR_TAGS = {
    "teal": C_TEAL_DARK,
    "red": C_RED,
    "navy": C_NAVY,
    "steel": C_STEEL,
    "amber": C_AMBER_DARK,
    "muted": C_MUTED,
    "white": C_WHITE,
}

FOOTER_TEXT = "让峰值回归室温：Bi₂Te₃ 基热电材料四十年 zT(T) 峰值迁移、输运重评估与制冷协同设计"

SUB_UNI = str.maketrans("0123456789+-", "₀₁₂₃₄₅₆₇₈₉₊₋")
SUP_UNI = str.maketrans("0123456789+-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻")
PURE_NUM_RE = re.compile(r"^[0-9+\-]+$")


def set_run_font(run, size_pt, color=C_TEXT, bold=False, italic=False, baseline=None):
    run.font.name = FONT_CJK
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color

    rPr = run._r.get_or_add_rPr()
    if baseline is not None:
        rPr.set("baseline", str(baseline))

    for tag, typeface in (("a:latin", FONT_LATIN), ("a:ea", FONT_CJK), ("a:cs", FONT_LATIN)):
        el = rPr.find(qn(tag))
        if el is None:
            el = OxmlElement(tag)
            rPr.append(el)
        el.set("typeface", typeface)


TOKEN_RE = re.compile(
    r"(\*\*(.+?)\*\*)"
    r"|(\*(.+?)\*)"
    r"|(\[(teal|red|navy|steel|amber|muted|white)\](.+?)\[/\6\])"
    r"|(_\{([^}]+)\})"
    r"|(\^\{([^}]+)\})",
    re.DOTALL,
)


def append_rich_runs(p, text, size_pt, color=C_TEXT, bold=False, italic=False):
    """Recursively parse lightweight inline markup into styled pptx runs."""
    pos = 0
    for m in TOKEN_RE.finditer(text):
        if m.start() > pos:
            r = p.add_run()
            r.text = text[pos:m.start()]
            set_run_font(r, size_pt, color=color, bold=bold, italic=italic)
        if m.group(1):  # **bold**
            append_rich_runs(p, m.group(2), size_pt, color=color, bold=True, italic=italic)
        elif m.group(3):  # *italic*
            append_rich_runs(p, m.group(4), size_pt, color=color, bold=bold, italic=True)
        elif m.group(5):  # [color]...[/color]
            c = COLOR_TAGS[m.group(6)]
            append_rich_runs(p, m.group(7), size_pt, color=c, bold=bold, italic=italic)
        elif m.group(8):  # _{sub}
            sub_txt = m.group(9)
            r = p.add_run()
            if PURE_NUM_RE.match(sub_txt):
                r.text = sub_txt.translate(SUB_UNI)
                set_run_font(r, size_pt, color=color, bold=bold, italic=False)
            else:
                r.text = sub_txt
                set_run_font(r, round(size_pt * 0.72, 1), color=color, bold=bold,
                             italic=False, baseline=-25000)
        elif m.group(10):  # ^{sup}
            sup_txt = m.group(11)
            r = p.add_run()
            if PURE_NUM_RE.match(sup_txt):
                r.text = sup_txt.translate(SUP_UNI)
                set_run_font(r, size_pt, color=color, bold=bold, italic=False)
            else:
                r.text = sup_txt
                set_run_font(r, round(size_pt * 0.72, 1), color=color, bold=bold,
                             italic=False, baseline=30000)
        pos = m.end()
    if pos < len(text):
        r = p.add_run()
        r.text = text[pos:]
        set_run_font(r, size_pt, color=color, bold=bold, italic=italic)


def set_slide_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_color=None, border_color=None, border_pt=0.75,
             rounded=False, radius=0.04):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded:
        try:
            shp.adjustments[0] = radius
        except Exception:
            pass
    if fill_color is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill_color
    else:
        shp.fill.background()
    if border_color is not None:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


def add_textbox(slide, x, y, w, h, text="", size_pt=12, color=C_TEXT, bold=False,
                italic=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
                line_spacing=1.18, space_after=2.0, margin=(0.04, 0.04, 0.02, 0.02)):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(margin[0])
    tf.margin_right = Inches(margin[1])
    tf.margin_top = Inches(margin[2])
    tf.margin_bottom = Inches(margin[3])
    if text:
        lines = text.split("\n")
        for idx, line in enumerate(lines):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.alignment = align
            p.line_spacing = line_spacing
            if idx < len(lines) - 1:
                p.space_after = Pt(space_after)
            append_rich_runs(p, line, size_pt, color=color, bold=bold, italic=italic)
    return tb


def add_bullets(slide, x, y, w, h, items, size_pt=10.8, color=C_TEXT,
                bullet_color=C_TEAL, bullet_char="▪", space_after=5.5,
                line_spacing=1.18, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after if idx < len(items) - 1 else 0)
        r_bul = p.add_run()
        r_bul.text = f"{bullet_char}  "
        set_run_font(r_bul, size_pt, color=bullet_color, bold=True)
        append_rich_runs(p, item, size_pt, color=color)
    return tb


def add_card(slide, x, y, w, h, fill=C_WHITE, border=C_BORDER, accent_color=None,
             accent_pos="top", accent_thick=0.055, rounded=True, radius=0.03):
    card = add_rect(slide, x, y, w, h, fill_color=fill, border_color=border,
                    border_pt=0.75, rounded=rounded, radius=radius)
    if accent_color is not None:
        if accent_pos == "top":
            add_rect(slide, x + 0.02, y, w - 0.04, accent_thick, fill_color=accent_color)
        elif accent_pos == "left":
            add_rect(slide, x, y + 0.04, accent_thick, h - 0.08, fill_color=accent_color)
    return card


def add_kpi_card(slide, x, y, w, h, value, label, subtext, accent=C_TEAL,
                 val_pt=18.5, label_pt=9.6, sub_pt=8.4):
    add_card(slide, x, y, w, h, fill=C_WHITE, border=C_BORDER,
             accent_color=accent, accent_pos="top", accent_thick=0.055, rounded=True, radius=0.05)
    # Value
    add_textbox(slide, x + 0.10, y + 0.11, w - 0.20, 0.42, value,
                size_pt=val_pt, color=accent, bold=True, align=PP_ALIGN.LEFT,
                anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.02)
    # Single-line label with crisp spacing below
    add_textbox(slide, x + 0.10, y + 0.55, w - 0.20, 0.28, label,
                size_pt=label_pt, color=C_NAVY, bold=True, align=PP_ALIGN.LEFT,
                anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)
    # Subtext (multi-line supported cleanly)
    sub_y = y + 0.86
    sub_h = max(0.45, h - 0.92)
    add_textbox(slide, x + 0.10, sub_y, w - 0.20, sub_h, subtext,
                size_pt=sub_pt, color=C_TEXT2, bold=False, align=PP_ALIGN.LEFT,
                anchor=MSO_ANCHOR.TOP, line_spacing=1.18, space_after=1.5)


def add_fitted_image(slide, img_path, x, y, w, h, pad_x=0.08, pad_y=0.07):
    """Place image strictly preserving native pixel aspect ratio, centered in box."""
    with Image.open(img_path) as im:
        iw, ih = im.size
    box_w = w - 2 * pad_x
    box_h = h - 2 * pad_y
    scale = min(box_w / iw, box_h / ih)
    disp_w = iw * scale
    disp_h = ih * scale
    left = x + (w - disp_w) / 2.0
    top = y + (h - disp_h) / 2.0
    pic = slide.shapes.add_picture(img_path, Inches(left), Inches(top),
                                   width=Inches(disp_w), height=Inches(disp_h))
    return pic, (iw, ih, disp_w, disp_h)


def add_chrome(slide, slide_num, total_slides, title, subtitle, section_tag,
               accent_color=C_TEAL):
    set_slide_bg(slide, C_BG)
    # Top Navy Banner
    add_rect(slide, 0, 0, SLIDE_W, 0.86, fill_color=C_NAVY)
    add_rect(slide, 0, 0.86, SLIDE_W, 0.04, fill_color=accent_color)

    # Title & Subtitle
    add_textbox(slide, 0.42, 0.07, 10.35, 0.42, title,
                size_pt=19.0, color=C_WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.05)
    add_textbox(slide, 0.42, 0.49, 10.35, 0.30, subtitle,
                size_pt=10.2, color=C_SUB_LIGHT, bold=False, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.05)

    # Right Section Pill
    pill = add_rect(slide, 10.95, 0.23, 1.96, 0.38, fill_color=C_STEEL,
                    border_color=accent_color, border_pt=0.75, rounded=True, radius=0.45)
    tf = pill.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    append_rich_runs(p, section_tag, 9.6, color=C_WHITE, bold=True)

    # Bottom Footer Hairline + Text + Page Pill
    add_rect(slide, 0.42, 7.15, 12.49, 0.012, fill_color=C_BORDER)
    add_textbox(slide, 0.42, 7.18, 10.5, 0.25, FOOTER_TEXT,
                size_pt=8.4, color=C_MUTED, anchor=MSO_ANCHOR.MIDDLE)
    pg = add_rect(slide, 12.06, 7.19, 0.85, 0.24, fill_color=C_PILL_BG,
                  rounded=True, radius=0.45)
    ptf = pg.text_frame
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    append_rich_runs(pp, f"{slide_num} / {total_slides}", 8.8, color=C_NAVY, bold=True)


def set_notes(slide, note_text):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.clear()
    tf.text = note_text.strip()


def style_cell(cell, text, size_pt=9.4, color=C_TEXT, bold=False,
               fill=None, align=PP_ALIGN.LEFT, pad_lr=0.09, pad_tb=0.06,
               line_spacing=1.18, space_after=2.5):
    if fill is not None:
        cell.fill.solid()
        cell.fill.fore_color.rgb = fill
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = Inches(pad_lr)
    cell.margin_right = Inches(pad_lr)
    cell.margin_top = Inches(pad_tb)
    cell.margin_bottom = Inches(pad_tb)
    tf = cell.text_frame
    tf.word_wrap = True
    lines = text.split("\n")
    for idx, line in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        if idx < len(lines) - 1:
            p.space_after = Pt(space_after)
        append_rich_runs(p, line, size_pt, color=color, bold=bold)


def set_cell_borders(cell, border_color="D5DCE4", sz="6350"):
    tcPr = cell._tc.get_or_add_tcPr()
    for edge in ("lnL", "lnR", "lnT", "lnB"):
        ln = tcPr.find(qn(f"a:{edge}"))
        if ln is not None:
            tcPr.remove(ln)
        ln = OxmlElement(f"a:{edge}")
        ln.set("w", sz)
        ln.set("cap", "flat")
        ln.set("cmpd", "sng")
        ln.set("algn", "ctr")
        solidFill = OxmlElement("a:solidFill")
        srgbClr = OxmlElement("a:srgbClr")
        srgbClr.set("val", border_color)
        solidFill.append(srgbClr)
        ln.append(solidFill)
        tcPr.append(ln)


# ---------------------------------------------------------------------------
# Template W (Wide horizontal figures: AR ~2.43–2.68 -> Slides 4, 9, 10, 12, 13)
# ---------------------------------------------------------------------------
def build_wide_figure_slide(prs, slide_num, title, subtitle, section_tag,
                            accent_color, fig_filename, kpis, takeaway_title,
                            takeaways, note_text, fig_caption=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, slide_num, 16, title, subtitle, section_tag, accent_color)

    # Top Figure Card (y=0.98..4.96, h=3.98)
    fig_card_h = 3.98
    add_card(slide, 0.42, 0.98, 12.49, fig_card_h, fill=C_WHITE, border=C_BORDER,
             rounded=True, radius=0.025)
    img_path = os.path.join(FIG_DIR, fig_filename)
    img_h_box = fig_card_h - (0.28 if fig_caption else 0.0)
    _, img_meta = add_fitted_image(slide, img_path, 0.42, 0.98, 12.49, img_h_box,
                                   pad_x=0.14, pad_y=0.08)
    if fig_caption:
        add_textbox(slide, 0.56, 0.98 + fig_card_h - 0.28, 12.21, 0.24, fig_caption,
                    size_pt=8.4, color=C_MUTED, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    # Bottom Insight Strip (y=5.06..7.06, h=2.00)
    strip_y = 5.06
    strip_h = 2.00
    kpi_total_w = 5.14
    n_kpi = len(kpis)
    gap = 0.10
    kpi_w = (kpi_total_w - gap * (n_kpi - 1)) / n_kpi
    for i, (val, lbl, sub, k_col) in enumerate(kpis):
        kx = 0.42 + i * (kpi_w + gap)
        add_kpi_card(slide, kx, strip_y, kpi_w, strip_h, val, lbl, sub,
                     accent=k_col, val_pt=17.0 if n_kpi == 3 else 19.5,
                     label_pt=9.5, sub_pt=8.3)

    # Right Key Takeaways Card
    tk_x = 0.42 + kpi_total_w + 0.14
    tk_w = 12.91 - tk_x
    add_card(slide, tk_x, strip_y, tk_w, strip_h, fill=C_WHITE, border=C_BORDER,
             accent_color=accent_color, accent_pos="left", accent_thick=0.065,
             rounded=True, radius=0.03)
    add_textbox(slide, tk_x + 0.18, strip_y + 0.08, tk_w - 0.30, 0.30, takeaway_title,
                size_pt=11.0, color=C_NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    add_bullets(slide, tk_x + 0.18, strip_y + 0.40, tk_w - 0.30, strip_h - 0.46,
                takeaways, size_pt=9.9, color=C_TEXT, bullet_color=accent_color,
                space_after=4.8, line_spacing=1.16)

    set_notes(slide, note_text)
    return img_meta


# ---------------------------------------------------------------------------
# Template S (Square / 4-panel figures: AR ~1.34–1.69 -> Slides 5, 6, 7, 8, 11)
# ---------------------------------------------------------------------------
def build_side_figure_slide(prs, slide_num, title, subtitle, section_tag,
                            accent_color, fig_filename, kpis, takeaway_title,
                            takeaways, note_text, fig_w=7.95, fig_caption=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, slide_num, 16, title, subtitle, section_tag, accent_color)

    # Left Figure Card (y=0.98..7.06, h=6.08)
    card_y = 0.98
    card_h = 6.08
    add_card(slide, 0.42, card_y, fig_w, card_h, fill=C_WHITE, border=C_BORDER,
             rounded=True, radius=0.025)
    img_path = os.path.join(FIG_DIR, fig_filename)
    img_h_box = card_h - (0.34 if fig_caption else 0.0)
    _, img_meta = add_fitted_image(slide, img_path, 0.42, card_y, fig_w, img_h_box,
                                   pad_x=0.10, pad_y=0.09)
    if fig_caption:
        add_rect(slide, 0.56, card_y + card_h - 0.35, fig_w - 0.28, 0.01, fill_color=C_BORDER)
        add_textbox(slide, 0.54, card_y + card_h - 0.33, fig_w - 0.24, 0.29, fig_caption,
                    size_pt=8.4, color=C_MUTED, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    # Right Sidebar
    rx = 0.42 + fig_w + 0.16
    rw = 12.91 - rx

    # Top KPI row (2 side-by-side KPI cards, h=1.46)
    kpi_h = 1.46
    gap = 0.12
    kw = (rw - gap) / 2.0
    for i, (val, lbl, sub, k_col) in enumerate(kpis):
        add_kpi_card(slide, rx + i * (kw + gap), card_y, kw, kpi_h, val, lbl, sub,
                     accent=k_col, val_pt=16.8, label_pt=9.5, sub_pt=8.3)

    # Bottom Insight Card (y=2.56..7.06, h=4.50)
    ins_y = card_y + kpi_h + 0.12
    ins_h = card_y + card_h - ins_y
    add_card(slide, rx, ins_y, rw, ins_h, fill=C_WHITE, border=C_BORDER,
             rounded=True, radius=0.03)
    add_rect(slide, rx, ins_y, rw, 0.40, fill_color=C_NAVY)
    add_rect(slide, rx, ins_y + 0.40, rw, 0.035, fill_color=accent_color)
    add_textbox(slide, rx + 0.16, ins_y + 0.02, rw - 0.32, 0.36, takeaway_title,
                size_pt=11.0, color=C_WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    add_bullets(slide, rx + 0.16, ins_y + 0.52, rw - 0.30, ins_h - 0.62,
                takeaways, size_pt=10.1, color=C_TEXT, bullet_color=accent_color,
                space_after=7.5, line_spacing=1.20)

    set_notes(slide, note_text)
    return img_meta


# ---------------------------------------------------------------------------
# Individual Custom Slides (1, 2, 3, 14, 15, 16)
# ---------------------------------------------------------------------------
def build_slide_01_cover(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C_NAVY)

    # Subtle geometric layered quintuple-layer motif on right edge
    add_rect(slide, 0, 0, 0.16, SLIDE_H, fill_color=C_TEAL)
    add_rect(slide, 11.45, 0, 1.883, SLIDE_H, fill_color=RGBColor(0x13, 0x35, 0x52))
    ql_colors = [C_TEAL, C_STEEL, C_AMBER, C_STEEL, C_TEAL]
    for idx, col in enumerate(ql_colors):
        add_rect(slide, 11.78 + idx * 0.25, 0.65 + idx * 0.10, 0.07, 6.10 - idx * 0.20, fill_color=col)
    add_rect(slide, 0.72, 0.58, 10.2, 0.015, fill_color=C_STEEL)

    # Top Context Pill
    pill = add_rect(slide, 0.72, 0.78, 4.35, 0.38, fill_color=C_STEEL,
                    border_color=C_TEAL, border_pt=0.9, rounded=True, radius=0.45)
    tf = pill.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    append_rich_runs(p, "课题组会深度汇报  ·  四十年文献综述专题（1980–2026）", 10.2,
                     color=C_WHITE, bold=True)

    # Main Chinese Title
    add_textbox(slide, 0.72, 1.38, 10.35, 0.68,
                "让峰值回归室温",
                size_pt=36.0, color=C_WHITE, bold=True, line_spacing=1.05)
    add_textbox(slide, 0.72, 2.08, 10.40, 1.15,
                "Bi_{2}Te_{3} 基热电材料四十年 *zT*(*T*) 峰值迁移、输运重评估与制冷协同设计",
                size_pt=25.5, color=RGBColor(0xE2, 0xEE, 0xF8), bold=True, line_spacing=1.22)

    # English Subtitle
    add_textbox(slide, 0.72, 3.32, 10.30, 0.74,
                "*Bringing the Peak Back to Room Temperature: Four Decades of zT(T) Peak Migration, "
                "Transport Re-evaluation, and Cooling Co-Design in Bi_{2}Te_{3}-Based Thermoelectrics*",
                size_pt=12.6, color=RGBColor(0x94, 0xB8, 0xD4), line_spacing=1.25)

    # Accent Divider
    add_rect(slide, 0.72, 4.22, 2.40, 0.055, fill_color=C_TEAL)
    add_rect(slide, 3.22, 4.22, 0.90, 0.055, fill_color=C_AMBER)

    # Bottom 3 Highlight Badges
    badges = [
        ("40 年核验语料 · 379 篇文献",
         "390 核验 DOI · 215 定量记录 · 48 完整曲线",
         "跨越 1980–2026 年 10+ 出版商，全库可复现归档",
         C_TEAL),
        ("三轨物理与计量审计",
         "各向异性分层 · SPB 解耦 · 非弹性洛伦兹",
         "剔除跨轴混测、左删失与 L_{0} 偏差，还原真实物理",
         C_AMBER),
        ("面向 Δ*T*_{max} ≥ 85 K 协同路线图",
         "15 组器件校验 · 锚定室温净增 +10–13 K",
         "打通 p/n 匹配、低阻界面与亚室温标定闭环设计",
         RGBColor(0x38, 0x98, 0xEC)),
    ]
    bw = 3.30
    gap = 0.22
    for i, (b_title, b_mid, b_sub, b_col) in enumerate(badges):
        bx = 0.72 + i * (bw + gap)
        by = 4.66
        bh = 1.88
        add_rect(slide, bx, by, bw, bh, fill_color=C_NAVY_CARD,
                 border_color=C_STEEL, border_pt=0.8, rounded=True, radius=0.05)
        add_rect(slide, bx + 0.04, by, bw - 0.08, 0.06, fill_color=b_col)
        add_textbox(slide, bx + 0.16, by + 0.18, bw - 0.30, 0.38, b_title,
                    size_pt=12.2, color=C_WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        add_textbox(slide, bx + 0.16, by + 0.62, bw - 0.30, 0.44, b_mid,
                    size_pt=10.0, color=b_col, bold=True, line_spacing=1.18)
        add_textbox(slide, bx + 0.16, by + 1.12, bw - 0.30, 0.62, b_sub,
                    size_pt=9.2, color=C_SUB_LIGHT, line_spacing=1.20)

    add_textbox(slide, 0.72, 6.84, 10.30, 0.36,
                "Critical Review Companion Deck  ·  材料物理 × 计量审计 × 帕尔贴器件协同设计  ·  16 Slides",
                size_pt=9.2, color=RGBColor(0x7F, 0x9C, 0xB8), anchor=MSO_ANCHOR.MIDDLE)

    set_notes(slide,
              "各位老师同学好，今天汇报我们关于Bi₂Te₃基热电材料四十年峰值迁移的深度综述。近二十年来，块体p型碲化铋锑的标称峰值zT已从1.0逼近2.0，但商用单级帕尔贴制冷温差却停滞在65至72开尔文。本次汇报基于379篇核验文献、215条定量记录、48条完整变温曲线与15组实测器件，系统解析峰值右移陷阱、统一SPB与非弹性洛伦兹重评估以及计量可信边界，最终给出面向85开尔文室温制冷的协同设计路线图。")


def build_slide_02_paradox(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 2, 16,
        "核心悖论：创纪录峰值 zT_{max} 飙升与室温制冷 ΔT_{max} 停滞",
        "材料端片面追逐中温段标称峰值，无意间将经典近室温制冷合金改造成了中温发电材料",
        "01 · 科学问题",
        accent_color=C_RED
    )

    # Left Card: Material Side (Brick Red)
    lx, ly, lw, lh = 0.42, 1.02, 5.88, 4.46
    add_card(slide, lx, ly, lw, lh, fill=C_WHITE, border=C_BORDER,
             accent_color=C_RED, accent_pos="top", accent_thick=0.07, rounded=True, radius=0.03)
    add_rect(slide, lx + 0.02, ly + 0.07, lw - 0.04, 0.48, fill_color=C_RED_BG)
    add_textbox(slide, lx + 0.18, ly + 0.10, lw - 0.36, 0.42,
                "[red]**材料端：峰值 *zT*_{max} 翻倍，但峰温系统性右移**[/red]",
                size_pt=12.4, color=C_RED, bold=True, anchor=MSO_ANCHOR.MIDDLE)

    add_rect(slide, lx + 0.18, ly + 0.68, 2.68, 0.90, fill_color=C_BG, border_color=C_BORDER, rounded=True, radius=0.06)
    add_textbox(slide, lx + 0.28, ly + 0.72, 2.48, 0.42, "[red]**~1.0 → 1.86–1.97**[/red]", size_pt=16.5, bold=True)
    add_textbox(slide, lx + 0.28, ly + 1.15, 2.48, 0.36, "块体 p-BST 标称峰值 *zT*_{max} 跃升", size_pt=9.0, color=C_TEXT2)

    add_rect(slide, lx + 3.00, ly + 0.68, 2.68, 0.90, fill_color=C_BG, border_color=C_BORDER, rounded=True, radius=0.06)
    add_textbox(slide, lx + 3.10, ly + 0.72, 2.48, 0.42, "[red]**320 → 373–455 K**[/red]", size_pt=16.5, bold=True)
    add_textbox(slide, lx + 3.10, ly + 1.15, 2.48, 0.36, "2008 年后中位峰温大幅远离室温", size_pt=9.0, color=C_TEXT2)

    add_bullets(slide, lx + 0.18, ly + 1.72, lw - 0.36, 2.62, [
        "**载流子过掺杂推高峰温**：球磨、贫碲与重受主掺杂将中位 *p*_{H} 推升逾 3 倍至 2.90×10^{19} cm^{-3}，压制中温双极扩散却侵蚀室温 |*S*| 与抬高 κ_{e}。",
        "**高 *zT*_{max} 陷阱实证**：跨研究 *T*_{max} 与 *zT*_{max} 零相关（ρ = +0.032），但室温保持率 *R*_{RT} 陡降（ρ = −0.856）且绝对 *zT*_{300K} 走低（ρ = −0.251）。",
        "**应用场景隐性错位**：大量高标称峰值 BST 实质已成为 400–500 K 发电热电臂（TEG），在 250–325 K 制冷窗内排名暴跌达 −9 位。",
    ], size_pt=10.2, bullet_color=C_RED, space_after=8.0, line_spacing=1.22)

    # Right Card: Device Side (Teal / Navy)
    rx = 7.03
    add_card(slide, rx, ly, lw, lh, fill=C_WHITE, border=C_BORDER,
             accent_color=C_TEAL, accent_pos="top", accent_thick=0.07, rounded=True, radius=0.03)
    add_rect(slide, rx + 0.02, ly + 0.07, lw - 0.04, 0.48, fill_color=C_TEAL_BG)
    add_textbox(slide, rx + 0.18, ly + 0.10, lw - 0.36, 0.42,
                "[teal]**器件端：300 K 单级帕尔贴制冷停滞二十年**[/teal]",
                size_pt=12.4, color=C_TEAL_DARK, bold=True, anchor=MSO_ANCHOR.MIDDLE)

    add_rect(slide, rx + 0.18, ly + 0.68, 2.68, 0.90, fill_color=C_BG, border_color=C_BORDER, rounded=True, radius=0.06)
    add_textbox(slide, rx + 0.28, ly + 0.72, 2.48, 0.42, "[teal]**65–72 K**[/teal]", size_pt=16.5, bold=True)
    add_textbox(slide, rx + 0.28, ly + 1.15, 2.48, 0.36, "商用单级 TEC（*T*_{h} = 300 K）Δ*T*_{max}", size_pt=9.0, color=C_TEXT2)

    add_rect(slide, rx + 3.00, ly + 0.68, 2.68, 0.90, fill_color=C_BG, border_color=C_BORDER, rounded=True, radius=0.06)
    add_textbox(slide, rx + 3.10, ly + 0.72, 2.48, 0.42, "[navy]**220–240 K**[/navy]", size_pt=16.5, bold=True)
    add_textbox(slide, rx + 3.10, ly + 1.15, 2.48, 0.36, "冷端真实服役温区（90% 室温峰缺测）", size_pt=9.0, color=C_TEXT2)

    add_bullets(slide, rx + 0.18, ly + 1.72, lw - 0.36, 2.62, [
        "**亚室温冷端盲测**：商用 ZEM/LFA 多始于 300 K，名义 ≤310 K 峰值中高达 90% 属左边界删失，冷端滚降特性无从验证。",
        "**配对 n 型木桶短板**：n-Bi_{2}Te_{3-x}Se_{x} 长期滞后（中位 *zT*_{300K} = 0.93），仅提升 p 腿在器件端被耦合优值公式大幅稀释。",
        "**计量与界面双重折损**：41.9% 文献未报电热测试方向，叠加常数 *L*_{0} 扣热导与接触电阻、游离 Te 老化退化，进一步拉大材料—器件鸿沟。",
    ], size_pt=10.2, bullet_color=C_TEAL, space_after=8.0, line_spacing=1.22)

    # Central VS Collision Badge
    vs = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(6.35), Inches(2.86), Inches(0.63), Inches(0.63))
    vs.fill.solid()
    vs.fill.fore_color.rgb = C_NAVY
    vs.line.color.rgb = C_WHITE
    vs.line.width = Pt(2.0)
    vs.shadow.inherit = False
    vtf = vs.text_frame
    vtf.vertical_anchor = MSO_ANCHOR.MIDDLE
    vp = vtf.paragraphs[0]
    vp.alignment = PP_ALIGN.CENTER
    append_rich_runs(vp, "脱节", 11.5, color=C_WHITE, bold=True)

    # Bottom Core Science Question Banner (y=5.64..7.04)
    add_rect(slide, 0.42, 5.64, 12.49, 1.40, fill_color=C_NAVY, rounded=True, radius=0.04)
    add_rect(slide, 0.42, 5.68, 0.09, 1.32, fill_color=C_AMBER)
    add_textbox(slide, 0.68, 5.74, 12.00, 0.32,
                "**本综述回答的三大核心科学问题**",
                size_pt=11.4, color=RGBColor(0xF6, 0xD5, 0x8E), bold=True)
    qs = [
        ("01  历史演化轨迹", "四十年间 p-BST 峰值温度究竟如何迁移？高 *zT*_{max} 为何在制冷温窗引发排名倒挂？"),
        ("02  物理与计量边界", "剔除各向异性、左删失与非弹性洛伦兹偏差后，谁决定 *T*_{max}、谁决定绝对 *zT*_{300K}？"),
        ("03  制冷协同路线", "如何将 *T*_{max} 精准拉回 300–325 K 并匹配 n 腿与界面，突破 Δ*T*_{max} ≥ 85 K？"),
    ]
    qw = 3.88
    qgap = 0.18
    for i, (qt, qd) in enumerate(qs):
        qx = 0.68 + i * (qw + qgap)
        add_rect(slide, qx, 6.10, qw, 0.82, fill_color=C_NAVY_CARD, border_color=C_STEEL, border_pt=0.6, rounded=True, radius=0.06)
        add_textbox(slide, qx + 0.12, 6.14, qw - 0.24, 0.24, f"**{qt}**", size_pt=9.8, color=C_WHITE, bold=True)
        add_textbox(slide, qx + 0.12, 6.38, qw - 0.24, 0.50, qd, size_pt=8.7, color=C_SUB_LIGHT, line_spacing=1.15)

    set_notes(slide,
              "这一页直击热电领域二十年来的核心悖论。左侧看材料端，2008年后纳米结构化与重掺杂将p型BST标称峰值推至1.86至1.97，却把中位峰温从320至350K推高至373K以上，在室温下反而压低赛贝克系数并抬高电子热导。右侧看器件端，热端300K单级制冷冷端工作于220至240K，叠加亚室温缺测、n型短板与表征误差，商用温差停滞在65至72K。底部凝练了本综述重点回答的三大科学命题。")


def build_slide_03_methodology(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 3, 16,
        "语料规模与三轨分层方法：从 379 篇文献到四维物理审计",
        "构建 Crossref/OpenAlex 双重核验开放数据库，以严格分层轨道剥离表征噪声与发表偏倚",
        "02 · 语料方法",
        accent_color=C_STEEL
    )

    # Left Card: 4-Stage Screening Funnel (x=0.42..6.62, y=1.00..7.06)
    fx, fy, fw, fh = 0.42, 1.00, 6.20, 6.06
    add_card(slide, fx, fy, fw, fh, fill=C_WHITE, border=C_BORDER,
             accent_color=C_STEEL, accent_pos="top", accent_thick=0.06, rounded=True, radius=0.03)
    add_textbox(slide, fx + 0.20, fy + 0.14, fw - 0.40, 0.34,
                "**四级证据筛选漏斗与三轨分层体系（1980–2026）**",
                size_pt=11.8, color=C_NAVY, bold=True)

    tiers = [
        (5.76, C_NAVY, "Level 1 · 原始文献池", "379 篇原始研究", "390 条核验 DOI（含 11 综述/方法学）· 正文引用 341 篇 · 10+ 出版商"),
        (5.26, C_STEEL, "Level 2 · 全定量数据库", "215 条定量记录", "覆盖 201 篇文献（190 p-BST + 19 n-BTS + 6 二元 Bi_{2}Te_{3} 基线）"),
        (4.76, C_TEAL, "Level 3 · 高可信全文核心", "159 条核心记录", "145 p-BST · 全文逐条核验 · 剔除摘要级与 ±5% 代数闭合超阈记录"),
        (4.26, C_AMBER, "Level 4 · 严格同向子集", "103 条同向记录", "93 p-BST · 电输运（*S*, σ）与热输运（κ）严格沿同一晶向/压制轴实测"),
    ]
    ty = fy + 0.60
    for idx, (tw, tcol, ttag, tnum, tdesc) in enumerate(tiers):
        tx = fx + (fw - tw) / 2.0
        th = 0.94
        add_rect(slide, tx, ty, tw, th, fill_color=tcol, rounded=True, radius=0.09)
        add_textbox(slide, tx + 0.16, ty + 0.07, tw - 0.32, 0.26,
                    f"**{ttag}**", size_pt=9.2, color=RGBColor(0xDC, 0xE8, 0xF2), bold=True)
        add_textbox(slide, tx + 0.16, ty + 0.31, tw - 0.32, 0.30,
                    f"**{tnum}**", size_pt=14.2, color=C_WHITE, bold=True)
        add_textbox(slide, tx + 0.16, ty + 0.63, tw - 0.32, 0.26,
                    tdesc, size_pt=8.2, color=RGBColor(0xEE, 0xF4, 0xFA))
        if idx < 3:
            tri = slide.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,
                                         Inches(fx + fw / 2.0 - 0.12), Inches(ty + th + 0.03),
                                         Inches(0.24), Inches(0.11))
            tri.rotation = 180.0
            tri.fill.solid()
            tri.fill.fore_color.rgb = C_BORDER
            tri.line.fill.background()
            tri.shadow.inherit = False
        ty += th + 0.18

    # Bottom Complementary Benchmarks Bar inside Funnel Card
    by = fy + 5.14
    add_rect(slide, fx + 0.20, by, 2.82, 0.76, fill_color=C_STEEL_BG, border_color=C_STEEL, border_pt=0.6, rounded=True, radius=0.08)
    add_textbox(slide, fx + 0.30, by + 0.07, 2.62, 0.28, "[steel]**48 条完整 *zT*(*T*) 曲线**[/steel]", size_pt=10.6, bold=True)
    add_textbox(slide, fx + 0.30, by + 0.36, 2.62, 0.34, "398 个未外推实测点，用于跨温窗梯形积分对比", size_pt=8.2, color=C_TEXT2)

    add_rect(slide, fx + 3.16, by, 2.84, 0.76, fill_color=C_TEAL_BG, border_color=C_TEAL, border_pt=0.6, rounded=True, radius=0.08)
    add_textbox(slide, fx + 3.26, by + 0.07, 2.64, 0.28, "[teal]**15 组实测单级 TEC 器件**[/teal]", size_pt=10.6, bold=True)
    add_textbox(slide, fx + 3.26, by + 0.36, 2.64, 0.34, "含 11 组近室温模块 + 22 组反事实模拟基准", size_pt=8.2, color=C_TEXT2)

    # Right 2x2 Audit Dimension Cards (x=6.80..12.91, y=1.00..7.06)
    ax0, ay0 = 6.80, 1.00
    aw, ah, agap = 2.98, 2.95, 0.15
    audits = [
        ("维度一 · 各向异性同向核验", C_NAVY, C_STEEL_BG,
         "严格区分四类测试轴向",
         [
             "108 条（50.2%）验证严格同向",
             "90 条（41.9%）完全未报测试方向",
             "识别 4 条跨轴风险，阻断 30–100% 虚高",
             "确保历史趋势与核心结论对轴向分层稳健",
         ]),
        ("维度二 · 边界删失与闭合审计", C_RED, C_RED_BG,
         "杜绝端点截断与图面误差",
         [
             "标记 300 K 起测左边界删失（总体 13.0%）",
             "揭示 ≤310 K 峰值删失率高达 90%（18/20）",
             "执行 ±5% 代数闭合（72/74 条通过）",
             "量化多剂量择优（*m* = 4.13）赢家诅咒",
         ]),
        ("维度三 · SPB 与非弹性洛伦兹", C_TEAL, C_TEAL_BG,
         "统一物理模型重算全量输运",
         [
             "精确求解费米-狄拉克 *L*_{SPB}、*m*_{d}^{∗}、μ_{W} 与 *B*_{SPB}",
             "严格绑定 *T*(*S*_{max}) 核算 Goldsmid–Sharp 带隙",
             "扫描非弹性因子 *f* = *L*/*L*_{SPB} ∈ [0.70, 1.00]",
             "审计 47 组配对 κ_{L} 降幅的符号稳健性",
         ]),
        ("维度四 · p–n 耦合制冷映射", C_AMBER, C_AMBER_BG,
         "材料优值直通单级帕尔贴温差",
         [
             "采用 *zT*_{couple} = [(√*zT*_{p}+√*zT*_{n})/2]^{2} 消除单腿虚估",
             "联立自洽二次冷端方程求解理想上限",
             "商用 n 腿敏感带 *zT*_{n} ∈ [0.70, 0.90] 标定误差",
             "量化室温锚定相对右移合金的净温差收益",
         ]),
    ]
    for idx, (atitle, acol, abg, asub, abuls) in enumerate(audits):
        r, c = divmod(idx, 2)
        cx = ax0 + c * (aw + agap)
        cy = ay0 + r * (ah + agap)
        add_card(slide, cx, cy, aw, ah, fill=C_WHITE, border=C_BORDER,
                 accent_color=acol, accent_pos="top", accent_thick=0.06, rounded=True, radius=0.04)
        add_rect(slide, cx + 0.02, cy + 0.06, aw - 0.04, 0.44, fill_color=abg)
        add_textbox(slide, cx + 0.14, cy + 0.09, aw - 0.28, 0.38, f"**{atitle}**",
                    size_pt=10.4, color=acol if acol != C_AMBER else C_AMBER_DARK, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        add_textbox(slide, cx + 0.14, cy + 0.56, aw - 0.28, 0.26, asub,
                    size_pt=9.0, color=C_NAVY, bold=True)
        add_bullets(slide, cx + 0.14, cy + 0.86, aw - 0.26, ah - 0.96, abuls,
                    size_pt=9.2, color=C_TEXT, bullet_color=acol, space_after=4.5, line_spacing=1.18)

    set_notes(slide,
              "为将四十年峰值迁移建立在可复现数据基石上，我们构建了左侧四级漏斗与右侧四维物理审计体系。语料经Crossref与OpenAlex双重核验，由379篇原始研究与390条DOI出发，筛出215条定量记录、159条全文高可信核心及103条严格同向核心子集，并数字化48条未外推完整曲线与15组实测单级器件。右侧四维审计逐一核验各向异性、左删失闭合、非弹性洛伦兹与p-n耦合制冷，确保结论稳健可查。")


def build_slide_14_strategy_matrix(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 14, 16,
        "室温拉回策略对比矩阵：四类物理范式与 n 型协同定量收益",
        "横向评估机制本质、载流子与微结构窗口、实证 ΔT_{max} 偏移收益及工程放大局限",
        "05 · 策略矩阵",
        accent_color=C_STEEL
    )

    rows, cols = 5, 5
    tbl_shape = slide.shapes.add_table(rows, cols, Inches(0.42), Inches(1.00), Inches(12.49), Inches(5.00))
    tbl = tbl_shape.table
    col_ws = [1.95, 2.75, 2.35, 2.65, 2.79]
    for ci, cw in enumerate(col_ws):
        tbl.columns[ci].width = Inches(cw)
    row_hs = [0.48, 1.12, 1.14, 1.12, 1.14]
    for ri, rh in enumerate(row_hs):
        tbl.rows[ri].height = Inches(rh)

    headers = ["策略范式", "核心物理机制", "目标电子 / 微结构窗口", "实证 Δ*T*_{max} 与 *zT*_{300K} 收益", "代表体系与工程局限"]
    for ci, htxt in enumerate(headers):
        cell = tbl.cell(0, ci)
        style_cell(cell, f"**{htxt}**", size_pt=10.2, color=C_WHITE, bold=True, fill=C_NAVY, align=PP_ALIGN.CENTER)
        set_cell_borders(cell, "1B4F72", "6350")

    data = [
        (
            "[teal]**范式一**[/teal]\n[teal]精准载流子回拉与缺陷退火[/teal]",
            "过量 Te 补偿、打印/烧结后热退火或有序空位调控，压低本征 Sb_{Te}^{′} 反位受主浓度",
            "*p*_{H} = 1.8–2.8×10^{19} cm^{-3}\n*S*_{300K} = 210–245 μV K^{-1}\n锁定费米能级至室温窗",
            "Δ*T*_{max} 左移 **−50 至 −99 K**\n*zT*_{300K} = **0.93–1.28**\n室温保持率 *R*_{RT} ≥ 0.95",
            "Qiu 2019 (SLM)、Cao 2025 (ZM)、Nozariasbmarz 2020；[red]局限[/red]：游离过量 Te 老化易生成高阻 NiTe 界面层"
        ),
        (
            "[steel]**范式二**[/steel]\n[steel]位错与半共格声子工程[/steel]",
            "液相排碲致密低角晶界位错阵列、半共格纳米析出与 2D 范德华界面选择性散射中频声子",
            "κ_{res,SPB} ≤ 0.45 W m^{-1} K^{-1}\n保全基面空穴平均自由程\n非对称非弹性下符号稳健",
            "峰温锚定 **320–348 K**\n*zT*_{300K} = **1.25–1.72^{∗}**\n配对 κ_{res} 降幅经得起非弹性检验",
            "Kim 2015^{∗}、Deng 2018、Tan 2024、Jin 2024；[red]局限[/red]：工艺放大均匀性难控，须补齐严格同向测试"
        ),
        (
            "[navy]**范式三**[/navy]\n[navy]织构重构与基面迁移率恢复[/navy]",
            "热锻、多道次热挤压动态再结晶或增材定向凝固重塑 (00*l*) 基面取向，消除随机晶粒损耗",
            "取向因子 *F*_{00l} / *F*_{hk0} ≈ 0.85–0.90\nμ_{W} ≥ 500 cm^{2} V^{-1} s^{-1}\n同步引入纳米亚晶界",
            "全库最低工艺中位 *T*_{max} = **324.0 K**\n最高工艺中位 *zT*_{300K} = **1.31**\n不扰动 *p*_{H} 直接抬升 *B*_{SPB}",
            "Shen 2010、Zhu 2013、Qiu 2019、Sun 2023；[red]局限[/red]：强织构样品易发跨轴误测，须全张量同向标定"
        ),
        (
            "[amber]**范式四**[/amber]\n[amber]宽温平台与 n 型腿协同突破[/amber]",
            "p 腿稳态 Bi:Sb 缺陷抑制构筑宽平台；n-BTS 经快速挤压、Cu 插层与晶格平整化抑制类施主效应",
            "p 腿 *p*_{H} ≈ 2.5–3.0×10^{19} cm^{-3}\nn 腿强织构 + 抑制 V_{Te}^{••} 施主\n或引入 Mg_{3}(Bi,Sb)_{2} 替代",
            "p 腿 *zT*_{avg}(300–450 K) ≥ **1.25**\nn-BTS *zT*_{300K} 跃升至 **1.10–1.42**\n提升 *zT*_{n} 净增 **+8–10 K** 温差",
            "Zhao 2025、Li 2024/2026、Liu 2025、Yang 2022；[red]局限[/red]：器件集成须精确匹配截面积与扩散阻挡层"
        ),
    ]

    for ri, row in enumerate(data, start=1):
        bg = C_WHITE if ri % 2 == 1 else C_ROW_ALT
        for ci, val in enumerate(row):
            cell = tbl.cell(ri, ci)
            style_cell(cell, val, size_pt=9.2 if ci > 0 else 9.6,
                       color=C_TEXT, fill=bg,
                       align=PP_ALIGN.CENTER if ci == 0 else PP_ALIGN.LEFT,
                       pad_lr=0.09, pad_tb=0.05)
            set_cell_borders(cell, "D5DCE4", "6350")

    # Bottom Synthesis Ribbon (y=6.12..7.04)
    add_rect(slide, 0.42, 6.12, 12.49, 0.92, fill_color=C_TEAL_BG,
             border_color=C_TEAL, border_pt=1.0, rounded=True, radius=0.05)
    add_rect(slide, 0.42, 6.16, 0.08, 0.84, fill_color=C_TEAL)
    add_textbox(slide, 0.64, 6.18, 12.10, 0.28,
                "[teal]**最优工程集成路径（面向下一代近室温固态制冷）**[/teal]",
                size_pt=10.6, bold=True)
    add_textbox(slide, 0.64, 6.46, 12.10, 0.52,
                "优先将 **[navy]稳态化学计量锁峰（范式一，规避游离 Te）[/navy]** 与 **[navy]热变形基面织构恢复（范式三）[/navy]**、**[navy]半共格位错声子散射（范式二）[/navy]** 协同集成，同步配对 **[amber]低类施主效应织构 n-BTS 或 Mg_{3}(Bi,Sb)_{2} 腿（范式四）[/amber]**，实现高 *B*_{SPB} 与长时界面可靠性的双重保障。",
                size_pt=9.6, color=C_TEXT, line_spacing=1.20)

    set_notes(slide,
              "这一页横向对比了2018至2026年四类室温拉回策略与n型匹配进展。范式一通过退火或化学计量回调空穴浓度，可左移50至99K，但须防范游离过量Te老化生成高阻NiTe界面层。范式二依托位错阵列与半共格界面，在非弹性边界下稳健降热导；范式三经热变形重建基面织构，斩获全库最低中位峰温324K与最高室温zT 1.31；范式四同步补齐n型短板。底部总结了面向实用制冷的四维协同最优路径。")


def build_slide_15_roadmap(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 15, 16,
        "2026–2035 协同路线图：材料—表征—器件三阶段跃迁至 ΔT_{max} ≥ 85 K",
        "对齐综述表 4 定量指标，分阶段破解亚室温盲区、n 型短板与接触界面退化瓶颈",
        "06 · 协同路线图",
        accent_color=C_TEAL
    )

    # Top 3-Stage Clean Rounded Timeline Pills connected by crisp arrows (y=1.00..1.56)
    stages_hdr = [
        ("阶段一 · 2026–2028（短期）", "计量规范化与室温稳态基线夯实", C_STEEL),
        ("阶段二 · 2028–2031（中期）", "p/n 同步匹配与低阻长寿界面突破", C_TEAL),
        ("阶段三 · 2031–2035（长期）", "高通量协同与 ΔT_{max} ≥ 85 K 商业化", C_NAVY),
    ]
    sw = 3.97
    sgap = 0.29
    for i, (st_yr, st_sub, st_col) in enumerate(stages_hdr):
        sx = 0.42 + i * (sw + sgap)
        add_rect(slide, sx, 1.00, sw, 0.56, fill_color=st_col, rounded=True, radius=0.14)
        add_textbox(slide, sx + 0.16, 1.03, sw - 0.32, 0.26,
                    f"**{st_yr}**", size_pt=10.6, color=C_WHITE, bold=True)
        add_textbox(slide, sx + 0.16, 1.28, sw - 0.32, 0.24,
                    st_sub, size_pt=8.7, color=RGBColor(0xE2, 0xEE, 0xF8))
        if i < 2:
            arr = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW,
                                         Inches(sx + sw + 0.055), Inches(1.18),
                                         Inches(0.18), Inches(0.20))
            arr.fill.solid()
            arr.fill.fore_color.rgb = C_MUTED
            arr.line.fill.background()
            arr.shadow.inherit = False

    # Three Stage Pillar Cards (y=1.66..5.60, h=3.94)
    pillars = [
        (C_STEEL, "短期核心抓手（规范与基线）", [
            "**填补亚室温盲区**：推行 **200–400 K** 全温段交叠测试（PPMS/Harman + ZEM/LFA），彻底消除 300 K 左边界删失。",
            "**推行透明计量规范**：凡宣称 *zT*_{RT} > 1.3 须提供严格同向全张量数据、±5% 闭合检验与非弹性 *f* ∈ [0.70, 1.00] 界。",
            "**杜绝统计虚高**：报告平行样品方差与机器可读原始曲线，遏制多剂量择优带来的赢家诅咒。",
            "**稳态锁峰替代游离 Te**：通过精准 Bi:Sb 化学计量与后退火将 *p*_{H} 锁定在 1.8–2.8×10^{19} cm^{-3}。",
        ]),
        (C_TEAL, "中期核心抓手（匹配与界面）", [
            "**p 腿品质因子跃升**：强织构多晶 + 半共格位错网络推动 μ_{W} ≥ 500 cm^{2} V^{-1} s^{-1}、κ_{res} ≤ 0.45、*B*_{SPB} ≥ 0.90。",
            "**补齐 n 型短板**：快速挤压与 Cu 插层晶格平整化 n-BTS（或 Mg_{3}(Bi,Sb)_{2}）实现 *zT*_{avg,n}(250–320 K) ≥ 1.1–1.2。",
            "**超低阻扩散阻挡层**：开发 GeNi / 难熔阻挡层与免切割键合工艺，严控比接触电阻率 ρ_{c} ≤ 2 μΩ cm^{2}。",
            "**千小时服役验证**：抑制脆性 NiTe 界面相生长，确保 >1000 h 热循环后性能漂移 <3%。",
        ]),
        (C_NAVY, "长期核心抓手（集成与跃迁）", [
            "**AI 与高通量协同闭环**：融合全张量输运、缺陷演化与力学断裂韧性数据库，加速面向冷端积分的逆向材料设计。",
            "**近净成形规模制造**：推进增材织构打印与高致密连续热挤压工艺，实现微/宏观热电臂低成本一致量产。",
            "**器件温差代际突破**：在 *T*_{h} = 300 K 下达成单级宏观 **Δ*T*_{max} ≥ 85 K**（冷端 ≤215 K）、微型 **≥78 K**，保持率 ≥82%。",
            "**高端场景落地**：赋能高速光通信模块、芯片局部热点消除与零制冷剂精密医疗固态制冷。",
        ]),
    ]
    for i, (pcol, phead, pbuls) in enumerate(pillars):
        px = 0.42 + i * (sw + sgap)
        add_card(slide, px, 1.66, sw, 3.94, fill=C_WHITE, border=C_BORDER,
                 accent_color=pcol, accent_pos="top", accent_thick=0.055, rounded=True, radius=0.03)
        add_textbox(slide, px + 0.16, 1.78, sw - 0.32, 0.30, f"**{phead}**",
                    size_pt=10.8, color=pcol, bold=True)
        add_bullets(slide, px + 0.15, 2.12, sw - 0.28, 3.38, pbuls,
                    size_pt=9.8, color=C_TEXT, bullet_color=pcol, space_after=8.0, line_spacing=1.22)

    # Bottom Quantitative Table 4 Dashboard (y=5.72..7.06, 5 tiles)
    add_rect(slide, 0.42, 5.72, 12.49, 1.34, fill_color=C_STEEL_BG,
             border_color=C_BORDER, border_pt=0.75, rounded=True, radius=0.03)
    add_textbox(slide, 0.58, 5.76, 12.10, 0.24,
                "**2026–2035 核心定量里程碑目标（对应综述 表 4）**",
                size_pt=9.6, color=C_NAVY, bold=True)
    tiles = [
        ("p 腿峰值锚定", "*T*_{max} ∈ [295, 325] K", "*zT*_{avg}(250–320 K) ≥ 1.4", C_TEAL),
        ("p 腿品质因子", "*B*_{SPB} ≥ 0.90", "μ_{W} ≥ 500 · κ_{res} ≤ 0.45", C_STEEL),
        ("配对 n 型腿", "*zT*_{avg,n} ≥ 1.1–1.2", "*T*_{max} ∈ [295, 330] K", C_AMBER_DARK),
        ("表征与开放数据", "200–400 K 必测", "同向 + ±5% 闭合 + 非弹性界", C_RED),
        ("单级制冷器件", "Δ*T*_{max} ≥ 85 K", "η_{ΔT} ≥ 82% · ρ_{c} ≤ 2 μΩ cm^{2}", C_NAVY),
    ]
    tw = 2.34
    tgap = 0.12
    for i, (t1, t2, t3, tc) in enumerate(tiles):
        tx = 0.56 + i * (tw + tgap)
        add_rect(slide, tx, 6.04, tw, 0.92, fill_color=C_WHITE, border_color=C_BORDER, border_pt=0.6, rounded=True, radius=0.06)
        add_rect(slide, tx + 0.03, 6.04, tw - 0.06, 0.045, fill_color=tc)
        add_textbox(slide, tx + 0.08, 6.10, tw - 0.16, 0.22, f"**{t1}**", size_pt=8.8, color=C_MUTED, align=PP_ALIGN.CENTER)
        add_textbox(slide, tx + 0.08, 6.32, tw - 0.16, 0.28, f"**{t2}**", size_pt=11.0, color=tc, bold=True, align=PP_ALIGN.CENTER)
        add_textbox(slide, tx + 0.08, 6.62, tw - 0.16, 0.28, t3, size_pt=8.1, color=C_TEXT2, align=PP_ALIGN.CENTER)

    set_notes(slide,
              "面向未来十年，我们将表4定量目标拆解为三阶段协同路线图。2026至2028年短期首要任务是补齐200至400K亚室温测试盲区、推行同向与非弹性洛伦兹计量规范，并以稳态化学计量替代易老化游离富Te。2028至2031年中期推动p腿品质因子达0.90、n腿室温均值达1.1至1.2、接触电阻率降至2微欧平方厘米以内。2031至2035年借力高通量设计与近净成形，实现单级温差突破85K的商业跃迁。")


def build_slide_16_conclusions_submission(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide, 16, 16,
        "核心学术结论与下一步顶刊投稿推进计划",
        "总结四项核心定量突破，明确 EES / Adv. Mater. / Prog. Mater. Sci. 投稿定位与清关清单",
        "07 · 总结与投稿",
        accent_color=C_NAVY
    )

    # Left Column: 4 Core Conclusions (x=0.42..6.54, y=1.00..7.06)
    conclusions = [
        ("01", "破解二十年停滞悖论", C_RED,
         "2008 年后纳米结构化与重掺杂将中位 *T*_{max} 推高至 373.0 K（*p*_{H} 升逾 3 倍），造成高 *zT*_{max} 陷阱（*R*_{RT} ρ = −0.856）及 300–350 K 制冷窗高达 −9 位的排名倒挂。"),
        ("02", "确立正交解耦设计铁律", C_TEAL,
         "电子简并度主导峰值温区（*S*_{300K} ρ = −0.601，严格 *E*_{g,GS} = 0.175 eV 与 *T*_{max} 无关），*B*_{SPB} 决定室温绝对上限（ρ = +0.840）；应先以 *p*_{H} 锁峰，再以 μ_{W}/κ_{L} 垂向拉升。"),
        ("03", "划定四大计量可信边界", C_AMBER_DARK,
         "常数 *L*_{0} 低估 κ_{res} 达 37.2%，仅 51.1%（24/47）配对降热导通过非对称非弹性考验；41.9% 缺失测试方向、90% 室温峰左删失及赢家诅咒亟待全行业纠偏。"),
        ("04", "打通 p–n 耦合制冷闭环", C_NAVY,
         "自洽耦合模型将 11 组近室温实测模块收敛于 72.0%–85.2% 保持率带；将 *T*_{max} 拉回 300–325 K 较右移高 *zT*_{max} 合金净增 +10–13 K，协同 n 腿与阻挡层剑指 Δ*T*_{max} ≥ 85 K。"),
    ]
    cy = 1.00
    ch = 1.42
    cgap = 0.125
    for num, ctitle, ccol, cbody in conclusions:
        add_card(slide, 0.42, cy, 6.12, ch, fill=C_WHITE, border=C_BORDER,
                 accent_color=ccol, accent_pos="left", accent_thick=0.065, rounded=True, radius=0.04)
        badge = add_rect(slide, 0.62, cy + 0.15, 0.42, 0.35, fill_color=ccol, rounded=True, radius=0.20)
        btf = badge.text_frame
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        append_rich_runs(bp, num, 11.0, color=C_WHITE, bold=True)
        add_textbox(slide, 1.14, cy + 0.14, 5.26, 0.35, f"**{ctitle}**",
                    size_pt=11.5, color=C_NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        add_textbox(slide, 0.62, cy + 0.54, 5.78, 0.80, cbody,
                    size_pt=9.7, color=C_TEXT, line_spacing=1.22)
        cy += ch + cgap

    # Right Top Card: Target Journal Positioning (x=6.74..12.91, y=1.00..4.18)
    rx, rw = 6.74, 6.17
    add_card(slide, rx, 1.00, rw, 3.16, fill=C_WHITE, border=C_BORDER,
             accent_color=C_STEEL, accent_pos="top", accent_thick=0.06, rounded=True, radius=0.03)
    add_textbox(slide, rx + 0.18, 1.12, rw - 0.36, 0.32,
                "**目标顶刊梯度与差异化投稿定位（已备 3 封定制 Cover Letter）**",
                size_pt=11.0, color=C_NAVY, bold=True)

    journals = [
        ("首选", "Energy & Environmental Science (RSC)", C_TEAL, C_TEAL_BG,
         "强聚焦固态制冷能效、破解二十年材料—器件鸿沟与 2026–2035 路线图；RSC 自有 2 子图免书面许可。"),
        ("备选 1", "Advanced Materials (Wiley-VCH)", C_STEEL, C_STEEL_BG,
         "主打 *R*-3*m* 各向异性—缺陷化学—*B*_{SPB} 解耦范式转移、四类室温回归微结构与配对 n-BTS 协同突破。"),
        ("备选 2", "Progress in Materials Science (Elsevier)", C_NAVY, C_BG,
         "定位四十年档案级长综述，突出三轨计量审计体系、完整定量基准表与 390 DOI 开放复现代码仓库。"),
    ]
    jy = 1.52
    for tag, jname, jcol, jbg, jdesc in journals:
        add_rect(slide, rx + 0.16, jy, rw - 0.32, 0.80, fill_color=jbg, border_color=C_BORDER, border_pt=0.5, rounded=True, radius=0.06)
        tp = add_rect(slide, rx + 0.24, jy + 0.10, 0.68, 0.28, fill_color=jcol, rounded=True, radius=0.25)
        ttf = tp.text_frame
        ttf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tp_p = ttf.paragraphs[0]
        tp_p.alignment = PP_ALIGN.CENTER
        append_rich_runs(tp_p, tag, 8.6, color=C_WHITE, bold=True)
        add_textbox(slide, rx + 1.00, jy + 0.08, rw - 1.24, 0.30, f"**{jname}**",
                    size_pt=10.0, color=C_NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        add_textbox(slide, rx + 0.24, jy + 0.40, rw - 0.48, 0.36, jdesc,
                    size_pt=8.5, color=C_TEXT2, line_spacing=1.15)
        jy += 0.86

    # Right Bottom Card: Submission Action Plan & Open Science (x=6.74..12.91, y=4.30..7.06)
    add_card(slide, rx, 4.30, rw, 2.76, fill=C_WHITE, border=C_BORDER,
             accent_color=C_TEAL, accent_pos="top", accent_thick=0.06, rounded=True, radius=0.03)
    add_textbox(slide, rx + 0.18, 4.42, rw - 0.36, 0.32,
                "**下一步投稿清关与开源复现推进清单**",
                size_pt=11.0, color=C_NAVY, bold=True)
    add_bullets(slide, rx + 0.18, 4.78, rw - 0.34, 2.20, [
        "**版权清关（Fig. 3 & Fig. 8 共 8 子图）**：其余 8 幅图与 TOC 为 100% 原创；Fig. 8c（CC BY 4.0）已免审，其余 7 子图（投 EES 仅 5 项）均在 STM 免费 3 图额度内，走 CCC RightsLink 清关。",
        "**重点修正 Fig. 8a 授权**：原刊实为 **CC BY-NC-ND 4.0**，正式投稿前须经 ScienceDirect RightsLink 获商业/组合许可并同步更新图注。",
        "**投稿套件齐备**：英文主稿（341 篇引用）、补充材料 S1–S5、10 幅 300+ DPI 图、TOC 图文摘要、6 位国际推荐审稿人已全部就位。",
        "**开源复现归档**：冻结全量核验脚本、390 DOI 文献数据库与制图代码仓库，同步发布 Zenodo / GitHub 永久 DOI。",
    ], size_pt=9.2, color=C_TEXT, bullet_color=C_TEAL, space_after=5.2, line_spacing=1.17)

    set_notes(slide,
              "最后总结四大核心学术结论与投稿计划。左侧概括了高zT_max陷阱、简并度与品质因子正交解耦、四大计量红线及p-n耦合制冷闭环。右侧明确顶刊梯队：首选RSC旗下EES，备选Adv. Mater.与Prog. Mater. Sci.，三封定制投稿信与六位审稿人框架均已完备。当前仅待通过RightsLink免费清关图3与图8的第三方子图，并修正图8a的CC BY-NC-ND许可图注，随后同步归档开源代码正式投稿。谢谢聆听！")


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)

    img_audit = []

    # Slide 1: Cover
    build_slide_01_cover(prs)

    # Slide 2: Core Paradox
    build_slide_02_paradox(prs)

    # Slide 3: Corpus & Methodology
    build_slide_03_methodology(prs)

    # Slide 4: Fig 1 (Wide AR = 2.429)
    img_audit.append(("Slide 4 / Fig 1", build_wide_figure_slide(
        prs, 4,
        "物理机制：R-3m 层状各向异性、缺陷化学与峰温迁移",
        "晶格范德华各向异性与三类 Kröger–Vink 缺陷杠杆共同支配载流子浓度与 zT(T) 峰温落位",
        "03 · 物理机制", C_TEAL,
        "Fig1_Crystal_Defects_Migration_Physics.png",
        kpis=[
            ("2–4×", "基面 / c 轴各向异性", "σ_{ab}/σ_{c} ≈ 2–4\nκ_{ab}/κ_{c} ≈ 1.5–2.5", C_STEEL),
            ("1.5–2.8", "室温最优 *p*_{H} 窗口", "单位：10^{19} cm^{-3}\n锁峰 295–325 K", C_TEAL),
            ("370–455 K", "重掺杂中温右移带", "压制双极但牺牲室温 |*S*|\n异化为中温发电合金", C_RED),
        ],
        takeaway_title="核心物理图像（图 1a–c）",
        takeaways=[
            "**层状键合各向异性 (a)**：五原子层（QL）内共价键强导电、层间 Te^{(1)}–Te^{(1)} 范德华隙弱耦合，造就显著基面输运优势。",
            "**三类 Kröger–Vink 路径 (b)**：本征 Sb_{Te}^{′} 反位推高空穴；过量 Te 抑制 V_{Te}^{••} 实现精准回调；形变类施主电子在 p-BST 中补偿空穴、在 n-BTS 中致过掺杂。",
            "**横向移峰 vs 垂向抬峰 (c)**：载流子简并度横向移动 *T*_{max}，而品质因子 *B*_{SPB} ∝ μ_{W}/κ_{L} 决定峰值垂直跃升高度。",
        ],
        note_text="图1勾勒了整篇综述的底层物理框架。图1a展示菱方R-3m结构的五原子层与弱范德华间隙，决定了基面电导率比c轴高2至4倍。图1b给出严格守恒的三类Kröger-Vink缺陷路径：本征锑占碲反位驱动空穴过掺杂；过量Te补偿将空穴浓度锁回1.5至2.8×10¹⁹ cm⁻³最佳室温窗；形变类施主电子在p型中补偿空穴、在n型中致过掺杂。图1c直观呈现简并度横向移峰与品质因子垂向抬峰的解耦关系。"
    )))

    # Slide 5: Fig 2 (Side AR = 1.499)
    img_audit.append(("Slide 5 / Fig 2", build_side_figure_slide(
        prs, 5,
        "四十年峰值迁移轨迹：从室温基线向 373 K 右移及双轨分化",
        "三轨分层一致证实 2008–2017 年峰值系统性右移，而 2018–2026 年分化为回拉与中温两条路径",
        "03 · 历史演化", C_NAVY,
        "Fig2_Historical_Peak_Migration.png",
        kpis=[
            ("350 → 373 K", "2008–2017 中位 *T*_{max}", "三轨完全一致跃升\n配对中位漂移 +40.0 K", C_RED),
            ("355 vs 373 K", "2018–2026 双轨分化", "全库/核心回落至 355 K\n严格同向仍滞留 373 K", C_TEAL),
        ],
        takeaway_title="三轨时代演进定量统计（表 2）",
        takeaways=[
            "**1980–2007 室温基线**：单晶与早期粉末冶金稳锚 320–350 K（*p*_{H} = 0.93×10^{19} cm^{-3}，核心 *zT*_{300K} = 1.00，*R*_{RT} = 0.877）。",
            "**2008–2017 右移浪潮**：纳米结构化推动中位 *zT*_{max} 跃至 1.24–1.30，但中位 *p*_{H} 暴增至 2.90×10^{19} cm^{-3}，将 *T*_{max} 推高至 373 K。",
            "**2018–2026 双向分化**：核心中位回落至 355 K，然中温 TEG 体系仍主导严格同向子集（373 K），拉大 *zT*_{max} 与 *zT*_{300K} 剪刀差。",
            "**室温左移象限突围**：25 条主动拉回样本将 *T*_{max} 锁在 **320 K**（*R*_{RT} = 1.00），室温 *zT*_{300K} = **1.18** 反超高温右移群体（1.145）。",
        ],
        note_text="图2汇总了1980至2026年177条p型BST峰值温度演变轨迹。2008年是清晰分水岭：早期区熔和热挤压基线中位峰温稳在350K，空穴浓度低于1×10¹⁹ cm⁻³；而2008至2017年纳米结构化浪潮将空穴浓度推高逾三倍至2.90×10¹⁹ cm⁻³，三条轨道中位峰温一致跃升至373K，配对漂移达+40K。2018年以来出现双轨分化，核心中位回落至355K但同向子集仍在373K，唯独主动锚定室温的25条记录实现室温性能反超。",
        fig_caption="图 2：177 条 p-BST 峰值温度散点演化 (a)、三轨时代箱线对比 (b) 及核心 *zT*_{max} 与 *zT*_{300K} 剪刀差 (c)"
    )))

    # Slide 6: Fig 3 (Side AR = 1.501)
    img_audit.append(("Slide 6 / Fig 3", build_side_figure_slide(
        prs, 6,
        "2008–2017 纳米结构化图谱：多尺度声子散射与右移微结构根源",
        "各类微结构均旨在压低晶格热导率 κ_{L}，但对反位缺陷与 Te 挥发的差异化扰动诱发了峰温分叉",
        "03 · 历史演化", C_AMBER_DARK,
        "Fig3_Nanostructuring_Phonon_Scattering_Overview.png",
        kpis=[
            ("+50 K 漂移", "Poudel 2008 球磨块体", "*T*_{max}: 323 → 373 K\n*zT*_{max} 1.40 / *zT*_{298K} 1.20", C_RED),
            ("1.86 @ 320 K", "Kim 2015 液相排碲位错", "低角晶界致密位错阵列\n保持室温峰同时大幅降 κ_{L}", C_TEAL),
        ],
        takeaway_title="四大代表微结构与峰温响应",
        takeaways=[
            "**球磨热压纳米晶 (a)**：随机纳米晶粒与富 Sb 析出实现宽频声子散射（*zT*_{max} = 1.40），但高能球磨缺陷使峰温右移 +50 K 至 373 K。",
            "**热锻动态再结晶 (b)**：原位纳米畴与高基面织构协同，将峰值牢牢保持于 300–320 K（*zT*_{300K} = 1.32），奠定室温低峰温工艺典范。",
            "**液相压实排碲位错 (c)**：低角度晶界原位构筑半共格位错阵列，在不推高 *p*_{H} 前提下强散射中频声子，锚定 320 K 创纪录峰值。",
            "**湿化学纳米复合界面 (d)**：纳米片与石墨烯/氧化物复合界面虽可降热导，但极易引入氧化杂质与反位失衡，推动全领域峰温上移。",
        ],
        note_text="图3精选了2008至2017年四类代表性多尺度声子散射微结构。图3a为Poudel等经典球磨热压纳米晶，虽将峰值zT拉至1.40，但峰温相对区熔晶锭右移整整50K至373K。图3b热锻动态再结晶原位纳米畴与图3c液相排碲致密位错阵列则提供宝贵反例，在压低晶格热导同时牢牢保住300至320K室温峰。图3d溶剂热与石墨烯复合界面虽构思精巧，却常伴随反位失衡与化学计量扰动，加剧十年间的整体右移趋势。",
        fig_caption="图 3：(a) 球磨纳米晶 [14] · (b) 热锻原位纳米畴 [33] · (c) 液相排碲位错阵列 [17] · (d) 溶剂热石墨烯复合 [165]"
    )))

    # Slide 7: Fig 4 (Side AR = 1.342)
    img_audit.append(("Slide 7 / Fig 4", build_side_figure_slide(
        prs, 7,
        "“高 zT_{max} 陷阱”实证：室温保持率塌缩与制冷温窗排名倒挂",
        "48 条未外推完整 zT(T) 曲线数值积分证实：推高 T_{max} 无峰值增益，反致近室温窗排名暴跌",
        "03 · 历史演化", C_RED,
        "Fig4_High_zTmax_Trap_and_Integrals.png",
        kpis=[
            ("ρ = −0.856", "*T*_{max} vs 室温保持率 *R*_{RT}", "*p* = 8.26×10^{-24} (*n* = 79)\n*zT*_{300K}: ρ = −0.251 (*p*=0.026)", C_RED),
            ("−9 / +4 位", "300–350 K 窗排名倒挂", "重 Cu 右移合金暴跌 −9/−8 位\n室温锚定合金跃升 +4/+3 位", C_TEAL),
        ],
        takeaway_title="跨温窗定量证伪结论（图 4a–d）",
        takeaways=[
            "**推高峰温零峰值红利 (b)**：高可信 p-BST 核心中 *T*_{max} 与 *zT*_{max} 无统计相关（ρ = +0.032, *p* = 0.714, *n* = 132），右移并不能抬高可达峰值天花板。",
            "**陡峭室温保持率惩罚 (a)**：高温右移象限（*N* = 57, 中位 380 K）中位 *R*_{RT} 骤降至 0.858；室温左移象限（*N* = 25, 320 K）保持率 1.00，*zT*_{300K} 反超。",
            "**右移曲线积分坍塌 (c–d)**：按 300–350 K 积分 *zT*_{avg} 重排，Lee 2022 重 Cu 掺杂（450/425 K）暴跌 −9/−8 位；Qin 2022（473 K）*zT*_{avg} 仅 0.701。",
            "**室温锚定样品逆势跃升 (d)**：Nozariasbmarz Type(I)-p（323 K, *zT*_{avg} = 1.264）飙升 +4 位；SLM 退火（Qiu 2019）与缺陷抑制（Zhao 2025）各升 +3 位。",
        ],
        note_text="图4给出高zT_max陷阱的定量实证。图4a和4b检验高可信核心：峰温越高，室温保持率呈极显著单调塌缩，相关系数达−0.856，绝对室温zT同步走低，而峰温对可达峰值zT_max毫无统计红利。更醒目的是图4c和4d对48条未外推曲线的数值积分：改按300至350K近室温窗均值重排后，重铜掺杂等右移合金排名暴跌8至9位，而316至323K室温锚定样品逆势跃升3至4位，直观揭示评价指标错位的代价。",
        fig_caption="图 4：*R*_{RT} 与 *zT*_{300K} 相关性 (a–b)、未外推全温曲线对比 (c) 及 27 条曲线跨温窗排名倒挂斜率图 (d)"
    )))

    # Slide 8: Fig 5 (Side AR = 1.360)
    img_audit.append(("Slide 8 / Fig 5", build_side_figure_slide(
        prs, 8,
        "电子输运重评估：简并度主导峰温、Pisarenko 基准与带隙证伪",
        "统一单抛物线能带（SPB）重构证实：载流子简并度决定峰温位置，而非 Goldsmid–Sharp 带隙",
        "04 · 输运重评估", C_NAVY,
        "Fig5_Degeneracy_Pisarenko_Bandgap.png",
        kpis=[
            ("ρ = −0.601", "*T*_{max} vs *S*_{300K} 强负相关", "*p* = 1.21×10^{-8} (*n* = 75)\n与 *T*(*S*_{max}) 高度同步 ρ=+0.755", C_NAVY),
            ("1.26 m_{e}", "统一 Pisarenko 有效质量", "*n* = 49 (IQR 1.09–1.38 *m*_{e})\n严定 *E*_{g,GS} = 0.175 eV (*p*=0.512)", C_TEAL),
        ],
        takeaway_title="统一 SPB 电子诊断三定律（图 5a–d）",
        takeaways=[
            "**清晰室温电子窗口 (a–b)**：*T*_{max} 与 *p*_{H} 正相关（ρ = +0.363, *p* = 0.0051）、与 *S*_{300K} 强负相关；锚定 295–325 K 对应 *p*_{H} = 1.5–2.8×10^{19} cm^{-3}、*S*_{300K} = 210–245 μV K^{-1}。",
            "**六能谷 Pisarenko 基准 (c)**：49 条核验记录紧密汇聚于 *m*_{d}^{∗} = 1.26 *m*_{e} 基准线，少数高 *m*_{d}^{∗} 异常点（能带汇聚/能量过滤）仍受相同简并度移峰规律约束。",
            "**严格 Goldsmid–Sharp 界定 (d)**：*E*_{g,GS} = 2*e*|*S*_{max}|*T*(*S*_{max}) 必须绑定塞贝克峰温（较 *T*(*zT*_{max}) 系统高 20–75 K），22 条内峰曲线中位值 0.175 eV。",
            "**带隙非主导因子 (d)**：严格 *E*_{g,GS} 与 *T*_{max} 无统计相关（ρ = +0.148, *p* = 0.512），证伪“带隙拓宽主导峰温迁移”的普遍误判。",
        ],
        note_text="图5基于统一SPB模型厘清主导峰温迁移的物理根源。图5a与5b证实峰温与室温空穴浓度正相关、与室温赛贝克系数呈强负相关（ρ=−0.601），并与赛贝克峰温紧密同步；将峰温锁在295至325K对应清晰室温电子窗口。图5c确立1.26 m_e的统一Pisarenko基准。最关键的是图5d：严格基于赛贝克峰温计算的Goldsmid-Sharp带隙中位数为0.175 eV，与峰温无统计相关，证明主导迁移的是电子简并度而非带隙。",
        fig_caption="图 5：*T*_{max} 与 *p*_{H}、*S*_{300K} 相关性 (a–b)、49 条核心 Pisarenko 基准 (c) 及严格 *E*_{g,GS} 带隙审计 (d)"
    )))

    # Slide 9: Fig 6 (Wide AR = 2.547)
    img_audit.append(("Slide 9 / Fig 6", build_wide_figure_slide(
        prs, 9,
        "统一热输运解耦：常数 L_{0} 系统偏差与非弹性洛伦兹敏感性审计",
        "摒弃粗略自由电子极限 L_{0}，在 f = L/L_{SPB} ∈ [0.70, 1.00] 区间检验 47 组配对“降 κ_{L}”声称稳健性",
        "04 · 输运重评估", C_TEAL,
        "Fig6_Lorenz_Inelastic_Decoupling.png",
        kpis=[
            ("1.623×10^{-8}", "精确弹性 *L*_{SPB} 中位数", "单位：W Ω K^{-2} · 较 *L*_{0} 低 1/3\nIQR 1.586–1.655 (*n*=83)", C_STEEL),
            ("−37.2%", "常数 *L*_{0} 系统低估 κ_{res}", "均值低估 47.4% (*n*=69)\n制造 4 例非物理 κ_{res} ≤ 0", C_RED),
            ("51.1%", "非对称非弹性存活率", "仅 24/47 配对无条件稳健\n共同区间存活 72.3% (34/47)", C_TEAL),
        ],
        takeaway_title="统一热导解耦与正交增益诊断（图 6a–c）",
        takeaways=[
            "**常数 *L*_{0} 制造虚假超低 κ_{L} (a)**：沿用简并金属 *L*_{0} 扣除电子热导系统性压低残余热导 κ_{res} 达 37.2%，甚至在高电导样品中产生负值伪影。",
            "**非弹性散射严苛检验 (b)**：磁热霍尔实验表明非弹性散射可将真实 *L* 较 *L*_{SPB} 压低 10–30%；允许对照/改性具有不同 *f* 时，近半数（48.9%）温和 κ_{L} 降幅可翻转。",
            "**电热正交分解 (c)**：稳健降热导案例集中于致密位错阵列与半共格析出；顶尖室温样品同时实现 Δln μ_{W} 与 −Δln κ_{res,SPB} 双轴协同增益。",
        ],
        note_text="图6直击热导解耦中的长期方法学盲区。传统研究常套用简并极限L₀=2.45×10⁻⁸扣除电子热导，但图6a证实精确弹性L_SPB中位数仅1.623×10⁻⁸，沿用L₀会将残余热导系统低估37.2%，甚至制造4例负值伪影。图6b进一步引入非弹性散射扫描（f∈[0.70,1.00]），发现在非对称边界下47组配对降热导声称仅51.1%无条件存活。图6c正交分解表明，经得起非弹性考验的真实突破集中于位错阵列与半共格界面。"
    )))

    # Slide 10: Fig 7 (Wide AR = 2.675)
    img_audit.append(("Slide 10 / Fig 7", build_wide_figure_slide(
        prs, 10,
        "表征可信度边界：各向异性错配、左边界删失与多剂量赢家诅咒",
        "剔除跨轴混测、300 K 起测截断与顺序统计膨胀，为高 zT_{RT} 报道建立可审计计量防线",
        "04 · 输运重评估", C_RED,
        "Fig7_Data_Credibility_Audits.png",
        kpis=[
            ("41.9%", "未报测试轴向 (90/215)", "仅 50.2% (108) 严格同向\n跨轴混配可虚高 30–100%", C_RED),
            ("90.0%", "≤310 K 峰左删失 (18/20)", "全库删失率 13.0% (23/177)\n300 K 起测致冷端盲测", C_AMBER_DARK),
            ("m = 4.13", "单项研究平均改性剂量", "中位 4 组 · 最高 15 组 (*n*=48)\nσ=8% 下赢家诅咒 +8–10%", C_NAVY),
        ],
        takeaway_title="四大计量学审计核心发现（图 7a–c）",
        takeaways=[
            "**各向异性强制分级 (a)**：层状 BST 跨轴混配极易人为抬升 *zT*；即使里程碑工作 Kim 2015 材料级亦缺轴向说明，必须与同轴器件实测（81 K）严格分轨呈现。",
            "**300 K 左边界删失警示 (b)**：常规测试自 300 K 起步导致 90% 名义室温峰仅为单调下降端点上限，必须向 200 K 延伸连续扫描区分真实内峰。",
            "**±5% 闭合与赢家诅咒 (c)**：闭合校验修正 3 起原始错配（72/74 通过）；从 4–5 个带噪剂量中择优对比单一对照，仅噪声即可凭空虚增 +8–10% 表观增益。",
        ],
        note_text="图7量化了四大表征计量红线。图7a显示215条记录中41.9%完全未报电热测试方向，仅半数验证严格同向，而跨轴混配可将表观zT虚高30%至100%。图7b揭示了隐蔽的左边界删失：在名义峰温≤310K的p-BST记录中，高达90%仅为300K起测截断端点，亚室温冷端实为盲区。图7c进一步量化多剂量赢家诅咒：每篇研究平均测试4.13个改性剂量，在8%测试噪声下择优对比单一对照，仅统计偏倚即可虚增8%至10%。"
    )))

    # Slide 11: Fig 8 (Side AR = 1.691 -> wider left figure card 8.22 in)
    img_audit.append(("Slide 11 / Fig 8", build_side_figure_slide(
        prs, 11,
        "2018–2026 室温峰值锚定与 n 型匹配代表性微结构策略",
        "从反位缺陷精准抑制、增材强织构退火、半共格界面解耦到 Cu 插层热变形 n-BTS 协同突破",
        "05 · 室温策略", C_TEAL,
        "Fig8_RT_Pullback_Mechanisms_Overview.png",
        kpis=[
            ("−99 K 左移", "SLM 退火 (Qiu 2019)", "415 K → 316 K (*F*_{hk0}=0.90)\n*zT*_{300K}: 0.51 → 1.04 翻倍", C_TEAL),
            ("1.10–1.42", "先进 n-BTS *zT*_{300K}", "快速挤压 + Cu 范德华插层\n抑制类施主效应打破短板", C_STEEL),
        ],
        takeaway_title="四类室温锚定与 n 型协同实证",
        takeaways=[
            "**原子缺陷抑制 (a)**：无外源掺杂 Bi_{0.3}Sb_{1.7}Te_{3} 同步压低 Sb_{Te}^{′} 与 V_{Sb}^{′′′}，实现 *zT*_{300K} = 1.16 及 >70 K 单级实测制冷。",
            "**增材织构 + 后退火 (b)**：SLM 构建高取向柱状晶（*F*_{hk0} = 0.90），热退火减半 *p*_{H} 成功将峰值大幅左移 −99 K 至 316 K。",
            "**半共格纳米析出 (c)**：(Sb,Bi)_{2}Si_{2}Te_{6} 半共格界面选择性阻挡声子而保全空穴迁移，在非弹性边界下保持稳健降热导。",
            "**匹配 n 型腿突破 (d)**：热变形 + Cu 插层恢复基面强织构并抑制形变类施主电子注入，推动 n-BTS 室温 *zT* 追平 p 腿。",
        ],
        note_text="图8呈现2018至2026年将峰值拉回室温并补齐n型短板的四大微结构范式。图8a通过抑制本征反位与空位缺陷，在无外源掺杂Bi₀.₃Sb₁.₇Te₃中实现室温zT 1.16与超70K单级制冷。图8b利用选区激光熔化构建高取向柱状晶并退火，将峰温大幅左移99K至316K，室温zT翻倍。图8c以半共格纳米析出解耦声电输运。图8d经热变形与Cu插层抑制n-BTS类施主效应并重建织构，有效破除p/n失配瓶颈。",
        fig_w=8.22,
        fig_caption="图 8：(a) 缺陷抑制 BST [21] · (b) SLM 柱状晶退火 [20] · (c) 半共格析出界面 [208] · (d) Cu 插层织构 n-BTS [221]"
    )))

    # Slide 12: Fig 9 (Wide AR = 2.487)
    img_audit.append(("Slide 12 / Fig 9", build_wide_figure_slide(
        prs, 12,
        "工艺—机制协同全景：B_{SPB} 主导室温上限，工艺族决定峰温落位",
        "加权迁移率与残余热导的比值直接决定 zT_{300K}，确立“载流子锁峰 + 品质因子抬峰”正交准则",
        "05 · 室温策略", C_TEAL,
        "Fig9_Process_Mechanism_QualityFactor.png",
        kpis=[
            ("ρ = +0.840", "*B*_{SPB} vs *zT*_{300K}", "*p* = 2.22×10^{-18} (*n* = 65)\n*T*_{max} 与 μ_{W}/κ_{res} 统计独立", C_TEAL),
            ("324 K / 1.31", "热变形/热锻最佳工艺", "全库最低中位 *T*_{max}\n且获最高中位 *zT*_{300K}", C_NAVY),
            ("432", "高可信核心中位 μ_{W}", "cm^{2} V^{-1} s^{-1} (*n* = 75)\n中位 *B*_{SPB} = 0.526", C_STEEL),
        ],
        takeaway_title="工艺层级与配对左移森林图解析（图 9a–c）",
        takeaways=[
            "**正交解耦设计法则 (a–b)**：*B*_{SPB} ∝ μ_{W}/κ_{res,SPB} 与 *zT*_{300K} 呈极强单调正相关（ρ = +0.840），而 *T*_{max} 与 μ_{W}（*p*=0.124）、κ_{res}（*p*=0.222）独立，支持两步独立优化。",
            "**制备工艺族中位排序 (a)**：热变形/热锻（324 K, *zT*_{300K}=1.31）> 区熔/布里奇曼（350 K）> 液相烧结（355 K, 1.30）> 球磨 SPS（360 K）> 熔旋 SPS（374 K）。",
            "**配对左移杠杆验证 (c)**：森林图证实后退火、过量 Te 补偿、区熔（配对 −25 K）与热变形是实证最可靠的室温拉回抓手。",
        ],
        note_text="图9整合了高可信核心的工艺、机制与品质因子全景。图9a沿加权迁移率与SPB残余热导绘出等品质因子线，可见热变形与液相烧结将样品推向左上高B区域。图9b证实B_SPB与室温zT高度正相关（ρ=+0.840），而峰温与迁移率及晶格热导统计独立，确立“载流子锁峰、品质因子抬峰”正交设计律。图9c配对森林图进一步证实退火、过量Te补偿、区熔与热变形是最可靠左移抓手，热变形创下全库最低中位峰温324K。"
    )))

    # Slide 13: Fig 10 (Wide AR = 2.483)
    img_audit.append(("Slide 13 / Fig 10", build_wide_figure_slide(
        prs, 13,
        "从材料 zT_{RT} 到帕尔贴制冷：p–n 自洽耦合审计与反事实净收益",
        "11 组近室温单级模块高度收敛于 72%–85% 保持率包络带，室温锚定净增 +10–13 K 实用温差",
        "06 · 器件协同", C_NAVY,
        "Fig10_Device_Cooling_Codesign.png",
        kpis=[
            ("72.0–85.2%", "11 组近室温模块保持率", "宏观 127 对：77.3–85.2%\n微型 7–28 对：72.0–77.1%", C_NAVY),
            ("81.0 K", "Kim 2015 127 对实测", "占耦合上限 82.2% (98.5 K)\n同轴器件级独立验证", C_TEAL),
            ("+10–13 K", "室温锚定反事实净收益", "反超更高 *zT*_{max} 右移合金\n升级 *zT*_{n} 另增 +8–10 K", C_AMBER_DARK),
        ],
        takeaway_title="单级帕尔贴制冷映射三大定律（表 3 & 图 10a–c）",
        takeaways=[
            "**普适保持率与独立验证 (a)**：自洽 p–n 耦合消除单腿虚估；Kim 2015 127 对商用规格器件严格同轴实测 81.0 K（较商用晶锭 +11 K），规避材料跨轴争议。",
            "**室温锚定完胜右移高 *zT*_{max} (b)**：Type(I)-p（*zT*_{max}=1.30, 323 K）实用温差 71.4 K，反超右移 Ni 掺杂（*zT*_{max}=1.38, 433 K, 61.6 K）约 +10 K，超贫碲合金 +15 K。",
            "**n 腿杠杆与工程红线 (c)**：*zT*_{n,RT} 由 0.80→1.20 稳定贡献 +8–10 K；须统一 *T*_{h}=300 K 对比基准（350 K 凭空虚增 +17–20 K），并规避游离 Te 致 NiTe 老化。",
        ],
        note_text="图10将材料优值映射到单级帕尔贴制冷温差。图10a以自洽p-n耦合方程校验11组近室温模块，全部落于72.0%至85.2%窄幅保持率带；Kim 2015的127对模块同轴实测达81K，构成独立器件验证。图10b的22组反事实模拟证明，323K室温锚定材料虽标称峰值更低，实用制冷温差却反超右移高zT_max合金10至13K。图10c二维等高线揭示，将n腿从0.8提至1.2可稳定再增8至10K，是冲刺85K的关键钥匙。"
    )))

    # Slide 14: Strategy Comparison Matrix
    build_slide_14_strategy_matrix(prs)

    # Slide 15: 2026-2035 Roadmap
    build_slide_15_roadmap(prs)

    # Slide 16: Conclusions & Submission Plan
    build_slide_16_conclusions_submission(prs)

    os.makedirs(os.path.dirname(OUT_PPTX), exist_ok=True)
    prs.save(OUT_PPTX)
    print(f"Saved presentation: {OUT_PPTX} ({os.path.getsize(OUT_PPTX):,} bytes)")
    print(f"Total slides: {len(prs.slides)}, size: {prs.slide_width.inches:.3f} x {prs.slide_height.inches:.3f} in")

    # 1. Image Aspect Ratio Audit
    print("\n=== IMAGE ASPECT RATIO AUDIT ===")
    for label, (iw, ih, dw, dh) in img_audit:
        nat = iw / ih
        disp = dw / dh
        diff = abs(nat - disp)
        status = "OK" if diff < 0.005 else "DISTORTED!"
        print(f"  {label:18s}: native={nat:.4f} ({iw}x{ih}) -> disp={disp:.4f} ({dw:.2f}x{dh:.2f} in)  diff={diff:.5f} [{status}]")

    # 2. Stray Markup Leak Audit across all 16 slides
    print("\n=== STRAY MARKUP LEAK AUDIT ===")
    bad_patterns = [r"\[(?:teal|red|navy|steel|amber|muted|white)\]", r"\[/", r"\*\*", r"`", r"_\{", r"\^\{", r"_"]
    leaks = []
    for si, sl in enumerate(prs.slides, 1):
        texts = []
        for shp in sl.shapes:
            if shp.has_text_frame:
                texts.append(shp.text_frame.text)
            if shp.has_table:
                for row in shp.table.rows:
                    for cell in row.cells:
                        texts.append(cell.text_frame.text)
        joined = "\n".join(texts)
        for pat in bad_patterns:
            hits = re.findall(pat, joined)
            if hits:
                leaks.append((si, pat, hits[:5]))
    if leaks:
        for si, pat, hits in leaks:
            print(f"  LEAK Slide {si}: {pat} -> {hits}")
        raise RuntimeError("Stray markup found in slide text!")
    print("  Zero stray markup tokens across all 16 slides! [OK]")

    # 3. Speaker Notes Audit
    print("\n=== SPEAKER NOTES AUDIT (Target: 150-250 chars) ===")
    all_ok = True
    for i, sl in enumerate(prs.slides, 1):
        txt = sl.notes_slide.notes_text_frame.text.strip()
        non_ws = len(re.sub(r"\s+", "", txt))
        raw = len(txt)
        ok = (150 <= non_ws <= 250) and (150 <= raw <= 250)
        if not ok:
            all_ok = False
        flag = "OK" if ok else "OUT-OF-RANGE!"
        print(f"  Slide {i:2d}: non_ws={non_ws:3d}, raw={raw:3d}  [{flag}]")
    if not all_ok:
        raise RuntimeError("One or more speaker notes fell outside 150-250 char range!")
    print("\nALL AUDITS PASSED!")


if __name__ == "__main__":
    build_deck()
