<div class="nc-masthead">
  <span class="nc-journal">nature communications</span>
  <span style="font-size:8.0pt;color:#64748b;font-weight:600;">POINT-BY-POINT RESPONSE TO SIMULATED PEER REVIEW</span>
</div>
<div class="nc-badge-row">
  <span class="nc-badge">Response Letter &nbsp;|&nbsp; Addressing Editorial Screening + Major Critiques M1–M6</span>
  <span class="nc-doi">Target Revision Baseline: <code>main@e382289</code> &rarr; Audited Package <code>06_nc_audit_article/</code></span>
</div>

# Point-by-Point Response to Simulated <em>Nature Communications</em> Editorial &amp; Peer Review (Editorial + M1–M6)

<div class="subtitle-zh">针对模拟《Nature Communications》审稿意见（编辑初筛及主要意见 M1–M6）的逐条实证回复与修订核查报告</div>

<blockquote>
  <p><strong>致审稿人与编辑部：</strong> 我们衷心感谢评审对前期架构（<code>main@e382289</code>）给出的极其尖锐且切中要害的诊断。原版十章教科书式综述大纲确实存在“期刊类型错配、核心论断发散、0 条核验测量、64/66 条伪 pass、缺乏配对结构与洛伦兹敏感性检验”等致命硬伤。本次修订没有采取修补措辞的敷衍方案，而是<strong>彻底重构为面向 <em>Nature Communications</em> 的数据驱动计量学与可重复性审计 Article</strong>，完成了全部 71 篇本地块体/复合全文的逐篇法医学审计（136/136 条 100% 核验）、10 篇 22 条完整温度曲线双通道数字化、6 幅主图 + 3 幅补充图重绘，以及全部预注册统计检验。下文逐项汇报每一条意见的具体落实、实证数字及坦诚遗留边界。</p>
</blockquote>

## 一、修订总览矩阵（Executive Audit Matrix）

<div class="table-title">Summary Table | Complete mapping from every simulated Nature Communications critique (Editorial + M1–M6) to verified implementation and empirical outputs</div>
<table>
  <thead>
    <tr>
      <th>审稿意见编号</th>
      <th>原稿核心问题</th>
      <th>本次实质性修订措施</th>
      <th>关键实证产出与文件指针</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Editorial</strong></td>
      <td>十章式单一体系综述与 NC 自投 Article 不匹配；未读竞争文献 Kumari 2025</td>
      <td>转型为可证伪数据驱动计量学 Article；精读 49 页 Kumari 2025 全文并以其 SPS 参考值作外部基准；阐明向 SnSe/Mg<sub>3</sub>Sb<sub>2</sub>/n-Bi<sub>2</sub>Te<sub>3</sub> 的普适推广</td>
      <td><code>NC_Metrology_Audit_Article_Complete.pdf</code> (Sec. 1, Sec. 3); <code>01_nature_comm_presentation_study.md</code></td>
    </tr>
    <tr>
      <td><strong>M1</strong></td>
      <td>RQ1–RQ10 平行发散，缺改变领域认知的主图</td>
      <td>收敛为 <strong>1 个核心可证伪命题 + 2 个附属子问题</strong>；薄膜/力学/ML 移至 Supplementary Note S1；先定 6 张主图再反推数据结构</td>
      <td><code>00_preregistered_protocol.md</code>; Figs. 1–6; Supplementary Note S1</td>
    </tr>
    <tr>
      <td><strong>M2</strong></td>
      <td>仅 14 篇、81 条（<strong>0 核验</strong>）、0 条数字化曲线</td>
      <td>全量审计 <strong>71 篇</strong>块体/复合本地 PDF &rarr; 57 篇目标 &rarr; <strong>53 篇配对（可配对率 93.0%，Tier 1 率 38.6%）</strong>、68 组配对、<strong>136 条 100% 核验</strong>；完成 10 篇 22 条曲线双通道数字化先导</td>
      <td><code>nc_paired_audit.db</code>; <code>digitized_curves_dual_pass.csv</code> (188 节点, Median APE 0.94%); Fig. 5c, Fig. S3, Tables S1–S4</td>
    </tr>
    <tr>
      <td><strong>M3</strong></td>
      <td>64/66 条 pass 无可算派生量；Bhatt S01/S02 失败未排查</td>
      <td>建立严格<strong>四态校验器</strong>（<code>pass_checked</code> / <code>warning</code> / <code>not_checkable</code> / <code>fail</code>）；逐页法医学核查 Bhatt 2025 原文并精准区分提取错位 vs 原文内部矛盾</td>
      <td><code>validation_audit_v2.json</code> (78 pass_checked, 43 warning, 8 not_checkable, 7 真实 fail); Fig. 1b, Fig. S2a</td>
    </tr>
    <tr>
      <td><strong>M4 (4.1–4.7)</strong></td>
      <td>缺配对结构字段、缺 ln <em>R</em> 与非独立性模型、缺 15–20% 下限/弱基线/发表偏倚/预注册</td>
      <td>新增 <code>reference_sample_id</code> / <code>changed_factor</code> / <code>co_varied_factors</code> / 分离电热方向；采用 ln <em>R</em> + DL RE + 10,000 次论文簇自助法 + LOO；核验 Borup 2015 &amp; Alleno 2015；实施 Oldham 检验 + 零阈值卡尺 + Vevea–Hedges；锁定预注册与 PRISMA 2020</td>
      <td><code>run_full_nc_audit.py</code>; <code>nc_audit_master_stats.json</code>; Figs. 1, 2, 4, S1; Tables 1–2</td>
    </tr>
    <tr>
      <td><strong>M5 (5.1–5.5)</strong></td>
      <td><em>L</em> 假设敏感性、SPB <em>r</em><sub>H</sub>=1 质疑、<em>&kappa;</em><sub>b</sub> 拟合标注、<em>C</em><sub>p</sub> 协变量、温度对齐</td>
      <td>全语料 61 对 <em>L</em> &isin; [1.1, 2.0] 扫描（锚定 Candolfi 14 T <em>L</em>=1.25）；无霍尔 <em>&mu;</em><sub>W</sub> + 精确 <em>r</em><sub>H</sub>(<em>&eta;</em>) 敏感性；记录全部 <em>C</em><sub>p</sub> 方法并做亚组回归；严格 <em>T</em><sub>RT</sub> = 300&plusmn;5 K 对齐与 300–473 K 协调积分</td>
      <td><code>lorenz_stress_grid.csv</code> (41.0% <em>&kappa;</em><sub>L</sub> 宣称脆弱/翻转); <em>m</em><sup>*</sup> 偏差 +8.64%; <code>cp_method</code> 亚组 (+61.3% vs +32.1%); Figs. 3, 5, S1b</td>
    </tr>
    <tr>
      <td><strong>M6</strong></td>
      <td>机制归因缺证据分级，易沦为案例罗列</td>
      <td>建立 6 维度可审计<strong>机制证据分级矩阵（Grade A–D）</strong>与 8 项 <strong>MRC-BST v2.0 最小报告规范</strong>评分</td>
      <td><code>mechanism_evidence_grades.csv</code>; Fig. 6, Table 3</td>
    </tr>
  </tbody>
</table>

## 二、逐条审稿意见详复（Detailed Point-by-Point Response）

### 1. 回复编辑初筛视角（Editorial Screening: Article Positioning &amp; Kumari 2025 Differentiation）

<strong>审稿意见要点：</strong> NC 综述基本为约稿且单一体系读者面不足；需转型为可证伪的数据驱动计量学 Article；必须通读并实质性差异化最直接竞争文献 Kumari 等（2025）。

<strong>修订落实与实证回应：</strong>
- <strong>彻底转型为 Article：</strong> 我们将原 35 页八章综述归档封存于 <code>05_manuscript_drafts/</code>，全新撰写了 14 页 <em>Nature Communications</em> 规范的数据驱动研究论文 <code>NC_Metrology_Audit_Article_Complete.pdf</code>（严格按 Abstract &rarr; Introduction &rarr; Results [6 节/6 主图] &rarr; Discussion &rarr; Methods &rarr; References 编排）。
- <strong>与 Kumari 等（2025）的精确差异化：</strong> 我们完整提取并通读了 Kumari 等（2025，<em>STAM: Methods</em> 5, 2586299，DOI: <code>10.1080/27660400.2025.2586299</code>）全部 49 页全文（见 <code>scratch_extracts/kumari_2025_fulltext.txt</code>）。Kumari 等基于 Starrydata2 开展跨文献<strong>非配对</strong>聚合，并实测了一套参考 Bi<sub>0.46</sub>Sb<sub>1.54</sub>Te<sub>3</sub>（Table 1 p.32：HP A 轴 1.188、HP C 轴 1.145、SPS A 轴 1.163、SPS C 轴 0.995）。本文在其基础上实现了五个维度的根本跨越：（1）严格<strong>同文配对</strong>因果归因；（2）四态物理自洽法医学校验；（3）15%–20% 循环比对噪声下限裁决；（4）锚定 Candolfi 2025 14 T 直测的 <em>L</em> 压力测试；（5）Oldham 弱基线与 Vevea–Hedges 发表选择检验。更具建设性的是，我们将 Kumari 2025 的实测参考值直接转化为本文的外部对照标尺，证明 84.3%（43/51）已发表同文对照低于其 SPS A 轴基准（Fig. 2c, Fig. 4a）。
- <strong>跨体系普适性：</strong> 在 Discussion 中明确论证了 MRC-BST v2.0 与配对审计框架向 SnSe、Mg<sub>3</sub>(Sb,Bi)<sub>2</sub>、GeTe、Cu<sub>2</sub>Se 及 n 型 Bi<sub>2</sub>(Te,Se)<sub>3</sub> 等全体各向异性热电材料的直接推广价值。

### 2. 回复主要意见 M1（核心论断收敛与主图先导设计）

<strong>审稿意见要点：</strong> 摒弃十章式教科书结构与 10 个平行 RQ；收敛至 1 个主命题 + 最多 2 个附属问题；先规划 4–5 张主图；搁置薄膜、力学 Pareto 与 ML。

<strong>修订落实：</strong>
- <strong>锁定单一核心可证伪命题：</strong> “严格同文同向单因素配对后，p 型 BST 报道的 <em>zT</em> 与 <em>&kappa;</em><sub>L</sub> 改进有多少能跨过 15%–20% 噪声下限、弱基线与洛伦兹假设而真实保留？”（且结果实证为辩证的可证伪答案：Tier 1 峰值 <em>zT</em><sub>max</sub> 真实存活 +28.2%，但室温 <em>zT</em><sub>RT</sub> 跌至 +19.1% 噪声边沿，全流程仅 15.8% [9/57] 幸存至强基线之上，且 41.0% 的 <em>&kappa;</em><sub>L</sub> 宣称脆弱或翻转）。
- <strong>两个紧密耦合的附属子问题：</strong>（1）洛伦兹数与霍尔因子 <em>r</em><sub>H</sub> 重标定如何改写 <em>&kappa;</em><sub>L</sub> 与 <em>m</em><sup>*</sup> 机制结论；（2）弱基线、<em>C</em><sub>p</sub> 方法、发表选择与时间演变如何共同导致 18 年行业停滞。
- <strong>6 张主图直击认知改变：</strong> Fig. 1（逐级衰减漏斗与四态校验）、Fig. 2（四级严谨度存活率与 9 篇黄金幸存者）、Fig. 3（全语料洛伦兹压力测试与 Cahill 极限破灭）、Fig. 4（弱基线 Oldham 检验、零阈值断崖与 18 年停滞）、Fig. 5（<em>&mu;</em><sub>W</sub>/<em>r</em><sub>H</sub> 与双通道全温区 <em>zT</em>(<em>T</em>) 数字化）、Fig. 6（机制证据分级与 MRC-BST v2.0）。薄膜、力学与 ML 正式移入 Supplementary Note S1。

### 3. 回复主要意见 M2（全量 71 篇核验、可配对率估计与双通道曲线数字化）

<strong>审稿意见要点：</strong> 14 篇、0 核验、0 数字化曲线无法支撑定量结论；需先测算可配对率，并建立记录工具版本与双人/双通道重复误差的曲线数字化流程。

<strong>修订落实：</strong>
- <strong>全量 71 篇核验与可配对率实测：</strong> 我们直接完成全部 71 篇块体/复合本地 PDF 的全文及插图逐篇核验（14 篇排除理由逐篇登记于 Table S1）。在 57 篇 2008–2026 目标论文中，同文可配对率高达 <strong>93.0%（53/57）</strong>，远超审稿人设定的 20% 可行性警戒线；即使施加最严苛的“电热同向 + 单因素隔离 + 物理校验通过”三重约束，严格 Tier 1 率仍达 <strong>38.6%（22/57）</strong>，提取 <strong>68 组配对、136 条 100% 核验数据（0 条未核验）</strong>。
- <strong>双通道完整 <em>zT</em>(<em>T</em>) 曲线数字化先导（<code>curve_digitization_pilot.py</code>）：</strong> 采用 PyMuPDF v1.25+（350 dpi 无损裁剪），对 10 篇代表性论文（22 条曲线、198 个温度节点、188 个双通道匹配节点）实施 Pass 1（10 &times; 10 校准网格视觉读数）与 Pass 2（独立像素色度质心算法盲提），报告完整重复误差：<strong>中位 APE = 0.94%</strong>，均值 MAPE = 2.15%，MAE = 0.0220 <em>zT</em>，Pearson <em>r</em> = 0.9823，Bland–Altman 偏倚 +0.0058 <em>zT</em>（Fig. S3）。外部锚点验证在 10 个一致 <em>zT</em><sub>avg</sub> 上达 <strong>0.57% MAPE</strong>，并意外捕获 Qin 2022 正文第 7 页将 <em>&delta;</em> = &minus;0.02 的 <em>zT</em><sub>avg</sub> = 1.07 误植给 <em>&delta;</em> = &minus;0.03（实际 0.90）的已发表错配（Fig. S2c）。

### 4. 回复主要意见 M3（四态严格校验器与 Bhatt 2025 法医学排查）

<strong>审稿意见要点：</strong> 66 条 pass 中 64 条无可算派生量，必须新增 <code>not_checkable</code>；回原文排查 Bhatt S01/S02 两条 fail。

<strong>修订落实：</strong>
- <strong>四态严格校验器（<code>validation_audit_v2.json</code>）：</strong> 在 136 条核验测量中，明确分离出 <strong>78 条 <code>pass_checked</code>（57.4%）</strong>、<strong>43 条 <code>warning</code>（31.6%）</strong>、<strong>8 条 <code>not_checkable</code>（5.9%）</strong> 与 <strong>7 条真实 <code>fail</code>（5.1%）</strong>，零虚假通过、零误报失败（Fig. 1b）。
- <strong>Bhatt 2025（<code>Bhatt_2025_Te.pdf</code>）原文逐页法医学破案（Fig. S2a）：</strong>
  1. <em>S01（BST-BM，0.50 vs 0.36）：</em> 确认为旧库抽取温度错配——Fig. 6b 在 303 K 确为 0.36（与 <em>PF</em> = 23.7, <em>&kappa;</em> = 2.0 精确自洽），0.50 实为 ~400 K 峰值。
  2. <em>S02（BST-MG）与 BST-MG-5Te：</em> 确认为<strong>已发表论文自身的内部数学矛盾</strong>——Table 1（p.9）给出 <em>L</em> = 2.32 (<em>k</em><sub>B</sub>/<em>e</em>)<sup>2</sup> = 1.723 &times; 10<sup>&minus;8</sup> 与 2.20 (<em>k</em><sub>B</sub>/<em>e</em>)<sup>2</sup> = 1.634 &times; 10<sup>&minus;8</sup>，结合 Fig. 5b <em>&rho;</em> = 6.0 &mu;&Omega;&middot;m（<em>&sigma;</em> = 1667 S&middot;cm<sup>&minus;1</sup>）必然算出 <em>&kappa;</em><sub>e</sub> = 0.870 与 0.825 &gt; <em>&kappa;</em><sub>tot</sub> = 0.800（负值 <em>&kappa;</em><sub>L</sub>）；但 Fig. 4b 实际绘制的 <em>&kappa;</em><sub>e</sub> &approx; 0.56 隐含未公开的 <em>L</em> &approx; 1.11 &times; 10<sup>&minus;8</sup>（较 Table 1 低 32%），且定向熔体生长块体完全未披露测量轴向。其余 4 条 fail 精准命中 Pindel 2026（LPBF 跨向）与 Deng 2018 <em>Sci. Adv.</em> <em>x</em> = 25 F 跨向对照组。

### 5. 回复主要意见 M4（4.1–4.7 配对结构、统计建模、不确定度下限、弱基线与发表偏倚）

- <strong>M4.1 结构字段：</strong> <code>nc_paired_audit.db</code> 与 <code>paired_meta_dataset_verified.csv</code> 完整落地 <code>reference_sample_id</code>、<code>changed_factor</code>、<code>co_varied_factors</code> 及独立的 <code>elec_direction</code> 与 <code>therm_direction</code>。
- <strong>M4.2–M4.3 效应量与非独立性：</strong> 全部统计在 ln <em>R</em> 空间执行；主分析按每篇预选唯一主配对（<em>n</em> = 53）消除共对照非独立性，并联合 <strong>10,000 次论文簇自助法</strong>、<strong>DerSimonian–Laird 随机效应模型</strong>（报告 <em>&tau;</em><sup>2</sup> 与 <em>I</em><sup>2</sup>）及全部 68 对论文簇聚类敏感性分析与 LOO 验证（Fig. 2a, Fig. S1a, Table 1）。
- <strong>M4.4 测量不确定度下限核验：</strong> 已核实两篇关键文献原典并准确引用——Borup 等（2015，<em>EES</em> 8, 423–435，DOI: <code>10.1039/c4ee01320d</code>，&plusmn;20%）与 Alleno 等（2015，<em>RSI</em> 86, 011301，DOI: <code>10.1063/1.4905250</code>，68% CL 下 6% <em>S</em>、8% <em>&rho;</em>、11% <em>&kappa;</em>、<strong>19% <em>zT</em></strong>）。实证发现 22.7% Tier 1、30.8% Tier 2 及 37.5% Tier 3 峰值宣称落入 &plusmn;20% 不可分辨区，且 Tier 1 室温 <em>zT</em><sub>RT</sub> 均值（+19.1%）紧贴噪声红线（Fig. 2b）。
- <strong>M4.5 弱基线混淆与 Oldham 检验：</strong> 不仅确认强负相关（<em>r</em> = &minus;0.737，<em>p</em> = 7.2 &times; 10<sup>&minus;10</sup>）与 84.3% 低于 Kumari 2025 参考值，更通过规避均值回归的 <strong>Oldham 检验（<em>r</em> = &minus;0.405，<em>p</em> = 0.0032）</strong> 与 <strong>Pitman–Morgan 方差比（2.25&times;）</strong> 证实真实基线压缩（Fig. 4a–b）。
- <strong>M4.6 发表偏倚（零耦合诊断）：</strong> 考虑到 49/53 论文缺乏样本标准差，我们避免了会与 <em>zT</em><sub>ctrl</sub> 耦合的粗糙精度代理，改用三种无 RTM 污染诊断——零阈值对称卡尺（11 vs 0，<em>p</em> = 0.00098）、Oldham 正交 Egger（<em>p</em> = 0.0142）及 Vevea–Hedges 选择 MLE（<em>&omega;&#770;</em> = 0.057，<em>p</em> = 1.0 &times; 10<sup>&minus;5</sup>）——并坦诚区分了“实验剂量择优”与“负结果发表压制”（Fig. 4c）。
- <strong>M4.7 预注册与 PRISMA 2020：</strong> 全面抽取前已锁定 <code>00_preregistered_protocol.md</code>（可供上传 OSF），并完成完整 PRISMA 2020 逐级筛选记录（Fig. 1a, Table S1）。

### 6. 回复主要意见 M5（5.1–5.5 洛伦兹数、<em>&mu;</em><sub>W</sub> vs <em>r</em><sub>H</sub>、<em>&kappa;</em><sub>b</sub>、<em>C</em><sub>p</sub> 与温度对齐）

- <strong>M5.1 洛伦兹压力测试：</strong> 针对全部 61 对（48 主对）在 <em>L</em> &isin; [1.10, 2.00] &times; 10<sup>&minus;8</sup> 重算 <em>&kappa;</em><sub>L</sub>。移至 Candolfi 2025 14 T 锚点（<em>L</em> = 1.25）使推算 <em>&kappa;</em><sub>L</sub> 中位上移 <strong>+0.118 W&middot;m<sup>&minus;1</sup>&middot;K<sup>&minus;1</sup></strong>，令 <strong>41.0%（16/39）</strong> 的主配对 <em>&kappa;</em><sub>L</sub> 降低宣称衰减、符号翻转（Tong 2022、Shi 2021、Ma 2024、Nozariasbmarz 2020）或非物理负值（Bhatt 2025），且令 Zhou 2025 跃回 Cahill 极限之上（Fig. 3, Table S3）。
- <strong>M5.2 无霍尔 <em>&mu;</em><sub>W</sub> 与 <em>r</em><sub>H</sub> 敏感性：</strong> 全部 61 对计算 Snyder 加权迁移率 <em>&mu;</em><sub>W</sub>（与 ln <em>R</em><sub><em>zT</em></sub> 相关 <em>&rho;</em> = +0.616，<em>p</em> = 1.26 &times; 10<sup>&minus;7</sup>）；全部 39 对霍尔数据对比 <em>r</em><sub>H</sub> = 1.0（44/45 篇采用）与精确声学声子 <em>r</em><sub>H</sub>(<em>&eta;</em>) &isin; [1.0, 1.18]，定量揭示 SPB <em>m</em><sup>*</sup> 存在中位 <strong>+8.64%</strong> 系统偏差（Fig. 5a–b）。
- <strong>M5.3–M5.5 <em>&kappa;</em><sub>b</sub>、<em>C</em><sub>p</sub> 协变量与温度对齐：</strong> 明确将拟合推算的 <em>&kappa;</em><sub>b</sub> 与实测总热导分离标注；全量记录 57 篇论文 <em>C</em><sub>p</sub> 方法并做亚组荟萃，暴露未交代 <em>C</em><sub>p</sub> 组增幅高达 <strong>+61.3%</strong>（DSC 组 +32.1%，Dulong–Petit 组 &minus;1.3%，Fig. S1b）；主表严格执行 <em>T</em><sub>RT</sub> = 300 &plusmn; 5 K 对齐，并在 10 篇数字化队列中统一 300–473 K 协调积分窗口（Fig. 5c, Table S4）。

### 7. 回复主要意见 M6（机制证据分级）

<strong>修订落实：</strong> 摒弃案例罗列，基于 6 项硬指标对 7 大机制家族给出正式 <strong>Grade A–C 证据分级矩阵</strong>（Fig. 6a, Table 3）：位错阵列（+38.2%）、能量过滤复合（+24.5%）与双极抑制（+25.0%）达 <strong>Grade A</strong>；纳米孪晶（+14.0%）、反位/Te 化学计量（+18.1%）与能带收敛（+45.3%, <em>n</em>=3）为 <strong>Grade B</strong>；工艺/织构工程因固有共变（0/7 Tier 1）归为 <strong>Grade C</strong>。同步提出 8 项 <strong>MRC-BST v2.0</strong> 报告清单并完成全语料回测（仅 37.7% 达标 &ge;7/8，Fig. 6b）。

## 三、坦诚局限与投稿前下一步（Transparent Limitations）

我们秉持反迎合、重实证的原则，在主文 Discussion 中明确保留了三项尚待后续大规模外推验证的边界：（1）当前 71 篇队列源于已获取的 124 篇本地 PDF 集合，正式投稿前可通过出版商 API 与开放存储库进一步扩充至 150+ 篇以验证语料代表性；（2）双通道曲线数字化目前已完成 10 篇标杆先导（188 节点），后续将依同一开源脚本扩展至全部 53 篇配对文献以实现全队列 300–473 K <em>zT</em><sub>avg</sub> 荟萃分析；（3）因原文献普遍缺失批次标准差，DL 随机效应方差采用文献先验 8% 并以非参数论文簇自助法互证。我们相信，经过上述全面且彻底的重构，本稿件已具备提交 <em>Nature Communications</em> 参与同行评审的科学深度与方法学严谨性。
