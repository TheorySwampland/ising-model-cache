# 原磁窗的概率密度下盖与一份构形上的尺度峰值

取三维最近邻临界零场无限自由态。$X_R(f)=b_R\sum_x f(x/R)\sigma_x$ 沿用题面参考窗规范，$D_R=R^3b_R$。对任意非零非负紧支光滑 $f$ 或正的 Schwartz 高斯窗，所有实际体场切线 $X$ 都满足同一测度不等式
$$
       \operatorname{Law}(X(f))(du)\ \ge\ c_f e^{-C_f(1+|u|)^6}\,du.       \tag{1}
$$
特别地，每个开区间上均有定量的绝对连续部分。若 $f(x)=e^{-|x|^2}$，该投影的**整个概率律与 Lebesgue 测度等价**。下文还在一份真实临界构形上给出连续二幂宽度的正、负峰值界，并限制哪些尺度可以达到高斯峰值。

## 从格点上的同向小窗到连续磁化的密度

在 $f$ 正平台中的一个固定小立方内，填入至少 $c n^3$ 个互不相交的宽度 $r=R/n$ 的相同小正磁窗。可用参考窗的整数平移及统一固定系数，在各站使它们的总权至多为 $f$ 的真实权。$r$ 需充分大。每个小窗以 $b_R$ 计量的标准差至少为 $c b_R/b_r$，由单位方差规范得到。零场对称和四阶 Wick 上盖通过 Paley–Zygmund 给每窗超过其半个标准差以同一正概率。要求所有小窗同时达到该值，并要求剩余非负格权的磁化非负。这些事件均单调，剩余部分满足条件的概率至少一半，故 FKG 给
$$
 \Pr\{X_R(f)\ge c D_R/D_r\}\ge e^{-C n^3},\qquad R=nr.                    \tag{2}
$$
常数与 $r,n$ 无关。由 $D_s^2\asymp s^3/\chi_s$ 和 $\chi_R/\chi_r\le C(R/r)^2$，有 $D_R/D_r\ge c\sqrt n$。对每个 $u\ge1$ 取 $n\asymp_f(1+u)^2$，只要 $R\ge C_f(1+u)^2$ 即得 $\Pr(X_R(f)\ge u)\ge c_f e^{-C_fu^6}$；负尾由翻转相同。在原宽趋无限时用闭半线传给所有切线。[滑动二点上盖与原格规范](separator-scale-rigidity.md)

在任一实际切线 $X$ 中，沿第一轴平移测试，写 $F(s)=X(f(\cdot-se_1))$。这是有光滑样本的平稳实过程。距离 $L\ge1$ 的两份正窗磁化的协方差至多 $C_f/L$。紧支情形直接将归一壳核用 $D_R^2G(LR)\le C/L$ 上盖；高斯窗按水平分离距离截断，近端同此，尾部用单位盒磁化共同二矩及格盒范数控制。对各自的 $1$-Lipschitz 有界截断，同样的协方差上盖由正关联的逐坐标比较得到。[磁窗的关联估计](log-scale-binder-fluctuation.md)

给定 $a\in\mathbb R$，取 $p=c\exp[-C(1+|a|)^6]$，由 (2)，在一个位置用软阈值选择 $F(0)>|a|+1$，在另一位置选择 $F(L)<-|a|-1$，两份 $[0,1]$ 软阈的均值各至少为 $p$（在更外一单位处取满值）。取 $L\asymp p^{-2}$ 足够大，联合穿越事件的概率至少 $p^2/2$。另在 $[0,L]$ 用单位区间的 Sobolev 上盖及 $F',F''$ 的共同二矩，得 $E\sup_{[0,L]}|F'|^2\le C(L+1)$。取 $K=C\sqrt{L+1}/p$，则以至少 $p^2/4$ 的概率既穿越又有速度不超过 $K$。在此事件上，对任意 $0<\delta<1$，样本处于 $(a-\delta,a+\delta)$ 的总时间至少 $2\delta/K$，由连续性和速度上盖得到。平稳性将平均时间除以 $L$ 化为单窗概率。因此
$$
            \Pr(|X(f)-a|<\delta)\ge c\delta\,e^{-C(1+|a|)^6}.
$$
对有界区间令划分网格趋零可得 (1)，再由测度正则性传到全部 Borel 集。

对高斯窗，$s\mapsto f(\cdot-se_1)$ 可在复 $s$ 延为 Schwartz 空间值的整个函数，故几乎每份 tempered 样本的 $F$ 实解析。沿该轴的场平移是混合的：两组固定光滑窗相距 $L$ 时，用正包络的协方差比较控制它们有界 Lipschitz 柱函数的协方差为 $o(1)$，再以柱函数在 $L^2$ 的稠密性延拓。正包络可先取紧支，继而用共同二矩截断。于是 $F$ 在整条实线上为常数这一不变事件概率为零或一，后者与正方差及 $\operatorname{Cov}(F(0),F(L))\to0$ 矛盾。对每条非恒定的解析样本，除离散的导数零点外，函数局部有光滑逆，因此任何 Lebesgue 零集的原像在 $[0,1]$ 中亦是零集。用平稳性平均时间，得 $F(0)$ 律绝对连续。与 (1) 合用即得等价。

## 同一构形的对数尺度峰值

现在固定单位方差参考正窗 $\psi$，$Z_j=X_{2^j}(\psi)$。几乎必然对所有充分大的整数 $N$，两个符号分别有
$$
 \max_{N\le j<2N}(\pm Z_j)\ge c(\log N)^{1/6},\qquad
 \limsup_{N\to\infty}\frac{\max_{N\le j<2N}|Z_j|}{\sqrt{2\log N}}\le1 .
                                                                         \tag{3}
$$
这里 $j$ 是宽度 $2^j$ 的下标。令 $n_k=\lfloor(4/3)^k\rfloor$，在 $[n_k,n_{k+1})$ 内对超过 $u=c(\log n_k)^{1/6}$ 的 $1$-Lipschitz 软阈计数，取 $c$ 足够小。由 (2)，每个节点的期望至少为 $n_k^{-1/4}$，所需原宽远大于 $C(1+u)^2$。正关联比较及 $|E Z_i Z_j|\le C2^{-|i-j|/2}$ 给计数的方差 $O(n_k)$。计数为零的概率至多 $Cn_k^{-1/2}$，沿 $k$ 可和。对负号亦同。每个充分晚的 $[N,2N)$ 都包含一段完整的 $[n_k,n_{k+1})$，故得下盖。上盖用共同的单位方差次高斯尾和 Borel–Cantelli 于阈值 $(1+\epsilon)\sqrt{2\log j}$ 即得。

大峰值进一步限制**同一宽度**的原四点响应。记 $d_j=3-E Z_j^4$，$\Lambda_j(h)=\log E e^{hZ_j}$，$t_j=\sqrt{2\log j}$。正窗 Lee–Yang 权 $s_m\ge0$ 满足 $2\sum s_m\le1$, $12\sum s_m^2=d_j$。于是
$$
 h^2/2-\Lambda_j(h)=\sum_m [s_m h^2-\log(1+s_m h^2)],\quad
 A_j(h)=1-\Lambda'_j(h)/h=2h^2\sum_m\frac{s_m^2}{1+s_m h^2}.
$$
括号中每项至少是 $(s_mh^2)^2/[2(1+s_mh^2)]$，故左边至少为 $h^2 A_j(h)/4$。在同一构形上几乎必然，若沿某些 $j\to\infty$ 有 $|Z_j|/t_j\to1$，则 $A_j(t_j)\to0$，特别 $d_j\to0$。确实在 $A_j(t_j)\ge\delta>0$ 的确定指标上，以 $t_j$ 作 Chernoff 参数，$\Pr(|Z_j|\ge(1-\epsilon)t_j)\le2j^{-1+2\epsilon-\delta/2}$，取 $2\epsilon<\delta/2$ 后可和。由 $s_m\le1/2$ 有 $A_j(t_j)\ge (d_j/6)t_j^2/(1+t_j^2/2)$。按固定正窗的四点判据，这些宽度上的原零场律的任何聚点都高斯，协方差仍由同列二点确定。[真实磁源的 Lee–Yang 坐标](fourth-cumulant-source-flow.md) · [从正窗四点到完整场律](binder-amplitude-rigidity.md)

## 高斯峰值常数的充要条件

可用真实的有限剂量非线性响应准确判断 (3) 的上常数能否在某些尺度达到。对 $\eta>0$ 记
$$
 J_\eta=\{j\ge2:A_j(t_j)\le\eta\},\qquad
 h_\eta=\limsup_{k\to\infty}\frac{\log(1+|J_\eta\cap[2^k,2^{k+1})|)}{k\log2}.
$$
两种符号分别有如下等价式，
$$
 \limsup_{j\to\infty}\frac{\pm Z_j}{\sqrt{2\log j}}=1\quad\text{几乎必然}
   \qquad\Longleftrightarrow\qquad h_\eta=1\quad\text{对每个 }\eta>0.      \tag{4}
$$
若 $h_\eta<1$，则某个 $s<1$ 使第 $k$ 块中 $J_\eta$ 的点数最终至多 $2^{ks}$。在这些点上对阈值 $(1-\epsilon)t_j$ 用单位方差次高斯尾，取 $(1-\epsilon)^2>s$ 后概率和有限。其余点用前节带 $\eta$ 的 Chernoff 估计，同时取 $2\epsilon<\eta/2$。于是上极限严格小于一。

反过来，固定 $0<\delta<1/4$，取 $0<\eta<\delta/8$。令 $N=2^k$、$t=\sqrt{2\log N}$、$h=(1-\delta/2)t$。对 $j\in J_\eta\cap[N,2N)$，$A_j$ 单调，故 $A_j(s)\le\eta$ 于 $0\le s\le h$。用真实的一窗外场 $h$ 倾斜概率。其均值为 $h(1-A_j(h))$；其方差 $\Lambda_j''(h)\le1$ 可由正源的 GHS，或直接由 Lee–Yang 乘积得到。故对充分大 $N$，以至少 $1/2$ 的倾斜概率有 $(1-\delta)t+1\le Z_j\le(1-\delta/4)t$。再由 $\Lambda_j(h)=\int_0^h s(1-A_j(s))ds\ge(1-\eta)h^2/2$ 换回原态，得到
$$
   \Pr\{Z_j\ge(1-\delta)t+1\}
   \ge \tfrac12\exp[(1-\eta)h^2/2-h(1-\delta/4)t]
   \ge \tfrac12 N^{-1+\delta/3}.
$$
由 $h_\eta=1$，有无限多这样的区段含至少 $N^{1-\delta/12}$ 个好点。从中贪心保留间距至少 $C\log N$ 的下标，点数至少是原数除以 $2C\log N+1$。对阈值 $(1-\delta)t$ 的软计数，其期望至少为 $cN^{\delta/4}/\log N$。每项取值于 $[0,1]$，对角方差之和至多为计数期望；非对角协方差由跨宽卷积尾和至多 $CN2^{-C\log N/2}$，选大 $C$ 即为 $o(1)$。计数为零的概率沿所选二幂 $N$ 可和，负号由翻转同证。因为 $t/t_j\to1$ 在每块上一致，令 $\delta\downarrow0$ 得 (4)。该条件允许好的下标只在某些长区段出现。
