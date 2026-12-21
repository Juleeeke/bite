# Bhatt 等（2025）｜分开看制备工艺和过量 Te

[出版页](https://link.springer.com/article/10.1007/s40243-024-00293-4) ｜ [原文 PDF](https://link.springer.com/content/pdf/10.1007/s40243-024-00293-4.pdf) ｜ DOI `10.1007/s40243-024-00293-4` ｜ 当前 paper_id 176

**初读，unverified。** 页码按 14 页 PDF 顺序。已定位样品、方法和图表，未数字化曲线或录入测量值。文中主体材料为 Bi₀.₅Sb₁.₅Te₃。原始 PDF 存于本机 `data/raw/pdfs/Bhatt_2025_Te.pdf`。

## 先决定分母

| 问题 | 参照 | 比较对象 | 可解释范围 |
| --- | --- | --- | --- |
| 同名义成分，改变工艺路线 | BST-BM | BST-MG | 球磨后热压与熔体生长路线的整体差异，不能单独归因于某种缺陷。 |
| 固定 MG 路线，改变名义过量 Te | BST-MG | BST-MG-2Te、BST-MG-5Te、BST-MG-10Te | 三组共享零添加参照。名义添加量与实际保留量需分别核对。 |

第 2–3 页给出制备步骤和样品代号。直接比较 BST-MG-5Te 与 BST-BM 会同时改变工艺和 Te 添加量，不能据此计算纯粹的 Te 添加效应。

## 原文定位与待核问题

| PDF 页 | 位置 | 复核动作 |
| --- | --- | --- |
| 3 | Material characterisation | Hall 测试标为 300 K，电阻率与 Seebeck 测量区间从 303 K 起。保留原温度，核对第 9 页室温表述。方法段未确认电、热测量相对于生长或压制轴的方向，需查补充材料。 |
| 5–6 | 图 2、3 | 对照显微结构、元素分布和实际成分。逐样品核实哪些有直接表征。 |
| 7 | 图 4a–d | 比值使用图 4a 的总热导。审查其余分量的推算假设以及双极贡献。 |
| 8 | 图 5a–d | 分开核对 Hall、电阻率、Seebeck 与模型曲线。 |
| 9 | 表 1 | SPB 模型计算参数单列。自动提表没有识别出此表，需直接看 PDF。 |
| 10 | 图 6a–d | 优先核对 a、b 的功率因子和 zT 曲线。c 中的温区平均值与效率另记，d 中跨论文数据不作文内对照。 |
| 11 | 图 7 | 单腿器件模拟，不能当作器件实测。 |

**当前判断**　样品对照关系可辨认，方向仍待查。暂不计算配对增益。若补充材料仍不能确认方向，保留原文报告值并注明局限，排除出同方向定量比较。

## 本地复核入口

[复核工作簿](../data/interim/pdf_extraction/Bhatt_2025_Te_review_sheet.xlsx)与[候选证据](../data/interim/pdf_extraction/Bhatt_2025_Te_evidence.json)由项目脚本生成。38 条图号命中含正文交叉引用，表号命中 4 次，自动抽取完整表格 0 张。6 条文本片段均未复核。两个录入页仅有表头。

如需重建，使用新的输出目录并保留已填写的原表。

```bash
.venv/bin/python scripts/extract_pdf_candidates.py \
  --pdf data/raw/pdfs/Bhatt_2025_Te.pdf \
  --output-dir data/interim/pdf_extraction/recheck_Bhatt
```
