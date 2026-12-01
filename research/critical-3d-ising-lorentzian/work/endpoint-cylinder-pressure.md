# 在上端点用实测的磁振幅估计热迹

令 $p_*=\liminf[-\log q(n)]/\log n=3/2$，$q(n)=G(ne_1)$ 为原临界轴向二点，令 $M_n=2+\max_{1\le j\le n^2}j^{3/2}q(j)=n^{o(1)}$。对任意有限自由横截面 $\Gamma$ 和整数 $n\ge3$，原最大本征值归一到一的圆柱热迹满足
$$
    \log P_\Gamma(n)\le
       C|\Gamma|\,\frac{M_n^4\log(2+n)}{n^2}.                         \tag{1}
$$
因此截面边长至多 $C_0n$ 时，固定宏观能窗 $n H_\Gamma\le A$ 内的总态数至多 $\exp[A+C_{0}'M_n^4\log(2+n)]$。若轴向包络 $q(n)\le Cn^{-3/2}$ 在全尺度成立，这个态数只随 $n$ 多项式增长，热态的 von Neumann 熵为 $O_{C_0}(\log n)$。估计允许端点的磁振幅随尺度振荡。

## 用真正的冷侧锐长度积掉一份对数

沿用物理降温 $\tanh\beta(u)=e^{-u}\tanh\beta_c$，令 $I(r)=\int_0^\infty q_{\beta(u)}(r)\,du$。写 $M=2+\max_{j\le r^{3/2}}j^{3/2}q(j)$。在 $r\to\infty$ 的原模型有
$$
                    I(r)\le C\, M^4 r^{-3}\log(2+r).                  \tag{2}
$$
在固定近临界温区，$du$ 与 $|d\beta|$ 可比，以二幂 $l$ 将冷态磁化率 $\chi$ 分在 $[l^{3/2},(2l)^{3/2}]$。先取 $l\le r^{5/4}$。在半径 $l$ 内用端点包络，在外面用 MMS 支付一条磁腿，得 $B_\beta=\sum_z G_\beta(z)^2\le C M^2\log(2+l)+CMl^{-3/2}\chi$。Aizenman–Fernández 热微分估计给该温段宽度至多 $C M^2 l^{-3/2}\log(2+l)$。远离临界的紧温区和大 $u$ 的指数尾沿用原薄膜估计。[原热微分及降温积分 (8)](film-pressure-bound.md#在原轴向磁腿上支付降温积分)

在这同一温段，锐长度满足 $L(\beta)\le C M^{2/3}l$。确实在 $k\le c\min\{L(\beta),r^{3/2}/10\}$，原冷侧点态下界的分母 $\chi_{4k}(\beta)+k\sum_{j\le4k}(j+2)q_\beta(j)$ 至多 $C M k^{3/2}$。用 MMS 在内盒求和，得 $\chi\ge c M^{-1}\min\{L(\beta),r^{3/2}/10\}^{3/2}$。截断端不可能先达到，因为 $M=r^{o(1)}$ 而 $\chi\le C r^{15/8}$。由见证盒的 Simon–Lieb 迭代，留给最后一腿至少 $r/2$ 后有 $q_\beta(r)\le C M r^{-3/2}\exp[-c r/(M^{2/3}l)]$。把它乘上各段宽度，用
$$
 \sum_{l\ {\rm dyadic}}l^{-3/2}\exp[-c a/l]\le C a^{-3/2},\qquad
 a=r/M^{2/3},
$$
就给 $CM^4r^{-3}\log(2+r)$。剩余 $\chi\ge c r^{15/8}$ 的温区宽度至多 $r^{-15/8+o(1)}$，这是端点的真实 $\chi(\beta_c-t)=t^{-1+o(1)}$。该区 $q_\beta(r)\le M r^{-3/2}$，足以吸收。以上仅在实际冷侧积分中用锐长度；每个格点二点仍是零场原耦合下的读数。[冷侧点态、锐长度和端点磁化率 (1)、(6)–(7)](critical-field-alternative.md#支付冷却所需的有限距离)

原二重覆盖热迹式给 $\log P_\Gamma(n)\le C|\Gamma|n\sum_{j\ {\rm odd},j>0}I(jn)$。在 $j\le n^{1/4}$ 上，(2) 的磁振幅由 $M_n$ 支付，且 $\log(2+jn)\le C\log(2+n)$。其余项用 (2) 已有的 $I(r)\le C_\epsilon r^{-3+\epsilon}$，取固定小 $\epsilon$ 后，总和为 $o(n^{-3})$。这证明 (1)。态数来自每个所数态对迹的贡献至少为 $e^{-A}$。凸性给 $n\,\operatorname{Tr}(\rho_n H_\Gamma)\le 2\log P_\Gamma(\lfloor n/2\rfloor)$，再加 $\log P_\Gamma(n)$ 便是热熵；固定少数小整数可扩大常数。[原圆柱双覆盖和热迹 (4)、(7)](film-pressure-bound.md) · [各态的三份局部热读数 (2)、(4)](cylinder-thermal-tag-entropy.md)

## 实际磁骨架的对数宽度

取尺度 $R$、$m=|\Gamma|$。当 $n_0=\lceil K\sqrt{m}\,M_R^2\sqrt{\log(2+R)}\rceil\le R$，在 (1) 取 $n=n_0$，$K$ 固定且充分大即令 $P_\Gamma(n_0)-1\le1/2$，故原谱隙至少为 $c/n_0$。若 $q(r)\le Cr^{-3/2}$，也可直接取 $n_0=\lceil K\sqrt{m\log(2+m)}\rceil$，得到对所有 $\Gamma$ 成立的隙下界 $c/\sqrt{m\log(2+m)}$。

把该隙放入[真实磁骨架前缀与管投影 (1)–(6)](thermal-neck-width.md)。例如在原折叠端点试验中，先取任一 $0<\eta<1$、$\epsilon>0$。对同一条真 $x0$ 骨架的所有首次访问点 $u\in Q_{AR}$，在 $R^\eta\le L\le\min(R,|u|_\infty/2)$ 的随后首达段上，同时排除由 $k$ 条任意方向直管所作的覆盖，只要宽度 $W\ge1$ 满足
$$
             W\le\frac{L}{k^3 M_R^4[\log(2+R)]^{3+\epsilon}} .          \tag{3}
$$
失败事件的未归一原磁通量比 $R$ 的每个负幂都小。确实投影截面有至多 $CkL W$ 站，故对应 $n_0\le C L/[k(\log R)^{1+\epsilon/2}]$。每个候选的首达权至多 $\exp[-c k(\log R)^{1+\epsilon/2}]$，吸收至多 $\exp[C k\log R]$ 个格点管族和全部初根、标边、半径、管数。各 $k,L$ 只须取所准许的最大宽度，多一格可倍增常数。(3) 给出了用同一实际二点振幅表示的分辨率，适用于有正常数总磁通量的原折叠试验。

全格中一条普通 $xy$ 有源电流的整条磁骨架可进一步省去首达面的计数。取 $|x-y|_\infty=R$，$W\ge1$，$2\le T\le cR$，考察骨架是否落在某条任选直线的宽 $W$ 邻域中。则
$$
 \Pr^{xy}(\text{整条磁骨架留在某一宽 }W\text{ 的直管中})
 \le C M_R^2\!
 \left[T^{-3/2}+
  \exp\!\left(-\frac{c\sqrt{R/W}}{T M_R^2\sqrt{\log(2+R)}}\right)\right].
                                                                         \tag{4}
$$
只需处理 $W\le R/10$。若骨架离开 $Q_{TR}(x)$，六面反射给未归一权至多 $C q(cTR)$；分母 $G(x,y)\ge c M_R^{-1}R^{-3/2}$ 来自临界点态下界与 MMS。若留在盒中，因管同时接近 $x,y$，其在该盒内的部分距确定的 $xy$ 直线至多 $C T W$。沿 $y-x$ 的主坐标取转移，横向投影面积至多 $C T^2 R W$。无需再选轴或枚举出口。分出至少 $R/2$ 步用于谱隙；其余整步用 Cauchy–Schwarz 及奇谱给至多 $\sqrt{g_\Gamma(x,x;\lfloor R/2\rfloor)g_\Gamma(y,y;\lfloor R/2\rfloor)}\le Cq(\lfloor R/2\rfloor)$，这里 $x,y$ 在 $g_\Gamma$ 中表示各自的横坐标。代入上述下界的分母即得 (4)。当所需 $n_0>R$，右侧的指数为有界量，扩大常数即可。反射界只用在未删的全格，(3) 才在已揭露的随机余图逐图估计。[原磁骨架的六面反射及其归一](wire-tortuosity.md#在宏观比例半径依次越过指定的倾斜平面)

特别地，若 $M_R$ 有界，$W=o(R/\log R)$ 时可选充分缓慢增长的 $T$，使任意方向整管的概率趋零。对坐标方向整管，投影面积直接为 $C W^2$，省去 $T$ 和出盒费用，$W=o(R/\sqrt{\log R})$ 即有同一结论。这些概率和 (3) 都约束磁腿的几何；达到固定宽高比、或使两条所需源腿的相遇概率有统一正下界，仍需新的估计。
