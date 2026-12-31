# 本机材料

所有与原问题有关的本机尝试都可进入[证明图](../proof-graph.md)，包括完整推导、条件估计、反例、失败尝试和有限尺度数据。下面是定位入口。按当前节点取用原稿，保留它的模型、量词与证明状态。各仓库链接按本机 Research 工作区的相对位置排列。

## Ising

| 想找什么 | 从哪里进入 |
| --- | --- |
| 旧仓的历次尝试与相互依赖 | [旧仓全部研究单元](https://github.com/TheorySwampland/ising-model/tree/main/research) · [Finding DAG](https://github.com/TheorySwampland/ising-model/blob/main/navigation/index/INDEX.md) · [全项目会话记录](https://github.com/ACACIA0047/research-task/blob/main/task/ising-model/session.md) |
| 缓存仓历次尝试，包括未收入旧 DAG 的原稿 | [缓存仓全部单元](../../) · [第二阶段十个单元的方向索引](../../../sidecar/history/20261028-direction.md) |
| 启动和单步中已经做过的构造 | [第二单元的 Bałaban 异常区及真实带源律](../../critical-3d-ising-conformal-limit-phase-2-session-2/output/status.md) · [第五单元的精确分块与作用](../../critical-3d-ising-conformal-limit-phase-2-session-5/output/status.md) · [上一单元的 YM 迁移汇总](../../critical-3d-ising-free-tangent/output/ym-transfer.md) |
| 原磁场的两点条件、动力学读数和子列证据 | [洛伦兹](../../critical-3d-ising-lorentzian/output/status.md) · [SPDE](../../critical-3d-ising-spde/output/status.md) · [非高斯切向](../../critical-3d-ising-non-gaussian-tangent/output/status.md) · [OPE 尺度](../../critical-3d-ising-ope-scale/output/status.md) · [磁化与几何连接](../../critical-3d-ising-magnetization-link/output/status.md) |
| 有限盒数据、实验与检索线索 | [随机电流的有限盒数据](../../critical-3d-ising-current-numerics/output/result.md) · [SPDE 探针输出](../../critical-3d-ising-spde/output/) · 旧 DAG 的导航实验与原稿指针（旧仓 `exp` 分支的 `experiment/LOG.md`，该分支未公开） |
| Atlas 独立尝试及非零子列的已知部分 | [第 13 题全部尝试](https://github.com/TheorySwampland/research-atlas-cache/tree/main/problem/0013-three-dimensional-ising-limit/attempt) · [分离四点与尺度子列的 B、D 尝试](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/ATTEMPT.md) · [第 89 题的结论与范围](https://github.com/ACACIA0047/research-task/blob/main/problem/ising-q-v-89/status.toml) · [相应 Lean 尝试](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/nonzero-qft/ENTRY.md) |

旧仓的完整共形极限题面和第 89 题的非零场结论给出了不同范围的材料。本单元终点由[场命题](../proof-graph.md)规定。两点充分条件、在变形测度下得到的四点和有限体积信号，各自带着原有前提进入图。

三维轴向两点的严格边界仍可直接对照原定理。Duminil-Copin–Panis 的定理 1.3 只用原格；代入 $q(r)\asymp r^{-3/2}(\log r)^\alpha$，式 (1.13) 容许 $\alpha>0$，定理 1.5 在指数存在时给 $\eta\le1/2$。Reehorst 的认证排除则从幺正共形理论及 $\Delta_\sigma\in[0.505,0.5405]$ 等谱条件启动，定理 2(iii) 另需把该理论认同为原格临界极限。这里需要排除的两点端点对应 $\Delta_\sigma=3/4$。两项结果都按原文的输入范围使用。[Duminil-Copin–Panis，定理 1.3–1.5](https://arxiv.org/html/2404.05700v2#S1.SS1) · [Reehorst，定理 2](https://arxiv.org/html/2610.20701v1#S8)

## Yang–Mills

* 各子命题的结论、证明分工和迁移理由见[选用的 Yang–Mills 子命题](yang-mills.md)。YM 匹配类以 11 月稿 §54 的分离三点探针、§60.1 的物理定标和定理 71.1(2) 的原模型匹配为据。[11 月手稿 §54](https://github.com/CAMELLYA8000/gauge-theory--manuscript--openai--20261115/blob/main/continuum-yang-mills-theory.pdf#page=448)
* 读十月构造的整体结构可从 Humanise YM 专著开头入手。第 4–9 章是单步，第 10 章是共同尺度安排，第 11 章是插入。第 17 章另证迹二点律，该专著中开放的构造输入见第 19 章和进度说明。[专著](https://github.com/CAMELLYA8000/pure-yang-mills--manuscript--hairer/blob/main/manuscript/HumanizeYM_v3/monograph.pdf) · [进度说明](https://github.com/CAMELLYA8000/pure-yang-mills--manuscript--hairer/blob/main/manuscript/HumanizeYM_v3/PROGRESS.md)
* 11 月稿第 I–V 部分中，§6、§20 概览构造及插入，§49 和 §94 定位扰动匹配及其应用。需要到声明一级时，按架构、术语和来源表查两版 Lean。[11 月手稿](https://github.com/CAMELLYA8000/gauge-theory--manuscript--openai--20261115/blob/main/continuum-yang-mills-theory.pdf) · [架构](https://github.com/CAMELLYA8000/pure-yang-mills--manuscript--hairer/blob/main/blueprint/outline.md) · [记号](https://github.com/CAMELLYA8000/pure-yang-mills--manuscript--hairer/blob/main/blueprint/glossary.md) · [逐项来源](https://github.com/CAMELLYA8000/pure-yang-mills--manuscript--hairer/blob/main/manuscript/HumanizeYM_v3/audit/terminology.md) · [10 月 Lean](https://github.com/CAMELLYA8000/pure-yang-mills--lean--openai--20261028) · [11 月 Lean](https://github.com/CAMELLYA8000/pure-yang-mills--lean--openai--20261104)
* 涉及版本差异时，还可用工作组的带注释例子和 10、11 月存在性论证对照。[工作组例子](https://github.com/CAMELLYA8000/pure-yang-mills--assessment--yangmillsgroup/blob/main/docs/examples/README.md) · [两版对照](https://github.com/CAMELLYA8000/gauge-theory--index--yangmillsgroup/blob/main/reviews/openai-20261104/docs/existence/october-november-existence-comparison.pdf)

研究方式及上轮的偏差记录在[三维 Ising 案例](https://github.com/ACACIA0047/research-discussion/blob/main/topic/proof-universality-class/case-critical-ising-non-gaussianity.zh.md)。
