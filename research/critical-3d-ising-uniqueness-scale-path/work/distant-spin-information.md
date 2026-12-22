# 远处全部自旋能分辨多少精确磁化信息

固定不交锐盒 $Q_1,\ldots,Q_d$ 于原点附近，$M_R$ 为原归一化磁化向量，$p_R(y)=\Pr(M_R=y)/(2b_R)^d$。在同一临界构形上读取以原点为心、格点半宽 $S$ 的立方外的**全部**自旋，记其生成的 $\sigma$ 域为 $\mathcal E_S$，条件格点密度为 $k(y)$。写 $q_r=r^{-3}\sum_{|x|_\infty\le r}G(x)$、$\eta=q_S/q_R$。当 $S\ge L_0R$、$R$ 充分大时，有 $\eta\le C R/S$；下式中取 $L_0$ 足够大。对任何多重指标 $\alpha$、步长 $2b_R$ 的前向差商，
$$
 \left\|\sup_y|\Delta^\alpha(k-p_R)(y)|\right\|_{L^2(\mathcal E_S)}
 \le C_\alpha\sqrt\eta\,[1+|\log\eta|]^{5(d+1+|\alpha|)/2}.       \tag{1}
$$
在任一固定紧集内的每个允许精确磁化值 $y$，给定 $M_R=y$ 后整个外部自旋律相对于原外部律的 $\chi^2$ 散度至多
$$
 C_{Q,T}\,\eta[1+|\log\eta|]^{5(d+1)},\qquad |y|\le T.             \tag{2}
$$
这允许用任意依赖格距和 $y$ 的显微观测解读外部。对全部读数同时取平均，记 $\beta_R(S)$ 为 $M_R$ 与整个 $\mathcal E_S$ 的联合律和两边缘乘积的总变差，则
$$
  \beta_R(S)\le C\sqrt\eta\,[1+|\log\eta|]^{(6d+5)/2}.              \tag{3}
$$

## 原边界条件和双重 Fourier 估计

令 $U$ 分别为 $E[\cos(v\cdot M_R)\mid\mathcal E_S]$ 或相应的正弦，$V=E[\sum_j |v_j|M_{R,j}\mid\mathcal E_S]$。在两个有序外部边界之间耦合内部自旋，磁相位的实部或虚部变化由线性正包络的增量上盖。故 $V\pm U$ 都递增；其协方差非负给 $\operatorname{Var}U\le\operatorname{Var}V$。六面原反射屏蔽将后者盖在正包络与六个镜像的协方差之和的常数倍以下。每对像点相隔 $\asymp S$，逐点核至多 $Cq_S$，由 MMS 与固定倍率的磁化率比较；原正包络的系数和至多 $C|v| b_R R^3\le C|v|/\sqrt{q_R}$。因此
$$
 \|E[e^{iv\cdot M_R}\mid\mathcal E_S]-E e^{iv\cdot M_R}\|_2
          \le C |v|\sqrt\eta .
$$
所用的是[原六面预测定理 (18)–(18b)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/reflected-current-screen.md)及[滑动磁化率与归一化](localized-perturbation.md)。

在整个奇偶对偶基本域上，另有 $C e^{-c |v|^{2/5}}$ 的 $L^2$ 上盖。[盒芯外全部自旋的条件 Fourier 估计](exterior-magnetic-density.md)给条件特征函数模的 $L^1$ 衰减；条件期望缩小到 $\mathcal E_S$，绝对值又至多一，故可取平方根并调整常数。反演格点密度，差商乘子的模至多 $|v|^{|\alpha|}$。先取格点上确界再用 Minkowski，在 $|v|\le C'(1+|\log\eta|)^{5/2}$ 内用第一界，外面用第二界，即得 (1)。即使该截止超过实际基本域也适用。

Bayes 公式使整份外部后验对于原外部的密度精确等于 $k(y)/p_R(y)$。取 (1) 的零阶，并用[精确格点密度的共同紧集下界](positive-box-sector.md)，得到 (2)；若直接保留分母，任意 $p_R(y)>0$ 处都有右边常数换成 $C/p_R(y)^2$ 的版本。(3) 在 $|y|\le C'\sqrt{1+|\log\eta|}$ 内由 (1) 对格胞体积求和，在其外对两份分布用原边缘的共同次高斯尾。

特别，在同一原自旋构形的 $n$ 个远隔区域各读取一组固定盒，区域可用不同半径和整数平移。若第 $i$ 组半径为 $R_i$，此前全部读数落在其半宽 $S_i$ 的外部，联合律与 $n$ 组实际边缘的乘积总变差至多为 (3) 对 $i=2,\dots,n$ 的和。逐次将第 $i$ 组与前组解耦即可。这个结论也允许 $n$ 随格距增长，只要该和趋零。

## 二值观测的指数

若一条原磁切线的协方差为 $A|x|^{-2\Delta}$，其中 $0<2\Delta<3$，可直接读出整个远外部对一个局部比特的互信息阶。只规定协方差的齐次性。选一枚原点附近的固定立方 $Q$，写 $M=X(1_Q)$。给定构形，以 $(1+\frac12\sin(tM))/2$ 的概率输出 $B=1$，否则输出 $B=-1$，$t>0$ 为固定小数。$\mathcal F_L$ 由宏观半宽 $L$ 外的全部紧支光滑磁场读数生成，则
$$
 c_{Q,t} L^{-2\Delta}\le I(B;\mathcal F_L)\le C_{Q,t} L^{-2\Delta},
 \qquad L\gg1 .                                                       \tag{4}
$$
整个锐盒读数与外场的总变差关联也介于 $c L^{-\Delta}$ 和 $C L^{-\Delta}(1+\log L)^{(6d+5)/2}$ 之间（取一盒或包含该盒的固定阵列）。这里比较的对象都属于同一条连续场律。

确实，有限格距的六面屏蔽可在每个固定 $L$ 先用六项真实像对协方差再取极限。对远外部有界连续柱函数作对偶，继而以 $L^2$ 稠密性扩至全部 $\mathcal F_L$，得
$\operatorname{Var}(E[\sin(tM)\mid\mathcal F_L])\le C t^2 L^{-2\Delta}$。平移格点镜面时的舍入用锐盒 $L^2$ 逼近。相同做法直接在切线上给 (1)–(3) 的 Fourier 反演，其中 $\eta$ 换成 $L^{-2\Delta}$，无须把一个固定子列延伸到任意移动的 $L$。二值对称边缘及有界条件偏置使互信息与该条件均值的方差相差固定乘数。

为得下界，在距原点 $3L$、整个处于远外部的边长 $L$ 的盒中读 $Z=L^{\Delta-3}X(1_{Q_L})$。齐次核给 $E[MZ]\asymp L^{-\Delta}$，两边各自方差有固定上界。对小而固定的 $t$，
$$
 E[\sin(tM)\sin(tZ)]=t^2 E[MZ]+O(t^4 E[MZ]).
$$
这条相对误差一致于 $L$。对零场奇次正磁窗 $M^{2j+1} Z^{2k+1}$ 用铁磁 Wick 上界，每个配对至少一条跨边。抽出一条 $E[MZ]$，其余 $j+k$ 条边均有固定上界；乘配对数 $(2j+2k+1)!!$ 后对两个正弦级数作绝对求和，$j+k\ge1$ 的项在充分小的 $t$ 共计 $O(t^4 E[MZ])$。所有窗正，GKS 保证逐项取绝对值的界可用。由此对偶总变差至少 $c_t L^{-\Delta}$，而互信息通过 Pinsker 至少为该量的常数倍平方。$Z$ 的锐边可用全在外部的光滑窗逼近。故所有高阶磁关联均可随切线变化时，一个弱二值磁观测的真实远场信息仍有上述双侧幂律。
