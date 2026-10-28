# 方向 1：原始随机电流的宏观相互作用与非高斯下界

日期：2026-10-28。研究基线：`f3af2a10360d98855dff441eec50ba8e9c18fbc2`。定位：供后续会话接续的非权威策略路线图；本文不构成新定理、独立复核或对既有作者推导的认证。所有“拟证目标”均尚未完成。 总导航见 [README.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/README.md)。

## 问题与角色

模型固定为 $\mathbb Z^3$ 上单位耦合、零外场、临界逆温 $\beta_c$ 的最近邻铁磁 Ising 模型；$\mu=\mu_{\beta_c}^{\mathrm f}$ 是自由边界有限盒的无限体积极限。最终目标是找到固定 $c>0$、$\Delta_\sigma\in(1/2,1)$，使

$$
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
$$

沿全部 $a\downarrow0$ 在 $\mathcal S'(\mathbb R^3)$ 中收敛，所有混合 Schwartz 矩收敛；极限满足完整标量 OS 公理、非高斯性、分离点光滑性、$S_2(x,y)=|x-y|^{-2\Delta_\sigma}$ 及包含特殊共形变换的 Möbius 协变。此方向首先攻击其中的“宏观相互作用没有消失”。它可以先取得非高斯子序列结果，固定纯幂、全律唯一性与共形性仍须另行建立。

## 历史依据与当前资产

**公开文献。** Aizenman 的随机电流方法把四点截断关联化为连通概率；Aizenman–Duminil-Copin 在四维利用这一结构证明高斯性。三维所需的是原事件的存活下界。Duminil-Copin–Panis 的新两点估计与 bubble 发散提供几何约束，但三维的 $\eta\le1/2$ 仍以指数存在为前提。[P1–P3]

**仓库作者推导。** `conditional-nonlinearity.md` 的 CN3–CN5 把四阶亏损分解为回归项与正的单 pin 非线性预算；`pin-response-density.md` 给出部分涂抹后的密度控制。两份原稿都没有证明总预算正下界。其标注为作者探索推导，不能把索引里的 result 标签当作独立认证。[R1–R2]

**本次新增建议。** 优先证明一个实际模型、同一归一化、同一尺度族上的正下界；暂缓继续增加只有上界的等价表示。原始双电流与 pin 预算应作为两种可交叉约束的观测窗口。

这条路线有希望，因为见证量直接属于题目指定的原测度，不需要先假设普适性、共形性或精确异常维数；一旦得到可传递到极限的正下界，结论就具有明确的独立价值。难度也集中：普通相关不等式主要提供符号和上界，尚缺一种能把大量局部响应组织成宏观正量的机制。所需的新数学很可能是条件几何、原电流的混合性或跨尺度交叠控制，而非再做一次四阶累积量展开。

## 记号与中心估计

令 $G(x,y)=\mu(\sigma_x\sigma_y)$，$U_4$ 为四点函数减去三个 Wick 配对项。对于四个不同的顶点，公开的 switching 恒等式是

$$
-U_4(x,y,z,t)=2G(x,y)G(z,t)q(x,y,z,t),\qquad
q=\mathbb P^{xy,zt}\!\left(x\leftrightarrow z\text{ in }\mathbf n_1+\mathbf n_2\right).
$$

这里两条原始电流的源分别为 $\{x,y\}$、$\{z,t\}$。选定一个非零、非负紧支光滑函数 $f$，令

$$
X_R=\sum_xw_R(x)\sigma_x,\quad w_R(x)=b_R f(x/R),\quad
v_R=\mu(X_R^2),\quad B_R=-\kappa_4(X_R)/v_R^2,
$$

$$
\nu_R(x,y)=\frac{w_R(x)w_R(y)G(x,y)}{v_R}.
$$

$\nu_R$ 是实际两点权重定义的概率；不得用猜测的临界幂律替换。先固定 $b_R$ 是方差归一化还是压力归一化 $P^{-1}(R^{-3})$，整个论证中保持一致。

**拟证目标 RC。** 找到固定 $\varepsilon,c_*>0$ 和明确的无界尺度集 $\mathcal R$，使

$$
\sum_{(x,y,z,t)\in D_R(\varepsilon)}
\nu_R(x,y)\nu_R(z,t)q(x,y,z,t)\ge c_*,\qquad R\in\mathcal R,
$$

其中 $D_R(\varepsilon)$ 限制四点两两距离至少 $\varepsilon R$。结合所有截断四点项的非正性，立即得到 $B_R\ge2c_*$。这个积分型目标不要求每个四元组都有统一连通概率；宏观分离限制也避免把重复源、微观接触或纯接触项误当作连续相互作用。

Binder 比值不随整体乘法归一化改变，但它有正下界并不排除压力归一化下 $v_R\to0$。因此必须使用方差归一化并另建场紧性，或从方向 2 等来源取得同尺度的正方差下界，才可把该比值转成非零极限上的四阶亏损。

另一窗口取 $c_i=\mu(X_R\sigma_i)$。仓库 CN3 的代数分解为

$$
-\kappa_4(X_R)=
\underbrace{2\sum_iw_R(i)c_i^3}_{\mathcal R_R}
+\underbrace{\sum_iw_R(i)[-\kappa_3(X_R\mid\sigma_i=+1)]}_{\mathcal K_R}.
$$

普通 GHS 适用于单点固定为正后产生的非负场，因此 $\mathcal K_R\ge0$。原稿在 $b_R\to0$、$v_R$ 一致有界下，用临界磁化连续性证明 $\mathcal R_R\to0$。故待证的 $\liminf\mathcal K_R>0$ 同时提供方差不塌缩与非高斯见证；目前它仍是目标。

## 推进批次

1. **锁定试验对象。** 固定 $f$、归一化、有限体积近似与尺度集。逐条列出 switching、GHS、临界连续性及矩极限所需前提。有限图精确计算只用于检查恒等式、源重合与符号。
2. **建立原始几何控制。** 在原始源簇或从原电流确定性选出的源路径上设计交叠量 $I_R$。若走二阶矩路线，必须同时给出 $\mathbb E I_R$ 的正下界与 $\mathbb E I_R^2\le C(\mathbb E I_R)^2$，并保留源权重。先找一个固定形状的宏观源窗口，避免过早要求任意边界下的一致结论。
3. **比较 pin 与电流预算。** 判断 $\mathcal K_R$ 的质量能否留在固定物理区域，并排除仅在越来越远的源尾、微观接触或不兼容尺度上出现正量。已有密度上界可以控制逃逸，但不替代总质量下界。
4. **完成第一次极限结论。** 在相同尺度上合并场紧性、至少足以传递四阶矩的一致可积性与正亏损。结果必须写清是某个边际、某个场切线，还是每个切线；从其中任何一个到全序列仍需额外定理。

## 进展标准与失败边界

有价值的成果应包含对实际原模型统一于尺度的常数、可核验的条件化规则及明确的归一化。把正下界重新命名为“几何假设”，或只证明每个有限 $R$ 下 $B_R>0$，不能算已经解决存活问题。

每批工作的交付应分成三个逻辑层次记录：已完成的有限体积恒等式；能在指定尺度窗口内统一控制的误差；尚未付清的无穷尺度下界。如果二阶矩比值随尺度增长，必须指出增长来自源路径的交叠团簇、边界条件还是权重集中。若只在一个预先选定的大盒上取得证据，应保存它所启发的准确猜想，不把有限盒外推写成定理。反例若排除某种统一条件化估计，也应保留其适用边界，避免反过来误称整条非高斯路线已失败。

必须避免四条捷径：bubble 发散不推出非高斯；电流不能未经证明按简单随机游走处理；添加无源电流形成独立扩大簇只给原事件的上界；$\eta>0$ 本身不能排除有异常维数的广义自由场。零四阶累积量在一般概率论中也不足以推出高斯，若使用仓库的反向判据，必须保留其 Ising/Lee–Yang 与指数矩条件。

## 方向接口

[方向 2](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/02-pressure-screening.md) 可为压力尺度提供不塌缩；[方向 3](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/03-constructive-rg.md) 或 [方向 6](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/06-observable-rg.md) 可控制跨尺度相互作用传递。此处得到的正亏损是这些路线的非平凡性检测量。[方向 4](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/04-scaling-normalization.md) 负责把自适应归一化变成固定纯幂；[方向 7](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/07-stress-ward.md) 负责完整共形结构。上述接口不能反过来把各自尚未证明的结论当成本方向输入。

## 下一会话入口

- 先读 [题面 R0](#来源)，再读 R1 的 CN3–CN5、CN19 与 R2 的适用范围；需要四点几何时读 P1 §3.2。
- 核对主分支相对基线的相关变动，保留“公开结果／作者推导／未证目标”三类来源。
- 从 RC 或 $\mathcal K_R$ 二者选择一个主目标，写出最弱且实际可尝试的局部引理，不再同时扩张多个等价框架。
- 完成一个自然批次后记录得到的统一性、失败原因与仍缺的具体估计；只有新增证据才升级结果状态。

## 提交前更新：2026-10-28

新提交 `c394e0d3b62d4cf01af7377e8dff2867598377a1` 在原基线之后增加了 Bałaban 路线的作者推导；本节保留其尚未经独立复核的状态，不替换本文的分析基线。

- [source composition，BC9–BC22](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-source-composition.md) 已提出任意有限嵌套阶段中固定阶混合源系数的精确组合律与终端误差控制。后续若传递四阶预算，应先接入其 $N\ge4$ 版本，避免重新研究同一源截断误差；它仍使用精确保留核，未给非高斯下界。
- [interface locality，BIL24–BIL32](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md) 已给出固定有质量隐藏网络内的完整作用量局域表示，以及强有限程核加指数小远程余项。它为方向 3 的预算传递提供更具体接口，但不能据此把保留作用量当作铁磁二体 Ising，或直接沿用其 FK/switching 公式。

因此 RC 与正 pin 预算仍是本方向的核心未证目标。利用新的局域近似时，应明确实际测度的下界如何传递、误差相对于待保存亏损是否足够小，而不是仅凭绝对误差趋零宣布非高斯存活。新增 [status](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/output/status.md) 也明确保留临界非线性下界缺口。

## 来源

- P1：Aizenman–Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and $\phi_4^4$ models*，§3.2，式 (3.11)–(3.14)：<https://arxiv.org/html/1912.07973v4>。
- P2：Aizenman–Duminil-Copin–Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*：<https://arxiv.org/abs/1311.1937>。
- P3：Duminil-Copin–Panis, *New lower bounds for the (near) critical Ising and $\varphi^4$ models' two-point functions*，Theorem 1.5、1.8：<https://arxiv.org/html/2404.05700v2>。
- R0：[固定题面](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/input/problem.md)。
- R1：[positive pinned-spin diagnostic](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md)。
- R2：[pin-response density](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pin-response-density.md)。
