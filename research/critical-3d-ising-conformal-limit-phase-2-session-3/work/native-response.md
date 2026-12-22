# 原始奇边接触的自适应候选预算与条件熵下界

日期：2026-10-29（UTC）。第三探索批基线：`39a4810d2c907ef780a912477bb43278d53adcad`。本稿只增加本文件；不修改既有稿。状态：作者解析推导，未声称独立复核或文献首创。

## 结果与来源边界

本稿证明一个发生在**真实源平均法则**中的限制：即使完整看过第一条原始源记录，依它自适应挑选的候选接触顶点集，只要预算低于下文的 $B_R/s_R$ 量级，就不能承担原始碰撞的固定比例。删去这种两侧候选集合之后，两个原始 marked 奇边簇的直接交叠仍保留其自身的 $1-o(1)$ 质量，并至少占原始碰撞条件概率的 $2/3-o(1)$。

还得到接触位置本身的结论。任意选出的真实奇边交点，在揭示第一条完整源记录并条件于交叠之后，其 Shannon 条件熵至少为

$$
\log\frac{B_R}{C_fs_R}\ge\log\frac{c_f}{\rho_R}\longrightarrow\infty.
$$

这里 $s_R=\chi_R/R^3$，$\rho_R=m_c(H_R)^2\to0$，均沿用上一批的原模型量。对依赖两条记录的候选选择，给出与此匹配的 mutual-information 下界。因而不能把“最终只输出一个交点”误作“只使用一个独立候选点”。

这些结论没有证明 $\liminf B_R>0$，也没有把接触位置在格点层面的反集中升级为物理尺度上的分散。它们排除的是有明确可测性或信息预算的局部接触机制，不排除集体多尺度几何。

两个基础事实均已有来源。本稿采用 Phase 1 [R1] 的三配对定理
$B_R/3\le\theta_R\le B_R/2$，其中 $\theta_R$ 是两条**各自 marked 奇边分量直接相交**的原概率；采用标准 switching 的单点占据上界 [P1, (A.10)]。裸的均值或簇大小估计不是本稿的新发现，已有的 native mass、quantile 与 capacity 论证见 [R2–R3]。本稿的新增部分是任意单记录自适应集合的相对删去定理、接触点的条件熵及双记录选择的信息成本。

## 1. 原实验和已有的三配对比较

先取有限自由零场铁磁图 $H$，非零非负源 $w$，并记

$$
V_H=\left\langle\left(\sum_xw_x\sigma_x\right)^2\right\rangle_H,
\quad F_H(u)=\sum_xw_xG_H(x,u),
\quad \nu_H(a,b)=\frac{w_aw_bG_H(a,b)}{V_H}.
\tag{NR1}
$$

两次独立抽取 $(a,b)\sim\nu_H$ 和具有源 $a\triangle b$ 的原电流。令 $\mathcal R_i$ 为第 $i$ 次完整原记录，$\zeta_i$ 为其奇边图，$C_i$ 为 $\zeta_i$ 的 marked 分量。可令 $\mathcal R_i$ 保留整个电流；只保留源对和整个奇边图亦足够。本稿从来不以“无其他奇边分量”为条件。未标记奇边分量按原法则存在，只是 $C_i$ 的定义查询指定的 marked 分量。

重复位置仍是两个物理标记，只在边界集合中相消；若没有奇边邻接，仍保留 marked singleton。令

$$
A=\{C_1\cap C_2\ne\varnothing\},\quad
E=\{a\leftrightarrow c\text{ 于 }n_1+n_2\},\quad
\theta_H=\mathbb P(A),\quad
\delta_H=\mathbb P(E)=B_H/2.
\tag{NR2}
$$

直接奇边交叠给出原连接，所以 $A\subseteq E$。已有 [R1] 在每个确定总电流的三种正确加权配对上，以可逆路径换色证明至少三分之二的物理碰撞分配具有直接 marked 奇边交叠。对同一个非负 $w$ 的四个独立源标签求和，三个原始加权配对的收缩相等，故

$$
\boxed{\frac{B_H}{3}\le\theta_H\le\frac{B_H}{2},
\qquad\mathbb P(A\mid E)\ge\frac23.}
\tag{NR3}
$$

这是完整源平均后的比较，不是某个预先指定四源配对的逐纤维下界。[R1] 已处理重复源和无限体积的固定源次序；本单元 [native-window.md](native-window.md) 也已提供所需完整记录局部化。这里不重做这个已解决的比较。

## 2. 占据上界：有限图的精确量与临界全空间界

写 $q_H(u)=\mathbb P(u\in C_i)$。只为取得上界，给单条源电流加入一条独立无源电流；原奇边分量被包含在它的增强 marked 分量内。标准 switching 单点恒等式给

$$
\begin{aligned}
q_H(u)&\le\sum_{a,b}\nu_H(a,b)
\frac{G_H(a,u)G_H(u,b)}{G_H(a,b)}\\
&=\frac{F_H(u)^2}{V_H}=:a_H(u)\le1.
\end{aligned}
\tag{NR4}
$$

零相关源对用未归一化式处理；重复标记由同一 switching 恒等式处理。这一步没有用增强交叠代替 $A$ 或 $E$ 的下界。本文之后的所有接触事件仍属于 NR2 的两条原电流。

对任意顶点集 $S$，定义原二点数据给出的候选成本

$$
\mathfrak a_H(S)=\sum_{u\in S}a_H(u),\qquad
a_{*,H}=\sup_u a_H(u).
\tag{NR5}
$$

现在回到规定的三维临界无限体积自由态。沿用上一批的固定非零非负紧支光滑剖面，令 $f_R(x)=f(x/R)$，$V_R=\langle(\sum_xf_R(x)\sigma_x)^2\rangle$。整体缩放源不改变 $\nu_R,C_i,B_R$。记

$$
s_R=\frac{\chi_R}{R^3},\qquad
\chi_R=\sum_{\|z\|_\infty\le R}G(z),
\qquad F_R(u)=\sum_xf_R(x)G(x,u).
\tag{NR6}
$$

已有 SS12–SS13 给 $V_R\asymp_fR^3\chi_R$，以及源支撑附近的 $F_R(u)\le C_f\chi_R$。这里需要的是**整个格点空间**的一致版本，推导如下。

取固定 $C_0\ge1$ 使支撑包含在 $\Lambda_{C_0R}$。若 $u\in\Lambda_{2C_0R}$，则 $F_R(u)\le\|f\|_\infty\chi_{3C_0R}\le C_f\chi_R$，最后一步使用已证固定倍率的 susceptibility 比较。若 $u\notin\Lambda_{2C_0R}$，则每个源点 $x$ 与 $u$ 的距离至少 $C_0R$。MMS 和 [native-window.md](native-window.md) NW18 中的球和比较给

$$
G(u-x)\le g(\lfloor C_0R\rfloor)
\le C_f\frac{\chi_R}{R^3}.
$$

再用 $\sum_xf_R(x)\le C_fR^3$，同样得到 $F_R(u)\le C_f\chi_R$。取整只改变固定常数。因此

$$
\boxed{q_R(u)\le a_R(u)=F_R(u)^2/V_R\le C_fs_R
\quad\text{对所有 }u\in\mathbb Z^3.}
\tag{NR7}
$$

有限图 NR4 先于此全空间估计。可先固定 $R$ 取自由外盒极限，得到原无限记录法则再用 NR7；不假定有限外盒平移不变。若需要在足够大的有限自由盒上直接应用，GKS 给 $F_{R,H}\le F_R$，而上一批的方差捕获给 $V_{R,H}\ge V_R/2$，所以同样的上界只改变一个固定常数。

沿用 [pin-evolution.md](pin-evolution.md) 及 [relative-current-certificate.md](relative-current-certificate.md)，对实际方差归一化的源 $w_R=f_R/\sqrt{V_R}$，设

$$
W_R=\sum_xw_R(x),\quad H_R=W_R\|w_R\|_\infty,
\quad\rho_R=m_c(H_R)^2\to0.
$$

上一批已证明

$$
\boxed{B_R\ge c_f\frac{s_R}{\rho_R},\qquad
\frac{s_R}{B_R}\le C_f\rho_R\to0.}
\tag{NR8}
$$

本文不重新证明该磁压结论，也不假设磁化临界指数。$B_R$ 仍可能趋零。

## 3. 任意单记录候选集的精确预算

令 $U$ 是与两条源记录独立的随机种子。它可以同时供两侧使用。第 $i$ 侧选择一个随机顶点集

$$
S_i=S_i(\mathcal R_i,U).
\tag{NR9}
$$

允许先完整看过这一侧的原电流，再任意自适应选择 $S_i$；无需事先固定几何形状，也无需 $S_i\subseteq C_i$。唯一关键限制是它不读取另一侧的标记或电流。成本以未条件化的真实原源法则计算。

**有限图预算定理。** 对 $i\ne j$，

$$
\boxed{
\mathbb P(C_j\cap S_i\ne\varnothing)
\le\mathbb E\sum_{u\in S_i}q_H(u)
\le\mathbb E\mathfrak a_H(S_i).
}
\tag{NR10}
$$

证明：给定 $\mathcal R_i,U$ 后，另一条原记录仍有完整的未条件化边缘法则。对确定的 $S_i$ 用并集界，再求平均即可。没有在已经获知另一簇未命中的条件下套用无条件占据概率。

令

$$
A_S=\{(C_1\setminus S_1)\cap(C_2\setminus S_2)\ne\varnothing\}.
$$

这里仅从**接触证书中**去掉候选顶点；没有改变图、源、电流或外部法则。两个去掉顶点的集合不被宣称是新的自由电流簇。若 $A$ 成立但 $A_S$ 不成立，某个真实交点属于 $S_1$ 或 $S_2$。于是

$$
\boxed{
0\le\theta_H-\mathbb P(A_S)
\le\mathbb E\mathfrak a_H(S_1)+\mathbb E\mathfrak a_H(S_2).
}
\tag{NR11}
$$

与 NR3 合并即得

$$
\mathbb P(A_S)\ge\frac{B_H}{3}
-\mathbb E\mathfrak a_H(S_1)-\mathbb E\mathfrak a_H(S_2).
\tag{NR12}
$$

这些有限图结论不需要几何、临界性或小 Binder。

### 原临界源的相对删去定理

设 $m_R=\mathbb E(|S_1|+|S_2|)<\infty$。NR7–NR8、NR11 给

$$
\boxed{
0\le1-\frac{\mathbb P(A_S)}{\theta_R}
\le C_f\rho_Rm_R,
\qquad
\mathbb P(A_S\mid E)
\ge\frac23-C_f\rho_Rm_R.
}
\tag{NR13}
$$

故只要 $m_R\rho_R\to0$，就删去这些任意自适应候选点而保留 $1-o(1)$ 的直接奇边交叠，以及至少 $2/3-o(1)$ 的原碰撞条件质量。更精确的充分条件是
$[\mathbb E\mathfrak a_R(S_1)+\mathbb E\mathfrak a_R(S_2)]/B_R\to0$；cardinality 预算只是便于使用的全空间上界。

这不是用小概率固定奇偶纤维反驳均匀 gluing。它在每个充分大原尺度的**完整真实源平均**下成立，并且处理可随尺度增长的集合。

## 4. 具体排除的局部接触机制

### 4.1 端点周围四个增长球

取

$$
S_1=B_\infty(a,r_R)\cup B_\infty(b,r_R),\qquad
S_2=B_\infty(c,r_R)\cup B_\infty(d,r_R).
$$

它们分别只用本侧标记，且 $m_R\le4(2\lfloor r_R\rfloor+1)^3$。因此

$$
\mathbb P\left(
\exists u\in C_1\cap C_2:\min_{x\in\{a,b,c,d\}}\|u-x\|_\infty>r_R
\,\middle|\,E\right)
\ge\frac23-C_f(r_R+1)^3\rho_R.
\tag{NR14}
$$

例如 $r_R=\lfloor\rho_R^{-1/6}\rfloor$ 趋于无穷，右侧为 $2/3-O_f(\sqrt{\rho_R})$。由 $B_R\le2$ 和 NR8，$\rho_R\ge c_fs_R\ge c_fR^{-2}$；故这个选择满足 $r_R\le C_fR^{1/3}=o(R)$。它是真实的增长格点距离，不是已经证明了固定宏观距离。

交点可以通过各自原奇边簇连到四个标记，且这些路径都有至少 $r_R$ 的位移；没有声称四条路径互不相交。

### 4.2 任意一侧探索出的前缀或候选小块

对每侧，用任意由该侧记录决定的顺序探索原簇，保留前 $k_R$ 个不同顶点。即使顺序在选择前已经读取了这一侧的整个簇，也满足 $m_R\le2k_R$。只要 $k_R\rho_R\to0$，这些前缀的接触不能承担固定比例的原始碰撞；去掉前缀后 NR13 仍成立。

同样，允许在第一条记录中寻找最有利的 $k_R$ 个中心，再围绕它们放半径 $\ell_R$ 的格点球；只要两侧的总期望体积满足
$\rho_R\,\mathbb E[k_R(\ell_R+1)^3]\to0$，其接触贡献仍为 $o(B_R)$。这对任意选择规则一致，而不是对一张事先固定的网格成立。

### 4.3 只有“是否命中”反馈的先命中查询

还允许在完整读取第一条记录之后，依次询问“$u_j\in C_2$ 吗”，并在首次肯定回答时停止；此前只收到否定回答。若所有否定时至多查询 $k$ 个不同点，则把策略沿**全否定回答分支**展开，得到只依赖第一条记录和独立种子的确定候选集 $S^0$，$|S^0|\le k$。策略成功当且仅当 $C_2$ 命中 $S^0$。NR10 因而直接适用。

这个结论不把每步条件命中概率错误地上界为 $a_{*,R}$。它通过全否定分支把首次命中事件还原为独立候选集。若查询同时暴露第二簇的边、分支、源标记等其他信息，就不再属于这一情形，必须使用下一节的信息预算或另作分析。

## 5. 接触位置的条件熵必须发散

本节给出与算法无关的原几何结果。使用自然对数，Shannon 熵的单位为 nat。令 $Z$ 是任意规则在事件 $A$ 上选出的一个真实交点：

$$
Z\in C_1\cap C_2\quad\text{在 }A\text{ 上}.
$$

规则可以读取两条记录，也可以使用独立随机种子。以下甚至可在揭示全部种子后成立。定义
$p(r)=\mathbb P(A\mid\mathcal R_1=r)$，只在 $p(r)>0$ 的记录上讨论 $A$ 条件律。

给定第一条记录，第二条原记录仍独立。因为 $\{Z=u,A\}\subseteq\{u\in C_2\}$，

$$
\mathbb P(Z=u\mid\mathcal R_1=r,A)
\le\frac{q_H(u)}{p(r)}\le\frac{a_{*,H}}{p(r)}.
\tag{NR15}
$$

任何离散分布的熵至少为其最大原子概率的负对数；当该下界为负时，非负熵仍满足它。因此

$$
\begin{aligned}
\mathsf H(Z\mid\mathcal R_1,A)
&\ge\mathbb E[\log p(\mathcal R_1)\mid A]-\log a_{*,H}\\
&=\log\frac{\theta_H}{a_{*,H}}
 +D\!\left(\mathcal L(\mathcal R_1\mid A)\,
             \middle\|\,\mathcal L(\mathcal R_1)\right).
\end{aligned}
\tag{NR16}
$$

最后的等式使用条件记录的密度 $p(r)/\theta_H$。其 relative entropy 非负且至多 $\log(1/\theta_H)$。允许左边为无穷，因此没有不合法的无穷相减。也可先对有限值量化使用同一证明再取上确界。

NR3、NR7、NR8 给实际临界结论

$$
\boxed{
\mathsf H(Z\mid\mathcal R_1,A)
\ge\log\frac{B_R}{C_fs_R}
\ge\log\frac{c_f}{\rho_R}\longrightarrow\infty.
}
\tag{NR17}
$$

这对**每一种交点选择规则**成立，包含固定次序下的第一个交点。它的条件信息是第一条完整源记录；没有再条件于第二条记录的源标记。

### 原物理碰撞条件下的版本

在 $E\setminus A$ 上令 $Z_\dagger=\dagger$，在 $A$ 上令 $Z_\dagger=Z$。符号 $\dagger$ 与所有格点不同。由于 $A\subseteq E$，条件熵链式分解给

$$
\mathsf H(Z_\dagger\mid\mathcal R_1,E)
=\mathsf H({\bf1}_A\mid\mathcal R_1,E)
 +\frac{\theta_R}{\delta_R}
       \mathsf H(Z\mid\mathcal R_1,A).
$$

所以在全部充分大尺度，

$$
\boxed{
\mathsf H(Z_\dagger\mid\mathcal R_1,E)
\ge\frac23\log\frac{c_f}{\rho_R}\longrightarrow\infty.
}
\tag{NR18}
$$

这描述真正的原碰撞条件几何；未将它更换为两个增强簇相交条件。

### 格点小块而非单点

把格点分成每块恰有 $\ell^3$ 个点的半开立方体，令 $[Z]_\ell$ 为交点所在块的标签。第二簇命中任意一个块的概率至多 $a_{*,R}\ell^3$。重复 NR15–NR16 得

$$
\boxed{
\mathsf H([Z]_\ell\mid\mathcal R_1,A)
\ge\log\frac{B_R}{C_fs_R\ell^3}
\ge\log\frac{c_f}{\rho_R\ell^3}.
}
\tag{NR19}
$$

若 $\rho_R\ell_R^3\to0$，连这些可增长小块中的接触位置也具有发散条件熵。熵可能来自一个物理直径趋零的区域内许多格点块，故本结果不推出宏观空间分散。

## 6. 双记录选择的必要信息成本

为准确处理读取第二条记录的方案，令 $S\subseteq C_1$ 现在可以依赖 $(\mathcal R_1,\mathcal R_2,U)$，其中 $U$ 与两记录独立。设

$$
\alpha=\mathbb P(S\cap C_2\ne\varnothing),\quad
m=\mathbb E|S|,\quad
a=\mathbb E\mathfrak a_H(S),\quad
I=I(\mathcal R_2;S\mid\mathcal R_1,U).
\tag{NR20}
$$

构造比较律 $Q$：保持 $(\mathcal R_1,U,S)$ 的真实联合边缘，再独立抽取一条新的原 $\mathcal R_2$。这是证明中明确使用的比较，不被宣称为原选择实验。该比较律下的命中率 $\alpha_0$ 满足 NR10 的确定集合并集界，故 $\alpha_0\le a$。由于原本 $\mathcal R_1,U$ 与 $\mathcal R_2$ 独立，原联合律相对于 $Q$ 的 relative entropy 恰为 $I$。

把两种律都映到命中与否的二值记录，log-sum 不等式给

$$
I\ge d_{\rm bin}(\alpha\|\alpha_0).
$$

其中 $d_{\rm bin}$ 是 Bernoulli relative entropy。利用
$(1-\alpha)\log(1-\alpha)\ge-\alpha$ 与 $\alpha_0\le a$，得到

$$
\boxed{
I\ge\alpha\log\frac{\alpha}{a}-\alpha
\ge\alpha\log\frac{\alpha}{a_{*,H}m}-\alpha.
}
\tag{NR21}
$$

当右边为负时仅提供平凡下界；$\alpha=0$ 用连续约定。若 relative entropy 为无穷，结论按扩展实数成立。候选集可以是任意可数有限集合；有限期望成本使本稿所需的表达有定义。

在原临界实验中，若某固定 $\gamma>0$ 满足 $\alpha_R\ge\gamma B_R$，且 $m_R\rho_R\to0$，则最终 $\gamma B_R>C_fs_Rm_R$。函数 $x\log(x/a)-x$ 在 $x>a$ 上递增，故 NR7–NR8 给

$$
\boxed{
\frac{I_R}{B_R}
\ge\gamma\left[\log\frac{c_f\gamma}{m_R\rho_R}-1\right]
\longrightarrow\infty.
}
\tag{NR22}
$$

因此一个每单位原碰撞质量只支付有界信息、并输出 $m_R\rho_R\to0$ 个期望候选顶点的选择机制，不能捕获固定比例的原碰撞。若 $S$ 只依赖第一记录和独立种子，则 $I=0$，NR10 已给更直接的精确预算。

第二条记录的源标记本身也是信息。读取它们之后，不得继续把 $S$ 视为 NR9 的单记录集合。反过来，NR22 不排除具有足够第二记录信息的选择，也不把一个有限熵记录自动视为固定数目的一比特查询。若另有明确 transcript $T$ 且 $S$ 是 $(\mathcal R_1,U,T)$ 的函数，则数据处理才允许写
$I\le I(\mathcal R_2;T\mid\mathcal R_1,U)\le\mathsf H(T\mid\mathcal R_1,U)$。

### 单记录条件不可删除：原模型内的严格反例

固定一个格点枚举。在 $A$ 上令 $S$ 只包含 $C_1\cap C_2$ 的第一个点，在 $A^c$ 上令 $S=\varnothing$。它是两记录选择，满足

$$
\mathbb E|S|=\theta_R,\qquad
\mathbb P(S\cap C_2\ne\varnothing)=\theta_R>0.
\tag{NR23}
$$

若把 NR10 的独立性条件删掉，误写成所有这种选择都满足
$\theta_R\le C_fs_R\mathbb E|S|$，便得到 $1\le C_fs_R$，与 $s_R\le C/R\to0$ 矛盾。该反例使用每个原尺度的完整真实法则和已证 $\theta_R\ge B_R/3>0$，不是稀有纤维或另换有限图。

真正的解释由 NR21 给出：这种总在成功时输出一个点的规则必须带有
$I_R\ge\theta_R[\log(1/(C_fs_R))-1]$ 的信息。一个顶点的输出与一个独立候选点的试探有不同的条件法则。

## 7. 对后续原相互作用研究的实际含义

在上一批有限原证书基础上，本批排除了一个更具体的主要质量机制：不能只从每条记录中找少量局部小块、短探索前缀或端点邻域，再用它们的独立命中来承担原相互作用的固定比例。可删去的预算甚至随 $R$ 增长，条件是 $m_R\rho_R\to0$。

这个限制不是对所有局部修改或全部有限成本路径的否定。一个原簇可以有很大候选集合，多个尺度可以共同贡献；一个读取两条记录的策略也可以支付 NR22 所需的信息。尤其，纯偶边补全簇的大小只有 $O(\log R)$，并不意味着可选择的奇边接触顶点总数受限。本文没有给补全距离的固定上界，也没有删除未标记奇边分量。

从完整记录域响应出发时，还核对了旧稿 [R4] 的精确恒等式：原 $B/2$ 等于一对源加一条无源完整簇的平均自由删域方差损失。这个表示已经存在；本批没有把它重新登记为下界，也没有把增强簇相交的下界反向转成原删域损失。它仍需要真正的同尺度响应或空间接触输入。

条件熵结论也有明确边界。它是原源平均之后、给定第一条记录的格点接触不确定性；不是给定全部四个源后的统一结论，不是逐奇偶纤维结论，不是宏观接触位置的正体积定理。熵一般不由总变差误差自动控制，所以本文没有用上一批 TV 近似去未经支付地转移 Shannon 熵；有限图 NR15–NR21 可在每个实际有限原实验中直接使用。

完整问题仍未解决。下一步需要把实际大量候选接触、或确实读取双方记录所得到的集体信息，转成一个不衰减的原连接下界。重新寻找一处固定局部接触并不能绕过 NR13 或 NR22。

## 来源、读取与新增部分

- **[R1]** Phase 1 [native-pairing.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-2/msg/native-pairing.md)，固定 revision `ad44e35149b82033b1705c47aabe30227b469c73`，blob `9686faa3fef15cace6315cd5a62e7932700eb72d`。全文读取；三配对 injection、重复标记和 $B/3\le\theta\le B/2$ 均为已有结果。
- **[R2]** 同固定 revision 的 [native-capacity.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-2/msg/native-capacity.md)，blob `32998b974c7a06e130d0c59549b2e682b873f3c8`：原 parity occupation 的上界、删域响应和已有二阶矩/capacity 准则。本稿不把这些或裸簇大小后果重新认领。
- **[R3]** 同固定 revision 的 [native-decoration-capacity.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-2/msg/native-decoration-capacity.md)，blob `2186d695c361b01366f7b1431bf7e6ab36b7c829`：已有原 coupling 的 native mass quantile 和 retained deleted-domain 界。
- **[R4]** 同固定 revision 的 [source-cluster-collision.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md)，blob `c7a751dc3f1f1d6d0ebea038ee4ec78cb8d7648a`：已有完整增强源簇的自由删域损失恒等式，以及增强相交与原碰撞的方向区别。
- **[P1]** Aizenman–Duminil-Copin, [*Marginal triviality of the scaling limits of critical 4D Ising and $\phi^4_4$ models*](https://arxiv.org/html/1912.07973v4)，公开原文重新核对 Proposition A.3、(A.10)：有限体积 switching 的单点恒等式；未采用四维 Gaussian 结论或未经证明的多步访问估计。
- 本单元已完成 [source-separation.md](source-separation.md)、[pin-evolution.md](pin-evolution.md)、[native-window.md](native-window.md)、[relative-current-certificate.md](relative-current-certificate.md)：实际方差和 susceptibility 比较、$B_R\gg s_R$ 的定量版本、原记录极限及相对局部化。未重新审查未变的已完成输入。

新增解析推导为 NR10–NR23，尤其任意单记录自适应删去的相对保留、碰撞条件下真实交点的熵下界，以及双记录选择必须支付的信息。其证明只有明确的独立性、原占据上界、三配对比较和 elementary entropy 恒等式；不依赖数值未违例、改变模型的例子或逐纤维 gluing 假设。
