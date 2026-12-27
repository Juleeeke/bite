# Gemini 独立线：104 篇本地全文文献纳排规程（PRISMA 风格）

> **轨道隔离声明**：本文档属于 `gemini_track/` 独立研究线，只读引用共享原始库（`data/raw/pdfs/` 与 `data/processed/bst_thermoelectric.db`），与项目根目录 `docs/`、`notes/core14/`、`data/processed/core14/` 完全解耦。

---

## 1. 检索与全文筛选漏斗（截至 2026-12-21）

| 筛选阶段 | 文献数 | 说明与依据 |
| :--- | ---: | :--- |
| Crossref + OpenAlex 原始去重记录 | 677 | 见 `data/interim/retrieval_summary.json` |
| 规则初筛入主库（`bst_thermoelectric.db`） | 300 | 聚焦近室温 P 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 体系（另含 4 篇补充竞品综述题录） |
| **本地已获取并完成 DOI/原文校验的全文 PDF** | **104** | 均通过 PyMuPDF 文本提取与 DOI/首页真伪核验（覆盖 10 大出版商） |
| ├─ 排除：纯器件/数值仿真模型（无材料实验输运） | −4 | `id=13, 182, 191, 273`，绝不混入材料输运主数据库 |
| ├─ 剥离：竞品综述/评述文章（仅作对标参照） | −4 | `id=201, 281, 298, 299`，用于第 1 节竞品对标，不重复计入原始实验样本 |
| ├─ 边缘隔离：俄语/高压极端态/会议草稿 | −9 | `id=77, 100, 145, 195, 241, 242, 243, 265, 294`，不作为核心英文定量基准 |
| ├─ 专项锚点：方法学 / 理论 / 界面 / 器件集成 | 6 | 计量基准 2 篇（`id=167, 300`）、DFT 理论 1 篇（`id=19`）、扩散阻挡层 1 篇（`id=232`）、器件集成 2 篇（`id=16, 128`） |
| └─ **正式合格 P 型 BST 原始实验文献池** | **81** | 其中可提取完整文本者 **80 篇**（另含 1 篇 1994 扫描版 `id=121` 与 1 篇 2008 扫描版 `id=111` 需人工 OCR/读图） |

---

## 2. 四级文献分级标准（Tiering Criteria）

为兼顾**综述思想深度**与**定量统计稳健性**，将 104 篇本地全文明确划分为 4 个功能层级，禁止跨级混算：

1. **Tier 1 核心锚点池（47 篇）**——综述全文骨架、正文重点剖析对象与优先定量入库池：
   - **Tier 1A 奠基与经典里程碑（14 篇，≤2020）**：定义 P 型 BST 纳米化、液相烧结位错阵列、各向异性警示、能量过滤、3D 打印及磁增强等范式转折的高引论文（被引 159–6,131 次）。
   - **Tier 1B 2021–2026 顶刊/主流核心实证（29 篇）**：发表于 *Sci. Adv.*、*Nat. Commun.*、*EES*、*Adv. Sci.*、*ACS Nano*、*Nano Lett.*、*ACS Energy Lett.*、*Small*、*JMCA*、*ACS AMI*、*Nano Res.*、*APL* 的近五年原创实验工作。
   - **Tier 1C 计量方法学、理论与工程界面锚点（4 篇）**：
     - 异常洛伦兹数与热导分解（Candolfi *Nat. Commun.* 2025，`id=167`）
     - Starrydata2 参考成分与对标基准（Kumari *STAM-M* 2025，`id=300`）
     - 能带结构与各向异性输运理论（Yavorsky *Phys. Rev. B* 2011，`id=19`）
     - 金属扩散阻挡层高通量筛选（*Sci. China Mater.* 2023，`id=232`）
2. **Tier 2 专题支撑池（40 篇）**：
   - 包含 38 篇合格 P 型 BST 实证文献（覆盖 *Adv. Mater.* 2017、*ACS AEM*、*J. Mater. Sci.*、*JMCC*、*J. Electron. Mater.*、*Langmuir*、*Materials*、*Energy Mater.*、《物理学报》等）与 2 篇柔性器件集成示范（`id=16, 128`）。用于补齐特定工艺窗口（过量 Te 梯度、相分离、大尺寸热压各向异性、混合晶粒尺寸、薄膜厚度/基底取向效应）并扩展统计覆盖度。
3. **Reference_Review 竞品对标池（4 篇本地全文 + 4 篇外部题录）**：
   - 专门用于第 1 节“既有综述覆盖度矩阵与本综述增量贡献论证”，绝不作为原始实验数据二次入库。
4. **Exclude / Tier 3 隔离池（13 篇）**：
   - 纯仿真模型（4 篇）与非英文/高压/会议初稿（9 篇），记录剔除原因以确保筛选过程可审计、可复现。

---

## 3. 严守的三道数据入库与比较“红线”（Three Metrological Gates）

任何文献的实验数值从 `gemini_track` 进入定量图表或正文对比表格前，必须同时通过以下三道闸门：

1. **红线一：物理自洽性闸门（Physical Self-Consistency Gate）**
   - 同步校验 $PF = S^2\sigma$（允许数字化偏差 $\le 5\%$）、$ZT = PF \cdot T / \kappa_{\mathrm{tot}}$（允许偏差 $\le 8\%$）、$\kappa_e = L \sigma T < \kappa_{\mathrm{tot}}$ 及 $S > 0$（P 型符号校验）。
   - 凡出现跨单位换算错误（如 $\mu\mathrm{W/(cm\cdot K^2)}$ 与 $\mathrm{mW/(m\cdot K^2)}$ 混淆）或 $\kappa_e > \kappa_{\mathrm{tot}}$，一律标记 `fail/warning` 并回溯原文图表核实，绝不直接入图。
2. **红线二：形态与方向隔离闸门（Form & Direction Integrity Gate）**
   - **形态四分**：`bulk`（块体固溶体/掺杂）、`composite`（块体复合第二相）、`thin_film`（纯薄膜/超晶格/条带）、`thin_film_composite`（有机-无机/异质结复合膜）严格分图、分表比较。
   - **方向不可混算**：块体/复合样品强制标注 `perpendicular_to_press`（$\perp P$，面内/垂直加压方向）、`parallel_to_press`（$\parallel P$，沿加压方向）或 `unspecified`；若某篇文献电学与热学测量方向不一致或均未说明，**禁止将其用于构建“可信性能前沿”**，而是单列进“计量风险/方向缺失审计图”。
3. **红线三：文内同工艺配对基准闸门（Same-Process Paired Control Gate）**
   - 评估某项改性策略（如过量 Te、某掺杂元素、某纳米第二相、某新型烧结工艺）的真实净增益时，优先采用**同一论文、同一基础工艺、同一测试温度与同一测试方向**下的处理组 vs. 未改性对照组比值（$R_{PF}, R_\kappa, R_{ZT}$），避免把不同实验室的设备系统误差误归因为物理机制增益。
