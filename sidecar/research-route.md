# 三维临界 Ising 的研究路线与启动入口

更新：2026-12-07（America/Los_Angeles）。本页记录本轮讨论后的路线、建议来源、已有输入与启动入口。此前五个单元及新增的两点近似重整化单元均已初始化，边际四次壳传递保留备用。本页维护设计与入口，实际研究状态以各单元原稿为准。

## 清单与来源

| 建议名称 | 服务的目标 | 建议来源 | 本轮安排 |
| --- | --- | --- | --- |
| [ising - 两点近似重整化](../research/critical-3d-ising-two-point-renormalization/ENTRY.md) | 优先固定振幅纯幂 $G(x)\sim A\lvert x\rvert^{-p}$；$p_*<3/2$ 为阶段目标 | Owner 提出两点目标及方法；本会话 Lacia 设计粗图 | 已初始化 |
| [ising - 共形反演](../research/critical-3d-ising-conformal-inversion/ENTRY.md) | 从全场律的球面反演推进完整共形协变 | 本会话 Lacia | 已初始化 |
| [ising - 共形电流输运](../research/critical-3d-ising-conformal-current-transport/ENTRY.md) | 原电流的带符号响应抵消与特殊共形 Ward | 本会话 Lacia | 已初始化 |
| [ising - 平面非线性读出](../research/critical-3d-ising-plane-readout/ENTRY.md) | 将已有的微观非线性信号变成宏观非高斯见证 | Astra Pro 明确建议重启，列为第一选择 | 已初始化 |
| [ising - 热磁化转折振幅](../research/critical-3d-ising-thermal-crossover/ENTRY.md) | 由近临界状态方程返回精确临界非高斯性 | Astra Pro 明确建议重启，列为第二选择 | 已初始化 |
| [ising - 无源电流簇重尾](../research/critical-3d-ising-vacuum-cluster-tail/ENTRY.md) | 用普通根的簇体量尾排除 $p_*=3/2$ | Astra Pro 明确建议重启，列为第三选择 | 已初始化 |
| ising - 边际四次壳传递 | 对增长壳数控制混合四点，检验边际高斯候选 | Astra Pro 提出具体续做目标；本会话 Lacia 建议独立列为备用 | 备用候选 |

这里区分的是**路线建议的来源**，原始引理及推导归于下文链接的既有研究稿。表格按研究目标组织，不作总排序。两条共形路线继续服务完整 #13；聚焦 $3/2$ 端点时，新增会话优先选平面读出，其次热磁化转折。

Astra Pro 的三条重启建议及对边际四次路线的评价，来自 Owner 贴回的[路线评估原文](https://chatgpt.com/share/6b1714ec-0634-83e8-bf5e-42149b01aaed)。其中 Ising cache 的评估快照为 `eb7fe6055152af4ab16f0c7c010594cf629c5ada`，Atlas 主快照为 `6d9e0cf9c413bc8513dcd1e572b48dcaef29c6a2`。下文同时给出本机原稿和关键固定版本，便于比较后续进展。

## 共同出发点

沿用[既有结论入口](../research/critical-3d-ising-uniqueness-source-flow/input/foundation.md)中的原模型、归一化和量词：方差归一场已有非零子列、同一子列上的全部 Schwartz 混合矩收敛，并有 Euclidean 对称性、反射正性、聚类及分离点正则性的原稿。非零 OS 向量使用相应的子列选择结论，不能只用普通方差等于一替代。

[Atlas #89](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0089-ising-subsequential-qft-existence/problem.md)与 [comparator A](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.md)采用允许随格距变化的归一化；已有构造使用实际方差。#89 记录为仓内书面复核通过、外部验证待定。[#13](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/problem.md)还要求固定 $c>0$、固定 $\Delta_\sigma$ 的纯幂归一化、全尺度极限、非高斯性及完整共形协变。

[后续归一化核查](https://chatgpt.com/share/6b171b85-96c4-83e8-a6f5-bf5282760f8a)修正了此前讨论：旧仓确实证明过固定纯幂的**条件性**结论，但尚未无条件得到原模型的固定纯幂非零子列。具体见[端点紧性与高斯分支](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/endpoint-tightness-gaussian-alternative.md)。其中 $\Delta_\sigma=3/4$ 的全尺度结论需要相应磁化率上界；不能把该假设当成已有无条件输入。

新增的[两点近似重整化单元](../research/critical-3d-ising-two-point-renormalization/ENTRY.md)接续[旧 session 6](../research/critical-3d-ising-conformal-limit-phase-2-session-6/input/direction.md)的指数与振幅问题，优先主目标为原二点的固定振幅纯幂 $G(x)\sim A|x|^{-p}$。$p_*<3/2$ 作为允许振荡与振幅漂移的阶段目标；取得后继续推进全尺度形状和有限正振幅。场律唯一性继续由已有单元推进。

## 当前方法基线

路线设计采用 Owner 指定的[受控近似重整化](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/approximate-renormalization.zh.md)和[证明普适类](https://github.com/ACACIA0047/research-discussion/blob/main/topic/proof-universality-class/proof-universality-class.zh.md)，正文在 `research-discussion` 维护。

Owner 提出的进一步路线启发是：证明到了 IR，依然保留“短程相互作用”的信息。具体讨论及对局部应力、平面读出和近似重整化的建议，见[让短程相互作用的信息保留到 IR](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md)。

各单元已写下从原模型假设通向目标的完整证明粗图，并说明相信它能够闭合的理由。以下各条的“下一目标”是进入粗图的局部起点；细化得到的关系、余量与差额应带回整张图，据此调整节点及分工。一次局部估计失败后，仍需考察同一思想下的其他实现。

采用近似轨迹时，各层可以调节模型并选择不同粗粒化方案。控制的是这些调节对所求性质的累积影响，并建立将结论传回原临界模型的比较。涉及磁源、归一化和带符号响应时，将它们纳入这一比较的完整记录。

[2026-11-23 非高斯性研究原则](history/20261123-non-gaussian-principle.md)属于 BT27／SP17 的历史策略记录；其中适用的数学边界随具体命题核对，当前研究组织依照上述两篇文档。

## 两点近似重整化

**主目标。** 优先证明原临界二点 $G(x)\sim A|x|^{-p}$，其中 $p$ 与 $0<A<\infty$ 固定，渐近覆盖全部大距离且方向一致。将 $p_*=\liminf_{n\to\infty}[-\log G(ne_1)/\log n]<3/2$ 设为阶段目标；这等价于某个固定 $\epsilon>0$ 使无穷多个 $n$ 满足 $G(ne_1)\ge n^{-3/2+\epsilon}$。

**完整路线。** 从原模型出发逐层调节并粗粒化，使近似轨迹的二点形状和指数稳定，同时控制返回原模型的形状误差与累计归一化。用倍率区间内的一致形状和有符号振幅漂移的收敛取得固定纯幂。累计二点增益超过返回代价，可先给出严格下指数这一阶段结果。已有原谱、磁壳与模型比较输入见 [foundation.md](../research/critical-3d-ising-two-point-renormalization/input/foundation.md)。

**本轮切入。** 选定一层具体模型调节，联合计算两源二次响应、临界参数和真实归一化的变化，将结果带回整图的形状、指数与振幅比较。正式任务见 [ENTRY.md](../research/critical-3d-ising-two-point-renormalization/ENTRY.md)。

## 共形反演

**已有输入。** 旧稿在完整相似对称性、Riesz 二点及相应矩界的前提下，把共形问题化成球面上加固定高斯噪声后的角向信息增长。非共形候选给出 $I_L\ge cL^2$；一个足够的格点目标是

$$
\liminf_{L\to\infty}L^{-2}\limsup_{a\downarrow0}I_{a,L}=0.
$$

**下一目标。** 在原磁场的球面读数上证明这个次二次界，或直接证明反演下全场律不变。重点保留标量权重与坐标输运的相消；两个部分分别可有 $L^2$ 量级，把它们先取绝对值会丢掉目标结构。相似对称性和齐次二点仍作为明确的条件输入；随后对接唯一性与归一化路线。

原稿：[angular-posterior.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-3/work/angular-posterior.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/angular-posterior.md)）、[angular-cancellation.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-3/work/angular-cancellation.md)。

## 共形电流输运

**已有输入。** 在有限图上，将一个磁源移过一条边，有精确的电流占据数加权与删除一个电流量子的恒等式。四点接通概率的变化分解为中心化占据响应与 pivotal 损失；任意偶数阶也有源流与配对电流的比较。旧连续桥梁保留固定纯幂归一化的全律、全矩标度极限与 Riesz 二点假设；在这些条件下，二点导数项已有控制，特殊共形问题剩下一项显式的带符号占据平衡。向实际方差归一子列推广时，需补上相应的归一化与差分极限比较。

**下一目标。** 控制原源律上的特殊共形加权响应，先闭合四点的相消，再推进全偶数阶。真实耦合导数版本的旁观源误差为 $O(a^{2\Delta-1})$，在 $\Delta>1/2$ 下消失；仍需证明主响应的相消。有限 Möbius 升级使用已有桥梁，并匹配其相似对称性、分离点正则性与允许域假设。

原稿：[current-source-transport.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/current-source-transport.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/current-source-transport.md)）、[source-bond-defect.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/source-bond-defect.md)、[conformal-bridge.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/conformal-bridge.md)。

这条路线直接研究磁关联的特殊共形响应，与建立局部应力并证明平移 Ward 的任务分工不同。两者可以互相提供输入。

## 平面非线性读出

**已有输入。** 对距平面 $\Pi$ 为 $cR$ 的方差归一磁窗 $X_R$，旧稿考察

$$
r_R=\mathbb E[X_R\mid\sigma_\Pi]-P_{\mathrm{lin}(\Pi)}X_R.
$$

在原稿覆盖的选定尺度上，已有 $\mathbb E r_R^2\ge\delta>0$，并能将正常数协方差传到另一张宏观分离的平面。Atlas 在 $p_*=3/2$ 分支进一步将这样的尺度定位到充分晚的幂宽区间。

**下一目标。** 找到固定有限个平滑磁窗组成的 $Y_R$ 和固定 $\eta>0$，令 $Z_R=Y_R+\eta N$，证明非线性预测超过高斯最佳线性预测的量沿一列保持正下界：

$$
\left\|\mathbb E[X_R\mid Z_R]\right\|_2^2
-v_R^{\mathsf T}(\Sigma_R+\eta^2I)^{-1}v_R\ge c>0,
\qquad
\Sigma_R=\operatorname{Cov}(Y_R),\quad v_R=\operatorname{Cov}(Y_R,X_R).
$$

优先尝试镜像体窗，使读数属于已有连续场的测试函数类。关键工作是用固定宏观读数捕获残差；$O(1)$ 的微观残差本身还允许信息藏在随尺度增长的复杂面函数中。

原稿：[magnetic-plane-prediction.md](../research/critical-3d-ising-yang-mills-transfer/work/magnetic-plane-prediction.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/eb7fe6055152af4ab16f0c7c010594cf629c5ada/research/critical-3d-ising-yang-mills-transfer/work/magnetic-plane-prediction.md)）、[Atlas 的平面残差](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-plane-residual.md)、[厚带 Markov 版本](../research/critical-3d-ising-lorentzian/work/slab-markov-spectrum.md)。

## 热磁化转折振幅

**已有输入。** 在高温侧令 $f(h)=m_\beta(h)/h$，以 $f(h)-f(2h)$ 在场强翻倍后首次不再增大的位置定义 $H_1$。在 $p_*=3/2$ 分支，已有

$$
H_1=(\beta_c-\beta)^{3/2+o(1)}.
$$

原稿以相关长度、热侧磁化率和临界磁窗方差定义匹配场强 $h_0$，并给出将有界转折振幅比送回精确临界四点缺口的判据。

**下一目标。** 沿一列 $\beta\uparrow\beta_c$ 证明 $H_1/h_0\le C$，随后按原稿的比较得到临界分离磁窗的正常数四阶缺口。两者具有相同的幂指数仍允许比值对数发散；新增工作应落在振幅比上。

原稿：[response-crossover.md](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md)（[固定版本](https://github.com/TheorySwampland/research-atlas-cache/blob/6d9e0cf9c413bc8513dcd1e572b48dcaef29c6a2/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md)）。

## 无源电流簇重尾

**已有输入。** 对两份独立无源电流的并图，取普通原点所在簇 $K_0$，以不同格点数定义体量。旧稿在三维给出

$$
\liminf_{n\to\infty}\frac{-\log\Pr(|K_0|\ge n)}{\log n}
=\frac{p_*}{3-p_*},
$$

其中 $p_*$ 是原稿定义的轴向二点衰减下指数。

**下一目标。** 从三维原电流几何证明：存在固定 $\epsilon>0$，在无穷多个 $n$ 上有 $\Pr(|K_0|\ge n)\ge n^{-1+\epsilon}$。指数对应立即给出 $p_*<3/2$，再按原稿的反泡估计接回正常数四阶缺口子列。

可与 `retained-cluster-growth` 交换几何启发，但两者分别使用双无源电流簇和 FK 簇。跨表示的体量、抽样偏置与尾概率比较本身需要证明。

原稿：[ordinary-vacuum-mass-spectrum.md，式 (13)–(14)](../research/critical-3d-ising-yang-mills-transfer/work/ordinary-vacuum-mass-spectrum.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/eb7fe6055152af4ab16f0c7c010594cf629c5ada/research/critical-3d-ising-yang-mills-transfer/work/ordinary-vacuum-mass-spectrum.md)）。

## 边际四次壳传递

**已有输入。** 在正则边际二点分支，并假设首阶四点由相应局部四次顶点描述时，Lorentzian 旧稿用高相对动量磁对与低动量磁对得到逐壳贡献；先固定壳数 $n$ 再取大尺度极限，可积累 $c n^2u_R^2$ 的正谱权。旧稿还给出带内部自旋的局部二值铁磁实现，说明有限壳数的边际顶点本身不足以排除候选。

**下一目标。** 核对原 Ising 所需的顶点输入，建立普通四点与硬软混合四点之间对增长壳数一致的比较，并控制累计误差。只有这样才能研究 $n=n(R)$ 与衰减的 $u_R$ 共同变化时能否导出矛盾。继续增加固定阶或固定壳数的计算，不会自动填补这一步。

原稿：[thermal-shell-star-flow.md](../research/critical-3d-ising-lorentzian/work/thermal-shell-star-flow.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/eb7fe6055152af4ab16f0c7c010594cf629c5ada/research/critical-3d-ising-lorentzian/work/thermal-shell-star-flow.md)）、[marginal-star-transfer-realization.md](../research/critical-3d-ising-lorentzian/work/marginal-star-transfer-realization.md)。

## 与已有研究的分工

既有会话继续沿各自入口推进；新单元接入它们的结果：

| 既有路线 | 保留的任务 | 新单元的接口 |
| --- | --- | --- |
| [gap-audit](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/ATTEMPT.md) | 原有源电流律上的真实接通与四阶缺口 | 平面路线接用残差定理，独立攻固定宏观读出 |
| [retained-cluster-growth](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/ATTEMPT.md) | FK 大子簇接通后的新增物理质量 | 无源电流路线研究另一表示的普通根体量尾 |
| [scale-polyline](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/ATTEMPT.md) | 同环境中相反重叠符号与固定磁质量的联合供应 | 保留独立的原模型四阶下界机制 |
| [三个应力单元](stress-tensor.md)及 [Atlas 原生平移 Ward](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/ATTEMPT.md) | 局部应力候选、有限范数与非零平移荷 | 共形路线处理更强的几何协变；可互供响应恒等式 |
| [三个子列唯一性单元](subsequence-uniqueness.md) | 方差归一全场律的唯一性及尺度流 | 为共形路线提供相似对称性输入，纯幂振幅另行控制 |

所有新增非高斯方案均可用旧稿尚未排除的 $q(r)\asymp r^{-3/2}\log r$ 轮廓作检验：明确哪一项新的原 Ising 估计排除它。该轮廓下已有真实四阶缺口衰减的条件性计算，见 [localized-magnetic-root-projection.md](../research/critical-3d-ising-yang-mills-transfer/work/localized-magnetic-root-projection.md)。这有助于判断一个新表示是否真正加强了结论。

## 新单元启动提示词

每条用于新会话；完整研究范围和输入链接在各自 `ENTRY.md` 中。

### ising - 两点近似重整化

```text
/goal 在 https://github.com/TheorySwampland/ising-model-cache 的 main 推进 research/critical-3d-ising-two-point-renormalization/。完整读取 ENTRY.md。
```

### ising - 共形反演

```text
/goal 在 https://github.com/TheorySwampland/ising-model-cache 的 main 推进 research/critical-3d-ising-conformal-inversion/。完整读取 ENTRY.md。
```

### ising - 共形电流输运

```text
/goal 在 https://github.com/TheorySwampland/ising-model-cache 的 main 推进 research/critical-3d-ising-conformal-current-transport/。完整读取 ENTRY.md。
```

### ising - 平面非线性读出

```text
/goal 在 https://github.com/TheorySwampland/ising-model-cache 的 main 推进 research/critical-3d-ising-plane-readout/。完整读取 ENTRY.md。
```

### ising - 热磁化转折振幅

```text
/goal 在 https://github.com/TheorySwampland/ising-model-cache 的 main 推进 research/critical-3d-ising-thermal-crossover/。完整读取 ENTRY.md。
```

### ising - 无源电流簇重尾

```text
/goal 在 https://github.com/TheorySwampland/ising-model-cache 的 main 推进 research/critical-3d-ising-vacuum-cluster-tail/。完整读取 ENTRY.md。
```
