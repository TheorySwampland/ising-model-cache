# 库仑尺度上两条真实磁骨架的接近概率

取三维原临界无限自由态。写 $G(x)=\langle\sigma_0\sigma_x\rangle$。令 $L(R)=\int e^{-Rm}\rho(dm)$ 为[原格点态 Yukawa 稿](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)所用的正谱 Laplace 变换，$U(R)=\int_0^R L(s)\,ds$。对充分大的整数 $R$ 定义
$$
 v_R=\frac{R L(R)}{U(R)},\qquad \zeta_R=1-v_R+R^{-1/2}.
$$
沿用原稿的全阶格差余项及其解析与转移谱支撑输入。存在固定 $\alpha,c,C>0$，当 $\zeta=\zeta_R$ 充分小时，对每个两两格距均在 $[R\zeta^\alpha,R\zeta^{-\alpha}]$ 的四元组，均有
$$
 \frac{-U_4(x_1,x_2,x_3,x_4)}{2G(x_1-x_2)G(x_3-x_4)}
 \le C\zeta^\alpha .                                                   \tag{1}
$$
常数对位置、方向、配对一致。分别在两份独立的 $x_1x_2$ 和 $x_3x_4$ 原源电流中选取奇边骨架 $\Gamma_1,\Gamma_2$，使用任一只依赖奇偶图的确定取路规则。则对同一批四元组还有
$$
 {\mathbb P}\{\operatorname{dist}_1(\Gamma_1,\Gamma_2)
                 \le c\log(1/\zeta)\}\le C\zeta^{\alpha/2}.           \tag{2}
$$
概率包含两条整骨架，接近处可在四端以外任意远。这给原磁端的定量点态估计；所测的是两份真实有源电流。

此前的[平方泡幂界](../../critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md)已由反泡下界和库仑刚性给出 $p_*>1$，而[原磁球的库仑损失](../../critical-3d-ising-uniqueness-scale-path/work/bubble-coulomb-loss.md)用平方泡储量限制了平台持续时间。以下增加的是各具体四端的会合上界、按同一小参数定量的骨架间距及原四阶缺口。(1) 不使用反泡下界。将其与反泡下界合用可以比较同一尺度上两种原磁位移。

## 点自旋的离散 Laplacian 反射范数

令 $z=Rm$，$d\pi=e^{-Rm}d\rho/L(R)$。精确积分给
$$
 \frac1{v_R}-1=E_\pi[(e^z-1-z)/z],\qquad E_\pi z\le2(v_R^{-1}-1).
$$
$z=0$ 取连续值。下文 $\zeta$ 小，$v_R\ge1/2$。由[原折叠壳的比较](endpoint-density.md) $U(R)\gtrsim\sqrt R$，有 $1/(R L(R))\le C R^{-1/2}$。在 $0<s\le1$，$e^{(1-s)z}-1\le C s^{-1}(e^z-1-z)/z$。在 $s\ge1$ 用 $1-e^{-(s-1)z}\le(s-1)z$。从而
$$
 \left|\frac{L(sR)}{L(R)}-1\right|\le
 \begin{cases}
 C\zeta/s,&0<s\le1,\\
 C\zeta s,&s\ge1 .
 \end{cases}                                                         \tag{3}
$$

在格距 $R^{-1}$ 定义 $X(u)=\sqrt{R/L(R)}\,\sigma_{Ru}$，$g_R(u)=E[X(0)X(u)]$，$F_R(u_1,\ldots,u_4)=-\kappa_4(X(u_1),\ldots,X(u_4))$。令 $\Delta_h$ 为步长 $h=R^{-1}$ 的三维标准离散 Laplacian，含因子 $h^{-2}$。给定 $0<a<1<\Lambda$，取 $\zeta/a$ 及 $\zeta\Lambda$ 小，$aR\gg1$。则 (3) 与原格 $O(|x|^{-2})$ 余项给 $g_R(u)\asymp1/|u|$ 于 $c_1 a\le |u|\le C_1\Lambda$，其中 $c_1,C_1$ 固定。

若中心 $u$ 离一枚真实格镜面的距离在 $[c_1a,C_1a]$，记反射为 $\vartheta$。对 $Y=\Delta_h X(u)$，有
$$
 0\le E[(\vartheta Y)Y]
      =(\Delta_h^2 g_R)(u-\vartheta u)\le C a^{-D}\zeta                \tag{4}
$$
其中 $D$ 为某固定有限数。这里相邻自旋组成的点差分具有分离支撑。证明时以 $K_R(v)=L(R|v|)/(4\pi L(R)|v|)$ 替代 $g_R$。原点态稿的四阶格差余项在 $\Delta_h^2$ 中至多为 $C(RL(R))^{-1}a^{-6}$，中心差分可写成前向差分的平移。核的连续 $\Delta^2$ 在距离 $s\asymp a$ 离开原点处为 $E_\pi[z^4 e^{(1-s)z}]/(4\pi s)$。对 $z\ge0$ 有 $z^4 e^{(1-s)z}\le C a^{-5}(e^z-1-z)/z$，由小 $z$ 泰勒式及大 $z$ 的 $z^5e^{-s z}$ 上界得到。离散平方 Laplacian 与连续值的差至多为 $C R^{-2}a^{-D}$。确实在该小邻域每个六阶导数的绝对值至多 $C a^{-7}L(c_2aR)/L(R)$，由 (3) 最后一比值有界。合计即为 (4)。

## 互异格点上的最大值比较

令 $d_{ij}=|u_i-u_j|$，在 $\min d_{ij}\ge a$、$\max d_{ij}\le\Lambda$ 的格点构形上工作。从离重心最远的一根以外的三个根中，[单质量几何引理](../../critical-3d-ising-stress-scale-path/work/single-mass.md)可选一根 $i$、一个坐标轴或面对角法向，使该根在此方向是严格投影极值，与其余三根的投影间距至少 $c_3 a$。定量间距由三个单位差向量的紧性给出。取一枚平行的真实格镜面，距所选根 $c_4 a+O(h)$，其中 $c_4>0$ 足够小。六点 Wick 上界使另一侧三根乘积的反射平方范数至多 $C a^{-3}$。原格反射正性、(4) 与 Cauchy–Schwarz 上盖四点中的点差分；对断开配对中的含差分二点同样操作。于是每个构形至少有一个上述根满足
$$
                    |\Delta_{h,i} F_R|\le C a^{-D}\sqrt\zeta .        \tag{5}
$$
这里和下文的 $D$ 均可统一放大一次。测试的原自旋位置可任取。

将[单位质量的有限尺度比较](quantitative-single-mass.md)用于零质量并保留格网。取该几何引理中固定 $1/3<\beta<1/2$，设
$$
 P=\prod_{j<k} d_{jk}^{-\beta},\qquad V=\sum_{j<k} d_{jk}^{-1}.
$$
所选根满足连续 $\Delta_iP<0$、$\Delta_i V=0$。由四阶泰勒余项，$\Delta_{h,i}P$、$\Delta_{h,i}V$ 均至多 $C h^2a^{-D}$。令 $\delta\in(0,1)$，取 $\Lambda=\delta^{-2}$、$a=\delta^b$，固定 $b>10+2/(\beta-1/3)$。换源三种配对给 $0\le F_R\le C P^{1/(3\beta)}$。在最短边为 $a+O(h)$ 的边界层，$P\ge c(a\Lambda^5)^{-\beta}$，故 $F_R\le\delta P$。在直径为 $\Lambda+O(h)$ 的边界层，配对直径及另一边给 $F_R\le (C/\Lambda)V\le\delta V$。两者对充分小的 $\delta$ 成立。

为支付零质量方程的误差，置 $\bar u=\sum u_j/4$，$Q=8\Lambda^2-\sum_j|u_j-\bar u|^2$。在稍扩张的域内 $0<Q\le8\Lambda^2$，对任一根有精确 $\Delta_{h,i}Q=-9/2$。取 $E=C a^{-D}(\sqrt\zeta+h^2)$，常数充分大。在公共格平移的商上，配置集有限。若 $F_R-\delta(P+V)-E Q$ 有正的内部最大值，在 (5) 所选根上的离散 Laplacian 应非正，而 (5) 和 $Q$ 的等式给严格正下界。边界层已支付，故
$$
                F_R\le \delta(P+V)+8 E\Lambda^2 .                      \tag{6}
$$
先固定小 $\gamma>0$，令 $\delta=\zeta^\gamma$，使 $\gamma(bD+5)<1/2$，必要时进一步缩小以保证 (3) 和 $aR\gg1$。则 $8E\Lambda^2\le C\delta$。在所有互距处于 $[\zeta^\alpha,\zeta^{-\alpha}]$ 的构形，$P+V\le C\zeta^{-(6\beta+1)\alpha}$，而 $g_R(u_i-u_j)g_R(u_k-u_l)\ge c\zeta^{2\alpha}$。再固定足够小的 $\alpha>0$，使这些构形均在比较域内部并有 $\gamma>(4+6\beta)\alpha$。代入 (6) 得 (1)。

对于任一固定非负光滑紧支窗 $\psi$，其真实方差归一四阶缺口另满足
$$
                                 d_R(\psi)\le C_\psi\zeta^\gamma .     \tag{7}
$$
这里 $\psi$ 非零。固定盒内的归一协方差总质量有界，由 $U(R)/(RL(R))=1/v_R$、壳求和及 (3) 即得。窗方差在其正平台两枚分离小球上有统一正下界。在 (6) 的固定盒格点和中，$P$ 可用六项 $d_{ij}^{-6\beta}$ 的平均上盖，因 $6\beta<3$ 可积且离散和一致有界，$V$ 同理。最短距离不足 $a$ 的部分，取避开该近对的一种配对，逐个锚点求余下两条腿，利用上述固定盒质量界只付 $O((a+h)^3)$。不论磁端是否重合均适用。于是得到 (7)。

## 两条骨架与两种原磁位移

两独立有源电流的精确换源公式，将 (1) 左侧识别为并图中两源分量接通概率。给定两份电流的全部边奇偶，若两条选定骨架的最短 $\ell^1$ 距离不超过 $k$，按奇偶图选取连接它们的一条至多 $k$ 步的确定简单格路。奇数边已开。对于两流都是偶数的边，条件两流全空的概率为 $\operatorname{sech}^2\beta_c$；不同边条件独立。故并图接通的条件概率至少为 $p_0^k$，$p_0=1-\operatorname{sech}^2\beta_c>0$。取 $k=\lfloor c\log(1/\zeta)\rfloor$、$c$ 足够小，(1) 给 (2)。这些操作可在无限态的奇偶图上用局部条件独立实现，或先耗尽自由盒；两固定有限源在其原电流中几乎必可由有限奇边路连接。[真实横键开边与换源](spectral-band.md) · [原源电流的骨架](https://arxiv.org/pdf/2011.02814)

这项估计还控制多个接近位置。改用两份电流各自包含磁源的整个奇边分量，令 $N_h$ 为它们之间长度至多 $h$ 的两两边不交格路的最大条数。若两分量在某站相交，规定 $N_h=\infty$。对有限条桥先以奇偶图作可测选择。条件独立性给并图接通概率至少 $1-(1-p_0^h)^{N_h}$，于是
$$
       E[\min(1,p_0^h N_h)]\le C\zeta^\alpha .                         \tag{9}
$$
有限条的结论经单调极限包括无穷值。特别对任意固定 $\tau>0$，取 $h=\lfloor\tau\log R/(2|\log p_0|)\rfloor$，则 $P(N_h\ge R^\tau)\le C\zeta^\alpha$。这在 $\zeta$ 下降很慢时仍约束长达 $\log R$ 的桥，并允许桥的选择依赖两张真实奇图。

同一 $R$ 上，在欧氏格球内分别按 $G(x)$ 与 $G(x)^2$ 抽选一个伙伴站，所得位移律记为 $\nu_{1,R},\nu_{2,R}$。前者是原 FK 根簇按球内站数偏置后抽伙伴，后者是两份独立无源电流的根簇作同样抽样。取 $\theta=\sqrt\zeta$，有
$$
 \nu_{1,R}(|x|\le\theta R)\le C\zeta,\qquad
 \nu_{2,R}(|x|>\theta R)\le C_\psi\zeta^\gamma .                      \tag{8}
$$
对于第一项，$\int_0^R[L(s)-L(R)]ds=O(\zeta R L(R))$ 给
$\int_0^{\theta R}s L(s)ds\le C R^2L(R)(\theta^2+\theta\zeta)$。以径向递减核按单位格胞逼近，球质量的总绝对误差 $O(1+\theta R)$，其中包括原径向展开余项。分母至少为 $cR^2L(R)$，故格误差也受 $C\zeta$ 上盖。对于第二项，(3) 使 $\theta R\le|x|\le R$ 上 $G(x)\le C L(R)/|x|$，原格误差 $O(|x|^{-2})$ 也能吸收。故外环平方和至多 $C R L(R)^2$。将[原窗反泡下界 (2)](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)与 (7) 合用，$R L(R)^2/B_R\le C d_R(\psi)\le C_\psi\zeta^\gamma$，这里固定倍数盒、球的泡量由 MMS 可比。这证明 (8)。此前的[同球库仑损失](../../critical-3d-ising-uniqueness-scale-path/work/bubble-coulomb-loss.md)已有平方泡参与比的线性估计，(8) 的主要用途是给两种真实连通试验指定同一个随误差收缩的半径。

在 $p_*=3/2$ 且[端点高振幅尺度的半密度取得等号](scale-dispersion.md)时，达到等号的各前缀上，任一高于原门槛的固定连续振幅集内有相对全密度的时刻满足 $v_R\to1$（此处为测度收敛，可选共同的迟缓阈值）。把实半径向下取整不影响这一判据：$-\partial_R\log L=O(\log R/R)$，$0<v_R\le1$，故 $v$ 在一格内的振荡趋零。因此在这些前缀的近半数对数尺度上，(1) 同时适用于全部所列的宏观四端，(2) 中要求接近的格距可趋于无穷。现有估计允许两条真实磁路在三维避开这类增长的格距，因而尚未从此几何限制推出严格占比或 $p_*<3/2$。

## 用两个原格球读出整个库仑平台

取欧氏格球易感率 $H_R=\sum_{|x|\le R}G(x)$。上面的 (1)、(2)、(7)、(8)、(9) 还可将 $\zeta_R$ 换成只需两个原格球的
$$
                    e_R=\left(1-\frac{H_{2R}}{4H_R}\right)_+
                                      + R^{-1/3}.                     \tag{10}
$$
若只知某个 $S\ge2R$ 与 $0\le\epsilon\le1/2$ 满足
$$
                     H_S/H_R\ge(1-\epsilon)(S/R)^2 ,
$$
则对 **每个** 满足 $[r,2r]\subset[R,S]$ 的整数 $r$，这些式子中共同的小参数均可取 $C(\epsilon+R^{-1/3})$。例如在该整个内区，对任一组满足相应互距条件的四端，给定两种独立奇图的全部信息后所选出的边不交近桥数遵守 (9) 的同一无条件上界。这里 (7) 控制实际磁窗四阶缺口，(1) 则控制指定四点；两者都用该平台两端的普通二点球和触发。

为证，沿用[原球的积分比较与单步损失](../../critical-3d-ising-uniqueness-scale-path/work/bubble-coulomb-loss.md)，写
$$
 k(z)=2\int_0^1 u e^{-uz}du\asymp(1+z)^{-2},\quad
 A_R=\int k(Rm)\rho(dm),\quad
 d\widehat\pi_R=k(Rm)d\rho/A_R,\quad H_R^Y=\tfrac12 R^2 A_R .
$$
$H_R/H_R^Y=1+O(R^{-1/3})$，且 $A_R$ 递减。$1-k(2z)/k(z)\asymp\min(z,1)$，从而
$$
 {\mathbb E}_{\widehat\pi_R}\min(1,z)\le C e_R,\qquad z=Rm.
$$
改用 $\sqrt{R/A_R}\,\sigma$ 归一点场。其参照协方差是 $(4\pi s)^{-1}E_{\widehat\pi_R}[e^{-sz}/k(z)]$。当 $0\le z\le1$，被积函数与一的差至多 $C(1+s)z$；当 $z>1$，差的绝对值至多 $C(1+s^{-2})$。同理在 $s\asymp a$ 的镜面间距，有 $z^4 e^{-sz}/k(z)\le C a^{-6}\min(1,z)$。空间六阶导数以同一谱积分给 $C a^{-D}$，而格差余项中的 $(R A_R)^{-1}\le C R^{-1/3}$。因此在 (3) 的扩大环域采用 $C(1+s+s^{-2})e_R$ 的相对误差，(4) 则原样采用 $C a^{-D}e_R$。再将 $\gamma,\alpha$ 缩小到共同的固定正数，使 $e_R a^{-2}$ 也足够小，(5)–(7) 及奇偶桥的全部证明均适用。

对 (8)，$k(\theta z)/k(z)\le C[1+\theta^{-2}\min(1,z)]$，取 $\theta=\sqrt{e_R}$ 便有 $H_{\theta R}^Y/H_R^Y\le C e_R$。因 $\theta R\to\infty$，可直接返回实际球。对于 $\theta\le s\le1$，上述相对误差有常数上界，故外环仍以 $C R A_R^2$ 支付。使用 (7) 及同球反泡下界即得第二项。最后若只给 $[R,S]$ 两端的条件，$A_S/A_R\ge1-\epsilon-O(R^{-1/3})$，其单调性将同一亏损率上盖到每个内部的 $A_{2r}/A_r$。用同球比较返回 (10)，证明整段共同估计。这个推论补充了已有的同一区间平方泡储量预算，仍允许充分大的平方泡历史支持稀少或很长的库仑平台。

## 允许增长的指定磁端数

令 $S_{2n}(\mathbf x)=\langle\prod_{i=1}^{2n}\sigma_{x_i}\rangle$，$W_{2n}(\mathbf x)$ 为逐对使用同一份原格 $G$ 所得的 Wick 配对和。在 (1) 的距离带中取任意 $2n$ 个互异格点。有与 $n$ 无关的常数使
$$
               0\le 1-\frac{S_{2n}(\mathbf x)}{W_{2n}(\mathbf x)}
                        \le C\binom n2\,\zeta^\alpha .                 \tag{11}
$$
式 (10) 及整段球易感率平台同样适用。标准 Ising 多点换源不等式将 $W_{2n}-S_{2n}$ 上盖为 $\tfrac32\sum_{|I|=4}(-U_4(x_I))S_{2n-4}(x_{I^c})$。对每个四标号集用 (1) 的三个配对取平均，得到 $-U_4(x_I)\le C\zeta^\alpha W_4(x_I)$。余项用 $S\le W$。在 $\sum_I W_4(x_I)W_{2n-4}(x_{I^c})$ 中，每副完整配对恰被重复 $\binom n2$ 次，因为只需指定 $n$ 对中的哪两对属于 $I$，从而得到 (11)。因此在这些可由真实二点识别的尺度上，即使 $n$ 随 $R$ 增长，只要 $n^2\zeta^\alpha\to0$，指定位置的完整 $2n$ 点磁矩也有相对误差趋零的原格 Wick 公式。[Aizenman–Duminil-Copin，式 (6.44)，通用原格换源式](https://arxiv.org/html/1912.07973v4#S6.SS3)
