# Phase 2.1: 逐值溯源重建数据库审计报告（v3）

> **核心产出文件**：
> - [v3_cell_level_provenance.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/03_reconstructed_database/v3_cell_level_provenance.csv)（1,378 行 × 31 列逐值溯源主表）
> - [v3_paired_endpoints_136.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/03_reconstructed_database/v3_paired_endpoints_136.csv)（68 配对 × 2 = 136 端点，程序化强制共享样品全字段一致）
> - [v3_paired_master_68.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/03_reconstructed_database/v3_paired_master_68.csv)（全部 68 组配对：53 主配对 + 15 次配对）
> - [v3_primary_master_53.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/03_reconstructed_database/v3_primary_master_53.csv)（53 篇研究 1-paper-1-primary-pair 统计表）
> - [v3_all_dose_series.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/03_reconstructed_database/v3_all_dose_series.csv)（全部 53 篇论文实际测试剂量序列）
> - [v3_reconstructed_audit.db](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/03_reconstructed_database/v3_reconstructed_audit.db)（关系型 SQLite 数据库）

---

## 一、重建方法与零硬编码原则

1. **盲抽与跨批核验**：全部 53 篇同文配对论文均回到本地原始 PDF 与页图重新提取（Batch 0 重点 11 篇配 500-dpi 像素标定数字化 + 独立盲审 Batches 1–4 覆盖其余 42 篇），随后与冻结版 v2.0 底表（`v2_paired_measurements_snapshot.csv`）逐单元格比对，并对高影响分歧（`P007, P020, P168, P205, P245, P248, P250, P159, P167, P222, P038, P097`）进行了第三轮原文页图与逐字核裁。
2. **彻底废除统一 `verified` 标签**：全部 1,378 个数值单元格严格映射至 8 态来源枚举：

| `verification_status` 枚举状态 | 单元格计数 | 占比 | 科学含义 |
| :--- | :---: | :---: | :--- |
| `digitized` | **558** | 40.5% | 来自原图 500-dpi 标定数字化或原图目视读数（细分为 `extraction_method`） |
| `not_reported` | **318** | 23.1% | 原始 PDF 未明确报告，严格保留 `NaN`（禁止公式反推充作实测） |
| `reported_derived` | **203** | 14.7% | 原文正文/表格直接报告的派生量（如 $PF$, $zT$, $\kappa_L$） |
| `reported_measured` | **197** | 14.3% | 原文正文/表格直接报告的原始测量量（如 $S$, $\sigma$, $p_H$, $T_{\max}$） |
| `unresolved_conflict` | **55** | 4.0% | **原文自身存在不可消除的图文/表文冲突**（涉及 **16 篇论文**），绝不臆测覆盖 |
| `reported_modelled` | **38** | 2.8% | 原文报告的模型参数/计算值（如 SPB $L$、Boltzmann-RTA $\kappa_L$） |
| `independently_recalculated` | **9** | 0.7% | 原文未报该指标、由原文实测分量严格复算并显式标注（如 Candolfi 2025 294 K $zT$） |
| `inferred` | **0** | 0.0% | 扩展敏感性中仅对 P278 对照 $zT_{\mathrm{avg}}$ 单列推断，主表严格留空 |
| **合计** | **1,378** | **100.0%** | **零硬编码 `verified`，零 `unverified_count = 0`** |

---

## 二、v2.0 → v3 逐单元格差异与重大数据错误清单

相对冻结版 v2.0（`v2_paired_measurements_snapshot.csv`），在 53 篇主配对的 1,378 个单元格中：
- **>5% 数值分歧单元格**：**108 个**
- **v2 录入但原文未报告（v3 移除留空）**：**118 个**（包括未打印的 $L$、反推的 `zT_RT`/`zT_max`、仅数字化而混入原文报告列的控制组 `zT_avg`）
- **原文实有而 v2 漏录（v3 补录）**：**60 个**
- **至少存在 1 项 >5% 数值错误或无源录入纠偏的论文**：**48 / 53 篇**
- **原文自身存在内部图文/表文冲突（保留 `unresolved_conflict`）**：**16 / 53 篇**（`P004, P007, P009, P134, P135, P168, P176, P180, P205, P214, P218, P222, P231, P245, P248, P259`）

### 核心高影响错误纠偏摘要
1. **`P007`（Deng 2018, *EES*）**：v2 将熔甩系列 `MS x=0.015`（$zT_{\max}=1.40$）与错误基线 `1.06`（标为 `0.06 ZnTe`）混拼，虚造 `+32.1%` 峰值增幅并入选 Table 2 金标准；原文 Fig. 16d 实证同工艺 `MS x=0` 为 $zT_{\mathrm{RT}}=1.11, zT_{\max}=1.22$，真峰值增幅仅 **`+14.8%`**（`quench` 系列为 `0.96 → 1.20`，对照 $<1.00$）。
2. **`P250`（Tong 2022, *ACS AMI*）**：v2 误将紫色 `x=0.10` 曲线（$\sigma=1627$, $\kappa_{\mathrm{tot}}=1.43$, $zT_{300\mathrm{K}}=0.89$）混入蓝色 `x=0.08`；500-dpi 标定实证 `x=0.08` 为 $\sigma=1270.5$, $S=181.8$, $\kappa_{\mathrm{tot}}=1.182$, $zT_{300\mathrm{K}}=1.071$，300 K 增益由 `-10.1%` 翻转为 **`+5.4%`**。
3. **`P205`（Tan 2024, *Adv. Sci.*）**：原文结论误引对照 373 K 值 `1.04` 为“峰值”；原文 Sec. 2.4 与 Fig. 5a 明确显示对照在 323 K 达峰 **`1.11`**（真峰值增益 `+21.6%` 而非 `+29.8%`）。
4. **`P167`（Candolfi 2025, *Nat. Commun.*）**：撤销 `14T_direct` 错误标记；更正 MS 294 K $\kappa_{\mathrm{tot}}=1.508$（非 1.35）；原文未报 $zT_{\max}$（标为 `not_reported`），294 K $zT$ 复算为 `0.760 → 0.662`（`-12.9%`）。
5. **5 篇方向层级降级**：`P038`、`P168`、`P222`（热方向未报，Tier 1 → Tier 3）；`P204`（正文双方向未报，Tier 2 → Tier 3）；`P020`（p. 4 原文承认跨向测量，Tier 2 → **Tier 4**）。另 `P004` 因 Fig. 6g `||/⊥` 图例互换导致 RT 代数自洽硬失败（+19.5% 偏差），`P176` 因 Wiedemann–Franz 违背（$L_{\mathrm{SPB}}\sigma T > \kappa_{\mathrm{tot}}$）均归入 **Tier 4**。
6. **共享样品一致性（`P051`, `P187` 等全部 14 篇多配对论文）**：`database_builder.py` 对全部 136 个端点执行 `validate_shared_sample_consistency()` 程序化断言，共享对照在所有数值、方向、温度、洛伦兹数字段上差异严格为 **`0`**。
