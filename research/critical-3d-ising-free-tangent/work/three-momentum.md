# 三个动量的逆传播子与易感率门槛

取三维最近邻临界 Ising 无限自由态，零外场。写 $v=(1,1,1)/\sqrt3$，$k_n=2^{-n}v$，$G$ 为自旋协方差，$g_n=\widehat G(k_n)$，$Q_n=1/g_n$。以下比较使用同一无限体积模型和同一方向。定义

$$
 A_n=g_n/g_{n-1},\qquad
 D_n=\frac{5Q_n-Q_{n-1}-4Q_{n+1}}{Q_n}
     =5-A_n-4/A_{n+1}.                                      \tag{1}
$$

在沿用洛伦兹单元的一倍率条件定理时，若原磁化场的全部子列极限均为高斯，则

$$
                  \limsup_{n\to\infty}D_n\ \ge\ 5-3\sqrt2 .       \tag{2}
$$

因此只要在全高斯反设下证明左端严格小于 $5-3\sqrt2\simeq0.75736$，就能推出所求的非高斯子列。无需先证逆传播子完全局域，也无需估计质量项。下述纯二点论证本身给出无条件择一结论：要么存在 $K$ 满足易感率的一倍率增长条件，要么 (2) 成立。把第一支译为非高斯使用尚待独立复核的[一倍率条件定理](../../critical-3d-ising-lorentzian/work/stieltjes-four-leg-growth.md)。

## 从无限体积动量到原易感率

设 $\chi_R=\sum_{|x|_\infty\le R}G(x)$。以下使用已有的原格紧性。沿任一 $R\to\infty$ 的序列，可进一步取 $\chi_R^{-1}\sum_xG(x)\delta_{x/R}$ 的切向。其谱密度在 $p\ne0$ 为 $F(|p|^2)$，其中 $F$ 为非零 Stieltjes 函数，允许常数项。对三个坐标均非零的固定 $p$，有 $\widehat G(p/R)/\chi_R\to F(|p|^2)$。这里使用坐标单调的连续版本。具体而言，归一位移测度在远壳有共同的多项式质量界，故其傅里叶变换在动量紧集上弱收敛。在正八分体内，点值受上下两个小立方体上的平均夹住，缩小立方体后得到连续极限的点值。单位立方体质量归一排除零协方差。由子列紧性及 $0<F(1)<\infty$ 得 $c\chi_{2^n}\le g_n\le C\chi_{2^n}$；同样，$A_n$ 及其倒数在尾部有界。无限体积谱在原点可发散，以上只使用非零动量。[格点密度与局部一致收敛](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md) · [含接触的切向谱表示](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md) · [Qiu 的旋转不变性预印本](https://arxiv.org/abs/2611.35889)

令 $a=2^{3/2}$。原格临界下界给 $p_*=\liminf_{r\to\infty}[-\log G(re_1)]/\log r\le3/2$。由 MMS 格点比较，$\ell^1$ 半径 $r$ 的球上 $G(x)\ge G(re_1)$，故 $\limsup_n n^{-1}\log_2\chi_{2^n}\ge3/2$。若 $\limsup A_n<a$，逐步相乘即与此矛盾。因此 $\limsup A_n\ge a$。这个论证只要求一列尺度的下界。[Duminil-Copin–Panis 定理 1.3](https://arxiv.org/html/2404.05700v2#S1) · [无需指数存在的推论](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md)

若 $\liminf A_n>a$，取 $a'>a$ 使充分大的 $n$ 均有 $A_n\ge a'$。对 $2^n\le R<2^{n+1}$ 与固定整数 $m$，易感率的单调性及刚证的常数比较给

$$
 \frac{\chi_{2^m R}}{\chi_R}
   \ge \frac{\chi_{2^{n+m}}}{\chi_{2^{n+1}}}
   \ge c'\frac{g_{n+m}}{g_{n+1}}
   \ge c'(a')^{m-1}.
$$

$c'$ 与 $m$ 无关。固定足够大的 $m$，右侧严格超过 $2^{3m/2}$，得到择一的第一支。

## 穿过门槛的两个相邻增量

余下情形 $\liminf A_n\le a\le\limsup A_n$。对任意 $0<\epsilon<a$，有任意晚的 $n$ 同时满足 $A_n\le a+\epsilon$ 与 $A_{n+1}\ge a-\epsilon$。否则在足够晚的一次 $A_n\le a+\epsilon$ 以后，递推会使整个尾部小于 $a-\epsilon$。代入 (1) 再令 $\epsilon\downarrow0$ 即得 (2)。整个证明容许增量反复跳过门槛。若协方差仅作标量对照，$\widehat C(k)=|k|^{-3/2}$ 使各步取等，说明这两个增量条件允许门槛被精确达到。

沿这些尺度取共同切向。记 $P=1/F$，有
$$
 \frac{5P(1)-P(4)-4P(1/4)}{P(1)}\ge 5-3\sqrt2 .                 \tag{3}
$$
分子是三点相对于弦的凹性亏损。每个 $P(s)=\alpha+\beta s$ 都给零，覆盖有质量、零质量的单极点及纯白噪声。逆谱非仿射时，正时间看不见的加性白噪声和传播部分的混合也能对 (3) 有贡献。三个动量在同一切向上比较，故三个独立选取的质量无法代入 (3)。在四维自由传播的对照中，磁化率按 $R^2$ 增长，若以 $d/2=2$ 作同样的门槛，$a=4$，式 (1) 给出的门槛常数 $5-a-4/a$ 为零。

## 逆谱中有限质量区间的份额

将完整 Bernstein 表示归一到 $P(1)$。写
$$
 P(s)=\alpha+\beta s+\int_0^\infty\frac{s}{s+t}\,\kappa(dt),
 \qquad d\pi(t)=\frac{\kappa(dt)}{(1+t)P(1)} .
$$
$\pi$ 总质量至多一。代入 (3)，左端恰等于 $\int w(t)\,d\pi(t)$，其中
$$
                 w(t)=\frac{45t}{(4+t)(1+4t)} .
$$
$w(t)=w(1/t)$，在 $(0,1)$ 递增，最大值 $w(1)=9/5$。故该切向必有
$$
 \pi([1/16,16])\ \ge\
 \frac{5-3\sqrt2-w(16)}{9/5-w(16)}\ >\ 0.16 .                    \tag{4}
$$
这是逆传播子在观测尺度附近的非局域谱份额。它与自旋传播子的 Källén–Lehmann 测度不同。结合逆谱的跳核表示，式 (4) 也给出归一逆算子在任何固定正距离环上的显式点态下界：在半径 $r>0$，下界为 $0.16\min_{1/16\le t\le16}[(1+t)t\exp(-\sqrt t\,r)]/(4\pi r)$。[从属过程及原壳跳核](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md)

## 回到四点

[格点融合四点恒等式](fused-curvature.md)把 (1) 在相差 $o(1)$ 的格点权重下，精确写成同一最近邻模型三次自旋与一根磁腿的混合累积量组合。尚缺的是对这个**带符号、含微观融合**的组合给上界。宽源 Binder 缺口趋零只控制四根按宏观宽度测试的组合，允许这里出现有限响应。另一方面，有质量自由极点和质量在相邻尺度间漂移的问题已经由 (1) 同时处理。
