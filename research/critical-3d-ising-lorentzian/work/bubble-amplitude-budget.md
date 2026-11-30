# 用实际 bubble 的平均费用选取非仿射尺度

记 \(Q_r=[-r,r]^3\cap\mathbb Z^3\)、\(\chi_r=\sum_{Q_r}G\)、\(B_r=\sum_{Q_r}G^2\)。固定 \(D>1\)、\(0<\theta<\log D\)，令 \(R_j=\lfloor\exp(D^j)\rfloor\)、

\[
f_N=\max\{0,\log(B_{R_N}/\log R_N)\},\quad
u_j=\log(B_{R_{j+1}}/B_{R_j}),\quad
k_N=\#\{1\le j<N:u_j\ge\theta\}.
\]

在原临界三维最近邻模型中，每个充分大的 \(N\) 都有

\[
k_N\le C_{D,\theta}\,(1+\log N+f_N). \tag{1}
\]

若 \(B_R\le C(\log R)^P\) 于所有大 \(R\)（\(P<\infty\) 固定），则可去掉右边的 \(\log N\)，常数亦可依 \(P\)。与用历史最大振幅的估计相比，(1) 测量前缀结尾的实际二点平方和，允许孤立物理半径的磁振幅很大。

## 单指数权重选择原格中心

先给定大截止 \(X\)，写 \(n_X=\lfloor\log_2 X\rfloor\)、\(H_i=2^{-3i/2}\chi_{2^i}\)。平方质量的原格历史比较给 \(\sum_{i=0}^{n_X}H_i^2\le C B_X\)。固定 \(\eta=1/100\)，在 \([n_X/512,n_X/256]\) 的整数 \(n\) 上平均

\[
W_n=\sum_{i=0}^{n_X}2^{-2\eta|i-n|}H_i^2 .
\]

指数权重的总和有限，故可选一个 \(n\) 满足 \(W_n\le C B_X/\log X\)。记 \(U=2+C\sqrt{B_X/\log X}\)。于是对全部 \(i\le n_X\)，\(H_i\le U2^{\eta|i-n|}\)。反向用 \(P_{2^i}=2^{-i/2}\sum_{k\le2^i}(1+k)q(k)\le C\sum_{h\le i}2^{-(i-h)/2}H_h\)，右边至多 \(CU2^{\eta|i-n|}\)。Duminil-Copin–Panis 与 MMS 给 \(H_i P_{2^i}\ge c\)。两者合并得

\[
|\log_2 H_i|\le C+\log_2 U+\eta |i-n| . \tag{2}
\]

这是根据当前 \(B_X/\log X\) 付清的完整微观历史锥形界。[平方易感率的历史，MD27f](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/mass-record-density.md#52-the-bubble-is-equivalent-to-the-square-mass-history) · [轴向历史卷积及点态下界](marginal-bubble-response.md)

取 \(a=5/4\)、\(D_i=(3-a)i-\log_2\chi_{2^i}\)。其线性基准斜率为 \(g=3/2-a>\eta\)。由 (2) 对全部 \(i\le n\) 有 \(D_i\le gn+C+\log_2 U-(g-\eta)(n-i)\)；而 \(D_{n+h}\ge gn+(g-\eta)h-C-\log_2 U\)。所以在 \(O(1+\log U)\) 个额外二幂层内有新的前缀最大记录。再前行至首个 \(\chi_{2^{i+1}}\ge(5/4)\chi_{2^i}\)，在此以前仍在创纪录。若这一步在 \(C'(1+\log U)\) 层内始终未出现，\(\log_2\chi\) 的新增将低于 \(3i/2\) 的基准增长，差距超过 (2) 两端所容许的误差（\(\eta<3/2-\log_2(5/4)\)）。当 \(\log U=o(n_X)\) 时，所有指标均在截止前。取所得 \(R=2^i\)，有 \(R\in[X^{1/600},X^{1/128}]\) 于充分大的这类截止，且每个进一步协方差聚点的逆谱非仿射。[原记录的方差下界与分离二点](trace-variance-scale.md) · [非仿射性](positive-shell-jump.md)

将 (2) 的中心从 \(n\) 移到 \(i\) 至多把常数 \(U\) 换成 \(U^C\)。因此在任意固定倍数的 \(R\) 盒内有

\[
G(z)\le C U^C R^{-3/2}
       \left(\frac{R}{1+|z|_\infty}\right)^{3/2+\eta},\qquad
 cU^{-C}\le\frac{\chi_R}{R^{3/2}}\le C U^C. \tag{3}
\]

这里 \(C\) 都是固定的有限指数或常数。由 \(H_h\) 上界、MMS 及二幂取整得到第一式。归一行核 \(a_R G\) 的费用也只多 \(U\) 的固定幂。由于 \(3/2+\eta<7/4\)，在这条记录上，移动壳清除、两次 Young 及有限格点精度测试均可用 \(U\) 的固定幂支付。具体可取内盒相对宽度 \(\delta=U^{-C_1}\)，使短跳费用 \(O(U^C\delta^{5/4})\to0\)，再取 \(t=U^{C_2}\) 使真实内外筛分及内壳项均趋零。常数依次固定。此处 \(U\to\infty\) 由临界 \(B_X/\log X\to\infty\) 给出。结论是：若实际局部树图及剪裁误差乘 \(U\) 的每个固定幂都趋零，便与非仿射精度的固定非零配对矛盾。[三维有限强度与对偶检验](logarithmic-shell-exclusion.md) · [只在给定截止以前使用的清除界](local-bubble-jump.md)

## 好环数与结尾平方和

若 (1) 不成立，取 \(X=R_N\) 使 \(k_N/(1+\log N+f_N)\to\infty\)。此时 \(f_N=o(N)\)，(2) 提供的中心和见证均适用。历史最大振幅 \(M(X)=2+\max_{r\le X}r^{3/2}q(r)\le C(1+\sqrt{B_X})\le\exp(C_D N)\)，因为 \(\ell^1\) 球内每个点的二点均至少为 \(q(r)\)。据[有限截止的多电流转换](local-bubble-jump.md)，只需舍去内保护尺度低于 \(CM(X)^8\) 的 \(O(1+\log N)\) 个最早 \(\log_D\log\) 指标。末尾舍去固定个指标让所有完整保护区落在 \(d=X^{1/2048}\) 的一小份内。固定间隔稀疏后还剩 \(c k_N\) 个好环。这给实际局部树图系数 \(C e^{-c k_N}\)。

格点测试照原稿截到 \(Q_{X^{1/8}}\)，在 \(|z|>X^{1/4}\) 的换源中心只用未改进树图。由 \(R\le X^{1/128}\) 及 (3)，远换源误差、近碰及测试截断均为 \(O(U^C X^{-c})\)，主树图误差为 \(O(U^C e^{-c k_N})\)。现 \(\log U=O(1+f_N)=o(k_N)\)，全部误差乘任意固定幂的 \(U\) 后仍消失，与前节见证冲突。得 (1)。

若全尺度 \(B_R\le C(\log R)^P\)，历史振幅至多 \(C(\log R)^{P/2}\)，故 \(p_*=3/2\) 且 \(q(r)\le C r^{-5/4}\) 对全部充分大 \(r\) 成立。无需舍去随截止变动的最早 \(O(\log N)\) 个指标。确切地说，[局部转换的平方穿越界](local-bubble-jump.md)此时对保护环任意大而固定的开始半径统一成立。保护窗的远端比可由全尺度相对梯度 \(C(\log |y|)^P/|y|\) 及固定幂隔离支付。[一般远端的两层转换](bubble-growth-window.md)同样无需温度变化。选取率 \(C/\sqrt{\log n}\) 后，只有固定个初始指标需舍弃。若 \(k_N/(1+f_N)\to\infty\)，按上段得矛盾，即该分支有

\[
k_N\le C_{D,\theta,P}(1+f_N). \tag{4}
\]

## 原格推论

令 \(F_N=1+\max_{1\le j\le N} f_j\)。每个 \(u_j\) 至多 \(\log D+C+F_N\)，而 \(\sum_{j<N}u_j\ge N\log D-O(1)\)。故 \(k_N\ge c N/F_N\)。结合 (1)，\(F_N(F_N+\log N)\ge cN\)，从而 \(F_N\ge c'\sqrt N\)。回到整数半径给出无条件下界

\[
\max_{3\le r\le X}
 \log\!\left(2+\frac{B_r}{\log r}\right)
   \ge c\sqrt{\log\log X}\qquad(X\text{ 充分大}). \tag{5}
\]

这加强了单纯的轴向历史最大下界，因为 \(B_r/\log r\le C(2+\max_{k\le r}k^{3/2}q(k))^2\)。

若 \(B_R=(\log R)^{1+o(1)}\)，有 \(f_j=o(j)\)。在指标倍增块 \([N/2,N)\) 上，\(\sum u_j\ge(N/2)\log D-o(N)\)，其中每个 \(u_j\le o(N)+O(1)\)。取固定 \(\theta<(\log D)/2\)，该指标块中的好环数必趋于无穷。在不交倍增块上求和得 \(k_N/\log N\to\infty\)。由 (4)，\(f_N/\log N\to\infty\)，再用 \(R_N\le R\le R_{N+1}\) 的单调性，得到全整数结论

\[
\frac{B_R}{\log R\,(\log\log R)^p}\longrightarrow\infty
\quad\text{对所有固定 }p>0,\qquad
\text{若 } B_R=(\log R)^{1+o(1)}. \tag{6}
\]

全局 \(A(r)\le(\log r)^{o(1)}\) 通过 MMS 与 \(B_R\ge c\log R\) 保证 (6) 的条件。更一般地，若 \(B_R\le C(\log R)^P\)，在 \([N/C_P,N]\) 上选固定大 \(C_P\)，由端点相减可见至少一个好环。按这些指标块求和有 \(k_N\ge c_P\log N\)，由 (4) 即得 \(B_R\ge c\log R(\log\log R)^{c_P'}\) 对全部大 \(R\) 成立。此处 (5) 是无条件历史结论，(6) 中的当前尺度有单独的增长条件。
