# P 型 $\mathrm{Bi}_x\mathrm{Sb}_{2-x}\mathrm{Te}_3$ 热电材料核心研究问题清单（Research Questions）

本清单将传统文献评述问题转化为**可由三级数据库（Paper–Sample–Measurement）定量检验的科学问题**，用于在数据复核后系统识别研究空白与方法学偏差。

---

## A. 材料输运物理与性能极限（Transport Physics & Performance Limits）

- **RQ1（载流子浓度与能带工程解耦）**：在 300 K 附近，不同掺杂/共掺杂策略（如 Ag, Cu, Cd, In, Ga, Sn, Ge, Se, Mn）相对于单抛物线带（SPB）Pisarenko 参考曲线，哪些元素真正实现了有效质量 $m^*$ 提升或加权迁移率 $\mu_W$ 增益，哪些仅是将反位缺陷主导的过量空穴浓度 $p$ 回调至最优区间（约 $1\text{--}3 \times 10^{19}\text{ cm}^{-3}$）？
- **RQ2（双极效应抑制与平均 $ZT_{\mathrm{avg}}$ 瓶颈）**：2021–2026 年报道的高峰值 $ZT_{\max}$ 材料中，有多少在 300–500 K 温区的平均 $ZT_{\mathrm{avg}}$ 也同步提升？哪些策略能有效延后双极热导 $\kappa_b$ 的起跳温度而不牺牲室温功率因子 $PF_{300\mathrm{K}}$？
- **RQ3（晶格热导率下限与迁移率代价）**：致密位错阵列、原位纳米析出相与外加复合第二相在降低 $\kappa_L$ 至 $< 0.5\text{ W/(m}\cdot\text{K)}$ 时，对载流子迁移率 $\mu$（或 $\mu / \kappa_L$ 质量因子）的衰减规律是否存在可量化的临界特征尺度？

## B. 形态差异与各向异性方法学审计（Form Separation & Anisotropy Audit）

- **RQ4（各向异性方向报告缺失与伪高 $ZT$ 风险）**：在 2021–2026 年块体和复合 BST 文献中，有多大比例未明确报告 `test_direction`（`isotropic_or_unspecified`）？在明确报告方向的文献中，`perpendicular_to_press`（面内高迁移率方向）与 `parallel_to_press`（沿压制方向）的 $PF$、$\kappa_{\mathrm{tot}}$ 及 $ZT$ 系统差异幅度是多少？
- **RQ5（物理自洽偏差审计）**：利用 `physics_check.py` 对已复核的 $S$、$\sigma$、$PF$、$\kappa$、$ZT$ 进行交叉校验时，因图谱数字化误差、单位混淆（$\mu\mathrm{W/(cm\cdot K^2)}$ vs. $\mathrm{mW/(m\cdot K^2)}$）或跨方向混算导致的自洽偏差占比如何？
- **RQ6（块体 vs. 薄膜 vs. 复合材料的性能鸿沟）**：在严格分离 `bulk`、`thin_film`、`composite` 三大类后，薄膜体系在功率因子 $PF$ 已接近块体的前提下，其面内/面外热导率表征缺失率有多高？制约薄膜从“高 $PF$”迈向“可信高 $ZT$”的关键测量瓶颈是什么？

## C. 工艺-微结构-力学性能协同（Processing–Microstructure–Mechanics Synergy）

- **RQ7（热电与力学性能的 Pareto 前沿）**：在块体和复合材料中，晶粒细化、液相烧结与第二相弥散强化能否突破传统区熔（ZM）晶体的低力学强度瓶颈？在 $ZT_{\max}$ / $ZT_{300\mathrm{K}}$ vs. 维氏硬度 $H_v$、抗压/抗弯强度 $\sigma_c/\sigma_f$、断裂韧性 $K_{IC}$ 的 Pareto 前沿上，当前处于支配地位的工艺路线与微观结构特征是什么？
- **RQ8（工艺可重复性与宽窗口敏感度）**：对于“过量 Te 液相挤出”“熔体旋甩 + SPS”等标志性工艺，烧结温度、压力、过量 Te 比例的微小波动对反位缺陷浓度和最终 $ZT$ 的离散度影响有多大？

## D. 数据完备度与研究空白识别（Data Completeness & Research Gaps）

- **RQ9（表征维度缺失地图）**：在已收录文献中，同时报告完整电热输运参数（$S, \sigma, \kappa_{\mathrm{tot}}, \kappa_L, ZT$）、Hall 载流子参数（$p, \mu$）、织构定量参数（Lotgering 因子 $f$）与力学性能（$H_v, \sigma_c, K_{IC}$）的文献占比是否极低？哪些关键组合构成最突出的实验数据空白？
- **RQ10（从材料数据库到未来建模的前置条件）**：在开展任何数据驱动统计或机器学习建模前，按 `material_form × test_direction × temperature` 分层后，具备完整且经人工复核的样本量是否达到统计稳健门槛？（第一阶段明确仅建立基础设施与证据积累，不提前做预测建模。）
