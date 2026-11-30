# 同孔远源磁势的均方浓缩与离散能量

在正 Coulomb 振幅 $A_c>0$ 的分支，对一组固定深内窗，真实折叠孔域的远源磁势在空间和孔集的联合 $L^2$ 中收敛到确定性磁势。设均方误差为 $v_R$。同一批配置又必须满足 $v_R\ge c R^{-1+\alpha}$，其中 $\alpha>0$ 固定。其尺度化 Dirichlet 能量至少为 $c/v_R$。逐孔配置的离散分部求和能用正质量项支付每条通向孔的键，剩余的有符号项全部位于六个邻点完整的顶点，见 (8)–(9)。尚缺这项实际内部响应的上界。

## 同一格点到两个远源的恒等式

沿用[折叠真空穿孔构造](folded-vacuum-dirichlet.md)。记镜面为 $x_1=0$、反射为 $\theta$、正半空间中被镜面分量占据的点集为 $B$、余域为 $L$。用 $I_x=\mathbf1_{x\in B}$、$q_x=\sigma_x\sigma_{\theta x}$、$\tau_x=(\sigma_x-\sigma_{\theta x})/\sqrt 2$。零延拓的 $G_L$ 是在同一 $L$ 中计算的原临界自由二点。非负光滑紧支撑形状 $g,a$ 都在深半空间，二者的支撑分离。写

$$
 \begin{aligned}
 M&=R^{-5/2}\sum_y g(y/R)\tau_y,\qquad
 V_B=R^{-5}\sum_{y,z}g(y/R)g(z/R)G_L(y,z),\\
 F_x&=R^{-2}\sum_y g(y/R)G_L(x,y),\qquad
 u_x=a(x/R)F_x,\qquad \bar u_x=E_Bu_x,\\
 v_R&=R^{-3}\sum_x E_B|u_x-\bar u_x|^2,\qquad
 \mu_R(b)=R^{-2}\sum_x b(x/R)I_x .
 \end{aligned}
$$

选择 $a$ 所在的小球比 $g$ 所在的小球更远离镜面。可使 $\theta x$ 对 $x$ 及 $\operatorname{supp}(g)\cup\theta\operatorname{supp}(g)$ 同时有三个隔离方向 $e_1,e_1+e_2,e_1+e_3$，每个方向留出正的固定宏观余量。例如两球在同一法线附近，球心法向坐标分别为 $3,1$。这是下文唯一使用的几何限制，仍适用原磁势的[中间动量下界](folded-vacuum-dirichlet.md)。

同根两个磁腿有精确的方差公式

$$
 v_R=\operatorname{Cov}_B(\mu_R(a^2),V_B)
    -R^{-2}\sum_x a(x/R)^2\,
          \kappa(\sigma_x,\sigma_{\theta x},M,M).
 \tag{1}
$$

事实上，条件于 $B$ 的反射差场来自 $L$ 上两份独立原自旋的正交差。单点 $q_x=1-\tau_x^2$ 在孔上为一，在余域中是这两份自旋的乘积。因此原折叠式 (9) 的 $y,z$ 加权和给

$$
 E_B F_x^2=R\left(E_B[I_xV_B]-E[q_xM^2]\right).
$$

又有 $E_BI_x=E q_x$、$E_BV_B=E M^2$、$E[\sigma_{\theta x}M]=-E[\sigma_xM]$ 与 $E_B F_x=\sqrt{2R}E[\sigma_xM]$。减去均值平方后正好剩 (1)。孔和两条腿在各项中始终共用一份配置。[折叠电流换源](https://arxiv.org/html/2404.05700v2#S2.SS2) · [差场条件律及同根两腿公式](folded-vacuum-dirichlet.md)

## 用原四阶缺口定量控制均方误差

取固定非负光滑 $f$，在 $a,g$、其镜像及稍大邻域内足够大。设单份完整原场的

$$
 d_R=-\kappa_4\left(R^{-5/2}\sum_z f(z/R)\sigma_z\right).
$$

对上述固定窗，在正 Coulomb 分支有

$$
                    v_R\le C\big(\sqrt{d_R}+R^{-3}\big)\longrightarrow0 .
 \tag{2}
$$

首先 $E\mu_R(a^2)^2\le C$，由真实孔的两访上界 $E I_xI_y\le C/R^2+C/[R(1+|x-y|)]$。条件独立的两原副本给 $3\operatorname{Var}_B V_B=\kappa_4(M)-\tfrac12 E_B\kappa_{4,L}(g)$，其中 $L$ 内的 $g$ 带同一 $R^{-5/2}$ 规范。$|\kappa_4(M)|\le C d_R$ 来自四点负累积量逐项同号。对非负 $g$，删点只会使其负四阶累积量减小，故 $0\le-E_B\kappa_{4,L}(g)\le C d_R$。这将 (1) 第一项的绝对值控制在 $C\sqrt{d_R}$。$d_R\to0$ 是正 Coulomb 分支的原场结论。[原四点耦合单调性及 Coulomb 场的应用](folded-vacuum-dirichlet.md)

第二项的两个局部自旋坐标被镜像关系绑在一起。以下解除这个限制，同时保持 (2) 的速率。对 $w$ 在 $\theta x$ 的一枚小固定宏观邻域，置 $J(x,w)=\kappa(\sigma_x,\sigma_w,M,M)$。在上面三个隔离方向的任一个 $e$ 上，有

$$
              |(U_e-1)^3 J(x,w)|\le C R^{-4}. \tag{3}
$$

沿轴或面对角用非负转移，在 $w$ 与其余插入之间留 $m\asymp R$ 步。$\|(1-T)^3 T^m\|\le C R^{-3}$。两侧再各留 $cR$ 的转移，单点的反射范数至多 $C R^{-1/2}$，三点侧 $\sigma_x M^2$ 的反射范数也至多 $C R^{-1/2}$。为证后者，展开六点并用 Wick 配对上界。两枚单格标记若相互配对，隔着转移段至少相距 $cR$，付 $C/R$。若各自同某个平滑磁化槽配对，每一条腿至多 $C R^{-1/2}$，因为本侧原小球互相分离，跨侧又有隔离余量。余下的平滑槽成对收缩后均有常数上界，包括同一磁化窗内两个取样点任意接近的情况。反射及移动整组插入保持了组内的距离。相同的一对一估计控制 $J$ 的 Wick 项，遂得 (3)。这沿用了[分离反射面的一点对三点估计](lattice-stress-transport.md)，只在完整原图中对受限的磁化四点使用。

在每个方向上把 $w$ 用一枚有符号格核光滑。取 $1\le m\le cR$，$A_m$ 是整数段 $[-m,m]$ 上的均匀律。设 $c_m=(4m+2)/(3m+1)$，则 $K_m=c_m A_m-(c_m-1)A_{2m}$ 的质量为一、一二阶矩为零、总变差一致有界，每个系数至多 $C/m$。离散 Taylor 余项与 (3) 给每次替换 $J$ 的绝对误差 $C m^3R^{-4}$。三个方向逐一作用，前面核的总变差有界。三个方向是整数格的一组基，合成后的每个 $w$ 系数至多 $C/m^3$，相应 $w$ 均在 $f$ 的固定覆盖区。撤去四阶核的符号，原四个自旋的 $-\kappa$ 逐项非负，$M$ 的正负形状均被 $f$ 覆盖。因此

$$
 \left|R^{-2}\sum_x a(x/R)^2 J(x,\theta x)\right|
       \le C\left[(m/R)^3+(R/m)^3 d_R\right].
$$

具体地，第二项在展开 $M$ 后每组四点的系数至多 $CR^{-7}m^{-3}$，而 $d_R$ 使用 $R^{-10}$ 的四源规范。取 $m$ 与 $\max(1,R d_R^{1/6})$ 可比，对充分大 $R$ 有所需的隔离余量。得到 (2)。确定性均值 $\bar u$ 是 $a$ 乘以 $R^{-2}\sum g[G(x-y)-G(x-\theta y)]$。将每阶空间差移到光滑源和截断上，它的各固定阶尺度化差分一致有界，且收敛到半空间 Coulomb 磁势。故 (2) 给出真实磁势本身在深内窗的强均方收敛。

## 均方误差对中间动量能量的约束

令 $b\ge0$ 为 $a=1$ 区域内的非零光滑孔迹形状，令 $m_0$ 是[孔迹配对](folded-vacuum-dirichlet.md)所用的低通乘子。取该文允许的充分小的固定 $\alpha>0$，$L_R=R^{1-\alpha}$。记 $w_R=u-\bar u$，Fourier 变换均在宏观动量环面，以 $R^{-3}\sum_x$ 变换格函数，$d\bar p=d^3p/(2\pi)^3$。则有

$$
 v_R\ge c/L_R,qquad
 E\int_{|p|\le2L_R}(1+|p|^2)^s
                    |\widehat w_R(p)|^2\,d\bar p
         \ \ge c_s v_R^{-(2s-1)}\quad (s>1/2). \tag{4}
$$

取 $(1+|p|)[\log(2+|p|)]^{1+\delta}$ 作权时，右端可取 $c_\delta [\log(2+1/v_R)]^\delta$。反向，对每个 $1\le k\le R$ 及固定 $s>0$ 有

$$
 E\int_{|p|\le k}(1+|p|^2)^s |\widehat u(p)|^2\,d\bar p
       \le C_s+C_s k^{2s}(\sqrt{d_R}+R^{-3}). \tag{5}
$$

这特别在 $k$ 随 $d_R$ 足够慢地增长时给出一致上界。该窗与 (4) 的 $L_R$ 之间尚有空档。

为证 (4)，在 $L_R$ 截止处，将同一配置的 $u$ 换为 $\bar u$，原孔迹配对有常数差，即

$$
 \left| E\int m_0(p/L_R)\widehat\mu_R(b;p)
                     \overline{\widehat w_R(p)}\,d\bar p\right|\ge c_0 .
$$

在随机磁势一侧，根旁近磁腿估计给至多 $C[1+\log(1/\alpha)]^{-1/2}$ 的上极限。在确定性均值一侧，尺度化一阶差一致有界，乘子在零点取一，故卷积误差趋零。极限是严格正的独立孔迹读数。原孔迹满足 $E\int_{|p|\le k}|\widehat\mu_R(b;p)|^2d\bar p\le C(1+k)$。在全部 $2L_R$ 带上用 Cauchy–Schwarz 及 Parseval 即得 $v_R\ge c/L_R$。再取 $K=c_1/v_R$，固定 $c_1>0$ 充分小。由 (2) 及刚得下界有 $1\ll K<L_R$，而低于 $K$ 的配对至多 $\sqrt{C(1+K)v_R}<c_0/2$。在余带按倍频壳求和，孔迹除以幂权的平方积分至多 $C_s K^{1-2s}$，对数权时至多 $C_\delta[\log(2+K)]^{-\delta}$。再用 Cauchy–Schwarz 给 (4)。其中能量仍然全在格动量 $|p|/R\le2R^{-\alpha}$。式 (5) 直接由 $w_R$ 的总均方和 $\bar u$ 的光滑差分界得到。[真实孔迹读数与频率上盖](folded-vacuum-dirichlet.md)

这给同一磁势一个尺度上的限制。孔点和缺少一枚邻点的顶点在深内窗的平均比例均为 $O(R^{-1})$，该窗内 $|F_x|\le C$。所以这类顶点只能承担 $O(R^{-1})$ 的均方波动，小于 (4) 的总量。同时 (2)–(4) 迫使 $d_R\ge c R^{-2+2\alpha}$。此处的 $d_R$ 是一枚固定非负磁化的四阶缺口，仍可趋零。

## 同一孔配置的离散分部求和

令 $t=\tanh\beta_c$，$d_x$ 是 $x\in L$ 在 $L$ 中的格邻点数。对源支撑外的任何 $x\in L$，原磁骨架最后一键的单点 Simon–Lieb 比较给

$$
 \sum_{y\sim_L x}F_y\ge [t^{-1}+(d_x-1)t]F_x .
 \tag{6}
$$

固定有限自由图后即可使用这条行不等式。将源限制于窗口再耗尽远边界，或对本问题的无限孔域用自由盒的单调极限，得到同一逐配置式。[原图单点式与最后一键的消去](folded-exit-compensation.md)

临界点有 $1/5<t<1/4$。下界由自避路四步计数，严格上界由 $e^{4\beta_c}<51/20$ 给出。对 $1\le d\le5$，令 $m_d=t^{-1}+(d-1)t-d=(1-t)[1-(d-1)t]/t$，则 $m_d\ge c_*(6-d)>0$，其中 $c_*>0$ 是五项之比的最小值。对 $d_x=0$ 的离源点有 $F_x=0$。因此取正 Laplacian $\mathcal L_L F_x=\sum_{y\sim_L x}(F_x-F_y)$，全部缺邻点各自满足

$$
             F_x\mathcal L_L F_x\le -c_*(6-d_x)F_x^2 .
 \tag{7}
$$

此负项支付了零延拓后从该点通往孔的所有键。[临界点的严格上界及原转移应用](rotation-spectral-reserve.md) · [独立的自避路下界](folded-exit-compensation.md)

在 $L$ 内逐边展开，写 $a_x=a(x/R)$。无向边各计一次，有

$$
 \sum_{xy\in E(L)}(a_xF_x-a_yF_y)^2
   =\sum_{x\in L}a_x^2 F_x \mathcal L_L F_x
      +\sum_{xy\in E(L)} F_x F_y(a_x-a_y)^2 .
$$

最后一项至多 $C R$，因为截断及其一格邻域远离源，$F\le C$，且只有 $O(R^3)$ 条键。对 $d_x\le5$ 用 (7)，把对应项移到左边，便得每一份真实孔配置上的 Caccioppoli 估计

$$
 c\sum_{xy\in E(\mathbb Z^3)}(u_x-u_y)^2
 \le C R+\sum_{\substack{x\in L\\ d_x=6}}
              a_x^2 F_x\left(6F_x-\sum_{y\sim x} F_y\right).
 \tag{8}
$$

这里 $c=\min(1,c_*)$。格 Parseval 将 $R^{-1}$ 倍的左边与整个动量环面上的 $\int |p|^2|\widehat u|^2 d\bar p$ 比较。确定性 $\bar u$ 光滑，且 $E\widehat w_R=0$，所以 (4) 中取 $s=1$ 后也给 $u$ 的全环能量以 $c/v_R-C$ 下界。故 $A_c>0$ 强制同一份穿孔磁势满足

$$
 \frac1R E_B\sum_{\substack{x\in L\\d_x=6}}a_x^2 F_x
                  \left(6F_x-\sum_{y\sim x}F_y\right)
               \ge \frac{c}{v_R}-C\longrightarrow\infty .
 \tag{9}
$$

括号是一个真实的局部奇磁响应。在六邻完整的点，它等于 $R^{-2}\sum_y g(y/R)\langle [6\tanh(\beta_c\sum_{z\sim x}\sigma_z)-\sum_{z\sim x}\sigma_z]\sigma_y\rangle_L$，由单格 Gibbs 条件律得到。全格上给该奇函数与远源的估计，不能直接移到同一随机 $L$ 后再乘以 $F_x$。如果能在这些固定窗把 (9) 左侧上盖到 $o(1/v_R)$，已足以排除正振幅。对缺邻点不需再付任何绝对误差。

## 源点有几条奇键

六邻完整处的有符号响应可由同一 $L$ 中的单份有源高温奇边图直接读取。固定 $x$，按 $g(y/R)G_L(x,y)$ 抽远端 $y$，再在 $L$ 抽 $xy$ 奇边图，记期望为 $E_L^{x,g}$。$F_x=0$ 的点在下式以零权处理。记 $k_x$ 是接触 $x$ 的奇边数。对 $x$ 的任一保留近邻 $z$，翻转 $xz$ 的奇偶是 $xy$ 源图到 $zy$ 源图的双射。奇边改偶的权比为 $t^{-1}$，偶边改奇的权比为 $t$。故在有限余图有

$$
 \frac{F_z}{F_x}=t+(t^{-1}-t)P_L^{x,g}(xz\text{ 为奇边}).
 \tag{10}
$$

源点奇偶守恒给 $k_x\ge1$，(10) 逐邻求和也就直接证明 (6)。在六邻完整处写 $b_x=(k_x-1)/2\in\{0,1,2\}$，分别对应一、三、五条奇边，令 $b_*=(5t-1)/[2(1+t)]>0$。则

$$
 F_x\left(6F_x-\sum_{z\sim x}F_z\right)
     =2(t^{-1}-t) F_x^2\,[b_*-E_L^{x,g} b_x]. \tag{11}
$$

在未穿孔的完整格上，给同一个远源、同一内窗的磁势 $F^0$ 有 $F^0\ge c$ 和 $|6F_x^0-\sum_{z\sim x}F_z^0|\le C R^{-2}$。前者用正 Coulomb 振幅，后者将二阶中心差移到固定光滑磁源并用红外上界。因而在完整图的真实有源奇边律中，$E_0^{x,g} b_x=b_*+O(R^{-2})$。将 (11) 代回 (9)，得到同孔配置相对于这一原格分叉率必须有的亏损

$$
 R^{-3}E_B\sum_{d_x=6} a_x^2F_x^2
                  [E_0^{x,g}b_x-E_L^{x,g}b_x]
       \ge {c\over R^2 v_R}-{C\over R^2}. \tag{12}
$$

六邻完整点的总权 $R^{-3}E\sum_{d_x=6}a_x^2 F_x^2$ 与一可比，由 (2)、均值的正极限和缺邻点比例 $O(R^{-1})$ 得出。(12) 是对两份端点加权有源律的平均分叉率之差的限制。各孔图中 (10) 所需的局部事件也可在有限盒计算，先固定 $R$ 耗尽，(10) 用有限个二点比值确定所需的期望。

六邻完整处的括号确实可为正。取三条坐标轴各自正负方向的 $m$ 格线段，在原方格中取它们并集的诱导树。令远源在六个叶子各取单位权。根有六个邻点，$F_0=6t^m$，任一近邻 $F_e=t^{m-1}(1+5t^2)$，两式都由树的唯一路径给出。因此 $F_0>F_e$，差的符号来自 $(1-t)(5t-1)>0$。在这个例子的实际有源奇图中，$k_x=1$ 恒成立。该有限图说明无法对任意穿孔图和正远源逐点丢弃 (8) 的完整邻域项。它的磁腿随 $m$ 指数衰减，未估计临界折叠孔律下的加权出现率。原图上至今所得的能量上界是 (5)、(8)，与 (4)、(9) 之间仍缺内部磁响应的定量控制。
