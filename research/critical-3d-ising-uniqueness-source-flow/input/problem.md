# 三维临界 Ising 的子列唯一性

固定三维最近邻、单位耦合、零磁场、临界自由边界无限体积 Ising 态。采用 [foundation.md](foundation.md) 的固定光滑窗方差归一化 $X_a$、场律 $\mu_a$ 和全部切线集 $\mathcal K$。

本单元研究的命题是

$$
\mathcal K=\{\mu_*\},\qquad
\mu_a\Longrightarrow\mu_*\quad\text{于强 }\mathcal S'(\mathbb R^3),\quad a\downarrow0.
$$

量词包括所有实格距；极限非零，全部固定 Schwartz 混合矩沿全序列收敛。后三项可在唯一性得到后调用既有紧性和矩接口。本单元目标是证明此命题，或对这个确切临界模型和归一化给出严格否定。

这是 Physics Atlas #13 的全标度极限子问题。母题的固定纯幂振幅、非高斯性、OS 结构及完整共形协变要求保留在下列完整题面中。本单元以子列唯一性为完成标准；证明后可以继续研究正则变化的慢变因子如何收敛到正有限常数。高斯或非高斯的分支选择不作为启动唯一性证明的前提。

[Physics Atlas #13 完整题面](../../critical-3d-ising-conformal-limit-phase-2-session-9/input/problem.md)（[固定版本](https://github.com/TheorySwampland/ising-model-cache/blob/4420b49c6f7c14967434b02254c5b3f5a324e0a8/research/critical-3d-ising-conformal-limit-phase-2-session-9/input/problem.md)）。本单元初始证明思想见 [direction.md](direction.md)，来源与读取顺序见 [README.md](README.md)。
