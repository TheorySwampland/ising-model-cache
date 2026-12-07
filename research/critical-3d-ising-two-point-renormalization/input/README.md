# 输入说明

初始化：2026-12-07（America/Los_Angeles）。会话建议名：**ising - 两点近似重整化**。

## 任务来源

Owner 选择只攻原模型二点函数，并指定下列两篇方法文档。本会话 Lacia 提出“可算近似轨迹、原二点比较、累计归一化”共同闭合的粗图，Owner 随后要求建立本单元。路线设计归于本会话；已有数学结论归于链接的原始研究稿。

## 启动阅读

1. 读 [problem.md](problem.md)，固定原模型和完整二点目标。
2. 读 [foundation.md](foundation.md)，接入二点、紧性与振幅的已有结果。
3. 读 [direction.md](direction.md)，持有完整证明粗图，按具体节点选择原稿。

首先使用的三个二点接口为 [逐点 Yukawa 展开与相对误差求和](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)（[固定版本](https://github.com/ACACIA0047/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)）、[相邻轴向二点与协方差唯一性](../../critical-3d-ising-uniqueness-scale-path/work/axial-step.md)（[固定版本](https://github.com/ACACIA0047/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-scale-path/work/axial-step.md)）、[单钉格键与有限对数窗口比较](../../critical-3d-ising-uniqueness-source-flow/work/heat-boundary-selection.md)（[固定版本](https://github.com/ACACIA0047/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-source-flow/work/heat-boundary-selection.md)）。模型调节进入具体证明时，再按其真实范围读取旧 session 6 的局部漂移、二次热响应和软自旋振幅匹配。原稿条件与采用版本在本单元的持续记录中维护。

## 当前方法基线

- [受控近似重整化](../../../../../research-discussion/topic/approximate-renormalization/approximate-renormalization.zh.md)（[固定版本](https://github.com/ACACIA0047/research-discussion/blob/9853052aff72192540bd544f52c6c72da068a51c/topic/approximate-renormalization/approximate-renormalization.zh.md)）：每层可调节模型和粗粒化，控制累计偏离，将所需性质传回原模型。
- [证明普适类](../../../../../research-discussion/topic/ai-research-method/proof-universality-class.zh.md)（[固定版本](https://github.com/ACACIA0047/research-discussion/blob/9853052aff72192540bd544f52c6c72da068a51c/topic/ai-research-method/proof-universality-class.zh.md)）：从完整粗图进入局部，携带关系、余量与差额返回整图，调整分工后继续推进。

两篇提供研究方法，具体收缩、误差传播与振幅求和是本单元需要建立的内容。direction 中的收缩递推是一种可闭合的初始实现，可随局部所得调整。

## 分工与记录

[全场唯一性 Scale Path 入口](../../critical-3d-ising-uniqueness-scale-path/ENTRY.md)（[固定版本](https://github.com/ACACIA0047/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-scale-path/ENTRY.md)） 继续研究完整场律。本单元以固定振幅的原二点为目标，接用相邻单元的原谱与比较结果；高阶对象只按二点证明需要使用。

本单元的新推导、状态与失败分析写入自身目录，输入所列其他单元只读。初始化只提供任务和输入，不登记新研究结论。总体路线与启动提示词见 [sidecar/research-route.md](../../../sidecar/research-route.md)。
