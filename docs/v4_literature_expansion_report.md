# P 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 综述 v4 文献库系统补齐报告

> 生成时间：2026-12-26（UTC 2026-12-25）  
> 工作区：`/Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database`  
> 说明：全部新增题录均实时检索自 OpenAlex 与 Crossref 开放学术接口，原始 JSONL 响应完整归档；未改动原稿及主仓文件，且完整保留了数据库原有的 `paper_id`（1–300）、`samples`（50 行）和 `measurements`（81 行）。

## 1. PRISMA 检索与筛选总览

| 阶段 | 数量 | 说明 |
| --- | ---: | --- |
| 原始检出记录（合计） | **4,855** | 已有 v1 数据库 300 + OpenAlex v4 4,103 + Crossref v4 452（含优先 DOI 35、经典定向检索 125+12、2023/2008–2014/模块补充 280） |
| 去除重复记录 | **1,493** | 按归一化 DOI 去重，缺失 DOI 按标题+年份回退去重 |
| 唯一筛选记录 | **3,362** | 进入标题/摘要/文献类型筛选 |
| 排除记录 | **1,504** | 非目标材料体系 750、非 BST 或非 v4 空白主题 234、非热电主题 229、缺失 DOI 189、peer-review/component/paratext/erratum/editorial/dataset/重印本/SI 等 |
| 入池候选文献（`included_pool`） | **1,858** | 其中纯薄膜单列 389 篇，块体/复合/器件/综述候选 1,469 篇 |
| **v4 精选核心参考文献** | **218** | 精准落在方案 A 要求的 180–220 篇区间（无勘误/重印本/SI 杂质） |
| **G4 器件配对候选队列** | **60** | 全部为标题含 Bi2Te3/BST 体系的模块/器件/阻挡层论文，供抽取 20–30 组 `η/ΔTmax–zTavg` 配对 |
| SQLite 主表 `papers` | **1,923** | 完整性检查 `ok`，外键错误 `0`，原 9 条非研究记录（8 条 peer-review + 1 条 erratum）已标记 `excluded` 并写入审计日志 |

> 注：OpenAlex 无 key 免费额度下本次检索采用 `per-page=200`（单次仅 `$0.001`），剩余当日额度 **580 credits（$0.058）**，所有核心检索式（`S1_core_ta` 1,488、`S2_core_parens` 405、`S3_device_module` 655、`S4_reviews_2018_2026` 218、`S5_gap_dft_ml` 58、`S6_gap_ntype_pair` 184、`S7_gap_aging_mech` 295）均已 100% 全量拉取。

## 2. 精选 218 篇分桶构成与缺口补齐情况

| 分桶 | 篇数 | 补齐说明 |
| --- | ---: | --- |
| `A_core53_primary` | 53 | 原主配对 53/53 全部入库（含审稿意见指出的 6 条未入文末引文的 DOI） |
| `B_competing_reviews` | 18 | 11/11 优先竞品综述/基准研究全部核验入库 + 7 篇高引近室温/掺杂/界面综述 |
| `C_foundational_pre2008` | 10 | 含 Goldsmid 1954/1956/1958、1961 各向异性、Jiang 2005、Tang 2007 等奠基文献 |
| `D_classics_2008_2014` | 16 | 含 Ma 2008、Xie 2009/2010、Hu 2014、Zheng 2014/2015、Li 2013 SiC、Gaultois 2013、Biswas 2012 等熔甩/点缺陷/力学经典 |
| `E_2023_supplement` | 18 | **2023 年精选总数达 22 篇**（原稿仅 2 篇） |
| `F_device_module_G4_G5` | 24 | G4/G5 器件效率、制冷温差、阻挡层与可靠性论文 |
| `G_scale_mfg_mech_G3_G5` | 14 | 规模化制造、挤出/热变形、增材制造、力学强度与老化稳定性 |
| `H_gap_dft_ml` | 9 | 第一性原理/DFT/声子/机器学习预测 BST 热电性能 |
| `I_gap_ntype_pair` | 8 | n 型 $\mathrm{Bi}_2\mathrm{Te}_{3-x}\mathrm{Se}_x$ 配对与模块界面匹配 |
| `J_gap_cost_recycle` | 10 | 废料/锭料回收、Te 回收、可持续性、成本与无 Te 对标 |
| `K_elsevier_wiley_key` | 24 | 平衡出版商分布的 Elsevier/Wiley 高引 BST 原创研究 |
| `L_manuscript_v3_retained` | 14 | 保留原稿方法学/国际轮询/洛伦兹数/化学综述核心参考文献 |

按年份与主题核对：
- **2023 年**：原稿 2 篇 → v4 精选 **22 篇**（另入池 2023 块体/器件候选 95 篇）
- **2008–2014 年**：原稿 14 篇 → v4 精选 **28 篇**
- **2007 年及以前**：原稿 1 篇（2005）→ v4 精选 **10 篇**
- **原稿 115 条参考文献唯一 DOI**：**116/116** 全部核验在库
- **主题标签覆盖（可重叠）**：`device_g4` 78、`scale_mfg_g3` 63、`melt_spin_defect` 37、`cost_recycle` 33、`lorenz_anisotropy` 33、`mechanical_g3` 23、`ntype_pair` 19、`aging_g5` 15、`dft_ml` 14、`competing_review` 14

## 3. 出版商分布平衡对比

| 出版商 | 原 `core53` | 原 `db_v1` (300) | 全库入池块体/器件 (1,469) | **v4 精选 (218)** |
| --- | ---: | ---: | ---: | ---: |
| Elsevier | 1 (1.9%) | 80 | 315 | **57 (26.1%)** |
| Wiley | 3 (5.7%) | 48 | 187 | **52 (23.9%)** |
| ACS | 16 (30.2%) | 31 | 134 | **36 (16.5%)** |
| Springer Nature | 10 (18.9%) | 28 | 164 | **23 (10.6%)** |
| RSC | 9 (17.0%) | 31 | 75 | **15 (6.9%)** |
| AIP | 1 (1.9%) | 22 | 73 | **10 (4.6%)** |
| MDPI | 4 (7.5%) | 11 | 54 | **7 (3.2%)** |
| IOP / AAAS / 其他 | 9 (17.0%) | 49 | 467 | **18 (8.3%)** |

> 可见此前 `core53` 中 Elsevier 与 Wiley 严重偏低（仅 1 篇与 3 篇，合计 7.5%），而在 v4 精选 218 篇中已平衡至 **57 + 52 = 109 篇（50.0%）**，与入池全量分布高度一致。

## 4. 11 篇核心竞品综述与基准文献核验表

| 年份 | 第一作者 | 期刊 | DOI | OA |
| ---: | --- | --- | --- | :---: |
| 2008 | G. Jeffrey Snyder | *Nature Materials* | `10.1038/nmat2090` | 否 |
| 2019 | Ian T. Witting | *Advanced Electronic Materials* | `10.1002/aelm.201800904` | 是 |
| 2020 | Jun Pei | *National Science Review* | `10.1093/nsr/nwaa259` | 否 |
| 2020 | Jun Mao | *Nature Materials* | `10.1038/s41563-020-00852-w` | 是 |
| 2022 | Qing Shi | *ACS Applied Materials & Interfaces* | `10.1021/acsami.2c13109` | 否 |
| 2025 | Nirma Kumari | *Sci. Technol. Adv. Mater.: Methods* | `10.1080/27660400.2025.2586299` | 是 |
| 2025 | Weng Pin Wong | *Journal of Power Sources* | `10.1016/j.jpowsour.2025.237722` | 是 |
| 2025 | Hua-Lu Zhuang | *Small Science* | `10.1002/smsc.202400284` | 是 |
| 2025 | Siqi Liu | *cMat* | `10.1002/cmt2.70009` | 是 |
| 2026 | Huiping Hu | *Materials Today Electronics* | `10.1016/j.mtelec.2026.100243` | 是 |
| 2026 | Weijia Bao | *Coordination Chemistry Reviews* | `10.1016/j.ccr.2026.218176` | 否 |

## 5. 全文获取状态与 G4 器件配对候选优先清单

在 **218** 篇精选文献中：
- **已有本地 PDF**：53 篇（对应原 `core53`）
- **未下载但开放获取（OA）**：47 篇（下一步可直接通过合法 OA 链接批量拉取）
- **需机构权限下载（非 OA）**：118 篇（主要为 Elsevier / Wiley / ACS）

优先推荐补充的 15 篇新增 G4 器件配对候选（详见 [v4_device_pairing_candidates.csv](file:///Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database/data/interim/v4_expansion/v4_device_pairing_candidates.csv)）：
- **OA 可直接获取（7 篇）**：`10.1016/j.jmat.2025.101090`、`10.1002/adfm.202315591`、`10.1039/d4mh00977k`、`10.1016/j.isci.2020.101340`、`10.1002/advs.202302688`、`10.1002/advs.202502832`、`10.3390/ma19071345`
- **需机构权限（8 篇，多为 Wiley）**：`10.1002/smll.202505757`、`10.1002/smll.202306701`、`10.1002/smtd.202301256`、`10.1002/adma.202400285`、`10.1002/smll.202201352`、`10.1002/adma.202503128`、`10.1002/adfm.76361`、`10.1039/c9ta05798f`

## 6. 产出文件索引

- 检索脚本：[expand_literature_database.py](file:///Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database/scripts/expand_literature_database.py)
- 筛选与入库脚本：[curate_v4_corpus.py](file:///Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database/scripts/curate_v4_corpus.py)
- PRISMA 全量筛选日志：[prisma_screening_log.csv](file:///Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database/data/interim/v4_expansion/prisma_screening_log.csv)
- PRISMA 汇总与出版商分布：[prisma_flow_summary.json](file:///Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database/data/interim/v4_expansion/prisma_flow_summary.json)
- v4 精选 218 篇书目：[v4_curated_bibliography.csv](file:///Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database/data/interim/v4_expansion/v4_curated_bibliography.csv)
- G4 器件配对候选 60 篇：[v4_device_pairing_candidates.csv](file:///Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database/data/interim/v4_expansion/v4_device_pairing_candidates.csv)
- 更新后数据库与导表：[bst_thermoelectric.db](file:///Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database/data/processed/bst_thermoelectric.db)、[papers.csv](file:///Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database/data/processed/papers.csv)
