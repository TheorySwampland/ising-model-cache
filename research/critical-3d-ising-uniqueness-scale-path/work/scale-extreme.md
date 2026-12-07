# 同一场构形上的稀有磁化尺度与最大值

设原场切线 $X$ 具有有限体相磁压 $p(1)$，并且对某个 $b>1$ 有联合伸缩律 $X(g(\cdot/b))\overset d=aX(g)$。令 $\kappa=\log a/\log b$、$q=3/\kappa>1$、$q'=q/(q-1)$。取非零非负紧支光滑源 $f$。在**同一构形**上观测
$$
 f_j(x)=a^{-j}f(x/b^j),\quad Z_j=X(f_j),\quad M_n=\max_{0\le j<n} Z_j,
 \qquad \Phi(t)=\int p(tf(x))\,dx,\quad J(u)=\sup_{t\ge0}(tu-\Phi(t)).
$$
若 $n\Pr(Z_0>u_n)\to\tau\in(0,\infty)$，则超阈尺度数 $\sum_{j<n}1_{Z_j>u_n}$ 的分布在总变差下趋于参数 $\tau$ 的 Poisson 律，特别 $\Pr(M_n\le u_n)\to e^{-\tau}$。并且
$$
                J(M_n)/\log n\to1,\qquad M_n/J^{-1}(\log n)\to1
                     \quad\text{几乎必然}.                             \tag{1}
$$
连续自相似时 $p(h)=A|h|^q$，$J(u)=Iu^{q'}$ 对 $u\ge0$，其中 $I=(q-1)q^{-q'}(A\int f^q)^{-1/(q-1)}$。此时最大值等价于 $(\log n/I)^{1/q'}$。离散伸缩结论保留 $J$ 的相位。两种情形均未令各尺度独立。

## 在固定物理窗口上的精确压力上盖

任一有限压原切线、任一有界紧支 Riemann 可积实 $g$ 满足
$$
                        \Lambda(g)=\log Ee^{X(g)}\le\int p(|g|).      \tag{2}
$$
原零场偶矩的绝对源比较将问题归到 $g\ge0$。对边长 $\delta$ 的等大轴向格胞阶梯源，同时取所有 $n^3$ 个 $\delta\{0,\ldots,n-1\}^3$ 的平移。在任两份源之间作逐点最大、最小替换，二者压力之和只增不减：从公共下界向两个互不交的正增量各作一次插值，交叉差是实际倾斜下的非负 FKG 协方差积分。以一个固定有限排序网络重复此比较，逐点得到从大到小的全部秩源。对每个点（忽略格胞边界），一枚原支撑胞的幅度在这些平移中至多出现一次。故第 $k$ 枚秩源不超过第 $k$ 大原胞高 $c_k$，且位于边长 $(n+C)\delta$ 的共同大立方；超出原非零胞数的秩源为零。正源压力单调，均匀盒单位体积压力不超过 $p(c_k)$。所以 $n^3\Lambda(g)\le[(n+C)\delta]^3\sum_k p(c_k)$。固定格胞先送 $n\to\infty$。一般正源用同支撑上阶梯和及 $p$ 的连续性逼近（或用有界 $L^2$ 逼近和共同指数矩）。这给 (2)，不要求棋盘边界或小外场。

## 单次尾与相邻尺度的严格损失

有限压离散自相似给 $p(ah)=a^q p(h)$，因此 $p'(0+)=0$，$p(h)\asymp h^q$ 于正轴，且 $p$ 严格凸，见[正场解析性与严格磁化率](bulk-magnetic-profile.md)。$\Phi$ 偶、可微、严格凸，$\Phi(t)\asymp |t|^q$，$J(u)\asymp u^{q'}$ 于正轴。沿 $n\to\infty$，在速度 $a^{qn}$ 下，$Z_0/a^{(q-1)n}$ 的实累积母函数极限为 $\Phi(t)$：这正是缩放加[体积压力公式](bulk-magnetic-profile.md)，负 $t$ 用翻转。有限维 Gärtner–Ellis 给每个 $v>0$ 的上尾率 $J(v)$；单调性和连续性使其在 $1\le v\le a^{q-1}$ 一致。$J(a^{q-1}v)=a^qJ(v)$，故
$$
                         -\log\Pr(Z_0>u)\sim J(u)\quad(u\to\infty).    \tag{3}
$$

对某个 $d>0$，所有 $j\ge1,t>0$ 均有
$$
             \int p\big(t(f+f_j)/2\big)\le(1-d)\Phi(t).               \tag{4}
$$
先按离散强度伸缩将 $t$ 约到 $[1,a]$。$\int p(tf_j)=\Phi(t)$，而 $f_j$ 与 $f$ 在正测度集不同（若相同，反复缩放即与非零紧支矛盾）。逐点严格凸性给每个固定 $j$ 的严格间隙，紧相位区间使其一致。$j\to\infty$ 时 $f_j\to0$ 在 $\operatorname{supp}f$ 上一致；分开支撑内外并用 $\int p(tf_j/2)=\Phi(t/2)$，左边趋于 $2\Phi(t/2)<\Phi(t)$，亦在相位区间一致。于是全部 $j$ 有共同间隙。连续自相似时等价于 $\rho=\sup_{j\ge1}\|(f+f_j)/2\|_q/\|f\|_q<1$。

在 (2) 中取 $(f+f_j)t/2$，并用 (4)。在 $J(u)$ 的最优强度 $t_*$ 上有 $J(u)=t_*\Phi'(t_*)-\Phi(t_*)\le C\Phi(t_*)$，由凸性及固定倍率的 $\Phi(2t)/\Phi(t)$ 上界。故存在 $d'>0$ 使
$$
       \Pr(Z_0>u,Z_j>u)\le\exp[-(1+d')J(u)],\qquad j\ge1,u>0.         \tag{5}
$$
连续相位直接优化得右边 $\exp(-I\rho^{-q'}u^{q'})$。

## 远尺度关联与计数

伸缩律使 $Z_j$ 平稳，$f_j\ge0$ 使全列关联。两点的[原尺度稀释估计 (1)](localized-perturbation.md)给 $0\le\operatorname{Cov}(Z_0,Z_j)\le C_f b^{-j/2}$。具体地，内半径 $R$、外半径 $S=b^jR$ 的原窗权重分别为 $O(b_R),O(b_S)$，两个紧支求和至多 $C b_R b_S R^3\chi_{C S}\le C(R/S)^{1/2}$。固定 $j$ 传切线，外窗归一化比由伸缩给 $a^{-j}$。所有 $j$ 的常数相同。[原窗 Fourier 衰减](block-fourier.md)使 $Z_0$ 密度有界。用宽 $e$ 的单调 Lipschitz 斜坡替换一个阈值指示，每个期望误差至多 $C_fe$；对两个斜坡用关联对的阈值协方差积分公式，上盖为 $e^{-2}\operatorname{Cov}(Z_0,Z_j)$。取 $e=b^{-j/6}$ 即得阈值一致的远尺度界
$$
       0\le\operatorname{Cov}(1_{Z_0>u},1_{Z_j>v})\le C_f b^{-j/6}.     \tag{6}
$$

设 $\xi_j=1_{Z_j>u_n}$、$p_n=E\xi_0$。由 (3) 有 $J(u_n)\sim\log n$。$j\le K\log n$ 时以 (5) 上盖指示协方差，更远用 (6)。取固定大 $K$，从而
$$
 \sum_{0\le i<j<n}\operatorname{Cov}(\xi_i,\xi_j)
 \le n K\log n\,e^{-(1+d')J(u_n)}+C n b^{-K\log n/6}=o(1).           \tag{7}
$$
对合计数的特征函数逐坐标望远镜。关联对 $(\sum_{i<j}\xi_i,\xi_j)$ 以阈值协方差积分公式给复指数之间的协方差绝对值至多 $|t|^2\sum_{i<j}\operatorname{Cov}(\xi_i,\xi_j)$。于是特征函数与 $n$ 个独立 Bernoulli$(p_n)$ 之和的误差至多 $|t|^2$ 乘 (7)。独立和趋于 Poisson$(\tau)$，且对这些整数值变量，弱收敛给逐点概率收敛，结合紧性即得总变差收敛。

对几乎必然结论先取 $n=2^k$。在上阈值 $J(u)=(1+\epsilon)\log n$ 用并集界和 (3)，存在超阈的概率可求和。下阈值取 $J(u)=(1-\epsilon)\log n$，$0<\epsilon<1$，计数均值 $n^{\epsilon+o(1)}$。其方差由各指标方差、近程 $K\log n$ 内每一对至多 $p_n$、以及 (6) 的远尾所盖，至多 $C n p_n\log n+o(1)$。故无超阈的概率也沿二幂可求和。Borel–Cantelli、最大值单调性与相邻二幂的对数比趋一给 (1) 首式。$J$ 非负严格递增且凸、$J(0)=0$，故其逆在正轴凹；首式即给第二式。

沿产生此切线的一条原格距列，对每个固定 $n$ 先取场极限，可同时读取同一原自旋配置的 $n$ 个倍率窗口。用原 $b_{b^jR}$ 分别归一，或在基准格距用同一 $b_R$ 乘 $a^{-j}$，两读法在固定 $j$ 的极限一致。边缘有密度，固定阈值事件无边界质量。随后送 $n\to\infty$ 才得到上述 Poisson 及最大值分布结论；(1) 的几乎必然路径声明针对已经构造的同一切线场。这里未将移动阈值、尺度个数与原格距任意联动。
