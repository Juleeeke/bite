# Phase 6: 论文级九项机制证据矩阵重建报告（v3 红队终审版）

> **配套机器可读数据表**：
> - [paper_level_9criteria_matrix.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/07_mechanism_evidence/paper_level_9criteria_matrix.csv)（全部 53 篇独立逐项 9 标准评分矩阵）
> - [mechanism_evidence_summary.csv](file:///Users/juleyau/code/%E7%BB%BC%E8%BF%B0/gemini_track/07_nc_reconstruction_v3/07_mechanism_evidence/mechanism_evidence_summary.csv)（按 7 大规范物理输运机制族汇总，零跨论文拼接）

---

## 一、从“跨论文拼接”转向“单篇联合达标”与红队双轨校准

v2.0 将材料类别直接混作输运机制，并允许不同论文分别贡献单因素设计、显微证据与模型稳健性。v3 严格分离 **材料类别（`material_class`）**、**改性工艺（`modification_strategy`）** 与 **7 大规范物理输运机制族（`primary_mechanism_family`）**，对全部 53 篇研究逐篇独立检验全部 9 项标准（C1–C9），并吸纳红队反证意见修复了以下两处初稿偏差：
1. **消除 C7 标签倒挂**：不再因作者诚实将高温热导图轴标为 $\kappa_L+\kappa_{\mathrm{bip}}$ 而直接否决其 300 K 洛伦兹敏感性（`bipolar_labeled_flag` 改为独立披露列）。
2. **消除 37 类字符串碎化并双轨报告**：将自定义机制字符串归并为 7 大物理输运机制族，同时透明报告**严格完全解耦标准（C1–C9，要求排除载流子浓度共变与一切内部冲突）**与**务实客观标准（C1–C8 无冲突联合）**。

---

## 二、核心结果：**严格 Grade A = 0；务实 C1–C8 Grade B = 1 族**

| 评估标准 | 单篇联合达标论文（RT 增幅 $>15\%$） | 汇总等级结果 |
| :--- | :--- | :--- |
| **严格完全解耦主标准（C1–C9 联合）** | **`0 / 53`** | **Grade A 机制数 = `0`**（无一单篇同时满足完全排除载流子浓度偏移、双极/$C_p$ 遗留与内部冲突） |
| **务实客观标准（C1–C8 无冲突联合）** | **`2 / 53`**：`P001`（Li 2020, $\mathrm{Fe_3O_4}$/BST）与 `P051`（Shin 2018, $\mathrm{FeTe_2}$/BST） | **Grade B 暂定级 = `1` 族**（`Interface_and_Nanoprecipitate_Phonon_Scattering`：`P001 + P051` 两篇各自单篇满足 C1–C8，但两者均伴随载流子浓度变化——`P001` $2.37\to 1.88\times 10^{19}$、`P051` $3.04\to 3.54\times 10^{19}\;\mathrm{cm}^{-3}$，且 `P051` 缺高温热循环稳定性，尚不能升格为完全解耦的 Grade A） |
| **含冲突敏感性（C1–C8 含冲突）** | 另增 `P214`（Zhao 2024，位错/应变散射） | `P214` 存在 Fig. 3a 电导偏移冲突且 $C_p/L$/循环稳定性均未见于正文（移至缺失 SI），维持 **Grade C** |

> **科学结论**：取消跨论文拼接后，v2.0 宣称的两个“Grade A 经确证机制”不复存在（严格完全解耦标准下 **Grade A = `0`**）；在务实客观 C1–C8 标准下，仅**界面/纳米析出相声子散射**族有两篇独立无冲突研究（`P001, P051`）单篇联合达标，定级为 **Grade B（暂定级、未与载流子优化完全解耦）**。
