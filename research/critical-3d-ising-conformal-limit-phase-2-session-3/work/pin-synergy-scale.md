# 原 iid pin 前缀的协同曲率、四阶驱动与全路径阻尼

日期：2026-10-29（UTC）。第六批起点：
`ising-model-cache/main@63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d`；
完整重读本单元 `ENTRY.md`。状态：作者探索性推导，不构成独立复核
或文献首创声明。其他 unit 仅作只读使用。

## 结果及与前稿的区别

[independent-pin-flow.md](independent-pin-flow.md) 的 IP33–IP39 已把
待证下界落在普通原源 iid 位置列表上：长为
$L_R=\lceil4W_R^2\sqrt{\eta_R}\rceil$ 的前缀消除几乎全部条件
方差，而正比例损失能否在 $O(W_R)$ 个访问内发生仍未解决。
本稿研究这个实际条件方差集合函数的增量如何随已有 pins 改变。

得到三个相互联系的结论。

1. 原零场的平均双 pin 协同，保留原 $w_iw_j$ 权重后，与原 Binder
   四阶亏损的差至多 $8M_R^2=o(B_R)$。所以实际独立出生方差曲线
   在起点的二阶导数是 $-B_R(1+o(1))$；非线性响应率确实开始
   加速。结论包括重复位置的正确处理，不是假设集合函数具有某种
   全局曲率。
2. 对**每个**正 pin 背景，非线性率增加等于一个明确保留符号的
   四阶累积量收缩，减去非负阻尼。沿整个原 iid 历史，这些阻尼
   的期望总和至多 $4M_R$；把平方回归率也纳入后至多 $5M_R$。
   这是全路径支付，不是在固定时间上留下一个未控制的高阶项。
3. 在已证的 $2L_R$ 个普通 iid 访问以内，四阶驱动的正、负部分，
   以及真正不同位置之间协同变化的正、负部分，都至少累积
   $(1-o_{\mathbb P}(1))W_R/L_R$。这个量仍趋零，但远大于全部
   $O(M_R)$ 阻尼。原条件核在这个稀疏前缀里必须既增强、又减弱
   后续 pin 的作用；后半段不能归因为重复访问、出生率老化或
   单 pin 分母。因而全局次模或超模捷径均被实际原模型排除。

最后记录一个有限尺度残余方差界
$V_0(t)\ge\exp(-t^2-M_Rt)$。它是既有磁场残余界与 IP 随机序
接口的直接有限尺度加强；其渐近结论不单独作为新的主结果。
以上没有将正比例方差损失推进到 $O(W_R)$ 前缀，也没有证明
$\inf_R B_R>0$。

## 1. 对象、记号与已付输入

先在有限零场自由铁磁 Ising 图上取非负有限源，归一化为

$$
X=\sum_{i\in S}w_i\sigma_i,\qquad
\mu X^2=1,\qquad
W=\sum_iw_i,\quad c_i=\mu(X\sigma_i),\quad
M=\max_{i\in S}c_i,\quad B=-\kappa_{4,\mu}(X).
\tag{SY1}
$$

零权坐标省略。实际无穷临界态的使用在第 8 节说明。
对 $A\subset S$ 始终用原模型的 $\mu_A=\mu(\cdot\mid\sigma_A=+)$，
不删除相互作用。记

$$
\begin{gathered}
m_A=\mu_AX,\quad v_A=\operatorname{Var}_{\mu_A}X,\quad
m_i=\mu_A\sigma_i,\quad r_i=1+m_i,\quad
C_{ij}=\operatorname{Cov}_{\mu_A}(\sigma_i,\sigma_j),\\
d_i=\operatorname{Cov}_{\mu_A}(X,\sigma_i),\quad
k_i=-\kappa_{3,\mu_A}(X,X,\sigma_i),\quad
H_{ij}=-\kappa_{3,\mu_A}(X,\sigma_i,\sigma_j),\\
q_{ij}=\kappa_{4,\mu_A}(X,X,\sigma_i,\sigma_j),\qquad
\mathsf D_{ij}=r_ir_j+C_{ij}
              =4\mu_A(\sigma_i=\sigma_j=+).
\end{gathered}
\tag{SY2}
$$

背景 $A$ 在这些记号中省略。FKG、GKS、普通非负场 GHS 给
$C_{ij},d_i,k_i,H_{ij}\ge0$、$d_i\le c_i\le M$、$0\le v_A\le1$，
以及 $\mathsf D_{ij}\ge r_i,r_j\ge1$。
**不给 $q_{ij}$ 指定符号。** 已 pin 的坐标使涉及它的二阶及以上
累积量为零。SY2 也用于 $i=j$，此时
$\mathsf D_{ii}=2(1+m_i)$，不能替换为 $(1+m_i)^2$。

保留 IP10–IP12 的真实单 pin 增量，令

$$
\begin{gathered}
\delta_i(A)=\frac{d_i}{r_i}=m_{A+i}-m_A,\qquad
\zeta_i(A)=\frac{k_i}{r_i}\ge0,\\
\ell_i(A)=v_A-v_{A+i}=\zeta_i(A)+\delta_i(A)^2,\\
K_0(A)=\sum_iw_i\zeta_i(A),\quad
a_0(A)=\sum_iw_i\delta_i(A)^2,\quad
D_0(A)=K_0(A)+a_0(A)=\sum_iw_i\ell_i(A).
\end{gathered}
\tag{SY3}
$$

所有源权保持不变。取普通 iid 列表
$I_1,I_2,\ldots$，其分布为 $\varrho(i)=w_i/W$，
$A_n=\{I_1,\ldots,I_n\}$。重复访问的增量为零。
另记独立速率 $w_i$ 出生的集合为 $A_t^0$，其产品边缘为 $Q_t^0$，
生成元为 $\mathcal G_0g=\sum_jw_j[g(A+j)-g(A)]$。

专用于临界固定非零非负紧支光滑 $f$ 的输入为

$$
\begin{gathered}
w_{R,i}=f(i/R)/\sqrt{\mu(\sum_jf(j/R)\sigma_j)^2},\qquad
M_RW_R\le A_f,\quad M_R\to0,\\
\eta_R=m_c(W_R\|w_R\|_\infty)\to0,\qquad
B_RW_R^2\ge\frac3{8\eta_R^2},\qquad
\frac{M_R^2}{B_R}\le\frac83A_f^2\eta_R^2\to0.
\end{gathered}
\tag{SY4}
$$

这些是 PE12、IP3 的已发表结果。IP20 和 IP38 还给

$$
\begin{gathered}
0\le\ell_i(A)\le\omega_R
 :=\min\{1,10M_R\sqrt{\log(e/M_R)}\}\longrightarrow0,\\
L_R=\left\lceil4W_R^2\sqrt{\eta_R}\right\rceil,\qquad
\mathbb E v_{A_{L_R}}\le\varepsilon_R
 :=\sqrt{\eta_R}+e^{-cW_R^2\sqrt{\eta_R}}\longrightarrow0.
\end{gathered}
\tag{SY5}
$$

这里 $\omega_R$ 只在充分大 $R$、$M_R\le1$ 时使用。
IP20 已支付任意正 pin 背景中的 DSS 中心尾；不重新检验该证明。
后文所有概率都在这条**普通** iid 列表上，没有响应选择权重。

## 2. 原双 pin 协同的 Binder 相对精度

本节的 $g_{ij}=\mu(\sigma_i\sigma_j)$ 与 $c_i$ 都在原零场取值。
令

$$
d_{ij}^{(4)}=-\kappa_{4,\mu}(X,X,\sigma_i,\sigma_j)\ge0,
\qquad
s_{ij}=v_{\{i\}}+v_{\{j\}}-v_{\{i,j\}}-v_\varnothing.
\tag{SY6}
$$

$s_{ij}>0$ 表示两个 pins 合用的方差损失超过两个单独损失之和。
零场自旋翻转对称和两次二元条件化直接给

$$
v_{\{i\}}=1-c_i^2,\qquad
v_{\{i,j\}}
=1-\frac{d_{ij}^{(4)}}{1+g_{ij}}
 -\frac{c_i^2+c_j^2-2g_{ij}c_ic_j}{(1+g_{ij})^2},
\tag{SY7}
$$

$$
s_{ij}
=\frac{d_{ij}^{(4)}}{1+g_{ij}}-P_{ij},\qquad
P_{ij}=
\frac{(2g_{ij}+g_{ij}^2)(c_i^2+c_j^2)
                  +2g_{ij}c_ic_j}{(1+g_{ij})^2}\ge0.
\tag{SY8}
$$

例如双 pin 均值是 $(c_i+c_j)/(1+g_{ij})$；二阶原矩的分子是
$1+g_{ij}+2c_ic_j-d_{ij}^{(4)}$，相减即得 SY7。
这些等式对重复 $i=j$ 也正确：$d_{ii}^{(4)}=2c_i^2$，
$v_{\{i,i\}}=1-c_i^2$，$s_{ii}=-c_i^2$。

零场 Lebowitz 配对上界在非负 $X$ 收缩后给
$d_{ij}^{(4)}\le2c_ic_j$。又有
$\sum_{ij}w_iw_jg_{ij}=1$，故

$$
\sum_{ij}w_iw_j\frac{g_{ij}d_{ij}^{(4)}}{1+g_{ij}}
\le2M^2,\qquad
\sum_{ij}w_iw_jP_{ij}\le6M^2.
\tag{SY9}
$$

第二界分别用 $(2g+g^2)/(1+g)^2\le2g$ 和
$2g/(1+g)^2\le2g$。因此得到保留原 pin 对权重的有限尺度结论

$$
\boxed{
\begin{gathered}
s_{ij}\le d_{ij}^{(4)},\qquad
\sum_{ij}w_iw_j|s_{ij}-d_{ij}^{(4)}|\le8M^2,\\
B-8M^2\le\sum_{ij}w_iw_js_{ij}\le B,\qquad
\sum_{ij}w_iw_j[s_{ij}]_-\le8M^2.
\end{gathered}}
\tag{SY10}
$$

正部测度 $w_iw_j[s_{ij}]_+$ 与原四阶亏损 pin 对边缘
$w_iw_jd_{ij}^{(4)}$ 的 $L^1$ 距离也至多 $8M^2$。
所以 SY4 把这个结论升级为相对误差 $O_f(\eta_R^2)$，即使
$B_R\to0$ 仍成立。

令 $V_0(t)=\mathbb E_{Q_t^0}v_A$。
$V_0''(0)=\sum_{ij}w_iw_j\Delta_j\Delta_i v_\varnothing
         =-\sum_{ij}w_iw_js_{ij}$，从而

$$
\boxed{
B_R-8M_R^2\le -V_0''(0)\le B_R,\qquad
\frac{-V_0''(0)}{B_R}\longrightarrow1.
}
\tag{SY11}
$$

对普通 iid 前缀也有精确等式

$$
\mathbb E v_{A_2}-2\mathbb E v_{A_1}+1
=-\frac1{W^2}\sum_{ij}w_iw_js_{ij}
=-\frac{B_R}{W_R^2}(1+o(1)).
\tag{SY12}
$$

这是实际初始加速，不是有限 $O(W_R)$ 前缀的 Taylor 下界；没有
在没有余项控制时把 SY12 乘以 $W_R^2$ 次相加。
由于重复位置只贡献 $s_{ii}<0$，充分大 $R$ 时某些不同位置的
二阶差分必为负，故实际 $A\mapsto v_A$ 不可能全局超模。

## 3. 能确定的集合符号：均值次模，方差仍保留符号

在任意背景 $A$，二元条件化给

$$
m_i^{A+j}=m_i+\frac{C_{ij}}{r_j},\qquad
d_i^{A+j}=d_i-\frac{H_{ij}}{r_j}
                     -\frac{d_jC_{ij}}{r_j^2}.
\tag{SY13}
$$

将其代入 $\delta_i=d_i/r_i$，整理得到对称公式

$$
\boxed{
\delta_i(A)-\delta_i(A+j)
=\frac{H_{ij}+C_{ij}(\delta_i+\delta_j)}{\mathsf D_{ij}}
\ge0.
}
\tag{SY14}
$$

这证明实际均值集合函数递增且次模，所有 $\delta_i$ 与 $a_0$
随 plus pins 递减。令

$$
T_j(A)=a_0(A)-a_0(A+j)\ge0,
\qquad
\alpha=a_0(\varnothing)=\sum_iw_ic_i^2.
\tag{SY15}
$$

每条完整 iid 历史上都有 $\sum_nT_{I_{n+1}}(A_n)=\alpha$，而

$$
\frac1W\le\alpha\le M.
\tag{SY16}
$$

下界由 $(\sum_iw_ic_i)^2\le W\sum_iw_ic_i^2$；上界用
$\sum_iw_ic_i=1$。这里的次模性只对均值及其增量使用。
SY14 没有给出 $\Delta_j\ell_i$ 的符号。

## 4. 非线性率的精确四阶生产与正阻尼

对条件配分函数使用
$\mu_{A+j}e^{zX+u\sigma_i}
 =\mu_Ae^{zX+u\sigma_i}
  [1+m_j(z,u)]/[1+m_j(0,0)]$。
取两次 $z$ 和一次 $u$ 的对数导数，得到

$$
k_i^{A+j}
=k_i-\frac{q_{ij}}{r_j}
 -\frac{k_jC_{ij}+2H_{ij}d_j}{r_j^2}
 -\frac{2d_j^2C_{ij}}{r_j^3}.
\tag{SY17}
$$

再除以 $1+m_i^{A+j}=\mathsf D_{ij}/r_j$，可写成

$$
\zeta_i(A+j)-\zeta_i(A)
=\frac{-q_{ij}}{\mathsf D_{ij}}
 -\frac{C_{ij}(\zeta_i+\zeta_j)
          +2H_{ij}\delta_j+2C_{ij}\delta_j^2}{\mathsf D_{ij}}.
\tag{SY18}
$$

定义一个实际到达位置 $j$ 所产生的有符号量及阻尼

$$
\begin{aligned}
b_j(A)&=\sum_iw_i\frac{-q_{ij}}{\mathsf D_{ij}},\\
e_j(A)&=\sum_iw_i
 \frac{C_{ij}(\zeta_i+\zeta_j)
          +2H_{ij}\delta_j+2C_{ij}\delta_j^2}{\mathsf D_{ij}}\ge0,\\
\mathcal B(A)&=\sum_jw_jb_j(A),\qquad
\mathcal E(A)=\sum_jw_je_j(A).
\end{aligned}
\tag{SY19}
$$

于是有精确的逐次及生成元式

$$
\boxed{
\Delta_jK_0=b_j-e_j,\qquad
\mathcal G_0K_0=\mathcal B-\mathcal E.
}
\tag{SY20}
$$

关键是 $\mathcal E$ 可以在整条路径支付，而不是只形式化命名。
由于 $\sum_jw_jC_{ij}=d_i\le M$、
$\sum_jw_jH_{ij}=k_i$、$\mathsf D_{ij}\ge r_i$，逐项有

$$
\begin{aligned}
\sum_{ij}\frac{w_iw_jC_{ij}(\zeta_i+\zeta_j)}{\mathsf D_{ij}}
 &\le2M K_0,\\
2\sum_{ij}\frac{w_iw_jH_{ij}\delta_j}{\mathsf D_{ij}}
 &\le2M\sum_{ij}\frac{w_iw_jH_{ij}}{r_i}=2M K_0,\\
2\sum_{ij}\frac{w_iw_jC_{ij}\delta_j^2}{\mathsf D_{ij}}
 &\le2\sum_jw_jd_j\delta_j^2\le2M a_0.
\end{aligned}
\tag{SY21}
$$

因此

$$
\boxed{0\le\mathcal E(A)\le4M K_0(A)+2M a_0(A)
                                  \le4M D_0(A).}
\tag{SY22}
$$

所有 $q_{ij}$ 都保留真实条件背景及其符号。SY18 的其他项则因
普通正场 GHS 确定为非负扣除。没有把零场四阶符号或零场耦合
单调性移植到正场。

### 4.1 初始非线性加速也有 Binder 相对精度

在空背景中 $k_i=H_{ij}=0$、$\mathsf D_{ij}=1+g_{ij}$，所以

$$
\left.\frac d{dt}\mathbb E_{Q_t^0}K_0(A)\right|_{t=0}
=\sum_{ij}w_iw_j
  \frac{d_{ij}^{(4)}-2g_{ij}c_j^2}{1+g_{ij}}.
\tag{SY23}
$$

由 SY9 和 $\sum_{ij}w_iw_jg_{ij}c_j^2\le M^2$，

$$
B-4M^2\le
\left.\frac d{dt}\mathbb E K_0(A_t^0)\right|_{t=0}
\le B.
\tag{SY24}
$$

故原临界族中该导数也等于 $B_R(1+o(1))$。
非线性率起点为零，平方回归率起点是 $\alpha$；SY24 将这两者
区分开来。PB 的双 pin 三阶预算已经给出其他可相加规则；这里
新增的是同一原 iid 出生生成元的初始曲率及其后续驱动。

## 5. 整条普通 iid 列表的阻尼支付

固定有限源，全部位置最终访问，逐次方差损失满足
$\sum_{n\ge0}\ell_{I_{n+1}}(A_n)=1$。
条件期望为 $\mathbb E[\ell_{I_{n+1}}(A_n)\mid A_n]=D_0(A_n)/W$，
故

$$
\frac1W\sum_{n\ge0}\mathbb E D_0(A_n)=1,
\qquad
\mathbb E\sum_{n\ge0}e_{I_{n+1}}(A_n)
=\frac1W\sum_{n\ge0}\mathbb E\mathcal E(A_n)\le4M.
\tag{SY25}
$$

所有项非负时直接用单调收敛。每条历史的非零增量数有限，因为
重复访问为零。将 SY20 和 $a_0$ 的单调性相加，令

$$
\mathcal R_n=
\sum_{k=0}^{n-1}\big[e_{I_{k+1}}(A_k)+T_{I_{k+1}}(A_k)\big],
\tag{SY26}
$$

就得到全列表恒等式

$$
\boxed{
D_0(A_n)=\alpha+\sum_{k=0}^{n-1}b_{I_{k+1}}(A_k)-\mathcal R_n,
\quad \mathcal R_n\uparrow,\quad
\mathbb E\mathcal R_\infty\le4M+\alpha\le5M.
}
\tag{SY27}
$$

因此对任意事后选取或随机停止的前缀，第四驱动的累计与实际率
变化之间的绝对误差，都由同一个 $\mathcal R_\infty$ 支付。
特别地整条历史的有符号第四驱动满足
$\sum b_{I_{n+1}}=\mathcal R_\infty-\alpha
 =\sum e_{I_{n+1}}\ge0$，其期望至多 $4M$；
这不说正负部分分别小。

连续时间版同样精确：

$$
\begin{gathered}
\frac d{dt}\mathbb E K_0(A_t^0)
 =\mathbb E\mathcal B(A_t^0)-\mathbb E\mathcal E(A_t^0),\qquad
\int_0^\infty\mathbb E\mathcal E(A_t^0)dt\le4M,\\
\sup_{T\ge0}\left|
\mathbb E D_0(A_T^0)-\alpha
 -\int_0^T\mathbb E\mathcal B(A_t^0)dt\right|\le5M.
\end{gathered}
\tag{SY28}
$$

SY25–SY28 不要求 $tM\ll1$、普通记录 TV 近似、或一个 Binder
正下界。它们是实际原 iid 条件核的全时间前向控制。

## 6. 已付稀疏前缀中，真正的协同必须反号

先把“不同位置的协同”从重复访问效应中严格分离。定义

$$
\gamma_j(A)=\sum_{i\ne j}w_i
                 [\ell_i(A+j)-\ell_i(A)].
\tag{SY29}
$$

若 $\gamma_j>0$，这个新 pin 增强其他位置的平均方差损失；
$\gamma_j<0$ 则减弱。由定义直接得到

$$
\Delta_jD_0(A)=\gamma_j(A)-w_j\ell_j(A),
\qquad
D_0(A_n)=\alpha+\sum_{k<n}\gamma_{I_{k+1}}(A_k)-\mathcal C_n,
\tag{SY30}
$$

$$
\mathcal C_n=\sum_{k<n}w_{I_{k+1}}\ell_{I_{k+1}}(A_k)
\uparrow,\qquad
0\le\mathcal C_\infty\le\|w\|_\infty.
\tag{SY31}
$$

最后一个界是路径逐点的，因为 $\sum\ell=1$。
这正是删除已经 pin 的到达位置给总率造成的全部成本，不能把它
与真正的异点协同混淆。

### 6.1 离散方差补偿鞅

令

$$
Z_n=v_{A_n}-1+\frac1W\sum_{k<n}D_0(A_k),\qquad
J_n=\frac1W\sum_{k<n}D_0(A_k).
\tag{SY32}
$$

$Z_n$ 是普通 iid 列表滤过中的鞅。由 SY5 的最大跳跃界，

$$
\sum_n\mathbb E\big[(Z_{n+1}-Z_n)^2\big]
\le\mathbb E\sum_n\ell_{I_{n+1}}(A_n)^2\le\omega_R,
\qquad
\mathbb E\sup_n|Z_n|^2\le4\omega_R.
\tag{SY33}
$$

这是 IP22 的离散列表形式：这里只给它所需的一行补偿证明。
在 $L=L_R$ 处，SY5、SY32–SY33 给

$$
\mathbb E|J_L-1|\le\varepsilon_R+2\sqrt{\omega_R},\qquad
\mathbb E(J_{2L}-J_L)
=\mathbb E(v_{A_L}-v_{A_{2L}})\le\varepsilon_R.
\tag{SY34}
$$

写 $u_R=L_R/W_R$。则
$u_R M_R\le4A_f\sqrt{\eta_R}+M_R/W_R\to0$。
从前后两个区间取最大及最小，路径逐点有

$$
u_R\max_{0\le n<L_R}D_0(A_n)\ge J_{L_R},\qquad
u_R\min_{L_R\le n<2L_R}D_0(A_n)
                         \le J_{2L_R}-J_{L_R}.
\tag{SY35}
$$

因此实际率在这个普通前缀中先至少达到
$(1-o_{\mathbb P}(1))/u_R$，随后又到达 $o_{\mathbb P}(1)/u_R$。

### 6.2 定量反号定理

在同一普通列表上，记

$$
\mathsf B_R^\pm=\sum_{n<2L_R}[b_{I_{n+1}}(A_n)]_\pm,
\qquad
\mathsf S_R^\pm=\sum_{n<2L_R}[\gamma_{I_{n+1}}(A_n)]_\pm.
\tag{SY36}
$$

这里 $[x]_+=\max(x,0)$、$[x]_- =\max(-x,0)$。
由 SY27，从起点走到 SY35 的最大值需要至少相应的正驱动；从该
最大值走到后一个区间的最小值，需要负驱动，或者已经明确支付
的 $\mathcal R_\infty$。所以路径逐点有

$$
\begin{aligned}
u_R\mathsf B_R^+&\ge J_{L_R}-u_R\alpha_R,\\
u_R\mathsf B_R^-&\ge J_{L_R}-(J_{2L_R}-J_{L_R})
                                      -u_R\mathcal R_\infty.
\end{aligned}
\tag{SY37}
$$

把 SY27 换为 SY30，同样得到 SY37 的 $\mathsf S_R^\pm$ 版本，
其中负部误差换为路径上界 $u_R\|w_R\|_\infty$。
因此四个量统一满足

$$
\boxed{
\begin{aligned}
\mathbb E[1-u_R\mathsf B_R^\pm]_+
 &\le2\varepsilon_R+2\sqrt{\omega_R}+5u_RM_R\longrightarrow0,\\
\mathbb E[1-u_R\mathsf S_R^\pm]_+
 &\le2\varepsilon_R+2\sqrt{\omega_R}+u_RM_R\longrightarrow0.
\end{aligned}}
\tag{SY38}
$$

例如对任意固定 $a\in(0,1)$，四个事件
$\mathsf B_R^\pm\ge aW_R/L_R$、
$\mathsf S_R^\pm\ge aW_R/L_R$ 同时以概率趋一成立。
这是实际原光滑源族的增长前缀定理，不是稀疏替代源上的反例。

负 $b_j$ 意味着 SY19 中真实正 pin 背景的加权四阶累积量为正。
负 $\gamma_j$ 意味着至少某个不同位置 $i$ 满足
$\ell_i(A+j)<\ell_i(A)$，即 $\Delta_j\Delta_i v_A>0$。
SY11 已在起点给出相反符号；SY38 又在普通稀疏前缀中强制出现
这种正二阶差分。故 $v_A$ 既不能全局超模，也不能全局次模。
特别地，GHS 保证的单 pin 方差下降不能再升级为所有后续 pins
都增强该下降。

这里的尺度分离是明确的：

$$
\frac{M_R}{W_R/L_R}=u_RM_R\longrightarrow0,\qquad
\max_i\mathbb P(i\in A_{2L_R})
 \le\frac{2L_Rw_{R,i}}{W_R}
 \le2u_R\|w_R\|_\infty\longrightarrow0.
\tag{SY39}
$$

第二个界由
$u_R\|w_R\|_\infty\le4W_R\|w_R\|_\infty\sqrt{\eta_R}
 +\|w_R\|_\infty/W_R$。
所以反向曲率发生在最大占据概率趋零的实际记录中，且其下界
远大于全路径的分母与回归阻尼。它仍发生在
$L_R\asymp W_R^2\sqrt{\eta_R}$，不能据此宣布 $O(W_R)$ 捕获。
此外，$m_{A_n}\le nM_R$ 给
$\sup_{n\le2L_R}m_{A_n}/W_R\le2u_RM_R\to0$，是每条列表上的
上界。这个反号机制不要求原源的平均自旋已经达到固定正磁化。

## 7. 一个有限尺度残余界及其准确地位

session-4 的 RT12 给所有正 pin 背景的实际界
$k_i\le2m_i v_A$。其有限图证明使用零场 ghost 图的 Lebowitz
配对界：删去 $X$ 的已 pin 常数后，
$-\kappa_3(X,X,\sigma_i)=D_4(X,X,\sigma_i,\sigma_g)
 -2m_i(\mu_AX)^2\le2m_i v_A$。
这是正场第三阶的上界，不是正场第四阶的符号声明。

因此由 SY3，$a_0\le Mv_A$，
$D_0(A)\le(2m_A+M)v_A$。产品 $Q_t^0$ 关联，$m_A$ 递增而
$v_A$ 递减，所以
$\mathbb E_{Q_t^0}(m_Av_A)\le(\mathbb E m_A)V_0(t)$。
再用 IP9 的 $\mathbb E m_A\le F'(t)\le t$，得到

$$
V_0'(t)=-\mathbb ED_0(A_t^0)
\ge-(2t+M)V_0(t),\qquad
\boxed{V_0(t)\ge e^{-t^2-Mt}\quad(t\ge0).}
\tag{SY40}
$$

这一界保持有限 $R$ 的非负量，不以加性 $o(1)$ 取代残余方差。
令 $q_n=\mathbb E v_{A_n}$。独立 Poisson 嵌入及 $q_n$ 随 $n$
递减给，对任意 $u>0$，

$$
\boxed{
q_n\ge
\exp\!\left[-\left(\frac{n+u}{W}\right)^2
              -M\frac{n+u}{W}\right]
-\exp\!\left[-\frac{u^2}{2(n+u)}\right].
}
\tag{SY41}
$$

确切地说，取均值 $n+u$ 的 Poisson 计数，混合后的 $V_0$ 至多
$q_n+\mathbb P(N<n)$，再用标准 Poisson 下尾。
固定 $C$，取 $n=\lfloor CW_R\rfloor$、$u=W_R^{3/4}$，便有
$\liminf_Rq_n\ge e^{-C^2}$。这只排除固定倍数前缀消除**全部**
方差，不排除其消除固定正比例。

这条渐近边界本已可由 Phase 1 的
[ghost-critical-geometry.md，GG12](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md)
实际磁场残余界与 IP9 推出；固定 blob 为
`9e5ec48820dd6140f3dfc435b22e4e8b6488d24b`。
本节的独立微分证明及 SY41 是有限尺度的加强和整理。
它不作为另一个缺失下界的替代表述，也不承担 SY20–SY39 的
四阶驱动及反号定理。

## 8. 无穷体积处方、来源与未解决项

所有代数式先对有限源、有限自由外图成立。使用指定临界无限
自由态时，先固定 $R$ 与其全部权重，用自由外盒耗尽；有限盒的
零场源方差至多原无限体积的单位方差，行界和 GHS 界有同样的
统一上界。有限 $S$ 的所有 plus 条件事件均有正概率，因此有限
阶条件矩、所有有限 $A$ 的增量与上述生成元式均收敛。
之后直接在有限集合 $S$ 的 iid 列表上作正预算和望远镜相消。
不需要先交换 $R\to\infty$ 与无限列表长度；SY25、SY27、SY31
在固定 $R$ 就成立。最后才使用 SY4–SY5 取临界尺度极限。

本稿采用的已付输入与范围如下。

- [pin-budget.md](pin-budget.md)：原双 plus pin 代数与匹配源
  边缘的三阶预算。SY7 的二元展开与之相容；本稿的对象是方差
  二阶差分及实际出生生成元，不重新声称其双 pin 可相加规则。
- [pin-evolution.md](pin-evolution.md)，PE12–PE13：原临界连续性
  给出的 $B_RW_R^2\to\infty$，用于 SY4 的相对误差支付。
- [independent-pin-flow.md](independent-pin-flow.md)，IP10–IP24、
  IP33–IP39：精确单 pin 正分解、任意背景最大跳跃、全 iid 源
  实验与已证增长前缀。SY33 只是所需的离散补偿版本。
- session-4 在固定本批起点的
  [independent-birth-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/independent-birth-response.md)
  已完整读取，采用 RT12 的 ghost 上界并保留其分母；IB、RT、IBB
  的原独立流、Hellinger 传递、物理边界预算不作本稿结果。
  同提交的
  [sparse-boundary-pins.md](https://github.com/TheorySwampland/ising-model-cache/blob/63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/sparse-boundary-pins.md)
  也已完整读取；其外部稀疏面、好尺度与不同源时钟没有用于
  替换这里的固定光滑原源。
- 零场 Lebowitz 配对上界采用本单元既有来源处方：
  Aizenman–Duminil-Copin，
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，
  Section 3.1 的有限图随机电流式 (3.7)、(3.11)，含重复形式
  标记。普通正场 GHS 用于 SY2、SY14、SY18 的正项，不能给
  $q_{ij}$ 定号。DSS 任意实场协方差上界只作为 IP20 已付输入，
  没有作新的带符号矩阵比较。

SY20–SY28 说明，若试图用正 pin 的“自加速”关闭固定时间下界，
真正需要研究的是实际四阶驱动在前 $O(W_R)$ 次访问中的分布；
分母及平方回归造成的累计阻尼已经支付。SY38 更说明不能把这个
驱动或方差的异点二阶差分在整个已有增长前缀上强行定为一个符号。
这是原模型中已经发生的约束，不只是用一个不匹配的有限图源
排除猜想。

尚缺的是把正比例方差下降的位置从 $L_R$ 推进到某个固定倍数的
$W_R$，或找到另一个保留原模型和同尺度源的非高斯幅度下界。
本稿没有新增未证明的次模性、正场高阶符号或独立自旋假设。
原固定纯幂、全序列、OS 与 Möbius 联合命题仍未解决。
