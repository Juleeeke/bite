# 文献精读与数据溯源笔记模板

> 将本模板复制至 `notes/<第一作者姓>_<年份>_<短关键词>.md` 并填写。所有进入数据库的实验数据须在本文中留痕，并与 `samples` / `measurements` 表中的 `doi`、`source_page`、`source_figure_or_table` 一一对应。

---

## 1. 文献基本信息（对应 `papers` 表）

- **Paper ID（数据库）**: `NaN`
- **DOI**: `10.xxxx/xxxxx`
- **标题（Title）**:
- **作者（Authors）**:
- **期刊与年份（Journal, Year）**:
- **年代分类（era_category）**: `recent_2021_2026` / `foundational_classic` / `historical_other`
- **材料形态（material_form_primary）**: `bulk` / `thin_film` / `composite` / `device_or_flexible` / `review`
- **改性策略标签（modification_tags）**:
- **PDF 本地路径**: `data/raw/pdfs/...`
- **复核状态（curation_status）**: `metadata_only` / `pdf_acquired` / `extracted_unverified` / `verified`

---

## 2. 核心科学问题与主要创新点

1. **本文试图解决的核心瓶颈**（例如：$\kappa_L$ 偏高、双极效应提前、织构导致力学脆性、薄膜面外测试困难等）：
2. **核心改性手段与物理机制**：
3. **关键亮点与局限性（批判性评价）**：

---

## 3. 样品清单与工艺-微结构特征（对应 `samples` 表）

> 缺失项一律填 `NaN`，禁止猜测。严格区分 `bulk`、`thin_film`、`composite`。

| sample_id | sample_label_in_paper | nominal_formula | material_form | dopant_elements & conc | secondary_phase & content | synthesis / consolidation | sintering (T/P/t) | grain_size_um | rel_density (%) | Lotgering f | source_page | source_ref | verification_status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| | | | | `NaN` | `NaN` | | `NaN` | `NaN` | `NaN` | `NaN` | p. | Table / Sec. | `unverified` |

- **微观结构关键表征摘要**（XRD/EBSD 织构、TEM 位错密度、纳米析出相尺寸与共格性、晶界偏析等，注明页码和图号）：

---

## 4. 电热输运与力学测试条件（各向异性与方法核查）

- **电输运测试设备与方向**（例如 LSR-3 / ZEM-3；`perpendicular_to_press` / `parallel_to_press` / `in_plane`）：
- **热扩散系数 $D$ / 比热 $C_p$ / 密度 $\rho_d$ 测试方法与方向**（例如 LFA-457；是否采用 Dulong-Petit 近似或 DSC 实测 $C_p$）：
- **关键核查：电学测试方向与热学测试方向是否严格一致？**
  - [ ] 是（同方向测量）
  - [ ] 否（存在跨方向组合风险 -> **严禁混合计算 $ZT$，须在数据库中如实分开标注**）
  - [ ] 原文未明确说明（标记为 `isotropic_or_unspecified` 并记录风险）
- **Hall 载流子浓度测试方法**（设备、磁场强度、温度）：
- **力学性能测试方法**（维氏硬度载荷与保载时间、三点弯曲/压缩试样尺寸、断裂韧性计算公式）：

---

## 5. 关键定量数据摘录与溯源表（对应 `measurements` 表）

> 单位统一：`T (K)`、`S (µV/K)`、`σ (S/cm)`、`PF (µW/(cm·K²))`、`κ (W/(m·K))`、`p (cm⁻³)`、`µ (cm²/(V·s))`、`Hv (HV)`、`σ_c/σ_f (MPa)`、`K_IC (MPa·m^0.5)`。缺失项填 `NaN`。

| measurement_id | sample_id | measurement_type | T (K) | test_direction | S (µV/K) | σ (S/cm) | PF (µW/cm·K²) | κ_tot (W/m·K) | κ_L (W/m·K) | ZT_reported | p (cm⁻³) | Hv / σ_c / K_IC | extraction_method | source_page | source_figure_or_table | verification_status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| | | | | | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `table_direct` / `digitized_plot` | p. | Fig. / Table | `unverified` |

---

## 6. 物理自洽核查与人工复核记录

- [ ] 已运行 `scripts/run_physics_validation.py` 检查 $PF = S^2\sigma$、$ZT = PF \cdot T / \kappa$、$\kappa_{\mathrm{tot}} = \kappa_e + \kappa_L + \kappa_b$ 及单位换算。
- **校验结果**：`pass` / `warning` / `fail`（如为 `warning` 或 `fail`，记录原因）：
- **复核人（verified_by）与日期（verified_at）**：
- **与综述大纲的对应章节**：（例如 §4.1、§5.2、§7.3）
