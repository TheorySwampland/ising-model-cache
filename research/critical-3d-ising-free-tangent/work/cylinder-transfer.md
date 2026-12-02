# 有限圆柱上的单自旋谱展宽

取最近邻、零场的 $(\mathbb Z/L\mathbb Z)^2\times\mathbb Z$ Ising 模型，$L\ge3$，各向同性耦合 $\beta>0$ 固定。下文证明，在各横向动量内分别扣除最佳单指数后，每站的平均单步余量有严格正下界，且下界与 $L$ 无关。可直接取 $\beta=\beta_c(\mathbb Z^3)$。这份微观估计的输入是每站两态及六条最近邻键。最后给出四色三磁测试实际能测到的四点量。

## 原自旋的层内非线性

层构型记为 $\eta$，$Z_y$ 乘以 $\eta_y$，$X_y$ 翻转 $\eta_y$。在计数测度的层空间上，时间转移矩阵按真空本征值归一为

$$
 T=\gamma D\exp\!\left(\kappa\sum_yX_y\right)D,\qquad
 D=\exp\!\left(\frac{\beta}{2}\sum_{\langle xy\rangle_{\parallel}}Z_xZ_y\right),
 \qquad\tanh\kappa=e^{-2\beta}.
$$

$T$ 正定且 $\|T\|=1$，$\Omega$ 是逐项严格正的单位 Perron 向量，$T\Omega=\Omega$。无限长圆柱的时间零层分布为 $\pi(\eta)=\Omega(\eta)^2$。记 $v_y=Z_y\Omega$，$F(T)=T+T^{-1}$，$\mathcal L=\operatorname{span}\{v_x\}_x$。这些转移约定及固定步数的局部共轭也见[原单步键恒等式](../../critical-3d-ising-lorentzian/work/one-step-bond.md)。

**命题一。** 存在 $c_0(\beta)>0$，使每个 $L\ge3$、每个 $y$ 满足

$$
 \operatorname{dist}(F(T)v_y,\mathcal L)^2\ \ge\ c_0(\beta). \tag{1}
$$

令 $a=\cosh(2\kappa)$、$b=\sinh(2\kappa)$、$H_y(\eta)=\sum_{x\sim_{\parallel}y}\eta_x$，并以 $\eta^y$ 记翻转后的层。将 $e^{\kappa X_y}Z_y e^{-\kappa X_y}=a Z_y+bX_y Z_y$ 用于 $TZ_yT^{-1}$，再加上 $T^{-1}Z_yT$。除以 $\Omega(\eta)$ 得到精确式

$$
 Q_y(\eta):=\frac{[(F(T)-2a)v_y](\eta)}{\Omega(\eta)}
   =-2b\sinh(\beta H_y(\eta))\frac{\Omega(\eta^y)}{\Omega(\eta)}. \tag{2}
$$

因 $D(\eta)/D(\eta^y)=\exp(\beta\eta_y H_y)$，两项中的翻转矩阵元相减，恰好产生右端的双曲正弦。在 $L^2(\pi)$ 中，每个近似量 $\sum_x c_x\eta_x$ 跨 $\eta_y=-1,+1$ 的差恒为 $2c_y$。泛函 $Q_y$ 的同一差随四邻构型变化。$H_y=0$ 时差为零。$H_y=4$ 时，把其余同层自旋固定，令 $\eta^+,\eta^-$ 分别取 $\eta_y=+1,-1$。即使两枚时间邻居都取负号，$y$ 的总局域场仍至少为 $2\beta$。用原 Gibbs 单站条件律，再平均掉时间邻居，得 $\pi(\eta^+)/\pi(\eta^-)\ge e^{4\beta}$。故

$$
 Q_y(\eta^+)-Q_y(\eta^-)\ \ge\
       4b\sinh(4\beta)\sinh(2\beta)=:B>0 .
$$

设 $\varepsilon=(1+e^{12\beta})^{-1}$。任意较少自旋的条件化亦使每个单站的两个取值各有概率至少 $\varepsilon$。指定四个互异的横向邻居逐个取值，即得 $\pi(H_y=0),\pi(H_y=4)\ge\varepsilon^4$。无论 $2c_y$ 取何实数，上述两个事件中至少一个使翻转差与 $2c_y$ 相距不小于 $B/2$。给定 $y$ 外的同层自旋，二值条件方差为 $p(1-p)$ 乘差的平方，其中 $p(1-p)\ge\varepsilon^2$。因此 $\mathbb E_\pi|Q_y-\sum c_x\eta_x|^2\ge\varepsilon^6 B^2/4$。最佳近似可取实系数，且 $2av_y\in\mathcal L$，得到 (1)。

## 分动量的正向单步余量

记 $N=L^2$，$v_k=N^{-1/2}\sum_y e^{ik\cdot y}v_y$，$S_k(j)=\langle v_k,T^j v_k\rangle$。以 $\nu_k$ 表示 $v_k$ 的概率谱测度，即 $\int\lambda^j\,d\nu_k=S_k(j)/S_k(0)$，并令 $w_k=S_k(0)/N$。每个 $v_k$ 非零，且 $\sum_k w_k=1$。

**命题二。** 存在 $c_1(\beta)>0$ 使每个 $L\ge3$ 满足

$$
 \frac1N\sum_k\left[S_k(2)-\frac{S_k(1)^2}{S_k(0)}\right]
 =\sum_k w_k\,\operatorname{Var}_{\nu_k}(\lambda)
 \ \ge\ c_1(\beta). \tag{3}
$$

动量 $k$ 的 $\mathcal L$ 分量为一维的 $\mathbb C v_k$，$T$ 与横向平移对易。因此对 (1) 按 $y$ 平均并用 Parseval，可得 $\sum_k w_k\operatorname{Var}_{\nu_k}(F(\lambda))\ge c_0(\beta)$。为去掉 $F$ 中的逆转移，先按 $w_k$ 抽 $k$，再条件独立地从 $\nu_k$ 抽 $\lambda,\mu$。对于每个固定正整数 $j$，

$$
 \sum_k w_k \int\lambda^{-2j}\,d\nu_k
 =\|T^{-j}v_y\|^2\le C_{\beta,j}.
$$

事实上 $T^{-j}v_y=(T^{-j} Z_yT^j)\Omega$。每次共轭的单点层和横键层各由相互对易的有界局部因子组成，只需保留碰到该层起始支撑的因子。固定 $j$ 后，所需因子数与每个因子及其逆的范数都独立于截面。对 $0<\lambda,\mu\le1$ 有 $|F(\lambda)-F(\mu)|\le|\lambda-\mu|/(\lambda\mu)$。由 Cauchy–Schwarz，

$$
 2c_0(\beta)
 \le \mathbb E |F(\lambda)-F(\mu)|^2
 \le (\mathbb E|\lambda-\mu|^2)^{1/2}
       (\mathbb E(\lambda\mu)^{-4})^{1/2},
 \qquad
 \mathbb E(\lambda\mu)^{-4}\le\sum_k w_k\int \lambda^{-8}\,d\nu_k .
$$

这里用了 $|\lambda-\mu|\le1$，最后一步为给定 $k$ 的 Cauchy–Schwarz。取 $j=4$，再用 $\mathbb E|\lambda-\mu|^2=2\sum_k w_k\operatorname{Var}_{\nu_k}(\lambda)$ 即得 (3)。特别地，一组 $w_k$ 总权有正下界的动量具有一致的单步展宽。

还可计算 Euclidean 时间阻尼的代价。由 (3) 和上述逆矩，存在仅依赖 $\beta$ 的 $u,\delta,\rho>0$，$u<1$，使 $\mathbb P(|\lambda-\mu|\ge\delta,\lambda\wedge\mu\ge u)\ge\rho$。这是先用有界差的二阶矩选 $\delta$，再以逆矩上盖 $\mathbb P(\lambda\wedge\mu<u)$。对整数 $n\ge0,s\ge1$，有

$$
 \sum_k w_k
 \frac{S_k(2n)S_k(2n+2s)-S_k(2n+s)^2}{S_k(0)^2}
 =\tfrac12\mathbb E[(\lambda\mu)^{2n}(\lambda^s-\mu^s)^2]
 \ \ge\ \tfrac12\rho\delta^2 u^{4n+2s-2}. \tag{4}
$$

取 $s,n$ 随观测尺度增长，这一下界可以指数趋零。式 (3) 对动量的平均也允许全部下界由格距量级的波长给出。在 $|k|\asymp R^{-1}$、$n,s\asymp R$ 处的相对展宽仍待控制。

## 四色三磁态测量的时间差

在四个独立圆柱副本上作正交的带号 Hadamard 旋转 $Y_i=\sum_a H_{ia}\sigma^a$，$H_{ia}=\pm1/2$，每列四元乘积为 $-1/16$。令 $v=Y_1(f)\Omega^{\otimes4}$，$h=Y_2(g_2)Y_3(g_3)Y_4(g_4)\Omega^{\otimes4}$，其中磁源都在时间零面且实值。以下 $T$ 取四副本的张量积。令 $D_j=-\kappa_4(\sigma_j(f),\sigma_0(g_2),\sigma_0(g_3),\sigma_0(g_4))$。由副本独立性及 $H$ 的行正交，四个不同颜色的二阶配对全消失，四阶累积量的系数为 $-1/4$，故 $\langle T^jv,h\rangle=D_j/4$。此展开允许三个测试在同点。[原四色旋转](../../critical-3d-ising-lorentzian/work/traceless-small-box-recursion.md)

令 $S(j)=\langle v,T^jv\rangle$，$\alpha=S(2n+s)/S(2n)$，$P$ 为投影到 $\mathbb C T^nv$。向量 $T^{n+s}v-\alpha T^nv$ 与 $T^nv$ 正交。将它与 $(I-P)h$ 作 Cauchy–Schwarz，准确得到

$$
 |D_{n+s}-\alpha D_n|^2
 \le 16\|(I-P)h\|^2
 \left[S(2n+2s)-\frac{S(2n+s)^2}{S(2n)}\right]. \tag{5}
$$

换成有限组三磁态可用其投影后 Gram 矩阵的伪逆优化同一不等式。要从 (5) 得到单尺度 Binder 缺口平方乘一个正常数，须再证明至少有一组三磁形状使左边的时间差保留原四点的一定份额。

一维零场 Ising 链给出这个额外要求的精确对照。令 $r=\tanh\beta$，则单站自旋是转移本征函数，$S(j)=r^j$。将三个时间零测试都放在同站时 $D_j=2r^j$，故 (5) 左右同时为零，而单站方差归一的 Binder 缺口等于 $2$。即使取四个有序互异时刻 $t_1<t_2<t_3<t_4$，链的马尔可夫性质仍给 $-\kappa_4=2r^{t_4-t_1+t_3-t_2}>0$。这说明从四色投影走向宏观结论时，需要控制四点形状在单指数传播方向之外的分量。圆柱上的 (1)–(4) 提供了原最近邻三维模型的微观谱输入，其中尚无尺度一致的四点下界。
