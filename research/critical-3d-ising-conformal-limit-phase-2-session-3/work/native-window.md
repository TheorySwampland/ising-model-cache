# 原始双源电流完整记录的自由盒逼近与外窗误差

日期：2026-10-29（UTC）。本仓库基线：`56d8b6748f6528c962bb6f63b45124b61c485f04`；本单元此前成果在 `c8e02bdec28f` 后未变。状态：作者推导，未声称独立复核或文献首创。

本稿推进 [native-geometry.md](native-geometry.md) 的 NG19：对**真实源权重下的原始两个带源电流**，从半径 $R$ 的源支撑走出半径 $L$ 的窗口所造成的连接误差至多 $C_fR/L$。这个估计控制完整源分量，包括通过任意未标记分量形成的绕行，不限于某条预选奇边路径。

来源归属须分开。Phase 1 已证明完整源分量的 union-hitting 恒等式 [R1]、一对源加一条无源电流的 reflected screen，以及它的源平均 $CN/(L-N)$ 逃逸界 [R2–R3]。这里采用这些结论并列明有限体积接口，**不把逃逸机制重新记为发现**。本批增加的是原始**两个带源电流的完整标记记录**在嵌套自由图之间的单向密度比较、精确总变差等式，以及它直接给出的原始连接外窗控制和无对数损失的 Binder 自由盒连续性。

## 1. 保留真实源法则和所有物理标记

先取任意有限自由零场铁磁图 $H$，边耦合 $J_e\ge0$。电流 partition 的约定是

$$
Z_H(A)=\sum_{\partial n=A}\prod_{e\in E(H)}\frac{J_e^{n_e}}{n_e!},
\qquad Z_H=Z_H(\varnothing)=2^{-|H|}Z_H^{\rm spin}.
\tag{NW1}
$$

它不是去掉 $\cosh J_e$ 因子的 even-subgraph partition。令 $w\ge0$、$w\not\equiv0$ 支持在一个诱导子图 $D\subseteq H$，并设

$$
M_w=\sum_xw_x\sigma_x,\quad V_H=\langle M_w^2\rangle_H,
\quad \nu_H(a,b)=\frac{w_aw_bG_H(a,b)}{V_H}.
\tag{NW2}
$$

原实验 $\mathbb Q_H^w$ 独立抽取 $(a,b),(c,d)\sim\nu_H$，再抽取两个独立电流，源分别为 $a\triangle b:=\{a\}\triangle\{b\}$ 和 $c\triangle d$。零相关的源对没有权重；其条件电流法则不必定义。$\mathbb Q_D^w$ 使用相同的 $w$ 和保留下来的真实耦合，使用它自己的 $V_D,\nu_D$。

在 $\operatorname{supp}(n_1+n_2)$ 中令

$$
K=C(a)\cup C(b)\cup C(c)\cup C(d),\qquad
\mathcal R=(a,b,c,d,K,n_1|_{E(K)},n_2|_{E(K)}).
\tag{NW3}
$$

这里始终保留四个有序物理标记；重复位置只在 $\partial n_i$ 中相消。不同的 $a,b$ 必须已由 $n_1$ 相连，$c,d$ 同理。因此 $K$ 至多含两个连通分量；若一对标记重合且无正边与它相连，仍保留这个标记单点。$a\leftrightarrow c$ 恰好等价于四个标记处在同一个分量中。

任何原本未标记、后来通过支撑边附着到某个源的奇边或偶边分量，都已经包含在 $K$ 中。只有与所有标记完全不连通的分量在记录外被精确积分掉。没有删除某类未标记分量，也没有增加第三条电流来改写连接事件。

## 2. 两个带源电流的完整记录：单向密度与精确 TV

对合法记录 $r=(a,b,c,d,K,n_{1,K},n_{2,K})$，记其内部电流权重为 $w_K(n_{1,K})w_K(n_{2,K})$。每条跨越 $K$ 的边在两个电流中都为零；两个外部电流都无源。原始源对概率恰好抵消条件电流法则中的 $G_H(a,b)G_H(c,d)$，所以

$$
\boxed{
\mathbb Q_H^w(r)=
\frac{w_aw_bw_cw_d\,w_K(n_{1,K})w_K(n_{2,K})}{V_H^2}
\left(\frac{Z_{H\setminus K}}{Z_H}\right)^2.
}
\tag{NW4}
$$

该公式包括重复标记以及一或两个标记单点；记录的合法性要求内部支撑的每个分量都含一个物理标记。求和所有合法记录得到一。计数虽无界，所有项非负并绝对可求和。

需要的 partition 比较已见 [R3, §2]。为使本稿的推导完整，固定 $v\notin U$ 时

$$
\frac{Z_{U\cup\{v\}}}{Z_U}
=\left\langle\cosh\Big(\sum_{x\in U}J_{vx}\sigma_x\Big)\right\rangle_U.
\tag{NW5}
$$

展开右边得到非负系数乘以零场偶自旋相关；扩大 $U$ 后，旧相关由 GKS 增加，新增项非负，新增 $\cosh$ 因子至少为一。因此顶点插入比随底图增加，进而 $Z_U$ 对顶点集合 log-supermodular。对 $K\subseteq D\subseteq H$，这给出

$$
r_H(K):=\frac{Z_{H\setminus K}}{Z_H}
\le r_D(K):=\frac{Z_{D\setminus K}}{Z_D}.
\tag{NW6}
$$

同时 $V_D\le V_H$。将 NW4 代入，对每个完整记录 $r$ 满足 $K\subseteq D$，有

$$
\boxed{
\mathbb Q_H^w(r)
\le\left(\frac{V_D}{V_H}\right)^2\mathbb Q_D^w(r)
\le\mathbb Q_D^w(r).
}
\tag{NW7}
$$

定义 $e_H(D)=\mathbb Q_H^w(K\not\subseteq D)$，并用
$\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|$。$\mathbb Q_D^w$ 在退出 $D$ 的记录上为零；而在所有留在 $D$ 的记录上，NW7 给出相反符号。因此全部正差恰好来自退出记录，得到

$$
\boxed{
\|\mathbb Q_H^w-\mathbb Q_D^w\|_{\rm TV}=e_H(D),
\qquad 0\le1-\left(\frac{V_D}{V_H}\right)^2\le e_H(D).
}
\tag{NW8}
$$

这是整个 $\mathcal R$ 的等式，包含四标记、完整源分量集合及两种电流的内部整数计数。它不是整个 $H$ 上两个电流配置的 TV 比较，更不是固定标记或固定奇偶纤维下的统一比较。

另外，$D\subseteq H\subseteq H'$ 时，将 NW7 用在 $H,H'$ 后只对 $K\subseteq D$ 的记录求和，得到

$$
1-e_{H'}(D)
\le\left(\frac{V_H}{V_{H'}}\right)^2[1-e_H(D)],
\qquad e_H(D)\le e_{H'}(D).
\tag{NW9}
$$

只对这个完整分量退出事件得到了图域单调性；没有断言一般 current event 的随机单调性。

## 3. 已有 union-hitting 恒等式的准确使用

本节是 [R1, (3)–(5)] 对相同源 $w$ 的收缩。固定屏障顶点集 $S$，在**辅助的**两个无源电流中，暴露所有与 $S$ 相交的完整分量之并 $A(S)$，令 $U=H\setminus A(S)$。这些完整分量之间及其与外部之间的零边都保留在条件化中。

若 $a,b$ 中任一物理标记已被删除，定义 $G_U(a,b)=0$，包括 $a=b$ 已删的情形；未删而 $a=b$ 时定义 $G_U(a,a)=1$。对固定原四标记，完整分量因子化给出

$$
\mathbb P_H^{ab,cd}(K\cap S=\varnothing)
=\mathbb E_H^{00}
\frac{G_U(a,b)G_U(c,d)}{G_H(a,b)G_H(c,d)}.
\tag{NW10}
$$

证明只需在两边暴露与 $S$ 相交的分量：当原源分量避开 $S$ 时，暴露的两个内部电流都无源，故内部权重与双无源实验一致；未暴露部分的两个源 partition 分别带来两个相关比。零相关源对用未归一化恒等式处理。

令 $V_U=\langle(\sum_{x\in U}w_x\sigma_x)^2\rangle_U$；由 GKS，$0\le V_U\le V_H$。用真实 $\nu_H^{\otimes2}$ 求和 NW10，得到

$$
\begin{aligned}
e_H(S)&:=\mathbb Q_H^w(K\cap S\ne\varnothing)
       =1-\mathbb E_H^{00}(V_U/V_H)^2,\\
h_H(S)&:=\sum_{a,b}\nu_H(a,b)
       \mathbb P_H^{ab,\varnothing}(C(a)\cap S\ne\varnothing)
       =1-\mathbb E_H^{00}(V_U/V_H).
\end{aligned}
\tag{NW11}
$$

设 $X=1-V_U/V_H\in[0,1]$，则

$$
\boxed{
e_H(S)=2h_H(S)-\mathbb E X^2,
\qquad h_H(S)\le e_H(S)\le2h_H(S)-h_H(S)^2.
}
\tag{NW12}
$$

最后一步仅用 Jensen。这保留了原连接法则：辅助无源电流只服务于**概率的精确因子化和上界**。没有声称原两个带源电流的支撑路径被另外两个增强源簇逐样本覆盖。特别是，不能从一般四电流 tree diagram 直接把求和的结点限制在窗外；NW10 才是本稿采用的合法外窗接口。

## 4. 已有 reflected screen 与全尺度源平均逃逸

现固定题面的 $\mathbb Z^3$ 最近邻、单位耦合、临界自由态。记

$$
\Lambda_N=\{x:\|x\|_\infty\le N\},\quad
D_L=\{x:\|x\|_\infty<L\},\quad
g(s)=G(se_1),\quad W=\sum_xw_x,
\tag{NW13}
$$

其中 $\operatorname{supp}w\subseteq\Lambda_N$、$L\ge2N\ge2$ 为整数。

### 4.1 被采用的屏障不等式

[R2, §2–§3] 与 [R3, §5] 给出的有限反射图定理是

$$
G_H(a,b)\,
\mathbb P_H^{ab,\varnothing}(C(a)\cap S\ne\varnothing)
\le2G_H(a,\theta b).
\tag{NW14}
$$

这里 $S$ 是反射固定的分离顶点层，$a,b$ 在同一半边；反射图分成 $A,S,\theta A$，没有从 $A$ 直达 $\theta A$ 的边。左边的簇是**一对源加一条无源电流的完整簇**，不是仅其奇边分量。

其证明中值得保留的机制是：在边界自旋的平方 partition 权重下，对内部删除集 $C$，分区比 $r_C$ 满足 $\mathbb E r_C^2\le r_{C,0}\mathbb E r_C$。边界多项式的非负 Walsh 系数及 GKS 证明这条平均不等式，不能把它替换为任意有符号边界场下的逐点不等式。用非负完整分量活动量 $W_{ab}(C)$，分别展开 $g-Q$、$g-H_{ab}(S)$、$g_0$，Cauchy–Schwarz 给

$$
g-Q\le\sqrt{g_0[g-H_{ab}(S)]},\qquad
Q=G_H(a,\theta b),\quad 0\le g_0\le g.
$$

因而 $H_{ab}(S)\le2Q$；$g_0=0$ 时直接由非负展开处理。完整证明和所需 signed-field switching 的合法性见 [R2, §2]。本稿没有另造一条四源版本的反射定理。

对 $D_L$ 的六个面，在**同一个**偶周期环面内分别反射；每个反射同时保留远处第二个固定面。源都在同一半边。对六个面求和 NW14，再在固定 $N,L,w$ 下取环面极限，得到 [R2, (17)] 的完整增强分量版本

$$
h_\infty(D_L)
\le\min\left\{1,\frac{12W^2g(2(L-N))}{V}\right\},
\qquad V=\langle M_w^2\rangle_{\beta_c}.
\tag{NW15}
$$

这里 $h_\infty(D_L)$ 表示退出 $D_L$。MMS 保证反射点的相关不超过 $g(2(L-N))$。临界唯一态 [P2] 把环面局部极限与规定的自由态识别；退出事件由首次触及六个面之前的有限边决定。无需先假定无限源簇有限。

### 4.2 不用临界指数的 $N/(L-N)$ 估计

滑动尺度红外界 [P1, Theorem 5.6] 在 $d>2$、$\beta\le\beta_c$ 适用。将固定 $\beta_c$ 吸入常数，取 $K_0\ge1$ 使

$$
\chi_s\le K_0(s/r)^2\chi_r\quad(s\ge r\ge1),
\qquad \chi_r=\sum_{x\in\Lambda_r}G(x).
\tag{NW16}
$$

以下两个估计来自 [R2, §4]，也可直接推出。令 $T_N=\sum_{z\in\Lambda_{2N}}\sigma_z$。非负相关与平移不变性给 $\operatorname{Cov}(M_w,T_N)\ge W\chi_N$；NW16 给
$\operatorname{Var}T_N\le(4N+1)^3\chi_{4N}\le2000K_0N^3\chi_N$。所以

$$
V\ge\frac{W^2\chi_N}{2000K_0N^3}.
\tag{NW17}
$$

MMS 则给 $\chi_s\ge|\Lambda_{\lfloor s/3\rfloor}|g(s)\ge(s^3/27)g(s)$，故当 $s\ge N$，

$$
g(s)\le\frac{27\chi_s}{s^3}
\le\frac{27K_0\chi_N}{sN^2}.
\tag{NW18}
$$

在 NW15 中取 $s=2(L-N)$，得到

$$
\begin{aligned}
\rho_{N,L}&:=\min\{1,A N/(L-N)\},\qquad A=324000K_0^2,\\
h_\infty(D_L)&\le\rho_{N,L},\\
e_\infty(D_L)&\le2\rho_{N,L}-\rho_{N,L}^2
\le\min\{1,2A N/(L-N)\}.
\end{aligned}
\tag{NW19}
$$

最后一行由原双源法则的 NW12 得到。此常数未优化；$K_0$ 保持符号值。该界对**任意**非零非负源 $w$ 成立，不要求它光滑、分散或有均匀密度。

### 4.3 无限体积的记录法则与有限自由盒的一致性

给定有限边集 $F$，原实验的 cylinder probability 为

$$
\begin{aligned}
&\mathbb Q_H^w(a,b,c,d,n_1|_F=k,n_2|_F=\ell)\\
&=\frac{w_aw_bw_cw_d}{V_H^2}
\prod_{e\in F}\frac{J_e^{k_e+\ell_e}}{k_e!\ell_e!}
\left\langle\sigma_{a\triangle b\triangle\partial k}
 e^{-\sum_{e\in F}J_e\sigma_e}\right\rangle_H
\left\langle\sigma_{c\triangle d\triangle\partial\ell}
 e^{-\sum_{e\in F}J_e\sigma_e}\right\rangle_H.
\end{aligned}
\tag{NW20}
$$

它由删除 $F$ 后的两个电流 partition 直接得到。两个期望都是非负 partition 比，且绝对值至多 $e^{\sum_FJ_e}$，从而有一致的 factorial 计数尾。自由盒的局部自旋收敛给出相容的无限电流 cylinder 法则；环面的法则由 [P2] 有同一极限。上述局部退出事件和源法则均可在这个界下直接取极限。

固定 $N,w$ 后让 $L\to\infty$，NW19 证明所有带标记分量有限，故 $\mathcal R$ 几乎处处为有限记录。每个确定有限记录的概率是有限边 cylinder 的极限（包括所有跨越边为零）；极限记录法则总质量为一。对这个可数记录空间使用离散 Scheffé 引理，得自由外盒记录法则的 TV 收敛。于是 NW7–NW8 可逐记录传至无限体积：

$$
\boxed{
\|\mathbb Q_\infty^w-\mathbb Q_{D_L}^w\|_{\rm TV}
=e_\infty(D_L)\le2\rho_{N,L}-\rho_{N,L}^2.
}
\tag{NW21}
$$

再用 NW9，任何有限诱导自由外图 $H\supseteq\Lambda_L$ 都有
$e_H(D_L)\le e_\infty(D_L)$，所以同一个上界对这些外图一致成立。不存在把随 $R$ 变化的窗口先送向无穷再偷换外盒极限的问题；以上先固定源与窗口，全部一致性由 NW19 提供。

## 5. 原始外窗连接和无对数 Binder 连续性

令

$$
q_H(a,b,c,d)=\mathbb P_H^{ab,cd}(a\leftrightarrow c),
\qquad q_H^{D_L}=\mathbb P_H^{ab,cd}(a\leftrightarrow c\text{ 经完全位于 }D_L\text{ 的路径}).
$$

若完整源分量并 $K$ 留在 $D_L$，两个事件完全相同。因此对于任意四标记条件 $\mathcal A$，包括 NG19 的宏观分离条件，在同一原始法则下

$$
\boxed{
0\le\sum_{(a,b,c,d)\in\mathcal A}
\nu_H(a,b)\nu_H(c,d)[q_H-q_H^{D_L}]
\le e_H(D_L)\le2\rho_{N,L}-\rho_{N,L}^2.
}
\tag{NW22}
$$

外盒极限之后同样成立。这里 $q_H^{D_L}$ 仍在完整 $H$ 上抽取原两个带源电流，只限制见证路径；它与在自由盒 $D_L$ 重新抽取电流的 $q_{D_L}$ 是不同对象。NW22 不混用两种源法则。

另一方面，定义正确方差归一化的 Binder 量

$$
B_H(w)=3-\frac{\langle M_w^4\rangle_H}{V_H^2}.
$$

原始 switching 身份 [P1, (3.11)]，包括重复源，给

$$
B_H(w)/2=\mathbb Q_H^w(a\leftrightarrow c)
              =\mathbb Q_H^w(K\text{ 连通}).
\tag{NW23}
$$

重复源的检查可以直接做：例如 $a=b$ 时
$-U_4(a,a,c,d)=2G_H(a,c)G_H(a,d)$，switching 给
$G_H(c,d)\mathbb P_H^{\varnothing,cd}(a\leftrightarrow c)=G_H(a,c)G_H(a,d)$；当 $a=c$ 时事件必然成立，相关式也给 $2G_H(a,b)G_H(a,d)$。其余重复类型由配对内部及两对之间的对称性归约到这两种情形；完全重合时两边均给 $B=2$。这些物理标记不能从记录中消去。

NW21 因而直接给

$$
\boxed{
|B_\infty(w)-B_{D_L}(w)|
\le2e_\infty(D_L)
\le2[2\rho_{N,L}-\rho_{N,L}^2].
}
\tag{NW24}
$$

有限嵌套图的同一不等式由 NW8 给出。$B_{D_L}$ 使用 $V_{D_L}$，不是 $V$；没有假设 Binder 对图域或耦合单调。相对于 [R2, (30)] 经自旋高矩转移得到的 $O((N/L)[1+\log(L/N)])$ 界，NW24 对这个 Binder 观测量去掉了对数损失。原因是 Binder 已是同一完整原双源记录上的一个有界事件，不必先用无界四次矩的尾界。

## 6. 固定物理窗口的正幅度等价：量词顺序

取本单元固定 $0\ne f\in C_c^\infty(\mathbb R^3)$、$f\ge0$，令 $w_R(x)=f(x/R)$；整体乘以任何正数不改变源法则和 Binder。取固定 $C_f\ge1$ 容纳其支撑，则可用 $N_R=\lceil C_fR\rceil$。写

$$
\Theta_R=B_R/2,\qquad
\Theta_R(M)=\sum\nu_R(a,b)\nu_R(c,d)
q_\infty^{D_{\lceil MR\rceil}}(a,b,c,d).
$$

对充分大的固定 $M$，由 NW22

$$
0\le\Theta_R-\Theta_R(M)\le C_f'/M
\quad\text{对所有充分大的 }R\text{ 一致成立}.
\tag{NW25}
$$

因此对**预先指定的任意无界尺度族** $\mathcal I$，以下两个命题等价：

1. $\liminf_{R\to\infty,\ R\in\mathcal I}B_R>0$。
2. 存在一个固定有限 $M$，使
   $\liminf_{R\to\infty,\ R\in\mathcal I}\Theta_R(M)>0$。

准确的选择次序是：若第一项成立，先选 $\delta>0$ 使沿该尺度族最终有 $B_R\ge\delta$，然后选一次固定 $M$ 使 $C_f'/M<\delta/4$。此后 $\Theta_R(M)\ge\delta/4$。反向由 $\Theta_R\ge\Theta_R(M)$ 立即得到。$M$ 可以依赖这个已存在的正幅度 $\delta$，不能在每个 $R$ 处再选择不同的 $M$ 来冒充第二项。

若还要求四源宏观分离，本单元 [source-separation.md](source-separation.md) 的 $C_f\varepsilon^3$ 近源预算允许在选定 $\delta$ 后再取一个固定小 $\varepsilon>0$；继而按同样方式取固定大 $M$。两种误差都小于固定比例的 $\delta$ 时，分离且留在窗口的原连接仍有正幅度。这个推论以已有正 Binder 幅度为前提；**本稿没有证明该前提**。

在 $B_R\to0$ 的分支上，NW25 只给绝对误差，不能推出固定 $M$ 的 $\Theta_R(M)/\Theta_R\to1$。真正得到的进展是：固定窗外绕行不再是正幅度等价关系的额外独立假设；消失幅度下的相对紧性仍须区别对待。

## 7. 衰减幅度下仍可用的窗口预算与碰撞条件半径

这里仅使用此前已完成的 [pin-budget.md](pin-budget.md) PB28，不预先使用本批其他稿的新磁压加强：

$$
B_R\ge c_f\chi_R/R^3,\qquad \chi_R\ge cR.
\tag{NW26}
$$

第二项由临界 Simon 下界 [P3, (1.7)] 求和。NW22、NW24 与 NW26 给出实际原源相对预算

$$
\begin{aligned}
\frac{\displaystyle\sum_{\mathcal A}\nu_R^{\otimes2}
 [q_\infty-q_\infty^{D_{L_R}}]}{B_R}
&\le C_f\frac{R}{L_RB_R}
\le C_f\frac{R^4}{L_R\chi_R},\\
\frac{|B_R-B_{R,D_{L_R}}|}{B_R}
&\le C_f\frac{R^4}{L_R\chi_R}
\qquad(L_R\ge2N_R).
\end{aligned}
\tag{NW27}
$$

例如任何 $L_R=\lceil R^{3+\eta}\rceil$、$\eta>0$ 已给 $o(1)$。更自然的充分条件是 $L_R\chi_R/R^4\to\infty$。这是明确的增长窗口，物理直径 $L_R/R$ 不固定。本批若进一步加强 $B_R$ 下界，可以直接在 NW27 第一项的 $R/(L_RB_R)$ 处代入；这些组合由综合稿统一记录。

还可得到一个直接描述原碰撞分量的结果。对固定 $R$，在原 $\mathbb Q_\infty^{w_R}$ 下条件于 $a\leftrightarrow c$，令 $\mathscr R(K)=\max_{z\in K}\|z\|_\infty$。NW19 与 NW23 给

$$
\boxed{
\mathbb Q_\infty^{w_R}(\mathscr R(K)\ge L\mid a\leftrightarrow c)
\le\min\left\{1,C_f\frac{R}{LB_R}\right\}
\quad(L\ge2N_R).
}
\tag{NW28}
$$

这是实际原连接事件条件化后的法则，不是增强簇相交法则。对任意固定 $0<p<1$，积分这个尾界，并用 $0<B_R\le2$，可得

$$
\mathbb E[\mathscr R(K)^p\mid a\leftrightarrow c]
\le C_{f,p}(R/B_R)^p
\le C_{f,p}(R^4/\chi_R)^p.
\tag{NW29}
$$

具体地，对 $t\ge2N_R$ 积分
$p t^{p-1}\min\{1,C_fR/(tB_R)\}$，在 $t\asymp R/B_R$ 处分段即可；$p<1$ 正是第二段可积的范围。这给出碰撞条件分量的确定性多项式尺度控制，不提供其原尺度 $R$ 上的统一条件紧性。

此前 [R1] 对四个不同且分离的固定剖面，以最小两点相关 $m_R$ 归一化得到 $C/(Lm_R^2)$ 的碰撞条件尾。本稿使用的是同一个 $w_R$ 的两对原 $\nu_R$ 源，依靠正锥方差下界和 Binder 预算得到 NW28–NW29；没有把四个不同剖面的 source normalizer 默认为本稿的 $V_R^2$。

## 8. 探索边界和下一步

本稿支付了 NG19 的**原源平均绝对外窗误差**，并给出增长窗口的原 Binder 相对误差。它还证明完整原双源记录可由真实自由盒法则逼近，且 Binder 的比较误差是 $O(R/L)$。所有这些都保持原始源权重、两条原电流、重复标记和任意未标记接力分量。

尚未支付的是一个固定物理窗口内的正连接幅度，或足以产生它的原奇偶分量交叠、原证书 capacity 下界。NW25 将全局正幅度与固定窗口正幅度等价化，但没有制造正幅度。NW28 的条件法则含 $1/B_R$，所以在可能的 $B_R\to0$ 分支上，不能由本稿宣称条件分量在 $R$ 尺度紧；NW27 也不能变成逐奇偶纤维的相对 $q$ 比较。

探索中考虑过“把全局 tree diagram 的相交结点强制放在窗外”这条快捷路线。原连接见证可能在窗外只经过度二段，且两种颜色的未标记分量可以交替接力；现成的加无源电流交叠上界没有给这个局部化事件的对应关系。因此本稿没有使用那个未经证明的推断。完整 source-component clearing 与记录密度比较给出了无需该推断的替代证明。

这不是对原非高斯命题的否定或完成。固定纯幂归一化、全序列场律唯一性、非高斯正幅度和特殊共形协变均未由此解决。

## 来源与适用范围记录

下列 Phase 1 文件均从 `TheorySwampland/ising-model` 的只读固定 revision `ad44e35149b82033b1705c47aabe30227b469c73` 取得并读取。它们提供采用的研究推导；本稿不把既有审查标签当作额外证明。

- **[R1]** [collision-component-escape.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-defect/work/collision-component-escape.md)，blob `703b7d359ea11c5fc8c07e22bdd0d04fad932147`：原双源 complete-component union-hitting 因子化；四个分离剖面的条件碰撞逃逸。
- **[R2]** [native-component-finite-volume-localization.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md)，blob `7884d5518d30a644b4882b25fff05251cf61dc5a`：单对源奇边完整记录的精确 TV；reflected screen 的重建；正锥方差和滑动 IR；先前带对数的 Binder 连续性。
- **[R3]** [mixed-buffer-exterior-neutrality.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/mixed-buffer-exterior-neutrality.md)，blob `25ce4b0216899dcaabdc3d807202f68ac3aff20c`：current partition 顶点 log-supermodularity、完整增强源簇的 $CN/(L-N)$ 逃逸和正确的三种 source normalizer 比较。
- **[P1]** Aizenman–Duminil-Copin, [*Marginal triviality of the scaling limits of critical 4D Ising and $\phi^4_4$ models*](https://arxiv.org/html/1912.07973v4)，公开原文重新打开并核对：§3.1 switching、(3.11) 原双源四点恒等式、Theorem 5.6 的 $d>2$ 滑动 IR。未采用其中只在四维成立的 Gaussian 结论。
- **[P2]** Aizenman–Duminil-Copin–Sidoravicius, [*Random Currents and Continuity of Ising Model's Spontaneous Magnetization*](https://arxiv.org/html/1311.1937v3)，公开原文核对 Corollary 1.4/1.5 与 Proposition B.1：本三维最近邻模型的临界唯一态以及周期/自由局部极限的识别。
- **[P3]** Duminil-Copin–Panis, [*New lower bounds for the (near) critical Ising and $\varphi^4$ models' two-point functions*](https://arxiv.org/html/2404.05700v2)，公开原文核对 (1.7) 所记录的临界 Simon 下界，仅用于 $\chi_R\ge cR$；未假设临界指数存在。

NW4–NW9、NW21 和 NW24 是本稿对原双源完整记录所增加的推导；NW10–NW19 的已有机制明确归属 R1–R3。全部结论由这些解析恒等式、比较和具名输入导出，没有使用数值未违例作为证明。
