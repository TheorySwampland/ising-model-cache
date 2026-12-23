# 固定版本的输入

以下链接和提交是输入快照，不要求把整个历史复制或逐卷通读。若主线卡在某个引理，再按引用回到原稿核对。新 unit 的试验不写入这些来源。

## 当前 backend unit

[Ising cache：critical-3d-ising-non-gaussian-tangent](https://github.com/TheorySwampland/ising-model-cache/tree/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent) 固定于 `963928ab8445ebc76d2e48413411afc271d107d8`。

1. 先读 [ENTRY](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/ENTRY.md)、[目标原稿](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/input/problem.md) 和 [状态页](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/output/status.md)。
2. 首读 [偶通道 §§8–9](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/work/ope-even-flow.md#8-a-signed-sibling-comparison-and-where-its-scale-energy-escapes)：同一远源下，跨兄弟块相对块内的差是一个非负 DSS 二次型；平移平均后有精确 Haar 频率表达。正 Coulomb 分支允许尺度能量逃到 \(R^{-1}\ll|\xi|\ll1\)，所以符号不等于固定比例的严格差。
3. 读 [有限格点与尺度测试 §4–5](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/work/coulomb-deficit-audit.md#4-finite-mesh-interpolation-inside-one-ordered-cell)：隔开一个插入点时有定量 Laplacian 估计；不同坐标排序区域之间的延拓未证。§5 写了足以给 \(r\to2r\) 收缩的同一谱尾不等式，不是已有定理。
4. 电流备选读 [固定热时及远端锚点](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/work/ope-heat.md) 和 [四点同簇的剩余项](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/work/odd-component-multihit.md#the-all-four-correction-is-a-two-component-cut-interaction)。四点同簇切换把近对的对数风险缩为一个实际带权的、两个不同且未命中源的剩余删域交互。不要用双电流命中概率替换条件于单奇边簇时的真实分母。环面绕行、偶热谱和拉伸指数奇臂均是副结果，不是本轮主线。

5. 读 [温度边界与同一 OPE 读出](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/work/critical-ope-cutoff.md)：物理 Wick 权重在亚临界 \(R\gtrsim\xi\) 后被指数截断，临界 SQ 序列上则有正下界；两者均不等于点态归一化比值的结论。临界严格收缩仍未证。

## 更早的 unit

主仓 [ising-model](https://github.com/TheorySwampland/ising-model/tree/2507fccc6a31240fa6889daba5fb32802ced5e3b/research) 固定于 `2507fccc6a31240fa6889daba5fb32802ced5e3b`。原来固定于 `4883f0d3`，该提交不在公开分支上，所引文件的内容相同。

* [Astra 3.3.4：deletion-transfer §5–6](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/deletion-transfer.md#5-a-single-diffusive-scale-and-the-noncommuting-limits)。一个固定正扩散时刻的缺口已经足够；格点零时刻与尺度极限不能交换。
* [Ising-3：local-even-fusion](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/local-even-fusion.md)、[quantitative-fusion-response](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/quantitative-fusion-response.md)。固定局部偶场是 \(o(|x|^{-2})\)，但薄和宽的两个介观窗口有不同极限；不能把其中一条代入固定比例。
* [原始 unit：normalization-flow](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/normalization-flow.md)。归一化切点族对膨胀封闭，不等于固定点或规则变化。
* [Cache Session 6：gaussian-correlation-rigidity](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/gaussian-correlation-rigidity.md) 和 [Session 9：trace-current-avoidance](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/trace-current-avoidance.md)。前者有一个真正的磁性两尺度诊断但未付收敛；后者在固定格距有严格局部缺口但到固定比例没有统一常数。
* [Cache Session 4：annular-variance](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md)。早期的 Binder 转接备查，并非本轮首选。
