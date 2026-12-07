# 温差估计中早期泡图的贡献

令 $R_j=2^j$，$H_j=\chi_{R_j}$、$B_j=\sum_{|x|_\infty\le R_j}G_c(x)^2$，$t_j$ 由 $\chi(\beta_c-t_j)=aH_j$ 给定，$a$ 固定如[热估计](thermal-bubble.md)。下列估计局限于 $m\le j\le n$，其右边只需两个端点的临界测量。对所有充分大的 $m\le n$，
\[
 \sum_{j=m}^n\left[D_j+\min\{1,(t_jH_j)^{-2}\}\right]
 \le C\left[1+
  \log\!\left(C_0\frac{H_m/4^m}{H_{n+1}/4^{n+1}}\right)
  +\log\!\left(C_0\frac{B_m/2^m}{B_{n+1}/2^{n+1}}\right)\right].\tag{1}
\]
其中 $D_j=D_{R_j}$。也可在左边同时加入[磁谱区间估计 (9)](spectral-thermal-budget.md)中的原格距特征函数或任一固定阶矩相对 Coulomb 场的误差，各自在固定紧支、有统一光滑范数界的测试族和所有壳内相位上取上确界。常数于是还依赖该测试族及阶数。

证明使用一个只含临界二点函数的计数。由 $G_c(x)\le C H_j/(R_j^2|x|_\infty)$（$|x|_\infty\ge R_j$），对所有 $k>j$ 有
\[
 \frac{B_k}{R_k}\le\frac{B_j}{R_k}+C\frac{H_j^2}{R_j^4}.\tag{2}
\]
置 $h_j=B_j/R_j$、$w_j=\sup_{k\ge j}h_k$，$b_j=R_j^3B_j/H_j^2$。由 Cauchy–Schwarz，$b_j\ge c$，故 $h_j\le w_j\le C'h_j$ 且 $w_j$ 不增。当 $b_j\ge 4C$ 时，(2) 给每个 $k>j$ 以 $h_k\le h_j/2+h_j/4$；因此 $w_j=h_j$、$w_{j+1}\le 3w_j/4$。于是
\[
 \#\{m\le j\le n:b_j\ge4C\}\le
 \frac{\log(w_m/w_{n+1})}{\log(4/3)}
 \le C_1\log\!\left(C_2\frac{B_m/R_m}{B_{n+1}/R_{n+1}}\right). \tag{3}
\]
泡图相对 $H_j^2/R_j^3$ 过大时，意味着以前的小半径对当前平方和贡献很重。每次出现这种情况，未来所有 $B_k/R_k$ 的上界都会下降一个固定比例。这一步没有对 $H_i$ 的先前增长作纪录假设。

在其余尺度，原自由盒的[方差热导数下界 (3)](thermal-bubble.md)给出 $(t_jH_j)^{-2}\le C b_jD_j\le C'D_j$，因为固定倍数泡图与 $B_j$ 可比。在 (3) 计数的尺度直接用截断后一的上界。由此热部分至多 $C\sum D_j$ 加上 (3) 的费用。最后用[未加补项的磁振幅与原四阶区间界 (9)](spectral-thermal-budget.md)即得 (1)。该磁振幅界与 (2) 还保证 $C_0$ 可选成两个对数都非负。整个推导允许 $m$ 随 $n$ 增长。

例如考虑长度趋于无穷的任意移动区间。若其首尾的 $H_j/R_j^2$ 和 $B_j/R_j$ 都只损失 $\exp(o(n-m+1))$ 的因子，则在这些区间的密度一意义下，$t_jH_j\to\infty$，且场的上述局部观测接近 Coulomb 场。前缀结果只用磁化率的端点；在移动区间，(1) 明确标出删去前缀信息后要考查的另一个二点平方和。
