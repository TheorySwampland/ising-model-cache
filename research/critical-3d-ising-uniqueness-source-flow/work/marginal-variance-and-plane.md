# 有界体磁化率振幅的前史与尖锐平面

在原三维最近邻临界自由态，记 $G(z)=E\sigma_0\sigma_z$、$q(k)=G(ke_1)$、$\chi_R=\sum_{Q_R}G$、$a_R=\chi_R/R^{3/2}$、$J_R=\sum_{k=0}^{\lfloor R\rfloor}(1+k)q(k)$。$b_R=b(1/R)$ 始终是题面固定体窗的方差归一。下列结论使用相邻单元[折叠壳定理 (1)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)及其关于有界 $J_R/\sqrt R$ 的全场识别，继承该仓内证明的复核状态。只由已发表的原格折叠不等式所得的指数限制见[磁化率升降区间](folded-susceptibility-excursion.md)。

**只要 $\liminf a_R<\infty$，题面的方差归一磁化场就有连续统多枚协方差不同的子列极限。** 这个条件包括有界的正下极限。更强地，取任意 $A>0$，在趋于无穷且满足 $a_R\le A$ 的全部宽度上，对每个 $s>1$ 均有
$$
 \sup_{1\le r\le R}\frac{\chi_r}{\chi_R}(R/r)^s\longrightarrow\infty .
 \tag{1}
$$
所以每条满足 $\chi_r/\chi_R\le C(r/R)^s$ 直到格距一的实际记录列（某个固定 $s>1$）均有 $a_R\to\infty$。若协方差唯一，则临界纯幂规范 $R^{-9/4}\sum_x\psi(x/R)\sigma_x$ 在任一趋晚实宽列上均不紧。该模型的 $a_R$ 是否趋于无穷仍未知。

## 已有壳定理怎样限制过去

MMS 给 $q(k)\le C\chi_k/(1+k)^3$ 及 $\sum_{k\le R}(1+k)^2q(k)\le C\chi_R$；固定倍数的盒长可用滑动红外吸收。给定 $0<\delta<1$，大 $R$ 有
$$
 0\le J_R-J_{\delta R}\le C\chi_R/(\delta R).
$$
若 $a_R\le A$ 的趋晚宽度无界，则存在与 $A$ 无关的 $c>0$ 使
$$
 \lim_{\delta\downarrow0}\liminf_{R\to\infty,\ a_R\le A}
                     J_{\delta R}/\sqrt R\ \ge c/A.                 \tag{2}
$$
事实上对每个固定 $\delta$，若内层下极限有限，取达到它的一列。上面的环差估计给该列 $J_R/\sqrt R$ 有界，界可依赖 $\delta$。已有壳定理在进一步子列给
$$
 J_{tR}/\sqrt R\to\zeta+\lambda t\quad(t>0),\qquad
 R^{3/2}q(\lfloor R\rfloor)\to\lambda,\qquad \lambda\zeta\ge c.
$$
$\lambda\le CA$ 由 MMS 直接给出，故 $\zeta\ge c'/A$ 与所选子列和 $\delta$ 无关；对实宽经过整数部分不改变该论证。内层下极限无穷时 (2) 自然成立。

若 (1) 对某个 $s>1$ 有有界子列，按二幂壳估计 $J_u\le C\sum_{2^j\le u}\chi_{2^j}/2^j$（含末个常比半径），便有 $J_{\delta R}\le C_s(\chi_R/R)\delta^{s-1}$，其中常数还依赖假设的历史上界。这与 (2) 矛盾。令 $p_-,p_+$ 为所有趋晚且趋长对数区间上 $\log\chi$ 的最小与最大平均斜率。若 $p_->1$，取 $1<s<p_-$，足够晚且足够长的每一段斜率均超过 $s$；有限初段、定长短段用单调性及固定倍界吸收，从而全实宽均有 (1) 左端的共同上界。因此 $\liminf a_R<\infty$ 强制 $p_-\le1$，而 $p_+\ge\limsup\log\chi_R/\log R\ge3/2$。已有[支撑动量切线定理 (2)](supporting-momentum-tangent.md)为区间中的不同斜率给不同协方差，以及实现这些协方差的原场子列。

最后，纯幂窗的方差与 $a_R$ 可比。若协方差唯一，上段迫使这个方差趋无穷；原 Wick 四矩上盖及对平方的 Paley–Zygmund 不等式使其超出半个标准差的概率有共同正下界。这就排除了任何紧子列。

更完整地，令 $v_0=\liminf R^{-9/2}b_R^{-2}$，允许其为零或无穷。壳定理的[全截止磁化率平均 (7)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)给 $\limsup a_R=\infty$，因而实际纯幂窗方差也有无穷上极限。若 $v_0<\infty$，其**全部可达有限方差**恰为 $[v_0,\infty)$：下端由下极限序列实现，内部每个值由光滑窗在实半径的连续性无限次穿过。在每个这样的宽度列上再取方差归一场聚点；$a_R$ 有界，由[有界振幅的高斯判据 (5)](../../critical-3d-ising-lorentzian/work/marginal-current-tree.md)，所得纯幂场聚点也为高斯（方差零对应零场），同列全部固定混合矩收敛。逆向地，紧子列的参考窗方差由上述四矩及 Paley–Zygmund 一致有界，故**每一枚**这套纯幂规范下的紧子列极限均属高斯。若 $v_0=\infty$，则无紧子列。这样区分了纯幂系数与题面的逐宽方差归一，二者的唯一性问题不同。

## 平面内哪些波动只留在原点

固定坐标平面 $x_i=t$，把平面测试写作
$$
 T_R^i(t,f)=b_R R\sum_{u\in\mathbb Z^2} f(u/R)\sigma_{(u,\lfloor tR\rfloor)_i},
 \qquad \pi_R=b_R^2R^4\sum_{u\in\mathbb Z^2}G((u,0))\delta_{u/R}.
$$
$\pi_R$ 是平面位移的二点测度。MMS 和平面壳计数给 $cJ_r\le\sum_{|u|_\infty\le r}G((u,0))\le CJ_r$。因 $b_R^2R^4\asymp R/\chi_R$，(2) 使 $\lim_{\delta\downarrow0}\liminf_{R\to\infty,\ a_R\le A}\pi_R(Q_\delta)\ge c/A^2$。另一方面在每个固定平面环 $0<\delta\le|u|_\infty/R\le D$ 上有与 $R$ 无关的总质量上盖 $C_{\delta,D}$。这是因为每个二点至多 $C_{\delta,D}\chi_R/R^3$，环有 $O_D(R^2)$ 个站。

对任一 $a_R\le A$ 的趋晚子列，进一步取 $J_R/\sqrt R$ 在扩充半轴中收敛。有限极限时，已有壳定理识别体极限为无质量 GFF，并在进一步子列上把每一尖锐平面识别为它的通常迹加上独立的正强度平面白噪声。当 $J_R/\sqrt R\to\infty$ 时，结论不同。取一个固定平面光滑窗 $g\ge0$、$\int g^2=1$，记 $v_R^2=\operatorname{Var} T_R^i(t,g)$。这与层高及方向无关。此时 $v_R\to\infty$，对任何固定有限组**不同**坐标平面，
$$
       \big(X_{1/R},\ (T_R^i(t,\cdot)/v_R)_{(i,t)}\big)
          \ \Longrightarrow\ \big(X,\ (W_{i,t})_{(i,t)}\big)          \tag{3}
$$
沿每条收敛到体场 $X$ 的子列成立，按任意固定有限组光滑测试及所有混合矩理解。各 $W$ 为单位二维白噪声，彼此独立且独立于体场。这里 $X$ 的高斯性用相邻单元[改进四点树图 (5)](../../critical-3d-ising-lorentzian/work/marginal-current-tree.md)，不需认定它的协方差。若 $a_R\to0$，原格折叠的 $\chi_R J_R\ge cR^2$ 已保证进入发散分支。

为证 (3)，$\pi_R(Q_1)\asymp b_R^2R^4J_R\to\infty$。用一个非零窗 $g$ 的方差作分母与用 $\pi_R(Q_1)$ 等价，且实际有 $v_R^2/\pi_R(Q_1)\to1$。对每个位移 $u$，窗的离散自卷积 $R^{-2}\sum_x g(x/R)g((x+u)/R)$ 在紧位移区一致逼近连续自卷积，在原点值为一。固定环费用有界，故先在 $Q_\delta$ 以连续模估计，再令 $\delta\downarrow0$ 即得。于是 $\pi_R/v_R^2$ 弱局部趋于 $\delta_0$，任意平面测试对的极限为内积。不同平行平面有正宏观法向间距，未经 $v_R$ 相除的交叉二点至多 $C b_R^2 R^6\chi_R/R^3=O(1)$。不同法向时，每个位移在紧窗内至多 $O(R)$ 对起点，故交叉项至多 $C b_R^2 R^3\chi_{CR}=O(1)$。一体一面每个位移至多 $O(R^2)$ 对，也有后一个上界。自归一化遂使这些交叉二点全部趋零。

在同一平面取四个非负端，考虑乘上平面归一化权 $(b_R R/v_R)^4$ 后的负截断四点测度。格点逐项的四端开关使它非负，且由**任一**配对的两个二点测度乘积的两倍上盖。在任一紧窗上这些两点乘积测度的极限分别支撑在所选的两条配对对角集。因此四点缺口的任一聚点支撑在三个配对支撑的交，即四端完全重合处；而任一个上盖的极限在这里都给零质量，因为其两个自由平面坐标有 Lebesgue 密度。故平面的所有四点缺口趋零，含重复站。对有限组体、面分别取非负光滑包络，体四点缺口也趋零。由[四槽 Hölder 界 (3)](scale-averaged-fourth-response.md)每个混合四点缺口趋零。正线性组合用原 Ising 的四点高斯判据，随后极化、以正窗之差处理带号测试，即得联合高斯和全部固定混合矩；交叉二点消失给 (3) 的独立性。此分支放大平面自身的标准差以前，任何非零固定平滑平面窗的方差都发散。

更一般的[全尺度平面判据](sharp-plane-scale-criterion.md)表明，只要 $RJ_R/\chi_R\to\infty$，自归一平面就独立于任何同时取得的体场极限，包括可能的非高斯体场；相应证明只用原格关联。
