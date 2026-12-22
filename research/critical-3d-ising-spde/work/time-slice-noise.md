# 原热浴的布朗创新、磁化冻结与时间切片预测

取[题面](../input/problem.md)的无限体积自由态，按每点速率一运行平稳热浴。记 $P_u=e^{-uH}$，$V_R=\mu M_R(\varphi)^2$，$b_R=V_R^{-1/2}$，$X_R(f)=b_R M_R(f)$。令 $m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)$，$u_x=1-\sigma_xm_x$，$\nu=\mu u_0>0$。原翻转鞅在时钟 $\theta_R=V_R/(\nu R^3)$ 有单位空间噪声度量。在这个时钟上原磁化路径冻结，翻转的布朗创新全部由积分恢复力抵消。换成实际磁化衰减一半的物理时钟后，在 $p_*>1$ 的一批尺度上，每个极限都在任意预设的小空间动量球中具有无限的一阶弛豫能量矩。这排除这些真实记录上用光滑体源可测试的有限能量 OU 候选。另在至多扩散时钟上，若运动着的磁化极限以其当前标量高斯场为 Markov 状态，其运动部分的空间逆协方差只能是 $a-b\Delta$。

## 时滞磁化的均方变化

对 $z\in\mathbb Z^3$ 写 $G(z)=\mu(\sigma_0\sigma_z)$ 及

$$
 L_t(z)=G(z)-\langle\sigma_0,P_t\sigma_z\rangle,\qquad
 \chi_\ell=\sum_{|z|_\infty\le\ell}G(z).
$$

由热浴单点分部积分，$\partial_t L_t(z)=\mu[(1-m_0^2)\delta_0P_t\sigma_z]\ge0$，其中 $\delta_0$ 为固定其余自旋的半差。正性来自吸引耦合。$P_t\sigma_z$ 递增且零均值，由 FKG 有 $0\le L_t(z)\le G(z)$。以 $b(t)=\nu^{-1}\sum_z\partial_t L_t(z)$ 表示零动量响应，Tonelli 及 $1_{[0,t]}(s)\le e\,e^{-s/t}$ 给

$$
 \nu\int_0^t b(s)\,ds=\sum_zL_t(z)
       \le C\chi_{\lceil C\sqrt{1+t}\rceil}.                         \tag{1}
$$

这里最后一步采用原热浴的预解估计 $\int_0^\infty e^{-s/t}b(s)\,ds\le C\chi_{\lceil\sqrt t\rceil}$（$t\ge1$）。[原热浴响应与记忆核 (8)](memory-response.md)

对任一固定实 Schwartz 测试 $f$，平移不变性、(1) 及 $\ell^2$ 中的平移等距给

$$
 \tfrac12 E\left|X_R(f)(\sigma_t)-X_R(f)(\sigma_0)\right|^2
 =\langle X_R(f),(I-P_t)X_R(f)\rangle
 \le C_f\,\chi_{\lceil C\sqrt{1+t}\rceil}/\theta_R .                 \tag{2}
$$

事实上每个相对位移的系数和绝对值至多 $b_R^2\sum_x f(x/R)^2\le C_f/\theta_R$。固定正探针的方差比较给 $\theta_R\asymp_\varphi\chi_R\to\infty$。采用本单元推导的 $\chi_r\le Cr^2[\log(2+r)]^{-\varepsilon}$，在物理时间 $t=T\theta_R$，$T$ 固定时，(2) 为 $O_{f,T}([\log(2+\theta_R)]^{-\varepsilon})$。要使某时滞的均方变化达到固定正量，至少需要 $c\theta_R[\log(2+\theta_R)]^\varepsilon$ 的物理时间。由 (2) 先得 $1+t\gtrsim\theta_R$，再代入改进的红外界即得。仅用 $\chi_r/r^2\to0$ 已可推出固定 $T$ 时的冻结。[紧支撑探针的方差比较](slow-force-response.md) · [红外小量及对数幂](coulomb-rate.md)

## 路径冻结与积分恢复力

以 $X^f_R(s)=X_R(f)(\sigma_{\theta_Rs})$ 记真实读数。相对于初始构形和物理时钟的滤过，令

$$
 A_R^f(s)=\int_0^{\theta_R s}HX_R(f)(\sigma_u)\,du,\qquad
 M_R^f(s)=X_R^f(s)-X_R^f(0)+A_R^f(s).
$$

$M_R^f$ 是真实自旋翻转的补偿鞅。对任何固定有限组 $f$，沿任一初始场子极限 $X$，有有界时间区间上的联合收敛

$$
 \big(X_R^f(0),\ X_R^f(\cdot)-X_R^f(0),\ M_R^f,\ A_R^f\big)_f
 \ \Longrightarrow\ \big(X(f),\,0,\,B^f,\,B^f\big)_f,\qquad
 E B_s^f B_t^g=2(s\wedge t)\int f g.                               \tag{3}
$$

这里的布朗族与初始场独立，空间正交读数的布朗运动也独立。磁化差在有界区间的上确界趋于零，故可使用任意有界物理停止时刻（以 $\theta_R$ 为单位），包括根据完整翻转历史选择的时刻。

证明用翻转率 $u_x/2$ 计算可预报交叉变差，在缩放时刻 $s$ 的密度为 $2(\nu R^3)^{-1}\sum_x f(x/R)g(x/R)u_x(\sigma_{\theta_Rs})$。固定时间其与 $2\int fg$ 的 $L^2$ 距离是 $O_{f,g}(R^{-1/2})$，由平稳性及有限支撑自旋函数的加权平均估计得到。对时间积分，在整个有界区间一致得到同一误差阶。单跳绝对值至多 $2b_R\|f\|_\infty\to0$，变差密度还有一致的确定上界。因此鞅泛函中心极限定理给出 (3) 中的 $M$。可同时保留任何固定有限个初始场读数。将鞅及乘积减去其变差的鞅等式对包含初值的有界过去函数取期望并传到极限，所得布朗运动相对于扩大后的滤过仍是布朗运动，给出与初值的独立性。矩的一致可积性由有界跳及变差率的鞅矩界给出。Schwartz 源可在每个固定 $R$ 截断，再用绝对可和的格点权或变差界撤去截断。[加权局域平均 LN5 及噪声度量 LN13](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/local-noise.md) · [Rebolledo 的鞅极限定理](https://doi.org/10.1007/BF00587353)

固定缩放终时 $T$，用同一平稳轨迹的时间反演定义 $\widetilde M$。可逆性使它与正向鞅同律。将两个方向的 Dynkin 等式相减，在确定时刻有

$$
 2(X_R^f(s)-X_R^f(0))=M_R^f(s)+\widetilde M_R^f(T-s)-\widetilde M_R^f(T).
$$

反向轨迹取右连续版本时，在跳时改用相应左极限，两种取值的差至多一个最大自旋跳。两鞅分别有连续极限，故磁化差紧且一切极限连续。(2) 已使所有固定时刻的差趋零，由此得到整个区间的结论。(3) 中 $A_R^f$ 的极限随即由定义给出。鞅的有界高阶最大矩还使磁化差的区间上确界在 $L^2$ 中趋零。

可直接条件于真实的停止历史。令 $S_R\le T$ 是缩放滤过的任何停止时刻，$\mathcal F^R_{S_R}$ 含全部此前的翻转及初态。在随后固定时窗 $[0,L]$ 内，记 $M_R^{S_R}(s)=M_R(S_R+s)-M_R(S_R)$，同样定义 $A_R^{S_R}$。对任何固定有界连续的双路径泛函 $\Phi$，

$$
 \left\|E\!\left[\Phi(M_R^{S_R},A_R^{S_R})\mid\mathcal F^R_{S_R}\right]
             - E\Phi(B,B)\right\|_1\ \longrightarrow\ 0 .            \tag{3a}
$$

停止后的鞅仍有相同的跳界，其变差误差由整个 $[0,T+L]$ 上变差密度误差的绝对积分控制。任取 $\mathcal F^R_{S_R}$ 可测的一个二元标签，沿任意使标签的律收敛的子列，将标签并入停止后鞅的初值。上述鞅刻画使极限布朗运动独立于该标签。由整个时间窗的磁化冻结，$M_R^{S_R}-A_R^{S_R}$ 一致趋零。因此取标签为 (3a) 内条件平均相对布朗均值的差是否为正，分别测试标签和补集，即得 $L^1$ 结论。完整停止历史对下一段翻转鞅的渐近预测等同于独立布朗噪声，下一段恢复力则逐路径与这同一创新相配。

冻结时仍有可在一份原轨迹上检测的三阶恢复力。用物理时间写 $Y_s=X_R(\varphi)(\sigma_s)$，$c_\varphi=\int\varphi^2$，取任意固定多项式 $g$。则

$$
 \sup_{0\le t\le T}\left|
   \int_0^{\theta_Rt}[g(Y_s)-g(Y_0)]\,HX_R(\varphi)(\sigma_s)\,ds
           -t c_\varphi g'(Y_0)\right|\ \longrightarrow\ 0
 \quad\text{于 }L^2.                                                  \tag{3b}
$$

令 $h'=g$。对 $h(Y_s)$ 应用带跳的变元公式并扣掉初点线性项。右边出现 $\int[g(Y_{s-})-g(Y_0)]\,dM_s$、端点的 $h$ 减去其在 $Y_0$ 的线性展开，以及跳跃余项的和，前两项的区间上确界均在 $L^2$ 中趋零。这里物理时间的补偿鞅是 (3) 中 $M$ 的换钟版本。磁化差的任意有限阶最大矩都趋零，由 (3) 的冻结及正反向鞅的一致高阶矩插值得到；初值高阶矩由原场次高斯界控制。因此对多项式可用鞅最大矩界处理随机被积因子。跳跃余项的和等于 $\tfrac12 g'(Y_0)\sum_{s\le\theta_Rt}(\Delta Y_s)^2+o_{L^2}(1)$，误差对 $t\le T$ 一致，由最大单跳、全程磁化差和平方跳和的矩界得到。该平方和与可预报变差之差是鞅，其跳幅由 $4b_R^2\|\varphi\|_\infty^2$ 控制、其二阶变差期望为 $O(b_R^2)$，故在有界时间区间一致趋零，一致高阶矩亦允许乘 $g'(Y_0)$。可预报变差趋于 $2t c_\varphi$，给 (3b)。[原场的统一矩界 FI5–FI7](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

特别取 $g(y)=y^3-3y$，(3b) 给 $3tc_\varphi(Y_0^2-1)$。再乘 $Y_0^2-1$ 取期望，得到 $3tc_\varphi(2-D_R)+o(1)$，其中 $D_R=3-EY_0^4$。这项补偿可以在高斯静态子列上保持严格正量，原 Binder 缺口在其相对 $6tc_\varphi$ 的差额中。

同一热浴给出一个显式的能量修正。任取固定 Lipschitz 函数作用于有限个磁化读数，记所得圆柱函数为 $U_R$。由 (2) 和 Lipschitz 界有 $\langle U_R,(I-P_{\theta_R})U_R\rangle=o(1)$。取 $\widehat U_R=P_{\theta_R}U_R$，谱演算给

$$
 \|\widehat U_R-U_R\|_2^2+\theta_R\mathcal E(\widehat U_R,\widehat U_R)
 \le 2\langle U_R,(I-P_{\theta_R})U_R\rangle=o(1).                  \tag{4}
$$

这里分别用 $(1-e^{-x})^2\le1-e^{-x}$ 及 $xe^{-2x}\le1-e^{-x}$。在 $U_R=X_R(f)$ 时，$\theta_R H$ 的磁化自谱质量集中于零的任意邻域，而其一阶矩趋于 $\int f^2$。对任意固定 $K$，区间 $[0,K]$ 贡献的一阶矩趋零，因为 $x\mathbf1_{[0,K]}(x)\le C_K(1-e^{-x})$。因此产生翻转鞅的全部极限能量位于不断升高的缩放频率上；(4) 仍用磁化的真实条件预测以零极限能量逼近同一读数。交替重抽整层的布朗创新及 OU 过程使用另一转移核。[整层条件刷新](layer-refresh.md) · [临界窗口外的整层过程](vertical-gaussian.md)

## 实际磁化衰减一半时的频率展宽

直接让同一读数决定物理时钟。写 $Y_R=X_R(\varphi)$，$\ell_R(t)=1-\langle Y_R,P_tY_R\rangle$，令 $T_R$ 由 $\ell_R(T_R)=1/2$ 确定。单点热浴遍历及自谱表示保证该时间唯一且有限。设 $p_*=\liminf_{n\to\infty}[-\log G(ne_1)]/\log n>1$，固定 $0<\gamma<p_*-1$。在一串确定的二进尺度上，存在常数 $c,C,t_0>0$，使所有充分大的入选 $R$ 满足

$$
 \ell_R(tT_R)\ \ge\ c\,t^{\,2/(2+\gamma)}
 \quad\left(\frac{C}{\chi_R R^\gamma}\le t\le t_0\right),\qquad
 \langle Y_R,P_{2T_R}Y_R\rangle-\tfrac14\ \ge\ c .                 \tag{4a}
$$

这个时钟上读数已实际失去一半的自相关，$T_R/R^2$ 可以无界。估计不要求任何联合时空标度假设。

首先，同一**物理时间**上，小块的自相关损失对大块有下界。记 $w_r(z)=r^{-3}\sum_x\varphi(x/r)\varphi((x+z)/r)$，则 $0\le w_r\le C_\varphi$，支撑于 $|z|_\infty\le C_\varphi r$；在 $|z|_\infty\le c_\varphi R$ 时 $w_R(z)\ge c'_\varphi$，因为 $\varphi$ 在一座小立方体上有正下界。利用 $\ell_R(t)=(R^3/V_R)\sum_z w_R(z)L_t(z)$、$L_t(z)\ge0$ 及 $V_r/r^3\asymp_\varphi\chi_r$，对 $r_0\le r\le c_0 R$、全部 $u\ge0$ 有

$$
 \ell_R(u)\ \ge\ c_1\,\frac{\chi_r}{\chi_R}\,\ell_r(u).             \tag{4b}
$$

其次，$\chi_R\gtrsim R^{4/3}$ 使 $\chi_R/R$ 的二进前缀最大记录无界。在任一这样的 $R$，对 $r_0\le r\le R$ 有 $\chi_r/\chi_R\le C r/R$，先对二进 $r$ 用记录再用单调性插值。在 (2) 取 $t=c_2R^2$，选择充分小的固定 $c_2$，即得 $\ell_R(t)<1/2$，故 $T_R\ge c_2R^2$。另一方面，对 $p<p_*$，MMS 及 $p_*$ 定义给 $G(z)\le C_p(1+|z|_\infty)^{-p}$，从而 $p<3$ 时 $\chi_R\le C_p R^{3-p}$。已用的 $\chi_R\gtrsim R^{4/3}$ 遂给 $p_*\le5/3$。取 $1+\gamma<p<p_*$，则 $T_R/(\chi_R R^\gamma)$ 在二进尺度上无界。以这**后一数量的前缀最大记录**为 (4a) 的尺度集合。它们由普通两点函数和真实平稳热浴确定。[临界易感率的下界](tilted-heat.md) · [滑动红外和轴向比较](coulomb-rate.md) · [无限体积热浴的遍历性](filtered-force.md)

在后一记录上令 $r_j=2^{-j}R$，$q_j=\chi_{r_j}/\chi_R$，$s_j=2^{-\gamma j}q_j$，限于 $r_j\ge r_0$。记录给 $T_{r_j}\le T_Rs_j$。从固定的 $j_0$ 开始使 $2^{-j_0}\le c_0$，由 (4b) 得 $\ell_R(T_Rs_j)\ge c_1q_j/2$。滑动红外界 $\chi_L/L^2\le C\chi_r/r^2$（$r\le L$）给 $q_j\ge c\,2^{-2j}$ 及 $q_j/q_{j-1}\ge c'>0$。故

$$
 c'2^{-\gamma}s_{j-1}\le s_j\le2^{-\gamma}s_{j-1},\qquad
 q_j\ge c''s_j^{\,2/(2+\gamma)} .
$$

首个 $s_{j_0}$ 有固定正下界，末个 $s_j$ 至多 $C/(\chi_RR^\gamma)$。对任一中间 $t$，取 $s_j\le t<s_{j-1}$，以 $\ell_R$ 的单调性得 (4a) 第一式。全程只做单调的跨尺度两点比较。

在 $Y_R$ 的归一化自谱概率中写 $V=e^{-T_R H}$ 的谱值，则 $EV=1/2$，$\ell_R(tT_R)=E(1-V^t)$。在 $V\ge1/4$ 上 $1-V^t\le t\log4$，所以 $\ell_R(tT_R)\le t\log4+16\operatorname{Var}V$。选充分小的**固定** $t$，(4a) 第一式即给第二式。等价地，知道时间零的全体微观自旋后，真实未来的磁化预测满足

$$
 \big\|P_{T_R}Y_R-\tfrac12Y_R\big\|_2^2
       =\langle Y_R,P_{2T_R}Y_R\rangle-\tfrac14\ \ge\ c.             \tag{4c}
$$

其中 $\tfrac12Y_R$ 正是仅用当前这枚磁化的最佳线性回归。任一沿记录收敛的 $V$ 谱极限写作 $e^{-E}$，以 $\pi$ 记 $E$ 的概率律，容许 $E=\infty$。由 (4a) 在 $t=1/L$ 处的界，可知每个大 $L$ 都有 $\int\min(E,L)\pi(dE)\ge c L^{\gamma/(2+\gamma)}$。这次无限一阶矩保存在**极限概率律本身**。在这些半衰时间上，任何令该光滑磁化具有有限 Dirichlet 能量的可逆 OU 候选，都会给 $\ell(t)\le Ct$，与 (4a) 冲突。这包括由空间温和的加性高斯白时噪声驱动的平稳可逆 OU，因其在同一测试上的一阶能量为噪声方差率的一半。若只用 (4c)，仍容许其它同时刻的空间读数解释额外预测。

还能将这一无限能量限制在**任意预先给定的小空间动量球**。在 (4b) 的左侧换用任何固定非零非负 Schwartz 函数 $f$，仍以原 $V_R$ 归一。大探针只需有一处正平台，小探针保持原来的紧支撑 $\varphi$，故 (4b) 对 $\langle X_R(f),(I-P_u)X_R(f)\rangle$ 给同一右侧乘固定 $c_f>0$。后续选尺度及半衰时刻全不改变，(4a) 第一式也传给 $f$。给定 $\delta>0$，取非零光滑 Fourier 函数 $b$ 紧支撑于 $B(0,\delta/3)$，令 $f=|\mathcal F^{-1}b|^2$，则 $f$ 非负且为 Schwartz 函数，$\widehat f$ 支撑于 $B(0,\delta)$。因此在 (7) 的联合空间动量与物理频率极限中，每个这样的球内都有无限一阶频率矩。若一个非冻结候选具有确定的有限时间弛豫率 $\lambda(k)$，其对静态谱测度的积分在**任何**原点邻域都必须发散；特别排除原点附近具有局部有界弛豫率的候选。$p_*=1$ 时，由现有二点输入尚得不到产生 (4a) 的严格幂次记录。

## 真实时间传播对标量高斯 Markov 过程的限制

改取物理时钟 $h_R\le KR^2$。在一个协方差收敛子列上，对所有正有理 $t$ 进一步选取两时刻协方差极限，记其空间卷积核为 $C_t$，同刻核为 $C$。用 $\widehat f(k)=\int e^{-ik\cdot x}f(x)\,dx$。以下先写 $\widehat C=\rho(k)\,dk$ 的情形，容许任意局部可积谱密度，包括一般的质量混合谱。证明直接使用物理更新造成的空间响应，亦能处理附加的奇异空间谱。

记 $N_t=C-C_t$。它是空间上的非负测度，随 $t$ 递增，且 $N_t\le C$，因为在格点上可取 $b_R^2R^3\sum_z L_{h_Rt}(z)\delta_{z/R}$ 的模糊极限。对两枚光滑源的格点卷积作黎曼和，固定紧集上原协方差测度的质量有界，故所得核与上述磁化配对一致。对每个 $\delta>0$ 有

$$
 N_t(\mathbb R^3)<\infty,\qquad
 N_t(\{|x|>\delta\})\le C_{\delta,K}\exp(-c_{\delta,K}/t),
 \qquad 0<t\le1.                                                     \tag{5}
$$

事实上，对支撑相距 $d>0$ 的两枚紧支撑源，原逐点热浴传播界的第一项是 $R$ 的多项式乘 $e^{-c dR}$，取极限后第二项至多为两处方差范数乘 $4e^{-c d^2/(Kt)}$。取一枚非负小球内的光滑源，其自卷积（含反射）在原点附近有正下界。平移第二枚源，以上界逐块覆盖 $\{|x|>\delta\}$，小块的边长与源直径均取为 $\delta$ 的足够小固定倍数。平移不改变方差上界，对小块求和时 Gaussian 尾可和，得到 (5)。原点附近由 $N_t\le C$ 控制。若 $h_R=o(R^2)$，两个分开源的误差对每个固定 $t$ 均趋零，故 $N_t$ 完全集中于原点。特别地，任一没有空间接触原子的静态子极限，在所有这种时钟上均保留原磁化的每个固定时刻读数。[原热浴的传播界 (1)](low-frequency-response.md)

设两时刻响应在当前标量场的线性闭包上构成半群，即 $\widehat C_t(k)=\rho(k)e^{-t\lambda(k)}$，$0\le\lambda(k)\le\infty$。这里 $\lambda=0$ 表示该动量冻结，$\lambda=\infty$ 表示任一正时差均已失相关。任何平稳、可逆、联合高斯且给定当前整张标量场即具有 Markov 性的过程都满足此假设。确实，相对于当前场的高斯预测是线性投影，与全部空间平移交换。在其标量第一混沌的 Fourier 表示中该投影的时间转移为乘子。Markov 性给乘法半群律，正自伴性、收缩性及时间单调性给上述指数。

若观测随时间发生变化，且 $\rho$ 不是常数，则存在 $\zeta>0$、$a,b\ge0$，使

$$
 \rho(k)^{-1}=a+b|k|^2,\qquad
 \widehat C_t(k)=\rho(k)e^{-\zeta t(a+b|k|^2)} .                     \tag{6}
$$

先处理可能的瞬时丢失。$N_{0+}$ 存在，由 (5) 形如 $c\delta_0$。它的 Fourier 密度是 $\rho\,\mathbf1_{\{\lambda=\infty\}}$，由对 Schwartz 源的支配收敛及原协方差上界得到。若 $c>0$，必有 $\lambda=\infty$ 几乎处处及 $\rho=c$ 几乎处处，和非白的静态协方差矛盾。故 $\lambda$ 在 $\rho\,dk$ 下有限几乎处处。对均方连续的候选，此步直接由连续性给出。

令 $n_t=N_t(\mathbb R^3)$。在所有有理时间共用的满 Lebesgue 测度集，选一点 $k_*$ 使 $0<\rho(k_*),\lambda(k_*)<\infty$，这由确有时间变化保证。则 $n_t\ge|\widehat N_t(k_*)|\gtrsim t$。对称性及 (5) 在任何固定紧动量集上给

$$
 0\le 1-\widehat N_t(k)/n_t
 \le |k|^2\delta^2/2+2N_t(\{|x|>\delta\})/n_t .
$$

先令 $t\downarrow0$ 再令 $\delta\downarrow0$，得 $\widehat N_t/n_t\to1$。在 $k_*$ 处读出 $n_t/t\to\zeta=\rho(k_*)\lambda(k_*)>0$。任一正测度的 $\rho=0$ 集合都会与 $\widehat N_t/t\to\zeta$ 冲突，故 $\rho>0$ 几乎处处，随后对几乎每个固定 $k$ 得 $\rho(k)\lambda(k)=\zeta$。因此有效噪声强度的空间常数性已由真实热浴的正性及传播范围推出。

空间二次矩可进一步识别 $\lambda$ 的阶数。记 $g_t(v)=\int_0^t e^{-sv}\,ds$，则 $\widehat N_t(k)=\zeta g_t(\lambda(k))$ 几乎处处。对固定动量紧集，取小的有理 $t$，使 $\widehat N_t/n_t$ 全集上都大于 $1/2$。有限测度的 Fourier 变换连续，并且 $\widehat N_t\le\zeta t$。$g_t$ 将 $[0,\infty)$ 连续严格单调地映至 $(0,t]$，故反解给出 $\lambda$ 在这个紧集上的连续版本。用嵌套球作紧集，各版本由几乎处处一致在球内相容。因此全空间都有同一个连续 $\lambda$，且 $\widehat N_t(0)=\zeta g_t(\lambda(0))$。令 $p_t=N_t/n_t$ 为对称概率测度，得到每个 $k$ 的极限

$$
 \lim_{t\downarrow0}\frac1t\int[1-\cos(k\cdot x)]p_t(dx)
       =\frac{\lambda(k)-\lambda(0)}2 .
$$

这里在有理 $t\downarrow0$ 展开 $g_t(\lambda(k))/g_t(\lambda(0))$ 即可。取 $k$ 为三个单位坐标，$1-\cos x_j\ge c x_j^2$ 于 $|x|\le1$，故 $Q_t=t^{-1}\int_{|x|\le1}xx^\mathsf T p_t(dx)$ 有界。取收敛子列，极限为 $Q\succeq0$。由 (5) 及 $n_t\sim\zeta t$，对每个 $\delta>0$ 有 $p_t(|x|>\delta)/t\to0$。在 $|x|\le\delta\le1$ 内将 $1-\cos(k\cdot x)$ 展开至二阶，除以 $t$ 后误差至多 $C_k\delta^2\operatorname{tr}Q_t$。先取子列极限再令 $\delta\downarrow0$，即得 $\lambda(k)=\lambda(0)+k^\mathsf T Qk$。立方对称性使 $Q$ 为标量矩阵，且 $\rho\lambda=\zeta$，证明 (6)。若同刻协方差本身为常数密度且时间均方连续，相同推导给 $b=0$ 的空间白噪声情形。

若静态空间谱另有奇异部分 $\Sigma_s$，对任一 $t>0$，有限实空间测度 $N_t$ 的 Fourier 变换有连续密度。因此在单谱假设下，$(1-e^{-t\lambda})\Sigma_s=0$，所有这类奇异分量均被冻结。式 (6) 识别全部有运动且时间连续的扇区。对于有普通谱密度的广义自由场，(6) 识别整个静态协方差。

## 超过扩散时钟时的齐次动力候选

单独考察一个更强的标度假设。设原格两时刻子极限的谱为 $\widehat C(k)=c|k|^{-\alpha}$、$\widehat C_t(k)=c|k|^{-\alpha}r(t|k|^z)$，$0<\alpha<2$、$z>0$，其中 $r(0)=1$。$z$ 为动力标度指数。物理时钟可以比 $R^2$ 长。$r$ 在正时间是非负谱测度的 Laplace 变换，这是原热浴自伴半群与平移的联合谱性质。令 $u(s)=1-r(s)$。只要候选在 $t=1$ 确有时间变化，就有

$$
 u(s)\ \ge\ c_1 s^{\alpha/z}\quad(0<s\le s_0).                      \tag{6a}
$$

只用原热浴在格点上的 $L_{h_R}(x)\ge0$ 可知 $N_1=C-C_1$ 是非零正测度，$N_1\le C$。取空间 Gaussian 测试 $g_L(x)=\exp[-|x|^2/(2L^2)]$，$L\to\infty$ 时其 $N_1$ 积分下限严格为正。Fourier 变换给

$$
 \int g_L\,dN_1
 =c'\, L^\alpha \int_{\mathbb R^3}e^{-|q|^2/2}|q|^{-\alpha}
                          u(L^{-z}|q|^z)\,dq
 \le C L^\alpha u(L^{-z}).
$$

最后一步对每个能量 $E$ 使用 $1-e^{-a s E}\le \max(1,a)(1-e^{-sE})$，再积分。$\alpha<3$ 保证动量原点可积。故 (6a) 对所有充分小的 $s$ 成立。在 $z>\alpha$ 时，记 $\pi$ 为单位动量的弛豫能量分布，$r(s)=\int e^{-sE}\pi(dE)$，则对大 $L$ 有 $\int\min(E,L)\pi(dE)\ge L u(1/L)\ge c L^{1-\alpha/z}$。若候选均方时间连续，$\pi$ 是有限能量上的概率，但其一阶矩发散。候选若还以当前标量场为状态，联合高斯及 Markov 性会给 $r(s)=e^{-Ds}$，$\pi$ 为单点，与 (6a) 矛盾。

若物理时钟满足 $h_R=R^{z+o(1)}$ 且 $z\le\alpha<2$，则 $h_R=o(R^2)$。该齐次谱的实空间 Riesz 核在原点没有接触原子，由 (5) 后的结论，场在每个固定时间保持静止。因此在这样的所有有限幂次时钟上，各向同性分数阶静态谱、同一 $z$ 的动力齐次性、均方时间连续和非冻结的标量 Gaussian Markov 性不能同时成立。这里的动力齐次性是明列的候选假设；仅有一个静态分数阶协方差子极限，并未建立它。在只具有立方对称、响应形如 $r_\omega(t|k|^z)$ 的候选中，同一推导作用于球面平均 $\int_{\mathbb S^2}[1-r_\omega(s)]\,d\omega$。当 $z>\alpha$，它将排除球面平均弛豫率有限的单谱候选。

## 完整时刻自旋的额外预测

上述分类可以直接检测原热浴在时间零切片中保留的信息。更一般的两时刻子极限有 $\widehat C_t(k)=\rho(k)r_t(k)$，其中

$$
 r_t(k)=\int_{[0,1]} v^t\,\pi_k(dv),\qquad
 \Delta_f(t)=\int |\widehat f(k)|^2\rho(k)
       [r_{2t}(k)-r_t(k)^2]\,\frac{dk}{(2\pi)^3}\ge0 .               \tag{7}
$$

此处无需多时刻联合高斯假设。可将联合谱构造在与格点平移交换的真实算子 $e^{-h_R H}$ 上，以单个原自旋给联合谱测度，把动量放大 $R$，把算子的谱值 $v$ 保留在紧集 $[0,1]$。缩放谱的空间边际正是静态谱，按外盒或紧动量窗取弱极限，再对边际 $\rho\,dk/(2\pi)^3$ 作条件分解。具体缩放在原格子动量基本域内将其推到 $Rk$ 并乘 $b_R^2R^6$。紧动量支撑的光滑 Fourier 测试在格点的求和由 Poisson 求和精确识别（充分大 $R$ 时基本域内没有第二个频带拷贝）。一般 Schwartz 测试先截断 Fourier 尾，再用静态方差的 Schwartz 半范数界及 $L^2$ 收缩传递。正时间的乘子 $v^t$ 在紧区间两端连续，$t=0$ 另取恒等算子。[原场的统一 Schwartz 方差界 FI4](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

若静态协方差有处处几乎为正的密度，且 $1/\rho$ 不是式 (6) 的仿射函数，那么任一在这个时钟上确有时间变化的子极限都有 $\Delta_\varphi(1)>0$。否则因非零紧支撑光滑 $\varphi$ 的 Fourier 变换为实变量上的非零解析函数，其零集为 Lebesgue 零测，(7) 将迫使 $\pi_k$ 几乎处处为单点，继而由 (5)–(6) 导致矛盾。上述结论也排除了仅有瞬时变化的单谱情形。在该子极限上任意固定 $t>0$ 的 $\Delta_\varphi(t)$ 都为正，因为 $v\mapsto v^t$ 严格递增。例如有真正质量混合的广义自由协方差或 $\rho(k)=c|k|^{-\alpha}$、$0<\alpha<2$ 的候选，若在 $O(R^2)$ 时钟已运动，必产生这种额外预测。

现在保留真实时间零的**全部微观自旋**。令 $Q_R=P_{h_Rt}X_R(f)$ 是给定它们的未来预测。由可逆性与 Markov 性，它的均方等于真实过去及未来两读数的协方差 $\langle X_R(f),P_{2h_Rt}X_R(f)\rangle$。对任何预先固定的光滑现在时读数 $X_R(g)$，展开平方并在选定子列取极限可得

$$
 \lim_R E|Q_R-X_R(g)|^2
 =\Delta_f(t)+\int\rho(k)\,|\widehat g(k)-r_t(k)\widehat f(k)|^2
                       \frac{dk}{(2\pi)^3}\ \ge\Delta_f(t).          \tag{8}
$$

若多个时刻的记录还联合高斯收敛，(8) 的同一下界对任意固定有限组宏观现在时读数的有界连续预测函数也成立。平方展开中的一次交叉项等于真实未来读数与该预测函数的交叉项，静态矩界准许取极限。对高斯当前场的全部观测作正交预测就是 (8) 的 Fourier 线性投影。因此在一个发生弛豫且协方差非自由的高斯候选上，原切片能提供固定正量的额外预测。这个定量结论的常数随所选动力子极限而定。仅知道单个时刻高斯时，(8) 仍成立，对应的非线性预测尚待控制。

## 给实际时间零的自旋作随机观测

还可由真实热浴识别 $r_t$ 自身的空间符号。设静态场子极限高斯，$C$ 在空间原点没有接触原子，且 $\rho>0$ 几乎处处。对任一物理时钟 $h_R$ 及其两时刻协方差子极限，$r_t(k)$ 在每个固定 $t>0$ 都是空间上一个有限非负测度的 Fourier 变换。这里没有对未来时刻与初态的联合律作高斯假设。

固定非负光滑紧支撑源 $f,g$ 和有界立方体 $D$。在时间零以概率 $p=1-e^{-s b_R^2R^3}$ 独立报告 $D_R$ 中每个实际自旋，$s>0$ 固定，报告记录为 $Z$。记 $U=X_R(f)(\sigma_0)$、$V=X_R(g)(\sigma_{h_Rt})$。给定全部报告，剩余初态是带固定边界自旋的铁磁 Ising 律；未来均值 $P_{h_Rt}X_R(g)$ 是初态自旋的递增函数。所以

$$
 E[UV]-E[E(U\mid Z)V]=E\operatorname{Cov}(U,V\mid Z)\ \ge0 .        \tag{9}
$$

本单元的单时刻弱钉估计使 $E(U\mid Z)$ 在 $L^2$ 中趋近于最佳确定系数的报告线性预测。它适用于任一固定有界查询窗。具体地，该估计中的 $B_R$ 在 $|y-z|\le\delta R$ 的部分由 $C\,\chi_{\lceil\delta R\rceil}/\chi_R$ 上盖，无接触使其有序极限为零；远区由固定正包络的归一化四点缺口乘 $C_\delta$ 控制。静态高斯及矩收敛使其消失。然后对固定 $s$ 应用该估计 (9)。在本稿 (9) 中只需替换初时刻这一项，因为 $E(V^2)$ 一致有界。[实际单时刻后验、线性基准及一般窗估计 (2)、(3)、(9)](shell-strength.md)

为说明极限次序，记 $a_R=b_R^2R^3$，$G_{DD}$ 为原格窗口协方差。将该报告线性预测只对独立掩码取平均，得到 $b_R\sum_{i\in D_R} h_R^D(i)\sigma_i$，其中

$$
 h_R^D=\tau_R(I+\tau_R a_RG_{DD})^{-1}
                     (a_R G f(\cdot/R))\big|_{D_R},\qquad
 \tau_R=\frac{p}{(1-p)a_R}\to s.
$$

记 $C_D$ 为对窗内函数先延零、再与 $C$ 卷积并限制至 $D$ 的算子。上式在格胞常值嵌入下 $L^2(D)$ 收敛到 $h^D=s(I+s C_D)^{-1}(C*f)|_D$。事实上固定窗内 $a_RG_{DD}$ 的行和有界；对光滑源，空间协方差测度的模糊收敛在其紧的平移测试族上一致。于是先对光滑源再用算子范数上界逼近一般 $L^2$ 输入，得到强算子收敛及其正预解式收敛。边界层的格胞指示函数强收敛于窗口指示函数。任一系数的 $L^2(D)$ 逼近在原格磁化的均方范数中也成立，由同一行和界控制。掩码独立于整条热浴轨迹，因此 (9) 在极限成为 $C_t(f,g)-C_t(\mathbf1_D h^D,g)\ge0$。

在 Hilbert 空间 $L^2(\rho\,dk/(2\pi)^3)\oplus L^2(dk/(2\pi)^3)$ 中，$\mathbf1_D h^D$ 对应 $(\widehat f,0)$ 投影到由 $(\widehat h,s^{-1/2}\widehat h)$、$\operatorname{supp}h\subset D$ 张成的闭空间后的第一分量（取 Fourier 表示）。确实，正交预测的正规方程正是 $(s^{-1}+C_D)h^D=(C*f)|_D$。让立方体耗尽全空间，递增闭子空间的投影强收敛。全空间的测试在 $L^2((\rho+s^{-1})dk)$ 中稠密：先在频域对局部有限的多项式增长测度作光滑紧支撑逼近，再将逆 Fourier Schwartz 函数在物理空间光滑截断。全空间正规方程因此给第一分量 $\widehat f\,s\rho/(1+s\rho)$。两时刻配对由 Cauchy–Schwarz 受静态 Hilbert 范数控制，故极限不等式对全部非负 $f,g$ 给出 Fourier 乘子 $r_t\rho/(1+s\rho)$ 的实空间卷积为正。乘 $s$ 再令 $s\to\infty$，由 $0\le r_t\le1$ 及支配收敛，得到 $r_t$ 的逆 Fourier 分布为正测度。其总质量至多一，以 $e^{-|x|^2/(2L^2)}\uparrow1$ 测试并用 $|r_t|\le1$ 即得。因而 $r_t$ 有连续版本，且若 $C_t$ 不全为零就有 $r_t(0)>0$。整个推导只对时间零的原自旋施加观测。

应用到 (4a) 的任一静态高斯、无接触且有上述正谱密度的半衰子列。由于 $\langle Y_R,P_{T_R}Y_R\rangle=1/2$，$r_1(0)>0$，并在某个低动量球内 $r_1\ge c_*>0$。若 (7) 的 $\pi_k$ 在其中一个更小的原点邻域几乎处处为单点，该球内的弛豫能量 $-\log r_1(k)$ 就一致有界，与 (4a) 在该球的无限一阶矩矛盾。于是**每个**足够小的原点邻域都有正测度的一批动量具有真实的时间谱宽，$\Delta_\varphi(1)>0$，(8) 的额外预测即适用于全部固定宏观线性读数。若多时刻还联合高斯，在整张当前宏观场上条件化后依旧有额外预测。这排除该半衰子列上一切非冻结的联合高斯 Markov 极限，包括事先并未限制漂移在动量原点附近增长的模型。无接触或更一般的单时刻弱钉后验线性化，是这最后一步独立于 (4a) 的前提。

这些结果给出的是原模型在各物理时钟上可分辨的结论。较慢的 $h_R/R^2\to\infty$ 尚无 (5) 所需的传播界，(6a) 使用额外的动力齐次性。在半衰记录上，用实际钉排除标量 Markov 闭合需要相应的静态后验线性化。即使获得非 Markov 的多时刻记录，单个时刻的物理磁化仍可具有高斯边际。题面的无条件四阶缺口仍待证明。
