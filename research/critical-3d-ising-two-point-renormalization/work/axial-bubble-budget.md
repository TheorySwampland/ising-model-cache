# 原轴振幅的矩预算与欧氏球的角误差

取临界零场最近邻三维 Ising 的无限体积两点函数 $G$，令
$$
 q(r)=G(\lfloor r\rfloor e_1),\quad
 H^a_R=4\pi\int_0^R r^2q(r)\,dr,\quad
 J_R=4\pi\int_0^R r^2q(r)^2\,dr,\quad
 c^a_R=\frac{(H^a_R)^2}{\omega R^3J_R},\qquad\omega=4\pi/3 .
$$
这些积分都是轴向格点相关的显式加权和。记 $B^Q_R=\sum_{\|z\|_\infty\le R}G(z)^2$，
$H_R,B_R$ 为欧氏闭球内 $G,G^2$ 的和，$c_R=H_R^2/(\omega R^3B_R)$。
下文常数可依赖模型。第一节仅用 MMS 与一个仓内随机流输入。
第二节向欧氏球移植时用 Qiu 的原格点定理。

## 原轴振幅

令
$$
 t=\log\log R,\quad T=\log\log X,\qquad
 x(t)=\frac{4\pi(\log R)R^3q(R)^2}{J_R},\qquad
 F_X=\log^+(J_X/\log X).
$$
写 $t_0=\log\log 3$。对任意 $s>1$，常数 $a_s>0$ 使每个充分大的 $X$ 满足
$$
 \frac1T\int_{t_0}^{T} x(t)^s\,dt
 \ \ge\ a_s\left(\frac{T}{1+\log T+F_X}\right)^{s-1}.                 \tag{1}
$$
因此若左边在所有大 $X$ 上不超过 $K$，则存在 $d_s>0$ 使
$J_R,B_R^Q,B_R\ge(\log R)^{1+d_s/(1+K^{1/(s-1)})}$ 对所有大 $R$ 成立。
特别地，对任何小于该正增量一半的 $\alpha$，
$\limsup_{n\to\infty} n^{3/2}G(ne_1)/(\log n)^\alpha=\infty$。
事实上 $4\pi r^2q(r)^2\,dr=4\pi[r^{3/2}q(r)]^2dr/r$，故任何与此 limsup 矛盾的最终上界，积分后都违背 $J_R$ 的下界。

MMS 给 $q(|z|_1)\le G(z)\le q(\|z\|_\infty)$ 与 $q$ 单调不增。
按立方壳计数、将半径乘以固定常数，得到 $J_R\asymp B_R^Q\asymp B_R$ 和
$H_R^a\asymp H_R$，这些量在固定倍径处也各自可比。例如 $J_{\lambda R}\le\lambda^3J_R$
对 $\lambda\ge1$ 成立，线性积分同理。固定小半径的项吸收到常数。

继承的真泡输入是 $B^Q_R\ge c\log R$ 及下式。置
$R_j=\lfloor\exp(2^j)\rfloor$，$t_j=\log\log R_j$，
$\Delta_j=\log(B^Q_{R_{j+1}}/B^Q_{R_j})$。
对任固定 $\theta>0$ 及充分大的固定 $j_0$，
$$
 k_N(\theta)=\#\{j_0\le j<N:\Delta_j\ge\theta\}
 \le C_\theta\{1+\log N+\log^+(B^Q_{R_N}/\log R_N)\}.               \tag{2}
$$
这是[原模型泡振幅预算](../../critical-3d-ising-lorentzian/work/bubble-amplitude-budget.md)的多环计数形式。它是此处唯一用到的仓内多点估计。对所有前缀的量词与固定 $\theta$ 均有用。

由原轴定义 $x(t)dt=d\log J_R$ 几乎处处，故
$\Delta_j\le C_0+\int_{t_j}^{t_{j+1}} x(t)dt$。取 $\theta=(\log2)/2$，
$D_N$ 为好环 $\{\Delta_j\ge\theta\}$ 对应时间区间的并。因 $t_j=j\log2+o(1)$，
$|D_N|\le C k_N$。在差环上支付 $\theta$，在好环上用 Hölder，得到
$$
 N\log2-O(1)
 \le\sum_{j_0\le j<N}\Delta_j
 \le N\theta+C_0k_N+
       (Ck_N)^{1-1/s}\left(\int_{t_0}^{t_N}x^s\right)^{1/s}.
$$
若 $k_N$ 小于充分小的固定倍数 $N$，移项与 (2) 给出 (1)。
若 $k_N$ 大于该倍数，(2) 使 (1) 的右边有界，而
$\int_{t_0}^{t_N}x\ge t_N-O(1)$，由 Jensen 调小 $a_s$ 即可。
对 $R_N\le X<R_{N+1}$，积分随上限单调，
$t_N=T+O(1)$，$F_{R_N}\le F_X+O(1)$，从而得到全半径结论。

边缘泡率有更严格的必要条件。如果 $J_X=(\log X)^{1+o(1)}$，则对每个固定 $K>0$
$$
 \lim_{T\to\infty}\frac{|\{t_0<t<T:x(t)>K\}|}{T}=0,\qquad
 \lim_{T\to\infty}\frac1T\int_{t_0}^T x(t)\mathbf1_{\{x(t)>K\}}\,dt=1.  \tag{3}
$$
证明中须局部比较泡壳，单用总泡的常数可比会留下固定误差。
对 $r\le a\le 2r$ 与 $r$ 大，
$\int_r^a v^2q(v)^2dv\le C r^3q(r)^2$。
立方壳 $r/12\le\|z\|_\infty\le r/6$ 中 $|z|_1\le r/2$，
每个 $G(z)\ge q(r)$，壳含 $\asymp r^3$ 个格点。
对 $[R_j,R_{j+1}]$ 平分比径为二的小壳（最后一壳允许截断），上述内移立方壳重叠有界，且均在
$\{R_{j-1}<\|z\|_\infty\le R_{j+2}\}$。于是
$$
 \frac{J_{R_{j+1}}-J_{R_j}}{J_{R_j}}
 \le C\left[\exp(\Delta_{j-1}+\Delta_j+\Delta_{j+1})-1\right].
$$
由 (2)，每个固定正阈值的好环数 $o(N)$，三个相邻增量之和按序号密度趋于零。
故 $\int_{t_j}^{t_{j+1}}x$ 也按序号密度趋于零。去掉这些区间中积分超过任意
$\eta>0$ 的 $o(N)$ 项，在其余区间用 Markov 不等式，再取 $\eta\downarrow0$，即得 (3) 第一式。
最后一个不完整环的长度有界。因 $\int_{t_0}^Tx=T+o(T)$ 且
$x\mathbf1_{\{x\le K\}}$ 有界并按时间密度趋零，得到第二式。(3) 刻画了允许任意高度尖峰时的必要集中方式。

## 真欧氏球的角误差

以下两式仅用 Qiu 原格点角定理、MMS 与 $B_R\to\infty$：
$$
 \frac{J_X}{B_X}\longrightarrow1,\qquad
 \int_3^X|c^a_R-c_R|\,\frac{dR}{R}=o(\log B_X).                      \tag{4}
$$
在 [Qiu，arXiv:2611.35889v1](https://arxiv.org/html/2611.35889v1#S1.SS4) 中，定理 B(ii) 的 (1.4) 给出紧环上任意两格点的比较，条件为缩放后两欧氏半径之差趋于零。定理 A、C 核对最近邻自由边界 Ising 的适用性。该文目前为预印本。因立方部分磁化率与 $H_r$ 可比，
对 $r=2^j$，单位格方块的中心 $z$ 与方块内任意点 $v$ 满足 $r-O(1)\le |z|,|v|\le 2r+O(1)$ 时有
$$
 |G(z)-q(|v|)|\le \eta_j H_r/r^3,\qquad G(z)+q(|v|)\le C H_r/r^3,\qquad \eta_j\to0.       \tag{5}
$$
第一式直接将 $z$ 与 $\lfloor|v|\rfloor e_1$ 配对。若上确界不趋零，可抽取紧环上收敛的反例子列，违反 (1.4)。第二式由 MMS 或 Qiu 的点态上界得到。部分壳 $r<|v|\le s\le2r$ 的边界与单位格方块并集的对称差体积为 $O(r^2)$，在 (5) 的误差中增加 $O(r^{-1})$ 即可同时处理两个球面。记 $h_j=H_{2^j}/2^{3j/2}$，则线性和、平方和各自在任一这样的部分壳上的差，分别至多
$\epsilon_j 2^{3j/2}h_j,\ \epsilon_j h_j^2$，其中 $\epsilon_j\to0$。

设 $B_j=B_{2^j}$，$W_n=1+\sum_{j\le n}h_j^2$（从一个固定非负整数开始）。
有 $W_n\asymp B_n$。确切地，记 $b_i$ 为第 $i$ 个二进制壳的真泡质量，编号可取
$2^{i-1}<|z|\le2^i$，首项合并原点。壳上线性和 $\le C2^{3i/2}\sqrt{b_i}$，
故 $h_j\le C\sum_{i\le j}2^{-3(j-i)/2}\sqrt{b_i}$，由 Young 得 $W_n\lesssim B_n$。
反向用 (5) 的点态上界得 $b_i\le C h_i^2$。于是
$$
 \sum_{j\le n}\frac{h_j^2}{B_j}\le C(1+\log W_n)\le C'(1+\log B_n).
$$
对平方壳误差求和，固定早期壳后令 $\epsilon_j$ 在尾部一致趋零，得到 (4) 第一式。对线性和则置
$e_j=\sup_{2^j\le R\le2^{j+1}}R^{-3/2}|H^a_R-H_R|$，有
$$
 e_j\le C2^{-3j/2}+C\sum_{i\le j}2^{-3(j-i)/2}\epsilon_i h_i,\qquad
 \sum_{j\le n}\frac{e_j^2}{B_j}=o(\log B_n).
$$
第二式由 $B_j\ge B_i$、加权后的 Young、早晚分割及上式的对数预算得到。
倍径可比性与 (4) 第一式给每一层上的参与比误差至多
$o(1)h_j^2/B_j+C h_je_j/B_j$。
求和用 Cauchy–Schwarz，得到 (4) 第二式。整个证明允许单壳磁化率在当前归一化中趋零。

还可以对同一半径的所有方位同时估计。令 $\mathcal S_R=\{z\in\mathbb Z^3:||z|-R|\le1\}$，定义
$$
 x_-(t)=\frac{4\pi(\log R)R^3}{B_R}\min_{z\in\mathcal S_R}G(z)^2,\qquad
 x_+(t)=\frac{4\pi(\log R)R^3}{B_R}\max_{z\in\mathcal S_R}G(z)^2 .
$$
格壳总含 $\lfloor R\rfloor e_1$。式 (5) 对壳上所有 $z$ 一致，故积分得到
$$
 \int_{t_0}^T\bigl(|x_+-x|+|x_--x|\bigr)dt=o(\log B_X).               \tag{4a}
$$
确切地，以 $B_R$ 作三者的共同分母时，每个二进制层的误差为
$O(\epsilon_j h_j^2/B_j)$，因 $dt=dR/(R\log R)$ 消去了 $\log R$。
轴量换回分母 $J_R$ 时，(4) 给出的乘法误差趋零，而轴量积分为 $\log J_X+O(1)$。

(1) 也适用于整球面最弱方向 $x_-$，其余变量保持原定义。若 $F_{R_N}\le t_N$，
(4a) 在好环并集 $D_N$ 上以 $o(N)$ 的加性误差将 $\int_{D_N}x$ 换为
$\int_{D_N}x_-$，原 Hölder 证明有效。若 $F_{R_N}>t_N$，(1) 右边有界，而 (4a) 意味着
$\int^{t_N}_{t_0}x_-=(1+o(1))\log J_{R_N}\ge(1-o(1))t_N$，直接用 Jensen。任意终点的内插与前面相同。
特别地，若某一随半径任意变化的方位选择所给出的归一化振幅具有有界 $s$ 阶矩，则同一全半径泡下界成立。
设该下界为 $B_R\ge(\log R)^{1+d}$。每个 $\alpha<d/2$ 都满足
$\limsup_{R\to\infty} R^{3/2}\min_{\mathcal S_R}G(z)/(\log R)^\alpha=\infty$：
反之 $x_-(t)\le C(\log R)^{2\alpha-d}\to0$，与 (4a) 给出的
$\int_{t_0}^Tx_-=(1+o(1))\log B_X$ 矛盾。

在 $B_X=(\log X)^{1+o(1)}$ 下，(4a) 的误差为 $o(T)$，(3) 对 $x_-,x_+$ 同时成立。
对 $E_K=\{t_0<t<T:x_-(t)>K\}$，有
$$
 |E_K|=o(T),\qquad \int_{E_K}x_-\,dt=(1+o(1))T,\qquad
 \int_{[t_0,T]\setminus E_K}x_+\,dt=o(T).
$$
最后一式用 $x_+-x_-$ 的 $o(T)$ 总积分。因而在边缘泡率下，归一化平方振幅的全部平均质量集中在所有方位共同超过阈值的稀少尺度。

## 参与比的尖锐阈值

在 (2) 之外，由上面的原格量已足以恢复[参与比缺口](participation-gap.md)中的 $4/3$ 严格超额。具体地，存在 $\delta,\varepsilon>0$ 使
$$
 \liminf_{X\to\infty}\frac1{\log\log X}
 \int_3^X[(\log R)c_R-4/3-\delta]_+\frac{dR}{R\log R}\ge\varepsilon.    \tag{6}
$$
先为 $c^a$ 推导。写 $u=\log R,\ t'=R^3,\ f(t')=q((t')^{1/3})$，
$F(t')=\int_0^{t'}f,\ I(t')=\int_0^{t'}f^2,\ C(u)=F^2/(t'I)=c_R^a,\ y=t'f/F$。
有 $0<y,C\le1$，$J_R=\omega I$。对 $u$ 求导，几乎处处
$$
 b=(\log J)'=3Cy^2,\qquad P=(\log C)'=3(2y-1-Cy^2).
$$
在每个整半径之间 $y'=3y(1-y)\le 3/4$，故
$P'=6(1-Cy)y'-3C'y^2\le9/2+O(C)$，因 $|P|\le6$。
整半径处 $y$ 只下跳，$2y-Cy^2$ 在 $[0,1]$ 单调，故以带符号测度理解有
$dP\le(9/2+O(C))du$。由 $2y=1+P/3+Cy^2$ 平方得
$$
 b=\tfrac34 C+\tfrac12 C'+\tfrac1{12}CP^2+O(C^2).                     \tag{7}
$$
固定 $1\le k\le2$，在任意区间 $[a,d]$（$a$ 充分大）上，记
$L=\{C\le k/u\},\,D=(k/u-C)_+$。
有 $\int_L C'=O(1/a)$，来自 $D'=\mathbf1_L((k/u)'-C')$ 几乎处处。
又分部积分给
$$
 \int_L CP^2=\int_L(k/u)'P-\int D'P
 \le O(1/a)+\tfrac92\int Ddu ,
$$
其中边界项 $O(1/a)$，而 $\int DCdu\le\int_L k^2/u^2du=O(1/a)$。
据 (7)，
$$
 \int_L b\,du\le\tfrac{3k}{4}\int_L du/u-\tfrac38\int Ddu+O(1/a).
$$
高区 $b\le3C$。设 $I_k(a,d)=\int_a^d C\mathbf1_{\{uC>k\}}du$，则
$$
 \int_a^d b\,du\le\tfrac{3k}4\log(d/a)+3I_k(a,d)+O(1/a).             \tag{8}
$$
此处 $9/2$ 是单调阶梯轴核可直接给出的上界，余下的 $3/8>0$ 足够。

为完整给出量词，令 $u_j=\log R_j,\ U=u_N,\ T=\log U,\ k_*=4/3$。
对 $k\in[k_*,3/2]$，在 $\Delta_j\ge\theta=(\log2)/2$ 的环上，由 $B^Q\asymp J$ 与 (8)，
$\Delta_j\le C_1+3 I_k(u_j,u_{j+1})$，其中 $C_1$ 可统一。
因而 $N\log2-O(1)\le N\theta+C_1 k_N+3 I_k(u_{j_0},U)$。
取固定 $\rho>0$ 充分小；若 $I_k(u_{j_0},U)\le\rho T$，则 $k_N\ge cN$，
(2) 强迫 $\log J_{R_N}\ge(1+\gamma)T$ 对所有满足该条件的大 $N$ 成立，$\gamma>0$ 与 $k$ 无关。
取 $3\rho<\gamma/4$，再取 $\tau>0$ 小到 $k=k_*+2\tau\le3/2,\; 3k/4<1+\gamma/2$，
在整个区间用 (8) 即矛盾。因此 $I_k(u_{j_0},U)>\rho T$。在 $uC>k$ 上
$(uC-k_*-\tau)_+\ge (\tau/k)uC$，得 (6) 的轴版。非负积分和 $t_{N+1}-t_N=O(1)$ 允许任意终点。

最后，MMS 给每个二进制壳 $B_{2r}-B_r\le C H_r^2/r^3$，故
$\log B_X\le C(1+\int_3^X c_R\,dR/R)$：逐壳取对数，利用 $c_R\asymp c_r$
在 $r\le R\le2r$ 成立，末尾不完整壳有界。若真球超额沿某列 $X$ 有界于轴版常数一半乘
$\log\log X$，则沿此列 $\int c_R\,dR/R=O(\log\log X)$。
由 (4) 与正部的 Lipschitz 性，轴球两超额的差为 $o(\log\log X)$，矛盾。这就得到 (6)。

(1) 与 (3) 对原轴振幅给出全半径可检验的限制。(4)–(6) 将欧氏球缺口的可辨识输入缩至原格角定理及真泡预算。无条件严格指数 $p_*<3/2$ 和固定振幅的建立仍需额外的尺度控制。
