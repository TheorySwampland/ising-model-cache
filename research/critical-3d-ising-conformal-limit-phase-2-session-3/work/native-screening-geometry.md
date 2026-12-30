# 集体原电流屏蔽的局部相交、内容下界与空洞控制

日期：2026-10-29。第七批探索，远端起点
`main@9d328408537c028a3687382f527a8eb20de97dbd`。
本批完整重读 `ENTRY.md`。本稿只研究题面的三维最近邻临界自由态，
不假设临界指数、纯幂归一化或正 Binder 下界。

## 1. 本批的实际模型结论

[current-deletion-flow.md](current-deletion-flow.md) 的 CD29–CD30 已给出
一个增长步数的真正电流删除实验。以原方差归一化的非负源 $w_R$，
在每个当前自由余图按其真正的两点源权重抽取一条有源电流和一条
无源电流，删除二者的完整 marked 分量。设最终删集为 $U$、
余图为 $D=H\setminus U$，则

$$
N_R=\lceil W_R^2\eta_R\rceil,\qquad
E v(D)\le C_f\eta_R,\qquad
E\frac{\sum_{x\in U}w_R(x)}{W_R}\le C_f\eta_R,
\qquad \eta_R\longrightarrow0.
\tag{SG1}
$$

这里 $H$ 是真正有限自由外盒，$v(D)=\langle X_D^2\rangle_D$，
源系数始终限制原 $w_R$，不重新归一化。过程不独立同分布；
也不把其增长个数的分量换成一条原分量。

本稿把 SG1 转成如下空间结论。在任意一个固定正源核心内，取
网格边长量级为 $\ell_R$ 的源盒 $A_j$，其中

$$
\ell_R\to\infty,\qquad \ell_R/R\to0,\qquad
\varepsilon_R:=\eta_R\frac{\chi_R}{\chi_{\ell_R}}\longrightarrow0.
\tag{SG2}
$$

存在固定的 $M_0<\infty$，使除期望比例
$O_f(\varepsilon_R+\eta_R)$ 的坏盒外，每个好盒都满足：

$$
\boxed{
\begin{aligned}
&\mathbb Q_{H,f_R}^{\rm odd}\!\left(
a,b\notin U,\ C\cap U\cap\Lambda_{M_0\ell_R}(z_j)\ne\varnothing
\ \middle|\ a,b\in A_j\right)\ge\frac34,\\
&\mathcal H^2_\infty\!\left(U\cap\Lambda_{M_0\ell_R}(z_j)\right)
\ge c_f\frac{\ell_R^3}{\chi_{\ell_R}}.
\end{aligned}}
\tag{SG3}
$$

$\mathbb Q_{H,f_R}^{\rm odd}$ 是**原全图 $H$ 上、原剖面 $f_R$ 的
单有源电流奇边法则**；这里仅对实际源对所在的盒条件化。没有把
两个源换成独立均匀点，也没有在 $D$ 中重抽这条探测电流。$C$ 为
其原 marked 奇边分量；原图的全部未标记奇边分量仍在原法则中。
SG3 的事件明确要求两个物理源都未被删除。

滑动尺度红外界给 $\chi_R/\chi_\ell\le C(R/\ell)^2$，所以一个
无临界指数的具体选择是

$$
\ell_R=\lceil R\eta_R^\alpha\rceil,
\qquad 0<\alpha<\frac12,
\qquad \varepsilon_R\le C\eta_R^{1-2\alpha}.
\tag{SG4}
$$

另一方面，删集在正源核心中的顶点密度期望只有 $O_f(\eta_R)$。
其 $C\ell_R$ 邻域却覆盖该核心除趋零体积分数外的全部顶点。
更强的统一空洞界为：对核心中的任意球，若半径 $r$ 的球完全
避开 $U$，则 $v(D)\ge c_f(r/R)^5$。于是

$$
\boxed{\quad
P_H\{\text{核心中存在半径 }hR\text{ 的无删点球}\}
\le C_f\eta_R h^{-5}
\quad}
\tag{SG5}
$$

在 $hR$ 大于固定格点常数且 $h$ 小于核心边距时成立。
这些是实际 CD 删除并集的空间下界。它们尚未把集体屏蔽压缩到
有界个数的原分量，因而不证明正 Binder 幅度。

## 2. 归一化、正源核心与三个已付输入

写

$$
f_R(x)=f(x/R),\quad V_R=\langle(\sum_x f_R(x)\sigma_x)^2\rangle,
\quad w_R=f_R/\sqrt{V_R},\quad W_R=\sum_xw_R(x),
$$
$$
\chi_r=\sum_{x\in\Lambda_r}G(x),\qquad
\eta_R=m_c(W_R\|w_R\|_\infty).
\tag{SG6}
$$

$G$ 和无下标的自旋期望均为规定的无限临界自由态。固定两个
同心闭立方体 $Q_0\Subset Q_1\Subset\{f>0\}$，并取
$0<m_f\le f\le M_f$ 于 $Q_1$。常数可依赖 $f,Q_0,Q_1$，
以及随后固定的 $M_0$；不能依赖 $R,\ell,H$ 或删除历史。

所用已有输入如下。

1. **真实删除预算。** SG1 是 CD29–CD30。另用 CD23 的
   $E\sum_{x\in U}w_R(x)c_R(x)\le C_f\eta_R$，其中
   $c_R(x)=\langle X_R\sigma_x\rangle$ 为原无限态的行。
   该计费在随机余图生成以后仍使用原行，没有以余图行替代。
2. **正源及尺度估计。** $V_R\asymp_f R^3\chi_R$；对 $g$ 支撑在
   $\Lambda_\ell(z)$、且在该盒上 $m_f\le g\le M_f$，有
   $V_\infty(g)\asymp_f\ell^3\chi_\ell$ 和
   $\sup_x\sum_y g(y)G(x,y)\le C_f\chi_\ell$。
   这些是 SS12–SS13 的同一正源求和论证；不要求 $g$ 光滑。
   ADC [P1, Theorem 5.6] 给
   $\chi_R/\chi_\ell\le C(R/\ell)^2$，$1\le\ell\le R$。
   临界 Simon 界给 $\chi_\ell\ge c\ell$。
3. **原记录的局域化。** NW19–NW21 对任意非零非负源 $g$、
   $\operatorname{supp}g\subset\Lambda_\ell(z)$，以及任何
   $H\supset\Lambda_{M\ell}(z)$，一致给
   \[
   \mathbb Q_{H,g}^{\rm odd}
       (C\not\subset\Lambda_{M\ell}(z))\le e_M,
   \qquad e_M\le\min\{1,C/(M-1)\}.
   \tag{SG7}
   \]
   证明中把单条原奇边分量包含在 NW 的两条原有源电流完整 marked
   并集中，只用于退出概率的上比较。没有将增强后的命中概率用作
   原相交的下界。NW7 的质量比较还给
   $V_H(g)\ge V_{\Lambda_{M\ell}}(g)\ge\sqrt{1-e_M}\,V_\infty(g)$。

本批核对了 [P1] 的确切 $d>2$、$\beta\le\beta_c$ 范围。它使用
指数 $2$，因此 SG4 的范围是 $\alpha<1/2$，不必停在仅用体积
比较所得的 $\alpha<1/3$。

## 3. 有限图的原奇边命中与真实余域方差

对任意有限自由铁磁图 $H$ 和非负源 $g$，记

$$
V_H(g)=\sum_{a,b}g(a)g(b)G_H(a,b),\qquad
\nu_{H,g}(a,b)=\frac{g(a)g(b)G_H(a,b)}{V_H(g)}.
\tag{SG8}
$$

抽取 $\nu_{H,g}$ 的有序源对，再抽边界 $a\triangle b$ 的原奇边
图。$C$ 是包含 marked 顶点 $a$ 的完整奇边分量。若 $a=b$，
边界虽抵消，marked 分量仍保留；它可能包含偶环，也可能为孤点。

### 3.1 已有 vacancy 恒等式及其方向

固定删除集合 $U$。令 $\zeta_0$ 为原无源奇边图，$S_U(\zeta_0)$
为其全部触及 $U$ 的分量之并，包含 $U$ 中的孤点。Phase 1
[R1, (2)–(3)] 的精确式为

$$
\mathbb Q_{H,g}^{\rm odd}(C\cap U=\varnothing)
=E_H^{\rm even}\frac{V_{H\setminus S_U}(g)}{V_H(g)}
\le\frac{V_{H\setminus U}(g)}{V_H(g)}.
\tag{SG9}
$$

为说明所用的法则，固定所有触及 $U$ 的偶分量及内部奇边，设其
顶点并为 $S$、内部权重为 $W(s)$。跨出 $S$ 的奇边必须全空。
无源配置的剩余权重为 $W(s)Z_{H\setminus S}^{\rm even}$；
原带源分量避开 $U$ 时，源对都在外部，剩余总权重正好多出因子
$V_{H\setminus S}(g)$。逐记录求和即得等号。由于 $S\supset U$，
自由域单调性给不等号。这一已有因子化保留所有未标记分量。

SG9 的含义是：**真实删图方差很小时，一条独立原奇边分量必须
以高概率命中删集**。没有揭示这条探测电流的完整外部奇边，故不
产生 CB14–CB16 的面积级多端口逆归一化成本。

### 3.2 一个保留真实余图的几何下比较

对上述局部限制源 $g$，记 $s_\ell=\chi_\ell/\ell^3$。
NS 的原球命中上界在这些有限图上一致为

$$
\mathbb Q_{H,g}^{\rm odd}(C\cap\Lambda_r(y)\ne\varnothing)
\le\min\{1,C_f s_\ell(r+1)^2\}.
\tag{SG10}
$$

这里可直接重建所需范围：原单点访问上界为
$q_H(x)\le F_{H,g}(x)^2/V_H(g)\le C_fs_\ell$，
源的单端边缘至多 $C_f\ell^{-3}$。连通分量命中一个球时，或者
两个物理源都在球内，或者分量命中球的内边界。因此 $r\le\ell$
时，球命中概率至多
$C_f[(r+1)^3/\ell^3+s_\ell(r+1)^2]$；用
$\chi_\ell\ge c\ell$ 吸收第一项。$r>\ell$ 时增大常数后右侧
未截断项至少为 $1$。原单点访问仅使用 ADC A.10 的增强分量作为
上界，正是 [native-separator.md](native-separator.md) 的方向。

定义离散二维 Hausdorff 内容

$$
\mathcal H^2_\infty(S)=
\inf\left\{\sum_k(r_k+1)^2:
 S\subset\bigcup_k\Lambda_{r_k}(y_k),\ r_k\ge0\right\}.
\tag{SG11}
$$

球覆盖并集界给 $Q(C\cap S\ne\varnothing)\le
C_fs_\ell\mathcal H^2_\infty(S)$。结合 SG7、SG9，得到对**任意**
$U\subset H$ 的确定性下比较

$$
\boxed{
\frac{V_{H\setminus U}(g)}{V_H(g)}
\ge
\left[1-e_M-C_f\frac{\chi_\ell}{\ell^3}
\mathcal H^2_\infty(U\cap\Lambda_{M\ell}(z))\right]_+.
}
\tag{SG12}
$$

具体地，SG9 先给方差比不小于原分量避开 $U$ 的概率；命中 $U$
但未命中其窗内部分，必先退出窗口，成本至多 $e_M$。SG12 没有
把 $H\setminus U$ 的核替成 $G_H$。外窗中的 $U$ 可以任意复杂，
其影响已经由原探测分量退出概率支付。

SG12 是本稿使用的局部下比较。它说明低内容的局部删集不能将
相应源的真实余域方差压低。SG9 与 SG10 各自是已有输入；新增的是
将这个下比较用于实际 CD 并集，得到下面的多数盒、原条件源相交
与统一空洞结论。

## 4. 互不相交的原源盒与局部方差总预算

令 $A_j=\Lambda_\ell(z_j)$ 为一个规则网格中完全包含于 $RQ_0$
的两两不交立方体；网格间距取 $2\ell+1$。舍去边界不完整盒。
当 $\ell/R\to0$ 时，盒数 $J=J(R,\ell)$ 满足

$$
J\asymp_f(R/\ell)^3,
\qquad
|RQ_0\setminus\bigcup_jA_j|\le C_fR^2(\ell+1).
\tag{SG13}
$$

固定 $M_0$ 使 $e_{M_0}\le1/16$。充分大 $R$ 时，所有
$B_j=\Lambda_{M_0\ell}(z_j)$ 均在 $RQ_1$ 中。$A_j$ 两两不交；
$B_j$ 可相交，重数有固定上界。本稿不把其内容当成可直接相加的
全局容量。

置

$$
g_j=f_R\mathbf1_{A_j},\quad V_j=V_H(g_j),\quad
z_j(D)=\frac{V_D(g_j)}{V_j},\quad
p_j(U)=\mathbb Q_{H,g_j}^{\rm odd}(a\in U\text{ 或 }b\in U).
\tag{SG14}
$$

所有 $H\supset RQ_1\cup\operatorname{supp}f_R$ 上，SG7 保证
$V_j\asymp_f\ell^3\chi_\ell$，一致于 $j,R,\ell,H$。
由于 $g_j$ 支撑不交，$\sum_jg_j\le f_R$，且全部相关非负，

$$
\sum_jV_D(g_j)\le V_D(f_R)=V_Rv(D).
\tag{SG15}
$$

因此这是**同一个随机余图上**的确定性界：

$$
\frac1J\sum_j z_j(D)
\le C_f\frac{\chi_R}{\chi_\ell}\,v(D).
\tag{SG16}
$$

另一方面，局部源单端边缘至多 $C_f\ell^{-3}$，故
$\sum_jp_j(U)\le C_f\ell^{-3}|U\cap RQ_0|$。在正源核心
$w_R\ge m_f/\sqrt{V_R}$，而 $W_R\sqrt{V_R}=\sum_xf_R(x)\le
C_fR^3$。所以 CD 的原删源预算给

$$
E_H\frac{|U\cap RQ_1|}{R^3}\le C_f\eta_R,
\qquad
E_H\frac1J\sum_jp_j(U)\le C_f\eta_R.
\tag{SG17}
$$

这一步只控制正源核心中的顶点密度，不声称原源窗外的删集体积小。

## 5. 多数小盒中的实际原源相交

在生成删除历史之后，独立抽一条原 $H$ 上源为 $g_j$ 的奇边
电流。SG9、SG7 和源端点并集界逐 $U$ 给

$$
\begin{aligned}
h_j(U)&:=\mathbb Q_{H,g_j}^{\rm odd}
 (a,b\notin U,\ C\cap U\cap B_j\ne\varnothing)\\
&\ge1-z_j(D)-e_{M_0}-p_j(U).
\end{aligned}
\tag{SG18}
$$

称 $j$ 为好盒，若 $z_j(D)\le1/16$ 且 $p_j(U)\le1/16$。
则 $h_j(U)\ge13/16\ge3/4$。SG1、SG16–SG17 给

$$
E_H\frac{\#\{j:\ j\text{ 坏}\}}J
\le C_f\left[\eta_R\frac{\chi_R}{\chi_\ell}+\eta_R\right].
\tag{SG19}
$$

若 $a_R=\eta_R\chi_R/\chi_\ell+\eta_R\to0$，Markov 还给：以
至少 $1-C_f\sqrt{a_R}$ 的历史概率，好盒比例至少 $1-\sqrt{a_R}$。
这个结论不要求各盒的好坏或局部电流独立。

关键的源权重识别是精确的：

$$
\mathbb Q_{H,g_j}^{\rm odd}
=\mathbb Q_{H,f_R}^{\rm odd}(\,\cdot\mid a,b\in A_j).
\tag{SG20}
$$

原源条件化的归一化因子正是 $V_j$，其两点核仍为 $G_H$。
因此 SG18–SG20 证明 SG3 的第一行，且不是改变源先验后的替代
下界。由 SG10–SG11，$h_j(U)\ge3/4$ 又推出 SG3 第二行。
好盒中的碰撞可能来自删集中任意多个历史分量，未指定某一分量。

### 同一原全局源法则中的总质量及归一化消去

令 $\mathcal A_\ell=\bigcup_j\{a,b\in A_j\}$，
$p_{H,\ell}=\nu_{H,f_R}(\mathcal A_\ell)=\sum_jV_j/V_H(f_R)$。
在固定 $R$ 的外盒充分大时，$V_H(f_R)\asymp V_R$，因而

$$
p_{H,\ell}\asymp_f\frac{\chi_\ell}{\chi_R}.
\tag{SG21}
$$

记 $\mathcal J_\ell(U)$ 为“$a,b$ 同属某个 $A_j$，两源都在 $D$，
且其原分量在相应 $B_j$ 内碰到 $U$”。将 SG18 乘以原源质量
$V_j/V_H(f_R)$ 后求和，真实局部归一化因子完全消去：

$$
\boxed{
\mathbb Q_{H,f_R}^{\rm odd}(\mathcal J_\ell(U))
\ge(1-e_{M_0})p_{H,\ell}
-\frac{V_D(f_R)}{V_H(f_R)}-2\pi_{H,f_R}(U),
}
\tag{SG22}
$$

其中 $\pi_{H,f_R}$ 为原单端源边缘。最后一项使用原端点法则；
没有把每个局部的 $p_j$ 均当成无条件概率再相加。
CD 原行预算保证 $E_H\pi_{H,f_R}(U)\le C_f\eta_R$。
因此，对独立于删除历史的原全局探测电流，

$$
\boxed{
\begin{aligned}
P_H(\mathcal J_\ell(U)\mid\mathcal A_\ell)
&\ge1-e_{M_0}-C_f\eta_R\frac{\chi_R}{\chi_\ell},\\
E_H\mathbb Q_{H,f_R}^{\rm odd}(\mathcal J_\ell(U))
&\ge c_f\frac{\chi_\ell}{\chi_R}-C_f\eta_R.
\end{aligned}}
\tag{SG23}
$$

左边第一式的条件只涉及原探测电流的源，$\mathcal A_\ell$ 是
确定网格事件；历史在该条件下仍是原 CD 法则。由于原源对同盒
的质量可以趋零，SG23 没有提供无条件的正 Binder 常数。

若希望条件相交概率趋于 $1$，可令窗口倍数 $M_R\to\infty$，同时
$M_R\ell_R/R\to0$。SG22–SG23 仍成立且 $e_{M_R}\to0$；源盒
$A_j$ 和 $p_{H,\ell}$ 不变，只扩大见证窗口。此时窗口重叠数随
$M_R$ 增长，不能继续把它作为固定重数使用。

## 6. 实际删集的细网格与统一空洞界

每个好盒都满足 $U\cap B_j\ne\varnothing$。因此其源盒 $A_j$
中的每个点距 $U$ 至多 $(M_0+1)\ell$。结合 SG13、SG17、SG19，

$$
\begin{aligned}
E_H\frac{|U\cap RQ_0|}{R^3}&\le C_f\eta_R,\\
E_H\frac{|RQ_0\setminus\mathcal N_{(M_0+1)\ell}(U)|}{R^3}
&\le C_f\left[\eta_R\frac{\chi_R}{\chi_\ell}+\eta_R+
\frac{\ell+1}{R}\right].
\end{aligned}
\tag{SG24}
$$

取 SG4 时，第二行右侧为
$O_f(\eta_R^{1-2\alpha}+\eta_R^\alpha)$。例如 $\alpha=1/3$
给 $O_f(\eta_R^{1/3})$。删集本身在正源核心的密度趋零，但在
趋零物理半径上的邻域占据几乎全部核心。这不是删集形成拓扑
分隔面的断言；细长多分量并集也可能满足该必要条件。

### 最大空洞不需要网格并集界

若 $z\in RQ_0$、$r\le c_fR$，且
$U\cap\Lambda_r(z)=\varnothing$，取
$\ell=\lfloor r/M_0\rfloor$，源 $g=f_R\mathbf1_{\Lambda_\ell(z)}$。
当 $r$ 大于固定常数时，$\Lambda_{M_0\ell}(z)\subset\Lambda_r(z)$
且所有这些盒在 $RQ_1$ 中。SG12 的局部内容为零，故

$$
V_D(f_R)\ge V_D(g)\ge(1-e_{M_0})V_H(g)
\ge c_f r^3\chi_r.
\tag{SG25}
$$

最后一步只使用固定倍数的 susceptibility 比较。除以
$V_R\le C_fR^3\chi_R$，再用滑动红外界，得到

$$
\boxed{\quad
v(D)\ge c_f\frac{r^3\chi_r}{R^3\chi_R}
\ge c_f(r/R)^5.
\quad}
\tag{SG26}
$$

这是每个实际余域的确定性不等式，故即使中心 $z$ 随整个删除
历史选择，也无需为所有中心支付一个 $R^3$ 并集成本。SG1 的
Markov 界直接给 SG5。特别地，任意 $0<\gamma<1/5$ 下，以至少
$1-C_f\eta_R^{1-5\gamma}$ 的概率，正核心中的每个顶点距删集
不超过 $C_fR\eta_R^\gamma+O_f(1)$。

### 格点尺度与外盒次序

由 PE12，$W_R^2\eta_R^2\ge3/16$。NE25 已重建
$\chi_R\ge cR^{4/3}$，故 $W_R^2\le C_fR^{5/3}$，从而
$\eta_R\ge c_fR^{-5/6}$。所以 SG4 的 $\ell_R$ 至少为
$c_fR^{1-5\alpha/6}\to\infty$；SG5 的
$R\eta_R^\gamma$ 也趋于无穷。没有把格点尺度压至小于 $1$。
事实上，仅用 $\chi_R\ge cR$ 也足以保证这些尺度增长。

所有历史首先在有限自由 $H$ 构造。SG12、SG15–SG20、SG24–SG26
在包含所需缓冲盒的每个 $H$ 上一致成立。涉及 SG21–SG23 的
原全局方差分母时，先固定 $R$ 耗尽 $H$，使
$V_H(f_R)/V_R\to1$，再令 $R\to\infty$。不假定存在已经证明
唯一的无限域完整删除链，也不交换增长网格与外盒极限。

## 7. 进展、未支付量及完整外揭示的区别

本稿支付的是一个实际空间下比较：CD 的集体屏蔽在绝大多数
中观源盒内，已经迫使独立原单电流产生固定概率的局部命中；
源按原两点核条件化，且碰撞不是由直接删去源端点造成。
由此得到每盒的二维内容下界、稀疏删集的细网格覆盖和最大空洞
控制。SG22 还给一个可累加的原源归一化消去式。

这些结果未支付下列升级。

- 命中的对象为 $N_R$ 个历史分量之并；没有证明某个固定个数的
  原分量承担该局部相交的正比例。后续各分量来自真实随机余域，
  不能按独立原全图电流处理。
- 局部内容不是正 Green 容量，多个窗口的内容下界也不直接相加
  为一条原分量的容量。SG24–SG26 不断言存在拓扑分隔面。
- SG23 所选原源对位于同一中观源盒，其无条件质量为
  $\asymp\chi_\ell/\chi_R$，可以趋零。它不证明原两源有宏观
  分离，更不证明两条独立原 marked 分量的正相交幅度。
- 本稿对删集 $U$ 条件化后，另抽**完整原图**探测电流，使用
  vacancy 因子化和退出上界。它没有揭示这条电流的完整外部奇边，
  因而与 CB 的典型面积级多端口成本不冲突，也没有恢复被 NE
  排除的逐记录 susceptibility 驻留。

继续压缩时，一个明确未解量是：SG3 的局部命中概率中，是否有
固定比例可由有界个数、且与原 $f_R$ 全图两源法则可比较的历史
分量承担。现有 SG16 是方差的可加预算；它不提供这种分量法则
或选择偏差的比较。原题的正 Binder、全律唯一性、纯幂归一化和
共形协变义务均保持未解。

## 来源与本批新增部分

- **[P1]** M. Aizenman, H. Duminil-Copin,
  [*Marginal triviality of the scaling limits of critical 4D Ising and
  $\phi^4_4$ models*](https://arxiv.org/html/1912.07973v4)，
  Theorem 5.6，式 (5.24)，本批公开原文核对；该滑动尺度结论的
  范围为所有 $d>2$ 的最近邻铁磁模型、$\beta\le\beta_c$，不是
  只适用于标题中的四维。A.10 是 NS 原单点访问上界的原始输入。
- **[R1]** Phase 1
  [native-capacity.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-2/msg/native-capacity.md)，
  blob `32998b974c7a06e130d0c59549b2e682b873f3c8`，本批完整读取正文；其 Proposition 1、
  (2)–(3) 已证明 SG9。本文不重新认领 vacancy 恒等式，也不使用
  该稿明确排除的逐偶配置混合删除次模性。
- 本单元 [current-deletion-flow.md](current-deletion-flow.md)
  CD21–CD30：原链定义、实际余图中的访问恒等式和 SG1 的来源；
  本批读取所采用段落的完整证明。
- 本单元 [native-window.md](native-window.md) NW7、NW19–NW21：
  任意非负源的原完整记录退出及有限自由盒方差比较；
  [native-separator.md](native-separator.md)：SG10 的连通边界计数；
  [source-separation.md](source-separation.md) SS12–SS13：正源方差
  与行上界；[native-entrance.md](native-entrance.md) NE25：此处仅为
  保证格点尺度增长所用的既有 susceptibility 下界。

本批新增推导是 SG12 的真实余图几何下比较、SG16–SG24 的实际
CD 多数盒及原条件源相交、SG22 的原源总预算消去，以及
SG25–SG26 的无并集成本空洞控制。旧输入的审查标签不作为新增
定理的独立认证。全部证明为解析推导，没有以数值未见反例代替
临界下界。
