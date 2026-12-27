# Gemini 精读卡片（Batch 2B-1）：热电–力学 Pareto 与双极抑制核心（6 篇 2021–2024）

> **核心议题**：聚焦如何同步拉高 **300–500 K 平均 $ZT_{\mathrm{avg}}$**、突破 **抗解理力学强度瓶颈** 并落地 **高效率器件实测**（直接支撑 Section 3.3、Section 4.2、Section 7.1 及 Fig. 5 / Fig. 10）。

---

## 1. Jin et al. (*ACS Nano* 2024, `10.1021/acsnano.4c03926`, `id=202`) — 全无机卤化物钙钛矿 $\mathrm{CsPbI}_3$ 复合
- **方向透明度（p. 5）**：正文数据全部明确沿**平行烧结方向（$\parallel P$）**测量，并将垂直方向数据完整放入 SI（Figures S5–S9），符合正交方向透明规范。
- **核心性能（p. 1, p. 3, p. 8–9）**：
  - 0.50 mol% $\mathrm{CsPbI}_3/\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$：宽温区 350–450 K 维持 $ZT_{\max} = 1.50$，**298–523 K 平均 $ZT_{\mathrm{avg}} = 1.40$**（$ZT_{\mathrm{avg}}/ZT_{\max} = 0.93$，双极起跳温度延后 25–75 K）；
  - 声速下降 4.7%，$\mathrm{CsPbI}_3$ 相变诱发高密度晶界刃型位错阵列并保持载流子迁移率基本不降；维氏硬度与均匀性较纯 BST 明显增强；
  - 器件实测：与商用 n-型 BTS 组配 TEC 取得 $\Delta T_{\max} = 64\text{ K}$ ($T_h=298\text{ K}$) 与 $81\text{ K}$ ($T_h=347\text{ K}$)；与 $\mathrm{Mg}_3\mathrm{Sb}_{0.8}\mathrm{Bi}_{1.2}$ 组配 2 对 TEG 在 $\Delta T = 225\text{ K}$ 实测效率 **$\eta = 7.3\%$**。

## 2. Sub-1 nm POM Cluster Composite (*Nano Letters* 2024, `10.1021/acs.nanolett.4c01304`, `id=214`) — 亚纳米多酸团簇界面突破
- **方向透明度（p. 4）**：明确区分平行加压方向（正文 Figs. 3–4）与垂直加压方向（Figure S19）。
- **核心性能与物理机制（p. 1–2, p. 5, p. 7）**：
  - 仅 0.1 mol% Keggin 型磷钨酸团簇（PW, <1 nm）掺入 $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$：348 K $ZT_{\max} = 1.46$（较纯基体 1.01 暴增 **+45%**），**298–473 K $ZT_{\mathrm{avg}} = 1.28$**（保留率 0.88）；323 K 总热导从 0.94 降至 0.73 W/(m·K)；
  - **尺度解耦机制**：<1 nm 团簇尺度小于电子平均自由程却匹配声子平均自由程，且电子由 PW 供体自发注入基体精准回调空穴浓度；组装模块在 $\Delta T = 222\text{ K}$ 实测效率 **$\eta = 6.0\%$**（理论估算 8.8%）。

## 3. Large-Size Homogeneous WA-SPS BST-Cu (*ACS AMI* 2022, `10.1021/acsami.1c23736`, `id=248`) — 四维完备大尺寸工程标杆
- **工艺与尺寸（p. 2）**：520 g 粉体、$\varnothing 50\text{ mm}$ 大尺寸石墨模具 WA-SPS（743 K 等离子热处理 + 653 K / 40 MPa 烧结）；全样品明确沿 **$\parallel P$** 测量，且大块体不同部位 $PF$ 均匀性控制在 $\pm 5\%$ 以内（p. 7）。
- **核心性能（p. 1, p. 7–9）**：
  - Cu 掺杂（BSTCu0.05）将双极热导抑制 **73%**，425 K 达 $ZT_{\max} = 1.31$，**300–500 K $ZT_{\mathrm{avg}} = 1.24$**（保留率高达 **0.95**！）；
  - 完整三项力学实测：抗压强度 **102 MPa**、抗弯强度 **45 MPa**（纯 BST 49 MPa）、维氏硬度 **61 Hv**（~0.60 GPa，纯 BST 65 Hv）；
  - 器件实测：与商用 BTS 组装模组实现 −19.4 °C 制冷并在 $\Delta T \approx 200\text{ K}$ 输出 **6.91 W**。

## 4. Qu et al. (*ACS AMI* 2024, `10.1021/acsami.4c12307`, `id=211`) — $\mathrm{AgSbTe}_2$ 合金化双极与 $\kappa_L$ 协同抑制
- **方向透明度（p. 3）**：明确声明电学（$3\times 3\times 11\text{ mm}^3$）与热学（$6\times 6\times 1\text{ mm}^3$）均严格在**垂直加压方向（$\perp P$）**测量。
- **核心性能（p. 1–2）**：$\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3 - 0.15\text{ wt\% }\mathrm{AgSbTe}_2$（BM-SPS 733 K / 50 MPa / 5 min）将空穴浓度调至 $3.75\times 10^{19}\text{ cm}^{-3}$ 有效推迟双极激起，393 K $ZT_{\max} = 1.35$（较商业对照 +20.5%），**303–483 K $ZT_{\mathrm{avg}} = 1.25$**（+27.6%，保留率 **0.93**）。

## 5. BST–$\mathrm{AgBiSe}_2$ (*ACS Appl. Energy Mater.* 2021, `10.1021/acsaem.1c00388`, `id=278`) — 维氏硬度跃升 + 双极抑制
- **核心性能（p. 1–2, p. 4–5）**：热压 $\mathrm{Bi}_{0.48}\mathrm{Sb}_{1.52}\mathrm{Te}_3 - 0.3\text{ wt\% }\mathrm{AgBiSe}_2$ 取得 $ZT_{\max} = 1.10$（375 K）、**300–500 K $ZT_{\mathrm{avg}} = 0.94$**（较纯热压基体提升 +57%），同时**维氏硬度跃升至 $0.75 \pm 0.05\text{ GPa}$**（较商业 ZM 0.50 GPa 提高 +42%，较纯热压 0.55 GPa 提高 +36%），归因于 $\mathrm{Ag}^+$ 层间键合与位错钉扎。

## 6. Amorphous Polymer Interface on Commercial BST (*ACS AMI* 2024, `10.1021/acsami.3c17859`, `id=218`) — 低成本商业粉体非晶界面改性
- **核心性能（p. 1, p. 4–6）**：在商业 $\mathrm{Bi}_{0.5}\mathrm{Sb}_{1.5}\mathrm{Te}_3$ 晶界引入 PEEK 非晶聚合物界面层（API），2.0% PI 即可将 $\kappa_L$ 压至 0.45 W/(m·K)；最优 BST/PEEK 在 350 K 达 $ZT_{\max} = 1.20$，**300–523 K $ZT_{\mathrm{avg}} = 1.03$**，且维氏硬度提升约 **20%**（并给出三次循环测试重复性验证）。
- **计量提醒**：未明确报告烧结体测试方向，在 Fig. 5 中以空心符号标示。
