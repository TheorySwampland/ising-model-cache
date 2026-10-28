# 方向 4：标度刚性与固定纯幂归一化

日期：2026-10-28。用途：供后续 session 研究指数、运行归一化和固定振幅。研究基线：`ACACIA0047/ising-model-cache@f3af2a10360d98855dff441eec50ba8e9c18fbc2`。 总导航见 [README.md](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/README.md)。

**地位：非权威研究路线文档。** 公开结果、仓库作者推导与本文建议的待证目标分别说明。本文没有证明临界指数、固定振幅或场极限唯一性，也不把冻结导航的检查标签视为证明。具体执行范围由当次任务及仓库入口确定。

## 1. 原题为什么需要独立的归一化方向

原模型为三维最近邻、单位耦合、零磁场、临界自由边界无限体积 Ising 态。原题要求存在固定 $c>0$ 和 $\Delta_\sigma\in(1/2,1)$，使

$$
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
$$

沿所有实格距在 $\mathcal S'(\mathbb R^3)$ 中收敛，全部 Schwartz 混合矩收敛；极限非高斯、满足完整标量 OS 公理，并有光滑分离点关联、规范化二点函数及包含特殊共形变换的 Möbius 协变。[固定题面][problem]

本方向负责区分并连接四层陈述：存在某个归一化的非零切线；存在标度指数；归一化正则变化；慢变因子趋于有限非零常数。前三层都不能自动替代第四层。即使完成第四层，全部高阶极限唯一性和共形性仍需其他机制。

## 2. 历史依据与当前边界

Wilson 的 RG 框架解释幂律如何由不动点及其线性化产生，趋近不动点的误差则决定修正标度。[L1][wilson] 对原三维最近邻模型，Duminil-Copin–Panis 的公开结果证明：若两点临界指数 $\eta$ 存在，则 $\eta\le1/2$。该定理没有证明指数存在，也没有给三维两点函数的固定振幅幂律。[L2，Theorem 1.5][dcp]

物理上常用的 $2\Delta_\sigma=1+\eta$ 以相应两点标度识别为前提。数值上的 $\Delta_\sigma\approx0.518148806$ 可指导实验，但不能放入本方向的证明作为已知原模型指数。[L3][bootstrap]

仓库已给出 pressure normalization、若干尺度恒等式、三个方差极限的条件判据，以及四点张量的正 Stieltjes 输运。其条件判据将未知问题压缩为可观测量收敛或实际张量增长，但尚未证明这些关键渐近条件。[R1][dilation]、[R2][tensor]

**提交前更新。** 后继提交 `c394e0d3b62d4cf01af7377e8dff2867598377a1` 加强了完整局部作用量、指定范围内的消元复合和源精度。其状态稿仍明确保留 pressure noncollapse、固定非零纯幂振幅与全序列唯一性为未决目标。新工具可成为下述可求和漂移估计的来源，但尚未证明 V3 或慢变因子的收敛；本方向的两道关口未改变。[更新状态][new-status]

## 3. 固定符号与精确尺度关系

令 $P(h)$ 为原模型的无限体积临界磁压增量，$P(0)=0$；对 $h>0$ 记 $M(h)=P'(h)$。采用仓库的运行归一化

$$
b(a)=P^{-1}(a^3),\qquad
\Psi_a(f)=b(a)\sum_x\sigma_xf(ax).
$$

这里的 $\Psi_a$ 与原题固定纯幂场 $\Phi_a$ 是两个不同对象，未经证明不能互换。压力族的紧性、源界及矩传递按 [source growth][growth] 与相关稿件各自的前提使用。

取 $\psi(x)=e^{-|x|^2/2}$、$\psi_r(x)=\psi(x/r)$，定义 $v_a(r)=\mathbb E\Psi_a(\psi_r)^2$。由原格点求和直接得到

$$
\Psi_a(\psi_r)=\frac{b(a)}{b(a/r)}\Psi_{a/r}(\psi),\qquad
v_a(r)=\left[\frac{b(a)}{b(a/r)}\right]^2v_{a/r}(1).
$$

该关系是同一原模型上的恒等式，不需要先假设极限尺度不变。它把有限个方差极限与运行归一化比值联系起来。

## 4. 第一关口：两个独立尺度与正则变化

**待证目标 A（V3）：**沿全部实格距 $a\downarrow0$ 证明

$$
v_a(1)\longrightarrow v_1>0,\qquad
v_a(2)\longrightarrow v_2,\qquad
v_a(3)\longrightarrow v_3.
$$

仓库 [pressure dilation，§§1–3][dilation] 给出条件推导：V3 结合精确尺度关系和运行归一化的单调性，可使 $b$ 正则变化，写为

$$
b(a)=a^qL(a),\qquad q=3-\Delta_\sigma,
\qquad \frac{L(ta)}{L(a)}\longrightarrow1\quad(t>0).
$$

相应压力指数为 $p=3/q$。稿件进一步识别完整径向协方差与限制指数范围时，另有冻结的协方差、旋转、层次及端点输入；不能把这些推论全部算成仅由三个标量极限得出的无条件结论。

$2$ 与 $3$ 的作用是其对数比无理，避免只在一个离散尺度群上得到标度关系。只证明 $b(a)/b(a/2)$ 有极限，可能允许对数周期因子。抽取同时使三个方差收敛的子序列，也没有证明 V3。

**建议的首个攻击目标：**给一族实际方差尺度比建立对尺度相位一致的 Cauchy 或收缩估计。若最初只能做 dyadic 序列，应同时写出将 $a$ 与 $ta$、$1\le t\le2$ 比较的误差义务；仅有稠密尺度标签不够，必须控制相位间差异。

## 5. 第二关口：排除慢变振幅漂移

假设已经得到上式正则变化，定义

$$
\Delta_{\mathrm{eff}}(a)=3-\frac{d\log b(a)}{d\log a}.
$$

在 $P$ 可微且 $h=b(a)$ 的正场范围内，

$$
\frac{d\log b(a)}{d\log a}
=\frac{3P(h)}{hM(h)},\qquad
\frac{d\log L(a)}{d\log a}
=\Delta_\sigma-\Delta_{\mathrm{eff}}(a).
$$

**待证目标 B：**证明 $L(a)\to L_*\in(0,\infty)$。一个较强但清楚的充分条件是

$$
\int_0^{a_0}|\Delta_{\mathrm{eff}}(a)-\Delta_\sigma|\,\frac{da}{a}<\infty.
$$

目标 B 的必要对象是对数原函数的收敛，绝对可积只是可采用的充分版本。仅有有效维数趋于常数不保证原函数收敛。例如 $L(a)=|\log a|^\gamma$ 可缓慢趋零或趋无穷；适当的 $1+\epsilon\sin(\log\log(1/a))$ 则可正、有界、慢变而不收敛。这些是说明推理缺口的标量例子，不是原 Ising 的反例。

若后续还证明 $\Psi_a$ 的协方差极限为 $A|x-y|^{-2\Delta_\sigma}$、$A>0$，那么取

$$
c=\frac{L_*}{\sqrt A}
$$

才可将原题的固定纯幂场归一化为单位二点振幅。这个选择以 $L_*$ 和 $A$ 的存在为前提，不能预先宣布。

**首个可实施目标：**从 [方向 3](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/03-constructive-rg.md) 或 [方向 6](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/06-observable-rg.md) 的横向稳定中导出一个实际可积误差；或者直接控制磁压比值的对数漂移。若只能证明每层误差趋零，应继续检查其尺度和是否收敛。

## 6. 四点输运能提供什么

基线 [symmetry 09][tensor] 将原四点缺陷写成正张量测度的尺度输运，并把特定角量饱和与慢变性质、把固定非零振幅与实际累计张量增长联系起来。这提供另一个针对目标 B 的接口。

但稿件也明确构造了正 Stieltjes 变换层面的振荡和慢变例子：归一化 posterior 的 Beta 选择可以与总振幅不收敛，甚至趋零共存。这些例子未被声称为 Ising 张量；其意义是仅有抽象正输运、角量区间和形状收敛不够。

若选择这条分支，下一项应当证明**实际 Ising 四点张量**的累计增长性质，并明确需要哪些空间、接触或跨尺度约束来排除抽象变换允许的漂移。再次证明同一正变换恒等式，不会自动选择指数或振幅。

## 7. 建议的研究批次与完成判据

1. **非退化接口。** 从 [方向 2](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/02-pressure-screening.md) 取得或明确保留同一 $b(a)$ 下的方差正下界。若仅有另一个方差归一化的非零切线，不能直接借来证明 $v_1>0$。
2. **标量尺度阶段。** 针对 V3 的一个固定源族建立全尺度收敛机制。记录定理控制的是方差、比例、导数还是某个抽取子序列。
3. **振幅阶段。** 证明目标 B，或给出足以推出 B 的可求和误差。目标 A 与 B 分开陈述。
4. **全律阶段。** 将二点结果接入 [方向 6](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/06-observable-rg.md) 的生成泛函或混合矩唯一性。相同协方差不会确定非高斯联合律。
5. **共形阶段。** 将已固定的标度与幅度传入 [方向 7](https://github.com/ACACIA0047/ising-model-cache/blob/fd62b48907fbcbc72783b9afb44e9f99c03d83a7/sidecar/07-stress-ward.md)；尺度关系不直接提供特殊共形 Ward 恒等式。

可计为本方向的实质成果：一个全实格距的方差比值极限、一个控制尺度相位的估计、一个实际归一化漂移的可积界，或排除某种真实 Ising 张量渐近的证明。数值有效指数平台、有限尺度拟合与抽取子序列都只能标为辅助信息。

## 8. 后续 session 的起点

先读 [pressure dilation §§1–3、7–9][dilation]、[pressure scaling][scaling] 与 [symmetry 09 §§7–9][tensor]。选择“压力比值”或“实际四点累计张量”作为本批唯一主接口，写出所需的同一归一化方差下界。第一份新记录应区分：V3 是否成立、正则变化是否成立、慢变振幅是否收敛、高阶律是否唯一。不要以其中一项替代另一项。

## 9. 来源

- [L1：Wilson（1971），RG 的标度图像][wilson]。
- [L2：Duminil-Copin–Panis，三维条件性指数界及临界两点下界][dcp]。
- [L3：Chang 等，2025 stress-tensor bootstrap 数值数据][bootstrap]。
- [R1：pressure dilation，三个标量极限的条件判据][dilation]。
- [R2：symmetry 09，四点输运与振幅边界][tensor]。
- [R3：pressure scaling，运行归一化与漂移][scaling]。
- [R4：source growth，压力归一化和源控制][growth]。

[problem]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/input/problem.md
[wilson]: https://doi.org/10.1103/PhysRevB.4.3174
[dcp]: https://arxiv.org/html/2404.05700v2
[bootstrap]: https://arxiv.org/abs/2411.15300
[dilation]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-dilation.md
[tensor]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/symmetry-09.md
[scaling]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-scaling.md
[growth]: https://github.com/ACACIA0047/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md
[new-status]: https://github.com/ACACIA0047/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/output/status.md
