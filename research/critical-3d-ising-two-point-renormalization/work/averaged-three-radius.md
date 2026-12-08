# 原格三半径读数的平方平均

令 $q(r)=G(\lfloor r\rfloor e_1)$，$u=\log r$，
$D(r)=[q(r)^5/(q(r^2)q(r^3))]^{1/3}$。定义
$$
 K(U)^2=\frac1U\int_0^U D(e^v)^2\,dv,\qquad
 A_p(v)=e^{pv}q(e^v),\qquad L_p(U)^2=\frac1U\int_0^U A_p(v)^2\,dv .
$$
对每个 $p$，有 $A_p(v)^5=D(e^v)^3 A_p(2v)A_p(3v)$。
当 $p=3/2$ 时，这个平均的平方恰好给轴向泡：置 $J_R=4\pi\int_0^R r^2q(r)^2dr$，则
$$
 4\pi U L_{3/2}(U)^2=J_{\exp U}-J_1.                                    \tag{1}
$$
因此 $K$ 可从模型的平方泡受到约束，读数本身允许无界。

## 端点强迫读数的均方增长

存在固定 $c>0$，使得 $p_*=3/2$ 时有无穷多个整数 $m$ 满足
$$
 \left[\frac1{\log m}\sum_{n=2}^{m-1}\frac{D_n^2}{n}\right]^{1/2}
 \ \ge\ \exp\!\big(c\sqrt{\log\log m}\big),                              \tag{2}
$$
其中 $D_n$ 可直接用[半宽 $W_n$ 的近临界自由盒三点读数](three-radius-amplitude.md#有限读数与连续半径)。
这给出了一个原模型的排除结论：即使存在任意高的孤立读数，只要整段对数均方的增长低于 (2) 的模型常数，便有 $p_*<3/2$。

在 $dv/U$ 上对上述乘积用 Hölder，得到对所有 $U>0$ 的不等式
$$
       L_p(U)^5\le K(U)^3 L_p(2U)L_p(3U).                               \tag{3}
$$
令 $Tg(U)=[g(2U)+g(3U)]/5$，取 $p=p_*=\liminf_{r\to\infty}[-\log q(r)]/\log r$。
对每个 $\eta>0$ 都有 $A_{p_*}(v)\le C_\eta e^{\eta v}$，故
$\log^+ L_{p_*}(U)=o(U)$。迭代 (3)，由 $T^jU=U$ 与所有终端参数至少为 $2^jU$，得到
$$
 \log L_{p_*}(U)\le \frac35\sum_{j\ge0}T^j[\log^+K](U).                \tag{4}
$$
例如若给定常数 $M>0$ 使 $K(U)\le M$ 于充分大的 $U$，则保留有符号的 $\log K$ 并用常数 $\log M$ 逐步上盖，直接得 $L_{p_*}(U)\le M$ 于同一尾段。结合 (1) 和仓内 $J_R/\log R\to\infty$，已排除整个端点。

为证明 (2) 的速度，写 $R_i=\lfloor\exp(2^i)\rfloor$，$u_i=\log R_i$，
$B_i=\sum_{\|z\|_\infty\le R_i}G(z)^2$，$f_i=\log(B_i/u_i)$，$P_N=1+\max_{i_0\le i\le N}f_i^+$。
由 MMS 与格壳计数，$B_i\asymp J_{R_i}$，并且 $B_i\ge c_0u_i$。令
$\Delta_i=\log(B_{i+1}/B_i)$，则 $\Delta_i\le C+P_N$ 对每个 $i<N$ 成立。
对固定 $\theta=(\log2)/2$，仓内[真泡增长环预算](../../critical-3d-ising-lorentzian/work/bubble-amplitude-budget.md)给
$k_N=\#\{i_0\le i<N:\Delta_i\ge\theta\}\le C[1+\log N+f_N^+]$。
因此每个大 $N$ 满足
$$
 N\log2-O(1)\le\sum_{i_0\le i<N}\Delta_i
 \le N\theta+C(1+\log N+P_N)(1+P_N).
$$
于是 $P_N\ge c_1\sqrt N$，从而沿一列趋于无穷的 $i$ 有
$f_i\ge c_2\sqrt i$。由 (1)，$\limsup_{U\to\infty}\log L_{3/2}(U)/\sqrt{\log U}\ge c_3>0$。

令 $s(U)=\sqrt{\log U}$ 于大 $U$。
若 $k=\limsup \log^+K(U)/s(U)$ 有限，对任何 $k'>k$，有
$(I-T)(k's)(U)=(3/5)(k'+o(1))s(U)\ge(3/5)\log^+K(U)$ 于尾部。
由 (3) 或 (4) 得 $\log L_{p_*}(U)\le k's(U)$；在迭代末端 $T^j s(U)\to0$，因 $s(U)=o(U)$。令 $k'\downarrow k$，在端点得 $k\ge c_3$。故连续平方平均沿子列满足 (2) 的增长速度，略缩小常数即可。
有限读数与连续比 $D(r)$ 在 $n\le r\le n+1$ 上的对数差一致趋零，见所引三半径估计；阶梯 $q$ 与其中的对数插值有同一误差界。在 $[n,n+1]$ 积分使用权重 $\log(1+1/n)=(1+o(1))/n$。将实截止向上取整并丢掉有限个初项即得 (2)。这一步可以保留读数的任意峰值。

若接用更强的[标记泡历史下界及其轴向转移](tree-rate.md#轴向记录传到同一根簇和真实磁场)，每个大截止 $X$ 以前 $\max_{3\le r\le X}\log(2+B_r^Q/\log(2+r))\ge c\sqrt{t\log t}$，$t=\log\log X$。在取得该纪录的半径，(1) 给 $\log L_{3/2}(\log r)$ 同阶下盖；$r\le X$ 允许将其自身的 $\log\log r$ 作规范。取 $s(U)=\sqrt{(\log U)\log\log U}$ 于大 $U$，上述 (4) 的论证原样成立。于是 (2) 的右端可加强为 $\exp(c\sqrt{\log\log m\,\log\log\log m})$。这条额外增益继承标记宽环估计；仅用前述增长环计数已有 (2)。

## 每个预定窗口中的代价

对任意固定 $0<a<b$，存在 $c,\kappa>0$，使原临界模型在每个充分大的 $T$ 满足
$$
 \sup_{aT\le t\le bT}\log^+K(e^t)
  +e^{-\kappa T}\log^+ L_{3/2}(3e^{bT})\ \ge\ c\sqrt T.               \tag{4a}
$$
该式也覆盖未识别幂次的情形。特别地，只要
$\log B_R^Q\le(\log R)^{o(1)}$，其中 $B_R^Q$ 为实际立方平方泡，
就在每个这样的窗口内有 $K(e^t)\ge\exp(c'\sqrt T)$。
允许任意固定的对数幂泡率，或者随尺度无界增长的一部分对数幂率。

取 $a<a'<b'<b$，令 $m,n$ 为窗口
$a'T\le\log u_j\le b'T$ 的首末指标。
该窗内总有 $\max_{m\le i\le n} f_i\ge c_4\sqrt T$。
确实，若窗内最大正部 $P$ 超过小倍数 $T$ 已经足够；
否则 $\sum_{m\le j<n}\Delta_j=(n-m)\log2+f_n-f_m+O(1)
\ge(n-m)\log2-P-O(1)$。
好环数至多 $k_n\le C(1+\log T+P)$，每环增量至多 $C+P$，其余各付 $\theta$。
故 $c_5 T\le C(1+\log T+P)(1+P)$，得到所需内窗最大值。
由 (1)，有该窗内某 $i$ 满足 $\log L_{3/2}(u_i)\ge c_6\sqrt T$。

从该 $u_i$ 迭代 (3) 的对数形式，仅在参数首次达到 $V=e^{bT}$ 时停止。
中途 $\log^+ K$ 项的总权重至多一。每条终端路径的权重为 $5^{-j}$，
改用概率 $2/5,3/5$ 选择步长乘数 $2,3$ 后，此权重等于路径概率乘以
$u_i/v_{\rm end}$。首次越过 $V$ 时，$V\le v_{\rm end}\le3V$，
各终端概率之和为一，故终端总权重至多 $u_i/V\le e^{-(b-b')T}$。
由 (1)，$L_{3/2}(v_{\rm end})\le\sqrt3 L_{3/2}(3V)$。
结合内窗下界得 (4a)。慢泡情形下，对任意 $\eta>0$ 有
$\log^+ L_{3/2}(3V)=O_\eta(V^\eta)$，取 $\eta b<b-b'$ 消去终端项。
因而在该分支，稀疏峰值的累计平方质量也不能在任一预定的倍长 $\log\log R$ 窗口中保持小量。

若 $\log J_{\exp U}/\log U\to\gamma\in[1,\infty)$，还可从读数平均中删掉窗口以前的所有观测。具体地，令 $U_0=e^{aT}$，在 (4a) 的上确界中将 $K(U)$ 换为
$$
       K_{U_0}(U)=\left[\frac1U\int_{U_0}^U D(e^v)^2dv\right]^{1/2}.
$$
同时将 $L_p$ 的积分下限截于 $U_0$，记作 $L_{p,U_0}$。Hölder 仍给 (3) 的截断式，因为未来量实际积分在 $[kU_0,kU]\subset[U_0,kU]$，$k=2,3$。
对于 $a'T\le\log u_i\le b'T$，有 $J_{\exp U_0}/J_{\exp u_i}\le
\exp[-\gamma(a'-a)T+o(T)]$，从而 $L_{3/2,U_0}(u_i)=(1+o(1))L_{3/2}(u_i)$。
终端量只会减小，原停止证明适用，且 $\log^+L_{3/2}(3V)=O(T)$。
所以每个窗口内都有 $U\le e^{bT}$ 使 $\int_{e^{aT}}^U D(e^v)^2dv\ge
U\exp(c\sqrt T)$。此处的大读数质量确实来自窗口内的格点距离。

## 缓慢泡增长时的密度与系数

另设实际平方泡 $J_R=(\log R)^{1+o(1)}$。对任意 $\epsilon>0$，在变量 $t=\log U$ 中，满足
$$
 K(U)\ge (6^{1/6}-\epsilon)
 \sqrt{\frac{J_{\exp U}-J_1}{4\pi U}}                                   \tag{5}
$$
的尺度集具有自然密度一。由于 $J_{\exp U}/U\to\infty$，这些对数前缀上的原读数均方亦发散。(5) 只需慢泡增长假设，无须另假设点值幂指数存在。

确实，[原轴与真泡的局部壳比较](axial-bubble-budget.md#原轴振幅)连同上述增长环计数，蕴含
$\log(J_{R_{i+1}}/J_{R_i})$ 按序号密度趋于零。此处阈值先固定，再取密度极限。在 $t_i=\log u_i\le t<t_{i+1}$ 上，
$\log[J_{\exp(3U)}/J_{\exp U}]$ 至多为至 $i+4$ 的固定个邻环增量之和，且各 $t$ 区间长度一致有界并趋于 $\log2$。由单调性，$k=2,3$ 的两个比 $J_{\exp(kU)}/J_{\exp U}$ 同时按 $t$ 密度趋于一。(1) 给
$L_{3/2}(kU)/L_{3/2}(U)\to k^{-1/2}$（同一密度意义）。
将其代入 (3) 得到系数 $6^{1/6}$。没有使用均方量的缓变假设，也没有把这一系数断言为真实的极限。

(2) 与 (5) 限制稀疏大读数的累计平方质量。真三半径读数的统一上界、固定振幅以及无条件严格指数仍待建立。
