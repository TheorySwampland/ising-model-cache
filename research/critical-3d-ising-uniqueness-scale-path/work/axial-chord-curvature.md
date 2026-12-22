# 三个轴距的带号曲率与纯幂幅度

取原临界零场无限自由态，写 $G_n=\langle\sigma_0\sigma_{ne_1}\rangle$、$h_n=nG_n$，置 $b=\log 2$、$d=\log 3$、$\theta=b/d$。在每个整数半径只读三个未经归一化的轴点：
$$
 c_n=(1-\theta)\log h_n+\theta\log h_{3n}-\log h_{2n},
 \qquad S_N=\sum_{n=1}^N c_n/n .                                  \tag{1}
$$
$c_n$ 也是把 $h$ 全部换为 $G$ 后的同一个数。完整归一化协方差沿全实半径唯一，**当且仅当 $S_N$ 有有限极限**。这个级数允许条件收敛，无需预先知道临界指数。只要 $\sum(c_n)_+/n$ 和 $\sum(-c_n)_+/n$ 中有一个有限，就有唯一协方差。因而若确有不同的协方差切线，三个轴点的曲率必在两种符号上都积累无穷总量。

若 $S_N\to S_\infty$，记唯一协方差核为按入口校准的 $|x-y|^{-1-a}$，$0\le a\le 1/2$。在同一原格上还有一个精确的振幅式，$K=b(d-b)/2>0$：
$$
 \log(N^a h_N)
  = C+\frac1K\sum_{n=1}^N\frac{S_n-S_\infty}{n}+o(1).             \tag{2}
$$
因此上式的二重带号和收敛，恰是 $G_N\sim C_*N^{-1-a}$、$0<C_*<\infty$ 的条件。若只问一列固定纯幂归一化，右侧有一个有限实聚点已足够；若没有任何有限聚点则这种归一化没有非零场律子列。对这些结论，原场无须预设伸缩不变性。

## 将轴点级数变成有界尺度段上的斜率

使用本单元的轴核 $h_n=H(n)+O(n^{-2})$，其中 $H$ 为有限正距离上非负的拉普拉斯变换。$G_n\gtrsim n^{-2}$ 给 $\log h_n=\log H(n)+O(n^{-1})$；$H$ 非增且 $H(x)\gtrsim x^{-1}$ 在所有晚实数上成立。令 $f(t)=\log H(e^t)$，则 $-t-O(1)\le f(t)\le C$。由 $H$ 的对数凸性，
$$
       0\le-f'(t)\le2[f(t-\log2)-f(t)]=O(1+t).
$$
定义正三角核 $k$，支撑在 $[0,d]$，在 $[0,b]$ 取 $(1-\theta)u$，在 $[b,d]$ 取 $\theta(d-u)$。直接积分得 $\int k=K$。写
$$
 D(t)=(1-\theta)f(t)+\theta f(t+d)-f(t+b),\qquad
 U(t)=\int_0^d k(u)f'(t+u)\,du .
$$
分部积分给 $D(t)=U'(t)$。$D'$ 与 $D$ 都是 $O(1+t)$。分割成区间 $[\log n,\log(n+1)]$，单段的长度误差及函数振荡合计 $O((1+\log n)n^{-2})$。这也适用于 $D$ 的正、负部；多乘一项 $\log n$ 时误差仍可和。连同轴点 $O(1/n)$ 的相对误差，得到一个常数 $C_0$ 使
$$
 U(\log N)=S_N+C_0+O((1+\log N)/N).                              \tag{3}
$$
故 $S_N$ 收敛等价于 $U(t)$ 有限收敛。若两种符号之一可和，$U$ 先有广义极限。它非正，且不可能趋于 $-\infty$，否则 $\int k(u)f(t+u)\,du$ 的导数最终小于任意负常数，与 $f(t)\ge-t-O(1)$ 冲突。这样已得有限极限。

设 $U(t)\to U_\infty$。因 $-f'\ge0$，且 $k$ 在 $[0,d]$ 的某内区间有正下界，$U$ 有界便控制 $f$ 在任一固定长度区间上的振幅（平移该内区间并有限次覆盖）。上述对数凸性估计又给 $f'$ 一致有界。对 $H$ 的高阶导数用 $|H^{(j)}(x)|\le C_jx^{-j}H(x/2)$，故任意趋晚平移 $f(t_i+\cdot)-f(t_i)$ 可抽出局部光滑极限 $F$，$F(0)=0$。在整个实轴上 $\int k(u)F'(v+u)\,du=U_\infty$ 恒定。对 $v$ 求导得到
$$
       (1-\theta)F(v)+\theta F(v+d)-F(v+b)=0.                    \tag{4}
$$


有界函数 $g=F'$ 亦满足 (4)，即 $g(v)=(1-\theta)g(v-b)+\theta g(v+d-b)$。迭代 $m$ 次，可写作 $g(v)=E g(v-mb+d J_m)$，$J_m\sim{\rm Bin}(m,\theta)$。比较 $v,v+d$ 两式并平移一个二项指标，
$$
 |g(v+d)-g(v)|\le 2\|g\|_\infty\max_j P(J_m=j)=O_\theta(m^{-1/2}).
$$
这用到二项概率先升后降。令 $m\to\infty$，$d$ 是 $g$ 的周期；代回方程，$b$ 亦为周期。$\log2/\log3$ 无理，连续性迫使 $g$ 是常数 $U_\infty/K=-a$。这证明每条原半径列的轴比都趋于同一幂律，即 $h_{\lfloor un\rfloor}/h_n\to u^{-a}$ 对 $0<u<\infty$ 局部一致。特别地 $a$ 无歧义。用[原轴谱的壳估计及归一化](axial-mass-determinant.md)排除接触项并固定协方差；三维反射电流上盖给 $a\le1/2$。反向，协方差唯一时，轴比局部一致收敛到同一幂律。将 $U(t)$ 用分部积分写成 $-\int k'(u)[f(t+u)-f(t)]du$ 即得 $U(t)\to-aK$，由 (3) 完成等价。$a=0$ 时本单元的有限谱刚性还给完整无质量高斯自由场。[粗轴距与正质量谱](axial-dilation-ratio.md)

## 尾和决定振幅

在协方差唯一的分支，局部一致轴比给
$$
 K^{-1}\int k(u) f(t+u)\,du=f(t)-aK^{-1}\int uk(u)\,du+o(1).
$$
左端导数为 $U(t)/K$。从固定起点积分，$\log(e^{at}H(e^t))$ 于是等于常数加 $K^{-1}\int^t[U(s)-U_\infty]ds+o(1)$。由 (3) 及分格的可和尾误差，这个积分在 $t=\log N$ 处等于 $\sum_{n\le N}(S_n-S_\infty)/n$ 加常数及 $o(1)$。这证明 (2)。例如 $\sum (1+\log n)|c_n|/n<\infty$ 自动选择全部半径的正有限振幅。这里估计的是实际轴读数的有符号曲率；早先 $\sum |E_n-\lambda|/n<\infty$ 的充分条件用到了预先选定的 $\lambda$。

轴比正则变化、点态径向核误差和小壳一致可积性还给，固定纯幂 $N^{-(5-a)/2}\sum_x \psi(x/N)\sigma_x$ 的方差为 $(C_\psi+o(1))N^a h_N$，其中 $C_\psi=\iint\psi(x)\psi(y)|x-y|^{-1-a}dx\,dy>0$。所以 (2) 的每个有限聚点都给一列固定归一化的非零场，并可再抽出所有固定混合矩收敛的子列。若方差趋零则场归零；若方差无界趋于无穷，则由四阶矩上盖和 Paley–Zygmund 排除紧性。任一非零紧极限都需有进一步正有限的方差聚点。

## 单边符号排除边际二点指数

若
$$
                  \sum_{n\ge2}\frac{\log n}{n}(-c_n)_+<\infty,    \tag{5}
$$
则已证 $U$ 有有限极限，且 $U(t)-U_\infty\le\int_t^\infty(-D(s))_+ds$。由 (5) 及分格估计，$\int^\infty[U(t)-U_\infty]_+dt<\infty$。结合振幅式的积分形式，$N^a h_N$ 必趋于有限非负极限。反向符号的对称命题是：若 $\sum (\log n)(c_n)_+/n<\infty$，则 $N^a h_N$ 有严格正有限极限或趋于正无穷。

因此采用相邻单元的原格折叠壳结论 $\limsup_N N^{3/2}G_N=\infty$ 后，(5) 强制 **$p_*=1+a<3/2$ 且全尺度协方差唯一**。特别是仅证三个原轴点最终满足 $h_{2n}\le h_n^{1-\theta}h_{3n}^{\theta}$ 已足够。确实，$a=1/2$ 时 $N^a h_N=N^{3/2}G_N$，与刚证的有限极限冲突。于是边际分支必须有 $\sum (\log n)(-c_n)_+/n=\infty$。若还能独立验证 $nG_n\to0$ 且曲率的两侧对数一阶矩均有限，则 $a=0$ 也被排除，得到真正的内点 $0<a<1/2$ 和固定纯幂的正有限振幅。原格的常距离轴向对数凸性作用在 $n$ 上；(5) 涉及 $\log n$ 上弦的负部，本篇没有验证它的实际可和性。[邻单元的全尺度边际振幅及其输入](https://github.com/TheorySwampland/ising-model-cache/blob/2467757261e98671404edc2fefc2df05cc296e83/research/critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)

还可在一侧曲率的对数一阶矩有限、另一侧发散时选定振幅的端点。若 (5) 成立而 $\sum (\log n)(c_n)_+/n=\infty$，则对 $D$ 的正负部作 Tonelli 积分，$\int_{t_0}^T[U(s)-U_\infty]ds\to-\infty$，从而 $N^a h_N\to0$。在这种情形，只需已发表的反射电流下界便可排除 $a=1/2$：若 $G_n=o(n^{-3/2})$，由壳层上盖有 $\chi_{4n}=o(n^{3/2})$ 且 $\sum_{k\le2n} kG_k=o(\sqrt n)$，与 $1\lesssim G_n(\chi_{4n}+n\sum_{k\le2n}kG_k)$ 矛盾。对称地，若只有正部的对数一阶矩有限而负部的发散，则 $N^a h_N\to\infty$；由于 $h_N$ 受红外界一致控制，这迫使 $a>0$。这两条严格端点排除不需要全尺度边际振幅的发散输入。[反射电流及径向壳比较](axial-current-window.md)
