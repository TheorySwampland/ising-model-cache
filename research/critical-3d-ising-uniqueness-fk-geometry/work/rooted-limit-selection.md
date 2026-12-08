# 从超临界侧构造同一个 FK–Ising 初生无限簇

令 $\phi_\beta$ 是 $\mathbb Z^3$ 上零场最近邻自由 FK–Ising 律，$\nu$ 是临界远点条件 $0\leftrightarrow y$、$|y|\to\infty$ 的 Panis 律。则对任何固定有限键窗 $K$，
\[
 d_{\rm TV}\!\left(
 \phi_\beta(\omega_K\in\cdot\mid 0\leftrightarrow\infty),\,\nu_K
 \right)\longrightarrow0,\qquad \beta\downarrow\beta_c.                       \tag{1}
\]
这是 [Panis 公开问题 2，式 (1.26)](https://arxiv.org/html/2406.15243v2#S1.SS4.SSS1) 所问的第二种构造。论证仅在已经固定的观察尺度上从超临界侧传温度极限。宏观端点先在固定超临界温度下趋远。以下给出两个极限次序之间的估计。

## 在有穷图上将远源换成缓冲区中的源

先在一个包含各点的大自由盒 $\Lambda$ 内工作。写 $g(a,b)=\langle\sigma_a\sigma_b\rangle_{\Lambda,\beta}$，$P^{ab,\varnothing}$ 为源 $a,b$ 的流 $n_1$ 加独立空源流 $n_2$ 的积律。设 $U_u$ 是 $u$ 在 $n_1+n_2$ 中与 $0$ 相连的指标。对任意 $y\ne0$ 有
\[
 E^{0y,\varnothing}U_u=a_y(u):=\frac{g(0,u)g(u,y)}{g(0,y)},\quad
 E^{0y,\varnothing}U_uU_v\le
 \frac{g(0,u)g(u,v)g(v,y)+g(0,v)g(v,u)g(u,y)}{g(0,y)}.                      \tag{2}
\]
这是任意温度下的有限图切换等式和二点链上界，见 [Aizenman–Duminil-Copin，命题 A.3 及其有限图证明](https://arxiv.org/pdf/1912.07973)。$u=v$ 时第二界由第一式直接成立。

固定 $0\le F\le1$，只读 $n_1$ 在 $K$ 上的值；$D$ 为 $K$ 的有限端点集。对不同的 $0,u,y$ 且 $u,y\notin D$，有
\[
 \left|E^{0y,\varnothing}[U_u F(n_1)]-a_y(u) E^{0u}F(n_1)\right|
 \le \frac{g(0,u)}{g(0,y)}
                  \sum_{z\in D}g(u,z)g(z,y).                                 \tag{3}
\]
在双流总图中令 $H$ 为仅用 $K$ 以外的边能把 $u$ 连到 $y$。在 $H$ 上，选择一条由总流的带编号多重边决定的 $u,y$ 路，沿其交换两份流的颜色。这个切换保持 $n_1|_K$，把源分配 $(0y,\varnothing)$ 换成 $(0u,uy)$；在 $H$ 上 $U_u=1$。切换的未归一权相等，两分配的总权之比为 $a_y(u)$。对 $F=1$，(2) 第一式还给 $H^c$ 上两边相同的总权，故限定 $0\le F\le1$ 后所余差至多 $a_y(u)P^{0u,uy}(H^c)$。后一概率只要第二流从 $u$ 到 $y$ 的有序骨架避开 $D$ 就为零。按任一 $z\in D$ 的首次到达拆开骨架，用删边后二点函数的单调性，经过 $z$ 的概率至多 $g(u,z)g(z,y)/g(u,y)$，见 [Panis，式 (4.30)](https://arxiv.org/html/2406.15243v2#S4.SS2)。求和即得 (3)。在 $K$ 上先独立地以 $1-e^{-\beta}$ 补开边并积分，即可用同样的 $F$ 检验局部 FK 事件。此时有源流对应的单流期望正好是自由 FK 在这两个源相连条件下的概率，见同文命题 2.6。

## 临界二点函数给出的有限组中间尺度

写 $G(v)=\phi_{\beta_c}(0\leftrightarrow v)$，$\chi_R=\sum_{v\in B_R}G(v)$，$B_R=[-R,R]^3\cap\mathbb Z^3$。固定一个大的 $m$，对任意 $r>m$ 令 $H_r=B_r\setminus B_m$、$a_r=\sum_{u\in H_r}G(u)$。有 $a_r\to\infty$，且 $\chi_{2r}\le C\chi_r$，后一界例如由 $B_{2r}$ 的有限个 $B_r$ 平移覆盖及盒磁化率比较给出；也可直接用两点 MMS 单调性把外壳每点值上盖于 $C\chi_r/r^3$。令
\[
 B_{ij}=\frac{1}{a_{r_i}a_{r_j}}
    \sum_{u\in H_{r_i},\,v\in H_{r_j}}[G(u)+G(v)]G(v-u).
\]
对任意 $k$ 与 $\epsilon>0$ 可选取 $r_1<\cdots<r_k$，使 $B_{ii}\le C'$ 且 $B_{ij}\le1+\epsilon$ 对 $i\ne j$ 成立，$C'$ 为绝对常数。确实取 $a_r\ge\chi_r/2$，对角项至多 $2\chi_{2r}/a_r$。固定前面所有 $u$，在 $\sum_{v\in H_r}G(v-u)/a_r$ 中，临界二点比 $G(v-u)/G(v)\to1$，见 [Panis，式 (6.5)](https://arxiv.org/html/2406.15243v2#S6)，故此和趋一。同时 $\sum_{v\in H_r}G(v)G(v-u)/a_r\to0$，因 $G(v-u)\to0$ 且加权总质量趋无穷。对已固定的有限多个 $u$ 求和即可逐个选出 $r_j$。也可不用二点比，依次选 $\chi_{r+r_i}/\chi_r\le1+\epsilon/2$ 的任意大半径；其存在由磁化率至多多项式增长得出。

## 先送超临界端点到无穷

固定 $\beta>\beta_c$ 及 $L>2r_k$。令 $T_L=B_{2L}\setminus B_L$，从上文有限盒按 $g(0,y)/\sum_{z\in T_L}g(0,z)$ 对 $y\in T_L$ 抽样，再取 $P^{0y,\varnothing}$。该混合律记作 $P$。置
\[
 W=\frac1k\sum_{i=1}^k\frac1{a_{r_i}}\sum_{u\in H_{r_i}}U_u .
\]
先让自由盒 $\Lambda$ 耗尽格点。对右边的二点表达式及有源 FK 期望，这一步是通常的自由盒极限。可在单调耦合中耗尽：两固定顶点若在极限图相连，某条有限见证路径最终已全开。无须传递双流全图连通指标，只在有限图上用 (2)、(3) 估计它们的矩及其与局部事件的乘积。

再令 $L\to\infty$。写 $G_\beta(v)=\phi_\beta(0\leftrightarrow v)$ 和 $\theta_\beta=\phi_\beta(0\leftrightarrow\infty)>0$。平移遍历及唯一无限簇说明，原图中 $|C(0)\cap T_L|/|T_L|$ 几乎必趋于 $\theta_\beta\mathbf1_{\{0\leftrightarrow\infty\}}$；差集环带的密度由两个中心立方之差得到。因此对每个固定 $u$，
\[
 |T_L|^{-1}\sum_{y\in T_L}G_\beta(y-u)\to\theta_\beta^2 .
\]
对局部 FK 测试，上述混合律的期望也由同一个密度给出，趋于 $\phi_\beta(F\mid0\leftrightarrow\infty)$。每个固定有限个 $u,v,z$ 的端点比在乘进 $y$ 混合权后，其分子分母均为此类环带和，比例趋一。最后送 $\beta\downarrow\beta_c$。各固定点对的 $G_\beta$ 趋于 $G$，各固定 $u$ 的局部 FK 条件律趋于 $\phi_{\beta_c}(\cdot\mid0\leftrightarrow u)$。这是因为原临界状态唯一，从两侧有无条件局部连续性，而将一对点的全空间连接换成一大盒内连接，误差至多从固定点到该盒边缘的单臂概率；先作温度极限，临界无无限簇使后一上界随盒放大趋零。

用 $\limsup_*$ 依次表示盒耗尽、$L\to\infty$、$\beta\downarrow\beta_c$ 的迭代上限。由此 (2) 第一式给 $E_P W\to1$，第二式给
\[
 \limsup_* E_P(W-1)^2
 \le k^{-2}\sum_{i,j} B_{ij}-1 \le C'/k+\epsilon .                          \tag{4}
\]
故局部读数加权前后的差至多 $\sqrt{C'/k+\epsilon}$（迭代上限）。另一方面按 (3) 对 $u,y$ 求和，所有 $a_y(u)$ 连同 $y$ 的抽样权，在迭代极限中准确给权 $G(u)/(k a_{r_i})$。切换误差的总上界成为
\[
 \frac1k\sum_{i=1}^k\frac1{a_{r_i}}\sum_{u\in H_{r_i}}
       G(u)\sum_{z\in D}G(u-z)
 \ \le\ |D|\sup_{|u|_\infty>m,\,z\in D}G(u-z).                             \tag{5}
\]
换源后固定端点的条件期望在温度极限中就是临界的。因此对任意 $K$ 中的局部事件 $A$，
\[
 \limsup_{\beta\downarrow\beta_c}
 |\phi_\beta(A\mid0\leftrightarrow\infty)-\nu(A)|
 \le \sqrt{C'/k+\epsilon}
   +|D|\sup_{|u|_\infty>m,\,z\in D}G(u-z)
   +\sup_{|u|_\infty>m}|\phi_{\beta_c}(A\mid0\leftrightarrow u)-\nu(A)|.
\]
最后一项由临界远点 IIC 定理随 $m\to\infty$ 消失。逐次取 $m,k$ 充分大、$\epsilon$ 充分小；两次取极限之间的缓冲半径尽管可能很大，每次都只有有限多个且固定，从而得 (1)。有限键窗只有有限个取值，所以收敛为全变差。远点极限中已证的[唯一无限簇、单端性、补集和体积估计](supercritical-root-limit.md)在这一识别下属于同一个根律。

## 全部局部奇自旋矩的一致渐近振幅

在真正的正相中给无限 FK 簇着正色，其余簇独立公平着色。对任一固定奇数点集 $U$ 及任一固定局部有界键函数 $F$，有
\[
 \lim_{\beta\downarrow\beta_c}
   \frac{\mathbb E^+_\beta[F\,\sigma_U]}{m_+(\beta)}
   =\lim_{|y|\to\infty}
   \frac{\mathbb E_{\beta_c}[F\,\sigma_U\sigma_y]}{G(y)}
   =\sum_{u\in U}\nu_u(F\,h_u).                                              \tag{6}
\]
这里 $\sigma_U=\prod_{x\in U}\sigma_x$，$\nu_u$ 是以 $u$ 为根的平移 IIC。对给定图的 $U$ 上簇分划，$h_u$ 在含 $u$ 的块有奇数个点且其它所有块均有偶数个点时取该块大小的倒数，其余取零。

确实，正相下的条件簇色期望要求所有有限簇含偶数个 $U$ 点，故唯一的奇数块必须来自无限簇。在这个块内按大小倒数分摊一次，得分子为 $\sum_{u\in U}\phi_\beta[F h_u\mathbf1_{\{u\leftrightarrow\infty\}}]$。除以 $\theta_\beta=m_+(\beta)$ 再用 (1)。对于临界远点表达式，把唯一奇数块换成 $C(y)\cap U$，整理为 $\sum_{u\in U}G(y-u)\,\phi_{\beta_c}[Fh_u\mid u\leftrightarrow y]$。临界固定平移比趋一。在这两个极限中，尽管 $h_u$ 读取全空间连接，它只依赖有限多个点的分划。用 $B_M$ 内连通代替，每次可能的误差需要 $B_M$ 中有两枚不同分量均碰到 $U$ 及盒边缘。在极限 $\nu_u$ 中，这个递减事件的交需要两枚不同无限簇，概率零。先固定 $M$ 传递局部律，再放大 $M$，即证 (6)。取 $F=1$ 时公共系数至多 $|U|$ 且严格正。任选 $U$ 中一点，给余下的点作配对；由正相 GKS 不等式，左侧的比值至少为这些对的超临界二点函数之积，传温度极限仍为正。故任意有限非空奇自旋乘积的有序侧自发振幅，都由同一 IIC 在有限终端上的簇分划确定。
