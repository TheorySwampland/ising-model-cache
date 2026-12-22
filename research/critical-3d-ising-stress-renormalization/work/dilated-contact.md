# 缩小两磁窗可以排除一阶放大候选

检验[上一批的局部剪切](running-shear.md)。格点分裂半径始终取原来的 $b=\lfloor R^{3/4}\rfloor$，角度差的放大倍数为 $R/b$。下述失败结果适用于这个固定半径、固定归一化的候选，不需对半径作平均。

设原磁场矩子列的位移协方差测度为 $K$，用格点 susceptibility 盒定义 $M(\lambda)=K([-\lambda,\lambda]^3)$。取本文所用的径向 Yukawa 协方差子列，非零距离处的密度记为 $k(|x|)$，允许原点有接触质量。$M(1)=1$ 依赖本文的盒归一化；使用另一固定归一化时下文的 $M(\lambda)$ 比值为 $M(\lambda)/M(1)$。立方盒边界没有质量，所以对任一固定 $\lambda>0$，
$$
 \chi_{\lambda R}/\chi_R\longrightarrow M(\lambda)/M(1).
$$
下标非整数时以相同的格点盒截断。该式直接来自 $\chi_R^{-1}\sum_v G(0,v)\delta_{v/R}\to K$。

**必要条件。** 若此候选沿这一子列对每个紧支无散度位移、每对光滑分离磁窗满足平移 Ward，则存在 $c>0$ 使
$$
                         M(\lambda)\ge c\lambda,\qquad 0<\lambda\le1.  \tag{1}
$$
特别地，在[已选出的临界磁场子列](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/nonsummable-tangent.md)上可以选出失败的固定光滑检验。该原稿的选择结论沿用其注明的紧性、径向协方差及端点等基线输入。它给出的内尺度质量指数 $\gamma\ge3/2$，包含 $\gamma=2$ 的 Coulomb 情形。这个应用没有使用未证的临界指数。

## 同一个分裂半径在较小磁窗上的预算

记 $A_R^2=R^3\chi_R$，$u_R=\chi_R/A_R$，$h_\lambda(z)=h(z/\lambda)$，磁窗 $f_\lambda,g_\lambda$ 同样定义。$H$ 为 $h$ 的对称梯度，$h$ 无散度。用 $S_R^b(h;f,g)$ 表示运行剪切核与应变的配对（包含 Ward 所用的负号和原固定系数），即 [running-shear.md](running-shear.md) 末式的左侧。在此式中 $S_R^b$ 是精确求和的主核；对原候选和任一**固定**测试，它与完整实际剪切的差为 $o(1)$。对于 $r=\lambda R$，用相同微观位移 $v$ 和相同的 $b$ 重写求和，得到
$$
 S_R^b(h_\lambda;f_\lambda,g_\lambda)=
 \frac{A_r^2}{\lambda A_R^2}\,
 \frac{\chi_r}{\lambda\chi_R}\, S_r^b(h;f,g).                         \tag{2}
$$
这是核的恒等式：两个磁源各给一个 $A_r/A_R$，应变给 $1/\lambda$，求和的空间归一化用 $R^3u_R^2=\chi_R$，额外放大倍数之比为 $R/r$。可把 $r$ 用作实数的采样尺度，勿在右侧将 $b$ 换成 $r^{3/4}$。对 $r$ 的核只用[原律反射界](reflected-shear.md)，并没有假定右侧的候选在 $r$ 处满足 Ward。因测试 $h,f,g$ 固定、每个固定 $\lambda$ 均有 $b/r\to0$，反射在 $r$ 处给 $|S_r^b(h;f,g)|\le C_{h,f,g}$，常数与 $\lambda$ 无关。对 $R$ 处组装误差先固定 $\lambda$ 取极限；$A_r^2/(\lambda A_R^2)$ 的极限为 $\lambda^2 M(\lambda)/M(1)>0$。因此无需随 $\lambda$ 一致的组装误差。

目标接触的同一缩放则只有式 (2) 的第一个因子。记 $W_{K,\lambda}(h;f,g)$ 为用缩放协方差测度 $K_\lambda(B)=K(\lambda B)/M(\lambda)$（其非零距离处的密度为 $\lambda^3 k(\lambda|z|)/M(\lambda)$）计算的接触；$M(1)$ 的单位取一。若原候选通过全部这些固定测试，必有
$$
 |W_{K,\lambda}(h;f,g)|\le C_{h,f,g}\,M(\lambda)/\lambda .             \tag{3}
$$
它比较的是同一磁场极限上不同大小的测试函数。

## 从一个分离的相对平移读出质量下界

取非负非零的 $f,g$，分别支撑在中心为 $-e_1/4,e_1/4$、半径 $1/32$ 的小球内。取紧支无散度 $h$，在第一球附近等于 $e_1$，在第二球附近为零（光滑截断后的向量势取旋度即可）。接触是 $\langle\Phi(\partial_1 f)\Phi(g)\rangle$ 在相应协方差上的值。对每一对 $y,z$，差向量的第一轴分量有固定符号且与长度之比有正下界，距离小于一。三维正 Yukawa 混合满足 $-k'(s)\ge k(s)/s$，直接对 $e^{-ms}/(4\pi s)$ 求导。故在任意 $\lambda>0$，
$$
 |W_{K,\lambda}(h;f,g)|\ge
 c_{f,g}\,\lambda^3 k(\lambda)/M(\lambda)
 \ge c'_{f,g}\, [M(2\lambda)-M(\lambda)]/M(\lambda).                  \tag{4}
$$
原点的接触质量不参与这两个估计。后一式用立方壳的体积和径向单调性。

由 (3) 及 (4) 的第一式，$k(\lambda)\le C M(\lambda)^2/\lambda^4$。对立方盒扩张求导有 $0\le M'(\lambda)\le C\lambda^2k(\lambda)$。将 $M'/M^2\le C/\lambda^2$ 从 $\lambda$ 积分到一即得 (1)。在 $M(\lambda)=\lambda^{\gamma+o(1)}$ 且 $\gamma>1$ 时，还有固定正差额的版本：任取 $1<d_0<2^\gamma$，存在任意小的二进尺度使 $M(2\lambda)/M(\lambda)\ge d_0$（否则迭代与对数指数矛盾）。此时 (4) 至少为 $c'(d_0-1)$，而候选按相同接触单位的绝对上界为 $C M(\lambda)/\lambda\to0$。**先选定其中一个足够小的 $\lambda$，再让原格点子列 $R\to\infty$**，即有 $\liminf_R |W-S_R|\ge |W|/2>0$，其中 $W$ 和 $S_R$ 在同一单位下计算。带回原始尺度时，两者均乘以同一个 $\lambda^2M(\lambda)$。由于条件得分的真实接触已经收敛，相同差额落在该候选的完整散度余项中。极限只对这个固定测试进行。

## 对新系数的约束

若核的放大倍数一般为 $P(R,b)$，(2) 中除接触因子外的比值为
$$
 \frac{\chi_r}{\chi_R}\frac{P(R,b)}{P(r,b)} .
$$
取 $P=(R/b)^s$ 且另有同阶的一致符号估计时，相同论证给 $M(\lambda)\gtrsim\lambda^s$（$s>0$）。对子列内质量指数 $\gamma$，这要求 $s\ge\gamma$。选择 $P(R,b)=\chi_R/\chi_b$ 使额外比值**精确为一**，对应局部拉普拉斯系数仅依赖 $b$。这种选择将未付的量改为真实四点角度响应在 $\chi_b/\chi_R$ 单位下的带符号配对，同时必须保留二阶的磁两点配对。这个缩放要求本身并不证明该系数给出 Ward 恒等式。
