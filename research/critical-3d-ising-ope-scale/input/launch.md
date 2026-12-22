请实际推进三维最近邻 Ising 的非高斯标度子列问题。先读新 unit 的 [ENTRY](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-ope-scale/ENTRY.md)、[问题](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-ope-scale/input/problem.md) 和 [固定版本的输入](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-ope-scale/input/source.md)。输入包含当前 backend unit 和更早的主仓、cache unit。只读旧 unit；新推导写在新 unit，若 WebUI 无法写仓库，就给出可直接保存的 Markdown。不要推送。

目标：在精确临界耦合、零场、无限体积自由态中，证明一个方差归一化磁化场的非高斯子列。可以沿用已证紧性和矩收敛；不必先构造完整 CFT。

四条物理边界：

1. **临界性。** 明确指出哪一步只在 \(\beta_c\) 才能跨任意多层。比较固定 \(\beta<\beta_c\) 在 \(R/\xi(\beta)\gg1\) 时的截断，同时允许 \(r,R\ll\xi\) 的近临界 OPE。分开点态比值与该构形对方差归一化四阶量的实际权重。若用有序侧，只比较纯相的连通量。
2. **自相似。** 对同一个去恒等项的读出，分别考察固定远源时 \(r\to2r\) 的融合，以及 \((r,R)\to(2r,2R)\) 的尺度复制或可迭代比较。已有的 DSS 正号在各温度都成立，不算严格收缩。
3. **OPE 极限。** 先扣掉近对恒等项；先固定小正 \(\rho=r/R\) 让 \(R\to\infty\)，再考虑 \(\rho\downarrow0\)。不把数值共形谱、已存在的 CFT 或临界指数当输入。
4. **非高斯性的验收。** 在无穷多个 \(R\) 上，某个固定 \(\rho>0\) 的正归一化权重构形中，证明偶通道响应 \(\le(1-\epsilon)\) 倍交叉 Wick 值，\(\epsilon>0\) 与 \(R\) 无关，或给出可推出它的原模型估计。只有消失的近对窗口、只有指数小分母上的差别、或只排除正 Coulomb 振幅分支，都不能替代目标。

建议先固定同一个远源平方，尝试证明 \(\eta_{\beta_c}(r,R)\le q\,\eta_{\beta_c}(2r,R)+o(1)\)、\(q<1\)，或选择一个更有希望的等效证书。沿一条线深挖，不做路线综述。交付一个新引理和完整推导；若未能闭合，交付实际已付清的部分、唯一最关键的剩余不等式，以及最具体的失败检验。避免把奇臂速率、环面或热谱副结果重新当主线，除非能算清它如何给固定比例 Wick 缺口。
