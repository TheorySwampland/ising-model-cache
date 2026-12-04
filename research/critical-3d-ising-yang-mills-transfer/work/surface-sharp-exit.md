# 一枚自由面磁端与冷见证的真实出口

在三维最近邻精确临界自由态，设轴向两点满足 $q(r)\asymp r^{-3/2}\ell(r)$，其中 $\ell$ 正且慢变。记 $u_R=\chi_R\asymp R^{3/2}\ell(R)$。用一枚固定非负光滑体窗包住以下各窗及平移，记其未归一方差为 $V_R\asymp R^3u_R$、负四阶为 $d_R V_R^2$。先固定 $R$ 作自由耗尽。

## 自由面磁化的同尺度下盖

取 $v=e_1$ 或 $v=(1,1,1)$，$H_v=\{x:v\cdot x\ge0\}$ 为真正的格半空间。$a_v(r)$ 是 $H_v\cap Q_r$ 中原点的磁化，朝 $H_v$ 外的键缺失，只以全正边界封住通向 $H_v\setminus Q_r$ 的出口。$M_v(t)$ 是整个自由半空间施均匀正体场 $t$ 时原点的磁化。对适当固定的 $c,C>0$ 有
$$
 d_R^{-1/8}\le C R^{-1} (d_R V_R^2)^{1/4}
            \min\{a_v(cR),\, M_v(C(d_R V_R^2)^{-1/4})\}.             \tag{1}
$$
两种朝向分别成立。特别在每个充分大 $R$，
$$
       d_R\ge c\,[R^{5/4}\sqrt{\ell(R)}\,a_v(cR)]^{-8/3}.             \tag{2}
$$
若任一朝向满足 $\liminf_R R^{5/4}\sqrt{\ell(R)}\,a_v(cR)<\infty$，原场有非高斯子列。也可直接给均匀体场证书。若 $M_v(t)\le C t^\kappa$ 于所有充分小 $t$，其中 $5/9<\kappa<1$，则正则平方边际与 (1) 不相容；$\kappa=5/9$ 时得到 $d_R\ge c\ell(R)^{-16/17}$。前者会排除这组临界两点与表面磁化历程共存。此处场强趋零由原下盖 $d_R\gtrsim u_R^2/(R^3B_R)=R^{-o(1)}$ 保证。

为证 (1)，轴面用 $S_n=Q_n$，斜面用 $S_n=\{x:|x|_1\le n\}$。写 $m(S_n)=\beta_c\sum_{i\in S_n,z\notin S_n, i\sim z}G_{S_n}(0,i)$。对 $R\le n\le2R$ 均有
$$
                         m(S_n)\ge c d_R^{-1/8}.                      \tag{3}
$$
轴面是[零壳势给出的自由盒下盖 (1)](graded-separator-absorption.md)。对斜面，$Q_{\lfloor n/3\rfloor}\subset S_n\subset Q_n$。对每个落在中心 $Q_{R/20}$ 的软磁端 $x$，$x+S_n$ 的每条出口都落在同一确定厚壳 $Q_{3R}\setminus Q_{R/5}$。取距外壳正宏距的另一枚固定体窗，在壳外磁窗内取一枚非负势及其有号精度源，正部留在该外窗，负部在内盒上有固定下盖。真实磁根留在内盒的磁权有正下盖，故在这组固定比例上，[正体窗的单源比较 (9)–(10)](graded-separator-absorption.md#把内源铺在互相分离的自由小盒)与平移出口的 Young 上盖仍给 $c\le C m(S_n)/\sqrt T$，其中 $T=c_0d_R^{-1/4}$。若 $T<1$ 用临界 $m(S_n)\ge1$。同一原固定包络覆盖所需的全部平移及半径。

每枚轴面出边的内端平移至半空间原点并按立方对称旋转，原盒中心移至 $v\cdot y=n$。同面其余两坐标的绝对值至多 $n$。在八面体的一枚三角面，把内端按各坐标符号反射、平移、反向，可使移后原中心位于非负八分体的 $v\cdot y=n$。原域全在 $H_v$，每个角、棱和相同位置的出边只有固定重数。各 $n$ 的目标层不交。故在 $H_v$ 取固定形状非负软体窗 $F_R=\sum_y f(y/R)\sigma_y$，距原点至少 $cR$、其平台盖住所需层，域单调性给
$$
                 \sum_{n=R}^{2R}m(S_n)\le C G_{H_v}(0,F_R).          \tag{4}
$$
沿用[单磁端的混合 Lee–Yang 界](wall-seam-clock.md)，$m_0(tF_R)\ge tG_{H_v}(0,F_R)/(1+t^2\sqrt{U_{H_v}(F_R)/12})$，其中 $U=-\kappa_4$。逐槽四点正性和增耦单调性给 $U_{H_v}(F_R)\le d_R V_R^2$。给原点周围 $H_v\cap Q_{cR}$ 条件边界，得到 $m_0(tF_R)\le a_v(cR)$；把真实软窗升到处处 $Ct$ 又给 $m_0(tF_R)\le M_v(Ct)$。取 $t=(d_R V_R^2)^{-1/4}$，代回 (3)–(4) 得 (1)。这些估计所需的表面臂在自由平面上起步，普通体正边界一臂现有的 $R^{-3/4+o(1)}$ 上盖距 (2) 还有半个空间幂。

## 把一份较冷锐长见证放进两窗之间

取内窗 $f$ 支撑于 $Q_{aR/4}$，其中 $0<a<1/16$ 固定，外窗 $g$ 在 $Q_{3R}$ 外一枚距其 $cR$ 的固定比例球内。两窗均非负、除以 $\sqrt{R^3u_R}$。取 $P=Q_{2R}\setminus Q_{R/2}$，运行[原双真空清除钟 (5)–(6)](separator-root-occupation.md)，站速 $1/u_R$，得真实余图 $D_T$。这只改变 (5) 中时间的固定单位。令 $W$ 是两端均在 $R-aR\le |z|_\infty\le R+aR$ 的格键。对每份 $D=D_T$，仅把 $W$ 内仍存在的键从 $\beta_c$ 降至 $0<\beta_-<\beta_c$，记为 $D^-$。写 $A_D=(\operatorname{supp} f\cup\operatorname{supp}g)\cap D$、$B_D=\{\sigma_{A_D}=+\}$，定义
$$
            \mathcal P_R(T)=E\log\frac{\mu_D(B_D)}{\mu_{D^-}(B_D)}.
$$
这笔压力比较在同一份删余图上，变化的实际键到两枚磁窗均有宏观间距。

假设有一个真实冷温度见证 $0\in S\subset Q_l$，$\varphi_{\beta_-}(S)\le\kappa<1$，用的是自由内图及冷物理出边权。令 $k=\lfloor aR/[4(l+1)]\rfloor$、$m_R=m(Q_R)$。则对 $T\ge1$，
$$
  E G_D(f,g)\le C\,m_R\kappa^k/\sqrt T
                           + C\sqrt{d_R\mathcal P_R(T)}.               \tag{5}
$$
确实，在每份 $D^-$ 上先对每个 $x\in\operatorname{supp} f$ 在 $x+Q_R$ 内切一次，按 GKS 其出口核被未删自由临界盒的确定核 $p_R$ 控制，总质量为 $m_R$。在所得每个出口平移 $S$ 并再用 Simon–Lieb，至多走 $k$ 步。每步位移至多 $l+1$，所用的内、外键均在实冷领圈内，格距取整的误差在充分大 $R$ 吸收入裕量。内图可能有洞或被额外删除；其冷出口由原冷 $S$ 的核 $p_-$ 上盖，总质量至多 $\kappa$。每次分割的另一端都是原来的外窗 $g$，终端都在同一 $P$。确定壳源 $f*p_R*p_-^{*k}$ 的 $\ell^2$ 范数至多 $C m_R\kappa^k/\sqrt{u_R}$。末腿升回 $D$，用 $E G_D|_P\preceq(u_R/T)I$ 及正定 Cauchy 得 (5) 第一项。随后在各报告上将 $W$ 升回真实临界，用两端的[硬钉压力不等式 (4d)](marginal-block-root.md#一段真实补键过程的上盖只需要两个端点)。对 $f+g$ 有 $2\Delta G(f,g)\le\Delta V(f+g)$，$\Delta U(f+g)\le U_D(f+g)\le C d_R$，再作 Cauchy 得第二项。

当 $d_R$ 足够小，取 $T=c_0d_R^{-1/4}$，在外窗的正平台支撑格势 $\psi$，其已扫回的精度源 $v^\#$ 满足 $(v^\#)_+\le Cg$，且在内盒有固定负上盖。内源至内盒的正磁权在所有剂量都有固定下盖。按[单源比较 (9)–(10)](graded-separator-absorption.md#把内源铺在互相分离的自由小盒)，同一真实试验遂给 $E G_D(f,g)\ge c_1$。因此存在固定 $c_2,c_3>0$，使
$$
       m_R\kappa^k\le c_2d_R^{-1/8}
         \quad\Longrightarrow\quad
                  d_R \mathcal P_R(c_0d_R^{-1/4})\ge c_3.              \tag{6}
$$
只需按 $\log(2+m_R d_R^{1/8})$ 的量级选冷步数，常数依 $\kappa$ 与两窗。当自由临界盒的出口只在 (3) 的下盖量级，固定次真实冷出口即够；无需在锐长见证中找一枚内接球。反之若此段局域压力有界而 (6) 的冷收缩具备，则原四点有正常数下盖。

直接上盖是 $\mathcal P_R(T)\le C(\beta_c-\beta_-)R^3 b(cR)^2$，其中 $b$ 是普通体正边界一臂。沿实际领圈升温积分，逐键费用是全正 $A_D$ 对应的能量增量；GHS 把它上盖为键两端的钉后磁化乘积，两个磁化都受 $b(cR)$ 控制。该粗价仍容许 (6) 所要求的发散。式 (6) 把余量留在远离两窗的一段真实热费用，并给出与当前 $m_R$ 和四点配准的冷锐长度要求。

同一冷却还可直接量热响应。随 $s$ 增大，删域磁势逐点递减；对 (5) 所引用清除钟的耗散恒等式积分，有 $E\sum_{z\in P}(G_{D_T}f)(z)^2\le C u_R/T$，$g$ 同样成立。对每条 $e=ij\in W$ 的真实零场热导用两种交叉磁腿上盖，腿就地升回 $D_T$；两端都在 $P$，以物理度数及 Cauchy 求和。于是 (5) 的末项还可与 $C(\beta_c-\beta_-)u_R/T$ 取较小值。保留真实热根分离率时，仍只在两枚端及余图都相同的记录上收费。

若只问齐次降温后的锐长度，还有更强的既有宽窗读数可以直接关联。给定 $\kappa<1$，取固定 $\rho>0$ 足够小。若 $S\subset Q_{\rho R}$ 且 $\varphi_{\beta_-}(S)\le\kappa$，在 $S$ 外求和 Simon–Lieb 得 $\chi(\beta_-,0)\le u_{\rho R}/(1-\kappa)$。正则两点包络使 $u_{\rho R}\le C\rho^{3/2}u_R$ 在每个固定 $\rho$ 的充分大尺度成立，故冷宽窗方差 $\le\|f_{\rm raw}\|_2^2\chi(\beta_-,0)\le V_R/2$，此处用原包络窗作 $f_{\rm raw}$。由[原半方差温宽界 (13)](current-encounter.md#从普通-fk-割键到四磁源首次命中)，
$$
                (\beta_c-\beta_-)u_R\ge c_\kappa(J_R/d_R)^{1/4},
                \qquad J_R=u_R^2/R^3 .                                \tag{7}
$$
这给真实宏观锐长度的温度范围。式 (6) 另检验其中一段源外实际领圈在原清除报告上如何传回跨窗磁量；仅知道齐次热宽达到 (7) 尚不能支付该局域压力。

## 偏心域的近壁是否可以忽略

在同一正则边际，对任意有限 $S\ni0$ 和 $\lambda\in\mathbb R^3$，其原临界自由出口核满足
$$
                  \sum_z p_S(z)e^{\lambda\cdot z}\ge1.                 \tag{8}
$$
事实上，若左侧为 $b<1$，在任一有限自由宿主对各 $x$ 平移该见证，在 $x+S$ 外求和带权的 Simon–Lieb，得到 $M\le\sum_{v\in S}e^{\lambda\cdot v}+bM$，其中 $M=\max_x\sum_y e^{\lambda\cdot(y-x)}G(x,y)$。自由耗尽将给有限的带权全格易感率。$\lambda=0$ 与临界易感率发散矛盾；否则沿某条坐标半轴，原多项式二点乘以指数已发散。[未倾斜的有限集锐性与锐长](https://arxiv.org/html/2404.05700v2#S1.SS1)

例如 $S=[-M,j]\times[-M,M]^2$，$0\le j\le M$。令 $p_{\rm face}$ 为 $x_1=j+1$ 这张面片的出口总质量。(8) 中取沿第一轴的 $\lambda>0$。背面费用至多 $CM^2q(M)e^{-\lambda M}$，四个侧面按深度求和至多 $CMq(M)e^{\lambda(j+1)}/(1-e^{-\lambda})$。当 $j=o((M q(M))^{-1})$ 时可使 $Mq(M)\ll\lambda\ll1/(j+1)$ 且 $\lambda M\gg\log M$，于是 $p_{\rm face}\ge1-o(1)$。任何更大的真实域若仍与这整个出口面片相贴，GKS 保留该下盖。在 $M=o(R)$ 的选形中，这些出口全是相对于 $R$ 的短跳，统一小于 $1-\eta$ 的短跳上盖已被实际临界格排除。
