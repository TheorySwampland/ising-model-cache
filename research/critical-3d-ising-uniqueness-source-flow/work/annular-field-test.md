# 从每个二幂环层直接检验任意非负外场

[无限外场的二分](magnetic-tail-equivalence.md)可在每个截止半径上定量化。给原三维临界格的任意逐站有限非负外场 $h$，令 $h_j=h1_{A_j}$、$e_j^2=\mathcal E(h_j)$，其中 $A_j=\{2^j\le|x|_\infty<2^{j+1}\}$。原点可单列一项或置零。则对每个有限或无限指标集 $I$，
$$
  \sum_{j\in I} e_j^2\ \le\
  \mathcal E\Big(\sum_{j\in I} h_j\Big)\ \le\ C\sum_{j\in I}e_j^2 . \tag{1}
$$
不要求各层权重近于常数。用 $I$ 中各层构造的统计量，在零场和任意至少覆盖这些层的非负场之间，两类判别错误均至多 $\exp[-c L_I]$，其中
$$
                      L_I=\sum_{j\in I}\min(1,e_j^2).                 \tag{2}
$$
以下有限半径实验只需 $I$ 有限；统计量由一份原自旋构形计算。尤其尾奇异性可以由所有连续环层上的一次确定求和识别，免去递归挑选稀疏子列。

## 任意壳内形状的磁质量

对支撑在 $Q_{2r}$ 的非负源 $v$，
$$
   \sum_x v_x\le C\sqrt{r^3/\chi_r}\,\sqrt{\mathcal E(v)} .          \tag{3}
$$
取 $W=\sum_{Q_{4r}}\sigma_y$。任意 $x\in Q_{2r}$ 有 $E_0[\sigma_x W]\ge\chi_r$，而 $\|W\|_2^2\le C r^3\chi_r$。对 $\sum v_x\sigma_x$ 与 $W$ 作 Cauchy–Schwarz 即证。记 $F_j=\sum h_{j,x}\sigma_x/e_j$，零能量层略去。若 $i+2\le j$、$r=2^i,\ R=2^j$，支撑距离至少 $R/2$。MMS 的点态上盖及固定倍径比较给 $G(y-x)\le C\chi_R/R^3$。对两枚磁源分别用 (3) 并用滑动比 $\chi_R/\chi_r\le C(R/r)^2$，得
$$
 0\le E_0 F_iF_j\le C(r/R)^{3/2}\sqrt{\chi_R/\chi_r}
                   \le C 2^{-(j-i)/2}.
$$
相邻层允许跨边界的站彼此紧贴，用 Cauchy–Schwarz 即可。交叉矩阵的绝对行和一致有界。乘回 $e_i e_j$ 求和给 (1)，下界系逐点正相关。单列的原点与外层也服从同一估计，可在 (3) 取 $r=1$。[实际磁化率的滑动比及归一](scale-averaged-fourth-response.md) · [原格点态上盖](plane-source-spectrum.md)

## 有限读数、熵与亲和度

记 $u_j=\min(1,e_j)$、$T_I=\sum_{j\in I}u_jF_j$。零场均值为零，若真实非负背景 $B\ge\sum_{j\in I}h_j$，则
$$
 E_B F_j\ \ge\ E_{u_j F_j}F_j
   =\frac{E_0[F_j\sinh(u_j F_j)]}{E_0\cosh(u_j F_j)}
   \ge u_j e^{-1/2}.
$$
这里用到铁磁场单调性、自旋反号以及单位方差正源的次高斯界。上一节绝对行和给 $\operatorname{Var}_0 T_I\le C L_I$，任意场及任意额外实剂量下方差仍至多 $C L_I$，因为 $T_I$ 的格权非负。因而两态下 $T_I$ 的中心化对数母函数至多 $Ct^2L_I/2$。在阈值 $e^{-1/2}L_I/2$ 用指数 Markov 不等式便得 (2) 的判别误差。若全格能量发散，则 $L_{[0,n]}\to\infty$；取首次越过 $k^2$ 的确定截止，$T_{[0,n]}/L_{[0,n]}$ 在零场趋零，在带场的下极限至少为 $e^{-1/2}$，有限站改动不影响此事件。

还有对单次原态实验的双侧精度。设 $P,Q$ 为零场与截断场 $\sum_{j\in I}h_j$ 的自旋律，可观察整格或只看这批壳。若所有 $e_j\le H$，则
$$
 -\log\int\sqrt{dP\,dQ}\ \asymp_H\
 D_{\rm KL}(P\Vert Q)\ \asymp_H\ D_{\rm KL}(Q\Vert P)\
 \asymp_H\sum_{j\in I}e_j^2 .                                      \tag{4}
$$
两态的似然比只依这些壳。双向熵之和由沿外场方向积分方差及 (1) 上界。对下界，把亲和度在判别阈值两侧拆开，各用 Cauchy–Schwarz 得至多 $2e^{-cL_I/2}$。小 $L_I$ 时写 $m=E_QT_I-E_PT_I$、$z=(E_QT_I+E_PT_I)/2$，则
$$
 m^2=\left|\int(T_I-z)(\sqrt{dQ}+\sqrt{dP})(\sqrt{dQ}-\sqrt{dP})\right|^2
 \le (4CL_I+2m^2)\,2\left(1-\int\sqrt{dP\,dQ}\right).
$$
两份方差均用同一上盖，常数放宽即可。由 $m\ge e^{-1/2}L_I$，得到 $1-\int\sqrt{dP\,dQ}\gtrsim\min(1,L_I)$。合并大、小 $L_I$ 估计，负对数亲和度至少 $c L_I$，此下界还允许任意大的 $e_j$。任一方向的相对熵均至少为负对数亲和度的两倍；当 $e_j\le H$，$L_I$ 与未截平方和一致可比，便得 (4)。

## 临界慢衰减场的误判速度

例如 $h_x\asymp(1+|x|_\infty)^{-9/4}/\sqrt{\log(2+|x|_\infty)}$。只观察半径 $R$ 内原自旋，两类误判率均至多 $C(\log R)^{-c}$。再多除 $\sqrt{\log\log(e^e+|x|_\infty)}$ 时，两类误判率仍至多 $C(\log\log R)^{-c}$。这两个界允许实际 $\chi_r$ 不具有幂渐近。

证明记 $H_j=2^{-3j/2}\chi_{2^j}$。折叠下界经算术几何均值得 $1\le C[H_j+\sum_{i\le j}2^{-(j-i)/2}H_i]$，而红外上界给 $H_i\le C2^{i/2}$。若 $3N\le j<4N$，$i<N$ 的总贡献至多 $C2^{N-j/2}$。对这些 $j$ 求和，得 $\sum_{N\le i<4N}H_i\ge c N$，所有充分大整数 $N$ 通用。若层权 $a_j\asymp2^{-9j/4}\sqrt{w_j}$、$w_j$ 非增，则 $e_j^2\asymp w_jH_j$，因而区间 $N\le j<4N$ 对 (2) 至少贡献 $c\min(1,Nw_{4N})$。先取 $w_j=1/(1+j)$，再取 $w_j=1/[(1+j)\log(2+j)]$，均沿互不相交的 $N=4^k$ 区间求和。截止 $J\asymp\log R$ 分别得到 $L\gtrsim\log J$ 和 $L\gtrsim\log\log J$，代回有限检验即得所称速度。[折叠下界及壳能量计算](magnetic-tail-equivalence.md)

这个读数给出非负原场在不同观察截止下可分辨性的量级。逐壳的不确定振幅仍直接由原格二点决定。
