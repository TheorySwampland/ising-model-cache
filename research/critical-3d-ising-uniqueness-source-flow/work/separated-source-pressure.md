# 同一弱磁源在分离位置的压力确定全场

固定 $g(x)=e^{-|x|^2/2}$、任一常数 $h>0$ 及任意大的固定间距 $D>2$。令 $B_j$ 为中心 $jDe_1$、半径 $1/4$ 的开球。对每个 $n\ge1$ 及每组 $y_j\in B_j\cap\mathbb Q^3$，只取一个实数
$$
 Z_{R,n}(\mathbf y)=\mathbb E\exp\!\left[h\,Y_R\!\left(\sum_{j=1}^n g(\cdot-y_j)\right)\right],
 \qquad Y_R=X_{1/R}.
$$
也可取它的对数，即加入这些磁源产生的对数配分函数差。**原场沿全部实格距有唯一极限，当且仅当每个这样的读数有全尺度极限。** 这里 $D$ 和单源强度 $h$ 选定一次，$h$ 可任意小。所有允许实验的宏观磁场峰值皆 $\le C_D h$，与 $n$ 无关，因为高斯尾沿相隔 $D$ 的直线可和。使用题面的同一个 $b(1/R)$。本判据不预设协方差、磁临界指数或非高斯性。

## 位置延拓支付重复插入

对每个固定 $n$，$Z_{R,n}$ 延至 $\mathbf z\in(\mathbb C^3)^n$ 的整函数，以 $\sum (x_i-z_i)^2$ 延拓高斯。对有界虚部，
$$
 |g(x-z)|=e^{|\operatorname{Im}z|^2/2}g(x-\operatorname{Re}z).
$$
在零场，带号系数的实指数矩由绝对值系数的指数矩支配，后者由原磁 Wick 配对上盖为 $\exp[\operatorname{Var}Y_R(|f|)/2]$（此处 $f$ 已含 $h$）。各实平移高斯的方差一致有界：先按整数格平移移回原点，再用一枚固定快降正包络支配余下的分数格移。因此 $n$ 固定时，上述扩张在紧集上对全部 $R\ge1$ 一致有界。截去空间尾的同一论证与紧集上的格高斯和可逐域验证整性。沿一条场切线，指数矩的一致可积性给实位置的逐点收敛，正规族和唯一延拓给相应的整函数。两个切线若在题面读数上相等，先用连续性补满每个 $B_1\times\cdots\times B_n$，再依各实坐标或沿实直线解析延拓，得任意位置的读数都相等，包括多个位置重合。[原磁化的矩和指数矩](../input/foundation.md)

这个延拓也给原格两尺度的有限误差界。给定目标位置组 $\mathbf b$（可重合），选有理的 $\mathbf a$ 在上述开乘积球内，取 $0<r\le1/4$ 使 $\mathbf a+t(\mathbf b-\mathbf a)$ 对 $|t|\le r$ 仍在允许区域。先取有理 $\mathbf b,r$ 即足供下文。把两尺度的 $Z$ 之差限制在这条复直线上，$|t|\le4$ 有统一常数上盖 $M$，它可依赖几何、$n,h$。在 $[-r,r]$ 取 $l\ge2$ 个等距有理节点 $t_i$。Lagrange 插值及半径四的 Cauchy 余项给
$$
 |\Delta Z(\mathbf b)|
 \le (C/r)^l \max_i|\Delta Z(\mathbf a+t_i(\mathbf b-\mathbf a))|
     + C M \left(\frac{1+r}{4-r}\right)^l .
$$
插值的各系数在 $t=1$ 由节点间距及 $(i-1)!(l-i)!$ 的分母求和，余项的分子至多 $(1+r)^l$，围道上的分母至少 $(4-r)^l$。常数 $M$ 可很大；此式对任意两观察尺度有效。它把任意固定数目的重合源还原到每站至多一枚源的真实实验。

## 用 Lee–Yang 性质从整数磁强恢复完整分布

固定由有理位置的 $g$ 以正整数重数相加得到的 $f$。把整个位置列表重复 $k$ 次，上一节即识别 $\mathbb E_\mu e^{khX(f)}$ 对每个整数 $k\ge1$ 的值。单用通常的实指数矩界并不自动给这种离散取样的唯一性。这里用零点在虚轴的物理输入。在 $\Re z>0$ 记 $K(z)=\log\mathbb E_\mu e^{zhX(f)}$，取延自零点邻域且实轴上为实数的支。正源 Lee–Yang 乘积允许高斯因子，给
$$
 K(z)/z=\gamma z+\sum_\ell \int_0^{r_\ell}\frac{z}{1+s z^2}\,ds,\qquad
 \gamma\ge0,\quad r_\ell\ge0,\quad \sum_\ell r_\ell<\infty .
$$
对右半平面 $\Re [z/(1+s z^2)]>0$。于是 $Q=(K/z-1)/(K/z+1)$ 是有界解析函数。两个切线给相同整数读数时，$Q_1-Q_2$ 在每个正整数为零。有限 Blaschke 乘积 $B_l(z)=\prod_{j=1}^l(z-j)/(z+j)$ 给 $|Q_1-Q_2|\le2|B_l|$，这是反复应用 Schwarz 引理。对右半平面内每个固定 $z$，$B_l(z)\to0$，故两条完整标量律相同。对非紧的正高斯源，先用紧支正测试逼近，零点和乘积结论由局部一致指数矩收敛及允许高斯因子的闭性传递。[修复的正源因子分解](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)

对其它强度也有有限测量的界。令 $E_l=\max_{1\le j\le l}|\Delta K(j)|/j$。在正实点，Cayley 变换给 $|\Delta Q(j)|\le2E_l$。用 $B_l(z)/[(z-j)B_l'(j)]$ 对这些差值插值，其右半平面范数至多 $\binom lj\binom{l+j}j$（用 $|z+j|\ge j$ 及其余 Blaschke 因子至多一），用 $\binom{l+j}{j}\le 4^l$ 和 $\sum_j\binom lj=2^l$ 得所有基函数范数之和至多 $8^l$。减去插值后有 $l$ 个零，再除 $B_l$。故对固定实 $z>0$，
$$
 |\Delta K(z)|\le C_{f,h,z}\big(|B_l(z)|+ 8^l E_l\big).
$$
正实轴上 $0\le K(z)\le z^2 h^2\operatorname{Var}(Y_R(f))/2$，足以在此点统一逆 Cayley。非整数 $z$ 有 $|B_l(z)|=O_z(l^{-2z})$。这里可直接比较原格距，不必先选切线。

## 单个空间窗的完备性

对任意有限组有理平移，已知每个正整数线性组合的完整分布，则每阶混合矩由多项式恒等式恢复：该阶矩是重数的齐次多项式，在整个正整数网格的值确定全部系数。共同指数矩给联合律的矩确定性。最后，任一实际协方差的动量密度均由 $C(1+|k|^{-2})$ 上盖，可由真实径向剖面 $H(|k|/R)/H(1/R)$ 的滑动红外界及固定窗规范得到。[轴谱与协方差切线](relative-momentum-profile.md)

在以此权为测度的 $L^2$ 空间，$\widehat g(k)e^{-iy\cdot k}$ 的有理 $y$ 线性张成稠密。事实上任何正交向量与 $\widehat g$ 及权的乘积在 $L^1$，其傅里叶变换在稠密集为零，故处处为零；$\widehat g$ 处处非零。实测试可取近似的实部。这样所有 Schwartz 测试在两枚待比较切线的协方差范数中同时逼近，特征泛函相同。由紧性和矩接口即得所述充要条件。当前还需要估计这些**固定的、分离的**弱源压力在任意两个晚尺度间的差。
