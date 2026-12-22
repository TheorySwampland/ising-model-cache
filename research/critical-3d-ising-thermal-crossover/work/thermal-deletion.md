# 流簇的两点占据与热响应

沿用[删除公式](current-deletion.md)。在 $\beta<\beta_c$ 以 $G(0,b)/\chi$ 抽端点 $b$，再抽源为 $\{0\}\triangle\{b\}$ 与空集的两份零场流，$C$ 为联合图的原点簇，记总期望为 $\mathbb E_*$。写 $\delta_C G(i,j)=G(i,j)-G^{\setminus C}(i,j)$，删后图的核在被删端点取零，$\mathcal V(C)=\sum_{ij}\delta_C G(i,j)$，有 $\mathbb E_*\mathcal V(C)=D/(2\chi)$。以下估计均在同温度的原模型中。

## 精确的占据差额

每个固定位移 $d$ 都满足
$$
 \mathbb E_*\sum_i{\bf1}_{i,i+d\in C}
 +\mathbb E_*\sum_i[\delta_C G(i,i+d)]^2=2\chi G(0,d).               \tag{1}
$$
因此 $\mathbb E_*|C|=\chi$、$\chi^2\le \mathbb E_*|C|^2\le2\chi^2$，特别是 $\Pr_*(|C|\ge\chi/2)\ge1/8$。对 (1) 求和，二阶矩与上界 $2\chi^2$ 的差恰是 $\mathbb E_*\sum_{ij}(\delta_C G(i,j))^2$。

在有限图中先固定源端 $a,b$，写 $\mathbb E_{ab,0}$ 表示此时的流平均。对不同的 $i,j$ 各加一个场，记其双曲正切为 $t,s$，$k=G(i,j)$。将[固定外场的分量分解 (3)](current-deletion.md)乘去分母后，再除去 $\cosh^2(h_i)\cosh^2(h_j)$。所得等式的左端为
$$
 (G(a,b)+ts\langle\sigma_a\sigma_b\sigma_i\sigma_j\rangle)(1+ts k)
 -(tG(a,i)+sG(a,j))(tG(b,i)+sG(b,j)).
$$
右端为 $G(a,b)$ 乘以下量的流平均：
$$
 (1-t^2)^{{\bf1}_{i\in C}}(1-s^2)^{{\bf1}_{j\in C}}
                 (1+ts\, G^{\setminus C}(i,j))^2 .
$$
比较 $t^2s^2$ 系数，得 $k\langle\sigma_a\sigma_b\sigma_i\sigma_j\rangle
=G(a,b)\mathbb E_{ab,0}[{\bf1}_{i,j\in C}+(G^{\setminus C}(i,j))^2]$。又由同一恒等式的 $ts$ 系数（或极化删除公式）有 $2G(a,b)\mathbb E_{ab,0}\delta_C G(i,j)=-u_4(a,b,i,j)$。代入上式，四点截断项消去：
$$
 G(a,b)\,\Pr_{ab,0}(i,j\in C)
 +G(a,b)\mathbb E_{ab,0}[(\delta_C G(i,j))^2]
 = k[G(a,i)G(b,j)+G(a,j)G(b,i)].                                   \tag{2}
$$
$i=j$ 时两项都等于 $G(a,i)G(b,i)$，即带一个标记顶点的换源式。其余重合标号无需改动。固定四端作自由盒耗尽，用删除公式中的流簇紧性；取 $a=0, j=i+d$ 并在 $b,i$ 上求和。所有项都非负，平移不变性给出 (1)。

对任意位移集 $I$，令 $v_I=\sum_{d\in I}G(0,d)$、$k_I=\sup_{d\in I}G(0,d)>0$。有
$$
 \frac{D}{2\chi}\ \ge \frac{2\chi v_I-\mathbb E_*\sum_{d\in I}\sum_{i\in\mathbb Z^3}
             {\bf1}_{i,i+d\in C}}{k_I},                               \tag{3}
$$
这是 $0\le\delta_C G(i,i+d)\le k_I$ 和 (1) 的直接结果。例如若在同温度列上 $z=\chi/u_r\ge c$，某一固定比例宏观环 $I=\{ar\le |d|_\infty\le br\}$ 承担 $v_I\ge c\chi$，则 MMS 给 $k_I\le C_a u_r/r^3$（用一个固定小倍数的内球求和）。一旦该环的实际簇点对数均值低于 $2\chi v_I$ 一个固定比例，就有 $A\ge c'>0$。反之若 $A\to0$，这类环上的实际占据与 $2\chi v_I$ 的比值必须趋于一。这个检验只读单个原零场源簇的内部点对分布。

还有一个只需总簇体积的检验。若某列满足 $\mathbb E_*|C|^2\le(2-\eta)\chi^2$，取任意 $L\ge2$ 使 $\sum_{Q_L}G(0,d)\le\eta\chi/4$。由 (1)，$Q_L$ 内的总差额至多 $\eta\chi^2/2$，故其外至少留有 $\eta\chi^2/2$。MMS 和内球计数给 $\sup_{d\notin Q_L}G(0,d)\le C\chi/L^3$。由 (3)，得 $D\ge c\eta\chi^2L^3$。因此只要这个低分位半径可取为 $r$ 的固定比例且 $z$ 有正下界，上述二阶矩的严格差距就推出本单元的非高斯目标。这个分位条件保留了同温磁质量可能比指数长度更集中的分支。

## 独立抽稀后恢复物理键

设 $B=\sum_{x}G(0,x)^2$，$\chi'=\partial_\beta\chi$。在任意充分近临界的温度，以固定正概率有
$$
             \mathcal V(C)\ \ge\ c\frac{(\chi')^2}{\chi B}.          \tag{4}
$$
常数与温度无关。三维中 $\chi'/\chi^2$ 趋于零，故保留实际热斜率的阈值可能低于 $\chi^3/B$。[近根电流的热斜率极限 (2)](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md) 一般由 Aizenman–Graham 热微分下界，(4) 至少给 $c\chi^3/B^3$。平方边际时，以上阈值下仍可只计两个磁端都在 $C$ 外，减小常数即可；直接删去标号的期望贡献至多 $2\chi^2$，而 $B=r^{o(1)}$、$\chi=r^{3/2+o(1)}$。[热微分上下界](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md)

给定 $C$，对每个 $z\in C$ 选同向的物理键 $e_z=(z,z+e_1)$，这些键各不相同。先只降低这些键的耦合，实际删簇会进一步降低原图二点。记
$$
 K(z,w)=\sum_{i\in e_z, j\in e_w}G(i,j),\qquad
 I(C)=\sum_{z,w\in C}K(z,w).
$$
全图上一条指定键 $e$ 对均匀源方差的热导数 $b_0=\sum_{ij}\operatorname{Cov}(\sigma_i\sigma_j,\sigma_{e_-}\sigma_{e_+})$ 等于 $\chi'/3$，由平移、立方对称和每站三个正向键求和得到。$b_0\le2\chi^2$。以下估计保留这个真实热导数。

取确定权 $0\le w_z\le1$，令 $J_{e_z}=\beta-t w_z$、$0\le t\le\beta$。用 $G_t,\chi_t(i)=\sum_j G_t(i,j)$ 记改动后的零场二点与行和。逐键 Lebowitz 上界与 GKS 给
$$
 \chi-\chi_t(i)\le t\chi\sum_{w\in C}w_w\sum_{j\in e_w}G(i,j).
$$
对 $e_z=(i,j)$，改动后该键的真实热导数为
$2\chi_t(i)\chi_t(j)-\sum_{a,b}[-u_{4,t}(a,b,i,j)]$。随耦合减小，零场负四点逐项减小，因此新导数至少为
$b_0-2\chi[(\chi-\chi_t(i))+(\chi-\chi_t(j))]$。先对 $e_z$ 按 $w_z$ 求和再从 $0$ 积到 $t$，原模型的实际代价遂满足
$$
 \mathcal V(C)\ \ge\ t b_0\sum_z w_z
           -t^2\chi^2\sum_{z,w\in C}w_z w_w K(z,w).                   \tag{5}
$$
均匀源方差的无穷部分只以差值出现：可在有限图使用均匀源，固定 $C$ 再作自由盒耗尽；键导数每项由可和的两个二点乘积上盖，有限图无穷远边界的影响消失。$C$ 在高温几乎必有限。式 (5) 亦可直接对无限格的各个二点导数积分后求和。[零场 Ursell 单调性](https://arxiv.org/abs/2207.12247) · [定理 1 勘误](https://arxiv.org/abs/2611.09151)

由 (1) 的第一项和 Cauchy–Schwarz，
$$
 \mathbb E_* I(C)\le2\chi\sum_d G(0,d)
                 [2G(0,d)+G(0,d+e_1)+G(0,d-e_1)]\le 8\chi B .
$$
于是概率至少 $1/16$ 有 $|C|\ge\chi/2$ 且 $I(C)\le128\chi B$。在这同一事件上于 (5) 取 $w_z=1$，$t=c_0 b_0/(\chi^2B)$。$B\ge1$ 且 $b_0\le2\chi^2$，选足够小的常数 $c_0$ 保证 $t\le\beta$，且二次项至多首项的一半，得到 (4)。式 (5) 也允许按同一簇的实际几何选权，低估时付出的是这些选中点之间的原二点和。

单键的尺度可独立检验。只删去 $e=(i,j)$，零场重加权因子与 $1-\tanh(\beta)\sigma_i\sigma_j$ 成正比；对全部两端求和，其精确代价为
$$
       \frac{\tanh\beta}{1-\tanh\beta\,G(i,j)}\,b_0 .
$$
式 (4) 只保证给定热尺度上的固定概率。原目标要求代价达到 $c r^3u_r^2/\chi$；当前的热导数与各标记点间相互影响的上界仍允许二者存在慢变差距。


## 相距至少一个尺度的局部删键

对若干不交的有限物理键集 $F_j$，记 $L(F_j)$ 为只删这组键造成的全空间零场二点总损失。把各组完全删除时，有
$$
 L\Big(\bigcup_j F_j\Big)
 \ge \sum_j L(F_j)-2\beta^2\chi^2
      \sum_{j<k}\sum_{e\in F_j, f\in F_k}K(e,f),                     \tag{6}
$$
其中 $K(e,f)$ 是四对边端的二点函数之和。逐组删除，第 $k$ 组从全强度降至零时，同一插值参数上比较两张图：一张仅第 $k$ 组的键变弱，另一张还删去了前 $k-1$ 组。后一图的负四点逐项较小。两个行和之积产生的热导数差，对 $e$ 至多由 $2\beta\chi^2\sum_{j<k}\sum_{f\in F_j}K(e,f)$ 支付，这正是 (5) 证明里对其他组的 Lebowitz 求和。再把第 $k$ 组的参数积分完，得到 (6)。每一组自身的热响应保留精确值。给定各组还可独立地以概率 $q$ 选择整组，则总删除代价下界中的首项乘 $q$，误差乘 $q^2$，由 GKS 任一子集的删除代价均不超过全删。

对流簇里的同向键 $e_z$ 分组，若来自不同组的起点距离均大于 $L$（允许只选择簇的一部分），则 (6) 中几何和的流平均至多
$$
 2\chi\sum_{|d|_\infty>L}G(0,d)
       [2G(0,d)+G(0,d+e_1)+G(0,d-e_1)] .
$$
这一步对依赖于 $C$ 的分组也成立，因只上盖非负交叉项。于是较短距离的平方二点和不再进入组间误差；要取得固定振幅，还需真实组内代价的相应下界。

若一个组只含一个顶点 $z$ 的六条关联键，它的真实代价在临界左邻域上与 $\chi'$ 上下可比。下界由其中一条键的精确删除式得到。上界逐条插值，在部分删除单个星形的图中，每键热导数至多 $e^{12\beta}$ 倍的原图热导数。具体地，$\operatorname{Cov}(\sigma_a\sigma_b,\sigma_i\sigma_j)$ 的换源式是两种交叉配对各自的两流权重乘上两对分离的指标，再除以两份无源和。对每个非负分子，用物理边原始 $J_e^{n_e}/n_e!$ 权重，增加铁磁键耦合只会增加每个固定流构型的权，事件仅依赖流支撑。把最多六条键恢复后，单个无源和之比至多 $e^{6\beta}$（自旋配分和的指数比较）。于是部分删除图的导数至多 $e^{12\beta}$ 倍完整图的导数。积分六条键并求磁端得到上界 $6\beta e^{12\beta} b_0$。被删顶点若保留为孤立自旋，全二点方差还包含其对角项 $1$；真正删点的代价因此再加 $1$。[热导数的非负换源式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

## 按实际删除代价抽取簇

精确的混合占据式还能确定承担四阶响应的簇有多大。记 $\delta\chi_i(C)=\sum_j\delta_C G(i,j)$，则
$$
       \mathbb E_*\left[|C|\mathcal V(C)+\sum_i\delta\chi_i(C)^2\right]=D.
                                                                        \tag{7}
$$
因此按 $\mathcal V(C)/\mathbb E_*\mathcal V(C)$ 对原流簇加权后的平均体积位于 $[\chi,2\chi]$。确实 $0\le\delta\chi_i\le\chi$，所以第二项的期望至多 $\chi\mathbb E_*\mathcal V(C)=D/2$。特别是对每个 $K>0$，
$$
 \frac{\mathbb E_*[\mathcal V(C);\ |C|>K\chi]}
      {\mathbb E_*\mathcal V(C)}\le 2/K.                               \tag{8}
$$
这个体积截取在 $g$ 下降时仍只需 $K$ 取固定的大常数。

证明保留外端的点态式。令 $Z=G(a,b)$、$a_i=G(a,i)$、$b_i=G(b,i)$、$k_i=G(j,k)$，其中 $i,j,k$ 为三个不同标号，$k_j,k_k$ 依循环定义。写 $H_a=-u_4(a,i,j,k)$、$H_b=-u_4(b,i,j,k)$、$M_a=\sum_{m=i,j,k}a_m k_m-H_a$、$M_b$ 同理，故 $M_a,M_b$ 为实际四自旋矩。记 $k'_i=G^{\setminus C}(j,k)$。在 (2) 的有限图证明中改用三个场强的双曲正切 $t_i,t_j,t_k$。清分母后的右侧为
$$
 Z\mathbb E_{ab,0}\left[\prod_{m=i,j,k}(1-t_m^2)^{{\bf1}_{m\in C}}
       (1+t_jt_k k'_i+t_it_k k'_j+t_it_j k'_k)^2\right].
$$
左侧仍由 $\langle\sigma_a\sigma_b\prod(1+t_m\sigma_m)\rangle\langle\prod(1+t_m\sigma_m)\rangle$ 减去两个分别插入单端的多项式之积。因而 $t_i^2t_jt_k$ 系数的等式是
$$
 2Z\mathbb E_{ab,0}[k'_j k'_k-{\bf1}_{i\in C}k'_i]
 =\langle\sigma_a\sigma_b\sigma_i\sigma_j\rangle k_j
  +\langle\sigma_a\sigma_b\sigma_i\sigma_k\rangle k_k-a_i M_b-b_i M_a .
$$
用 $2Z\mathbb E_{ab,0}(k_j-k'_j)=-u_4(a,b,i,k)$ 以及 $Z\Pr(i\in C)=a_i b_i$ 展开并消去线性项，得到
$$
 Z\mathbb E_{ab,0}\left[{\bf1}_{i\in C}\,\delta_C G(j,k)
                     +\delta_C G(i,j)\,\delta_C G(i,k)\right]
             =\tfrac12(a_i H_b+b_i H_a).                               \tag{9}
$$
$j=k$ 时这就是 (2)；$i=j$ 或 $i=k$ 时化成单点换源式，因为 $\delta_C G(i,i)={\bf1}_{i\in C}$。所以 (9) 允许全部坐标重合。先固定端点耗尽有限图，再对 $b,i,j,k$ 非负求和并除以 $\chi$，即为 (7)。

同一多项式的 $t_i^2t_j^2t_k^2$ 系数给
$$
 Z\Pr(i,j,k\in C)=M_a M_b-Z\sum_{m=i,j,k}
                     \mathbb E_{ab,0}[{\bf1}_{m\in C}(k'_m)^2].
$$
将 $k'_m=k_m-\delta_C G(j,k)$（右边的两个标号为 $m$ 的互补对）代入，用 (9) 处理一次差额。展开 $M_aM_b$ 时含 $H_a$ 或 $H_b$ 的一次项全部抵消，剩下
$$
 Z\Pr(i,j,k\in C)\le
   \sum_{m\ne n\in\{i,j,k\}} a_m k_m b_n k_n+H_aH_b .
$$
这里舍去了 $-Z\sum_m\mathbb E[{\bf1}_{m\in C}(k_m-k'_m)^2]$ 以及来自 (9) 的三个非正乘积。六个交叉项都是穿过三个标号的一条四段二点链；由四点换源上界 $H_a\le2 a_i k_i$、$H_b\le2 b_j k_j$，最后一项至多是其中一条链的四倍。标号重合时直接用 (2) 或单点换源，也由上述链的和上盖。各链在 $b,i,j,k$ 上的和均为 $\chi^4$，所以 $\mathbb E_*|C|^3\le10\chi^3$。特别是 (3) 的二次体积统计也可以在 $|C|\le K\chi$ 上截取，舍弃的二阶矩至多为 $10\chi^2/K$。

## 二、三标记的完整分布

令 $P_\beta(x)=G(0,x)/\chi$。对 $n=2,3$，保留源端点 $b$ 和 $n$ 个有序的簇内标记，允许标记重复，定义有限测度
$$
 \nu_n(i_1,\ldots,i_n,b)=\frac{G(0,b)}{\chi^{n+1}}
                \Pr_{0b,0}(i_1,\ldots,i_n\in C).
$$
以 $\omega_n$ 表示所有 $n!$ 种访问次序的链测度之和。在一种次序上，从零开始作 $n+1$ 次相互独立、各服从 $P_\beta$ 的位移，记录前 $n$ 次到达的标记和最后的位置 $b$。因此 $\omega_n$ 的总质量为 $n!$，$\nu_n$ 的总质量为 $\mathbb E_*|C|^n/\chi^n$。$\omega_n$ 始终使用当前温度的实际二点。写
$$
 L=\sum_{i,j,k}G(j,k)[-u_4(0,i,j,k)] .
$$
在任意高温态，使用总变差范数 $\|\rho\|_{\rm var}=\sum|\rho|$，有
$$
 \|\nu_2-\omega_2\|_{\rm var}\le \frac{L}{2\chi^3},
 \qquad
 \|\nu_3-\omega_3\|_{\rm var}\le C\left(\frac{L}{\chi^3}+\frac1\chi\right).
                                                                        \tag{10}
$$
第一式由 (2) 得到，误差具有固定符号。逐项用 $(\delta_C G(i,j))^2\le G(i,j)\delta_C G(i,j)$，再用 $2G(0,b)\mathbb E_{0b,0}\delta_C G(i,j)=-u_4(0,b,i,j)$ 即可。

为证第二式，沿用 (9) 附近的记号，令 $a=0$。当三个标记不同，前节三标记恒等式减去六条链，正项为 $H_aH_b$，负项的绝对值为
$$
 Z\sum_{m}\mathbb E_{ab,0}\big[
       {\bf1}_{m\in C}(k_m-k'_m)^2+
       2k_m\,\delta_C G(m,n)\delta_C G(m,l)\big],
$$
其中 $n,l$ 是 $m$ 的两个互补标记。正项由 $H_b\le 2 b_i k_i$ 得全和至多 $2\chi L$。负项用 $(k_m-k'_m)^2\le k_m(k_m-k'_m)$，然后对 (9) 的两个非负量一起使用该式。每个 $m$ 对应的费用至多 $k_m(a_m H_b+b_m H_a)$，对 $b,i,j,k$ 求和至多 $2\chi L$：首项可先固定 $m$ 的位置，借平移不变性将另三端的和写为 $L$，次项先对 $b$ 求和。因此不同标记部分的绝对误差和为 $O(\chi L)$。碰撞部分在 $\nu_3$ 下总质量至多 $3\mathbb E_*|C|^2/\chi^3\le6/\chi$。每种独立位移链上任意两次标记位置相同的概率，也至多 $\|P_\beta\|_\infty=1/\chi$，因为其位移差是一步或多步的卷积。除以相应的归一化因子后得到 (10)。

对任意 $1\le R\le r$，交叉配对 $-u_4(0,i,j,k)\le2G(0,j)G(i,k)$ 给 $|j-k|_\infty\le R$ 部分的 $L$ 至多 $2\chi^2 v_R$，其中 $v_R=\sum_{Q_R}G(0,d)$。在外段用 MMS 的 $\sup G(j,k)\le C\chi/R^3$。故
$$
 \frac{L}{\chi^3}\le 2\frac{v_R}{\chi}+C g(r/R)^3.                    \tag{11}
$$
在正则对数分支 $G_c(ne_1)\asymp n^{-3/2}(\log n)^a$，$a\ge0$，可同时改进内外段。$v_R\le u_R\le C(R/r)^{3/2}u_r$；外段由 MMS 和临界上盖给 $\sup_{|j-k|_\infty>R}G(j,k)\le C(u_r/r^3)(r/R)^{3/2}$，此处使用 $\log(e+R)\le\log(e+r)$。故
$$
 \frac{L}{\chi^3}\le\frac C z\big[(R/r)^{3/2}+g(r/R)^{3/2}\big].
$$
若 $g/z^2$ 很小，取 $R$ 为 $r g^{1/3}$ 的下整；$z\le C$ 使 $g$ 足够小，端点原稿的 $g\ge r^{-o(1)}$ 保证 $R\to\infty$。若 $g/z^2$ 大于一个固定小数，则用前节质量上界。又 $L$ 中仅 $j=k$ 就贡献 $2\chi^2$，所以 (10) 的碰撞误差可并入 $L/\chi^3$。每个充分近临界的正则对数态满足
$$
 \max_{n=2,3}\|\nu_n-\omega_n\|_{\rm var}
       \le C\frac{\sqrt g}{z}.                                          \tag{12}
$$
于是 $g/z^2\to0$ 会强制二、三标记连同源端点的完整分布分别趋近相应的链测度，特别是 $\mathbb E_*|C|^3/\chi^3\to6$。分别按实际总质量除到一以后，也有概率律的总变差收敛。观察到固定大小的标记分布偏离就给 $g/z^2$ 的固定正下界；若同一列上 $z$ 有正下界，便得到 $A=gz^2$ 的正下界。一般端点分支可直接使用 (10)–(11) 及同温磁质量分位，不需指定对数振幅。

## 两份同温模型的磁化率曲率

式 (10) 中控制链近似的 $L$ 可直接由自旋的热响应测量。取两份同温自由盒，在每对同位置自旋间加入无量纲耦合 $t$；在第一层测 $X_{11,\Lambda}(t)=|\Lambda|^{-1}\operatorname{Var}(\sum_{a\in\Lambda}\sigma_a^{(1)})$。则
$$
              \lim_{\Lambda\uparrow\mathbb Z^3} X_{11,\Lambda}''(0)
                  =2\chi^3-L .                                        \tag{13}
$$
两次微分都先在有限盒的 $t=0$ 做。令 $Y=\sum_j\sigma_j^{(1)}\sigma_j^{(2)}$，独立两层给 $E Y=0$，且两层同时翻转的对称性在实 $t$ 下使第一层总磁化均值保持为零。于是对每对一层站 $a,b$，二次导数为
$\sum_{jk}G_\Lambda(j,k)[\langle\sigma_a\sigma_b\sigma_j\sigma_k\rangle-G_\Lambda(a,b)G_\Lambda(j,k)]$。两个交叉配对各给一条三步磁腿，另减去 $\sum_{jk}G_\Lambda(j,k)[-u_{4,\Lambda}(a,b,j,k)]$。先截取各腿长度，固定高温时体平均的边缘比例消失；尾由三个可和二点的卷积控制（四点取任一交叉配对上盖）。故极限即 (13)。

反向，$L$ 也必须测到已有正振幅。高温四点的指数直径尾使得取 $K=C[1+\log_+(1/g)]$ 时，$i,j,k\in Q_{\lceil Kr\rceil}$ 内的 $H=-u_4(0,i,j,k)$ 总和至少为 $D/2$。以 $G(j,k)$ 与其倒数作 Cauchy–Schwarz；$H/G(j,k)\le 2G(0,i)$，在该盒中此比之和至多 $C\chi(Kr)^6$。故
$$
 \frac{L}{\chi^3}\ge \frac{c g^2}{[1+\log_+(1/g)]^6}.
$$
结合 (12) 之前对 $L$ 本身的上界，在正则对数分支，$H_1/h_0$ 沿列有界恰等价于 $z^2 L/\chi^3$ 在该列有正下界。确实 $A\ge a>0$ 使 $g,z$ 各有正下界；反过来 $z^2L/\chi^3\le C z\sqrt g=C\sqrt A$。因此检验可只在零层间耦合处读取两份独立同温模型，并与原零场 $\chi,z$ 配合。[原热四点直径尾 (5)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md)
