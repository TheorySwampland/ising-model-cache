# 同一体积门槛的负矩与指定带内的实际穿越

取三维精确临界无限自由 FK–Ising 根簇，$N=|C(0)|$，给定簇在其中均匀取 $Z$，$F(m)=\Pr(N>m)$。只设 $F(m)\le C m^{-\alpha}$，其中 $1/5\le\alpha\le1/3$。记
$$
 D=3/(1+\alpha),\quad p=6\alpha/(1+\alpha),\quad
 \gamma=3-p=2D-3,\quad r=m^{1/D},\quad
 h_m=m^\alpha E[Y^{-\gamma};N>m],\qquad Y=(1+|Z|)/N^{1/D}.
$$
固定 $b>1$，记 $a_m=m^\alpha\Pr(m<N\le bm)$。以 $X_m(L)$ 计**完整体积在 $(m,bm]$**、同时接触 $B_r$ 和 $B_{Lr}^c$ 的不同原 FK 簇，$L\ge2$，$B_s=[-s,s]^3\cap\mathbb Z^3$。对每个 $a_m>0$ 和整数 $k\ge0$ 有
$$
 \Pr(X_m(L)\le k)\le
 C_b a_m^{-2}\big[h_m^{2/5}+k h_m\big]+C_b L^{2D}h_m .              \tag{1}
$$
常数与 $m,L,k$ 无关。在任何 $a_m\ge\eta>0$、$h_m\to0$ 的体积列上，取 $k_m h_m\to0$、$L_m^{2D}h_m\to0$，以趋一概率有超过 $k_m$ 枚该体积带的真实不同簇穿到 $L_m r$ 之外。低谷只在 $m$ 这一个门槛测量，较小体积的簇可以在同一窗的磁方差中占固定份额。相邻稿由全体积的磁化率读数得到穿越数。此处将删簇方差限制在已过门槛的簇上，得到对应于固定振幅加权尾的单门槛估计。[自然体积穿越估计 (1)](../../critical-3d-ising-uniqueness-fk-geometry/work/natural-volume-crossing.md) · [两倍率加权尾判据](cluster-flux.md)

## 大体积簇在盒内的点对

写 $s_C(U)=|C\cap B_{Ur}|$，$U\ge1$。根平移平均与簇内均匀抽点给出，对任意 $A\ge1$，
$$
 E\sum_{m<|C|\le A m}s_C(U)^2
 \le |B_{Ur}| E[N;\ m<N\le A m,\ 1+|Z|\le C U r]
 \le C m^2 U^{2D} A^\alpha h_m .                                    \tag{2}
$$
第二步用了 $N=(1+|Z|)^\gamma N^\alpha Y^{-\gamma}$ 和 $3+\gamma=2D$。盒内的每个有序对在第一步都可由其第一站作根。对更大体积，只需在内盒 $U=1$ 计算。取 $s_C=s_C(1)$，有
$$
 E\sum_{|C|>A m}s_C^2
 \le (|B_r|F(A m))^{2/3}(E\sum_C s_C^4)^{1/3}
 \le C m^2 A^{-2\alpha/3}.
$$
这里局部磁化方差至多 $C r^{2D}=C m^2$，四矩由簇着色与 Ising 四点配对控制。这两项都只用给定的体积尾上盖。[球方差及大体积截尾](cluster-distance.md) 在 $h_m\le1$ 取 $A=h_m^{-3/(5\alpha)}$；$h_m>1$ 时用总方差。得到
$$
             E\sum_{|C|>m}s_C^2\le C m^2 h_m^{2/5}.                   \tag{3}
$$

## 带内占点与穿越不足的概率

令 $W=\sum_{x\in B_r}\mathbf1_{m<|C(x)|\le bm}$，则 $EW=|B_r|m^{-\alpha}a_m\asymp m a_m$。在指定完整原簇后的自由余域中，删除该簇只使任一超可加非负簇权总和的期望下降。故门槛和 $W_j=\sum_C s_C\mathbf1_{|C|>j}$ 满足
$\operatorname{Var}W_j\le E\sum_{|C|>j}s_C^2$。这是完整自由簇的删除恒等式。用 $W=W_m-W_{bm}$ 及 (3) 得 $\operatorname{Var} W\le C m^2 h_m^{2/5}$，故 $W<EW/2$ 的概率至多 $C a_m^{-2}h_m^{2/5}$。[删簇方差原式 (2)](../../critical-3d-ising-uniqueness-fk-geometry/work/deterministic-fk-dust.md)

如有一枚带内簇全含在 $B_{Lr}$，它对该盒的带内点对和贡献超过 $m^2$。由 (2) 其概率至多 $C_b L^{2D}h_m$。排除该事件后，所有碰内盒的带内簇都真正穿出外盒。若至多有 $k$ 枚，则 $W^2\le k\sum_{m<|C|\le bm}s_C^2$。在 $W\ge EW/2$ 上用 (2) 取 $U=1,A=b$，剩余概率至多 $C_bk h_m/a_m^2$。相加得到 (1)，也覆盖 $k=0$。

## 正性只需控制一个体积带

若 $F(m)\asymp m^{-\alpha}$，取固定而充分大的 $b$，则 $a_m\ge\eta>0$ 于所有大 $m$。因此只要对某些固定的 $L\ge2,k,\delta>0$ 有 $\Pr(X_m(L)\le k)\ge\delta$ 于所有大 $m$，(1) 即给 $\liminf h_m>0$。由[加权尾下极限的双侧二点判据](cluster-flux.md)，可得各方向 $G(x)\asymp |x|^{-p}$。同一结论只要求尾上盖及指定带的 $a_m\ge\eta$，容许 $a_m$ 振荡。点态固定振幅仍要控制 $h_m$ 的极限及跨阈值差分。

若已知**全部体积**的穿越数分位点在固定倍率上有界，则还能控制整个大簇的空间逃逸。相邻稿给原自由一臂 $\pi(R)\le C\sqrt{\chi_R/R^3}$。体积尾上盖与局部四矩给 $\chi_R\le C R^{3-p}$，所以令 $T=\max_{x\in C(0)}|x|_\infty$ 有
$$
 \Pr(T>L m^{1/D}\mid N>m)\le
             \frac{C L^{-p/2}}{m^\alpha F(m)} \qquad(L\ge1).           \tag{4}
$$
在 $F(m)\asymp m^{-\alpha}$ 下，这是倍率层的紧性，可与[大簇内部小球估计](cluster-mass-bound.md)一起控制远端和近端。在仅有上盖时，选 $L\asymp[m^\alpha F(m)]^{-2/p}$（常数取大，使 (4) 至多为一半），用 $Y\le C L$ 于 $N>m,T\le Lr$，还得到 $h_m\ge c[m^\alpha F(m)]^{1+2\gamma/p}$。[全部体积的穿越分位点与一臂界 (2)](../../critical-3d-ising-uniqueness-fk-geometry/work/natural-volume-crossing.md)

这些分位点是原 FK 几何尚须估计的量。在各自前提下，(1) 只检测一个选定的完整体积带，(4) 才使用所有体积的穿越数。
