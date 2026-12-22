# 多数票趋于正态基线的速度检验严格二点指数

令 $p_*=\liminf_{n\to\infty}[-\log G(ne_1)]/\log n$，$Z_n=\chi_n/n^{3/2}$，$B_n=3-E X_n(\psi)^4$。用同一个入口非负窗做[两张稀疏多数票](sparse-majority.md)。令 $t=1/4096$，$G_{\rm b}(z)=1/2+\pi^{-1}\arcsin(2z/(1+2z))$。以退火同票率首次达到 $G_{\rm b}(t)$ 的格点选择密度 $p_n^*$ 校准，然后在两倍密度下读同票率，记
$$
 d_n=\overline Q_{n,\psi}(2p_n^*)-G_{\rm b}(2t).
$$
若某个 $\epsilon>0$ 和无穷列 $n_j$ 满足 $|d_{n_j}|\le n_j^{-\epsilon}$，则 **$p_*<3/2$**。相同结论适用于原窗的 $B_{n_j}\le n_j^{-\epsilon}$。在 $p_*=3/2$ 分支，对每个 $\epsilon>0$，所有充分大的 $n$ 都有 $d_n>n^{-\epsilon}$。这个结论约束指定正窗的完整加权四点缺口，而此前分离四点树图的上确界可以由一组特殊端点实现。实际三维模型中的这些概率尚无多项式逼近结论。

## 从原窗四阶矩到磁化指数

设 $m(H)$ 为临界齐次正场磁化，$a_M=\liminf_{H\downarrow0}\log m(H)/\log H$。在[原场压强比较 (8)](magnetic-pressure-scale.md) 中取
$H_n=\|\psi\|_\infty b_n/\sqrt{B_n}$，直接整理得
$$
 \frac{m(H_n)}{H_n^{1/3}}\ \ge\
          c_\psi\left(\frac{Z_n^2}{B_n}\right)^{1/3}.
 \tag{1}
$$
$H_n\to0$，且 $c n^{-5/2}\le H_n\le C/\chi_n$，分别由 $B_n\le2$、红外界及压强比较 (8) 得到。若 $Z_n^2/B_n\ge n^\kappa$ 沿无穷列成立，则 $a_M\le1/3-2\kappa/15$。采用两点单元的临界等温线比较 $a_M<1/3\Longleftrightarrow p_*<3/2$ 即得严格二点指数。反向，若 $p_*<3/2$，沿某列 $G_n\ge n^{-3/2+\eta}$，由 $n^3G_n\lesssim\chi_n$ 和 $B_n\le2$ 即得该比有正的多项式增益。因此
$$
 p_*<3/2\quad\Longleftrightarrow\quad
 \limsup_{n\to\infty}\frac{\log(Z_n^2/B_n)}{\log n}>0 .           \tag{2}
$$
上述磁化指数比较使用同一零场模型及已发表的 Aizenman–Fernández 磁化界。端点 $p_*=3/2$ 时，原轴点满足 $G_n=n^{-3/2+o(1)}$，且 $Z_n=n^{o(1)}$。这也可直接从反射电流的有限前缀估计得到：由轴点上盖令 $q=3/2+\eta$，则 $\chi_n\lesssim_\eta n^q$；[前缀界 (2)](axial-current-window.md) 再给 $\chi_n\gtrsim_\eta n^{2q/(2q-1)}$。令 $\eta\downarrow0$ 即可。在 (2) 代回，便有 $B_n\ge n^{-o(1)}$，即每个固定负幂最终都被超过。[两点单元，根簇尾与等温线的指数比较 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/627d802836a517b57d4f478e18d2ad61ccd0b49a/research/critical-3d-ising-two-point-renormalization/work/cluster-tail.md) · [分离四点树图系数的既有判据](https://github.com/TheorySwampland/ising-model-cache/blob/06e6f8dcd3549947cf2a949bd3c3fbb3a27bffa9/research/critical-3d-ising-two-point-renormalization/work/field-scale.md)

## 原格两票的多项式误差

设 $M_\psi=\int\psi$、$\alpha_n=n^3b_n^2$，$z=p/(2M_\psi\alpha_n)$。令
$$
 F_n(z)=\tfrac12[1+E\operatorname{erf}(\sqrt z X_n(\psi))^2].
$$
对任意紧区间 $0<z_0\le z\le z_1<\infty$，有
$$
 |\overline Q_{n,\psi}(p)-F_n(z)|\le C_{z_0,z_1,\psi} n^{-1/2}.   \tag{3}
$$
确切地，给定自旋后按 $(b_n/p)$ 缩放两组原磁化并减去其共同均值 $X_n(\psi)$。独立中心化格点贡献的单项大小为 $O((n^3p)^{-1/2})$，三阶绝对矩和至多此量乘总二阶矩，后者一致有界。条件协方差的最小特征值一致离开零，故用其逆平方根白化时三阶绝对矩和仍为同阶。Bentkus 对独立非同分布随机向量的凸集 Berry–Esseen 界将所有平移象限的误差控制在 $C(n^3p)^{-1/2}$；对开、闭的两同号象限分别夹住同票事件即可包含所有平票规则。精确二阶矩阵与对角极限的差为 $O_\psi(n^{-1}+\alpha_n)$，来自 Riemann 和及每站两类互斥；非退化二维正态密度在这块紧参数域对协方差的 $L^1$ 误差为同阶。最后 $n^3p\asymp n^3/\chi_n\gtrsim n$，$\alpha_n\lesssim n^{-1}$，即得 (3)。[Bentkus，定理 1.1](https://doi.org/10.1137/S0040585X97981123)

设 $F_n(z_n)=G_{\rm b}(t)$。大 $n$ 时 $t/2\le z_n\le t$，由先前的 Lee–Yang 矩展开及 $0\le B_n\le2$ 得到，对有限原窗同样成立。实际首次交点 $\widehat z_n=p_n^*/(2M_\psi\alpha_n)$ 也最终位于固定正紧区间，见原稀疏票的两端密度判别及子列紧性。在包含二者的紧区间上，$F'_n$ 有统一正下界：由方差一、四阶矩至多三，取固定 $0<l<L$ 使 $P(l\le |X_n|\le L)\ge c>0$，在此事件上对 $\operatorname{erf}(\sqrt z X_n)^2$ 求导。导数上界来自二阶矩。因此 (3) 与中值定理给 $|\widehat z_n-z_n|=O(n^{-1/2})$，加倍处同样可传递。固定 $t$ 的双倍密度展开遂给
$$
 c_t B_n-C n^{-1/2}\ \le\ d_n\ \le C_t B_n+C n^{-1/2}.           \tag{4}
$$
这证明开头的结论。特别是指数判据只需控制原同票率的多项式误差，无需用切线上的概率代替原格记录。

也可将 (2) 完全写成同一参考窗的抽样参数与票数。取 $s_n=\max(d_n,0)+n^{-1/2}$。由 (4)，$s_n\asymp B_n+n^{-1/2}$，而 $p_n^*\asymp\chi_n^{-1}$。于是 $p_*<3/2$ 当且仅当 $1/[n^3(p_n^*)^2s_n]$ 在某子列有正的多项式增长：向右用 $Z_n$ 本身的多项式峰值，向左用 (1)–(2)。全篇的 $\overline Q$ 是分组抽样与原零场的总体概率；没有把一份有限数据的零计数当作概率上界。

## 从四阶衰减率给出二点指数的显式缺口

若某列 $B_{n_j}\le C n_j^{-\beta}$，则
$$
                       p_*\le \tfrac32-\tfrac{3}{38}\beta .
 \tag{5}
$$
对 $|d_{n_j}|\le Cn_j^{-\beta}$，(5) 同样成立，只需把右端的 $\beta$ 改为 $\min(\beta,1/2)$。为证明该估计，置 $p=p_*$。对 $9/7<p\le3/2$，两点单元的定量磁化界为 $a_M\ge(7p-9)/(9p-9)$。将其代入 (1) 后的指数不等式，对 $\kappa_*=\limsup\log(Z_n^2/B_n)/\log n$ 得到
$$
 \kappa_*\le {10(3/2-p)\over 3(p-1)}.
$$
另一方面，由 $G_n\lesssim_\xi n^{-p+\xi}$、MMS 壳上界和前缀界，取 $q=3-p+\xi$ 并令 $\xi\downarrow0$，有 $\liminf\log Z_n/\log n\ge -(3/2-p)/(5-2p)$。两项合起来给
$$
 \limsup_n\frac{-\log B_n}{\log n}
 \le (3/2-p)\left[\frac{10}{3(p-1)}+\frac2{5-2p}\right]
 \le \tfrac{38}3(3/2-p).
$$
当 $p\le9/7$ 时，(8) 的有限磁化上界给 $B_n\gtrsim D(n)^{-2}\gtrsim n^{-2}$，所以可出现的 $\beta$ 至多为 $2$，此时 (5) 仍成立。

若再采用源流单元的 $\chi_n\gtrsim n^{3/2}$，则 $Z_n$ 一致离开零，直接有 $\beta\le\kappa_*$。解上式的首个界给出更强的
$$
 p_*\le 1+\frac5{10+3\beta}.
$$
$p\le9/7$ 的区间因 $\beta\le2$ 也满足此界。这个加强只需平面删键比较及原格反射电流下界，无需加权树图的迭代对数增益。[平面删键给出的全尺度磁化率下界](https://github.com/TheorySwampland/ising-model-cache/blob/2467757261e98671404edc2fefc2df05cc296e83/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)
