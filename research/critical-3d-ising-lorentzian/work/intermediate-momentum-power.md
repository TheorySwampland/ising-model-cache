# 两枚分离磁化观测迫使中间动量的谱功率反相关

取临界三维最近邻 Ising 无限自由态。假设 $q(R)=G(Re_1)=R^{-1}\ell(R)$，$\ell$ 正慢变，且 $\Lambda_R=1+\sum_{j=1}^R q(j)\to\infty$。用 $q(R)$ 归一化，穿孔紧集上的二点极限为 $1/|v|$，局部 Potter 上界排除接触项。由原模型的 Coulomb 协方差刚性，每个标度子列的固定宏观磁探针都满足 Wick 配对。以下给出这一分支上原格自旋本身的结论，沿用原转移 $D_R=RH$。[变化振幅的二点与径向估计](nonconstant-coulomb-response.md) · [Coulomb 协方差下的场刚性](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md)

取早层上固定非零实光滑小盘形状 $a\ge0$。记

$$
 M_R(p)=\frac{1}{R^2\sqrt{q(R)}}\sum_{x\in\mathbb Z^2}
                        a(x/R)e^{ip\cdot x/R}\sigma_x .
$$

取非负、径向递减的 $m\in C_c^\infty(\mathbb R^2)$，在单位盘等于一，在半径二以外为零。定义原自旋的横向谱功率

$$
 Q_R(L)=\int_{[-\pi R,\pi R]^2}m(p/L)|M_R(p)|^2\frac{d^2p}{(2\pi)^2}.
$$

只要 $1\le K<L$，$Q_R(L)-Q_R(K)$ 在每份自旋样本上都非负。选 $r_R\to\infty$ 满足 $r_R=o(R)$、$\Lambda_{r_R}/\Lambda_R\to0$，写 $L_R=R/r_R$。带功率只读 $K<|p|<2L_R$，其全部格点动量 $|p|/R\le 2/r_R$ 都趋零。另记 $M_R(g)$ 为用固定空间形状 $g$ 替换 $a$ 的零动量磁化。

## 真实谱功率的负协方差

将另一枚非零非负磁化盘 $g$ 放在欧氏整数层 $n_R$，其中 $n_R/R\to t>0$。对任意固定 $K\ge1$，

$$
 \lim_R\operatorname{Cov}\big(Q_R(L_R)-Q_R(K),M_R(g,n_R)^2\big)
 =-2\int m(p/K)\,|\widehat{a C_{t,g}}(p)|^2\frac{d^2p}{(2\pi)^2}<0, \tag{1}
$$

其中 $C_{t,g}(x)=\int g(y)(|x-y|^2+t^2)^{-1/2}d^2y$，Fourier 号约定为 $\widehat h(p)=\int e^{ip\cdot x}h(x)d^2x$。当 $K\to\infty$，(1) 的绝对值趋于 $2\int a(x)^2 C_{t,g}(x)^2d^2x>0$。对匹配的高斯场，同一协方差是非负数，因为带功率是实、虚磁模式平方的非负加权和，每个模式与 $M_R(g,n_R)^2$ 的 Wick 协方差都是两个实二点的平方和。

为证 (1)，写 $k_b(u)=b^{-2}\check m(u/b)$。只要 $2/b<\pi$，Fourier 反演给原格精确恒等式

$$
 Q_R(R/b)=\frac{1}{R^2q(R)}\sum_{x,u}a(x/R)a((x+u)/R)
                                      k_b(u)\sigma_x\sigma_{x+u}. \tag{2}
$$

$\sum_u|k_b(u)|\le C$，且 $|u|>Tb$ 的绝对行和对 $b\ge1$ 一致随 $T\to\infty$ 趋零。系数 $k_b$ 在位置空间可变号。对每个先固定的 $T$，在 $|u|\le Tr_R$ 上有 $\Lambda_{|u|}/\Lambda_R\to0$ 一致，因红外界给 $\Lambda_{Tr_R}-\Lambda_{r_R}\le C_T$。两个远端与早层各相隔至少 $n_R$。真实两电流避让公式因而将 $\operatorname{Cov}(\sigma_x\sigma_{x+u},\sigma_{y,n_R}\sigma_{z,n_R})$ 一致上盖为 $o(q(R)^2)$。余下 $u$ 仅用普通 Wick 上界 $C_t q(R)^2$ 付绝对尾，全部位置都被三个盘限制。由 (2) 得 $\operatorname{Cov}(Q_R(L_R),M_R(g,n_R)^2)\to0$。另一方面，固定 $K$ 只需 $|p|\le2K$ 的四个普通磁化探针。其锐时间层矩通过磁化时间连续性由该子列的固定测试极限得到，四阶矩的一致界允许对 $p$ 积分。两个跨组 Wick 配对给 (1) 的积分。零动量处 $\widehat{a C_{t,g}}(0)>0$，故积分严格为正。[固定测试的时间切片](sharp-time-trace.md) · [原双磁腿的避让界](nonconstant-coulomb-response.md)

式 (1) 也对真实的四枚可分别检测的磁化模式给出必要条件。设

$$
 d_R(p)=\operatorname{Cov}(|M_R(p)|^2,M_R(g,n_R)^2),\qquad z_- =\max(0,-z).
$$

对每个固定 $P$，$d_R(p)\to2|\widehat{a C_{t,g}}(p)|^2$ 一致于 $|p|\le P$。一致性来自光滑形状对 $p$ 的一致 Lipschitz 性和原磁化四矩。因此对任何正、连续、径向权 $w$ 满足 $\int_{|p|\ge1} w(|p|)^{-1}\,d^2p<\infty$，都有

$$
 \lim_R\ \sup_{1\le|p|\le2L_R}w(|p|)[d_R(p)]_-=\infty . \tag{3}
$$

若一列上左侧有界，则远区负质量由 $C/w$ 一致控制，固定紧区负质量趋零，与 (1) 给出的带内正常数负质量矛盾。例如可取 $w(r)=(1+r)^2[\log(2+r)]^{1+\delta}$，任意 $\delta>0$。出现负值的 $p$ 中，至少一个实余弦或实正弦磁化模式的平方与远磁化平方有该负协方差绝对值的一半。这两枚实探针各重复一次时，实际四阶累积量再扣去非负的两个跨腿平方，因而同样严格为负。若另有一致的可积下界 $d_R(p)\ge-C/w(|p|)$，(1) 即会排除该高斯子列。

## 原四点缺口的正动量分布

令 $V_R=M_R(g,n_R)$、$J_R(p)=E[M_R(p)V_R]$。整个 Brillouin 区 $\mathcal T_R=[-\pi R,\pi R]^2$ 上有非负密度

$$
 W_R(p)=2|J_R(p)|^2-d_R(p)
       =-\kappa_4(M_R(p),\overline{M_R(p)},V_R,V_R)\ge0 . \tag{5}
$$

确实，固定远端格点 $y,z$，Ding–Song–Sun 证明 $\operatorname{Cov}_{sF}(\sigma_y,\sigma_z)$ 在 $s=0$ 取得全局最大，这里外场沿任意有符号早层磁源 $F$ 改变。该标量在零外场的二阶导数是 $\kappa_4(\sigma_y,\sigma_z,F,F)$，故早端矩阵 $[-\kappa_4(\sigma_x,\sigma_{x'},\sigma_y,\sigma_z)]_{x,x'}$ 半正定。以非负 $g_y g_z$ 求和，再分别取余弦、正弦向量即可。有限自由盒先作微分，然后只须对固定四阶矩耗尽。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

以 $d\bar p=d^2p/(2\pi)^2$。由于 $\sigma_x^2=1$，Parseval 直接给 $\int_{\mathcal T_R}d_R(p)d\bar p=0$，故

$$
 Z_R=\int_{\mathcal T_R}W_R(p)d\bar p
   =2\int_{\mathcal T_R}|J_R(p)|^2d\bar p
   =\frac{2}{R^2q(R)}\sum_x a(x/R)^2 E[\sigma_xV_R]^2
   \longrightarrow Z=2\int a(x)^2 C_{t,g}(x)^2d^2x>0. \tag{6}
$$

写 $\Pi_R(dp)=W_R(p)d\bar p/Z_R$。固定紧动量集上的质量趋零，因为对应的真实固定测试满足 Wick 配对。另一方面 $2\int m(p/L_R)|J_R(p)|^2d\bar p\to Z$。下界可先用每个固定 $K$ 的 $m(p/K)$，再由 (6) 和连续 Parseval 令 $K\to\infty$。由 (2) 对应的真实功率协方差趋零，得到

$$
 \Pi_R(|p|\le P)\to0\quad (P\text{ 固定}),\qquad
                 \Pi_R(|p|>2L_R)\to0 . \tag{7}
$$

这样归一化以后，逃离每个固定宏观动量区的是完整的正迹质量。对于 $r_R=R^\alpha$ 的正 Coulomb 分支，(7) 的第二项上极限至多 $C[1+\log(1/\alpha)]^{-1/2}$。

远端也可取同一远层的两枚互异、独立选形状的非负磁化盘 $g,h$。将 (5) 中的远源平方换成 $M_R(g,n_R)M_R(h,n_R)$，Wick 项换成 $2\operatorname{Re}(J_{R,g}\overline{J_{R,h}})$。上面的逐远端证明按 $g_y h_z\ge0$ 求和，仍给整个缺口密度非负。其总迹趋于 $2\int a^2 C_{t,g}C_{t,h}>0$。两种平方源各自的 Parseval 等式给 $J_{R,g},J_{R,h}$ 的平方模在动量中一致紧，再用 Cauchy–Schwarz 即控制这项有符号 Wick 乘积的尾。因此完全相同的 (7)、(8) 对两枚分开的远盘成立。

还可由一条原磁腿直接定位这份质量的低端。在正 Coulomb 分支，对任意固定 $0<\delta<1$ 有

$$
 \liminf_R\Pi_R(|p|\le C R^\delta)
     \ge c\frac{\log(1/(1-\delta))}{1+\log(1/(1-\delta))}. \tag{8}
$$

选实非负的径向 $\psi\in C_c^\infty$，用 $m_1=(\psi*\check\psi)/\|\psi\|_2^2$，此处 $\check\psi(p)=\psi(-p)$。$m_1(0)=1$，$0\le m_1\le1$，其逆 Fourier 核非负且总质量为一。取 $b=R^{1-\delta}$，将 (5) 乘 $m_1(bp/R)$ 积分。如 (2)，得到对位置四点缺口的非负求和，位移权为这份逆核的 $b$ 尺度缩放。先只留 $|u|\le Tb$，$T$ 固定足够大，使其核质量有共同正下界。再将 $x/R$ 限在 $a$ 正值区的小盘，因 $b=o(R)$，$a((x+u)/R)$ 有相同的正下界。对每个这样的四元组，远端在 $tR+o(R)$ 层，交叉磁腿均有 $cq(R)$ 下界。径向接通估计给实际负四阶至少为 $cq(R)^2\Theta/(1+\Theta)$，其中 $\liminf\Theta\ge\log(1/(1-\delta))$。将正系数和归一化放回、用 (6) 除去 $Z_R$，即得 (8)。[物理接通的双边 Wiener 估计](native-ray-recurrence.md)

正谱和这些位置估计自身允许对数分布。为确切说明，将二维中心高斯动量密度、方差 $s^2$，按 $ds/(s\log R)$ 在 $1\le s\le R$ 上混合，再按 $2\pi R\mathbb Z^2$ 周期化到 $\mathcal T_R$。这个概率律的密度及全部整数位移 $u$ 的特征系数都非负。后者恰为

$$
 \frac{1}{\log R}\int_1^R\exp[-s^2|u|^2/(2R^2)]\,\frac{ds}{s}.
$$

当 $1\le|u|\le R$，将积分在 $s=R/|u|$ 分开即得 $\log(R/|u|)/\log R+O(1/\log R)$，误差一致。固定宏观动量盘质量趋零，而 $|p|\le R^\delta$ 的质量趋于 $\delta$。后一结论可先对未周期化高斯按 $s=R^\delta$ 分开，偏离阶跃的对数积分有界。周期化修正也只有 $O(1/\log R)$，因为未周期化落在 $\mathcal T_R$ 外的概率对 $ds/s$ 的积分有界。该概率族只检验原证明已经得到的动量和位置不等式。它显示即便两侧核都为正且每个固定正幂次内都有原量级质量，这几项信息仍允许所有固定动量测试趋零。

## 固定正实时间窗中的带功率

另取两枚互异的远盘 $g,h$，写 $B_R=M_R(g)M_R(h)$。固定的有界正时间开窗 $I$ 满足 $|x-y|<s<|x-z|$，其中 $x,y,z$ 分别在 $a,g,h$ 的支撑、$s\in\bar I$，且两侧留固定余量。对实非负非零 $\varphi\in C_c^\infty(I)$，有

$$
 \lim_{K\to\infty}\lim_R\int\varphi(s)
   \frac{\omega([B_R(s),Q_R(L_R)-Q_R(K)])}{2i}\,ds
 =2\int\frac{\varphi(s)a(x)^2g(y)h(z)\,ds\,d^2x\,d^2y\,d^2z}
 {\sqrt{s^2-|x-y|^2}\sqrt{|x-z|^2-s^2}}>0. \tag{4}
$$

因此每个充分大的固定 $K$ 就保有严格正下极限。这是原带功率本身的交换子。在匹配高斯参考中，该带的响应在先取 $R$ 再取 $K$ 的极限为零。

令 $Y_R(b)$ 为 (2) 的中心化向量。对任意固定热时间 $t>0$，$\|e^{-tD_R/2}Y_R(r_R)\|\to0$。确实，固定 $T$ 后，对 $|u|\le Tr_R$ 的每个双自旋向量使用真实避让估计其对角热核。另一层中的位移也为 $u$，耦合 $a(x/R)a((x+u)/R)$ 非负且一致有界。用三角不等式对 $u$ 以 $|k_{r_R}(u)|$ 求和。对 $|u|>Tr_R$ 用普通 Wick 对角热核和绝对尾。为传到实时间，固定任意 $0<\nu<1/2$。每个位移的双自旋在 $0\le D_R\le E$ 的谱质量至多 $C_\nu(1+E)^{2\nu}$，对上述空间系数与 $u$ 一致，这是原二维切片的 Potter 核行和。由同一三角不等式，该界对 $Y_R(r_R)$ 一致。$B_R\Omega$ 的中心化向量有一致范数。因此快降的 $\widehat\varphi$ 控制高能尾，有界能区趋零，$Q_R(L_R)$ 的总交换子读数趋零。[实时间谱尾证明](fused-retarded-observable.md) · [变化振幅时的谱增长](nonconstant-coulomb-response.md)

固定 $K$，$Q_R(K)$ 在频率积分中的每个槽都是固定形状磁化。上述四矩收敛首先确定所有正热时间的中心化交叉谱 Laplace 变换。两侧向量在固定 $K$ 的范数有共同上界，所以整个交叉谱在光滑实时间测试下收敛到两项高斯配对。写

$$
 T_g(x,s)=\int\frac{g(y)d^2y}{\sqrt{s^2-|x-y|^2}},\qquad
 S_h(x,s)=\int\frac{h(z)d^2z}{\sqrt{|x-z|^2-s^2}} .
$$

在该开窗上，高斯两条实时间磁腿为 $-iT_g$ 和 $S_h$。$Q_R(K)$ 的 Wick 虚部于是趋于

$$
 -2\operatorname{Re}\int m(p/K)\widehat{aT_g}(p,s)
           \overline{\widehat{aS_h}(p,s)}\frac{d^2p}{(2\pi)^2}.
$$

两份空间 Fourier 变换在该时间窗一致快降，因为各点离光锥有固定余量。令 $K\to\infty$ 并用 Parseval 便得到 (4)。匹配高斯的 $Q_R(L_R)$ 本身趋完整 Wick 配对，由 (2) 的近似恒等核和同一正热时间谱识别，故其带响应只剩这里快降的尾部。

在两侧常数倍 Coulomb 界且正振幅的分支，可取 $r_R=\lfloor R^\alpha\rfloor$，固定 $0<\alpha<1$。由加权径向界，(1) 两侧之差的绝对值的上极限至多 $C_t[1+\log(1/\alpha)]^{-1/2}$。(4) 原带功率与固定 $K$ 极限公式之差的绝对值的上极限至多 $C_\varphi[1+\log(1/\alpha)]^{-1/4}$。常数独立于 $K$，因为误差仅来自 $Q_R(L_R)$ 这一端。先选任意充分大的固定 $K$，再取充分小的固定 $\alpha>0$，(1) 的严格负号、(3) 的发散和 (4) 的严格正号均保留。这将所需真实响应定位在 $K<|p|<2R^{1-\alpha}(1+o(1))$。

实时间窗和两枚远磁化盘已固定。带内每个绝对平方也是两枚真正线性磁化模式的乘积；式 (3) 容许承载负响应的宏观动量随 $R$ 趋于无穷。要从它推出固定四枚探针的非高斯性，仍须用原模型控制这一负质量的动量尾。
