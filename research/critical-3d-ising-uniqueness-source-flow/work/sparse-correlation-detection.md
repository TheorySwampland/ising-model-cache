# 稀疏读取多少枚自旋可以发现临界相关

令 $D_R$ 为边长与 $R$ 同阶的原格立方，$M=|D_R|$。在其中均匀、不放回抽 $n$ 个位置 $I$，读数保留位置和自旋。比较三维临界无限自由态 $P$ 与独立公平自旋律 $Q$，两边用相同选点机制。写
$$
 G(x)=E_P\sigma_0\sigma_x,\quad B_R=\sum_{|x|_\infty\le R}G(x)^2,\quad
 \chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
 n_c(R)=\sqrt{M/B_R},\quad a=n/n_c(R).
$$
这项实验的判别阈值是 $n_c(R)$。当 $a\to0$，两份联合记录的总变差趋零；当 $a\to\infty$，总变差趋一。$a$ 在任一固定的正有限区间时，总变差有一致正下界。更具体地，低预算有 $d_{\rm TV}\le C a$，高预算可使两类错误均至多 $C a^{-2/5}$。总变差等于在选点上取平均的条件总变差，故两个端点结论也对概率趋一的冻结点集成立。选择位置必须服从上述均匀取样规则。

相比之下，以相同辨别优势区分零场与一枚固定非零宏观参考磁源所需的读数量级是 $n_h(R)=M/\chi_R$。[带场检验的最小读数](spin-query-budget.md) 二者比值为
$$
             n_c(R)/n_h(R)=\chi_R/\sqrt{M B_R}.                      \tag{1}
$$
在边际 $\limsup\log\chi_R/\log R=3/2$，这个比值在自然密度一的二幂尺度上趋零，见末节。

## 任意固定点图上的弱相关上界

固定 $I$。在公平符号上，真实边缘密度 $L$ 的 Walsh 系数是相应标记集合的自旋矩。令 $A_{xy}=G(x-y)$ 于 $x\ne y\in I$，对角置零，$E_I=\sum_{x<y} A_{xy}^2$。二阶 Walsh 质量恰为 $E_I$。对 $2j$ 个不同标记，原矩非负且以全部 Wick 配对和上盖。先保留标记互异，再将两个配对的乘积对标记求和。取消互异限制只增大结果；每两配对的并图是若干偶循环，每个长度 $2l$ 的循环给 $\operatorname{tr} A^{2l}\le\|A\|_{\rm HS}^{2l}$。因此
$$
 \sum_{|S|=2j} E_P[\sigma_S]^2
 \le \frac{[(2j-1)!!]^2}{(2j)!}\|A\|_{\rm HS}^{2j}
 \le (2E_I)^j .
$$
当 $E_I\le1/4$，$\chi^2(P^I\Vert Q^I)=E_I+O(E_I^2)$；所有 $I$ 于是有 $d_{\rm TV}(P^I,Q^I)\le C\sqrt{E_I}$。原格盒中不含对角的二点平方和与 $MB_R$ 可比。上盖由固定倍径行和，下盖在内层取距离至多小固定比例 $R$ 的点对；MMS 逐壳比较给 $B_{2R}\le C B_R$，近邻项可吸收对角的一。故 $E_{\rm pos} E_I\asymp a^2$（$n\ge2$），Jensen 给所需上界。[逐标记配对上盖](../input/foundation.md) · [轴向与盒磁化率比较](relative-momentum-profile.md)

## 不给全格磁化预设密度的强检验

在共同记录上使用 $T=\sum_{x<y\in I}G(x-y)\sigma_x\sigma_y$。零假设下条件方差为 $E_I$、均值零；原态下条件均值为 $E_I$。原态条件方差以 $C\operatorname{tr}[A^2(I_{\rm id}+A)^2]$ 上盖。这里 $I_{\rm id}$ 是单位矩阵，$I_{\rm id}+A$ 是原协方差；对二次型展开，负四阶累积量可逐项丢去。写 $\theta=n/M$，$b=\theta\chi_R$，则
$$
 \operatorname{Var}_{P,\rm pos} T\le C a^2(1+b)^2,\qquad
 \operatorname{Var}_{Q,\rm pos} T\le C a^2 .                         \tag{2}
$$
细看四步迹。整盒零对角矩阵的行和至多 $C\chi_R$，行平方和至多 $CB_R$。四点互异时，全迹至多 $CM B_R\chi_R^2$，乘四点同被取中的上界 $\theta^4$。三点时有一次对顶重合，整盒至多 $CM B_R^2$ 乘 $\theta^3$；两点时至多 $CM B_R$ 乘 $\theta^2$。三步迹只有三点，至多 $CM B_R\chi_R$ 乘 $\theta^3$。这些界连同二步迹、$B_R\le\chi_R$ 即控条件方差。另须支付条件均值 $E_I$ 的选点方差。互不相交两点对的入选指示协方差非正，重叠点对及相同点对的总贡献分别至多 $C\theta^3 M B_R^2$ 和 $C\theta^2 M B_R$。这证得 (2)。

两均值相隔 $\asymp a^2$，中间阈值的两类错误均为 $O((1+b)^2/a^2)$。当 $a$ 在正有限区间，这还给一致辨别优势：$b\le C a$ 由 Cauchy–Schwarz，将两均值差写成两平方根密度差的内积，得 $1-\int\sqrt{dP^I_{\rm joint}dQ^I_{\rm joint}}\ge c\,a^4/[\operatorname{Var}_P T+\operatorname{Var}_Q T+a^4]$，其中 joint 包含选点。对于 $a\gg1$、$b\le a^{4/5}$，直接用前述阈值即够。

若 $b>a^{4/5}$，大矩阵可能有强的长波模。改用多枚小盒。设 $k=\lfloor b^{1/4}\rfloor$，在原盒内按规则格排出 $k^3$ 枚相同的、边长 $r\asymp R/k$ 的不交立方。记 $V_r=\operatorname{Var}_P\sum_{D_r}\sigma_x\asymp r^3\chi_r$，$Z_j$ 为各盒按 $\sqrt{V_r}$ 除过的真总数，$\widehat Z_j$ 则在盒内只取选中自旋之和再除以 $\theta\sqrt{V_r}$。各盒内部剩余站数不需测量。对真实态
$$
 E_{\rm pos,P}(\widehat Z_j-Z_j)^2\le C/(\theta\chi_r),\qquad
 E_{\rm pos,Q}\widehat Z_j^2\le C/(\theta\chi_r).
$$
首式是有限总体不放回估计的方差（对原自旋条件化），其次为独立符号的二矩。滑动比给 $\theta\chi_r\ge c b/k^2$；$b\lesssim R^2$ 保证所用 $r$ 足够大。若两盒格编号相距 $l$，用 $G(x)\le C\chi_{|x|_\infty}/|x|_\infty^3$ 与滑动比得 $E_P Z_i Z_j\le C/(1+l)$，近盒用 Cauchy–Schwarz。四点配对上盖给 $\operatorname{Cov}_P(Z_i^2,Z_j^2)\le2(E_P Z_iZ_j)^2$，故
$$
 E_P\left(k^{-3}\sum_j Z_j^2-1\right)^2\le C k^{-2}.
$$
在原态下，以概率 $1-O(k^{-2}+k^2/b)$，真实向量在平均平方范数下接近单位长度，而估计误差的该范数小于 $1/4$（真实长度只须大于 $3/4$）。独立态下，所估向量的平均平方趋零，超过固定阈值的概率为 $O(k^2/b)$。以平均平方的固定中间阈值检验，例如 $1/8$，两类错误均为 $O(b^{-1/2})$。结合两段即得所列高预算速度。[滑动比及跨窗行和](scale-averaged-fourth-response.md)

## 边际时两个原格读数预算分开

假设 $P_*=\limsup\log\chi_R/\log R=3/2$。MMS 给 $G(x)\lesssim_\epsilon |x|_\infty^{-3/2+\epsilon}$，故 $\log B_{2^J}=o(J)$。若某个 $R=2^j$ 的 (1) 至少为 $\delta>0$，则由内盒 Cauchy–Schwarz 可取只依赖 $\delta$ 的整数 $L$ 使 $\chi_{R/2^L}\le\chi_R/2$。于是环层中二点和至少 $\chi_R/2$，同一环层的平方和至少为 $c\delta^2 B_R$。所以 $\log B_R-\log B_{R/2^L}\ge c_\delta$。对所有 $L\le j\le J$ 求和，只付 $L\log B_{2^J}$，故这类宽度个数为 $o(J)$。逐级对 $\delta=1,1/2,\ldots$ 作对角选取，得到密度一的共同尺度集合，(1) 在其上趋零。在这些尺度上可使均匀点读数已以趋一概率检出原有临界相关，而相同读数预算对固定宏观磁源的区分优势仍趋零。这个尺度分离使用原格的泡积分和磁化率，不要求二点有纯幂振幅。
