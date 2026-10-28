# 方向 8：可认证格点 Bootstrap 与有限尺度归纳

日期：2026-10-28。基线：`f3af2a10360d98855dff441eec50ba8e9c18fbc2`。性质：非权威战略路线图，供后续会话接续；计算计划和归纳准则均为待开发目标，不是已经获得的证明证书。本文区分公开定理、数值证据、仓库探索性推导与新增研究目标。 总导航见 [README.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/README.md)。

## 提交前增量

同日补读 `c394e0d3b62d4cf01af7377e8dff2867598377a1`，原基线保留。新稿已有六类型非回溯计数的整数证书，为被消去的相交 separator 网络给出 $\rho=2895/2956<1$ 及统一条件协方差预算；并推出完整诱导相互作用的强有限程核加指数小远程尾、固定网络内的复合，以及固定外记录的三次谱预算。[R4–R6] 这些是作者探索性推导，脚本检查不等于整条数学论证已获独立审核。

本方向应复用这份证书与精确核表示，把新增计算对准强核演化、强响应模跨记录稳定性或压力非塌缩。重做同一隐藏网络的计数、源 jet 复合或局部性表示不再是首个目标；新有限程近似也不能自动继承原态的 FKG、Lee–Yang 或反射正性。

## 原始目标

固定三维 $\mathbb Z^3$ 单位最近邻铁磁 Ising 模型、零外场、临界 $\beta_c$ 及无限体积自由边界态。要求存在 $\Delta_\sigma\in(1/2,1)$、$c>0$，使

$$
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
$$

沿全部实网格 $a\downarrow0$ 在 $\mathcal S'$ 中依分布收敛，所有有限阶混合 Schwartz 矩收敛；极限非高斯，满足包括聚类的题定 OS 公理；非重合点关联函数光滑、$S_2(x,y)=|x-y|^{-2\Delta_\sigma}$，且在各点及像均有限时满足完整 Möbius 共变性。[R1] 本方向以真实格点方程建立证书，再与解析有限尺度定理连接。

## 历史支点及其边界

**公开格点方法。** Cho 等于 2022 年将自旋翻转恒等式、反射正性和 Griffiths 不等式用于无限格点相关量的 SDP 双边界，并报告三维初步结果。[P1] Cho–Sun 于 2023 年证明含概率正性及平稳方程的 LP 层级收敛，并讨论加入概率正性的 SDP 版本；仅有旧式反射正性与翻转方程的版本不能直接继承该收敛结论。该工作没有给出本题所需的临界尺度一致速率。[P2]

**连续 CFT 进展。** 2025 年应力张量混合关联 numerical bootstrap 给出极高精度的 Ising 候选谱数据，属于在 CFT 框架内的数值分析。[P3] Reehorst 2026 年预印本的 Theorem 2 给出可认证区域排除，但预设幺正三维 CFT、单一相关奇标量、至多一个相关偶标量、应力张量、下一自旋 2 算符维数至少 $11/2$，并限制 $\Delta_\sigma\in[0.505,0.5405]$。在这些假设下得到

$$
(\Delta_\sigma,\Delta_\epsilon)
\in(0.5055,0.540)\times(1.23,1.55).
$$

该定理明确把格点 Ising 存在由这种 CFT 描述的缩放极限作为额外前提；它没有证明本题的格点存在性、共形性或唯一性。[P4] 此结果适合作为条件性识别工具，不能作为格点路线的起点。

## 格点技术接口

记有限集合 $A$ 的矩为 $m_A=\langle\prod_{x\in A}\sigma_x\rangle$。可用约束包括归一化、平移及立方对称、零场自旋翻转、完整概率正性、矩阵正性、适用的反射正性与精确 Gibbs 方程。例如对不含 $\sigma_0$ 的局部 $F$，

$$
\langle\sigma_0F\rangle
=\left\langle F\tanh\!\left(\beta\sum_{y\sim0}\sigma_y\right)\right\rangle,
\qquad
\sum_{A,B}c_Ac_Bm_{A\triangle B}\ge0.
\tag{B1}
$$

第一式是单点条件期望恒等式，六邻居函数可精确展开成有限自旋多项式。半径为 $N$ 的松弛应包含目标无限体积态的所有相应矩，才能给出它的有效外界；有限计算区域不等于在有限盒上人为设置自由边界。若直接计算有限盒，则必须另证其到规定无限体积自由态的误差。

记盒 $\Lambda_R=[-R,R]^3\cap\mathbb Z^3$，优先观测量应连接已有解析缺口，例如

$$
M_R=\sum_{x\in\Lambda_R}\sigma_x,\quad
V_R=\langle M_R^2\rangle,\quad
B_R=\frac{3V_R^2-\langle M_R^4\rangle}{V_R^2},\quad
u_R=\frac{\langle M_R\rangle_{\Lambda_{2R}}^+}{\sqrt{V_R}}.
$$

归一化比值是非线性目标，应通过已认证的分子、分母区间或额外松弛处理，不能把它直接当作线性矩目标。单个有限 $R$ 的 $B_R>0$ 不推出连续极限非高斯。[R2–R3]

## 核心新目标：有限信息如何控制全部尺度

先选一个明确的尺度量 $\mathcal Q_R$，再证明解析归纳定理：若某有限窗口满足带严格余量的条件，则由真实 current、separator 或 RG 恒等式推出下一尺度仍满足同一条件，且误差可求和。最后才用 LP/SDP 证书验证初始窗口。

例如目标可选“$u_R$ 的一致上界”“固定源的非高斯预算下界”或[方向 6](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/06-observable-rg.md)的横向响应收缩。具体递推及其临界参数作用域尚未建立。仅扩大优化半径、看到稳定小数或拟合幂律，不能替代这条有限到无限的桥。

## 第一阶段交付

1. 先读取 R4 的现有整数证书和适用图，不重复认证同一计数；为新的小支撑或强核响应目标实现含概率约束的 LP，并保留目标三维态属于可行域的论证。用精确恒等式及已知二维结果检查新编码。
2. 在三维优先生成与 R2 或 R3 相连的非平凡双边界，记录优化支撑、遗漏约束、$\beta$ 区间和对偶余量。先求一个可用的不等式，再扩展规模。
3. 将浮点对偶解转为有理数或区间证书，严格包围 $\tanh$、指数及矩阵正性余量；保存独立检查器所需的有限输入与误差来源。
4. 与解析路线合作证明一个尺度传播准则，再认证其基步。获得这一步才构成朝连续问题推进的主要成果。

$\beta_c$ 不能用高精度数值估计直接替代。需要严格包含它的参数区间，并使证书和归纳覆盖整个所需区间，或通过解析临界性处方调节；同时区分临界参数误差、无穷体积误差、层级截断误差和尺度极限误差。

## 证书的验收边界

有限层级双边界的有效性通常只需真实模型包含于松弛可行域，加上严格验证的对偶恒等式与正性；不必先证明整个层级收敛。反过来，即使已知层级渐近收敛，没有临界一致速率也不能预先选择一个有限计算量来控制所有大尺度。应分别记录这两种逻辑。

参数区间上的认证必须覆盖整个连续区间，检查两个端点一般不够。每份证书应列出优化目标、约束来源、精确或区间系数、最小严格余量、检查器结果及解析传播假设。独立检查器只验证所列有限声明；模型对应、临界选择和尺度归纳仍须各自证明。源代码与可复算证书是可交接成果，求解器日志和漂亮拟合图只是辅助材料。

## 止损判据与连接

若高精度仅缩小固定距离的二点区间，而没有得到尺度传播余量，应停止盲目增加 SDP 尺寸。若目标正性依赖未经证明的谱隙、signed covariance 比较或临界指数输入，须将证书明确标为附条件。若数值不可行没有对偶证书，则只能记录求解器未找到可行点。CFT 的允许区域也不证明其中存在实际 CFT，更不识别原格点模型。

[方向 1](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/01-random-current.md)、[方向 2](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/02-pressure-screening.md)提供值得认证的原模型不等式；[方向 3](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/03-constructive-rg.md)和方向 6 提供可能的尺度传播机制；[方向 4](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/04-scaling-normalization.md)处理固定纯幂与连续尺度；[方向 7](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/07-stress-ward.md)若证明共形及谱前提，才允许将 P4 用于条件识别。排序上，本方向是跨路线的可证计算支撑，尚非一条独立完整解法。

## 下次会话入口

- 读 P2 的层级定义及收敛定理，明确采用含概率正性的版本。
- 阅读 R4–R6 后，在边界比值、pinned cumulant 或强响应模跨记录控制中只选一个首批目标，列出其有限矩表达和分母下界；不把已有固定记录谱计数当作新的发现。
- 在任何大规模计算前，写出拟使用的解析尺度传播命题及所有假设；如果该命题尚无机制，先研究机制。
- 首批报告同时给出严格界、证书余量、尚未覆盖的极限，以及下一次计算能排除什么具体障碍。

## 来源

- [P1：Cho 等，Bootstrapping the Ising Model on the Lattice，arXiv:2206.12538v2](https://arxiv.org/abs/2206.12538v2)。
- [P2：Cho–Sun，Bootstrap, Markov Chain Monte Carlo, and LP/SDP Hierarchy for the Lattice Ising Model，arXiv:2309.01016v2](https://arxiv.org/html/2309.01016v2)。
- [P3：Chang 等，Bootstrapping the 3d Ising Stress Tensor，arXiv:2411.15300v2；JHEP 03 (2025) 136](https://arxiv.org/abs/2411.15300v2)。
- [P4：Reehorst，Region bounds, error margins and certified positivity in the numerical conformal bootstrap，arXiv:2610.20701v1，§2、Theorem 2](https://arxiv.org/html/2610.20701v1)。
- [R1：固定题面](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/input/problem.md)。
- [R2：标量边界重叠与压力非塌缩准则](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md)。
- [R3：正 pinned-spin 非高斯诊断](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md)。
- [R4a：增量的有质量 separator 网络及作用域](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-separator-mass.md)；[R4b：已有整数证书脚本](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-mass-certificate.py)。
- [R5：增量的强有限程核与指数小远程尾](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md)。
- [R6：增量的三次谱预算与记录无关子空间缺口](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-action.md)。
