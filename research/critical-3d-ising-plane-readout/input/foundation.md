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
| [整面非线性预测、跨面传播与有限精度检验](../../critical-3d-ising-yang-mills-transfer/work/magnetic-plane-prediction.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/606228dcc16c447eab0f7479325a261aba274f00/research/critical-3d-ising-yang-mills-transfer/work/magnetic-plane-prediction.md)），式 (9)–(12) | 在原稿选定尺度，残差方差有正下界，且跨宏观分离平面保有正常数协方差；另有平面热浴 Dirichlet 形式界。固定噪声的有限报告若超过高斯线性基准一个常数，即得非高斯子列。 |
| [平方边际分支的幂宽区间与平面残差](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-plane-residual.md)（[固定版本](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-plane-residual.md)），式 (1)–(4) | 在 $p_*=3/2$ 分支，对固定正体窗，每个充分晚的幂宽区间都能选到残差占正方差份额的原宽。证明未预设磁场高斯。 |
| [厚带 Markov 谱版本](../../critical-3d-ising-lorentzian/work/slab-markov-spectrum.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/606228dcc16c447eab0f7479325a261aba274f00/research/critical-3d-ising-lorentzian/work/slab-markov-spectrum.md)） | 厚带 Markov 谱与非线性边界信息的另一个实现，可用于调整传播节点。 |
| [原磁窗反泡下界与非高斯子列](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/606228dcc16c447eab0f7479325a261aba274f00/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)） | 严格二点增长与原磁窗的四阶下界、子列紧性相接。 |

“残差已有正常数”与“固定有限磁报告能读出正常数”是两项不同命题；后一项正是新单元主攻。薄面报告需要均方体窗逼近，负半空间体窗版本不需要该额外输入。

最新相邻接口：[应力线的单窗边界预测分解](../../critical-3d-ising-stress-renormalization/work/boundary-magnetic-prediction.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/975d12b811c0dd86b8f0932bb8197e67769b846e/research/critical-3d-ising-stress-renormalization/work/boundary-magnetic-prediction.md)）以原两点谱计算完整、线性与非线性的平移份额，并处理等时平面谱发散的情形。其式 (1)–(3) 可帮助选择动量与法向窗口；将该份额转换为固定有限体窗的非线性预测增益，仍由本单元推进。
