# 非凸闭壳与同一份双真空中的穿壳分量数

在正 Coulomb 分支取两枚固定、互相分离的非负光滑体磁源 $u,v$。在真实有源电流加独立真空中，$K$ 是完整源分量，$\gamma$ 是有源色的有序奇边骨架。在任一把 $\gamma/R$ 的闭迹和 $R^{-2}$ 占据同时传递的子极限，记红闭迹为 $P$，Brown 占据的闭支撑为 $S$。以下把 $S\not\subseteq P$ 的正概率事件归结为完全无源的宏观簇数问题。所用护卫区域可以任意放置，论证不要求闭壳的凸性、支撑面或亏格条件。[原簇的 Brown 占据及端点](current-occupation-limit.md) · [红骨架紧性与联合子极限](folded-brownian-barrier.md#真四端率给单色骨架的支撑分岔)

若某个联合子极限有 $\Pr(S\not\subseteq P)>0$，就存在两枚固定同心立方盒 $B_0\Subset B_1$、常数 $d>0$，使完全独立于磁端的原双真空满足

$$
 \liminf_{j\to\infty}\Pr_{00}\{N_{R_j}(B_0,B_1)>k\}\ge d
               \qquad\text{对每个固定 }k .                         \tag{1}
$$

这里 $N_R$ 数同一份并图中既碰 $RB_0$、又到达 $RB_1$ 外的**不同完整分量**，沿产生该联合极限的尺度取下极限。故若这些计数对每对有理嵌套盒都紧，便几乎必有 $S\subseteq P$。这时 $P\cap S$ 含有一整条连接两个端点的连续像，每个分开端点的非凸多面闭壳都同时取得共同点。另一个更弱的充分条件只看一个普通真空根：在条件于其接通距离 $r$ 的真实记录上，$r^{-2}|C_0\cap Q_{2r}|$ 接近零的概率对大尺度一致消失。目前能证明厚臂占有固定比例；(9)–(11) 将尚待排除的薄臂比例与同一原格的固定四磁源缺口联系起来。

## 给定真红骨架后，从独立真空定价它的全部附着质量

先在任一有限自由铁磁图 $H$ 固定两磁端。令 $A$ 为红骨架的全部顶点，$I$ 为已查红键。另取与骨架独立的两份 $H$ 上的无源电流，$D_A$ 表示其碰到 $A$ 的所有完整分量之并。对任一确定的点集 $M$，有逐骨架的比较

$$
   Q_H^{ab,0}(K\cap M\ne\varnothing\mid\gamma,I)
         \le \Pr_{H}^{0,0}(D_A\cap M\ne\varnothing).             \tag{2}
$$

这里的 $(\gamma,I)$ 含真实检查顺序和所得奇偶，未先公开已查偶键是否有正偶重数。若 $A\cap M$ 非空，两侧都为一。否则真实红余图 $D=H-I$ 上是一份真空，蓝色仍在 $H$。$I$ 的已走奇键使整个 $A$ 连通。其余已查偶键独立以 $1-\operatorname{sech}J_e$ 的概率为正，每条都接触 $A$。从 $M$ 揭示混合图 $D,H$ 中碰 $M$ 的全部分量，顶点并为 $C$。在 $C\cap A=\varnothing$ 上，没有 $I$ 键内含于 $C$。实际避开 $K$ 还须从 $A$ 通入 $C$ 的各条已查偶键为零，给因子 $\prod_{e\in I:\,e\text{ 跨 }C}\operatorname{sech}J_e$。这些即是全部额外条件，因为真空路径首次进入 $A$ 前只能走上述中性分量。

改用两份完整的 $H$ 真空。对相同的 $C$ 和内部电流，蓝权一样。以 $Z_G$ 为每站自旋先验归一的配分和、$z_G$ 为无源高温奇图和。新红外部权除以实际红外部权恰为

$$
  \frac{Z_{H-C}/Z_H}
       {(Z_{D-C}/Z_D)\prod_{e\in I:\,e\text{ 跨 }C}\operatorname{sech}J_e}
       =\frac{z_{H-C}/z_{D-C}}{z_H/z_D}\le1 .
$$

$\cosh$ 因子逐键抵消。最后一步用 $\log z$ 对保留键集的超模性，单独加键的增益在较大图上至少一样大。故完整独立双真空避开 $A$ 的质量只降，得 (2)。允许不同图的真空接线比较可用同样的分量揭示，保留上述偶边因子使目标正好是骨架自身。[高温骨架权与配分和的超模性](first-backbone-meeting.md) · [两份无源电流的局部耦合单调性](https://arxiv.org/html/2107.12880#S3.SS2)

特别地，设 $w$ 非负有界，$m_C=R^{-2}\sum_{x\in C}w(x/R)$。把 $M$ 取为各点独立强度 $R^{-2}w(x/R)$ 的 Poisson 标记；若只读取 $M$ 是否与图相交无需保留重数。对所有只依真实红骨架的 $0\le H_0\le1$，(2) 给

$$
 E_{ab,0}[H_0(1-e^{-m_K})]
 \le E_{\gamma,00}\left[H_0\big(1-e^{-\sum_{C:\,C\cap\gamma\ne\varnothing}m_C}\big)\right]. \tag{3}
$$

亦可取 $M$ 为单点，再求和比较各自的未截断质量。式 (3) 的截断上界一，便于获得具有固定概率的簇数结论。

## 任何碰到真红骨架的单枚真空分量都须付平方质量

记 $C_H(u,v)=\sum_{a,b}u_R(a)v_R(b)G_H(a,b)$，其中 $u_R=R^{-3}u(\cdot/R)$、$v_R$ 同理。令 $\Gamma$ 是原自由大盒，$J\subseteq\Gamma$ 为任意删图。源磁腿为零时，乘了它的试验项取零。归一化的平方预算为

$$
  D_R(J)=\frac{C_J(u,v)}{C_\Gamma(u,v)}
     E^{J}_{\gamma,00}\sum_{C:\,C\cap\gamma\ne\varnothing}m_C^2 .
$$

在固定有界格窗中 $w$ 取固定非负光滑上包络即可。对 $0<\eta<1$ 有

$$
  D_R(J)\le C_{u,v,w}\left(\eta+R^{-1}+
               \frac{\Delta_{\Gamma,R}(u,v,w,w)}{\eta}\right),
 \qquad
 \Delta_{\Gamma,R}(u,v,w,w)=
  R^2\sum_{a,b,x,y}u_R(a)v_R(b)w_R(x)w_R(y)[-U_{4,\Gamma}(a,b,x,y)] . \tag{4}
$$

这里 $w_R(x)=R^{-3}w(x/R)$。在每个 $R$ 充分耗尽外盒后，$C_\Gamma(u,v)\asymp R^{-1}$；$\Delta_{\Gamma,R}$ 是经典磁化规范的固定四点缺口，正 Coulomb 分支趋零。特别地，(4) 在全部删图上一致给 $D_R(J)=o(1)$，可在自由耗尽后先固定 $\eta$ 再缩小它。

展开 $m_C^2$，标上实际两个顶点 $x,y$。若 $|x-y|_\infty\le\eta R$，舍掉碰红事件，双真空同簇率是 $G_J(x,y)^2\le C/(1+|x-y|)^2$。这些项的 $R^{-4}$ 倍总和至多 $C(\eta+R^{-1})$。其余标记先换源，条件于 $x,y$ 同簇的双真空分量就是两份独立同端点 $xy$ 电流的源分量。对于给定的独立红路径 $A$，这一分量碰 $A$ 的概率至多为一份 $xy$ 源加真空碰 $A$ 的概率的两倍。具体地，以 $A$ 清除一张双真空图的中性分量，设删后 $xy$ 二点与原 $xy$ 二点之比为 $L\in[0,1]$。两种避让概率分别为 $E L^2$ 和 $E L$，用 $1-L^2\le 2(1-L)$。再对红骨架平均，后一命中概率至多为原两条独立 $ab,xy$ 有源电流四端接通率的两倍。因而包括磁腿权的每个远标记的质量上盖为 $2G_J(x,y)[-U_{4,J}(a,b,x,y)]$。重复跨色端点可用模二换源直接处理，或将固定测试的跨近对先截掉后撤去。[同端点分量与单腿的避让比较](vacuum-palm-occupation.md#同端点两份有源电流及两次独立真空增广) · [单骨架对独立磁簇的命中，式 (1)](first-backbone-meeting.md)

远标记还给 $G_J(x,y)\le C/(\eta R)$。四点负累积量逐点随加键不减，可由 $\Gamma$ 的同一量支付。插入 $R^{-4}$、两个 $w$ 的概率型权和磁腿分母，即得 (4) 的系数。[铁磁 Ising 截断关联对耦合的单调性](https://arxiv.org/abs/2207.12247) · [更正的随机电流证明](https://arxiv.org/abs/2611.09151)

## 用一份没有磁端的真空检验任意闭壳

取 $0\le w\le1$，支撑紧含 $B_0$，$H_0={\bf1}_{\gamma\cap RB_1=\varnothing}$。在 (3) 的独立双真空中，任何既碰红线又在 $B_0$ 有质量的分量都横跨厚度 $R\operatorname{dist}(B_0,B_1^c)$。若其数至多 $k$，这些质量之和至多 $[k\sum_{C:\,C\cap\gamma\ne\varnothing}m_C^2]^{1/2}$。因此在原磁化端点律下，对每个 $k\ge1$ 有

$$
 Q_{u,v}(\gamma\cap RB_1=\varnothing,\ m_K\ge s)
       \le \frac{\Pr_{00}(N_R(B_0,B_1)>k)+\sqrt{kD_R(\Gamma)}}{1-e^{-s}},
                       \qquad s>0 .                                \tag{5}
$$

$N_R$ 是普通未加权的独立真空簇数；可先在原有限盒使用此式。给定 $R$，临界全格无源双电流无无限分量，因此碰固定有限 $RB_0$ 的分量在有限窗口可全部辨认，原自由耗尽传递 $N_R$ 的事件。有源骨架和实际占据的固定尺度局域化同理。[双真空临界不渗流与自由极限，式 (1.29) 后的说明](https://arxiv.org/html/2510.23423v2#S1.SS2) · [固定源分量与骨架的自由耗尽](folded-brownian-barrier.md)

在 $S\not\subseteq P$ 上，某枚有理开盒碰 $S$ 且其略扩大闭盒与 $P$ 保持正距。因为 $S$ 是占据测度的支撑，存在一枚预定的非负光滑 $w$ 紧含内盒，$\mu(w)>s>0$。取可数基使一组固定选择的事件仍有正概率。沿联合子列，由 Hausdorff 与 vague 收敛的开集下界，(5) 左侧有正下极限。这便给 (1)，常数可取为相应下极限乘 $1-e^{-s}$。更细地，可按 $D_R(\Gamma)\to0$ 选择 $k_R\to\infty$ 使 $k_R D_R(\Gamma)\to0$，(5) 仍留下相同的正下极限。甚至在凸面判据已经给出某个公共点的情形，(5) 还控制一个体盒中原 Brown 占据质量与整个红迹分离的事件。

反之，若原双真空的这些固定厚度簇数在所用尺度紧，先在 (5) 令 $R\to\infty$，再增大 $k$，对可数护卫盒便有 $S\subseteq P$。三维有限寿命 Brown 路段的像连通、包含两个端点，且等于其占据测度的支撑。这解释了为何所有分离闭壳可在同一份极限中处理，而不需分别修补凹角。现有二维双电流穿越结果及四维以上的单根长臂定理均未给所需的三维多分量紧性。[二维穿越的尺度估计](https://arxiv.org/html/2107.12880#S4) · [高维双真空一臂定理 1.13–1.14](https://arxiv.org/html/2510.23423v2#S1.SS2)

## 一个双边界自旋配分比控制整簇数

令 $Q_r(x)$ 是格点最大范数半径 $r$ 的闭盒，$\partial Q_r(x)$ 是其外层格点。对 $r<t$，取含两条边界的格环 $Q_t\setminus Q_{r-1}$。将内边界上所有自旋设为同一符号，将外边界上所有自旋设为另一共同符号。内正外正和内正外负的有限格环配分和分别记作 $Z_{++}(r,t),Z_{+-}(r,t)$，定义

$$
 m(r,t)=\frac{Z_{++}(r,t)-Z_{+-}(r,t)}
              {Z_{++}(r,t)+Z_{+-}(r,t)}.
$$

它就是分别接线后的两枚端点自旋的二点。若 $N(r,t)$ 数碰到这两条边界的不同完整分量，则对任意自由删图 $J\subseteq\Gamma$，整簇数有统一几何尾

$$
          \Pr^{00}_J\{N(r,t)\ge k\}\le m(r,t)^{2k},
                           \qquad k\ge1.                              \tag{6}
$$

先看一枚。将两份电流中内边界各点用耦合趋于无穷的附加键互连，对外边界亦然。每组附加键的端点均在相应边界内，故双真空的集合间连通率随这次接线不减。对死点先补上孤点即可。取接线极限后，集合间连通是两个缩点的二点平方。此时用普通自旋 GKS 恢复原格的任何缺边，令外盒完整包住所用格环。环内、外的剩余区域各只经一枚固定符号与环耦合，分别翻转这些区域的所有自旋说明其求和与该符号无关。留下的恰是 $m(r,t)^2$。于是同一上界适用于任何随机已揭示整簇后的自由余图。[双真空集合间连通对边界接线单调，引理 3.2](https://arxiv.org/html/2107.12880#S3.SS2)

给内边界的点预定排序，逐点揭示其所属的完整双真空分量，已经揭完的点略去。一旦首次发现某分量碰外边界，暂停并删去至此所揭示的全部分量，包括之前未曾穿越的分量。所有跨出已揭集合的边都为零，余下两色仍是同一删图上两份独立自由真空。若原来至少有 $k$ 枚穿越分量，则成功暂停后余图仍有至少 $k-1$ 枚。对逐次成功的概率作条件估计，由单枚界归纳即得 (6)。这一步保留完整并图中的分量标签，不把一枚来回穿环的分量重复计数。

固定任意 $L>1$。对 $B_0\Subset B_1$，可选一个 $c>0$，令 $r=\lfloor cR\rfloor$、$t=\lfloor Lr\rfloor$，用数目有界的 $M=M(B_0,B_1,L)$ 枚平移 $Q_r$ 盖住离散内盒，并令相应的 $Q_t$ 都落在外盒内。同一大环中的每枚穿越分量至少碰到一枚小格环的两条边界，故由 (6) 及并集界，

$$
 \Pr^{00}\{N_R(B_0,B_1)>k\}\le
          M\,m(\lfloor cR\rfloor,\lfloor L\lfloor cR\rfloor\rfloor)^{\,2\lceil k/M\rceil}.
                                                                    \tag{7}
$$

只要有某个 $L>1$ 使 $\sup_{r\ge r_0}Z_{++}(r,\lfloor Lr\rfloor)/Z_{+-}(r,\lfloor Lr\rfloor)<\infty$，(7) 即给 (1) 所需的全部紧性，进而 $S\subseteq P$。还可对这个充分条件取定量逆否。若在 (5) 左侧有正下极限 $p$，记 $\Delta_R$ 为耗尽外盒后的 (4) 中同一固定四源缺口，$e_R=R^{-1}+\sqrt{\Delta_R}$。取 $\eta=\max(R^{-1},\sqrt{\Delta_R})$ 得 $D_R\le C e_R$。令 $k=\lfloor c_p/e_R\rfloor$ 并取 $c_p>0$ 足够小，使 (5) 中的平方根少于 $p(1-e^{-s})/4$。沿原子列，大环有多于 $k$ 枚完整穿越分量的概率下界为正。于是对每个预定的 $L>1$、上述 $r,t$，(7) 强制

$$
  1-m(r,t)\le C_{p,s,B_0,B_1,L}\,e_R,\qquad
  \frac{Z_{++}(r,t)}{Z_{+-}(r,t)}
             \ge c_{p,s,B_0,B_1,L}\,e_R^{-1}.                       \tag{8}
$$

因此若完整 Brown 路径有正概率离开可见红骨架，内外相反边界的相对自由能代价 $\log(Z_{++}/Z_{+-})$ 在每种固定模数的某列格环上至少增长为 $\log(1/e_R)-O(1)$。这里需要的是有限临界格环两种真实符号边界的配分比；固定磁源的高斯矩收敛尚无对它的一致上界。

## 一个无源根的长臂可以只按体积检验

其实只须排除归一质量过小的一类普通长臂。设 $C_0$ 是无限自由双真空中原点所在的完整分量。固定 $L>0$，取 $0<\rho<\operatorname{dist}_\infty(B_0,B_1^c)$。选固定非负光滑 $\chi\ge w$，使其在 $B_0+Q_{L+1}(0)$ 上至少为一。下式的 $D_R(\chi)$ 是 (4) 在全图用 $\chi$ 代替 $w$ 的平方预算。对任意 $\tau>0$，

$$
 \begin{aligned}
 &(1-e^{-s})Q_{u,v}(\gamma\cap RB_1=\varnothing,\ m_K(w)\ge s)\\
 &\quad\le C_wR\,\Pr_{00}\!\left(0\leftrightarrow\partial Q_{\lfloor\rho R\rfloor},
          \ |C_0\cap Q_{\lfloor LR\rfloor}|\le\tau R^2\right)
                 +\frac{D_R(\chi)}{\tau}.                           \tag{9}
 \end{aligned}
$$

在 (3) 右侧用 $1-e^{-x}\le x$。若与骨架相碰的分量有 $m_C(\chi)>\tau$，其 $m_C(w)$ 的总和由 $\sum_{C\cap\gamma\ne\varnothing}m_C(\chi)^2/\tau$ 支付。对小分量把 $m_C(w)$ 展开为各真实顶点的和。每枚 $x\in RB_0$ 与避开 $RB_1$ 的原红线处在同一真空分量时，它必连到 $x+\partial Q_{\lfloor\rho R\rfloor}$。以它为中心半径 $\lfloor LR\rfloor$ 内的真实分量顶点数至多 $\tau R^2$。到此可舍掉与红线相接的条件，只按全格双真空的平移不变性求和，系数为 $R^{-2}\sum_x w(x/R)\le C_w R$。这给 (9)，仍是先固定 $R$ 作自由耗尽。

若实际逃逸概率沿原子列有正下极限，记 $e_R(\chi)=R^{-1}+\sqrt{\Delta_R(u,v,\chi,\chi)}$。在 (9) 取 $\tau=C_{p,s,\chi} e_R(\chi)$，其中常数足够大，则该列上对每个固定 $L$ 均有

$$
 \liminf_j R_j\,\Pr_{00}\!\left(
  0\leftrightarrow\partial Q_{\lfloor\rho R_j\rfloor},\
  |C_0\cap Q_{\lfloor LR_j\rfloor}|
                \le C_{p,s,\chi}e_{R_j}(\chi)R_j^2\right)>0.        \tag{10}
$$

所以只要普通根从 $0$ 达到 $r$ 的同时在 $Q_{2r}$ 仅有 $\epsilon r^2$ 个点，其概率满足
$\lim_{\epsilon\downarrow0}\limsup_{r\to\infty}r\Pr_{00}(0\leftrightarrow\partial Q_r,\ |C_0\cap Q_{2r}|\le\epsilon r^2)=0$，就已能推出 $S\subseteq P$。在 (9) 可选 $L>2\rho$ 留出取整余量，小大盒质量事件蕴含较小 $Q_{2\lfloor\rho R\rfloor}$ 的同一上盖。该判据允许一份无源图内的长分量数增长，只要求这些细长分量占据的格点率足够低。

同一尺度已有另一类厚臂作比较。只用正 Coulomb 二点，对于每个固定 $\rho,L>0$ 就存在 $b,c>0$ 使

$$
  \Pr_{00}\!\left(0\leftrightarrow\partial Q_{\lfloor\rho R\rfloor},\
                 |C_0\cap Q_{\lfloor LR\rfloor}|\ge bR^2\right)
                        \ge c/R .                                    \tag{11}
$$

在距原点大于 $\rho$ 的固定小球 $U$ 取远格点 $y$，另在 $Q_L(0)$ 中取与 $0,U$ 均分离的小球 $V$。固定 $y\in RU$，条件于 $0\leftrightarrow y$ 后，$C_0$ 在 $RV$ 的体积一阶矩至少 $cR^2$，二阶矩至多 $CR^4$。前者用三点同簇率至少 $G(0,y)G(y,z)G(z,0)$ 后除以 $G(0,y)^2$。后者用四点同簇的圈上盖，对 $z,z'\in RV$ 至多 $C(R^{-4}+R^{-3}G(z-z'))$，同样除以 $G(0,y)^2$ 并求和。故在此条件下取得 $bR^2$ 体积的概率至少 $c$，对 $y$ 一致。记 $X=|C_0\cap RU|$，于是 $E[X{\bf1}_{\{|C_0\cap RV|\ge bR^2\}}]\ge cR$。三点同簇上盖 $2G(0,y)G(y,y')G(y',0)$ 给 $EX^2\le CR^3$。Cauchy–Schwarz 便把相应的未加权概率下盖于 $c/R$。[三访的双向界，式 (5)](vacuum-palm-occupation.md) · [双真空四访的圈上盖](vacuum-multiple-disk.md)

原两磁标记的反射上界同时给匹配的总臂率。将两个端点都标为 $0$，奇源模二抵消，留有标记的源分量正是 $C_0$。对距原点 $r$ 的每张坐标格面 $\Pi$，原源加真空命中屏障给
$\Pr_{00}(C_0\cap\Pi\ne\varnothing)\le 2G(0,2re_1)$。对六面求和并用 Coulomb 上界，得 $\Pr_{00}(0\leftrightarrow\partial Q_r)\le 12G(0,2re_1)\le C/r$。结合 (10)、(11)，有效逃逸会使条件于普通长臂的真空原记录在同一尺度上有两个各具固定正比例的子群，在任一预定 $Q_{LR}$ 中一批有 $\ge bR^2$ 个点，另一批只有 $O(e_R(\chi)R^2)$ 个点。[含重复标记的原反射上界，式 (10)–(14)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md) · [本单元的同图反射边界式](folded-brownian-barrier.md)

一枚可直接保留的硬时钟上界如下。令有限图 $H$ 关于 $\Pi$ 的反射为 $\theta$，$M=\theta M$ 是与电流独立的任意硬标点集。固定 $M$ 后，

$$
 \Pr_H^{00}(C_x\cap\Pi\ne\varnothing,\ C_x\cap M=\varnothing)
 \le \Pr_{H-M}^{00}(C_x\cap\Pi\ne\varnothing)
 \le 2G_{H-M}(x,\theta x).                                         \tag{12}
$$

若 $x\in M$ 两端取零。对任一避开 $M$ 的根分量顶点集 $C$ 及其内部整数记录，改用 $H-M$ 时内部权相同。外部权由 $(Z_{H-C}/Z_H)^2$ 增到 $(Z_{H-M-C}/Z_{H-M})^2$，这次用的是完整自旋配分和的删点超模性，含各键 $\cosh$ 因子。求和给第一步；确定的 $H-M$ 仍反射对称，故可作第二步。它允许在整座壳上的任一护卫格盒使用独立成对标记。若改为清除一切触钟的实际中性分量，这时余图通常失去反射对称，(12) 中的直接删点核与已识别 Brown 软杀死的核有不同的有限格定义。由 (12) 单独附加一个独立时钟，还未得到 (10) 左端趋零。

## 保留原先在另一片壳上的时钟

如要求同时压低与红可见区分离的另一份占据测试 $W\ge0$，上述试验还可保留 $e^{-\lambda\mu_R(W)}$。以独立 $R^{-2}\lambda W$ 时钟在双真空中清除一切触钟的完整分量，令 $J$ 为余图。内含红骨架观测的源分量清除恒等式将 (3) 左侧乘钟权的原磁质量换成 $E_J[C_J(u,v) E^J_{\gamma,0}(H_0(1-e^{-m_K}))]$，归一分母仍为全图 $C_\Gamma(u,v)$。在每个 $J$ 做 (2)–(5)，平方误差由 (4) 对所有 $J$ 一致支付。无源簇数项可放宽 $C_J/C_\Gamma\le1$，并把余图双真空接回先前揭示的清除分量。所余的长簇恰为原双真空在该抽样中未触钟的长簇，故 (5) 右边还可只数这批未被 $W$ 标记的分量。先取固定 $\lambda$ 的尺度极限即可，毋须令 $\lambda$ 和 $R$ 同时增长。[含整份源分量记录的时钟恒等式](current-occupation-limit.md)
