# 三维临界磁腿在自由薄层与交叉走廊中的传递

设 $S_H=\mathbb Z^2\times\{1,\ldots,H\}$，只保留内部最近邻键。记 $G_{S_H,\beta}$ 为自由态二点函数，$\phi^0$ 为 $q=2$ 的自由 FK 态，$\beta_c$ 始终是三维全格的临界逆温。存在与 $H$ 无关的 $a,A,c,C>0$，使

$$
\phi^0_{S_H,\beta_c+a e^{-AH}}\preceq
   \left.\phi^0_{\mathbb Z^3,\beta_c-a e^{-AH}}\right|_{E(S_H)},
\qquad
G_{S_H,\beta_c}(u,v)\le C\exp[-c |u-v|_\infty e^{-CH}].
\tag{1}
$$

第一式比较只看保留键的所有递增事件。因此 $\beta_c(S_H)\ge\beta_c+a e^{-AH}$。即使端点留在原三维磁腿上，只要求一段指定的宏观骨架留于厚度小于 $\epsilon\log R$ 的层，第二式仍给伸展指数的费用。高、宽、长均为 $R$ 固定倍数时，同一原自由盒内两份按真正磁端点取样的 FK 各自横穿指定正交走廊，有尺度一致的联合下界。把投影相交传给四点函数另需下文式 (7) 的外部奇偶与高度费用。

Bodineau 的薄层定理在 $p>p_c$ 先固定 $p$，再选取容许渗流的厚度。Severo 的证明也在这个严格有序区使用正表面张力。平面边界自旋的 Pfaffian 公式来自按周界交错的两条路径实际相遇。有限程二维模型中临界涌现的 Pfaffian 公式使用该模型自己的临界温度。这里直接处理 $p=1-e^{-2\beta_c(\mathbb Z^3)}$ 和嵌入全格的原键。[Bodineau，定理 2.1](https://arxiv.org/abs/math/0309300) · [Severo，定理 1.1](https://arxiv.org/pdf/2312.06831) · [Aizenman–Duminil-Copin–Tassion–Warzel，定理 1.1、1.2](https://arxiv.org/pdf/1801.04960)

## 一条接缝键可以补偿薄层内的增温

在有限图上用 $s_e=\log(e^{2\beta_e}-1)$ 作为键参数，则 $\partial_{s_e}\phi(A)=\operatorname{Cov}_\phi(\mathbf1_A,\omega_e)$。先取一块含 $m$ 条边的有限图，允许任意边界划分，将已连的边界顶点收缩。设 $e,f$ 落在收缩图的同一个简单圈上。各 $s$ 位于固定紧区间且 $q=2$。存在只依区间的 $c_0,C_0>0$，使每个递增事件 $A$ 满足

$$
\partial_{s_f}\phi(A)\ge c_0 e^{-C_0 m}\,\partial_{s_e}\phi(A).
\tag{2}
$$

单键热浴的条件开率 $\pi_g$ 为 $v_g/(1+v_g)$ 或 $v_g/(q+v_g)$，$v_g=e^{s_g}$。两个值之差至少为固定 $\Delta>0$，开、关条件概率均至少为 $\rho>0$。对任何递增函数 $B$，在 $f$ 之外条件化，FKG 与热浴单调性给

$$
\operatorname{Cov}(B,\omega_f)\ge
 E[\pi_f(1-\pi_f)\,\partial_f B],
\qquad
\partial_f B=B(\omega^{f=1})-B(\omega^{f=0}).
\tag{3}
$$

全协方差公式的剩余项是两个关于其余边的递增函数的协方差。若 $\mathbf1_A$ 在某个配置上依赖 $f$，(3) 已给至少 $\rho^{m+1}$ 的下界。

将边按图拟阵的连通分量分组。同组两条不同边恰可同处于一个圈中，桥和自环各成一组。FK 密度为常数乘 $\prod_g v_g^{\omega_g}q^{-\operatorname{rank}(\omega)}$，而秩在这些组上可加，故各组独立。若 $\partial_{s_e}\phi(A)>0$，指标必在某种配置上依赖 $e,f$ 所在组的至少一条边 $g$。余下只需处理 $g\ne f$。保留 $f,g$，用其余每条边各更新一次的热浴算子把 $\mathbf1_A$ 变成递增的 $B$。更新保持 $\phi$，且冻结 $f$，所以 $\operatorname{Cov}(B,\omega_f)=\operatorname{Cov}(\mathbf1_A,\omega_f)$。在能见到原 $g$ 依赖的那个 $f$ 值，任意初始配置均有 $\partial_g B\ge\rho^{m-2}$。为证此式，单调耦合从 $g=0,1$ 出发的两次扫描，各步用同一均匀数指定其余键的目标开关。实现使指标依赖 $g$ 的那组开关的概率至少为 $\rho^{m-2}$。

再更新 $g$，所得 $P_gB$ 与 $\omega_f$ 的协方差仍保持。令 $f,g$ 的一条共同圈的其余边全开，圈外边全关。此时翻转 $f$ 会使 $\pi_g$ 增加至少 $\Delta$。因为 $B$ 对 $f$ 也递增，$\partial_f P_g B$ 至少是此增量乘 $\partial_g B$，可以在刚才选定的那个 $f$ 值计算后者。该其余边配置在 (3) 中有至少 $\rho^{m-2}$ 的概率，这个差分与旧 $g$ 状态无关。由此得协方差下界 $\Delta\rho^{2m-2}$。再用 $\partial_{s_e}\phi(A)\le1$ 即得 (2)。同圈比较只须 $q>1$，其严格常数来自两个开率的差。[FK 对交互强度的导数与严格单调性的相关原始工作](https://www.statslab.cam.ac.uk/~grg/papers/potts.pdf)

现取薄层内的边 $e$，按正坐标方向记其出发点的平面投影为 $u$。指定 $f(u)=\{(u,H),(u,H+1)\}$。两键同处一条宽一、长至多 $H$ 的竖直长方形边圈。若 $e$ 竖直，就取紧邻的平行柱作回边。取局部块为与圈顶点相接的全部原键，边数至多 $C(H+1)$。圈顶点均无通向块外的未列边，故任何外部划分都保留这条简单圈。

把 $s_f$ 减 $d>0$，同时把 $s_e$ 增至多 $c_1 e^{-C_1H}d$。沿直线插值，(2) 使局部块在相同外部划分下的每个递增概率只降不升。全图也有相同的随机序。用块热浴和每条块外边的单键热浴更新两份有限图。外部有序时，用 FK 边界单调性再用刚证的同边界比较耦合块更新，块外单键参数相同也保持有序。有限不可约链收敛到各自的 FK 律。由此逐次改动不同的 $e,f$ 也能传递全图的序。

在足以容纳所用局部块的三维自由大盒中，从所有键参数 $s_c-\epsilon_H$ 出发。对薄层的大有限子盒中的每条保留键应用上一段。每个 $f(u)$ 至多负责 $3H$ 条边。取 $d=d_0/(3H)$，其中 $d_0>0$ 固定。可为每条保留键支付 $2\epsilon_H$，其中 $\epsilon_H=c_1e^{-C_1H}d_0/(6H)$，各中间参数始终留在固定紧区间。最后删去薄层子盒以外的全部键，得到键参数 $s_c+\epsilon_H$ 的自由子盒，仍由起初的三维大盒支配。转回逆温时 $ds/d\beta$ 有固定上下界。耗尽薄层子盒并放大常数吸收 $H^{-1}$，得到 (1) 的第一式。

## 薄层横穿的热学代价

对 $\beta=\beta_c-t$ 的全格记 $\chi=\sum_xG_\beta(x)$。取 $r=\lceil\sqrt\chi\rceil$，三维红外上界在半径 $r$ 内给 $\sum G_\beta^2\le Cr$，在外面给 $C\chi/r$。Ising 的零场微分不等式给 $\partial_t(\chi^{-1})\ge c/\sqrt\chi$。从 $\chi^{-1}(0)=0$ 积分得 $\chi\le Ct^{-2}$，也是 Aizenman–Fernández 引理 A.1 在 $s=3/2$ 的结论。[Aizenman–Fernández，(A.4)、(A.7)–(A.9)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

对半径 $1,\ldots,K\lceil\chi\rceil$ 的立方盒求和，其自由 Simon–Lieb 出射和之和至多 $6\beta\chi$，因为每个表面格点只在一个半径上出现。取固定大 $K$ 就有一盒出射和小于 $1/2$。从任意格点用这些盒的平移反复截断磁腿，每步行进至多 $C\chi$，总费用至多 $1/2$。因此 $G_{\beta_c-t}(u,v)\le C\exp[-c t^2 |u-v|_\infty]$。与 (1) 的第一式合用得第二式。存在固定 $\epsilon>0$，当 $H\le\epsilon\log(2+R)$ 且 $|u-v|_\infty\ge dR$ 时，右端至多 $C_d e^{-c_d\sqrt R}$。[Duminil-Copin–Tassion，Simon–Lieb 迭代](https://arxiv.org/html/1502.03050v3#S2.SS5)

在同一自由薄层内取四枚切向支撑互距至少 $dR$ 的原磁化。每一对腿均受上述上界，随机电流交换式给 $-U_4(a,b,c,d)\le2G(a,c)G(b,d)$。即使各端点是带 $b_R R$ 归一化的切片，或以 $b_R R/H$ 归一化作 $H$ 层平均，端点总权仍至多 $C b_R R^3$。原方差至少为 $cR^3$，故这些四点的绝对值合计至多 $C R^6 e^{-c_d\sqrt R}$。

对固定三维体源，还有覆盖所有 $H\le R$ 的端点费用。即使保留无限原态的四点函数，只收取四端高度全落在某一共同 $H$ 层窗口的项，其归一化和在 SQ 尺度也至多为 $C(H/R)^3$。选第一个端点有 $O(R^3)$ 种，其余每个至多 $O(R^2H)$ 种，这允许窗口位置依端点任意选择。投影分离使每项 $-U_4\le C h_R^2$，再用 $b_R^4R^{12}h_R^2\asymp1$ 即得。若为两个指定磁腿分别挑选高度窗口，只要求各自两端落在本色窗口，相同计数给 $C(H/R)^2$。切片的额外 $R$ 归一化避开这项计数损失，上一段仍适用于真正嵌入的自由层。[原 SQ 点态上界及方差](ordered-packet-supply.md)

此费用也能在未删键的原模型内检验。令 $\gamma$ 为给定两源 $a,b$ 的原电流按固定边序选出的骨架。沿 $\gamma$ 依次首达两个确定截面 $U,V$，要求首达 $U$ 后至首次命中 $V$ 的整段留在指定薄层 $S$，且两次落点属于指定的有限端口集 $U_0,V_0$。设此事件为 $F$。则

$$
G_\Gamma(a,b)\,\mathbb P^{ab}_\Gamma(F)
\le \sum_{u\in U_0\cap S,\ v\in V_0\cap S}
 G_\Gamma(a,u)\,G_S(u,v)\,G_\Gamma(v,b).
\tag{4}
$$

在两次首达处切断，末段在已检查边删除后的剩图求和，至多为 $G_\Gamma(v,b)$。中段用骨架单调性收紧到当时剩图与 $S$ 的交集，再求和并以 GKS 放宽到 $G_S(u,v)$。首段求和至多 $G_\Gamma(a,u)$。首达保证每一段在其端点第一次停下。[Duminil-Copin–Tassion，骨架 P1–P3](https://arxiv.org/html/1502.03050v3#S2.SS3) · [Aizenman–Duminil-Copin，式 (4.21)](https://arxiv.org/pdf/1912.07973)

指定两截面相隔 $dR$，两端口落在一枚 $O(R)$ 大盒内，还可对所有可能层位求并。端口、层位、磁化端点数只引入 $R$ 的固定次幂。实际 SQ 两点质量用原 $b_R^2 C_{ab}\ge c$ 支付，所以厚度至多 $\epsilon\log(2+R)$ 的这类首达中段，在原磁腿端点律下仍只有 $C e^{-c_d\sqrt R}$ 的概率。此结论只测给定边序的真实骨架。三维 FK 在层内的边际有来自外域的随机边界划分，自由薄层的 FK 上界并不控制该边际。

## 原 FK 中横向长路的法向步数

在完整临界 FK 图中也有一个对所有路径成立的估计。取任一坐标面，记 $E_n(u)$ 为从 $u$ 可以走一条物理开路，其面内净位移至少为 $n$，同时面外步数至多 $\delta n$。存在 $\delta,c,C>0$，使任意原有限盒、任意外部边界划分及全格自由态均有 $\phi(E_n(u))\le Ce^{-cn}$。步数计数允许来回穿过同两层。

确实，三维单键条件开率至多 $p=1-e^{-2\beta_c}$。Fröhlich–Simon–Spencer 的三维临界耦合上界小于 $1/3$，故 $p<1/2$。整个 FK 键图受独立 Bernoulli$(p)$ 支配。设 $\tau(v)$ 为独立二维方格在 $p$ 的二点连通率，平面临界值为 $1/2$ 且亚临界指数衰减。可固定 $\lambda>0$ 使 $B=\sum_{v\in\mathbb Z^2}e^{\lambda|v|_\infty}\tau(v)<\infty$。[Fröhlich–Simon–Spencer，定理 3.1 与 Watson 积分值](https://math.caltech.edu/SimonPapers/65.pdf) · [Kesten，平面独立键的临界值](https://sites.math.northwestern.edu/~auffing/papers/K12.pdf) · [Duminil-Copin–Tassion，定理 1.1](https://arxiv.org/abs/1502.03050)

取简单见证路。在恰有 $k$ 枚法向键时，剩余部分是 $k+1$ 段边不交的层内连接。固定其面内位移与法向步符号后，BK 给概率上界 $p^k\prod_{j=0}^k\tau(v_j)$，即使不同段处于同一层也成立。对全部取值求和，并用 $\sum_j|v_j|_\infty\ge n$，得 $e^{-\lambda n}B\sum_{k\le\delta n}(2pB)^k$。固定足够小的 $\delta$ 即得指数界。[van den Berg–Kesten，不交发生不等式](https://doi.org/10.1017/S0021900200029326)

给定磁端点 $a,b$ 的一份原整数电流，其全部正占据开路受条件于 $a\leftrightarrow b$ 的 FK 支撑上盖。因此 $G_\Gamma(a,b)\mathbb P_\Gamma^{ab}(E_n(u))\le Ce^{-cn}$。在 $O(R)$ 盒内对所有起点作并、按 (5) 的真实磁端点混合后，任一面内位移超过 $dR$ 的开路，都须用至少 $\delta dR$ 枚法向键，例外概率至多 $Ce^{-c_dR}$。这也覆盖了骨架以外的单色开路。步数多仍允许高度反复折返，故此估计与 (4) 的高度限制提供不同信息。[Panis，命题 2.6 的带源支撑比较](https://arxiv.org/html/2406.15243v2#S2.SS2)

## 固定宽高比的真实 FK 双横穿

取 $0<w<1/4$。在宏观坐标用两个走廊 $T_x=[-2,2]\times[-w,w]^2$ 及 $T_y$（交换 $x,y$），格点上放大 $R$ 并取整。在 $(\pm1,0,0),(0,\pm1,0)$ 各放一枚相同的、支撑半径小于 $w/4$ 的正光滑球源，记为 $W,E,S,N$。$\Gamma$ 是同时容纳两走廊的原自由大盒。原方差归一化沿同一批 SQ 尺度有

$$
 c_w\le b_R^2 C^{T_x}_{WE}
 \le b_R^2 C^\Gamma_{WE}\le C_w,\qquad
 c_w\le b_R^2 C^{T_y}_{SN}
 \le b_R^2 C^\Gamma_{SN}\le C_w .
\tag{5}
$$

下界沿走廊轴对等形的小切片逐次反射。在两端及管壁都留固定比例的余量，先以固定大 $J$ 把片间距除以 $2^J$。基步在小自由立方内由 SQ 内尺度二点增长超过六面像误差支付。把管长逐次加倍，给定中片后两侧独立且镜像，端片协方差至少为前半段协方差的平方除以中片方差。各个 $b_R R$ 切片方差由 SQ 平面求和统一有界。对球心附近 $\gtrsim R^2$ 对满足整除约束的端片求和得 (5)。这是自由管磁腿证明取普通轴反射的情形。[自由管的基步、反射和整除条件](tetrahedron-leg.md) · [原 SQ 归一化](ordered-packet-supply.md)

记 $f_{i,R}(a)=f_i(a/R)$。对每一色在同一 $\Gamma$ 中按 $f_{i,R}(a)f_{j,R}(b)G_\Gamma(a,b)$ 取磁化端点，再按 $\phi_\Gamma^0(\,\cdot\mid a\leftrightarrow b)$ 取一份普通 FK。两色独立。令 $J_x$ 表示选中的 $W,E$ 端点以完全位于 $T_x$ 的 FK 路相连。则

$$
 \mathbb P(J_x)=
 \frac{\sum_{a,b} f_{W,R}(a)f_{E,R}(b)\,
                  \phi_\Gamma^0(a\stackrel{T_x}{\longleftrightarrow}b)}
      {C^\Gamma_{WE}}
 \ge \frac{C^{T_x}_{WE}}{C^\Gamma_{WE}}\ge c'_w .
\tag{6}
$$

对 $J_y$ 同理，故 $\mathbb P(J_x\cap J_y)\ge (c'_w)^2$。在两者同时发生时，两条走廊内见证路的水平投影在中央方形必有共同格点。最后取 $\Gamma\uparrow\mathbb Z^3$，(5)、(6) 仍成立。这里使用的是两个给定真实磁腿的 FK 条件律。[Panis，命题 2.6](https://arxiv.org/html/2406.15243v2#S2.SS2)

在一份无条件 FK 中也能量化两条横穿的磁质量。在各走廊只以走廊内的开边划分分量，令 $m_i(K)=b_R\sum_{z\in K}f_{i,R}(z)$，$X_x=\sum_K m_W(K)m_E(K)$，对 $y$ 类同。自由走廊有 $E X_x=b_R^2C^{T_x}_{WE}$。点态 $X_x^2\le(\sum m_W^2)(\sum m_E^2)$。Edwards–Sokal 公平赋号后的条件四矩至少为 $(\sum m_i^2)^2$，而无条件磁化四矩至多三倍方差平方。因此 $E X_x^2\le C_w$。Paley–Zygmund 分别给两个自由走廊中 $X_i\ge c''_w$ 的正概率。两个量都随其物理走廊内开边递增，先用域单调性再在一份 $\Gamma$ 上用 FKG，得二者同时至少为 $c''_w$ 的概率有尺度一致正下界。

## 投影交点在什么条件下交付原四点

固定 (6) 中一色的 FK 图及其两个端点。在 $J_i$ 上，令 $K_i$ 为该色走廊内包含两端点的开分量。给定 FK，原带源电流的奇边是开图上的均匀两源子图。确实，可由奇图 $\eta$ 出发，以 $\tanh\beta_c$ 独立补未开边。给定所得 FK 图，其每个合法奇图的权重相等。在此联合取样后，可仅按 $\eta$ 补回原整数电流，保持其正确边际。[带源 FK 耦合](https://arxiv.org/html/2406.15243v2#S2.SS2) · [奇边及完整正支持](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md)

在 $K_i$ 中取与补图有开边相接的端口集 $P$。若两个端口同邻一个补图开分量，就将它们等同，传递闭包给出划分 $\pi$。记 $r_i=|P|-|\pi|$，无端口时取零。外部奇边在各端口产生的源向量，在一个维数 $r_i$ 的二元空间上均匀。每个补分量能给其端口产生任何偶数子集，这是在其中沿路径配对所得。生成空间遂是 $\pi$ 的每一类中均有偶总数的向量。每个向量的提升数相同，因为它是有限仿射空间的线性投影，且 $K_i$ 连通，可在内部补全任一边界。零向量的概率恰为 $2^{-r_i}$。在零向量上，$K_i$ 内的原奇图已有一条从本色真实端点到另一端点的路。外部只在同一端口往返的分量在这个计数中费用为零。

计算端口前还可先在每色完整 FK 图中只留下出现在某条简单端点路上的边。这就是割点分块树上两端之间的一串块。每支被删除的侧块树只在一个割点接入，对该割点的外部总奇偶必为零。侧块树内部的偶图数与保留边的着色无关。因此保留串上的条件奇图仍为均匀两源子图，$J_i$ 仍给它一条走廊内的路。随后在这个较小图上计算 $K_i$ 和 $r_i$，下式同样成立。

给定两张 FK 图，在各自 $K_i$ 中取任意两条简单端点路 $\gamma_x,\gamma_y$。对其共同投影列 $u$，记 $d_\gamma(u)$ 为该列两路所访高度的最小差。取 $\theta=\tanh^2\beta_c$，定义

$$
 L(K_x,K_y)=\min_{\gamma_x,\gamma_y}
   \left[1-\prod_{u\in\operatorname{proj}\gamma_x\cap
                               \operatorname{proj}\gamma_y}
                   (1-\theta^{d_\gamma(u)})\right].
$$

所有竖直连接段均在同一物理盒内。给定两份奇图，已开边保留，双偶边独立以 $\theta$ 补为正占据。不同列的竖直连接段互不共边，任一段开放即接通两个标记分量。设 $\mathcal D_R=-\kappa_\Gamma(\Psi_R(f_W),\Psi_R(f_E),\Psi_R(f_S),\Psi_R(f_N))$。两电流交换式因此给

$$
 \mathcal D_R\ge
 2 b_R^4 C^\Gamma_{WE}C^\Gamma_{SN}\,
 E\!\left[\mathbf1_{J_x\cap J_y}\,2^{-r_x-r_y} L(K_x,K_y)\right].
 \tag{7}
$$

给定 FK 后两份奇图独立，两个零向量的费用才能相乘。给定奇图后补回整数电流时，可使用与 FK 辅助图独立的新随机数。若仅用投影的平面拓扑，(7) 中的 $L$ 至少为 $\theta^{2\lceil wR\rceil}$。若每对内部路径都有 $n$ 个不同共同列，在这些列的最小高度差不超过 $\ell$，则 $L\ge1-(1-\theta^\ell)^n$。因而，若在 (6) 的原端点 FK 记录上，$r_x+r_y$ 有界且 $n\theta^\ell$ 有正下界的事件有固定正概率，(5)、(7) 就把实际接通交给原四点。自由子图的 $-U_4$ 逐点由无限原态支配，之后按题面取矩收敛子列即可。[同域四点传给原场](embedded-cylinder-transfer.md)

目前 (6) 已支付同域的真实磁化端点与两条交错的 FK 横穿。(7) 中归还外部奇偶的秩和实际高度的联合费用仍无尺度一致下界。在自由层上简单缩小高度会触发 (1)、(4) 的原模型衰减。
