# 保留源对与第三到达位置的正 current 非线性 lift

日期：2026-10-28（America/Los_Angeles；UTC 为 2026-10-29）。第九批起点：
main@7650dbc0ddb3a30da3bbbcfeb27668dcecea7990；完整重读本单元
ENTRY.md。本文为作者探索性推导，不是独立复核或文献首创声明。
只改本文，其他单元只读。

## 结果与范围

上一批 [FP10–FP15][FP] 在完全收缩的源 $X$ 上，把所有逐次回归
损失放进原完整分量的直接命中预算。这里把同一个单点软场计算
逐个源对执行，得到真正的 **entrywise 正恒等式**。它不依赖于
从矩阵 PSD 推断逐项非负。

由此可构造一个新的正 current lift：保留原 sourced-plus-vacuum
完整分量、原有序源对、完整普通 pin 历史、停止时刻及第三个到达
位置；只在直接命中停止中拒绝回归部分。其三源投影**恰好**是
真实条件 Ising 模型的 compensated 非线性张量。所有非命中的
交互停止全部保留。

特别地，原 current 与终点 pin 集互不相交的纯反馈实验，是这个
非线性 lift 的一个精确限制子测度。于是 [RP][RP] 的带原 current
标签下界可以送到真实三源响应，不再丢失初始源对。原
$\delta_C$-偏置源对边缘，正好是原四阶亏损核收缩另外两个槽后
的概率分布。

与本批 [pin-production-measure.md][PM] 的已付标量差额结合，
固定时间一和 $\lceil W_R\rceil$ 次 iid 访问前，这两个完整
标记测度的未归一化 variation 是 $o(B_R)$；归一化概率 TV
为 $O(M_R+M_R^2/B_R)\to0$。这里允许 $B_R\to0$。

本文构造的新 lift 与 [CS10–CS12][CS] 的按三源比例统一 thinning
具有相同的物理三源边缘，但在完整 current 扩展上一般不是同一个
测度。所有相对 TV 结论都明确指本文的 direct-only thinning。
这些结论保留空间标签，不给指定宏观盒一个未经证明的正质量，
也不证明 $B_R$ 的固定正下界。

## 1. 未收缩的有限图残余 measure

固定有限自由零场铁磁 Ising 图 $H$，耦合非负且有限。写
$G_{xy}=\mu_H(\sigma_x\sigma_y)$。对 $G_{xy}>0$ 的有序源对
$(x,y)$，令 $\mathbb Q^{xy}$ 是两个独立原电流的 law，边界分别
为 $x\triangle y$ 和 $\varnothing$。保留并图中含标记 $x$ 的
完整分量 $C$，记 $D=H\setminus C$。重复 $x=y$ 保留其标记分量。
可以始终保留两份完整电流记录，不只保留顶点集合 $C$。

若 $G_{xy}=0$，下文以 $G_{xy}\mathbb Q^{xy}$ 表示的有限测度
定义为零；没有除以零的条件 law。

对正 pin 集 $A$，记

$$
\begin{gathered}
a_G(A)=\mu_G(\sigma_A=+),\qquad
R_A(C)=a_D(A)/a_H(A)\quad(A\subset D),\\
Z_A(C)=\mathbf1_{\{A\cap C=\varnothing\}}R_A(C)^2,\qquad
C_{xy}^A=\operatorname{Cov}_{\mu_{H,A}}(\sigma_x,\sigma_y),\\
\lambda_A^{xy}(dC)=G_{xy}Z_A(C)\,\mathbb Q^{xy}(dC).
\end{gathered}
\tag{ML1}
$$

测度中的 $dC$ 可以表示整个 marked 电流记录；所有被积函数只
用到的部分再作相应投影。[CS4][CS]，即 [PF6][PF] 的未收缩版本，
给出

$$
\boxed{\lambda_A^{xy}(1)=C_{xy}^A.}
\tag{ML2}
$$

这是逐 $(x,y)$ 的正 measure，而不仅是对一个源二次型的表示。
恢复删去的铁磁耦合和 GKS 给 $0<R_A\le1$。对 $k\notin C$，
二元条件概率给
$R_{A+k}/R_A=(1+m_k^{D,A})/(1+m_k^{H,A})\le1$；
命中 $C$ 后 $Z$ 变为零。因此 $Z_{A+k}\le Z_A$。

## 2. 单点软场给逐源对的回归支付

固定 $A,k,x,y$，省略背景下标，记

$$
m=\mu_{H,A}\sigma_k,\quad r=1+m,\quad
d_x=C_{xk}^A,\quad d_y=C_{yk}^A,\quad
q_{xyk}=-\kappa_{3,\mu_{H,A}}(\sigma_x,\sigma_y,\sigma_k).
$$

FKG、GHS 及硬 pin 极限给 $d_x,d_y,q_{xyk}\ge0$。在
$\mu_{H,A}$ 上增加软场 $h\sigma_k$，写 $z=\tanh h$。直接对
二元倾斜展开二阶原矩与两个均值之积，得到

$$
\boxed{
C_{xy}^{A,h}
=C_{xy}^A-\frac{q_{xyk}z}{1+mz}
           -\frac{d_xd_y z^2}{(1+mz)^2}.
}
\tag{ML3}
$$

例如两个均值的增量分别是 $d_xz/(1+mz)$、
$d_yz/(1+mz)$；一次系数正好为三阶 cumulant。这里没有把
不同 $x,y$ 的乘积替换为平方，也没有使用 signed 源的单调性。

在 $\lambda_A^{xy}$ 的支撑上定义

$$
Y(C)=\mathbf1_{\{k\in D\}}\mu_{D,A}\sigma_k,\qquad
L_{xyk}(A)=\lambda_A^{xy}(k\in C).
$$

[FP3][FP] 的非均匀场完整分量证明逐 $(x,y)$ 适用。对其使用同一个
额外软场 $h\sigma_k$，在 $A$ 上取硬 pin 极限，得到

$$
C_{xy}^{A,h}
=\frac{C_{xy}^A+2z\int Y\,d\lambda_A^{xy}
       +z^2\{\int Y^2\,d\lambda_A^{xy}-L_{xyk}(A)\}}
       {(1+mz)^2}.
\tag{ML4}
$$

当 $k\in C$ 时补集中没有这个软场，所以该分量的分子因子为
一。除以 $\cosh^2h$ 后产生 $1-z^2$，给出 ML4 的负项
$-z^2L_{xyk}$。这也是重复标记或 $k=x,y$ 时不能省略的项。

比较 ML3–ML4 的一次、二次系数：

$$
\begin{aligned}
2\int Y\,d\lambda_A^{xy}&=2mC_{xy}^A-q_{xyk},\\
\int Y^2\,d\lambda_A^{xy}-L_{xyk}
 &=m^2C_{xy}^A-mq_{xyk}-d_xd_y.
\end{aligned}
\tag{ML5}
$$

因此得到本稿的主要局部恒等式

$$
\boxed{
\begin{gathered}
L_{xyk}(A)=d_xd_y+V_{xyk}(A),\\
V_{xyk}(A):=\int [Y(C)-m]^2\,\lambda_A^{xy}(dC)\ge0,\\
L_{xyk}(A)\ge d_xd_y\ge\frac{d_xd_y}{r^2}.
\end{gathered}}
\tag{ML6}
$$

这些是对每一个 $(x,y,k)$ 的数值恒等式和不等式。其非负性来自
原本就非负的逐对 measure，以及 integrand 的平方；不从一个
PSD 矩阵的非对角元推断符号。

$k\in A$ 时 $d_x=d_y=0$，残余分量不含 $k$，且 $Y=m=1$；
ML6 全部为零。若某一观测标记已 pinned，则其 covariance 和
对应残余 measure 也为零。空背景下 $Y=m=0$，ML6 还原
$G_{xy}\mathbb Q^{xy}(k\in C)=G_{xk}G_{yk}$。

取 $h\to\infty$ 的 ML3 给真实单 pin 的张量恒等式

$$
C_{xy}^A-C_{xy}^{A+k}
=\frac{q_{xyk}}r+\frac{d_xd_y}{r^2}.
$$

令

$$
T^{\rm away}_{xyk}(A)=
\int_{\{k\notin C\}}
 \left[1-\left(\frac{1+\mu_{D,A}\sigma_k}{r}\right)^2\right]
 d\lambda_A^{xy}\ge0.
$$

总 covariance 停止质量是 $L_{xyk}+T^{\rm away}_{xyk}$。
结合 ML6 得到完全正的逐三源拆分

$$
\boxed{
\frac{q_{xyk}}r
=T^{\rm away}_{xyk}
 +\left(1-\frac1{r^2}\right)d_xd_y+V_{xyk}.
}
\tag{ML7}
$$

## 3. 只在直接命中中拒绝回归的张量 lift

定义逐背景、逐三源的拒绝比例

$$
\rho_{xyk}(A)=
\begin{cases}
\displaystyle\frac{d_xd_y}{r^2L_{xyk}(A)},&L_{xyk}(A)>0,\\
0,&L_{xyk}(A)=0.
\end{cases}
\qquad 0\le\rho_{xyk}(A)\le1.
\tag{ML8}
$$

第二种情形同时有 $d_xd_y=0$。对一次原分量停止，若到达点
$k\notin C$，全部接受；若 $k\in C$，以概率
$1-\rho_{xyk}(A)$ 接受。即使用 acceptance density

$$
\mathfrak a(A,x,y,k,C)
=1-\rho_{xyk}(A)\mathbf1_{\{k\in C\}}\in[0,1].
\tag{ML9}
$$

可加一个独立均匀随机数来实现这个 thinning；写作有限测度
密度则不需要增加坐标。

给定任意确定 pin 列表 $(i_1,\ldots,i_N)$，令
$A_n=\{i_1,\ldots,i_n\}$。原停止在第 $n$ 次的逐对 current
measure 为

$$
\mathsf S_n^{xy}(dC)
=G_{xy}[Z_{A_{n-1}}(C)-Z_{A_n}(C)]\mathbb Q^{xy}(dC).
$$

它在直接命中部分的总量为 $L_{xyi_n}(A_{n-1})$。ML8 所拒绝的
总量恰好是 $C_{xi_n}^{A_{n-1}}C_{yi_n}^{A_{n-1}}/
(1+m_{i_n})^2$。因此

$$
\boxed{
\int\mathfrak a(A_{n-1},x,y,i_n,C)\,d\mathsf S_n^{xy}(C)
=\frac{-\kappa_{3,\mu_{H,A_{n-1}}}
       (\sigma_x,\sigma_y,\sigma_{i_n})}
       {1+\mu_{H,A_{n-1}}\sigma_{i_n}}.
}
\tag{ML10}
$$

这已经是逐 $(x,y,i_n)$ 的精确等式。重复 pin 时两边为零。
thinning 比例只依赖有限图、pin 背景和三个位置，不依赖之后
拿来收缩前两槽的源权重。

## 4. 完整原实验上的正测度支配

现取非负有限源 $X=\sum_iw_i\sigma_i$，$v=\mu_HX^2>0$、
$W=\sum_iw_i$，去掉零权位置。初始 pair law 为
$w_xw_yG_{xy}/v$，条件 current law 为 $\mathbb Q^{xy}$，合称
$\mathbb Q$。独立抽整个普通 iid 列表，位置 law $w_i/W$，再
独立抽 $E\sim\operatorname{Exp}(1)$。按照 [CS2–CS9][CS]，令

$$
P_*=\mathbb Q\otimes(w/W)^{\otimes\mathbb N}
                    \otimes\operatorname{Exp}(1),\qquad
J=\inf\{n\ge1:Z_{A_n}(C)\le e^{-E}\}.
\tag{ML11}
$$

每个原分量含正权初始标记，所以 $J$ 不晚于首次直接命中且
几乎处处有限。给定 current 和完整列表，$J=n$ 的概率为
$Z_{A_{n-1}}-Z_{A_n}$。这是继承的 CS survival law，本文不将其
列作新构造。

保留全部这些坐标，定义两个有限测度

$$
\begin{aligned}
d\mathsf L_N
 &=\mathbf1_{\{J\le N\}}
   \mathfrak a(A_{J-1},x,y,I_J,C)\,dP_*,\\
d\mathsf P_N
 &=\mathbf1_{\{J\le N,\ C\cap A_N=\varnothing\}}\,dP_*.
\end{aligned}
\tag{ML12}
$$

在第二行的事件上，每个已发生的停止都是 non-hit，故
$\mathfrak a=1$。所以有比标量下界更强的精确限制关系

$$
\boxed{
\mathsf P_N
=\mathbf1_{\{C\cap A_N=\varnothing\}}\mathsf L_N,
\qquad
0\le\mathsf P_N\le\mathsf L_N\le
                 \mathbf1_{\{J\le N\}}P_*.
}
\tag{ML13}
$$

它保留整个 current 记录、初始 pair、完整 pin 历史、停止计数
$J$、第三位置 $I_J$ 和原阈值 $E$。任意这些坐标的非负可测
标签都可以乘入这个正测度比较。若再附加独立 Poisson 到达
时刻，同样保留实际时刻坐标，且可以把 $J\le N$ 换成
$S_J\le t$，把 $A_N$ 换成时刻 $t$ 的终点 pin 集。

ML10 说明，投影掉 current 和 $E$ 后，$\mathsf L_N$ 的物理
三源边缘准确为

$$
\boxed{
v\,\mathsf L_N(d\omega,J=n,x,y,I_J=k)
=\mathbf1_{\{n\le N,\ I_n(\omega)=k\}}
 P_{\rm iid}(d\omega)\,w_xw_y
 \frac{-\kappa_{3,\mu_{H,A_{n-1}(\omega)}}
                 (\sigma_x,\sigma_y,\sigma_k)}
      {1+\mu_{H,A_{n-1}(\omega)}\sigma_k}.
}
\tag{ML14}
$$

ordinary Poisson 版本的三源时间边缘则为
$v^{-1}w_xw_yw_k E_{Q_s^0}[q_{xyk}(A)/(1+m_k^A)]\,ds$。
没有换成磁场生成的真实 record law，也没有重抽一个与当前
背景不相干的 current。

写

$$
\begin{gathered}
\mathscr I_H(N)
=E_{\rm iid}\sum_{n\le N}
\frac{-\kappa_{3,\mu_{H,A_{n-1}}}(X,X,\sigma_{I_n})}
     {1+\mu_{H,A_{n-1}}\sigma_{I_n}},\\
\overline\Phi_H(N)
=vE_{\mathbb Q\otimes{\rm iid}}
 [\mathbf1_{\{C\cap A_N=\varnothing\}}(1-R_{A_N}(C)^2)].
\end{gathered}
$$

积分阈值后得到

$$
v\mathsf L_N(1)=\mathscr I_H(N),\qquad
v\mathsf P_N(1)=\overline\Phi_H(N).
\tag{ML15}
$$

因而不仅有 FP14 的标量比较；对每一对观测位置及任意给定列表，
还有

$$
\boxed{
\sum_{n\le N}\frac{q_{xyi_n}(A_{n-1})}{1+m_{i_n}^{A_{n-1}}}
\ge
G_{xy}E_{\mathbb Q^{xy}}
 [\mathbf1_{\{C\cap A_N=\varnothing\}}(1-R_{A_N}^2)].
}
\tag{ML16}
$$

可以给初始两个槽使用不同非负源权重、给到达位置使用另一
普通 pin law，或乘任意非负 pair mask；ML6–ML16 的有限图
正性均保持。本文的临界常数仍采用原同一源的 RP 假设，不把
这一代数推广解释为不同源族已有同一临界控制。
这里的 pair mask 不要求秩一或 PSD；例如两个指定区域之间的
有序源对 indicator 可以直接使用。

### 与 CS 的 lift 区分

CS 在给定 $(A,x,y,k)$ 后，对全部停止分量使用共同接受比例
$[q_{xyk}/r]/[q_{xyk}/r+d_xd_y/r^2]$。本文对非命中全部接受，
只在 direct hit 上使用 ML8。两者都有 ML14 的同一个三源
边缘，但完整 current 条件 law 可以不同。ML13 及后面的
current 标记 TV 都指本文的 $\mathsf L$。

原 current、完整 iid 输入与阈值在基底 $P_*$ 下相互独立；
响应选择及归一化 thinning 后一般不再独立。保留原 current
意味着从原 law 抽样再以明确的正核选择，并非声称选择后的
current 边缘仍等于未偏置的 $\mathbb Q$。

## 5. 原四阶亏损的源对边缘与固定时间空间标签

继续用同一非负源。设

$$
\begin{gathered}
K=-\kappa_{4,H}(X)>0,\qquad
\delta_C=v-\mu_DX_D^2,\qquad
\bar\delta=E_{\mathbb Q}\delta_C=K/(2v),\\
\nu_\delta(dC,dx,dy)=\frac{\delta_C}{\bar\delta}
                                      \mathbb Q(dC,dx,dy),\qquad
D_{xy}=-\kappa_{4,H}(X,X,\sigma_x,\sigma_y).
\end{gathered}
$$

未收缩 soft covariance 公式给
$C_{xy}(t)=G_{xy}E_{\mathbb Q^{xy}}e^{-2\Delta_C(t)}$，其中
$\Delta_C(t)=\log\mu_He^{tX}-\log\mu_De^{tX_D}
             =\delta_Ct^2/2+O(t^4)$。
左侧的二次系数为
$\kappa_{4,H}(X,X,\sigma_x,\sigma_y)/2$。比较得到

$$
\boxed{
G_{xy}E_{\mathbb Q^{xy}}\delta_C=\tfrac12D_{xy},\qquad
\nu_\delta(x,y)=\frac{w_xw_yD_{xy}}K.
}
\tag{ML17}
$$

所以被 RP 保留的初始 pair，不是任意额外装饰，而是原四点
亏损的一对真实源标记。

更逐项地，令
$\Delta G_C(u,z)=G_H(u,z)-\mathbf1_{\{u,z\in D\}}G_D(u,z)\ge0$。
对两个非负局部场比较混合二次系数，同样给

$$
G_{xy}E_{\mathbb Q^{xy}}\Delta G_C(u,z)
=-\tfrac12\kappa_{4,H}(\sigma_x,\sigma_y,\sigma_u,\sigma_z).
\tag{ML18}
$$

若需要另外两个标签，可以在抽到 $C$ 后按
$w_uw_z\Delta G_C(u,z)/\delta_C$ 抽取辅助删除标记 $(u,z)$；
$\delta_C=0$ 的零偏置质量部分任意定义。则 $\nu_\delta$ 下
四标签的边缘恰为 $w_xw_yw_uw_z[-U_4(x,y,u,z)]/K$。
这些辅助删除标记**不是**实际到达位置 $I_J$，不能混同为原
非线性张量的额外槽。给基底附上这个明确的条件核后，ML13
及 RP 的初始标签比较仍然成立。

下面调用 RP 的定量界时，另保持其假设 $0<v\le1$。
令 $b$ 为同源 Lee–Yang 零点的最大逆平方，
$M=\max_{w_i>0}\mu_H(X\sigma_i)$，并沿用 [RR][RR]、[RP][RP] 的

$$
q(r)=\frac13\left[\frac{5r-3r^2}{(1-r)^2}+5r\right],\qquad
\zeta=\frac{4vM^2}{K},\qquad q(r)\le4r\quad(0\le r\le1/8).
$$

对任意原 current 标签 $0\le h(C,x,y)\le1$，RP17–RP18 与
ML13 立即给 ordinary Poisson 时刻 $t$ 的有标签实际响应下界

$$
\boxed{
v\mathsf L_t^0(h)
\ge\frac{Kt^2}{16}
 \left[\nu_\delta(h)-2tM-q(bt^2/4)-\zeta\right],
\qquad bt^2/4<1.
}
\tag{ML19}
$$

当 $h=h(x,y)$ 时，左侧是有该真实 pair mask 的 ML14 张量，
右侧 $\nu_\delta(h)$ 是 ML17 的四阶亏损 pair 边缘。完整
current 标签依赖于本文规定的 lift；物理三源张量自身没有一个
预先唯一的隐藏 current 条件 law。

ordinary iid 情形，$N\ge W$、$0<\theta<1$ 且
$b\theta^2/4<1$，RP24 同样给

$$
\boxed{
v\mathsf L_N(h)
\ge\frac{K\theta^2}{16}
 \left[\nu_\delta(h)-\frac{2NM}{W}
                  -q(b\theta^2/4)-\zeta\right]
 -v e^{-W[\log(1/\theta)-1+\theta]}.
}
\tag{ML20}
$$

这不是对每个小空间集合都有一个独立相对误差，而是对任意
标签统一、总误差相对于原 $K$ 的单边比较。错误项没有除以
该标签自身可能很小的质量。

在原方差一临界光滑源族中，按 [RP25–RP29][RP] 保持权重作
固定 $R$ 的自由外盒耗尽，然后 $R\to\infty$。有
$M_R\to0$、$M_R^2/B_R\to0$，以及相对于 $B_R$ 已支付的
Poisson 尾；$b_H\le1/\sqrt6$。因此若一族 pair masks
$0\le h_R(x,y)\le1$ 满足

$$
\liminf_{R\to\infty}\nu_{\delta,R}(h_R)\ge\beta,
\qquad 0<\beta\le1,
$$

在 ML20 取固定 $\theta^2=\beta/2$，或在 ML19 取
$t^2=\beta/2\le1$ 并使用实际响应对时间的单调性，可得

$$
\boxed{
\begin{aligned}
\liminf_{R\to\infty}
 \frac{\mathscr I_R(\lceil W_R\rceil;h_R)}{B_R}
 &\ge\frac{\beta^2}{32}
          \left(1-\frac1{2\sqrt6}\right)>\frac{\beta^2}{64},\\
\liminf_{R\to\infty}
 \frac{\mathscr I_R^0(1;h_R)}{B_R}
 &\ge\frac{\beta^2}{32}
          \left(1-\frac1{2\sqrt6}\right)>\frac{\beta^2}{64}.
\end{aligned}}
\tag{ML21}
$$

$\mathscr I(\cdot;h_R)$ 由 ML14 的精确张量投影定义。
若 $\beta=1$，上一批全质量 RP29 的特定参数给更好的常数；
这里的作用是任意正比例的亏损源对都能被保留。ML21 没有
证明指定分离宏观盒的 $\nu_{\delta,R}$ 质量满足该假设。

固定源有限位置 masks 的条件 spin 矩收敛，故 ML14 的物理
投影可按 FP17 的证明耗尽外盒。完整 current 标签若没有给定
无限体积极限，则保留有限外盒的有序 $\liminf$ 表述，不假设
原完整分量已经有一个有限的无限体积实现。

## 6. 与终点纯反馈的完整标记 TV 接口

本节先记录不需要任何渐近估计的精确事实。用
$\|\mu-\nu\|_{\rm var}=\int|d\mu-d\nu|$ 表示有限测度 variation
norm；概率 TV 取该 norm 的一半。ML13–ML15 直接给

$$
\boxed{
v\|\mathsf L_N-\mathsf P_N\|_{\rm var}
=\mathscr I_H(N)-\overline\Phi_H(N)\ge0.
}
\tag{ML22}
$$

ordinary Poisson 终点 $t$ 也有完全相同的式子，右边为
$\mathscr I_H^0(t)-\overline\Phi_H^0(t)$。这保留的是 ML13 列出
的整个扩展空间，不只是 count 或标量时间。

若 $\overline\Phi>0$，归一化后甚至有精确公式

$$
\boxed{
d_{\rm TV}\left(
 \frac{\mathsf L}{\mathsf L(1)},
 \frac{\mathsf P}{\mathsf P(1)}\right)
=\frac{\mathscr I-\overline\Phi}{\mathscr I}
=\Pr_{\mathsf L/\mathsf L(1)}(C\cap A_{\rm terminal}\ne\varnothing).
}
\tag{ML23}
$$

证明是 $\mathsf P$ 恰为 $\mathsf L$ 在终点 avoidance 事件上的
限制；差额与 $\mathsf P$ 支撑互斥。因此任何对标量差额的
$o(B_R)$ 控制，只要分母已由 RP–FP 支付为 $cB_R$，都会变成
这里真正保留初始 pair 和第三到达位置的 normalized TV
收敛。它不会把 RP 的时间倍率二夹逼升级为 pin 与软场的等量
渐近式；那是另外的比较。

### 本批 companion 已支付的相对误差

完整读取本批 [pin-production-measure.md][PM] 的证明。这里只
采用其 PM1–PM15 的普通输入差额界，不使用后续正生产测度的
空间结论。令 $\alpha=\sum_iw_ic_i^2\le Mv$。其 PM5 从
真实单 pin 增量证明
$0\le-\mathcal G_0a_0\le2MK_0+4Ma_0$，再与精确
$\mathscr I-\overline\Phi=\text{直接命中量}-\text{累计回归量}$
合并。原 Poisson 过程在 $2Mt<1$ 时给 PM9，故 ML22 现在成为

$$
\boxed{
v\|\mathsf L_t^0-\mathsf P_t^0\|_{\rm var}
\le Kt^2\frac{Mt+2M\alpha/K}{1-2Mt}.
}
\tag{ML24}
$$

这个结果用的是有符号差额的原生成元支付，不是把旧绝对
record-TV 误差除以 $K$。

ordinary iid 的 PM10–PM12 同样保留原输入。记
$t_N=N/W$、$t_N^+=(1+N^{-1/4})N/W$、
$\tau_N=e^{-\sqrt N/4}$。对 $N\ge1$、$2Mt_N^+<1$，有

$$
\boxed{
\begin{aligned}
v\|\mathsf L_N-\mathsf P_N\|_{\rm var}
&\le 2Mt_N U_N+2M\alpha\frac{N(N-1)}{W^2},\\
U_N&=\frac{(K/2+2M\alpha)(t_N^+)^2}
           {(1-2Mt_N^+)(1-\tau_N)}.
\end{aligned}}
\tag{ML25}
$$

这里 $U_N$ 是实际非线性预算的上界。其证明只 Poissonize
逐列表单调的累计非线性预算，Chernoff 尾是乘性分母；没有
额外的尾概率除以 $K$。因此可用于很小的原 Binder 质量。

在原临界族，PM13 已支付
$M_R\alpha_R/B_R\le M_R^2/B_R\to0$。结合 RP29–FP20 的
同一个 $cB_R$ 下界，ML23–ML25 给出主相对标记结论。以下
$\mathsf L_{H,R},\mathsf P_{H,R}$ 可同时指普通 Poisson 时间一，
或者恰好 $N_R=\lceil W_R\rceil$ 次 iid 访问的两组测度：

$$
\boxed{
\begin{aligned}
\limsup_{H\uparrow\mathbb Z^3}
 \frac{v_H\|\mathsf L_{H,R}-\mathsf P_{H,R}\|_{\rm var}}{B_R}
&\le C\left(M_R+\frac{M_R^2}{B_R}\right)\longrightarrow0,\\
\limsup_{H\uparrow\mathbb Z^3}
 d_{\rm TV}\left(
 \frac{\mathsf L_{H,R}}{\mathsf L_{H,R}(1)},
 \frac{\mathsf P_{H,R}}{\mathsf P_{H,R}(1)}\right)
&\le C\left(M_R+\frac{M_R^2}{B_R}\right)\longrightarrow0.
\end{aligned}}
\tag{ML26}
$$

$C$ 是充分大尺度可取的有限常数。两个分母对充分大 $R$、
随后充分大的自由外盒为正：实际响应有 $cB_R$ 下界，而
两侧质量差为 $o(B_R)$。在每个外盒中，比较的两测度定义在
同一个扩展空间；这里没有暗设跨外盒的完整 current 极限。

所以在新 lift 的早期非线性响应选择下，原完整分量碰到整个
终点 pin 集的概率趋零，而且有 ML26 的显式相对速率。
任意有界的初始 pair、第三到达位置、空间 current 事件、
历史或停止时间标签都同时保留。第三位置的一个指定空间集合
当然可能只有很小的质量；TV 只支付误差，不凭空提供该集合的
正下界。

对 ML21 的 pair masks $h_R$，还可以先保留 mask 再归一化。
其实际质量至少为 $c\beta^2B_R$，而乘 mask 后的差额不超过
未加 mask 的正差额。于是

$$
\boxed{
\limsup_H d_{\rm TV}\left(
 \frac{h_R\mathsf L_{H,R}}{\mathsf L_{H,R}(h_R)},
 \frac{h_R\mathsf P_{H,R}}{\mathsf P_{H,R}(h_R)}\right)
\le C\beta^{-2}\left(M_R+\frac{M_R^2}{B_R}\right)
\longrightarrow0.
}
\tag{ML27}
$$

这给正比例第四亏损源对的条件空间版本，而不要求 mask 是
PSD 或两个非负源的秩一乘积。

同一有限图支付还适用于已付的增长时间窗。PM14 与 ML24 给
$t_RM_R\to0$ 时未归一化差额 $o(B_Rt_R^2)$；当 RP19 的
括号有固定正下界时，它可以归一化为全标记 TV 收敛。例如
$b_Rt_R^2\le1/4$ 并同时 $t_RM_R\to0$ 即可，因
$q(b_Rt_R^2/4)\le b_Rt_R^2\le1/4$、$\zeta_R\to0$。
这包括 RP31 的 $t_R=c/\sqrt{b_R}$、$0<c\le1/2$ root clock，
仍按先固定 $R$ 和该时钟、耗尽外盒、最后 $R\to\infty$ 的
顺序。它不把可能增长的时钟变成一个固定时间正幅度。

## 7. 归属与准确限制

- [CS3–CS12][CS]，在本批基线完整读取，blob
  `8d32d8d314515ac26b8c4caf9e81f93442ce05e5`：原逐 pair
  covariance survival 核、独立指数阈值实现、原三源比例
  thinning 均按其归属采用。本文不采用其绝对 regression
  $o(1)$ 误差来支付 $B_R$ 相对比较。
- [FP3–FP17][FP]，完整读取：非均匀正场完整分量因子分解、
  scalar 单点二次系数、first-hit 支付和固定源耗尽。本文新加
  ML3–ML10 的逐 pair 正恒等式与 direct-only tensor thinning，
  以及其完整标记限制关系 ML13。FP 的 signed 补偿四阶 PSD
  结果不参与本稿证明。
- [PF][PF] 的未收缩 finite component identity 经 CS4 采用；
  [Phase 1 GG7–GG8][GG] 的 switching 来源经 FP3 保留。
  本稿没有更改其零场原 law、完整分量或自由诱导补集约定。
- [RP17–RP29][RP]、[RR26][RR] 和 [MC13–MC15][MC] 的假设与
  已付相对误差，在 ML19–ML21 原样保留；本文没有再次证明
  这些旧估计，也没有用绝对 $O(M_R)$ 代替其相对支付。
- [PM1–PM15][PM]：本批已完整读取新稿，其平方回归率下降、
  有符号差额支付及只作用于单调非线性预算的 Poisson 计数
  上界，提供 ML24–ML27 的定量误差。主 lift ML1–ML23 不依赖
  PM；PM 的标量证明也不依赖本稿的新 lift，因此互相引用的
  最终全标记结论没有证明循环。PM 后续生产测度的空间结果
  不作为本稿输入。

没有使用一个矩阵 PSD 来声称所有非对角项非负；ML6 的逐项
平方表示已经直接证明所需的更强符号。没有把两个不同 source
slots 强行视作同一个随机变量，也没有把 signed masks 当成
正测度。

对任意有符号有界标签，可以在已经构造的有限测度上积分或用
TV 控制；但 ML19–ML21 的单边下界首先是 $0\le h\le1$ 的
陈述。任意新的无界几何 observable 不随 TV 自动转移。

本稿的确切新增结论是一个有正确三源边缘的正 current 耦合，
以及它对终点纯反馈的全标签保留。它不是原 pin 与软场响应的
逐路径等同，也不是对宏观分离源标签正质量的证明。

[CS]: https://github.com/TheorySwampland/ising-model-cache/blob/7650dbc0ddb3a30da3bbbcfeb27668dcecea7990/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/current-survival-clock.md
[FP]: https://github.com/TheorySwampland/ising-model-cache/blob/7650dbc0ddb3a30da3bbbcfeb27668dcecea7990/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-forcing-persistence.md
[PF]: https://github.com/TheorySwampland/ising-model-cache/blob/7650dbc0ddb3a30da3bbbcfeb27668dcecea7990/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/pin-component-feedback.md
[GG]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md
[RP]: relative-pin-transport.md
[RR]: relative-complement-response.md
[MC]: mixed-current-budget.md
[PM]: pin-production-measure.md
