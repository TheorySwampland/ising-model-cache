# 局部应力与平移 Ward 恒等式

固定三维最近邻、单位耦合、零磁场、临界自由边界无限体积 Ising 态。研究原模型的磁场标度极限中的局部应力张量，先完成平移 Ward 恒等式。这是 Physics Atlas #13 的应力子问题；[母题完整陈述][parent]保留全标度极限、非高斯性、OS 公理和完整共形协变等要求。

本单元的目标是从这个格点模型构造局部应力插入 $T_{\mu\nu}$，并证明它与磁场的混合 Schwinger 分布满足

$$
\partial_{x^\mu}\left\langle T_{\mu\nu}(x)\prod_{i=1}^n\Phi(y_i)\right\rangle
=-\sum_{i=1}^n\delta(x-y_i)\,\partial_{y_i^\nu}
\left\langle\prod_{j=1}^n\Phi(y_j)\right\rangle .
$$

这里的等式按分布理解，重复指标求和，包含接触项。构造需说明局部性、归一化、算符混合及允许的改进项；同一应力候选须适用于任意固定有限个磁源。采用当前已有的方差归一化 $X_a(f)=A_R^{-1}\sum_x f(ax)\sigma_x$、$R=a^{-1}$ 及实际磁场矩收敛子列时，应明确结论覆盖的尺度族与假设，并使应力插入和磁场极限处于同一子列。

两个相隔固定宏观距离的磁源是自然的首个检验。所得控制要接回局部应力和完整平移 Ward 结构；更高磁阶、重叠源的接触项以及一般紧支测试场属于这条路线的后续闭合义务。应力插入可在重整化 Schwinger 分布或反射分离的 OS 框架中构造，范数与紧性应选用和该构造相匹配的表述。

完整目标由上述应力子问题确定。迹恒等式、virial current 和特殊共形变换是其后的母题接口；非高斯性已有其它研究单元负责。

本单元采用的证明思想、从原模型通向目标的粗图及可调整的环节见 [direction.md](direction.md)。粗图中的待证节点是研究设计，已有推导的来源与适用范围见 [README.md](README.md)。

[parent]: https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-9/input/problem.md
