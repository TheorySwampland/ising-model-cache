# 固定剪切的距离幂与记录尺度

沿用[固定剪切幂下界](polynomial-microscopic-shear.md)中的局部标量 $X=\sum_{|v|=1}(\sigma_x\sigma_{x+v}-G(1))$、$H(n)=\langle X(0)X(ne_3)\rangle$、原剪切 $F_1(n)$。写 $G(n)=\langle\sigma_0\sigma_{ne_3}\rangle$，$\chi_n=\sum_{|x|_\infty\le n} G(x)$，$S_n=\chi_n/n^2$。MMS 比较及滑动红外界给 $G(x)\le C S_n/|x|_\infty$（$|x|_\infty\ge n$），且 $S_n\le C$。[所用磁二点界](microscopic-shear-spectrum.md)

## 每个距离的界

将两个 $+e_1$ 最近邻水平键置于两个水平层，水平位置对齐。两个实际跨配对之差为 $G(n)^2-G(ne_3+e_1)^2$。四源交换给键协方差至少为该差，其余键协方差皆非负。令 $\mu_n$ 为单磁二点在高度 $n$ 的正横动量概率。用 $1-\cos(kp_1)\le k^2(1-\cos p_1)$，取 $k=\lceil C S_n/G(n)\rceil\ge n$ 使 $G(ne_3+ke_1)\le G(n)/2$，得到
$$
 H(n)\ge G(n)[G(n)-G(ne_3+e_1)]\ge cG(n)^4/S_n^2.                  \tag{1}
$$
若该尺度有固定 $L$ 满足 $\sup_{|x|_\infty\ge Ln}G(x)\le G(n)/4$，取 $k=\lceil Ln\rceil$ 即得 $H(n)\ge c_LG(n)^2/n^2$。

在两个横轴任取其一。镜面 Schwarz 及逐键 Lebowitz 上界给
$$
 |\langle X(0)X(ne_3+ke_i)\rangle|\le H(n),\qquad
 |\langle X(0)X(ne_3+ke_i)\rangle|\le CS_n^2/k^2\quad (|k|\ge2n).
$$
第二式在有限键的位移后应用上述滑动界。又 $H(n)\le C(S_n/n)^2$，故 $|k|\le 2n$ 的总和 $O(n H(n))\le C S_n\sqrt{H(n)}$，其余对两个上界取小求和也只有这个量。横动量的两个单坐标边际的密度各至多 $C S_n\sqrt{H(n)}$。去掉 $p_i=0,\pi$ 附近总宽 $c\sqrt{H(n)}/S_n$ 的条带后，至少留下总质量的一半。由 $D_1D_2 X$ 的乘子及同一有色正图中到原剪切的固定邻域移源，
$$
 F_1(n)\ge cH(n)^3/S_n^4\ge cG(n)^{12}/S_n^{10}.                   \tag{2}
$$
特别在[磁好尺度](microscopic-shear-spectrum.md) $h$，$G(h)\asymp\chi_h/h^3$ 且上述 $L$ 有界。故
$$
  F_1(h)\ge c\chi_h^2/h^{16}\ge c'h^{-40/3}.                        \tag{3}
$$
末步用原三维临界 $\chi_h\gtrsim h^{4/3}$。为把它传回给定的整数 $n$，任取 $\delta>0$，在 $[n,n^{3/2+\delta}]$ 找一个磁好尺度。确实两端磁化率之比至少 $cn^{4\delta/3}$；供此论证的滑动界、固定比率分段以及如何同时得到远点衰减，已逐项写在同一[磁好尺度证明式 (4)](microscopic-shear-spectrum.md)。具体地，若每个完整乘法区间 $[h,rh]$ 都有 $\chi_{rh}-\chi_{12h}<\chi_h$，则总磁化率比至多 $C(r) C_0^{1+\log_r(n^{1/2+\delta})}$，$C_0$ 只来自固定十二倍滑动界。选择足够大的固定 $r=r(\delta)$ 矛盾，留下的区间有 $G(h)\asymp\chi_h/h^3$ 与 $L=L(\delta)$。取满足条件的**第一段**的起点 $h$。在它之前每个整段只使 $\chi$ 增长至多固定倍 $C_0$，故对任意预定 $\zeta>0$，再增大固定 $r$ 即有 $\chi_h\le C_\zeta n^\zeta\chi_n$（首段取偶数在固定倍的舍入也只花固定常数）。由正转移，$F_1(n)\ge F_1(h)\ge c\chi_h^2/h^{16}$。

该未来磁尺度也能在**当前**两层测量。取 $k=\lceil Lh\rceil$，由好尺度 $G(ne_3+ke_1)\le G(h)/4\le G(n)/4$，所以原水平键在 $n$ 处给 $H(n)\ge cG(n)^2/h^2$。在 $|k|<2h$ 用 $H(n)$，在其余处与 $C S_h^2/k^2$ 取小，得当前横动量每个单坐标的 Fourier 系数绝对和至多 $C[hH(n)+S_h\sqrt{H(n)}]$。于是可剔除宽 $c\min\{h^{-1},\sqrt{H(n)}/S_h\}$ 的条带，得到
$$
 F_1(n)\ge c\min\{G(n)^2/h^6,\ G(n)^6h^2/\chi_h^4\}.
$$
第一项至少为 $c_\delta n^{-13-6\delta}$，因为 $G(n)\gtrsim n^{-2}$。把第二项与另一个独立下界 $\chi_h^2/h^{16}$ 取权 $8/9,1/9$ 的几何平均，$h$ 的显式幂恰好消去，所得为 $G(n)^{16/3}\chi_h^{-10/3}$。若第一项较小仍保留第一项，故原下界至少为第一项与此几何平均之小者。再用[原格 Duminil-Copin–Panis 界的推论](microscopic-shear-spectrum.md) $G(n)\gtrsim 1/(n\sqrt{\chi_n})$，得到该平均至少为 $c_\zeta n^{-16/3-10\zeta/3}\chi_n^{-6}\gtrsim n^{-52/3-10\zeta/3}$。综上，对每个 $\epsilon>0$ 及所有充分大的整数，
$$
                       F_1(n)\ge c_\epsilon n^{-52/3-\epsilon}.        \tag{4}
$$

## 无穷多个距离的界

真实临界三维的泡图 $\sum_xG(x)^2$ 发散。[Duminil-Copin–Panis，定理 1.8](https://arxiv.org/abs/2404.05700) 由 MMS 和 dyadic 壳计数，对每个 $\delta>0$ 存在无穷多个整数 $t$ 使 $G(t)\ge t^{-3/2-\delta}$，否则尾部的壳和被收敛几何级数控制。固定 $0<\beta<1$，于整数 $r\ge t$ 最大化 $r^\beta G(r)$，上界 $G(r)\le C/r$ 保证有最大值。此记录尺度满足
$$
 G(r)\ge(t/r)^\beta G(t)\ge r^{-3/2-\delta},\qquad
 G(k)\le (k/r)^{-\beta}G(r)\quad(k\ge r).
$$
单磁场沿横轴镜面 Schwarz 给 $G(re_3+ke_1)\le G(k)$，故式 (1) 可在这时取 $k=\lceil 4^{1/\beta}r\rceil$，得到 $H(r)\ge c G(r)^2/r^2\ge c r^{-5-2\delta}$。

再固定 $1<\gamma<2$，于 $d\ge r$ 最大化 $d^\gamma H(d)$。$H(d)\le C/d^2$ 保证存在；$H(d)\ge c d^{-5-2\delta}$，而 $H(k)\le (k/d)^{-\gamma}H(d)$ 对所有 $k\ge d$。标量 $X$ 立方不变，沿横轴镜面 Schwarz 在 $|k|$ 大于固定支撑直径后给 $|\langle X(0)X(de_3+ke_i)\rangle|\le H(|k|)$。再与法向 $e_3$ 的界 $H(d)$ 取小，整个单坐标 Fourier 系数绝对和至多 $C_\gamma d H(d)$。这次剔除的条带可取宽 $c_\gamma/d$，得到
$$
 F_1(d)\ge c_\gamma H(d)/d^4\ge c'_{\gamma,\delta} d^{-9-2\delta},
 \qquad
 \liminf_{n\to\infty}\frac{-\log F_1(n)}{\log n}\le9.              \tag{5}
$$
所取记录的距离 $d\ge t$ 因而无界。这一界依靠两次未来记录，未控制相邻记录之间的比例。若额外知道 $G(n)\asymp n^{-\kappa}$ 以及 $H(n)\asymp n^{-\eta_X}$、$\eta_X>1$，则两种远点比及横向绝对和在每个大 $n$ 已有同样控制，直接有 $F_1(n)\gtrsim G(n)^2 n^{-6}$。这些都是零散度改进对原微观模板的谱下界，尚不能识别平移力。

## 分离极限的尺度次数与二点接触

[原剪切非零反射态](critical-shear-state.md)用 $L(n)$ 表示所有指定镜轴的反射范数和，其中含 $16F_1(2n)$。式 (5) 使任意 $D>9$ 的 $1/(n^D L(n))$ 沿无界二进子列趋零：在见证距离 $d$ 的下方取 $2n\asymp d$ 即可，用到 $F_1$ 单调。原稿的过去最小值选择只需这种子列。对第 $j$ 次选择取 $D_j=9+1/j,\alpha_j=2-1/j$，将过去记录选到超过上一阶段后再取未来记录。二进比界没有额外常数，非二进取整的固定倍损失在 $9<D_j\le10$ 上一致。沿任一随后的收敛子列先固定 $r\ne0$ 再取极限，(3) 的连续核遂可满足
$$
 |K_{AB}(r)|\le C\begin{cases}|r|^{-9},&|r|\le1,\\ |r|^{-2},&|r|\ge1.\end{cases}                \tag{6}
$$
非零反射范数和 (4) 也保留。对标量键星用本稿第二节中的 $H(r)\gtrsim r^{-5-\epsilon}$ 见证，同理将短程标量幂取到五。两端所用数字都是核的上界，尚未定出任何确切的齐次度。

原张量的分离二点还可用显式格点接触减除延拓。对差坐标的 Schwartz 测试 $f$，取光滑立方不变的紧支 $b$，在原点邻域恒为一，写 $J_6f$ 为原点六阶 Taylor 多项式。在原格归一格点和中以 $f-bJ_6f$ 代替 $f$，等于加上阶数不超过六的格点接触泛函。大尺度取 $j\ge2$，在格点支撑缓冲之外，(2) 给 $O((|z|/R)^{-9.5})$；有界格距 $z$ 上，由固定起点的过去记录界与原局部矩，归一核至多 $CR^{9.5}$。测试余项为 $O((|z|/R)^7)$，乘三维格体积后对 $|z|/R<e$ 的总误差至多 $C_f(e+O(R^{-1}))^{1/2}$。故减除后的极限是 $\int K_{AB}(r)[f(r)-b(r)J_6f(r)]\,dr$。远处用 (6) 或原格长距离记录界。带中心变量的一般 Schwartz 测试可先利用平移不变性积分中心。在连续核的 (6) 下，六阶 Taylor 的临界矩至多有对数，延拓的短程 scaling degree 至多九。改变保留该次数的接触延拓，只可相差阶数不超过六的点支撑分布。所有正缓冲平面测试在这一减除下保持原值。本节构造的接触只属于两个真空张量插入，单应力与磁源的平移接触仍由带根测量决定。
