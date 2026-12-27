# Phase 1: 外部独立审稿意见逐条裁决报告（`01_external_review_adjudication.md`）

> **裁决基准日期**：2026-12-24  
> **评阅对象（冻结基线）**：`gemini_track/06_nc_audit_article/`（v2.0 英文投稿稿、中文伴随稿、补充材料、投稿信、Round-2 回复及脚本/数据）  
> **外部审稿依据**：`review_gemini_v2/审稿意见.md` 及 `review_gemini_v2/recheck.py`  
> **配套结构化追踪表**：[01_issue_tracker.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/01_issue_tracker.csv)

---

## 一、裁决总览与独立核验方法

本裁决不依赖 v2.0 历史笔记、JSON 汇总或前一轮回复信，而是通过以下四重独立证据逐条核查外部审稿意见中的全部 **18 项具体质疑（`EXT-01` 至 `EXT-18`）**：
1. **原始 PDF 逐页文本与高分辨率（450–500 dpi）图表核验**：直接检查本地 `data/raw/pdfs/` 原始文献，并对 5 篇核心争议文献（Candolfi 2025、Tong 2022、Qin 2022、Zhou 2025、Lee 2022）编写带诊断十字线叠加层的像素刻度校准数字化脚本（[digitize_priority_papers.py](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/02_primary_source_verification/digitize_priority_papers.py)）。
2. **独立复算**：运行 `recheck.py` 并在独立脚本中验证每一项统计检验、嵌套集合运算、共享对照解析概率 $1/(m+1)$ 及等方差 HKSJ 代数恒等式。
3. **代码与版本历史取证**：逐行检查 `run_full_nc_audit.py`、`curve_digitization_pilot.py`、`data/interim/retrieval_summary.json`、`data/processed/papers.csv`、`data/raw/pdfs/` 及 `git log`。
4. **全量 68 篇参考文献 Crossref / OpenAlex / 本地 PDF 逐条核对**（[references_68_full_verified.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/06_prisma_and_reference_audit/references_68_full_verified.csv)）。

### 裁决统计汇总

| 裁决类别（Verdict） | 数量 | 编号清单 | 说明 |
| :--- | :---: | :--- | :--- |
| **`CONFIRMED`** | **18 / 18** | `EXT-01`–`EXT-18` | 外部审稿人的全部 18 项核心质疑均被原始 PDF、代码取证与独立复算**完全证实**（其中 `EXT-06` 对本地 arXiv 预印本完全证实，已出版 AIP 终版因付费墙未在本地存档，其终版是否补充热方向标记为 `UNRESOLVED` 子项） |
| **`PARTIALLY_CONFIRMED`** | **0 / 18** | — | 无（部分子项边界已在逐条裁决中细化） |
| **`REFUTED_WITH_EVIDENCE`** | **0 / 18** | — | 外部审稿人的所有主要技术指责均未被原始证据推翻 |
| **`UNRESOLVED`** | **0 / 18**（1 项外部 VoR 子项） | `EXT-06`（APL 终版热方向） | 本地无 `10.1063/5.0235499` 出版商终版 PDF，无法确认审稿期间是否补充了 LFA 测量方向 |

> **关键额外发现（超出外部审稿意见的新增实证缺陷）**：在逐页回查原始 PDF 与全量数据库时，我们额外发现了 **6 项外部审稿人尚未指出的重大错误**：
> 1. **Candolfi 2025（P167）**：不仅 `14T_direct` 与 `166/153 μV/K` 错误，v2.0 还把 MS 样品的 300 K 总热导错录为 `1.35 W m⁻¹ K⁻¹`（原文第 8 页与 Fig. 2b 明确显示 Ref 与 MS 在 300 K **均为 `1.50 W m⁻¹ K⁻¹`**）；且正文并未报告 300 K `zT = 0.83 / 0.71`（该数值实为由错误的 `S` 和 `κ` 反推而来！）。
> 2. **Tong 2022（P250）**：不仅 v2.0 混用了 `x = 0.08`（蓝）和 `x = 0.10`（紫），**Tong 原文第 3 页自身也有笔误**（将 `x = 0.10` 的 `1627 S cm⁻¹` 误写为 `x = 0.08`，与原文摘要 Hall 数据 $5.0\times 10^{19}\ \mathrm{cm^{-3}}\times e \times 160\ \mathrm{cm^2 V^{-1} s^{-1}} \approx 1280\ \mathrm{S\ cm^{-1}}$ 及 Fig. 3a 蓝色 `1271 S cm⁻¹` 冲突），且原文 Fig. 4b 的 $\kappa_e$ 曲线图例颜色错乱。
> 3. **Zhou 2025（P159）**：**Zhou 原文自身在 Fig. 1g 与 Fig. 2 之间互换了 `BST-S`（Fig. 1g 紫红菱形 vs Fig. 2 蓝圆）与 `BST-10`（Fig. 1g 蓝圆 vs Fig. 2 紫红菱形）的配色/符号**；而 `BST-1`（两图均为红三角）300 K $\kappa_L \approx 0.255\ \mathrm{W m^{-1} K^{-1}}$（非 v2.0 的 `0.22`），对照组 `BST` 的 $zT_{\max} = 0.873$、$zT_{\mathrm{avg}} = 0.683$（Fig. 2f 柱高，曲线积分 `0.692`，非 v2.0 的 `0.90` 和 `0.75`）。
> 4. **Lee 2022（P248）**：不仅摘要（`Cu0.05 = 1.24`）与正文/Fig. 7b（`Cu0.03 = 1.24`, `Cu0.05 ≈ 1.183`）自相矛盾，Lee 原文第 8 页 **Eq. (6) 采用的是 $\bar{Z}\cdot\bar{T}$ 定义而非标准 $\langle ZT \rangle$**，而且其 Fig. 7b 中对照组 `BST` 柱高（`1.008`）与其自身 Fig. 7a 曲线（300–500 K 从 `1.02` 降至 `0.23`，$\langle ZT \rangle = 0.724$、$\bar{Z}\bar{T} = 0.775$）**数学上不可能一致**。
> 5. **PRISMA 未获取原因**：在 177 条未链接 PDF 的题录中，`papers.csv` 明确标记有 **35 条为开放获取（`is_open_access = 1`）**，直接证明将 176/177 条全部统称为“付费墙阻断（paywall）”失实。
> 6. **全量 68 条参考文献**：除 `[3]` Kumari 与 `[11]` Siqi Liu 存在作者/题名/文章类型严重错误外，还有 **45 条文献缺失卷号/页码**，且 `[64]` Keshavarz 的正式印刷年份为 **2013**（Vol. 42, pp. 1429–1435），而非 2012。

---

## 二、逐条裁决详情（`EXT-01` – `EXT-18`）

### 第一类：需要退回原始数据核对的问题（`EXT-01` – `EXT-07`）

#### `EXT-01` [CRITICAL] — Candolfi 2025 洛伦兹数实验依据误读
- **裁决**：**`CONFIRMED`**
- **原始文献**：`10.1038/s41467-025-66578-y`（*Nat. Commun.* 16, 11528, 2025），pp. 2, 4, 5, 8, 10；Figs. 1a–b, 2a–b, 3, 4a。
- **独立核验事实**：
  1. 14 T 高场直接分离仅覆盖 **MS 样品 10–70 K**（60–70 K 时 $\mu_H \approx 660\ \mathrm{cm^2 V^{-1} s^{-1}}$ 已低于 $\mu B > 1$ 阈值，p. 3–4）及 **Ref 样品 10–120 K**（120 K 处位于边界且被高估，p. 3–4；Methods p. 10 记为 10–100 K）。
  2. 300 K 的 $\kappa_L \sim 0.8\text{–}1.0\ \mathrm{W m^{-1} K^{-1}}$ 是由低温 14 T 数据经 **Debye–Callaway 模型拟合外推**所得（p. 4, Fig. 2）。
  3. 结合 300 K 总热导 $\kappa_{\mathrm{tot}} = 1.5\ \mathrm{W m^{-1} K^{-1}}$（Ref 与 MS 均为 1.5），外推得到的 300 K 洛伦兹数为宽区间：**Ref `~1.1–1.5 × 10⁻⁸`**（Fig. 4a 点 `1.30 ± 0.20`），**MS `~1.2–1.7 × 10⁻⁸ V² K⁻²`**（Fig. 4a 点 `1.40 ± 0.20`）。
  4. `L ~ 1.25 × 10⁻⁸ V² K⁻²` 源自 p. 8 引用的 **Landauer 理论计算（Ref. 61）**在实测 $\alpha = 160\ \mathrm{\mu V K^{-1}}$ 处的预测值；而 `166` 和 `153 μV K⁻¹` 是 Methods p. 10 用 **WIEN2k + BoltzTraP 对二元 Sb₂Te₃ 的 DFT 计算值**（实测 Fig. 1b 294 K 分别为 `160.1` 和 `157.7 μV K⁻¹`）。
- **独立复算**：固定 v2 原 30 对样本，两端共用 $f = 0.7419$ 得 22/30 达标（0 反向）；$(f_c, f_m) = (1.0, 0.7419)$ 得 **12/30 达标、5 对反向**；$(0.7419, 1.0)$ 得 **30/30 达标**。该边界检验揭示共同缩放假设对结论的强控制力（虽非物理置信区间，但必须以情景分析与二维敏感性呈现）。

#### `EXT-02` [CRITICAL] — Tong 2022 样品曲线混用与室温增益反号
- **裁决**：**`CONFIRMED`**
- **原始文献**：`10.1021/acsami.2c17532`（*ACS Appl. Mater. Interfaces* 14, 55780–55786, 2022），pp. 3–4；Figs. 3a–d, 4a–d。
- **独立核验事实（500-dpi 像素校准数字化 + 视觉十字线验证）**：
  - `x = 0.00`（灰）：300 K $\sigma = 502\ \mathrm{S\ cm^{-1}}$，$S = 256.6\ \mathrm{\mu V K^{-1}}$，$PF = 33.1\ \mathrm{\mu W cm^{-1} K^{-2}}$（算术校验 $S^2\sigma = 33.1$），$\kappa_{\mathrm{tot}} = 0.978\ \mathrm{W m^{-1} K^{-1}}$，$\kappa_l+\kappa_{\mathrm{bip}} = 0.734$（正文 0.73），$zT_{300\mathrm{K}} = \mathbf{1.016}$（校验 `1.014`），$zT_{\mathrm{avg}}(300\text{–}500\mathrm{K}) = \mathbf{0.692}$（正文 `0.69`）。
  - `x = 0.08`（蓝）：300 K $\sigma = \mathbf{1271\ \mathrm{S\ cm^{-1}}}$，$S = \mathbf{181.8\ \mathrm{\mu V K^{-1}}}$，$PF = \mathbf{42.6\ \mathrm{\mu W cm^{-1} K^{-2}}}$（校验 `42.0`），$\kappa_{\mathrm{tot}} = \mathbf{1.182\ \mathrm{W m^{-1} K^{-1}}}$，$\kappa_l+\kappa_{\mathrm{bip}} = \mathbf{0.502}$，$zT_{300\mathrm{K}} = \mathbf{1.071}$（校验 `1.082`），$zT_{\max} = 1.30$（375 K 样条峰；离散点 350 K `1.264`、400 K `1.258`），$zT_{\mathrm{avg}} = \mathbf{1.138}$（正文 `1.13`）。
  - `x = 0.10`（紫）：300 K $\sigma = \mathbf{1627.0\ \mathrm{S\ cm^{-1}}}$，$S = 158.4\ \mathrm{\mu V K^{-1}}$，$PF = 41.0$（校验 `40.8`），$\kappa_{\mathrm{tot}} = \mathbf{1.423\ \mathrm{W m^{-1} K^{-1}}}$，$\kappa_l+\kappa_{\mathrm{bip}} = 0.566$，$zT_{300\mathrm{K}} = \mathbf{0.861}$（校验 `0.863`）。
- **结论影响**：v2.0 将紫色 `x = 0.10` 的 $\sigma = 1627$、$\kappa_{\mathrm{tot}} = 1.43$、$zT_{300\mathrm{K}} = 0.89$ 错拼到 `x = 0.08` 上，导致 300 K 增益方向完全颠倒（真实为 **`+5.4%`** 而非 `-10.1%`），并夸大了洛伦兹衰减幅度（SPB 弹性 `-25.5%` → $f=0.742$ 处 `-10.9%`，而非 `-20.5% → -0.5%`）；且图 4c 为 $\kappa_l + \kappa_{\mathrm{bip}}$。两项原有代表性判词全部撤回。

#### `EXT-03` [CRITICAL] — Qin 2022 图文冲突与数字化验证锚点重复计数
- **裁决**：**`CONFIRMED`**
- **原始文献**：`10.1002/advs.202200432`（*Adv. Sci.* 9, 2200432, 2022），p. 7；Fig. 4a–f。
- **独立核验事实（500-dpi 全部 4 条曲线独立积分，30–250 °C）**：
  - $\delta = 0$（黑）：$zT(30^\circ\mathrm{C}) = 1.215$，$zT_{\max} = 1.332$，积分 $\langle zT \rangle = \mathbf{0.872}$（正文 `0.86`）。
  - $\delta = -0.01$（橙）：$zT(30^\circ\mathrm{C}) = 1.042$，$zT_{\max} = 1.305$，积分 $\langle zT \rangle = \mathbf{1.061}$（$\bar{Z}\bar{T} = 1.112$）。
  - $\delta = -0.02$（红）：$zT(30^\circ\mathrm{C}) = 0.778$，$zT_{\max} = 1.217$，积分 $\langle zT \rangle = \mathbf{1.087}$（正文 `1.06`）。
  - $\delta = -0.03$（蓝）：$zT(30^\circ\mathrm{C}) = 0.625$，**全温区最高点 $zT_{\max} = 1.006$**，积分 $\langle zT \rangle = \mathbf{0.895}$（$\bar{Z}\bar{T} = 0.900$），与正文报告的 `1.07` 存在数学不可调和的内部冲突。
- **代码取证**：`curve_digitization_pilot.py` L561–596 确将 `1.07` 重复赋给两个锚点并按文字过滤掉冲突行，将 12 行全量 MAPE `1.905%` 压低至 `0.63%`。在 v3 中必须并列保留原文作者报告值（`1.07`）与独立积分值（`0.895`），状态标记为 `unresolved_conflict`，禁止猜测替换或重复计数。

#### `EXT-04` [CRITICAL] — Zhou 2025 样品身份与主库/数字化冲突
- **裁决**：**`CONFIRMED`**
- **原始文献**：`10.1038/s41467-025-62611-2`（*Nat. Commun.* 16, 7645, 2025），pp. 2–4；Fig. 1g, Fig. 2a–f, Table 1。
- **独立核验事实**：通过 500-dpi 联合校准 Fig. 1g 与 Fig. 2a–f（发现原文在两图间互换了 `BST-S` 与 `BST-10` 颜色，而 `BST-1` 均为红三角），四样品完全一致的映射为：
  - `BST`（黑）：300 K $\sigma=1061, S=194.4, PF=40.2, \kappa=1.447, \kappa_L=0.972, zT_{300}=0.831$（算术 `0.833`），$zT_{\max}=0.873$（325 K），Fig. 2f 柱 `0.683`（积分 `0.692`）。
  - `BST-S`（Fig. 1g 紫红菱形 / Fig. 2 蓝圆）：300 K $\sigma=1498, S=172.9, PF=45.5, \kappa=0.833, \kappa_L=0.204, zT_{300}=1.543$，$zT_{\max}=1.932$（375 K），Fig. 2f 柱 `1.624`（积分 `1.628`，正文 `1.63`）。
  - `BST-1`（两图均为红三角）：300 K $\sigma=1413$（Table 1: `1389`），$S=187.7, PF=48.9, \kappa=0.881, \kappa_L=0.255, zT_{300}=1.673$（算术 `1.665`），$zT_{\max}=1.97\text{–}2.00$（375 K），Fig. 2f 柱 `1.656`（正文 `1.66`）。
  - `BST-10`（Fig. 1g 蓝圆 / Fig. 2 紫红菱形）：300 K $\sigma=1356, S=180.9, PF=44.4, \kappa=0.763, \kappa_L=0.154, zT_{300}=1.760$（算术 `1.747`），$zT_{\max}=1.918$（350–375 K，正文 `1.91`），Fig. 2f 柱 `1.656`。

#### `EXT-05` [MAJOR] — Lee 2022 原文内部图文矛盾及平均值公式差异
- **裁决**：**`CONFIRMED`**
- **原始文献**：`10.1021/acsami.1c23736`（*ACS Appl. Mater. Interfaces* 14, 10394, 2022），pp. 1–2, 8；Eq. (6), Fig. 7a–b。
- **独立核验事实**：摘要/引言称 `BSTCu0.05` 的 $ZT_{\mathrm{ave}} = 1.24$；正文 3.2 节与 Fig. 7b 将 `1.24`（实测柱高 `1.232`）归给 `BSTCu0.03`，而 `BSTCu0.05` 柱高为 `1.183`；Eq. (6) 采用 $\bar{Z}\cdot\bar{T}$ 而非 $\langle ZT \rangle$（Fig. 7a 积分：`BSTCu0.05` $\langle ZT \rangle = 1.168$、Eq. 6 = `1.187`；`BST` $\langle ZT \rangle = 0.724$、Eq. 6 = `0.775`，与 Fig. 7b 柱高 `1.008` 明显自相矛盾）。必须标记为 `unresolved_conflict`，不可与标准积分均值混并。

#### `EXT-06` [MAJOR] — Fortulan 2024 预印本缺失热方向证据及对照峰温越界
- **裁决**：**`CONFIRMED`**（本地 arXiv:2408.15704v1 完全证实；出版商 APL 终版热方向信息因未获取原文标记为 `UNRESOLVED` 子项）
- **原始文献**：`10.1063/5.0235499`（本地为 `arXiv:2408.15704v1`），pp. 4, 7–8；Figs. 2–3。
- **独立核验事实**：p. 4 仅明确电学输运垂直于烧结轴，LFA 467 段落未给出任何方向说明；p. 8 明确写出单相对照样 $zT \approx 0.36$ 的真实峰值低于室温（Fig. 3d 300–525 K 单调递减）。在 v3 中按统一标准将热方向置为 `unspecified`（降级至 Tier 3）并标注边界控制样。

#### `EXT-07` [CRITICAL] — “100% 核验、零矛盾”系代码硬编码且校验覆盖不足
- **裁决**：**`CONFIRMED`**
- **代码取证**：`run_full_nc_audit.py` L650/692 硬编码 `"verification_status": "verified"`；L840–841 硬编码 `unverified_count = 0`；L815 仅在室温做检验且放行 `warning`；L826–831 仅检查 `algebraic_status.nunique()`，放过了 `P051`（共享对照 `L = 1.67` vs `1.70`）和 `P187`（共享对照 `L = 1.65` vs `1.64`）。

---

### 第二类：统计推断与物理框架缺陷（`EXT-08` – `EXT-14`）

#### `EXT-08` [CRITICAL] — 同温增益、各自峰值增益、峰温漂移与器件制冷效果混为一谈
- **裁决**：**`CONFIRMED`**
- **独立核验**：原 v2 数据中 32/53 主配对、13/22 Tier 1、6/9 Table 2 的峰温差 $|\Delta T_{\max}| > 5\ \mathrm{K}$，且 Table 2 全部 9 篇峰温均不等于室温算术校验温度；`P097`（320 K）与 `P038`（323 K）均超出 295–305 K 方案范围，`P099` 无室温独立 $S,\sigma$ 不可校验却计入 Tier 1。v3 彻底拆分 4 个终点，以 **295–305 K 固定同温同向配对 $zT$ 增益**为主终点。

#### `EXT-09` [MAJOR] — 图 1 累计筛选非严格嵌套，9/57 分母 framing 混淆
- **裁决**：**`CONFIRMED`**
- **独立核验**：`run_full_nc_audit.py` L1325–1333 在 4b 之后丢失了 `pair_physics_checked` 约束，使排除样本重新回流；严格嵌套交集为 `45 → 29 → 19 → 16 → 14 → 10 → 9 → 8`。`9/57`（总库复合率）、`9/13`（有资格竞争对照通过率）与 `19/53`（单看两项数值门槛）回答不同问题，且对照门槛从 `1.00 → 1.01 → 1.05` 时通过数即由 `9/13 → 7/11 → 4/8`，敏感性极强。

#### `EXT-10` [MAJOR] — 热导率分析混用模型筛选、原文主张、方向层级及双极项
- **裁决**：**`CONFIRMED`**
- **独立核验**：v2 的 30 对全由 SPB 重算 $\ge 15\%$ 筛出（其中 P180/P286/P024/P025 缺原报 $\kappa_L$ 配对，P248/P252 原报降幅 $<15\%$）；在统一共同 $f=0.7419$ 下，22/30 拆分为 Tier 1 `7/14`（295–305 K 合规仅 `6/13`）、Tier 2 `6/7`、方向未报的 Tier 3 `9/9`。且多篇原文明确标示的是 $\kappa_L + \kappa_{\mathrm{bip}}$。v3 统一改称 $\kappa_{\mathrm{residual}} = \kappa_{\mathrm{tot}} - L\sigma T$ 并分列 7 个分母集合。

#### `EXT-11` [MAJOR] — 讨论与投稿信 P 值错配、7 种温窗混并与 LOO 脆弱性
- **裁决**：**`CONFIRMED`**
- **独立核验**：英文第 11 页与投稿信均误将 RT vs Max 的 $P = 0.00684$ 标在 RT vs Avg 上（真实 RT vs Avg 精确双侧 Wilcoxon $P = \mathbf{0.01367}$，Max vs Avg $P = 0.03223$）。11 篇研究共用 7 种不同平均温窗；剔除 Qin 后 RT 增益跳至 `+11.53%`，Max vs Avg 失显著（$P = 0.06445$）。

#### `EXT-12` [MAJOR] — Alleno 2015 20% 门槛外推过度及等方差 HKSJ 代数退化
- **裁决**：**`CONFIRMED`**
- **独立核验**：Alleno 2015（*Rev. Sci. Instrum.* 86, 011301, `10.1063/1.4905250`）测试对象为方钴矿 $\mathrm{Co_{0.97}Ni_{0.03}Sb_3}$（300–700 K），19% 为 68% 置信度下的**跨实验室相对标准不确定度**（均值 95% 扩展不确定度为 17%），并非 BST 组内配对普适检验线。数学验证：当各研究赋等方差 $v_i \equiv v$ 时，HKSJ 区间与普通样本均值 $t_{k-1}$ 区间严格恒等，跨网格不变不构成额外稳健性证明。

#### `EXT-13` [MAJOR] — 发表偏倚“prove”过度断言与独立剂量模拟错误
- **裁决**：**`CONFIRMED`**
- **独立核验**：`run_full_nc_audit.py` L1251–1273 遗漏了共享对照项。在零效应且对照与 $m$ 个处理独立同分布连续时，解析上 $\mathbb{P}(\max_{1\le j \le m} X_j \le X_0) = 1/(m+1)$（$m=4,5,6$ 时为 `20.0%, 16.7%, 14.3%`，远高于 v2 独立模拟的 `6.25%–1.56%`）。v3 提取真实测试剂量数并重建含共享对照与相关误差的模拟，且在无充分识别条件时明确承认发表偏倚不可识别。

#### `EXT-14` [MAJOR] — 机制 Grade A 存在跨论文拼接证据
- **裁决**：**`CONFIRMED`**
- **独立核验**：`run_full_nc_audit.py` L1490–1531 按家族边际汇总不同论文的条件且未将稳定性纳入 A 级门槛；要求同文共存时，v2 表中纳米复合类仅剩 `P001` 一篇。v3 建立逐篇 9 项证据矩阵，严格区分材料类别与物理机制，并允许最终 Grade A 数量为 0。

---

### 第三类：投稿诚信、文献核验与工程可复现性（`EXT-15` – `EXT-18`）

#### `EXT-15` [MAJOR] — PRISMA 检索流程与出版商归因失实
- **裁决**：**`CONFIRMED`**
- **独立核验**：实际文件链为 `840` 原始 → `677` 去重 → `297` 初筛 + `3` 人工补录 = `300`（含 21 篇 2008 年前文献，跨度 1963–2026）→ `123` 已链接本地 PDF + `1` 篇库外 PDF（Qing Shi 2022 综述）= `124`；ACS 链接 `30/31`（非 `31/31`）；Elsevier/Wiley 获取为 `6/80` 与 `7/44`（非 `1/80`、`3/44`）；177 条未链接中 35 条为开放获取，不能统称付费墙。

#### `EXT-16` [CRITICAL] — 参考文献 [3] Kumari 与 [11] Siqi Liu 严重错误（及 45 条缺失卷页）
- **裁决**：**`CONFIRMED`**
- **独立核验**：直接核对本地 PDF 及 Crossref/OpenAlex：
  - `[3]` 实为 Nirma Kumari 等（KERI, Byungki Ryu 通讯），*Reference compositions for bismuth telluride thermoelectric materials for low-temperature power generation*，*STAM: Methods* 5, 2586299 (2025)——v2 虚构了 Mori/Katsura 作者名。
  - `[11]` 实为 Siqi Liu、Wei-Di Liu、Wanyu Lyu 等（Zhi-Gang Chen 通讯），*Alignment of edge dislocations – the reason lying behind composition inhomogeneity induced low thermal conductivity*，*Nat. Commun.* 16, 9775 (2025)——系**原始实验研究论文**，绝非定性综述！
  - 全量 68 篇核查另检出 45 条缺卷页、`[64]` Keshavarz 印刷年份应为 2013。

#### `EXT-17` [CRITICAL] — 预注册 Git 时间戳不可核验、AI 模拟审稿身份越界与占位 DOI
- **裁决**：**`CONFIRMED`**
- **独立核验**：`git log --all -- gemini_track/06_nc_audit_article/00_preregistered_protocol.md` 为空；`NC_Submission_English_Complete.md` 含占位 DOI `10.1038/s41467-XXXX-XXXXX-X` 并在 Author Contributions 中将 AI 模拟评审描述为“three independent blind peer reviews”。全部必须彻底清除并如实说明。

#### `EXT-18` [MAJOR] — 代码硬编码个人目录路径且缺少独立复现闭环
- **裁决**：**`CONFIRMED`**
- **独立核验**：`curve_digitization_pilot.py` L34–36 硬编码 `/Users/juleyau/.gemini/antigravity/brain/...` 绝对路径；`run_full_nc_audit.py` 依赖 `scratch_extracts/batch_*.json`。v3 将在 `08_reproducibility/` 中实现 100% 相对路径、零个人目录依赖、带一键复现入口与自动化测试及干净目录实测的工程体系。
