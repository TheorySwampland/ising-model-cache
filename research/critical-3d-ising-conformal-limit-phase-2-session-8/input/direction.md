# 方向 6：可观测量重整化与全律唯一性

日期：2026-10-28。基线：`f3af2a10360d98855dff441eec50ba8e9c18fbc2`。性质：非权威战略路线图，供后续会话接续；不替代研究单元原稿，不宣称新增定理已经证明。下文明确区分公开输入、仓库探索性推导与本路线待证目标。 总导航见 [README.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/README.md)。

## 提交前增量

同日补读 `c394e0d3b62d4cf01af7377e8dff2867598377a1`，保留上述原基线。新稿通过消去有质量的 separator 网络、保留完整开胞内部构型，得到强有限程核加指数小远程尾，并在同一固定有质量网络内控制完整相互作用的重复积分；源 Taylor jet 已有精确复合律及只依赖终端的阶数一致误差。[R5–R7] 固定外记录下的边界 Hessian 满足 $\operatorname{tr}(H_m/m)^3\le C$，各中间积分阶段的正响应块共用有限强模预算。[R5] 这些均为作者探索性推导，未获独立审核。

因此不再把“固定记录下压缩强响应模”或“源系数重复复合”作为首个缺口。新首目标是控制强响应子空间随记录与尺度的变化，或给出记录适配坐标的变换费用；随后才检验 O1。完整强核的临界演化、可复用粗坐标与跨边缘律收缩仍未建立。

## 原始目标

模型固定为三维立方格点上、单位最近邻铁磁耦合、零外场、临界逆温度下的无限体积自由边界态 $\mu=\mu_{\beta_c}^{\mathrm f}$。要求存在 $\Delta_\sigma\in(1/2,1)$、$c>0$，使

$$
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
$$

沿全部实网格 $a\downarrow0$ 在 $\mathcal S'(\mathbb R^3)$ 中依分布收敛，每个有限阶混合 Schwartz 矩也收敛；极限非高斯，满足包含聚类的完整题定 OS 公理，非重合点关联函数光滑，$S_2(x,y)=|x-y|^{-2\Delta_\sigma}$，并在各点及像均有限的定义域上满足完整 Möbius 共变性。[R1] 本方向主攻全律唯一性，须与归一化、非高斯下界和共形路线连接。

## 为什么值得独立推进

[方向 3](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/03-constructive-rg.md)控制完整有效作用量；这里尝试只控制平滑源生成泛函。若已有紧性、指数矩与矩确定性，这一较小对象足以识别极限场律，而无须逐项掌握所有生成相互作用。仓库已经给出精确保留核、源重构和矩确定性方面的探索性推导；尚未证明不同保留边缘律之间的收缩。[R2–R4]

必须分清两种比较：同一真实保留边缘律下，原源与近似源的重构误差；两个不同边缘律在粗粒化后是否靠近。已有熵估计主要属于前者。它们不能自动推出后者，也不能用条件期望的 $L^2$ 投影性质替代严格收缩。[R2–R3]

## 技术接口

以连续两层粗粒化组成一轮，$k$ 为轮编号；$\nu_k$ 是第 $k$ 轮起点的真实保留律，$\mathcal R_k$ 把它经两层积分及明确重标度送到 $\nu_{k+1}$，$X_k(f)$ 为平滑源。具体采用保留 separator 还是消去 separator 的几何必须固定，不可混用两者的条件核。归一化暂可采用 $b_a=P^{-1}(a^3)$，其中 $P(h)=p(h)-p(0)$；最终固定纯幂振幅由[方向 4](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/04-scaling-normalization.md)负责。对扰动 $d\nu_{k,t}=e^{tF}d\nu_k/\nu_k(e^{tF})$，定义响应

$$
\mathcal L_{k,F}(f)
=\left.\partial_t\log\nu_{k,t}(e^{X_k(f)})\right|_{t=0}
=\frac{\operatorname{Cov}_{\nu_k}(F,e^{X_k(f)})}{\nu_k(e^{X_k(f)})}.
$$

这是直接微分恒等式。取固定加权 Sobolev 源球 $\|f\|_{\mathcal H}\le1$，用 $\sup_f|\mathcal L_{k,F}(f)|$ 度量扰动。它首先只是半范数：必须对不可见方向取商，并证明真实粗粒化在该商空间良定义。

在强子空间跨记录控制之后，**主要待证目标**是对每轮两层粗粒化响应建立尺度一致的横向界：

$$
\bigl\|(1-\Pi_{k+1})D\mathcal R_k(1-\Pi_k)\bigr\|_{\rm obs}
\le\rho<1.
\tag{O1}
$$

$\mathcal R_k$ 必须来自真实条件核及明确重标度；$\Pi_k$ 必须实际构造并验证闭合。磁、热和归一化方向只是自然候选，不能把预期 CFT 谱当作已证明的完整方向清单。先得到有限盒、连续两层、线性化的一致界，再控制非线性余项与重复迭代。

期望终点是平滑源距离

$$
d_{\rm obs}(\mu,\nu)=\sup_{\|f\|_{\mathcal H}\le1}
\left|\log\mathbb E_\mu e^{X(f)}-\log\mathbb E_\nu e^{X(f)}\right|
$$

沿真实轨道满足 $d_{k+1}\le\rho d_k+C r_k$、$\sum_k r_k<\infty$。这才给出 Cauchy 机制。还需尺度相位一致或尺度比趋近一时的稳定性，才能从二进尺度收敛升级到全部实网格。

## 已有支点与障碍

**公开输入。** Ding–Song–Sun 的任意实外场协方差比较作用于同一有限铁磁图，提供逐项上界；它不提供任意有符号方向上的 Loewner 矩阵比较。[P1]

**仓库探索性支点。** 普通 separator 内部满足全记录源范数；局部解析反项与源重构可承受任意可积终端权重。正线性平面源保留原模型源结构，有限阶混合矩与响应可比较。[R2–R3] 这些结果使响应算子有可用定义，但没有证明 O1。

**结构性障碍。** 对旧的“保留 separator、消去内部”映射，仓库推导真实临界保留影响矩阵满足 $\rho(\overline C_m)\ge1$，不能要求它严格 Dobrushin 收缩。[R2, §8] 新谱预算也未给出记录无关的低模子空间：其原稿还给出抽象矩阵障碍，说明现有逐项核上界与三次迹界不足以强迫固定 Fourier 子空间。[R5, §7] 也不能把整个块磁化分布都宣布为“固定临界坐标”，再只压缩其余信息；那会把主要唯一性问题原样留下。

## 第一阶段交付

1. 从 R5 已有固定记录强子空间出发，控制它在真实记录变化下的正则性，或构造带可控费用的记录适配方案；说明采用全记录界还是原律平均界，并检验其与线性源及热扰动的耦合。
2. 复用 R6 的源复合与终端误差、R7 的完整作用量表示，定义每轮两层响应的观测商空间；证明固定网络作用域没有被越过，或补上跨出网络的新估计。
3. 对强有限程核建立 O1 及非线性余项界，再组织可求和预算、连续尺度相位及混合矩。有限维谱数值只能寻找估计，不能替代尺度一致证明。

实际进展应表现为严格的收缩余量、可求和误差或临界方向闭合定理。再提高一次同一边缘律下的源近似阶数，本身不算跨过本方向的主要缺口。

## 验收量词

每条收缩陈述都应说明比较哪两类边缘律、允许哪些边界扰动、是否只在线性化处成立，以及常数对盒尺寸、层级、源球和尺度相位是否一致。只有真实轨道附近的局部吸引也有价值，但必须证明原轨道进入并留在这个邻域；不能从一个假想固定点的稳定性反推格点模型已经属于其吸引域。

用于生成泛函距离的候选律还须具有共同指数矩包络。原态的估计未必对任意密度扰动继续成立，任意终端权重下的条件源控制也不等于两个终端权重之间的距离控制。应把这两项分别列入引理。若只能证明若干测试函数的收缩，先报告该有限维分布的结论，再通过源空间稠密性和一致紧性扩展；不要直接升级成整个随机分布的唯一性。

## 止损判据与连接

若横向范数随尺度增长、候选临界空间持续膨胀，或只得到 $\rho_k\uparrow1$ 而无可积控制，应回到[方向 3](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/03-constructive-rg.md)检查有效相互作用。若加入高斯观察噪声才有收缩，必须证明噪声消失时仍可控制或有一致去噪论证；固定噪声制造的收缩不足以识别原场。若两点函数已经一致而高阶生成泛函仍不收缩，应保留该分歧，不宣称全律唯一。

[方向 1](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/01-random-current.md)与[方向 2](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/02-pressure-screening.md)提供非退化和非高斯幅度；方向 4 固定尺度与振幅；[方向 8](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/08-certified-bootstrap.md)可辅助验证有限尺度响应界；[方向 7](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/07-stress-ward.md)补足完整共形性。本方向没有独立解决整条联合命题。

## 下次会话入口

- 先读 R1、R5 的 §1、§7–8、R6 的复合与终端误差作用域、R7 的固定网络限制，再回看 R2 的 §8、§11；不要重复已经完成的固定记录谱预算或源 jet 复合。
- 选择一对真实尺度，固定源球和边界处方，写出上述密度扰动的响应恒等式。
- 第一批工作只回答：强子空间如何跨记录搬运、该费用能否控制、强核的横向响应是否存在一致严格余量。
- 将结论分别登记为已推导、附条件、数值证据或失败；没有跨边缘律估计时，明确记录“唯一性机制仍未建立”。

## 来源

- [P1：Ding–Song–Sun，任意外场相关不等式，arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)。
- [R1：固定题面](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/input/problem.md)。
- [R2：正 separator 源、保留相互作用及非收缩障碍](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/retained-interaction-response.md)。
- [R3a：全记录条件源范数](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/uniform-fiber-source.md)；[R3b：局部源反项与重构](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/fiber-counterterm.md)。
- [R4：压力切线、矩确定性及作用域](https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-tangent.md)。
- [R5：增量的三次谱预算与记录依赖障碍](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-action.md)。
- [R6：增量的精确源 jet 复合及终端误差](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-source-composition.md)。
- [R7：增量的完整局部作用量、固定网络复合与强核分解](https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md)。
