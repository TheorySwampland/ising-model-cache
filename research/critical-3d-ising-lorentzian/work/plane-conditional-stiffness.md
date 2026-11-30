# 一张真实平面的条件耦合与每个倍频区间的损失

令 $S_0$ 是三维临界 Ising 的完整时间零层。固定不同平面格点 $x,y$，以 $\eta$ 记该层除 $x,y$ 外的自旋，$p_{ab}(\eta)=P(\sigma_x=a,\sigma_y=b\mid\eta)$。定义该条件二自旋表中的耦合

$$
 K_{xy}(\eta)=\tfrac14\log\frac{p_{++}(\eta)p_{--}(\eta)}
                                      {p_{+-}(\eta)p_{-+}(\eta)} .
$$

FKG 格条件和单格有限能给 $0\le K_{xy}\le C$。设 $z=y-x$，$D_1(z)=G(0,z)-G(2,z)$。取 $|x-y|_\infty$ 大于一个固定的格距，则有

$$
 \begin{aligned}
 D_1(z)&=E\operatorname{Cov}(\sigma_{1,x},\sigma_{1,y}\mid S_0)\\
 &=4v^2 E_\eta\!\left[\cosh(\beta_c H_x)\cosh(\beta_c H_y)
          \sqrt{p_{+-}p_{-+}}\,(e^{2K_{xy}}-1)\right],
 \qquad v=1/\sinh(2\beta_c),\quad H_x=\sum_{w\sim_{\rm sp}x}\sigma_w . \tag{1}
 \end{aligned}
$$

所有条件均在零外场的原平面边际下取。特别地，$D_1(z)\asymp E K_{xy}$，比较常数不随 $z$ 变化。一部分已知的单点边界影响可以由平面上的两个条件概率比直接读取。[单格边界翻转及其未来影响](plane-flip-response.md)

## 条件两点表与法向二阶差

在有限横截面圆柱中，给定 $S_0$ 后两侧独立且互为反射，故 (1) 第一行由全协方差公式得到。设 $J_x=T^{-1}Z_xT-TZ_xT^{-1}=2v Z_x\cosh(\beta_c H_x)X_x$，其中 $X_x$ 翻转该格自旋。由真空方程

$$
 \langle J_x\Omega,J_y\Omega\rangle
       =\langle Z_x\Omega,(T^{-2}+T^2-2) Z_y\Omega\rangle .
$$

只要 $x$ 不在 $T^{-2}Z_yT^2$ 的固定微观支撑内，两者对易，真空上的负两步项恰等于正两步项。因此左边等于 $-2D_1(z)$。另一方面，此时 $H_x,H_y$ 均由 $\eta$ 决定。直接对 $s_x,s_y$ 求和，除去 $4v^2\cosh(\beta_c H_x)\cosh(\beta_c H_y)$ 后的内积为 $2E_\eta[\sqrt{p_{+-}p_{-+}}-\sqrt{p_{++}p_{--}}]$，还原即得 (1)。每个 $p_{ab}$ 都有共同正下界，遂得与 $E K_{xy}$ 的比较。固定两格时，临界唯一性及任意共同外场的远边界影响估计允许先用固定有限窗逼近条件两点表，其后耗尽圆柱。也可用同一层边际的单点条件概率之比确定两点表。上述有限能下界保证这些比值稳定。[原转移的有限支撑共轭](rotation-spectral-reserve.md) · [原平面条件核的热力学极限](plane-flip-response.md)

无论 $A_c$ 是否为零，对全部横向方向一致有

$$
               |z|_2^3 D_1(z)\longrightarrow 2A_c. \tag{2}
$$

为验证这个固定时间层的系数，令 $e$ 是时间单位向量，$w$ 是 $z$ 的主横向坐标单位向量，$D_v=\tau_v+\tau_{-v}-2$。对 $v=w,w+e,w-e$，在 $(h,z)$、$h=0,1$ 附近，$v$ 有足够大的径向投影。允许法向上的正转移给所有固定阶差 $|\Delta_v^jG|\le C_j|z|^{-1-j}$。令 $R=|z|_2$ 并沿 $z/R$ 收敛的子列。用三阶差把 $R^3D_vG$ 与步长 $\epsilon R$ 的放缩二阶中心差相比较，误差至多 $C\epsilon+o(1)$。由 $R G(\lfloor Rq\rfloor)\to A_c/|q|_2$ 的穿孔紧集一致收敛，再令 $\epsilon\downarrow0$，得未平移及任意固定层平移后的极限均为 $\partial_v^2(A_c/|q|_2)$。在

$$
 2D_e=D_{w+e}+D_{w-e}-2D_w-D_wD_e
$$

中，$R^3 D_wD_eG$ 趋零，因为三枚相邻时间层的 $D_w$ 有相同极限。因此 $R^3D_eG(h,z)\to -A_c$ 于 $h=0,1$。时间反射给 $D_1(z)=-D_eG(0,z)-D_eG(1,z)$，证明 (2)。[各阶法向差与固定平移](rotation-spectral-reserve.md)

由二维格点壳求和，实际有

$$
 \lim_{R\to\infty}\sum_{R<|z|_2\le2R}|z|_2D_1(z)=4\pi A_c\log2,
 \qquad
 \lim_{R\to\infty}\frac1{\log R}\sum_{1\le|z|_2\le R}|z|_2D_1(z)=4\pi A_c . \tag{3}
$$

于是只需原平面边际的 $\sum_{R<|z|\le2R}|z|E K_{0z}$ 沿一列趋零就可推出 $A_c=0$。条件耦合加权一阶矩若有限也足够。另一方面其普通零阶矩总是有限，由 (1) 和已知 $\sum_zD_1(z)=F_1<\infty$ 得到。普通可和性仍允许 (3) 中每个对数壳都留下正常数。

## 倍频损失的真实预测方差

令 $P$ 为从一层到下一层的平稳可逆 Markov 算子。先在有 $V$ 个横向格点的圆柱，令 $S(s)=\sum_x s_x$。偶数 $n\ge2$ 时，定义全层已知时的有符号未来预测

$$
 B_n=\frac1{nV}\operatorname{Var}\!\left(
      E[S_{n/2}-S_{3n/2}\mid S_0]\right).
$$

在零横动量的原 Stieltjes 测度中，$t=r^{-1}+r-2$，由转移直接给

$$
 B_n=\int r^n(1-r^n)\frac{1-r^n}{n(r^{-1}-r)}\,d\nu(t),\qquad
       \tfrac14(F_{2n}-F_{4n})\le B_n\le\tfrac12(F_n-F_{2n}). \tag{4}
$$

在 $r=1$ 被积函数取连续值零。这里 $F_j=\int r^j d\nu$。确实 $E[S_{n/2}-S_{3n/2}\mid S_0]=P^{n/2}(1-P^n)S$。比值 $(1-r^n)/(n(r^{-1}-r))$ 至多 $1/2$；由几何和至少为 $r^n/(1+r)$，给出 (4) 两边。先在每个冷侧固定温度取横向极限，再令温度趋临界，连续有界的积分即确定临界 $B_n$ 与同一结论。这种定义保留了全平面的条件预测；没有对无穷平面上未归一化的总自旋直接取方差。[轴向谱的极限顺序](rotation-spectral-reserve.md)

因此 $\sum_j B_{2^j}<\infty$ 是原模型的必要结论。对任意中心化的实平面试探 $Y$，Cauchy–Schwarz 给有限柱下界

$$
             B_n\ge\frac{(V^{-1}E[Y(S_0)(S_{n/2}-S_{3n/2})])^2}
                                {n V^{-1} E Y(S_0)^2} . \tag{5}
$$

例如若能在所有充分大的 $n=2^j$ 给出真实 $B_n\ge c F_{2n}^2/j$，尾的可和性将迫使 $A_c=0$。单点翻转给出的 $D_n$ 本身在 $A_c>0$ 时容许极限 Poisson 分布，其首项在 (5) 的均匀磁化预测差中抵消。本文得到的是平面上确切的条件耦合总和与可求和的真实非线性预测方差。尚未从原测度推出 (3) 的壳消失或 (5) 所需的不可和下界。
