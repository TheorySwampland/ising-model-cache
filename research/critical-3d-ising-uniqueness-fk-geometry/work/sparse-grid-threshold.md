# 中心穿越概率给出的磁化抽样门槛

沿用[周期抽样中的原簇估计](cluster-scale-selection.md)。$p_m$ 为原三维临界自由 FK 态中的中心在边长 $m$ 的格胞内到达格胞边界的概率；对奇数 $m$ 它恰为 $\pi((m-1)/2)$。设 $m\to\infty$、$m\le R^{1-\epsilon}$，$q_R=b_R^2 R^3m^3$，并令
\[
   e_R(f)=b_R^2\mathbb E\sum_C|A_C(f)-S_C(f)|^2 .
\]
每个固定 Schwartz 源 $f$，实值或复值，和任意固定 $K>0$ 均有
\[
 \left|e_R(f)-q_Rp_m\int_{\mathbb R^3}|f|^2\right|
       \le C_f q_R\frac{\log(2m)}m+O_{f,K,\epsilon}(R^{-K}).                  \tag{1}
\]
因此若 $m^2\log(2m)=o(\chi_R)$，任何一枚非零源的真实逐簇平方误差趋零，当且仅当 $m^3p_m=o(\chi_R)$。此时全部固定源都恢复。若同一余项条件成立且 $q_R p_m\to\lambda\in(0,\infty)$，对每枚源平方误差趋于 $\lambda\int |f|^2$，极化给出误差的空间协方差。这里在这个较稀的网格上只确定二阶量。

对实 $f$，按[中心抽样证明的最后一节](cluster-scale-selection.md)记 $F$ 为失败中心的有色和，$\widehat U$ 为所有中心的有色和。$\mathbb E(F\widehat U)=\mathbb E F^2$ 准确成立，$\mathbb E F^2=q_R(1-p_m)(\int f^2+O_{f,K,\epsilon}(R^{-K}))$。展开后
\[
 e_R(f)=\mathbb E|\widehat U-X_{1/R}(f)|^2-\mathbb E F^2
                        +2\mathbb E[F X_{1/R}(f)] .
\]
第一项由原文式 (4) 为 $q_R(\int f^2+O_f(\log(2m)/m))+O_{f,K,\epsilon}(R^{-K})$。最后一项绝对值至多 $C_f q_R\chi_{2m}/m^3\le C_f q_R/m$。由于 $q_R$ 至多多项式增长，可先提高各求和余项的幂次，便得 (1)。复源取实虚部分分别相加，复协方差按 Hermitian 极化恢复。最后用 $q_R\asymp m^3/\chi_R$ 即得门槛。若沿某列 $p_m m/\log(2m)\to\infty$，(1) 还给 $e_R(f)/(q_Rp_m)\to\int|f|^2$。此处除法后任意幂余项仍消失，例如用 $b_R^2R^3\gtrsim R^{-2}$ 以及假设对 $p_m$ 的下界即可。
