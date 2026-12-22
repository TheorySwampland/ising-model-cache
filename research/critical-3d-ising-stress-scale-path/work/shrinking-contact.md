# 用收缩磁源检验临界时间窗口的剪切

[面对角剪切](plaquette-shear.md)给出 $C\chi_R/(1+u)$ 的原律响应上界，但在 $u\asymp\chi_R$ 时它只给常数。本节保留这条界对**三个测试支撑**的依赖。一个磁源归一化为近点插入，应变放在包住它的薄壳，另一磁源固定在远处。对适当选择的一条原临界磁子列，整个壳通量趋于零，而同一磁场所要求的平移接触趋于非零。取极限的顺序为先沿格点子列，再收缩第一个磁源。

## 原模型中的非零接触

以 $\chi_R$ 记半径 $R$ 盒中的原两点行和，等价盒约定只改变以下常数。任选 $1<s<4/3$ 与 $2<t<3$。存在趋于无穷的整半径 $R$ 满足
$$
 \chi_r/\chi_R\le (r/R)^s\quad(1\le r\le R),\qquad
 \chi_L/\chi_R\le (L/R)^t\quad(L\ge R)
 \tag{1}
$$
（整数半径；取整只引入常数）。由 $\chi_r\gtrsim r^{4/3}$，可取 $\chi_r/r^s$ 的任意晚前向纪录 $r_0$。在 $r\ge r_0$ 上选使 $\chi_r/r^t$ 最大的 $R$，因为 $\chi_r\lesssim r^2$ 最大值可达。$R$ 具有未来的 $t$ 界。在 $[r_0,R]$ 上又因 $r^{t-s}\le R^{t-s}$ 得过去的 $s$ 界，对更早半径利用 $r_0$ 的纪录性质。两界均在同一 $R$ 成立。[原临界尺度输入](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/susceptibility-exponent-constraint.md)

沿这条序列抽取原磁矩子列及非负位移测度 $K_R=\chi_R^{-1}\sum_zG(0,z)\delta_{z/R}\to K$ 的模糊极限。对紧支光滑测试，格点 Riemann 和给 $E[\Phi(f)\Phi(g)]=\int f(x)(K*g)(x)dx$，只用局部统一质量界与 $K$ 的偶性。$K$ 在固定盒有正质量（单位盒的 $K_R$ 质量为一），小盒 $K(B_\rho)\le C\rho^s$，大盒 $K(B_L)\le C L^t$。小盒界排除集中于零的原子，大盒界排除任何非零常数密度。如果 $K$ 在原点外所有方向的分布导数都为零，它在连通的穿孔空间为常数，这与上述三条性质矛盾。因此某方向 $\nu$ 和某个支撑远离零的固定光滑 $g$ 满足
$$
                        \partial_\nu(K*g)(0)\ne0 .
$$
可按立方对称性旋转坐标。此选择不预设临界指数、非高斯性或连续场的谱猜想。已有[非可和切线](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/nonsummable-tangent.md)提供了另一种选择好尺度的办法。

取非负单位积分的 $f_\rho(x)=\rho^{-3}f(x/\rho)$，$f$ 支撑在单位球内；取 $v_\rho(x)=e_\nu h(x/\rho)$，紧支光滑 $h$ 在单位球邻域恒为一。$\rho$ 足够小时 $v_\rho$ 在 $g$ 的支撑为零。应变 $\partial_\mu v_\rho^\nu$ 在两个磁源外，有 $O(\rho^{-1})$ 幅值和 $O(\rho^3)$ 体积。所要求的 Ward 值（整体正负取决于配对散度的约定）绝对值趋于 $|\partial_\nu(K*g)(0)|>0$，因为 $\int \partial_\nu f_\rho (K*g)\to-\partial_\nu(K*g)(0)$。至此所有源都来自同一切线。

## 可容许哪些二次系数

假定候选的一列分量对任意应变 $k$ 以
$$
 T_{R,\mu\nu}(k)=
 \sum_x k(x/R)\sum_{z,w} q^{\mu\nu}_{R,x}(z,w)
                   [\sigma_z\sigma_w-G(z,w)]
$$
读出，且 $B_R=\max_\mu\sup_x\sum_{z,w}|q^{\mu\nu}_{R,x}(z,w)|$。允许不平移不变的系数和固定有限个改进项，只要合并后满足同一界。固定微观偏移的应变系数不影响下述估计。对 $R\to\infty$ 中每个固定 $\rho$，
$$
 \left|\sum_\mu E[T_{R,\mu\nu}(\partial_\mu v_\rho^\nu) X(f_\rho) X(g)]\right|
 \le C (B_R\chi_R)\,\rho^{-1}
                  \frac{\chi_{\lceil C\rho R\rceil}}{\chi_R}.
 \tag{2}
$$
证明仍用 Lebowitz 完整协方差界。任意平移小盒上的行和满足 $\sup_z\sum_{y\in B_\ell}G(z,y)\le C\chi_{C\ell}$：扩大同形盒，以两个平移盒磁化的协方差覆盖左边乘 $c\ell^3$，再由 Cauchy–Schwarz 用一个盒的方差上盖。因此近磁腿的绝对权至多 $C\rho^{-3}\chi_{\lceil C\rho R\rceil}/A_R$，远磁腿至多 $C_g\chi_R/A_R$。应变权的绝对和至多 $C R^3\rho^2$，再乘 $B_R$ 即得 (2)。两个磁腿各被作为独立平移的概率混合时也仍成立，特别适用于终端的热权。

若 $B_R\chi_R$ 在该序列上有界，先沿格点子列再令 $\rho\downarrow0$，右侧至多 $C\rho^{s-1}\to0$。于是可以先依给定的预算上界选一个足够小的**固定** $\rho>0$，得到一对分离光滑磁源和一个固定紧支向量场，其 Ward 差额在以后尺度上绝对值有正下界。候选即使另有连续混合分布极限也会失去这个接触。对任何通过该测试族的这类二次张量，沿所选子列必须有 $B_R\chi_R\to\infty$，因有界子列本身也会失败。

## 代回复制模型

对副本平均场构成的梯度二次张量及二阶二次改进项，[精确热核回传](plaquette-shear.md)产生 $B_R\le C/(1+u)$。单副本面对角剪切也有同一精确二次代表。因而当 $\liminf u/\chi_R>0$、系数取固定的 Coulomb 单位时，上述**完整二次张量族**在选定原磁切线上缺失一项非零平移接触。单个非对角分量的上界只约束该分量；排除整张量时需每个相关分量均在预算内。可先直接同原初值磁源配对；在 $u=o(R^2)$ 的分支，还可用副本平均保留同一终端磁场，再用不同副本读出的公式回传。标签重复的误差对每个固定 $\rho$ 均随 $R$ 消失。这个结论在 $u\asymp\chi_R$ 已有效，无须先让 $u/\chi_R\to\infty$。

(2) 也适用于 $B_R\le C/(1+u)$ 的严格有限程近似。特别在 $u\asymp\chi_R=o(R^2)$ 上，将热核乘光滑截止 $\theta(z/(L_R\sqrt{1+u}))$，取 $L_R\to\infty$ 且 $L_R\sqrt{1+u}/R\to0$，再用此核作差分。核本身及前两阶差分的 $\ell^1$ 误差分别为 $o(1)(1+u)^{-k/2}$，$k=0,1,2$。例如在热核 Fourier 积分中对动量分部，可得 $|\nabla^k p_u(z)|\le C_{N,k}(1+u)^{-(3+k)/2}(1+|z|/\sqrt{1+u})^{-N}$：在零动量邻域以 $\sqrt{1+u}$ 缩放，高频部分指数衰减；乘截止后使用离散乘积法则。依[面对角稿的原磁配对界](plaquette-shear.md)，截断对每一固定磁阶只需 $o(1)\chi_R/(1+u)=o(1)$。所以此处可同时取得收缩的物理支撑和有界的混合磁读数，而归一化的 Ward 测试仍失败。

本检验把本路线的选择压到明确范围。固定归一化热剪切需要探索 $u=o(\chi_R)$；或者需使用超过 (2) 的系数预算或另一类算符。短时间内原格四点连通项的符号仍控制相对平移响应。上述必要条件不排除它给出正确值。
