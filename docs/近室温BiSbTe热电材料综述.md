# 近室温 p 型 Bi–Sb–Te 热电材料的性能增益如何判定？

**从定向输运、热导分解到器件验证**

## 摘要

层状热电材料的最优制备条件随取样方向、比较基准和目标温区改变。本文以近室温 p 型 Bi–Sb–Te 为对象，在 124 份本地全文中选取 36 篇研究与综述，结合原表复算、曲线积分和器件工况核对，考察材料增益如何传递到器件。对 Bi₀.₄₆Sb₁.₅₄Te₃，在 100 ℃ 以热压为参照，放电等离子烧结样品的热电优值在垂直压轴方向提高 5.8%，在平行方向降低 9.2%。在另一添加实验中，303–483 K 平均热电优值的增幅以商用直烧料为参照时为 27.6%，改用球磨空白后为 19.0%。热导分解的敏感性计算表明，即使实测总热导不变，选择不同的洛伦兹数也可能改变热导余项的相对次序。器件案例进一步显示，材料筛选、峰值功率与最高效率对应的配方或工作条件可能不同。建议在同一研究内保留参照样品、测量轴、温度和负载，以区分实测性能变化与机制推断。

**关键词**　碲化铋锑，热电优值，织构，洛伦兹数，温区平均，热电模块

## 1　为什么同一种工艺会给出相反的结论

将同一配方的 Bi₀.₄₆Sb₁.₅₄Te₃ 分别热压和放电等离子烧结（SPS），哪一种制法能在 100 ℃ 获得更高的热电优值？Kumari 等的原表显示[〔1〕](#ref-1)，沿压制轴测量，热压样品占优。改为垂直压制轴取样，优势转到 SPS 一侧。进一步把测温降到 25 ℃，两个方向的热压样品都占优。在这组实验中，工艺选择取决于切腿方向和使用温度。

近室温 p 型 Bi–Sb–Te 的应用又引入了不同的筛选条件。发电腿沿长度方向经历连续温度变化，单个温点的优势未必覆盖整段工作区间。制冷器能达到多低的冷端温度，还取决于热端温度和负载。材料表中的最高 zT、温区平均 zT、器件的最大温差和峰值功率，分别回答不同的设计问题。

已有综述讨论了织构与缺陷[〔2〕](#ref-2)、复合改性[〔3〕](#ref-3)及从加工到器件的进展[〔4〕](#ref-4)。本文从同一研究内部的样品对照出发，依次考察三件事。首先，固定温度和测试方向后，功率因子与总热导的相对变化能否解释所报增益？其次，改变电子热导估计后，哪些关于晶格散射的解释仍有实验支持？最后，材料筛选中表现较好的配方，是否真正进入器件并经受了目标工况的检验？

图 1 并列展示同温更换工艺与同温区更换参照两种比较。前者检验工艺效果能否跨方向保持，后者确定有多少增益在采用同样的球磨步骤后仍能观察到。

![图 1](../data/processed/manuscript/figures/图1.png)

**图 1**　确定性能增益的两种参照。A 按同一方向比较两条烧结路线[〔1〕](#ref-1)。B 在相同温区比较同一处理组与两种空白[〔5〕](#ref-5)。

## 2　从文献记录到样品对照

### 2.1　以样品和测量条件界定比较对象

同一篇论文可能同时改变原料配比、烧结温度和取样方向。将论文中的最高 zT 赋给某一改性策略，会丢失决定该数值的实验条件。为保留这些条件，本研究在文献和样品两层记录之外，按温度、测试方向和物理量保存测量值。比较组与参照组均保留原文样品标签。用同一零添加样品评价多个配比时，各组共享参照，统计时应保留这种相关性。

本文先在本地可读全文中选取 14 篇原始研究检验比较方法，选择依据包括方向性数据、工艺对照、热导分解方法与器件测试条件。随后按相同问题核读另 110 份本地全文，合计 124 份。原始研究用于构造对照，综述用于追溯来源，模拟和历史资料另列。一个文件可能包含多个批次，一组样品也可能出现在多篇文献中。本文采用目的性选样，比较结果限于具备相应数据的案例，不能由文件数估计某种现象在全领域的发生频率。

本地项目清单含 304 个不同 DOI。其余 180 条没有纳入本轮全文阅读。对 124 份全文，正文选用 14 篇核心研究和 22 篇扩展文献，覆盖方向对照、热导模型、剂量与器件验证。其余 88 份保留在阅读目录。核心研究提供 135 行输运记录和 79 行结构、力学与器件记录，其中一篇局域研究只提供结构与局部热导证据[〔6〕](#ref-6)。图 2 给出各层计数，表 1 列出不同证据可用于哪些比较。

![图 2](../data/processed/manuscript/figures/图2.png)

**图 2**　文献范围与复算计数。上排为本地项目快照，下排为核心研究的首次核算。

**表 1　数据提取与比较规则**

| 分类 | 最低记录要求 | 进入正文的条件 | 暂缓或单列的情形 | 文献 |
| --- | --- | --- | --- | --- |
| 文献和版本 | DOI、题名、页码、原件指纹 | 按本地版本回查图表与方法 | 作者稿用稿内页码，二手表不作独立实验 | [〔7〕](#ref-7)[〔3〕](#ref-3) |
| 样品与参照 | 批次、名义和实测组成、处理历史 | 每次明确替换了哪一步工艺 | 原料或成分同时改变时只比较整套流程 | [〔5〕](#ref-5)[〔8〕](#ref-8) |
| 方向 | 参考轴与电流、热流方向 | 同向计算 zT，换方向时保持样品不变 | 未知方向只核算术，跨向组合仅用于偏差示例 | [〔9〕](#ref-9)[〔10〕](#ref-10) |
| 测量温度 | 原单位、绝对温度、烧结温度 | 同温或区间内标明插值 | 室温未定值、25 ℃、300 K 分列 | [〔11〕](#ref-11)[〔12〕](#ref-12) |
| 工作温区 | 上下限、温点、平均算法 | 原报、柱高和积分分别登记 | 曲线缺端点时缩窗，不向外推 | [〔13〕](#ref-13)[〔14〕](#ref-14) |
| 热导分解 | 总热导、热容、L 来源、双极项 | 保留模型假设和适用温区 | 局域值或余项不代入宏观 zT 分母 | [〔6〕](#ref-6)[〔15〕](#ref-15) |
| 模块和单腿 | p 腿配方、n 腿、对数、端温、负载 | 实测功率和效率各列工作条件 | 同文不同配方、模型和老化分别列示 | [〔16〕](#ref-16)[〔17〕](#ref-17) |
| 薄膜与织物 | 膜面方向、基底、热导试样、面积 | 同一层同向测量优先 | 压片代理或从穿面换算的结果单列 | [〔18〕](#ref-18)[〔19〕](#ref-19)[〔20〕](#ref-20) |

表注　完整的 DOI、页码与原件位置见引文复核表。

### 2.2　将温度、方向与物理量同时对齐

以 S 表示 Seebeck 系数、σ 表示电导率、κ总表示总热导率，功率因子 PF = S²σ。在绝对温度 T 和方向 d 上，热电优值为

**zT(d) = S(d)² σ(d) T / κ总(d)**　（1）

对于单轴压制的块体，下标 ∥ 和 ⊥ 分别表示平行和垂直压制轴。生长轴、增材制造构建轴和薄膜法向各有独立定义。只有原文给出了相应几何关系，才可将这些方向映射到晶体学方位。用于测量电导率的条形试样和用于测量热扩散率的片状试样可以具有不同外形，关键是电流和热流相对于样品参考轴的方向是否一致。

这一要求对薄壁打印件尤为重要。Pindel 等[〔9〕](#ref-9)受试件厚度限制，在面内测量打印件的电输运，沿构建方向测量热扩散率。作者据此给出的两组 zT 为估计值。它们可以说明当前构型下的测试限制，不能直接与同向测量的压制样品组成工艺增益对照。

温度也需要逐项辨认。Bhatt 等[〔21〕](#ref-21)的球磨样品在约 303 K 的功率因子和总热导约为 2.4 mW/(m·K²)和 2.0 W/(m·K)，对应 zT 约 0.36。若代入该样品在较高温度附近达到的约 0.50进行核对，就会形成明显偏差。匹配首个温度点后，复算结果与 zT 曲线接近。这个例子表明，算术核对能发现数据摘录中的错位，测试方向仍需通过实验方法独立确认。

为区分取整与取数偏差，本文把复算值相对原值的绝对偏差超过 5% 设为回查条件。该条件不能代替实验不确定度。首次 85 项核算中，功率因子 24 项、zT 51 项、电导率 10 项。13 项 zT 缺少明确方向，仅检查算术。三项超过回查线，其中一项以 350 K 同温插值后由约 6.0% 降至 3.3%[〔10〕](#ref-10)。另外两项分别涉及平行压轴方向的 Hall 电导率和 0.07 wt% Cu 器件腿的功率因子，差异约为 19.1% 和 6.7%[〔22〕](#ref-22)[〔14〕](#ref-14)。按原表末位取整仍无法使两组数值重合，后文不据此作定量归因。

### 2.3　固定温度的相对增益与工作温区

设 R 表示同温度下比较组与参照组之比。用总热导和功率因子分别构造比值，则

**R(zT) = R(PF) / R(κ总)**　（2）

因此，功率因子增幅只有超过总热导增幅，才会带来同温 zT 提升。方向比较可采用同一压坯的另一方向为参照。考察工艺或添加量时，则需固定比较双方的测试方向。若分母为缺失值或测量方向不明，仅列出原始报告值和限制。

对工作温区，采用温度积分平均值，并另列作者原报值、峰值与峰温。区间平均值取 zT 对温度的积分除以区间宽度。以相邻两点 zT 的算术平均乘温差，再沿温度轴求和。计算起止点均须落在测量覆盖区间内。当图示端点只能定位到最近的温度刻度时，按名义网格作一致性检查，结果与原始数值表的积分分列。区间平均 zT 衡量材料在给定温窗的表现。要评价实际发电效率，还须知道冷热端、负载及热流。

### 2.4　处理组相同，参照组能改变结论多少

Qu 等[〔5〕](#ref-5)对 Bi₀.₄Sb₁.₆Te₃ 商用粉设置了两种空白。直接烧结的样品在 303–483 K 的平均 zT 为 0.98，先球磨再烧结的空白为 1.05。加入 0.15 wt% AgSbTe₂ 并球磨烧结后，平均值达到 1.25。若从直接烧结改用整套流程，增幅约为 27.6%。若原流程已经包含球磨，加料后的增幅约为 19.0%。两个比例共用同一个处理组，不能合并为两次独立验证。

在 303 K，比较两种空白时，总热导由 1.45 降至 1.17 W/(m·K)。两组均未加料。因此，判断添加物的作用时应优先采用球磨空白。两种空白的峰温均为 363 K，加料后移至 393 K。比较峰值还会混入温度的变化。

这种温度偏移也影响对二手汇总表的解读。从 Zhuang 等的四张表中摘出的 31 行 p 型比较[〔3〕](#ref-3)涉及 30 个引文号，其中 15 行峰温上移，7 行下移。其余 9 行虽然峰温一致，仍须回查样品和测试方向。以 Cu₈GeSe₆ 为例，综述表 3 将 1.30 标在 350 K，Tong 等原图 4 和结论[〔23〕](#ref-23)则给出 375 K。该行在综述中标为第 89 号，卷页与 Tong 等相符的书目却是第 88 号。本文采用原研究中能定位到样品的温度，对七行此类疑点同时记录原编号与候选出处，未据此改动其他条目。

## 3　织构如何改变功率因子与总热导之间的平衡

### 3.1　同一参考轴下的两种结果

在图 1A 对应的研究中[〔1〕](#ref-1)，两种工艺都在 420 ℃ 致密化。热压条件为 200 MPa、30 min，SPS 为 50 MPa、5 min。以热压为参照，在 100 ℃ 时，垂直压轴方向的功率因子提高约 5.0%，总热导降低约 0.7%，zT 从 1.0994 增至 1.1633。平行压轴方向的功率因子只提高约 0.3%，总热导却提高约 10.4%，zT 从 1.0906 降至 0.9908。到 200 ℃，两个方向的 SPS 样品都超过热压样品。七个温点只能限定相对增益变号的区间。压力、保温时间及模具材料随路线一起改变，也限制了对脉冲电流作用的判断。

Иванова 等[〔11〕](#ref-11)提供了另一种可复核的比较。5500 rpm 甩带后热压的样品在室温下，平行和垂直压轴方向的功率因子分别约为 3.75 和 2.98 mW/(m·K²)，总热导分别为 1.34 和 1.33 W/(m·K)。同温比值中的温度可以约去，平行方向的 zT 因而约高 25%。室温的确切数值未给出，这一结果可用于方向比较，不能并入严格的 300 K 绝对值表。两方向在 367 K 和 365 K 的峰值另列。

Poudel 等[〔24〕](#ref-24)沿热压圆片轴向和盘面切取试样，报告单项输运参数可相差约 5%，但最终 zT 近似各向同性。这提示各向异性应在具体物理量和温度上判断。即使电导已有明显方向差异，若热导同步变化，两个方向的 zT 仍可能相近。

在 Pindel 等的脉冲电流烧结（PECS）样品[〔9〕](#ref-9)中，垂直压制轴方向的电导较高。尽管该方向的 Seebeck 系数较低，功率因子仍比平行方向高约 30%。然而，总热导同时提高约 64%，使垂直方向 zT 比平行方向低约 21%。在约 425 K，两个方向的 zT 仍以平行方向较高。

Madavali 等的热压块体[〔22〕](#ref-22)呈现不同结果。约 300 K 时，垂直方向功率因子提高约 25%，总热导只提高约 9%，垂直方向 zT 因而高约 13%。在 350 K 附近，垂直方向 zT 约为 1.20，平行方向约为 1.01。该工作的力学测试还表明，抗压强度和显微硬度较高的方向与 zT 较高的方向并不重合。这一差别使切腿方向成为器件设计时需要同时考虑的热电与力学变量。

秦逸晗等的结果[〔12〕](#ref-12)则显示，按两个方向分别寻找最高值会掩盖取样差异。723 K 烧结样品的垂直方向和 743 K 烧结样品的平行方向均可达到 1.30，两个峰温相差 50 K。前者的优势在于较低的热导，后者则有较高的功率因子。相等的峰值来自不同压坯和工作温度，不能据此判定同一压坯各向同性。

![图 3](../data/processed/manuscript/figures/图3.png)

**图 3**　同温功率因子比与总热导比。A 来自原表[〔1〕](#ref-1)，B 来自曲线估读[〔9〕](#ref-9)[〔22〕](#ref-22)。分面内以相同方向或相同工艺作为参照。

图 3 将改变烧结工艺和改变测量方向分开。在同一温度下，若总热导的增幅大于功率因子的增幅，点落在对角线下方。Pindel 和 Madavali 的比较在第二个温点仍分居对角线两侧。将曲线估读全部去掉，Kumari 等的原表仍保留了 100 ℃ 的反向结果。将同一试样的两个温点当成两次独立重复，则会高估证据的独立性。

### 3.2　把液相诱导的取向变化与缺陷散射分开

Deng 等[〔10〕](#ref-10)观察到，过量 Te 在压制过程中被挤出，最终样品中同时出现晶粒择优取向和晶界位错。增加过量 Te 后，垂直方向和沿压制轴方向的总热导变化趋势不同。对约 350 K 的25 wt%样品，若固定垂直方向功率因子，将分母从该方向的约 1.01换成平行方向的约 0.74 W/(m·K)，表观 zT 将增加约 36%。这一计算重现了作者刻意设置的跨方向示例，其用途是量化组合不同方向数据的影响。

这项结果也界定了复核 Kim 等[〔25〕](#ref-25)工作时可以作出的判断。位错阵列、较低的分解晶格热导和较高的 zT 分别来自显微观察、热导分解和输运测量。即使后续研究观察到相似的晶界缺陷，材料的织构和电热测量路径仍可能不同。仅靠另一批样品的跨向组合，无法判断原研究实际采用的切样路径。下一节将进一步讨论，固定测量方向后，电子热导的估计如何影响对晶格散射的解释。

## 4　总热导下降能在多大程度上归因于晶格散射

### 4.1　从局部缺陷到整块样品的热流

在富 Te 的 Bi–Sb–Te 中，Kim 等[〔25〕](#ref-25)观察到晶界位错阵列，Deng 等[〔10〕](#ref-10)进一步显示液相挤出伴随取向变化。要从这些观察推算位错降低了多少热导，至少需要知道热流相对晶粒和缺陷的方向。用压坯的两个切面作对照，晶粒取向相对热流的分布也随之改变。

Siqi Liu 等[〔6〕](#ref-6)将同一区域的成分图与扫描热探针结果配准。富 Bi 和富 Sb 区域之间的成分梯度具有局部方向，额外半原子面也有取向偏好。跨越多个区域后，成分分布较随机的区域表现出较低的局域热导。这里有一个直接的尺度限制。探针的空间分辨率约 20 μm，单个梯度区仅约 4.5 μm。因此，热图支持区域尺度的关联，无法给单个梯度区分配独立的热阻，更不能把色标两端当作两组块体的平均热导。

其他工艺提供了检验这一解释的机会。Zhou 等[〔26〕](#ref-26)用正电子寿命及显微表征追踪重熔后微孔和位错的变化，Te 挥发与载流子浓度也随处理改变。Keshavarz 等[〔27〕](#ref-27)在整体成分固定的热挤压系列中观察到，复合后功率因子大体保留，总热导反而提高。因而，在判断新界面的贡献时，还应核对相分离是否改变了原有的固溶散射，以及不同位置的晶粒尺寸和致密度是否可比。

### 4.2　电子热导的估计决定剩余项的含义

以洛伦兹数 L 估计电子热导，余项可写为

**κ余 = κ总 − LσT**　（3）

当电子项只计入单极载流子贡献时，余项仍包含晶格和双极热导。电导率和温度固定时，余项变化为 −σTΔL。以假设的 300 K、1000 S/cm 为例，L 增加 0.4 × 10⁻⁸ W·Ω/K²，余项减少 0.12 W/(m·K)。这项灵敏度计算没有改变实测总热导，以实测分量算出的 zT 也保持不变。

Candolfi 等[〔15〕](#ref-15)用最高 14 T 的磁场约束低温热导，再向室温外推。参照样和熔体旋甩样达到高场近似条件的温度范围有别，外推结果又受拟合边界影响。两组允许的室温晶格热导范围存在重叠。判断纳米化是否进一步降低晶格热导，需要保留各自的外推条件，不能把某一组的 L 直接移用于其他成分。

钟文龙等[〔28〕](#ref-28)的 Se 固溶系列说明了这种区分的实际意义。在 Bi₀.₄Sb₁.₆Te₃₋ᵧSeᵧ 中，y 为 0、0.03、0.12 时，324 K 的晶格与双极热导之和依次为 0.46、0.38、0.50 W/(m·K)。低添加组的合项下降约 17%，高添加组则超过空白。三组在 220 K 的 zT 依次为 0.80、0.93 和 0.68。低剂量下热导合项降低而 zT 提高，高剂量下两者的变化均反向。两项测温相差 104 K，不能用前一组的降幅分解后一组的收益。该例保留为温度趋势证据，取样方向仍需核准。

### 4.3　热导余项的次序在什么条件下会改变

以图 1 的 100 ℃ 数据为例[〔1〕](#ref-1)，定义差值为 SPS 减热压。令两种工艺共用一个 L，并使其在 1.2 至 2.0 × 10⁻⁸ W·Ω/K² 之间变化。垂直压轴的余项差由 −0.024 降至 −0.036 W/(m·K)，平行压轴由 +0.073 降至 +0.063 W/(m·K)。两方向各自的正负号均保持稳定（图 4）。

去掉共用 L 的假设，结果就不同。固定热压样品的 L 为 1.6 × 10⁻⁸ W·Ω/K²，而让 SPS 样品的 L 降至 1.4 × 10⁻⁸ W·Ω/K²，垂直方向的余项差从 −0.030 变为约 +0.0025 W/(m·K)。这组假设值接近差值为零的边界，只说明排序依赖模型，不能推断两组真实的 L 恰好相差这一数值。判断晶格散射是否增强，至少应检验两组样品能否采用相同的洛伦兹数或载流子散射假设。

![图 4](../data/processed/manuscript/figures/图4.png)

**图 4**　测量尺度和热导模型。A 对比成分梯度与探针分辨率[〔6〕](#ref-6)。B 采用同一假设 L 重新计算余项差[〔1〕](#ref-1)。

表 2 中，Qu 等假设室温双极项可忽略，再按 1/T 估计晶格项[〔5〕](#ref-5)。Lee 等采用含常数项的外推式 a/T + b[〔14〕](#ref-14)。两种方法都会把外推残差带入双极项。若直接合并两个系列的“晶格热导”，拟合边界的影响也会进入材料比较。

**表 2　热导率取得方式及分解假设**

| 文献 | 方向 | 热容或热导取得方式 | 电子项或 L 来源 | 双极项处理与可支持的结论 |
| --- | --- | --- | --- | --- |
| [〔1〕](#ref-1) | ⊥、∥压轴 | DP，p 型固定 0.19 J/(g·K) | SPB，声学声子散射 | κPh 按扣除电子项后的余项处理 |
| [〔10〕](#ref-10) | ⊥、∥压轴 | DSC Q20 | SPB，L 约 1.5–1.6 | 图 4C 为垂直方向余项。跨向 zT 不纳入 |
| [〔22〕](#ref-22) | ⊥、∥压轴 | DSC 8000 | 列 SPB 及 S 的经验式 | 按电子与晶格二项分解，未单列双极项 |
| [〔15〕](#ref-15) | 主分析 ⊥压轴 | TTO 测热导，磁场最高 14 T | 低温磁热导约束后外推 | 室温估值随外推条件改变，不能移用于其他试样 |
| [〔13〕](#ref-13) | ⊥压轴 | DP，按成分估计 | SPB，由 S 推算 | 图 4c 明示含晶格与双极两项 |
| [〔28〕](#ref-28) | 切向待核 | Q2000 测热容 | 声学散射、SPB | 取中文正文的晶格与双极合项 |
| [〔5〕](#ref-5) | ⊥压轴 | LFA 467，热容来源未确认 | SPB | 假设室温双极项可忽略、晶格项正比于 1/T，再由差值估计双极项 |
| [〔14〕](#ref-14) | ∥压轴 | DSC 与激光闪射 | SPB | 按 a/T + b 外推晶格项，双极项取差 |
| [〔29〕](#ref-29) | ⊥压轴 | DP 与激光闪射 | S 的经验式 | 图 7 分列晶格项与双极项。保留模型依赖性 |
| [〔26〕](#ref-26) | ∥超重力场 | DSC 404-F3 | SPB，假设少数载流子导电贡献小 | 图 2e 的晶格项依赖模型，不能直接分配微孔贡献 |

表注　DP 为杜隆–珀蒂近似，DSC 为差示扫描量热，SPB 为单抛物带模型，TTO 为热输运测量选件。L 的数值单位为 10⁻⁸ W·Ω/K²。

## 5　从单点优势到工作温区

### 5.1　把成分筛选与工艺筛选拆开

同一批原料采用不同的混粉比例，仍可能同时改变粒径和成分。Dharmaiah 等[〔8〕](#ref-8)的粗粉含 0.05 wt% Cu，细粉由另制的基体球磨得到。粗细比 80∶20 的配方在 350 K 达到 zT 1.16，300–500 K 平均为 1.12。沿压轴的电热测试使这一配方比较成立，但若要单独识别粒径贡献，还需保持两种粉末的 Cu 含量一致。与之相对，第 2.4 节的球磨空白[〔5〕](#ref-5)提供了相同加工历史下的加料参照。

Tan 等[〔13〕](#ref-13)在垂直压轴方向考察 Sb₂Si₂Te₆ 添加量。室温下，0.5 和 1 mol% 两组的功率因子分别为 42.07 和 41.09 μW/(cm·K²)。到 373 K，基体、0.5、1 及 2 mol% 对应的 zT 约为 1.04、1.30、1.35 和 1.30。以基体为参照，1 mol% 组提高约 30%。考虑作者给出的约 ±10% 的 zT 不确定度，邻近配方之间 0.05 的点值差距不足以确定唯一最优剂量。

等离子辅助球磨（PBM）系列进一步说明共享参照的作用。Duo Liu 等在名义 Bi₀.₄Sb₁.₆Te₃₊ₓ 中先固定 x = 0 改变球磨方式，再在 PBM 路线内增加 Te[〔29〕](#ref-29)。约 300 K 的 zT 从常规球磨样品的 0.85 增至 PBM 空白的 1.07，x = 0.3 时约为 1.17。第二次比较沿用了第一次的处理样品，不能把两次增幅相加。另一方面，Zhou 等的重熔样品在保温 1 min 与 10 min 后实测组成已有差异[〔26〕](#ref-26)。图估 zT 相差约 4% 的结果只能用于说明保温条件改变后观察到的变化。

**表 3　研究内部的样品对照**

| 文献 | 比较组 / 参照组 | 方向 | 条件 | 比较值 / 参照值 | 变化 % |
| --- | --- | --- | --- | --- | --- |
| [〔1〕](#ref-1) | SPS A / HP A | ⊥压轴 | 100 ℃ zT | 1.1633 / 1.0994 | +5.81 |
| [〔1〕](#ref-1) | SPS C / HP C | ∥压轴 | 100 ℃ zT | 0.9908 / 1.0906 | -9.15 |
| [〔5〕](#ref-5) | 球磨并加 0.15 wt% AgSbTe₂ / 商用直烧 | ⊥压轴 | 303–483 K 平均 zT | 1.25 / 0.98 | +27.55 |
| [〔5〕](#ref-5) | 球磨并加 0.15 wt% AgSbTe₂ / 球磨空白 | ⊥压轴 | 303–483 K 平均 zT | 1.25 / 1.05 | +19.05 |
| [〔9〕](#ref-9) | PECS 垂直 / PECS 平行 | ⊥/∥压轴 | 约 300 K zT | 0.49 / 0.62 | -20.97 |
| [〔22〕](#ref-22) | 热压垂直 / 热压平行 | ⊥/∥压轴 | 约 300 K zT | 1.03 / 0.91 | +13.19 |
| [〔29〕](#ref-29) | PBM，x = 0 / BM，x = 0 | ⊥压轴 | 约 300 K zT | 1.07 / 0.85 | +25.88 |
| [〔29〕](#ref-29) | PBM，x = 0.3 / PBM，x = 0 | ⊥压轴 | 约 300 K zT | 1.17 / 1.07 | +9.35 |
| [〔26〕](#ref-26) | 重熔 10 min / 重熔 1 min | ∥超重力场 | 约 300 K zT | 1.74 / 1.67 | +4.19 |
| [〔13〕](#ref-13) | 1 mol% Sb₂Si₂Te₆ / 基体 | ⊥压轴 | 373 K zT | 1.35 / 1.04 | +29.81 |
| [〔13〕](#ref-13) | 1 mol% Sb₂Si₂Te₆ / 基体 | ⊥压轴 | 300–473 K 平均 zT | 1.21 / 0.88 | +37.50 |
| [〔28〕](#ref-28) | Se，y = 0.03 / y = 0 | 方向待核 | 220 K zT | 0.93 / 0.80 | +16.25 |
| [〔28〕](#ref-28) | Se，y = 0.12 / y = 0 | 方向待核 | 220 K zT | 0.68 / 0.80 | -15.00 |

表注　两列依次为比较组和参照组的值。变化按未提前取整的比值计算，图估数据仅表示量级。x、y 按各原文定义。

### 5.2　峰温移动时如何选择配方

Ma 等[〔30〕](#ref-30)在相同球磨和烧结条件下改变 Bi 含量。Bi₀.₄Sb₁.₆Te₃ 在 360 K 达到系列最高峰 1.16，Bi₀.₃Sb₁.₇Te₃ 在 400 K 达到 1.14。若评价整个 300–500 K 区间，后者以 1.06 获得该系列最高的平均 zT。另一个八种金属添加的系列[〔31〕](#ref-31)中，Mo、Cu 组在 300–440 K 偏低，至 440–480 K 才略占优势。若设备大部分时间工作在温区低端，采用峰值筛选就可能保留低温表现较差的配方。

区间平均值本身也要保留端点和取值方式。Tan 等报告[〔13〕](#ref-13)基体与 1 mol% 组在 300–473 K 的平均 zT 分别为 0.88、1.21。从该文图 5a 的两条曲线各读取八点，首点约在 303 K，按实际覆盖范围积分得到约 0.90、1.23。两种口径均支持该组的温区优势，差值中同时包含读图误差和温区差异。

在 Qin 等给出的 Bi₀.₄Sb₁.₆Te₃₊δ 缺 Te 系列中（原图 4f）[〔32〕](#ref-32)，δ = −0.03 组在 30–250 ℃ 的十个估读点最高约 1.01，梯形积分平均约 0.90，正文给出的均值为 1.07。相邻 δ = −0.02 组则估得 1.07，接近原报 1.06。由于无法由图文确定差异的来源，本文保留两组原始记录，将该系列排除在剂量优选之外。

### 5.3　曲线与柱图能否相互复现

图 5 选取三个覆盖相同名义温区的实例。PBM 加 Te 样品和重熔 1 min 样品的九点积分分别约为 1.23、1.66，与正文或柱图接近[〔29〕](#ref-29)[〔26〕](#ref-26)。Lee 等未掺杂样品的五点积分约为 0.73，低于柱图约 1.02 的读数[〔14〕](#ref-14)。该曲线在 400 K 以后持续下降，不能以 300 K 的首点代替全程均值。即使把五个点全部提高 0.02，积分也只升至约 0.75。这里的 0.02 是人为扰动，不能排除样品标签或计算区间不同的可能。

![图 5](../data/processed/manuscript/figures/图5.png)

**图 5**　三个名义 300–500 K 窗口内的 zT 积分复核。A、B、C 分别对应球磨加 Te[〔29〕](#ref-29)、超重力重熔[〔26〕](#ref-26)和未掺杂块体[〔14〕](#ref-14)。

## 6　材料优势能否延伸到器件

### 6.1　先核对进入器件的配方

Zheng 等[〔33〕](#ref-33)的热引燃系列中，x = 0.4 和 0.5 的 BiₓSb₂₋ₓTe₃ 在 298–523 K 的平均 zT 分别为 1.02 和 0.86。温差 250 K 下达到 5.2% 效率的组件采用 x = 0.5。Deng 等的 ZnTe 系列[〔7〕](#ref-7)也有类似区别。甩带样品 x = 0.015 的 300–500 K 平均 zT 为 1.20，71 对模块采用的 p 腿却是 x = 0.01。这个模块在冷端 33 ℃、温差 250 K 时输出 3.25 W，效率为 5.0%。把组件结果接到材料筛选表中最高的一行，会为未经装配验证的配方赋予器件表现。

单腿测试可以更直接地核实试样身份。Tan 等把测过 S 和 σ 的同一试条两端镀 Ni 后装成单腿，温差 164 K 时峰值功率 6.96 mW，最高效率约 5.4%[〔13〕](#ref-13)。这一步仍未包含 n 腿。Zhou 等将重熔样品与商用 n 腿配成 127 对，在热端 473 K、冷端 289 K 时测得 5.5 W 和最高效率 6.4%[〔26〕](#ref-26)。从单腿到模块，热端、几何、接触和配对材料同时变化，不能用两项结果之比表示放大收益。

### 6.2　最大功率、最高效率和最低冷端各有测试条件

Jin 等[〔16〕](#ref-16)以添加 0.50 mol% CsPbI₃ 的 p 型材料分别组装发电与制冷器件。两对发电组件搭配 Mg₃Sb₀.₈Bi₁.₂，在热端 523 K、温差 225 K 下（冷端据此推算为 298 K），最大功率 0.12 W 出现在 1.50 A，最高效率 7.3% 出现在 1.25 A。如果只保留这两个极值，会让读者误以为同一负载能同时实现二者。

七对制冷器件改用商用 Bi₂Te₂.₇Se₀.₃ 作 n 腿。按图 6A 的三组温差反推[〔16〕](#ref-16)，冷端依次为 234、252 和 266 K。热端由 298 K 上升至 347 K 时，最大温差增加 17 K，对应的冷端却升高 32 K。对于需要达到指定冷端温度的任务，应在相同热端及热负载下比较。离开这些条件，单独给出 81 K 无法说明最低可达温度。

同样达到 81 K 温差的还有 Kim 等的 127 对制冷器[〔25〕](#ref-25)。其热端为 300 K，推算冷端为 219 K。两台装置仅热端就相差 47 K，且 n 腿与对数均不同。选型还需冷端热负载和输入功率。相同端差也不足以比较制冷量或性能系数。

![图 6](../data/processed/manuscript/figures/图6.png)

**图 6**　由材料试样到器件工况的变量。下排分别对应七对制冷与两对发电模块[〔16〕](#ref-16)。

### 6.3　把材料老化和接触退化分别测量

Cao 等[〔17〕](#ref-17)对区熔材料分别采用 0 和 3 wt% 过量 Te。富 Te 样品的峰值由参照组的 0.94 提高至 1.11，峰温由 393 K 移至 343 K，退火后峰值约为 0.98。用退火后的材料制成器件，在热端 250 ℃、冷端 50 ℃ 下运行 1000 h，富 Te 组交流电阻变化约 11%，对照组为 5.07%。富 Te 组在 Ni 接触区观察到孔洞。仅凭整机电阻变化，还无法分配腿材与接触界面各自的贡献。

Min Liu 等[〔34〕](#ref-34)将 Ti 阻挡层引入单腿接头，在冷端 298 K、热端 506 K 测得峰功率约 16 mW、峰效率 6.2%。该工作另有 500 K 下最长 400 h 的接头老化试验。单腿输出、接头老化及约十天的器件稳定性测试各有时间尺度，不能将其中最长的时长用作连续输出纪录。

### 6.4　柔性和薄膜器件中的热流路径

Shin 等[〔18〕](#ref-18)在玻璃织物上印刷 p 型材料。300 K 时，面内 S 为 209 μV/K，σ 为 639 S/cm，配合面内热导 1.29 W/(m·K)，复算 zT 为 0.649，与表中 0.65 一致。正文另报 0.68。若误将穿面热导 1.06 W/(m·K) 代入，所得值会升至约 0.79。另有研究使用由其他方向换算的热导[〔19〕](#ref-19)或另制压片的热导[〔20〕](#ref-20)，此类估值需注明替代路径。

即使各项材料参数同向，外加温差也可能只有一小部分落在热电腿上。两项二元薄膜器件研究均采用 242 对热电腿。单层结构[〔35〕](#ref-35)外部温差 22.3 K，腿上估计约 2.14 K。双层结构[〔36〕](#ref-36)相应为 25.9 K 和 3.51 K。按作者估算值换算，所占比例约为 9.6% 和 13.6%。两者的外部条件不同，这里只用来说明有效温差的量级。比较功率密度时还需标明面积分母，将腿截面与器件占地分列。

### 6.5　模型与模块之间的比较边界

Kumari 等对 200 对热电腿的有限元设计进行模拟，模型 F 在温差 120 K 时给出 2.51 W 和 3.58%[〔1〕](#ref-1)。这组数值适合评估模型中的接触和附加层损耗。对已有样机，Lee 等在温差 200 K 下用 0.05 和 0.07 wt% Cu 材料分别测得 6.91 W 与 6.84 W[〔14〕](#ref-14)。两者只相差约 1%，不足以仅凭材料表中的最优掺量确定工程优先级。表 4 把每种配置及其可比较条件分别列出。

**表 4　器件工况、实测输出与模拟边界**

| 文献 | 类型与对数 | p 腿或配方 | 热端 / 冷端 | 结果 |
| --- | --- | --- | --- | --- |
| [〔13〕](#ref-13) | 单腿实测 | 1 mol% Sb₂Si₂Te₆ | ΔT 164 | 6.96 mW，5.4% |
| [〔34〕](#ref-34) | 单腿实测 | Bi₀.₅Sb₁.₅Te₃ | 506 / 298 | 16 mW，6.2% |
| [〔7〕](#ref-7) | 模块实测 71 对 | 甩带 ZnTe，x = 0.01 | 556.15 / 306.15 | 3.25 W，5.0% |
| [〔33〕](#ref-33) | 模块实测 71 对 | Bi₀.₅Sb₁.₅Te₃ | ΔT 250 | 5.2% |
| [〔26〕](#ref-26) | 模块实测 127 对 | BST-1 | 473 / 289 | 5.5 W，6.4% |
| [〔14〕](#ref-14) | 模块实测 127 对 | Cu 0.05 wt% | ΔT 200 | 6.91 W |
| [〔14〕](#ref-14) | 模块实测 127 对 | Cu 0.07 wt% | ΔT 200 | 6.84 W |
| [〔16〕](#ref-16) | 发电实测 2 对 | 0.50 mol% CsPbI₃ | 523 / 298 | 0.12 W，1.50 A |
| [〔16〕](#ref-16) | 发电实测 2 对 | 0.50 mol% CsPbI₃ | 523 / 298 | 7.3%，1.25 A |
| [〔25〕](#ref-25) | 制冷实测 127 对 | Te-MS | 300 / 219 | ΔT 81 K |
| [〔16〕](#ref-16) | 制冷实测 7 对 | 0.50 mol% CsPbI₃ | 298 / 234 | ΔT 64 K |
| [〔16〕](#ref-16) | 制冷实测 7 对 | 0.50 mol% CsPbI₃ | 323 / 252 | ΔT 71 K |
| [〔16〕](#ref-16) | 制冷实测 7 对 | 0.50 mol% CsPbI₃ | 347 / 266 | ΔT 81 K |
| [〔17〕](#ref-17) | 老化实测 | 0 wt% 过量 Te | 523.15 / 323.15 | 1000 h 交流电阻变化 5.07% |
| [〔17〕](#ref-17) | 老化实测 | 3 wt% 过量 Te | 523.15 / 323.15 | 1000 h 交流电阻变化约 11% |
| [〔1〕](#ref-1) | 有限元模拟 200 对 | Bi₀.₄₆Sb₁.₅₄Te₃ | 423.15 / 303.15 | 2.51 W，3.58% |

表注　端温与端差以 K 计。只列端差时用 ΔT 表示。制冷冷端由热端和端差推算。功率与效率分别取峰值，未假定同一负载。完整条件见数据表。

## 7　结论与验证方向

本综述采用目的性样本。剔除图估后，工艺增益的方向反转及不同参照造成的增幅差异仍有原表和原图标值支持[〔1〕](#ref-1)[〔5〕](#ref-5)。排除模型热导后，可直接比较同向总热导和 zT，但关于声子散射份额的结论需进一步收窄。若只保留实际装置，还需排除纯模拟、单腿对模块的替代以及未进入装配的配方。

这些结果给出了一条实际的判断顺序。面向特定工况筛选材料，先固定热流方向和工作温区，再以同工艺空白估算增益。解释热导变化时，应同时报告模型变化能否颠倒余项的次序。最终，沿拟采用的方向切腿，把功率、效率或冷端温度对应到明确的工作点。

最能区分现有解释的实验可从同一批原料开始。每种工艺制备独立重复压坯，测定实际成分与密度，沿平行、垂直压轴两个方向成对切取电热试样，在相同温度网格上测量。保留独立热容数据，报告改变 L 的取值后各组热导余项的次序是否稳定。最后从已测压坯中按标记方向切腿，固定 n 腿、几何尺寸和接触工艺，在同一热负载下分别记录老化前后的腿材电阻、接触电阻和模块输出。这样才能追踪材料收益从哪个环节开始减弱。

## 参考文献

<a id="ref-1"></a>〔1〕 Nirma Kumari, Jaywan Chung, Seunghyun Oh, et al. Reference compositions for bismuth telluride thermoelectric materials for low-temperature power generation. *Science and Technology of Advanced Materials: Methods* (2025), 5, 2586299. [doi:10.1080/27660400.2025.2586299](https://doi.org/10.1080/27660400.2025.2586299)

<a id="ref-2"></a>〔2〕 Qing Shi, Juan Li, Xuanwei Zhao, et al. Comprehensive Insight into p-Type Bi2Te3-Based Thermoelectrics near Room Temperature. *ACS Applied Materials & Interfaces* (2022), 14, 49425–49445. [doi:10.1021/acsami.2c13109](https://doi.org/10.1021/acsami.2c13109)

<a id="ref-3"></a>〔3〕 Hua‐Lu Zhuang, Jincheng Yu, Jing‐Feng Li. Nanocomposite Strategy toward Enhanced Thermoelectric Performance in Bismuth Telluride. *Small Science* (2025), 5, 2400284. [doi:10.1002/smsc.202400284](https://doi.org/10.1002/smsc.202400284)

<a id="ref-4"></a>〔4〕 Weng Pin Wong, George Elsa, Muhammad Norhaffis Mustafa, et al. Bismuth telluride-based thermoelectric generators: Advances in synthesis, performance enhancement, and device applications. *Journal of Power Sources* (2025), 653, 237722. [doi:10.1016/j.jpowsour.2025.237722](https://doi.org/10.1016/j.jpowsour.2025.237722)

<a id="ref-5"></a>〔5〕 Xiang Qu, Xiangbin Chen, Tian Yu, et al. Synergistic Suppression of Bipolar Effect and Lattice Thermal Conductivity Leading to High Average Figure of Merit in Bi0.4Sb1.6Te3 Materials through Alloying with AgSbTe2. *ACS Applied Materials & Interfaces* (2024), 16, 62347–62357. [doi:10.1021/acsami.4c12307](https://doi.org/10.1021/acsami.4c12307)

<a id="ref-6"></a>〔6〕 Siqi Liu, Wei‐Di Liu, Wanyu Lyu, et al. Alignment of edge dislocations – the reason lying behind composition inhomogeneity induced low thermal conductivity. *Nature Communications* (2025), 16, 9775. [doi:10.1038/s41467-025-64749-5](https://doi.org/10.1038/s41467-025-64749-5)

<a id="ref-7"></a>〔7〕 Rigui Deng, Xianli Su, Shiqiang Hao, et al. High thermoelectric performance in Bi0.46Sb1.54Te3 nanostructured with ZnTe. *Energy & Environmental Science* (2018), 11, 1520–1535. [doi:10.1039/c8ee00290h](https://doi.org/10.1039/c8ee00290h)

<a id="ref-8"></a>〔8〕 Peyala Dharmaiah, Dae-Hyeon Kim, Jin-gu Kwon, et al. Optimization of mixed grain size structure for enhancement of thermoelectric figure of merit in p-type BiSbTe-based alloys. *Journal of Materials Science* (2022), 57, 18131–18141. [doi:10.1007/s10853-022-07532-x](https://doi.org/10.1007/s10853-022-07532-x)

<a id="ref-9"></a>〔9〕 Mateusz Pindel, Taras Parashchuk, Piotr Ledwig, et al. Comparative PECS and LPBF Processing of Bi0.5Sb1.5Te3: Microstructure, Texture, and Thermoelectric Performance. *ACS Applied Materials & Interfaces* (2026), 18, 60680–60693. [doi:10.1021/acsami.6c14017](https://doi.org/10.1021/acsami.6c14017)

<a id="ref-10"></a>〔10〕 Rigui Deng, Xianli Su, Zheng Zheng, et al. Thermal conductivity in Bi0.5Sb1.5Te3+x and the role of dense dislocation arrays at grain boundaries. *Science Advances* (2018), 4, eaar5606. [doi:10.1126/sciadv.aar5606](https://doi.org/10.1126/sciadv.aar5606)

<a id="ref-11"></a>〔11〕 Л. Д. Иванова, Ю. В. Гранаткина, А. Г. Мальчев, и др. Материалы на основе твердого раствора Bi0.5Sb1.5Te3 с мелкокристаллической структурой, полученные различными методами. *Неорганические материалы* (2023), 59, 119–127. [doi:10.31857/s0002337x23020070](https://doi.org/10.31857/s0002337x23020070)

<a id="ref-12"></a>〔12〕 QIN Yihan, LI Junjie, FAN Jinghui, et al. Fabrication and thermoelectric properties of highly textured p-type Bi0.5Sb1.5Te3 via melt spinning and spark plasma sintering. *Acta Physica Sinica* (2026), 75, 040802. [doi:10.7498/aps.75.20251368](https://doi.org/10.7498/aps.75.20251368)

<a id="ref-13"></a>〔13〕 Xian Yi Tan, Jinfeng Dong, Jiawei Liu, et al. Synergistic Combination of Sb2Si2Te6 Additives for Enhanced Average ZT and Single‐Leg Device Efficiency of Bi0.4Sb1.6Te3‐based Composites. *Advanced Science* (2024), 11, e2400870. [doi:10.1002/advs.202400870](https://doi.org/10.1002/advs.202400870)

<a id="ref-14"></a>〔14〕 Chul-hee Lee, Peyala Dharmaiah, Dong Hwan Kim, et al. Synergistic Optimization of the Thermoelectric and Mechanical Properties of Large-Size Homogeneous Bi0.5Sb1.5Te3 Bulk Samples via Carrier Engineering for Efficient Energy Harvesting. *ACS Applied Materials & Interfaces* (2022), 14, 10394–10406. [doi:10.1021/acsami.1c23736](https://doi.org/10.1021/acsami.1c23736)

<a id="ref-15"></a>〔15〕 Christophe Candolfi, Bartlomiej Wiendlocha, Viktoriia Ohorodniichuk, et al. Hidden in plain heat: anomalous Lorenz number in the thermoelectric alloy Bi0.4Sb1.6Te3. *Nature Communications* (2025), 16, 11528. [doi:10.1038/s41467-025-66578-y](https://doi.org/10.1038/s41467-025-66578-y)

<a id="ref-16"></a>〔16〕 Kangpeng Jin, Zhiya Yang, Liangwei Fu, et al. All-Inorganic Halide Perovskites Boost High-Ranged Figure-of-Merit in Bi0.4Sb1.6Te3 for Thermoelectric Cooling and Low-Grade Heat Recovery. *ACS Nano* (2024), 18, 13924–13938. [doi:10.1021/acsnano.4c03926](https://doi.org/10.1021/acsnano.4c03926)

<a id="ref-17"></a>〔17〕 Weiqiang Cao, Jianan Lyu, Ziao Wang, et al. Thermoelectric Performance and Stability of Industrially Zone-Melted P-Type BiSbTe Alloys with High Te Doping. *ACS Applied Materials & Interfaces* (2025), 17, 14301–14311. [doi:10.1021/acsami.5c01688](https://doi.org/10.1021/acsami.5c01688)

<a id="ref-18"></a>〔18〕 Sunmi Shin, Rajan Kumar, Jong Wook Roh, et al. High-Performance Screen-Printed Thermoelectric Films on Fabrics. *Scientific Reports* (2017), 7, 7317. [doi:10.1038/s41598-017-07654-2](https://doi.org/10.1038/s41598-017-07654-2)

<a id="ref-19"></a>〔19〕 Tetsuya Takizawa, Yuto Nakazawa, Keisuke Kaneko, et al. High Thermoelectric Performance of Nanocrystalline Bismuth Antimony Telluride Thin Films Fabricated via Pressure-Gradient Sputtering. *Coatings* (2026), 16, 35. [doi:10.3390/coatings16010035](https://doi.org/10.3390/coatings16010035)

<a id="ref-20"></a>〔20〕 Md Mofasser Mallick, Leonard Franke, Andres Georg Rösch, et al. Realizing High Thermoelectric Performance of Bi-Sb-Te-Based Printed Films through Grain Interface Modification by an In Situ-Grown β-Cu2-δSe Phase. *ACS Applied Materials & Interfaces* (2021), 13, 61386–61395. [doi:10.1021/acsami.1c13526](https://doi.org/10.1021/acsami.1c13526)

<a id="ref-21"></a>〔21〕 Ranu Bhatt, Rishikesh Kumar, Pramod Bhatt, et al. Strategic control of excess tellurium to achieve high figure-of-merit in Te-rich Bi0.5Sb1.5Te3. *Materials for Renewable and Sustainable Energy* (2025), 14, 19. [doi:10.1007/s40243-024-00293-4](https://doi.org/10.1007/s40243-024-00293-4)

<a id="ref-22"></a>〔22〕 Babu Madavali, Van Dao Nguyen, Sung Jae Jo, et al. Investigation of anisotropy in microstructure and thermoelectric properties of large-scaled p-type Bi–Sb–Te sintered body made by hot pressing. *Journal of Materials Science* (2022), 57, 18168–18177. [doi:10.1007/s10853-022-07698-4](https://doi.org/10.1007/s10853-022-07698-4)

<a id="ref-23"></a>〔23〕 Yifeng Tong, Wenjie Huang, Xiaojian Tan, et al. Enhanced Thermoelectric Properties of p-Type Bi0.5Sb1.5Te3-Cu8GeSe6 Composite Materials. *ACS Applied Materials & Interfaces* (2022), 14, 55780–55786. [doi:10.1021/acsami.2c17532](https://doi.org/10.1021/acsami.2c17532)

<a id="ref-24"></a>〔24〕 Bed Poudel, Qing Hao, Yi Ma, et al. High-Thermoelectric Performance of Nanostructured Bismuth Antimony Telluride Bulk Alloys. *Science* (2008), 320, 634–638. [doi:10.1126/science.1156446](https://doi.org/10.1126/science.1156446)

<a id="ref-25"></a>〔25〕 Sang Il Kim, Kyu Hyoung Lee, Hyeon A Mun, et al. Dense dislocation arrays embedded in grain boundaries for high-performance bulk thermoelectrics. *Science* (2015), 348, 109–114. [doi:10.1126/science.aaa4166](https://doi.org/10.1126/science.aaa4166)

<a id="ref-26"></a>〔26〕 Min Zhou, Haojian Su, Jun Pei, et al. Ultrahigh thermoelectricity obtained in classical BiSbTe alloy processed under super-gravity. *Nature Communications* (2025), 16, 7645. [doi:10.1038/s41467-025-62611-2](https://doi.org/10.1038/s41467-025-62611-2)

<a id="ref-27"></a>〔27〕 M. K. Keshavarz, D. Vasilevskiy, R. A. Masut, et al. p-Type Bismuth Telluride-Based Composite Thermoelectric Materials Produced by Mechanical Alloying and Hot Extrusion. *Journal of Electronic Materials* (2013), 42, 1429–1435. [doi:10.1007/s11664-012-2284-2](https://doi.org/10.1007/s11664-012-2284-2)

<a id="ref-28"></a>〔28〕 ZHONG Wenlong, LI Junjie, LIU Keke, et al. Low-temperature thermoelectric properties of p-type BixSb2–xTe3–ySey-based materials. *Acta Physica Sinica* (2025), 74, 107103. [doi:10.7498/aps.74.20250150](https://doi.org/10.7498/aps.74.20250150)

<a id="ref-29"></a>〔29〕 Duo Liu, Bangrui Zhu, Jianghe Feng, et al. High Thermoelectric Performance of p-Type Bi0.4Sb1.6Te3+x Synthesized by Plasma-Assisted Ball Milling. *ACS Applied Materials & Interfaces* (2022), 14, 54044–54050. [doi:10.1021/acsami.2c16646](https://doi.org/10.1021/acsami.2c16646)

<a id="ref-30"></a>〔30〕 Shifang Ma, Jianan Li, Daming Du, et al. Modulation of BixSb2−xTe3 Alloy Application Temperature via Optimizing Material Composition. *Materials* (2024), 17, 5751. [doi:10.3390/ma17235751](https://doi.org/10.3390/ma17235751)

<a id="ref-31"></a>〔31〕 Dong Ho Kim, Tae-Wan Kim, Se Woong Lee, et al. Investigation of Phase Segregation in p-Type Bi0.5Sb1.5Te3 Thermoelectric Alloys by In Situ Melt Spinning to Determine Possible Carrier Filtering Effect. *Materials* (2021), 14, 7567. [doi:10.3390/ma14247567](https://doi.org/10.3390/ma14247567)

<a id="ref-32"></a>〔32〕 Haixu Qin, Wanbo Qu, Yang Zhang, et al. Nanotwins Strengthening High Thermoelectric Performance Bismuth Antimony Telluride Alloys. *Advanced Science* (2022), 9, e2200432. [doi:10.1002/advs.202200432](https://doi.org/10.1002/advs.202200432)

<a id="ref-33"></a>〔33〕 Gang Zheng, Xianli Su, Hongyao Xie, et al. High thermoelectric performance of p-BiSbTe compounds prepared by ultra-fast thermally induced reaction. *Energy & Environmental Science* (2017), 10, 2638–2652. [doi:10.1039/c7ee02677c](https://doi.org/10.1039/c7ee02677c)

<a id="ref-34"></a>〔34〕 Min Liu, Wen Li, Yanzhong Pei. Screening metal diffusion barriers for thermoelectric Bi0.5Sb1.5Te3. *Science China Materials* (2024), 67, 289–294. [doi:10.1007/s40843-023-2696-1](https://doi.org/10.1007/s40843-023-2696-1)

<a id="ref-35"></a>〔35〕 Min-Young Kim, Tae-Sung Oh. Thermoelectric Power Generation Characteristics of a Thin-Film Device Consisting of Electrodeposited n-Bi2Te3 and p-Sb2Te3 Thin-Film Legs. *Journal of Electronic Materials* (2013), 42, 2752–2757. [doi:10.1007/s11664-013-2671-3](https://doi.org/10.1007/s11664-013-2671-3)

<a id="ref-36"></a>〔36〕 Min-Young Kim, Tae-Sung Oh. Preparation and Characterization of Bi2Te3/Sb2Te3 Thermoelectric Thin-Film Devices for Power Generation. *Journal of Electronic Materials* (2014), 43, 1933–1939. [doi:10.1007/s11664-013-2915-2](https://doi.org/10.1007/s11664-013-2915-2)
