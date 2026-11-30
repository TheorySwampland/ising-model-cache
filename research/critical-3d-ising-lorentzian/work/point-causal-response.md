# 四条预定世界线的固定三阶因果磁响应

取四个预定、横向两两分离的点 $x_1,x_2,x_3,x_4$，令 $X_i=h_R^{-1/2}Z_{\lfloor Rx_i\rfloor}$、$D=RH$。在前三个点施加三份独立真实磁场 $a_j H_j(t)$，在第四点用任一预定的非负、非零 $f_4\in C_c^\infty(\mathbb R)$ 加权读磁化。以 $L_R(H_1,H_2,H_3;f_4)$ 表真空期望关于 $a_1,a_2,a_3$ 在零场的混合三阶导数；生成元取 $D-\sum_j a_j H_j(t)X_j$。实时间先后由真正 Dyson 响应规定，三个输入的支撑可以重叠。所有结论均先作固定 $R$ 的横向耗尽。

写 $p=p_*=\liminf[-\log G(ne_1)]/\log n$，并定义
$$
 a(p)=\min\!\left\{\frac{p(p-1)}2,\frac{p(3-2p)}{3-p}\right\},
 \qquad b(p)=\frac{a(p)}{2(p-1)}\quad(1<p<3/2).
$$
在 $p=3/2$ 置 $a=b=0$，在 $p=1$ 置 $a=0,\ b=61/64$。任给 $\epsilon>0$，存在**四个位置和时间形状均固定**的上述实验，在无界 SQ 子列上有
$$
                |L_R(H_1,H_2,H_3;f_4)|
                              \ge R^{-a(p)-2b(p)-\epsilon}.         \tag{1}
$$
三枚 $H_j$ 可取**同一个**非负 $C^\infty$ 时间形状，只需各自的施场振幅独立；该形状和各阶导数均可积，在观测结束前是正指数开启的正叠加。对任一高斯磁化 SQ 切向，这组形状的读数必趋于零。对于 $1<p<3/2$，(1) 的幂是 $p\,a(p)/(p-1)$ 加任意小余量。$p=1$ 使用本单元尚待独立复核的伸缩红外估计。仍需从真磁化取得与尺度无关的间隔。

若要求三枚 $H_j$ 在过去也为 Schwartz 函数，则任给预定 $\ell(R)\to\infty$，仍可取全部形状固定、沿子列 $|L_R|\ge R^{-\ell(R)}$；在 $p=3/2$ 可取 $R^{-o(1)}$。若还要求全部开启率都在任一预定的固定小正区间 $J$ 内，可得三份指数衰减历史及 $|L_R|\ge\exp[-R^{b(p)+\epsilon}]$。这里各结论可各自选形状和子列。[单一开启率的传播](fixed-cubic-switch.md) · [格柱的连续时间插值](separated-point-time-interpolation.md)

## 整数点缺口如何进入真正的单向施场

写 $c_R(\mathbf n)$ 为四点在三个输入整数时层与零层的归一负累积量，在固定的三个小窗 $n_j/R\simeq -j$ 内平均得 $d_R$。使用四个预定分离时空点的占据换端下界；所用记录和向前的磁腿保护与四盘情形相同，结论也适用于这三个小窗中的每组整数时间。对于 $p>1$，可按任意 $\epsilon'>0$ 取这些尺度使 $d_R\ge R^{-a(p)-\epsilon'}$，同时全部长腿有 $(1+|\tau|)^{-p'}$ 上盖，其中 $1<p'<p$ 可预先取定。$p=1$ 的平台记录沿用原向前半轴预算，点换端只增加 $\log(e/d_R^{\rm disk})$ 的固定幂，可用平台指数的严格余量支付。[四个预定时空点的原格下界 (3)–(4)](prescribed-magnetic-worldline.md) · [三阶响应的向前磁腿和共振费用](critical-causal-cubic.md)

以 $\mathcal X_R(\boldsymbol\eta)$ 表真实率 $e^{\eta_j t}$ 自过去施加、在零时读出的三阶导数，各 $\eta_j>0$。在固定非共振三维正频率区，它恰是连续欧氏连通磁四点的 Fourier 变换，具体是逐时序三个 resolvent 的因果谱公式。四点算符虽是点源，每个固定 $R$ 的范数仍有限；此处尚未作 $R\to\infty$。[原真空的左右 Dyson 展开](causal-cubic-susceptibility.md#连续真转移与整数-matsubara-和的误差)

跟随单率证明取固定 $w=\psi*\widetilde\psi\ge0$ 及 $0\le 1-\chi(\eta/\delta)\le1$ 去掉共振原点。为能直接使用格柱插值，先把对角射线上的三个率写为 $(s+u,s+v,s)$，$u,v$ 独立按 $\epsilon_R^{-1}\phi(\cdot/\epsilon_R)$ 混合，$\epsilon_R=R^{-10}$，$\phi$ 是非负偶的紧光滑单位质量自相关。先做正、负两段对称混合。其全频 Euclidean 权为 $\widehat w(\sum\tau_i)\widehat\phi(\epsilon_R\tau_1)\widehat\phi(\epsilon_R\tau_2)$，处处非负，在三个输入窗中有固定正下界。删去 $|s|\lesssim\delta$ 后的误差和原单率相同，只多了两个模至多一的因子。$p>1$ 时按两条长磁腿计，费用 $C\delta^{2p'-2}$。$p=1$ 时仍按向前记录将同一长时求和一分为二；若点换端带来 $\log(e/d_R^{\rm disk})$ 的幂，先在 $2[(1+b_0)^\kappa-1]>a_0/2$ 留严格余量，平台上的该对数是 $O(1+D_n)$，其任意固定幂皆由这份余量吸收。这里 $b_0<b'<1,\ \kappa<1/3,\ a_0>1$ 和 $D_n$ 是原平台计算的参数。于是对 $b'>b(p)$ 充分靠近 $b(p)$、$\delta=R^{-b'}$，所余的整数加权缺口至少为 $c d_{\rm low}$，其中 $d_{\rm low}\ge R^{-a(p)-\epsilon'}$，$\epsilon'$ 可在这些严格余量内预先选小。[两个尾部估计](critical-causal-cubic.md#共振平面的小频率费用) · [端点门槛 $61/64$](fixed-cubic-switch.md#尚可移动开启率时的最小截止)

保留的三维频权支撑在全正区及其全负共轭区，离每张非平凡共振墙至少 $c\delta$。其逆 Fourier 核 $L^1$ 范数至多 $C\epsilon_R^{-2}$，因为在 $(s,u,v)$ 中乘积的一维频权分别有逆变换 $L^1$ 范数 $C,C/\epsilon_R,C/\epsilon_R$；去小 $s$ 的一维乘子不改变第一项的阶。由格柱插值 (1) 最后一段，连续真 Matsubara 代替整数和只付 $O_M(R^{-M}\epsilon_R^{-2})$。在全正区，$\mathcal X_R$ 为实数，负区贡献由时间反射与共轭给同一值。最后将 $u,v$ 置零，真实时间积分中 $\|\prod X_i\|$ 的粗预算 $h_R^{-2}\le CR^3$ 给各率的一阶导数至多 $C R^3\delta^{-4}$；误差 $O(R^{-10}R^3\delta^{-4})$ 可忽略。所得为
$$
   -\int_\delta^1 w(s)[1-\chi(s/\delta)]\,
                 \mathcal X_R(s,s,s)\,ds\ \ge c\, d_{\rm low}.
                                                                    \tag{2}
$$
这同时给原四**点**的定号移动率估计。这里绕过了对单站切片乘法作尺度无关 $L^4$ 控制的要求。[格柱在全部 Euclidean 时序上的真实插值](separated-point-time-interpolation.md)

## 固定三套可积历史

由 (2) 及 $\int_\delta^1 s^{-3}ds\le C\delta^{-2}$，可取 $\lambda_R\in[\delta,1]$ 使
$$
    \lambda_R^3|\mathcal X_R(\lambda_R,\lambda_R,\lambda_R)|
                               \ge c\,d_{\rm low}\delta^2 .         \tag{3}
$$
置 $P_4(z)=\int f_4(t)e^{zt}dt$。在 $0\le\lambda_R\le1$ 上，$P_4(3\lambda_R)$ 有固定正下界。若在整个观测结束前施场 $H_j(t)=\int_0^\infty u_j(s)e^{st}ds$，时间平移与因果域给
$$
        L_R=\int\prod_j u_j(s_j)\,
                      P_4(s_1+s_2+s_3)\mathcal X_R(\boldsymbol s)\,d^3s .
                                                                    \tag{4}
$$
观测结束后可用固定光滑函数将每份场关掉。对于带下列绝对可积预算的 $u_j$，(4) 也由有限输入逼近及 Fubini 成立。

在率盒 $|s_j-\lambda_R|<c_0\lambda_R$ 用三份相同的消矩核模拟中心取值。核为 $\lambda_R^{-1}g^{[n]}((s-\lambda_R)/\lambda_R)$，母核的时间支撑在小的 $[-c_0,c_0]$，$n=\lceil C_0\log R\rceil$。率函数 $P_4(\sum s_j)\mathcal X_R(\boldsymbol s)$ 在半径 $\lambda_R/2$ 的复多圆盘上由 $C R^3\lambda_R^{-3}$ 上盖，因为过去的真实指数演化绝对可积，且输出窗固定。逐变量 Taylor 与消矩性质使模拟误差至多 $C n^C R^3\lambda_R^{-3}2^{-2n}$。选择 $C_0$ 足够大，原 (3) 的绝对值可保住一半。每份带号核都可分成两份非负紧光滑核之差，只需在较宽的小率盒内以 $C n^2$ 倍非负平台盖过缩放前的核。多线性留出一组非负 $u_{j,R}$，使
$$
 \left|\lambda_R^3\int \prod_j u_{j,R}(s_j)\,
                 P_4(\textstyle\sum s_j)\mathcal X_R(\boldsymbol s)d^3s\right|
                           \ge c\,d_{\rm low}\delta^2.              \tag{5}
$$
每份 $u_{j,R}$ 支撑在 $[c\lambda_R,C\lambda_R]$，$\|u_{j,R}\|_1\le C n^2$，且 $\int |u_{j,R}(s)|ds/s + \|\widehat u_{j,R}\|_1\le C n^C/\lambda_R$。最后的界只需缩放前母核的两阶导数和紧支撑。

取快速增长的记录 $R_j\ge 2^j$，用互相独立的 $[0,1]$ 均匀实数 $\xi_{ij}$ 一次性选择
$$
     u_i=\sum_j \xi_{ij}\,\lambda_{R_j}
                   e^{-\sqrt{\log R_j}} u_{i,R_j}\qquad (1\le i\le3).
                                                                    \tag{6}
$$
率密度非负且支撑有界，$\int u_i(s)/s\,ds+\|\widehat u_i\|_1<\infty$。三份 $H_i$ 在过去可积，由 $\int_{-\infty}^0 e^{st}dt=1/s$ 即见。逐阶导数只多有界的 $s$ 次幂，故各阶同样可积，并在结束时作上述光滑关停。固定 $R_j$ 并给定除其三枚系数外的一切，(4) 是三元多仿射实多项式。最高项系数的绝对值由 (5) 至少为 $c e^{-3\sqrt{\log R_j}}d_{\rm low}\delta^2$。最高项模为 $A$ 时，条件小球概率 $\Pr\{|L_R|\le zA\}\le C z^{1/3}$，对均匀实变量逐次用一次多项式的区间长度及归纳即可。取 $z=(j+1)^{-6}$，失败概率可和。因此存在固定的正历史在所选子列保留 (1)。[时间源的多仿射反集中](fixed-pulse-subpower.md#用多线性反集中选固定的实测试)

若要三份历史为 Schwartz，可在 (6) 改用足以使率密度每阶导数在 $0$ 为零的权，例如 $(\lambda_{R_j})^{m_j}\exp[-(\log\log(10+R_j))^2-\sqrt{\log R_j}]$，其中 $m_j\uparrow\infty$ 可先选得任意慢。当 $\lambda_R\ge R^{-b'}$，这份额外费用允许任给趋于无穷的 $\ell(R)$；选快子列并取 $m_j$ 足够慢便得所述 $R^{-\ell(R)}$。$p=3/2$ 时可对角取 $b'\downarrow0$ 及 $m_j b'\to0$，故为 $R^{-o(1)}$。所有率矩固定，因此对应的时间历史在过去快于任意幂衰减，关停后为实 Schwartz。

三枚历史可以完全相同。前面三份带号消矩核本是同一函数，记为 $g$。在其率窗选一个前述非负平台 $U\ge |g|$，将三个输入同时取 $U+t g$。 (4) 是关于 $t$ 的三次多项式，最高项系数恰为三个 $g$ 的已知值。以 $0,1/3,2/3,1$ 四点的三次有限差分读取最高项，某个 $t$ 必保住其绝对值的固定份额，且所得三个输入为相同的非负光滑函数。随后在 (6) 对三槽共用同一 $\xi_j$。固定其余层后本尺度读数的三次项仍为已知下界；对首项系数模为 $A$ 的一元三次多项式，模小于 $zA$ 的实点必须落入至少一个复根的 $z^{1/3}$ 邻域，于是有相同小球和可和性结论。固定正率窗版本同样可作此选择。

## 只用预定的固定正率区间

在任一固定正紧区间内部，单率函数 $F_R(z)=\mathcal X_R(z,z,z)$ 的解析模上盖仍为 $CR^3(\Re z)^{-3}$。结合 (2) 及缝隙半平面调和测度估计，任给一个固定短段 $J_0$ 紧含于 $J$，有 $\max_{J_0}|F_R|\ge\exp[-C_{J_0}R^{b'}\log R]$。选择其中的中心点，用固定宽度、阶 $n=\lceil R^{b'+\xi}\rceil$ 的三个消矩核在 $J$ 内模拟这份值。率多圆盘绕中心留固定的正半轴余量，Taylor 误差小于 $\exp[-2C_{J_0} R^{b'}\log R]$。仍可用固定正平台分成两份非负核，各固定阶导数至多是 $R$ 的固定幂。以 $\exp[-(\log R_j)^2]$ 为各尺度权作同样的多仿射抽取，得到三份非负固定 $C_c^\infty(J)$ 率混合，其在进一步子列的 (4) 至少为 $\exp[-R^{b(p)+\epsilon}]$。$b=0$ 时先取很小正 $b'$。这个版本给通常的指数尾施场与独立的固定读出。[同一开启率的复半平面传播](fixed-cubic-switch.md#从小正率传播到固定正率)

## 高斯磁化切向上的极限

任一上述固定构造满足 $u_j\in L^1$、$\int |u_j(s)|ds/s<\infty$，且其逆 Fourier 核在 $L^1$ 中。对于 (6) 可在最后一项范数中截掉任意多的尾巴；要求 Schwartz 或 $J$ 内支撑时也成立。考虑 $w(\boldsymbol s)=\prod_j u_j(s_j)P_4(\sum s_j)$。在包含所有率支撑的固定盒上，用固定紧光滑函数延拓 $P_4$，故逆 Fourier 核仍为 $L^1(\mathbb R^3)$。先在 (6) 作有限截断，频率留在全正区，与全部共振墙有正距；(4) 就是该核对负号相反的连续欧氏连通四点的积分。固定 $R$ 时的真实时间积分可由 $\int |u_j|ds/s<\infty$ 取极限，欧氏侧由 $L^1$ 核收敛和格柱的一致上盖取极限。因 (1) 的插值是对有界整数序列的绝对可和卷积，连续连通四点在所有真实欧氏时刻和 SQ 尺度上至多 $C$。

当这四个时间两两不同时，沿原磁化高斯子列，连续欧氏点连通四点趋零。各正间隔给 $e^{-c\sum E_j}$；可在三个部分能量上先留固定紧窗，硬锥把四个点换为固定宏观 Schwartz 空间源。对角格层或正实热间隔的真转移多项式及原磁化混合矩给 Wick 极限。舍去紧窗的费用按二进能壳以 $C L^C e^{-cL}$ 一致求和，同样由格柱的 Chebyshev 估计得到。四个时间重合的超平面为零测集，故 $L^1$ 核的支配收敛使 (4) 趋零。匹配 Gaussian 的真实三重交换子本身逐尺度为零。[格柱的能壳估计与真实磁化识别](timelike-point-magnetic-pulse.md) · [整数及连续时层的一致上盖](separated-point-time-interpolation.md)
