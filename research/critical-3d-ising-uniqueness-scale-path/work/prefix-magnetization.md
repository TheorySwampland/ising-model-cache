# 原磁化率的增长指数与一份样本上的尺度最大值

沿用[原自旋构形上的尺度访问数](scale-integral-selection.md)的 $d$ 枚线性无关实 Schwartz 窗和真实读数 $Y_j$。令 $\chi_R$ 为临界零场立方磁化率，记
$$
 p_+=\limsup_{R\to\infty}\frac{\log\chi_R}{\log R},\qquad
 p_-=\liminf_{R\to\infty}\frac{\log\chi_R}{\log R}.
$$
在一个由 $N$ 枚二幂起点组成的前缀上，可以用绝对增长指数提升可访问的磁化半径。当 $p_+<2$ 时，取 $0<\eta<2-p_+$，则有固定 $a\in(0,1)$，对 $\lceil aN\rceil\le j\le N$ 的原磁化样本，[访问数公式 (1)](scale-integral-selection.md) 在整个
$$
                  |z|\le (\log N)^{(3-p_+-\eta)/6}                  \tag{1}
$$
上一致成立。即取 $\delta=N^{-\alpha}$、$0<\alpha<1/d$，各球实际被访问 $N^{1-\alpha d+o(1)}$ 次，与由各自原边缘计算的期望之差至多 $C\log N\sqrt{N\delta^d}$，几乎必然对所有晚 $N$ 同时成立。在实现 $p_-$ 的一列二幂终点指标 $N_i$ 上，亦可将 (1) 中的 $p_+$ 换为 $p_-$，此时取 $0<\eta<2-p_-$。只采用本单元[原四点反泡图与格点 Yukawa 上盖](bubble-coulomb-loss.md)所列仓内研究输入即有某个 $p_+<2$，因而给出严格大于 $1/6$ 的一个幂。单独的六次根及全部固定倍数的访问结论无需这项额外输入。

## 在一个前缀中平移同一长度的尺度区间

写 $J(s)=s^{-2}S(s^{-2})\asymp\chi_s/s^2$ 为[原轴谱量](recurrent-spectrum.md)，令 $D_i=\log_2[J(2^i)/J(2^{i+1})]\in[0,2]$。上端来自 $s^2J(s)$ 非减。由 $p_+$ 的定义，
$$
             \sum_{i=0}^{N-1}D_i\ge (2-p_+-o(1))N .
$$
取 $\ell=\lfloor\log_2(\log N/\log\log N)/3\rfloor$、$L=2^\ell$。从 $j=\ell$ 到 $N$ 平移长度 $\ell$ 的区间，$\sum_{i=j-\ell}^{j-1} D_i$ 的总和至少为 $\ell\sum_{i<N}D_i-O(\ell^2)$，因为只有前后各 $\ell$ 个步会少计。删去早于 $aN$ 的 $j$ 另损失至多 $2aN\ell$。取充分小的 $a=a(\eta)>0$，至少 $c_\eta N$ 个剩余 $j$ 有
$$
      \log_2[J(2^{j-\ell})/J(2^j)]\ge (2-p_+-\eta/2)\ell .          \tag{2}
$$
否则用总损失逐窗至多 $2\ell$ 就与平均下盖矛盾。用 $p_-$ 时只在 $\log_2\chi_{2^N}/N\to p_-$ 的子列作同一推导。

令 $R=2^j,r=2^{j-\ell}$。在每个满足 (2) 的真实尺度上，可供单尺度正负格胞共同推移的矢量磁化半径至少为常数乘
$$
 W_{j,\ell}=L^3 b_R/b_r
   \asymp L^{3/2}\sqrt{\chi_r/\chi_R}
   \asymp L^{1/2}\sqrt{J(r)/J(R)}
   \ge c L^{(3-p_+-\eta/2)/2}.
$$
由 $\ell$ 的选取，此量与 (1) 半径之比趋于无穷。[有符号窗的小胞与保留区](signed-window-crossover.md)于是给每个这些 $j$、(1) 内所有 $z$ 和 $C_g b_R\le\delta\le1$，
$$
         P(|Y_j-z|\le\delta)\ge c\delta^d e^{-C_g L^3}
                                   =\delta^d N^{-o(1)}.
$$
求和给期望的下界。上界和几乎必然误差逐字用[有序包络的标记乘积比较 (4)](scale-integral-selection.md)，区间 $[aN,N]$ 仍有 $O(N)$ 个指标且所有格步远小于所用的细网格。此证明只对一个前缀要求足够的平均磁化率损失，容许其中有大量平坦的子区间。

## 以每个尺度自身的推移幅度比较极值

还可保留实际的 $W_{j,\ell}$ 而无需先取任何全局增长指数。此处换用
$$
      \ell_N=\lfloor\log_2(\log N)/3\rfloor,\qquad L=2^{\ell_N},
      \qquad W_{j,N}=L^3 b_{2^j}/b_{2^{j-\ell_N}} .
$$
对于 $N\le j<2N$ 的任意给定确定性子集 $I_N$，只要 $|I_N|\ge c_0N$，几乎必然有
$$
                \liminf_{N\to\infty}\max_{j\in I_N}
                         |Y_j|/W_{j,N}>0.                              \tag{3}
$$
矢量还可以预先逐尺度指定单位方向 $e_{j,N}$。确有固定 $v>0$ 使充分晚时区间内出现 $|Y_j-vW_{j,N}e_{j,N}|\le1$。证明取 $L'=2^{-k}L$，$k$ 固定且充分大，令 $r'=2^j/L'$。由 $b_r^{-2}\asymp r^3\chi_r$ 和磁化率单调性，
$$
 (L')^3 b_{2^j}/b_{r'}\ge c 2^{-3k/2}W_{j,N},\qquad
                     W_{j,N}\ge c\sqrt L .
$$
取 $v$ 足够小。相同的小胞下界在各目标的半径 $1/2$ 球上给 $P\ge c\exp[-C_g(L')^3]\ge N^{-1/4}$，最后通过选择 $k$ 达到。从 $I_N$ 贪心取间隔 $A\log N$ 的指标，至少有 $c N/\log N$ 个。用[标记乘积比较](scale-integral-selection.md)和在半径 $1/2$ 内为一、半径一外为零的固定斜坡，其均无命中的概率至多 $\exp(-cN^{3/4}/\log N)+N^{-3}$，可对全部 $N$ 求和。目标向量及 $I_N$ 可以事先逐批改变。

上盖只需这些**内半径** $r=2^{j-\ell_N}$ 有界的均匀磁压 $K_r=r^3 P(b_r)\le K$，其中 $j\in I_N$、$N$ 充分大。此时
$$
              \limsup_{N\to\infty}\max_{j\in I_N}|Y_j|/W_{j,N}<\infty
                                     \quad\text{几乎必然}.             \tag{4}
$$
确实在任一分量上加外层归一场强 $t=b_r/b_{2^j}$，其对数矩母函数至多 $C_g (2^j)^3 P(b_r)\le C_{g,K} L^3$，由[格点站源压上盖](pressure-remainder.md)对絕对权使用同号比较。具体以凸性及 GHS 用 $P(b_r |g_a|)\le (|g_a|+|g_a|^2)P(b_r)$，对 Schwartz 格点值求和。于是对 $A>0$ 充分大，每个分量的两侧 $A W_{j,N}$ 上尾至多 $2\exp[-(A-C_{g,K})L^3]$。$L^3\ge(\log N)/8$，取并集及 Borel–Cantelli 即得 (4)，上界本身甚至不要求 $I_N$ 有正密度。两式用实际 $b$ 的比值保留每个尺度上的差异。

例如若 $\chi_R$ 正则变化、指数为 $p$，且 $K_r$ 在全部晚半径有界，则对于任何非零实 Schwartz 窗，
$$
 \lim_{N\to\infty}
     \frac{\log\max_{N\le j<2N}|X_{1/2^j}(g)|}{\log\log N}
                =\frac{3-p}{6}
                     \qquad\text{几乎必然}.                            \tag{5}
$$
该极限直接在同一原样本上取得。Potter 界给 $W_{j,N}=L^{(3-p)/2+o(1)}$ 在这些 $j$ 一致成立，(3)–(4) 即给公式。分别取正、负标量方向可把绝对值最大值换为正最大值或负最小值的绝对值。本模型的全尺度正则变化和这里使用的有界压条件仍待判定。
