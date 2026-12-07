# 完整自由 FK 簇的一个均匀点与二点振幅

在三维原临界自由 FK 态中，令 $S=|C(0)|$，在给定几何后从完整原点簇均匀抽取 $U$，记 $Z=|U|_2$。设零场尾概率 $q(n)=\mathbb P(S>n)$ 在无穷远以 $-\alpha$ 为指数正则变化，$0<\alpha<1$。取
\[
 r(n)=(n/q(n))^{1/3},\qquad \gamma=(1+\alpha)/3,\qquad d=(1-\alpha)/\gamma.
\]
设给定 $S>n$，$Z/r(n)$ 在紧化半直线 $[0,\infty]$ 上沿全部门槛弱收敛到 $\Pi$。则 $\Pi\{0\}=0$，其负 $d$ 阶矩有限，且原欧氏球二点质量 $M(R)=\sum_{|x|_2\le R}G(x)$ 满足
\[
 \lim_{n\to\infty}\frac{M(t r(n))}{n q(n)}
 =\frac{t^d}{1-\alpha}\int_{[0,\infty]} y^{-d}\,\Pi(dy),\qquad t>0.                 \tag{1}
\]
无穷处的被积函数取零。如果 $\Pi([0,\infty))>0$，这给出正且有限的绝对振幅。$M$ 沿全部实半径以 $d$ 为指数正则变化，方差归一的原场协方差因而唯一，核正比于 $|x|^{d-3}$。只需测量一枚从原点簇均匀抽取的点在不同体积门槛下的距离分布。此条件本身是否在实际临界点成立仍开放。

## 大体积端的一致截断

写 $Y_R=|C(0)\cap B_R|$，取闭欧氏球。均匀取点给出 $\mathbb E[S\mathbf1_{Z\le R}\mid C(0)]=Y_R$。以 $\chi_R$ 表示立方盒磁化率，置 $r=r(n)$。[原点簇三阶估计](root-volume-growth.md)给 $\mathbb E|C(0)\cap[-R,R]^3|^3\le C R^3\chi_R^2$。按 $S\le n$ 与 $S>n$ 分割盒质量，再用 Hölder 不等式，有
\[
 \chi_r\le \mathbb E(S\wedge n)+C r\chi_r^{2/3}q(n)^{2/3}.
\]
尾积分给 $\mathbb E(S\wedge n)\sim n q(n)/(1-\alpha)$。因 $r^3=n/q(n)$，令 $X=\chi_r/(nq(n))$ 得 $X\le C+C X^{2/3}$，故 $X$ 一致有界。对固定 $t>0$，用 MMS 固定倍数比较得 $\chi_{tr}\le C_t n q(n)$。于是任意 $A\ge1$ 满足
\[
 \frac{\mathbb E[Y_{t r}\mathbf1_{S>An}]}{nq(n)}
 \le C_t\left(\frac{q(An)}{q(n)}\right)^{2/3}.                              \tag{2}
\]
这里 $r$ 的选取使体积尾与四点界在右端的尺度因子精确抵消。

## 一点距离的积分

对 $S$ 作尾积分，将 (1) 左侧的有限尺度量写成
\[
 \int_0^\infty\frac{\mathbb P(S>an,\ Z\le tr(n))}{q(n)}\,da .
\]
$0<a<\varepsilon$ 的贡献至多 $\mathbb E(S\wedge \varepsilon n)/(nq(n))$，其极限为 $\varepsilon^{1-\alpha}/(1-\alpha)$。$a>A$ 的贡献由 (2) 控制，极限上界为 $C_tA^{-2\alpha/3}$。在剩余紧区间上 $q(an)/q(n)\to a^{-\alpha}$、$r(an)/r(n)\to a^\gamma$。除可数个使 $t a^{-\gamma}$ 落在 $\Pi$ 的原子处的 $a$ 外，被积函数收敛到 $a^{-\alpha}\Pi([0,t a^{-\gamma}])$，且一致有界。先传极限，再去掉两端截断，Tonelli 积分给
\[
 \int_0^\infty a^{-\alpha}\Pi([0,t a^{-\gamma}])\,da
 =\frac{t^d}{1-\alpha}\int_{[0,\infty]} y^{-d}\,\Pi(dy).
\]
先前的 $M(tr)\le C_t n q(n)$ 保证右端有限，从而也排除零原子。振幅为正时 (1) 给 $M(tr(n))/M(r(n))\to t^d$。由 $r(n)$ 单调且 $r(n+1)/r(n)\to1$，用半径 $(1\pm\varepsilon)t r(n)$ 夹逼即可沿全部实半径传递。于是[球质量选择准则 (7)](spectral-band-selection.md)给上述唯一协方差，且 $3/2\le d\le2$，即 $1/5\le\alpha\le1/3$。$\alpha=1/5$ 时 Coulomb 协方差还迫使整个原场趋于高斯自由场。$\alpha=1/3$ 时[体积尾端点约束](root-volume-isotherm.md)迫使 $n^{1/3}q(n)\to\infty$。

在另一分支 $\Pi=\delta_\infty$，(1) 给每个固定 $t$ 的球质量为 $o(nq(n))$。反过来，只要 $M(tr(n))/(nq(n))\to0$ 对每个 $t$ 成立，就由 $n\,\mathbb P(S>n,Z\le tr(n))\le M(tr(n))$ 得到这种逃逸。特别地，零场红外界 $M(R)\le CR^2$ 给
\[
 \mathbb P(Z\le t r(n)\mid S>n)\le C_t n^{-1/3}q(n)^{-5/3}.
\]
因此 $\alpha<1/5$ 时必有全门槛逃逸。$\alpha=1/5$ 时，$n^{1/5}q(n)\to\infty$ 的任何子列也有相同逃逸，不需预设条件分布收敛。
