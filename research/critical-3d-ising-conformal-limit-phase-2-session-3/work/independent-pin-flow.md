# 独立 pin 出生路径上的完整非线性方差预算

日期：2026-10-29（UTC）。第五批起点：
`ising-model-cache/main@1f531937af2adc23b6327716f3c21a77b242da7f`；
本单元第四批为 `15b515e7baef229dc48c925aa722bb5cb84227ca`。
状态：作者完整推导；不构成独立复核或文献首创声明。

## 结果与范围

[pin-poissonization.md](pin-poissonization.md) 已在支付路径相对熵的
时间窗内，将真实重加权记录近似为独立记录。本稿从另一条精确
演化出发：每个源点按速率 $w_i$ 独立到达，首次到达时把原 Ising
自旋固定为 plus。全部自旋相互作用保留，只有 pin 位置的出生独立。

沿这条实际独立路径，条件方差的每次下降精确分成正的第三累积量
项与平方回归项。在原临界光滑源族上，**整个无限时间轴的回归
总预算趋零，非线性总预算趋一**。这不要求几乎全响应的时间窗
落入上一批的相对熵窗口。每条独立路径的非线性跳跃总和也在
$L^1$ 中趋一；最大单次方差下降趋零。

代价是保留真实的一次 pin 分母 $1+\mu_A\sigma_i$。本稿的完整
非线性响应不能直接等同于上一批的 $\pi_t$ 响应：其累计时间律
与实际磁场响应之间有一个已支付的二倍时间比较，误差为
$O_f(\eta_R)$。固定时间正响应仍未建立。

进一步将出生过程写成原概率 $w_i/W$ 的普通 iid 位置列表后，
选取一个非线性响应所产生的**完整列表**偏置也只有 $O_f(\eta_R)$。
时间条件律成为精确的 $\operatorname{Gamma}(n+1,W)$；一个长度
$O(W^2\sqrt{\eta_R})$ 的明确有限 iid 前缀已承载几乎全部预算。
所缺的是将正质量推进到 $O(W)$ 个普通 iid 访问以内。

提交前再与 session-4 的并发原电流分解合并，得到 IP45：上述
有限 iid 前缀以高概率完全避开原完整 marked 分量，但删除该
分量会把这些 pins 的共同取正概率压低一个趋零因子。
这个实际集体反馈结论也仍处在增长前缀上。

## 1. 固定对象及继承输入

采用题面原临界无限自由态 $\mu$，固定非零非负紧支光滑源 $f$，

$$
X_R=\sum_iw_i\sigma_i,\qquad
w_i=\frac{f(i/R)}{\sqrt{\mu(\sum_jf(j/R)\sigma_j)^2}},\qquad
\mu X_R^2=1.
\tag{IP1}
$$

以下省略 $R$。令 $S=\{i:w_i>0\}$，$W=\sum_iw_i$，
$c_i=\mu(X\sigma_i)$，$M=\max_{i\in S}c_i$，
$F(t)=\log\mu e^{tX}$，$v_t=F''(t)$。对 $A\subset S$，写

$$
\mu_A=\mu(\,\cdot\mid\sigma_A=+),\quad
m_A=\mu_AX,\quad v_A=\operatorname{Var}_{\mu_A}X,\quad
m_i^A=\mu_A\sigma_i,\quad
d_i^A=\operatorname{Cov}_{\mu_A}(X,\sigma_i),
\quad k_i^A=-\kappa_{\mu_A}(X,X,\sigma_i).
\tag{IP2}
$$

GKS、FKG、GHS 在这个非负场处方下给
$m_i^A,d_i^A,k_i^A\ge0$，$d_i^A\le c_i$，$0\le v_A\le1$；
$m_A$ 随 $A$ 非减，$v_A$ 随 $A$ 非增。
已 pin 的坐标满足 $d_i^A=k_i^A=0$。

本单元 PE、PS 的原模型输入是

$$
MW\le A_f,\quad M\le C_fR^{-1/2}\longrightarrow0,\quad
H_R=W\|w\|_\infty\asymp_f\chi_R^{-1},\quad
\eta_R=m_c(H_R)\longrightarrow0,
\tag{IP3}
$$

$$
F'(t)\le Wm_c(t\|w\|_\infty),\quad
v_W\le\eta_R,\quad
0\le r_t:=\operatorname{Var}_{\pi_t}m_A\le MF'(t),\quad
v_t=\mathbb E_{\pi_t}v_A+r_t.
\tag{IP4}
$$

这里 $\pi_t$ 始终为 PE26 的精确 all-plus 重加权记录。齐次磁化
$m_c(h)$ 凹且 $m_c(0)=0$，故 $m_c(2H_R)\le2\eta_R$。
IP3–IP4 是已发表输入，不记为本稿结果。

## 2. 独立记录与真实记录的全时间随机序

取独立 $\tau_i\sim\operatorname{Exp}(w_i)$，定义

$$
A_t^0=\{i:\tau_i\le t\},\qquad
Q_t^0=\mathcal L(A_t^0)=\bigotimes_{i\in S}
             \operatorname{Bernoulli}(1-e^{-tw_i}).
\tag{IP5}
$$

这是单个明确的 Markov 路径；不拼接不同终点的后验桥。
其生成元为

$$
\mathcal G_0g(A)=\sum_{i\notin A}w_i[g(A+i)-g(A)].
\tag{IP6}
$$

对任意 $B\subset S\setminus\{i\}$，真实记录的条件 odds 精确是

$$
\frac{\pi_t(i\in A\mid A\setminus\{i\}=B)}
     {\pi_t(i\notin A\mid A\setminus\{i\}=B)}
=\frac{e^{2tw_i}-1}{2}(1+m_i^B).
\tag{IP7}
$$

由于 $0\le m_i^B\le1$，对应条件概率介于
$\tanh(tw_i)$ 与 $1-e^{-2tw_i}$ 之间，并且
$1-e^{-h}\le\tanh h$。有限集合上的共同热浴耦合因此证明

$$
\boxed{\qquad Q_t^0\preceq_{\rm st}\pi_t
                 \preceq_{\rm st}Q_{2t}^0\qquad(t\ge0).\qquad}
\tag{IP8}
$$

证明只需把每个条件更新概率与两个独立 Bernoulli 更新概率夹住，
使用同一均匀数；令有限热浴链到平衡即可。IP8 是全时间随机序，
不是全时间全变差近似。

设 $V_0(t)=\mathbb E_{Q_t^0}v_A$。由 IP4、IP8，

$$
V_0(2t)\le v_t-r_t\le V_0(t),\qquad
\mathbb E_{Q_t^0}m_A\le F'(t).
\tag{IP9}
$$

特别地 $V_0(2W)\le\eta_R$。这已经在真正独立的位置法则下
给出方差抑制，无需知道 $2W$ 是否满足 PP23。

## 3. 精确单 pin 方差下降与独立生成元

条件于一个自旋取 plus 的直接二阶展开给

$$
\delta_i(A):=m_{A+i}-m_A=\frac{d_i^A}{1+m_i^A},\qquad
\ell_i(A):=v_A-v_{A+i}
=\frac{k_i^A}{1+m_i^A}+
       \left(\frac{d_i^A}{1+m_i^A}\right)^2.
\tag{IP10}
$$

所有项非负，且 $\delta_i(A)\le M$。定义

$$
\begin{aligned}
\mathcal K_0(A)&=\sum_iw_i\frac{k_i^A}{1+m_i^A},\\
\mathcal A_0(A)&=\sum_iw_i\delta_i(A)^2,\\
\mathcal D_0(A)&=\mathcal K_0(A)+\mathcal A_0(A)
                =\sum_iw_i\ell_i(A).
\end{aligned}
\tag{IP11}
$$

于是有精确的正演化和回归比较

$$
-\mathcal G_0v_A=\mathcal D_0(A),\qquad
\mathcal G_0m_A=\sum_iw_i\delta_i(A),\qquad
\mathcal A_0(A)\le M\mathcal G_0m_A.
\tag{IP12}
$$

各点最终都到达，故 $v_{A_t^0}\to0$，$m_{A_t^0}\to W$。
对每个固定源先积分全部时间，正性和有限状态链给

$$
\int_0^\infty\mathbb E_{Q_t^0}\mathcal D_0(A)\,dt=1.
\tag{IP13}
$$

不存在对 $\pi_t$ 密度的忽略，也没有将 IP10 的分母置为一。

## 4. 完整回归成本消失

记 $a_R^0=\int_0^\infty\mathbb E_{Q_t^0}\mathcal A_0\,dt$。
在任意确定性 $T$ 处分开，先用 IP12，再用尾部方差预算：

$$
\begin{aligned}
a_R^0
&\le M\mathbb E_{Q_T^0}m_A+
              \int_T^\infty\mathbb E_{Q_t^0}\mathcal D_0\,dt\\
&=M\mathbb E_{Q_T^0}m_A+V_0(T)\le MF'(T)+V_0(T).
\end{aligned}
\tag{IP14}
$$

取 $T=2W$，IP3–IP4、IP9 给

$$
\boxed{
0\le a_R^0\le (2A_f+1)\eta_R=:e_R\longrightarrow0,
\qquad
n_R^0:=\int_0^\infty\mathbb E_{Q_t^0}\mathcal K_0\,dt
       =1-a_R^0\longrightarrow1.
}
\tag{IP15}
$$

这是本稿的全时间独立记录结论。证明只在固定 $R$ 下作正积分，
然后令 $R\to\infty$；没有交换无限时间与尺度极限。

若不保留单 pin 分母，普通第三累积量
$K_A=-\kappa_{3,\mu_A}(X)=\sum_iw_i k_i^A$ 满足
$\mathcal K_0(A)\le K_A\le2\mathcal K_0(A)$。因而其独立记录
时间积分介于 $1-e_R$ 与 $2$ 之间，但本稿没有把其总质量也断言为一。

## 5. 每条路径上的预算与最大跳跃

按实际首次到达顺序，在 $A_{\tau_i-}^0$ 评价 IP10。望远镜相消给

$$
\begin{aligned}
\sum_i\ell_i(A_{\tau_i-}^0)&=1,\\
\sum_i\frac{k_i^{A_{\tau_i-}^0}}{1+m_i^{A_{\tau_i-}^0}}
&=1-\sum_i\delta_i(A_{\tau_i-}^0)^2.
\end{aligned}
\tag{IP16}
$$

Poisson/独立指数时钟的补偿公式与 IP15 给

$$
\mathbb E\sum_i\delta_i(A_{\tau_i-}^0)^2=a_R^0\le e_R.
\tag{IP17}
$$

故 IP16 的非线性跳跃总和在 $L^1$ 中趋一。这个结论针对单个完整
独立出生历史；不是只在退火响应质量里宣布“总和趋一”。

### 5.1 所有 plus-pin 背景中的统一中心尾

采用 Ding–Song–Sun [P1, Corollary 1.3]：有限铁磁图在任意实外场
及硬边界下的逐项协方差不超过零场自由边界值。对非负 $w$ 求和，
在 $\mu_A$ 上再加任意实 $zX$，得到二阶对数配分函数至多一。
因此每个 $A$，不只是典型记录，都满足

$$
\log\mu_A e^{z(X-m_A)}\le z^2/2\quad(z\in\mathbb R),\qquad
\mu_A(|X-m_A|>L)\le2e^{-L^2/2}.
\tag{IP18}
$$

有限自由盒中可直接使用原无限体积方差分母，因为其零场方差至多一。
固定有限 $S,A$ 耗尽自由盒后保留 IP18。
这里特意使用任意符号场的 DSS；普通正场 GHS 本身不足以支付
在 hard-plus 背景中向负方向的整条倾斜直线。

### 5.2 单次方差变化的统一模量

FKG 给 $\mathcal L_{\mu_A}(X)\preceq_{\rm st}
\mathcal L_{\mu_{A+i}}(X)$，故有单调耦合，均值差为
$\delta=\delta_i(A)\le M\le1$。耦合后中心化的两个变量 $U,V$
满足 $\mathbb E|U-V|\le2\delta$，且各自满足 IP18。
函数 $z\mapsto\min(z^2,L^2)$ 是 $2L$-Lipschitz，于是

$$
|\mathbb EV^2-\mathbb EU^2|
\le4L\delta+8e^{-L^2/2}.
\tag{IP19}
$$

若 $\delta>0$，取 $L=\sqrt{2\log(e/\delta)}$；$\delta=0$ 时
两个有随机序的分布相同。函数 $x\sqrt{\log(e/x)}$ 在 $(0,1]$
递增，因此所有 $A,i$ 都有

$$
\boxed{
0\le\ell_i(A)\le\omega_R:=
 \min\{1,10M_R\sqrt{\log(e/M_R)}\}\longrightarrow0.
}
\tag{IP20}
$$

特别地，哪怕在看完全部独立历史后再自适应选出 $k_R$ 次出生，
这些出生的非线性总质量也至多 $k_R\omega_R$。
任意 $k_R\omega_R\to0$ 的选择都无法承担固定质量。
整个原路径的方差下降平方和至多 $\omega_R$。
这是路径逐点结论，不依赖对所选事件作概率独立假设。

### 5.3 连续时间补偿误差统一于全部时间

令

$$
Z_t=v_{A_t^0}-1+\int_0^t\mathcal D_0(A_s^0)\,ds.
\tag{IP21}
$$

它是鞅。其二次变差期望由 IP13、IP20 控制：

$$
\mathbb E\langle Z\rangle_\infty
=\int_0^\infty\mathbb E\sum_iw_i\ell_i(A_t^0)^2dt
\le\omega_R,
\qquad
\mathbb E\sup_{t\ge0}|Z_t|^2\le4\omega_R.
\tag{IP22}
$$

结合 IP15，有

$$
\boxed{
\mathbb E\sup_{t\ge0}\left|
\int_0^t\mathcal K_0(A_s^0)ds-(1-v_{A_t^0})\right|
\le2\sqrt{\omega_R}+e_R.
}
\tag{IP23}
$$

特别地随机连续积分的总质量也在 $L^1$ 中趋一。
这没有证明整个增长时间轴上的随机方差曲线接近其确定性均值；
IP23 比较的是同一路径上的真实方差与其非线性补偿量。

另由 IP18 的四阶矩至多 $16$，

$$
0\le K_A\le\mathbb E_{\mu_A}|X-m_A|^3
\le4\sqrt{v_A}\le4,
\qquad \mathcal D_0(A)\le4+M.
\tag{IP24}
$$

最后一式使用 $\mathcal A_0\le M\sum_iw_i c_i=M$。
故任意时间区间上的路径方差下降至多
$(4+M)|t-s|+2\sup|Z|$。IP22 统一支付随机选择区间的这项误差。
大量微小出生不能在一个趋零时间窗内产生固定方差下降。

## 6. 与实际磁场响应的全时间比较

实际响应时间 $\Theta_R$ 的累计分布为
$F_\Theta(t)=1-v_t$。独立路径完整方差损失的时间概率律为

$$
\mathsf L_0(dt)=\mathbb E_{Q_t^0}\mathcal D_0(A)dt,
\qquad \mathsf L_0([0,t])=1-V_0(t).
\tag{IP25}
$$

由 IP9，对每个 $t\ge0$，

$$
F_\Theta(t/2)\le\mathsf L_0([0,t])\le F_\Theta(t)+r_t.
\tag{IP26}
$$

IP4 给 $r_t\le A_f\eta_R$ 当 $t\le W$；当 $t\ge W$，
$r_t\le v_t\le\eta_R$。因此 IP26 的误差统一于全部时间。
定义非线性有限测度及其归一化

$$
\mathsf I_0(dt)=\mathbb E_{Q_t^0}\mathcal K_0(A)dt,\qquad
\widehat{\mathsf I}_0=\mathsf I_0/n_R^0.
\tag{IP27}
$$

有 $\mathsf L_0-\mathsf I_0\ge0$，其总质量为 $a_R^0$。
于是存在只依赖 $f$ 的常数，使充分大 $R$ 时

$$
\boxed{
F_\Theta(t/2)-C_f\eta_R
\le\widehat{\mathsf I}_0([0,t])
\le F_\Theta(t)+C_f\eta_R
\quad\hbox{对全部 }t\ge0.
}
\tag{IP28}
$$

这是累计分布比较，不是时间律的全变差界。
它在同一尺度族上双向传递固定时间捕获，允许把上限放大二倍。
若所有固定时间内的实际响应质量趋零，独立非线性质量也如此。

在 $U_R=W_R\sqrt{\eta_R}$ 上，由 $v_t\le F'(t)/t$ 得
$v_{U_R}\le\sqrt{\eta_R}$，因而

$$
V_0(2U_R)\le\sqrt{\eta_R},\qquad
\mathsf I_0([0,2U_R])\ge1-\sqrt{\eta_R}-e_R.
\tag{IP29}
$$

IP16–IP17 还给单条路径到时刻 $2U_R$ 的原子非线性预算在
$L^1$ 中趋一。它使用稀疏独立 pins：最大占据概率至多
$2U_R\|w\|_\infty=2H_R\sqrt{\eta_R}\to0$。
不过 $2U_R$ 仍可增长；没有从这个结论推出固定时间下界。

## 7. 带记录与三个位置的正测度

保留揭示 pin 的位置 $k$ 与两个被观测源 $i,j$，定义

$$
\mathsf I_R(dt,A,i,j,k)=dt\,Q_t^0(A)\,
 \frac{w_iw_jw_k[-\kappa_{3,\mu_A}(\sigma_i,\sigma_j,\sigma_k)]}
      {1+m_k^A}.
\tag{IP30}
$$

这是正测度，总质量为 $n_R^0\to1$。它可以等价地由独立出生
路径上的原子响应取期望：在 $k$ 的首次到达时，对 $i,j$ 赋权
$w_iw_j[-\kappa_{3,\mu_{A_{\tau_k-}^0}}(\sigma_i,\sigma_j,\sigma_k)]/
(1+m_k^{A_{\tau_k-}^0})$。
原子表示中无需再乘 $w_k$，因为该因子已在出生强度里。

对每个 $i,j$，单 pin 协方差展开与 IP10 相同。积分后得到

$$
\nu_R(i,j)=w_iw_jG(i,j)
=\sum_{A,k}\int\mathsf I_R(dt,A,i,j,k)
  +\mathsf A_R^0(i,j),\qquad \mathsf A_R^0(i,j)\ge0,
\quad\sum_{i,j}\mathsf A_R^0(i,j)=a_R^0.
\tag{IP31}
$$

因此这两个原源标记的边缘以 $O_f(\eta_R)$ 总变差误差恢复实际
两点源法则。第三位置是新揭示的 pin，分母使三个位置不再完全对称。
由于 $1\le1+m_i^A\le2$，其他任意双位置边缘仍被 $2\nu_R$ 支配。
这些界可以支付位置删减；不能凭它们断言整个三点分布的 TV 比较。

## 8. 普通记录 TV 现在能支付哪些响应观测

IP24 的统一上界提供此前 PP25 单独没有提供的响应偏置控制。
令 $\mathsf N_R$ 为 RR/NM 中带记录 $A$ 的真实纯响应测度，
令 $\mathsf J_R^0$ 把其中 $\pi_t(A)$ 换为 $Q_t^0(A)$，保留
未除以 $1+m_k^A$ 的相同第三累积量核。对固定或增长的 $T$，

$$
\begin{aligned}
\|\mathsf N_R-\mathsf J_R^0\|_{\mathrm{var},[0,T]}
&\le8\int_0^T d_{\rm TV}(\pi_t,Q_t^0)dt\\
&\le C\left(T^{5/2}\sqrt{M_R}+T^2\sqrt{\mathfrak b_R}\right),
\qquad
\mathfrak b_R=\sum_{ij}w_iw_jG(i,j)^2.
\end{aligned}
\tag{IP32}
$$

第一步把密度绝对差对三个标记求和，得到 $K_A\le4$；第二步
使用 PP20 的已证明记录 KL/TV 界。由此保留**时间、全部 pin 集合、
三个源位置**的响应比较有明确支付，足够条件是
$T_R^5M_R+T_R^4\mathfrak b_R\to0$。
粗略可取 $T_R=o(R^{1/10})$；每个固定 $T$ 的误差为
$O_{f,T}(R^{-1/4})$。

这里 $\mathsf J_R^0$ 与 IP30 不同。IP32 仍不允许把完整响应时间轴
直接换成无分母的独立核；全时间可用的是 IP15、IP28、IP30。
IP18 的任意记录中心尾是这一步新增的实际支付，不能仅引普通
记录的一个 $o(1)$ TV 数值就略去响应权重。

## 9. 整个 iid 位置历史几乎不受响应选取的偏置

IP16 还给一个与真实记录 RR 不同的、没有形成概率重加权的
有限计数入口。令 $I_1,I_2,\ldots$ 为独立同分布位置，
$\varrho_R(i)=w_i/W$，并令 $A_n=\{I_1,\ldots,I_n\}$。
另取独立的 rate-$W$ Poisson 到达时刻 $S_1,S_2,\ldots$。
把第 $n$ 次到达赋给位置 $I_n$，所得首次访问过程恰为 IP5。
重复访问的 IP10 增量为零。

定义第 $n+1$ 次到达的非线性权重

$$
h_{n+1}=\frac{k_{I_{n+1}}^{A_n}}{1+m_{I_{n+1}}^{A_n}},\qquad
\mathcal S_R=\sum_{n\ge0}h_{n+1}
 =1-\sum_{n\ge0}\delta_{I_{n+1}}(A_n)^2\in[0,1].
\tag{IP33}
$$

权重只依赖位置列表，不依赖等待时间。全部有限源位置最终都被
访问，因此 IP33 在每条几乎处处的无限列表上由有限个非零项组成。
并且 $\mathbb E\mathcal S_R=n_R^0\ge1-e_R$。

用 $h_{n+1}/n_R^0$ 对普通 iid 列表及一个所选序号 $n+1$ 赋予联合
权重，再加入原独立等待时间。这得到一个概率律，记为
$\mathbb P_R^{\rm ind}$。其整个位置列表的边缘为
$\mathcal S_R/n_R^0$ 乘原 iid 律，故

$$
\boxed{
d_{\rm TV}\!\left(
\mathcal L_{\mathbb P_R^{\rm ind}}(I_1,I_2,\ldots),
\varrho_R^{\otimes\mathbb N}\right)
\le1-\mathbb E\mathcal S_R=a_R^0\le e_R.
}
\tag{IP34}
$$

理由是以概率 $\mathcal S_R$ 接受普通列表的拒绝耦合；其接受率
至少 $1-e_R$。响应选取所造成的偏置在**完整 iid 位置历史**上
也已经支付。所选序号的条件分布仍依赖整条列表的真实 Ising
非线性响应，不能把这个序号独立化。

### 精确 Gamma 时钟与显式正计数系数

在该联合律中，令 $N_0$ 为所选到达之前的总访问次数，所选时间
为 $T_0=S_{N_0+1}$。给定完整位置列表与所选序号，等待时间未受
任何权重影响，所以精确地有

$$
\boxed{
\mathcal L(T_0\mid I_1,I_2,\ldots,N_0=n)
=\operatorname{Gamma}(n+1,W),
\qquad
\mathbb P_R^{\rm ind}(N_0=n)
=\frac{\mathbb E_{\varrho_R^{\otimes n}}\mathcal K_0(A_n)}
       {W n_R^0}.
}
\tag{IP35}
$$

第二式使用
$\mathbb E[h_{n+1}\mid A_n]=\mathcal K_0(A_n)/W$。
把 Gamma 密度和 iid 前缀的 Poisson 混合写出，可直接核对
$T_0$ 的边缘正是 IP27 的 $\widehat{\mathsf I}_0$。
若再按 IP30 的正核选择两个观测源，时钟条件律不变。

这里没有 $2^n\mu(\sigma_{A_n}=+)$ 因子，分母
$1+m_{I_{n+1}}^{A_n}$ 始终在真实单 pin 非线性权重中。
这与 [response-count.md](response-count.md) 中原 $\pi_t$ 响应的
校准 Gamma 核不同：后者保留了原记录选择，其 rate 为
$W+F'(\tau_n)$，不能用 IP35 替换。

由 IP24，新的响应计数具有逐点、全范围的密度界

$$
\mathbb P_R^{\rm ind}(N_0=n)\le\frac4{W n_R^0},\qquad
\mathbb P_R^{\rm ind}(N_0\in J)
\le\frac{4|J|}{W n_R^0}
\quad(J\subset\mathbb Z_{\ge0}\text{ 有限}).
\tag{IP36}
$$

因此任意大小为 $o(W)$ 的计数集合，不必是连续区间，也只占
$o(1)$ 的独立非线性响应质量。这个逐点界不自动转给 RR 的
另一种响应计数边缘。

### 一个明确的有限 iid 前缀已经承载几乎全部预算

令

$$
L_R=\left\lceil4W_R^2\sqrt{\eta_R}\right\rceil.
\tag{IP37}
$$

到确定性时间 $2U_R=2W_R\sqrt{\eta_R}$ 的 Poisson 总次数
均值为 $2W_R^2\sqrt{\eta_R}$。独立列表中条件方差随前缀长度
非增，故 Poisson 上尾和 IP29 给

$$
\mathbb E_{\varrho_R^{\otimes L_R}}v_{A_{L_R}}
\le\sqrt{\eta_R}+
      e^{-cW_R^2\sqrt{\eta_R}}.
\tag{IP38}
$$

结合 IP17，得到普通 iid 历史上的有限和

$$
\boxed{
\mathbb E\sum_{n=0}^{L_R-1}h_{n+1}
\ge1-\sqrt{\eta_R}-e_R-e^{-cW_R^2\sqrt{\eta_R}}
\longrightarrow1.
}
\tag{IP39}
$$

左侧随机和在 $[0,1]$，所以它也在 $L^1$ 与概率中趋一。
$W_R^2\sqrt{\eta_R}\to\infty$ 可由已证
$B_RW_R^2\ge3/(8\eta_R^2)$、$B_R\le2$ 得到；
$L_R=o(W_R^2)$。因此这里是明确有限、原源 iid 的集体试验，
不是要先完成可能极长的全部源位置覆盖后才获得质量。

最终的下界任务可直接在这个普通 iid 试验中表述：把 IP39 的
$L_R$ 改进到某个固定倍数 $\lceil CW_R\rceil$，并只要求保留
固定正质量。若原 iid 前缀在此长度已有固定方差损失，固定时间
Poisson 数的集中及 IP26 会把它传回实际磁场；回归误差至多 $e_R$。
反过来，实际固定时间捕获经 IP26 和同样的 Poisson 集中，在放大
至固定倍数的 $W_R$ 次 iid 访问后也能保留。这里明确移除了形成
概率权重的额外障碍，但没有证明所需 $O(W_R)$ 前缀下界。

## 10. 与并发原电流结果合并：几乎无直接拦截的强补集反馈

提交前完整读取 session-4 在
`97a289a29b8558ba4271c1944680026f6a962950` 发布的
[pin-component-feedback.md](https://github.com/TheorySwampland/ising-model-cache/blob/97a289a29b8558ba4271c1944680026f6a962950/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/pin-component-feedback.md)。
下面明确采用其 PF6–PF18 的精确分解与自由耗尽次序；这些不是
本稿新建立的电流恒等式。新后果来自 IP38 的完整增长前缀方差抑制。

先固定源尺度 $R$，在有限自由外盒 $H$ 中用同一原 $w_i$，记
$v_H=\mu_HX_R^2$。按 $w_xw_yG_H(x,y)/v_H$ 选择原源对，抽
一条有源电流及一条无源电流，令 $C$ 为它们并图的**完整 marked
分量**。这不是本单元 NS/NE 的单电流 native 奇边分量。
记其法则为 $\mathbb Q_{H,w}$。对与该实验独立的任意 pin 集合 $A$，
在 $C\cap A=\varnothing$ 时定义

$$
R_H(C,A)=\frac{\mu_{H\setminus C}(\sigma_A=+)}
                    {\mu_H(\sigma_A=+)}\in(0,1].
\tag{IP40}
$$

分子是实际诱导自由补集的共同取正概率。采用的 PF8、PF12 为

$$
\operatorname{Var}_{\mu_{H,A}}X_R
=v_H E_{\mathbb Q_{H,w}}
       [\mathbf1_{\{C\cap A=\varnothing\}}R_H(C,A)^2],\qquad
\mathbb Q_{H,w}(i\in C)=\frac{(c_i^H)^2}{v_H},
\tag{IP41}
$$

其中 $c_i^H=\mu_H(X_R\sigma_i)\le c_i$。重复物理标记仍保留。
由此得到的直接拦截上界对任意 pin 法则适用：

$$
\Pr(C\cap A\ne\varnothing)
\le\sum_i\Pr(i\in A)\frac{(c_i^H)^2}{v_H}.
\tag{IP42}
$$

取普通 iid 前缀 $A_{L_R}$，其中 $L_R$ 由 IP37 给出。
其单点占据概率至多 $L_Rw_i/W_R$。因为
$\sum_iw_ic_i^H=v_H$，IP42 给

$$
\Pr(C\cap A_{L_R}\ne\varnothing)
\le (L_R/W_R)M_R\le C_f\sqrt{\eta_R}
\tag{IP43}
$$

对充分大 $R$ 成立，统一于自由外盒。
这里吸收了取整项 $M_R/W_R$；PE12 和 $B_R\le2$ 保证
$W_R\eta_R\ge c_f$。

另一方面，IP41 对 iid 前缀平均后，先在固定 $R$ 耗尽 $H$。
$v_H\to1$，有限 pin 条件矩收敛，故 IP38 给

$$
\limsup_{H\uparrow\mathbb Z^3}
E[\mathbf1_{\{C\cap A_{L_R}=\varnothing\}}
                    R_H(C,A_{L_R})^2]
\le\sqrt{\eta_R}+e^{-cW_R^2\sqrt{\eta_R}}.
\tag{IP44}
$$

取阈值 $\eta_R^{1/8}$，Markov 不等式与 IP43 证明

$$
\boxed{
\liminf_{H\uparrow\mathbb Z^3}
\Pr\!\left(
C\cap A_{L_R}=\varnothing,\quad
\frac{\mu_{H\setminus C}(\sigma_{A_{L_R}}=+)}
     {\mu_H(\sigma_{A_{L_R}}=+)}\le\eta_R^{1/8}
\right)
\ge1-C_f\eta_R^{1/4}\longrightarrow1.
}
\tag{IP45}
$$

指数尾在这一步可被 $C_f\eta_R^{1/2}$ 吸收，仍只用
$W_R\eta_R\ge c_f$ 与 $W_R\to\infty$。
亦可用确定性时间 $2U_R$ 的独立集合直接得到同样结论。

所以在普通原源 iid 位置输入上，几乎全部原 marked 分量都避开
所有 pins，同时其真正自由补集会把 pins 的联合取正概率压低一个
趋零因子。对应的对数概率差至少为
$\tfrac18\log(1/\eta_R)$，以概率趋一成立。
这提供了一个实际原电流的强集体反馈结论；它来自已经支付的增长
前缀，不是固定时间的反馈下界。

全文按“固定源、自由外盒耗尽、再令源尺度增长”的次序陈述 IP44–IP45。
没有假设无限体积完整 sourced-plus-vacuum 分量的有限性或唯一
分布极限，也没有把它与单条 native 奇边分量混同。
PF 的精确分解与本稿全时间独立预算在此交汇：直接拦截代价为
$o(1)$，缺口转到如何在 $O(W_R)$ 个 iid 访问内已有固定补集反馈。

## 11. 尚缺的集体下界

独立 pin 位置已能在一个共同路径上实现几乎完整的非线性方差损失。
回归、记录偏置、单次大跳跃和生长时间窗之外的尾部有上述明确控制。
最直接的剩余任务是证明：这些同一原 Ising 条件核，在某个固定
时间 $T$ 前积累固定正的 IP16 非线性质量。

IP28 说明这会传回原磁场响应，并通过既有 NM34–NM36 给正 Binder
幅度；它没有提供这个下界。没有把独立的位置误称为独立的条件
Ising 簇，也没有用 pin 的空间覆盖代替方差下降机制。
原始固定纯幂、全序列、OS 与 Möbius 命题仍未解决。

## 来源与失败边界

- [R1] [pin-evolution.md](pin-evolution.md)、
  [pin-selection.md](pin-selection.md)：精确 $\pi_t$、单 pin
  展开、$MW\le A_f$、临界磁化连续性及真实记录的全时间选择预算。
- [R2] [pin-poissonization.md](pin-poissonization.md)：PP3 的
  独立记录、PP20–PP23 的全记录熵窗口。其上一批已给紧时间条件
  分布流；本稿增加完整时间的独立路径非线性预算与其误差。
- [R3] [nonlinear-response-measure.md](nonlinear-response-measure.md)、
  [response-record.md](response-record.md)：原真实响应的标记定义
  与正双源边缘；IP30 的独立记录及揭示分母须与它们区分。
- [R4] session-4 的 `pin-component-feedback.md`，本稿第 10 节
  链接的固定提交，blob `0aef095dc8ff875ab2e77bc10085250ece094987`：
  完整读取 PF6–PF18 及其证明，采用真正的原 sourced-plus-vacuum
  完整分量、pin 似然平方因子与外盒耗尽处方。其 Phase 1 GG7–GG8
  归属保留。IP43–IP45 是与本批增长 iid 前缀预算合并后的后果。
- [P1] J. Ding, J. Song, R. Sun, *A New Correlation Inequality for
  Ising Models with External Fields*,
  [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3)，
  Corollary 1.3，式 (1.4)，及硬边界处方。读取一手论文后仅采用
  逐项协方差的任意实场上界；没有把它误作 signed Loewner 顺序。

曾尝试用 PP 的普通记录 TV 在整个增长响应窗内直接删除选择权重；
现有 KL 上界不能支付该步骤。本稿改为独立生成元的精确正预算，
因此保留分母和二倍时间比较。DSS 的统一中心尾虽给 IP32，仍不能
证明所需增长响应窗满足其更强的时间积分条件。
没有为不影响这些解析推导的有限图例子另作计算。
