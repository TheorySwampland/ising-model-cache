# 用两条有源电流的局部接通扩大原场的降温窗口

固定精确三维最近邻临界无限自由态。记 $\chi_R=\sum_{x\in Q_R}G_c(x)$，$b_R$ 为题面的实际临界方差规范，$\delta=\beta_c-\beta$。存在一个只依赖原模型和参考窗的确定函数 $K(R)\uparrow\infty$，使
$$
 0\le\delta\chi_R\le K(R)                                           \tag{1}
$$
时，按同一 $b_R$ 归一的冷态与临界态在每条实半径子列上有相同的场极限及全部混合矩。特别地 $\delta\chi_R$ 可为任意固定正数。下文不对 $K$ 赋给具体发散速度；可要求 $K(R)=o(\chi_R)$。

已知的原窗冷却估计 (W2) 给 $C\sqrt{\delta\chi_R}$ 的相对误差，另有一个涉及实际四阶缺口和平方泡的上盖。以下在所有分支将前一范围从趋零扩大至任意有界及某个缓慢发散的窗口。零经典振幅的分支使用相邻单元在 $rG_c(re_1)\to0$ 前提下给出的有源 IIC 并图一端性及两固定根几乎必然接通；结论沿用该仓内研究输入的证明地位。[原窗有限盒捕获及既有热估计 (W2)、(W5)、(W16)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-3/work/native-critical-rate.md) · [实际有源 IIC 的接通](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

## 只改有限边集时的未归一局部比较

给定有限自由图 $H\subset\mathbb Z^3$ 和有限的边集 $F\subset E(H)$，写 $P_{H,\beta}^{A}$ 为源 $A$ 的电流律，$G_{H,\beta}(A)=\langle\sigma_A\rangle_{H,\beta}$。在 $F$ 上固定全部边重为整数配置 $c$，其奇边边界为 $\partial c$，令 $w_\beta(c)=\prod_{e\in F}\beta^{c_e}/c_e!$。逐边分解配分函数给
$$
 G_{H,\beta}(A)P_{H,\beta}^{A}(n_F=c)
 =w_\beta(c)P_{H,\beta}^{\varnothing}(n_F=0)
                  G_{H\setminus F,\beta}(A\triangle\partial c).      \tag{2}
$$
$A$ 及 $\partial c$ 可有公共点，按对称差处理。对不同的外盒，右侧最后一个偶自旋乘积期望按 GKS 随图增加。因此对任何仅依 $F$ 的事件 $E$，有
$$
 G_{H,\beta}(A) P_{H,\beta}^{A}(E)
 \le B_{H,\beta}(F)\,G_\beta(A)P_\beta^A(E),\qquad
 B_{H,\beta}(F)=\frac{P^\varnothing_{H,\beta}(n_F=0)}
                       {P^\varnothing_{\beta}(n_F=0)} .             \tag{3}
$$
证明是在 (2) 中比较每一份具体配置再求和，故对两份独立电流的任意共同柱事件可用同一比较、乘上两个真空比。无源比率不含遥远端点归一。

若 $F$ 为一个固定边图样的平移，$\beta\to\beta_c$ 且 $\operatorname{dist}(F,H^c)\to\infty$，则 $B_{H,\beta}(F)=1+o(1)$，对所有这样的自由盒及平移统一。确实，$P^\varnothing_{H,\beta}(n_F=0)=E_{H,\beta}\prod_{ij\in F}e^{-\beta\sigma_i\sigma_j}$ 有固定正下界。展开成有限个局部偶自旋积，在内接的趋大盒内从任意固定 $\beta'<\beta_c$ 下夹，在全图从临界值上夹；有限盒先增大，再取 $\beta'\uparrow\beta_c$ 得同一临界期望。固定局部偶矩的左连续性也可由自由有限盒 GKS 的两重递增极限交换得到。分母同理。在 $F$ 的大小选好之后只需 $B\le2$，不需其收敛速率。

## 将相遇限制在热导数对应的原格键附近

记 $a,c$ 为邻点（下文 $c$ 作顶点时与临界下标无关），$x,y$ 为另外两端。在 $rG_c(re_1)\to0$ 分支，有源 IIC 的两根几乎必然在实际并图中连通。其见证只需有限条边。故任给 $\varepsilon>0$ 可先取一个固定宽度 $M$，使两根在 $a+Q_M$ 内未接通的 IIC 概率小于 $\varepsilon$。Panis 定理 2.5 的 (2.9) 及其定理 3.1 的证明，再给 $D<\infty$ 和 $\beta_0<\beta_c$，使
$$
 P_\beta^{ax,cy}\{a,c\text{ 未在 }a+Q_M\text{ 内连通}\}\le2\varepsilon
 \quad (|x-a|,|y-c|\ge D,\ \beta_0\le\beta\le\beta_c).             \tag{4}
$$
具体做法是将两个远端替换为足够远的固定点，固定端局部律对温度连续，然后在临界用 IIC 柱极限。端点距离的门槛取大一格即可交换相对于 $a,c$ 的距离。式子对两枚远端的相互距离无要求，各键方向仅有有限种。[Panis 定理 2.5 和定理 3.1](https://arxiv.org/html/2406.15243v2#S2.SS1)

固定紧支非负光滑窗 $f\not\equiv0$，写 $w_x=f(x/R)$，$Y=\sum_xw_x\sigma_x$，$V=E_cY^2\asymp_f R^3\chi_R$。取固定充分大 $L$，$H=Q_{LR}$ 包含支撑并留宏观余量。以下对任一 $R\to\infty,\ \beta\to\beta_c$ 联合极限，均有
$$
      0\le \frac{\partial_\beta E_{H,\beta}Y^2}{V\chi_R}\longrightarrow0
 \qquad (L\text{ 固定}).                                            \tag{5}
$$
为证，将热导数按内部键 $ac$ 求和。换源恒等式给两个匹配 $(ax,cy)$、$(ay,cx)$；每个匹配的一项为
$$
 \sum_{x,y}w_xw_y G_{H,\beta}(a,x)G_{H,\beta}(c,y)
                 P_{H,\beta}^{ax,cy}(a\not\leftrightarrow c).
$$
这保留了完整的原四端归一，且交换 $x,y$ 时两项相等。任一格点 $a$ 的临界行和 $A_a=\sum_x w_xG_c(a,x)\le C_f\chi_R$，由紧窗、MMS 及定倍比较；所有盒核也被原临界核逐元支配。

将 $H$ 的宽 $\lfloor\sqrt R\rfloor$ 边界层直接上盖，每键费用至多 $C_f\chi_R^2$。该层有 $O_L(R^{5/2})$ 条边，故除以 $V\chi_R$ 后趋零。对内部各键，若 $|x-a|<D$ 或 $|y-c|<D$，对应的短行和至多 $C_{D,f}$，另一行至多 $C_f\chi_R$；所有这些项至多 $C_{D,L,f} R^3\chi_R$，除以 $V\chi_R$ 后亦趋零。另一匹配交换远端即可；含重合标签的项包括在此计数中，若 $x=y$ 且都远则 (4) 仍适用。

其余项未接通要求两固定根在 $a+Q_M$ 内未接通。选这枚固定局部事件，先在两份有源流上用 (3)，再用 (4)，每项至多 $8\varepsilon\,G_\beta(a,x)G_\beta(c,y)$。系数八来自两个不超过二的真空比及 (4)，与选出的 $M,D$ 无关。于是这些键的总和至多 $C_{L,f}\varepsilon R^3\chi_R^2$。取联合极限后再令 $\varepsilon\downarrow0$ 即证 (5)。直接将无限图的**条件**接通概率移到自由盒会丢掉源归一；(2)–(3) 控制的是求和所需的未归一量。

## 任意有界温差参数及对全场的结论

对固定 $T<\infty$，考虑 $0\le\delta\le T/\chi_R$。$\chi_R\to\infty$，故 (5) 对整个该温度段一致。沿自由盒的全部键从 $\beta$ 积到 $\beta_c$，
$$
   0\le [E_{H,c}Y^2-E_{H,\beta}Y^2]/V=o_{L,T,f}(1).
$$
再用临界自由盒相对捕获 $1-E_{H,c}Y^2/V\le C_f/L$（对固定形状支撑可作固定倍数换尺）和亚临界 GKS 体积比较，得
$$
 \lim_{R\to\infty}\ \sup_{0\le\delta\chi_R\le T}
       \frac{E_cY^2-E_\beta Y^2}{V}=0 .                             \tag{6}
$$
这里先固定 $L$ 送 $R\to\infty$，再令 $L\to\infty$。在另一个分支，若原经典振幅 $A_c>0$，已有 $G_c(x)\sim A_c/|x|$、$\chi_R\asymp R^2$，且原热估计 (W2)、(W16) 的 $\kappa_R\to0$。于是 $\delta\chi_R\le T$ 时 $(\delta R^2\kappa_R)^{1/3}\to0$，同样得到 (6)。若 $A_c=0$，原振幅极限给 $rG_c(re_1)\to0$，恰是 (4) 所用分支。因此两种情形覆盖原模型。

要在同一份自旋耦合上实现全场，取 $h(x)=(1+|x|^2)^{-4}$。将其截在固定大球并用光滑非负截断，先用 (6)；截断余项由以宏观单位盒分割、块方差 Cauchy–Schwarz 及 $h$ 的可和块上盖控制。具体地，临界单位盒内自旋和的 $b_R$ 归一 $L^2$ 范数统一有界，各冷态正块由 GKS 同样受控；于是截断半径趋无穷时归一尾的 $L^2$ 范数一致趋零。故 $h$ 的 $b_R$ 归一方差损失也满足 (6)。取整数 $T=1,2,\ldots$ 并选递增门槛 $R_T$，使 $R\ge R_T$ 时该损失在全部 $\delta\chi_R\le T$ 上小于 $1/T$，又令 $\chi_R\ge T^2$。置 $K(R)=T$ 于 $[R_T,R_{T+1})$，即得 (1)，全部实半径有效。

同一单调 FK 耦合中，每个临界簇承袭其中按 $h$ 权最大的冷簇的独立颜色。这样对 $s>3/2$ 有 $E\|h(X_c-X_\beta)\|_{H^{-s}}^2$ 至多为 $h$ 的归一方差损失乘常数；逐簇证明见[逆协方差的热比较与耦合](bethe-residual.md)。因此 (1) 下整个场差在强 $\mathcal S'$ 中依概率趋零。Wick 上盖给所有固定测试和阶数的一致矩界，从而混合矩也同进同出，且冷态改用自身参考窗方差时，其相对换算趋一。上述证法尚未给 $K(R)$ 的显式增长率，也没有断定共同的临界场切线唯一。


同一结论对逐键变化的温度也成立。给每条边任取 $J_e\in[\beta_c-\delta,\beta_c]$，允许依赖 $R$。正源 $h$ 的非均匀方差按 GKS 夹在两个齐次端值之间，故 (1) 的损失上盖对所有这些耦合统一。对该非均匀自由 FK 态和临界自由 FK 态作单调耦合，照样按每个临界簇的最大 $h$ 权子簇赋色，仍给同一强拓扑结论与全部混合矩。随机耦合可先固定环境再实施，界对环境实现一致；这里假设给定环境后仍使用相应的铁磁 Gibbs 律。


还可允许远处完全删键。若 $M_R\to\infty$，只要求 $Q_{M_R R}$ 内各键有上述下界，外部仅要求 $0\le J_e\le\beta_c$，结论仍成立。为使 $K(R)$ 与 $M_R$ 的发散速度无关，选择对角门槛时同时保留每个固定整数 $J$ 的紧截断 $h_J$、每个固定容纳倍率 $L$ 的有限盒冷却误差。具体地，在 $rG_c(re_1)\to0$ 分支，(5) 及其积分对每个固定 $(J,L,T)$ 有极限零；在 $A_c>0$ 分支，原有限盒式 (W14) 中 $\delta L^2 R^2\kappa_R\to0$ 于固定 $(J,L,T)$，在这里 $T$ 界住 $\delta\chi_R$。第 $n$ 枚门槛只需同时对 $J,L\le n,T=n$ 将这些误差压至 $1/n$，并保留原 $h$ 的门槛。现固定 $J,L$，当 $M_R\ge L$，实际模型对 $h_J$ 的方差至少是 $Q_{LR}$ 齐次冷态自由盒的值，至多是全临界值。先送 $R\to\infty$，再由 (W5) 送 $L\to\infty$，最后用上文可和块估计送 $J\to\infty$。因此无论外部铁磁边如何削弱，所得正包络损失仍趋零。



## 同一格点上的端点及接通标记

上述输运还控制原格上的端点实验。位置测试可依赖 $R$ 并分辨单格。给任意四个固定正 Schwartz 窗，在每槽放权 $w_i(x)=b_R f_i(x/R)$。假设所研究配对的归一质量有统一正下界，例如各 $f_i$ 为正高斯窗。分别在临界图及上述削弱耦合图中，按同一种配对的实际二点乘积抽端点，再读两份有源电流的四端接通标记。两图给出的**有序原格端点及标记的联合律在总变差下趋近**。这也适用于上一节允许远处完全删键的情形。

证明只用有限阶矩及未归一正量。对每一匹配 $\pi=ij|kl$，其端点密度 $D_J^\pi=(\prod w_i)G_J(x_i,x_j)G_J(x_k,x_l)$ 由 GKS 逐点不超过 $D_c^\pi$，完整四自旋矩密度 $M_J=(\prod w_i)\langle\prod_i\sigma_{x_i}\rangle_J$ 同样如此。因此各个密度之差的 $\ell^1$ 范数就是其质量之差，后者由热输运的二阶、四阶混合矩趋于零。这对每个 $J$ 环境一致。四点换源给接通质量 $C_J=(\sum_\pi D_J^\pi-M_J)/2$，再得
$$
 \|C_J-C_c\|_1\le \tfrac12\Big(\sum_\pi\|D_J^\pi-D_c^\pi\|_1+
                         \|M_J-M_c\|_1\Big)=o(1).
$$
未接通权为 $D_J^\pi-C_J$。将两份标记权相加并各除以本图的配对归一，即得联合总变差结论。故即使原格点的接通权不能在两个空间尺度间直接逐点比较，也可以在任意两个晚半径的比较中各自使用上述不同的降温、外部删键，给任意有界四端及标记观测引入的绝对误差仍趋零。如果所取事件的临界概率有固定正下界，条件律也可替换；对于趋零概率，此处给的是绝对误差。

对同一个非负源 $f$，还可保留鬼点电流所产生的完整有序端点列表（含随机偶数个标签及重复点）。列表 $\boldsymbol x$ 长度 $k$ 的未归一质量为 $(\prod_i w(x_i))\langle\prod_i\sigma_{x_i}\rangle_J/k!$，总质量是 $Z_J(f)=E_J e^{X_R(f)}$。[鬼端点展开](separated-source-allocation.md) 逐个列表的质量由临界图支配，因而归一后的列表总变差至多 $1-Z_J(f)/Z_c(f)$。全场输运及共同指数矩使此式趋零。这里的总变差控制端点与上段的四端标记，比较不需要耦合整张图上每一条边的电流重数。
