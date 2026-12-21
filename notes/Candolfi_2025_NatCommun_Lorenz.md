# 文献精读笔记：Candolfi et al. (2025) *Nature Communications* — $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ 的反常低洛伦兹数

## 1. 文献基本信息
- **DOI**: `10.1038/s41467-025-66578-y`
- **标题**: Hidden in plain heat: anomalous Lorenz number in the thermoelectric alloy Bi₀.₄Sb₁.₆Te₃
- **作者**: Christophe Candolfi, Bartlomiej Wiendlocha, Viktoriia Ohorodniichuk, Petr Levinský, Sylvie Migot, Gwladys Steciuk, Ilayda Terzi, Arthur Wieder, Anne Dauscher, Soufiane El Oualid, Bertrand Lenoir
- **期刊与年份**: *Nature Communications*, 2025, 16: 11528
- **年代分类**: `recent_2021_2026`
- **材料形态**: `bulk`
- **PDF 本地路径**: `data/raw/pdfs/BST_2025_10.1038_s41467-025-66578-y.pdf`
- **复核状态**: `in_review`（AI 原文逐页核读抽取，待人工最终签字升级为 `verified`）

## 2. 核心科学问题与范式挑战
1. **核心质疑**：过去十余年大量熔体旋甩（MS）BST 文献借助 Wiedemann–Franz 定律（$\kappa_e = L\sigma T$）推算出极低室温晶格热导率（$\kappa_L < 0.5\text{ W/(m}\cdot\text{K)}$），并归因于纳米晶界与位错强声子散射。
2. **直接实验证据（14 T 强磁场分离 $\kappa_e$ 与 $\kappa_L$）**：
   - 在不依赖 Wiedemann–Franz 定律的前提下，对传统粉末冶金（Ref）与熔体旋甩（MS）两套 $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$ 样品（SPS 773 K, 30 MPa, 5 min，致密度 97%）施加最高 14 T 横向强磁场直接压制 $\kappa_e$。
   - 结果显示 Ref 与 MS 在 $< 70\text{ K}$ 具有几乎一致的实测 $\kappa_L(T)$；结合 Debye–Callaway 外推至 300 K，垂直压制方向 $\kappa_L \approx 0.8\text{--}1.0\text{ W/(m}\cdot\text{K)}$（平行方向 $\approx 0.6\text{--}0.7\text{ W/(m}\cdot\text{K)}$），**并不支持 $< 0.5\text{ W/(m}\cdot\text{K)}$ 的超低 $\kappa_L$ 结论**。
3. **微观物理机制**：
   - 由于非弹性电子–电子小角散射（主导 $< 20\text{ K}$）与非弹性电子–极性光学声子散射（主导 $> 20\text{ K}$ 直至 300 K），实际洛伦兹数 $L(T)$ 显著低于常规 SPB 下限 $1.5 \times 10^{-8}\text{ W}\cdot\Omega/\mathrm{K}^2$（300 K 估算值约 $1.1\text{--}1.5 \times 10^{-8}$，模型值 $\approx 1.25 \times 10^{-8}\text{ W}\cdot\Omega/\mathrm{K}^2$）。
   - 若沿用常规高估的 $L$，会人为高估 $\kappa_e$ 从而人为低估 $\kappa_L$！MS 提升 $ZT$ 的主因很可能是将空穴浓度调至三价带收敛最优点，辅以约 10–15% 的温和 $\kappa_L$ 下降。

## 3. 对本综述与校验脚本的启示
- 在 `physics_check.py` 中，$L < 1.45 \times 10^{-8}$ 触发 `LORENZ_RANGE_WARNING` 而非 `FAIL`，既能提醒常规 SPB 异常，又兼容此类反常非弹性散射物理前沿。

## 4. 对应综述大纲章节
- §2.4（$\kappa_L$ 与 $\kappa_e$ 解耦及洛伦兹数 $L$ 的精确估算）、§5.1–5.2（熔体旋甩降热导机理再审视）。
