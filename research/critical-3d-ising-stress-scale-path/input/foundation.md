# 可直接接入的既有结论

更新：2026-12-07。这里集中列出本机仓库已经给出论证的基础及其原稿；每项同时提供本机相对路径和 GitHub 固定版本。它们是研究输入，证明地位以原稿及所列复核为准。采用时匹配模型、归一化和量词；发现后续更正时记录更正来源。本页补充入口，不改变本单元原目标。

## 共同设定

固定三维最近邻、单位耦合、零场、临界自由边界无限体积 Ising 态。取固定非负、径向非增的光滑紧支窗 $\psi$，在包含 $[0,1]^3$ 的球上等于一，定义

$$
V(a)=\mathbb E\left(\sum_x\psi(ax)\sigma_x\right)^2,\qquad
b(a)=V(a)^{-1/2},\qquad
X_a(f)=b(a)\sum_x f(ax)\sigma_x,\qquad \mu_a=\operatorname{Law}(X_a).
$$

这里 $a\downarrow0$ 包括所有实格距。盒磁化率、锐块方差和本窗方差可按原稿比较；比较到常数只给紧性等控制，传递唯一极限或固定振幅还须跟踪相对归一化。压力归一化 $P^{-1}(a^3)$ 的不塌缩也须单独证明。

## 子列与矩

[单窗紧性与非零子列](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/compactness-route.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/compactness-route.md)）的 “One-test compactness criterion”“Unconditional nonzero subsequence”“Moment convergence and determinacy” 已给出：

* 任意 $a_n\downarrow0$ 有强 $\mathcal S'(\mathbb R^3)$ 律收敛子列，每个极限满足 $\mathbb E X(\psi)^2=1$。
* 沿每条已经律收敛的子列，全部固定 Schwartz 混合矩收敛；无需为每个矩重新选择子列。
* 共同 Schwartz 半范数控制、固定有限源的共同指数矩及矩确定性成立。完整特征泛函或一个稠密测试空间上的全部混合矩可识别场律。

同仓接口见 [field-interface.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/4420b49c6f7c14967434b02254c5b3f5a324e0a8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)）。其中非高斯性仍需要实际正的 Wick 缺口下界；基础紧性已经可用。

## 对称性、聚类与分离点

| 已有结论 | 原稿及适用范围 |
| --- | --- |
| 任意归一化切线的协方差形如 $c\delta_0+C_0(x)\,dx$，$C_0\ge0$、径向、局部可积，离原点连续，远尾至多 $C/|x|$；全部多项式 Schwartz 聚类成立 | [arbitrary-tangent-covariance.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md)） 的 “All real meshes” 与 “Consequence and limitation”。允许接触项，未选择唯一径向核。 |
| 任意切线的全场 Euclidean 不变性、任意仿射平面的多项式反射正性 | [axial-cone-tangent-rotation.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md)）；[独立采用复核](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/euclidean-tangent-adoption-review.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-2/msg/euclidean-tangent-adoption-review.md)）。该结果更新早期稿中“任意旋转仍待证”的状态。 |
| 各固定阶分离点 Schwinger 函数实解析；沿同一律收敛子列，格点关联在分离点紧集上局部一致收敛 | [higher-point-analyticity.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md)）；[lattice-higher-point-convergence.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)）。分离点结论本身不控制新复合算符的碰撞。 |

旋转论证的另一份复核见 [rotation-audit.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md)）。该复核已区分早期全阶累积量界的撤回与保留的旋转论证；需要高斯判据时读取修正后的 [gaussian-detection-repair.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)）。

## 尺度流与唯一性接口

[normalization-flow.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/normalization-flow.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/normalization-flow.md)）给出精确归一化尺度流。记 $f_\lambda(x)=f(x/\lambda)$，则

$$
\mathcal R_\lambda\mu
=\operatorname{Law}_\mu\!\left[f\mapsto
\frac{X(f_\lambda)}{\sqrt{\mathbb E_\mu X(\psi_\lambda)^2}}\right],
\qquad \mathcal R_\lambda\mu_a=\mu_{a/\lambda}.
$$

分母在紧尺度比区间上一致远离零。全部切线组成非空、紧、连通的集合 $\mathcal K$，对这个连续乘法群双向不变。有限或全不连通的 $\mathcal K$ 必为单点；目前仍须证明相应刚性或选择机制。

已有的全尺度升级：若 $\mu_{2^{-n}}$ 和 $\mu_{3^{-n}}$ 都收敛，就得到所有实格距的同一极限，两个网格的极限无需预先假设相同。一条几何网格收敛还允许对数尺度的周期相位。盒磁化率版见 [gaussian-endpoint-scale-flow.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md)）。

全律唯一性将推出 $b(a)=a^\kappa\ell(1/a)$ 的正则变化、$\Delta=3-\kappa\in[1/2,3/4]$ 及尺度协变。固定纯幂归一化还要求 $\ell(R)\to\ell_\infty\in(0,\infty)$。唯一协方差也会推出指数与齐次协方差，但全律唯一性仍需高阶信息。非高斯性、局部应力及特殊共形有各自的证明义务。

## 特殊切线与接触项

[euclidean-tangent-field.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)）已选出至少一条非零、Euclidean、无接触项的切线，且小距协方差可取 $C(x)\le A|x|^{-3/2}$。在其磁化率上增长指数等于二的分支中，选择得到 Coulomb 高斯场。选择定理不意味着每条切线都无接触，也未证明该高斯分支在原模型中发生。

[gibbs-contact-splitting.md](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/gibbs-contact-splitting.md)（[固定版本](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gibbs-contact-splitting.md)）已把任意切线实现为独立高斯白噪声与一个真实剩余场之和，剩余场具有规则矩层级并保留关联性；文末记录独立复核。它实现了早期形式接触矩分解，尚未排除白噪声系数。全簇 FK 捕获另有几何条件。

## 接入应力研究

磁场已有的子列、矩、Euclidean 对称和聚类可作为底座。新增 $T_{\mu\nu}$ 的插入界、与磁场的联合极限、局部性和含接触项的 Ward 恒等式须针对同一候选、同一子列建立。只在所选无接触切线或额外谱分支上成立的结果，保留这个范围。

原生 Ward 的现有精确接触与未消去体项见 [exact-spin-ward-contact.md](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md)（[固定版本](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md)）、[native-ward-multipole.md](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-multipole.md)（[固定版本](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-multipole.md)）、[native-ward-split-orbit.md](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-split-orbit.md)（[固定版本](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-split-orbit.md)）。这些是局部应力路线的输入；磁场紧性不自动给出应力紧性。
