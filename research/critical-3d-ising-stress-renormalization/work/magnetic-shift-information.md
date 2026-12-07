# 一只磁源位移的最小得分与三次磁响应

在[同一条实际磁子列](../input/foundation.md)上固定任意非零实 $f\in C_c^\infty(\mathbb R^3)$ 和任意非零非负 $g\in C_c^\infty(\mathbb R^3)$。考虑确定性加源 $X\mapsto X+t f$，它在这篇中测量的是平移 Ward 构造所用的**单磁条件摘腿槽**。对磁窗多项式 $F$ 记
$$
 L_f(F)=\frac{d}{dt}\mathbb E F(X+t f)\big|_{t=0},\qquad
 I(f)=\sup_F\frac{|L_f(F)|^2}{\mathbb E|F-\mathbb EF|^2}.
$$
若平方范数为零的多项式有非零导数，约定 $I(f)=\infty$。这是一次插入的最小平方范数；有限时由 Riesz 表示给出唯一的最小得分。条件不预设场律已有加源密度。有限磁柱的指数矩保证多项式在全磁概率 $L^2$ 稠密。只许用一次磁窗时，这个值恰是 $I_{\rm lin}(f)=\langle f,P f\rangle$，其中 $P=C^{-1}$ 为[真实磁协方差的逆](screened-four-point.md)。它有如下对任一预定 $f,g$ 成立的判据：

* $I(f)=I_{\rm lin}(f)$ 当且仅当这条磁切线整个为高斯。
* 只要在所有线性磁观测之外允许**一只平移后的固定立方** $X(g(\cdot-z))^3$，便足以在非高斯时得到严格不等号。位移 $z$ 及回归系数可以依磁律和这两个固定的窗。

因此若原局部条件得分对一只给定源的最小平方预算达到线性值，同一子列上的[原格谱应力](spectral-contact.md)给完整平移 Ward。任何实际非高斯切线对每个这样的源都有严格的非线性代价。

## 固定形状的两只窗

记 $\mathcal L$ 为全空间一次磁窗在实际 $L^2$ 中张成的闭子空间，$\Pi$ 为其正交投影。令
$$
 S_f=X(Pf),\quad T=X(g)^3,\quad
 B=\Pi T-3 C(g,g)X(g),\quad D=T-\Pi T .
$$
在非高斯磁切线上 $\langle B,X(g)\rangle=\kappa_4(X(g))<0$。事实上分离四点亏损是非负密度；若它在 $g^{\otimes4}$ 上的积分为零，它即在 $g$ 为正的开集的分离四元组上为零。联合解析性、无四点接触余项及修正后的正源 Lee–Yang 判据给出全磁高斯。[原四磁输入](spectral-rigidity.md)

写 $\tau_z$ 为共同平移。$S_f$ 的平移张成整个 $\mathcal L$。为见这一点，以协方差谱 $w(\xi)d\xi/(2\pi)^3$ 表示 $\mathcal L$，其中 $w=c+\int(|\xi|^2+m^2)^{-1}\rho(dm)>0$ 几乎处处，包含纯白情形。$S_f$ 是乘子 $p\hat f$ 对应的向量。紧支非零窗的 Fourier 变换实解析，零集 Lebesgue 零测。若 $v\in L^2(w\,d\xi)$ 与这些平移正交，则可积函数 $\overline v(p\hat f)w$ 的 Fourier 变换恒零，故 $v=0$。因此非零 $B$ 必有某次平移满足 $\langle S_f,\tau_z B\rangle\ne0$。对给定窗 $f$ 和恰好这只立方，有
$$
 L_f(\tau_z T)-\langle S_f,\tau_z T\rangle
                         =-\langle S_f,\tau_z B\rangle .                \tag{1}
$$
这还给出数值下界。得分在 $\mathcal L$ 上的投影必须等于 $S_f$。若对所有一次窗和这只立方给导数，则其最小平方范数为
$$
 I_{\rm lin}(f)+\frac{|\langle S_f,\tau_z B\rangle|^2}{\|D\|_2^2}.
                                                                         \tag{2}
$$
若 $\|D\|_2=0$ 且分子非零，表示没有有限范数解，右侧为无穷。其余情形由正交投影直接计算，同时允许对 $\Pi T$、$S_f$ 采用有限线性窗逼近。故正差已能用有限线性窗与一只立方证实。若高斯，则标准 Gaussian 分部积分在全部柱多项式给 $S_f$，从而取等。原格读数只须固定有限窗的二、四、六磁矩。对[原格条件得分](spectral-contact.md)，它在同列与 $F$ 的极限配对等于 $L_f(F)$，包括重合源；(1) 就是该条件槽与最佳全空间线性磁槽之间的一次真实原磁差额。

## 含白接触时的实际加源似然与低频

若 $c>0$，用原 Gibbs 分裂 $X=Y+W$，$\operatorname{Cov}W=cI$。加源的实际似然比是
$$
 \mathbb E\!\left[\exp\{t W(f)/c-t^2\|f\|_2^2/(2c)\}\mid X\right].
$$
它在每个固定有限 $L^q$ 可微，在零点的得分为 $\mathbb E[W(f)/c\mid X]$。定义
$$
 N(f)=\mathbb E[W(f)/c\mid X]-S_f .
$$
此量与全部线性磁窗正交，且
$$
 I(f)=I_{\rm lin}(f)+\|N(f)\|_2^2\le c^{-1}\|f\|_2^2.                 \tag{3}
$$
非高斯时，(2) 在合适的位移上给实际 Fisher 信息相对于线性值的正下界。由平移协变和 (3)，$\|N(f)\|_2^2$ 在 Fourier 空间中有非负密度 $n(\xi)\le c^{-1}-p(|\xi|^2)$，即普通 $L^2(dx)$ 上这个平移不变的有界二次型的乘子。此项无须 $K$ 在原点附近平方可积。

若此切线非高斯，则对**每个** $\delta>0$ 有 $\int_{|\xi|<\delta}n(\xi)\,d\xi>0$。证明用固定正窗 $g$ 的反应
$$
 d_g(x)=-\kappa(X(x),X(g),X(g),X(g))\ge0 .
$$
它是非零局部可积密度，由原四点接触分拆和 $\int d_g g>0$ 得到；远处的温和增长由[四磁配对界](screened-four-point.md)给出。另一方面，任意测试 $h$ 有 $\int h d_g=-\langle X(h),B\rangle$。故 $\widehat d_g$ 在频域有局部可积密度，即 $B$ 的磁谱代表乘以 $w$ 后取相应共轭、反射，局部可积性来自 $\int_{\rm comp}w<\infty$ 及 Schwarz。

若 $n=0$ 于某个原点球，则对 Fourier 支于该球的 Schwartz 窗 $f$ 有 $N(f)=0$。式 (1) 在这些窗上同样成立，结合真正的加源得分给 $\langle S_f,B\rangle=0$，故 $p\,\widehat d_g=0$ 于该球去掉原点处。$p$ 在那里光滑严格正，且 $\widehat d_g$ 没有原点原子，遂 $\widehat d_g$ 在整球为零。取非零 $\eta\in C_c^\infty(B(0,\delta/3))$，则 $|\check\eta|^2$ 的 Fourier 支撑在此球内，而它在几乎处处严格正，与非负非零 $d_g$ 配对必为正，矛盾。由此，低频任一邻域都有超出线性磁场的实际加源信息。这里没有给出单个频点的密度下界。
