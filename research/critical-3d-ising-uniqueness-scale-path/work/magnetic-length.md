# 稀疏压力记录、均匀磁响应长度与高斯分支

固定原归一化，写 $K_R=R^3P(b_R)$、$B_R=3-\mathbb E X_{1/R}(\psi)^4$。令 $u_R=m(C_0 b_R)/b_R$，其中 $C_0=\max(1,\|\psi\|_\infty)$。取足够大固定的 $A$，定义可用一份均匀实磁响应与零场二点函数测量的半径
$$
 T_R=\min\{n\in\mathbb N:n\ge R,\ \chi_n\ge A u_R\}.
$$
$\chi_n\to\infty$ 保证该定义有限。以下推导只使用[实际磁响应估计](magnetic-response.md)式 (1)、(3)，原窗方差比较、滑动红外及 $\chi_R\gtrsim R^{4/3}$。

## 一个尺度长度及其无条件推论

把 $h=b_R$ 代入磁响应式 (1)。更普遍地，对 $S\ge R$ 有
$$
 \frac{u_R}{\chi_R}\ge c\,
 \frac{\chi_S/\chi_R}{1+C (b_R/b_S)^2 B_S},
 \qquad
 \frac{u_R}{\chi_R}\le C K_R .                                         \tag{1}
$$
第一式直接来自磁化下界 $m_S(h)\ge h V_S/(1+B_S V_S h^2/6)$ 和正场 GKS 上界 $m_S(h)\le C S^3m(C_0h)$。第二式用均匀磁化凹性和 $b_R^2\asymp(R^3\chi_R)^{-1}$。取 $S=T_R$，在原磁化下界与均匀上界之间留下固定因子差，得到
$$
 B_{T_R}\ge c(b_{T_R}/b_R)^2\ge c'(R/T_R)^5 .                        \tag{2}
$$
最后用 $\chi_{T_R}/\chi_R\le C(T_R/R)^2$。因此只要 $T_R/R$ 在无穷多半径有界，就有非高斯切线。若所有切线均为高斯，则 $T_R/R\to\infty$ 必须在每个晚尺度发生。该条件只看一次均匀磁化及零场二点函数。本节并未证明该比值是否有界复返。

## 仅在一列上有界的压力

假设 $\liminf_{R\to\infty}K_R<\infty$。则原模型至少满足以下二者之一：存在非高斯切线；存在归一化白噪声切线及另一条非白切线，从而严格非唯一。特别地，此假设排除唯一的高斯全场极限。更弱地，只需 $u_R/\chi_R$ 沿一列有界；凹性使两种有界记录等价到固定常数（$P(b_R)\le b_R m(b_R)$）。

证明只需处理所有切线均为高斯的情形，此时 $B_R\to0$。取 $R_n\to\infty$ 使 $K_{R_n}\le K$ 并抽取同一条场切线 $X$。在 (1) 取任一固定 $S=L R_n$、$L\ge1$。由于 $(b_{R_n}/b_{LR_n})^2\le C L^5$，先取 $n\to\infty$ 得
$$
 \limsup_n\chi_{L R_n}/\chi_{R_n}\le C K
$$
且右端常数与 $L$ 无关。原平移不变协方差位移测度的格点近似为 $\nu_{R_n}=b_{R_n}^2 R_n^3\sum_z G(z)\delta_{z/R_n}$；对光滑紧支的测试对，它与场的二点函数通过 Riemann 和卷积相配，极限即切线的正位移测度 $\nu$，见原[任意切线协方差](../input/foundation.md)。因此对任一固定半径 $L$，$\nu(B_L)\le C K$，再令 $L\to\infty$ 得到 $0<\nu(\mathbb R^3)<\infty$；非零来自原窗方差一。

给定这样的高斯切线，在归一化尺度流上作大倍数伸缩。对紧支测试 $f,g$，其原始扩大窗协方差除以 $L^3$ 等于
$$
 \int\nu(dz)\int f(x)g(x+z/L)\,dx
 \longrightarrow \nu(\mathbb R^3)\int f(x)g(x)\,dx .
$$
再除以同样计算的 $\psi$ 窗方差，所得高斯极限恰是强度 $1/\|\psi\|_2^2$ 的白噪声。切线集对所有固定伸缩封闭且紧，故白噪声本身属于原模型的切线。另一方面，基础稿已构造非零、无接触项切线，与白噪声不同。若已有任何独立的协方差唯一性，或已排除白噪声切线，那么仅这一条有界压力记录便强迫非高斯切线。

## 对数密度及压力均值

记 $t=\log R$，在 $[t_0,H]$ 上取均匀测度，$H\to\infty$。固定 $L>1$ 并设 $x_L(t)=\log(\chi_{Le^t}/\chi_{e^t})$。单调性和滑动红外给出
$$
 0\le x_L(t)\le 2\log L+C,qquad
 \liminf_{H\to\infty}\operatorname{avg}_{[t_0,H]} x_L
 \ge\tfrac43\log L.
$$
后一式因移位后积分只剩起末两个宽度为 $\log L$ 的区间，末端用 $\chi_R\gtrsim R^{4/3}$。对固定 $K$，取 $A'\ge\max(2,C_*K)$，则 $\chi_{LR}/\chi_R\ge A'$ 的下对数密度至少
$$
 \frac{(4/3)\log L-\log A'}{2\log L+C-\log A'} .
$$
当 $L\to\infty$ 右端趋于 $2/3$。若 $K_R\le K$ 的上对数密度大于 $1/3$，选择合适固定 $L$，使这两类半径的交集具有正上对数密度。由磁响应估计 (3)，其 $L$ 倍尺度均有 $B_{LR}\ge\epsilon_{L,K}>0$。若压力集合为下对数密度大于 $1/3$，则结论也改为正下对数密度。故在这两种条件下均有非高斯切线。阈值 $1/3$ 来自已证的全尺度磁化率增长上下界；没有断言该阈值最优。

并可不先截断大压力值。对 $S=L R$，(1) 及 $(b_R/b_{LR})^2\le C L^5$ 给出
$$
 \log K_R+\log(1+C L^5 B_{LR})\ge x_L(\log R)-C.
$$
若沿 $H_n\to\infty$ 有 $\operatorname{avg}_{[t_0,H_n]}\log^+ K_{e^t}\le M$，则可固定 $L=\exp[3(M+C+1)/4]$（常数可放大），用上面的均值界与 Jensen 得
$$
 \liminf_n\operatorname{avg}_{[t_0,H_n]} B_{e^t}
      \ge c\exp(-15M/4)>0 .                                             \tag{3}
$$
移去区间平移 $\log L$ 的端部误差利用 $0\le B_R\le2$。因此对数压力记录的对数均值仅需在一列区间有界，就能在这些区间选出正比例的非高斯强度尺度。若该均值在所有长区间 $[t_0,H]$ 均一致有界，则得到正下对数密度。相反，所有切线均为高斯会迫使 $\operatorname{avg}_{[t_0,H]}\log^+ K_{e^t}\to\infty$。

## 压力记录所在的原尺度及其后的白噪声带

还能把 (2) 的四点下界传回压力记录**自身**。记 $U_R=u_R/\chi_R$，原记录 (1) 在 $S=R$ 及 $B_R\le2$ 给 $U_R\ge c>0$。令 $T=T_R,\ t=T/R$。由 (1) 的磁化比较及 $\chi_T/u_R\ge A$，有 $B_T\ge c t^{-3}/U_R$。另一方面，[四槽覆盖估计 (4)](four-ball.md) 给 $B_T\le C t^6(\chi_R/\chi_T)^2 B_R$。所以
$$
 B_R\ge c(R/T_R)^9(1+U_R),\qquad
 T_R/R\ge c[(1+U_R)/B_R]^{1/9}.                                     \tag{4}
$$
特别地，若全切线集中没有白噪声，则在每个晚尺度上都有
$$
 B_R\ge c(1+U_R)^{1-9/\eta}\ge c'(1+K_R)^{1-9/\eta}                 \tag{5}
$$
对某一固定的 $0<\eta<3$。事实上[轴向比较 (6) 及其证明](axial-step.md)同时给 $\chi_S/\chi_R\ge c(S/R)^\eta$，故 $T_R/R\le C(1+U_R)^{1/\eta}$，代回 (4)。因此在这个分支中，每一列有界压力记录的原半径上，原窗与[同一四枚分离磁源](four-ball.md)的缺口均一致为正。

还可完全去掉“没有白噪声”的前提，直接描述另一种结局。设某列 $R\to\infty$ 上 $K_R\le K<\infty,\ B_R\to0$。此处只要求所选原半径的缺口小。置 $S=R B_R^{-1/10}$，则对该列充分晚的 $R$，(4) 保证 $S<T_R-1$。由首达定义 $\chi_{\lfloor S\rfloor}\le A u_R\le CK\chi_R$，这也给 $H_S/H_R\le C(1+K)$ 及 $A_{\rm ball}(S)/A_{\rm ball}(R)\le C(1+K)$，其中 $A_{\rm ball}$ 表示[三球读数](ball-variance.md)所用方差。晚尺度 $D(r)-1\ge0$。对[尺度积分恒等式 (2)](ball-drift.md)取 $p=0,d_p=1$，并用其权重的正下界，得到
$$
 \int_{\log R}^{\log S} [D(e^u)-1]\,du
       \le C\log(e+K),\qquad \log(S/R)=\tfrac1{10}\log(1/B_R).        \tag{6}
$$
故在这段**从记录本身起算**的趋长对数区间上，$D$ 依对数比例趋于一。并有某个实际 $r\in[R,S]$ 满足 $D(r)-1\le C\log(e+K)/\log(1/B_R)$，允许把常数扩大一倍选点。[球边界估计](ball-boundary.md)与[真实热权白噪声比较](white-endpoint.md)把这个上界直接传给每个固定光滑源的白噪声特征函数误差，另付 $O_f(R^{-3})$。紧性和端点刚性给整个场律及固定混合矩在该尺度带上依对数比例趋于白噪声。已有另一条非零无接触项切线，由此严格非唯一。式 (6) 同样适用于变化的 $K=K_R$，只要带端确在 $T_R$ 之前；例如 $B_R\to0$ 且 $\log^+K_R=o(\log(1/B_R))$ 仍给白噪声占比一。它没有要求其他尺度的四点缺口趋零。
