# 按已累积的二点平方和给共同访问点加权

设 $B_s=\sum_{|v|_\infty\le s}G(v)^2$。三维最近邻 Ising 临界无限自由态中，四枚端点的两两最小距离为 $d$ 时，有定量树图界
$$
 0\le -U_4(x_1,x_2,x_3,x_4)\le
 \frac{C}{1+\log B_{\lfloor d^{1/10}\rfloor}}\,
                    \sum_u\prod_{i=1}^{4}G(u-x_i),\qquad d\ge2 . \tag{1}
$$
因 $B_s\ge c\log(2+s)$，系数至多为 $C/[1+\log\log(3+d)]$。若一个固定的方差归一化磁化测试在某列上有正常数四阶缺口，则在该列的每个充分大尺度上必有
$$
 \frac{\chi_R}{R^{3/2}}\ge c_f\sqrt{1+\log B_{\lfloor R^{1/25}\rfloor}}
                \ \ge\ c_f'\sqrt{\log\log(3+R)}. \tag{2}
$$
证明直接估计两份互相独立的源加真空磁簇的共同占据，加回另外两份源时只使用确定集合的命中事件。[三维平方和的全尺度增长](marginal-shell-scale.md) · [已有定性树图](marginal-current-tree.md)

## 一个宽环内的下尾

令 $K_x,K_z$ 分别是 $0x+\varnothing$、$0z+\varnothing$ 两次独立试验的完整根簇，$T=K_x\cap K_z$。在 $m<|v|_\infty\le M$ 取 $W_v=B_{|v|_\infty}^{-1}$，环外取零。写
$$
 X=\sum_{v\in T}W_v,\qquad \Theta=\sum_{m<r\le M}\frac{B_r-B_{r-1}}{B_r}.
$$
$\Theta\asymp\log(B_M/B_m)$。若 $|v|\le M$ 时 $G(x-v)/G(x)$、$G(z-v)/G(z)$ 都在 $[1-\xi,1+\xi]$，$0\le\xi\le1/4$，则
$$
 EX=(1+O(\xi))\Theta,\qquad
      \operatorname{Var}X\le C[1+\Theta+\xi\Theta^2]. \tag{3}
$$
所有半径及下文的 $|\cdot|$ 取最大范数。均值来自两次一访等式。两访上界给
$$
 P(v,w\in T)\le(1+\xi)^2G(v-w)^2 [G(v)+G(w)]^2 .
$$
需要保持远处主项的系数为一。[两访及其两种次序，命题 A.3](https://arxiv.org/html/1912.07973v4#A1.SS2)

先记两项径向预算。MMS 给 $B_r-B_{r-1}\le Cr^2q(r)^2\le C B_{r-1}/r$。在 $s\le j$，滑动红外及 Cauchy–Schwarz 给 $q(j)\le C\chi_s/(s^2j)\le C\sqrt{B_s}/(\sqrt s\,j)$。按壳求平方即得 $B_j/B_s\le Cj/s$。因此对所有 $h\ge1$，
$$
 \sum_{|v|\le h}B_{|v|}^{-1}\le C h^3/B_h,\qquad
 \sum_{|v|\le h}G(v)/B_{|v|}\le C h^{3/2}/\sqrt{B_h}. \tag{4}
$$
后一式在每个二幂壳 $[s,2s]$ 先用 $\sum G\le C s^{3/2}\sqrt{B_{2s}}$，再用 $B_h/B_s\le Ch/s$ 逐壳相加。相同的二幂求和给第一式。[MMS 与滑动红外定理 5.6](https://arxiv.org/html/1912.07973v4#S5)

在 $1/2\le|w|/|v|\le2$ 处，按对称性将 $[G(v)+G(w)]^2$ 上盖为和式中的 $4G(v)^2$。另一点 $w$ 的加权平方核行和至多 $C B_{3|v|}/B_{|v|}\le C$，所以这些项花 $C\Theta$。现按 $s=|v|<|w|/2$ 排序。以 $G(v)^2$ 作首项，先求 $w$ 和。将 $w$ 平移为 $y=w-v$，$s<|y|\le M+s$。由单壳相对增量 $O(1/r)$，
$$
 B_{|w|}^{-1}\le B_{|y|}^{-1}(1+C s/|y|).
$$
误差求和至多 $C\sum_{r>s}(s/r)(B_r-B_{r-1})/B_r\le C$。外部多出的 $M<|y|\le M+s$ 也只花常数。于是该行主项至多
$$
   \sum_{s<|y|\le M}\frac{G(y)^2}{B_{|y|}}+C .
$$
乘回 $G(v)^2/B_s$，正反两种次序在严格径向排序下合计至多 $\Theta^2+C\Theta$。

另两项可按 $h\le|w|<2h$ 的二幂壳求和，$G(w-v)\le q(\lfloor h/2\rfloor)$。含 $G(w)^2$ 的项由 (4) 第一式及 $h^3q(\lfloor h/2\rfloor)^2\le CB_h$ 得 $C\Theta$。对于交叉项 $2G(v)G(w)$，用 (4) 第二式、$G(w)\le q(h)$，每壳至多
$$
 C\left[h^3 q(\lfloor h/2\rfloor)^2/B_h\right]^{3/2}.
$$
中括号有常数上界，且分子至多为 $C(B_h-B_{\lfloor h/16\rfloor})$，这是因为最大范数在 $h/16$ 到 $h/8$ 的格点其 $\ell^1$ 距离至多 $h/2$。有限个小壳单计。较宽的壳有有界重叠，头尾各多出的固定倍数区间只花常数。因此两项总计 $C(1+\Theta)$。包含上方的 $(1+\xi)^2$ 并扣掉实际均值平方，得到 (3)。当 $\xi$ 足够小，Chebyshev 给 $P(X<\Theta/2)\le C/(1+\Theta)+C\xi$，小 $\Theta$ 时直接用一。

## 四条带源腿的负 Laplace 泛函

在四份有源电流的根切换律下，两组分别有 $0x,0y$ 及 $0z,0t$ 源。记其两个根分量之交为 $T_4$。对任给上述非负权 $W$ 与 $\alpha>0$，以概率 $1-e^{-\alpha W_v}$ 独立标记格点，得到随机集合 $S$。先固定 $S$，对相交集合是否命中 $S$ 使用 Aizenman–Duminil-Copin 的推论 A.2，再平均独立标记，得到
$$
 E_4\exp[-\alpha\sum_{v\in T_4}W_v]\le E\exp[-\alpha X].
$$
积分 $e^{-\alpha}\,d\alpha$ 即可比较 $1/(1+\sum W_v)$。取 $m=0$。两份都有根 $0$，且 $0\le W_v\le1$、$W_0=0$，故由 (3)
$$
       E_4\frac1{|T_4|}\le \frac{C}{1+\log B_M}+C\xi . \tag{5}
$$
推论 A.2 只需各组有一个真正的远端，另外两端可近，亦可与根重合。[确定集合命中的原不等式 (A.5)](https://arxiv.org/html/1912.07973v4#A1.SS1)

最后在两枚独立增广外磁腿的实际交集上使用 $\mathbf1_{T\ne\varnothing}=\sum_{u\in T}|T|^{-1}$。这时 $T$ 是来自 $x_1x_2+\varnothing$ 与 $x_3x_4+\varnothing$ 的交集。四条腿远尾由 $G(v)\le C/(1+|v|)$ 支付，故交集几乎必有限。逐 $u$ 切换得到 $\prod_iG(u-x_i)$ 乘以相应的四源根律期望 $E_4[1/|T_4|]$，磁腿分母与四点公式抵消。必要时先在有限窗内求和，再按原无穷体积换源公式取极限。两对外源各有一端距 $u$ 至少 $d/2$，可选其为 $x,z$。原格相对梯度界允许固定 $\kappa=1/4$，对 $|v|\le M=\lfloor d^{1/10}\rfloor$ 有 $\xi\le C d^{-3/20}$；该界来自轴向对数凸性、MMS、加性梯度和三维点态下界。$B_M\le C(1+M)$，此 $\xi$ 被 (5) 的第一项吸收。两份原有源电流的实际接通由两份独立增广腿的相交从上控制，由此得到 (1)。[相对对数梯度，式 (18)–(22)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md) · [四源换源与原四点，CP19–CP21](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md)

把 (1) 的分离截止取为 $d=\lfloor R^{1/2}\rfloor$，对固定磁源求和。近碰的极小配对只付 $O_f(R^{-3/2})$，树图的归一总和至多 $C_f\chi_R^2/R^3$。取略小的 $1/25$ 指数吸收取整，即得 (2)。反过来，若 $\chi_R^2/[R^3(1+\log B_{\lfloor R^{1/25}\rfloor})]\to0$，该列上所有磁化场聚点均高斯，即使 $\chi_R/R^{3/2}$ 本身无界。[原场的树图求和及高阶矩识别](marginal-current-tree.md)
