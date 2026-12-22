# 普通 pin 历史与物理磁场响应的同一时钟

日期：2026-10-31（Asia/Shanghai；UTC 为 2026-10-30）。接续基线
`main@7e25f32cca0c7ca3ae544f35f52f77f0015fc45a`。
提交前读取同单元恢复提交
`db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879`；恢复稿的既有结论
归属在文末明确保留，不把恢复计为本批新增。
本文为作者探索性推导，不是独立复核或文献首创声明。

## 结果

固定本单元的原临界三维自由态、非负紧支光滑源及方差一归一化。
令 $F_R(t)=\log\mu e^{tX_R}$，$v_R(t)=F_R''(t)$，
$\eta_R=m_c(W_R\|w_R\|_\infty)\to0$。
普通 Poisson pin 在位置 $i$ 的速率始终为原 $w_{R,i}$。
对其一条实际历史，令 $Z_{\omega,R}(t)$ 为到时刻 $t$ 的纯非线性
方差损失，包含真正的单 pin 分母与实际到达顺序。

本稿给出全时间比较的**指数尾与定量强化**：

$$
\boxed{
E\sup_{t\ge0}\left|Z_{\omega,R}(t)-[1-v_R(t)]\right|
\le C_f[\eta_R\log(\mathrm e/\eta_R)]^{1/3}.
}
\tag{FW1}
$$

普通 iid 位置列表的前 $n$ 次访问也有**同一时钟**版本：

$$
\boxed{
E\sup_{n\ge0}\left|Z_{\omega,R}(n)-[1-v_R(n/W_R)]\right|
\le C_f[\eta_R\log(\mathrm e/\eta_R)]^{1/3}.
}
\tag{FW2}
$$

这两式使用原未归一化累计纯响应；其最终质量趋于一。
逐路径归一化为概率后，同样成立。先前 IP28 允许物理时间放大
二倍，NF20 又允许趋零的乘性时间位移。提交前完整读取的
session-6 [OC][OC] 已经给出**退火**普通响应与物理响应的同一时钟
识别，包括增长窗口、相对 first-root 窗口与逐计数累计比较。
恢复的本单元 [PFp][PFp] 还已明确给出全时间退火 Kolmogorov
比较及实际路径的标量对数 Wasserstein 比较；[QC][QC] 已将它
推广到带原位置标签的 quenched 输运。因此，本稿不将首次去掉
二倍时间、首次同一时钟识别或定性 quenched CDF 收敛归为新增。
FW1–FW2 的增量是更快的期望上确界速率，以及有限原行权支付的
**全时间指数偏差界**，同时直接处理原 iid 整数前缀。

普通 pin 的**均值**生成元给出另一条简短的退火比较证明，保留
真实混合方差产生的有符号误差。使用的原 Lee–Yang 对数模量
已经见于 PFp14 和 OC31，末端区间恢复法见 OC32，下面重列其具体计算。
新增的原行加权 Bernstein 界、水平网格和随误差要求变化的截断
时刻给出定量强化。
误差是绝对误差，不宣称相对于 $B_R$ 为 $o(B_R)$，也没有产生
Binder 幅度下界。

## 1. 有限对象与已有输入

先取任意有限自由零场铁磁 Ising 图、非负有限源

$$
X=\sum_{i\in S}w_i\sigma_i,\qquad
v_0=\mu X^2>0,\qquad W=\sum_iw_i,
$$

$$
c_i=\mu(X\sigma_i),\qquad M=\max_{i\in S}c_i,\qquad
\alpha=\sum_iw_ic_i^2\le Mv_0.
\tag{FW3}
$$

对 plus-pin 集合 $A$，使用 NF1 的 $m_A,v_A,m_i^A,d_i^A$；
令 $\delta_i=d_i^A/(1+m_i^A)$、
$\zeta_i=-\kappa_{3,\mu_A}(X,X,\sigma_i)/(1+m_i^A)$。
已有精确式及 NF4 为

$$
\ell_i(A)=v_A-v_{A+i}=\zeta_i+\delta_i^2\ge0,\qquad
\ell_i(A)\le2c_i\sqrt{v_0},\qquad 0\le d_i^A\le c_i.
\tag{FW4}
$$

重复 pin 增量为零。所有后文使用的 Lipschitz 界均来自这条对
每个实际正 pin 背景成立的原模型不等式。

记 $A_t^0$ 为独立速率 $w_i$ 的首次到达集合，
$V(t)=E v_{A_t^0}$、$a(t)=E m_{A_t^0}$；
物理磁场的均值和方差记为 $m(t)=F'(t)$、$v(t)=F''(t)$。
采用 IP4、IP8–IP9 的精确 all-plus 记录 $\pi_t$，以及
PS18 的固定终点后验鞅二次变差界：

$$
\begin{gathered}
Q_t^0\preceq\pi_t,\qquad a(t)\le m(t),\\
v(t)=E_{\pi_t}v_A+r(t),\qquad
0\le r(t)\le(1-e^{-Mt})v(t)\le Mv_0t,\\
V(t)\ge v(t)-r(t).
\end{gathered}
\tag{FW5}
$$

最后一行**不能**删掉 $r(t)$ 后写成 $V(t)\ge v(t)$。
FW5 只使用既有记录随机序及其真实混合方差；本稿不把软场
当作一次确定 pin 条件化。

## 2. 均值生成元支付有符号方差差

普通 pin 的精确均值导数为

$$
a'(t)=E\sum_iw_i\frac{d_i^A}{1+m_i^A}
     =V(t)-\epsilon(t),\qquad
\epsilon(t)=E\sum_iw_i\frac{d_i^Am_i^A}{1+m_i^A}\ge0.
\tag{FW6}
$$

这里使用 $\sum_iw_i d_i^A=v_A$，已 pin 项自然为零。
添加位置 $j$ 对 $m_i^A$ 的影响至多原零场 $G(i,j)$；
其普通出生生成元因此不超过
$\sum_jw_jG(i,j)=c_i$。从空背景开始得到

$$
E m_i^{A_t^0}\le tc_i,\qquad
0\le\epsilon(t)\le t\alpha.
\tag{FW7}
$$

这也正是 PM26 中已用过的单位置均值估计；这里将它放入
**完整均值导数**，没有将单 pin 分母直接替成一。

设 $g(t)=V(t)-v(t)$。由 $a(0)=m(0)=0$、$a(t)\le m(t)$，

$$
\int_0^t g(s)\,ds
 =a(t)-m(t)+\int_0^t\epsilon(s)\,ds
 \le\frac{\alpha t^2}{2}.
$$

FW5 另给 $g_-(s)\le Mv_0s$，所以得到有限图新界

$$
\boxed{
g_-(t)\le Mv_0t,\qquad
\int_0^t g_+(s)\,ds
 \le\frac{(\alpha+Mv_0)t^2}{2}.
}
\tag{FW8}
$$

正负部分均保留；第一条记录中的混合回归并未被遗漏。
FW8 对所有有限 $t$ 成立，不要求 $B=-\kappa_4(X)/v_0^2$ 小，
也不要求不同 pin 条件自旋相互独立。

## 3. 原 Lee–Yang 谱给统一对数模量

本节 FW10 的模量已由 PFp14 和 OC31 给出；区间恢复方法与 OC32 相同。
重列推导是为了明确它如何作用于本稿 FW8 的有符号方差差。

采用 CR6–CR9 的同一非负源有限支撑乘积，写正零点逆平方为
$a_j$，其中 $2\sum_j a_j=v_0$。直接微分给

$$
-F'''(t)=4t\sum_j a_j^2
 \frac{3-a_jt^2}{(1+a_jt^2)^3}\ge0.
\tag{FW9}
$$

总和的正性来自 GHS，单项不预设正。令 $u=a_jt^2$。
由于

$$
\left|\frac{2u(3-u)}{(1+u)^3}\right|
\le6\frac{u}{(1+u)^2}\le\frac32,
$$

绝对收敛的原谱和给

$$
\boxed{
0\le-t v'(t)\le\frac32v_0,\qquad
0\le v(s)-v(t)\le\frac32v_0\log(t/s)\quad(0<s<t).
}
\tag{FW10}
$$

它不涉及最近零点，也不要求一个与 $B$ 匹配的上形成尺度。

取 $0<\varepsilon\le1/2$。对
$s\in[(1-\varepsilon)t,t]$，$V(s)\ge V(t)$，FW10 因而给

$$
g(s)\ge g(t)-\frac32v_0\log\frac1{1-\varepsilon}.
$$

将此式的正部在该区间积分，再用 FW8：

$$
g(t)\le\frac32v_0\log\frac1{1-\varepsilon}
       +\frac{(\alpha+Mv_0)t}{2\varepsilon}.
\tag{FW11}
$$

若 $Mt\le1/4$，取 $\varepsilon=\sqrt{Mt}$，并用
$\alpha\le Mv_0$、$\log[1/(1-\varepsilon)]\le2\varepsilon$。
结合 FW8 的负部，得到

$$
\boxed{
|V(t)-v(t)|\le4v_0\sqrt{Mt}\qquad(Mt\le1/4).
}
\tag{FW12}
$$

所以普通与物理方差在任何 $MT\to0$ 的窗口内都按相同时间
一致接近；这个结论没有使用旧记录 TV 的更短有效窗口。

## 4. 原临界族的全时间确定性比较

恢复 $v_0=1$ 及本单元固定源。继承 NF13、IP29 的实际输入

$$
M_RW_R\le A_f,\quad
\alpha_R\le M_R,\quad
\eta_R\to0,\quad
V_R(2W_R\sqrt{\eta_R})\le\sqrt{\eta_R},\quad
v_R(W_R\sqrt{\eta_R})\le\sqrt{\eta_R}.
\tag{FW13}
$$

设 $T_R=2W_R\sqrt{\eta_R}$。
在 $[0,T_R]$，FW12 的上界不超过
$4\sqrt{2A_f}\,\eta_R^{1/4}$；充分大 $R$ 时其条件自动成立。
在 $[T_R,\infty)$，两种方差均非负非增，且都不超过
$\sqrt{\eta_R}$。因此

$$
\boxed{
\sup_{t\ge0}|V_R(t)-v_R(t)|\le C_f\eta_R^{1/4}.
}
\tag{FW14}
$$

固定 $R$ 后先耗尽有限自由外盒，保持原无限态归一化系数；
有限 pin 条件矩、有限支撑整个函数及所有固定时间公式通过极限。
随后才使用 FW13 令 $R$ 增长。没有构造无限体积完整电流分量。

## 5. 原行加权的产品记录集中

固定 $t$，独立 Bernoulli 集合的参数为
$p_i=1-e^{-tw_i}$。按任意确定顺序揭示这些坐标。
对 $v_{A_t^0}$ 的 Doob martingale，揭示坐标 $i$ 的条件均值
差绝对值不超过 $2c_i\sqrt{v_0}$，由 FW4 得到

$$
\sum_i E[(\Delta_i)^2\mid\mathcal F_{i-1}]
\le4v_0\sum_i p_i(1-p_i)c_i^2
\le4v_0t\alpha,\qquad
|\Delta_i|\le2M\sqrt{v_0}.
\tag{FW15}
$$

因此除 NF7 的导数加权上界之外，现在还有

$$
\operatorname{Var}(v_{A_t^0})\le4v_0t\alpha.
\tag{FW16}
$$

这里即使退火响应很陡，右侧也由原行权支付。
对任意 $u>0$，同一 martingale 给更强的有限指数界

$$
\boxed{
\Pr\{|v_{A_t^0}-V(t)|\ge u\}
\le2\exp\left\{-\frac{u^2}
 {2[4v_0t\alpha+(2M\sqrt{v_0})u/3]}\right\}.
}
\tag{FW17}
$$

为明确所用概率论步骤：若条件均值为零的增量满足
$|\Delta|\le b$，则对 $0<\lambda<3/b$，指数级数及
$k!\ge2\cdot3^{k-2}$ 给
$E(e^{\lambda\Delta}\mid\mathcal F)
\le\exp\{\lambda^2E(\Delta^2\mid\mathcal F)/[2(1-\lambda b/3)]\}$。
逐层迭代，使用 FW15 的确定性总方差上界，再取
$\lambda=u/(a+bu/3)$ 即得 FW17；负尾同理。

### 全时间 level grid

对任意有限 $T$ 和 $0<h<1$，按确定性非增函数 $V(t)/v_0$
下降 $h$ 的每个水平取一个时刻，再加入 $0,T$。
最多有 $\lceil1/h\rceil+2$ 个网格点。若所有网格点的偏差
不超过 $h$，两个函数的单调性给 $[0,T]$ 内的偏差至多 $2h$。
$T$ 之后两者都由其终点值控制。
FW17 因而推出

$$
\boxed{
\begin{aligned}
&\Pr\!\left\{
\sup_{t\ge0}\left|\frac{v_{A_t^0}-V(t)}{v_0}\right|
>2h+\frac{V(T)}{v_0}\right\}\\
&\quad\le
2(\lceil1/h\rceil+2)
\exp\left\{-\frac{h^2}
 {2[4T\alpha/v_0+(2M/(3\sqrt{v_0}))h]}\right\}.
\end{aligned}}
\tag{FW18}
$$

没有要求退火分位正则或密度有下界，也没有对每个格点分别
付出源支撑大小的并集成本。

### 随误差要求变化的截断：更快的全时间速率

固定小常数 $u_f>0$，只依赖 $A_f$。对
$\eta_R^{1/3}\le u\le u_f$，改取

$$
T_R(u)=\frac{2W_R\eta_R}{u}.
\tag{FW19a}
$$

充分大 $R$ 时 $T_R(u)/2\le W_R$。
原 IP 随机序及 CR19 的磁化包络给
$V_R(T_R(u))\le v_R(T_R(u)/2)\le u$，且
$T_R(u)\alpha_R\le2A_f\eta_R/u$。
PE12 的 $B_RW_R^2\eta_R^2\ge3/8$ 与 $B_R\le2$ 还给
$W_R\eta_R\ge\sqrt3/4$，所以 $M_R\le C_f\eta_R$。

在 FW18 取水平误差 $h=u$。其指数分母被 $C_f\eta_R/u$
支配，水平网格数至多 $C/u$。此外，在 $[0,T_R(u)]$ 使用
FW12，得到退火与物理方差之差至多
$4\sqrt{2A_f\eta_R/u}$；在其后两者都不超过 $u$。
因为 $u^3\ge\eta_R$，这整个确定性误差不超过 $C_fu$。
取 $u_f$ 足够小，还保证 FW12 所需的
$M_RT_R(u)\le2A_fu^2\le1/4$。

令 $D_R^v=\sup_{t\ge0}|v_{A_t^0}-v_R(t)|$。上述有限估计合并为

$$
\boxed{
\Pr\{D_R^v>C_fu\}
\le\frac{C_f}{u}\exp\!\left(-\frac{c_fu^3}{\eta_R}\right),
\qquad \eta_R^{1/3}\le u\le u_f.
}
\tag{FW19}
$$

于是取充分大的固定常数倍
$h_R=[\eta_R\log(\mathrm e/\eta_R)]^{1/3}$，
右侧概率可小于 $C_f\eta_R$。由 $0\le D_R^v\le1$，同时得到

$$
\boxed{
E D_R^v\le C_fh_R,
\qquad D_R^v=O_{\mathbb P,f}(h_R).
}
\tag{FW20}
$$

这里的改进来自把尾部容许质量 $u$ 与累计行方差
$T\alpha$ 一起优化，不能固定在旧 $W_R\sqrt{\eta_R}$ 截断后
只改网格。定性 quenched CDF 收敛也可从恢复稿 PFp38 加其
有界对数密度推出；FW19 的指数尾和 FW20 的 $1/3$ 速率是
本稿新增支付。没有宣称时间概率的 TV 收敛。

## 6. 真正纯响应的全时间传递

沿同一条普通历史有逐路径的精确分解

$$
1-v_{A_t^0}=Z_\omega(t)+R_\omega(t),\qquad
R_\omega(t)=\sum_{\tau_i\le t}\delta_i(A_{\tau_i-}^0)^2,
\quad 0\le R_\omega(t)\le r_\omega.
\tag{FW21}
$$

IP15–IP17 已支付
$Er_\omega\le e_R=(2A_f+1)\eta_R$。
FW20、FW21 立即证明 FW1，且还保留显式尾界

$$
\Pr\!\left\{
\sup_{t\ge0}|Z_{\omega,R}(t)-[1-v_R(t)]|>C_fu\right\}
\le\frac{C_f}{u}e^{-c_fu^3/\eta_R}
       +\frac{C_f\eta_R}{u}
\tag{FW21a}
$$

在 FW19 的同一 $u$ 范围内成立。后一项仅为全时间回归质量的
Markov 支付；没有把它并入一个未经证明的指数尾。
若 $S_\omega=Z_\omega(\infty)=1-r_\omega>0$，
逐路径归一化 CDF $Z_\omega(t)/S_\omega$ 与
$1-v_{A_t^0}$ 的距离至多 $r_\omega$，故也满足 FW1。
$S_\omega=0$ 的事件概率至多 $e_R$，任选概率补全即可。

相应的退火纯响应概率 $E Z_\omega(t)/(1-Er_\omega)$ 满足

$$
\sup_{t\ge0}\left|
\frac{E Z_\omega(t)}{1-Er_\omega}-[1-v_R(t)]\right|
\le C_f\eta_R^{1/4}+e_R.
\tag{FW22}
$$

FW22 的证明也可直接用其与总退火损失的 TV 差不超过 $e_R$，
不必把 FW1 的随机误差再次积分。

## 7. 普通 iid 前缀无需随机时移

令 $I_1,I_2,\ldots$ iid，$\Pr(I=i)=w_i/W$，
$A_n=\{I_1,\ldots,I_n\}$、$V_n=E v_{A_n}$。
FW4 给每一步的退火下降

$$
0\le V_n-V_{n+1}\le\frac{2v_0^{3/2}}W.
\tag{FW23}
$$

Poisson 化只是同一位置列表与独立总计数 $N\sim\mathrm{Pois}(n)$
的恒等式：$V(n/W)=E V_N$。由 FW23 及 $E|N-n|\le\sqrt n$，

$$
\boxed{|V_n-V(n/W)|\le\frac{2v_0^{3/2}\sqrt n}W.}
\tag{FW24}
$$

这是退火比较，不在实际路径上将 $N$ 强行等同于 $n$。
在原临界族，对 FW19 的同一误差要求 $u$，取
$L_R(u)=\lceil4W_R^2\eta_R/u\rceil$。
时刻 $T_R(u)$ 的 Poisson 总次数均值为 $2W_R^2\eta_R/u$；
非增性和 Poisson 上尾给
$V_{L_R(u)}\le u+e^{-cW_R^2\eta_R/u}$，
与 IP38 相同的证明现在保留 $u$。
由 $W_R\eta_R\ge\sqrt3/4$，指数尾在此整个范围内最终都小于 $u$。

当 $n\le L_R(u)$，FW24 至多
$C\sqrt{\eta_R/u}+2/W_R$，而 FW12 在 $t=n/W_R$ 的误差
也是 $C_f\sqrt{\eta_R/u}$；取 $u_f$ 更小即可统一支付其条件。
当 $n\ge L_R(u)$，两个非增方差都被终点 $C u$ 支配。
因为 $u^3\ge\eta_R$，得到

$$
\boxed{
\sup_{n\ge0}|V_n-v_R(n/W_R)|\le C_fu,
\qquad\eta_R^{1/3}\le u\le u_f.
}
\tag{FW25}
$$

实际 iid 路径也可直接集中，无需先控制 Gamma 等待时间。
对固定 $n$ 揭示 iid 位置的 Doob martingale。
给定已揭示的过去，令 $B$ 为对所有未来位置平均后、尚未插入
当前位置时的条件方差均值；若当前位置为 $i$，对应条件均值
位于 $[B-2c_i\sqrt{v_0},B]$。因此每层条件方差至多
$4v_0\alpha/W$，增量绝对值至多 $2M\sqrt{v_0}$。
同 FW17 的指数级数证明给

$$
\Pr\{|v_{A_n}-V_n|\ge u\}
\le2\exp\left\{-\frac{u^2}
 {2[4nv_0\alpha/W+(2M\sqrt{v_0})u/3]}\right\}.
\tag{FW26}
$$

对非增序列 $V_n/v_0$ 作水平网格，每次跨越水平时保留其前后
两个整数；点数至多 $2\lceil1/h\rceil+4$。
FW18 的同一论证成立，指数中的 $T\alpha$ 换成
$L_R(u)\alpha/W$，前因子至多增加二倍。
原临界族中 $L_R(u)\alpha/W\le C_f\eta_R/u$。
合并 FW25，令 $D_R^{v,\mathrm{iid}}
=\sup_{n\ge0}|v_{A_n}-v_R(n/W_R)|$，得到

$$
\boxed{
\Pr\{D_R^{v,\mathrm{iid}}>C_fu\}
\le\frac{C_f}{u}e^{-c_fu^3/\eta_R},\qquad
E D_R^{v,\mathrm{iid}}\le C_fh_R.
}
\tag{FW27}
$$

第一式在上述 $u$ 范围内，第二式的
$h_R=[\eta_R\log(\mathrm e/\eta_R)]^{1/3}$ 与 FW20 相同。

iid 列表与普通 Poisson 路径具有相同的位置顺序。
全时间回归质量只依赖该列表，不依赖等待时间；仍有
$Er_\omega\le e_R$。于是 FW27 和逐前缀的 FW21 证明 FW2，
并给与 FW21a 完全相同的纯 iid 全前缀尾界。
重复位置在列表中保留，其响应为零。

## 8. 形成分位与谱接口

CR6–CR8 给 $a_{R,j}=\alpha_{R,j}^{-2}$ 及

$$
1-v_R(t)=\sum_j2a_{R,j}
 \psi(a_{R,j}t^2),\qquad
\psi(u)=\frac{u(3+u)}{(1+u)^2},\qquad
2\sum_j a_{R,j}=1.
\tag{FW28}
$$

FW1–FW2 因而将**同一原源的整个 variance-weighted Lee–Yang 谱**
直接送到普通实际 pin 的形成曲线，而非只比较一个逆平方矩。

例如令 $\theta_R(q)$ 为物理响应 CDF $1-v_R(t)$ 的广义分位，
$T_{\omega,R}(q)=\inf\{t:Z_{\omega,R}(t)\ge q\}$。
在 FW1 的全时间误差不超过 $\epsilon$ 的事件上，

$$
\theta_R(q-\epsilon)\le T_{\omega,R}(q)
\le\theta_R(q+\epsilon),\qquad \epsilon<q<1-\epsilon.
\tag{FW29}
$$

在严格端点或广义逆的约定差异处，可先将 $\epsilon$ 任意微量
增大后取极限。这里没有乘性时间因子；邻近分位误差仍有必要，
不假设同一个固定分位具有比值稳定性。
FW2 对 iid 触发序号给相同结论，以 $n/W_R$ 读取并保留整数取整。

因为 CR9 仍只有 $1-v_R(t)\le B_Rt^2/2$，这些结果不会自己把
物理形成时间压到 $C/\sqrt{B_R}$，也不会制造固定时间正质量。
它们可无时间损失地传递以后得到的实际物理形成下界。

FW1 的 CDF 误差不支付无界时间矩。CR5 已有
$E\Theta_R=W_R$ 而 $\Theta_R/W_R\to0$ 于概率；薄尾的时间矩
不能由这里的全时间 Kolmogorov 收敛直接搬到普通 pin。
同样，不把 $o(1)$ 误差提升成 $o(B_R)$，不据此重证或替换
FP20、PM15 已有的固定时间 Binder **相对**结果。

## 来源与剩余缺口

除另行注明的 OC 和恢复稿固定提交外，仓库输入固定于本稿开头
的初始远端版本。采用范围为：

- [nonlinear-formation-clock.md](nonlinear-formation-clock.md)，
  NF1–NF4 的原残余 current 椭圆与无对数单跳界；NF13 的原临界
  行界。新指数界不需要复核或重复构造该 current identity。
- [independent-pin-flow.md](independent-pin-flow.md)，
  IP4、IP8–IP17 的真实记录混合方差、随机序、普通生成元与
  全时间回归支付；IP29、IP37–IP38 的具体捕获上端。
  已读取这些推导，尤其保留 IP9 中的 $r_t$。
  其文件 blob 为 `8aef2fcadb512e99c5bfddc6fa7a88bc93ccacc0`。
- [pin-selection.md](pin-selection.md)，PS9–PS18 的固定终点
  真实后验鞅及其二次变差证明已完整读取；FW5 只需要该处的
  $r_t\le(1-e^{-Mt})v(t)$，不依赖记录均值三阶偏度估计。
  其文件 blob 为 `f52f3ef6817523a3e4a56d839c0fb59d46481b33`。
- [pin-production-measure.md](pin-production-measure.md)，PM26 的
  单位置普通均值控制；FW6–FW8 是该控制在完整均值生成元中的
  新用途。
- [crossover-response.md](crossover-response.md)，CR6–CR9、CR17–CR21
  的原非负源 Lee–Yang 乘积、GHS 正密度与临界上端。
  其文件 blob 为 `3a8949f9dacafed0a652333ec22a129d695b82ed`。
  FW10 的对数模量直接由已读取的 CR8 原谱和逐项估计推出。
- Session-6 [ordinary-pin-centered-production.md][OC]，固定提交
  `c87b45cd7996e3c28f2086a7e682204387cdc438`，blob
  `bf8db8626edbd4d029e0f45ae10480a7215f032a`，提交前完整读取。
  OC2、OC24 已给所有 $M_RT_R\to0$ 窗口中的 Binder 加权累计
  误差；OC3、OC29 给相对 first-root 和逐计数累计比较；
  OC30–OC33 给绝对同一时钟识别及 $4W_R\eta_R$ 的正量捕获。
  OC31–OC32 的模量与恢复法有上述明确归属。
- 本单元恢复稿 [pin-formation-profile.md][PFp]，在
  `db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879` 完整读取，
  原十一批 blob 为 `f9afe65440cb4281b5ef9127ca8c09f920bf7860`。
  PFp17–PFp24 已有更强的正累计误差、Binder 时间和全时间退火
  Kolmogorov 比较；PFp31–PFp32 支付原 iid 退火比较；
  PFp38–PFp39 已给实际路径对物理时钟的标量对数 Wasserstein
  控制。全部保留为恢复前的既有成果。
- 同一恢复提交的 [quenched-marked-clock.md][QC] 和
  [marked-response-clock.md][EC] 已完整读取作范围比较。
  EC24 保留精确源对的退火对数输运；QC9 的方差 trace 与
  QC1/QC2、QC20/QC23 给带位置标签的 quenched 输运。
  本稿不把其标量特例或空间标签输运重复列为新结果，也未把
  本稿的标量指数界升级成一个未证明的细源标签 TV 结论。

OC 的正累计 balance 比本稿的有符号退火证明更强。按 OC 自身
的原行上界及记号，在 $T=W_R\sqrt{\eta_R}$ 上，
$\mathcal B_R(T)=3M_RF_R'(T)+M_R^2T^2=O_f(\eta_R)$。
OC32 因而在整个 $[0,T]$ 上给纯退火 CDF 误差
$O_f(\sqrt{\eta_R})$；OC20 的非负误差、纯响应单调性和
$v_R(T)\le\sqrt{\eta_R}$ 再支付全部 $t\ge T$。
这说明全时间**退火**同一时钟比较本身已经是 OC 的直接后果，
而且其误差比 FW14 的独立证明更小；恢复稿 PFp23–PFp24 也已
明确陈述并证明该结论。FW1–FW2 的新定量证明不需要借用
OC 或 PFp 的 centered-production 或 shifted-balance 前提。

甚至标量 quenched Kolmogorov **收敛本身**也不能算新增：
PFp14 使物理响应的对数 CDF 为 $3/2$-Lipschitz，故由一维
CDF 面积三角下界，$d_{\rm K}^2\le3W_1$。
将其与 PFp38 及 Jensen 合并，已有
$E d_{\rm K}\le C_f[(M_R\log(\mathrm e/M_R))^{1/4}
+\eta_R^{1/4}]$；全时间回归支付再传给真正纯 law。
在只使用 $M_R\le C_f\eta_R$ 的统一包络下，它给
$O_f([\eta_R\log(\mathrm e/\eta_R)]^{1/4})$。

本稿新得到的是 FW19/FW21a/FW27 的**全时间指数尾**、
FW1–FW2 的更快 $1/3$ 期望上确界速率，以及直接针对全部
原 iid 整数前缀的有限 martingale 支付。它与 QC 的保空间标签
输运相互补充，不替代后者，也不把恢复内容重新署为本批结果。
仍未关闭的是这些曲线何时取得固定正幅度；在所有固定时间
窗口内，既有结果仍允许质量为 $\Theta(B_R)\to0$。
指定宏观三盒的正质量、原单分量碰撞下界、固定纯幂归一化、
全序列场律唯一性与完整共形极限均未由本稿证明。

[OC]: https://github.com/TheorySwampland/ising-model-cache/blob/c87b45cd7996e3c28f2086a7e682204387cdc438/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/ordinary-pin-centered-production.md
[PFp]: https://github.com/TheorySwampland/ising-model-cache/blob/db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-formation-profile.md
[QC]: https://github.com/TheorySwampland/ising-model-cache/blob/db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/quenched-marked-clock.md
[EC]: https://github.com/TheorySwampland/ising-model-cache/blob/db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/marked-response-clock.md
