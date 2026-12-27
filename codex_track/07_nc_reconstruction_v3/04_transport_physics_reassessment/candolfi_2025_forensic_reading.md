# Candolfi et al. (2025) 原始论文输运物理精读与核验备忘录

> **文献**：Christophe Candolfi, Bartłomiej Wiendlocha, Viktoriia Ohorodniichuk, Petr Levinský, Sylvie Migot, Gwladys Steciuk, Ilayda Terzi, Arthur Wieder, Anne Dauscher, Soufiane El Oualid & Bertrand Lenoir, *"Hidden in plain heat: anomalous Lorenz number in the thermoelectric alloy $\mathrm{Bi_{0.4}Sb_{1.6}Te_3}$"*, *Nature Communications* **16**, 11528 (2025), DOI: `10.1038/s41467-025-66578-y`.  
> **本地核验文件**：`data/raw/pdfs/BST_2025_10.1038_s41467-025-66578-y.pdf`（12 页正式开放获取出版版）。

---

## 一、六项核心物理事实逐页核查（Phase 3.1）

| 核查项目 | 原文准确页码与图号 | 逐字/定量事实 | v2.0 稿件中的错误表述 |
| :--- | :--- | :--- | :--- |
| **1. 14 T 高场直接分离的实际实验温度范围** | p. 2 右栏下段、p. 3 左栏、p. 4 Fig. 2–3、p. 10 Methods | 横向磁场 $B \le 14\ \mathrm{T}$ 压制 $\kappa_e$ 需满足高场条件 $\mu B > 1$（即 $\mu > 1/14\ \mathrm{T} \approx 714\ \mathrm{cm^2 V^{-1} s^{-1}}$）。实际测试仅在低温执行：**MS 样品 10–70 K**，**Ref 样品 10–120 K**（Methods p. 10 概述为 10–100 K）。 | 将 300 K 数据标为 `14T_direct`（直接高场实测）。 |
| **2. MS 与 Ref 样品各自的实验有效适用范围** | p. 3 左栏、p. 4 左栏、p. 6 右栏 | **Ref 样品**：至 ~100 K 仍满足高场线性外推；120 K 处 $\mu_H \approx 754\ \mathrm{cm^2 V^{-1} s^{-1}}$ 处于边界，$\kappa_L$ 已被高估、$L$ 被低估（Debye–Callaway 拟合仅取 $\le 100\ \mathrm{K}$）。**MS 样品**：70 K 处 $\mu_H \approx 660\ \mathrm{cm^2 V^{-1} s^{-1}}$ 已**低于** $714\ \mathrm{cm^2 V^{-1} s^{-1}}$ 高场阈值，60–70 K 点均偏高；作者因此给出两组 Debye–Callaway 边界拟合（全部点 $\le 70\ \mathrm{K}$ vs 仅取 $\le 40\ \mathrm{K}$）。 | 未区分两样品高场有效上限（100 K vs 40–70 K），误以为 300 K 具有同等实验约束。 |
| **3. Debye–Callaway 模型的拟合与室温外推** | p. 4 左栏、Fig. 2a–b 黑线、p. 5 | 用低温 14 T 分离点拟合 Debye–Callaway 模型并**外推至 300 K**：Ref 样（$\le 100\ \mathrm{K}$ 拟合）外推 $\kappa_L(300\ \mathrm{K}) \sim 0.9\ \mathrm{W m^{-1} K^{-1}}$（图 2a 读数 ~0.93）；MS 样全点拟合得 $\sim 1.0\ \mathrm{W m^{-1} K^{-1}}$，剔除 60–70 K 点（$\le 40\ \mathrm{K}$ 拟合，点划线）得 $\sim 0.8\ \mathrm{W m^{-1} K^{-1}}$。作者给出两样品 300 K 外推范围均为 **`~0.8–1.0 W m⁻¹ K⁻¹`**。 | 隐藏外推过程，将外推区间当成单一精确实验值。 |
| **4. 室温洛伦兹数 $L(300\ \mathrm{K})$ 的估算范围** | p. 5 Fig. 4a、p. 8 右栏中段 | 结合外推的 $\kappa_L(300\ \mathrm{K}) \sim 0.8\text{–}1.0\ \mathrm{W m^{-1} K^{-1}}$ 以及两样品在 300 K 实测总热导均为 **$\kappa_{\mathrm{tot}} = 1.5\ \mathrm{W m^{-1} K^{-1}}$**，反推出 300 K 洛伦兹数区间：**Ref 为 `~1.1–1.5 × 10⁻⁸ V² K⁻²`**（Fig. 4a 红点 `1.30 ± 0.20`），**MS 为 `~1.2–1.7 × 10⁻⁸ V² K⁻²`**（Fig. 4a 蓝方点 `1.40 ± 0.20`）。此外，无参非弹性散射理论模型（$C_{e\text{-}e} + C_{e\text{-opt ph}}$，p. 6）预测 300 K $L \approx 1.26$（Ref）与 $1.23$（MS）$\times 10^{-8}\ \mathrm{V^2 K^{-2}}$。 | 把宽外推区间压缩为单一四位小数校准常数 $f = 0.7419$，并错录 MS 总热导为 `1.35`（实测为 `1.50`）。 |
| **5. $L \approx 1.25 \times 10^{-8}\ \mathrm{V^2 K^{-2}}$ 的真实来源** | p. 8 右栏下段（引 Ref. 61 Wang et al. *J. Appl. Phys.* 2018） | 原文明确写出：*"For $\alpha = 160\ \mathrm{\mu V K^{-1}}$ measured in the Ref and MS samples at 300 K, these calculations [Landauer approach, Ref. 61] predict $L \sim 1.25 \times 10^{-8}\ \mathrm{V^2 K^{-2}}$, in agreement with our experimental findings and with the model..."*。因此 `1.25 × 10⁻⁸` 是 **Landauer 理论计算值**，不是 14 T 直接测量值！ | 将 `1.25 × 10⁻⁸` 描述为 14 T 实验直测基准值。 |
| **6. 实测 Seebeck 系数与计算 Seebeck 系数** | p. 3 Fig. 1b、p. 8 右栏、p. 10 Methods | **实测值**：p. 8 明确写出两样品 300 K 实测 $\alpha \approx \mathbf{160\ \mathrm{\mu V K^{-1}}}$；450-dpi 数字化 Fig. 1b（294 K）得 **Ref = `160.1 μV K⁻¹`**、**MS = `157.7 μV K⁻¹`**（两曲线从 5 K 至 294 K 几乎重合）。**理论计算值**：Methods p. 10 用 WIEN2k + BoltzTraP（恒定弛豫时间近似）对**二元 $\mathrm{Sb_2Te_3}$** 计算的平均 300 K 热电势为 **`166 μV K⁻¹`**（$p=3.9\times 10^{19}\ \mathrm{cm^{-3}}$）和 **`153 μV K⁻¹`**（$p=4.7\times 10^{19}\ \mathrm{cm^{-3}}$）。 | 将 DFT 计算的 `166` 和 `153` 错当成实测值录入数据库，并据此算出 $L_{\mathrm{SPB}}(166) = 1.6849 \Rightarrow f = 1.25/1.6849 = 0.7419$！ |

---

## 二、对 v3 输运物理重构的直接约束

1. **彻底撤销 `14T_direct` 标签**：Candolfi 2025 在 300 K 处属于 `14T_lowT_DebyeCallaway_extrap_300K`（低温高场实验 + 德拜–卡拉威外推 + 非弹性理论模型支持）。
2. **禁止使用四位小数常数 `f = 0.7419`**：若以实测 $\alpha \approx 160\ \mathrm{\mu V K^{-1}}$ 对应 $L_{\mathrm{SPB}}(160) = 1.701\times 10^{-8}\ \mathrm{V^2 K^{-2}}$，Candolfi 外推估算区间 $L_{\mathrm{Ref}} \in [1.1, 1.5]$、$L_{\mathrm{MS}} \in [1.2, 1.7]\times 10^{-8}$ 对应的有效缩放系数本身就横跨 **$f \in [0.65, 1.00]$**（中位估计约 $f \approx 0.75\text{–}0.82$），且 Candolfi p. 9 明确强调 $L(T)/L_0 = [1 + a\mu(T)T + b\mu(T)T^2 + c]^{-1}$ **强依赖载流子迁移率 $\mu(T)$ 与费米面拓扑（非普适，material- and sample-dependent）**！
3. **样品间 $f$ 差异的物理意义**：因为 $C_{e\text{-}e} \propto \mu(T)T^2$ 且 $C_{e\text{-opt ph}} \propto \mu(T)T$，**高迁移率样品的非弹性偏离更强（$f$ 更低），低迁移率/高缺陷纳米结构样品的非弹性偏离更弱（$f$ 更高、更接近弹性 SPB）**！在 Candolfi 2025 Fig. 4a 中正是如此：Ref（$\mu_H = 230$）在 300 K 外推点为 `1.30`，而 MS（$\mu_H = 175$）为 `1.40`！这意味着**当改性使迁移率大幅下降（$\mu_{\mathrm{mod}} < \mu_{\mathrm{ctrl}}$）时，物理上倾向于 $f_{\mathrm{mod}} \ge f_{\mathrm{ctrl}}$（而非 $f_{\mathrm{mod}} = f_{\mathrm{ctrl}}$）**——而这在数学上反而会**压低** $\kappa_{\mathrm{res,mod}}$ 相对 $\kappa_{\mathrm{res,ctrl}}$ 的比值（但在相反情况 $\mu_{\mathrm{mod}} > \mu_{\mathrm{ctrl}}$ 或载流子浓度剧增时会放大误差）。因此 Phase 3.2 必须显式区分共同缩放假设的物理合理区间与非物理极端组合！
4. **Candolfi 2025 主文无 $zT$ 报告**：正文 12 页中未展示 $zT(T)$ 图表（仅 p. 6 提及见 Supplementary Fig. 1，本地未存档）。v2.0 数据库中的 `0.83 -> 0.71` 系利用错误的 DFT `S = 166/153` 与错误的 `κ_MS = 1.35` 反算而成；若由 Fig. 1a–b 与 Fig. 2a–b 实测 294 K 数据独立重算，得 Ref `zT_294K = 0.760`、MS `zT_294K = 0.662`（`-12.9%`），严格标记为 `independently_recalculated`，且 `zT_max` 严格保留为 `not_reported`！
