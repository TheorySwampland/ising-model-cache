# 硬约束副本线与原二点的 Abel 反演

取临界三维最近邻零场 Ising 无限自由态的两份独立样本 $\sigma,\tau$。在水平轴每隔 $L_R=\lceil(1+\log R)^2\rceil$ 选一个站点，直到轴坐标的绝对值超过 $R^2$ 为止。条件于所有选中站的两份自旋相等，记距轴 $R$ 的重叠磁化为
$$
 m_R=E[\sigma_{Re_2}\tau_{Re_2}\mid
    \sigma_{jL_Re_1}=\tau_{jL_Re_1}\text{ 对所有 } |j|L_R\le R^2],\qquad R\in\mathbb N .
$$
记 $q(r)=G(\lfloor r\rfloor e_1)$。下列渐近保留原格的单位系数：
$$
 m_R=(1+O((\log R)^{-2}))
          \sum_{|j|L_R\le R^2}G(Re_2-jL_Re_1)^2,\qquad
 L_R m_R\sim I(R)=\int_{\mathbb R}q(\sqrt{R^2+v^2})^2\,dv .                 \tag{1}
$$
第一式只用自旋不等式和红外界；从该式到径向积分使用 Qiu 预印本的定性旋转结果。正则变化和慢变因子的存在均无需预设。对 $1\le p\le3/2$，若 $L_Rm_R$ 以 $1-2p$ 为指数正则变化，则方向一致地有
$$
 G(x)\sim \sqrt{\frac{L_r m_r}{C_p |x|}},\qquad
 r=\lfloor |x|\rfloor,\qquad C_p=\frac{\sqrt\pi\,\Gamma(p-1/2)}{\Gamma(p)} .       \tag{2}
$$
反向，若轴向 $q$ 以 $-p$ 为指数正则变化，则 $L_Rm_R\sim C_p Rq(R)^2$。因而固定的纯幂前因子 $L_Rm_R\sim C R^{1-2p}$ 与全向原二点的纯幂前因子 $A=\sqrt{C/C_p}$ 等价。特别 $C_1=\pi$、$C_{3/2}=2$。

## 有限个任意强度的副本约束

令 $F=\{z_1,\dots,z_N\}$ 为互异站点，加入非负层间边 $\exp(\sum_i h_i\sigma_{z_i}\tau_{z_i})$。写 $t_i=\tanh h_i$；取 $t_i=1$ 即为强制相等。定义
$$
 K_{ij}=\mathbf1_{i\ne j}\sqrt{t_it_j}\,G(z_i-z_j),\qquad
 b_i(x)=\sqrt{t_i}\,G(x-z_i),\qquad C_F(x,y)=\langle\sigma_x\tau_y\rangle_F .
$$
对 $x,y\notin F$（允许 $x=y$），若 $\alpha=\|K\|_{2\to2}\le 1/3$，则一致地有
$$
 |C_F(x,y)-b(x)^Tb(y)|\le C\alpha^2\|b(x)\|_2\|b(y)\|_2.                     \tag{3}
$$
常数与约束数及各自强度无关。可先在有限自由图证明，此时 $G$ 为该图自身的零场两点，再取极限。

记 $t_S=\prod_{i\in S}t_i$、$M(S)=\langle\prod_{i\in S}\sigma_{z_i}\rangle$。消去逐边常数后，配分函数为 $Z_F=\sum_{|S|\ {\rm even}}t_S M(S)^2$，分子为 $\sum_{|S|\ {\rm odd}}t_S M(x,S)M(y,S)$。对一个指定源 $a$ 及奇数个其他源 $A$，有
$$
 M(a,A)\le\sum_{i\in A}G(a-i)M(A\setminus\{i\}).
$$
两条流的源分别为 $\{a\}\cup A$ 与空集时，合流中 $a$ 的分量必含至少一个 $i\in A$。对每个候选 $i$ 交换 $a,i$ 两源，去掉连通性指示后便得上界。在第一层先对 $x$ 应用此式。若选中 $i_1$，再在第二层对 $i_1$ 作同样的展开；该点可匹配 $y$，亦可匹配另一个尚未移除的约束。两层交替，终止时共用掉奇数个互异约束，其余约束留下同一个偶集 $S'$ 的 $M(S')^2$。对 $S'$ 连权求和至多 $Z_F$。放宽为允许非相邻步重访的非负路径后，
$$
       0\le C_F(x,y)\le b(x)^T(I-K^2)^{-1}b(y).                         \tag{4}
$$
因此 (3) 的上方误差至多 $\alpha^2\|b(x)\|\|b(y)\|/(1-\alpha^2)$。这个论证同样适用于任意约束子集。

下方用逐边加入的精确恒等式。设此前已装的约束集为 $E$，$i\notin E$，将 $z_i$ 在自旋下标中简记为 $i$，则
$$
 C_{E+i}(x,y)-C_E(x,y)=\frac{t_i}{1+t_i C_E(i,i)}
       \operatorname{Cov}_E(\sigma_x\tau_y,\sigma_i\tau_i).
$$
对双层零场铁磁图，四点连通截断满足 $-U_4\le 2\min(P_1,P_2,P_3)$，$P_j$ 为三种二点配对积；这来自对每一配对分别取两条随机流，将合流四点同连的指示以一上盖。选交叉配对，再用 GKS 对同层二点的单调性，得
$$
 \operatorname{Cov}_E(\sigma_x\tau_y,\sigma_i\tau_i)
    \ge G(x-z_i)G(y-z_i)-C_E(x,i) C_E(i,y).
$$
用 (4) 在此前子集上估计，并逐项扩大非负路径至完整 $F$（$i$ 作为起点或终点时第一步必须走向别站）。于是
$$
 t_i C_E(i,i)\le [K(I-K^2)^{-1}K]_{ii}\le\frac{\alpha^2}{1-\alpha^2},\qquad
 \sqrt{t_i}\,C_E(x,i)\le [K(I-K^2)^{-1}b(x)]_i .
$$
第一不等式中的对角元也读作长度至少二的偶数步回程；第二不等式利用 $K$ 对称。主项的分母修正至多 $C\alpha^2 b(x)^Tb(y)$，负项的分母以一估价。对 $i$ 求和，用 Cauchy–Schwarz 和 $\|K(I-K^2)^{-1}\|\le\alpha/(1-\alpha^2)$ 即得相反方向。两个副本的零场矩决定上述有限多项式，分母至少为一，故有限图耗尽及 $t_i\uparrow1$ 都保留结论。[随机流交换及四点截断](https://arxiv.org/html/1912.07973v4#S2)

双约束已能检验误差的阶。若 $F=\{z_1,z_2\}$，分子中仅有单点奇集，而分母为 $1+t_1t_2G(z_1-z_2)^2$。因此 $C_F(x,x)=\|b(x)\|^2/(1+\alpha^2)$，相对亏损恰为 $\alpha^2/(1+\alpha^2)$。令两约束间距增大即见 (3) 的一般误差阶不可再降。

硬约束还可直接按公共自旋构型核查。若单层约束自旋取值 $a$ 的概率为 $w_a$，置 $v_x(a)=E[\sigma_x\mathbf1_{\{\sigma_F=a\}}]$，则 $C_F(x,y)=\sum_a v_x(a)v_y(a)/\sum_a w_a^2$。在 $3\times2\times2$ 最近邻自由盒取 $\beta=0.14$，枚举单层全部 $2^{12}$ 个构型，用这个恒等式核对了所有含二至四站且 $\alpha\le1/3$ 的 780 组硬约束及全部外部 $x,y$；两站精确式的最大绝对数值误差小于 $2\times10^{-15}$。

## 稀疏直线与指数

对所选硬约束，逐行和由红外上盖 $G(je_1)\le C/(1+|j|)$ 控制，$\alpha\le C\log(2+R)/L_R$。代入 (3) 的同点情形即得 (1) 首式。平面删键与滑动红外给 $q(R)\asymp\chi_R/R^3$ 和 $q(v)\le C(R/v)q(R)$（$v\ge R\ge1$），固定倍率内两侧可比。Qiu 的球面差异为 $o(\chi_R/R^3)$，结合这一点态比较和轴向一步差分 $O(q(R)/R)$，遂可将上式所有半径至少为 $R$ 的腿一致替成 $q(|x|)(1+o(1))$。后者的线平方积分 $I(R)\asymp Rq(R)^2$。单调矩形求和的绝对误差至多 $C L_R q(R)^2$（对乘过 $L_R$ 的和），截去 $|v|>R^2$ 的费用至多 $C q(R)^2$。由此得到 (1) 第二式。$I(R+1)/I(R)\to1$，因为半径的增加至多为一，轴向相邻值之比在整个尾上一致趋一。取整遂不影响以下正则变化检验。[旋转定理及格梯度](ball-inversion.md) · [原格删键](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md) · [滑动红外界](cylinder-resolvent.md)

若 $p_*>1$，轴向尾满足 $q(k)\le C_\eta k^{-p_*+\eta}$，取 $0<\eta<p_*-1$。由逐行和，此时任意整数间距 $L_R\to\infty$、$L_R=o(R)$ 均可代替指定的对数间距，(1) 首式的相对误差至多 $C_\eta L_R^{-2p_*+2\eta}$，次式与 (2) 保持相同常数。

这些比较还给出无须正则变化的
$$
 \liminf_{R\to\infty}\frac{-\log(L_Rm_R)}{\log R}=2p_*-1 .
$$
特别，沿无穷多半径 $L_Rm_R\ge cR^{-2+\delta}$、$\delta>0$ 即得 $p_*\le 3/2-\delta/2$。实际约束磁化是否具有这个超出边际的幂增益仍然开放。

## Abel 反演及绝对系数

若 $q$ 正则变化，取 $v=Ru$，用滑动上盖作可积支配，便有 $I(R)/(Rq(R)^2)\to\int(1+u^2)^{-p}du=C_p$。反向设 $I(R)$ 以 $1-2p$ 正则变化。定义非增函数 $F_R(s)=R q(R\sqrt s)^2/I(R)$，则
$$
 \int_t^\infty F_R(s)(s-t)^{-1/2}ds=I(R\sqrt t)/I(R)\ \longrightarrow\ t^{1/2-p}.
$$
对 $s\ge1$ 有 $F_R(s)\le C/s$，固定正紧区间上一致有界。Helly 紧性给任一子列上进一步的单调极限 $F$；近 $t$ 的平方根奇性和无穷远的 $s^{-3/2}$ 尾均一致可积。故 $F$ 在每个 $t>0$ 的 Abel 变换 $J(t)$ 已由右端确定。为覆盖 $p=1$，记 $\mu=-dF$，由 $F(\infty)=0$ 和 Tonelli 得
$$
 J(t)=2\int\sqrt{(v-t)_+}\,d\mu(v),\qquad
 \int_t^\infty\frac{-J'(u)}{\sqrt{u-t}}du=\pi\mu((t,\infty)).
$$
第二式先在分布意义取导，再用正核及 $\int_t^v[(v-u)(u-t)]^{-1/2}du=\pi$。这确定右连续代表。直接代入 $F(s)=s^{-p}/C_p$ 给同一个 $J$，故所有子列聚点均为此连续函数，特别 $F_R(1)\to1/C_p$。与 (1) 及定性旋转合并即得 (2)。原始可观测量只涉及两个真实副本和有限个自旋相等事件。
