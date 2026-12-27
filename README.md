# 近室温碲化铋基热电材料综述

研究近室温热电材料的 zT 峰位迁移、输运复算与器件制冷，维护可追溯的文献和测量数据。

| 任务 | 入口 |
| --- | --- |
| 阅读现稿 | [英文正文](review_rt_migration/manuscript/BST_RT_Migration_Review_EN.md) · [补充材料](review_rt_migration/manuscript/BST_RT_Migration_SI_EN.md) |
| 核对图表、数据与复算 | [复现指南](review_rt_migration/reproducibility/README_Reproducibility.md) · [数据字典](review_rt_migration/reproducibility/DATA_DICTIONARY.md) |
| 查阅文献和证据 | [全库索引](docs/全库精读.md) · [核心 14 篇复核](docs/核心14篇复核.md) · [提取和复核规程](docs/extraction_review_sop.md) |
| 接手或找回旧版 | [AGENTS.md](AGENTS.md) |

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
