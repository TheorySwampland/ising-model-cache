# 在一个配置球面上比较实际多点响应

取任一偶数 $q\ge2$，$p(y)=(2\pi)^{-3/2}e^{-|y|^2/2}$。给定 $q$ 个中心 $\mathbf y=(y_1,\ldots,y_q)$，在第 $i$ 枚高斯窗中独立抽取格点 $Y_i$，分布正比于 $p(Y_i/R-y_i)$；所有自旋来自同一份原临界零场配置。读出
$$
 H_R(\mathbf y)=E\prod_{i=1}^q\sigma_{Y_i}.
$$
格点可以重合。此量也是所抽自旋中负号个数为偶数的概率乘二减一。记 $\mathbf e_j$ 为配置空间 $\mathbb R^{3q}$ 的坐标向量，固定 $D>0$。在 $\mathbf y=D\omega,\ |\omega|=1$ 只测
$$
 K_{q,R}(\omega)=R\sum_{j=1}^{3q}\omega_j
  \log\frac{H_R(D\omega+\mathbf e_j/R)}{H_R(D\omega)}.                 \tag{1}
$$
每项只把一枚高斯窗的中心移动一个格步。下文有两个有限尺度估计。前一个适合只测过去有限对数时间内的整张球面，后一个在同一个半径上消去任意共同平移，只需球面的一张截面。若一族无界偶阶各自的 (1) 在任意预定非空球面开集的可数稠密方向上沿全实半径收敛，则题面原场律唯一。反向也成立。固定一阶 $q$ 时，上述前提已选择直到 $q$ 阶的全部混合矩。

## 所有偶阶实际核的尺度方程

设 $t=\log R$，用原格关联定义未归一核
$$
 U(t,\mathbf y)=R^{-3q}\sum_{\mathbf x}
   \left\langle\prod_i\sigma_{x_i}\right\rangle\prod_i p(x_i/R-y_i).
$$
逐项微分热核，精确有 $U_t=(\Delta_{\mathbf y}+\mathbf y\cdot\nabla_{\mathbf y})U$。各离散高斯的格和在将中心平移一格时不变，故 (1) 中的比精确等于 $U$ 的比。$N_R=R^3 b_R$，于是 $N_R^q U=E\prod_i X_{1/R}(p(\cdot-y_i))$。对任一固定实紧集，$N_R^q U$ 有正的统一下盖与任意阶导数上盖。下盖取共同内盒，利用逐格偶矩非负及盒总磁化的 $q$ 次矩至少为其方差的 $q/2$ 次方。导数上盖由一个宽高斯包络与逐格配对给出；中心的每个固定复紧集同样有上盖。故每阶对数导数在固定实紧集均有界，且
$$
 K_{q,R}(\omega)=\partial_n\log U(t,D\omega)+O_{q,D}(R^{-1})            \tag{2}
$$
在整球面一致。令 $d_D(U,V)=\operatorname{osc}_{B_D}\log(U/V)$。把[单位时段 Robin 比较式 (3)](heat-boundary-selection.md)应用在配置球 $B_D\subset\mathbb R^{3q}$。对 $\min(R,S)e^{-T}\ge2$ 的任意两个实半径及正整数 $T$，有
$$
 d_D(U_{\log R},U_{\log S})\le C\theta^T+
 C\sum_{i=0}^{T-1}\theta^i
 \sup_{\substack{i\le z\le i+1\\|\omega|=1}}
 |K_{q,Re^{-z}}(\omega)-K_{q,Se^{-z}}(\omega)|
 +\frac{C e^T}{\min(R,S)},\quad 0<\theta<1 .                           \tag{3}
$$
常数只依赖固定 $q,D$ 和原模型。保留全部偶关联可使核处处正，因而能够应用该比较。连通高阶函数的符号或零点不需要额外假设。

## 平移对称给单半径的估计

令 $E=\{\mathbf z:\sum_i z_i=0\}$，取任意 $0<d<D$。对 $|\mathbf z|\le d$ 定义
$$
 a(\mathbf z)=\sqrt{(D^2-|\mathbf z|^2)/q}\ e_1,\quad
 \mathbf y(\mathbf z)=\mathbf z+(a(\mathbf z),\ldots,a(\mathbf z)),\quad
 \omega(\mathbf z)=\mathbf y(\mathbf z)/D .
$$
这是球面的一个固定截面。$V_R(\mathbf z)=U(\log R,\mathbf z)/U(\log R,0)$。设
$$
 \delta=\sup_{\mathbf z\in E,\ |\mathbf z|\le d}
  |K_{q,R}(\omega(\mathbf z))-K_{q,S}(\omega(\mathbf z))|
          +R^{-1}+S^{-1}.
$$
当 $0<\delta\le1/2$ 时，在两个指定尺度间有
$$
 \sup_{|\mathbf z|\le d,\ \mathbf z\in E}
   |\log V_R(\mathbf z)-\log V_S(\mathbf z)|
       \le C_{q,d,D}\delta[1+\log(1/\delta)].                          \tag{4}
$$
对一般有界 $\delta$ 可改用两剖面的统一界。这一估计保留同一尺度的碰撞中心以及不同中心。

事实上，对所有中心共同加 $k/R,\ k\in\mathbb Z^3$，原格平移使 $U$ 及其空间导数精确不变。因此把 $a(\mathbf z)$ 舍入到格点只花 $O(1/R)$ 的位置导数误差。沿三个共同平移方向，$\log U$ 的一阶导数也均为 $O(1/R)$，用周期 $1/R$、Taylor 和二阶导数上盖即可。于是 (2) 给
$$
 D K_{q,R}(\omega(\mathbf z))
   = \mathbf z\cdot\nabla\log V_R(\mathbf z)+O_{q,d,D}(R^{-1}).        \tag{5}
$$
取 $\mathbf z=r\xi,\ \xi\in E,\ |\xi|=1$，则 $r\partial_r\log(V_R/V_S)$ 的绝对值至多为 $C\min(\delta,r)$，其中第二界直接由有界梯度给出。两剖面在零点相同。将此界除以 $r$ 从零积到 $d$ 即得 (4)。对固定尺度，一般有共同平移的构形也可移回 $E$，以同一舍入估计付 $O(1/R)$。故 (4) 的量纲与题面固定窗的剖面比较一致。

## 一个偶阶能识别哪些低阶源

沿任一实际场切线，$N_R^q U$ 与其中心导数局部一致收敛，极限是相应的 $q$ 窗混合矩。这由[共同矩收敛及 Schwartz 矩界](../input/foundation.md)与上述正规族估计得到。同一实紧集的极限下盖为正。任取两枚实际切线。如果 (1) 在球面开集的稠密方向上有全尺度极限，则两枚切线的正核在该开集的对数外法向导数一致。球面连通且实解析，故在整球面一致。沿两列半径的一致收敛及 (4) 使两个 $q$ 阶剖面在 $E$ 的内球成正比例。共同平移不变性与实解析延拓使这个比例在所有配置上相同。也可只在上文截面的 $\mathbf z$ 内球上取稠密数据，用 (4) 直接推出这一结论。

设两场为 $\mu,\nu$，令 $Q_\mu,Q_\nu$ 表示其同心标准高斯窗的方差。将最后 $q-k$ 个窗两两同心配对，依次把每一对的中心送至无穷远，保持前 $k$ 个中心固定。多项式聚类给
$$
 M_k^\mu(\mathbf y)\,Q_\mu^{(q-k)/2}
    = C_q M_k^\nu(\mathbf y)\,Q_\nu^{(q-k)/2}
       \qquad (k=0,2,\ldots,q).
$$
这里 $M_0=1$。由 $k=0,2$ 得 $M_2^\mu/Q_\mu=M_2^\nu/Q_\nu$，故二点分布成比例。将窗替换为原归一窗 $\psi$，两边方差均一，故 $Q_\mu=Q_\nu$，继而 $C_q=1$。上述替换和更高阶的反卷积均为单射：在所有配置上与张量积高斯的卷积确定一个缓增矩分布，其 Fourier 变换在每个动量紧集可除以严格正的高斯乘子。于是每个偶数 $k\le q$ 的完整混合矩都相同；奇矩由自旋翻转为零。给出无界偶阶即以矩确定性识别整场。反向由切线上的矩及其导数收敛。式 (3)–(5) 仍留下实际相对配置的径向导数；聚类用来校准比例，只在组间距离趋于无穷时提供因式分解，并未估计固定分离处该导数的两尺度漂移。
