# 用原临界 Ising 层产生位移 Green 函数

在任一给定的原磁矩收敛子列上，可以只用原临界 Ising 自旋作辅助层，得到一个空间局部的对称张量，对同一原磁场实现所有一次平移 Ward 接触。主层读数是原来的自旋，其完整边缘律在每个格距都精确等于原 Gibbs 律。先从另一份原临界模型局部提取 Coulomb **交叉二点核**，再让一个随机位置的局部耦合将这个核与主层的精确磁接触相乘。返回单层后所得代表的空间支撑和被截去的响应均可计算。

## 同一原模型中的低质量槽

用 $K_R=\chi_R^{-1}\sum_vG(v)\delta_{v/R}$、$d_R=A_R/R^3=\chi_R/A_R$。任一实际极限满足 $K=c_0\delta_0+\int Y_m\rho(dm)$，$Y_m(x)=e^{-m|x|}/(4\pi |x|)$。先取一条辅助磁子列，其非零传播谱含零于支撑，即 $0<\rho([0,s])<\infty$ 对每个 $s>0$ 成立。它可以是一条非 Gaussian 子列。

这样的**原格尺度**确实存在。由[原临界磁化率下界][critical] $\chi_N\gtrsim N^{4/3}$，固定 $0<q<4/3$，对每个 $N$ 选整数 $S\ge N$ 使 $\chi_S/S^q$ 在 $[N,\infty)$ 最小。对每个固定 $r\ge1$，有 $\chi_{\lfloor rS\rfloor}/\chi_S\ge(\lfloor rS\rfloor/S)^q$。提取磁矩子列，盒边界不带极限质量，故 $K(r[-1,1]^3)\ge r^q$。若传播谱有正隙或为空，则全空间协方差总质量 $c_0+\int m^{-2}\rho(dm)$ 有限，因为 $\int(1+m^2)^{-1}\rho(dm)<\infty$。这与盒质量发散矛盾。此选择仅为产生交叉核，不给磁场指定临界指数。[原协方差质量表示][mass]

在辅助层的尺度 $S$ 上，对任意紧支光滑测试 $b$ 使用[原格谱滤波及单点得分][filter]。取
$$
 e_s(m)=\mathbf1_{[0,s]}(m)/\rho([0,s]),\qquad C_s=\int e_s(m)Y_m\rho(dm).
$$
于是 $0\le Y_0(x)-C_s(x)\le s/(4\pi)$ 对 $x\ne0$。给定 $s$、修正半径 $\eta$ 及拟合精度，按该稿选多项式 $P(-m^2)$ 逼近 $e_s$ 于指数加权的 $L^2(\rho)$，取 $B=\xi_\eta[P(-\Delta)K-C_s]$，$\xi_\eta=1$ 于半径 $\eta$，支撑在 $2\eta$ 球。令
$$
 U_S(b)=X_S(P(-\Delta)b)-E_S(B*b),\qquad
 E_S(g)=d_S\sum_w g(w/S)\frac{\xi_w-m_w}{1-m_w^2}.
$$
$\xi_w$ 是辅助层磁自旋，$m_w$ 是其原邻居条件均值。该槽关于辅助自旋翻转为奇，空间支撑至多扩到 $\operatorname{supp}b$ 的 $2\eta+1/S$ 邻域。它与一个**未平滑原自旋**的公式在每个格距精确成立，
$$
 d_S^{-1}\langle U_S(b)\xi_z\rangle
 = [K_S*P(-\Delta)b-B*b](z/S)=:V_S(b;z/S).                         \tag{1}
$$
最右边同时定义物理点上的光滑延拓。其一项由平移不变性给出，另一项是精确条件积分。沿固定阶段取极限，所得核为 $C_s+(1-\xi_\eta)[P(-\Delta)K-C_s]$ 与 $b$ 的卷积。离开 $\eta$ 球的误差可任意小，球内反项包括原点接触。对近似误差与 $Y_0-C_s$ 都可把导数移到 $b$。在固定紧集、测试球和有限导数阶数上，依次提高拟合精度并令 $s,\eta\downarrow0$，再取缓慢格点台阶，得到 $V_S(b;\cdot)\to Y_0*b$ 的局部 $C^k$ 收敛。$U_S$ 本身的普通方差无需收敛。

## 仅在一个格点耦合的正模型

主层自旋记 $\sigma$，尺度为 $R$，其它三层 $\xi^\nu$ 的尺度为 $S$。若主子列本身的传播谱含零于支撑，所有层可以同取 $S=R$。对任意另给定的主子列，取上节已选的辅助尺度 $S=S(R)$ 趋于无穷，令两格网同处于物理空间。选 $S$ 足够大以满足每阶段拟合，并使 $R/S\to0$。令 $z(y)$ 是离 $Sy/R$ 最近的辅助格点；同格网时就是 $y$。这只需 $O(1/S)$ 的物理位移。所有层都取原三维最近邻临界零场自由律。

写 $D_\nu\sigma_y=(\sigma_{y+e_\nu}-\sigma_{y-e_\nu})/2$，令
$$
 J_{y,\nu}=D_\nu\sigma_y\,
       \frac{\sigma_y-m_y}{1-m_y^2},\qquad
 m_y=\tanh(\beta_c\sum_{v\sim y}\sigma_v).
$$
在物理半径趋于无穷的有限主格盒 $\Lambda_R$ 均匀选择一点 $Y$。给定 $Y=y$，将四层乘积律乘以
$$
               1+\alpha\sum_\nu J_{y,\nu}(\sigma)\xi^\nu_{z(y)} ,
               \qquad 3\alpha\|J\|_\infty<1 .                         \tag{2}
$$
这是一个严格正的局部耦合，其归一化常数为一。给定全部主自旋，对辅助层平均即得一；给定全部辅助层，对主层在 $y$ 条件积分也得一。故即使给定标记位置，主层仍是原 Gibbs 律，三个辅助层的联合边缘仍是独立原 Ising 律。生成主层后还可仅在 $y$ 将其原条件 Bernoulli 权乘以 (2) 重抽，这给出同一联合测度。随机标记是全盒抽取的一个位置。

测试对称 $H$ 时，置 $b_{H,\nu}=-2\partial_i H_{i\nu}+\partial_\nu\operatorname{tr}H$，定义
$$
       T_R(H)=\frac{R|\Lambda_R|}{\alpha d_S}
                           \sum_\nu U_S^\nu(b_{H,\nu}).               \tag{3}
$$
同一张量用于全部磁阶。它是对辅助局部场作对称梯度并减去对角散度，迹系数及归一化如式，额外恒等守恒改进取零。其格点支撑只读 $H$ 支撑的收缩邻域，均值为零。因不同辅助层独立且各槽为奇，给定全部主层自旋的期望**精确**为
$$
 \mathbb E[T_R(H)\mid\sigma]
     =R\sum_{y\in\Lambda_R,\nu}J_{y,\nu}(\sigma)
                                     V_S(b_{H,\nu};z(y)/S).            \tag{4}
$$
无需辅助四点控制。体积倍率抵消标记落在每个点的稀有概率，结论限于一次混合插入。

等价地可以取消全局标记约束。为每个 $y\in\Lambda_R$ 各配三份独立的原临界 Ising 层，仅在 $y,z(y)$ 乘一个 (2)；给定主层，逐组积分使所有因子的乘积仍归一，主层律依然精确不变。将 (3) 中 $|\Lambda_R|U_S^\nu$ 换为各组 $U_S^{y,\nu}$ 的总和便精确得到 (4)。这个版本所有耦合均为有限程，代价是随主格盒体积增长的辅助层数。两版一次混合响应完全相同。

## 完整接触与返回代价

给定紧支外磁窗 $f_j$ 和 $H$，(4) 中的单点条件积分只在磁窗覆盖的点有贡献。把 $D_\nu$ 从自旋移到 $f_j V_S$，并用[全磁阶的原接触公式][contact]控制标签重合，误差为 $O(R/\chi_R)$ 乘固定测试界。采用不同格网时，先将 $z(y)/S$ 处的采样换成光滑延拓在 $y/R$ 的值。一阶格点差分经 $R$ 放大后的误差至多 $C R/S$，可将辅助尺度选到在每阶段测试球上趋零；同格网时没有该项。对固定 $H$ 和任意有限磁阶，遂有
$$
 \lim\mathbb E\left[T_R(H)\prod_a X_R^0(f_a)\right]
 =-\sum_a M_n(f_1,\ldots,\nabla\!\cdot(f_a V_H),\ldots,f_n),\qquad
 (V_H)_\nu=Y_0*b_{H,\nu}.                                            \tag{5}
$$
各测试的局部半范数界和缓慢台阶可按磁阶、紧集、所需导数阶递增而同时选定，核定理给一次混合分布。$H=\mathrm{sym}\,\nabla h$ 时 $b_H=-\Delta h$、$V_H=h$，故 (5) 给出含重叠源的完整平移 Ward。这里的磁腿从头到尾都是主层未经改动的读数。与[高斯位移模型](gaussian-displacement.md)相比，所用传播二点由原临界 Ising 层的低质量槽产生，不要求有 Gaussian 磁子列。

最后取两个分离磁窗及仅移动第一窗的紧支无散度 $h$，使应变远离两窗。若从 (4) 仅保留在应变区 $o(R)$ 格邻域中的 $J_y$，其与这两个磁窗的期望在所有充分大的 $R$**精确为零**。原二点有非零 Yukawa 部分时，可选两窗使 (5) 的接触严格非零。因此从纯临界 Ising 的扩充模型去掉辅助层仍有一个可测的长程代价。这个构造获得了原磁边缘、终端局部性和全阶 Ward；条件投影 (4) 的空间支撑阻碍其给出单份原自旋的局部应力。

[critical]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md
[mass]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/radial-mass-representation.md
[filter]: https://github.com/TheorySwampland/ising-model-cache/blob/51699a138d09e91f6fd84085df6762a297e4b123/research/critical-3d-ising-stress-renormalization/work/spectral-contact.md
[contact]: https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md
