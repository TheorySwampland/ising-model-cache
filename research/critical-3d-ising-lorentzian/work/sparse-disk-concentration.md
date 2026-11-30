# 稀疏正钉的集中与同强度圆盘磁场

在三维最近邻 Ising 精确临界无限自由态上，沿原 SQ 尺度取两枚分离的固定宏观圆盘。沿用 $h=q(n_R)$、$F=h^{-1/2}\sum_x\mu_x\sigma_x$、$V=h^{-1/2}\sum_y\pi_y\sigma_y$，两盘权均为概率权。$Y_1,\ldots,Y_n$ 独立服从 $\pi$，$M_Y=E[F\mid\sigma_{Y_1}=\cdots=\sigma_{Y_n}=+]$。所用几何输入为
$$
h\to0,\qquad b:=\max_{y\in\operatorname{supp}\pi}E(F\sigma_y)\le C\sqrt h,\qquad
\sup_{y\in\operatorname{supp}\pi}\sum_z\pi_zG(y-z)\le C h,\qquad c\le E(FV)\le C .
$$
第一盘也有同样的盘内行和界。记 $m_R^+$ 为第一盘各点周围半宽 $\lfloor c_0R\rfloor$ 的正边界盒的中心磁化，其中 $c_0$ 小到盒不碰第二盘。最近邻空间 Markov 性给 $0\le M_Y\le m_R^+/\sqrt h$，而 $m_R^+\to0$ 来自精确临界磁化连续性。[圆盘设定及几何估计](sparse-disk-saturation.md)；[Aizenman–Duminil-Copin–Sidoravicius](https://doi.org/10.1007/s00220-014-2093-y)

置 $a_n=E_Y M_Y$、$t=n\sqrt h$ 及 $r_R(t)=E(Fe^{tV})/E(e^{tV})$。每个整数 $n\ge1$ 都有
$$
\begin{aligned}
 \operatorname{Var}_Y(M_Y)&\le b\,a_n\le C m_R^+,\\
 \mathbb P_Y(M_Y\le(1-\varepsilon)a_n)&\le
       \exp[-\varepsilon^2 a_n/(2b)]\qquad(0<\varepsilon<1), \tag{1}\\
 r_R(c_n t)&\le a_n\le\frac{r_R(t)}{1-(2\sqrt n)^{-1}},
 \qquad c_n=\max\{1/2,(1+Cnh)^{-2}\}. \tag{2}
\end{aligned}
$$
尤其在任意给定的 $t_R=n_R'\sqrt h\to\infty$ 上，$M_Y$ 以固定正概率有界，当且仅当 $r_R(t_R)$ 一致有界。此处样本数记为 $n_R'$ 以与 $h$ 的二点记录半径区别。在 $h^{-1/2}\ll n\ll h^{-1}$ 整个区间，
$$
 M_Y/r_R(n\sqrt h)\longrightarrow1\quad\text{依概率}. \tag{3}
$$
例如普通零场 FK 配置中，同簇样本对的期望已达 $\asymp n^2h\to\infty$。这些碰撞和抽样几何共同造成的远盘响应，与同强度的确定性磁场到相对 $o(1)$ 为止相等。在所有稀密度，即使完全不满足 $nh=o(1)$，随机位置本身也不能在平均响应发散时产生固定正概率的有界响应。

## 有限个正钉的边际增量

在有限自由盒中对任意有限点集 $A$ 写 $m(A)=E[F\mid\sigma_A=+]$。对所有非负外场，FKG 给 $F$ 对每个场的单调性，GHS 给 $\partial_i\partial_jE_{\boldsymbol g}F\le0$。将外场积分并令各正钉场趋于无穷，得 $m$ 单调且次模。因 $m(\varnothing)=0$ 且 $m(\{y\})=E(F\sigma_y)$，给定已钉的任意集，每添一枚样本的增量在 $[0,b]$ 内。[Griffiths–Hurst–Sherman](https://doi.org/10.1063/1.1665211)

对完整表与删去条目 $i$ 的表的响应之差记 $\delta_i$。对每个具体表有 $0\le\delta_i\le b$，且 $\sum_i\delta_i\le M_Y$。后式将每个删除增量与按指标顺序加入同一点的增量逐项比较再望远镜求和即可，重复位置的删除增量为零。用独立于 $Y_i$ 的删点响应作 Efron–Stein 方差张量化的比较量，即得 $\operatorname{Var}M_Y\le E\sum_i\delta_i^2\le b a_n$。$M_Y/b$ 同时满足标准自控制函数的单位坐标差和差和条件，故有 (1) 的指数下尾。[Boucheron–Lugosi–Massart，定义 1 后的下尾界](https://stephane-v-boucheron.fr/publication/mr-2540852/)

## 独立硬钉与确定性外场

先抽样 $N\sim\operatorname{Poi}(\rho)$ 枚，各格点是否被钉相互独立，概率为 $p_y=1-e^{-\lambda_y}$，$\lambda_y=\rho\pi_y$。固定除 $y$ 以外的所有硬钉及非负确定性场。写 $m_y=E\sigma_y$，$K_y=\operatorname{Cov}(H,\sigma_y)$，其中 $H$ 是任意递增函数。$0\le m_y\le1$ 且 $K_y\ge0$。以概率 $p_y$ 给 $y$ 加正钉的平均增量，和在 $y$ 添加磁场 $g$ 的增量分别为
$$
 \frac{p_y K_y}{1+m_y},\qquad
 \frac{\tanh(g)K_y}{1+m_y\tanh(g)} . \tag{4}
$$
第一项在 $g=\lambda_y/2$ 与 $g=\lambda_y$ 对应的第二项之间。对下界用 $\tanh(\lambda_y/2)=p_y/(2-p_y)$、$m_y\le1$，对上界用 $\tanh\lambda_y\ge p_y$。逐个替换独立坐标给整个混合自旋律在 $\boldsymbol\lambda/2$ 与 $\boldsymbol\lambda$ 两个确定性场之间的随机序。全场比较对所有强度成立。此前的相对熵估计则在随尺度受控的时窗中给整个加权记录律的全变差控制。[正钉记录的相对熵](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-poissonization.md)

对本题的 $H=F$，可按原模型盘内的磁化强化下界。逐个把硬钉替换成确定性弱场 $g_z\le\lambda_z$，保留其余坐标上的独立随机钉点。暂时不给当前点 $y$ 加场。$m_y$ 随其他硬钉指标增加，$K_y$ 由 GHS 随它们减少。产品律的正关联和 Jensen 因此给
$$
 E_{\rm pin}\frac{K_y}{1+m_y}
 \ge E_{\rm pin}K_y\, E_{\rm pin}\frac1{1+m_y}
 \ge \frac{E_{\rm pin}K_y}{1+E_{\rm pin}m_y}. \tag{5}
$$
在任意这类混合底态中，按顺序施加所有 $z\ne y$ 的确定性场或硬钉。观测 $\sigma_y$ 时，GHS 使每步的协方差至多为零场 $G(y-z)$。用 (4) 且 $p_z,\tanh g_z\le\lambda_z$，得到
$$
 E_{\rm pin}m_y\le\sum_{z\ne y}\lambda_zG(y-z)\le C\rho h,\qquad
 \lambda_{\max}\le C\rho h .
$$
第二式也由 $G(0)=1$ 和上述盘内行和立得。对每个 $y$，$p_y\ge\lambda_y/(1+\lambda_{\max})$。于是 (5) 乘 $p_y$ 至少为 $g_y E_{\rm pin}K_y$，其中 $g_y=\lambda_y/(1+C\rho h)^2$、常数统一取足。这个量由 (4) 盖住加确定性 $g_y$ 的增量。逐一替换即得
$$
 r_R\big(\rho\sqrt h\max\{1/2,(1+C\rho h)^{-2}\}\big)
 \le E a_N\le r_R(\rho\sqrt h). \tag{6}
$$
每个固定 $R$ 只涉及有限场与钉点。亦可先在实际无限自由态中对全部有限场作重加权，上述 GHS、FKG、次模关系均由自由盒耗尽传到该态。

## 固定样本数和碰撞尺度

用同一串独立样本按序添加，次模性使 $a_{n+1}-a_n$ 非负且随 $n$ 递减。确切地，把台阶写为对一个新的独立落点 $y$ 的边际增量，再用嵌套的既有样本集比较。取 $\rho=n$，$a_0=0$，分段线性延拓与 Jensen 给 $E a_N\le a_n$。又 $a_k\ge a_n\min(1,k/n)$，而 $E(n-N)_+=E|N-n|/2\le\sqrt n/2$。故 $(1-1/(2\sqrt n))a_n\le E a_N$，与 (6) 合即 (2)。

$r_R$ 由 GHS 单调凹且 $r_R(0)=0$。因而 $r_R(c_n t)\ge c_n r_R(t)$。当 $n\to\infty,\ nh\to0$ 时，由 (2) 有 $a_n/r_R(t)=1+O(nh+n^{-1/2})$。$D=-\kappa(F,V,V,V)\le C$ 及 $E(FV)\ge c$ 在 SQ 盘上统一成立，混合 Lee–Yang 下界使 $r_R(t)\ge c'$ 对 $t\ge1$ 成立。(1) 遂给 (3)。更精细地，$r_R(t)\le Ct$ 还给 $|a_n-r_R(t)|\le C(t^2\sqrt h+\sqrt{nh})$，故 $t\to\infty,\ t=o(h^{-1/4})$ 时有绝对误差 $M_Y-r_R(t)\to0$ 依概率。[混合磁源实场下界 MR2](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

令 $J_n$ 为独立于抽样的普通零场 FK 配置中，两枚样本位于同一簇的无序指标对数。每个簇的盘质量记为 $v_C=\sum_{y\in C}\pi_y$。给定配置 $\omega$，任意一对的连通概率为 $Qh$，其中 $Q=\sum_C v_C^2/h=E(V^2\mid\omega)$。由盘内行和、$E(FV)\ge c$ 和 Cauchy–Schwarz 有 $c\le EQ=E(V^2)\le C$。又由 Jensen 及零场 Lebowitz 不等式有 $E Q^2\le EV^4\le3(EV^2)^2$。在固定 $\omega$ 的 $J_n$ 方差中，无共同指标的两对独立；共用一个指标的联合概率为 $\sum_C v_C^3\le(hQ)^{3/2}$。因此 $n\ge2$ 时
$$
 E\left[\left(\frac{J_n}{\binom n2 h}-Q\right)^2\right]
       \le C\left[\frac1{n\sqrt h}+\frac1{n^2 h}\right]. \tag{7}
$$
由 Paley–Zygmund 有 $\mathbb P_\omega(Q\ge2c_1)\ge2c_2$，其中 $c_1,c_2>0$ 固定。$\omega$ 独立于 $Y$，而 (7) 的平方误差趋于零，故当 $n\sqrt h\to\infty$ 时，
$$
 \mathbb P_Y\!\left(\mathbb P_\omega\!\left(J_n\ge c_1\binom n2h\mid Y\right)\ge c_2\right)\longrightarrow1. \tag{8}
$$
只须用 Markov 不等式舍去那些条件误差概率超过 $c_2$ 的样本表。

实际可在 (8) 中只数满足 $|Y_i-Y_j|\ge\eta R$ 的宏观同簇对。令 $Q_\eta$ 为这种单对事件在给定 $\omega$ 后的概率除以 $h$。盘权的逐点界 $C/R^2$ 和原 SQ 切片包络 $G(y-z)\le Ch(R/(1+|y-z|))^{3/2}$ 给
$$
 E(Q-Q_\eta)\le C(\eta+R^{-1})^{1/2}.
$$
固定充分小的 $\eta>0$，则 $E Q_\eta\ge c$、$E Q_\eta^2\le E Q^2\le C$。原方差枚举中每个有共同指标的联合事件只会减小，故 (7) 对截断计数与 $Q_\eta$ 原样成立，再用 Paley–Zygmund 即得所述加强。$nh=o(1)$ 时，每枚样本平均参与的碰撞仅为 $O(nh)$，典型样本表中却以正概率有发散多对处于宏观距离的同簇记录。在这一交叠范围，(3) 仍给出同强度软场的相对等价。式 (7)–(8) 读取未加权普通零场 FK 键。式 (1)–(3) 的 $M_Y$ 已包含全部正钉对磁化所需的重加权。

最后，即使 $nh$ 很大，(2) 仍给 $r_R(t)/2\le a_n\le2r_R(t)$。若一列样本上有 $\mathbb P(M_Y\le C_0)\ge\eta>0$，由 (1) 有 $a_n\le C_0+\sqrt{Cm_R^+/\eta}$，故 $r_R(t)$ 有界。反向由 (1)、(2) 同样得到。原问题在稀疏盘上所需的正四点下界，仍需证明确定性分离盘在一列发散强度处的归一化响应有界，或给出其他原模型四点下界。
