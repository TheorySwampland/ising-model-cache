# 原奇边首入口的删边续接预算与短端口驻留阻碍

日期：2026-10-29（UTC）。本批远端基线：`1f531937af2adc23b6327716f3c21a77b242da7f`；本单元上一批发布于 `15b515e`。状态：作者解析推导，未声称独立复核或文献首创。

## 本批结果

本稿对原奇边 backbone 的首次进入保留**真正的删边图** $D_\gamma$，证明一个原源平均的逆续接权重估计。若 $u$ 是首入口，$b$ 是原终点，$S$ 是确定的入口集合，则

$$
\boxed{
\mathbb E\left[\mathbf1_{\mathrm{hit}\ S}
\frac{G_H(u,b)}{G_{D_\gamma}(u,b)}\right]
\le\frac1V\sum_{u\in S}F_\alpha(u)F_\omega(u).
}
\tag{NE1}
$$

源对先按 $\alpha_a\omega_bG_H(a,b)/V$ 抽取，随后只用一条原电流；同源情形取 $\alpha=\omega=w$。没有把删边后的相关函数换成未删图相关函数。隐藏终点时，真实条件源需要排除 prefix 已访问的顶点；保留这个过滤之后，仍有对应的逆势函数估计。

对本单元实际临界剖面，在正源核心内固定两个分离源盒 $A_R,B_R$ 和中间闭合分隔面。原源对落在 $A_R\times B_R$ 的概率至少 $c_fR/\chi_R$。在这个**原条件源法则**下，至少一半真实首入口记录同时满足

$$
G_{D_\gamma}(u,b)\ge c_f(R/\chi_R)^2G(u,b),
\qquad
F_{D_\gamma,B_R}(u)\ge c_f(R/\chi_R)^2F_{B_R}(u).
\tag{NE2}
$$

这是一个实际删边图上的退化下比较；最坏只达到 $c_fR^{-2}$ 的保留比例，没有得到尺度一致常数。

另一方面，“一旦首次进入一个完整临界盒，就有 susceptibility 量级的 native 驻留”作为逐条件记录下界是错误的。本稿给出原临界立方格上的具体入口事件，它在相邻原源条件下有一致正概率，但

$$
\mathbb E[|C\cap D_r|\mid\text{该首入口}]\le Cr,
\qquad
\frac{\mathbb E[|C\cap D_r|\mid\text{该首入口}]}{\chi_r}
\le Cr^{-1/3}\longrightarrow0.
\tag{NE3}
$$

还给出宏观分离原源的合法两端口外部记录；它留下完整盒中的相邻端口原法则，发生概率至少 $\exp[-C(R+r^2)]$。该例否定逐记录一致驻留下界，不否定可避开这些记录的平均几何机制。所有未标记奇边分量均保留。

## 1. 原源法则和遇到终点即停的奇边探索

先在有限自由零场铁磁图 $H=(V,E)$ 上工作。写 $t_e=\tanh J_e$，并定义高温分配函数

$$
Z_H^A=\sum_{\partial\eta=A}\prod_{e\in\eta}t_e,
\qquad Z_H^0=Z_H^\varnothing,
\qquad G_H(x,y)=Z_H^{x\triangle y}/Z_H^0.
\tag{NE4}
$$

$\eta$ 是原电流的整个奇边图。固定两个非负源系数 $\alpha,\omega$，令

$$
V=\sum_{a,b}\alpha_a\omega_bG_H(a,b)>0,
\quad F_\alpha(u)=\sum_a\alpha_aG_H(a,u),
\quad F_\omega(u)=\sum_b\omega_bG_H(u,b).
\tag{NE5}
$$

先抽原源对 $\nu(a,b)=\alpha_a\omega_bG_H(a,b)/V$，再抽源为 $a\triangle b$ 的原电流。其源与奇边图的联合权重恰为

$$
\mathbb P(a,b,\eta)
=\frac{\alpha_a\omega_b}{VZ_H^0}
\mathbf1_{\{\partial\eta=a\triangle b\}}
\prod_{e\in\eta}t_e.
\tag{NE6}
$$

选择确定的边查询顺序。始于 $a$，在当前顶点依次查询未查询的邻边，取第一条奇边前进；查询过的偶边及走过的奇边不再使用。**首次到达 $b$ 就停止**；若 $a=b$，直接停在该 marked singleton。此版本允许顶点重访，但每条边至多使用一次。尚未到达 $b$ 时，未走奇边的边界为当前顶点与 $b$，故不能在其他顶点卡住。有限图上必然终止。

这是用于本稿的明确 first-target 版本。公开文献 [P1, Definition 4.5] 使用相关的奇边 backbone 探索；本稿的停止约定及以下 prefix 权重均直接从 NE6 证明，不混用不同停止规则的分解公式。

再于首次命中确定集合 $S$ 时截停，若先到 $b\notin S$ 则记为未命中。$a\in S$ 时空 prefix 也是命中。对命中记录，记 prefix 为 $\gamma:a\to u$，$u\in S$，全部已查询边为 $\overline\gamma$，并令

$$
D_\gamma=(V,E\setminus\overline\gamma),\qquad
\lambda_H(\gamma)=
\left(\prod_{e\in\gamma}t_e\right)\frac{Z_{D_\gamma}^0}{Z_H^0}.
\tag{NE7}
$$

这是**删边图**，不是删除 prefix 顶点的诱导子图。未查询边及其所有未标记奇边分量仍按原条件法则存在。给定 $a,b$ 和可实现 prefix 后，剩余奇边图恰有源 $u\triangle b$，故

$$
\mathbb P(\gamma\mid a,b)
=\lambda_H(\gamma)
\frac{G_{D_\gamma}(u,b)}{G_H(a,b)}.
\tag{NE8}
$$

此式只用于 $b$ 不属于 prefix 先前访问顶点的情形；否则 first-target 探索早已停止，记录概率为零。零分配函数也对应零概率记录，不在其上定义比值。

**首入口 prefix 质量。** 固定 $a,u\in S$，只要 $\gamma$ 首次进入 $S$ 于 $u$，它也是源为 $a\triangle u$ 时 first-target 探索的一条完整可能路径。同一 prefix 查询模式保留的分配函数就是 NE7。因此

$$
\sum_{\substack{\gamma:a\to u\\\gamma\text{ 首次进入 }S\text{ 于 }u}}
\lambda_H(\gamma)\le G_H(a,u).
\tag{NE9}
$$

关键是第一次进入的截停，而非把任意多次访问 $u$ 的路径段分别当作互斥记录。空 prefix 的情形也满足该式。

## 2. 逆续接权重的原源平均定理

在正概率命中记录上定义

$$
T(\gamma,b)=\frac{G_H(u,b)}{G_{D_\gamma}(u,b)}\ge1,
\qquad
\mathcal A_H(S)=\frac1V\sum_{u\in S}F_\alpha(u)F_\omega(u).
\tag{NE10}
$$

GKS 只用于 $T\ge1$ 的正确方向。将 NE8 乘上原源密度后，原分母 $G_H(a,b)$ 消去；再乘 $T$，删边续接因子亦恰好消去。因此

$$
\begin{aligned}
\mathbb E[\mathbf1_{\mathrm{hit}\ S}T]
&=\frac1V\sum_{a,b}\alpha_a\omega_b
\sum_{\gamma:a\to S}^{\text{相容于 }b}
\lambda_H(\gamma)G_H(u,b)\\
&\le\frac1V\sum_{u\in S}
\left(\sum_a\alpha_aG_H(a,u)\right)
\left(\sum_b\omega_bG_H(u,b)\right)
=\mathcal A_H(S).
\end{aligned}
\tag{NE11}
$$

第二行仅放宽终点相容限制并使用 NE9。该证明完整保留了删边图及实际源权重。NE11 在不含 $T$ 时退化为已有的 backbone 入口上界；本稿新增的支付是实际逆续接因子的可积性。

设 $h=\mathbb P(\mathrm{hit}\ S)>0$。Markov 与 Jensen 给

$$
\boxed{
\begin{aligned}
\mathbb P(\mathrm{hit}\ S,\ T>K)&\le\mathcal A_H(S)/K,\\
\mathbb P\left(T\le2\mathcal A_H(S)/h\mid\mathrm{hit}\ S\right)&\ge\tfrac12,\\
\mathbb E[\log T\mid\mathrm{hit}\ S]&\le\log(\mathcal A_H(S)/h).
\end{aligned}}
\tag{NE12}
$$

这里 $\mathcal A_H(S)\ge h$，但不必有尺度一致上界。若集合由另一条独立原记录选择，可先条件于那条记录再应用 NE11；若集合依赖本次尚未揭示的电流，则不能直接使用本式。

### 隐藏终点时的真正剩余源

若只保留 $a,\gamma,u$ 而隐藏 $b$，定义

$$
\omega_\gamma(b)=\omega_b\mathbf1_{\{b\notin V(\gamma)\setminus\{u\}\}},
\qquad F_{K,\omega_\gamma}(u)=\sum_b\omega_\gamma(b)G_K(u,b).
\tag{NE13}
$$

已访问顶点过滤来自 first-target 停止规则，不能遗漏。真实条件终点与整个剩余奇边图的联合律为

$$
\mathbb P(b,\eta_D\mid a,\gamma,u)
=\frac{\omega_\gamma(b)}{Z_D^0F_{D,\omega_\gamma}(u)}
\mathbf1_{\{\partial\eta_D=u\triangle b\}}
\prod_{e\in\eta_D}t_e,
\quad D=D_\gamma.
\tag{NE14}
$$

因此定义

$$
\overline T(\gamma)=
\frac{F_{H,\omega_\gamma}(u)}{F_{D_\gamma,\omega_\gamma}(u)},
\qquad
\mathbb E[T(\gamma,b)\mid a,\gamma,u]\le\overline T(\gamma).
\tag{NE15}
$$

NE15 可能严格：若某个保留标签满足 $G_{D_\gamma}(u,b)=0<G_H(u,b)$，它在真实条件终点律中没有质量，却仍计入 $F_{H,\omega_\gamma}$。逆势函数的均值预算须直接证明。由 NE6–NE8，隐藏终点后的 prefix 边缘质量为 $\alpha_a\lambda_H(\gamma)F_{D_\gamma,\omega_\gamma}(u)/V$。因此在正概率 prefix 上乘 $\overline T$ 后，得到

$$
\begin{aligned}
\mathbb E[\mathbf1_{\mathrm{hit}\ S}\overline T]
&=\frac1V\sum_{a,\gamma}^{\text{正概率 prefix}}
\alpha_a\lambda_H(\gamma)F_{H,\omega_\gamma}(u)\\
&\le\frac1V\sum_{u\in S}F_\alpha(u)F_\omega(u)
=\mathcal A_H(S).
\end{aligned}
\tag{NE15b}
$$

最后一步放宽过滤与正概率限制并使用 NE9。故 NE12 对 $\overline T$ 同样成立。把阈值改为 $4\mathcal A_H(S)/h$，两种下比较在至少一半命中记录上**同时**成立。

令 $P_\gamma$ 是 NE14 的终点边缘，$Q_\gamma(b)=\omega_\gamma(b)G_H(u,b)/F_{H,\omega_\gamma}(u)$。逐点有 $P_\gamma\le\overline TQ_\gamma$，故还得到

$$
D(P_\gamma\|Q_\gamma)\le\log\overline T,
\qquad
\mathbb E[D(P_\gamma\|Q_\gamma)\mid\mathrm{hit}\ S]
\le\log(\mathcal A_H(S)/h).
\tag{NE16}
$$

这只是**终点边缘**的信息成本，不是整个剩余电流记录相对于完整图的 KL 上界，也没有把剩余法则说成新的同源 $\nu$ 实验。

## 3. 原三维剖面上的无条件于几何的退化下比较

恢复固定非零非负 $f\in C_c^\infty(\mathbb R^3)$，$f_R(x)=f(x/R)$，$V_R\asymp_fR^3\chi_R$，$F_R(u)\le C_f\chi_R$。整体方差归一化不改变源对或记录法则。

在 $f$ 的一个固定正核心内选择两个闭小立方体 $A,B$，以及包围 $A$、与 $B$ 分离的立方体内边界 $S$。所有距离和边长固定为正。按 $R$ 缩放、取整，得到 $A_R,B_R,S_R$，其中 $|A_R|,|B_R|\asymp_fR^3$、$|S_R|\le C_fR^2$，且 $f_R\ge m_f>0$ 于两个源盒。任何最近邻路径从 $A_R$ 到 $B_R$ 均命中 $S_R$。

记原有序源事件 $\mathcal M_R=\{a\in A_R,b\in B_R\}$，以及

$$
V_R^{AB}=\sum_{a\in A_R,b\in B_R}f_R(a)f_R(b)G(a,b).
$$

Simon 下界 $G(a,b)\ge c_fR^{-2}$ 给

$$
V_R^{AB}\ge c_fR^4,
\qquad
\kappa_R:=\nu_R(\mathcal M_R)=V_R^{AB}/V_R
\ge c_fR/\chi_R.
\tag{NE17}
$$

条件于 $\mathcal M_R$ 的源法则恰是 NE5 的 $\alpha=f_R\mathbf1_{A_R}$、$\omega=f_R\mathbf1_{B_R}$、$V=V_R^{AB}$，并非重新指定一种源先验。此法则下首入口必发生，而且

$$
\mathcal A_R^{AB}(S_R)
=\frac{\sum_{u\in S_R}F_{A_R}(u)F_{B_R}(u)}{V_R^{AB}}
\le C_f\frac{\chi_R^2}{R^2}.
\tag{NE18}
$$

进入 $S_R$ 前，prefix 尚未访问其外面的 $B_R$，所以这里 NE13 的源过滤不会删掉 $\omega$ 中任何顶点。这给出原条件源法则中一个概率至少为 $1/2$ 的事件 $\mathcal G_R$，其上

$$
\boxed{
G_{D_\gamma}(u,b)\ge c_f(R/\chi_R)^2G(u,b),
\quad
F_{D_\gamma,B_R}(u)\ge c_f(R/\chi_R)^2F_{B_R}(u).
}
\tag{NE19}
$$

在未条件化的原源法则中，$\mathbb P(\mathcal M_R\cap\mathcal G_R)\ge c_fR/\chi_R$。再用 Simon 下界，可将同一好事件上的绝对下界写成

$$
G_{D_\gamma}(u,b)\ge c_f\chi_R^{-2},
\qquad F_{D_\gamma,B_R}(u)\ge c_fR^3\chi_R^{-2},
\tag{NE20}
$$

其中势函数使用未归一化的 $f_R$。NE16 还给实际入口终点边缘的平均 KL 上界

$$
\mathbb E[D(P_\gamma\|Q_\gamma)\mid\mathcal M_R]
\le \log\!\left(C_f\chi_R^2/R^2\right)
\le C_f+2\log R.
\tag{NE21}
$$

固定 $R$ 时先在真正自由外盒建立 NE11，之后取外盒极限。原 marked 分量完整记录的构造与紧性由 [native-window.md](native-window.md) 提供；有限 prefix 下，有限删边相关函数也有自由极限。对非负逆比值用截断与 Fatou，即保留 NE11 的上界。然后才令 $R\to\infty$。没有假定随机 $D_\gamma$ 平移不变。

NE19 是实际下比较，而非待证假设；但 $\chi_R/R$ 可增长，所以下界允许退化。它没有给首入口后的空间占据下界，也不保证两个原 native 分量相交。

## 4. 短端口法则的统一驻留上界

下面的估计针对同一临界立方格的任意有限删边子图 $D$，耦合保持 $\beta_c$。设 $u,v$ 在 $D$ 中有一条长度至多 $k$ 的保留路径，$t=\tanh\beta_c$，则 $G_D(u,v)\ge t^k$。

令 $C_D^{uv}$ 是一条**原**源 $u\triangle v$ 电流的 marked 奇边分量。只通过加入无源电流取得占据上比较，[P2, (A.10)] 给

$$
\mathbb P_D^{uv}(x\in C_D^{uv})
\le \frac{G_D(u,x)G_D(x,v)}{G_D(u,v)}.
\tag{NE22}
$$

GKS 与三维红外界给 $G_D(x,y)\le G(x-y)\le C/(1+\|x-y\|_\infty)$。对任意中心 $z$，

$$
\sum_{x\in B_\infty(z,r)}G(u-x)^2\le C(r+1).
$$

若 $u$ 距球中心至多 $2r+2$，在以 $u$ 为中心的 $O(r)$ 球内逐壳求和；否则用球体积除以中心距离平方。对 $v$ 同样处理，再用 Cauchy–Schwarz，得

$$
\boxed{
\mathbb E_D^{uv}|C_D^{uv}\cap B_\infty(z,r)|
\le\frac{C(r+1)}{G_D(u,v)}
\le Ct^{-k}(r+1).
}
\tag{NE23}
$$

这对任意删边几何统一，依靠的是明确保留下来的短连接，而不是假定该随机图与完整格点近似。

### 已有 susceptibility 下界的短重建

下面只重建已有 Phase 1 增长结论的较弱形式，作为 NE3 的定量输入；不将其记作新发现。令 $g(n)=G(ne_1)$、$H_n=\sum_{j\le n}(j+2)g(j)$。MMS 和红外界给

$$
g(n)\le C\chi_n/n^3,\quad \chi_{4n}\le C\chi_n,\quad
\chi_{4n}\le Cn^2,\quad
H_{4n}\le C\sqrt{\chi_{4n}}.
\tag{NE24}
$$

最后一个界可直接验证：把和在 $L=\lceil\sqrt{\chi_{4n}}\rceil$ 分开，低端用 $g(j)\le C/(j+1)$ 得 $CL$，高端用 $\sum_{j\le4n}(j+1)^2g(j)\le C\chi_{4n}$ 得 $C\chi_{4n}/L$。固定倍率比较也可用 [P2, Theorem 5.6]。

Duminil-Copin–Panis [P3, Theorem 1.3] 在 $\beta_c$ 的全尺度适用性给
$g(n)[\chi_{4n}+nH_{4n}]\ge c$。NE24 把方括号上界为 $Cn\sqrt{\chi_n}$，所以

$$
c\le C\chi_n^{3/2}/n^2,
\qquad \boxed{\chi_n\ge c n^{4/3}.}
\tag{NE25}
$$

该推导没有假设指数存在。已读 [R3] 另给逐点的严格对数增长；它与此处 susceptibility 多项式下界是不同结论，不作为 NE25 的证明输入。旧稿 [R5] 已明确记有更强的 $\chi_r\gg r^{4/3}$；本稿只重建所需的非严格版本。

与本单元已发表 PE12 及 $W_R^2\asymp_fR^3/\chi_R$ 拼合，还可把
原先记录的 $R^2B_R\to\infty$ 明确加强为

$$
B_R\ge\frac{c_f\chi_R}{R^3\eta_R^2}
\ge\frac{c_f}{R^{5/3}\eta_R^2},\qquad
\boxed{R^{5/3}B_R\longrightarrow\infty.}
\tag{NE25b}
$$

这只是两项已有估计在当前固定源上的直接组合，不将 NE25 认领为
新的 susceptibility 定理。下界仍可趋零，不是正 Binder floor。

由 NE23–NE25，对短端口的 intact 盒或任意删边盒都有

$$
\frac{\mathbb E_D^{uv}|C_D^{uv}\cap B(z,r)|}{\chi_r}
\le Ct^{-k}r^{-1/3},\qquad
\mathbb P_D^{uv}(|C_D^{uv}\cap B(z,r)|\ge\varepsilon\chi_r)
\le C\varepsilon^{-1}t^{-k}r^{-1/3}.
\tag{NE26}
$$

这个阻碍不只限于相邻端口。若 $k\le\log(r+2)/(6|\log t|)$，右端仍为 $O(\varepsilon^{-1}r^{-1/6})$。因此短至对数尺度的保留连接端口，不能承担一致的 susceptibility 量级驻留条件下界。

## 5. 实际首入口中的实现，而非改换图模型

### 5.1 一次真正的第一跳进入，条件概率有一致正下界

取四个格点

$$
a=(-1,0,0),\quad b=(-1,1,0),\quad
u=(0,0,0),\quad v=(0,1,0),
$$

以及完整目标盒 $D_r=\{0,\ldots,r\}\times\{-r,\ldots,r\}^2$，$r\ge2$。在任意包含该盒及四点的自由外盒 $H$ 中，抽原源为 $a\triangle b$ 的电流，并把 $au$ 排为 $a$ 处的第一条查询边。事件 $J=\{\eta_{au}=1\}$ 使 backbone 的第一跳直接进入 $D_r$；原终点 $b$ 仍在盒外。

令 $D=H\setminus\{au\}$，按该边是否奇分解高温分配函数，得精确式

$$
\mathbb P_H^{ab}(J)
=\frac{tG_D(u,b)}{G_D(a,b)+tG_D(u,b)}
\ge\frac{t^3}{1+t}=:c_0>0.
\tag{NE27}
$$

因为两步路径 $u-v-b$ 未被删除。原整条 marked 奇边分量 $C_H^{ab}$ 在盒内的占据，未条件化时由 NE23（$ab$ 为保留邻边）至多 $Cr$；条件于 $J$ 只损失固定 $c_0$。故

$$
\boxed{
\sup_H\mathbb E_H^{ab}(|C_H^{ab}\cap D_r|\mid J)\le Cr,
\quad
\sup_H\mathbb P_H^{ab}(|C_H^{ab}\cap D_r|\ge\varepsilon\chi_r\mid J)
\le C\varepsilon^{-1}r^{-1/3}.
}
\tag{NE28}
$$

这里甚至不需要揭示整个外部边界，使用的就是最短的实际首入口记录。盒的内部耦合与原临界模型完全相同；所有未标记环保留。$a,b$ 的相邻性明确限制了结论的范围：它排除对任意原源与首入口都一致的驻留下界，不能被当作宏观分离源的平均反例。

还有一个定性加强。令 $\pi(L)=\phi_{\beta_c}^{\mathrm f}(0\leftrightarrow\partial\Lambda_L)$。原临界磁化连续性给 $\pi(L)\to0$；单电流与 FK 的撒点上耦合 [P1, Proposition 2.5] 给

$$
\sup_H\mathbb P_H^{ab}(\operatorname{rad}_a C_H^{ab}\ge L\mid J)
\le (c_0t)^{-1}\pi(L).
\tag{NE29}
$$

因此该首入口条件下的 native 总体积在这些外盒中也是一致紧的。对任意 $m_r\to\infty$，有 $\sup_H\mathbb P_H^{ab}(|C_H^{ab}\cap D_r|\ge m_r\mid J)\to0$。这是原概率的上比较，不以 FK 交叠替换原电流碰撞下界。

### 5.2 宏观分离原源也允许短两端口的合法外部记录

为区分“相邻原源”与“相邻入口端口”，仍用上面的完整 $D_r,u,v$，但把原源移到距离 $\asymp R$ 的两个外部点 $a_R,b_R$。在 $D_r$ 外选两条互不相交的格点 stem，分别连 $a_R$ 到 $u$、$b_R$ 到 $v$，总长 $\ell\le C R$；只有末边进入盒。例如在平面 $x_1<0$ 分别沿两个高度行进，再接到 $u,v$，可明确实现。

令 $T$ 为 stems 的外部顶点，$F=H\setminus(D_r\cup T)$。揭示以下有限外部奇边记录 $\mathcal E_{R,r}$：stems 边均奇，其他所有接触 $T$ 或跨越 $D_r$ 边界的边均偶。盒内及 $F$ 内的边均不揭示。条件于该记录，盒内的**整个**奇边法则恰为源 $u\triangle v$ 的原自由法则，$F$ 内为原无源法则。因为只有两条跨界奇边，原 marked 分量在 $D_r$ 内恰是 $C_{D_r}^{uv}$，不是某个增强分量。

这个条件记录确有定量正概率。把切边总数记为 $M\le C(R+(r+1)^2)$，则高温展开给

$$
\mathbb P_H^{a_Rb_R}(\mathcal E_{R,r})
=t^\ell\frac{Z_{D_r}^{uv}Z_F^0}{Z_H^{a_Rb_R}},
\qquad
Z_H^0\le(1+t)^MZ_{D_r}^0Z_F^0.
\tag{NE30}
$$

后一式按切边集合展开，每个内部分配函数除以偶分配函数后是一个不超过 1 的零场自旋相关；孤立 stem 顶点的相关亦不超过 1。用 $G_{D_r}(u,v)\ge t$、$G_H(a_R,b_R)\le1$，得到

$$
\boxed{\mathbb P_H^{a_Rb_R}(\mathcal E_{R,r})
\ge t^{\ell+1}(1+t)^{-M}
\ge \exp[-C(R+(r+1)^2)].}
\tag{NE31}
$$

NE26 因而在这个宏观原源、相邻入口/出口的合法条件记录上成立。可将两原源放在 $f_R$ 的正核心中；原源平均时必须再乘其真实 $\nu_R(a_R,b_R)$，不能删去这个成本。也可以固定 $r,R$ 后取外盒极限，NE31 的下界不变。

这里的记录可能极罕见。它只排除**对所有外部记录一致**的 susceptibility 驻留结论；没有证明这种掠入后短端口返回在待保留宏观碰撞中占显著比例。最短首入口记录 NE27 与完整外部记录 NE30 的可测性不同，二者没有混作同一个条件化。

## 6. 对后续下界路线的实际含义

NE11–NE21 已支付一项原来显式悬空的量：首入口后真正续接归一化因子不会在所有真实源记录上任意崩塌；其倒数有明确原源平均成本，并在实际宏观源盒条件下给退化下比较。但它只控制一个两点核或一个终点势函数，不给随机删边图内一整片区域的相关下界，更不把原 native 簇变成随机游走。

NE28 与 NE31 指明了驻留路线必须排除或另行处理的记录：进入完整大盒后，实际剩余奇源可以构成短端口对。这时原 native 质量在 susceptibility 尺度上确实消失。仅凭“内核尚未被探索、内部耦合仍临界”不足以提供驻留付款。

可继续的具体目标是：在保留正比例**原碰撞**的首入口实验中，证明端口分离或足够多兼容边界源的出现频率，并对这些实际删边图给驻留/命中下比较。NE19 的保留比例目前可退化为 $R^{-2}$；把它升级为常数还需要真实入口平均的改进。一个 backbone 命中事件也不自动承担 native 分量交叠的固定比例，尚需另证这种捕获。

本稿没有正 Binder floor、非高斯极限、纯幂归一化或共形极限结论。NE3 的失败对象是过强的统一条件驻留引理，不是原始双电流宏观相互作用目标本身。

## 7. 来源、已有结论与本稿证明的分界

- **P1**：Panis, [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1)，Definition 4.5、Proposition 4.6、(5.15)–(5.20) 和 Proposition 2.5。本批直接核对奇边 backbone、删边余项及单电流/FK 耦合范围。NE7–NE16 使用明示的 first-target 停止规则直接证明；没有把公开旧入口上界认领为新结果。
- **P2**：Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，(A.10)、MMS 与 Theorem 5.6/(5.24)。前批已核对占据式，本批重新核对 $d>2$ 的滑动红外比较。这里只使用三维仍适用的这些结论。
- **P3**：Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，(1.6)–(1.7)、Theorem 1.3/(1.13) 及 $L(\beta_c)=\infty$。NE25 是这些原始不等式的短推导，未假设 $\eta$ 存在。
- **R1**：[native-window.md](native-window.md)、[native-response.md](native-response.md) 与 [source-separation.md](source-separation.md)：本单元已有的完整源记录外盒极限、全空间势函数上界和 $V_R\asymp R^3\chi_R$。批次未变化处不追加例行复核。
- **R2**：[local-odd-field-projection.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-odd-field-projection.md)，§8。此前完整读取，已指出被删除图上的驻留下界缺口。本稿的新内容是逆续接因子的原源平均付款以及实际临界短端口阻碍；不重述其固定端点 $r^2/m$ 入口计数作为新定理。
- **R3**：[axial-logarithmic-growth.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md)，blob `0a0d1e4c64b273769ea159a0fe6bb0673b133044`，本批完整读取。该稿提供采用的空间输入及不同的逐点对数增益；NE25 的短证明已在正文重建。
- **R4**：[current-local-growth.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-2/msg/current-local-growth.md)，blob `3e515513ee5900965d0dc99988dc811f24e7173c`，以及 [native-path-lower-bound-for-even-remainder.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-lower-bound-for-even-remainder.md)，blob `223c7cb0615c36d3bb1d5ed2920d436bee7b59d0`，本批完整读取以判断范围。前者有额外幂律及跨源假设，后者是原单 even 余项的既有增长下界；两者均未作为新的无条件驻留定理导入。
- **R5**：[critical-component-tightness.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-defect/work/critical-component-tightness.md)，blob `99cf7a736cc936304fe10bfc8f072caabad07b11`。前批完整读取，本批只定位其已记 $\chi_R\gg R^{4/3}$ 的归属说明；不以该说明替代 NE24–NE25 的证明。

临界 FK 无无限簇在 NE29 中沿用本单元已采用的原临界磁化连续性来源，见 [pin-evolution.md](pin-evolution.md) 的 P1。其余本稿新增结论由有限图权重、正相关及所列全空间不等式直接推导；没有数值外推。
