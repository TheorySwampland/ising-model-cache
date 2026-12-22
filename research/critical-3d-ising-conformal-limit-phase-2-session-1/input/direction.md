# 方向 1：副本重叠观测与集体非高斯响应

日期：2026-10-28（America/Los_Angeles）。研究基线：`3c59dbc06cc14e7fffb018f342856b5fd86c85f2`。性质：非权威策略路线图，不构成新推导、独立复核或证明状态升级；所有“目标”均待完成。执行仍以当次任务、仓库指南和本单元 `ENTRY.md` 为准。总导航见 [十方向历史总览](../../../sidecar/history/20261028-direction.md)。

## 原题与本方向的位置

模型固定为 $\mathbb Z^3$ 上单位最近邻铁磁耦合、零外场、临界逆温度 $\beta_c$ 的自由边界无限体积态 $\mu$。最终须找到固定 $c>0$、$\Delta_\sigma\in(1/2,1)$，使

$$
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
$$

沿全部实格距 $a\downarrow0$ 在 $\mathcal S'(\mathbb R^3)$ 中收敛，全部 Schwartz 混合矩收敛；极限非高斯，满足包含聚类的完整题定标量 OS 公理、分离点光滑性、$S_2(x,y)=|x-y|^{-2\Delta_\sigma}$ 以及全部允许 Möbius 变换协变，包括特殊共形变换。[R0]

本方向主攻同一原始临界态内的绝对非高斯响应：通过两独立副本的真实重叠观察，分离有利的奇响应与需要支付的偶响应，使其差在宏观尺度不消失。原始电流几何由方向 3 主攻，跨不同保留律的收缩由方向 8 主攻。取得一个归一化四阶亏损下界仍不等于完成场紧性、固定振幅或完整共形极限。

## 证据层次与已有进展

**公开依据。** 随机电流方法把 Ising 四阶截断关联联系到原电流的相互作用；四维高斯性证明显示，宏观四阶亏损是否存活是一个实质问题。[P1] Ding–Song–Sun 的相关不等式控制实际铁磁 pair 模型在外场下的相关量；它不自动作用于重叠观察产生的后验，也不提供任意 signed Loewner 或后验 Hessian 平方界。[P2]

**仓库作者推导。** 冻结 GA 稿给出实际 Gaussian-overlap 实验、物理亏损比较和奇信号下界。RB 保留原源与非线性预测子在同一输出律下的交叉响应；RF 支付磁实验的信息重构，但明确没有支付重叠后验。最新 WO 在真实弱相关观察窗上直接控制原源偶响应，随后证明这类窗口无法给完整 Poisson 宏观源提供正的信号预算。[R2–R4、R8] 这些是作者层面的探索结论，未新增独立审查。

**本次待证定位。** 将 WO 的真实后验控制推进到带增长集体自旋模的观察类，并在相同源、相同尺度和相同分配约束下使原信号存活。局部稀疏场 SF、复合场 LC 作为搬运源和观察的工具；它们已有的近似与信息保留不再单独算作本方向的主进展。[R5–R6]

## 记号与已有物理接口

优先固定非零、非负 $f\in C_c^\infty(\mathbb R^3)$，令 $X_R=\sum_xw_R(x)\sigma_x$，$w_R(x)=b_Rf(x/R)$，$C_R=\mu(X_R^2)>0$。$b_R$ 保持原源的正振幅；下面的比值仅作尺度无关诊断，不用逐尺度方差归一化替换原题固定纯幂。

取原态两独立副本 $\sigma,\tau$，令 $X'_R=\sum_xw_R(x)\tau_x$。在实际有限观察集 $I_R$ 上定义

$$
Y_i(t)=\sqrt t\,u_i\sigma_i\tau_i+Z_i,\qquad 0\le u_i\le1,
$$

其中 $Z_i$ 为独立标准高斯噪声。记

$$
G_{ij}=\mu(\sigma_i\sigma_j),\quad g_i=\mu(X_R\sigma_i),\quad
A_R=C_R^{-2}\sum_{i\in I_R}u_i^2g_i^4,
$$

$$
m_{R,t}=\mathbb E[X_R^2/C_R\mid Y(t)],\qquad
r_{R,t}=\mathbb E[X_RX'_R/C_R\mid Y(t)].
$$

令 $D_u=\operatorname{diag}(u_i)$，$\circ$ 表示逐项乘积。在已有分配条件 $\|D_u(G_{I_R}\circ G_{I_R})D_u\|_{\mathrm{op}}\le1$ 下，WO27 重用 GA 的接口：

$$
\delta_R:=\frac{-\kappa_4(X_R)}{2C_R^2}
\ge\mathbb E r_{R,t}^2-\operatorname{Var}(m_{R,t}),\qquad
\mathbb E r_{R,t}^2\ge\frac{tA_R}{1+t}.
$$

此处所有后验和期望属于同一实际实验；独立比特输出只能用作精确积分参考，不能替换实际输出边缘律。

## 首要目标与关键障碍

**拟证目标 O。** 对明确的实际观察族，找到与尺度无关的 $t_0>0$、$a_*>0$、$\varepsilon>0$，同时控制

$$
A_R\ge a_*,\qquad
\frac{t_0A_R}{1+t_0}-\operatorname{Var}(m_{R,t_0})\ge\varepsilon A_R.
$$

目标优先取全部充分大的实 $R$。若首个结果只覆盖明确的无界尺度集，必须保留该量词；它不能登记为全序列结论。RB31 提出的尺度一致 $Lt^2A_R$ 型偶响应界是一条可用中间目标，常数及正时间窗口必须确实留下严格正差。仅证明后验估计或信号估计的一半，也应按其实际范围登记。

WO 的精确恒等式是

$$
\operatorname{Var}(m_{R,t})=\mathbb E_*\frac{N(Y)^2}{D(Y)},\qquad
D(Y)=\sum_{S\subseteq I_R}\mu(\sigma_S)^2r_S(Y),
$$

其中 $\sigma_S=\prod_{i\in S}\sigma_i$，$r_S=\prod_{i\in S}r_i$，$r_i(Y_i)=\tanh(\sqrt t\,u_iY_i)$；$\mathbb E_*$ 是独立公平比特经同一通道的参考输出期望，$N$ 是 WO19 的原源偶响应分子。弱核心通过 $D\ge1-\delta_1$ 支付分母，$\delta_1=\sum_{S\ne\varnothing}\mu(\sigma_S)^2$。新工作必须控制集体相关下的实际 $N^2/D$，或等价的归一化后验响应，不能只改善分子。[R2]

与此同时，WO38 对任意观察集给出

$$
A_R\le\left[\max_{i\in I_R}g_i^2/C_R\right]\|G_{I_R}\|_{\mathrm{op}}.
$$

对已有完整 Poisson 源，方括号有 $O(R^{-1})$ 上界，因此正 $A_R$ 要求至少 $R$ 量级的集体协方差模。大特征值只是必要条件；分配约束可能降低 $u_i$，源也未必耦合到该模，故不能由此宣布信号存活。紧支源的相应源因子必须另行核对，不能自动套用 Poisson 专有包络。

## 第一轮交付与进展标准

1. **固定真实对象。** 选定一族观察集、强度分配、紧支原源及有限体积逼近，逐项检查同一分配条件。以 WO 的弱核心障碍筛除必然使 $A_R\to0$ 的选择，不重复证明已经支付的近独立窗口。
2. **面对集体后验。** 在一个确有增长自旋协方差模的实际观察类中，取得依赖原 $A_R$ 的正时间偶响应界；明确常数对点数、尺度和集体模大小的依赖。若使用非线性预测子，保留 RB26–31 的交叉项与丢弃响应误差。
3. **合并同尺度预算。** 将偶响应与实际 $A_R$ 下界放在同一实验中检验目标 O。成功后再连接非退化、紧性和四阶矩一致可积性。正的 Binder 型比值本身允许在某个未经控制的场归一化下方差塌缩。

完整 Poisson 检验源 $p(u)=(1+|u|^2)^{-s}$、$2<s<5/2$ 可复用已有包络，但它不是 Schwartz 函数。若首先在那里得到响应下界，必须支付截断到固定物理支撑的二阶、四阶及响应误差，保证正量不会随截断丢失，才可用于题定测试函数。不得把随 $R$ 改变的源或截断半径隐去。

## 失败信号

- 观察窗不断增大，却始终属于有界自旋协方差的弱核心；对已检验的 Poisson 源仍有 $A_R\to0$。
- 大集体模没有与原源有效耦合，或满足分配条件后信号再次消失。
- 偶响应常数随尺度发散，或可用时间趋零，最终奇偶响应差没有统一正余量。
- 丢弃后验分母、改换输出律、把 overlap 后验当 pair-Ising，或用磁热 Fisher 控制代替所需偶响应。
- 把原源与预测子的相对保留当成绝对存活，忽略 RB 的交叉项，或将多层数值预算误当正交响应之和。
- 只有固定有限盒的严格正量、选择性尺度结果或 Poisson 源结论，却升级为紧支源的宏观场结论。

反例若仅排除一种统一后验界，应记录其作用域；它不等于排除了所有真实观察机制。

## 与其他方向的分工

| 方向 | 与本方向的接口 |
| --- | --- |
| [2：Bałaban 异常区域积分与局部活动量控制](../../critical-3d-ising-conformal-limit-phase-2-session-2/input/direction.md) | 从已付 BM/BE 走向同一真实律下的非线性坏区活动量，可为记录例外集提供概率或积分预算；尚未支付的坏区界不能作为后验输入。 |
| [3：原始随机电流](../../critical-3d-ising-conformal-limit-phase-2-session-3/input/direction.md) | 主攻原双电流交叠与单 pin 非线性下界；这里主攻实际观察的奇偶响应差，二者共享非高斯见证而保留不同机制。 |
| [4：磁压与边界屏蔽](../../critical-3d-ising-conformal-limit-phase-2-session-4/input/direction.md) | 提供同尺度非退化接口；正 Binder 比值不能代替其方差或磁压存活任务。 |
| [5：构造性 RG](../../critical-3d-ising-conformal-limit-phase-2-session-5/input/direction.md) | 负责完整强核心与远端尾的粗粒化闭合；这里仅使用已验证的同源重构，不重开完整作用量流。 |
| [6：标度刚性](../../critical-3d-ising-conformal-limit-phase-2-session-6/input/direction.md) | 负责尺度比、慢变因子和固定纯幂振幅；本方向的比值诊断不支付这些义务。 |
| [7：临界 phi4 桥梁](../../critical-3d-ising-conformal-limit-phase-2-session-7/input/direction.md) | 可提供另一种相互作用机制；没有普适性定理时不能把软自旋后验结论转给原硬自旋。 |
| [8：可观测量 RG](../../critical-3d-ising-conformal-limit-phase-2-session-8/input/direction.md) | 负责不同真实边缘律间的收缩与全律唯一性；这里是同一原态内的绝对响应。 |
| [9：应力与 Ward](../../critical-3d-ising-conformal-limit-phase-2-session-9/input/direction.md) | 负责局部插入、接触项和完整共形提升；非高斯下界不提供 Ward 恒等式。 |
| [10：可认证 bootstrap](../../critical-3d-ising-conformal-limit-phase-2-session-10/input/direction.md) | 可协助核查有限观察估计；有限证书仍需解析机制传播到所声明尺度。 |

## 下一会话入口

- 先读本单元入口、最新状态第十三批和 WO §1、§3–8，核对相对本基线的后续更正。
- 再读 RB §4–5 的同律交叉响应与 RF 末节的重叠后验障碍；需要几何时读 WP，需要搬运原源时读 SF/LC。
- 写清一族实际观察、原源、尺度量词以及首轮拟证的偶响应界；先回答“集体模与真实后验能否同时受控”。
- 记录后验控制、信号下界、合并后的正差三项各自状态；未合并时不要登记为非高斯宏观下界，也不要改写原题。

## 来源

- [P1：Aizenman–Duminil-Copin，四维 Ising/phi4 的边际平凡性，arXiv:1912.07973](https://arxiv.org/abs/1912.07973)。用于公开随机电流与四阶相互作用背景，不提供三维非高斯下界。
- [P2：Ding–Song–Sun，外场相关不等式，arXiv:2107.09243](https://arxiv.org/abs/2107.09243)。采用前须核对实际 pair 图与外场假设。
- [R0：固定题面](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-1/input/problem.md)。
- [R1：session-1 最新状态](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-1/output/status.md)。
- [R2：WO，真实弱核心 overlap 响应与集体模障碍](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-12.md)，WO1–9、WO18–28、WO33–38。
- [R3：RB，同输出律的精确响应与未支付接口](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-02.md)，RB23–31、RB44–45。
- [R4：RF，实际磁实验及其与 overlap 后验的区别](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-11.md)，末节。
- [R5：SF，单一局部稀疏场](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/symmetry-11.md)。
- [R6：LC，局部复合场与磁热实验](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-11.md)，§1、§7–8。
- [R7：WP，实际稀疏点边缘律及采样噪声边界](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/symmetry-12.md)。
- [R8：冻结 Phase 1 GA 原稿](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md)，GA7–9、GA15–26；该原稿属于另一固定仓库基线，未被本路线重新认证。
