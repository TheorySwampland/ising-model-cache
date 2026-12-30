# 原 iid pins 的四阶驱动起始窗口与早期纯非线性下界

日期：2026-10-29（UTC）。第七批起点：
`ising-model-cache/main@9d328408537c028a3687382f527a8eb20de97dbd`；
前批 SY 已在 `d544628bd040d602f735c20fbd9ace3ccf9d4d3a` 发布。
完整重读本单元 `ENTRY.md`。状态：作者探索性推导，不构成独立
复核或文献首创声明。

## 1. 已证明什么

[pin-synergy-scale.md](pin-synergy-scale.md) 的 SY20–SY28 给出
普通原源 iid pin 历史上精确的有符号四阶驱动，且其余阻尼在全
历史的期望总量至多 $5M_R$。本稿进一步控制驱动何时可以转为负，
并把起点的 Binder 级导数延长成实际前缀下界。

设 $\mathscr I_R(n)$ 为前 $n$ 次普通 iid 访问中，真实单 pin
**纯非线性**方差损失的期望。保持原固定光滑源、方差归一化及
位置概率 $w_i/W_R$。本稿证明，充分大 $R$ 时有

$$
\begin{gathered}
n_{0,R}=\left\lfloor\frac{B_R^{1/4}}{16M_R}\right\rfloor
\longrightarrow\infty,\qquad n_{0,R}\le W_R/8,\\
\mathscr I_R(n_{0,R})\ge c_f B_R^{3/2},\\
\boxed{\quad
\mathscr I_R(\lceil W_R\rceil)
\ge c_f\min\left\{B_R^{5/4},\frac{B_R^{5/2}}{M_R^2}\right\}.
\quad}
\end{gathered}
\tag{PO1}
$$

这是直接的非线性跳跃下界，没有从总方差损失中减去一个可能
比信号大的 $O(M_R)$ 回归项。特别地，已有
$B_RW_R^2\to\infty$ 推出

$$
W_R^3\,\mathscr I_R(\lceil W_R\rceil)\longrightarrow\infty.
\tag{PO2}
$$

它仍是可以衰减的量，**不是固定正响应幅度**。若 $B_R\to0$，
右侧依然可能趋零。新的内容是 Binder 相对的实际增长窗口、一个
转向门槛及已经支付的早期非线性下界；没有把原缺口换个名字。

驱动估计来自两条不同且范围明确的一手不等式：CJN 的零场四阶
耦合单调性只用于一个仍然零场的 ghost 图；Lebowitz 的正场
四阶**上界**控制负驱动，而不宣称正场四阶累积量统一定号。

## 2. 对象与继承的精确演化

先取有限零场自由铁磁 Ising 图，以及非负源

$$
X=\sum_{i\in S}w_i\sigma_i,\qquad
\mu X^2=1,\quad W=\sum_iw_i,\quad
c_i=\mu(X\sigma_i),\quad M=\max_{i\in S}c_i,
\quad B=-\kappa_{4,\mu}(X).
\tag{PO3}
$$

零权坐标省略。记 $\mu_A=\mu(\cdot\mid\sigma_A=+)$，并沿用 SY：

$$
\begin{gathered}
m=\mu_AX,\quad v_A=\operatorname{Var}_{\mu_A}X,\quad
m_i=\mu_A\sigma_i,\quad r_i=1+m_i,\quad
C_{ij}=\operatorname{Cov}_{\mu_A}(\sigma_i,\sigma_j),\\
d_i=\operatorname{Cov}_{\mu_A}(X,\sigma_i),\quad
k_i=-\kappa_{3,\mu_A}(X,X,\sigma_i),\quad
H_{ij}=-\kappa_{3,\mu_A}(X,\sigma_i,\sigma_j),\\
q_{ij}=\kappa_{4,\mu_A}(X,X,\sigma_i,\sigma_j),\qquad
\mathsf D_{ij}=r_ir_j+C_{ij}=4\mu_A(\sigma_i=\sigma_j=+).
\end{gathered}
\tag{PO4}
$$

FKG、GKS、普通非负场 GHS 给 $d_i,C_{ij},k_i,H_{ij}\ge0$，
$d_i\le c_i\le M$，$1\le\mathsf D_{ij}\le4$，
$\mathsf D_{ij}\ge r_i,r_j$。重复标记与已经 pin 的坐标均保留；
后二阶及以上累积量为零。

定义实际单 pin 跳跃和速率

$$
\begin{gathered}
\delta_i=\frac{d_i}{r_i},\quad \zeta_i=\frac{k_i}{r_i},\quad
v_A-v_{A+i}=\zeta_i+\delta_i^2,\\
K_0(A)=\sum_iw_i\zeta_i,\quad
a_0(A)=\sum_iw_i\delta_i^2,\quad D_0(A)=K_0(A)+a_0(A),\\
b_j(A)=\sum_iw_i\frac{-q_{ij}}{\mathsf D_{ij}},\qquad
\mathcal B(A)=\sum_jw_jb_j(A),\qquad
\mathcal G_0g(A)=\sum_jw_j[g(A+j)-g(A)].
\end{gathered}
\tag{PO5}
$$

采用 SY20–SY22 已付的逐背景精确式

$$
\mathcal G_0K_0=\mathcal B-\mathcal E,
\qquad 0\le\mathcal E\le4M K_0+2M a_0,
\qquad a_0\le Mv_A\le M.
\tag{PO6}
$$

所有 pins 仍作用在原模型上；$\mathcal B$ 始终保留其符号。
令 $I_1,I_2,\ldots$ 按 $\varrho(i)=w_i/W$ 普通 iid 抽取，
$A_n=\{I_1,\ldots,I_n\}$，并写

$$
\begin{gathered}
k_n=\mathbb E K_0(A_n),\qquad
\mathscr I(n)=\mathbb E\sum_{j=0}^{n-1}\zeta_{I_{j+1}}(A_j)
             =\frac1W\sum_{j=0}^{n-1}k_j,\\
0\le\mathscr I(n)\le1-\mathbb E v_{A_n}\le1,
\qquad m_{A_n}\le nM\quad\hbox{逐路径}.
\end{gathered}
\tag{PO7}
$$

最后一界用 $0\le\delta_i\le M$ 逐次相加。没有对 iid 列表施加
形成概率或响应选择权重。

对原临界固定非负紧支光滑 $f$，继承 PE12、SY4 的

$$
M_R\to0,\qquad 1\le M_RW_R\le A_f,\qquad
0<B_R\le2,\qquad \frac{B_R}{M_R^2}\to\infty.
\tag{PO8}
$$

$MW\ge1$ 是 $\sum_iw_ic_i=1\le MW$。
不要求 $B_R$ 有正下界。

## 3. 负四阶驱动必须由已经存在的三阶响应支付

Lebowitz [P1] 的式 (2.3) 与定理 (2.5a) 在非负场下给

$$
\boxed{\quad
q_{ij}\le2(m_i k_j+m_j k_i).
\quad}
\tag{PO9}
$$

这比“正场第四阶符号未知”多给出一个定量上界，但仍允许正负
两种符号。下面说明其准确用法。

在两份同律独立副本上写
$Q_x=(\sigma_x-\sigma'_x)/2$、
$T_x=(\sigma_x+\sigma'_x)/2$。该文的恒等式收缩为

$$
q_{ij}=8\operatorname{Cov}(Q_X^2,T_iT_j)
                  +2(m_jk_i+m_ik_j).
\tag{PO10}
$$

其中 $Q_X=\sum_xw_xQ_x$。在该文的 disagreement 集合条件分解中，
$\mathbb E(Q_X^2\mid D)$ 随 $D$ 增加，
$\mathbb E(T_iT_j\mid D)$ 随 $D$ 减少；集合律满足 FKG，故第一
项非正。非负源收缩合法。重复位置的平方在 disagreement 集合
中是占据指示函数，仍具有上述单调性，所以同一证明覆盖重复
标记；硬 plus pins 取非负场极限。这没有使用任意符号场版本。

因为 PO9 右边非负，结合 $\mathsf D_{ij}\ge r_i,r_j$ 得

$$
\boxed{
\begin{aligned}
\sum_{ij}w_iw_j\frac{[q_{ij}]_+}{\mathsf D_{ij}}
 &\le4mK_0,\\
[b_j(A)]_-&\le2m\zeta_j+2m_jK_0,\qquad
\mathcal B(A)\ge-4mK_0.
\end{aligned}}
\tag{PO11}
$$

例如 $\sum_{ij}w_iw_jm_ik_j/\mathsf D_{ij}
\le(\sum_iw_im_i)(\sum_jw_jk_j/r_j)=mK_0$。
因此 PO6 有一个全背景的反向变化速率下界

$$
\boxed{\quad
\mathcal G_0K_0(A)\ge-(4m+4M)K_0(A)-2M^2.
\quad}
\tag{PO12}
$$

还有直接保留所到位置的计数预算：对任意 $N$，

$$
\mathbb E\sum_{n<N}[b_{I_{n+1}}(A_n)]_-
\le\frac4W\sum_{n<N}\mathbb E[m_{A_n}K_0(A_n)]
\le4MN\,\mathscr I(N).
\tag{PO13}
$$

所以前缀中的负四阶驱动不能免费产生；其账单由此前真实的
第三阶非线性率和条件均值支付。这个式子不要求已有响应质量
达到一个固定数，也不把所到 pin 当作独立于其历史的响应标记。

## 4. 零场 ghost 图保留原 Binder 驱动

给原图增加一个 ghost 自旋 $\sigma_g$，并对 $i\in A$ 增加
铁磁边 $h\sigma_i\sigma_g$，随后令 $h\to\infty$。
**扩展图在整个过程中仍无外场。** 条件于 $\sigma_g=+$，原自旋
的极限律是 $\mu_A$；每个偶数原自旋矩在不条件化的 ghost 图中
也等于对应的 $\mu_A$ 偶矩。

令

$$
\begin{aligned}
D^g_{ij}(A)={}&-\mu_A(X^2\sigma_i\sigma_j)
   +\mu_A(X^2)\mu_A(\sigma_i\sigma_j)\\
 &\hspace{15mm}+2\mu_A(X\sigma_i)\mu_A(X\sigma_j),\qquad
d^{(4)}_{ij}=-\kappa_{4,\mu}(X,X,\sigma_i,\sigma_j).
\end{aligned}
\tag{PO14}
$$

$D^g_{ij}$ 是上述零场扩展图的负四阶累积量，不是 $-q_{ij}$。
CJN [P2, Theorem 1] 对各条铁磁耦合的单调性，先在有限 $h$ 使用，
然后取硬边极限，证明

$$
D^g_{ij}(A)\ge d^{(4)}_{ij}\ge0.
\tag{PO15}
$$

原文定理明确允许重复标记。$X$ 的系数非负，故收缩不改变不等号。
原物理耦合没有减弱，ghost 的源权为零。正场累积量的符号或
耦合单调性均未被假设。

把 PO14 的偶原矩展开为 $\mu_A$ 的中心累积量，精确得到

$$
D^g_{ij}
=-q_{ij}+2mH_{ij}+m_i k_j+m_j k_i+2m^2m_im_j.
\tag{PO16}
$$

这一步保留了条件均值引起的全部项，尤其不能删去最后的
$2m^2m_im_j$。由 PO15、$\mathsf D_{ij}\le4$，以及
$\sum_{ij}w_iw_jd^{(4)}_{ij}=B$，有

$$
\sum_{ij}w_iw_j\frac{D^g_{ij}}{\mathsf D_{ij}}\ge B/4.
$$

另一方面，$\sum_jw_jH_{ij}=k_i$ 给
$\sum_{ij}w_iw_jH_{ij}/\mathsf D_{ij}\le K_0$；
两个 $m_i k_j$ 项各至多 $mK_0$；最后一项至多 $2m^4$。
因此得到逐背景下界

$$
\boxed{\quad
\mathcal B(A)\ge B/4-4mK_0(A)-2m^4.
\quad}
\tag{PO17}
$$

结合 PO6，核心前向估计是

$$
\boxed{\quad
\mathcal G_0K_0(A)
\ge B/4-2m^4-(4m+4M)K_0(A)-2M^2.
\quad}
\tag{PO18}
$$

它在每个实际 pin 背景成立。$B$ 始终是原零场、原权重的量，
没有对 pin 后剩余自旋重新归一化。

### 4.1 驱动转向的门槛

若 $m\le B^{1/4}/16$，则 $B/4-2m^4\ge B/8$。
所以对 $m>0$，PO17 给

$$
\mathcal B(A)\le0
\quad\Longrightarrow\quad
K_0(A)\ge\frac{B}{32m}.
\tag{PO19}
$$

在 $B\ge32M^2$ 的同一均值窗口，PO18 类似给
$\mathcal G_0K_0(A)\le0\Rightarrow
K_0(A)\ge B/[32(m+M)]$。
这是一条转向前已有响应的门槛，不是把转向事件本身重新定义成
一个未证明目标。

已有正场 ghost 配对界 $k_i\le2m_i v_A$ 给
$K_0\le\sum_iw_ik_i\le2mv_A\le2m$。
因此存在绝对常数 $a_*>0$，使在 PO8 的原临界族中，充分大 $R$
时所有满足 $|A|\le a_*\sqrt{B_R}/M_R$ 的背景都满足

$$
\mathcal B(A)\ge B_R/8,\qquad
\mathcal G_0K_0(A)\ge B_R/8.
\tag{PO20}
$$

证明是 $m_A\le |A|M_R\le a_*\sqrt{B_R}$ 代入 PO17–PO18：
$4mK_0\le8m^2$，$4MK_0\le8Mm$，且 $M_R/\sqrt{B_R}\to0$。
先取足够小的 $a_*$，再取充分大 $R$，所有扣除总和小于 $B_R/8$。
该访问数阈值趋于无穷，因为 $B_R/M_R^2\to\infty$。

PO19–PO20 说的是固定背景下对**全部原到达源**收缩的
$\mathcal B$ 和 $\mathcal G_0K_0$。它们不排除某个单独 $b_j<0$，
也不排除正场某个 $q_{ij}>0$。在更长的已证稀疏前缀中，SY38
要求正负驱动都出现；二者没有冲突。

## 5. 把 Binder 级起点延长为实际增长前缀

对 PO18 取第 $n$ 次普通 iid 前缀的期望。
用 $m_{A_n}\le nM$，得到精确可用的递推下界

$$
\boxed{
k_{n+1}\ge
\left(1-\frac{4M(n+1)}W\right)k_n
 +\frac{B/4-2(nM)^4-2M^2}{W},\qquad k_0=0.
}
\tag{PO21}
$$

这一步没有 Taylor 展开长前缀，也不要求前缀中每次增量都同号。
取

$$
a=1/16,\qquad n_0=\lfloor aB^{1/4}/M\rfloor.
\tag{PO22}
$$

在 PO8 下，$n_0\to\infty$，且
$n_0/W\le aB^{1/4}/(MW)\le2^{1/4}/16<1/8$。
充分大 $R$ 时 $B\ge32M^2$，于是 $n<n_0$ 的加性强迫至少
$B/(8W)$。各乘法扣除 $x_n=4M(n+1)/W$ 均非负，并且

$$
\sum_{n<n_0}x_n
=\frac{2Mn_0(n_0+1)}W
\le\frac{2a^2\sqrt B}{MW}+\frac{2aB^{1/4}}W<1/2
\tag{PO23}
$$

对充分大 $R$ 成立。故任意子区间的乘积
$\prod(1-x_n)\ge1-\sum x_n\ge1/2$。
迭代 PO21，得到

$$
\boxed{
k_n\ge\frac{Bn}{16W}\quad(1\le n\le n_0),\qquad
\mathscr I(n)\ge\frac{Bn(n-1)}{32W^2}
                 \quad(1\le n\le n_0).
}
\tag{PO24}
$$

特别地存在绝对 $c>0$ 使

$$
k_{n_0}\ge c\frac{B^{5/4}}{MW}\ge c_fB^{5/4},\qquad
\mathscr I(n_0)\ge c\frac{B^{3/2}}{(MW)^2}\ge c_fB^{3/2}.
\tag{PO25}
$$

整数部分由 $n_0\to\infty$ 支付。PO24 是 Binder 相对的增长
初始窗口；即使 $B\ll M$，其纯非线性下界仍成立。
它没有使用普通记录 TV 误差去估计比该误差更小的响应质量。

## 6. 用已付负驱动预算延长种子响应

PO12 现在有不同作用：它允许在最初强迫下界失效后继续传播已经
产生的响应。在 $n\le\lceil W\rceil$ 时，
$m_{A_n}\le nM\le A_f+M$。取一个只依赖 $f$ 的固定
$C_f\ge8(A_f+1)$，则

$$
k_{n+1}\ge(1-C_f/W)k_n-2M^2/W
\quad(n\le\lceil W\rceil).
\tag{PO26}
$$

设 $s_f>0$ 为 PO25 的常数，使
$k_{n_0}\ge s_fB^{5/4}$。取

$$
\tau_f=\min\{1/4,1/(4C_f)\},\qquad
t_* =\min\{\tau_f,s_f B^{5/4}/(16M^2)\},\qquad
r_* =\lfloor Wt_*\rfloor.
\tag{PO27}
$$

对所有 $0\le r\le r_*$，迭代 PO26，并在充分大 $W$ 时用
$(1-C_f/W)^r\ge e^{-2C_fr/W}$，得到

$$
k_{n_0+r}
\ge e^{-2C_fr/W}s_fB^{5/4}-2M^2r/W
\ge\tfrac14s_fB^{5/4}.
\tag{PO28}
$$

这里 $n_0+r_*<\lceil W\rceil$。
同时 $Wt_*\to\infty$：常数支平凡；另一支使用
$WB^{5/4}/M^2=(MW)M^{-1/2}(B/M^2)^{5/4}\to\infty$。
故 $r_*\ge Wt_*/2$，再对 PO28 求和，证明

$$
\boxed{
\mathscr I_R(\lceil W_R\rceil)
\ge c_f\min\left\{B_R^{5/4},\frac{B_R^{5/2}}{M_R^2}\right\}.
}
\tag{PO29}
$$

这一传播已经支付剩余的 $2M^2$ 加性衰减，没有把它隐去。
在可能的 $B_R\to0$ 分支上，相对 PO25 的 $B_R^{3/2}$ 下界，
PO29 的改善因子至少是常数乘
$\min\{B_R^{-1/4},B_R/M_R^2\}\to\infty$。

由于 $MW\le A_f$，PO29 还蕴含

$$
W_R^3\mathscr I_R(\lceil W_R\rceil)
\ge c_f\min\left\{
 W_R^{1/2}(B_RW_R^2)^{5/4},
 (B_RW_R^2)^{5/2}\right\}\longrightarrow\infty.
\tag{PO30}
$$

PO25 本身也已给该定性发散；PO29 改善的是固定倍数前缀里的
明确质量下界。所有这些量都是单位原方差下的纯非线性损失。
若使用 IP35 的响应选择律，其前缀概率只需再除以已付的
$n_R^0\to1$；本证明并未依靠那个重加权概率空间。

## 7. 与现有形成曲率、位置隔离和已知捕获尺度的关系

在本批起点完整读取了 session-4 的三篇新稿 [R4]。

FC7–FC29 的递减对数形成曲率及其精确 stopping law，保留整个
普通 iid 历史，并以全历史 TV 误差比较第三响应。FC32–FC34 还
证明其一阶计数矩主要由概率趋零的晚尾承担。本稿没有重新定义
该停止时间或使用其不受一致可积性控制的矩；PO21 是对原
$K_0(A_n)$ 本身的逐背景演化下界。

RI19–RI25 在全响应测度下隔离到达位置，并支付出生分母；这个
全时间空间结论不自动提供 Binder 相对的早期误差。这里始终保留
$\mathsf D_{ij}$ 和 $1+m_i$，也没有把 RI 的局部小磁化当作
全局条件均值 $m_A$ 小。DG 的两通道自由删除证书涉及另一种
物理图操作，没有被换成 plus 条件核。

本稿的 $n_{0,R}\le W_R/8$ 与原 IP38 捕获几乎全部质量的
$L_R=\lceil4W_R^2\sqrt{\eta_R}\rceil$ 属于不同结论：
PO24–PO29 给早期**可衰减**质量；IP38 给增长前缀里的 $1-o(1)$
质量。由 $W_R\sqrt{\eta_R}\to\infty$，确有 $W_R=o(L_R)$。
没有把前者的可衰减下界说成后者的固定幅度版本。

PO16 中 $2m^4$ 对当前推导有实际作用：只用 CJN 保留原 $B$，
就只能在 $m^4\lesssim B$ 时获得正的强迫项。向固定归一化时间
延长时，PO12 可以保留已生成的种子，却不能保证有新的 Binder
级强迫不断加入。删除这个均值项，或把带负 ghost 系数的中心化
源放入非负源的 CJN 收缩，都会超出已付不等式的范围。

因此仍缺少固定 $C,c>0$ 使
$\mathscr I_R(\lceil CW_R\rceil)\ge c$。PO29 没有证明该命题，
也没有否定可能的 $B_R\to0$。固定纯幂、全序列、OS 与 Möbius
联合目标仍未解决。

## 8. 极限处方与来源

全部代数先在有限自由图及有限非负 ghost 耦合上使用。
固定原源、固定 $A$ 后令 ghost 耦合趋于无穷，有限自旋矩直接
收敛为 all-plus 条件矩。对规定的无限临界自由态，先固定 $R$
与其原无限态归一化系数，再耗尽自由外图；相应有限方差至多一，
所有有限 pin 事件具有正概率。有限源条件矩、原 $B$、行界和
PO9、PO15–PO18 都传到极限。固定 $R$ 的 pin 状态空间仍有限，
随后才作 iid 递推并令 $R\to\infty$。

没有先在正场上调用零场高阶定理，也没有改变源归一化或交换
未经控制的无限记录、无限图和尺度极限。全部计数下界只用有限
前缀。

- [P1] J. L. Lebowitz, *GHS and other Inequalities*,
  Commun. Math. Phys. **35** (1974), 87–92，
  [一手全文](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)，
  式 (2.3)、定理 (2.5a) 及其 disagreement 集合 FKG 证明。
  本批打开正文并读取公式所在页；采用的是 PO9 的正场四阶上界，
  而非正场四阶符号。重复位置和非负线性收缩的处理见 PO10。
- [P2] F. Camia, J. Jiang, C. M. Newman,
  *Monotonicity of Ursell Functions in the Ising Model*,
  [arXiv:2207.12247v2](https://arxiv.org/pdf/2207.12247v2)，
  Theorem 1，式 (7)。本批读取定理、零场模型处方及重复标记
  范围。只在 PO14–PO15 的零场扩展图上采用其 $k=2$ 结论；
  不将它断言为正场条件累积量的耦合单调性。
- [R1] [pin-synergy-scale.md](pin-synergy-scale.md)，
  SY19–SY22：实际四阶驱动、精确分母、正阻尼及其点态上界；
  SY4：原临界 $B_R/M_R^2\to\infty$。
- [R2] [independent-pin-flow.md](independent-pin-flow.md)，
  IP10–IP17、IP33–IP39：实际单 pin 正分解、普通原源 iid
  列表及已付更长前缀。本稿不重新声称其全历史预算。
- [R3] [pin-evolution.md](pin-evolution.md)，PE12–PE13：
  临界磁化连续性给出的 $B_RW_R^2\to\infty$。正场
  $k_i\le2m_iv_A$ 使用既有 ghost 配对证明，具体为 session-4
  `independent-birth-response.md` 的 RT12；其适用域已在 SY 的
  第 7 节保留。
- [R4] session-4 于本批固定起点的
  [iid-formation-curvature.md](https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/iid-formation-curvature.md)、
  [response-site-isolation.md](https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/response-site-isolation.md)、
  [two-channel-deletion.md](https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/two-channel-deletion.md)：
  三篇均完整只读。它们的形成曲率法则、全时间隔离和自由删除
  证书与这里逐背景的驱动保留下界不同，具体关系见第 7 节。

只新增本稿；没有修改其他单元、旧稿或状态文件，也没有为这些
解析推导添加不必要的有限图例子或独立验证流程。
