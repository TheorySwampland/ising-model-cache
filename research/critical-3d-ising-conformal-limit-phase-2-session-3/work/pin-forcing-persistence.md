# 原 iid pin 的纯非线性预算支配补集反馈

日期：2026-10-29（UTC）。第八批起点：
main@32083393201365103a4f30769edec0cf21c25e83；完整重读本单元
ENTRY.md。本文为作者探索性推导，不构成独立复核或文献首创声明。
其他 unit 仅只读使用。

## 结果与范围

本稿把原 sourced-plus-vacuum 完整分量的补集 pin 反馈，接到
普通 iid 历史的实际纯非线性跳跃上。关键是一个逐背景精确式：
残余分量在下一 pin 位置的访问质量，等于条件协方差的平方，
再加一个非负的补集磁化差平方。因而沿任意确定 pin 顺序，
全部逐次回归损失都能由原分量的第一次直接命中支付。
终点的补集反馈遂成为累计纯非线性预算的逐路径下界。

与本批 [relative-pin-transport.md][RP] 和
[mixed-current-budget.md][MC] 合并，得到原固定光滑源族中

$$
\mathscr I_R(\lceil W_R\rceil)\ge B_R/128
$$

对充分大 $R$ 成立。这里 $\mathscr I_R$ 是普通原源 iid 位置
列表的累计纯非线性损失，$B_R=-\kappa_4(X_R)$ 是同一方差一源的
原 Binder 亏损。没有从总损失中减去可能大于 $B_R$ 的绝对回归
误差。相应的普通独立 Poisson pin 时间一也有纯非线性下界
$B_R/32$。

另一条独立的前向估计来自零场 fixed-pair 四阶矩阵的 Schur
下界。在前两槽使用 $X-m_A\sigma_g$，可准确消去全局均值项并
支付原生成元中的平方回归阻尼，得到没有加性 $M_R^2$ 项的
响应率衰减界。这个补偿矩阵的正性不声称保留原 $B_R$。

以上是相对于原 Binder 质量的固定时间捕获。$B_R$ 仍可能趋零；
固定正幅度、纯幂归一化及完整共形极限命题仍未证明。

## 1. 原完整分量与任意非负场的协方差公式

先固定有限零场自由铁磁 Ising 图 $H$，所有耦合有限且非负。
取非负有限源，不在有限外盒中重新归一化：

$$
X=\sum_{i\in S}w_i\sigma_i,\qquad
v=\mu_HX^2>0,\qquad
W=\sum_iw_i,\qquad c_i=\mu_H(X\sigma_i),\qquad
M=\max_{i\in S}c_i.
\tag{FP1}
$$

零权坐标从 $S$ 省略。令 $G_H(x,y)=\mu_H(\sigma_x\sigma_y)$。
按照

$$
p_H(x,y)=\frac{w_xw_yG_H(x,y)}v
\tag{FP2}
$$

选有序源对，再抽原独立电流，边界分别为 $x\triangle y$ 和
$\varnothing$。保留并图中含第一个标记的完整物理分量 $C$，
记整个 marked 实验的法则为 $\mathbb Q$，并记 $D=H\setminus C$。
重复源对也保留标记及其完整分量；所有未用外部电流均按原权重
求和。这不是单电流的 native 奇边分量。

对任意非负场向量 $\mathbf h$，设 $\mu_{H,\mathbf h}$ 为原
模型的磁场倾斜。Phase 1 [GG7–GG8][GG] 的 switching 与完整
分量因子分解，逐项适用于非均匀 ghost 耦合，给出

$$
\boxed{
\operatorname{Var}_{\mu_{H,\mathbf h}}X
 =v\,E_{\mathbb Q}
 \left[
 \left(
 \frac{\mu_D\exp(\sum_{j\in D}h_j\sigma_j)}
      {\mu_H\exp(\sum_{j\in H}h_j\sigma_j)}
 \right)^2
 \right].
}
\tag{FP3}
$$

这里始终是原零场 $\mathbb Q$。证明可直接从 augmented
zero-field 图的
$\operatorname{Cov}_{\mathbf h}(\sigma_x,\sigma_y)
 =G_{\mathbf h}(x,y)
 P_{\mathbf h}^{x\triangle y,\varnothing}(x\not\leftrightarrow g)$
开始：在标记分量避开 ghost 的事件上，分量内部所有 ghost
计数及其两色 crossing 计数均为零；其内部活动仍是零场活动。
完整外部保留限制到 $D$ 的全部外场，所以贡献两个外部配分
函数之积。除以全图两个配分函数，再按 FP2 收缩，正好得到
FP3。重复 $x=y$ 的 switching 式是
$1-(\mu_{\mathbf h}\sigma_x)^2
 =P_{\mathbf h}^{\varnothing,\varnothing}(x\not\leftrightarrow g)$，
故没有删去对角项。此证明只用非负 ghost 耦合。

对正 pin 集 $A$ 写
$a_G(A)=\mu_G(\sigma_A=+)$、
$\mu_{H,A}=\mu_H(\cdot\mid\sigma_A=+)$。在 $A\cap C=\varnothing$
时定义

$$
R_A(C)=\frac{a_D(A)}{a_H(A)}\in(0,1],\qquad
\Lambda_A(dC)
 =v\,\mathbf1_{\{A\cap C=\varnothing\}}R_A(C)^2\mathbb Q(dC).
\tag{FP4}
$$

$R_A\le1$ 由 GKS 和自由诱导补集约定得到：共同取正概率是偶
自旋积的非负和，恢复删去的铁磁耦合会增加各项。硬 pin 极限
取 $\mathbf h=s\mathbf1_A$、$s\to\infty$。若 $C$ 命中 $A$，
分子缺少对应的 $e^s$ 因子，极限为零；否则保留 $R_A^2$。
因此继承 [PF6–PF10][PF] 的精确式

$$
\begin{gathered}
v_A:=\operatorname{Var}_{\mu_{H,A}}X=\Lambda_A(1),\\
\mathfrak D(A):=v\,\mathbb Q(C\cap A\ne\varnothing),\qquad
\Phi(A):=v\,E_{\mathbb Q}
  [\mathbf1_{\{C\cap A=\varnothing\}}(1-R_A(C)^2)],\\
\boxed{\qquad v-v_A=\mathfrak D(A)+\Phi(A).\qquad}
\end{gathered}
\tag{FP5}
$$

FP4 的存活权重也已在新发布的 session-4
[current-survival-clock.md][CS]，CS3–CS9，被用来构造独立指数
阈值下的原分量停止实验。本稿不把这个核、协方差分解或其存活
解释列为新结果。下面新增的是该残余 measure 的单点二次系数
恒等式，以及其对逐次回归损失的精确支付。

## 2. 软单点场给出残余访问质量的正分解

固定背景 $A$ 和下一位置 $i$。记

$$
\begin{gathered}
m_A=\mu_{H,A}X,\quad m_i=\mu_{H,A}\sigma_i,\quad r_i=1+m_i,\\
d_i=\operatorname{Cov}_{\mu_{H,A}}(X,\sigma_i),\qquad
k_i=-\kappa_{3,\mu_{H,A}}(X,X,\sigma_i),\\
\delta_i=\frac{d_i}{r_i}
       =m_{A+i}-m_A,\qquad
\zeta_i=\frac{k_i}{r_i},\qquad
v_A-v_{A+i}=\zeta_i+\delta_i^2.
\end{gathered}
\tag{FP6}
$$

普通非负场 GHS 及硬 pin 极限给 $\zeta_i\ge0$。
下面先写 $i\notin A$；重复访问时所有增量为零，同一公式仍成立。

在 $\mu_{H,A}$ 上增加软场 $h\sigma_i$，令 $z=\tanh h$。
精确二元倾斜给

$$
\boxed{
v_{A,h}
=v_A-\frac{k_i z}{1+m_i z}
       -\frac{d_i^2z^2}{(1+m_i z)^2}.
}
\tag{FP7}
$$

例如倾斜均值为 $m_A+d_i z/(1+m_i z)$，而
$\operatorname{Cov}_A(X^2,\sigma_i)=-k_i+2m_A d_i$；
展开二阶原矩减均值平方即得 FP7，不作小场误差估计。

对 $C$ 在 $\Lambda_A$ 的支撑上，设

$$
\widetilde m_i(C)
 =\mu_{D,A}\sigma_i\quad(i\in D),\qquad
Y_i(C)=\mathbf1_{\{i\in D\}}\widetilde m_i(C).
$$

将 FP3 用于 $s\mathbf1_A+h\mathbf1_{\{i\}}$，先取
$s\to\infty$，得到另一精确表示：

$$
\begin{aligned}
v_{A,h}
&=\frac{\Lambda_A(i\in C)
  +\displaystyle\int_{\{i\in D\}}
       (\cosh h+\widetilde m_i(C)\sinh h)^2\,d\Lambda_A}
       {(\cosh h+m_i\sinh h)^2}\\
&=\frac{v_A+2z\int Y_i\,d\Lambda_A
  +z^2\{\int Y_i^2\,d\Lambda_A-\Lambda_A(i\in C)\}}
       {(1+m_i z)^2}.
\end{aligned}
\tag{FP8}
$$

尤其，$i\in C$ 时外部没有该场，其分子因子为一。除以
$\cosh^2h$ 后产生的是 $1-z^2$；这正是 FP8 中
$-\Lambda_A(i\in C)$ 的来源。不能把被删位置也赋予一个外部
$\cosh h$ 因子。

比较 FP7–FP8 的一次和二次系数：

$$
\begin{aligned}
2\int Y_i\,d\Lambda_A&=2m_i v_A-k_i,\\
\int Y_i^2\,d\Lambda_A-\Lambda_A(i\in C)
 &=m_i^2v_A-m_i k_i-d_i^2.
\end{aligned}
\tag{FP9}
$$

有限图上两式在 $h\ge0$ 的区间相等，且都在零附近解析，所以
比较系数合法。相减后得到核心正恒等式

$$
\boxed{
\begin{gathered}
\Lambda_A(i\in C)
 =d_i^2+\mathcal V_i(A),\\
\mathcal V_i(A):=
   \int\bigl(Y_i(C)-m_i\bigr)^2\,\Lambda_A(dC)\ge0,\\
\Lambda_A(i\in C)\ge d_i^2\ge\delta_i^2.
\end{gathered}}
\tag{FP10}
$$

这里 $\Lambda_A$ 总质量为 $v_A$，故 $\mathcal V_i$ 是明确的
非负二次积分，不把它误称为一个已归一化概率下的方差。
若 $i\in A$，$\Lambda_A$ 只支撑 $i\in D$、
$\widetilde m_i=m_i=1$，FP10 两边均为零。
空背景下 $Y_i=m_i=0$，它还原原 visit 恒等式
$v\mathbb Q(i\in C)=c_i^2$。

## 3. 第一次命中支付所有回归，留下真正的非线性反馈

取任意确定有限列表 $\mathbf i=(i_1,\ldots,i_N)$，
$A_j=\{i_1,\ldots,i_j\}$。对原完整分量定义互不相交的事件

$$
E_j=\{C\cap A_j=\varnothing,\ i_{j+1}\in C\},
\qquad 0\le j<N,\qquad
\sum_{j<N}\mathbf1_{E_j}
 =\mathbf1_{\{C\cap A_N\ne\varnothing\}}.
\tag{FP11}
$$

所以 FP10 与 $R_{A_j}\le1$ 给逐列表的支付

$$
\boxed{
\sum_{j<N}\delta_{i_{j+1}}(A_j)^2
\le\sum_{j<N}\Lambda_{A_j}(i_{j+1}\in C)
=vE_{\mathbb Q}\sum_{j<N}\mathbf1_{E_j}R_{A_j}^2
\le\mathfrak D(A_N).
}
\tag{FP12}
$$

原 current 只在这里对每条给定列表取期望；它的 law 从未随
访问时间换成一个独立重抽的 law。每个原分量只能付一次首次
命中，所以没有按 pin 数相加的损失。

更精确地，令
$\mathscr N(\mathbf i)=\sum_{j<N}\zeta_{i_{j+1}}(A_j)$。
FP5、FP6 的望远镜求和和 FP10 得到全正差额分解

$$
\boxed{
\begin{aligned}
\mathscr N(\mathbf i)-\Phi(A_N)
={}&vE_{\mathbb Q}\sum_{j<N}
       \mathbf1_{E_j}(1-R_{A_j}^2)\\
 &+\sum_{j<N}
   \left[
     \left(1-\frac1{r_{i_{j+1}}(A_j)^2}\right)
        d_{i_{j+1}}(A_j)^2
     +\mathcal V_{i_{j+1}}(A_j)
   \right]\ge0.
\end{aligned}}
\tag{FP13}
$$

第一项是分量被首次命中时，之前已产生的补集反馈；第二行
保留实际单 pin 分母及残余磁化差平方。因此主桥是

$$
\boxed{
\sum_{j=0}^{N-1}
\frac{-\kappa_{3,\mu_{H,A_j}}(X,X,\sigma_{i_{j+1}})}
     {1+\mu_{H,A_j}\sigma_{i_{j+1}}}
\ \ge\
vE_{\mathbb Q}
 [\mathbf1_{\{C\cap A_N=\varnothing\}}(1-R_{A_N}^2)].
}
\tag{FP14}
$$

左侧依赖 pin 顺序；右侧只依赖最终集合。这是任意顺序的有限
图不等式，不要求 iid、Poisson、稀疏 pins 或小 Binder 亏损。

也可把桥写成每一步的前向不等式。令
$K_0(A)=\sum_iw_i\zeta_i(A)$，
$\mathcal G_0g(A)=\sum_iw_i[g(A+i)-g(A)]$，则

$$
\boxed{
\begin{aligned}
\zeta_i(A)-[\Phi(A+i)-\Phi(A)]
 &=v\mathbb Q(C\cap A=\varnothing,\ i\in C)-\delta_i(A)^2
 \ge0,\\
\mathcal G_0\Phi(A)&\le K_0(A).
\end{aligned}}
\tag{FP15}
$$

这里不假设 $\Phi$ 随集合增加；新增 pin 可以直接命中分量。
FP15 的非负补偿正好支付这种情形。

### 与已有存活停止实验的关系

[CS3–CS12][CS] 已将总协方差下降实现为
$Z_C(A)=\mathbf1_{\{C\cap A=\varnothing\}}R_A^2$ 的停止质量，
再按每个三源协方差的非线性比例作 thinning。FP10 另外给一个
标量实现：在背景 $A$ 到达 $i$ 时，从直接命中的残余停止质量
$\Lambda_A(i\in C)$ 中，仅拒绝比例
$\delta_i^2/\Lambda_A(i\in C)\le1$；其他非命中停止质量全部保留。
拒绝总量恰为回归 $\delta_i^2$，保留总量恰为 $\zeta_i$。
零分母时两者均零。

这是 $X$ 已完全收缩后的正 current lift。它保留原分量但不
声称其标记对边缘仍等于 CS10 的逐 $x,y$ 三阶张量。
本稿主下界只需要 FP12–FP14 的标量精确支付，不利用这种未证的
更强标记边缘结论，也不把 CS 的绝对 $o(1)$ thinning 误差当作
相对于 $B_R$ 的误差。

## 4. 普通 iid 与 Poisson 前缀，以及固定源耗尽

现在让列表普通 iid，位置 law 始终为 $w_i/W$；它独立于原
current 实验。重复访问仍保留在列表中，其跳跃为零。记

$$
\begin{aligned}
\mathscr I_H(N)
 &:=E_{\rm iid}\sum_{j<N}\zeta_{I_{j+1}}(A_j)
   =\frac1W\sum_{j<N}E_{\rm iid}K_0(A_j),\\
\mathscr I_H^0(t)
 &:=E\sum_{j:\,S_j\le t}\zeta_{I_j}(A_{j-1})
   =\int_0^t E_{Q_s^0}K_0(A)\,ds.
\end{aligned}
\tag{FP16}
$$

$S_j$ 是独立速率 $W$ 的 Poisson 到达时间，$Q_s^0$ 的集合边缘
为 $\bigotimes_i\operatorname{Bernoulli}(1-e^{-sw_i})$。
FP14 分别平均给

$$
\boxed{
\begin{aligned}
\mathscr I_H(N)&\ge
 vE_{\mathbb Q\otimes{\rm iid},N}
 [\mathbf1_{\{C\cap A_N=\varnothing\}}(1-R_{A_N}^2)],\\
\mathscr I_H^0(t)&\ge
 vE_{\mathbb Q\otimes Q_t^0}
 [\mathbf1_{\{C\cap A=\varnothing\}}(1-R_A^2)].
\end{aligned}}
\tag{FP17}
$$

这是普通输入上的精确比较，没有移除真实场记录 law 的权重，
也没有把独立 pin 与独立条件 Ising 簇混同。

对原无穷体积自由态，先固定源尺度 $R$，保持其原无限态系数，
耗尽包含有限源支撑的自由外盒 $H$。此时 $v_H\to1$，所有有限
pin 条件矩均收敛。确定 $N$ 时只有有限种 pin 列表；
Poisson 情形可先限制访问数，再用每条历史的累计纯非线性量
至多 $v_H\le1$ 与同一个 Poisson 尾控制通过极限。于是
$\mathscr I_H(N)\to\mathscr I_R(N)$、
$\mathscr I_H^0(t)\to\mathscr I_R^0(t)$。

右侧的完整分量函数只需保留外盒 $\liminf$；不要求构造一个
几乎处处有限的无限体积完整分量。每个有限外盒都有 FP17，
因此有限 spin 侧的极限至少是右侧任何相应的 $\liminf$。

## 5. 固定归一化时间捕获原 Binder 质量的固定比例

取规定的临界三维最近邻自由态，以及固定非零非负紧支光滑 $f$：

$$
\begin{gathered}
X_R=\sum_iw_{R,i}\sigma_i,\qquad
w_{R,i}=\frac{f(i/R)}
 {\sqrt{\mu(\sum_jf(j/R)\sigma_j)^2}},\qquad \mu X_R^2=1,\\
W_R=\sum_iw_{R,i},\qquad
B_R=-\kappa_{4,\mu}(X_R),\qquad
M_R=\max_{i\in S_R}\mu(X_R\sigma_i),\\
M_R\to0,\qquad 1\le M_RW_R\le A_f,\qquad
\eta_R=m_c(W_R\|w_R\|_\infty)\to0,\qquad
B_RW_R^2\eta_R^2\ge3/8.
\end{gathered}
\tag{FP18}
$$

最后一行继承 [PE12][PE]，尤其
$M_R^2/B_R\to0$。它不提供 $B_R$ 的固定正下界。

本批 companion [RP29][RP] 已对 FP17 的**同一个**原分量
反馈证明

$$
\begin{aligned}
\liminf_{R\to\infty}\liminf_{H\uparrow\mathbb Z^3}
\frac{v_H\mathcal F_{{\rm iid},H,R}(\lceil W_R\rceil)}{B_R}
 &\ge \gamma_{\rm iid}
 :=\frac{1-1/(4\sqrt6)}{64}>\frac1{128},\\
\liminf_{R\to\infty}\liminf_{H\uparrow\mathbb Z^3}
\frac{v_H\mathcal F_{{\rm P},H,R}(1)}{B_R}
 &\ge \gamma_{\rm P}
 :=\frac{1-1/\sqrt6}{16}>\frac1{32}.
\end{aligned}
\tag{FP19}
$$

这里 $\mathcal F$ 是去掉方差因子 $v_H$ 的 FP17 右侧。
RP 的证明先固定真实补集 $D$，利用共同取正概率比的单调性和
精确记录一阶矩，把软 interaction pressure 的正响应送到
普通 pin 记录；[MC3–MC4、MC13–MC15][MC] 支付
$E_{\mathbb Q}[\delta_C s_C]\le2M E_{\mathbb Q}\delta_C$，
所以直接命中的代价也相对于原亏损质量计算。
RP27 另用 FP18 支付 iid 的 Poisson 尾除以 $B_R$。
这些已在 companion 完整证明，本稿不把它们重新列为新输入
假设或用一个绝对 $O(M_R)$ 误差替代。

FP17 与上述固定源耗尽直接给主临界推论

$$
\boxed{
\begin{aligned}
\liminf_{R\to\infty}
\frac{\mathscr I_R(\lceil W_R\rceil)}{B_R}
 &\ge\frac{1-1/(4\sqrt6)}{64}>\frac1{128},\\
\liminf_{R\to\infty}
\frac{\mathscr I_R^0(1)}{B_R}
 &\ge\frac{1-1/\sqrt6}{16}>\frac1{32}.
\end{aligned}}
\tag{FP20}
$$

所以充分大 $R$ 的字面下界分别为 $B_R/128$ 和 $B_R/32$。
这改善 [PO1][PO] 的
$c_f\min\{B_R^{5/4},B_R^{5/2}/M_R^2\}$。
新的内容是纯非线性预算本身在固定原时间捕获 Binder 质量的
固定比例，而不是对总方差下降的事后绝对近似。

即使 $B_R\to0$，所有相对支付仍成立；这时 FP20 的右侧
仍随 $B_R$ 衰减。它没有把比例捕获升级成正幅度。

## 6. 补偿 ghost 四阶矩阵：无加性误差的响应率演化

本节是独立的前向结果；FP20 的证明不需要它。
继续使用任意有限原图及真实正 pin 背景 $A$。

### 6.1 fixed-pair PSD 与允许的 signed 槽位

采用已发表的 Phase 1
[fourth-cumulant-matrix-and-field-comparison.md][FM]，第 1、
2、6 节的有限图结论。其起点是一手
[Ding–Song–Sun, Corollary 1.3, (1.4)][DSS]：
任意实外场下
$\operatorname{Cov}_{\mathbf h}(\sigma_a,\sigma_b)\le G_0(a,b)$。
对任意 signed 向量 $\mathbf u$，该标量函数在
$\mathbf h=t\mathbf u$ 的 $t=0$ 取最大值。二阶微分因此给

$$
D^{ab}_{xy}:=-\kappa_{4,0}(\sigma_x,\sigma_y,\sigma_a,\sigma_b),
\qquad
\sum_{x,y}u_xu_yD^{ab}_{xy}\ge0.
\tag{FP21}
$$

即 fixed-pair 矩阵 $D^{ab}\succeq0$。这里允许 signed 的是
前两槽相同线性组合；后两槽保留固定自旋标记。
不是把任意逐项 covariance 比较当成矩阵 Loewner 比较。

记 $g=G_0(a,b)$，$s_a=\mu_0(Z\sigma_a)$、
$s_b=\mu_0(Z\sigma_b)$，其中 $Z$ 可是 signed 线性源。
由 $D^{ab}$ 的 $\{a,b\}$ 主块及其 Schur 补，[FM, (6.1)][FM]
给

$$
\begin{aligned}
-\kappa_{4,0}(Z,Z,\sigma_a,\sigma_b)
 &\ge\frac{2g}{1-g^2}(s_a^2+s_b^2-2g s_as_b)\\
 &\ge g(s_a^2+s_b^2).
\end{aligned}
\tag{FP22}
$$

第一行用于不同且 $0<g<1$ 的标记。第二行在重复标记时由
$-\kappa_4(Z,Z,\sigma_a,\sigma_a)=2s_a^2$ 直接成立；
不连通标记两边为零。后文只用第二行，硬耦合极限由连续性通过。

### 6.2 准确消去均值项并支付平方回归阻尼

在原图加入零场 ghost 自旋 $\sigma_g$，以耦合 $s$ 连接 $A$，
随后 $s\to\infty$。扩展图始终零场；条件 $\sigma_g=+$ 后为
原 $\mu_{H,A}$。补充记号

$$
\begin{gathered}
m=m_A,\quad C_{ij}=\operatorname{Cov}_A(\sigma_i,\sigma_j),\quad
H_{ij}=-\kappa_{3,A}(X,\sigma_i,\sigma_j),\\
q_{ij}=\kappa_{4,A}(X,X,\sigma_i,\sigma_j),\qquad
\mathsf D_{ij}=r_ir_j+C_{ij}=4\mu_A(\sigma_i=\sigma_j=+),\\
K_0=\sum_iw_i\zeta_i,\qquad
p_A=\sum_iw_i\frac{m_i}{r_i}\le m.
\end{gathered}
\tag{FP23}
$$

同样保留重复 $i=j$；此时 $\mathsf D_{ii}=2r_i$。
正场 FKG/GHS 给 $C_{ij},H_{ij},d_i,k_i\ge0$、
$d_i\le M$、$\mathsf D_{ij}\ge r_ir_j$。
不指定 $q_{ij}$ 的符号。

在零场 ghost 图中，仅在前两槽放 signed 变量
$Z_A=X-m\sigma_g$。令

$$
\boxed{
\Pi_{ij}
:=-\kappa_4^{\,g}(Z_A,Z_A,\sigma_i,\sigma_j)
=-q_{ij}+m_i k_j+m_j k_i.
}
\tag{FP24}
$$

为明确所有补偿，已有 PO16 给
$D^g(X,X;i,j)
 =-q_{ij}+2mH_{ij}+m_i k_j+m_j k_i+2m^2m_im_j$；
另外直接展开零场偶矩有
$D^g(X,\sigma_g;i,j)=H_{ij}+2mm_im_j$、
$D^g(\sigma_g,\sigma_g;i,j)=2m_im_j$。
代入 $D^g(X-m\sigma_g,X-m\sigma_g;i,j)$ 正好得到 FP24。
这是等式，未删掉任何 $m^4$ 项。

又有
$\mu_g(Z_A\sigma_i)=d_i$、
$\mu_g(\sigma_i\sigma_j)=C_{ij}+m_im_j$。
FP22 因而给

$$
\boxed{
\Pi_{ij}\ge(C_{ij}+m_im_j)(d_i^2+d_j^2)
            \ge C_{ij}(\delta_i^2+\delta_j^2).
}
\tag{FP25}
$$

允许的 signed 使用完全处在 FP21–FP22 的前两槽。这里没有
对 $Z_A$ 调用 CJN 耦合单调性，也没有宣称 $\Pi_{ij}$ 大于
原零场 $-\kappa_4(X,X,\sigma_i,\sigma_j)$。

定义两个逐背景非负量

$$
\begin{aligned}
\mathcal Q(A)
 &=\sum_{i,j}\frac{w_iw_j}{\mathsf D_{ij}}
     [\Pi_{ij}-C_{ij}(\delta_i^2+\delta_j^2)]\ge0,\\
\mathcal D(A)
 &=\sum_{i,j}\frac{w_iw_j}{\mathsf D_{ij}}
    [m_i k_j+m_j k_i+C_{ij}(\zeta_i+\zeta_j)
                     +H_{ij}(\delta_i+\delta_j)]\ge0.
\end{aligned}
\tag{FP26}
$$

将 FP24 代入 [SY18–SY20][SY] 的精确生成元式，并对 $i,j$
对称化，得到

$$
\boxed{\qquad \mathcal G_0K_0(A)=\mathcal Q(A)-\mathcal D(A).
\qquad}
\tag{FP27}
$$

这里平方回归项已由 FP25 放入非负的 $\mathcal Q$，
不用再留下 $2Ma_0$ 的加性扣除。

由 $\mathsf D_{ij}\ge r_ir_j$，两个 $m_i k_j$ 项各至多
$p_AK_0$。由 $\sum_jw_jC_{ij}=d_i\le M$，两个 $C\zeta$ 项
之和至多 $2MK_0$。最后用 $\delta_i\le M$、
$\mathsf D_{ij}\ge r_j$、
$\sum_iw_iH_{ij}=k_j$，两个 $H\delta$ 项之和至多
$2MK_0$。所以

$$
0\le\mathcal D(A)\le(2p_A+4M)K_0(A)\le(2m_A+4M)K_0(A),
\tag{FP28}
$$

$$
\boxed{
\mathcal G_0K_0(A)\ge-(2p_A+4M)K_0(A)
                    \ge-(2m_A+4M)K_0(A).
}
\tag{FP29}
$$

这对每个实际正 pin 背景成立，并无加性 $M^2$ 项。
它改进 PO12 的响应种子衰减界，但没有给 $\mathcal Q$ 一个
保留原 $B$ 的正下界。

### 6.3 普通 iid 中的固定时间种子保留

令 $k_n=E_{\rm iid}K_0(A_n)$。由于
$m_{A_n}\le nM$ 逐路径成立，FP29 给

$$
\boxed{
k_{n+1}\ge
\left(1-\frac{(2n+4)M}{W}\right)k_n.
}
\tag{FP30}
$$

特别地，对固定 $T<\infty$，在原临界族的
$0\le n\le N\le\lceil TW_R\rceil$ 范围，充分大 $R$ 时所有
乘子至少 $1/2$。用 $\log(1-x)\ge-2x$ 及 $M_RW_R\le A_f$，
可取仅依赖 $f,T$ 的 $c_{f,T}>0$，使
$k_N\ge c_{f,T}k_n$。例如
$c_{f,T}=\exp[-4A_f(T+1)^2]$ 对充分大尺度成立。

故 PO 的早期 $B_R^{5/4}$ 响应率种子能在任何固定归一化前缀
内保留固定比例；不会被一个比种子大的加性 $M_R^2$ 项吞掉。
FP20 已给更强的累计 $cB_R$ 下界。保留 FP27–FP30 的目的
是提供独立的实际生成元控制，供后续研究响应如何分布于这个
时间窗，而非再声明一个更弱的主下界。

## 7. 归属、已读范围与剩余问题

本稿的新增链条是 FP8–FP15：在继承的原完整分量核上，用一个
软单点场的精确二次系数得到回归的首次命中支付，并由此把
补集反馈送到实际累计纯非线性预算。固定时间的 $cB_R$ 结论
FP20 是与并发 RP、MC 的组合。FP24–FP30 则是另一条独立的
补偿矩阵和生成元演化结果。

来源及准确范围如下。

- [Phase 1 GG7–GG8][GG]，固定提交
  ad44e35149b82033b1705c47aabe30227b469c73，
  blob 9e5ec48820dd6140f3dfc435b22e4e8b6488d24b：
  原 finite-field sourced-plus-vacuum 完整分量及外部配分因子。
  本批完整读取第 1–2 节的分量与有限场证明，非均匀非负场的同一推导在
  FP3 写明。普通电流权重及 switching 采用
  [Aizenman–Duminil-Copin, §3.1–3.2][ADC]。
- [session-4 pin-component-feedback][PF]，固定提交
  97a289a29b8558ba4271c1944680026f6a962950，
  blob 0aef095dc8ff875ab2e77bc10085250ece094987：
  完整读取，其 PF6–PF18 的硬 pin 核、正拆分、原 visit
  identity 及固定源自由耗尽均按原归属采用。
- [session-4 current-survival-clock][CS]，新提交
  532eb5b89ce67638035da987d61f69cd41e5f202，
  blob 8d32d8d314515ac26b8c4caf9e81f93442ce05e5：
  本稿完成前完整读取。CS3–CS12 已给同一存活核、独立指数
  停止 lift 及逐三源非线性 thinning；这些不是本稿新构造。
  本稿不使用其全时钟、Wald 或分数矩结论来支付 Binder 相对
  误差。新增 FP10–FP15 把标量回归严格限制在原直接命中预算内。
- [RP][RP]，本批完整读取 RP1–RP29 及其证明：
  RP6、RP11 的真正跨图概率比，RP1 的单调记录夹逼，
  RP23、RP27、RP29 的普通 iid 及相对尾支付。
  [MC][MC] 的 MC3–MC4 双场系数证明和 MC13–MC15 的相对
  avoidance 预算，按 companion 归属使用。
- [Phase 1 fixed-pair matrix note][FM]，固定提交
  ad44e35149b82033b1705c47aabe30227b469c73，
  blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7：
  本批完整读取；仅采用第 1、2、6 节的有限图 PSD 与 Schur
  下界。其一手输入 [DSS Corollary 1.3, (1.4)][DSS] 重新打开，
  任意 signed 场只用于证明零场 fixed-pair PSD；本稿不调用
  任何 signed 源的 CJN 单调性。
- [SY][SY] 的精确单 pin 四阶演化、[PO][PO] 的零场 ghost
  展开及早期种子、[PE][PE] 的实际临界 $B_RW_R^2$ 放大，
  都保留已发表证明的假设、原权重与归一化。

FP20 没有证明 $B_R$ 的正下界。FP29 也没有给补偿后的
生产项 $\mathcal Q$ 提供独立于原幅度的下界；把这个 signed
补偿源直接送入零场耦合单调性会超出已证明范围。
本稿没有假设方差集合函数全局次模或超模，没有换成稀疏示例源，
也没有把 current 完整分量的反馈当成单电流 native 几何下界。
这些限制保留原问题尚未解决的幅度与几何内容。

[GG]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md
[PF]: https://github.com/TheorySwampland/ising-model-cache/blob/97a289a29b8558ba4271c1944680026f6a962950/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/pin-component-feedback.md
[CS]: https://github.com/TheorySwampland/ising-model-cache/blob/532eb5b89ce67638035da987d61f69cd41e5f202/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/current-survival-clock.md
[FM]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md
[DSS]: https://arxiv.org/pdf/2107.09243v3
[ADC]: https://arxiv.org/html/1912.07973v4
[RP]: relative-pin-transport.md
[MC]: mixed-current-budget.md
[PE]: pin-evolution.md
[SY]: pin-synergy-scale.md
[PO]: pin-driver-onset.md
