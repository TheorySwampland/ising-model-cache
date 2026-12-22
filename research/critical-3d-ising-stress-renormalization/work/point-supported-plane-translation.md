# 高斯磁切线上的整道平移通量可从一只预定小球读出

设[同一实际磁子列](../input/foundation.md)的全磁律高斯，协方差为 $cI+\int G_m\rho(dm)$。选 $d>0$ 与一道物理平板 $-d<t=x_3<d$，在其内部任取一点 $z_0$。固定平移速度 $v\in\mathbb R^3$。存在中心化原磁二次多项式 $J_R$，只读取 $z_0$ 周围物理半径趋零的一只格点球，使对上下外区 $t>d$ 与 $t<-d$ 的任意有限组紧支光滑磁窗，
$$
 \lim_R \mathbb E[J_R\prod_l X_R(f_l)]
  =\sum_{l\,\mathrm{在上侧}}\mathbb E\left[X(v\cdot\nabla f_l)
                                                \prod_{a\ne l} X(f_a)\right].
                                                                    \tag{1}
$$
同侧磁窗可重叠，一只磁窗也可由两侧的窗相加。纯白分支的右侧为零；若 $\rho\ne0$ 且 $v\ne0$，这一构造必须承担[原平板的普通矩发散](separated-slab-translation-cost.md)。它在两侧磁源与插入之间保留固定间隙，与允许磁根穿过应变的[原格谱应力](spectral-contact.md)处理不同的局部化问题。这里同一个预定点承担整张面的外部磁响应。

[平行单元的两球通量](https://github.com/TheorySwampland/ising-model-cache/blob/61482e710e344f02c590ca5069ced398b5c2c7b1/research/critical-3d-ising-stress-reconstruction/work/two-ball-flux.md)在选出的无接触 $K(r)\le Cr^{-3/2}$ 子列已用局部磁相位的有限乘积逼近整面荷，容许非高斯。下面的高斯结果把同一原格算符的磁次数固定为二，覆盖含白接触、没有平面磁迹及任意质量谱，并在上下两源的边界态空间取得有界的逼近型。

## 小球内磁窗同时逼近上下两侧的质量坐标

用[两侧的反射二点表示](plane-magnetic-mass-resolution.md)，每侧磁窗的边界态位于
$\mathcal K=L^2(d^2p\,d\nu_p/(2\pi)^2)$，其中 $E=(|p|^2+m^2)^{1/2}$、$d\nu_p=\rho(dm)/(2E)$。上窗的态为 $F_+(f)=\int_{d}^{\infty}e^{-(t-d)E}\widehat f(p,t)dt$，下窗为 $F_-(g)=\int_{-\infty}^{-d}e^{-(-d-t)E}\widehat g(p,t)dt$。在平板内任一开球 $B\ni z_0$ 中取紧支窗 $q$；其与上下外窗的协方差分别由以下两态的内积给出：
$$
 V_+(q)=\int_B e^{-(d-t)E}e^{-ip\cdot x}q(x,t)\,d^2xdt,\qquad
 V_-(q)=\int_B e^{-(d+t)E}e^{-ip\cdot x}q(x,t)\,d^2xdt .
$$
则 $\{V(q)=(V_+(q),V_-(q))\}$ 在 $\mathcal K\oplus\mathcal K$ 中稠密，允许上下目标独立指定。确实若 $(u_+,u_-)$ 正交于全部这些态，则
$$
 A(x,t)=\int e^{-ip\cdot x-dE}
               [\overline{u_+}e^{tE}+\overline{u_-}e^{-tE}]\,
                        d^2p\,d\nu_p/(2\pi)^2
$$
在球中为零。固定紧子平板有正指数余量，Schwarz 及 $\int(1+m^2)^{-1}\rho(dm)<\infty$ 保证此积分带全部导数在一个复邻域中收敛。故 $A$ 在整个连通开平板为零。先对切向坐标作 Fourier 唯一性、在可数稠密实时间取公共零测集。对几乎处处 $p\ne0$，相应质量积分是双边 Laplace 变换。它在 $|\operatorname{Re}t|<d$ 解析，故在整条虚轴也为零， Fourier 唯一性给相应有限带符号测度为零。来自 $u_+,u_-$ 的谱各位于 $E\ge|p|$ 与 $-E\le-|p|$，二者分离；映射 $m\mapsto E$ 在 $m\ge0$ 单射。故两个质量态各自为零。实窗满足通常的 Fourier 共轭条件，取实部即得实 Hilbert 空间的同一稠密性。

上侧一根与下侧一根同时测试时，目标为 $C(v\cdot\nabla f,g)$，其质量乘子除去共轭约定为
$$
                    e^{-2dE}(i v_\parallel\cdot p + v_3 E).
$$
法向项由正时间积分分部得到。此乘子有界，含 $m=0$ 的低频也成立。两根同侧时两磁目标为零：若均在上侧，两次同时平移的导数相消。于是完整两源目标是 $\mathcal K\oplus\mathcal K$ 上一个有界实对称双线性型 $D$，两个对角块为零，跨侧两块彼此转置。

## 拉回同一原临界磁场

任取半径递减的上述小球 $B_n\downarrow\{z_0\}$。在实空间 $\mathcal K\oplus\mathcal K$ 取前 $n$ 个正交基向量的投影 $P_n$。有限秩 $P_n D P_n$ 强收敛于 $D$，范数至多 $\|D\|$。在每个有限秩展开中，把基向量以 $q$ 支于 $B_n$ 的 $V(q)$ 替换到算子范数误差 $1/n$，由上一节稠密性可行。所得对称型记为 $D_n=\sum_{ij}b_{ij}V(q_i)\otimes V(q_j)$，$b_{ij}=b_{ji}$，所有窗和系数均只依阶段。则 $D_n\to D$ 强收敛，且 $\sup_n\|D_n\|<\infty$。相应的原格候选是
$$
 J_{n,R}=\tfrac12\sum_{ij} b_{ij}
       [X_R(q_i)X_R(q_j)-\mathbb E X_R(q_i)X_R(q_j)].
$$
每阶段先取给定磁极限。高斯配对将 $J$ 的两条磁腿连向两个不同外标号，其余外腿依实际磁协方差作 Wick 配对；内部自收缩由真空扣除消失。两条跨腿恰为 $D_n$，单个外标签不需作任何质量分辨。把 $n$ 增大，$D_n\to D$ 使所有两源响应趋于目标。固定高阶时只有有限个配对；在目标的高斯配对中，同侧的两腿共同平移对每一对都相消，跨侧的一对贡献恰是 $D$。这证明逐阶段的 (1)，包括白噪声外腿在同侧重叠窗上的收缩。

可取单一原格阶段 $n(R)\to\infty$。固定 $n$ 和空间紧集时，$J_{n,R}$ 乘固定数目外磁窗的混合矩对各外测试的 sup 范数等度连续：所有内部窗固定，磁高矩界可由一只紧支正包络逐根控制。对支撑在该紧集、$C^1$ 范数有界的外窗族作有限 sup 网，结合此阶段的实际磁矩收敛，可令格距误差一致小于 $1/n$。按阶段扩大紧集、阶数和范数预算即可。这种对角化也可令 $R\operatorname{rad}(B_{n(R)})\to\infty$。原格算符用原律真空扣除；其支撑、归一均与外磁测试无关。在一般非高斯子列，相同质量近似只控制两条跨协方差，仍有原格连通四磁项及高阶连通项；(1) 保留全磁律高斯假设。
