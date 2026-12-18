# PDF 文献数据提取与人工复核标准操作规程（SOP）

## 1. 原则与红线
1. **严格零虚构**：所有进入数据库的论文、样品和数值必须来自真实 PDF 原文与真实 DOI；未报道的数据一律保留为空或填写 `NaN`。
2. **强制三重溯源**：任何标记为 `verified` 的数据必须同时具备 `doi`、`source_page`（页码）和 `source_figure_or_table`（图号或表号，样品表为 `source_ref`）。
3. **未复核明确标识**：自动抽取结果默认 `verification_status = unverified`，分析脚本默认排除 `unverified` 记录。
4. **形态与方向隔离**：严禁混淆 `bulk` / `thin_film` / `composite`，严禁将不同 `test_direction` 的 $PF$ 与 $\kappa$ 交叉组合计算 $ZT$。

---

## 2. 标准提取与复核 5 步流程

### 步骤 1：获取合法 PDF 并核对 DOI
1. 将合法下载的论文 PDF 放入 `data/raw/pdfs/`。
2. 确保该论文 DOI 已通过 `scripts/run_literature_search.py` 与 `scripts/init_and_sync_db.py` 录入 `papers` 表（若为新增单篇 DOI，可通过 Crossref 客户端补录）。

### 步骤 2：自动抽取页码锚点与候选证据
运行：
```bash
.venv/bin/python scripts/extract_pdf_candidates.py --pdf-dir data/raw/pdfs
```
脚本将对每篇 PDF 自动生成：
- `data/interim/pdf_extraction/<stem>_evidence.json`：每页提取的图题、表题、原始表格与热电/力学关键句片段（附页码）。
- `data/interim/pdf_extraction/<stem>_review_sheet.xlsx`：包含 `Instructions`、`Figure_Table_Index`、`Extracted_Evidence`、`Samples_Review`、`Measurements_Review` 五个工作表。

### 步骤 3：人工精读与精确数据录入
1. 打开 `<stem>_review_sheet.xlsx`，对照原始 PDF 逐项填写 `Samples_Review` 和 `Measurements_Review`。
2. **表格/正文直接数值**：设为 `extraction_method = table_direct` 或 `text_direct`，注明 `source_page` 与 `source_figure_or_table`（如 `Table 1`）。
3. **曲线图数字化**：推荐使用 [WebPlotDigitizer](https://automeris.io/) 精确校准坐标轴后提取离散温度点（如 300, 323, 350, 373, 400, 423, 450, 473, 500 K），设为 `extraction_method = digitized_plot`，`digitizer_tool = WebPlotDigitizer`。
4. **单位换算核对**：务必换算至 `docs/data_dictionary.md` 规定的标准单位（特别警惕 $PF$ 的 $\mu\mathrm{W/(cm\cdot K^2)}$ 与 $\mathrm{mW/(m\cdot K^2)}$ 之间存在 **10 倍关系**，以及温度 $^\circ\mathrm{C}$ 与 $\mathrm{K}$ 转换）。
5. **方向确认**：明确标注 `test_direction`；若原文未交代测试方向，诚实填写 `isotropic_or_unspecified`，不得自行臆断。

### 步骤 4：人工复核签字与入库
1. 核对无误后，将确认记录的 `verification_status` 改为 `verified`，填写 `verified_by`（如姓名缩写）。存在疑问的数据保持 `in_review` 或 `unverified`。
2. 运行入库与自动物理校验脚本：
```bash
.venv/bin/python scripts/ingest_reviewed_data.py \
  --workbook data/interim/pdf_extraction/<stem>_review_sheet.xlsx \
  --reviewer "YOUR_INITIALS"
```
（如需强制拒绝任何未复核行入库，添加 `--require-verified` 参数。）

### 步骤 5：处理物理一致性校验告警
1. 查看输出的 `data/processed/validation_report.json`：
   - `pass`：所有可检验的物理关系、单位与范围自洽。
   - `warning`：存在需关注提示（如未标明测试方向、超高温、异常高 $ZT$、未计入的双极热导余项、或未复核状态）。
   - `fail`：存在硬性物理矛盾（如 $S \le 0$、$PF \ne S^2\sigma$、$ZT \ne PF\cdot T/\kappa$、$\kappa_e > \kappa_{\mathrm{tot}}$、或 `verified` 缺失页码/图表号）。
2. 对所有 `fail` 与 `CROSS_DIRECTION_PF_KAPPA_SPLIT` 告警，必须回到原 PDF 复核：若为录入/单位错误则修正后重新入库；若为原论文自身数据矛盾，则保留原文数据、在 `remarks` 中注明并标记适当复核状态。
