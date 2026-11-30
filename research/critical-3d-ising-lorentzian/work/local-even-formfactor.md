# 一枚自旋在低偶波包上的纯时间形状因子

假设精确临界三维最近邻 Ising 无限自由态有正 Coulomb 振幅 $Rq(R)\to A>0$，$q(n)=G(ne_3)$，取 $h_R=q(R)$。只在同一横坐标查询一枚自旋的各个时间层，已经可以测到低偶端形状因子的对数发散。固定一个充分大的整数 $Q$，记 $b_R(n)=h_R^{-1}\langle\chi_R,Z_0T^nZ_0\Omega\rangle$，其中 $\chi_R$ 是固定能量、动量滤波的两磁端。存在 $1\ll r_-(R)<r_+(R)\ll R$，使每个 $\delta>0$ 均有

$$
\sum_{r_-\le Q^j<Q^{j+1}\le r_+}
 [1+\log(R/Q^j)]^{1+\delta}
   |b_R(Q^{j+1})-b_R(Q^j)|^2\longrightarrow\infty . \tag{1}
$$

这是实际 Euclidean 层上相邻时间间隔的四点差。相应的测试向量对任意多个连续时间层有一致可逆的 Gram 矩阵。另一面，在融合最强的一段时间尺度中，可同时给数目增长的这些方向的无权投影能量以上界。全体中能形状因子的最优增长率仍待确定。

## 同一格点的能量投影

记 $D=RH$，$T=e^{-H}$。选择 $\chi_R=\widehat{a^2}(-\mathsf P)\zeta(\mathsf P)f(D)B\Omega$，其中 $B=X_bX_d-\omega(X_bX_d)$，$X_g=R^{-2}h_R^{-1/2}\sum_xg(x/R)Z_x$。取原和规则中给出固定参照的 $a,b,d,\zeta,f$；$f$ 的支撑紧含 $(0,B_0]$，$\zeta$ 的支撑也固定有界。这里将 $a^2$ 的平移平均直接放在低偶端。整个波包范数有界、与真空正交，匹配原二点的格高斯场满足 $\operatorname{Re} b_R^{\rm G}(0)\ge c_*>0$ 于所有大 $R$。[固定的正 Wick 平方矩阵元](compact-energy-ward.md) · [单站低偶态与固定空间乘子](ward-compactness.md)

取固定 $K>B_0$ 和能量截止 $0\le\theta_K\le1$，在 $[0,K]$ 为一，在 $2K$ 外为零。对真正的紧奇能部分有

$$
\lim_{R\to\infty}\left[
 h_R^{-1}\langle\chi_R,Z_0\theta_K(D)Z_0\Omega\rangle
 -b_R^{\rm G}(0)\right]=0 . \tag{2}
$$

由原磁谱锥，$\theta_K(D)Z_0\Omega$ 的横动量至多为 $C K$。另一枚自旋在此态和 $\chi_R$ 之间的动量转移另多一个固定偶窗半径。取实偶 Schwartz 形状 $\psi$，其 Fourier 变换在两者覆盖的整个动量盘等于一、支撑紧。于是 (2) 的两枚 $Z_0/\sqrt{h_R}$，在给定矩阵元中逐尺度精确等于两枚独立的 $X_\psi$。这是对格上空间卷积作 Fourier 变换所得，充分大 $R$ 无频率折叠。固定形状和紧能乘子的四矩沿正 Coulomb 分支趋于其 Wick 值，可先截空间尾，再用原转移的多项式逼近及锐层矩传递。匹配高斯的非真空输出为二粒子，任一入粒子能量不超过总能量 $B_0$，故其中 $\theta_K$ 可逐尺度去掉。[原格硬谱锥](lattice-magnetic-cone.md) · [紧窗矩向原场的传递](energy-transfer-bridge.md)

取 $n_R=\lceil\exp(\sqrt{\log R})\rceil$。对每个固定 $s>0$，

$$
\left\|e^{-\lfloor sR\rfloor H}
   [Z_0 T^{n_R} Z_0\Omega-q(n_R)\Omega]\right\|=o(h_R). \tag{3}
$$

平方是同一竖线上两组近对的协方差，两组相隔 $2\lfloor sR\rfloor$。两个跨组配对的二点乘积至多为 $C_s h_R^2$，实际避让率在近距 $R^{o(1)}$ 时趋零。故 $b_R(n_R)\to0$。将 (2) 的 $\theta_K(E)$ 换成 $e^{-n_RE/R}\theta_K(E)$ 在各固定核半范数中只改动 $o(1)$。再去掉 $H>\epsilon_R=2\log(1/h_R)/n_R$ 的部分，除以 $h_R$ 的费用至多 $C h_R^{-1}e^{-n_R\epsilon_R}=O(h_R)$。由 (2)、(3) 得

$$
\operatorname{Re}\,h_R^{-1}\langle\chi_R,
 Z_0(1-\theta_{K_R}(D))T^{n_R}{\bf1}_{H\le\epsilon_R}Z_0\Omega
\rangle\le-c,\qquad K_R\longrightarrow\infty , \tag{4}
$$

其中 $K_R$ 可取足够缓慢。这条返回的中间乘子只依赖时间能量。[原电流的定量近根融合](native-ray-recurrence.md)

因此可以把读出后的正谱投影缩到 $\mathcal M_t=\overline{\operatorname{span}}\{T^jZ_0\Omega:j\ge0\}$。多项式在 $[0,1]$ 上稠密，故这是 $Z_0\Omega$ 对单个自伴算符 $T$ 的循环空间。设 $P_D(dE)$ 是能谱，$\Pi_t$ 为向 $\mathcal M_t$ 的投影，$\rho_R(C)=\langle Z_0\Omega,P_D(C)Z_0\Omega\rangle$，置

$$
d\eta_{t,R}(E)=
\frac{R^2h_R\,2\sinh(E/R)}{h_R}
  \langle\Pi_t Z_0\chi_R,P_D(dE)\Pi_t Z_0\chi_R\rangle .
$$

在单纤维 $L^2(\rho_R)$ 中，两端交叉谱总变差等于两个对角谱密度的几何平均。又有 $(\rho_R/h_R)([0,u])\le Cu$ 于 $1\le u\le R$，由实际热矩 $q(\lceil R/u\rceil)$ 即得。对 (4) 的支撑二进求和并用加权 Cauchy–Schwarz，对所有满足 $\int_2^\infty dE/[Ew(E)]<\infty$ 的非降 $w\ge1$ 有

$$
\int_{\{D\ge K_R,\ H\le\epsilon_R\}} w(E)\,d\eta_{t,R}(E)
\ge c\left(\sum_{j\ge\lfloor\log_2 K_R\rfloor}w(2^j)^{-1}\right)^{-1}
\longrightarrow\infty . \tag{5}
$$

这次几何平均已在角度与横动量全部积分后成立。原模型要求的加权质量由一枚时间序列支付。[单纤维的变差等式及权重门槛](ward-compactness.md)

## 单站矩阵元的上界

对所有 $n\ge0$、任意横向格位移 $y$，有

$$
|h_R^{-1}\langle\chi_R,Z_0T^n Z_y\Omega\rangle|\le C .
\tag{6}
$$

从 $Z_0T^nZ_y\Omega$ 减去其真空分量。在此向量上作用 $T^R$ 后，范数平方是两组相隔 $2R$ 的自旋对的协方差，无论 $n,y$ 多大，其两种跨组 Wick 磁腿均至多 $C h_R$。用 $\|e^D\chi_R\|\le C$ 即得 (6)。若 $1\le n\le R/8$、$y=0$，真实四端避让界进一步给

$$
 |b_R(n)|\le C\left[1+\sum_{i=n+2}^{\lfloor R/4\rfloor}
                 \frac1{i\log(2+i)}\right]^{-1/4},\qquad b_R(0)=0 . \tag{7}
$$

前一步对热范数平方使用的是避让率，其指数 $-1/2$ 开平方后成为 $-1/4$。$n=0$ 由 $Z_0^2=1$ 精确给出。[避让率与原配对的协方差](nonconstant-coulomb-response.md)

还需从 (2) 得到未截奇能的固定热时间矩。令 $\mathcal M$ 是 $Z_0\Omega$ 的能量、动量联合循环空间，$\Pi$ 为其投影。对 $S\ge1$ 有

$$
\|{\bf1}_{D\le S}\Pi Z_0\chi_R\|^2/h_R\le C S . \tag{8}
$$

当 $S\le c_2R$、$c_2$ 充分小时，对这块磁谱用上面的锥及 $\chi_R$ 的紧动量，把 $Z_0/\sqrt{h_R}$ 精确换成 $X_{\psi_S}$，其中 $\psi_S(u)=S^2\psi(Su)$，$\widehat\psi$ 在足够大的固定盘上为一。$\operatorname{Var} X_{|\psi_S|}\le CS$，因为 $r=R/S\ge1$，两个横向快降权按 $(1+|x-y|)^{-1}$ 求和至多 $Cr^3$。GHS 给以 $\sqrt{S}$ 为尺度的次高斯尾。对固定低偶态，$\|X_{\psi_S}\chi_R\|\le C\sqrt S$：在 $f(D)$ 的 Chebyshev 级数中，按这一实际标准差恢复中间磁化的截尾估计，$\zeta B\Omega$ 的 $L^4$ 范数有共同上界。$S>c_2R$ 时直接用 $\|Z_0\chi_R\|\le C$ 和 $h_R\asymp R^{-1}$。因此归一的单站交叉谱在 $[0,S]$ 的总变差也至多 $CS$，由 (8)、$\rho_R([0,S])/h_R\le CS$ 及谱 Cauchy–Schwarz 得到。[紧偶末端的磁化乘法估计](ward-compactness.md)

对任意固定 $t>0$，(8) 使 $D>M$ 对 $b_R(\lfloor tR\rfloor)$ 的总费用至多 $C_t M e^{-tM/2}$，取 $R$ 充分大并调整指数常数即可。有限能区使用 (2) 的两个独立空间磁源。同一推理在固定的 $0<t_0\le t\le t_1$ 上一致，可以取 $t$ 的有限网格后用有界能量的导数界。故 $b_R(\lfloor tR\rfloor)-b_R^{\rm G}(\lfloor tR\rfloor)\to0$，在每个这样的区间一致。并且 $|b_R^{\rm G}(\lfloor tR\rfloor)-b_R^{\rm G}(0)|\le C(t+1/R)$，因为匹配模型的中间奇能已在 $[0,B_0]$，两枚局域自旋可用同一固定光滑源代替。这在所有足够小且固定的正 $t$ 给出 $\operatorname{Re} b_R(\lfloor tR\rfloor)\ge c$。

在中间尺度 $r\to\infty$、$S=R/r\to\infty$，还可给每个固定分辨率的光滑窗 $\Phi\in C_c^\infty((0,\infty)\times\mathbb R^2)$ 直接估计真实有符号形状因子。设 $r$ 为整数，则任给 $N$ 有

$$
\frac{|\langle Z_0\chi_R,\Phi(rH,\mathsf P/S)Z_0\Omega\rangle|}
     {h_R S}\ \le\ C_{\Phi,N}[1+\log S]^{-N}. \tag{8a}
$$

在 $z=e^{-rH}$ 中把 $\Phi/z$ 作 Chebyshev 展开。第 $j$ 个系数在放缩横动量上的任一固定阶 Schwartz 范数为 $O_m((1+j)^{-m})$，故其周期化后在原空间平移上的 Fourier 系数绝对和有同样上界，统一于 $r$。确实这些系数恰为连续逆变换在 $x/r$ 的取样乘 $r^{-2}$，取足够大的 $r$ 后动量支撑落在周期胞内。前 $J$ 阶改为 $z$ 的幂，全部系数的绝对和至多 $C7^J$，(6) 使归一化左边的这部分至多 $C7^J/S$。其余部分保留一个 $e^{-D/S}$，该热权对归一化交叉谱的总变差积分由 (8) 上盖为 $CS$，所以截断后归一化误差至多 $C_mJ^{-m}$。取 $J=\lfloor c\log S\rfloor$ 且 $c>0$ 足够小即得 (8a)。分母 $h_RS\asymp q(r)$ 是此尺度的单磁腿质量。

## 对数间隔平面的正规化

令 $\rho$ 为单站真空磁谱在微观能量 $H$ 上的分布，$\int e^{-nh}d\rho(h)=q(n)$。对大整数 $Q$ 及 $r=Q^j$ 定义真实奇向量

$$
v_r=(2\sinh H)^{-1/2}(T^r-T^{Qr})Z_0\Omega .
$$

零能处乘子按连续值零定义。存在固定 $Q,j_0$，使任取 $j\ge j_0$ 中有限多个指标、任取复系数 $\alpha_j$ 时，

$$
c_Q\sum_j|\alpha_j|^2\le
\left\|\sum_j\alpha_jv_{Q^j}\right\|^2
\le C_Q\sum_j|\alpha_j|^2 . \tag{9}
$$

为证此式，$r$ 倍的 $\rho$ 在放缩 $u=rh$ 后模糊趋于 $A\,du$，因为正热变换 $r q(\lfloor tr\rfloor)\to A/t$，非整数热距用相邻整数夹住。原热矩也给 $\rho([0,u/r])\le C u/r$ 于 $u\ge1$，零附近可直接用 $q(\lceil r/u\rceil)$ 得同界。两端由指数尾及小 $u$ 时的 $(e^{-u}-e^{-Qu})^2/u=O_Q(u)$ 控制，所以

$$
\lim_{r\to\infty}\|v_r\|^2
=\frac A2\int_0^\infty\frac{(e^{-u}-e^{-Qu})^2}{u}\,du
=\frac A2\log\frac{(1+Q)^2}{4Q}.
$$

若 $s>r$，由 $e^{-rh}-e^{-Qrh}\le (Q-1)rh$ 及 $2\sinh h\ge2h$ 得 $|\langle v_r,v_s\rangle|\le (Q-1)r q(s)/2\le C(Q-1)r/s$。按 $s/r=Q^\ell$ 求和，每行非对角绝对和至多 $2C$，与 $Q$ 无关。先取 $Q$ 大使对角极限的半数大于 $2C$，再选 $j_0$，用对角优势得到 (9)。

取 $Y_R=(R^2h_R\,2\sinh H)^{1/2}\Pi_t Z_0\chi_R/\sqrt{h_R}$。单站的有界共轭及紧能 $\chi_R$ 使每个固定 $R$ 的该向量存在。对于上述任意有限组时间向量所张成的 $V$，由 (9) 的 Gram 逆矩阵，精确投影平方范数夹在

$$
c'_Q(Rh_R)^2\sum_{Q^j\in V_*}|b_R(Q^j)-b_R(Q^{j+1})|^2
\ \le\ \|\Pi_VY_R\|^2\ \le\
C'_Q(Rh_R)^2\sum_{Q^j\in V_*}|b_R(Q^j)-b_R(Q^{j+1})|^2 ,
\tag{10}
$$

其中 $V_*$ 为所选的时间间隔集合。这用到 $\langle Y_R,v_r\rangle=Rh_R[b_R(r)-b_R(Qr)]$（若互换内积次序取复共轭）。例如所有所选 $Qr\le r_{\max}=R^{o(1)}$，其数目为 $N$，(7) 和 (10) 给

$$
\|\Pi_VY_R\|^2\le
\frac{C_Q N}{\sqrt{\,1+\log(\log R/\log(2+r_{\max}))\,}} . \tag{11}
$$

这可以同时控制越来越多层。例如从 $r\simeq \exp(\sqrt{\log R})$ 开始保留 $o(\sqrt{\log\log R})$ 个连续倍率，(11) 仍趋零。

反过来，令 $r_-$ 为第一个大于等于 $n_R$ 的 $Q$ 次幂，由 (7) 有 $b_R(r_-)\to0$。在 $R/L$ 以下取最大的 $Q$ 次幂，其与 $R$ 的比值在 $[1/(QL),1/L]$。由固定正热距的统一结果，先选足够大的固定 $L$，再慢选 $L=L(R)\to\infty$，使该次幂 $r_+$ 满足 $\operatorname{Re} b_R(r_+)\ge c$ 且 $r_+\gg r_-$。因此这些相邻时间矩阵元的差望远镜相加后有正常数。任给上面 (5) 的 $w$，加权 Cauchy–Schwarz 给

$$
\sum_{r_-\le Q^j<Q^{j+1}\le r_+}w(R/Q^j)
       |b_R(Q^{j+1})-b_R(Q^j)|^2
\ \ge\
\frac{c}{\sum_{\ell\ge\lfloor\log_Q(R/r_+)\rfloor} 1/w(Q^\ell)}
\longrightarrow\infty . \tag{12}
$$

这证明 (1)，也给任意可积权的速率。式 (10) 针对所选向量的普通正交投影，(12) 直接针对实际观察到的加权差，不需假设这些波形是锐能量投影。

## Poisson 端点的分辨率

对点源运输可以量化误差如何进入上述单站四点。在同一三维格取最近邻 Gaussian 格林函数 $G_0$，把它的 Coulomb 振幅调到 $A$。令 $\varepsilon(m)=\sup_{|z|_\infty\ge m}|G(z)/G_0(z)-1|$，则 $\varepsilon(m)\to0$。用 $\mathsf p=\mathsf P/R$ 记微观横动量，$\kappa(k)$ 由 $\cosh\kappa(k)=1+\sum_{i=1}^2(1-\cos k_i)$ 定义。$P_n=e^{-n\kappa(\mathsf p)}$ 的平移卷积系数非负且总和为一，它是简单随机游走从第 $n$ 层首次到达零层的横向位置律。对每个横向 Fourier 模，垂直方向的离散调和递推给出上述乘子。由首次到达的 Markov 性，$G_0$ 在上半空间的点值由这份 Poisson 核精确恢复。

因而对 $m,n\ge1$，原磁向量满足

$$
\|(T^n-P_n)T^m Z_0\Omega\|^2
   \le 4\varepsilon(2m)\,G_0((2m+2n)e_3). \tag{13}
$$

平方展开的三个真实热核分别是一个点值、一次 Poisson 平均和两次 Poisson 平均。每项的最小纵距为 $2m$。在 $G_0$ 下三项均等于 $G_0((2m+2n)e_3)$，故各自的相对误差可以直接相加。这把连续 Poisson 端点的反射范数比较写成全部整数层上的原二点误差。[端点输运及其反射空间](poisson-endpoint-transport.md)

例如 $m=n=r\to\infty$，在 $rh$ 与 $r\kappa(k)$ 都位于固定紧区间、二者相差至少 $\delta>0$ 的联合谱窗中，(13) 的两个热乘子相差至少 $c_\delta>0$。故该窗的真空单磁化质量至多 $C_\delta\varepsilon(2r)/r$。这控制把未来磁端改为平面 Poisson 平均的方向。归一化该方向再做回归时，其小反射范数又进入分母。

## 完整正谱在一段中间尺度的实际量级

若在第二份正谱上放开磁循环投影，还能确定其领先系数。令 $m_\ell^+$ 为半宽 $\ell$ 的三维加号边界盒中心磁化。对 $\ell=\lfloor R/2\rfloor$、$P_B={\bf1}_{D\le B}$，在原转移上有

$$
\|P_B[Z_0T^n Z_y-G((y,n))T^n]P_B\|_{\rm op}
 \le C_B m_\ell^+,\qquad
\|P_B Z_0T^n Z_y P_B\|_{\rm op}\le C_B[G((y,n))+(m_\ell^+)^2] . \tag{14}
$$

先在两个外侧各添 $R$ 个整数热步。自旋基底中，所得核除以 $T^{2R+n}$ 后是固定前后两个外层配置时两个中间自旋的条件乘积均值。对任意外层，将其与平衡层律共同夹在两种极端边界之间。单调耦合中，一枚中间自旋受外层改变的概率至多 $m_\ell^+$，由以该点为中心的内立方盒比较。两点并集界给第一式的逐项误差。对第二式，条件协方差非负，且由 Ding–Song–Sun 上盖为撤去外场后的自由条件图二点，再由 GKS 上盖为完整二点；两个条件磁化各自绝对值至多 $m_\ell^+$。逐项以正收缩核 $T^{2R+n}$ 上盖，得算子范数控制，在低能两端撤去外加的热步至多付 $e^{2B}$。可先在有限圆柱用其自身的平衡二点，再固定 $R$ 耗尽。这里用的外层条件直接出自原 Gibbs 转移。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

取任何 $r=r(R)\to\infty$ 满足 $r=o(R)$ 和 $r m_\ell^+\to0$。由临界磁化连续性总有这样的尺度。令 $\chi_{i,R}$ 是固定紧能量、动量窗中的有界波包，在子列上 $\langle\chi_{1,R},\chi_{2,R}\rangle\to c_{12}$。对固定 $t>0$ 和 $\xi\in\mathbb R^2$，以 $n=\lfloor rt\rfloor,\ y=\lfloor r\xi\rfloor$ 代入 (14)，并用 $U_y Z_0=Z_yU_y$，得到

$$
\frac{\langle Z_0\chi_{1,R},T^nU_y Z_0\chi_{2,R}\rangle}{q(r)}
 \longrightarrow \frac{c_{12}}{\sqrt{t^2+|\xi|^2}} . \tag{15}
$$

在低能、低动量窗，$T^nU_y$ 与恒等对这些波包的范数误差为 $O_{t,\xi}(r/R)$，(14) 的其余费用除去 $q(r)$ 后为 $O(rm_\ell^+)$。因此 (15) 在每个 $t>0$ 对紧 $\xi$ 集一致。取同一波包时，原联合谱在变量 $(u,k)=(rH,r\mathsf p)$ 上除以 $q(r)$ 并乘固定正热权，弱趋于相同热权乘

$$
c_{11}\,\frac{2\pi}{|k|}\frac{d^2k}{(2\pi)^2}\,\delta_{|k|}(du).
$$

确实，在 $\xi=0$ 处再取一半热权可控高能尾。把 (15) 中 $U_y$ 的实部在 $|y|\le\delta r$ 的横向格方块上取平均，对 $|r\mathsf p|\ge C/\delta$ 的 Fourier 因子模至多 $1/2$；极限特征函数在零点连续，故放缩后的横动量紧。此后整数平移可换成连续 Fourier 变量。Laplace 与 Fourier 唯一性识别该极限。

特别地，$c_{11}>0$ 时，取支撑在 $u>0$ 的固定紧连续非负测试 $\varphi$ 并使其在一段锥上为正。记 $\eta_{\rm full,R}=R^2\,2\sinh H\,d\langle Z_0\chi_R,P Z_0\chi_R\rangle$，其中 $P$ 为联合谱。则

$$
\frac{r^2}{R^2}\int\varphi(rH,r\mathsf p)\,d\eta_{\rm full,R}
\ \longrightarrow\
2A c_{11}\int |k|\varphi(|k|,k)
     \frac{2\pi}{|k|}\frac{d^2k}{(2\pi)^2}>0 . \tag{16}
$$

对本文用固定光滑磁双端制备的 $\chi_{i,R}$，(15)、(16) 还在更宽的范围成立。给定 $S=R/r\to\infty$，只需 $r(m_\ell^+)^2\le(1+\log S)^M$ 对某个固定 $M$ 成立。具体地，当 $n/r$ 留在正的紧区间、$|y|/r$ 有界时，实际矩阵元减去 $G((y,n))\langle\chi_{1,R},T^nU_y\chi_{2,R}\rangle$ 的绝对值除以 $q(r)$，有上界

$$
C S^{-1/2}+C_N[1+r(m_\ell^+)^2]\,(1+\log S)^{-N}
\quad\text{对每个固定 }N . \tag{17}
$$

为证 (17)，从每个 $\chi_{i,R}$ 先提出一个 $T^R$，再对余下的光滑紧能量乘子 $e^E f_i(E)$ 作 $e^{-E}$ 的 Chebyshev 逼近。截在 $J$ 阶的算子范数误差至多 $C_N J^{-N}$。带两个外侧热步的核 $T^R[Z_0T^n Z_y-G((y,n))T^n]T^R$ 由 (14) 证明中的条件二点上盖，其范数至多 $2G((y,n))+(m_\ell^+)^2$。这支付截尾误差，且两边乘子的截断算子范数一致有界。

截下的多项式在原热转移的幂中，系数绝对和各至多 $C7^J$。对每个幂的组合，原态只须比较一次六点与一个二点乘余四点。对局部两点 $u,v$ 及至多四枚外磁端 $w_i$，换源使两组乘积的协方差为非负。若用于这两组的换源条件失败，就有一个连通分量同时含两组的奇数枚标记。选属于该分量的一枚局部端与一枚外端，按所有选择作并集上界，再在这两个端之间换源，得到该跨组二点乘余下标记的完整偶矩。余下只有一枚局部端，它在偶矩 Wick 上界的每项中也必须与一个外端配对。故每项都含两条跨组磁腿。外端以固定的 $X_b,X_d$ 归一化，每条从局部自旋到一枚平滑外端的磁腿至多 $C\sqrt{h_R}$，其余一条外磁腿至多为常数。该界对所有上述热距及横向平移一致。$B$ 的中心化项逐项展开，相同证明适用于较低阶。外部动量截止及固定空间平均都由绝对可和的平移核付费。于是截下的贡献至多 $C49^J h_R$。取 $J=\lfloor c\log S\rfloor$ 使 $49^J\le S^{1/2}$，用 $h_R/q(r)\asymp1/S$ 获得 (17)。

所以在这些范围内，未经循环投影的正振子谱壳有精确的 $(R/r)^2$ 阶。循环投影的对数可积上界与三维非高斯子列仍待证明。
