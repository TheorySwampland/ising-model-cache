# 当前状态

**未证非高斯子列。** 继承的紧性与混合矩收敛已够用：交付判据为固定正抹平 \(\limsup_R B_R(\varphi)>0\)。

## 当前主攻

Astra Pro 的停尺度与 Green 余项在独立 unit 持续推进。本 unit 不重复其推导，改攻原生随机电流的固定比例碰撞容量。

**本轮已完成一轮原律检验并停止，JT5 热补偿暂停。** 从 0816c83 接手，先读 defect 的 residue-parity-response，再回到未按碰撞筛选的两路原生电流。当前最小缺口是：在下述已付常数概率的固定窗口双进入事件上，证明原律真正接通仍有统一正概率。

* [碰撞前的固定窗口检验](../work/native-window-connection.md)：一次固定反射四源窗口，四个端点仍按完整 \(f_1f_2f_3f_4G_{13}G_{24}\) 原权重独立分对采样；不是逐点反射配对。WC7 用保留源分母的密度比较支付原生包含概率，反射使两路选定穿面点独立同分布，故固定比例、无源窗口的双进入概率至少 \(9/16\)。进入后用真正奇边同点相交得到 \(cR^{-2}\) 的接通证书；精确偶边补全保留 \(p=\tanh^2\beta_c\) 的实际桥价。WC14 的微距检验中，\(\ell^2/R^2\) 的接近概率与 \(\ell^{-2}\) 的真实同点接通价相乘仍为 \(cR^{-2}\)，不能用碰撞后的 \(O(\log R)\) 几何抹掉其中任一项。WC20–WC22 代回 switching，并保住正归一化 Wick 权重，下界仍衰减；损失落在二维穿面位置匹配，不在宏观进入或源权重。本结果弱于旧 (60)–(64)，是保留原律的失败检验，不声称实际碰撞概率衰减。SP17 与常数阶 Wick 缺口均未闭合，本轮到此停止。

固定远端读出，在同一原模型中比较近对尺度 \(r\) 与 \(2r\)。需在 \(r/R\) 固定为小正数的无界尺度集上，让扣掉恒等项后的归一化响应严格低于交叉 Wick 值，或建立能推出该缺口的统一跨尺度收缩。检验结果以固定原模型的方差归一化为准，不预设正 Coulomb 振幅。

* [温度边界](../work/critical-ope-cutoff.md)：同一远源与两种近对尺度的物理 Wick 权重，亚临界在 \(R\gtrsim\xi_\beta\) 后按 \(R/\xi_\beta\) 指数截断；临界实际 SQ 尺度上权重有正下界。这里截断的是物理权重，不是点态比值；临界严格收缩仍未证。[局部降温比较](../work/critical-ope-cutoff.md#4-local-thermal-perturbation-at-both-ope-widths)保留临界外部时，盒内降耦合 \(\delta L^2=O(1)\) 不改变两种宽度的归一化响应与物理权重至 \(o(1)\)；均匀近临界需要另控盒外热扰动。电流的双大删域项也有相对于原访问率 \(p_1\) 的亚临界截断，不能交换成单奇边的条件分母。
* 偶通道优先：[已知精确符号](../work/ope-even-flow.md#8-a-signed-sibling-comparison-and-where-its-scale-energy-escapes)，目标是[同一读出的定量谱定位](../work/coulomb-deficit-audit.md#5-a-direct-scale-test-for-the-same-far-readout)。[环带传递](../work/annular-cut-response.md)在弱耦合或两个接点时有精确乘法形式；逐边恢复时可分出有负号的真正合并项，另有带源奇偶扇区的权重重分配。后者还未能在 \(r\) 和 \(2r\) 之间比较。
* 电流侧只留[两未命中簇的正删域交互](../work/odd-component-multihit.md#the-all-four-correction-is-a-two-component-cut-interaction)。两大簇的带权尾仍未控。[第二次切换](../work/odd-component-multihit.md#the-marked-overlap-retains-a-four-point-subtraction)把独立记录的带标记重叠压到原始四点缺陷；[固定形状几何平均](../work/odd-component-multihit.md#averaging-the-four-point-subtraction-at-fixed-shape)在正 Coulomb 分支上给固定守卫盒内 \(O_\rho(R^{-1}(B_R^{2/3}+R^{-2}))\)，仍差所需 \(R^{-2}\) 的量级，也不代替真实联合律。[交换揭示顺序](../work/odd-component-multihit.md#staggered-chronology-leaves-a-symmetric-cut-term)不能消掉真实的对称删域项；逐截面固定电流后再强制两簇不同，会破坏条件反射正性。长臂、环面和热谱副线暂停。

* [原生真空补偿](../work/native-vacuum-compensator.md)的[无限外域](../work/native-vacuum-exterior.md)：已用任意删边图上的局部热模量和有限 crossing 因子积，证明紧块带长茎的对数阶有效指数在真实无限自由外域中仍成立；低 SQ 高度子列上还推广到边界比例至多 \(c/\log R\) 的全部目标质量记录。它们在每个固定尺度有正概率，不表示其总概率非消失。
* [同一固定源的温度比较](../work/native-source-attenuation.md)：不要求低 SQ 高度，令 \(A_R=R^{3/2}h_R\)、\(\mathscr L_R=1+\log_+(R/A_R^2)\)，每一对实际分离源均有 \(G_{\beta(u)}(a,c)/G_c(a,c)\le C[h_R\mathscr L_R/u+(h_R/u)^2]\)。在交接指定的 \(u=Lh_R\log R\) 可付固定衰减；质量下尾直接统一到各源对，但低高度时仍只到 \((h_R\log R)^{-1}\)，没有得到 \(h_R^{-1}\) 的目标质量。
* [真实原生记录的边界尾](../work/native-boundary-tail.md)：对完整分量的全边界 \(b(S)\)，已证 \(P(S\subset W_R,N\ge n,b(S)\le N/\ell)\le CR^{3/2}/(n\ell^{3/2})\)，覆盖所有形状。低高度、同一 \(u=Lh_R\log R\) 下，局域小质量 \(N\le b_0/h_R\) 且 \(b(S)\le\varepsilon N/\log R\) 的整个类对有效指数正部均值的贡献至多 \(C(1+\log\log R)/\sqrt{\log R}=o(1)\)。因此这类逐记录反例已从有正概率条件事件的均值账本中排除；没有假设目标质量带存在。
* [有限树状空洞](../work/native-vacuum-cavity.md)：填入补集的森林分量完全不改变真空补偿。已构造带密集 dimer 空洞的实际 Hamiltonian 奇边记录，\(b(S)/|S|\to5/23\)，但有效指数仍为正的对数阶；它确实落入较大边界的小质量类。其稠密部分已由下一项的实际均值估计支付，不能据此声称平均补偿失败。
* [稠密部分的完整补偿比较](../work/native-sparse-compensator.md)：在所有二倍半径 \((\log R)^2\le r\le cR\) 删除密度至少 \((\log R)^{-1/4}\) 的原顶点，期望删除量至多 \(CR^{3/2}(\log R)^{-11/4}\)。相对删域恒等式给 \(0\le C_u(S)-C_u(T)\le Cu\log(2/u)|S\setminus T|\)，故同一原律下完整有效指数可用 \(uM_T-C_u(T)\) 替代，\(L^1\) 误差为 \(O((\log R)^{-3/4})\)。这控制的是补偿指数，不是旧重盒剪枝尚缺的容量增益。
* [临界端点的热响应积分](../work/native-thermal-score.md)：低 SQ 高度分支上已控实际辅助 bubble 为 \(B_{\beta(s)}\le C\log(2/s)\)，使任意删域中有限集合的热损失率可积。删掉 \(0<s<u/(\log R)^3\) 对目标小质量事件的有符号均值只损失 \(O(1/\log R)\)。再取 \(v=u/(\log R)^4\)，整个 \(N\le b_0/h_R\) 类的记录密度与微降温原生律之比为 \(1+O((\log R)^{-2})\)；可以逐字保留临界端点 prior，相关质量和热损失期望的换律误差为 \(O(1/\log R)\)。
* [稀疏记录的实际反例](../work/native-sparse-obstruction.md)：紧块串联可通过 DT9；平行薄板进一步通过从对数以下开始的体积密度测试。薄补集中的平方核壳计数只付 \(\log w\)，由此在真实无限临界外域证明两类记录均可留下 \(c\log R\) 正指数，不能从该稀疏性推出逐记录补偿。它们的整个实际局部质量类已分别以 \(O((\log R)^{-5/4})\)、\(O((\log\log R)^{-2})\) 的正指数均值支付；不是 SP17 的均值反例。
* [单向删除预算](../work/native-one-sided-deletion.md)：利用 \(X_u\le uM_T-C_u(T)+6u|S\setminus T|\)，不再为有利符号的补偿差付绝对值，删除成本少一重对数。按原生 \(r^{3/2}\) 近点对预算筛选，已得全尺度局部质量上界 \(Cq_R\log R(1+\log r)^2r^{3/2}\)，其中 \(q_R=(\log R)^{1/32}\)，原有符号指数上界的误差为 \(O(q_R^{-1})\)。本轮实际用于剔除上述紧块和薄板类；OD12 保留临界源权重及同一微降温实验。它没有给剩余记录的热响应下界，也未改善旧容量能量界。
* [圈空间的真空热下界](../work/native-cycle-response.md)：已证 \(D_s(T)\ge\tfrac12E_{\phi_s}L_T\)，其中 \(L_T\) 只计删除后确实失去圈支撑的 FK 边，可按不重复边累计完整圈长，并合法用于原微降温实验。已在多圈 cactus 图精确计算：附着真空圈的原生质量可完全抵消，源输运仍留正费用。长单圈检验进一步证明，带源 FK 圈贡献相对独立真空可高估无界倍，即使先扣掉全部源桥也不能替换；整个接触奇簇的长度也会多计一个严格正的删域余项。
* [局部抵消的失败检验](../work/native-local-cancellation.md)：串联方格的完整原生律在所有温度完全相同，但真实补偿只支付不到 \(5.8\%\) 的边费用，精确否定“微降温稳定性加局部短环即可抵消”的任意删域引理。将该图放回原全空间源律后，保留全部分支熵及真空因子，整类正指数均值指数趋零；不能抹掉这个原源权重，再把条件子图当成 SP17 实验。
* [完整原生分量的薄层尾](../work/native-thin-layer.md)：对看完原分量后选择的任意方向，已证宽 \(w\) 层内局限概率至多 \(C(1+R/w)e^{-cR/(w+1)^2}\)。有限 Simon–Lieb 在平方宽度尺度收缩，并保留与原源分母相消的末端二点因子。由此整个 \(w\le\sqrt{R/(K\log R)}\) 的小质量薄层类对原正指数均值为 \(o(1)\)，方向目录已计入；没有把保留集薄性替成原分量薄性。
* [层外部分降温](../work/native-partial-cooling.md)：新建并实际使用 Lebowitz 的正矩阵比较，证明临界暖层加亚临界外域的同源关联仍至多 \(C\chi_s/R^3\)，条件为 \((w+1)s^{2/3}\log^{1/3}(2/s)\ll1\)。在主参数 \(s=u_R\) 下，宽至 \(c_LR/\log R\) 的预定层外以固定正概率有 \(c/(h_R\log R)\) 原生质量，且这部分质量经过 OD6 剪枝仍保留。再以辅助部分降温支付“层外边数至多 \(1/(h_R\log^3R)\)”的整个近局限类，原 \(u_R\) 正指数均值为 \(O(1/\log R)\)。该结论容许离层游走；预定层不允许免付熵地事后选择。
* [原律下的毁圈重叠](../work/native-cycle-overlap.md)：对单顶点毁圈集已证 \(\phi_s(A_x\cap A_y\ne\varnothing)\le2G_s(x,y)^2\)。与真实原生两访率相乘出现可求和且有可和一阶矩的 \(G_c^3\)。已实际用随机平移分块保留每块内的精确并集，并将所有跨块重复计数的积分费用压到 \(O((\log R)^{-3/4})\)；没有稀释原生质量，也没有把无限真空换成自由小盒。
* [幸存方格的重分布下界](../work/native-redistribution.md)：区分真实外部连接与额外 FK 接线，精确证明全部 94 种非平凡嵌套分区的方格不等式 \(\Delta E c_Q\ge p^3\Delta E|\omega_Q|\)。经 spatial Markov 已转成真实重分布项的正接触证书：方格外连接必须通过被删除集，方格自身循环可以继续幸存；共边双方格例精确验证该项严格为正。VL23 已将它与上述分块毁圈下界相加，无重复计数；还没有足够的原律接触总量下界。
* [双副本的原生占用尾](../work/native-replica-occupation.md)：引入正竖边耦合，切换恒等式将原生区域占用的正指数矩控于双副本配分比；其真空代价只有二次项，并由实际平方核的有限 log determinant 上界支付。同源关联的正级数保留原源分母。已实际支付任意事后方向、位置的薄层目录：宽至 \(cR/[(\log R)^3\log\log R]\) 的所有薄层同时不能装下已支付质量尺度的固定份额；再取 \(cR/[(\log R)^5\log\log R]\)，任意保留集 \(T\subset S\) 的薄层集中类对原有符号指数的正部均值为 \(O(1/\log R)\)。无需把源放进层内，也不假设尚未知的高阶访问链图。
* [保留访问权重的指数筛选](../work/native-marked-occupation.md)：双副本四自旋插入保住实际中心访问的源包络，得到带该包络的局部质量指数尾。已把删除费用降为 \(O((\log R)^{-3})\)，保留集的原局部质量至多 \(Cr^{3/2}[\sqrt{\log(2+r)\log\log R}+\log\log R]\)；非平凡密度筛选因此可从 \((\log\log R)^{2/3+\eta}\) 开始。MO17 将此真正代入原有符号均值，总误差为 \(O(1/\log R)\)；MO19–MO20 进一步把每个保留顶点的独立真空毁圈重叠预算压到 \(O(1+\log\log\log R)\)，仍保留完整外域。
* [单点毁圈的强度上限](../work/native-cycle-strength.md)：已证独立真空 \(b_s(K)=E\min\{K,|A_0|\}\le C\log(2+K)\)，从而 \(\sup_s b_s(K)^2/K\to0\)。原律事件敏感的重叠估计已真正代入 Cauchy 下界；即使使用 MO20 的三重对数预算，增长 cap 也不能提供所缺强度，这条补救已被否决而非留下另一个待证参数。完整长度的三点图式另给明确失败费用；改用分数长度权后，已无 cap、无遗漏长度尾地把全部跨块积分误差付到 \(O(1/\log R)\)，但单点贡献一致有界，块内强度仍未证。
* [局部接触证书的放大限制](../work/native-contact-strength.md)：在同一独立真空中，局部热浴把每个幸存方格接触转为实际毁圈边。支付边拥塞后，整份 RD 接触证书至多为毁圈项的 \(27/256\)；全部 45 个严格分区对的精确多项式证明进一步给最优局部重分布增益至多该方格毁圈贡献的一半。简单 \(m\) 边偶环的 uniform 系数至多 \(p^{m-1}\)，因此长环替换也不能放大这一办法。此上限只约束局部额外接线，CS13 保留了尚未控制的幸存外部连接分布变化；没有否定完整真空热响应。
* [同一原律的完整联合删除](../work/native-joint-response.md)：在原 \([\tau_R,u_R]\) 上，保留完整无限自由外域，仅把计分边限制到 \(Q_{R\log R}\)，联合响应和逐点响应总和的全部远端误差均为 \(O(\log\log R/\sqrt{\log R})=o(1)\)，包括重分布。JD16 已直接代回 SP17：整块相对逐点响应含精确负项 \(-\kappa_R E|E(T)|\)，其中 \(\kappa_R/u_R\to\rho_c>0\)，以及非正的跨删除项；前项在 SP17 待反证分支上至少为常数量级，目标质量均值下可到 \(\log R\)，后项现有原生两访界只付到 \(O(\log R)\)。幸存外部的集体增益有利部分仅得 \(O(\log R)\) 上界，不利部分仅得 \(O(\log^2R)\) 上界，尚无足量下界。
* [联合删域交互的热符号](../work/native-joint-interaction.md)：证明任意删域背景中静态交互至多跨块 \(G_s^2\) 和，并在同一原 native 律下得到平移 \(\ell\) 块的端点预算 \(CR^{3/2}/\ell\)。真正的协同是两个温度的交互之差；其原律绝对均值目前只到 \(\min\{CR^{3/2}/\ell,C\log^2R\}\)，正部只到 \(\min\{CR^{3/2}/\ell,C\log R\}\)。非局部 theta 的精确检验表明，所有简单路径细分在实际 \(t_s\le t_c<1/2\) 区间都给负热协同；稿中保留完整原源权重，不把该子图当作 SP17 平均反例。[全阶共同毁圈](../work/native-joint-cycle.md)另证明任意块数的新毁圈发生率受跨块奇簇访问控制，并支付完整长度远尾；发生率仍不能支付净长度及负重复费用。
* [原强度联合删除的热模量](../work/native-joint-thermal.md)：核读 CJN 的修正版 Ursell 单调性定理并实际使用六点符号，证明任意非均匀删域背景中的三能量界 \(-2\mathcal T\le\kappa_3\le\mathcal T\)，\(\mathcal T\) 为八个三角 Wick 项；六槽位的完整符号展开与计数由[精确检验](../script/verify_joint_cumulant.py)复核。新的同温卷积积分界把平移 \(\ell\) 块的完整热差绝对均值控到 \(C\log R[1+\log^2(R/\ell)]+C\log^2R/\ell\)。JT15–JT16 已实际代回 SP17；取 \(\ell=R/(\log R)^k\) 时原边切分费用为 \(o(1)\)，热差改善到 \(O(\log R(\log\log R)^2)\)，但仍大于固定常数预算。逐点到整块的最好绝对界仍为 \(O(\log^2R)\)，有利部分仅有 \(O(\log R)\) 上界。精确式显示有利协同必须由删域插值中的 \(-U_4\) 热增量超过 Wick 增量及重复星边费用；这个定量超额未证，未把非负性算作足量。
* [JT5 的几何消项及原律失败](../work/native-joint-sign-geometry.md)：若 \(H[T]\) 为森林，按父先于子排序，则 JT2 的重复星边插入恒为一，故 \(\Delta\mathcal A=0\)；但 JD 的 \(-\kappa_R|E(T)|\) 仍留在 \(\Delta\mathcal U-\Delta\mathcal W\) 内。利用已有真实 source-trail 条件律，证明整个完整原生森林类的原 prior 概率至多 \(Ce^{-cR}\)，连授予全部正 \(\Delta\mathcal U\) 也仅贡献 \(CR^{3/2}\log^2R\,e^{-cR}=o(1)\)。[完整转弯编码检验](../work/native-joint-sign-weight.md)另支付全部低转弯 Euler trail 的位置、重访与分叉熵：\(K_{\min}\le M/8\) 时 \(E[\mathbf1_FM^j]\le C_jh_R^{-1}(R+1)^jq^{d_0R}\)，\(q<3/4\)。其中有质量 \(\asymp R^{3/2}\)、局部计数 \(Cr^{3/2}\)、无薄层集中且 \(\Delta\mathcal A=0\) 的三维诱导蛇形记录；通过已有几何上界并未提供足够的原律权重。
* [有符号工具的实际检验与停点](../work/native-joint-sign.md)：从修正 CJN 证明提取 \(\partial_J(-U_4)\) 的正簇表示，保留 \(Z_D^2/Z_H^2\) 和 \(2J\) 的实际权重；它不给所需定量超额，簇外耦合对单个权重的导数反而非正。GHS 的单根符号不能直接扩到整块：混号条件场和完整三阶条件混合项均未控；强制独立真空在全部 \(T\) 上同号的原律边费用级收益仅为 \(O(\log R\,e^{-cR})\)。JS12–JS15 已把上述几何检验实际代回 JD17：测试类全部贡献至多 \(\varepsilon_R=CR^2\log^2R\,e^{-cR}=o(1)\)，任何固定正 margin \(\delta\) 仍至少有 \(\delta-\varepsilon_R\) 未由这些机制支付；余类的真实净差符号未定，不能把它称为 \(\log R\) 大小的已知缺口。
* **JT5 暂停时保留的缺口**：在 SP14 的同一原生记录、原 prior、原微降温区间和完整无限自由外域中，证明 JT5 的净增量超过 JD17 要求的剩余边费用及既定阈值。当前工具未给余类所需的有符号下界；完整森林类的指数稀薄性不适用于“循环原分量剪枝后得到森林”的事件，高转弯记录也未被编码检验排除。在 SP17 待反证分支上，余类仍只知 \(\Theta-o(1)\le\mathcal K_R^{\rm rem}\le3Lb_0\log R\)，显式共享边费用仍至少 \(\rho_c\Theta-o(1)\)，其与其它项的抵消未控。0816c83 的该轮在已算原律权重的失败检验处停止；当前不继续联合热差估计。SP17、质量步骤及精确临界点固定正近远比下的不消失 Wick 缺口均未闭合。

## OPE 与跨尺度推进

检验尺度：先固定一个小但正的近远距离比 \(r/R\)，再让 \(R\to\infty\)。目标是扣除同对 Wick 项后，在有正源权重的构形上仍不能饱和两项交叉 Wick 收缩。

* [停尺度的公共出口](../work/common-green-response.md)：接续 Astra 的固定远源公式。去掉逐点吸收只损失 \(O(1/r)\)，带符号项等价于「内块－出口」与内块的 DSS 内积，或两种正块耦合热导数之差。普通逐边热响应只给绝对值上界，不给所需投影的下界。[实际游走](../work/stopped-walk-tilt.md)可改用简单游走加终点权重，误差 \(O((r/R)^2)\)；不控制这个带符号差。[混合半径](../work/mixed-exit-volume.md)使公共出口的平方也可进入原 Binder 判据；还缺内块－出口差不消失的下界。
* [整体伸缩](../work/signed-dilation.md)：同一临界 SQ 历史保证一个倍频程内的物理权重；在共同的 DSS 内积空间中，带符号缺口的平方根对整体伸缩一致 Lipschitz。已有的大小 \(d\) 的缺口能保过 \(O(\sqrt d)\) 的尺度区间；尚未得到初始缺口或整倍频程的相对下界。
* [固定远源的奇近形](../work/odd-profile-octave.md)：用离散预解核导数，让真实折叠平移平均的近对翻倍有双侧常数比较。正缺口等价于实际 DSS 谱在非零 \(O(R^{-1})\) 带保留正质量。严格局域截断只有加性误差，远源也翻倍时须另比较谱和逐点归一化。
* [热核融合](../work/ope-heat.md)：Coulomb 二点与所有真次宏观幂窗口上的单源融合仍不足。实际 DSS 的逐对四点正性可用同一个远端锚点，把一个双近对的平均下界化为原有限带源电流与一条 IIC 电流的碰撞；先固定三个有限点再送锚点到无穷。
* [交叉电流](../work/ope-current.md)：条件于同一条原生奇边分量，分离环带的 Green 容量可以相加。假设正 Coulomb 分支，必经路径已给 \(r=R^\gamma\)（固定 \(\gamma<1\)）的正碰撞下界；固定 \(r/R>0\) 时这个路径证书仍差对数。[SQ 路径下界](../work/ope-current.md#a-fixed-ratio-path-payoff-on-actual-sq-scales)不用正 Coulomb 分支，给出臂相交概率至少 \(c_
ho R^{-1/2}\)；低 SQ 振幅时，原生壳内需要约 \(R^{3/2}\) 个可用顶点才有望让容量证书达到常数。[低 SQ 振幅的分离四源转移](../work/ope-current.md#low-sq-height-transfer-of-the-gaussian-native-lower-tail-to-a-separated-window)把真实原生质量下尾定位进固定比例 OPE 窗口，使平均碰撞下界改进为 \(c(\log R)^{-3}\)。[路径与质量合并](../work/ope-current.md#combined-lower-bound-without-a-bounded-height-hypothesis)不要求低振幅，给 \(cR^{-2/5}(\log R)^{-7/5}\)，仍然趋零。需找真实原生簇的额外容量；完整奇偶细节下仅有双穿越不能证明统一黏合率。
* [偶通道粗粒化](../work/ope-even-flow.md)：周期精确粗粒化仍是双局部因子；嵌套边界投影精确保留反射向量。[调和网格](../work/ope-even-flow.md#6-non-isometric-harmonic-compression-a-crossed-fourth-moment-error-that-retains-the-two-scales)在 SQ 尺度、固定比例下以 \(b=o(R^{3/4})\) 保住归一化缺陷；只读按过去读数选点的 \(k=o(1/h_R)\) 个原始自旋则会把两项偶变量的预测协方差压到 \(o(h_R^2)\)。
* [交叉电流的容量限制](../work/ope-current.md#same-color-even-completion-does-not-repair-a-thin-native-arm)：单条原电流的独立偶边补全不能把细奇边臂抬到 Coulomb 涨落尺度。加第一圈真实无源奇边分量后，现有 \(G^2\) 界既不给收缩，也不给正容量增益；填满立方体的 Hausdorff 极限本身仍允许容量 \(o(R)\)。
* [面块压缩](../work/ope-even-flow.md#7-face-tile-compression-of-the-same-two-scale-ope-readout)：同一批实际格面块磁化能在固定远端读出下保住 \(r\) 与 \(2r\) 的归一化缺陷之差至显式误差。正 Coulomb 分支、固定比例与精度时摘要数可与 \(R\) 无关；一般 SQ 序列允许随尺度增长。保真不确定差值的符号。
* [兄弟块符号与谱定位](../work/ope-even-flow.md#8-a-signed-sibling-comparison-and-where-its-scale-energy-escapes)：固定同一个远源平方时，跨兄弟块响应大于等于两个块内响应的平均，差值是正的 DSS 二次型。[平移平均](../work/ope-even-flow.md#9-averaging-translations-gives-an-exact-signed-spectrum-but-no-fixed-ratio-mass)把平均薄块控制由对数扩到衰减模量的幂；正 Coulomb 分支上，谱仍集中在 \(R^{-1}\ll|\xi|\ll1\)。
* [无源奇边接点](../work/ope-current.md#collective-revelation-of-complete-odd-components)：单接点的长臂成本趋零。顺序揭示整簇后，仍可用原删域的未条件命中率，并以 \(G^2*G^2\) 控制重叠损失；给出不假设独立的首次命中下界。仍缺合格接点的命中率、被真实原生簇吸收的代价，以及固定比例的近点对能量。
* [接点保留](../work/ope-current.md#protected-plaquette-fibre-the-exact-exterior-law)：预定兼容 plaquette 族的规范外部律恰好把对边匹配的耦合加倍。稀疏径向匹配保留原重叠界；找到合格分量后以固定正概率接回。即使锚边是桥，只要分别扣除共享外簇事件即可。仍缺兼容接点在原律下的供给和足够的孤立好分量命中率。
* [原生源路的双方格接点](../work/native-trail-domino.md)：每个预定切片都有完全未读的双方格；避开其它接点的费用至多 \(C/\ell^2\)，接回的条件概率是固定的 \(t^6/(1+2t^4+t^6)\)。干净角盒内的完整奇边记录在扫描删域中不会减重，因此命中率可由全空间临界无源律中限制在角盒的合格分量概率给出。该概率及 OPE 壳对齐仍待证明；孤立自由角盒不能代替全空间限制事件。
* [临界环面奇臂](../work/critical-torus-odd-arm.md)：临界三维环面上，用有限自由盒的边界两点下界闭合一条 FK 绕行环，得到奇边宏观臂概率至少 \(cL^{-6}\)。直接切开留下带源圆柱；给定完整缝源的概率至多 \(e^{-cL^2}\)，局部封闭簇耦合也不保这个绕行证书。全空间角盒容量未由此转移。
* [相邻远端锚点差分](../work/remote-anchor-contrast.md)：固定原源后，未归一化的带符号差分有 \(O_R(T^{-1}(\log T)^{-1/4})\) 上界。分母控制归到一个真实纵向键的低能谱；正 Coulomb 分支上的实际对易子下界表明，不能把奇磁化的软谱穿过平面自旋插入搬到偶热谱。尚缺纵向键的谱下界。
* [纵向键无谱隙](../work/bond-spectral-gap.md)：临界真纵向键的法向谱无正谱隙，\(\mu_{\rm b}([0,s])\ge\exp[-Cs^{-2}\log^2(1/s)]\)；强度还不到所需的 \(s^4\)。结合[热响应的完整奇边分量分解](../work/odd-component-thermal.md)，全空间单无源奇边连接沿轴也没有正指数衰减率，但还未得到角盒限制或容量下界。
* [支撑面重根](../work/odd-component-reroot.md)：沿一列趋于无穷的尺度，可将全空间完整奇簇以次指数概率重根到支撑面，并保在同阶半盒。真实轨迹的一个全局极值接点能接回该簇；宽度给 \(R/\log R\) 容量证书，固定比例需要的 \(R\) 量级和足够概率仍未得到。
* [近端换线](../work/bond-spectral-gap.md#6-a-smaller-surgery-cost-if-the-two-through-colors-come-close)：若实际两色长连通簇在两端分别进入同一个半径 \(d\) 的盒，局部换线只付 \(e^{Cd}\) 及盒位、入口计数，不再按源距离指数付费。固定 \(d\) 的接近事件若有统一正概率，会在正 Coulomb 分支给纵向键的 \(T^{-4}\) 下界；事件尚未证。
* [平均近对与定量缺陷](../work/bond-spectral-gap.md#7-a-smaller-deterministic-terminal-scale-from-an-averaged-near-pair)：平均近对降低换线费用；[同一源函数的单尺度版本](../work/coulomb-deficit-audit.md)只用 \(d_{\lceil\sqrt T\rceil}\) 就给正 Coulomb 分支上的下界 \(\exp[-C\sqrt T d_{\lceil\sqrt T\rceil}^{1/8}]\)。实际 Coulomb 振幅漂移给严格分离的格点 Laplacian 误差，离全四阶缺陷仍缺定量延拓。
* [条件近点对](../work/odd-component-multihit.md#the-all-four-correction-is-a-two-component-cut-interaction)：用四点同簇而非仅偶划分，已控项改进到 \(G(z,w)/R+R^{-2}\)，能量不再产生对数。余下是两个不同且未命中源的真空分量的正删域交互；仍缺它在实际模型里的平均上界、原单簇命中率和相对越界控制。

## 早期环带单臂路线

记 \(S_R=\sum_{x\in B_R}\sigma_x\)、\(V_R=\mu[S_R^2]\)，\(M_R^+=E_{B_{2R},+}S_R\)，以及 \(u_R=M_R^+/\sqrt{V_R}\)。分母始终是无限体积临界自由态的方差。Session 4 的 [AV19](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md#5-transfer-to-a-fixed-bulk-fourth-cumulant) 已经在正密度的好环带尺度给出 \(B_R(\varphi)\ge c_\varphi/u_R^2\)。只需在这批尺度中找到趋于无穷的一列、其 \(u_R\) 有界。仅有固定尺度严格正性或衰减下界不交付目标。

已推进：[环带单臂](../work/annular-arm.md) 在同一批尺度上给出自由单臂与目标同量级的**下**界。它也把待证上界等价地写成 wired 单臂与自由态远环带的大簇质量事件的比较；可分别检验自由臂的条件质量和 wiring 对单臂概率的放大；两项须落在同一批尺度。

[独立临界层反例](../work/layer-obstruction.md) 保留环带密度、超体积涨落和通用 Ising 不等式，但比值按平方根发散。下一条引理必须使用目标模型的三维几何，例如利用各向同性点态关联来控制宏观簇的空间分布；不再只从环带协方差或通用不等式尝试推出上界。

[外移空腔](../work/annular-cavity.md) 给出两批明确的好尺度，可改测较大盒的 \(u_{2R}\) 或 \(u_{3R}\)；同一份推导排除了在原空腔的任意非负内外权重、外源半径或相对幅度来挽救 MR4 的办法（当 \(u_{3R}\) 发散）。

[跨尺度传递](../work/arm-transfer.md) 给出自由侧的宏观两臂合并判据；只保留少数出口的自由外域下比较则严格不足。已得到保留真实出口的有限外域合并／质量下界，线性依赖归一化自由协方差；单臂版本可保留其它诱导 wiring。一条更短的平均条件只需控制出口协方差，且允许保留非根 wiring，不再要求比较域环带方差下界。

[wiring 放大](../work/wiring-transfer.md) 现在可在真实外域划分下检验：只需在固定正比例的相关样本上控制逐次合并的单臂条件增量；同尺度弱软场的磁化至多为硬边界的消失份额，且实际归一化信号至多为 \(O(R^{-1})\)；不能用该软场支付 wired 放大。尚无所需的三维合并估计。

[出口预算](../work/contact-budget.md) 界定全自由外域证书所需的接触数，并给出一个不依赖带孔 Green 下界的自由侧方向：控制物理穿越分量的期望数。两个输入仍待证明。

[自由穿越质量](../work/crossing-mass.md) 已证原始自由态的质量集中。自由侧只须在好尺度上给「穿越质量不大」或「有效穿越簇数不多」一个固定正概率，不必统一控制簇数均值。该几何事件及 wired 放大仍未证。

[局部补边](../work/local-sprinkling.md) 已排除均衡面的低速独立补边：计入多跳后合并的旧簇对仍太少。改测[真实割边记录](../work/cut-contact.md)：只须在好尺度上以固定正概率给出一个合格外簇的大质量路径流，或把收缩非桥边后的桥森林穿越分数界在涨落量级。两项都未在真实三维记录上验证。

[割面配对](../work/cut-face-geometry.md) 给出真实 FK 的宏观割面信号。根对偏置下可保证一个簇有两端涨落量级除以 \(u_{\mathrm f}\) 的质量；配对总质量的相对方差下界若成立可消掉这个损失，但目前未证，且涨落量级单簇本身不支付固定捕获比例。

[奇偶割迹](../work/cut-trace.md) 给出实际根对条件侧独立表示、旁支循环的精确消除和串行割瓶颈预算。在好尺度上预定少于 \(R^3/\chi_R\) 量级的迹位会丢失根源差异；少量位若仍能区分，必须花费实际图信息。仍不控制根对之外的大质量合并。

## 备选

带源电流的容量估计见[输入](../input/problem.md#输入)。相交事件必须对应真正的四阶缺陷；两边均独立增广的上界不能倒用。若换主线，先说明新估计如何支付正 Binder 振幅。

[横向删盒](../work/cap-deletion.md) 把带源奇边分量的第二盒命中转成实际停时图上的二点函数降幅；若保留面积阶完整割方格，所有两接触迹的贡献指数小。必经贡献的保连通局部手术不付根对归一化，但随横移距离指数衰减。尚缺实际记录上的宏观通道估计。

[多尺度能量](../work/native-energy.md) 优化了按现有二点访问上界逐尺度剪去重盒的证明账本；调剪枝阈值不足以支付容量下界；首次穿越后的单尺度覆盖尝试也未通过质量验收，已记录整簇覆盖界与部分降温的具体缺口。

[有限平面谱尾](../work/plane-spectral-tail.md) 在 SQ 尺度上支付任意趋于无穷时间窗的确定性线性预测尾；全时差额仍卡在实际随机清除的晚期体源损失。

## 文件约定

本页只保留当前结论、一个活跃卡点、一个备选。推导进 `work/`，一份文件只负责一个命题或一个反例。已有证明只链接，不复制；不另建 DAG，不把诊断和条件改写计成完成。

