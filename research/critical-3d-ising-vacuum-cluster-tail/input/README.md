# 输入说明

初始化：2026-12-07（America/Los_Angeles）。会话建议名：**ising - 无源电流簇重尾**。

## 来源与地位

Astra Pro 的第三条重启建议；本会话 Lacia 将建议组织为本启动单元。路线建议与原始数学证明分别追溯；初始化只建立研究任务，不登记新定理。

Astra Pro 建议来自 Owner 贴回的[路线评估原文](https://chatgpt.com/share/6b1714ec-0634-83e8-bf5e-42149b01aaed)。其原评估快照为 Ising cache `eb7fe6055152af4ab16f0c7c010594cf629c5ada` 与 Atlas `6d9e0cf9c413bc8513dcd1e572b48dcaef29c6a2`；本输入采用 foundation 中所链接的本机原稿及固定版本。

## 启动阅读

1. 读 [problem.md](problem.md)，确定原模型、目标与量词。
2. 读 [foundation.md](foundation.md)，接入已经取得的子列、混合矩、对称性及路线专用结论。
3. 读 [direction.md](direction.md)，持有完整证明粗图并选择进入点。
4. 按下列顺序进入决定本路线的原稿，其余引用随所用节点读取：

- [普通无源根的体量尾与磁谱](../../critical-3d-ising-yang-mills-transfer/work/ordinary-vacuum-mass-spectrum.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/606228dcc16c447eab0f7479325a261aba274f00/research/critical-3d-ising-yang-mills-transfer/work/ordinary-vacuum-mass-spectrum.md)）。
- [普通根三访、半径上盖与方差损](../../critical-3d-ising-yang-mills-transfer/work/critical-vacuum-root-radius.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/606228dcc16c447eab0f7479325a261aba274f00/research/critical-3d-ising-yang-mills-transfer/work/critical-vacuum-root-radius.md)）。
- [普通根与带标根的体量输运](../../critical-3d-ising-yang-mills-transfer/work/short-root-mass-transport.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/606228dcc16c447eab0f7479325a261aba274f00/research/critical-3d-ising-yang-mills-transfer/work/short-root-mass-transport.md)）。
- [原磁窗反泡下界与非高斯子列](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/606228dcc16c447eab0f7479325a261aba274f00/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)）。
- [FK retained-cluster-growth](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/ATTEMPT.md)（[固定版本](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/ATTEMPT.md)）。

## 当前方法基线

- [受控近似重整化](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/approximate-renormalization.zh.md)（[固定版本](https://github.com/ACACIA0047/research-discussion/blob/9853052aff72192540bd544f52c6c72da068a51c/topic/approximate-renormalization/approximate-renormalization.zh.md)）：逐层调节模型与粗粒化，控制偏离的累计影响，把所需性质传回原模型。
- [证明普适类](https://github.com/ACACIA0047/research-discussion/blob/main/topic/proof-universality-class/proof-universality-class.zh.md)（[固定版本](https://github.com/ACACIA0047/research-discussion/blob/9853052aff72192540bd544f52c6c72da068a51c/topic/ai-research-method/proof-universality-class.zh.md)）：保持从假设通向目标的完整证明粗图，在局部细化与整体调整之间往返。

两篇均由 Owner 指定，提供研究方法，不提供本单元尚缺的 Ising 估计。方向文件中的切入点可随新结果调整。历史 non-gaussian-principle.md 的适用数学边界随命题核对，研究组织采用上述当前方法。

## 工作范围

已有原稿和相邻单元为只读参考，新推导写本单元。输入表中的“已有”指相应仓内稿已经给出论证，条件性命题保留其前提；后续更正与采用范围写入自己的持续记录。

总体分工与建议来源见 [路线索引](../../../sidecar/research-route.md)。最终采用的定理和当前状态由本单元成果记录维护。
