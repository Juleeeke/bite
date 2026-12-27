#!/usr/bin/env python3
"""
1. Build publication-standardized Markdown: P型BiSbTe热电材料研究进展综述_期刊排版版.md
   (pointing to figures_en_pub/*_EN.png, synchronized panel letters, standardized physics notation)
2. Convert cleanly to journal-grade dual-column Typst source (.typ) embedding VECTOR PDF figures
   (figures_en_pub/*_EN.pdf), booktabs three-line tables, superscript citations, numbered display
   equations, odd/even running headers, and two-column hanging-indent references.
3. Compile to P型BiSbTe热电材料研究进展综述_期刊排版终稿.pdf via Typst 0.15+.
"""
import re
import subprocess
from pathlib import Path

BASE = Path("/Users/juleyau/code/综述/gemini_track/08_review_draft_zh")
SRC_MD = BASE / "P型BiSbTe热电材料研究进展综述_投稿定稿_v2.md"
PUB_MD = BASE / "P型BiSbTe热电材料研究进展综述_期刊排版版.md"
TYP_FILE = BASE / "P型BiSbTe热电材料研究进展综述_期刊排版终稿.typ"
PDF_FILE = BASE / "P型BiSbTe热电材料研究进展综述_期刊排版终稿.pdf"


def must_sub(s, old, new, label):
    c = s.count(old)
    assert c == 1, f"[{label}] expected 1 occurrence, found {c}"
    return s.replace(old, new, 1)


def build_pub_markdown() -> str:
    txt = SRC_MD.read_text(encoding="utf-8")

    # 1. Switch all 8 figure paths to figures_en_pub/*_EN.png
    fig_map = [
        ("figures_zh_v2/Fig1_BST_Evolution_Timeline_and_zTavg.png", "figures_en_pub/Fig1_BST_Evolution_Timeline_and_zTavg_EN.png"),
        ("figures_zh_v2/Fig2_Anisotropy_and_Lorenz_Experimental_Collage.png", "figures_en_pub/Fig2_Anisotropy_and_Lorenz_Experimental_EN.png"),
        ("figures_zh_v2/Fig3_Electrical_Transport_S_Sigma_and_Tmax.png", "figures_en_pub/Fig3_Electrical_Transport_S_Sigma_and_Tmax_EN.png"),
        ("figures_zh_v2/Fig4_Multiscale_Microstructure_Experimental_Collage.png", "figures_en_pub/Fig4_Multiscale_Microstructure_Experimental_EN.png"),
        ("figures_zh_v2/Fig5_ElectroThermal_Decoupling_Panorama_3Panel.png", "figures_en_pub/Fig5_ElectroThermal_Decoupling_Panorama_3Panel_EN.png"),
        ("figures_zh_v2/Fig6_Processing_and_Device_Translation_Panorama.png", "figures_en_pub/Fig6_Processing_and_Device_Translation_EN.png"),
        ("figures_zh_v2/Fig7_Nested_Waterfall_and_Endpoints_Unified.png", "figures_en_pub/Fig7_Nested_Waterfall_and_Endpoints_EN.png"),
        ("figures_zh_v2/Fig8_Lorenz_Model_Sensitivity_Unified.png", "figures_en_pub/Fig8_Lorenz_Model_Sensitivity_EN.png"),
    ]
    for old_p, new_p in fig_map:
        txt = must_sub(txt, old_p, new_p, f"fig_path:{new_p}")

    # 2. Synchronize refactored panel letters for Fig 2 (a=SEM, b=Deng ZT, c=14T kL, d=L(T))
    txt = must_sub(txt, "（图 2a、2c）", "（图 2a、2b）", "Fig2 inline 2a,2b")
    txt = must_sub(txt, "（图 2b、2d）", "（图 2c、2d）", "Fig2 inline 2c,2d")
    txt = must_sub(
        txt,
        "*图 2　p 型 $\\mathrm{Bi}_x\\mathrm{Sb}_{2-x}\\mathrm{Te}_3$ 层状各向异性跨向风险与非弹性洛伦兹数偏离的经典实验证据。（a）液相挤出块体垂直（左）与平行（右）压制轴断口 SEM 形貌，展示强烈层状织构（引自文献 [38] Fig. 2E–F）；（b）14 T 强磁场低温区直接热导分离与 Debye–Callaway 模型室温外推曲线（引自文献 [39] Fig. 2a）；（c）同一套液相挤出样品在严格同向（$\\perp/\\parallel$）与面内电—面外热跨向错配（$F$）下的表观 $zT$ 对比（引自文献 [38] Fig. 5D）；（d）非弹性电子散射导致区熔参考（Ref）与熔甩多晶（MS）样品在 300 K 的有效洛伦兹数 $L$ 显著低于弹性模型预期（引自文献 [39] Fig. 4a）。注：本图各子图均引自原始文献 [38, 39]，正式出版前需办理版权许可。*",
        "*图 2　p 型 $\\mathrm{Bi}_x\\mathrm{Sb}_{2-x}\\mathrm{Te}_3$ 层状各向异性跨向风险与非弹性洛伦兹数偏离的经典实验证据。（a）液相挤出块体垂直（左）与平行（右）压制轴断口 SEM 形貌，展示强烈层状织构（引自文献 [38] Fig. 2E–F）；（b）同一套液相挤出样品在严格同向（$\\perp/\\parallel$）与面内电—面外热跨向错配（$F$）下的表观 $zT$ 对比（引自文献 [38] Fig. 5D）；（c）14 T 强磁场低温区直接热导分离与 Debye–Callaway 模型室温外推曲线（引自文献 [39] Fig. 2a）；（d）非弹性电子散射导致区熔参考（Ref）与熔甩多晶（MS）样品在 300 K 的有效洛伦兹数 $L$ 显著低于弹性模型预期（引自文献 [39] Fig. 4a）。注：本图各子图均引自原始文献 [38, 39]，正式出版前需办理版权许可。*",
        "Fig2 ZH caption"
    )
    txt = must_sub(
        txt,
        "*Fig. 2　Landmark experimental evidence for anisotropic measurement-axis mismatch and anomalous inelastic Lorenz numbers in p-type $\\mathrm{Bi}_x\\mathrm{Sb}_{2-x}\\mathrm{Te}_3$. (a) Cross-sectional SEM fractographs perpendicular (left) and parallel (right) to the pressing axis showing pronounced layered texture (reproduced with permission from Ref. [38], Fig. 2E–F); (b) low-temperature 14 T magneto-thermal separation of $\\kappa_L$ and Debye–Callaway extrapolation to 300 K (reproduced with permission from Ref. [39], Fig. 2a); (c) apparent $zT$ comparison between co-directional ($\\perp/\\parallel$) and cross-directional ($F$) evaluations (reproduced with permission from Ref. [38], Fig. 5D); (d) anomalous depression of room-temperature effective Lorenz number $L(T)$ below elastic expectations for zone-melted (Ref) and melt-spun (MS) alloys (reproduced with permission from Ref. [39], Fig. 4a). Copyright permissions required prior to formal publication.*",
        "*Fig. 2　Landmark experimental evidence for anisotropic measurement-axis mismatch and anomalous inelastic Lorenz numbers in p-type $\\mathrm{Bi}_x\\mathrm{Sb}_{2-x}\\mathrm{Te}_3$. (a) Cross-sectional SEM fractographs perpendicular (left) and parallel (right) to the pressing axis showing pronounced layered texture (reproduced with permission from Ref. [38], Fig. 2E–F); (b) apparent $zT$ comparison between co-directional ($\\perp/\\parallel$) and cross-directional ($F$) evaluations (reproduced with permission from Ref. [38], Fig. 5D); (c) low-temperature 14 T magneto-thermal separation of $\\kappa_L$ and Debye–Callaway extrapolation to 300 K (reproduced with permission from Ref. [39], Fig. 2a); (d) anomalous depression of room-temperature effective Lorenz number $L(T)$ below elastic expectations for zone-melted (Ref) and melt-spun (MS) alloys (reproduced with permission from Ref. [39], Fig. 4a). Copyright permissions required prior to formal publication.*",
        "Fig2 EN caption"
    )

    # 3. Synchronize refactored panel letters for Fig 4 (a=Poudel, b=Tan Sb2Si2Te6, c=Jin CsPbI3, d=Qin QL nanotwins)
    txt = must_sub(txt, "恰好精准匹配该频段（图 4b）。", "恰好精准匹配该频段（图 4c）。", "Fig4 inline 4c")
    txt = must_sub(
        txt,
        "*图 4　p 型 $\\mathrm{Bi}_x\\mathrm{Sb}_{2-x}\\mathrm{Te}_3$ 全尺度声子散射代表性微观结构的电镜实证拼图。（a）球磨—热压纳米晶粒与无序大角度晶界 HRTEM 图像（引自文献 [11] Fig. 3A–B）；（b）全无机钙钛矿 $\\mathrm{CsPbI_3}$ 纳米夹杂诱发致密位错阵列及几何相位分析（GPA）局域应变场分布（引自文献 [25] Fig. 6b–c）；（c）$\\mathrm{Sb_2Si_2Te_6}$ 纳米析出相与基体之间形成的半共格过渡相界 HRTEM 图像（引自文献 [84] Fig. 2d）；（d）缺 Te 体系中五原子层（QL）共格纳米孪晶的原子分辨 STEM-HAADF 图像及结构模型（引自文献 [57] Fig. 3f–g）。注：本图各子图均引自原始文献 [11, 25, 57, 84]，正式出版前需办理版权许可。*",
        "*图 4　p 型 $\\mathrm{Bi}_x\\mathrm{Sb}_{2-x}\\mathrm{Te}_3$ 全尺度声子散射代表性微观结构的电镜实证拼图。（a）球磨—热压纳米晶粒与无序大角度晶界 HRTEM 图像（引自文献 [11] Fig. 3A–B）；（b）$\\mathrm{Sb_2Si_2Te_6}$ 纳米析出相与基体之间形成的半共格过渡相界 HRTEM 图像（引自文献 [84] Fig. 2d）；（c）全无机钙钛矿 $\\mathrm{CsPbI_3}$ 纳米夹杂诱发致密位错阵列及几何相位分析（GPA）局域应变场分布（引自文献 [25] Fig. 6b–c）；（d）缺 Te 体系中五原子层（QL）共格纳米孪晶的原子分辨 STEM-HAADF 图像及结构模型（引自文献 [57] Fig. 3f–g）。注：本图各子图均引自原始文献 [11, 25, 57, 84]，正式出版前需办理版权许可。*",
        "Fig4 ZH caption"
    )
    txt = must_sub(
        txt,
        "*Fig. 4　Experimental electron-microscopy collage of representative multiscale phonon-scattering microstructures in p-type $\\mathrm{Bi}_x\\mathrm{Sb}_{2-x}\\mathrm{Te}_3$. (a) HRTEM images of ball-milled nanograins and high-angle grain boundaries (reproduced with permission from Ref. [11], Fig. 3A–B); (b) $\\mathrm{CsPbI_3}$ nanoinclusion-induced dense dislocation arrays and geometric phase analysis (GPA) strain map (reproduced with permission from Ref. [25], Fig. 6b–c); (c) HRTEM of semi-coherent transition interface between $\\mathrm{Sb_2Si_2Te_6}$ nanoprecipitate and BST matrix (reproduced with permission from Ref. [84], Fig. 2d); (d) atomic-resolution STEM-HAADF image and schematic of coherent quintuple-layer (QL) nanotwins (reproduced with permission from Ref. [57], Fig. 3f–g). Copyright permissions required prior to formal publication.*",
        "*Fig. 4　Experimental electron-microscopy collage of representative multiscale phonon-scattering microstructures in p-type $\\mathrm{Bi}_x\\mathrm{Sb}_{2-x}\\mathrm{Te}_3$. (a) HRTEM images of ball-milled nanograins and high-angle grain boundaries (reproduced with permission from Ref. [11], Fig. 3A–B); (b) HRTEM of semi-coherent transition interface between $\\mathrm{Sb_2Si_2Te_6}$ nanoprecipitate and BST matrix (reproduced with permission from Ref. [84], Fig. 2d); (c) $\\mathrm{CsPbI_3}$ nanoinclusion-induced dense dislocation arrays and geometric phase analysis (GPA) strain map (reproduced with permission from Ref. [25], Fig. 6b–c); (d) atomic-resolution STEM-HAADF image and schematic of coherent quintuple-layer (QL) nanotwins (reproduced with permission from Ref. [57], Fig. 3f–g). Copyright permissions required prior to formal publication.*",
        "Fig4 EN caption"
    )

    # 4. Synchronize refactored 5-panel Fig 6 (a=dicing, b=SLM modules, c=super-gravity 127-pair, d=power-gen eta, e=Peltier cooling)
    txt = must_sub(txt, "微臂线切割极易解理崩边（图 6a 左上）", "微臂线切割极易解理崩边（图 6a）", "Fig6 inline 6a")
    txt = must_sub(txt, "支撑 89.3 K 级微制冷（图 6c）", "支撑 89.3 K 级微制冷（图 6e）", "Fig6 inline 6e")
    txt = must_sub(txt, "单级发电效率已达 6.0%–7.3%（图 6b）", "单级发电效率已达 6.0%–7.3%（图 6d）", "Fig6 inline 6d")
    txt = must_sub(txt, "在微型臂抗崩边与异形共形器件中具有独特优势（图 6a）", "在微型臂抗崩边与异形共形器件中具有独特优势（图 6a–c）", "Fig6 inline 6a-c")
    txt = must_sub(
        txt,
        "*图 6　p 型 $\\mathrm{Bi}_x\\mathrm{Sb}_{2-x}\\mathrm{Te}_3$ 先进制备工艺与器件级性能转化全景。（a）实证工艺与模块实物拼图：上方为 $0.2\\times 0.2\\;\\mathrm{mm}^2$ 微臂切割对比（左为易解理崩边的商用 ZM 块体，右为完好无损的 SLM 3D 打印块体，引自文献 [33] Fig. 9a–b）；左下为 SLM 制备的宏观与微型热电模块实物（引自文献 [33] Fig. 10a），右下为超重力工艺制备的 127 对实用发电模块实物（引自文献 [31] Fig. 4a 插图）；（b）近年单级 p 型 BST 发电模块与单腿器件实测转换效率 $\\eta$ 随工作温差 $\\Delta T$ 分布（叠加 $zT_{\\mathrm{avg}}=0.7$ 与 $1.2$ 理论参考曲线及宽温分段模块 12% 标杆注释）；（c）单级帕尔帖微制冷实测最大温差 $\\Delta T_{\\max}$ 对比（区分近室温热端 $T_h\\approx 300\\;\\mathrm{K}$ 与温热端 $T_h\\approx 343\\text{–}348\\;\\mathrm{K}$）。注：子图（a）实物照片引自原始文献 [31, 33]，正式出版前需办理版权许可。*",
        "*图 6　p 型 $\\mathrm{Bi}_x\\mathrm{Sb}_{2-x}\\mathrm{Te}_3$ 先进制备工艺与器件级性能转化全景。（a）$0.2\\times 0.2\\;\\mathrm{mm}^2$ 微臂切割抗崩边对比（左为易解理崩边的商用 ZM 块体，右为完好无损的 SLM 3D 打印块体，引自文献 [33] Fig. 9a–b）；（b）SLM 制备的宏观（$4\\times 4\\;\\mathrm{cm}^2$）与微型（$4\\times 4\\;\\mathrm{mm}^2$）热电模块实物（引自文献 [33] Fig. 10a）；（c）超重力工艺制备的 127 对实用发电模块实物（引自文献 [31] Fig. 4a 插图）；（d）近年单级 p 型 BST 发电模块与单腿器件实测转换效率 $\\eta$ 随工作温差 $\\Delta T$ 分布（叠加 $zT_{\\mathrm{avg}}=0.7$ 与 $1.2$ 理论参考曲线及宽温分段模块 12% 标杆注释）；（e）单级帕尔帖微制冷实测最大温差 $\\Delta T_{\\mathrm{max}}$ 对比（区分近室温热端 $T_{\\mathrm{h}}\\approx 300\\;\\mathrm{K}$ 与温热端 $T_{\\mathrm{h}}\\approx 343\\text{–}348\\;\\mathrm{K}$）。注：子图（a–c）实物照片引自原始文献 [31, 33]，正式出版前需办理版权许可。*",
        "Fig6 ZH caption"
    )
    txt = must_sub(
        txt,
        "*Fig. 6　Advanced fabrication and device-level translation panorama of p-type $\\mathrm{Bi}_x\\mathrm{Sb}_{2-x}\\mathrm{Te}_3$. (a) Experimental processing and module photographs: top, $0.2\\times 0.2\\;\\mathrm{mm}^2$ micro-leg dicing resilience comparing cleaved commercial ZM (left) versus intact SLM 3D-printed bulk (right) (reproduced with permission from Ref. [33], Fig. 9a–b); bottom-left, macro- and micro-scale SLM thermoelectric modules (Ref. [33], Fig. 10a); bottom-right, 127-pair super-gravity power-generation module (Ref. [31], Fig. 4a inset); (b) measured conversion efficiency $\\eta$ versus operating temperature difference $\\Delta T$ for single-stage BST modules and unicouples (with $zT_{\\mathrm{avg}}=0.7/1.2$ theoretical guides and 12% segmented-module benchmark); (c) single-stage Peltier cooling maximum temperature drop $\\Delta T_{\\max}$ grouped by hot-side temperature $T_h$. Copyright permissions required for panel (a) prior to formal publication.*",
        "*Fig. 6　Advanced fabrication and device-level translation panorama of p-type $\\mathrm{Bi}_x\\mathrm{Sb}_{2-x}\\mathrm{Te}_3$. (a) Micro-leg dicing resilience ($0.2\\times 0.2\\;\\mathrm{mm}^2$) comparing cleaved commercial ZM (left) versus intact SLM 3D-printed bulk (right) (reproduced with permission from Ref. [33], Fig. 9a–b); (b) macro- ($4\\times 4\\;\\mathrm{cm}^2$) and micro-scale ($4\\times 4\\;\\mathrm{mm}^2$) SLM thermoelectric modules (Ref. [33], Fig. 10a); (c) 127-pair super-gravity power-generation module (Ref. [31], Fig. 4a inset); (d) measured conversion efficiency $\\eta$ versus operating temperature difference $\\Delta T$ for single-stage BST modules and unicouples (with $zT_{\\mathrm{avg}}=0.7/1.2$ theoretical guides and 12% segmented-module benchmark); (e) single-stage Peltier cooling maximum temperature drop $\\Delta T_{\\mathrm{max}}$ grouped by hot-side temperature $T_{\\mathrm{h}}$. Copyright permissions required for panels (a–c) prior to formal publication.*",
        "Fig6 EN caption"
    )

    # 5. Standardize upright physics subscripts (\mu_W -> \mu_{\mathrm{W}}, \max -> \mathrm{max})
    txt = txt.replace(r"\mu_W", r"\mu_{\mathrm{W}}")
    txt = txt.replace(r"_{\max}", r"_{\mathrm{max}}")
    txt = txt.replace(r"zT_{\max}", r"zT_{\mathrm{max}}")
    txt = txt.replace(r"T_{\max}", r"T_{\mathrm{max}}")

    # 6. Update Data availability note to mention figures_en_pub/
    txt = txt.replace(
        "600 DPI 栅格与可编辑矢量图件（PDF/SVG）",
        "全套国际英文期刊标准 600 DPI 栅格与可编辑矢量图件（`figures_en_pub/*.pdf, *.svg`）"
    )

    PUB_MD.write_text(txt, encoding="utf-8")
    print(f"[Pub Markdown] Wrote {PUB_MD.name} ({len(txt)} chars)")
    return txt


# =============================================================================
# LATEX-TO-TYPST MATH & INLINE MARKDOWN CONVERTER
# =============================================================================
def grab_brace_group(st: str, p: int):
    assert st[p] == "{", f"Expected '{{' at {p} in {st}"
    depth, i = 0, p
    while i < len(st):
        if st[i] == "{":
            depth += 1
        elif st[i] == "}":
            depth -= 1
            if depth == 0:
                return st[p + 1 : i], i + 1
        i += 1
    raise ValueError(f"Unclosed brace in {st}")


def convert_mathrm_inner(inner: str) -> str:
    """Convert content inside \\mathrm{...} (which may have ^, _, \\,, \\;, \\Omega) into valid upright Typst math."""
    inner = inner.replace(r"\,", " thin ").replace(r"\;", " med ").replace(r"\ ", " ")
    inner = inner.replace(r"\Omega", " Omega ").replace(r"\mu", " mu ")
    out = []
    i = 0
    while i < len(inner):
        ch = inner[i]
        if ch in ("^", "_") and i + 1 < len(inner) and inner[i + 1] == "{":
            sub, nxt = grab_brace_group(inner, i + 1)
            out.append(f"{ch}({convert_mathrm_inner(sub)})")
            i = nxt
        elif ch.isalpha():
            j = i
            while j < len(inner) and inner[j].isalpha():
                j += 1
            word = inner[i:j]
            if word in ("thin", "med", "Omega", "mu"):
                out.append(f" {word} ")
            else:
                out.append(f'"{word}"')
            i = j
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def latex_to_typst_math(expr: str, display: bool = False) -> str:
    """Convert LaTeX inline/display math into clean native Typst math.
    For inline math, bare '/' is converted to '\\/' (inline slash) so ratios like mu_W/kappa_res
    and perp/perp stay cleanly on one line without vertical fraction stacking.
    """
    s = expr.strip()

    # 1. Replace \mathrm{...} and \text{...} with proper nested-brace parsing
    for cmd in (r"\mathrm{", r"\text{"):
        while cmd in s:
            idx = s.index(cmd)
            inner, p_end = grab_brace_group(s, idx + len(cmd) - 1)
            if cmd == r"\text{":
                rep = f'"{inner}"'
            else:
                rep = convert_mathrm_inner(inner)
            s = s[:idx] + rep + s[p_end:]

    # 2. Fractions \frac{A}{B} (keep real stacked fraction for \frac)
    frac_marker = "\x01FRAC\x01"
    while r"\frac{" in s:
        idx = s.index(r"\frac{")
        num, p2 = grab_brace_group(s, idx + 5)
        den, p3 = grab_brace_group(s, p2)
        s = s[:idx] + f"({num}) {frac_marker} ({den})" + s[p3:]

    # 3. Common LaTeX commands -> Typst math symbols
    reps = [
        (r"\bar{3}", "macron(3)"),
        (r"\bullet\bullet", "bullet bullet"),
        (r"\bullet", "bullet"),
        (r"\approx", "approx"),
        (r"\times", "times"),
        (r"\cdot", "dot"),
        (r"\propto", "prop"),
        (r"\subseteq", "subset.eq"),
        (r"\subset", "subset"),
        (r"\in", "in"),
        (r"\ge", ">="),
        (r"\geq", ">="),
        (r"\le", "<="),
        (r"\leq", "<="),
        (r"\ll", "<<"),
        (r"\gg", ">>"),
        (r"\pm", "plus.minus"),
        (r"\perp", "perp"),
        (r"\parallel", "parallel"),
        (r"\uparrow", "arrow.t"),
        (r"\downarrow", "arrow.b"),
        (r"\rightarrow", "arrow.r"),
        (r"\to", "arrow.r"),
        (r"\neq", "!="),
        (r"\sim", "tilde.op"),
        (r"\exp", "exp"),
        (r"\ln", "ln"),
        (r"\Delta", "Delta"),
        (r"\Omega", "Omega"),
        (r"\mu", "mu"),
        (r"\sigma", "sigma"),
        (r"\kappa", "kappa"),
        (r"\rho", "rho"),
        (r"\tau", "tau"),
        (r"\omega", "omega"),
        (r"\eta", "eta"),
        (r"\delta", "delta"),
        (r"\alpha", "alpha"),
        (r"\beta", "beta"),
        (r"\,", " thin "),
        (r"\;", " med "),
        (r"\ ", " "),
        (r"\%", '"%"'),
        (r"\#", '"#"'),
    ]
    for a, b in reps:
        s = s.replace(a, f" {b} " if b[0].isalpha() else b)

    # 4. Convert remaining ^{...} -> ^(...) and _{...} -> _(...)
    def conv_braces(st):
        out = []
        i = 0
        while i < len(st):
            if st[i] in ("_", "^") and i + 1 < len(st) and st[i+1] == "{":
                inner, nxt = grab_brace_group(st, i + 1)
                out.append(st[i] + "(" + conv_braces(inner) + ")")
                i = nxt
            else:
                out.append(st[i])
                i += 1
        return "".join(out)
    s = conv_braces(s)

    # 5. Fix multi-letter physics identifiers (even before '_' or '^'!)
    s = re.sub(r'(?<![A-Za-z"])zT(?![A-Za-z"])', "z T", s)
    s = re.sub(r'(?<![A-Za-z"])ZT(?![A-Za-z"])', "Z T", s)
    s = re.sub(r'(?<![A-Za-z"])PF(?![A-Za-z"])', "P F", s)
    s = re.sub(r'(?<![A-Za-z"])ab(?![A-Za-z"])', "a b", s)
    s = re.sub(r'(?<![A-Za-z"])kB(?![A-Za-z"])', "k_B", s)
    s = re.sub(r'(?<![A-Za-z"])Te(?![A-Za-z"])', '"Te"', s)
    s = re.sub(r'(?<![A-Za-z"])Sb(?![A-Za-z"])', '"Sb"', s)
    s = re.sub(r'(?<![A-Za-z"])Bi(?![A-Za-z"])', '"Bi"', s)
    # Fix unquoted multi-letter subscripts like _max, _avg, _tot, _bip, _res, _RT, _opt
    for sub in ["max", "avg", "ave", "tot", "bip", "res", "RT", "opt", "mod", "ctrl", "SPB"]:
        s = re.sub(rf'_{sub}(?![A-Za-z"])', f'_"{sub}"', s)
    # Prevent '*/' in math from being parsed as Typst block-comment close
    s = s.replace("*/", "* /")
    # For inline math, turn bare '/' into inline slash '\/' (preserving explicit \frac as stacked '/')
    if not display:
        s = s.replace("/", r"\/")
    s = s.replace(frac_marker, "/")
    # Ensure adjacent quoted chunks are separated by space (never merged into empty string)
    s = s.replace('""', '" "')
    s = re.sub(r"\s+", " ", s).strip()
    return s


def esc_typst_text(s: str) -> str:
    """Escape raw Typst markup special characters in plain prose."""
    s = s.replace("\\", "\\\\")
    for ch in ["#", "[", "]", "<", ">", "@", "$", "*", "_", "`", "~"]:
        s = s.replace(ch, "\\" + ch)
    return s


def inline_md_to_typst(text: str, superscript_cites: bool = True) -> str:
    """Convert inline Markdown (math, bold, italic, code, citations, URLs) to Typst markup."""
    # Protect inline math $...$ first
    tokens = []
    def put(typ_code):
        key = f"\x00TOK{len(tokens)}\x00"
        tokens.append(typ_code)
        return key

    # 1. Inline math $...$
    def repl_math(m):
        return put(f"${latex_to_typst_math(m.group(1))}$")
    s = re.sub(r"\$([^$\n]+?)\$", repl_math, text)

    # 2. Inline code `...`
    def repl_code(m):
        code_txt = m.group(1).replace("\\", "\\\\").replace('"', '\\"')
        return put(f'#raw("{code_txt}")')
    s = re.sub(r"`([^`]+?)`", repl_code, s)

    # 3. Bold **...** (recursively parse inside!)
    def repl_bold(m):
        inner = inline_md_to_typst(m.group(1), superscript_cites=superscript_cites)
        return put(f"#strong[{inner}];")
    s = re.sub(r"\*\*(.+?)\*\*", repl_bold, s)

    # 4. Italic *...*
    def repl_italic(m):
        inner = inline_md_to_typst(m.group(1), superscript_cites=superscript_cites)
        return put(f"#emph[{inner}];")
    s = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", repl_italic, s)

    # 5. Bare URLs https://... (insert soft break points for clean two-column wrapping!)
    def repl_url(m):
        url = m.group(0).rstrip(".)")
        trail = m.group(0)[len(url):]
        # Allow clean line breaking after '/', '-', '.' inside displayed URL text
        disp = url.replace("/", "/\u200b").replace("-", "-\u200b")
        disp_esc = esc_typst_text(disp)
        return put(f'#link("{url}")[{disp_esc}];') + trail
    s = re.sub(r"https?://\S+", repl_url, s)

    # 6. Citations [1], [1–4], [25, 29, 31] -> superscript in body prose (not after 文献/Ref.)
    if superscript_cites:
        def repl_cite(m):
            prefix = m.group(1) or ""
            nums = m.group(2)
            # Keep inline if preceded by 文献 or Ref.
            if prefix.strip().endswith(("文献", "Ref.")):
                return f"{prefix}\\[{nums}\\]"
            return put(f"#super[\\[{nums}\\]];")
        s = re.sub(r"(文献\s*|Ref\.\s*)?\s*\[(\d+(?:[–\-]\d+)?(?:,\s*\d+(?:[–\-]\d+)?)*)\]", repl_cite, s)

    # Escape remaining plain text
    s = esc_typst_text(s)

    # Restore tokens in reverse order so nested tokens (e.g., math inside bold/italic) resolve cleanly!
    for i in range(len(tokens) - 1, -1, -1):
        s = s.replace(f"\x00TOK{i}\x00", tokens[i])
    return s


def parse_md_table(lines: list[str]) -> tuple[list[str], list[list[str]]]:
    def split_row(line):
        parts = [c.strip() for c in line.strip().strip("|").split("|")]
        return parts
    header = split_row(lines[0])
    rows = []
    for ln in lines[2:]:
        if ln.strip().startswith("|"):
            rows.append(split_row(ln))
    return header, rows


def build_typst_table(title_zh: str, title_en: str, note: str, header: list[str], rows: list[list[str]], col_widths: list[str], font_size: str = "7.2pt") -> str:
    ncols = len(header)
    cols_spec = "(" + ", ".join(col_widths) + ")"
    aligns = "(left, left, center, center, center, center, center, center, center, left)" if ncols == 10 else "(left, left, center, left, left, center)"

    lines = []
    lines.append("#figure(")
    lines.append('  placement: auto,')
    lines.append('  scope: "parent",')
    lines.append('  caption: none,')
    lines.append('  kind: table,')
    lines.append("  block(width: 100%, breakable: false, {")
    lines.append(f'    set par(justify: true, leading: 0.45em, first-line-indent: 0pt)')
    lines.append(f'    align(left, text(font: ("Arial", "Heiti SC"), size: 8.5pt, weight: "bold")[{inline_md_to_typst(title_zh, False)}])')
    lines.append('    v(0.18em)')
    lines.append(f'    align(left, text(font: ("Times New Roman", "Songti SC"), size: 8.0pt, weight: "bold")[{inline_md_to_typst(title_en, False)}])')
    lines.append('    v(0.38em)')
    lines.append(f'    set text(font: ("Times New Roman", "Songti SC"), size: {font_size})')
    lines.append('    table(')
    lines.append(f'      columns: {cols_spec},')
    lines.append(f'      align: {aligns},')
    lines.append('      inset: (x: 3.5pt, y: 3.0pt),')
    lines.append('      stroke: none,')
    lines.append('      table.hline(stroke: 1.2pt + black),')
    # Header row
    lines.append('      table.header(')
    hdr_cells = ", ".join(f'[#text(font: ("Arial", "Heiti SC"), weight: "bold")[{inline_md_to_typst(c, False)}]]' for c in header)
    lines.append(f'        {hdr_cells},')
    lines.append('        table.hline(stroke: 0.6pt + black),')
    lines.append('      ),')
    # Body rows
    for r in rows:
        # Check if this is a section-group divider row (first cell bold, rest mostly empty OR Table 2 subheader)
        non_empty = sum(1 for c in r[1:] if c.strip())
        if non_empty == 0 and r[0].startswith("**"):
            lines.append('      table.hline(stroke: 0.35pt + luma(170)),')
            lines.append(f'      table.cell(colspan: {ncols}, fill: luma(244), align: left)[#text(font: ("Arial", "Heiti SC"), weight: "bold")[{inline_md_to_typst(r[0], False)}]],')
        elif r[0].startswith("**二、器件端"):
            lines.append('      table.hline(stroke: 0.7pt + black),')
            sub_cells = ", ".join(f'table.cell(fill: luma(242))[#text(font: ("Arial", "Heiti SC"), weight: "bold")[{inline_md_to_typst(c, False)}]]' for c in r)
            lines.append(f'      {sub_cells},')
            lines.append('      table.hline(stroke: 0.45pt + black),')
        else:
            row_cells = ", ".join(f'[{inline_md_to_typst(c, False)}]' for c in r)
            lines.append(f'      {row_cells},')
    lines.append('      table.hline(stroke: 1.2pt + black),')
    lines.append('    )')
    if note:
        lines.append('    v(0.25em)')
        lines.append(f'    align(left, text(font: ("Times New Roman", "Songti SC"), size: 7.4pt, fill: luma(60))[{inline_md_to_typst(note, False)}])')
    lines.append("  })")
    lines.append(")")
    return "\n".join(lines)


def build_typst_document(md_text: str):
    lines = md_text.splitlines()

    # Extract top metadata (Title ZH, Abstract ZH, Keywords ZH, Title EN, Abstract EN, Keywords EN)
    title_zh = lines[0].lstrip("# ").strip()
    idx_ch1 = next(i for i, l in enumerate(lines) if l.startswith("## 1. 引言"))
    front_block = "\n".join(lines[1:idx_ch1])

    abs_zh = re.search(r"## 摘要\s*\n\n(.+?)\n\n\*\*关键词\*\*：(.+?)\n", front_block, re.S)
    assert abs_zh, "Failed to parse Chinese abstract"
    zh_abstract_txt = abs_zh.group(1).strip()
    zh_keywords_txt = abs_zh.group(2).strip()

    en_match = re.search(r"## (Research Progress.+?)\n\n\*\*Abstract\*\*:\s*(.+?)\n\n\*\*Keywords\*\*:\s*(.+?)(?:\n\n---|$)", front_block, re.S)
    assert en_match, "Failed to parse English abstract"
    title_en = en_match.group(1).strip()
    en_abstract_txt = en_match.group(2).strip()
    en_keywords_txt = en_match.group(3).strip()

    # Typst Preamble (Chinese Top Journal Two-Column Standard)
    typ = []
    typ.append(f'''#set document(title: "p 型碲化铋基块体热电材料研究进展综述")
#set page(
  paper: "a4",
  margin: (top: 21mm, bottom: 20mm, left: 16mm, right: 16mm),
  header: context {{
    let p = counter(page).get().first()
    if p > 1 {{
      set text(font: ("Times New Roman", "Songti SC"), size: 8pt, fill: luma(85))
      if calc.odd(p) {{
        align(right)[p 型碲化铋基（#text(font: "Times New Roman")[Bi#sub[x]Sb#sub[2−x]Te#sub[3]]）块体热电材料研究进展综述]
      }} else {{
        align(left)[研究综述 | p 型 BiSbTe 热电材料]
      }}
      v(-0.65em)
      line(length: 100%, stroke: 0.45pt + luma(140))
    }}
  }},
  footer: context {{
    set text(font: "Times New Roman", size: 8.5pt, fill: luma(60))
    align(center)[#counter(page).display()]
  }},
)

#set text(
  font: ("Times New Roman", "Songti SC"),
  size: 9.4pt,
  lang: "zh",
  region: "cn",
  cjk-latin-spacing: auto,
  fill: rgb("#111111"),
)
#set par(justify: true, leading: 0.62em, spacing: 0.68em, first-line-indent: (amount: 2em, all: true))
#set math.equation(numbering: "(1)")
#show link: set text(fill: rgb("#1A365D"))

// Heading styling (sticky to prevent orphan headings)
#show heading.where(level: 1): it => {{
  set par(first-line-indent: 0pt)
  v(0.95em, weak: true)
  block(sticky: true, text(font: ("Arial", "Heiti SC"), size: 11.2pt, weight: "bold", fill: rgb("#1A202C"), it.body))
  v(0.35em, weak: true)
}}
#show heading.where(level: 2): it => {{
  set par(first-line-indent: 0pt)
  v(0.65em, weak: true)
  block(sticky: true, text(font: ("Arial", "Heiti SC"), size: 9.8pt, weight: "bold", fill: rgb("#1A202C"), it.body))
  v(0.25em, weak: true)
}}

// ============================================================================
// FULL-WIDTH JOURNAL TITLE, AUTHOR PLACEHOLDER & BILINGUAL ABSTRACT BLOCK
// ============================================================================
#{{
  set par(first-line-indent: 0pt)
  // Top journal category strip
  grid(
    columns: (1fr, 1fr),
    align(left, text(font: ("Arial", "Heiti SC"), size: 8.5pt, weight: "bold", fill: rgb("#2B6CB0"))[研究综述 · REVIEW]),
    align(right, text(font: ("Times New Roman", "Songti SC"), size: 8.2pt, fill: luma(90))[p 型 Bi#sub[x]Sb#sub[2−x]Te#sub[3] 热电材料专题]),
  )
  v(-0.4em)
  line(length: 100%, stroke: 1.1pt + rgb("#2B6CB0"))
  v(0.65em)

  // Chinese Title
  align(center, text(font: ("Arial", "Heiti SC"), size: 15.8pt, weight: "bold", fill: rgb("#111111"))[{inline_md_to_typst(title_zh, False)}])
  v(0.35em)
  // Author & Affiliation Placeholder
  align(center, text(font: ("Times New Roman", "Songti SC"), size: 9.5pt)[第一作者#super[1]，第二作者#super[1]，通讯作者#super[1, \\*]])
  v(0.15em)
  align(center, text(font: ("Times New Roman", "Songti SC"), size: 8.2pt, fill: luma(80))[（1. 【作者单位与院系名称占位】，【城市 邮编】；\\* 通讯作者邮箱：【email\\@institution.edu.cn】）])
  v(0.65em)

  // Chinese Abstract & Keywords Box
  block(width: 100%, fill: rgb("#F8FAFC"), stroke: (top: 0.75pt + luma(160), bottom: 0.75pt + luma(160)), inset: (x: 8pt, y: 7pt), {{
    set text(size: 8.6pt)
    set par(leading: 0.56em, spacing: 0.45em, justify: true, first-line-indent: 0pt)
    [#text(font: ("Arial", "Heiti SC"), weight: "bold")[摘　要：]{inline_md_to_typst(zh_abstract_txt, False)}]
    parbreak()
    [#text(font: ("Arial", "Heiti SC"), weight: "bold")[关键词：]{inline_md_to_typst(zh_keywords_txt, False)}]
  }})
  v(0.55em)

  // English Title, Abstract & Keywords
  align(center, text(font: "Times New Roman", size: 11.4pt, weight: "bold", fill: rgb("#1A202C"))[{inline_md_to_typst(title_en, False)}])
  v(0.35em)
  block(width: 100%, inset: (x: 4pt, y: 2pt), {{
    set text(font: "Times New Roman", size: 8.4pt)
    set par(leading: 0.52em, spacing: 0.42em, justify: true, first-line-indent: 0pt)
    [#strong[Abstract: ]{inline_md_to_typst(en_abstract_txt, False)}]
    parbreak()
    [#strong[Keywords: ]{inline_md_to_typst(en_keywords_txt, False)}]
  }})
  v(0.5em)
  line(length: 100%, stroke: 0.65pt + luma(160))
  v(0.6em)
}}

// ============================================================================
// TWO-COLUMN MAIN BODY (gutter: 6.5mm)
// ============================================================================
#show: columns.with(2, gutter: 6.5mm)
''')

    # Parse body & references line by line from idx_ch1 onward
    i = idx_ch1
    n = len(lines)
    in_refs = False
    while i < n:
        ln = lines[i]
        s = ln.strip()

        if not s or s == "---":
            i += 1
            continue

        # 1. Section heading ##
        if s.startswith("## "):
            htitle = s[3:].strip()
            if htitle == "参考文献":
                in_refs = True
                typ.append(f"\n= 参考文献\n")
                typ.append('#{\n  set text(font: ("Times New Roman", "Songti SC"), size: 7.7pt)\n  set par(leading: 0.46em, spacing: 0.36em, first-line-indent: 0pt, hanging-indent: 2.1em, justify: true)')
            else:
                typ.append(f"\n= {inline_md_to_typst(htitle, False)}")
            i += 1
            continue

        # 2. References mode (each reference as its own hanging-indent paragraph!)
        if in_refs:
            m_ref = re.match(r"^\[(\d+)\]\s+(.+)$", s)
            if m_ref:
                rnum, rbody = m_ref.group(1), m_ref.group(2)
                typ.append(f'  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\\[{rnum}\\] {inline_md_to_typst(rbody, False)}]')
            i += 1
            continue

        # 3. Table block: ### 表 X ... followed by **Table X ...** + optional > 注： + markdown table
        if s.startswith("### 表 "):
            t_zh = s[4:].strip()
            i += 1
            t_en = ""
            t_note = ""
            while i < n and not lines[i].strip().startswith("|"):
                cs = lines[i].strip()
                if cs.startswith("**Table "):
                    t_en = cs.strip("*")
                elif cs.startswith("> 注："):
                    t_note = cs[2:].strip()
                i += 1
            tbl_lines = []
            while i < n and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i])
                i += 1
            hdr, rows = parse_md_table(tbl_lines)
            if "表 1" in t_zh:
                widths = ["11.5%", "14.5%", "6.0%", "8.0%", "10.0%", "9.5%", "7.5%", "7.5%", "8.0%", "17.5%"]
                typ.append(build_typst_table(t_zh, t_en, t_note, hdr, rows, widths, font_size="6.8pt"))
            else:
                widths = ["14.5%", "17.0%", "14.5%", "17.5%", "28.0%", "8.5%"]
                typ.append(build_typst_table(t_zh, t_en, t_note, hdr, rows, widths, font_size="7.2pt"))
            continue

        # 4. Subsection heading ###
        if s.startswith("### "):
            typ.append(f"\n== {inline_md_to_typst(s[4:].strip(), False)}")
            i += 1
            continue

        # 5. Display equation $$...$$
        if s.startswith("$$") and s.endswith("$$"):
            eq_tex = s[2:-2].strip()
            typ.append(f"\n$ {latex_to_typst_math(eq_tex, display=True)} $\n")
            i += 1
            continue

        # 6. Figure block: ![alt](path) + *图 X ...* + *Fig. X ...*
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", s)
        if m_img:
            png_rel = m_img.group(2)
            pdf_rel = png_rel.replace(".png", ".pdf")
            cap_zh = ""
            cap_en = ""
            i += 1
            while i < n and (lines[i].strip().startswith("*图 ") or lines[i].strip().startswith("*Fig. ") or lines[i].strip() == ""):
                cs = lines[i].strip()
                if cs.startswith("*图 "):
                    cap_zh = cs.strip("*")
                elif cs.startswith("*Fig. "):
                    cap_en = cs.strip("*")
                i += 1
            # Full-width top/bottom float figure embedding VECTOR PDF!
            typ.append(f'''#figure(
  placement: auto,
  scope: "parent",
  caption: none,
  block(width: 100%, breakable: false, {{
    align(center, image("{pdf_rel}", width: 100%))
    v(0.35em)
    set par(justify: true, leading: 0.48em, spacing: 0.30em, first-line-indent: 0pt)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 8.1pt)[{inline_md_to_typst(cap_zh, False)}])
    v(0.15em)
    align(left, text(font: "Times New Roman", size: 7.7pt, fill: luma(50))[{inline_md_to_typst(cap_en, False)}])
  }})
)''')
            continue

        # 7. Callout blockquote (> **...**)
        if s.startswith("> "):
            bq_lines = []
            while i < n and lines[i].strip().startswith("> "):
                bq_lines.append(lines[i].strip()[2:])
                i += 1
            bq_txt = " ".join(bq_lines)
            typ.append(f'''#block(width: 100%, fill: rgb("#F7FAFC"), stroke: (left: 2.2pt + rgb("#2B6CB0")), inset: (left: 7pt, right: 6pt, y: 5pt), {{
  set text(size: 8.5pt)
  set par(leading: 0.54em, first-line-indent: 0pt, justify: true)
  [{inline_md_to_typst(bq_txt, True)}]
}})''')
            continue

        # 8. Bullet list items (- ...)
        if s.startswith("- "):
            typ.append(f'#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em){inline_md_to_typst(s[2:], True)}])')
            i += 1
            continue

        # 9. Numbered list items (1. ...)
        m_num = re.match(r"^(\d+\.)\s+(.+)$", s)
        if m_num:
            num_lbl, body_t = m_num.group(1), m_num.group(2)
            typ.append(f'#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[{num_lbl}]; #h(0.2em){inline_md_to_typst(body_t, True)}])')
            i += 1
            continue

        # 10. Normal prose paragraph
        typ.append(f"\n{inline_md_to_typst(s, True)}\n")
        i += 1

    if in_refs:
        typ.append("}")

    typ_src = "\n".join(typ)
    TYP_FILE.write_text(typ_src, encoding="utf-8")
    print(f"[Typst Source] Wrote {TYP_FILE.name} ({len(typ_src)} chars)")

    # Compile with Typst!
    res = subprocess.run(
        ["typst", "compile", str(TYP_FILE), str(PDF_FILE)],
        cwd=str(BASE),
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        print("TYPST COMPILE FAILED:")
        print(res.stderr)
        raise SystemExit(1)
    if res.stderr.strip():
        print("Typst warnings:\n", res.stderr)
    print(f"[PDF Compiled] {PDF_FILE.name} ({PDF_FILE.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    md = build_pub_markdown()
    build_typst_document(md)
