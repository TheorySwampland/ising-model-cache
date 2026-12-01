# 稀疏重叠恢复所需的正负字符质量

在单个本征严格磁平方记录，令 $Y=h^{-1}\sum_z\pi_z\sigma_z^1\sigma_z^2$，$\sup_x\sum_z\pi_z G(z,x)^2\le C h^2$。下文的估计对任意确定的位置表、任意次数同时成立。沿该记录若原磁化为 Gaussian，[必要的有位置恢复](sparse-overlap-reconstruction.md)要求在 $nh^2\to0$ 的一列试验中恢复真 $Y$。下面给出这种恢复器在布尔群 Fourier 展开中的一项必要代价。

## 单层奇字保留的全部长腿

置 $t=\tanh(6\beta_c)<1$。对任一有限奇集合 $A$，$k=|A|$，任意 $z$，有

$$
 0\le G(z,A)=E[\sigma_z\prod_{a\in A}\sigma_a]
             \le t^{\lceil k/2\rceil-1}\sum_{a\in A}G(z,a).                \tag{1}
$$

若 $z\notin A$，从 $A$ 取较大的一个棋盘子格子集 $B$，令 $m=|B|\ge\lceil k/2\rceil$。给定 $B$ 外自旋后，$B$ 内独立，每个 $a\in B$ 的条件均值 $u_a$ 是邻居的递增函数且 $|u_a|\le t$。在 $a\in A\setminus B$ 上取 $u_a=\sigma_a$。令

$$
           V=\prod_{a\in A}u_a,\qquad U=t^{m-1}\sum_{a\in A}u_a .
$$

$U+V$、$U-V$ 都是保留原自旋的递增函数。确实，按一个坐标的递增改动逐因素作乘积差，所有其它因子中至少 $m-1$ 个绝对值至多 $t$，故 $|V'-V|\le U'-U$。原铁磁边际满足 FKG，$\sigma_z$ 递增，因此 $|\operatorname{Cov}(\sigma_z,V)|\le\operatorname{Cov}(\sigma_z,U)$。条件平均恰将左右分别识别为 (1) 的磁字及磁腿之和。若 $z\in A$，直接在偶集合 $A\setminus\{z\}$ 的较大棋盘子集作条件平均，得 $G(z,A)\le t^{(k-1)/2}$，而右侧的和包括 $G(z,z)=1$。若 $A$ 本在同一棋盘子格，(1) 的指数可提高至 $k-1$。

特别，若 $S$ 是最短格距为 $a$ 的位置表，对任何非空偶 $T\subset S$，在 (1) 取 $z\in T$、$A=T\setminus\{z\}$。用全格轴向二点上盖可得

$$
       \left|E\prod_{x\in T}\sigma_x\right|
          \le C\,|T|\,t^{\lceil(|T|-1)/2\rceil-1}q(\lfloor ca\rfloor).
                                                                            \tag{2}
$$

因此在[准均匀分隔网](separated-overlap-mask.md)上，单份原自旋位置表的每一个非平凡 Fourier 偏差同时趋零，奇字本已精确为零。这控制了所有单字符。许多小偏差仍能叠加在同一个物理符号分布上。

## 即使次数任意，正定有界核也只能读到 $O(h)$

固定真实位置表 $S$。重复位置可先合并。以 $q_A=\prod_{x\in A}q_x$ 记实际字符。其与目标的内积非负。$|A|$ 偶数时为零，奇数时两份独立及 (1) 给

$$
 v_A=E[Yq_A]=h^{-1}\sum_z\pi_zG(z,A)^2
            \le C h\,|A|^2 t^{2\lceil |A|/2\rceil-2}.                    \tag{3}
$$

这里只须对磁腿和作 Cauchy–Schwarz，再用本尺度的平方行和。右端对全部 $A$ 一致至多 $C_\beta h$。

将任一只用 $S$ 的实际报告写为 $F(b)=\sum_A c_A b_A$，系数使用布尔群上的均匀 Fourier 约定。若 $F(a b)$ 作为两份原位置表 $a,b$ 的核为正半定，有限交换群的字符对角化给所有 $c_A\ge0$。因为不同实际端字都有正概率，用原单份边际加权的该核为正半定与上述条件等价。若另有 $|F|\le1$，则 $\sum_A c_A=F(\mathbf1)\le1$。从而对任意次数及任意位置数，

$$
                         |E[Y F(q_S)]|\le C_\beta h.                       \tag{4}
$$

一般有界规则如果取得 $E[YF(q_S)]\ge c>0$，则其正的奇字符系数总和至少 $c/(C_\beta h)$。取规则的翻号奇部仍给同一配对且不增一致范数，故在这个奇部中，负系数的绝对质量也至少为 $c/(C_\beta h)-1$。还能在正系数和中保留 (3) 的 $k^2t^{2\lceil k/2\rceil-2}$ 次数权。对独立报告噪声、保真系数 $\eta$，对给真 $q$ 后的条件报告再用 (3)，正负系数分别乘 $\eta^{|A|}$，结论同样适用。对依全部位置取系数的规则可先逐位置证明再取平均，若配对只在位置平均后有正下界，则所需系数质量亦按位置平均计算。

另一方面，真目标本身是原单份构形的正 Gram 核

$$
             Y(\sigma,\tau)=h^{-1}\sum_z\pi_z\sigma_z\tau_z .
$$

这是正定有界预测器之所以成为一个可检验子类的依据。这个真核在两份构形相同处取 $1/h$，故有限方差不控制其对角。若以 $B(q_S)$ 近似真核，其加权积分算子的负谱 Hilbert–Schmidt 范数至多为近似的真实均方误差平方根，因为到正锥的 Hilbert–Schmidt 距离由负谱给出。尽管如此，(4) 说明将近似核直接改为有界、仍只依两行乘积且正定的核会丢失该正相关。现在尚需控制允许同时具有大量正负字符系数、并借各自真实边际归一的预测器。[两表的全部次数相对算子](separated-overlap-mask.md#全部次数的相对字符矩阵)

## 任何有界完整解码器的上端次数

采用分隔采样，给位置 $x_i$ 配上互不邻接的原格小盒，半宽 $s\to\infty$，总体积 $o(R^3)$。以 $Y_{\rm out}$ 记从 $Y$ 删去这些盒后的真目标，$\|Y-Y_{\rm out}\|_2=o(1)$。记 $\varepsilon_s=m^+(s)\to0$。对所有奇 $A\subset S$、$k=|A|$，同时有

$$
             0\le E[Y_{\rm out}q_A]\le C h k^2\varepsilon_s^{2(k-1)} .
                                                                            \tag{5}
$$

确实，对 $z$ 在盒外的一份原磁长腿，先给所有盒外原自旋。$A$ 的各盒中心独立，各自的条件均值 $m_i$ 关于盒外自旋递增且绝对值至多 $\varepsilon_s$。故 $\varepsilon_s^{k-1}\sum_{i\in A}m_i\pm\prod_{i\in A}m_i$ 都递增。与 $\sigma_z$ 配对后 FKG 给 $G(z,A)\le \varepsilon_s^{k-1}\sum_{i\in A}G(z,x_i)$。对两份相乘、用平方行和沿盒外的 $z$ 求和即得 (5)。

对任意 $|F|\le1$，它在均匀布尔群的全部 Fourier 系数有 $\sum_A c_A^2\le1$。以 $F_{\ge d}$ 为只留 $|A|\ge d$ 的部分，在**实际磁配对**中有

$$
 |E[Y_{\rm out}F_{\ge d}(q_S)]|
       \le C h\left(\sum_{k\ge d}\binom nk k^4\varepsilon_s^{4(k-1)}
                                                              \right)^{1/2}.
                                                                            \tag{6}
$$

取 $d_R=\lceil C_0[n\varepsilon_s^4+\log(n+1)]\rceil$，$C_0$ 为充分大的固定常数，则 (6) 一致趋零。因为二项式乘幂等于 $(n/k)\binom{n-1}{k-1}\varepsilon_s^{4(k-1)}$，对 $k\ge d_R$ 至多为 $(n/k)4^{1-k}$，对数项还能支付总和外面的 $n$。当 $n\to\infty$ 时 $d_R=o(n)$。因此完整有界解码器与真 $Y$ 的配对等于它的低于 $d_R$ 次部分与 $Y_{\rm out}$ 的配对至 $o(1)$。式 (6) 量的是有符号磁配对，未使用低次截断在实际非均匀报告律下有一致二矩。已有从下端排去一段发散次数的结论需要这个二矩预算，两种截断不可直接拼接。[已有低次正交投影界](sparse-overlap-degree.md)

若要直接逼近条件响应，可按真实的外环境强度截断。给盒外两份原场后，记各报告的偏置为 $u_i=m_i^1m_i^2$，$H=\sum_i u_i^2$。于是

$$
 E[F\mid\mathcal E]=\sum_A c_A\prod_{i\in A}u_i,\qquad
 \left\|E[F\mid\mathcal E]-\mathbf1_{H\le K}
          \sum_{|A|<d}c_A\prod_{i\in A}u_i\right\|_2
   \le \sqrt{\Pr(H>K)}+
                    \left(\sum_{k\ge d}K^k/k!\right)^{1/2}.                \tag{7}
$$

在 $H\le K$ 上用 Cauchy–Schwarz 和非负数 $u_i^2$ 的初等对称多项式上盖 $H^k/k!$。在例外上通过 $|E[F\mid\mathcal E]|\le1$ 支付。取 $K\gg1+nq_{\rm ax}(cs)^2$、$d\ge4eK$ 即有统一均方近似。此处的低次式是在真实物理边界偏置上计算，暂不是一份无条件低次有界观测。[六面反射与真实偏置尾](scrambled-overlap-readout.md)
