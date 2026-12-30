# 临界磁化连续性放大非线性预算，以及随机 plus pin 的实际外场演化

日期：2026-10-29。研究基线：ising-model-cache/main，
56d8b6748f6528c962bb6f63b45124b61c485f04。
补充读取 session-10 的固定快照
bd2d5fc05459b567c170fc01b952ba95698f5e70。
状态：本批作者完整推导；未安排独立复核。不修改旧稿的历史结论。

## 结果与范围

保持原三维临界最近邻 Ising 自由态、固定非零非负紧支光滑剖面
$f$，以及实际方差归一化。本文证明

$$
B_RW_R^2\longrightarrow\infty,
\qquad
\frac{\mathcal R_R}{B_R}\longrightarrow0,
\qquad
\frac{\mathcal K_R}{B_R}\longrightarrow1.
\tag{PE1}
$$

这里 $W_R$ 是归一化源的总质量，$B_R=-\kappa_4(X_R)$，
$\mathcal R_R$ 是单点回归预算，$\mathcal K_R$ 是真实单 plus pin
第三累积量的非负总预算。旧稿只给 $B_R\gtrsim W_R^{-2}$；
PE1 将这个下界严格放大一个趋于无穷的因子。关键输入是原模型在
临界点的磁化连续性，不使用磁化临界指数。

另一方面，构造一个保持原源权重的随机 plus pin 记录律。其自旋边缘
精确等于原模型的 $e^{tX_R}$ 外场倾斜，给定记录后则是原模型的
真实 plus pin 条件律。只要 $t_RM_R\to0$，记录条件下的 Lipschitz
观测、中心化分布和每个固定阶矩都集中于实际外场律；$M_R$ 是
最大单点源相关。这个结论适用于可增长的 $t_R$。

更具体地，定义下面的 $\eta_R\to0$ 和 $T_R=4W_R\eta_R=o(W_R)$。
在这个实际时刻，原外场方差不超过 $1/4$，而随机 plus pin 条件方差
以概率趋于一不超过 $1/3$。同时单个格点被 pin 的最大概率趋于零，
预期 pin 数为 $o(R^3)$。源本身始终是同一个 diffuse 剖面，
没有换成少量格点上的源。

这些结论仍允许 $B_R\to0$ 和 $T_R\to\infty$。本文不证明固定外场
时刻的统一响应亏损，不证明正 Binder 振幅，也不证明原题的完整
非高斯共形标度极限。

## 1. 原源、全尺度估计与 Lee–Yang 下界

令 $\mu=\mu_{\beta_c}^{\mathrm f}$，$G(i,j)=\mu(\sigma_i\sigma_j)$。
沿用 [source-separation.md](source-separation.md) 的 SS2：

$$
V_R=\sum_{i,j}f(i/R)f(j/R)G(i,j),\quad
b_R=V_R^{-1/2},\quad w_i=b_Rf(i/R),\quad X_R=\sum_iw_i\sigma_i.
\tag{PE2}
$$

因此 $v_R=\mu X_R^2=1$。定义

$$
W_R=\sum_iw_i,\qquad c_i=\mu(X_R\sigma_i),\qquad
M_R=\max_{w_i>0}c_i,\qquad
\chi_R=\sum_{\|z\|_\infty\le R}G(0,z).
\tag{PE3}
$$

SS12–SS13 及 [pin-budget.md](pin-budget.md) 的 PB23–PB25 已给

$$
\begin{gathered}
V_R\asymp_f R^3\chi_R,\qquad
W_R^2\asymp_f R^3/\chi_R,\qquad
M_R\le C_f b_R\chi_R,\\
1\le M_RW_R\le A_f<\infty,\qquad
\mathcal R_R:=2\sum_iw_ic_i^3\asymp_f\chi_R/R^3,
\qquad \mathcal R_R\le2M_R^2.
\end{gathered}
\tag{PE4}
$$

其中 $M_RW_R\ge1$ 来自 $\sum_iw_ic_i=1$。
这些比较使用固定剖面和原平移不变态；没有选 regular scales。
原临界模型的两点上下界 [P2, (1.6)–(1.7)] 给

$$
cR\le\chi_R\le CR^2,\qquad
M_R\le C_fR^{-1/2},\qquad W_R\longrightarrow\infty.
\tag{PE5}
$$

令

$$
F_R(t)=\log\mu e^{tX_R},\qquad
\mu_{R,t}=e^{tX_R-F_R(t)}\mu,\qquad B_R=-\kappa_4(X_R).
\tag{PE6}
$$

这里及以下磁场采用指数中的无量纲系数；均匀场为
$e^{h\sum_i\sigma_i}$，不再额外乘 $\beta_c$。

**固定源的 Lee–Yang 事实。** 对任意有限非负源、零场铁磁 Ising
自由态，若 $v=\mu X^2$、$B=-\kappa_4(X)$，则

$$
F(t)\ge\frac{vt^2}{2}-\frac{Bt^4}{24}\qquad(t\in\mathbb R).
\tag{PE7}
$$

这是 session-2 的 CN17 及 pressure-scaling 中 LY1–LY3 已使用的
不等式。为明确本次下界的来源，重列所需短证明。对固定有限源，
$|X|\le W$。有限自由盒的非负加权 Lee–Yang 定理使矩母函数仅有
纯虚零点；固定源有界性给外盒极限的局部一致收敛，Hurwitz 保留
零点性质。原始定理及通用乘积可见 [P3, §1, Proposition 13]。
偶性和指数型至多一给

$$
\mu e^{tX}=\prod_k(1+a_kt^2),\qquad
a_k>0,\qquad \sum_ka_k=v/2,\qquad \sum_ka_k^2=B/12.
\tag{PE8}
$$

固定有界变量没有二次指数因子。逐项使用
$\log(1+y)\ge y-y^2/2$ 即得 PE7。这里先固定 $R$ 取自由外盒极限，
不对连续极限的零点作任何假设，也不交换无穷乘积与 $R\to\infty$。

## 2. 临界磁化连续性给严格超过回归项的下界

令 $m_c(h)$ 为原模型的均匀正场磁化。Aizenman–Duminil-Copin–
Sidoravicius 的临界连续性 [P1] 及其 (1.3) 给
$m_c(h)\to0$ 当 $h\downarrow0$。对任何非负有限源，正场单调性给

$$
F_R'(t)=\mu_{R,t}X_R
\le W_Rm_c(t\|w_R\|_\infty),\qquad t\ge0.
\tag{PE9}
$$

证明可先在有限自由盒内将每个源场提高到均匀场，再取自由盒极限。
不需要在无限体积直接改变一个非绝对可和的 Radon–Nikodym 密度。

作以下精确定义：

$$
H_R=W_R\|w_R\|_\infty,\qquad
\eta_R=m_c(H_R),\qquad T_R=4W_R\eta_R.
\tag{PE10}
$$

由 PE4 和 $\sum_i f(i/R)\asymp_fR^3$，
$H_R\asymp_f\chi_R^{-1}\to0$，所以 $\eta_R\to0$。
在充分大的全部尺度上 $0<\eta_R\le1/4$，且
$T_R\|w_R\|_\infty=4\eta_RH_R\le H_R$。PE9 因而给

$$
F_R'(T_R)\le W_R\eta_R=T_R/4,
\qquad F_R(T_R)\le T_RF_R'(T_R)\le T_R^2/4.
\tag{PE11}
$$

第二个不等式只是 $F_R$ 的凸性与 $F_R(0)=0$。
把 PE7 的 $v=1$ 代入 PE11，得到显式全尺度结论

$$
\boxed{
B_R\ge\frac6{T_R^2}
       =\frac{3}{8W_R^2\eta_R^2},
\qquad
B_RW_R^2\ge\frac{3}{8\eta_R^2}\longrightarrow\infty.
}
\tag{PE12}
$$

再用 $\mathcal R_R\le2M_R^2$，

$$
\boxed{
0\le\frac{\mathcal R_R}{B_R}
\le\frac{16}{3}(M_RW_R)^2\eta_R^2
\le\frac{16}{3}A_f^2\eta_R^2\longrightarrow0.
}
\tag{PE13}
$$

对真实单 plus pin 令
$K_i=-\kappa_3(X_R\mid\sigma_i=+)$、$\mathcal K_R=\sum_iw_iK_i$。
session-2 CN3 的精确分解 $B_R=\mathcal R_R+\mathcal K_R$，连同
普通 GHS 的 $K_i\ge0$，即证明 PE1。
这是无条件的相对结论，即使 $B_R\to0$ 也成立。

GHS 还给 $F_R''(s)$ 在 $s\ge0$ 上非增；因此

$$
\operatorname{Var}_{\mu_{R,T_R}}X_R
=F_R''(T_R)\le F_R'(T_R)/T_R\le1/4.
\tag{PE14}
$$

这个方差压低发生在 $T_R/W_R=4\eta_R\to0$，并且
$T_RM_R\le4A_f\eta_R\to0$。后一事实将使同一个时刻落入
下面的随机 pin 集中范围。它不证明 $T_R$ 有统一上界。

### 磁化方程的可优化形式

对任意 $t>0$，PE7、PE9 与凸性还直接给

$$
B_R\ge\frac{12}{t^2}
\left[1-\frac{2W_Rm_c(t\|w_R\|_\infty)}t\right]_+.
\tag{PE15}
$$

等价地，

$$
B_R\ge12\|w_R\|_\infty^2
\sup_{h>0}\frac1{h^2}
\left[1-\frac{2H_Rm_c(h)}h\right]_+.
\tag{PE16}
$$

PE12 采用的是 $h=4\eta_RH_R$。若另能证明原模型小场上界
$m_c(h)\le C h^\alpha$，其中 $0<\alpha<1$，取
$h=(4CH_R)^{1/(1-\alpha)}$，则在全部充分大尺度得到

$$
B_R\ge c_{f,C,\alpha}
\frac{\chi_R^{(1+\alpha)/(1-\alpha)}}{R^3}.
\tag{PE17}
$$

这只是 PE16 的条件性后果；本文没有提供这样的磁化幂律上界。
已有 Phase-1 magnetic-saturation 稿 [R2] 使用硬支撑 $m_X(t)\le W$
得到 $W^{-2}$ 阶下界。本节新增的是实际小均匀场磁化连续性带来的
发散因子，以及它与正 pin 预算的相对组合。

## 3. 对已有源分离和 pin 证书的严格升级

### 3.1. 单、双 plus pin 与介观分离

对 PB16 的独立源配对 $\lambda_{ij}=w_iw_j/W_R$，记真实双 pin
预算为 $\mathcal K_{2,R}$。PB27 与 PE13 给

$$
\frac{\mathcal K_{2,R}}{B_R}\longrightarrow1,
\qquad
\left|\frac{\mathcal K_{2,R}}{B_R}-1\right|
\le5M_R/W_R+\frac{16}{3}A_f^2\eta_R^2.
\tag{PE18}
$$

对固定宏观 pin 距离 $\varepsilon R$，PB32c 现在可去掉回归项：

$$
\mathcal K_{2,R}^{\rm sep}(\varepsilon R)
\ge\left[1-C_f\varepsilon^3-o_f(1)\right]B_R.
\tag{PE19}
$$

其中 $\varepsilon>0$ 先固定，常数和余项来自 PB32a、PB32c 与 PE13。
PB32 的反向 $\mathcal K_{2,R}^{\rm sep}\le B_R$ 在充分大尺度也成立。
这给宏观分离双 pin 预算占据原亏损的固定比例，而非正绝对幅度。

令 $\mathfrak D_R$ 为 SS3 的四源亏损测度。SS15 与 PE12 给

$$
\boxed{
\frac1{B_R}
\sum_{\min_{a<b}\|x_a-x_b\|_\infty\le r}\mathfrak D_R(\mathbf x)
\le C_f\frac{(r+1)^3\eta_R^2}{\chi_R}.
}
\tag{PE20}
$$

因此可取端点 $r_R=\chi_R^{1/3}$，或具体取 $r_R=R^{1/3}$，仍保留
$1-o(1)$ 的完整亏损。这改进 PB29 所需的 $r_R^3=o(\chi_R)$。
这些 $r_R$ 仍为 $o(R)$；PE20 没有给固定正宏观四源距离的相对趋一。

零场自旋翻转给逐点正核恒等式

$$
-\kappa_3(\sigma_j,\sigma_k,\sigma_l\mid\sigma_i=+)
=D_4(i,j,k,l)-2G(i,j)G(i,k)G(i,l),
\tag{PE21}
$$

左侧由 GHS 非负，并逐点不超过 $D_4$。所以 PE20 也控制单 pin
预算的任一近对部分；结合 PE1，删去 $r_R=\chi_R^{1/3}$ 内所有近对
后的单 pin 预算除以 $B_R$ 仍趋于一。所有重复标签也包含在这个结论中。

### 3.2. 邻接场移除证书只占非线性预算的消失比例

session-10 的 field-removal-source-budget [R4, FS5] 在同一原模型给

$$
0\le\mathcal E(w):=
\sum_{i\sim a\ {\rm directed}}
\frac{2q}{1-qG(i,a)}w_iw_a(c_a-G(i,a)c_i)^2
\le\mathcal K(w),\qquad q=\tanh\beta_c.
\tag{PE22}
$$

采用该稿已展示的场移除/GHS 推导，不将其标为独立复核结论。
由于 $0\le c_a-G(i,a)c_i\le c_a$、每点度数至多六，直接有

$$
\mathcal E(w)\le\frac{12q}{1-q}\|w\|_\infty Mv.
\tag{PE23}
$$

这个常数只用 $0<\beta_c<\infty$，没有采用该稿另列的数值
$\tanh\beta_c$ 区间。对本稿源族，PE4 给
$\mathcal E(w_R)\le C_fR^{-3}$。所以 PE12–PE13 进一步给

$$
\boxed{
\frac{\mathcal E(w_R)}{\mathcal K_R}
\le C_f\frac{\eta_R^2}{\chi_R}\longrightarrow0.
}
\tag{PE24}
$$

这说明该已经证明为正的邻接场移除机制，只能捕获实际非线性总预算
的消失比例；即使 $\mathcal K_R$ 本身趋零，也不能靠这个特定证书
解释其主要质量。结论针对明确的 $\mathcal E$，不排除将场移除传播
到更远距离或使用另一种集体证书。

## 4. 保留原源的精确随机 plus pin 表示

本节及下两节先对任意有限零场铁磁图和非负有限源 $w$ 陈述。
写 $X=\sum_iw_i\sigma_i$、$v=\mu X^2$、$W=\sum_iw_i$、
$c_i=\mu(X\sigma_i)$、$M=\max_{w_i>0}c_i$。
同一证明经固定源的自由盒耗尽适用于本稿原无限自由态。

令 $S=\{i:w_i>0\}$。对 $A\subset S$ 定义

$$
a(A)=\mu(\sigma_i=+\text{ for all }i\in A),\qquad
\mu_A=\mu(\,\cdot\mid\sigma_A=+),\qquad a(\varnothing)=1.
\tag{PE25}
$$

有限能量保证每个 $a(A)>0$。令 $\mathsf B_t$ 为参数
$p_i(t)=1-e^{-2tw_i}$ 的独立 Bernoulli 记录律，定义真正使用的律

$$
\boxed{
\pi_t(A)=\frac{\mathsf B_t(A)a(A)}{e^{-tW}Z(t)},
\qquad Z(t)=\mu e^{tX}.
}
\tag{PE26}
$$

对联合律 $Q_t(\sigma,A)\propto
\mu(\sigma)\mathsf B_t(A)\mathbf1_{\{\sigma_A=+\}}$ 求和得到

$$
\sum_A\mathsf B_t(A)\mathbf1_{\{\sigma_A=+\}}
=\prod_{i:\sigma_i=-}(1-p_i)
=e^{-tW+tX}.
\tag{PE27}
$$

故 $\sigma$ 边缘精确为 $\mu_t=e^{tX}\mu/Z(t)$，
$\sigma\mid A$ 精确为 $\mu_A$。反向条件下，先取 $\sigma\sim\mu_t$，
再对每个 $\sigma_i=+$ 的点独立以概率 $p_i$ 记录 pin；负自旋永不记录。
特别地

$$
\pi_t(i\in A)=\frac{p_i}2(1+\mu_t\sigma_i),\qquad
\mathbb E_{\pi_t}\mu_A F(X)=\mu_tF(X).
\tag{PE28}
$$

等价表示是先取独立 $N_i\sim\mathrm{Poisson}(2tw_i)$，对每个有记录
的位置要求自旋为 plus，并用 $a(\{i:N_i>0\})$ 重加权。
两种表示均保留原强度 $w_i$。不能把真正的 $\pi_t$ 换成独立
Bernoulli 或独立 Poisson 律后，继续声称自旋边缘等于 $\mu_t$。

## 5. pin 记录下的观测集中

写
$m_A=\mu_AX$、$m_i^A=\mu_A\sigma_i$、
$d_i^A=\operatorname{Cov}_{\mu_A}(X,\sigma_i)$。
普通 FKG/GHS 和逐次增加非负场给

$$
0\le m_i^A\le1,\quad 0\le d_i^A\le c_i,\qquad
m_{A\cup\{i\}}-m_A=\frac{d_i^A}{1+m_i^A}\le c_i.
\tag{PE29}
$$

已 pin 的 $i$ 上 $d_i^A=0$。对一个 $\ell$-Lipschitz 函数
$F:\mathbb R\to\mathbb R$，令 $q_F(A)=\mu_AF(X)$。
增加 plus pin 的单调耦合使 $X_{A\cup\{i\}}\ge X_A$，故

$$
|q_F(A\cup\{i\})-q_F(A)|
\le\ell\,(m_{A\cup\{i\}}-m_A)\le\ell c_i.
\tag{PE30}
$$

$F$ 本身无须单调。

**定量集中定理。** 记

$$
\begin{aligned}
\mathcal B_w(t)&=
\sum_ip_ic_i^2+\frac14\sum_{i,j}p_ip_jc_ic_jG(i,j),\\
e_w(t)&=v(2tM+t^2M^2).
\end{aligned}
\tag{PE31}
$$

则

$$
\boxed{
\operatorname{Var}_{\pi_t}(q_F)
\le\ell^2\mathcal B_w(t)\le\ell^2e_w(t).
}
\tag{PE32}
$$

**证明。** 在 PE27 的反向表示中，给定 $\sigma$ 后记录独立。
Bernoulli 方差张量化及 PE30 给
$\mathbb E_{\mu_t}\operatorname{Var}(q_F(A)\mid\sigma)
\le\ell^2\sum_ip_ic_i^2$。

记 $g(\sigma)=\mathbb E[q_F(A)\mid\sigma]$。
将单个 $\sigma_i$ 从 minus 改成 plus，$g$ 的变化绝对值至多
$\ell p_ic_i$。令
$L(\sigma)=(\ell/2)\sum_ip_ic_i\sigma_i$，则 $L+g$、$L-g$
都是坐标非减函数。$\mu_t$ 的 FKG 因而给

$$
0\le\operatorname{Cov}_{\mu_t}(L+g,L-g)
=\operatorname{Var}_{\mu_t}L-\operatorname{Var}_{\mu_t}g.
\tag{PE33}
$$

普通 GHS 在非负场背景上给
$\operatorname{Cov}_{\mu_t}(\sigma_i,\sigma_j)\le G(i,j)$。
总方差公式证明 PE32 的第一界。再用 $p_i\le2tw_i$、
$\sum_iw_ic_i=v$ 和 $\sum_{i,j}w_iw_jG(i,j)=v$，得

$$
\sum_ip_ic_i^2\le2tMv,\qquad
\frac14\sum_{i,j}p_ip_jc_ic_jG(i,j)\le t^2M^2v.
\tag{PE34}
$$

证毕。这个证明不使用任意符号场的 Loewner 比较。

对本稿固定剖面，若 $t_RM_R\to0$，则每个固定 Lipschitz 观测的
条件均值在 $L^2(\pi_{t_R})$ 中趋近实际 $\mu_{R,t_R}$ 均值。
有限组观测同时成立；确定性平移 $F(X-\mu_tX)$ 不改变其 Lipschitz
常数。PE5 给一个全尺度充分条件 $t_R=o(R^{1/2})$，而实际
$t_RM_R\to0$ 范围可能更大。

## 6. 条件方差、高阶矩与稀疏记录的真实压低

首先，沿同一个非负源直线，GHS 与零场自旋翻转给
$F''(s)\le v$ 对所有实 $s$ 成立。因此 $Y=X-\mu_tX$ 满足

$$
\log\mu_t e^{uY}\le vu^2/2\quad(u\in\mathbb R),
\qquad \mu_t(|Y|>s)\le2e^{-s^2/(2v)}.
\tag{PE35}
$$

这里只对实际 $\mu_t$ 使用该双侧尾界；不对带 plus pin 后再加
任意负场的模型假设 GHS 单调性。

记 $v_A=\operatorname{Var}_{\mu_A}X$、$v_t=F''(t)$ 和
$r_t=\operatorname{Var}_{\pi_t}(m_A)$。精确混合律给

$$
v_t=\mathbb E_{\pi_t}v_A+r_t,
\qquad 0\le r_t\le e_w(t).
\tag{PE36}
$$

对截断平方 $F_s(y)=\min\{y^2,s^2\}$ 应用 PE32，Lipschitz 常数为
$2s$。由 PE35，
$\mu_t(Y^2-s^2)_+\le4v e^{-s^2/(2v)}$。
再用 $\mu_AY^2=v_A+(m_A-\mu_tX)^2$，得到显式界

$$
\boxed{
\mathbb E_{\pi_t}|v_A-v_t|
\le 2s\sqrt{e_w(t)}+8v e^{-s^2/(2v)}+e_w(t)
\qquad(s>0).
}
\tag{PE37}
$$

例如 $v=1$ 且 $0<e_w(t)<1$ 时，取
$s=\sqrt{2\log(1/e_w(t))}$，右侧为
$2\sqrt{2e_w(t)\log(1/e_w(t))}+9e_w(t)$，趋于零。

同一截断论证还给下述分布版本。若 $v$ 统一有界且 $tM\to0$，
则给定记录的 $X-\mu_tX$ 条件律，与实际 $\mu_t$ 下的相同中心化律，
其 bounded-Lipschitz 距离在 $\pi_t$ 概率中趋于零。证明是在固定
紧区间上对有界 Lipschitz 函数类取有限一致网，用 PE32 控制网中
每个函数；区间外的随机条件质量，其平均由 PE28、PE35 控制。
随后先放大区间，再细化网。PE36 允许把条件律的中心改成 $m_A$。

每个固定阶中心矩也在 $L^1(\pi_t)$ 中趋于实际外场中心矩：先对
$(X-\mu_tX)^k$ 作 Lipschitz 截断，利用 PE35 支付平均尾项。
改变到中心 $m_A$ 时，$m_A-\mu_tX$ 的 $L^2$ 范数由 PE36 趋零；
其任意高阶矩由条件 Jensen 及 PE35 一致控制。插值与 Hölder
处理有限二项式展开。相同论证处理每个固定阶累积量。
这里的逐时刻结论不能直接在长度发散的时间区间上积分。

现在返回 PE10 的原模型时刻 $T_R$。由 PE4，

$$
e_{w_R}(T_R)\le8A_f\eta_R+16A_f^2\eta_R^2\longrightarrow0.
\tag{PE38}
$$

PE14、PE37 和 Markov 不等式因而证明

$$
\boxed{
\pi_{T_R}\!\left(\operatorname{Var}_{\mu_A}X_R\le1/3\right)
\longrightarrow1.
}
\tag{PE39}
$$

同时 PE28 与 $p_i\le2T_Rw_i$ 给

$$
\begin{gathered}
\max_i\pi_{T_R}(i\in A)
\le2T_R\|w_R\|_\infty=8\eta_RH_R\longrightarrow0,\\
\mathbb E_{\pi_{T_R}}|A|\le2T_RW_R=8W_R^2\eta_R
\le C_fR^3\eta_R/\chi_R=o(R^3).
\end{gathered}
\tag{PE40}
$$

因此记录的体积密度也在概率中趋零。PE39 是关于正确重加权的
原源记录的高概率结论，不声称每个低密度确定性 pin 集都压低方差，
也不把记录律换成独立抽点律。

## 7. 精确演化：条件响应、回归和记录选择

对不显含 $t$ 的任意记录函数 $q(A)$，定义

$$
(\mathcal Lq)(A)=\sum_iw_i(1+m_i^A)
             [q(A\cup\{i\})-q(A)].
\tag{PE41}
$$

虽然这个算子具有生灭过程的加点形式，$\pi_t$ 并非仅由
$\mathcal L$ 驱动的纯加点过程。其完整演化为

$$
\boxed{
\frac d{dt}\mathbb E_{\pi_t}q
=\mathbb E_{\pi_t}\mathcal Lq
 +\operatorname{Cov}_{\pi_t}(q,m_A).
}
\tag{PE42}
$$

**推导。** 用 PE28 后的 Poisson 次数表示，去掉对所有记录共同的
$e^{-2tW}$，未归一化权重为
$\prod_i(2tw_i)^{N_i}/N_i!\,a(A)$，总和为 $e^{tW}Z(t)$。
对 $t$ 求导等于加入一个记录，系数
$2w_i a(A\cup\{i\})/a(A)=w_i(1+m_i^A)$。
减去归一化导数 $W+F'(t)$，再用
$\sum_iw_i m_i^A=m_A$，即得 PE42。重复记录也包括在此推导中。

PE29 给 $\mathcal Lm=v_A$，与 PE36 一起恢复
$d\mathbb E_{\pi_t}m_A/dt=v_t$。
对条件方差的单次 pin 变化则是

$$
v_{A\cup\{i\}}-v_A
=\frac{\kappa_{3,A}(X,X,\sigma_i)}{1+m_i^A}
 -\frac{(d_i^A)^2}{(1+m_i^A)^2}.
\tag{PE43}
$$

这可直接对 $X-m_A$ 的条件二阶矩求值后减去条件均值平方。
混合第三累积量项不能丢弃；单次方差损失没有由 $c_i^2$ 单独支付的
结论。

令

$$
K_A=-\kappa_{3,A}(X)\ge0,\qquad
a_A=\sum_i\frac{w_i(d_i^A)^2}{1+m_i^A},\qquad
J_t=-\operatorname{Cov}_{\pi_t}(m_A,v_A).
\tag{PE44}
$$

有 $0\le a_A\le\sum_iw_ic_i^2\le Mv$。
记录律 $\pi_t$ 是 associated：按 PE27，记录
$\mathbf1_{i\in A}=\xi_i\mathbf1_{\sigma_i=+}$ 是 associated 的
$\mu_t$ 自旋和独立 Bernoulli $\xi_i$ 的共同单调函数。
这一闭包事实也可直接由两次条件协方差和 FKG 证明。
PE29 使 $m_A$ 随 $A$ 非减；PE43 和 GHS 使 $v_A$ 随 $A$ 非增。
故 $J_t\ge0$。

将 PE43 源收缩，得到 $\mathcal Lv=-K_A-a_A$。
PE42 因而给完整正演化

$$
\boxed{
-\frac d{dt}\mathbb E_{\pi_t}v_A
=\mathbb E_{\pi_t}K_A+\mathbb E_{\pi_t}a_A+J_t,
\qquad\text{右侧三项均非负。}
}
\tag{PE45}
$$

在原模型的 $T_R$ 上，PE14、PE36 使左侧积分至少为 $3/4$；
而回归项的积分至多 $T_RM_R\le4A_f\eta_R$。故

$$
\boxed{
\int_0^{T_R}\!\left[
\mathbb E_{\pi_t}K_A+J_t\right]dt
\ge\frac34-4A_f\eta_R.
}
\tag{PE46}
$$

这在实际原模型上给出了正的集体响应累积，并排除了回归项承担其
主要部分。它仍允许记录选择项承担一部分甚至主要部分，也允许
累积区间发散。不能从 PE46 单独推出固定时间的 $K_A$ 下界，或把
某个多 pin 响应无损传回指定的单 pin。

还有一个可以安全积分的比较。定义实际场的高斯压力亏损和随机
pin 的相应量

$$
\begin{aligned}
\Delta_{\rm field}(T)&=vT^2/2-F(T)
 =\int_0^T(T-s)(v-v_s)\,ds,\\
\Delta_{\rm pin}(T)&=\int_0^T(T-s)
       (v-\mathbb E_{\pi_s}v_A)\,ds.
\end{aligned}
\tag{PE47}
$$

由 PE36，

$$
0\le\Delta_{\rm pin}(T)-\Delta_{\rm field}(T)
=\int_0^T(T-s)r_s\,ds
\le v\left(\frac{MT^3}{3}+\frac{M^2T^4}{12}\right).
\tag{PE48}
$$

所以在 $TM\to0$ 时，两者除以 $T^2$ 的误差趋零。
这是一条已经证明的增长时间积分控制，不需要把逐时刻高阶矩集中
误当成统一可积的第三累积量误差。

## 8. 本批支付的部分与核心未解项

本批在原模型上无条件证明了回归项相对于完整亏损可忽略，
将单、双 plus pin 正预算升级为相对占满亏损，改善了介观四源分离
端点，并证明已有邻接场移除证书只捕获预算的消失比例。
随机 pin 侧则得到真实外场的精确混合、可增长时间的条件律集中、
低记录密度下的高概率方差压低，以及保留选择项的正响应演化。

仍缺少的是同一实际方差归一化下，某个固定 $T<\infty$ 上的非平凡
方差/压力亏损，或等价强度的同尺度原始两电流相互作用下界。
PE12 中 $\eta_R\to0$ 没有速率，不能令其抵消全部 $W_R^2$；
PE39、PE46 的时刻又可能发散。因而本批既未建立
$\liminf B_R>0$，也未将相对证书升级为固定宏观四源的正绝对质量。
固定纯幂归一化、全序列律唯一性与完整共形结论同样未由这里建立。

## 来源与依赖

- [P1] M. Aizenman, H. Duminil-Copin and V. Sidoravicius,
  *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*,
  Communications in Mathematical Physics **334** (2015), 719–742，
  [arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3)。
  已读取一手 PDF；临界三维最近邻结论及 (1.3) 支付
  $m_c(h)\to0$，没有从中取磁化指数。
- [P2] H. Duminil-Copin and R. Panis,
  *New lower bounds for the (near) critical Ising and $\varphi^4$
  models' two-point functions*,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，
  (1.6)–(1.7)；本批只使用原临界自由态的 $cR\le\chi_R\le CR^2$。
- [P3] C. M. Newman and W. Wu,
  *Lee–Yang Property and Gaussian Multiplicative Chaos*,
  Communications in Mathematical Physics **369** (2019), 153–170，
  [arXiv:1708.08820v3](https://arxiv.org/pdf/1708.08820)。
  已读取 §1 的非负加权 Ising 说明及 Proposition 13 的乘积表示。
  PE7 的有限源推导已有于 session-2 pressure-scaling 的 LY1–LY3
  及 conditional-nonlinearity 的 CN17。
- [P4] J. L. Lebowitz, *GHS and other Inequalities*,
  Communications in Mathematical Physics **35** (1974), 87–92，
  [(1.8) 的一手 PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)。
  本稿使用普通非负场 GHS、FKG 及 plus pin 的极限处方；
  没有使用未另行证明的 signed Loewner 输入。
- [R1] 本单元 [source-separation.md](source-separation.md)，SS12–SS15；
  [pin-budget.md](pin-budget.md)，PB16–PB32c；以及 session-2
  [conditional-nonlinearity.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md)，
  CN3、CN17。保持它们的实际方差归一化和固定源外盒极限次序。
- [R2] Phase 1 固定快照
  [magnetic-saturation-mesoscopic-defect.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/magnetic-saturation-mesoscopic-defect.md)。
  全文只读；其硬支撑饱和下界和 Lee–Yang 乘积属于已有输入。
- [R3] session-2
  [pressure-scaling.md](https://github.com/TheorySwampland/ising-model-cache/blob/bd2d5fc05459b567c170fc01b952ba95698f5e70/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-scaling.md)，
  LY1–LY3；当前固定快照只读。本文重列其所需的有限源证明，
  不以该稿未支付的压力指数或非塌缩假设作为输入。
- [R4] session-10 固定快照
  [field-removal-source-budget.md](https://github.com/TheorySwampland/ising-model-cache/blob/bd2d5fc05459b567c170fc01b952ba95698f5e70/research/critical-3d-ising-conformal-limit-phase-2-session-10/work/field-removal-source-budget.md)，
  FS5、FS12。已全文只读；另读取同快照 distinct_pin_budget.md
  以确认其任意源重复标签结论的范围。PE24 采用明确的 FS5 正证书，
  不采用该稿数值温度区间假设。

