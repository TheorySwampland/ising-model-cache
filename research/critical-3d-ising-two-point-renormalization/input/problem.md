# 原临界二点下指数的严格改善

## 原模型与主目标

固定三维最近邻、单位耦合、零磁场、精确临界温度的无限体积自由态，记

$$
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c},\qquad
q(n)=G(ne_1),\qquad
p_*:=\liminf_{n\to\infty}\frac{-\log q(n)}{\log n}.
$$

本单元完成目标为

$$
\boxed{\ p_*<\frac32.\ }
$$

等价地，证明存在固定 $\epsilon>0$ 和无穷多个整数 $n$，使

$$
q(n)\ge n^{-3/2+\epsilon}.
$$

带固定正前因子的版本可略减 $\epsilon$ 化成此式。这里允许不同尺度有不同局部斜率，也允许对数修正与振幅漂移；目标是原模型的严格子列幂增益。具体的指数值和两侧严格端点可以作为进一步结果。

## 近似轨迹中保留的二点读数

取固定非负径向光滑紧支平台窗 $\psi$，设

$$
M_R(f)=\sum_x f(x/R)\sigma_x,\quad
V_R=\mathbb E M_R(\psi)^2,\quad
Q_R(f,g)=\frac{\mathbb E[M_R(f)M_R(g)]}{V_R}.
$$

每层可用 $Q_R$ 描述归一化形状，同时保留 $V_R$ 或等价的原二点幅度，支付返回 $q(n)$ 的真实归一化。两源磁压在零源处的混合二阶导数可以作为比较对象；高阶关联可用于证明该比较。

主目标允许近似轨迹只进入并反复获得严格二点增益的区域。需要比较的是从固定原尺度到目标尺度的累计增益与累计损失，详见 [direction.md](direction.md)。

## 加强结果的层次

| 结果 | 增加的内容 |
| --- | --- |
| $p_*<3/2$ | 本单元主目标；无穷多尺度上的固定正幂增益已经完成。 |
| $q(n)=n^{-p+o(1)}$ | 全部大尺度的对数衰减指数收敛到同一个 $p$，强于下指数的严格界。 |
| $q(\lfloor tn\rfloor)/q(n)\to t^{-p}$ | 正则变化，进一步选择归一化协方差形状。单有对数指数极限尚不保证这一层。 |
| $G(x)\sim A|x|^{-p}$，$A>0$，方向一致 | 进一步选定有限正振幅，提供原题的固定纯幂二点规范。 |

这些加强结果按实际取得的强度记录，主任务不以它们为前提。

## 与父题的接口

[Physics Atlas #13 完整题面](../../../../../research-atlas-cache/problem/0013-three-dimensional-ising-limit/problem.md)（[固定版本](https://github.com/ACACIA0047/research-atlas-cache/blob/0edf75a8ef47493f432e6becfcf925877382f442/problem/0013-three-dimensional-ising-limit/problem.md)） 还要求固定纯幂归一化、全尺度场律及全部混合矩极限、非高斯性、完整 OS 性质和共形协变。严格 $p_*<3/2$ 可接入既有原磁窗反泡与非高斯子列桥梁，采用时保留其证明状态。固定振幅与全场唯一性继续有各自的证明义务。
