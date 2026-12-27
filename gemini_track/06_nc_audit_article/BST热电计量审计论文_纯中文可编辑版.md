# 严格同文同向配对审计定量揭示 p 型碲化铋锑热电性能增益的真实存活边界

## 摘要

改性 p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$（BST）的实验室峰值热电优值（$zT_{\max}$）报道屡破 1.5–2.2，但商用帕尔帖制冷合金长期徘徊在 1.0–1.2。本文对 124 篇本地核验全文中筛选出的 57 篇块体/复合 BST 研究（2008–2026 年，含 53 篇具同文对照研究、68 组配对、124 个去重唯一核验样品）实施同文、同温、同向配对审计、正交四维物理校验及简并度感知洛伦兹重标定。结果显示：在严格同向单因素配对（一级严谨度 Tier 1，$n = 22$）下，峰值 $zT$ 仍具真实统计增益（+28.2%，BCa 95% CI [+17.3%, +52.5%]），但仅有 9/57 篇（15.8%）在竞争力对照（$zT_{\mathrm{ctrl}} \ge 1.00$）基础上突破 20% 测量噪声下限；在同时报告三项指标的匹配一级配对子集（$n = 11$）中，室温 $zT_{\mathrm{RT}}$ 仅提升 +3.6%，显著滞后于峰值 $zT_{\max}$（+22.4%，$P = 0.0068$）与宽温平均 $zT_{\mathrm{avg}}$（+36.1%，$P = 0.032$）。按 14 T 强磁场非弹性锚点（$f = 0.742$）缩放样品特异性 $L_{\mathrm{SPB}}(\eta_i)$ 后，30 项实质性（$\ge 15\%$）晶格热导率 $\kappa_L$ 降幅宣称中有 22 项（73.3%）稳健保留，8 项（26.7%）衰减至 15% 下限以内。极端弱基线尾端与多剂量择优统计共同塑造了表观增幅与零点断崖，据此本文提出可执行的两级最低报告规范（MRC-BST v2.0）。

## 1. 引言

近室温（300–500 K）固态帕尔帖制冷与低品位余热发电高度依赖 p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$（BST）合金。该体系呈层状菱方 $R\bar{3}m$ 结构，面内（垂直压制方向 $\perp$ / 平行 $ab$ 面）与面外（平行压制方向 $\parallel$ / 平行 $c$ 轴）输运存在显著各向异性 [3, 57]。近二十年来，液相烧结、致密位错阵列、纳米复合界面、纳米孪晶与能带工程等策略推动实验室峰值热电优值（$zT_{\max}$）报道不断攀升至 1.4–2.2 [20, 24, 31, 52, 59, 61]，但商用 BST 模块材料仍稳定在 $zT \approx 1.0\text{–}1.2$ [3, 23]。这一落差引出一个核心计量学问题：在经过严格的物理、方向与统计审计后，实验室报道的性能改进究竟有多少能够真实保留？

既往方法学标志性工作分别剖析了单一误差渠道。Borup 等 [1] 与 Alleno 等 [2] 的国际循环比对确立了实验室间 $zT$ 综合测量不确定度为 15%–20%（单实验室重复性约为 8%–11%，取决于样品几何尺寸与比热容标定）；Deng 等 [57] 通过实验证实，将织构 BST 的面内电输运与面外热导率跨向混算，可将真实同向 $zT$ 从 1.24 虚增至 1.70（+37.1%）；Candolfi 等 [22] 借助 14 T 强磁场直接分离电子热导（$\kappa_e$）与晶格热导（$\kappa_L$），得到 300 K 非弹性洛伦兹数 $L \approx 1.25 \times 10^{-8}\ \mathrm{W\cdot\Omega\cdot K^{-2}}$（较弹性单抛物线带 SPB 值低约 26%）；Kumari 等 [3] 利用 Starrydata2 建立了沿 A 轴与 C 轴的参考 BST 基准。然而，学界尚缺乏将同文同向配对、样品级代数复算校验、简并度感知洛伦兹重标定、弱基线压缩诊断与多剂量择优模拟整合于一体的系统审计。

本文围绕一个可证伪的核心问题展开：在严格同文、同形态、同温且电热显式同向配对条件下，2008–2026 年块体/复合 p 型 BST 报道的 $zT$ 与 $\kappa_L$ 改进究竟有多少真实保留，又有哪些方法学假象导致了表观增益的衰减？基于从 300 条题录与 124 篇核验全文 PDF 中审计得到的 57 篇目标研究（53 篇配对、68 组对照—改性配对、124 个去重唯一核验样品），本文表明严格对照下真实改进确实存在，但峰值报道与室温性能的分化、非弹性洛伦兹敏感性、极端弱对照基线以及多剂量择优报道系统性地放大了表观进展。

## 2. 结果

### 2.1 PRISMA 语料溯源、出版商可达性偏斜与十一级严谨度瀑布

从 Crossref 与 OpenAlex 检索的 300 条去重题录（2008–2026 年）出发，经机构订阅与开放获取途径获得 124 篇本地核验全文 PDF（176 篇因付费墙未获取；图 1a 及附表 S7）。预筛排除 53 篇非目标文件：31 篇薄膜或柔性涂层、6 篇器件建模或扩散阻挡层研究、5 篇综述、2 篇纯密度泛函理论（DFT）计算研究、1 篇仅作为外部物理基准保留的参考研究（Kumari 等 [3]），以及 8 篇非 BST 基体、前驱体条带、会议论文、非英文或低元数据文件。对其余 71 篇块体/复合候选全文逐篇审查后，排除 14 篇不合边界文献（附表 S1），锁定 57 篇目标块体/复合 BST 研究 [10]。其中 4 篇缺乏同文未改性对照 [12–15]，最终形成 **53 篇配对主研究（可配对率 93.0%）**，涵盖 68 组对照—改性配对与 136 条端点记录（合并共享对照后为 **124 个去重唯一核验样品**；附表 S2）。需透明披露：本地归档中有 3 篇为 arXiv 预印本或作者手稿版本（Fortulan 等 [37]、Song 等 [13]、Deng 等 [57]），下文均予明确标注。

出版商全文获取率呈现高度不对称（图 1a）：ACS 达 100%（31/31，目标 16/57 占 28.1%）、RSC 为 41.9%（13/31，目标 10/57 占 17.5%）、Springer 为 71.4%（15/21，目标 9/57 占 15.8%），而 Elsevier 仅为 7.5%（6/80，目标 1/57 占 1.8%）、Wiley 仅为 15.9%（7/44，目标 3/57 占 5.3%）。因此，下文所有流行率统计均严格界定为“可获取语料的审计下界”，而非对付费墙 Elsevier/Wiley 文献的无偏普查。

![图 1：PRISMA 语料溯源、出版商可达性偏斜与累计严谨度存活瀑布](figures_v2_print/Fig1_PRISMA_Waterfall_v2.png)

> **图 1｜PRISMA 语料溯源、出版商可达性偏斜与累计严谨度存活瀑布。** **a**，300 条题录、124 篇本地 PDF 与 57 篇目标块体 BST 研究按出版商前缀分布，标注“目标/题录”比例，直观揭示 Elsevier 付费墙衰减（1/80）与 ACS（16/31）、RSC（10/31）的显著不对称。**b**，57 篇目标研究经 11 级序贯严谨度闸门的累计存活，显式拆分步骤 4a（无代数或跨向失败，47/57）与步骤 4b（显式通过代数复算校验，45/57），直至竞争力对照一级配对幸存者（9/57，15.8%）及兼报热稳定性或批次重复性者（8/57，14.0%）。

对全部 124 个去重唯一样品执行正交四维校验（共享对照状态矛盾数为 **0**），将代数自洽性、方向披露与物理合理性彼此解耦（附表 S2）：

- **代数复算维度**：112/124 个样品（90.3%）通过可计算交叉核验（$PF = S^2\sigma$、$zT = PF \cdot T / \kappa_{\mathrm{tot}}$、$\kappa_e + \kappa_L = \kappa_{\mathrm{tot}}$）；2/124 呈 8%–10% 图间微差（包括 Jin 等 [31] 原始 BST 在图 4f、5a 与 7d 间经原文核实的 9.0% 图间偏差）；7/124 因缺失室温 $S$ 或 $\sigma$ 归为无法复算（`not_checkable`）[23, 53, 55, 64]；3/124 触发真实代数失败——即 Bhatt 等 [24] 将其表 1 自报的样品特异性 SPB 洛伦兹数（熔体生长 BST-MG 为 $1.723 \times 10^{-8}$，BST-MG-5Te 为 $1.634 \times 10^{-8}\ \mathrm{W\cdot\Omega\cdot K^{-2}}$）代入 $\sigma = 1667\ \mathrm{S\ cm^{-1}}$ 与 $\kappa_{\mathrm{tot}} = 0.80\ \mathrm{W\ m^{-1}\ K^{-1}}$ 后，得出 $\kappa_e = 0.870$ 与 $0.825\ \mathrm{W\ m^{-1}\ K^{-1}}$，超过总热导（隐含负值 $\kappa_L$）。
- **方向披露维度**：38/124 个唯一样品未报告测试方向（57 篇目标文中 19 篇未报告 [33.3%]；53 篇配对文中 17 篇未报告 [32.1%]，含 16 篇三级配对研究及 Bhatt 等 [24]）；2 个改性样品存在显式跨向混算——Deng 等 [57] 的示范样 $F$（将同向 1.24 虚增至 1.70，较同向高 +37.1%、较对照 1.08 高 +57.4%；图 5D 数字化峰值 1.72）以及 Pindel 等 [19] 的激光粉末床熔融 3D 打印样（$zT$ 从 1.10 降至 0.50，-54.5%）。在 Fortulan 等 [37] 的 arXiv 预印本上，视觉核图还检出图 2c 功率因子 $PF$ 纵轴存在 10 倍单位标签笔误（标作 $\mathrm{mW\ m^{-1}\ K^{-2}}$，而刻度 4–16 处实为 $\mu\mathrm{W\ cm^{-1}\ K^{-2}}$，因 $\alpha^2\sigma = 1.53\ \mathrm{mW\ m^{-1}\ K^{-2}}$），该笔误仅针对预印本记录，待核对正式出版版本。
- **比热容测定方法**：57 篇目标文中，DSC 实测 32 篇（56.1%）、Dulong–Petit 近似 11 篇（19.3%）、未交代 12 篇（21.1%）、文献常数 1 篇（1.8%，Cheng 等 [45]）以及直接稳态 PPMS 测量绕开激光闪射与 $C_p$ 换算 1 篇（1.8%，Candolfi 等 [22]）。

经 11 级序贯严谨度闸门筛选后（图 1b），57 篇目标研究逐级缩减为：53 篇配对（93.0%）→ 48 篇宣称峰值 $zT$ 正向提升（84.2%）→ 47 篇无代数或跨向失败（步骤 4a，82.5%）→ 45 篇显式通过代数校验（步骤 4b，78.9%，剔除无法复算的 Wei 等 [53] 与 Qiu 等 [55]）→ 31 篇显式同向正向宣称（54.4%）→ 20 篇严格单因素一级配对正向宣称（35.1%）→ 15 篇突破 +20%（其中 14 篇通过代数校验，24.6%）→ **9 篇同时满足竞争力对照 $zT_{\max,\mathrm{ctrl}} \ge 1.00$（15.8%，9/9 全部通过代数校验）** → 8 篇兼报热循环稳定性或批次重复性（14.0%）。

### 2.2 四级严谨度存活率与匹配一级配对的三指标分化

为评估方法学严谨度提高是否会削弱报道增幅，我们将 53 篇主配对研究划分为四个层级：一级（Tier 1，显式同向且单因素隔离，$n = 22$ [16, 23, 25, 31, 33–35, 37, 40–42, 44, 47, 49, 51–53, 56, 57, 59, 63, 64]）、二级（Tier 2，同向但工艺/载流子多因素共变，$n = 13$ [20, 22, 27, 30, 32, 36, 46, 55, 60, 62, 66–68]）、三级（Tier 3，测试方向未披露，$n = 16$ [17, 18, 21, 26, 28, 29, 38, 39, 43, 45, 48, 50, 54, 58, 61, 65]）与四级（Tier 4，显式跨向混算或代数失败，$n = 2$ [19, 24]）（表 1 与图 2a）。

**表 1｜四级配对严谨度下的峰值 $zT$ 存活统计与不确定度敏感性（$n = 53$ 篇主配对研究）**

| 严谨度层级 | 篇数（正/负） | 论文均值 [BCa 95% CI]$^a$ | 中位数 [IQR] | DL 随机效应 HKSJ 95% CI；$Q$、$I^2$$^b$ | 正向 >+15% / >+20%$^c$ | 双侧 $\|\ln R\| \le \ln 1.20$$^d$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **全部主配对研究** | 53（48/5） | +28.9% [+17.9%, +42.7%] | +25.0% [+13.1%, +44.6%] | [+16.8%, +42.3%]；$Q=548.6$，$I^2=90.5\%$ | 71.7% / 64.2% | 28.3%（15/53） |
| **一级（同向 + 单因素）** | 22（20/2） | +28.2% [+17.3%, +52.5%] | +26.7% [+17.0%, +36.3%] | [+12.3%, +46.2%]；$Q=153.4$，$I^2=86.3\%$ | 77.3% / 68.2% | 22.7%（5/22） |
| **二级（同向 + 多因素共变）** | 13（11/2） | +25.7% [+3.0%, +50.7%] | +24.5% [+7.8%, +46.1%] | [+1.0%, +56.4%]；$Q=129.9$，$I^2=90.8\%$ | 69.2% / 61.5% | 30.8%（4/13） |
| **三级（测试方向未披露）** | 16（16/0） | +40.5% [+24.4%, +83.7%] | +25.1% [+12.8%, +47.2%] | [+15.8%, +70.5%]；$Q=163.6$，$I^2=90.8\%$ | 68.8% / 62.5% | 37.5%（6/16） |
| **四级（跨向混算或失败）** | 2（1/1） | -18.4%（个体：-54.5%、+46.7%） | -18.4% | 样本过小不报（$k = 2$） | 50.0% / 50.0% | 0.0%（0/2） |

> **表注**：$^a$ 论文平均对数响应比 $\ln(zT_{\max,\mathrm{mod}}/zT_{\max,\mathrm{ctrl}})$ 反变换为百分比，配 10,000 次论文簇 BCa 自助法 95% 置信区间（蒙特卡洛标准误 $\le 0.0010$）；$n \le 3$ 时抑制置信区间与 $I^2$，四级直接列示两篇个体值（Pindel 2026 -54.5%，Bhatt 2025 +46.7%）。$^b$ DerSimonian–Laird 随机效应模型 [8] 取单实验室配对方差代理 $\sigma_{\mathrm{single}} = 11\%$、$\rho = 0.5$（$v_i = 0.0121$）并报告 HKSJ $t_{k-1}$ 区间；跨 $(\sigma \in [8\%, 20\%],\ \rho \in [0, 0.8])$ 网格时 HKSJ 区间保持不变，而一级组 $I^2$ 在 9.5%–97.1% 间大幅变动。$^c$ 占全组（含负值）单侧正向突破比例（一级组仅计正向宣称时为 85.0% 与 75.0%）。$^d$ 双侧不可分辨区间对应非对称原始百分比 [-16.7%, +20.0%]，故小幅负值研究如 Candolfi 2025（-14.5%）同时落在该噪声带内。

严格一级配对下，峰值 $zT$ 实质增益真实存活：论文均值 **+28.2%**（BCa 95% CI [+17.3%, +52.5%]；HKSJ 95% CI [+12.3%, +46.2%]；中位数 +26.7%，IQR [+17.0%, +36.3%]），留一法敏感性区间为 [+21.6%, +31.5%]。但与“未披露方向必然普遍虚高”的直觉相反，**一至三级组间差异并不具统计学显著性**（Kruskal–Wallis $H = 0.229$，$\mathrm{df} = 2$，双侧 $P = 0.892$；一级与三级 Mann–Whitney $U = 162.5$，$P = 0.701$）。三级中位数（+25.1%）与一级（+26.7%）几乎一致，其更高均值（+40.5%）主要源自两篇极端弱基线离群值（Femi 等 [48] +329%、对照 0.17；Xie 等 [26] +142%、对照 0.53）以及零篇负结果报道（0/16，对比一至二级 4/35）。将全部 68 组次级配对纳入论文簇平均后，一级均值由 +28.2% 降至 +22.0%（BCa 95% CI [+11.5%, +46.8%]），反映了过掺杂次级组分性能偏低的效应。因 49/53 篇文献缺失重复标准差，我们将 DerSimonian–Laird 异质性映射至 $(\sigma_{\mathrm{single}} \in [8\%, 20\%],\ \rho_{\mathrm{within}} \in [0, 0.8])$ 网格：HKSJ 区间保持严格不变，而一级组 $I^2$ 从 9.5%（跨实验室不相关 $\sigma = 20\%, \rho = 0$）跨越至 97.1%（室内相关 $\sigma = 8\%, \rho = 0.8$），说明未经标定的单一先验 $I^2$ 不能替代经验不确定度边界。参照 20% 循环比对基准 [2]，22.7%（5/22）的一级配对（正向宣称中为 25.0%）与 30.8%（4/13）的二级配对落在双侧不可分辨区间 $|\ln R| \le \ln 1.20$ 内；在更紧的室内配对下限 $\pm 11\%\text{–}15\%$ 下，77.3%–81.8% 的一级配对超出测量噪声。

![图 2：四级配对严谨度分层与严格匹配一级配对的三指标分化](figures_v2_print/Fig2_Tier_Survival_MultiMetric_v2.png)

> **图 2｜四级配对严谨度分层与严格匹配一级配对的三指标分化。** **a**，一至四级（$n = 22, 13, 16, 2$）峰值 $zT$ 对数响应比分布、中位数横线、论文均值与 10,000 次 BCa 95% CI（四级 $n = 2$ 抑制置信区间），叠加 $\pm 15\%$ 室内与 $\pm 20\%$ 循环比对噪声带。**b**，严格一级全组（蓝：$zT_{\mathrm{RT}}$ $n = 20$、$zT_{\max}$ $n = 22$、$zT_{\mathrm{avg}}$ $n = 11$）与同文共享三指标交集（青，$n = 11$）对比，揭示室温制冷增益（+3.6%）显著低于峰值（+22.4%，双侧配对 Wilcoxon $P = 0.0068$）与宽温均值（+36.1%，$P = 0.032$）。

将多指标对比严格限定在一级配对研究内，揭示了仅报峰值所掩盖的关键工程权衡（图 2b）。在报告各指标的全部一级研究中，均值增幅从室温 $zT_{\mathrm{RT}}$（+19.1%，$n = 20$，BCa 95% CI [+3.7%, +41.4%]）依次升至峰值 $zT_{\max}$（+28.2%，$n = 22$）与宽温均值 $zT_{\mathrm{avg}}$（+36.1%，$n = 11$，[+27.2%, +47.5%]）。而在同时报告三项指标的 **11 篇共享一级论文**中，分化尤为显著：300 K 室温 $zT_{\mathrm{RT}}$ 均值仅增 **+3.6%**（BCa 95% CI [-17.4%, +18.1%]），显著低于峰值 $zT_{\max}$（+22.4%，双侧配对 Wilcoxon $P = 0.0068$），而 $zT_{\max}$ 又显著低于宽温平均 $zT_{\mathrm{avg}}$（+36.1%，$P = 0.0322$）。这一物理权衡在 9 篇黄金标准一级幸存者（表 2）中直接体现：尽管全部 9 篇均在 $\ge 1.00$ 对照上实现 >+20% 峰值提升，但 Lee 等 [41]（$1.02 \to 0.94$，-7.8%）与 Tong 等 [42]（$0.99 \to 0.89$，-10.1%）在 300 K 室温端反而下降，原因在于提高空穴浓度推迟了双极激发以利好中温发电，却牺牲了室温帕尔帖制冷性能。

**表 2｜九篇黄金标准一级幸存研究（显式同向、单因素、通过代数校验、峰值增幅 >+20% 且对照 $zT_{\max,\mathrm{ctrl}} \ge 1.00$）**

| 研究（年份）[文献] | 隔离单因素变量 | 测试轴 | 室温 $zT_{\mathrm{RT}}$（300 K） | 峰值 $zT_{\max}$（增幅） | 简并度感知 $\kappa_L$ 审计 | 稳定性 / 重复性 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Jin (2024) [31] | 0.50 mol% $\mathrm{CsPbI_3}$ 钙钛矿 | $\parallel$ 压制 | 0.94 → 1.28 (+36.2%) | 1.00 → 1.50 (+50.0%) | 稳健（全非弹性区降幅 $\ge 15\%$） | 热循环 + 重复性 |
| Zhao (2024) [35] | 0.1 mol% 亚纳米多金属氧酸盐团簇 | $\parallel$ 压制 | 0.93 → 1.33 (+43.0%) | 1.01 → 1.46 (+44.6%) | 稳健（全非弹性区降幅 $\ge 15\%$） | 热循环 |
| Shin (2018) [59] | 8 mol% $\mathrm{FeTe_2}$ 能带对齐 | $\perp$ 压制 | 0.96 → 1.36 (+41.7%) | 1.06 → 1.52 (+43.4%) | 稳健（全非弹性区降幅 $\ge 15\%$） | 重复性 |
| Deng (2018) [56] | $\mathrm{ZnTe}$ 纳米复合（$x = 0.06$） | $\perp$ 压制 | 0.98 → 1.09 (+11.2%) | 1.06 → 1.40 (+32.1%) | 衰减至 <15%（受 $L$ 影响） | 热循环 + 重复性 |
| Li (2020) [52] | 0.15 wt% 超顺磁 $\mathrm{Fe_3O_4}$ | $\perp$ 压制 | 1.04 → 1.37 (+31.7%) | 1.14 → 1.50 (+31.6%) | 稳健（全非弹性区降幅 $\ge 15\%$） | 重复性 |
| Tong (2022) [42] | 0.08 wt% $\mathrm{Cu_8GeSe_6}$ | $\perp$ 压制 | **0.99 → 0.89 (-10.1%)** | 1.00 → 1.30 (+30.0%) | 衰减至 <15%（受 $L$ 影响） | 未报告 |
| Tan (2024) [33] | 1% $\mathrm{Sb_2Si_2Te_6}$ 共格界面 | $\perp$ 压制 | 1.04 → 1.16 (+11.5%) | 1.04 → 1.35 (+29.8%) | 衰减至 <15%（受 $L$ 影响） | 热循环 + 重复性 |
| Lee (2022) [41] | 0.05 wt% Cu 掺杂 | $\parallel$ 压制 | **1.02 → 0.94 (-7.8%)** | 1.02 → 1.31 (+28.4%) | 衰减至 <15%（受 $L$ 影响） | 热循环 + 重复性 |
| Kumar (2025) [25] | 0.1 vol% 金属高熵合金纳米颗粒 | $\parallel$ 压制 | 0.91 → 1.22 (+34.1%) | 1.09 → 1.33 (+22.0%) | 衰减至 <15%（受 $L$ 影响） | 重复性 |

### 2.3 简并度感知洛伦兹应力测试与 Wiedemann–Franz 误差放大

由于 57 篇中有 56 篇的 $\kappa_L = \kappa_{\mathrm{tot}} - L\sigma T$ 系通过减法推算而非直接测量，当载流子简并度变化时，对对照与改性样强行假定同一常数 $L$ 会引入系统偏差。为此，我们对全部 48 组具完整 300 K $(\sigma, S, \kappa_{\mathrm{tot}})$ 数据的主配对（共 61 组配对）实施简并度感知应力测试：先根据每个对照与改性样品各自的 Seebeck 系数独立求解精确声学声子弹性 SPB 洛伦兹数 $L_{\mathrm{SPB}}(\eta_i)$ [5]，再按非弹性抑制因子 $f \in [0.65, 1.15]$ 同步缩放，以 Candolfi 等 [22] 的 14 T 强磁场直接测量为锚点（$f_{\mathrm{Candolfi}} = 1.25 / L_{\mathrm{SPB}}(166\ \mu\mathrm{V\ K^{-1}}) = 0.7419$；图 3a 及附表 S3）。48 组主配对中有 20 组在 300 K 时 $|S| > 225\ \mu\mathrm{V\ K^{-1}}$，提示在 $f > 1.00$ 时存在室温双极传导风险。

在洁净分母下，先剥离基线物理失败与温和效应（图 3b 及附表 S3）：48 组主配对中，1 组在基线 SPB 处即呈非物理负值（Bhatt 等 [24]，$\kappa_L = -0.069$ 与 $-0.027\ \mathrm{W\ m^{-1}\ K^{-1}}$，在 $f = 0.742$ 处反转为 +19.7%），10 组在 SPB 下无 $\kappa_L$ 下降，7 组在 SPB 下本就属温和降幅（<15%，含 Candolfi 等 [22] 自身 [-11.6%] 及两例在非弹性缩放下符号翻转的温和对：Shi 等 [47] [-13.3% → +0.2%] 与 Ma 等 [38] [-2.3% → +13.1%]）。在余下的 **30 组真正实质性（$\ge 15\%$，即 $\ln R \le \ln 0.85 = -0.1625$）$\kappa_L$ 降幅主宣称**中：**22/30（73.3%）** 在整个非弹性区间 $f \in [0.742, 1.00]$ 内稳健保持 $\ge 15\%$ 降幅（全部 61 对中为 24/34 [70.6%]；全区间 $[0.65, 1.15]$ 为 20/30 [66.7%]；统一常数 $L$ 扫描下为 22/28）；相反，**8/30（26.7%）衰减至 15% 阈值以内**，最剧烈者包括 Tong 等 [42]（由 -20.5% 坍缩至 -0.5%，因 $\sigma$ 从 520 暴增至 $1627\ \mathrm{S\ cm^{-1}}$）、Lee 等 [41]（-15.2% → -5.6%）、Liu 等 [44]（-16.3% → -7.6%）与 Deng 等 [56]（-15.2% → -8.9%）。若按预注册的简并 Sommerfeld 极限 $L_0 = 2.44 \times 10^{-8}\ \mathrm{W\cdot\Omega\cdot K^{-2}}$ 评估，有 2 组主配对（共 3 组）出现负值 $\kappa_L$。

![图 3：48 组主配对的简并度感知洛伦兹应力测试与亚 Cahill 漂移](figures_v2_print/Fig3_Lorenz_Stress_Test_v2.png)

> **图 3｜48 组主配对的简并度感知洛伦兹应力测试与亚 Cahill 漂移。** **a**，30 组实质性（$\ge 15\%$）$\kappa_L$ 降幅主宣称在比例非弹性缩放 $L_i(f) = f \cdot L_{\mathrm{SPB}}(\eta_i)$ 下的演化轨迹（蓝：22 组稳健；红：8 组在 14 T 锚点 $f = 0.742$ 处衰减至 <15%，黑线突出标注 Tong 2022）。**b**，48 组主配对洁净分层结果。**c**，从弹性 SPB（$f = 1.00$）移至非弹性 $f = 0.742$ 引起的 $\kappa_{L,\mathrm{mod}}$ 中位上移（+0.124 $\mathrm{W\ m^{-1}\ K^{-1}}$），将 Zhou 2025 由 0.180 抬升至 0.361 $\mathrm{W\ m^{-1}\ K^{-1}}$，跨回 Cahill 非晶下限（0.31 $\mathrm{W\ m^{-1}\ K^{-1}}$，虚线）之上。

非弹性缩放还使改性样绝对 $\kappa_{L,\mathrm{mod}}$ 系统性上移中位数 **+0.124 $\mathrm{W\ m^{-1}\ K^{-1}}$**（统一 $L = 1.65 \to 1.25$ 时为 +0.119 $\mathrm{W\ m^{-1}\ K^{-1}}$；图 3c）。采用 BST 的 Cahill 非晶下限（约 0.31 $\mathrm{W\ m^{-1}\ K^{-1}}$，取 $v_L = 2800\ \mathrm{m\ s^{-1}}$、$v_T = 1600\ \mathrm{m\ s^{-1}}$、$n = 2.9 \times 10^{28}\ \mathrm{m^{-3}}$，同时承认声速各向异性 [6]），Zhou 等 [20] 超重力重熔 BST 报道的亚 Cahill 晶格热导（原文报 0.22，隐含 $L \approx 1.55 \times 10^{-8}$；弹性 SPB 下为 0.180）在 $f = 0.742$ 时清晰抬升至 **0.361 $\mathrm{W\ m^{-1}\ K^{-1}}$**（统一 $L = 1.25$ 时为 0.348），跨回非晶下限之上。此外，Wiedemann–Franz 减法按 $\kappa_{\mathrm{tot}}/\kappa_L$ 放大实验误差（48 组主配对中位数 **1.83 倍**，Zhou 等 [20] 高达 **4.89 倍**）。传播保守室内误差（$\sigma_\kappa = 5\%$、$\sigma_\sigma = 3\%$、$\sigma_L = 10\%$）后，单样 $\kappa_L$ 相对标准差中位数为 12.6%（Zhou 等高达 **47.4%**），配对 $\kappa_L$ 比值不确定度中位数为 12.6%（固定 $L$ 时为 9.3%），表明高电导率 BST 中的亚 Cahill 宣称必须依赖直接强磁场分离而非 SPB 减法。

### 2.4 尾端驱动的弱基线压缩、轴向匹配基准与多剂量择优偏倚

在 51 篇非四级主研究中，对数增益与对照基线呈负相关（Pearson $r = -0.737$，$P = 7.2 \times 10^{-10}$；Spearman $\rho = -0.383$，$P = 0.0056$；图 4a）。由于将 $\ln(y/x)$ 对 $x$ 回归易受数学耦合与均值回归影响，我们对 6 个离群值截尾敏感性子集施加 Oldham 检验 [7]（将 $\ln R$ 与几何均值 $0.5[\ln zT_{\mathrm{ctrl}} + \ln zT_{\mathrm{mod}}]$ 做相关）及精确 Pitman–Morgan 配对方差齐性检验（附表 S8）。全样本（$n = 51$）下，Oldham Pearson 相关为负（$r = -0.405$，$\mathrm{df} = 49$，$P = 0.0032$；方差比 $s_{\mathrm{ctrl}}^2/s_{\mathrm{mod}}^2 = 2.25$，$t = 3.10$，$P = 0.0032$），而 Oldham Spearman 秩相关已略呈正值（$\rho = +0.140$，$P = 0.328$）。仅剔除最低基线点 Femi 等 [48]（$zT_{\mathrm{ctrl}} = 0.17$）后，Oldham Pearson 相关即坍塌至 $r = -0.087$（$P = 0.548$；方差比 1.19）；同时剔除两篇极端尾端文献（Femi 等 [48] 与 Fortulan 等 [37]，$zT_{\mathrm{ctrl}} = 0.36$）后更翻转为正相关（$r = +0.152$，$P = 0.296$；Spearman $\rho = +0.285$，$P = 0.047$；方差比 0.74）。与此呼应，预注册阈值 $<1.00$ 与 $\ge 1.00$ 分组差异不显著（中位数 +25.8% [$n = 22$] vs +23.8% [$n = 29$]，Mann–Whitney $U = 391.5$，$P = 0.171$），探索性 $<0.90$ 分组仅呈边缘差异（+43.8% [$n = 13$] vs +23.7% [$n = 38$]，$U = 329.0$，$P = 0.078$）。可见，弱基线放大**并非**竞争力对照（$\ge 0.90$）间的均匀压缩，而是集中于 **$zT_{\mathrm{ctrl}} < 0.60$ 劣化基线的尾端失真**。

按测试轴严格对标 Kumari 等 [3] 的 Starrydata2 放电等离子烧结（SPS）参考标准进一步凸显了方向差异（图 4b）：在 35 篇同向研究中，22/25（88.0%）面内（$\perp$）对照低于 SPS A 轴基准（1.163，队列中位数 1.000），而仅 3/10（30.0%）面外（$\parallel$）对照低于 SPS C 轴基准（0.995，中位数 1.005），合并轴向匹配不足率为 **25/35（71.4%）**（低于未分轴统计的 43/51 = 84.3%）。

![图 4：尾端弱基线压缩、轴向匹配 Kumari 基准、多剂量择优蒙特卡洛与零点卡尺敏感性](figures_v2_print/Fig4_Baseline_DoseMC_Caliper_v2.png)

> **图 4｜尾端弱基线压缩、轴向匹配 Kumari 基准、多剂量择优蒙特卡洛与零点卡尺敏感性。** **a**，51 篇非四级研究对照峰值 $zT_{\max,\mathrm{ctrl}}$ 与配对增益 $\ln R$ 关系，对比全样本 OLS（黑实线）与剔除 Femi 2021 / Fortulan 2024 后拟合（红虚线），表明 Oldham 负相关由极端尾端主导。**b**，同向对照严格按轴向对标 Kumari 2025 SPS A 轴（1.163）与 C 轴（0.995）基准。**c**，100,000 次蒙特卡洛模拟揭示单篇筛选 $m = 1\text{–}6$ 个组分择优报道在零效应（$\mu_0 = 0$）与温和效应（$\mu_0 = +0.10$）下的期望增幅与负值概率。**d**，对数比零点卡尺（$h = 0.05\text{–}0.25$）正负计数敏感性，标注 $h = \pm 0.15$ 处的 11 对 0 不对称及 Candolfi 2025 边界（$\ln R = -0.156$）。

由于 49/53 篇（92.5%）主研究缺失重复样品方差或标准差，经典漏斗图与 Egger 检验在统计学上**不可评估**——这本身即是重大报告缺口。我们改用两步诊断量化选择不对称性：100,000 次多剂量择优顺序统计量蒙特卡洛模拟与全宽度零点卡尺扫描（图 4c、d）。一篇典型 BST 论文通常筛选 $m = 4\text{–}6$ 个掺杂或复合浓度并突出报道最高值；即便真实处理效应严格为零（$\mu_0 = 0, \sigma = 0.08$），仅靠择优报道即可自发产生 **+8.6% 至 +10.6%** 的期望增幅，将负值概率从 50.0% 压低至 **1.6%–6.3%**，并在 $\pm 0.15$ 区间内自发形成 13:1 至 52:1 的正负比（图 4c）。实测语料中，仅 5/53 篇（9.4%）主研究报道中性或负向峰值 $zT$（三级中为 0/16），且零点卡尺在全部 $h \ge 0.08$ 宽度下均高度不对称（图 4d）：在 $h = \pm 0.15$（原始 -13.9% 至 +16.2%）处为 11 对 0（对称二项 $P = 9.8 \times 10^{-4}$；非零均值正态校准 $P = 0.0035$）；拓宽至 $h = \pm 0.16$ 纳入 Candolfi 等 [22]（$\ln R = -0.1562$）后为 13 对 1（$P = 0.0018 / 0.0063$）；$h = \pm 0.25$ 为 23 对 2（$P = 1.9 \times 10^{-5}$）。这证实零点断崖是**文内多剂量择优与发表偏倚的复合产物**，不可单纯归咎于期刊压制负结果。

### 2.5 无霍尔加权迁移率、比热容多变量混淆回归与双通道曲线数字化

在具完整室温电学数据的去重主配对中（$n = 48$），Snyder 无霍尔加权迁移率 $\mu_W$ [4] 与 300 K 配对性能增益紧密相关（Spearman $\rho = 0.591$，双侧 $P = 9.95 \times 10^{-6}$；Pearson $r = 0.782$；与 $zT_{\max}$ 相比 $\rho = 0.482$，$P = 5.27 \times 10^{-4}$；图 5a），提供了不受霍尔因子假设影响的稳健电输运基准。相比之下，44/57 篇（77.2%）目标研究在推算 SPB 态密度有效质量 $m^*$ 时默认简并霍尔因子 $r_H = 1.0$。在报告霍尔载流子浓度的 31 组主配对中，采用 $r_H = 1.0$ 对单样声学声子有效质量 $m^*$ 产生中位 7.92% 的系统低估（精确 $r_H(\eta) \in [1.0, 3\pi/8 = 1.178]$ 使 $m^*$ 中位抬升 +8.61%，理论上界 +11.55%；图 5b）。但在同文配对**比值** $\ln(m^*_{\mathrm{mod}}/m^*_{\mathrm{ctrl}})$ 中，该偏差大幅抵消，中位绝对误差仅 **0.44%**（最大 2.38%），说明虽然单样 Pisarenko 图对 $r_H$ 敏感，但同文配对电学相对变化稳健得多（仍需留意 BST 的多能谷与非抛物线带特性）。

![图 5：无霍尔加权迁移率、霍尔因子抵消、比热容多变量 HC3 回归与双通道曲线数字化](figures_v2_print/Fig5_Electronic_Cp_Digitization_v2.png)

> **图 5｜无霍尔加权迁移率、$r_H$ 配对比值抵消、比热容多变量 HC3 回归与 10 篇双通道曲线数字化。** **a**，48 组去重主配对 $\ln(\mu_{W,\mathrm{mod}}/\mu_{W,\mathrm{ctrl}})$ 与 300 K 增益相关。**b**，声学声子 $r_H(\eta)$ 对单样 $m^*$ 的偏差（中位 +8.61%，上限 +11.55%）与同文配对比值误差（中位 0.44%，$n = 31$）对比。**c**，51 篇主研究多变量 HC3 稳健 OLS 回归（$R^2 = 0.60$，$\mathrm{df} = 45$），将比热容方法与对照基线、同向性及读图提取解耦。**d**，10 篇标杆研究统一 300–473 K 梯形积分 $zT_{\mathrm{avg}}$ 增益（+36.6%）与峰值 $zT_{\max}$ 增益（+29.7%，双侧配对 Wilcoxon $W = 10$，$P = 0.084$；11 个一致发表锚点 MAPE = 0.63%）。

未调整亚组对比显示三种主要比热容方法差异显著（51/53 篇，排除 1 篇文献常数 [45] 与 1 篇直接 PPMS [22]）：未说明 $C_p$（$n = 10$，+61.3%）、DSC 实测（$n = 30$，+34.0%）与 Dulong–Petit（$n = 11$，-1.3%；Kruskal–Wallis $H = 10.06$，$\mathrm{df} = 2$，$P = 0.0065$）；同时 4 篇纯读图文献的未调整均值高达 +115.9%（中位对照 0.675，75% 未披露方向）。为分离协变量混杂，我们拟合了同时校正 $zT_{\max,\mathrm{ctrl}}$、同向性与读图提取的 HC3 稳健多变量 OLS 模型（$R^2 = 0.597$，调整 $R^2 = 0.552$，$\mathrm{df} = 45$；图 5c）。校正后，纯读图项（$\beta = +0.172, t = 0.80, P = 0.430$）与未说明 $C_p$ 项（$\beta = +0.135 [+14.4\%], t = 1.83, P = 0.074$）均衰减至不显著，仅 Dulong–Petit 相对 DSC 保持中度偏低（$\beta = -0.247 [-21.9\%], t = -2.12, P = 0.039$）以及基线 $zT_{\mathrm{ctrl}}$ 显著（$\beta = -0.891, t = -3.96, P = 2.6 \times 10^{-4}$）。更重要的是，对全部 11 项探索性亚组、协变量与 18 年时间趋势检验执行 Benjamini–Hochberg 错误发现率（FDR）校正 [9] 后，**无任何一项低于 $q = 0.05$**（比热容 KW $q = 0.072$；对照 $zT$、改性 $zT$、同向率与审计评分的时间趋势均 $P \ge 0.11$、$q \ge 0.61$；附表 S8），从而将上述亚组差异严谨界定为探索性假设。

为克服文献 $zT_{\mathrm{avg}}$ 积分温窗各异的障碍，我们对 10 篇标杆配对论文 [20, 31, 33–35, 40, 42, 52, 57, 59] 开展了双通道温度曲线数字化验证（22 条曲线、198 个节点，其中 188 个双通道匹配节点 [94.9%]、10 个遮挡单通节点记录于附表 S4；图 5d）。独立视觉网格读数与算法像素质心追踪间的通道间一致性达到 Pearson $r = 0.9823$、中位 APE = 0.94%（平均 APE = 2.15%）、MAE = 0.0220 $zT$、非参数 2.5%–97.5% 分位区间 [-0.037, +0.058]（剔除 5 个交叉遮挡点后的 183 点 Bland–Altman 一致性界限为 -0.039 至 +0.034；全样本为 -0.114 至 +0.126）。对照各原文温窗的 12 个已发表 $zT_{\mathrm{avg}}$ 锚点（附表 S4），11 个一致锚点平均 APE 仅 **0.63%**；唯一不一致锚点暴露了 Qin 等 [40] 的真实图文归属冲突（正文将 $zT_{\mathrm{avg}} = 1.07$ 归给 $\delta = -0.03$，但其图 4f 曲线积分仅 0.899，而相邻 $\delta = -0.02$ 曲线积分 1.084，与 1.07 仅差 1.3%）。将 10 篇研究统一到相同的 300–473 K 温窗积分后，宽温均值增幅（+36.6%）呈高于峰值增幅（+29.7%）的方向性趋势（双侧配对 Wilcoxon $W = 10.0, P = 0.084$），驱动因素为中位 +38 K 的峰温上移。

### 2.6 恢复协议判据的物理机制分级与两级 MRC-BST v2.0 规范

恢复预注册协议中领域特异性的第四物理自洽判据（声子散射类要求 $\ge 2$ 篇实质性洛伦兹稳健配对；电学类要求 $\ge 2$ 篇一级配对呈现正向 $\mu_W$；双极抑制类要求高温 $\kappa_b$ 直接审计），并将异质复合类明确命名为“纳米复合与异质界面”后，对 53 篇主研究形成严格的四级证据分级（图 6a 及附表 S6）：

- **A 级（强确认，仅 2 类）**：**纳米复合与异质界面**（$n = 13$，7 篇一级配对，中位 +24.5%，8/9 实质性洛伦兹稳健）与**位错阵列与液相烧结**（$n = 6$，5 篇一级配对，中位 +38.2%，3/5 实质性洛伦兹稳健）。
- **B 级（中等/条件确认，4 类）**：**双极抑制**（$n = 5$，4 篇一级配对，中位 +25.0%，因未在全部 5 篇中完成高温 $\kappa_b$ 直接审计而诚实封顶 B 级）、**反位缺陷与 Te 化学计量**（$n = 9$，3 篇一级配对，中位 +18.1%）、**纳米孪晶与晶粒细化**（$n = 10$，2 篇一级配对，中位 +14.0%，4/4 洛伦兹稳健）以及**能带简并/对齐**（$n = 3$，1 篇一级配对，中位 +45.3%，尚待更多一级重复验证）。
- **C 级（弱/未验证，1 类）**：**工艺与织构工程**（$n = 7$，中位 +17.3%），因 7 篇均未在不共变载流子浓度或孔隙率的情况下隔离工艺变量（0/7 一级配对）。

![图 6：恢复协议判据的物理机制分级与历史回顾性 8 分合规审计](figures_v2_print/Fig6_Mechanism_MRC_Audit_v2.png)

> **图 6｜恢复协议判据的物理机制分级与历史回顾性 8 分合规审计。** **a**，7 类物理机制（$n = 53$）恢复第四判据后的证据分级，仅纳米复合/异质界面与位错阵列/液相烧结达 A 级，双极抑制封顶 B 级。**b**，53 篇主配对研究在回顾性 8 分审计中的逐项合规率（均分 5.79/8，仅 6/53 满 8/8，18 年无改善 Spearman $\rho = -0.17, P = 0.21$），显示方向披露（68%）、单因素隔离（64%）、实测 $C_p$/PPMS（58%）与稳定性/重复性（53%）长期存在缺口。

对 53 篇配对研究执行历史回顾性 8 分审计（图 6b；逐篇二元矩阵见附表 S2），平均完整度仅 **5.79/8**（中位数 6/8；仅 6/53 满 8/8），且 2008–2026 年间未见改善趋势（Spearman $\rho = -0.174, P = 0.211$；同向率 $\rho = -0.222, P = 0.110$）。由于历史评分反映过往期刊惯例而非前瞻计量必需条件，我们将其与前瞻性 **两级最低报告规范（MRC-BST v2.0）** 明确区分，并在表 3 中对照既有热电计量学基准给出可执行条款。

**表 3｜与既往热电计量研究实证差异对照及可执行的两级 MRC-BST v2.0 规范**

| 既有基准 / 规范层级 | 范围与已有贡献 | 本文填补缺口 / 投稿强制条款 |
| :--- | :--- | :--- |
| Borup 等 (2015) [1] 与 Alleno 等 (2015) [2] | 界定 15%–20% 实验室间 $zT$ 噪声与仪器误差源 | 未审计文献存活率；本文将其映射至配对 $(\sigma, \rho)$ 方差网格与 WF 减法误差放大 |
| Kumari 等 (2025) [3] | 建立 Starrydata2 A 轴（1.163）与 C 轴（0.995）参考 BST 基准 | 属无配对汇总；本文将其与轴向匹配的同文对照配对（71.4% 低于轴向匹配 SPS 基准） |
| Candolfi 等 (2025) [22] 与 Deng 等 (2018) [57] | 单篇 14 T 非弹性 $L = 1.25 \times 10^{-8}$ 与跨向混算示范 | 通过简并度感知 $f \cdot L_{\mathrm{SPB}}(\eta_i)$ 推广至 48 组主配对（22/30 稳健，8/30 衰减） |
| Liu 等 (2025) [11] | 按缺陷维度定性梳理 BST 合金进展 | 以可证伪布尔规则替代叙事归纳，给出 53 篇定量 A–D 级机制证据矩阵 |
| **MRC-BST v2.0 — 一级标准（Tier A，强制发表底线）** | **全部块体/复合 BST 稿件初筛必查** | （1）同批次未改性对照；（2）电学与热学测试轴分别披露；（3）同向计算 $zT$；（4）完整 $(S, \sigma, \kappa_{\mathrm{tot}}, T)$ 数据表且代数偏差 $\le 5\%$；（5）披露 $C_p$ 方法（DSC、稳态 $\kappa$ 或附敏感性分析的 Dulong–Petit）；（6）全剂量表含无效果或退化样品 |
| **MRC-BST v2.0 — 二级标准（Tier B，纪录/机制标准）** | **宣称 $zT > 1.4$、$\kappa_L < 0.35\ \mathrm{W\ m^{-1}\ K^{-1}}$ 或新机制必查** | （7）简并度感知洛伦兹敏感性（$f \in [0.74, 1.00]$）与 WF 误差传播；（8）同步报告无霍尔 $\mu_W$ 与 $r_H(\eta)$ 敏感性；（9）统一 300–473 K $zT_{\mathrm{avg}}$ 与 300 K $zT_{\mathrm{RT}}$；（10）多批次重复性标准差（$n \ge 3$）及热循环稳定性 |

## 3. 讨论与局限性

本审计同时驳斥了热电可重复性争论的两种极端。一方面，p 型 BST 文献报道的性能改进**并非**主要源于虚构或纯粹假象：严格同向单因素配对下峰值 $zT$ 仍具 +28.2% 的稳健增益（BCa 95% CI [+17.3%, +52.5%]），且 73.3%（22/30）的实质性 $\kappa_L$ 降幅宣称能够经受住缩放到 Candolfi 等 14 T 基准的简并度感知非弹性洛伦兹检验。但另一方面，本审计同时解释了为何实验室头条数值难以平稳转化为商用帕尔帖制冷器件：仅 9/57 篇（15.8%）目标研究在严格一级严谨度与竞争力对照（$zT_{\max,\mathrm{ctrl}} \ge 1.00$）下突破 +20% 增幅，且即便在匹配一级子集中，300 K 室温制冷增益（+3.6%）也远滞后于宽温发电均值（+36.1%，$P = 0.0068$）。

四项局限性界定了本文结论的透明边界：第一，严重的出版商付费墙不对称使 79/80 条 Elsevier 与 41/44 条 Wiley 题录未能纳入本地全文目标库；尽管 57 篇目标研究覆盖 ACS、RSC、Springer 等 11 个出版商集团，流行率估计仅严格刻画当前可获取语料，待获得机构文本挖掘权限后应对 Elsevier/Wiley 文献补充重审。第二，本地归档中有 3 篇为 arXiv 或作者手稿版本（Fortulan 等 [37]、Song 等 [13]、Deng 等 [57]），在归因出版排版笔误前需核对正式出版版本。第三，由于 49/53 篇论文缺失重复方差/标准差，经典基于精度的 Egger 检验无法实施，且荟萃分析异质性 $I^2$ 强依赖于假定的室内相关性 $\rho$。第四，本文带时间戳的 v1.0 方案在数据提取前于本地锁定，而非在外部 OSF 平台注册；全部事后新增探索项（Oldham 离群值截尾、多剂量择优蒙特卡洛、HC3 多变量 $C_p$ 回归与 BH-FDR 校正）均已透明登记于附表 S5。

超越碲化铋体系本身，本文量化的四类失效模式——各向异性物性混算、模型减法误差放大、尾端弱对照失真与多剂量顺序统计择优——普遍适用于所有各向异性多物性功能材料，包括层状光伏材料、固态电解质与拓扑磁体。采用表 3 中的两级 MRC-BST v2.0 作为可机检的编辑部准入门槛，在 Tier A 阶段几乎不增加额外实验负担，同时将高成本直接验证精准留给 Tier B 的非凡纪录或机制宣称，从而推动学术报告激励与器件级物理现实重新对齐。

## 4. 方法

### 4.1 文献检索、PRISMA 筛选与溯源核算

通过 Crossref 与 OpenAlex 接口对 2008–2026 年 p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 块体及复合热电材料执行系统检索，获得 300 条去重题录（附表 S7）。经机构订阅与开放获取下载得到 124 篇核验全文 PDF。预筛剔除 53 篇非目标文件（31 篇薄膜/涂层、6 篇器件/阻挡层、5 篇综述、2 篇纯 DFT 计算、1 篇外部基准 [3] 及 8 篇非 BST/条带/会议/非英文/低元数据文件）。对其余 71 篇块体/复合候选全文逐篇审查后排除 14 篇（附表 S1），最终得到 57 篇目标研究与 53 篇配对主研究（68 组对照—改性配对、124 个去重唯一样品）。

### 4.2 关系型数据结构与正交四维物理校验

全部数据存储于隔离的 SQLite 关系型数据库（`papers_screened`、`paired_comparisons`、`verified_measurements`、`unique_samples`），强制记录 `reference_sample_id`、`changed_factor`、`co_varied_factors` 以及样品级独立的电学与热学测试轴字段。每条测量记录沿四个正交维度接受审计：

1. **代数交叉核验**：核对 $PF = S^2\sigma$、$zT = PF \cdot T / \kappa_{\mathrm{tot}}$、$\kappa_e + \kappa_L = \kappa_{\mathrm{tot}}$ 与 $\kappa_e < \kappa_{\mathrm{tot}}$（正文/表格原值容差为 5%/10%，混合/读图提取为 8%/12%；零项可计算核验标记为 `not_checkable`）；
2. **方向一致性**：区分为 `codirectional`（同向）、`unspecified`（未披露）与 `cross_direction_fail`（跨向失败）；
3. **物理合理性**：统一采用 Cahill 非晶下限 $0.31\ \mathrm{W\ m^{-1}\ K^{-1}}$ [6]，并将 Candolfi 等 [22] 的 14 T 直接 $L$ 标记为 `inelastic_L_measured` 而非错误；
4. **来源版本溯源**：记录 PDF 版本与页图定位。多配对论文中的共享对照按唯一样品键去重，并校验零状态矛盾。

### 4.3 统计合成、基线敏感性与多剂量择优建模

配对效应量定义为对数响应比 $\ln R = \ln(X_{\mathrm{mod}}/X_{\mathrm{ctrl}})$ 以保持比值对称性。各严谨度层级的主推断采用论文均值配 10,000 次偏差校正加速（BCa）簇自助法 95% 置信区间（`scipy.stats.bootstrap`）以及精确 Hartung–Knapp–Sidik–Jonkman（HKSJ）$t_{k-1}$ 区间，当 $n \le 3$ 时抑制置信区间与 $I^2$。DerSimonian–Laird 随机效应模型 [8] 在敏感性网格（$\sigma_{\mathrm{single}} \in \{8\%, 11\%, 15\%, 19\%, 20\%\}$，$\rho_{\mathrm{within}} \in \{0.0, 0.5, 0.8\}$，配对方差 $v_i = 2(1 - \rho)\sigma_{\mathrm{single}}^2$）上映射评估。

组间差异采用双侧 Kruskal–Wallis 与 Mann–Whitney $U$ 检验；匹配多指标对比采用双侧配对 Wilcoxon 符号秩检验。基线压缩采用 Pearson/Spearman 相关、Oldham 检验 [7] 及精确 Pitman–Morgan 配对方差检验在 6 个离群值截尾子集上审计。多剂量择优顺序统计偏倚在每种情景下运行 100,000 次独立蒙特卡洛模拟（$Y_{\max} = \max_{j=1..m}(\mu_0 + \epsilon_{ij})$，$m \in \{1, 3, 4, 5, 6\}$，$\mu_0 \in \{0, +0.10\}$，$\sigma \in \{0.08, 0.12\}$）。对称零点卡尺（$h = 0.05\text{–}0.25$）采用精确双侧二项检验（`scipy.stats.binomtest`），同时在对称零假设（$p_0 = 0.5$）与经验非零均值正态零假设下评估。比热容混杂采用 HC3 稳健多变量最小二乘回归（$n = 51, \mathrm{df} = 45$），全部 11 项探索性亚组与时间趋势检验均经 Benjamini–Hochberg FDR 校正 [9]。

### 4.4 简并度感知洛伦兹建模、电输运与双通道曲线数字化

通过 `scipy.integrate.quad` 数值积分精确费米–狄拉克积分 $F_j(\eta)$，为每个样品独立求解约化费米能级 $\eta_i$、声学声子 SPB 洛伦兹数 $L_{\mathrm{SPB}}(\eta_i)$、精确霍尔因子 $r_H(\eta_i)$ 与有效质量 $m^*$，同时计算 Snyder 解析加权迁移率 $\mu_W$ [4]。简并度感知洛伦兹重标定在 $f \in [0.65, 1.15]$ 区间评估 $L_i(f) = f \cdot L_{\mathrm{SPB}}(\eta_i)$，锚定于 $f_{\mathrm{Candolfi}} = 1.25 / 1.6849 = 0.7419$ [22]，并将实质性降幅严格定义为 $\ge 15\%$（$\ln R \le \ln 0.85 = -0.1625$）。Wiedemann–Franz 不确定度传播按以下公式计算：

$$\frac{\sigma_{\kappa_L}}{\kappa_L} = \frac{\sqrt{(\sigma_\kappa \kappa_{\mathrm{tot}})^2 + (\sigma_\sigma \kappa_e)^2 + (\sigma_L \kappa_e)^2}}{\kappa_L}$$

在 10 篇曲线数字化先导验证中，经 PyMuPDF（v2.2）渲染 350 dpi 无损图像裁剪后，分别由校准视觉网格读数（通道 1）与色相掩膜算法像素质心追踪（通道 2）独立数字化，对匹配节点取均值后以分段线性梯形法在原文温窗与统一 300–473 K 温窗积分，并与 12 个已发表 $zT_{\mathrm{avg}}$ 锚点交叉验证。全部分析在 Python 3.13.5（NumPy 2.5.5、Pandas 3.1.2、SciPy 1.18.1、Matplotlib 3.11.2、SQLite 3.50.2）中可复现运行。

## 参考文献

[1] Borup, K. A. et al. Measuring thermoelectric transport properties of materials. *Energy Environ. Sci.* **8**, 423–435 (2015). https://doi.org/10.1039/c4ee01320d

[2] Alleno, E. et al. Invited Article: A round robin test of the uncertainty on the measurement of *zT* in thermoelectric materials. *Rev. Sci. Instrum.* **86**, 011301 (2015). https://doi.org/10.1063/1.4905250

[3] Kumari, K., Mori, T. & Katsura, Y. Reference compositions for bismuth telluride thermoelectric materials for low-temperature applications. *Sci. Technol. Adv. Mater. Methods* **5**, 2586299 (2025). https://doi.org/10.1080/27660400.2025.2586299

[4] Snyder, G. J. et al. Weighted mobility. *Adv. Mater.* **32**, 2001537 (2020). https://doi.org/10.1002/adma.202001537

[5] Kim, H.-S., Gibbs, Z. M., Tang, Y., Wang, H. & Snyder, G. J. Characterization of Lorenz number with Seebeck coefficient measurement. *APL Mater.* **3**, 041506 (2015). https://doi.org/10.1063/1.4908244

[6] Cahill, D. G., Watson, S. K. & Pohl, R. O. Lower limit to the thermal conductivity of disordered crystals. *Phys. Rev. B* **46**, 6131–6140 (1992). https://doi.org/10.1103/PhysRevB.46.6131

[7] Oldham, P. D. A note on the analysis of repeated measurements of the same subjects. *J. Chronic Dis.* **15**, 969–977 (1962). https://doi.org/10.1016/0021-9681(62)90116-9

[8] DerSimonian, R. & Laird, N. Meta-analysis in clinical trials. *Control. Clin. Trials* **7**, 177–188 (1986). https://doi.org/10.1016/0197-2456(86)90046-2

[9] Benjamini, Y. & Hochberg, Y. Controlling the false discovery rate: a practical and powerful approach to multiple testing. *J. R. Stat. Soc. B* **57**, 289–300 (1995). https://doi.org/10.1111/j.2517-6161.1995.tb02031.x

[10] Page, M. J. et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. *BMJ* **372**, n71 (2021). https://doi.org/10.1136/bmj.n71

[11] Liu, Y. et al. Composition-gradient-induced edge dislocations and ultralow thermal conductivity in $\mathrm{Bi_{0.4}Sb_{1.6}Te_3}$. *Nat. Commun.* **16**, 9775 (2025). https://doi.org/10.1038/s41467-025-64749-5

[12] Zheng, Y. et al. High-temperature mechanical and thermoelectric properties of p-type $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$ commercial zone melting ingots. *J. Electron. Mater.* **43**, 2017–2022 (2014). https://doi.org/10.1007/s11664-013-2938-8

[13] Song, K. et al. Machine learning-assisted 3D printing of thermoelectric materials of ultrahigh performances at room temperature. *J. Mater. Chem. A* **12**, 21243–21251 (2024). https://doi.org/10.1039/d4ta03062a

[14] Samourgkanidis, G. & Kyratsi, T. Continuous and intermittent planetary ball milling effects on the alloying of a bismuth antimony telluride powder mixture. *Inorganics* **11**, 221 (2023). https://doi.org/10.3390/inorganics11050221

[15] Madavali, B. et al. Investigation of anisotropy in microstructure and thermoelectric properties of large-scaled p-type Bi–Sb–Te sintered body made by hot pressing. *J. Mater. Sci.* **57**, 18168–18177 (2022). https://doi.org/10.1007/s10853-022-07698-4

[16] Park, J. et al. Enhancing Thermoelectric Properties of $\mathrm{Bi_{0.4}Sb_{1.6}Te_3}$ by Embedding $\mathrm{SiO_2}$ Nanoparticles. *ACS Applied Energy Materials* (2026). https://doi.org/10.1021/acsaem.5c03890

[17] Ma, T. et al. Amorphous framework doping of $\mathrm{Bi_{0.4}Sb_{1.6}Te_3}$ thermoelectrics via Prussian blue-derived phases. *Nano Research* (2026). https://doi.org/10.26599/nr.2026.94909109

[18] Boyraz, C. et al. Impact of Heavy, Large-Radius Metal Doping on the Performance of BiSbTe Compounds. *Journal of Electronic Materials* (2026). https://doi.org/10.1007/s11664-026-12788-z

[19] Pindel, M. et al. Comparative PECS and LPBF Processing of $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$: Microstructure, Texture, and Thermoelectric Performance. *ACS Applied Materials & Interfaces* (2026). https://doi.org/10.1021/acsami.6c14017

[20] Zhou, M. et al. Ultrahigh thermoelectricity obtained in classical BiSbTe alloy processed under super-gravity. *Nature Communications* (2025). https://doi.org/10.1038/s41467-025-62611-2

[21] Mansoor, A. et al. Introducing atomistic dynamics at van der Waals surfaces for enhancing the thermoelectric performance of layered $\mathrm{Bi_{0.4}Sb_{1.6}Te_3}$. *Energy & Environmental Science* (2025). https://doi.org/10.1039/d4ee04930f

[22] Candolfi, C. et al. Hidden in plain heat: anomalous Lorenz number in the thermoelectric alloy $\mathrm{Bi_{0.4}Sb_{1.6}Te_3}$. *Nature Communications* (2025). https://doi.org/10.1038/s41467-025-66578-y

[23] Cao, W. et al. Thermoelectric Performance and Stability of Industrially Zone-Melted P-Type BiSbTe Alloys with High Te Doping. *ACS Applied Materials & Interfaces* (2025). https://doi.org/10.1021/acsami.5c01688

[24] Bhatt, R. et al. Strategic control of excess tellurium to achieve high figure-of-merit in Te-rich $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$. *Materials for Renewable and Sustainable Energy* (2025). https://doi.org/10.1007/s40243-024-00293-4

[25] Kumar, A. et al. Improved thermoelectric performance by grain connectivity in bismuth antimony telluride composite with metallic high-entropy alloy nanoparticles. *Energy Materials* (2025). https://doi.org/10.20517/energymater.2025.22

[26] Xie, Y. et al. High-performance Bi-Sb-Te thermoelectric materials synthesized via melt spinning and spark plasma sintering for energy harvesting applications. *Energy Materials* (2025). https://doi.org/10.20517/energymater.2025.48

[27] Zhu, J. et al. Engineering the Thermoelectric and Magnetocaloric Performance of $\mathrm{Bi_{0.4}Sb_{1.6}Te_3}$–$\mathrm{Cr_5Te_6}$ Composites. *ACS Applied Energy Materials* (2025). https://doi.org/10.1021/acsaem.5c00443

[28] Linghu, M. et al. Microstructure and thermoelectric performance of $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$ rapidly prepared via solid-state reaction. *Journal of Materials Science Materials in Electronics* (2025). https://doi.org/10.1007/s10854-025-16016-y

[29] Zhong, W. et al. Low-temperature thermoelectric properties of p-type $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_{3-y}\mathrm{Se}_y$-based materials. *Acta Physica Sinica* (2025). https://doi.org/10.7498/aps.74.20250150

[30] Qin, Y. et al. Fabrication and thermoelectric properties of highly textured p-type $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$ via melt spinning and spark plasma sintering. *Acta Physica Sinica* (2025). https://doi.org/10.7498/aps.75.20251368

[31] Jin, K. et al. All-Inorganic Halide Perovskites Boost High-Ranged Figure-of-Merit in $\mathrm{Bi_{0.4}Sb_{1.6}Te_3}$ for Thermoelectric Cooling and Low-Grade Heat Recovery. *ACS Nano* (2024). https://doi.org/10.1021/acsnano.4c03926

[32] Tanvir, A. N. M. et al. High-performance thermoelectric composites via scalable and low-cost ink processing. *Energy & Environmental Science* (2024). https://doi.org/10.1039/d4ee00866a

[33] Tan, X. Y. et al. Synergistic Combination of $\mathrm{Sb_2Si_2Te_6}$ Additives for Enhanced Average ZT and Single-Leg Device Efficiency of $\mathrm{Bi_{0.4}Sb_{1.6}Te_3}$-based Composites. *Advanced Science* (2024). https://doi.org/10.1002/advs.202400870

[34] Qu, X. et al. Synergistic Suppression of Bipolar Effect and Lattice Thermal Conductivity Leading to High Average Figure of Merit in $\mathrm{Bi_{0.4}Sb_{1.6}Te_3}$ Materials through Alloying with $\mathrm{AgSbTe_2}$. *ACS Applied Materials & Interfaces* (2024). https://doi.org/10.1021/acsami.4c12307

[35] Zhao, W. et al. Bismuth Telluride Supported Sub-1 nm Polyoxometalate Cluster for High-Efficiency Thermoelectric Energy Conversion. *Nano Letters* (2024). https://doi.org/10.1021/acs.nanolett.4c01304

[36] Li, S. et al. Construct Amorphous Polymer Interface to Enhance the Thermoelectric Performance of Commercial $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$ Materials. *ACS Applied Materials & Interfaces* (2024). https://doi.org/10.1021/acsami.3c17859

[37] Fortulan, R. et al. Enhanced thermoelectric performance of p-type BiSbTe through incorporation of magnetic CrSb. *Applied Physics Letters* (2024). https://doi.org/10.1063/5.0235499

[38] Ma, S. et al. Modulation of $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ Alloy Application Temperature via Optimizing Material Composition. *Materials* (2024). https://doi.org/10.3390/ma17235751

[39] Zhu, B. et al. Enhanced thermoelectric performance in $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$/SiC composites prepared by low-temperature liquid phase sintering. *Journal of Materials Chemistry A* (2023). https://doi.org/10.1039/d2ta09850d

[40] Qin, H. et al. Nanotwins Strengthening High Thermoelectric Performance Bismuth Antimony Telluride Alloys. *Advanced Science* (2022). https://doi.org/10.1002/advs.202200432

[41] Lee, C. et al. Synergistic Optimization of the Thermoelectric and Mechanical Properties of Large-Size Homogeneous $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$ Bulk Samples via Carrier Engineering for Efficient Energy Harvesting. *ACS Applied Materials & Interfaces* (2022). https://doi.org/10.1021/acsami.1c23736

[42] Tong, Y. et al. Enhanced Thermoelectric Properties of p-Type $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$–$\mathrm{Cu_8GeSe_6}$ Composite Materials. *ACS Applied Materials & Interfaces* (2022). https://doi.org/10.1021/acsami.2c17532

[43] Bai, F. et al. Electronic Topological Transition as a Route to Improve Thermoelectric Performance in $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$. *Advanced Science* (2022). https://doi.org/10.1002/advs.202105709

[44] Liu, D. et al. High Thermoelectric Performance of p-Type $\mathrm{Bi_{0.4}Sb_{1.6}Te_{3+x}}$ Synthesized by Plasma-Assisted Ball Milling. *ACS Applied Materials & Interfaces* (2022). https://doi.org/10.1021/acsami.2c16646

[45] Cheng, Y. et al. Enhancement of Thermoelectric Performance in $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$ Particulate Composites Including Ferroelectric $\mathrm{BaTiO_3}$ Nanodots. *ACS Applied Materials & Interfaces* (2022). https://doi.org/10.1021/acsami.2c10424

[46] Dharmaiah, P. et al. Optimization of mixed grain size structure for enhancement of thermoelectric figure of merit in p-type BiSbTe-based alloys. *Journal of Materials Science* (2022). https://doi.org/10.1007/s10853-022-07532-x

[47] Shi, F. et al. Improved Thermoelectric Properties of BiSbTe–$\mathrm{AgBiSe_2}$ Alloys by Suppressing Bipolar Excitation. *ACS Applied Energy Materials* (2021). https://doi.org/10.1021/acsaem.1c00388

[48] Femi, O. E. et al. Thermoelectric properties of BiSbTe-type alloys prepared by chill-casting and cryo-milling. *Materials Chemistry and Physics* (2021). https://doi.org/10.1016/j.matchemphys.2020.124116

[49] Kim, H. et al. Segregation of $\mathrm{NiTe_2}$ and $\mathrm{NbTe_2}$ in p-Type Thermoelectric $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$ Alloys for Carrier Energy Filtering Effect by Melt Spinning. *Applied Sciences* (2021). https://doi.org/10.3390/app11030910

[50] Sharief, P. et al. Reduction of Thermal Conductivity Through Complex Microstructure by Dispersion of Carbon Nanofiber in p-Type $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$ Alloys. *Archives of Metallurgy and Materials* (2021). https://doi.org/10.24425/amm.2021.136384

[51] Kim, D. H. et al. Investigation of Phase Segregation in p-Type $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$ Thermoelectric Alloys by In Situ Melt Spinning to Determine Possible Carrier Filtering Effect. *Materials* (2021). https://doi.org/10.3390/ma14247567

[52] Li, C. et al. Magnetism-induced huge enhancement of the room-temperature thermoelectric and cooling performance of p-type BiSbTe alloys. *Energy & Environmental Science* (2020). https://doi.org/10.1039/c9ee03446c

[53] Wei, Z. et al. Precise Regulation of Carrier Concentration in Thermoelectric BiSbTe Alloys via Magnetic Doping. *ACS Applied Materials & Interfaces* (2020). https://doi.org/10.1021/acsami.0c02408

[54] Nozariasbmarz, A. et al. Effect of Microwave Processing and Glass Inclusions on Thermoelectric Properties of P-Type Bismuth Antimony Telluride Alloys for Wearable Applications. *Energies* (2020). https://doi.org/10.3390/en13174524

[55] Qiu, J. et al. 3D Printing of highly textured bulk thermoelectric materials: mechanically robust BiSbTe alloys with superior performance. *Energy & Environmental Science* (2019). https://doi.org/10.1039/c9ee02044f

[56] Deng, R. et al. High thermoelectric performance in $\mathrm{Bi_{0.46}Sb_{1.54}Te_3}$ nanostructured with ZnTe. *Energy & Environmental Science* (2018). https://doi.org/10.1039/c8ee00290h

[57] Deng, R. et al. Thermal conductivity in $\mathrm{Bi_{0.5}Sb_{1.5}Te_{3+x}}$ and the role of dense dislocation arrays at grain boundaries. *Science Advances* (2018). https://doi.org/10.1126/sciadv.aar5606

[58] Pakdel, A. et al. Enhanced thermoelectric performance of Bi–Sb–Te/$\mathrm{Sb_2O_3}$ nanocomposites by energy filtering effect. *Journal of Materials Chemistry A* (2018). https://doi.org/10.1039/c8ta08238c

[59] Shin, W. H. et al. Enhancing Thermoelectric Performances of Bismuth Antimony Telluride via Synergistic Combination of Multiscale Structuring and Band Alignment by $\mathrm{FeTe_2}$ Incorporation. *ACS Applied Materials & Interfaces* (2018). https://doi.org/10.1021/acsami.7b18451

[60] Zheng, G. et al. High thermoelectric performance of p-BiSbTe compounds prepared by ultra-fast thermally induced reaction. *Energy & Environmental Science* (2017). https://doi.org/10.1039/c7ee02677c

[61] Kim, S. I. et al. Dense dislocation arrays embedded in grain boundaries for high-performance bulk thermoelectrics. *Science* (2015). https://doi.org/10.1126/science.aaa4166

[62] Nguyen, P. et al. Spark erosion: a high production rate method for producing $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$ nanoparticles with enhanced thermoelectric performance. *Nanotechnology* (2012). https://doi.org/10.1088/0957-4484/23/41/415604

[63] Lee, K. et al. Enhancement of Thermoelectric Figure of Merit for $\mathrm{Bi_{0.5}Sb_{1.5}Te_3}$ by Metal Nanoparticle Decoration. *Journal of Electronic Materials* (2012). https://doi.org/10.1007/s11664-012-1913-0

[64] Keshavarz, M. K. et al. p-Type Bismuth Telluride-Based Composite Thermoelectric Materials Produced by Mechanical Alloying and Hot Extrusion. *Journal of Electronic Materials* (2012). https://doi.org/10.1007/s11664-012-2284-2

[65] Shen, J. J. et al. Improved Thermoelectric Performance of p-Type Bismuth Antimony Telluride Bulk Alloys Prepared by Hot Forging. *Journal of Electronic Materials* (2011). https://doi.org/10.1007/s11664-011-1549-5

[66] Shen, J. et al. Recrystallization induced in situ nanostructures in bulk bismuth antimony tellurides: a simple top down route and improved thermoelectric properties. *Energy & Environmental Science* (2010). https://doi.org/10.1039/c0ee00012d

[67] Poudel, B. et al. High-Thermoelectric Performance of Nanostructured Bismuth Antimony Telluride Bulk Alloys. *Science* (2008). https://doi.org/10.1126/science.1156446

[68] Ma, Y. et al. Enhanced Thermoelectric Figure-of-Merit in p-Type Nanostructured Bismuth Antimony Tellurium Alloys Made from Elemental Chunks. *Nano Letters* (2008). https://doi.org/10.1021/nl8009928
