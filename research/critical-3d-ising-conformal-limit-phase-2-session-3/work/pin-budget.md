# 匹配原源权重的双 pin 预算与回归量级

日期：2026-10-28（America/Los_Angeles）。研究基线：
`ising-model-cache/main`，`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`。
状态：本批作者完整推导，未安排独立复核；不作公开文献新颖性声明。

## 结论与范围

本文保持题面指定的临界最近邻三维 Ising 自由态与
[source-separation.md](source-separation.md) 的实际方差归一化。
在单 pin 正分解的基础上，证明一个可以相加的双 pin 规则：
双 pin 的配对权重必须保留原单 pin 的源边缘。对任意这样的确定性
配对，双 pin 第三累积量预算与原单 pin 预算的差，被原回归项统一
控制；对独立按源权重抽取的两个 pin，还得到对完整第四亏损的
相对误差，而不只是在亏损可能趋零时失去意义的绝对误差。

具体地，记原第四亏损为 $D$、单 pin 回归项为 $\mathcal R$、
双 pin 正预算为 $\mathcal K_2$。独立源配对满足

$$
(1-3\tau)D\le \mathcal R+\mathcal K_2
                 \le(1+5\tau)D,
\qquad
\tau=\frac{\max_{w_i>0}\mu(X\sigma_i)}{\sum_iw_i}.
\tag{PB1}
$$

对固定非零非负紧支光滑剖面、所有充分大的实尺度 $R$，

$$
\mathcal R_R\asymp_f \tau_R\asymp_f
 \frac{\chi_R}{R^3}\le\frac{C_f}{R}.
\tag{PB2}
$$

这给出原模型全尺度的显式双 pin 传递误差。结合源分离稿，
还证明了相对于完整亏损的近源剥离：当
$(r_R+1)^3=o(\chi_R)$ 时，舍去距离不超过 $r_R$ 的任意两个源，
所损失的亏损占比趋于零，即使 $D=B_R$ 本身趋于零。

这些结果未证明 $\mathcal K_R$ 或 $\mathcal K_{2,R}$ 的正幅度。
文末给出同一个三维临界模型内的反例，说明“某个双 plus pin 条件下
响应为正，便可按该条件事件概率传回某一个原单 pin”的一般下界
确实不成立。它说明保留两个 pin 的源权重为何必要，不是否定原题。

## 1. 原测度、单 pin 与有限体积次序

先在任意有限零场铁磁两体 Ising 图上取非零非负有限源 $w$，令

$$
\begin{aligned}
X&=\sum_iw_i\sigma_i,& W&=\sum_iw_i,&
v&=\mu(X^2),\\
c_i&=\mu(X\sigma_i),&
D&=-\kappa_4(X)=3v^2-\mu(X^4),\\
K_i&=-\kappa_3(X\mid\sigma_i=+1),&
\mathcal K&=\sum_iw_iK_i,&
\mathcal R&=2\sum_iw_ic_i^3.
\end{aligned}
\tag{PB3}
$$

只给定有限的非负两体耦合。没有条件化前的外场，没有改变模型的
耦合，也没有添加电流。由零场自旋翻转对称，

$$
K_i=3vc_i-\mu(X^3\sigma_i)-2c_i^3,
\qquad
D=\mathcal R+\mathcal K.
\tag{PB4}
$$

给定 $\sigma_i=+$ 后，删除该固定自旋，在其邻点产生非负场。
普通 GHS [P1] 给 $K_i\ge0$；GKS 给 $c_i\ge0$。
PB4 是此前 CN3 [R1] 和 Phase 1 的正 pin 分解 [R2]，此处只列出
完整记号，不重新认领该恒等式。

固定源支撑后耗尽有限自由外盒，PB3–PB4 都通过有限自旋矩收敛传到
题面指定的无限体积自由态。下面所有双 pin 条件事件的概率至少为
$1/4$，因此这个次序中不出现稀有事件分母失控。
随后才令源尺度 $R\to\infty$。

## 2. 两个 plus pin 的精确平衡

对任意两个 pin $i,j$，允许 $i=j$，记

$$
\begin{aligned}
g&=G(i,j),& s&=c_i+c_j,&
a&=\frac{s}{1+g},\\
C_{ij}&=\operatorname{Cov}(X^2,\sigma_i\sigma_j),&
d_{ij}&=-\kappa_4(\sigma_i,\sigma_j,X,X),\\
K_{ij}^{++}&=-\kappa_3(X\mid\sigma_i=\sigma_j=+1).
\end{aligned}
\tag{PB5}
$$

当 $i=j$ 时，条件只固定一个自旋，不是另添一个自旋。
GHS 适用于两个 plus pin 产生的非负场，因此 $K_{ij}^{++}\ge0$。
两个基本界为

$$
0\le C_{ij}\le2c_ic_j,
\qquad d_{ij}=2c_ic_j-C_{ij}\ge0.
\tag{PB6}
$$

第一个下界由 GKS 得到：把 $X^2$ 展开为非负系数的两自旋乘积。
上界等价于原零场四阶累积量的非正性；该性质逐项涂抹后仍成立。
在 $i=j$ 情形，$C_{ii}=0$、$d_{ii}=2c_i^2$。

### 命题 PB-A

不论两 pin 的距离、是否重合、是否在源支撑内，都有

$$
\boxed{
K_i+K_j=(1+g)K_{ij}^{++}+E_{ij},
\quad
E_{ij}=2\left[\frac{s^3}{(1+g)^2}-c_i^3-c_j^3\right]
          -\frac{3s}{1+g}C_{ij}.
}
\tag{PB7}
$$

这是含完整条件协方差损失 $C_{ij}$ 的恒等式；不能只保留右侧的
正双 pin 项。它的统一定量界为

$$
-3(c_i^3+c_j^3)\le E_{ij}\le6(c_i^3+c_j^3).
\tag{PB8}
$$

**证明。** 零场对称性及
$\mathbf1_{\{\sigma_i=\sigma_j=+\}}=(1+\sigma_i)(1+\sigma_j)/4$
给

$$
\begin{aligned}
\mu(X\mid++)&=\frac{c_i+c_j}{1+g}=a,\\
\mu(X^2\mid++)&=
 \frac{v+\mu(X^2\sigma_i\sigma_j)}{1+g}
 =v+\frac{C_{ij}}{1+g},\\
\mu(X^3\mid++)&=
 \frac{\mu(X^3\sigma_i)+\mu(X^3\sigma_j)}{1+g}.
\end{aligned}
\tag{PB9}
$$

这些式子在 $i=j$ 时同样直接成立。代入三阶累积量公式，减去
PB4 的两个单 pin 公式，便得到 PB7。

若 $A=c_i^3+c_j^3=0$，则所有校正均为零。否则置
$u=c_ic_j(c_i+c_j)/A$。恒等式
$A-c_ic_j(c_i+c_j)=(c_i+c_j)(c_i-c_j)^2$ 给 $0\le u\le1$，
且 $s^3=A(1+3u)$。由 PB6，

$$
\frac{E_{ij}}A\le
2\left[\frac{1+3u}{(1+g)^2}-1\right]\le6,
$$

$$
\frac{E_{ij}}A\ge
-2+\frac{2-6ug}{(1+g)^2}
\ge-2+\frac{2-6g}{(1+g)^2}\ge-3.
$$

最后一步等价于 $(1-g)(3-g)\ge0$，因为 $0\le g\le1$。
证毕。

## 3. 能相加的配对必须保留原源边缘

令 $\lambda_{ij}$ 是确定性的非负对称矩阵，满足

$$
\sum_j\lambda_{ij}=w_i.
\tag{PB10}
$$

允许根据原源、几何或原两点函数选取 $\lambda$，不允许在 pin
条件事件或随机揭示之后改用未核对的选择概率。定义

$$
\mathcal K_2(\lambda)
=\frac12\sum_{i,j}\lambda_{ij}(1+G(i,j))K_{ij}^{++}\ge0.
\tag{PB11}
$$

这里 $1+G(i,j)=4\mu(\sigma_i=\sigma_j=+)$，包括重合 pin。
这个源权重与条件概率因子均不能删去。
将 PB7 乘 $\lambda_{ij}/2$ 求和，由 PB10 得到

$$
\mathcal K-\mathcal K_2(\lambda)
 =\frac12\sum_{i,j}\lambda_{ij}E_{ij}.
\tag{PB12}
$$

另一方面
$\sum_{ij}\lambda_{ij}(c_i^3+c_j^3)=\mathcal R$。
因此 PB8 给出

$$
\boxed{
-\frac32\mathcal R\le
\mathcal K-\mathcal K_2(\lambda)
\le3\mathcal R,
\qquad
|\mathcal K-\mathcal K_2(\lambda)|\le3\mathcal R.
}
\tag{PB13}
$$

这证明可以安全相加的是匹配 PB10 的配对，误差统一于这些配对的
全部几何选择。它既不是把每个 pin 证书相加一次，也不是对同一
四元组相加所有锚点星形下界。

### 一个保留正余量的分解

为得到后面的相对界，把 PB6 代回 PB7：

$$
E_{ij}=\frac{3s}{1+g}d_{ij}-N_{ij},
$$

$$
N_{ij}=
\frac{2g s}{(1+g)^2}
\left[(2+g)s^2-3(1+g)c_ic_j\right].
\tag{PB14}
$$

两个量都非负，而且

$$
0\le N_{ij}\le10g(c_i^3+c_j^3).
\tag{PB15}
$$

前一个符号来自 $s^2\ge4c_ic_j$。后一个界在 $A>0$ 时由

$$
\frac{N_{ij}}A=
\frac{2g[(2+g)+3u]}{(1+g)^2}\le10g
$$

得到；$A=0$ 时平凡成立。PB14 保留一个由完整原四阶亏损支付的
正项，并将负校正额外乘以原 pin 间两点相关。

## 4. 独立源配对给相对误差

选取具体、无需优化的配对

$$
\lambda_{ij}=\frac{w_iw_j}{W},
\qquad
M=\max_{w_i>0}c_i,
\qquad \tau=M/W.
\tag{PB16}
$$

注意 $\lambda$ 的总质量是 $W$；等价地，先按 $w_i/W$ 独立抽取
两个 pin，再把条件预算乘 $W/2$。这保持了原单 pin 总源质量。

由 PB14，写成

$$
\mathcal K-\mathcal K_2=Q-P,
\quad
Q=\frac1{2W}\sum_{ij}w_iw_j\frac{3(c_i+c_j)}{1+g_{ij}}d_{ij},
\quad
P=\frac1{2W}\sum_{ij}w_iw_jN_{ij}.
\tag{PB17}
$$

由于
$\sum_{ij}w_iw_jd_{ij}=D$ 和 $c_i+c_j\le2M$，

$$
0\le Q\le3\tau D.
\tag{PB18}
$$

PB15 与 $\sum_jw_jG(i,j)=c_i$ 给

$$
\begin{aligned}
0\le P
&\le\frac5W\sum_{ij}w_iw_jg_{ij}(c_i^3+c_j^3)\\
&=\frac{10}{W}\sum_iw_ic_i^4
 \le5\tau\mathcal R.
\end{aligned}
\tag{PB19}
$$

于是

$$
\mathcal K-3\tau D\le\mathcal K_2
                  \le\mathcal K+5\tau\mathcal R.
\tag{PB20}
$$

加上 $\mathcal R$，并用 $D=\mathcal R+\mathcal K\ge\mathcal R$，
便得到 PB1。PB1 是相对保留完整亏损的结论：只要 $\tau\to0$，
便有 $(\mathcal R+\mathcal K_2)/D\to1$，无需先假设 $D$ 有正下界。
非零源时 PB4 与下节的 Jensen 界保证 $D>0$，故此比值有定义。

## 5. 固定方差源的回归项恰为 susceptibility 密度阶

取固定非零非负 $f\in C_c^\infty(\mathbb R^3)$，完全沿用源分离稿
SS2 的 $V_R,b_R$，令

$$
w_R(i)=b_R f(i/R),\qquad
X_R=\sum_iw_R(i)\sigma_i,\qquad v_R=1,
\qquad
\chi_R=\sum_{\|z\|_\infty\le R}G(z).
\tag{PB21}
$$

源分离稿 SS12–SS13 已在仅用非负相关、平移不变性和正定性的前提下
证明

$$
V_R\asymp_f R^3\chi_R,
\qquad
c_i\le C_f b_R\chi_R\quad(w_R(i)>0).
\tag{PB22}
$$

另外 $\sum_i f(i/R)\asymp_f R^3$。所以

$$
W_R^2\asymp_f\frac{R^3}{\chi_R},\qquad
M_R^2\le C_f\frac{\chi_R}{R^3},\qquad
\tau_R\le C_f\frac{\chi_R}{R^3}.
\tag{PB23}
$$

从 $\sum_iw_ic_i=v=1$ 得
$M_R\ge1/W_R$，从而 $\tau_R\ge1/W_R^2$。
以 $w_i/W$ 为概率权重用 Jensen，还得到原有限图上的精确下界

$$
\boxed{\qquad
\mathcal R=2\sum_iw_ic_i^3
\ge\frac{2v^3}{W^2}.
\qquad}
\tag{PB24}
$$

这是 [R2, (6)] 的源收缩下界。另一方面
$\mathcal R\le2M^2v$。将这些界与 PB23 合并，证明

$$
c_f\frac{\chi_R}{R^3}
\le\mathcal R_R\le C_f\frac{\chi_R}{R^3},
\qquad
c_f\frac{\chi_R}{R^3}
\le\tau_R\le C_f\frac{\chi_R}{R^3}.
\tag{PB25}
$$

原三维临界模型的红外/MMS 上界 [P2, (1.6)] 是
$G(z)\le C/(1+\|z\|_\infty)$，所以 $\chi_R\le CR^2$。
这完成 PB2，并将 CN4 的定性回归消失，在这里的固定剖面、实际
方差归一化下改为显式全尺度 $O_f(R^{-1})$；不使用猜测的指数或
磁化率纯幂。

具体地，任意满足 PB10 的配对都有

$$
|\mathcal K_R-\mathcal K_{2,R}(\lambda)|
\le C_f\frac{\chi_R}{R^3}\le C_fR^{-1},
\tag{PB26}
$$

独立源配对则有更强的

$$
\left|
\frac{\mathcal R_R+\mathcal K_{2,R}}{B_R}-1
\right|
\le5\tau_R\le C_f\frac{\chi_R}{R^3}\le C_fR^{-1},
\quad B_R=D_R.
\tag{PB27}
$$

因此 $B_R$、$\mathcal K_R$ 与 $\mathcal K_{2,R}$ 的正 liminf，
在同一个无界尺度族上等价。这里证明的是误差和等价关系，三个正
liminf 均未获得。

## 6. 两个源分离后果

### 相对于完整亏损的介观源剥离

由 PB4、PB25，

$$
B_R\ge\mathcal R_R\ge c_f\chi_R/R^3.
\tag{PB28}
$$

源分离稿 SS15 对所有近对给绝对亏损上界
$C_f(r+1)^3/R^3$。除以 PB28，得到

$$
\boxed{
\frac{1}{B_R}
\sum_{\min_{a<b}\|x_a-x_b\|_\infty\le r}
  \mathfrak D_R(x_1,x_2,x_3,x_4)
\le C_f\frac{(r+1)^3}{\chi_R}.
}
\tag{PB29}
$$

因此任何满足 $(r_R+1)^3=o(\chi_R)$ 的尺度选择，都给
$B_R^{\mathrm{sep}}(r_R)/B_R\to1$。
临界 susceptibility 发散；也可直接采用 [P2, (1.7)] 的
$G(z)\ge c\|z\|_\infty^{-2}$，得到 $\chi_R\ge cR$。
故每个固定 $0<\gamma<1/3$ 的 $r_R=R^\gamma$ 都适用。
这没有把 $r_R$ 升级为一个固定正倍数的 $R$，也没有把 PB28
这个衰减下界升级为正幅度。

### 宏观分离双 pin 的安全下界

PB10 也可以放宽为 $r_i:=\sum_j\lambda_{ij}\le w_i$。
此时 $\sum_i r_iK_i\le\mathcal K$。由 PB14–PB15，若所有被配对的
不同 pin 都满足 $G(i,j)\le\gamma$，则

$$
\begin{aligned}
D&=\mathcal R+\mathcal K\\
 &\ge\mathcal K_2(\lambda)
       +\mathcal R-5\gamma\bigl(2\sum_i r_ic_i^3\bigr)\\
 &\ge\mathcal K_2(\lambda)+(1-5\gamma)\mathcal R.
\end{aligned}
\tag{PB30}
$$

特别是 $\gamma\le1/5$ 时，$D\ge\mathcal K_2(\lambda)$。
例如取

$$
\lambda_{ij}=\frac{w_R(i)w_R(j)}{W_R}
 \mathbf1_{\{\|i-j\|_\infty\ge\varepsilon R\}},
\qquad \varepsilon>0\text{ 固定},
\tag{PB31}
$$

其行和不超过 $w_R(i)$。红外界给
$G(i,j)\le C/(\varepsilon R)$，所以在全部充分大的 $R$ 上

$$
\boxed{\quad B_R\ge\mathcal K_{2,R}(\lambda^{\varepsilon}).\quad}
\tag{PB32}
$$

这个下界使用真实双 plus pin 条件律，保持原源总质量和全部条件概率
因子。它提供一个可用的两 pin 入口，不证明其右侧有正 liminf。
给定 plus pin 后的局部非线性仍须在同一原尺度上累积起来。

### 双 pin 近对本身只占相对体积误差

对 PB16 的独立源配对，设 $\mathcal K_{2,R}^{\rm near}(r)$ 只保留
$\|i-j\|_\infty\le r$。裸源概率也有直接的体积反集中：

$$
\frac{w_R(i)}{W_R}
=\frac{f(i/R)}{\sum_jf(j/R)}\le C_fR^{-3},
\qquad
\alpha_R(r):=
\sup_i\frac1{W_R}\sum_{\|i-j\|_\infty\le r}w_R(j)
\le C_f\left(\frac{r+1}{R}\right)^3.
\tag{PB32a}
$$

PB7–PB8 给
$(1+g)K_{ij}^{++}\le K_i+K_j+3(c_i^3+c_j^3)$。
近对截断后的行和至多是 $\alpha_R(r)w_R(i)$，故

$$
\boxed{
0\le\mathcal K_{2,R}^{\rm near}(r)
\le\alpha_R(r)\left(\mathcal K_R+\frac32\mathcal R_R\right)
\le\frac32\alpha_R(r)B_R.
}
\tag{PB32b}
$$

这是相对于原完整亏损的误差，统一于它是否趋零。
对 PB31 的固定宏观分离双 pin 预算，由 PB1 减去 PB32b 得

$$
\left[1-3\tau_R-\frac32\alpha_R(\varepsilon R)\right]B_R
\le\mathcal R_R+\mathcal K_{2,R}(\lambda^\varepsilon)
\le(1+5\tau_R)B_R.
\tag{PB32c}
$$

因此，若未来在一个指定无界尺度族上获得 $B_R\ge\delta>0$，
先固定足够小的 $\varepsilon>0$，再令 $R$ 充分大，利用
$\tau_R,\mathcal R_R\to0$，即可在同一尺度族上得到
$\mathcal K_{2,R}(\lambda^\varepsilon)\ge\delta/2$。
PB32 给反向传递。这保留了两个 pin 的固定正宏观距离和原源归一化。
若没有正幅度或 $\mathcal R_R/B_R\to0$ 的额外输入，PB32c 中
的回归项仍须保留，不能声称双 pin 集体预算单独占满完整亏损。

## 7. 原三维临界模型内的单 pin 放大反例

下面排除一个具体的多 pin 捷径，而不改变耦合或换到高温模型。
固定两个不同的最近邻 $j,k$，记 $\rho=G(j,k)$。
GKS 给 $\rho\ge\tanh\beta_c>0$，有限能量给 $\rho<1$。
例如固定除 $k$ 外的全部自旋后，$\sigma_k$ 取任一符号的条件概率
至少为 $(1+e^{12\beta_c})^{-1}$，故不可能与 $\sigma_j$ 完全相等。

令 $i_n$ 逃向无穷，且不等于 $j,k$，并取包含两个 pin 的非负源

$$
X_n=\frac{\sigma_{i_n}+\sigma_j+\sigma_k}{\sqrt{v_n}},
\qquad
s_n=G(i_n,j)+G(i_n,k),
\qquad
v_n=3+2\rho+2s_n.
\tag{PB33}
$$

这里 $\mu(X_n^2)=1$，三个非零源权重都相同。
红外界直接给 $s_n\to0$、$G(i_n,j)\to0$，无需对多点混合律
假设未证明的强混合率。

在单 pin $i_n+$ 条件下，$\sigma_{i_n}$ 的贡献是常数。
对 $Y=\sigma_j+\sigma_k$，有
$Y^2=2+2\sigma_j\sigma_k$ 和 $Y^3=4Y$。
零场对称性于是给精确公式

$$
K_{i_n}(X_n)
=\frac{(2+6\rho)s_n-2s_n^3}{v_n^{3/2}}
\longrightarrow0.
\tag{PB34}
$$

双 pin $i_n+,j+$ 后只有 $\sigma_k$ 在 $X_n$ 中仍为随机量，其条件均值

$$
m_n=\frac{G(i_n,k)+\rho}{1+G(i_n,j)}\longrightarrow\rho.
\tag{PB35}
$$

一个均值为 $m$ 的 $\{-1,1\}$ 变量有
$-\kappa_3=2m(1-m^2)$，所以

$$
K_{i_nj}^{++}(X_n)
=\frac{2m_n(1-m_n^2)}{v_n^{3/2}}
\longrightarrow
\frac{2\rho(1-\rho^2)}{(3+2\rho)^{3/2}}>0.
\tag{PB36}
$$

同时
$\mu(\sigma_j=+\mid\sigma_{i_n}=+)=(1+G(i_n,j))/2\to1/2$。
因此不存在统一的 $c>0$，使对这个实际临界模型的所有 pin 和
所有非负方差归一化源，都有

$$
K_i\ge c\,\mu(\sigma_j=+\mid\sigma_i=+)K_{ij}^{++}.
\tag{PB37}
$$

把事件概率或一个有限能量常数乘上正的双 plus pin 响应，不能将其
传给指定的单 pin。PB7 中两个单 pin 之和与完整校正均有实际作用。
本反例的源只有三个格点，随 $n$ 平移其中一个格点；它不属于
固定光滑剖面 $f(x/R)$ 的 diffuse 源族，所以只排除 PB37 这种
未附加源几何的普遍推理，不排除对指定宏观源另证更强比较。

## 8. 已支付的误差与未支付的正幅度

本稿完成有限图双 plus pin 平衡 PB7、具有原源边缘的可相加规则
PB13、独立源配对的相对预算 PB1，以及原三维临界模型的全尺度
回归量级和相对近源剥离。PB32 给一个无需减去固定量误差的
宏观分离双 pin 下界。PB37 则严格排除忽略另一个 pin 及条件
校正的幅度传递方式。

最直接的剩余问题，是在 PB31 的实际配对与同一个方差归一化源上，
为真实 $K_{ij}^{++}$ 的加权平均证明正下界。PB9、GHS 正性、
条件事件概率至少 $1/4$ 和回归误差消失，均没有支付这个平均的
量级。$\mathcal K_R$、$\mathcal K_{2,R}$ 和原始两电流的正幅度仍是开放的。
固定纯幂归一化、全序列场律唯一性及完整共形结论也未在这里建立。

## 来源

- [P1] J. L. Lebowitz, *GHS and other Inequalities*,
  Communications in Mathematical Physics **35** (1974), 87–92，
  (1.8) 给非负场的三阶累积量符号；已读取一手 PDF：
  <https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf>。
- [P2] H. Duminil-Copin and R. Panis,
  *New lower bounds for the (near) critical Ising and $\varphi^4$
  models' two-point functions*, arXiv:2404.05700v2，
  (1.6) 的红外/MMS 上界与 (1.7) 的临界 Simon 下界；已核对
  这两式的维数、临界参数与无限自由态约定：
  <https://arxiv.org/html/2404.05700v2>。
- [P3] M. Aizenman and H. Duminil-Copin,
  *Marginal triviality of the scaling limits of critical 4D Ising
  and $\phi_4^4$ models*, arXiv:1912.07973v4，§3.2，原四阶
  switching 恒等式。这里只使用任意有限零场铁磁图的符号与配对界：
  <https://arxiv.org/html/1912.07973v4#S3.SS2>。
- [R1] 本仓库 session-2，
  [conditional-nonlinearity.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md)，
  CN3–CN5、CN8–CN15；以及
  [pin-response-density.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pin-response-density.md)。
  两稿全文只读，使用其已展示的单 pin 代数与 GHS 处方，
  不采用其另行命名的 signed covariance 输入。
- [R2] Phase 1，Ising 3.3.1，
  [pinned-ghs-macroscopic-defect.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/pinned-ghs-macroscopic-defect.md)，
  (3)–(6)。固定快照全文只读；PB24 的有限源 Jensen 下界已有于该稿，
  本稿新增的是与当前全尺度源分离及双 pin 预算的定量组合。
- [R3] 本批 [source-separation.md](source-separation.md)，
  SS12–SS15。使用其块和比较、原源边缘反集中与近对误差；
  不额外引入 regular-scale 或临界指数假设。

