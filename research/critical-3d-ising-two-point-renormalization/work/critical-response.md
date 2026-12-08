# 用两次稀有交点失败估计临界等温线

写 $B_r=\sum_{|x|_\infty\le r}G(x)^2$。在仍待排除的 $p_*=3/2$ 分支，令
$$
 g(s)=\sup_{r\in\mathbb N,\ r\ge e^s}
        \frac{\log(2+B_r)}{\log r}.
$$
此时 $B_r=r^{o(1)}$，故 $g(s)\to0$。设 $n_H=\log\log(1/H)$。原临界齐次磁化在每个充分小场满足
$$
 \frac{M(H)}{H^{1/3}}\ \ge\
 c\left(\frac{n_H}{1/\log n_H+g(n_H-2)}\right)^{1/3}.                \tag{1}
$$
特别是 $M(H)/(H^{1/3}n_H^{1/3})\to\infty$。若 $\log(2+B_r)\le C\log r/\log\log r$ 于所有充分大 $r$，则右侧至少为 $c'(n_H\log n_H)^{1/3}$。该条件容许 $\log B_r$ 超过 $\log\log r$ 的每个固定次幂；在这种增长形态下，[按平方和上指数 $z$ 的多环界](tree-rate.md)不能独自改进全部小场的 $n_H^{1/3}$。下面用一次带有事件概率的换源误差，把两枚不规则宽环的实际失败率相乘。

## 换源误差中的事件概率

用两份从原点到 $y_1,y_2$ 的有源电流和两份真空组成 $\mathbf P^{0y}$，每份有源电流配一份真空。设 $E$ 是 $Q_s$ 中的事件，$F$ 是 $Q_{N_0}$ 外的事件，远端皆在 $Q_{N_0}$ 外。取 $r=s^6,\ m=s^{16},\ M=m^4,\ N_0=M^{12}$，幂次取整。应用 Panis 的第一层换源，用 $u_i$ 表示 $[m,M]$ 内各自许可正则环上的转换点。若对所有这些 $u$ 有
$$
 \mathbf P^{0u}(E)\le p,\qquad \mathbf P^{uy}(F)\le p',
$$
则
$$
 \mathbf P^{0y}(E\cap F)\le C\{p p'+1/\log s\}.                     \tag{2}
$$
两侧可分别包括独立的辅助标记。只需在各自的标记平均后统一估计 $p,p'$。

为证，记 $x=\mathbf P^{0y}(E\cap F)$。按原文式 (5.4) 给四份电流增添独立真空，并在正则中环的一访指示上构造平均 $U$。定理 5.3 给至少 $c\log s$ 个可用尺度，引理 5.4 给 $E(U-1)^2\le C/\log s$。保持同一事件作 Cauchy–Schwarz，可得
$$
 x\le E[U{\bf1}_{E\cap F}]+C\sqrt{x/\log s}.
$$
在每个转换点，换源好事件上的加权项由式 (5.8)–(5.9) 上盖于分割后的 $\mathbf P^{0u}(E)\mathbf P^{uy}(F)$ 乘转换权，权重和为一。坏事件的加权费用由式 (5.10) 转到同一分割律。一次转换的保护费用为 $O(s^{-1})$，因为外段骨架进入 $Q_r$ 的费用至多 $Cr^2/m$，其余保护事件由 $Cs^2m^+_{\lfloor r/2\rfloor}$、$Cs^2m^+_{\lfloor m/2\rfloor}$ 和 $CM^4m^+_{\lfloor N_0/2\rfloor}$ 上盖。最后一项以原两点下界 $G(u_i)\ge cM^{-2}$ 支付内段的条件连通。端点给加号边界磁化 $m^+_j\le C j^{-1/2}$。这些估计用原文的转换点集，允许任意远端。先对标记条件化作换源，再对两组独立标记积分，上式的主项仍是两个边际失败率的乘积。于是 $x\le pp'+O(s^{-1})+C\sqrt{x/\log s}$，用 Young 不等式得到 (2)。[Panis，定理 5.3、引理 5.4 及式 (5.7)–(5.25)](https://arxiv.org/html/2406.15243v2#S5) · [保护费用的幂次与任意外源](tree-rate.md#一组分离宽环的统一估计)

## 在两枚实际宽环中检测公共点

给定四枚互距大于整数 $d$ 的外源。对任意换源根平移到原点，在两对中各选一枚距离至少 $d/2$ 的远端作 $y_i$。令 $n=\log\log d$，$h=16$，先固定 $K$ 足够大，使 $K/h^2>2(64\cdot12+2)$。为给第二枚宽环和转换点之间留足保护区，取
$$
 w=\min\{\log n,\epsilon_0/g(n)\},\quad
 a_1=\lceil n^{1/8}\rceil,\quad b_1=\lceil e^{nw}\rceil,\quad
 s=\lceil 2 b_1^{h^2}\rceil,\quad
 a_2=\lceil s^K\rceil,\quad b_2=\lfloor d^{1/(4h^2)}\rfloor .
$$
$\epsilon_0>0$ 是在 $K,h$ 后选择的小常数。两个中环分别是 $(a_i,b_i]$，指最大范数半径。各在内侧添 $a_i^{1/h^2},a_i^{1/h}$、外侧添 $b_i^h,b_i^{h^2}$ 两重保护，取整时留一格。第一完整事件位于 $Q_s$ 内，第二完整事件位于 $Q_{N_0}$ 外，且 $M=s^{64}$ 远小于它的内缘。$w\to\infty$ 而 $w\le\log n$，故大 $d$ 时 $a_2\ll b_2$，两枚 $y_i$ 也在 $Q_{N_0}$ 外。

仓内加权相交估计使用
$$
 \Theta_i=\sum_{a_i<r\le b_i}(B_r-B_{r-1})/B_r
                   \asymp\log(B_{b_i}/B_{a_i}).
$$
三维红外给 $B_{a_1}\le C a_1$，而 $B_{b_1}\ge c\log b_1\ge c n w$，所以 $\Theta_1\ge c\log n$。又有 $\log B_{a_2}\le CKh^2 n w\,g(n)\le n/4$，只须初始选 $\epsilon_0$ 足够小。另一方面 $B_{b_2}\ge c\log b_2$，故 $\log B_{b_2}\ge n-O(1)$。这给 $\Theta_2\ge c n$ 以及 $B_{a_2}\ge c n w$。两个增量对给定 $d$ 都存在。[加权增量与两访方差 (3)](../../critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md)

在这两个中环内给每点独立放标记，命中概率 $1-e^{-\lambda}$，$\lambda\ge0$。一个完整环的局部成功事件要求两对“有源加真空”图各有唯一局部穿越分量，且两穿越分量在中环共享一个标点。取 $E,F$ 为两枚环各自的局部失败。在分割后的内段，根均为零，转换点 $|u_i|\ge s^{16}$。在外段的两枚根分别位于 $u_1,u_2$，均在 $Q_M$ 内；远端仍为 $y_i$。这两个分布满足下列同一个加权两访论证。

给中环共同占据点 $v$ 赋权 $1/B_{|v|}$，记和为 $Z_i$。在第一环，源至转换点的远腿比在其保护区内为 $1+O(s^{-c})$。在第二环，$G(y_i-v)/G(y_i-u_i)$ 在中环为 $1+O(d^{-c})$，且 $G(v-u_i)/G(v)=1+O(s^{-c})$。确实原加性梯度与 $G(z)=|z|^{-3/2+o(1)}$ 给 $|\nabla G(z)|/G(z)\le |z|^{-1+o(1)}$，并有 $M=s^{64}\ll a_2^{1/(2h^2)}$、$b_2^{h^2}\le d^{1/4}$。一访等式中每个首腿和末腿于是可按上述相对误差换回共同根的 $G(v)$ 和一。两访上界的两种次序中，同样替换首尾两腿，中间的 $G(v-v')$ 保持原值。用加权两访证明中的逐壳求和，得到 $E Z_i=(1+O(\xi_i))\Theta_i$、$\operatorname{Var}Z_i\le C[1+\Theta_i+\xi_i\Theta_i^2]$，其中 $\xi_i\ll n^{-2}$。由 Chebyshev，除去 $C/\Theta_i+C\xi_i$ 的概率，真实根分量在该中环共有至少 $c B_{a_i}\Theta_i$ 个点。[一访及两次次序](https://arxiv.org/html/1912.07973v4#A1.SS2) · [加权方差的原求和](../../critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md)

两份图的保护失败各由有限个 $C l^2 t^2q(\lfloor t/2\rfloor)^2$ 支付，$t=l^h$ 是对应的保护半径。两端骨架访问的远腿比有统一上界，第二环的根均深处内保护区，访问半径 $t$ 的首腿也可用 $Cq(\lfloor t/2\rfloor)$。真空余图的穿越用平方二点上盖。端点给 $q(\lfloor t/2\rfloor)\le Ct^{-5/4}$。由于两枚中环内缘分别至少 $n^{1/8}$、$s^K$，保护失败在内环为 $o(1/\log n)$、外环为 $o(1/n)$。无这些坏事时，原共有点落在局部唯一穿越上。反之，两个局部唯一穿越若共享标点，从各自内根出发到外端的两条完整源分量必然命中它。[穿越与标记的确定性比较](../../critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)

因此对于所有转换点，在 (2) 中可用
$$
 p\le C/\log n+\exp(-c\lambda\log n),\qquad
 p'\le C/n+\exp(-c\lambda n B_{a_2}).
$$
外环的 $n B_{a_2}$ 是原图中实际公共点数的下界量级。令 $T_4$ 为把另外两端也加回以后四源根律下的真实交集。先固定全部标点，部分源单调性给四源漏标概率至多为上述两份有源加真空的漏标概率；后者包含在两枚局部环均失败的事件中。平均标点，并用整个交集比标记区域内的交集更大，由 (2) 得
$$
 E_4 e^{-\lambda |T_4|}
 \le C\left[
  ((\log n)^{-1}+e^{-c\lambda\log n})
  (n^{-1}+e^{-c\lambda nB_{a_2}})
  +(\log s)^{-1}\right].                                             \tag{3}
$$
这一步对每个 $\lambda\ge0$ 使用同一组半径。

乘以 $e^{-\lambda}d\lambda$ 积分，左边为 $E_4(1+|T_4|)^{-1}$。右边乘积的四项共计 $O((n\log n)^{-1})$，因为 $B_{a_2}\ge c n w$。根属于交集，故其大小倒数的期望至多再乘二。在两份外源增广腿的交集中逐根按倒数计价，换源给
$$
 e(d)\le C\left\{\frac1{n\log n}+\frac1{nw}\right\}
       \le \frac Cn\{1/\log n+g(n)\},                                \tag{4}
$$
其中 $e(d)$ 是互距大于 $d$ 的真实连通四点与四腿树图之比的上确界。全部预算对任意换源根和两个远端一致，另外两枚端点可靠近换源根。[确定标点集的部分源比较与原四点倒数计数](../../critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md)

在[场与分离四点的定量比较 (1)](field-scale.md)取 $d=\lfloor c_0H^{-1/3}\rfloor$，有 $n=n_H-\log3+o(1)$。因 $n\ge n_H-2$，由 $g$ 的单调性得到 (1)，分母中的 $H^{1/3}$ 可吸收。相同选窗的压强也取得 (1) 对应的 $H^{4/3}$ 下界。特别地，若在一列 $H$ 上零场根簇截断一矩 $I(1/H)=E(|C(0)|\wedge H^{-1})$ 只达到 $O(H^{-2/3}n_H^{1/3})$，则该窗有场与零场 FK 几何的 $D_{\rm KL}(\mu_0\Vert\mu_{H,R})/(|Q_R|H^{4/3}n_H^{1/3})\to\infty$，由同一真实压强减去零场簇着色压强的恒等式得出。[几何相对熵与施场窗 (3)–(4)](field-scale.md)

还能把该几何变化定位于同一真实窗口的体积尾。记 $K_H=[n_H/(1/\log n_H+g(n_H-2))]^{1/3}$，$s_H=H^{-2/3}K_H$；取[按易感率选出的原施场窗](field-scale.md)，使 $\psi_R'(H)/|Q_R|\ge cH s_H$。可将 $s_H$ 的一个固定小倍数作为选窗目标，(4) 使场下界的分母有统一上盖。窗内均匀抽一站，记其 FK 簇与窗的交集大小为 $S$。在加场和零场的几何律下分别记 $F_{H,R}(j)$、$F_{0,R}(j)$ 为 $S>j$ 的概率。簇着色给 $\psi_R'(H)/|Q_R|=E_{H,R}\tanh(HS)$，故 $E_{H,R}(S\wedge H^{-1})\ge c s_H$。零场侧 $E_{0,R}(S\wedge H^{-1})\le I(H^{-1})$。若沿一列 $I(H^{-1})=o(s_H)$，则
$$
 \max_{\lfloor c' s_H\rfloor\le j\le\lfloor H^{-1}\rfloor}
   j^{1/3}[F_{H,R}(j)-F_{0,R}(j)]\ge c'' K_H .                       \tag{5}
$$
确实，开边倾斜的单调性给两尾差非负，其从零到 $H^{-1}$ 的积分至少为 $c s_H/2$。删去 $[0,c's_H]$ 至多损失 $c's_H$，其余若归一尾差都小于 $c'' K_H$，以 $t^{-1/3}$ 积分至多得 $C c''K_H H^{-2/3}$，取小常数便矛盾。整数取整由阶梯尾及 $s_H\to\infty$ 支付。这样，当零场截断一矩未随全部小场的增益增长时，真正的体积尾至少在所示区间的一个门槛对局部场发生相应变化。

式 (1) 仍允许临界等温线保留 $1/3$ 的幂次。零场根簇的逐门槛增益尚缺几何倾斜量的上界。
