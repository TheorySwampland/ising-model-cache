# 单质量磁切核上两枚真圈的胞内共站

在原三维临界无限自由态取五枚互相隔正比例格距 $R$ 的体窗，前四枚非负光滑窗分别选外标 $a,b,c,d$，第五枚内窗 $W$ 是边长 $cR$ 的立方。按与前两窗权乘 $G(a,b)^2$ 成比例的概率取红端，蓝端独立且同样取样。红色抽两份独立 $ab$ 电流，蓝色抽两份独立 $cd$ 电流，$K,L$ 分别为各自两份总图的完整源分量。这也是两张独立双真空图各按实际两枚窗标选一簇的律。记 $h_R=u_R/R^3$、$J_R=R^3h_R^2$，$B_t=\sum_{Q_t}G^2$。假设各外窗和内窗间的原两点均与 $h_R$ 可比。固定 $R$ 先作自由耗尽。[双标换源与原两访 (4)](../../critical-3d-ising-lorentzian/work/doubled-vacuum-contact.md#精确换到两份同端点磁腿)

## 给一枚胞的真实重复计数设上限

按格距 $s$ 平铺，$1\le s\le cR$，只计各胞在 $W$ 内的部分。写 $X_Q=|Q\cap W\cap K\cap L|$。也可在同一份原图报告上从每胞共站任取一个子集，记其数为 $Y_Q\le X_Q$。对任意实数 $k\ge1$ 令 $T=\sum_Q\min(k,Y_Q)$。则
$$
 E\sum_Q X_Q\asymp J_R,\qquad
 E T^2\le C k E T+C J_R[J_R+B_{CR}-B_{\lfloor cs\rfloor}],\qquad
 \Pr(T>0)\ge \frac{(ET)^2}{C k ET+C J_R[J_R+B_{CR}-B_{\lfloor cs\rfloor}]} . \tag{1}
$$
逐固定外端，真实一访在 $W$ 中与 $h_R$ 可比，单圈两访至多 $C h_R[G(x-y)+h_R]$，包括 $x=y$。两圈独立给第一式。每胞有至多 $27$ 枚含自身的邻胞，它们和本胞的截断乘积共付 $27 k T$。不邻胞共站相距至少 $s$，撤去截断再将两访相乘、在 $W^2$ 求和。常数项付 $CJ_R^2$，平方腿的费用只由 $s$ 以外的原泡给出。最后用 Cauchy–Schwarz。这里不需假设各胞独立。若按全部实际共站取权并标一站 $x$，$E T/E\sum X_Q$ 恰是该站入选后再以 $\min(1,k/Y_{Q(x)})$ 薄化的概率；未入选时计零。

在泡权好半径中选一列 $R\to\infty$，使 $J_R\to\infty$、$G(R\,\cdot)/h_R$ 在穿孔紧集上一致趋于正质量 Yukawa 核 $C_m$，质量及归一固定。单质量泡权分支容许如此选列。在每个固定 $0<\delta<c$，$(B_{CR}-B_{\lfloor c\delta R\rfloor})/J_R$ 趋于相应归一区域的 $C_m^2$ 积分。因为 $C_m(x)\asymp |x|^{-1}$ 于零点，三维这些截积分有统一上盖。先固定 $\delta$，再向零作慢对角，可选 $M_R\uparrow\infty$、$M_R=o(\min(J_R,R))$，使 $s=\lfloor R/M_R\rfloor$ 时外泡仍为 $O(J_R)$。取 $k=J_R/M_R$，式 (1) 即给
$$
                       \Pr(T>0)\ge c(ET/J_R)^2.                     \tag{2}
$$
这给 $M_R$ 枚近胞各留 $J_R/M_R$ 枚**真正共站**的费用。以 $X_Q$ 取代 $Y_Q$ 时，只须这些胞合计的截断均值有 $cJ_R$。真实共站的一阶矩本身已达 $J_R$；若它只在很少胞内以远超 $k$ 的重数出现，近胞的 Brown 计数无法独自保证 (2) 的右端。对角选择没有给 $M_R$ 一个指定的发散速度。[泡权好半径与切核](bubble-sampled-shell.md#一份泡权同时控制所有较小尺度的磁腿)

## 一侧本色足以传回四端

在红圈两份 $ab$ 电流内分别取各自完整的本色源分量 $S_1,S_2$；可令 $Y_Q=|Q\cap W\cap(S_1\cup S_2)\cap L|$，蓝圈仍取完整两色。给定外端，令 $p=-\kappa_4(a,b,c,d)/(2G(a,b)G(c,d))$。普通 $ab$ 本色与独立 $cd+0$ 完整根的相遇率至多 $2p$。给定本色靶 $S_i$，先在蓝双真空揭去碰靶的全部分量，置 $l=G_{H-\mathrm{已揭}}(c,d)/G_H(c,d)$；蓝 $cd,cd$ 与 $cd,0$ 两根的避让率分别是 $E l^2$、$E l$。由 $1-l^2\le2(1-l)$ 及两枚红色的并集界，有 $\Pr(T>0\mid a,b,c,d)\le8p$。平方端权与普通配对端权在分离窗中密度比一致有界，普通端权下的 $Ep$ 由覆盖四窗的原宽体磁窗 $F$ 的 $C d_R(F)$ 支付。因此只在红侧要求本色可达就有
$$
                   d_R(F)\ge c\,(ET/J_R)^2                         \tag{3}
$$
于上述慢对角。也可加入蓝侧本色可达、红侧完整的站，只再付一个并集常数。[逐固定端点的双源与单侧本色比较](plane-overlap-pressure.md#四个格层站的真实分离权)

若 $Y_Q=X_Q$，式 (2) 的成功属于两张独立双真空图。它还能严格送给同一张双真空内按相同四窗选的两枚**互异**簇与一份额外的单真空。记 $b$ 为同图两枚有标异簇权除以两个单簇权的乘积，$I=\log[Z_H Z_{H-K-L}/(Z_{H-K}Z_{H-L})]$ 按同图异簇律取样。原两孔比较给 $1-Cd_R(F)\le b\le1$，独立圈避让率恰为 $b E e^{-2I}$；附加单真空同时碰两簇的概率至少 $E(1-e^{-I})$。因此该第三色的接通率至少为 $(\Pr_{\rm 独立}(K\cap L\ne\varnothing)-(1-b))/(2b)$，$b>0$ 时成立。回到 (3) 仍须一个原有源颜色可达或其它真实换色证书。[两孔权比与附加单真空 (11)–(13)](../../critical-3d-ising-lorentzian/work/poisson-loop-contact.md#许多真实真空分量在同一张图上的集体费用)

## 从一枚本色根计算胞内的实际接通

冻结一枚红本色根 $S=S_1$。置 $E_Q=S\cap W\cap Q$、$V_Q(x)=\sum_{y\in E_Q}G(x-y)$、$w_x=k/(k+V_Q(x))$。令 $A_Q=\sum_{x\in E_Q}w_x$、$Z_Q=\sum_{x\in E_Q}w_x\mathbf1_{x\in L}$。蓝圈一访给 $E_L Z_Q\asymp h_R A_Q$，两访给 $E_L Z_Q^2\le C h_R k A_Q$，因为胞内 $G(x-y)\ge c h_R$，且 $\sum w_xw_yG(x-y)\le\sum_x w_x^2V_Q(x)\le k A_Q$。在 $Z_Q$ 与 $\min(k,Z_Q)$ 上用 Cauchy–Schwarz，分母至多 $E_L Z_Q+k^{-1}E_L Z_Q^2$，遂有 $E_L\min(k,|E_Q\cap L|)\ge c h_R A_Q$。这从真实蓝圈支付了胞内共站，但该下盖的总量有原格硬上限。定义 $\operatorname{Cap}_G(E)=\sup_{\mu\ge0,\,\operatorname{supp}\mu\subset E}\mu(1)^2/(\mu^\mathsf T G\mu)$，空集容量为零。上面的能量界使 $A_Q\le k\operatorname{Cap}_G(E_Q)$。双真空三访在 $Q$ 及其固定扩大片 $Q^+$ 中给 $B_{cs}\operatorname{Cap}_G(E_Q)\le C\sum_{z\in Q^+}\Pr(z\in K_{ab,0}\mid S)$，其中 $K_{ab,0}$ 是同一红本色补一份独立真空的根。扩大片重叠有界，每站未偏置一访至多 $C h_R$，故
$$
           E_S\sum_Q A_Q\le k E_S\sum_Q\operatorname{Cap}_G(E_Q)
                \le C u_R k/B_{cs}.                                  \tag{4}
$$
在 (2) 的列上 $B_{cs}\sim B_R\gg J_R$。即使 $k=J_R$，用这种磁容量计算胞内共站也无法支付 $J_R$。具体说来，$V_Q(x)\le k$ 的红站期望总数至多 $C u_R k/B_{cs}$。[逐报告的原容量上盖 (2)–(3)](reflected-root-contact.md#覆盖一枚本色根已经花掉整个平方泡)

保留真实重访的有限剂量则给一个等价量。固定 $S,c,d$，对每个胞的 $E_Q$ 格站放独立速率一的 Poisson 钟，另抽一份原双无源图。至 $t$ 时删去其中命中过钟的全部分量，记余图为 $D_Q(t)$。每个胞从全图各自做试验。令 $\ell_Q(t)=G_{D_Q(t)}(c,d)/G(c,d)$，被删磁端的分子取零。蓝 $cd,cd$ 完整根避开钟站的概率为 $E\ell_Q(t)^2$，逐点揭出钟站的无源分量即可换源。由于 $\min(k,n)\asymp k(1-e^{-n/k})$、$1-\ell\le1-\ell^2\le2(1-\ell)$，
$$
 \begin{aligned}
 E_L\min(k,|E_Q\cap L|)&\asymp k[1-E\ell_Q(1/k)],\\
 1-E\ell_Q(1/k)&=\frac1{G(c,d)}\int_0^{1/k}
  E\sum_{z\in E_Q}G_{D_Q(t)}(c,z)G_{D_Q(t)}(z,d)\,dt .             \tag{5}
 \end{aligned}
$$
第二式逐钟使用单站擦簇的精确磁损，已删站记零。式 (1) 的同一外泡上盖对所有 $1\le k\le J_R$ 都给 (2) 与 (3)，其中 $ET\le C J_R$。记 $\mathcal L_{R,k}=E_{S,c,d}\sum_Q[1-E\ell_Q(1/k)]$。于是
$$
         d_R(F)\ge c\left(\frac{k}{J_R}\mathcal L_{R,k}\right)^2,
         \qquad 1\le k\le J_R .                                      \tag{6}
$$
取 $k=J_R/M_R$ 时须有 $\mathcal L_{R,k}\ge c M_R$；取 $k=J_R$ 时，**每枚红站只给 $1/J_R$ 剂量，各胞的远磁损失相加达到一个正常数就足够**。每项都在同一枚实际红根的胞内足迹上计算，允许各胞的蓝访问依赖。尚待下盖的是保留余图涨落的 (5)；仅靠 (4) 的一侧确定性磁荷已排除。[一枚真实无源簇的两点损失 (3)](microscopic-plane-cluster.md#擦掉一枚真分量后的远端磁损失)

## 最近邻格路与独立偶边能看到多深

在一枚边长 $O(R)$ 的工作盒，给两份独立试验分别均匀选模 $L=\lfloor R^2/u_R\rfloor=R^{1/2+o(1)}$ 的三维平移 $v_i$，使用平移后间距 $L$ 的立方网格线骨架。每一步粗格路用 $L$ 枚最近邻键填满。两根异向或同向的网格线至少共约束一个坐标，故不论路怎样选，两骨架的距离均至少为 $\min_j\operatorname{dist}(v_{1j}-v_{2j},L\mathbb Z)$。此距小于 $A\log R$ 的概率仅 $O(A\log R/L)$。粗格上取扩散时间 $\asymp(R/L)^2$ 的普通三维随机游走桥，闭合路可取两条独立的来回桥；随粗网格距 $L/R\to0$，两枚宏观路独立趋于相应的 Brown 桥圈。可先选有界正时长及分离宏观端窗，或混合 Brown 桥寿命以取得有质量的 Green 桥。典型原格站数阶为 $L(R/L)^2\asymp u_R$：不计重复的粗格边数在此时间量级有正比例下盖，因三维游走回访可和；对弥散距离的桥，在前半段用有界的桥末端热核比即可转移短回访估计。上盖由总步数直接给出。

独立加入边率 $q=\tanh^2\beta_c$ 的真偶边币也不能填掉这道缝。三维临界点不超过二维临界点，故 $q\le(\sqrt2-1)^2<1/5$。任一从第一根出发、最后抵达第二根的纯补边段在距离足够时都有长至少 $A\log R$ 的自避前缀；对盒内 $O(R^3)$ 个起点合计，概率至多 $C R^3(5q)^{\lfloor A\log R\rfloor}$。取足够大固定 $A$ 即趋零。这个格路例只检验宏观轨迹、最近邻连通性和单次独立补边。它不满足原磁两访约束。例如真双标圈在内窗中按一站取权，其所在坐标直线上 $O(R)$ 范围的平均共线站数是 $O(1)$，因为 $\sum_{n\ge1}G(ne_1)<\infty$ 且 $Rh_R=o(1)$。网格路的一枚典型内站却有固定正概率坐在长 $L$ 的同向满线上。要在小胞内付出 (2) 或 (3) 的截断质量，仍可利用原格的这种方向约束及未揭边的真实条件律。

## 只在内胞更换红根的对照

保留 (2) 的 Yukawa 原尺度与 $s=o(R)$。另取发散内径 $r$ 使 $B_{C_0r}\le C J_R$，$C_0$ 是容纳各内胞直径的固定倍数。可选泡达到 $J_R$ 的首个倍径附近，再缩固定倍数；由 $B_{cs}\sim B_R\gg J_R$ 及泡的固定倍径慢变，可有 $r=o(s)$。本节蓝色用一枚普通 $cd+0$ 完整磁根 $T$，整幅实验保持同一份。红色用一枚普通 $ab$ 本色根 $S$。先固定四个宏距外标，令 $p_x=\Pr(x\in S)$、$p_{xy}=\Pr(x,y\in S)$、$b_{xy}=\Pr(x,y\in T)$。最后对分离端窗的原磁权平均。写 $m_{\rm b}=E|S\cap W|/u_R$。

每个 $s$ 胞 $Q$ 再剖为边长至多 $r$ 的不交内胞。在各内胞独立重抽一枚有同一对固定外端的原红根，只保留它在本内胞的站。以 $\widehat N_Q$ 记这些红站与蓝根在 $Q$ 的共同站数。红根原有的一访概率逐站保持。这份实验有
$$
 \widehat E\sum_Q\min(J_R,\widehat N_Q)\ \ge\ c\,m_{\rm b}^2J_R .   \tag{7}
$$
若各内胞改抽 $ab+0$ 的真实增广根，则 (7) 的 $m_{\rm b}$ 可换成正常数。证明如下。由于蓝一访在 $W$ 是 $\asymp h_R$，有 $\widehat E\sum_Q\widehat N_Q\asymp m_{\rm b}J_R$，且 $m_{\rm b}\le C$。同内胞的两个格点在红、蓝侧分别用两访上盖 $C h_R(G(x-y)+h_R)$，对全部内胞最多付 $C J_R(B_{C_0r}+J_R)\le C'J_R^2$。同一 $Q$ 中不同内胞，红两访恰为 $p_xp_y\le Ch_R^2$，蓝两访仍用上一上盖，合计至多 $C J_R h_R(u_{Cs}+s^3 h_R)\le C'J_R^2$。这里全程只抽了一枚蓝根。故 $\widehat E\sum_Q\widehat N_Q^2\le C J_R^2$。在胞与报告的乘积测度上用 Cauchy–Schwarz，
$$
 E\sum_Q\min(k,N_Q)\ge
 \frac{(E\sum_Q N_Q)^2}{E\sum_Q N_Q+k^{-1}E\sum_Q N_Q^2}
$$
对任意非负胞计数成立。取 $k=J_R$ 即证。增广红根的一访在整座 $W$ 与 $h_R$ 可比。

在 (5) 的真实有限剂量试验中，各 $s$ 胞原本各自从全图做，故仅在**不同 $s$ 胞之间**重抽红根，$\mathcal L_{R,J_R}$ 的均值完全不变。式 (7) 进一步在一个 $s$ 胞内部、到 $r$ 才重抽。两种试验之间所差的真实量可以只用一枚普通红根的两访给出。令
$$
 \Gamma_{r,s}=\frac1{J_R^2}E_{\rm 端}\!
 \sum_Q\sum_{\substack{x,y\in Q\cap W\\|x-y|_\infty>C_0r}}
                   (p_{xy}-p_xp_y)b_{xy}.
$$
这是有号量，$p_{xy}-p_xp_y$ 只测给定同一对外端的本色占据协方差。在原格不更换红根时有
$$
             d_R(F)\ \ge\
        c\,\frac{m_{\rm b}^{\,4}}{(C+\max(0,\Gamma_{r,s}))^2}.       \tag{8}
$$
具体地，同一原红根及同一原蓝根的 $N_Q=|Q\cap S\cap T\cap W|$ 具有与刷新实验相同的一阶矩。与刷新实验比较胞内平方和，差恰为同一 $Q$ 不同内胞处的 $(p_{xy}-p_xp_y)b_{xy}$ 之和。两位点相距 $\le C_0r$ 的差的绝对值至多 $C J_R^2$，用上述短距两访及 $B_{C_0r}\le CJ_R$ 即可。故 $E\sum N_Q^2\le J_R^2(C+\max(0,\Gamma_{r,s}))$。用同一截断 Cauchy–Schwarz 给 $E\sum\min(J_R,N_Q)$ 的下盖。式 (1)–(2) 的异胞二矩证明同样适用于红本色与蓝一源加真空，而它们在 $W$ 有任何共同站的普通概率已由 $C d_R(F)$ 上盖。代入得 (8)。

于是若这些真实单质量尺度的中央窗有 $m_{\rm b}\ge c>0$，全高斯要求 $\Gamma_{r,s}\gtrsim d_R(F)^{-1/2}$。较小的 $B_{C_0r}$ 与较大的 $B_{CR}-B_{cs}$ 已各以 $O(J_R)$ 支付。余下的相干来自同一位红磁端伙伴在中间距离的反复到访，且按另一枚实磁根的两访加权。原模型尚未给出这项实际有号协方差的独立上盖，也未保证未加真空的 $m_{\rm b}$ 不消失。
