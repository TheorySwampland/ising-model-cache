# 方向 5：临界 Φ⁴₃ 的红外构造与硬自旋普适性桥梁

日期：2026-10-28。分析基准：`f3af2a10360d98855dff441eec50ba8e9c18fbc2`。本文是非权威研究路线图，不是已完成定理或独立复核记录；仓库已有推导、公开定理与本文建议的引理分别标明。总导航见 [README.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/README.md)。

## 精确目标

对象是单位耦合、零磁场、最近邻铁磁 Ising 模型在 $\mathbb Z^3$ 上的临界无限体积自由边界态 $\mu_{\beta_c}^{\mathrm f}$。须证明存在固定 $\Delta_\sigma\in(1/2,1)$ 和 $c>0$，使

$$
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
$$

对所有实 Schwartz 测试函数，在全部实网格 $a\downarrow0$ 上于 $\mathcal S'(\mathbb R^3)$ 依分布收敛，并且每个混合矩收敛。极限须非 Gaussian，满足包括欧氏不变性、反射正性、正则性、对称性与聚类性的标量 OS 公理；离对角 $n$ 点函数须光滑，$S_2(x,y)=|x-y|^{-2\Delta_\sigma}$，且在变换前后点均有限的定义域内对全部 Möbius 变换协变，包括特殊共形变换。完整题面见 [R1]。

本方向拟先构造连续相互作用理论的临界红外极限，再建立其与指定硬自旋模型的一致联系。完成其中任何单独一环，都不应报告为完整目标已解决。

## 历史依据与适用边界

**公开结果。** Brydges–Mitter–Scoppola 2003 年构造 $(\phi^4)_{3,\epsilon}$ 的非 Gaussian RG 固定点和稳定流形，但传播子经过修改，定理只覆盖足够小的 $\epsilon>0$；普通局域三维传播子对应 $\epsilon=1$。Abdesselam 2007 年构造的完整 RG 轨道仍使用修改传播子。[P1]、[P2] 提供可借鉴的证明架构，不能把小参数范围直接外推到局域 Ising。

Gubinelli–Hofmanová 2021 年以 PDE 方法构造局域 $\Phi^4_3$：去掉紫外格距并扩大体积时有紧性，每个聚点非 Gaussian、平移不变、反射正，且有强可积性。该论文的结论没有同时给出旋转不变性与聚类性，也没有构造最近邻 Ising 的临界共形极限。[P3]

必须分开两个问题：固定耦合 $\Phi^4_3$ 的紫外构造，以及调质量到临界点后的长距离 Wilson–Fisher 极限。前者的存在性不能替代后者；二者之间还涉及临界调谐和异常场归一化。

**原分析基线的仓库探索。** [R2] 提出有效密度的逐步闭合问题，当时没有完成重复积分的统一控制；这一历史判断须结合下面的新进展读取。[R3] 给出精确 checkerboard 积分及被积掉噪声的 Gaussian 极限，同时保留作用量生成负四体项。这里的局部噪声变简单，没有证明临界保留场变成某个已构造的 $\Phi^4_3$。这些都是作者探索记录，不在本文重新认证。

## 提交前更新

2026-10-28 新增提交 `c394e0d3b62d4cf01af7377e8dff2867598377a1` 保留了原分析基线，并推进了上述积分缺口。新作者探索稿改为消去相交 separator 网络、保留 cell 内部全部自旋，报告对任意记录和实场一致的质量界；完整多体作用量可分成强有限范围核心与满足指数直径范数界 $\|W_m\|\le Cm^3e^{-c_0m}$ 的远端余项。[R4]、[R5]、[R7]

更具体地，同一个原始 massive 网络内的任意嵌套消去可重新规范化，并维持与阶段数无关的完整作用量范数。新增多变量源 Taylor jet 的精确合成规律，则在保留真实核和微观线性源表示时，把有限源误差集中到终端网格。[R5]、[R6] 因而不应再笼统称“只有一次积分受控”。

仍待解决的是强有限范围核心在进一步真正粗粒化下的演化、可复用少量粗变量，以及记录变化时强响应模的控制；新边界谱预算只支付固定外部记录下的部分响应费用。[R8] 这些结果未建立临界固定点，也没有把范数界延伸为对软自旋硬化参数一致的普适性定理。本文的红外桥梁任务不变，但应优先尝试使用这一更完整的原 Ising 有效密度作为匹配入口。新增稿同样未声称独立审查或形式化认证。

## 记号与中心路线

以软自旋族为一个可操作入口：有限图上取

$$
d\mu_{\beta,g}(\phi)\propto
\exp\!\left\{\beta\sum_{\langle xy\rangle}\phi_x\phi_y
-g\sum_x(\phi_x^2-1)^2\right\}\prod_xd\phi_x,
\qquad g>0.
$$

$g\to\infty$ 在固定有限图、固定参数下逼近硬自旋。把这一事实提升到临界无限体积及缩放极限，是待证部分，不能预设临界参数 $\beta_c(g)$、极限交换或共同异常维数已受控。

路线分三层：构造局域 $\Phi^4_3$ 的临界红外场；证明软自旋模型进入同一红外吸引域；将控制一致延伸到 $g=\infty$ 的指定 Ising 态。可借用 Griffiths–Simon 表示和相关不等式传递估计，但单点分布近似本身不提供临界普适性定理。

令 $W_{a,g}(f)$ 表示临界软自旋的适当归一化对数生成函数，$W_{a,\infty}$ 对应目标 Ising，$W_*$ 对应候选连续极限。一个充分的桥梁形式是构造 $g=g(a)\to\infty$，使在明确的源集合上

$$
|W_{a,\infty}(f)-W_*(f)|
\le E_{\rm hard}(a,g(a);f)+E_{\rm IR}(a,g(a);f)
\longrightarrow0.
$$

这只是建议证明的误差分解。两项必须包含临界参数移动、场幅度匹配、体积极限和高阶矩控制。若对两个极限分别有定理、却没有共同有效的 $g(a)$ 窗口，桥梁仍未成立。函数族控制还须足以推出所有混合矩与场紧性。

跨模型比较应先约定同一物理长度和同一非负 bump；单位方差归一化可以暂时消除幅度差，却不能作为最终的纯幂归一化。归一化四阶缺陷不受整体场乘数影响，适合作为先行转移量；其下界也不能独自识别二点幅度或全高阶定律。一个合格的中间结论应逐项声明：只得到子序列还是全部网格，只控制有限个源还是整个测试空间，常数是否对硬化参数一致。最后还要证明软自旋归一化常数趋于有限非零的硬自旋常数，而非不断重新选择常数来使单个观测量成立。

## 可执行里程碑

1. **建立有限图硬自旋误差账本。** 先固定边界条件和参数区间，对低阶平滑源矩、压力导数给出显式 $g$ 误差，并追踪其随体积的增长。依赖单点积分与有限图比较。此步的交付是带常数的误差引理，不能只给逐点极限。
2. **寻找对硬化参数一致的临界非退化量。** 选定块源 $M_{R,g}$，目标为在正确归一化下同时控制方差及

   $$
   B_{R,g}=3-\frac{\mathbb E M_{R,g}^4}{(\mathbb E M_{R,g}^2)^2}.
   $$

   先尝试一个跨尺度传播条件，使 $B_{R,g}\ge b_0>0$ 对 $g\ge g_0$ 保持。这是拟议引理；有限 $R$ 的正值不能代替统一下界。可由 [01-random-current.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/01-random-current.md) 和 [02-pressure-screening.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/02-pressure-screening.md) 提供几何或压力输入。
3. **证明红外吸引及可求和误差。** 识别软化产生的扰动，在包含全部生成相互作用的范数中证明其随尺度衰减，且场归一化误差可求和。依赖 [03-constructive-rg.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/03-constructive-rg.md)；固定常数幅度与任意网格比较交给 [04-scaling-normalization.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/04-scaling-normalization.md)。只有有效指数收敛，仍可能留下慢变因子。
4. **将结构传回原模型。** 在同一耦合窗口传递全生成函数或充分的矩族，再处理 OS、聚类与分离点正则性。可用 [06-observable-rg.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/06-observable-rg.md) 保持源响应；完整 Ward 结构仍需 [07-stress-ward.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/07-stress-ward.md)。

## 转向标准

若大场估计常数在 $g\to\infty$ 或质量趋临界时无控制地发散，应先缩小到统一四阶量，而不是继续宣称普适性。若硬化误差要求 $g(a)$ 极快增长，而红外估计只容许缓慢增长，必须解决窗口冲突。若方案只有修改传播子的可控小参数，却没有通往局域模型的定量连续性，应保留为试验模型支线。

本方向长期收益高，但早期验收应看原模型桥梁误差是否缩小。数值上同属一个 universality class、同一形式的 Lagrangian、或已构造某个非 Gaussian 场，都不能替代该验收。认证有限积分或误差常数可使用 [08-certified-bootstrap.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/08-certified-bootstrap.md)；有限计算仍需解析的尺度传播。

## 下次会话入口

- 先读 [R1] 与更新状态 [R4]，再按实际需要读取 [R5]、[R6] 及旧基线 [R2]、[R3]；记录公开定理和作者探索输入的区别，不要把导航条目计数当作证明状态。
- 固定一种软自旋势、一种边界条件和一个块源，写清硬化、临界调谐、体积与缩放极限的先后次序。
- 首批只尝试里程碑 1 的一个误差引理，并检验其是否与临界尺度兼容；随后决定推进统一四阶界，还是改换桥梁。
- 每个新增结论同时登记有效参数窗口、常数依赖和未闭合前提，避免把两种不同极限的结果直接拼接。

## 来源

[P1]: https://arxiv.org/abs/hep-th/0206040
[P2]: https://arxiv.org/abs/math-ph/0610018
[P3]: https://arxiv.org/abs/1810.01700
[R1]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/input/problem.md
[R2]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-transfer.md
[R3]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/checkerboard-noise.md
[R4]: https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/output/status.md
[R5]: https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md
[R6]: https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-source-composition.md
[R7]: https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-separator-mass.md
[R8]: https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-action.md

- [P1 — Brydges、Mitter、Scoppola：Critical $(\Phi^4)_{3,\epsilon}$，2003][P1]。
- [P2 — Abdesselam：A Complete Renormalization Group Trajectory Between Two Fixed Points，2007][P2]。
- [P3 — Gubinelli、Hofmanová：A PDE construction of the Euclidean $\Phi^4_3$ quantum field theory，2021][P3]。
- [R1 — 固定题面][R1]；[R2 — Bałaban 方法的旧基线边界][R2]；[R3 — checkerboard 噪声与完整保留作用量][R3]。这三项固定于原分析基准。
- [R4 — 更新状态][R4]；[R5 — 完整作用量局域化及固定网络复合][R5]；[R6 — 源系数精确合成][R6]；[R7 — 相交 separator 质量界][R7]；[R8 — 固定外记录的强响应谱预算][R8]。这些更新来源固定于 `c394e0d3b62d4cf01af7377e8dff2867598377a1`。
