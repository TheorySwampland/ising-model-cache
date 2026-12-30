# 完整外部奇边揭示的面积级成本，以及原碰撞的短端口剥离

日期：2026-10-29（UTC）。第六批基线：`63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d`；上一批本单元发布于 `c2dee357`。本稿只新增此文件。状态：作者解析推导，未声称独立复核或文献首创。

## 主结论与范围

本批尝试把 [native-entrance.md](native-entrance.md) 的入口权重接到球内驻留与原碰撞上。完整揭示一个立方盒外的奇边之后，盒内一般不是两个端口的原电流：**未标记奇边分量也在盒界留下大量奇源**。这个问题在真实原源平均中已经有面积阶的定量下界。

令 $D=\Lambda_r(z)$ 是完整临界立方盒，$A_D$ 是原外部记录诱导的全部盒内奇源，$G_D(A_D)$ 是该自由盒的实际多点相关。对任意原两源电流，包括重复物理标记，存在只依赖 $\beta_c$ 的常数，使

$$
\boxed{
\mathbb P\left(|A_D|\ge cr^2,\quad
cr^2\le\log\frac1{G_D(A_D)}\le Cr^2\right)
\ge1-e^{-cr^2}.
}
\tag{CB1}
$$

上下常数可在不同出现处改变。上侧的逆相关界实际逐记录成立。特别地，在原有源权重下

$$
\boxed{
e^{cr^2}\le\mathbb E\frac1{G_D(A_D)}\le e^{Cr^2}
}
\tag{CB2}
$$

对所有充分大的 $r$ 成立，并且统一于足够大的自由外盒、两个源位置及它们的原混合。

原外部记录概率确实含有 $G_D(A_D)$。把驻留上界中的逆因子与它消去，得到的外部正测度总质量**正好是 CB2 的期望**。因此这种消去并没有产生有界、甚至多项式的原平均成本。该阻碍发生在原临界立方格的压倒性概率记录上，不是稀有奇偶纤维或另一个图模型。

配套结论是一个保留真实内图与源权重的短端口碰撞剥离界。它只在外部记录确实满足完整端口条件时使用，不把其余未标记分量丢弃。本文没有证明正 Binder 振幅，也不否定只揭示一部分边的 first-target 首入口路线。

## 1. 原源法则、完整外部记录和实际内源

先取有限自由盒 $H\subset\mathbb Z^3$，所有最近邻耦合为 $\beta_c$，记 $t=\tanh\beta_c\in(0,1)$。对任意子图 $K$ 和偶集 $A$，令

$$
Z_K^A=\sum_{\partial\eta=A}t^{|\eta|},\qquad
G_K(A)=Z_K^A/Z_K^0.
\tag{CB3}
$$

这里 $\eta$ 是原电流的整个奇边图。$G_K(\varnothing)=1$，两个相同物理标记只在边界集合中抵消。

固定非零非负源 $w$，使用原来的

$$
V_H=\sum_{a,b}w_aw_bG_H(a,b),\qquad
\nu_H(a,b)=w_aw_bG_H(a,b)/V_H.
$$

抽取原有序源对 $(a,b)\sim\nu_H$ 和原源电流。联合奇边权重为

$$
\mathbb Q_H(a,b,\eta)
=\frac{w_aw_b}{V_HZ_H^0}
\mathbf1_{\{\partial\eta=\{a\}\triangle\{b\}\}}t^{|\eta|}.
\tag{CB4}
$$

令 $D=\Lambda_r(z)$，假设 $H$ 包含它的一格外领。揭示所有不属于 $E(D)$ 的奇边，所得外部记录为 $\xi$。记 $S_{ab}=\{a\}\triangle\{b\}$，则真正剩余源为

$$
\boxed{A_D=(S_{ab}\cap D)\triangle((\partial\xi)\cap D).}
\tag{CB5}
$$

因此 $A_D\subseteq\partial_{\rm in}D\cup(\{a,b\}\cap D)$，且 $|A_D|$ 为偶数。条件于 $(a,b,\xi)$，盒内的**整个**奇边法则恰为

$$
\mathbb Q_H(\eta_D\mid a,b,\xi)
=\frac{t^{|\eta_D|}}{Z_D^{A_D}}
\mathbf1_{\{\partial\eta_D=A_D\}}.
\tag{CB6}
$$

所有未标记分量仍在该法则中。只有在已经证明 $A_D=\{u,v\}$ 时，才可称其为两源 $uv$ 法则。原标记在盒内时必须加入 CB5；若原标记重合，其 parity 项抵消，但物理标记在后面的组件归属中仍保留。

## 2. 跨界 plaquette 给真实端口数的面积下界

在 $D$ 的一张平面侧面选 $M\ge c_0r^2$ 个两两不交的跨界基本方格。以右侧面为例，每个方格的顶点为

$$
u=(z_1+r,y,z'),\quad v=u+e_2,\quad
u^+=u+e_1,\quad v^+=v+e_1.
$$

令 $y,z'$ 避开棱角并以步长 3 取值，就得到所需的顶点不交族。每个方格有两条跨界边、一条盒内边和一条盒外边。它们都属于原立方格，耦合不变。

先固定物理标记 $a,b$，再条件于这些方格边集以外的全部奇偶记录。对每个方格，它四个顶点所需的剩余 parity 已被确定。任一正概率外部条件下，可行方格模式恰有两种，互为翻转整个四边 cycle。若一种有 $j$ 条奇边，另一种有 $4-j$ 条，权重为 $t^j,t^{4-j}$。故两种通道各自的条件概率均至少

$$
p_*:=\frac{t^4}{1+t^4}>0.
\tag{CB7}
$$

不同方格顶点不交，给定其余边后，parity 约束和权重逐方格分解，所以这些二元选择**条件独立**。此处条件的是原奇边法则；没有假设全体奇边相互独立。

翻转一个方格会同时翻转 CB5 中 $u,v$ 两个内端点是否属于 $A_D$。即使 $u$ 或 $v$ 恰为原源，这两个状态仍同时取反。两个通道中至少一个使 $A_D\cap\{u,v\}$ 非空；若状态分别是 $(1,0)$ 和 $(0,1)$，两个通道都非空。

令 $X_j=\mathbf1_{\{A_D\cap\{u_j,v_j\}\ne\varnothing\}}$。上述条件下，$X_j$ 独立且 $\mathbb P(X_j=1\mid\text{其余边},a,b)\ge p_*$。因此 Chernoff 界给

$$
\mathbb P\left(\sum_{j=1}^M X_j<\frac{p_*M}{2}
\,\middle|\,\text{其余边},a,b\right)
\le e^{-p_*M/8}.
$$

方格的内端点也不交，所以 $|A_D|\ge\sum_jX_j$。先平均其余边，再平均真实源对，得到

$$
\boxed{\mathbb Q_H(|A_D|<c_1r^2)\le e^{-c_2r^2}.}
\tag{CB8}
$$

该结论对每个固定 $(a,b)$ 已统一成立，因此在任何非负原源混合下仍成立。源权重没有被均匀端点或猜测幂律替换。

## 3. 实际多点相关的上下界

### 有限能量给指数面积的逆因子下界

令 $m_*:=\tanh(6\beta_c)<1$。对于任意 $A\subseteq D$，在格点的两个二分颜色中选出至少包含 $|A|/2$ 个 $A$ 顶点的颜色，记为 $I$。$I$ 中没有相邻点。条件于其余自旋，$I$ 上的自旋相互独立，各条件均值的绝对值至多 $m_*$。于是

$$
0<G_D(A)=\left\langle\prod_{x\in A}\sigma_x\right\rangle_D
\le m_*^{|I|}\le m_*^{|A|/2}
\quad(A\text{ 为偶集}).
\tag{CB9}
$$

严格正性也由下一段的保留边网络直接得到。CB8–CB9 给

$$
\mathbb Q_H\left(\log\frac1{G_D(A_D)}<c_3r^2\right)
\le e^{-c_2r^2}.
\tag{CB10}
$$

### 边界 spanning tree 和 T-join 给逐记录上界

完整立方盒的内边界图连通，顶点数为 $O(r^2)$。选它的一棵 spanning tree，再把至多两个盒内原源分别以长度 $O(r)$ 的格点路径接到边界。由此得到一个包含 $A_D$ 的连通图，至多使用 $C_0r^2$ 条盒内边；取其 spanning tree。

在这棵树上，令一条边属于 $\Gamma$ 当且仅当删去该边后某一侧含奇数个 $A_D$ 顶点。因为 $|A_D|$ 偶数，这一定义不依赖选哪一侧；逐顶点检查给 $\partial\Gamma=A_D$。因此

$$
|\Gamma|\le C_0r^2,
\qquad
G_D(A_D)\ge\prod_{e\in\Gamma}G_D(e)
\ge t^{|\Gamma|}\ge t^{C_0r^2}.
\tag{CB11}
$$

第一不等式使用 GKS 对边自旋单项式的乘积，最后使用保留的单边相关至少为 $t$。这也证明每个可出现 $A_D$ 的内分配函数均为正。重复物理标记只减少所需接入点。

故存在 $C_1<\infty$ 使逐记录都有

$$
\boxed{0\le\log\frac1{G_D(A_D)}\le C_1r^2.}
\tag{CB12}
$$

CB10–CB12 证明 CB1。对充分大的 $r$，在 CB10 的高概率事件上积分，再使用 CB12，得到 CB2；同样有

$$
c r^2\le\mathbb E\log\frac1{G_D(A_D)}\le Cr^2.
\tag{CB13}
$$

这些证明只用固定正有限耦合及完整立方格局部结构；它们尤其适用于题面指定的 $\beta_c$，没有引入任何临界指数。

## 4. 消去内源因子后的外部测度，实际仍有指数面积总质量

对固定标记，合法外部记录满足 $(\partial\xi)\cap(H\setminus D)=S_{ab}\cap(H\setminus D)$。由 CB4 求和盒内奇边，原外部边缘为

$$
\mathcal Q_D(a,b,\xi)
=\frac{w_aw_b\,t^{|\xi|}Z_D^0G_D(A_D)}{V_HZ_H^0}.
\tag{CB14}
$$

例如一个条件驻留上界若含 $G_D(A_D)^{-1}$，与 CB14 相乘时这个因子确实消去。但是得到的是下列未归一化正测度：

$$
\widehat{\mathcal Q}_D(a,b,\xi)
=\frac{w_aw_b\,t^{|\xi|}Z_D^0}{V_HZ_H^0}
=\frac{\mathcal Q_D(a,b,\xi)}{G_D(A_D)}.
\tag{CB15}
$$

其总质量恰为

$$
\boxed{
\|\widehat{\mathcal Q}_D\|
=\frac{Z_D^0}{V_HZ_H^0}
\sum_{a,b}\sum_{\xi\text{ 合法}}w_aw_b t^{|\xi|}
=\mathbb E_{\mathbb Q_H}\frac1{G_D(A_D)}
\in[e^{cr^2},e^{Cr^2}].
}
\tag{CB16}
$$

这是实际原源平均成本的精确计算，不是把逐记录最坏值拿来代替均值。因而，先消去 $G_D(A_D)$，再把剩余外部总权重上界为尺度一致常数或任意固定次多项式，均在本模型中失败。

CB16 不排除某个**保留多点分子**的完整比值有良好平均。原 switching 比值中的分子可能与分母共同衰减；本文没有把它拆开后出现的大上界认作真实碰撞概率。重新归一化 $\widehat{\mathcal Q}_D$ 也会改变原法则，不能无成本替换 $\mathcal Q_D$。

与上一批的区别很具体：NE11 只揭示 first-target 奇边 prefix，剩余图上仍仅有当前端点与原终点这两个源，所付逆因子是 $G_H(u,b)/G_{D_\gamma}(u,b)$。CB16 则完整揭示一个空间盒的外部，制造面积数目的实际内源。CB16 不反驳 NE11，也不允许把二者的分母互换。

## 5. 保留全部端口的原碰撞剥离界

抽两条独立的原记录，令 $C_1,C_2$ 为各自 marked 奇边分量。沿用本单元记号

$$
\mathcal I=\{C_1\cap C_2\ne\varnothing\},\quad
E=\{a\leftrightarrow c\text{ 于 }n_1+n_2\},\quad
\theta_R=\mathbb P(\mathcal I),\quad
B_R/3\le\theta_R\le B_R/2,\quad\mathbb P(E)=B_R/2.
\tag{CB17}
$$

对第一条记录的完整外部揭示，定义**全部可能附件顶点**

$$
T_D=(\{a,b\}\cap D)\cup
\{x\in D:\text{存在与 }x\text{ 相接的跨界奇边}\}.
\tag{CB18}
$$

这包括未标记外部奇边分量的端口。总有 $A_D\subseteq T_D$；两条或更多跨界奇边接在同一顶点时，该顶点可以在 $T_D$ 中却不在 $A_D$ 中。原 $C_1\cap D$ 的每个连通片都接触 $T_D$，因为它或者接到盒外，或者包含一个盒内物理标记。

设 $J_D$ 是只依赖第一记录的标记和已揭示外部的事件，并且在它上确实有
$T_D\subseteq\{u,v\}$、$A_D=\{u,v\}$。则 $C_1\cap D$ 被包含于 CB6 的原 $uv$ marked 分量。任取 $W\subseteq D\cap B_\infty(z,r)$，另一独立原记录的占据概率写为 $q_R(x)=\mathbb P(x\in C_2)$。标准 switching 单点上比较给精确保留核的上界

$$
\boxed{
\mathbb P(J_D,\ C_1\cap C_2\cap W\ne\varnothing)
\le\mathbb E\left[
\mathbf1_{J_D}\sum_{x\in W}q_R(x)
\frac{G_D(u,x)G_D(x,v)}{G_D(u,v)}\right].
}
\tag{CB19}
$$

证明是先条件于第一外部记录，使用真实 CB6，再对第二条独立记录取其原占据边缘，最后对交点作并集界。没有在读取两条记录后把随机中心当成独立候选。

在原三维临界剖面下，已有 $q_R(x)\le C_fs_R$，$s_R=\chi_R/R^3$。NE23 的直接红外求和给

$$
\mathbb P(J_D,\ C_1\cap C_2\cap W\ne\varnothing)
\le C_fs_R(r+1)\mathbb E\left[\frac{\mathbf1_{J_D}}{G_D(u,v)}\right].
\tag{CB20}
$$

若该外部事件保留了一条长度至多 $k$ 的 $u$–$v$ 内路径，右端进一步不超过
$C_fs_Rt^{-k}(r+1)\mathbb P(J_D)$。若 $A_D=\varnothing$，则必须保留所有 $T_D$，相应上界为

$$
\mathbb E\left[\mathbf1_{J_D}\sum_{y\in T_D}\sum_{x\in W}
q_R(x)G_D(x,y)^2\right]
\le C_fs_R(r+1)\mathbb E[\mathbf1_{J_D}|T_D|].
\tag{CB21}
$$

两个式子均仅通过添加无源电流取得占据**上比较**，最终事件仍是原两簇交叠。

对一族预先规定的盒，各自事件 $J_j$ 均满足上面的外部可测性时，可直接求和，即使盒之间重叠也无需独立。若两侧的这类预算总和为 $\mathcal C_R$，则原碰撞条件下，存在 native 交叠且所有 native 交点避开这些已激活片段的概率至少

$$
\frac23-C_f\frac{s_R}{B_R}\mathcal C_R.
\tag{CB22}
$$

这里的 $\mathcal C_R$ 使用 CB20–CB21 中的真实期望成本；短两端口的确定半径、路径长度成本是 $\sum_jt^{-k_j}(r_j+1)\mathbb P(J_j)$。本单元已知 $s_R/B_R\to0$，因而 $\mathcal C_R=o(B_R/s_R)$ 可直接支付。

但完整外部揭示下，$|A_D|\le2$ 本身已由 CB8 上界为 $e^{-cr^2}$，对大盒可能极罕见。不能只看到 marked 轨迹的两个端口便使用 CB19，遗漏其余边界奇源；也不能据 CB22 宣称这些片段覆盖了大部分原碰撞。本文不增加一个未支付的全窗口覆盖前提来声称端口分离已完成。

## 6. 原碰撞条件下的统一小盒后果

CB8 还能给一个无需碰撞捕获假设的实际条件结论。取原外窗半径 $L_R=\lceil R^3\rceil$，并考虑所有整数中心 $z\in\Lambda_{L_R}$。对两条原电流各自的半径

$$
r_R=\lceil K\sqrt{\log(R+2)}\rceil
$$

完整小盒诱导源集，用并集界得

$$
\mathbb P\left(\exists i\in\{1,2\},\ z\in\Lambda_{L_R}:
|A_{i,\Lambda_{r_R}(z)}|<cr_R^2\right)
\le C R^9 e^{-c_2r_R^2}.
\tag{CB23}
$$

由已有 $B_R\gg R^{-2}$，选择固定 $K$ 使 $c_2K^2>12$，将 CB23 除以 $\mathbb P(E)=B_R/2$，得到条件于原物理碰撞时，上述坏事件概率趋零。因此，以 $1-o(1)$ 的原碰撞条件概率，**两条电流的每一个这些完整外部揭示都具有至少 $c\log R$ 个内奇源**，并有相应的面积阶逆相关成本。

[native-window.md](native-window.md) 另外已给完整 marked 联合分量离开 $\Lambda_{L_R}$ 的概率 $O_f(R^{-2})=o(B_R)$，故这两个结论可在原碰撞条件下同时成立。这里讨论的是原完整奇边法则；没有把 marked-support 的 TV 结论扩张成整个无穷背景奇边图的 TV 结论。

这个结论也明确显示限制：CB23 计数的是**全部内奇源**，其中大量可能来自未标记背景分量。它没有证明 marked 端口之间的宏观分离，不能直接转成原碰撞下界。它排除的是把这些完整外部记录普遍当作有限个 marked 端口的免费粗粒化。

## 7. 极限次序、来源与仍缺的估计

所有分配函数恒等式先在有限自由 $H$ 上证明。CB8–CB13 对外盒及物理源位置统一。固定 $R,r,D$ 后，$A_D$ 只依赖有限条跨界边和原标记；CB12 又给固定 $r$ 的有限一致上界，所以原自由外盒极限保留概率、对数及逆相关期望。CB16 的无穷体积版本由这个期望定义，不引入无穷外部奇边的形式分配函数。随后才让研究尺度及 $r_R$ 增长。

本批读取与采用的边界如下。

- 原高温奇边法则及 switching：Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，§3.1–3.2、(A.10)。前批已核对其有限图及 repeated-mark 范围；本稿 CB7–CB16 的面积成本由上述有限权重直接证明，不引作该论文的现成定理。
- 本单元 [native-entrance.md](native-entrance.md) NE13–NE16、NE22–NE29：真实删边续接与短端口驻留上界。沿用其中已支付的核和源法则；没有重新证明旧 first-target 逆矩。
- 本单元 [native-response.md](native-response.md) NR3、NR7–NR8，[pin-evolution.md](pin-evolution.md) PE1–PE12，以及 [native-window.md](native-window.md)：原三配对比较、全空间占据、$B_R/s_R\to\infty$、$B_R\gg R^{-2}$ 和原完整 marked 记录局部化。这些是 CB17–CB23 的既有输入。
- 本批另外按需读取 Phase 1 [native-coulomb-geometry.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-3/work/native-coulomb-geometry.md) 及 [occupied-energy-and-native-prediction-interface.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/occupied-energy-and-native-prediction-interface.md) 的容量/原 native 接口部分，以判断是否已有可导入的容量下分位。其关键实际几何量仍未支付，本稿不以这些阅读替代新的容量下界，也没有采用额外幂律分支作为当前原模型的已知事实。

当前可靠桥梁是 CB19–CB22 的原碰撞剥离上界；当前可靠阻碍是 CB16 的**真实平均**面积成本。要向原宏观相互作用下界推进，需要在保留多点分子、所有未标记分量与源权重的条件下估计完整比值，或采用只揭示所需部分边的探索避免制造整片边界奇源。单独消去多点内归一化不能支付这一任务。正 Binder floor 和原题完整联合命题仍未完成。
