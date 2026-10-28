# 方向 7：格点应力张量、局域 Ward 恒等式与共形提升

日期：2026-10-28。分析基准：`f3af2a10360d98855dff441eec50ba8e9c18fbc2`。本文是非权威研究路线图，不是完整证明、独立复核或形式化认证。公开结果、仓库探索结论与拟议引理具有不同证据地位。总导航见 [README.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/README.md)。

## 精确目标

固定单位耦合、零磁场、最近邻铁磁 $\mathbb Z^3$ Ising 的临界无限体积自由边界态。原题要求存在固定 $\Delta_\sigma\in(1/2,1)$、$c>0$，使

$$
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
$$

在全部实网格 $a\downarrow0$ 上于 $\mathcal S'(\mathbb R^3)$ 依分布收敛，所有 Schwartz 混合矩收敛；极限非 Gaussian，满足完整标量 OS 公理，包括欧氏不变性、反射正性、正则性、对称性与聚类性。离对角相关函数须光滑且 $S_2(x,y)=|x-y|^{-2\Delta_\sigma}$，并在合法有限点定义域内对全部 Möbius 变换协变。特殊共形变换属于目标，不能只证明平移、旋转和伸缩。[R1]

本方向负责从受控的临界场及尺度结构建立完整局域共形结构。应力张量路线是拟议的充分机制，原题本身没有预先赠送应力张量的存在性。

## 历史依据与仓库边界

**公开论证。** Delamotte–Tissier–Wschebor 2016 年研究 scale 到 conformal 的提升，使用 RG 和相关不等式。其正文 Eq. (24) 明确采用非微扰的 scaling-limit/operator-matching 假设，不能将论文标题读成指定 Ising 全缩放极限已被构造。[P1] 2018 年评论记录了围绕该证明的争论。[P2]

Meneses 等的 structural test 用 Monte Carlo 研究 virial 候选，给出最低候选维数 $\Delta_V>5$ 的数值证据，高于三维真正 virial current 所需的 $2$。这是对机制的有力指引，依赖数值及算符识别，不是这里所需的无条件格点排除定理。[P3]

**仓库探索。** [R2] 将 pressure tangent 与同一原模型的单位 bump 方差 tangent 联系，在明确采用冻结的协方差、接触项和层级结论后报告 $O(3)$ 不变性及分离点正则性；其中允许零场，且没有给出唯一极限、固定纯幂或特殊共形协变。[R3] 明确指出完整高阶球面 Ward 层级仍待证明，已有共同中心平移公式没有升级为 dilation 或 SCT Ward 公式。本文不把这些作者推导提升为已独立核查的公共定理，更不能从 cubic symmetry 直接推出连续旋转群。

## 记号与待证结构

记 $J$ 为自旋源、$h_{\mu\nu}$ 为平滑对称几何探针，$W_a[h,J]$ 为一个明确定义的变耦合格点生成泛函。首先要规定 $h\mapsto\beta_e(h)$ 及必要的局部探针，使 $h=0$ 恰好返回原始最近邻模型；对探针求导才定义裸应力插入。不能把格点上不存在的连续微分同胚对称当成精确恒等式。

最简单的候选来自方向 bond 差：若 $E_i(x)=\sigma_x\sigma_{x+e_i}$，则 $E_1-E_2$ 可探测无迹各向异性。它尚不是已归一化的 $T_{11}-T_{22}$。还须处理立方群不同表示、非对角分量、恒等算符及热算符混合，证明它们形成同一个连续自旋二张量。热调谐与张量归一化都需要独立条件，不能靠“减去平均值”全部完成。

目标是构造重整化分布 $T_{\mu\nu}$，并在所有合法插入上证明含接触项的平移 Ward 恒等式，例如采用相容的应力符号约定时

$$
\partial_x^\mu\left\langle T_{\mu\nu}(x)\prod_i\Phi(x_i)\right\rangle
=-\sum_i\delta(x-x_i)\partial_{x_i^\nu}S_n.
$$

该式首先应作为分布等式、对平滑测试成立；接触项的归一化、算符混合和极限交换均须证明。只检验 $x\ne x_i$ 处散度为零不能验证应力荷生成平移。

## 中心路线：迹、virial 与特殊共形变换

在尺度协变和局域应力结构已建立的条件下，识别可能的障碍

$$
T^\mu{}_{\mu}=\partial^\mu V_\mu
\quad\text{模去允许的 improvement 与接触项。}
$$

须排除的是维数恰为 $2$ 的非平凡、$\mathbb Z_2$-偶、非守恒 virial 向量，且正确区分总导数及可由 improvement 消去的部分。本文建议从不预设共形对称的 RG 算符空间、格点相关界或局域变形响应获得排除。用 CFT unitarity bound 或已假设共形对称的 bootstrap 来建立这一步，会循环使用结论。

若能构造改进后无迹的应力张量，并控制所有局域 Ward 接触项、远端边界项及算符变换，则可推出分离点的特殊共形微分约束

$$
\sum_i\left(2x_i^\nu x_i\!\cdot\!\partial_{x_i}
-|x_i|^2\partial_{x_i^\nu}+2\Delta_\sigma x_i^\nu\right)S_n=0.
$$

最后仍须利用正则性将无穷小恒等式积分到有限变换，并覆盖原题规定的 Möbius 合法定义域；关于无穷远点的换图与接触项不能省略。这里的每个箭头都是待核对的条件命题，不是由两点函数的幂律自动给出的结论。

## 可执行里程碑

1. **定义真正的格点探针。** 选一个有限支持的剪切或无迹各向异性扰动，精确写出一、二阶响应以及恢复原模型的条件。依赖有限图 Gibbs 微分恒等式；交付应包含全部生成插入和可能的热混合，先不声称应力张量已存在。
2. **控制一个张量插入及混合。** 对该插入与分离平滑自旋源建立一致分布界，找出可用的重整化条件。依赖 [03-constructive-rg.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/03-constructive-rg.md) 的算符控制或 [06-observable-rg.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/06-observable-rg.md) 的响应转移。不能只证明裸 bond 差不为零。
3. **证明一个完整平移 Ward 关系。** 固定二点自旋源，保留插入碰撞区域，在连续极限验证应力荷的作用。首批无需同时证明全部 $n$，但须给出可推广的误差范数。此结果比一个形式散度恒等式更有验收价值。
4. **建立非共形前提下的 virial 排除。** 目标为相关向量算符空间的谱间隙或等价相关界，而非检查有限几个“看起来可能”的算符。依赖尺度结构与算符完备性；之后才推进迹 Ward 恒等式及全阶层级。

## 转向标准与接口

若探针引起未受控的热 relevant 分量，应先解决临界流形的切向投影。若第二次粗粒化后生成的算符不在空间内，应退回建立混合矩阵与余项范数。若只有全局尺度恒等式，应将它交给 [04-scaling-normalization.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/04-scaling-normalization.md)，不能标为局域 Weyl 或特殊共形结论。若 virial 下界使用了 CFT 谱假设，应降为候选选择证据。

[01-random-current.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/01-random-current.md) 与 [02-pressure-screening.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/02-pressure-screening.md) 负责非退化及非 Gaussian 输入；[05-critical-phi4-bridge.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/05-critical-phi4-bridge.md) 可提供另一种连续张量构造，但必须把 Ward 插入一致传回原 Ising。[08-certified-bootstrap.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/08-certified-bootstrap.md) 可以认证有限格点响应界；连续 CFT bootstrap 适合在共形极限已建立后进一步识别谱。2025 年含 stress tensor 的混合 bootstrap 提供高精度参考数据，不承担本路线的存在性前提。[P4]

## 下次会话入口

- 先读 [R1]、[R2]、[R3] 和 [P1] Eq. (24)，列出已采用的场、旋转、正则性及尺度前提。
- 只选择一种有限支持探针，计算真实响应，写清裸张量、热混合、接触项的不同角色。
- 从“两自旋源加一个张量插入”的分布估计开始；为碰撞区域和远端截断分别设定可消失误差。
- 每项声称的 Ward 恒等式注明适用插入数、测试空间、接触项及边界处理；缺其中一项时保留为待证引理。

## 来源

[P1]: https://arxiv.org/html/1501.01776v4
[P2]: https://arxiv.org/abs/1802.07157
[P3]: https://arxiv.org/abs/1802.02319
[P4]: https://arxiv.org/abs/2411.15300
[R1]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/input/problem.md
[R2]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-rotation-bridge.md
[R3]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/output/status.md

- [P1 — Delamotte、Tissier、Wschebor：Scale invariance implies conformal invariance for the three-dimensional Ising model，2016][P1]。
- [P2 — 同一作者对 structural test 的评论，2018][P2]。
- [P3 — Meneses 等：A structural test for the conformal invariance of the critical 3d Ising model，2019][P3]。
- [P4 — Chang 等：Bootstrapping the 3d Ising Stress Tensor，2025][P4]。
- [R1 — 固定题面][R1]；[R2 — pressure tangent、正则层级及旋转的条件桥梁][R2]；[R3 — session 1 状态及未完成的高阶 Ward 层级][R3]。仓库链接均固定于上述基准提交。
