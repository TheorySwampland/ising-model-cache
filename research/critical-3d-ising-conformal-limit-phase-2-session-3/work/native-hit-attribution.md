# 原奇边首次命中的历史归属与选择预算

日期：2026-10-29。第八批探索，远端起点
main@32083393201365103a4f30769edec0cf21c25e83，接续已发布的
SG/CF。完整重读 ENTRY.md。本文只写新的首次命中推导，不重新
审查未改动的 SG。

## 1. 得到什么，以及没有得到什么

SG 已证明，实际 CD 删除并集在大多数中观源盒内，以固定概率被
一条原奇边分量命中，两个源本身却未被删除。本稿追问这些命中能否
归属于少数历史分量。得到的是一个针对**第一次命中**的严格限制。

在有限自由图 $H$，以原非负源 $w$ 运行同一实际电流删除链。
写 $v_0=V_H(w)>0$、$K_H=-\kappa_{4,H}(X_w)$、
$B_H=K_H/v_0^2$。独立抽一条原全图 $H$ 的 native 奇边分量 $S$，
其源法则仍为 $w_aw_bG_H(a,b)/v_0$。令 $\tau$ 是 $S$ 第一次
碰到被删分量的步骤。

若是否选取步骤 $j$ 在**抽取第 $j$ 个分量之前**已由删除历史
决定，且所选步骤的期望个数至多 $k$，则

$$
\boxed{\qquad
P(\tau\text{ 被选中})\le
2\sqrt{\frac23}\,\sqrt{kB_H}.
\qquad}
\tag{HA1}
$$

允许跳过任意多步、在任意长历史中选择；预算不是只针对最初
$k$ 步。选择不能读取独立探测分量或其精确源端点。源盒标签已知
的版本在 §5 单独支付。

对于原全局源条件于“两源落在同一个中观源盒”的探测实验，若该
源对事件的原概率为 $p_\ell\asymp\chi_\ell/\chi_R$，相应界为
$C\sqrt{kB_H}/p_\ell$。若选择策略先知道具体源盒标签，盒数为
$J$，且每个标签的预测候选预算至多 $k$，则界为
$C\sqrt{JkB_H}/p_\ell$。这些分母和标签费用不能省略。

完整历史看完后再挑一条分量，不自动满足 HA1。本稿另给这种
后选的明确代价。若后选捕获原首次命中的质量为 $p$、期望选择
数至多 $k$，则一个精确定义的选择信息量满足

$$
\boxed{\qquad
\mathcal I_{\rm sel}\ge
p\log\frac{p}{2\sqrt{2/3}\sqrt{kB_H}}-p.
\qquad}
\tag{HA2}
$$

因此在 $B_H\to0$ 分支，有界 $k$ 的正比例首次命中捕获需要
发散的选择信息。它不否定几何上特别的后选分量存在。

另有不依赖步骤数的累计比较。对任意非负探测源 $g$、任意只由
删除历史决定的有界停止时刻 $T$，

$$
\boxed{\quad
1-\frac{E V_{D_T}(g)}{V_H(g)}
\ \le\ P(S_g\cap U_T\ne\varnothing)\
\le\min\left\{1,\,
2\left[1-\frac{E V_{D_T}(g)}{V_H(g)}\right]\right\}.
\quad}
\tag{HA3}
$$

此处 $S_g$ 始终是原 $H$ 上的单电流奇边分量；
$D_T=H\setminus U_T$ 是真正随机自由余图。
HA3 的下界是已有 vacancy 恒等式；新的上界由逐首次命中归属
求和获得。所有结论均不把后续分量当作原 $H$ 的独立样本。

## 2. 有限实验与过滤信息

令 $D_0=H$。第 $j$ 步在 $D_{j-1}$ 中按真正的
$w_aw_bG_{D_{j-1}}(a,b)/V_{D_{j-1}}(w)$ 抽源，再抽一条有源电流
和一条无源电流，保留包含源标记的完整并图分量 $C_j^{\rm del}$。
置

$$
D_j=D_{j-1}\setminus C_j^{\rm del},\quad
U_j=H\setminus D_j,\quad
v_j=V_{D_j}(w),\quad
\Delta_j=v_{j-1}-v_j.
\tag{HA4}
$$

这是 CD/CF 的原零场删除核 $Q^{\rm aug}_{D_{j-1},w}$。
$\mathcal F_j$ 包含到第 $j$ 步为止的完整保留记录和一个独立
随机种子；不包含探测电流。$D_j$ 因此为 $\mathcal F_j$ 可测。
每个非墓地步骤删掉至少一个正源顶点，故可用确定的
$m=|\{x:w_x>0\}|$ 补齐全历史；源灭绝后均补墓地记录，所有增量
为零。后面的求和均是有限和。

独立原 native 探测法则 $\mathbb Q^{\rm odd}_{H,g}$ 选择
$g_ag_bG_H(a,b)/V_H(g)$ 的有序源对，然后抽一条原有源电流的
奇边边集，保留其 marked 奇边分量 $S_g$。重复源仍保留 marked
分量；它可以包含偶环，孤点也保留。全部未标记奇边背景仍按原
法则求和。定义

$$
\tau_g=\inf\{j\ge1:S_g\cap C_j^{\rm del}\ne\varnothing\}.
\tag{HA5}
$$

若从未命中，置 $\tau_g=\infty$。对 $g=w$，终止时所有正源
顶点被删除，所以 $\tau_w\le m$ 几乎处处。

## 3. 在真实余域上闭合首次命中的代价

### 3.1 原完整 native 记录的单向支配

令 $Z_{\rm ev}(D)$ 为高温奇边偶边界分配函数，边权
$t_e=\tanh\beta_e$。对原完整记录 $r=(a,b,S,\zeta_S)$，

$$
\mathbb Q^{\rm odd}_{H,g}(r)=
\frac{g_ag_b\,t^{\zeta_S}Z_{\rm ev}(H\setminus S)}
     {V_H(g)Z_{\rm ev}(H)}.
\tag{HA6}
$$

固定 $D\subset H$，源在 $D$ 侧按原 $g$ 限制。Phase 1 [R1]
的偶分配函数插入证明给

$$
\frac{Z_{\rm ev}(H\setminus S)}{Z_{\rm ev}(H)}
\le
\frac{Z_{\rm ev}(D\setminus S)}{Z_{\rm ev}(D)},\qquad S\subset D.
$$

因而对每一个完整 inside 记录，

$$
\boxed{\quad
\mathbb Q^{\rm odd}_{H,g}(r)
\le\frac{V_D(g)}{V_H(g)}\,
     \mathbb Q^{\rm odd}_{D,g}(r).
\quad}
\tag{HA7}
$$

这是已有精确记录比较的应用。即使 $g$ 在 $H\setminus D$ 中
有正系数，inside 记录的源都在 $D$，相同因子化仍逐记录成立。
若 $V_D(g)=0$，不存在正质量的 inside 记录，左侧的 inside
子概率为零。

### 3.2 两个同域的已付输入及其归一化

在任意当前有限图 $D$ 中，写
$v=V_D(w)$、$v_g=V_D(g)$。两个独立原有源电流的物理相交概率为

$$
\delta_D(g,w)=
\frac{V_D(g)V_D(w)+2\langle X_gX_w\rangle_D^2
      -\langle X_g^2X_w^2\rangle_D}
     {2V_D(g)V_D(w)}.
\tag{HA8}
$$

仅在两个方差均正时使用此商。以真正
$Q^{\rm aug}_{D,w}$ 抽一条删除分量，定义
$\Delta_D(g)=V_D(g)-V_{D\setminus C^{\rm del}}(g)$。
ADC [P1, (A.7) 第一行] 的分量因子化，对第二源对用原
$g_ag_bG_D(a,b)/V_D(g)$ 求和，消去其真实两点核分母，给

$$
\boxed{\quad
E_{Q^{\rm aug}_{D,w}}\Delta_D(g)
=V_D(g)\delta_D(g,w)
=\frac{-\kappa_D(X_g,X_g,X_w,X_w)}{2V_D(w)}.
\quad}
\tag{HA9}
$$

这里保留的是 $D\setminus C^{\rm del}$ 的真正自由核。
最后一个混合累积量只作为精确表达式；没有假设其一般混合矩差
单调。零剩余探测源时 $\Delta_D(g)=0$，不使用奇异商。

另一输入为 Phase 1 [R2, (1)] 的同域比较：

$$
\theta_D^{\rm na}(g,w):=
(\mathbb Q^{\rm odd}_{D,g}\otimes Q^{\rm aug}_{D,w})
      (S_g\cap C^{\rm del}\ne\varnothing)
\le2\delta_D(g,w)-\delta_D(g,w)^2.
\tag{HA10}
$$

本批完整读取其有限证明。它比较一条 native 分量和一条独立
的同域有源加无源分量。具体地，先给定 native 分量 $S$，记
$\ell=1-V_{D\setminus S}(w)/V_D(w)$、$\rho$ 为条件物理相交概率、
$h$ 为独立同域 augmented 分量命中 $S$ 的概率。其完整记录
分区比 $a,b$ 满足 $0<a\le b\le1$，且
$1-\rho=(1-\ell)E[ab]$、
$1-h=(1-\ell)E[a^2]$。Cauchy 给
$h\le2\rho-\rho^2$，再平均原 native 法则即得 HA10。
墓地分支为 $h=\rho=1$。这个上界不适用于任意两个 augmented
分量，也没有宣称逐固定删集的 $h\le2\ell$。

### 3.3 首次命中的可预测概率质量

置

$$
v_j(g)=V_{D_j}(g),\quad
\Delta_j(g)=v_{j-1}(g)-v_j(g),\quad
\mu_j(g)=E[\Delta_j(g)\mid\mathcal F_{j-1}],\quad
h_j(g)=P(\tau_g=j\mid\mathcal F_{j-1}).
\tag{HA11}
$$

$h_j(g)$ 已对原探测电流平均。它不是进一步条件于
$\{\tau_g\ge j\}$ 的归一化 hazard；后者还含存活概率分母。

固定过去历史。首次命中 $j$ 恰要求
$S_g\subset D_{j-1}$ 且 $S_g\cap C_j^{\rm del}\ne\varnothing$。
先对 native 完整记录用 HA7，再对实际同域删除核积分，得到

$$
\begin{aligned}
h_j(g)
&\le\frac{v_{j-1}(g)}{V_H(g)}
       \theta_{D_{j-1}}^{\rm na}(g,w)\\
&\le\frac1{V_H(g)}
 \left[2\mu_j(g)-\frac{\mu_j(g)^2}{v_{j-1}(g)}\right]
\le\frac{2\mu_j(g)}{V_H(g)}.
\end{aligned}
\tag{HA12}
$$

零剩余方差时三项均取零。这是本稿的主要有限图归属估计。原
全图探测分量没有被直接换成余域分量；只在“此前未命中”的
inside 子概率上使用带有实际方差比的支配。

若 $T$ 为 $\mathcal F_j$ 停止时刻，$\mathbf1_{\{j\le T\}}$
为 $\mathcal F_{j-1}$ 可测。对 HA12 求和、取期望给

$$
P(\tau_g\le T)
\le\frac{2}{V_H(g)}E\sum_{j\le T}\mu_j(g)
=2\left[1-\frac{E V_{D_T}(g)}{V_H(g)}\right].
\tag{HA13}
$$

旧 vacancy 下界可逐固定历史作用于 $U_T$，给相反方向的
系数一估计，于是得到 HA3。这里停止时刻不能读取探测电流。

## 4. 四阶总预算控制稀疏预测选择

CF9–CF11 由已有正六腿恒等式沿真实删除链望远镜求和，已证明

$$
E\sum_{j=1}^m\Delta_j^2\le\frac23K_H.
\tag{HA14}
$$

本批读取其完整推导。这里使用的是 CF 的 $O(K_H)$ 总预算，
而非更早 CD 的 $O(\sqrt{K_H})$ 逐步估计。

若 $0\le g\le w$，自由域单调性使零延拓的
$G_{D_{j-1}}-G_{D_j}$ 逐项非负，故逐路径
$0\le\Delta_j(g)\le\Delta_j$。Jensen 因而给

$$
E\sum_j\mu_j(g)^2\le E\sum_j\Delta_j(g)^2\le\frac23K_H.
\tag{HA15}
$$

这只用非负源与逐项核比较，不需要差矩阵为半正定，也不需要
混合六阶单调性。

令 $a_j\in[0,1]$ 为 $\mathcal F_{j-1}$ 可测选择权重，
$k=E\sum_ja_j$。它可由独立种子实现为随机选择，指示权重是
其特例。HA12 和 Cauchy 给

$$
\begin{aligned}
E[a_{\tau_g}\mathbf1_{\{\tau_g\le m\}}]
&\le\frac{2}{V_H(g)}E\sum_j a_j\mu_j(g)\\
&\le\frac{2}{V_H(g)}
\sqrt{E\sum_ja_j\;E\sum_j\mu_j(g)^2}\\
&\le
\frac{2\sqrt{2kK_H/3}}{V_H(g)}.
\end{aligned}
\tag{HA16}
$$

$g=w$ 时即为 HA1。相应地，可预测的下一步首次命中质量还满足

$$
E\sum_jh_j(w)^2\le\frac83B_H.
\tag{HA17}
$$

HA17 的条件信息只是已见历史；它不控制看完整条历史以后得到的
$P(\tau=j\mid\mathcal F_m)$ 的平方和。

## 5. 原源盒条件化：明确分母与标签费用

取两两不交的源盒 $A_\lambda$，置
$g_\lambda=w\mathbf1_{A_\lambda}$、$\lambda=1,\ldots,J$，

$$
A(D)=\sum_{\lambda=1}^J V_D(g_\lambda),\quad
A_0=A(H)>0,\quad p_{\mathcal A}=A_0/v_0.
\tag{HA18}
$$

按 $V_H(g_\lambda)/A_0$ 抽标签 $L$，再按
$\mathbb Q^{\rm odd}_{H,g_L}$ 抽探测分量。这恰是
$\mathbb Q^{\rm odd}_{H,w}$ 条件于
$\mathcal A=\bigcup_\lambda\{a,b\in A_\lambda\}$ 的法则。
保留的是原 $G_H$ 权重，未把端点改成独立点。

因为
$\sum_\lambda g_\lambda(x)g_\lambda(y)\le w_xw_y$，逐路径有

$$
0\le\Delta_j(A):=A(D_{j-1})-A(D_j)
=\sum_\lambda\Delta_j(g_\lambda)\le\Delta_j.
\tag{HA19}
$$

记 $\mu_j(A)=\sum_\lambda\mu_j(g_\lambda)$。所以

$$
E\sum_j\mu_j(A)^2\le\frac23K_H,\qquad
E\sum_{j,\lambda}\mu_j(g_\lambda)^2\le\frac23K_H.
\tag{HA20}
$$

### 选择策略不读取标签

将 HA12 按初始标签权重求和，初始各 $V_H(g_\lambda)$ 精确消去，
得到 $h_j^{\mathcal A}\le2\mu_j(A)/A_0$。因此

$$
\boxed{\qquad
P(\tau_{\mathcal A}\text{ 被预测选择})
\le 2\sqrt{\frac23}\,
      \frac{\sqrt{kB_H}}{p_{\mathcal A}}.
\qquad}
\tag{HA21}
$$

这里 $k$ 为同一选择策略的期望候选数，不随标签重复计费。

### 选择策略先知道标签

允许每个标签有不同的 $\mathcal F_{j-1}$ 可测权重
$a_j^\lambda$。则实际捕获概率至多

$$
\frac2{A_0}E\sum_{j,\lambda}a_j^\lambda\mu_j(g_\lambda)
\le\frac{2}{A_0}
\sqrt{\left(\sum_\lambda E\sum_ja_j^\lambda\right)
       \frac{2K_H}{3}}.
\tag{HA22}
$$

特别地，每个标签的候选数期望至多 $k$ 时，

$$
\boxed{\qquad
P(\tau_{\mathcal A}\text{ 被已知标签的预测策略捕获})
\le2\sqrt{\frac23}\,
       \frac{\sqrt{JkB_H}}{p_{\mathcal A}}.
\qquad}
\tag{HA23}
$$

标签已经透露原源所在盒，但没有透露精确端点或探测分量。
HA21 不能不付费地用于读取标签的策略；HA23 也没有声明在
进一步读取精确端点或探测电流以后仍保持原预算。

## 6. 完整历史后选：可支付的选择偏差

先取全源探测 $g=w$。令 $I\subset\{1,\ldots,m\}$ 为看完整
删除历史后选出的随机步骤集合；它可使用独立种子，但仍不读取
探测电流。设

$$
r_j=P(j\in I\mid\mathcal F_j),\quad
\alpha_j=P(j\in I\mid\mathcal F_{j-1}),\quad
\bar k=E|I|=E\sum_jr_j=E\sum_j\alpha_j.
\tag{HA24}
$$

由于 $\{\tau=j\}$ 只依赖探测电流及 $\mathcal F_j$，而未来删除
步骤独立于该探测电流，

$$
p:=P(\tau\in I)=E\sum_jr_j\mathbf1_{\{\tau=j\}}.
\tag{HA25}
$$

在“步骤标签与原实验”的不交并空间上，分别以 $r_j$ 和
$\alpha_j$ 为密度定义有限测度 $\mathsf S,\mathsf R$。两者总
质量都为 $\bar k$，且 $\mathsf S\ll\mathsf R$：
条件均值 $\alpha_j=0$ 时 $r_j=0$ 几乎处处。定义

$$
\mathcal I_{\rm sel}:=
E\sum_j r_j\log\frac{r_j}{\alpha_j}
=D(\mathsf S\Vert\mathsf R)\ge0.
\tag{HA26}
$$

采用 $0\log0=0$。这个量度量的是后选如何偏置**当前完整分量
记录在给定过去下的法则**，未来记录已在 $r_j$ 中平均。
它不是未定义的“看过多少数据”。

参考测度的首次命中质量为
$q=E\sum_j\alpha_j\mathbf1_{\{\tau=j\}}$。$\alpha_j$ 可预测，
故 HA1 给

$$
q\le 2\sqrt{\frac23}\sqrt{\bar kB_H}.
\tag{HA27}
$$

对事件 $\{\tau=j\}$ 作二元数据处理，等质量有限测度的 log-sum
不等式给

$$
\begin{aligned}
\mathcal I_{\rm sel}
&\ge p\log(p/q)+(\bar k-p)
       \log\frac{\bar k-p}{\bar k-q}\\
&\ge p\log(p/q)-p.
\end{aligned}
\tag{HA28}
$$

$p>0$ 时 $q>0$；$\bar k=0$ 时 $p=0$。代入 HA27 得 HA2。
若 $p\ge p_*>0$ 且 $\bar k\le k_0<\infty$，则
$\mathcal I_{\rm sel}\ge(p_*/2)\log(1/B_H)-O_{p_*,k_0}(1)$。
反过来，若逐记录有 $r_j\le L\alpha_j$，则

$$
\boxed{\qquad
P(\tau\in I)\le
2L\sqrt{\frac23}\sqrt{\bar kB_H}.
\qquad}
\tag{HA29}
$$

这些是允许完整历史后选的结论；没有把后选伪装成可预测。
若恰选一个完整历史可测的索引 $J_*$，链式法则还给
$\mathcal I_{\rm sel}\le H(J_*\mid\mathcal F_0)$。
证明是把 HA26 每一步的一个标签项补成
$I(J_*;\mathcal F_j\mid\mathcal F_{j-1})$，其余标签的条件平均
贡献非负，再望远镜求和。因此正捕获还要求索引熵发散，
但索引可以有很多可能取值，故不排除最终只保留一条分量。

对 §5 中不读取源盒标签的混合探测，同一证明只需将 HA27 换成
$q\le2\sqrt{2/3}\sqrt{\bar kB_H}/p_{\mathcal A}$。
这里的捕获质量与选择信息均在该真正原条件源实验中定义。

## 7. 与实际中观空间命中的合并

现在回到规定的三维临界模型，以无限态方差归一化 $w_R$。
记 $\eta_R$、$\chi_R$、$B_R$ 如 SG。先在有限自由 $H$ 中运行
CD 的 $N_R=\lceil W_R^2\eta_R\rceil$ 步，再抽独立原探测电流。
不预设无限域完整删除链的唯一性。

在固定正源核心中，采用 SG 的源盒 $A_\lambda=\Lambda_\ell(z_\lambda)$
及窗口 $B_\lambda=\Lambda_{M_0\ell}(z_\lambda)$，$M_0$ 固定且
原分量退出概率 $e_{M_0}\le1/16$。有

$$
J\asymp_f(R/\ell)^3,\qquad
p_\ell\asymp_f\chi_\ell/\chi_R,\qquad
\eta_R/p_\ell\longrightarrow0
\tag{HA30}
$$

时，SG 的同一原条件源实验还给

$$
\boxed{\quad
P\{S\subset B_L,\ a,b\notin U_{N_R},\
       \tau_{\mathcal A}\le N_R\mid\mathcal A\}
\ge1-e_{M_0}-C_f\eta_R/p_\ell.
\quad}
\tag{HA31}
$$

这是 SG22–SG23 的同一证明中保留整分量不退出事件：原探测
分量避开 $U_{N_R}$ 的质量由真实余图方差支付，退出窗口由 NW
支付，源端点被删由 CD 的原行预算支付。没有对旧 SG 重作检查。
HA31 中的**第一次**相交必发生于对应中观窗口，故下面的首次
归属限制确实作用在已证明的局部几何命中上。

### 一组无额外临界指数假设的具体尺度

沿可能的 $B_R\to0$ 分支，取

$$
h_R=\max\{\eta_R^\alpha,B_R^\beta\},\qquad
\ell_R=\lceil Rh_R\rceil,\qquad
0<\alpha<1/2.
\tag{HA32}
$$

若 $\beta>0$，则 $h_R\to0$。SG 所用已付下界
$\eta_R\ge c_fR^{-5/6}$ 保证 $\ell_R\to\infty$。
ADC 滑动红外界给

$$
p_{\ell_R}\ge c_fh_R^2,\qquad
\eta_R/p_{\ell_R}\le C_f\eta_R^{1-2\alpha}\to0.
\tag{HA33}
$$

因此 HA31 的原局部首次命中概率至少为 $15/16-o(1)$。
另一方面，不读取标签时，任意预测候选策略满足

$$
P(\tau_{\mathcal A}\text{ 被捕获}\mid\mathcal A)
\le C_f\sqrt{k}\,B_R^{\,1/2-2\beta},
\qquad 0<\beta<1/4.
\tag{HA34}
$$

要捕获固定正比例，必须
$k\ge c_fp_\ell^2/B_R\ge c_f B_R^{4\beta-1}\to\infty$。
若策略先知道源盒标签，$J\le C_fh_R^{-3}$ 和 HA23 给

$$
P(\tau_{\mathcal A}\text{ 被捕获}\mid\mathcal A)
\le C_f\sqrt{k}\,B_R^{(1-7\beta)/2},
\qquad 0<\beta<1/7.
\tag{HA35}
$$

于是此较强信息策略仍需
$k\ge c_fp_\ell^2/(JB_R)\ge c_fB_R^{7\beta-1}\to\infty$。
$\beta$ 可取任意固定小正数，但不令常数依赖一个未说明的
随尺度变化的 $\beta$。

这些是原临界模型在消失 Binder 分支上必须满足的限制，不是
另外构造的图模型。取固定 $R$ 先耗尽 $H$，有 $v_0\to1$、
$B_H\to B_R$；源对事件的实际分母也按此顺序收敛。所有有限
选择不等式对外盒中的完整历史成立，随后才让 $R\to\infty$。
没有把当前余域的相关函数替成原 $G$。

## 8. 尚缺的压缩机制与精确边界

本稿的新约束是：SG 已得到的大量局部 native 命中，在可能的
Gaussian 分支上，不能通过少量**可预测候选步骤的首次接触**
承担。对真正后选，HA26–HA29 给出了可以突破这个限制所需的
选择偏差成本。该成本尚无小量上界，所以不能据此否定后选压缩。

以下更强说法没有得到证明。

- HA1、HA21、HA23 只计第一次碰到整个删除历史的分量。若探测
  分量已经碰过先前删集，后来又碰一条被选分量，HA7 的 inside
  支配不再适用。本稿不控制这种重访，也不声称少量晚期分量
  不能承接许多已经发生首次命中的探测分量。
- HA1 的选择在抽取该分量之前决定；HA29 才允许看完整历史后选，
  并须支付似然偏差 $L$ 或 HA28 的信息量。不能用后选索引的
  个数替代预测候选的个数。
- 策略不读取独立 native 探测分量；读取具体源盒已在 HA23
  计费。进一步允许精确端点或探测电流参与选择，需要另作
  对应的条件法则比较。
- $\mu_j(g)$ 的闭合使用原 mixed-source switching 恒等式；
  HA15、HA20 只用非负源的逐项支配。没有假设一般带符号混合
  累积量、混合矩差或删图矩阵满足额外单调性。
- 没有将局部二维内容改称 Green 容量，也没有从这些首次归属
  界推出两个独立原有源电流的正相交概率。

可继续的具体缺口因此更窄：要把集体屏蔽压到少数分量，需要
证明一种付得起的几何后选，或者控制已经首次命中过的原探测
分量在后续余域中的重访。后者须保留多端口及真正删边核，
不能返回 CB 所排除的完整外部揭示有界归一化假设。原题的
正 Binder、完整缩放极限和共形义务仍未解决。

## 来源及新增部分

- **[P1]** Aizenman–Duminil-Copin,
  [*Marginal triviality of the scaling limits of critical 4D Ising and
  $\phi^4_4$ models*](https://arxiv.org/html/1912.07973v4)，
  Appendix A，Lemma A.1 与 (A.7) 第一行。本批公开原文核对
  有限分量因子化及真实余图相关分母。Theorem 5.6 的滑动红外
  范围已于 SG 核对，此处只沿用该已付输入。
- **[R1]** Phase 1
  [native-component-finite-volume-localization.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md)，
  blob 7884d5518d30a644b4882b25fff05251cf61dc5a。本批读取所用
  完整有限证明；(3)–(6) 是 HA6–HA7 的已有记录因子化与插入比较。
- **[R2]** Phase 1
  [native-augmented-collision.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md)，
  blob 2054dd3117b45bc616415c53e01df5fb7f92c416。本批完整读取；
  (1)、(4)–(10) 给 HA10，保留 native 与 augmented 两种法则。
  未采用其后额外两侧纯幂假设下的质量或边界推论。
- **[R3]** Phase 1
  [source-cluster-collision.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md)，
  blob c7a751dc3f1f1d6d0ebea038ee4ec78cb8d7648a。其 (13) 记录
  已有 source-weighted 删除恒等式；本稿 HA9 明写两个不同非负
  源的求和，仍是相同的 primary switching。
- 本单元 [cascade-field-stability.md](cascade-field-stability.md)
  CF9–CF11，所用完整四阶望远镜预算已读取；以及
  [native-screening-geometry.md](native-screening-geometry.md)
  SG20–SG23 的原源盒条件化与局部命中、
  [current-deletion-flow.md](current-deletion-flow.md) 的实际链和
  原行删源预算。

本批新增部分为 HA12–HA13 的实际历史首次归属、HA16–HA23 的
稀疏候选及标签预算、HA24–HA29 的后选偏差，以及 HA31–HA35
与原临界空间命中的组合。未用数值检验代替证明；上述旧稿的
审查标签不充当新增结论的独立认证。
