# 等协方差四次轨道的正窗口与外壳费用

在三维最近邻零场 Ising 的精确临界点取有限自由盒 $\Lambda$。整图的原二点矩阵记为 $C$，固定非负光滑磁窗 $a_x=\varphi(x/R)$，令 $v=a^{\mathsf T}Ca$、$Y=a\cdot X/\sqrt v$、$h=Ca/\sqrt v$。调节完整的二次作用，使打开四次势时全协方差始终为 $C$。所测的量是 $T=3-EY^4$。以下的局部插值也从这同一张整图出发，最终可接回该图的原硬自旋。[原轨道与端点，式 (9)–(12)](../../critical-3d-ising-free-tangent/work/block-quartic-flow.md)

令 $G$ 为无限自由态二点，$q(r)=G(re_1)$，$\chi_R=\sum_{|x|_\infty\le R}G(x)$，$b_R=\chi_R/R^3$，$J_R=R^3b_R^2$，$p_*=\liminf[-\log q(r)]/\log r$。在 $p_*<3/2$ 的严格增长记录上，可在固定比例的完整原自由盒中证明整段 $0\le\lambda\le c/\chi_R$ 都有正响应，归一四点实际累积 $\asymp b_R$。若能在该盒的硬端保住正常数，原无限态的四点直接继承固定份额。另一种体积次序让外盒先耗尽，此时每个固定阶的外壳费用可由一个原二点壳和从两侧夹住。二阶在 $1<p_*<3/2$ 的一列尺度上恰付 $J_R^2$。

## 起点的曲率

用 $E$ 表示开有四次势的站集，先取 $E=\Lambda$ 或包含 $\mathrm{supp}\,a$ 的 $E=U$。写

$$
 L_E=\sum_{i\in E}h_i^4,\qquad
 B_E=\sum_{i,j\in E}h_i^2 C_{ij}^2 h_j^2,\qquad
 M_E^2=\sum_{i,j\in E}C_{ij}^4 .
$$

固定图，目标二点的对角为一。高斯端的四次势扣掉二次式及常数后为 $Q=\sum_{i\in E}H_4(X_i)$，$H_4(x)=x^4-6x^2+3$。二阶的调节仍是二次式，对 $H_4(Y)$ 正交。$H_4(Y)$ 的四条腿在两枚四次顶点间各分两条，其余两对横跨两顶点。共 $4!\binom42^2\,2!=1728$ 种。于是

$$
 T_E'(0)=24L_E,\qquad T_E''(0)=-1728B_E. \tag{1}
$$

令 $u_i=C^{1/2}e_i$、$w=C^{1/2}a/\sqrt v$，则 $\|w\|=1$、$h_i=\langle w,u_i\rangle$。$B_E$ 是 $\sum_{i\in E}h_i^2 u_i\otimes u_i$ 的 Hilbert–Schmidt 范数平方，与 $w\otimes w$ 的内积为 $L_E$。故 $B_E\ge L_E^2$，二阶与一阶相当的参数为 $L_E/(36B_E)$。这只是两项的交会位置。旧稿另有实参数方程，给出了磁化在知道三个剩余场读数之后的条件偏离，边际磁化还需控制它和剩余场的相关。[已知全图二阶系数、条件律与骨架，式 (3)–(9)、(15)–(17)](../../critical-3d-ising-spde/work/fixed-covariance-window.md)

## 窗内的全部固定阶

若只在 $U$ 开势，先在 $U$ 上按 $C_{UU}$ 解同一匹配问题，再取

$$
 X_{\Lambda\setminus U}=C_{\Lambda\setminus U,U}C_{UU}^{-1}X_U+Z,
$$

其中 $Z$ 与 $X_U$ 独立，取以 Schur 补为协方差的中心高斯。此联合律有指定的全协方差，其密度仅在 $U$ 含原四次势，其余作用均为二次式。可随后在 $\Lambda\setminus U$ 把剂量从零连续加到 $U$ 的剂量，再沿全体共同的参数通往原 Ising。补开外站时的正参数方程仍由严格凸的二次参数对偶给出，在零端由上述条件高斯解单侧延拓。

取 $3/2<\alpha<3-p_*$ 的内侧严格记录，满足 $\chi_s\le C(s/R)^\alpha\chi_R$ 于 $1\le s\le R$、$\chi_{2R}/\chi_R\ge2^\alpha$ 及 $J_R\gtrsim R^{2\alpha-3}$。在这条列，$\sup_{i\in U}\sum_{j\in U}C_{ij}^2\lesssim J_R$，$\sup_{i\in\Lambda}h_i^2\lesssim b_R$，$L_U\asymp J_R$。前一项由内壳求和，后两项用 $v\asymp R^3\chi_R$、源的紧支撑及正平台。每个 $R$ 先耗尽自由盒到所需二点精度，其后上界用 $C_{ij}\le G(i-j)$，下界在平台的内盒保留。$G(x)\le q(|x|_\infty)$ 与 $\chi_{2R}-\chi_R$ 还给 $q(R)\asymp b_R$。固定倍数的窗只改变常数。[严格记录及近对角的磁平方和，式 (4)](../../critical-3d-ising-free-tangent/work/block-quartic-flow.md) · [记录的选择，式 (8)](../../critical-3d-ising-free-tangent/work/shell-thermal-response.md)

写 $c_{m,E}=[\lambda^m]T_E$，含 Taylor 阶乘。固定全二点的骨架展开给 $(-1)^{m+1}c_{m,E}\ge0$。在一张连通四点图中，将四条外腿接到同一标点，得到 $m+1$ 个四价点的闭图。每个非空真顶点集的边割至少为四。这也可从普通连通 Wick 图理解。内部顶点集若只有两条边通向外部，便是一枚二腿插入，相交的两个此类集的并仍有二边割，这是割大小的次模性与偶度的结果。把极大插入收进完整传播子后，固定协方差使每条传播子恰为 $C$。旧稿已从固定协方差的 Lin–Lindsey 展开取得这一有号骨架及其中的双线环。对 $U$ 使用该结论可直接在 $C_{UU}$ 的有限维模型做。[原稿的骨架与环图下界，式 (15)](../../critical-3d-ising-spde/work/fixed-covariance-window.md) · [Lin–Lindsey 定理 4.1](https://arxiv.org/abs/1809.02901)

去掉标点，留下 $2m-2$ 条内边。任意非空内部顶点集 $D$ 至多有 $2|D|-2$ 条内边，由森林分解定理，全体内边可分为两棵生成树。每张图在 $U$ 上的求和，先付四条磁腿 $C b_R^2$，再对两树用 Cauchy–Schwarz。每棵树从叶向根逐次求平方核的行和，付 $|U|(C J_R)^{m-1}$。这个计数允许不同图顶点在格上取同一个位置。$m=1$ 取两棵空边树。标号四次顶点的全部腿配对除以 $m!$ 至多为 $(4m+3)!!/m!\le C^m m!$，故

$$
                 |c_{m,U}|\le C^m m!\,J_R^m,\qquad m\ge1. \tag{2}
$$

右侧的 $C$ 独立于阶数、记录及充分大的外盒。这给出所有重叠骨架的固定阶费用。类似的两树估计曾用于另一种重叠观测的展开。[Nash–Williams 森林分解](https://doi.org/10.1112/jlms/s1-39.1.12) · [旧稿中两树的用法](../../critical-3d-ising-spde/work/overlap-marked-chaos.md)

## 实参数上的正面积

在任意上述有限活动集 $E$ 上记 $K_E=\|C_{EE}\|_{\rm op}$。有绝对常数 $c>0$ 和仅依赖整数 $j$ 的 $A_j$，使

$$
   \sup_{0\le\lambda\le c/(K_E+M_E)}
              |\partial_\lambda^jT_E(\lambda)|\le A_j M_E^j,\qquad j\ge1 .
   \tag{3}
$$

证明时把 $X_E$ 白化为高斯坐标 $z$，再用中心二次式 $P_H=z^{\mathsf T}Hz-\operatorname{tr}H$ 表示补偿。写 $\gamma$ 为标准高斯。$-Q$ 在白化坐标的 Hessian 至多为 $12K_E I$，且 $E_\gamma Q=0$、$E_\gamma Q^2=24M_E^2$、$E_\gamma|\nabla Q|^2=96M_E^2$。一般地，若 $E_\gamma f=0$、$\nabla^2 f\preceq kI$，则

$$
       \log E_\gamma e^{sf}\le
       \frac{s^2 E_\gamma|\nabla f|^2}{2(1-sk)},\qquad 0\le sk<1 .
$$

确实，在从 $\gamma$ 到 $\nu$ 的最优运输耦合上作二阶上估计，得到 $E_\nu f\le\|\nabla f\|_{L^2(\gamma)}W_2+kW_2^2/2$。代入高斯的 $W_2^2\le2D(\nu\Vert\gamma)$，再对熵作变分即得。高斯运输界也可由单调三角传输 $T$ 的换元和分部积分直接看出，熵减去 $E|T(z)-z|^2/2$ 为 $E\sum_i(\partial_iT_i-1-\log\partial_iT_i)\ge0$。

因此在 (3) 的区间，$e^{-\lambda Q}$ 有一致的固定高阶矩，例如可让十六阶有界。$\|H\|_{\rm HS}$ 在固定小球时，二次式的高斯行列式公式对 $e^{P_H}$ 给相同控制。令 $\rho_{\lambda,H}\propto e^{-\lambda Q+P_H}$ 为对 $\gamma$ 的密度。用 $|e^t-1|\le |t|(1+e^t)$、Hölder 与固定阶高斯多项式的矩比较，有 $\|\rho_{\lambda,H}-1\|_2\le C(\lambda M_E+\|H\|_{\rm HS})$。故对偶 $\log E_\gamma e^{-\lambda Q+P_H}$ 在小球中的 $H$-Hessian 至少为 $c_0 I$，因为高斯下 $\operatorname{Var}P_D=2\|D\|_{\rm HS}^2$ 且 $\|P_D\|_4\le C\|D\|_{\rm HS}$。在 $H=0$ 其梯度范数为 $O(\lambda^2 M_E^2)$，由 $Q\perp P_D$ 及 $|e^t-1-t|\le t^2(1+e^t)$ 得到。缩小绝对常数 $c$，沿小球半径积分 Hessian 可知真极小点在球内并满足 $\|H(\lambda)\|_{\rm HS}\le C\lambda^2 M_E^2$。

对约束 $E_{\rho_{\lambda,H(\lambda)}}P_D=0$ 连续微分。第 $j$ 阶中的最高未知项为 $\operatorname{Cov}_\rho(P_D,P_{H^{(j)}})$。其余项是联合累积量，含一枚 $P_D$，以及总微分阶为 $j$ 的 $-Q+P_{H'}$ 和 $P_{H^{(l)}}$（$2\le l<j$）。在真根 $\|\rho\|_2$ 一致有界，因此每个固定阶矩可用高斯下的两倍阶矩控制。由上述 Hessian 下界归纳得 $\|H^{(j)}\|_{\rm HS}\le C_j M_E^j$。将 $P_D$ 换成 $H_4(Y)$ 求期望导数，后者在高斯下有维数一致的固定阶矩，即得 (3)。所有零端导数均从右取。

特别地，全图或窗内都已有一个可由同一有限图的二点直接计算的**实窗口**。取

$$
 \lambda_0=c_1\min\left\{
      \frac1{K_E+M_E},\quad \frac{L_E}{B_E},\quad
                      \sqrt{\frac{L_E}{M_E^3}}\right\}.
 \qquad
 T'_E(\lambda)\ge12L_E\quad(0\le\lambda\le\lambda_0). \tag{4}
$$

这是 (1)、(3) 对一阶导数的带余项 Taylor 公式。若 $E=\Lambda$，$M_E^2\ge|\Lambda|$，保证的窗口会随外盒耗尽而缩小。

在 $E=U$，(2) 可以把 (4) 扩至整个谱小扰动区间。原二点的红外上界及 MMS 给 $G(x)\lesssim(1+|x|)^{-1}$，故 $M_U\lesssim R^{3/2}$，行和给 $K_U\lesssim\chi_R$。对 $T'_U$ 展到 $c_{m,U}$，其中 $m$ 充分大但固定。在 $\lambda\le c_2/\chi_R$ 上，非首项的有限和由 (2) 上盖为 $O_m(J_R^2/\chi_R)=o(J_R)$。由 (3) 余项除以 $J_R$ 至多为

$$
       C_m\, R^{3/2} J_R^{-1-m/2}=o(1).
$$

这里按 $J_R\gtrsim R^{2\alpha-3}$ 选择 $m$。于是沿内侧严格记录，存在只依赖固定几何和原二点上界的 $c_2>0$，使

$$
 \sup_{0\le\lambda\le c_2/\chi_R}
       \left|\frac{T'_U(\lambda)}{24 L_U}-1\right|\longrightarrow0,
 \qquad
 T_U(c_2/\chi_R)=(24c_2+o(1))\,L_U/\chi_R\asymp b_R . \tag{5}
$$

在给定 $R$ 的自由盒耗尽中，此处所有误差对充分大的外盒一致。若改在任意站使用非负剂量 $w_i$，写 $M=C^{1/2}\operatorname{diag}(w) C^{1/2}$，则 $\sum_i w_i h_i^4\le(\sup_i h_i^2)\langle w_0,Mw_0\rangle\le Cb_R\|M\|_{\rm op}$，其中 $w_0=C^{1/2}a/\sqrt v$。所以依赖 $\lambda\|M\|_{\rm op}=O(1)$ 的方法，在任何稀疏或非均匀单次布置上都只给 $O(b_R)$ 的首项。(5) 已达到这部分预算。要累积常数量级，需控制不同布置在**同一已改变的测度**下的响应，或者进入更大的实参数。旧硬端星例已出现反号。[轨道的符号检验](../../critical-3d-ising-free-tangent/work/block-quartic-flow.md#校准轨道的符号检验)

## 固定比例的原自由盒

可直接令 $E=\Lambda=Q_{MR}$，其中 $Q_s=[-\lfloor s\rfloor,\lfloor s\rfloor]^3\cap\mathbb Z^3$，$M$ 为依探针选定的充分大常数。六面镜像与滑动红外界给 $1-C_\varphi/M\le v_\Lambda/v_\infty\le1$，$v_\infty=\operatorname{Var}_\infty M_R(\varphi)$。取 $M$ 使比值至少 $1/2$。此时 $L_\Lambda\ge v_\Lambda^2/(\sum_i a_i^{4/3})^3\gtrsim J_R$，因为 $\sum_i a_i h_i=\sqrt{v_\Lambda}$。内侧泡的上界及 $K_\Lambda,M_\Lambda$ 的预算均使用 $C_{ij}\le G(i-j)$。故 (2) 与 (5) 原样适用于**所有站同时**开势的完整轨道，常数可依赖固定的 $M$。[原自由盒方差比较，式 (1)–(2)](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md)

在硬端，Camia–Jiang–Newman 的铁磁增键单调性给每个四元组的未归一 $-\kappa_4$ 随子图扩大递增。固定探针逐项非负，故对每个 $R$ 有

$$
 -\frac{\kappa_{4,\infty}(M_R(\varphi))}{v_\infty^2}
 \ \ge\ \left(\frac{v_\Lambda}{v_\infty}\right)^2 T_\Lambda(\infty)
 \ \ge\ \tfrac14 T_\Lambda(\infty). \tag{5a}
$$

单调性只在两个原硬模型间使用，中间的有号二次补偿由本盒自己的 $C$ 精确确定。因而对主图足够的物理匹配可以始终在这个固定比例盒内做。将 $\lambda$ 扩至 $g/J_R$ 并保住通往硬端的净面积才是这个有限盒实现所需的估计。[原子图传递](../../critical-3d-ising-lorentzian/work/embedded-cylinder-transfer.md) · [CJN 定理 1](https://arxiv.org/abs/2207.12247) · [定理证明的勘误](https://arxiv.org/abs/2611.09151)

## 全图固定阶的外壳判据

设 $c_{m,R}$ 为 $(-1)^{m+1}c_{m,\Lambda}$ 随自由盒耗尽的极限，取值可为 $+\infty$。在上述严格内侧记录上，对于每个固定 $m\ge1$，

$$
  c_{m,R}\asymp_m J_R^m\left\{
    1+\sum_{j\ge0}2^{3mj}
          \left[\frac{q(2^jR)}{b_R}\right]^{2m+2}\right\}. \tag{6}
$$

隐常数容许依赖记录指数及固定磁窗。把源先用未经方差归一的 $a$ 表示，则骨架的每一项随自由盒以非负数递增，最后除以趋向正数的 $v^2$，所以极限次序明确。若固定任一非零、紧支撑的非负格点磁源及其窗宽 $R$，(6) 仍成立，常数可依赖此固定窗。这样它也给出每个固定阶有限的充要条件。

下界取旧稿的双线环。四条磁腿中各两条接在链的两端，链内每段有两条平行线。将全部 $m$ 个顶点放入同一半径 $s=2^j R$、体积 $\asymp s^3$ 的外壳，所需二点皆至少为 $q(Cs)$，磁腿至少为 $c q(Cs)/\sqrt{b_R}$。各壳的内部位置记录互斥。故得到 $c_m\sum_j s^{3m}q(Cs)^{2m+2}/b_R^2$。放在源平台的内盒另给 $c_mJ_R^m$，此处用 $q(R)\gtrsim b_R$。调 $j$ 一个固定数目即得下界。固定 $R$ 时所有内盒常数仍为正。

为证上界，在宏观坐标 $x/R$ 上用边长一的格胞，标点固定在原点胞。每枚内顶点先指定胞号 $n_i\in\mathbb Z^3$。相隔大于固定常数的胞，用 $q(cR|n_i-n_j|_\infty)/b_R$ 上盖归一核 $C_{ij}/b_R$，外腿 $h_i/\sqrt{b_R}$ 也有此界（取标点胞号为零）。近胞的外腿一致有界。对于近胞的内边，保留其格点核，以 (2) 的两树 Cauchy–Schwarz 在各自的指定胞内积分。具体地，近胞边保留 $C_{ij}/b_R$，远胞边在此步取一，单树任一叶在其指定胞内的平方核格胞积分至多 $C$，因为 $R^{-3}b_R^{-2}\sum_{|z|\le CR}G(z)^2\le C$。故每张图付 $C^mJ_R^m$ 后，只剩各条边关于胞号的远距衰减。固定 $R$ 时同一步有一个有限的窗常数。

对这张闭图记 $d=2m+2$ 为边数，$t=m/d$。把每条边的胞号距离分到二幂壳 $j_e\ge0$，有限的一组近胞距离都放在零壳。取 $Q_R(j)=q(2^jR)/b_R$，把它在前面有限个壳改为一并平移有限个指标，即可上盖每条边的壳核。这两项操作至多改动 (6) 的常数。给定所有 $j_e$，对任意一棵生成树逐叶计数，胞号选择数至多 $C^m2^{3\sum_{e\in T}j_e}$。树可以依这一组壳选择。存在 $\eta_m>0$ 使

$$
  \min_T \sum_{e\in T}j_e
     \le t\sum_ej_e-\eta_m(\max_ej_e-\min_ej_e). \tag{7}
$$

确实，向一条最短边从一条最长边转移有理权 $\eta_m$，初始各边的权为 $t$。对含至少两点的真顶点集 $D$，权总和原来至多 $2t(|D|-1)=m(|D|-1)/(m+1)$；这用到了闭图的四边割。取 $0<\eta_m<\min(t,1/(m+1))$ 后仍满足森林不等式。全图权之和仍是 $m$。乘公共分母 $N$ 将各边换成相应重数的平行边，再由森林分解定理恰得 $N$ 棵生成树。树代价的平均值就是 (7) 右侧。所有壳相同则使用原权。

令 $v_j=2^{3tj}Q_R(j)$（含上述有限壳调整）。将 $j_e=j+\ell_e$，其中 $j=\min_ej_e$。固定偏移后，由 $d$ 次 Hölder，$\sum_{j\ge0}\prod_e v_{j+\ell_e}\le\sum_{j\ge0}v_j^d$。偏移最大值为 $l$ 的组合数至多 $(l+1)^d$，由 (7) 的 $2^{-3\eta_m l}$ 付清。因 $td=m$，所得正是 (6)。这一步把不同距离的重叠图也计入，避免把各壳费用相乘。

由 (6) 能逐阶读出两种尺度代价。若 $1<p_*<3/2$，取 $3/2<\alpha<3-p_*<\beta<2$。令 $F(n)=\log_2\chi_{2^n}$，对整数 $l$ 最大化 $F(n)-\alpha\min(n,l)-\beta(n-l)_+$。由 MMS 与轴定义有 $\limsup F(n)/n=3-p_*$，故最大点 $n$ 存在且可趋无穷。其左右比较给内侧 $\chi_s/\chi_R\lesssim(s/R)^\alpha$、外侧 $\chi_s/\chi_R\lesssim(s/R)^\beta$，并可取 $R=2^{n-1}$ 使 $\chi_{2R}/\chi_R\ge2^\alpha$。于是 $q(2^jR)/b_R\lesssim 2^{-j(3-\beta)}$。对满足 $p_*>3m/(2m+2)$ 的任一固定 $m$，可取 $3-\beta>3m/(2m+2)$，此时 $c_{m,R}\asymp_m J_R^m$。特别地，完整曲率在这些双向记录上满足 $B_\Lambda\asymp J_R^2$，一阶 $L_\Lambda\asymp J_R$，可先耗尽外盒。

反之，当 $p_*<3m/(2m+2)$，任一固定磁窗的该阶系数在热力学极限发散，旧稿已由单壳环图给出。等号处，(6) 的壳和保留了原轴向振幅与对数修正。每个 $p_*<3/2$ 都有某个有限阶已经发散，故将同一个零端估计在无限外盒逐阶绝对迭代会遇到真实障碍。[旧稿的发散方向，式 (17)](../../critical-3d-ising-spde/work/fixed-covariance-window.md)

在固定比例的完整原自由盒中，(2) 在 $\lambda=g/J_R$ 给予尺度一致的逐阶预算，处理实余项的 (5) 目前只及 $c/\chi_R$，正面积随 $b_R$ 趋零。若先固定磁窗并耗尽外盒，同时开势的高阶要支付 (6) 的外壳。若只先打开 $U$，外站另有补开时的有号响应。式 (5a) 允许直接把这项外部费用从充分证明中移除。留下的实参数放大与硬端传递共享同一张有限图、同一份完整协方差及同一个原磁源。

## 原物理删键中可独立标定的一项

另一种匹配直接在硬模型上计价。设 $H$ 为有限自由铁磁图，取非负磁窗 $f$，$V=G_H(f,f)>0$。先按 $f_x f_yG_H(x,y)/V$ 选原端点，在同一个 $H$ 独立抽 $xy$ 源与一份零源。记 $m$ 为两色合计的可辨单位多重图，$L$ 为有标记的整个正支撑分量，$\widehat L$ 是不计重数的占据图。固定 $E\subset E(H)$，原端点在 $m-E$ 中断开这件事记作 $A_E$。若删除顶点集 $K$，使用 $E=E(K)$ 即全部入射键，并把任一端点属于 $K$ 也计入 $A_E$，包括 $x=y\in K$。$K$ 或 $E$ 可由另一份先抽的记录确定，本段给定该记录。令 $\Delta V$ 为删前、删后磁方差之差，删点时将该站源系数置零。

写 $Z_G$ 为用每站概率 $1/2$ 作自旋和的零场配分函数，也等于该图的零源整数和。对一张可辨单位图 $M$ 和一批原键 $E$，令 $t_M(E)$ 为其二元循环空间投影到这些键上全部单位的维数。物理删键损失有精确式
$$
 \frac{\Delta V}{V}
 =\frac{\mathbb E_{m}[\mathbf1_{A_E}2^{-t_m(E)}]}
             {\mathbb E_{m}2^{-t_m(E)}} ,
 \qquad \mathbb E_m 2^{-t_m(E)}=Z_{H-E}/Z_H.                        \tag{8}
$$
给定 $m$ 及两端，蓝色是其循环空间的均匀元素；因而蓝色在 $E$ 上全空的条件概率为 $2^{-t_m(E)}$。红色在 $E$ 上全空要求剩余图能承载 $xy$ 奇源。一旦可行，在一条剩余 $xy$ 路上换色就把两种全空要求的纤维双射；$x=y$ 时用空路。源改在删边后取样的配分比由这两份全空概率之比给出。在删点版本给源边际另加 $x,y\notin K$，得到所称端点约定。分母已精确积去，独立于磁探针。[不同图的换源及一般图原有的单桥比较](../../critical-3d-ising-lorentzian/work/magnetic-current-bridge.md) · [单位着色的循环位](vacuum-color-return.md)

还能再积掉纯真空和同键的成对单位。条件于源分量的顶点、正占据原键以及这些键的**合计**奇偶 $\eta_e=m_e\bmod 2$。在以下记号中 $H-L$ 删除 $L$ 的全部顶点，$E^+(L)$ 为源分量的正占据原键。写 $z_G=Z_G/\prod_{e\in G}\cosh J_e$，$t_{\widehat L}(E)$ 是在单重占据图上算出的同一循环秩。则 (8) 等于
$$
 \frac{\Delta V}{V}=\mathbb E[\mathbf1_{A_E}\,W_E(L,\eta)],\qquad
 W_E=
 \frac{z_{H-L-E}\,z_H}{z_{H-L}\,z_{H-E}}
 \!\prod_{\substack{e\in E,\ e\cap L\ne\varnothing\\e\notin E^+(L)}}\!\cosh J_e
 \ 2^{-t_{\widehat L}(E)}
 \!\prod_{\substack{e\in E\cap E^+(L)\\\eta_e=0}}\!
                    \frac{\cosh J_e}{1+\cosh J_e}.                    \tag{9}
$$
对同一个 $E$，$\mathbb E W_E=1$。构造给出了保留下来的磁几何统计和所有纯真空系数。

确实，$H-L$ 留下两份独立零源，故其中的循环位平均为 $Z_{H-L-E}/Z_{H-L}$。循环空间在不同连通分量直和，余下的权只需在 $L$ 内算。给定总奇偶和单重正图，$m_e$ 在每个占据原键上独立，权正比于 $(2J_e)^{m_e}/m_e!$，条件为相应奇偶及严格为正。这是因为可行着色的数目为 $2^{|m|-|V(H)|+k(m)}$，其中 $k$ 包括孤点。投影循环秩满足
$$
 t_{m|_L}(E)=t_{\widehat L}(E)+\sum_{e\in E\cap E^+(L)}(m_e-1).
$$
因此每个奇占键另付的平均 $2^{-(m_e-1)}$ 是 $1/\cosh J_e$，每个正偶键是 $1/(1+\cosh J_e)$。最后把所得的 $Z$ 比拆为 $z$ 与各根 $\cosh$，奇占键费用正好抵消，得到 (9)。$z$ 比至少为一：$\log z$ 随每根键增大而不减，导数 $G(u,v)-\tanh J_e\ge0$；不同键的混合导数为非负能量协方差。对可能有重叠的删键集先处理共同部分，再用该超模性。

由此可独立读取的正首项为
$$
 \frac{\Delta V}{V}\ge
   \mathbb E\!\left[\mathbf1_{A_E}2^{-c_E(L)}\right],\qquad
 c_E(L)=t_{\widehat L}(E)+
           \#\{e\in E\cap E^+(L):\eta_e=0\}.                         \tag{10}
$$
任一分开两原端点的真实整键桥均为合计奇键，且在单重图循环空间中的投影为零。因而 (10) 对被删键中这样的桥**无论有多少根**都免收费用。举例说，若确已断开两端且 $E$ 在源分量上除此类桥外至多遇到 $k$ 根占据键，这份记录至少贡献 $4^{-k}$ 乘其原概率。多个奇占键位于同一独立循环的情形，依 (9) 也可以只支付相应的循环秩。边稀释的首项因子 $2^{-c_E}$ 在独立磁源加真空的**完整原图**上计算，保留了对补回真空及多重单位的定向比较；它未把原 FK 或双流相遇直接认作磁方差损失。

若主动保留可抵消的真空费用，写 $c_E^{\rm ex}=-\log_2 W_E$。对任一可由 $(L,\eta)$ 判定的 $A\subset A_E$ 有
$$
 \Delta V/V\ \ge\ \Pr(A)\,2^{-\mathbb E[c_E^{\rm ex}\mid A]} .     \tag{11}
$$
式中只计相对于原态真空归一的额外费用；它可以为负。(11) 来自条件 Jensen，事件概率为零时取平凡下界。对逐批删除互不相交的键，循环秩满足 $t_m(E_1\cup E_2)=t_m(E_1)+t_{m-E_1}(E_2)$；图的配分比沿同一顺序相乘。这在同一冻结图上给 (8) 的精确增量。若实际物理耦合改变，应用 (8) 时须在新的物理耦合下重新抽取两色。

这份标定在主图的两支所需强度不同。设 $h_R=u_R/R^3$。

* 在 $H_R^2/B_R\ge c_0$ 的尺度，令 $K=C_w(C_v(\{z\}))$，$z$ 在指定观察窗 $Q$ 均匀，$v,w$ 为独立同温全图零源。若在独立磁源双流中，有 $A\subset A_{E(K)}$ 的联合质量至少 $c h_R$，且联合的额外费用在 $A$ 上有常数条件均值上盖，则 (11) 给 $E\Delta V\gtrsim h_R V\asymp u_R^2$。用两步占据恒等式及真实轮换四点预算即可推出原四点的正常数下界。用 (10) 时，固定上界应加在简单循环位与正偶键数之和，而非全部相遇键的个数。[两步全真空删除 (2) 及原四点预算 (5)](first-vacuum-occupation.md)
* 在由真实升温建立终端方差 $V_*$ 的比例 $\alpha>0$ 的区间，先按该热权选 $(s,K)$，记其归一律为 $\Theta$。取同一非负源 $f$ 作升温和删域测试，并在同温全图另抽 $f f+0$。给联合记录乘 $V_s/V_*$ 得一份次概率 $\nu$。由逐键的正热增量，
  $$
       d_*\ge2\alpha\int\mathbf1_{A_{E(K)}}W_{E(K)}\,d\nu .          \tag{12}
  $$
  若所研究的切断子事件在 $\nu$ 下有正质量 $b$，(11) 的积分版本给 $d_*\ge2\alpha b\,2^{-E_{\nu(\cdot|A)}c_{E(K)}^{\rm ex}}$。若 $d_*\to0$ 而独立几何测出的 $\alpha,b$ 有正下界，则这些原记录必须支付发散的额外费用。固定温度带、外端和格窗后可在有限自由盒中计算，再按原热匹配的耗尽次序使用。这一支需要正常数切断质量。[真实热路径与自身磁方差的归一 (1)–(5)](thermal-component-matching.md)

因此在完整增广相遇已有供应的一支，需要再把该供应转化为至少 $h_R$ 阶、且有可承受额外循环费用的切断记录。在已有宏观热位移的一支，需要真实长热分量对第二条物理磁腿产生上面要求的切断。现有两支输入都未给出相应的带权结论。式 (9) 允许在比较时去掉纯真空归一、任意多的真实磁桥和所有奇占键的局部重数费用。

## 硬自旋系数在同一热记录中的另一种匹配

对给定 $s,K$，独立用该温度的普通自由 FK 图，揭示 $E(K)$ 中任意预先选定或逐步选择的一部分键，记报告为 $\omega$。闭键去掉，开键收缩；在所得零场铁磁商图上，各原站的源权在收缩顶点处相加。令 $V_\omega=E[F^2\mid\omega]$，$F=\sum f_x\sigma_x$，并对每个商图顶点 $C$ 写 $g_\omega(C)=E[F\sigma_C\mid\omega]$。所有条件一阶矩均为零。对任意适应报告选取的顶点都有
$$
     -\kappa_{4,\omega}(F)\ \ge\ 2\,g_\omega(C)^4 .                    \tag{13}
$$
这是原单自旋的精确四次系数：$-\kappa_4(\sigma_C)=2$，$-\kappa_4(F,F,\sigma_C,\sigma_C)=2g_\omega(C)^2$；原四槽 Hölder 给 (13)。混合报告产生的全部方差补偿也能在同一时钟上付清。写 $x=(V_s-V_{s,H-K})/V_*$，$\bar x=E_\Theta x\le d_*/(2\alpha)$。则
$$
 2 E_{\Theta,\omega}\!\left[\max_C\frac{g_\omega(C)^4}{V_*^2}\right]
       \le d_*+C\bar x\log(e/\bar x).                                \tag{14}
$$
确实，固定 $s,K$ 时总累积量公式给 $E_\omega[-\kappa_{4,\omega}(F)]=D_s(F)+3\operatorname{Var}_\omega(V_\omega)$。$D_s(F)\le d_* V_*^2$ 由硬端的铁磁单调性。已证的 FK 报告界给 $\operatorname{Var}(V_\omega)\le C V_s^2 r\log(e/r)$，$r=(V_s-V_{s,H-K})/V_s$；部分报告用条件期望缩小方差。除以 $V_*^2$ 后它至多为 $C x\log(e/x)$，因为 $V_s\le V_*$、$r\ge x$。再对凹函数用 Jensen，且真实热正增量给所述 $\bar x$ 上盖。[FK 方差报告 (4)](thermal-pivotal-contact.md) · [原四槽 Hölder](../../critical-3d-ising-lorentzian/work/first-order-magnetic-cluster.md)

独立的几何定标还可只用删域的普通二点和实际开键端口。对 $D=H-K$，令 $U=C\cap D$ 为同一商图顶点含有的存活格点。设 $g_D|_U=(G_D(f,u))_{u\in U}$，$C_D|_U=(G_D(u,v))_{u,v\in U}$，$f$ 在删点处补零。则
$$
              g_\omega(C)^2\ge (g_D|_U)^{\mathsf T}
                         (C_D|_U)^{-1}(g_D|_U).                      \tag{15}
$$
空集取零。有限温度有限自由图上该主子矩阵正定。商图中 $g_\omega(C)$ 恰是把 $C$ 钉正后的磁窗均值。剩余区域至少保有原 $D$ 的耦合，额外收缩可视为正耦合趋于无穷；GKS 及非负源使这个均值至少为 $D$ 中把全 $U$ 钉正的磁化 $m^+_{D,U}(f)$。对任一 $U$ 上的实系数 $a$，FKG 和自旋翻转给 $|E_D[F\mid\sigma_U]|\le m^+_{D,U}(f)$，从而 $|G_D(f,a)|\le m^+_{D,U}(f)\sqrt{G_D(a,a)}$。对 $a$ 优化得 (15)。对固定正概率的一批热记录，如能使一个真实揭示顶点的 (15) 右侧至少为 $c V_*$，则 (14) 排除了 $d_*\to0$。这只要求一个实际开键分量能够预测宏观磁化，容许其本身在磁窗内只占很少的站。把独立磁腿的已知容量交给该报告中的**同一个分量**仍是额外的物理估计。

对有界的预测读数，(14) 的对数还可以完全去掉：
$$
 E_{\Theta,\omega}\min\left(1,\max_C g_\omega(C)^4/V_*^2\right)
       \le C(d_*+\bar x)\le C(1+1/\alpha)d_* .                      \tag{16}
$$
实际逐键揭示时，以 $V_j=E[F^2\mid\mathcal A_j]$ 作鞅，在它第一次超过 $V_s+V_*$ 时停止，否则揭示至所定末步。一根被报告为开的边等价于在原自旋边际中条件于其两端取值相同，这个事件在条件铁磁图中概率至少 $1/2$，所以 $V_{j+1}\le2V_j$。闭边给更弱的条件图，不能提高非负磁源的方差。自环也不造成上跳。由此 $V_\tau\le4V_*$，下界为 $V_s-\Delta_K V$。停止鞅仍有均值 $V_s$，故 $E|V_\tau-V_s|\le2\Delta_K V$，$\operatorname{Var} V_\tau\le C V_*\Delta_K V$。对非负鞅 $V_j-V_s+\Delta_K V$ 用极大不等式，提前越过门槛的概率至多 $\Delta_K V/V_*$。在其补集，停止与完整报告相同；提前越过门槛的部分只按一支付。在停止报告的商图中照用 (13) 及总累积量公式即得 (16)。这个上盖适用于概率随尺度缩小的同分量端口事件，且只消耗真实热钟的线性删域预算。在两步真空支，给定 $K$ 的同一证明可用 (16) 的第一界，把 $d_*$ 换成所用温度的原缺口，$\bar x$ 换成该删域试验的均值。

## 一条实际磁腿上第一次检查的共同占据键

以下匹配容许许多实际相遇键同时出现。还可恢复一些本来没有接触 $K$ 的实际键：对保留的 $e=uv$，若一个原格方格的另外两个相邻顶点 $x,x'$ 都在 $K$ 中，则只接回三根键 $ux,xx',x'v$，积去两个自旋，恰给 $uv$ 增加 $k_e=\operatorname{atanh}(\tanh J_{ux}\tanh J_{xx'}\tanh J_{x'v})$。取一族内部顶点互不相交的这样的旁路，选 $0\le\delta_e\le\min(J_e,k_e)$。也可对任何入射 $K$ 的真实键直接选 $0\le\delta_e\le J_e$，只须把上面使用的三步旁路本身保留。令 $S$ 为所选的削弱键，$H'$ 在 $H$ 中把这些键的耦合降 $\delta_e$。在 $H'$ 的一张子图中仅保留 $D=H-K$ 与认证旁路，对 $f$ 在 $K$ 中的系数置零。积去内部顶点后，$D$ 中每条保留边的等效强度至少为此前 $D$ 的强度。GKS 因而给 $V_{H-K}(f)\le V_{H'}(f)$。[无源归一后的单点双端口恢复](../../critical-3d-ising-free-tangent/work/two-port-restoration.md)

在仍未削弱的完整 $H$ 中另抽同温的 $f f+0$ 磁分量 $L$。记 $P_L$ 为删除整键后分开两磁端的实际桥。给 $S$ 中各键任意预选正权 $w_e$，则
$$
 \frac{\Delta_K V}{V}\ge
 E_{f f,0}\frac{\displaystyle\sum_{e\in S\cap P_L}
                            w_e\delta_e/(\sinh J_e\cosh J_e)}
                   {\displaystyle\sum_{i\in S\cap E^+(L)}w_i}.       \tag{17}
$$
$S$ 只取原耦合严格为正的键，空分母贡献零。$S,\delta,w$ 可依赖第一份 $(s,K)$，它们均在第二份磁记录以前确定。

为证，在完整 $H$ 按各键独立的指数钟（率 $w_e$）逐根削弱。每一实际方差减量都等于当时耦合上该键的真实热分量测度质量积分。可从**初始**未削弱图中对每个 $e$ 的热报告保留如下部分：在 $e$ 开始削弱以前，报告的两条完整源分量中没有其它已削弱键的正单位。$e$ 本身在这份热报告中没有单位。于是两条源分量的所有内键整数权在积分的整个区间都保持，余图/全图的零源配分比以平方出现，只会随削弱增大。后者是 $\log Z_H-\log Z_{H-L}$ 的 GKS 单调性。因此该报告的原权乘 $\delta_e$ 受到实际方差减量的支付。对钟积分，保留的概率为 $w_e/(w_e+\sum_i w_i)$，其中求和只取两条源分量中有正占据的其它候选键。再把实际 $e$ 作为分开两端的桥置回，在一侧交换两色。整键桥换源的因子是 $V/(\sinh J_e\cosh J_e)$，第二次磁记录里的其它占据原键不变。分母恰成为 (17) 的共同占据键总权。在所有候选 $e$ 上求和就得到该式。[真实整键桥及奇偶重数](../../critical-3d-ising-lorentzian/work/magnetic-current-bridge.md)

若候选键在许多互不相同的圈上，(10) 可以很小；(17) 只要求这些候选键在同一个实际源分量中有足够的加权桥份额。将 (17) 的右端放入 (12) 的删域位置，给出一份直接由两条同温、完整物理记录确定的正首项，无需对 FK 补边与电流补全的比值作估计。严格平方支所需的平均份额为 $\gtrsim h_R$，真正的热带支所需的是 $V_s/V_*$ 加权后的正常数。普通相遇只指示共同位置，没有给出该桥份额。
