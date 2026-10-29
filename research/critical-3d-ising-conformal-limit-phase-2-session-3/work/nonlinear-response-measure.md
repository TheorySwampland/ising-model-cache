# 外场与随机 plus pin 的完整非线性响应测度

日期：2026-10-29（UTC）。研究基线：
`ising-model-cache/main@39a4810d2c907ef780a912477bb43278d53adcad`。
状态：本批作者完整推导，未安排独立复核。
本文继续 [pin-selection.md](pin-selection.md) 的实际后验鞅与
选择项支付，将其标量方差预算提升为保留**响应时间和三个源位置**
的全变差比较。没有更换原三维临界模型、自由态或固定剖面。

## 结果

实际非负外场沿固定源方向增长时，负三阶自旋累积量定义一个总质量
恰为一的正测度。真实随机 plus-pin 条件律的负三阶累积量定义另一
正测度。后者不是把原记录律替换为独立 Bernoulli 律所得的量。

对下面定义的两测度，有完整时间轴上的确定性估计

$$
\boxed{
\|\mathsf F_R-\mathsf N_R\|_{\mathrm{var}}
\le\left(2+\frac52 A_f\right)\eta_R\longrightarrow0,
\qquad \eta_R=m_c(W_R\|w_R\|_\infty).
}
\tag{NM1}
$$

这里采用全变差**范数**：若有共同支配测度，其值为密度差绝对值的
积分。两个概率律的 usual total-variation distance 是此范数的一半。
测度空间保留有序的三个源 occurrences 和时间，不保留完整 pin
记录。NM1 不声称能够给出携带该记录的两个联合实验之间的比较。

纯 pin 测度的每个双源投影还被实际原两点源律逐点支配；其缺失量
精确等于回归与记录选择的非负预算。故响应不只在总量上承担原方差，
它在所有有界时间—源位置观测上都渐近匹配实际外场响应。

结果不提供固定时间的正质量。总质量趋于一可以全部位于增长时间；
这仍是原 Binder 正幅度问题的核心缺口。

## 1. 固定源、真实记录及两个正测度

先固定有限零场铁磁图，或在固定有限源下取原无限自由态。
令 $S=\{i:w_i>0\}$ 为有限集，$X=\sum_iw_i\sigma_i$，
$w_i\ge0$，并作实际方差归一化 $\mu X^2=1$。记

$$
\begin{gathered}
W=\sum_iw_i,\quad c_i=\mu(X\sigma_i),\quad M=\max_{i\in S}c_i,\\
F(t)=\log\mu e^{tX},\quad \mu_t=e^{tX-F(t)}\mu,
\quad v_t=F''(t),\quad G(i,j)=\mu(\sigma_i\sigma_j).
\end{gathered}
\tag{NM2}
$$

对 $A\subset S$，$\mu_A=\mu(\,\cdot\mid\sigma_A=+)$。
采用 PE26、PS6 的精确记录律

$$
\pi_t(A)=
\frac{\mathsf B_t(A)\mu(\sigma_A=+)}{e^{-tW}e^{F(t)}},
\qquad
\mathsf B_t=\bigotimes_{i\in S}\operatorname{Bernoulli}(1-e^{-2tw_i}).
\tag{NM3}
$$

其条件自旋律为 $\mu_A$，退火自旋边缘恰为 $\mu_t$。
写 $m_i^A=\mu_A\sigma_i$、$C_{ij}^A=\operatorname{Cov}_{\mu_A}(\sigma_i,\sigma_j)$，
以及

$$
\begin{gathered}
m_A=\mu_AX,\quad v_A=\operatorname{Var}_{\mu_A}X,
\quad d_i^A=\operatorname{Cov}_{\mu_A}(X,\sigma_i),\\
r_t=\operatorname{Var}_{\pi_t}(m_A),\quad
a_t=\mathbb E_{\pi_t}\sum_i\frac{w_i(d_i^A)^2}{1+m_i^A},\quad
J_t=-\operatorname{Cov}_{\pi_t}(m_A,v_A)\ge0.
\end{gathered}
\tag{NM4}
$$

在 $[0,\infty)\times S^3$ 上定义

$$
\begin{aligned}
\mathsf F(dt,i,j,k)
&=w_iw_jw_k[-\kappa_{3,\mu_t}(\sigma_i,\sigma_j,\sigma_k)]\,dt,\\
\mathsf N(dt,i,j,k)
&=w_iw_jw_k\mathbb E_{\pi_t}
 [-\kappa_{3,\mu_A}(\sigma_i,\sigma_j,\sigma_k)]\,dt.
\end{aligned}
\tag{NM5}
$$

重复位置按重复的自旋变量和源 occurrences 保留，没有先删去对角。
非负场与 plus pin 下的普通 GHS 给两个测度均非负。
固定 $S$ 后，$\mu_t$ 在 $t\to\infty$ 时使全部源自旋为正，故
$v_t\to0$。因此

$$
\mathsf F([0,\infty)\times S^3)
=\int_0^\infty[-F'''(t)]\,dt=1.
\tag{NM6}
$$

由 PS44 的正演化，令 $\mathcal N(T)=\mathsf N([0,T]\times S^3)$，
$\mathcal A(T)=\int_0^Ta_tdt$、$\mathcal J(T)=\int_0^TJ_tdt$，则

$$
\mathcal N(\infty)+\mathcal A(\infty)+\mathcal J(\infty)=1.
\tag{NM7}
$$

外场的正响应测度及其总质量是基本协方差导数事实。本稿新增的是
保留所有三个源位置之后，实际随机 pin 的响应仍在全变差中逼近它。
仅有 PS35 的标量累计质量比较不足以推出这个结论。

## 2. 后验鞅的混合三阶上界

固定终点 $u>0$。先取 $\sigma\sim\mu_u$，然后以
$2w_\ell\mathbf1_{\{\sigma_\ell=+\}}$ 的独立 Poisson 速率揭示记录，
$A_s$ 是 $s\le u$ 时已出现的源点集。PS9–PS10 已给真实后验

$$
\mu_{A_s,u-s}(d\sigma)
\propto\mathbf1_{\{\sigma_{A_s}=+\}}e^{(u-s)X}\mu(d\sigma).
\tag{NM8}
$$

中间记录律不是 $\pi_s$。下面始终使用 NM8 的剩余非负场。
对各个源位置定义有界后验鞅
$Z_i(s)=\mathbb E[\sigma_i\mid\mathcal F_s]$，并置
$\widetilde Z_i(s)=Z_i(s)-\mu_u\sigma_i$。
暂略 NM8 后验上的条件符号。在记录 $\ell$ 时，

$$
\lambda_\ell=w_\ell(1+m_\ell),\qquad
\delta_{\ell,i}=\frac{C_{i\ell}}{1+m_\ell}\ge0.
\tag{NM9}
$$

重复记录的跳跃为零。连续后验漂移与跳跃补偿相消，所以可对这些
真正的鞅使用乘积展开。交叉二次变差与三重跳跃的速率分别为

$$
\begin{aligned}
a_{ij}(A,h)&=\sum_\ell
 \frac{w_\ell C_{i\ell}(A,h)C_{j\ell}(A,h)}{1+m_\ell(A,h)},\\
b_{ijk}(A,h)&=\sum_\ell
 \frac{w_\ell C_{i\ell}(A,h)C_{j\ell}(A,h)C_{k\ell}(A,h)}
 {[1+m_\ell(A,h)]^2}.
\end{aligned}
\tag{NM10}
$$

两者均非负。固定 $h\ge0$ 时，$m_i(A,h)$ 随 $A$ 非减；GHS
使每个非负协方差 $C_{i\ell}(A,h)$ 随 $A$ 非增。因此每个
$a_{ij}(A,h)$ 都非增。
实际中间 $A_s$ 的律 associated：它由 FKG 自旋律 $\mu_u$ 和
独立 Poisson 标记经共同非减映射得到，见 PS22 的证明。故

$$
\mathbb E[\widetilde Z_i(s)a_{jk}(A_s,u-s)]
=\operatorname{Cov}(Z_i(s),a_{jk}(A_s,u-s))\le0.
\tag{NM11}
$$

对三个中心化鞅的乘积作展开，线性鞅积分的期望为零，得到

$$
\begin{aligned}
T_{ijk}(u)&:=\kappa_{3,\pi_u}(m_i^A,m_j^A,m_k^A)\\
&=\int_0^u\mathbb E\big[
 \widetilde Z_i a_{jk}+\widetilde Z_j a_{ik}
 +\widetilde Z_k a_{ij}+b_{ijk}\big](s)\,ds\\
&\le\int_0^u\mathbb E b_{ijk}(A_s,u-s)\,ds.
\end{aligned}
\tag{NM12}
$$

这不是 $T_{ijk}$ 的符号断言。右侧非负，故也控制 $[T_{ijk}]_+$。
用原非负源权重收缩，并记后验上的
$d_\ell=\operatorname{Cov}(X,\sigma_\ell)$，有

$$
\begin{aligned}
\sum_{ijk}w_iw_jw_k[T_{ijk}(u)]_+
&\le\int_0^u\mathbb E\sum_\ell
 \frac{w_\ell d_\ell^3}{(1+m_\ell)^2}\,ds\\
&\le M\int_0^u\mathbb E\sum_\ell
 \frac{w_\ell d_\ell^2}{1+m_\ell}\,ds
=M r_u.
\end{aligned}
\tag{NM13}
$$

最后一步使用 $0\le d_\ell/(1+m_\ell)\le c_\ell\le M$ 和
标量后验鞅的二次变差恒等式 PS17。因为 $S$ 有限，混合展开与
权重求和没有换序问题。这是比 PS25 的标量单侧上界更强的张量
正部估计，也是全变差控制所需的额外输入。

## 3. 全变差误差的可积支付

定义三个非负选择核

$$
J_{i\mid jk}(t)=-\operatorname{Cov}_{\pi_t}(m_i^A,C_{jk}^A)\ge0.
\tag{NM14}
$$

非负性来自相同的记录关联性与 GHS 单调性。每一个排列方向的
加权收缩都恰为 $J_t$。条件第三累积量公式给精确恒等式

$$
\begin{aligned}
-\kappa_{3,\mu_t}(\sigma_i,\sigma_j,\sigma_k)
={}&\mathbb E_{\pi_t}[-\kappa_{3,\mu_A}(\sigma_i,\sigma_j,\sigma_k)]\\
&+J_{i\mid jk}(t)+J_{j\mid ik}(t)+J_{k\mid ij}(t)-T_{ijk}(t).
\end{aligned}
\tag{NM15}
$$

又由 NM13 及张量的完整收缩，

$$
\sum_{ijk}w_iw_jw_k|T_{ijk}(t)|
\le2Mr_t-\kappa_{3,\pi_t}(m_A).
\tag{NM16}
$$

所以在任何有限时间区间 $[0,T]$，

$$
\|\mathsf F-\mathsf N\|_{\mathrm{var},[0,T]}
\le3\mathcal J(T)+2M\int_0^Tr_tdt
       -\int_0^T\kappa_{3,\pi_t}(m_A)dt.
\tag{NM17}
$$

这里没有将记录第三累积量误作绝对值可由 $Mr_t$ 控制。
它的负方向用 PS30 的精确演化支付：

$$
\int_0^T\kappa_{3,\pi_t}(m_A)dt
=r_T-\mathcal A(T)+2\mathcal J(T).
\tag{NM18}
$$

代入 NM17，并使用 PS32，得到

$$
\begin{aligned}
\|\mathsf F-\mathsf N\|_{\mathrm{var},[0,T]}
&\le\mathcal J(T)+\mathcal A(T)+2M\int_0^Tr_tdt-r_T\\
&\le\frac32MF'(T)+M\int_0^Tr_tdt-\frac32r_T\\
&\le\frac52MF'(T).
\end{aligned}
\tag{NM19}
$$

末步用 $r_t\le v_t$ 及 $\int_0^Tv_tdt=F'(T)$。
这个估计控制整个有限时间—三源空间的密度绝对差，不只是累计总量。

剩余时间也由正性支付。NM6 给外场尾质量为 $v_T$；PS8 的正演化给

$$
\mathsf N((T,\infty)\times S^3)
\le\mathbb E_{\pi_T}v_A=v_T-r_T.
\tag{NM20}
$$

因此对任意有限 $T>0$，

$$
\boxed{
\|\mathsf F-\mathsf N\|_{\mathrm{var}}
\le2v_T+\frac52MF'(T).
}
\tag{NM21}
$$

回到固定非负光滑剖面的原临界源族，PS36–PS40 已证明
$M_RW_R\le A_f$，$H_R=W_R\|w_R\|_\infty\to0$，以及
$v_{R,W_R}\le\eta_R$、$M_RF_R'(W_R)\le A_f\eta_R$。
取 $T=W_R$ 即得 NM1。

写 $n_R=\mathsf N_R([0,\infty)\times S_R^3)$，
$\varepsilon_R=(1+\tfrac32A_f)\eta_R$。PS46 给
$1-\varepsilon_R\le n_R\le1$。充分大时令
$\overline{\mathsf N}_R=\mathsf N_R/n_R$，则

$$
\boxed{
d_{\rm TV}(\mathsf F_R,\overline{\mathsf N}_R)
\le\left(2+\frac52A_f\right)\eta_R.
}
\tag{NM22}
$$

确实，归一化引入的额外范数为 $1-n_R$，它至多是原范数，故
usual distance 仍不超过 NM1 的右侧。NM22 统一控制所有有界的
时间—源位置观测，以及可随 $R$ 改变的可测事件。没有从它推出
时间的一阶矩、对数矩、Mellin 矩或熵的收敛；这些无界量需要另付
一致可积性。

## 4. 双源边缘的精确正预算

实际原两点源律是

$$
\nu(i,j)=w_iw_jG(i,j),\qquad\sum_{ij}\nu(i,j)=1.
\tag{NM23}
$$

外场协方差导数及 $C_{ij}^{\mu_t}\to0$ 直接给

$$
\sum_k\int_0^\infty\mathsf F(dt,i,j,k)=\nu(i,j).
\tag{NM24}
$$

这是标准积分恒等式。对纯 pin 响应可得到更具体的正误差分解。
PS29 的记录生成式作用于 $C_{ij}^A$，单 pin 条件协方差公式给

$$
\mathcal L C_{ij}^A
=\kappa_{3,\mu_A}(\sigma_i,\sigma_j,X)
 -a_{ij}(A,0).
\tag{NM25}
$$

为避免遗漏项，该公式可逐个 pin 验证：若 $z_\ell=1+m_\ell^A$，
则 $C_{ij}^{A+\ell}-C_{ij}^{A}
=\kappa_{3,\mu_A}(\sigma_i,\sigma_j,\sigma_\ell)/z_\ell
-C_{i\ell}^AC_{j\ell}^A/z_\ell^2$；乘以
$w_\ell z_\ell$ 再求和即得 NM25。

令 $J_{ij}^X(t)=-\operatorname{Cov}_{\pi_t}(m_A,C_{ij}^A)\ge0$。
对实际 $\pi_t$ 求导，得到

$$
-\frac d{dt}\mathbb E_{\pi_t}C_{ij}^A
=\mathbb E_{\pi_t}[-\kappa_{3,\mu_A}(\sigma_i,\sigma_j,X)]
 +\mathbb E_{\pi_t}a_{ij}(A,0)+J_{ij}^X(t).
\tag{NM26}
$$

固定源后 $\pi_t\to\delta_S$，两端协方差分别为 $G(i,j)$ 和零。
积分即有逐点的正预算

$$
\boxed{
\nu(i,j)
=\sum_k\int_0^\infty\mathsf N(dt,i,j,k)
 +\mathsf A(i,j)+\mathsf J(i,j),
}
\tag{NM27}
$$

其中
$\mathsf A(i,j)=w_iw_j\int_0^\infty\mathbb E a_{ij}(A,0)dt\ge0$，
$\mathsf J(i,j)=w_iw_j\int_0^\infty J_{ij}^X(t)dt\ge0$。
它们的总质量分别为 $\mathcal A(\infty)$ 与 $\mathcal J(\infty)$。
三阶对称性使 NM27 同时适用于三个双源投影。

由此，未归一化 pin 响应的每个双源边缘都被原 $\nu_R$ 支配，
总缺失量恰为 $1-n_R\le\varepsilon_R$。归一化后也有

$$
d_{\rm TV}\bigl((\overline{\mathsf N}_R)_{ij},\nu_R\bigr)
\le1-n_R\le\varepsilon_R.
\tag{NM28}
$$

这里最后的不等式可直接写成
$\nu_R=n_R(\overline{\mathsf N}_R)_{ij}+(1-n_R)\zeta_R$，
$\zeta_R$ 为缺失预算归一化后的概率律。
因此不是三个边缘各自重新选择一个与原源不匹配的比较律。

## 5. 原源位置的可用空间结论

NM27 的单源投影被
$p_R(i)=w_i\mu(X_R\sigma_i)$ 支配。SS12–SS13 给
$\sup_i p_R(i)\le C_fR^{-3}$，所以缩放位置 $i/R$ 的任何极限单源
边缘均有有界 Lebesgue 密度。源位置始终在固定剖面的紧支撑内。

另一方面，真实两点源律满足

$$
\nu_R\{\|i-j\|_\infty\le r\}
\le C_f\frac{\chi_{r+1}}{\chi_R}
\le C_f\frac{(r+1)^2}{\chi_R}.
\tag{NM29}
$$

第一界由 $V_R\asymp_fR^3\chi_R$、$f\ge0$ 的有界紧支撑和
平移不变性直接求和；第二界为已用的三维红外界。
因此两个未归一化响应测度均满足

$$
\mathsf F_R\{\min_{a<b}\|i_a-i_b\|_\infty\le r\},\quad
\mathsf N_R\{\min_{a<b}\|i_a-i_b\|_\infty\le r\}
\le C_f\frac{(r+1)^2}{\chi_R}.
\tag{NM30}
$$

只要 $r_R\to\infty$ 且 $r_R=o(\sqrt{\chi_R})$，删去这些近源响应
就仅损失 $o(1)$ 的完整积分质量。例如可取
$r_R=\sqrt{\chi_R}/\log(2+\chi_R)$；也可用 $\chi_R\ge cR$
取 $r_R=R^{1/2-\delta}$，$0<\delta<1/2$。

这些是**时间积分的三阶响应**的空间界，既不是零场四点亏损的相对
近对角界，也没有证明固定 $\epsilon R$ 的三个源间距。
有界单源密度同样不能自行排除两个源在物理尺度上合并。

## 6. 可转移的响应时间窗口与剩余缺口

[crossover-response.md](crossover-response.md) 将外场时间边缘
$[-F_R'''(t)]dt$ 记为概率律 $\Theta_R$。取

$$
\ell_R=\eta_R^{1/4}/\sqrt{B_R},\qquad
U_R=W_R\sqrt{\eta_R}.
\tag{NM31}
$$

Lee–Yang 的 $1-F_R''(t)\le B_Rt^2/2$ 与正场比较给

$$
\mathsf F_R\{\ell_R\le t\le U_R\}
\ge1-\frac32\sqrt{\eta_R}.
\tag{NM32}
$$

NM22 因而直接转移为

$$
\boxed{
\overline{\mathsf N}_R\{\ell_R\le t\le U_R\}
\ge1-\frac32\sqrt{\eta_R}-C_f\eta_R.
}
\tag{NM33}
$$

这是整个正 pin 响应的几乎全质量窗口；它还可与 NM30 的空间
分离事件同时相交，只需加上对应误差。上端满足
$U_RM_R\le A_f\sqrt{\eta_R}\to0$。
时间窗可以增长，没有把它当成固定强度窗口。

更一般地，实际外场满足 $\Theta_R/W_R\to0$ 依概率，NM22 使
归一化 pin 时间同样满足此结论。外场时间的精确均值
$\mathbb E\Theta_R=W_R$ 却依赖不可忽略的一阶矩尾部；不能通过
NM22 把该均值恒等式传给 pin 时间。

为精确定位尚缺的估计，沿任意无界尺度族考虑某个固定 $T>0$。
Lee–Yang 因式分解写 $F_R(t)=\sum_j\log(1+a_jt^2)$，
$a_j>0$，$2\sum_ja_j=1$，$12\sum_ja_j^2=B_R$。直接求导给

$$
1-v_{R,T}
=2T^2\sum_j a_j^2\frac{3+a_jT^2}{(1+a_jT^2)^2}.
\tag{NM34}
$$

因 $a_j\le1/2$ 且 $(3+u)/(1+u)^2$ 递减，

$$
\frac{B_RT^2}{6}\frac{3+T^2/2}{(1+T^2/2)^2}
\le1-v_{R,T}\le\frac{B_RT^2}{2}.
\tag{NM35}
$$

NM1 或 PS35 都给 $\mathcal N_R(T)=1-v_{R,T}+o(1)$。
所以以下是同一固定时间捕获问题的准确表述：

$$
\liminf_R B_R>0
\quad\Longleftrightarrow\quad
\text{某个固定 }T>0\text{ 满足 }
\liminf_R\mathcal N_R(T)>0.
\tag{NM36}
$$

左边成立时 $T=1$ 已足够，NM35 的下界为 $7B_R/27$。
同样，$B_R\to0$ 当且仅当每个固定时间窗上的 pin 响应质量趋零。
这个标量等价没有被列为新的正下界；它明确说明：新得到的空间—时间
正测度虽有总质量、正确原源边缘与全变差转移，仍可能全部逃向无穷
时间。尚需来自原模型的集体空间几何或固定时间响应机制，阻止这种
逃逸。本文未解决原题的非高斯幅度、纯幂归一化或共形极限。

## 来源、适用范围与后续使用

- [R1] 本单元 [pin-evolution.md](pin-evolution.md)，PE26–PE48：
  真实重加权记录、条件自旋分解及精确正演化。
- [R2] 本批 [pin-selection.md](pin-selection.md)，PS9–PS25、
  PS30–PS46：固定终点后验鞅、标量第三累积量单侧上界、选择预算
  与完整时间总和。本稿 NM10–NM19 是保留全部源位置后的混合展开。
- [R3] 本单元 [source-separation.md](source-separation.md)，
  SS12–SS13，以及 [pin-budget.md](pin-budget.md)，PB21–PB25：
  实际方差、原单源边缘与 $M_RW_R$ 的全尺度估计。
- [R4] 本批 [crossover-response.md](crossover-response.md)：
  外场响应时间与实际 Lee–Yang 零点的正概率表述、精确时间总和及
  非一致可积的一阶矩尾部。这里只转移有界事件与概率窗口。
- [P1] J. L. Lebowitz, *GHS and other Inequalities*,
  Communications in Mathematical Physics **35** (1974), 87–92，
  [一手 PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)。
  所有 GHS 应用只在非负场、plus pin 或其单调极限下进行。
- [P2] M. Aizenman, H. Duminil-Copin and V. Sidoravicius,
  *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*,
  Communications in Mathematical Physics **334** (2015), 719–742，
  [arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3)。
  使用原模型的 $m_c(h)\to0$，没有使用临界磁化指数。

上述有限源鞅恒等式可先在自由有限图证明；固定 $S$ 后取自由态极限，
所有条件概率正、有限时间观测有界，恒等式保持。全时间部分通过
逐个固定源的正预算及有限时刻尾界处理，不交换未经控制的两个极限。
没有假定协方差已具有纯幂律，没有引入新的随机场或替代的 pin 源。
