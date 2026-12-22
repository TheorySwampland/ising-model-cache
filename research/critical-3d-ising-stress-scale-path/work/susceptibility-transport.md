# 将按分裂半径定标的完整散度带到复制终端

沿一条原磁矩收敛子列，固定[按 $\chi_b$ 定标的三次得分][sus]及其归一化 $q_b=\lambda b^2/\chi_b$、$\bar w_*$。可以选择 $s=b/R\downarrow0$ 和同一个复制时间 $U=m b^2$，使 $m\to\infty$、$U=o(R^2)$。终端在应变区 $O(b/R)$ 邻域的一次局部插入，对任意固定数目的终端磁腿，重现该原候选的**完整测试散度**至加性 $o(1)$。两点配对、连通部分、迹及几何测试的导数一并保留。终端几何副本在模板支撑范围内的两点函数已趋近平衡 voter 两点函数，相对误差趋零。

## 固定分裂比的带符号核

记 $Q=[-1,1]^3$，原协方差位移测度为 $K$，$M(s)=K(sQ)$。在 $M(s)>0$ 且边界为连续集的固定 $s$ 取 $b=\lfloor sR\rfloor$，有 $\chi_b/\chi_R\to M(s)$。令 $u_R^2=\chi_R/R^3$，$\mathcal F=\prod_a X_R(f_a)$。以 $p(z,z';\mathcal F)$ 记两个原磁槽中心化后与外磁积的混合分布密度，格点版本是 $\operatorname{Cov}(\sigma_y\sigma_{y'},\mathcal F)/u_R^2$。由[两条跨对界][cross]，这些密度有界。两个外磁腿时它包含原四点累积量及两个跨源配对。全空间的统一包络也成立：$G$ 正定，$\omega=1_B*1_{-B}/|B|$ 对格点立方 $B$ 正定且非负，故 $G*\omega$ 的最大值在零。选择 $B$ 使 $\omega$ 在一个边长与 $B$ 可比的较小立方内有常数下界，$G*\omega(0)$ 至多为较大立方中的 $\chi$。这给出任意平移小窗内的两点行和界。用边长 $cb$ 的小窗覆盖大窗即得
$$
 \chi_R/\chi_b\le C(R/b)^3.                                            \tag{1}
$$
在跨对及配对磁矩估计中将测试按宏观单位立方分拆，这些结论同样适用于以 $(1+|z|)^{-q}$ 包住的测试，$q>3$。

原[切线四点稿][tangent]把确切原格散度在固定 $s$ 的极限写为
$$
 \frac{\lambda s^2}{\bar w_* M(s)}
 \sum_\nu\int p(z,z';\mathcal F)\,
       \Delta_z\!\left[h_\nu(z)\partial_\nu j_s(z'-z)\right]dz\,dz',
 \qquad j_s(r)=s^{-3}j(r/s).                                           \tag{2}
$$
这里的 $\Delta_z$ 固定 $z'$。取 $G_{i\nu}=\partial_i h_\nu$，$\partial_\nu j$ 始终对正位移求导。用端点交换对称性平均 (2)，再沿两端点连线对 $h_\nu$、$\Delta h_\nu$ 用微积分基本定理。设 $v=(z'-z)/s$，$X=z+\theta sv$，记
$$
 I_{a,H}(G,p)=\int dX\,dv\, a(v)\int H(d\theta)\,
        G(X)\,p(X-\theta sv,X+(1-\theta)sv;\mathcal F).
$$
指标 $i,\nu$ 求和。用 $d\theta$ 表示 $[0,1]$ 上的均匀测度，(2) 精确等于 $\lambda/(\bar w_*M(s))$ 乘
$$
 -\tfrac{s^2}{2} I_{v_i\partial_\nu j,d\theta}(\Delta G_{i\nu},p)
 - I_{\partial_i\partial_\nu j,\delta_0+\delta_1}(G_{i\nu},p)
 -\tfrac12 I_{v_i\partial_\nu\Delta j,d\theta}(G_{i\nu},p).             \tag{3}
$$
例如第一项来自 $\tfrac12(\Delta h_\nu(z)-\Delta h_\nu(z'))\partial_\nu j_s$，第三项来自 $\tfrac12(h_\nu(z)-h_\nu(z'))\partial_\nu\Delta j_s$。式 (3) 没有中点 Taylor 截断。它给任意张量 $G$ 指定一种延拓，以下证明与原通量的匹配限于 $G=\nabla h$。每一项只读取 $G$ 或 $\Delta G$ 的支撑附近。

## 两个端点的模板

对式 (3) 每个 $a,H$，将 $a(v)dv\,H(d\theta)$ 推到六维坐标 $(A,B)=(-\theta v,(1-\theta)v)$，记推前的有限带符号测度为 $\mu$。其总变差有界，支撑在固定球内。对两端点作**共同平移** $(A,B)\mapsto(A+c,B+c)$，$c$ 取光滑紧支概率密度 $\rho_\delta$，半径 $\delta$。所得测度有光滑紧支密度
$$
 k_\delta(A,B)=a(B-A)\int H(d\theta)\,
                              \rho_\delta(A+\theta(B-A)).
$$
这是在锚 $X$ 上将测试平移 $-sc$。在 (3) 中的代价至多
$C\|p\|_\infty s\delta\|\nabla G\|_\infty$ 乘固定支撑体积，$\Delta G$ 项用其自身的一阶导数。总误差还须乘 $C/M(s)$。这样的操作不要求 $p$ 在端点连续。

每个终端几何读数采用一份从原态启动的对称最近邻 voter 自旋 $\eta$。单祖先生成元为 $\kappa\Delta_{\rm lat}$。固定 $s,m,\delta$，对上述有限族 $k_\delta$ 选取实模板 $L\in C_c^\infty(B_1(0)\subset\mathbb R^6)$，使
$$
 \|e^{\kappa m(\Delta_A+\Delta_B)}L-k_\delta\|_1<\varepsilon.          \tag{4}
$$
任意非空开球上的光滑紧支函数的热像在 $L^1(\mathbb R^6)$ 中稠密：若有界对偶函数湮灭热像，其热延拓在该球为零，由实解析性在全空间为零，Fourier 乘子在每个紧频域可除，故该函数为零。没有为 $L$ 假定统一振幅。

把 (3) 的三项各换成下列真实终端插入，保留显示的三个系数，公共前因子使用有限格 $\lambda\chi_R/(\bar w_*\chi_b)$，$s^2$ 使用 $(b/R)^2$：
$$
 \mathcal J_{R,L}(g)=\frac{1}{R^3 b^6 u_R^2}\!
   \sum_{x,a,d}g(x/R)L(a/b,d/b)
 \left[\eta_{x+a}\eta_{x+d}-\mathbb E(\eta_{x+a}\eta_{x+d})\right].
                                                                        \tag{5}
$$
$g$ 依项取 $G_{i\nu}$ 或 $\Delta G_{i\nu}$。后者也可将差分移到插入上，或直接将 (5) 视为分布对导数测试的作用。每一项都在被测试的应变支撑的 $O(b/R)$ 邻域。

给定原自旋，对于一对固定起点，单副本与独立两祖先读数的差是在它们相遇事件上的 $1-\sigma_{Y_U}\sigma_{Z_U}$。中心化后与原磁积配对，应用全空间跨对界，其绝对值至多 $C u_R^2/(1+|a-d|)$。此处使用三维相对游走的最终命中概率上界。由于 (5) 的模板是六维光滑函数，
$$
 b^{-6}\sum_{a,d}|L(a/b,d/b)|/(1+|a-d|)\le C_L/b .
$$
故在固定阶段，带真实合流的误差趋零。独立祖先对离散模板实施两个独立热半群，锚 $x/R$ 不发生任何位移。在归一的 $\ell^1$ 中所得核趋于 (4) 的连续热像采样。证明可将固定时间区间 $[0,m]$ 的连续热解采样，比较 $b^2\Delta_{\rm lat}$ 与连续生成元后用 Duhamel 公式，六维 $\ell^1$ 一致收缩给 $O_{m,L}(b^{-2})$。热像的尾部在配对中由全空间跨对界及其 $L^1$ 尾质量控制。由此，(4) 成本为 $C\varepsilon\chi_R/\chi_b$。对平滑紧支 $k_\delta$，有限格测试的两个内部槽是光滑紧支双变量核，故由原磁矩子列收敛趋于上述 $p$ 的相应积分。可先对核作有限秩一致逼近，再用统一包络。以上常数只依外源的一致加权大小和固定测试球。

## 所有磁腿在同一终端时间读取

另用 $N_R=\lceil R^{24}\rceil$ 份条件独立、共享同一原初态的 voter 副本，令 $\bar\eta$ 为其终端平均。置 $K_0=\kappa\Delta_{\rm lat}$，将终端磁场定义为
$$
 \widehat X_R(f)=A_R^{-1}\sum_x
       \left[(I-UK_0+\tfrac12 U^2K_0^2)f_R\right](x)\,\bar\eta_x,
 \qquad f_R(x)=f(x/R).
$$
这等价于在 $\bar\eta$ 上作固定两格半径的线性差分改进。各磁源始终共享一个磁场。假设 $ms^2\le1$，方括号的紧支和 sup 范数对固定光滑 $f$ 一致有界。给原自旋后，每条磁腿相对其条件均值的 $L^p$ 波动至多 $C_{p,f}R^3/(A_R\sqrt{N_R})$。在固定阶段，(5) 的确定性模至多 $C_{L,g}u_R^{-2}$，几何前因子在 (1) 下有界；用 Hölder 逐腿替换后此误差消失，允许任意重叠。

条件均值是原格 $X_R(f^*)$，其中 $f^*=P_U(I-UK_0+U^2K_0^2/2)f_R$。求导 $P_t(I-tK_0+t^2 K_0^2/2)f_R$ 并积分，得到
$$
 f^*-f_R=\tfrac12\int_0^U t^2 P_t K_0^3 f_R\,dt .
$$
格差及有限时间加权热矩界给 $\sup_x(1+|x|/R)^q|f^*(x)-f_R(x)|\le C_{f,q}(U/R^2)^3$，$q>3$。先对 $f^*$ 用前一节的合流、热核及 (4) 估计，换回已匹配的 $k_\delta$ 后再将磁腿换成 $f_R$，就不必以反热模板的振幅放大该误差。逐腿用加权跨对界，(3) 的总系数绝对量为 $O(\chi_R/\chi_b)$，故磁滤波的总代价至多
$$
 C_{g,f}\,(\chi_R/\chi_b)(U/R^2)^3
             \le C_{g,f}m^3s^3+o_R(1).                                \tag{6}
$$
普通磁矩则由同一加权包络、没有几何前因子的估计继承原磁场极限。

## 同一收缩族保留的结论

取盒边界质量为零的半径 $s_j\downarrow0$、$M(s_j)>0$，例如令 $m_j\to\infty$ 缓慢到 $m_j^3s_j^2\to0$。每档先使 $s_j\delta_j/M(s_j)$、$\varepsilon_j/M(s_j)$ 以及 (6) 趋零。对选定的有限族模板，再取足够大的格尺度阈值，使合流、离散热核、磁副本平均、原固定 $s_j$ 双槽磁矩及源稿中的原通量替换均以**加性**误差 $o_j(1)$ 成立，同时 $b\ge R^{9/10}$、模板范数为 $R^{o(1)}$。阈值可依原磁矩子列。对支撑、磁阶及适当固定阶导数有界的测试类，固定阶段的误差一致，固定阶段的磁矩收敛用更低范数的有限网即可。各档穷尽这些类，使模板、时间与磁场改进不依个别测试。

对 $G=\nabla h$，(5) 的上述线性组合与所有 $\widehat X_R(f_a)$ 的混合响应，减去**同截止原候选**的全散度与原磁腿的混合响应，趋于零。选择没有使用原四点分布的收敛速率，也没有用到 $s^2/M(s)\to0$。由[复制近场估计][voter]，几何副本在端点间距 $O(b)$ 的两点函数相对于公平平衡 voter 律的误差为 $O(m^{-1/2})$。这与携带带符号原四点信息相容，所用模板的振幅随档数增长。

于是原两源式的连通项与全部两点配对仍需共同匹配真实平移接触。原候选在某给定测试上若有不消失的差额，终端在同一测试保留该差额；若在某条已证分支匹配，也同样保留匹配。[原稿][sus]在无质量单一 Coulomb 高斯的条件分支已给一次散度的完整 Ward 值，本文对真实相互作用切线不提供该值。对一般张量测试不声称 (5) 已有一致混合界或等于原格某个指定通量代表；单应力分布及双应力范数仍是额外义务。

[sus]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/susceptibility-shear.md
[tangent]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/tangent-four-point.md
[cross]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/two-cross-contact.md
[voter]: voter-transport.md
