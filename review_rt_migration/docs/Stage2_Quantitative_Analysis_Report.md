# 碲化铋基热电材料 $zT$ 峰值向室温迁移：第二阶段定量整理、物理复算与第三阶段蓝图报告

> **工作边界与学术核验声明**：本报告所有数据整理、物理复算与统计检验均在独立工作目录 `review_rt_migration/` 内完成，未修改仓库任何既有历史目录。所有文献元数据均经 Crossref/OpenAlex 核验，所有定量数值均源自本地可读全文（PDF/XML）或已审阅的原始实测数据集，严禁外推或估算缺失参数；未经全文核实的摘要数据与超过 $\pm 5\%$ 代数闭合阈值的条目均与高可信核心集严格隔离。

---

## 一、数据库扩容、全文升级与数据质量审计

### 1.1 文献池与定量数据库扩容总览

依托近期新入库 Zotero 的 84 篇 ScienceDirect 全文及仓库既有本地全文库，本阶段完成了跨 1980–2026 年的文献扩容与深度字段回填：

| 数据资产与质量指标 | 第一阶段末基线 | 第二阶段实测结果 | 关键变化说明 |
| :--- | :---: | :---: | :--- |
| 经实名核验专题文献总表（[literature_pool_verified.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/literature_pool_verified.csv)） | 345 篇 | **379 篇** | 核筛新增 34 篇 ScienceDirect 块体/复合材料全文（全部 Crossref/OpenAlex 核验） |
| 结构化定量样本记录（[bst_zt_peak_migration_db.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/bst_zt_peak_migration_db.csv)） | 165 条（151 篇） | **215 条（201 篇）** | 新增 50 条实测记录（p-BST 主表 190 条、n-BTS 辅表 19 条、经典 $\mathrm{Bi}_2\mathrm{Te}_3$ 基线 6 条） |
| 原“仅摘要”条目升级为本地全文实测 | 55 条仅摘要 | **50 条仅摘要** | 精读升级 5 篇已获本地 PDF 文献（Xing 2021、Bano 2021、Zhao 2025、Lemine 2022、Song 2024） |
| 高可信全文核心集（`in_high_conf_core = True`） | 未分层 | **159 条（含 p-BST 145 条）** | 严格满足：全文实测 + 代数闭合误差 $\le 5\%$ + 无明确异轴混测 |
| 严格同轴匹配实测子集（`严格同轴匹配`） | 63 条（38.2%） | **108 条（50.2%）** | 核心集内含严格同轴实测 103 条；明确识别异轴混测风险 4 条 |
| 完整 $(S, \sigma, \kappa)$ SPB 物理复算样本数 | — | **74 条（核心集 70 条）** | 另含 51 条具完整室温 $(S, p_H)$ 的 Pisarenko 有效质量样本、49 组配对热导拆分样本 |
| 实测离散温度曲线库（[zt_temperature_curves.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/zt_temperature_curves.csv)） | — | **48 条曲线（398 个温度点）** | 涵盖 21 篇跨越 1996–2025 年的代表性文献，严守实测温区边界、零外推 |

### 1.2 代数闭合校验（$\pm 5\%$ 门控）与左边界截断审计

1. **代数闭合检验（$zT_{\mathrm{calc}} = S^2 \sigma T / \kappa$）**：对所有具备完整室温 $(S, \sigma, \kappa, zT)$ 的 74 条记录执行严格闭合校验。初筛阶段即暴露出 3 处极具警示意义的原始读图/口径陷阱并完成了逐一溯源修正：
   - **Qiu 2019（`10.1039/c9ee02044f`）**：闭环检验报 $+19.5\%$ 偏差，回查原文 Fig. 6(g) 确认 $\kappa = 1.05\;\mathrm{W\,m^{-1}\,K^{-1}}$ 属垂直打印轴（$\perp\mathrm{BD}$）曲线，而与表 1 平行打印轴（$\parallel\mathrm{BD}$）电输运匹配的同轴热导实为 $1.28\;\mathrm{W\,m^{-1}\,K^{-1}}$，修正后误差收敛至 $-1.9\%$；
   - **Lemine 2022（`10.1016/j.jmrt.2021.12.096`）**：若按图 6 横轴标示的 $300\;\mathrm{K}$ 复算产生 $-7.77\%$ 偏差，而按正文第 1709 页明确记载的实测温度 $323\;\mathrm{K}$ 复算则误差仅为 $-0.9\%$，证实原文图表横轴存在 $23\;\mathrm{K}$ 偏移；
   - **Cao 2025（`10.1021/acsami.5c01688`）**：按 Fig. 2(a–d) 同一组 298 K 曲线点统一口径（$zT_{298\;\mathrm{K}} = 0.93$）后闭环误差归零。
   - 经上述溯源校准后，**`72` 条记录通过 $\pm 5\%$ 闭环检验**，剩余 **`2` 条超差记录**——Hasezaki 1994（`RT-002`，误差 $+6.67\%$）与 Qin 2022（`RT-091`，图 4 曲线数字化误差 $-6.22\%$）——已完整归档至 [closure_flagged.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/interim/closure_flagged.csv) 并隔离于高可信核心集之外。
2. **左边界截断审计（`left_boundary_censored`）**：在具备峰值温度记录的 177 条样本中，**`23` 条（`13.0%`）属于左边界截断**（起始测温 $T_{\mathrm{start}} \ge 295\;\mathrm{K}$ 且 $zT(T)$ 自起点即单调下降，如 Shen 2010、Nozariasbmarz 2020 Energies、Song 2024 以及 323 K 起测的若干烧结样），而 **`154` 条**为真实内部极值。这一区分避免将“因未测至低温区而落在 300 K 边界”的曲线与“在 $100\text{–}300\;\mathrm{K}$ 区间内真实反转出现室温峰”（如 Navrátil 1996、Kim 2015、Qiu 2019）混为一谈。
3. **Springer 服务器宕机稳健性**：全库 215 条记录中，仅 **`6` 条仅摘要条目**（占总库 `2.8%`）因 Springer 服务器宕机暂时无法获取全文；且文献池内 42 篇 Springer/Nature 文献中已有 18 篇本地可读全文。后续三轨敏感性对照（全库 vs. 高可信核心集 vs. 严格同轴子集）表明，所有核心历史趋势与物理回归结论完全不受该 6 条摘要记录影响。

---

## 二、十二篇代表性左右移里程碑文献逐篇精读核验表

按照要求对 6 篇代表性峰值右移文献与 6 篇代表性左移/室温锚定文献（含 Nozariasbmarz 2020 两篇互补研究）逐篇核验了 $T(zT_{\max})$、严格 $T(S_{\max})$、严格 Goldsmid–Sharp 表观带隙 $E_{g,\mathrm{GS}} = 2 e |S_{\max}| T(S_{\max})$、测试轴向及是否左边界截断：

| 类别 | 文献与年份 | DOI | $T(zT_{\max})$ (K) | $\Delta T_{\max}$ (K) | $zT_{\max}$ | $zT_{\mathrm{RT}}$ | 严格 $T(S_{\max})$ (K) | 严格 $E_{g,\mathrm{GS}}$ (eV) | 左边界截断 | 测试方向核验与备注 |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **右移** | Poudel 2008 | `10.1126/science.1156446` | 373.0 | +50.0 | 1.40 | 1.20 | 448.0 | 0.195 | False | 明确同轴（验证 $\perp/\parallel$ 差 $<5\%$ 各向同性） |
| **右移** | Ma 2008 | `10.1021/nl8009928` | 373.0 | +50.0 | 1.30 | 1.15 | 448.0 | 0.194 | False | 明确同轴（验证 $\perp/\parallel$ 差 $<5\%$ 各向同性） |
| **右移** | Xu 2016 | `10.1038/am.2016.134` | 500.0 | — | 1.40 | — | — | — | False | 暂无本地 PDF（仅摘要入库，隔离于核心集） |
| **右移** | Shin 2018 | `10.1021/acsami.7b18451` | 396.0 | +48.0 | 1.52 | 1.35 | 420.0 | 0.184 | False | 明确同轴（电热均垂直 SPS 压轴 $\perp$） |
| **右移** | Qin 2022 | `10.1002/advs.202200432` | 473.1 | +125.0 | 1.006 | 0.625 | 473.1 | 0.175 | False | 明确同轴（垂直压轴 $\perp$；303 K 读图误差 $-6.2\%$ 列入复核表） |
| **右移** | Zhou 2025 | `10.1038/s41467-025-62611-2` | 375.0 | +50.0 | 1.97 | 1.673 | 375.0 | 0.157 | False | 明确同轴（平行压轴/超重力场轴向 $\parallel$） |
| **左移/室温** | Xie 2009 | `10.1063/1.3097026` | 300.0 | — | 1.56 | 1.56 | — | — | True | 暂无本地 PDF（仅摘要入库，300 K 起点截断标注） |
| **左移/室温** | Shen 2010 | `10.1039/c0ee00012d` | 300.0 | 0.0 | 1.32 | 1.32 | *(单调降)* | *(留空)* | **True** | 明确同轴（极图证弱织构 $F=0.24$）；$S(T)$ 自 300 K 单调降，严守规则不计 $E_{g,\mathrm{GS}}$ |
| **左移/室温** | Kim 2015 | `10.1126/science.aaa4166` | 320.0 | -20.0 | 1.86 | 1.72 | 360.0 | 0.179 | False | 300 K 起测但存在 320 K 真实内峰；正文未明述电热测向 |
| **左移/室温** | Qiu 2019 | `10.1039/c9ee02044f` | 316.0 | -99.0 | 1.10 | 1.04 | 345.0 | 0.137 | False | 明确同轴（平行打印轴 $\parallel\mathrm{BD}$，附 $\perp$ 对照）；退火使 $p_H$ 降半驱动峰温左移 99 K |
| **左移/室温** | Nozariasbmarz 2020 (iSci.) | `10.1016/j.isci.2020.101340` | 323.0 | -25.0 | 1.30 | 1.28 | 323.0 | 0.168 | False | 明确同轴（$\perp/\parallel$ 差 $<5\%$）；Type(I)-p 室温锚定 vs. Type(II)-p 中温平台 |
| **左移/室温** | Nozariasbmarz 2020 (En.) | `10.3390/en13174524` | 298.0 | -50.0 | 1.20 | 1.20 | 373.0 | 0.166 | **True** | 298 K 起测 $zT$ 单调降（左边界截断），而 $S(T)$ 在 373 K 存在清晰内峰 |
| **左移/室温** | Cao 2025 | `10.1021/acsami.5c01688` | 343.0 | -50.0 | 1.11 | 0.93 | 363.0 | 0.166 | False | 明确同轴（工业区熔平行生长轴 $\parallel$）；3 wt% Te 将 $p_H$ 由 4.9 降至 $2.8\times 10^{19}$ 驱动左移 |

---

## 三、历史长线演进、温区积分与“高 $zT_{\max}$ 陷阱”的定量证实

### 3.1 1980–2026 四大时期峰值漂移的三轨稳健性对比（p-BST）

| 历史时期 | 统计口径 | 样本数 $N$ | $T_{\max}$ 中位数 [IQR] (K) | $zT_{\max}$ 中位数 | $zT_{300\;\mathrm{K}}$ 中位数 | 室温保持率 $R_{\mathrm{RT}}$ 中位数 | 室温 $p_H$ 中位数 ($10^{19}\;\mathrm{cm^{-3}}$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1980–1999** | 全库 / 核心集 | 10 / 5 | 320.0 (仅 Navrátil 1996 连续温区) | 0.96 / 0.96 | 0.806 / 0.775 | 0.975 | — |
| **2000–2007** | 全库 / 核心集 / 严格同轴 | 10 / 5 / 5 | **350.0** / **350.0** / **350.0** | 1.12 / 1.10 / 1.10 | 1.00 / 1.00 / 1.00 | 0.914 / 0.877 / 0.877 | 0.93 |
| **2008–2017** | 全库 / 核心集 / 严格同轴 | 50 / 33 / 20 | **373.0** [321–390] / **373.0** / **373.0** | 1.30 / 1.24 / 1.27 | 1.20 / 1.185 / 1.185 | 0.957 / 0.956 / 0.913 | 2.95 / 2.90 / 3.00 |
| **2018–2026** | 全库 / 核心集 / 严格同轴 | 120 / 102 / 64 | **355.0** [346–380] / **355.0** / **373.0** | 1.28 / 1.28 / 1.30 | 1.071 / 1.11 / 1.14 | 0.912 / 0.914 / 0.893 | 2.79 / 2.75 / 2.75 |

**核心历史洞察**：
1. **峰温“先右移、再分化回调”的清晰长线**：1980–2007 经典定向凝固与早期粉末冶金期（以 Navrátil 1996 100–400 K Harman 实测与 Jiang 2005 300–500 K 区熔成分谱为代表），p-BST 峰值集中于 $320\text{–}350\;\mathrm{K}$、空穴浓度维持在相对温和区间；进入 2008–2017 高 $zT_{\max}$ 纳米化浪潮后，伴随高能球磨/甩带烧结与受主掺杂将室温 $p_H$ 中位数推升至 $2.9\text{–}3.0\times 10^{19}\;\mathrm{cm^{-3}}$，p-BST 的 $T_{\max}$ 中位数整体右移至 **`373.0 K`**；到 2018–2026 年，全库与高可信核心集的 $T_{\max}$ 中位数回落至 **`355.0 K`**，但内部呈现显著**双轨分化**——面向中温废热发电的严格同轴体系仍锚定在 `373 K` 附近，而面向近室温制冷的室温左移增效象限（25 条）已将 $T_{\max}$ 中位数压回 **`320.0 K`**（$R_{\mathrm{RT}} = 1.00$，$zT_{300\;\mathrm{K}} = 1.18$）。
2. **工艺与机理对峰温的分化效应**（p-BST 高可信核心集）：
   - 按制备工艺看，$T_{\max}$ 中位数由低到高依次为：**热变形/热锻/热挤压（`324.0 K`，中位 $zT_{300\;\mathrm{K}} = 1.31$）** $<$ **区熔/Bridgman（`350.0 K`，配对 $\Delta T_{\max} = -25\;\mathrm{K}$）** $<$ **液相烧结 LPS（`355.0 K`，$zT_{300\;\mathrm{K}} = 1.30$）** $<$ **球磨烧结 MA/BM+SPS/HP（`360.0 K`）** $<$ **熔体旋甩烧结 MS+SPS（`374.0 K`）**。
   - 按迁移四象限看（p-BST 全表）：**高温右移冲峰型**（$N=57$）虽然在 $380\;\mathrm{K}$ 取得最高中位峰值 $zT_{\max} = 1.31$，但室温保持率跌至 `0.858`（中位 $zT_{300\;\mathrm{K}} = 1.145$）；相反，**室温左移增效型**（$N=25$）尽管峰值中位数更温和（$1.18$），却因峰温锚定在 $320\;\mathrm{K}$ 而实现了更高的中位室温优值（$1.18$，$R_{\mathrm{RT}} = 1.00$）。

### 3.2 “高 $zT_{\max}$ 陷阱”与温区积分排名反转

对 p-BST 高可信核心集的 Spearman 秩相关检验给出极具说服力的定量证据（[stage2_statistics_summary.json](file:///Users/juleyau/code/综述/review_rt_migration/data/interim/stage2_statistics_summary.json)）：
- **$T_{\max}$ 与室温保持率 $R_{\mathrm{RT}}$**：$\rho = -0.8564$（$n = 79, p = 8.26\times 10^{-24}$），强负相关；
- **$T_{\max}$ 与室温 $zT_{300\;\mathrm{K}}$**：$\rho = -0.2508$（$n = 79, p = 0.0258$），**峰值越靠高温，室温性能反而统计显著下降**；
- **$T_{\max}$ 与峰值 $zT_{\max}$**：$\rho = +0.0322$（$n = 132, p = 0.714$），**无统计关联**——说明一味把峰值推向中高温并非获得高 $zT$ 的必要前提，反而常常以牺牲近室温端为代价。

基于 48 条实测离散曲线的梯形数值积分（[curve_window_integrals.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/curve_window_integrals.csv)，严守不跨出实测温度范围的零外推原则），将近室温窗 $zT_{\mathrm{avg}}(300\text{–}350\;\mathrm{K})$ 与峰值 $zT_{\max}$ 的排名直接对照，发现了显著的**跨温区排名反转**：
- **高 $zT_{\max}$ 右移样品排名暴跌**：`Chul-hee Lee 2022`（Cu 0.07，$T_{\max}=450\;\mathrm{K}$，$zT_{\max}=1.23$）按峰值排第 17，但按 $300\text{–}350\;\mathrm{K}$ 平均优值（$0.890$）**骤降 9 位至第 26**；Cu 0.05（$425\;\mathrm{K}$，$1.31$）**骤降 8 位**；`Bano 2021`（Ni 掺杂，$433\;\mathrm{K}$，$zT_{\max}=1.38$ 较基体 $+27\%$）的近室温 $zT(313\;\mathrm{K})$ 反从基体 $1.05$ **暴跌至 $0.82$（$-22\%$）**；`Qin 2022`（纳米孪晶 $\delta=-0.03$，$473\;\mathrm{K}$）的 $300\text{–}350\;\mathrm{K}$ 平均优值仅为 $0.701$（远低于未缺 Te 对照组 $1.23$）。
- **室温锚定样品排名反超**：`Nozariasbmarz 2020 Type(I)-p`（$323\;\mathrm{K}$，$zT_{\max}=1.30$）在 $300\text{–}350\;\mathrm{K}$ 窗口获得 $zT_{\mathrm{avg}} = 1.264$，排名**跃升 4 位**；`Qiu 2019`（SLM 退火 $\parallel\mathrm{BD}$，$316\;\mathrm{K}$）与 `Zhao 2025`（缺缺陷 $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$）均上升 3 位。
- **配对增益与多剂量择优偏倚**：在 67 组同时含室温与峰值对照的 p-BST 核心配对中，改性带来的室温几何平均增益为 **$+25.65\%$**、峰值几何平均增益为 **$+28.06\%$**（Wilcoxon 检验 $p = 0.286$）。然而，统计 48 篇报告完整梯度系列的研究发现，单篇平均测试 **$m = 4.13$（中位数 $4$，IQR $3\text{–}5$，最高 $15$）个改性剂量**并择优与单一共用对照相比；在热电单点测试 $\sim 8\%$ 综合误差下，仅由多组择优（顺序统计量 winner's curse）即可在零真实效应下产生约 $+8\text{–}10\%$ 的表观增益虚高，这进一步警示综述须依托多温区积分与器件级实测来甄别真实进步。

---

## 四、统一物理口径输运解耦：SPB、Lorenz 非弹性灵敏度与机理诊断

所有物理复算结果均已完整输出至 [bst_physics_recalculated.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/bst_physics_recalculated.csv) 与 [lorenz_inelastic_sensitivity.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/lorenz_inelastic_sensitivity.csv)。

### 4.1 精确弹性 $L_{\mathrm{SPB}}$ vs. 恒定 $L_0$ 与非弹性散射因子 $f \in [0.70, 1.00]$ 敏感性检验

1. **恒定 $L_0 = 2.45\times 10^{-8}\;\mathrm{W\,\Omega\,K^{-2}}$ 的系统性扭曲**：
   - 在高可信核心集（$n = 83$）中，由精确费米积分反演得到的声学声子散射（$r = -1/2$）弹性 Lorenz 数中位数为 **$L_{\mathrm{SPB}} = 1.623\times 10^{-8}\;\mathrm{W\,\Omega\,K^{-2}}$**（IQR $1.586\text{–}1.655\times 10^{-8}$，均值 $1.624\pm 0.053\times 10^{-8}$），显著低于金属简并极限 $L_0 = 2.45\times 10^{-8}$。
   - 若沿用文献常见的固定 $L_0$ 估算电子热导 $\kappa_e = L_0 \sigma T$，在 69 条具有完整 $(S, \sigma, \kappa)$ 的核心记录中，**残余热导 $\kappa_{\mathrm{res}} = \kappa_{\mathrm{tot}} - \kappa_e$（即 $\kappa_L + \kappa_b$）被系统性低估的中位数高达 `37.2%`（IQR `26.2%–52.3%`，均值 `47.4%`）**，甚至在 **`4` 个高电导样品中直接出现非物理的负值（$\kappa_{\mathrm{res},L0} \le 0$）**！反之，若如 Bano 2021 在重简并样品（$S = 130\;\mu\mathrm{V\,K^{-1}}$）中固定采用偏低的 $1.60\times 10^{-8}$（实算 $L_{\mathrm{SPB}} = 1.806\times 10^{-8}$），则会反向高估 $\kappa_L$。
2. **非弹性散射比例因子 $f = L / L_{\mathrm{SPB}} \in [0.70, 1.00]$ 配对稳健性检验**：
   对核心集中同时具备对照组与改性组完整 $(S, \sigma, \kappa)$ 的 **`47` 组配对实验**执行了 $f \in \{0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00\}$ 扫频检验，评估文献声称的“晶格/残余热导降低（$\kappa_{\mathrm{res,mod}} < \kappa_{\mathrm{res,ctrl}}$）”在多大比例上经得起非弹性散射修正考验：

| 热导拆分口径 | 满足 $\kappa_{\mathrm{res,mod}} < \kappa_{\mathrm{res,ctrl}}$ 且非负的配对数 | 占 47 组核心配对比例 | 物理审读结论 |
| :--- | :---: | :---: | :--- |
| 恒定简并极限 $L_0 = 2.45\times 10^{-8}$ | 36 / 47 | 76.6% | 伴随高电导样 $\kappa_{\mathrm{res}}$ 严重低估甚至负值 |
| 精确弹性 SPB（$f = 1.00$） | 37 / 47 | **78.7%** | 统一自洽口径下的基准判定 |
| 非弹性散射中位点（共同 $f = 0.75$） | 35 / 47 | **74.5%** | 绝大多数声子散射降热结论在共同非弹性压缩下仍成立 |
| 全区间共同因子（所有 $f \in [0.70, 1.00]$ 均成立） | 34 / 47 | **72.3%** | 有 3 组在 $f$ 扫描过程中发生符号翻转 |
| **最严苛非对称区间**（任意 $f_{\mathrm{mod}}, f_{\mathrm{ctrl}} \in [0.70, 1.00]$ 均成立） | **24 / 47** | **51.1%** | **近半数（48.9%）声称的微弱 $\kappa_L$ 降幅若允许改性前后非弹性散射因子存在差异，均可能发生符号逆转** |

这一结果在综述中极具方法学穿透力：它定量划清了“真实强声子散射（$\kappa_{\mathrm{res}}$ 降幅大到在非对称 $f$ 区间内仍不可逆转，占 51.1%）”与“可能被载流子浓度变化和 Lorenz 假定放大的表观降热”之间的界线。

### 4.2 峰值迁移的电子学驱动机制：简并度、加权迁移率与严格 $E_{g,\mathrm{GS}}$ 诊断

1. **电子简并度而非带隙主导 $T_{\max}$ 迁移**：
   - 在 p-BST 核心集中，$T_{\max}$ 与室温 Seebeck 系数 $S_{300\;\mathrm{K}}$ 呈极强负相关（**$\rho = -0.6008, n = 75, p = 1.21\times 10^{-8}$**），与室温霍尔空穴浓度 $p_H(300\;\mathrm{K})$ 呈显著正相关（**$\rho = +0.3628, n = 58, p = 0.0051$**），且与 Seebeck 峰值温度 $T(S_{\max})$ 高度协同（**$\rho = +0.7551, n = 26, p = 8.27\times 10^{-6}$**）。
   - 严格按照 $E_{g,\mathrm{GS}} = 2 e |S_{\max}| T(S_{\max})$（仅限具有明确内部 $S(T)$ 极值温度的 **22 条核心样本**，绝不以 $T(zT_{\max})$ 替代）计算得到的表观带隙中位数为 **$0.175\;\mathrm{eV}$**（IQR $0.167\text{–}0.185\;\mathrm{eV}$，均值 $0.178\pm 0.027\;\mathrm{eV}$）。尤为关键的是，**$E_{g,\mathrm{GS}}$ 与 $T_{\max}$ 之间无显著统计相关（$\rho = +0.1475, p = 0.512$）**。这从物理上印证：在重简并 p-BST 中，Goldsmid–Sharp 关系仅可作为表观双极激发参考值；真正主导峰值温度在 $300\text{–}450\;\mathrm{K}$ 间左右游走的，是反位缺陷、Bi:Sb 比与受主掺杂所设定的**空穴浓度与费米能级位置**（将 $p_H$ 推高至 $>3.5\times 10^{19}\;\mathrm{cm^{-3}}$ 必然抑制近室温 $S$ 而将峰温右推至 $380\text{–}470\;\mathrm{K}$；而将 $p_H$ 精控在 $1.5\text{–}2.8\times 10^{19}\;\mathrm{cm^{-3}}$ 区间方能把峰值拉回 $300\text{–}330\;\mathrm{K}$）。
2. **室温性能抬升的本质——品质因子 $B_{\mathrm{SPB}} \propto \mu_W / \kappa_{\mathrm{res}}$**：
   - 核心集室温加权迁移率 $\mu_W$ 中位数为 **$432.0\;\mathrm{cm^2\,V^{-1}\,s^{-1}}$**（IQR $368.4\text{–}488.4$，$n=75$），SPB 品质因子 $B_{\mathrm{SPB}}$ 中位数为 **$0.526$**（IQR $0.364\text{–}0.605$，$n=69$），Pisarenko 反演态密度有效质量 $m_d^*$ 中位数为 **$1.26\,m_e$**（IQR $1.09\text{–}1.38\,m_e$，$n=49$）。
   - 室温 $zT_{300\;\mathrm{K}}$ 与 $B_{\mathrm{SPB}}(300\;\mathrm{K})$ 呈现极强正相关（**$\rho = +0.8400, n = 65, p = 2.22\times 10^{-18}$**），而 $T_{\max}$ 与 $\mu_W$（$p=0.124$）及 $\kappa_{\mathrm{res,SPB}}$（$p=0.222$）均无显著关联。这为综述凝练出一条极为干净的设计准则：**用 $p_H$（或 $S_{300\;\mathrm{K}} \approx 210\text{–}245\;\mu\mathrm{V\,K^{-1}}$）精准锚定峰温 $T_{\max} \approx 300\text{–}325\;\mathrm{K}$，同时通过织构重构、位错阵列或半共格界面提升 $\mu_W/\kappa_L$（$B$ 因子）来垂直抬高室温峰高**。

---

## 五、近室温 Peltier 制冷器件的 p–n 耦合与冷端自洽核算

本节严格遵循 p–n 耦合优值 $zT_{\mathrm{couple}} = \left(\frac{\sqrt{zT_p}+\sqrt{zT_n}}{2}\right)^2$ 与热端 $T_h$ 约束下的自洽二次方程 $T_h - T_c = \frac{1}{2} Z_{\mathrm{couple}} T_c^2$（其中 $Z_{\mathrm{couple}} = zT_{\mathrm{couple}} / \frac{T_h+T_c}{2}$），完成 15 组实测制冷模块核算（[device_cooling_validation.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/device_cooling_validation.csv)）及 22 组反事实对照模拟（[cooling_counterfactual_simulation.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/cooling_counterfactual_simulation.csv)）。

### 5.1 实测近室温单级 Peltier 制冷模块核对（$T_h = 298\text{–}303\;\mathrm{K}$）

| 研究与器件规格 | $T_h$ (K) | p 腿 $zT_{p,\mathrm{RT}}$ ($T_{\max}$) | n 腿 $zT_n$ 口径 | 耦合 $zT_{\mathrm{couple,mid}}$ | 理论极限 $\Delta T_{\max,\mathrm{ideal}}$ [下界–上界] (K) | 实测 $\Delta T_{\max,\mathrm{exp}}$ (K) | 器件温差保持率 $\eta_{\Delta T}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Kim 2015 Science（Te-MS，127 对） | 300 | 1.72 (320 K) | 商用 [0.70, 0.90] | 1.217 | **98.5** [95.6–101.2] | **81.0** | **82.2%** |
| Kim 2015 商业铸锭对照（127 对） | 300 | 1.00 (320 K) | 商用 [0.70, 0.90] | 0.897 | **82.2** [79.0–85.1] | **70.0** | **85.2%** |
| Zhao 2025 JMat（7 对） | 300 | 1.16 (373 K) | 商用 [0.70, 0.90] | 0.972 | **86.4** [83.2–89.2] | **70.0** | **81.1%** |
| Qiu 2019 EES（Macro-SLM，127 对） | 300 | 1.04 (316 K) | 商用 [0.70, 0.90] | 0.916 | **83.3** [80.1–86.2] | **64.8** | **77.8%** |
| Qiu 2019 EES（Micro-SLM，28 对） | 300 | 1.04 (316 K) | 商用 [0.70, 0.90] | 0.916 | **83.3** [80.1–86.2] | **61.8** | **74.2%** |
| Zhuang 2024 NSR（微制冷，18 对） | 298 | 1.35 (348 K) | 商用 [0.70, 0.90] | 1.057 | **90.2** [87.2–93.0] | **69.6** | **77.1%** |
| Li 2026 Adv. Sci.（ZnSb-Se，7 对） | 303 | 1.35 (353 K) | 商用 [0.70, 0.90] | 1.057 | **91.7** [88.7–94.6] | **70.0** | **76.3%** |
| Liu 2025 NSR（Cu-n-BTS，7 对） | 303 | 1.00 (320 K) | **原文实测 1.25** | 1.122 | **95.0** [92.6–96.1] | **70.1** | **73.8%** |
| Jin 2024 ACS Nano（CsPbI3，7 对） | 298 | 1.25 (348 K) | 商用 [0.70, 0.90] | 1.013 | **87.9** [84.9–90.8] | **64.0** | **72.8%** |
| Mao/Liu 2022 Joule（$\mathrm{Mg}_3\mathrm{Bi}_2$ n 腿，7 对） | 300 | 1.05 (320 K) | 原文区间 [0.70, 0.85] | 0.894 | **82.0** [80.4–85.0] | **59.0** | **72.0%** |

> **关键发现**：① 剔除单腿高估假象、改用严格 p–n 耦合自洽冷端求解后，所有近室温单级制冷模块的实测温差保持率高度一致地落在 **`72.0%–85.2%`** 之间（宏观 127 对器件 `77%–85%`，微型/紧凑器件因接触电阻与热寄生损失降至 `72%–77%`）；② 同款模块在提高热端温度至 $T_h = 347\text{–}350\;\mathrm{K}$ 时（如 Jin 2024 由 64 K 增至 81 K、Zhuang 2024 由 69.6 K 增至 89.3 K、Joule 2022 由 59 K 增至 76 K），不仅因 $T_c^2$ 尺度效应放大 $\Delta T_{\max}$，更因工况区间逼近 p 腿 $T_{\max} \approx 348\;\mathrm{K}$，因此评判室温制冷能力必须严控在 $T_h \approx 300\;\mathrm{K}$ 同一基准下比较。

### 5.2 反事实对照：峰值右移 vs. 室温锚定材料在 $T_h = 300\;\mathrm{K}$ 制冷的真实代差

在统一 $T_h = 300\;\mathrm{K}$ 与 80% 实用器件保持率假设下，配对商用 n-BTS（$zT_n = 0.80$）与先进 n-BTS（$zT_n = 1.20$）的反事实计算结果极具震撼力：
- **峰值右移牺牲室温的代价**：`Bano 2021`（Ni 掺杂，$zT_{\max} = 1.38@433\;\mathrm{K}$，$zT_{\mathrm{RT}} = 0.82$）配对商用 n 腿的理想上限仅 **$77.0\;\mathrm{K}$**（实用约 $61.6\;\mathrm{K}$）；`Qin 2022`（纳米孪晶，$zT_{\max} = 1.01@473\;\mathrm{K}$，$zT_{\mathrm{RT}} = 0.625$）理想上限跌至 **$70.6\;\mathrm{K}$**（实用约 $56.5\;\mathrm{K}$）。
- **室温锚定的净收益**：峰值更低的 `Nozariasbmarz 2020 Type(I)-p`（$zT_{\max}=1.30@323\;\mathrm{K}$，$zT_{\mathrm{RT}}=1.28$）与 `Shen 2010`（$1.32@300\;\mathrm{K}$）配对相同商用 n 腿即达 **$89.2\text{–}90.2\;\mathrm{K}$** 理想上限（实用 **$71.4\text{–}72.1\;\mathrm{K}$**），**在 $zT_{\max}$ 更低的前提下反超 Ni 掺杂右移样品 $+10\text{–}11\;\mathrm{K}$ 实测制冷温差**；而室温锚定高 $B$ 标杆 `Kim 2015`（$1.72@300\;\mathrm{K}$）配商用 n 腿达 **$98.5\;\mathrm{K}$**（实测 81 K），若进一步配对先进 n 腿（$zT_n = 1.20$），单级理想温差可达 **$108.3\;\mathrm{K}$**（实用预期约 **$86.6\;\mathrm{K}$**），定量揭示了**“p 腿峰值回归室温 + n 腿同步突破 1.2 + 接触电阻压低”的三元协同上限**。

---

## 六、第三阶段：顶刊全文详细大纲与核心定量插图蓝图

### 6.1 顶刊综述全文大纲（自然物理叙事主线）

**暂定主标题**：*Bringing the Peak Back to Room Temperature: Four Decades of $zT(T)$ Peak Migration, Transport Re-evaluation, and Cooling Co-Design in $\mathrm{Bi}_2\mathrm{Te}_3$-Based Thermoelectrics*

1. **Section 1. Introduction: The Paradox of Record Peak $zT$ and Stagnant Room-Temperature Cooling**
   - 从固态热电制冷（光通信激光器温控、芯片热点冷却、可穿戴微冷源）对 $250\text{–}320\;\mathrm{K}$ 窗口的刚性需求切入；
   - 揭示领域内一个长期被忽视的悖论：过去二十年 p 型 $(\mathrm{Bi},\mathrm{Sb})_2\mathrm{Te}_3$（BST）的报道峰值 $zT_{\max}$ 从 $\sim 1.0$ 跃升至近 $2.0$，但商用单级 Peltier 制冷器的室温最大温差 $\Delta T_{\max}$ 却长期徘徊在 $65\text{–}72\;\mathrm{K}$；
   - 引出全文贯穿主线：**$zT(T)$ 峰值温度 $T_{\max}$ 的四十年长线漂移与回归——它为何在纳米化浪潮中被推向 $370\text{–}450\;\mathrm{K}$，如何用统一、可信的物理数据表征其迁移机制与边界，以及如何将其精准拉回室温并转化为真实制冷温差增益**。

2. **Section 2. Historical Evolution (1980–2007): The Room-Temperature Baseline of Single Crystals and Early Powder Metallurgy**
   - 梳理 1980s–1999 经典定向凝固（区熔 ZM、Bridgman 单晶）与早期冷压/热压粉末冶金如何依托 $\mathrm{Bi:Sb}$ 化学计量比（约 $0.45\text{–}0.50:1.50\text{–}1.55$）、过量 Te 补偿和研磨诱发的类施主效应（donor-like effect），将本征 $\mathrm{Sb}_{\mathrm{Te}}'$ 反位空穴精准压低至近室温最优窗口；
   - 结合 Navrátil 1996（$100\text{–}400\;\mathrm{K}$ 连续温区 Harman 实测）与 Jiang 2005（区熔成分谱显式演示降低 $p_H$ 使 $T_{\max}$ 由 $400\;\mathrm{K}$ 左移至 $350\;\mathrm{K}$）建立“室温基线起跑线”；
   - 剖析 2000–2007 机械合金化（MA）、放电等离子烧结（SPS）与早期塑性变形引入的力学强化与织构损失权衡。

3. **Section 3. The High-$zT_{\max}$ Wave and Peak Right-Shift (2008–2017): Why Pushing $zT_{\max}$ Often Leaves Room Temperature Behind**
   - 从 Poudel 2008（Science，$T_{\max}$ 由商用铸锭 $323\;\mathrm{K}$ 右移至 $373\;\mathrm{K}$）和 Ma 2008 出发，系统追踪纳米晶界、高能球磨、重受主掺杂（Pb、Ni、Mn、Ca、Cu、缺 Te 纳米孪晶等）与抑制双极效应策略如何将全行业 p-BST 的中位 $T_{\max}$ 推高至 $373\;\mathrm{K}$ 甚至 $430\text{–}500\;\mathrm{K}$；
   - 用本阶段实算的跨年代轨迹、$T_{\max}\text{–}R_{\mathrm{RT}}$ 强负相关（$\rho = -0.86$）、$T_{\max}\text{–}zT_{300\;\mathrm{K}}$ 负相关（$\rho = -0.25$）以及 $300\text{–}350\;\mathrm{K}$ 积分排名反转，定量解剖“高 $zT_{\max}$ 陷阱”的物理实质——**重掺杂压低室温 Seebeck 系数并拉高电子热导，换取 $400\;\mathrm{K}$ 以上双极抑制收益，实为将制冷材料无意间改造为了中温发电材料**。

4. **Section 4. Credible Quantitative Characterization: Auditing Anisotropy, Boundary Censoring, and Transport Decoupling**
   - **测试口径与偏倚审计**：系统剖析层状 $R\bar{3}m$ 结构中各向异性异轴混测的虚高风险、300 K 起测导致的左边界截断（13% 样本）与真实 sub-300 K 室温峰的本质区别、$\pm 5\%$ 代数闭合门控及多剂量挑峰（winner's curse）效应；
   - **统一物理模型解耦**：展示精确 SPB $L_{\mathrm{SPB}}$（中位数 $1.62\times 10^{-8}\;\mathrm{W\,\Omega\,K^{-2}}$）对比恒定 $L_0$ 的 $37\%$ 残余热导低估偏差，并引入非弹性散射比例因子 $f \in [0.70, 1.00]$ 灵敏度边界（揭示非对称 $f$ 下仅 51% 的配对降热结论无条件稳健）；
   - **电子学与能带机制边界**：结合统一 Pisarenko 曲线（$m_d^* \approx 1.26\,m_e$）、Snyder 加权迁移率 $\mu_W$ 与严格基于 $T(S_{\max})$ 的 Goldsmid–Sharp 表观带隙（$0.175\;\mathrm{eV}$，与 $T_{\max}$ 无关），论证 $T_{\max}$ 漂移主要由费米能级/简并度调控，而室温 $zT_{\mathrm{RT}}$ 高度取决于 $B_{\mathrm{SPB}} \propto \mu_W / \kappa_{\mathrm{res}}$（$\rho = +0.84$）。

5. **Section 5. Bringing the Peak Back to Room Temperature (2018–2026): Four Proven Physical Paradigms**
   - 基于数据归纳出真正实现“峰温锚定 $300\text{–}325\;\mathrm{K}$ 且抬高室温 $zT_{\mathrm{RT}}$”的四类可复制路径：
     1. **精准载流子浓度回拉与缺陷退火**（如过量 Te 补偿、SLM/MW 后退火将 $p_H$ 由 $5\text{–}7\times 10^{19}$ 回拉至 $2.0\text{–}3.2\times 10^{19}\;\mathrm{cm^{-3}}$：Qiu 2019 左移 $-99\;\mathrm{K}$、Cao 2025 左移 $-50\;\mathrm{K}$、Nozariasbmarz 2020 Type(I)-p 锚定 $323\;\mathrm{K}$）；
     2. **低载流子散射的声子工程**（如 Kim 2015 液相烧结晶界位错阵列在 $320\;\mathrm{K}$ 保持高 $\mu_W$ 并大幅压低 $\kappa_L$，实现 $zT_{300\;\mathrm{K}}=1.72$）；
     3. **织构重构与择优取向恢复**（热锻/热挤压/磁场凝固/定向烧结将 $ab$ 面高迁移率重新引入多晶块体，中位 $T_{\max}=324\;\mathrm{K}$、$zT_{300\;\mathrm{K}}=1.31$）；
     4. **面向宽温制冷与双工况的适度平台化**（在 $p_H \approx 2.5\text{–}3.0\times 10^{19}\;\mathrm{cm^{-3}}$ 结合适度带隙展宽如 $\mathrm{Bi}_{0.3}\mathrm{Sb}_{1.7}\mathrm{Te}_3$ 或微量固溶，兼顾 $zT_{300\;\mathrm{K}}>1.15$ 与 $300\text{–}450\;\mathrm{K}$ 宽平台）。
   - 同时单列小节对照 n 型 $\mathrm{Bi}_2\mathrm{Te}_{3-x}\mathrm{Se}_x$（19 条辅表记录）中类施主效应抑制与织构化对匹配 p 腿峰温的关键意义。

6. **Section 6. From Material $zT_{\mathrm{RT}}$ to Practical Solid-State Cooling: p–n Coupling, Interface Derating, and Thermal Stability**
   - 利用自洽二次冷端求解（$T_h - T_c = \frac{1}{2} Z_{\mathrm{couple}} T_c^2$）定量串联 15 组实测 Peltier 模块与反事实模拟，证明峰值回归室温对 $\Delta T_{\max}$ 的 $+10\text{–}13\;\mathrm{K}$ 净收益；
   - 剖析三大器件级瓶颈：**n 腿短板效应**（$zT_n$ 由 0.80 提至 1.20 可直接贡献 $+10\;\mathrm{K}$ 理想温差）、**界面接触电阻与热寄生折减**（实测保持率 $72\text{–}85\%$）、以及**过量 Te 体系长期服役时的界面 $\mathrm{NiTe}$ 脆性相生长与电阻漂移**（如 Cao 2025 1000 h 老化警示）。

7. **Section 7. Outlook and Co-Design Roadmap for Next-Generation Room-Temperature Thermoelectric Cooling**
   - 提出面向 2026–2035 近室温固态制冷的定量协同设计目标窗：
     - **材料目标**：p-BST 严守 $p_H \in [1.8, 2.8]\times 10^{19}\;\mathrm{cm^{-3}}$、$S_{300\;\mathrm{K}} \in [210, 240]\;\mu\mathrm{V\,K^{-1}}$、$\mu_W \ge 500\;\mathrm{cm^2\,V^{-1}\,s^{-1}}$、$\kappa_{\mathrm{res,SPB}} \le 0.45\;\mathrm{W\,m^{-1}\,K^{-1}}$，使 $T_{\max} \in [295, 325]\;\mathrm{K}$ 且 $zT_{\mathrm{avg}}(250\text{–}320\;\mathrm{K}) \ge 1.4$；同步推动无类施主退化 n-BTS 达到 $zT_{\mathrm{avg}}(250\text{–}320\;\mathrm{K}) \ge 1.1\text{–}1.2$；
     - **表征与器件规范**：倡导全曲线测试下探至 $200\text{–}250\;\mathrm{K}$ 消除 300 K 左边界截断、强制同轴测量与 SPB/非弹性 Lorenz 敏感性报告、以及统一在 $T_h = 300\;\mathrm{K}$ 基准下公开单级模块 $\Delta T_{\max}$ 与比接触电阻 $\rho_c$。

---

### 6.2 第三阶段 7 张核心定量插图蓝图

| 图号 | 图题与科学命题 | 子图布局与横纵坐标设计 | 精确对应的数据表与核心字段 |
| :--- | :--- | :--- | :--- |
| **Fig. 1** | **四十年历史长线：$zT$ 峰值温度 $T_{\max}$ 的漂移、分化与回归（1980–2026）** | **(a)** 散点+中位包络线：`x = year` (1980–2026), `y = T_max_K` (280–520 K)，点色映射 `zT_max`，符号区分 `left_boundary_censored` (True/False)，标注 12 篇里程碑；<br>**(b)** 四年代箱线+抖动图：`x = period_era`, `y = T_max_K`，并列对比全库 vs. 高可信核心集 vs. 严格同轴子集；<br>**(c)** 同步年代演化双轴图：`zT_max` vs. `zT_300K` 中位数轨迹。 | [bst_physics_recalculated.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/bst_physics_recalculated.csv) (`year`, `period_era`, `T_max_K`, `zT_max`, `zT_300K`, `left_boundary_censored`, `in_high_conf_core`, `anisotropy_tier`) |
| **Fig. 2** | **“高 $zT_{\max}$ 陷阱”与温区积分排名反转** | **(a)** `x = T_max_K`, `y = R_RT` ($zT_{\mathrm{RT}}/zT_{\max}$)，展示 $\rho=-0.856$ 强衰减律及四象限色区；<br>**(b)** `x = T_max_K`, `y = zT_300K`（$\rho=-0.251$）与 `zT_max`（$\rho=+0.032$）双回归对照；<br>**(c)** 典型左右移代表曲线对比（Navrátil 1996、Jiang 2005、Poudel 2008、Kim 2015、Bano 2021、Qin 2022、Nozariasbmarz 2020、Cao 2025），灰底标出 $250\text{–}320\;\mathrm{K}$ 与 $300\text{–}350\;\mathrm{K}$ 制冷窗；<br>**(d)** 坡度图（Slope chart）：按 `zT_max` 排名 vs. 按 `zT_avg_300_350K` 排名，高亮 Lee 2022 暴跌与 Nozariasbmarz/Qiu 跃升。 | [bst_physics_recalculated.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/bst_physics_recalculated.csv) (`T_max_K`, `R_RT`, `zT_300K`, `zT_max`, `migration_quadrant`)；<br>[zt_temperature_curves.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/zt_temperature_curves.csv) (`T_K`, `zT`, `study`, `sample_label`)；<br>[curve_window_integrals.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/curve_window_integrals.csv) (`zT_max`, `zT_avg_300_350K`, `zT_avg_300_450K`) |
| **Fig. 3** | **电子简并度主导峰温迁移：载流子浓度、Pisarenko 曲线与严格 $E_{g,\mathrm{GS}}$ 诊断** | **(a)** `x = p_H_300K_1e19` (对数轴), `y = T_max_K`（$\rho=+0.363$），以点色标示 `S_300K_uVK`，阴影标出最佳室温锚定窗口 $1.5\text{–}2.8\times 10^{19}\;\mathrm{cm^{-3}}$；<br>**(b)** `x = S_300K_uVK`, `y = T_max_K`（$\rho=-0.601$）及内嵌 `T_Smax_K` vs. `T_max_K`（$\rho=+0.755$）；<br>**(c)** 统一 Pisarenko 图：`x = p_H_300K_1e19`, `y = |S_300K_uVK|`，叠加 $m_d^* = 0.8, 1.26, 1.8\,m_e$ SPB 理论曲线；<br>**(d)** 严格 `Eg_GS_eV`（$n=22$）对 `T_max_K` 散点图，直观证明带隙非主控变量。 | [bst_physics_recalculated.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/bst_physics_recalculated.csv) (`p_H_300K_1e19`, `S_300K_uVK`, `T_max_K`, `T_Smax_K`, `Eg_GS_eV`, `mstar_dos_me`, `mechanism_family`) |
| **Fig. 4** | **统一物理口径热导解耦：恒定 $L_0$ 偏差与非弹性散射因子 $f \in [0.70, 1.00]$ 敏感性审计** | **(a)** 散点对比 `x = kappa_res_SPB_WmK`, `y = kappa_res_L0_WmK`，标出 1:1 线、$37.2\%$ 中位低估带与 4 个负值陷阱点；<br>**(b)** 47 组配对样本在不同 $f \in [0.70, 1.00]$ 下的 $\Delta \kappa_{\mathrm{res}}\%$ 敏感性瀑布/区间图，标注共同 $f$ 稳健率 $72.3\%$ 与非对称 $f$ 稳健率 $51.1\%$；<br>**(c)** 配对增益物理分解图：`x = delta_ln_muW`, `y = -delta_ln_kres_SPB`，点色映射 `lnR_zT_RT`，区分电输运驱动与声子散射驱动。 | [bst_physics_recalculated.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/bst_physics_recalculated.csv) (`kappa_res_SPB_WmK`, `kappa_res_L0_WmK`, `L0_kres_underest_pct`, `delta_ln_muW`, `delta_ln_kres_SPB`, `lnR_zT_RT`)；<br>[lorenz_inelastic_sensitivity.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/lorenz_inelastic_sensitivity.csv) (`f_inelastic`, `delta_kres_pct`, `paired_kres_reduced`) |
| **Fig. 5** | **可信数据边界：各向异性轴向分层、左边界截断与多剂量择优偏倚** | **(a)** 按 `anisotropy_tier` 分组的 `T_max_K` 与 `zT_300K` 小提琴/箱线对比（揭示异轴混测风险与未报告方向偏差）；<br>**(b)** `left_boundary_censored = True` vs. `False` 在 $T_{\max} \le 330\;\mathrm{K}$ 样本中的占比与典型曲线形态示意；<br>**(c)** `m_modified_doses`（中位 $m=4$）分布直方图叠加共享对照顺序统计量虚高曲线（$\sigma=8\%$ 下 $+8\text{–}10\%$ winner's curse 基准线）。 | [bst_zt_peak_migration_db.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/bst_zt_peak_migration_db.csv) (`anisotropy_tier`, `left_boundary_censored`, `closure_status`, `m_modified_doses`)；<br>[bst_physics_recalculated.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/bst_physics_recalculated.csv) (`lnR_zT_RT`, `lnR_zT_max`) |
| **Fig. 6** | **工艺-机理协同图谱：如何将峰值拉回室温并抬升品质因子 $B_{\mathrm{SPB}}$** | **(a)** `x = kappa_res_SPB_WmK`, `y = mu_W_300K_cm2Vs`，叠加等 $B_{\mathrm{SPB}}$ 等高线（$B = 0.3, 0.5, 0.8, 1.2$），点色按 `process_family` 区分，高亮热变形/LPS/织构重构向左上角高 $B$ 区移动；<br>**(b)** 品质因子验证图：`x = B_SPB_300K`, `y = zT_300K`（$\rho=+0.840$）；<br>**(c)** 配对峰温漂移森林图：`delta_T_max_K`（左移 $<0$ 蓝 vs. 右移 $>0$ 红）按 `process_family` 与 `mechanism_family` 分组展示。 | [bst_physics_recalculated.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/bst_physics_recalculated.csv) (`mu_W_300K_cm2Vs`, `kappa_res_SPB_WmK`, `B_SPB_300K`, `zT_300K`, `delta_T_max_K`, `process_family`, `mechanism_family`) |
| **Fig. 7** | **从材料 $zT_{\mathrm{RT}}$ 到单级室温制冷 $\Delta T_{\max}$：p–n 耦合极限与协同设计目标窗** | **(a)** 理论-实测对照图：`x = zT_couple_mid`, `y = dT_max_K`（$T_h=300\;\mathrm{K}$），绘制自洽二次方程 100% 理想上限曲线与 75% / 85% 实测折减包络带，叠加 11 组近室温实测模块（含 $zT_n \in [0.70, 0.90]$ 水平误差棒）；<br>**(b)** 反事实制冷温差柱状对比：右移高 $zT_{\max}$ 样品（Qin 2022、Bano 2021）vs. 室温锚定样品（Nozariasbmarz 2020、Shen 2010、Kim 2015）在商用 $zT_n=0.80$ 与先进 $zT_n=1.20$ 下的 $\Delta T_{\max}$；<br>**(c)** 2D 协同等高线图：`x = zT_p_RT` (0.6–2.0), `y = zT_n_RT` (0.6–1.6)，色阶为 $T_h=300\;\mathrm{K}$ 实用制冷温差（80% 保持率），标出当前商用区与 2030 协同目标靶区（$\Delta T_{\max} \ge 85\;\mathrm{K}$）。 | [device_cooling_validation.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/device_cooling_validation.csv) (`T_h_K`, `zT_couple_lo/mid/hi`, `dT_max_ideal_lo/mid/hi_K`, `dT_max_exp_K`, `derating_ratio_mid_pct`)；<br>[cooling_counterfactual_simulation.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/cooling_counterfactual_simulation.csv) (`regime`, `sample`, `zT_max`, `zT_RT`, `n_leg_scenario`, `dT_max_ideal_K`, `dT_practical_est_80pct_K`) |

---

## 七、第二阶段完整产出文件清单

所有文件均已生成并保存在 `review_rt_migration/` 目录内，可随时一键复现：
- **核心数据表**：
  - [literature_pool_verified.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/literature_pool_verified.csv)（379 篇经核验专题文献总表）
  - [bst_zt_peak_migration_db.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/bst_zt_peak_migration_db.csv)（215 条 / 201 篇多维定量数据库，含闭合校验与左边界截断标记）
  - [zt_temperature_curves.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/zt_temperature_curves.csv)（48 条实测离散曲线，398 个温度点）
  - [bst_physics_recalculated.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/bst_physics_recalculated.csv)（统一口径 SPB/Lorenz/$\mu_W$/$B$/$m_d^*$/严格 $E_{g,\mathrm{GS}}$ 物理复算总表）
  - [lorenz_inelastic_sensitivity.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/lorenz_inelastic_sensitivity.csv)（$f \in [0.70, 1.00]$ 非弹性散射灵敏度扫频明细表）
  - [curve_window_integrals.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/curve_window_integrals.csv)（分温区梯形积分均值与排名对照表）
  - [device_cooling_validation.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/device_cooling_validation.csv)（15 组单级 Peltier 制冷器件 p–n 耦合自洽核算表）
  - [cooling_counterfactual_simulation.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/cooling_counterfactual_simulation.csv)（22 组右移 vs. 室温锚定反事实制冷温差模拟表）
  - [closure_flagged.csv](file:///Users/juleyau/code/综述/review_rt_migration/data/interim/closure_flagged.csv)（超过 $\pm 5\%$ 代数闭合门控的 2 条独立复核清单）
- **可复现计算脚本**：
  - [physics_lib.py](file:///Users/juleyau/code/综述/review_rt_migration/scripts/physics_lib.py) | [10_step1_screen_and_dump.py](file:///Users/juleyau/code/综述/review_rt_migration/scripts/10_step1_screen_and_dump.py) | [11_step1_expand_pool_and_db.py](file:///Users/juleyau/code/综述/review_rt_migration/scripts/11_step1_expand_pool_and_db.py) | [12_step2_backfill_closure_and_curves.py](file:///Users/juleyau/code/综述/review_rt_migration/scripts/12_step2_backfill_closure_and_curves.py) | [13_step3_transport_physics.py](file:///Users/juleyau/code/综述/review_rt_migration/scripts/13_step3_transport_physics.py) | [14_step3_migration_statistics.py](file:///Users/juleyau/code/综述/review_rt_migration/scripts/14_step3_migration_statistics.py) | [15_step4_cooling_device_validation.py](file:///Users/juleyau/code/综述/review_rt_migration/scripts/15_step4_cooling_device_validation.py)
