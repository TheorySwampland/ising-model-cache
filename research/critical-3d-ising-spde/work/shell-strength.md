# 带噪壳观测在发散强度上的线性预测

2026-11-30，作者推导。取原零场临界自由态，固定有界宏观壳 $S$、非负光滑紧支撑源 $u$ 与题面归一化。记 $N=R^3$、$b=[\operatorname{Var}M_R(\varphi)]^{-1/2}$、$a=b^2N\asymp\chi_R^{-1}$、$D_R=3-EY_R^4$、$U=bM_R(u)$。在 $S_R$ 中以概率 $p$ 独立保留原自旋，每个保留符号独立通过保真系数 $r$ 的二元对称通道。它包括[运行中热浴未更新格点的带噪观测](shell-relaxation.md)。设 $q=pr^2<1$，强度 $T=-a^{-1}\log(1-q)$。稀疏时 $T\asymp pr^2\chi_R$。记 $\mathscr E_R(p,r;U)$ 为观察全部数据的条件均值相对于最佳线性预测多解释的方差。

在轴向历史最大值给出的 SQ 尺度，对于任意 $T\ge1$，

$$
 0\le \mathscr E_R(p,r;U)\le C_{u,S,\varphi}\,T^5\log(2+T)D_R^{2/3}. \tag{1}
$$

故在假定 $D_R\to0$ 的这类记录上，$T=D_R^{-\alpha}$、$0<\alpha<2/15$ 的每个强度仍使非线性增益趋零。逆向看，若同一记录在 $T\ge1$ 的实际带噪观测已有固定正增益，则 $D_R\ge cT^{-15/2}[\log(2+T)]^{-3/2}$。对于不满足 SQ 形状的尺度，文末给出依赖真实四点函数的另一显式发散窗口。

## 稀疏带噪符号的线性解释方差

写 $Z_i=I_i\xi_i\sigma_i$，其中 $I_i\sim\mathrm{Bern}(p)$、$E\xi_i=r$。零值同时编码掩码。以 $G$ 表示原二点，$F_i=E[U\sigma_i]$。则 $\operatorname{Cov}(U,Z)=pr F$，$\operatorname{Cov}Z=p[(1-q)I+qG_{SS}]$，故只取确定性系数的线性解释方差为

$$
 Q_{\rm lin}(q)=qF^{\mathsf T}[(1-q)I+qG_{SS}]^{-1}F. \tag{2}
$$

它恰等于概率 $q$ 报告完美自旋时的相同线性基准。对真实方差后验，[逐点置换式 (2)](shell-relaxation.md)给 $P_{\rm obs}\le P_{\rm pin}(q)$，其中 $P$ 表示非线性条件均值所解释的方差。因此 $\mathscr E_R\le P_{\rm pin}(q)-Q_{\rm lin}(q)$。允许线性系数依赖整个掩码或独立的时钟记录，仍有此上界。对两枚源的有符号额外协方差取绝对值后，可用两个方差增益的几何均值上盖。退化的 $p=0$ 或 $r=0$ 直接给零增益。

## 真空分量清除的实际平方变差

取含所有源的有限自由外盒。在壳每个点以速率 $a$ 查询，命中存活双真空电流分量就整体清除，余图记 $H_t$，删点行列补零。对 $w=bu(\cdot/R)$ 或 $w=s=b\mathbf1_{S_R}$ 定义 $f_t^w=\sqrt a\,(G_{H_t}w)|_{S_R}$ 和 $K_t=aG_{H_t,SS}$，缺省 $f=f^w$ 指目标源。令 $\ell_t$ 为目标源零场方差相较初图的下降，$\mathcal D=-\kappa_4$ 为原四点张量。用原无限态定义

$$
 B_R=a^2\!\sum_{y,z\in S_R}G(y-z)
 \big[\mathcal D(w,w,e_y,e_z)+\mathcal D(s,s,e_y,e_z)\big]. \tag{3}
$$

文中的有限图估计使用同图的 $B_{R,H}$，在固定 $R$ 先耗尽外盒即收敛至 (3)。完整分量换源、后验预测夹逼以及预报前时刻可测系数的矩阵跳跃界给

$$
\begin{aligned}
 dK_t&=-K_t^2dt+d\mathsf M_t,& df_t&=-K_tf_tdt+d\mathsf N_t,\\
 E\ell_T&=E\int_0^T\!\|f_t\|_2^2dt,& E\sum_{0<t\le T}(\|\Delta f_t\|_2^2+\|\Delta f_t^s\|_2^2)&\le TB_{R,H},\\
 \|\Delta K_t v\|_2&\le\sqrt N\|v\|_\infty\|\Delta f_t^s\|_2,&\quad P_{\rm pin}(q)&\le E\ell_T .
\end{aligned} \tag{4}
$$

矩阵跳跃逐项非正，且 $\Delta K_t\mathbf1_{S_R}=\sqrt N\Delta f_t^s$，故第三行逐跳成立。$K_t$ 正半定，行和、算子范数和 $\sqrt N\|f_t\|_\infty$ 均由固定常数上盖。写 $Q_0(t)=t f_0^{\mathsf T}(I+tK_0)^{-1}f_0$；(2) 等于 $Q_0((e^{aT}-1)/a)\ge Q_0(T)$。从而只需上盖 $E\ell_T-Q_0(T)$。[三维体窗的清除、平方变差与自旋夹逼](../../critical-3d-ising-lorentzian/work/volume-mask-prediction.md) · [有限图清除公式 (5)、(6)、(25)–(27)](https://github.com/TheorySwampland/ising-model/blob/18cfbfb38e5737cf6ed73278376a59634ab1a7a2/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-covariance-flow.md)

## 三维 SQ 尺度上的幂次窗口

这些记录在固定几何所需的 $|z|_\infty\le C_0R$ 内满足 $G(z)\le C h[R/(1+|z|_\infty)]^{3/2}$，$h=\chi_R/N$。对两种正源 $w$，原势 $\sup_{S_R}Gw\le Cb\chi_R\le C\sqrt h$。还有 $\mathcal D(w,w,w,e_y)\le C D_R/(bN)\le CD_R\sqrt h$，对 $y\in S_R$ 一致。事实上把 $y$ 同所有源一起平移到固定格块中各个 $y'$，用一枚 $b$ 倍的紧支撑正包络上盖所有平移源，在格块上包络至少为 $b$。对 $\asymp N$ 个 $y'$ 求和即得；包络的四点量由固定个探针正平台的平移覆盖与正锥三角不等式上盖于 $CD_R$。同一上盖也给 $b^2\sum_{y,z\in S_R}\mathcal D(w,w,e_y,e_z)\le CD_R$。[二点历史记录 WC4–WC6](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md) · [紧支撑的单根四点预算](https://github.com/TheorySwampland/ising-model/blob/18cfbfb38e5737cf6ed73278376a59634ab1a7a2/research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss.md#compact-source-plateau)

固定配对 $(w,e_y)$ 的四点型正半定。Cauchy–Schwarz 及重复格点恒等式 $\mathcal D(e_z,e_z,w,e_y)=2(Gw)(z)G(z-y)$ 给

$$
 \mathcal D(w,w,e_y,e_z)\le C\sqrt{D_Rh\,G(z-y)}. \tag{5}
$$

在 $1+|y-z|_\infty\le\rho R$ 用 (5) 和 $\sum_{1+|d|_\infty\le\rho R}G(d)^{3/2}\le C N h^{3/2}\rho^{3/4}$；若 $\rho R<1$ 此和为空。在外部用 $G(z-y)\le Ch\rho^{-3/2}$ 与上面的总四点预算。因 $a\asymp(Nh)^{-1}$，有

$$
 B_R\le C\big[\sqrt{D_R}\,\rho^{3/4}+D_R\rho^{-3/2}\big]\le C D_R^{2/3},\qquad \rho=\min(1,D_R^{2/9}). \tag{6}
$$

固定配对正性以及两种逐对四点界在原图上使用。清除以后仅调用 (4) 的退火界，不要求余图仍有平移对称性。[固定配对四点正性，§1](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)

向后看剩余强度 $\tau=T-t>0$，以跳前 $K,f$ 定义 $\beta_\tau=(K+\tau^{-1}I)^{-1}f$。真实余图的增广协方差正半定，给 $f\in\operatorname{Ran}K$、$f^{\mathsf T}K^+f\le\operatorname{Var}_{H_{t-}}U\le C$。由谱演算 $\|\beta_\tau\|_2\le C\sqrt\tau$。为控制其坐标，令 $\rho=c(1+\tau)^{-2/3}$，按 $1+|i-j|_\infty\le\rho R$ 拆 $K=K_{\rm near}+K_{\rm far}$。余图逐项由原图上盖，故 $\|K_{\rm near}\|_{\infty\to\infty}\le C\rho^{3/2}\le (2\tau)^{-1}$。远区逐行平方和至多 $C N^{-1}\log(2+1/\rho)$，因为 $a^2G(d)^2\le C N^{-1}(1+|d|_\infty)^{-3}$。当 $\rho R<1$ 时全行的对数至多 $C\log(2+1/\rho)$，同一界适用。将 $\beta_\tau=\tau(f-K\beta_\tau)$ 的近区项吸收到左边，得到

$$
 \sqrt N\|\beta_\tau\|_\infty\le C\tau\big[1+\sqrt{\tau\log(2+\tau)}\big]. \tag{7}
$$

有限图的向后平方配方恒等式为

$$
 E\ell_T-Q_0(T)=E\sum_{0<t<T}\big\|(K_t+(T-t)^{-1}I)^{-1/2}
 [\Delta f_t-\Delta K_t\beta_{T-t}]\big\|_2^2 . \tag{8}
$$

左乘逆平方根取跳后矩阵，$\beta$ 取跳前。其算子范数至多 $\sqrt T$。由 (4)、(7) 得右侧至多 $C T^2(1+T^3\log(2+T))B_{R,H}$。固定 $R,T$ 耗尽自由外盒，再用 (6)，即证 (1)。有限图恒等式对任意查询集与正目标方差同次缩放。[有限图向后公式 (52)、(56)、(58)](https://github.com/TheorySwampland/ising-model/blob/18cfbfb38e5737cf6ed73278376a59634ab1a7a2/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-covariance-flow.md)

## 一般体窗的显式慢强度

仅用 (4) 的行和与平方变差，任意 $T\ge1$、整数 $m\ge1$ 都有

$$
 \sup_{0\le t\le T}\big(E\ell_t-Q_0(t)\big)
 \le C(1+T)^4\big[e^{Cm}\sqrt{B_R}+e^{-cm/\sqrt{1+T}}\big]. \tag{9}
$$

此处左侧按固定 $R$ 耗尽外盒理解。于是凡 $B_R\to0$，任何满足 $T_R\to\infty$ 和 $\sqrt{T_R}\log(2+T_R)=o(\log(1/B_R))$ 的强度都使增益趋零，例如 $T_R=\log(1/B_R)$。取 $m$ 为足够小的常数倍 $\log(1/B_R)$ 即得。已有三维体窗的近远分解保证，沿每条原归一化高斯子列，只要极限协方差测度在位置差原点没有原子，就有 $B_R\to0$。在有原子的序列，(3) 本身仍是足够条件。[接触质量与平方变差 (3)–(8)](../../critical-3d-ising-lorentzian/work/volume-mask-prediction.md)

证明 (9)。在有限盒写 $X_s=K_s(I+sK_0)-K_0$、$Y_s=f_s+sK_sf_0-f_0$。前者作用在确定向量 $v$ 后，随机方程的漂移为 $-K_sX_sv$，噪声为 $d\mathsf M_s(I+sK_0)v$；后者的漂移为 $-K_sY_s$，噪声为 $d\mathsf N_s+s\,d\mathsf M_s f_0$。初值均为零，漂移对范数平方的贡献非正。按 (4) 的跳跃界，以 $\|X\|_{L^2}= (E\|X\|_2^2)^{1/2}$ 记随机向量范数，则

$$
 \|X_s v\|_{L^2}\le C\sqrt{s}(1+s)\sqrt{B_{R,H}}\sqrt N\|v\|_\infty,
 \qquad \|Y_s\|_{L^2}\le C\sqrt{s}(1+s)\sqrt{B_{R,H}} .
$$

取固定 $C_0>0$ 上盖行和。对每个 $s\le T$ 用次数 $m$ 的多项式 $P_{m,s}$ 在 $[0,C_0]$ 上逼近 $(1+sx)^{-1}$，误差至多 $2e^{-cm/\sqrt{1+T}}$，且多项式绝对值至多三。具体在 $y\in[1,1+sC_0]$ 上用 $(1-L_{m+1}(y))/y$，其中 $L_{m+1}$ 是把该区间线性映到 $[-1,1]$ 的 Chebyshev 多项式除以其在 $y=0$ 的值。标准双曲余弦公式给上述误差；$s=0$ 用常数一。再将 $P_{m,s}$ 按固定 $[0,C_0]$ 的 Chebyshev 基展开，系数绝对值至多六。由 $\|2K_0/C_0-I\|_{\infty\to\infty}\le3$ 和三项递推，次数 $j$ 的基矩阵行和范数至多 $7^j$，因此 $\sqrt N\|P_{m,s}(K_0)f_0\|_\infty\le Ce^{Cm}$。多项式逼近的余项则在谱算子范数中估计，使用 $\|X_s\|_{2\to2}\le C(1+T)$。

利用 $K_s-K_0(I+sK_0)^{-1}=X_s(I+sK_0)^{-1}$ 和 $f_s-(I+sK_0)^{-1}f_0=Y_s-sX_s(I+sK_0)^{-1}f_0$，得到其在每个时刻的均方界。最后 $Q_0(t)=\int_0^t\|(I+sK_0)^{-1}f_0\|_2^2ds$，且两种被积向量的空间范数一致有界。积分得 (9)，时间上确界位于期望以外。

## 将真实屏蔽与同一尺度的二点预算合并

完整壳的固定正交叉增益已在 $p_*>1$ 的特定方差记录上证明。SQ 记录与该方差记录可能不同。为合并两种估计，固定足以容纳壳差集的 $C_0$，在每一尺度定义

$$
 A_R=1\vee\max_{|z|_\infty\le C_0R}\frac{G(z)}h\left(\frac{1+|z|_\infty}{R}\right)^{3/2}.
$$

重作 (5)–(7)，(6) 的两项分别多出 $A_R^{3/2},A_R$，取 $\rho=\min(1,(D_R/A_R)^{2/9})$ 得 $B_R\le C A_R^{4/3}D_R^{2/3}$。(7) 的近区半径用 $c[A_R(1+\tau)]^{-2/3}$，远区行的二范数为 $C N^{-1/2}A_R\sqrt{\log(2+A_R(1+\tau))}$。故所有尺度均有

$$
 \mathscr E_R(p,r;U)\le C A_R^{10/3}T^5\log(2+A_RT)D_R^{2/3},\qquad T\ge1. \tag{10}
$$

在上述完整壳方差记录中取 $q_R\to0$，令 $q_R\chi_R\to\infty$。若齐次零场的亚临界 Simon–Lieb 锐长度满足 $L(\beta_c-cq_R)=o(R/\log R)$，则相同数据使内外两份预测的交叉增益大于固定正常数。这里 $c>0$ 固定取小，以计入误码和比较降温的常数。证明沿用热浴壳观测的两步。首先在壳内深部随机真钉的密度至少比较到 $v_*q_R$，降温的键强至多 $\beta_c-cq_R$。从壳面出发在降温区迭代射出和至多 $1/4$、半径至多 $L$ 的见证，归一化内外平均剩余协方差至多 $C R^C\exp(-c'R/L)=o(1)$。其次，对任一固定光滑壳内线性统计，读数 $Z_i/(pr)$ 无偏，额外方差至多 $C a/q_R=o(1)$。完整微观最优壳回归可用固定光滑壳源以任意精度逼近，而对带噪符号线性读数在给定原自旋后取条件平均只会得到壳上线性统计。这样两份最优线性投影都收敛到原完整壳投影，已知完整壳的正交叉增益得以保留。允许依赖掩码的系数时亦然。[原格的正交叉增益](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md) · [方差记录](../../critical-3d-ising-lorentzian/work/trace-variance-scale.md) · [真钉降温与光滑壳读数 (2)–(6)](shell-relaxation.md)

于是 (10) 对两源和 Cauchy–Schwarz 在这些**同一尺度**上给出原探针的下界

$$
 D_R\ge c' A_R^{-5}T_R^{-15/2}[\log(2+A_RT_R)]^{-3/2},\qquad T_R=-a^{-1}\log(1-q_R). \tag{11}
$$

例如在 $p_*=3/2$ 分支，已有全尺度 $G(x)=|x|^{-3/2+o(1)}$ 与 $L(\beta_c-t)=t^{-2/3+o(1)}$。前者给 $\chi_R=R^{3/2+o(1)}$ 和 $A_R=R^{o(1)}$，因为可先取任意固定的幂次容差对所有位移求最大值。取任意固定 $0<\epsilon<1$，令 $q_R=R^{-3/2+\epsilon}$。此时 $T_R=R^{\epsilon+o(1)}$、$R/L=R^{2\epsilon/3+o(1)}$。可同时使热浴未刷新概率 $p=\sqrt{q_R}$ 及传感器保真度平方 $r^2=\sqrt{q_R}$ 趋零。令 $\epsilon$ 任意小，(11) 给 $D_R\ge c_\delta R^{-\delta}$，对每个 $\delta>0$ 及该方差记录的充分大尺度成立。端点分支已有另一条原电流证明，为指定的远距四盘响应给出同样的次幂量级。这里通过原态的带噪预测获得 (10)–(11)，并保留了真实的二点形状系数。现有强度窗口仍容许 $D_R\to0$；在对原问题足够的尺度上，尚缺与弱强度高斯化窗口重合的正屏蔽。[端点热、磁尺度与四盘结果 (1)、(15)](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)
