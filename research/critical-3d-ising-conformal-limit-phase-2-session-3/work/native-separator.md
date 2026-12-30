# 原始奇边簇的分隔面预算与碰撞条件下的二维覆盖下界

日期：2026-10-29（UTC）。第四探索批基线：`51f508d6adac2c2e2b56461c02457646da5acf4b`。本稿只新增本文件。状态：作者解析推导；未声称独立复核、文献首创或已解原题。

## 结果与新增部分

本稿利用原 marked 奇边分量的**连通性**，将上一批逐顶点的体积预算改为分隔面预算。保持原三维临界自由态、实际源对权重及全部未标记奇边分量，对任意中心和任意格点半径有

$$
\boxed{\mathbb P(C_R\cap B_\infty(z,r)\ne\varnothing)
\le \min\{1,C_fs_R(r+1)^2\},\qquad s_R=\chi_R/R^3.}
\tag{NS1}
$$

中心可以由另一条独立原记录任意选择。因而，一侧记录自适应选择的球族，接触成本由 $\sum(r_j+1)^2$ 控制，替代原来的 $\sum(r_j+1)^3$。其真实原碰撞条件下的相对成本至多

$$
C_f\frac{s_R}{B_R}\,\mathbb E\sum_j(r_j+1)^2
\le C_f\rho_R\,\mathbb E\sum_j(r_j+1)^2,
\qquad \rho_R\to0.
\tag{NS2}
$$

这还给出碰撞条件下两条 native marked 分量的离散二维 Hausdorff content 下分位，以及任意真实交点在读取第一条记录后的球概率上界。特别地，令

$$
L_R=\sqrt{B_R/s_R}\longrightarrow\infty,
\qquad r_R=\left\lfloor\frac{L_R}{\log(2+L_R)}\right\rfloor.
\tag{NS3}
$$

在原物理碰撞条件下，概率至少 $2/3-o(1)$ 存在 native 直接交叠，且**所有 native 交点**都远离全部四个源标记至少 $r_R$。这里 $r_R\to\infty$ 且 $r_R=o(R)$；没有获得固定物理距离。

单点 switching 占据界、三配对比较以及 $B_R/s_R\to\infty$ 均是已有输入。旧稿 [R3] 已在不同的固定端点 backbone 实验中使用边界顶点计数。新增的是下面完整原源法则中的分隔集合定理、任意单记录自适应覆盖的相对预算、碰撞条件下的二维 content 与空间反集中结论。它们不证明正 Binder 振幅。

## 1. 实验、记号和已有输入

先取有限自由零场铁磁最近邻图 $H$，源 $w\ge0$，并令

$$
V_H=\Big\langle\Big(\sum_xw_x\sigma_x\Big)^2\Big\rangle_H,
\quad F_H(u)=\sum_xw_xG_H(x,u),
\quad \nu_H(a,b)=\frac{w_aw_bG_H(a,b)}{V_H}.
\tag{NS4}
$$

一次原记录 $\mathcal R$ 先抽 $(a,b)\sim\nu_H$，再抽一条源为 $a\triangle b$ 的原电流 $n$。令 $C$ 为其完整奇边图中包含物理标记 $a$ 的分量。若 $a\ne b$，奇边图的每个分量含偶数个奇度顶点，因此 $b\in C$；若 $a=b$，保留同一个 marked 分量，包括没有奇边邻接时的 singleton。故在所有情形中 $C$ 连通并包含两个物理标记。

这里可以把 $\mathcal R$ 定义为源对和全部电流计数，也可以只保留源对与整个奇边图。所有未标记奇边分量都按原法则存在。选出 $C$ 不表示把其他分量从原实验中删除。

独立抽两条记录，定义

$$
A=\{C_1\cap C_2\ne\varnothing\},\qquad
E=\{a\leftrightarrow c\text{ 于 }n_1+n_2\},\qquad
\theta_H=\mathbb P(A),\quad \delta_H=\mathbb P(E)=B_H/2.
\tag{NS5}
$$

[R1] 的完整三配对收缩给

$$
A\subseteq E,\qquad B_H/3\le\theta_H\le B_H/2.
\tag{NS6}
$$

标准 switching 的单点式 [P1, (A.10)]，仅通过增强簇提供一个上比较，给

$$
q_H(u):=\mathbb P(u\in C)\le a_H(u):=F_H(u)^2/V_H.
\tag{NS7}
$$

之后的事件一直是原 $C_1,C_2$ 和原 $E$，没有向下界实验添加无源电流。

回到指定临界无限体积自由态，取固定非零非负 $f\in C_c^\infty(\mathbb R^3)$，$f_R(x)=f(x/R)$，$V_R=\langle(\sum_xf_R(x)\sigma_x)^2\rangle$，以 $w_R=f_R/\sqrt{V_R}$ 作方差归一化。源对法则不受这个整体乘子影响。已有 [source-separation.md](source-separation.md)、[native-response.md](native-response.md) NR6–NR8 和 [pin-evolution.md](pin-evolution.md) 给

$$
\begin{gathered}
V_R\asymp_fR^3\chi_R,\qquad \sup_uF_R(u)\le C_f\chi_R,
\qquad q_R(u)\le C_fs_R,\\
cR\le\chi_R\le CR^2,\qquad
0<B_R\le2,\qquad
B_R\ge c_f s_R/\rho_R,\quad \rho_R\to0.
\end{gathered}
\tag{NS8}
$$

这里 $F_R$ 使用未归一化的 $f_R$。$\rho_R=m_c(H_R)^2$，$H_R=W_R\|w_R\|_\infty$，$W_R=\sum_xw_R(x)$。不假设磁化指数。Simon 的临界两点下界 [P2, (1.7)] 在三维求和给 $\chi_R\ge cR$；本稿不使用把条件性 $\eta\le1/2$ 换成逐点幂律的步骤。

源对的一个边缘满足另一个直接后果：

$$
\pi_R(x):=\sum_y\nu_R(x,y)
=\frac{f_R(x)F_R(x)}{V_R}\le\frac{C_f}{R^3}.
\tag{NS9}
$$

此界对所有格点成立，支撑外等于零。先固定 $R$ 取外盒极限，使用 [native-window.md](native-window.md) 的原记录构造；再令 $R\to\infty$。以下有限图论证也可直接用于满足 $V_{R,H}\ge V_R/2$ 的自由外盒，因为 GKS 给 $F_{R,H}\le F_R$，上述上界只改变常数。

## 2. 有限图的精确分隔集合估计

对 $D\subseteq H$，令

$$
\partial_{\mathrm{in}}^H D
=\{u\in D:\text{有一条图边从 }u\text{ 连到 }H\setminus D\}.
$$

**分隔集合引理。** 对任意确定的 $D$，

$$
\boxed{
\mathbb P(C\cap D\ne\varnothing)
\le \nu_H(D\times D)+\sum_{u\in\partial_{\mathrm{in}}^H D}q_H(u)
\le \nu_H(D\times D)+\sum_{u\in\partial_{\mathrm{in}}^H D}a_H(u).
}
\tag{NS10}
$$

证明：若 $C$ 既与 $D$ 相交又含 $D$ 外顶点，则其一条连接路径命中 $\partial_{\mathrm{in}}^H D$。若它命中 $D$ 而不命中该边界，则整个 $C\subseteq D$，从而两个物理标记都在 $D$。对这两类事件作并集界，再用 NS7。这个包含关系处理了重复源、$C$ 的闭环、marked singleton 和不规则的 $D$。它不需要随机电流的集合单调性。证毕。

特别地，NS10 的源项是 $\nu_H(D\times D)$，可以比单端点项 $\pi_H(D)$ 更小。对任意待覆盖集合 $S$，还可优化外包集合：

$$
\mathfrak s_H(S)=\inf_{D\supseteq S}
\left\{\nu_H(D\times D)+
\sum_{u\in\partial_{\mathrm{in}}^H D}a_H(u)\right\},
\qquad
\mathbb P(C\cap S\ne\varnothing)\le\min\{1,\mathfrak s_H(S)\}.
\tag{NS11}
$$

这是由实际源权重与两点函数确定的**命中上界成本**；没有把它称作 G-capacity 或声称其提供命中下界。给定第一条记录后，可依该记录选择 $S,D$ 并对 NS10–NS11 取条件期望，因为第二条记录的边缘法则仍是原法则。不能依据第二条记录选择分隔集合后再使用这个独立性步骤。

更明确地，若 $S_i=S_i(\mathcal R_i,U)$，其中 $U$ 独立于两条记录，则在同一个有限图的实际源法则下有

$$
\begin{gathered}
\mathbb P(C_j\cap S_i\ne\varnothing)\le\mathbb E\mathfrak s_H(S_i),\quad i\ne j,\\
\mathbb P\big(A,\ (C_1\cap C_2)\cap(S_1\cup S_2)=\varnothing\big)
\ge\theta_H-\mathbb E[\mathfrak s_H(S_1)+\mathfrak s_H(S_2)].
\end{gathered}
\tag{NS11b}
$$

原碰撞条件下，后一式的下界为 $2/3-2\mathbb E[\mathfrak s_H(S_1)+\mathfrak s_H(S_2)]/B_H$。这里的源项与边界权重都保留其精确有限图值；下一节才代入临界空间上界。

## 3. 三维临界原法则的球界

令 $D=B_\infty(z,r)\cap\mathbb Z^3$，$r\ge0$，整数取整只改变固定常数。若 $r\le R$，则 NS8–NS10 给

$$
\begin{aligned}
\mathbb P(C_R\cap D\ne\varnothing)
&\le \pi_R(D)+C_fs_R|\partial_{\mathrm{in}}D|\\
&\le C_f\frac{(r+1)^3}{R^3}+C_fs_R(r+1)^2\\
&\le C_fs_R(r+1)^2.
\end{aligned}
\tag{NS12}
$$

最后一步用 $(r+1)/\chi_R\le C$，正是实际三维临界下界 $\chi_R\ge cR$ 的作用。若 $r>R$，则 $s_R(r+1)^2\ge\chi_R/R\ge c$，把常数加大后概率上界 1 已推出同式。因而得到开头的 NS1，统一于中心、半径和所有充分大的实尺度 $R$。

如果需要保存源项的较细形状，NS10 仍给

$$
\nu_R(D\times D)\le
\frac{C_f(r+1)^3\chi_{\lceil2r+2\rceil}}{R^3\chi_R}.
\tag{NS13}
$$

NS1 不依赖额外的小尺度 susceptibility 比较；它只用 NS9 吸收源项。这个处理避免了遗漏“整条 marked 分量留在球内”的事件。

## 4. 任意单记录自适应覆盖的表面预算

对 $S\subseteq\mathbb Z^3$ 定义带格点截止的二维 Hausdorff content

$$
\mathcal H_2(S)=
\inf\left\{\sum_{j=1}^m(r_j+1)^2:
S\subseteq\bigcup_{j=1}^mB_\infty(z_j,r_j),
\ z_j\in\mathbb Z^3,\ r_j\in\mathbb Z_{\ge0}\right\}.
\tag{NS14}
$$

空集的值为零；没有有限覆盖时为 $+\infty$。它是格点覆盖内容，不是连续极限的 Hausdorff 维数。单点覆盖给 $\mathcal H_2(S)\le|S|$；若 $S$ 位于半径 $r$ 的一个球内，则 $\mathcal H_2(S)\le(r+1)^2$。候选球族可数，故对随机有限集合可用可测的最优或近最优覆盖。也可以始终保留显式球族而不取下确界。

对确定 $S$，对一个覆盖应用 NS1 并求和，随后取下确界，得

$$
\boxed{\mathbb P(C_R\cap S\ne\varnothing)
\le\min\{1,C_fs_R\mathcal H_2(S)\}.}
\tag{NS15}
$$

现在令 $U$ 是独立随机种子，每侧选 $S_i=S_i(\mathcal R_i,U)$。允许完整读取本侧原记录，包括未标记分量；不读取对侧记录。设

$$
\mathcal M_R=\mathbb E[\mathcal H_2(S_1)+\mathcal H_2(S_2)].
$$

条件于 $\mathcal R_i,U$ 后使用 NS15，即得

$$
\mathbb P(C_j\cap S_i\ne\varnothing)
\le C_fs_R\mathbb E\mathcal H_2(S_i),\qquad i\ne j.
\tag{NS16}
$$

令 $I=C_1\cap C_2$，并定义保留事件

$$
A^{\mathrm{out}}_S=A\cap\{I\cap(S_1\cup S_2)=\varnothing\}.
$$

此事件要求所有真实 native 交点都在候选区域之外。若 $A$ 成立而 $A^{\mathrm{out}}_S$ 不成立，则 $C_2$ 命中 $S_1$ 或 $C_1$ 命中 $S_2$。因此

$$
\begin{gathered}
0\le\theta_R-\mathbb P(A^{\mathrm{out}}_S)
\le C_fs_R\mathcal M_R,\\
\boxed{\mathbb P(A^{\mathrm{out}}_S\mid A)
\ge1-C_f\frac{s_R}{B_R}\mathcal M_R,
\qquad
\mathbb P(A^{\mathrm{out}}_S\mid E)
\ge\frac23-C_f\frac{s_R}{B_R}\mathcal M_R.}
\end{gathered}
\tag{NS17}
$$

NS8 允许把右端误差上界为 $C_f\rho_R\mathcal M_R$。全程没有更改图或簇；仅排除接触见证落入指定区域的事件。尤其，$\mathcal M_R=o(B_R/s_R)$ 或较强的 $\rho_R\mathcal M_R\to0$ 排除了这些区域承担原碰撞的固定比例。

### 路径管道和首命中查询

若 $\gamma$ 是某侧记录选出的最近邻路径，边长为 $\ell$，则它的半径 $r$ 邻域可由至多 $C(\ell/(r+1)+1)$ 个半径 $C(r+1)$ 的球覆盖：沿路径每隔至多 $r+1$ 步取一个中心即可。故

$$
\mathcal H_2\big(\{x:d_\infty(x,\gamma)\le r\}\big)
\le C\big[\ell(r+1)+(r+1)^2\big].
\tag{NS18}
$$

任意 $k$ 个连通有限网络总边数为 $N$，对每个网络作长度至多两倍边数的遍历，同样得到其半径 $r$ 邻域的成本至多
$C[N(r+1)+k(r+1)^2]$。网络与半径都可以自适应依赖本侧记录。与体积预算相比，厚度成本减少一个 $r$ 因子。这给出明确的有限复杂度限制：若两侧候选网络的这个期望成本为 $o(B_R/s_R)$，其整个管道也只能承担 $o(B_R)$ 的 native 接触。

若查询策略只得到“第二簇是否命中当前球”的是/否反馈，并在首次是时停止，则沿全否定分支展开得到只依赖第一记录和种子的球族。策略成功事件正是第二簇命中该球族。因此相同表面预算适用；预算必须计算全否定分支上的总 $(r_j+1)^2$，不能未经证明换成提前停止后的平均查询成本。查询若还暴露第二侧源、边或其他信息，则不属于此情形。

## 5. 碰撞条件下的实际几何后果

### 5.1 两条 native 分量的二维 content 下分位

给定 $\mathcal R_1$，$p(\mathcal R_1)=\mathbb P(A\mid\mathcal R_1)$ 是第二原簇命中 $C_1$ 的概率。NS15 给

$$
p(\mathcal R_1)\le\min\{1,C_fs_R\mathcal H_2(C_1)\}.
$$

因此对任意 $u\ge0$，

$$
\begin{aligned}
\mathbb P(\mathcal H_2(C_1)\le u\mid A)
&=\frac{\mathbb E[\mathbf1_{\{\mathcal H_2(C_1)\le u\}}p(\mathcal R_1)]}{\theta_R}
\le C_f\frac{s_Ru}{B_R},\\
\boxed{\mathbb P\big(\min_i\mathcal H_2(C_i)\le u\mid A\big)
\le\min\{1,C_fs_Ru/B_R\}.}
\end{aligned}
\tag{NS19}
$$

例如取 $u=\varepsilon B_R/s_R$，在 native 碰撞条件下两条分量同时具有至少该二维 content 的概率为 $1-O_f(\varepsilon)$。在原物理碰撞条件下，存在直接 native 交叠且两条分量同时具有该 content 的概率至少 $2/3-O_f(\varepsilon)$。此量级至少为 $c_f/\rho_R\to\infty$。

NS19 是完整原法则的条件分位，不是只在某个特制奇偶纤维中的例子。它也不声称未条件化时具有尺度一致正概率；消去条件最多由这里得到一个与 $B_R$ 成比例的概率。

### 5.2 任意交点选择的球概率与粗粒熵

在 $A$ 上，任选一个真实交点 $Z\in C_1\cap C_2$，选择规则允许读两条记录并用独立种子。对于仅依赖第一条记录及该种子的中心 $z$，NS1 给

$$
\boxed{\mathbb P(\|Z-z\|_\infty\le r\mid A)
\le\min\{1,C_f(s_R/B_R)(r+1)^2\}.}
\tag{NS20}
$$

理由是事件 $\{Z\in B(z,r),A\}$ 包含于第二簇命中这个第一记录可测球的事件。这个结论对任意真实交点选择一致，并不假定交点按某个简单边缘分布采样。

还可以条件于第一条完整记录：对 $p(\mathcal R_1)>0$，任意确定球满足

$$
\mathbb P(Z\in B(z,r)\mid\mathcal R_1,A)
\le C_fs_R(r+1)^2/p(\mathcal R_1).
\tag{NS21}
$$

如使用随机种子，把它加入条件；$p$ 不变。令 $[Z]_\ell$ 是边长 $\ell\ge1$ 的固定格点立方划分中的格子标签。每格包含于半径 $\ell$ 的球中，对 NS21 用最大原子熵界并平均，得到

$$
\boxed{
\mathsf H([Z]_\ell\mid\mathcal R_1,A)
\ge \log\frac{\theta_R}{C_fs_R(\ell+1)^2}
+D\!\left(\mathcal L(\mathcal R_1\mid A)\,\middle\|\,\mathcal L(\mathcal R_1)\right).
}
\tag{NS22}
$$

采用自然对数；熵可为 $+\infty$。证明中的等式是
$\mathbb E[\log p(\mathcal R_1)\mid A]=\log\theta_R+D(\mathcal L(\mathcal R_1\mid A)\|\mathcal L(\mathcal R_1))$。上一批相同方法的粗粒格子成本是 $\ell^3$，这里由真实连通性降为 $\ell^2$。NS21 的随机分母不能去掉后误称逐记录统一 Frostman 常数；NS20 和 NS22 才是已支付的原源平均结论。

### 5.3 四个源标记的更大邻域均可剥离

令 $S_1=B(a,r)\cup B(b,r)$、$S_2=B(c,r)\cup B(d,r)$，则 $\mathcal M_R\le4(r+1)^2$。NS17 给

$$
\boxed{
\mathbb P\!\left(A,\ \min_{u\in C_1\cap C_2}\min_{x\in\{a,b,c,d\}}
\|u-x\|_\infty>r\ \middle|\ E\right)
\ge\frac23-C_f\frac{s_R}{B_R}(r+1)^2.
}
\tag{NS23}
$$

在公式左侧 $A$ 保证交点集非空。两对标记重复时仍成立。由 NS8，$L_R$ 在 NS3 中趋于无穷，而且
$L_R^2=B_RR^3/\chi_R\le C_fR^2$。故 NS3 的半径满足 $r_R\to\infty$、$r_R=o(R)$，NS23 的误差为 $O_f(\log(2+L_R)^{-2})$。条件于 $A$ 时，相同“所有交点均在四球外”的概率为 $1-O_f(\log(2+L_R)^{-2})$。

一个只使用已知磁化控制量的选择是

$$
\widetilde r_R=\left\lfloor\frac{\rho_R^{-1/2}}
{\log(2+\rho_R^{-1})}\right\rfloor.
\tag{NS24}
$$

由 $\rho_R\ge c_fs_R\ge c_fR^{-2}$，它同样趋于无穷且为 $o(R)$；NS23 的误差为 $O_f(\log(2+\rho_R^{-1})^{-2})$。这把原体积预算需要的 $\rho_Rr^3\to0$ 改进为 $\rho_Rr^2\to0$。每个保留交点通过各自原奇边分量连接到两个标记，位移至少是该半径；没有证明四条路径互不相交。

## 6. 推进边界与本批未闭合的尝试

这些结果没有支付实际源加权宏观相互作用下界。NS15 是命中**上界**，NS19 的大 content 已经条件于一个概率可能趋零的事件。大覆盖 content 本身不能反向推出独立原簇相遇。对于固定宏观半径 $r=\varepsilon R$，NS1 的表达式含 $s_Rr^2\asymp\varepsilon^2\chi_R/R$，现有估计并不使它相对 $B_R$ 小。因此 NS23 不升级成固定物理尺度的接触或正 $\liminf B_R$。

本批还检查了两条更强候选机制，并保留明确停止点。

1. 试图把表面计数再除以球内 susceptibility，需要“第一次进入后在内球有足够占据”的条件下界。原 backbone 的后续图已经删去探索过的边；GKS 给的是删边后相关不大于未删图相关。没有实际条件法则的反向占据下界，故不能把 $r^2$ 擅自改成电势容量的 $r$ 型成本。旧稿 [R3, §8] 已定位同类第一入口缺口，本稿没有宣称解决它。
2. Phase 1 [R4] 的正六阶分解已给 $\mathbb E_QJ^2\le C\delta^{3/2}$ 和四腿 Palm 的 $\mathbb E_{Q_4}J\le C\sqrt\delta$，其中 $J$ 是实际删簇方差损失。这些是不同明确法则下的已有高阶上界。结合现有源质量分位只得到仍可消失的下界，未获得将它们变成常数的三维几何控制；本稿没有把该六阶分解重新列为新结果。

要越过当前边界，仍需原法则上可累加的第一入口/驻留下界、实际 native 能量容量的正下分位及命中下比较，或其他能给宏观碰撞振幅的机制。单记录可测性也不可去掉；[native-response.md](native-response.md) 已用同一个实际临界模型中的“读两条记录后输出首个真实交点”说明，双记录选择的单点输出不服从独立候选预算。

## 7. 来源与读取范围

- **P1（公开原始文献）**：Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，§3.1–3.2 与 (A.10)。本批重新打开原文并核对 (A.10) 的 sourced-plus-vacuum 单点连接恒等式；这里只用它作原奇边分量占据的上比较。
- **P2（公开原始文献）**：Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，(1.6)–(1.7)。本批核对 Simon 临界逐点下界及其三维求和 $\chi_R\ge cR$；不采用有条件的指数存在结论作为逐点下界。
- **R1（Phase 1 作者推导）**：[native-pairing.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-2/msg/native-pairing.md)，blob `9686faa3fef15cace6315cd5a62e7932700eb72d`。前批已完整读取，保留三配对、实际源平均和重复标记范围，不重做例行复核。
- **R2（本单元既有推导）**：[native-response.md](native-response.md) NR4、NR7–NR8，以及 [pin-evolution.md](pin-evolution.md) PE1–PE12。本批按依赖读取：全空间占据上界、真实源边缘、$B_R/s_R\to\infty$。NS9 是直接收缩，NS10 之后为本稿证明。
- **R3（Phase 1 作者推导）**：[local-odd-field-projection.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-odd-field-projection.md)，blob `c5d0f8687bf57752aaaa1f0708692681b2b59573`，本批完整读取，特别使用 §8 判别旧有边界计数及其第一入口缺口的范围。本稿没有调用该文的 IIC 振幅定理。
- **R4（Phase 1 作者推导）**：[ghost-critical-geometry.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md)，本批完整读取；六阶分解仅用于说明探索停止点，未用作 NS1–NS24 的证明输入。

本稿没有新数值外推或有限图计算。核心证明是连通分量的确定性分隔关系、已有原源占据估计和完整源平均后的概率收缩。
