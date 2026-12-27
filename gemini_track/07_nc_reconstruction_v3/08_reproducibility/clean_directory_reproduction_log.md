# Phase 8: 干净目录复现测试记录与复现边界披露

## 一、独立干净目录实测记录（Clean-Directory Reproduction Test）

- **测试日期**：2026-12-25
- **环境**：`Python 3.13.5`, `numpy==2.5.5`, `pandas==3.1.2`, `scipy==1.18.1`, `matplotlib==3.11.2`, `PyMuPDF==2.2`, `pytest==9.2.0`（详见 [requirements_versions.txt](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/08_reproducibility/requirements_versions.txt)）
- **测试隔离方式**：创建系统临时空目录（`/private/var/folders/.../v3_clean_repro_*`），**仅拷贝原始结构化提取输入与代码**：
  1. `02_primary_source_verification/`（仅 JSON/CSV 与数字化标定配置，**不拷贝**任何原 PDF 渲染图或全文文本）
  2. `06_prisma_and_reference_audit/`（PRISMA 300 篇 DOI 级去向表与 68 篇核验表）
  3. `08_reproducibility/`（仅源代码、测试与依赖清单，**不拷贝**任何预生成 CSV/JSON/SQLite/图件）
- **执行命令**：
  ```bash
  python 07_nc_reconstruction_v3/08_reproducibility/reproduce_all.py --with-figures --run-tests
  ```
- **实测结果**：
  - **退出码**：`0`（零报错、零路径警告、零字体缺失警告）
  - **重建产出**：自动完整生成 `03_reconstructed_database/`（5 份 CSV + `v3_reconstructed_audit.db` + JSON）、`04_transport_physics_reassessment/`（5 份 CSV）、`05_statistical_reanalysis/`（9 份 CSV）、`07_mechanism_evidence/`（2 份 CSV）、`08_reproducibility/`（3 份清单 + `manuscript_numbers_traceability.json`）及 `09_revised_manuscript/figures_v3/`（4 组 PNG+PDF）
  - **自动化测试**：`pytest` 10/10 全部通过（`0.18s`），包括零硬编码用户/脑目录路径校验、8 态来源枚举校验、共享样品数值零误差一致性校验、嵌套子集断言、等方差 HKSJ 恒等式校验与共享对照解析 $1/(m+1)$ 校验
  - **与工作区逐键比对**：`EXACT TRACEABILITY MATCH: True`（干净目录与工作区生成的 `manuscript_numbers_traceability.json` 完全一致）

---

## 二、无法在无版权 PDF 条件下直接重跑的环节与原因（透明披露）

外部第三方在仅获得公开仓库（不含受版权保护的出版商 PDF）时，以下两类上游步骤无法自动重跑，需凭 DOI 自行获取原文 PDF 后按给定坐标重建：

1. **原始 PDF 文本抽取与页图渲染**：全部 124 份本地 PDF（详见 [03_pdf_doi_mapping.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/08_reproducibility/03_pdf_doi_mapping.csv)）中包含 ACS、Elsevier、Wiley、Springer Nature、RSC、AAAS、AIP 等受版权保护文章，不能在公开代码仓库中直接再分发。
2. **5 篇重点论文的 500-dpi 图像像素重标定数字化**（`02_primary_source_verification/digitize_priority_papers.py`）：重跑图像级数字化需本地存在对应的 5 篇原 PDF（`Tong 2022`, `Qin 2022`, `Zhou 2025`, `Lee 2022`, `Candolfi 2025`）；但标定轴框坐标（`digitization_v3/calibration_boxes.json`）、原始提取点坐标（`digitization_v3/priority_digitized_raw.json`）及全部 53 篇独立盲审提取 JSON（`audit_batch0..4.json`）均随仓库完整提供，足以在无原始 PDF 环境下实现从“原始提取数据 → 全部数据库、物理模型、统计检验与图件”的 100% 端到端独立复现。
3. **两项本地缺失外部文件（状态仍为 `UNRESOLVED`）**：
   - `Fortulan 2024`（`10.1063/5.0235499`）正式出版 APL VoR（本地仅为 arXiv 预印本，热导方向无法证实）
   - `Qin 2022`（`10.1002/advs.202200432`）补充材料 Fig. S6（本地仅有主 PDF，故 $\delta=-0.03$ 的 $zT_{\mathrm{avg}}$ 正文 1.07 与 Fig. 4f 积分 0.895 冲突保留为双轨敏感性）
