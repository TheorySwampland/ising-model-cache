# 原点 FK 球质量的谱公式与过渡尺度计数

记 $M(r)=\mathbb E|C(0)\cap B_r^{\rm Eucl}|$、$Q(r)=[M(2r)+M(3r)]/M(r)$，$\chi_r$ 与 $\mathcal B_r=\sum_{|x|_\infty\le r}G(x)^2$ 是立方盒磁化率与平方泡。以不同记号 $B_{\rm sp}$ 表[原轴谱的矩行列式 (8)](spectral-band-selection.md)。下面先给不依赖反泡四点下界的原模型结论，再标出采用该研究输入可以增加的计数。

## 用一条真实轴谱计算原点簇的大小

令 $\nu_0$ 为零横动量的有限正 Stieltjes 磁谱，$u(s)=\int(1+st)^{-1}\nu_0(dt)$，并置
\[
 L(r)=\int e^{-r\sqrt t}\nu_0(dt),\quad
 I(r)=\int_0^r L(v)dv,\quad
 M_0(r)=\int_0^r vL(v)dv .
\]
原临界自由态沿全部实半径满足
\[
 \boxed{\quad M(r)/M_0(r)\longrightarrow1,\qquad L(r)I(r)\ge c>0
                  \quad(r\text{ 充分大}).\quad}                       \tag{1}
\]
特别地 $Q(r)=[M_0(2r)+M_0(3r)]/M_0(r)+o(1)$，保留全部相对振幅。第一式将期望 FK 簇质量与轴谱联系；第二式对谱的一次快速下降与此前累积的谱质量施加联合约束。

证明采用[原三动量径向估计 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/spectral-binder-sum.md)。对固定 $f\in C_c^\infty$，Poisson 求和和变量 $q=rk$ 给
\[
 r^{-2}\sum_xG(x)f(x/r)
 =r^{-2}\int_{\mathbb R^3}\! f(x/r)\frac{L(|x|)}{4\pi |x|}dx
       +O_f(r^{-1}).
\]
低动量处按 $C/(r|q|)$ 乘 $|\widehat f(q)|$ 积分，高动量与混叠由快降、原红外上界和有限总谱质量吸收。此处是单个位移测试，亦适用于支撑与原点分离的正源。[点态 Yukawa 稿的正平均计算](https://github.com/TheorySwampland/ising-model-cache/blob/01d47d72e683204faebe76f87dd9c3f7048d94b8/research/critical-3d-ising-uniqueness-scale-path/work/pointwise-yukawa.md#positive-smoothing-and-its-absolute-error)

由于 $M_0(r)/r^2\asymp u(r^2)\asymp\chi_r/r^2\gtrsim r^{-2/3}$，上述格误差相对趋零。第一项比较由每一质量的核 $[1-(1+x)e^{-x}]/x^2\asymp(1+x^2)^{-1}$、$x=r\sqrt t$ 直接得出。其余比较见[格点磁振幅 (8)–(9)](spectral-thermal-budget.md)。在单位球的半径 $1\pm\epsilon$ 间取上下光滑截断，再由 $0\le rM_0'(r)/M_0(r)\le2$（$L$ 递减），两边的参考球质量仅差 $O(\epsilon)M_0(r)$。先 $r\to\infty$ 再 $\epsilon\downarrow0$，得 (1) 第一式及 $Q$ 近似。还可取 $\epsilon=r^{-1/27}$ 得到一致相对误差 $O(r^{-1/27})$。具体地，将半径 $1\pm\epsilon$ 的球指标与半径 $\epsilon$ 的非负单位光滑核卷积作上下夹逼，截断支撑统一有界、$C^8$ 范数为 $O(\epsilon^{-8})$。于是对两个截断，$|\widehat f(q)|\le C\epsilon^{-8}(1+|q|)^{-8}$，原角向误差和 Poisson 混叠的绝对上盖均至多 $C\epsilon^{-8}r^{-1}$。除以 $u(r^2)\gtrsim r^{-2/3}$，总相对误差为 $O(\epsilon+\epsilon^{-8}r^{-1/3})$。

令 $q(k)=G(ke_1)$。取非零非负光滑 $f$ 支撑在 $c<|z|_2<C$ 且 $|z|_1<1$ 的小球中。MMS 使对原和的每个格点有 $G(x)\ge q(k)$；$f$ 的总格重与 $k^3$ 可比。上面的平均遂给
\[
                        kq(k)\le C[L(ck)+k^{-1}] .
\]
因此 $\sum_{k\le4r}(k+2)q(k)\le C[I(r)+\log(2+r)]$，此处 $L$ 的固定倍率积分由单调性比较。由[Duminil-Copin–Panis 定理 1.3](https://arxiv.org/html/2404.05700v2)，在三维原零场、临界点有 $1\le C r q(r)\sum_{k\le4r}(k+2)q(k)$；原定理中的 $\chi_{4r}$ 由 MMS 壳层求和压在余项的常倍内。[原定理到该形式的推导 (2)–(3)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md#input) 又 $I(r)\gtrsim r u(r^2)\gtrsim r^{1/3}$，且 $I(r)/r\to0$，后者来自 $u(s)\to0$ 排除零谱原子。代入即得 $L(cr)I(r)\ge c'>0$。用整数半径取整及 $I(Ar)\le A I(r)$（$A\ge1$），即得 (1) 第二式的全部实半径结论。

## 近白噪声和近 Coulomb 的尺度段有多长

记 $r_j=2^j$、$Q_j=Q(r_j)$。存在固定 $\delta>0$ 使对所有充分晚的 $m\le n$，置
\[
 T_{m,n}=\{m\le j\le n:2+\delta<Q_j<13-\delta\},\qquad K=|T_{m,n}|,
\]
则
\[
              n-m+1\le C(K+1)[1+\log \mathcal B_{2^{n+1}}].           \tag{2}
\]
此估计仅使用二点输入。事实上在每条归一化原切线上，正的径向谱使单质量球增长介于 $1$ 与 $s^2$（$s>1$），Coulomb 成分才达上界，接触才达下界。故 $Q\in[2,13]$，两端值分别迫使完全白噪声、完全 Coulomb 高斯场。[端点识别及正谱判据](spectral-band-selection.md) 因每条切线上的球面均无质量，$Q_j$、$A_j=\log_2(\chi_{2^{j+1}}/\chi_{2^j})$ 与一步之后的 $Q_{j+1}$ 可沿取出的同一子列传递。由紧性，可将 $\delta$ 取到足够小，使 $Q_j\le2+\delta$ 时 $A_j\le1$，$Q_j\ge13-\delta$ 时 $A_j\ge7/4$，且两个端点邻域不能在一步中直接交换。最后一项因为两端点在 dilation 下固定；例如若上邻域一步直达下邻域的反例可出现于任意小 $\delta$，取极限便矛盾。所有判别对充分大的 $j$ 成立。

写 $x_j=2^{-3j/2}\chi_{2^j}$。壳层 Cauchy–Schwarz、MMS 与同一 DCP 下界给
\[
          c/\sqrt{\mathcal B_{2^j}}\le x_j\le C\sqrt{\mathcal B_{2^j}} .
\]
上界是盒内 Cauchy–Schwarz。下界用 $\chi_r\ge cr^3q(r)$ 及 $\sum_{k\le4r}(k+2)q(k)\le C\sqrt{r\mathcal B_{C r}}$，后一式由 MMS 三维壳比较与 Cauchy–Schwarz；固定倍数的泡与原泡可比。[DCP 的平方泡写法 (4)](https://github.com/TheorySwampland/ising-model-cache/blob/ee48ad593b293d1f62366131df5bb90e7b41cd94/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md#从原临界格点到场子列) 这对二点的推导不使用该稿的四点定理。由 $\log_2(x_{j+1}/x_j)=A_j-3/2$，每个完全留在某一端点邻域的连续段长度至多 $C[1+\log\mathcal B_{2^{n+1}}]$。删除 $K$ 个时刻后至多留下 $K+1$ 个这种段，得 (2)。

## 采用反泡四点下界后的局部计数

本节另采用仓内[有限图反泡下界 (1) 及其原临界窗推论 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/ee48ad593b293d1f62366131df5bb90e7b41cd94/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)。该稿在有限自由铁磁图上以非负窗及任意非负站权，证明共同访问点的换源、删域与二访比较，耗尽后对本题同一原临界窗得
\[
       D_j=3-\mathbb E X_{1/r_j}(\psi)^4
       \ \ge c_\psi y_j,\qquad
       y_j=\frac{\chi_{r_j}^2}{r_j^3\mathcal B_{r_j}} .                 \tag{3}
\]
该稿给出完整证明；[后续采用的证明状态说明](https://github.com/TheorySwampland/ising-model-cache/blob/ee48ad593b293d1f62366131df5bb90e7b41cd94/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md#输入与证明状态)标为尚待独立复核。以下 (4)–(5) 保留这项依赖，(1)–(2) 无需它。

增大固定起点及必要时缩小 $\delta$ 后，有
\[
         \log\frac{\mathcal B_{2^{n+1}}}{\mathcal B_{2^m}}
                 \le C\left[1+\sum_{j\in T_{m,n}}D_j\right].           \tag{4}
\]
已有[全区间四阶总和与泡增量](https://github.com/TheorySwampland/ising-model-cache/blob/ee48ad593b293d1f62366131df5bb90e7b41cd94/research/critical-3d-ising-uniqueness-source-flow/work/recurrent-interacting-field.md#原磁强在一段尺度上的累计偏离)不删时刻。这里仅向由原点 FK 观测筛出的中间尺度收费。

为证，置 $b_j=\log_2(\mathcal B_{2^{j+1}}/\mathcal B_{2^j})$。MMS 给 $0\le b_j\le C y_j$，有准确的递推 $y_{j+1}/y_j=2^{2A_j-3-b_j}$；该商有全尺度固定的正上下界。原窗 $D_j$ 在场切线上连续，而两端点均为高斯。故端点邻域内可令 $D_j$ 小到 (3) 保证 $b_j\le1/4$。在靠 Coulomb 的连续段中 $y_{j+1}/y_j\ge2^{1/4}$，所以整段 $\sum y_j$ 至多为其后第一个中间时刻的 $Cy_j$；若恰到右端则以统一界 $y_{n+1}\le C$ 支付。在靠白噪声段，$y_{j+1}/y_j\le1/2$，和由左端 $Cy_j$ 支付。若左边紧邻中间时刻，可用一步比率比较将成本移至该中间时刻；达区间端点时由统一界支付。每个中间时刻至多负担两个邻段，且自己的 $b_j\le C y_j\le C' D_j$，得 (4)。

特别地，固定 $m$，写 $K_N=|T_{m,N}|$，由 (2)–(4)
\[
  N\le C_m(K_N+1)\left[1+\sum_{j\in T_{m,N}}D_j\right],
   \qquad K_N\ge c_m\sqrt N-C_m .                                     \tag{5}
\]
若 $D_j\to0$，例如 $B_{\rm sp}(r_j^2)\to0$，则 $K_N/\sqrt N\to\infty$。若仅在一列 $N\to\infty$ 有 $K_N\le A\sqrt N$，则沿该列的中间时刻中，$D_j$ 超过某个 $c_A>0$ 的比例有正下界。这些时刻的 $B_{\rm sp}(r_j^2)$ 也有正下界，由单质量加接触的整场高斯判据及紧性即得。

## 平方间隙的正谱比较例

将上述量应用于[前稿的比较谱](spectral-band-selection.md)，其质量标记、长度和权重分别为 $t_k=e^{-k^2}$、$S_k=t_k^{-1/2}=e^{k^2/2}$、$w_k=e^{-\gamma k^2}$，$0<\gamma\le1/4$。相应的原点簇球量若来自原模型，(1) 第一式就要求它渐近为
\[
 M_0(r)=\sum_{k\ge1} w_k S_k^2 h(r/S_k),\qquad h(x)=1-(1+x)e^{-x}.
                                                                         \tag{6}
\]
对给定精度 $\epsilon>0$ 取固定充分大的 $C_\epsilon$。当 $C_\epsilon S_k\le r\le S_{k+1}/(3 C_\epsilon)$，在 $r,2r,3r$ 三处一致地，(6) 等于 $w_k S_k^2+w_{k+1}r^2/2$（在各自半径求值），相对误差至多 $O(\epsilon)+o_{k\to\infty}(1)$。理由是 $h(x)\to1$ 于无穷、$h(x)=(x^2/2)(1+O(x))$ 于零；较早饱和权 $w_i S_i^2$ 的和被第 $k$ 项支配，较晚的 $w_i$ 总量被第 $k+1$ 项支配，二者的相邻比均指数分离。因此除去 $S_k$ 附近及 $S_k\sqrt{2w_k/w_{k+1}}$ 附近各固定宽度的对数区间后，$Q$ 必在两个端点邻域之一。每个这样的区间只含 $O_\delta(1)$ 个二幂尺度，故前 $N$ 层至多有 $O_\delta(\sqrt N)$ 个中间刻。另一方面每个内质量处隔离、两质量之间仅产生谱端点混合，故 $B_{\rm sp}(s)\to0$（前稿已有逐子列证明）。这些性质同 (5) 矛盾；这一步对 $0<\gamma<1/4$ 使用 (3)。

临界权 $\gamma=1/4$ 有独立排除。取 $r=C k S_k$ 且 $C$ 固定充分大，则 $L(r)\le C' w_{k+1}$，因为早于第 $k$ 项的指数衰减更快，且 $w_ke^{-Ck}=o(w_{k+1})$。又 $I(r)\le\sum_{i\le k}w_i S_i+r\sum_{i>k}w_i\le C' w_k S_k$。两者的乘积至多 $C'w_kw_{k+1}S_k=C'\exp[-k/2-1/4]$，违反 (1)。一般地，当一个正谱由相邻的隔离质量控制时，(1) 迫使新质量到来前留下的径向 Yukawa 振幅，与此前累积幅度的乘积保持正下界。调慢间隙的增长或增加相应权重仍可能支付这些费用；本稿尚未证明原 $Q(r)$ 收敛。

## 同一个 FK 比率的区间均值选择

不采用 (3) 也能用真实 $Q$ 的算术平均，分别识别齐次协方差与两个高斯端点。写 $r=e^t$，取 $I=[a,a+T]$，$a\ge0$，令
\[
 d_I=\frac{\log M(e^{a+T})-\log M(e^a)}{T},\qquad
 y_\lambda(t)=\log[M(\lambda e^t)/M(e^t)]\quad(\lambda=2,3).
\]
有如下两个有限区间界，常数对起点统一：
\[
 2^{d_I}+3^{d_I}-C/T\ \le\ \overline Q_I\ \le\ 2+\tfrac{11}{2}d_I+C/T .
                                                                         \tag{7}
\]
对所有长为 $T\to\infty$ 的区间列，若 $d_I\to d$，则有两种等号分类。

* 下界饱和等价于原归一化协方差在尺度密度一意义下趋于同一齐次核，$0<d\le2$ 时为 $c_{\psi,d}|x|^{d-3}$，$d=0$ 时为窗归一白噪声的协方差。只选择二点时不要求同协方差的场有相同高阶。对任意移动区间使用 $d\in[0,2]$，固定起点的前缀另有原临界增长约束。
* 上界饱和等价于原场占据律趋于 $(1-d/2)\delta_{\mathsf W}+(d/2)\delta_{\mathsf G}$，亦等价于同一列区间上 $B_{\rm sp}$ 或 $J$ 均值趋零。参数 $s=r^2$ 的自然对数时钟仅差固定因子。这个判据直接以 FK 原点簇的球内期望质量识别**完整场**的两个端点分量。

为证，用 $M_0$ 代替 $M$ 加上标 $0$。在 $y_\lambda,Q$ 上这一替换的误差为 $O(e^{-t/27})$，在任意长区间积分的总误差有统一上界。$0\le y_\lambda^0\le 2\log\lambda$ 准确成立。令 $l(t)=\log M(e^t)$，$h=\log\lambda$，则
\[
  \int_I[l(t+h)-l(t)]dt
     =\int_0^h[l(a+T+u)-l(a+u)]du
     =hT d_I+O(1),
\]
因为所有固定倍率比上下有界。对每个 $\lambda$，在紧区间上用 $e^x$ 的 Taylor 公式，$\overline{e^{y_\lambda}}-e^{\overline{y_\lambda}}$ 与 $\operatorname{Var}_I y_\lambda$ 上下常倍可比。故 (7) 下界有精确到常倍的余项 $\sum_\lambda\operatorname{Var}_I y_\lambda+O(T^{-1})$，即此余项夹在两个依次乘不同正常数的同一方差和之间，再各加 $O(T^{-1})$。若下界饱和，两个球比在任一占据极限下分别为 $2^d,3^d$。占据律对所有实对数平移不变；先取可数稠密平移再用连续性，几乎处处同一切线在每个半径都满足两个球比等式。对其球质量 $m(r)$，连续函数 $e^{-dx}m(e^x)$ 有两个不共周期 $\log 2,\log 3$，故为常数。径向性、原点接触项和原方差归一如[原点簇判据 (7)](spectral-band-selection.md)即识别协方差。反向由两比率定值立即推出。

写 $k_\lambda=2\log\lambda$。上界由 $e^y\le1+((e^{k_\lambda}-1)/k_\lambda)y$ 于 $0\le y\le k_\lambda$ 得；两枚斜率乘 $\log\lambda$ 后之和是 $11/2$。严格凸性使弦与函数之差在此闭区间与 $y(k_\lambda-y)$ 上下常倍可比。用 $y=y^0_\lambda$ 并承担可求和的格误差，上界余项即与 $\sum_\lambda\overline{y^0_\lambda(k_\lambda-y^0_\lambda)}$ 比较到同样精度。饱和后在每个占据极限上，甚至只看二倍球，单比率就几乎处处为 $1$ 或 $4$，两端的谱及整场识别分别给白噪声与 Coulomb GFF。二倍的平均对数比确定二者权重。反向由端点上弦取等，及[原轴谱行列式的长区间等价](spectral-band-selection.md)，直接得到。

(7) 上端的有限长度损失还可与前节的原尺度计数配合。令 $I=[m\log2,(n+1)\log2]$，则
\[
  T\,[2+\tfrac{11}{2}d_I-\overline Q_I]\ge c_\delta K-C .              \tag{8}
\]
事实上中间时刻的参考 $Q_0$ 也离两个端点固定远。在实际切线的紧空间，两个弦差之和只在纯端点为零，故它在这个闭中间带有统一正下界。否则取原格距序列到切线即可反证；$M_0$ 与实际量的误差在晚尺度趋零。又 $\log M_0(e^t)$ 的导数介于 $0$ 与 $2$，每个中间时刻周围有一段固定正长度保持在稍宽的中间带，可取在该时刻右侧且长度小于 $\log2$。这些小区间互不交，积分即得 (8)。采用 (3) 时，(5) 给固定起点前缀在上弦以下至少 $c/\sqrt T-O(1/T)$；若 $D_j\to0$，该均值损失乘 $\sqrt T$ 趋于无穷。(7) 的双端分类与 (8) 本身均不使用反泡输入。

## 三个原点簇球的正缺口

用同三只 Euclidean 球可以去掉前缀端点指数，构成逐半径检验。置
\[
 U(r)=\frac{8M(2r)-3M(3r)-5M(r)}{M(r)},\qquad
 f(d)=8\cdot2^d-3\cdot3^d-5 .
\]
原临界模型具有以下性质。

1. $U(r)\ge-C r^{-1/27}$。原实半径任一序列上 $U(r)\to0$ 当且仅当 $J(r^2)\to0$，此处 $J$ 是[中间磁谱权重 (1)](spectral-band-selection.md)。这类子列上的全场聚点是正比于 $(1-p)|q|^{-2}+p$ 的混合协方差的高斯场，允许 $0\le p\le1$。
2. 任意趋长实对数区间上 $\overline U\to0$，当且仅当其每个场占据极限均集中于两个纯端点 $\mathsf W,\mathsf G$；当 $d_I\to d$ 时其权重分别为 $1-d/2,d/2$。
3. $U(r)$ 在全部实半径存在极限 $c$ 当且仅当原全格距协方差唯一。只取整数半径也等价。此时 $c=f(d)$，选择 $d\in[3/2,2]$ 的唯一根，极限协方差为 $c_{\psi,d}|x|^{d-3}$。若 $U(r)\to0$，则 $d=2$，全磁场沿全部实格距收敛到 Coulomb GFF，同时得到全部固定混合矩。本节均不采用 (3)。

**曲率与等号。** 在 $M_0$ 中，内环 $[r,2r]$ 与外环 $[2r,3r]$ 的 $v\,dv$ 体积之比为 $3:5$。$L(v)$ 递减，故 $5[M_0(2r)-M_0(r)]-3[M_0(3r)-M_0(2r)]\ge0$，其左边正好是所需分子；换回原格点由 (1) 的相对精度支付。极限位移协方差中的接触项使所有球质量同时增加同一常数，在此分子消失。纯 Coulomb 的 $L$ 为常数也取等。每个严格正且有限的质量给出的 $L(v)=e^{-mv}$ 严格递减，两环平均值严格不等。正混合取等当且仅当没有这类质量，即只剩 Coulomb 与接触。归一谱坐标 $\theta$ 遂支撑在 $\{0,1\}$，恰是 $J=0$。两者都是实际切线的连续非负观测；沿任一序列取聚点就得到第一项的双向判据。全场高斯由[单质量与接触的证明](spectral-band-selection.md)给出，亦是更早的[有限谱刚性](https://github.com/TheorySwampland/ising-model-cache/blob/70901b1a5d16e146a50f09702db9d2afdeb0a933/research/critical-3d-ising-stress-reconstruction/work/finite-spectrum-rigidity.md)的特例。取长区间占据极限，$\int U=0$ 等价于支撑在此零集；真混合在正向 dilation 趋纯 Coulomb，不是复现点，故不变概率只留两端点，反向显然成立。二倍球的平均对数比给第二项所称权重。特别地，第一项的单列条件本身允许真混合，也不能按尺度平均的结论将其删掉。

**全尺度极限选择较大特征根。** 假设 $U(r)\to c$；由首项 $c\ge0$。每条子列的归一球质量剖面 $h(x)=\lim M(re^x)/M(r)$ 取进一步子列后在紧集上收敛（可先用 $M_0$ 的对数 Lipschitz 界并用 (1)）。所得 $h>0,h(0)=1$，对 $t\ge0$ 满足 $1\le h(x+t)/h(x)\le e^{2t}$，且在所有 $x\in\mathbb R$ 满足
\[
       8h(x+\log2)=(5+c)h(x)+3h(x+\log3).                            \tag{9}
\]
在局部一致收敛拓扑中取所有满足这些条件的正函数。它们构成非空紧凸集：增长约束为线性不等式，给出紧集上的共同正下界、上界和 Lipschitz 常数，亦在收敛下闭合。令 $h_y(x)=h(x+y)/h(y)$。在每个极点，(9) 将 $h$ 表为 $h_{-\log2}$ 与 $h_{\log(3/2)}$ 的凸组合；系数分别为 $(5+c)h(-\log2)/8$、$3h(\log(3/2))/8$，均严格正且其和为一。故两种平移归一后都固定 $h$。它们生成稠密群，连续性遂给 $h(x)=e^{dx}$，其中 $0\le d\le2$ 且 $f(d)=c$。

函数 $f$ 在 $[0,2]$ 两端为零，其导数在
\[
        d_* = \frac{\log(8\log2/(3\log3))}{\log(3/2)} <4/3
\]
处由正转负。由 Krein–Milman 定理，上述紧凸集是极点的闭凸包，故每个球质量剖面至多为两个指数解的凸组合。若有两根 $d_-<d_+$，写 $h=(1-v)e^{d_-x}+v e^{d_+x}$。令 $z=h(\log2)$。在一步向右平移归一后，$z$ 的增量为
\[
           \frac{v(1-v)(2^{d_+}-2^{d_-})^2}{(1-v)2^{d_-}+v2^{d_+}},
\]
只在纯根为零。对真实 $z_j=M(2^{j+1})/M(2^j)$，所有极限均在 $[2^{d_-},2^{d_+}]$，一步负增量趋零；而只要 $z_j$ 在此区间内部某个闭带，两步剖面的紧性使其一步增量在充分迟时统一严格为正。于是 $z_j$ 不可能有两个不同的聚点：在它们之间取内部小闭带，充分迟时无法向下穿越（一步负跳也不能越过整带）。若 $z_j$ 收敛于带内值，还会同一步正增量矛盾。因此 $z_j$ 趋向某个纯根；只有一个根时结论直接成立。

对 $\log z_j$ 求和给出真实 $\log M(2^j)/(j\log2)$ 的极限等于所选根。$M\asymp\chi_r\gtrsim r^{4/3}$ 排除 $d\le d_* $ 的较小根和重根。由[原磁化率上增长指数至少 $3/2$](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/coulomb-scale-selection.md)，实际选中的 $d\ge3/2$。每条二幂剖面因 $z_j\to2^d$ 只能是该纯幂，任一实格距取二幂加固定有界相位仍给同一剖面。由径向球质量和原方差归一即识别整个协方差。反向为唯一协方差的齐次性。若只知整数半径条件，(1) 与参考函数的统一对数 Lipschitz 性使取整误差趋零。最后 $c=0$ 的两根是 $0,2$，前者已被原模型增长排除；纯 Coulomb 协方差由已证 Ising 端点刚性唯一识别完整高斯律。这里用的是全半径的同一极限；$U$ 的下极限为零或某段时间平均为零分别有较弱的结论。
