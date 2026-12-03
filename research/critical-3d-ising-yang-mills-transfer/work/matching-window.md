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
