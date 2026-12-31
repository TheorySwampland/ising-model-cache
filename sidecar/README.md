# 三维临界 Ising 研究入口

更新：2026-12-07（America/Los_Angeles）。本目录提供方法导航、路线建议与历史记录。研究任务和结论的证明状态以各单元的 `ENTRY.md`、原稿及复核为准。

## 当前方法基线

| 文档 | 用途 |
| --- | --- |
| [受控近似重整化](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/approximate-renormalization.zh.md)（[GitHub](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/approximate-renormalization.zh.md)） | 逐层调节模型，控制累积偏离，将近似轨迹上的性质传回原模型 |
| [证明普适类](https://github.com/ACACIA0047/research-discussion/blob/main/topic/proof-universality-class/proof-universality-class.zh.md)（[GitHub](https://github.com/ACACIA0047/research-discussion/blob/main/topic/proof-universality-class/proof-universality-class.zh.md)） | 持有完整证明粗图，在局部细化与整体调整之间往返 |

两篇均由 Owner 指定，正文在 `research-discussion` 维护。

路线启发：[让短程相互作用的信息保留到 IR](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md)——把短程结构的跨尺度传递放进证明粗图，讨论局部应力、平面读出与近似重整化中的具体含义。

## 路线入口

| 文档 | 内容 |
| --- | --- |
| [研究路线、来源与启动入口](research-route.md) | 六个单元的正式入口与简短启动提示词，含新增的两点近似重整化，标注建议来源；边际四次壳传递保留备用 |
| [局部应力与平移 Ward](stress-tensor.md) | 原生算符、近似重整化、区域重建三个已建单元及启动入口 |
| [子列唯一性](subsequence-uniqueness.md) | 源流、Scale Path、FK 几何三个已建单元及启动入口 |

共享基础见 [既有结论与原稿索引](../research/critical-3d-ising-uniqueness-source-flow/input/foundation.md)。固定纯幂归一化的核查结论及其与 #89、comparator A、#13 的区别，见 [各路线的共同出发点](research-route.md#共同出发点)。

## 历史记录

| 日期 | 文档 |
| --- | --- |
| 2026-10-28 | [第二阶段十个研究方向](history/20261028-direction.md) |
| 2026-11-23 | [BT27／SP17 的非高斯性研究原则](history/20261123-non-gaussian-principle.md) |
| 2026-12-01 | [给洛伦兹与 SPDE 单元的留言](history/20261201-unit-comment.md) |
| 2026-12-07 | [基础输入补充与会话通知](history/20261207-foundation-notice.md) |

历史页保留当时的判断、适用范围和会话名称，供追溯引用。
