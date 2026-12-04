# 两枚零壳势的磁钟与确定自由盒出口

取三维精确临界原态，假设所有大格距有 $q(r)\asymp r^{-3/2}\ell(r)$，$\ell>0$ 慢变。写 $n=R^3$、$u=\chi_R$。在一个固定放大立方上取至少为一的非负光滑体窗，其原方差归一负四阶为 $d_R$。对每个充分大的整数 $R$，
$$
  m_R=\beta_c\sum_{i\in Q_R,\ z\notin Q_R,\ i\sim z}G_{Q_R}^{\rm f}(0,i)
                     \ \ge\ c\,d_R^{-1/8}.                            \tag{1}
$$
检验仍在原格的一批固定站点开均匀钟。两枚有号源在同格从属参照中都在壳上产生零磁势，故真实平方跳的终端预算从 $T^3\sqrt{d_R}$ 降为 $T^2\sqrt{d_R}$。投回单中心立方出口时用的是这些源的内外部分，而清除试验始终在同一个图上进行。[原钟的平移平方预算 (2)](separator-dose-rate.md#终端系数只付空间平方平均) · [自由盒的逐端出口 (10)](separator-root-occupation.md#厚壳中只测盒心的出口总量)

## 让精度源在固定立方内实现

在格胞内积 $\langle v,w\rangle_n=n^{-1}\sum_x v_x w_x$ 中，原协方差算子是 $A=G_c/u$，对应的磁读数为 $(nu)^{-1/2}\sum_xw_x\sigma_x$。同格 Markov 参照为 $B=F(\mathcal L)/u$，精度为 $Q=u\,p(\mathcal L)$、$p=1/F$，$\mathcal L$ 为最近邻格 Laplacian。对任何固定倍数盒的行列限制有 $\|A-B\|_{2\to2}\le C R^{-\zeta}$，某个固定 $\zeta>0$。$Q$ 在相距固定比例 $R$ 的两站间有负的非对角项，其绝对值至少 $c/n$。这两条分别来自原格位置谱比较和 $p$ 在 $[c/R^2,C/R^2]$ 非零的缩放跳谱；双侧慢变包络已足够。另有 $p(R^{-2})\asymp1/u$。[同格有限精度和实跳的证明](separator-dose-rate.md#同一格上保住可变小球的跳跃)

分 $I=Q_{\lfloor R/4\rfloor}$、$P=Q_{2R}\setminus I$、$O=\mathbb Z^3\setminus Q_{2R}$。固定非负、非零、光滑的采样势 $\phi,\psi$，支撑分别紧含在 $I$、$O\cap Q_{4R}$ 的宏观小球内；两源高度均为一阶。在全格取 $w=Q\phi,v=Q\psi$。于是 $Bw=\phi,Bv=\psi$，可由 Fourier 乘子相消或暂加质量后送到零得到。这两枚有号精度源原本有长尾。对 $\phi$ 或 $\psi$ 所得的 $w$ 均有
$$
       \|w\|_\infty\le C,\qquad
       \sum_x\sup_{a\in Q_R}|w(x+a)|\le Cn .                          \tag{2}
$$
事实上 Bernstein 表示写 $p(\lambda)=p(0)+b\lambda+\int(1-e^{-t\lambda})\,\nu(dt)$。光滑性给 $\|(1-e^{-t\mathcal L})\phi\|_\infty\le C\min(1,t/R^2)$，由 $u p(R^{-2})\le C$ 即得第一式。在距势支撑至少 $cR$ 处，$w$ 是负跳核对该非负势的卷积。该核在 $|y|\ge cR$ 的行和至多 $C p(R^{-2})$：格简单游走的二阶矩给 $\Pr(|X_t|\ge cR)\le C\min(1,t/R^2)$，再按 $\nu$ 积分。为计远部的平移上确界，在卷积中改用 $\sup_{a\in Q_R}\phi(z+a)$，它有 $O(n)$ 总量；其余固定倍数盒用第一式。证得 (2)。

选 $K=Q_{8R}$ 并令 $a$ 在 $Q_R$ 均匀。对 $K+a$ 外的实际精度源，用参照过程的首次入盒次概率核 $H_{K+a}(x,y)$ 扫回该盒，若过程永不入盒则不加任何质量。平均这些**源**后得实际要使用的确定格权
$$
  w^\#(y)=E_a\!\left[\mathbf1_{y\in K+a}
       \left(w(y)+\sum_{x\notin K+a}w(x)H_{K+a}(x,y)\right)\right]
$$
以及同样的 $v^\#$。强 Markov 性给在共同核 $Q_{7R}$ 上逐点 $Bw^\#=\phi$、$Bv^\#=\psi$。确实从盒外访问任一盒内站的 Green 核，可先在首次入盒位置分解。两份新源都支撑在 $Q_{9R}$，且 $\|w^\#\|_\infty+\|v^\#\|_\infty\le C$：把出发点写成 $x+a$，对每个固定 $x$ 有 $\sum_{a\in Q_R}H_K(x,y-a)\le1$，再用 (2) 并除以 $|Q_R|$。移盒平均在此把可能集中的首次入点摊开，之后的物理钟不随机移动。

由于 $v$ 的盒外尾非正，在 $I$ 上有 $v^\#\le v=Q\psi$。因此保有固定的精度交叉项
$$
             -\langle\phi,v^\#_I\rangle_n\ge
                -\langle\phi,Q\psi\rangle_n\ge c_0>0 .               \tag{3}
$$
右端可只计两势正平台间的格跳。即使扫回的源落在内核，它也与所需的符号相同。这一步不要求原 Ising 的格精度本身有 Markov 符号。

## 删域噪声及两源抵消

壳上每站用速率 $1/u$ 运行到 $T\ge1$。以 $\mathcal A_T=E G_{H_T}/u$ 表原双真空清除后的归一磁核，$A_T=A-TA_{\cdot P}(I+TA_{PP})^{-1}A_{P\cdot}$ 为同格原高斯 ridge。写 $E_T=A_T-\mathcal A_T$。真实冻结终端的平方漂移给 $0\preceq E_T\preceq A$。因 $w^\#,v^\#$ 参考势在 $P$ 恰为零、源的格胞 $L^2$ 范数有界，同格比较给 $\|(A w^\#)_P\|_{2,n}+\|(A v^\#)_P\|_{2,n}\le C R^{-\zeta}$。因此原终端向量 $(I+TA_{PP})^{-1}(Aw^\#)_P$ 的格胞 $L^2$ 范数至多 $C R^{-\zeta}$。在 $Q_{7R}$ 的有界测试上还有 $\|A_T w^\#-\phi\|_{2,n}+\|A_T v^\#-\psi\|_{2,n}\le C(1+T)R^{-\zeta}$，此处左边仅取该盒。

对 $w^\#$ 在[真实终端噪声 (1)–(2)](../../critical-3d-ising-free-tangent/work/bulk-mask-increment.md#冻结终端线性系数的正误差)中保留终端向量本身的范数。第一项平方跳至多 $CT\sqrt{d_R}$；第二项由[平移平方平均](separator-dose-rate.md#终端系数只付空间平方平均)至多 $CT\sqrt{d_R}R^{-2\zeta}$。故 $T=R^{o(1)}$ 时
$$
       E_T(w^\#,w^\#)+E_T(v^\#,v^\#)\le C T^2\sqrt{d_R}.             \tag{4}
$$
各双线性型使用格胞内积。截断源 $v_I^\#,w_I^\#$ 虽未必有小的壳势，其 $E_T$ 二次型只需用原方差 $A$ 的统一常数上盖。正定 Cauchy 因此给混合替换费用 $CT d_R^{1/4}$。以下对 (3) 的非零内积及 $\langle w_I^\#,\psi\rangle_n=0$ 分别把两枚势换为 $\mathcal A_T w^\#,\mathcal A_T v^\#$，得到
$$
 c_0\le
 \left|\langle v_I^\#,\mathcal A_T w^\#\rangle_n-
              \langle w_I^\#,\mathcal A_T v^\#\rangle_n\right|
      +C T d_R^{1/4}+C(1+T)R^{-\zeta}.                              \tag{5}
$$
两项中内核至内核的部分由对称性准确相消。对内核至 $P$，壳子块耗散界 $\mathcal A_{T,PP}\preceq I/T$ 及原内核方差上盖给 $C/\sqrt T$。对内核至 $O$，先取源的绝对值（余图二点逐项非负），再在每个内端 $x$ 的 $x+Q_R$ 作 Simon–Lieb。所有出口均在同一片 $P$，所有外端皆在该移动盒外。壳源是内端权与总质量 $m_R$ 的单中心出口核卷积，其格胞 $L^2$ 范数至多 $C m_R$。用同一壳耗散界以及外源的有界原方差，得 $C m_R/\sqrt T$。这两个步骤对已扫回的有号源使用原余图，未把参照游走的首次入点换成 Ising 的真实格点出口。

在 (5) 取 $T=c_1 d_R^{-1/4}$，固定 $c_1>0$ 足够小。反泡图及正则边际给 $d_R^{-1}=R^{o(1)}$，故有限尺度的 $R^{-\zeta}$ 误差趋零。若 $T\ge1$，(5) 迫使 $1+m_R\ge c\sqrt T$；若 $T<1$，临界锐长度本身给 $m_R\ge1$。合并并调整常数即证 (1)。所有真实清除比较均可在每个固定 $R,T$ 先自由耗尽；参照只用于预选两枚有限源及界定初始格磁势。

## 把内源铺在互相分离的自由小盒

只假设双侧慢变包络时，每个充分大半径的原宽窗已满足
$$
                      d_R\ge c(1+J_R)^{-20},\qquad J_R=u_R^2/R^3.    \tag{6}
$$
用真实易感率选择小盒的尺寸，常数可依包络，幂次没有 Potter 损失。更一般地，只设 $q(r)=r^{-3/2+o(1)}$。记 $h_R=u_R/R^3$、$H_R=u_R/R^{3/2}$，取足够大固定 $C_*$，设
$$
 \begin{split}
    A&=1+J_R+H_R R^{-1/2}\sum_{l\le C_*R}(l+2)q(l),\\
    L&=1+\frac{\sum_{Q_{C_*R}}G^{3/2}}{R^3 h_R^{3/2}} .
 \end{split}
$$
在原从属参照的精度矩阵 $Q=u_Rp(\mathcal L)$ 上，以 $\jmath_R$ 记 $1$ 和 $R^3\min_{R\le |x|_\infty\le 5R}[-Q(0,x)]$ 的较小者。它由原零横动量的二点谱预先定出。在 $\jmath_R\ge R^{-o(1)}$ 的任一列上，每个充分大的半径有
$$
         d_R\ge c\,\frac{\jmath_R^{12}}{L^2}
                   \max\big\{A^{-20},\, m_R^{-8}\big\}.              \tag{6a}
$$
两侧慢变包络给 $\jmath_R\ge c$、$L\le C$、$A\le C(1+J_R)$，故 (6a) 推出 (6)。一般边际允许跳率、历史磁幅和真自由盒出口分别定价。

在整数 $k\in[R/3,R/2]$ 上均匀取宽度，再取该宽度的 Duminil-Copin–Panis 六面折叠真自由子域，条件于含原点，其概率一致为 $1-o(1)$。各域的原 Simon–Lieb 出口核取这两次平均，得支持在 $Q_{R/2+1}$ 的确定核 $\bar p$。逐站有
$$
       0\le\bar p(y)\le
        C\left[J_R\,G(y)/u_R+
             \frac{H_R}{R^{7/2}}\sum_{l\le C_*R}(l+2)q(l)\right]
       \le C A\,[G(y)/u_R+R^{-3}].                                  \tag{7}
$$
离某折面 $cR$ 以上，该面逐键期望由 $C h_R G(y+e)$ 支配，其中 $e$ 是近邻偏移，GKS 给 $G(y+e)\le G(y)/G(e)$。离面 $l<cR$ 时，差分与像点腿的乘积至多 $C h_R(1+l)q(\lfloor c l\rfloor)/R$，由离对角格梯度及 $q(c'R)\le C h_R$。对固定 $y$ 和面朝向，每个 $l$ 只有固定数量的 $k$，故再除以宽度选择数量 $\asymp R$，得到 (7)。每一份真实删点图对每个域都满足出口上盖，因而也对预先固定的平均核成立。[六面折叠的逐键式](https://arxiv.org/html/2404.05700v2#S2) · [删余图中的预选出口核](../../critical-3d-ising-lorentzian/work/stopped-shell-contact.md#选定一张短跳费用小的确定图)

固定小常数 $\epsilon>0$，选首个整数 $s$ 使 $u_s\ge\epsilon u_R/A$。相邻半径的易感率比有统一上界，故 $\lambda=u_s/u_R\asymp\epsilon/A$。这里 $A=R^{o(1)}$，所以 $s\to\infty$。滑动红外给 $\lambda\ge c(s/R)^2$，事先取小 $\epsilon$ 保证 $s<R/100$。置 $\delta=s/R$，在 $Q_{R/4}$ 中以均匀立方网格放置 $N\asymp\lambda\delta^{-3}$ 枚半宽 $s$ 的不交小盒，中心间距 $\asymp R N^{-1/3}$。数量可向适当的整数立方取整，因为 $\lambda\delta^{-3}\ge c/\delta$。小盒并为 $I$，钟布满 $P=Q_{2R}\setminus I$。取 $f\ge0$ 在每个小盒的中心平台放总权 $R^3/N$，高度至多 $C/\lambda$，平台至本盒边界的余量至少 $s/2$。

对于工作盒中的所有 $y$，
$$
 \frac1{u_R}\sum_{z\in I}G(z-y)\le C(\lambda+N\delta^3)\le C'\lambda .
$$
离 $y$ 最近的一批固定数目的小盒各付 $C u_s$，由 MMS 或径向壳求和。其余网格胞的直径不超过其至 $y$ 距离的固定小倍数；对一枚中心距 $t$ 的盒，取 $C s^3 q(ct)$。按半径分壳，每壳至多 $C N(t/R)^3$ 枚中心，而各壳的 $\sum t^3q(ct)\le C u_{C_*R}\le C' u_R$。这给其余部分的上盖。于是 $\sup (Gf)/u_R\le C$ 于工作盒，归一 $V_f\le C$。用 (7)，只保留两端都在 $I$ 的出口核行、列和至多 $C A\lambda\le1/2$，选小固定 $\epsilon$ 即可。对每份实际删域反复用出口核，留在 $I$ 的历代源权逐站和至多 $2\|f\|_\infty$，第一次落出 $I$ 一定在 $P$。再卷积一次，确定壳源逐站至多 $C A\lambda\|f\|_\infty\le C A$。故任何在 $Q_{2R}$ 外、支撑在固定倍数工作盒内的有界非负磁源 $g$ 都有
$$
                    \mathcal A_T(f,g)\le C A/\sqrt T .               \tag{8}
$$
所有小盒共用一张清除余图，从一枚盒进入另一枚盒的出口已经计入。

取前面固定外球上的非负势 $\psi$，使其与整个 $Q_{R/4}$ 的站间距离在 $[R,5R]$，用同一移盒平均扫回其精度源 $v^\#$。由此 $v^\#\le-c_1\jmath_R$ 在整个 $I$ 成立，且在 $\operatorname{supp}\psi$ 外处处非正。原模型另有一项与剂量无关的正质量，
$$
                   \mathcal A_T(f,\mathbf1_I)\ge c u_s/u_R .          \tag{9}
$$
固定中心平台的一端 $x$，另一端在 $x+Q_{\theta s}$，$\theta>0$ 足够小且固定。在 $xy$ 源加真空中，完整根抵达本盒任一给定面的概率至多 $2G(x,\vartheta y)/G(x,y)$，$\vartheta$ 为该面的反射。这由不触面的概率至少 $(1-G(x,\vartheta y)/G(x,y))^2$ 得到。按 $y$ 的磁权相加，六面的总费用相对 $u_{\theta s}$ 至多 $C(\theta s)^3q(cs)/u_{\theta s}\le C'\theta$，因为 $s^3q(cs)\le C u_s$ 且滑动红外给 $u_{\theta s}\ge c\theta^2u_s$。故至少一半磁权的完整根留在自己的盒内，任何 $P$ 上的钟都无法击中它。再按内源端权求和，即得 (9)。[有源加真空不触镜面的下盖 (2)–(3)](../../critical-3d-ising-lorentzian/work/folded-brownian-barrier.md#真不触面的完整记录)

在整个 $P$ 上有 $Bv^\#=\psi=0$。现在真实平方跳估计中显式保留 $G^{3/2}$ 行和，(4) 的右端多付 $C L$。确实原未归一根平方预算的其余因子只用紧窗行和与正宽窗四点。移盒扫回的估计 (2) 和格行误差对 $p_*>1$ 仍统一成立，前者只需 $u_R p(R^{-2})=O(1)$。由于 $E_T(f,f)\le V_f\le C$，$\|f\|_{2,n}\le C\lambda^{-1/2}$、$\langle f,\psi\rangle_n=0$，得到
$$
 |\mathcal A_T(f,v^\#)|\le C T\sqrt L\, d_R^{1/4}
                    +C(1+T)\lambda^{-1/2}R^{-\zeta}.
$$
另一方面 $\mathcal A_T$ 逐元非负。$v^\#$ 的正部在固定外球，可用 (8)；其负部经 (9) 至少支付 $c\jmath_R\lambda$。因此
$$
 c\jmath_R\lambda\le C A/\sqrt T+C T\sqrt L\,d_R^{1/4}
                  +C(1+T)\lambda^{-1/2}R^{-\zeta}.                  \tag{10}
$$
取 $T=C_0 A^2/(\jmath_R\lambda)^2$，以固定大 $C_0$ 吸收第一项。所有放大量均为 $R^{o(1)}$，最后一项为 $o(\jmath_R\lambda)$。由 $\lambda\asymp A^{-1}$ 得 $d_R\ge c\jmath_R^{12} A^{-20}/L^2$。另外，只用一个固定比例小盒作 $I$，此时 (9) 的左端有固定正下盖，内源的出界仍用 $x+Q_R$ 的确定壳源，其范数至多 $C m_R$。于是 (10) 可分别以 $1,m_R$ 替换 $\lambda,A$。取 $T=C_0m_R^2/\jmath_R^2$ 得 (6a) 的另一项。若 $m_R$ 超出次幂范围，反泡图已给 $d_R^{-1}=R^{o(1)}$，只须在 $m_R\le d_R^{-1/8}$ 的半径作此试验，其余半径直接满足该下盖。式 (6a) 将边际难处集中在真实端点振幅、非局域跳率和自由出口上。即使在双侧慢变包络中，$J_R\to\infty$ 时 (6) 仍可趋零。
