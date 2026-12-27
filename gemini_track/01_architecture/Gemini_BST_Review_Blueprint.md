# 超越峰值 ZT：P 型 BiₓSb₂₋ₓTe₃ 热电材料的计量审计、多尺度输运解耦与热电–力学 Pareto 前沿

**Beyond Peak *ZT*: Metrology-Audited Transport Physics, Multiscale Defect Engineering, and Thermoelectric–Mechanical Pareto Frontiers in p-Type BiₓSb₂₋ₓTe₃**

> **文档性质**：Gemini 独立轨道（`gemini_track/`）综述整体架构、文献结构定型与首轮定量实证白皮书  
> **版本快照**：2026-12-21 ｜ 基于 300 篇主库题录 + **124 篇**本地已校验全文 PDF（主库 123 篇 + Shi 2022 竞品综述全文）+ 26 篇 Batch 1/2 溯源定量锚点  
> **目标期刊**：第一梯队 *Materials Science and Engineering: R: Reports* / *Progress in Materials Science* / *Energy & Environmental Science*；第二梯队 *Applied Physics Reviews* / *Advanced Energy Materials* / *J. Mater. Chem. A*

---

## 一、选题定位与 2022–2026 竞品综述对标

近五年围绕 Bi₂Te₃ / BiₓSb₂₋ₓTe₃（BST）已发表多篇专题综述，常规“按掺杂元素罗列峰值 ZT”的稿件极易被顶刊编辑部初筛拒稿。本综述以 **“物理计量审计 × 电子/声子解耦 × 非常规制造 × 热电–力学–服役 Pareto”** 为主轴，系统填补现有 7 篇竞品综述的四大结构性空位：

| 竞品综述 / 基准研究（DOI） | 核心聚焦 | 计量审计 | 形态严分 | <i>ZT</i><sub>avg</sub> 解耦 | 力学 Pareto | 开放数据 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Shi et al., *ACS AMI* 2022 (`10.1021/acsami.2c13109`) | 近室温 P 型机制综述 | 弱 | 部分 | 定性 | 局部 | 无 |
| Kumari et al., *STAM-M* 2025 (`10.1080/27660400.2025.2586299`) | Starrydata2 参考成分研究 | 强（基准带） | 块体为主 | 偏曲线 | 无 | 强（非综述） |
| Zhuang, Yu & Li, *Small Sci.* 2025 (`10.1002/smsc.202400284`) | 纳米复合第二相与界面 | 弱 | 仅复合 | 定性 | 局部 | 无 |
| Liu et al., *CMT* 2025 (`10.1002/cmt2.70009`) | 缺陷维度（0D–3D）关联 | 弱 | 块体为主 | 定性 | 提及 | 无 |
| *J. Power Sources* 2025 (`10.1016/j.jpowsour.2025.237722`) | 合成、优化与发电器件 | 无 | 混合 | 弱 | 弱 | 无 |
| Bao et al., *Coord. Chem. Rev.* 2026 (`S0010854526006120`) | 柔性薄膜连续性与器件 | 薄膜专题 | 仅薄膜 | 弱 | 柔性弯曲 | 无 |
| Hu et al., *Mater. Today Electron.* 2026 (`10.1016/j.mtelec.2026.100243`) | 规模化制造与微型制冷 | 偏工程 | 器件导向 | 偏制冷 | 提及 | 无 |
| **本综述（Gemini 独立架构）** | **物理 × 计量 × 制造 × Pareto 全链条定量重评** | **核心主轴** | **严格四分** | **定量解耦** | **独立前沿** | **124 篇实证审计** |

### 核心四条不可替代科学主张

1. **计量危机先于性能竞赛**：98 篇合格 P 型 BST 实验全文中，仅 **8.2%（8/98）** 同时具备完整输运、Hall 载流子、方向/各向异性与力学四维表征；块体/复合文献 **50.0%** 缺失方向披露、**82.4%** 缺失力学数据。
2. **电子–声子–范德华多自由度解耦**：通过 SPB Pisarenko 与加权迁移率 <i>μ</i><sub>W</sub> 区分“反位缺陷浓度回调”与“真实能带/双极抑制增益”；勾勒 2008→2026 声子工程三代跃迁（纳米晶 → 液相挤出位错阵列 → 取向刃型位错、纳米孪晶、范德华表面原子动力学与亚纳米非晶/团簇界面）。
3. **严格四分形态与非常规制造演进**：绝不混排块体、复合材料与薄膜；系统对比工业区熔、热压/SPS 与 2021–2026 超重力场、ML 辅助 3D 打印、LPBF/PECS、卷对卷薄膜及二维 WSe<sub>2</sub> 异质结。
4. **面向器件的 Pareto 工程边界与 MRC-BST 规范**：构建 <i>ZT</i><sub>max</sub> / <i>ZT</i><sub>avg</sub> 与抗压强度 <i>σ</i><sub>c</sub>、维氏硬度 <i>H</i><sub>v</sub> 的定量 Pareto 前沿，打通扩散阻挡层与 1000 小时热服役退化证据，提出 8 项未来投稿最低报告规范（MRC-BST）。

---

## 二、文献结构与 PRISMA 分级总盘（300 篇主库 → 124 篇本地全文）

所有入库题录与本地 PDF 均通过 DOI 精确匹配及 PyMuPDF 原文核验（零虚构文献、零虚构数据）。在 123 篇主库本地全文（另含 1 篇 Shi *ACS AMI* 2022 竞品综述全文，合计 **124 篇**）中，严格划分为 **Tier 1 核心锚点（49 篇）**、**Tier 2 专题支撑与器件示范（57 篇）**、**竞品综述参照（5 篇含 Shi 2022）** 及 **透明剔除/隔离池（13 篇：4 篇纯仿真模型 + 9 篇俄语/高压/会议初稿）**。

![Fig. 1: Annual Evolution, Form Stratification, and Full-Text PRISMA Tiering](../03_data_and_audit/fig1_corpus_landscape.png)

*图 1（Fig. 1 原型）：（a）300 篇主库 2008–2026 年度文献与形态分布，清晰显示 2021–2026 核心窗口内复合、薄膜与柔性体系的爆发；（b）123 篇已校验主库本地全文的 Gemini 独立 PRISMA 四级分层结构（另附库外 Shi 2022 竞品综述 1 篇）。*

### 文献分级与功能职责一览

| 层级 | 篇数 | 涵盖范围 | 在本综述中的确切职责 |
| :--- | ---: | :--- | :--- |
| **Tier 1A：经典里程碑（≤2020）** | **14** | Poudel *Science* 2008、Kim *Science* 2015、Deng *Sci. Adv.* 2018、5 篇 *EES*、2 篇 *Nano Lett.* 等 | 历史范式转折基准与经典机制锚点 |
| **Tier 1B：2021–2026 顶刊核心** | **30** | *PRL* 2025（18 重费米口袋）、*Sci. Adv.* 2024、3 篇 *Nat. Commun.* 2025、2 篇 *EES* 2024–2025、3 篇 *Adv. Sci.*、*ACS Nano*、*Nano Lett.*、*Small* 2026、11 篇 *ACS AMI* 等 | 综述主体定量数据库、新机理剖析与 Pareto 前沿主力样本 |
| **Tier 1C：计量 / 理论 / 界面** | **5** | Candolfi *Nat. Commun.* 2025（异常 L）、Kumari *STAM-M* 2025（Starrydata2）、Yavorsky *PRB* 2011 & *PRB* 2007（DFT）、*Sci. China Mater.* 2023（阻挡层） | 确立物理计量红线、能带张量基础与电极服役界面框架 |
| **Tier 2：专题支撑与器件示范** | **57** | 55 篇合格实证（含 2019 面外 ZT=1.44、2013 高温力学、过量 Te 梯度、相偏析、大尺寸热压、薄膜厚度/基底取向等）+ 2 篇柔性器件示范 | 补齐工艺敏感度、温度/厚度对照并扩大统计覆盖 |
| **Reference_Review：竞品综述** | **5** | Shi *ACS AMI* 2022、*Small Sci.* 2025、*J. Power Sources* 2025、*Results Eng.* 2024、*Sensors* 2021 | 仅用于第 1 节竞品对标，不重复计入原始实验样本 |
| **Exclude / Tier 3：透明隔离** | **13** | 4 篇纯数值/器件仿真模型 + 9 篇俄语/高压极端态/会议草稿 | 明确隔离、透明记录剔除依据，绝不污染定量统计 |

---

## 三、98 篇合格实证全文的计量完备度审计（核心壁垒实证）

通过对 98 篇可完整机器解析的合格 P 型 BST 原创实验全文（块体+复合 68 篇、薄膜+柔性 30 篇）执行全量文本信号审计，我们首次在综述中定量揭示了当前领域的 **“四维表征断层”**：

![Fig. 2: Full-Text Reporting Completeness Audit Across 98 Eligible Experimental PDFs](../03_data_and_audit/fig2_evidence_completeness_audit.png)

*图 2（Fig. 2 原型）：（a）98 篇合格实验全文对 11 项关键表征与计量维度的报告率（四维全齐仅 8.2%）；（b）块体/复合（n=68）与薄膜/柔性（n=30）在方向披露、平均 ZT_avg、力学性能与器件验证四大关键维度上的结构性鸿沟。*

### 三道不可逾越的数据入库“红线”（Three Metrological Gates）

1. **物理自洽性闸门**：每条入库数据必须通过 `PF = S²σ`（允许误差 ≤ 5%）、`ZT = PF·T / κ_tot`（≤ 8%）、`κ_e < κ_tot` 与 `S > 0` 校验；异常数据绝不静默丢弃或混入前沿，而是单独标注作计量警示（如 `Bhatt 2025`）。
2. **形态与方向隔离闸门**：严格四分 `bulk` / `composite` / `thin_film` / `thin_film_composite`；块体与复合数据按 `⊥ Press`、`∥ Press`、`∥ Growth` 与 `Unspecified` 分形标示，严禁混算正交方向。
3. **文内同工艺配对基准闸门**：评价改性净增益时，优先计算同论文、同工艺、同温同向下的处理组 vs. 空白对照比值（`R_PF`, `R_κ`, `R_ZT`），避免跨实验室系统误差伪装成材料机制突破。

---

## 四、综述八节整体架构与 47 篇 Tier 1 核心文献映射

全文规划约 **13,500–15,000 英文词**（对应中文约 25,000 字），配备 **10 张出版级图 + 6 张主证据表**，按“问题与计量定规 → 物理机制解耦 → 形态严分的制造与薄膜 → 力学–界面工程闭环 → 开放数据标准”五段式递进：

| 章节 | 章节标题（中文 / 英文） | 目标篇幅 | 核心科学问题 | 锚定核心图表 | 代表性 Tier 1 文献锚点（ID） |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **S1** | **导论：为何 P 型 BST 需要计量审计式重评** *Introduction: Why a Metrology-Audited Reassessment* | ~1,200 词 | 商业停滞 vs. 实验室刷榜反差；竞品对标与增量贡献 | Fig. 1, Table 1 | `id=24, 14, 298, 299, 300` |
| **S2** | **计量学、物理自洽与各向异性陷阱** ⭐ *Metrology, Self-Consistency, and the Anisotropy Trap* | ~1,800 词 | 方向混算膨胀机制；异常洛伦兹数；四维完备度断层 | Fig. 2, Fig. 3, Table 2 | `id=167, 300, 8, 19, 147, 168, 261` |
| **S3** | **电子输运物理：反位缺陷、能带工程与双极抑制** *Electronic Transport, Band Engineering & Bipolar Suppression* | ~2,200 词 | 解耦浓度回调 vs. <i>μ</i><sub>W</sub> 增益；拉高 300–500 K <i>ZT</i><sub>avg</sub> | Fig. 4, Fig. 5, Table 3 | `id=198, 251, 161, 211, 252, 248, 1, 11` |
| **S4** | **多尺度声子散射与复合界面：量化 <i>μ</i>/<i>κ</i><sub>L</sub> 权衡** *Multiscale Phonon Scattering & Composite Interfaces* | ~2,200 词 | 三代缺陷工程演进；亚纳米/非晶界面；能量过滤审视 | Fig. 6, Fig. 7, Table 4 | `id=24, 25, 22, 20, 14, 157, 245, 7, 9, 202, 214, 205, 134, 231, 250, 253, 218, 222` |
| **S5** | **工艺–微结构–织构耦合与非常规可扩展制造** *Processing Coupling & Scalable Non-Equilibrium Routes* | ~1,800 词 | 同成分跨工艺漂移；超重力、ML-3D 打印、LPBF/PECS、油墨 | Fig. 8, Table 5 | `id=159, 4, 199, 147, 204, 212, 168, 259, 261` |
| **S6** | **薄膜、二维范德华异质结与柔性热电独立基准** *Thin Films, 2D Heterostructures & Flexible Benchmarks* | ~1,800 词 | 卷对卷量产、WSe₂ 异质结、铁电极化；薄膜 κ 测量瓶颈 | Fig. 9 | `id=12, 5, 6, 162, 276, 284, 210, 219, 132, 16, 128` |
| **S7** | **热电–力学 Pareto 前沿、扩散阻挡层与服役可靠性** *TE–Mechanical Pareto, Diffusion Barriers & Reliability* | ~1,500 词 | 破解 (00l) 脆性解理；1000 h 退化；材料→模组效率转化 | Fig. 10, Table 6 | `id=245, 248, 4, 11, 202, 214, 218, 261, 278, 232, 168` |
| **S8** | **数据完备度空白、MRC-BST 规范与材料信息学展望** *Data Gaps, Minimum Reporting Standards & Informatics* | ~1,200 词 | 4 大实验数据盲区；8 项投稿核查表；可信 ML 前置门槛 | Table 6 (下) | 综合全库 104 篇审计结果 + `id=199, 300` |

### 47 篇 Tier 1 核心文献按六大专题模块速查表

- **模块 A（计量、各向异性与理论，6 篇）**：Candolfi *Nat. Commun.* 2025 (`167`) · Kumari *STAM-M* 2025 (`300`) · Deng *Sci. Adv.* 2018 (`8`) · Yavorsky *PRB* 2011 (`19`) · Pindel *ACS AMI* 2026 (`147`) · Ind. ZM High-Te *ACS AMI* 2025 (`168`)
- **模块 B（电子输运、反位缺陷与双极抑制，8 篇）**：Cheng *Sci. Adv.* 2024 (`198`) · Bai *Adv. Sci.* 2022 (`251`) · Mansoor *EES* 2025 (`161`) · Qu *ACS AMI* 2024 (`211`) · Plasma BM *ACS AMI* 2022 (`252`) · WA-SPS BST-Cu *ACS AMI* 2022 (`248`) · Li *EES* 2020 (`1`) · Zheng *EES* 2017 (`11`)
- **模块 C（三代多尺度声子工程，7 篇）**：Poudel *Science* 2008 (`24`) · Ma *Nano Lett.* 2008 (`25`) · Lan *Nano Lett.* 2009 (`22`) · Shen *EES* 2010 (`20`) · Kim *Science* 2015 (`14`) · Liu/Chen *Nat. Commun.* 2025 (`157`) · Qin *Adv. Sci.* 2022 (`245`)
- **模块 D（复合第二相与亚纳米/非晶界面，11 篇）**：Deng *EES* 2018 (`7`) · Pakdel *JMCA* 2018 (`9`) · Jin *ACS Nano* 2024 (`202`) · POM Cluster *Nano Lett.* 2024 (`214`) · Tan *Adv. Sci.* 2024 (`205`) · Ma *Nano Res.* 2026 (`134`) · BST/SiC *JMCA* 2023 (`231`) · Cu₈GeSe₆ *ACS AMI* 2022 (`250`) · BaTiO₃ *ACS AMI* 2022 (`253`) · BST/PEEK *ACS AMI* 2024 (`218`) · CrSb *APL* 2024 (`222`)
- **模块 E（非常规先进制造与可扩展成型，5 篇）**：Zhou *Nat. Commun.* 2025 (`159`) · Qiu *EES* 2019 (`4`) · Song *JMCA* 2024 (`199`) · Ink Processing *EES* 2024 (`204`) · Paintable TE *ACS AMI* 2024 (`212`)
- **模块 F（薄膜、二维异质结与器件界面，10 篇）**：Bulman *Nat. Commun.* 2016 (`12`) · Varghese *AFM* 2019 (`5`) · Chen *Nanoscale* 2019 (`6`) · Roll-to-Roll *Nat. Commun.* 2025 (`162`) · Curved Membrane *ACS Energy Lett.* 2021 (`276`) · Cu₂Se-Printed *ACS AMI* 2021 (`284`) · W-Doped Film *ACS AMI* 2024 (`210`) · Ferroelectric Film *ACS AMI* 2024 (`219`) · BST/WSe₂ *Small* 2026 (`132`) · Diffusion Barriers *Sci. China Mater.* 2023 (`232`)

---

## 五、Batch 2A + 2B 首批定量实证进展（已出 Fig. 5 与 Fig. 10 原型）

在首轮 14 篇基础之上，Gemini 线现已完成 **12 篇新增旗舰全文（6 篇经典基准 + 6 篇 2021–2025 力学/双极/各向异性/工业稳定性核心文）** 的原文逐页核对与精读卡片归档，形成覆盖 **20 篇独立代表性文献、23 组基准样品** 的严格溯源表（`gemini_batch2_benchmarks.csv`，所有缺失项均以 `NaN` 标示）。

### 实证一：峰值 <i>ZT</i><sub>max</sub> vs. 平均 <i>ZT</i><sub>avg</sub> 双极保留率前沿（Fig. 5）

![Fig. 5: ZT_avg vs. ZT_max Bipolar Retention Frontier and Metrology Audit](../03_data_and_audit/fig5_zt_avg_vs_zt_max_bipolar.png)

*图 5（Fig. 5 原型）：已核验样本（23 组基准中有 15 组作者明确报告了 ZT_avg）的双极保留率分布。实心点代表已明确披露测量方向（圆形 ⊥P、方形 ∥P、三角 ∥Growth），空心菱形提示未说明方向，红色空心叉号直接高亮物理自洽校验失败的异常样本（Bhatt 2025）。*

- **核心定量洞察**：传统商业区熔对照（`Zheng 2017 ZM`）在 298–523 K 温区受双极激起严重拖累，保留率 `ZT_avg / ZT_max` 仅 **0.59**；而 2022–2025 年通过载流子优化与双极抑制（WA-SPS Cu 掺杂 0.95、AgSbTe₂ 合金化 0.93、CsPbI₃ 复合 0.93、Sb₂Si₂Te₆ 复合 0.89、亚纳米 POM 团簇 0.88、超重力场 0.85），验证样本中位保留率已跃升至 **0.857**。

### 实证二：热电–力学性能 Pareto 前沿（Fig. 10）

![Fig. 10: Thermoelectric-Mechanical Pareto Frontier (Compressive Strength and Vickers Hardness)](../03_data_and_audit/fig10_thermoelectric_mechanical_pareto.png)

*图 10（Fig. 10 原型）：（a）峰值 ZT_max vs. 抗压强度 σ_c（MPa）实测 Pareto 前沿；（b）峰值 ZT_max vs. 维氏硬度 H_v（GPa）实测 Pareto 前沿。左侧浅红阴影清晰标示传统商业区熔晶锭的脆性解理禁区（σ_c < 45 MPa，H_v ≤ 0.50 GPa）。*

- **核心定量洞察**：
  - **抗压强度跃迁 6–18 倍**：传统 ZM 晶锭抗压强度仅 14–37 MPa，极易沿 `(00l)` 范德华面解理崩边；经 TIFS–PAS（80 MPa）、SLM 3D 打印（91 MPa）、大尺寸 WA-SPS（102 MPa）与气雾化热压（106 MPa）可突破百兆帕关口；而 **相干纳米孪晶强化**（Qin *Adv. Sci.* 2022）在不牺牲宽温区 `ZT_avg = 1.07` 的前提下将抗压强度推升至 **>250 MPa**，主导当前热电–力学 Pareto 凸包。
  - **维氏硬度跃升 +42%–50%**：由商业 ZM 的 0.45–0.50 GPa 提升至 WA-SPS（0.60 GPa）与 AgBiSe₂ 层间键合强化体系（**0.75 GPa**）。
  - **正交各向异性工程两难**（`id=261` *J. Mater. Sci.* 2022）：大尺寸热压块体中，热电最优方向（`⊥P`, ZT=1.20，高出 >20%）与抗压最优方向（`∥P`, 106 MPa）正交错位，印证了单向刷榜的局限性。

### Batch 2 代表性核验数据精选（均附 PDF 原文页码溯源）

| 文献锚点（ID） | 形态 / 工艺 | 测量方向 | <i>ZT</i><sub>max</sub> (<i>T</i><sub>peak</sub>) | <i>ZT</i><sub>avg</sub> (温区) | 力学实测（<i>σ</i><sub>c</sub> / <i>H</i><sub>v</sub>） | 器件实测（Δ<i>T</i><sub>max</sub> / <i>η</i>） | 溯源页码 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Zheng 2017 (`11`) ZM 对照 | 块体 / ZM | ∥Growth | 1.00 (323 K) | 0.59 (298–523 K) | 14 MPa / 0.45 GPa | — | p. 1, 12 |
| Zheng 2017 (`11`) TIFS–PAS | 块体 / TIFS–PAS | ⊥Press | 1.20 (373 K) | 0.86 (298–523 K) | 80 MPa / 0.53 GPa | η = 5.2% (ΔT=250 K) | p. 1, 12 |
| Qiu 2019 (`4`) SLM 3D 打印 | 块体 / SLM | ∥BD | 1.10 (325 K) | NaN | 91 MPa (⊥50 MPa) / NaN | ΔT_max = 62 °C | p. 1, 6, 8 |
| AgBiSe₂ 2021 (`278`) | 块体 / HP | ⊥Press | 1.10 (375 K) | 0.94 (300–500 K) | NaN / **0.75 GPa** | — | p. 2, 4, 5 |
| WA-SPS Cu0.05 2022 (`248`) | 块体 / 50 mm SPS | ∥Press | 1.31 (425 K) | **1.24** (300–500 K) | 102 MPa / 0.60 GPa | 6.91 W (ΔT≈200 K) | p. 1, 8, 9 |
| Qin 2022 (`245`) 纳米孪晶 | 块体 / SPS+HD | ⊥Press | 1.20 (373 K) | 1.07 (303–523 K) | **250+ MPa** / NaN | — | p. 1, 2, 7 |
| Gas-Atom. HP 2022 (`261`) | 块体 / 200 g HP | ⊥P (TE) / ∥P (力) | 1.20 (350 K) | NaN | 106 MPa / 0.576 GPa | — | p. 1, 8, 9 |
| Qu 2024 (`211`) AgSbTe₂ | 块体 / BM–SPS | ⊥Press | 1.35 (393 K) | **1.25** (303–483 K) | NaN | — | p. 1–3 |
| POM Cluster 2024 (`214`) | 复合 / SPS | ∥Press | 1.46 (348 K) | **1.28** (298–473 K) | NaN | η = 6.0% (ΔT=222 K) | p. 1, 2, 7 |
| Jin 2024 (`202`) CsPbI₃ | 复合 / SPS | ∥Press | 1.50 (400 K) | **1.40** (298–523 K) | 硬度显著提升（图6g） | ΔT=64/81 K; **η=7.3%** | p. 1, 3, 5, 8 |
| Zhou 2025 (`159`) 超重力 | 块体 / Super-G | ∥Growth | **1.91** (375 K) | **1.63** (300–500 K) | NaN | 5.5 W (127-pair) | p. 2, 3, 7 |
| Ind. ZM +3% Te 2025 (`168`) | 块体 / 工业 ZM | ∥Growth | 1.11 (343 K) | NaN | NaN | 250 °C/1000 h 衰减 8% | p. 3, 5 |

---

## 六、残余文献缺口披露与下阶段执行路线图

### 1. 透明披露的 8 篇残余订阅缺口（不阻碍当前撰写，投稿前择机补齐）
- 力学与经典补强：Zheng *Adv. Energy Mater.* 2014 (`10.1002/aenm.201401391`)、梯度纳米孪晶 *AFM* 2024 (`10.1002/adfm.202315591`)、*Scripta Mater.* 2022 (`10.1016/j.scriptamat.2022.114801`)、Xie *APL* 2009 (`10.1063/1.3097026`)、Li *AFM* 2013 (`10.1002/adfm.201300146`)、Yu *Nano Energy* 2017 (`10.1016/j.nanoen.2017.05.031`)、循环液相 SPS *AFM* 2021 (`10.1002/adfm.202009681`)、*Joule* 2024 (`10.1016/j.joule.2024.08.009`)。

### 2. 下一阶段四步推进排期（全部在 `gemini_track/` 内闭环）
1. **Batch 2C 薄膜/柔性专项抽取（8 篇）+ 300 K Hall/Pisarenko 补全**：生成 **Fig. 4（SPB Pisarenko + μ_W）**、**Fig. 7（PF–κ & B 因子）** 与 **Fig. 9（独立薄膜版图）**。
2. **核心壁垒章先行出稿（`05_manuscript_drafts/`）**：率先撰写 **Section 2（计量学与各向异性陷阱）** 与 **Section 7（热电–力学 Pareto 与可靠性）**，形成 Pre-submission Inquiry 核心样章。
3. **物理与工艺主体章节撰写**：推进 **Section 3（电子与双极）**、**Section 4（三代声子工程与复合界面）**、**Section 5（非常规制造）** 与 **Section 6（薄膜与异质结）**。
4. **首尾收束与全稿质检**：完成 **Section 1（导论）**、**Section 8（MRC-BST 清单与展望）**、全引用核对与开放溯源数据包打包。
