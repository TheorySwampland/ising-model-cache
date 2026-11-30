# 在方差小尺度增长的同一条子列保住跨层二点

设 \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}\)、\(q(r)=G(re_1)\)、\(\chi_r=\sum_{|x|_\infty\le r}G(x)\)，均取三维最近邻无限自由态。若 \(p_*=\liminf_{r\to\infty}[-\log q(r)]/\log r>1\)，则对每个固定 \(1<a<p_*\)，有一条整数二幂子列 \(R_j\to\infty\)，同时满足

$$
\begin{aligned}
\operatorname{Var}\Psi_{R_j}(f_{2^{-m}})&\ge c_f\,2^{am}
        &&(m\ge0,\;2^{-m}R_j\ge r_0),\\
\inf_{|x|_1\le R_j}G(x)&\ge c\,\chi_{R_j}/R_j^3 .
\tag{1}
\end{aligned}
$$

这里 \(f\) 为原方差使用的固定非负光滑非零探针，\(f_\epsilon(x)=\epsilon^{-3}f(x/\epsilon)\)。第二行使每个场聚点在两个严格位于时间零面两侧的固定光滑体源上有正常数协方差。尤其，[前缀记录的高斯平面 Markov 检验](plane-markov-spectrum.md)可选择一个能实际跨越该面的场聚点。均方连续的尖锐迹在这条子列上仍待证明。

## 延长历史记录到磁化率增长的一步

写 \(D_k=(3-a)k-\log_2\chi_{2^k}\)。对任意 \(a<p<p_*\)，MMS 和轴向定义给 \(\chi_{2^k}\le C_p 2^{(3-p)k}\)，因此 \(D_k\to\infty\)，其前缀最大记录无界。另一方面，临界 \(q(r)\ge c(1+r)^{-2}\) 给 \(\chi_{2^k}\ge c\,2^k\)。该点态下界也由三维红外上界代入 Duminil-Copin–Panis 的点态分母直接得到。[Duminil-Copin–Panis，定理 1.3](https://arxiv.org/html/2404.05700v2)

从任意前缀最大记录出发，取此后第一个指标 \(j\) 满足 \(\chi_{2^{j+1}}\ge(5/4)\chi_{2^j}\)，允许起始指标本身。若从某处再无这一步，则 \(\chi_{2^k}=O((5/4)^k)\)，与下界矛盾。在抵达 \(j\) 之前，每步 \(D\) 至少增加 \(3-a-\log_2(5/4)>0\)，故 \(j\) 本身仍为前缀最大记录。任选无界的这些指标，令 \(R=2^j\)。对每个 \(m\le j\)，记录给 \(\chi_{2^{-m}R}/\chi_R\ge2^{-(3-a)m}\)。固定正探针满足 \(\operatorname{Var}M_r(f)\asymp_f r^3\chi_r\)，由正性、支撑及滑动红外的固定比例比较得到。原方差归一化于是给 (1) 第一行，常数与 \(m,j\) 无关。[原方差比较](free-cylinder-variance.md)

增量至少 \(\chi_R/4\)，同时由 MMS 至多 \(C R^3q(R)\)。再对 \(|x|_1\le R\) 使用 \(G(x)\ge q(R)\)，即得第二行。在宏观时刻 \(-1/8,1/8\) 的两侧各放一个小的非负光滑非零体源，使两源的任一对格点的 \(\ell^1\) 距离小于 \(R\)。其协方差下界是 \(c\,b_R^2 R^6\chi_R/R^3\ge c'>0\)。取任一场聚点后，固定 \(m\) 的第一行与固定的两枚跨层体源均保留。因此沿 \(m\to\infty\)，小尺度方差超出 \(2^m\log(2+2^m)\)，而体源协方差已经排除纯白噪声场。

## 尚缺的原格切片预算

在上述同一条记录上，令

$$
T_R(\delta)=\frac{R}{\chi_R}
\sum_{0\le r\le \delta R}(1+r)q(r).
$$

若 \(\lim_{\delta\downarrow0}\limsup_j T_{R_j}(\delta)=0\)，便能获得所需的均方连续切片。确实，任一固定横向光滑紧支撑探针的时间平移方差差额中，横向位移 \(\le\delta R\) 的两层费用由 \(C T_R(\delta)\) 上盖。对其余位移，逐步梯度界用 \(C(n/r)q(\lfloor r/4\rfloor)\) 上盖平移 \(n\) 步的差。在 \(r\ge\delta R\) 时 \(q(\lfloor r/4\rfloor)\le C_\delta\chi_R/R^3\)，故该部分至多 \(C_\delta n/R\)。先取 \(\delta\) 再缩短时间平移即可；厚时间平均到尖层的混合矩辨认沿用原推导。[切片平移及抹平](sharp-time-trace.md)

(1) 的第二行来自半径 \(R\) 外一层的实际增量，保证相距 \(cR\) 的磁化协方差。\(T_R(\delta)\) 则累加半径 \(\delta R\) 内所有更小尺度的平面质量。此次尺度选择没有给出该项的一致消失，也没有把全微观切片的条件独立传给宏观场。
