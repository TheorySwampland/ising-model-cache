# 在一份自旋构形的平面上预测远处自旋

取三维最近邻临界零场无限自由态。目标是 $X=\sigma_{Re_3}$，允许在 $\Pi=\{z_3=0\}$ 读至多 $N$ 个自旋。位置可随机化、依先前所有位置和答案选取，允许提前停止。只给一份原构形。记 $\mathcal T$ 为包括独立种子的完整读数，$M=E[X\mid\mathcal T]$。定义
$$
 V_R(N)=\sup_{\mathcal T} E M^2,\qquad
 B_R(N)=\sup_{\mathcal T} E|M|.
$$
等先验下预测 $X$ 的最优成功率为 $(1+B_R(N))/2$。以下记 $q_R=G(Re_3)$。对所有大 $R$、整数 $N\ge1$ 有
$$
 V_R(N)\asymp \min(Nq_R^2,q_R),\qquad
 B_R(N)\asymp \min(\sqrt N\,q_R,\sqrt{q_R}).                          \tag{1}
$$
在 $N\to\infty$ 且 $Nq_R\to0$ 的整个区间，两个上确界还有精确首项
$$
 \boxed{\quad V_R(N)\sim N q_R^2,\qquad
 B_R(N)\sim \sqrt{2/\pi}\,\sqrt N\,q_R .\quad}                          \tag{2}
$$
一个不需知道 $q_R$ 的例子是 $N=\lfloor R^{1/2}\rfloor$ 并在以下构造中取边长 $R^{7/8}$ 的方块。在这套实验中，$R^{p-1/4}(P_{\rm succ}-1/2)\to C>0$ 当且仅当轴向有固定振幅 $q_R\sim\sqrt{2\pi}\,C R^{-p}$。全向延拓可再接已使用的定性旋转输入。任意预算下，能预测的基准是整张真实平面；$N\asymp 1/q_R$ 个点就能获得其预测方差的一个统一正比例。若 $p_*=3/2$，此数是 $R^{3/2+o(1)}$，而全尺度边际增益进一步给 $1/q_R=o(R^{3/2})$。若 $N\le R^{3/2-\eta}$ 已在无穷多半径获得该比例，则 $p_*\le3/2-\eta$。[空间角向输入](ball-inversion.md) · [全尺度边际增益](../../critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)

## 每次揭示可用的条件方差

给定历史，再指定 $z$ 的正负自旋时，根 $x$ 的条件均值之差的一半记为 $a_z(x)$。单点边界影响比较给
$$
               0\le a_z(x)\le G(x-z).
$$
在有限自由图，把已揭示的自旋表示为正负无限场，对 $z$ 的正负硬钉使用 Ding–Song–Sun 定理 1.1。零背景的对照两律之差恰为 $2G(x-z)$。先在有限图证，再耗尽；有限个指定答案都有正概率。在自适应次序中，当前点由已知历史确定。重复读数的增量为零。[单点边界影响比较](https://arxiv.org/abs/2107.09243) · [自适应观测体磁窗时的应用](../../critical-3d-ising-uniqueness-fk-geometry/work/adaptive-magnetic-query.md)

设第 $i$ 次查询点为 $z_i$，$u_i=E[\sigma_{z_i}\mid\mathcal T_{i-1}]$，则根的 Doob 鞅增量为 $a_{z_i}(x)(\sigma_{z_i}-u_i)$。对 $z\in\Pi$ 有 $G(Re_3-z)\le q_R$，例如用关于高度 $R/2$ 的反射正性及 Cauchy–Schwarz（偶数、奇数 $R$ 分别用格面、半格面）。故总可预测二次变差至多 $Nq_R^2$，每一步的绝对值至多 $2q_R$。另在整张面上，给定面自旋后上下半空间独立且互为反射，故
$$
     E\big(E[X\mid\sigma_\Pi]^2\big)=G(2R e_3)\asymp q_R .
$$
该分隔性质可在对称自由盒先证；任意固定窗对远边界的影响由零场的正边界磁化上盖并趋零，从而保留于无限自由态。这给 (1) 的两项上界。[整层条件反射](../../critical-3d-ising-lorentzian/work/stopped-plane-prediction.md)

若 $N\to\infty$，任一策略还满足 $\limsup E|M|/(\sqrt N q_R)\le\sqrt{2/\pi}$。除以 $\sqrt N q_R$ 后设总可预测二次变差为 $v\in[0,1]$。在最后的记录之后追加 $N$ 个独立公平符号，分别乘可预测系数 $\sqrt{(1-v)/N}$。所得鞅的总可预测二次变差恒为一，最大跳幅不超过 $2/\sqrt N$，故由鞅中心极限定理趋于标准正态；二阶矩恒为一，绝对矩也收敛。原鞅终值是延长终值给定原记录的条件期望，故其绝对矩只会更小。论证对任何逐半径选定的策略成立，遂也控制上确界。

## 一块确定平面网格达到上界

取一个边长 $r\le R$ 的居中方块，放入 $n$ 个近平方排列、间隔 $\ell\asymp r/\sqrt n$ 的站，记为 $F$。可取方形整数网格的全部或截去末行若干点。设 $b_i=G(Re_3-z_i)$，$K_{ij}=\mathbf1_{i\ne j}G(z_i-z_j)$，$\rho=\max_i\sum_jK_{ij}$。平面删键给 $J(t)=t^2 q_t$ 在固定倍率内可比、$J(t)/J(r)\le C(t/r)^\epsilon$ 于 $1\le t\le r$，$\epsilon>0$。按二倍环计数得
$$
 \rho\le C\ell^{-2}\sum_{\ell\le t\le Cr,\ t\ {\rm dyadic}} t^2 q_t
       \le C n q_r,\qquad b_i\asymp q_R .
$$
若 $\rho$ 有统一上界，$Y=\sum_i b_i\sigma_{z_i}$ 有 $E[XY]=\|b\|_2^2$、$E Y^2\le(1+\rho)\|b\|_2^2$。对已读自旋的投影给 $E M^2\ge\|b\|_2^2/(1+\rho)$。此外鞅增量的条件取值区间长度至多 $2b_i$，逐步 Hoeffding 不等式给 $E M^4\le C\|b\|_2^4$。由二、四阶矩插值有 $E|M|\ge (EM^2)^{3/2}/(E M^4)^{1/2}\gtrsim \|b\|_2$。在 $r\asymp R$ 取 $n\asymp\min(N,1/q_R)$ 即证 (1)。这些点可放入方块，因为 $1/q_R\lesssim R^{3/2}$。[平面壳比较及点态下盖](signed-plane-capacity.md)

稀疏区间使用 $n=N$，缩小方块使 $r/R\to0$ 而 $N q_r\to0$。例如令 $r/R=\max\{(Nq_R)^{1/4},R^{-1/10}\}$ 后取整，由 $q_r\le C(R/r)^{2-\epsilon}q_R$ 即得。此时 $\ell\to\infty$，因为 $N=o(1/q_R)$、$q_R\gtrsim R^{-3/2}$。在前述 $N=\lfloor R^{1/2}\rfloor$ 的固定方案中，也可直接以红外界 $q_r\le C/r$ 验证。离点一次梯度给 $b_i/q_R=1+O(r/R)$ 一致。对给定这些站的真正非线性后验，有
$$
 E(M-Y)^2=E M^2-2\|b\|_2^2+b^T(I+K)b
                \le \rho\|b\|_2^2,\qquad E M^2\le\|b\|_2^2.            \tag{3}
$$
后一个上盖逐步用同一边界影响不等式。这比只计算最优线性回归多控制了全体可测函数。

为识别极限，在同一固定次序中，$|u_i|\le\rho$。事实上全正、全负历史夹住任一历史；在全正历史上逐一钉站，每一步使目标均值增加至多对应的 $G$，因为当前均值非负。将 $Y$ 写成创新和 $\sum_i b_i(\sigma_{z_i}-u_i)$ 加漂移 $\sum_i b_i u_i$。展开较早揭示对 $u_i$ 的鞅增量，该漂移又是一个鞅和，第 $j$ 个创新的可预测系数绝对值至多 $\sum_{i>j}|b_i|K_{ij}$。故漂移的 $L^2$ 范数至多 $\rho\|b\|_2$。原创新和归一后的总可预测二次变差介于 $1-\rho^2$ 与一，最大跳幅至多 $2\max_i |b_i|/\|b\|_2=o(1)$。再次使用鞅中心极限定理，$Y/\|b\|_2$ 以及由 (3) 的 $M/\|b\|_2$ 都趋于标准正态。绝对矩收敛，$\|b\|_2\sim\sqrt N q_R$ 给 (2) 的两个下界。取等精度的符号判决甚至可只用 $\operatorname{sgn}Y$：与最优的成功率之差至多 $E|M-Y|$。由于 $b_i/q_R\to1$ 一致且 $\|I+K\|\le1+\rho$，用未加权的多数决也达到 (2) 的首项。

同一结果也给查询记录和目标自旋之间的互信息（自然对数）。给定记录时两号概率为 $(1\pm M)/2$。任一记录均有 $|M|\le m^+_{\lfloor R/2\rfloor}$，由未触及盒内的全正边界比较得出，右端因临界自发磁化消失趋零。二元熵在零处展开，故一致地有 $I(X;\mathcal T)=(1/2+o(1)) E M^2$。稀疏区间最大互信息因此为 $(1+o(1))Nq_R^2/2$。这些原格预算和绝对系数未预设空间指数或场律的唯一性。
