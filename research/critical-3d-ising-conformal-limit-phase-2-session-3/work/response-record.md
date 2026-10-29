# 响应加权的实际 pin 记录：计数、时间后验与介观覆盖

日期：2026-10-29。研究基线：ising-model-cache/main，
51f508d6adac2c2e2b56461c02457646da5acf4b。
状态：本批作者完整推导，未安排独立复核。
本稿只创建新的记录，不修改已发布稿件。

## 结果与用途

[nonlinear-response-measure.md](nonlinear-response-measure.md) 的 NM1
保留时间和三个响应源，却不保留 pin 记录。本稿将正响应测度提升到
**时间、全部 Poisson 记录及三个响应源**的联合空间，证明如下性质。

1. 给定完整记录及响应源后，时间的条件密度精确为
   $t^n e^{-W_Rt-F_R(t)}$ 的归一化，其中 $n$ 是记录总次数。
   因而时间在给定总次数后，与记录位置及响应源位置条件独立。
2. 任意 $o(W_R)$ 的总记录数只承载 $o(1)$ 响应质量；另一方面
   总记录数为 $o(W_R^2)$，依响应联合概率成立。
   总次数、不同 pin 数与 $tW_R$ 的比值均趋于一。
3. 即使经过三阶响应加权，实际 pin 的经验位置分布仍趋于
   $f(u)\,du/\int f$。这不是三个响应源自身的边缘，也没有用它替换
   原两点源律。
4. 在承载 $1-o(1)$ 响应质量的时间窗内，每个 $f\ge\delta$ 的原尺度
   bulk 点，周围半径
   $r_R(t)\asymp_{f,\delta}(\log R/(t b_R))^{1/3}=o(R)$ 的格点球中，
   都有与 $\log R$ 同阶的真实 plus pins，依响应联合概率趋于一。
   对三个响应源可同时使用这一结论，损失至多 $C_f\delta+o(1)$。

这些结论约束了**承载响应的记录本身**。正响应不能靠少数 pin，
也不能集中在具有异常宏观源剖面或介观大空洞的罕见记录上。
仍未证明响应总记录数在 $O(W_R)$ 内紧，从而未获得固定时间捕获。
本稿没有把 pin 的几何邻近本身当成条件非线性响应的正下界。

## 1. 原模型和保留 multiplicities 的真实联合律

保持原三维临界最近邻 Ising 自由态 $\mu$，固定非零非负
$f\in C_c^\infty(\mathbb R^3)$。沿用实际方差归一化

$$
\begin{gathered}
w_i=b_Rf(i/R),\quad X_R=\sum_iw_i\sigma_i,\quad
\mu X_R^2=1,\quad W_R=\sum_iw_i,\\
c_i=\mu(X_R\sigma_i),\quad M_R=\max_{w_i>0}c_i,
\quad F_R(t)=\log\mu e^{tX_R},\quad \mu_{R,t}=e^{tX_R-F_R(t)}\mu.
\end{gathered}
\tag{RR1}
$$

为避免与总记录数混淆，本稿将纯 pin 响应的完整总质量记为
$\mathfrak n_R$。令

$$
H_R=W_R\|w_R\|_\infty,\qquad \eta_R=m_c(H_R).
\tag{RR2}
$$

已有 SS12–SS13、PB23、PS36、PS46 给

$$
\begin{gathered}
W_R^2\asymp_f R^3/\chi_R,\quad
c_fR\le W_R^2\le C_fR^2,\quad M_RW_R\le A_f,\\
H_R\asymp_f\chi_R^{-1}\le C_f/R,\quad
\eta_R\longrightarrow0,\quad
1-\left(1+\tfrac32A_f\right)\eta_R\le\mathfrak n_R\le1.
\end{gathered}
\tag{RR3}
$$

其中 $\chi_R$ 是原临界两点函数在半径 $R$ 内的和。
所有估计统一于充分大的全部尺度；没有选择 regular scales。

以下有限源代数先暂略 $R$。令 $S=\{i:w_i>0\}$。
对 Poisson 记录 $\mathbf n=(n_i)_{i\in S}\in\mathbb N^S$，写
$A(\mathbf n)=\{i:n_i>0\}$、$N(\mathbf n)=\sum_i n_i$。
真实记录律为

$$
\pi_t^{\mathrm P}(\mathbf n)=
\frac{\mu(\sigma_{A(\mathbf n)}=+)}{e^{tW+F(t)}}
\prod_{i\in S}\frac{(2tw_i)^{n_i}}{n_i!}.
\tag{RR4}
$$

归一化可直接检验：对记录求和后得到
$\mu\exp(2t\sum_iw_i\mathbf1_{\{\sigma_i=+\}})
=e^{tW+F(t)}$。
等价地，先取 $\sigma\sim\mu_t$，再给定 $\sigma$ 独立取
$N_i\sim\operatorname{Poisson}(2tw_i\mathbf1_{\{\sigma_i=+\}})$。
给定记录的自旋律精确为 $\mu_A=\mu(\,\cdot\mid\sigma_A=+)$。
遗忘 multiplicities 后就是 PE26、PS6、NM3 的真实重加权记录律
$\pi_t$，而不是独立抽点律。

对三个有序响应源 occurrences，令

$$
D_A(i,j,k)=-\kappa_{3,\mu_A}(\sigma_i,\sigma_j,\sigma_k)\ge0,
\qquad K_A=\sum_{ijk}w_iw_jw_kD_A(i,j,k).
\tag{RR5}
$$

普通 plus-pin GHS 支付正性。定义正联合测度

$$
\widetilde{\mathsf N}(dt,\mathbf n,i,j,k)
=w_iw_jw_kD_{A(\mathbf n)}(i,j,k)
  \pi_t^{\mathrm P}(\mathbf n)\,dt,
\qquad
\mathbb Q_R=\widetilde{\mathsf N}_R/\mathfrak n_R.
\tag{RR6}
$$

遗忘记录后，正好得到 NM5 的 $\mathsf N_R$；因此总质量为
$\mathfrak n_R$。充分大时它严格为正，$\mathbb Q_R$ 为概率律。
在这条概率律下，把随机时间记为 $T$。

若 $A=\varnothing$，零场自旋翻转使 $D_A=0$，故 $N\ge1$
$\mathbb Q_R$-几乎处处。若某个响应源已属于 $A$，对应自旋是常数，
三阶累积量同样为零。三个响应源始终未被实际记录 pin。

## 2. 给定总次数后的精确时间后验

把 RR4 中所有 $t$ 因子提出。对任何具有正响应权重的完整记录及
响应源，时间条件密度为

$$
\boxed{
q_n(t)=\frac{t^n e^{-Wt-F(t)}}{I_n},\qquad
I_n=\int_0^\infty s^n e^{-Ws-F(s)}\,ds,
\qquad n=N(\mathbf n).
}
\tag{RR7}
$$

其余的源权重、条件事件概率和 $D_A$ 都与 $t$ 无关。
所以 RR7 不仅适用于给定 $N$；它说明

$$
T\ \perp\!\!\!\perp\ (\mathbf n,i,j,k)\ \bigm|\ N
\quad\text{在 }\mathbb Q_R\text{ 下成立。}
\tag{RR8}
$$

这是保留实际记录后的精确分解，没有把响应加权忽略掉。
因为 $0\le F(t)\le Wt$，有
$n!/(2W)^{n+1}\le I_n\le n!/W^{n+1}$。

更有用的是随机序比较。本文的 Gamma 参数采用 shape 和 rate：

$$
\boxed{
\operatorname{Gamma}(n+1,2W)
\preceq_{\mathrm{st}}\mathcal L(T\mid N=n)
\preceq_{\mathrm{st}}\operatorname{Gamma}(n+1,W).
}
\tag{RR9}
$$

对右边，RR7 相对于 rate $W$ 的 Gamma 密度比正比于
$e^{-F(t)}$，是非增函数。对左边，密度比正比于
$e^{Wt-F(t)}$，其导数符号由 $F'(t)\le W$ 给出。单调密度比蕴含
上述随机序；也可对任意递增测试直接用一维协方差符号证明。

此外，对 $t^{n+1}e^{-Wt-F(t)}$ 积分求导，得到精确条件恒等式

$$
\boxed{
\mathbb E_{\mathbb Q_R}\!\left[T(W+F'(T))\mid N=n\right]=n+1.
}
\tag{RR10}
$$

这里没有利用 NM1 去转移无界时间矩。RR10 是在真实记录联合律中
逐个有限 $n$ 的直接计算。

## 3. 少量记录不能承载响应，以及计数与时间的定量对应

令 $\mathcal N(t)=\int_0^t\mathbb E_{\pi_s}K_A\,ds$。
PS2、GHS 和 Lee–Yang 的有限源方差亏损界给

$$
\begin{gathered}
\mathcal N(t)\le1-v_t+MF'(t)\le t^2+Mt,\\
\mathfrak n-\mathcal N(t)\le\mathbb E_{\pi_t}v_A\le v_t,
\qquad
v_t\le\frac{Wm_c(t\|w\|_\infty)}t.
\end{gathered}
\tag{RR11}
$$

第一行使用 $B=-\kappa_4(X)\le2$ 及
$1-v_t\le Bt^2/2$，最后一行只在本稿原平移不变模型使用。
充分大时 $\mathfrak n_R\ge1/2$，因此这些界直接给 $\mathbb Q_R$
的时间分布上下尾估计。

### 3.1. $o(W_R)$ 记录的严格排除

固定 $p>0$。对整数 $k\ge0$，令

$$
a_k=\frac{2[(k+1)\log2+p\log W]}{W}.
\tag{RR12}
$$

RR9 和 Gamma 的指数矩
$\mathbb E e^{W\Gamma/2}=2^{n+1}$ 给
$\mathbb Q(T>a_k\mid N=n)\le W^{-p}$，对每个 $n\le k$ 成立。
于是

$$
\begin{aligned}
\mathbb Q_R(N\le k)
&\le\mathbb Q_R(T\le a_k)+W_R^{-p}\\
&\le2(a_k^2+M_Ra_k)+W_R^{-p}\\
&\le C_{f,p}\frac{(k+1+\log W_R)^2}{W_R^2}+W_R^{-p}.
\end{aligned}
\tag{RR13}
$$

特别地，任意整数族 $k_R=o(W_R)$ 都满足

$$
\boxed{\mathbb Q_R(N\le k_R)\longrightarrow0.}
\tag{RR14}
$$

这排除仅保留有限、对数阶、或任何 $o(W_R)$ 次 pin 记录的截断
能够捕获完整积分响应。它不表示原单 pin 预算
$\mathcal K_R=\sum_iw_iK_i$ 本身很小；后者是零时间增长率，
其权重与本稿时间积分下的少记录扇区不同。

### 3.2. 记录数为 $o(W_R^2)$

RR9 的另一方向给：对 $n\ge k$，

$$
\mathbb Q\!\left(T\le\frac{k}{4W}\mid N=n\right)
\le e^{-c_0k},\qquad c_0=\log2-\tfrac12>0.
\tag{RR15}
$$

这由 rate $2W$ Gamma 的负指数矩直接得到。
取 $k=\lceil\varepsilon W_R^2\rceil$，其中固定 $0<\varepsilon<1$。
RR11、$m_c$ 的单调性及 $\mathfrak n_R\ge1/2$ 给

$$
\boxed{
\mathbb Q_R(N\ge\lceil\varepsilon W_R^2\rceil)
\le C_f\eta_R/\varepsilon+e^{-c\varepsilon W_R^2}.
}
\tag{RR16}
$$

取整只改变充分大尺度上的固定常数。故 $N/W_R^2\to0$
依响应联合概率成立。

### 3.3. 相对时间噪声消失

还可把 RR9 的两倍范围收紧到相对误差趋零。
在 $0\le t\le W_R$，$F_R'(t)\le W_R\eta_R$。
所以 RR7 截断到 $[0,W_R]$ 后，相对于
$\operatorname{Gamma}(n+1,(1+\eta_R)W_R)$ 的密度比非减；
相对于 rate $W_R$ Gamma 的密度比非增。

对任意固定 $0<\varepsilon<1/2$，充分大时 $\eta_R\le\varepsilon/4$。
若 $n\le W_R^2/2$，rate $(1+\eta_R)W_R$ 的 Gamma 在
$[0,W_R]$ 中的概率至少为一个固定正常数；例如用其均值与 Markov
不等式即可。Gamma 的 Chernoff 界遂给

$$
\mathbb Q_R\!\left(
\left|\frac{W_RT}{n+1}-1\right|>\varepsilon\ \middle|\ N=n
\right)
\le C e^{-c\varepsilon^2(n+1)}.
\tag{RR17}
$$

上尾可直接用 RR9 的未截断 rate $W_R$ Gamma；下尾使用刚才的
截断密度比。RR14 使 $N\to\infty$，RR16 排除 $N>W_R^2/2$。
故

$$
\boxed{\frac{N}{TW_R}\longrightarrow1
\quad\text{依 }\mathbb Q_R\text{ 概率。}}
\tag{RR18}
$$

这不是将普通记录的计数集中直接移植给响应加权律，而是使用了
RR7 的精确后验。

## 4. 控制响应偏置的简单支配

空间结论需要在真正的响应加权下支付罕见记录的概率。
不必为此引入额外的任意符号场比较。
由于 $|X|\le W$、$|X-m_A|\le2W$ 以及普通 GHS 的 $v_A\le1$，

$$
\boxed{
0\le K_A=-\mu_A(X-m_A)^3
\le2Wv_A\le2W.
}
\tag{RR19}
$$

因此任意只涉及记录的事件 $E_t$，在 $0\le t\le W_R$ 上满足

$$
\widetilde{\mathsf N}_R
 \{t\in I,\ \mathbf n\in E_t\}
\le2W_R\int_I\pi_t^{\mathrm P}(E_t)\,dt
\le2W_R^2\sup_{t\in I}\pi_t^{\mathrm P}(E_t).
\tag{RR20}
$$

对于只涉及访问集合的事件可将 $\pi_t^{\mathrm P}$ 换成 $\pi_t$。
RR3 给 $W_R^2\le C_fR^2$，所以指数小或足够高次多项式小的普通
记录偏差，可以严格转移到完整响应联合律。这里并未声称任意
$o(1)$ 普通记录事件都可转移。

令

$$
L_R=\log(2+R),\qquad t_{0,R}=L_R^4/W_R,
\qquad I_R=[t_{0,R},W_R].
\tag{RR21}
$$

由 RR11、$M_RW_R\le A_f$ 和 $W_R^2\ge c_fR$，

$$
\boxed{
\mathbb Q_R(T\notin I_R)
\le C_f\bigl(\eta_R+L_R^8/R\bigr)\longrightarrow0.
}
\tag{RR22}
$$

本稿以下只在这个已支付的全响应质量窗口中使用 RR20。

## 5. 响应加权记录仍保持原 $f$ 剖面

令 $D\subset\mathbb R^3$ 为固定有界矩形，且
$q_D=\int_D f/\int f>0$。记

$$
S_{D,R}=\{i:i/R\in D\},\quad
W_{D,R}=\sum_{i\in S_{D,R}}w_i,\quad
X_{D,R}=\sum_{i\in S_{D,R}}w_i\sigma_i.
\tag{RR23}
$$

非负相关使零场 $\operatorname{Var}(X_{D,R})\le1$。
并且 $W_{D,R}/W_R\to q_D>0$。
在 $t\le W_R$，实际外场的每个自旋均值至多 $\eta_R$，所以
$\mu_{R,t}X_{D,R}\le\eta_RW_{D,R}$。

对 $X_{D,R}$ 的正额外源，GHS 给以零场方差为参数的右侧
sub-Gaussian 界。左侧则用 $\mu_{R,t}$ 随非负场随机增大，先比较到
零场，再用零场自旋翻转。因此，对

$$
\delta_R=\eta_R+H_R+L_R^{-1}\longrightarrow0,
\tag{RR24}
$$

统一于 $t\in I_R$ 有

$$
\mu_{R,t}\{|X_{D,R}|>2\delta_RW_{D,R}\}
\le2\exp[-c_D\delta_R^2W_R^2].
\tag{RR25}
$$

给定 $\sigma\sim\mu_{R,t}$ 后，实际不同 pin 指示量独立，参数为
$(1-e^{-2tw_i})\mathbf1_{\{\sigma_i=+\}}$。
利用 $1-e^{-2x}=2x+O(x^2)$ 及 $t\|w_R\|_\infty\le H_R$，
其在 $D$ 中的条件均值为

$$
t(W_{D,R}+X_{D,R})+O(t^2\|w_R\|_\infty W_{D,R}).
\tag{RR26}
$$

在 RR25 的好事件上，这与 $tW_{D,R}$ 的相对差为 $O(\delta_R)$。
独立 Bernoulli Chernoff 界于是给

$$
\sup_{t\in I_R}\pi_t
\left\{\left|\frac{|A\cap S_{D,R}|}{tW_{D,R}}-1\right|
>C\delta_R\right\}
\le C_D\left[e^{-c_D\delta_R^2t_{0,R}W_R}
              +e^{-c_D\delta_R^2W_R^2}\right]
\le C_De^{-c_DL_R^2}.
\tag{RR27}
$$

最后一步用 $\delta_R\ge L_R^{-1}$ 和 $W_R^2\ge c_fR$。
若保留 multiplicities，给定自旋的计数是 Poisson，条件均值恰为
$t(W_{D,R}+X_{D,R})$，相同 Chernoff 推导也适用。

RR20 的 $O(R^2)$ 因子被 RR27 支付。结合 RR22，即有

$$
\boxed{
\frac{|A\cap S_{D,R}|}{TW_{D,R}}\longrightarrow1,
\qquad
\frac{\sum_{i\in S_{D,R}}N_i}{TW_{D,R}}\longrightarrow1
\quad\text{依 }\mathbb Q_R\text{ 概率。}
}
\tag{RR28}
$$

取 $D$ 包含整个源支撑，得到
$|A|/(TW_R)\to1$。因此，结合 RR18，重复记录占比消失：

$$
\frac{N-|A|}{N}\longrightarrow0.
\tag{RR29}
$$

对有限矩形分割使用 RR28，再逼近紧支撑上的连续测试，得到两种
记录经验测度的弱集中：

$$
\boxed{
\frac1{|A|}\sum_{i\in A}\delta_{i/R},\qquad
\frac1N\sum_iN_i\delta_{i/R}
\ \Longrightarrow\ \frac{f(u)\,du}{\int f}
\quad\text{依 }\mathbb Q_R\text{ 概率。}
}
\tag{RR30}
$$

零 $f$ 质量的分块可由有限分割与总计数处理；所有位置都在同一个
固定紧集内。RR30 保留原记录强度 $w_i/W_R$ 的空间剖面。
它没有把响应源边缘 $w_i c_i$ 误写成 $w_i/W_R$。

## 6. 响应记录在正源 bulk 中的介观覆盖

固定 $0<\delta<\|f\|_\infty$ 和任意误差幂 $p>0$。
下面常数允许依赖 $f,\delta,p$。取足够大的固定 $L_\delta$，并定义

$$
r_R(t)=\left\lceil
\left(\frac{L_\delta\log(2+R)}{t b_R}\right)^{1/3}
\right\rceil,
\qquad t\in I_R.
\tag{RR31}
$$

所有球使用 $\ell^\infty$ 距离。
因为 $b_RR^3\asymp_fW_R$，有

$$
\sup_{t\in I_R}\frac{r_R(t)}R\le C_{f,\delta,p}L_R^{-1}\to0.
\tag{RR32}
$$

又因 $t b_R\le W_Rb_R\le C_f/\chi_R\le C_f/R$，

$$
\inf_{t\in I_R}r_R(t)\ge c_{f,\delta,p}(R L_R)^{1/3},
\qquad
\sup_{t\in I_R}t b_R r_R(t)^2
\le C_{f,\delta,p}R^{-1/3}L_R^{2/3}\to0.
\tag{RR33}
$$

### 6.1. 明确的空洞上界

若 $f(i/R)\ge\delta$，RR32 与 $f$ 的连续性使充分大时
$f(j/R)\ge\delta/2$ 对 $j\in B(i,r_R(t))$ 成立。
对任意这样的球 $B$，记 $W_B=\sum_{j\in B}w_j$、
$X_B=\sum_{j\in B}w_j\sigma_j$、$V_B=\mu X_B^2$。
原临界红外界给

$$
W_B\ge c_\delta b_R r^3,\qquad
V_B\le C_f b_R^2r^3\chi_{2r}\le C_f b_R^2r^5.
\tag{RR34}
$$

精确条件独立记录给

$$
\begin{aligned}
\pi_t(A\cap B=\varnothing)
&=e^{-tW_B}\mu_t e^{-tX_B}\\
&\le e^{-tW_B}\mu e^{-tX_B}
\le\exp[-tW_B+t^2V_B/2].
\end{aligned}
\tag{RR35}
$$

第一比较只用实际非负场相对零场的随机单调性；测试
$e^{-tX_B}$ 为递减函数。最后一界是零场非负源的 GHS 高斯上界。
RR33–RR34 使指数中的二次项小于线性项的一半，因此

$$
\pi_t(A\cap B(i,r_R(t))=\varnothing)
\le\exp[-c_\delta L_\delta L_R].
\tag{RR36}
$$

这是真实记录律的空洞估计，不是独立 Bernoulli pin 的替代计算。

### 6.2. 实际 pin 数达到对数阶

还可将“非空”加强为对数阶局部 pin 数。
零场尾界及正场单调性给

$$
\mu_t(X_B<-W_B/2)
\le\exp[-W_B^2/(8V_B)]\le e^{-c_\delta r}.
\tag{RR37}
$$

在补事件上，球内加权 plus 自旋质量至少是 $W_B/4$。
因为 $t\|w_R\|_\infty\le H_R\to0$，条件 pin 数的均值至少为
$c_\delta t b_Rr^3\ge c_\delta L_\delta L_R$，且总是至多
$C_f t b_Rr^3\le C_{f,\delta,p}L_R$。
条件 Bernoulli 的两侧 Chernoff 界与 RR37 因而给

$$
\pi_t\!\left\{
|A\cap B(i,r_R(t))|\notin[c_{f,\delta,p}L_R,C_{f,\delta,p}L_R]
\right\}
\le e^{-c_\delta r_R(t)}+C e^{-c_\delta L_\delta L_R}.
\tag{RR38}
$$

对所有 $f(i/R)\ge\delta$ 的格点取并集，数量为 $O_f(R^3)$；
再用 RR20 支付响应偏置的 $O_f(R^2)$ 因子。
RR33 的最小半径使第一项超过任何固定多项式阶地消失；
选足够大的固定 $L_\delta$ 支付第二项。于是可使

$$
\boxed{
\mathbb Q_R\!\left\{
T\in I_R,\ \exists i:\ f(i/R)\ge\delta,\quad
|A\cap B(i,r_R(T))|\notin
[c_{f,\delta,p}L_R,C_{f,\delta,p}L_R]
\right\}
\le C_{f,\delta,p}R^{-p}.
}
\tag{RR39}
$$

所以在正源 bulk 的每个点，都能找到许多实际 plus pins。
它们来自同一个真实记录 $A$，不是为每个点重新抽取的独立记录。

### 6.3. 对实际三个响应源的应用

NM27 给未归一化响应的单源边缘不超过
$p_R(i)=w_ic_i$。SS12–SS13 还给
$p_R(i)\le C_f f(i/R)R^{-3}$，因此

$$
\mathbb Q_R\{\min_{a=1,2,3} f(i_a/R)<\delta\}\le C_f\delta.
\tag{RR40}
$$

结合 RR22 和 RR39，三个响应源周围的 RR31 球同时具有对数阶
实际 pins，其联合概率至少为

$$
1-C_f\delta-C_f(\eta_R+L_R^8/R)-C_{f,\delta,p}R^{-p}.
\tag{RR41}
$$

先固定 $\delta$，再令 $R\to\infty$，最后可令 $\delta\downarrow0$。
每个响应源自身未被 pin，这是 RR6 的零核事实；附近 pins 是其他
格点。除非再提供响应源之间的分离，不声称三个球使用的 pin 集
互不相交。

## 7. 研究含义与尚未支付的集体几何

本稿获得的约束同时保留了实际记录、响应时间与三个源。
时间后验仅依赖记录总次数，少记录截断不能捕获完整质量；承载
响应的记录有原 $f$ 剖面，并具有定量介观覆盖。响应加权并不能
挑出足够异常的宏观剖面或大空洞来规避这些估计。

这些结果并未给出固定时间正幅度。RR14–RR18 允许总次数介于
$W_R$ 与 $o(W_R^2)$ 之间并向前者的任意大倍数移动。
局部覆盖同样不说明这些 pins 已通过原随机电流产生足够强的
宏观相互作用。将邻近、低密度或经验剖面直接替换成这样的相互作用
下界，仍缺少模型定理。

一个可继续的具体对象是：在本稿已证明典型的实际记录族中，分析
由许多 diffuse plus pins 共同导致的条件三阶响应，能否在总次数
$O(W_R)$ 时获得固定质量。根任务同期的 pin-poissonization 路线
研究普通记录律与独立 pin 生长的比较；本稿没有采用该比较作为
输入，也没有把普通记录 TV 接近自动提升为响应加权 TV。
二者可在各自误差已支付的范围内衔接。

## 来源、次序和证明边界

- [R1] 本单元 [pin-evolution.md](pin-evolution.md)，PE26–PE28：
  精确重加权记录、自旋边缘及条件独立 Poisson/Bernoulli 表示。
- [R2] 本单元 [pin-selection.md](pin-selection.md)，PS2、PS35、
  PS36、PS40、PS44–PS46：纯响应累计比较、固定剖面常数、尾质量
  与完整总预算。RR7 的时间后验、RR13 的记录数门槛及响应加权
  空间典型性在本稿直接推导。
- [R3] 本单元
  [nonlinear-response-measure.md](nonlinear-response-measure.md)，
  已全文读取；采用其 NM5、NM27 的正测度和原源边缘支配。
  不从 NM1 或 NM22 推出携带记录的联合测度比较。
- [R4] 本单元 [source-separation.md](source-separation.md)，
  SS12–SS13，及 [pin-budget.md](pin-budget.md)，PB21–PB25：
  $V_R\asymp_fR^3\chi_R$、单点源边缘控制及 $M_RW_R\le A_f$。
- [P1] J. L. Lebowitz, *GHS and other Inequalities*,
  Communications in Mathematical Physics **35** (1974), 87–92，
  [一手 PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)。
  正额外场尾界、plus-pin 方差上界均只用普通非负场 GHS。
  左尾通过与零场的随机单调性取得，没有应用混合符号场 GHS。
- [P2] H. Duminil-Copin and R. Panis,
  *New lower bounds for the (near) critical Ising and $\varphi^4$
  models' two-point functions*,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，
  (1.6)–(1.7)。只用已在本单元采用的原临界两点上下界，支付
  $cR\le\chi_R\le CR^2$ 及球内 $V_B\le Cb_R^2r^5$。
- [P3] M. Aizenman, H. Duminil-Copin and V. Sidoravicius,
  *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*,
  [arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3)，
  Communications in Mathematical Physics **334** (2015), 719–742。
  仅用其实际临界磁化连续性使 $\eta_R\to0$。

有限源表示先在有限自由图成立，再固定 $R$ 耗尽自由盒。
实际空间估计在原无限自由态中使用平移不变两点函数。
全时间记录后验 RR7 的积分逐个固定有限源定义；其余增长时间估计
用 RR11、RR20 支付尾部与响应偏置，没有交换未经控制的极限。
全文没有采用 DSS 或 signed Loewner 输入，也未声称正 Binder
振幅、纯幂归一化或共形极限已被解决。

