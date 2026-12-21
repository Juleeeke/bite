# 文献精读笔记：Deng et al. (2018) *Science Advances* — 过量 Te 液相烧结中的各向异性陷阱

## 1. 文献基本信息
- **DOI**: `10.1126/sciadv.aar5606`
- **标题**: Thermal conductivity in Bi₀.₅Sb₁.₅Te₃₊ₓ and the role of dense dislocation arrays at grain boundaries
- **作者**: Rigui Deng, Xianli Su, Zheng Zheng, Wei Liu, Yonggao Yan, Qingjie Zhang, Vinayak P. Dravid, Ctirad Uher, Mercouri G. Kanatzidis, Xinfeng Tang
- **期刊与年份**: *Science Advances*, 2018, 4: eaar5606
- **年代分类**: `foundational_classic`
- **材料形态**: `bulk`
- **PDF 本地路径**: `data/raw/pdfs/BST_2018_10.1126_sciadv.aar5606.pdf`
- **复核状态**: `in_review`（AI 原文逐页核读抽取，待人工最终签字升级为 `verified`）

## 2. 核心科学问题与主要结论
1. **核心问题**：复现 Kim et al. (2015, *Science*) 的“25 wt% 过量 Te 熔体旋甩 + 液相挤出 SPS”工艺，检验晶界致密位错阵列是否真能将 $\kappa_L$ 压低至 $0.33\text{ W/(m}\cdot\text{K)}$ 并获得 $ZT = 1.86$。
2. **关键发现**：
   - 成功复现了几乎相同的微观结构（晶界 40 nm 褶皱 Moiré 条纹与高密度位错阵列），且 EPMA 证实 SPS 后过量 Te 几乎完全挤出（Bi:Sb:Te ≈ 1:3:6）。
   - 液态 Te 在 SPS 过程中起到“润滑剂/助熔剂”作用，促进晶粒重排滑移，使 Lotgering 取向因子 $F$ 从 0（0 wt% Te）升至 0.17（25 wt% Te）。
   - **各向异性铁证**：25 wt% Te 样品在垂直压制方向（$\perp$）的 $\sigma_{300\mathrm{K}} = 857\text{ S/cm}$、$PF_{300\mathrm{K}} = 42\text{ }\mu\mathrm{W/(cm\cdot K^2)}$、$\kappa_{\perp,\min} = 1.03\text{ W/(m}\cdot\text{K)}$、$\kappa_{L,\perp} \approx 0.65\text{ W/(m}\cdot\text{K)}$，严格同向测得 $ZT_{\perp,\max} = 1.24$（350 K）；而平行压制方向（$\parallel$）的 $\kappa_{\parallel,\min} = 0.74\text{ W/(m}\cdot\text{K)}$、$PF_{\parallel} = 31\text{ }\mu\mathrm{W/(cm\cdot K^2)}$。
   - **伪高 $ZT$ 陷阱**：若错误地将垂直方向电输运（$PF_\perp$）与平行方向热导率（$\kappa_\parallel$）混算，可人为得到高达 $1.7$ 的虚高 $ZT$（p. 5, Fig. 5D）。

## 3. 电热测试方向核查
- **电输运**：Ulvac-Riko ZEM-3（300–473 K），分别沿 $\perp$ 和 $\parallel$ 压制方向测量。
- **热导率**：Netzsch LFA-457 + TA DSC Q20 实测 $C_p$ + 阿基米德密度，分别沿 $\perp$ 和 $\parallel$ 压制方向测量。
- **方向一致性**：**严格同向对比**，并在数据库中拆分为 `perpendicular_to_press` 与 `parallel_to_press` 独立记录。

## 4. 对应综述大纲章节
- §2.4（声子输运与各向异性测试陷阱）、§5.2（过量 Te 液相挤出机理与可重复性）、§9.3（方向标注审计）。
