# 状态

**BT27 仍未证明，精确临界点的非高斯标度子列仍未闭合。** 本轮从 [315ec0a](https://github.com/ACACIA0047/ising-model-cache/commit/315ec0aa7594c8af7abf2730fd62b81564d79b31) 继续，固定同一远源、正近远比和倾斜参数，在真实三维临界厚块中按全部远端配对及倾斜的实际权重估计「合簇＋重加权」。

最小待证命题不变：存在先固定的 \(\rho>0\)、\(0<\lambda\le1/4\)、\(\epsilon_0>0\)，使
\[
\boxed{\quad
\overline{(\mathcal T_{\lambda,\tau}(\rho R,R))_+}\ge\epsilon_0
\quad\text{在无穷多个临界 SQ 尺度上。}\quad}
\]
所有源、原生出口律及均匀近 cell 平均沿用 [tilt-binder-transfer](../work/tilt-binder-transfer.md)。

本轮新增的是**完整加权响应的统一指数尾估计**：可以在整个实际倾斜区间删除大簇质量尾部，并付清其响应权重。随后用出口数做了一次完整下界尝试，实际算出了增益、三项扣减和倾斜积分；该下界失败，不能当作 BT27 的严格性。

## 实际配对与完整响应

写
\[
v=\langle M_R^2\rangle_0,\qquad s=\lambda/v,\qquad
d\mu_u\propto e^{uM_R^2/2}d\mu_0,\qquad 0\le u\le s.
\]
\(U\) 是近 cell 的冻结单位增益源，\(W=U_{\rm out}\) 是同一原生出口源，\(D=W-U\)。\(\phi_u\) 是这个实际倾斜 Ising 模型的 FK 法。

对簇 \(C\)，\(m_C\) 为其远源质量，\(X_C\) 为其 \(X\)-源质量。定义
\[
A_{XY}=\sum_CX_CY_C,\qquad S=\sum_Cm_C^2,\qquad
K_{XY}=\sum_CX_CY_Cm_C^2,
\]
\[
J_{XY}=A_{XM}A_{YM}-K_{XY}
      =\sum_{C\ne C'}X_Cm_CY_{C'}m_{C'},\qquad
v_u=E_{\phi_u}S.
\]
将所有无序远对按原始 \(w_aw_b\) 求和，得到
\[
\frac{d}{du}\langle XY\rangle_u
=\frac12\operatorname{Cov}_{\phi_u}(A_{XY},S)+E_{\phi_u}J_{XY}.
\]
正文保留了改变原簇分布的重加权协方差。令
\[
H_{XY}=A_{XY}S+2J_{XY}
      =E_\varepsilon[XYM_R^2\mid\omega],
\]
则完整响应恰为
\[
\mathcal T_\lambda
=\frac1s\int_0^s E_{\phi_u}
\left[\frac{H_{WU}-H_{UU}-v_u(A_{WU}-A_{UU})}{2}\right]du.
\]
这些恒等式用于下述估计，本身不另计为进展。

## 新引理：付清整个倾斜区间的加权尾部

完整推导见 [weighted-cluster-tail](../work/weighted-cluster-tail.md)。设
\[
g=(1-\lambda)^{-1},\qquad
K=\max\{1,v\langle U^2\rangle_0,v\langle WU\rangle_0\},
\qquad K'=K+\lambda g.
\]
本轮先证明了原生出口的混合矩预算
\[
v\langle WU\rangle_0
\le\frac{C\chi(Cr)}{r^3h_R}\le C\rho^{-3}.
\]
证明使用近源的体积平均和出口概率总和为一，所以不需要出口源的方差界。连同已有近源预算，得到 \(K,K'\le C\rho^{-3}\)。

在每个实际 \(\phi_u\) 下定义
\[
P=\frac{vA_{UU}}{K'},\qquad Q=\frac{S}{gv}.
\]
独立簇符号下的 GKS 与 Jensen 不等式，将带响应权重的簇矩转成原模型的正源混合矩。只含一个 \(W\) 的 Newman 递推给出，对 \((X,Y)=(U,U),(W,U)\)、\(\xi=P,Q\) 及每个整数 \(k\ge0\)，
\[
E_{\phi_u}\!\left[(H_{XY}+v_uA_{XY})\xi^k\right]
\le2(2k+1)!![gK'+(2k+2)g^2].
\]
重复标签、源重叠以及所有交叉 Wick 配对都在推导中处理。求和后得到
\[
E_{\phi_u}\!\left[(H_{XY}+v_uA_{XY})e^{\xi/4}\right]
\le4\sqrt2[gK'+5g^2].
\]

取 \(\mathcal G_L=\{P\le L,\ Q\le L\}\)，将上面的完整响应被积式乘以 \(\mathbf1_{\mathcal G_L}\)，记结果为 \(\mathcal T_\lambda^{\le L}\)。保留原法则的 \(v_u\) 中心化，截断后不重新归一化 FK 法则。于是
\[
\boxed{\quad
\left|\mathcal T_\lambda-\mathcal T_\lambda^{\le L}\right|
\le8\sqrt2[gK'+5g^2]e^{-L/4}
\le C\rho^{-3}e^{-L/4}.
\quad}
\]
同一个界还控制
\[
\left|
\overline{(\mathcal T_\lambda)_+}
-\overline{(\mathcal T_\lambda^{\le L})_+}
\right|.
\]
因此，固定 \(\rho,\lambda\) 后，可用一个不随 \(R\) 改变的有限 \(L\) 把这部分误差压到任意指定 \(\delta>0\)。这里支付的是实际配对和倾斜权重下的完整响应尾部，不只是某个 FK 事件的概率。

这个工具已用于本轮的下界检验：大远端簇平方质量和大近端条件方差的尾部不再是一项未控误差。保留区域的完整有符号平均仍须另行估计。证明没有给出口质量一个逐簇上界，也没有把截断后的量视为处处有界的无权核。

## 用原模型权重算过的下界失败

完整账本见 [weighted-cluster-budget](../work/weighted-cluster-budget.md)。这是在同一真实厚块中进行的平均估计，未选择稀有构形，也未要求某个簇的出口质量支配块内质量。

令
\[
Z_X=A_{XM},\qquad f_X(u)=E_{\phi_u}Z_X=\langle XM_R\rangle_u,
\qquad
q_{XY}(u)=-\frac12\kappa_{4,u}(X,Y,M_R,M_R).
\]
真实加权第四矩给出
\[
q_{XY}
=E K_{XY}
-\operatorname{Cov}(Z_X,Z_Y)
-\frac12\operatorname{Cov}(A_{XY},S).
\]
在完整响应中，
\[
R_{DU}(u):=\frac12\operatorname{Cov}_u(DU,M_R^2)
=f_U(f_W-f_U)+q_{UU}-q_{WU}.
\]
初始增益 \(f_U(0)=f_W(0)=1\)，所以两个共同的 Wick 常数已经精确抵消。

三倍立方缓冲区的外顶点边界有 \(N=54r^2\) 个点。任何同时携带近源和远源质量的簇都必须通过这个边界；远端新增键不能越过第一次最近邻出口。因此，按实际 \(\phi_u\) 平均的 Cauchy–Schwarz 界为
\[
E K_{UU}\ge\frac{f_U^2+\operatorname{Var}Z_U}{N}.
\]
这一计数本身不算完整增益。设
\[
\Delta_{\rm cut}=E[K_{UU}-Z_U^2/N]\ge0.
\]
代回整个响应，得到确切账本
\[
\begin{aligned}
R_{DU}={}&f_U(f_W-f_U)+\frac{f_U^2}{N}+\Delta_{\rm cut}\\
&-\left(1-\frac1N\right)\operatorname{Var}Z_U
-\frac12\operatorname{Cov}(A_{UU},S)-q_{WU}.
\end{aligned}
\]
在初始态，删去尚无正下界的 \(\Delta_{\rm cut}\) 后，只剩
\[
R_{DU}(0)\ge\frac1N
-\left(1-\frac1N\right)\operatorname{Var}_{\phi_0}Z_U
-\frac12\operatorname{Cov}_{\phi_0}(A_{UU},S)-q_{WU}(0).
\]
三个减项均是原模型权重下的实际非负量，最后一项保留了原生出口源。

本轮没有停在它们的符号。对整个倾斜区间，令
\(k_U(u)=v_u\langle U^2\rangle_u\)，实际矩估计给出
\[
\operatorname{Var}_{\phi_u}Z_U\le k_U(u)+f_U^2,\qquad
\frac12\operatorname{Cov}_{\phi_u}(A_{UU},S)\le f_U^2,\qquad
q_{WU}\le f_Uf_W.
\]
使用最后一个预算时，增益中的正乘积 \(f_Uf_W\) 被它抵掉，得到
\[
R_{DU}(u)\ge\frac{f_U(u)^2}{N}-k_U(u)-3f_U(u)^2.
\]
再把 \(0\le u\le\lambda/v\) 的实际积分做完，记
\[
K_0=v\langle U^2\rangle_0,\qquad
\ell_\lambda=\frac{-\log(1-\lambda)}{\lambda},
\]
得到这次尝试的最终下界
\[
\boxed{\quad
\mathcal T_\lambda
\ge\frac1{54r^2}-(K_0-1)\ell_\lambda-\frac4{1-\lambda},
\qquad 1\le K_0\le C\rho^{-3}.
\quad}
\]

**这个下界失败。** 出口计数保证的正贡献满足
\[
\frac1{54r^2}
\le\frac1s\int_0^s\frac{f_U(u)^2}{54r^2}\,du
\le\frac1{54(1-\lambda)r^2},
\]
固定 \(\rho,\lambda\) 后随 \(R\) 消失；三个实际减项只被支付到 \(C\rho^{-3}\) 上预算。若要由这个计算留下点态 \(+\epsilon\)，现有下界尚差
\[
\epsilon+(K_0-1)\ell_\lambda+\frac4{1-\lambda}
-\frac1{54r^2}.
\]
BT27 只要求正部平均；该计算对它仍只给出零下界。它甚至弱于既有的 \(\mathcal T_\lambda\ge-1/[4(1-\lambda)]\)，因此不作为目标严格性的进展。

这里没有声称真实减项必然保持常数大小，也没有声称完整响应为负。\(\Delta_{\rm cut}\) 或各项间的更精细比较仍可能携带宏观信号，但本轮未取得它们留下正间隔的估计。新的加权截尾可把尾误差压至 \(\delta\)，将上述下界移到保留部分只再付 \(-\delta\)；它不修复消失的计数增益或三个减项间未定的抵消。

## 剩余目标与边界

唯一保留的待证命题仍为本页开头的 BT27。当前未付的是：在同一临界厚块、同一远源及固定倾斜下，保留质量范围内的合簇与重加权联合响应能否留下不消失的正部平均。没有把一个新记号、单项正号或几何计数换成新的验收标准。

此前已付的传递
\[
B_R(g)\ge c_*\rho^{9/2}\overline{(\mathcal T_{\lambda,\tau})_+}
\]
以及从正 Binder 下界抽取固定分离、正归一化权重 Wick 缺口的步骤保持有效。紧性和四阶矩收敛仍用于该条件性结论。

精确 \(\beta_c\) 用在无限多 SQ 窗口上的增益、远方差和易感率统一预算。固定 \(\beta<\beta_c\)、\(R\gg\xi_\beta\) 时，逆增益预算不再由同一常数控制，分离构形的原始物理 Wick 权重仍被指数截断；允许 \(r,R\ll\xi_\beta\) 的近临界行为。

本轮固定正 \(\rho,\lambda\) 后才沿 SQ 令 \(R\to\infty\)。远源和出口律在近块比较中不变，未把同比放大当作已证严格迭代。连通偶响应中的近对恒等项已扣除，未使用 CFT、数值共形谱、临界指数或有序混合态。

## 核验与范围

两份推导已独立复核。[verify_weighted_cluster.py](../script/verify_weighted_cluster.py) 已运行通过：两套独立的 256 自旋态枚举，对照 4096 个基态和 16384 个完整倾斜 FK 边态，核对整个四自旋远源的平方倾斜、全部六个远对权重、混合矩及第四矩账本。还检验了所有出现的簇分割上 \(k=0,\ldots,3\) 的条件矩不等式及 32 个全局有理矩界。完整有限倾斜参数 \(u=8\log(101/100)\) 保留其正确对数关系；脚本只把 \(u\mathcal T\) 作为精确有理数输出。有限立方体及有理权重只验证代数，不替代精确临界无限体积厚块的证明，也不替代任意阶矩及指数级数的正文证明。

在本 unit 执行：

    uv run python script/verify_weighted_cluster.py

输入仍固定于 backend **963928ab8445ebc76d2e48413411afc271d107d8**。主仓给定 ref 无法访问的限制不变，未导入并行会话的新 backend 内容。本轮只改当前 unit 的两份新推导、一份验证程序及本状态页；所有旧 unit 只读。
