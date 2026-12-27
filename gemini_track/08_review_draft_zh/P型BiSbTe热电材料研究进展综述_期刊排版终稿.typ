#set document(title: "p 型碲化铋基块体热电材料研究进展综述")
#set page(
  paper: "a4",
  margin: (top: 21mm, bottom: 20mm, left: 16mm, right: 16mm),
  header: context {
    let p = counter(page).get().first()
    if p > 1 {
      set text(font: ("Times New Roman", "Songti SC"), size: 8pt, fill: luma(85))
      if calc.odd(p) {
        align(right)[p 型碲化铋基（#text(font: "Times New Roman")[Bi#sub[x]Sb#sub[2−x]Te#sub[3]]）块体热电材料研究进展综述]
      } else {
        align(left)[研究综述 | p 型 BiSbTe 热电材料]
      }
      v(-0.65em)
      line(length: 100%, stroke: 0.45pt + luma(140))
    }
  },
  footer: context {
    set text(font: "Times New Roman", size: 8.5pt, fill: luma(60))
    align(center)[#counter(page).display()]
  },
)

#set text(
  font: ("Times New Roman", "Songti SC"),
  size: 9.4pt,
  lang: "zh",
  region: "cn",
  cjk-latin-spacing: auto,
  fill: rgb("#111111"),
)
#set par(justify: true, leading: 0.62em, spacing: 0.68em, first-line-indent: (amount: 2em, all: true))
#set math.equation(numbering: "(1)")
#show link: set text(fill: rgb("#1A365D"))

// Heading styling (sticky to prevent orphan headings)
#show heading.where(level: 1): it => {
  set par(first-line-indent: 0pt)
  v(0.95em, weak: true)
  block(sticky: true, text(font: ("Arial", "Heiti SC"), size: 11.2pt, weight: "bold", fill: rgb("#1A202C"), it.body))
  v(0.35em, weak: true)
}
#show heading.where(level: 2): it => {
  set par(first-line-indent: 0pt)
  v(0.65em, weak: true)
  block(sticky: true, text(font: ("Arial", "Heiti SC"), size: 9.8pt, weight: "bold", fill: rgb("#1A202C"), it.body))
  v(0.25em, weak: true)
}

// ============================================================================
// FULL-WIDTH JOURNAL TITLE, AUTHOR PLACEHOLDER & BILINGUAL ABSTRACT BLOCK
// ============================================================================
#{
  set par(first-line-indent: 0pt)
  // Top journal category strip
  grid(
    columns: (1fr, 1fr),
    align(left, text(font: ("Arial", "Heiti SC"), size: 8.5pt, weight: "bold", fill: rgb("#2B6CB0"))[研究综述 · REVIEW]),
    align(right, text(font: ("Times New Roman", "Songti SC"), size: 8.2pt, fill: luma(90))[p 型 Bi#sub[x]Sb#sub[2−x]Te#sub[3] 热电材料专题]),
  )
  v(-0.4em)
  line(length: 100%, stroke: 1.1pt + rgb("#2B6CB0"))
  v(0.65em)

  // Chinese Title
  align(center, text(font: ("Arial", "Heiti SC"), size: 15.8pt, weight: "bold", fill: rgb("#111111"))[P 型碲化铋基（$"Bi"_x"Sb"_(2-x)"Te"_3$）块体热电材料研究进展综述])
  v(0.35em)
  // Author & Affiliation Placeholder
  align(center, text(font: ("Times New Roman", "Songti SC"), size: 9.5pt)[第一作者#super[1]，第二作者#super[1]，通讯作者#super[1, \*]])
  v(0.15em)
  align(center, text(font: ("Times New Roman", "Songti SC"), size: 8.2pt, fill: luma(80))[（1. 【作者单位与院系名称占位】，【城市 邮编】；\* 通讯作者邮箱：【email\@institution.edu.cn】）])
  v(0.65em)

  // Chinese Abstract & Keywords Box
  block(width: 100%, fill: rgb("#F8FAFC"), stroke: (top: 0.75pt + luma(160), bottom: 0.75pt + luma(160)), inset: (x: 8pt, y: 7pt), {
    set text(size: 8.6pt)
    set par(leading: 0.56em, spacing: 0.45em, justify: true, first-line-indent: 0pt)
    [#text(font: ("Arial", "Heiti SC"), weight: "bold")[摘　要：]p 型 $"Bi"_x"Sb"_(2-x)"Te"_3$（BST）固溶体是目前 250–500 K 近室温温区最具商业化应用价值的热电材料，广泛服务于光电子精密温控帕尔帖制冷及低品位工业余热发电。传统商用区熔（zone melting, ZM）粗晶锭体虽在面内方向具有优良载流子迁移率，但受限于 $(00l)$ 范德瓦尔斯层间易解理导致的力学脆性以及窄禁带引发的高温双极激发瓶颈。近十余年来，围绕本征点缺陷与能带调控、界面能量过滤、全尺度微结构与位错应变工程、工业热挤压/热变形及非平衡快速成形，以及器件端扩散阻挡层构筑，p 型 BST 从材料热电优值到模块服役可靠性均取得了系统进展。本文采用“领域全景梳理 + 逐值核验定量剖析”的双层架构，一方面综合评述涵盖主流材料与能源期刊的百余篇代表性文献，结合室温加权迁移率 $mu _("W")$ 与残余热导率 $kappa _("res")$ 提炼电/热解耦的横向物理判据，并补齐商用区熔/热挤压演进与器件扩散阻挡层等关键工程环节；另一方面，在明确披露本地全文抽样边界的前提下，基于 53 篇具备同文未改性对照的逐值核验块体配对数据库，从“固定室温（295–305 K）与各自峰值分离”“电/热测量方向一致性”及“洛伦兹数模型敏感性”三个维度对领域真实进展进行了客观定量评估。分析表明，严格同向单因素改性使 p 型 BST 各自峰值 $z T_("max")$ 几何平均提升约 20.3%，而固定室温匹配增幅为 11.8%（剔除高温偏移极值后为 17.8%），超过半数峰值提升伴随显著峰温上移；在 $mu _("W")$–$kappa _("res")$ 平面上，仅少数共格/半共格界面与微量功能纳米相实现了电热同步解耦（$mu _("W")\/ kappa _("res") > 900 med "cm"^2 thin "V"^(-1) thin "s"^(-1) thin "W"^(-1) thin "m" thin "K"$）。未来 p 型 BST 应明确区分“近室温制冷”与“中低温发电”双轨设计路线，并将方向规范表征、阻挡层界面稳定性及长期冷热循环验证纳入标准体系。]
    parbreak()
    [#text(font: ("Arial", "Heiti SC"), weight: "bold")[关键词：]p 型 $"Bi"_x"Sb"_(2-x)"Te"_3$；热电材料；加权迁移率；全尺度声子散射；扩散阻挡层；定量综述]
  })
  v(0.55em)

  // English Title, Abstract & Keywords
  align(center, text(font: "Times New Roman", size: 11.4pt, weight: "bold", fill: rgb("#1A202C"))[Research Progress on p-Type Bismuth Antimony Telluride ($"Bi"_x"Sb"_(2-x)"Te"_3$) Bulk Thermoelectric Materials: Transport Mechanisms, Engineering Strategies, and Quantitative Reassessment])
  v(0.35em)
  block(width: 100%, inset: (x: 4pt, y: 2pt), {
    set text(font: "Times New Roman", size: 8.4pt)
    set par(leading: 0.52em, spacing: 0.42em, justify: true, first-line-indent: 0pt)
    [#strong[Abstract: ]p-Type $"Bi"_x"Sb"_(2-x)"Te"_3$ (BST) solid solutions remain the premier commercial thermoelectric materials in the near-room-temperature regime (250–500 K), serving solid-state Peltier cooling for precision thermal management and low-grade waste-heat power generation. Although conventional zone-melted (ZM) coarse-grained ingots exhibit high in-plane carrier mobility, their broader deployment is constrained by brittle cleavage along weakly bonded $(00l)$ van der Waals planes and severe high-temperature bipolar excitation across their narrow bandgap. Over the past decade, substantial advances have been achieved across point-defect and band engineering, interfacial energy filtering, multiscale phonon scattering and dislocation/strain engineering, industrial hot extrusion/hot deformation, rapid nonequilibrium synthesis, and device-level diffusion barrier design. Adopting a two-tier framework that integrates a panoramic field review with a cell-level verified quantitative synthesis, this paper first surveys over one hundred representative studies across major materials and energy journals, leveraging room-temperature weighted mobility ($mu _("W")$) and residual thermal conductivity ($kappa _("res")$) to distill physical design criteria for electro-thermal decoupling while systematically covering industrial ZM/hot-extrusion evolution and electrode diffusion-barrier reliability. Second, while transparently disclosing the publisher access distribution and sampling boundaries of our local full-text corpus, we perform a quantitative meta-analysis strictly locked to 53 cell-level verified within-paper paired bulk BST studies across three dimensions: separation of matched room-temperature (295–305 K) versus own-peak performance gains, electrical/thermal directional consistency, and Lorenz-number model sensitivity. Under strict co-directional single-factor conditions, own-peak $z T_("max")$ increases by a geometric mean of 20.3%, whereas matched room-temperature $z T_("RT")$ rises by 11.8% (17.8% excluding an extreme high-temperature-shifted outlier), with over half of peak gains accompanied by pronounced upward peak-temperature shifts. On the $mu _("W")$–$kappa _("res")$ plane, only selected coherent/semi-coherent interfaces and trace functional nanoinclusions achieve simultaneous electro-thermal decoupling ($mu _("W")\/ kappa _("res") > 900 med "cm"^2 thin "V"^(-1) thin "s"^(-1) thin "W"^(-1) thin "m" thin "K"$). Moving forward, dual-track optimization separating near-room-temperature cooling from mid-to-low-temperature power generation, alongside standardized co-directional characterization, robust diffusion barriers, and long-term thermal-cycling validation, will be essential for reliable engineering translation.]
    parbreak()
    [#strong[Keywords: ]p-type $"Bi"_x"Sb"_(2-x)"Te"_3$; thermoelectric materials; weighted mobility; multiscale phonon scattering; diffusion barrier; quantitative review]
  })
  v(0.5em)
  line(length: 100%, stroke: 0.65pt + luma(160))
  v(0.6em)
}

// ============================================================================
// TWO-COLUMN MAIN BODY (gutter: 6.5mm)
// ============================================================================
#show: columns.with(2, gutter: 6.5mm)


= 1. 引言

热电材料能够利用塞贝克效应（Seebeck effect）与帕尔帖效应（Peltier effect）实现热能与电能的直接固态转换，具有无运动部件、无制冷剂排放、响应快与易于微型化集成等突出优势，在光通信激光器精准控温、高功率芯片局部热管理及低品位工业余热回收中具有不可替代的工程价值#super[\[1–4\]];。热电材料本征的能量转换效率与制冷系数由无量纲热电优值 $z T$ 决定：


$ z T = (S^2 sigma T) / ( kappa _("tot")) = (P F dot T) / ( kappa _e + kappa _L + kappa _("bip")) $


其中 $S$ 为塞贝克系数，$sigma$ 为电导率，$P F = S^2 sigma$ 为功率因子，$T$ 为绝对温度，总热导率 $kappa _("tot")$ 由电子热导率 $kappa _e$、晶格热导率 $kappa _L$ 与高温本征激发引入的双极热导率 $kappa _("bip")$ 三部分组成。由于 $S$、$sigma$ 和 $kappa _e$ 均受载流子浓度与电子能带结构强耦合制约，热电材料设计的核心科学问题始终在于如何实现电输运与热输运的协同解耦#super[\[1, 5\]];。


在 250–500 K 近室温至中低温区，p 型 $"Bi"_x"Sb"_(2-x)"Te"_3$（典型商用与研究组分为 $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ 与 $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$）历经六十余年发展仍稳居唯一大规模商业化热电体系地位#super[\[2, 3\]];。尽管近年来 n 型 $"Mg"_3("Bi","Sb")_2$ 与 p 型 $"MgAgSb"$ 等新型近室温体系在实验室模块中展现出强劲竞争力#super[\[6, 7\]];，但在综合制造成本、化学稳定性与微制冷成熟度方面，p 型 BST 短期内仍难以被全面替代。然而，传统工业区熔（ZM）p 型 BST 锭体长期面临两大瓶颈：其一，粗大定向晶粒沿 $(00l)$ 弱范德瓦尔斯层间极易解理，导致切片崩边率高、抗弯与抗压强度偏低#super[\[8–10\]];；其二，较窄的禁带宽度（$E_g approx 0.13"–"0.20 med "eV"$）使本征激发在 350 K 附近迅速加剧，造成高温段 $z T$ 陡降、宽温区平均优值 $z T_("avg")$ 受限。


自 2008 年 Poudel 等#super[\[11\]]; 与 Ma 等#super[\[12\]]; 通过球磨热压纳米化将多晶 p 型 BST 峰值 $z T$ 推升至 1.3–1.4 并大幅改善力学加工性以来，领域内相继发展出热变形/热挤压织构控制#super[\[13–15\]];、晶界液相挤出位错阵列#super[\[16, 17\]];、深能级与反位缺陷精准调控#super[\[18–21\]];、磁性/半导体/无机钙钛矿/多酸团簇纳米复合#super[\[22–28\]];、非平衡闪烧与超重力快速重熔#super[\[29–31\]]; 以及 3D 打印增材制造#super[\[32–34\]]; 等多元策略，实验室报道峰值 $z T$ 已突破 1.5 乃至接近 2.0。与此同时，热电测试本身具有不可忽视的测量不确定度（国际循环比对显示多参数误差传递可导致跨实验室 $z T$ 组合不确定度达 15%–20%#super[\[35–37\]];），层状 BST 的强各向异性更使得电、热输运测试方向错配极易造成表观 $z T$ 虚高#super[\[38\]];；近期高场磁热分离实验还揭示，非弹性电子散射可能使室温洛伦兹数 $L$ 显著偏离经典单抛物线带（SPB）估算值#super[\[39\]];，促使学界重新审视温和晶格热导降幅的物理归因边界。


为兼顾传统材料综述的广度深度与数据驱动评述的客观严谨，本文采用#strong[两层清晰区隔的架构];：第 2 至第 5 节立足领域全景，综合评述涵盖 #emph[Science];、#emph[Nature]; 子刊、#emph[Acta Materialia];、#emph[Advanced Materials]; 及其姊妹刊、#emph[Energy & Environmental Science];、#emph[Nano Energy];、#emph[Materials Today]; 系列与 #emph[National Science Review]; 等百余篇代表性文献，引入加权迁移率 $mu _("W")$ 与残余热导率 $kappa _("res")$ 提炼横向物理设计判据，并系统补齐工业区熔/热挤压工艺演进与器件扩散阻挡层/接触界面可靠性两大工程短板；第 6 节则在明确披露抽样边界的基础上，严格锁定课题组已完成原始 PDF 逐值核验的 #strong[53 篇同文配对块体研究数据库];，定量揭示固定室温与峰值温区错位、测量方向影响及洛伦兹数模型敏感性，最后在第 7 节提出面向工程落地的双轨展望。图 1 从时间演进与宽温/室温分布双重视角概览了 2008—2026 年间 p 型 BST 块体性能的整体跃升与典型分化格局。

#figure(
  placement: auto,
  scope: "parent",
  caption: none,
  block(width: 100%, breakable: false, {
    align(center, image("figures_en_pub/Fig1_BST_Evolution_Timeline_and_zTavg_EN.pdf", width: 100%))
    v(0.35em)
    set par(justify: true, leading: 0.48em, spacing: 0.30em, first-line-indent: 0pt)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 8.1pt)[图 1　2008–2026 年 p 型 $"Bi"_x"Sb"_(2-x)"Te"_3$ 块体热电性能演进全景。（a）基于 53 篇逐值核验数据库及补充顶刊标杆文献绘制的峰值 $z T_("max")$（实心点）与同文室温 $z T_("RT")$（空心点）年度演进轨迹，按五类调控策略分色/分形，标示商用区熔（ZM）基线及典型同向复现校正路径；（b）代表性体系宽温平均优值 $z T_("avg")$（典型温窗 300–500 K）与室温 $z T_("RT")$（295–305 K）分布对比，右上方浅绿区标示高宽温—高室温双优区间。])
    v(0.15em)
    align(left, text(font: "Times New Roman", size: 7.7pt, fill: luma(50))[Fig. 1　Evolution panorama of thermoelectric performance in p-type $"Bi"_x"Sb"_(2-x)"Te"_3$ bulk alloys (2008–2026). (a) Chronological trajectory of peak $z T_("max")$ (filled symbols) and corresponding room-temperature $z T_("RT")$ (hollow symbols) compiled from the 53 cell-level verified studies and benchmark literature, color/shape-coded by tuning strategy with the commercial zone-melted (ZM) baseline and co-directional re-evaluation highlighted; (b) comparison of wide-temperature average $z T_("avg")$ (typically 300–500 K) versus room-temperature $z T_("RT")$ (295–305 K), shading the dual-high performance regime.])
  })
)

= 2. 晶体结构、能带特征与输运耦合机制

== 2.1 层状晶体结构、各向异性与本征缺陷化学

$"Bi"_x"Sb"_(2-x)"Te"_3$ 属菱方晶系（空间群 $R macron(3) m$），沿六方晶胞 $c$ 轴由周期性堆垛的五原子层（quintuple layer, QL）构成，单层原子排列为 $-"Te"^((1))"–"("Bi","Sb")"–" "Te"^((2))"–"("Bi","Sb")"–" "Te"^((1))-$。五原子层内为强共价键与离子键结合，相邻五原子层的 $"Te"^((1))"–" "Te"^((1))$ 之间则依靠弱范德瓦尔斯力连接。这一成键各向异性在宏观上产生两方面直接后果：第一，沿 $a b$ 面内（多晶烧结中通常对应垂直压制轴 $perp$）的载流子迁移率与晶格热导率均显著高于沿 $c$ 轴面外方向（平行压制轴 $parallel$），但面内电导各向异性比通常大于热导各向异性比（$sigma _( perp )\/ sigma _( parallel ) > kappa _( perp )\/ kappa _( parallel )$），因此多晶织构块体沿垂直压制方向往往具备更优的本征电热输运品质；更重要的是，测试时必须严格保证电学与热学参数沿同一轴向测得，任何将面内高电导与面外低热导错误拼合的做法都会人为放大表观 $z T$（图 2a、2b）#super[\[38\]];。第二，弱范德瓦尔斯间隙成为位错滑移与脆性解理的优先通道，既是传统区熔粗晶易沿 $(00l)$ 面开裂的根源，也是近年利用反位缺陷调控实现 $"Bi"_2"Te"_3$ 族晶体室温塑性变形的微观结构基础#super[\[40\]];。


p 型 BST 的室温载流子浓度本质上由两类本征点缺陷的动态平衡主导：其一为受主型反位缺陷 $"Sb"_("Te")'$ 与 $"Bi"_("Te")'$（释放空穴），因 Sb 与 Te 的电负性及原子半径极为接近，$"Sb"_("Te")'$ 的形成能显著低于 $"Bi"_("Te")'$，使富 Sb 固溶体天然呈简并 p 型导电；其二为施主型阴离子空位 $V_("Te")^( bullet bullet )$（提供 2 个电子），机械球磨、塑性变形或高温烧结引发的 Te 挥发与非平衡位错切割均会诱生大量 $V_("Te")^( bullet bullet )$，产生经典的“类施主效应（donor-like effect）”以补偿空穴#super[\[41, 42\]];。此外，最新原子尺度研究还揭示，常规名义化学计量比 BST 中往往存在热力学本征偏析形成的富 Sb 纳米析出相，其与反位缺陷共同决定了实际载流子浓度与局部声子散射背景#super[\[43\]];。


== 2.2 多谷价带特征、加权迁移率 $mu _("W")$ 与双极热导

p 型 BST 优异的近室温功率因子根植于其复杂的多谷价带结构。角分辨光电子能谱（ARPES）与第一性原理计算联合证实，在典型最优组分 $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ 附近，高简并度最高价带（$N_v = 6$）与次级价带发生能带收敛并伴随自旋轨道耦合驱动的能带扭曲，使其态密度有效质量 $m_d^*$ 达到极大值，从而在保持较高载流子迁移率的同时获得高塞贝克系数#super[\[44\]];。


在评估电子输运优化效果时，传统方法常借助霍尔载流子浓度 $p_H$ 绘制 Pisarenko 曲线（$S$–$p_H$）来反推 $m_d^*$ 并判断是否发生能带收敛。然而，多谷价带与非抛物线色散使霍尔因子 $r_H$ 偏离默认的 1.0，且多晶织构块体的面内 van der Pauw 霍尔测试常与条状电导测量轴向不一致，易引发有效质量误判。为此，Snyder 等#super[\[45\]]; 提出的#strong[加权迁移率（weighted mobility, $mu _("W")$）]; 已成为更为客观的电子输运品质判据——它仅由同向实测的 $(S, sigma , T)$ 解析算出，不依赖霍尔测试假设，物理上直接正比于 $mu _0 (m_d^* \/m_e)^(3\/2)$；相应地，比值 $mu _("W") \/ kappa _("res")$ 直接锚定了材料本征的热电质量因子 $B$，能够在同一坐标系中清晰区分“单纯调载流子浓度”“提升电输运品质（$mu _("W") arrow.t$）”与“抑制声子热导（$kappa _("res") arrow.b$）”三种物理贡献#super[\[45, 46\]];。本文将在第 3–4 节及表 1 中全面引入实算 $mu _("W")$ 与 $mu _("W")\/ kappa _("res")$ 进行横向剖析。


当工作温度升至 350–400 K 以上时，窄禁带激发出的电子—空穴对不仅通过少数载流子的负塞贝克贡献压低总 $S$，还贡献显著的双极热导率：


$ kappa _("bip") = ( sigma _h sigma _e) / ( sigma _h + sigma _e) (S_h - S_e)^2 T $


由于实验直接测得的是总热导率 $kappa _("tot")$，文献中通过维德曼—弗朗茨定律扣除电子项得到的 $kappa _("tot") - L sigma T$ 在物理上实为晶格热导与双极热导之和，即#strong[残余热导率 $kappa _("res") = kappa _("tot") - L sigma T = kappa _L + kappa _("bip")$];。即使在 300 K 室温附近，对于低载流子浓度（$S > 220 med mu "V" thin "K"^(-1)$）的样品，$kappa _("bip")$ 亦不可忽略。


== 2.3 电子热导分离与洛伦兹数 $L$ 的物理不确定性

长期以来，估算 $kappa _e = L sigma T$ 时，早期文献多取固定常数 $L_0 = 2.0 times 10^(-8) med "W" thin Omega thin "K"^(-2)$，近年来则普遍采用基于弹性声学声子散射单抛物线带（SPB）模型或 Kim 经验公式 $L_("SPB") = [1.5 + exp (-|S|\/116)] times 10^(-8) med "W" thin Omega thin "K"^(-2)$#super[\[47\]]; 估算样品特异性洛伦兹数（p 型 BST 室温典型值约 $1.55"–"1.70 times 10^(-8) med "W" thin Omega thin "K"^(-2)$）。


2025 年，Candolfi 等#super[\[39\]]; 在 #emph[Nature Communications]; 发表了一项具有里程碑意义的磁热分离研究（图 2c、2d）：作者利用高达 14 T 的强磁场在低温区（熔甩多晶样品 MS 为 10–70 K，区熔参考样品 Ref 为 10–120 K）直接抑制电子热导以实验分离 $kappa _L$，并结合 Debye–Callaway 模型外推至室温。结果表明，受电子—光学声子或电子—电子非弹性散射影响，p 型 $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$ 在 300 K 时的有效洛伦兹数可显著低于 SPB 弹性下限（外推范围：Ref 约 $1.1"–"1.5 times 10^(-8)$，MS 约 $1.2"–"1.7 times 10^(-8) med "V"^2 thin "K"^(-2)$；Landauer 理论估算约 $1.25 times 10^(-8)$），且缺陷更密集、迁移率更低的 MS 样品其室温 $L$ 反而略高于高迁移率 Ref 样品（弹性缺陷散射增强削弱了非弹性偏离）。这一发现具有重要的方法学启示：当改性样品的室温电导率高于对照组时，若沿用较高的弹性 $L_("SPB")$，会比真实非弹性 $L$ 更多地扣除改性样品的 $kappa _e$，从而在表观上放大 $kappa _("res")$ 的降幅。因此，评估中低幅度的热导率下降时，必须在合理缩放区间（如 $f = L\/L_("SPB") in [0.70, 1.00]$）内考察其模型稳健性。

#figure(
  placement: auto,
  scope: "parent",
  caption: none,
  block(width: 100%, breakable: false, {
    align(center, image("figures_en_pub/Fig2_Anisotropy_and_Lorenz_Experimental_EN.pdf", width: 100%))
    v(0.35em)
    set par(justify: true, leading: 0.48em, spacing: 0.30em, first-line-indent: 0pt)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 8.1pt)[图 2　p 型 $"Bi"_x"Sb"_(2-x)"Te"_3$ 层状各向异性跨向风险与非弹性洛伦兹数偏离的经典实验证据。（a）液相挤出块体垂直（左）与平行（右）压制轴断口 SEM 形貌，展示强烈层状织构（引自文献 \[38\] Fig. 2E–F）；（b）同一套液相挤出样品在严格同向（$perp \/ parallel$）与面内电—面外热跨向错配（$F$）下的表观 $z T$ 对比（引自文献 \[38\] Fig. 5D）；（c）14 T 强磁场低温区直接热导分离与 Debye–Callaway 模型室温外推曲线（引自文献 \[39\] Fig. 2a）；（d）非弹性电子散射导致区熔参考（Ref）与熔甩多晶（MS）样品在 300 K 的有效洛伦兹数 $L$ 显著低于弹性模型预期（引自文献 \[39\] Fig. 4a）。注：本图各子图均引自原始文献 \[38, 39\]，正式出版前需办理版权许可。])
    v(0.15em)
    align(left, text(font: "Times New Roman", size: 7.7pt, fill: luma(50))[Fig. 2　Landmark experimental evidence for anisotropic measurement-axis mismatch and anomalous inelastic Lorenz numbers in p-type $"Bi"_x"Sb"_(2-x)"Te"_3$. (a) Cross-sectional SEM fractographs perpendicular (left) and parallel (right) to the pressing axis showing pronounced layered texture (reproduced with permission from Ref. \[38\], Fig. 2E–F); (b) apparent $z T$ comparison between co-directional ($perp \/ parallel$) and cross-directional ($F$) evaluations (reproduced with permission from Ref. \[38\], Fig. 5D); (c) low-temperature 14 T magneto-thermal separation of $kappa _L$ and Debye–Callaway extrapolation to 300 K (reproduced with permission from Ref. \[39\], Fig. 2a); (d) anomalous depression of room-temperature effective Lorenz number $L(T)$ below elastic expectations for zone-melted (Ref) and melt-spun (MS) alloys (reproduced with permission from Ref. \[39\], Fig. 4a). Copyright permissions required prior to formal publication.])
  })
)

= 3. 电输运优化与宽温区双极抑制策略

== 3.1 化学计量比、过量/缺 Te 与本征点缺陷调控

调节 Bi/Sb 固溶比与 Te 化学计量比是最成熟、最易于工业放大的载流子调控途径。随着 Bi 含量由 $x=0.5$ 降至 $x=0.3$，合金光学带隙由约 0.17 eV 拓宽至 0.20 eV，同时 $"Sb"_("Te")'$ 反位缺陷浓度升高使空穴浓度从 $tilde.op 1.1 times 10^(19)$ 增至 $tilde.op 3.4 times 10^(19) med "cm"^(-3)$，从而将峰值 $z T$ 温度由 300 K 系统推升至 400 K 以上#super[\[48\]];。针对富 Sb 体系（如 $"Bi"_(0.3)"Sb"_(1.7)"Te"_3$）天然过高的空穴浓度，Qi Zhao 等#super[\[21\]]; 通过抑制反位受主与 Sb 空位等原子级本征缺陷，在不引入复杂异质相的前提下实现了兼顾制冷与发电的高热电与力学综合性能；而在室温以下（180–300 K）低温制冷区间，Xuemei Wang 等#super[\[49\]]; 遵循最优载流子浓度 $n_("opt") prop T^(3\/2)$ 规律将 $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ 的空穴浓度由 $3.4 times 10^(19)$ 降至 $1.7 times 10^(19) med "cm"^(-3)$，使峰温下移至 315 K、180–300 K 低温段均值 $z T_("avg")$ 达 0.8（配对商用 n 型臂在 300 K 和 180 K 热端分别实现 68 K 与 24 K 制冷温差）；钟文龙等#super[\[50\]]; 亦通过调控 Bi/Sb 比与微量 Se 阴离子替位（$"Bi"_(0.4)"Sb"_(1.6)"Te"_(2.97)"Se"_(0.03)$）在 220–350 K 宽低温区实现了电热协同提升。


Te 化学计量比调控兼具缺陷化学调节与液相辅助烧结的双重物理效应#super[\[41, 52\]];。在工业区熔锭体或等离子体辅助球磨（PBM）+热压工艺中引入适量过量 Te（如 3 wt% 或 $x=0.3$ 过量 Te）可有效抑制 $"Sb"_("Te")'$ 形成并降低过量空穴，同时在烧结中形成液相促进致密化与微纳缺陷构筑：在严格同工艺对照下，Liu 等#super[\[53\]]; 令 PBM-HP 样品 300 K $z T$ 由 1.08 增至 1.22、375 K 峰值达 1.40（300–500 K $z T_("avg")=1.23$），其室温 $mu _("W")$ 从 413 跃升至 496 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$；Cao 等#super[\[54\]]; 在工业区熔体系引入过量 Te 将峰值 $z T$ 提升至 1.11，但同时揭示高温长时老化会引发过量 Te 迁移与性能退化；在无压烧结打印厚膜体系中，Tanvir 等#super[\[55\]]; 利用 8 wt% 过量 Te 实现高致密化并将室温 $mu _("W")$ 推升至 477 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$（$z T_("RT")=1.30$）。此外，Witting 等#super[\[56\]]; 与 Qin 等#super[\[42\]]; 指出，富 Te 液相烧结过程中的 Te 自补偿与可控孔隙演化对最终载流子与声子散射具有决定性影响。反之，适量缺 Te 设计（如 $delta =-0.03$ 缺 Te 纳米孪晶#super[\[57\]]; 与缺 Te 熔甩体系#super[\[58\]];）则通过提升反位受主浓度大幅压制高温双极传导，将工作温区向 400–473 K 延伸，但通常会牺牲 300 K 室温端 $z T$。


== 3.2 异价/同价掺杂、深能级调控与宽温区双极抑制

面向 300–500 K 中低温余热发电，核心挑战在于抑制高温双极热导 $kappa _("bip")$、拉宽 $z T$ 平台以提升积分平均优值 $z T_("avg")$。近年来发展出三类典型掺杂路径：

#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[深能级与异价掺杂（In、Pb、Ca、Mn 等）];：Hu 等#super[\[18\]]; 突破了“深能级损害电输运”的传统观念，在 p 型 $("Bi","Sb")_2"Te"_3$ 中引入 In 深能级拓宽带隙、平坦化导带边并协同 Cu 浅受主调控，在 $"Bi"_(0.396)"Sb"_(1.525)"In"_(0.075)"Cu"_(0.004)"Te"_3$ 中获得峰值 $z T approx 1.61$（390 K）与 300–500 K 创纪录宽温均值 $z T_("avg") approx 1.47$；Pb 掺杂则通过调节价带位置与有效质量协同优化空穴浓度#super[\[19\]];，近期 (In, Pb) 共掺在 $("Bi"_(0.42)"Sb"_(1.58))_(0.994)("In","Pb")_(0.006)"Te"_3$ 中进一步耦合能带调控与纳米 $"Sb"_2"O"_3$ 析出，实现 $4.57 med "mW" thin "m"^(-1) thin "K"^(-2)$ 的高室温功率因子、峰值 $z T=1.41$（323 K）与 300–500 K $z T_("avg")=1.23$（2 对模块 $Delta T=250 med "K"$ 效率达 7.3%）#super[\[20\]];；Ca 掺杂与 Mn 掺杂亦被证实可通过增加空穴浓度或拓宽有效带隙，将最佳工作温区向高温段拓宽#super[\[59, 60\]];。])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[Cu 两性/间隙掺杂与 $"AgSbTe"_2$/$"AgBiSe"_2$ 固溶合金化];：Cu 在 BST 中兼具替位受主与范德瓦尔斯层间间隙施主的两性行为，其最终电学效应高度依赖制备热历史与固溶位点#super[\[61\]];。Lee 等#super[\[62\]]; 通过微量 0.05 wt% Cu 调控载流子与双极激发，在平行压制方向将峰值 $z T$ 从 1.02（300 K）推升至 1.31（425 K，峰温上移 125 K），宽温 $z T_("avg")$（300–500 K）显著提升至 \~1.18–1.24，但 300 K 室温 $z T$ 相应从 1.02 回调至 0.92。类似地，Qu 等#super[\[63\]]; 固溶 0.15 wt% $"AgSbTe"_2$ 在保持室温 $mu _("W")$ 从 492 增至 544 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$ 的同时有效压制高温双极，使 303–483 K $z T_("avg")$ 由 1.05 增至 1.25（393 K 峰值 1.35）；Shi 等#super[\[64\]]; 合金化 0.3 wt% $"AgBiSe"_2$ 将峰值 $z T$ 从 0.87（300 K）推至 1.10（375 K，300–500 K $z T_("avg")=0.94$），而 300 K $z T$ 略降至 0.80；Bo Zhu 等#super[\[65\]]; 通过低温液相烧结引入 Ag 掺杂亦实现了协同电热优化。])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[磁性过渡金属精细掺杂];：Wei 等#super[\[66\]]; 系统对比了铁磁 Fe/Co 与抗磁 Pb 掺杂的载流子演化，指出 Fe/Co 因固溶度低、热激活能高，更利于避免常规重掺导致的载流子过冲，实现温和精准的空穴微调（1.80 at.% Fe 于 373 K 获 $z T=1.16$）；Shuankui Li 等#super[\[67\]]; 近期进一步平衡商用 $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ 中的磁性掺杂与界面工程，兼顾高电输运品质与界面声子散射。])

== 3.3 界面能带调控、能量过滤与电子结构修饰

在晶界或相界处构筑高度适中（通常在 $1"–"5 thin k_B T$ 量级，即室温约 0.03–0.15 eV）的势垒以选择性散射低能空穴、提升平均载流子传输能（能量过滤效应），或通过界面电荷转移与表面动力学调节电子结构，是打破 $S$–$sigma$ 反比关系的重要方向：

#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[异质相界能量过滤与电荷转移];：Shin 等#super[\[68\]]; 在熔甩+SPS 制备的 $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$ 中原位引入 8 mol% $"FeTe"_2$，结合适度界面势垒与多尺度声子散射，在垂直压制方向将 300 K 加权迁移率 $mu _("W")$ 从 459 提升至 531 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$，推动 300 K $z T$ 由 0.96 跃升至 1.35、396 K 峰值达 1.52。Pakdel 等#super[\[69\]]; 在 BST/$"Sb"_2"O"_3$ 纳米复合体系中利用界面能量过滤使室温功率因子提升 14%、峰值 $z T$ 达 1.51（350 K）。H.-S. Kim 等#super[\[70\]]; 对比原位析出金属相 $"NiTe"_2$（势垒 \~0.26 eV）与 $"NbTe"_2$（\~0.08 eV），直接验证了适中势垒对功率因子的增益作用（$mu _("W"): 329 arrow.r 398 med "cm"^2 thin "V"^(-1) thin "s"^(-1)$）；而 D. H. Kim 等#super[\[71\]]; 对 8 种重过渡金属（$x=0.1$）的系统筛选则揭示了反面边界——其中 7 种金属因过度抬高电子热导或诱发强载流子散射反而导致 $mu _("W")$ 与 $z T$ 双双劣化，仅微量 W 呈现微弱正增益。])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[有机/无机杂化界面与范德瓦尔斯表面动力学];：Xiaodong Wang 等#super[\[72\]]; 在晶界引入酞菁铜（CuPc）构筑有机/无机杂化界面，在宽温区协同优化载流子过滤与声子散射；Mansoor 等#super[\[73\]]; 将氮掺杂介孔碳插层至范德瓦尔斯间隙，通过诱导表面原子动力学将室温 $mu _("W")$ 提升至 562 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$（峰值 $z T=1.54$ \@ 373 K）。此外，高压原位实验还表明#super[\[74\]];，1.8 GPa 静水压可诱发电子拓扑相变（ETT）显著提升电子输运品质，为常压化学内压（如离子半径失配掺杂）模拟能带调控提供了物理启示。])

== 3.4 电输运调控的横向物理判据与 $mu _("W")$ 评估视角

将上述策略统一映射到室温 $S$–$sigma$ 输运平面（图 3）与加权迁移率 $mu _("W")$（表 1 与图 5b）框架下，可以提炼出三条清晰的横向设计边界：

#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[1.]; #h(0.2em)#strong[织构各向异性的 $mu _("W")$ 定量指纹];：汇总严格同向配对体系可见，面内方向（$perp$ 压制轴）未改性基体的室温 $mu _("W")$ 普遍位于 #strong[440–560 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$];，而面外方向（$parallel$ 压制轴）未改性基体则集中在 #strong[330–410 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$];——两者之间约 25%–35% 的落差正是层状价带迁移率各向异性的直接体现。这意味着脱离测量方向谈论绝对功率因子或绝对 $mu _("W")$ 缺乏物理可比性。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[2.]; #h(0.2em)#strong[载流子浓度优化的“室温—宽温权衡边界”];：当目标应用为 250–320 K 制冷时，最优空穴浓度应控制在 $1.5"–"2.5 times 10^(19) med "cm"^(-3)$（对应 300 K $S approx 195"–"230 med mu "V" thin "K"^(-1)$），此时双极激发尚未开启且 $mu _("W")$ 居于高位；若为 300–500 K 发电而通过重掺杂或缺 Te 将空穴浓度推高至 $>3.5 times 10^(19) med "cm"^(-3)$（$S < 175 med mu "V" thin "K"^(-1)$），虽能将峰温推高 +50 至 +150 K 并拉升宽温 $z T_("avg")$，但在 300 K 端必然伴随 $mu _("W")$ 持平或大幅滑落（如 Lee 2022 $mu _("W"): 406 arrow.r 397$；H. Qin 2022 $mu _("W"): 478 arrow.r 311$）及室温 $z T$ 回调。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[3.]; #h(0.2em)#strong[能量过滤势垒与第二相剂量的窗口约束];：实验证据一致表明，有效提升 $mu _("W")$ 的界面第二相通常具备#strong[极低体积分数（0.01–1 vol%）];与#strong[适中能带偏移（\~0.05–0.25 eV）];；一旦引入高比例金属相或非共格大颗粒，电离杂质与界面势垒散射将迅速压倒塞贝克增益，导致 $mu _("W")$ 塌缩。图 3b 进一步从 47 篇核验改性样品的统计分布证实，室温塞贝克系数 $S_("RT")$（载流子浓度代理指标）与峰值温度 $T_("max")$ 呈显著负相关（Spearman $rho =-0.55, P<0.001$），定量勾勒出载流子浓度调控驱动“制冷—发电”温区漂移的普适物理规律。])
#figure(
  placement: auto,
  scope: "parent",
  caption: none,
  block(width: 100%, breakable: false, {
    align(center, image("figures_en_pub/Fig3_Electrical_Transport_S_Sigma_and_Tmax_EN.pdf", width: 100%))
    v(0.35em)
    set par(justify: true, leading: 0.48em, spacing: 0.30em, first-line-indent: 0pt)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 8.1pt)[图 3　基于 53 篇逐值核验数据库的 p 型 BST 室温电输运全景与峰温演化规律。（a）改性样品室温塞贝克系数 $S_("RT")$ 与电导率 $sigma _("RT")$ 实测分布（按测量方向分色/分形），叠加功率因子 $P F$（灰虚线）与室温加权迁移率 $mu _("W")$（双点划线）等值线，浅色阴影区分别界定“近室温制冷优选窗口（$S_("RT") approx 195"–"230 med mu "V" thin "K"^(-1)$）”与“重掺中低温发电偏置区（$S_("RT")<175 med mu "V" thin "K"^(-1)$）”；（b）47 篇有效改性样品峰值温度 $T_("max")$ 随 $S_("RT")$ 的显著负相关演化趋势（Spearman $rho =-0.55, P<0.001$），揭示重掺抑制双极与峰温上移之间的内在物理关联。])
    v(0.15em)
    align(left, text(font: "Times New Roman", size: 7.7pt, fill: luma(50))[Fig. 3　Room-temperature electrical transport panorama and carrier-driven peak-temperature evolution from the 53-study verified database. (a) Measured modified room-temperature Seebeck coefficient $S_("RT")$ versus electrical conductivity $sigma _("RT")$ coded by measurement axis, overlaid with power factor ($P F$) and weighted mobility ($mu _("W")$) iso-contours highlighting the near-room-temperature cooling window ($195"–"230 med mu "V" thin "K"^(-1)$) and heavily doped mid-to-low-temperature generation regime ($<175 med mu "V" thin "K"^(-1)$); (b) negative correlation between peak temperature $T_("max")$ and $S_("RT")$ across 47 valid modified samples (Spearman $rho =-0.55, P<0.001$).])
  })
)

= 4. 全尺度微结构设计与热导率抑制策略

p 型 BST 中携带热量的声子平均自由程横跨三个数量级（从 $<1 med "nm"$ 的高频声子到数百纳米的低频声子）。近十余年间，晶格热导率调控已由早期单一晶粒细化演进为“点缺陷—位错应变场—纳米析出/孪晶—多晶晶界”协同的全尺度声子工程#super[\[75\]];。


== 4.1 纳米晶粒细化、热锻再结晶与纳米孪晶工程

2008 年，Poudel 等#super[\[11\]];（球磨商业锭体+直流热压，峰值 $z T=1.40$ \@ 373 K）与 Ma 等#super[\[12\]];（单质机械合金化+热压，峰值 $z T=1.30$ \@ 373 K）奠定了纳米化降热导的经典范式：两项工作均严格验证了块体各向异性低于 5%，且通过同杆 Ångstrom 法交叉复核，将室温残余热导率 $kappa _("res")$ 从区熔基体的 \~0.93–0.94 压低至 0.50–0.63 $"W" thin "m"^(-1) thin "K"^(-1)$，同时实现了百余批次 \<5% 的优异重复性。此后，电火花蚀刻制备 20–50 nm 纳米粉#super[\[76\]];、热锻动态再结晶#super[\[77, 78\]]; 与双峰晶粒混粉#super[\[79\]]; 均沿着细化晶界方向不断拓展；但反面案例同样明确：在双相粉末热挤压体系中，若高密度非共格相界过度散射空穴，所获得的声子热导降幅将不足以补偿迁移率损失，反而导致峰值 $z T$ 低于单相对照#super[\[80\]];。


针对传统随机大角度晶界“伤电又伤热”的矛盾，#strong[共格纳米孪晶（nanotwins）]; 与 #strong[梯度孪晶架构]; 成为近年重要突破口。Yu 等#super[\[81\]]; 在 $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ 中引入高密度低能孪晶界，证明其可在几乎不散射空穴的前提下有效阻挡中低频声子，实现电热协同优化；Pang 等#super[\[46\]]; 进一步在 $"Bi"_(0.5)"Sb"_(1.496)"Cu"_(0.004)"Te"_(2.98)$ 中构筑梯度纳米孪晶架构，在 350 K 下使加权迁移率 $mu _("W")$ 提升 24%、晶格热导率下降 31%，获得峰值 $z T=1.45$（350 K）与 300–500 K $z T_("avg")=1.20$，并将维氏硬度、抗压与抗弯强度同步推升至 0.94 GPa、224 MPa 与 58 MPa（17 对模块 $Delta T=200 med "K"$ 转换效率达 6.5%）；H. Qin 等#super[\[57\]]; 则在缺 Te 体系中借助高密度纳米孪晶兼顾了高抗弯强度与 473 K 高温稳定输出。


== 4.2 位错阵列与晶格应变工程：从各向异性争议到新一代可控构筑

中频声子（平均自由程约 3–30 nm）在 BST 室温晶格热导率中占核心权重，而位错核心及周边长程应变场（散射率 $tau ^(-1) prop omega ^1"–" omega ^3$）恰好精准匹配该频段（图 4c）。2015 年，S. I. Kim 等#super[\[16\]]; 在 #emph[Science]; 报道采用过量 25 wt% Te 熔甩—SPS 液相挤出法，在晶界形成间距 2.5–6 nm 的致密位错阵列，据称使 320 K 晶格热导率降至 0.33 $"W" thin "m"^(-1) thin "K"^(-1)$、30 块样品平均峰值 $z T$ 达 $1.86 plus.minus 0.15$，并在 127 对制冷模块上测得 81 K 最大温差；Hwang 等#super[\[17\]]; 随后从理论上分析了晶界位错阵列对电子输运的协同影响，K. T. Kim 等#super[\[82\]]; 与 Zhuang 等#super[\[83\]]; 也先后探索了应变诱导点缺陷与液相循环 SPS 对位错及微结构的协同调控，其中后者借助循环液相烧结诱发塑性变形位错与富 Sb 纳米析出钉扎，使峰值 $z T$ 突破 1.46（较常规 SPS 提升约 50%）。


然而，#strong[2018 年 Deng 等#super[\[38\]]; 在 #emph[Science Advances]; 发表的经典同向复现研究成为全领域评测规范的转折点];：该工作忠实复现了 25 wt% 过量 Te 液相挤出工艺及致密晶界位错阵列，但在严格区分垂直与平行压制两个轴向后发现，液相挤出过程伴随显著的 $(00l)$ 织构增强（取向因子 $F$ 从 0 升至 0.17）；#strong[在严格垂直压制同向测量下，300 K 残余热导率与无过量 Te 对照几乎一致（\~0.68 $"W" thin "m"^(-1) thin "K"^(-1)$），真实同向峰值 $z T$ 为 1.24（350 K）];，而唯有将面内电输运与面外热导率跨向组合时，才会人为复现 1.63–1.72 的超高表观 $z T$。这一重要学术争鸣促使后续研究全面回归“双轴实测、同向计算”的严谨范式。


在严格同向表征框架下，2021–2026 年的新一代位错与晶格应变工程取得了更扎实的物理与微观实证：

#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[半共格纳米析出与相变诱发位错];：Tan 等#super[\[84\]]; 引入 1 mol% $"Sb"_2"Si"_2"Te"_6$ 构筑半共格析出相及界面位错网络，在垂直压制方向维持 $>280 med "cm"^2 thin "V"^(-1) thin "s"^(-1)$ 高迁移率的同时将 300 K 残余热导降至 0.59 $"W" thin "m"^(-1) thin "K"^(-1)$（峰值 $z T=1.35$ \@ 373 K，300–473 K $z T_("avg")=1.21$）。Jin 等#super[\[25\]]; 引入 0.50 mol% 全无机钙钛矿 $"CsPbI"_3$ 纳米晶，利用烧结过程中相变应力诱发高密度晶格位错并结合界面电荷转移，在平行压制方向将 $mu _("W")$ 从 354 提升至 434 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$，使 298 K $z T$ 增至 1.28、398 K 峰值达 1.50（298–523 K $z T_("avg")=1.40$）。])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[亚纳米团簇应变与超重力定向构筑];：Zhao 等#super[\[26\]]; 将亚 1 nm Keggin 型磷钨酸多酸团簇（0.1 mol% PW）嵌入 BST 晶界与晶格，诱导强烈局域晶格应变，在平行压制方向实现同峰温（348 K）下的同步跃升（$mu _("W"): 343 arrow.r 424 med "cm"^2 thin "V"^(-1) thin "s"^(-1)$，$kappa _("res"): 0.62 arrow.r 0.47 med "W" thin "m"^(-1) thin "K"^(-1)$，$z T_("RT")=1.32$，$z T_("max")=1.46$）。Zhou 等#super[\[31\]]; 通过 1 min 超重力场快速重熔在平行压制方向同步构筑高定向织构与高密度空位/位错缺陷，推动室温 $mu _("W")$ 升至 558 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$，原文报道 300 K 晶格热导率降至约 0.26 $"W" thin "m"^(-1) thin "K"^(-1)$（按统一 SPB 洛伦兹数模型重算的室温残余热导率 $kappa _("res","RT") = 0.19 med "W" thin "m"^(-1) thin "K"^(-1)$），获得 1.97（375 K）的超高峰值与 1.66 的宽温 $z T_("avg")$。])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[刃型位错散射的直接微观佐证];：Siqi Liu 等#super[\[85\]]; 借助扫描热电势显微术（STPM）与球差校正电镜直接观测到，成分不均匀区诱导定向排布的刃型位错阵列确能导致局域热导率显著下降，从原子尺度为位错声子散射机制提供了独立实验支撑。])

== 4.3 多尺度纳米复合与异质界面声子散射

在 BST 基体中引入极微量（通常 0.01–1 vol%）功能性纳米第二相以构筑强声学失配异质界面，已成为近年来报道最为密集的单因素改性路径#super[\[75\]];：

#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[磁性与磁热纳米复合];：C. Li 等#super[\[22\]]; 在商业 $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ 中引入 0.15 wt% 超顺磁 $"Fe"_3"O"_4$ 纳米颗粒（9–18 nm），在垂直压制方向同步实现室温 $mu _("W")$ 提升（$464 arrow.r 519 med "cm"^2 thin "V"^(-1) thin "s"^(-1)$）与 $kappa _L$ 显著下降（$0.71 arrow.r 0.55 med "W" thin "m"^(-1) thin "K"^(-1)$），使 300 K $z T$ 由 1.02 跃升至 #strong[1.37（+34.3%）];、340 K 峰值由 1.13 跃升至 #strong[1.50（+32.7%）];；Xing 等#super[\[23\]]; 引入磁热相 $"LaFeSi"$ 纳米颗粒解析了原子分辨磁—热电异质界面结构；Fortulan 等#super[\[86\]]; 复合 0.125 wt% 反铁磁 $"CrSb"$ 报道 325 K 峰值 $z T=1.39$。与之相对，Jiushun Zhu 等#super[\[87\]]; 引入高达 15 wt% 的 $"Cr"_5"Te"_6$ 磁热相虽赋予磁热功能，却导致 $mu _("W")$ 从 468 暴跌至 241 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$、$z T_("max")$ 由 1.24 降至 0.68，直观印证了过量第二相对载流子输运的致命破坏。])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[硫属化合物、非晶硼/碳与高熵合金纳米复合];：Deng 等#super[\[24\]]; 在熔甩+SPS $"Bi"_(0.46)"Sb"_(1.54)"Te"_3$ 中原位引入 1.5 mol% $"ZnTe"$ 形成双位点缺陷与 10–20 nm 析出相，垂直压制方向峰值 $z T$ 达 1.40（373 K）且经 10 次热循环与 523 K/5 天退火保持稳定；G. Yang 等先后引入纳米非晶硼缺陷架构#super[\[27\]]; 与碳微纤维#super[\[28\]]; 强化中频声子散射，在 375 K 分别取得 $z T=1.6$ 以及 $z T=1.4$（300–500 K $z T_("avg")=1.25$）的优异性能；Tong 等#super[\[88\]]; 引入 0.08 wt% $"Cu"_8"GeSe"_6$ 在垂直压制方向使 $mu _("W")$ 从 442 增至 469 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$、峰值 $z T$ 达 1.30（375 K，300–500 K $z T_("avg")=1.13$）；Kumar 等#super[\[89\]]; 复合 0.1 vol% 高熵合金 $"TaNb"_2"HfZrTi"$ 纳米颗粒并完成平行与垂直双方向全套表征，平行向 $mu _("W")$ 从 332 增至 418 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$、350 K 峰值达 1.33。])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[宽禁带氧化物、碳化物与非晶框架界面];：早期 J. Li 等#super[\[90\]]; 与近期 B. Zhu 等#super[\[91\]]; 探索了 $"SiC"$ 纳米弥散对声子散射与力学性能的协同提升；Park 等#super[\[92\]]; 嵌入仅 0.01 vol% 的介孔 $"SiO"_2$ 纳米颗粒（\~80 nm），在平行压制方向将 303 K 残余热导由 0.90 降至 0.49 $"W" thin "m"^(-1) thin "K"^(-1)$（$mu _("W")\/ kappa _("res"): 450 arrow.r 881$），使室温/峰值 $z T$ 由 0.78/0.90 跃升至 1.15/1.28；Ding 等#super[\[93\]]; 复合钙钛矿型 $"ZnSnO"_3$、Cheng 等#super[\[94\]]; 引入铁电 $"BaTiO"_3$ 纳米点、S. Li 等#super[\[95\]]; 构筑 0.5 wt% 非晶聚酰亚胺（PI）晶界层以及 T. Ma 等#super[\[96\]]; 引入非晶化普鲁士蓝框架（峰值 $z T=1.56$ \@ 350 K）均展示了低模量/非晶异质界面抑制晶格热导的潜力。图 4 集中呈现了上述纳米晶界、致密位错阵列/应变场、半共格纳米析出与共格纳米孪晶四类典型全尺度声子散射微结构的原子级高分辨电镜实证。])
#figure(
  placement: auto,
  scope: "parent",
  caption: none,
  block(width: 100%, breakable: false, {
    align(center, image("figures_en_pub/Fig4_Multiscale_Microstructure_Experimental_EN.pdf", width: 100%))
    v(0.35em)
    set par(justify: true, leading: 0.48em, spacing: 0.30em, first-line-indent: 0pt)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 8.1pt)[图 4　p 型 $"Bi"_x"Sb"_(2-x)"Te"_3$ 全尺度声子散射代表性微观结构的电镜实证拼图。（a）球磨—热压纳米晶粒与无序大角度晶界 HRTEM 图像（引自文献 \[11\] Fig. 3A–B）；（b）$"Sb"_2"Si"_2"Te"_6$ 纳米析出相与基体之间形成的半共格过渡相界 HRTEM 图像（引自文献 \[84\] Fig. 2d）；（c）全无机钙钛矿 $"CsPbI"_3$ 纳米夹杂诱发致密位错阵列及几何相位分析（GPA）局域应变场分布（引自文献 \[25\] Fig. 6b–c）；（d）缺 Te 体系中五原子层（QL）共格纳米孪晶的原子分辨 STEM-HAADF 图像及结构模型（引自文献 \[57\] Fig. 3f–g）。注：本图各子图均引自原始文献 \[11, 25, 57, 84\]，正式出版前需办理版权许可。])
    v(0.15em)
    align(left, text(font: "Times New Roman", size: 7.7pt, fill: luma(50))[Fig. 4　Experimental electron-microscopy collage of representative multiscale phonon-scattering microstructures in p-type $"Bi"_x"Sb"_(2-x)"Te"_3$. (a) HRTEM images of ball-milled nanograins and high-angle grain boundaries (reproduced with permission from Ref. \[11\], Fig. 3A–B); (b) HRTEM of semi-coherent transition interface between $"Sb"_2"Si"_2"Te"_6$ nanoprecipitate and BST matrix (reproduced with permission from Ref. \[84\], Fig. 2d); (c) $"CsPbI"_3$ nanoinclusion-induced dense dislocation arrays and geometric phase analysis (GPA) strain map (reproduced with permission from Ref. \[25\], Fig. 6b–c); (d) atomic-resolution STEM-HAADF image and schematic of coherent quintuple-layer (QL) nanotwins (reproduced with permission from Ref. \[57\], Fig. 3f–g). Copyright permissions required prior to formal publication.])
  })
)

== 4.4 全尺度声子散射的频率分工与 $mu _("W")\/ kappa _("res")$ 协同边界

结合图 4 所示的全尺度微结构实证与基于 53 篇核验数据库绘制的室温/峰值分化及 $mu _("W")$–$kappa _("res")$ 三面板电热解耦全景图（图 5），各类微结构调控在物理机制上呈现鲜明的三类演化轨迹：

#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[1.]; #h(0.2em)#strong[经典纳米晶粒细化轨迹（“微损 $mu _("W")$、大降 $kappa _("res")$”）];：以 Poudel (2008)、Ma (2008) 与 Nguyen (2012) 为代表，随机纳米晶界使室温 $mu _("W")$ 适度回落 5%–8%（从 516–564 降至 488–517 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$），但将 $kappa _("res")$ 大幅削减 33%–46%，整体将质量因子指标 $mu _("W")\/ kappa _("res")$ 由 \~580–600 推升至 #strong[830–1030];，属于高效稳健的广谱降热导路径。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[2.]; #h(0.2em)#strong[电热协同解耦轨迹（“$mu _("W") arrow.t$ 与 $kappa _("res") arrow.b$ 同步推进”）];：在图 5b 中向左上方跨越等值线、并落入图 5c 第一象限（严格同向 27 组样本中占 14 组，另有 8 组落入第四象限声子散射主导区），是面向室温制冷最理想的演进方向。严格同向体系中，C. Li (2020, $"Fe"_3"O"_4$: $mu _("W")\/ kappa _("res")$ $655 arrow.r 941$)、Shin (2018, $"FeTe"_2$: $657 arrow.r 1155$)、Qu (2024, $"AgSbTe"_2$: $684 arrow.r 941$)、Liu (2022, PBM-HP 过量 Te: $698 arrow.r 899$)、Zhao (2024, PW 团簇: $554 arrow.r 898$)、Park (2026, $"SiO"_2$: $450 arrow.r 881$) 与 Jin (2024, $"CsPbI"_3$: $528 arrow.r 809$) 均成功突破或逼近 900 大关；其共性在于精准利用原子级点缺陷（高频）、位错/应变场（中频）与极微量共格/半共格界面（中低频）形成频段互补，同时避免引入高密度非共格大角度电子散射中心。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[3.]; #h(0.2em)#strong[高温发电偏置与过量复合失衡轨迹];：前者（如 Lee 2022、H. Qin 2022）在图 5a 中显著落于对角线上方的“中低温发电偏置区”并在图 5c 中落入第三象限，以室温端 $mu _("W")\/ kappa _("res")$ 持平或下降换取 375–475 K 宽温双极抑制；后者（如 15 wt% $"Cr"_5"Te"_6$ 或多金属过掺）则因超出第二相体积分数临界值（通常 \~1–2 vol%）导致 $mu _("W")$ 断崖下跌、$mu _("W")\/ kappa _("res")$ 显著恶化。])
#figure(
  placement: auto,
  scope: "parent",
  caption: none,
  block(width: 100%, breakable: false, {
    align(center, image("figures_en_pub/Fig5_ElectroThermal_Decoupling_Panorama_3Panel_EN.pdf", width: 100%))
    v(0.35em)
    set par(justify: true, leading: 0.48em, spacing: 0.30em, first-line-indent: 0pt)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 8.1pt)[图 5　基于 53 篇逐值核验块体配对数据库的室温/峰值分化与电热解耦全景。（a）47 组有效室温/峰值配对的改性室温 $z T_("RT")$（295–305 K）与各自峰值 $z T_("max")$ 分布（色条映射改性峰温 $T_("max")$），直观区分“高室温制冷区”与“中低温发电偏置区”；（b）严格同向体系室温加权迁移率 $mu _("W")$ 与 SPB 残余热导率 $kappa _("res")$ 演化矢量图（空心点→实心点表示对照→改性，叠加质量因子等值线 $mu _("W")\/ kappa _("res")$，左上边缘标注超重力极端低热导体系 Zhou 2025）；（c）严格同向 27 组配对的“加权迁移率相对变化 $Delta mu _("W")\/ mu _("W")$ vs 残余热导降幅 $- Delta kappa _("res")\/ kappa _("res")$”四象限电热解耦拆解，定量区分电热协同解耦（第 I 象限，14 组）、声子散射主导（第 IV 象限，8 组）与室温权衡/劣化（第 III 象限，3 组）。])
    v(0.15em)
    align(left, text(font: "Times New Roman", size: 7.7pt, fill: luma(50))[Fig. 5　Electro-thermal decoupling panorama constructed from the 53 cell-level verified paired bulk BST database. (a) Modified room-temperature $z T_("RT")$ (295–305 K) versus own-peak $z T_("max")$ across 47 valid pairs colored by peak temperature $T_("max")$; (b) room-temperature weighted mobility $mu _("W")$ versus SPB residual thermal conductivity $kappa _("res")$ evolution vectors for strictly co-directional systems (hollow control to filled modified symbols, overlaid with $mu _("W")\/ kappa _("res")$ contours and edge callout for Zhou 2025); (c) four-quadrant decoupling decomposition ($Delta mu _("W")\/ mu _("W")$ versus $- Delta kappa _("res")\/ kappa _("res")$) across 27 strictly co-directional pairs distinguishing synergistic decoupling (Quadrant I, 14 pairs), phonon-scattering-dominated tuning (Quadrant IV, 8 pairs), and RT trade-off/degradation (Quadrant III, 3 pairs).])
  })
)
#figure(
  placement: auto,
  scope: "parent",
  caption: none,
  kind: table,
  block(width: 100%, breakable: false, {
    set par(justify: true, leading: 0.45em, first-line-indent: 0pt)
    align(left, text(font: ("Arial", "Heiti SC"), size: 8.5pt, weight: "bold")[表 1　代表性 p 型 $"Bi"_x"Sb"_(2-x)"Te"_3$ 块体研究按策略分类汇总（含核验实算室温 $mu _("W")$ 与 $mu _("W")\/ kappa _("res")$）])
    v(0.18em)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 8.0pt, weight: "bold")[Table 1　Strategy-grouped summary of representative p-type $"Bi"_x"Sb"_(2-x)"Te"_3$ bulk studies (including verified room-temperature $mu _("W")$ and $mu _("W")\/ kappa _("res")$)])
    v(0.38em)
    set text(font: ("Times New Roman", "Songti SC"), size: 6.8pt)
    table(
      columns: (11.5%, 14.5%, 6.0%, 8.0%, 10.0%, 9.5%, 7.5%, 7.5%, 8.0%, 17.5%),
      align: (left, left, center, center, center, center, center, center, center, left),
      inset: (x: 3.5pt, y: 3.0pt),
      stroke: none,
      table.hline(stroke: 1.2pt + black),
      table.header(
        [#text(font: ("Arial", "Heiti SC"), weight: "bold")[策略类别与代表文献]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[改性体系与制备工艺]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[测试方向]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[对照→改性 $z T_("RT")$]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[对照→改性 $z T_("max")@T_("max")$]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[改性 $z T_("avg")$（温窗）]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[对照→改性 $mu _("W")$]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[对照→改性 $kappa _("res","RT")$]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[对照→改性 $mu _("W")\/ kappa _("res")$]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[核心物理机制与适用温区]],
        table.hline(stroke: 0.6pt + black),
      ),
      table.hline(stroke: 0.35pt + luma(170)),
      table.cell(colspan: 10, fill: luma(244), align: left)[#text(font: ("Arial", "Heiti SC"), weight: "bold")[#strong[一、本征点缺陷、化学计量比与双极抑制];]],
      [Liu 等 (2022) \[53\]], [+$x=0.3$ 过量 Te（PBM + HP）], [$perp \/ perp$], [1.08 → 1.22], [1.21 → 1.40 (375 K)], [1.23 (300–500 K)], [413 → 496], [0.59 → 0.55], [698 → 899], [液相助烧增织构与微纳孔协同；兼顾制冷与发电],
      [Qu 等 (2024) \[63\]], [+0.15 wt% $"AgSbTe"_2$（BM + SPS）], [$perp \/ perp$], [1.10 → 1.16], [1.22 → 1.35 (393 K)], [1.25 (303–483 K)], [492 → 544], [0.72 → 0.58], [684 → 941], [合金点缺陷降热导+压制高温双极；中低温发电],
      [Lee 等 (2022) \[62\]], [+0.05 wt% Cu（熔炼球磨 + SPS）], [$parallel \/ parallel$], [1.02 → 0.92], [1.02 → 1.31 (425 K)], [1.18–1.24 (300–500 K)], [406 → 397], [0.65 → 0.56], [625 → 706], [载流子增浓抑制双极，峰温上移 125 K；中低温发电],
      [H. Qin 等 (2022) \[57\]], [$delta =-0.03$ 缺 Te 纳米孪晶（SPS）], [$perp \/ perp$], [1.22 → 0.62], [1.33 → 1.01 (473 K)], [0.90–1.07 (303–523 K)], [478 → 311], [0.57 → 0.70], [834 → 444], [缺 Te 重掺抑制高温双极+孪晶强韧；高温端发电],
      table.hline(stroke: 0.35pt + luma(170)),
      table.cell(colspan: 10, fill: luma(244), align: left)[#text(font: ("Arial", "Heiti SC"), weight: "bold")[#strong[二、界面能带调控与能量过滤];]],
      [Shin 等 (2018) \[68\]], [+8 mol% $"FeTe"_2$（MS + SPS）], [$perp \/ perp$], [0.96 → 1.35], [1.06 → 1.52 (396 K)], [—], [459 → 531], [0.70 → 0.46], [657 → 1155], [多尺度界面势垒过滤+中频声子散射；制冷与发电],
      [H.-S. Kim 等 (2021) \[70\]], [原位析出 $"NiTe"_2\/"NbTe"_2$（MS）], [$perp \/ perp$], [0.79 → 0.98], [0.81 → 1.00 (320 K)], [—], [329 → 398], [0.81 → 0.75], [408 → 529], [适度界面势垒提升有效载流子传输能；近室温制冷],
      table.hline(stroke: 0.35pt + luma(170)),
      table.cell(colspan: 10, fill: luma(244), align: left)[#text(font: ("Arial", "Heiti SC"), weight: "bold")[#strong[三、晶界位错阵列与晶格应变工程];]],
      [S. I. Kim 等 (2015) \[16\]], [+25 wt% 过量 Te（MS + 液相 SPS）], [主文未明示], [1.25 → 1.72], [1.29 → 1.86 (320 K)], [—], [475 → 494], [0.58 → 0.35], [813 → 1392], [液相挤出构筑晶界位错阵列；需严控各向异性],
      [Deng 等 (2018) \[38\]], [+25 wt% 过量 Te 同向复现（MS + SPS）], [$perp \/ perp$], [1.06 → 1.15], [1.10 → 1.24 (350 K)], [—], [422 → 505], [0.67 → 0.68], [632 → 741], [证实织构增强与跨向虚高效应；同向评测基准],
      [Tan 等 (2024) \[84\]], [+1 mol% $"Sb"_2"Si"_2"Te"_6$（BM + PAS）], [$perp \/ perp$], [1.04 → 1.14], [1.11 → 1.35 (373 K)], [1.21 (300–473 K)], [447 → 473], [0.73 → 0.60], [609 → 787], [半共格析出相与界面位错保高迁移率；中低温发电],
      [Jin 等 (2024) \[25\]], [+0.50 mol% $"CsPbI"_3$ 纳米晶（SPS）], [$parallel \/ parallel$], [0.94 → 1.28], [1.00 → 1.50 (398 K)], [1.40 (298–523 K)], [354 → 434], [0.67 → 0.54], [528 → 809], [钙钛矿相变诱发高密度位错+电荷转移；发电/制冷],
      [Zhao 等 (2024) \[26\]], [+0.1 mol% 亚纳米 PW 团簇（SPS）], [$parallel \/ parallel$], [0.92 → 1.32], [1.01 → 1.46 (348 K)], [1.28 (298–473 K)], [343 → 424], [0.62 → 0.47], [554 → 898], [亚纳米团簇局域晶格应变，同峰温跃升；近室温制冷],
      table.hline(stroke: 0.35pt + luma(170)),
      table.cell(colspan: 10, fill: luma(244), align: left)[#text(font: ("Arial", "Heiti SC"), weight: "bold")[#strong[四、纳米晶粒细化与多尺度纳米复合];]],
      [Poudel 等 (2008) \[11\]], [球磨纳米晶 BST（BM + DC-HP）], [各向同性], [0.96 → 1.18], [1.04 → 1.40 (373 K)], [—], [537 → 495], [0.93 → 0.50], [578 → 993], [纳米晶界广谱降热导+优异批次一致性；通用基准],
      [Deng 等 (2018) \[24\]], [+1.5 mol% $"ZnTe"$（MS + SPS）], [$perp \/ perp$], [1.11 → 1.17], [1.22 → 1.40 (373 K)], [1.20 (300–500 K)], [502 → 467], [0.64 → 0.52], [787 → 902], [双位点缺陷与纳米析出协同，热循环稳健；中低温发电],
      [C. Li 等 (2020) \[22\]], [+0.15 wt% $"Fe"_3"O"_4$（水热 + SPS）], [$perp \/ perp$], [#strong[1.02 → 1.37];], [#strong[1.13 → 1.50 (340 K)];], [—], [#strong[464 → 519];], [#strong[0.71 → 0.55];], [#strong[655 → 941];], [磁性纳米相协同增 $mu _("W")$ 降 $kappa _L$，同峰温；近室温制冷],
      [Tong 等 (2022) \[88\]], [+0.08 wt% $"Cu"_8"GeSe"_6$（BM + SPS）], [$perp \/ perp$], [1.02 → 1.07], [1.02 → 1.30 (375 K)], [1.13 (300–500 K)], [442 → 469], [0.74 → 0.55], [594 → 848], [异质相界与点缺陷协同抑制热导；中低温发电],
      [Kumar 等 (2025) \[89\]], [+0.1 vol% $"TaNb"_2"HfZrTi"$ HEA（HP）], [$parallel \/ parallel$ & $perp \/ perp$], [0.93 → 1.23], [1.09 → 1.33 (350 K)], [1.26 (300–425 K)], [332 → 418], [0.62 → 0.52], [536 → 806], [改善晶粒连通性+声学失配散射（表中为 $parallel$ 轴）；制冷/发电],
      [Park 等 (2026) \[92\]], [+0.01 vol% 介孔 $"SiO"_2$（SPS）], [$parallel \/ parallel$], [0.78 → 1.15], [0.90 → 1.28 (363 K)], [—], [407 → 433], [0.90 → 0.49], [450 → 881], [极微量介孔氧化硅强声子散射且不损迁移率；制冷/发电],
      table.hline(stroke: 0.35pt + luma(170)),
      table.cell(colspan: 10, fill: luma(244), align: left)[#text(font: ("Arial", "Heiti SC"), weight: "bold")[#strong[五、工业热变形、非平衡快制与先进制备工艺];]],
      [Xu 等 (2015) \[13\]\*], [区熔 $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$ 热变形再结晶（ZM + HD）], [原文同向], [—], [\~1.36 (400 K)], [\~1.20 (300–525 K)], [—], [—], [—], [动态再结晶细晶再织构化，兼顾力学强韧；中低温发电],
      [Zheng 等 (2017) \[29\]], [$"Bi"_(0.4)"Sb"_(1.6)"Te"_3$（TIFS + PAS）], [$perp \/ perp$（改性）], [0.90 → 0.90], [0.98 → 1.15 (373 K)], [1.02 (298–523 K)], [—], [—], [—], [20 min 闪烧快制，抗弯/抗压强度提 5 倍；规模化发电],
      [Zhuang 等 (2024) \[10\]\*], [退火+热锻强韧 $("Bi","Sb")_2"Te"_3$ 微制冷块体], [原文同向], [—], [\~1.50 (348 K)], [—], [—], [—], [—], [抗弯 \~140 MPa/抗压 \~224 MPa，微制冷 $Delta T_("max")=89.3 med "K"$],
      [Zhou 等 (2025) \[31\]], [超重力场快速重熔 BST-1（1 min）], [$parallel \/ parallel$], [0.83 → 1.67], [0.87 → 1.97 (375 K)], [1.66 (300–500 K)], [453 → 558], [0.93 → 0.19], [488 → 3007], [超重力织构+高密缺陷（原文报 $kappa _L approx 0.26$，SPB 重算 0.19）；发电],
      table.hline(stroke: 1.2pt + black),
    )
    v(0.25em)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 7.4pt, fill: luma(60))[注：表中无星号条目均来自第 6 节 53 篇逐值核验配对数据库，其室温 $mu _("W")$（单位 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$）与 SPB 残余热导率 $kappa _("res","RT") = kappa _("tot") - L_("SPB") sigma T$（单位 $"W" thin "m"^(-1) thin "K"^(-1)$）基于原 PDF 同向室温 $(S, sigma , kappa _("tot"))$ 数据按 Snyder 公式统一计算，质量因子指标 $mu _("W")\/ kappa _("res")$ 单位为 $"cm"^2 thin "V"^(-1) thin "s"^(-1) thin "W"^(-1) thin "m" thin "K"$；标注 #raw("*") 者为第 1–5 节领域全景补充的工业热变形/强韧化标杆文献，仅列原文报道的核心性能指标（未混入第 6 节定量分母）。])
  })
)

= 5. 先进制备工艺、力学性能与器件界面可靠性进展

== 5.1 商用区熔（ZM）与工业热挤压（HE）/热变形（HD）工艺演进

在产业界，p 型 BST 块体制造长期沿“定向凝固区熔（ZM）→ 粉末冶金烧结（HP/SPS）→ 热挤压（HE）/热变形（HD）再织构化”的工程主线演进：

#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[1.]; #h(0.2em)#strong[商用区熔（ZM）的基准地位与固有短板];：传统区熔法通过定向缓慢凝固获得沿生长轴强 $(00l)$ 取向的粗晶锭体，在面内方向具备高达 \~450–550 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$ 的优异加权迁移率与稳定的 $z T_("RT") approx 0.95"–"1.05$，批次电学均匀性良好#super[\[8, 9\]];。但粗大层片晶粒导致其室温抗弯强度往往不足 30–50 MPa，线切割制成微型热电臂（如 $0.5 times 0.5 med "mm"^2$ 以下的微型帕尔帖制冷器）时崩边破损率极高，难以满足 5G 光模块微制冷与车载高振动服役要求#super[\[3, 9\]];。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[2.]; #h(0.2em)#strong[热变形（HD）与工业热挤压（HE）的强韧—织构协同];：为打破“区熔强织构但脆、常规多晶强韧但无织构”的二元对立，对区熔锭体或烧结坯料实施高温塑性变形已成为最具产业化潜力的升级路线。Xu 等#super[\[13\]]; 在 #emph[Acta Materialia]; 中对商用区熔 p 型 $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$ 实施热变形处理，通过动态再结晶将粗晶细化为高度织构化的多晶微结构，在显著提升力学强度的同时获得峰值 $z T=1.36$（400 K）与 300–525 K 宽温均值 $z T_("avg") approx 1.2$；Min 等#super[\[14\]]; 证实工业热挤压诱发的择优织构可显著降低多晶 $("Bi","Sb")_2"Te"_3$ 的电阻率并兼顾高机械强度；Qiu 等#super[\[15\]];、Hao Zhu 等#super[\[97\]]; 与秦逸晗等#super[\[51\]]; 进一步通过精细调控热变形、熔体旋甩平铺烧结取向度与致密位错网络，在大尺寸块体中实现了强织构、高 $z T$ 与高力学强度的统一。更具工程代表性的是，Zhuang 等#super[\[10\]]; 在 #emph[National Science Review]; 中通过“退火+热锻+成分协同设计”制备出抗弯强度达 \~140 MPa、抗压强度达 \~224 MPa 且峰值 $z T tilde.op 1.50$（348 K）的强韧 p 型 BST，并成功加工出 $2 times 2 med "mm"^2$ 微型帕尔帖制冷器，实现 #strong[89.3 K]; 的超大制冷温差；Qiang Zhang 等#super[\[98\]]; 则在 #emph[Acta Materialia]; 中通过可控界面缺陷演化推进了面向规模化发电模块的工业级 $("Bi","Sb")_2"Te"_3$ 制备。此外，Z. Li 等#super[\[40\]]; 近期在 #emph[Nature Communications]; 中揭示了反位缺陷驱动 $"Bi"_2"Te"_3$ 族晶体室温塑性（弯曲应变 $>10"%"$）的微观起源，为未来兼具韧性与高热电性能的本征塑性 BST 开辟了全新维度。])

== 5.2 快速非平衡合成与增材制造技术

面向降本增效与复杂几何器件的定制化需求，快速非平衡合成与近净成形工艺发展迅猛：

#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[闪烧、大尺寸液相烧结与超重力成形];：Zheng 等先后发展了面向商用区熔锭体的熔甩+等离子体活化烧结（MS-PAS）强韧化多晶（峰值 $z T=1.22$ \@ 340 K）#super[\[99\]];、大尺寸温场均匀化烧结#super[\[100\]]; 以及仅耗时 20 min 的热诱导闪烧（TIFS-PAS）工艺#super[\[29\]];，后者在实现空间极高均匀性（扫描塞贝克微探针标准差 6.9 $mu "V" thin "K"^(-1)$）的同时，抗弯与抗压强度达到商用 ZM 锭体的约 5 倍；Zhou 等#super[\[31\]]; 的 1 min 超重力场重熔则展示了极端外场下定向织构与缺陷工程的融合潜力。])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[3D 打印增材制造与可打印厚膜];：F. Kim 等#super[\[32\]]; 在 #emph[Nature Energy]; 开创了全无机 $"Bi"_2"Te"_3$ 基油墨挤出 3D 打印共形热电器件的先河；S. E. Yang 等#super[\[101\]]; 进一步通过多材料 3D 打印实现了成分梯度分段 BST 发电器；Song 等#super[\[102\]]; 结合贝叶斯机器学习优化挤出打印油墨配方与工艺参数，获得 $z T_("RT")=1.3$；Tanvir 等#super[\[55\]]; 则通过刮涂+无压液相烧结实现了低成本、跨年度高重复性厚膜制备。在激光粉末床增材制造方面，Qiu 等#super[\[33\]]; 借助选区激光熔化（SLM）+退火制备出强织构（$F approx 0.87$）且抗崩边优异的块体（$z T_("max")=1.10$ \@ 316 K）；但 Pindel 等#super[\[34\]]; 对激光粉末床熔融（LPBF）与脉冲电流烧结（PECS）的系统对比指出，现有直接激光成形块体仍受限于微裂纹与未熔合孔隙（$z T approx 0.5$，室温 $mu _("W")$ 跌至 194 $"cm"^2 thin "V"^(-1) thin "s"^(-1)$），致密化与残余应力控制仍是激光增材制造迈向实用化的核心障碍。])

== 5.3 器件端扩散阻挡层、界面接触电阻率与服役可靠性

当材料级峰值 $z T$ 普遍突破 1.3–1.5 后，#strong[材料与电极之间的界面连接已成为制约实际热电模块转换效率、输出功率密度与长期服役寿命的首要工程瓶颈];#super[\[103–105\]];。在工作温度（尤其是 450–523 K 发电热端）下，BST 热电臂与常用焊料（Sn/Sb/Bi 基）及 Cu 电极直接接触会发生剧烈元素互扩散与界面反应，生成高电阻脆性金属间化合物（IMC，如 $"NiTe"_"x"$、$"SnTe"$、$"Cu"_2"Te"$）及柯肯达尔孔洞，导致界面接触电阻率 $rho _c$ 急剧攀升、剪切强度衰减乃至热循环开裂。近年来该领域形成了四个关键进展方向：

#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[1.]; #h(0.2em)#strong[从传统电镀 Ni 向高稳定单质/合金阻挡层升级];：商用 $"Bi"_2"Te"_3$ 模块传统上采用电镀 Ni 作为阻挡层，但在 450–523 K 长期服役中 Ni 仍会与 Te/Sb 反应生成较厚的脆性反应层。M. Liu 与 Y. Pei 等#super[\[106\]]; 系统开展 p 型 $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ 金属扩散阻挡层高通量筛选，发现 #strong[Ti]; 兼具极低互扩散系数与优良化学相容性，界面稳定性显著优于传统 Ni，所构筑的 p-BST/Ti/Ni 单腿器件在 $Delta T=200 med "K"$ 下实现超过 6% 的稳定转换效率并耐受数千次热循环；Park 等#super[\[107\]]; 评估了 #strong[Fe–Ni–Cr]; 合金阻挡层在高温 $"Bi"_2"Te"_3$ 中的抗扩散行为；Shui 等#super[\[108\]]; 开发的 #strong[Co–P/Ni–P]; 多层非晶/微晶阻挡层则通过消除晶界快速扩散通道有效抑制元素迁移；Z. Liu 等#super[\[109\]]; 深入解析了 Ag 扩散诱发界面相对接触电阻率演化的调控机制。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[2.]; #h(0.2em)#strong[基于热—电—力耦合的理性能级/相图阻挡层设计];：为跳出传统“试错式”筛选，Miao 与 J. Jiang 等#super[\[110\]]; 近期在 #emph[Advanced Materials]; 提出#strong[热—电—力多场耦合的阻挡层设计准则];，联合相图热力学预测、热膨胀系数（CTE）匹配度与潜在反应相电阻率，定向筛选出 #strong[$"Ni"_2"SbTe"_2$]; 作为 p 型 $("Bi","Sb")_2"Te"_3$ 的理想阻挡层（$"NiTe"_2$ 对应 n 型），实现了极低接触电阻率、高剪切强度与优异抗热老化性能，所组装的 $"Bi"_2"Te"_3$ 发电模块在 $523"–"296 med "K"$ 温差下获得 #strong[7.1%]; 的转换效率与 $0.49 med "W" thin "cm"^(-2)$ 功率密度，且经 200 h 循环后性能几乎无衰减。J. Chen 等#super[\[111\]]; 亦在 #emph[Advanced Materials]; 中报道了超稳定 #strong[$"Ni"_2"P"$]; 磷化物阻挡层，进一步拓展了低扩散、低接触电阻界面材料体系。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[3.]; #h(0.2em)#strong[低温与中高温分段模块集成];：除单级 BST 模块在 $Delta T approx 164"–"250 med "K"$ 下实测效率达 5.2%–7.3%#super[\[25, 29, 31, 73, 84, 96, 110\]];（单级微制冷温差达 70–89.3 K#super[\[10, 11, 16, 62\]];）外，将 p 型 BST 与中温 GeTe 或半哈斯勒（Half-Heusler）合金进行相容因子匹配构筑分段热电臂#super[\[112, 113\]];，已可将宽温差模块转换效率推升至 12% 量级。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[4.]; #h(0.2em)#strong[长期热老化与冷热循环可靠性的现实警示];：器件级老化实验表明，材料端引入的高活性过量 Te 或易挥发第二相在高温电场与温度梯度长期耦合下可能诱发元素迁移——例如 Cao 等#super[\[54\]]; 对 3 wt% 过量 Te 工业区熔模块开展 250 °C/1000 h 长期热老化后，观测到交流内阻上升约 11%、材料有效 $z T$ 衰减 8%–12%。因此，理想的热电接头不仅要求初始界面接触电阻率 $rho _c < 10 med mu Omega dot "cm"^2$，还必须通过百小时以上高温等温老化与数百至上千次冷热冲击循环的严苛考核#super[\[103, 104, 110\]];。])

== 5.4 工艺—力学—界面协同的工程转化判据

综合图 6 展示的微臂切割抗崩边与模块级发电/制冷性能转化全景以及表 2 对五类核心制备工艺与五类主流扩散阻挡层的工程对比可见：商用 #strong[ZM]; 胜在成本与面内迁移率稳定，但受制于抗弯强度偏低及微臂线切割极易解理崩边（图 6a）；#strong[HE/HD 热变形再织构化]; 是当前最接近大规模替代 ZM 的综合优选路线，可在保留强织构（高 $mu _("W")$）的同时将抗弯强度提升 3–5 倍并支撑 89.3 K 级微制冷（图 6e）；#strong[MS/BM + SPS/PAS 纳米烧结]; 便于引入复杂多尺度缺陷与纳米复合相，单级发电效率已达 6.0%–7.3%（图 6d），但需严格把控大尺寸坯体烧结温场均匀性与致密度；#strong[超重力/闪烧等极端非平衡工艺]; 周期极短且实验室单级效率达 5.2%–6.4%，但装备放大与连续化生产仍待验证；#strong[挤出 3D 打印与 SLM 激光成形]; 在微型臂抗崩边与异形共形器件中具有独特优势（图 6a–c），其中激光熔融路线仍需优先攻克微裂纹与孔隙率控制。在器件界面侧（表 2 下半部），从传统电镀 Ni 升级至 Ti、热—电—力耦合筛选的 $"Ni"_2"SbTe"_2$、$"Ni"_2"P"$ 磷化物及非晶 Co–P/Ni–P 多层阻挡层，已成为跨越“高 $mu _("W")\/ kappa _("res")$ → 高抗弯/抗压强度 → 低 $rho _c$ 稳定阻挡层 → 长期热循环零显著衰减”四道完整工程门槛的关键支撑。

#figure(
  placement: auto,
  scope: "parent",
  caption: none,
  block(width: 100%, breakable: false, {
    align(center, image("figures_en_pub/Fig6_Processing_and_Device_Translation_EN.pdf", width: 100%))
    v(0.35em)
    set par(justify: true, leading: 0.48em, spacing: 0.30em, first-line-indent: 0pt)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 8.1pt)[图 6　p 型 $"Bi"_x"Sb"_(2-x)"Te"_3$ 先进制备工艺与器件级性能转化全景。（a）$0.2 times 0.2 med "mm"^2$ 微臂切割抗崩边对比（左为易解理崩边的商用 ZM 块体，右为完好无损的 SLM 3D 打印块体，引自文献 \[33\] Fig. 9a–b）；（b）SLM 制备的宏观（$4 times 4 med "cm"^2$）与微型（$4 times 4 med "mm"^2$）热电模块实物（引自文献 \[33\] Fig. 10a）；（c）超重力工艺制备的 127 对实用发电模块实物（引自文献 \[31\] Fig. 4a 插图）；（d）近年单级 p 型 BST 发电模块与单腿器件实测转换效率 $eta$ 随工作温差 $Delta T$ 分布（叠加 $z T_("avg")=0.7$ 与 $1.2$ 理论参考曲线及宽温分段模块 12% 标杆注释）；（e）单级帕尔帖微制冷实测最大温差 $Delta T_("max")$ 对比（区分近室温热端 $T_("h") approx 300 med "K"$ 与温热端 $T_("h") approx 343"–"348 med "K"$）。注：子图（a–c）实物照片引自原始文献 \[31, 33\]，正式出版前需办理版权许可。])
    v(0.15em)
    align(left, text(font: "Times New Roman", size: 7.7pt, fill: luma(50))[Fig. 6　Advanced fabrication and device-level translation panorama of p-type $"Bi"_x"Sb"_(2-x)"Te"_3$. (a) Micro-leg dicing resilience ($0.2 times 0.2 med "mm"^2$) comparing cleaved commercial ZM (left) versus intact SLM 3D-printed bulk (right) (reproduced with permission from Ref. \[33\], Fig. 9a–b); (b) macro- ($4 times 4 med "cm"^2$) and micro-scale ($4 times 4 med "mm"^2$) SLM thermoelectric modules (Ref. \[33\], Fig. 10a); (c) 127-pair super-gravity power-generation module (Ref. \[31\], Fig. 4a inset); (d) measured conversion efficiency $eta$ versus operating temperature difference $Delta T$ for single-stage BST modules and unicouples (with $z T_("avg")=0.7\/1.2$ theoretical guides and 12% segmented-module benchmark); (e) single-stage Peltier cooling maximum temperature drop $Delta T_("max")$ grouped by hot-side temperature $T_("h")$. Copyright permissions required for panels (a–c) prior to formal publication.])
  })
)
#figure(
  placement: auto,
  scope: "parent",
  caption: none,
  kind: table,
  block(width: 100%, breakable: false, {
    set par(justify: true, leading: 0.45em, first-line-indent: 0pt)
    align(left, text(font: ("Arial", "Heiti SC"), size: 8.5pt, weight: "bold")[表 2　p 型 $"Bi"_x"Sb"_(2-x)"Te"_3$ 五类主流制备工艺与五类典型扩散阻挡层工程指标对比])
    v(0.18em)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 8.0pt, weight: "bold")[Table 2　Engineering comparison of five major fabrication routes and five representative diffusion barrier layers for p-type $"Bi"_x"Sb"_(2-x)"Te"_3$])
    v(0.38em)
    set text(font: ("Times New Roman", "Songti SC"), size: 7.2pt)
    table(
      columns: (14.5%, 17.0%, 14.5%, 17.5%, 28.0%, 8.5%),
      align: (left, left, center, left, left, center),
      inset: (x: 3.5pt, y: 3.0pt),
      stroke: none,
      table.hline(stroke: 1.2pt + black),
      table.header(
        [#text(font: ("Arial", "Heiti SC"), weight: "bold")[工程类别与技术路线]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[微结构与织构特征]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[典型峰值 $z T_("max")$ / 宽温 $z T_("avg")$]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[典型力学性能与加工性]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[代表性器件性能与核心工程瓶颈]], [#text(font: ("Arial", "Heiti SC"), weight: "bold")[代表文献]],
        table.hline(stroke: 0.6pt + black),
      ),
      table.hline(stroke: 0.35pt + luma(170)),
      table.cell(colspan: 6, fill: luma(244), align: left)[#text(font: ("Arial", "Heiti SC"), weight: "bold")[#strong[一、块体制备工艺路线];]],
      [商用区熔定向凝固（ZM）], [粗大定向柱状晶，沿生长轴强 $(00l)$ 织构], [$z T_("RT") approx 0.95"–"1.05$], [抗弯强度常 $<30"–"50 med "MPa"$；$(00l)$ 易解理、微臂切割崩边率高], [模块效率约 3.65%–4.2%，制冷 $Delta T_("max") approx 63.1 med "K"$（$T_h approx 300 med "K"$）；工业成本最低、均匀性佳], [\[8, 9, 29, 31, 33, 54\]],
      [工业热挤压 / 热变形（HE / HD）], [动态再结晶细晶再织构化，兼顾取向与高密度位错], [$z T_("max") approx 1.36"–"1.50$；$z T_("avg") approx 1.20$], [抗弯可达 \~140 MPa、抗压 \~224 MPa（较 ZM 提升 3–5 倍），适配 $2 times 2 med "mm"^2$ 微制冷加工], [微制冷 $Delta T_("max")$ 达 #strong[89.3 K];（$T_h=348 med "K"$）；最具规模化替代 ZM 潜力，需精控变形温压与织构一致性], [\[10, 13–15, 97, 98\]],
      [熔甩/球磨 + 等离子烧结（MS/BM–SPS/PAS）], [纳米晶粒、多尺度析出相、孪晶与界面位错可控构筑], [$z T_("max") approx 1.30"–"1.61$；$z T_("avg") approx 1.13"–"1.47$], [抗弯 \~58 MPa、抗压 \~224 MPa（梯度孪晶）；各向同性或可控弱织构], [单级模块发电效率 #strong[6.0%–7.3%];（$Delta T=200"–"250 med "K"$），制冷 64–81 K；大尺寸坯体烧结温场均匀性待控], [\[11, 18, 20, 22, 25, 46, 84, 100\]],
      [非平衡快制（TIFS 闪烧 / 超重力重熔）], [20 min 闪烧致密纳米晶，或 1 min 超重力高织构+高密缺陷], [$z T_("max")=1.15$（闪烧）至 $1.97$（超重力）；$z T_("avg")=1.02"–"1.66$], [闪烧抗弯/抗压强度达商用 ZM 的 \~5 倍，微区塞贝克均匀性优异], [闪烧 71 对模块效率 5.2%（$Delta T=250 med "K"$），超重力 127 对模块 6.4%（$Delta T=184 med "K"$）；连续化放大装备尚待成熟], [\[29, 31\]],
      [3D 打印增材制造（DIW 油墨挤出 / SLM-LPBF）], [共形近净成形或高织构（SLM $F approx 0.87$）细晶柱状组织], [DIW $z T_("RT")=1.30$；SLM $z T_("max")=1.10$（LPBF 未优化态 \~0.5）], [SLM 块体 $0.2 times 0.2 med "mm"^2$ 微臂切割无崩边，抗加工脆裂显著优于 ZM], [SLM 127 对发电效率 4.0%（$Delta T=170 med "K"$）、制冷 64.8 K；激光路线仍面临微裂纹与未熔合气孔瓶颈], [\[32–34, 55, 101, 102\]],
      table.hline(stroke: 0.7pt + black),
      table.cell(fill: luma(242))[#text(font: ("Arial", "Heiti SC"), weight: "bold")[#strong[二、器件端扩散阻挡层体系];]], table.cell(fill: luma(242))[#text(font: ("Arial", "Heiti SC"), weight: "bold")[#strong[界面化学与扩散特征];]], table.cell(fill: luma(242))[#text(font: ("Arial", "Heiti SC"), weight: "bold")[#strong[接触电阻率 $rho _c$ 与热电耦合];]], table.cell(fill: luma(242))[#text(font: ("Arial", "Heiti SC"), weight: "bold")[#strong[热机械匹配与老化稳定性];]], table.cell(fill: luma(242))[#text(font: ("Arial", "Heiti SC"), weight: "bold")[#strong[工程定位与关键优势];]], table.cell(fill: luma(242))[#text(font: ("Arial", "Heiti SC"), weight: "bold")[#strong[代表文献];]],
      table.hline(stroke: 0.45pt + black),
      [传统电镀 Ni 阻挡层], [商用成熟工艺；450–523 K 长时服役易与 Te/Sb 反应生成脆性 $"NiTe"_x$ IMC], [初始 $rho _c$ 可控，但长时高温老化后因 IMC 增厚与柯肯达尔孔洞抬升内阻], [高温热循环下反应层脆化开裂风险升高], [现有近室温微制冷主流基准；中低温发电热端长时可靠性承压], [\[103–106\]],
      [单质 Ti 阻挡层], [高通量筛选出的低互扩散系数、高化学相容单质界面], [低界面电阻，保障单腿器件高电输出], [显著优于传统 Ni，耐受数千次冷热循环无明显退化], [p-BST/Ti/Ni 单腿发电 $Delta T=200 med "K"$ 效率 $>6"%"$，兼顾工艺简洁与稳定性], [\[106\]],
      [$"Ni"_2"SbTe"_2$ 化合物阻挡层], [热—电—力多场耦合与相图热力学定向筛选的本征相容层], [极低接触电阻率，最大化保留材料级高 $z T$], [热膨胀系数（CTE）匹配度优、高剪切强度；200 h 循环近乎零衰减], [523–296 K 发电模块实测效率达 #strong[7.1%];（功率密度 $0.49 med "W" thin "cm"^(-2)$），代表理性设计新范式], [\[110\]],
      [$"Ni"_2"P"$ 磷化物阻挡层], [化学键合稳定、极低原子互扩散速率的非传统磷化物势垒], [低界面接触电阻且长期服役保持稳定], [高温等温老化下有效阻断电极/焊料元素向 BST 渗透], [面向中低温高可靠发电模块的下一代超稳定界面候选材料], [\[111\]],
      [Co–P / Ni–P 多层非晶阻挡层], [非晶/微晶多层结构消除晶界快速扩散通道], [维持低接触电阻率，抑制界面反应相连续生长], [优异的抗热扩散与抗热冲击综合屏障能力], [兼容成熟化学镀工艺，易于向工业模块产线平滑导入], [\[108\]],
      table.hline(stroke: 1.2pt + black),
    )
    v(0.25em)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 7.4pt, fill: luma(60))[注：表中各项性能区间与代表性器件指标均严格汇总自本文第 5 节已核验参考文献（未作外推估算）；“—”表示所引文献未统一报告该项定量数据。])
  })
)

= 6. 基于 53 篇同文配对数据库的定量元分析与客观反思

为避免常规综述仅凭少数最高纪录产生定性乐观偏差，本节严格依托课题组构建并完成原始 PDF 逐值核验的 #strong[53 篇具备同文未改性对照的块体 p 型 BST 配对数据库];（含 53 组主配对、15 组次配对及 1,378 个逐值溯源单元格，覆盖 2008–2026 年），对改性策略的真实定量增益、温区漂移与热导模型稳健性进行客观评估。

#block(width: 100%, fill: rgb("#F7FAFC"), stroke: (left: 2.2pt + rgb("#2B6CB0")), inset: (left: 7pt, right: 6pt, y: 5pt), {
  set text(size: 8.5pt)
  set par(leading: 0.54em, first-line-indent: 0pt, justify: true)
  [#strong[抽样边界与口径透明说明];：本定量数据库来源于项目初筛检索的 300 篇题录（1963–2026 年）及本地成功获取全文的 123 篇关联 PDF（另含 1 篇库外综述共 124 份本地全文）。受各出版商机构订阅与开放获取权限差异影响，300 篇题录的本地全文获取率存在显著出版商不均衡：ACS 达 96.8%（30/31）、Springer Nature 达 83.9%（26/31）、RSC 达 41.9%（13/31），而 Wiley 仅为 15.9%（7/44）、Elsevier 仅为 7.5%（6/80）、AIP 为 5.0%（1/20）。由此导致最终进入 53 篇逐值核验配对库的文献中，ACS 占 16 篇（30.2%）、RSC 与 Springer Nature 各占 9 篇（17.0%），而 Wiley 仅 3 篇（5.7%）、Elsevier 仅 1 篇（1.9%）。为严格守住数据逐值可溯源底线，本节所有定量统计均#strong[严格锁定在这 53 篇已完成原始 PDF 全量核验的配对样本内];，未将第 1–5 节新增引用的未逐值数字化顶刊文献混入分母；相应地，本节结论应审慎解读为“可获取同文配对块体子集内的定量规律与评测共性问题”，而非对全部出版商体系的无偏普查。]
})

== 6.1 固定室温增益与各自峰值增益的温区错位

按电/热测量方向披露完整度与是否单因素改性，将 53 篇配对研究划分为四个严谨度层级：

#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[层级 1（严格电热同向且单因素改性）];：19 篇（其中 16 篇在 295–305 K 室温窗口具备完整配对数据）；])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[层级 2（严格电热同向但多因素/工艺共变）];：10 篇；])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[层级 3（电或热测试方向至少一轴未明确报告）];：20 篇（占 #strong[37.7%];）；])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)#strong[层级 4（存在明确跨向测量或热电物理自洽硬违背）];：4 篇#super[\[33, 34, 77, 114\]];。])

在统一对数比效应量（几何平均增幅与自助法 95% 置信区间，bootstrap CI）及严格集合嵌套筛选（$S_(n+1) subset.eq S_n$）下，定量结果呈现三项核心特征（图 7）：

#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[1.]; #h(0.2em)#strong[峰值增益显著高于固定室温增益，且半数以上伴随峰温上移];：在严格层级 1 内部，各自峰值 $z T_("max")$ 的几何平均增幅为 #strong[+20.3%];（$n=19$，自助法 95% 置信区间：+9.1% 至 +28.2%）；而在 295–305 K 匹配室温下，几何平均增幅收窄为 #strong[+11.8%];（$n=16$，中位 +11.3%，非参数检验 $P=0.039$；剔除故意偏向 473 K 高温发电的极端案例 H. Qin 2022 的 -48.6% 后为 #strong[+17.8%];，自助法 95% 置信区间：+8.4% 至 +26.9%）。全部有效峰值配对中有 #strong[61.2%（30/49）];、层级 1 中有 #strong[55.6%（10/18）]; 对照与改性样品的峰温差超过 5 K，且图 7c 清晰证实峰温上移幅度 $Delta T_("max")$ 与“峰值增幅减去室温增幅”呈强正相关（Spearman $rho = 0.87, P < 0.001$）。这意味着许多以“峰值 $z T$ 提升 25%–50%”为亮点的改性工作，其相当一部分贡献来自将峰温推向 375–425 K 的双极抑制，并不能直接折算为 300 K 室温制冷增益。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[2.]; #h(0.2em)#strong[不同门槛与基线口径下的留存率分化];：以保守的 20% 增幅（参考国际循环比对跨实验室不确定度量级#super[\[35–37\]];，需注意同实验室配对重复性误差通常小于跨实验室误差，故 20% 仅作工程参考门槛而非普适显著性判据）与竞争基线 $>= 1.00$ 为条件，严格层级 1 合格研究在#strong[各自峰值];上的达标率为 #strong[8/13（61.5%）];（对应全部 57 篇入围块体文献的 8/57 = 14.0%），而在#strong[固定室温（295–305 K）];上仅 #strong[1/9（11.1%，C. Li 2020#super[\[22\]];）]; 达标；若室温对照基线门槛适度放宽至 $>= 0.90$，达标数则升至 #strong[5/13（38.5%）];（增加 Shin 2018、Jin 2024、Zhao 2024 与 Kumar 2025，四者室温对照恰位于 0.92–0.96 区间）。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[3.]; #h(0.2em)#strong[方向信息缺失的真实风险在于放行极端异常值];：如图 7a 所示，未校正的层级 3 室温几何均值表面高达 #strong[+42.5%];（$n=17$），但这主要由极低对照基线（如对照仅 0.17 或 0.36）与多因素工艺共变案例拉动；一旦剥离多因素共变与边界低基线极值，层级 3 单因素子集的室温均值（#strong[+18.5%];，$n=11$）与层级 1 去极值均值（#strong[+17.8%];，$n=15$）高度接近（双样本检验 $P=0.91$）。这客观表明，省略测试方向说明并不会系统抬高每一篇普通论文的均值，但其最大隐患在于使审稿人与后续数据库无法识别高风险的极端各向异性个案。])
#figure(
  placement: auto,
  scope: "parent",
  caption: none,
  block(width: 100%, breakable: false, {
    align(center, image("figures_en_pub/Fig7_Nested_Waterfall_and_Endpoints_EN.pdf", width: 100%))
    v(0.35em)
    set par(justify: true, leading: 0.48em, spacing: 0.30em, first-line-indent: 0pt)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 8.1pt)[图 7　53 篇同文配对 p 型 BST 研究的定量元分析结果。（a）不同实验严谨度层级下固定室温（295–305 K）与各自峰值 $z T$ 的几何平均增幅及自助法 95% 置信区间（浅灰底纹突出“层级 1 去极值”与“层级 3 单因素同类可比”两组基准）；（b）严格满足集合嵌套关系（$S_(n+1) subset.eq S_n$）的室温主终点与各自峰值次终点累计筛选曲线；（c）层级 1 合规研究中峰温偏移 $Delta T_("max")$ 与“峰值增幅减去室温增幅”的显著正相关关系（Spearman $rho =0.87, P<0.001$）。])
    v(0.15em)
    align(left, text(font: "Times New Roman", size: 7.7pt, fill: luma(50))[Fig. 7　Quantitative meta-analysis of the 53 within-paper paired p-type BST studies. (a) Geometric mean $z T$ gains and bootstrap 95% confidence intervals at matched room temperature (295–305 K) versus own peak across experimental rigor tiers (shaded bands highlight apples-to-apples single-factor Tier 1 and Tier 3 benchmarks); (b) strictly nested ($S_(n+1) subset.eq S_n$) cumulative screening curves comparing matched-RT and own-peak endpoints; (c) positive correlation between peak-temperature shift $Delta T_("max")$ and the peak-minus-RT gain divergence among RT-compliant Tier 1 studies (Spearman $rho =0.87, P<0.001$).])
  })
)

== 6.2 残余热导率降幅的洛伦兹数模型敏感性

针对 51 篇具备完整室温 $(S, sigma , kappa _("tot"))$ 数据的配对研究，基于统一定义 $kappa _("res") = kappa _("tot") - L sigma T$，我们在 Candolfi 等#super[\[39\]]; 室温外推的非弹性缩放区间 $f = L\/L_("SPB") in [0.70, 1.00]$、二维物理容许非对称域（$|f_("mod")-f_("ctrl")| <= 0.15$）及含相关测量误差蒙特卡洛情景 F（$P("降幅">= 15"%")>= 80"%"$）下进行了全部 8 种分母口径（D1–D8）的系统复算（图 8）：

#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)在全部按标准弹性 SPB 重算显示 $kappa _("res")$ 降幅 $>= 15"%"$ 的 28 篇研究（口径 D4）中，有 #strong[21/28（75.0%）]; 在整个 $f in [0.70, 1.00]$ 共同缩放区间均保持 $>= 15"%"$ 降幅。])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)然而，一旦聚焦于 #strong[295–305 K 合规的严格同向单因素研究（口径 D7，$N=10$）];，由于多数体系的起始 SPB 降幅落在 16%–26% 的温和区间（中位 21.0%）且改性后电导率上升加大了 $kappa _e$ 扣除权重，当 $f$ 下调至 0.70 时，#strong[6/10（60.0%）]; 案例的残余热导降幅收窄至 7.7%–13.1%；仅有 #strong[4/10（40.0%）];（Park 2026、Shin 2018、Zhao 2024、C. Li 2020）在共同缩放、迁移率一致非对称二维域及情景 F 误差传播下全部保持高置信稳健（图 8b–c）。同时，这 10 篇中有 #strong[7/10（70.0%）]; 在原文中实为未剥离双极项的 $kappa _L + kappa _("bip")$。])
#block(below: 0.42em, pad(left: 0.85em)[#set par(first-line-indent: -0.85em); • #h(0.25em)这一结果给出了清晰的物理评测边界：当某改性策略的室温残余热导降幅在 15%–25% 边缘且伴随电导率明显升高时，仅凭单一弹性 $L_("SPB")$ 点值不足以确证纯晶格声子散射机制，必须结合洛伦兹数敏感性区间、加权迁移率演化及低温段热导率数据综合判定。])
#figure(
  placement: auto,
  scope: "parent",
  caption: none,
  block(width: 100%, breakable: false, {
    align(center, image("figures_en_pub/Fig8_Lorenz_Model_Sensitivity_EN.pdf", width: 100%))
    v(0.35em)
    set par(justify: true, leading: 0.48em, spacing: 0.30em, first-line-indent: 0pt)
    align(left, text(font: ("Times New Roman", "Songti SC"), size: 8.1pt)[图 8　残余热导率 $kappa _("res")= kappa _("tot")-L sigma T$ 降幅的洛伦兹数模型敏感性分析。（a）全部 8 种分母口径（D1–D8）在共同非弹性缩放 $f in [0.70, 1.00]$ 及含相关测量误差情景 F（$P>= 80"%"$）下维持 $>= 15"%"$ 降幅的研究占比；（b）10 篇 295–305 K 合规层级 1 研究（口径 D7）的残余热导比值 $R_( kappa _("res"))$ 随 $f$ 演化轨迹（绿色实线 4 篇稳健、橙色虚线 6 篇模型敏感）；（c）二维非对称 $(f_("ctrl"), f_("mod"))$ 平面上口径 D7 维持 $>= 15"%"$ 降幅的通过篇数热图（实线为共同缩放，红虚线框为物理容许非对称带 $|f_("mod")-f_("ctrl")|<= 0.15$）。])
    v(0.15em)
    align(left, text(font: "Times New Roman", size: 7.7pt, fill: luma(50))[Fig. 8　Lorenz-number model sensitivity of residual thermal conductivity ($kappa _("res")= kappa _("tot")-L sigma T$) reductions. (a) Robustness rates for sustaining $>= 15"%"$ reduction across all eight denominator cohorts (D1–D8) under common inelastic scaling $f in [0.70, 1.00]$ and correlated-error Monte Carlo Scenario F ($P>= 80"%"$); (b) $R_( kappa _("res"))(f)$ trajectories for the 10 RT-compliant Tier 1 studies (cohort D7; 4 robust solid green curves versus 6 model-sensitive dashed orange curves); (c) 2D asymmetric $(f_("ctrl"), f_("mod"))$ pass-count heatmap for cohort D7 (solid diagonal: common scaling; dashed red band: physically admissible asymmetry $|f_("mod")-f_("ctrl")|<= 0.15$).])
  })
)

== 6.3 原始文献报告规范与证据链完整度的匿名汇总反思

对 53 篇原始 PDF 的系统匿名复核，揭示出当前热电实验文献中四类值得全领域共同改进的共性短板：

#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[1.]; #h(0.2em)#strong[测量方向与比热容方法披露不足];：53 篇块体研究中高达 #strong[37.7%（20/53）]; 未在正文明确标注电学与/或热学测试方向，另有不少工作直接采用 Dulong–Petit 理论定值代替实测差示扫描量热（DSC）比热容，增加了跨文献绝对热导率比较的系统不确定度。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[2.]; #h(0.2em)#strong[原始图表与正文数值一致性瑕疵普遍存在];：匿名统计显示，约 #strong[30.2%（16/53）]; 的论文在正文叙述、汇总表格与输运曲线之间存在未能内部消解的数值或样品归属冲突（若计入可明确识别的曲线图例互换或绘图偏移，比例升至 #strong[41.5%，22/53];）。这提醒材料信息学研究者，切忌将自动化抓取的文献原始曲线或摘要单点不经物理自洽检验直接用于机器学习建模#super[\[115\]];。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[3.]; #h(0.2em)#strong[误差棒、批次重复性与热循环验证严重缺位];：#strong[71.7%（38/53）]; 的研究未在输运性能曲线中标注重复测试误差棒或标准差，绝大多数文献（49/53）缺少可量化重复测量方差，且仅极少数报告了多批次一致性或百小时级等温退火后的性能保持率。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[4.]; #h(0.2em)#strong[机制证据链的严格联合判别与择优筛选效应];：若要求同一篇论文#strong[自身同时满足];严格同向、同温、单因素、竞争基线、直接显微/谱学证据、洛伦兹模型稳健、具备热电重复性且排除载流子共变等全套条件（禁止将甲论文的显微图像与乙论文的热导数据跨篇拼接），则现有 53 篇配对库中尚无任一具体声子散射机制实现完全解耦的独立确证，仅#strong[界面与纳米析出相声子散射];族有两篇无内部冲突研究单篇联合通过前 8 项客观指标。此外，常规改性实验通常在同一基体对照上筛选多组（平均约 4 组）不同掺杂或复合配方并择优报道最佳组分；当对照组因偶发测量波动偏低时，这种正常的实验寻优与择优报道机制本身就会自然放大低基线对照的表观增益幅度。因此，仅凭已发表文献中正结果占多数，尚不足以量化推断领域发表偏倚的真实程度，最务实的改进路径是鼓励同步公布完整剂量梯度数据与基体参照分布#super[\[115\]];。])

= 7. 挑战与未来展望

综合近十余年的材料创新、工程工艺演进及定量反思，未来 p 型 $"Bi"_x"Sb"_(2-x)"Te"_3$ 块体热电材料进一步迈向高效率、高可靠规模化应用，建议重点推进以下四个方向：

#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[1.]; #h(0.2em)#strong[坚持“近室温制冷”与“中低温发电”双轨精准设计];：针对 250–320 K 帕尔帖微制冷应用，应以 300 K 匹配 $z T_("RT")$、高功率因子及高 $mu _("W")\/ kappa _("res")$ 为核心目标，严控峰温不高于 340–350 K，避免因过度重掺抑制双极而损伤室温制冷性能；针对 300–500 K 低品位余热发电，则应以统一温窗积分的 $z T_("avg")$ 与实际温差模块转换效率 $eta$ 为首要判据，充分利用深能级调控、异价固溶与共格界面协同拓展宽温平台。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[2.]; #h(0.2em)#strong[打通“强韧化工艺—阻挡层界面—长时服役”全链条工程闭环];：加快推进工业热挤压/热变形再织构化及大尺寸均匀烧结工艺的产线放大，将抗弯强度稳定提升至 100–150 MPa 量级以适配微型热电臂精密加工；在器件端，推广基于热—电—力耦合相图设计的新型高稳定扩散阻挡层（如 Ti、$"Ni"_2"SbTe"_2$、非晶 Co–P/Ni–P 与磷化物），将初始接触电阻率 $rho _c$ 控制在 $10 med mu Omega dot "cm"^2$ 以内，并建立百小时高温等温老化与千次冷热冲击循环的标准化可靠性评价体系。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[3.]; #h(0.2em)#strong[推行方向明示、实测 $C_p$ 与模型敏感性并重的规范化表征];：建议在层状 BST 块体报道中常规配图说明电学测试条与激光闪射圆片相对压制/凝固轴的取样方向，优先采用实测 DSC 比热容并明确区分残余热导 $kappa _("res") = kappa _L + kappa _("bip")$ 与纯声子热导 $kappa _L$；针对 15%–25% 边缘区间的热导降幅，补充不同洛伦兹数模型（含非弹性缩放区间）下的敏感性评估，并公开完整掺杂剂量系列与多批次重复性数据。])
#block(below: 0.42em, pad(left: 1.25em)[#set par(first-line-indent: -1.25em); #strong[4.]; #h(0.2em)#strong[构建逐值可溯源、方向分离的高置信度热电数据库赋能智能设计];：现有文献普遍存在方向缺失与图文误差，直接抓取极易污染机器学习训练集。未来应结合高通量自动提取、物理代数自洽校验与加权迁移率 $mu _("W")$ 统一标定，建设区分形态、测试方向与温度锚点的高质量开放数据库，并与第一性原理缺陷/界面相图计算耦合，实现面向指定温区与力学指标的逆向材料设计。])

= 数据与代码可用性声明（Data and Code Availability）

本文第 6 节定量元分析所依托的 53 篇同文配对块体 p 型 $"Bi"_x"Sb"_(2-x)"Te"_3$ 逐值溯源数据库、全部数据图对应的可导入 OriginPro 原始作图数据表（#raw("origin_data/*.csv")）、全套国际英文期刊标准 600 DPI 栅格与可编辑矢量图件（#raw("figures_en_pub/*.pdf, *.svg")）及完整复算绘图脚本已整理归档于本项目开源代码仓库（投稿阶段可根据审稿人要求提供完整数据包，录用后于【待填：如 GitHub / Zenodo / ScienceDB 永久链接】公开获取）。


= 利益冲突声明（Conflict of Interest）

作者声明本文不存在任何潜在的经济或非经济利益冲突（【投稿前请按实际基金资助与作者署名情况核对补充致谢与基金项目编号】）。


= 参考文献

#{
  set text(font: ("Times New Roman", "Songti SC"), size: 7.7pt)
  set par(leading: 0.46em, spacing: 0.36em, first-line-indent: 0pt, hanging-indent: 2.1em, justify: true)
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[1\] Snyder G J, Toberer E S. Complex thermoelectric materials. #emph[Nature Materials];, 2008, #strong[7];: 105–114. #link("https://doi.org/10.1038/nmat2090")[https:/​/​doi.org/​10.1038/​nmat2090];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[2\] Pei J, Cai B, Zhuang H-L, et al. $"Bi"_2"Te"_3$-based applied thermoelectric materials: research advances and new challenges. #emph[National Science Review];, 2020, #strong[7];: 1856–1858. #link("https://doi.org/10.1093/nsr/nwaa259")[https:/​/​doi.org/​10.1093/​nsr/​nwaa259];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[3\] Mao J, Chen G, Ren Z. Thermoelectric cooling materials. #emph[Nature Materials];, 2021, #strong[20];: 454–461. #link("https://doi.org/10.1038/s41563-020-00852-w")[https:/​/​doi.org/​10.1038/​s41563-​020-​00852-​w];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[4\] Shi X-L, Zou J, Chen Z-G. Advanced thermoelectric design: from materials and structures to devices. #emph[Chemical Reviews];, 2020, #strong[120];: 7399–7515. #link("https://doi.org/10.1021/acs.chemrev.0c00026")[https:/​/​doi.org/​10.1021/​acs.chemrev.0c00026];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[5\] Tan G, Zhao L-D, Kanatzidis M G. Rationally designing high-performance bulk thermoelectric materials. #emph[Chemical Reviews];, 2016, #strong[116];: 12123–12149. #link("https://doi.org/10.1021/acs.chemrev.6b00255")[https:/​/​doi.org/​10.1021/​acs.chemrev.6b00255];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[6\] Liu Z, Sato N, Gao W, et al. Demonstration of ultrahigh thermoelectric efficiency of \~7.3% in $"Mg"_3"Sb"_2$/$"MgAgSb"$ module for low-temperature energy harvesting. #emph[Joule];, 2021, #strong[5];: 1196–1208. #link("https://doi.org/10.1016/j.joule.2021.03.017")[https:/​/​doi.org/​10.1016/​j.joule.2021.03.017];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[7\] Yang J, Li G, Zhu H, et al. Next-generation thermoelectric cooling modules based on high-performance $"Mg"_3("Bi","Sb")_2$ material. #emph[Joule];, 2022, #strong[6];: 193–204. #link("https://doi.org/10.1016/j.joule.2021.11.008")[https:/​/​doi.org/​10.1016/​j.joule.2021.11.008];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[8\] Jiang J, Chen L, Bai S, et al. Thermoelectric properties of p-type $("Bi"_2"Te"_3)_x("Sb"_2"Te"_3)_(1-x)$ crystals prepared via zone melting. #emph[Journal of Crystal Growth];, 2005, #strong[277];: 258–263. #link("https://doi.org/10.1016/j.jcrysgro.2004.12.144")[https:/​/​doi.org/​10.1016/​j.jcrysgro.2004.12.144];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[9\] Zheng Y, Xie H, Shu S, et al. High-temperature mechanical and thermoelectric properties of p-type $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ commercial zone melting ingots. #emph[Journal of Electronic Materials];, 2014, #strong[43];: 2017–2022. #link("https://doi.org/10.1007/s11664-013-2938-8")[https:/​/​doi.org/​10.1007/​s11664-​013-​2938-​8];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[10\] Zhuang H-L, Cai B, Pan Y, et al. Strong and efficient bismuth telluride-based thermoelectrics for Peltier microcoolers. #emph[National Science Review];, 2024, #strong[11];(10): nwae329. #link("https://doi.org/10.1093/nsr/nwae329")[https:/​/​doi.org/​10.1093/​nsr/​nwae329];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[11\] Poudel B, Hao Q, Ma Y, et al. High-thermoelectric performance of nanostructured bismuth antimony telluride bulk alloys. #emph[Science];, 2008, #strong[320];: 634–638. #link("https://doi.org/10.1126/science.1156446")[https:/​/​doi.org/​10.1126/​science.1156446];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[12\] Ma Y, Hao Q, Poudel B, et al. Enhanced thermoelectric figure-of-merit in p-type nanostructured bismuth antimony tellurium alloys made from elemental chunks. #emph[Nano Letters];, 2008, #strong[8];: 2580–2584. #link("https://doi.org/10.1021/nl8009928")[https:/​/​doi.org/​10.1021/​nl8009928];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[13\] Xu Z J, Hu L P, Ying P J, et al. Enhanced thermoelectric and mechanical properties of zone melted p-type $("Bi","Sb")_2"Te"_3$ thermoelectric materials by hot deformation. #emph[Acta Materialia];, 2015, #strong[84];: 385–392. #link("https://doi.org/10.1016/j.actamat.2014.10.062")[https:/​/​doi.org/​10.1016/​j.actamat.2014.10.062];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[14\] Min B, Lim S-S, Jung S-J, et al. Texture-induced reduction in electrical resistivity of p-type $("Bi","Sb")_2"Te"_3$ by a hot extrusion. #emph[Journal of Alloys and Compounds];, 2018, #strong[764];: 261–266. #link("https://doi.org/10.1016/j.jallcom.2018.06.026")[https:/​/​doi.org/​10.1016/​j.jallcom.2018.06.026];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[15\] Qiu J, Luo T, Yan Y, et al. Enhancing the thermoelectric and mechanical properties of $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ modulated by the texture and dense dislocation networks. #emph[ACS Applied Materials & Interfaces];, 2021, #strong[13];: 58974–58981. #link("https://doi.org/10.1021/acsami.1c19172")[https:/​/​doi.org/​10.1021/​acsami.1c19172];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[16\] Kim S I, Lee K H, Mun H A, et al. Dense dislocation arrays embedded in grain boundaries for high-performance bulk thermoelectrics. #emph[Science];, 2015, #strong[348];: 109–114. #link("https://doi.org/10.1126/science.aaa4166")[https:/​/​doi.org/​10.1126/​science.aaa4166];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[17\] Hwang J-Y, Kim J, Kim H-S, et al. Effect of dislocation arrays at grain boundaries on electronic transport properties of bismuth antimony telluride: unified strategy for high thermoelectric performance. #emph[Advanced Energy Materials];, 2018, #strong[8];: 1800065. #link("https://doi.org/10.1002/aenm.201800065")[https:/​/​doi.org/​10.1002/​aenm.201800065];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[18\] Hu L, Meng F, Zhou Y, et al. Leveraging deep levels in narrow bandgap $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ for record-high $z T_("ave")$ near room temperature. #emph[Advanced Functional Materials];, 2020, #strong[30];: 2005202. #link("https://doi.org/10.1002/adfm.202005202")[https:/​/​doi.org/​10.1002/​adfm.202005202];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[19\] Kim K, Kim G, Lee H, et al. Band engineering and tuning thermoelectric transport properties of p-type $"Bi"_(0.52)"Sb"_(1.48)"Te"_3$ by Pb doping for low-temperature power generation. #emph[Scripta Materialia];, 2018, #strong[145];: 41–44. #link("https://doi.org/10.1016/j.scriptamat.2017.10.009")[https:/​/​doi.org/​10.1016/​j.scriptamat.2017.10.009];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[20\] Yu J H, Wang Y, Wang C Y, et al. Highly enhanced thermoelectric performance in (In, Pb) co-doped BiSbTe alloys via synergistic modulation of carrier concentration and band structure. #emph[Journal of Materiomics];, 2026, #strong[12];: 101115. #link("https://doi.org/10.1016/j.jmat.2025.101115")[https:/​/​doi.org/​10.1016/​j.jmat.2025.101115];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[21\] Zhao Q, Fan Z, Wang Y, et al. Atomic-defect-suppressed pristine p-type $"Bi"_(0.3)"Sb"_(1.7)"Te"_3$ as robust high-performance thermoelectrics for power generation and cooling. #emph[Journal of Materiomics];, 2025, #strong[11];: 101090. #link("https://doi.org/10.1016/j.jmat.2025.101090")[https:/​/​doi.org/​10.1016/​j.jmat.2025.101090];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[22\] Li C, Ma S, Wei P, et al. Magnetism-induced huge enhancement of the room-temperature thermoelectric and cooling performance of p-type BiSbTe alloys. #emph[Energy & Environmental Science];, 2020, #strong[13];: 535–544. #link("https://doi.org/10.1039/c9ee03446c")[https:/​/​doi.org/​10.1039/​c9ee03446c];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[23\] Xing L, Cui W, Sang X, et al. Enhanced thermoelectric performance and atomic-resolution interfacial structures in BiSbTe thermo-electro-magnetic nanocomposites incorporating magnetocaloric LaFeSi nanoparticles. #emph[Journal of Materiomics];, 2021, #strong[7];: 998–1006. #link("https://doi.org/10.1016/j.jmat.2021.02.013")[https:/​/​doi.org/​10.1016/​j.jmat.2021.02.013];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[24\] Deng R, Su X, Hao S, et al. High thermoelectric performance in $"Bi"_(0.46)"Sb"_(1.54)"Te"_3$ nanostructured with ZnTe. #emph[Energy & Environmental Science];, 2018, #strong[11];: 1520–1535. #link("https://doi.org/10.1039/c8ee00290h")[https:/​/​doi.org/​10.1039/​c8ee00290h];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[25\] Jin K, Yang Z, Fu L, et al. All-inorganic halide perovskites boost high-ranged figure-of-merit in $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$ for thermoelectric cooling and low-grade heat recovery. #emph[ACS Nano];, 2024, #strong[18];: 13924–13938. #link("https://doi.org/10.1021/acsnano.4c03926")[https:/​/​doi.org/​10.1021/​acsnano.4c03926];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[26\] Zhao W, Jin K, Xu P, et al. Bismuth telluride supported sub-1 nm polyoxometalate cluster for high-efficiency thermoelectric energy conversion. #emph[Nano Letters];, 2024, #strong[24];: 5361–5370. #link("https://doi.org/10.1021/acs.nanolett.4c01304")[https:/​/​doi.org/​10.1021/​acs.nanolett.4c01304];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[27\] Yang G, Niu R, Sang L, et al. Ultra-high thermoelectric performance in bulk BiSbTe/amorphous boron composites with nano-defect architectures. #emph[Advanced Energy Materials];, 2020, #strong[10];: 2000757. #link("https://doi.org/10.1002/aenm.202000757")[https:/​/​doi.org/​10.1002/​aenm.202000757];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[28\] Yang G, Sang L, Yun F F, et al. Significant enhancement of thermoelectric figure of merit in BiSbTe-based composites by incorporating carbon microfiber. #emph[Advanced Functional Materials];, 2021, #strong[31];: 2008851. #link("https://doi.org/10.1002/adfm.202008851")[https:/​/​doi.org/​10.1002/​adfm.202008851];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[29\] Zheng G, Su X, Xie H, et al. High thermoelectric performance of p-BiSbTe compounds prepared by ultra-fast thermally induced reaction. #emph[Energy & Environmental Science];, 2017, #strong[10];: 2638–2652. #link("https://doi.org/10.1039/c7ee02677c")[https:/​/​doi.org/​10.1039/​c7ee02677c];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[30\] Guo F, Sun Y, Qin H, et al. BiSbTe alloy with high thermoelectric and mechanical performance for power generation. #emph[Scripta Materialia];, 2022, #strong[218];: 114801. #link("https://doi.org/10.1016/j.scriptamat.2022.114801")[https:/​/​doi.org/​10.1016/​j.scriptamat.2022.114801];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[31\] Zhou M, Su H, Pei J, et al. Ultrahigh thermoelectricity obtained in classical BiSbTe alloy processed under super-gravity. #emph[Nature Communications];, 2025, #strong[16];: 7645. #link("https://doi.org/10.1038/s41467-025-62611-2")[https:/​/​doi.org/​10.1038/​s41467-​025-​62611-​2];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[32\] Kim F, Kwon B, Eom Y, et al. 3D printing of shape-conformable thermoelectric materials using all-inorganic $"Bi"_2"Te"_3$-based inks. #emph[Nature Energy];, 2018, #strong[3];: 301–309. #link("https://doi.org/10.1038/s41560-017-0071-2")[https:/​/​doi.org/​10.1038/​s41560-​017-​0071-​2];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[33\] Qiu J, Yan Y, Luo T, et al. 3D printing of highly textured bulk thermoelectric materials: mechanically robust BiSbTe alloys with superior performance. #emph[Energy & Environmental Science];, 2019, #strong[12];: 3106–3117. #link("https://doi.org/10.1039/c9ee02044f")[https:/​/​doi.org/​10.1039/​c9ee02044f];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[34\] Pindel M, Parashchuk T, Ledwiński P, et al. Comparative PECS and LPBF processing of $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$: microstructure, texture, and thermoelectric performance. #emph[ACS Applied Materials & Interfaces];, 2026, #strong[18];: 60680–60693. #link("https://doi.org/10.1021/acsami.6c14017")[https:/​/​doi.org/​10.1021/​acsami.6c14017];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[35\] Borup K A, de Boor J, Wang H, et al. Measuring thermoelectric transport properties of materials. #emph[Energy & Environmental Science];, 2015, #strong[8];: 423–435. #link("https://doi.org/10.1039/c4ee01320d")[https:/​/​doi.org/​10.1039/​c4ee01320d];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[36\] Alleno E, Bérardan D, Byl C, et al. Invited article: A round robin test of the uncertainty on the measurement of the thermoelectric dimensionless figure of merit of $"Co"_(0.97)"Ni"_(0.03)"Sb"_3$. #emph[Review of Scientific Instruments];, 2015, #strong[86];: 011301. #link("https://doi.org/10.1063/1.4905250")[https:/​/​doi.org/​10.1063/​1.4905250];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[37\] Wang H, Porter W D, Böttner H, et al. Transport properties of bulk thermoelectrics—an international round-robin study, Part I & Part II. #emph[Journal of Electronic Materials];, 2013, #strong[42];: 654–664 (#link("https://doi.org/10.1007/s11664-012-2396-8")[https:/​/​doi.org/​10.1007/​s11664-​012-​2396-​8];) & 1073–1084 (#link("https://doi.org/10.1007/s11664-013-2516-0")[https:/​/​doi.org/​10.1007/​s11664-​013-​2516-​0];).]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[38\] Deng R, Su X, Zheng Z, et al. Thermal conductivity in $"Bi"_(0.5)"Sb"_(1.5)"Te"_(3+x)$ and the role of dense dislocation arrays at grain boundaries. #emph[Science Advances];, 2018, #strong[4];: eaar5606. #link("https://doi.org/10.1126/sciadv.aar5606")[https:/​/​doi.org/​10.1126/​sciadv.aar5606];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[39\] Candolfi C, Wiendlocha B, Ohorodniichuk V, et al. Hidden in plain heat: anomalous Lorenz number in the thermoelectric alloy $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$. #emph[Nature Communications];, 2025, #strong[16];: 11528. #link("https://doi.org/10.1038/s41467-025-66578-y")[https:/​/​doi.org/​10.1038/​s41467-​025-​66578-​y];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[40\] Li Z, Deng T, Qiu P, et al. Plasticity of $"Bi"_2"Te"_3$-family thermoelectric crystals. #emph[Nature Communications];, 2025, #strong[16];: 5190. #link("https://doi.org/10.1038/s41467-025-60465-2")[https:/​/​doi.org/​10.1038/​s41467-​025-​60465-​2];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[41\] Kim Y M, Lydia R, Kim J H, et al. Enhancement of thermoelectric properties in liquid-phase sintered Te-excess bismuth antimony tellurides prepared by hot-press sintering. #emph[Acta Materialia];, 2017, #strong[135];: 297–303. #link("https://doi.org/10.1016/j.actamat.2017.06.036")[https:/​/​doi.org/​10.1016/​j.actamat.2017.06.036];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[42\] Qin H, Zhang Y, Cai S, et al. Critical role of tellurium self-compensation in enhancing the thermoelectric performance of p-type $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$ alloy. #emph[Chemical Engineering Journal];, 2021, #strong[425];: 130670. #link("https://doi.org/10.1016/j.cej.2021.130670")[https:/​/​doi.org/​10.1016/​j.cej.2021.130670];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[43\] Fu L, Lee K H, Kim S-I, et al. Hidden role of intrinsic Sb-rich nano-precipitates for high-performance $"Bi"_(2-x)"Sb"_x"Te"_3$ thermoelectric alloys. #emph[Acta Materialia];, 2021, #strong[215];: 117058. #link("https://doi.org/10.1016/j.actamat.2021.117058")[https:/​/​doi.org/​10.1016/​j.actamat.2021.117058];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[44\] Cheng R, Ge H, Huang S, et al. Unraveling electronic origins for boosting thermoelectric performance of p-type $("Bi","Sb")_2"Te"_3$. #emph[Science Advances];, 2024, #strong[10];: eadn9959. #link("https://doi.org/10.1126/sciadv.adn9959")[https:/​/​doi.org/​10.1126/​sciadv.adn9959];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[45\] Snyder G J, Snyder A H, Wood M, et al. Weighted mobility. #emph[Advanced Materials];, 2020, #strong[32];: e2001537. #link("https://doi.org/10.1002/adma.202001537")[https:/​/​doi.org/​10.1002/​adma.202001537];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[46\] Pang K, Miao L, Zhang Q, et al. Gradient nanotwins and enhanced weighted mobility synergistically upgrade $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ thermoelectric and mechanical performance. #emph[Advanced Functional Materials];, 2024, #strong[34];: 2315591. #link("https://doi.org/10.1002/adfm.202315591")[https:/​/​doi.org/​10.1002/​adfm.202315591];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[47\] Kim H-S, Gibbs Z M, Tang Y, et al. Characterization of Lorenz number with Seebeck coefficient measurement. #emph[APL Materials];, 2015, #strong[3];: 041506. #link("https://doi.org/10.1063/1.4908244")[https:/​/​doi.org/​10.1063/​1.4908244];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[48\] Ma S, Li J, Du D, et al. Modulation of $"Bi"_x"Sb"_(2-x)"Te"_3$ alloy application temperature via optimizing material composition. #emph[Materials];, 2024, #strong[17];: 5751. #link("https://doi.org/10.3390/ma17235751")[https:/​/​doi.org/​10.3390/​ma17235751];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[49\] Wang X, Chen Z, Zhang S, et al. Enhanced cryogenic thermoelectric cooling of $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ by carrier optimization. #emph[InfoMat];, 2025, #strong[7];: e12663. #link("https://doi.org/10.1002/inf2.12663")[https:/​/​doi.org/​10.1002/​inf2.12663];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[50\] 钟文龙, 李珺杰, 刘可可, 等. p 型 $"Bi"_x"Sb"_(2-x)"Te"_(3-y)"Se"_y$ 基材料低温热电性能. #emph[物理学报];, 2025, #strong[74];(10): 107103. (Zhong W L, Li J J, Liu K K, et al. Low-temperature thermoelectric properties of p-type $"Bi"_x"Sb"_(2-x)"Te"_(3-y)"Se"_y$-based materials. #emph[Acta Physica Sinica];, 2025, #strong[74];(10): 107103.) #link("https://doi.org/10.7498/aps.74.20250150")[https:/​/​doi.org/​10.7498/​aps.74.20250150];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[51\] 秦逸晗, 李珺杰, 樊京辉, 等. 强织构 p 型 $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ 材料的熔体旋甩快速烧结制备与热电性能研究. #emph[物理学报];, 2026, #strong[75];(4): 040802. (Qin Y H, Li J J, Fan J H, et al. Fabrication and thermoelectric properties of highly textured p-type $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ via melt spinning and spark plasma sintering. #emph[Acta Physica Sinica];, 2026, #strong[75];(4): 040802.) #link("https://doi.org/10.7498/aps.75.20251368")[https:/​/​doi.org/​10.7498/​aps.75.20251368];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[52\] Nozariasbmarz A, Poudel B, Li W, et al. Bismuth telluride thermoelectrics with 8% module efficiency for waste heat recovery application. #emph[iScience];, 2020, #strong[23];: 101340. #link("https://doi.org/10.1016/j.isci.2020.101340")[https:/​/​doi.org/​10.1016/​j.isci.2020.101340];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[53\] Liu D, Zhu B, Feng J, et al. High thermoelectric performance of p-type $"Bi"_(0.4)"Sb"_(1.6)"Te"_(3+x)$ synthesized by plasma-assisted ball milling. #emph[ACS Applied Materials & Interfaces];, 2022, #strong[14];: 54044–54050. #link("https://doi.org/10.1021/acsami.2c16646")[https:/​/​doi.org/​10.1021/​acsami.2c16646];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[54\] Cao W, Lyu J, Wang Z, et al. Thermoelectric performance and stability of industrially zone-melted p-type BiSbTe alloys with high Te doping. #emph[ACS Applied Materials & Interfaces];, 2025, #strong[17];: 14301–14311. #link("https://doi.org/10.1021/acsami.5c01688")[https:/​/​doi.org/​10.1021/​acsami.5c01688];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[55\] Tanvir A N M, Bappy M O, Zeng M, et al. High-performance thermoelectric composites via scalable and low-cost ink processing. #emph[Energy & Environmental Science];, 2024, #strong[17];: 4560–4568. #link("https://doi.org/10.1039/d4ee00866a")[https:/​/​doi.org/​10.1039/​d4ee00866a];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[56\] Witting I T, Grovogui J A, Dravid V P, et al. Thermoelectric transport enhancement of Te-rich bismuth antimony telluride ($"Bi"_(0.5)"Sb"_(1.5)"Te"_(3+x)$) through controlled porosity. #emph[Journal of Materiomics];, 2020, #strong[6];: 532–544. #link("https://doi.org/10.1016/j.jmat.2020.04.001")[https:/​/​doi.org/​10.1016/​j.jmat.2020.04.001];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[57\] Qin H, Qu W, Zhang Y, et al. Nanotwins strengthening high thermoelectric performance bismuth antimony telluride. #emph[Advanced Science];, 2022, #strong[9];: e2200432. #link("https://doi.org/10.1002/advs.202200432")[https:/​/​doi.org/​10.1002/​advs.202200432];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[58\] Xie Y-K, Ramki S, Hsu H-P, et al. High-performance Bi-Sb-Te thermoelectric materials synthesized via melt spinning and spark plasma sintering for energy harvesting applications. #emph[Energy Materials];, 2025, #strong[5];: 500127. #link("https://doi.org/10.20517/energymater.2025.48")[https:/​/​doi.org/​10.20517/​energymater.2025.48];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[59\] Muzaffar M U, Zhu B, Yang Q, et al. Suppressing bipolar effect to broadening the optimum range of thermoelectric performance for p-type bismuth telluride-based alloys via calcium doping. #emph[Materials Today Physics];, 2019, #strong[9];: 100130. #link("https://doi.org/10.1016/j.mtphys.2019.100130")[https:/​/​doi.org/​10.1016/​j.mtphys.2019.100130];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[60\] Qin H, Liu Y, Zhang Z, et al. Improved thermoelectric performance of p-type $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ through Mn doping at elevated temperature. #emph[Materials Today Physics];, 2018, #strong[6];: 31–37. #link("https://doi.org/10.1016/j.mtphys.2018.07.002")[https:/​/​doi.org/​10.1016/​j.mtphys.2018.07.002];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[61\] Thiem M, Li Z, Heo M, et al. Amphoteric Cu-doping leading to high thermoelectric performance in p-type bismuth antimony telluride. #emph[Advanced Functional Materials];, 2026, e78551. #link("https://doi.org/10.1002/adfm.78551")[https:/​/​doi.org/​10.1002/​adfm.78551];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[62\] Lee C-H, Dharmaiah P, Kim D H, et al. Synergistic optimization of the thermoelectric and mechanical properties of large-size homogeneous $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ bulk samples via carrier engineering for efficient energy harvesting. #emph[ACS Applied Materials & Interfaces];, 2022, #strong[14];: 10394–10406. #link("https://doi.org/10.1021/acsami.1c23736")[https:/​/​doi.org/​10.1021/​acsami.1c23736];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[63\] Qu X, Chen X, Tian Y, et al. Synergistic suppression of bipolar effect and lattice thermal conductivity leading to high average figure of merit in $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$ materials through alloying with $"AgSbTe"_2$. #emph[ACS Applied Materials & Interfaces];, 2024, #strong[16];: 62347–62357. #link("https://doi.org/10.1021/acsami.4c12307")[https:/​/​doi.org/​10.1021/​acsami.4c12307];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[64\] Shi F, Wang H, Zhang Q, et al. Improved thermoelectric properties of BiSbTe–$"AgBiSe"_2$ alloys by suppressing bipolar excitation. #emph[ACS Applied Energy Materials];, 2021, #strong[4];: 2944–2950. #link("https://doi.org/10.1021/acsaem.1c00388")[https:/​/​doi.org/​10.1021/​acsaem.1c00388];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[65\] Zhu B, Xie W, Huang R, et al. High thermoelectric performance in Ag-doped $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ nanocomposites synthesized via low-temperature liquid phase sintering. #emph[Materials Today Energy];, 2024, #strong[46];: 101717. #link("https://doi.org/10.1016/j.mtener.2024.101717")[https:/​/​doi.org/​10.1016/​j.mtener.2024.101717];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[66\] Wei Z, Wang C, Zhang J, et al. Precise regulation of carrier concentration in thermoelectric BiSbTe alloys via magnetic doping. #emph[ACS Applied Materials & Interfaces];, 2020, #strong[12];: 20653–20663. #link("https://doi.org/10.1021/acsami.0c02408")[https:/​/​doi.org/​10.1021/​acsami.0c02408];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[67\] Li S, Ma D, Zhang Y, et al. Realizing high performance in commercial $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ thermoelectric material via balancing the magnetic doping and interface engineering. #emph[Advanced Functional Materials];, 2026, #strong[36];: e18429. #link("https://doi.org/10.1002/adfm.202518429")[https:/​/​doi.org/​10.1002/​adfm.202518429];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[68\] Shin W H, Roh J W, Ryu B, et al. Enhancing thermoelectric performances of bismuth antimony telluride via synergistic combination of multiscale structuring and band alignment by $"FeTe"_2$ incorporation. #emph[ACS Applied Materials & Interfaces];, 2018, #strong[10];: 3689–3698. #link("https://doi.org/10.1021/acsami.7b18451")[https:/​/​doi.org/​10.1021/​acsami.7b18451];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[69\] Pakdel A, Guo Q, Nicolosi V, et al. Enhanced thermoelectric performance of Bi–Sb–Te/$"Sb"_2"O"_3$ nanocomposites by energy filtering effect. #emph[Journal of Materials Chemistry A];, 2018, #strong[6];: 21341–21349. #link("https://doi.org/10.1039/c8ta08238c")[https:/​/​doi.org/​10.1039/​c8ta08238c];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[70\] Kim H-S, Kim T-W, An J, et al. Segregation of $"NiTe"_2$ and $"NbTe"_2$ in p-type thermoelectric $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ alloys for carrier energy filtering effect by melt spinning. #emph[Applied Sciences];, 2021, #strong[11];: 910. #link("https://doi.org/10.3390/app11030910")[https:/​/​doi.org/​10.3390/​app11030910];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[71\] Kim D H, Kim T-W, Lee S W, et al. Investigation of phase segregation in p-type $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ thermoelectric alloys by in situ melt spinning to determine possible carrier filtering effect. #emph[Materials];, 2021, #strong[14];: 7567. #link("https://doi.org/10.3390/ma14247567")[https:/​/​doi.org/​10.3390/​ma14247567];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[72\] Wang X, Cheng J, Yin L, et al. Organic/inorganic hybrid design as a route for promoting the $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ for high-performance thermoelectric power generation. #emph[Advanced Functional Materials];, 2022, #strong[32];: 2200307. #link("https://doi.org/10.1002/adfm.202200307")[https:/​/​doi.org/​10.1002/​adfm.202200307];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[73\] Mansoor A, Jabar B, Shah S S A, et al. Introducing atomistic dynamics at van der Waals surfaces for enhancing the thermoelectric performance of layered $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$. #emph[Energy & Environmental Science];, 2025, #strong[18];: 2485–2498. #link("https://doi.org/10.1039/d4ee04930f")[https:/​/​doi.org/​10.1039/​d4ee04930f];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[74\] Bai F, Yu H, Peng Y-K, et al. Electronic topological transition as a route to improve thermoelectric performance in $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$. #emph[Advanced Science];, 2022, #strong[9];: e2105709. #link("https://doi.org/10.1002/advs.202105709")[https:/​/​doi.org/​10.1002/​advs.202105709];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[75\] Zhuang H-L, Yu J, Li J-F. Nanocomposite strategy toward enhanced thermoelectric performance in bismuth telluride. #emph[Small Science];, 2025, #strong[5];: 2400284. #link("https://doi.org/10.1002/smsc.202400284")[https:/​/​doi.org/​10.1002/​smsc.202400284];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[76\] Nguyen P-K, Lee K H, Moon J, et al. Spark erosion: a high production rate method for producing $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ nanoparticles with enhanced thermoelectric performance. #emph[Nanotechnology];, 2012, #strong[23];: 415604. #link("https://doi.org/10.1088/0957-4484/23/41/415604")[https:/​/​doi.org/​10.1088/​0957-​4484/​23/​41/​415604];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[77\] Shen J-J, Zhu T-J, Zhao X-B, et al. Recrystallization induced in situ nanostructures in bulk bismuth antimony tellurides: a simple top down route and improved thermoelectric properties. #emph[Energy & Environmental Science];, 2010, #strong[3];: 1519–1523. #link("https://doi.org/10.1039/c0ee00012d")[https:/​/​doi.org/​10.1039/​c0ee00012d];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[78\] Shen J J, Zhang S N, Yang S H, et al. Improved thermoelectric performance of p-type bismuth antimony telluride bulk alloys prepared by hot forging. #emph[Journal of Electronic Materials];, 2011, #strong[40];: 1095–1099. #link("https://doi.org/10.1007/s11664-011-1549-5")[https:/​/​doi.org/​10.1007/​s11664-​011-​1549-​5];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[79\] Dharmaiah P, Kim D-H, Kwon J-G, et al. Optimization of mixed grain size structure for enhancement of thermoelectric figure of merit in p-type BiSbTe-based alloys. #emph[Journal of Materials Science];, 2022, #strong[57];: 18131–18141. #link("https://doi.org/10.1007/s10853-022-07532-x")[https:/​/​doi.org/​10.1007/​s10853-​022-​07532-​x];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[80\] Keshavarz M K, Vasilevskiy D, Masut R A, et al. p-Type bismuth telluride-based composite thermoelectric materials produced by mechanical alloying and hot extrusion. #emph[Journal of Electronic Materials];, 2013, #strong[42];: 1429–1435. #link("https://doi.org/10.1007/s11664-012-2284-2")[https:/​/​doi.org/​10.1007/​s11664-​012-​2284-​2];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[81\] Yu Y, He D-S, Zhang S, et al. Simultaneous optimization of electrical and thermal transport properties of $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ thermoelectric alloy by twin boundary engineering. #emph[Nano Energy];, 2017, #strong[37];: 203–213. #link("https://doi.org/10.1016/j.nanoen.2017.05.031")[https:/​/​doi.org/​10.1016/​j.nanoen.2017.05.031];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[82\] Kim K T, Min T S, Kim S D, et al. Strain-mediated point defects in thermoelectric p-type bismuth telluride polycrystalline. #emph[Nano Energy];, 2019, #strong[55];: 486–493. #link("https://doi.org/10.1016/j.nanoen.2018.10.069")[https:/​/​doi.org/​10.1016/​j.nanoen.2018.10.069];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[83\] Zhuang H-L, Pei J, Cai B, et al. Thermoelectric performance enhancement in BiSbTe alloy by microstructure modulation via cyclic spark plasma sintering with liquid phase. #emph[Advanced Functional Materials];, 2021, #strong[31];: 2009681. #link("https://doi.org/10.1002/adfm.202009681")[https:/​/​doi.org/​10.1002/​adfm.202009681];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[84\] Tan X Y, Dong J, Liu J, et al. Synergistic combination of $"Sb"_2"Si"_2"Te"_6$ additives for enhanced average ZT and single-leg device efficiency of $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$-based composites. #emph[Advanced Science];, 2024, #strong[11];: 2400870. #link("https://doi.org/10.1002/advs.202400870")[https:/​/​doi.org/​10.1002/​advs.202400870];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[85\] Liu S, Liu W-D, Lyu W, et al. Alignment of edge dislocations – the reason lying behind composition inhomogeneity induced low thermal conductivity. #emph[Nature Communications];, 2025, #strong[16];: 9775. #link("https://doi.org/10.1038/s41467-025-64749-5")[https:/​/​doi.org/​10.1038/​s41467-​025-​64749-​5];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[86\] Fortulan R L V, Li S, Reece M J, et al. Enhanced thermoelectric performance of p-type BiSbTe through incorporation of magnetic CrSb. #emph[Applied Physics Letters];, 2024, #strong[125];: 203903. #link("https://doi.org/10.1063/5.0235499")[https:/​/​doi.org/​10.1063/​5.0235499];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[87\] Zhu J, Miao P, Li R, et al. Engineering the thermoelectric and magnetocaloric performance of $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$–$"Cr"_5"Te"_6$ composites. #emph[ACS Applied Energy Materials];, 2025, #strong[8];: 4759–4766. #link("https://doi.org/10.1021/acsaem.5c00443")[https:/​/​doi.org/​10.1021/​acsaem.5c00443];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[88\] Tong Y, Huang W, Tan X, et al. Enhanced thermoelectric properties of p-type $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$-$"Cu"_8"GeSe"_6$ composite materials. #emph[ACS Applied Materials & Interfaces];, 2022, #strong[14];: 55780–55786. #link("https://doi.org/10.1021/acsami.2c17532")[https:/​/​doi.org/​10.1021/​acsami.2c17532];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[89\] Kumar A, Thoravat S, Yun J H, et al. Improved thermoelectric performance by grain connectivity in bismuth antimony telluride composite with metallic high-entropy alloy nanoparticles. #emph[Energy Materials];, 2025, #strong[5];: 500109. #link("https://doi.org/10.20517/energymater.2025.22")[https:/​/​doi.org/​10.20517/​energymater.2025.22];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[90\] Li J, Tan Q, Li J-F, et al. BiSbTe-based nanocomposites with high ZT: the effect of SiC nanodispersion on thermoelectric properties. #emph[Advanced Functional Materials];, 2013, #strong[23];: 4317–4323. #link("https://doi.org/10.1002/adfm.201300146")[https:/​/​doi.org/​10.1002/​adfm.201300146];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[91\] Zhu B, Luo Y, Wu H, et al. Enhanced thermoelectric performance in $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$/SiC composites prepared by low-temperature liquid phase sintering. #emph[Journal of Materials Chemistry A];, 2023, #strong[11];: 8912–8921. #link("https://doi.org/10.1039/d2ta09850d")[https:/​/​doi.org/​10.1039/​d2ta09850d];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[92\] Park J, Ye S W, Kim J R, et al. Enhancing thermoelectric properties of $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$ by embedding $"SiO"_2$ nanoparticles. #emph[ACS Applied Energy Materials];, 2026, #strong[9];: 2288–2295. #link("https://doi.org/10.1021/acsaem.5c03890")[https:/​/​doi.org/​10.1021/​acsaem.5c03890];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[93\] Ding Y, Chen L, Zhang Q, et al. Composite perovskite-type $"ZnSnO"_3$ improves the figure of merit and module efficiency of $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$ thermoelectrics. #emph[Materials Today Physics];, 2025, #strong[52];: 101697. #link("https://doi.org/10.1016/j.mtphys.2025.101697")[https:/​/​doi.org/​10.1016/​j.mtphys.2025.101697];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[94\] Cheng Y, Yang J, Luo Y, et al. Enhancement of thermoelectric performance in $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ particulate composites including ferroelectric $"BaTiO"_3$ nanodots. #emph[ACS Applied Materials & Interfaces];, 2022, #strong[14];: 37204–37212. #link("https://doi.org/10.1021/acsami.2c10424")[https:/​/​doi.org/​10.1021/​acsami.2c10424];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[95\] Li S, Wang L, Ma D, et al. Construct amorphous polymer interface to enhance the thermoelectric performance of commercial $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ materials. #emph[ACS Applied Materials & Interfaces];, 2024, #strong[16];: 3586–3592. #link("https://doi.org/10.1021/acsami.3c17859")[https:/​/​doi.org/​10.1021/​acsami.3c17859];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[96\] Ma T, Xu P, Yang H, et al. Amorphous framework doping of $"Bi"_(0.4)"Sb"_(1.6)"Te"_3$ thermoelectrics via Prussian blue-derived phases. #emph[Nano Research];, 2026, #strong[20];: 94909109. #link("https://doi.org/10.26599/nr.2026.94909109")[https:/​/​doi.org/​10.26599/​nr.2026.94909109];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[97\] Zhu H, Deng Z, Qu Y, et al. Strong texture in nanostructured bulk $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$ leads to superior thermoelectric and mechanical performance. #emph[Journal of Materials Science & Technology];, 2025, #strong[232];: 267–275. #link("https://doi.org/10.1016/j.jmst.2024.12.086")[https:/​/​doi.org/​10.1016/​j.jmst.2024.12.086];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[98\] Zhang Q, Pan Q, Wang M, et al. Commercially scalable $("Bi","Sb")_2"Te"_3$ thermoelectrics via interfacial defects evolution for advanced power generators. #emph[Acta Materialia];, 2025, #strong[292];: 121064. #link("https://doi.org/10.1016/j.actamat.2025.121064")[https:/​/​doi.org/​10.1016/​j.actamat.2025.121064];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[99\] Zheng Y, Zhang Q, Su X, et al. Mechanically robust BiSbTe alloys with superior thermoelectric performance: a case study of stable hierarchical nanostructured thermoelectric materials. #emph[Advanced Energy Materials];, 2015, #strong[5];: 1401391. #link("https://doi.org/10.1002/aenm.201401391")[https:/​/​doi.org/​10.1002/​aenm.201401391];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[100\] Zheng G, Su X, Li X, et al. Toward high-thermoelectric-performance large-size nanostructured BiSbTe alloys via optimization of sintering-temperature distribution. #emph[Advanced Energy Materials];, 2016, #strong[6];: 1600595. #link("https://doi.org/10.1002/aenm.201600595")[https:/​/​doi.org/​10.1002/​aenm.201600595];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[101\] Yang S E, Kim F, Ejaz F, et al. Composition-segmented BiSbTe thermoelectric generator fabricated by multimaterial 3D printing. #emph[Nano Energy];, 2021, #strong[81];: 105638. #link("https://doi.org/10.1016/j.nanoen.2020.105638")[https:/​/​doi.org/​10.1016/​j.nanoen.2020.105638];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[102\] Song K, Xu G, Tanvir A N M, et al. Machine learning-assisted 3D printing of thermoelectric materials of ultrahigh performances at room temperature. #emph[Journal of Materials Chemistry A];, 2024, #strong[12];: 21243–21251. #link("https://doi.org/10.1039/d4ta03062a")[https:/​/​doi.org/​10.1039/​d4ta03062a];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[103\] 胡晓凯, 张双孟, 赵府, 等. 热电器件的界面和界面材料. #emph[无机材料学报];, 2019, #strong[34];(3): 269–278. (Hu X K, Zhang S M, Zhao F, et al. Thermoelectric device: contact interface and interface materials. #emph[Journal of Inorganic Materials];, 2019, #strong[34];(3): 269–278.) #link("https://doi.org/10.15541/jim20180248")[https:/​/​doi.org/​10.15541/​jim20180248];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[104\] Vikhor L M, Anatychuk L I, Gorskyi P V. Electrical resistance of metal contact to $"Bi"_2"Te"_3$ based thermoelectric legs. #emph[Journal of Applied Physics];, 2019, #strong[126];: 164503. #link("https://doi.org/10.1063/1.5117183")[https:/​/​doi.org/​10.1063/​1.5117183];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[105\] Nguyen Y N, Son I. Diffusion bonding at the interface of $"Bi"_2"Te"_3$ thermoelectric modules. #emph[Materials Chemistry and Physics];, 2022, #strong[292];: 126813. #link("https://doi.org/10.1016/j.matchemphys.2022.126813")[https:/​/​doi.org/​10.1016/​j.matchemphys.2022.126813];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[106\] Liu M, Li W, Pei Y. Screening metal diffusion barriers for thermoelectric $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$. #emph[Science China Materials];, 2024, #strong[67];: 289–294. #link("https://doi.org/10.1007/s40843-023-2696-1")[https:/​/​doi.org/​10.1007/​s40843-​023-​2696-​1];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[107\] Park S H, Kim Y, Jang H, et al. Fe–Ni–Cr diffusion barrier for high-temperature operation of $"Bi"_2"Te"_3$. #emph[Journal of Alloys and Compounds];, 2023, #strong[932];: 167537. #link("https://doi.org/10.1016/j.jallcom.2022.167537")[https:/​/​doi.org/​10.1016/​j.jallcom.2022.167537];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[108\] Shui J, Fan X, Hu X, et al. A promising Co–P/Ni–P multi-layer barrier layer for $"Bi"_2"Te"_3$ based thermoelectric device. #emph[Journal of Alloys and Compounds];, 2025, #strong[1037];: 182056. #link("https://doi.org/10.1016/j.jallcom.2025.182056")[https:/​/​doi.org/​10.1016/​j.jallcom.2025.182056];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[109\] Liu Z, Shen L, Yan J, et al. Understanding interfacial compounds induced by Ag diffusion on improving interface electrical contact resistivity between the Cu electrode and $"Bi"_2"Te"_3$ thin film. #emph[Journal of Alloys and Compounds];, 2024, #strong[1001];: 175101. #link("https://doi.org/10.1016/j.jallcom.2024.175101")[https:/​/​doi.org/​10.1016/​j.jallcom.2024.175101];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[110\] Miao L, Zhang Q, Yuan M, et al. Thermo-electric-mechanical coupling selects barrier layer for advanced bismuth telluride thermoelectric generator. #emph[Advanced Materials];, 2025, #strong[37];: 2503580. #link("https://doi.org/10.1002/adma.202503580")[https:/​/​doi.org/​10.1002/​adma.202503580];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[111\] Chen J, Yu Z, Zhu J, et al. Ultra-stable phosphide barrier layer for thermoelectric bismuth telluride. #emph[Advanced Materials];, 2026, #strong[38];: e75713. #link("https://doi.org/10.1002/adma.75713")[https:/​/​doi.org/​10.1002/​adma.75713];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[112\] Cao J, Tan X Y, Jia N, et al. Designing good compatibility factor in segmented $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$–GeTe thermoelectrics for high power conversion efficiency. #emph[Nano Energy];, 2022, #strong[96];: 107147. #link("https://doi.org/10.1016/j.nanoen.2022.107147")[https:/​/​doi.org/​10.1016/​j.nanoen.2022.107147];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[113\] Li W, Poudel B, Nozariasbmarz A, et al. Bismuth telluride/half-Heusler segmented thermoelectric unicouple modules provide 12% conversion efficiency. #emph[Advanced Energy Materials];, 2020, #strong[10];: 2001924. #link("https://doi.org/10.1002/aenm.202001924")[https:/​/​doi.org/​10.1002/​aenm.202001924];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[114\] Bhatt R, Kumar R, Bhatt P, et al. Strategic control of excess tellurium to achieve high figure-of-merit in Te-rich $"Bi"_(0.5)"Sb"_(1.5)"Te"_3$. #emph[Materials for Renewable and Sustainable Energy];, 2025, #strong[14];: 19. #link("https://doi.org/10.1007/s40243-024-00293-4")[https:/​/​doi.org/​10.1007/​s40243-​024-​00293-​4];]
  par(hanging-indent: 2.1em, first-line-indent: 0pt, spacing: 0.38em)[\[115\] Kumari N, Chung J, Oh S, et al. Reference compositions for bismuth telluride thermoelectric materials for low-temperature power generation. #emph[Science and Technology of Advanced Materials: Methods];, 2025, #strong[5];: 2586299. #link("https://doi.org/10.1080/27660400.2025.2586299")[https:/​/​doi.org/​10.1080/​27660400.2025.2586299];]
}