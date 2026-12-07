# 原 FK 簇质量的不可求和指数

令 $S=1/a$，$u_C=b(1/S)\sum_{x\in C}\psi(x/S)$，按非增次序写成 $u_{(1)},u_{(2)},\ldots$，不足处补零。记 $Q=\sum_Cu_C^2$，$\mathbb EQ=1$。对任意实尺度子列，可再取子列使 $Q$ 与所有排序坐标联合依分布收敛；用相同符号表示其极限。由有限部分和有 $\sum_i u_{(i)}^2\le Q$。定义平方质量的剩余量
$$
 Q_{\rm dust}=Q-\sum_{i\ge1}u_{(i)}^2,\qquad
 A_J=\sum_{i\le J}u_{(i)},\quad Z_J=Q-\sum_{i\le J}u_{(i)}^2 .
$$
在每一个这样的极限中，几乎处处要么 $Q_{\rm dust}>0$，要么
$$
 \lim_{J\to\infty} A_J=\infty,\qquad
 \liminf_{J\to\infty} Z_J A_J^4>0,\qquad
 \sum_{i\ge1}u_{(i)}^{6/5}=\infty.
 \tag{1}
$$
因此任意有限个完整簇都不能承担全部平方质量。原格点的单点凸性本身给出逐配置发散；(1) 进一步控制了坐标极限中实际保留下来的簇。这里的 dust 只指在质量排序中逃向零的平方质量，包括其可能的非局域协方差。

## 方块中的二阶与四阶质量

在 $\psi>0$ 且远离支撑边界的一固定宏观开盒里排入 $N\asymp t^{-3}$ 个互不相交的格立方块，边长 $r=\lfloor tS\rfloor$，$t$ 足够小且 $r\ge2$。取开盒闭包上 $\psi\ge c>0$。特别对相邻尺度 $R,S=kR$，可使此盒在旧窗支撑之外。记
$$
 a_{CB}=b(1/S)\sum_{x\in C\cap B}\psi(x/S),\quad
 v=b(1/S)^2r^3\chi_r,\quad q_B=\sum_C a_{CB}^2,\quad p_B=\sum_C a_{CB}^4 .
$$
每个 $C$ 是原全空间簇，允许从远处进入方块、绕出盒子再连通；不要求簇中心位于观察区域。逐簇 $\sum_Ba_{CB}\le u_C$。盒磁化率比较给 $\mathbb E q_B\asymp v$ 一致于位置。正的同簇四点项包含在完整自旋四阶矩中，Wick 界给 $\mathbb E p_B\le C v^2$。此外 $Nv\asymp\chi_r/\chi_S$、$1/(N^2v)\le Ct$，后者用滑动红外 $\chi_S/\chi_r\le C(S/r)^2$。

以 $q_B/v$ 和 $p_B/v^2$ 为无量纲观测。存在固定 $\alpha>0$ 使
$$
 \mathbb P\left\{\sum_B q_B<cNv\ \text{或}\ \sum_B p_B>CNv^2\right\}
 \le C t^\alpha.
 \tag{2}
$$
说明空间协方差的输入。把每个块的非负格点权再除 $\sqrt v$，各自的窗方差处在固定正有限区间。对间距 $d$（取块中心最大范数距离）的两块，它们的交叉协方差 $K_{BB'}\le C\min(1,r/d)$。在 $d\gg r$ 时对每对格点使用 $G(x-y)\le C\chi_r/(r^2d)$ 并求和；小 $d$ 时用 Cauchy–Schwarz。这里的概率估计只需[两窗删簇公式 (1)、测试比较 (3)–(4)](fk-response-law.md)，这些公式的证明对任意两个非负点权成立；空间位置及窗内点权的光滑性均未用于其代数步骤。方差不恰为一时先各自标准化，常数可吸收有界的比例。

具体地，两个 $q_B/v$ 的协方差绝对值至多 $C K_{BB'}$。对四阶量，记一个归一化块簇质量为 $s=a_{CB}/\sqrt v$，将 $\sum s^4$ 换成 $\sum s^2\min(s^2,M)$，$M\ge1$。早窗标记 $\min(s^2,M)$ 有界，晚窗标记作为 $\log s$ 的函数有 Lipschitz 常数 $2M$；所以截断观测的协方差绝对值至多 $CM^2K_{BB'}$。截断差至多 $(q_B/v)^2\mathbf1_{\{q_B/v>M\}}$；条件 Jensen 和 Wick 给 $q_B/v$ 全阶一致矩，故其 $L^2$ 误差至多 $C M^{-2}$（或任意固定反幂）。两原观测的 $L^2$ 范数有界，取 $M=\max(1,(d/r)^{1/4})$ 得协方差绝对值至多 $C\min(1,(r/d)^{1/2})$。三维网格的壳层求和使两个归一化空间平均的方差分别至多 $Ct$、$Ct^{1/2}$。利用均值界和 Chebyshev 即得 (2)，可取 $\alpha=1/2$。

## 同一个好事件约束所有排序尾部

对任意选出的至多 $J$ 个完整簇集合 $\mathcal I$，其格点位置或选择规则不受限制。用 Hölder 并先求和得
$$
 \sum_{C\in\mathcal I,B}a_{CB}^2
 \le\left(\sum_{C,B}a_{CB}^4\right)^{1/3}
      \left(\sum_{C\in\mathcal I,B}a_{CB}\right)^{2/3}
 \le\left(\sum_B p_B\right)^{1/3} A_J^{2/3}.
$$
因而在 (2) 的好事件上，所选部分占块内总平方质量的比例至多
$C(A_J^2/(N^2v))^{1/3}\le C(A_J^2t)^{1/3}$。其余簇的全窗平方质量至少为其余簇在这些不交块内的平方质量和。取 $\mathcal I$ 为前 $J$ 个，便得到同时对所有 $J$ 成立的蕴含式
$$
 A_J^2<c_0/t\quad\Longrightarrow\quad Z_J\ge c_1Nv\ge c_2t^2 .
 \tag{3}
$$
这里利用 $\chi_r/\chi_S\ge c(r/S)^2$；只要 $tS\ge 2$，取整不影响常数。作为有限尺度推论，对原全窗任意 $J$ 个几何选簇（即使随后揭示这些簇的颜色），余下颜色在全窗及上述外侧帽中贡献的平均条件方差至少 $c/(1+J)^2$，当 $S\ge C(1+J)$。确实取 $t=c/(1+J)$，$\mathbb P(Q>M)\le1/M$，在 $Q\le M$ 上 $A_J^2\le JM$；固定大 $M$ 再固定小 $c$，使 (3) 及 (2) 同时有统一正概率。只在帽内读取时使用同一好事件上的未选块平方质量。所选簇可来自不同的较早观察尺度。

对联合记录的任一极限，固定充分小 $t$，坏事“存在 $J\ge1$ 使 $A_J^2<c_0/t$ 而 $Z_J<c_2t^2$”是坐标收敛拓扑的开集（可数个有限坐标开集的并）。由 (2)–(3) 和 Portmanteau，其概率至多 $Ct^{1/2}$。在 $t=2^{-m}$ 上用 Borel–Cantelli，几乎处处 (3) 最终对全部这些 $t$ 与全部 $J$ 同时有效。若 $Q_{\rm dust}=0$ 但 $A_J$ 有界，固定一个充分小的好 $t$ 再令 $J\to\infty$，即与 $Z_J\downarrow0$ 矛盾。因此 $A_J\to\infty$；为每个充分大的 $J$ 选 $t\asymp c_0/A_J^2$ 且严格小于此比的二次幂，得 $Z_JA_J^4\ge c'>0$。

若排序序列在 $\ell^p$、$p=6/5$，则 $A_J=o(J^{1-1/p})$：先抽出有限段，再对尾部使用 Hölder。由单调排序和尾部 $\ell^p$ 范数趋零有 $u_{(J)}=o(J^{-1/p})$，继而 $Z_J=\sum_{i>J}u_{(i)}^2=o(J^{1-2/p})$。这与 (1) 的乘积界矛盾。

## 有尺度指数时

若额外有 $0<d\le2$，并且对所考察的切线序列 $S\to\infty$，每个固定二次幂比例 $t\downarrow0$ 上 $\chi_{\lfloor tS\rfloor}/\chi_S$ 的极限上下界均与 $t^d$ 可比，比较常数对 $t$ 一致，则 (3) 可将前提替为 $A_J^2<c_0 t^{-(3-d)}$，结论替为 $Z_J\ge c_1t^d$。每个固定 $t$ 均先对原格距取极限；此条件也可直接用盒方差的同比率表述。在零尘分支上，
$$
 \liminf_{J\to\infty} Z_J A_J^{2d/(3-d)}>0,\qquad
 (u_{(i)})\notin \ell^{\,6/(3+d)}.
$$
证明仍取 $t\asymp A_J^{-2/(3-d)}$，其余沿用上文。此项需要真实尺度比信息，单有对数增长指数不给出所需的一致可比性。(1) 的 $\ell^{6/5}$ 门槛无需该附加条件，也不判定原场的极限唯一性或 Gaussian 分支。

## 原格点的端点量

对每个配置及 $p\ge1$，正权的凸性直接给
$$
 \sum_C u_C^p\ \ge\ b(1/S)^p\sum_x\psi(x/S)^p
 \ \asymp\ S^{3-3p/2}\chi_S^{-p/2}.
$$
取 $p=6/5$，右端为 $c(S^2/\chi_S)^{3/5}$。代入临界磁化率的对数改进 $\chi_S\le CS^2/(\log S)^\eta$，得到逐配置的 $c(\log S)^{3\eta/5}$。逐点下界涉及全部格点质量，单独使用它无法传给排序坐标极限。

(2)–(3) 还给端点质量的一条原格点概率界。对每个 $\varepsilon>0$，存在 $c_\varepsilon>0$ 使大 $S$ 上
$$
 \mathbb P\left(\sum_C u_C^{6/5}\ge c_\varepsilon\log S\right)\ge 1-\varepsilon .
 \tag{4}
$$
固定 $M,m_0$ 使 $1/M+C2^{-m_0/2}<\varepsilon$，并使 $2^{-m_0}$ 落在 (2) 的适用区。由 Markov 和 (2) 求和，以所需概率有 $Q\le M$，且 (3) 同时对所有 $m\ge m_0$、$2^{-m}S\ge2$ 有效。对任何 $J\le S^{1/2}$ 有 $A_J^2\le MJ$。选择一个二次幂 $t\asymp\min(2^{-m_0},c_0/(1+A_J)^2)$，使 $t\le2^{-m_0}$ 且 $t<c_0/(1+A_J)^2$。大 $S$ 时 $tS\ge2$，故 (3) 给出 $Z_J(1+A_J)^4\ge c_{m_0}>0$，一致于这些秩。

为把尾乘积累加，固定 $p=6/5$、$\gamma=1/12$，写
$$
 B_\ell=\sum_{2^\ell\le j<2^{\ell+1}}u_{(j)}^p,\qquad
 D_k=2^{-\gamma k}+\sum_{\ell\ge0}2^{-\gamma|k-\ell|}B_\ell .
$$
对 $k\ge1$，先在每一秩块用 Hölder，再对几何权求和，得
$$
 2^{-k/6}(1+A_{2^k})
 \le 2^{-k/6}+\sum_{\ell\le k}2^{-(k-\ell)/6}B_\ell^{1/p}
 \le C D_k^{1/p}.
$$
此外 $u_{(2^\ell)}^p\le 2^{-(\ell-1)} B_{\ell-1}$，故
$$
 2^{2k/3} Z_{2^k}
 \le C\sum_{\ell\ge k}2^{-2(\ell-k)/3}B_{\ell-1}^{2/p}
 \le C D_k^{2/p}.
$$
最后一步用 $\gamma (2/p)<2/3$ 及非负数的 $\sum z_\ell^{2/p}\le(\sum z_\ell)^{2/p}$。把两式代回尾乘积，下界迫使 $D_k\ge c'_{m_0}$，直到 $2^k\le S^{1/2}$。而 $\sum_{k\ge1}D_k\le C(1+\sum_\ell B_\ell)$，于是得到 (4)；固定 $\varepsilon=1/2$ 也有 $\mathbb E\sum_Cu_C^{6/5}\ge c\log S$。此估计使用原格点 $Z_J=\sum_{j>J}u_{(j)}^2$。
