# 局部应力与平移 Ward 的研究单元

日期：2026-12-07。三条路线共同服务 Physics Atlas #13 的局部 stress tensor，先完成平移 Ward 恒等式。各单元持有从原模型到目标的完整证明粗图，可独立启动；其任务以各自 `ENTRY.md` 为准。本页提供非权威导航。

三个入口均已补充各自的 `input/foundation.md`，可直接调用已取得的磁场子列、矩、Euclidean 对称、聚类、尺度流与接触分裂，并区分任意切线与选定特殊切线。2026-12-07 的更新范围与通知提示词见 [历史记录](history/20261207-foundation-notice.md)。

## 单元

| 路线 | 证明思想 | 入口 |
| --- | --- | --- |
| 原生算符 | 联合选择局部应力、混合和改进项，使同一候选的插入控制与带符号散度余项一起闭合 | [stress-renormalization](../research/critical-3d-ising-stress-renormalization/ENTRY.md) |
| 近似重整化 | 每层调节模型并粗粒化，携带磁源和几何源，将可控终端的局部应力与 Ward 关系传回原模型 | [stress-scale-path](../research/critical-3d-ising-stress-scale-path/ENTRY.md) |
| 区域重建 | 从精确区域平移响应构造受控通量，经拼接与形变相容性重建局部应力密度 | [stress-reconstruction](../research/critical-3d-ising-stress-reconstruction/ENTRY.md) |

三条路线都以两个相隔固定宏观距离的磁源作为自然检验，并将所得接回同一局部应力的完整平移 Ward 结构。原生连通关联、低能转移电流与 OS 范数是第一条路线可以共同使用的环节。各单元自行维护当前粗图及其差额；共享结果时匹配原态、归一化、源、尺度族与候选算符。

## 已有工作的最佳入口

| 已有构造 | 当前可用结果 | 距目标尚缺 |
| --- | --- | --- |
| [原生条件分部积分](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md) | 所有固定磁阶的精确接触，双线性吸收后留下四次、六次体项 | 余项带符号响应趋零，以及同一候选的局部插入控制 |
| [完整源局部应力约化](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/stress-linear-reduction.md)与[色分解](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/stress-vector-color-reduction.md) | 高条件 chaos 及部分高色响应已控制，剩余项明确 | 低阶增强奇响应与张量匹配 |
| [联合谱控制](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/even-sector-spectral-certificate.md)与[对角 OS 界](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/diagonal-os-response.md) | 特定 seed 的五次联合谱尾、对角张量 Dirichlet 型界 | 更强低谱控制及同一 Ward 候选的统一界 |
| [低能转移电流](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/flat-shear-transfer-current.md) | 精确平移插入、具体局部电流和有缓冲的高能截断 | 低能电流比较及局部闭通量 |
| [精确闭 collar 平移](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/closed-collar-rewire-ward.md) | 全部 buffered 内外源的正确平移响应，明确的线性化曲率差 | 受控通量代表、区域相容性与局部密度 |
| [精确源输运](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/macroscopic-metric-source-transport.md)与[外源滤波](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/checkerboard-exterior-filter.md) | 实际源可输运；外部响应可在特定滤波下保持 | 改变模型后的误差、剩余慢谱质量及最终局部性 |
| [Gaussian/Coulomb 分支](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/coulomb-lattice-stress-contact.md) | 在高斯磁场矩极限前提下构造单应力的全部磁源接触 | 将其前提或相应构造接到所需的原模型极限 |

这些结果均按原稿的作者探索地位使用。每个单元的 `input/README.md` 给出固定提交和主要原稿；初始路线未将局部张量或平移 Ward 记为已经完成。

## 启动

本地会话指定完整单元路径并完整读取 `ENTRY.md`。云端会话指定仓库 `https://github.com/TheorySwampland/ising-model-cache`、分支 `main` 和表中对应的 `research/critical-3d-ising-stress-…/`。

通用云端提示词：

```text
/goal 在 https://github.com/TheorySwampland/ising-model-cache 的 main 分支推进研究单元 `research/<unit>/`。完整读取该单元的 ENTRY.md。
```

方法依据：[受控近似重整化](https://github.com/ACACIA0047/research-discussion/blob/9853052aff72192540bd544f52c6c72da068a51c/topic/approximate-renormalization/approximate-renormalization.zh.md)、[证明普适类](https://github.com/ACACIA0047/research-discussion/blob/9853052aff72192540bd544f52c6c72da068a51c/topic/ai-research-method/proof-universality-class.zh.md)。
