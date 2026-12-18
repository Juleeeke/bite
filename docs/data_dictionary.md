# 数据库数据字典（Data Dictionary）

数据库路径：`data/processed/bst_thermoelectric.db`（SQLite 3），同步导出 CSV 快照至 `data/processed/{papers,samples,measurements}.csv`（缺失值以 `NaN` 导出）。

---

## 1. `papers` 表（文献级元数据）

| 字段名 | 类型 | 约束/说明 |
| :--- | :--- | :--- |
| `paper_id` | INTEGER | 主键自增 |
| `doi` | TEXT | `UNIQUE NOT NULL`，规范化小写裸 DOI（如 `10.1126/science.1156446`），作为跨接口去重唯一键 |
| `openalex_id` | TEXT | OpenAlex Work URL/ID |
| `title` | TEXT | `NOT NULL`，论文标题 |
| `authors` / `first_author` | TEXT | 分号分隔作者列表 / 第一作者 |
| `journal` | TEXT | 期刊名称 |
| `pub_year` / `pub_date` | INTEGER / TEXT | 发表年份 / ISO 日期 |
| `volume` / `issue` / `pages` | TEXT | 卷 / 期 / 页码 |
| `abstract` | TEXT | 摘要（OpenAlex 倒排索引重建或 Crossref 清洗） |
| `cited_by_count` | INTEGER | OpenAlex/Crossref 取最大真实被引次数 |
| `is_open_access` / `oa_url` | INTEGER / TEXT | 是否 OA（0/1）及 OA 链接 |
| `source_apis` | TEXT | 检索来源（`crossref`, `openalex`, `crossref;openalex`） |
| `matched_queries` | TEXT | 命中的检索式 ID 列表 |
| `era_category` | TEXT | `recent_2021_2026` / `foundational_classic` / `historical_other` |
| `material_form_primary` | TEXT | `bulk` / `thin_film` / `composite` / `device_or_flexible` / `review` / `unclassified` |
| `modification_tags` | TEXT | 分号分隔的改性策略标签 |
| `relevance_score` | REAL | 0–100 规则相关性评分 |
| `curation_status` | TEXT | `metadata_only` / `pdf_acquired` / `extracted_unverified` / `verified` / `excluded` |

---

## 2. `samples` 表（样品级成分、工艺与微结构）

| 字段名 | 类型 | 单位 / 枚举约束 |
| :--- | :--- | :--- |
| `sample_id` | TEXT | 主键（建议格式 `BST-<Year>-<FirstAuthor>-S01`） |
| `paper_id` / `doi` | INTEGER / TEXT | 外键关联 `papers(paper_id)` 与对应 `doi` |
| `sample_label_in_paper` | TEXT | 原文中的样品代号（如 `BST + 0.3 wt% SiC`） |
| `nominal_formula` | TEXT | 名义化学式（如 `Bi0.5Sb1.5Te3`） |
| `bi_x`, `sb_2_minus_x`, `te_y` | REAL | 名义化学计量数（缺失填 `NaN`） |
| `material_form` | TEXT | **严格受控**：`bulk` / `thin_film` / `composite`（禁止混合） |
| `matrix_phase` | TEXT | 基体相说明 |
| `dopant_elements`, `dopant_conc_value`, `dopant_conc_unit` | TEXT / REAL / TEXT | 掺杂元素、浓度值、单位（`at%`, `mol%`, `wt%`） |
| `secondary_phase`, `secondary_phase_content`, `secondary_phase_unit` | TEXT / REAL / TEXT | 复合材料第二相名称、含量、单位 |
| `synthesis_method`, `consolidation_method` | TEXT | 合成方法（ZM/BM/MS/Sputtering 等）与致密化方法（SPS/HP/LPC 等） |
| `sintering_temp_k`, `sintering_pressure_mpa`, `sintering_time_min` | REAL | 烧结温度（K）、压力（MPa）、保温时间（min） |
| `post_treatment` | TEXT | 退火、热变形等后处理 |
| `film_thickness_nm`, `substrate` | REAL / TEXT | 仅 `thin_film` 填写，块体填 `NaN` |
| `grain_size_um`, `grain_size_range` | REAL / TEXT | 平均晶粒尺寸（µm）及范围 |
| `relative_density_pct` | REAL | 相对致密度（%） |
| `lotgering_factor_f`, `orientation_texture` | REAL / TEXT | Lotgering 取向因子 $f \in [0, 1]$ 与织构描述 |
| `dislocation_density_cm_minus2` | REAL | 位错密度（$\mathrm{cm}^{-2}$） |
| `nanoprecipitate_desc`, `microstructure_notes` | TEXT | 纳米析出相与微观结构备注 |
| `source_page`, `source_ref` | TEXT | **溯源必填（verified 时强制）**：原文页码、表号/章节号 |
| `verification_status`, `verified_by`, `verified_at` | TEXT | `unverified` / `in_review` / `verified` / `rejected` |

---

## 3. `measurements` 表（测试级电热输运与力学性能）

| 字段名 | 类型 | 标准单位 / 枚举约束 |
| :--- | :--- | :--- |
| `measurement_id` | TEXT | 主键（建议格式 `<sample_id>-M001`） |
| `sample_id`, `paper_id`, `doi` | TEXT / INTEGER / TEXT | 外键关联 `samples` 与 `papers` |
| `measurement_type` | TEXT | `thermoelectric_transport` / `hall_transport` / `mechanical` / `thermal_stability` |
| `temperature_k` | REAL | 测试温度，单位 **K**（摄氏度须转换 `T(K) = T(°C) + 273.15`） |
| `test_direction` | TEXT | **严格受控**：`in_plane` / `out_of_plane` / `parallel_to_press` / `perpendicular_to_press` / `parallel_to_growth` / `perpendicular_to_growth` / `isotropic_or_unspecified` |
| `seebeck_uV_per_K` | REAL | Seebeck 系数 $S$，$\mu\mathrm{V/K}$（P 型应为正值） |
| `electrical_conductivity_S_per_cm` | REAL | 电导率 $\sigma$，$\mathrm{S/cm}$（$1\text{ S/cm} = 100\text{ S/m}$） |
| `electrical_resistivity_uOhm_m` | REAL | 电阻率 $\rho$，$\mu\Omega\cdot\mathrm{m}$（满足 $\sigma \cdot \rho = 10^4$） |
| `power_factor_uW_per_cm_K2` | REAL | 功率因子 $PF$，$\mu\mathrm{W/(cm\cdot K^2)}$（$1\text{ mW/(m}\cdot\mathrm{K}^2) = 10\text{ }\mu\mathrm{W/(cm}\cdot\mathrm{K}^2)$） |
| `thermal_conductivity_total_W_per_mK` | REAL | 总热导率 $\kappa_{\mathrm{tot}}$，$\mathrm{W/(m\cdot K)}$ |
| `thermal_conductivity_elec_W_per_mK` | REAL | 电子热导率 $\kappa_e$，$\mathrm{W/(m\cdot K)}$ |
| `thermal_conductivity_lattice_W_per_mK` | REAL | 晶格热导率 $\kappa_L$，$\mathrm{W/(m\cdot K)}$ |
| `thermal_conductivity_bipolar_W_per_mK` | REAL | 双极热导率 $\kappa_b$，$\mathrm{W/(m\cdot K)}$ |
| `zt_reported`, `zt_avg_reported`, `zt_avg_t_min_k`, `zt_avg_t_max_k` | REAL | 瞬时 $ZT$ 与温区平均 $ZT_{\mathrm{avg}}$ 及起止温度（K） |
| `carrier_concentration_cm_minus3` | REAL | 空穴浓度 $p$，$\mathrm{cm}^{-3}$ |
| `carrier_mobility_cm2_per_Vs` | REAL | 载流子迁移率 $\mu$，$\mathrm{cm}^2/(\mathrm{V}\cdot\mathrm{s})$ |
| `effective_mass_m0`, `weighted_mobility_cm2_per_Vs` | REAL | 态密度有效质量 $m^*/m_0$、加权迁移率 $\mu_W$（$\mathrm{cm}^2/(\mathrm{V}\cdot\mathrm{s})$） |
| `lorenz_number_1e8_W_Ohm_K2` | REAL | 洛伦兹数 $L$，单位 $10^{-8}\text{ W}\cdot\Omega/\mathrm{K}^2$ |
| `vickers_hardness_hv`, `vickers_hardness_gpa` | REAL | 维氏硬度（HV 与 GPa，换算 $1\text{ HV} \approx 0.00980665\text{ GPa}$） |
| `compressive_strength_mpa`, `flexural_strength_mpa` | REAL | 抗压强度 $\sigma_c$ / 抗弯强度 $\sigma_f$（MPa） |
| `fracture_toughness_mpa_m05`, `youngs_modulus_gpa` | REAL | 断裂韧性 $K_{IC}$（$\mathrm{MPa\cdot m}^{0.5}$）/ 杨氏模量 $E$（GPa） |
| `extraction_method`, `digitizer_tool` | TEXT | `table_direct` / `text_direct` / `digitized_plot` / `calculated_from_raw` |
| `source_page`, `source_figure_or_table` | TEXT | **溯源必填（verified 时强制）**：页码（如 `p. 5`）与图/表号（如 `Fig. 3d` / `Table 2`） |
| `verification_status`, `verified_by`, `verified_at` | TEXT | 复核状态与复核人记录 |
| `physics_check_status`, `physics_check_notes` | TEXT | `not_checked` / `pass` / `warning` / `fail` 及校验明细 |

---

## 4. `review_audit_log` 表（人工复核审计日志）

自动记录每次 `samples` / `measurements` 的 `verification_status` 变更（实体类型、ID、旧状态、新状态、复核人、备注与 UTC 时间戳）。
