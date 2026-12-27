# P 型碲化铋基（$\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$）块体热电材料研究进展综述

## 摘要

p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$（BST）固溶体是目前 300–500 K 近室温温区最具商业化应用价值的热电材料，广泛用于半导体精密温控制冷与低品位余热发电。传统区熔（zone melting, ZM）单晶或粗晶锭体存在 $(00l)$ 范德瓦尔斯层间易解理、力学加工良率低及高温双极激发加剧等瓶颈。近十余年来，围绕点缺陷与载流子调控、能带与界面工程、纳米晶粒细化、晶界位错阵列构筑及非平衡快速制备工艺，p 型 BST 块体材料的热电与力学性能均取得了显著进展。本文系统综述了 p 型 BST 的晶体与能带输运特征、电输运优化与双极抑制策略、全尺度声子散射与晶格热导率调控路径、新型制造工艺及器件验证进展；在此基础上，依托对 2008–2026 年间 300 篇题录与 53 篇具备同文未改性对照的块体配对研究（1,378 个逐值溯源单元格）的定量梳理，从“固定室温（295–305 K）与各自峰值分离”“电/热测量方向一致性”及“洛伦兹数与双极分离模型敏感性”三个维度对领域进展进行了客观评述。定量统计表明，严格同向单因素改性使 p 型 BST 的各自峰值 $zT_{\max}$ 几何平均提升约 20.3%（室温 295–305 K 匹配增幅为 11.8%，剔除高温偏移极端案例后为 17.8%），但超过半数峰值提升伴随着峰温上移；同时，部分温和的表观晶格热导率降幅对洛伦兹数模型与双极项分离高度敏感，且长期热循环稳定性与方向规范披露仍是目前制约材料向器件转化的关键短板。

**关键词**：p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$；热电材料；缺陷与位错工程；纳米复合；洛伦兹数；定量综述

---

## 1. 引言

热电材料能够基于塞贝克效应（Seebeck effect）与帕尔帖效应（Peltier effect）直接实现热能与电能的固态相互转换，具有无运动部件、无噪音、响应快与高可靠性等优势，在光通信激光器精准控温、微型电子器件局部散热及工业低品位废热回收等领域不可替代。热电材料的能量转换效率由无量纲热电优值 $zT$ 决定：

$$zT = \frac{S^2 \sigma T}{\kappa_{\mathrm{tot}}} = \frac{PF \cdot T}{\kappa_e + \kappa_L + \kappa_{\mathrm{bip}}}$$

其中 $S$ 为塞贝克系数，$\sigma$ 为电导率，$PF = S^2 \sigma$ 为功率因子，$T$ 为绝对温度，$\kappa_{\mathrm{tot}}$ 为总热导率，由电子热导率 $\kappa_e$、晶格热导率 $\kappa_L$ 与高温本征激发引入的双极热导率 $\kappa_{\mathrm{bip}}$ 共同构成。由于 $S$、$\sigma$ 和 $\kappa_e$ 通过载流子浓度与能带色散强耦合，热电材料优化的核心矛盾在于如何在保持高功率因子的同时有效抑制晶格与双极热导。

在 300–500 K 温区，p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$（以经典近化学计量比 $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ 和 $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ 为代表）历经六十余年发展仍居统治地位。商用 p 型 BST 长期采用区熔法制备，其沿面内（垂直 $c$ 轴）方向可获得高载流子迁移率与约 0.9–1.1 的室温 $zT$，但粗大层状晶粒沿 $(00l)$ 面的弱范德瓦尔斯结合导致抗弯与抗压强度偏低、切割崩边严重；同时其较窄的禁带宽度（$E_g \approx 0.13\text{–}0.20\;\mathrm{eV}$）使本征激发在 350 K 附近即显著开启，导致 $zT$ 随温度升高快速回落，限制了中低温发电应用的平均热电优值 $zT_{\mathrm{avg}}$。

自 2008 年 Poudel 等 [1] 与 Ma 等 [2] 通过球磨热压纳米化将多晶 p 型 BST 峰值 $zT$ 推升至 1.3–1.4 以来，该领域涌现了液相挤出位错阵列 [3]、原位双位点缺陷与纳米析出 [4]、磁性纳米复合 [5]、非平衡闪烧与超重力重熔 [6, 7]、钙钛矿与多酸团簇界面工程 [8, 9] 以及 3D 打印增材制造 [10, 11] 等多元策略，实验室报道峰值 $zT$ 甚至达到 1.5–1.97。然而，热电测试本身具有较高的测量不确定度（国际循环比对表明，单参数误差累积可使跨实验室 $zT$ 不确定度达 15%–20% [12–14]），层状 BST 的强烈各向异性更使得电、热输运方向混算极易人为放大表观 $zT$ [15]；此外，近年来高场磁热分离研究指出，非弹性电子散射可能使 BST 室温洛伦兹数 $L$ 显著低于经典单抛物线带（SPB）估算值 [16]，提示有必要重新审视现有晶格热导率降低机制的证据边界。

区别于仅罗列最高峰值纪录的传统综述，本文在系统梳理 p 型 BST 晶体输运物理、电/热调控策略与制备工艺进展的基础上，结合本课题组从 Crossref 与 OpenAlex 检索的 300 篇文献（1963–2026 年，2021–2026 年占 174 篇）、124 份本地全文及其中 **53 篇具备同文未改性对照的块体配对研究**（已对原始 PDF 文本、表格及关键曲线逐值核验），在统一温度与测试方向框架下对各类改性策略的真实增益幅度、温区漂移特征与热导模型敏感性进行定量归纳，以期为近室温热电材料的理性设计与规范评测提供客观参考。

---

## 2. 晶体结构、能带特征与输运耦合机制

### 2.1 层状晶体结构、各向异性与本征缺陷化学

$\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 属于菱方晶系（空间群 $R\bar{3}m$），沿六方晶胞 $c$ 轴由周期性堆叠的五原子层（quintuple layer, QL）构成，堆垛序列为 $-\mathrm{Te}^{(1)}\text{–}(\mathrm{Bi,Sb})\text{–}\mathrm{Te}^{(2)}\text{–}(\mathrm{Bi,Sb})\text{–}\mathrm{Te}^{(1)}-$。五原子层内部以强共价键与离子键结合，相邻五原子层的 $\mathrm{Te}^{(1)}\text{–}\mathrm{Te}^{(1)}$ 之间则通过弱范德瓦尔斯力相连。这种高度各向异性的成键特征直接决定了两项关键物理性质：其一，面内（$ab$ 平面，垂直于压制方向 $\perp$）的载流子迁移率与晶格热导率均显著高于面外（沿 $c$ 轴，平行于压制方向 $\parallel$），但面内电导率与热导率的各向异性比通常不相等（一般 $\sigma_{\perp}/\sigma_{\parallel} > \kappa_{\perp}/\kappa_{\parallel}$），使得沿不同轴向测得的 $zT$ 存在差异；一旦将面内高电导与面外低热导错误拼合，表观 $zT$ 将被严重高估 [15]。其二，机械应力易沿 $(00l)$ 范德瓦尔斯间隙触发解理断裂，是传统区熔晶锭脆性的根源。

p 型 BST 的室温载流子浓度主要由本征点缺陷之间的竞争平衡决定。由于 Sb 与 Te 的电负性与原子半径相近，反位缺陷 $\mathrm{Sb}_{\mathrm{Te}}'$（释放 1 个空穴）的形成能远低于 $\mathrm{Bi}_{\mathrm{Te}}'$，因此富 Sb 固溶体（如 $x = 0.4\text{–}0.5$）天然呈高空穴浓度的简并 p 型半导体特征。与之竞争的是 Te 空位 $V_{\mathrm{Te}}^{\bullet\bullet}$（施主缺陷，提供 2 个电子），在机械研磨或高温退火引发 Te 挥发时，$V_{\mathrm{Te}}^{\bullet\bullet}$ 浓度升高产生“类施主效应（donor-like effect）”，补偿空穴浓度。通过调控 Bi/Sb 比例、过量 Te 补偿或适度缺 Te 设计，可在 $1\times 10^{19}$ 至 $5\times 10^{19}\;\mathrm{cm}^{-3}$ 区间内精细调节空穴浓度 $p$，从而控制室温功率因子与高温双极开启温度。

### 2.2 多谷价带特征、加权迁移率与双极热导

$\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 的价带顶具有多能谷特征（最高价带谷简并度 $N_v = 6$），且在略低能量处存在次级价带，使其在适中载流子浓度下兼具较高的态密度有效质量 $m_d^*$ 与优良空穴迁移率。传统研究中常借助霍尔载流子浓度 $p_H$ 与 Pisarenko 曲线（$S$–$p_H$ 关系）反推 $m_d^*$ 来判断是否发生能带收敛；然而，多数文献默认霍尔因子 $r_H = 1$，且多晶织构会导致 van der Pauw 霍尔测试与条状电导测试方向不匹配（例如 Jin 等 [8] 在平行压制方向测得电输运而面内测得霍尔数据，二者相差约 1.4 倍）。因此，近年来学界广泛采用仅需实测 $S$ 与 $\sigma$ 即可计算的**加权迁移率（weighted mobility, $\mu_W$）** [17] 来直接衡量电子输运品质，规避霍尔测试误差与 $r_H$ 假设干扰。

由于 BST 的窄禁带特性，当温度升至 350–400 K 以上时，本征热激发产生电子—空穴对，不仅因少数载流子（电子）负塞贝克贡献拉低总 $S$，还带来显著的双极热导率：

$$\kappa_{\mathrm{bip}} = \frac{\sigma_h \sigma_e}{\sigma_h + \sigma_e} (S_h - S_e)^2 T$$

这导致 $\kappa_{\mathrm{tot}} - \kappa_e$ 曲线在 350 K 以上呈现明显的“先降后升”上翘特征。需要特别指出的是，文献中大量被简称为“晶格热导率 $\kappa_L$”的曲线实际上仅通过 $\kappa_{\mathrm{tot}} - L\sigma T$ 扣除电子项，并未剥离 $\kappa_{\mathrm{bip}}$，因此在物理上应严谨地区分为**残余热导率 $\kappa_{\mathrm{res}} = \kappa_{\mathrm{tot}} - L\sigma T = \kappa_L + \kappa_{\mathrm{bip}}$**。

### 2.3 电子热导分离与洛伦兹数 $L$ 的物理不确定性

电子热导率通常通过维德曼—弗朗茨定律 $\kappa_e = L\sigma T$ 估算。早期文献常取固定常数 $L_0 = 2.0\times 10^{-8}\;\mathrm{W\,\Omega\,K^{-2}}$（甚至金属索末菲极限 $2.44\times 10^{-8}$），在高塞贝克系数（$S > 200\;\mu\mathrm{V\,K^{-1}}$）的非简并/弱简并 BST 中会系统高估 $\kappa_e$、人为压低表观 $\kappa_L$。目前更通用的做法是基于声学声子散射（$r=-1/2$）的单抛物线带（SPB）费米积分或 Kim 经验公式 $L = [1.5 + \exp(-|S|/116)] \times 10^{-8}\;\mathrm{W\,\Omega\,K^{-2}}$ [18] 估算样品特异性 $L_{\mathrm{SPB}}$（300 K 典型值约 $1.55\text{–}1.70\times 10^{-8}\;\mathrm{W\,\Omega\,K^{-2}}$）。

2025 年，Candolfi 等 [16] 在 *Nature Communications* 上利用高达 14 T 的强磁场在低温区（熔甩样品 MS 为 10–70 K，区熔参考样品 Ref 为 10–120 K）直接抑制电子热导以分离 $\kappa_L$，并结合 Debye–Callaway 模型外推至室温，指出由电子—光学声子或电子—电子非弹性散射引起的偏离可使 BST 在 300 K 时的有效 $L$ 降至低于 SPB 弹性下限（外推范围：Ref 约 $1.1\text{–}1.5\times 10^{-8}$，MS 约 $1.2\text{–}1.7\times 10^{-8}\;\mathrm{V^2\,K^{-2}}$；Landauer 理论估算约 $1.25\times 10^{-8}$）。同时该工作表明，缺陷更密集、迁移率更低的 MS 样品其室温 $L$ 反而略高于高迁移率 Ref 样品，说明弹性缺陷散射增强会削弱非弹性偏离。这一发现提醒研究者：在室温区评估改性是否真正降低了纯声子热导 $\kappa_L$ 时，不应仅依赖单一弹性 $L_{\mathrm{SPB}}$ 点值，而应考察合理缩放区间（如 $f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$）内的敏感性。

---

## 3. 电输运优化与宽温区双极抑制策略

### 3.1 化学计量比、过量 Te 与本征点缺陷精准调控

调整 Bi/Sb 比例与 Te 化学计量比是最直接且工艺兼容性最高的电输运优化手段。Ma 等 [19] 系统研究了机械合金化+SPS 制备的 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$（$x=0.2\text{–}0.6$）系列，发现降低 Bi 含量（$x = 0.5 \to 0.3$）使光学带隙由 0.17 eV 增至 0.20 eV，同时 $\mathrm{Sb}_{\mathrm{Te}}'$ 反位缺陷增多使空穴浓度从 $1.12\times 10^{19}$ 增至 $3.35\times 10^{19}\;\mathrm{cm}^{-3}$，虽然室温 $zT$ 从 1.08 略降至 1.02，但峰值温度从 300 K 上移至 400 K，300–500 K 平均 $zT_{\mathrm{avg}}$ 提升至 1.06（$x=0.4$ 获得单点峰值 $1.16$ @ 360 K）。类似地，Zheng 等 [6] 在热诱导闪烧+等离子体活化烧结（TIFS-PAS）体系中优化 $x=0.40$ 组分，于 373 K 获得 $zT_{\max}=1.15$ 与 298–523 K 平均 $zT_{\mathrm{avg}}=1.02$（较商用区熔对照 0.59 提升明显）。

过量 Te 调控兼具缺陷化学调节与液相助烧双重作用。在工业区熔 $\mathrm{Bi}_{0.48}\mathrm{Sb}_{1.52}\mathrm{Te}_3$ 中引入 3 wt% 过量 Te（Cao 等 [20]）可抑制反位缺陷，使空穴浓度由 $4.9\times 10^{19}$ 降至 $2.8\times 10^{19}\;\mathrm{cm}^{-3}$，峰值 $zT$ 由 0.94 提升至 1.11（343 K，但需注意该文 Fig. 2 与 Fig. 4 对同一未退火样品存在数据差异，且长时退火后出现性能衰减）。在等离子体辅助球磨+热压（PBM-HP）工艺中，Liu 等 [21] 通过添加 $x=0.3$ 过量 Te 在液相烧结中协同优化电导与形成微纳孔洞/位错，在严格同工艺对照下使 300 K $zT$ 由 1.08 增至 1.22、峰值由 1.21 增至 1.40（375 K，300–500 K $zT_{\mathrm{avg}}=1.23$）。在无压烧结打印厚膜体系中，Tanvir 等 [22] 引入 8 wt% 过量 Te 促成液相致密化并大幅抑制过量空穴（$6.5\times 10^{19}\to 7.3\times 10^{18}\;\mathrm{cm}^{-3}$），实现 3.44 $\mathrm{mW\,m^{-1}\,K^{-2}}$ 的高室温功率因子与 1.3 的室温 $zT$。反之，适量缺 Te（如 Qin 等 [23] 的 $\delta=-0.03$ 缺 Te 纳米孪晶与 Xie 等 [24] 的缺 Te 熔甩体系）则通过改变反位平衡提高空穴浓度、显著抑制高温双极效应，将工作温区向 400–473 K 拓展。

### 3.2 异价/同价掺杂与宽温区双极抑制的“温区权衡”

面向 300–500 K 中低温余热发电，提高宽温平均优值 $zT_{\mathrm{avg}}$ 的主流途径是通过微量合金化或间隙掺杂提高空穴浓度以压制高温双极传导，但此类策略在 300 K 室温端往往呈现明显的“温区权衡（room-temperature vs wide-temperature trade-off）”：
- **Cu 间隙掺杂**：Lee 等 [25] 在 SPS 制备的 BST 中掺入 0.03–0.05 wt% Cu，通过优化载流子浓度与抑制高温双极，在平行压制方向将峰值 $zT$ 从 1.02（300 K）推升至 1.31（425 K，Cu0.05，峰温上移 125 K），宽温 $zT_{\mathrm{avg}}$（300–500 K）显著提升至约 1.18–1.24（注：原文摘要与 Fig. 7b 对 Cu0.03/Cu0.05 的均值归属存在内部不一致）；但代价是 300 K 室温 $zT$ 由 1.02 下降至 0.92（-10.2%）。
- **$\mathrm{AgSbTe_2}$ 与 $\mathrm{AgBiSe_2}$ 固溶合金化**：Qu 等 [26] 引入 0.15 wt% $\mathrm{AgSbTe_2}$ 抑制高温双极并引入点缺陷散射，严格相对同工艺球磨 SPS 对照（$zT_{\mathrm{RT}}=1.10, zT_{\max}=1.22$），使 303 K $zT$ 小幅升至 1.16（+5.5%）、峰值升至 1.35（393 K，+10.7%），303–483 K $zT_{\mathrm{avg}}$ 由 1.05 增至 1.25（+19.0%）；值得注意的是，该文摘要引用的 +20.5% 增幅实际以未球磨商用区熔件（$zT_{\max}=1.12$）为对照。Shi 等 [27] 合金化 0.3 wt% $\mathrm{AgBiSe_2}$ 将峰值 $zT$ 由 0.87（300 K）推高至 1.10（375 K），300–500 K $zT_{\mathrm{avg}}$ 达 0.94（据正文增幅推算对照约 0.60），而 300 K $zT$ 同样略降至 0.80。
- **Se 阴离子替位与过渡金属精细掺杂**：Zhong 等 [28] 在 $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{3-y}\mathrm{Se}_y$（$y=0.03$）中通过 Se 替位微调能带与点缺陷，在 300 K（$1.08\to 1.22$）和 350 K（$1.17\to 1.31$）均取得同步提升；Wei 等 [29] 对比铁磁 Fe/Co 与抗磁 Pb 掺杂发现，Fe/Co 因固溶度低、热激活能大，更适于在不引发载流子过冲的前提下微调空穴浓度（1.80 at.% Fe 于 373 K 获 $zT=1.16$）。

### 3.3 界面能带调控、能量过滤与电子结构修饰

在电输运解耦方面，引入适度势垒以选择性散射低能载流子（能量过滤效应）或通过界面电荷转移优化载流子输运，已成为近年热点。Shin 等 [30] 在熔甩+SPS $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ 中原位复合 8 mol% $\mathrm{FeTe_2}$，结合界面势垒与声子散射，垂直压制方向 300 K $zT$ 由 0.96 跃升至 1.35（+40.6%），396 K 峰值达 1.52（+43.4%）。Pakdel 等 [31] 引入 4 wt% $\mathrm{Sb_2O_3}$ 纳米颗粒，在晶粒细化与低能载流子过滤协同下将 300 K 功率因子提升 14%、峰值 $zT$ 达 1.51（350 K），并报告了长达 24 个月的室温长期稳定性（$zT$ 衰减仅 4.2%–6.6%，但该文未报告 SPS 圆片的电/热测试方向）。H.-S. Kim 等 [32] 对比原位析出金属相 $\mathrm{NiTe_2}$（势垒 0.26 eV）与 $\mathrm{NbTe_2}$（0.08 eV），验证适度界面势垒可改善功率因子并使室温 $zT$ 由 0.79 增至 0.98；而 D. H. Kim 等 [33] 对 8 种重金属（$x=0.1$）的系统筛选表明，其中 7 种金属因过度增加电子热导或破坏基体输运而劣化性能，仅 W 带来微弱正增益（$0.70\to 0.74$），这凸显了过量金属相引入的高风险。此外，Mansoor 等 [34] 通过氮掺杂介孔碳插层范德瓦尔斯间隙协同提升载流子与声子散射（峰值 $zT=1.54$ @ 373 K，完整实验方法见其 SI），Bai 等 [35] 利用 1.8 GPa 原位金刚石对顶砧高压诱导电子拓扑相变（ETT）使 300 K $zT$ 升至 1.60（但非环境压力块体且三项参数在三种不同传压介质下分次测试）。

---

## 4. 全尺度微结构设计与热导率抑制策略

由于 p 型 BST 中的载热声子平均自由程横跨原子级点缺陷（$<1\;\mathrm{nm}$）、中频位错与纳米析出相（$2\text{–}50\;\mathrm{nm}$）以及低频晶界（$100\;\mathrm{nm}\text{–}10\;\mu\mathrm{m}$），近十余年晶格热导率优化的核心范式已从单一尺度的晶粒纳米化演进为“多尺度分层声子散射”。

### 4.1 纳米晶粒细化、热锻再结晶与纳米孪晶

2008 年，Poudel 等 [1]（球磨商业锭体+直流热压，峰值 $zT=1.40$ @ 373 K）与 Ma 等 [2]（单质机械合金化+热压，峰值 $zT=1.30$ @ 373 K）确立了纳米化降热导的里程碑：二者均明确验证了沿压制与垂直压制方向各向异性低于 5%，并以自制同杆 Ångstrom 法交叉复核，将室温总热导率压低至约 1.0–1.1 $\mathrm{W\,m^{-1}\,K^{-1}}$，并实现百余批次 <5% 的可重复性。此后，Nguyen 等 [36] 利用液氮中电火花蚀刻制备 20–50 nm 纳米粉并经 SPS 致密化，垂直压制方向获得 $zT_{\max}=1.36$（360 K）。Shen 等 [37, 38] 尝试通过二次热锻诱发动态再结晶形成约 10 nm 原位纳米晶，但 2010 年原文 [37] 坦承热锻样品电导（面内）与热导（面外）沿不同方向测得，提示早期热锻高 $zT$ 中可能包含各向异性贡献。近年来，Dharmaiah 等 [39] 尝试粗细粉双峰晶粒混合以兼顾迁移率与声子散射（但粗粉含 Cu 而细粉未掺杂，存在成分共变）；Qin 等 [23] 则通过调控缺 Te 引入高密度纳米孪晶，在保持强韧力学性能的同时将高温峰值推向 473 K。反面案例同样具有警示意义：Keshavarz 等 [40] 测试的 6 组双相粉末挤压复合材料峰值 $zT$ 均低于传统单相对照（$1.04\to 0.86\text{–}1.01$），表明非共格界面一旦过量散射空穴，声子降幅难以补偿迁移率损失。

### 4.2 位错阵列与晶格应变工程：从争议到新一代可控构筑

2015 年，S. I. Kim 等 [3] 在 *Science* 提出过量 25 wt% Te 熔甩—SPS 液相挤出法，在晶界构筑间距 2.5–6 nm 的致密位错阵列，据称大幅散射中频声子，将 320 K 晶格热导率降至 0.33 $\mathrm{W\,m^{-1}\,K^{-1}}$、30 块样品平均峰值 $zT$ 达 $1.86\pm 0.15$（300 K 达 1.72），并在 127 对制冷模块上测得 81 K 最大温差（需注意其主文未明示测量方向与 $C_p$ 方法，移至在线补充材料）。2018 年，Deng 等 [15] 在 *Science Advances* 严格复现了该液相挤出工艺及晶界位错阵列，但同时测量垂直与平行压制两个方向后证实：液相挤出伴随明显 $(00l)$ 织构增强（取向因子 $F$ 从 0 升至 0.17），**严格同向（垂直压制）下 300 K 残余热导率并未显著下降（同为 ~0.68 $\mathrm{W\,m^{-1}\,K^{-1}}$），真实同向峰值 $zT$ 为 1.24（350 K）**，而唯有将面内电输运与面外热导率跨向组合时才会人为复现 1.63–1.72 的超高表观 $zT$。这一对比成为热电领域规范各向异性评测的经典范例。

在此教训基础上，2022–2026 年的位错与应变工程研究普遍加强了同向测量与微观机理验证：
- **半共格纳米析出与界面位错**：Tan 等 [41] 引入 1 mol% $\mathrm{Sb_2Si_2Te_6}$ 形成约 300 nm–1 $\mu\mathrm{m}$ 半共格析出相及界面位错，在垂直压制方向维持 $>280\;\mathrm{cm^2\,V^{-1}\,s^{-1}}$ 高迁移率的同时，将 300 K 残余热导率由 0.73 降至 0.59 $\mathrm{W\,m^{-1}\,K^{-1}}$，峰值 $zT$ 达 1.35（373 K，相对对照真峰 1.11 @ 323 K 提升 21.6%），300–473 K $zT_{\mathrm{avg}}$ 由 0.88 增至 1.21。
- **无机卤化物钙钛矿相变诱发位错**：Jin 等 [8] 引入 0.50 mol% $\mathrm{CsPbI_3}$ 纳米晶，利用烧结过程中钙钛矿相变应力在 BST 基体产生高密度晶格位错与应变场，结合界面电荷转移优化载流子，在平行压制方向使 298 K $zT$ 由 0.94 升至 1.28（+36.2%）、峰值由 1.00 升至 1.50（398 K，+50.0%），298–523 K $zT_{\mathrm{avg}}$ 达 1.40，2 对器件在 $\Delta T=225\;\mathrm{K}$ 下效率达 7.3%。
- **亚纳米多酸团簇应变工程**：Zhao 等 [9] 将亚 1 nm Keggin 型磷钨酸团簇（0.1 mol% PW）嵌入 BST 晶界与晶格，诱导高密度局域应变与位错，在平行压制方向实现同峰温（348 K）下的大幅跃升：298 K $zT$ 由 0.92 升至 1.32（+43.5%），峰值由 1.01 升至 1.46（+44.6%），298–473 K $zT_{\mathrm{avg}}$ 由 0.93 增至 1.28（注：具体 $C_p$、$L$ 及循环细节置于 SI，且 Fig. 3a 电导存在小幅绘图偏移）。
- **超重力快速重熔**：Zhou 等 [7] 利用 1 min 超重力场快速重熔同时构筑定向层状织构与高密度空位/位错缺陷，平行压制方向将 $zT$ 由 0.87 推升至 1.97（375 K，300 K 达 1.67，300–500 K $zT_{\mathrm{avg}}=1.66$），并制备 127 对模块获 6.4% 发电效率（属于多因素工艺变革）。
- **微观机理直接佐证**：Siqi Liu 等 [42] 近期通过扫描热电势显微术（STPM）与高分辨 TEM 的直接实验证实，成分不均匀区域诱导的定向刃型位错排布是驱动局部热导率下降的重要微观机制。

### 4.3 纳米复合与异质界面声子散射

在 BST 基体中弥散极微量（0.01–1 vol%）功能性纳米第二相以构筑强声学失配异质界面，是近年最具代表性的单因素改性路径：
- **磁性纳米颗粒复合**：C. Li 等 [5] 在商业 $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ 基体中引入 0.15 wt% 超顺磁 $\mathrm{Fe_3O_4}$ 纳米颗粒（9–18 nm），垂直压制方向下在 300 K 同步实现空穴浓度微调（$2.37\to 1.88\times 10^{19}\;\mathrm{cm}^{-3}$）与 $\kappa_L$ 显著下降（$0.71\to 0.55\;\mathrm{W\,m^{-1}\,K^{-1}}$），将 300 K $zT$ 由 1.02 提升至 **1.37（+34.3%）**，同温峰值（340 K）由 1.13 提升至 **1.50（+32.7%）**，是本数据库全部 53 篇研究中**唯一同时通过严格同向、单因素、匹配 300 K、竞争基线 $\ge 1.00$、增幅 $>20\%$、洛伦兹敏感性及热电重复性检验**的案例。Fortulan 等 [43] 引入 0.125 wt% 反铁磁 $\mathrm{CrSb}$ 获得 1.39（325 K），但其本地预印本未披露热导测试方向且对照组在 300 K 处处于窗口边界低值（0.36）。相反，Zhu 等 [44] 引入 15 wt% 磁热相 $\mathrm{Cr_5Te_6}$ 虽赋予磁热协同功能，却使热电 $zT$ 单调下降（$1.24\to 0.68$）。
- **硫属化合物与高熵合金纳米复合**：Deng 等 [4] 在熔甩+SPS $\mathrm{Bi}_{0.46}\mathrm{Sb}_{1.54}\mathrm{Te}_3$ 中原位引入 1.5 mol% $\mathrm{ZnTe}$ 构筑双位点缺陷与 10–20 nm $\mathrm{ZnTe}$ 析出相，垂直压制方向下 300 K $zT$ 由 1.11 升至 1.17，373 K 峰值由 1.22 升至 1.40（+14.8%），且 10 次热循环与 523 K/5 天退火保持稳定（同一论文的传统淬火系列 $x=0\to 0.06$ 由 0.96 升至 1.20）。Tong 等 [45] 引入 0.08 wt% $\mathrm{Cu_8GeSe_6}$ 在垂直压制方向将 300 K $zT$ 由 1.02 升至 1.07（+5.4%）、375 K 峰值升至 1.30（+28.0%）、300–500 K $zT_{\mathrm{avg}}$ 由 0.69 升至 1.13。Kumar 等 [46] 引入 0.1 vol% 重金属高熵合金 $\mathrm{TaNb_2HfZrTi}$ 纳米颗粒，同时完整测量平行（Pa）与垂直（Pe）两向，Pa 向 300 K $zT$ 由 0.93 增至 1.23（+32.3%）、350 K 峰值由 1.09 增至 1.33（+22.0%）、300–425 K $zT_{\mathrm{avg}}$ 由 1.02 增至 1.26。
- **氧化物、非晶聚合物与框架界面**：Park 等 [47] 引入极微量 0.01 vol% 介孔 $\mathrm{SiO_2}$ 纳米颗粒（~80 nm），平行压制方向（由插图几何确认）将 303 K 残余热导由 0.88 降至 0.50 $\mathrm{W\,m^{-1}\,K^{-1}}$，$zT$ 由 0.78/0.90 升至 1.15/1.28（363 K）。S. Li 等 [48] 在 BST 晶界构筑 0.5 wt% 非晶聚酰亚胺（PI）界面，垂直压制方向将峰值 $zT$ 由 0.99 升至 1.22（350 K，但伴随孔隙率增加）。T. Ma 等 [49] 引入 0.8 wt% 573 K 热非晶化普鲁士蓝框架获 $zT_{\max}=1.56$（350 K，主文未含实验细节且 Fig. 6g/6h 热导存在冲突）。此外，$\mathrm{BaTiO_3}$ 铁电纳米点（Cheng 等 [50]，$1.06\to 1.31$）与 $\mathrm{SiC}$ 纳米颗粒（Zhu 等 [51]，$0.84\to 1.05$，原文不同章节对照组存在差异）亦报道了一定程度的热导抑制，但均未明示电/热测量方向。

### 表 1：代表性 p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 块体改性研究性能与实验规范汇总（经原 PDF 逐值核验）

| 文献（年份） | 改性体系与主要策略 | 制备工艺 | 电/热测试方向 | 对照→改性 $zT_{\mathrm{RT}}$ | 对照→改性 $zT_{\max}@T_{\max}$ | 改性 $zT_{\mathrm{avg}}$（温窗） | 对照→改性 $\kappa_{\mathrm{res,RT}}$ ($\mathrm{W\,m^{-1}\,K^{-1}}$) | 备注与核验说明 |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Poudel 等 (2008) [1] | 纳米晶 BST（球磨纳米化） | BM + DC-HP | 各向同性验证 | 0.96 → 1.18 | 1.04 → 1.40 (373 K) | — | 0.95 → 0.58（模型） | 奠基工作；>100 样品重复 <5% |
| Ma 等 (2008) [2] | 单质机械合金化纳米 BST | 元素 MA + HP | 各向同性验证 | 1.00 → 1.10 | 1.03 → 1.30 (373 K) | — | — | 同杆 Ångstrom 交叉验证 |
| Kim 等 (2015) [3] | +25 wt% 过量 Te（晶界位错阵列） | MS + 液相 SPS | 主文未明示 | 1.25 → 1.72 | 1.29 → 1.86 (320 K) | — | 0.58 → 0.35 | 30 样品均值；方向与 $C_p$ 见在线 SI |
| Zheng 等 (2017) [6] | $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$（闪烧快制） | TIFS + PAS | $\perp/\perp$（改性） | 0.90 → 0.90 | 0.98 → 1.15 (373 K) | 1.02 (298–523 K) | — → 0.67 | 相对商用 ZM 参照；71 对模块 $\eta=5.2\%$ |
| Deng 等 (2018) [15] | +25 wt% 过量 Te（同向复现验证） | MS + 液相 SPS | $\perp/\perp$ | 1.06 → 1.15 | 1.10 → 1.24 (350 K) | — | 0.68 → 0.68 | 证实跨向组合人为虚高至 1.63–1.72 |
| Deng 等 (2018) [4] | +1.5 mol% $\mathrm{ZnTe}$（双位缺陷+析出） | MS + SPS | $\perp/\perp$ | 1.11 → 1.17 | 1.22 → 1.40 (373 K) | 1.20 (300–500 K) | 0.62 → 0.53 ($\kappa_t-\kappa_e$) | 同工艺 MS 系列；10 次热循环稳定 |
| Shin 等 (2018) [30] | +8 mol% $\mathrm{FeTe_2}$（界面+势垒） | MS + SPS | $\perp/\perp$ | 0.96 → 1.35 | 1.06 → 1.52 (396 K) | — | 0.69 → 0.44 ($\kappa_t-\kappa_e$) | 洛伦兹降幅稳健；2 批次均值，缺高温循环 |
| Li 等 (2020) [5] | +0.15 wt% $\mathrm{Fe_3O_4}$（磁性复合） | 水热混合 + SPS | $\perp/\perp$ | **1.02 → 1.37** | **1.13 → 1.50 (340 K)** | — | 0.71 → 0.55 | 同峰温；通过全套 RT/洛伦兹/重复性检验 |
| Lee 等 (2022) [25] | +0.05 wt% Cu（双极抑制） | 熔炼球磨 + SPS | $\parallel/\parallel$ | 1.02 → 0.92 | 1.02 → 1.31 (425 K) | 1.18–1.24 (300–500 K) | 0.65 → 0.56 | 峰温上移 125 K；原文摘要与 Fig. 7b 有差异 |
| Tong 等 (2022) [45] | +0.08 wt% $\mathrm{Cu_8GeSe_6}$ 复合 | 球磨 + SPS | $\perp/\perp$ | 1.02 → 1.07 | 1.02 → 1.30 (375 K) | 1.13 (300–500 K) | 0.73 → 0.50 ($\kappa_l+\kappa_b$) | 500-dpi 核验蓝色 $x=0.08$ 为室温正增益 |
| Liu 等 (2022) [21] | +$x=0.3$ 过量 Te（微纳孔/位错） | PBM + HP | $\perp/\perp$ | 1.08 → 1.22 | 1.21 → 1.40 (375 K) | 1.23 (300–500 K) | 0.59 → 0.52 | 严格相对 PBM $x=0$ 同工艺对照 |
| Qin 等 (2022) [23] | $\delta=-0.03$ 缺 Te（纳米孪晶） | 熔炼 + SPS | $\perp/\perp$ | 1.22 → 0.62 | 1.33 → 1.01 (473 K) | 0.90–1.07 (303–523 K) | 0.57 → 0.68 ($\kappa_l+\kappa_b$) | 高强韧；Fig. 4f 曲线积分 0.90 vs 正文 1.07 |
| Jin 等 (2024) [8] | +0.50 mol% $\mathrm{CsPbI_3}$ 纳米晶 | 水热混合 + SPS | $\parallel/\parallel$ | 0.94 → 1.28 | 1.00 → 1.50 (398 K) | 1.40 (298–523 K) | 0.67 → 0.51 | 相变位错+载流子提升；2 对器件 $\eta=7.3\%$ |
| Tan 等 (2024) [41] | +1 mol% $\mathrm{Sb_2Si_2Te_6}$（半共格相） | 球磨 + PAS | $\perp/\perp$ | 1.04 → 1.14 | 1.11 → 1.35 (373 K) | 1.21 (300–473 K) | 0.73 → 0.59 ($\kappa-\kappa_e$) | 对照真峰 1.11 @ 323 K；单腿器件 $\eta=5.4\%$ |
| Qu 等 (2024) [26] | +0.15 wt% $\mathrm{AgSbTe_2}$（双极抑制） | BM + SPS | $\perp/\perp$ | 1.10 → 1.16 | 1.22 → 1.35 (393 K) | 1.25 (303–483 K) | 0.72 → 0.58 | 相对同工艺 BM $x=0$；正文未报 $C_p$ 方法 |
| Zhao 等 (2024) [9] | +0.1 mol% 亚纳米 PW 多酸团簇 | 溶液混合 + SPS | $\parallel/\parallel$ | 0.92 → 1.32 | 1.01 → 1.46 (348 K) | 1.28 (298–473 K) | 0.60 → 0.47 ($\kappa_t-\kappa_e$) | 同峰温；$C_p/L$/循环见 SI，Fig. 3a $\sigma$ 略偏 |
| Kumar 等 (2025) [46] | +0.1 vol% $\mathrm{TaNb_2HfZrTi}$ HEA | 振动混粉 + HP | $\parallel/\parallel$ & $\perp/\perp$ | 0.93 → 1.23 | 1.09 → 1.33 (350 K) | 1.26 (300–425 K) | 0.62 → 0.52 ($\kappa_L+\kappa_b$) | 双方向完整表征（表中为 Pa 主系列） |
| Zhou 等 (2025) [7] | 超重力场快速重熔 BST-1 | 超重力重熔 (1 min) | $\parallel/\parallel$ | 0.83 → 1.67 | 0.87 → 1.97 (375 K) | 1.66 (300–500 K) | 0.97 → 0.26 | 多因素工艺革新；127 对模块 $\eta=6.4\%$ |

---

## 5. 先进制备工艺、力学性能与器件级转化进展

### 5.1 快速非平衡合成与增材制造

传统熔炼—退火—区熔流程耗时数十小时、能耗高且易产生宏观成分偏析。近年来，快速非平衡合成与近净成形技术成为重要方向：
1. **闪烧与超重力快速成形**：Zheng 等 [6] 的热诱导闪烧+PAS 工艺在 20 min 内即可完成致密块体制备，兼具优良空间均匀性（扫描塞贝克微探针标准差 6.9 $\mu\mathrm{V\,K^{-1}}$）与 5 倍于商用 ZM 晶锭的抗弯/抗压强度。Zhou 等 [7] 的 1 min 超重力场重熔则实现了强织构与高密度微缺陷的同步生成。
2. **增材制造（3D 打印）与可打印厚膜**：Qiu 等 [10] 利用选区激光熔化（SLM）配合 673 K 退火制备出强定向织构块体（$F\approx 0.87$），平行成形方向峰值 $zT$ 达 1.10（316 K），同时显著改善抗切割崩边良率（注：退火样品 Fig. 6g 热导图例存在 `||/⊥` 互换问题）。Pindel 等 [11] 对比激光粉末床熔融（LPBF）与脉冲电流烧结（PECS）指出，现阶段 LPBF 块体因微裂纹与未熔合孔洞导致 $zT$ 仅约 0.5（且薄片厚度限制使其不得不跨向测试），距离致密烧结件仍有明显差距。Song 等 [52] 结合机器学习优化挤出式 3D 打印油墨获得 $zT=1.3$，而 Tanvir 等 [22] 采用刮涂+无压液相烧结实现 18 个样品跨年度高重复性制备，显示出低成本柔性/定制化器件的潜力。

### 5.2 力学强韧化、器件验证与长期服役稳定性

在实际热电器件制造中，切片加工良率与冷热循环热机械疲劳往往比峰值 $zT$ 更决定量产可行性。研究表明，多晶纳米化与纳米孪晶/第二相钉扎可有效钝化 $(00l)$ 沿层解理：例如 TIFS-PAS 多晶 [6] 的抗压与抗弯强度可达商用 ZM 锭体的 ~5 倍；缺 Te 纳米孪晶 [23] 与 PEEK/PTFE 聚合物界面复合 [48] 均显著提高了维氏硬度或抗压强度（但须留意 PI 界面在 [48] 中反而降低硬度）。

器件验证方面，近年来已有多项工作从材料走向单腿或实用多对模块演示：在温差 $\Delta T \approx 164\text{–}250\;\mathrm{K}$ 条件下，发电转换效率普遍达到 **5.2%–7.3%**（Zheng 2017 [6] 5.2%、Tan 2024 [41] 5.4%、Mansoor 2025 [34] 6.1%、Zhou 2025 [7] 6.4%、T. Ma 2026 [49] ~7.0%、Jin 2024 [8] 7.3%）；制冷侧则报告了 70–81 K 量级的单级最大温差（Poudel 2008 [1]、Kim 2015 [3]、Lee 2022 [25]）。然而，**服役长期稳定性仍是极度薄弱的一环**：在本文核验的 53 篇配对研究中，绝大多数仅展示单次升温曲线，缺乏多批次重复性或百小时以上老化测试；少数开展长时服役评估的工作（如 Cao 等 [20] 对过量 Te 样品开展 250 °C/1000 h 器件老化，发现过量 Te 迁移导致交流内阻上升 ~11%、材料 $zT$ 衰减 8%–12%）恰恰警示：通过高活性过量 Te 或易挥发第二相换取的初始高 $zT$，必须经过严格的高温长时退火与冷热循环验证。

---

## 6. 基于 53 篇同文配对数据库的定量元分析与客观反思

为避免传统综述因“只挑最高值”带来的定性偏差，本节基于课题组对 53 篇具备同文未改性对照的块体 p 型 BST 论文的逐值核验数据库（53 组主配对 + 15 组次配对），对领域当前实际性能进展与测试瓶颈进行简要定量归纳（详见图 1 与图 2）。

### 6.1 固定室温增益与各自峰值增益的温区错位

将 53 篇配对研究按电/热测量方向披露程度与是否单因素改性分为四个严谨度层级：
- **层级 1（严格电热同向且单因素）**：19 篇（其中 16 篇在 295–305 K 室温窗口具备完整配对数据）；
- **层级 2（严格同向但工艺/成分多因素共变）**：10 篇；
- **层级 3（电或热测量方向至少一轴未明确报告）**：20 篇（占 **37.7%**）；
- **层级 4（原文存在跨向测量或物理自洽硬违背）**：4 篇（含明确跨向测试 [11, 37]、热导图例互换代数失败 [10] 及维德曼—弗朗茨违背 [53]）。

在严格层级 1 内部，**峰值提升并不等同于固定室温提升**（图 1）：
1. **峰温漂移普遍存在**：全部有效峰值配对中有 **61.2%（30/49）**、严格层级 1 中有 **55.6%（10/18）** 对照与改性样品的峰温差超过 5 K；在 8 篇各自峰值增幅超过 20% 且对照 $zT_{\max}\ge 1.00$ 的代表性研究中，有 **5/8（62.5%）** 伴随 +46 K 至 +125 K 的显著峰温上移（如 Shin +46 K、Jin +50 K、Tan +50 K、Tong +75 K、Lee +125 K）。
2. **固定室温增益更为温和**：层级 1 各自峰值 $zT_{\max}$ 的几何平均增幅为 **+20.3%**（$n=19$，BCa 95% CI +9.1% 至 +28.2%）；而在 295–305 K 匹配室温下，几何平均增幅为 **+11.8%**（$n=16$，中位 +11.3%，Wilcoxon $P=0.039$；剔除高温偏移极端案例 Qin 2022 的 -48.6% 后为 **+17.8%**，95% $t$-CI +7.7% 至 +28.7%）。
3. **门槛筛选的显著分化**：以保守的 20% 增幅（参考跨实验室测试不确定度量级 [12–14]）与竞争基线 $\ge 1.00$ 为基准，层级 1 合格研究在**各自峰值**上的达标率为 **8/13（61.5%）**，但在**固定室温（295–305 K）**上仅 **1/9（11.1%，仅 C. Li 2020 [5]）** 达标；若基线放宽至 $\ge 0.90$，则有 **5/13（38.5%）** 达标（增加 Shin 2018、Jin 2024、Zhao 2024 与 Kumar 2025，四者室温对照恰在 0.92–0.96 区间）。此外，需要诚实指出：尽管未校正的层级 3 室温均值看似高达 +42.5%，但主要受多因素共变及极低基线异常值（如对照仅 0.17 或 0.36）拉动；在同等单因素且去除极端基线条件下，层级 3（+18.5%）与层级 1（+17.8%）均值并无显著差异（$P=0.91$），说明**省略方向信息的最大风险在于放行极端个案异常，而非系统性抬高每一篇论文的均值**。

![固定室温与峰值增益对比及严格嵌套筛选流程](../07_nc_reconstruction_v3/09_revised_manuscript/figures_v3/Fig1_v3_Endpoints_and_Direction_Bias.png)
*图 1：53 篇同文配对 p 型 BST 研究的定量分布。（a）不同实验严谨度层级下匹配室温（295–305 K）与各自峰值 $zT$ 几何平均增幅及 BCa 95% 置信区间；（b）严格满足集合嵌套关系（$S_{n+1}\subseteq S_n$）的室温主终点与峰值次终点累计筛选曲线；（c）层级 1 研究中峰温漂移 $\Delta T_{\max}$ 与“峰值增幅减去室温增幅”的正相关关系。*

### 6.2 残余热导率降幅的洛伦兹数模型敏感性

针对 51 篇具备室温完整 $(S,\sigma,\kappa_{\mathrm{tot}})$ 数据的配对研究，我们基于统一公式 $\kappa_{\mathrm{res}} = \kappa_{\mathrm{tot}} - L\sigma T$ 在 Candolfi 等 [16] 室温外推非弹性缩放区间 $f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$ 及相关测量误差传播情景下进行了系统复算（图 2）：
- 在全部弹性 SPB 重算显示 $\kappa_{\mathrm{res}}$ 降幅 $\ge 15\%$ 的 28 篇研究中，有 21/28（75.0%）在整个 $f\in[0.70, 1.00]$ 区间保持 $\ge 15\%$ 降幅。
- 然而，一旦聚焦于 **295–305 K 合规的严格同向单因素研究（$N=10$）**，由于其起始 SPB 降幅多集中在 16%–26% 的温和区间（中位 21.0%），且改性往往伴随电导率上升（提高 $\kappa_e$ 权重），当 $f$ 下调至 0.70 时，**6/10（60.0%）** 案例的残余热导率降幅收窄至 7.7%–13.1%；仅有 **4/10（40.0%）**（Li 2020 [5]、Shin 2018 [30]、Park 2026 [47]、Zhao 2024 [9]）在共同缩放、迁移率一致二维非对称域（$|f_{\mathrm{mod}}-f_{\mathrm{ctrl}}|\le 0.15$）与相关误差蒙特卡洛（$P(\text{降幅}\ge 15\%)\ge 0.80$）下全部保持稳健。同时，这 10 篇中有 **7/10（70.0%）** 原文实为未分离双极项的 $\kappa_L + \kappa_{\mathrm{bip}}$。
- 这说明，对于降幅在 15%–25% 边缘的改性体系，仅凭单一 SPB 洛伦兹数扣除 $\kappa_e$ 并不足以确证纯声子散射机制，还需结合载流子迁移率变化方向与低温热导数据共同佐证。

![洛伦兹数敏感性与多口径分层结果](../07_nc_reconstruction_v3/09_revised_manuscript/figures_v3/Fig3_v3_Lorenz_Model_Dependence.png)
*图 2：残余热导率 $\kappa_{\mathrm{res}}=\kappa_{\mathrm{tot}}-L\sigma T$ 降幅的洛伦兹数模型敏感性。（a）8 种不同分母口径下在 $f\in[0.70, 1.00]$ 区间及含测量误差情景 F 中维持 $\ge 15\%$ 降幅的比例；（b）10 篇 295–305 K 合规层级 1 研究的残余热导比值随 $f$ 演化轨迹（橙色虚线 6 篇降幅收窄至 $<15\%$，绿色实线 4 篇保持稳健）；（c）二维非对称 $(f_{\mathrm{ctrl}}, f_{\mathrm{mod}})$ 平面上 10 篇层级 1 研究的通过数分布。*

### 6.3 原始文献数据一致性与证据链完整度反思

逐文回溯原始 PDF 亦暴露出热电领域若干值得重视的共性报告短板：其一，**16/53（30.2%）** 论文在正文、表格与曲线之间存在未能内部消解的数值或归属冲突（若计入可识别的图例/文本错配则达 **22/53 = 41.5%**）；其二，**38/53（71.7%）** 论文未在输运图中报告重复样品误差棒或标准差，且绝大多数缺乏多批次与长时热循环验证；其三，按“单篇同时满足同向、同温、单因素、竞争基线、直接显微证据、洛伦兹模型稳健与重复性”等 8–9 项联合标准评估（禁止跨论文拼接证据），尚无任何一种具体声子散射机制满足完全排除载流子共变的严格独立确证，仅**界面/纳米析出相声子散射**族有两篇无内部冲突研究（Li 2020 [5] 与 Shin 2018 [30]）单篇联合通过前 8 项客观指标。此外，实测 53 篇研究平均每篇测试约 4 个改性剂量（中位 $m=4$），共享同一对照的常规寻优筛选本身就会因回归均值效应产生显著的基线—增益表观负相关（模拟零效应下 $r\approx -0.30$），因此不宜仅依据已发表文献中正结果占多数便草率推断发表偏倚程度。

---

## 7. 挑战与未来展望

综合上述实验进展与定量反思，未来 p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 块体热电材料从实验室高指标迈向规模化工程应用，建议聚焦以下四个务实方向：

1. **以目标应用温区为导向，区分“室温制冷”与“中低温发电”两条设计路线**：面向帕尔帖制冷（250–320 K）应优先保障 300 K 匹配 $zT$ 与高功率因子，避免因过度追求 400 K 峰值而牺牲室温性能；面向废热发电（300–500 K）则应以统一温窗积分的 $zT_{\mathrm{avg}}$ 与器件实测转换效率为核心判据，合理利用双极抑制策略。
2. **推动“同向、实测 $C_p$、模型敏感性与循环稳定性”规范化测试**：建议在层状 BST 块体报道中强制配图说明电学条与热扩散圆片相对压制/生长轴的切割方向，优先采用实测 DSC 比热容并明确区分 $\kappa_L$ 与 $\kappa_L + \kappa_{\mathrm{bip}}$；对温和的热导降幅补充不同洛伦兹数模型敏感性区间，并将多次升温—降温循环及百小时等温退火后的性能保持率纳入标准表征。
3. **打通“材料—界面—器件”一体化强韧化与可靠性设计**：在提升多晶块体抗弯/抗压强度与机械加工良率的同时，需系统评估过量 Te、纳米相及界面修饰层在长期电热载荷下的元素扩散与界面接触电阻演化，防止实验室初始高 $zT$ 在服役中快速衰减。
4. **建设可溯源、方向分离的高质量热电数据库以赋能物理引导机器学习**：现有文献中约四成缺失测量方向、三成存在内部图文瑕疵，直接抓取汇总极易引入噪声与偏差。未来基于单篇同向配对、逐值溯源与物理自洽校验构建的高置信度数据库，结合加权迁移率 $\mu_W$ 与明确温度锚点，方能真正支撑可靠的热电材料信息学预测与逆向设计。

---

## 参考文献

[1] Poudel B, Hao Q, Ma Y, et al. High-thermoelectric performance of nanostructured bismuth antimony telluride bulk alloys. *Science*, 2008, **320**: 634–638. https://doi.org/10.1126/science.1156446

[2] Ma Y, Hao Q, Poudel B, et al. Enhanced thermoelectric figure-of-merit in p-type nanostructured bismuth antimony tellurium alloys made from elemental chunks. *Nano Letters*, 2008, **8**: 2580–2584. https://doi.org/10.1021/nl8009928

[3] Kim S I, Lee K H, Mun H A, et al. Dense dislocation arrays embedded in grain boundaries for high-performance bulk thermoelectrics. *Science*, 2015, **348**: 109–114. https://doi.org/10.1126/science.aaa4166

[4] Deng R, Su X, Hao S, et al. High thermoelectric performance in $\mathrm{Bi}_{0.46}\mathrm{Sb}_{1.54}\mathrm{Te}_3$ nanostructured with ZnTe. *Energy & Environmental Science*, 2018, **11**: 1520–1535. https://doi.org/10.1039/c8ee00290h

[5] Li C, Ma S, Wei P, et al. Magnetism-induced huge enhancement of the room-temperature thermoelectric and cooling performance of p-type BiSbTe alloys. *Energy & Environmental Science*, 2020, **13**: 535–544. https://doi.org/10.1039/c9ee03446c

[6] Zheng G, Su X, Xie H, et al. High thermoelectric performance of p-BiSbTe compounds prepared by ultra-fast thermally induced reaction. *Energy & Environmental Science*, 2017, **10**: 2638–2652. https://doi.org/10.1039/c7ee02677c

[7] Zhou M, Su H, Pei J, et al. Ultrahigh thermoelectricity obtained in classical BiSbTe alloy processed under super-gravity. *Nature Communications*, 2025, **16**: 7645. https://doi.org/10.1038/s41467-025-62611-2

[8] Jin K, Yang Z, Fu L, et al. All-inorganic halide perovskites boost high-ranged figure-of-merit in $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ for thermoelectric cooling and low-grade heat recovery. *ACS Nano*, 2024, **18**: 13924–13938. https://doi.org/10.1021/acsnano.4c03926

[9] Zhao W, Jin K, Xu P, et al. Bismuth telluride supported sub-1 nm polyoxometalate cluster for high-efficiency thermoelectric energy conversion. *Nano Letters*, 2024, **24**: 5361–5370. https://doi.org/10.1021/acs.nanolett.4c01304

[10] Qiu J, Yan Y, Luo T, et al. 3D printing of highly textured bulk thermoelectric materials: mechanically robust BiSbTe alloys with superior performance. *Energy & Environmental Science*, 2019, **12**: 3106–3117. https://doi.org/10.1039/c9ee02044f

[11] Pindel M, Parashchuk T, Ledwiński P, et al. Comparative PECS and LPBF processing of $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$: microstructure, texture, and thermoelectric performance. *ACS Applied Materials & Interfaces*, 2026, **18**: 60680–60693. https://doi.org/10.1021/acsami.6c14017

[12] Borup K A, de Boor J, Wang H, et al. Measuring thermoelectric transport properties of materials. *Energy & Environmental Science*, 2015, **8**: 423–435. https://doi.org/10.1039/c4ee01320d

[13] Alleno E, Bérardan D, Byl C, et al. Invited article: A round robin test of the uncertainty on the measurement of the thermoelectric dimensionless figure of merit of $\mathrm{Co}_{0.97}\mathrm{Ni}_{0.03}\mathrm{Sb}_3$. *Review of Scientific Instruments*, 2015, **86**: 011301. https://doi.org/10.1063/1.4905250

[14] Wang H, Porter W D, Böttner H, et al. Transport properties of bulk thermoelectrics—an international round-robin study, Part I & Part II. *Journal of Electronic Materials*, 2013, **42**: 654–664 (https://doi.org/10.1007/s11664-012-2396-8) & 1073–1084 (https://doi.org/10.1007/s11664-013-2516-0).

[15] Deng R, Su X, Zheng Z, et al. Thermal conductivity in $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_{3+x}$ and the role of dense dislocation arrays at grain boundaries. *Science Advances*, 2018, **4**: eaar5606. https://doi.org/10.1126/sciadv.aar5606

[16] Candolfi C, et al. Hidden in plain heat: anomalous Lorenz number in the thermoelectric alloy $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$. *Nature Communications*, 2025, **16**: 11528. https://doi.org/10.1038/s41467-025-66578-y

[17] Snyder G J, Snyder A H, Wood M, et al. Weighted mobility. *Advanced Materials*, 2020, **32**: e2001537. https://doi.org/10.1002/adma.202001537

[18] Kim H-S, Gibbs Z M, Tang Y, et al. Characterization of Lorenz number with Seebeck coefficient measurement. *APL Materials*, 2015, **3**: 041506. https://doi.org/10.1063/1.4908244

[19] Ma S, Li J, Du D, et al. Modulation of $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ alloy application temperature via optimizing material composition. *Materials*, 2024, **17**: 5751. https://doi.org/10.3390/ma17235751

[20] Cao W, Lyu J, Wang Z, et al. Thermoelectric performance and stability of industrially zone-melted p-type BiSbTe alloys with high Te doping. *ACS Applied Materials & Interfaces*, 2025, **17**: 14301–14311. https://doi.org/10.1021/acsami.5c01688

[21] Liu D, Zhu B, Feng J, et al. High thermoelectric performance of p-type $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_{3+x}$ synthesized by plasma-assisted ball milling. *ACS Applied Materials & Interfaces*, 2022, **14**: 54044–54050. https://doi.org/10.1021/acsami.2c16646

[22] Tanvir A N M, et al. High-performance thermoelectric composites via scalable and low-cost ink processing. *Energy & Environmental Science*, 2024, **17**: 4560–4568. https://doi.org/10.1039/d4ee00866a

[23] Qin H, et al. Nanotwins strengthening high thermoelectric performance bismuth antimony telluride. *Advanced Science*, 2022, **9**: e2200432. https://doi.org/10.1002/advs.202200432

[24] Xie Y-K, Ramki S, Hsu H-P, Lan C-W. High-performance Bi-Sb-Te thermoelectric materials synthesized via melt spinning and spark plasma sintering for energy harvesting applications. *Energy Materials*, 2025, **5**: 500127. https://doi.org/10.20517/energymater.2025.48

[25] Lee C-H, et al. Synergistic optimization of the thermoelectric and mechanical properties of large-size homogeneous $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ bulk samples via carrier engineering for efficient energy harvesting. *ACS Applied Materials & Interfaces*, 2022, **14**: 10394–10406. https://doi.org/10.1021/acsami.1c23736

[26] Qu X, et al. Synergistic suppression of bipolar effect and lattice thermal conductivity leading to high average figure of merit in $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ materials through alloying with $\mathrm{AgSbTe}_2$. *ACS Applied Materials & Interfaces*, 2024, **16**: 62347–62357. https://doi.org/10.1021/acsami.4c12307

[27] Shi F, et al. Improved thermoelectric properties of BiSbTe–$\mathrm{AgBiSe}_2$ alloys by suppressing bipolar excitation. *ACS Applied Energy Materials*, 2021, **4**: 2944–2950. https://doi.org/10.1021/acsaem.1c00388

[28] 钟文龙, 李珺杰, 刘可可, 等. p 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_{3-y}\mathrm{Se}_y$ 基材料低温热电性能. *物理学报*, 2025, **74**(10): 107103. https://doi.org/10.7498/aps.74.20250150

[29] Wei Z, Wang C, Zhang J, et al. Precise regulation of carrier concentration in thermoelectric BiSbTe alloys via magnetic doping. *ACS Applied Materials & Interfaces*, 2020, **12**: 20653–20663. https://doi.org/10.1021/acsami.0c02408

[30] Shin W H, Roh J W, Ryu B, et al. Enhancing thermoelectric performances of bismuth antimony telluride via synergistic combination of multiscale structuring and band alignment by $\mathrm{FeTe}_2$ incorporation. *ACS Applied Materials & Interfaces*, 2018, **10**: 3689–3698. https://doi.org/10.1021/acsami.7b18451

[31] Pakdel A, Guo Q, Nicolosi V, et al. Enhanced thermoelectric performance of Bi–Sb–Te/$\mathrm{Sb}_2\mathrm{O}_3$ nanocomposites by energy filtering effect. *Journal of Materials Chemistry A*, 2018, **6**: 21341–21349. https://doi.org/10.1039/c8ta08238c

[32] Kim H-S, et al. Segregation of $\mathrm{NiTe}_2$ and $\mathrm{NbTe}_2$ in p-type thermoelectric $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ alloys for carrier energy filtering effect by melt spinning. *Applied Sciences*, 2021, **11**: 910. https://doi.org/10.3390/app11030910

[33] Kim D H, et al. Investigation of phase segregation in p-type $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ thermoelectric alloys by in situ melt spinning to determine possible carrier filtering effect. *Materials*, 2021, **14**: 7567. https://doi.org/10.3390/ma14247567

[34] Mansoor A, et al. Introducing atomistic dynamics at van der Waals surfaces for enhancing the thermoelectric performance of layered $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$. *Energy & Environmental Science*, 2025, **18**: 2485–2498. https://doi.org/10.1039/d4ee04930f

[35] Bai F, et al. Electronic topological transition as a route to improve thermoelectric performance in $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$. *Advanced Science*, 2022, **9**: e2105709. https://doi.org/10.1002/advs.202105709

[36] Nguyen P-K, Lee K H, Moon J, et al. Spark erosion: a high production rate method for producing $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ nanoparticles with enhanced thermoelectric performance. *Nanotechnology*, 2012, **23**: 415604. https://doi.org/10.1088/0957-4484/23/41/415604

[37] Shen J-J, Zhu T-J, Zhao X-B, et al. Recrystallization induced in situ nanostructures in bulk bismuth antimony tellurides: a simple top down route and improved thermoelectric properties. *Energy & Environmental Science*, 2010, **3**: 1519–1523. https://doi.org/10.1039/c0ee00012d

[38] Shen J J, Zhang S N, Yang S H, et al. Improved thermoelectric performance of p-type bismuth antimony telluride bulk alloys prepared by hot forging. *Journal of Electronic Materials*, 2011, **40**: 1095–1099. https://doi.org/10.1007/s11664-011-1549-5

[39] Dharmaiah P, Kim D-H, Kwon J-G, et al. Optimization of mixed grain size structure for enhancement of thermoelectric figure of merit in p-type BiSbTe-based alloys. *Journal of Materials Science*, 2022, **57**: 18131–18141. https://doi.org/10.1007/s10853-022-07532-x

[40] Keshavarz M K, Vasilevskiy D, Masut R A, et al. p-Type bismuth telluride-based composite thermoelectric materials produced by mechanical alloying and hot extrusion. *Journal of Electronic Materials*, 2013, **42**: 1429–1435. https://doi.org/10.1007/s11664-012-2284-2

[41] Tan X Y, Dong J, Liu J, et al. Synergistic combination of $\mathrm{Sb}_2\mathrm{Si}_2\mathrm{Te}_6$ additives for enhanced average ZT and single-leg device efficiency of $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$-based composites. *Advanced Science*, 2024, **11**: 2400870. https://doi.org/10.1002/advs.202400870

[42] Liu S, Liu W-D, Lyu W, et al. Alignment of edge dislocations – the reason lying behind composition inhomogeneity induced low thermal conductivity. *Nature Communications*, 2025, **16**: 9775. https://doi.org/10.1038/s41467-025-64749-5

[43] Fortulan R L V, Li S, Reece M J, et al. Enhanced thermoelectric performance of p-type BiSbTe through incorporation of magnetic CrSb. *Applied Physics Letters*, 2024, **125**: 203903. https://doi.org/10.1063/5.0235499

[44] Zhu J, et al. Engineering the thermoelectric and magnetocaloric performance of $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$–$\mathrm{Cr}_5\mathrm{Te}_6$ composites. *ACS Applied Energy Materials*, 2025, **8**: 4759–4766. https://doi.org/10.1021/acsaem.5c00443

[45] Tong Y, Huang W, Tan X, et al. Enhanced thermoelectric properties of p-type $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$-$\mathrm{Cu}_8\mathrm{GeSe}_6$ composite materials. *ACS Applied Materials & Interfaces*, 2022, **14**: 55780–55786. https://doi.org/10.1021/acsami.2c17532

[46] Kumar A, Thoravat S, Yun J H, et al. Improved thermoelectric performance by grain connectivity in bismuth antimony telluride composite with metallic high-entropy alloy nanoparticles. *Energy Materials*, 2025, **5**: 500109. https://doi.org/10.20517/energymater.2025.22

[47] Park J, Ye S W, Kim J R, et al. Enhancing thermoelectric properties of $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ by embedding $\mathrm{SiO}_2$ nanoparticles. *ACS Applied Energy Materials*, 2026, **9**: 2288–2295. https://doi.org/10.1021/acsaem.5c03890

[48] Li S, et al. Construct amorphous polymer interface to enhance the thermoelectric performance of commercial $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ materials. *ACS Applied Materials & Interfaces*, 2024, **16**: 3586–3592. https://doi.org/10.1021/acsami.3c17859

[49] Ma T, Xu P, Yang H, et al. Amorphous framework doping of $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ thermoelectrics via Prussian blue-derived phases. *Nano Research*, 2026, **20**: 94909109. https://doi.org/10.26599/nr.2026.94909109

[50] Cheng Y, et al. Enhancement of thermoelectric performance in $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ particulate composites including ferroelectric $\mathrm{BaTiO}_3$ nanodots. *ACS Applied Materials & Interfaces*, 2022, **14**: 37204–37212. https://doi.org/10.1021/acsami.2c10424

[51] Zhu B, et al. Enhanced thermoelectric performance in $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$/SiC composites prepared by low-temperature liquid phase sintering. *Journal of Materials Chemistry A*, 2023, **11**: 8912–8921. https://doi.org/10.1039/d2ta09850d

[52] Song K, Xu G, Tanvir A N M, et al. Machine learning-assisted 3D printing of thermoelectric materials of ultrahigh performances at room temperature. *Journal of Materials Chemistry A*, 2024, **12**: 21243–21251. https://doi.org/10.1039/d4ta03062a

[53] Bhatt R, Kumar R, Bhatt P, et al. Strategic control of excess tellurium to achieve high figure-of-merit in Te-rich $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$. *Materials for Renewable and Sustainable Energy*, 2025, **14**: 19. https://doi.org/10.1007/s40243-024-00293-4
