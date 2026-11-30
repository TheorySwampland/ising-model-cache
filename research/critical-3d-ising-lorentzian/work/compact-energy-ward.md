# 原自旋平方在固定偶能窗中的动量和规则

在精确临界、零场、三维最近邻 Ising 无限自由态的全部 SQ 尺度上，可固定三枚横向小盘 $a,b,d$、一个避开零的紧偶能窗及一个紧横向动量窗。给定充分大的固定 $K$，每个充分大 SQ 尺度满足以下二择。或者一枚固定平滑体磁化有正常数的负四阶累积量，或者在同一份原模型内，一磁化奇态从真实宏观横向动量 $K<|k|<o(R)$ 的区间返回上述偶窗，对固定的两磁端付出有符号的常数振幅。奇态的能量满足 $RH\ge cK$，可超过整个偶窗。同二点的格高斯模型在该返回中逐尺度严格给零。第一项的形状及其常数可以依赖 $K$，第二项的振幅下界和末端波包统一于 $K$。这里只需 SQ 的 $3/2$ 次包络，包含端点记录。[原格磁谱锥](lattice-magnetic-cone.md) · [原 SQ 归一化](ordered-packet-supply.md)

## 对同一自旋两次插入

用 $h_R$ 表示 SQ 高度，$D=RH$，以 $\mathsf P$ 表示 Brillouin 区 $[-\pi R,\pi R]^2$ 中的宏观横动量算符，$U_v=\exp(-iv\cdot\mathsf P/R)$ 使 $U_vZ_xU_v^{-1}=Z_{x+v}$。取非零非负 $a,b,d\in C_c^\infty(\mathbb R^2)$，$X_g=R^{-2}h_R^{-1/2}\sum_x g(x/R) Z_x$，$B=X_b X_d-\omega(X_bX_d)$。此切片规范与题面相差有正上下界的标量。对实偶动量乘子 $w$ 置

$$
V_R(w)=\frac1{R^2h_R}\sum_x a(x/R)^2 Z_x w(\mathsf P)Z_x\Omega .
$$

在中心化的固定末端读出上，$Z_x^2=1$ 精确给出

$$
\mathcal L_R(w)+\mathcal L_R(1-w)=0,\qquad
\mathcal L_R(w)=
 \langle B\Omega,\zeta(\mathsf P)f(D)V_R(w)\rangle . \tag{1}
$$

这里 $0\le f\in C_c^\infty((0,\infty))$，$0\le\zeta\in C_c^\infty(\mathbb R^2)$ 实偶。所有算符在固定 $R$ 的横向热力学极限中使用。光滑动量乘子的格卷积核可先截空间尾，$f(D)$ 可用 $e^{-D}$ 的多项式逼近，因此均能由原整数转移识别。对 $w=1$ 直接用格点自旋平方即可。

选固定非负径向递减的 $m\in C_c^\infty(\mathbb R^2)$，在单位盘上为一，半径二以外为零，记 $m_K(k)=m(k/K)$。只要 $2K<\pi R$，作用在 $Z_x\Omega$ 上的真动量乘子 $m_K(\mathsf P)$ 恰是横向平移的卷积。由此有原切片上的精确式

$$
V_R(m_K)=\frac{1}{R^4h_R}\sum_{x,y}
 a(x/R)^2\,K^2\check m(K(y-x)/R)\,Z_xZ_y\Omega . \tag{2}
$$

采用 $\check m(v)=\int e^{ik\cdot v}m(k)d^2k/(2\pi)^2$。固定 $K$ 时，(2) 是四磁端中的一枚平滑双源。近边两个位置均可独立求和。$K$ 变大后，(1) 仍然精确。

## 固定末端如何取得正的参照

匹配高斯场使用原格的单磁化谱构造 Fock 转移。用上标 $\mathrm G$ 表示其中的量，记 $W_R$ 为 $V_R^{\mathrm G}(1)$ 去掉真空分量。即使 $W_R$ 的零时范数随尺度增长，任一固定正热时间后的范数仍一致有界。设 $t$ 为正整数、$a_x=a(x/R)$，则直接收缩给

$$
\langle B^{\mathrm G}\Omega,e^{-tD^{\mathrm G}}W_R\rangle
     = \frac2{R^2}\sum_x a_x^2\,C_{t,b}(x) C_{t,d}(x),\quad
C_{t,b}(x)=\frac1{R^2h_R}\sum_y b(y/R)G((x-y,tR)). \tag{3}
$$

把三枚盘选在 SQ 内窗中，使 $t=1$ 时全部跨距小于该窗的点态下界半径，可使三枚支撑互不相交。于是 (3) 在 $t=1$ 有正常数下界。滑动红外估计 $G(z)/h_R\le C R/|z|_\infty$ 于 $|z|_\infty\gtrsim R$，使 (3) 在 $t=T$ 至多为 $C/T^2$。同时 $\|e^{-D^{\mathrm G}/2}W_R\|^2$ 是两条跨一整层的 Wick 腿的平方和，至多为常数，$\|B^{\mathrm G}\Omega\|$ 亦由 SQ 平面方差一致上界。[跨窗归一化及长时磁腿](ordered-packet-supply.md)

先固定充分大的整数 $T$，再把 $e^{-E}-e^{-TE}$ 乘一枚支撑紧含 $(0,\infty)$ 的光滑截止得到 $f(E)$。在范数 $\sup_{E\ge0}e^{E/2}|\cdot|$ 中，去掉的两端可任意小。最后在 $B^{\mathrm G}\Omega$ 上乘固定紧动量截止 $\zeta$，在大盘中等于一。平移一次 $B^{\mathrm G}$ 的差分范数为 $O(R^{-1})$，由两枚固定光滑形状的差分、离散 Leibniz 及切片四矩界得到。谱定理使动量尾的范数随盘半径一致趋零。这样选出的 $f,\zeta$ 和 $c_0>0$ 在所有充分大 SQ 尺度满足

$$
\operatorname{Re}\langle B^{\mathrm G}\Omega,\zeta(\mathsf P^{\mathrm G})
 f(D^{\mathrm G})W_R\rangle\ge 4c_0. \tag{4}
$$

设 $B_0=\sup\operatorname{supp}f$，原格磁谱锥写作 $D\ge c_1|\mathsf P|$，调整常数以用欧氏范数。一次高斯磁化插入使真空只到一粒子，第二次插入回到真空或产生对称二粒子，二粒子总能量至少为第一个粒子的能量。因 $f(0)=0$，在该末端的 Fock 矩阵元中，中间一粒子实际满足 $|\mathsf P|\le B_0/c_1$。于是只要 $K>B_0/c_1$，

$$
\mathcal L_R^{\mathrm G}(m_K)=\mathcal L_R^{\mathrm G}(1)\ge4c_0
\quad\text{（取实部）},\qquad
\zeta(\mathsf P^{\mathrm G}) f(D^{\mathrm G})V_R^{\mathrm G}(1-m_K)=0 .
\tag{5}
$$

这里使用的动量与能量关系是逐格尺度的原单磁化联合谱支撑。(3)–(5) 使用同一 $R$ 上的实际二点。

## 低动量项的固定四磁端

对每个固定 $K$ 和 $\varepsilon>0$，有一枚固定非负光滑三维形状 $F=F_{K,\varepsilon}$ 和有限常数 $C_{K,\varepsilon}$，使所有充分大 SQ 尺度满足

$$
 |\mathcal L_R(m_K)-\mathcal L_R^{\mathrm G}(m_K)|
 \le \varepsilon+C_{K,\varepsilon}
       [-\kappa_4(\Psi_R(F),\Psi_R(F),\Psi_R(F),\Psi_R(F))] . \tag{6}
$$

说明逼近如何在零时间层实施。对任一 Schwartz 双空间核 $J(s_1,s_2)$，其格上双磁化向量为 $R^{-4}h_R^{-1}\sum_{x,y} J(x/R,y/R)Z_xZ_y\Omega$。原四点的 Wick 上界使其范数至多 $C\sup(1+|s_1|+|s_2|)^l|J(s_1,s_2)|$，固定充分大的 $l$ 即可。具体地，在四槽中以三个配对逐项求和，每条归一磁腿在近横距由 $(|s-s'|+R^{-1})^{-3/2}$ 上盖，远横距由常数上盖，两个端点各留一份可积快降权。此证明对匹配高斯相同。因此可把 (2) 的固定核以有限个紧支撑光滑形状的积逼近，先截尾，再在紧盒上用有限积划分逼近。真空分量由 $f(0)=0$ 消去。

$\zeta(\mathsf P)B\Omega$ 是 $B\Omega$ 平移的快降卷积，可先截位移尾，再以有限个固定宏观平移逼近，在两份模型内的误差一致可控。固定光滑形状的平移差在切片 $L^4$ 中至多为 $C(|u-u'|+R^{-1})$，格点平移以最近格点实现。把 $f(D)$ 作为 $e^{-D}$ 的连续函数在 $[0,1]$ 上作一致多项式逼近，有限双源与 $B$ 的范数界支付误差。如此留下的每项实际减高斯均是四枚固定尖锐层形状的 Euclidean 累积量，层距为非负整数个 $R$ 步。若保留 $B$ 的中心化，二点项在两份模型中逐项相等。将每层变成充分窄且固定的光滑时间层，用尖锐层时间平移 $L^2$ 误差与其他切片的 $L^6$ 界，误差可一致压小。取 $F$ 盖住最后有限项的全部绝对系数形状，逐点 $-\kappa_4\ge0$ 给 (6)。原规范与 $h_R$ 规范的固定倍数费用可吸收进 $C_{K,\varepsilon}$。[原层的时间平移及混合矩控制](sharp-time-trace.md) · [分离读数向固定原磁源的传递](crossed-light-cone.md)

(1)、(5)、(6) 已给全奇谱上的二择。取 $\varepsilon=c_0$，若 (6) 右端的固定磁缺口项小于 $c_0$，则 $\operatorname{Re}\mathcal L_R(1-m_K)\le-2c_0$。原末端与这一奇腿之间已有真实的硬能隙。

## 去掉晶格动量大的部分

原两份有源电流的固定近根接通定理，还可把同一读数放进上端为 $o(R)$ 的真实宏观动量带。在原格点数列上慢选 $u_R\to\infty$、$u_R=o(R)$，使 $|v|\le M u_R$ 的近根在远端距为 $\delta R$ 时，真实避让率对每对固定 $M,\delta>0$ 一致趋零。令 $L_R=R/u_R$。对固定 $s>0$ 及格上位移 $v$，写

$$
Y_{R,v}=\frac1{R^2h_R}\sum_x a_x^2[Z_xZ_{x+v}-G((v,0))]\Omega .
$$

在正整数热距 $2\lfloor sR\rfloor$ 处，两个跨组配对中的所有腿均有 $C_s h_R$ 上界，与 $v$ 无关。因此 $\|e^{-\lfloor sR\rfloor H}Y_{R,v}\|\le C_s$。当 $|v|\le M u_R$，用两条跨组 Wick 腿各乘原配对的避让率的精确换源式，上述范数一致趋零。$v=0$ 的向量恒为零。由于所有跨组距离均由热间隔保障，这里不需零时刻的二维平方核可积性。[固定近根的原四端接通率，式 (2)](current-ergodic-intersection.md) · [两份避让的热核公式](fused-mass-continuum.md)

将 (2) 用于 $L_R$，其格位移权是 $u_R^{-2}\check m(v/u_R)$。绝对行和一致有界，$|v|>M u_R$ 的绝对尾随 $M$ 一致趋零。故 $V_R(m_{L_R})$ 的中心化部分在正热时间后的范数趋零，再用 $|f(E)|\le C_s e^{-sE}$ 可得

$$
\|\zeta(\mathsf P) f(D)V_R(m_{L_R})\|\longrightarrow0. \tag{7}
$$

综上，在 (6) 的固定磁缺口项小于 $c_0$ 的充分大尺度上，

$$
\operatorname{Re}\mathcal L_R(m_{L_R}-m_K)\le-c_0 .
\tag{8}
$$

(5) 使匹配高斯的相同带在该紧偶窗给零。动量权非负，支撑在 $K<|\mathsf P|<2L_R$；奇腿直接从 $Z_x\Omega$ 产生，故原格硬锥使 $D\ge c_1 K$ 在每个保留的奇态上成立。沿任一高斯 SQ 子列，每个先固定的 $K>B_0/c_1$ 均有 (8)。可以对角选 $K_R\to\infty$、$K_R=o(L_R)$，使真实奇能的硬下端发散并保留 (8)。这给出了固定偶能窗必须从高奇能获得的总和，含一般质量谱及 Huygens 所对应的纯 Coulomb 情形。偶窗检验只用同一原模型的两枚远磁端。

还可按真实奇动量的二进环带读出一次收益。以 $m_{2S}-m_S$ 拆开 (8) 的乘子，末层改为 $m_{L_R}-m_S$。至多 $1+\lceil\log_2(L_R/K)\rceil$ 个非负乘子中，至少一个给 $\operatorname{Re}\mathcal L_R\le-c_0/[1+\lceil\log_2(L_R/K)\rceil]$。对应的奇能下端还随该环带半径增长。

## 一枚真实空间模式能保证的振幅

给 $a$ 乘 $e^{ip\cdot x}$，以 $M(p)=X_{a e^{ip\cdot x}}$ 表示同一盘的切片磁化。对 $Q(S)=\int m(p/S)M(p)^*M(p)\Omega\,d^2p/(2\pi)^2$，在两份模型上均有

$$
\|f(D)[Q(S)-V_R(m_S)]\|\le C/S,\qquad 1\le S\le L_R . \tag{9}
$$

在位移 $v$ 上，二者的系数分别为 $a_xa_{x+v}$ 与 $a_x^2$，其差至多是 $C\min(1,|v|/R)$ 乘早盘指标。上一节在正热时间控制 $Y_{R,v}$ 的普通 Wick 行和界对取绝对值后的这些系数同样成立。卷积核的位移一阶绝对矩为 $O(R/S)$，$f$ 去除真空，故得 (9)。

在 (8) 留下常数的尺度，令 $K$ 充分大而固定。取实部，并用 (9) 分别估计原模型和匹配高斯模型，$K<|p|<2L_R$ 中的真实模式 Wick 差按 $m_{L_R}(p)-m_K(p)$ 积分至少付出 $c_0/2$ 的负读数。还有一个直接在真奇谱上读的版本。取 $0<\gamma<1$，在两枚磁化之间插入实偶乘子 $J_p(\mathsf P)$，在 $p,-p$ 周围半径 $(1+|p|)^\gamma$ 的两个圆盘上等于一，并在两倍半径之外为零。$K$ 足够大使两盘分开。只要 $K<|p|<2L_R=o(R)$，从真空出发删去的 $(1-J_p)M(p)\Omega$ 等于对包络 $a$ 作 Fourier 高通后的切片磁化。其新包络在任意预定的空间快降范数中至多为 $C_N(1+|p|)^{-N}$，由 $\widehat a$ 快降、格 Fourier 周期化及有限次分部积分得到。对 $M(p)^*$ 再插入一次，切片 Hölder 与绝对包络的 $L^4$ 界给相同量级的向量误差，统一于所有 SQ。积遍 $|p|>K$ 可将其压到 $c_0/4$ 以内。匹配高斯在该紧偶窗的 $J_p$ 项由硬锥和 Fock 粒子加能逐个 $p$ 精确消失。[原真动量截断及包络尾的逐项推导](intermediate-odd-return.md)

写 $\chi_R=\zeta(\mathsf P)f(D)B\Omega$。由于 $\int_{K<|p|<2L_R}(1+|p|)^{-2}d^2p\le C\log(2+L_R/K)$，有一枚实际 $p=p_R$，及两枚实形状 $g=a\cos(p\cdot x),a\sin(p\cdot x)$ 之一，满足

$$
-\operatorname{Re}\langle\chi_R,X_g J_p(\mathsf P) X_g\Omega\rangle
 \ \ge\ \frac{c}{(1+|p|)^2\log(2+L_R/K)} . \tag{10}
$$

确实，对 $p,-p$ 的被积式取平均，所得恰为实余弦与正弦两项之和，且各形状的空间 $L^2$ 成本至多 $\|a\|_{2,R}$。以 $(1+|p|)^{-2-\delta}$ 作积分权还能对每个固定 $\delta>0$ 选出一枚模式，其下界为 $c_\delta K^\delta/(1+|p|)^{2+\delta}$，独立于上端 $L_R$。$J_p$ 保留的每个真实中间奇态都有 $D\ge c_1|p|/2$，末端仍是原定紧偶窗。也可从未插入 $J_p$ 的两模型比较直接选出一枚实模式，使同一右端下界成立于真实减 Wick 的标量。若能把 (10) 的右侧换成正常数，便由固定磁源的传递得题面结论。当前的面积及环带费用仍容许全部这样的单模式振幅趋零。
