# 两个单元的 FK 用法与已有结果

2026-12-01。核对洛伦兹单元的互补域、四电极、易感率增长与实时间见证，以及 SPDE 单元的物理 FK、带噪查询、保方差链与热浴读数。旧仓从 Finding DAG 跟到各条原稿及已有复核，旧仓快照为 4883f0d3，洛伦兹近期对照为 543e6cb，SPDE 对照包括 e615b02 和 772b12f。以下的增量指相对列出的来源，长证明的状态依各稿自己的标注。[旧仓导航](https://github.com/TheorySwampland/ising-model/blob/main/navigation/index/INDEX.md) · [洛伦兹状态](../../critical-3d-ising-lorentzian/output/status.md) · [SPDE 状态](../../critical-3d-ising-spde/output/status.md)

## FK 解决哪一步

零场铁磁 Ising 的普通 $q=2$ FK 图将同号最近邻边按 $1-e^{-2\beta J_e}$ 独立开通。反过来给定无色键图，每簇的自旋符号独立且公平。因此 $G(x,y)=\Pr(x\leftrightarrow y)$，磁化 $Y=\sum_i a_i\sigma_i$ 恰为各簇磁源质量 $m_C=\sum_{i\in C}a_i$ 的随机带号和。若从畴壁或自旋隧道寻找磁响应，这是一个直接的定量起点。同一自旋畴中可以有许多 FK 簇。[Edwards–Sokal 联合表示](https://doi.org/10.1103/PhysRevD.38.2009)

旧仓已经写出 $-\kappa_4(Y)=2E\sum_C m_C^4-3\operatorname{Var}(\sum_Cm_C^2)$，并把两项在宏观尺度能否相差固定量列作缺口。还有有限路径反例，说明有源电流四端接通率与两份条件 FK 源簇普通相交率之比可以趋零。大簇、互补域 FK、删簇后的统计量和未增广电流各自需要自己的归一化和概率律。[旧稿的抵消公式与路径反例](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/current-lower-bound.md) · [旧 DAG 登记的缺口](https://github.com/TheorySwampland/ising-model/blob/main/navigation/index/topic/overlap.md#base-gap-fk-fourth-gap)

## 两个单元共用的四阶恒等式

两份独立原自旋的重叠 $q_x=\sigma_x\tau_x$ 把格点分为一致域和相反域。给定 $q$，两域的自旋条件独立，各按加倍耦合的 Ising 律分布，可分别抽域内 FK 图。van Engelenburg、Heeney 与 Lis 的公开预印本命题 6 及式 (22)–(24) 已给两色负关联，并由此写出 Lebowitz 四点不等式。双副本旋转的相关不等式可追溯到 Percus–Lebowitz。[双簇交换原文](https://arxiv.org/html/2609.01362v1#S3) · [Lebowitz 1974](https://doi.org/10.1007/BF01646608)

旧仓 10 月 2 日的四阶原稿更贴合本题。令 $A^+_{12},A^-_{34}$ 为两对端点在相应颜色的活跃簇中接通的事件。其式 (25)–(27) 已给

$$
\frac{-U_4(1,2,3,4)}{2G_{12}G_{34}}
=1-\frac{\Pr(A^+_{12}\cap A^-_{34})}{\Pr(A^+_{12})\Pr(A^-_{34})}
$$

并已对四个任意紧支格点探针加权。旧稿取 $(\sigma\pm\tau)/2$，近期原稿常取 $(\sigma\pm\tau)/\sqrt2$。后者将每个域的条件二点乘二，故四阶协方差前的系数由 8 变为 2。旧稿先保留域和键图，再只保留域，也不改变这项跨域协方差，因为两张域内键图在给定重叠后独立。洛伦兹原稿用阈值积分整理联合亏损，SPDE 原稿用单调观测研究亏损很小时的后验。这些用法共享同一个已有的四点关系。几何单元上轮的固定阈值矩形检验是此关系加尾界和有限网格的推论。各域能单独强传递，也尚未给出两域同时传递的固定相对亏损。[旧仓式 (25)–(27)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/fk-fourth-defect.md#a-rotated-replica-connection-criterion) · [洛伦兹阈值式](../../critical-3d-ising-lorentzian/work/complementary-domain-independence.md) · [SPDE 的观测条件式](../../critical-3d-ising-spde/work/overlap-reconstruction.md) · [本单元的阈值推论](../work/criterion.md#两片互补自旋区域同时传递磁化的概率)

## 洛伦兹单元

**普通 FK 和互补域 FK 都用到了。** 穿壳稿在普通 FK 图上挑出同时接触壳内缘和外磁源的簇，估计它们的共同颜色对内块磁化的影响。四电极稿固定端点重叠，在两个互补域各抽一张加倍耦合的 FK 图，用两对电极连通指示的协方差求四个端点符号的有效四体耦合 $K$。这里 $K$ 是对端点概率取对数后的系数，与原四个自旋的累积量是不同的观测。额外安装一枚远电极所得的正常数量级，还需要在撤除该电极接线后转回原模型。[穿壳簇](../../critical-3d-ising-lorentzian/work/cluster-noise-stability.md) · [四电极式 (1) 及第五电极的作用](../../critical-3d-ising-lorentzian/work/four-electrode-cost.md)

**确切的重复是无限互补域的唯一性。** 洛伦兹稿证明，原临界两副本产生的几乎每组重叠，在两张诱导图以 $2\beta_c$ 为耦合时各有唯一零场 Gibbs 态。旧仓 3.3.4 在 10 月 7 日已在同一模型、同一随机环境和同一“几乎处处”量词下证明了这件事，并给了固定窗口、容许边界依赖环境的平均误差。旧稿中有独立复核记录。旧结果可直接承担这一步。[旧稿与复核说明](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/critical-deficit.md) · [洛伦兹对应稿](../../critical-3d-ising-lorentzian/work/infinite-overlap-domain.md)

**易感率增长条件已出现过，近期原稿增加了一条推论。** 旧仓 3.3.6 的 (HG3)–(HG5) 把“某个固定二幂倍率 $K$ 上，$\chi(KR)/\chi(R)$ 超过 $K^{3/2}$ 且留固定余量”与空间反集中 $\,\sum_{|x|\le R}G(x)^2\le C\chi(R)^2/R^3$、对角观测的正系数联系起来。旧稿取欧氏球，新稿取立方体，两者按固定倍率互相包含。对于存在某个倍率并保留严格增长指数的性质，常数可通过增大倍率吸收。旧稿还区分了全尺度相对增长与单纯指数存在。另一个旧稿给出非高斯所需的必要条件 $\sup_R\chi_R/R^{3/2}=\infty$。[旧稿 (HG3)–(HG5)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-spatial-growth-criterion.md) · [旧稿的必要条件](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/endpoint-tightness-gaussian-alternative.md#arbitrary-scalar-normalizations)

洛伦兹新稿主张，同一严格倍率增长**足以推出原方差归一磁化场有非高斯子列**。值得单独复核的部分是由原四副本与转移谱建立去掉四条外部二点函数后的非零正测度，再用该测度的大尺度增长排除全高斯反设。后续分离实时间脉冲的下界承接这条条件推论，二者共享增长前提。公开的 Duminil-Copin–Panis 定理给出三维临界指数 $\eta$ 若存在则 $\eta\le1/2$，并证明三、四维临界泡图发散。这些结论允许端点行为，不能据此填上严格倍率增长。新稿自己标明条件推论待独立复核，原模型满足前提仍待证明。[洛伦兹新稿式 (1)](../../critical-3d-ising-lorentzian/work/stieltjes-four-leg-growth.md) · [正性与增长矛盾](../../critical-3d-ising-lorentzian/work/weak-scale-wick-amputation.md#非齐次逆协方差的增长矛盾) · [实时间推论](../../critical-3d-ising-lorentzian/work/square-integrable-lorentzian-witness.md) · [公开二点定理 1.5、1.8](https://arxiv.org/html/2404.05700)

## SPDE 单元

**原格 FK 用于真正的随机几何比较。** 在相反磁标记的稿中，作者分别公开同一份自旋上生成的普通近邻 FK 图，或换成与标记独立且同律的普通 FK 图，比较完整标记簇能否区分两种联合律。文中还明确区别了原近邻有源电流加真空电流、普通近邻 FK，与有效随机链的开簇。所用的严格二点尺度条件和高斯化反设限制了推论的适用范围。[物理 FK 与有源电流](../../critical-3d-ising-spde/work/rotor-ghost-physical-current.md#仅换一张同边际的原-fk-图)

**带噪查询变成独立渗流，有直接先例。** 固定几何和预定查询表后，每个簇上的复制顶点有独立公平符号，每条查询边观察两端符号的乘积再经过独立噪声。这正是二元符号同步问题。Abbe–Boix 定理 3.6 用独立开边的连通概率控制两端信息，对可靠度 $r$ 的二元对称信道，开边率就是 $r^2$。旧仓也已对任意先验、任意目标证明，用概率 $r^2$ 揭真值的擦除实验上盖这次查询所能解释的方差。SPDE 式 (6b) 的查询到渗流步骤可沿用这个结论，接下来的簇质量加权、查询预算和 Binder 上界是其具体应用。[Abbe–Boix 定理 3.6](https://arxiv.org/pdf/1806.03227#page=6) · [旧仓的信道比较](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/overlap-path-information.md#symmetric-observation-is-dominated-by-perfect-reveal) · [SPDE 式 (6b)](../../critical-3d-ising-spde/work/rotor-forest-binder.md#同一真实分簇上的多份磁化)

**保方差随机链的具体约束有增量。** Eldan–Koehler–Zeitouni 的定理 12 已把 Ising 律分解为秩一相互作用的混合，并在每个分支保持一个预定函数 $\varphi$ 的期望。在有限 Ising 图上可给耦合矩阵加常数对角使它正定，因各站自旋平方恒为一，这只改变配分函数的常数因子。取 $\varphi=Y^2$ 已覆盖“分支保持二阶矩”的抽象想法。该定理的分支一般带外场，秩一势通常在很多站之间都有作用。SPDE 原稿的分支是原来全部站点在一种随机次序上的零场铁磁链，只在相邻链位之间有耦合。一对共点键的局部报告 $1+tS$ 满足 $\operatorname{Cov}(Y^2,S)=0$，故两个分支逐支保持预选磁源的二阶矩。分支保留翻号对称性，二阶矩也就是方差。这是在普通 FK 或上述秩一分解之外需要验证的具体构造。方差保持针对预选磁源与链的报告，进一步给出链上开键时仍会有簇质量涨落。原稿把未决问题化为，任意大尺度上随机链的某个单位热长度窗口能否以固定概率容纳固定归一的原磁源质量。热长度和三维欧氏距离的比较仍缺。[Eldan–Koehler–Zeitouni 定理 12](https://arxiv.org/pdf/2007.08200#page=11) · [SPDE 局部报告及式 (3)–(5)](../../critical-3d-ising-spde/work/rotor-forest-step.md) · [链上簇翻转的用法](../../critical-3d-ising-spde/work/rotor-forest-cluster.md)

其余动力学读数也要按依赖计数。新近的四时热浴稿把等时 Binder 恢复为半衰时间窗内的带权读数，并列出两点误差。若先假定等时 Binder 有固定余量，得到的四时信号仍依赖这项假设。反过来，需要四时读数超过误差的独立下界，才能推进原题。连续磁臂扩散稿则已明确引出 Mano 已知的中性情形，再加入由实际磁响应决定的系数。[热浴半衰窗口式 (15)–(16)](../../critical-3d-ising-spde/work/heatbath-relaxation-cumulant.md) · [物理键观测](../../critical-3d-ising-spde/work/rotor-ghost-diffusion.md) · [Mano 的中性图扩散](https://arxiv.org/abs/2209.04120)

## 几何单元可沿用的结果

把“两份 FK 簇普通相交”加强为“有不能绕过的顶点”的思路也已在旧仓出现。旧稿式 (7) 要求两份各自的所有端到端开路有一个共同的必经顶点，由此直接下盖电流相遇。本单元冻结第二张图，删去第一张图整枚标记簇，要求第二对端点仍在而全部开路均被切断。不同开路可以在不同顶点碰到该簇。这个事件给几何切断的收益，将它用于四阶下界还须扣掉条件方差的共同涨落。两种判据不能按名字合并，也不能各算一次三维临界突破。[旧仓的共同必经点判据](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/current-lower-bound.md#fk-separator-route) · [本单元的整簇割集式 (5c)–(5d)](../work/crossing.md#冻结第二张图的开路)

FK 适合给畴壁与通道现象赋予真实磁化权重。这条路线独立的数学任务，是用三维自旋几何对上述已知量证明一个无界尺度子列上的固定净损失。普通相交、负相关的符号、或把同一个缺口改写成另一项完全相等的读数都已可引用。
