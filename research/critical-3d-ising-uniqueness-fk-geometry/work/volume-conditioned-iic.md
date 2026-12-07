# 以完整簇体积为条件的临界局部环境

在原三维临界自由 FK 态中设 $S=|C(0)|$，$q(n)=\mathbb P(S>n)$。本文先假设 $q$ 在无穷远以 $-\alpha$ 正则变化，$0<\alpha<1$，并置 $r_n=(n/q(n))^{1/3}$。给定原配置，在 $C(0)$ 均匀有放回抽取格点 $U$。若
\[
 \lim_{A\to\infty}\limsup_{n\to\infty}
          \mathbb P(|U|_\infty>A r_n\mid S>n)=0,                             \tag{1}
\]
则给定 $S>n$ 的原点局部 FK 键律沿全部 $n$ 收敛到由远点连接构造的临界无穷簇律 $\nu$（IIC）。对每个固定有限键窗，收敛是全变差收敛。更强地，在条件事件 $S>n$ 上对完整簇的全部顶点读出该局部窗，其经验分布依条件概率趋于 $\nu$ 的窗边际。给定同一簇再均匀抽取任意固定数目的根，可同时得到独立的 IIC 局部环境，且与这些根在尺度 $r_n$ 上的相对位置渐近独立。这里的条件仅按根簇完整体积取舍。下述证明也适用于满足 (1) 的任一子列。

以 $\pi(R)=\mathbb P(0\leftrightarrow\partial[-R,R]^3)$ 和立方磁化率 $\chi_R$ 表示原尺度量。只要全尺度 $\pi(R)\le C\sqrt{\chi_R/R^3}$，(1) 即由上述体积尾条件推出。即使尚未掌握这个单臂上界，任一个局部经验频率未达到 IIC 都会迫使某列上出现下文 (5) 的幂次单臂振幅过剩。

## 一格中的局部环境误差

任取局部键测试 $|F|\le1$，写 $k_x=F(\tau_x\omega)-\nu(F)$。这里 $\tau_x$ 把 $x$ 平移到根。远点连接条件下两个固定端点窗趋于独立的 $\nu$，故有 $e_F(b)\downarrow0$ 使
\[
  |\mathbb E[k_xk_y\mid x\leftrightarrow y]|\le e_F(b)
                    \quad (|x-y|_\infty>b).
\]
此处只采用原 Ising 的双端点结论。它来自 [Panis 的定理 1.1、2.5 与命题 2.6](https://arxiv.org/html/2406.15243v2)，从有源流到 FK 需在不交端点窗独立洒边，具体推导见[原簇两端极限](boundary-token.md)。展开平方，对于边长 $L$ 的整数立方 $B$ 有
\[
 |B|^{-1}\mathbb E\sum_C\Big|\sum_{x\in C\cap B}k_x\Big|^2
       \le 4\chi_b+ e_F(b)\chi_{2L}.                                         \tag{2}
\]
这里没有对簇体积作条件化，因双端点输入是给定连接的原律。

以边长 $L$ 的格胞分割全空间，独立均匀随机平移格网相位，记格胞为 $B_i$。对完整根簇 $C=C(0)$ 置 $d_i=S^{-1}\sum_{x\in C\cap B_i} k_x$。质量输运给出
\[
 \mathbb E\left[\sum_i d_i^2\mid S>n\right]
 =\frac1{|B|q(n)}
    \mathbb E\sum_{C':|C'|>n}\frac1{|C'|}
              \Big|\sum_{x\in C'\cap B}k_x\Big|^2
 \le \frac{4\chi_b+e_F(b)\chi_{2L}}{nq(n)} .                                \tag{3}
\]
例如把一对顶点产生的有符号权 $k_xk_y$ 只在同胞、同簇且该簇体积超过 $n$ 时记在 $x$；除以 $S$ 后向整簇的均匀根再送一次。平移不变性使发出与收到的期望相等，平均随机相位给右侧固定格胞表达。也可先按两处测试的正负部分拆开。每个固定 $b$ 有 $nq(n)\to\infty$。对 $L=\lfloor t r_n\rfloor$、任意固定 $t>0$，[单根三阶矩估计](root-pair-scaling.md)给 $\chi_{2L}\le C_t n q(n)$。先送 $n\to\infty$ 再送 $b\to\infty$，故 (3) 左端趋零。这一格胞平方和结论不需 (1)。

## 随簇形状选取探针

在 $S>n$ 下，将每个顶点在尺度 $r_n$ 的位置赋权 $k_x/S$ 得有符号测度 $D_n$，位置以原点为中心。对一切有界为一、Lipschitz 常数至多一的空间测试 $g$，用边长 $t$ 的宏观格胞上的一个常数代替 $g$。逐胞近似在 $D_n$ 积分中的误差至多 $C t$。半径 $A$ 的盒交于至多 $K=C(1+A/t)^3$ 个格胞，这些胞上的绝对值和由 $\sqrt{K\sum_i d_i^2}$ 上盖。其余胞的全部总变差至多 $2S^{-1}\#\{x\in C:|x|_\infty>A r_n\}$。所以
\[
 \limsup_n\mathbb E[\|D_n\|_{\rm BL}^*\mid S>n]
 \le Ct+2\limsup_n\mathbb P(|U|_\infty>A r_n\mid S>n).
                                                                                \tag{4}
\]
随机格网只是证明中的辅助变量。送 $A\to\infty,t\downarrow0$，由 (1) 得到范数在条件均值中趋零。取 $g=1$ 得经验频率的结论。对同一有限键窗的全部柱事件，求有限和便得到全变差。

取定 $k$ 和有限键窗的模式 $E_1,\ldots,E_k$。给定原几何后独立均匀取 $U_1,\ldots,U_k$。对模与 Lipschitz 常数至多一的联合位置探针 $g$，可在其积分中把每一个指标 $\mathbf1_{E_j}(\tau_{U_j}\omega)$ 逐个换成常数 $\nu(E_j)$。每次固定其它点，误差至多该模式 (4) 中的范数；故在条件平均中总误差趋零。也可让 $g$ 随整簇选择或再乘任意模至多一的整簇观测，只须每份几何中的空间模和 Lipschitz 上界一致。这给出了局部环境与宏观位置的分离，即使宏观位置律本身没有全极限。无权抽点时，该分离也对有限窗模式的全部组合成立。原点自身的环境由重新选根得到：在根体积条件下，把原点移到该簇的一枚均匀顶点，重置整份配置的原点，所得律保持不变，由上述发收质量输运取单顶点测试即见。故原点与另 $k-1$ 个点的局部环境和相对位置亦用同一结论；位置探针可写成 $g((U_j-U_1)/r_n)$，其逐槽 Lipschitz 常数至多固定的 $k$ 倍。

## 条件失效对实际单臂的要求

置 $\gamma=(1+\alpha)/3$、$d=(1-\alpha)/\gamma$。实际上有一对与 $A$ 无关的常数 $c,C$，使对每个固定 $A\ge1$，
\[
 \limsup_n \frac{\chi_{\lceil A r_n\rceil}}{nq(n)}\le C A^d,\qquad
 \limsup_n \frac{\sqrt{\chi_{\lceil A r_n\rceil}/(A r_n)^3}}{q(n)}
            \le C A^{-\alpha/\gamma}.
\]
第一式在 $m=\lceil(2A)^{1/\gamma}n\rceil$ 应用 $\chi_{r_m}\le C m q(m)$，因 $r_m/r_n\to 2A$。第二式用 $r_n^3=n/q(n)$ 及 $(3-d)/2=\alpha/\gamma$。所以全尺度单臂上盖立即给 (1)，甚至右尾在迭代上限中至多 $C A^{-\alpha/\gamma}$。

反之，若对某个模式 (4) 左边沿 $n_j$ 的下极限为 $\delta>0$（例如条件根边际沿该列与 IIC 有固定差异），则取 $t$ 足够小，由 (3) 的实际格胞上界在整列取下极限，得每个 $A\ge1$ 上 $\liminf_j\mathbb P(|U|_\infty>A r_{n_j}\mid S>n_j)\ge c\delta$。因根簇须达相应边界，有
\[
 \liminf_j \frac{\pi(\lfloor A r_{n_j}\rfloor)}
                {\sqrt{\chi_{\lceil A r_{n_j}\rceil}/(A r_{n_j})^3}}
       \ge c'\delta A^{3\alpha/(1+\alpha)} .                                  \tag{5}
\]
因此按体积取大簇时若出现另一种微观局部律，必有一段段远尺度的自由单臂超出磁化率自然振幅。本结论固定了可由体积条件传递的局部 IIC 信息，尚须选择簇的宏观形状和各簇间的联合分布。
