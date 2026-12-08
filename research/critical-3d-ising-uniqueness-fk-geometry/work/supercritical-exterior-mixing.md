# 超临界无限根簇上的内外混合

令 $\widehat\mu_\beta=\phi_\beta(\cdot\mid0\leftrightarrow\infty)$，$\beta>\beta_c$；$\nu$ 为临界远点条件 IIC。设 $K$ 是固定有限键窗，$N_\beta\to\infty$ 是任意速度的确定半径。将 $B_{N_\beta}$ 外的全部边、全部外部顶点的**全空间**同簇分划及其中哪些顶点属于无限簇一起记为 $Z_\beta$。则
\[
 d_{\rm TV}\!\left(
 \mathcal L_{\widehat\mu_\beta}(\omega_K,Z_\beta),\
 \nu_K\otimes\mathcal L_{\widehat\mu_\beta}(Z_\beta)\right)
                   \longrightarrow0\qquad(\beta\downarrow\beta_c).            \tag{1}
\]
这给出了超临界无限根簇条件下对任意远处键测试的一致混合。证明保留[超临界 IIC 识别](rooted-limit-selection.md)所用的端点平均和有限缓冲区，另需一次能交换两份流外部限制的切换。

## 交换外部流、保留内部流

沿用该文 (2)–(5) 的 $u,y,g,a_y(u),W$ 及端点混合。以固定 $B_n$ 包住内窗 $K$，先固定诸半径
\[
              n<s<m<r_1<\cdots<r_k=M<N,\qquad y\notin B_N.
\]
内外测试 $A,B$ 分别为第一流在 $K$ 上、$B_N$ 外部的 $[0,1]$ 值函数；也允许各自先积分该区域中独立的 Bernoulli 补边，故覆盖原 FK 柱事件。对 $u\in B_M\setminus B_m$，置 $\eta=n_1+n_2$。令 $\mathcal H$ 表示存在子流 $j\le\eta$，其源为 $u,y$，在 $K$ 上为零，在全部外部测试边上等于 $\eta$（可取为 $B_N$ 外全部边）。这是只看总流的事件。有限图中在 $\mathcal H$ 上按多重边编号，选择一个确定的这种子流并翻转其中的两流分配。未归一权保持，内窗的第一流保持，外部第一流与第二流交换，源从 $(0y,\varnothing)$ 换成 $(0u,uy)$，这是 [Panis 的局部切换 (5.8)](https://arxiv.org/html/2406.15243v2#S5)。在 $\mathcal H$ 上必有 $U_u=1$，因为子流给出 $u$ 至 $y$ 的路径。以 (2) 第一式控制 $\mathcal H^c$ 的余权，得
\[
 \big|E^{0y,\varnothing}[U_u A(n_1) B(n_1)]
                  -a_y(u) E^{0u}A\, E^{uy}B\big|
                 \le a_y(u) P^{0u,uy}(\mathcal H^c).                         \tag{2}
\]

在已换源的两个独立流中，用两类事件上盖失败。第一类是 $n_1$ 有分量同时碰到 $B_M$ 与 $B_N^c$；第二类是 $n_2$ 有分量同时碰到 $B_n$ 与 $B_m^c$。如果二者均不发生，$j$ 可取为 $n_1$ 中所有碰到 $B_N^c$ 的分量加上 $n_2$ 中所有碰到 $B_m^c$ 的分量（保留各边重数）。前者不含第一流的源，后者包含第二流的两个源，且均避开内窗；两者一起包含所有外部边的总流。因此
\[
 \begin{split}
 P^{0u,uy}(\mathcal H^c)\le {}&
 \phi_{\Lambda,\beta}(B_M\leftrightarrow B_N^c)/g(0,u)
    +\phi_{\Lambda,\beta}(B_n\leftrightarrow B_{s-1}^c)\\
 &+\sum_{z\in\partial B_s}g(u,z)g(z,y)/g(u,y).                               \tag{3}
 \end{split}
\]
第一项用有源流加 Bernoulli 补边后的条件 FK 支配。第二流按其 $u,y$ 骨架是否到达 $B_s$ 区分。若到达，用经过 $z$ 的链上界得到末项。若未到达，第二类事件的见证路径在首次离开 $B_s$ 前只能使用骨架之外的键。给定骨架，这些背景边可用未加条件的全盒自由 FK 支配；这也包括检验为偶重数的边，见[骨架背景的条件耦合](iic-backbone-localization.md)及 [Panis (5.14)–(5.19)](https://arxiv.org/html/2406.15243v2#S5)。背景见证只需从 $B_n$ 到 $\partial B_s$，故第二项使用 $B_{s-1}^c$。全部界在同一有限自由图上成立。

## 对任意远处测试一致

固定容许误差。选 $s$ 大使临界的 $B_n\leftrightarrow B_{s-1}^c$ 概率足够小，再选 $m$ 大，使 $|\partial B_s|\sup_{u\notin B_m,z\in\partial B_s}G(u-z)$ 足够小，并使全部 $u\notin B_m$ 的临界内窗条件边际接近 $\nu_K$。此后按[权重的二阶估计 (4)](rooted-limit-selection.md)固定 $k,\epsilon,r_1,\ldots,r_k=M$。最后取 $N$ 大到使 $\phi_{\beta_c}(B_M\leftrightarrow B_N^c)$ 小于预定的误差乘 $\min_{u\in B_M}G(u)>0$。每项都是有限尺度的选择。先耗尽自由图，再在固定 $\beta>\beta_c$ 送混合远端 $y$ 的环带 $T_L$ 趋无穷，最后送 $\beta\downarrow\beta_c$。在 (3) 中，第一、第二项的 FK 事件均可由相应有限环带内的键判定，其概率在温度极限中收敛；末项乘以 $a_y(u)$ 后所有远端二点之比对端点混合给出与原识别证明相同的抵消。故 (2) 的总误差在 $\limsup$ 中任意小，且与 $B$ 的选择无关。

具体地，同时对 $AB$ 和 $B$ 用 (2)，两次以 $W$ 换回原律各付 $\sqrt{C'/k+\epsilon}$。在两次换源后的表达式作差，各项至多只剩系数 $|E^{0u}A-\nu(A)|$ 乘 $a_y(u)$，因为 $0\le E^{uy}B\le1$。后一 $B$ 期望无须自身收敛。有限多个 $u$ 的局部 FK 期望随 $\beta\downarrow\beta_c$ 趋于相应临界值，各自与 $\nu(A)$ 的误差可由最初的 $m$ 控制。对于固定 $\beta$ 的外部柱测试 $B$，加权远点混合在 $L\to\infty$ 后给 $\widehat\mu_\beta(AB)$ 和 $\widehat\mu_\beta(B)$，因归一化根簇环带密度的 $L^1$ 收敛对有界测试一致。外部柱测试可随 $\beta$ 改变，且不限支撑大小；在每个 $\beta$ 下再以外部柱函数于 $L^1(\widehat\mu_\beta)$ 中逼近任何有界外部可测测试。由于 $K$ 只有有限多个局部态，这种一致估计正给整个外部边配置与内窗的乘积全变差结论，对所有 $N_\beta\to\infty$ 成立。

## 在同一界中保留完整的外部分划

先按所需误差取上节的固定混合半径 $N$，再固定 $L>N+2$。在删掉 $B_N$ 的环带图内，若有两枚不同分量同时碰到 $B_N$ 的外邻层与 $\partial B_L$，记事件 $D_{N,L}$。对固定 $N$，$\nu(D_{N,L})\to0$，因为其递减极限需要在删掉 $B_N$ 之后有两个碰到外邻层的无限分量，而 $\nu$ 的全图唯一无限簇只有一个端。先固定 $L$，由[超临界条件极限](rooted-limit-selection.md)，$\widehat\mu_\beta(D_{N,L})\to\nu(D_{N,L})$。

在 $D_{N,L}^c$ 上，删掉 $B_N$ 完全保留 $B_L$ 外全部顶点的全空间同簇关系。经过 $B_N$ 的连接路可在环带内将首次进盒及末次出盒的相邻点连起来。同样保留所有这些顶点是否通无穷：对一条通无穷的简单路，其末次离盒至无穷的尾段仍在删盒图上，可用相同绕行接回原起点。于是当 $N_\beta>L$ 时，$Z_\beta$ 可用仅由 $B_N$ 以外的键决定的读数替代，改错任何一处的总概率至多 $\widehat\mu_\beta(D_{N,L})$。依次放大缓冲区，用上节对全体外边测试的估计即得 (1)。
