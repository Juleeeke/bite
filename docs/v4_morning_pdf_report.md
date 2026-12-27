# P 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 综述 v4：整晚 PDF 获取与 Zotero 导入早报

> 生成时间：2026-12-26（UTC 2026-12-25）  
> 工作区：`/Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database`  
> 合规原则：**全程 100% 仅使用合法开放获取（OA）、官方公共仓储（NCBI PMC AWS Open Data、OSTI、CaltechAUTHORS、HAL、Zenodo、dora.lib4ri.ch、UCLouvain、Giessen Repo、arXiv）与你已登录的北航机构浏览器会话。** 未绕过任何付费墙、验证码、Cloudflare Turnstile 或访问控制；遇到人机验证/CPE00001/503/无订阅均已如实停止并列进待补清单。

## 1. 总体成果（早安概览）

- **精选 218 篇全文 PDF 覆盖率**：从出发时的 **53 / 218（24.3%）** 提升至 **115 / 218（52.8%）**（**新增核验 62 篇！**）
- **数据库全量本地 PDF**：**171 篇**（含主仓已有全文 + 本次 `data/raw/pdfs_v4/` **61 篇**新下载验证 PDF，其中 5 篇为精选外额外高优先 G4 器件/冷却论文，如 *Nat. Commun.* 2023 阻挡层、*NSR* 2024 微制冷、*Adv. Sci.* 2023 强韧力学 BST 等）
- **质量校验**：
  - `data/localization/zotero_export_v4/files/` 全部 **115 / 115** 符号链接均指向真实 `%PDF-` 文件（≥20 KB，**`bad = 0`**）
  - SQLite `PRAGMA integrity_check` = **`ok`**，`foreign_key_check` = **`0`**
  - 单元测试 `pytest` = **`13 / 13 passed`**
  - 已主动**纠偏剔除 5 处末页参考文献 DOI 误匹配**及 **1 处 `mmc1.pdf` 补充材料**（替换为 *iScience* 2020 18 页主文）

### 本次新增 PDF 的合法来源构成
1. **北航机构浏览器会话（Wiley 22 篇 + ACS 13 篇）**：**35 篇**（全部通过 PyMuPDF 首页/DOI `doi_exact` 匹配，`unmatched = 0`）
2. **合法 OA / 机构仓储批量拉取（`fetch_v4_oa_pdfs.py`）**：**12 篇**（61.07 MB：MDPI、OSTI、Glasgow ePrints、NIMS MDR、UCLouvain、Zenodo、HAL、Giessen Repo、arXiv、nanoient）
3. **官方 NCBI PMC AWS Open Data（`pmc-oa-opendata` S3）**：**10 篇**（含 Pei 2020 *NSR*、*iScience* 2020 8% 模块效率 18 页主文、*Nat. Commun.* 2023/2025、*NSR* 2024、*Adv. Sci.* 2017/2019/2023/2025、*Adv. Mater.* 2025）
4. **Semantic Scholar / Unpaywall 绿色 OA 仓储查漏**：**3 篇**（Snyder *Weighted Mobility* via OSTI、Borup 2015 *EES* via CaltechAUTHORS、2015 不确定度轮询 *RSI* via Swiss dora.lib4ri.ch）
5. **主仓 `data/raw/pdfs/` 未关联原文找回**：**6 篇**（经文件名与首页双重核对）

## 2. 按分桶与出版商的完成度

| 精选分桶 | 已有 PDF | 总数 | 覆盖率 |
| --- | ---: | ---: | ---: |
| `A_core53_primary`（核心配对主表） | **53** | 53 | **100%** |
| `F_device_module_G4_G5`（G4 器件/模块/阻挡层） | **16** | 24 | **67%** |
| `I_gap_ntype_pair`（n 型配对） | **6** | 8 | **75%** |
| `B_competing_reviews`（竞品综述与基准） | **9** | 18 | **50%** |
| `G_scale_mfg_mech_G3_G5`（规模化/力学/老化） | **7** | 14 | **50%** |
| `E_2023_supplement`（2023 补强） | **8** | 18 | **44%** |
| `J_gap_cost_recycle`（成本/回收/无 Te） | **4** | 10 | **40%** |
| `L_manuscript_v3_retained`（方法学/轮询/综述） | **5** | 14 | **36%** |
| `H_gap_dft_ml`（DFT/ML） | **2** | 9 | 22% |
| `D_classics_2008_2014`（熔甩/点缺陷经典） | **3** | 16 | 19% |
| `K_elsevier_wiley_key`（Elsevier/Wiley 补平） | **2** | 24 | 8% |
| `C_foundational_pre2008`（奠基 ≤2007） | **0** | 10 | 0% |
| **合计** | **115** | **218** | **52.8%** |

| 出版商 | 已有 PDF | 仍缺 PDF | 仍缺原因（实测） |
| --- | ---: | ---: | --- |
| AAAS / MDPI / OUP / T&F / OAE / Science Press / Hindawi / De Gruyter | **18** | **0** | 已全部收齐 |
| ACS | **30** | **6** | 前 13 篇成功；后续触发 Cloudflare Turnstile |
| RSC | **11** | **4** | 首次打开触发 Cloudflare Turnstile |
| Wiley | **34** | **18** | 前 22 篇成功；后续触发 bot check（含 1 篇 ChemInform 文摘重印） |
| Springer Nature | **13** | **10** | `link.springer.com` 返回 HTTP 503；`nature.com` 校外受限 |
| Elsevier | **5** | **52** | 文章页可见北航权限，但下载 `pdfft` 触发 Turnstile / `CPE00001` |
| AIP | **2** | **8** | 首次打开触发 Cloudflare Turnstile |
| IOP | **1** | **4** | `iopscience.iop.org` 提示当前 IP 无机构订阅（需校园网/VPN） |
| Unknown | **0** | **1** | `10.67698/pjpcr.2026.0166` 为非同行评审中学生期刊，已在导入包中标黄建议剔除 |
| **合计** | **115** | **103** | **（含 2 篇质检标记建议剔除/文摘重印，实际需补 101 篇）** |

## 3. 明早一键导入 Zotero 步骤（推荐增量包）

本机 `~/Zotero/zotero.sqlite` **未被直接修改**，完全兼容 Zotero Cloud Sync。已生成两个标准 RDF 导入包（位于 `data/localization/zotero_export_v4/`）：

1. **推荐：`01E-P型碲化铋综述_v4_incremental.rdf`**（**165 条**，附 **62 篇新增全文 PDF**；已自动跳过你现有 Zotero 中已有 PDF 的 53 篇 `core53`）
2. 备选：`01E-P型碲化铋综述_v4_all_218.rdf`（完整 **218 条** + **115 篇**全文 PDF，适合单独建统一 v4 分类）

导入步骤：
1. 打开 Zotero 桌面端 → **文件 → 导入... → 一个文件**，选择 [01E-P型碲化铋综述_v4_incremental.rdf](file:///Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database/data/localization/zotero_export_v4/01E-P型碲化铋综述_v4_incremental.rdf)。
2. 勾选 **将导入的分类和条目放入新分类**；附件方式选择 **将文件复制到 Zotero 存储文件夹**（推荐，独立且便携）或 **链接到原始位置**（不占云空间）。
3. 导入后把 `01E-P型碲化铋综述_v4_新增` 拖到你的 `01-热电材料` 分类下即可（内含按 `已有全文-G4器件/竞品综述/经典与2023/其他` 与 `待补全文-Elsevier/Wiley/ACS/其他`、`质检标记` 排好的 10 个有序子分类）。

## 4. 补齐剩余 101 篇的最快方式

打开 [morning_remaining_pdfs.html](file:///Users/juleyau/.gemini/antigravity/worktrees/综述/supplement_literature_database/data/interim/v4_expansion/morning_remaining_pdfs.html)（已按 **Elsevier → Wiley → ACS → Springer → AIP → IOP → RSC** 排好序，每行附直达 DOI/OA 链接与原因）：
- 建议连接北航 VPN 后，在你的**日常桌面浏览器 + Zotero Connector 扩展**中按需要点击保存（先补 **G4 器件剩余 8 篇**、**竞品综述剩余 9 篇**、**2008–2014 熔甩经典 13 篇**、**2023 补充剩余 10 篇**），即可直接落进 Zotero，无需再手动搬运文件。
- 另有 **2 篇质检标记条目**无需下载：`10.67698/pjpcr.2026.0166`（非同行评审中学生期刊，建议剔除）与 `10.1002/chin.201341211`（ChemInform 文摘重印，原文为 `10.1021/cm400893e`）。
