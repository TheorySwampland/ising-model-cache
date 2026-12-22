# 输入说明

* [foundation.md](foundation.md)：2026-12-07 补充的既有基础与原稿索引，同时提供本机路径和固定版本；集中列明非零子列、全部矩、Euclidean 对称、聚类、尺度流以及接触项的适用范围。

## 任务与方法

* [problem.md](problem.md)：Owner 指定的应力子问题及其完成目标；母题全文由其中的固定链接保留。
* [direction.md](direction.md)：本单元获准采用的证明思想与初始粗图。待证节点是研究设计，可在探索中细化、形变。
* [受控近似重整化](https://github.com/ACACIA0047/research-discussion/blob/9853052aff72192540bd544f52c6c72da068a51c/topic/approximate-renormalization/approximate-renormalization.zh.md)、[证明普适类](https://github.com/ACACIA0047/research-discussion/blob/9853052aff72192540bd544f52c6c72da068a51c/topic/ai-research-method/proof-universality-class.zh.md)：Owner 指定的方法文档；它们负责研究组织与路线设计，不提供 Ising 的数学定理。

## 先读的已有工作

读取当前 Ward attempt 的 [ATTEMPT.md](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/ATTEMPT.md)，以及下列三份原稿。较长状态文档按当前问题定位相关部分。

1. [exact-spin-ward-contact.md](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md)：原态精确接触与四次、六次体项。
2. [native-ward-multipole.md](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-multipole.md)：已支付的单局部 slot 部分和剩余连通结构。
3. [native-ward-split-orbit.md](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-split-orbit.md)：局部散度修正下的轨道障碍。

## 本路线的主要原稿

* [精确闭 collar 源平移、面积级障碍及 signed curvature](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/closed-collar-rewire-ward.md)。
* [面积最优闭 collar 构造](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/area-optimal-closed-collar.md)。
* [保持全部外源响应的条件滤波](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/checkerboard-exterior-filter.md)。
* [固定 Ward 目标的双壁平均](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/fixed-target-averaged-ward-test.md)。
* [临界外部条件化的方差衰减](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/critical-exterior-variance-power.md)。
* [宏观块有限精度源输运](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/macroscopic-metric-source-transport.md)。
* [紧支剪切的源接触](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/compact-shear-source-contact.md)。
* [早期 Ward 桥梁与插入框架](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md)。
* [完整源 collar 与热方向减除](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/complete-source-stress-collars.md)。

## 来源与证明地位

固定分析基线为 `ising-model@36e3c9e22d37`、`ising-model-cache@244bb21a1e93`、上述 Ward attempt 的 `65ed54f37252`，方法文档取 `research-discussion@9853052aff72`。以上 Ising 材料是仓库作者的探索稿；使用结论时保留原假设、归一化、尺度族及未付项，公开文献中的定理按其原文引用。

可查看参考仓库最新状态以发现后续更正。旧入口中的目标、待办与额外限制不自动替代本单元任务。已有同名量需按原律、源和候选算符匹配后接入粗图。

本地对应仓库位于 `/Users/Reiko/Project/Research/Topic/ising-model`、`/Users/Reiko/Project/Research/Topic/ising-model-cache`、`/Users/Reiko/Project/Research/research-atlas-cache` 与 `/Users/Reiko/Project/Research/research-discussion`；云端可直接读取上述固定链接。
