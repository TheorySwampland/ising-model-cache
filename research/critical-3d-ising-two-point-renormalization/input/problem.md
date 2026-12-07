# 原临界二点函数的固定振幅幂律

## 原模型与完整目标

固定三维最近邻、单位耦合、零磁场、精确临界温度的无限体积自由态，记

$$
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c},\qquad q(n)=G(ne_1).
$$

证明存在由该模型确定的常数 $A\in(0,\infty)$、$p\in(1,3/2)$，使

$$
\boxed{\quad
\lim_{R\to\infty}\ \sup_{x\in\mathbb Z^3:\ |x|_2\ge R}
\left|\frac{G(x)}{A|x|_2^{-p}}-1\right|=0.
\quad}
$$

这是一个二点函数目标，包含同一指数、有限正振幅、所有大距离与方向一致性。指数的具体数值由研究决定；严格范围 $1<p<3/2$ 也是需要闭合的部分。正则变化、子列幂律或两侧幂界均按其实际强度记录。

## 共同二点读数

取固定非负径向光滑紧支平台窗 $\psi$，设

$$
M_R(f)=\sum_x f(x/R)\sigma_x,\quad
V_R=\mathbb E M_R(\psi)^2,\quad
Q_R(f,g)=\frac{\mathbb E[M_R(f)M_R(g)]}{V_R}.
$$

每层同时保留归一化二点形状 $Q_R$ 与真实参考方差 $V_R$。单窗自身归一时，记录它与这一共同规范的方差比。模型调节的比较可以使用两源磁压在零源处的混合二阶导数；高阶关联可作为证明该比较的内部工具。

目标若成立，令

$$
I_\psi(p)=\iint\psi(u)\psi(v)|u-v|^{-p}\,du\,dv,
$$

则 $V_R\sim A I_\psi(p)R^{6-p}$，$Q_R$ 收敛到按该窗方差一归一的 Riesz 协方差。原题的固定纯幂单位二点规范对应

$$
\Phi_a(f)=A^{-1/2}a^{3-p/2}\sum_x f(ax)\sigma_x,
\qquad \Delta_\sigma=p/2.
$$

由已有场紧性和矩接口可进一步接入相应的固定纯幂子列；本单元完成标准是上面的原二点定理。

## 与父题及相邻单元的关系

[Physics Atlas #13 完整题面](../../../../../research-atlas-cache/problem/0013-three-dimensional-ising-limit/problem.md)（[固定版本](https://github.com/ACACIA0047/research-atlas-cache/blob/0edf75a8ef47493f432e6becfcf925877382f442/problem/0013-three-dimensional-ising-limit/problem.md)） 还要求全场律、全部混合矩的全尺度极限、非高斯性、完整 OS 性质及共形协变。本单元负责其中的二点与固定归一化基础。已有全场唯一性路线继续研究高阶联合律；本单元以二点比较组织近似轨迹。严格指数改善可交给相邻非高斯路线的已知桥梁，采用时保留该桥梁的证明状态。
