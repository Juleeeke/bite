# Phase 3: 输运物理重构与洛伦兹数模型敏感性评估报告（v3）

> **配套核验与数据文件**：
> - [candolfi_2025_forensic_reading.md](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/04_transport_physics_reassessment/candolfi_2025_forensic_reading.md)（Candolfi 2025 逐页精读）
> - [lorenz_per_pair_summary.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/04_transport_physics_reassessment/lorenz_per_pair_summary.csv)（51 篇完整输运配对 6 情景逐对评估）
> - [lorenz_denominators_summary.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/04_transport_physics_reassessment/lorenz_denominators_summary.csv)（8 组显式分母分层汇总）
> - [lorenz_scenario_C_uniform_L.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/04_transport_physics_reassessment/lorenz_scenario_C_uniform_L.csv)、[lorenz_scenario_D_common_f.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/04_transport_physics_reassessment/lorenz_scenario_D_common_f.csv)、[lorenz_scenario_E_asym_2d.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/04_transport_physics_reassessment/lorenz_scenario_E_asym_2d.csv)

---

## 一、物理量重定义与 Candolfi 2025 基准纠偏

1. **残余热导率重定义**：全文统一使用 $\kappa_{\mathrm{residual}} = \kappa_{\mathrm{tot}} - L\sigma T$，严格区分原文物理量标签（`kappa_L` vs `kappa_L_plus_kappa_bip` vs `not_reported`）。在全部 51 篇具备室温完整 $(S,\sigma,\kappa_{\mathrm{tot}})$ 的配对研究中，**19 篇明确标注或包含双极项 $\kappa_L + \kappa_{\mathrm{bip}}$**；即使在 RT 合规的 Tier 1 SPB $\ge 15\%$ 子集（$N=10$）中，也有 **7/10（70%）** 原文实为 $\kappa_L + \kappa_{\mathrm{bip}}$（仅 `P001, P202, P211` 标为 $\kappa_L$，且 `P001` 高温仍显双极上翘）。
2. **撤销 `14T_direct` 与 `f = 0.7419` 伪精确常数**：如 [candolfi_2025_forensic_reading.md](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/04_transport_physics_reassessment/candolfi_2025_forensic_reading.md) 证实，Candolfi 2025（`10.1038/s41467-025-66578-y`）的 14 T 高场直接分离仅覆盖 `10–70 K`（MS）与 `10–120 K`（Ref）；300 K 处的 $L$ 源自 Debye–Callaway 晶格热导外推，存在宽区间不确定度（Ref 约 `1.1–1.5`，MS 约 `1.2–1.7` $\times 10^{-8}\;\mathrm{V^2\,K^{-2}}$），对应缩放因子区间 $f \in [0.70, 1.00]$ 而非四位小数常数 `0.7419`。
3. **非弹性偏离的迁移率方向性（情景 E 物理约束）**：Candolfi 2025 Fig. 4a 直接表明，缺陷更多、迁移率更低的 MS 样品在室温具有**更高**（更接近弹性 SPB 极限）的 $L$（$1.40$ vs Ref $1.30 \times 10^{-8}$），因为非弹性散射偏离在弹性缺陷散射主导时被削弱。从代数结构 $\kappa_{\mathrm{res}} = \kappa_{\mathrm{tot}} - f L_{\mathrm{SPB}}\sigma T$ 可见：（i）在**共同非弹性缩放（$f_{\mathrm{mod}}=f_{\mathrm{ctrl}}<1$）**下，凡改性提升了电导率 $\sigma_{\mathrm{mod}} > \sigma_{\mathrm{ctrl}}$ 的样品，电子项权重更大，下调 $f$ 会显著*收窄*表观 $\kappa_{\mathrm{res}}$ 降幅（使 RT 合规 Tier 1 从 10/10 降至 **4/10**）；（ii）在**迁移率一致非对称域（$\mu_{\mathrm{mod}} \le \mu_{\mathrm{ctrl}} \Rightarrow f_{\mathrm{mod}} > f_{\mathrm{ctrl}}$）**下，改性端扣除的相对电子热导更多，反而*放大*表观 $\kappa_{\mathrm{res}}$ 降幅（达 8–10/10）；（iii）在**反迁移率极端域（$f_{\mathrm{mod}} < f_{\mathrm{ctrl}}$）**下，通过率则骤降至 1–4/10。因此，绝不能将二维四角视为等可能实验情景，必须依据样品迁移率变化方向解释非对称边界。

---

## 二、七组分母分层结果（纠正 v2.0 “22/30” 混算）

| 分母集合（明确区分来源与方向质量） | $N$ | $f=0.75$ 仍降 $\ge 15\%$ | 全区间 $f\in[0.70,1.00]$ 仍降 $\ge 15\%$ | 情景 F $P\ge 0.80$（综合高置信） | 共同 $f$ 符号翻转数 | 原文实为 $\kappa_L+\kappa_{\mathrm{bip}}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `D1` 全部完整输运配对 | 51 | 22（43.1%） | 21（41.2%） | 20（19） | 15 | 19 |
| `D2` 原文明确宣称 $\kappa_L$ 下降 | 38 | 21（55.3%） | 20（52.6%） | 19（18） | 5 | 18 |
| `D3` 原文报告 $\kappa_L$ 降幅 $\ge 15\%$ | 24 | 18（75.0%） | 17（70.8%） | 16（16） | 0 | 14 |
| `D4` 独立 SPB 重算 $\kappa_{\mathrm{res}}$ 降幅 $\ge 15\%$ | **28** | **22（78.6%）** | **21（75.0%）** | 20（19） | 0 | 14 |
| `D5` SPB $\ge 15\%$ 且严格同向（Tier 1+2） | **17** | **11（64.7%）** | **10（58.8%）** | 10（10） | 0 | 10 |
| `D6` SPB $\ge 15\%$ 且 Tier 1 单因素同向 | **11** | **5（45.5%）** | **4（36.4%）** | 4（4） | 0 | 8 |
| **`D7` SPB $\ge 15\%$ 且 Tier 1 + 295–305 K 合规** | **10** | **4（40.0%）** | **4（40.0%）** | **4（4，40.0%）** | **0** | **7（70.0%）** |
| `D8` SPB $\ge 15\%$ 且方向未报告（Tier 3） | **11** | **11（100.0%）** | **11（100.0%）** | 10（9） | 0 | 4 |

> **核心发现（经红队修复 $\mu_H$ 与 $|f_m-f_c|\le 0.15$ 边界校验后终审）**：
> - 在严格同向、单因素且室温（295–305 K）合规的 **10 篇 Tier 1 研究（`D7`）** 中，**`6/10`（60.0%）** 的温和 SPB 降幅（16.1%–25.7%，中位 21.0%）在 $f\in[0.70, 1.00]$ 区间内退化至仅 `7.7%–13.1%`（`P007, P179, P202, P205, P211, P250`）；**恰好 `4/10`（40.0%）**（`P001, P051, P129, P214`）在情景 D、修正后的情景 E 迁移率物理域以及情景 F（$P(\text{drop}\ge 15\%)\ge 0.80$）下全部稳健（其中 `P129` 依赖图注方向且基线偏弱 $zT_{\mathrm{RT}}=0.78$，`P214` 缺正文 $C_p/L$）；且 **7/10（70%）** 残余项包含双极热导。
> - **混杂拆解**：Tier 2 同向多因素组同样为 `6/6（100%）`，而同类单因素室温 Tier 3 仅 `4/4`（去 P222 为 `3/3`, Fisher $P=0.192$ 不显著），故 `40%` vs `100%` 的差异主要由单因素温和降幅与多因素大跨度降幅决定，不能单纯归因于方向披露。
> - 在全库 51 篇中，`P176`（Bhatt 2025）出现物理不可容许负残余热导（$L_{\mathrm{SPB}}\sigma T > \kappa_{\mathrm{tot}}$，即 Wiedemann–Franz 违背）。
