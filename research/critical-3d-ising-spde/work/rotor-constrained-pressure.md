# 固定磁化均值后的真实温度压力与 Binder

2026-11-30，作者推导。在相同的有限自由盒内沿温度改变磁场，让宏观磁化均值保持为 \(m\)。零场与这条曲线的压力插值差之差，可由三份磁化分布直接测得。原格热浴给它另一种读法，即对各温度下扣除最佳线性磁化分量后的热涨落作积分。独立于磁源的任意额外热系统在两种读法中都精确消去。

## 固定均值时的比热

写 \({\cal E}=\sum_{ij\in E}q_iq_j\)，\(Y=\sum_i a_i q_i\)，\(a_i\ge0\) 且并非全零。令 \(P(b,h)=\log\sum_q e^{b{\cal E}+hY}\)、\(K_b(h)=P(b,h)-P(b,0)\)、\(v_b=K_b''(0)\)。在原中心温度 \(b_0\) 把同一份 \(a\) 归一至 \(v_0=1\)。给定 \(|m|<\sum_i a_i\)，唯一的实数 \(h_b=h_b(m)\) 满足 \(K_b'(h_b)=m\)。置
\[
 I_b(m)=h_bm-K_b(h_b),\qquad P_m(b)=P(b,h_b)-h_bm .
\]
\(I_b(m)\) 也是把原磁化均值改为 \(m\) 所需的最小相对熵，最小值由真实场 \(h_bY\) 达到。由固定均值约束求导，
\[
 \begin{split}
  \partial_b h_b(m)&=
       -\,\frac{\operatorname{Cov}_{b,h_b}({\cal E},Y)}
                     {\operatorname{Var}_{b,h_b}Y},\\
  P_m'(b)&=E_{b,h_b}{\cal E},\\
  P_m''(b)&=\inf_{\lambda\in\mathbb R}
                 \operatorname{Var}_{b,h_b}({\cal E}-\lambda Y)=:C_m(b).
 \end{split}                                                              \tag{1}
\]
所以每条受约束的压力本身仍凸。对 \(b_-<b_0<b_+\) 令 \(\alpha=(b_+-b_0)/(b_+-b_-)\)，\(A_m=\alpha P_m(b_-)+(1-\alpha)P_m(b_+)-P_m(b_0)\)，\(G_\alpha(b)=\alpha(b-b_-)\) 于左段、\((1-\alpha)(b_+-b)\) 于右段。则
\[
 \begin{split}
 B_m:=A_0-A_m
    &=\alpha I_-(m)+(1-\alpha)I_+(m)-I_0(m)\\
    &=\int_{b_-}^{b_+}G_\alpha(b)[C_0(b)-C_m(b)]\,db.
 \end{split}                                                              \tag{2}
\]
第一行只需三个原物理温度的磁化分布；\(A_m,A_0\) 可以各自很大。比如加进一个与 \(Y\) 所在系统独立、温度仍为 \(b\) 的任意热系统，两项各增加相同的非负压力，\(B_m\) 精确不动。在 \(m=0\)，\(\partial_m^2 I_b(0)=1/v_b\)，因而也有逐温关系 \(\partial_m^2[C_0(b)-C_m(b)]_{m=0}=\partial_b^2(1/v_b)\)。在原硬热浴下，对 \(F_m={\cal E}-\lambda_m Y\) 选 (1) 的最小者，令 \(\mathsf P_t^{b,h_b}\) 为相同外场的平稳可逆半群、\(\mathcal D_{b,h_b}\) 为其 Dirichlet 型，则
\[
 C_m(b)=2\int_0^\infty
       \mathcal D_{b,h_b}(\mathsf P_t^{b,h_b}F_m,\mathsf P_t^{b,h_b}F_m)\,dt .
                                                                            \tag{3}
\]
这由对半群后方差求导、用有限图遍历性积分得到。取一枚固定物理时钟也成立。\(C_0-C_m\) 是两种实际能量弛豫积分的差，(1)–(3) 均未要求其逐温非负。

## 可反演的磁化检验

写 \(d=3-\mu_{b_0}Y^4\)，\(\Delta=\alpha/v_-+(1-\alpha)/v_+-1\)。端点均为零场铁磁原模型，Lee–Yang 的高斯上盖给 \(I_\pm(m)\ge m^2/(2v_\pm)\)。中心的磁压导数还有下界
\[
                 K_0'(h)\ge \frac{h}{1+dh^2/6}\qquad(h\ge0).
\]
这是[正源 Lee–Yang 乘积的导数估计](rotor-bridge-pressure.md)。在 \(0\le d m^2\le3/2\)，取 \(s=\sqrt{1-2dm^2/3}\)。正向反解较小根并用 \(K_0'\) 单调，得
\[
 h_{b_0}(m)\le {2m\over 1+s},\qquad
 {m^2\over2}\le I_0(m)
    \le {3\over d}\left[1-s+\log{1+s\over2}\right]
    \le {m^2\over2}+c_*d m^4,\qquad c_*=1-\tfrac43\log 2 .               \tag{4}
\]
取 \(d=0\) 的连续延拓。确实 \(I_0'(m)=h_{b_0}(m)\)；积分第一式就给对数式。上界的导数超出 \(m\) 的量为 \(2dm^3/[3(1+s)^2]\)。积分后再除以 \(dm^4\)，在 \(dm^2\in[0,3/2]\) 单调，右端常数即在 \(dm^2=3/2\) 取得。磁化支撑足以覆盖该区间，因为对 \(K_0'\) 的上式下界在 \(h=\sqrt{6/d}\) 已达到 \(\sqrt{3/(2d)}\)。

对任意 \(0<m<\sum_i a_i\)，将 (4) 与 (2) 配合给出完全有限图的不等式
\[
 \boxed{\displaystyle
 d\ \ge\ \min\left\{\frac{3}{2m^2},
       \frac{\big[\tfrac12 m^2\Delta - B_m\big]_+}{c_*m^4}\right\}.        \tag{5}
\]
高于 (4) 的试验区间时第一项已成立，其余情形直接由 (2) 的第一行。也可按实测数值使用 (4) 的完整对数式反解。对于任意给定 \(m\)，若 \(\tfrac12m^2\Delta-B_m\) 在一串增长自由盒上维持严格正下界，则原 Binder 有正子列。测量时应使用同样的源和中心方差；未归一时以 \(Y/\sqrt{v_0}\) 与 \(m/\sqrt{v_0}\) 同时替换。有限自由盒传回无限自由态的方差与正核条件见[原探针的温度检验](rotor-bridge-pressure.md)。

例如在归一中心上 \(\Delta\ge\delta>0,\ d\to0\) 时，选择 \(m^2=k/d\)，其中 \(0<k<\min(3/2,\delta/(2c_*))\)。则在这批随尺度增长的均值上必须有 \(B_m\ge (k\delta/2-c_*k^2)/d\)。这对 (2) 中的**相减余热**提出发散要求。\(m\) 固定时的必要条件则可直接在原三温磁化样本中求得。对于平源 \(a_i\asymp (R^3\chi_R)^{-1/2}\)，由原硬自旋下界 \(d\gtrsim\chi_R/R^3\) 以及 (4)，上述中心试验只用每格 \(O(1/\chi_R)\) 的外场。关于两个端点所需的调磁场幅度，(5) 使用其原磁化分布给出的实际值。

还有一个直接的诊断。令 \(D_b(m)=I_b(m)-m^2/(2v_b)\ge0\)，则实测判别量精确为
\[
 \tfrac12 m^2\Delta-B_m
       =D_0(m)-\alpha D_-(m)-(1-\alpha)D_+(m).                            \tag{6}
\]
(5) 需要中心的非二次磁响应大于两端同一均值的凸组合。只见 \(B_m/A_0\) 很小或磁方差在热端大幅下降都不足以判断 (6) 的正负。原热浴真实大小上的这一有向超额仍待控制。
