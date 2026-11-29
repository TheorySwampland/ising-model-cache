# 沿磁腿的桥序控制实时间响应的重复计数

沿用[原自由盒中的跨层桥接触](pivotal-blue-contact.md)。$h=h_R$，$A_R=R^{3/2}h$，$B=B_R$，$j=EZ$ 是一条红磁腿的桥端点落入另一条蓝增广磁腿的次数期望。以 $\mathcal D_R$ 表示[同一组四枚分离圆盘的 Wick 减除延迟响应](separated-retarded-bound.md)。在每个充分大的原 SQ 尺度有

$$
\mathcal D_R\ \ge\ c\,\mathbb P(Z>0)
\ \ge\ \frac{c j}{B[1+\log_+(A_R^2/j)]}
\ \ge\ \frac{c' A_R^2}{B^2(1+\log B)} . \tag{1}
$$

其中 $\log_+x=\max(0,\log x)$。只标记真实红磁腿上的桥使加权重复次数有指数矩；按真实命中率取条件均值仅付一个对数。下面的桥序估计只使用有限图的成对二点函数。

## 切掉指定顺序的桥

在任意有限自由铁磁图 $H$ 按两枚非负磁源 $A,B$ 抽一条带源电流和独立真空，两标记间的桥按 $a$ 到 $b$ 有唯一次序。在给定不同的 $g_1,\ldots,g_k$ 中指定这个相对次序，并指定每条桥的穿越方向 $l_i\to r_i$。设 $s_g=\sinh J_g\cosh J_g$。若 $C_{AB}>0$，上述事件的概率至多

$$
\frac{\prod_i s_{g_i}}{C_{AB}}\,
F_A(l_1)\left(\prod_{i=1}^{k-1}G_H(r_i,l_{i+1})\right)F_B(r_k). \tag{2}
$$

先切去 $g_1$ 的全部单位，交换含 $b$ 的完整分量两色。恰得[双桥分解](second-current-bridge.md)中 $A\to l_1$ 在前、$r_1\to B$ 在后的记录。先抽出前分量 $K_1$，其未归一化律为 $F_A(l_1)Q_{l_1}^A$，切键的权重为 $s_{g_1}$。为原相对次序，还须 $r_1,g_2,\ldots,g_k$ 留在补图中，余下标记桥依指定次序出现在补图的 $r_1,B$ 电流加真空试验中。剩余磁腿的分母由它的未归一化权重相消。重复此步，逐次删除前分量，到最后只剩 $G_{H'}(r_k,B)$。用自由域单调性将每步二点或末端磁腿从上换回 $H$，放宽留在补图的指示函数，得 (2)。其间允许出现任意其他未指定的桥。相邻桥共端点时中间二点 $G_H(x,x)=1$，论证照用。

## 固定一条桥后的指数矩

回到固定宽度比的临界盒。对键 $e,f$ 写 $k(e,f)=\sum_{v\in e,w\in f}G(v-w)$，$G$ 取无限自由态，$0\le k\le4$。有

$$
\sup_{e,e'}\sum_{f\subset\Gamma}k(e,f)k(e',f)\le C_M B. \tag{3}
$$

每条键的两端至多被格点度数重复计数；固定倍半径内的平方和受 $C_MB$ 上盖，再用 Cauchy–Schwarz。固定 $e$，记 $L_e(P)=\sum_{f\in P,\ f\ne e}k(e,f)$。存在与 $R,e$ 无关的 $\alpha>0$ 使

$$
E[\mathbf1_{\{e\in P\}}\exp(\alpha L_e(P)/B)]\le C_M h. \tag{4}
$$

为证 (4)，先取不同于 $e$ 且互异的 $m$ 条候选键，对它们与 $e$ 同为桥的概率乘 $\prod_i k(e,f_i)$，再对有序候选键求和。(2) 两条端腿之积除以 $C_{AB}$ 至多 $Ch$，因为 $\sup F_i\le C m_i h$。允许 $(m+1)!$ 种物理次序及 $2^{m+1}$ 种方向，$s_g$ 为常数。沿每种物理次序由两端向固定键 $e$ 逐一对候选位置求和，每消去一条叶端键，(3) 至多付 $C_M B$。故整项至多 $C h (m+1)!(C_M B)^m$；$m=0$ 同时给单桥上界。展开

$$
\prod_{f\in P\setminus\{e\}}\big[1+(e^{\alpha k(e,f)/B}-1)\big].
$$

因 $B\ge1$ 且 $k\le4$，小 $\alpha$ 时每个非平凡因子减一至多 $C\alpha k/B$。无序子集提供 $1/m!$，费用遂为 $C h(m+1)(C_M'\alpha)^m$。取可和的 $\alpha$ 即得 (4)，无需对未标记的源分量总体积取高阶矩。

## 命中率与实时间传递

设 $d_v=\mathbb P(v\in K)$，$t_e=\sum_{v\in e}d_v$。用[整个自由盒内的蓝二访式 (3)](pivotal-blue-contact.md)及 $2\sqrt{d_vd_w}\le d_v+d_w$，再交换有序对 $e,f$，得

$$
E Z^2\le C\sum_e t_e E[\mathbf1_{\{e\in P\}}(1+L_e(P))].
$$

相同键的至多四种端点配对已计入常数项。由 $\sup_v d_v\le Ch$，$h\sum_e t_e\le C_M A_R^2$。用质量 $t_e\mathbf1_{\{e\in P\}}/j$ 抽标记键和红电流，它在求和与期望下归一成一。(4) 使该律下的指数矩至多 $C_M A_R^2/j$。取对数并用 Jensen，再对 $Z$ 用 Cauchy–Schwarz，即得 (1) 的第二项。最后代入 $j\ge c A_R^2/B$；原单侧比较、有限自由图的负四点 Ursell 单调性、两腿归一化及正时间谱恒等式给出首项。[两种查询及一阶下界](pivotal-blue-contact.md) · [无限态实时间泛函](separated-retarded-bound.md)

在全部 SQ 尺度上 $B\le C A_R^2\log(2+R)$，而原强制路径给 $\mathcal D_R\ge c A_R R^{-1/2}/\log(2+R)$。将 (1) 的下界 $c A_R^{-2}[\log(2+R)]^{-3}$ 与路径下界按 $1/3,2/3$ 作加权几何平均，得

$$
\mathcal D_R\ge c R^{-1/3}[\log(2+R)]^{-5/3}. \tag{5}
$$

若 $A_R$ 在无界 SQ 子列有界，则 $B\asymp\log(2+R)$，(1) 给 $c/[\log^2(2+R)(1+\log\log(3+R))]$。在既有进一步子列上仍可使用主幂 $(\sqrt{13}-3)/2+\varepsilon$。这些下界均允许响应趋零。若能使同一临界试验中按命中数标记后的平均重复数与 $j$ 的比有统一上界，就能用固定分离的延迟响应推出原场存在非高斯子列。[路径界及进一步子列](tetrahedron-occupation.md)
