# Gemini 独立线：104 篇全文证据完备度与物理计量审计报告

> **审计基准**：本报告基于 [audit_104_pdfs.py](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/scripts/audit_104_pdfs.py) 对 `data/raw/pdfs/` 中全部 **104 篇已校验真实全文 PDF** 的全文文本扫描结果（[fulltext_104_audit.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/02_corpus_selection/fulltext_104_audit.csv) & [fulltext_audit_stats.json](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/03_data_and_audit/fulltext_audit_stats.json)），以及当前隔离数据快照（50 样品 / 81 条测量记录，`in_review` 状态）。

---

## 1. 全文审计核心实证发现（支撑 Section 2 与 Fig. 2）

在剔除 4 篇纯仿真模型、4 篇竞品综述、9 篇边缘/俄语/会议初稿、6 篇专项计量/理论/器件示范，并排除 2 篇无文本层早期扫描版后，共形成 **80 篇可完整机器审计的 P 型 BST 原创实验全文**（其中块体+复合 **55 篇**，薄膜+柔性复合膜 **25 篇**）。实证统计揭示出 **五大触目惊心的方法学与表征断层**：

| 审计维度 | 合格实验全文报告率（$n=80$） | 块体+复合（$n=55$） | 薄膜+柔性（$n=25$） | 对综述核心论点的定量支撑 |
| :--- | :---: | :---: | :---: | :--- |
| 完整电热输运 ($S, \sigma, \kappa, ZT$) | **97.5%** (78/80) | 100.0% (55/55) | 100.0% (25/25)* | 基础电热指标几乎全面报告（*注：薄膜中需人工进一步甄别 $\kappa$ 是实测还是借用块体估算） |
| Hall 载流子参数 ($p, \mu$) | **91.2%** (73/80) | — | — | 足以支撑高质量 SPB Pisarenko 与加权迁移率 $\mu_W$ 图谱 |
| $\kappa_L$ 拆分报告 | **75.0%** (60/80) | — | — | 多数论文声称压低了 $\kappa_L$，但下游洛伦兹数假设透明度不足 |
| **洛伦兹数 / W–F 假设声明** | **45.0%** (36/80) | — | — | 约四成拆了 $\kappa_L$ 却未交代 $L(T)$ 取值，叠加 Candolfi 2025 异常 $L$ 发现构成核心审视点 |
| **各向异性 / 测量方向披露** | **58.8%** (47/80) | **52.7%** (29/55) | **72.0%** (18/25) | **近半数（47.3%）块体/复合全文未说明测试方向或织构**，存在严重正交方向混算风险 |
| **宽温区平均 $ZT_{\mathrm{avg}}$** | **30.0%** (24/80) | **41.8%** (23/55) | **4.0%** (1/25) | 与“双极讨论占比 57.5%”形成鲜明反差：多数论文只刷峰值 $ZT_{\max}$，不给工程决胜指标 $ZT_{\mathrm{avg}}$ |
| **文内空白/未改性对照样本** | **40.0%** (32/80) | — | — | 仅四成在正文明确给同工艺未改性参照，其余存在跨文直接拼图比较偏差 |
| **力学性能 ($H_v, \sigma_c, \sigma_f, K_{IC}$)** | **17.5%** (14/80) | **20.0%** (11/55) | **12.0%** (3/25) | 抗解理力学是商业化第一瓶颈，但 **80% 块体/复合论文完全缺失力学表征** |
| **四维完备（输运+Hall+方向+力学）** | **10.0%** (8/80) | — | — | **全库仅 8 篇（10.0%）四维齐备**——这是本综述呼吁建立 MRC-BST 最低报告标准的铁证 |

---

## 2. 第一版原型图件（Fig. 2）

已由 [build_audit_report_and_fig2.py](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/scripts/build_audit_report_and_fig2.py) 自动生成 300 dpi 原型图：
- [fig2_evidence_completeness_audit.png](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/03_data_and_audit/fig2_evidence_completeness_audit.png)

---

## 3. 隔离定量快照与下一批（Batch 2）定向抽取优先级

当前隔离快照（[gemini_snapshot_samples.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/03_data_and_audit/gemini_snapshot_samples.csv) / [gemini_snapshot_measurements.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/03_data_and_audit/gemini_snapshot_measurements.csv)）包含来自首批 14 篇 PDF 的 **50 个样品 / 81 条测量记录**（全部为 `in_review` 状态，物理自洽校验已成功拦截 2 条真实文献内部异常数据）。

为填满 **Fig. 4（Pisarenko）、Fig. 5（$ZT_{\mathrm{avg}}$ vs $ZT_{\max}$）、Fig. 7（$PF$–$\kappa$ & $B$ 因子）与 Fig. 10（热电–力学 Pareto 前沿）**，Gemini 线下一阶段 Batch 2 精读与数据抽取将按 **三大攻坚小包** 依次推进（全部 33 篇未抽取的 Tier 1 全文均已在本地 `data/raw/pdfs/` 齐备）：

1. **攻坚包 2A（经典与基准锚点，8 篇）**：
   - `id=24` (Poudel *Science* 2008)、`id=14` (Kim *Science* 2015)、`id=25` (Ma *Nano Lett.* 2008)、`id=20` (Shen *EES* 2010)、`id=11` (Zheng *EES* 2017)、`id=9` (Pakdel *JMCA* 2018)、`id=4` (Qiu *EES* 2019)、`id=1` (Li *EES* 2020)。
2. **攻坚包 2B（热电–力学 Pareto + 双极抑制 + 新制造核心，12 篇）**：
   - 力学+热电前沿：`id=202` (*ACS Nano* 2024)、`id=248` (*ACS AMI* 2022)、`id=214` (*Nano Lett.* 2024)、`id=218` (*ACS AMI* 2024)、`id=261` (*J. Mater. Sci.* 2022)、`id=278` (*ACS AEM* 2021)；
   - 机制与新制造：`id=198` (*Sci. Adv.* 2024)、`id=157` (*Nat. Commun.* 2025)、`id=161` (*EES* 2025)、`id=211` (*ACS AMI* 2024)、`id=147` (*ACS AMI* 2026 PECS vs LPBF)、`id=168` (*ACS AMI* 2025 工业区熔)。
3. **攻坚包 2C（独立薄膜/柔性/异质结基准，8 篇）**：
   - `id=12` (*Nat. Commun.* 2016)、`id=5` (*AFM* 2019)、`id=6` (*Nanoscale* 2019)、`id=162` (*Nat. Commun.* 2025 卷对卷)、`id=276` (*ACS Energy Lett.* 2021)、`id=284` (*ACS AMI* 2021)、`id=210` (*ACS AMI* 2024)、`id=132` (*Small* 2026 $\mathrm{WSe}_2$ 异质结)。
