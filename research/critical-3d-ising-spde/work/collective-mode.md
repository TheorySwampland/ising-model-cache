# 从一层格点扩散的切面读出共同磁化

2026-11-30，作者推导。取原临界自由态及由单层二点函数确定的双层竖键。在严格记录上，实际整层热浴条件均值在 Perron 方向以外的总平方幅度一致有界。这给物理竖键律与秩一磁化耦合律之间双向有界的相对熵，一直到 \(\gamma=1\)。在这个无需预知单层 Binder 缺口 \(d\) 的强度上，实际竖键配分函数为 \(\asymp d^{-1/4}\)，每层磁化方差为 \(\asymp d^{-1/2}\)。若 \(d\to0\)，两层完整自旋的互信息为 \(\tfrac14\log(1/d)+O(1)\)。只读取各自一层、相距宏观距离的两张窄 Langevin 键切面便能取得同一首项。切面上的实际布朗响应在年龄 \(c\chi_R/\sqrt d\) 以后仍有固定比例。以下互信息以自然对数计。[原双层竖键、张量界与标量配分函数 (1)–(3)](vertical-response.md)

## 切开一层后的条件场

先在有限自由图取单位方差正探针 \(Y=a\cdot\sigma\)，写 \(I=\{a_i>0\}\)、\(F=Ga\)、\(w_i=a_i/F_i\)、\(W=\operatorname{diag}w_i\)。在 \(I\) 上 \(T=W^{1/2}GW^{1/2}\) 半正定，单位主向量 \(u_i=\sqrt{a_i F_i}\)，\(\pi_i=u_i^2\)。设其余特征值至多 \(1-g\)。每处竖键为 \(\gamma w_i\)，\(0\le\gamma\le1\)。在一层选一组水平边 \(D\)，删去后每个连通分量 \(U\) 满足 \(\pi(U)\le1-\eta\)，\(0<\eta<1\)。在两层图作带格点行、水平键行、竖键行的局域 Langevin 提升。记 \({\cal O}_D=(z_e:e\in D)\)，\(C_k\) 为第 \(k\) 层的格点行磁化读数，\(C_k=Y_k+\xi_k\) 在平衡态的联合分布中成立，\(\xi_k\) 是独立于物理自旋与全部切面键行噪声的中心高斯，方差 \(\tau_a=\sum_i a_i^2/s^2\)。[原格点扩散的联合密度与漂移 (1)–(3)](lattice-langevin.md)

给定 \({\cal O}_D=z_D\)，积掉其余高斯行。对 \(e=xy\in D\)，原水平键变成两个端点上的实场 \(\sqrt{\beta_c}z_e\)。所有其余自旋耦合照原值保留。因此对所有切面读数及 \(k=1,2\)，

$$
 \log E_\gamma\!\left[e^{t(C_k-E_\gamma[C_k\mid{\cal O}_D])}
                       \mid{\cal O}_D\right]
       \le \tfrac12 t^2\big[(g\eta)^{-1}+\tau_a\big],
                \qquad t\in{\mathbb R}.                                      \tag{1}
$$

证明时，对条件自旋再加任意沿 \(Y_k\) 的实场。逐项截断二点由同一删边双层图在零场的二点从上控制。令 \(T_1,T_2\) 为两层各自在没有竖键时的归一化二点矩阵，设切面位于第一层。逐项 \(T_1\) 由 \(T\) 在各分量上的对角块之并上盖。对任意支持于 \(U\) 的向量 \(v\)，谱隙给 \(\langle v,Tv\rangle\le[1-g+g\pi(U)]\|v\|^2\)。以 \(|v|\) 控制矩阵逐项比较，得 \(\|T_1\|\le1-g\eta\)、\(\|T_2\|\le1\)。在自由双层图逐步打开竖键，Lebowitz 微分不等式的正矩阵级数把第 \(k\) 层的磁化方差上盖于

$$
  \sum_{m\ge0}\gamma^{2m}
           u^{\mathsf T}T_k(T_{3-k}T_k)^m u\ \le\ (g\eta)^{-1}.
$$

每项有一个起始单层传播，随后交替跨越 \(2m\) 次竖键。这个范数界确保级数在 \(\gamma=1\) 也收敛。对实场下的方差界积分两次，再加上独立格点行噪声，得到 (1)。同一结论也适用于率一逐点物理热浴。在一层读出顶点割集上的自旋后删去这些顶点，与它们相连的键产生固定场，删点的矩阵相应行列置零，取 \(Y_k\) 读数并删去 (1) 中的 \(\tau_a\)。[任意外场的二点比较](https://arxiv.org/abs/2107.09243) · [双层的正矩阵级数 PCX6](../../critical-3d-ising-non-gaussian-tangent/work/native-replica-occupation.md)

在原模型 \(p_*<3/2\) 的严格记录上 \(g\ge g_0>0\)，\(F_i\asymp\sqrt{h_R}\) 于探针支撑，\(h_R=\chi_R/R^3\)。\(\pi_i\le C/R^3\)，在探针正平台内 \(\pi_i\ge c/R^3\)。可在平台内选两个套叠立方体，使内立方、二者之间、外立方以外的正平台各含一枚固定比例体窗。两张边割各有 \(O(R^2)\) 条边，相距至少 \(cR\)，且 \(\eta\) 有统一正下界。两张割面可以分别放在不同副本。对逐点热浴取相应的一格厚顶点边层。每个 \(R\) 先取充分大的有限自由盒，以该盒的物理二点数据归一化；盒极限给指定无限自由态的有限探针与有限竖场。以下动力不等式在这些有限盒上一致，可直接在此顺序取下极限。[严格记录的二点与 Perron 控制](vertical-response.md)

对一般有限铁磁图，(1) 还给出一个割边耦合总强度的反向判据。令 \(J_D=\sum_{e\in D}J_e\)，\(Q\) 为只在一层实际移走这些键的双层平衡态。相对于 \(Q\)，恢复原键所得 \(\nu_\gamma\) 的对数密度比至多 \(2J_D\)。在 \(Q\) 中两层磁化中心化，上述删边图的方差及加任意实场后的同一上界给 \(E_Q\exp(g\eta Y_k^2/4)\le\sqrt2\)，可用一个标准高斯变换积分。故熵变分式给

$$
 \operatorname{Var}_{\nu_\gamma}Y_k
       \le \frac4{g\eta}\left[2J_D+\tfrac12\log2\right],\qquad 0\le\gamma\le1 .
$$

若另有 \(\operatorname{Tr}T^2\le B_0\)，下节在 \(\gamma=1\) 的方差下界给 \(d\ge c_{g,\eta,B_0}(1+J_D)^{-2}\)。这排除了有一致主谱隙、平方迹上界与有界强度平衡割面的铁磁图族中的高斯化。在有界度、有界耦合的树上，若所有 \(\pi_i\le1/2\)，取权重重心的邻接边即给 \(\eta=1/2\)；若某个 \(\pi_i>1/2\)，四点非负核中保留两个重复标记即有 \(d\ge2a_i^2F_i^2>1/2\)。对于原模型的一张宏观立方格面，\(J_D\asymp R^2\)，这个反向估计随尺度衰减。

## 整层条件均值在主方向以外的质量

令 \(X_k=W^{1/2}\sigma^k\) 限于 \(I\)，\(u\cdot X_k=Y_k\)，\(O=X_1\cdot X_2\)，\(L=Y_1Y_2\)。用 \(\nu\) 表示局域耦合 \(e^{\gamma O}\mu^{\otimes2}/Z_{\rm loc}\)，用 \(\nu_0\) 表示秩一耦合 \(e^{\gamma L}\mu^{\otimes2}/Z_{\rm rank}\)。设 \(P\) 是在 \(\nu\) 中冻结一层、刷新另一整层的条件算子，交换两层后作用于同一边际空间。其可逆性由交换对称性给出，且 \(0\preceq P\preceq I\)。确实，未归一化联合核 \(e^{\gamma x\cdot y}\) 各次幂都是张量 Gram 核，得到非负二次型，条件期望给收缩。[整层刷新及其谱](vertical-gaussian.md)

记 \(m=E_\nu(X_1\mid X_2)\)、\(A=E_\nu X_2X_2^{\mathsf T}\)、\(Q=E_\nu X_1X_2^{\mathsf T}\)、\(H=E_\nu m m^{\mathsf T}\)、\(B_0'=E_\nu\operatorname{Cov}(X_1\mid X_2)\)。矩阵 \(A=B_0'+H\)。在任意线性方向上，以 \(P^2\preceq P\) 测试相应 \(X\) 读数有 \(0\preceq H\preceq Q\)。给定 \(X_2\)，第一层的普通磁场为 \(\gamma w_i\sigma_i^2\)。任意场相关比较给 \(0\le (B_0')_{ij}\le T_{ij}\) 逐项成立。它还说明 \((\gamma T X_2)_i-m_i\) 对每个自旋递增，因为条件均值对单个场的导数由原 \(G_{ij}\) 上盖。同时 \(m_i\) 递增。分别用 FKG 与 \(X_{2,j}\)、\(m_j\) 相乘，得到逐项的 \(Q\le\gamma TA,\ H\le\gamma TQ\)。因此

$$
 \operatorname{Tr}Q\le\gamma\operatorname{Tr}(T B_0')
                      +\gamma\operatorname{Tr}(T H)
       \le\gamma\operatorname{Tr}T^2+\gamma\operatorname{Tr}(TQ).
$$

最后一项使用半正定矩阵的迹配对。由 \(T\preceq(1-g)I+g uu^{\mathsf T}\)、\(Q\succeq0\) 得到对所有 \(0\le\gamma\le1\) 的界

$$
 0\le E_\nu(O-L)=\operatorname{Tr}[(I-uu^{\mathsf T})Q]\le B_0/g,
 \qquad E_\nu\|m-uY_2\|^2\le 1+B_0/g .                              \tag{1a}
$$

第二式的垂直于 \(u\) 分量由 \(H\preceq Q\) 上盖。主方向的平方误差是 \(\|(I-P)Y\|^2\le\langle Y,(I-P)Y\rangle\le u^{\mathsf T}B_0'u\le1\)，这里仍用 \(P^2\preceq P\)。同样 \(0\le E_\nu Y_1^2-E_\nu L\le1\)。于是 \(E_\nu O=E_\nu Y_1^2+O_{B_0,g}(1)\)。

令 \(f(v)=\log E_{\mu^{\otimes2}}e^{\gamma[(1-v)L+vO]}\)，\(0\le v\le1\)。凸性及 (1a) 给 \(f'(1)\le B_0/g\)，而 \(f'(0)\ge0\)。后一式可直接将 \(e^{\gamma Y_1Y_2}\) 展开，每项的横向均值分子是 \(\|(I-uu^{\mathsf T})E[X Y^k]\|^2\)。故相对熵的两个方向及配分函数比同时受控，

$$
 0\le\log(Z_{\rm loc}/Z_{\rm rank})\le B_0/g,\qquad
 {\rm KL}(\nu\Vert\nu_0)+{\rm KL}(\nu_0\Vert\nu)
                 = f'(1)-f'(0)\le B_0/g.                              \tag{1b}
$$

右端没有体积因子。以下取 \(1/2\le\gamma\le1\)，\(b=(1-\gamma+\sqrt d)^{-1/2}\)。单源 Lee–Yang 界已给 \(Z_{\rm rank}\asymp b\) 及 \(Z_\gamma^Y=E_\mu e^{\gamma Y^2/2}\asymp b\)，故 \(Z_{\rm loc}\asymp b\)。秩一律下每个单位宽磁化区间的概率至多 \(C/b\)。事实上其第一层边际密度至多 \(e^{\gamma^2Y^2/2}/Z_{\rm rank}\)；在中心为 \(h\) 的单位区间内，\(e^{Y^2/2}\le e^{1/8}e^{hY-h^2/2}\)，原单层的期望至多 \(e^{1/8}\)。对 \(K=\lfloor Y_1\rfloor\)，将 (1b) 的正向相对熵投影到 \(K\)，遂得

$$
 H_\nu(K)\ge\log b-C,\qquad
 E_\nu Y_1^2\asymp b^2,\qquad E_\nu O=E_\nu Y_1^2+O(1).                \tag{1c}
$$

方差下界随 \(b\to\infty\) 从整数熵上界 \(H(K)\le\tfrac12\log[2\pi e(\operatorname{Var}K+1/12)]\) 得到，固定有界 \(b\) 时使用零场耦合单调性。证明上界时取小的固定 \(\epsilon>0\)，\(\alpha=\gamma^2+\epsilon/b^2\)。有 \(E_{\nu_0}\exp[\epsilon Y_1^2/(2b^2)]\le Z_\alpha^Y/Z_{\rm rank}\le C\)。若 \(1-\gamma\ge\sqrt d\)，则 \(1-\alpha\ge(1-2\epsilon)(1-\gamma)\)，原次高斯界给 \(Z_\alpha^Y\le Cb\)。若 \(1-\gamma<\sqrt d\)，高斯变换中对 \(\Delta(h)=h^2/2-\log E_\mu e^{hY}\) 用 \(\Delta(h)\ge qh^2-\log(1+qh^2),\ q=\sqrt{d/3}/2\)。因 \(\alpha\ge1/4,\ \alpha-1\le2\epsilon\sqrt d\)，取 \(\epsilon\) 充分小后积分核至多 \(C(1+qh^2)e^{-qh^2/2}\)，给 \(Z_\alpha^Y\le C d^{-1/4}\asymp b\)。熵变分式与 (1b) 把二次矩上界传给 \(\nu\)。常数可覆盖 \(d\) 有固定正下界的范围。[单源临界二次倾斜与两层标量比较 (3)](vertical-response.md)

这项比较也给出真实整层刷新的创新方差。固定 \(0<\delta<1\)。只要 \(d\) 充分小，在 \(\nu\) 下以至少 \(1-\delta\) 的概率，冻结的第二层 \(\tau\) 满足

$$
 c_\delta\le \operatorname{Var}_\nu(Y_1\mid\tau)\le1,\qquad
 1-\operatorname{Corr}_\nu(Y_1,Y_2)\asymp b^{-2}.                      \tag{1d}
$$

这里第二式为无条件量。秩一律在给定 \(\tau\) 后是 \(\mu_{hY}\)，\(h=\gamma Y(\tau)\)。相对熵链式法则使实际刷新与此条件律的相对熵在 \(\nu\) 的平均至多为 \(B_0/g\)。用 (1c) 与 Markov 不等式，在概率 \(1-\delta\) 的冻结记录上同时有 \(|h|\le K_\delta b\) 及条件相对熵至多 \(K_\delta\)。原单源的 Lee–Yang 乘积 \(E_\mu e^{hY}=\prod_j(1+c_jh^2)\) 给

$$
 0\le1-(\log E_\mu e^{hY})''\le 6h^2\sum_j c_j^2=d h^2/2.
$$

对有界的实源增量积分两次，且 \(db^2\le\sqrt d\)，可知秩一刷新中扣除条件均值的 \(Y_1\) 在上述全部 \(h\) 上一致依分布趋于 \(N(0,1)\)。选 \(\ell_\delta>0\) 充分小，每个宽 \(2\ell_\delta\) 的区间在参照条件律下概率皆小于 \(\exp[-2(K_\delta+\log2+1)]\)。将条件相对熵投影到区间指标，得实际条件律对此区间的概率至多 \(1/2\)。区间取在实际条件均值处即得 \(c_\delta=\ell_\delta^2/2\)，上界由任意场协方差比较。最后 \(\langle Y,(I-P)Y\rangle\le E_\nu\operatorname{Var}(Y_1\mid\tau)=\langle Y,(I-P^2)Y\rangle\le2\langle Y,(I-P)Y\rangle\)，结合 (1c) 得到 (1d) 的相关系数。它测量普通磁化的 Rayleigh 商；在 \(\gamma=1\) 时其他观测量的更慢弛豫仍可能发生。

Perron 权重还满足一条反向限制。在任何 \(b\to\infty\)、\(g\) 有正下界、\(\operatorname{Tr}T^2\) 有上界的有限铁磁图列上，固定 \(\epsilon_0>0\) 后

$$
                      \pi\{i:b F_i\ge\epsilon_0\}
                             \le C_{\epsilon_0} b^{-2}.                  \tag{1e}
$$

确实，对每个固定 \(K_0>0\)，\(\nu_0\) 给 \([K_0b,(K_0+1)b]\) 的第一层磁化概率至少为 \(c_{K_0}>0\)。取其中一个中心为 \(h\) 的单位区间。上式实轴二阶导界给 \(|h-E_{\mu_{hY}}Y|\le d|h|^3/6=o(1)\)，而中心化倾斜律在此范围一致趋于标准正态，所以该单位区间的倾斜概率有统一正下界。用 \(e^{Y^2/2}=e^{hY-h^2/2}e^{(Y-h)^2/2}\) 换回去，配分代价 \(e^{-\Delta(h)}\) 有正下界，因为 \(\Delta(h)\le d h^4/24=O_{K_0}(1)\)。秩一边际中的 \(E_\mu e^{\gamma Y\widetilde Y}\)，以 \(\widetilde Y\) 为独立原读数，与 \(e^{Y^2/2}\) 在该区间的比也有正下界，使用同一四次上界及 \((1-\gamma)b^2\le1\)。每个单位区间遂有 \(\ge c_{K_0}/b\) 的秩一概率。将 (1b) 的反向相对熵投影到上述整个宽区间，得到实际概率也有只依赖 \(K_0,g,B_0\) 的正下界。取 \(K_0=2/\epsilon_0\)。在这个事件内，对于所有 \(bF_i\ge\epsilon_0\) 的点，物理条件均值绝对值至多一，故 \(|m_i-u_iY_2|^2\ge u_i^2 Y_2^2/4\)，用层交换对 \(Y_2\) 取事件。对 (1a) 求和即证 (1e)。

## 原扩散经切面的局域响应

取 \(M=C_1\)、\(V=\operatorname{Var}_\gamma M\)、\(B=E_\gamma(M\mid{\cal O}_D)\)。令 \(P_t\) 为完整双层平稳 Langevin 半群。在一条被读出的水平键 \(e=xy\) 上，

$$
 \partial_e B
     =\sqrt{\beta_c}\operatorname{Cov}_\gamma
        (Y_1,\sigma_x^{k}+\sigma_y^{k}\mid{\cal O}_D)\ \ge0 ,
$$

其中 \(k\) 是割面所在的层。漂移的非对角导数是各格点 \(\operatorname{sech}^2\) 乘上两行非负系数的乘积之和，故单调扩散给 \(\partial_eP_t M\ge0\)。Dirichlet 形式在同一份运行环境中给出正测度

$$
 {\cal J}_D(e,dt)=E_\gamma[(\partial_e B)(\partial_e P_t M)]\,dt,\qquad
 \sum_{e\in D}\int_0^\infty {\cal J}_D(e,dt)
       =\operatorname{Cov}_\gamma(B,M)=V-O_{g,\eta,s}(1).                 \tag{2}
$$

第一式只含被观测键的实际布朗坐标。第二式来自 \(B\) 仅依赖这些行及 (1)。对 \(0\le t\le L\) 的质量等于 \(\langle B,(I-P_L)M\rangle\)。写 \(B=M+(B-M)\)，用 (1)、\(\mathcal E(M)=\tau_a=O(1/\chi_R)\) 及 \(\|(I-P_L)M\|^2\le L\mathcal E(M)\)，该质量至多 \(C[L/\chi_R+\sqrt{L/\chi_R}]\)。故当 \(V\to\infty\) 时，至少半数归一化质量留在

$$
                             t\ge c\chi_R V .                              \tag{3}
$$

在 \(\gamma=1\) 或 \(\gamma=1-\lambda\sqrt d\) 处，若 \(d\to0\) 则 \(V\asymp_\lambda 1/\sqrt d\)。对逐点热浴，把 (2) 的梯度乘积换成相应平稳翻转边的电导及两个单点差分。条件磁化随已读出的割集自旋递增，单调性及同一能量计算仍给出 (2)–(3)。[双层热浴的正翻转记录](vertical-screen.md)

在 \(\gamma=1\) 切面响应还分散到许多独立驱动坐标。严格记录给 \(G(i,j)a_j/F_i\ge c_0\pi_j\) 于 \(I\)。删边层中，对 \(i\in I\)，\(\sum_jG_1(i,j)a_j/F_i\le1-c_0\eta\)，另一层的对应行和至多一。任意起点的第一步即使在 \(I\) 以外，行和仍至多一，以后每个竖键端点都在 \(I\)。在上述交替级数中采用此行和界，得到两层中任一格点 \(x\) 的条件磁响应至多 \(C F_x\)，所有切面外场一致。因 \(F_x\le C\sqrt{h_R}\) 于切面，\(\partial_e B\le C\sqrt{h_R}\)。另有

$$
 \int_0^\infty E_\gamma[\partial_eP_tM]\,dt
   =\operatorname{Cov}_\gamma(z_e,M)
   =\sqrt{\beta_c}\operatorname{Cov}_\gamma(\sigma_x^k+\sigma_y^k,Y_1).
$$

为控制此处完整双层的响应，用上节的逐项矩阵界得 \(A\le T+\gamma TQ,\ Q\le\gamma TA\)。因此 \(Au\le u+\gamma^2 T^2Au\)，\(Qu\le\gamma u+\gamma^2 T^2Qu\)。严格记录的行平方泡给 \((T^2)_{ij}\le C u_i u_j\)，而 \(u^{\mathsf T}A u,\ u^{\mathsf T}Q u\le V\)。由此在整个正平台上 \(\operatorname{Cov}_\gamma(Y_1,\sigma_x^k)\le C F_x(1+V)\)，也适用于 \(\gamma=1\)。每条预设键的 (2) 质量至多 \(Ch_R(1+V)\)。当 \(V\to\infty\)，任意 \(o(h_R^{-1})\) 条预设键承载的归一化质量趋零，包括只保留 (3) 的晚时后。这里 \(|D|\asymp R^2\)，而 \(h_R^{-1}=R^3/\chi_R\)。[严格记录的 \(T^2\) 逐点上界](vertical-gaussian.md)

## 单点刷新读数的四次矩与条件熵

取探针有固定正下界的一枚体窗 \(U\)，\(|U|\asymp R^3\)，在其上 \(w_i\asymp1/\chi_R,\ F_i\asymp\sqrt{h_R}\)。直接读一层在另一层真实背景中的条件均值 \(s_i(\tau)=E_\nu(\sigma_i^1\mid\tau)\)，即 \(m_i/\sqrt{w_i}\)。给定同一 \(\tau\) 独立刷新四次，四份物理自旋在 \(i\) 的乘积无偏测量 \(s_i^4\)。当 \(b\to\infty\)，有

$$
 E_\nu\sum_{i\in U}s_i^4
  =\left(\sum_{i\in U}F_i^4\right)E_\nu Y_2^4[1+O(b^{-1})],
 \qquad \sum_{i\in U}F_i^4\asymp J_R=R^3 h_R^2 .                      \tag{3a}
$$

为证六阶控制，令 \(l_i=(\gamma T X_2)_i\)。\(l_i-m_i\) 与 \(m_i^5\) 均为递增奇函数，故 \(E m_i^6\le E l_i m_i^5\)，Hölder 给 \(\|m_i\|_6\le\|l_i\|_6\)。非负线性探针 \(l_i\) 在零场双层态的六阶矩至多为其方差立方的 15 倍。逐项 \(Q\le\gamma T^2+\gamma^2 T^2Q\)，用 \(T^2\le Cuu^{\mathsf T}\) 的逐项界和上节的 \(Qu\le C(1+V)u\) 得 \(Q_{ij}\le C(1+V)u_i u_j\)，继而 \(H\le\gamma TQ\) 给相同上界。由 \(A=B'_0+H\) 得 \((TAT)_{ii}\le(T^3)_{ii}+C(1+V)u_i^2\le C(1+V)u_i^2\)。因而 \(E|s_i|^6\le C F_i^6 b^6\)，\(F_iY_2\) 由零场双层的同一矩界也满足此式。另一方面 (1a) 给 \(\sum_{i\in U}E|s_i-F_i Y_2|^2\le C\chi_R\)。用四次幂之差的因式分解及 Cauchy–Schwarz，对四次矩和的绝对误差得 \(C(\chi_R R^3 h_R^3 b^6)^{1/2}=C J_R b^3\)。主项至少为 \(c J_R b^4\)，得到 (3a)。

每处的微观条件熵亦可量化。单个原自旋在双层边际中公平，故 \(I_\nu(\sigma_i^1;\tau)=E_\nu j(s_i)\)，其中 \(j(x)=[(1+x)\log(1+x)+(1-x)\log(1-x)]/2\)。有界度、固定耦合及 \(\gamma w_i\le1\) 给一致有限能量 \(|s_i|\le\tanh(6\beta_c+1)<1\)。在这个区间 \(j(x)-x^2/2\) 与 \(x^4\) 双边可比。因此在 \(\gamma=1,\ d\to0\) 时

$$
 \sum_{i\in U}\left[I_\nu(\sigma_i^1;\tau)-\tfrac12E_\nu s_i^2\right]
           \asymp J_R/d .                                               \tag{3b}
$$

该和中的每项属于同一冻结层，每个位置都可用重复的实际单层刷新估计。下一节给完整系统的互信息；共享背景中的许多单点观测重复携带共同磁化的信息。

在这枚体窗 \(\pi(U)\ge c\)，且 \(F_i\asymp\sqrt{h_R}\)。由 (1e) 必有 \(h_R b^2\to0\)，因而在 \(\gamma=1\) 时 \(d/h_R^2\to\infty\)。对有限能量区间作 \(j(x)-x^2/2=x^4/12+O(x^6)\) 的一致展开，由前述六阶控制，(3b) 左边实际等于

$$
 \frac{1+O(b^{-1}+h_R b^2)}{12}
       \left(\sum_{i\in U}F_i^4\right) E_\nu Y_2^4 .                    \tag{3c}
$$

这里的反向限制只排除 \(d\) 与单点响应四次幂 \(h_R^2\) 同阶；\(\sum_{i\in U}F_i^4\) 中有 \(\asymp R^3\) 个格点。大量局域熵项与联合熵之间的差仍允许 \(d\) 随尺度下降。

## 两个切面随时间共享的信息

在严格记录 \(d\to0\) 上取 \(1/2\le\gamma\le1\)。两张预定分离切面分属不同副本，分别在时刻 \(0,t\) 读取。对于上述 Langevin 键坐标，或实际双层逐点热浴中的顶点边层，均有

$$
 I({\cal O}_{D_1}(0);{\cal O}_{D_2}(t))
        \ \ge\ \log b-\frac12\log(1+t/\chi_R)-C.                          \tag{4}
$$

设 \(K=\lfloor M(0)\rfloor\)。物理热浴中由 (1c) 有 \(H(K)\ge\log b-C\)；Langevin 中 \(C_1=Y_1+\xi_1\)，两个整数部分之差有一致有界的二阶矩与熵，同一下界成立。给定第一张切面，用其条件均值的整数部分预测 \(K\)，由 (1) 得到有界均方误差。第二张切面在时刻 \(t\) 用此法预测 \(M(t)\)，而 \(E|M(t)-M(0)|^2\le2t\mathcal E(M)\le Ct/\chi_R\)。一个整数误差 \(N\) 的熵至多 \(\frac12\log[2\pi e(\operatorname{Var}N+1/12)]\)，证明时加独立均匀半单位噪声再使用高斯最大熵。分别以这两项上盖 \(H(K\mid{\cal O}_{D_j})\)，由 \(I(A;B)\ge H(K)-H(K\mid A)-H(K\mid B)\) 得 (4)。特别地，在 \(\gamma=1,\ t=O(\chi_R)\) 两张切面间有 \(\frac14\log(1/d)-O(1)\) 的互信息。

同时读取时还能辨认首项的全部来源。记原单层二次倾斜为 \(\widetilde\mu_\gamma\propto e^{\gamma Y^2/2}\mu\)。由 (1a)–(1c)，与二次倾斜乘积的相对熵满足

$$
 \begin{aligned}
 I_{\nu}(\sigma^1;\sigma^2)
  &\le {\rm KL}(\nu\,\Vert\,\widetilde\mu_\gamma^{\otimes2})\\
  &=\gamma E_{\nu}O-\gamma E_{\nu}Y_1^2
                   +2\log Z_\gamma^Y-\log Z_{\rm loc}\\
  &\le \log b+C .                                                       \tag{5}
 \end{aligned}
$$

同一时刻两组水平键行在给定自旋后各自仅对本层施加独立高斯观测。数据处理把 (5) 传给不同副本的两张 Langevin 切面，读取物理自旋时直接投影即可。故在 \(t=0\)，(4) 与全层上界仅差 \(O(1)\)。有限盒的 (5) 也从上控制无限自由态中任何有限读数的互信息，通过有限自旋边际及条件独立的高斯观测取极限即可。时滞下界只用两个单时刻的条件误差和实际动力能量。

第一层的切面还可压缩成一个整数。对物理顶点边层取 \(K_1=\lfloor E(Y_1\mid {\cal O}_{D_1})\rfloor\)。它与 \(\lfloor Y_1\rfloor\) 的整数差二阶矩有界，故 \(H(K_1)\ge\log b-C\)。第二层切面同样把 \(K_1\) 预测到有界整数误差，于是 \(H(K_1\mid\sigma^2)\le C\)。因 \(K_1\) 是第一层的函数，(5) 与互信息链式法则给 \(I(\sigma^1;\sigma^2\mid K_1)\le C\)。采用 Langevin 键行时，分别把本层切面坐标附在两层的完整自旋读数上。条件于两份自旋的独立观测保持两组完整记录间的互信息，取 \(K_1=\lfloor E(Y_1\mid z_{D_1})\rfloor\) 得同一结论。这个单层局域整数可以承载全部发散部分。

在一串无界的严格记录上，只要两张相隔切面在 \(\gamma=1\) 的同时互信息有统一上界，(4) 便给这串尺度上原单层 Binder 缺口的严格正下界。上界 (2) 的晚时总质量也足够。原三维模型是否满足这样的上界仍待证明。
