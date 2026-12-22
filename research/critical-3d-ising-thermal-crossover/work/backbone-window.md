# 原生骨架的温度比较和短穿越

取最近邻三维 Ising，固定每点的物理边检查次序。记 $P_\beta^{az}$ 为一个零场 $a,z$ 有源流的有序骨架律，$\ell$ 为边数；轨迹允许重访点，每条边最多使用一次。以下比较适用于各有限自由子图和其耗尽极限。

## 降低逆温后的路径权

令 $H_q$ 为从环境图 $H$ 删去前缀 $q$ 查过的全部边，$Z_H(t)=\sum_{\partial A=\varnothing}t^{|A|}$。取 $t=\tanh\beta$，前缀因子为 $\rho_{\beta,H}(q)=t^{\ell(q)}Z_{H_q}(t)/Z_H(t)$。对于 $\beta_c/2\le\beta'<\beta\le\beta_c$，
$$
 \rho_{\beta,H}(q)\le
 (\tanh\beta/\tanh\beta')^{\ell(q)}\rho_{\beta',H}(q)
 \le e^{C(\beta-\beta')\ell(q)}\rho_{\beta',H}(q).                 \tag{1}
$$
证明只需检查 $Z_{H_q}/Z_H$ 随耦合增强而下降。对保留边，分子、分母的对数导数之差是两个环境中键二点函数之差，GKS 给出符号。对被删边，分母的对数导数是 $\langle\sigma_i\sigma_j\rangle_H-\tanh J_{ij}\ge0$，最后一步用单独一条边作比较。特别地，
$$
 P_\beta^{az}(\ell\le L)
 \le e^{C(\beta-\beta')L}\,G_{\beta'}(a,z)/G_\beta(a,z).            \tag{2}
$$

设 $A_{xy}(L)$ 表示整条骨架上某段从 $x$ 走到 $y$，使用至多 $L$ 条边。可指定 $x,y$ 为较晚一次到达的点。则
$$
 P_\beta^{az}(A_{xy}(L))
 \le 49 e^{C(\beta-\beta')L}
 \frac{G_\beta(a,x)G_{\beta'}(x,y)G_\beta(y,z)}{G_\beta(a,z)}.    \tag{3}
$$
为处理重复到达，考虑任一剩余图上所有从 $s$ 到 $t$ 的可行前缀，允许提前访过 $t$。在一个 $\{s,t\}$ 源流上，从 $s$ 照规定次序检查未查边、沿奇边走，在 $t$ 仍继续检查直到走不动。给定一个以 $t$ 结束的前缀，流重数满足该前缀各项奇偶要求的概率等于 $\rho(q)/G(s,t)$：其奇边的边界已抵消源，余图无源。一次探索以 $t$ 结束的前缀数至多 $1+\deg(t)\le7$。于是这批前缀权之和至多 $7G(s,t)$；$s=t$ 时取无源流并允许空前缀。将原轨迹在标记的两次到达处分三段，前缀因子在逐步删边的图上相乘。先将末段以 $G_\beta(y,z)$ 上界，中段用 (1) 和上述前缀计数，再对首段求和。GKS 允许将所有剩余图的二点函数放大到整图。故 (3) 同时控制首达和后续穿越。

## 无足够步数时的位移尾

以下取本单元的裸分支 $p_*=3/2$。写 $r=\lceil\xi_{\exp}(\beta)\rceil$。所用温度结论是 $\xi_{\exp}(\beta_c-s)=s^{-2/3+o(1)}$，以及 $\chi_\beta=r^{3/2+o(1)}$。前者亦可由 $\chi_{\beta_c-s}=s^{-1+o(1)}$ 与后者消去磁化率得到。[热微分与端点幂次，式 (2)、(3)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md)

固定 $0<\epsilon<1/2$。令 $L=R^{3/2-\epsilon}$，$\beta'=\beta-s$，$s=R^{-3/2+3\epsilon-d}$，其中 $d>0$ 充分小。指数质量界
$G_{\beta'}(x,y)\le C\exp(-c|x-y|_\infty/\xi_{\exp}(\beta'))$
来自轴向反射比较和二点函数超乘性。因 $\xi_{\exp}(\beta')\le\xi_{\exp}(\beta_c-s)$，
$$
 R/\xi_{\exp}(\beta')\ge R^{2\epsilon-2d/3+o(1)},\qquad
 sL=R^{2\epsilon-d}.                                               \tag{4}
$$
因此 (3) 中长度和中间传播子的总因子，在 $|x-y|_\infty\ge R$ 时至多 $\exp[-R^{2\epsilon-\eta}]$，对任意固定 $0<\eta<2\epsilon$ 和充分大的 $R$ 成立（先按 $\eta$ 选择 $d$）。对所有位移 $y-x$ 求和亦可，指数尾的求和只付多项式因子，或先留下一半指数衰减再求和。

令 $\mathcal A(R)$ 为**路径任意位置**出现这种长度至多 $L$、位移至少 $R$ 的子段。在次临界温度，(3) 对 $x,y$ 求和给出
$$
 P_\beta^{az}(\mathcal A(R))\le
 \frac{49\chi_\beta}{G_\beta(a,z)} e^{CsL}
               \sum_{|w|_\infty\ge R}G_{\beta'}(0,w).                \tag{5}
$$
对零场磁化率权端点 $P_{\beta,*}^a$，(5) 去掉分母仍成立：对 $z$ 求和时 $\sum_zG_\beta(y,z)=\chi_\beta$ 与端点归一化抵消。特别地，若固定 $\delta>0$ 且 $R\ge r^\delta$，则磁化率权骨架有
$$
 P_{\beta,*}^a(\mathcal A(R))\le\exp[-R^{2\epsilon-\eta}].          \tag{6}
$$
任一固定倍数以内的热尺度端点 $|a-z|_\infty\le C r$ 也满足 (6)。所需分母下界仅为 $-\log G_\beta(a,z)\le r^{o(1)}$。确实，Lebowitz 温度积分给 $G_c(v)-G_\beta(v)\le6\int_0^{\beta_c-\beta}B(s)\,ds\le r^{-3/2+o(1)}$，其中 $B(s)=1+\sum_xG_{\beta_c-s}(x)^2=s^{-o(1)}$。由 MMS 和端点幂次界 $G_c(v)=(1+|v|_\infty)^{-3/2+o(1)}$，故在 $|v|_\infty\le r^{1-\lambda}$ 的核心区 $G_\beta(v)/G_c(v)\to1$ 一致成立，对每个固定 $\lambda>0$ 都成立；此温度积分亦见 [length-comparison.md](length-comparison.md)。用 GKS 将距离 $Cr$ 分为 $O(r^\lambda)$ 个核心区位移，得到 $-\log G_\beta(a,z)\le C_\lambda r^\lambda\log r$。由于 $\lambda$ 可任取，(5) 中的分母可被 (4) 吸收。

精确临界时固定端点 $|a-z|_\infty=k\to\infty$，取 $R\ge k^\delta$，亦有 (6) 的同一上界。此时不能对整图直接使用 $\chi_c$。先在 $Q_M(a)$ 内对标记点求和，费用至多 $C M^6/G_c(a,z)$。若骨架走出该盒，则必须访过其边界；首次到点分解给出
$$
 P_c^{az}(V\not\subset Q_M(a))
 \le \sum_{x\in\partial Q_M(a)}G_c(a,x)G_c(x,z)/G_c(a,z)
 \le k^{3/2+o(1)} M^{-1+o(1)}\qquad(M\ge2k).
$$
在 (4) 中取稍强的误差余量，再取 $M=\lceil\exp(R^{2\epsilon-\eta/2})\rceil$，两项均被 (6) 的右端控制。这样，(6) 对发生在端点盒外的穿越也成立。在任一固定多项式尺度区间同时考察所有整数 $R$ 仅付多项式费用。对 $[R,2R]$ 的相邻壳层或相距 $R$ 的两块窗口，任何一次按时间顺序的穿越都满足这个步数下界。正场模型若满足 [magnetic-crossover.md](magnetic-crossover.md) 的磁化响应比例下界，则其单色虚源流的物理前缀继承相应磁化率权上界。

## 固定端点的总长度

在精确临界、$|a-z|_\infty=k$，有 $\ell=k^{3/2+o_P(1)}$，一致于端点方向。下尾已由 (2) 或 (6) 得到。上尾用首次到点分解
$$
 E_c^{az}|V\cap Q_{k^2}(a)|\le \sum_{x\in Q_{k^2}(a)}
                 G_c(a,x)G_c(x,z)/G_c(a,z)\le k^{3/2+o(1)}.
$$
在两端半径 $k/2$ 内各用另一条长腿与分母的比 $k^{o(1)}$；余下直至 $2k$ 的部分用两条长腿，之后逐倍壳层求和，各层至多 $k^{3/2+o(1)}$。走出 $Q_{k^2}$ 的概率至多 $k^{-1/2+o(1)}$。每点至多承载六条使用过的边，Markov 即得所述上尾。同一证明适用于次临界的固定端点 $k\to\infty,\ k\le r^{1-\lambda}$，其中 $\lambda>0$ 固定：分母与临界分母渐近相同，所有分子均有临界上界，而 (2) 在 $R=k$ 时有多项式分母。
在热尺度本身，用全图上的高阶矩可吸收较小的固定端点权。沿轨迹按顺序标记 $m$ 个不同的时刻。各段允许重复到达相同的点，每个前缀的总权如 (3) 的证明至多 $7G_\beta$。对所有标记位置依次求和，每段给至多 $7\chi_\beta$；最后的自由端点求和给 $\chi_\beta$，恰与端点抽样的归一化抵消。故
$$
 E_{\beta,*}^a {\ell+1\choose m}\le (7\chi_\beta)^m,\qquad
 E_{\beta,*}^a(1+1/(14\chi_\beta))^{\ell+1}\le2 .
$$
对端点 $z$ 条件化便有
$$
 P_\beta^{az}(\ell\ge L)\le
           \frac{2\chi_\beta}{G_\beta(a,z)}\exp(-cL/\chi_\beta).
$$
所以在全部 $k=|a-z|_\infty\to\infty,\ k\le Cr$ 上均有 $\log\ell/\log k\to3/2$ 依概率收敛。给定长尾容差 $\epsilon$，取 $\lambda>0$ 足够小使 $(3/2)/(1-\lambda)<3/2+\epsilon/2$。对于 $k>r^{1-\lambda}$，$L=k^{3/2+\epsilon}$ 与 $\chi_\beta=r^{3/2+o(1)}$ 的比至少是 $k^{\epsilon/2+o(1)}$，超过先前的对数端点费用 $r^{o(1)}$。短尾仍用 (6)。较小 $k$ 的情形已由核心区估计覆盖。
