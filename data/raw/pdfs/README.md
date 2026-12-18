# PDF 文献存放目录

请将合法获取的论文 PDF 全文存放于此目录（`data/raw/pdfs/`）。

- 为尊重出版商版权，本目录下所有 `*.pdf` 文件已被 `.gitignore` 忽略，不会被提交至 Git 仓库。
- 推荐命名规范：`<第一作者姓>_<年份>_<短DOI或关键词>.pdf`，例如 `Poudel_2008_Science_BST.pdf` 或 `10.1126_science.1156446.pdf`。
- 放置 PDF 后，可运行：
  ```bash
  .venv/bin/python scripts/extract_pdf_candidates.py --pdf-dir data/raw/pdfs
  ```
  自动生成带页码、图号、表号锚点的候选数据复核表。
