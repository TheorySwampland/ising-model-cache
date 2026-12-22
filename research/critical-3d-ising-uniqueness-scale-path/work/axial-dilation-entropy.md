# 三个轴点的对数平均与纯幂切线选择

记 $G_n=\langle\sigma_0\sigma_{ne_1}\rangle_{\beta_c}$，$h_n=nG_n$。取正权 $w_1+w_2+w_3=1$、候选 $a\in[0,1/2]$，置
$$
 \lambda_a=\sum_{i=1}^3 w_i i^{-a},\quad
 \pi_i=w_i i^{-a}/\lambda_a,\quad d_i=\log i,\quad
 \bar d=\sum_i\pi_i d_i,\qquad F_n=n^a h_n .
$$
所需观测是一个原格数
$$
 e_n=\log\frac{\sum_{i=1}^3w_i h_{in}}{\lambda_a h_n}.
$$
逐尺度控制 $e_n$ 可给出全尺度协方差唯一性。本篇问的是只给定它在长区间内的有符号和时，哪些原格尺度会出现指定的协方差。[逐尺度判据](axial-dilation-ratio.md)

## 熵与振幅的精确分解

令 $t_{i,n}=\log(F_{in}/F_n)$，则
$$
 J_n=e_n-\sum_i\pi_i t_{i,n}
     =\sum_i\pi_i\log\frac{\pi_i}{\pi_i\exp(t_{i,n}-e_n)}
     \ \ge 0 .                                                     \tag{1}
$$
这是两个概率向量的相对熵。取邻单元所得的全宽壳比较 $n^3G_n\asymp\chi_n$。由 $\chi_n$ 单调和轴向 $G_n$ 单调得到 $G_{3n}/G_n$ 的一致正下界与上界。从而三个 $t_{i,n}$ 一致有界。在 $t_1=0$ 的有界集合上，对数指数和的 Hessian 是严格正权下的方差型，一致正定；沿 $0$ 至 $t$ 积分即得
$$
             J_n\asymp_a t_{2,n}^2+t_{3,n}^2.                     \tag{2}
$$
常数可以依赖权重。[全宽壳比较及其输入](https://github.com/TheorySwampland/ising-model-cache/blob/2467757261e98671404edc2fefc2df05cc296e83/research/critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)

使用本单元的正 Laplace 表示 $h_n=H(n)+O(n^{-2})$ 与 $h_n\gtrsim n^{-1}$。令 $f(t)=at+\log H(e^t)$。壳比较保证 $H(s)/H(2s)$ 有界（先比较整数再用单调性夹逼），而正 Laplace 积分的对数凸性给出 $-s(\log H)'(s)\le 2\log[H(s/2)/H(s)]$。故 $f$ 在 $[1,\infty)$ 一致 Lipschitz。令
$$
 B(t)=\sum_i\pi_i\int_0^{d_i}f(t+v)\,dv .
$$
有 $B'=\sum_i\pi_i[f(t+d_i)-f(t)]$，且 $B(t)=\bar d f(t)+O(1)$。将 $B'$ 在单元 $[\log n,\log(n+1)]$ 上积分，整数近似及 Lipschitz 误差均为 $O(n^{-2})$。因此每个 $N\ge m\ge 2$ 都有
$$
 \sum_{n=m}^{N}\frac{e_n-J_n}{n}
       =B(\log (N+1))-B(\log m)+O(1/m).                         \tag{3}
$$
特别是 $\sum_{n\le N}e_n/n=\bar d\log F_N+\sum_{n\le N}J_n/n+O(1)$，余项对半径一致。

## 一个有符号观测选出几乎所有前缀尺度

若存在 $N_j\to\infty$ 使得
$$
 \limsup_j \frac{1}{\log N_j}
 \left(\sum_{n\le N_j}\frac{e_n}{n}-\bar d\log F_{N_j}\right)\le 0,       \tag{4}
$$
则存在协方差核正比于 $|x-y|^{-1-a}$ 的非接触原格切线。更强地，对该归一化协方差的每个弱邻域 $V$，在 $1\le n\le N_j$ 上按照 $1/n$ 加权抽取尺度，协方差落在 $V$ 中的概率趋于一。若 $a=1/2$ 并采用邻单元 $n^{3/2}G_n\to\infty$，(4) 的充分条件简化为
$$
                     \limsup_j \frac{1}{\log N_j}
                          \sum_{n\le N_j}\frac{e_n}{n}\le0 .        \tag{5}
$$
(5) 对所有可保 $\liminf_j \log F_{N_j}/\log N_j\ge0$ 的候选和前缀也充分。

由 (3)，(4) 等价于 $\sum_{n\le N_j}J_n/n=o(\log N_j)$。把 (1) 改用 $f(t+d_i)-f(t)$ 定义连续非负函数 $J(t)$。它有界且一致 Lipschitz，故对数积分与原格和只差 $O(1)$。固定 $L>0$ 后，
$$
 \int_{1}^{\log N_j}\!\int_{-L}^L J(t+u)\,du\,dt=o(\log N_j);
$$
可把靠近有界左端点的积分去掉，两个端部的误差只依赖 $L$。每个 $V$ 均存在有限 $L,\delta>0$ 与 $n_0$，使归一化协方差在 $V$ 外的 $n\ge n_0$ 满足 $\int_{-L}^L J(\log n+u)du\ge\delta$。否则可对角提取 $n_j\to\infty$，使所有固定窗的熵都趋零。由协方差切线紧性与轴向 Laplace 形状的局部一致收敛，或先由 $f$ 的 Lipschitz 界作紧性提取，极限 $f(\log n_j+u)-f(\log n_j)\to g(u)$ 连续。由 (1) 的严格取等条件及 $d_1=0$，$g(u+d_i)=g(u)$ 对所有 $u$ 同时成立。周期 $\log2,\log3$ 不可公度，所以 $g\equiv0$。原格归一化轴向二点函数的所有固定半径比遂趋于 $r^{-1-a}$；本单元的轴向 Laplace 识别和壳比较给出的非接触性，把该子列的场协方差确定为 $V$ 内的核，矛盾。最后用 Markov 不等式并对每个对数格积分，得到所称概率收敛。[轴向形状与协方差的一一对应](axial-dilation-ratio.md)

反过来，若 $|x-y|^{-1-a}$ 没有作为协方差切线出现，紧性给出与全部充分大尺度分离的邻域 $V$。对每个长对数窗口积分上面的有限窗正下界，再用 (3)，有常数 $c,C>0$，使充分大的任意 $N\ge m$ 均满足
$$
 \sum_{m\le n\le N}\frac{e_n}{n}
    \ge\bar d\log(F_N/F_m)+c\log(N/m)-C .
$$
这给出排除目标切线所必需的、在任意长窗口中持续出现的尺度误差。

## 慢变振幅的二次修正

若另已知道 $F_n$ 缓变，则 $\sup_{0\le v\le\log3}|f(t+v)-f(t)|\to0$，从而 $B(\log N)=\bar d\log F_N+o(1)$。由 (3) 的逐项可和误差，存在常数 $C_0$ 使
$$
 \log F_N=C_0+\bar d^{-1}\sum_{n\le N}\frac{e_n-J_n}{n}+o(1).
$$
因此若 $\sum e_n/n$ 条件收敛或绝对收敛，$\sum J_n/n<\infty$ 等价于固定纯幂有正的有限振幅；若 $\sum J_n/n=\infty$ 则 $F_N\to0$。这个修正区分有符号平均值的收敛与尺度波动累积到二阶的影响。上述切线结论只涉及协方差；原格 (4) 或 (5) 的实际验证仍开放。
