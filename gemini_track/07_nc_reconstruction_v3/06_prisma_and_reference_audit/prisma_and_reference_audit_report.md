# Phase 5: 文献检索流程（PRISMA 2020）、68 篇参考文献全量核验与研究透明度审计

> **配套机器可读表**：
> - [prisma_300_doi_level_disposition.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/06_prisma_and_reference_audit/prisma_300_doi_level_disposition.csv)（300 条题录逐 DOI 去向清单）
> - [prisma_publisher_access_breakdown.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/06_prisma_and_reference_audit/prisma_publisher_access_breakdown.csv)（分出版商检索/获取/纳排明细）
> - [references_68_full_verified.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/06_prisma_and_reference_audit/references_68_full_verified.csv)（全部 68 条参考文献 Crossref / OpenAlex / 本地 PDF 全量逐条核验表）

---

## 一、PRISMA 2020 真实检索与纳排闭环重建（Phase 5.1）

直接核查 `data/interim/retrieval_summary.json`、`retrieved_papers_raw.csv`、`retrieved_papers_dedup_all.csv`、`retrieved_papers_dedup.csv`、`data/processed/papers.csv` 与 `data/raw/pdfs/` 实体文件，完整账目闭环如下（零误差）：

| PRISMA 阶段 | 精确计数 | 核验来源与纠偏说明 |
| :--- | :---: | :--- |
| **1. 数据库原始检索记录（Identification）** | **840** | `data/interim/retrieved_papers_raw.csv`（Crossref + OpenAlex API，检索时间 `2026-12-18T09:09:23Z`） |
| **2. DOI/题录去重后记录** | **677** | `data/interim/retrieved_papers_dedup_all.csv`（剔除 163 条重复） |
| **3. 相关性初筛后带 DOI 记录** | **297** | `data/interim/retrieved_papers_dedup.csv`（剔除 380 条不相关/无 DOI 记录） |
| **4. 额外人工补录题录（Other sources）** | **+3** | 后续手动追加至 `papers.csv`：`10.1002/smsc.202400284`（Zhuang 2025）、`10.1016/j.jpowsour.2025.237722`（Wong 2025）、`10.1080/27660400.2025.2586299`（Kumari 2025） |
| **5. 当前题录库总记录数** | **300** | `data/processed/papers.csv`（**年份跨度 1963–2026，含 21 条 2008 年前历史题录**；v2.0 误称为“2008–2026”） |
| **6a. 题录库内未链接本地 PDF** | **177** | 其中 **`142` 条为非开放获取或未尝试获取**，**`35` 条在库内标为开放获取（`is_open_access = 1`）但未下载**——**严禁统称为“付费墙阻断（paywall）”** |
| **6b. 题录库内已链接并存在的本地 PDF** | **123** | 123/123 路径均经实体文件校验存在 |
| **6c. 题录库外额外本地 PDF（Other sources）** | **+1** | `BST_2022_10.1021_acsami.2c13109.pdf`（Qing Shi 等，*ACS AMI* 2022 综述，不在 `papers.csv` 的 300 条内；本地目录合计 `123 + 1 = 124` 份 PDF） |
| **7. 全文初筛排除非目标研究** | **53** | 52 份库内 PDF（31 薄膜 + 2 器件/柔性 + 2 综述 + 17 非目标块体/复合/DFT/外文/会议/参考基准 Kumari 2025）+ 1 份库外 Shi 2022 综述 |
| **8. 进入全文资格评估的块体/复合候选** | **71** | 71/71 均来自 123 份已链接库内 PDF |
| **9. 资格评估排除（附逐条原因）** | **14** | 2 篇 2008 年前经典（1966、1994）、3 篇薄膜/涂层、1 篇纳米线、1 篇 STPM 显微机制无配对块体 $zT$（Siqi Liu 2025）、1 篇 TEM 后续无新 $zT$、1 篇仅合成/XPS、2 篇仅高压无 $\kappa$ 或结构研究、1 篇 ARPES 单晶、1 篇 n-to-p 转变非 p 型、1 篇涂敷膜 |
| **10. 符合范围的块体/复合 p 型 BST 研究（2008–2026）** | **57** | 4 篇无同文未改性对照（`in_scope_unpaired`）+ **53 篇同文配对研究（`in_scope_paired`）** |

### 分出版商获取与入组纠偏表（纠正 v2.0 第 11 页 `79/80` 与 `41/44` 混算）

| 出版商 | 题录总数 | 其中 2008 前 | 已链接 PDF 数（获取率） | 未链接（闭源 / OA 未抓） | 符合范围（57） | 最终配对（53） |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Elsevier | 80 | 7 | **6（7.5%）** | 62 / 12 | 1 | 1 |
| Wiley | 44 | 2 | **7（15.9%）** | 28 / 9 | 3 | 3 |
| Other | 43 | 5 | **21（48.8%）** | 15 / 7 | 6 | 6 |
| ACS | 31 | 0 | **30（96.8%）** | 1 / 0 | 16 | 16 |
| RSC | 31 | 0 | **13（41.9%）** | 16 / 2 | 10 | 9 |
| Springer Nature | 31 | 1 | **26（83.9%）** | 5 / 0 | 11 | 9 |
| AIP | 20 | 6 | **1（5.0%）** | 15 / 4 | 1 | 1 |
| MDPI | 11 | 0 | **11（100.0%）** | 0 / 0 | 5 | 4 |
| IOP | 5 | 0 | **4（80.0%）** | 0 / 1 | 1 | 1 |
| AAAS | 4 | 0 | **4（100.0%）** | 0 / 0 | 3 | 3 |
| **合计（`papers.csv`）** | **300** | **21** | **123（41.0%）** | **142 / 35** | **57** | **53** |

> **关键纠偏**：v2.0 讨论部分称“paywall asymmetry excluded 79/80 Elsevier and 41/44 Wiley records from local full-text retrieval”，实际上 Elsevier 与 Wiley 分别**获取了 6/80 和 7/44 份本地全文**（未获取分别为 74/80 和 37/44，且其中分别包含 12 篇和 9 篇开放获取未抓取文献！），另 ACS 库内链接为 **30/31（96.8%）** 而非 31/31（100%）。

---

## 二、全部 68 条参考文献逐条核验结果（Phase 5.2）

通过 Crossref API、OpenAlex API 与本地 59 份 PDF 首页逐条交叉核验，**68/68 条 DOI 全部解析成功**，但发现以下必须修正的严重学术错误与格式缺失：

1. **严重错误 #1 — Ref `[3]` Kumari et al. (2025) (`10.1080/27660400.2025.2586299`)**：
   - **v2.0 错录**：`Kumari, K., Mori, T. & Katsura, Y. Reference compositions for bismuth telluride thermoelectric materials for low-temperature applications.`（完全虚构了 Mori 和 Katsura 作为合著者，且截断/改写题名！）
   - **原文实证**（本地 PDF 第 1–2 页）：**Nirma Kumari, Jaywan Chung, Seunghyun Oh, Jeongin Jang, Jongho Park, Ji Hui Son, SuDong Park & Byungki Ryu**（韩国电气研究院 KERI），*Reference compositions for bismuth telluride thermoelectric materials for low-temperature power generation*，*Science and Technology of Advanced Materials: Methods* **5**, 2586299 (2025)。
2. **严重错误 #2 — Ref `[11]` Siqi Liu et al. (2025) (`10.1038/s41467-025-64749-5`)**：
   - **v2.0 错录**：`Liu, Y. et al. Composition-gradient-induced edge dislocations and ultralow thermal conductivity in Bi0.4Sb1.6Te3.`，并在 Table 3 与 Cover Letter 中将其歪曲为 **“Defect-dimensionality qualitative review / narrative defect review”**！
   - **原文实证**（本地 PDF 第 1–2 页，与 `papers_screened_71.csv` P157 一致）：**Siqi Liu, Wei-Di Liu, Wanyu Lyu, ..., Zhi-Gang Chen**，*Alignment of edge dislocations – the reason lying behind composition inhomogeneity induced low thermal conductivity*，*Nature Communications* **16**, 9775 (2025)——系**原始实验研究论文（SEM-EDS + STPM + TEM 实测）**，彻底删除“综述”定性！
3. **关键方法文献核实 — Ref `[1]` Borup 2015 & Ref `[2]` Alleno 2015**：
   - `[1]` Kasper A. Borup et al., *Energy Environ. Sci.* **8**, 423–435 (2015), `10.1039/c4ee01320d`（热电输运测量方法与误差源综述）。
   - `[2]` E. Alleno et al., *Rev. Sci. Instrum.* **86**, 011301 (2015), `10.1063/1.4905250`（跨实验室循环比对测试，测试材料为多晶方钴矿 **$\mathrm{Co_{0.97}Ni_{0.03}Sb_3}$**，300–700 K；68% 置信度下跨实验室相对标准不确定度：$S$ 6%、$\rho$ 8%、$\kappa$ 11%、$ZT$ **19%**；均值 95% 置信度相对扩展不确定度为 **17%**。严禁将其外推为所有 BST 组内配对实验的普适显著性判据）。
4. **年份与卷页错误**：
   - `[64]` M. K. Keshavarz et al., *J. Electron. Mater.* **42**, 1429–1435 (**2013**，在线发表 2012 年 10 月 18 日；v2.0 写为 2012）。
   - `[12]` Yun Zheng et al., *J. Electron. Mater.* **43**, 2017–2022 (2014，在线 2013)。
   - 另有 **45 条参考文献在 v2.0 中缺失卷号与页码/文章号**（均已在 `references_68_full_verified.csv` 中补全）。

---

## 三、预注册、Git 历史与同行评审透明度审计（Phase 5.3）

1. **Git 历史核查**：执行 `git log --all --stat -- gemini_track/06_nc_audit_article/00_preregistered_protocol.md` 返回**完全为空**；`git status --short` 显示整个 `gemini_track/` 均为未跟踪状态（`?? gemini_track/`）。因此，v2.0 Front Matter（“Timestamped v1.0 pre-extraction”）与 Table S5（“Locked locally with Git timestamp prior to extraction”）属于**无法验证的声明**。在 v3 中将严格表述为**“无外部注册号、无 Git 锁定时间戳的内部分析方案（internal analysis protocol）”**，并逐项公开所有事后分析调整。
2. **AI 模拟评审与真实外部同行评议的界限**：彻底删除 v2.0 Author Contributions 中的“three independent blind peer reviews”措辞、彻底移除模拟期刊 DOI（`10.1038/s41467-XXXX-XXXXX-X`）、虚构作者归属以及随初投稿附带的 AI 模拟回复信。内部多 Agent 交叉核验仅作为内部质量控制工具，绝不冒充外部同行评议。
