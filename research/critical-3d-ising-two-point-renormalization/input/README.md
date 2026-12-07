# 输入说明

初始化：2026-12-07（America/Los_Angeles）。会话建议名：**ising - 两点近似重整化**。

## 任务来源

Owner 选择只攻原模型二点函数，并指定下列两篇方法文档；主目标采用原二点下指数 $p_*<3/2$，纯幂渐近保留为加强结果。本会话 Lacia 据此设计“累计二点增益超过原模型比较代价”的粗图。已有数学结论归于链接的原始研究稿。

## 启动阅读

1. 读 [problem.md](problem.md)，固定原模型与下指数目标。
2. 读 [foundation.md](foundation.md)，接入二点、紧性与模型比较的已有结果。
3. 读 [direction.md](direction.md)，持有完整证明粗图，按具体节点选择原稿。

首先读取 foundation 中的原二点指数与磁壳增长接口，确认 $p_*$ 的量词，再按所选模型调节读取二次热响应、局部漂移和谱参考。轴向斜率、热流窗口与协方差唯一性判据可辅助比较；它们的收敛不是主目标的前提。原稿条件与采用版本在本单元的持续记录中维护。

## 当前方法基线

- [受控近似重整化](../../../../../research-discussion/topic/approximate-renormalization/approximate-renormalization.zh.md)（[固定版本](https://github.com/ACACIA0047/research-discussion/blob/9853052aff72192540bd544f52c6c72da068a51c/topic/approximate-renormalization/approximate-renormalization.zh.md)）：每层可调节模型和粗粒化，控制累计偏离，将所需性质传回原模型。
- [证明普适类](../../../../../research-discussion/topic/ai-research-method/proof-universality-class.zh.md)（[固定版本](https://github.com/ACACIA0047/research-discussion/blob/9853052aff72192540bd544f52c6c72da068a51c/topic/ai-research-method/proof-universality-class.zh.md)）：从完整粗图进入局部，携带关系、余量与差额返回整图，调整分工后继续推进。

两篇提供研究方法。direction 中以可计算增益与累计代价比较，是一张可闭合的初始粗图；具体模型调节、误差传播与正净增益仍待建立，可随局部所得共同调整。

## 分工与记录

[全场唯一性 Scale Path 入口](../../critical-3d-ising-uniqueness-scale-path/ENTRY.md)（[固定版本](https://github.com/ACACIA0047/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-scale-path/ENTRY.md)） 继续研究完整场律。本单元以原二点下指数的严格改善为目标，接用相邻单元的原谱与比较结果；高阶对象只按二点证明需要使用。

本单元的新推导、状态与失败分析写入自身目录，输入所列其他单元只读。初始化只提供任务和输入，不登记新研究结论。总体路线与启动提示词见 [sidecar/research-route.md](../../../sidecar/research-route.md)。
