# 泊松标记簇与剩余域协方差

本节给出原临界自由 FK 律上的有限尺度估计。用独立位置标记找簇，留下的每条未揭示边仍服从已知域上的自由 FK 律。这使尾协方差可以由揭示记录预测。下文的尺度 $R=1/a$ 可取任意充分大的实数。

## 揭示与条件律

记 $b=b(1/R)$，$g_x=g(x/R)$。取非负光滑紧支包络 $h$，覆盖所用有限个紧支探针，使 $|g|\le B h$ 对每个待检线性组合成立。设
$$
 m_C(g)=b\sum_{x\in C}g_x,\quad u_C=m_C(h),\quad Q(g)=\sum_C m_C(g)^2,\quad H=\mathbb E Q(h).
$$
由单窗比较，$H$ 对 $R$ 有共同上界。可将 $g$ 换成固定尺度比的联合源；例如把 $R,2R$ 映到同一坐标后，第二个分量取 $b(1/(2R))g(\cdot/2)/b(1/R)$，保留精确比值。紧尺度比的比值界给出共同包络。

在每个格点独立放置速率 $bh_x$ 的泊松时钟，且与 FK 配置独立。至时间 $t>0$，揭示所有响铃位置及包含这些位置的整个簇。以 $A_t$ 表示这些簇的顶点并集，$D_t=\mathbb Z^3\setminus A_t$ 取诱导子图。记录 $\mathcal F_t$ 含时钟至 $t$ 的信息、各已揭示簇的顶点集，可再含其内部边。给定 FK 配置，不同簇被标记相互独立，簇 $C$ 逃过标记的概率恰为 $e^{-tu_C}$。

给定 $\mathcal F_t$，剩余键律是 $D_t$ 的零场自由 FK 律。有限自由图上，固定位置标记后，指定各命中簇强制其割边关闭。内外的分量数相加，图权重分解；只揭示簇顶点时把内部键求和即可。无限图上，固定 $R,t$ 时标记点有限，临界自由 FK 簇几乎处处有限。给定这些位置，任一指定的有限簇记录是柱事件。有限自由盒穷尽对该记录及任意有限剩余边柱事件同时取极限，即给出删去该固定有限顶点集后诱导图上的自由穷尽；只需考虑正概率记录。若记录另含已揭示簇颜色，结论相同。

令 $G_D$ 为诱导图 $D$ 的自由 Ising 两点函数，置
$$
 K_t(f,g)=b^2\sum_{x,y\in D_t}f_xG_{D_t}(x,y)g_y .
$$
它只依赖已知顶点集。设 $Q_t(g)=\sum_{C\text{ 未标记}}m_C(g)^2$，则 $K_t(g,g)=\mathbb E[Q_t(g)\mid\mathcal F_t]$。对非负 $g$，$K_t(g,g)$ 随 $t$ 逐样本递减，而
$$
 K_t(g,g)+\sum_{C\text{ 已标记}}m_C(g)^2
       =\mathbb E[Q(g)\mid\mathcal F_t]
$$
是鞅。前一断言用自由关联在删域下的单调性。特别地，对 $0\le s\le t$，
$$
 \mathbb E[K_s(g,g)-K_t(g,g)]
 =\mathbb E\sum_C m_C(g)^2(e^{-su_C}-e^{-tu_C}).
$$

## 预测误差与场的特征函数

单个簇第四质量有界
$$
 \mathbb E\sum_{C\text{ 未标记}}u_C^4
   = \mathbb E\sum_C u_C^4e^{-tu_C}
   \le 4e^{-2}t^{-2}H .
$$
条件律为自由 FK，故可以在 $D_t$ 应用原模型的四阶符号不等式：条件四阶累积量等于
$3\operatorname{Var}(Q_t(h)\mid\mathcal F_t)-2\mathbb E[\sum_{C\text{ 未标记}}u_C^4\mid\mathcal F_t]\le0$。
任意两对顶点的连通性指示量在该条件 FK 律下协方差非负。将方差按四个顶点展开，取系数绝对值，即得
$$
 \mathbb E|Q_t(g)-K_t(g,g)|^2
 \le B^4\mathbb E\operatorname{Var}(Q_t(h)\mid\mathcal F_t)
 \le \tfrac{8}{3}e^{-2} B^4 H t^{-2}.
 \tag{1}
$$
同样可用极化处理随机协方差的跨探针、跨尺度项。

给定已揭示记录，已标记簇仍用原独立颜色。设
$$
 \Phi_t(g)=\prod_{C\text{ 已标记}}\cos m_C(g)\,
              \exp[-K_t(g,g)/2].
$$
则
$$
 \mathbb E\left|\mathbb E[e^{iX_{1/R}(g)}\mid\mathcal F_t]-\Phi_t(g)\right|
 \le C B^4 H t^{-2}.
 \tag{2}
$$
这里 $\mathcal F_t$ 取不含颜色的记录。第一步，在固定剩余几何下用
$|\cos z-e^{-z^2/2}|\le C z^4$ 和乘积差的逐项展开，将未标记颜色换成条件高斯。第二步，函数 $q\mapsto e^{-q/2}$ 在 $q\ge0$ 上二阶导数至多 $1/4$，条件 Taylor 余项至多 $\operatorname{Var}(Q_t(g)\mid\mathcal F_t)/8$。式 (1) 控制第二步。故任意有界揭示记录观测均可乘入 (2)。以 $g=\sum_i s_i f_i$ 应用该式，所用的条件矩阵是完整的 $K_t(f_i,f_j)$。

舍去已标记且 $u_C\le\delta$ 的显式余弦，只增加 $C B^2 t\delta H$ 的期望误差，因为 $1-e^{-tu}\le tu$，$|1-\cos z|\le z^2/2$。余下显式簇的期望个数至多 $H/\delta^2$。这一步压低需要保留颜色的簇数，$D_t$ 的定义仍包括每个已标记簇。

## 回填短簇对预测的影响

令 $1\le r\le R$，将所有直径（最大范数）至多 $r$ 的已标记簇回填，记所得诱导图为 $D_t^{>r}$，设 $K(D)$ 为上面的域核。对所有 $|g|\le Bh$ 有
$$
 \mathbb E\big|K(D_t^{>r})(g,g)-K_t(g,g)\big|
 \le C_{h,B}t\,\chi_r\sqrt{\chi_R/R^3}
 \le C_{h,B}t\,r^2 R^{-1/2}.
 \tag{3}
$$
此处 $\chi_L=\sum_{|z|_\infty\le\lfloor L\rfloor}G(0,z)$。对实 $R\ge2$，单窗与盒方差比较给出 $b\asymp(R^3\chi_R)^{-1/2}$，且 $\chi_{cR}\le C_c\chi_R$ 对任意固定 $c\ge1$ 成立（将大盒分成 $O_c(1)$ 个小盒，对磁化量用 Cauchy–Schwarz，再用非负关联把各盒方差与 $R^3\chi_R$ 比较）。红外界给出 $\chi_L\le C L^2$。

证明 (3)。设 $S=D_t^{>r}\setminus D_t$。标记位于固定倍 $R$ 的盒内，故 $S\subset\Lambda_{cR}$。对每个 $x$，由标记条件概率和空间平移不变性，
$$
 \mathbb P(x\in S)
 \le t b\|h\|_\infty\,
     \mathbb E[|C(x)|\mathbf1_{\{\operatorname{diam} C(x)\le r\}}]
 \le C t b\chi_r .
$$
固定两域，在较大域内把每条与 $S$ 相接的边耦合从 $\beta_c$ 减至零。对 $e=uv$，四点 Lebowitz 界给出单边导数
$$
 0\le \partial_{J_e}G_D(x,y)
 \le G(x,u)G(y,v)+G(x,v)G(y,u);
$$
下界用 GKS，上界还用了任意中间耦合的关联至多全空间临界 $G$。包括重复端点时同一不等式成立。两次源求和后，每条边的代价至多 $C b^2\chi_{c'R}^2$，因为有关的端点与源都在固定倍 $R$ 的盒内。边数至多 $6|S|$。最后删去孤立点 $S$ 本身，另加至多 $C b^2|S|$。先在有限自由域插值再穷尽即可。取期望，$\mathbb E|S|\le C R^3 t b\chi_r$，得到 (3)。

例如在 $R=2^j$ 取 $t_j=1+j$、$\delta_j=(1+j)^{-3}$、$r_j=\max(1,\lfloor R^{1/4}/(1+j)^2\rfloor)$，则 (2)、舍去小簇余弦及 (3) 的特征函数误差可求和。可观测的有限记录由已标记大质量簇的探针向量、回填短簇后的域核矩阵组成。直径大而窗质量小的已标记簇仍能改变域核。若要仅凭显式大质量簇构域，需另控删去此类簇的自由域响应，例如对 $g\ge0$ 估计
$$
 \mathbb E\!\left[K(D_t^{>r}\cup S_{\rm thin})(g,g)-K(D_t^{>r})(g,g)\right],
$$
其中 $S_{\rm thin}$ 为已标记、直径 $>r$、$u_C\le\delta$ 的簇的顶点并。这一量非负；舍去余弦所用的质量平方界没有给出其上界。即便保留完整域核，原模型中显式簇向量与该核的联合特征响应仍需跨尺度选择。标记时间的单调性与鞅恒等式均在单个观察尺度内成立。

输入为本单元 [foundation](../input/foundation.md)、[原 FK 四阶恒等式](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/fk-fourth-defect.md) 和[实际联合尺度律、普通质量排序截尾的反例](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md)。
