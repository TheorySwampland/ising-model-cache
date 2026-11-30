# 无穷原磁腿在指定近根盒内的必经桥

取精确临界三维最近邻无限自由态，$q(r)=G(0,re_1)=r^{-p}\ell(r)$，$1<p<3/2$，$\ell$ 正慢变。令 $Q_r(b)$ 为最大范数盒。给原磁端 $a,b$ 抽一份 $ab$ 有源电流和一份独立真空。$P_{ab}$ 为总支撑中删去其全部单位即断开 $a,b$ 的几何键。固定足够大的盒宽比 $M$。存在常数 $C_0,c>0$，对全部充分大的 $r$ 和任意 $|a-b|\ge C_0r$，
$$
 E^{ab,0}\left|\{e\in P_{ab}:e\subset Q_{Mr}(b)\}\right|
                              \ \ge\ \frac{c}{q(r)} .                \tag{1}
$$
磁端 $a$ 可先固定为有限格点，离 $b$ 的距离无上限。对 $b$ 单源 IIC 加一份原独立真空，同样的下界计量删去就使 $b$ 与无穷断开的原键。任给 $\nu<p/(3-p)$，将 $Q_{r^\nu}(b)$ 中及其邻接的桥全部删去，(1) 仍成立于其余的真实环内；常数可降低。已有的[全自由盒桥总量](critical-bridge-mass.md)在计算源和响应时使用同一张有限图。这里两个电流始终生活在全图，限制只加于计数位置。

## 仅对一条比较磁腿选择小试验域

令 $H$ 为任一有限自由零场铁磁图，$\Gamma\subset H$ 为任一确定子图，近端 $b$ 及测试点 $u$ 均在 $\Gamma$，另一端 $a$ 可在 $\Gamma$ 外。用
$$
 A_H(x,y;v,w)=G_H(x,y)G_H(v,w)\,
          {\mathbb P}_H^{xy,vw}(\text{两个带源分量分离})
$$
记实际分离的未归一权。有下述定向点态界。右边对 $\Gamma$ 中几何边的两个方向求和。
$$
 G_\Gamma(u,b)\big[G_H(a,u)-G_H(a,b)G_H(b,u)\big]
 \le \sum_{k\sim l\ {\rm in}\ \Gamma}
                 J_{kl}G_\Gamma(u,k)G_H(k,u)\, A_H(a,k;l,b).       \tag{2}
$$
$J_{kl}$ 是无量纲铁磁耦合。若 $l=b$，将零长源腿按保留标签的 $bb$ 双端处理。$H$ 的分离权不随小盒的选择而改动。

为证，抽 $S$ 为 $H$ 中 $au+0$ 的真实源分量。$u$ 必在 $S$。当 $b\notin S$ 时，在 $\Gamma$ 上从 $b$ 对 $\Gamma-S$ 用一次 Simon–Lieb，得到
$$
 G_\Gamma(u,b)\le \sum_{\substack{k\in S,\ l\notin S\\kl\in E(\Gamma)}}
              J_{kl}G_\Gamma(u,k)G_{\Gamma-S}(l,b).
$$
以 $G_{H-S}(l,b)$ 上盖最后一腿，删点补零。乘 $G_H(a,u)$ 后对 $S$ 积分。左边由真实一访 $P(b\in S)=G_H(a,b)G_H(b,u)/G_H(a,u)$ 正好给 (2) 左端。右边的关键因子有原两色记录的恒等式
$$
 \begin{aligned}
 G_H(a,u) E_S[{\bf1}_{k\in S}G_{H-S}(l,b)]
  &=G_H(l,b)E_{T\sim Q^H_{lb}}\!
                    [G_{H-T}(a,k)G_{H-T}(k,u)]\\
  &\le G_H(k,u) A_H(a,k;l,b).
 \end{aligned}                                                      \tag{3}
$$
在 $au,lb$ 两个实际有源颜色分离的总图中，先留 $S$ 得第一行左端，先留 $T$ 并在 $H-T$ 给剩余分量标记 $k$ 得第一行右端。以 GKS 上盖第二条删图磁腿，再用同一分解消去 $T$，恰得末式。这证明 (2)，并解释每个热插入的源和分母。固定 $\Gamma,a,b$ 后可耗尽 $H$；也可先把 $A_H$ 写成四自旋矩及二点积之和，再按有限图到无限自由态的极限取值。[原分离记录与一次带标点](rooted-arc-rescaling.md#在分离的两份磁腿上标出一枚格点) · [Simon–Lieb 临界有限图形式](https://arxiv.org/abs/1502.03050) · [Aizenman–Fernández，齐次易感率的热导数式 (5.31)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

## 在同一全格试验上读每个近根尺度

取 $H$ 为全格、$\Gamma=Q_{Mr}(b)$，在 $r\le|u-b|_\infty\le2r$ 上平均。(2) 的自由磁腿 $G_\Gamma(u,b)\ge c q(r)$。全格同距磁腿与 $q(r)$ 可比，六面反射减去的费用至多 $Cq(\lfloor c'Mr\rfloor)$，先固定大 $M$ 即可；$|a-b|\ge C_0r$ 时，$C_0$ 可取大于 $4M$。由固定倍率正则变化及 MMS，
$$
       G(a,u)\asymp G(a,b),\qquad
       G(a,b)G(b,u)/G(a,u)\le Cq(r)=o(1).
$$
对每个 $k\in\Gamma$ 的平方核平均至多 $C r^{-3}\sum_{|z|\le C_Mr}G(z)^2\le C q(r)^2$，因 $2p<3$。故
$$
       \sum_{k\sim l\ {\rm in}\ \Gamma} A_H(a,k;l,b)
                         \ge c\,G(a,b)/q(r).                       \tag{4}
$$
在每条几何键上将两种定向的分离权相加，等于 $\langle\sigma_a\sigma_b;\sigma_k\sigma_l\rangle$。乘 $\sinh\beta_c\cosh\beta_c/G(a,b)$ 正是该键属于 $P_{ab}$ 的概率。这给 (1)。由于 $l$ 在近根区，$\sum_{k\sim l\ {\rm in}\ \Gamma}G(a,k)G(l,b)\asymp G(a,b) r^3q(r)$。因此按两条真磁腿乘积在同一局部盒中抽近邻根，保有分离的概率至少
$$
                         \frac{c}{r^3 q(r)^2} .                     \tag{5}
$$
在 $|a-b|\asymp r$ 时，这给尺度指数 $3-2p$；在 $|a-b|/r\to\infty$ 时同一局部费用仍成立。外部两枚标记中有一枚是该近根盒的中心，因此 (5) 尚未强迫分离贡献落在一个与两个外端都固定宏观分开的窗。[原热协方差与几何桥的精确相等](magnetic-current-bridge.md) · [自由盒镜像误差](free-cylinder-variance.md)

上盖内核的费用只需每条真桥都在 $ab+0$ 根分量中。对 $l\in Q_s(b)$，其中 $s\le r$，一次访问至多 $C G(b,l)$，故该盒及其邻边的桥数期望至多 $C s^3q(s)$。若 $s=\lfloor r^\nu\rfloor$ 且 $\nu<p/(3-p)$，这一项是 $o(1/q(r))$，可在 (1) 和 (4) 中删去。对固定的无限单源试验，另有无界二幂 $r$ 满足
$$
      E|P_{b\infty}\cap (Q_{2r}(b)\setminus Q_r(b))|
                              \ge c/q(r).                            \tag{6}
$$
例如按较远端点为每条键指定唯一壳；若所有充分大的壳的期望都小于 $\epsilon/q(r)$，相邻壳的 $1/q$ 由几何级数求和，便与任意大半径的 (1) 冲突。此处讨论的是同一无限臂上的实际强制桥，(1)、(6) 的期望尚未控制罕见记录一次贡献的桥数。

最后说明 IIC 传递。固定 $b,r$ 先送 $a$ 至无穷，$(ab,0)$ 的局部边分布趋于独立的 $(b\infty,0)$。一条有限端真桥上有源色奇、真空色偶，其两端在删掉该键后没有任何有限替代通路。这些条件对局部收敛的上极限给闭事件，因任一有限替代通路可局部见证。无限源加真空的根分量一端，且没有其它无限分量。于是上述闭事件中的奇桥必位于根分量，删开后的一个有限侧包含 $b$，由有限侧度数奇偶即得；它是 $b$ 到无穷的真桥。故无限试验中每枚键的桥概率至少是有限桥概率的上极限。对有限的计数盒求和即可，随后可逐尺度用同一无限试验。[单源 IIC 的局部极限与一端性](current-ergodic-intersection.md) · [单源再加原真空的无其它无限分量](magnetic-capacity-recursion.md#真单源-iic-骨架的无穷多次实际命中)

## 无预设幂律的 IIC 近根桥下界

记 $\chi_r=\sum_{x\in Q_r}G(x)$、$B_r=\sum_{x\in Q_r}G(x)^2$。对精确临界三维原自由态，任意充分大的 $r$ 都有
$$
                E|P_{b\infty}\cap Q_{Mr}(b)|
                                  \ \ge\ c\,\chi_r/B_r .             \tag{7}
$$
固定 $r$ 和小图 $\Gamma=Q_{Mr}(b)$，先在 (2) 除 $G_H(a,b)$、取 $H$ 全格，再送 $a$ 至无穷。每个固定的 $u$ 有 $G(a,u)/G(a,b)\to1$。对 $u\in Q_r(b)$ 的整个行求和，除去 $u=b$，剩下的括号至少是 $1-\sup_{x\ne0}G(x)>0$；由 MMS 及单格条件分布的有限能量即可固定这个常数。每个 $G_\Gamma(u,b)$ 与全格的差至多 $C\chi_r/(Mr^3)$。这是自由盒的六面端点反射、$|u-b^{(i)}|\ge Mr$ 及滑动红外界的直接应用。故选固定大 $M$ 后其和至少 $c\chi_r$，且 $\chi_r\to\infty$ 吸收了去掉的原点。右边每个 $k$ 的平方核列和至多 $B_{(M+1)r}\le C_M B_r$，后式由 MMS 在固定倍数立方壳中向内移动得到。利用上节同一有限桥闭事件传递即得 (7)。若特取 $p=1$ 且 $\ell$ 正慢变，则 $\chi_r\asymp r^3q(r)$、$B_r\asymp r^3q(r)^2$，故 (1) 仍成立；有限远端的证明也逐项保持，允许 $\nu<1/2$ 的内核扣除。[一般格点的远端比值](current-ergodic-intersection.md) · [自由盒六面镜像与滑动红外](free-cylinder-variance.md)
