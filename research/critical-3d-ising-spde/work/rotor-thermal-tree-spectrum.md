# 原热浴中已校准热树的时间与频率

2026-12-01，作者推导。在原三维临界最近邻自由态中取一只边长与 $R$ 同阶的立方体，使用仅在其上取同一正值的方差一磁源。每一棵可实现的原最近邻弱幽灵热树对磁化平方都有相同的静态响应。在普通每站率一的热浴中，这些树对一个固定正物理时差的响应还具有共同的正方向。若题面正探针的 Binder 缺口 $D_R$ 趋零，该交叉增量相对于磁化平方自增量，至少以 $[D_R(1+\log(1/D_R))^2]^{-1}$ 的速率发散。另可在每一棵树上同时测到一个固定频带和一个长时间 Laplace 积分，它们的乘积有相应的平方下界。[弱幽灵树的真实分支校准](rotor-ghost-merger.md) · [原近邻键的温导界](fusion-descent.md)

## 同一磁源与实际热树

令 $n\asymp R^3$、$\chi=\chi_R$、$h=\chi/n$、$J=\chi^2/n$。在题面固定光滑正探针的一个正平台内取固定比例立方体 $Q_R$，用 $Y=a\sum_{i\in Q_R}q_i$，以 $E Y^2=1$ 归一。记 $a_i=a\mathbf1_{Q_R}(i)$、$S=\sum a_i^2\asymp1/\chi$、$M=Y^2-1$、$v=E M^2=2-d$。此平源的缺口 $d\le C D_R$，因为负四点核非负，磁源系数由归一化后的原光滑正源逐项上盖。有 $a\asymp(n\chi)^{-1/2}$，且 $F_i=E(q_iY)\asymp\sqrt h$ 在全 $Q_R$ 成立。后一下界连在角点也成立，往盒内取一只固定比例的八分体，应用反射对称与定比盒的磁化率比较。该比较随即由 MMS 的 $q(|x|_1)\le G(x)\le q(|x|_\infty)$ 及轴向 $q(r)=G(re_1)$ 的单调性得到。涉及 $D_R$ 的温导上界采用原严格二点记录和固定 $\max(1,p_*)<p<3/2$。所有热浴均先用有限自由盒，在固定 $R$ 穷竭到无限自由态。下文的 $v$ 在 $D_R\to0$ 的分支有固定正下界。[严格记录的二点包络](response-intersection.md)

在 $Q_R$ 任取真实最近邻生成树，按指定叶序令每次父端幸存，得到实际弱场分支的正权 $w_e$。令
$$
 H=2\sum_{e=ij}w_e(q_iq_j-G_{ij}),\quad W=\sum_e w_e,\quad
 B=\sum_e w_e^2,\quad C_e=E[M q_iq_j],\quad u=D_R[1+\log_+(1/D_R)]^2 .
$$
对每棵树有 $\langle H,M\rangle=2\sum w_e C_e=v$。在所取齐次无限自由态的严格记录上，原单键界和正源包络给 $0\le C_e\le C h u$，故
$$
                 W\ge\frac{v}{C h u},\qquad
                 B\ge \frac{W^2}{n}\ge\frac{v^2}{C J u^2}.              \tag{1}
$$
的确把两枚源站移到以受测边为中心的固定比例盒内，以 $\max a_i^2\le C/(n\chi)$ 乘原式 (3a) 中的双和。所需固定比例大包络可用有限个原探针平移逐项上盖及四阶正锥比较。有限外盒在固定 $R$ 时只用有限多个原矩，取其穷竭。树权也只用这些有限矩的正分母有理运算。以下普适的单树结论不需要这条指定分支有与体积无关的抽中概率。[逐键近邻热导与平移平均](fusion-descent.md)

## 同站几个方向在原磁源上的配对

$A=\sum_i D_i$ 是普通连续热浴的正生成元，$D_i=I-E_i$ 扣除真实单自旋条件平均。写 $P_t=e^{-tA}$，$S_i=\sum_{j\sim i}q_j$，$m_i=\tanh(\beta S_i)$，$v_i=1-m_i^2$，$U_i=Y-a_i q_i$。分部积分给出真正的单键初始率
$$
 \mathcal E(M,q_iq_j)=2a_i E[v_i U_iq_j]+2a_j E[v_j U_jq_i].            \tag{2}
$$
在每个确定格点取真实删星自由态 $\nu_i$。直接求和 $q_i$ 给
$$
 E[v_i U_i S_i]=\frac{\nu_i[U_i S_i/\cosh(\beta S_i)]}{\nu_i\cosh(\beta S_i)},
 \qquad F_i-a_i=\frac{\nu_i[U_i\sinh(\beta S_i)]}{\nu_i\cosh(\beta S_i)}.
                                                                            \tag{3}
$$
在 $\beta=\beta_c$，$g(s)=s/\cosh(\beta s)$ 在所有可能的 $s$ 上按步长二严格递增。这里用 Qiu 预印本的三维原临界上界 $\beta_c<0.22939103$。可直接在 $\beta=0.23$ 查 $s=0,1,2,3,4$ 的 $g(s+2)-g(s)>0$，最小为 $g(6)-g(4)>0.08$；$\cosh((s+2)\beta)/\cosh(s\beta)$ 随 $\beta$ 递增，故对更小的正 $\beta$ 亦成立。奇性处理非正的相邻值。因此可以取固定 $0<c<C$，使 $g-c\sinh(\beta\cdot)$ 与 $C\sinh(\beta\cdot)-g$ 在这个离散序上都递增。$U_i$ 为递增奇函数，对 $\nu_i$ 应用 FKG，得到 $E[v_i U_i S_i]\asymp F_i-a_i$。这一步在任意原自由子图也成立。[Qiu 的原临界温度有理上界](https://arxiv.org/abs/2611.31872)

一棵给定的树可能只用这个星的一条边。对每对邻居 $j,j'$，在原无限自由态有
$$
                 |E[v_i U_i(q_j-q_{j'})]|\le C\sqrt h/R.                 \tag{4}
$$
为证明，取通过 $i$ 且交换 $j,j'$ 的格反射 $\rho$，其平面可为轴面或对角面。先在关于这面不变的自由大盒中，给定全部镜面对的无序颜色、相等对的符号及固定平面符号。每个异号对在 $j$ 侧的符号是剩下的定向变量。这些变量服从零场铁磁 Ising 规范。确实，两个映成对的原键在两异号对之间相加为同号铁磁耦合，在一同号对与一异号对之间抵消，对固定平面的影响也抵消。原最近邻没有越过此站面而两端均不固定的边。$v_i$ 在这份条件资料上已经确定，因为 $S_i$ 是各对符号和。故对 $k$ 在 $j$ 一侧，先用条件 GKS、再用 $0\le v_i\le1$ 与反射，得到
$$
 0\le E[v_i(q_j-q_{j'})(q_k-q_{\rho k})]
          \le2[G(k-j)-G(k-j')].                                         \tag{5}
$$
固定 $k$ 后穷竭。$q_i$ 的配对在反射下为零，故 (4) 的 $U_i$ 可换 $Y$。将 $k$ 与 $\rho k$ 配成对，正源绝对值用 $\max a_i$ 上盖，只需在半立方 $|k-i|_\infty\le C R$ 内求和 (5) 的非负差。沿 $j-j'$ 平移望远镜，剩下固定格厚的反射平面层和外盒的面层。在严格记录上，前者的二点和至多 $C h R^p\sum_{r\le C R}(1+r)^{1-p}\le C\chi/R$，后者至多 $C R^2 h$。半径超过严格记录半径的固定比例壳也可用轴向单调给 $C h$，或预先将 $Q_R$ 选小。乘 $\max a_i$ 得 (4)。证明只在穷竭后的原齐次自由态使用格反射，不要求所选树有任何旋转对称。

在任意临界尺度仍有足以推出正号的 $o(\sqrt h)$ 误差。由 MMS，$\chi_R\ge c\sum_{r\le R}(1+r)^2q(r)$。平面层半径 $r$ 上只有 $O(1+r)$ 站，故在 $r\le m$ 直接付 $Cm^2$，其余至 $R$ 付 $C\chi_R/m$。更外固定比例的面壳至多再付 $C\chi_R/R$，因为 $q(R)\le C\chi_R/R^3$。取 $m=\lceil\chi_R^{1/3}\rceil$ 即得平面质量与 $\chi_R$ 之比趋零。因此 (6) 及 (8) 的首两式适用于全部充分大临界尺度。令 $\theta_R=\max_{e\subset Q_R} C_e/h$，(1)、(8)、(10) 中由校准取得的分母 $Cu$ 亦可在一般尺度直接换作 $\theta_R$，并保留相应 $v$ 因子。

由 (3)、(4)，对 $i\in Q_R$ 及其每个原邻居均有 $E[v_i U_i q_j]\asymp\sqrt h$。因此在每一条实际受测原键上、每一棵上述树上，
$$
 \mathcal E(M,q_iq_j)\asymp n^{-1},\qquad
                 \mathcal E(M,H)\asymp W/n.                              \tag{6}
$$
对于一般固定非负光滑源，(2)–(4) 同样给逐方向公式，由正平台包含的平源消除了树权是否偏向磁源衰减边缘这一问题。

## 固定物理时差内的实际热响应

对固定 $T$、各原边 $e\subset Q_R$ 一致有
$$
          |\langle A M,P_t A q_e\rangle|\le C_T/n,
                     \qquad 0\le t\le T .                                \tag{7}
$$
取支持 $S'$ 上任一有界偶函数 $f$，$\partial_i f=[f(q_i=+)-f(q_i=-)]/2$。由原 Dirichlet 分部积分，$\langle A M,f\rangle=2\sum_{i\in S'}a_i E[U_i v_i\partial_i f]$。对任一原局部奇函数 $O$，$|E[q_k O]|\le\|O\|_\infty\sum_{x\in\operatorname{supp}O}G(k,x)$：在原 FK 图上，若 $k$ 簇未遇到受测站，它的公平颜色可单独翻转。于是对于边附近半径 $l$ 格球中的 $f$，上式绝对值至多 $C (1+l)^6\|f\|_\infty/n$，球的固定宏观余量内 $\sup F_x\le C\sqrt h$。$Aq_e$ 是有界局部偶函数。将 $P_t A q_e$ 按自由球截断再逐壳作差，同一真实 Poisson 时钟耦合使相邻截断的上确界之差至多 $C_Te^{-cl}$，因为从截断边界传到键需要依时有序的更新路。对 $l>R$ 的余项直接用 $\sup F_i\le1$，指数尾吸收体积因子。逐壳相加得到 (7)。[原热浴的有限时局域传播](low-frequency-response.md)

令 $L_t(f,g)=\langle f,(I-P_t)g\rangle$，即平稳增量配对的一半。存在固定 $t_0>0$，对每一真实最近邻树、所有 $0<t\le t_0$ 有
$$
 L_t(H,M)\asymp tW/n>0,\qquad L_t(M,M)\asymp t/\chi,
 \qquad \frac{L_t(H,M)}{L_t(M,M)}\ge\frac{c}{u}.                        \tag{8}
$$
第一式在 (6) 的初值上积分 (7)，误差至多 $Ct^2W/n$。第二式用 $D_i M=2a_i(q_i-m_i)U_i$，所以 $\mathcal E(M)\asymp S$。又 $\|AM\|^2\le CS$。相邻的双和用二阶矩和有界度控制；不相邻 $i,j$ 给其它自旋时这两枚条件独立，两个 $U$ 中只有含对方站点的部分能作出非零贡献，绝对值总和至多 $C S^2$。再对 $1-e^{-t\lambda}$ 作一阶展开即可。第三式由 (1) 得到。若在无界严格记录上有一串真实树使这两份增量的比值有统一上界，则原光滑探针的 $D_R$ 有固定正下界。这项判别只需一个预先选定的小正时差，两个增量均由同一原热浴轨迹上的硬读数决定。

分子的另一种实际读法是仅将这棵树的原耦合自时刻零起改为 $\beta+2s w_e$，仍按普通每站率一热浴重抽，初态取改动以前的 $\mu$。记新半群为 $P_t^{(s)}$，对其新平衡律的平稳恒等式求导，正好有 $\partial_s\mu P_t^{(s)} M|_{s=0}=L_t(H,M)$。分母可继续只读未加扰动的磁平方时间序列。令 $\theta_T=(hW)^{-1}\sum_e w_e C_e$，它是这棵实际树加权的近邻热导，则 (8) 的两个同阶式还给全部大临界尺度上的双向标度 $L_t(H,M)/L_t(M,M)\asymp hW=v/(2\theta_T)$。此式保留每棵树实际承担的热方向。

减去其等时最佳线性磁平方预测，记 $N_T=H-M$。此处下标标识选定的树。沿 $D_R\to0$，$\langle N_T,M\rangle=0$，但对上述 $t$ 有 $\langle N_T,P_t M\rangle\le-ctW/n$。这项负的迟时协方差也可用有质量 Poisson 方程读取。存在固定 $z_0$，对每个 $z\ge z_0$ 都有
$$
             \langle N_T,z(z+A)^{-1}M\rangle
                   \le-\frac{cW}{n z}\le -\frac{c'}{z\chi u}.            \tag{8a}
$$
确实 (7) 的 $C_T$ 可取 $C(1+T)^6$。先在 $k_0=\lceil C_0(1+t)\rceil$ 取一个有界截球，其余同噪声截断的上确界按 $Ce^{Ct-ck}$ 衰减。$k_0\le R/2$ 时只在固定宏观余量用 $F_x\le C\sqrt h$，超过 $R$ 的尾直接付指数小费用。$k_0>R/2$ 时，$n^{-1}(1+t)^6$ 已超过简单 $L^2$ 上界。将这一曲率与 (6) 在 $z e^{-zt}$ 下积分，得到 $H$ 的初始率除以 $z$，绝对误差至多 $CW/(nz^2)$ 于 $z\ge1$。$M$ 的相应误差只需 $L_t(M,M)\le CtS$。用 $S/(W/n)=O(u)$ 即得 (8a)。这给一例严格的有符号谱配对，静态校准将其总质量精确扣为零。

## 任一树的固定频带与长时间积分

下面的频带结论适用于任一有限自由子图及任一实的原近邻系数。设 $\Pi_I$ 是 $A$ 的谱投影。存在体积无关的 $0<\alpha<\Lambda<\infty$，
$$
       c B\le\|\Pi_{[\alpha,\Lambda]}H\|^2\le C B,
       \qquad \|\Pi_{[\alpha,\Lambda]}M\|^2\le C S.                     \tag{9}
$$
为得下界，按黑白两色写 $P_b,P_w$ 为各自整色的条件平均。$H$ 在每一色坐标上均为仿射函数，故 $AH=2H-P_bH-P_wH$。将原边分成固定个诱导匹配，使同一匹配的两对端点间无原边。选择一份承载至少固定比例 $B$ 的匹配，给其全部端点外的自旋。各端点对条件独立，各有四个条件概率的统一正下界。对其中每条边 $e=ij$，将 $q_iq_j$ 扣去其在 $1,q_i,q_j$ 的条件正交投影，得到 $Z_e$。各 $Z_e$ 条件正交且方差在正常数之间，并分别正交于仅看全体黑色或仅看全体白色的函数。$H$ 与 $Z_e$ 的配对为 $2w_e E[Z_e^2\mid\mathrm{外部}]$。因此 $\|AH\|^2\ge c B$。另一方面，$\mathcal E(H)\le C B$，$AH$ 是 $\sum_i D_iH$，每项只读一颗星且给星心以外后的均值为零，故 $\|AH\|^2\le C B$。再对这组有限邻域局部函数作单翻差分有 $\mathcal E(AH)\le C B$。二阶谱矩中频率小于 $\alpha$ 的部分至多 $\alpha\mathcal E(H)$，大于 $\Lambda$ 的部分至多 $\mathcal E(AH)/\Lambda$。先择小 $\alpha$、大 $\Lambda$ 即得 (9)。磁平方上界只用 $\mathcal E(M)\le C S$。这个两站残差解释了在原格中改选生成树或给原近邻热权增添空间符号仍需支付的固定频带费用。

以 $z>0$ 取两项真实时间读数
$$
 \begin{split}
 P_H(z)&=\int_0^\infty e^{-zt}\langle H,P_t H\rangle\,dt,\\
 Q_H&=\langle H,(I-P_1)^2 H\rangle
       =\langle H,H\rangle-2\langle H,P_1 H\rangle+\langle H,P_2 H\rangle .
 \end{split}
$$
由 (9) 和一阶谱矩，$Q_H\asymp B$。对于任一物理时长 $T\ge1$，再插入 $I-P_T$ 的读数仍同阶，因而这笔高频质量也可以在原磁化半衰处的几个实际滞后上定位。$P_H$ 是带质量 Poisson 方程的真实二次型，取试函数 $M$ 得
$$
 P_H(z)\ge\frac{v^2}{zv+\mathcal E(M)},\qquad
      h\,P_H(z)Q_H\ge\frac{c}{u^2},\qquad 0<z\le 1/\chi .              \tag{10}
$$
第二式将 (1) 与 (9) 相乘，用 $D_R\to0$ 时 $v\asymp1$。磁化本身的 $Q_M\le C/\chi$。同一树的低质量积分和固定频带读数若使 (10) 左侧在某串严格记录上有界，也足以推出原 Binder 正子列。未给出实现这个上界的真实树。

每棵树还可以用原条件未来均值 $P_sH$ 过滤。它在 $[\alpha,\infty)$ 的平方质量至多 $C e^{-2\alpha s} B$，其磁平方校准损失至多 $s\sqrt{\mathcal E(H)\mathcal E(M)}\le Cs\sqrt{B/\chi}$。如果某串实际树达到 $B[1+\log(2+B)]^2=o(\chi)$，便可取 $s\to\infty$ 使校准损失和上述高频质量同时趋零。两份由同一现场独立续跑的未来读数即可测这种条件预测的二阶量。对未作时间过滤的实际单树，(8)–(10) 始终保留。静态恒等式本身仍允许高频热噪声和低频磁平方并存。

在比 $\chi$ 更长的物理时长上，有另一个可逐树测量的二择。对一切 $t\ge0$，
$$
 v\le\sqrt{v\langle H,P_{2t}H\rangle}
                     +\sqrt{L_t(H,H)L_t(M,M)} .                          \tag{11}
$$
第一项来自 $\langle P_tH,M\rangle$，第二项在正收缩 $I-P_t$ 下作 Cauchy。对严格记录的纯原热浴，所有 $t=o(R^2)$ 均有 $L_t(M,M)\to0$。简证如下。将源切成边长 $\delta R$ 的盒芯，各芯间留宽 $\eta\delta R$ 的缝。缝中磁和方差至多 $C\eta+o(1)$，各盒芯磁和的自身方差总和至多 $C\delta^{3-p}+o(1)$。对各芯独立随机分两色，存在分色使两种颜色各自的双倍磁和都在 $L^4$ 中以 $C(\eta+\delta^{3-p}+o(1))^{1/2}$ 的精度逼近 $Y$。这由符号随机化的四阶界、对原非负盒芯使用 Wick 界以及 Minkowski 得到。故两份平方各在 $L^2$ 中以同一精度逼近 $M$，且支撑相距至少 $c\eta\delta R$。原热浴有限更新锥与 Chebyshev 延时使两份平方的 $I-P_t$ 配对在 $t=o(R^2)$ 趋零。短时误差可用两份平方的上确界与支撑点数，都是 $R$ 的固定幂，故仍被 $e^{-c\eta\delta R}$ 吸收。延时尾只需两方的有界 $L^2$ 范数。先取尺度极限，再令 $\delta,\eta\downarrow0$ 即得冻结。因而对每个这样的增长时钟，同一热树要么仍有 $\langle H,P_{2t}H\rangle\ge v/4$，要么须有 $L_t(H,H)\ge v^2/[4L_t(M,M)]\to\infty$。该二择可跨过 $t\asymp\chi$ 到达任一 $o(R^2)$ 的时长。[原热浴的空间延时](low-frequency-response.md) · [几何分色的能量控制](rotor-punctured-clock.md)

## 一棵可直接选取的原格树

立方体里可沿逐行折返的原最近邻 Hamilton 路 $x_1,\ldots,x_N$ 依次仅比较当前载荷站和下一站并指定下一站幸存。在这条真实枝上，全部 $w_e$ 有一维正递推，不用按分支概率等待抽中它。令 $C_{ij}=\operatorname{Cov}(M,q_iq_j)$、$U_k^*=\sum_{j>k}a C_{x_k x_j}$、$c_k=C_{x_k x_{k+1}}$、$s_k=aU_k^*$、$d_k=U_k^*U_{k+1}^*/c_k$。取 $u_1=s_1$，逐边计算
$$
       p_k=\frac{u_k^2}{u_k+d_k},\qquad
       w_{x_k x_{k+1}}=p_k/c_k,\qquad u_{k+1}=u_k+s_{k+1}-p_k .          \tag{12}
$$
若活载荷是 $b_k$，则 $u_k=b_kU_k^*$。原归并中该站的热导恰为 $U_k^*$，下一站的热导是 $c_k b_k+U_{k+1}^*$。代入已知真实更新即得 (12)。末边有 $d_{N-1}=0$，且 $\sum p_k=v/2$。所有输入可在原热浴硬快照上读取。每份快照的后缀磁和只需一次反向累加，所以一条整格候选路的 $U_k^*$ 和 $c_k$ 的单样本费用为 $O(N)$。可在几条预定实际空间路上比较 $B=\sum(p_k/c_k)^2$，选出过滤费用较低的一枝。

还有不含当前载荷的充分界。写 $s_*=\max s_k\le C/n$、$d_*=\max d_k$ 及 $b_*=(s_*+\sqrt{s_*^2+4s_*d_*})/2$。映射 $x\mapsto s_*+xd_* /(d_*+x)$ 递增且在 $b_*$ 取不动点，所以所有 $u_k\le b_*$。进而
$$
 B\le\frac v2\max_{k<N}\frac{b_*^2}{c_k^2(b_*+d_k)} .                  \tag{13}
$$
它由 $B=\sum p_k(p_k/c_k^2)$ 和 (12) 的单调性得到。这样一条实际路径是否满足高频过滤所需的小费用，可据其原两站温导直接判断。对精确临界无界尺度，(13) 右端的增长仍未获统一控制。
