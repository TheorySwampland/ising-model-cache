# 磁点的变分试探

沿用[自由柱的磁响应](cylinder-resolvent.md)的 $T,v,z=e^{-1/R}$。这里对给定实际矩阵处理纵向传播，另在临界全格上估计一个自然的试探空间能保留多少响应。

## 有相对误差的短程传播

设 $C_m$ 为第一类 Chebyshev 多项式。取
$$
 r_m(x)=\frac{C_m(2x-1)}{C_m(2/z-1)},\qquad
 P_{m-1}(x)=\frac{1-r_m(x)}{1-zx},\qquad
 \varepsilon_m=\frac{1}{\cosh(m\,\operatorname{arcosh}(2/z-1))}.
$$
分子在 $1/z$ 为零，故 $P_{m-1}$ 是次数至多 $m-1$ 的多项式。对 $[0,1]$ 上每个谱点均有 $|r_m|\le\varepsilon_m$。由正谱直接积分，
$$
 (1-\varepsilon_m)^2 S_{W,b}(R)
 \le \|P_{m-1}(T)v\|^2
 \le (1+\varepsilon_m)^2 S_{W,b}(R).                       \tag{1}
$$
这是保留原磁点和实际谱权的相对控制。中间的平方范数只需 $q_{W,b}(k)$ 的 $0\le k\le 2m-2$ 阶矩。因 $\operatorname{arcosh}(2e^{1/R}-1)\asymp R^{-1/2}$，可取 $m=\lceil C\sqrt R\log(2+\log R)\rceil$，使 $\varepsilon_m\le C'(1+\log R)^{-2}$。结合自由柱及亚临界改键的比较 (3)，两次近似在每个二幂区间的相对费用仍可求和。$m$ 是纵向传递的深度，横截面上的底态与短磁矩仍来自强耦合 Ising 模型。

也可将 $T$ 正交压至 $v,Tv,\ldots,T^{m-1}v$ 张成的空间，用以 $v$ 开始的正交多项式基得到三对角 Jacobi 矩阵。其 $v$ 谱测度是 $m$ 点 Gauss 求积，对次数至多 $2m-1$ 精确。若空间提前停止增长，就是精确不变空间。否则应用 (1) 于两份正谱并使用 $P_{m-1}^2$ 的共同积分，两个平方预解式之比夹在 $[(1-\varepsilon_m)^2/(1+\varepsilon_m)^2,(1+\varepsilon_m)^2/(1-\varepsilon_m)^2]$ 中。压缩值还是单边下界，因为原函数 $(1-zx)^{-2}$ 的 $2m$ 阶导数为正，Gauss 节点上的 Hermite 插值余项非负。以上均为精确算术陈述；由带误差的原始矩重建 Jacobi 系数另有条件数。

这个深度有实际代价。若要求对所有 $x\in[0,1]$ 都相对逼近 $(1-zx)^{-2}$，允许有符号系数时，剩余 $1-(1-zx)^2P(x)$ 在 $1/z$ 取一。Chebyshev 的区间外极值性质给它的一致范数至少为 $1/C_{\deg P+2}(2/z-1)$。因此固定小相对误差需要 $\deg P\gtrsim\sqrt R$。若强制 $P$ 的单项式系数非负，取 $x_0=1-(1-z)/z$，有 $P(x_0)/P(1)\ge x_0^{\deg P}$，而原函数的相同比值为 $1/4$。即便只求固定小误差，此时也需要 $\deg P\gtrsim R$。这两个必要条件针对逐谱点的一致逼近。原 Ising 谱是否允许更短深度，要用其额外性质。

## 原格单层线性磁化能提取的响应

在全格临界态的轴向转移表示中写 $T_\infty$ 为单位步、$v_x$ 为横截面点 $x\in\mathbb Z^2$ 的自旋向量，$v=v_0$。对 $s=e^{-1/R}$，有
$$
 S(R)=\sup_F\frac{|\langle v,F\rangle|^2}
                       {\|(I-sT_\infty)F\|^2}.
$$
这是 Cauchy–Schwarz 等号公式，完全空间中可取 $F=(I-sT_\infty)^{-2}v$。[全格转移表示，命题 5.3](https://arxiv.org/html/1912.07973v4#S5.SS3)

若 $p_*>4/3$，则把试探约束为一个时间片上的任意线性自旋和 $F_h=\sum_x h_xv_x$ 后，
$$
 \sup_{R\ge2}\sup_{h\ne0}
       \frac{|\langle v,F_h\rangle|^2}{\|(I-sT_\infty)F_h\|^2}
       <\infty .                                                 \tag{2}
$$
这里 $h$ 遍历所有有限支撑系数（以及相应闭包），可随 $R$ 调整。完整 $S(R)\gtrsim\sqrt R$，所以在仍须排除的 $p_*=3/2$ 分支，这一试探空间所能取得的份额至多为 $O(R^{-1/2})$。

证明用二维横向 Fourier 变换，取归一化 Haar 测度。记 $a,b_s,d_s$ 为 $I,I-sT_\infty,(I-sT_\infty)^2$ 在单层自旋向量上的谱密度，即相应二次型在 $h$ 上的 Fourier 乘子。取 $4/3<p'<p_*$，MMS 给 $G((0,x))\le C(1+|x|)^{-p'}$，故此序列在二维属于 $\ell^{3/2}$，由 Hausdorff–Young，$a\in L^3$。另外两份谱测度由正常数倍的原谱测度支配，因而也有密度。$a d_s\ge b_s^2$ 是 $F_h$ 和 $(I-sT_\infty)F_h$ 的二乘二 Gram 谱矩阵半正定的逐动量形式。

存在与 $s\in[e^{-1/2},1)$ 无关的 $c>0$ 使 $b_s\ge c$。事实上 $\langle F_h,(I-T_\infty)F_h\rangle=\tfrac12 E|F_h(0)-F_h(1)|^2$，其中括号内为两个时间片上的实际磁化。固定时间零，选择承载至少一半 $\sum |h_x|^2$ 的横向棋盘颜色。给定所有其余自旋，该颜色上的点相互条件独立，各点的条件方差至少为 $\operatorname{sech}^2(6\beta_c)$。总方差给出上述二次型至少 $c\sum |h_x|^2$。再用 $I-sT_\infty=(1-s)I+s(I-T_\infty)$。最后由加权 Cauchy–Schwarz，
$$
 |\langle v,F_h\rangle|^2
 \le \left(\int a^2/d_s\right)\int d_s|\widehat h|^2
 \le c^{-2}\!\left(\int a^3\right)\|(I-sT_\infty)F_h\|^2 .
$$
这证明 (2)。有限能给一次差的下界，正谱将它传给平方差的分母，正是线性试探损失响应的位置。(1) 通过保留纵向传播绕过这项限制。仍需在有限柱内用这些磁源下估完整变分值，或比较不同柱宽的短磁矩，以确定指数与固定振幅。
