# 方向 3：精确粗粒化的构造性重整化群

日期：2026-10-28。用途：供后续 session 开题、选择引理和检查依赖。研究基线：`ACACIA0047/ising-model-cache@f3af2a10360d98855dff441eec50ba8e9c18fbc2`。 总导航见 [README.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/README.md)。

**地位：非权威研究路线文档。** 本文整理已有文献、仓库探索稿及建议的下一步，不宣称新的证明。仓库稿件的“作者推导”不等于公开定理或独立复核通过；下面标为“待证目标”的陈述均不能作为已有输入。具体执行范围由当次用户任务和仓库入口确定。

## 1. 原题接口与本方向的任务

原模型固定为三维最近邻、单位耦合、零磁场、临界逆温度的 Ising 模型，取自由边界盒极限得到的无限体积态。原题要求存在固定的 $c>0$、$\Delta_\sigma\in(1/2,1)$，使

$$
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
$$

沿所有实格距 $a\downarrow0$ 在 $\mathcal S'(\mathbb R^3)$ 中收敛，全部 Schwartz 混合矩收敛；极限非高斯，满足完整标量 OS 公理，分离点关联光滑，二点函数为 $|x-y|^{-2\Delta_\sigma}$，并具有包含特殊共形变换的完整 Möbius 协变。详见 [固定题面][problem]。

本方向尝试在**原模型的真实粗粒化作用量**上建立一个非高斯临界不动点及吸引域。若能闭合，它有望同时提供相互作用存活、全序列唯一性、标度指数和可求和的场归一化误差。共形 Ward 恒等式仍需单独处理。

## 2. 历史依据与当前出发点

### 公开结果

Wilson 的 RG 框架把临界幂律联系到不动点及相关、无关方向。Brydges–Mitter–Scoppola 严格构造了修改传播子的三维 $(\phi^4)_{3,\epsilon}$ 模型的非高斯不动点及稳定流形；定理适用于足够小的正 $\epsilon$，普通局域三维传播子对应的 $\epsilon=1$ 不在这个结论自动覆盖的范围内。Abdesselam 随后构造了相应修改传播子模型中从 Gaussian UV 到非平凡 IR 不动点的完整离散轨道。[L1][wilson]、[L2][bms]、[L3][abdesselam]

这些结果证明“构造不动点并控制吸引域”可以成为严格方法；它们没有证明当前最近邻硬自旋模型已经进入该方法的可控区域。

### 仓库探索结果

基线中的 separator 构造保留分隔面自旋，给出内部条件系统的精确局部核、嵌套重构和正的线性平面源。对普通 separator 内部，公开的 Ding–Song–Sun 任意外场比较可用于控制条件协方差与源范数；局部解析反项展开进一步控制每个固定阶的源余项。[R1][separator]、[R2][fiber]

已有作用量分析同时记录了三个不能略去的结构：保留边界的字母表随面积增长；现有边界 Hessian 上界可随块长增长；精确消元生成多体项，checkerboard 例子中出现负的四自旋系数。因此，下一层一般不能继续当作只有非负二体耦合的 Ising Hamiltonian。[R3][interaction]、[R4][checkerboard]

保留系统在每个固定 separator 间距上仍有发散磁化率。稿件由此推导周期 Dobrushin 影响矩阵

$$
\rho(\overline C_m)\ge1.
$$

这是对“让完整精确保留律严格 Dobrushin 收缩”的障碍。它不排除重整化后、在正确临界坐标之外的收缩，也没有自动识别物理临界特征向量。[R3，§8][interaction]

### 提交前更新：完整局部作用量已有更具体的起点

后继提交 `c394e0d3b62d4cf01af7377e8dff2867598377a1` 改为消去相交的 separator 网络本身，保留每个开胞腔的完整自旋配置。作者探索稿利用该固定原始网络的一致质量估计，得到全部生成多体作用量的局部表示；在同一网络内部，对任意嵌套消元集合的重表述具有不随阶段数增长的指数直径范数。分组为整胞变量后，稿件得到

$$
H_{\mathrm{eff},m}=H_{\mathrm{core},m}+W_m+\mathrm{constant},\qquad
\operatorname{range}_{\mathrm{block}}H_{\mathrm{core},m}\le1,\qquad
\|W_m\|_{\alpha,\mathrm{block}}\le C m^3e^{-c_0m}.
$$

这里 $m\ge12$，$\alpha>0$ 是固定的直径权重，$c_0>0$ 是衰减常数。core 项最多涉及八个相邻胞腔，但可以很强；尾项范数按支撑直径加权，并非聚合物体积范数或 Walsh 系数绝对和。此结果使“完整作用量完全没有局部控制”不再是准确描述。[R6，BIL24–BIL32][new-action]

新增边界 Hessian 的三次谱预算还控制固定外部记录下的强响应模态总数，但没有证明这些子空间随记录变化的稳定性。[R7，BA17–BA23][new-response] 下一关口应是**强 core 在新的临界粗粒化下如何演化**，以及记录相关的粗模态如何形成可重用变量。固定网络上的重复积分不能扩展到累计消元集离开该 massive 图的情形；完整多体可见作用量也不能直接代入二体 Ising 协方差定理。上述结果仍是仓库作者推导，未在本次文档任务中独立审核。[R8][new-status]

## 3. 需要建立的数学对象

选定一个真实、可迭代的粗粒化映射 $\mathscr R$，在适当重标度后以 $\nu_j$ 表示第 $j$ 层保留律，以 $V_j$ 表示其完整有效作用量。开始前必须固定参考测度、常数项规范、场归一化和边界条件，避免把不同表示的作用量直接比较。

需要明确给出一个允许所有生成项的作用量空间 $\mathfrak X$。其范数至少应控制：

- 生成的多体耦合及其空间范围；如采用截断，须有全部舍弃项的严格尾界。
- 局部源与热扰动对有效律的响应，以及有限体积到无限体积的传递。
- 重标度之后的块字母表或连续块变量，而不把面积增长隐藏在常数中。
- 正性、稳定性和重构性质实际保留的范围；不能把原二体 GKS 的形式直接套给每个生成系数。

范数是否需要指数局域性或只需适当的可和空间权重，应由真实核决定。临界状态中不能无依据地假设所有相关量有统一质量隙。

**待证目标 A：强 core 的真实两步稳定性。** 以新增完整密度分解为起点，构造一个描述明确的类 $\mathcal C\subset\mathfrak X$，证明包含实际临界轨道的适当有限尺度输入在连续两次新的粗粒化后仍属于受控类，常数对体积、格距和阶段一致。这里的新粗粒化须实际作用于强 core，不能只重分割同一已受控 massive 网络中的消元顺序。若使用有限参数表示，则需写成“近似作用量 + 受控余项”，并估计余项在第二步生成的新耦合。

单步精确积分公式不足以完成 A。第二步必须真实接收第一步产生的多体项、边界依赖和源项，不能把它们重新投影为未经控制的二体模型。

**待证目标 B：临界分解与横向稳定。** 在 A 之后识别需要跟踪的临界坐标，并在其余方向建立谱或非线性收缩。零磁场的偶子空间中，热方向是物理候选；纳入磁源后还需跟踪奇方向，场归一化还包含规范自由度。完整方向清单及其闭合性需要证明，不能预先从候选 CFT 谱导入。

**待证目标 C：不动点与入口。** 构造 $\mathscr R(V_*)=V_*$，证明其非高斯，并证明原最近邻临界 Ising 在有限步后进入已控制的吸引域。仅找到一个抽象不动点，或数值截断方程的根，不提供这个入口。

## 4. 建议的首轮研究批次

1. **固定一种保留变量。** 优先从更新后的整胞自旋变量及 exact core–remainder 分解出发，明确其与旧的“保留 separator、消去内部”构造不同。不能不经转换就把两种核、dimer、硬块矩约束或条件预测器混用。
2. **选择真正作用于强 core 的变换。** 比较局部条件势、受控粗模态或直接核范数，但只推进一个包含全部多体项的候选。说明变量维数、记录依赖和尾项范数怎样随块长变化。
3. **计算第二步实际生成项。** 重点检查相邻块共享边界、粗模态随记录变化的代价、不同源项交叉响应及尾项再生。把可由公开比较控制的部分与依赖冻结 signed 比较的部分分开。
4. **交付目标 A 的一个受限版本。** 即使只在一类明确的边界或一组局部扰动下成立，也应写出对尺度一致的范围、范数和余项。若常数必然增长，记录增长来源并调整变量或权重。

这一批的成果应当是实际两步估计或一个明确反例，不能仅以提高局部源反项的固定阶数作为作用量稳定性进展。

## 5. 从 RG 到原题还需哪些接口

即使得到不动点吸引，也须追踪每层场幅度。若场归一化相对预期幂律的乘法修正为 $1+\varepsilon_j$，则 $\sum_j|\varepsilon_j|<\infty$ 是得到有限非零固定振幅的一个充分条件；仅有 $\varepsilon_j\to0$ 可能留下慢变因子。这个接口由 [方向 4](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/04-scaling-normalization.md)专门处理。

还须补齐离散步长 $a=b^{-j}$ 与任意实格距之间的比较、全部混合矩控制、各向异性恢复及局部算符重整化。[方向 7](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/07-stress-ward.md)处理完整 Ward 与 Möbius 接口。

[方向 1](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/01-random-current.md)和[方向 2](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/02-pressure-screening.md)可为进入可控类提供绝对非退化量；[方向 6](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/06-observable-rg.md)尝试只在可观测响应层闭合，是本方向的替代闭合方式；[方向 8](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/08-certified-bootstrap.md)可认证有限入口与局部估计，但不能替代无穷尾和吸引域证明。

## 6. 失败信号与进展判据

- 若范数只控制被消去的条件噪声，未约束零源保留律，目标 A 尚未被触及。
- 若收缩依赖完整临界系统的严格 Dobrushin 条件，须返回变量和方向分解；已有临界磁化率障碍不允许这个前提。
- 若每层都丢弃生成的高阶项而没有传播误差，形式 RG 轨道不是原模型轨道。
- 若“非高斯”只指某个有限尺度系数不为零，还需证明归一化后的宏观缺陷不趋零。
- 可计为实质进展的结果包括：一个真实两步闭合范数、一项可求和的生成项尾界、一个被严格控制的横向稳定区，或原模型进入该区的有限尺度判据。

## 7. 后续 session 的起点

先读 [最新状态][new-status]、[完整局部作用量 BIL24–BIL32][new-action] 与 [强响应模态 BA17–BA23][new-response]，再回看 [基线 Bałaban 路线总结][balaban]、[保留相互作用 §§5–8、11][interaction] 和 [局部源反项][fiber]，选择目标 A 的明确版本。开始推导前写出“被比较的是作用量还是源实验”“是否仍在同一 massive 原始网络内”“边界律是否相同”“常数是否依赖块长”四项答案。若需要使用冻结 Phase 1 的 signed 比较，须回到其原稿核对，不能由公开 DSS 逐项比较替代。

下一次记录应注明实际输入版本、新估计及其可迭代范围；本文不授权把尚未证明的 A、B、C 登记成结果。

## 8. 来源

- [L1：Wilson（1971），RG 与 Kadanoff 标度图像][wilson]。
- [L2：Brydges–Mitter–Scoppola（2003），修改传播子的小参数非高斯不动点][bms]。
- [L3：Abdesselam（2007），两个不动点间的完整 RG 轨道][abdesselam]。
- [L4：Ding–Song–Sun，任意外场相关比较][dss]。
- [R1：separator flow，冻结仓库版本][separator]。
- [R2：fiber counterterm，冻结仓库版本][fiber]。
- [R3：retained interaction response，冻结仓库版本][interaction]。
- [R4：checkerboard noise，冻结仓库版本][checkerboard]。
- [R5：Bałaban transfer，冻结仓库版本][balaban]。
- [R6：提交前更新，完整局部作用量与固定网络复合][new-action]。
- [R7：提交前更新，强响应谱预算及记录依赖障碍][new-response]。
- [R8：提交前更新，成果范围与剩余目标][new-status]。

[problem]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/input/problem.md
[wilson]: https://doi.org/10.1103/PhysRevB.4.3174
[bms]: https://arxiv.org/abs/hep-th/0206040
[abdesselam]: https://arxiv.org/abs/math-ph/0610018
[dss]: https://arxiv.org/abs/2107.09243
[separator]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-flow.md
[fiber]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/fiber-counterterm.md
[interaction]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/retained-interaction-response.md
[checkerboard]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/checkerboard-noise.md
[balaban]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-transfer.md
[new-action]: https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md
[new-response]: https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-action.md
[new-status]: https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/output/status.md
