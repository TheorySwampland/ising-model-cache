# 已有尝试离目标的距离

2026-12-02 的清点，范围是本机 `ising-model/research/` 的 14 个单元和 `ising-model-cache/research/` 的 16 个单元。目标是固定探针的 Binder 缺口 $D_R=3-\mathbb E Y_R^4$ 满足 $\limsup_R D_R>0$。

清点由三路只读代理完成，本页只转述各稿自己的陈述，没有复核其证明。洛伦兹单元的条件定理另有抽查，见[路线](../output/route.md#已有输入的可信度)。

## 结论

* 没有任何单元声称完成证明，也没有任何无条件下界不随 $R$ 趋零。
* 没有任何单元用最近邻的局域性，把平均场界或边际界改进一个固定幂次。局域性的收益都停在对数或更弱。
* 最接近的是三类条件结论。它们各自把原题换成一条缺失估计，三条缺失估计在物理上是同一件事。

## 最接近的三类

| 类别 | 结论 | 缺的估计 | 位置 |
| --- | --- | --- | --- |
| 二点条件 | $\liminf_R\chi_{KR}/\chi_R>K^{3/2}$ 或 $p_*<6/5$ 推出非高斯子列 | 原模型的二点下界 | [一倍率](../../critical-3d-ising-lorentzian/work/stieltjes-four-leg-growth.md)、[$6/5$](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md) |
| 加边界磁化 | $D_R\ge c/u_R^2$，$u_R$ 为加边界块磁化除以自由标准差 | $u_R$ 沿无界尺度有界 | [环带方差](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md)、[硬墙端点](../../critical-3d-ising-spde/work/endpoint-screening-test.md) |
| 融合收缩 | $\eta(\rho R,R)\le q\,\eta(2\rho R,R)+o(1)$ 且 $q<1$ 推出非高斯 | 近对尺度上不接通概率的幂律收缩 | [临界 OPE 截断](../../critical-3d-ising-non-gaussian-tangent/work/critical-ope-cutoff.md) |

第二类是边界形式的超标度关系，第三类等价于能量算符有正的反常维数。三类都没有推进缺失估计本身的机制。

## 无条件下界的现状

| 速率 | 适用范围 | 位置 |
| --- | --- | --- |
| $R^{-120/649-\varepsilon}$ | 四盘迟滞积分，子列 | [洛伦兹状态](../../critical-3d-ising-lorentzian/output/status.md) |
| $R^{-(\sqrt{13}-3)/2-o(1)}\approx R^{-0.30}$ | 子列 | [内部响应](../../critical-3d-ising-spde/work/interior-response.md) |
| $R^{-1/3}(\log R)^{-5/3}$ | $n^{3/2}G(ne_1)\ge\eta$ 的尺度 | 旧仓 `gpt-6-astra-pro` 的 `native-row-energy-and-capacity-quantiles.md` |
| $\gg R^{-3/4}/\log R$ | 全尺度，有非作者复核 | 旧仓 `gpt-6-astra-pro-3.3.2` 的 `native-path-capacity-anchor.md` |
| $(\log R)^{-C}$ | 正则变化分支 $1\le p<3/2$ 的无穷多个尺度 | [多壳屏蔽](../../critical-3d-ising-lorentzian/work/annular-screening-binder.md) |

## 用到最近邻局域性的结果

* 厚壳屏蔽给出 $\limsup_r r^{3/2}G(re_1)=\infty$，并排除 $r^{-3/2}(\log r)^\alpha$ 在 $0\le\alpha<\alpha_*$ 的修正。[对数排除](../../critical-3d-ising-lorentzian/work/logarithmic-shell-exclusion.md)
* 压强路线在 $G\asymp|x|^{-3/2}$ 下得到 $A_*(h)\ge c[\log\log(1/h)]^{1/64}$。[电流与压强](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md)
* 微观厚壳的最优线性预测与真实条件期望之间有常数级的差。[微观壳预测](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md)

## 本单元接手的旧缺口

旧仓两次写下同一条未证的步骤：把格点的条件独立性传给高斯场极限。

* 第一个单元的边界 Markov 路线需要「微观条件均值可由光滑边界迹的多项式一致逼近」。[旧状态第 490 行](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/output/status.md)
* 第二个单元的高斯板定理需要「微观板条件均值的一致可恢复性」。[旧状态第 113 行](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/output/status.md)

当时即使补上这一步，也只能排除 $\Delta_\sigma>1/2$ 的高斯候选，$\Delta_\sigma=1/2$ 的自由场仍无法排除。2026-12-01 的一倍率条件定理补上了后一半，所以这条旧缺口现在是充分的。

## 数值

* 自由盒 $R=6$–$16$ 的 Binder 缺口约 $0.52$–$0.71$，依赖盒尺寸，没有可辨的趋势。[Binder 记录](../../critical-3d-ising-current-numerics/output/binder.md)
* 两条原电流的平面接触概率从 $R=22$ 的 $0.437$ 降到 $R=44$ 的 $0.333$。[接触记录](../../critical-3d-ising-current-numerics/output/contact.md)
