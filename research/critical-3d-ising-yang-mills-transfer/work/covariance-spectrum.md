# 临界增长门槛的库仑占比与亚临界磁谱

三维最近邻、零场、精确临界无限自由态的轴向指数记为 $p_*=\liminf_{r\to\infty}[-\log G(re_1)]/\log r$，立方易感率记为 $u_R=\sum_{Q_R}G$。下文分别使用仓内两个条件定理。第一个在 $p_*<6/5$ 时推出非高斯子列，允许轴向增长率振荡。第二个要求存在一个固定二幂 $K>1$ 使 $\liminf_R u_{KR}/u_R>K^{3/2}$，这是一项对全尾的要求。下述推论沿用原稿的证明状态。[严格记录的体积界](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md) · [固定倍率判据](../../critical-3d-ising-lorentzian/work/stieltjes-four-leg-growth.md)

## 在 $6/5$ 等号处计算库仑尺度的占比

设全部原场切向为高斯，且 $p_*=6/5$。存在二幂截止 $2^{N_i}$，其 $\log_2u_{2^{N_i}}/N_i\to9/5$。在这些截止前对每个二幂尺度等权抽样，所得原协方差的一个经验极限给归一库仑协方差至少 $3/5$ 的概率。在任何固定容差及固定宽度的前后倍率窗中，同时接近库仑**整个协方差**的中心所占比例的下极限亦至少 $3/5$。同时，经验极限中有一份质量 $2/5$ 的正测度，其平均易感率增长指数为 $3/2$。后一份可以与库仑点有重叠。这是全高斯反设在门槛处额外负担的条件。

沿用边长 $2^j$ 的立方平均自旋方差 $h_j$ 及其自身方差归一的负四点 $d_j$。写

$$
 x_j=\tfrac32j+\log_2 h_j,\qquad y_j=\log_2 d_j,\qquad
 z_j=2x_j-y_j,\qquad \alpha=\limsup x_j/j=\tfrac32-p_* .
$$

在 $0<\delta<\alpha$ 时，以 $x_j-\delta j$ 的前缀最大点为记录。取达到 $x_N/N\to\alpha$ 的记录截止，随原协方差及 $(\Delta x,\Delta y)$ 一起取尺度轨道的经验极限。其平稳测度分成 $\lambda_\delta,\rho_\delta$，分别为在对应遍历分量内记录密度正和为零的部分，后者质量记 $b_\delta$。下列式子保留了短、长相邻记录间距的原有分拆：

$$
 \int\Delta x\,d\rho_\delta=\delta b_\delta,\qquad
 \int\Delta z\,d\lambda_\delta\le0,\qquad
 \int\Delta z\,d\rho_\delta\le(3/2+\delta)b_\delta,\qquad
 \int\Delta z\,d(\lambda_\delta+\rho_\delta)\ge2\alpha .
 \tag{1}
$$

第一式用每个相邻记录 $t<s$ 的 $\delta(s-t)\le x_s-x_t\le\delta(s-t)+O(1)$。在长度超过 $m$ 的长段上，每个固定加项对总历时的费用是 $O(1/m)$。第二式是在能返记录的分量上使用同一记录的正四腿体积界。第三式使用从真实记录的起点直到下一记录的原四槽比较。最后一式来自实际 $y_N$ 的一致上界。这里先沿完整记录前缀取极限，再送 $m\to\infty$。[记录间距、平稳分量和真实四点漂移，式 (2)–(5a)](../../critical-3d-ising-lorentzian/work/strict-record-gap-drift.md)

由原磁切核的正质量表示，任一极限上的 $e=\tfrac12-\Delta x$ 非负。对 $\delta\downarrow0$ 抽取联合弱极限 $\lambda,\rho$，记 $b=\|\rho\|$。增量是有界连续坐标，(1) 给

$$
 \frac{4\alpha}{3}\le b\le1-2\alpha,\qquad
 \int e\,d\lambda=\tfrac12(1-b)-\alpha,\qquad
 \int\Delta x\,d\rho=0 .                                               \tag{2}
$$

第二个不等式来自中项非负。以归一协方差轨道为一项紧坐标，按 $\delta$ 及记录截止作对角选择，$\lambda+\rho$ 确由一列达到 $\alpha$ 的真实前缀产生。格块方差 $h_j\asymp u_{2^j}/2^{3j}$，长时间平均时这两个定义的差只给有界端点项。在任一平稳分量，平均易感率指数即 $3/2+\mathbb E\Delta x$。

在端点 $\alpha=3/10$，(2) 迫使 $b=2/5$ 且 $e=0$ 在 $\lambda$ 上几乎处处成立。为辨认等号，取立方块重叠权 $w(z)=\prod_{\ell=1}^3(1-|z_\ell|)_+$。三维磁切核是接触项和正 Yukawa 混合。在块平均方差的积分中，接触项翻倍后的相对权为 $1/8$，而空间部分的翻倍前后分别以 $w(z)$ 积分 $H(|z|)$、$H(2|z|)$。每枚质量 $m\ge0$ 的核 $e^{-mr}/r$ 满足 $H(2r)\le H(r)/2$，正质量时处处严格。故 $e=0$（即块方差比等于 $1/2$）同时排除接触项及全部 $m>0$，留下唯一归一库仑点。该点在倍率流下固定，故任意包含给定有限组前后尺度库仑窗的开邻域所获质量至少 $3/5$。在全高斯反设下，场在此点的律由协方差唯一确定。另外，(1) 在两份测度上也同时取满，$\lambda,\rho$ 条件下的平均 $\Delta y$ 分别是 $1,-3/2$。它们记录的是四点**比值**的增长与下降，可以同 $d_j\to0$ 并存。[正质量谱与库仑等号](../../critical-3d-ising-lorentzian/work/coulomb-scale-selection.md)

门槛上方有可量化的余量。对 $6/5\le p_*<3/2$、$0<\eta<1/2$，令 $e_j=\tfrac12-(x_{j+1}-x_j)$。上述真实前缀上有

$$
 \liminf_i\frac{\#\{0\le j<N_i:e_j<\eta\}}{N_i}
 \ \ge\ \max\left\{0,\
 1-\frac{4\alpha}{3}-\frac{\,1/2-5\alpha/3\,}{\eta}\right\}.       \tag{3}
$$

确实，$\lambda(e<\eta)\ge1-b-[\tfrac12(1-b)-\alpha]/\eta$。右端随 $b$ 递增，代入 (2) 的下界即可。原格的严格不等号给开集，可直接用弱收敛的下极限。在 $6/5$ 如能对某个固定 $\eta$ 把这些接近库仑的原方差翻倍步的占比，在**每列达到 $9/5$ 的前缀上**上盖到严格小于 $3/5$，就排除全高斯。对于接近 $6/5$ 的指数可用 (3) 的相应下界。只控制某个任意截止没有这个结论。原有伸缩红外衰减 $u_R/R^2\to0$ 控制从格距起的绝对振幅，仍允许在这些前缀中反复出现近平坦的归一库仑窗。[真实伸缩红外上盖](../../critical-3d-ising-lorentzian/work/stretched-infrared-bound.md)

## 在真实亚临界温度保留两点谱的展宽

沿用三动量择一。若固定倍率条件失败，原稿给出一列 $R=2^j$ 和临界切核 $F(|p|^2)$。取 $P=1/F$，有

$$
 \frac{5P(1)-P(4)-4P(1/4)}{P(1)}\ge d_*:=5-3\sqrt2 .
 \tag{4}
$$

在 $p_*\ge6/5$ 的剩余分支，固定 $T<\infty$。对同一列 $R$，任取真实温度 $\beta_R\in[\beta_c-T/u_R,\beta_c]$，其以 $u_R$ 归一的协方差在位置空间有同一切核，傅里叶密度也在正八分体内局部一致趋于同一 $F$。确实，真实热窗定理给每个固定 $A$ 上 $\sum_{Q_{AR}}(G_c-G_{\beta_R})=o(u_R)$，远壳用 $0\le G_{\beta_R}\le G_c$ 和临界协方差归一测度的一致多项式增长上盖。它们作为缓增分布因而趋同。分别沿三轴的正转移表示使傅里叶密度在正八分体内逐坐标非增，用点的上下两个小立方的平滑平均夹住点值，再用连续极限的紧集一致连续性。这一论证对段内任取的温度列都成立。[三动量择一及傅里叶点值](../../critical-3d-ising-free-tangent/work/three-momentum.md) · [真实热窗的局部质量界 (1)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

固定横向放缩动量 $u=(1/4,1/4)$，置 $a=1/8,b_0=7/8,c=31/8$。在 $\beta_R$ 的该横向纤维，以 $x=e^{-E}$ 表时间转移谱变量，$d\mu(x)$ 为原单自旋磁谱。法向频率 $\theta_R(s)=2\arcsin(\sqrt{s}/(2R))$ 给核 $K_s(x)=(1-x^2)/[(1-x)^2+x s/R^2]$。用 $K_{b_0}d\mu/\int K_{b_0}d\mu$ 作正概率，读取

$$
       X_R=\frac1{b_0+2R^2(\cosh E-1)}\in[0,8/7].
$$

在亚临界点可直接用绝对收敛的三维傅里叶密度识别纤维，沿临界端点可取距 $u/R$ 为 $o(1/R)$ 的普通纤维。对上述每一种选温和纤维有

$$
                  \liminf_R\operatorname{Var}X_R
                    \ge v_*:=\frac{4(5-3\sqrt2)}{27\sqrt2}
                    >0.07933 .                                      \tag{5}
$$

证明使用原格转移谱的全部正实参数。对每个固定 $s>0$，$\mathbb E[1+(s-b_0)X_R]^{-1}\to F(s+1/8)/F(1)$，由核的逐点比值与上一段成立。右侧是把 $F$ 的 Stieltjes 表示按 $s+1/8=1$ 处的磁权倾斜、再令 $X=1/(1+t)$ 得到的同一变换，常数接触项对应 $X=0$。上述变换在 $b_0$ 的邻域唯一决定紧区间概率律的全部矩。因此所有极限均支持于 $[0,1]$，两个矩也收敛。这一步利用旋转切核去除了原 $[0,8/7]$ 上界中多计的低能区域。[原格滤波及三个法向频率](../../critical-3d-ising-free-tangent/work/plane-resolvent.md)

在极限谱概率的 $L^2$ 空间，记 $Q$ 为投到常数函数 $\mathbf1$ 的正交补的投影，$B=QXQ|_{\mathbf1^\perp}$、$w=QX\mathbf1$、$v=\|w\|^2=\operatorname{Var}X$。对 $I+tX$ 按常数及其补空间作 Schur 补，$\{\mathbb E(1+tX)^{-1}\}^{-1}=1+t\mathbb EX-t^2\langle w,(I+tB)^{-1}w\rangle$。将 $t=3,-3/4$ 两项按 $1,4$ 加和消去一次项，(4) 的左端成为

$$
 D=\frac{45}{4}\left\langle w,
     [I+\tfrac94(B-B^2)]^{-1} w\right\rangle
     \ \le\ \frac{45}{4}\frac{v}{1+9v/4}.
$$

不等式来自 $Q(X-X^2)Q=B-B^2-ww^*\ge0$，正算子取逆时反向；对秩一算子直接计算右侧即可。用 $D\ge d_*$ 解出 $v\ge4d_*/(45-9d_*)$ 即 (5)。对于仅给 (4) 的 Stieltjes 数据，这个常数精确：取概率 $\lambda$ 在 $X=1$，余质量在 $X=0$，即 $F(s)=1-\lambda+\lambda/s$。此时 $X^2=X$，上式等号成立，选 $\lambda(1-\lambda)=v_*$ 即可。

原稿只用格点滤波的先验支撑给临界点的 $0.0425$。现在的一项充分输入是对某固定 $T$，在**每个**充分大的二幂 $R$ 自选一个严格亚临界温度 $0<(\beta_c-\beta_R)u_R\le T$，证明该真实纤维滤波方差的上极限严格小于 $v_*$。这样先排除固定倍率失败的分支，再用固定倍率定理推出所求原场子列。读数也容许随温度与尺度漂移的单极点。真实面接缝只在有双侧增长的特定记录上给协方差稳定，且破坏法向平移不变；上述证明用整格改温，未假定曲率锚同时为接缝记录。[真实面窗的记录条件](../../critical-3d-ising-free-tangent/work/physical-plane-coupling-window.md)

## 在连续倍率上同时指定均值与方差

允许 $R$ 遍历全体整数半径时，可以把 (5) 的门槛进一步提高到 $3/32$ 并指定谱的均值。更一般地，若固定倍率条件失败，对任意

$$
        \frac34\le \theta\le \frac{3-p_*}{2}
$$

均有一列原半径 $R\to\infty$ 和相应临界切向，使上节的同一真实磁谱滤波在每个固定 $T$ 的整个热窗 $0\le(\beta_c-\beta_R)u_R\le T$ 满足

$$
        \mathbb EX_R\longrightarrow\theta,\qquad
        \liminf_R\operatorname{Var}X_R\ge\frac{\theta(1-\theta)}2 .
        \tag{6}
$$

另外可选一列半径，在同样的均值下得到 $\limsup_R\operatorname{Var}X_R\le\theta(1-\theta)/2$。这两条子列可以不同。在 $\theta=3/4$ 的情形，$F(s)=s^{-3/4}$ 给等号，因而单凭倍率穿越与正质量谱，(6) 的 $3/32$ 是精确门槛；这个标量切核未被识别为原 Ising 切核。

固定整数 $m$，置 $L=2^{1/m}$。在格点傅里叶连续变量取 $g_n=\widehat G(v/L^n)$，$v=(1,1,1)/\sqrt3$。无论是否落在整数半径都有 $g_n\asymp u_{\lfloor L^n\rfloor}$，证法与旧三动量的任意原尺度紧性相同。$\limsup_n n^{-1}\log_L g_n=3-p_*$，故相邻比 $A_n=g_n/g_{n-1}$ 满足 $\limsup A_n\ge L^{3-p_*}$。若 $\liminf A_n>L^{3/2}$，在充分长的固定 $m$ 的整数倍个步长上相乘，比较任一 $R$ 上下的 $L^n$，即可吸收上述可比常数，得到固定二幂 $K$ 的全尾增长，矛盾。因此 $\liminf A_n\le L^{3/2}$。对 $a=L^{2\theta}$ 及任意 $\epsilon>0$，有任意晚的 $n$ 满足 $A_n\le a+\epsilon$ 且 $A_{n+1}\ge a-\epsilon$，也有反向穿越。否则从一次低值或高值起相邻递推会违背上、下极限。先在固定 $m$ 时让 $\epsilon\downarrow0$，于 $L^n$ 提取实际切向；取整对放缩动量的影响为 $o(1)$。

令 $h=2\log L$、$\Phi_m(t)=\log[F_m(e^t)/F_m(1)]$，正向穿越给

$$
       \Phi_m(h)\ge-\theta h,\qquad \Phi_m(-h)\ge\theta h .
$$

所以 $\Phi_m'(0)=-\theta+O(h)$ 且 $\Phi_m''(0)\ge-O(h)$。确实正 Stieltjes 表示使 $F_m(s)/F_m(1)$ 成为 $[1+(s-1)X]^{-1}$ 在 $0\le X\le1$ 上的概率平均，因此 $\Phi_m$ 到三阶的导数在 $|t|\le1/4$ 一致有界；两侧的泰勒式分别控制一阶导数，求和控制二阶导数。取 $m\to\infty$ 的进一步切向极限。原协方差切向集紧且闭，故此核仍由一列实际整数 $R$ 上的原格归一协方差产生。也可让每个 $m$ 的原半径足够大，逐项逼近其切向再对角选取。对极限 $\Phi$，得 $-\Phi'(0)=\theta,\ \Phi''(0)\ge0$。反向穿越时后一个符号相反。

在 $s=1$ 的倾斜谱概率上，直接求导给

$$
      -\Phi'(0)=\mathbb EX,\qquad
      \Phi''(0)=2\operatorname{Var}X-(\mathbb EX)(1-\mathbb EX).
$$

热窗内任取一列真实温度都给这个 $F$ 及同一滤波概率，遂得 (6)。特别在 $\theta=3/4$，原模型只须在均值接近 $3/4$ 的滤波上取严格小的方差。精确地，若有固定 $T,\epsilon,\gamma>0$，使每个充分大整数半径能选一个段内真实温度满足 $|\mathbb EX_R-3/4|\ge\epsilon$ 或 $\operatorname{Var}X_R\le3/32-\gamma$，就与全高斯反设冲突。坚持用原二幂半径且固定观测动量时可用 (5)；(6) 的实尺度也可吸入二幂坐标中一倍频程内的观测频率。

式 (3) 从格块方差检验达到临界指数的前缀，式 (5)–(6) 容许在曲率尺度上从亚临界一侧检验正磁谱是否集中。尚缺原最近邻模型在这些读数之一上击穿相应门槛的上界。
