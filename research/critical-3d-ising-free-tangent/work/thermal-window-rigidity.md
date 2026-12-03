# 单位磁化率温差中的临界二点轮廓

取三维最近邻、零场 Ising 无限体积自由态，$c=\beta_c$，$G_t(x)=\langle\sigma_0\sigma_x\rangle_t$，$u_R=\sum_{Q_R}G_c$，$B_R=\sum_{Q_R}G_c^2$，$h_R=u_R/R^3$。使用的近根输入是：两份从一枚固定格键的两端起步、各到无穷远的单色临界有源电流，在某个有限但随机的距离内相通。仓内已在 $nG_c(ne_1)\to0$ 时证明此输入，覆盖洛伦兹条件定理所剩的整个 $p_*\ge6/5$ 区间；另用仓内的[伸缩红外界](../../critical-3d-ising-lorentzian/work/stretched-infrared-bound.md)也给此衰减条件。[近根电流的有限接通见证](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md) · [Panis 的有源电流局部极限，定理 2.5、3.1](https://arxiv.org/html/2406.15243v2#S3.SS1)

对每个固定 $T,A<\infty$、$\delta_R\ge0$、$\delta_R u_R\le T$，包括边缘 $\delta_R=T/u_R$，一致有
$$
 \frac1{u_R}\sum_{Q_{AR}}(G_c-G_{c-\delta_R})\longrightarrow0,\qquad
 \sup_{\eta R\le|x|_\infty\le A R}
       \frac{G_c(x)-G_{c-\delta_R}(x)}{h_R}\longrightarrow0
       \quad(0<\eta<A).                                             \tag{1}
$$
同一原临界方差规范下，两个温度的磁化场在任何固定有限组测试上可在均方意义耦合到一起。因而固定非负光滑体源的方差减半温差 $\delta_{1/2}(R)$ 满足
$$
                      u_R\delta_{1/2}(R)\longrightarrow\infty .      \tag{2}
$$
已知上盖是 $u_R\delta_{1/2}(R)\le C_f B_R$。已有一般磁化率估计直接保证了 $\delta_R u_R\to0$ 的稳定性；用两点平方和控制所有局部热观测给过 $\delta_R\sqrt{R^3B_R}=O(1)$ 的稳定性。在正则的 $p_*=3/2$ 分支，$\sqrt{R^3B_R}/u_R$ 会发散，(1) 仍使用 $1/u_R$。[原温差上盖及小温差极限](near-critical-length-amplitude.md) · [两点平方和的热窗](../../critical-3d-ising-lorentzian/work/thermal-operator-weight.md)

## 余图中读取固定的一片电流

在有限自由图 $D\subset H$ 取固定键集 $E\subset D$，各原键耦合为 $t$。令 $Z_D^A$ 为奇源 $A$ 的整数电流和，$G_D(A)=Z_D^A/Z_D^0$，$L_D(E)=\log(Z_D^0/Z_{D-E}^0)$。对完全由 $E$ 内重数决定的任意非负报告 $X$ 有
$$
 G_D(A)\,\mathbb E_D^A X
 \le \exp[L_H(E)-L_D(E)]\,G_H(A)\,\mathbb E_H^A X .                 \tag{3}
$$
固定 $n_E$ 后，两边除去同一报告权和相同的 $\prod_{e\in E}t^{n_e}/n_e!$，只余 $e^{-L_D(E)}G_{D-E}(A\triangle\partial n_E)$ 及在 $H$ 中的相应量。GKS 对残源磁关联给所需方向。该式可用于多份独立带源色，在指数中每色计一次，磁源可远在所读键以外。这里保留未归一磁腿，因此毋须逐端点证明穿孔二点的相对下界。

若 $E$ 是一幅固定图的平移，$H$ 耗尽全格，$D$ 含有 $E$ 周围越来越大的完整立方，且 $t\to c$、$t\le c$，则 $L_{\infty,t}(E)-L_{D,t}(E)=o(1)$，一致于上述 $D$ 和平移。事实上 $e^{-L_D(E)}$ 等于原自旋态对 $\exp[-t\sum_{xy\in E}\sigma_x\sigma_y]$ 的期望。对这项有界柱函数展开成有限个自旋单项式，每项的自由偶关联夹在固定内盒的同温值与全格临界值间。先让 $t\to c$、再耗尽内盒；有限偶关联从下连续。极限的配分比严格正，故对数亦收敛。这一余项只需对事先固定的报告盒成立。

## 有限体积中相邻磁根的热斜率

固定 $M$ 与非零非负、有界紧支撑的体源 $f_R=f(\cdot/R)$，其支撑在 $Q_{MR}$ 的固定比例内区。置 $H_R=Q_{\lceil MR\rceil}$，$V_{t,H_R}=G_{t,H_R}(f_R,f_R)$。有
$$
       \sup_{0\le t\le c}
        \frac{\partial_t V_{t,H_R}}{R^3u_R^2}\longrightarrow0 .      \tag{4}
$$
在 $t$ 远离 $c$ 的闭区间，两个磁势都由亚临界易感率上盖，结论直接成立。对 $t=t_R\to c$，逐物理键热微分并换源，得
$$
 \partial_t V_{t,H_R}=
 \sum_{(u,v)}\ \sum_{a,b}f_R(a)f_R(b)G_{t,H_R}(a,u)G_{t,H_R}(v,b)
              \Pr_{t,H_R}^{au,vb}(u\not\leftrightarrow v).          \tag{5}
$$
第一和遍历有向最近邻键，末事件在两份有源电流的并图中读取。在距 $H_R$ 边界 $\sqrt R$ 以内的键，直接以上界一估这项概率。$G_{t,H_R}*f_R\le C_f u_R$，故这层对 (4) 的费用为 $O_M(R^{-1/2})$。任一外端距其根不超过先固定的 $N$ 时，费用至多 $C_{M,f}\chi_{N+1}(c)/u_R$。

给 $\zeta>0$。由近根 IIC 的有限接通见证，可先固定 $\ell$，再定 $N$ 及 $c$ 左侧一段温度，使全格两份有源电流的两根在 $Q_\ell(u)$ 内尚未接通的概率至多 $\zeta$，对两外端都在 $Q_N(u)$ 以外时一致。这里先用两份 IIC 在某有限盒内接通的概率，再用 Panis 对局部事件的两远端、温度联合收敛；仅用全空间分离概率小不能代替这个有限见证。对 (5) 的其余项，分离指示从上由这个**同一有限盒**的报告上盖。应用 (3) 两次，把未归一质量从 $H_R$ 送到全格，乘价为 $1+o_\ell(1)$。全格两条端腿求和也各至多 $C_f u_R$，故这批费用的上极限至多 $C_{M,f}\zeta$。最后送 $\zeta\downarrow0$ 即得 (4)。该证明对任意受同一正包络控制的有限体源使用同一个上盖。[原格的有向键热微分](massive-kinetic-clock.md)

对用 (5) 中两磁腿的乘积抽相邻根的试验，若 $t=c$、$M$ 足够大，根步的归一与 $R^3u_R^2$ 可比。下界只需 $f$ 在一个固定内盒上有正下界，用自由盒的六面反射比较。故 (4) 同时说明其**原有限临界盒内**全局分离率为 $o(1)$。[真实融合根试验及局部分离预算](last-arm-reconnection.md)

## 全空间的二点、平方和与磁化场

取 $M$ 固定而充分大。自由盒六面像比较给 $V_{c,\infty}-V_{c,H_R}\le C_f V_{c,\infty}/M$，常数与 $M$ 无关。由 (4)，当 $\delta_R u_R\le T$ 时
$$
 0\le V_{c,\infty}-V_{c-\delta_R,\infty}
 \le C_f V_{c,\infty}/M+\delta_R\,o_{M,f}(R^3u_R^2).
$$
固定 $M$ 先取尺度极限，最后令 $M\to\infty$。对在 $Q_{2A+2}$ 上为一的包络，每个 $Q_{AR}$ 位移在磁方差差中至少出现 $c_A R^3$ 次；差核逐点非负，得到 (1) 第一式及 (2)。六面比较也可独立给有限盒方差减半时的同一发散结论。[自由盒与全空间的像点费用](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md)

为取得 (1) 第二式，在固定比例环内，对任一坐标步有 $|\nabla G_t|\le C_{\eta,A}h_R/R$，均匀于 $t\le c$。确实沿最大坐标的谱差分界为 $Cq_t(n)\log[2q_t(n/2)/q_t(n)]/n\le C q_t(n/2)/n$，其中 $q_t(n)=G_t(ne_1)$；其它坐标差由 MMS 用最大坐标方向有限个差分控制。$n\asymp R$ 时 $q_t(n/2)\le C_{\eta,A}h_R$。若有一点相差 $\zeta h_R$，固定正倍数的 $\zeta R$ 邻域都至少相差 $\zeta h_R/2$，与第一式冲突。特别在有宏观腿下盖 $G_c(x)\gtrsim h_R$ 的窗口中，这给相对二点误差 $o(1)$。[Aizenman–Duminil-Copin，式 (5.49)–(5.50)](https://arxiv.org/html/1912.07973v4#S5.SS5)

这种温度稳定性也保留整个临界历史泡图：
$$
       \sum_{Q_R}|G_c-G_{c-\delta_R}|^2=o(B_R).                     \tag{6}
$$
(1) 可在全部趋于无穷的二幂半径 $s\le 2R$ 一致使用，因为 $\delta_R u_s\le C T$。对 $s$ 壳的平方费用至多 $o(1)\,u_s^2/s^3$。对 $s=2^j$，$u_s/s^{3/2}$ 至多为各内二幂壳的 $\ell^2$ 磁范数与可和权 $C 2^{-3k/2}$ 的离散卷积。故 $\sum_{2^j\le2R} u_{2^j}^2/2^{3j}\le C B_{2R}\le C' B_R$。有界内芯用固定端温度连续性支付，先截内芯再送大即得 (6)。可慢选一份确定 $t_R\uparrow\infty$ 的放宽因子（无需指定发散速率），使 (1)、(6) 对 $\delta_R u_R\le t_R$ 仍成立；用单调性在有界整数预算上逐级对角即可，例如同时令 $t_R\le\sqrt{u_R}$。

对任意最近邻铁磁键剖面 $c-\delta_R\le J_e\le c$，自由 FK 单调性给相同包络的方差损失上盖。沿耦合的两张嵌套 FK 图，在每个较大簇中按各个小簇的包络磁质量选一枚代表，把它的公平符号传给大簇，余小簇的符号保持独立。对被包络绝对值支配的测试，磁化差的均方受包络方差差的常数倍上盖；对包络本身取等。因此使用原临界规范的全部固定磁化探针同时耦合于同一切向，即使零场切向未知。此处只控制磁化读数；整份能量或整份自旋构形的分布可以发生变化。[真实 FK 磁化耦合](../../critical-3d-ising-lorentzian/work/thermal-operator-weight.md)

(2) 使以同一磁窗温差写下的局部双臂下界 $c/(\delta_{1/2}u_R)$ 仍容许趋零。要用远处重连得到物理四点缺口，还须比较 (5) 中全局分离率与这个同尺度的局部分离率。式 (4) 的绝对小量尚未给出两者的比值。
