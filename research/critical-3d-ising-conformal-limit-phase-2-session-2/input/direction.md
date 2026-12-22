# 方向 2：Bałaban 异常区域积分与局部活动量控制

日期：2026-10-28（America/Los_Angeles）。分析基线：`3c59dbc06cc14e7fffb018f342856b5fd86c85f2`。性质：非权威主攻路线图，用于分工与接续；不替代题面、研究原稿或证明审查。本次只整理已有资产与待证任务，没有开展新推导。总导航见 [十方向历史总览](../../../sidecar/history/20261028-direction.md)。

## 原始目标与本方向的位置

固定三维立方格点、单位最近邻铁磁耦合、零外场、临界逆温度下的无限体积自由边界态 $\mu=\mu_{\beta_c}^{\mathrm f}$。原题要求存在固定 $c>0$、$\Delta_\sigma\in(1/2,1)$，使

$$
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
$$

沿全部实格距 $a\downarrow0$ 在 $\mathcal S'(\mathbb R^3)$ 中依分布收敛，全部有限阶 Schwartz 混合矩也收敛。极限须非高斯，满足含聚类的完整题定标量 OS 公理，非重合点关联函数光滑，$S_2(x,y)=|x-y|^{-2\Delta_\sigma}$，并对各点及像均有限的题定定义域满足完整 Möbius 共变性。[R1]

本方向负责**固定共同尺度、同一真实零源边缘律下，异常连通区域积分后的局部权重与完整多体活动量**。方向 5 负责整体强核的临界跨尺度闭合；方向 8 负责响应坐标跨记录、跨尺度搬运及不同保留律间收缩。这里的局部交付可供两者使用，自身不完成原题。

## 三层证据与当前出发点

**公开输入。** Fröhlich–Simon–Spencer 的原态高斯控制提供有限能量边流的指数矩界；Ding–Song–Sun 提供有限铁磁对图上任意实外场的逐项相关比较。两者均须保留原有条件律范围。[P1–P2、R6] Bałaban 的公开工作将含大场区域的完整有效密度纳入归纳；这里采用这一组织原则，不把其格点规范模型定理移植为临界 Ising 结论。[P3]

**仓库作者探索性结果。** 基线已经得到每个固定累积周期的单锚自旋完整局部作用量和精确重复 decimation，不能再以“第一次完整局部作用量”为主攻。更直接的支点是 BM 的确定性边界响应图表，以及 BE 的联合异常区概率估计。上述结果尚无独立数学审核。[R2–R5]

**本方向待证内容。** BM/BE 明确留下新响应记录的完整零源权重及其相互作用。局部标签的可测性、条件源函数近似、异常区罕见性，尚未给出积分异常区所需的局部非线性活动量界。完成这一步是本方向的主目标；它不是现有估计的自动推论。[R3，§11–12；R4，§8–9]

## 固定对象与已付范围

先采用普通全局 separator 自旋记录 $S$，其真实零源边缘律记为 $\nu$。在同一立方粗网格上取内部边长 $n=2^N$ 的胞 $Q$，固定所有胞共同使用的分辨率 $J$、多项式次数 $p$ 与源正则参数 $s>1/2$；源球采用 BM 定义的加权二进多项式范数。BM 的确定性面细节模记为 $Z_{Q,jk}$；BE18 给出边流总迹预算 $\tau_J=C_{p,s,\beta_c}2^{-(2s-1)J}$。使用同时控制均值和协方差的**未中心化二次响应指标**

$$
\widetilde V_Q(S)=\tau_J^{-1}
\mathbb E_\mu\!\left[
\sum_{j\ge J,k}2^{-2sj}Z_{Q,jk}^{\,2}\,\middle|\,S
\right].
$$

以 $\widetilde V_Q>K$ 定义坏胞。普通 separator 的 DLR 分解保证该指标及相应条件矩仅依赖相邻 separator 自旋。好胞保留低模条件均值向量及有限的中心矩量化标签；坏胞保留完整原相邻记录。所得响应记录记为 $\mathcal T(S)$，其真实零源律为 $\nu_{\mathcal T}=\mathcal T_*\nu$。低模均值仍是连续坐标，不人为赋予稀有性或质量。[R3，BM40–47；R4，§8]

已付结果有两个不同对象。第一，对规定源球半径 $R_*$，局部条件对数源函数在每个记录上都有误差

$$
\eta_{\rm src}
=R_*\sqrt{K\tau_J}+C R_*^2 2^{-sJ}+\eta,
$$

其中 $\eta$ 是中心矩量化误差；坏分支保持精确源函数。同一零源边缘律上的相应源倾斜可比较熵与总变差，多胞误差仍需可求和分配。[R3，BM47–49；R4，BE22]

第二，$64$ 色边流支持分离给出实际源倾斜下的联合界

$$
\mathbb P_{\mu_X}\{I\text{ 中各胞均坏}\}
\le A_X\bigl(\sqrt2e^{-K/8}\bigr)^{|I|/64},
\qquad
A_X=\frac{(\mathbb E_\mu e^{2X})^{1/2}}{\mathbb E_\mu e^X}.
$$

取足够大的固定 $K$，可支付坏连通分量的计数，得到其大小的指数概率尾；有界压力归一化源类具有一致的 $A_X$ 预算。嵌套条件记录还允许“某一共同层级所有指定胞均坏”，不允许每胞各选层级后直接套同一界。[R4，BE13–16]

**概率尾不等于活动量界。** $\nu_{\mathcal T}$ 的真实权重、旧记录给定 $\mathcal T$ 的条件核、带源内部重构核仍是有效对象的一部分。BM 的源误差比较没有控制这些对象的胞间相互作用，也没有允许将带源内部核换成零源核。[R3，BM48–49]

## 首轮目标与交付顺序

首轮只处理固定共同尺度，不先承担任意局部层级或全临界轨道归纳。目标是以真实零源边缘律为起点，把一个异常连通分量及其与周围好胞的耦合积分成**可核查的局部配分函数比或完整连通活动表示**，同时保留规定源球的误差预算。[R4，§9]

1. **固定精确权重。** 在有限胞族中指定 separator 几何、外记录处方、参考权重、好坏分解和保留变量；写清 $\nu_{\mathcal T}$ 及异常分量积分的真实定义。全部生成多体项和低模均值必须保留，不能将有限响应标签误作完整边界概率权重。
2. **先控制一个连通分量。** 从单胞和相邻胞簇开始，估计其局部配分函数比及对周围记录的依赖。明确采用全记录界还是实际律加权界、常数对 $n$ 的依赖，以及强局部项和可求和余项的划分。新增交付必须改善零源相互作用控制，仅提高源 Taylor 阶数不算跨过缺口。
3. **再支付连通分量求和。** 只有活动的定义与范数固定后，才能判断 BE 的概率预算是否足以吸收积分、组合计数和边界依赖。验收必须覆盖多个分量的相互作用及完整多体项，不能相乘单胞概率来制造独立性。
4. **接回源实验。** 对同一零源对象恢复局部源及精确重构核，核对多胞源误差的可求和分配；交付有限体积、边界、源球、$J,K$ 和胞尺度的完整量词。若只能得到固定尺度或实际律平均结论，应按此交接，不升级为无限体积 RG 闭合。

已有有质量隐图的完整局部作用量可帮助选择参考表示，但它作用于另一指定消元几何；不能未经核对就作为 $\nu_{\mathcal T}$ 的局部作用量。[R5、R7] 硬块磁化记录虽享有 BE 的概率估计，其相应局部标签性质尚未建立，暂不作为首轮对象。

## 失败信号与转向条件

若积分后的权重依赖远端完整记录，且无法在声明范数中局部化，需保留旧 separator 隐变量或重新选择参考表示。若活动增长吞掉坏区概率收益，应报告具体增长量；单独增大 $K$ 或细化源标签不能代替该估计。

若论证实际只控制源函数，而 $\nu_{\mathcal T}$ 的零源权重始终未动，应停止重复已有 BM 结果。若依赖临界低模均值小、任意硬后验的 FKG/DSS、坏胞独立，或每胞自由选层级后的无损联合尾，应撤回该步骤到原稿适用范围。全记录上界过强时，可评估实际律加权目标，但必须明确它能支持何种积分和后续传播。[R3–R4]

固定尺度活动受控后再交给方向 5、8 检验迭代；这里不预先认定所得类必然在新尺度闭合，也不从小异常概率推出非零 Binder 下界、固定振幅或全律唯一性。

## 十个方向的接口

| 方向 | 分工与交换对象 |
| --- | --- |
| [1：副本重叠观测与集体非高斯响应](../../critical-3d-ising-conformal-limit-phase-2-session-1/input/direction.md) | 方向 1 控制真实归一化观察后验中的信号及奇偶响应差；本方向提供可能兼容的局部异常记录控制，不替代其正信号下界。 |
| 2：本方向 | 同一零源边缘律、固定共同尺度上的异常区域积分、局部权重及完整多体活动量。 |
| [3：原始随机电流](../../critical-3d-ising-conformal-limit-phase-2-session-3/input/direction.md) | 原 current/pin 几何的绝对非高斯下界由方向 3 负责；相对源保真不能代替它。 |
| [4：磁压与 FK 屏蔽](../../critical-3d-ising-conformal-limit-phase-2-session-4/input/direction.md) | 非退化性与真实普通边界 FK 预算由方向 4 负责；局部有效密度须另核对能否接入该结构。 |
| [5：构造性 RG](../../critical-3d-ising-conformal-limit-phase-2-session-5/input/direction.md) | 接收异常区积分及活动量模块，负责完整强核演化、临界方向与跨尺度闭合。 |
| [6：固定纯幂归一化](../../critical-3d-ising-conformal-limit-phase-2-session-6/input/direction.md) | 源图表的红外上界归一化不决定 Ising 指数或固定振幅，交由方向 6 识别。 |
| [7：临界局域 phi4 桥梁](../../critical-3d-ising-conformal-limit-phase-2-session-7/input/direction.md) | 可比较异常区方法；软硬自旋的一致红外估计与普适性仍需方向 7 独立承担。 |
| [8：可观测量 RG](../../critical-3d-ising-conformal-limit-phase-2-session-8/input/direction.md) | 坐标跨记录旋转、跨尺度搬运与两个不同保留律间收缩交给方向 8；本方向只支付固定图表下的局部权重。 |
| [9：应力与 Ward](../../critical-3d-ising-conformal-limit-phase-2-session-9/input/direction.md) | 将来若需热、各向异性源，先证明本表示能承载它们；完整应力插入与共形升级由方向 9 负责。 |
| [10：可认证格点 bootstrap](../../critical-3d-ising-conformal-limit-phase-2-session-10/input/direction.md) | 可协助有限胞簇配分函数比或活动界的严格证书；跨尺寸传播不能由有限样本外推。 |

## 下次会话入口

先读本单元完整 ENTRY 和最新 status，再核对本基线的 BM §11–12、BE §6–9；需要公共输入时回读 CF13。记录新的主分支是否已支付零源活动量缺口。[R2–R4、R6]

随后只选一个普通 separator 几何及固定共同尺度，列清 $\nu$、$\mathcal T$、$\nu_{\mathcal T}$、坏分量、源球和积分顺序。第一批交付应是一项真实零源局部权重估计或明确失败机制，并注明是否只在实际律平均意义成立。不要重做已有联合概率尾，也不要提前启动方向 8 的跨律收缩问题。

## 来源

公开输入仅按下列一手资料的具体范围采用：

- [P1：Fröhlich–Simon–Spencer（1976），§2、Theorem 2.1](https://math.caltech.edu/SimonPapers/65.pdf)。
- [P2：Ding–Song–Sun，任意外场相关不等式，arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243v3)。
- [P3：Bałaban（1988），完整有效密度与大场区域的归纳组织](https://link.springer.com/article/10.1007/BF01217741)。

下列仓库来源全部固定到分析基线；“已付”均指作者探索稿中的推导状态：

- [R1：原题](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-2/input/problem.md)。
- [R2：Session 2 最新状态及当前边界](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-2/output/status.md)。
- [R3：BM，确定性边界模态、有限非线性源记录与重构范围](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md)。
- [R4：BE，联合异常区尾、共同层级范围与零源活动量缺口](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-exceptional-response.md)。
- [R5：HF，固定有限周期隐图与单锚自旋的完整局部轨道](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md)。
- [R6：CF，原态高斯边流输入及临界态识别](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-fluctuation.md)。
- [R7：BIL，有质量消元几何中的完整局部作用量及适用范围](https://github.com/TheorySwampland/ising-model-cache/blob/3c59dbc06cc14e7fffb018f342856b5fd86c85f2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md)。
