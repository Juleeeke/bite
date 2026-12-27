# 综述项目接手指南

## 当前版本

- 默认工作分支为 `main`。接手时从 [近室温 zT 峰位迁移综述正文](review_rt_migration/manuscript/BST_RT_Migration_Review_EN.md)、[补充材料](review_rt_migration/manuscript/BST_RT_Migration_SI_EN.md) 和 [复算入口](review_rt_migration/reproducibility/README_Reproducibility.md) 开始。
- `review_rt_migration/manuscript/BST_RT_Migration_Review_EN_draft.md` 是带 DOI 标记的编译源稿。引用定稿口径时以正文和补充材料为准。阶段报告、模拟审稿及其他历史材料按需查阅。
- `review_rt_migration/data/` 保存现稿数据。通用文献库在 `data/processed/`，精读证据在 `notes/`。保留 DOI、页码、图表定位和复核状态。跨形态、方向或温区的数据分列。
- `review_v4_en/data/`、`review_v4_en/oa_fulltexts/` 和 `review_rt_migration/data/inputs/双型复算.csv` 是复算所需的历史输入。

## 历史材料按需恢复

| 内容 | GitHub 分支及固定快照 |
| --- | --- |
| 旧中文综述、旧工作日志与试写、Codex/Gemini 轨迹、历史审稿、v4 全稿和中文讲解 | [feat/zt-peak-migration-rt @ 764665c](https://github.com/Juleeeke/bite/tree/764665c6d77634b35fa11d606ab73c808f8f789a)，原目录 `docs/`、`codex_track/`、`gemini_track/`、`review_0641010/`、`review_gemini_08_09/`、`review_gemini_v2/`、`review_v4_en/`、`中文讲解/` |
| 中英稿、汇报、投稿包及复现套件的早期版本 | [fix_data_scripts_and @ 09ec3a9](https://github.com/Juleeeke/bite/tree/09ec3a97f408af6bfe736d0dbb9a01b476622f2b)，`review_rt_migration/` |
| 选题定位和稿件缺口 | [analyze_manuscript_gaps @ 2e60eb1](https://github.com/Juleeeke/bite/tree/2e60eb137f69486d8f32380ae7981e4f9715183b)，`review_v4/00_positioning_v4.md` |
| 审稿反馈 | [nc_reviewer_feedback @ 5014b8a](https://github.com/Juleeeke/bite/tree/5014b8aae181e3a6585d3340e3acef103dd4b4f6)，`docs/nc_reviewer_feedback.md` |
| 扩充文献库、检索资料、报告与入库脚本 | [supplement_literature_database @ 6ed8060](https://github.com/Juleeeke/bite/tree/6ed8060ead48180ade6ddf5fc5b00014c272524d)，`data/`、`docs/`、`scripts/` |
| 早期证据 JSON、复核工作簿、读图和脚本 | [archive/research-artifacts @ c32bb99](https://github.com/Juleeeke/bite/tree/c32bb9965b55ea569483b97c51fccd02642a27c1)，`data/localization/research/`、`data/localization/read_all/` |
| 本项目自撰旧稿、投稿稿及补充材料 PDF | [archive/manuscript-pdfs @ 5fbb89d](https://github.com/Juleeeke/bite/tree/5fbb89d44d8611788d86ac4f2e004d585ce963fb/manuscript-pdfs)，`manuscript-pdfs/README.md` 按原路径和旧提交索引 |

- 只读取需要的路径。例如先运行 `git fetch origin feat/zt-peak-migration-rt` 后运行 `git show 764665c:docs/handoff.md`。也可以直接打开上表的固定快照。
- 下载的引用论文原版 PDF 由 Zotero 管理，禁止上传到 GitHub。这也适用于藏在 HTML 或压缩包里的原版附件。
- 项目自己撰写并导出的稿件 PDF 可以上传。旧稿存入 `archive/manuscript-pdfs` 的 `manuscript-pdfs/`。先在该目录的索引找到版本，再从 GitHub 打开或下载对应 PDF。
- 公开归档中的 `deep_review_comments.html` 保留审稿意见。内嵌的自撰稿与归档中的 `NC_Submission_English_Complete.pdf` 字节相同。
- 本机原件归档为项目旁的 `../综述-归档/2026-12-27/`，含 `primary/`、`worktrees/` 及 SHA-256 清单 `manifest.json`。原始 PDF、完整阅读文本缓存和本机 Zotero 映射及导出可在该归档中按原相对路径恢复。

## 工具与交付

- Python ≥ 3.11。使用项目的 `.venv/bin/python`。单文件测试可运行 `.venv/bin/python -m pytest -q tests/test_local_review.py`。
- AI 协作提交在提交信息中使用实际代理署名的 `Co-authored-by`。
- Word/DOCX 禁用段首项目符号。用普通段落或文字序号分层。检查正文、表格、页眉页脚及所用样式的 `w:keepNext`、`w:keepLines`、`w:pageBreakBefore` 均无启用值。分页使用手动分页符或分节符。交付前实际渲染并逐页复核。
