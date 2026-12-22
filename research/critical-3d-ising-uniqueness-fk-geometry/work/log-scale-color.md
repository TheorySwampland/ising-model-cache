# 原 FK 配置上对数尺度磁场和的布朗极限

固定 $\lambda>1$（可取二），$R_j=\lambda^j$，$X_j=X_{1/R_j}(\psi)$，$\mathbb E X_j=0$，$\mathbb E X_j^2=1$。所有尺度共用同一原 FK 配置和同一组独立公平簇颜色。令
$$
 S_r=\sum_{j=1}^r X_j,\qquad V_r=\mathbb E S_r^2,\qquad V_0=S_0=0 .
$$
在确定时刻 $V_r/V_n$ 放置 $S_r/\sqrt{V_n}$，$0\le r\le n$，节点间线性插值。对几乎每个临界自由 FK 键配置，此随机连续路径在仅对簇颜色取律时收敛到 $[0,1]$ 上的标准布朗运动。换用 $r/n$ 会额外涉及方差时钟 $V_r/V_n$ 的极限。这里的随机量是不断累加的多个观察尺度的磁场。

## 同一簇累积质量

写 $u_j(C)=b(1/R_j)\sum_{x\in C}\psi(x/R_j)\ge0$，$c_r(C)=\sum_{j\le r}u_j(C)$，$Q_r=\sum_C c_r(C)^2$。于是 $S_r=\sum_C \varepsilon_C c_r(C)$，$\mathbb E Q_r=V_r$。令 $L_{ij}=\sum_C u_i(C)u_j(C)$。由[两尺度估计 (2)](fk-response-law.md)，
$$
 0\le K_{ij}:=\mathbb E L_{ij}\le C e^{-\gamma|i-j|},\qquad K_{ii}=1 .
$$
因而 $1\le V_{r+1}-V_r=1+2\sum_{i\le r}K_{i,r+1}\le C_\lambda$，特别是 $V_r\asymp r$。

所有固定整数 $p\ge2$ 都满足
$$
 \mathbb E\sum_C c_r(C)^{2p}\le C_{p,\lambda}r .
 \tag{1}
$$
对极端尺度 $a\le b$，正的同簇贡献包含在颜色平均后的完整偶矩中，因此
$\mathbb E\sum_Cu_a^{2p-1}u_b\le\mathbb E X_a^{2p-1}X_b\le(2p-1)!!K_{ab}$；后一步按 Wick 支配展开，每个匹配须有一条跨尺度边。交换 $a,b$ 后 Cauchy–Schwarz 给 $\mathbb E\sum_C u_a^p u_b^p\le (2p-1)!!K_{ab}$。对 $c_r^{2p}$ 展开中的每个有序尺度组，固定最小、最大值 $a,b$。在 FK 律乘簇计数的测度上，对 $u_a u_b$ 取 Hölder 指数 $p$，其余 $2p-2$ 个因子各取指数 $2p$。每个 $\mathbb E\sum_Cu_j^{2p}$ 由同阶自旋矩一致控制，故此项至多 $C_p e^{-\gamma(b-a)/p}$。按跨度求和，给定 $a,b$ 的尺度组至多 $C_p(1+b-a)^{2p-2}$，得到 (1)。

零场正源的第四累积量非正，并有精确的条件颜色恒等式
$$
 \kappa_4(S_r)=3\operatorname{Var}(Q_r)-2\mathbb E\sum_C c_r(C)^4.
$$
故 $\operatorname{Var}Q_r\le C r$，且 $0\le3-\mathbb E S_r^4/V_r^2\le C/r$。$S_r$ 本身也是原自旋的一个确定非负源。因此由[正源的全阶矩估计 (3.2)–(3.3)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)，有 $0\le(2p-1)!!-\mathbb E(S_r/\sqrt{V_r})^{2p}\le C_p/r$，且归一化矩母函数在每个固定紧的复参数集上与 $\exp(z^2/2)$ 相差 $O(1/r)$。

在 $r=m^2$ 上用 Chebyshev 与 Borel–Cantelli，得到 $Q_r/V_r\to1$ 几乎处处；正权使 $Q_r$ 逐样本不减，$V_r$ 增量有界，故可填满相邻平方之间的所有整数。由 (1) 及 Markov 在 $r=2^k$ 上取充分大的 $p$，再用 $c_r$ 的单调性可得，对每个 $\eta>0$，几乎处处最终 $\max_C c_r(C)\le C_\eta r^\eta$。尤其最大颜色系数除以 $\sqrt{V_r}$ 趋零。

## 跨时段条件协方差

设 $A_r=\sum_{1\le i\le r<j<\infty} L_{ij}$。对每个有限 $q\ge1$，$\|A_r\|_q\le C_{q,\lambda}$ 一致于 $r$。事实上 $L_{ij}\le\sqrt{L_{ii}L_{jj}}$，而 $\mathbb E L_{ii}^k\le\mathbb E X_i^{2k}\le (2k-1)!!$ 由条件 Jensen 给出。把任一更高的矩界与指数衰减的 $\|L_{ij}\|_1$ 插值，得 $\|L_{ij}\|_q\le C_qe^{-\gamma_q|i-j|}$。跨过固定切口、差为 $d$ 的指标对至多有 $d$ 个，应用 Minkowski 后求和即得。取 $q=2$ 得 $A_r/r\to0$ 几乎处处，因而 $\max_{r\le n}A_r/n\to0$。

给定几何，$r\le s$ 时的颜色协方差为 $Q_r+\sum_{i\le r<j\le s}L_{ij}$，第二项至多 $A_r$。由 $Q_r/V_r\to1$ 与上述最大值控制，有
$$
 \max_{0\le r,s\le n}
 \left|\frac{\mathbb E_{\varepsilon}(S_r S_s)}{V_n}
          -\frac{V_{\min(r,s)}}{V_n}\right|\longrightarrow0
 \quad\text{几乎处处}.
 \tag{2}
$$
由于最大确定时间步长至多 $C/V_n$，线性插值后条件协方差在 $[0,1]^2$ 上一致趋于 $\min(s,t)$。任意固定路径时刻的有限线性组合仍是独立颜色三角阵；绝对最大系数至多常数乘 $\max_C c_n(C)/\sqrt{V_n}=o(1)$。于是由 Lindeberg 或余弦积展开，(2) 给出全部条件有限维高斯极限。

## 条件紧性

在连续指标 $x\in[0,n]$ 上先线性插值 $c_x(C)$，置 $Q(x)=\sum_C c_x(C)^2$。非负性保证对 $x\le y$ 有
$$
 \sum_C(c_y(C)-c_x(C))^2\le Q(y)-Q(x).
$$
先在给定几何的时间 $v=Q(x)/Q(n)$、振幅 $1/\sqrt{Q(n)}$ 下观察路径。Rademacher 四阶矩上界给任意两时刻的条件四阶增量至多 $3|v_2-v_1|^2$；若有平坦段，系数也在该段上恒定。这给出统一的连续路径紧性。确定时钟取 $V(x)$ 为 $V_r$ 的节点线性插值。$Q_r/V_r\to1$、$Q(x)$ 的单调夹逼与有界的 $V_r$ 增量一起给
$\sup_{0\le x\le n}|Q(x)/Q(n)-V(x)/V_n|\to0$ 几乎处处，且 $Q(n)/V_n\to1$。拉回确定时钟后仍紧。结合 (2) 即得定理。

此外，按格点的一次固定枚举给簇编号后，任意固定有限个簇的颜色对整个归一化路径的贡献一致为 $o(1)$。因此布朗极限对任意固定有界的原键及颜色观测也是渐近独立的：先给定全部键与最初有限个颜色使用上述极限，再用条件期望的 $L^1$ 逼近推广到任意固定观测。单窗 $X_j$ 的律及其相邻尺度变化仍须单独识别。

## 通常的尺度指标时间

写 $\mu_j=\operatorname{Law}(X_{1/R_j})$，$\psi_l(x)=\psi(x/l)$，并记 $V_\mu(l)=\mathbb E_\mu X(\psi_l)^2$。对每个固定间隔 $h\ge1$，定义
$$
 k_h(\mu)=\frac{\mathbb E_\mu X(\psi)X(\psi_{\lambda^h})}{\sqrt{V_\mu(\lambda^h)}}.
$$
精确尺度重标给出 $K_{j,j+h}=k_h(\mu_j)$。共同矩界及该固定尺度比分母的一致下界使 $k_h$ 在原格距轨道的闭包上连续有界，而且 $0\le k_h(\mu_j)\le C\lambda^{-h/2}$，这同样传至切线。若整条几何网格的场律经验分布 $N^{-1}\sum_{j=1}^N\delta_{\mu_j}$ 收敛于 $\Pi$，则置
$$
 \sigma_\Pi^2=1+2\sum_{h\ge1}\int k_h(\mu)\,d\Pi(\mu).
 \tag{3}
$$
有 $V_{\lfloor sN\rfloor}/N\to s\,\sigma_\Pi^2$ 在 $0\le s\le1$ 上一致成立。事实上 $V_n=n+2\sum_{h=1}^{n-1}\sum_{j=1}^{n-h}k_h(\mu_j)$。先固定有限个 $h$ 取 Cesàro 极限，再利用一致可求和的 $h$ 尾；因此 $V_n/n\to\sigma_\Pi^2$，从而有上述一致收敛。

特别取 $\lambda=2$。若对数磁化率上增长指数为二，则在实现该指数的 dyadic 前缀 $N$ 上，[对数尺度选择定理](logarithmic-selection.md)给出经验分布趋于单个归一化 Coulomb 高斯场律 $\delta_{\mu_{\rm C}}$。即使只在这些前缀上收敛，固定 $h$ 时整个前缀上的 $|k_h(\mu_j)-k_h(\mu_{\rm C})|$ 平均也趋零，故所有较短前缀的部分和误差除以 $N$ 一致趋零。再删去 $h$ 尾，即得同一结论，其中
$$
 \sigma_{\rm C}^2
 =1+2\sum_{h\ge1}
 \frac{\mathbb E_{\mu_{\rm C}}X(\psi)X(\psi_{2^h})}
      {\sqrt{V_{\mu_{\rm C}}(2^h)}} .
$$
Coulomb 协方差给 $V_{\mu_{\rm C}}(2^h)=2^{5h}$。据此，在上述相应的全序列或 Coulomb 前缀上，按通常指标时刻 $r/N$ 对 $S_r/\sqrt N$ 线性插值，其条件颜色律对几乎每个原 FK 配置收敛至 $\sigma_\Pi B$ 或 $\sigma_{\rm C}B$，其中 $B$ 是标准布朗运动。这里使用的是确定时钟的一致收敛与已证的条件路径极限。
