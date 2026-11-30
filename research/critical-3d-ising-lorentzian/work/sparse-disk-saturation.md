# 用稀疏切片上的正钉点检验三枚远磁源的饱和

在三维最近邻精确临界无限自由态中，取一个原 SQ 记录 $R$，写 $h=q(n_R)$、$n_R\asymp16R$、$H=R^{3/2}h$、$L=1+\log B_{\lfloor R^{1/25}\rfloor}$。$B_s=\sum_{|x|_\infty\le s}G(x)^2$。在两枚有固定宏观间距的小圆盘中选非零非负光滑形状。第一枚的格点概率权为 $\mu_x$，第二枚为 $\pi_y$，均按各自格点和归一，且各点权不超过 $C/R^2$。两盘可在同层，也可置于相差固定倍数 $R$ 的整数层；固定几何放在 SQ 内区，使两盘点对都满足 $G(x-y)\asymp h$。置
$$
 F=h^{-1/2}\sum_x\mu_x\sigma_x,\qquad
 V=h^{-1/2}\sum_y\pi_y\sigma_y,\qquad D=-\kappa(F,V,V,V).
$$
这些磁化与原方差规范只差有正常数上下界的因子，且 $c\le E(FV)\le C$。[SQ 磁化及切片行和](ordered-packet-supply.md)

独立于自旋，从第二个盘按 $\pi$ 有放回抽 $Y_1,\ldots,Y_n$，只把这些点固定为正。记 $M_Y=E[F\mid\sigma_{Y_1}=\cdots=\sigma_{Y_n}=+]$，重复的钉点只固定一次。所有 $n\ge1$ 均有
$$
 c\, E_Y[M_Y^{-2}]\le D+C/n+C/(h n^2),\qquad
 M_Y\le C n\sqrt h . \tag{1}
$$
其中 $D$ 只用两枚固定磁盘。令 $a_R=\max\{1,\sqrt L/H\}$。对每个固定 $0<\delta<1$，全体 $n$ 分别满足
$$
 \mathbb P_Y\!\left(M_Y\ge c_\delta\min\{n\sqrt h,\ a_R\}\right)
 \ \ge 1-\delta . \tag{2}
$$
即使钉点数趋于无穷，(1) 也不依赖于有限外场强度的近似。它给实际几何一个检验。若在某列 SQ 记录选 $n\sqrt h\to\infty$，并以固定正概率有 $M_Y\le C_0$，则 $D$ 有正常数下界。检验允许 $n=o(R^2)$，甚至只须比 $h^{-1/2}$ 多任意慢的发散倍数。以往已将独立 Poisson 正钉的整条记录与有限外场的倾斜律比较；这里对固定样本数直接计三枚远标记的重合，无需移植其增长时窗假设。[此前的独立正钉与外场](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-poissonization.md)

## 三枚远端标记的重合费用

固定样本表，令 $V_Y=(n\sqrt h)^{-1}\sum_{j=1}^n\sigma_{Y_j}$。每个样本表均有 $E(FV_Y)\ge c$。沿 $tV_Y$ 施正实外场，$t\to\infty$ 时 $E_tF\to M_Y$。对这张表应用混合 Lee–Yang 有理下界 $E_tF\ge C_Y t/(1+D_Yt^2/(6C_Y))$，其中 $C_Y=E(FV_Y)$、$D_Y=-\kappa(F,V_Y,V_Y,V_Y)$。对 $t$ 最优化并用 GKS 单调，得 $D_Y\ge3 C_Y^3/(2M_Y^2)$。本式允许 $V_Y$ 本身的方差很大。[混合源的正谱估计，MR1–MR4](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

在 $E_Y D_Y$ 中三个独立的抽样指标都不同时，它们按 $\pi^{\otimes3}$ 分布，贡献为 $(n)_3D/n^3$。两个指标相等时用 $-\kappa(F,\sigma_y,\sigma_y,\sigma_z)=2E(F\sigma_y)G(y-z)$。两盘分离给 $E(F\sigma_y)\le C\sqrt h$，同一盘上 $\sup_y\sum_z\pi_z G(y-z)\le C h$，来自二维切片中可积的 SQ 包络 $C h(R/(1+|y-z|))^{3/2}$。乘远端的 $h^{-3/2}$ 后，单项有常数上界。三个指标相等时 $-\kappa(F,\sigma_y,\sigma_y,\sigma_y)=2E(F\sigma_y)$，单项至多 $C/h$。这些重复包括独立抽到同一格点的情形；在不同样本指标的求和中已经自动按原分布计入。故
$$
 E_Y D_Y\le D+C/n+C/(h n^2).
$$
这证明 (1) 第一式。逐个置正时，若下一点已固定，$F$ 的增量为零；否则它等于当前有正钉测度的 $\operatorname{Cov}(F,\sigma_{Y_j})/(1+E\sigma_{Y_j})$。分母至少为一，分子由任意场的格点协方差上界、去钉后的 GKS 增大及第一盘非负权，不超过零场 $E(F\sigma_{Y_j})\le C\sqrt h$。求和得另一式。[Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243)

## 为尖锐圆盘支付显式四点界

在这两张切片的行核上盖下，$D\le C$ 由四点极小配对得到。更精细地，四枚格点两两至少距 $d=\lfloor R^{1/2}\rfloor$ 时，对树图用 $C/L$ 的改进。每条未归一化盘势 $J_\pi(z)=\sum_y\pi_y G(z-y)$ 在距盘中心 $O(R)$ 的全部三维点至多 $C h$。有限倍的近场用二维壳和；壳外点到盘全部点宏观分离时用 MMS。对 $|z|>C_0R$ 的根，滑动红外与 $\chi_R\asymp R^3 h$ 给 $J_\pi(z)\le C R h/|z|$。第一盘相同。四条势相乘求和、再乘 $h^{-2}$，树图总价至多 $C R^3 h^2=C H^2$。[加权共同访问的四点树图](bubble-weighted-intersection.md)

唯一可能的近碰在三枚远端内部。例如 $|y_1-y_2|\le d$ 时，用极小配对中的 $2G(x-y_1)G(y_2-y_3)$，先求 $y_3$，再对 $y_1,y_2$ 用盘权的近碰概率 $C(d+1)^2/R^2$。故
$$
 D\le C e_R,\qquad e_R=\min\{1,R^{-1}+H^2/L\}.
$$
对 SQ 记录，$H\ge c$、$h\le C/R$、$B_R\le CR$，于是 $e_R\gtrsim h$，且 $e_R^{-1/2}\asymp a_R$。由 (1) 及 Markov 不等式，
$M_Y^{-2}\le C_\delta(e_R+1/n+1/(h n^2))$ 以所需概率成立。中项由另两项按算术几何平均吸收，得到 (2)。

还可令 $m^+_{\lfloor c_0R\rfloor}$ 为精确临界正边界立方盒的中心磁化，其中 $c_0>0$ 选到第一盘各点周围半宽 $c_0R$ 的盒均避开第二盘。最近邻条件分解与正边界最大性给 $M_Y\le m^+_{\lfloor c_0R\rfloor}/\sqrt h$。取 $n$ 足够大在 (2) 得到
$$
 \chi_R\big(m^+_{\lfloor c_0R\rfloor}\big)^2
       \ge c\,\max\{H^2,\,1+\log B_{\lfloor R^{1/25}\rfloor}\}. \tag{3}
$$
这是原 SQ 子列上的接线 FK 一臂下界。只用 $q(R)$ 的纯幂计数会漏掉第二项。在 $H$ 有界的尺度或 $H^2=o(L)$ 的尺度上，仅给一个分离磁盘中稀疏的格点置正就能在第一盘产生发散的归一化均值。原格中的磁场响应并不要求整张外表面置正。

最后，若 (1) 右方的两项重合费用趋零、而有正概率 $M_Y\le C_0$，则 $D\ge c_1>0$，进而得到四个不同的宏观原磁源。用上段同一近碰估计，三枚远标记中任意两枚相距小于 $\rho R$ 的总负四点质量至多 $C\rho^2$。先选固定 $\rho$ 使其小于 $c_1/2$，再以足够小的有限个光滑片分割第二盘。在互相距离至少 $\rho R$ 的标记上，只需三片支撑彼此有正宏观间距的组合；总质量的正下界和有限项选择使某一固定组合沿子列保有正常数。第一盘本来已分离。切片连续性可把各枚固定源向原时间方向平滑一个足够薄的固定宽度，仍保正量，于是满足原方差归一化场的非高斯判据。目前 (1)–(3) 并未证明这种稀疏钉点响应的有界概率。[切片到普通体磁化](sharp-time-trace.md)
