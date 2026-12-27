# Codex 独立工作线

本目录接续 Gemini 的 07_nc_reconstruction_v3。保留其五批核查记录、分类、像素坐标、v2 快照、检索处置表和原始争议裁决。原始裁决和 01_issue_tracker.csv 记录接手时的状态。下列文件记录本轮结果。

[英文修订稿](07_nc_reconstruction_v3/09_revised_manuscript/Article_v3.md) ｜ [补充分析](07_nc_reconstruction_v3/09_revised_manuscript/Supplement_v3.md) ｜ [18 项处理进度](07_nc_reconstruction_v3/10_independent_final_audit/issue_progress.csv) ｜ [数据库](07_nc_reconstruction_v3/03_reconstructed_database/v3_reconstructed_audit.db)

同一组 16 篇论文，室温配对几何平均增益为 11.81%（BCa 95% 区间 −6.20% 至 23.12%），各自峰值为 23.14%。所有 19 篇 Tier 1 峰值比较为 20.33%。后两个数字的研究集合不同。室温主区间包含零。排除 P007 和 P245 的算术警告后为 18.69%，应同时呈现。

## 复现

从仓库根目录执行以下命令。环境版本见 08_reproducibility/requirements_versions.txt。

```sh
P="$PWD/.venv/bin/python"
cd codex_track/07_nc_reconstruction_v3
"$P" 08_reproducibility/reproduce_all.py --with-figures --run-tests
"$P" 08_reproducibility/clean_check.py
"$P" 10_independent_final_audit/local_check.py
```

第一步从核查记录重建数据、统计、机制矩阵和两张图。第二步只复制清单输入和代码，在临时目录重新构建并逐字节比较。本机已安装环境由两次运行共用。第三步需保留原仓库 data/raw/pdfs，另行核对 PDF、主估计和符号秩检验。稿件、人工判断和 PDF 数字化不在自动重建范围内。

## 下一轮核查

优先处理 [55 个冲突字段](07_nc_reconstruction_v3/03_reconstructed_database/conflict_register.csv)，特别是 Qin 补图 S6、Lee 的样本归属及 Fortulan 出版版方向。P007 为作者稿，P222 为预印本。核对 [9 组剂量计数](07_nc_reconstruction_v3/03_reconstructed_database/dose_count_reconciliation.csv) 的选择范围和 15 组次配对。核查全部引文与具体论断后再定稿。独立人工终审尚未进行，本目录没有对外投稿。
