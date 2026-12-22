# Newton 端点的排除与易感率的尺度振荡

取三维最近邻精确临界、零场、无限体积自由态。记 $q(R)=G(Re_1)$、$Q_R=[-R,R]^3$、$\chi_R=\sum_{Q_R\cap\mathbb Z^3}G$。整个正则变化分支 $q(R)=R^{-1}\ell(R)$、$\ell$ 正慢变，与本单元的条件非高斯定理及已有 Newton 刚性合在一起即被排除。若最慢指数 $p_*=\liminf[-\log q(R)]/\log R$ 仍为一，则必有 Newton 自由场切向和连续统多个二点不同的切向。这些结论使用本批已写出的条件定理，其独立复核状态见[单元状态](../output/status.md)。

## 原磁场的 Newton 刚性

任一实际场切向，只要其**完整**协方差为 $C(x)=a/|x|$、$a>0$，便是相应的无质量 Gaussian free field。取一个坐标反射 $\vartheta$，$g$ 紧支撑在严格正半空间。两反射支撑分离，Newton 核在其差集调和，故单磁 OS 范数 $\|\Phi(\Delta g)\|_{\rm OS}^2=0$。与正半空间三磁多项式配对，给出在一端与另外三端分居镜面两侧的开组态上 $\Delta_1 S_4=0$。实际 Ising 分离矩已由坐标与面对角镜的严格切割证明实解析，四个有序互异点的组态空间连通，故这个方程处处传到分离组态。整个推导只需该原场已有的反射正性和分离解析性。[原 Euclidean 零向量及四点引理，式 (30)–(33)](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md#coulomb-covariance-forces-a-gaussian-ising-tangent) · [分离矩的镜面解析性](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md)

固定互异的 $x_2,x_3,x_4$。连通四点 $U_4$ 在第一变量除这三点外调和，且真实电流换源给

$$
 0\le -U_4\le 2\min\{C_{12}C_{34},C_{13}C_{24},C_{14}C_{23}\}.       \tag{1}
$$

每一可能碰撞处都可取避开该磁对的一项，故三个有界调和奇点可去。在无穷远 $U_4=O(|x_1|^{-1})$，Liouville 定理给 $U_4=0$。无接触的两点 Wick 上盖排除碰撞对角的矩质量。原 Ising 高阶 Wick 缺额由一枚负四点乘其余配对之和控制，遂得全部 Wick 矩及场律。该结论直接适用于严格 SQ 的真实场切向。高点 Lorentz 协变或 Wightman 场的重构均无需作为前提。[Aizenman，定理 5.4 与命题 7.2](https://arxiv.org/html/2112.04248)

## 正慢变振幅不能发生

若 $q(R)=R^{-1}\ell(R)$，MMS 和 Potter 估计给 $\chi_R\asymp R^3 q(R)$，而 $G(\lfloor Rx\rfloor)/q(R)$ 在穿孔紧集相对紧。每个极限径向，其轴值由正则变化确定为 $1/|x|$。任取 $0<\eta<1$，原点半径 $\epsilon$ 内的归一质量按格壳求和至多 $C\epsilon^{2-\eta}+o_R(1)$。因而整个协方差就是 Newton 核，且 $\chi_R/(R^3q(R))\to\int_{Q_1}|x|^{-1}dx$。固定光滑方差规范仅再乘固定正常数。上一节使每个实际场切向都是 GFF。另一方面，此二点满足本批定理 $p=1$ 的全部条件，必有非高斯场切向。两结论矛盾。慢变因子的衰减速率和轴线和是否收敛均不进入这项排除。[所有切向的二点径向性](positive-shell-jump.md#原两点的径向表示) · [首阶 Wick 迹的 Newton 端点](first-order-wick-trace-fusion.md) · [弱尺度充分条件，式 (1)](weak-scale-wick-amputation.md)

更一般地，所有二点切向均为完整 Newton 核亦不可能。按易感率使切向在 $Q_1$ 的质量为一，记 $M(s)=C(Q_s)$。沿同一子列 $\chi_{\lfloor sR\rfloor}/\chi_R\to M(s)$。若所有切向 Newton，则 $M(s)=s^2$，尤其全尺度 $\chi_{2R}/\chi_R\to4$。这已严格超过非高斯充分条件的 $2^{3/2}$，而 Newton 刚性又使全部场切向高斯。反过来，只要一条子列的翻倍比趋四，正质量表示的等号情形就给这条子列的完整 Newton 场。具体地，可能的接触质量为 $c$，径向质量谱为 $\nu$，吸收固定 Fourier 常数后

$$
 T(s):=\frac{M(s)}{s^2}=\frac{c}{s^2}
       +\int_{[0,\infty)}\!\int_{Q_1}
          \frac{e^{-ms|u|}}{|u|}\,du\,\nu(dm),\qquad T(1)=1.         \tag{2}
$$

$T(2)=1$ 仅在 $c=0$ 且 $\nu$ 支撑于零质量时成立。由此对实际模型无条件有 $\limsup_R\chi_{2R}/(4\chi_R)\le1$ 及 $\liminf_R\chi_{2R}/(4\chi_R)<1$。[单次翻倍饱和，式 (18)](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md#one-scalar-saturation-determines-the-field-limit) · [原易感率增长的非高斯充分条件，式 (1)](stieltjes-four-leg-growth.md)

## 最慢指数为一时的两个尺度

设 $p_*=1$，置 $b_R=\chi_{2R}/(4\chi_R)$。已知有在一列截止处占比趋一的实际 Newton 尺度，故 $\limsup b_R=1$。定义模型常数 $\delta=1-\liminf b_R>0$。取 $R_j$ 使 $b_{R_j}\to1-\delta$，再取场与协方差共同收敛的子列。在这一枚实际切向上，(2) 的 $T$ 递减、凸，且 $T(2)=1-\delta$。任意固定 $s>1$ 同时有

$$
 \lim_{j\to\infty}\frac{\chi_{\lfloor sR_j\rfloor}}{s^2\chi_{R_j}}
      =T(s)\le1-\delta\min(s-1,1).                                   \tag{3}
$$

在 $1\le s\le2$ 使用连接两个端值的弦，在 $s\ge2$ 使用单调性。对 $0<s<1$ 同一凸性给 $T(s)\ge1+\delta(1-s)$。另一条 Newton 子列上所有这些正规化比都趋一。若另作全部切向 Gaussian 的反设，增长定理还给 $\delta\ge1-2^{-1/2}$。一般的 (3) 不需要该反设。[最慢指数一的原 Newton 窗](coulomb-scale-selection.md) · [平方可积与不可平方可积的复返分支](irregular-wick-amputation.md)

事实上，整数半径的 $b_R$ 的全部极限值恰为 $[1-\delta,1]$。MMS 给 $\chi_{R+1}-\chi_R\le C R^2 q(R)\le C\chi_R/R$，且 $\chi_{2R}/\chi_R$ 由滑动红外界统一有界，故 $|b_{R+1}-b_R|\le C/R$。在任意大的近下端和近上端半径之间取首次越过所定阈值的位置，即得每个中间值的实际趋近子列。紧性把它提升为场切向，不同翻倍比给出互异的两点协方差，即使改回题面方差规范，立方体质量之比仍能区分它们。这证明 $p_*=1$ 时存在连续统多个协方差切向，其中饱和端点为 Newton GFF。其它切向的场律还需各自的高阶判据。
