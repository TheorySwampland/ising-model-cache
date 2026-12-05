# 由原键能预算上盖暖磁路的首回距离

令 $g=G_\beta$ 为三维原零场无序态两点，$u_r,h_r=u_r/r^3,J_r=u_r^2/r^3,B_r$ 用精确临界态，$B(\beta)=\sum_z g(0,z)^2$ 用所取暖温。对于轴向相隔 $nb+O(b)$、宽度 $b$ 的两枚同形非负体窗 $X_0,X_n$，写 $K_n=2G_\beta(X_0,X_n)^2$、$H_n=\operatorname{Cov}_\beta(X_0^2,X_n^2)$、$p_n=1-H_n/K_n$。$p_n$ 是按磁腿抽端后两枚实际独立跨窗源在并整数图中接通的概率。记 $\ell_{\beta,b}=\inf\{n\ge1:p_n\ge1/2\}$。只用未改模型的磁两点和普通无源根即可在以下两种范围上盖这项首回。

## 在一整段无序温度使用增长的两个端窗

假设全部临界磁场子列高斯。取固定小 $\tau>0$。令 $R_*(\beta)$ 为满足 $(\beta_c-\beta)u_R\le\tau$ 的最大二幂。对于所有充分大的端窗宽 $b$，以 $R_b$ 记首个 $\log B_R\ge C_0 b^8$ 的二幂。取充分大的固定 $C_0$，则
$$
       \ell_{\beta,b}\, b\le C R_b
       \qquad\big(\beta_c-\tau/u_{R_b}\le\beta<\beta_c\big).          \tag{1}
$$
两枚端窗内即使逐站选定近对和远对，也可用同一个合格轴距；此时接通率按两种跨配对的实际磁权混合。任取 $\beta\uparrow\beta_c$，若 $b=o([\log B_{R_*(\beta)}]^{1/8})$，则在下述好壳的趋一权重份额上，$p_n\to1$。这个结论没有暖极点、圆柱或两点慢变振幅的附加假设。它试验的是两个亚相关长度端窗；$R_b$ 可以很大。

为证令 $r_j=2^j$、$S_j=Q_{2r_j}\setminus Q_{r_j}$、$b_j=\sum_{S_j}G_c^2$、$D_j(\beta)=\sum_{z\in S_j}\operatorname{Cov}_\beta(E_0,E_z)$，$E_z$ 为同向近邻键能。取足够大固定 $C_1$、小固定 $\kappa$，在 $q_c(C_1r_j)\ge\kappa h_{r_j}$ 的好壳取权 $J_{r_j}/B_{r_j}$。至 $R$ 的总权 $\asymp\log B_R$。这是好壳求和对任意固定倍率 $C_1$ 的结论；坏壳的 $(C_1r_j)^3q_c(C_1r_j)^2$ 仅占总权至多 $C\kappa^2$ 倍。[好壳的选取与求和 (8)](vacuum-root-scale-flow.md)

这些好壳在所有 $r_j\le R_*(\beta)$ 都有 $q_\beta(20r_j)\ge c h_{r_j}$。取 $C_1$ 大到盖住 $[20r_j,25r_j]$ 环的 $\ell^1$ 距离。该环内临界磁量至少 $c r_j^3h_{r_j}$；在 $Q_{25r_j}$ 内，暖临界两点的 $\ell^1$ 差除以 $u_{r_j}$ 至多 $C/M+C_M(\beta_c-\beta)u_{r_j}$，先选固定 $M$ 再定 $\tau$。留下的暖环质量由 MMS 给所需轴腿。前述壳预算 (10) 在这里确实适用，因为取小 $\tau$ 有 $\xi_\beta\ge c R_*/\sqrt\tau$。[原自由盒的近临界比较 (2)、(6)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md) · [同一真实暖温的原键壳预算 (10)](neutral-current-sprinkling-range.md)

对 $r_j\ge C b$，令 $n_jb$ 为最接近 $10r_j$ 的整倍 $b$；每条跨窗磁腿在 $[c h_{r_j},C h_{r_j}]$。任意分别位于两窗内的单位键 $e,f$ 均有 $\operatorname{Cov}_\beta(E_e,E_f)\le C D_j(\beta)/r_j^3$。确实上盖的轴能量取在至少 $8r_j$ 的距离，而 $S_j$ 内每个能量相关均下盖距离 $6r_j+1$ 的轴能量。[同温键能在所有格方向的比较 (1)](thermal-angular-supply.md)

在两窗分别用长至多 $C b$ 的格路连接选中的两端。若全部跨腿一致可比，固定另两端时，协方差除以两根磁腿的几何均值，双侧可比于一个 Hilbert 空间的平方距离。向量含归一四阶 Gram 向量和两根磁腿之比的半对数；标量修正来自 $\cosh t-1\asymp t^2$ 于有界 $t$。因此在一边沿路用平方三角不等式，再在另一边使用，得两对乘积的协方差至多 $C b^2\sum_{e,f}\operatorname{Cov}(E_e,E_f)$，其中 $e,f$ 各在自己的格路。对长度 $b,b'$ 两侧，得到的分离率至多 $C b^2(b')^2D_j/J_{r_j}$。就等宽情形，(10)、$b_j\le C J_{r_j}$ 及固定倍的临界泡比较给
$$
  \sum_{\substack{C b\le r_j\le R_*\\j\text{ 好}}}
       \frac{J_{r_j}}{B_{r_j}}(1-p_{n_j})^2\le C b^8 .               \tag{2}
$$
近距被扣部分的总权至多 $C[1+\log B_{Cb}]$，且 $B_{Cb}\le C'b$ 由三维红外界。取 $R=R_b$ 或 $R=R_*(\beta)$，分别得到 (1) 和高份额结论。小窗位置与暖实验在整个求和中一致，只有它们之间的轴距按壳改变。[两条真格路上的 Gram 比较 (8)](../../critical-3d-ising-spde/work/dynamic-wick-square.md)

## 将单份中性根费用移至真正的两粒子阈值

取一个普通无源整数的原点奇分量 $C$，$w(z)=\Pr(z\in C)$。也可用未加补键的完整单色整数分量。设 $m=\xi_\beta^{-1}$。以下估计只需原无序态，常数对所有充分近临界温度一致：
$$
   \sum_{z\in\mathbb Z^3}e^{2mz_1}
        \left(\frac{w(z)}{g(0,z)}\right)^2\le C B(\beta).           \tag{3}
$$
$w(z)$ 可换为与 $0,z$ 入射的两枚不同实键的能量协方差，改变模型常数。因为一个同时经过两键的普通单色简单奇圈贡献至少 $\beta^2\operatorname{Cov}(E_e,E_f)$。此处用原奇分量即可。[一枚单色真奇圈经过两枚实键 (3a)](parallel-line-current.md)

固定 $\beta$、有限集 $S$，再让双真空靶点 $y=Ne_1$ 趋于无穷。固定 $z$ 时 $g(y,z)/g(y,0)\to h(z)=e^{m z_1}$：原无序两点的方向一致 Ornstein–Zernike 公式中前因子在固定平移比中相消，轴向逆相关长度的切向导数因格对称而为零。这里没有用变化温度的一致渐近距离。[Campanino–Ioffe–Velenik，定理 A](https://www.unige.ch/~velenik/papers/CIV01.pdf)

对有限 $S\subset C$ 取非负站权 $t$，在来自 $y$ 的另一份独立双真空根上按 $t_z/g(y,z)$ 数其中的 $S$ 站。均值为 $\sum_S t_z g(y,z)$，二矩由真实三访上盖为 $2\sum_{u,v\in S}t_u g(u,v)t_v$。除以 $g(y,0)^2$ 后，对有限截断上各个 $S$ 先取格距极限，再扩大截断。原单根与该双真空根的相遇上盖给
$$
 E\sup_{t\ge0,\,\operatorname{supp}t\subset C}
          \frac{(\sum_z t_z h(z))^2}{\sum_{u,v}t_u g(u,v)t_v}\le C .
$$
上确界只取有限支撑，空集取零。对确定非负站权 $t$ 用此式、Cauchy–Schwarz 和 $\Pr(u,v\in C)\le2g(0,u)g(u,v)g(0,v)$，得 $(\sum t_z h(z)w(z))^2\le C\sum t_u g(0,u)g(u,v)^2g(0,v)t_v$。平方磁核的 $\ell^2$ 算子范数至多 $B(\beta)$。令 $t_z g(0,z)$ 在有限集上正比于 $h(z)w(z)/g(0,z)$，再耗尽即为 (3)。全程未把暖磁腿换为临界磁腿。[普通根与双真空远靶、真实三访 (3)、(6)–(7)](neutral-current-sprinkling-range.md)

例如以 $I_\beta(L)=\sum_{0\le z_1\le L}e^{2mz_1}g(0,z)^2$ 为纯暖两点的累计量。对两个同向原近邻端对，$K(z)\ge g(0,z)^2$，故按上述倾斜磁权抽远键同行位移时，分离率的平方均值至多 $C B(\beta)/I_\beta(L)$。每个固定 $\beta<c$ 都有 $I_\beta(\infty)=\infty$，由原两点渐近在 $|z_\perp|\le c_\beta\sqrt{z_1}$ 内逐层给 $c'_\beta/z_1$。比较常数 $C$ 对近临界统一，而 $I_\beta(L)$ 按真实两点读取。这里的远键横址亦参加抽样。

## 保重自由柱中的多项式首回上盖

令 $a=\lceil\xi_\beta\rceil$。取先前已指定的自由柱 $\Gamma\times\mathbb Z$，横宽 $Ka$，真奇磁隙 $m_o$ 满足 $a m_o\le M$，一枚中央体窗在最低奇能的磁权至少 $s_0 h_a$。沿用中央相隔固定倍 $a$ 的暖腿均 $\asymp h_a$ 的原温支。此时对柱中的宽 $a$ 窗，
$$
         \sum_{n\ge n_0}(1-p_n)^2\le C_{K,M,s_0}
                                      \frac{a^8 B(\beta)}{J_a},
 \qquad \ell_{\beta,a}\le n_0+C_{K,M,s_0}\frac{a^8 B(\beta)}{J_a}. \tag{4}
$$
$n_0$ 只是留出固定缓冲所需的整数。这给物理距离 $a\ell_{\beta,a}$。旧逐层有限能估计需用随截面直径指数增长的长度。式 (4) 允许奇松弛隙趋零，未假设普通源的贯穿块数或可见偶谱边。[原自由截面逐层有限能 (1)–(4)](../../critical-3d-ising-lorentzian/work/cylinder-pair-threshold.md) · [前述强奇柱和中央单站奇权](odd-transfer-magnetic-contact.md)

在固定柱重复 (3) 的远靶证明。$v_x=\langle0|\sigma_{x_\perp}|o\rangle$，Perron 给磁腿比的极限 $h_x(z)=e^{m_o(z_1-x_1)}v_z/v_x$。近起点 $x$ 可任选，平方磁核的行和至多全格 $B(\beta)$。不加补币时的原根相遇比较对有限自由图成立，因其两次揭根只用删域 GKS，继而耗尽柱长。于是逐固定近键 $e$ 的指定端 $x$ 都有
$$
 \sum_{z}h_x(z)^2\,
    \frac{\operatorname{Cov}_\Gamma(E_e,E_{f(z)})^2}{g_\Gamma(x,z)^2}
          \le C B(\beta),                                           \tag{5}
$$
$f(z)$ 的三个方向可分别使用。柱内单色奇圈的热能下盖也是同一有限图换色式。中央每个 $v_z\asymp\sqrt{h_a}$。距离 $(n+O(1))a$ 的任意两个中央测试站之间，
$$
                  g_\Gamma(x,z)\asymp h_a e^{-m_o n a}
                       \qquad(n\ge n_0).                             \tag{6}
$$
上盖在奇谱中从两端各留 $\asymp a$ 的时间作 Cauchy–Schwarz，使用对角有限时磁腿的上盖。为证下盖，先取两枚同形、法向各与相应测试站错开固定比例 $a$ 的体窗。两窗之间的转移是正矩，最低奇原子给 $c h_a e^{-m_o n a}$。向左站作一次真实两访中转，再向右站作一次，使用上盖 (6) 控制远腿、$c h_a$ 控制中转窗到相应测试站的近腿，以及每个中转窗最多 $C a^3u_a$ 的内腿和。在第一步把右端仍按原体窗取平均即可。两次中转的常数均与 $n$ 无关。[原自由图的两访中转 (4)](odd-transfer-magnetic-contact.md)

在两枚端窗中分别按既定坐标次序连独立抽到的两站，每条路长至多 $C a$，每枚键被所选路使用的概率至多 $C a^{-2}$，因为另两个坐标均由端点固定。两侧各自独立的地址平均和 (6) 使两路的 Gram 比较给 $H_n\le C a^{-2}\sum_{e\subset P,f\subset P_n}\operatorname{Cov}_\Gamma(E_e,E_f)$。各有 $O(a^3)$ 枚键，Cauchy–Schwarz 给 $H_n^2\le C a^2\sum_{e,f}\operatorname{Cov}_\Gamma(E_e,E_f)^2$。由 (5)、(6)，对每个 $e$，将远窗的所有 $f$ 及所有 $n$ 同时求和，有 $\sum_{n,f}e^{4m_o na}\operatorname{Cov}_\Gamma(E_e,E_f)^2\le C h_a^2 B(\beta)$；不同 $n$ 的远窗至多固定重叠。再乘回 $O(a^3)$ 枚近键和每次的 $K_n^{-2}\lesssim h_a^{-4}e^{4m_ona}$ 即得 (4)。此处只有强奇柱一项使用原子假设。全格 (1)–(2) 已在真实温段上给出增长端窗的首回，(4) 在一倍相关长度仍远高于强奇谱所需的 $(\log(1/d_{Ca}))^2$ 量级。
