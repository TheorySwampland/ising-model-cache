# 有限磁场下整个外部自旋的 Fisher 信息

取有限自由铁磁 Ising 图 $V$，观测任意顶点集 $B$，在 $I=V\setminus B$ 中施加非负磁源。令 $H^0_{xy}(B)$ 为零场两份随机电流的加权质量：源分别为 $\{x\}\triangle\{y\}$、空集，并要求含 $x,y$ 的分支碰到 $B$，不除以二点函数。对 $x=y$ 保留顶点标记。对 $w\ge0$ 置 $Y=\sum w_x\sigma_x$，$H^0_w(B)=\sum w_xw_y H^0_{xy}(B)$，$w$ 支撑在 $I$。在每个非负、可不均匀的实背景 $F$ 上，
$$
 0\le \operatorname{Var}_F(E_F[Y\mid\sigma_B])\le H^0_w(B).          \tag{1}
$$
此界不含背景强度。尤其从零场沿 $tY$ 倾斜，实际 $B$ 边缘律 $\lambda_t$ 满足
$$
 E_0\left|\frac{E_0[e^{tY}\mid\sigma_B]}{E_0e^{tY}}-1\right|
       =2\|\lambda_t-\lambda_0\|_{\rm TV}\le |t|\sqrt{H^0_w(B)} .      \tag{2}
$$
负的 $t$ 由整体翻转。它允许 $E e^{tY}$ 随格点数指数增长，控制的是条件配分函数的相对误差。沿一般非负场路径也可积分相同的信息长度（有符号速度用绝对权，由条件均值的坐标关联性）。

## 删去一个电流分支

用归一化自旋计数测度定义配分函数 $Z_D(F)$。沿用[带符号场分支分解 (6) 及其条件方差余项](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md)，其中 $W_{xy}(C)\ge0$ 只含诱导图 $C$ 内使两份电流并集连通的权重，与实磁场无关。全图在 $F$ 下的截断二点为
$$
 C_{V,F}(x,y)=\sum_{C\ni x,y} W_{xy}(C)
          [Z_{V\setminus C}(F)/Z_V(F)]^2.                            \tag{3}
$$
给定 $\sigma_B=\eta$，余图的场为 $F|_I+h^\eta$，可变号，故必须使用所引的带符号恒等式。在条件截断二点的 (3) 中令 $R_C(\eta)=Z_{I\setminus C}(F+h^\eta)/Z_I(F+h^\eta)$。按真实 $F$ 边缘对 $\eta$ 求和，分母相消，$E_F R_C=Z_{V\setminus C}(F)/Z_V(F)$。Jensen 表明平均条件截断二点至少为 (3) 中 $C\cap B=\varnothing$ 的全部项之和。全协方差公式于是给两枚条件均值的协方差上盖为碰 $B$ 的项。对任何 $C$，沿 $sF,0\le s\le1$ 微分，$\log Z_{V\setminus C}(sF)-\log Z_V(sF)$ 非增，因为非负场下逐点磁化对自由图扩大非减（GKS），删去顶点自己的磁化项也非负。因此每一碰边项均不超过零场对应项，按 $w_x w_y$ 求和即得 (1)。外部观察集合任意，无须其边缘律可分解。由条件均值对边界递增和边缘 FKG，条件均值间的协方差非负。

$B$ 上 $\partial_t\log d\lambda_t=E_t(Y\mid B)-E_tY$，其在 $\lambda_t$ 下的二阶矩即 (1) 左侧。在 $\lambda_t$ 下用 Cauchy–Schwarz 估计一阶绝对矩，沿强度积分即得 (2)。在原无限自由态可先对有限观测用同一反射对称环面的穷尽，并用既有[六面零场碰撞界 (14)–(18)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/reflected-current-screen.md)；对立方外任一有限观测集，碰到它的电流必先碰一张面。固定格距和有限源时，局部倾斜与热力学极限可交换。用有限外部集穷尽和鞅收敛即得整个外部的 (2)。也可只看隔层，因为真正格点 Gibbs 核给定隔层后不再依赖更远自旋。

另有对确定自由图的推论。对 $C\subset I$，$Z_{V\setminus C}(F)/Z_V(F)\le Z_{I\setminus C}(F)/Z_I(F)$。把 $B$ 与 $I$ 之间的键从零插值到实际强度，分子和分母对数的导数分别为对应边自旋乘积均值（删去的边取零）。由非负场 GKS 及自由图单调性，分子的导数较小。于是对 $F\ge0$，$C_{V,F}(x,y)-C_{I,F}(x,y)\le H^0_{xy}(B)$，该差本身可有符号。沿 $tY$ 二次积分并用零场源均值为零，得
$$
 0\le \log E_V e^{tY}-\log E_I e^{tY}\le t^2 H^0_w(B)/2 .           \tag{4}
$$
左端用非负源及 GKS，负向用翻转。若已有非负背景，二次比较应先扣除两方在该背景处的一阶项。

## 联合精确磁化记录的幂次尺度带

取[多盒精确点](joint-point-crossover.md)或[线性无关变号 Schwartz 窗](signed-window-crossover.md)的六次稀薄记录。仍允许记录只在具有固定正概率的指定显微外部上出现。沿用其中 $r=\lfloor R/(kT^2)\rfloor\to\infty$、$L=R/r\to\infty$。对每个固定 $0<\gamma<1/12$，存在 $h_0,C>0$，使一切充分晚的原记录半径及全部 $1\le s\le L^\gamma$ 满足
$$
 \log E\exp\!\left(h_0 b_r\sum_{[0,\lfloor sr\rfloor)^3}\sigma_x\right)
       \le Cs^3 .                                                      \tag{5}
$$
因此在同一增长范围内，对于边长 $sr$ 的盒、或任一固定非零正光滑窗按该尺度放大（可将上限乘固定小常数），将磁化用自身标准差归一后，$(-1)^{j-1}\kappa_{2j}\ge c_j s^{1-j}$，$j\ge2$，$s$ 充分大。先前的[对数带宽证明](mesoscopic-pressure-band.md)靠绝对误差控制概率为 $e^{-C s^3}$ 的小胞偏差事件。此处在同一原格先作实场倾斜，由 (2) 取得其相对归一，再回到零场偏差事件。

具体设 (5) 在 $s=K$ 失效，$K$ 足够大。沿用所引证明中固定的推移密度 $a$ 和充分小的 $h_0$，将真实单盒实场截停在 $0<u\le h_0$ 使 $\Lambda(u)=32a h_0 K^3$。若 $K$ 盒距被观察的外部至少 $Br$ 个格步，$B\ge4K$，六面估计与滑动红外给 $H^0_w\le C K^6/B$，其中 $w=b_r1_{K\text{盒}}$。在 $u,-u,2u,-2u$ 应用 (2)，Markov 不等式使四个条件矩母函数与其原均值的比同时落在 $[1/2,2]$，失败概率至多 $C h_0 K^3/\sqrt B$。故仅取 $B=C_1 K^6$ 就能使失败概率小于任意事先给定的常数。给定此种环境，对 $e^{\pm uY}$ 作条件 Paley–Zygmund，用零场 GHS 的 $\Lambda(2u)\le4\Lambda(u)$，两侧超过 $16aK^3+1$ 的条件概率均至少为 $c e^{-64a h_0 K^3}$。

其后取内层大胞边长 $D=nK\asymp C_2B$。好小盒比例、未选磁化均值、胞内同号 FKG 及两侧中心化推移，均照上述多盒证明。实际小格立方边长取 $\lfloor Kr\rfloor$，大格立方取其整数倍。单个大胞允许推移幅度为 $[aD^3,C D^4]$，条件费用至多 $\epsilon D^3$。在原记录上已有 $b_R/b_r=\beta\asymp L^{-5/2}$，来自两端磁化率比达到固定比例的库仑增长。为明确增长尺度不影响最后的精确点校准，$K\le L^\gamma$ 使 $D=O(L^{6\gamma})=o(\sqrt L)$。坏胞总中心化标准差 $O(D)=o(\sqrt L)$；单次锐盒推移至多 $C\beta D^4=o(1)$。光滑源的胞内横向误差超过固定小常数乘 $aD^3$ 的条件概率至多 $C e^{-c L^2/D}=o(e^{-\epsilon D^3})$；向量推移的最终误差 $O(\beta D^5)=o(1)$。这些正是[变号窗的定向推移和保留区校准](mesoscopic-pressure-band.md)所需的各项误差。由此全部目标点的费用至多 $C_g\epsilon L^3+O(1)$，与记录矛盾。取各环境坏概率小于给定显微外部记录概率的固定小倍数，条件记录的同一反证亦成立。$K$ 在有界区间的情形用单窗方差及 GHS 吸收。最后用已知 $\operatorname{Var}Y_s\asymp s^5$ 与[正窗零点积估计](crossover-zero-window.md)将 (5) 换成逐阶缺口界。原临界模型是否产生这一类稀薄记录仍待判定。

## 精确高磁化与同均值磁场在远外部的等价

在有界原压力记录 $r^3P_{\rm lat}(b_r)\le K$ 上，取 $d$ 枚不交锐盒 $LQ_j$、$V=L^3$、$Y_j=X_r(1_{LQ_j})$；在这些盒中加常数正场 $h_j b_r$，$h$ 取正象限内固定紧集。$r,L$ 可按任意速度同时趋于无穷。$y$ 是原奇偶格上的精确磁化向量，在带场均值 $m_h$ 的 $C\sqrt V$ 距离内。观测一枚包含磁源的格立方外的所有自旋 $\mathcal E$，盒离各面至少 $Br$，为方便取立方半宽与 $Br$ 可比且 $B\ge C_0 L$。则
$$
 \begin{array}{ll}
 B/L^3\to\infty:&
 \chi^2(\operatorname{Law}_0(\mathcal E\mid Y=y)\Vert
                         \operatorname{Law}_h(\mathcal E))\to0,\\
 B/L^6\to\infty:&
 \|\operatorname{Law}_0(\mathcal E\mid Y=y)-
                         \operatorname{Law}_0(\mathcal E)\|_{\rm TV}\to0 .
 \end{array}                                                         \tag{6}
$$
给定此格点后原零场和带场的条件律精确相同。第一式中比较的整份外部带场律含所有实际场诱导的偏置。第二式是与原未施场的整份显微外部比较。两式允许在原零场具有 $e^{-cV}$ 级格点密度的真实正磁化点，并一致于上述固定自然宽度和源强紧集。

具体在 $h$ 态下对条件 Fourier 相位作分块。若 $\Phi_\eta(\xi)=E_h[e^{i\xi\cdot Y}\mid\mathcal E]$，单调耦合不同边界的内部核，给实部或虚部各自的条件均值振幅以 $\sum |\xi_j|E_h[Y_j\mid\mathcal E]$ 的有序增量为上盖。实际外部边缘关联，故与零场的有序包络证明一样，(1) 给
$$
 \|\Phi_\eta(\xi)-E_h\Phi_\eta(\xi)\|_2
        \le C|\xi|L^3/\sqrt B .
$$
这里用六面零场电流上盖，$L^6/B$ 对所有非负单位系数盒组合统一成立。因此对 $\xi=s/\sqrt V$，在 $B/L^3\to\infty$ 时每个有界频率球上该差一致趋零。

还要控制原格的整个对偶元胞。在频率最大的大盒内部用[有界场小胞原格反演](bounded-field-cell.md)的条件相位模乘积。再给定仅 $\mathcal E$ 后由条件 Jensen，$E_h|\Phi_\eta|$ 至多为该乘积的期望；因模至多一，$L^2$ 上盖取平方根即可。在 $|\xi|\le A$ 是 $C(e^{-cV|\xi|^2}+e^{-cL})$，更高至 $c/b_r$ 是 $Ce^{-cL |\xi|^{2/5}}$，格端是 $e^{-c(Lr)^3}$，均已调整常数。故缩放至 $s$ 后，所有相位模的 $L^2$ 范数在大频率球外的积分随球半径增大而一致消失（取 $L,r\to\infty$ 的上极限）。格端的元胞体积仅为 $O((\sqrt V/b_r)^d)$。格点反演及 Minkowski 给
$$
 \big\|\sup_y V^{d/2}|k_{h,\eta}(y)-k_h(y)|\big\|_2=o(1).
$$
$k$ 均为除以 $(2b_r)^d$ 的密度。[正实场的原格局部中心极限定理 (3)](mirror-sector-pressure.md)的证明逐字用于任意固定有限个盒，每个频率在最大分量盒内取小胞，最小协方差特征值由各盒的条件方差给出。因此上述中心范围 $k_h(y)\ge c V^{-d/2}$。Bayes 比 $k_{h,\eta}(y)/k_h(y)$ 对带场外部律的二阶误差趋零，得 (6) 第一式。最后按 $t\sum h_jY_j$ 积分 (1) 从 $t=0$ 至一，带场与零场外部的总变差为 $O(L^3/\sqrt B)$，三角不等式即得第二式。两个原起点各自满足同样条件时，都可用其自身同均值的均匀盒场替代精确磁化约束来比较远处读数。
