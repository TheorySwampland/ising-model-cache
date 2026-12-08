# 真实大簇内部距离的小球概率

在临界三维零场 FK–Ising 中，根簇体积记为 $N$，给定该簇在其中均匀取一站 $Z$，令 $F(m)=\Pr(N>m)$、$D=3/(1+\alpha)$，其中 $1/5\le\alpha\le1/3$。以下各式对充分大的 $m$ 及全部 $0<\lambda\le1$ 一致成立。

- 若 $c m^{-\alpha}\le F(m)\le C m^{-\alpha}$，以 $Y_*=(1+|Z|)/N^{1/D}$ 归一，则
  $$
       \Pr(Y_*\le\lambda\mid N>m)
       \le C'\lambda^D\sqrt{\log(2/\lambda)}.                          \tag{1}
  $$
- 若 $F(m)=m^{-\alpha}\ell(m)$，其中 $\ell$ 正慢变，则取 $r(m)=(m/F(m))^{1/3}$、$Y=(1+|Z|)/r(N)$。对每个 $\epsilon>0$，
  $$
       \Pr(Y\le\lambda\mid N>m)\le C_\epsilon\lambda^{D-\epsilon}.      \tag{2}
  $$

这将[此前的四矩距离估计 (8)](cluster-radius.md)推进至所有小于 $D$ 的负矩：这些阶数的负矩在大体积条件律下一致可积。式 (1) 的幂不能统一提高。在 $\lambda=m^{-1/D}$ 取同点 $Z=0$，并限制 $m<N\le K m$。取固定 $K$ 足够大，两侧尾界保证该层的条件概率至少为 $1/2$，故小球条件概率至少为 $1/(2Km)$。此例未判定平方根对数是否必要。

## 体积层的偶矩估计

统一使用 $r(a)=(a/F(a))^{1/3}$，其在 (1) 的假设下与 $a^{1/D}$ 相差有界正倍率。记
$b(R)=R^D$ 于两侧幂界情形，于正则变化情形取 $r$ 的广义逆（在有界区间令 $b\ge1$）。对 $R\ge1$，半径 $2\lceil R\rceil$ 方盒 $Q$ 的零场磁化 $M_Q$ 有 $V=E M_Q^2\le C b(R)^2$。第一种情形只用体积尾上界；第二种来自同一方差截尾，以固定倍率球盖住方盒。[原球方差的截尾及正则变化版本](cluster-distance.md)

设 $s_C=|C\cap Q|$。独立簇着色展开的各幸存项非负，故 $E\sum_C s_C^{2k}\le E M_Q^{2k}$。对任意整数 $k\ge2$，后者至多 $(C k)^k V^k$，常数与 $Q,k$ 无关。具体地，在 $Q$ 上逐渐加同一正场，GHS 使磁化方差非增。零场对称性和对数配分函数的二阶积分给 $E e^{tM_Q}\le e^{t^2 V/2}$。对两侧尾作 Chernoff 估计并积分，即得 $E|M_Q|^{2k}\le2(2V)^k k!$。先在有限自由外盒内证明再耗尽即可。[GHS 推论，命题 2.5、式 (2.6)](https://arxiv.org/html/2510.23423v2#S2.SS1)

在 $a<N\le2a$ 一层取 $R=\lambda r(2a)$。若 $R<1$，则 $1+|Z|\le\lambda r(N)$ 不可能。其余情形在半径 $\lfloor R\rfloor$ 的方盒平移平均根位置，分母 $N$ 以 $a$ 从下方估计，所有半径 $R$ 的根邻域都落在 $Q$。在联合测度 $dP\sum_{|C|>a}$ 下对局部质量的一矩和 $2k$ 矩作 Hölder 插值。第一矩为 $|Q|F(a)$。于是
$$
 \begin{aligned}
 P_a&:=\Pr(a<N\le2a,\ 1+|Z|\le\lambda r(N))\\
 &\le \frac C{aR^3}E\sum_{|C|>a}s_C^2\\
 &\le \frac C{aR^3}(C R^3 F(a))^{(2k-2)/(2k-1)}
           \big[(C k)^k b(R)^{2k}\big]^{1/(2k-1)},\\
 \frac{P_a}{F(a)}
 &\le C\sqrt k\,
       \left(\frac{r(a)}R\right)^{3/(2k-1)}
       \left(\frac{b(R)}a\right)^{2k/(2k-1)}.                         \tag{3}
 \end{aligned}
$$
末式用了 $r(a)^3=a/F(a)$，且 $k^{k/(2k-1)}/\sqrt{k}=k^{1/(4k-2)}$ 一致有界。

在两侧幂界下，$r(2a)\asymp a^{1/D}$，故 (3) 右侧至多为 $C\sqrt k\,\lambda^{D-(3-D)/(2k-1)}$。取 $k=\max(2,\lceil\log(2/\lambda)\rceil)$，最后的幂损失为有界倍率。以 $a=2^j m$、$j\ge0$ 求和，$\sum_jF(2^j m)\le C F(m)$。最后将 $r(N)$ 换为 $N^{1/D}$，固定倍率的改变由常数吸收，从而得 (1)。

在正则变化情形，$b$ 的指数为 $D$，$b(r(2a))\asymp a$。对每一固定 $\delta>0$，Potter 界给 $b(R)/a\le C_\delta\lambda^{D-\delta}$，包括 $1\le R$ 有界时（可将 $b$ 在这段取有界正规范）。另有 $r(a)/R\le1/\lambda$。代入 (3)，以充分小的固定 $\delta$ 和充分大的固定 $k$ 即使 $\lambda$ 的幂至少为 $D-\epsilon$。$\alpha>0$ 保证 $\sum_j F(2^j m)\le C F(m)$，给出 (2)。
