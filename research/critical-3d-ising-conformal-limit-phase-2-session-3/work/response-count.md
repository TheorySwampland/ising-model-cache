# 响应记录的去 Poisson 化：校准时间、Gaussian 时钟噪声与不同 pin 数

日期：2026-10-29。研究基线：ising-model-cache/main，
1f531937af2adc23b6327716f3c21a77b242da7f。
本单元此前一批结果在 15b515e 发布，此后相关输入未变。
状态：本批作者完整推导，未安排独立复核。

## 结果与范围

本稿继续 [response-record.md](response-record.md) 的真实正响应联合律，
同时保留响应时间、完整 Poisson 记录及三个响应源。主要结果是：

1. 对每个记录总次数 $n$，时间后验在全变差中接近一个明确的校准
   Gamma 律，有限尺度误差至多 $(n+1)/(2W_R^2)$。
   将此界在实际响应计数分布下平均，得到完整联合律的误差
   $O_f(\eta_R\log(e/\eta_R)+W_R^{-2})$。
2. 用记录数定义的校准时刻 $\tau_{R,N}$ 满足
   $T-\tau_{R,N}\to0$ 依响应联合概率；有界加性误差的平均至多
   $C_f(\sqrt{\eta_R}+W_R^{-1})$。
   这不要求响应时间紧，也不要求它停留在固定区间。
3. 经过校准和标准化后的时间噪声趋于标准正态，并在全变差意义下
   与整个实际记录及三个响应源渐近独立。
4. 原临界固定源估计进一步使重复次数
   $D=N-|A|$ 满足 $D/\sqrt N\to0$。因此上述 Gamma 时间描述和
   Gaussian 时钟噪声均可改用实际不同 pin 数 $|A|$。
5. 所有时间阈值，包括增长阈值，都能以统一误差换成校准的有限
   记录数阈值，并允许附加任意记录或空间源事件。

这是关于随机记录时钟的极限定理，不是关于 Ising 场的 Gaussian
极限。响应加权的计数边缘仍可能逃向 $W_R$ 的增长倍数；本稿没有
证明固定时间捕获或正 Binder 振幅。

## 1. 保持原源与实际响应联合律

保持原三维临界最近邻 Ising 自由态、固定非零非负
$f\in C_c^\infty(\mathbb R^3)$ 和实际方差归一化。写

$$
\begin{gathered}
w_i=b_Rf(i/R),\quad X_R=\sum_iw_i\sigma_i,\quad \mu X_R^2=1,
\quad W_R=\sum_iw_i,\\
F_R(t)=\log\mu e^{tX_R},\quad m_R(t)=F_R'(t),\quad v_R(t)=F_R''(t),\\
H_R=W_R\|w_R\|_\infty,\quad \eta_R=m_c(H_R)\longrightarrow0.
\end{gathered}
\tag{CT1}
$$

沿用 RR4–RR6。实际 Poisson 记录为 $\mathbf N=(N_i)$，
$A=\{i:N_i>0\}$，$N=\sum_iN_i$，$K=|A|$。
三个有序响应源记为 $\mathbf i=(i_1,i_2,i_3)$。
令 $\mathbb Q_R$ 为完整正 pin 响应归一化后的联合律，
$\mathfrak n_R$ 为归一化前的总质量。它的密度为

$$
\begin{aligned}
\mathfrak n_R\,\mathbb Q_R(dt,\mathbf N,\mathbf i)
={}&dt\;\frac{\prod_a w_{i_a}\,
 [-\kappa_{3,\mu_A}(\sigma_{i_1},\sigma_{i_2},\sigma_{i_3})]
 \mu(\sigma_A=+)}{e^{tW_R+F_R(t)}}\\
&\hspace{15mm}\cdot\prod_j\frac{(2tw_j)^{N_j}}{N_j!}.
\end{aligned}
\tag{CT2}
$$

其中 $\mu_A=\mu(\,\cdot\mid\sigma_A=+)$。全部权重均非负，
原源和条件事件概率没有被改变。充分大时
$1-C_f\eta_R\le\mathfrak n_R\le1$，所以归一化有效。

记 $\mathbb L_R$ 为 $\mathbb Q_R$ 下完整记录及三源的边缘。
RR7–RR8 已证明，给定这一边缘变量后，时间后验只依赖 $N=n$：

$$
q_{R,n}(t)=\frac{t^n e^{-W_Rt-F_R(t)}}{I_{R,n}},\qquad
I_{R,n}=\int_0^\infty s^n e^{-W_Rs-F_R(s)}\,ds.
\tag{CT3}
$$

响应下 $N\ge1$。以下有限源推导暂略下标 $R$。
普通 GHS、零场自旋翻转及实际方差归一化给

$$
0\le v(t)\le1,
\qquad 0\le m(t)\le\min(t,W),
\qquad t v(t)\le m(t)\quad(t\ge0).
\tag{CT4}
$$

最后一式来自 $v$ 非增和 $m(t)=\int_0^tv(s)ds$。

## 2. 每个计数的校准 Gamma 定理

定义严格递增函数

$$
g_R(t)=t[W_R+m_R(t)].
\tag{CT5}
$$

有 $g_R'(t)=W_R+m_R(t)+tv_R(t)\ge W_R$。
对整数 $n\ge1$，令

$$
\alpha_n=n+1,\qquad
\tau_{R,n}=g_R^{-1}(\alpha_n),\qquad
\lambda_{R,n}=W_R+m_R(\tau_{R,n}).
\tag{CT6}
$$

于是 $\lambda_{R,n}\tau_{R,n}=\alpha_n$，且
$\alpha_n/(2W_R)\le\tau_{R,n}\le\alpha_n/W_R$。
Gamma 参数采用 shape 和 rate。记
$\gamma_{R,n}=\operatorname{Gamma}(\alpha_n,\lambda_{R,n})$，
其均值正是 $\tau_{R,n}$。

**定理 CT-A。** 对每个固定有限源及每个 $n\ge1$，

$$
\boxed{
d_{\rm TV}(q_{R,n},\gamma_{R,n})
\le\min\!\left\{1,\frac{n+1}{2\lambda_{R,n}^2}\right\}
\le\min\!\left\{1,\frac{n+1}{2W_R^2}\right\}.
}
\tag{CT7}
$$

这里 $d_{\rm TV}$ 是 usual total-variation distance，即密度差
绝对值积分的一半。

**证明。** 暂写 $\tau=\tau_n$、$\lambda=\lambda_n$。令

$$
D_F(t,\tau)=F(t)-F(\tau)-m(\tau)(t-\tau).
\tag{CT8}
$$

凸性及 $F''\le1$ 给
$0\le D_F(t,\tau)\le(t-\tau)^2/2$，对全部 $t\ge0$ 成立。
直接比较 CT3 与 Gamma 密度，得到精确倾斜

$$
q_n(dt)=\frac{e^{-D_F(t,\tau)}}{Z_n}\gamma_n(dt),
\qquad Z_n=\mathbb E_{\gamma_n}e^{-D_F(T,\tau)}\le1.
\tag{CT9}
$$

由于 $0\le e^{-D_F}\le1$，可把 $\gamma_n$ 写成
$Z_nq_n+(1-Z_n)\rho_n$，其中 $\rho_n$ 是一个概率律。
所以 $d_{\rm TV}(q_n,\gamma_n)\le1-Z_n$，而

$$
1-Z_n\le\mathbb E_{\gamma_n}D_F(T,\tau)
\le\frac12\operatorname{Var}_{\gamma_n}T
=\frac{n+1}{2\lambda_n^2}.
\tag{CT10}
$$

这证明 CT7。不需要 $n$ 固定，也不需要 $\tau_n$ 有界。
当 $n=o(W_R^2)$ 时，误差统一趋零。

### 一个精确二阶恒等式

CT3 还给一个无渐近误差的积分分部公式。
对可积的光滑测试 $h$，

$$
\mathbb E_{q_n}[(g(T)-\alpha_n)h(T)]
=\mathbb E_{q_n}[T h'(T)].
\tag{CT11}
$$

它直接来自 $t h(t)q_n(t)$ 的导数积分；以下多项式增长的测试
均有消失的端点项。取 $h=1$ 和 $h=g-\alpha_n$，得到

$$
\begin{aligned}
\mathbb E_{q_n}g(T)&=\alpha_n,\\
\mathbb E_{q_n}(g(T)-\alpha_n)^2
&=\alpha_n+\mathbb E_{q_n}[T^2v(T)]
\le2\alpha_n.
\end{aligned}
\tag{CT12}
$$

最后一步使用 $T^2v(T)\le Tm(T)\le g(T)$。
因为 $g^{-1}$ 是 $1/W$-Lipschitz，

$$
\boxed{
\mathbb E_{q_n}(T-\tau_n)^2\le\frac{2(n+1)}{W^2}.
}
\tag{CT13}
$$

还可取 $h(t)=t$ 得
$\operatorname{Cov}_{q_n}(T,g(T))=\mathbb E_{q_n}T$。
由 $g'\ge W$ 及 $\mathbb E g=\alpha_n$，有
$\operatorname{Var}_{q_n}T\le(n+1)/W^2$。
本稿对校准时刻的加性耦合使用 CT13。

## 3. 在实际响应计数下平均：整个联合律的定量界

RR16 的证明给以下统一尾界。令
$Y_R=(N+1)/W_R^2$；对 $4/W_R^2\le y\le1$，

$$
\mathbb Q_R(Y_R>y)
\le\min\{1,C_f\eta_R/y+e^{-c_fyW_R^2}\}.
\tag{CT14}
$$

为明确其范围，RR9 使 $N\ge k$ 时
$\mathbb Q_R(T\le k/(4W_R)\mid N)\le e^{-ck}$。
而 $k\le W_R^2$ 时，PS 的正预算及均匀场比较给
$\mathbb Q_R(T\ge k/(4W_R))\le C_fW_R^2\eta_R/k$。
取 $k\asymp yW_R^2$ 即得 CT14；小于 $4/W_R^2$ 的区间用概率一。

对尾概率积分，可得

$$
\begin{aligned}
\mathbb E_{\mathbb Q_R}\min(1,Y_R)
&\le C_f[\eta_R\log(e/\eta_R)+W_R^{-2}],\\
\mathbb E_{\mathbb Q_R}\min(1,\sqrt{Y_R})
&\le C_f[\sqrt{\eta_R}+W_R^{-1}].
\end{aligned}
\tag{CT15}
$$

例如第一行在 $y\asymp\eta_R$ 处分割积分；第二行对
$y^{-1/2}\mathbb Q_R(Y_R>y)$ 积分。指数尾项分别贡献
$O(W_R^{-2})$ 与 $O(W_R^{-1})$。这些是截断矩界，没有宣称
$\mathbb E N/W_R^2\to0$。

定义 $\widehat{\mathbb Q}_R$：先按真实边缘 $\mathbb L_R$ 抽取
全部记录及三个响应源，然后给定 $N=n$ 独立抽取
$T\sim\gamma_{R,n}$。空间记录的分布完全保留。
逐个条件律使用 CT7，再用 CT15，得到

$$
\boxed{
d_{\rm TV}(\mathbb Q_R,\widehat{\mathbb Q}_R)
\le C_f[\eta_R\log(e/\eta_R)+W_R^{-2}]
\longrightarrow0.
}
\tag{CT16}
$$

这是整个时间—记录—三源空间上的比较，允许任意有界联合观测。
它不近似 $\mathbb L_R$ 本身，也不把实际记录改成独立 pin 记录。

在原来的同一 $\mathbb Q_R$ 联合空间内，CT13 和 CT15 给

$$
\boxed{
\mathbb E_{\mathbb Q_R}
\min\{1,|T-\tau_{R,N}|\}
\le C_f(\sqrt{\eta_R}+W_R^{-1}).
}
\tag{CT17}
$$

因此 $T-\tau_{R,N}\to0$ 依响应联合概率，即使 $T$ 与 $\tau_{R,N}$
都逃向无穷。对任何一致有界且在时间变量上一致 Lipschitz 的测试，
可在保持记录和空间源不变时，将 $T$ 换成 $\tau_{R,N}$。
不从 CT17 推断未经截断的一阶或二阶误差矩趋零。

## 4. 与完整实际记录渐近独立的 Gaussian 时钟噪声

定义标准化时间残差

$$
Z_R=\frac{\lambda_{R,N}T-(N+1)}{\sqrt{N+1}}.
\tag{CT18}
$$

在 $\widehat{\mathbb Q}_R$ 下，给定记录后，其密度只是标准化的
$\operatorname{Gamma}(n+1,1)$ 密度。令 $\alpha=n+1$，该密度为

$$
p_\alpha(z)=
\frac{\sqrt\alpha}{\Gamma(\alpha)}
(\alpha+\sqrt\alpha z)^{\alpha-1}e^{-\alpha-\sqrt\alpha z}
\mathbf1_{\{z>-\sqrt\alpha\}}.
\tag{CT19}
$$

Stirling 公式和固定 $z$ 的 Taylor 展开给
$p_\alpha(z)\to(2\pi)^{-1/2}e^{-z^2/2}$。
两边都是概率密度，故由 Scheffé 引理，其全变差距离趋零。
RR13–RR14 已给 $N\to\infty$ 依 $\mathbb Q_R$ 概率；因此可先排除
固定小 $N$，再统一使用上述密度收敛。

将 CT16 与这一步合并，得到

$$
\boxed{
d_{\rm TV}\!\left(
\mathcal L_{\mathbb Q_R}(Z_R,\mathbf N,\mathbf i),
\mathcal N(0,1)\otimes\mathbb L_R
\right)\longrightarrow0.
}
\tag{CT20}
$$

第二个因子仍是每个 $R$ 的真实响应记录—三源边缘。
不要求这些边缘在某个固定空间中先有极限。
CT20 给比仅有边际中心极限定理更强的结论：标准化时钟噪声不能
携带响应记录的额外空间信息，任意有界记录—噪声联合测试均可转移。

这里的正态变量只描述 Poisson 记录所引入的时间涨落。
Ising 场 $X_R$ 的分布及其非高斯振幅不由 CT20 判定。

## 5. 所有时间阈值的统一去 Poisson 化

加性耦合还可用于不连续的时间阈值，且不必假设响应时间紧。
实际标量外场律 $\mu_{R,t}$ 下，$X_R-m_R(t)$ 有统一的双侧
1-sub-Gaussian 界：这沿用 PE35，只需沿同一非负源直线的 GHS
及零场自旋翻转。故

$$
0\le-F_R'''(t)
\le\mu_{R,t}|X_R-m_R(t)|^3
\le C_3,
\quad C_3=6\sqrt{\pi/2}
\tag{CT21}
$$

是一个可用的绝对常数。
NM22 的完整时间—三源全变差比较，使实际 pin 响应时间满足

$$
\mathbb Q_R(T\in I)\le C_3|I|+C_f\eta_R
\tag{CT22}
$$

对任意有限区间 $I$ 成立。这里只控制时间边缘的区间质量，
没有将 NM22 提升为未经证明的完整记录比较。

令 $E_R$ 为任意只涉及完整记录及三个响应源的事件，可随 $R$ 改变。
在同一联合空间中，若 $|T-\tau_{R,N}|\le\delta$，两个时间阈值
指示量的差只能出现在长度 $2\delta$ 的区间内。CT17、CT22 给

$$
\begin{aligned}
&\left|
\mathbb Q_R(T\le s,E_R)
-\mathbb Q_R(\tau_{R,N}\le s,E_R)
\right|\\
&\hspace{12mm}\le
C_f\frac{\sqrt{\eta_R}+W_R^{-1}}\delta
 +2C_3\delta+C_f\eta_R,
\qquad0<\delta\le1.
\end{aligned}
\tag{CT23}
$$

这个界统一于全部 $s\ge0$ 和全部 $E_R$。
又有 $\tau_{R,N}\le s\iff N+1\le g_R(s)$。
选取 $\delta\asymp\sqrt{\sqrt{\eta_R}+W_R^{-1}}$，证明

$$
\boxed{
\sup_{s\ge0}\sup_{E_R}
\left|
\mathbb Q_R(T\le s,E_R)
-\mathbb Q_R(N+1\le g_R(s),E_R)
\right|
\le C_f(\eta_R^{1/4}+W_R^{-1/2}).
}
\tag{CT24}
$$

这给保留任意空间或记录筛选的统一有限计数传递，不只是固定时间
总质量的标量等价。两个阈值相减可处理任意时间区间。
它仍未给右侧有限计数事件本身的正概率下界。

一个直接的计数分布约束是：对任意整数区间 $1\le a\le b$，
利用 $\tau_{R,b}-\tau_{R,a-1}\le(b-a+1)/W_R$，有

$$
\boxed{
\mathbb Q_R(a\le N\le b)
\le C_f\left[
\frac{b-a+1}{W_R}+\eta_R^{1/4}+W_R^{-1/2}\right].
}
\tag{CT24a}
$$

这里在需要时以同一反函数定义 $\tau_{R,0}=g_R^{-1}(1)$。
证明只需对 CT24 的两个端点相减，再用 CT22。
故任意长度为 $o(W_R)$ 的移动计数区间都只承载 $o(1)$ 响应质量，
不论该区间中心是否逃向无穷。这比仅排除从零开始的少记录截断
更强；仍允许一个宽度与 $W_R$ 可比的计数群整体漂移。

## 6. 原模型使重复记录在时钟涨落尺度上可忽略

到此为止的校准使用 Poisson 总次数 $N$。实际访问集合只有
$K=|A|$ 个不同 pins。RR29 的 $K/N\to1$ 不足以直接在 CT17 或
CT20 中用 $K$ 替换 $N$；需要更强的误差。

### 6.1. 原源的平方权重估计

由 $\sum_i f(i/R)^2\le C_fR^3$ 和实际方差比较，

$$
\sum_iw_i^2\le C_f/\chi_R.
\tag{CT25}
$$

原临界 Simon 下界给 $\chi_R\ge cR$，而
$W_R\le C_fR^{3/2}\chi_R^{-1/2}$，于是

$$
\boxed{W_R\sum_iw_i^2\le C_f.}
\tag{CT26}
$$

这是本节需要的实际三维固定源输入。

### 6.2. 重复次数的指数界及响应偏置

令 $D=N-K=\sum_i(N_i-1)_+$。给定 $\sigma\sim\mu_{R,t}$ 后，
$N_i$ 独立且参数不超过 $2tw_i$。对 $0\le\lambda\le1$，直接求
Poisson 级数给

$$
\mathbb E_{P\sim\mathrm{Pois}(\lambda)}e^{(P-1)_+}
\le e^{C\lambda^2}.
\tag{CT27}
$$

理由是 $P=0,1$ 时指数因子为一，余下级数从 $\lambda^2$ 起始，
并在 $\lambda\le1$ 上由固定常数控制。

取已支付的响应上时间窗

$$
U_R=W_R\sqrt{\eta_R},\qquad
L_R=\log(2+R),\qquad t_{0,R}=L_R^4/W_R.
\tag{CT28}
$$

PS43b、RR11 给
$\mathbb Q_R(T>U_R)\le C_f\sqrt{\eta_R}$，
$\mathbb Q_R(T<t_{0,R})\le C_fL_R^8/R$。
并且对充分大 $R$，$t_{0,R}<U_R$。
后一事实也可直接由 PE12、$B_R\le2$ 得到
$W_R\eta_R\ge\sqrt3/4$，故
$U_RW_R\ge cW_R^{3/2}\gg L_R^4$。

在 $0\le t\le U_R$ 上，$2t\|w_R\|_\infty\le2H_R\sqrt{\eta_R}\to0$。
因此 CT27 可对所有源点同时使用；即使再平均 $\mu_{R,t}$，仍有

$$
\boxed{
\log\mathbb E_{\pi_t^{\mathrm P}}e^D
\le C t^2\sum_iw_i^2
\le C_f\eta_RW_R.
}
\tag{CT29}
$$

选择 $a_R=C_f\eta_R+L_R^2/W_R$，其中常数足够大，则
$\pi_t^{\mathrm P}(D>a_RW_R)\le e^{-L_R^2}$，统一于 $t\le U_R$。
真实响应偏置由 RR19 的 $0\le K_A\le2W_R$ 支付，整个时间长度
至多 $W_R$，且 $W_R^2\le C_fR^2$。故

$$
\mathbb Q_R(D/W_R>a_R)
\le C_f\sqrt{\eta_R}+C_fR^2e^{-L_R^2}.
\tag{CT30}
$$

特别地

$$
\mathbb E_{\mathbb Q_R}\min(1,D/W_R)
\le C_f(\sqrt{\eta_R}+L_R^2/W_R)+o(R^{-10}).
\tag{CT31}
$$

更强地，在 $t_{0,R}\le t\le U_R$，CT26 给

$$
\frac{t^2\sum_iw_i^2}{\sqrt{tW_R}}
\le C_f\eta_R^{3/4}.
\tag{CT32}
$$

用 CT29 的第一界作指数 Markov，并取阈值
$(C_f\eta_R^{3/4}+L_R^{-1/2})\sqrt{tW_R}$，普通记录偏差概率至多
$\exp(-cL_R^{3/2})$，因为 $tW_R\ge L_R^4$。
它支付响应偏置的 $O(R^2)$ 因子。
结合 RR18 的 $N/(TW_R)\to1$，得到

$$
\boxed{\frac{N-K}{\sqrt N}\longrightarrow0
\quad\text{依 }\mathbb Q_R\text{ 概率。}}
\tag{CT33}
$$

这比重复记录比例趋零更强，足以在标准化时钟上删除 multiplicities。

### 6.3. 不同 pin 数的校准时钟与 Gaussian 核

因为 $g_R^{-1}$ 为 $1/W_R$-Lipschitz，
$|\tau_{R,N}-\tau_{R,K}|\le D/W_R$。
CT17、CT31 证明

$$
\boxed{
\mathbb E_{\mathbb Q_R}\min(1,|T-\tau_{R,K}|)
\le C_f(\sqrt{\eta_R}+L_R^2/W_R)+o(R^{-10}).
}
\tag{CT34}
$$

与 CT22 的区间界结合，也有

$$
\sup_{s\ge0,E_R}
\left|
\mathbb Q_R(T\le s,E_R)
-\mathbb Q_R(K+1\le g_R(s),E_R)
\right|
\le C_f(\eta_R^{1/4}+L_R/\sqrt{W_R})+o(1).
\tag{CT35}
$$

这里误差趋零，因为 $W_R\ge c_fR^{1/2}$。

还可把 CT20 的 Gaussian 残差改为

$$
Z_R^{\rm set}=
\frac{\lambda_{R,K}T-(K+1)}{\sqrt{K+1}}.
\tag{CT36}
$$

给定记录，$Z_R^{\rm set}=\mathfrak a_R(\mathbf N)Z_R+\mathfrak b_R(\mathbf N)$，其中

$$
\mathfrak a_R(\mathbf N)=\frac{\lambda_{R,K}}{\lambda_{R,N}}
 \sqrt{\frac{N+1}{K+1}},\qquad
\mathfrak b_R(\mathbf N)=
\frac{\lambda_{R,K}\tau_{R,N}-(K+1)}{\sqrt{K+1}}.
\tag{CT37}
$$

由 $m_R'\le1$，有
$0\le\lambda_{R,N}-\lambda_{R,K}\le D/W_R$。
RR16 的 $N/W_R^2\to0$ 和 CT33 因而给
$\mathfrak a_R(\mathbf N)\to1$、$\mathfrak b_R(\mathbf N)\to0$ 依记录边缘概率。
例如平移项的绝对值被
$C(D/\sqrt N)(1+N/W_R^2)$ 控制，除去概率趋零的 $K/N$ 异常部分。

对 CT20 使用这个记录可测的仿射映射，再用正态密度对均值和尺度
的全变差连续性，得到

$$
\boxed{
d_{\rm TV}\!\left(
\mathcal L_{\mathbb Q_R}(Z_R^{\rm set},\mathbf N,\mathbf i),
\mathcal N(0,1)\otimes\mathbb L_R
\right)\longrightarrow0.
}
\tag{CT38}
$$

同一个论证说明：保持真实的 $(\mathbf N,\mathbf i)$ 边缘，只把
条件时间核换成 $\operatorname{Gamma}(K+1,\lambda_{R,K})$，
整个联合律的全变差误差仍趋零。因为该 Gamma 的自身标准化密度
也趋于正态，而 $K\to\infty$。
遗忘 multiplicities 后，得到只保留实际访问集合和响应源的结论：

$$
\boxed{
\mathcal L_{\mathbb Q_R}(T,A,\mathbf i)
\text{ 与 }
\mathcal L_{\mathbb Q_R}(A,\mathbf i)
\operatorname{Gamma}(K+1,\lambda_{R,K})(dT)
\text{ 的全变差距离趋零。}
}
\tag{CT39}
$$

这里表示一个条件核的乘积，不表示 Gamma 参数与 $A$ 无关。
它只依赖实际不同 pin 的总数 $K$，不依赖访问集合的其他几何。
CT39 是对真实响应访问集合的去 Poisson 化；没有把访问集合本身
改成独立 pin 样本。

## 7. 原源 iid 列表的有限计数权重公式

最后记录一个与未来有限计数几何直接相连的公式。
令 $\varrho_R(i)=w_i/W_R$，从这个**原源**概率独立抽取有序列表
$L_1,\ldots,L_n$，并记 $A_n=\{L_1,\ldots,L_n\}$。
定义正系数

$$
\mathcal C_{R,n}=
\mathbb E_{\varrho_R^{\otimes n}}
\left[2^n\mu(\sigma_{A_n}=+)K_{A_n}\right].
\tag{CT40}
$$

多项式计数恒等式直接给

$$
\mathfrak n_R\,\mathbb Q_R(N=n)
=\frac{W_R^n}{n!}\,I_{R,n}\,\mathcal C_{R,n}.
\tag{CT41}
$$

因而 CT9 同时给有限计数权重的精确分解

$$
\boxed{
\mathfrak n_R\,\mathbb Q_R(N=n)
=\frac{e^{-F_R(\tau_{R,n})+\tau_{R,n}m_R(\tau_{R,n})}}
       {\lambda_{R,n}}
 \left(\frac{W_R}{\lambda_{R,n}}\right)^n
 \mathcal C_{R,n}\,Z_{R,n},
}
\tag{CT42}
$$

其中

$$
0\le1-Z_{R,n}\le\frac{n+1}{2\lambda_{R,n}^2}.
\tag{CT43}
$$

所以 $n=o(W_R^2)$ 时，最后一个时间积分因子统一为 $1+o(1)$。
该公式也可逐个保留三个源，将 $K_{A_n}$ 换成相应的
$w_{i_1}w_{i_2}w_{i_3}D_{A_n}(i_1,i_2,i_3)$。

CT40 保留了 $2^n$，没有把它换成 $2^{|A_n|}$。
重复比例小并不自动容许这种指数因子的替换。
本稿没有为 $\mathcal C_{R,n}$ 在 $n=O(W_R)$ 上提供新正下界，
也没有把普通 iid 列表的概率直接当成响应加权后的空间分布。
CT42 支付的是原源有限计数几何与连续时间之间的明确积分因子。

## 8. 校准的重要性与剩余振幅障碍

校准并非将一个无关的小量加到 $N/W_R$。
由 CT6 精确地有

$$
\frac{n+1}{W_R}-\tau_{R,n}
=\frac{\tau_{R,n}m_R(\tau_{R,n})}{W_R}\ge0.
\tag{CT44}
$$

RR18 使相对误差消失，但当前输入没有保证 CT44 在所有承载响应的
增长计数上趋零。因此本稿没有声称未经校准的
$T-N/W_R\to0$。CT17、CT34 的加性结论使用实际磁化响应的校准，
而 CT20、CT38 定量分离出剩余的普适时钟噪声。

本稿消除了两种可能的含混：连续时间与记录数之间的噪声无需时间
紧性即可控制；Poisson 重复记录也不能在原临界源族中改变时钟的
主要涨落。完整记录空间上的 Gamma 核、任意空间筛选的阈值传递，
以及 CT42 的原源有限计数公式，均是已经支付的接口。

尚未支付的是实际响应计数边缘在 $O(W_R)$ 内的正质量，或与之
相应的集体 pin 几何下界。$\mathbb L_R$ 在本稿比较中始终保留，
没有被证明为一个可以直接计算的独立分布。
因此本稿不证明正 Binder 振幅，不排除响应向增长计数和增长时间
逃逸，也不建立固定纯幂归一化、全序列场律唯一性或共形极限。

## 来源与证明边界

- [R1] 本单元 [response-record.md](response-record.md)，
  RR4–RR18、RR19–RR22：真实 multiplicity 记录、精确时间后验、
  Gamma 随机序、实际计数尾界与响应偏置的 $2W_R$ 支付。
  CT7 的校准 Gamma 全变差界、CT13 的二阶恒等式及本稿完整联合
  去 Poisson 化是本批直接推导。
- [R2] 本单元 [pin-selection.md](pin-selection.md)，PS2、PS35、
  PS36、PS43b–PS46；以及 [pin-evolution.md](pin-evolution.md)，
  PE12、PE35。使用实际增长时间响应窗口、有限源 GHS 界和
  $\eta_R\to0$，没有加入磁化指数。
- [R3] 本单元
  [nonlinear-response-measure.md](nonlinear-response-measure.md)，
  NM22：只在 CT22 中用于时间边缘的短区间质量控制。
  本稿完整记录的比较由 CT3–CT20 自己证明，不从 NM22 推断。
- [R4] 本单元 [source-separation.md](source-separation.md)，SS12–SS13，
  及 [pin-budget.md](pin-budget.md)，PB21–PB25：实际方差和
  $W_R,\chi_R$ 的固定剖面比较。
- [P1] J. L. Lebowitz, *GHS and other Inequalities*,
  Communications in Mathematical Physics **35** (1974), 87–92，
  [一手 PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)。
  本稿只沿原非负源直线使用普通 GHS；不采用 DSS 或 signed Loewner
  输入，也不近似根任务同期研究的独立 pin 响应预算。
- [P2] H. Duminil-Copin and R. Panis,
  *New lower bounds for the (near) critical Ising and $\varphi^4$
  models' two-point functions*,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，
  (1.6)–(1.7)。实际 $\chi_R\ge cR$ 是 CT26 删除重复记录所用的
  三维输入；没有假设精确两点幂律。

Gamma 核倾斜、积分分部、尾积分和 Poisson 级数均在本文展示。
正态密度极限只用明确的 Gamma 密度与 Stirling 公式。
所有后验积分先逐个固定有限源定义；增长计数和增长时间通过实际
响应尾界处理，没有使用未经支付的无界矩收敛。

