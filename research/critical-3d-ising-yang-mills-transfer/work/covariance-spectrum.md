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

## 全程慢变泡在同一真实半壳温度保留多少

以下考察 [平方泡的另一支](vacuum-bridge.md)：$B_r=\sum_{Q_r}G_c^2$ 在全部半径慢变，$c=\beta_c$。此支有 $p_*=3/2$、$H_r^2/B_r\to0$、$B_r/\log r\to\infty$、$\limsup H_r=\infty$，其中 $U_r=\chi_r(c)$、$H_r=U_r/r^{3/2}$。写 $\Delta_r(\beta)=\chi_{2r}(\beta)-\chi_r(\beta)$，令 $\beta_r^\tau$ 为 $\Delta_r(\beta)=\tau\Delta_r(c)$ 的最小逆温，$0<\tau<1$ 固定。每个大振幅新高前的真增长步 $R$，均可在附近选出另一个二幂 $s$，满足

$$
 \begin{gathered}
    R/[2(1+B_R)^2]\le s\le R,\qquad
    \log H_s\ge (1-o(1))\log H_R,\qquad
    \Delta_s(c)\ge\gamma U_s ,\\
    \beta_*=\beta_s^\tau\ge\beta_R^\tau,\qquad
    B_s(\beta_*)\ge c_{\tau,\gamma} B_s,\qquad
    B_R(\beta_*)\ge c_{\tau,\gamma} B_R .                            \tag{7}
 \end{gathered}
$$

这里可取严格半壳 $\tau=1/2$，以及一个充分小但固定的 $\gamma>0$。$\beta_*$ 在所选 $s$ 有固定的临界壳损失，在原 $R$ 仍保留至少 $\tau\Delta_R(c)$。给定任意精度 $\eta>0$，还可先选固定 $\gamma$ 小、$\tau<1$ 近于一，使 (7) 两个泡比例的下极限都至少 $1-\eta$；此时壳损失 $(1-\tau)\Delta_s(c)$ 仍有固定正余量。[高 $H$ 区段与新高前的增长步](wired-crossing-mass.md) · [半壳温度的存在、刚性与长度下盖 (9)–(9a)](arm-scale-return.md)

为给后面的热钟比较准备同一组尺度，可把外步选得更强。取 $H_{2^{n_i}}\to\infty$ 的原前缀最大点及 $\epsilon_i\downarrow0$，在 $j\ge0$ 极大化 $H_{2^j}2^{-\epsilon_i|j-n_i|}$，记最大点 $j_i$。$\log H_{2^j}=o(j)$ 保证最大值取到。令 $R=2^{j_i-1}$，则 $H_R\to\infty$，$U_{2R}/U_R\ge2^{3/2-\epsilon_i}$，并且

$$
      \frac{U_{\lfloor aR\rfloor}}{U_R}
         \le C\max(a^{3/2-\epsilon_i},a^{3/2+\epsilon_i})
                          \qquad(aR\ge1).                            \tag{8}
$$

常数独立于 $i,a$：逐层用极大性，定标从 $2R$ 移到 $R$ 仅付一次统一倍径常数。这个 $R$ 是双侧选择所得的高振幅增长步，未声称它自身刷新所有早先的 $H$。只证明 (7) 时，通常的新高前一步已足够，其对过去的同一幂上盖由前缀最大性给出。

取二幂 $a_0$ 为 $R/(1+B_R)^2$ 的向下取整。慢变给 $a_0=R^{1-o(1)}$ 且 $\log B_{a_0}=(1-o(1))\log B_R$，后式在两半径之间逐个累加 $\log(B_{2r}/B_r)=o(1)$ 即可。$v=\chi(\beta_R^\tau)\gtrsim_\tau U_R$ 由外壳磁量；真实同尺度温度上盖于是给 $(c-\beta_R^\tau)U_R\le C_\tau B_R$。内向磁上盖使 $(c-\beta_R^\tau)U_{2a_0}\to0$。故 $B_{a_0}(\beta_R^\tau)=(1-o(1))B_{a_0}$，且每个 $r\le a_0$ 的真增长壳，在该温度的损失为 $o(U_r)$（统一于趋无穷的 $r$，有界 $r$ 用局部连续性）。[同尺度热上盖 (4) 及小温差稳定 (6)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

设 $L_R=\min\{H_R/2,\sqrt{B_{a_0}}/\log(2+B_R)\}$。在 $a_0\le r\le R$、$H_r\ge L_R$ 且 $\Delta_r(c)\ge\gamma U_r$ 的二幂步中，取使 $\beta_r^\tau$ **最大**的 $s$，该集合包含 $R$。于是这些合资格壳在同一个 $\beta_*$ 全都保有 $\tau$ 份额，$r<a_0$ 的合资格壳由上一段支付。这里没有剔除密度零的温度例外。$H_s\ge L_R\to\infty$，且 $H_R^2\le C B_R$、$\log B_{a_0}\sim\log B_R$ 给 (7) 的振幅下盖。

为付不合资格的步，记 $A_r(\beta)=B_{2r}(\beta)-B_r(\beta)$。MMS 在该壳给 $G_c\le C U_r/r^3$，故 $A_r(c)\le C H_r^2\Delta_r(c)/U_r$。对任意 $T$ 有 $\sum_{2^j\le T}H_{2^j}^2\le C B_{2T}$：将 $U_{2^j}$ 按内二幂壳拆开，每项质量用壳体积平方根乘壳泡平方根上盖，再对可和权 $2^{-3k/2}$ 用离散 Young 不等式。在 $[a_0,T]$、$a_0\le T\le R$，低 $H$ 壳的总泡至多 $C L_R^2\log(2+B_R)=o(B_{a_0})$。弱增长壳的总泡至多 $C\gamma B_{2T}$。其余壳在 $\beta_*$ 由逐壳 Cauchy–Schwarz 有 $A_r(\beta_*)\ge c\tau^2\gamma^2 H_r^2\ge c'\tau^2\gamma^2 A_r(c)$。合并内芯与各壳，取固定小 $\gamma$ 即得 (7)，并适用于 $[a_0,R]$ 中每个二幂 $T$ 的泡。为得近一的版本，用

$$
 A_r(c)-A_r(\beta_*)\le C(U_r/r^3)[\Delta_r(c)-\Delta_r(\beta_*)]
                                \le C(1-\tau)H_r^2
$$

支付每个合资格壳。于是整个损失比例至多 $C(\gamma+1-\tau)+o(1)$。

这些结论在 $[\beta_s^\tau,\beta_s^{\tau_1}]$、$\tau<\tau_1<1$ 的全段仍然成立，来自真实铁磁单调性；此段在 $s$ 壳实际建立 $(\tau_1-\tau)\Delta_s(c)\ge c_{\gamma,\tau,\tau_1} U_s$ 的磁质量。对 $T=s,R$ 任一尺度及固定 $b,D>0$，同段有 $[B_{\lfloor DT\rfloor}(\beta)-B_{\lfloor bT\rfloor}(\beta)]/B_T(\beta)\to0$（$D>b$），因分子受临界慢变壳上盖，分母由 (7) 支付。又 $\chi_T(\beta)^2/[T^3 B_T(\beta)]\to0$。所以两原副本逐站乘积在该段按**同温泡**规范的协方差趋向单位白噪声。这也满足双副本定量 Wick 及磁化解耦证明的逐尺度输入：其第二节仅用零场翻号、Wick 上盖、GKS、两点正定性和同温滑动红外界，均统一适用于这些趋临界的齐次亚临界温度。于是其固定阶矩结论可逐列传入整个有响应的实温段。若 $R/s\to\infty$，由 (8) 及外壳保留还得 $\xi_\beta/s\gtrsim R/s$、$\chi(\beta)/U_s\gtrsim (R/s)^{3/2-\epsilon_i}$；即便这些比值很大，内壳在段首仍缺固定份额。[定量 Wick 的输入与环图界 (QW6)–(QW9)](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/replica-quantitative-wick.md) · [已证的临界密度一结论](../../critical-3d-ising-lorentzian/work/marginal-bubble-response.md)

## 同一个热端的分离偏置与普通磁端重尾

取上述双侧高峰的外半径 $R$，$w_0=\chi(\beta_*)$。也可直接取原始的 $w_0=\chi(\beta_R^\tau)$。以下只使用起始温度在 $R$ 的壳质量至少为 $\tau\Delta_R(c)$ 和原临界的 (8)。真实普通磁端 $X$ 按 $G_{\beta(w_0)}(x)/w_0$ 抽取。存在以下择一：

* 沿一列 $R$，在某个固定倍率段 $w\in[w_0,Mw_0]$ 上，有一个固定 $0<t\le1$ 和 $\kappa>0$，使至少 $\kappa w_0$ 的实际历时满足
  $$
      \mathbb E_w\cos(tZ_3/R)-\mathbb E_w[\cos(tZ_3/R)\mid S]
                                                    \ge\kappa .       \tag{9}
  $$
  $Z$ 是两条真实自由磁腿及一枚均匀有向最近邻步相加的外端位移，$S$ 为两份有源电流的相邻根分离。
* 若上述固定偏置在任何进一步子列都没有，则在同一起始温度，对所有固定 $T\ge2$ 必有
  $$
   \liminf_R\mathbb E_{w_0}
          \min\left\{\left|\frac{X_3}{R}\right|^{3/2},T^{3/2}\right\}
                                     \ge c_1\log T .                  \tag{10}
  $$

特别，若一列上普通磁端的 $\mathbb E|X/R|^{3/2}$ 有界，必在进一步子列上得到 (9)，且 $w_0\asymp U_R$。这比先要求指数关联长度至多为 $C R$ 更弱。取 $w_0=\chi(\beta_*)$ 时，(7) 的泡保留和外壳供应贯穿该更冷钟段；$s$ 的固定精确壳损失指段首，不必假定 (9) 的整个时段仍保留该损失。

为证，置 $g_w(t)=\widehat G_{\beta(w)}((t/R)e_3)$、$h_w=g_w(t)/w$、$\phi=(2+\cos(t/R))/3$。由轴向结构因子与盒磁质量的两侧比较、同温 GKS 和 (8)，每个固定 $0<t\le1$、所有 $w\ge w_0$ 有

$$
    c_2 U_R\le g_w(t)\le C U_R\,t^{-3/2-\epsilon_i}.
$$

常数不依赖 $t$。这来自先在真实正动量上用转移与高斯平均作比较，再用实空间 $\chi_{R/t}(\beta)\le U_{R/t}$；没有逐动量假定热单调。下界因 $\chi_{2R}(\beta)\gtrsim U_R$ 及固定倍径比较，即使 $t=1$ 也成立。[三维轴向正比较 (11)](finite-cost-clock.md)

令 $b_w=\mathbb E_w[\cos(tZ_3/R)\mid S]-\phi h_w^2$，其中 $\phi h_w^2$ 就是未筛选的余弦均值。真实热换源恒等式为

$$
 \frac1{g_{Mw_0}(t)}-\frac1{g_{w_0}(t)}
          +\frac{\phi}{w_0}(1-1/M)
           =-\int_{w_0}^{Mw_0}\frac{b_w}{g_w(t)^2}\,dw .             \tag{11}
$$

先看 $w_0/U_R$ 有界于某个常数的子列。若 (9) 不出现，对每个固定 $t,M$，$\int_{w_0}^{Mw_0}(-b_w)_+dw=o(w_0)$，因 $|b_w|\le2$。由 $g_w(t)\gtrsim U_R$，(11) 右侧乘 $w_0$ 的上极限至多零。因此

$$
   \frac{w_0}{g_{w_0}(t)}-1
     \ge \frac{w_0}{g_{Mw_0}(t)}-\big[1-\phi(1-1/M)\big]-o(1)
     \ge c_3(w_0/U_R)t^{3/2+\epsilon_i}-1/M-o(1).
$$

右端先对实际半径取下极限，后可任取大的固定 $M$。乘以 $h_{w_0}\ge c_2 U_R/w_0$，并保留第一项中的 $w_0/U_R$，即得 $\liminf_R(1-h_{w_0})\ge c_4 t^{3/2}$，其中 $c_4$ 独立于该子列的比值上界。若改取 $w_0/U_R\to\infty$ 的子列，磁谱上盖直接给每个固定 $t$ 的 $h_{w_0}\to0$。因此在无 (9) 的全部半径上同一下盖成立。对 $t\in[1/T,1]$ 用 $t^{-5/2}dt$ 积分及 Fatou，再用

$$
 \int_{1/T}^1(1-\cos(tx))\,t^{-5/2}dt
                \le C\min\bigl(|x|^{3/2},T^{3/2}\bigr)
$$

即得 (10)。若 $3/2$ 阶距有界，以 Markov 在固定 $C R$ 内留一半终点，再用 $U_{C R}\lesssim_C U_R$ 得 $w_0\lesssim U_R$。当 $w_0/U_R\to\infty$ 时，每个固定 $C R$ 内的普通磁端概率都趋零，实际逃逸比 (10) 更强。[同温相邻根的热时钟与无筛选磁步 (1)–(3)](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

从 (9) 接向平滑步时，还可把指数长度的上盖放宽为一个普通位移紧性条件。设 $w_0\asymp U_R$，且在所用固定 $M$ 的末端，按 $G_{\beta(Mw_0)}/(Mw_0)$ 抽的 $X/R$ 紧。则较热段全部普通磁腿超出 $D R$ 的未归一质量至多为末端的尾质量 $o_D(U_R)$（先取尺度上极限，再送 $D\to\infty$）。在最近邻步的平滑版本中，给定固定平滑宽度 $\epsilon R$，局部部分仍由临界四宽槽在全高斯反设下的 $o(U_R^2)$ 支付。对远端两种跨配对的二点乘积用上述末端尾，一条远腿和另一条总磁腿合计至多 $o_D(U_R^2)$。这是原平滑步比较中使用 $\xi\le C R$ 的那一处。因全段 $g_w(t)\gtrsim U_R,\ w\asymp U_R$，可得其中的平滑条件余弦与普通读数之差为 $o_R(1)+O(\epsilon^2)$。若尾紧性失效，则在这个真实的有限倍率末端已有一份正的普通磁质量逃离每个固定 $R$ 盒。式 (9) 是分离条件下的实际偏置，传给原临界的四个固定宽磁源仍要比较同一份分离电流所造成的磁方差损失。[原平滑步的紧窗证明与两腿尾界 (8)–(10)](kinetic-remainder.md)

**用起始温度的磁量再选半径。** 可把 (9)–(10) 中探针和位移规范的 $R$ 同时改成

$$
        L=R\max\{1,w_0/U_R\}^{1/(3/2+\epsilon_i)} .                 \tag{12}
$$

同一 $\beta_*$ 和 $s$ 仍由 (7) 指定。现在按 $k=t/L$ 读取 $g_w(t)$。此版本在 $w_0/U_R$ 很大时也能给有限温度倍率上的正常数信号，所需的是普通磁端的 $\mathbb E|X/L|^{3/2}$ 沿子列有界。若这些实际偏置全都消失，则 (10) 中按 $L$ 归一的截断矩仍至少为 $c_1\log T$。

确实 (8)、(11) 所用的轴向盒比较和 $w_0\gtrsim U_R$ 给 $g_w(t)\le C w_0 t^{-3/2-\epsilon_i}$。对每个固定 $0<t\le1$，若起始的 $h_{w_0}\le1/2$，已得到 $1-h_{w_0}\ge t^{3/2}/2$。其余尺度 $g_{w_0}(t)\ge w_0/2$，轴向比较从上和从下各用一次，加上实空间 GKS，就对全部 $w\ge w_0$ 得 $g_w(t)\gtrsim w_0$。于是 (11) 的同一积分现在有统一的 $w_0$ 单位分母下盖。按同样次序先固定 $t,M$ 取原尺度极限，再送 $M\to\infty$，便推出在 (9) 缺席时 $\liminf(1-h_{w_0})\ge c t^{3/2}$，随后的截断矩积分与前面相同。

若 $\mathbb E|X/L|^{3/2}\le K$，还可在该温度的实际壳上定位这个尺度。由 (8) 与 (12)，对于所有固定 $a\in(0,1)$ 和充分大的 $R$，$\chi_{\lfloor aL\rfloor}(\beta_*)\le C a^{3/2-\epsilon_i}w_0$；$aL$ 落在 $R$ 的任一侧都适用。取小的固定 $a$，再以矩界取大的固定 $A$，两者间的环带中至少有 $w_0/2$ 普通磁质量。在其中有限个二幂壳里可选 $r'\asymp_K L$、$\Delta_{r'}(\beta_*)\ge c_K w_0$。在同一尺度 $U_{r'}\asymp_K w_0$（再用 $\chi_{2r'}\lesssim\chi_{r'}$）、$H_{r'}\gtrsim_K H_R\to\infty$。因此 (9) 的真热窗可在仍有正常数磁壳及高振幅的尺度上读出。这里并非将任意两列高幅度尺度配对：$s$ 由壳温度最大值确定，$L$ 由同一 $\beta_*$ 的 $w_0$ 确定，$r'$ 则从该温度的实际磁端抽样定位。

同温的轴向磁谱还能区分两个半径。设真实转移能量为 $E$、格质量 $m=[2(\cosh E-1)]^{1/2}$，$Y=(1+R^2m^2)^{-1}$。按格动能为 $1/R^2$ 的轴频率倾斜磁谱，记 $Y$ 的律为 $\pi_{R,\beta}$。对任取 $\beta_R^\tau\le\beta<c$，每个聚点 $\pi$ 都有

$$
        \pi([0,a])\le C a^{3/4},\qquad
        \pi([1-a,1])\le C a^{1/4}\qquad(0<a<1/2).                   \tag{13}
$$

事实上，$g_\beta$ 在此段的轴频率 $1/R$ 读数与 $U_R$ 可比。对于固定 $y>0$，格动能 $y/R^2$ 相对 $1/R^2$ 的谱比趋于 $\int[1+(y-1)Y]^{-1}\pi(dY)$；(8) 及轴盒比较使其至多为 $C y^{-3/4}$，常数独立于 $y$。依次代 $y=1/a,a$ 即得 (13)。故这份探针谱有固定质量在 $c/R\le m\le C/R$ 的有限带。另一方面在 $\beta_*$ 用零频即**总易感率**倾斜，格动能 $y/R^2$ 的读数除以 $w_0$ 等于 $\mathbb E_\chi[R^2m^2/(y+R^2m^2)]$。若 $w_0/U_R\to\infty$，对于任意固定 $K\ge1$，取 $y=(KR/L)^2$，用 (8) 在 $L/K\ge R$ 的一侧和 (12)，便有 $\limsup\Pr_\chi(m>K/L)\le C K^{-3/2}$。因此若 $L/R\to\infty$，同温的易感率与外壳频率的主要谱权确实分处两个量级；只盯住最轻的一枚极点会丢失支撑真实外壳的那一带。[亚临界正转移与两种磁谱规范](../../critical-3d-ising-free-tangent/work/massive-momentum-window.md)
