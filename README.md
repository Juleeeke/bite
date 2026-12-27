# P 型碲化铋基热电材料（$\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$）研究进展综述与数据溯源平台

**当前入口**　[综述全文阅读版](docs/近室温BiSbTe热电材料综述.html)　[Markdown 全稿](docs/近室温BiSbTe热电材料综述.md)　[图表与引文复核](docs/图表与引文复核.md)　[124 份全文目录](docs/全库精读.md)　[后续计划](docs/综述结构与推进.md)。以下为前期记录。

本项目围绕 **P 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$** 及其掺杂、复合改性热电材料，构建可持续更新的科研数据工程基础设施，涵盖合法学术接口检索、三级关联数据库（`Paper`–`Sample`–`Measurement`）、PDF 证据抽取与人工复核工作流、物理自洽与各向异性校验、定量可视化分析模板及综述文档体系。

---

**接手入口（2026-12-18）**　先看[项目状态与已有综述对照表](docs/handoff.md)，再看[首篇原始论文的对照组与图表定位](notes/Bhatt_2025_Te.md)。首轮 297 条为候选元数据，样品与测量尚待复核。

[全文本地化和 Zotero 使用说明](docs/localization.md) · [本机阅读索引](data/localization/index.html)

## 核心科研规范（第一阶段基线）

1. **零虚构红线**：严禁虚构论文、DOI 与实验数据；所有入库文献元数据均实时检索自 OpenAlex 与 Crossref 开放学术接口。
2. **显式缺失值与复核状态**：所有缺失数值以 `NaN`（SQLite `NULL`）标记；未经人工对照原文 PDF 复核的数据默认标记为 `verification_status = 'unverified'`，分析模板默认仅采用 `verified` 记录。
3. **强制三重溯源**：每条经复核的样品与测试数据必须记录 `doi`、`source_page`（页码）及 `source_ref` / `source_figure_or_table`（表号或图号）。
4. **严格隔离形态与方向**：**块体（`bulk`）**、**薄膜（`thin_film`）**、**复合材料（`composite`）** 分别归类；不同**测试温度**与**测试方向（各向异性）** 的数据严禁直接混合计算或比较。
5. **循证克制**：第一阶段聚焦可运行的科研基础设施与真实文献元数据积累，不提前撰写综述正文，也不在实验证据不足时进行黑盒机器学习预测。

---

## 项目目录结构

```text
.
├── README.md                                 # 项目总览与快速启动说明
├── pyproject.toml / requirements.txt         # Python 依赖与包配置（Python >= 3.11）
├── configs/
│   ├── search_queries.yaml                   # OpenAlex/Crossref 检索式与文献自动分类规则
│   └── schema_config.yaml                    # 受控词表、标准单位、物理校验容差与合理区间
├── data/
│   ├── raw/
│   │   ├── openalex/                         # OpenAlex 原始 JSONL 响应存档（可追溯）
│   │   ├── crossref/                         # Crossref 原始 JSONL 响应存档（可追溯）
│   │   └── pdfs/                             # 合法获取的 PDF 全文目录（已 gitignore）
│   ├── interim/
│   │   ├── retrieved_papers_raw.csv          # 去重前原始检索记录
│   │   ├── retrieved_papers_dedup.csv        # DOI 去重并分类后的高相关文献表
│   │   ├── retrieval_summary.json            # 检索汇总统计
│   │   └── pdf_extraction/                   # PDF 抽取证据 JSON 与人工复核 XLSX 工作簿
│   ├── processed/
│   │   ├── bst_thermoelectric.db             # 三级关系型 SQLite 数据库
│   │   ├── papers.csv / samples.csv / measurements.csv
│   │   ├── validation_report.json            # 物理自洽与各向异性校验报告
│   │   └── figures/                          # Notebook 自动导出的分析图件
│   └── templates/
│       ├── sample_entry_template.csv         # 空样品录入模板
│       └── measurement_entry_template.csv    # 空测试数据录入模板
├── src/bst_review/
│   ├── config.py                             # 路径、配置加载与物理常数
│   ├── literature/                           # OpenAlex/Crossref 客户端、DOI 去重、分类器
│   ├── database/                             # Paper/Sample/Measurement/Audit DDL 与管理器
│   ├── extraction/                           # PDF 页码/图表锚点抽取与人工复核入库工作流
│   └── validation/                           # 单位换算、PF/ZT/热导/WF 物理自洽与各向异性审计
├── scripts/
│   ├── run_literature_search.py              # 一键检索 2021–2026 及奠基经典文献
│   ├── init_and_sync_db.py                   # 初始化数据库、导出模板并同步真实文献
│   ├── extract_pdf_candidates.py             # 从 PDF 自动生成页码溯源证据与人工复核表
│   ├── ingest_reviewed_data.py               # 校验并入库经人工复核的样品与测试数据
│   └── run_physics_validation.py             # 运行全库物理自洽、单位与方向一致性校验
├── notebooks/
│   └── 01_bst_eda_and_benchmarks.ipynb       # 年度分布、ZT–T、Pisarenko、PF–κ、Pareto 前沿模板
├── docs/
│   ├── review_outline.md                     # Markdown 综述大纲
│   ├── reading_note_template.md              # 文献精读与溯源笔记模板
│   ├── research_questions.md                 # 可定量检验的研究问题清单
│   ├── data_dictionary.md                    # 三级数据库字段与标准单位字典
│   └── extraction_review_sop.md              # PDF 提取与人工复核 SOP
├── notes/                                    # 单篇文献精读笔记存放目录
└── tests/                                    # pytest 自动化单元测试
```

---

## 快速开始

### 1. 激活 Python 环境
项目已使用 `uv` 在本地 `.venv/` 创建隔离环境：
```bash
source .venv/bin/activate
```
如需重建环境：
```bash
uv venv .venv --python 3.13
uv pip install --python .venv/bin/python -e .
```

### 2. 更新文献检索并同步数据库
```bash
.venv/bin/python scripts/run_literature_search.py
.venv/bin/python scripts/init_and_sync_db.py
```

### 3. PDF 候选证据抽取与人工复核入库（第二阶段日常流程）
详见 [docs/extraction_review_sop.md](docs/extraction_review_sop.md)：
```bash
# 1) 将合法 PDF 放入 data/raw/pdfs/ 后抽取页码、图表索引和候选数值片段
.venv/bin/python scripts/extract_pdf_candidates.py --pdf-dir data/raw/pdfs

# 2) 人工核对 data/interim/pdf_extraction/<stem>_review_sheet.xlsx 并标记 verified 后入库
.venv/bin/python scripts/ingest_reviewed_data.py \
  --workbook data/interim/pdf_extraction/<stem>_review_sheet.xlsx \
  --reviewer "YOUR_INITIALS"
```

### 4. 运行物理一致性与单位校验
校验 $PF = S^2\sigma$、$ZT = PF \cdot T / \kappa$、$\sigma\rho = 10^4$、$\kappa_{\mathrm{tot}} = \kappa_e + \kappa_L + \kappa_b$、Wiedemann–Franz 关系、$H_v \leftrightarrow \mathrm{GPa}$ 换算、P 型 $S > 0$ 及跨方向混算风险：
```bash
.venv/bin/python scripts/run_physics_validation.py
```

### 5. 运行自动化测试与 Jupyter 数据分析模板
```bash
.venv/bin/pytest -v
.venv/bin/jupyter lab notebooks/01_bst_eda_and_benchmarks.ipynb
```
