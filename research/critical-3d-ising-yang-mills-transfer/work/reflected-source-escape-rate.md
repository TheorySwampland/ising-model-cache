# 原相邻磁源的分离率与临界出口

取三维单位最近邻、精确临界、零场无限自由态，设 $q(r)=G(0,re_1)\asymp(1+r)^{-3/2}\Lambda_r$，$\Lambda_r=[\log(2+r)]^\alpha$，$\alpha>0$。记 $u_R=\sum_{Q_R}G$、$h_R=u_R/R^3$、$J=J_R=u_R^2/R^3\asymp\Lambda_R^2$，$d=d_R^\square$ 表示足以覆盖下列几何的固定倍立方的归一负四阶。在各处选定这些倍数后保持不动。记 $\Xi_R=d^{2/3}$；在既有的向后纪录上，$\Xi_R$ 可取 $d\log(e^2/d)$。原平方跳的两种上盖及纪录选择见[厚壳平方噪声 (2)、(4)–(8)](magnetic-shell-noise.md)。以下结论给三种尺度量词，
$$
\begin{array}{rl}
 d&\displaystyle\gtrsim J^{-9/2}
                                      \quad\text{对每个充分大 }R,\\
 D_R&\displaystyle\gtrsim J^{-3}[\log(e+J)]^{-24}
                                      \quad\text{对每个充分大 }R,\\
 d&\displaystyle\gtrsim J^{-8/3}[\log(e+J)]^{-65/3}
                                      \quad\text{在原向后纪录上}.
\end{array}                                                           \tag{1}
$$
这里 $D_R$ 是 $cR/[\log(2+R)]^K$ 至 $C R$ 的实际缺口上确界，固定 $K$ 可取 $100(1+\alpha)$，固定几何常数可取足够宽。末式只在全高斯反设下选择一列 $R$，同时有 $D_R\le C'd$ 及上述较小的 $\Xi_R$。等价的固定倍数缺口用正四槽、平移覆盖及 $u_{CR}\asymp u_R$ 比较。超过普通反泡下盖 $c/\log R$ 的范围，在 (1) 三处分别是 $\alpha<1/9,\ \alpha<1/6,\ \alpha<3/16$。正对数幂支仍容许较慢的四点衰减。

## 同一中壳的站数低尾

沿用两枚固定比例分离体窗 $A,B$、其间预定的必穿厚闭壳 $M\subset Q_R$。以 $G(A,B)$ 的真实磁权取端，$K$ 为一份有源加独立真空的完整分量，$N_S=|K\cap S|$。两体窗权可归一为总量一，此时 $\sqrt{G(A,A)G(B,B)}/G(A,B)$ 有固定上盖。对于充分小的 $x>0$ 有
$$
       \Pr\{N_M\le xR^{3/2}/\Lambda_R^3\}
                     \le C\exp(-c x^{-2/3}).                         \tag{2}
$$
可取固定 $x$，也可使 $x^{-1}$ 增至预定的对数幂。这里直接去掉上批中壳门槛的全部迭代对数。[多镜真正首出 (5)–(10)](critical-reflection-magnetic-excess.md)

为证，固定试验半径 $r$，依上一页取镜厚 $h\asymp r/\Lambda_r^4$，令 $n\le c_0r^{3/2}/\Lambda_r^3$。对一条给定的短路，将坏面位及首出站面距 $>h$ 的概率总和压至 $1/4$。剩余近出口按其真实末站 $v$ 保留权，得到一个确定非负平移卷积核 $P_r(v-w)$，支撑在 $Q_{2r+1}$。它可取为六面 DCP 逐键平均上盖再乘 $4/3$，有 $\|P_r\|_1\le\rho<1$。在宿主 $D$ 任意缺边时，对从 $w$ 到外端 $b$ 且在指定区内至多过 $n$ 站的未归一有序骨架权，真实首出留下同核与删前缀余程。起点周围 $k(2r+1)$ 格皆在所计区、且 $b$ 在其外时，迭代 $k$ 步后可用 $P_r^{*k}G_D(\cdot,b)$ 上盖。每轮在剩余的同一磁路重抽真镜，末项的域单调只用来恢复至 $D$。

令 $M'\subset M$ 为向内收窄的厚壳，距 $M^c$ 至少 $w$，选 $k=\lfloor c_1w/r\rfloor$。在 $M$ 内按每站单位率独立开钟，揭尽普通双真空中碰钟的分量，余域为 $D_t$。在完整磁根上，清除至 $t$ 的避钟权准确是 $e^{-tN_M}$。对每个 $z\in M'$ 开掉一次真访问，余图的共站条件换成两份 $Az,zB$ 源；在 $N_M\le n$ 的报告上，$zB$ 本色有序骨架也至多过 $n$ 站。将第一条腿留在 $D_t$，对后者用上述确定核。对 $0\le t\le1/n$ 有
$$
 E[N_{M'};N_M\le n]\ \le\
 \frac{e}{G(A,B)}
 \sum_{z\in M'}E\!\left[G_{D_t}(A,z)
                \big(P_r^{*k}(\mathbf1_M G_{D_t}(\cdot,B))\big)(z)\right].
$$
指标 $\mathbf1_M$ 可以插入，因为从 $M'$ 出发的 $k$ 次出口全在 $M$。卷积的 $\ell^2$ 范数至多 $\rho^k$。同一清除过程有 $-\partial_t E\,G_{D_t}(A,A)=\sum_{z\in M}E\,G_{D_t}(A,z)^2$，$B$ 端同式。空间、时间作 Cauchy–Schwarz，在 $[0,1/n]$ 作均匀平均，得到
$$
                     E[N_{M'};N_M\le n]\le C n\,e^{-c k}.             \tag{3}
$$
这一原磁规范依赖两枚体窗。若固定两枚格点，右边还要乘相应的方差与端腿之比。[同一余图两端的一访 (8)](critical-short-magnetic-root.md#同一条短根在两个磁端之外的厚壳还少一份剂量) · [原钟的平方耗散](separator-root-occupation.md)

从 $M=M_0$ 开始把厚壳的内外缘每次各向壳内移动 $w_j\asymp cR\,2^{-j/3}$，取 $c$ 足够小，使每个余壳 $M_j$ 都有 $\Theta(R)$ 厚度且为必穿。以 $n_j=2^{-j}xR^{3/2}/\Lambda_R^3$、$r_j\asymp C R x^{2/3}2^{-2j/3}$ 在 (3) 取 $M_j,M_{j+1}$；常数使 $n_j$ 位于短程收缩范围。于是失去条件 $N_{M_{j+1}}\le n_{j+1}$ 而 $N_{M_j}\le n_j$ 的概率至多 $C\exp[-c x^{-2/3}2^{j/3}]$。一旦 $n_j<c'R$，最后的低站数事件为空。此前的 $r_j\ge R^{2/3-o(1)}$，所有取整及 $q$ 的对数比较一致。求和即得 (2)。

## 在中壳直接测终时磁势

在较深的 $M$ 外再取略厚的必穿壳 $M^+$，仍与两端及盒壁相隔固定比例的 $R$。只需一个固定大 $s$。前一篇使用的薄中壳给一个概率至少 $p_s>0$ 的事件，其上 $N_{Q_R}\le C_su_R$、$N_{M^+}\le C_su_R\sqrt{\Xi_R}$。另选 $t_0=\Xi_R^{-1/3}$ 的额外剂量，以 $k_z^{-1}=(1-\psi_z)/s+\psi_z/(s+t_0)$ 开钟，$\psi$ 在 $M$ 上为一、$M^+$ 外为零且固定光滑。原钟的站权为 $1/F_z$，$F_z=G(z,\sum_{Q_R}\sigma)\asymp u_R$。上述事件上真实总钟费有界，因 $t_0\sqrt{\Xi_R}=\Xi_R^{1/6}$。

写 $P$ 为以 $F_z$ 归一的原盒磁算子，$\pi_z=F_z/\sum F_y$，$b=\operatorname{diag}(k_z)/(s+t_0)$。$T_\tau$ 是按相对率 $b/F_z$ 清除后的真实算子，$S_\tau=(P^{-1}+\tau b)^{-1}$ 是确定的同格磁预解。对光滑宏观端窗 $v$，取 $v_\tau=(I+\tau bP)(I+\operatorname{diag}(k_z)P)^{-1}v$。已有同一温点的 $\sup_\tau\|v_\tau\|_{\ell^2(\pi)}\le C$。$Z_\tau=(T_\tau-S_\tau)v_\tau$ 的漂移为 $-T_\tau b Z_\tau$，在 $b$ 加权内积中的耗散非负，平方跳率的均值至多 $C\Xi_R$。只积至终时一次，便有 $E\|Z_{s+t_0}\|_{b,\pi}^2\le C(s+t_0)\Xi_R$。在 $M$ 上 $b=1$，故终时的壳范数不付 $(s+t_0)/s$。从属格参照的 $\|\operatorname{diag}(k_z)S^C_{s+t_0}v\|_\infty\le C$ 及原磁核比较的幂误差，另给 $\|\mathbf1_M S_{s+t_0}v\|_{\ell^2(\pi)}\le C/t_0+O(R^{-\zeta+o(1)})$。[同一不均匀钟的终端插值、平方噪声和参照势 (7)](short-root-shell-return.md#必经过壳的短根可以有多薄)

在上述概率 $p_s$ 的事件上插回避钟权，只花常数。对 $M$ 内各站开一访，写成同一余图两端的磁势乘积；两端作 Cauchy–Schwarz 并用终时界。于是这批报告上 $N_M$ 的未条件均值至多
$$
 C_s u_R[t_0^{-2}+t_0\Xi_R+O(R^{-\zeta+o(1)})]
                                  \le C'_s u_R\Xi_R^{2/3}.
$$
反泡界保证 $t_0$ 至多为固定对数幂。Markov 给至少 $p_s/2$ 的普通率使 $N_M\le C''_s u_R\Xi_R^{2/3}$。在 (2) 先取足够小的固定 $x$，可见 $\Xi_R\gtrsim J^{-3}$。这给 (1) 第一式，也直接给纪录列的 $d\log(e^2/d)\gtrsim J^{-3}$。其余两项需要原真实热核。

## 相邻两源的远端热上界

对 $e=uv$ 写 $H_e(a,b)=\partial_{J_e}G(a,b)\ge0$。$\rho_e(a)=[G(u,a)+G(v,a)]/2$。有真实单位向量使 $H_e(a,b)=\rho_e(a)\rho_e(b)\|v_a-v_b\|^2$；两种有向远端指派的磁腿积分别乘本色双源分离率，相加也等于 $H_e(a,b)$。在以 $e$ 为心的体盒记 $p_l=u_l^{-2}\operatorname{Cov}(E_e,M_{Q_l}^2)$，原首次命中及反泡给
$$
       c/B_l\le p_l\le C(d^\square_{C l}/J_l)^{1/4}.                 \tag{4}
$$
当 $e$ 的中心及两端 $a,b$ 三组的所有距离介于 $c l$ 与 $C l$ 时，原热核的实际点值满足
$$
      \frac{H_e(a,b)}{q(l)^2}
          \le C_0 p_{C_0l}\,[\log(e/p_{C_0l})]^6 .                  \tag{5}
$$
常数依固定的几何余量、两点包络。若 $p_{C_0l}>1$ 可将对数写为 $\log(2+1/p_{C_0l})$。[同一热键的磁窗平均和距离表示](thermal-shell-separation.md#相邻的易感率环)

说明 (5) 为什么能使用融合的真实热键。在固定几何紧区，以 $q(l)^2$ 归一 $H_e(a,b)$。对允许的坐标及面对角站镜，若热键与一个磁端在同侧，取该侧态 $(E_e-G(u,v))\sigma_b$、异侧态 $\sigma_a$。第一侧的反射范数平方等于三个成对观测 $E_e,E_{\theta e},\sigma_b\sigma_{\theta b}$ 的三阶累积量加 $\operatorname{Cov}(E_e,E_{\theta e})G(b,\theta b)$。三组成对观测的连通单圈须用三条分别连接不同组的磁腿；原三组及其镜像有固定宏距，故第一侧至多 $Cq(l)^3$，另一侧 $Cq(l)$。若热键独在一侧，则用中心化的 $E_e$ 及 $\sigma_a\sigma_b-G(a,b)$，Lebowitz 的交叉配对使两侧反射范数平方分别至多 $Cq(l)^2$。为差分保留原间隙中固定比例的缓冲。这些界、正转移及 $\sup_{0\le z\le1}z^{c l}(1-z)^m\le(Cm/l)^m$ 给严格分开两组时整侧沿法向平移的 $m$ 阶差上盖 $(C m/l)^m$。近邻键的两个格端始终作为一组移动。[成对观测的连通单圈，式 (6) 前](plane-overlap-pressure.md#实际正键上怎样扣除完整二次背景)

至少一枚磁端沿某个坐标在其余两组之外有 $\ge c'l$ 的投影间隙：选两磁端相差最大的坐标，取离热中心较远的外端。该端的任一坐标 $m$ 阶位移，在反射范数中只用原远距磁二点的 $2m$ 阶混合差，仍给同一 $(C m/l)^m$ 上盖。再选三个构成整基的坐标或面对角法向使热中心与另一磁端投影相隔 $\ge c''l$。中间即使插入首枚暴露磁端，仍有固定比例的空隙。其严格切割可移另一磁端，至多附带首端；后者的三个步已有。故这些有界整数方向模共同平移生成全部六个相对坐标。所有隙在固定小邻域内保持，且 $m\le c\sqrt l$ 已足够。

在上述邻域以大格盒指标与 $N$ 个半宽 $\asymp l/N$ 的小格盒概率卷积，取中心恒一的截断 $\psi_N$。每个生成方向有 $\|\Delta^N(\psi_NH_e/q(l)^2)\|_1\le C l^6(CN/l)^N$。非负性与 (4) 的定义又给其 $\ell^1$ 范数至多 $Cl^6 p_{C_0l}$。整生成使 Fourier 上界为 $Cl^6\min\{p_{C_0l},(CN/(l|k|))^N\}$。在 $|k|=C'N/l$ 分开积分，取 $N$ 为 $\log(2+1/p_{C_0l})$ 的足够大固定倍数并加八，得 (5)。$p_{C_0l}\ge c/B_{C_0l}$ 使 $N=O_\alpha(\log\log l)$。此处只将原四磁端模量的截断与二点混合差用在三组几何；三阶热态的归一由上段单圈支付。[原格混合差与截断常数的证明 (8)](magnetic-four-point-modulus.md#一个严格暴露的站与对数精度)

令 $s_R=R/[\log(2+R)]^K$。记 $\eta_R$ 为真实 $H_e(a,b)$ 除以两种跨配对磁腿积之和，在 $s_R/2\le |a-u|_\infty,|b-u|_\infty\le C_1R$ 内的上确界，遍及近邻方向。它受相邻两真源在相应端距的分离率上确界支配。在 $a,b$ 距键不同尺度或两远端互相很近时，以同一 $e$ 的 Gram 距离作比较。在二幂半径间选择另一方位的中继站，使连续两站及 $e$ 的三组距离全可比；相近的两个末端可共用一枚对侧中继。至多要 $C_K(1+\log\log R)$ 步。逐步用 (5) 及单格平移比较，三角不等式再平方。由于全段 $J_l\asymp J$，得到
$$
      \eta_R\le C_{\alpha,K}\,[\log(e+J)]^{8}
                                    (D_R/J)^{1/4}.                    \tag{6}
$$
故预定 $\rho<\alpha/2$ 时，这个原端口量逐半径有 $O_{\alpha,\rho}((\log R)^{-\rho})$ 上盖，仅用 $D_R\le2$ 即可。式 (6) 不要求物理远端彼此保持宏距。其上确界的最大端距为固定倍 $R$；未给任意更远端同一速率。

## 同一出口核的两段费用

在 $[R/3,R/2]$ 均匀取整数面位，以 DCP 六面真空折叠的含根自由域作 Simon–Lieb 出口，将域及面位平均成一个预定非负卷积核 $\bar p(z)$。各平移的核都可用于任意实际删域。令
$$
        A=1+J\sqrt{\eta_R},\qquad I_0=1+J\eta_R .
$$
从同一真空热上盖有对所有大 $R$ 的反馈
$$
                        \boxed{\ \Xi_R A^4 I_0^6\ \ge c\ }.          \tag{7}
$$
特别当 $J\eta_R\le C$ 且 $d\to0$，必有 $\eta_R\gtrsim J^{-2}\Xi_R^{-1/2}$。因此一列 $J^2\eta_R=O(1)$ 就给非高斯子列，允许上界为任意固定常数。它加强了上一页的 $J^2\epsilon(s_R)\gtrsim1$。

逐位移的估计为
$$
\bar p(z)\ \le C\left[
 J\eta_R\,G(z)/u_R+
 J\,\mathbf1_{\{|z|\le 2s_R+4\}}G(z)/u_R+
 A R^{-3}\mathbf1_{\{|z|\ge R/10\}}\right].                        \tag{8}
$$
此处及下文范数用最大范数。离该面 $cR$ 以上用原热差上盖 $\min(d_xG(y,\theta y),\partial_{J_{xy}}G(0,\theta y))$，两点一格偏移由 GKS 比较；若 $|z|\le2s_R+4$ 则保留裸权。靠镜时 $G(0,x)\lesssim h_R$。同一 $z$ 的每种壁深 $j$ 在面位平均中只出现固定次，取裸差腿与热导的较小者，深度 $j>2s_R+4$ 的密度至多
$$
 C h_R\Lambda_R R^{-1}
    \sum_{j\le R}(j+1)^{-3/2}\min\{(j+1)/R,\eta_R\}
                    \le CJ\sqrt{\eta_R}/R^3 .
$$
更浅的层只用裸权，另付 $CJ\sqrt{s_R/R}/R^3=o(R^{-3})$，其位移距根至少 $R/10$。条件于含根的因子 $1+o(1)$ 可以统一吸收。(8) 的短距裸项总量至多 $CJ u_{2s_R+4}/u_R=o(1)$，按所选 $K$ 还小于 $1/J$。[保留同一真实删域镜腿的热上盖 (3)–(4)](critical-reflection-magnetic-excess.md)

用 $I_0$ 选择分撒内胞的尺寸。取小固定 $\epsilon_0>0$，令 $u_l/u_R=\lambda\asymp\epsilon_0/I_0$、$\delta=l/R$，在 $Q_{R/30}$ 内按均匀立方网格放 $N\asymp\lambda\delta^{-3}$ 枚半宽 $l$ 的小盒，记其并为 $I$。几何常数及 $\epsilon_0$ 可先取到使 $I-I\subset Q_{R/10-1}$。内源 $f$ 每胞中心均分总权 $R^3$，高至多 $C/\lambda$。由近胞与远胞分壳，$\sup_z\sum_{y\in I}G(z-y)/u_R\le C\lambda$。在只留 $I\times I$ 时，(8) 整个远距项消失，行列和至多 $C J\eta_R\lambda+o(1)\le1/2$。内区历代源权逐站和至多 $2\|f\|_\infty$。第一次到钟区 $P=Q_{2R}\setminus I$ 的确定源，逐站上盖为 $C A$：在全域用 (8)，稀格的站数份额为 $O(\lambda)$；短距裸核总量 $o(1/J)\le C\lambda$。因此任何钟外分离有界正远源 $g$ 的实际余图磁量至多 $CA/\sqrt T$，$T$ 为壳钟剂量。[分撒小胞、同一余图及首次出口 (7)–(9)](graded-separator-absorption.md#把内源铺在互相分离的自由小盒)

原格从属磁精度的远球零壳势在每个内胞有统一负下盖。内胞在任何剂量保有 $c u_l/u_R=c\lambda$ 的真实磁量，因为从其中心平台出发的短磁腿可留在本胞。平方跳替换对这枚确定零壳势只付 $CT\sqrt{\Xi_R}$，原格误差为 $R^{-\zeta+o(1)}$。于是
$$
        c\lambda\le C A/\sqrt T+C T\sqrt{\Xi_R}+R^{-\zeta+o(1)} .
$$
取 $T=C'(A/\lambda)^2$ 即为 (7)。各次幂量在当前包络下均至多为固定对数幂。[同一真实钟及精度源的误差 (6)–(8)](magnetic-shell-noise.md#在同一个壳容许多大的清除剂量)

最后写 $L=\log(e+J)$。由 (6)，
$$
 A\le C(1+L^4J^{7/8}D_R^{1/8}),\qquad
 I_0\le C(1+L^8J^{3/4}D_R^{1/4}).
$$
每个 $R$ 有 $\Xi_R=d^{2/3}\le C D_R^{2/3}$。两处括号的次项都至少为一时，(7) 给 $1\lesssim L^{64}J^8D_R^{8/3}$；若内项至多一而外项较大，得到 $1\lesssim L^{16}J^{7/2}D_R^{7/6}$。外项有界时直接有正常数下盖。由此得 (1) 对整个邻近半径窗的结论。在原向后纪录有 $D_R\le Cd$，且 $\Xi_R\le C Ld$，后式用 $d\gtrsim1/\log R$。两项均大时得到 $1\lesssim L^{65}J^8d^3$；若内项有界则给 $1\lesssim L^{17}J^{7/2}d^{3/2}$。这完成 (1) 的纪录结论。单凭首出或热势各自的量级不能将这项纪录下盖放到每一枚原半径。

例如在已有当前半径树图的记号中，$d_R\le C R^{-3/2}+C J_R e^{-c_3 k(R)}$，$k(R)$ 从原平方泡中数固定参数的好环。若分支要求 $\liminf c_3 k(R)/\log\log R>(22/3)\alpha$，在同一向后纪录使用 (1) 末式即有矛盾。若只在任意一列半径读好环，邻近窗中相差固定对数幂的半径至多损固定个好环；第二式给这列的必要上界 $\limsup c_3 k(R)/\log\log R\le 8\alpha$。这些系数保留原定理的 $c_3$，没有将它换成未经证明的数值。[好环的原格上盖 (6b)](thermal-peak-return.md#每个指定半径的温宽和它以前的好环)

## 两点振幅在幂尺度可比时的逐半径下盖

现去掉预定的对数幂。记 $W(r)=r^{3/2}q(\lfloor r\rfloor)$，假设有固定 $K$ 使每个充分大 $R$ 都有 $\sup_{[\sqrt R,R^2]}W\le K\inf_{[\sqrt R,R^2]}W$。令 $L=\log\log(10+R)$。则**每个充分大的整数半径**都满足
$$
  d_R\ \ge\ c_K J_R^{-8/3} L^{-65/3},\qquad
  W(R)\ \ge\ c'_K(\log R)^{3/16}L^{-65/16}.                         \tag{9}
$$
特别地 $\liminf_{R\to\infty}\log W(R)/\log\log R\ge3/16$。若过去有更高的峰，另可保留实际历史量 $B_R$，得到 $J_R^{11}\gtrsim B_R^3 L^{-65}$。此处 $d_R$ 是与上文同形、同一原半径固定倍数上的缺口；固定倍率更换仅改常数。

在此支，真实投影与反泡给 $d_R\asymp J_R/B_R\le C_K/\log R$。有 $u_R\asymp R^{3/2}W(R)$、$c_K\le J_R\asymp W(R)^2\le C_K(\log R)^p$，$B_R\le C_K(\log R)^{p+1}$，可先增大一次固定 $p$。任意固定 $0<b<B<\infty$，在 $R^b\le l\le R^B$ 上 $J_l\asymp_{b,B}J_R$、$B_l\asymp_{b,B}B_R$，从而 $d_l\asymp_{b,B}d_R$。例如 $B_R-B_{R^b}\le C_bJ_R\log R$ 于 $b<1$，而 $B_{R^b}$ 仅在其最后半段对数半径就已有 $c_bJ_R\log R$。这些比较容许更早的平方泡任意增加。特别 $d_R^{-1}\le(\log R)^{O_K(1)}$。[振幅可比时原场的双侧反泡图及历史比较 (10)–(12)](localized-magnetic-root-projection.md#两点振幅在相邻幂尺度可比时容许振荡)

先核平方跳。令 $r_*=R d_R^2$，于是 $r_*\ge\sqrt R$ 于所有充分大的 $R$。在 $[r_*,CR]$ 的每个二幂壳，原四槽的正 Hölder 上盖为 $C(J_l/J_R)\sqrt{d_Rd_l}\le C'd_R$，总共只有 $O(\log(e^2/d_R))$ 个壳。更小距离用同一热核的 $G^{3/2}$ 上盖。$l\le\sqrt R$ 的 $G^{3/2}$ 行和至多 $R^{3/8}(\log R)^{O_K(1)}$，除以 $R^3h_R^{3/2}$ 后为 $R^{-3/8+o(1)}$；$\sqrt R\le l\le r_*$ 时 $G(z)/h_R\lesssim(R/l)^{3/2}$，对应归一行和至多 $C(r_*/R)^{3/4}$。乘 $\sqrt{d_R}$ 后合计 $O(d_R)$。故所需 $\Xi_R=C d_R\log(e^2/d_R)\le C_K L d_R$ 在每个 $R$ 可用。相同求和至 $CR$ 给整个 $G^{3/2}$ 归一行和有界。[原平方噪声的逐壳式 (3) 及近端上盖 (4)](magnetic-shell-noise.md#将两近槽合在同一枚小磁窗)

再核格跳。原零横动量磁谱的 Stieltjes 函数记为 $F$，$\Psi=1/F$ 为完全 Bernstein 函数。在 $q(r)=r^{-3/2+o(1)}$ 时原格与 $F(\mathcal L)$ 的位置误差仍有严格小幂，且 $F(l^{-2})\asymp u_l$。对每个固定 $t>0$，$l=R/\sqrt t$ 最终位于 $[\sqrt R,R^2]$；因此 $u_R\Psi(t/R^2)$ 的每个聚点在**全正轴**均介于 $c_Kt^{3/4}$ 与 $C_Kt^{3/4}$ 之间，两个常数独立于 $t$。若原 Bernstein 表示的测度 $\kappa$ 无法在任何固定 $[c_1/R^2,c_2/R^2]$ 一致保住 $c/u_R$，逐步扩大紧区选出子列，按 $(1+\lambda)^{-1}$ 加权的缩放测度只能留在零与无穷两端。极限函数遂为仿射，与上述全轴幂界矛盾。有限质量带的格热核因而给 $R$ 至 $5R$ 距离上的归一跳率 $\jmath_R\ge c_K>0$。移回原格精度源所用的行和误差仍为 $R^{-\zeta}$ 量级。[全尺度原磁核误差 (1)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md) · [Bernstein 质量带与实际格跳率](separator-dose-rate.md#同一格上保住可变小球的跳跃)

最后核对原出口。选固定 $M>10(p+2)$，取 $s_R=R/[\log(2+R)]^M$。在 $c s_R\le l\le C R$ 的近邻热模量 (4)–(5) 中，$u_l\asymp l^3q(l)$、$J_l\asymp J_R$、$d_l\asymp d_R$，及每个固定倍率三组构形的 $q$ 比都统一成立。又 $p_l\ge c/B_l$ 使 (5) 的截断阶数可取 $O_K(L)$；两远端的 Gram 链步数亦为 $O_M(L)$。于是本温度端口的 $\eta_R\le C_K L^8(d_R/J_R)^{1/4}$。在 (8) 的浅层求和，对 $j\ge\sqrt R$ 用 $q(2j)\lesssim W(R)(1+j)^{-3/2}$；更浅的 $j$ 在均摊至单个位移后只付 $R^{-3}R^{-1/4+o(1)}$。总计浅于 $2s_R+4$ 的密度至多 $C R^{-3}[J_R\sqrt{s_R/R}+R^{-1/4+o(1)}]$。以根为心的短裸核另付 $C J_R u_{2s_R+4}/u_R\lesssim J_R(s_R/R)^{3/2}=o(1/J_R)$。在距镜较深的区与分撒内胞的近远行和仍用实际的 $G,u_l$；$\lambda\asymp (1+J_R\eta_R)^{-1}$ 所选 $l\ge R/(\log R)^{O_K(1)}$，可比窗完全包含这些胞尺度。这样 (7) 的 $\Xi_R A^4 I_0^6\ge c_K$ 和内外两种费用保持原值，格上误差只乘固定对数幂。[实际首出的逐端口热上盖 (3)、(5)](critical-reflection-magnetic-excess.md)

以 $L$ 代原固定幂情况下的 $\log(e+J)$，有 $A\le C(1+L^4J^{7/8}d^{1/8})$、$I_0\le C(1+L^8J^{3/4}d^{1/4})$。若两括号的次项都至少一，(7) 给 $1\lesssim L^{65}J^8d^3$。若只有外项较大，则 $1\lesssim L^{17}J^{7/2}d^{3/2}$，给更强下盖；外项有界会令 $I_0$ 亦有界，与 $\Xi_R\to0$ 冲突。故 (9) 的首式逐径成立。结合锐上盖 $d_R\lesssim J_R/B_R\lesssim1/\log R$ 即得其余各式。即使 $W(R)$ 在相邻固定倍率上没有极限，也无需再选向后纪录。
