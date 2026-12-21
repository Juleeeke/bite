# 文献精读笔记：Tan et al. (2024) *Advanced Science* — $\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$ 半共格复合提升 BST 平均 $ZT$

## 1. 文献基本信息
- **DOI**: `10.1002/advs.202400870`
- **标题**: Synergistic Combination of Sb₂Si₂Te₆ Additives for Enhanced Average ZT and Single-Leg Device Efficiency of Bi₀.₄Sb₁.₆Te₃-based Composites
- **作者**: Xian Yi Tan, Jinfeng Dong, Jiawei Liu, ..., Jing-Feng Li, Ady Suwardi, Qiang Zhu, Jianwei Xu, Qingyu Yan
- **期刊与年份**: *Advanced Science*, 2024, 11: 2400870
- **年代分类**: `recent_2021_2026`
- **材料形态**: `composite`
- **PDF 本地路径**: `data/raw/pdfs/BST_2024_10.1002_advs.202400870.pdf`
- **复核状态**: `in_review`（AI 原文逐页核读抽取，待人工最终签字升级为 `verified`）

## 2. 核心科学问题与界面设计机制
1. **复合材料常见痛点**：在 $\mathrm{Bi}_y\mathrm{Sb}_{2-y}\mathrm{Te}_3$ 中外加第二相通常引入突变界面，虽降低 $\kappa_L$ 却严重劣化原本较高的空穴迁移率（$192\text{--}340\text{ cm}^2/(\mathrm{V}\cdot\mathrm{s})$）。
2. **能带对齐 + 半共格界面解耦**：
   - $\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$ 与 $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ 同属层状菱方结构，价带顶（VBM）能量差仅 **$0.06\text{ eV}$**（$-4.86\text{ eV}$ vs. $-4.926\text{ eV}$）。
   - STEM/HRTEM 表明二者间形成 ~50 nm 原子有序过渡扩散层及半共格界面，既将空穴迁移率维持在 $> 280\text{ cm}^2/(\mathrm{V}\cdot\mathrm{s})$，又在界面区引入高密度位错有效散射中频声子。
3. **关键定量性能（垂直 PAS 压制方向，p. 5–8）**：
   - 300 K 功率因子由 $35.80\text{ }\mu\mathrm{W/(cm\cdot K^2)}$（$x = 0\%$）提升至 $42.07$（$x = 0.5\text{ mol\%}$）和 $41.09\text{ }\mu\mathrm{W/(cm\cdot K^2)}$（$x = 1\text{ mol\%}$）。
   - 300 K 的 $\kappa - \kappa_e$ 由 $0.73$ 降至 $0.59\text{ W/(m}\cdot\text{K)}$（$x = 1\text{ mol\%}$）。
   - 373 K 峰值 $ZT$ 由 $1.04$ 升至 **$1.35$**，300–473 K 平均 $ZT_{\mathrm{avg}}$ 由 $0.88$ 提升 38% 至 **$1.21$**，单臂器件在 $\Delta T = 164\text{ K}$ 下实测转换效率达 **5.4%**。

## 3. 测试条件与方向一致性
- 电输运（ZEM-3）与热扩散（LFA-457，Dulong-Petit $C_p$）**均垂直于 PAS 压制方向**（`perpendicular_to_press`，p. 8），同向自洽。

## 4. 对应综述大纲章节
- §3.3（复合材料界面相干性）、§6.1（半导体纳米相复合）、§8.3（单臂器件转换效率关联）。
