# 原电流逐次删除：保留原源的宏观屏蔽与全路径小跳跃

日期：2026-10-29。第六批探索，起点
`main@63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d`。
完整重读本单元入口。本稿是作者推导；原始三维非高斯共形极限仍未解决。

## 1. 本批得到的实际模型结论

固定本单元原临界紧支非负源，保持无限自由态方差归一化：

$$
X_R=\sum_iw_i\sigma_i,\quad \mu X_R^2=1,\quad
W=\sum_iw_i,\quad c_i=\mu(X_R\sigma_i),\quad
M=\max_{w_i>0}c_i,
$$
$$
\eta=m_c(W\|w\|_\infty)\longrightarrow0,\qquad MW\le A_f.
\tag{CD1}
$$

在有限自由外盒中，反复按**当前实际自由余域**的原两点源权重抽取
一条有源电流及一条无源电流，删除它们的完整 marked 分量。
源系数始终是原 $w$ 在余域的限制，不重新归一化。
这个逐次过程本身是 Phase 1 的 GI3–GI5；本稿不重新认领其定义。

令 $D_n$ 为第 $n$ 步后的余域，$v_n=\mu_{D_n}X_{D_n}^2$。
本批证明，在整个实际临界尺度族上，明确步数

$$
N_R=\lceil W_R^2\eta_R\rceil=o(W_R^2)
\tag{CD2}
$$

已经同时满足

$$
E v_{N_R}\le C_f\eta_R,\qquad
E\sum_{i\notin D_{N_R}}w_ic_i\le C_f\eta_R.
\tag{CD3}
$$

第二式以**原无限态**的 $c_i$ 计费。因此把同一删源观测放回原
Ising 测度，其方差仍为 $1-O(\eta_R)$，而在真正自由余域中的
方差只有 $O(\eta_R)$。这是按真实电流余域法则产生的宏观相互作用
移除结论；不是小源范数产生的退化。

另有一个适用于任意有限铁磁图的全路径结论。若原
$K_0=-\kappa_4(X)$ 小，整条自适应删除历史上，每次方差损失的
高阶矩均可由原最近 Lee–Yang 零点支付。方差损失的可预测预算
在 $L^2$ 中统一跟随实际方差，且最大单次损失至多
$O(\sqrt{K_0}\log(1/K_0))$，以概率趋一成立。
低阶单步恒等式及六阶控制已有 GG16–GG25；新增的是所有阶的
相对矩界和整条自适应历史的统一控制。

CD3 用了增长步数。它不把一个原分量的平均删除损失变成常数，
因此没有证明正 Binder 幅度。

## 2. 继承的有限过程及其精确预算

先取任意有限零场自由铁磁图 $H$，有限非负源 $w$，以及每个诱导
自由子图 $D$ 上的

$$
X_D=\sum_{i\in D}w_i\sigma_i,\quad
v(D)=\mu_DX_D^2,\quad K(D)=-\kappa_{4,D}(X_D),\quad
F_D(t)=\log\mu_De^{tX_D}.
\tag{CD4}
$$

当 $v(D)>0$，先按
$w_aw_bG_D(a,b)/v(D)$ 抽取有序源对，再抽边界为
$a\triangle b$、$\varnothing$ 的两条独立原电流。
保留并图中 $a$ 的完整分量 $C$。重复源 $a=b$ 仍保留 marked
顶点。余图 $D\setminus C$ 是实际自由诱导图。
零源时停止并补零增量。

完整读取固定 Phase 1 稿 GG7–GG8 的证明：在有限场 ghost
表示中，所保留分量没有 ghost 边和跨分量正电流，内权重不变，
外部留下完整分区函数平方。这给

$$
F_D''(t)=v(D)E_{Q_{D,w}}
 \exp\{-2[F_D(t)-F_{D\setminus C}(t)]\}.
\tag{CD5}
$$

这是已发表的同一原 source-weighted sourced-plus-vacuum 法则。
它没有添加第三条无源电流，也没有以 native 奇边分量替代完整分量。
展开 $t^2$ 得继承的 GG15/GI16：

$$
E_{Q_{D,w}}[v(D)-v(D\setminus C)]
=\frac{K(D)}{2v(D)}.
\tag{CD6}
$$

沿 GI5 的真正删除链，记

$$
\delta_j=v_j-v_{j+1}\ge0,\quad
\mu_j=E[\delta_j\mid\mathcal F_j]=\frac{K(D_j)}{2v_j},\quad
\mathcal A_n=\sum_{j<n}\mu_j.
\tag{CD7}
$$

商仅在 $v_j>0$ 时使用，之后定义为零。每个非墓地分量至少删去
一个正源顶点，故终止步数至多原源支撑大小。逐路径有
$\sum_j\delta_j=v_0$，并且

$$
E\sum_j\mu_j=v_0.
\tag{CD8}
$$

GI 已研究带接受因子 $\prod v_j/v_0$ 的对称子概率和有限历史的
端点比较。本稿使用未再接受加权的原逐次法则；不把该法则的多条
分量称为彼此独立，也不把它称为多条原始有源电流的不相交事件。

## 3. 零场累积量的单调性及最近零点

一手输入为 Camia–Jiang–Newman [P1] Theorem 1：对于有限零场
二体铁磁 Ising，允许重复标记的
$(-1)^{m-1}u_{2m}$ 对每条非负耦合单调非减。
结合其符号与正系数多线性，定义

$$
U_m(D)=(-1)^{m-1}\kappa_{2m,D}(X_D)\ge0
\quad(m\ge1),
\tag{CD9}
$$

便有所有自由诱导子图及原源限制的逐点比较

$$
0\le U_m(D')\le U_m(D),\qquad D'\subset D.
\tag{CD10}
$$

具体实现是先在同一顶点集把跨界及被删部分的耦合降为零，再把
被删顶点的源系数降为零。前一步使用 [P1]，后一步使用零场
累积量的逐项符号。没有对非零背景场使用 CD10。

有限非负加权 Lee–Yang 乘积沿用 PE8/GG23：

$$
e^{F_D(t)}=\prod_\ell(1+\lambda_\ell(D)t^2),\qquad
U_m(D)=\frac{(2m)!}{m}\sum_\ell\lambda_\ell(D)^m.
\tag{CD11}
$$

固定有界源不含二次指数因子。置
$b_D=\max_\ell\lambda_\ell(D)$，零源时 $b_D=0$。
从 CD10–CD11 取高次方和的根可得

$$
b_{D'}\le b_D,\qquad b_D\le\sqrt{K(D)/12}.
\tag{CD12}
$$

这里只控制最近零点。一般耦合增大时，不是所有 Lee–Yang 零点
都按同一方向移动；[P1] 的定理不支持这种更强说法。

## 4. 每次真实分量删除的所有阶相对矩

在固定当前图 $D$ 中，写 $v=v(D)$、
$\delta=v-v(D\setminus C)$、$\mu_D=K(D)/(2v)$。
在 $0\le z<b_D^{-1}$ 内，CD5 在 $t=i\sqrt z$ 的解析延拓为

$$
\frac{F_D''(i\sqrt z)}v
=E\exp\left\{
2\sum_{m\ge1}
\frac{[U_m(D)-U_m(D\setminus C)]z^m}{(2m)!}
\right\}.
\tag{CD13}
$$

所有余图在该圆盘没有零点，且取从原点延伸的同一对数分支。
CD10 使指数中的每个系数非负；一阶系数恰为 $\delta$。
逐系数比较而不只是逐点比较，得到

$$
E\delta^m\le
\frac{m!}{(2m)!}\frac{U_{m+1}(D)}v
\le \frac{(2m+1)m!}{3}\,b_D^{m-1}\mu_D,
\qquad m\ge1.
\tag{CD14}
$$

最后一步用
$\sum\lambda^{m+1}\le b_D^{m-1}\sum\lambda^2$。
$m=1$ 恢复精确 CD6；$m=2$ 给

$$
E\delta^2\le\frac{10}{3}b_D\mu_D.
\tag{CD15}
$$

GG16 早已给出
$\kappa_6=12vE\delta^2+2v[K(D)-EK(D\setminus C)]$；
GG22 还以正六腿活动量改进了单步常数。
这里无需重作这些已有低阶展开；CD13–CD14 给完整阶数的可求和形式。

对任意固定 $b\ge b_D$ 及 $0\le z<b^{-1}$，求和 CD14 得

$$
E(e^{z\delta}-1)
\le\mu_Dz\frac{3-bz}{3(1-bz)^2}.
\tag{CD16}
$$

这个界含真实平均损失 $\mu_D$，因此能沿任意长的实际历史求和；
只给每步一个固定指数矩常数不能完成下节的支付。

## 5. 整条自适应历史的方差时钟与最大跳跃

在整个有限过程取 $b=b_H$。CD12 允许每一步都使用这个相同上界。
由 CD8、CD15，

$$
E\sum_j\delta_j^2\le\frac{10}{3}b_Hv_0.
\tag{CD17}
$$

过程
$Z_n=(v_0-v_n)-\mathcal A_n$
是平方可积鞅。鞅差正交性及 Doob 不等式给

$$
\boxed{\quad
E\sup_{n\ge0}|(v_0-v_n)-\mathcal A_n|^2
\le\frac{40}{3}b_Hv_0.
\quad}
\tag{CD18}
$$

特别地，终止后的总可预测预算均值为 $v_0$，方差至多
$(10/3)b_Hv_0$。CD18 包含所有中间随机时刻，且无需预先限制删除步数。

在 CD16 取 $z=1/(2b_H)$ 并沿历史求和，得到

$$
E\sum_j(e^{\delta_j/(2b_H)}-1)
\le\frac{5v_0}{3b_H}.
\tag{CD19}
$$

故任意 $x>0$ 都有

$$
\boxed{\quad
P\!\left(\max_j\delta_j\ge x\right)
\le\min\left\{1,
\frac{5v_0}{3b_H(e^{x/(2b_H)}-1)}\right\}.
\quad}
\tag{CD20}
$$

例如给定 $\varepsilon\in(0,1)$，以概率至少 $1-\varepsilon$，
最大损失不超过
$2b_H\log[1+5v_0/(3b_H\varepsilon)]$。
任意确定上界 $b\ge b_H$ 也可在 CD17–CD20 中替换 $b_H$，
因为整个证明直接使用同一个条件矩上界。

对于原方差为一、$B_R\to0$ 的假想分支，取
$b=\sqrt{B_R/12}$。外盒耗尽后 CD18 的右侧为 $O(\sqrt{B_R})$；
取 $\varepsilon=b$，CD20 给最大损失
$O(\sqrt{B_R}\log(1/B_R))$，概率趋一。
这是**方差作用量**的小跳跃，不是分量体积或直径的小跳跃。

## 6. 每一步直接删源的费用

回到原临界源。有限外盒 $H$ 包含源支撑，每个实际余图 $D$ 的
$c_i^D=\mu_D(X_D\sigma_i)$ 都满足 $0\le c_i^D\le c_i\le M$。
采用 PF12 的原 marked 分量访问恒等式

$$
Q_{D,w}(i\in C)=\frac{(c_i^D)^2}{v(D)}.
\tag{CD21}
$$

由于 $\sum_iw_ic_i^D=v(D)$，即使当前方差很小，仍有

$$
E\!\left[\sum_{i\in C}w_ic_i\mid D\right]
=\frac{\sum_iw_ic_i(c_i^D)^2}{v(D)}\le M^2,
$$
$$
E\!\left[\sum_{i\in C}w_i\mid D\right]
\le M.
\tag{CD22}
$$

令 $U_n=H\setminus D_n$，$q_n=\sum_{i\in U_n}w_ic_i$。
各次删除分量不相交，故

$$
E q_n\le nM^2,\qquad
E\sum_{i\in U_n}w_i\le nM.
\tag{CD23}
$$

第一式使用原无限态的协方差行，没有把随机域下的行和错误地
替代成原态行和。对删源观测放回原测度，非负两点关联给逐域不等式

$$
\mu(X_R-X_{D_n})^2\le q_n,\qquad
\mu X_{D_n}^2\ge1-2q_n.
\tag{CD24}
$$

源灭绝时 $q_n=\sum_iw_ic_i=1$。若 $\mathcal N$ 是灭绝步数，
CD23 还给 $P(\mathcal N\le n)\le nM^2$。
所以几乎完全删源需要至少 $M^{-2}$ 的步数尺度；下面的方差压低
严格发生在更早的步骤范围。

## 7. 临界连续性在每个真实余图上产生下漂移

这一节不假设 Binder 亏损小。任意当前自由余图 $D$、
$t\le W$，GKS 与原无限模型的均匀场支配给

$$
0\le F_D'(t)\le Wm_c(t\|w\|_\infty)\le W\eta.
\tag{CD25}
$$

PE7 的 Lee–Yang 下界在同一原系数下是
$F_D(t)\ge v(D)t^2/2-K(D)t^4/24$，而凸性给
$F_D(t)\le tF_D'(t)$。若 $v(D)\ge4\eta$，取
$t=4W\eta/v(D)\le W$，便得到

$$
\boxed{\quad
K(D)\ge\frac{3v(D)^3}{8W^2\eta^2},\qquad
E[\delta_j\mid D_j=D]
\ge\frac{3v(D)^2}{16W^2\eta^2}.
\quad}
\tag{CD26}
$$

它是实际每个余域的下界，使用原均匀磁化函数及未改变的源；
没有假设删图后仍处在自己的临界点。

记 $u_n=Ev_n$，$\Lambda=16W^2\eta^2/3$。
原态 PE12 和 $B_R\le2$ 保证充分大尺度上 $\Lambda\ge1$。
CD26、Cauchy 及 $v_n\mathbf1_{v_n<4\eta}\le4\eta$ 给

$$
u_{n+1}\le u_n-
\frac{(u_n-4\eta)_+^2}{\Lambda}.
\tag{CD27}
$$

令 $s_n=(u_n-4\eta)_+$。$u_0\le1$，且
$s_{n+1}\le s_n(1-s_n/\Lambda)$。
在正值时取倒数得
$s_{n+1}^{-1}\ge s_n^{-1}+\Lambda^{-1}$；到零后结论保持。
于是对全部 $n\ge0$，

$$
\boxed{\quad
Ev_n\le4\eta+\frac{\Lambda}{n+\Lambda}.
\quad}
\tag{CD28}
$$

特别地，$N_R=\lceil W^2\eta\rceil$ 时

$$
Ev_{N_R}\le\frac{28}{3}\eta,
\qquad
Eq_{N_R}\le A_f^2\eta+M^2\le C_f\eta.
\tag{CD29}
$$

末式又用 PE12 得 $W^2\eta^2\ge3/16$，所以
$M^2\le(16/3)A_f^2\eta^2$。
同理，原源总系数的移除比例满足

$$
E\frac{\sum_{i\in U_{N_R}}w_i}{W}\le C_f\eta.
\tag{CD30}
$$

CD24、CD29 证明 CD3。还可写成同一个随机余域上的高概率陈述：
以概率至少 $1-C_f\sqrt\eta$，

$$
v(D_{N_R})\le\sqrt\eta,\qquad
\mu X_{D_{N_R}}^2\ge1-2\sqrt\eta,\qquad
\mu(X_R-X_{D_{N_R}})^2\le\sqrt\eta.
\tag{CD31}
$$

没有把 $N_R$ 个历史端点换成独立原源对。GI 的接受/端点近似
需要另外支付 $N_R^2B_R$，本处不满足或使用该条件。

## 8. 同一删除并集的固定场交互作用代价

对每个实现 $D=D_{N_R}$，保留原全图 $H$ 上的删源观测
$X_D$，并定义纯相互作用移除的压力差

$$
J_{H,D}(t)=\log\mu_H e^{tX_D}-\log\mu_D e^{tX_D}\ge0.
\tag{CD32}
$$

源在两项中完全相同。置 $v_H=\mu_HX_R^2$、
$K_H=-\kappa_{4,H}(X_R)$。非负四阶亏损核使
$-\kappa_{4,H}(X_D)\le K_H$。用 PE7、GHS Gaussian 上界及
CD24 的有限盒版本得到逐域、全部实 $t$ 的

$$
\frac{t^2}{2}[v_H-2q_{N_R}-v(D)]-\frac{K_Ht^4}{24}
\le J_{H,D}(t)\le\frac{t^2}2.
\tag{CD33}
$$

由于 $K_H\le2$，先耗尽外盒，固定 $t=1$ 时有

$$
\liminf_{H\uparrow\mathbb Z^3}
P\{J_{H,D_{N_R}}(1)\ge1/3\}\ge1-C_f\eta_R.
\tag{CD34}
$$

证明只需在 CD33 使用 $v_H\to1$ 和
$P(q_{N_R}+v(D_{N_R})/2>1/24)\le C_f\eta_R$。
若另外沿 $B_R\to0$ 的假想分支，则对每个固定 $T$，

$$
\limsup_H E\sup_{0\le t\le T}
\left|J_{H,D_{N_R}}(t)-t^2/2\right|
\le C_fT^2\eta_R+\frac{B_RT^4}{24}\longrightarrow0.
\tag{CD35}
$$

这是**增长个数的真实删除分量之并集**的固定场交互作用代价。
原 Binder 恒等式只对第一步的一条原 marked 分量取平均，
不能把 CD34 的并集代回那个单分量公式。
CD30 也不意味着一个完整独立 pin 记录避开整个并集：
其直接命中上界含 $tN_RM_R$，可能不趋零。

### 保留源上的实际硬 pin 实验

本批 [pin-complement-scale.md](pin-complement-scale.md) 的 PC1、
PC21 已完整读取。其对数形成概率估计对每个自由域及未重新归一化
的限制源统一，因此可用于如下明确的二阶段实验。
先按当前电流过程生成 $D=D_{N_R}$，再独立生成只在 $D$ 上、
速率为原 $w_i$ 的 Poisson pins $A_t^D$。源和 pin 集合在全图
$H$ 与实际余域 $D$ 两侧相同；它们按构造避开已删并集。

定义

$$
K_{H,D}^{\mathrm{pin}}(t)
=\log\frac{\mu_H(\sigma_{A_t^D}=+)}
                {\mu_D(\sigma_{A_t^D}=+)}\ge0,
\quad
\mathfrak b_R=\sum_{i,j}w_iw_jG(i,j)^2,
\quad \mathcal E_T=T^3M+T^2\mathfrak b_R.
\tag{CD36}
$$

对每个给定的 $D$，PC1 分别应用于全图上的源 $w\mathbf1_D$
及自由余图中的同一源。这两套参数均被原 $M,\mathfrak b_R$ 支配，
两项的 $2^{|A_t^D|}$ 恰好抵消。平均随机 $D$ 后得到

$$
E\sup_{t\le T}|K_{H,D}^{\mathrm{pin}}(t)-J_{H,D}(t)|
\le 2(3\sqrt{\mathcal E_T}+\mathcal E_T).
\tag{CD37}
$$

固定 $T=1$，CD34 与 Markov 不等式于是给

$$
\liminf_H P\!\left\{
\frac{\mu_D(\sigma_{A_1^D}=+)}
     {\mu_H(\sigma_{A_1^D}=+)}\le e^{-1/4}\right\}
\ge1-C_f\eta_R-C_f(\sqrt{M_R+\mathfrak b_R}
                         +M_R+\mathfrak b_R)
\longrightarrow1.
\tag{CD38}
$$

这里的正反馈由已证明的集体删域下界支付，pin 数的条件期望为
$\sum_{i\in D}w_i$，其与 $W$ 的相对差依概率趋零。
它仍不是 IP45/PF 所需的**一个原 marked 分量**的固定时间反馈：
删域由增长的 $N_R$ 次当前余域抽样构成，pins 则在之后的限制源上
生成。相对删源系数小不能把两个完整 pin 列表的 TV 差直接置零。

## 9. 所需步数、外盒次序及剩余下界

为记录尺度边界，令 $\tau_a=\inf\{n:v_n\le av_0\}$，
$0<a<1$。由 CD10，在停止前
$\mu_j\le K_H/(2av_0)$。停止后的累计损失在
$\{\tau_a\le n\}$ 上至少 $(1-a)v_0$，故

$$
P(\tau_a\le n)
\le\frac{nK_H}{2a(1-a)v_0^2}.
\tag{CD39}
$$

这是与旧 GI 的一阶损失界相容的有限步骤必要尺度，不另作新颖性
声称。若 $B_R\to0$，固定比例方差下降仍需发散的删除步数；
CD18–CD20 进一步说明该下降不能由整条历史中的某个大跳跃代替。
本批的实际临界充分步数 $O(W_R^2\eta_R)$ 与必要步数
$\Omega(B_R^{-1})$ 之间仍有缺口。

所有过程均先在有限自由外盒 $H$ 构造。对固定 $R$，源支撑及
$N_R$ 有限，CD22–CD31 的界统一于外盒。涉及全分量的概率按
这些有限实验的有序 $\limsup_H/\liminf_H$ 陈述；随后才让
$R\to\infty$。没有假定无限体积完整分量有限，也没有构造一个
已被证明唯一的无限域全删除链。

本批已经给出实际临界零场机制：在直接源损失仍趋零时，逐次
原电流删除可把宏观方差压至零，并产生固定场的纯交互作用代价。
还需把这种集体屏蔽压缩到有界个数的原分量，或证明某个实际
单分量/碰撞事件本身承担固定正量，才能得到正 Binder 幅度。
不存在从 CD29 的增长步数直接推断该压缩的论证。
固定纯幂、全律唯一性、全部 OS 与 Möbius 义务仍保持未解。

## 来源与本批边界

- [P1] F. Camia, J. Jiang, C. M. Newman,
  *Monotonicity of Ursell functions in the Ising model*,
  [arXiv:2207.12247v2](https://arxiv.org/pdf/2207.12247v2)，
  Theorem 1 及 Theorem 2 的证明。读取一手全文的模型、定理与
  加权源段；使用零场、二体、铁磁、重复标记允许的确切范围。
  不使用一般耦合下全部零点的同向移动。
- [GG] Phase 1 [ghost-critical-geometry.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md)，
  blob `9e5ec48820dd6140f3dfc435b22e4e8b6488d24b`，本批完整读取。
  GG7–GG8 是有限场分量恒等式；GG15–GG25 是已有单步一、二阶
  方差损失和正六阶分解。其旧审查标签不作为本稿独立认证。
- [GI] Phase 1 [green-interaction-transfer.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/green-interaction-transfer.md)，
  blob `8a5a65b50d980cc717788342717e306dc9b0dcea`，本批完整读取。
  GI3–GI5 定义真正逐次过程；GI15–GI23 已给活动量收缩、接受历史
  和原源端点的有限步比较。本稿没有重作或扩张那些独立性窗口。
- [PF/QD] session-4 `pin-component-feedback.md` 的 PF12 原访问
  恒等式；[quenched-deletion-pressure.md](https://github.com/TheorySwampland/ising-model-cache/blob/63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/quenched-deletion-pressure.md)，
  blob `d9b5c9b93b97f0c9b324f35cdbfe975891aa3c4f`，本批完整读取。
  QD18–QD23 明确单次删源与纯交互作用的区别；CD22–CD35 把这种
  计费放入真正增长步骤的自由余域实验。
- 本单元 [pin-evolution.md](pin-evolution.md) PE4、PE7–PE12，
  [independent-pin-flow.md](independent-pin-flow.md)：原源行界、
  临界均匀磁化连续性、$W\eta$ 下界和另一种独立 pin 预算。
  当前电流删除链与独立 pin 历史是不同实验。

新证明均为解析推导；没有为已支付的旧恒等式重复安排有限图计算。
