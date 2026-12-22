# 反演缺陷的线性环带熵下界

设实际临界 Ising 场沿同一条方差归一子列收敛，紧支测试的二阶矩也收敛。设该候选的**全律**具有维数 $\Delta$ 的相似协变，整个协方差为
$$
Q(f,g)=A\iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy,
\qquad A>0,\quad 0<\Delta<3/2 .
$$
入口的目标区间为 $1/2<\Delta<1$。下文一直使用同一个 $b(a)=V(a)^{-1/2}$，不要求先把它替换为固定纯幂。

在 $\mathbb R^3\setminus\{0\}$ 取实紧支光滑源。定义
$$
 S_r f(x)=r^{\Delta-3} f(x/r),\qquad
 K f(x)=|x|^{2\Delta-6} f(x/|x|^2).
$$
第二式包含反演的体积 Jacobian。令 $\mu$ 是候选律，$\nu$ 是 $\Phi(f)\mapsto\Phi(K f)$ 后的律。$KS_r=S_{1/r}K$，两律因而都在伸缩下平稳，且有同一 $Q$。定义 $P_n,Q_n$ 为两律下的记录
$$
 Z_j=\Phi(S_{2^j}f)+\xi_j,\quad 0\le j<n,
 \qquad \xi_j\stackrel{\rm iid}{\sim}N(0,\sigma^2)
$$
的分布，$\sigma>0$ 固定，噪声与信号独立。

**结论。** 若 $\mu\ne\nu$，存在一个与 $n$ 无关的 $f$，使每个 $n\ge1$ 满足
$$
 c_f n\ \le\ \min\{D(P_n\Vert Q_n),D(Q_n\Vert P_n)\}
 \ \le\ \max\{D(P_n\Vert Q_n),D(Q_n\Vert P_n)\}
 \ \le\ nQ(f,f)/\sigma^2 .
 \tag{1}
$$
常数可依赖缺陷和噪声。于是对每个固定 $f$，只需同一方向的熵满足 $\liminf_n D(P_n\Vert Q_n)/n=0$ 即可推出反演协变；允许取决于 $f$ 的子序列。此处的线性**下界**用到了来自原模型的双副本估计。旧稿从关联性与 Riesz 核得 $c n/\log(n+1)-C$，其线性上界仍适用。[原判据及自动上界](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/kelvin-law-dichotomy.md) · [递归环带下界](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/kelvin-entropy-amplification.md)

## 原格的非线性观测浓缩

在任意有限自由盒的零场铁磁 Ising 中，设翻转 $x$ 处自旋引起实函数 $F$ 的变化至多 $2c_x$，其中 $c_x\ge0$。令 $M_c=\sum_x c_x\sigma_x$，则
$$
 \log\mathbb E e^{t(F-\mathbb EF)}
 \le 2\log\mathbb E e^{t M_c}
 \le t^2\mathbb E M_c^2,\qquad t\in\mathbb R .
 \tag{2}
$$

取独立副本 $\sigma'$，Jensen 将左侧的指数矩控制在 $\mathbb E\exp(t[F(\sigma)-F(\sigma')])$ 以内。固定 $\tau_x=\sigma_x\sigma'_x$ 及两副本相同处的自旋值。每条连接相同区与相异区的边在双副本哈密顿量中系数为零。相异区内的 $\sigma$ 具有边耦合 $2J_e$ 的零场 Ising 律，$\sigma'=-\sigma$。在这个条件 Ising 模型中抽 FK 边。固定边后，各簇符号独立等概率。将所有符号翻转恰好交换两副本，所以 $F(\sigma)-F(\sigma')$ 条件均值为零。

逐簇揭示符号。翻转一个簇 $C$ 可使该差变化至多 $4c(C)$，其中 $c(C)=\sum_{x\in C}c_x$。对应 Doob 鞅增量条件等概率取相反的两个值，绝对值至多 $2c(C)$。逐步取条件期望，指数矩至多 $\prod_C\cosh(2t c(C))$。此乘积恰等于给定同一组条件时 $M_c(\sigma)-M_c(\sigma')$ 的指数矩。去条件并用零场对称性即得第一个不等式。对外场 $s c\ge0$，GHS 使 $\operatorname{Var}_{s c}(M_c)$ 随 $s$ 不增。对对数配分函数积分两次即得第二个不等式，负 $t$ 用对称性。固定格距和局部 $F,c$ 可取自由盒穷竭。这个证明保留临界原态的空间协方差；任意固定有限源族都可使用。[Lebowitz 的双副本变换和 GHS](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)

## 连续环带与熵

取同一穿孔紧集内的非负光滑 $g\ge |f|$。令 $g_j=S_{2^j}g$。存在 $C_g$ 使
$$
 0\le Q(g_i,g_j)\le C_g 2^{-\Delta|i-j|}.
 \tag{3}
$$
伸缩把两尺度化成 $1,r$；当 $r$ 足够大时两支撑距离至少为 $c r$，大源的 $L^1$ 质量为 $r^\Delta\int g$。有限多个小间距由 Cauchy–Schwarz 控制。令 $B_g=C_g(1+2\sum_{k\ge1}2^{-\Delta k})$。

令 $F_n=\sum_{j<n}\cos Z_j$。先固定噪声及 $n$，在原格上取 $c_x=b(a)\sum_j g_j(ax)$。余弦为 1-Lipschitz，故可用 (2)。由同子列二阶矩收敛，$\mathbb E M_c^2\to\sum_{i,j}Q(g_i,g_j)\le B_g n$。对反演律，在原格使用 $K S_{2^j}f$ 与非负包络 $K g_j$；Riesz 等距给出同一个上界。有限 $n$ 时余弦有界，取极限时其指数矩及均值收敛。条件均值 $\mathbb E_{\rm signal} F_n$ 为 $n$ 个独立噪声的单坐标函数之和，每项在 $[-1,1]$。用 Hoeffding 引理去掉噪声条件，得到两律共同的估计
$$
 \log\mathbb E_\rho e^{t(F_n-\mathbb E_\rho F_n)}
 \le C n t^2,\qquad C=B_g+1/2,\qquad \rho=P_n,Q_n .
 \tag{4}
$$
每个格距极限先固定 $n$；(3) 在候选上使用。

若律不同，特征泛函和自旋反号对称给出实 $f$，使 $\delta=|\mathbb E_{P_1}\cos Z_0-\mathbb E_{Q_1}\cos Z_0|>0$。独立噪声只乘上 $e^{-\sigma^2/2}$。平稳性使两边 $F_n$ 期望相差 $n\delta$。将带相应符号的 $t F_n$ 代入相对熵变分不等式，(4) 给出 $D\ge n(t\delta-Ct^2)$。取 $t=\delta/(2C)$，两个方向均得 (1) 的下界，$c_f=\delta^2/(4C)$。两均值中点的检验在每个方向的误判率也至多 $e^{-n\delta^2/(16C)}$。上界可独立耦合两信号向量，在给定信号时比较两次高斯观测，再取记录边际；代价是 $\mathbb E|X-Y|^2/(2\sigma^2)=nQ(f,f)/\sigma^2$。

格点版本以同一 $b(a)$ 观测 $S_{2^j} f$ 或 $K S_{2^j}f$。固定 $n$ 时弱收敛和熵的下半连续性，已足够把格点 $\liminf_{a\to0}D$ 的任何上界传给 (1)。对所有穿孔测试得到相等律后，半径 $r$ 极点截断的平方误差为 $O_f(r^{6-2\Delta})$；反演侧用 $Q$ 的等距性。再以原有相似对称性生成允许的 Möbius 变换。这给出同一候选全部混合矩的协变。

## 固定球面反演的有限记录

同一论证也约束入口的球谐观测。此处比较**一次固定反演**下的两个律。令 $p_L,p_L^I$ 为球面紧化场加固定强度 $\varepsilon$ 的 $Q$ 匹配高斯噪声后，截到完整次数 $\le L$ 的两律。Kelvin 反演在球面上是交换两极的等距反射，保留所有完整球谐块。若 $\mu\ne\nu$，则存在 $c>0$、$L_0$，当 $L\ge L_0$ 时
$$
 \operatorname{Aff}(p_L,p_L^I)\le L^{-c},\qquad
 \min\{D(p_L\Vert p_L^I),D(p_L^I\Vert p_L)\}\ge c\log L .
 \tag{5}
$$

取 $0\le j<n$ 使 $2^j\le \sqrt L$，取满时 $n\asymp\log L$。写 $h_j$ 为 $S_{2^j}f$ 的球面源，$\Pi_L$ 为截断。完整 $h_j$ 的 $Q$-Gram 矩阵由 (3) 的行和界控制算子范数 $B_g$，截断在 $Q$ 中正交，截断后的 $G_L$ 仍满足 $0\le G_L\le B_g\mathbf1$，这里 $\mathbf1$ 为单位矩阵。从球谐观测读出所有 $\Pi_L h_j$，然后独立加协方差 $\sigma^2\mathbf1-\varepsilon^2 G_L$ 的高斯向量，取 $\sigma^2>\varepsilon^2 B_g$。同一随机观测作用于两律，恰使这组环带源的观测噪声独立、方差均为 $\sigma^2$。这样使用了实际的球面噪声在各环带间的相关性。

旧稿式 (11)–(14) 给 $s=3/2-\Delta$ 和任意整数 $m\ge2$ 时 $\|(1-\Pi_L)h_j\|_Q\le C_{m,f}(2^j/L)^{m+s}$。这由 $Q\asymp H^{-s}$ 及半径 $2^{-j}$ 的光滑球冠源的 $H^m$ 范数 $O(2^{j(m+s)})$ 得到。[球冠源的谱尾估计](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-3/work/angular-posterior.md)

在每一律下耦合同一场与同一组独立观测噪声。完整和截断的余弦平均之差的 $L^1$ 范数至多 $C_{m,f} L^{-(m+s)/2}$，反演律也具有同一协方差。以 $\delta/4$ 为误差预算，Markov 不等式与 (4) 给截断中点检验两侧均为 $O(L^{-c'})$ 的误判率，某个 $c'>0$ 即足够。将其作为原球谐记录的随机化检验，Hellinger 亲和度至多两个误判概率平方根之和；二元熵的数据处理给出对数下界，调整常数得到 (5)。每个固定 $L$ 的格点高斯卷积密度依 Scheffé 引理在 $L^1$ 中收敛，故亲和度结论适用于先取格距极限的原记录。此结论给出了有限变换的判据；无穷小生成元仍只有入口登记的角 Fisher 信息上界。

待证的是原模型在任一可区分环带源上避免正熵率。可从 [稀疏环带上界](annular-upper.md) 和 [正外场二点比较](positive-field.md) 进入。前者控制相距很远的环带之间的依赖，后者把同一宏观区域内的非线性缺陷写成正场截断二点的有符号差。
