# 原点 FK 簇增长比与边缘二点振幅

在三维最近邻精确临界自由态，记 $G(x)=\mathbb P(0\leftrightarrow x)$、$M(r)=\sum_{|x|_2\le r}G(x)$、$\chi_R=\sum_{|x|_\infty\le R}G(x)$、$\mathcal B_R=\sum_{|x|_\infty\le R}G(x)^2$。令
\[
 L(n)=\frac{M(2n)+M(3n)}{M(n)},\qquad
 \rho=\limsup_{n\to\infty}\frac{\log\chi_n}{\log n}\in[3/2,2].
\]
指数范围用[原临界磁化率的上增长指数](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/coulomb-scale-selection.md)及红外上界。下列两个结论适用于同一个未改变原点和温度的 FK 律：
\[
 \limsup_n L(n)\ \ge\ 2^\rho+3^\rho,                                      \tag{1}
\]
\[
 \liminf_n L(n)>5\quad\Longrightarrow\quad
 \frac{\chi_n}{n^{3/2}}\longrightarrow\infty,\qquad
 \lim_{|z|\to\infty}|z|^{3/2}G(z)=\infty .                                   \tag{2}
\]
在 (2) 的同一分支上，对每个固定 $s>1$，$\mathcal B_{\lfloor sn\rfloor}-\mathcal B_n\to\infty$，且 $\mathcal B_n/\log n\to\infty$。这给[球质量比的协方差唯一性判据](spectral-band-selection.md)增加了可检验的反向结论。只要一条远距序列上的 $|z|^{3/2}G(z)$ 有界，或一条尺度序列上的 $\chi_n/n^{3/2}$ 或固定倍率壳泡图有界，就有
\[
 \liminf_n L(n)\le5 <2^{3/2}+3^{3/2}\le\limsup_n L(n).                      \tag{3}
\]
因而存在两条协方差不同的原磁化场子列。特别地，若二点唯一且球质量指数正好为 $3/2$，则 $M(n)/n^{3/2}$ 中的缓变因子必须趋于无穷。这些推论没有判定原模型究竟落在哪一支。

## 从两个步长得到一致增长

欧氏球与立方盒的磁化率在固定倍率变换下可比，因而两者有同一上对数增长指数。若 (1) 不成立，存在 $0<\lambda<1$，使对一切充分大的整数 $n$，
\[
 2^\rho F(2n)+3^\rho F(3n)\le\lambda(2^\rho+3^\rho)F(n),\qquad
 F(n)=M(n)/n^\rho .
\]
于是可在两个步长中选择一个 $k=2,3$ 使 $F(kn)\le\lambda F(n)$。从任一足够大的固定整数出发一直迭代。相邻半径的比不超过三，用上端的单调 $M$ 界住中间半径，且到达半径 $R$ 的步数至少为 $\log_3(R/n)$。这给 $M(R)\le C R^{\rho+\log_3\lambda}$，与 $\rho$ 矛盾。

若 $\liminf L>5$，取 $\alpha>1$ 使 $2^\alpha+3^\alpha<\liminf L$。从任一大整数 $r$ 出发，每步均可取 $k=2,3$ 使 $M(kr)\ge k^\alpha M(r)$。到了 $S\ge r$ 前的最后一个半径至少为 $S/3$，由单调性得到
\[
 M(S)/M(r)\ge 3^{-\alpha}(S/r)^\alpha,\qquad
 \chi_S/\chi_r\ge c(S/r)^\alpha .                                            \tag{4}
\]
整数取整及欧氏球与立方盒的夹逼只影响常数。在后式中也可用同半径的固定倍率可比性直接换算。这个论证允许每步选择的倍率依赖当前半径。

## 利用原格极小费用的子列

写 $q(j)=G(je_1)$、$P_n=\sum_{j=0}^n(1+j)q(j)$。Messager–Miracle-Solé 比较给 $q(j)\le C\chi_j/j^3$。由 (4) 与 $\sum_{j\le n}j^{\alpha-2}\le C_\alpha n^{\alpha-1}$，
\[
 P_n\le C\chi_n/n ,\qquad
 E_n:=\chi_n P_n/n^2\le C(\chi_n/n^{3/2})^2 .                               \tag{5}
\]
有限多个小 $j$ 项由 $\chi_n/n\gtrsim n^{\alpha-1}$ 吸收。这里的 $P_n$ 是未经归一的平面积分。所用的外部研究输入是仓库同一精确临界态的[极小费用定理，式 (1)、(2)、(12)](https://github.com/TheorySwampland/ising-model-cache/blob/c4475a0aeee8e19940a400c72da555cc38dade2f/research/critical-3d-ising-lorentzian/work/gaussian-scale-orbit.md)。该定理给出：若 $\liminf E_n<\infty$，在实现这个下极限的序列上 $\chi_n/n^{3/2}\to0$，同时 $P_n/\sqrt n\to\infty$。其比值 $nP_n/\chi_n$ 遂无界，与 (5) 第一式矛盾。故 $E_n\to\infty$，(5) 第二式给 (2) 的第一项。

用 (4) 取固定大整数 $K$ 使 $\chi_{Kn}\ge2\chi_n$。由于外壳上 $G(x)\le q(n)$，有 $\chi_n\le\chi_{Kn}-\chi_n\le C_K n^3 q(n)$。对 $n\le |z|_\infty\le sn$，MMS 的另一侧比较给 $G(z)\ge q(\lceil 3sn\rceil)\gtrsim_s\chi_n/n^3$。这使 (2) 对所有方向成立。在该壳上求平方和，下界是 $c_s\chi_n^2/n^3\to\infty$；再累加二进壳并取 Cesàro 平均，即得总泡图结论。此处的壳有固定相对厚度。

同一条件还有单臂推论。令 $\pi(n)=\mathbb P(0\leftrightarrow\partial[-n,n]^3)$。在[由窗方差给出的单臂界 (1)](one-arm.md) 中取 $R=Kn$，由 (4) 可固定足够大的 $K$ 使 $C_\psi\chi_{2n}/\chi_{Kn}\le1/2$。于是
\[
 \pi(n)\ge c_K\sqrt{\chi_n/n^3},\qquad n^{3/4}\pi(n)\longrightarrow\infty .        \tag{6}
\]
所以仅有一列 $n^{3/4}\pi(n)$ 有界也足以推出 (3)，不必从单臂观测恢复簇的质量或形状。

若另外已知 $\liminf E_n<\infty$，同一极小费用定理还给出真正的 Coulomb 场子列；沿此列 $M(kn)/M(n)\to k^2$，故 $\limsup L(n)=13$。上界可由每条二点切线的正 Yukawa 径向表示给出：包括接触项时，$M_\mu(s)/s^2$ 仍非增。对 (3) 的一般前提，上端只使用 (1)，无需假设存在一条有限费用子列。
