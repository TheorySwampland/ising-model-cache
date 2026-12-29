# 既有结论与原稿

初始化：2026-12-07（America/Los_Angeles）。下表是仓内已有证明稿的输入索引，保留原稿的模型、假设与量词；本次初始化未另作数学复核。每条同时给本机路径与固定 GitHub 版本。后续使用有更正的原稿时，在本单元记录采用版本。

## 共同原模型与归一化

固定三维最近邻、单位耦合、零场、临界自由边界无限体积 Ising 态。取固定非负光滑紧支窗 $\psi$，需要尺度流时取其原稿规定的径向平台窗，定义

$$
V(a)=\mathbb E\left(\sum_x\psi(ax)\sigma_x\right)^2,\qquad
b(a)=V(a)^{-1/2},\qquad X_a(f)=b(a)\sum_xf(ax)\sigma_x.
$$

不同窗口自行方差归一时，保留它们相对于同一 $b(a)$ 的方差比。#13 的固定纯幂归一化另为 $c a^{3-\Delta}\sum_xf(ax)\sigma_x$，其中 $c,\Delta$ 固定。

| 已有基础 | 原稿及使用范围 |
| --- | --- |
| 方差归一的非零子列与全部混合矩 | [单窗紧性、同子列全部混合矩与矩确定性](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/compactness-route.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/compactness-route.md)）：任意格距序列可再取场律收敛子列；同一子列上全部 Schwartz 混合矩收敛，固定有限源有共同指数矩，矩确定性可用。 |
| Euclidean 对称性与反射正性 | [全场 Euclidean 对称性与反射正性](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md)）；[Euclidean 切线采用复核](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/euclidean-tangent-adoption-review.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-2/msg/euclidean-tangent-adoption-review.md)）。使用原稿的全场律与多项式反射正性结论。 |
| 分离点正则性与点态极限 | [分离点 Schwinger 函数的实解析性](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md)）；[同子列的格点高阶关联收敛](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)）。分离点紧集的结论不自动控制新复合算符的碰撞。 |
| 非零 OS 的选择 | [无接触项切线与非零 OS 选择](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)）：有特殊无接触项切线及非零反射范数的选择结论；普通方差为一不能替代这一选择。 |
| 唯一性、尺度与振幅 | [归一化尺度流与唯一性接口](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/normalization-flow.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/normalization-flow.md)）：归一化尺度流已有；全律唯一性可推出尺度协变与正则变化。固定纯幂还须慢变振幅收敛到有限正数。 |
| 高斯判据的修正版本 | [修正后的高斯检测判据](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)）。采用修正后的检测链，不引用已经撤回的早期全阶累积量断言。 |

[Atlas #89 的方差归一子列题面](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0089-ising-subsequential-qft-existence/problem.md)（[固定版本](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0089-ising-subsequential-qft-existence/problem.md)） 与 [comparator A–E 的归一化与目标](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.md)（[固定版本](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.md)） 允许随格距变化的归一化；[Physics Atlas #13 原题面](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/problem.md)（[固定版本](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/problem.md)） 另要求固定纯幂、全尺度、非高斯与完整共形。[固定纯幂的条件性端点结论](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/endpoint-tightness-gaussian-alternative.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/endpoint-tightness-gaussian-alternative.md)） 是旧稿的条件性纯幂端点结果，其磁化率上界尚不能作为无条件输入。

详尽的跨单元基础索引见 [uniqueness-source-flow/input/foundation.md](../../critical-3d-ising-uniqueness-source-flow/input/foundation.md)。

## 本路线已经取得的输入

| 输入 | 结论与范围 |
| --- | --- |
| [原电流换源、占据响应与 pivotal 预算](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/current-source-transport.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/current-source-transport.md)） | 有限图换源等式、四点占据减 pivotal 分解、同源的 incident-edge 损失预算、全偶数阶源流比较均已有。连续导数及 Ward 等价式保留原文 “Weak conformal limit” 的全部假设。 |
| [真实键耦合导数与旁观源误差](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/source-bond-defect.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/source-bond-defect.md)） | 真实键重加权为精确等式；原稿假设下旁观源误差为 $O(a^{2\Delta-1})$。远键比较要求有界总耦合变差与宏观分离，不能直接覆盖无限增长的改键预算。 |
| [特殊共形 Ward 与几何接触项移除](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/angular-conformal-ward.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/angular-conformal-ward.md)） | 几何 Ward 算子的接触项移除桥梁；采用其矩界、局部可积性与几何算子的范围。 |
| [Ward 到有限 Möbius 变换的桥梁](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/conformal-bridge.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/conformal-bridge.md)） | 分离点正则性、完整相似对称性及特殊共形 Ward 给出允许域内有限 Möbius 协变。 |

需要传极限的是原稿指定的组合响应；全局 pivotal 概率或占据加权项的各自极限并未由组合收敛自动给出。源移动后的接通锚点按原公式保留。
