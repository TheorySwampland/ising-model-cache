# 三维临界 Ising 研究方向入口

2026-12-07 新增：[子列唯一性的三个研究单元](subsequence-uniqueness.md)。同步为三个 stress 单元与旧 session 6、8、9 补齐已知结果的本机原稿及固定版本链接。

2026-12-07 新增：[局部应力与平移 Ward 的三个研究单元](stress-tensor.md)，分别采用原生算符重整化、携带几何源的受控近似重整化和区域通量重建。下文保留原十方向的历史总览。

日期：2026-10-28（America/Los_Angeles）。本总览组织 `research/` 下十个并行研究单元的主攻方向，供后续 session 选择目标、接续成果和识别分工。本次方向编排的分析基线为任务开始时远端 `main` 的固定提交 `ACACIA0047/ising-model-cache@3c59dbc06cc14e7fffb018f342856b5fd86c85f2`。

方向 1、2 根据两个老单元已积累的研究稿写定；方向 3–10 沿用既定文档及各自的历史分析基线。本次只整理研究任务与接口，没有开展新的数学推导，也没有更新已有结果的证明地位。实际接续时须同时阅读所在单元的最新状态，不能把历史路线文档中的旧缺口当作仍然未付的工作。

**本目录是非权威 sidecar。** 文档提供研究建议，不改变题面、研究单元入口或已有结果的证明状态。公开定理、仓库作者层面的探索推导、新提出的待证目标须分别使用。后续执行范围由当次用户任务及适用的仓库指南决定；进入某个研究单元时，应读取该单元的 `ENTRY.md` 和最新状态。

## 原题

固定三维最近邻、单位耦合、零磁场、临界自由边界无限体积 Ising 态。证明存在固定 $c>0$ 和 $\Delta_\sigma\in(1/2,1)$，使

$$
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
$$

沿全部实格距 $a\downarrow0$ 在 $\mathcal S'(\mathbb R^3)$ 中收敛，且全部 Schwartz 混合矩收敛。极限须非高斯、满足完整标量 Osterwalder–Schrader 公理，分离点多点函数光滑，满足 $S_2(x,y)=|x-y|^{-2\Delta_\sigma}$，并对题面允许域上的所有 Möbius 变换协变，包括特殊共形变换。[固定题面][problem]

## 方向导航

| 编号 | 文档 | 主要接口 | 第一项值得攻克的目标 |
| --- | --- | --- | --- |
| 1 | [副本重叠观测与集体非高斯响应](../research/critical-3d-ising-conformal-limit-phase-2-session-1/input/direction.md) | 同一原态的真实观察后验与绝对响应 | 在承载增长集体模的观察族中，控制原信号加权偶响应并保留正的奇偶响应差 |
| 2 | [Bałaban 异常区域积分与局部活动量控制](../research/critical-3d-ising-conformal-limit-phase-2-session-2/input/direction.md) | 同一零源响应记录内的异常区域积分 | 固定共同尺度上控制连通异常分量的局部配分函数比、多体活动量及带源误差 |
| 3 | [原始随机电流的宏观交叠](../research/critical-3d-ising-conformal-limit-phase-2-session-3/input/direction.md) | 非高斯相互作用的绝对强度 | 原模型归一化四阶缺陷的正下界，或等价的正 pin 非线性预算 |
| 4 | [磁压有限尺度与 FK 边界屏蔽](../research/critical-3d-ising-conformal-limit-phase-2-session-4/input/direction.md) | 固定物理尺度上的非退化性 | 标准化边界均值有界，或有限自由盒保留正比例磁压 |
| 5 | [精确粗粒化的构造性 RG](../research/critical-3d-ising-conformal-limit-phase-2-session-5/input/direction.md) | 完整临界有效作用量 | 强有限程 core 在新的粗粒化下的稳定性及远端尾项传播 |
| 6 | [标度刚性与固定纯幂归一化](../research/critical-3d-ising-conformal-limit-phase-2-session-6/input/direction.md) | 指数、正则变化、固定振幅 | 全实格距的方差尺度比收敛及可求和的归一化漂移 |
| 7 | [临界局域 phi4 与硬自旋桥梁](../research/critical-3d-ising-conformal-limit-phase-2-session-7/input/direction.md) | 独立连续场构造与普适性 | 对软硬自旋插值一致的临界红外估计 |
| 8 | [可观测量层面的 RG 收缩](../research/critical-3d-ising-conformal-limit-phase-2-session-8/input/direction.md) | 非高斯全联合律唯一性 | 不同真实保留律间、临界方向之外的平滑响应收缩 |
| 9 | [应力张量与 Ward 恒等式](../research/critical-3d-ising-conformal-limit-phase-2-session-9/input/direction.md) | 完整共形协变 | 受控的局部应力插入、接触项及平移 Ward 恒等式 |
| 10 | [格点 bootstrap 与跨尺度证书](../research/critical-3d-ising-conformal-limit-phase-2-session-10/input/direction.md) | 将关键估计转为可核查证明 | 严格有限入口证书与解析跨尺度传播判据 |

方向 N 由研究单元 `research/critical-3d-ising-conformal-limit-phase-2-session-N/` 承担，文档为该单元的 `input/direction.md`。

每份文档均包含原题接口、公开研究背景、仓库出发点、符号、待证目标、首轮里程碑、失败信号、其他方向的接口和来源。编号用于分工与导航，不表示十条互相独立的完整证明，也不是成功概率排名。共同使用一种工具或追求同一最终性质时，应按具体工作对象与交付物区分责任。

## 当前策略判断

在本次基线中，session-1 的作者探索稿已支付弱相关观察窗的真实 Gaussian-overlap 偶响应，并指出这类观察对完整 Poisson 宏观源的原信号会衰减；局部稀疏场、有限组复合场和磁热信息传递已有各自明确范围。session-2 的作者探索稿已得到每个固定累计间距下的完整标量局部作用量、源与磁压接口，以及确定性响应坐标、局部异常标签和异常连通区域的概率尾。当前需要推进的分别是承载宏观信号的真实集体观察，以及响应记录的完整零源相互作用费用。[Session 1 状态][status1]、[Session 2 状态][status2]

**方向 1、3、4 形成三个不同的下界入口。** 方向 1 用同一原态的副本重叠观察、真实后验分母及奇偶响应比较争取绝对非高斯量；方向 3 用原始双电流与 pin 几何争取宏观缺陷；方向 4 用磁压和普通 FK 外边界影响防止压力尺度塌缩。相互采用结论时必须匹配原源、归一化与尺度族。

**方向 2、5、8 分别负责局部积分、完整流与跨律比较。** 方向 2 先在固定共同尺度、同一真实零源边缘律内，控制异常连通分量积分后产生的完整多体活动和源误差。方向 5 接收这类局部估计，研究强临界作用量在新粗粒化下的闭合、不动点及入口；方向 8 负责临界坐标跨记录、跨尺度的控制和不同保留律之间的归一化响应收缩。方向 2 不以重新证明已有的异常区概率尾或重新选择低维坐标作为首轮目标。

方向 6 专门处理指数、全实格距尺度比及固定振幅；方向 7 保留临界局域连续场与硬自旋之间的独立桥梁；方向 9 推进局部应力插入、接触项和完整 Ward 结构；方向 10 为上述明确的有限尺度估计提供可核查证书，并保留解析传播义务。十个单元的投入应随证据调整，不因标签数量而重复同一工作，也不把另一方向的待证目标当作已经取得的输入。

## 共同的证明边界

- **相对保留不等于绝对存活。** 两个非高斯预算的比值趋于一，允许它们一起趋零。
- **源实验可重构不等于保留律受控。** 同一保留边缘律下的近似误差，不能代替不同保留律之间的收缩。
- **隐藏质量与保留临界律必须分开。** 当前已有每个固定累计间距下的完整标量局部轨道，但常数依赖间距；局部性和精确消元复合尚未给出强临界作用量的尺度稳定。
- **异常区概率尾不等于活动量界。** 真实零源配分权重、连通多体相互作用及带源误差仍需单独控制；共同层级的概率估计也不能直接赋给每块各自选择的层级。
- **集体模存在不等于原信号存活。** 方向 1 必须同时控制实际分配约束、原源信号和真实归一化后验；弱相关观察窗的偶响应估计不能被无条件移植到强集体观察。
- **指数存在、正则变化和固定振幅是不同结论。** 慢变因子及尺度相位必须分别控制。
- **二点唯一不等于全律唯一。** 非高斯高阶关联或生成泛函仍需识别。
- **临界完整系统不应被假定严格 Dobrushin 收缩。** 应明确保留并跟踪临界方向。
- **公开 DSS 逐项比较不等于 signed Loewner 比较。** 采用冻结的较强矩阵序时，回到原稿及其依赖。
- **连续 CFT 的 bootstrap 约束不证明格点已收敛到 CFT。** 局域 phi4 的紫外构造也不自动证明临界 Ising 的红外普适性。
- **旋转与尺度不变不足以完成题面。** 特殊共形变换、局部插入和接触项需要明确接口。

这些边界用于定位研究义务，不构成对原题的否定。各文档列出的新“目标”“引理”“判据”只有在另有推导和适用范围核对后，才能升级为研究结果。

## 后续 session 的读取顺序

1. 读取当次任务要求、仓库指南、相关研究单元入口及最新状态；本组文档记录的数学基线不会随主分支自动更新。
2. 从导航中选定一个主方向，阅读其中指定的少数原稿与一手文献。优先使用固定提交链接检查当时的陈述，再查看后续是否已有更正或推进。
3. 写清本批要证明的原模型估计、使用的归一化、量词和额外前提。不要把同名但不同条件律、不同源或不同图上的量互换。
4. 以一个真实引理或反例作为首轮交付点，记录它关闭了哪个缺口、仍依赖什么。避免只增加表示而没有改善估计。

各方向的首轮成果应能明确接入相邻方向：正的实际响应差、原电流或压力下界、异常区非线性积分界、完整作用量稳定性、可求和归一化漂移、软硬桥梁误差、跨律收缩、局部 Ward 关系或有效有限尺度证书。它们是同一完整原题的协作接口，不能相互替代尚未证明的环节。

[problem]: https://github.com/ACACIA0047/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-2/input/problem.md
[status1]: https://github.com/ACACIA0047/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-1/output/status.md
[status2]: https://github.com/ACACIA0047/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-2/output/status.md
