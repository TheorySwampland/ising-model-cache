# 两点近似重整化：裂点柱接线

**范围。** 只研究精确临界三维最近邻零场自由态的两点函数。阶段目标 \(p_*<3/2\)；长期目标是全方向固定振幅纯幂渐近。不在本单元做 Ward、四点缺口或非高斯性证明。

**路线。** 从原裂点柱的可消元梯子出发，在真实缝树中选择能把相邻梯子接起来的边。消元后保留实际产生的有效作用，不把它重新投影成最近邻模型。每个近似仍在同一轴、同一列磁对及同一 \(S(R)\) 单位里计量。已用有限图精确消元得到相邻双梯子的三端作用，且有统一的截层与缝强误差：[第一步](work/paired-ladder.md)。

**验收。** 在柱宽 \(W=\lceil R(1+\log R)^2\rceil\) 上，只要某个固定 \(1/4\le c<3/4\) 及无界尺度列在 \(h=c\log R\) 能保住固定正比例的原轴响应，由原缝合积分判据得到 \(p_*\le8c/(1+4c)<3/2\)。可消元下图必须由实际裂点图删键给出，不能在比较前加硬接线。固定振幅另须证明全尺度累计归一化收敛。

**当前差额。** [首次筛选](work/pairing-exclusion.md)给出任意双端口配对的原轴响应一致为 (O(1))；用更紧的临界耦合上界，同向三端口条带也被排除。双梯子保留为消元对照。下一种下图要让三端口分量真实跨行分支，仍用同一物理磁对检验累计份额。

**只读输入。** [独立梯子](https://github.com/ACACIA0047/ising-model-cache/blob/a92e34a0acf63343db8cb62051646ca0ad3ea34a/research/critical-3d-ising-two-point-renormalization/work/surface-bond.md) · [缝合积分](https://github.com/ACACIA0047/ising-model-cache/blob/a92e34a0acf63343db8cb62051646ca0ad3ea34a/research/critical-3d-ising-two-point-renormalization/work/seam-scale.md) · [三键链对照](https://github.com/ACACIA0047/ising-model-cache/blob/a92e34a0acf63343db8cb62051646ca0ad3ea34a/research/critical-3d-ising-two-point-renormalization/work/decorated-response.md) · [短程性的跨尺度传递](https://github.com/ACACIA0047/research-discussion/blob/58361c56b98b871e4041147b9694b60747f8e5ea/topic/approximate-renormalization/short-range-transport.zh.md)。
