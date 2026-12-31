# 输入说明

初始化：2026-12-07（America/Los_Angeles）。会话建议名：**ising - 两点近似重整化**。

## 任务来源

Owner 选择只攻原模型二点函数，并指定下列两篇方法文档；当前优先主目标为 $G(x)\sim A|x|^{-p}$ 的固定振幅纯幂渐近，$p_*<3/2$ 作为阶段目标。本会话 Lacia 据此设计“稳定二点形状、控制累计归一化并返回原模型”的完整粗图，同时保留累计净增益的阶段路线。已有数学结论归于链接的原始研究稿。

## 启动阅读

1. 读 [problem.md](problem.md)，固定原模型、纯幂主目标与严格指数阶段目标。
2. 读 [foundation.md](foundation.md)，接入二点、紧性与模型比较的已有结果。
3. 读 [direction.md](direction.md)，持有完整证明粗图，按具体节点选择原稿。

首先读取 foundation 中的原二点与尺度选择、精确归一化尺度流和振幅比较，再按所选模型调节读取二次热响应、局部漂移与谱参考。原二点指数及磁壳增长接口用于阶段目标。轴向斜率、热流窗口和协方差唯一性判据可作为主路线的实现；其实际收敛及有限正振幅仍需证明。原稿条件与采用版本在本单元的持续记录中维护。

## 当前方法基线

- [受控近似重整化](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/approximate-renormalization.zh.md)（[固定版本](https://github.com/ACACIA0047/research-discussion/blob/9853052aff72192540bd544f52c6c72da068a51c/topic/approximate-renormalization/approximate-renormalization.zh.md)）：每层可调节模型和粗粒化，控制累计偏离，将所需性质传回原模型。
- [证明普适类](https://github.com/ACACIA0047/research-discussion/blob/main/topic/proof-universality-class/proof-universality-class.zh.md)（[固定版本](https://github.com/ACACIA0047/research-discussion/blob/9853052aff72192540bd544f52c6c72da068a51c/topic/ai-research-method/proof-universality-class.zh.md)）：从完整粗图进入局部，携带关系、余量与差额返回整图，调整分工后继续推进。

两篇提供研究方法。direction 中的初始粗图将形状、指数、累计振幅和原模型比较放在一起；具体模型调节、收敛与误差传播仍待建立，可随局部所得共同调整。累计增益超过代价提供阶段目标的独立完成判据。

## 分工与记录

[全场唯一性 Scale Path 入口](../../critical-3d-ising-uniqueness-scale-path/ENTRY.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-scale-path/ENTRY.md)） 继续研究完整场律。本单元优先推进原二点的固定振幅纯幂，以严格下指数界作为阶段目标，接用相邻单元的原谱与比较结果；高阶对象只按二点证明需要使用。

本单元的新推导、状态与失败分析写入自身目录，输入所列其他单元只读。初始化只提供任务和输入，不登记新研究结论。总体路线与启动提示词见 [sidecar/research-route.md](../../../sidecar/research-route.md)。
