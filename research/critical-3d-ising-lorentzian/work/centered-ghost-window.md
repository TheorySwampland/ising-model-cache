# 正场能否在一个临界块磁化均值内压低方差

记 $s_R=\sum_{|x|_\infty\le R}G_c(x)$，$B_R=\sum_{|x|_\infty\le R}G_c(x)^2$，$d_R=\sqrt{R^3B_R}$，$v_R=\sqrt{s_R/R^3}$，$A_R=s_R/R^{3/2}$。取原无量纲均匀场 $h$，设 $m(t,h)$ 和 $\chi(t,h)=\partial_hm(t,h)$ 分别为 $\beta=\beta_c-t$ 的磁化和截断磁化率。一个 $R$ 块的平均自旋在真实零场中的标准差与 $v_R$ 可比。

在 $td_R=O(1)$ 的齐次降温窗中，若沿某列的临界原磁场为高斯，则给原模型加上任意非负场，只要各个固定正探针的归一化均值有界，**减去均值后的所有固定磁化探针仍有完全相同的高斯极限**。允许场分布在观测区域外或整格，场强也可以通过真实磁化调节。反向，式 (1) 将正场中实际块方差的下降转为未加场临界块的定量负四点。

温度窗与真实亚临界 $h_{1/2}(t)$ 的质量半径分开。写 $\chi_0=\chi(t,0)$，由 $s_R\le C d_R$ 和 $t\chi_0\to\infty$，沿每列 $t>0$、$t d_R=O(1)$ 均有 $\chi_0/s_R\to\infty$。在任意固定 $K$，$Q_{KR}$ 的冷侧权和至多为 $s_{KR}\le C_K s_R$。因此拿到 $0.9\chi_0$ 的半径 $\ell(t)$ 满足 $\ell(t)/R\to\infty$。在旧的半响应四点式中将 $\ell(t)$ 换为这里的 $R$ 会漏掉几乎全部零场易感率。下面的判据直接测量加场后落回 $Q_{KR}$ 的端点份额。[齐次热窗，式 (1)、(5)](thermal-operator-weight.md) · [温度轴的严格发散](current-ergodic-intersection.md) · [半响应场强与质量半径，式 (6)](ghost-crossover-scale.md)

## 同一温度下的方差下降

令 $S=\sum f_x\sigma_x$ 为非负权、有限支撑的真实磁化，$V=\operatorname{Var}_{\beta,0}S>0$，$D=-\kappa_{4,\beta,0}(S)$。允许任意非负背景场 $\mathbf H$，记 $\mu=E_{\beta,\mathbf H} S$、$V_{\mathbf H}=\operatorname{Var}_{\beta,\mathbf H} S$。则有

$$
  \left(1-\frac{V_{\mathbf H}}V\right)^3
   \ \le\ \frac94\,\frac{D}{V^2}\,\frac{\mu^2}{V}.                    \tag{1}
$$

在有限铁磁图上，写 $Y=S/\sqrt V$。零场实轴响应的 Lee–Yang 三次下界积分后给 $\log E_0 e^{uY}\ge u^2/2-u^4D/(24V^2)$。FKG 与 $S$ 的系数非负给 $E_{\mathbf H}e^{uY}\ge E_0e^{uY}$，$u\ge0$。在真实背景场上沿 $+uY$ 再施场，GHS 使方差沿途不增，因此

$$
 \frac{u^2}{2}-\frac{u^4D}{24V^2}
 \ \le\ \log E_{\mathbf H} e^{uY}
 \ \le\ u\,\frac{\mu}{\sqrt V}+\frac{u^2}2\frac{V_{\mathbf H}}V .
$$

当 $\delta=1-V_{\mathbf H}/V>0$ 时，取 $u=3\mu/(\sqrt V\,\delta)$。如 $\mu=0$，原不等式在 $u\downarrow0$ 已给 $\delta=0$。有限源可先作自由耗尽，再以单调极限加入无穷范围正场，固定处的矩由有界收敛传递。式 (1) 也适用于由非负场升为正无穷得到的正钉。[混合实场三次下界，MR3](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) · [Griffiths–Hurst–Sherman](https://doi.org/10.1063/1.1665211)

在 $t d_R=O(1)$，固定非负非零光滑块的 $V/V_c\to1$，$V_c$ 是该块在精确临界的方差。零场四点的铁磁耦合单调亦给 $D_c\ge D$。因此当 $\mu/\sqrt V\le K$、$\delta\ge\delta_0>0$ 时，临界同一块的 $D_c/V_c^2$ 下极限至少 $4\delta_0^3/(9K^2)$。这些块与题面原规范用固定倍数的相互方差比较即可相连。[齐次窗及方差比较](thermal-operator-weight.md) · [原格零场四点核的耦合单调性](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/local-magnetic-response.md#the-fourth-only-coupling-sign-and-its-source-boundary)

## 背景场中的完整中心化极限

沿给定临界高斯子列，取一组有限非负测试 $f_i$，置 $X_i=\Psi_R(f_i)$。假设各 $E_{\beta_R,\mathbf H_R}X_i$ 有界。对任意固定非负线性组合 $Y=\sum u_i X_i$，其零场方差有界且与临界值趋同，临界四阶缺口趋零。方差极限为正时，可在 $\mathbf H_R+sY$ 中使用 (1)。对任意固定 $S_0<\infty$，GHS 给 $E_{\mathbf H_R+sY}Y\le E_{\mathbf H_R}Y+s\operatorname{Var}_{\beta_R,0}Y$，$0\le s\le S_0$，所以

$$
 \sup_{0\le s\le S_0}
 \big|\operatorname{Var}_{\mathbf H_R+sY}Y-\operatorname{Var}_{c,0}Y\big|
      \longrightarrow0 .                                                 \tag{2}
$$

方差极限为零时，GHS 直接给 (2)。从零到 $u$ 积分两次，可得对每个固定 $u\ge0$，

$$
 \log E_{\mathbf H_R}\exp\{u(Y-E_{\mathbf H_R}Y)\}
       \longrightarrow \tfrac12 u^2\,\operatorname{Var}_{\rm lim}Y .     \tag{3}
$$

中心化向量由各分量的零场方差上盖而紧。对任意固定正向量及其倍数，正向指数矩在有限区间一致有界，故 (3) 传到任何弱极限。联合 Laplace 变换在开正锥上刻画概率律，可以先在一个严格正向量处作指数倾斜，再用该处邻域的矩母函数唯一性。对有符号光滑测试，先以同一非负光滑包络 $b$ 包住各测试，写作 $b+f$ 和 $b$ 的差。若背景的该包络均值有界，结论随之适用；在下文均匀场 $m(t,h)\le K v_R$ 中，所有固定包络自动满足。高阶矩也可传递。Ding–Song–Sun 在任意实场下的格点协方差上盖，对任意有符号有限源 $Z$ 给 $\log E_{\mathbf H} e^{u(Z-E_{\mathbf H}Z)}\le u^2\operatorname{Var}_{\beta,0}(\sum_x |z_x|\sigma_x)/2$，所以所需固定阶矩一致可积。由此识别出的整个中心化磁化场与原临界子列的高斯场协方差相同。[任意外场的协方差上界，推论 1.3](https://arxiv.org/abs/2107.09243) · [原磁化紧性与矩的适用范围](../input/problem.md)

## 以原磁化调到正场

对每个 $R$ 取 $t_R d_R\le T$。用均匀正场实现 $m(t_R,h_R)=v_R$。因 $v_R\le C R^{-1/2}$、零场磁化为零，固定 $R$ 时这可由实轴连续性与单调性取得；较一般的 $m(t_R,h_R)\le K_0 v_R$ 同样适用。记 $X$ 为按真实截断磁化率抽取的空间端点，即 $\mathbb P(X=x)=G^T_{\beta_c-t_R,h_R}(x)/\chi(t_R,h_R)$。下面给出实际二点与临界四点之间的判据。

设一列 $R_i=2^{n_i}$、$j_i\to\infty$ 满足

$$
   s_{2^kR_i}\ge c_*2^{3k/2}s_{R_i},\qquad 0\le k\le j_i.             \tag{4}
$$

若存在固定 $a\ge1,\ \eta>0$ 使 $\mathbb P(|X|\le aR_i)\ge\eta$ 在一条子列上成立，则同一条子列经**固定**二幂倍数 $L$ 放大后，一个固定非负光滑磁化有正常数四阶缺口。当 $c_*$ 固定时，可取 $L\asymp (a^2/\eta)^{2/3}$，下界为 $c\eta/(K_0^2a^2)$，常数还取决于测试形状及 $c_*$。相同几何判据允许用 $\chi(t_R,h_R)\le K s_R$ 作输入，此时将 $a^2/\eta$ 改作 $\max(1,K)$。

证明中，GHS 和滑动红外给 $G^T_{\beta,h}\le G_c$ 及 $s_{aR}\le C a^2s_R$。因此命中条件意味着 $\chi(t_R,h_R)\le C a^2s_R/\eta$。在尺度 $LR$ 选一个固定光滑非负平台块 $S$。其零场临界方差 $V_c\asymp (LR)^3 s_{LR}$，温差对 $d_{LR}$ 仍有界，故冷侧方差 $V/V_c\to1$。另一方面，$V_{\mathbf H}\le\|\! f(\cdot/(LR))\|_2^2\chi(t_R,h_R)\le C_f(LR)^3a^2s_R/\eta$。按 (4) 取上述足够大的固定 $L$，即可保证 $V_{\mathbf H}\le V/2$。此外

$$
     \frac{\mu^2}{V}
       \le C_f\frac{(LR)^3m(t_R,h_R)^2}{s_{LR}}
       \le C_{f,c_*} K_0^2 L^{3/2}.
$$

代入 (1) 并返回精确临界即得所称下界。只改变尺度序列，测试函数始终固定。实际热力学极限按每个格上尺度先行取得。[滑动红外定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) · [原场的方差比较与子列判据](ghost-crossover-scale.md)

递增的 $A_R$ 不必预设。在实际三维模型中，已有 $B_{2^n}\asymp\sum_{i=0}^n A_{2^i}^2$ 与 $B_R/\log R\to\infty$，所以 $A_{2^n}$ 无界。选 $N_i\to\infty$ 使 $P_i=A_{2^{N_i}}\to\infty$。令 $n_i<N_i$ 为 $A_{2^{n_i}}\le\sqrt{P_i}$ 的最后一个指标。从 $s_{2R}\le C s_R$ 得 $A_{2^{n_i}}\ge c\sqrt{P_i}$。同一单步增长上界给 $j_i=N_i-n_i\to\infty$。在整段 $1\le k\le j_i$ 上，$A_{2^{n_i+k}}>\sqrt{P_i}\ge A_{2^{n_i}}$，故 (4) 以 $c_*=1$ 成立。特别地，**无条件有振幅趋于无穷的记录可供这一判据使用**。[临界平方和与磁化率的历史比较及其发散](marginal-bubble-response.md)

若这些高振幅记录仍没有非高斯聚点，则对其每条满足 (4) 的子列和上述真实均匀场，必有

$$
 \frac{\chi(t_R,h_R)}{s_R}\longrightarrow\infty,\qquad
 \mathbb P(|X|\le aR)\longrightarrow0\quad\text{对任意固定 }a,
 \qquad
 \frac{m(t_R,h_R)^2\chi(t_R,h_R)}{A_R^2}\longrightarrow\infty
           \quad\text{在 }m(t_R,h_R)=v_R\text{ 时}.                     \tag{5}
$$

严格说，(5) 的反设是 (4) 涉及的每个固定二幂放大子列都没有非高斯聚点；若全模型没有非高斯子列，这一反设自动成立。若只知 $R_i$ 自身的高斯收敛，各固定倍数的场也由对原场测试重标度、以及两规范的固定倍数比较传递至高斯聚点。这里可取 $t_R=0$，故 (5) 单用**精确临界真实正场**也能检验。它要求单位块磁化均值下，原正场磁化率的中位半径比 $R$ 大任意固定倍数，且 $m^2\chi$ 比已发散的 $A_R^2$ 还大任意固定倍数。

## 单自旋激发的谱边

在上述均匀场处，用与题面相同的原转移构造，记 $\Delta_\sigma(t,h)$ 为中心化点自旋 $[\sigma_0-m(t,h)]\Omega$ 的谱测度支撑下端，能量仍用格点单位。它也等于 $-\lim_{n\to\infty}n^{-1}\log G^T_{\beta,h}(n e_1)$。若 $\Delta_\sigma(t,h_R)R\ge\lambda>0$，则

$$
          \chi(t,h_R)\le C(1+\lambda^{-3})s_R.                           \tag{6}
$$

确实，取真实中心化向量 $Z$，记与转移交换的横向平移为 $U_y$。对任一 $|x|_\infty=n$，以最大绝对坐标为时间方向，横向分量记为 $y$。由 Cauchy–Schwarz，
$|G^T_{\beta,h}(x)|=|\langle e^{-nH/2}Z,U_y e^{-nH/2}Z\rangle|\le G^T_{\beta,h}(n e_1)$，最后用立方对称。在轴向，正谱给 $G^T_{\beta,h}(n e_1)\le e^{-\Delta_\sigma(n-R)}G^T_{\beta,h}(R e_1)$，$n\ge R$。两式可先固定 $n,R$ 取热力学极限；无限态轴向谱由这些反射正的矩确定。GHS 上盖 $G^T_{\beta,h}(R e_1)\le G_c(R e_1)$，MMS 给 $R^3G_c(R e_1)\le C s_R$。对 $n>R$ 用 $C n^2$ 的壳计数及指数尾求和，内盒的质量也至多 $s_R$，得到 (6)。[原转移及切片热力学极限](sharp-time-trace.md)

所以在 (4) 的高振幅记录上，$\Delta_\sigma(t_R,h_R)R\ge\lambda$ 的一条子列已经足以给固定 $L\asymp\max(1,\lambda^{-2})$ 的临界块以 $c\min(1,\lambda^3)/K_0^2$ 的四阶下界。谱测度可以连续，也允许其下端权重任意小。反之，若这些原磁化聚点均为高斯，(5) 强制 $\Delta_\sigma(t_R,h_R) R\to0$。

已有外场质量下界在固定逆温给 $\Delta_\sigma(0,h)\ge c h$。在这里精确临界 $m(0,h_R)=v_R$ 的场强由临界等温线下界满足 $h_R\le C v_R^3/\log\log(1/v_R)$，而 $v_R\le C R^{-1/2}$。因此已有下界的放缩量 $c R h_R$ 趋零，不能支付上式的固定 $\lambda$。[Fröhlich–Rodríguez，推论 4](https://arxiv.org/pdf/1512.05707) · [原临界逆等温线，式 (5a)–(5b)](ghost-crossover-scale.md)

## 正则变化下的范围

若 $G_c(ne_1)=n^{-p}a(n)$ 正则变化、$1\le p\le3/2$，MMS 与壳求和给 $s_R\asymp R^{3-p}a(R)$，并对每个先固定的二幂 $L$ 有 $\liminf_R s_{LR}/s_R\ge c L^{3-p}$，常数 $c$ 与 $L$ 无关。于是证明 (4)–(5) 所需的逐个固定倍数增长在**全部整数尺度**成立。具体说，无非高斯原场子列会迫使在全部 $R$、$t_R d_R=O(1)$、$m(t_R,h_R)=v_R$ 时，真实正场端点离开每个固定倍数的 $R$。$p=1$ 时原场的 Coulomb 高斯刚性已经给了这一结论的场论前提，允许 $a(R)\to0$ 且轴线和收敛。在 $1<p<3/2$ 时 $A_R^2\asymp R^{3-2p}a(R)^2$，(5) 要求真实 $m^2\chi$ 超越的是正幂磁化率尺度。由另一列固定倍数的磁化长度上界即可在该分支得到非高斯子列。目前没有这样的无条件上界。[正慢变 Coulomb 的齐次热窗与磁场极限](thermal-operator-weight.md) · [临界正场早先的均值与总磁化率界](ghost-crossover-scale.md)

例如，若经典 Coulomb 振幅 $A_c>0$，则 $s_R\asymp R^2$、$v_R\asymp R^{-1/2}$。在精确临界任取实际小 $h$，选择 $R=\lfloor m(0,h)^{-2}\rfloor$，此时 $m(0,h)/v_R$ 有界，所有固定放大子列的零场聚点都为 GFF。由 (5)–(6) 得 $\Delta_\sigma(0,h)/m(0,h)^2\to0$。这个结论覆盖整条临界正实场轴，所用谱是该外场本身的真实单自旋谱。
