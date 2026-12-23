# 两处局域 Langevin 力与未来磁化的换号频率

2026-11-30，作者推导。用四个分离区域的真实格点 Langevin 漂移，可以在一个固定读出频率恢复原 Binder 缺口的常数倍。式 (12)–(15) 的测量只用平稳零场轨迹，包括两份独立轨迹给出的参照，开始计时可推迟到 $cR^2/\log R$。在平稳零场格点 Langevin 扩散上，于时刻零读出两个小胞的非线性漂移，在时刻 $t$ 读出总磁化坐标的余弦。在原三维二点记录上，若 Binder 缺口 $D_R$ 趋零，则每对宏观分离的小胞在固定频段只换号一次。该频率的平方倒数可由两个小胞与总体的协方差预测，偏移的一阶项由原模型的局域四点量给出。整张网可随 $R$ 加密，真实滞后可取 $0\le t\le R$。同胞的二次漂移读数在任一固定频段保持正号。式 (6)、(11) 将远胞的换号频率偏移以一次幂换成题面所需的物理缺口。[磁化场题面](../input/problem.md)

## 平稳扩散的实验

先取有限自由盒。写 $Y=a\cdot\sigma$，$a\ge0$，$\mu Y^2=1$，$d=-\kappa_4(Y)$。将探针按空间分解为 $Y=\sum_i X_i$，$X_i=b_i\cdot\sigma$，$b_i\ge0$。可在每个格点单列一项。记

$$
 p_{ij}=\mu(X_iX_j),\qquad g_i=\mu(X_iY),\qquad H_{ij}=\frac{g_ig_j}{p_{ij}}.
$$

$(p_{ij})$ 是有序胞对的概率权，两边边际均为 $g_i$。只取 $p_{ij}>0$ 的项。用固定的提升参数 $s>1$，$c_b$ 在格点行取 $b/s$，在键行取零，$C_b=c_b\cdot z$，$C=C_a$。零场生成元为 $\mathcal L$。在时刻零读出

$$
 B_i=C_{b_i}+\mathcal L C_{b_i}=\sum_x b_{i,x}\tanh(\ell_x\cdot z),\qquad
 B_{ij}=B_iB_j+\sum_x b_{i,x}b_{j,x}\operatorname{sech}^2(\ell_x\cdot z).
 \tag{1}
$$

$B_i$ 是除去已知线性项 $-C_{b_i}$ 后的真实漂移。两个相离小胞只用其乘积。同胞的附加项也是当地漂移的方向导数 $c_{b_i}\cdot\nabla B_j$。令 $\rho$ 为扩散平稳律，定义实值相关

$$
 {\cal R}_{ij}(u,t)=
 \frac{\mathbb E_{\rho}[B_{ij}(z_0)\cos(uC(z_t))]}
 {p_{ij}\,\mathbb E_\rho\cos(uC)} .
 \tag{2}
$$

该比值用在分母严格正的频段。下文的零点由分子直接定义。在时刻零，给定 $z$ 的自旋独立，给定自旋的 $C=Y+c_a\cdot\xi$ 带有独立高斯坐标。因此 $B_{ij}=\mathbb E[X_iX_j\mid z]$，且

$$
 \mathbb E_\rho[B_{ij}\cos(uC)]
 =e^{-|c_a|^2u^2/2}\,\mu[X_iX_j\cos(uY)] .
 \tag{3}
$$

只取两处完整漂移会丢掉所求的空间信息。对不交的小胞，$c_{b_i}\cdot\nabla \mathcal L C_{b_j}=0$。两次平稳分部积分给 $\mathbb E_\rho[(\mathcal LC_{b_i})(\mathcal LC_{b_j})e^{iuC}]=-u^2(c_{b_i}\cdot c_a)(c_{b_j}\cdot c_a)\mathbb E_\rho e^{iuC}$。式 (1) 给出了应当保留的局部项。[格点随机量子化、条件律与生成元 (1)–(3)](lattice-langevin.md)

## 两次插入后的零点

写 $\alpha_k$ 为 $F(u)=\mu\cos(uY)$ 的正零点，$\beta_k(i,j)$ 为 $F_{ij}(u)=\mu[X_iX_j\cos(uY)]/p_{ij}$ 的正零点，均按重数递增排列。$X_iX_j$ 可有负值。以下交错仍然成立。省略 $\beta$ 的胞对下标，有

$$
 \beta_1\le\alpha_2,\qquad
 \alpha_{k-1}\le\beta_k\le\alpha_{k+1}\quad(k\ge2),\qquad
 d\ge12\,\beta_2^{-4}.
 \tag{4}
$$

为证 (4)，设 $I=\{x:a_x>0\}$，只需保留其自旋边际。对偶整数 $n$ 写实多项式

$$
 P(u,v,w)=\mu\prod_{x\in I}
 \left(1+\frac{\mathrm i\sigma_x}{n}
 [a_xu+b_{i,x}v+b_{j,x}w]\right)^n .
$$

当三个变量的虚部全正，每个正负自旋因子的比在开单位盘内，多变量 Lee–Yang 给 $P\ne0$。自旋翻转保证实系数。$P,\partial_vP,\partial_w\partial_vP$ 在 $v=w=0$ 的一元多项式依次交错。具体地，对稳定多项式 $P$，当各变量在上半平面时，$\partial_vP/P$ 是沿 $v$ 的各根倒距离之和，有负虚部，或沿该变量为常数而导数为零。因此 $P+\lambda\partial_vP$ 对任意实 $\lambda$ 稳定，$\partial_vP$ 由极限同样稳定。实专门化与一元实根交错准则给出第一对，第二对对 $\partial_vP$ 重复。最高齐次部正比于 $\prod_x(a_xu+b_{i,x}v+b_{j,x}w)^n$，故三者次数逐次减一。中项为奇多项式，在零有一根，两端为偶多项式且对充分大 $n$ 在零非零。将正根按重数排列，两次交错给出 (4) 的下标。令 $n\to\infty$，各导数在紧集上一致收敛至相应的真插入，首尾分别为 $F,-p_{ij}F_{ij}$。对任意固定个根用 Hurwitz 定理。[多变量 Lee–Yang 定理](https://annals.math.princeton.edu/2010/171-1/p16) · [稳定多项式与交错](https://arxiv.org/abs/math/0606360) · [原格点特征函数的多项式逼近 (2)](native-density.md)

两端函数都是指数型、偶、在实轴上有界且在零取一。Hadamard 乘积给 $F(u)=\prod_k(1-u^2/\alpha_k^2)$，$F_{ij}(u)=\prod_k(1-u^2/\beta_k^2)$。两者都有无穷个正根，因为若只有有限个便是有界的偶多项式，而 $-F''(0)=1$，$-F_{ij}''(0)=\mu(X_iX_jY^2)/p_{ij}\ge1$，后一式用 GKS。每个固定 $R$ 穷竭自由盒时，所有读数支撑仍有限，局部一致收敛、交错和该指数型论证全部保留。令 $c_*=\alpha_1^{-2}$，原乘积给 $12\sum_k\alpha_k^{-4}=d$，故 $c_*\le\sqrt{d/12}$，并由 $\beta_2\ge\alpha_1$ 得 (4) 末式。[原 Lee–Yang 乘积 (3)–(4)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md)

记 $b_{ij}^*=\beta_1(i,j)^{-2}$，并置

$$
 L_{ij}=\frac{-\kappa(X_i,X_j,Y,Y)}{2p_{ij}},\qquad
 l_i=\frac{-\kappa(X_i,Y,Y,Y)}{6g_i}.
$$

它们均非负，$\sum p_{ij}L_{ij}=d/2$，$\sum g_i l_i=d/6$。插入前后乘积的二阶导数之差给 $\sum_k\beta_k^{-2}-\sum_k\alpha_k^{-2}=H_{ij}-L_{ij}$。该差由 GKS 非负。由 (4) 对 $k\ge2$ 求和，得到逐胞对、无需取极限的估计

$$
 0\le b_{ij}^*-H_{ij}+L_{ij}
 \le\alpha_1^{-2}+\alpha_2^{-2}\le \sqrt{d/6}.
 \tag{5}
$$

## 换号频率的四阶修正

给定 $0<m<M<\infty$，记 $E=\{(i,j):m\le H_{ij}\le M\}$。当 $d\to0$ 时，有与网格大小无关的估计

$$
 \sum_E p_{ij}\,\left|b_{ij}^*-H_{ij}+L_{ij}-l_i-l_j\right|
 \le C_{m,M}d^{3/2}.
 \tag{6}
$$

故 $d\ge c_{m,M}\sum_E p_{ij}|b_{ij}^*-H_{ij}|$。这个从实测频率向物理四阶量的下界对偏移的任一符号都以一次幂计费。若每对都在 $E$ 且 $p_{ij}>0$，求和还原 $d=6(1-\sum p_{ij}b_{ij}^*)+O_{m,M}(d^{3/2})$。

证明用零场的交错 Ursell 符号，包括重复位置。以 $\langle\cdot\rangle_{iu}$ 表示用 $e^{iuY}$ 加权的解析比值，写 $r_i(u)=\langle X_i\rangle_{iu}/(\mathrm i u g_i)$。已有单插入 Stieltjes 表示使 $r_i(u)$ 成为 $(1-u^2c)^{-1}$ 在概率测度下的积分，支撑 $0\le c\le c_*$，均值等于 $l_i$。因此 $l_i\le c_*$，在每个固定 $|u|\le T$ 上有 $r_i=1+u^2l_i+O_T(c_*l_i)$，也适用于一次导数的余项。在 $T^2c_*\le1/2$ 时直接展开几何级数即可。[单插入的精确正谱 MR10–MR14](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) · [Ursell 符号与含重根的适用范围](https://arxiv.org/html/2611.09151v1)

再写 $K_{ij}(u)=\operatorname{Cov}_{iu}(X_i,X_j)/p_{ij}$。在 $|u|<\alpha_1$ 内，其关于 $u^2$ 的 Taylor 系数全部非负，前两项是 $1+u^2L_{ij}$。权以 $p_{ij}$ 求和后，$u^{2n}$ 的系数是 $|\kappa_{2n+2}(Y)|/(2n)!=2(2n+1)\sum_k\alpha_k^{-2n-2}$。于是 $n\ge2$ 的余项连同一阶导数，在 $[-T,T]$ 的上确界按 $p_{ij}$ 加权总计 $O_T(d^{3/2})$。这是因为 $\sum_k\alpha_k^{-6}\le c_*d/12$，更高幂次由几何级数上盖。将 $\mathcal R_{ij}(u,0)=K_{ij}(u)-u^2H_{ij}r_i(u)r_j(u)$ 展开，得

$$
 {\cal R}_{ij}(u,0)=1+(L_{ij}-H_{ij})u^2
             - H_{ij}(l_i+l_j)u^4+e_{ij}(u),\qquad
 \sum p_{ij}\|e_{ij}\|_{C^1[-T,T]}\le C_Td^{3/2}.
 \tag{7}
$$

对乘积余项，用 $\sum p_{ij}H_{ij}(l_i+l_j)\le2\sum g_i l_i=d/3$，及 $l_i,l_j\le c_*$。这也给 $\sum p_{ij}\|\mathcal R_{ij}(\cdot,0)-(1-H_{ij}u^2)\|_{C^1[-T,T]}\le C_Td$。取 $T>\sqrt{2/m}$。在 $E$ 中 $L_{ij}\le m/2$ 的胞对由 (5) 满足 $b_{ij}^*\ge m/2$，$b_{ij}^*\le M+2c_*$。在 (7) 代 $u=(b_{ij}^*)^{-1/2}$ 并乘 $b_{ij}^*$。将 $(H_{ij}/b_{ij}^*)(l_i+l_j)$ 改为 $l_i+l_j$ 的费用至多 $C_m(L_{ij}+2c_*)(l_i+l_j)$，按 $p_{ij}$ 求和是 $O_m(d^{3/2})$。其余 $E$ 中的胞对权重至多 $d/m$，且 (5) 使 (6) 中的绝对值逐对至多 $4c_*$。这就证明 (6)。

## 正时间读数

返回扩散，记 $P_t=e^{t\mathcal L}$，$\mathcal E(f)=\mathbb E_\rho|\nabla f|^2$。设 $i,j$ 是两个不交小胞。在 $|u|\le T$ 及充分小 $d$ 下，

$$
 \|{\cal R}_{ij}(\cdot,t)-{\cal R}_{ij}(\cdot,0)\|_{C^1[-T,T]}
 \le C_{T,s}\,\frac{t\,|c_a|}{p_{ij}}
 \left(\|b_i\|_2\sqrt{\mu X_j^2}+\|b_j\|_2\sqrt{\mu X_i^2}\right).
 \tag{8}
$$

事实上 $\nabla B_i=Q(b_{i,x}\operatorname{sech}^2(\ell_x\cdot z))_x$，故 $\sup|\nabla B_i|\le\|Q\|\,\|b_i\|_2$，而 $\|B_i\|_{L^2(\rho)}\le\sqrt{\mu X_i^2}$。用 $B_{ij}=B_iB_j$ 的乘积法则控制第一端的能量。第二端 $\cos(uC)$ 及其 $u$ 导数具有至多 $C_T|c_a|^2$ 的能量，因为 $\mathbb E_\rho C^2=1+|c_a|^2$，且 $a\ge0$ 给 $|c_a|^2\le s^{-2}$。自伴谱定理给 $|\langle f,(I-P_t)h\rangle|\le t\sqrt{\mathcal E(f)\mathcal E(h)}$。在固定频段，标量乘积给 $F(u)\to e^{-u^2/2}$ 一致。(2) 的分母除去 $p_{ij}$ 后有正下界和有界的一阶导数。合起来即得 (8)。

同胞只需较弱但不含胞大小的估计

$$
 \|{\cal R}_{ii}(\cdot,t)-{\cal R}_{ii}(\cdot,0)\|_{C^1[-T,T]}
 \le C_{T,s}\sqrt{t}\,|c_a| .
 \tag{9}
$$

这里 $\|B_{ii}\|_{L^2(\rho)}\le\|X_i\|_{L^4(\mu)}^2\le\sqrt3\,p_{ii}$，因为它是 $X_i^2$ 的后验均值，且零场四阶高斯上界适用。对另一端用 $\|(I-P_t)h\|_2\le\sqrt{t\mathcal E(h)}$。整个测量在一条平稳零场轨迹上进行，$u$ 只改变未来读数的频率。每个 $R$ 可用充分大的有限自由盒实施。固定有限 $R,t$ 时，这些局部有限时间相关也有自由盒极限。局域漂移有统一的有限程 Lipschitz 界，局部初态由自旋与独立高斯表示收敛，各行初态二阶矩统一有界。用相同布朗运动比较解时，距读数至少 $k$ 步的初态或边界变化须经至少 $k$ 次 Picard 迭代才能传入，其局部 $L^2$ 影响由常数乘 $\sum_{j\ge k}(C_s t)^j/j!$ 控制。先固定 $k$ 取外盒极限，再令 $k\to\infty$ 即可。

## 三维网格的同时定位

在 $\varphi$ 有正下界的一块内部立方体内取一张网，胞边长 $\ell$，$\delta=\ell/R$。格边余数可并入外部的附加读数，使 $\sum_iX_i=Y$。每个完整胞保留原探针系数。写 $\chi_R=\sum_{|x|_\infty\le R}G(x)$，$v_R^2=\chi_R/R^3$，则 $V_R\asymp R^3\chi_R$，$|c_a|^2\lesssim1/\chi_R$。胞中 $\mu(\sigma_xY)\asymp v_R$，因平台附近能保留一个定比例盒的磁化率，且全局亦有相同上界。故 $g_i\asymp\delta^3$。胞内重叠计数与滑动红外界 $\chi_\ell\gtrsim(\ell/R)^2\chi_R$ 给 $p_{ii}\gtrsim\ell^3\chi_\ell/V_R\gtrsim\delta^5$。于是 $H_{ii}\le C\delta$，所有同胞由 (5) 同时满足

$$
 b_{ii}^*\le C\delta+\sqrt{d/6}.
 \tag{10}
$$

在 (7) 以前的精确式中，$K_{ii}(u)\ge1$，$r_i(u)\le(1-c_*T^2)^{-1}$，所以 $\mathcal R_{ii}(u,0)\ge1-C_T\delta$。这给出了正时间应用 (9) 所需的正余量。[二点、滑动红外及方差 SBP5–SBP7](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/sparse-boundary-pins.md) · [平台上的单点磁响应](transport-quartic.md)

在本单元所用的轴向电流记录上，有 $\chi_R\gtrsim R^{3/2}$，$d\gtrsim R^{-2/5}[\log(2+R)]^{-7/5}$，并可把平台立方体选小，使其中两点都在记录二点下包络 $G(x-y)\gtrsim v_R^2$ 内。对于相距至少 $\eta R$ 的胞对，$\eta>0$ 固定，MMS 与壳行和给 $G(x-y)\le C_\eta v_R^2$。故每一对都有 $p_{ij}\asymp_\eta\delta^6$，$m_\eta\le H_{ij}\le M_\eta$。式 (7) 给每对有界频段上的 $C^1$ 误差 $O_{T,\eta}(d\delta^{-6})$，主项为 $1-H_{ij}u^2$。用 $\|b_i\|_2^2\lesssim\ell^3/V_R$，$p_{ii}\lesssim\ell^3\chi_\ell/V_R$ 于 (8)，其动态误差至多 $C_{T,\eta}\delta^{-3}t/\chi_R$。[本单元采用的原电流记录与四点下界](separated-deficit.md) · [该记录上的动态与空间预算](langevin-response.md)

在 $d\to0$ 的假设下取 $\ell=\lceil R\max\{d^{1/8},R^{-1/100}\}\rceil$，并选定 $T>2/\sqrt{m_\eta}$。则 $d\delta^{-6}\le d^{1/4}$，且在 $0\le t\le R$ 有 $\delta^{-3}t/\chi_R=O(R^{-47/100})=o(d)$。由 $C^1$ 控制和主项换号处的一致非零导数，每个这样的远胞对在 $[0,T]$ 都有唯一简单换号频率 $\beta_1(i,j;t)$。这个结论对所有胞对和整个时间区间同时成立。由 (8) 及换号附近的导数下界，

$$
 \sup_{0\le t\le R,\ \mathrm{dist}(i,j)\ge\eta R}
 \left|\beta_1(i,j;t)^{-2}-b_{ij}^*\right|\le C_{\eta,T} R^{-47/100}.
 \tag{11}
$$

(9) 则使同胞在任意固定频段、整个时间区间均保持正号。将 (11) 代入 (6)，远胞集合上的加权误差为 $O_{\eta,T}(d^{3/2}+R^{-47/100})=o(d)$。因此在该真实正时间实验中，若分离胞的换号频率平方倒数偏离协方差预测的加权绝对量有正上极限，原模型的 Binder 缺口也有正上极限。以上证明给出了这一偏移的四点系数，仍缺在原三维动力学中给它一个尺度一致的下界。

这一缺口可用有限图明确定位。取任意一个有限自由 Ising 盒及其空间胞，再取 $N$ 份独立的该盒，各胞读数和总探针都改为各份对应读数之和除以 $\sqrt N$。复制图仍有铁磁近邻耦合，每一份保留自己的局域 Langevin 方程。整张网的 $p_{ij},g_i,H_{ij}$ 与单盒完全相同，第四累积量、$L_{ij},l_i$ 全部除以 $N$。于是 (4)–(6) 容许分离胞各有一个有界零点，而第二个插入零点逃逸、Binder 缺口任意小。可逐盒将 $N$ 取到足够大，保留一整张加密网的二点数据。这个校准的图由多个不连通的盒构成。原题的空间输入还须利用单份立方格上两处漂移与未来磁化的真实耦合。

## 四个分离区域的长时恢复力

可直接对未来的局域漂移积分，扣除发生在两条独立真实轨迹上的参照。取四枚相互分离的固定非负光滑探针，令 $X_i=M_R(f_i)/\sqrt{V_R}$，各系数逐项受 $Y$ 控制。以下用 $U=X_3,X_4,X_3+X_4$，其中最后一个也逐项受 $Y$ 控制。$C_U$ 是与 $U$ 对应的格点行坐标，$c_U$ 是其线性系数。固定 $0<u\le1/2$，令 $F_U=\mathbb E_\rho\cos(uC_U)$，在有限自由盒的平稳零场扩散上写

$$
 P_U(t)=\frac{\mathbb E_\rho[B_1(z_0)B_2(z_0)\cos(uC_U(z_t))]}{F_U},\qquad
 A_j^U(t)=\frac{\mathbb E_\rho[B_j(z_0)\sin(uC_U(z_t))]}{F_U}.
$$

三个量都用实值观测，因为 $\mu U^2\le1$、$|c_U|^2\le s^{-2}$，有 $F_U\ge1-u^2(1+s^{-2})/2>0$。测量长时的净恢复力

$$
 S_U(t_0)=-\int_{t_0}^\infty
 \left[P_U'(t)+(A_1^U)'(t)A_2^U(t)+A_1^U(t)(A_2^U)'(t)\right]\,dt .
 \tag{12}
$$

每处导数将未来的余弦或正弦换成其生成元作用。例如 $\mathcal L\cos(uC_U)=-u(\mathcal LC_U)\sin(uC_U)-u^2|c_U|^2\cos(uC_U)$，$\mathcal L\sin(uC_U)=u(\mathcal LC_U)\cos(uC_U)-u^2|c_U|^2\sin(uC_U)$。第一项含该区域的完整漂移，第二项为扩散噪声的二次变差。参照乘积可用两份独立平稳轨迹求期望。有限盒遍历性给 $P_U(\infty)=p_{12}$、$A_j^U(\infty)=0$，故 (12) 先在有限盒积到无穷，再取固定 $R,t_0$ 的外盒极限。其存在性由有限时间端点等式得到，无需对有限盒谱隙给出体积一致下界。

在本单元以四点量选出的无界尺度上，存在充分小的固定 $c_0>0$，使 $t_0=c_0R^2/\log(2+R)$ 满足

$$
 \frac{S_{X_3+X_4}(t_0)-S_{X_3}(t_0)-S_{X_4}(t_0)}{u^2}
 =-\kappa(X_1,X_2,X_3,X_4)+O_{u,f}(d^{3/2}+R^{-3}).
 \tag{13}
$$

该长时读数还在所有选定的大尺度上介于 $c_f d$ 与 $C_{u,f}d$。这项双边比较允许任意 $0<d\le2$。证明先取 $t_0=0$。由条件自旋和高斯表示，$P_U(0)+A_1^U(0)A_2^U(0)=\operatorname{Cov}_{iuU}(X_1,X_2)$，因为虚场中的单个均值等于 $\mathrm i A_j^U(0)$。因此 $S_U(0)=\operatorname{Cov}_{iuU}(X_1,X_2)-p_{12}$。交错 Ursell 符号及非负系数的逐项支配，使每个高阶混合累积量的绝对值至多为同阶纯 $Y$ 累积量。由 $\mu U^2\le1$ 及 Lee–Yang 乘积，首个零点至少为 $\sqrt2$。在指定频率用 (7) 的纯谱幂和控制六阶及以上，所有 $0<d\le2$ 均有 $c_*u^2<1/2$，得 $S_U(0)=-u^2\kappa(X_1,X_2,U,U)/2+O_u(d^{3/2})$。对三个 $U$ 作差给出 (13) 的零时公式。更强地，对于每个幂次 $u^{2n}$，相减恰好只保留同时含 $X_3,X_4$ 的多线性项，其系数全部非负。零时读数除以 $u^2$ 后至少为 $-\kappa(X_1,X_2,X_3,X_4)$，并由纯谱上界至多为 $C_u d$。这里没有除以任何跨区协方差。

为控制短时段，在格点行与键行的指标集上连边，当且仅当两行碰到同一自旋。此图的度数有统一上界。写 $V=-\log\rho$、$H_1=-\mathcal L I+\nabla^2V$，作用于行指标的向量值函数。有限盒有 $\nabla P_t=e^{-tH_1}\nabla$，直接对后向扩散方程求梯度即可。对任意紧支撑光滑向量场 $v$，加权分部积分给

$$
 \langle v,H_1v\rangle
 =\|\nabla^*v\|_2^2+
    \tfrac12\sum_{r,r'}\|\partial_r v_{r'}-\partial_{r'}v_r\|_2^2\ge0,
 \qquad \nabla^*v=-\operatorname{div}v+\nabla V\cdot v .
$$

取闭包后仍有 $H_1\ge0$。对距离为 $r$ 的两组行 $I,J$，用行权 $D_{kk}=\exp[\lambda\,\mathrm{dist}(k,J)]$ 共轭。对其它不连通的分量可将距离截在 $r$。$-\mathcal LI$ 与行权交换，Hessian 的非对角项来自 $-Q\operatorname{diag}(\operatorname{sech}^2(\ell_x\cdot z))Q^{\mathsf T}$，仅在相邻行上非零，行和均有统一上界。故 $DH_1D^{-1}$ 的实部相对 $H_1$ 的算子下界为 $-C_s(\cosh\lambda-1)$。这是因为共轭前后对称部分的每个非对角差只乘以 $\cosh(\log D_{kk}-\log D_{ll})-1$。半群能量估计及距离权给

$$
 \|\mathbf1_Ie^{-tH_1}\mathbf1_J\|
 \le e^{-\lambda r+C_st(\cosh\lambda-1)}
 \le \exp[-c_s\min(r,r^2/t)]\qquad (r,t>0).
 \tag{14}
$$

末式是在第一界取 $\lambda=c_s'\min(1,r/t)$。此为平稳真实梯度半群的行间传递界，所用的正性是整个一阶形式算子的正性，允许 $V$ 的局部 Hessian 有负特征值。[Gibbs 测度的一阶 Witten Laplacian 方法](https://www.sciencedirect.com/science/article/pii/S0022123697932390) · [格点扩散与 Hessian](lattice-langevin.md) · [相离线性磁响应的另一种短时界 (3)](crossed-noise.md)

现在 $\partial_t\mathbb E[f(z_0)h(z_t)]=-\langle\nabla f,e^{-tH_1}\nabla h\rangle$。对 $f=B_1B_2,B_1,B_2$，其梯度各只占第一、二探针的格点及相邻键行，$h=\cos(uC_U),\sin(uC_U)$ 的梯度只占第三、四探针的格点行。所以 (14) 的距离至少为 $c_f R$。由 (8) 中的能量估计，两端梯度范数的乘积为 $O_{u,f}(\chi_R^{-1})$。各 $A_j^U$ 本身一致有界。由此三个导数项分别在时间绝对值内满足

$$
 \int_0^{t_0}
 \left[|P_U'|+|(A_1^U)'A_2^U|+|A_1^U(A_2^U)'|\right]dt
 \le C_{u,f}\frac{t_0}{\chi_R}
       e^{-c_f\min(R,R^2/t_0)}=O_{u,f}(R^{-3}).
 \tag{15}
$$

于充分小的 $c_0$ 成立。式 (15) 对充分大的外盒一致。各时间导数已经平均了轨迹，绝对值取在时间积分之内。最后，用本单元的四处固定分离探针及其尺度，在其上 $-\kappa(X_1,X_2,X_3,X_4)\ge c_f d$、$d\gtrsim R^{-2/5}[\log(2+R)]^{-7/5}$。这些尺度可与 (11) 的二点记录不同。因此 $R^{-3}=o(d)$，将 (15) 与零时的逐项下界合用便得到所述的无条件双边比较。沿 $d\to0$ 的子列，(13) 的总误差进一步为 $o(d)$。这给出仅用零场局域动力学、一个固定读出频率的长时有符号下界，尚须独立地把其幅度从零分开。[固定分离探针与原尺度选择 (2)–(4)](separated-deficit.md)
