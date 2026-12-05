# 同一无序温度的两端近场与全格磁根重尾

采用[两级磁谱及普通两源根 (1)–(10)](two-scale-magnetic-endpoint-mass.md)的三维最近邻全高斯反设。设 $a=a_n\ll b=b_n$、$U=U_n$；以 $U$ 归一的临界两点在 $a$ 尺度趋于质量一的 Yukawa 概率核 $\nu$，$\widehat\nu(k)=m^2/(m^2+|k|^2)$，$m>0$；在 $b$ 尺度趋于 $\delta_0+c_0|z|^{-1}\,dz$，$c_0>0$。取严格无序温度 $\beta_n=\beta_c-t/U$，$t>0$ 固定。以下也适用于零降温，或经慢对角选出的一份共同的 $t_n\to\infty$。比不同距离时全格所有键都在**同一真实温度**。

给宏距 $\tau b$ 的两端各一个 $a$ 尺度非负光滑小窗，先按真正的两端磁权取端，再抽普通同温 $xy+\varnothing$ 整根 $K$。$0<\tau\le1/8$ 在 $n\to\infty$ 时固定。分别在两端以 $a$ 为长度、$U$ 为占站单位观察，得到的两份局部测度联合趋于**两个独立 Brown 运动各自停止前的占据测度**。每个运动的生成元为 $m^{-2}\Delta$，起点按相应磁窗归一抽取，时长为与运动独立、均值一的指数随机量。用坐标减去实际起点后，两个过程都从零出发。对任一固定 $\tau$，两枚旧长度端团的总质量因此在先取格极限、再扩大端团的次序中服从 $\operatorname{Gamma}(2,1)$。余下的整根可以有很长的外部偏离。

## 在实温中保住两份协方差

对每个固定 $A>0$，$u_{A a}/U$ 与 $u_{A b}/U$ 都有上盖，故真温差乘这两种盒磁量保持有界。原近根接通给两种长度上 $(G_c-G_{\beta_n})/U$ 在紧集的总质量趋零。原尺度 $b$ 的任一穿孔紧环还有一致的逐站误差 $o(U/b^3)$。临界两点在此环的归一密度收敛可由共同的一阶格差界及已给弱收敛得到。因此若 $(z_2-z_1)/b\to y\ne0$，以 $z_i$ 为心的任意两枚固定倍 $a$ 盒内外端 $u,v$ 一致有
$$
          G_{\beta_n}(u,v)=(c_0/|y|+o(1))\,U/b^3 .                  \tag{1}
$$
域外未跟踪的磁量可以很大。特别对每个固定 $L$，$\chi(\beta_n)/U\ge u_{\beta_n,Lb}/U\to1+c' L^2$，从而 $\chi(\beta_n)/U\to\infty$；轴谱的指数长度也满足 $\xi_{\beta_n}/b\to\infty$，由 (1) 比较轴距 $Lb,2Lb$ 再令 $L\to\infty$。这一步跨温只传递实空间正质量及真实逐站误差。[单位温差内的两点质量与穿孔点态稳定 (1)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

## 将旧尺度的端云传至同一无序温度

应用[两枚端胞在真实跨腿上的漂移比较 (2)–(5)](protected-root-distance-order.md)，只须核对下列三项。旧尺度盒磁核在固定测试上强收敛到 $\nu$，来自同温局部质量收敛及 Schur 行和上盖。旧盒的无原子预算及四阶平方跳控制也保留，因为任一暖自由余图的逐站负四阶受原临界负四阶上盖。最后，固定 $y\ne0$ 后，在相隔 $yb+o(b)$ 的两旧胞之间，(1) 给归一的跨块核常数主项与磁窗规范
$$
  g_{\rm av}=(c_0/|y|+o(1))U/b^3,\qquad
  a^3g_{\rm av}/U\asymp_y (a/b)^3 .                                 \tag{2}
$$
$g_{\rm av}$ 是两端各用单位质量非负窗的两点。对两胞及其有限个旧长度的小平移，逐站上盖相对 $g_{\rm av}$ 一致有界。这项相对精度允许引用原双胞的漂移式；仅有全算子的绝对误差 $o(1)$ 不能除以 (2)。因此对以两个旧胞中心为坐标原点的站钟势 $V_i/U$ 和端窗 $f_i$，在严格无序温度也有
$$
 \lim_n E_{f_1 f_2,0}\exp[-U^{-1}\sum_{z\in K}V(z)]
   =\prod_{i=1}^2\frac{\int f_i(w)[(I+\nu V_i)^{-1}1](w)\,dw}
                           {\int f_i(w)\,dw}.                          \tag{3}
$$
原文以光滑端中心作平均；对本文固定的旧胞中心，(1) 已直接使两胞间核除以 $g_{\rm av}$ 后一致趋一，压缩的两个外测试因此仍分解为各自的积分。把各 $f_i$ 乘端点测试得到联合律。较近 $ka$ 端距则仍为同温 Yukawa 磁桥，固定 $k$ 时用旧长度的无原子和同温六面逃逸重用[原全格桥 (9)–(10)](two-scale-magnetic-endpoint-mass.md)。全部结论先固定 $k,y,t$ 再送 $n$，其后才允许让 $k,t$ 增大、$|y|$ 变小。

## 在同一枚远根上分开普通端团与长外游

以两旧尺度窗中心为 $0$、$\tau b e_1$，$0<\tau\le 1/8$ 固定。窗本身可任取固定有界形状。写 $Z=|K|/U$，归一的两端磁腿为 $(c_0/\tau+o(1))U/b^3$，其取权不在以下尾率中重复支付。对 $L\ge2$ 固定，$Z_L=|K\cap(Q_{2Lb}\setminus Q_{Lb})|/U$。热端全部矩均在 $\beta_n<c$ 取。一次访问与 (1)、两访上盖以及真实镜面逃逸给
$$
 \liminf_n E Z_L\ge c\tau L,\qquad
 \limsup_n E Z_L^2\le C\tau L^3,\qquad
 \limsup_n P(K\not\subset Q_{Lb})\le C\tau/L .                      \tag{4}
$$
常数对 $\tau,L$ 一致，起始 $n$ 可以依二者。壳内与两端各自的磁腿都为 $\asymp U/(Lb^3)$；二访的中腿行和至多 $C U(1+L^2)$。逃逸上盖将真源分别沿六面反射；像端腿和原端腿之比为 $O(\tau/L)$。于是从一访中扣去 $Z_L<c' L^2$ 的部分至多 $C c'\tau L$，剩余作二矩比较，得到
$$
                 \liminf_n P(Z_L\ge c' L^2)\ge c''\tau/L .          \tag{5}
$$

在 $Q_{Lb}$ 内还可扣除旧尺度的两枚端团。写 $I_M$ 为两个以端窗中心为心、半宽 $M a$ 的盒内归一占站总和。对每个固定 $\tau,L$，
$$
 \lim_{M\to\infty}\limsup_n
     E\big[|K\cap Q_{Lb}|/U-I_M\big]\le C\tau L .        \tag{6}
$$
证明时可先固定磁端窗内的站 $x,y$。一访未归一权为 $G(x,z)G(z,y)$。在两个半宽 $\lambda b$ 的端球，各自的另一条长腿除以原端腿为 $1+O(\lambda/\tau)+o_n(1)$，$\lambda<\tau/4$；短腿在格极限、再送 $\lambda\downarrow0$ 后恰得一份 $U$。两球外按穿孔点态收敛作黎曼和，其归一积分至多 $C\tau\int_{Q_L}|z|^{-1}|z-\tau e_1|^{-1}dz\le C'\tau L$。旧尺度端盒本身的一访因同一长腿比趋一，在 $M\to\infty$ 后各得一份 $U$；$\nu$ 的总质量为一，端窗内的有限平移不改这个极限。这些估计对所用端窗一致，故两份白质量在均值中确实恰被扣除。

令 $S\sim\operatorname{Gamma}(2,1)$。由 (3) 先取 $n$ 再增大旧尺度端盒，$I_M$ 的极限递增至 $S$。对任意 $0<\eta<1$ 和 $z\ge2$，由 (4)–(6) 得
$$
 \begin{aligned}
 \liminf_nP(Z>z)&\ge \max\{(1+z)e^{-z},\,c\tau/\sqrt z\},\\
 \limsup_nP(Z>z)&\le [1+(1-\eta)z]e^{-(1-\eta)z}
                                  +C_\eta\tau/\sqrt z .              \tag{7}
 \end{aligned}
$$
下盖用两端团以及 $L=C\sqrt z$ 的外壳，取严格裕量使 (5) 的门槛大于 $z$。上盖先付根离开 $Q_{Lb}$ 的概率，再用并集将余下事件分成 $I_M\ge(1-\eta)z$ 或外部剩余站超过 $\eta z$；分别用 (3)、(6) 后取 $L=2\sqrt z$。因而对任何固定 $\lambda>1$，在 $z\ge\lambda\log(1/\tau)$、$z\ge2$ 整段，(7) 在先固定 $(\tau,z)$ 的格极限上给 $\asymp_\lambda \tau/\sqrt z$。例如取 $\eta$ 使 $(1-\eta)\lambda>1$，上盖的指数项可由所写幂尾支付。对 $\tau\downarrow0$、$z\uparrow\infty$ 可慢选共同三角列，不能据此断言某个给定 $n$ 的无穷远尾仍为幂律。

由 (4)，同一严格无序温度的整根在这个宏距上的归一均值可趋于无穷，即使普通中位数在 $\tau\downarrow0$ 的次序中仍有界。近场部分保留旧质量 $m$ 的普通扩散和指数终止；(5) 则在同一份根上给产生外部大质量的实际概率。若独立测得这些普通无序根在一列已付过收敛的外壳具有更轻尾，便可排除所假设的两级谱与全高斯共存。结论没有从两份边际根构造随端距单调的耦合。

## 同一单自旋转移谱离开旧能带的距离

取上述同一个 $\beta_n$，写 $q_{\beta_n}(r)=\int e^{-rE}\rho_n(dE)$，整数间用该正谱作实数插值，以 $P_{n,r}$ 记 $e^{-rE}$ 倾斜并归一的单自旋谱。旧、新尺度的实空间点态传递分别给，对固定 $k,\tau>0$，
$$
  a E\ \xrightarrow[P_{n,ka}]{{\rm law}}\ m+\operatorname{Exp}(k),
 \qquad
  b E\ \xrightarrow[P_{n,\tau b}]{{\rm law}}\operatorname{Exp}(\tau).
                                                                         \tag{8}
$$
此处 $\operatorname{Exp}(\lambda)$ 的速率为 $\lambda$。确实固定正 $s$ 时，对应的两条 Laplace 变换由 $q((k+s)a)/q(ka)$ 和 $q((\tau+s)b)/q(\tau b)$ 给出，极限分别为 $k e^{-ms}/(k+s)$ 与 $\tau/(\tau+s)$。旧尺度的局部点态由同格热窗的一阶格差及无原子的已给测度得到；取整用单调夹逼。

任给 $0<\kappa<m$。从上向下首次使 $P_{n,r}(E\ge\kappa/a)\le1/2$ 的距离 $r_*$ 存在，可用上述实数插值使其恰为 $1/2$。有
$$
        r_*/a\longrightarrow\infty,\qquad
        r_*\le(3/\kappa+o(1))a\log(b/a).                             \tag{9}
$$
在任何固定 $ka$，(8) 使高带占比趋一；指数倾斜使高带占比连续非增。$\rho_n\{1\le bE\le2\}\ge c U/b^3$，由 (8) 在 $b$ 读出的固定正份额和 $q_{\beta_n}(b)\asymp U/b^3$ 得到。故在 $a\le r\le b$ 高带与上述指定低带的权比至多
$C(b/a)^3\exp[-\kappa(r/a-1)]$，因为高带在 $a$ 的总权至多 $C U/a^3$。式 (9) 随即成立；越过 $(3/\kappa+\eta)a\log(b/a)$、尚在 $b$ 内时，高带所占总磁权至多 $C_\kappa(b/a)^{-\kappa\eta}$。对任一固定 $0<\kappa'<\kappa$，若在 $r_*$ 处 $P_{n,r_*}(E\le\kappa'/a)\ge1/4$，则 $a^2\operatorname{Var}_{P_{n,r_*}}E\ge(\kappa-\kappa')^2/8$，从而 $r_*^2(\log q_{\beta_n})''(r_*)\to\infty$ 于相应子列；否则真实中间能带 $[\kappa'/a,\kappa/a)$ 当时负担至少四分之一。中间谱并未从比较中删去。

## 普通暖根在两个真温段的补域能量

由共同对角可取 $t_n\to\infty$、$t_n/U\to0$，使三个真实齐温 $\beta_j=\beta_c-jt_n/U$（$j=0,1,2$）在同一列同时满足前文两个尺度的收敛。近根端距可慢取 $k_n a$、$k_n\to\infty$；远根端距可慢取 $\tau_n b$、$\tau_n\downarrow0$ 且 $\tau_n b/(k_n a)\to\infty$。需要时把实际端窗磁权在三个温度上相对 $1+o(1)$ 的精度也纳入对角：每个固定 $k,\tau,t$ 的分离磁权在两种单位下各有严格正主项，先取 $n$ 即可。在中间 $\beta_1$ 分别作这两种普通整根试验。以下每一对不等式在**同一个**完整根记录上测取其上下两个温段，没有跨端距配对样本。

写 $K$ 为根的站集并保留两色的内部零、正奇、正偶状态。令
$$
 {\cal E}_K(s)=\sum_{e}
    [\langle\sigma_e\rangle_{H,s}-\langle\sigma_e\rangle_{H-K,s}]\ge0 ,
$$
被删除站独立公平补回，其关联键能取零。对 $M>0$，中温根律以至少 $1-2e^{-M}$ 的概率同时有
$$
 \begin{aligned}
 2\int_{\beta_1}^{\beta_0}{\cal E}_K(s)\,ds
   &\ge c_1(t_n/U)(|K|-1)-M-o(1),\\
 2\int_{\beta_2}^{\beta_1}{\cal E}_K(s)\,ds
   &\le C_1(t_n/U)|K|+M .                                           \tag{10}
 \end{aligned}
$$
在任一温段 $[\beta',\beta]$（$\beta'<\beta$），由根的真实边状态取 $A_K=\sum\log[w_e(\beta)/w_e(\beta')]$，其中正奇和正偶的 $w_e$ 各为 $\sinh s$ 和 $\cosh s-1$，零状态权为一。支撑连通且有界度，每色的正支撑边数至多 $3|K|$；在所用紧温段每枚正边状态的对数导数具有固定正的上下界。因此 $c_1(\beta-\beta')(|K|-1)\le A_K\le C_1(\beta-\beta')|K|$。以 $g_{\beta}$ 表同端窗的未归一实磁权，较弱键律相对较强键律的对数密度精确为
$$
             \log(g_\beta/g_{\beta'})-A_K+
                        2\int_{\beta'}^{\beta}{\cal E}_K(s)\,ds .
$$
这来自两份补域自由配分的平方。固定有限 $K$ 的配分比可由删去全部触 $K$ 边的局部 Gibbs 密度计算；在严格无序温度求导得到所写非负和，升到临界端时用局部配分比连续性取极限。普通源根在这些固定温度、端点和尺度几乎必然有限。由中温相对上温的密度小于 $e^{-M}$ 的中温概率至多 $e^{-M}$，下温相对中温的密度大于 $e^M$ 的中温概率也至多 $e^{-M}$。用已配准的端窗磁权及 GKS 即得 (10)。

取 $M\to\infty$、$M=o(t_n)$。在近端实验，原单质量桥给 $|K|/(k_n U)\to m d_0/2$，$d_0$ 为单位端窗间距，因此 (10) 第一项以趋一概率至少为 $c k_n t_n$。在远端实验，$|K|/U\Rightarrow\operatorname{Gamma}(2,1)$，故第二项除以 $t_n$ 在普通概率下紧。允许的稀有外壳样本在 (5)、(7) 有独立计价。两个热积分的方向要保留；尚无逐个中间温度的点态比较或两种端距之间的随机序。
