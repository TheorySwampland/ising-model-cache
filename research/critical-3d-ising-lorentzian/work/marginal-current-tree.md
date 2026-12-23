# 原三维临界四点的定性树图改进

在三维最近邻 Ising 临界无限自由态，令 \(G(x)=\langle\sigma_0\sigma_x\rangle\)，\(q(n)=G(ne_1)\)，\(U_4\) 为四阶连通函数。存在 \(\varepsilon(L)\downarrow0\)，使任意两两最大范数距离大于 \(L\) 的四个端点都满足

\[
0\le -U_4(x_1,x_2,x_3,x_4)
\le \varepsilon(L)\sum_z\prod_{i=1}^4G(z-x_i). \tag{1}
\]

这个断言取精确临界温度及零外场，无需临界指数或慢变性假设。原缓存的推导在 \(G(x)\asymp |x|^{-3/2}\) 下利用多份原电流在稀疏环带内相交。这里改变各环带的半径选择，分别估计外源二点比的误差和环内二点平方和的增量。[原电流推导 CP3–CP25](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md)

## 两种红外行为

写 \(Q_r=[-r,r]^3\cap\mathbb Z^3\)、\(\chi_r=\sum_{Q_r}G\)。若 \(\limsup \chi_r/r^2>0\)，滑动红外 \(\chi_t/t^2\le C\chi_r/r^2\)（\(t\ge r\)）倒推给所有大 \(r\) 的 \(\chi_r\ge c r^2\)。取大固定整数 \(D\)，由红外上界有 \(\chi_{Dr}-\chi_r\ge cD^2r^2\)。MMS 上界使左边至多 \(C(Dr)^3q(r)\)，故 \(G(x)\asymp(1+|x|)^{-1}\)。若四个端点直径 \(d\)、最短边大于 \(L\)，树图仅在一个半径 \(d\) 的球上求和就至少为 \(c/d\)。Ising 四点的极小配对上界可以选直径边及余下一条边，得 \(|U_4|\le C/(dL)\)。这给出 (1)。[滑动红外与 MMS](https://arxiv.org/html/1912.07973v4#S5) · [四点的开关等式](https://arxiv.org/html/2112.04248)

否则 \(\chi_r/r^2\to0\)，故 \(r q(r)\to0\)，这里用 \(\chi_r\ge cr^3q(r)\)。Duminil-Copin–Panis 的点态界结合三维红外界还给 \(G(x)\ge c(1+|x|)^{-2}\)。加性梯度估计于是保证，对任意先固定的 \(M\)，

\[
\sup_{\substack{|x|_\infty>t\\ |v|_\infty\le M}}
   \left|\frac{G(x-v)}{G(x)}-1\right|
  \le C M\sup_{s\ge t/C}s q(s)\ \longrightarrow0
  \qquad(t\to\infty). \tag{2}
\]

沿最多 \(3M\) 个近邻步，格点离原点至少 \(|x|_\infty/2\)，每步上界 \(Cq(\lfloor|x|_\infty/8\rfloor)/|x|_\infty\)，即得 (2)。原临界 bubble \(B_r=\sum_{Q_r}G^2\) 发散，而红外给 \(B_r\le C(1+r)\)。因此有任意远的二幂 \(M\) 满足 \(B_{2M}\le4B_M\)，否则迭代会违反线性上界。[Duminil-Copin–Panis，定理 1.3、1.8](https://arxiv.org/html/2404.05700v2) · [Aizenman–Duminil-Copin，格点梯度](https://arxiv.org/html/1912.07973v4#S5.SS5)

## 有固定相交概率的稀疏环带

在 \(\mathbb P^{0x,0z,\varnothing,\varnothing}\) 下，独立配对两份“源加真空”电流，令 \(C_1(0),C_2(0)\) 为各自的根分量。给定充分大的内半径 \(r\)，依次选整数 \(r\ll n\ll m\ll M\ll N\ll R\)。中间的 \(M\) 先满足 \(B_{M}\ge2B_m\) 且 \(B_{2M}\le4B_M\)，其余间隔的条件如下。最后要求对 \(|x|,|z|>2R\) 和位移 \(|v|\le N\) 的 (2) 误差均至多 \(1/2\)。

令 \(Z\) 为两分量在 \(Q_M\setminus Q_m\) 的共同顶点数。单次访问开关给 \(P(v\in C_1(0))=G(v)G(x-v)/G(x)\)。两次访问上界是两种访问顺序的三腿权重之和。故

\[
EZ\ge c(B_M-B_m),\qquad
EZ^2\le C(B_M-B_m)B_{2M}. \tag{3}
\]

后一式先对 \(v,w\) 求和，以 \(G(v-w)^2(G(v)^2+G(w)^2)\) 上盖。二阶矩给 \(P(Z>0)\ge c_0>0\)，与内半径和两个最终外源无关。[Aizenman–Duminil-Copin，命题 A.3](https://arxiv.org/html/1912.07973v4#A1)

为使该事件可从原环带内读出，对每一配对保留从原点指向外源的有序骨架。有四类坏事，分别是骨架第一次到 \(n\) 后退回 \(r\)，从骨架剥离的余图从 \(n\) 穿至 \(m\)，同一余图从 \(M\) 穿至 \(N\)，以及骨架第一次到 \(R\) 后退回 \(N\)。对于相应内外半径 \(s,t\)，各个概率至多

\[
C s^2 t^2 q(\lfloor t/2\rfloor)^2,\qquad t\ge 4s. \tag{4}
\]

余图用无源电流的平方二点上盖并在两层边界求和。有序骨架用 \(G(v)G(w-v)G(x-w)/G(x)\)，其中先访问的 \(v\) 在外层，返回点 \(w\) 在内层。这一剩余外源比只需控制 \(|w|\le N\)，由最后选择 \(R\) 时的 (2) 支付。因 \(tq(\lfloor t/2\rfloor)\to0\)，给定 \(s\) 以后可使 (4) 任意小。按所列顺序选 \(n,m,M,N,R\)，让两对电流共八项的失败概率小于 \(c_0/2\)。\(M\) 的 bubble 条件和这项递归相容，所选半径均为有限确定数。[骨架和剥离余图上界，CP10–CP12](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md)

在没有上述坏事时，每一对电流在 \(Q_R\setminus Q_{r-1}\) 中仅有一份从内至外的穿越分量，且其源分量进入中间环带的顶点属于这份穿越。理由是剥离骨架的分量不能穿过两个保护环，骨架在第一次到达 \(n\) 以前及第一次到达 \(R\) 以后也不能产生第二次完整穿越。这正是 CP12 之后的逐配置论证。因此“各有唯一局部穿越且两穿越相交”的环带事件有统一概率下界 \(c_0/2\)，并只依赖环带两端都在其中的边。

现在从任一可选内半径开始，按 Panis 三维临界多电流混合定理所需的误差和隔离距离，挑出无穷多上述环带。前 \(K\) 个环的任一子族被全部错过的概率至多 \(q_0^{|\text{子族}|}\)，\(0<q_0<1\)。其证明是取第 \(j\) 步的混合误差 \((1-q_0)q_0^{j-1}\)，然后沿子族的最大指标递推。原电流的局部源移除、分配交点的开关式、确定性环带计数分别如 CP16–CP24。由此当所有外源互距大于 \(4R_K\) 时，\(-U_4\) 至多为 \(C e^{-cK}\) 倍的树图。远处树图总和有限，因为红外给 \(G^4=O(r^{-4})\)。随 \(K\to\infty\)，每个 \(R_K\) 有限，得到 (1)。这里没有将同一原两电流的交点均分给两个独立增广簇。[Panis，定理 2.5，式 (2.8)](https://arxiv.org/html/2406.15243v2#S2) · [Aizenman–Duminil-Copin，引理 4.2、推论 A.2 与命题 A.3](https://arxiv.org/html/1912.07973v4) · [换源及计数，CP16–CP25](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md)

## 有界磁化率振幅上的实际高斯性

按题面取固定正测试的方差归一化 \(b_R^2\asymp(R^3\chi_R)^{-1}\)。对任一固定实光滑紧支撑 \(f\) 和 \(1\le L\le R\)，有

\[
\left|\kappa_4\!\left(b_R\sum_x f(x/R)\sigma_x\right)\right|
\le C_f\left[\left(\frac{L+1}{R}\right)^3
       +\varepsilon(L)\frac{\chi_R^2}{R^3}\right]. \tag{5}
\]

当某一对相距不超过 \(L\)，用不含该对的极小配对上界，包括重复自旋标签。未归一总费用至多 \(C R^3(L+1)^3\chi_R^2\)。对其余配置，把 (1) 的树图在四个端点上求和，得到 \(\sum_z(\sum_{x\in Q_{CR}}G(z-x))^4\)。固定倍数大盒内为 \(O(R^3\chi_R^4)\)。在其外面，每一条腿至多 \(C\chi_R/(R^2|z|_\infty)\)，由滑动红外和 MMS 得到。取四次方求尾和后仍为 \(O(R^3\chi_R^4)\)。乘回 \(b_R^4\) 即 (5)。[方差与易感率的原格比较](free-cylinder-variance.md)

故在任何 \(\sup_R\chi_R/R^{3/2}<\infty\) 的子列上，先送 \(R\to\infty\)，再送 \(L\to\infty\)，所有定测试的磁化四阶缺陷都趋零。Ising 的高阶 Wick 缺陷上界（亦可用修正的 Lee–Yang 界）使每个场律聚点均为高斯，并保证混合矩收敛。不同子列的协方差可以不同。式 (5) 没有给出 \(\varepsilon(L)\) 的速率，当 \(\chi_R/R^{3/2}\) 趋于无穷时不得单凭它消去归一化四阶缺陷。[原模型的有符号高阶输入](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md#corrected-all-order-step-and-full-convergence)
