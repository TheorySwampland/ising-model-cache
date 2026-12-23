# 既有结论与原稿

初始化：2026-12-07（America/Los_Angeles）。这里的“已有”指仓内原稿已给出论证；本次初始化整理采用范围，不另作独立数学复核。每项链接本机文件与固定 GitHub 版本，采用时保留原文假设及后续更正。

## 下指数与原磁壳的接口

本单元使用 $p_*=\liminf[-\log q(n)/\log n]$。下指数容许尺度振荡；证明严格小于 $3/2$ 完成阶段目标。主目标是固定振幅纯幂 $G(x)\sim A|x|^{-p}$，需要继续控制全尺度形状和归一化。

[普通无源根与原磁谱，式 (13)–(14)](../../critical-3d-ising-yang-mills-transfer/work/ordinary-vacuum-mass-spectrum.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-yang-mills-transfer/work/ordinary-vacuum-mass-spectrum.md)）明确处理无需完整幂极限的下指数。其原磁壳论证以 $a_j=2^{3j}q(2^j)^2$、$S_j=1+\sum_{i\le j}a_i$ 记录增长，再通过原反泡下界传入四阶缺口。这里接用指数与磁壳接口，模型调节仍围绕二点展开。

## 原二点与尺度选择

| 输入 | 能直接接入的内容与范围 |
| --- | --- |
| [逐点 Yukawa 展开与相对误差求和](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)） | 原格 $G$ 与由实际轴谱定义的径向 Yukawa 核之差为 $O(\lvert x\rvert^{-2})$，各固定格差分有相应阶数。原稿进一步给出全大半径相对渐近，以及几何半径上方向一致的相对误差求和。依赖其所列复解析与磁转移谱支撑输入；径向 Laplace 振幅仍未选定。 |
| [相邻轴向二点与协方差唯一性](../../critical-3d-ising-uniqueness-scale-path/work/axial-step.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-scale-path/work/axial-step.md)） | $s_n=n\log[q(n)/q(n+1)]$ 有有限极限，当且仅当方差归一协方差全实格距唯一；极限核为 $c_{\psi,p}\lvert x\rvert^{-p}$，$1\le p\le3/2$。这选择归一化形状，尚不选择原 $q$ 的固定振幅。 |
| [单钉格键与有限对数窗口比较](../../critical-3d-ising-uniqueness-source-flow/work/heat-boundary-selection.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-source-flow/work/heat-boundary-selection.md)） | 任意一个固定 $D>0$ 的单钉格键读数收敛可选定整个协方差。对两个真实尺度的热历程，球内形状差由有限过去窗口的边界读数差与指数衰减尾控制；边界读数的实际 Cauchy 性仍待证。 |
| [径向动量剖面与谱方差](../../critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md)） | 相对角向误差趋零，轴向动量剖面的正则变化等价于协方差唯一；正谱结构本身仍容许径向尺度漂移。 |
| [精确尺度流、正则变化与振幅](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/normalization-flow.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/b494318b12c74b9a4a945935ab8234d14b7959a7/research/critical-3d-ising-conformal-limit/work/normalization-flow.md)） | 精确归一化尺度关系及共同倍率上下界已有。唯一协方差可推出运行归一化正则变化；有限正的慢变振幅仍需要额外控制。 |
| [单窗紧性与同子列全部混合矩](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/compactness-route.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/b494318b12c74b9a4a945935ab8234d14b7959a7/research/critical-3d-ising-conformal-limit/work/compactness-route.md)） | 实际窗方差归一场已有非零子列；沿同一场律收敛子列全部 Schwartz 混合矩收敛，具有共同指数矩与矩确定性。原二点纯幂若建立，可按真实方差渐近转换归一化。 |

完整的对称性、OS 选择与高阶接口见 [共享基础与原稿索引](../../critical-3d-ising-uniqueness-source-flow/input/foundation.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-source-flow/input/foundation.md)）；这些结论用于接通父题，不增加本单元的高阶完成目标。

## 可用于模型调节和振幅比较的旧工作

| 输入 | 已有内容与边界 |
| --- | --- |
| [旧 session 6 的指数与固定振幅任务](../../critical-3d-ising-conformal-limit-phase-2-session-6/input/direction.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-conformal-limit-phase-2-session-6/input/direction.md)） | 区分指数存在、正则变化与固定振幅，并指出有符号对数原函数收敛才是振幅的直接对象。本单元沿用该区分，以原二点和近似轨迹重新组织任务。 |
| [有限局部缺陷的归一化漂移](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/local-normalization-drift.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/local-normalization-drift.md)） | 原临界 Ising 的固定有限自旋缺陷给参考方差比及其对数导数 $O(R^{-1})$ 的误差，可积漂移已有。随尺度变化的局部先验另有速度成本；宏观整面或广延相互作用改变需要新比较。 |
| [实际二次热响应的比较](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/quadratic-thermal-source-control.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/quadratic-thermal-source-control.md)） | 有限零场铁磁二体模型、非负成对调节方向上，实际二次热响应控制完整磁源响应。可用其二次比较设计一层调节；临界补偿后的有符号组合仍需相应估计。 |
| [软自旋与自身符号场的固定振幅匹配](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/fixed-scalar-amplitude-transport.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/fixed-scalar-amplitude-transport.md)） | 临界软自旋与该同一模型自身符号场之间有固定标量匹配及相应紧参数范围的输入。它提供调节时的局部振幅参考；不同临界模型的宏观二点一致性另待比较。 |

## 严格指数的接口

阶段目标为 $p_*<3/2$。若进一步研究下端点，[原平方泡与严格异常幂的条件输入](../../critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md)） 给出的严格异常幂依赖相邻稿尚待独立复核的四点下界，地位见 [源流单元的证明状态](../../critical-3d-ising-uniqueness-source-flow/output/status.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-source-flow/output/status.md)）。若采用它排除下端点，记录这项依赖；也可从近似轨迹的终端与原模型比较独立取得严格范围。

严格 $p_*<3/2$ 可交给 [原磁窗反泡下界与非高斯子列](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)） 的原磁窗缺口桥梁。该非高斯应用是阶段成果的下游；本单元继续以原二点的固定振幅纯幂闭合主证明图。
