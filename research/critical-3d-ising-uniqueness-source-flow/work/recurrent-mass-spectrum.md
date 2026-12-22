# 极端协方差与复返切线的质量谱

记 $\mathcal K$ 为原实尺度切线集，$T=\mathcal R_2$。每个切线的协方差写成 $c_0\delta_0+K(x)\,dx$，其中
$$
 K(x)=\frac{1}{4\pi |x|}\int_0^\infty e^{-m|x|}\rho(dm).
$$
这里 $\rho$ 是质量 $m$ 的测度，白噪声接触项另记。称一枚切线双向复返，是指正反两向各有无界的整数时刻使归一化场律回到自身的任意邻域。

采用[全尺度四点下界](uniform-fourth-deficit.md)中说明的相邻四点输入，有以下无预设增长指数的结论。如果没有总质量 $\rho([0,\infty))=\infty$ 的双向复返切线，那么**纯白噪声 $W$ 和无质量高斯自由场 $G$ 都是原场切线**。此外，离这两枚归一化场固定距离的二幂时刻，其上 Banach 密度为零。这里后一断言指在任意起点趋晚、长度趋于无穷的连续二幂时段内，所占比例都趋零。

若 $c_0>0$，向短距离放缩时，$\delta_0$ 保持在位移原点，而半径趋零的球所含非接触质量趋零。在场律上用已有的独立白噪声分解，剩余场在这个归一化下对每个固定测试均方趋零；故 $T^{-m}\mu\to W$。若 $c_0=0$ 且 $\rho$ 有限，则 $\rho$ 非零，$r K(rx)\to\rho([0,\infty))/(4\pi|x|)$。核由同一个库仑上盖支配，归一化后得到 $G$ 的协方差，每个场聚点由库仑刚性均为 $G$。因此在这些情形中，负向复返使 $\mu$ 本身等于相应端点。[独立接触项与尺度流](../input/foundation.md) · [库仑切线刚性](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)

在无无限总质量双向复返点的假设下，紧集 $\mathcal K$ 上的每个 $T$ 不变概率由双向 Poincaré 复返都集中于 $\{W,G\}$。从真实格距的连续二幂长时段取经验测度，各聚点不变且支撑在 $\mathcal K$。由此即得上述零密度结论。可以先在原轨道的紧闭包上取极限，首末项除以时段长度趋零，任意固定的早尺度也无贡献。

为判断哪些端点实际出现，使用连续量
$$
 A(\mu)=\log_2\mathbb E_\mu X(\psi_2)^2-3 .
$$
两个端点的值是 $A(W)=0$、$A(G)=2$。令 $V_R$ 为原格未归一的窗方差，有 $V_R\asymp R^3u_R$，$u_R=\chi_R$。原轨道上 $A$ 的 $n$ 步和为 $\log_2(V_{2^nR}/V_R)-3n$。从固定半径取前缀，$u_R\gtrsim R^{4/3}$ 使其平均下极限至少 $4/3$。因此任一前缀经验极限给 $G$ 至少 $2/3$ 的权重，$G$ 必在 $\mathcal K$。[原格磁化率下盖](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)

若 $W$ 不在 $\mathcal K$，则唯一不变概率为 $\delta_G$。任意晚的起始实半径、任意趋长的连续二幂时段，$A$ 的平均都趋于二，否则坏时段的经验测度给第二个极限。因此对充分大的固定 $n$ 及全部充分大的 $R$，$V_{2^nR}/V_R\ge 2^{(3+7/4)n}$。选 $n$ 足以吸收 $V_R\asymp R^3u_R$ 的常数，便有 $\liminf_R u_{2^n R}/u_R>2^{3n/2}$。全尺度四点下界排除了已得到的 $G$，故 $W$ 必须也出现。结论中两枚端点各自具有原归一化的非零方差，是可由不同原格距实现的场律。在所述谱假设下，这会严格否定全场唯一性；该谱假设对实际模型尚未确立。

还可以将第一种结果加强到一条实际复返切线上的相对谱增量。设某无接触切线的 $L(M)=\rho([0,M])$ 在 $M\to\infty$ 慢变，允许它发散。其 Stieltjes 核 $S_\mu(x)=\int(x+m^2)^{-1}\rho(dm)$ 满足
$
 xS_\mu(x)=\int_0^\infty \frac{L(\sqrt{xt})}{(1+t)^2}\,dt
            \sim L(\sqrt x).
$
等式用 Tonelli，渐近式在 $t\le1$ 用单调性，在 $t\ge1$ 用慢变的 Potter 上盖 $C t^{1/2}$ 即可。故该切线的短距协方差仍趋库仑核，场律仍趋 $G$。上述回归论证逐字适用。因此若两端点没有同时出现，实际存在一枚无接触、双向复返的切线，某列 $M_j\to\infty$ 使 $\rho((M_j,2M_j])\ge c\,\rho([0,M_j])$。这里用了单调累计函数的两倍比趋一即蕴涵慢变。有限非零总质量总会慢变，因而这一结论也要求该枚切线的质量总量无限。

## 有非端点平稳分量时的同一枚切线

若有一个不变概率给 $\mathcal K\setminus\{W,G\}$ 正质量，取其中不支撑在两端点的遍历分量。对它几乎处处的真实场切线，存在同一指数 $0<p<2$，使其同一质量谱满足
$
 \lim_{M\downarrow0}\frac{\log \rho([0,M])}{\log M}
 =\lim_{M\to\infty}\frac{\log \rho([0,M])}{\log M}=2-p .
$
事实上以 $S_\mu(x)$ 记切线协方差的动量 Stieltjes 核（含接触常数），$a(\mu)=\log_2[S_\mu(1/4)/S_\mu(1)]$ 是连续有界函数，取值在 $[0,2]$。由正谱表示，只有白噪声和纯库仑核分别可取两个等号，纯核的场律已如上识别。尺度流把轴谱换成 $S_\mu(x/4)$ 的常数倍。正反 Birkhoff 定理给 $S_\mu(M^2)=M^{-p+o(1)}$ 于两个端点，$p$ 是本分量的 $a$ 平均。单层比有界可补齐所有实倍率。因 $0<p<2$，接触常数及零质量原子均消失。令 $F(M)=M^2 S_\mu(M^2)$，则
$
 L(M)\le 2F(M),\qquad
 F(t)\le L(M)+2(t/M)^2 F(M)\quad(0<t<M).
$
第一式保留低质量端，第二式在 $M$ 以上比较两个谱核。对 $M\to\infty$ 取 $t=M^{1-\eta}$，对 $M\downarrow0$ 取 $t=M^{1+\eta}$；因 $2-p<2$，后一项均为 $o(F(t))$。最后送 $\eta\downarrow0$。原模型复返切线上的双向指数选择及最大分量的相关结论已有独立推导。这里对任意非端点遍历分量使用它，再接上仅有两个端点的密度结论。[复返磁切线与谱指数](../../critical-3d-ising-stress-scale-path/work/recurrent-tangent.md) · [最小不变增长率](../../critical-3d-ising-lorentzian/work/recurrent-bubble-window.md)

## 谱方差的边界值

还有一个只用二点输入的边界现象。用[谱方差稿](relative-momentum-profile.md)的 $\alpha(t)=2E_{P_u}z,\ V(t)=\operatorname{Var}_{P_u}z,\ u=e^{-2t}$。若 $W$ 为切线，则沿某列 $\alpha\to0$。事实上动量比例剖面为常数，$E[(1+(c-1)z)^{-1}]\to1$ 对 $c>1$ 已使 $P_u\Rightarrow\delta_0$。若还有 $\limsup_{t\to\infty}V(t)\le1/8$，则存在一枚实际切线，其协方差的动量谱正比于 $|k|^{-1}$，质量测度正比于 $dm$。为证，取任意晚的 $\alpha\le1/2$ 后首次达到一的时刻；$u_R\gtrsim R^{4/3}$ 保证后面会超过一。由 $\alpha'=8V-\alpha(2-\alpha)\le(1-\alpha)^2+o(1)$，从 $1/2$ 到一所需时间至少为 $\int_{1/2}^1 [(1-s)^2+\varepsilon]^{-1}ds$，随尾部误差 $\varepsilon\downarrow0$ 发散。平移至这些达到时刻，取归一 Stieltjes 剖面的解析子列极限。在任意有限过去，极限斜率至多为一且满足同一微分上界（谱概率弱收敛给紧尺度区间上的各阶导数收敛）。若它曾小于一，则由微分比较不可能在有限时间达到一。因此它在整段过去等于一，再由解析延拓在全实时间等于一。这给所述 $S(cu)/S(u)\to c^{-1/2}$；位置核正比于 $|x|^{-2}$。这里确定的是该切线的二点函数，其全律仍未识别。

在与 (G) 接壤的 $3/32$ 也有精确判别。若 $\limsup V\le3/32$ 且 (G) 失效，则某条实际切线具有精确的齐次动量协方差 $|k|^{-3/2}$。事实上对每个 $0<\varepsilon<1/2$，在 $1\le\alpha\le3/2-\varepsilon$ 上晚时 $\alpha'$ 严格负且有一致余量。一旦跌入此段便穿到一以下，随后不能再向上穿一，违反 $\log B(t)\ge4t/3-O(1)$。故 $\liminf\alpha\ge3/2$。若严格大于 $3/2$，积分并跨越一个足够大的固定二幂就给 (G)。因此可在达到下极限的原尺度列取解析剖面，其极限斜率 $a$ 满足 $a(0)=3/2$、$a\ge3/2$、$a'\le(a-1/2)(a-3/2)$。Gronwall 比较使 $a$ 在全部未来等于 $3/2$，解析性将等式传到全轴。相应归一 Stieltjes 剖面为 $x^{-3/4}$，谱概率为 $\mathrm{Beta}(3/4,1/4)$。因此若所有切线高斯且 $\limsup V\le3/32$，采用四点输入后便能选出一枚由该协方差唯一确定的分数高斯场，即使其它协方差的全尺度极限尚未知。
