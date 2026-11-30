# 只在一个远窗反转竖键的格点随机量子化

在两份三维原最近邻临界自由态之间，只在两个相距固定比例 $R$ 的体窗 $A,B$ 添加同位竖键。在 $B$ 反转每条竖键的符号，$A$ 的漂移及其周围的格点作用项照旧。若原单层磁化的四阶缺口趋零，在一组真实临界尺度上，正竖键的平稳格点 Langevin 扩散必须在两窗之间保持 $\asymp d^{-1}$ 的重叠协方差，直至时间 $c\chi_R^2/(R^3d)$。反号扩散在所有时差上的同一读数都有常数上界。从其中任一平衡态切换另一个漂移，要在远处 $A$ 达到指定的平衡概率，两方向还有不同的时间下界。下文的四阶缺口 $d$ 由单层两窗探针确定。

## 两窗竖键与自由能

在题面探针 $\varphi>c>0$ 的开集中选两枚固定光滑非负小包，两包均非零，支撑在两个有正距离的开立方体内。把它们的和按原单层方差归一，写成 $Y=\sum_i a_i\sigma_i$，$d=3-EY^4$。$A,B$ 分别是两个包在格点上的正支撑。以下使用 $p_*<3/2$ 分支的严格二点记录，所需输入为 $h_R=\chi_R/R^3$，全支撑上 $F_i=(Ga)_i\asymp\sqrt{h_R}$，差集上 $G_{ij}\ge ch_R$，以及 $\sum_{|z|\le C R}G(z)^2\le C'R^3h_R^2$。给每个窗选定更小的正平台使这两枚包与原固定探针的方差可比。四点正核和逐点系数比较给 $d\le C_\varphi D_R$，其中 $D_R$ 是题面的缺口。固定 $R$ 时先在充分大的两张相同自由盒取单层二点、归一化及所有动力估计，再耗尽外盒。固定支撑上的参数与静态矩收敛，记录常数只须固定倍数的余量。[严格二点记录](response-intersection.md) · [竖键归一化与配分函数界 (1)–(4)](vertical-response.md)

置 $w_i=a_i/F_i$，$\pi_i=a_iF_i$，$q_i=\sigma_i^1\sigma_i^2$，$Q_C=\sum_{i\in C}w_iq_i$，$C=A,B$。写

$$
 Z(x,y)=E_{\mu^{\otimes2}}\exp(xQ_A+yQ_B),\qquad
 P_+=P_{\gamma,\gamma},\qquad P_\pm=P_{\gamma,-\gamma},\qquad
 \rho(\gamma)=\frac{Z(\gamma,-\gamma)}{Z(\gamma,\gamma)}.
$$

$P_{x,y}$ 是用分子指数倾斜的真实双层自旋律。两窗的 $\pi$ 质量均有固定正下界，$\sum\pi_i=1$。$W=\operatorname{diag} w_i$，$T=W^{1/2}GW^{1/2}$ 的 Perron 特征值等于一，$\operatorname{Tr}(T^2)\le C$；与之相似的随机矩阵 $P_{ij}=G_{ij}a_j/F_i\ge\eta\pi_j$，故其余特征值至多 $1-\eta$。只留 $A$ 时，行和至多 $1-\eta\pi(B)$；只留 $B$ 同理。因此存在固定 $\delta>0$，单窗竖场的 Wick 行列式上界给 $Z(x,0),Z(0,x)\le C$，一致于 $|x|\le1+\delta$。零场重叠 $q$ 满足 FKG。其在有限图上的密度正比于两个同号诱导子图在 $2\beta_c$ 耦合的自由配分函数乘积，两因子关于顶点集的对数超模性来自 GKS。对一增一减的两个指数用 FKG，再用整体自旋反转和 Jensen 得

$$
 1\le Z(x,-y)\le Z(x,0)Z(0,y)\le C,\qquad 0\le x,y\le1+\delta .
 \tag{1}
$$

于是对 $1/2\le\gamma\le1$，$E_\pm \exp[c(|Q_A|+|Q_B|)]\le C$，只需在 $(\gamma,-\gamma)$ 将参数分别移动 $\pm c$。在正号平衡态下，$dP_\pm/dP_+=e^{-2\gamma Q_B}/\rho$。取固定充分大的 $K$，(1) 给反号态中心事件概率至少一半，且该事件上似然的随机指数有固定上下界，故

$$
 P_+\{\max(|Q_A|,|Q_B|)\le K\}\asymp_K\rho(\gamma).
 \tag{2}
$$

由磁化张量的 Perron 投影，$Z(\gamma,\gamma)\ge E e^{\gamma Y_1Y_2}\ge c(1-\gamma+\sqrt d)^{-1/2}$，而 $\gamma<1$ 时其高斯行列式上界为 $C(1-\gamma)^{-1/2}$。特别地，若 $d\to0$，固定 $\lambda>0$ 并令 $\gamma=1-\lambda\sqrt d$，则 $\rho(\gamma)\asymp_\lambda d^{1/4}$。在只用二点数据即可定位的 $\gamma=1$ 有

$$
                     D_R\ \ge\ c_\varphi\,\rho(1)^4 .
 \tag{3}
$$

上式也覆盖 $d$ 大于固定小常数的情形，因为 $\rho\le1$。若只冻结正竖键平衡态的一层 $\tau$，令 $z_+(\tau),z_\pm(\tau)$ 为刷新另一层时的两种单层实场配分函数，均以原单层零场归一。则 $E_+[z_\pm(\tau)/z_+(\tau)]=\rho$。因此在该临界窗口，冻结读数上此条件配分函数比超过 $b>0$ 的概率至多 $C_\lambda d^{1/4}/b$。此式保留整层产生的真实有符号外场。

## 两处同步减弱的共同概率

以下取 $\gamma=1-\lambda\sqrt d$。对 $0\le t\le\gamma$，将 $B$ 上的竖场强度降低 $t$。非负对角矩阵 $H=\gamma I-t1_B$ 给 $\|PH\|_\infty\le\gamma-\eta\pi(B)t$。矩阵 $H^{1/2}TH^{1/2}$ 与 $PH$ 有相同的非零谱，又与 $T^{1/2}H T^{1/2}\preceq T$ 有相同的非零谱。由特征值比较，非主行列式因子仍有统一界。Wick 上界和铁磁单调性 $Z(\gamma,\gamma-t)\ge Z(\gamma-t,\gamma-t)$ 给

$$
 E_+ e^{-tQ_C}\asymp_\lambda(1+t/\sqrt d)^{-1/2},\qquad C=A,B .
 \tag{4}
$$

当 $\gamma-t<1/2$ 时，下界用 $Z\ge1$ 即可。把两窗都降低 $t$ 给同一式，左侧换成 $E_+ e^{-t(Q_A+Q_B)}$。当 $\gamma\le t\le2\gamma$ 时，各单窗的 (4) 继续由 (1) 成立。向上移动某一窗 $c_\lambda\sqrt d$ 并用两窗同强度的行列式上盖，还给 $E_+\exp(c_\lambda\sqrt d\,Q_C)\le C_\lambda$。

对充分大常数 $K_0$，一致于 $K_0\le L\le d^{-1/2}$，有

$$
 \begin{aligned}
 P_+(Q_C\le L)&\asymp_\lambda d^{1/4}\sqrt L,\quad C=A,B,\\
 P_+\{\max(|Q_A|,|Q_B|)\le L\}&\asymp_\lambda d^{1/4}\sqrt L .
 \end{aligned} \tag{5}
$$

单窗上界用 (4) 及 $t=1/L$。为得共同下界，令 $Q=Q_A+Q_B$，取 $t=M/L$，固定 $M$ 足够大，再选 $K_0$ 保证 $2t\le\gamma$。在 $Q>L/2$，$e^{-tQ}\le e^{-M/4}e^{-tQ/2}$，其期望至多占 $E_+e^{-tQ}$ 一半。用 Cauchy 和 $E_+e^{-2tQ}$ 的同阶上界，得到 $P_+(Q\le L/2)\ge c_\lambda d^{1/4}\sqrt L$。而 $P_+(Q_C<-L/2)\le C_\lambda d^{1/4}e^{-\gamma L}$，来自 $E_+ e^{-2\gamma Q_C}$。扣去任一窗低于 $-L/2$ 后，$Q\le L/2$ 便迫使两窗均在 $[-L,L]$。这样得到两个下界；共同上界由单窗上界给出。

令 $X=\sqrt d\,Q_A,\ X'=\sqrt d\,Q_B$。对小而固定的 $\epsilon>0$，(5) 给 $P_+(X\le\epsilon,X'\le\epsilon)\ge c\sqrt\epsilon$，而 $P_+(X\le2\epsilon)P_+(X'\le2\epsilon)\le C\epsilon$。正竖场在 $q$ 律上只是线性倾斜，仍满足 FKG，所有低阈指标的协方差均非负。将两个阈值在 $[\epsilon,2\epsilon]$ 上积分，Hoeffding 协方差恒等式给 $\operatorname{Cov}_+(X,X')\ge c_\lambda>0$。由 (4) 与向上移动竖场的界，$E_+(X^2+(X')^2)\le C_\lambda$。故

$$
          c_\lambda/d\le\operatorname{Cov}_+(Q_A,Q_B)\le C_\lambda/d .
 \tag{6}
$$

## 扩散的现场读数与恢复时间

用两层相同的单格点及最近邻边高斯坐标，取辅助强度 $s>1$ 固定。以 $D_i^k=z_{i,\mathrm{site}}^k/s$ 记第 $k$ 层单格行，读出 $\widehat Q_C=\sum_{i\in C}w_iD_i^1D_i^2$。两种竖场均只改原自旋的权重，给定全部自旋后 $D_i^k=\sigma_i^k+\xi_i^k/s$，$\xi_i^k$ 独立标准正态。连续边际取普通梯度 Langevin 漂移、扩散系数 $\sqrt2 I$。若 $m_i^k=\tanh(\ell_i\cdot z^k)$ 是原单层条件均值，连续边际对独立两层的密度比例为 $\prod_i(1+\tanh(\theta_iw_i)m_i^1m_i^2)$，其中 $\theta_i$ 是该窗的带符号竖场。改变 $B$ 的符号只改变以 $B$ 的站点或其邻边为坐标的漂移。[局域高斯坐标与生成元 (1)–(3)](lattice-langevin.md) · [在同一布朗噪声上改变竖键 (9)](vertical-response.md)

两窗不交使 $\operatorname{Cov}(\widehat Q_A,\widehat Q_B)=\operatorname{Cov}(Q_A,Q_B)$ 精确成立。记 $J_R=\chi_R^2/R^3$。两个系综中，

$$
 \mathcal E(\widehat Q_C)
   =2s^{-2}(1+s^{-2})\sum_{i\in C}w_i^2\le C_s/J_R .
$$

对真实逐点热浴直接用 $Q_C$，每个层点只有 $2w_i$ 的翻转跳幅，也有同一能量上界。在平稳扩散中由可逆谱定理和 $1-e^{-Tz}\le Tz$，

$$
 \begin{aligned}
 \operatorname{Cov}_+(\widehat Q_A(0),\widehat Q_B(T))
        &\ge c_\lambda/d, &&0\le T\le c'_{\lambda,s}\,J_R/d,\\
 |\operatorname{Cov}_\pm(\widehat Q_A(0),\widehat Q_B(T))|
        &\le C_s, &&0\le T<\infty .
 \end{aligned} \tag{7}
$$

第一行从 (6) 只损失 $T\sqrt{\mathcal E(\widehat Q_A)\mathcal E(\widehat Q_B)}$。第二行用 (1)、条件噪声方差 $O_s(1/J_R)$ 及平稳 Cauchy。热浴的 $Q_A,Q_B$ 满足相同结论。这里的时差是原局部扩散或逐点热浴的真实时间。

即使只观察远离干预处的 $A$，静态与切换后的时间尺度也可分辨。对任意固定有界 $t$ 及充分大的 $R$，有

$$
 1\le E\{\exp[t(\widehat Q_A-Q_A)]\mid\sigma\}
       \le \exp(C_{s,t}\sum_{i\in A}w_i^2).
$$

这是独立高斯的线性项和双线性项的中心化指数矩界，在 $|t|\max_i w_i/s^2<1/2$ 时逐点取对数只花 $C_{s,t}w_i^2$。因此 (1) 的指数尾在 $\widehat Q_A$ 保留。在正竖键平衡态，(4) 的 Laplace 上界也适用于 $\widehat Q_A$。从而有固定 $\alpha,\eta,K>0$ 使

$$
 \begin{array}{ll}
 P_+(\widehat Q_A\ge\alpha/\sqrt d)\ge\eta,&
 P_\pm(\widehat Q_A\ge\alpha/\sqrt d)\le Ce^{-c/\sqrt d},\\[2pt]
 P_\pm(|\widehat Q_A|\le K)\ge1/2,&
 P_+(|\widehat Q_A|\le K)\le C_K d^{1/4}.
 \end{array} \tag{8}
$$

第一行的正号下界用 $t=\sqrt d/\alpha$ 在 (4) 作低尾上界，取固定小 $\alpha$。第二行正号上界取 $t$ 为固定正数。四个估计对直接自旋读数 $Q_A$ 也成立。由二元相对熵下界，仅读 $A$，正号律相对反号律的熵至少 $c/\sqrt d$，反向至少 $c\log(1/d)$。上界甚至对完整自旋及高斯坐标成立。正向的精确值是 $2\gamma E_+Q_B+\log\rho\le C/\sqrt d$，反向是 $-2\gamma E_\pm Q_B-\log\rho\le C\log(1/d)$，因为给定自旋后的高斯核相同。

两套扩散从任意同一初态起步，漂移差的平方在整个状态空间由 $C_s\sum_{B}w_i^2$ 上盖。逐点求导时 $1\pm\tanh(\gamma w_i)m_i^1m_i^2$ 一致远离零，单层行矩阵的算子范数有界；Girsanov 因而给任意方向的全路径相对熵上界 $C_s T/J_R$。物理热浴在各层点用速率一的时钟，局域场只在 $B$ 改变至多 $2w_i$，条件翻转概率一致远离零和一，同一平方费用也适用。初态取待切离之系综的真实平衡态，参考过程保持该态平稳。将路径熵投影到 $A$ 的单个末时读数并用 (8) 得

$$
 \begin{aligned}
 T&\ge c_\lambda J_R/\sqrt d
   &&\text{若从反号恢复正号后，远窗大重叠事件的概率达到 }\eta/2,\\
 T&\ge c_\lambda J_R\log(1/d)
   &&\text{若从正号改为反号后，远窗有界重叠事件的概率达到 }1/4 .
 \end{aligned} \tag{9}
$$

两个下界都只在 $B$ 反转竖键，并在从未改动竖键的 $A$ 读数。(7) 另给已处正号平衡态的长时跨窗协方差。每个 $R$ 均可在充分大的有限自由盒内实施，所有动力不等式对这类外盒一致。

## 整层条件刷新中的平方根扩散

在靠外的临界窗口，两个区域的同步强度还有相同的随机时间演化。任取 $\gamma=1-r$，其中 $r\downarrow0$ 且 $\sqrt d/r\to0$，令 $s_r=\sqrt{1-\gamma^2}$。仍取两窗正竖键，并写 $\pi(C)=\sum_{i\in C}\pi_i$。有

$$
 \left\|2r Q_C/\pi(C)-(s_rY_1)^2\right\|_{L^2(P_+)}=o(1),\qquad C=A,B .
 \tag{9a}
$$

在局部 Langevin 平衡态，$\widehat Q_C$ 与单格行的磁化 $\widehat Y_1=\sum_i a_iD_i^1$ 也满足 (9a)。条件高斯造成的重叠均方误差为 $O_s(1/J_R)$，磁化噪声方差为 $O_s(1/\chi_R)$；用 $(s_rY_1)$ 的有界四次矩即可替换平方。

为证 (9a)，在配分函数中令两窗的实际竖场分别为 $\gamma+rt_C$，$|t_C|\le t_0<1/2$，并给第一层磁化加普通场 $v s_r$，$|v|\le L$。零场原自旋偶矩和 Gaussian Wick 矩的逐项正差表明，此处自旋配分函数与高斯配分函数的绝对差至多为全支撑统一竖场 $\gamma'=1-(1-t_0)r$、普通场 $|v|s_r$ 的同一差。原两层的 Wick 误差估计使后者除以 $Z(\gamma,\gamma)$ 为 $o(1)$，因为 $1-\gamma'\asymp r\gg\sqrt d$，且这两个竖场的零源高斯行列式比有界。普通场为负时也可同时反转两层。[正系数 Wick 误差与整层更新的 OU 极限 (3)、(6)、(12)](vertical-gaussian.md)

在两独立标准正态向量的坐标中，高斯竖键矩阵为 $K=T^{1/2}HT^{1/2}$，其中 $H=\gamma I+r\sum_C t_C1_C$，磁化读数在单位 Perron 向量 $u_i=\sqrt{\pi_i}$ 上。由 $T$ 的其余谱有固定间隔，$K$ 的主单位向量为 $u+O(r)$，主特征值为 $\gamma+r b+O(r^2)$，其中 $b=\sum_C\pi(C)t_C$。将特征方程投到 $u^\perp$ 即得向量误差，再投回 $u$ 得特征值余项。其余行列式因子的对数总变化为 $O(r)$。确实 $\|K-\gamma T\|_{\rm HS}\le Cr\|T\|_{\rm HS}\le C'r$，由 Schatten 的乘积不等式给出；有序特征值的 $\ell^2$ 改变至多为此范数。非主特征值都远离一，故对 $\log(1-x^2)$ 作差只需再乘两组特征值的有界 $\ell^2$ 范数。第一层的高斯磁化方差是 $u^\mathsf T(I-K^2)^{-1}u$。由这些式子得到实际联合变换

$$
 E_+\exp\!\left(r\sum_C t_CQ_C+v s_rY_1\right)
   =(1-b)^{-1/2}\exp\!\left(\frac{v^2}{2(1-b)}\right)+o(1).
$$

右侧是同一标准正态 $Z$ 的 $(\pi(A) Z^2/2,\pi(B) Z^2/2,Z)$ 的变换。沿 $\pi(A)$ 收敛的任一进一步子列，邻域内的实指数矩界给所有固定矩收敛，尤其给 (9a)；两窗质量都有固定正下界。

在真实正竖键平衡态下，每一步冻结当前一层 $\tau_j$ 并由它的空间外场重抽下一层 $\tau_{j+1}$。读 $Q_{C,j}=\sum_{i\in C}w_i\tau_{j,i}\tau_{j+1,i}$。在固定 $[0,T]$ 上，两个过程 $2r Q_{C,\lfloor t/r\rfloor}/\pi(C)$ 联合趋向同一个 $U$，其为

$$
           dU_t=(2-2U_t)\,dt+2\sqrt{2U_t}\,dB_t,\qquad U_0\sim\chi_1^2 .
 \tag{9b}
$$

这里的收敛同时对有限维分布与 $L^2([0,T])$ 中的分布成立。相邻两层的每一步均有 (9a) 的平衡联合律，故整个时段的积分均方误差为 $o(1)$。已证过程 $s_rY(\tau_{\lfloor t/r\rfloor})$ 在 Skorokhod 空间趋向连续的平稳 OU 过程 $dZ=-Z\,dt+\sqrt2\,dW$。平方及时间积分传递到两处重叠读数；对 $U=Z^2$ 用 Itô 公式和 $\int\operatorname{sgn}(Z)\,dW$ 的 Brown 运动刻画得到 (9b)。此处时间计完整条件刷新的次数。在局部物理时钟上，(7) 与 (9) 分别给跨窗保持及切换下界。

对真实最近邻 Langevin 轨迹，另取物理时标 $L_R=\chi_R/r$，定义 $V_R(t)=s_r\widehat Y_1(tL_R)$。这族过程在任意有限 $[0,T]$ 的连续路径空间中紧。实际上 $\widehat Y_1$ 是单格行的线性函数，$L_R\|\nabla(s_r\widehat Y_1)\|^2\le C_s$。平稳正走的鞅与在同一时间段反走的鞅相减，漂移积分精确相消，所得为 $2(V_R(t)-V_R(u))$。两个鞅增量各是常向量与布朗增量的内积，故 $E|V_R(t)-V_R(u)|^4\le C_s|t-u|^2$，给出紧性。沿每个路径收敛子列，记连续平稳可逆极限为 $V$，其每个时刻均为标准正态。在这个物理时标上也有

$$
 \left(\frac{2r\,\widehat Q_A(tL_R)}{\pi(A)},
       \frac{2r\,\widehat Q_B(tL_R)}{\pi(B)}\right)
       \ \Longrightarrow\ (V(t)^2,V(t)^2).
 \tag{9c}
$$

有限维分布及 $L^2([0,T])$ 中的分布均收敛，直接用平稳性把 (9a) 的积分均方误差控制为 $o(1)$。两个分离窗在真实物理时钟上由同一个连续过程的平方描述。其时间律还有余地；上面的方法也允许 $V$ 在这一时标上冻结。进一步以 $o(\chi_R/r)$ 重标时间时，增量四阶界迫使 $V$ 冻结为一个标准正态初值。在可完整刷新的时钟 (9b) 中，转移律则已识别。

## 单层相反边界的粘合费用

在全正竖键的双层 FK 图上，将 $B$ 竖键标负，其余边标正。逐边使用 $e^{J_e s_e\sigma_x\sigma_y}=e^{-|J_e|}[1+(e^{2|J_e|}-1)\mathbf1_{\sigma_x=s_e\sigma_y}]$。给定开图，有负号乘积回路则无可行着色，否则每个连通分量有两个选择。故 $\rho(\gamma)$ 恰是物理开图中所有回路均有正号乘积的概率。把第二层含 $B$、与 $A$ 不交的一整个区域的自旋翻号，可将同一反号移到该层区域边界的横键。自由切断这些横键时两种配分函数相等。一条负回路在每张层上都必须有一条格边路，从 $A$ 的活跃竖键端点走到 $B$ 的活跃竖键端点。事实上沿回路按竖键分成水平段，任一层所有段的端点恰好逐一计数全部竖键。$B$ 端点总数为奇迫使该层有一段跨窗。[Edwards–Sokal 的联合展开](https://doi.org/10.1103/PhysRevD.38.2009)

这给出真正单层正负内边界、自由外盒的下界。在每个竖键位置独立以 $p_i=1-e^{-2\gamma w_i}$ 留点，掩码记为 $S$。设 $Z_\Lambda(S_A^+,S_B^\pm)$ 固定 $S_A=S\cap A$、$S_B=S\cap B$ 的指定符号，其余单层格点自由。则

$$
 \rho(\gamma)\ge E_S
  \frac{Z_\Lambda(S_A^+,S_B^-)}{Z_\Lambda(S_A^+,S_B^+)} . \tag{10}
$$

给定第二层全部横键及所有竖键后，第一层水平 FK 的外部接线只涉及活跃竖键端点。将这些端点全部有线化使水平边随机增大。在最强接线下，活跃 $A,B$ 端点之间没有实际水平路径的概率恰为对应正负钉与全正钉的配分函数比，由簇着色直接得到。该比随两类钉集扩大而递减，因断连事件变小且有线边律变大。每条竖键给定其它边时的开通概率至多 $p_i$，所以独立掩码支配实际活跃集合，给 (10)。若任一类钉为空，配分函数比取一。

还能固定一个与外盒、掩码均无关的几何。取两层方壳围住 $A$ 并与 $B$ 隔开，内外两表面各距两窗至少 $cR$，两表面间距也至少 $cR$。令 $\mathcal A_R$ 为其间的普通三维单层立方环域。条件于第一层环域以外全部 FK 边，将环域的所有边界点有线化即支配任何外部接线。因此 $\rho(\gamma)$ 至少为 $Z_{\mathcal A_R}^{+,-}/Z_{\mathcal A_R}^{+,+}$，其分子把内、外表面固定为相反符号，分母固定为同号。物理环域无横穿已足以破坏每一条负回路。由 (3)，这枚**固定形状**环域的相反边界自由能若沿严格记录一致有界，即得原探针正的 Binder 上极限。用四点换源的逐点上界 $-\kappa(i,j,k,l)\le2G(i,k)G(j,l)$，两根距 $\delta R$ 内的归一化四点质量至多 $2\sum_{|i-j|\le\delta R}\pi_i\pi_j\le C(\delta+1/R)^3$。故届时固定细分还可选出四个互相宏观分离的光滑原磁源，沿进一步子列保留正四点缺口。

目前可用的边层估计至多给出环域隔离的有限尺度费用。临界正边界磁化趋零本身容许两张表面之间的自由能仍然发散，(7)–(10) 也容许原缺口趋零。尚缺的是上述双层物理扩散的跨窗耗散估计，或者单层相反边界的尺度一致费用上界。[边层恢复耦合的单侧磁化乘积界](wired-exterior.md) · [三维原临界磁化连续性](https://arxiv.org/abs/1311.1937)
