# 一个齐次磁化读数给同宽临界四点下界

取三维最近邻模型的原临界零场无限自由态。正参考窗 $\psi$ 取非零非负紧支光滑，$X_R=b_R\sum_x\psi(x/R)\sigma_x$ 以实际方差一归一。记 $d_R=3-E X_R^4$、$D_R=R^3 b_R$。令 $m(H)=\langle\sigma_0\rangle_{H\mathbf1}$ 为同一临界逆温下真实的无限体积齐次磁化。固定 $1<p<p_-$，则在所有充分晚实宽 $R$、所有 $\lambda>0$ 有
$$
 d_R\ \ge\ c_p\lambda^{-2}
 \left(1+\frac{D_R m(\lambda b_R)}{\lambda}\right)^{-(9-p)/p}.           \tag{1}
$$
常数可依参考窗。在任一固定 $\lambda>0$，若 $D_Rm(\lambda b_R)$ 沿某列有界，该列的**每个原零场切线均非高斯**。反过来，只要同列有 $d_R\to0$，每个固定正剂量都迫使
$$
          D_R m(\lambda b_R)\ \ge\ c_{p,\lambda}d_R^{-p/(9-p)}
$$
于充分晚宽度成立。这一结论比较同一模型的有限窗和无限均匀磁化；没有给齐次磁场预设临界指数。

## 在相同物理磁场中放宽磁窗

设 $S=nR$，$n\ge1$ 为待选整数，$s=\lambda b_R/(\|\psi\|_\infty b_S)$。记 $\Lambda_S(s)=\log E e^{sX_S}$。此有限源在每个原格站的强度至多为 $\lambda b_R$，于是由磁化单调性
$$
 \Lambda_S(s)\le s\Lambda'_S(s)
          \le C_\psi s D_S m(\lambda b_R).
$$
另一方面，正源 Lee–Yang 乘积和 $u-\log(1+u)\le u^2/2$ 对全部 $s$ 给
$$
 s^2/2-d_S s^4/24\le\Lambda_S(s).
$$
利用 $D_S b_S\asymp1/\chi_S^c$ 及 $D_R b_R\asymp1/\chi_R^c$，上、下界合并后有
$$
 \frac12-\frac{d_S s^2}{24}\le
       C\frac{D_Rm(\lambda b_R)}{\lambda}\frac{\chi_R^c}{\chi_S^c}
 \le C_p\frac{D_Rm(\lambda b_R)}{\lambda}n^{-p}.
$$
这里使用临界原格的滑动磁化率增长；$n$ 可以随模型读数无界增长。[全宽磁化率比较](separator-scale-rigidity.md) 取 $n$ 为足够大的常数乘 $(1+D_Rm(\lambda b_R)/\lambda)^{1/p}$ 后向上取整，使右端至多 $1/4$。于是 $d_S\ge c_\psi\lambda^{-2}(b_S/b_R)^2$。

把 $S$ 窗的未归一权以 $O_\psi(n^3)$ 个 $R$ 窗的格平移乘固定常数从上覆盖。在铁磁 $-U_4$ 的四槽求和中使用正核及四槽 Hölder，每一组平移窗的归一四点读数均至多为 $d_R$。因此
$$
 d_S\le C_\psi n^{12}(b_S/b_R)^4 d_R .
$$
由 $(b_R/b_S)^2\asymp n^3\chi_S^c/\chi_R^c$，得 $d_R\ge c\lambda^{-2} n^{-9}\chi_S^c/\chi_R^c\ge c_p\lambda^{-2}n^{p-9}$，代回所选整数即为 (1)。其核心代价是用同一个真正的齐次磁化同时控制一个较宽磁窗，再将宽窗的四点增益传回原宽。[原格四槽比较](binder-amplitude-rigidity.md)

## 零场与非零场的共同尺度选择

此前的偶磁响应比较说明，若在 $H_R=\lambda b_R$ 的原均匀场中乘一个全局独立公平符号后，变动实宽的带场律紧且仅有有限个聚点，则原零场全实宽极限唯一。紧性同时迫使 $D_Rm(H_R)$ 有界。因而在此条件下，所选的唯一原场具有严格正的四阶缺口。若只知道带场观测沿某一列紧，则这一列已排除一切高斯零场聚点。[有限个偶磁场聚点与全尺度唯一性](even-magnetic-slice.md)

还可把齐次场按实测均值校准：固定 $L>0$，取 $H_R$ 使 $D_Rm(H_R)=L$，令 $\lambda_R=H_R/b_R$。在 $d_R\to0$ 的序列上，每个固定 $\lambda>0$ 由 (1) 都有 $D_Rm(\lambda b_R)\to\infty$，故 $\lambda_R\to0$。这时 (1) 进一步给
$$
       H_R/b_R\ \le\ C_{p,L}d_R^{p/(9-3p)} .
$$
所以若原格进入弱四阶缺口区间，将齐次磁化保持在有限非零宏观量所需的剂量要相应减小。是否有预定固定剂量使 $D_Rm(\lambda b_R)$ 在无穷多个原宽上有界，仍须估计实际的临界等温线。
