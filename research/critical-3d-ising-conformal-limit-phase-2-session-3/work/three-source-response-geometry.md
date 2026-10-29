# 实际三源 pin 响应的所有两坐标边缘与相对空间剥离

日期：2026-10-28（America/Los_Angeles；UTC 为 2026-10-29）。
第十批起点 main@5ac7ff843f664eb4213c0999b180b8ca491448d2；
完整重读本单元 ENTRY.md。本文为作者探索性推导，不是独立复核
或文献首创声明；其他 unit 只读。

## 结果与范围

本文控制 [ML][ML] 保留的三个**真实物理位置**：初始 current
有序源对 $(x,y)$，以及响应选择的实际普通 pin 到达位置 $k$。
第三位置不由辅助删除标签代替，也不通过一个未证明的生产
位置耦合来定义。

记 $p_i=w_i\mu_H(X\sigma_i)$。对普通 Poisson 时间 $T$ 的
未归一化真实非线性三源响应 $\mathcal R_T^0$，任意两坐标
投影都满足

$$
(\mathcal R_T^0)^{ab}(i,j)\le T^2p_ip_j,
\qquad 1\le a<b\le3.
$$

对恰好 $N$ 次 ordinary iid 访问，则相应上界为
$N(N-1)p_ip_j/W^2$。特别是到达位置与任一初始源之间也有
同一个 product bound。它不要求两个实际位置独立。

原临界固定光滑源在固定正时间已捕获 $cB_R$ 的真实非线性
质量。因此三个真实位置的任何近对概率满足

$$
\Pr\!\left(\min_{a<b}\|X_a-X_b\|_\infty\le r\right)
\le C_{f,T}\frac{(r+1)^3}{R^3B_R}
\le C_{f,T}\frac{(r+1)^3\eta_R^2}{\chi_R}.
$$

取 $r_R=\lfloor\chi_R^{1/3}\rfloor$，右侧为 $O_{f,T}(\eta_R^2)$，
所以三个位置两两在这个增长尺度上分离。该结论也保留到 ML
的完整 current 终点反馈子实验：直接用正测度支配转移，仍为
$O(\eta_R^2)$，不需要加上一般 TV 转移的 $O(M_R)$ 误差。

这是原条件 Ising 张量、原源权重、普通 pin 输入上的空间结论。
半径仍为 $o(R)$；本文不给指定分离宏观盒正质量，也不证明
$B_R$ 的正下界。

## 1. 有限原图与真正的三源响应 measure

固定有限自由零场铁磁 Ising 图 $H$，所有耦合非负且有限。
取非零非负源，省略零权位置：

$$
\begin{gathered}
X=\sum_iw_i\sigma_i,\qquad
v=\mu_HX^2>0,\qquad W=\sum_iw_i,\\
G_{ij}=\mu_H(\sigma_i\sigma_j),\qquad
c_i=\mu_H(X\sigma_i),\qquad
M=\max_{w_i>0}c_i,\qquad p_i=w_ic_i,\qquad\sum_ip_i=v.
\end{gathered}
\tag{TG1}
$$

对正 pin 集 $A$，令 $\mu_A=\mu_H(\cdot\mid\sigma_A=+)$，并写

$$
\begin{gathered}
m_i^A=\mu_A\sigma_i,\qquad
C_{ij}^A=\operatorname{Cov}_{\mu_A}(\sigma_i,\sigma_j),\\
q_{ijk}(A)=-\kappa_{3,\mu_A}(\sigma_i,\sigma_j,\sigma_k)\ge0,
\qquad r_k^A=1+m_k^A.
\end{gathered}
\tag{TG2}
$$

GHS、FKG 及硬 pin 极限给
$0\le C_{ij}^A\le G_{ij}$。若某一槽已经 pinned，则三阶
cumulant 为零；所有重复位置仍保留。

ordinary Poisson pin 集 $A_t$ 的各位置出生率为 $w_i$，其边缘
为 $Q_t^0=\bigotimes_i\operatorname{Bernoulli}(1-e^{-tw_i})$。
定义未归一化正三源时间 measure

$$
\boxed{
\mathcal R_T^0(dt,dA,i,j,k)
=\mathbf1_{\{0\le t\le T\}}
 w_iw_jw_k\frac{q_{ijk}(A)}{r_k^A}\,Q_t^0(dA)\,dt.
}
\tag{TG3}
$$

它的总质量是实际累计 compensated 非线性预算
$\mathscr I_H^0(T)$。到达 $k$ 之前的背景使用 $A_t$；若 $k$
已经在其中，TG2 为零，所以重复 Poisson 访问得到正确的零增量。
TG3 正是 ML14 的三源时间投影，未使用磁场生成的 record law。

ordinary iid 列表的每个位置 law 为 $w_k/W$。写
$A_n=\{I_1,\ldots,I_n\}$。其前 $N$ 次访问对应

$$
\boxed{
\mathcal R_N^{\rm iid}(n,i,j,k)
=\mathbf1_{\{1\le n\le N\}}
\frac{w_iw_jw_k}{W}
E_{\rm iid}\frac{q_{ijk}(A_{n-1})}{r_k^{A_{n-1}}}.
}
\tag{TG4}
$$

这里 $k$ 是实际第 $n$ 个到达位置，背景 law 是前 $n-1$ 次
原 iid 访问产生的 law。总质量为 $\mathscr I_H(N)$。还可以
保留条件背景或完整历史，而不改变以下投影上界。

## 2. 正场三阶核的逐项上界

对任意非负外场，或任意正 pin 背景，都有

$$
\boxed{
0\le q_{ijk}
\le2\min\{m_i C_{jk},\ m_j C_{ik},\ m_k C_{ij}\}.
}
\tag{TG5}
$$

下面写出使用的准确零场配对式。有限零场铁磁图上的 switching
表示，[Aizenman–Duminil-Copin, §3.1–3.2, (3.7)、(3.11)][ADC]，
给任意配对 $ab\mid cd$ 的

$$
0\le D_4(a,b,c,d):=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
\le2G_{ab}G_{cd}.
\tag{TG6}
$$

不同位置时，右侧的精确表示为 $2G_{ab}G_{cd}$ 乘以相应
双电流连接事件的概率。重复位置按 $\sigma_i^2=1$ 直接处理；
例如 $D_4(i,i,j,k)=2G_{ij}G_{ik}$，另一配对所需的
$G_{ij}G_{ik}\le G_{jk}$ 是 GKS。因此 TG6 包括这里需要的
全部重复标签。没有从 PSD 矩阵推断这个逐项上界。

把非负场实现为零场扩展图上到一个 ghost 自旋 $g$ 的非负
耦合，再条件 $\sigma_g=+$。在该扩展图中

$$
G^g_{ig}=m_i,\qquad G^g_{jk}=C_{jk}+m_jm_k,\qquad
D_4^g(i,j,k,g)=q_{ijk}+2m_im_jm_k.
\tag{TG7}
$$

最后一式直接展开四点零场 cumulant 与三点条件 cumulant
得到。对 TG6 选配对 $ig\mid jk$，便有

$$
q_{ijk}+2m_im_jm_k
\le2m_i(C_{jk}+m_jm_k).
$$

两侧相同的秩一均值项准确相消，给出 $q_{ijk}\le2m_iC_{jk}$。
轮换三个位置得到 TG5。硬 pins 先用有限 ghost 耦合证明，
再取耦合趋于无穷；有限图矩连续，所以所有不等式通过极限。
非负性仍来自 GHS，不是从上述上界反推。

## 3. 普通输入的均值预算与带到达时间的核

添加一次 pin $\ell$ 的二元条件公式给

$$
m_i^{A+\ell}-m_i^A
=\frac{C_{i\ell}^A}{1+m_\ell^A}
\in[0,G_{i\ell}].
$$

因此，对原 Poisson 和 iid 输入分别有

$$
\boxed{
E_{Q_t^0}m_i^A\le t c_i,\qquad
E_{\rm iid}m_i^{A_n}\le\frac nW c_i.
}
\tag{TG8}
$$

Poisson 情形把均值的出生生成元界为
$\sum_\ell w_\ell G_{i\ell}=c_i$ 后积分；iid 情形每一步的
条件期望增量至多 $c_i/W$。初始零场均值为零。这个证明保留
重复访问，不要求不同 pin 位置的条件 Ising 影响独立。

结合 TG5、$r_k\ge1$ 和 $C^A\le G$，得到逐三位置时间核界

$$
\boxed{
\frac{d\mathcal R_T^0}{dt}(i,j,k)
\le 2t\,w_iw_jw_k
  \min\{c_iG_{jk},\ c_jG_{ik},\ c_kG_{ij}\},
\qquad 0\le t\le T.
}
\tag{TG9}
$$

这里积分掉了 pin 背景，但没有积分到达时刻。相应地，TG4 的
第 $n$ 次访问原子满足

$$
\boxed{
\mathcal R_N^{\rm iid}(n,i,j,k)
\le\frac{2(n-1)}{W^2}\,w_iw_jw_k
  \min\{c_iG_{jk},\ c_jG_{ik},\ c_kG_{ij}\}.
}
\tag{TG10}
$$

首个 pin 的三阶响应严格为零；没有把它当作正的二阶时间项。

### 所有三种两坐标投影

令 $\mathcal R^{ab}$ 表示保留第 $a,b$ 个真实位置、对第三槽
求和的 measure。比如固定 $(i,k)$，用 TG5 的
$q_{ijk}\le2m_kC_{ij}$，对 $j$ 求和后
$\sum_jw_jC_{ij}\le c_i$。TG8 给
$\sum_j w_iw_jw_kE(q_{ijk}/r_k)\le2t p_ip_k$。
固定 $(i,j)$ 时改用 $q_{ijk}\le2m_jC_{ik}$；另一对同理。
所以

$$
\boxed{
\begin{aligned}
\frac{d(\mathcal R_T^0)^{ab}}{dt}(i,j)&\le2t p_ip_j,\\
(\mathcal R_N^{\rm iid})^{ab}(n,i,j)&\le
                      \frac{2(n-1)}{W^2}p_ip_j,
\qquad 1\le a<b\le3.
\end{aligned}}
\tag{TG11}
$$

积分或求和得到有限图主投影界

$$
\boxed{
(\mathcal R_T^0)^{ab}(i,j)\le T^2p_ip_j,
\qquad
(\mathcal R_N^{\rm iid})^{ab}(i,j)
\le\frac{N(N-1)}{W^2}p_ip_j.
}
\tag{TG12}
$$

任意非负 pair mask 都可乘入。也可先把时间限制在 Borel 集
$J\subset[0,T]$，将 $T^2$ 换成 $\int_J2t\,dt$；iid 的
任意访问编号子集对应 $\sum_{n\in J}2(n-1)/W^2$。因此到达
时间标签可以与空间标签同时保留。

若定义去掉 $r_k$ 分母的 uncompensated 三源 measure，同一
证明和同一上界仍成立；它的总质量至少是 compensated 质量。
这只说明其空间剥离也成立，不在此推断两者的相对 TV 接近。

## 4. 有限图上的通用近对与相关重叠预算

记 $Z_1,Z_2,Z_3$ 为三个真实位置。对任意对称关系
$E\subset S^2$，三对的并集界与 TG12 给

$$
\boxed{
\begin{aligned}
\mathcal R_T^0(\exists a<b:(Z_a,Z_b)\in E)
 &\le3T^2\sum_{(i,j)\in E}p_ip_j,\\
\mathcal R_N^{\rm iid}(\exists a<b:(Z_a,Z_b)\in E)
 &\le\frac{3N(N-1)}{W^2}\sum_{(i,j)\in E}p_ip_j.
\end{aligned}}
\tag{TG13}
$$

没有把三个实际位置替换为独立取样；乘积只用于确定性的
投影上界。所有相等或重复位置都包含在 $E$ 的对角里。

另有 $\sum_{ij}G_{ij}p_ip_j\le M^2v$，因为
$c_ic_j\le M^2$、$\sum_{ij}w_iw_jG_{ij}=v$。故对每一真实
位置对

$$
\boxed{
\int G(Z_a,Z_b)\,d\mathcal R_T^0\le T^2M^2v,
\quad
\int G(Z_a,Z_b)\,d\mathcal R_N^{\rm iid}
\le\frac{N(N-1)}{W^2}M^2v.
}
\tag{TG14}
$$

这个预算使用原零场相关，而不是 pin 背景内已经被压低的
相关。因此后面的低相关结论仍有原模型的空间含义。

## 5. 原临界固定光滑源：三个真实位置的相对剥离

现在固定规定的三维临界最近邻自由态 $\mu$，以及一个固定
非零、非负紧支光滑 $f$。不改变 source profile，令

$$
\begin{gathered}
V_R=\mu\!\left(\sum_i f(i/R)\sigma_i\right)^2,\qquad
w_{R,i}=f(i/R)/\sqrt{V_R},\qquad X_R=\sum_iw_{R,i}\sigma_i,\\
\mu X_R^2=1,\qquad B_R=-\kappa_4(X_R),\qquad
c_{R,i}=\mu(X_R\sigma_i),\qquad p_{R,i}=w_{R,i}c_{R,i},\\
\chi_R=\sum_{\|z\|_\infty\le R}G(0,z),\qquad
\eta_R=m_c(W_R\|w_R\|_\infty)\longrightarrow0.
\end{gathered}
\tag{TG15}
$$

采用已发表 [SS8–SS13][SS]、[PE12][PE] 的同源全尺度结果：

$$
\begin{gathered}
\sum_i p_{R,i}=1,\qquad \sup_i p_{R,i}\le C_fR^{-3},\qquad
W_R^2\asymp_f R^3/\chi_R,\\
B_RW_R^2\eta_R^2\ge3/8,\qquad
\frac1{R^3B_R}\le C_f\frac{\eta_R^2}{\chi_R},\qquad
\frac{M_R^2}{B_R}\le C_f\eta_R^2\longrightarrow0.
\end{gathered}
\tag{TG16}
$$

先固定 $R$，在自由外盒 $H$ 中保持这些无限态原系数。此时
$p_{H,R}(i)\le p_{R,i}$，因为 $G_H\le G$；所以 TG13 的空间
上界对所有足够包含源支撑的外盒统一成立。固定源 pin 条件
矩收敛，按 ML/FP 的耗尽论证，真实三源 response measure
在无限态有明确的有限源定义。之后才令 $R\to\infty$。

### 分母是实际已付的非线性质量

对每个固定 $T>0$，RP–FP 已给
$\mathscr I_R^0(T)\ge c_TB_R$。具体在 $0<T\le1$ 用 RP19
可取充分大尺度的 $c_T=T^2/32$；$T>1$ 则使用实际累计非线性
预算随时间增加及时间一的下界。

对 $N_R=\lceil TW_R\rceil$，也有
$\mathscr I_R(N_R)\ge c'_TB_R$。为给出准确的普通 iid
量词，可取独立 $L\sim\operatorname{Poisson}(TW_R/2)$：累计
非线性预算逐列表随访问数增加，且每条列表总量至多一，所以

$$
\mathscr I_R(N_R)
\ge\mathscr I_R^0(T/2)-P(L>N_R).
$$

尾概率至多 $e^{-(\log2-1/2)TW_R}$，而 TG16 给
$1/B_R\le(8/3)W_R^2\eta_R^2$，因此该尾除以 $B_R$ 仍趋零。
这只用于支付固定正 $T$ 的分母；空间上界 TG10–TG14 对每个
有限 $N$ 都精确成立，不依赖这个近似。

令 $\widehat{\mathcal R}_{R,T}$ 表示 Poisson 时间 $T$，或
iid 前缀 $\lceil TW_R\rceil$ 的实际三源 measure 除以其正
总质量。每个 $\ell^\infty$ 球至多包含 $(2\lfloor r\rfloor+1)^3$
个格点，故 TG13、TG16 和上述分母下界给

$$
\boxed{
\widehat{\mathcal R}_{R,T}
 \left(\min_{a<b}\|Z_a-Z_b\|_\infty\le r\right)
\le C_{f,T}\frac{(r+1)^3}{R^3B_R}
\le C_{f,T}\frac{(r+1)^3\eta_R^2}{\chi_R}.
}
\tag{TG17}
$$

对所有 $r\ge0$ 成立，右侧可截到一；常数与充分大尺度阈值
可以依赖固定 $f,T$。因此

$$
\boxed{
r_R=\lfloor\chi_R^{1/3}\rfloor,\qquad
\widehat{\mathcal R}_{R,T}
 \left(\min_{a<b}\|Z_a-Z_b\|_\infty\le r_R\right)
\le C_{f,T}\eta_R^2\longrightarrow0.
}
\tag{TG18}
$$

$\chi_R\to\infty$，而已有 $\chi_R\le CR^2$ 保证 $r_R=o(R)$。
所以这是增长的原格点尺度上的三位置分离，不是宏观固定距离。
更一般地，只要 $(r_R+1)^3\eta_R^2/\chi_R\to0$，TG17 就给
相对剥离，无须另加点态临界指数。

TG14 则给同时适用于三个真实位置对的原相关预算

$$
\boxed{
E_{\widehat{\mathcal R}_{R,T}}G(Z_a,Z_b)
\le C_{f,T}\frac{M_R^2}{B_R}
\le C_{f,T}\eta_R^2\longrightarrow0.
}
\tag{TG19}
$$

例如阈值 $\varepsilon_R>0$ 满足
$\eta_R^2/\varepsilon_R\to0$ 时，任一对原相关超过
$\varepsilon_R$ 的概率趋零。TG17 的空间尺度无需通过这个
相关阈值推导，不要求点态 $G$ 的下幂律。

### 已付增长时钟的同一几何结论

Poisson 版本还保留一个方便的时间一致性。若同源时刻 $T_R>0$
满足 $b_RT_R^2/4<1$ 且 RP19 的括号有统一正下界，即

$$
2T_RM_R+q(b_RT_R^2/4)+\zeta_R\le1-\varepsilon,
\qquad \varepsilon>0,
$$

则其实际质量及纯反馈质量均至少为
$\varepsilon B_RT_R^2/16$。这里 $q,\zeta$ 是 RP 的已定义量，
$b_R$ 是最大逆平方 Lee–Yang 零点参数。TG12 的 $T_R^2$
与该下界抵消，故 TG17–TG19 对这个时钟继续成立，常数改为
依赖 $f,\varepsilon$。

一个已付的充分窗口是 $b_RT_R^2\le1/4$、$T_RM_R\to0$；
它包括 RP31 的 $T_R=c/\sqrt{b_R}$、$0<c\le1/2$。同一
RP31 的 iid 前缀下界与 TG12 也给该 root clock 的 iid
结论。所有时钟在固定 $R$ 的外盒耗尽时固定，随后才让 $R$
增加。这里没有因时钟可能增长而声称固定时间正幅度。

## 6. 保留完整 current 的终点反馈实验

使用 ML 已定义的同一个扩展空间：原 sourced-plus-vacuum
完整电流记录及有序标记 $(x,y)$、整个普通输入历史、独立
指数阈值、实际选择的到达编号和位置 $k$。令 $\mathsf L$
为 ML direct-only thinning 的非线性 lift，$\mathsf P$ 为
终点避免 $C$ 的纯反馈子测度。ML13–ML15 的精确式是

$$
\mathsf P=\mathbf1_{\{C\cap A_{\rm terminal}=\varnothing\}}
               \mathsf L\le\mathsf L,\qquad
v\mathsf L\big|_{\text{三位置、时间}}=\mathcal R,\qquad
v\mathsf P(1)=\Phi.
\tag{TG20}
$$

本稿未改这个 current lift，尤其没有把辅助删除源标记当作
$k$。由 TG20，任意近对事件的**未归一化**纯反馈质量直接
被 TG13 支配。固定正时间或固定正 $T$ 的 iid 前缀中，
PM15 与已付的 $c_TB_R$ 下界给 $\Phi\ge c''_TB_R$，所以

$$
\boxed{
\Pr_{\mathsf P/\mathsf P(1)}
 \left(\min_{a<b}\|Z_a-Z_b\|_\infty\le r_R\right)
\le C_{f,T}\eta_R^2\longrightarrow0,
\qquad r_R=\lfloor\chi_R^{1/3}\rfloor.
}
\tag{TG21}
$$

同样，三个位置对各自的原 $G$ 平均都为 $O_{f,T}(\eta_R^2)$。
由于这里用正测度支配，误差中没有额外的 $O(M_R)$。整个
current 与完整历史仍被保留；只是写出的事件依赖三个物理
位置。给事件再乘一个 $[0,1]$ 的其他 current 或历史 mask，
未归一化上界保持。若要进一步归一化该额外 mask，仍须另外
支付它的正质量，不能由边缘上界自动获得。

在 $\mathsf P$ 下 $x,y\in C$，实际到达 $k\in A_{\rm terminal}$
而 $C\cap A_{\rm terminal}=\varnothing$。因此 TG21 给原分量
直径至少 $r_R$，同时实际响应到达位置在分量之外，并与两
个初始标记各距至少 $r_R$，概率趋于一。它**不**说明
$\operatorname{dist}(k,C)>r_R$：$k$ 仍可能靠近分量的其他
顶点或边界。

若希望直接在归一化的真实非线性 lift $\widehat{\mathsf L}$
下同时陈述完整终点 avoidance 和三位置分离，ML26/PM15
另外支付命中终点的质量。因此固定正时间窗内

$$
\boxed{
\Pr_{\widehat{\mathsf L}}
 \left(C\cap A_{\rm terminal}\ne\varnothing
       \ \text{或}\ 
       \min_{a<b}\|Z_a-Z_b\|_\infty\le r_R\right)
\le C_{f,T}(M_R+\eta_R^2)\longrightarrow0.
}
\tag{TG22}
$$

这里 $M_R^2/B_R\le C_f\eta_R^2$ 已用 TG16 支付。
TG21 与 TG22 保留各自的速率，不把一般 TV 误差重复加入
已有更强正支配的近对上界。

## 7. 来源、已读范围与未解决的宏观部分

- 一手 [Aizenman–Duminil-Copin, arXiv:1912.07973v4][ADC]，
  本批打开 §3.1–3.2，尤其 (3.7)、(3.11)：只采用有限图
  switching 所给的零场配对上界 TG6，不采用该文的四维
  临界结论。重复标签另由 TG6 后的代数/GKS 说明处理。
- [ML1–ML27][ML]：上一批已发表的正确三源张量边缘、
  完整标记 lift、终点反馈的限制关系及其准确归一化范围。
  TG3–TG4 始终使用其实际第三到达位置，不使用 ML18 的
  两个辅助删除标签。
- [PM5–PM15][PM]：上一批已读的实际非线性预算与纯反馈
  差额，以及固定正时间的相对 $o(B_R)$ 支付，用于 TG20–TG22
  的终点质量和 avoidance。本文不从 PM 的生产 pair 分离
  推出三源几何；TG5–TG12 直接控制原三源 kernel 的全部
  三种投影，因此不需要生产 pair 与响应位置的未知耦合。
- [SS8–SS13][SS]：本批重新定位实际采用的正定块和结论
  $\sup_i p_{R,i}\le C_fR^{-3}$、$V_R\asymp_fR^3\chi_R$；
  不重做其既有证明。[PE12、PE20–PE21][PE] 的原磁化连续性
  与先前静态四亏损/单 pin 几何仍按旧归属使用。本文新增
  应用在完整普通多 pin 历史的真实三源响应。
- [RP19、RP29、RP31、RP33][RP]、[FP17–FP20][FP]：同一
  权重的固定时间及 root clock 响应下界、有限源耗尽。没有
  在 pin 背景、补集或响应选择后重新归一化 source。

TG5 的 ghost 三阶上界本身是零场配对界的直接后果，本文不为
它作独立的新颖性主张。新增的研究结果是：在原普通输入下
平均后，所有三种真实两位置投影具有时间分辨的同一 product
envelope，且已有 Binder 级响应质量使它成为一个相对空间
剥离定理，连同完整 current 终点反馈一起保留。

对固定宏观半径 $r=\varepsilon R$，TG17 仍含
$C_{f,T}\varepsilon^3/B_R$；在允许 $B_R\to0$ 的分支，不能
据此得到固定正宏观距离的相对控制。本文也没有给一个指定
宏观三盒组合正质量，没有建立 native 奇边 current 的几何
下界，没有证明原题的非高斯幅度或完整共形标度极限。

[ADC]: https://arxiv.org/html/1912.07973v4#S3
[ML]: marked-pin-lift.md
[PM]: pin-production-measure.md
[SS]: source-separation.md
[PE]: pin-evolution.md
[RP]: relative-pin-transport.md
[FP]: pin-forcing-persistence.md
