# 真源根及其固定厚度邻域内的自由 Ising 热传递

2026-11-30，作者推导。给定三维最近邻 Ising 在 $\beta_c$ 的有源、无源两路独立电流，令 $C$ 为并支撑中含两个源的顶点分量。即使先指定相距很远的两个源 $o,z$，在 $C$ 的自由诱导图上重新取原强度的 Ising 自旋，仍有

$$
\mathbb E_\Lambda^{o\triangle z,\varnothing}
    G^{\mathrm{in}}_{N_\ell(C)}(i,j)
    \ \le\ B_\ell e^{-b_\ell |i-j|_\infty}
    \qquad (\ell=0,1,2,\ldots).
\tag{1}
$$

这里 $\Lambda$ 是任意有限自由格立方盒，$N_\ell(C)=\{v\in\Lambda:\operatorname{dist}_\infty(v,C)\le\ell\}$，$G^{\mathrm{in}}_S$ 在 $i,j\in S$ 时是诱导子图上的零场二点函数，缺任一端时置零。常数对盒、源和测试点一致，允许随固定的 $\ell$ 变化。可取 $i=o,j=z$。若 $o=z$，把 $o$ 作为标记顶点，保留孤立根。先在盒中证明 (1)，再按任意源对分布平均，也适用于以 $a_o a_zG_\Lambda(o,z)$ 加权的实际源根。此结论无需原磁化高斯化假设。

证明从电流中抽取有正密度的局部空区，在每个选中的空区只为独立的热系统删一条边。这样给定热系统的其它全部 FK 边时，指定边仍有一致正的条件概率被删。由此直接和严格次临界的齐次 Ising 比较。电流定义及有限盒权重可见[Aizenman 的原随机电流论文](https://doi.org/10.1007/BF01205659)。

## 条件电流中的空区

固定 $\ell$，记 $B_s(v)=\Lambda\cap(v+[-s,s]^3)$。取盒边长至少 $2\ell+3$。在每个格点独立放一枚公平提议硬币 $M_v$。取 $L=2(\ell+1)+1$，保留 $M_v=1$ 且 $B_L(v)\setminus\{v\}$ 内所有其它提议均为零的点。随后略去 $B_\ell(v)$ 含任一标记源的点。留下的 $B_{\ell+1}(v)$ 两两不交。

固定提议并给定所有这些盒的内部边以外的两路电流。在每个盒里，每路电流的条件权重是 $\prod_e\beta_c^{n_e}/n_e!$，只受各顶点的预定奇偶性约束。各盒及两路电流的条件抽样相互独立。$B_\ell(v)$ 中没有源，所有与这块内区相接的边都在大盒中，故内区各点的预定奇偶性均为偶。剩余的奇点位于 $B_{\ell+1}(v)\setminus B_\ell(v)$ 中且总数为偶。该格壳连通。在靠近自由盒边界时，它由裁剪后仍存在的外六面中的若干面组成，每一坐标方向至少保留一面，不平行的面相交。在壳中一棵生成树上可以用零、一次占据实现任意偶数个这些奇点。这个实现让一切与内区相接的边均为零。若大盒至多有 $m_\ell$ 条边，其权重至少为 $\min(1,\beta_c)^{m_\ell}$，无奇偶限制的总权至多为 $\exp(\beta_c m_\ell)$。

因此两路都清空内区的条件概率至少为某个 $\delta_\ell\in(0,1/2]$。在每个候选盒用新的均匀随机数先决定是否清空，再给定该结果抽电流，用同一随机数的 $[0,\delta_\ell]$ 子区间定义接受硬币 $A_v=1$。在未选点独立补上同参数硬币。这样全体 $A_v$ 相互独立且独立于 $M$，每个实际接受点处 $C\cap B_\ell(v)=\varnothing$。这一步允许 $C$ 的其余部分以及两路电流与新硬币相关。

在所有站点再取独立均匀的六方向 $D_v$。若 $v$ 被保留且 $A_v=1$，只把 $v$ 沿 $D_v$ 的一条边记入缺边集 $F$，若方向出盒就跳过。$F$ 的边均有一个端点在 $N_\ell(C)$ 外。因而每个实现中，$N_\ell(C)$ 的诱导图是 $\Lambda\setminus F$ 的子图。GKS 给出

$$
 G^{\mathrm{in}}_{N_\ell(C)}(i,j)\le G_{\Lambda\setminus F,\beta_c}(i,j).
\tag{2}
$$

右端的期望只涉及已知乘积硬币 $(M,A,D)$ 所产生的缺边环境。

## 给定其余全部热边后的缺边概率

条件于 $F$，独立抽 $\Lambda\setminus F$ 上的自由 FK 配置 $\omega$，取 $q=2$、$p=1-e^{-2\beta_c}$，强制缺边关闭。记 $\nu$ 为先抽硬币再抽 FK 所得的热边边缘律。每一条有至少一个端点 $v$ 满足 $B_\ell(v)\cap\{o,z\}=\varnothing$ 的边 $e$，都有

$$
    \mathbb P(e\in F\mid\omega_{\ne e})\ \ge\ \eta_\ell>0.
\tag{3}
$$

为证，固定除下述有限变量外的所有硬币。在 $B_L(v)$ 把 $M_v$ 设为一，其它提议设为零。在 $B_{2L}(v)$ 把 $A_v$ 设为一，其它接受硬币设为零。把 $D_v$ 指向 $e$。这组指定值的乘积概率 $s_\ell$ 有与盒和位置无关的正下界。远于 $2L$ 的中心所见的提议均未变动。在新环境 $F^\star$ 中，$e$ 确为缺边。与任一原局部硬币配置所得的 $F$ 相比，唯一可能新增的缺边为 $e$，至多恢复 $K_\ell=|[-2L,2L]^3|$ 条原缺边。

用 $v_p=p/(1-p)$ 写自由 FK 权重 $v_p^{|\omega|}2^{k(\omega)}$，将全部格点始终保留。每恢复一条允许打开的边，配分函数至多乘 $1+v_p$，因为加一条开边不能增加分量数。对每个与原环境相容的 $\omega_{\ne e}$，令 $e$ 闭合后的完整配置仍与新环境相容，且其未归一化权相同。在原环境给定其余热边时，闭合 $e$ 的概率至少为 $1-p$。所以

$$
 \mathbb P(\omega_{\ne e}\mid F^\star)
 \ \ge\ (1-p)(1+v_p)^{-K_\ell}\,
           \mathbb P(\omega_{\ne e}\mid F).
\tag{4}
$$

先对被指定的有限硬币积分，随后对其余硬币积分，(4) 给 (3)，可取 $\eta_\ell=s_\ell(1-p)(1+v_p)^{-K_\ell}$。指定一条缺边而恢复附近的旧缺边，是能在已经看到全部其余热边后使用 (4) 的原因。

## 严格次临界比较

给定 $\omega_{\ne e}$，令 $s=1$ 表示 $e$ 两端已经连通，$s=0$ 表示尚未连通。在任一允许 $e$ 的环境里，其条件开放率只取决于这项连通性，分别为

$$
  r_p(1)=p,\qquad r_p(0)=\frac{p}{p+2(1-p)} .
$$

结合 (3)，得 $\nu(\omega_e=1\mid\omega_{\ne e})\le(1-\eta_\ell)r_p(s)$。选一个固定 $0<p_\ell<p$，十分接近 $p$，使 $r_{p_\ell}(s)\ge(1-\eta_\ell)r_p(s)$ 对两种 $s$ 同时成立。仅当 $e$ 两个端点都属于 $B_\ell(o)\cup B_\ell(z)$ 时，(3) 可能例外。这些边构成的确定集 $E_0$ 至多有 $6|[-\ell,\ell]^3|$ 条。例外边仍有 $\nu(\omega_e=1\mid\omega_{\ne e})\le r_p(s)$。

于是 $\nu$ 受确定自由 FK 律 $\phi_\ast$ 随机上盖，后者在 $E_0$ 上用 $p$，其余边用 $p_\ell$。具体地，依次给两个系统用同一均匀数更新一条 FK 边。比较律的开放率随其它热边递增，故即使两边的已有配置不同而有序，更新仍保序。$\nu$ 具有满支撑，因为全部提议为零有正概率，两个有限热浴链都收敛到各自的平衡律。最后把例外边从 $p_\ell$ 调回 $p$ 至多给任何事件乘上 $(v_p/v_{p_\ell})^{|E_0|}$ 的概率因子，这直接来自 FK 权重与配分函数的单调性。故

$$
 \mathbb E_F G_{\Lambda\setminus F,\beta_c}(i,j)
 =\nu(i\leftrightarrow j)
 \le (v_p/v_{p_\ell})^{|E_0|}
          \phi_{\Lambda,p_\ell,2}^{\rm free}(i\leftrightarrow j).
\tag{5}
$$

由 Edwards–Sokal 及体积单调性，右端的二点可由 $\mathbb Z^3$ 上 $\beta_\ell=-\log(1-p_\ell)/2<\beta_c$ 的齐次 Ising 二点上盖。次临界有限程 Ising 的指数衰减给 (1)。边长小于 $2\ell+3$ 的盒子可用二点至多为一并放大 $B_\ell$ 常数来包括。整条比较都是热系统在给定缺边环境下归一化后再平均。[Edwards–Sokal 的原始耦合](https://doi.org/10.1103/PhysRevD.38.2009) · [Duminil-Copin–Tassion 的次临界指数衰减](https://arxiv.org/abs/1502.03050)

同一论证适用于固定 $k$ 份独立有标记的双电流根的并集。清空条件同时施于 $2k$ 路电流，条件概率仍有固定正下界。禁选中心只需避开至多 $2k$ 个标记，各个 $E_0$ 的总大小仍有 $k,\ell$ 控制。这里的热质量可以依赖 $k,\ell$，(1) 给每个固定厚度内任意次数来回游走的实际自由热传递作了估计。

## 整根重接所见的距离

取直径 $O(R)$、体积 $O(R^3)$ 的观测窗 $W$，先固定 $\ell$。从 (1) 立即得到

$$
 \mathbb E \sum_{i\in W}\sum_{\substack{j\in\Lambda\\|j-i|_\infty>t}}
          G^{\mathrm{in}}_{N_\ell(C)}(i,j)
 \ \le\ C_\ell R^3(1+t)^2 e^{-b_\ell t}.
\tag{6}
$$

在三维，近区每行在原图 GKS 和红外界 $G_\Lambda(i,j)\le C/(1+|i-j|_\infty)$ 下至多为 $C(1+t)^2$。取 $t=A\log(2+R)$ 且 $A$ 充分大，(6) 给

$$
 \mathbb E\max_{i\in W}\sum_{j\in\Lambda}
       G^{\mathrm{in}}_{N_\ell(C)}(i,j)
       \le C_\ell[\log(2+R)]^2 .
\tag{7}
$$

当 $\ell=0$ 时，整根重接的二端项在两条边 $e=(x,u)$、$f=(y,v)$ 之间带有内因子 $G^{\mathrm{in}}_C(x,y)$，$x,y\in C$。其余因子包括有界的跨边权和外域的 $\operatorname{Cov}(Y_{\rm out}^2,\sigma_u\sigma_v)$。若正探针在全图满足 $\operatorname{Var}(Y)=1$，则 GKS 和 $|\sigma_u\sigma_v|=1$ 给此协方差绝对值至多为二。每个端点至多接六条边，正展开的归一化分母至少为一。故只要第一个内端落在 $W$，全部 $|x-y|_\infty>A\log(2+R)$ 的二端项之和在期望中趋零，可让跨边权依赖整根。此估计也可直接接到任意边界背景下由 $G^{\mathrm{in}}_C$ 上盖的混合响应。[全强度重接的混合导数 (8)](palm-block-deletion.md)

## 从同一根出发又回到它的原 Langevin 响应

取原方差一的非负体源 $Y=a\cdot\sigma$，用其源对分布抽 $C$。条件于这次独立抽样，在原全图上运行真实平衡 Langevin 扩散。记 $h=\chi_R/R^3$、$J=\chi_R^2/R^3$，取严格平方泡记录上正平台内的一窗 $W$，满足 $|W|\asymp R^3$、$F_i=(Ga)_i\asymp\sqrt h$。使用的二点输入为

$$
 \sup_{i\in W}\sum_{\substack{j\in W\\|j-i|_\infty\le uR}}G(i,j)^2
   \le C J (u+R^{-1})^{3-2p'},\qquad
 p'<3/2,\qquad J/[\log(2+R)]^2\longrightarrow\infty .
\tag{8}
$$

这里及以下先固定 $R$ 穷竭自由盒，然后取记录极限。给根上的每个内窗站点同一权重，定义 $b_i(C)=\mathbf1_{\{i\in C\cap W\}}/\sqrt{\chi_RJ}$、$Y_C=b(C)\cdot\sigma$。对原扩散的正响应测度 $\Theta^{b(C)}$，两端权重均为 $b(C)$，故两个空间端点都在这同一份源根上。该测度的总质量在根平均下有一致双边界

$$
  c\ \le\ \mathbb E_C\Theta^{b(C)}(1)
       =\mathbb E_C\operatorname{Var}_\Lambda Y_C\ \le\ C .
\tag{9}
$$

确实，单访给 $\mathbb P(i\in C)=F_i^2$，从而 $\mathbb E|C\cap W|\asymp\chi_R$，且 $\mathbb E_C\operatorname{Cov}(Y,Y_C)=\sum_{i\in W}F_i^3/\sqrt{\chi_RJ}\asymp1$。向 $Y$ 作线性回归并用 Jensen 即得下界。上界用 $\mathbb P(i,j\in C)\le2F_iG(i,j)F_j$ 和 (8)。[真源根的一访与二访](deletion-capacity.md) · [严格记录的局部平方泡](layer-refresh.md)

令 $U=N_\ell(C)$。原全图 Langevin 动力学中全体导数访问都在 $U$ 的质量受 $\mathbb E_\mu\operatorname{Var}(Y_C\mid\sigma_{\Lambda\setminus U})$ 上盖。这里扩散的背景仍按全图运动。固定外部自旋后，$U$ 中的原自旋是带某个有符号边界场的铁磁 Ising。Ding–Song–Sun 的零场比较逐对上盖其截断协方差，故上述条件方差受 $b(C)^{\mathsf T}G_U^{\mathrm{in}}b(C)$ 上盖。只计距每个内端 $A\log(2+R)$ 内的第二端，二点行和至多为 $C[\log(2+R)]^2$。对第一端求和后，根平均给 $\mathbb E|C\cap W|\asymp\chi_R$。近区以外用 (6) 并放大 $A$，得到

$$
 \mathbb E_C\Theta^{b(C)}(\text{全体访问在 }N_\ell(C))
 \ \le\ \mathbb E_C\mathbb E_\mu\operatorname{Var}
              (Y_C\mid\sigma_{\Lambda\setminus N_\ell(C)})
 \ \le\ C_\ell\,\frac{[\log(2+R)]^2}{J}=o(1).
\tag{10}
$$

同一估计也说明，给定根以及其指定固定厚度邻域以外的全部物理自旋，能以趋零的均方误差预测 $Y_C$。[原扩散的受限访问与条件方差 (4)](visited-environment.md) · [Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243)

给定任意固定 $m,\ell$，一条最近邻导数访问链若在 $N_\ell(C)$ 外至多见到 $m$ 个不同站点，从根出发后至多到达 $N_{\ell+m}(C)$。因此把 (10) 用于 $\ell+m$ 即知，这样的链只占 $o(1)$ 的响应质量。还可以同时规定两个根端点相距至少 $\varepsilon R$，且整段原扩散年龄至少为 $\varepsilon J$，仍保留固定正质量。对于距离上界的坏事件，先对两端求和，二访界和 (8) 支付 $C(\varepsilon+R^{-1})^{3-2p'}$。对于年龄上界的坏事件，真实梯度半群的收缩性使响应的年龄密度至多为 $s^{-2}\sum_i b_i(C)^2$，其中 $s$ 是提升参数。其根平均为 $O(J^{-1})$。用 (9) 选足够小的固定 $\varepsilon>0$ 即得结论。[逐端点 Langevin 展开及年龄上界](langevin-response.md)

对宏观分离的响应，根外相异站点数实际上有**线性下界**。给定任意确定的有限站点集 $T$，令 $n=|T|$。去掉离 $o,z$ 至多 $\ell$ 的 $O_\ell(1)$ 个点，然后贪心取中心，可在余下集合中取至少 $c_\ell n-O_\ell(1)$ 个互距大于 $2(\ell+1)$ 的中心。直接对这些确定小盒使用前述电流奇偶重采样。给定盒外后，它们的清空事件相互独立，每个成功概率至少为 $\delta_\ell$。每次成功都在 $T\setminus N_\ell(C)$ 贡献一个不同站点。二项尾界给对所有源均一致的估计

$$
 \mathbb P_C\bigl(|T\setminus N_\ell(C)|<d_\ell |T|\bigr)
 \le D_\ell e^{-d_\ell |T|}
 \qquad(d_\ell>0).
\tag{11}
$$

固定全图原 Langevin 的一份逐端点轨迹，取 $T$ 为其全体不同访问点。在这份未乘 $b_i(C)b_j(C)$ 的端点路径权中，扩散与先抽的根独立。坏轨迹的端点权至多 $1/(\chi_RJ)$；从这一步可忽略两端必须落在 $C$ 的指示。若两端相距至少 $\varepsilon R$，则 $|T|\ge\varepsilon R$。又 $\sum_{i,j\in W}G_\Lambda(i,j)\le C R^3\chi_R$。故 (11) 的坏事件在这些路径上的总质量至多为 $C_\ell R^3 e^{-d_\ell\varepsilon R}/J$。在 (9) 支付的正质量、宏观分离和年龄至少 $\varepsilon J$ 的路径上，可以再要求至少 $d_\ell |T|\ge d_\ell\varepsilon R$ 个相异访问点与这份源根相距大于 $\ell$。对一份源根条件下的每条原场路径，这里只在两个端点施加了该根的权重。

也可在每个 $C\cap W$ 的站点以 $\rho=\lambda/J$ 独立取样，只留平均 $\asymp\lambda/h$ 个物理端点，固定 $\lambda>0$。给保留点的读数系数取 $b_i(C)/\rho$。条件于 $C$，对任意不同的两端，系数乘积的取样均值严格等于 $b_i(C)b_j(C)$。因此上段具有正分离、长年龄和线性根外站点数的**非对角响应**在稀疏端点平均后完全保留。对角读数的平方均值会多出 $\rho^{-1}$，没有将它计入此结论。

式 (11) 也辨认出当前带源路径的几何偏置。固定 $o,z$，从有源电流本身按任一规则抽取实际连接两者的自避路 $\Gamma$。它必包含在对应的 $C$ 中。若独立抽同一边缘律的 $\Gamma'$，(11) 却给 $\mathbb P(\Gamma'\subset N_\ell(C))\le D_\ell e^{-d_\ell|o-z|_\infty}$。用事件 $\{\Gamma\subset N_\ell(C)\}$ 对联合律和边缘乘积律作二元数据处理，得到 $I(\Gamma;C)\ge d_\ell|o-z|_\infty-\log D_\ell$。这个信息下界对固定端点直接成立，也说明为什么在重新抽取的根内自由 Ising 中需要单独证明热传递估计。

原磁方差在 $C$ 的补域中的变化还包含外域在这些短程接触之间的传递。式 (10) 比较的是原动态的受限质量以及给定真实外部自旋后的条件方差。将跨越根与外域的往返累积成尺度一致的原 Binder 下界仍待证明。[真源根自由删除与外磁方差的恒等式](source-geometry.md)
