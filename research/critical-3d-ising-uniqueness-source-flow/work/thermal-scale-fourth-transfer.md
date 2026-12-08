# 从同温总四点到关联长度上的单窗，再到临界原场

设三维最近邻 Ising 模型零外场，$\beta_c/2\le\beta<\beta_c$，记同温总磁化率为 $\chi$、热长度为 $\ell=\ell_\beta$，并写 $K_\beta(x_1,x_2,x_3,x_4)=-U_{4,\beta}(x_1,x_2,x_3,x_4)\ge0$。令
$$
  g_4=\frac{\sum_{y,z,w}K_\beta(0,y,z,w)}{\chi^2\ell^3}.
$$
固定非零紧支光滑正窗 $f$。在真实热长度处取 $Y_\beta=(\ell^3\chi)^{-1/2}\sum_x f(x/\ell)\sigma_x$，$B_\beta=-\kappa_4(Y_\beta)$。对所有充分大的 $\ell$ 有
$$
 c_f\frac{g_4}{[1+\log^+(1/g_4)]^9}\le B_\beta\le C_f g_4 .                 \tag{1}
$$
因此沿任一 $\beta\uparrow\beta_c$ 序列，$g_4\to0$ 当且仅当该序列在 $R=\ell$、上述同温规范下的每一枚场聚点都是高斯。任一固定正窗、任意固定 $t\ne0$ 上，$4\log E e^{tY_\beta}-\log E e^{2tY_\beta}$ 趋零就是等价检验。这里两次磁剂量均在关联长度处施加，协方差形状仍可随序列变化。[同温指数尾与各阶矩长度](near-critical-pointwise-correlation.md) · [长于热长度的白噪声展开](thermal-white-noise-length.md)

## 总四点在哪些格点构形上

以 $D$ 表示四站最大距离。任一配对 $ij|kl$ 给 $K_\beta\le2G_\beta(x_i-x_j)G_\beta(x_k-x_l)$。选直径端点 $i,j$，固定第一站后可用 $u=x_j-x_i,v=x_l-x_k,w=x_k-x_i$ 作坐标；这时 $|w|\le |u|$。因此在归一 $\chi^2\ell^3$ 下，
$$
 \frac{\sum_{y,z,w:\,D>A\ell}K_\beta(0,y,z,w)}{\chi^2\ell^3}
 \le \frac{C}{\chi\ell^3}\sum_{|u|>A\ell}(1+|u|)^3G_\beta(u)
 \le C e^{-cA}\quad (A\ge1).                                           \tag{2}
$$
最后用同温指数尾，减小指数常数吸收壳上的固定次幂。若要求某一对距离 $\le a\ell$，可用**不含此对**的任一配对。以该近对的第一站为原点，先对其它两站求和给 $2\chi^2$，再数近对的余站；对固定原第一站的相对构形总和相同，由平移换锚可见。因此任意一对过近的总贡献除以上述规范至多 $C(a+\ell^{-1})^3$。两个界均允许重复端点。

给 $Y_\beta$ 的四个因子展开求和，只保留一站的 $\ell^1$ 范数、其余以 $\|f\|_\infty$ 控制，即得 (1) 的上界。为反推，在 $f$ 的正平台内取一枚边长 $c_f\ell$ 的整数立方体 $Q$。将锚点在 $Q$ 平移并求和，所得 $|Q|\asymp_f\ell^3$ 正好补上从三个位移到四个格点的体积。当 $D\le A\ell$，三个余站各能被 $O_f((1+A)^3)$ 枚 $Q$ 的整数平移覆盖。对于固定的四枚盒，其 $K_\beta$ 总和在共同因子 $(\ell^3\chi)^{-2}$ 下至多为 $C_f B_\beta$。确实每盒指示函数可由适当平移的 $f$ 逐点支配，然后对四个正槽用四槽 Hölder；各平移的单窗四阶缺口因齐次性都等于 $B_\beta$。此 Hölder 来自零场铁磁协方差比较，对所有这里用到的逆温成立。[四槽比较及格盒支配](binder-amplitude-rigidity.md)

除去锚点重数，结合 (2) 得
$$
                 g_4\le C_f(1+A)^9 B_\beta+C e^{-cA}.
$$
取 $A=C'(1+\log^+(1/g_4))$ 使最后一项至多为 $g_4/2$，即证 (1)。反向也可取 $A$ 正比于 $1+\log^+(1/B_\beta)$。正窗的 Lee–Yang 乘积写作 $Ee^{zY}=e^{bz^2/2}\prod_j(1+s_j z^2)$，$12\sum s_j^2=B_\beta$，且 $s_j$ 由共同方差上界控制。因 $4\log(1+x)-\log(1+4x)=\int_0^x12u/[(1+u)(1+4u)]\,du$，两个剂量的上述组合与 $t^4 B_\beta$ 双边可比。Young 卷积界给所有 Schwartz 窗共同二矩上盖和紧性；若 $g_4\to0$，同一四点总和上界适用于任意正包络，逐点铁磁 Wick 上盖及正源 Lee–Yang 乘积使任意有限组实源的配分函数逼近其实际协方差的高斯值，所有混合矩亦如此。反向用一枚正窗的四阶矩及共同高阶矩可积性即可。[带号配分函数的四阶误差](thermal-white-noise-length.md)

## 回到精确临界的同一宽度

记 $\chi^c_r=\sum_{Q_r}G_c$，$A_r=\chi^c_r/r^{3/2}$，$h_\beta=\chi/\chi^c_\ell$。把 $f$ 取为题面标准正窗，$d_\ell=-\kappa_4(X_\ell^c(f))$ 为其实际临界方差规范下的四阶缺口。对每组格点逐键提高逆温至 $\beta_c$，Camia–Jiang–Newman 的 Ursell 单调性给 $K_c\ge K_\beta$。由 $b_\ell^2\asymp(\ell^3\chi_\ell^c)^{-1}$，四个槽上共同改规范便得
$$
       d_\ell\ge c h_\beta^2 B_\beta,\qquad
       A_\ell^2d_\ell\ge c B_\beta.                                    \tag{3}
$$
第二式使用同温下界 $\chi\ge c\ell^{3/2}$。于是若 $w=A_\ell^2d_\ell$，有 $g_4\le Cw[1+\log^+(1/w)]^9$。特别是加权临界四阶缺口趋零，已迫使**同一温度列的全部热长度场聚点也是高斯**，这里允许 $h_\beta$ 随温度改变。[齐温磁化率下界](near-critical-pointwise-correlation.md) · [Ursell 单调性的原文](https://arxiv.org/abs/2207.12247) · [勘误](https://arxiv.org/abs/2611.09151)

若 $g_4 h_\beta^2$ 沿某温度列有正下界，则 (1)–(3) 给真实精确临界宽度 $R=\ell_\beta$ 上的 $d_R$ 有正下界：这里 $g_4$ 有共同上界，$h_\beta\le C$ 来自 $\chi\le C\chi_\ell(\beta)\le C\chi_\ell^c$。所有这些临界宽度的场聚点都是非高斯。在 $A_\ell$ 有界的序列上，$h_\beta$ 自动有正下界，故只须检测同温 $g_4$。

还可把这个临界四点下界放到四个分离且不共面的厚窗中。设上述乘积有正下界；则 $g_4\ge\gamma>0$。由 (2) 及近对估计，先取 $A$ 大、$a$ 小，使 $a\ell\le |x_i-x_j|\le A\ell$ 的相对构形承担至少 $\gamma/2$ 的归一同温质量。在此区间，同温轴向估计及立方对称比较给 $G_\beta(z)\le C_{a,A}\chi/\ell^3$，所以每个相对构形的归一四点权至多 $C_{a,A}\ell^{-9}$。固定首点为零，另三个位移除以 $\ell$ 后组成三阶矩阵。其行列式为零的集合有零 Lebesgue 体积；取固定小的行列式绝对值阈值，按九维格点 Riemann 和计数即可去掉这条薄带而仍保留 $\gamma/4$。对紧的剩余构形作有限小盒覆盖，至少一组承受统一正份额。再把原点共同平移到固定小立方体内，所有四点落入四枚分离且保持非共面的固定宏观厚窗。从有限表中沿子列固定一组，取光滑正窗覆盖它们，经 $K_c\ge K_\beta$ 与规范因子 $h_\beta^2$，临界带号连通四点的负值在这一组窗上有严格正下界。推论保留了真实原格权重。要据此证明无条件的临界非高斯子列，仍须控制原温度列的 $g_4 h_\beta^2$。

## 热四点有正极限时的两种原格后果

若只知道 $\limsup_{\beta\uparrow\beta_c}g_4(\beta)>0$，仍有以下二择结论。或有热长度宽度上的非高斯临界体场聚点，或在 $r\to\infty$ 且 $r=o(\ell_\beta)$ 的原格宽度上，按同宽临界方差归一的**整份亚临界场趋零**。第二种情形还给出每个 $0<a<1$ 的宽度列，其正参考窗方差趋于 $a$；精确临界参考方差恒为一。这是检验小于热长度时是否保留临界场的一个直接后果。[临界规范的单窗稳定判据](thermal-variance-length.md)

取 $g_4\ge\gamma>0$ 的温度列。如果 $h_\beta$ 有正上极限，第一种情形由 (1)–(3) 已得。其余情形 $h_\beta\to0$。选最小整数 $r_\beta$ 使 $\chi^c_{r_\beta}\ge(\chi\chi_\ell^c)^{1/2}$，定倍比较使跨越阈值至多花固定因子。于是 $r_\beta\to\infty$、$r_\beta/\ell\to0$：若宽度比例在子列有正下界，两份临界盒磁化率之比也有正下界，与 $\chi^c_{r_\beta}/\chi^c_\ell\asymp\sqrt{h_\beta}\to0$ 矛盾。Young 卷积界直接给任一固定实 Schwartz 源 $v$
$$
 E_\beta |X^\beta_{r_\beta}(v)|^2
 \le b_{r_\beta}^2\chi\sum_x |v(x/r_\beta)|^2
 \le C_v\chi/\chi^c_{r_\beta}\longrightarrow0.
$$
这里的 $X^\beta_r$ 使用临界的 $b_r$。共同 Schwartz 矩界、Wick 上盖和紧性将这个收敛传至全场和全部混合矩。它同时给原来未定的规范比 $h_\beta$ 一个判据：只要排除所有 $r=o(\ell_\beta)$ 上的零场聚点，就必有 $\liminf h_\beta>0$，因此任一热四点的正上极限都能传至真实临界体场。

在相同温度列上，固定格宽时局部亚临界自由态随 $\beta\uparrow\beta_c$ 趋临界自由态，可以取一个很慢趋于无穷、仍小于 $r_\beta$ 的宽度 $s_\beta$，使原参考窗的亚临界方差趋一。对各固定温度，这一方差在实宽 $r$ 上连续，由紧支光滑窗和临界标准化的定义直接得到。至 $r_\beta$ 时它已经趋零，故中间值定理对每个 $0<a<1$ 给 $s_\beta\le r_\beta(a)\le r_\beta$，在相应晚宽上方差恰为 $a$。这些列满足 $r_\beta(a)\to\infty$、$r_\beta(a)/\ell\to0$。其任一亚临界场聚点保留这个方差，故不同 $a$ 确实给不同的极限律。哪种情形在原三维模型发生，仍取决于同温四点及规范比的实际行为。
