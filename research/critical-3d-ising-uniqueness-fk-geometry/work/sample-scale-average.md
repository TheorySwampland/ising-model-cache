# 同一 FK 样本的对数尺度平均

保留[自由盒估计](free-box-screen.md)的全空间归一化和记号。对固定实紧支光滑源 \(g\) 记
\[
 P_R(\omega)=\prod_C \cos\!\left(b_R\sum_{x\in C}g(x/R)\right).
\]
它是给定全部 FK 键时场的特征函数。对固定非负紧支光滑 \(h\)、可测 \(0\le k\le1\)，也考虑未着色的二阶质量
\[
 U_R(\omega)=b_R^2\sum_{x,y}h(x/R)h(y/R) k((x-y)/R)
                   \mathbf1_{\{x\leftrightarrow y\}} .
 \tag{1}
\]
在下面的概率陈述中随机性只来自同一原临界 FK 键样本。在任意 \(S\ge R\) 上（\(R\) 充分大）有
\[
 |\operatorname{Cov}(P_R,P_S)|\le C(R/S)^{1/2},\qquad
 |\operatorname{Cov}(U_R,U_S)|\le C(R/S)^{1/4}.
 \tag{2}
\]
两个尺度可用不同的固定探针；第二个常数可以取成与 \(0\le k\le1\) 无关。这里控制的是不同尺度的几何响应，即把所有簇颜色都积分掉之后剩余的随机性。

## 从空间分离到尺度分离

以下 \(T_z\) 表示格点平移，均在原 FK 概率空间中作用。先在同尺度把两观察窗平移到 \(d=|z|_\infty\gg R\) 的距离，各用边长 \(\asymp d\) 且不相交的自由盒。对有界分划观测 \(F,G\)（模至多 \(M\)，合并代价常数至多 \(K\)），将第二个观测用 (5) 第一式换为其只用盒内边的版本。此版本对第一个盒的外部边可测。对第一个观测用 (5) 第二式，减去自由盒的确定均值，得到
\[
 |\operatorname{Cov}(F_R,T_z G_R)|\le C M K R/d .
 \tag{3}
\]
期望中心化只改变绝对常数。一般小距离直接用各自的二阶矩。对 \(P_R\)，(3) 给出空间协方差 \(C\min(1,R/d)\)。对 (1)，先取 \(F=U\wedge M\)，此截断的合并代价常数至多一。\(U_R\le Q_R=\sum_C(b_R\sum_{x\in C}h(x/R))^2\)，条件 Jensen 及 Ising 配对界给出 \(\sup_R\mathbb E Q_R^4<\infty\)。所以 \(\|U_R-U_R\wedge M\|_2\le C/M\)，取 \(M=(d/R)^{1/2}\) 就得到空间协方差 \(C\min(1,(R/d)^{1/2})\)。

记比较中的较小尺度中心化观测为 \(Y_R\)，其空间协方差指数为 \(\alpha\)，分别取 \(1\) 和 \(1/2\)。令 \(A_D\) 是把变量平移到 \(\{0,\ldots,D-1\}^3\) 各点后的平均。对两平移点之差求和给出
\[
 \|A_DY_R\|_2\le C\min(1,(R/D)^{\alpha/2}).
 \tag{4}
\]
这里用 \(\alpha<3\)，故壳层求和在大距离给出所示幂。

较大尺度中心化观测 \(Z_S\) 对平移缓慢变化：
\[
 \|T_zZ_S-Z_S\|_2\le C\min(1,|z|_\infty/S).
 \tag{5}
\]
对 \(P_S\)，在同一键与颜色样本上积分颜色，条件 Jensen 将左侧控制在平移前后两个场值差的 \(L^2\) 范数；光滑测试函数和共同方差界给出 (5)。对 \(U_S\)，位移核 \(k\) 不随两点共同平移而变。对 \(|z|\le S\)，两个窗权的乘积差由 \(C|z|/S\) 乘固定较大光滑窗的权重乘积控制，该窗的随机 \(Q_S\) 有一致二阶矩。大位移用三角不等式。这一步允许锐的近对、远对指示函数。

对二幂 \(D\)，有 \(A_{2D}=B_D A_D\)，其中 \(B_D\) 平均八个角点 \(\{0,D\}^3\) 的平移。于是
\[
 |\mathbb E[((A_D-A_{2D})Y_R) Z_S]|
 \le \|A_D Y_R\|_2\|(I-B_D^*) Z_S\|_2
 \le C\min(1,(R/D)^{\alpha/2})\min(1,D/S).
 \tag{6}
\]
从 \(D=1\) 开始望远镜求和，余项由 (4) 趋于零。将二幂按 \(D\le R\)、\(R<D\le S\)、\(D>S\) 分组，(6) 的总和至多 \(C(R/S)^{\alpha/2}\)，这就证明了 (2)。整个过程没有把模型在两个观察尺度的期望互换。

## 逐样本的结论

固定 \(\lambda>1\)，\(R_j=\lambda^j\)。对 \(Y=P\) 或 \(U\)，(2) 的尺度协方差在 \(|j-k|\) 上可求和，所以
\[
 \mathbb E\left|\frac1n\sum_{j<n}\big(Y_{R_j}-\mathbb EY_{R_j}\big)\right|^2\le C_\lambda/n,qquad
 \frac1n\sum_{j<n}\big(Y_{R_j}-\mathbb EY_{R_j}\big)\longrightarrow0\quad\text{几乎处处}.
 \tag{7}
\]
在 \(n=m^2\) 上用 Chebyshev 与 Borel–Cantelli。对有界的 \(P\) 用相邻平方间隔填满；对非负 \(U\) 用未中心化部分和的单调性以及 \(\sup_j\mathbb E U_{R_j}<\infty\) 夹住中间区间。可对任意可数个源和位移核同时取概率一事件。同一证明适用于实尺度 \(R=e^u\) 对 \(0\le u\le T\) 的均匀平均，以对数尺度的指数衰减积分控制方差，取 \(T=m^2\) 再填满；对可测位移核和连续窗保证联合可测。

在 \(h=\psi\) 时 \(\mathbb E Q_R=1\)，故同一配置上的对数平均 \(Q_R\to1\)（指平均值）。记
\[
 M_R(\varepsilon)=\sum_{\operatorname{diam}_\infty C>\varepsilon R}
             \left(b_R\sum_{x\in C}\psi(x/R)\right)^2 .
\]
取 \(U_{R,\varepsilon}\) 的位移核为半径 \(\varepsilon\) 内等于一、半径 \(2\varepsilon\) 外为零的连续函数，\(0\le k\le1\)。逐配置有 \(M_R(\varepsilon)\ge Q_R-U_{R,\varepsilon}\)。[尺度占比定理](logarithmic-selection.md)的证明给出 \(\lim_{\varepsilon\downarrow0}\limsup_n n^{-1}\sum_{j<n}\mathbb E U_{2^j,\varepsilon}\le1/3\)。对可数的 \(\varepsilon\downarrow0\) 应用 (7)，单调性延拓到所有 \(\varepsilon\downarrow0\)，得
\[
 \boxed{\displaystyle
 \lim_{\varepsilon\downarrow0}\liminf_{n\to\infty}
 \frac1n\sum_{j<n}M_{2^j}(\varepsilon)\ \ge\ \frac23
 \quad\text{对几乎每个原临界 FK 配置}.}
 \tag{8}
\]
同理，沿对数磁化率增长斜率趋于 \(\rho\) 的前缀，可将右边改为 \(\rho/2\)。连续对数尺度也有 (8)，采用尺度占比定理的实尺度版本。这里的大簇按其全格点直径定义，所称质量只计算 \(\psi\) 窗内的点；固定 \(\varepsilon\) 后才取长尺度平均。

(7) 去除了同一 FK 样本中的尺度平均涨落。确定序列 \(\mathbb E P_R\) 自身仍可能漂移，(7) 和 (8) 都没有给出相邻尺度的场律差或排除低密度尺度上的其它切线。
