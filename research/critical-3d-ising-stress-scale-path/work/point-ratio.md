# 原临界轴二点在任意两尺度间的相对衰减

记 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle$。对每个 $0<b<1$，存在与 $m,n$ 无关的 $C_b<\infty$，使
$$
             q(n)\le C_b(m/n)^b q(m),\qquad 1\le m\le n .                \tag{1}
$$
这是格点二点的相对上界，覆盖全部尺度，并保留右端实际的 $q(m)$。端点 $b=1$ 没有由下述反证确定。本文不需要磁场全律唯一性或无接触项。

## 向大尺度选纪录并去除原点集中

若 (1) 失效，能取 $m\le n$ 使 $n^bq(n)/(m^bq(m))\to\infty$。由红外逐点上界 $q(t)\le C/t$，$t^bq(t)\to0$。令 $s$ 为 $t\ge m$ 上 $t^bq(t)$ 的整数最大点。轴二点非增，故 $s/m\to\infty$；对所有 $t\ge m$ 有
$$
                       q(t)/q(s)\le(s/t)^b .                             \tag{2}
$$
在任何固定物理紧环上，插值 $G(\lfloor sz\rfloor)/q(s)$ 一致有界且格距增量为 $O(1/s)$。这里用 MMS 上界 $G(y)\le q(|y|_\infty)$ 及格差
$$
 |G(y+e_j)-G(y)|\le C |y|_\infty^{-1}q(\lfloor |y|_\infty/4\rfloor),
$$
再用 (2)。这些是[原格两点估计][gradient]的无条件输入。故可抽取局部一致的离原点极限 $K$，它非负、连续、具有全部立方对称，$K(e_1)=1$，且
$$
                     K(z)\le C_b |z|^{-b}\quad(z\ne0).                  \tag{3}
$$
以 (3) 的普通局部可积密度延到原点。原未经调整的点值归一化可能另有大的接触集中，不能直接假定其全分布收敛。

对九张坐标或面对角格点镜面，$K$ 的线性反射正性由原自旋直接通过：紧支测试严格位于开半空间，反射核求和只读取一个离原点有正距的紧集，因而只用未修改二点的局部一致收敛。也可直接令正侧点集逼近格点，传递有限反射 Gram 矩阵的正性。平移将镜面放在任意截距。[九镜径向性定理][radial]明确从这些严格半空间假设建立所需正定性，因此无需假定该点值归一化给出原场的新概率律。

## 径向化与平面读数

令 $Y(z)=e^{-|z|}/(4\pi|z|)$。乘积 $K Y$ 非负、离零连续，近零为 $O(|z|^{-1-b})$ 且局部可积，远尾满足 $C/|z|$。它保留立方对称和九面反射正性：严格半空间上反射采样的两个正矩阵逐项相乘仍为正，再对离原点连续的核作 Riemann 和。[九镜径向性定理][radial]开头对一般核的陈述，其全部假设现在适用于 $K Y$。所以 $K Y$ 径向，因 $Y$ 处处正且径向，$K$ 也径向。写 $K(z)=k(|z|)$。此处乘上 $Y$ 使真实的远尾满足所引定理；(3) 本身的远尾只有 $|z|^{-b}$。

在水平平面选径向非负 $f\in C_c^\infty(\mathbb R^2)$，令 $v=f*\widetilde f$ 在包含单位圆的圆盘内为正。置
$$
 B(t)=\int_{\mathbb R^2}v(u)k(\sqrt{t^2+|u|^2})\,d^2u\qquad(t\ge0).
$$
$k(1)=1$ 与连续性给 $B(0)>0$，而 (3) 给 $B(t)\to0$。另一方面，任意 $t_i>0$ 的 $[B(t_i+t_j)]$ 由原线性反射正性为正；平面层测试可以先沿法向光滑化再去掉，因所有反射间距均严格正。二阶主子式给中点对数凸，从而 $B$ 在 $(0,\infty)$ 凸。

转极坐标再令 $s=\sqrt{r^2+t^2}$。$v(r)=v_0(r^2)$，径向光滑窗的 $v_0$ Lipschitz 且紧支。于是
$$
 B(t)-B(0)=2\pi\int_t^\infty
  [v_0(s^2-t^2)-v_0(s^2)]k(s)s\,ds
  -2\pi\int_0^t v_0(s^2)k(s)s\,ds
          =O(t^2)+O(t^{2-b})=o(t).
$$
这同时给端点连续及 $B'(0+)=0$。凸性于是给 $B(t)\ge B(0)>0$，与远端衰减矛盾，证明 (1)。这一步从平面上一枚实际正截面测试得到次 Coulomb 奇性不可能，并未假定点归一化的辅助核已具备整套磁矩。

[gradient]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md
[radial]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md

## Coulomb 端点失败时的实际平移 Ward 分支

端点 $b=1$ 还能给一个只用原两点的充分分支检验。若
$$
                  \sup_{n\ge m\ge1}\frac{n q(n)}{m q(m)}=\infty ,
$$
则实际原磁切线族中有纯白 Gaussian 或纯 Coulomb Gaussian 切线。在这条切线上可在同一单层实现[全部一次平移接触](white-volume.md)。这没有断言该比值一定无界。

取违背有界性的 $m,n$ 序列。红外界使 $\sup_{t\ge m}tq(t)$ 有限。选整数 $s\ge m$ 达到该上确界的 $1-o(1)$ 倍，则 $s/m\to\infty$，对每个固定 $r>0$ 都有 $q(\lfloor rs\rfloor)/q(s)\le (1+o(1))/r$。令 $a_s=\chi_s/[s^3 q(s)]$；在半径 $s/3$ 的格盒用 MMS 下界求和，$a_s$ 一致远离零（半径可用 $s/4$ 避免取整）。在这些真实尺度上抽取磁律收敛子列，并令 $a_s$ 收敛到有限正数 $a_*$ 或无穷。用锐盒归一，轴向两点除以 $\chi_s/s^3$ 在每个固定 $r>0$ 趋于实际切线的分离核 $k(r)$。当 $a_s\to\infty$ 时，$k(r)=0$ 对所有 $r>0$ 成立，非零归一和[原 Gibbs 接触分解](../input/foundation.md)给纯白磁切线。

若 $a_s\to a_*<\infty$，有 $k(1)=1/a_*$、$r k(r)\le1/a_*$ 对所有 $r>0$ 成立。此时使用的是实际磁切线的正 Yukawa 谱，不需要为辅助点值归一化假设质量表示。$r k(r)$ 是质量谱的 Laplace 变换除以 $4\pi$，在 $(0,\infty)$ 非增。它在 $r=1$ 取上述上界，故在 $0<r\le1$ 恒定；一对不同正半径已足以迫使所有谱质量在零点。因此实际磁律由[单质量四点判据](single-mass.md)为 Coulomb Gaussian 与可能的白噪声之和。按[精确归一化尺度流](../input/foundation.md)放大空间窗，Coulomb 协方差乘 $r^5$，白项乘 $r^3$；同一闭切线族中得到纯 Coulomb 磁律。若实测到上述端点失败，原问题所需的子列因此由[原球壳及迹补项](spherical-shear.md)或白体积得分给出。这个结论只决定存在性分支，不将其升级为原场全尺度唯一性。
