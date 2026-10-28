# 三维临界 Ising 研究方向入口

日期：2026-10-28。本组文档将一次研究历史与策略分析整理为八个可独立读取的方向，供后续 session 选择攻击目标和接续来源。分析基线为 `ACACIA0047/ising-model-cache@f3af2a10360d98855dff441eec50ba8e9c18fbc2`。

提交前另核对了后继提交 `c394e0d3b62d4cf01af7377e8dff2867598377a1`，并在相关方向中补充其影响。该批作者探索稿新增固定 massive separator 网络上的完整局部作用量、指定范围内的重复积分、源组合及响应预算；构造路线的下一关口因此更明确地转向强有限程 core 的演化与粗模态的记录依赖。原题的非退化性、固定振幅、全序列唯一性和特殊共形协变仍开放。[最新状态][latest-status]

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
| 1 | [待定](../research/critical-3d-ising-conformal-limit-phase-2-session-1/input/direction.md) | 待定 | 待定 |
| 2 | [待定](../research/critical-3d-ising-conformal-limit-phase-2-session-2/input/direction.md) | 待定 | 待定 |
| 3 | [原始随机电流的宏观交叠](../research/critical-3d-ising-conformal-limit-phase-2-session-3/input/direction.md) | 非高斯相互作用的绝对强度 | 原模型归一化四阶缺陷的正下界，或等价的正 pin 非线性预算 |
| 4 | [磁压有限尺度与 FK 边界屏蔽](../research/critical-3d-ising-conformal-limit-phase-2-session-4/input/direction.md) | 固定物理尺度上的非退化性 | 标准化边界均值有界，或有限自由盒保留正比例磁压 |
| 5 | [精确粗粒化的构造性 RG](../research/critical-3d-ising-conformal-limit-phase-2-session-5/input/direction.md) | 完整临界有效作用量 | 强有限程 core 在新的粗粒化下的稳定性及远端尾项传播 |
| 6 | [标度刚性与固定纯幂归一化](../research/critical-3d-ising-conformal-limit-phase-2-session-6/input/direction.md) | 指数、正则变化、固定振幅 | 全实格距的方差尺度比收敛及可求和的归一化漂移 |
| 7 | [临界局域 phi4 与硬自旋桥梁](../research/critical-3d-ising-conformal-limit-phase-2-session-7/input/direction.md) | 独立连续场构造与普适性 | 对软硬自旋插值一致的临界红外估计 |
| 8 | [可观测量层面的 RG 收缩](../research/critical-3d-ising-conformal-limit-phase-2-session-8/input/direction.md) | 非高斯全联合律唯一性 | 不同真实保留律间、临界方向之外的平滑响应收缩 |
| 9 | [应力张量与 Ward 恒等式](../research/critical-3d-ising-conformal-limit-phase-2-session-9/input/direction.md) | 完整共形协变 | 受控的局部应力插入、接触项及平移 Ward 恒等式 |
| 10 | [格点 bootstrap 与跨尺度证书](../research/critical-3d-ising-conformal-limit-phase-2-session-10/input/direction.md) | 将关键估计转为可核查证明 | 严格有限入口证书与解析跨尺度传播判据 |

方向 N 由研究单元 `research/critical-3d-ising-conformal-limit-phase-2-session-N/` 承担，文档为该单元的 `input/direction.md`。

每份文档均包含原题接口、公开研究背景、仓库出发点、符号、待证目标、首轮里程碑、失败信号、其他方向的接口和来源。编号用于导航，不表示八条互相独立的完整证明，也不是成功概率排名。

## 当前策略判断

基线及提交前更新中，精确消元、局部源反项、完整局部作用量、条件重构和非线性预算转移的发展，明显快于对保留临界联合律的控制。下一阶段需要使这些工具产生绝对非零量或真正的临界跨尺度稳定性。[Session 1 状态][status1]、[基线 Session 2 状态][status2]、[更新状态][latest-status]

建议优先以方向 3、4 争取第一个非高斯或非退化定理，以方向 5、6 建立通向完整原题的结构；方向 9 平行准备局部场论接口。方向 7 和 8 保留不同的闭合机制，方向 10 为多条路线提供有限尺度证书。具体投入应由新证据调整，不应平均分配或为了保持八个标签而重复同一估计。

## 共同的证明边界

- **相对保留不等于绝对存活。** 两个非高斯预算的比值趋于一，允许它们一起趋零。
- **源实验可重构不等于保留律受控。** 同一保留边缘律下的近似误差，不能代替不同保留律之间的收缩。
- **固定 massive 网络上的重复积分有确定范围。** 完整局部作用量和小的远端尾项尚未给出强 core 在新临界粗粒化下的闭合；记录依赖的有限强模态预算也不自动给出统一粗变量。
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

在当前基线及已核对更新下，最值得形成独立结果的四个入口是：宏观四阶缺陷正下界、同一压力归一化下的非退化界、强 core 在新粗粒化下的稳定性，以及归一化漂移的可求和控制。

[problem]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/input/problem.md
[status1]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/output/status.md
[status2]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/output/status.md
[latest-status]: https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/output/status.md
