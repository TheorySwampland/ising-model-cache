# 无限非负外场与临界零场的尾事件

设 $\mu_0$ 为三维最近邻铁磁 Ising 原格在 $\beta_c$ 的零场态，$G(x-y)=E_0\sigma_x\sigma_y$。给每个站点一个有限的无量纲数 $h_x\ge0$，记 $\mu_h$ 为加入这些外场后的 Gibbs 态。取立方 $Q_R=[-R,R]^3\cap\mathbb Z^3$，定义
$$
 \mathcal E(h)=\sum_{x,y}h_xG(x-y)h_y .
$$
则 $\mu_h$ 唯一，且有以下二分。能量有限时 $\mu_h$ 与 $\mu_0$ 等价；能量无限时存在一个尾事件，在 $\mu_0$ 下概率一，在 $\mu_h$ 下概率零。外场可稀疏支撑，也可同时激活无限多个尺度。所有二点均来自实际零场。

## 一般场形

Ding–Song–Sun 的边界影响比较给任意实外场、任意盒中单站的正负边界磁化差以零场同盒差为上界。零场临界磁化为零，故两种极端边界在每个固定站有共同极限，单调耦合给出唯一 Gibbs 态。将外场截为有限支撑再取极限也得到该态，因每个固定盒的 DLR 条件核最终相同。对任何有限非负权 $v$ 和任何背景实外场 $B$，逐点带场协方差介于零与 $G$ 之间。于是 $X=\sum v_x\sigma_x$ 满足
$$
 \log E_B e^{t(X-E_B X)}\le t^2\mathcal E(v)/2 \qquad(t\in\mathbb R).
 \tag{1}
$$
沿 $B+tv$ 用二阶导数上界积分即得。该比较可先在自由有限体使用，再耗尽。[Ding–Song–Sun，主定理及推论](https://arxiv.org/abs/2107.09243) · [Aizenman–Duminil-Copin–Sidoravicius，临界磁化连续性](https://arxiv.org/abs/1311.1937)

令 $H_n=\sum_{Q_n}h_x\sigma_x$。当 $\mathcal E(h)<\infty$，零场 $L^2$ 尾范数趋零；写 $H$ 为极限。(1) 给出各实次指数矩的一致可积性，有限支撑 Gibbs 倾斜遂在总变差下收敛到
$$
            d\mu_h/d\mu_0=e^H/E_0e^H .
 \tag{2}
$$
密度严格为正，在 $\mu_0$ 下的任意正、负有限次矩均存在。若 $h^{(n)}=h1_{Q_n}$，截断前后两个方向的相对熵之和至多 $\mathcal E(h-h^{(n)})$。先在截到 $Q_m$ 的两态上沿被删的尾场积分一次带场方差，再令 $m\to\infty$ 并用相对熵下半连续性。

若 $\mathcal E(h)=\infty$，每个盒外的能量仍然无限。否则有限内场和有限能量尾场的各截断在零场 $L^2$ 中由三角不等式一致有界。可递归选择支撑在互不相交的外移有限环层中的 $0\le v_i\le h$，使
$$
 Y_i=\sum_x v_{i,x}\sigma_x,\quad E_0Y_i^2=1,\quad
 0\le E_0Y_iY_j\le 2^{-i-j}\quad(1\le i<j).
 \tag{3}
$$
具体地，零场唯一性给出尾平凡性；反向鞅使每个已选 $Y_i$ 对 $Q_s$ 外自旋的条件期望在 $L^2$ 中趋零。为下一个 $j$ 把 $s$ 取到同时满足所需精度，并越过所有已选支撑。外面总有一个有限截断的能量至少为一；乘以其标准差的倒数即得 $v_j$。与先前条件期望作内积即证 (3)。

逐站增加外场及 FKG 给
$$
 E_hY_i\ge E_{v_i}Y_i
 =\frac{E_0[Y_i\sinh Y_i]}{E_0\cosh Y_i}\ge e^{-1/2}.
$$
分子至少为 $E_0Y_i^2=1$，分母由 (1) 控制。写 $T_n=\sum_{i\le n}Y_i$，由 (3) 其零场方差至多 $n+1$。在零场与给定正场均可用 (1) 于 $T_n$。指数尾可求和，故 $T_n/n$ 在零场几乎处处趋零，在 $\mu_h$ 下几乎处处下极限至少为 $e^{-1/2}$。事件 $\{T_n/n\to0\}$ 对任一有限盒的自旋修改不变，是所需尾事件。仅取前 $n$ 个有限环层的自旋就可用阈值 $ne^{-1/2}/2$ 检验，两类错误均至多 $\exp[-c n]$，该界对所有逐点覆盖这 $n$ 个探针的非负背景一致。

## 逐层强度与临界慢变修正

令 $A_j=Q_{2^{j+1}-1}\setminus Q_{2^j-1}$，$j\ge0$。记 $\chi_r=\sum_{Q_r}G$。若 $h_x=a_j\ge0$ 在 $A_j$ 上为常数，先把原点的外场设为零，则
$$
       \mathcal E(h)\asymp \sum_{j\ge0}2^{3j}\chi_{2^j}\,a_j^2 .
 \tag{4}
$$
同样的收敛判据适用于每层在固定倍数内可比于 $a_j$ 的非负外场和任意有限中心扰动。令 $S_j=\sum_{A_j}\sigma_x$。内含边长与 $2^j$ 成比例的立方及逐站上盖给 $\|S_j\|_2^2\asymp 2^{3j}\chi_{2^j}$。对 $r=2^i\le R=2^j$，交叉行和至多 $C r^3\chi_{4R}$。用滑动比 $\chi_R/\chi_r\le C(R/r)^2$，归一交叉项至多 $C(r/R)^{1/2}$。其卷积在 $\ell^2$ 有界；对角下界由正相关直接给出。[原格行和与滑动比](scale-averaged-fourth-response.md)

写 $P=\limsup_{j\to\infty}\log\chi_{2^j}/(j\log2)$。纯幂外场 $h_x\asymp(1+|x|_\infty)^{-s}$ 在 $s>(3+P)/2$ 等价，在 $s<(3+P)/2$ 奇异。等号处的准确判据是 $\sum_j2^{-Pj}\chi_{2^j}<\infty$ 与否。还可逐尺度改变外场。若 $a_j=t_j2^{-(3+p)j/2}$，$0\le t_j\le1$，则对所有这样的调制，等价的判据都是 $\sum t_j^2<\infty$，当且仅当 $\chi_r\asymp r^p$。确实，$H_j=2^{-pj}\chi_{2^j}$ 若无上界，取子列 $H_{j_k}\ge2^k$ 并置 $t_{j_k}^2=1/H_{j_k}$；若无正下界，则取 $H_{j_k}\le2^{-k}$ 并置 $t_{j_k}=1$。其余层为零。反向及从二幂到全半径由固定倍率比较得到。

在 $s=9/4$ 的边缘还有无条件结论。若 $a_j=2^{-9j/4}\ell_j$、$w_j=\ell_j^2$ 非增且 $\sum_jw_j=\infty$，则原带场态与零场尾奇异。例如 $h_x\asymp(1+|x|_\infty)^{-9/4}/\sqrt{\log(2+|x|_\infty)}$ 仍可区分。为证，写 $q(n)=G(ne_1)$，$B_j=2^{3j/2}q(2^j)$。三维临界折叠下界和轴向单调给
$$
 1\le C B_j\sum_{i=0}^j 2^{-(j-i)/2} B_i,\qquad
 B_j\le C2^{-3j/2}\chi_{2^j}\quad(j\ \text{充分大}).
 \tag{5}
$$
首式由 $1\lesssim q(n)[\chi_{4n}+n\sum_{k\le4n}(k+2)q(k)]$ 得到。以轴二点上盖逐壳求和控制第一项，将和从 $4n$ 收回 $n$ 只付固定倍数，再作二幂分组。次式用 $Q_{2^j/4}$ 内二点的轴下盖。由算术几何均值，(5) 右端两因子之和有正下界。乘 $w_j$ 并至 $N$ 求和，交换次序时 $w_j\le w_i$，得 $\sum_{j\le N}w_j2^{-3j/2}\chi_{2^j}\ge c\sum_{j\le N}w_j-O(w_0)$。由 (4) 完成证明。另一端，由红外上界 $\chi_r\le Cr^2$，$a_j=2^{-5j/2}\ell_j$、$\sum\ell_j^2<\infty$ 时等价。[Duminil-Copin–Panis，定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1) · [相邻单元的逐壳折叠式](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/bubble-density.md)

这些无限外场实验恢复了磁化率的幂比较类。它们仍容许有界的相对振幅振荡；完整源流的唯一性还需要跨半径比较。
