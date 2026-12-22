# 原始四点亏损的全尺度宏观源分离

日期：2026-10-28。研究基线：ising-model-cache/main，
9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5。
状态：本批作者完整推导；未安排独立复核。研究负责人及
source_separation 子智能体分别提出避开近对的配对选择，本稿由后者完成。

## 结论与范围

对题面指定的三维临界自由态，以及任意固定非零、非负
$f\in C_c^\infty(\mathbb R^3)$，按实际方差归一化。本文证明，所有四点
中至少两个源相距小于 $\varepsilon R$ 的四阶亏损，总质量至多

$$
C_f(\varepsilon+R^{-1})^3.
\tag{SS1}
$$

常数统一于全部充分大的实尺度 $R$，无须临界指数、两点幂律、
临界 susceptibility 下界、regular scales 或任何非高斯假设。
因此，正 Binder 下界一旦在某一尺度族上成立，就自动可以在同一尺度族、
一个固定的正宏观分离距离下保留。这里没有证明 Binder 下界本身。

同一估计适用于任意非负四源核 $J$，只要它逐点被原模型的四点亏损
$-U_4$ 以固定常数支配。有限自由盒、核的附加参数、揭示顺序、
先优化再取外盒 limsup，均可保留。由此，Phase 1 的
[ordinary-fold 源分离稿][M] 中 MS3 的原 connector 核，可以从原有的
全尺度介观截断升级为全尺度宏观截断。本文支付的是其
“all-scale fixed macroscopic removal”误差门槛；connector 的正幅度
仍然未证。

关键并非证明原配对端点不靠近。对一个近对，采用另一个 Wick 配对，
使这两个端点属于不同配对；两者此时由两个单端边缘控制。

## 1. 固定原模型、归一化与次序

令 $\mu=\mu_{\beta_c}^{\mathrm f}$，
$G(x,y)=G(y-x)=\mu(\sigma_x\sigma_y)$。取

$$
f_R(x)=f(x/R),\qquad
V_R=\sum_{x,y}f_R(x)f_R(y)G(x,y),\qquad
b_R=V_R^{-1/2}.
\tag{SS2}
$$

对充分大的 $R$，$V_R>0$。同一归一化场为
$\Phi_R(g)=b_R\sum_xg(x/R)\sigma_x$；特别地
$\mu[\Phi_R(f)^2]=1$。以下不改变 $b_R$，而且不把它识别为
某个固定纯幂。

记

$$
\begin{aligned}
D_4(x_1,x_2,x_3,x_4)
&=-U_4(x_1,x_2,x_3,x_4),\\
\mathfrak D_R(\mathbf x)
&=V_R^{-2}\prod_{i=1}^4 f_R(x_i)\,D_4(\mathbf x),\\
B_R&=\sum_{\mathbf x}\mathfrak D_R(\mathbf x)
       =-\kappa_4(\Phi_R(f)),\\
\nu_R(x,y)&=V_R^{-1}f_R(x)f_R(y)G(x,y),\\
p_R(x)&=\sum_y\nu_R(x,y).
\end{aligned}
\tag{SS3}
$$

$\nu_R$ 与 $p_R$ 都是概率。四个标签的求和独立，重复位置全部计入；
只有使用四个不同源的随机电流表达式时才另加 distinct 条件。

有限体积恒等式先在包含源支撑的自由盒 $H$ 上使用。对固定 $R$，
源支撑有限，$G_H$、四点矩及 $D_{4,H}$ 随自由盒耗尽收敛。
全尺度结果使用的平移不变性属于无限体积自由态。本文不假设
某个固定外盒具有平移不变性，也不交换 $R\to\infty$ 与外盒极限。

## 2. 任意配对的有限图亏损界

对任意有限零场铁磁 Ising 图和任意四个形式标签，

$$
0\le D_{4,H}(x_1,x_2,x_3,x_4)
 \le 2G_H(x_i,x_k)G_H(x_j,x_l)
\tag{SS4}
$$

对每一个配对 $\{i,k\}\mid\{j,l\}$ 都成立。
四个位置互异时，这是原始两条有源电流 switching 恒等式
[P1, §3.2, (3.11)] 的概率上界；没有添加无源电流。

若例如 $x_1=x_2=x$，直接代入截断函数得到

$$
D_{4,H}(x,x,y,z)=2G_H(x,y)G_H(x,z).
\tag{SS5}
$$

两个交叉配对的 SS4 为等号。余下的配对要求
$G_H(x,y)G_H(x,z)\le G_H(y,z)$，这正是 GKS 对
$\sigma_x\sigma_y$ 与 $\sigma_x\sigma_z$ 的非负协方差。
SS5 也包括双重对、三重重合及四重重合，故重复标签没有缺口。
有限盒极限给无限体积 SS4。

现在固定两个标签 $i\ne j$，它们的位置为 $x,y$。其余两个标签为
$k,l$。在 SS4 中选择配对 $ik\mid jl$，而不是包含 $ij$ 的配对。
对其余两个位置求和，得到精确的投影支配

$$
\boxed{\quad
\sum_{x_k,x_l}\mathfrak D_R(\mathbf x)
       \le 2p_R(x)p_R(y).
\quad}
\tag{SS6}
$$

右侧的乘积来自两个独立的确定性源求和；没有声称同一个双电流内
的源簇独立。SS6 对六种双坐标投影均成立。

更一般地，给定有限图、非负源 $w$，令
$v=\sum_{x,y}w_xw_yG_H(x,y)>0$ 与
$p_x=w_x\sum_yw_yG_H(x,y)/v$。对任意对称关系
$E\subset V(H)^2$，SS6 与六对的并集界给

$$
\frac1{v^2}\sum_{\mathbf x}\prod_iw_{x_i}\,
 D_{4,H}(\mathbf x)\,
 {\bf1}_{\{\exists i<j:(x_i,x_j)\in E\}}
\le12\sum_{(x,y)\in E}p_xp_y.
\tag{SS7}
$$

这是一个不含几何假设的有限图结论。以下只需估计原平移不变模型
中 $p_R$ 的单点质量。

## 3. 单端边缘的体积阶反集中

**引理 SS-A。** 对任意固定非零、非负紧支连续 $f$，存在
$C_f<\infty$、$R_f<\infty$，使

$$
\sup_x p_R(x)\le C_fR^{-3},
\qquad R\ge R_f.
\tag{SS8}
$$

这里只需要 $G\ge0$、平移不变性和正定性。不需要 $G$ 的空间衰减。
为使常数与适用范围可复用，给出完整块和证明。

令 $Q_m=\{0,\ldots,m-1\}^3$，

$$
A_m=\mu\!\left(\sum_{x\in Q_m}\sigma_x\right)^2
    =\sum_z\prod_{j=1}^3(m-|z_j|)_+G(z),\qquad
\chi_r=\sum_{\|z\|_\infty\le r}G(z).
\tag{SS9}
$$

每个实半径使用其整数部分。对整数 $m\ge1$，

$$
A_m\le m^3\chi_m,\qquad
A_{4m}\ge(2m)^3\chi_{2m}.
\tag{SS10}
$$

$Q_{4m}$ 恰好分成 $64$ 个 $Q_m$ 的平移。平移不变性及 $L^2$
三角不等式给 $A_{4m}\le64^2A_m$；块之间不要求独立。因此

$$
\chi_{2m}\le512\,\chi_m.
\tag{SS11}
$$

固定次数迭代及半径单调性给：对每个固定 $a>0$，在充分大的实 $R$
上，$\chi_{aR}$ 与 $\chi_R$ 可由只依赖 $a$ 的正有限常数比较。
整数取整只改变这些常数。

由 $f$ 的紧支与有界性，上界
$V_R\le C_fR^3\chi_R$ 立即成立。另一方面，非零非负连续 $f$
在某个固定开立方体上至少为 $m_f>0$。其尺度 $R$ 的内部包含
一个边长与 $R$ 可比的整数立方体平移 $Q_m+t$。
非负相关给 $V_R\ge m_f^2A_m$；在 SS9 中保留
$\|z\|_\infty\le\lfloor m/2\rfloor$，再用 SS11，得到

$$
c_fR^3\chi_R\le V_R\le C_fR^3\chi_R.
\tag{SS12}
$$

这里的块和比较与历史稿 [M, MS6–MS8] 相同；本文不为该初等方法
另作新颖性主张。

若 $f_R(x)>0$，则 $x$ 和 $f_R$ 的支撑均在尺度 $R$ 的固定有界区域。
因此

$$
\sum_y f_R(y)G(x,y)\le\|f\|_\infty\chi_{C R}
                    \le C_f\chi_R.
\tag{SS13}
$$

结合 SS3、SS12 即得 SS8；若 $f_R(x)=0$ 则 $p_R(x)=0$。
证毕。

这个结论与近对概率
$\nu_R(\|x-y\|_\infty\le\varepsilon R)$ 的估计不同。
SS8 对单端边缘给体积阶反集中；并未证明同一配对的两个端点
在宏观尺度分开。

## 4. 所有近对角源的全尺度误差

对 $r\ge0$，记

$$
E_R(r)=\{\mathbf x:\min_{i<j}\|x_i-x_j\|_\infty\le r\}.
\tag{SS14}
$$

每个 $\ell^\infty$ 球最多含 $(2\lfloor r\rfloor+1)^3$ 个格点。
由 SS6、SS8，

$$
\begin{aligned}
\sum_{\mathbf x\in E_R(r)}\mathfrak D_R(\mathbf x)
&\le12\sum_{\|x-y\|_\infty\le r}p_R(x)p_R(y)\\
&\le12C_fR^{-3}(2\lfloor r\rfloor+1)^3\\
&\le12C_f(2r/R+R^{-1})^3.
\end{aligned}
\tag{SS15}
$$

这对全部 $R\ge R_f$ 成立，且无关于临界指数的输入。特别地：

- 完全重复源的总亏损为 $O_f(R^{-3})$；
- 任意 $r_R=o(R)$ 的近对总亏损趋于零，无须选择 susceptibility
  定义的特殊 $r_R$；
- 固定 $r=\varepsilon R$ 的误差为
  $O_f((\varepsilon+R^{-1})^3)$，因此可先固定 $\varepsilon>0$ 再令
  $R\to\infty$。

定义与方向文档相同的宏观分离集

$$
\mathcal D_R(\varepsilon)
 =\{\mathbf x:\min_{i<j}\|x_i-x_j\|_\infty\ge\varepsilon R\}
\qquad(\varepsilon>0)
\tag{SS16}
$$

和原始电流量

$$
Q_R(\varepsilon)=
\sum_{\mathbf x\in\mathcal D_R(\varepsilon)}
\nu_R(x_1,x_2)\nu_R(x_3,x_4)\,
\mathbb P^{x_1x_2,x_3x_4}
 \bigl(x_1\leftrightarrow x_3\text{ in }n_1+n_2\bigr).
\tag{SS17}
$$

此集上四源互异，所以无需给重合源另定义电流事件。由原始 switching，
以及 SS15 对 SS16 补集的上界，

$$
\boxed{\quad
0\le B_R-2Q_R(\varepsilon)
 \le12C_f(2\varepsilon+R^{-1})^3 .
\quad}
\tag{SS18}
$$

若不事先构造无限体积电流，SS17 也可定义为固定 $R$ 的自由盒
源权重乘连通概率之和的极限。每个乘积由 switching 等于相应
$D_{4,H}/(2V_R^2)$，故这个极限存在，并保留原模型自由盒处方。

**同尺度推论。** 若在明确无界尺度族 $\mathcal R$ 上最终有
$B_R\ge\delta>0$，先固定足够小的 $\varepsilon>0$，再取足够大的
$R_0$，可使 SS18 的右端至多 $\delta/2$。于是

$$
Q_R(\varepsilon)\ge\delta/4,\qquad
R\in\mathcal R,\ R\ge R_0.
\tag{SS19}
$$

反向 $B_R\ge2Q_R(\varepsilon)$ 已包含在 SS18。
因此“同一尺度族正 Binder 下界”与“该尺度族上某个固定宏观分离
窗口具有正原始电流质量”等价。这里没有从比值重归一化推断压力尺度
的方差不塌缩，也没有先假设非高斯场极限。

## 5. 任意被亏损支配的正核与有限体积一致性

设 $H$ 是自由有限盒，$\alpha$ 是任意附加参数，允许其取值集合
依赖 $H$。四个形式源均位于 $H$，并假设逐点

$$
0\le J_{H,\alpha}(\mathbf x)\le A\,D_{4,H}(\mathbf x),
\qquad A<\infty
\tag{SS20}
$$

中的常数不依赖 $H,\alpha,R$。允许四个源剖面
$0\le u_{i,R}\le f_R$。定义

$$
\mathcal J_{H,\alpha,R}
 =V_R^{-2}\sum_{\mathbf x}\prod_{i=1}^4u_{i,R}(x_i)
                       J_{H,\alpha}(\mathbf x),
\tag{SS21}
$$

并用上标 sep 限制到 $\mathcal D_R(\varepsilon)$。
SS4、自由盒单调性 $G_H(x,y)\le G(x,y)$、非负源给每一双坐标投影

$$
\sum_{x_k,x_l}V_R^{-2}\prod_{a=1}^4u_{a,R}(x_a)
J_{H,\alpha}(\mathbf x)
\le2A\,p_R(x_i)p_R(x_j).
\tag{SS22}
$$

故

$$
\boxed{\quad
0\le\mathcal J_{H,\alpha,R}
   -\mathcal J^{\mathrm{sep}}_{H,\alpha,R}(\varepsilon)
\le12AC_f(2\varepsilon+R^{-1})^3.
\quad}
\tag{SS23}
$$

这是在取外盒极限和选择 $\alpha$ 之前已经成立的统一误差。
$V_R$ 始终是原无限自由态的实际方差；并未将其替换成可塌缩的
有限盒方差。

对每个 $H$，分别对完整量和截断量取 $\sup_\alpha$，SS23 给

$$
0\le\sup_\alpha\mathcal J_{H,\alpha,R}
 -\sup_\alpha\mathcal J^{\mathrm{sep}}_{H,\alpha,R}(\varepsilon)
\le12AC_f(2\varepsilon+R^{-1})^3.
\tag{SS24}
$$

因为每个完整量等于对应截断量加一个位于同一区间中的非负误差，
无需两个 supremum 由同一个 $\alpha$ 取得。
随后对两项分别取任意给定自由盒耗尽的 limsup，SS24 仍成立。
所有量由 SS4 支配而有限，因此没有无穷减无穷问题。

## 6. ordinary-fold 旧门槛的具体升级

仅在本节采用历史作者结果 [M, MS3]，不提升其已有证明状态。
保持该稿的原模型、折叠平面、源 $0\le u_R\le w_R$、
原无限态方差 $V_R=\mu(M_{w_R}^2)$、自由外盒 $\Lambda_n$、
allocation law 与每个确定揭示顺序 $\eta$。

其四源 connector 系数满足

$$
0\le i_{n,\eta}(x_1,x_2\mid x_3,x_4)
\le\frac{3}{4b_{\mathrm{fold}}(\beta_c)}
       D_{4,\Lambda_n}(x_1,x_2,x_3,x_4),
\tag{SS25}
$$

其中 $b_{\mathrm{fold}}(\beta_c)>0$ 是旧稿 OF4 的有限能量常数，
与本稿方差归一化 $b_R$ 没有关系。MS3 明确保留重复形式标签。
该稿

$$
\Gamma_R=\limsup_n\max_\eta I_{n,R,\eta}/V_R^2
\tag{SS26}
$$

及其原 source expansion MS2 正好满足 SS20–SS24，取
$f=w$、$u_{i,R}=u_R$、
$A=3/[4b_{\mathrm{fold}}(\beta_c)]$。
于是，在相同次序下定义宏观分离版本，

$$
\boxed{\quad
0\le\Gamma_R-\Gamma_R^{\mathrm{sep}}(\varepsilon)
\le\frac{9C_w}{b_{\mathrm{fold}}(\beta_c)}
       (2\varepsilon+R^{-1})^3.
\quad}
\tag{SS27}
$$

这个结果把旧 MS13 的 $\chi_{\varepsilon R}/\chi_R$ 误差换成
可统一趋零的宏观体积误差。旧稿 §5 及 navigation 登记的
astra-e-gap-all-scale-macroscopic-connector-removal
所缺的“另一种保留固定正宏观分离的方法”由此支付。
原边界 allocation、共同揭示过去、核的正性、源权重及优化次序均保留。

若以后证明 $\liminf_{R\in\mathcal R}\Gamma_R>0$，
SS27 即在该同一尺度族给某个固定 $\varepsilon>0$ 的正分离 connector。
目前本文既未证明这一前提，也未给 $\Gamma_R$ 对 $B_R$ 的反向比较。
旧稿的
$\delta_R=-\kappa_4(M_{w_R})/(2V_R^2)\ge
4b_{\mathrm{fold}}(\beta_c)\Gamma_R$
继续保持其原有方向。

## 7. 双坐标投影与固定分离探针

### 7.1. 单个正子序列的分离探针

把 $\mathfrak D_R$ 推到缩放坐标 $\mathbf x/R$，视为紧集
$(\operatorname{supp}f)^4$ 上的非负有限测度。同样将 $p_R$ 推到
$x/R$。SS8 表明 $p_R$ 的任意弱极限 $\pi$ 都具有 Lebesgue
密度，且 $d\pi/du\le C_f$：对每个非负紧支连续 $\varphi$，

$$
\int\varphi\,d\pi
\le C_f\lim_{R\to\infty}R^{-3}\sum_x\varphi(x/R)
=C_f\int_{\mathbb R^3}\varphi(u)\,du.
\tag{SS28}
$$

由 $0\le B_R\le2$，亏损测度可取弱收敛子序列。
这里上界来自 $\mu(\Phi_R(f)^4)\ge
\mu(\Phi_R(f)^2)^2=1$，下界来自 SS4。
沿同时使 $p_R\Rightarrow\pi$ 的子序列，若
$\mathfrak D_R\Rightarrow\mathfrak D$，SS6 给每个双坐标投影

$$
(\mathrm{pr}_{ij})_\#\mathfrak D\le2\,\pi\otimes\pi,
\qquad
\frac{d(\mathrm{pr}_{ij})_\#\mathfrak D}{du\,dv}
\le2C_f^2.
\tag{SS29}
$$

证明只需对双坐标上的非负连续函数测试 SS6，再用紧支测度乘积的
弱收敛。因此任一部分对角 $u_i=u_j$ 的 $\mathfrak D$ 质量均为零。
这比仅删除完全重复格点更强：四点亏损的连续极限不能把质量藏在
任何两个坐标碰撞的接触集上。

若该子序列上 $B_R\to B>0$，则 $\mathfrak D(1)=B$。
其支撑包含一个四个坐标两两不同的点。可选两两闭包分离的有界开集
$U_1,\ldots,U_4$，以及非负
$\psi_i\in C_c^\infty(U_i)$，使

$$
\int\prod_{i=1}^4\psi_i(u_i)\,d\mathfrak D(\mathbf u)>0.
\tag{SS30}
$$

例如先取支撑中的非对角点，选足够小的积邻域，再在仍有正质量的
更小积邻域上令各 $\psi_i=1$。
令 $g_i=f\psi_i$，则这些是固定、非负、支撑两两分离的光滑探针，
并且用同一 $b_R$，

$$
\lim_R
\bigl[-\kappa_4(\Phi_R(g_1),\ldots,\Phi_R(g_4))\bigr]
=\int\prod_i\psi_i\,d\mathfrak D>0.
\tag{SS31}
$$

此极限由测度弱收敛直接得到，不先使用场收敛。其量词是一个共同
子序列和一组固定分离探针。若输入是同尺度族的统一正下界，
下小节可构造同一固定四探针覆盖整个尺度族。场紧性、全部混合矩
与最终场的识别由同单元 field-interface 稿接入。

### 7.2. 用平移复制构造全尺度单一四探针

上一小节从一个正子序列选探针。这里给一个更强的固定探针构造：
对于每个固定 $\varepsilon>0$，存在四个非负
$g_i\in C_c^\infty(\mathbb R^3)$，其支撑两两有正距离，以及
$C_{f,\varepsilon}<\infty$，使全部充分大的实尺度满足

$$
\boxed{\quad
-\kappa_4(\Phi_R(g_1),\ldots,\Phi_R(g_4))
\ge B_R-12C_f(2\varepsilon+R^{-1})^3
       -C_{f,\varepsilon}R^{-1}.
\quad}
\tag{SS32}
$$

这些 $g_i$ 的支撑允许是有限个分离小区域的并集；本文不将它们称为
四个单独的连通盒。每个平移副本始终使用 SS2 的同一 $b_R$，
不按副本或 $g_i$ 的方差另行归一化。

**第一步：固定有限的分离探针组。**
以下距离与直径均取 $\ell^\infty$ 范数。
取 $K=\operatorname{supp}f$ 的一个有限光滑非负单位分解
$\{\theta_\alpha\}_{\alpha=1}^m$，使
$\sum_\alpha\theta_\alpha=1$ 于 $K$ 的邻域，且每个
$h_\alpha=f\theta_\alpha$ 的支撑直径至多 $\varepsilon/4$。
于是 $\sum_\alpha h_\alpha=f$，所有 $h_\alpha\ge0$。

令 $\mathcal I$ 为全部有序四指标
$j=(\alpha_1,\ldots,\alpha_4)$，要求四个
$\operatorname{supp}h_{\alpha_i}$ 两两距离至少 $\varepsilon/2$。
写 $h_{j,i}=h_{\alpha_i}$，并记

$$
\mathcal F_R(a_1,\ldots,a_4)
=-\kappa_4(\Phi_R(a_1),\ldots,\Phi_R(a_4)).
\tag{SS33}
$$

若 $u_i$ 两两距离至少 $\varepsilon$，且
$\prod_i h_{\alpha_i}(u_i)>0$，这些支撑的两两距离至少
$\varepsilon-2(\varepsilon/4)=\varepsilon/2$。
故在这样的四元组上，所有非零单位分解项都属于 $\mathcal I$。
逐点 $D_4\ge0$ 及 SS18 因而给

$$
\sum_{j\in\mathcal I}
 \mathcal F_R(h_{j,1},\ldots,h_{j,4})
\ge B_R-12C_f(2\varepsilon+R^{-1})^3.
\tag{SS34}
$$

有限组本身只给每个 $R$ 上的某个组有质量，不能仅靠抽屉原理把
同一组的 limsup 升级为全部尺度的 liminf。以下平移复制把所有组
同时装进同一个固定四探针。

**第二步：固定物理平移的统一误差。**
同单元 [field-interface.md](field-interface.md) 的 FI7 已在
同一方差归一化下给
$\|\Phi_R(a)\|_p\le C_{p,f,N}q_N(a)$，
其中 $q_N(a)=\sup_u(1+|u|)^N|a(u)|$、$N>3$，并允许测试随 $R$
改变。FI2–FI7 的证明不使用本小节。对中心化变量用 Hölder 与
四阶累积量的三个配对项，得到

$$
|\mathcal F_R(a_1,\ldots,a_4)|
\le C_{f,N}\prod_{i=1}^4q_N(a_i).
\tag{SS35}
$$

此估计不要求 $a_i$ 同号。它仅由 FI7 的 $p=4$ 情形得到，
因此用多线性望远镜求和可控制各腿测试的微小改变。

对固定 $t\in\mathbb R^3$，记
$(\tau_ta)(u)=a(u-t)$，取整数向量 $z_R$ 满足
$\|z_R-Rt\|_\infty\le1$。对固定光滑紧支 $a$，

$$
q_N(\tau_ta-\tau_{z_R/R}a)\le C_{a,t,N}/R.
\tag{SS36}
$$

原自由态的整数平移不变性给同一四腿共同平移的精确等式

$$
\mathcal F_R(\tau_{z_R/R}a_1,\ldots,\tau_{z_R/R}a_4)
 =\mathcal F_R(a_1,\ldots,a_4).
\tag{SS37}
$$

SS35–SS37 因而给

$$
\left|
\mathcal F_R(\tau_ta_1,\ldots,\tau_ta_4)
-\mathcal F_R(a_1,\ldots,a_4)
\right|\le C_{\mathbf a,t}/R.
\tag{SS38}
$$

这是全尺度有限 $R$ 的误差，不以场极限的平移不变性为前提。

**第三步：把有限组拼成一个四探针。**
为每个 $j\in\mathcal I$ 选固定平移 $t_j$，使
$K+t_j$ 彼此具有正距离。例如沿一条坐标轴放置足够远的有限个副本。
令

$$
g_i=\sum_{j\in\mathcal I}\tau_{t_j}h_{j,i},
\qquad i=1,2,3,4.
\tag{SS39}
$$

同一 $j$ 内四个支撑相距至少 $\varepsilon/2$，不同 $j$ 的整个
支撑群又彼此分离，所以四个固定 $g_i$ 的支撑两两有正距离。
它们是非负、光滑、紧支的有限和。

将 $\mathcal F_R(g_1,\ldots,g_4)$ 多线性展开。每个项都是非负源
与 $D_4\ge0$ 的求和，故可仅保留四腿都来自同一 $j$ 的项：

$$
\begin{aligned}
\mathcal F_R(g_1,\ldots,g_4)
&\ge\sum_{j\in\mathcal I}
 \mathcal F_R(\tau_{t_j}h_{j,1},\ldots,\tau_{t_j}h_{j,4})\\
&\ge\sum_{j\in\mathcal I}
 \mathcal F_R(h_{j,1},\ldots,h_{j,4})
 -C_{f,\varepsilon}/R.
\end{aligned}
\tag{SS40}
$$

有限组上的 SS38 常数之和吸收到 $C_{f,\varepsilon}$。
结合 SS34 得 SS32。没有将不同副本的自旋或电流假设为独立；
跨副本混合项的非负性恰好使保留同组项合法。

若 $\mathcal I$ 为空，则 SS34 的右端非正，结论可用四个零测试理解。
在应用正 Binder 下界并取充分小 $\varepsilon$ 时，SS34 保证
$\mathcal I$ 非空，SS32 也保证四个最终测试均非零。

**全尺度正下界推论。**
若在无界尺度族 $\mathcal R$ 上最终有 $B_R\ge\delta>0$，
先令 $12C_f(2\varepsilon)^3<\delta/4$，再增大 $R_0$ 支付
$R^{-1}$ 误差，则同一个固定四探针满足

$$
\mathcal F_R(g_1,\ldots,g_4)\ge\delta/2,\qquad
R\in\mathcal R,\ R\ge R_0.
\tag{SS41}
$$

因此不仅每个场切线分别存在某组分离测试；同一组固定测试即可见证
该尺度族的全部切线。仍未证明的输入是原 $B_R$ 的正下界。
本构造给四个支撑两两分离、允许有限不连通分量的测试，
没有证明可将它们各自限制在一个预先指定的单独宏观盒内。


## 8. 失败路线与仍缺的估计

直接用
$D_4\le2G(x_1,x_2)G(x_3,x_4)$ 去删
$\|x_1-x_2\|\ll R$，会留下
$\chi_{\varepsilon R}/\chi_R$。Duminil-Copin–Panis 的三维
$\eta\le1/2$ 结论 [P2, Theorem 1.5] 明确以指数存在为前提，
不能把它当作全尺度纯幂来支付该比率。本文不再追逐这个不必要的
更强两点断言，而是使用 SS4 的另一个合法配对。

已完成的是：有限图的对称配对投影界、原无限态全尺度单端反集中、
原四点亏损与被其支配核的统一宏观源剥离，以及非零亏损不能退化为
部分对角接触项的结论。

尚缺的核心原模型估计仍是
$B_R$ 或 $Q_R(\varepsilon)$ 在指定无界尺度族上的严格正下界，
或者正 pin 非线性预算。SS18 没有提供这个下界。
固定纯幂、全序列唯一性、完整 OS 条件、分离点光滑性和 Möbius
协变亦未在本文证明。对其他模型、高维或高温态同样成立的源剥离
定理，本身不能选择三维非高斯分支。

## 来源

- [P1] M. Aizenman and H. Duminil-Copin,
  *Marginal triviality of the scaling limits of critical 4D Ising and
  $\phi_4^4$ models*, arXiv:1912.07973v4，
  §3.2，(3.11)。采用的是任意有限零场铁磁图上的原两电流恒等式，
  不是四维高斯结论：
  <https://arxiv.org/html/1912.07973v4#S3.SS2>。
- [P2] H. Duminil-Copin and R. Panis,
  *New lower bounds for the (near) critical Ising and $\varphi^4$
  models' two-point functions*, arXiv:2404.05700v2，
  Theorem 1.5。仅用于说明没有采用的指数前提：
  <https://arxiv.org/html/2404.05700v2>。
- [M] Phase 1，Ising 3.3.1，
  *Removing near source quadruples from the ordinary-fold certificate*，
  在固定提交 ad44e35149b82033b1705c47aabe30227b469c73 全文读取；
  Git blob 7561d5417e1bf8fe1140139ada40ab6290694c3d。
  使用 MS3 的有限 connector 支配和 MS2、MS12 的原定义；
  对照 MS6–MS8 的块和证明与 §5 的明确缺口。
- [S] Phase 1，Ising 3.3.10，
  *First-pair histories and the physical four-point deficit*，
  同一固定提交，Git blob
  eb56daf5ed8006712e83bbf71421c4c724e27535，
  §4–5、SP10 与 SP18。该稿支付完全重复源的 $O(a^3)$ 误差，
  保留其 M0 前提；本文的宏观近对剥离不以其 M0 为输入。

[M]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ordinary-fold-mesoscopic-source-separation.md
[S]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md

