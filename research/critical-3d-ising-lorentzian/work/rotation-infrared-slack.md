# 临界二点无法按正幂贴合旋转红外界

取三维最近邻单位耦合临界 Ising 无限自由态，$g=G(e_1)$，$\lambda(k)=2\sum_{i=1}^3(1-\cos k_i)$。Qiu 在 2026 年 11 月 24 日的预印本中以局部平面旋转证明了二点上界

$$
 \widehat G(k)\le\frac{\gamma}{\lambda(k)},\qquad
 \gamma=\coth\beta_c+\tanh\beta_c-2g<\beta_c^{-1}.
$$

该式由零外场偶周期环面的非零动量不等式传到唯一临界态。经典指数 Gaussian domination 亦使临界谱在三维有密度，原点无自发磁化原子。[Qiu，命题 6.1、引理 6.2 及其证明](https://arxiv.org/html/2611.31872v1#S6.SS1) · [临界态唯一性与红外界](https://arxiv.org/html/1912.07973v4#S5.SS2)

令 $D(k)=\gamma/\lambda(k)-\widehat G(k)\ge0$，$d\bar k=d^3k/(2\pi)^3$。则对每个 $\delta>0$，

$$
               \lim_{s\downarrow0}s^{-1-\delta}
                       \int_{|k|\le s}D(k)\,d\bar k=+\infty . \tag{1}
$$

特别地，哪怕沿一列趋零半径，误差在动量球内也无法达到 $O(s^{1+\delta})$。当真实 Coulomb 振幅严格低于此旋转上界的振幅时，已有常数比例的误差；(1) 也约束两者的首项恰好相等的情况。它没有排除较小的正 Coulomb 振幅，亦未判定磁化场非高斯。

## 旋转生成函数给缓变外场的指数上盖

令 $\mathcal L=-\Delta$，以无向最近邻边记梯度。取 $\cos(2\theta)=e^{-2\beta_c}$、$c=\tfrac12\tan(2\theta)>0$。对实角度场 $h$ 写 $d_e=h_x-h_y$，$j=-c\mathcal L h$。Qiu 的完整旋转配分函数相对零角度配分函数的绝对值至多一。对每条边的 $\log\cos(\theta(\sigma_x-\sigma_y)+d_e)$ 在零处作 Taylor 展开。均匀小梯度时所有余弦为正，线性和为 $j\cdot\sigma$，二次和为 $-S/2$，其中

$$
 S=\sum_e[1+2c^2(1-B_e)]d_e^2,\qquad B_e=\sigma_x\sigma_y,
 \qquad ES=\gamma\langle j,\mathcal L^{-1}j\rangle .
$$

最后一式用 $\gamma=c^{-2}+2(1-g)$。三阶余项的绝对值至多 $C\sum_e|d_e|^3$。将旋转放大至 $(1+\eta)h$，$0<\eta<1$，再对 $E e^{j\cdot\sigma}$ 作 Hölder，指数取 $1+\eta$ 和 $(1+\eta)/\eta$。得到

$$
 \log E e^{j\cdot\sigma}
 \le C\sum_e|d_e|^3+\frac{\eta}{1+\eta}
                 \log E\exp[(1+\eta)^2S/(2\eta)].
$$

$S-ES=2c^2\sum_e(g-B_e)d_e^2$。指数中的键扰动全是降温。若 $c^2(1+\eta)^2\sup_e d_e^2/\eta\le\beta_c/2$，插值上的耦合仍为非负。在每个这样的零外场降温测度中，键能协方差由两项交叉磁腿乘积上盖，再由 GKS 及临界红外界上盖为 $C(1+\operatorname{dist}(e,f))^{-2}$。沿插值积分二阶导数，利用零点处中心化的一阶导数为零，得

$$
 \log E e^{j\cdot\sigma}\le
 \tfrac12(1+\eta)\gamma\langle j,\mathcal L^{-1}j\rangle
 +C\sum_e|d_e|^3
 +\frac C\eta\sum_{e,f}\frac{d_e^2d_f^2}{(1+\operatorname{dist}(e,f))^2}. \tag{2}
$$

这个估计保留了真实近邻键能 $g$。先用紧支撑 $h$，旋转比只改有限边，可从周期体积极限得到，再由自由态耗尽作降温比较。对有限支撑的 $j$ 取 $h=-c^{-1}\mathcal L^{-1}j$ 时，用半径 $N$ 的平滑截断逼近 $h$。对固定 $j$，截断多出的源仅在 $N$ 级壳，点值 $O_j(N^{-3})$，绝对行和有界。由临界 $G(x)\le C/(1+|x|)$，该额外源的自旋和在 $L^2$ 趋零，且自身有确定上界，所以其磁场指数可传极限。格 Green 核及其梯度在外区分别为 $O(|x|^{-1})$、$O(|x|^{-2})$，保证截断梯度及 (2) 中可和费用收敛。小梯度条件可先留严格余量再截断。[旋转的逐边一阶、二阶系数](https://arxiv.org/html/2611.31872v1#S6.SS1)

## 任意正幂次内都存在真实远响应

反设有 $s_j\downarrow0$ 及 $\int_{|k|\le s_j}D(k)d\bar k\le C s_j^{1+\delta}$。这已保证正 Coulomb 振幅。确实，在尺度 $t_j=s_j^{-1}$ 任取一枚非零非负光滑体磁化，以 $t_j^{-5/2}$ 归一。其未归一 Fourier 形状在 $|k|\le c s_j$ 上绝对值至少 $c' t_j^3$，而该球中 $\int\widehat G\,d\bar k\ge c''s_j$。因此所选磁化的方差在该子列有正常数下界。原最近邻模型的完整经典二点定理便给所有大尺度 $G(x)\asymp(1+|x|)^{-1}$ 和固定磁化测试的 Coulomb 高斯极限，振幅记为 $A>0$。[原经典场定理](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md)

选 $0<d<1/20$ 使 $\alpha=1-d>1/(1+\delta)$，取 $r=\lfloor 10/s_j\rfloor$、$R=\lfloor r^{1/\alpha}\rfloor$、$L=R/r\asymp R^d$。早、远两枚非负光滑体源 $a,g_0$ 各在一个预定的不相交小球，留固定正距离，$V_R=R^{-5/2}\sum_y g_0(y/R)\sigma_y$。沿用三维体功率 $Q_R(L)$，这里单磁化改乘 $R^{-5/2}$，固定的振幅因子收入常数。选 $m=(\psi*\psi^\vee)/\|\psi\|_2^2$，其中 $\psi$ 为支撑在单位球的非负径向递减 $C_c^\infty$ 函数、$\psi^\vee(x)=\psi(-x)$。于是 $m(0)=1$、$0\le m\le1$，$m$ 径向递减且支撑于半径二，位置逆核 $\check m\ge0$、总质量为一。

存在足够慢的 $K_R\to\infty$，$K_R=o(L)$，使正带功率 $Q=Q_R(L)-Q_R(K_R)$ 满足

$$
       \limsup_R\operatorname{Cov}(Q,V_R^2)\le-c_\alpha<0,\qquad
             \sup_R\operatorname{Var}(Q)<\infty . \tag{3}
$$

确实，$Q_R(L)$ 在位置上的位移权是 $r^{-3}\check m(u/r)\ge0$。对 $|u|\le Tr$，固定 $T$ 并将 $x$ 限在 $a$ 的正值小球内，径向下界使每枚负四阶占两条远距 Wick 磁腿之积的固定正比例，至少为 $c\log(1/\alpha)/(1+\log(1/\alpha))$。其余四点缺口逐项非负。求和得 $Q_R(L)$ 与 $V_R^2$ 的真实协方差比同二点 Wick 协方差至少少 $c_\alpha$。因 $r/R\to0$，后者趋 $2A^2\int a(x)^2[\int g_0(y)/|x-y|\,d^3y]^2d^3x$。对每个固定 $K$，$Q_R(K)$ 协方差的极限是两个实际场极限的 Wick 配对，在 $K\to\infty$ 时趋相同积分。逐级选 $K_R$ 即得负号。两个带端的真实方差均由三维平方核的行和一致上盖，$V_R$ 的所有固定矩也一致有界。[任意固定幂次的原接通下界](native-ray-recurrence.md) · [体功率、方差与固定动量测试](volume-band-power.md)

## 缓变随机源达到了旋转常数

写 $Q=\sigma^{\mathsf T}P\sigma$，有限支撑矩阵 $P\ge0$。取中心实高斯源 $j$，协方差 $2P$，于是 $E_j e^{j\cdot\sigma}=e^Q$。可写 $j_x=\sqrt2 R^{-1} a(x/R)\zeta_x$，其中 $\zeta$ 是格点平稳高斯场，谱乘子 $m(rk)-m(Rk/K_R)$，所以 $E\zeta_x^2\le C r^{-3}$。好事件取源支撑上 $\sup|\zeta_x|\le r^{-3/2} R^d$。有限联合界给坏事件概率至多 $CR^3 e^{-c R^{2d}}$。

在好事件上，格 Green 梯度及 $j$ 的支撑给

$$
 |d_e|\le C R^d r^{-3/2}(1+\operatorname{dist}(e,Q_{CR})/R)^{-2}.
$$

故 $\sum d_e^2\le C R^{5d}$，$\sum|d_e|^3\le C R^{-3/2+15d/2}$；(2) 中的双和至多 $C R^{-2+10d}$。最后一步用单位幅值、尺度 $R$ 的上述平方衰减包络，由 $\sum_{|z|\le R}(1+|z|)^{-2}\le CR$ 及外区壳求和，双和为 $O(R^4)$。在 (2) 取 $\eta=R^{-6d}$，即得 $\eta\sum d_e^2=o(1)$、双和除 $\eta$ 仍为 $o(1)$，且小梯度条件成立。于是好事件上对所有实际高斯源一致有

$$
     \log E e^{j\cdot\sigma}
       \le\tfrac12\langle j,C_*j\rangle+o(1),\qquad
                         C_*=\gamma\mathcal L^{-1}. \tag{4}
$$

在坏事件使用经典全指数 Gaussian domination，核 $C_0=\beta_c^{-1}\mathcal L^{-1}$。其常数只在丢弃这条指数小的尾时使用。对有限支撑源，经典移位配分式先对 $j=\mathcal L h$、紧支撑 $h$ 使用，再用 (2) 后的截断传递。由 Cauchy–Schwarz，坏事件的磁场指数平均至多为 $P(\mathrm{bad})^{1/2}(E_j e^{\langle j,C_0j\rangle})^{1/2}$。[Fröhlich–Simon–Spencer，指数 Gaussian domination，定理 2.1](https://math.caltech.edu/SimonPapers/65.pdf)

对 $C_0,C_*$ 的格高斯场，$\operatorname{Var}_{C_0}Q,\operatorname{Var}_{C_*}Q\to0$。理由是 $P$ 对应的带乘子至多 $1-m(p/K_0)$，对每个固定 $K_0$ 及充分大的 $R$ 成立。三维 Coulomb 平方核的 Hilbert–Schmidt 估计将高斯方差上极限上盖为 $C/K_0$。此处 $m$ 在零点附近满足 $1-m(z)\le C|z|^2$，对 $|p|\le K_0$ 的剩余 Fourier 积分也为 $O(1/K_0)$。特别，$P^{1/2}C_0P^{1/2}$、$P^{1/2}C_*P^{1/2}$ 的算子范数都趋零。此外 $\operatorname{Tr}(P C_0)\le CL$；单个插入模式的 $C_0$ 方差由 $C(1+|p|)^{-2}$ 上盖，将 $|\widehat a|$ 的快降包络与 $|\cdot|^{-2}$ 卷积即可。格上固定 $a$ 的 Fourier 和按 $2\pi R\mathbb Z^3$ 周期化，在 $|p|\le2L=o(R)$ 有同一上界。[格盒核与高能尾的证明](volume-band-power.md)

高斯二次指数的行列式公式遂给 $E_j e^{\langle j,C_0j\rangle}\le e^{CL}$。由于 $L\asymp R^d$，坏事件贡献为 $o(1)$。在好事件平均 (4)，扩为完整 $C_*$ 高斯指数，得到

$$
             E e^Q\le (1+o(1))E_{C_*}e^Q+o(1).
$$

## 若两点误差按幂消失

设 $\Delta_R=E_{C_*}Q-EQ=\operatorname{Tr}[P(C_*-G)]\ge0$。对早层权 $a_x$ 的格 Fourier 和有 $|\widehat a_R(k)|\le C_N R^3(1+R\operatorname{dist}(k,2\pi\mathbb Z^3))^{-N}$。故

$$
 0\le\Delta_R\le C R\int_{|k|\le s_j}D(k)d\bar k + C_N L^{4-N}=o(1).
$$

具体地，外部磁模式只含 $|p|\le2L$。$|k|\le s_j$ 上先将 $|\widehat a_R(k-p/R)|^2$ 对 $p$ 积掉，所得上界为 $CR^6$，再乘磁化规范 $R^{-5}$。外区 $R|k|\ge (9+o(1))L$ 可用 $D(k)\le C|k|^{-2}$，卷积尾由 $C R L^3\int_{|k|\ge s_j}|k|^{-2}(R|k|)^{-N}d^3k\le C_N L^{4-N}$ 支付。第一项由 $R\asymp s_j^{-1/\alpha}$ 及 $1+\delta>1/\alpha$ 趋零。

最后，$\log E_{C_*}e^Q-E_{C_*}Q=o(1)$，仍由高斯二次形式趋零的算子范数和方差得到。于是对 $Z=Q-EQ$，有 $Ee^Z\to1$。因 $EZ=0$ 且 $e^z-1-z$ 在任意 $|z|\ge\epsilon$ 上至少为 $c_\epsilon |z|$，得到 $E|Z|\to0$。由 (3) 的一致二阶矩及 $V_R^2$ 的一致四阶矩，先截断 $V_R^2$ 再去截断，随之有 $\operatorname{Cov}(Q,V_R^2)\to0$，与 (3) 矛盾。这证明 (1)。
