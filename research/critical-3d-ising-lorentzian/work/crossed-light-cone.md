# 交叉配对对固定磁探针和融合谱的约束

在三维最近邻临界零场 Ising 无限自由态的 SQ 尺度上，允许四枚线性探针各自随尺度重选横向形状，只需支撑在固定紧集、离散宏观 $L^2$ 范数至多为一。四枚实时间波形固定且光滑快降。若这些探针在任一次序测得的四点与同二点 Wick 值之差有正常数上极限，原方差归一化磁化场就有非高斯子列。形状可以带符号、越来越振荡或集中在越来越小的盘中。证明来自原模型三个交叉配对的极小上界。

对两个内部自旋共同选取相对动量，另有一个定量区别。把远端固定非负双磁源对近盘两自旋的负四阶累积量视为正算子 $T_R$，存在几何使其迹有正常数下界。一枚任意选择的秩 $N$ 投影若承载 $\eta$ 份迹，就给固定磁四点缺口至少 $c\eta^2/N$。因此原模型的融合谱要返回固定测试，足以证明其一份正质量可以由有界数目的方向承载。圆盘和时间窗可以预先选好。[两个分离盘的光锥读数](two-band-light-cone.md)

## 原欧氏四点核的强收敛

在 $R^{-1}\mathbb Z^m$ 上用计数测度 $d\mu_{m,R}=R^{-m}\sum_z\delta_{z/R}$。设 $c_R=b_R^2R^6$，对 $x_i=z_i/R$ 写

$$
C_{ij}=c_R\,\mu_c(\sigma_{z_i}\sigma_{z_j}),\qquad
D_R(x_1,x_2,x_3,x_4)=-c_R^2\kappa_4(\sigma_{z_1},\sigma_{z_2},\sigma_{z_3},\sigma_{z_4}).
$$

在固定紧盒 $B\subset\mathbb R^3$ 内，原电流换源和 SQ 包络给

$$
0\le D_R\le 2\min(C_{12}C_{34},C_{13}C_{24},C_{14}C_{23}),\qquad
C_{ij}\le C_B(|x_i-x_j|+R^{-1})^{-3/2}. \tag{1}
$$

换源给每个配对的两条磁腿乘至多一的接通概率。重合端点也满足同一界，例如第一对重合时 $D_R=2C_{13}C_{14}$，其余配对用 GKS。$c_R h_R\asymp 1$ 将 SQ 的二点包络换成 (1) 的规范。[SQ 半径与原方差](ordered-packet-supply.md) · [原四点概率式](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md)

对每个 $1\le q<3$，在 $B^4$ 上有一致界 $\|D_R\|_{L^q(d\mu_{3,R}^{\otimes4})}\le C_{B,q}$。确实，三个配对取几何平均得 $D_R^q\le 2^q\prod_{i<j} C_{ij}^{q/3}$。对每个顶点 $i$ 设 $S_i=\prod_{j\ne i} C_{ij}^{2q/3}$。四枚星图的几何平均恰是右侧的六边乘积。每条星边以 (1) 上盖后只剩 $q$ 次距离奇性，三个叶可以独立求和，$q<3$ 给

$$
\sup_{R,\ x_i\in B}\int_B C_{ij}^{2q/3}\,d\mu_{3,R}(x_j)<\infty .
$$

对 $\prod_i S_i^{1/4}$ 用 Hölder 不等式便得所述界，包括全部重合格点。若支撑分成两组，每组两枚点、组间有固定正距，(1) 中两腿都跨组的配对直接给 $\|D_R\|_\infty\le C$，允许在各组内部重合。

沿任何原欧氏磁化场趋高斯的 SQ 子列，选 $f\in C_c^\infty$ 非负且在 $B$ 上至少为一。正号给

$$
\|D_R\|_{L^1(B^4)}
\le -\kappa_4\big(\Psi_R(f),\Psi_R(f),\Psi_R(f),\Psi_R(f)\big)\longrightarrow0 .
$$

右侧使用原场混合矩收敛。取 $2<q<3$ 插值，得到 $\|D_R\|_{L^2(B^4)}\to0$。更精确地，其上界为 $C_{B,q}\|D_R\|_1^{(q-2)/(2(q-1))}$。两组有正距时指数可取 $1/2$。于是各格尺度上的任意四变量欧氏耦合，只要宏观 $L^2$ 范数一致有界，均在此子列读不到常数级缺口。[原磁场的紧性及混合矩收敛](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

## 可随尺度选择的实时间磁源

固定横向紧盒 $U\subset\mathbb R^2$ 及四个 Schwartz 时间波形 $g_j$，令 $a_{j,R}$ 是 $U$ 内确定性的格函数，$\|a_{j,R}\|_{2,R}^2=R^{-2}\sum_x|a_{j,R}(x/R)|^2\le1$。用题面原转移定义

$$
X_{a,R}=b_RR\sum_x a_R(x/R)Z_x,\qquad
A_{j,R}=\int g_j(t)e^{itRH}X_{a_j,R}e^{-itRH}\,dt .
$$

在先固定 $R$ 耗尽横向体积的次序下，任一高斯 SQ 子列满足

$$
\sup_{\|a_{j,R}\|_{2,R}\le1}
\left|\omega(A_{1,R}A_{2,R}A_{3,R}A_{4,R})
       -\operatorname{Wick}_R(A_{1,R}A_{2,R}A_{3,R}A_{4,R})\right|
\longrightarrow0 . \tag{2}
$$

$\operatorname{Wick}_R$ 取同一原态按给定次序的三个二点乘积。重标号即可得到每个次序、中心化交换子方差或连通双交换子的结论。下面给出把空间形状的上确界送过实时间重建的理由。

在任一时间切片，(1) 的 $3/2$ 次包络在二维可和。Schur 行和界给 $\operatorname{Var} X_{|a|,R}\le C_U\|a\|_{2,R}^2$。对实有符号形状，偶矩的绝对系数由 GKS 上盖为正形状的偶矩，GHS 遂给单位球上一致的次高斯界。复形状可拆为实部和虚部。任一长度 $m$ 的对称时间层标记 $m^{-1}\sum_{k=0}^m h(k/m)X_{a,R}(k)$ 也具同一量级的次高斯矩，由各切片的 $L^p$ 三角不等式即得。固定 $R$ 时，先耗尽有限横截面，在给定格点紧盒上只有有限个二点行和需要控制。

将任一有序四点写成两个双插入向量的 Gram 内积。其能量核形如 $\widehat g_i(e-e')\widehat g_j(e')$。按能量壳 $K$ 截断，$K\le R/m_0$ 时用 $m=\lfloor R/K\rfloor$ 的时间层作 Chebyshev 逼近。所需的 Markov 截尾界仅使用上述次高斯尺度、转移的 $L^2$ 收缩和 $L^4$ 多项式界，故对全部 $a_{j,R}$ 一致。$K>R/m_0$ 时用 $\|X_{a,R}\|_{\rm op}\le C_U b_RR^3\le C_U R^{3/2}$，由离散 Cauchy–Schwarz 和方差分母的对角项得到。两个快降时间波形支付所有大能壳。一粒子匹配高斯参考在前两层混沌也有同一尾界。因而在两边先固定能量截止、再将 Chebyshev 次数截于固定 $N$，误差均可一致压小。[快降能量核的逐壳证明](smooth-pulse-transfer.md) · [两次插入的 Markov 截尾及多项式展开](energy-transfer-bridge.md)

留下的紧能核可使用长度 $R$ 的原整数时间层。每个固定次数的 Gram 项都是四枚厚层标记以非负整数个 $R$ 步相隔的欧氏矩。实际值减匹配值，等于一个 $D_R$ 积分，符号由四阶减项和外部系数决定。每槽测试是固定光滑层形状的平移乘 $a_{j,R}$，其三维 $L^2(d\mu_{3,R})$ 范数有共同上界。四槽乘积在 $B^4$ 的 $L^2$ 范数也有共同上界，$B$ 仅随已固定的展开次数改变。上一节的强收敛与 Cauchy–Schwarz 使每项对空间形状一致趋零。固定截止与次数后先取场极限，再去两项逼近误差，得 (2)。

同一论证也能直接返回一枚固定磁探针。给定 $\varepsilon>0$ 和 $2<q<3$，把上述两次截断的总误差压到 $\varepsilon$ 以内，取固定非负光滑 $f_\varepsilon\ge1$ 盖住此时所有欧氏层。记 $d_R(f)=-\kappa_4(\Psi_R(f),\Psi_R(f),\Psi_R(f),\Psi_R(f))$。截断系数的绝对和有只依截止与次数的上界，故在充分大的 SQ 尺度有

$$
\sup_{\|a_{j,R}\|_{2,R}\le1}|\omega(A_{1,R}A_{2,R}A_{3,R}A_{4,R})-\operatorname{Wick}_R|
\le \varepsilon+C_{\varepsilon,q}\,d_R(f_\varepsilon)^{(q-2)/(2(q-1))}. \tag{2a}
$$

两盘分离且每盘恰有两枚形状时，指数可取 $1/2$，还可用四枚分别覆盖指定盘与所需欧氏层的固定正形状给出混合缺口。若左侧沿无界子列至少为 $2\varepsilon$，右端便为同一组固定欧氏磁源付出常数。

特别地，$a_{j,R}(x)=a_j(x)e^{ip_{j,R}\cdot x}$ 中的四个动量均可任意选择。(2) 也控制许多项的叠加，只要按单位 $L^2$ 的四槽乘积展开后的系数绝对和一致有界。两盘内部取越来越宽的相对动量积分时，需要另付这笔系数。

## 一盘上的正谱及其秩

取非零非负光滑横向形状 $a,b,c$，早层为零，晚层为 $n_R=\lfloor tR\rfloor$，$t>0$ 固定。用 $x_0=(x,0)$、$y_t=(y,n_R/R)$ 表示宏观格点。在 $L^2(U,d\mu_{2,R})$ 上取积分核

$$
T_R(x,x')=a(x)a(x')
  \iint b(y)c(z)D_R(x_0,x'_0,y_t,z_t)\,d\mu_{2,R}(y)d\mu_{2,R}(z).
$$

实格点外场沿 $\sum_x u_x\sigma_x$ 变化时，远自旋 $y,z$ 的截断二点在零场取最大值。二阶导数给 $-\kappa_4(\sum u_x\sigma_x,\sum u_x\sigma_x,\sigma_y,\sigma_z)\ge0$。先在有限自由盒微分、随后耗尽，乘 $b(y)c(z)\ge0$ 即见 $T_R$ 半正定。(1) 另给其每个核值介于零和同一常数之间。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1) · [原格动量迹](intermediate-momentum-power.md)

写 $w_R=\langle1,T_R1\rangle$。这是四枚分别求和的固定锐层源 $a,a,b,c$ 的负累积量。由逐点非负与一致上界，

$$
\|T_R\|_{\rm HS}^2\le C w_R,\qquad
0\le\operatorname{Tr}(P_RT_R)\le (C N w_R)^{1/2}
\quad(\operatorname{rank} P_R=N), \tag{3}
$$

其中 $P_R$ 是任意正交投影，包括随模型和尺度选择的特征投影。绝对值上界只用 (1) 和 Hilbert–Schmidt 内积的 Cauchy–Schwarz。Ding–Song–Sun 进一步保证各投影所得的迹非负。另一方面，$\sigma_x^2=1$ 精确给出

$$
\operatorname{Tr}T_R=2\int a(x)^2
 \left[\int b(y)C(x_0,y_t)\,d\mu_{2,R}(y)\right]
 \left[\int c(z)C(x_0,z_t)\,d\mu_{2,R}(z)\right]\,d\mu_{2,R}(x),
$$

其中 $C(x_i,x_j)=C_{ij}$。选各跨层距离在 SQ 点态下界的固定内窗中，便有 $0<c_0\le\operatorname{Tr}T_R\le C_0$。可取 $b,c$ 支撑互不相交。沿高斯 SQ 子列，锐层矩的原格传递给 $w_R\to0$。所以融合迹虽有常数，全部特征值仍一致趋零。若在任意无界 SQ 子列证明 $\operatorname{Tr}(P_R T_R)\ge\eta>0$，只需 $N$ 有界，(3) 已把信号传给同一组固定磁源，锐层可以再用固定窄时间层代替。[锐层混合矩与时间误差](sharp-time-trace.md)

在轴向和发散的正则 Coulomb 分支，两个带功率的迟滞谱有常数级光锥权，固定磁场极限已被该分支的二点刚性识别为无质量 GFF。这时 (3) 说明单盘对远端固定磁腿的迹会分布在越来越多的正交方向，连随尺度旋转的有限维子空间也留不住一份正质量。两盘的有限总能量与每盘内部的相对动量是不同变量。[分离双盘及固定总能量处的谱](two-band-light-cone.md) · [体带功率与固定磁化的联合极限](volume-band-power.md)

## 镜像类时对的连续谱

在原转移上，若 $K=i[A,B]$、$K_0=K-\omega(K)$，则 $\langle K_0\Omega,\mathbf1_I(RH)K_0\Omega\rangle$ 是正量。四个分别指定的波包通常给两枚不同向量的交叉谱，其变差只有谱 Cauchy–Schwarz 上界。原协方差的 Källén–Lehmann 表示控制单磁腿；两次插入还涉及真空以外的奇偶态矩阵元。[原交换子的次序及谱式](commutator.md) · [二点的正质量表示](positive-shell-jump.md)

若另有局域相对论标量场的楔代数及其几何模共轭 $J_W$，在固定交叉构形中确有一个正谱积分。取 $W=\{(t,x_1,x_2):x_1>|t|\}$ 和镜像 $j(t,x_1,x_2)=(-t,-x_1,x_2)$，在 $W$ 内选两枚实的、支撑类时分离的脉冲 $f,g$。设 $K=i[\Phi(f),\Phi(g)]$，取满足楔模关系的场多项式定义域。对 $A=K_0$，Tomita 关系 $J_W A^*\Omega=\Delta_W^{1/2}A\Omega$ 给

$$
\omega((J_W A J_W)A)=\|\Delta_W^{1/4}A\Omega\|^2
 =\int_{(0,\infty)}\lambda^{1/2}\,d\|\mathbf1_{(0,\lambda]}(\Delta_W)A\Omega\|^2. \tag{4}
$$

反幺正性使 $J_W K J_W=-i[\Phi(jf),\Phi(jg)]$，故左侧带上此号就是四个彼此分离支撑的中心化交换子乘积。两楔之间的点对均类空，楔内的两枚点可留固定类时余量。模算符无核，所以 (4) 严格正等价于 $A\Omega\ne0$。右侧谱参数属于楔模算符。原格平面反射正性和原磁化二点的质量测度尚未给原四点的洛伦兹协变性、局域楔代数或 (4) 的格点极限。[Bisognano–Wichmann，楔中场多项式的模关系](https://doi.org/10.1063/1.522605) · [Casini，楔反射正性](https://arxiv.org/abs/1009.3832)

如果进一步假设幺正 CFT，径向量子化、OPE 收敛和洛伦兹反演在相应区域给出共形部分波。即使这些条件齐备，完整四点的双不连续度仍可由 Wick 项支付。一个标量广义自由场有 $\mathcal G(u,v)=1+u^\Delta+(u/v)^\Delta$，在交叉通道内部，最后一项本身给 $2\sin^2(\pi\Delta)(u/v)^\Delta$，减去同二点 Wick 值后处处为零。Ising 能量算符的预期交换可供选择几何，要解决原题仍需其与原磁源的定量耦合。[径向 OPE 收敛](https://arxiv.org/abs/1208.6449) · [Caron-Huot，式 (2.14)–(2.16)](https://arxiv.org/abs/1703.00278)

单靠两个通道的解析有界性也有边界层。在透镜 $|z|<1,\ |1-z|<1$ 中，$F_n(z)=z^n+(1-z)^n$ 交叉对称且模至多二，在每个紧子集上一致趋零，而 $F_n(1/n)\to e^{-1}$。同样，正测度 $\delta_n(dE)$ 的热核在时间 $1/n$ 等于 $e^{-1}$，在每个固定正时间趋零。这两项分别检验解析界与热谱正性的推论。原模型中，若有一对点正融合，任何把这两个点分到反射面两侧的交叉切割，其间能容纳的空层宽度至多是近点距离。要从真实融合权取得固定磁源，(3) 给出了一项能在原模型上单独估计的充分条件。
