# 支付随机 pin 的记录选择项：后验鞅与完整非线性方差预算

日期：2026-10-29。研究基线：ising-model-cache/main，
39a4810d2c907ef780a912477bb43278d53adcad。
状态：本批作者完整推导；未安排独立复核。
本稿继续 [pin-evolution.md](pin-evolution.md) 的 PE42–PE48，
不修改其历史文本。保持原三维临界模型、原自由态、固定非负剖面及
实际方差归一化。

## 结果

本稿证明，随机 plus pin 演化中的记录选择成本可以支付。
对任意非负有限源，定义详见下节；已有选择项
$J_t=-\operatorname{Cov}_{\pi_t}(m_A,v_A)\ge0$ 满足

$$
\boxed{
r_T+2\int_0^TJ_t\,dt\le M F'(T),
\qquad r_T=\operatorname{Var}_{\pi_T}(m_A).
}
\tag{PS1}
$$

因而纯条件第三累积量响应
$\mathcal N(T)=\int_0^T\mathbb E_{\pi_t}[-\kappa_{3,\mu_A}(X)]\,dt$
逼近实际外场的方差损失，且有确定性误差

$$
\boxed{
v-v_T-\frac32M F'(T)
\le\mathcal N(T)
\le v-v_T+M F'(T),\qquad v_T=F''(T).
}
\tag{PS2}
$$

此前 PE46 中需要保留的非负记录选择项，在实际临界增长时刻
$T_R=4W_Rm_c(W_R\|w_R\|_\infty)$ 上只有 $o(1)$ 总成本。
由此获得同一时刻的纯非线性响应下界
$\mathcal N_R(T_R)\ge3/4-o(1)$。

进一步，取完全明确的时间

$$
T_R^\star=W_R\asymp_f(R^3/\chi_R)^{1/2}.
\tag{PS3}
$$

此时各格点的实际外场趋零，pin 记录的体积密度也趋零，而
$\mathcal N_R(T_R^\star)\to1$。对每个固定 $R$ 再将整个 pin
演化积分到无穷，有精确非负预算分解；其纯非线性部分趋于一，
回归与记录选择两部分的总和趋于零。

方法不是假设记录均值的偏度为负。固定一个终点外场，逐步揭示
plus pin 记录，得到带有剩余非负场的真实后验鞅。GHS 与 FKG 给
记录均值第三累积量的单侧上界
$\kappa_{3,\pi_t}(m_A)\le M r_t$，进而支付 PS1。
同一个鞅还将 quenched 观测集中范围从 $t_RM_R\to0$ 扩大到
$t_R\|w_R\|_\infty\to0$。

这些结果没有把增长时间换成固定时间。正 Binder 振幅、固定正宏观
四源相互作用、固定纯幂归一化及完整共形极限仍未由本稿建立。

## 1. 有限源及已有精确演化

先取任意有限零场铁磁 Ising 图及非零非负有限源 $w$。
其后可在固定源下耗尽自由盒，得到原无限自由态中的同样结论。
记

$$
\begin{gathered}
S=\{i:w_i>0\},\quad X=\sum_{i\in S}w_i\sigma_i,
\quad W=\sum_iw_i,\quad v=\mu X^2,\\
c_i=\mu(X\sigma_i),\quad M=\max_{i\in S}c_i>0,
\quad F(t)=\log\mu e^{tX},\quad \mu_t=e^{tX-F(t)}\mu,\\
m_t=F'(t),\qquad v_t=F''(t).
\end{gathered}
\tag{PS4}
$$

磁场参数是指数中的无量纲系数。
对 $A\subset S$ 和 $h\ge0$ 定义真实条件外场律

$$
\mu_{A,h}(d\sigma)=
\frac{\mathbf1_{\{\sigma_A=+\}}e^{hX}\mu(d\sigma)}
     {\mu(\mathbf1_{\{\sigma_A=+\}}e^{hX})}.
\tag{PS5}
$$

所有条件事件的概率均为正。写
$m(A,h)=\mu_{A,h}X$、$v(A,h)=\operatorname{Var}_{\mu_{A,h}}X$、
$m_i(A,h)=\mu_{A,h}\sigma_i$、
$d_i(A,h)=\operatorname{Cov}_{\mu_{A,h}}(X,\sigma_i)$。
在 $h=0$ 时分别简写 $\mu_A,m_A,v_A,m_i^A,d_i^A$。

按 PE26，使用的真实记录律为

$$
\pi_t(A)=
\frac{\mathsf B_t(A)\mu(\sigma_A=+)}{e^{-tW}e^{F(t)}},
\qquad
\mathsf B_t=\bigotimes_{i\in S}
\operatorname{Bernoulli}(1-e^{-2tw_i}).
\tag{PS6}
$$

不能省略 $\mu(\sigma_A=+)$ 的重加权。
给定 $A$ 的自旋律是 $\mu_A$，自旋边缘精确为 $\mu_t$。定义

$$
\begin{gathered}
K_A=-\kappa_{3,\mu_A}(X),\qquad
a_A=\sum_i\frac{w_i(d_i^A)^2}{1+m_i^A},\\
r_t=\operatorname{Var}_{\pi_t}(m_A),\qquad
J_t=-\operatorname{Cov}_{\pi_t}(m_A,v_A),\qquad
k_t=\mathbb E_{\pi_t}K_A,\quad a_t=\mathbb E_{\pi_t}a_A.
\end{gathered}
\tag{PS7}
$$

普通 GHS、FKG 及 PE44 的记录 association 给
$K_A,a_A,J_t\ge0$。精确总方差及演化为

$$
v_t=\mathbb E_{\pi_t}v_A+r_t,
\qquad
-\frac d{dt}\mathbb E_{\pi_t}v_A=k_t+a_t+J_t.
\tag{PS8}
$$

下面支付 $J_t$ 时保留 PS6 的记录律和 PS8 的全部项。

## 2. 固定终点的真正后验过程

固定一个终点 $u>0$。先取 $\sigma\sim\mu_u$，再给定 $\sigma$，
令每个 $i\in S$ 的记录过程 $N_i(s)$ 为独立 Poisson 过程，速率为
$2w_i\mathbf1_{\{\sigma_i=+\}}$，其中 $0\le s\le u$。
令 $\mathcal F_s$ 为全部记录至时刻 $s$ 的信息，并记
$A_s=\{i:N_i(s)>0\}$。

给定记录的似然中，与自旋有关的部分为

$$
\mathbf1_{\{\sigma_{A_s}=+\}}
\exp\!\left[-2s\sum_iw_i\mathbf1_{\{\sigma_i=+\}}\right]
=\mathbf1_{\{\sigma_{A_s}=+\}}e^{-sW-sX}.
\tag{PS9}
$$

乘以初始 $\mu_u$ 的密度，立即得到精确后验

$$
\mathcal L(\sigma\mid\mathcal F_s)=\mu_{A_s,u-s}.
\tag{PS10}
$$

因此

$$
Z_s^{[u]}:=m(A_s,u-s)=\mathbb E[X\mid\mathcal F_s]
\tag{PS11}
$$

是一个有界的真正鞅。初值为 $m_u$，终值为 $m_{A_u}$，而
$A_u\sim\pi_u$。重要的是，$0<s<u$ 时 $A_s$ 的边缘一般不是
$\pi_s$；剩余场 $u-s$ 不能删去。本稿不把 $\{\pi_t\}$ 错当成
同一纯加点过程的边缘族。

在时间 $s$，给定记录的可预测事件强度为

$$
\lambda_i(s)=w_i[1+m_i(A_s,u-s)].
\tag{PS12}
$$

新记录 $i$ 对后验均值的跳跃为

$$
\delta_i(A,h)=m(A\cup\{i\},h)-m(A,h)
=\frac{d_i(A,h)}{1+m_i(A,h)}.
\tag{PS13}
$$

已经记录的 $i$ 上跳跃为零，重复 Poisson 事件没有影响。
所有剩余场与 plus pin 都非负，因此普通 GHS/FKG 给

$$
0\le d_i(A,h)\le c_i,
\qquad 0\le\delta_i(A,h)\le c_i\le M.
\tag{PS14}
$$

连续时间部分的后验均值导数是 $-v(A_s,u-s)$；跳跃补偿的漂移是
$\sum_iw_id_i(A_s,u-s)=v(A_s,u-s)$。两者恰好抵消，亦可直接验证
PS11 的鞅性质。全程没有出现负场。

## 3. 二次变差与条件观测的共同集中尺度

对一般 $A,h$ 记

$$
a(A,h)=\sum_i\frac{w_i d_i(A,h)^2}{1+m_i(A,h)}
      =\sum_i\lambda_i\delta_i^2.
\tag{PS15}
$$

这是 PS11 的可预测二次变差速率。由于 $\delta_i\le M$，有比
PE44 更适合积分的界

$$
\boxed{
a(A,h)\le M\sum_iw_i d_i(A,h)=M v(A,h).
}
\tag{PS16}
$$

设 $q_s^{[u]}=\operatorname{Var}(Z_s^{[u]})$。
有界鞅的二阶展开和条件总方差给

$$
\frac d{ds}q_s^{[u]}=\mathbb E a(A_s,u-s),\qquad
\mathbb E v(A_s,u-s)=v_u-q_s^{[u]}.
\tag{PS17}
$$

所以 $q_s'\le M(v_u-q_s)$、$q_0=0$，得到

$$
\boxed{
r_u=q_u^{[u]}\le v_u(1-e^{-Mu})\le Mu\,v_u.
}
\tag{PS18}
$$

下节还将得到在大 $Mu$ 下更有用的 $r_u\le M F'(u)$。

这里有一个对任意 Lipschitz 观测的直接加强。对
$\ell$-Lipschitz $L:\mathbb R\to\mathbb R$，令
$Q_s=\mathbb E[L(X)\mid\mathcal F_s]$。
增加 plus pin 的单调耦合使两个 $X$ 有序，因而其跳跃满足

$$
|\Delta_iQ_s|
=|\mu_{A\cup\{i\},h}L(X)-\mu_{A,h}L(X)|
\le\ell\,\delta_i(A,h).
\tag{PS19}
$$

对 $Q_s$ 应用相同的二次变差恒等式，终点得到

$$
\boxed{
\operatorname{Var}_{\pi_u}\bigl(\mu_A L(X)\bigr)
\le\ell^2r_u.
}
\tag{PS20}
$$

这比 PE32 的 $\ell^2v(2uM+u^2M^2)$ 上界更精细。
$L$ 无须单调，也可依赖 $u$ 作确定性平移。

## 4. 记录均值第三累积量的单侧上界

### 4.1. 二次变差速率随记录减少

固定 $h\ge0$。随 $A$ 增大，$m(A,h)$ 与 $m_i(A,h)$ 非减；
$d_i(A,h)$ 则非增。后一个事实来自非负场下

$$
\frac\partial{\partial h_j}
\operatorname{Cov}(X,\sigma_i)
=\kappa_3(X,\sigma_i,\sigma_j)\le0,
\tag{PS21}
$$

再将新增 pin 的场送到 $+\infty$。于是 PS15 的每个分子非增、
分母非减，$a(A,h)$ 是 $A$ 的非增函数。

对固定终点 $u$ 和揭示时刻 $s$，$A_s$ 的律是 associated。
事实上可先独立取 Poisson 过程 $N_i^0$，再写
$\mathbf1_{i\in A_s}=\mathbf1_{\{\sigma_i=+\}}
\mathbf1_{\{N_i^0(s)>0\}}$；这些是 associated 的 $\mu_u$ 自旋及
独立记录的共同非减函数。该 closure 也可由两次条件协方差及
FKG 直接证明。因此

$$
\operatorname{Cov}\bigl(Z_s^{[u]},a(A_s,u-s)\bigr)\le0.
\tag{PS22}
$$

这里使用的是实际中间记录律和其关联性，不是将它替换成 $\pi_s$。

### 4.2. 三阶鞅展开

记

$$
b(A,h)=\sum_i\lambda_i\delta_i^3
=\sum_i\frac{w_i d_i(A,h)^3}{[1+m_i(A,h)]^2}
\le M a(A,h).
\tag{PS23}
$$

对有界鞅 $Z_s^{[u]}-m_u$ 的立方作跳跃展开。
线性项是均值为零的鞅积分，故

$$
\frac d{ds}\mathbb E(Z_s^{[u]}-m_u)^3
=3\operatorname{Cov}\bigl(Z_s^{[u]},a(A_s,u-s)\bigr)
 +\mathbb E b(A_s,u-s).
\tag{PS24}
$$

PS22、PS23 及 PS17 给

$$
\boxed{
\kappa_{3,\pi_u}(m_A)
=\mathbb E(Z_u^{[u]}-m_u)^3
\le M\int_0^u\mathbb E a(A_s,u-s)\,ds
=M r_u.
}
\tag{PS25}
$$

这是单侧估计，不是偏度符号断言，也不是
$|\kappa_{3,\pi_u}(m_A)|\le M r_u$。它恰好控制支付选择项所需的
正方向。

### 4.3. 可选的指数形式

同一结构给更强的单侧指数估计，且无需额外模型输入：

$$
\boxed{
\log\mathbb E_{\pi_u}e^{\lambda(m_A-m_u)}
\le\frac{r_u}{M^2}\bigl(e^{\lambda M}-1-\lambda M\bigr),
\qquad\lambda\ge0.
}
\tag{PS26}
$$

为给出完整依据，指数鞅展开中的非线性速率为

$$
b_\lambda(A,h)=\sum_iw_i z_i
\left(e^{\lambda d_i/z_i}-1-\lambda d_i/z_i\right),
\qquad z_i=1+m_i(A,h).
\tag{PS27}
$$

对固定 $\lambda\ge0$，单个括号项作为 $d_i$ 的函数非减，作为
$z_i$ 的函数非增：对应导数的符号分别是
$\lambda(e^x-1)\ge0$ 和 $(1-x)e^x-1\le0$，其中
$x=\lambda d_i/z_i\ge0$。所以 $b_\lambda(A,h)$ 随 $A$ 非增。
另一方面 $e^{\lambda Z_s^{[u]}}$ 随 $A_s$ 非减；FKG 给其协方差
非正。令 $G_s(\lambda)=\mathbb E e^{\lambda(Z_s^{[u]}-m_u)}$，便有

$$
\frac d{ds}\log G_s(\lambda)
\le\mathbb E b_\lambda(A_s,u-s)
\le\frac{e^{\lambda M}-1-\lambda M}{M^2}
       \mathbb E a(A_s,u-s).
\tag{PS28}
$$

最后一界来自 $0\le\delta_i\le M$ 与
$(e^{\lambda x}-1-\lambda x)/x^2$ 在 $x\ge0$ 上非减。
积分并用 PS17 即得 PS26。其三阶展开亦给 PS25。
本稿不将 PS26 宣称为双侧指数界。

## 5. 回到全族 $\pi_t$：精确选择项支付

此处重新令 $t$ 是 PS6 的终点参数。固定终点揭示过程仅用于证明
对每个 $t$ 均成立的 PS18、PS20、PS25；接下来的导数使用
$\pi_t$ 自身的精确 Feynman–Kac 演化 PE42。

对不显含 $t$ 的记录函数 $q$，该演化是

$$
\frac d{dt}\mathbb E_{\pi_t}q
=\mathbb E_{\pi_t}\mathcal Lq
 +\operatorname{Cov}_{\pi_t}(q,m_A),
\quad
\mathcal Lq(A)=\sum_iw_i(1+m_i^A)[q(A\cup\{i\})-q(A)].
\tag{PS29}
$$

由 $\mathcal Lm=v_A$ 和
$\mathcal L(m^2)=2m_Av_A+a_A$，对
$r_t=\mathbb E_{\pi_t}m_A^2-m_t^2$ 求导可得

$$
\boxed{
r_t'=a_t-2J_t+\kappa_{3,\pi_t}(m_A).
}
\tag{PS30}
$$

具体地，$\operatorname{Cov}(m_A^2,m_A)
=\kappa_3(m_A)+2m_t r_t$，且 $m_t'=v_t=
\mathbb E v_A+r_t$；代入后均值项恰好抵消。
这是题设初步恒等式的完整推导，选择项没有被删除。

PS16 在 $h=0$ 给 $a_t\le M\mathbb E_{\pi_t}v_A$，PS25 给
$\kappa_{3,\pi_t}(m_A)\le M r_t$。因此得到关键微分不等式

$$
\boxed{r_t'+2J_t\le M v_t.}
\tag{PS31}
$$

由 $r_0=0$、$F'(0)=0$ 积分即证明 PS1，并给

$$
\begin{gathered}
0\le\mathcal J(T):=\int_0^TJ_t\,dt
\le\frac12[M F'(T)-r_T],\\
0\le\mathcal A(T):=\int_0^Ta_t\,dt
\le M\left[F'(T)-\int_0^Tr_t\,dt\right],
\qquad r_T\le M F'(T).
\end{gathered}
\tag{PS32}
$$

这比仅用 $vTM$ 的时间长度界更强。真正需要趋零的量是
$M F'(T)$；不必要求 $TM\to0$。

由 PS8，纯非线性响应的精确比较为

$$
\mathcal N(T)-(v-v_T)=r_T-\mathcal A(T)-\mathcal J(T).
\tag{PS33}
$$

代入 PS32 得到带非负改进项的下界

$$
\mathcal N(T)
\ge v-v_T+\frac32r_T+M\int_0^Tr_t\,dt
     -\frac32M F'(T).
\tag{PS34}
$$

上界则由 $\mathcal A,\mathcal J\ge0$ 和 $r_T\le M F'(T)$ 立即得到，
完成 PS2。特别地

$$
\left|\mathcal N(T)-(v-v_T)\right|\le\frac32M F'(T).
\tag{PS35}
$$

若某个尺度族有 $M_RF_R'(T_R)\to0$，选择及回归的积分均趋零，
纯条件三阶响应渐近实现实际方差损失。这是已证明的增长时间积分
控制，不依赖逐时刻误差的未经证明的可积性。

## 6. 原临界固定剖面上的两个增长时刻

固定原问题的非零、非负 $f\in C_c^\infty(\mathbb R^3)$，完全沿用
PE2–PE5 的实际方差归一化。特别地 $v_R=1$，且

$$
\begin{gathered}
w_R(i)=b_R f(i/R),\qquad
W_R^2\asymp_f R^3/\chi_R,\qquad
1\le M_RW_R\le A_f,\\
H_R:=W_R\|w_R\|_\infty\asymp_f\chi_R^{-1}\longrightarrow0.
\end{gathered}
\tag{PS36}
$$

原均匀临界磁化 $m_c(h)\to0$ 当 $h\downarrow0$，且正场比较给

$$
F_R'(t)\le W_Rm_c(t\|w_R\|_\infty),\qquad
M_RF_R'(t)\le A_fm_c(t\|w_R\|_\infty).
\tag{PS37}
$$

这些输入来自 PE4、PE9 及临界磁化连续性 [P1]，不使用磁化指数。

### 6.1. 原实际交叉时刻的纯三阶响应

写 $\eta_R=m_c(H_R)$，取 PE10 的 $T_R=4W_R\eta_R$。
PE11、PE14 已给
$F_R'(T_R)\le W_R\eta_R$、$v_{R,T_R}\le1/4$。
PS32、PS35 因而给

$$
\begin{gathered}
\mathcal A_R(T_R)\le A_f\eta_R,\qquad
\mathcal J_R(T_R)\le\tfrac12A_f\eta_R,\\
\left|\mathcal N_R(T_R)-(1-v_{R,T_R})\right|
\le\tfrac32A_f\eta_R,\\
\boxed{\mathcal N_R(T_R)\ge\frac34-\frac32A_f\eta_R.}
\end{gathered}
\tag{PS38}
$$

因此 PE46 中的混合非线性/选择预算，在同一个实际时刻已提升为
纯条件第三累积量的正累积。选择项不能在这个窗口承担主要方差损失。

### 6.2. 低密度记录下耗尽完整单位方差

取

$$
T_R^\star=W_R.
\tag{PS39}
$$

其最大实际格点场为 $T_R^\star\|w_R\|_\infty=H_R\to0$。
保持 $\eta_R=m_c(H_R)\to0$。
GHS 的 $v_t\le F'(t)/t$ 和 PS37 给

$$
v_{R,T_R^\star}\le\eta_R,
\qquad M_RF_R'(T_R^\star)\le A_f\eta_R.
\tag{PS40}
$$

由于 PS8 的全部项非负，$0\le\mathcal N_R(T)\le1$。由 PS2，

$$
\boxed{
1-\left(1+\frac32A_f\right)\eta_R
\le\mathcal N_R(T_R^\star)\le1.
}
\tag{PS41}
$$

于是 $\mathcal N_R(T_R^\star)\to1$，而
$\mathcal A_R(T_R^\star)+\mathcal J_R(T_R^\star)\to0$。
这比只保留 $3/4$ 的方差损失更强，但时间仍增长；没有证明固定时间
上的单位响应或正四阶振幅。

PS6 的精确单点记录概率为
$\pi_t(i\in A)=(1-e^{-2tw_i})(1+\mu_t\sigma_i)/2$。
故在此时刻

$$
\begin{gathered}
\max_i\pi_{T_R^\star}(i\in A)\le2H_R\longrightarrow0,\\
\mathbb E_{\pi_{T_R^\star}}|A|
\le2W_R^2\le C_fR^3/\chi_R=o(R^3).
\end{gathered}
\tag{PS42}
$$

同时由总方差和 PS40，任意 $\delta>0$ 都有

$$
\pi_{T_R^\star}(v_A>\delta)
\le\frac{\eta_R}{\delta}\longrightarrow0.
\tag{PS43}
$$

这是原 diffuse 源下，正确重加权的低密度记录以高概率使条件方差
趋零。没有把源替换成稀疏格点，也没有断言任意确定性低密度 pin
集均有此性质。

### 6.3. 完整响应也可在 $o(W_R)$ 的时间内实现

若希望时间严格小于 $W_R$，对任意固定 $0<\alpha<1$ 取

$$
S_R=W_R\eta_R^\alpha.
\tag{PS43a}
$$

充分大时最大格点场 $H_R\eta_R^\alpha\le H_R$，所以
$F_R'(S_R)\le W_R\eta_R$。同样推导给

$$
\begin{gathered}
v_{R,S_R}\le\eta_R^{1-\alpha},\qquad
M_RS_R\le A_f\eta_R^\alpha\longrightarrow0,\\
1-\eta_R^{1-\alpha}-\tfrac32A_f\eta_R
\le\mathcal N_R(S_R)\le1.
\end{gathered}
\tag{PS43b}
$$

特别可取 $\alpha=1/2$。这个更早的时间仍在 PE32 的旧集中窗口内，
而回归与记录选择的支付使用本稿 PS32。其 pin 数期望至多
$2W_R^2\eta_R^\alpha$，单点 pin 概率至多
$2H_R\eta_R^\alpha$。本稿用 $T_R^\star=W_R$ 表示完整总预算的
定量误差，是因为它直接给 $O_f(\eta_R)$ 的界。

## 7. 完整 pin 演化的非线性方差总和

固定有限源后，$\mathsf B_t$ 随 $t\to\infty$ 集中于 $A=S$。
因 $\mu(\sigma_S=+)>0$，PS6 给 $\pi_t\to\delta_S$，于是
$\mathbb E_{\pi_t}v_A\to0$。
对 PS8 的非负项积分，逐个固定源得到精确恒等式

$$
\boxed{
\mathcal N(\infty)+\mathcal A(\infty)+\mathcal J(\infty)=v.
}
\tag{PS44}
$$

三个积分均存在且非负。任意有限 $T$ 的 PS2 给

$$
0\le\mathcal A(\infty)+\mathcal J(\infty)
=v-\mathcal N(\infty)
\le v-\mathcal N(T)
\le v_T+\frac32M F'(T).
\tag{PS45}
$$

现在对实际临界源族选 PS39 的 $T=T_R^\star=W_R$，得到

$$
\boxed{
\begin{gathered}
\mathcal N_R(\infty)\longrightarrow1,\\
0\le\mathcal A_R(\infty)+\mathcal J_R(\infty)
\le\left(1+\frac32A_f\right)\eta_R
\longrightarrow0.
\end{gathered}
}
\tag{PS46}
$$

先对每个固定 $R$ 定义完整时间积分，再用正性和有限时间下界夹逼，
无需交换无限时间积分与 $R\to\infty$。完整单位方差的预算渐近由
真实多 plus pin 条件律的第三累积量承担。
这也表明在 $T_R^\star$ 以后的全部剩余预算至多
$\mathbb E_{\pi_{T_R^\star}}v_A\le\eta_R\to0$。

## 8. 将 quenched 集中扩大到整个小实际场窗口

PS1 和 PS20 给对每个 $\ell$-Lipschitz $L$ 的全时间结论

$$
\boxed{
\operatorname{Var}_{\pi_t}(\mu_A L(X))
\le\ell^2r_t
\le\ell^2\min\{(1-e^{-Mt})v_t,\ M F'(t)\}.
}
\tag{PS47}
$$

因此在本稿原模型中，只要确定性时间族满足

$$
h_R:=t_R\|w_R\|_\infty\longrightarrow0,
\tag{PS48}
$$

便有

$$
\operatorname{Var}_{\pi_{t_R}}(\mu_A L(X_R))
\le A_f\ell^2m_c(h_R)\longrightarrow0.
\tag{PS49}
$$

其均值精确等于实际 $\mu_{R,t_R}L(X_R)$。
不再要求 $t_RM_R\to0$；例如 PS39 的时刻通常超出那个范围。
同时 $\max_i\pi_{t_R}(i\in A)\le2h_R\to0$，且
$\mathbb E|A|\le2t_RW_R\le C_fR^3h_R=o(R^3)$。

为明确条件律及矩的结论仍有完整依据，沿原非负源的实际倾斜直线，
零场自旋翻转和 GHS 给 $F''(s)\le v$ 对所有实 $s$ 成立。
所以 $Y=X-m_t$ 在 $\mu_t$ 下满足

$$
\log\mu_t e^{zY}\le vz^2/2,
\qquad \mu_t(|Y|>b)\le2e^{-b^2/(2v)}.
\tag{PS50}
$$

对 $\min\{Y^2,b^2\}$ 使用 PS47，照 PE37 的截断推导可得

$$
\boxed{
\mathbb E_{\pi_t}|v_A-v_t|
\le2b\sqrt{r_t}+8v e^{-b^2/(2v)}+r_t.
}
\tag{PS51}
$$

于是 PS48 窗口中，条件方差与实际外场方差在 $L^1$ 中接近。
对一般固定阶中心矩，先截断为 Lipschitz 函数，再用 PS50 支付
平均尾项；条件均值的中心变化由 $r_t\to0$、Jensen 及高阶矩一致
控制处理。每个固定阶中心矩与累积量均在 $L^1(\pi_{t_R})$ 中接近
实际外场对应量。

同样，固定紧区间上的有界 Lipschitz 函数类有有限一致网；网中
每个函数用 PS49，区间外随机条件质量的平均用精确混合与 PS50。
因此中心化条件律与实际中心化外场律的 bounded-Lipschitz 距离
在记录概率中趋零。给定记录的中心可以取 $m_A$ 或确定性的 $m_t$。

这些 quenched 结论依然针对 PS6 的真实重加权记录。
其增长时间响应积分由 PS32–PS35 单独支付，并非从这里的逐时刻
矩集中直接交换极限与积分。

## 9. 对原研究目标的含义与未解项

选择项不再是 PE46 实际增长窗口内的未知主要成本。
本稿将其支付为可量化的 $M F'(T)$，给出纯第三累积量响应的实际
方差损失定理，并在原临界固定剖面上得到完整非线性 pin 方差总和。
真实记录律、原源权重、自由态处方及非负场条件全部保持。

剩下的振幅障碍是时间尺度：$T_R$、$S_R$ 和 $T_R^\star$ 均允许随 $R$
增长。$\int_0^{T_R^\star}k_t\,dt\to1$ 不蕴含任一固定时间区间
有正响应，也不蕴含 $k_t$ 的零时间增长率，即原单 pin
$\mathcal K_R$，有正尺度下界。本文没有将积分质量传回固定时间，
没有给 $\liminf B_R>0$，也没有从低密度 pin 记录推出未经支付的
宏观电流独立性或支配关系。

下一步若要把本稿推进到固定尺度非高斯振幅，需要证明纯非线性
积分质量不会全部逃到增长时间，或直接从原模型的宏观几何获得
固定时间方差损失。记录选择的累计成本在 PS48 窗口中已经有上界，
不必再次把它作为未定符号或潜在主要预算处理。

## 来源与证明边界

- [R1] 本单元 [pin-evolution.md](pin-evolution.md)，PE26–PE48。
  本稿保留其真实重加权记录律、普通 GHS/FKG 处方和实际外场定义。
  PS30 是其 PE42 的新二阶展开；PS8 采用其已完整展示的正演化。
  旧稿没有证明本稿的记录第三累积量上界或增长时间选择项支付。
- [R2] 本单元 [source-separation.md](source-separation.md)，SS12–SS13；
  [pin-budget.md](pin-budget.md)，PB21–PB25；以及 pin-evolution 的
  PE4、PE9–PE14。它们支付固定剖面的 $M_RW_R\le A_f$、
  $H_R\asymp_f\chi_R^{-1}$ 及原实际交叉时刻的方差压低。
- [P1] M. Aizenman, H. Duminil-Copin and V. Sidoravicius,
  *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*,
  Communications in Mathematical Physics **334** (2015), 719–742，
  [arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3)。
  使用该原三维最近邻模型的临界磁化连续性及文中 (1.3)；
  未使用任何磁化指数或连续极限假设。
- [P2] J. L. Lebowitz, *GHS and other Inequalities*,
  Communications in Mathematical Physics **35** (1974), 87–92，
  [一手 PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)，
  尤其 (1.8)。本稿所有 GHS 应用均在非负场与 plus pin 背景。
  关联性只使用 FKG、独立记录及其共同单调函数。
- [P3] H. Duminil-Copin and R. Panis,
  *New lower bounds for the (near) critical Ising and $\varphi^4$
  models' two-point functions*,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，
  (1.6)–(1.7)，同 PE5 的 $cR\le\chi_R\le CR^2$。
  本稿完整积分结论只需上述固定剖面比较与 $\chi_R\to\infty$，
  不要求两点函数具有精确纯幂。

后验似然、二次/三次鞅展开及指数补偿在本文逐项推导；没有把外部
随机过程定理中的未核对条件作为额外输入。没有使用 signed Loewner
比较，没有更改原源边缘，也没有采用记录偏度的未经证明的符号。

