# 临界好尺度上的时间切片与中间谱尾

沿[同尺度能包构造](ordered-packet-supply.md)使用的无界整数 SQ 序列，原磁化场允许把有限枚空间抹平的自旋插入放在尖锐的时间切片上，包含多个插入同层的情形。这里给出格点误差，用来在高斯反证中直接读取时间转移的多项式，不必先选紧中间能窗。

## 一次切片平移

令 $X_b(k)=b_R R\sum_x b(x/R)\sigma_{(x,k)}$ 是欧氏随机变量，$b$ 是实光滑紧支撑形状。记 $C_b(n/R)=\mathbb E[X_b(0)X_b(n)]$。对 $0\le n\le R$，

$$
0\le C_b(0)-C_b(n/R)\le C_b' (n/R)^{1/2},
\qquad
\|X_b(n)-X_b(0)\|_{L^2(\mu_c)}\le C_b''(n/R)^{1/4}.
\tag{1}
$$

非负性用转移谱。证明上界时可对系数取绝对值。设 $u$ 为横向位移、$r=|u|_\infty$，$n\ge1$。当 $r\le n$，将 $G(u,0)$ 与 $G(u,n)$ 的绝对值相加，按平面壳求和。SQ 包络 $G(z)\le C h_R(R/(1+|z|_\infty))^{3/2}$ 使这部分至多 $C h_R R^{3/2}\sqrt n$。当 $n<r\le C_0R$，在 $0$ 到 $n$ 间逐格使用

$$
|G(z+e_3)-G(z)|\le (16/|z|_\infty) G(\lfloor |z|_\infty/4\rfloor e_1).
$$

结合 SQ 包络及轴向单调性，每个 $u$ 至多付 $C n h_R R^{3/2} r^{-5/2}$；超出原 SQ 半径但仍在固定 $C_0R$ 内时可增大依 $C_0$ 的常数。平面壳再求和仍至多 $C h_R R^{3/2}\sqrt n$。每个位移有至多 $C R^2$ 个起点。乘上切片系数平方 $(b_R R)^2$，用 $b_R^2R^6h_R\asymp1$ 得 (1)。$n=0$ 时两边同时为零。[加性梯度推导](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit/work/two-point-regularity.md) · [Aizenman–Duminil-Copin，§5.5](https://arxiv.org/html/1912.07973v4#S5.SS5)

将 $X_b\Omega$ 关于 $D=RH$ 的正谱测度记作 $\rho_b$。对 $\Lambda\ge1$ 取 $n=\lceil R/\Lambda\rceil$，有 $1-e^{-n y/R}\ge1-e^{-1}$ 于 $y\ge\Lambda$。于是

$$
\rho_b([\Lambda,\infty))\le C_b(\Lambda^{-1/2}+R^{-1/2}).
\tag{2}
$$

这控制同一原模型的整个高能尾；极限次序为固定尺度先耗尽横向体积。

## 固定阶混合矩

SQ 平面二点包络可和，给每枚固定切片源的方差以常数上界。GHS 与正包络因此对任一固定有限 $r$ 给 $\|X_b(k)\|_{L^r}\le C_{b,r}$，平移不改变常数。逐枚将时间指标改动至多 $\epsilon R+1$ 格。对于固定 $m$ 枚插入，对被改的一枚用 (1) 的 $L^2$ 界，其余各枚用 $L^{2(m-1)}$ 界。望远镜求和给整个混合矩至多 $C_m(\epsilon+1/R)^{1/4}$ 的误差，包括穿过相邻插入时刻的情形，因为此步在欧氏自旋联合分布中进行。

独立地对每一枚插入的时间在半径 $\epsilon$ 的宏观区间用光滑非负单位质量形状取平均。格点权重可按其黎曼和再归一化，该和在固定 $\epsilon$ 时趋一。平均后的随机变量是原三维测试场的线性探针。逐尺度匹配二点函数的高斯参考有同一 (1) 及所有固定阶矩界。因而沿任一原场趋高斯的 SQ 子列，**尖锐时间层上任意固定枚空间块的混合矩与其 Wick 值之差趋零**：先固定 $\epsilon$ 用已有的光滑场混合矩收敛，再以 (1) 取 $\epsilon\downarrow0$。这也适用于各层由 $\lfloor t_iR\rfloor+O(1)$ 给定、若干 $t_i$ 相等的情形。[原场紧性与矩传递](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

## 与偶波包的有符号谱

取先前的中心化双块 $Y=(X_cX_{c'}-\omega(X_cX_{c'}))\Omega$ 和实光滑紧窗 $p$。有符号测度

$$
\mu_R(A)=\langle X_a p(D)Y,\ \mathbf1_A(D)X_b\Omega\rangle
$$

满足 $\|\mu_R\|_{\rm TV}\le C$ 及 $|\mu_R|([\Lambda,\infty))\le C(\Lambda^{-1/2}+R^{-1/2})^{1/2}$。为说明前一向量的预算，作真空 Doob 变换，展开 $p(D)=\sum_{j\ge0}c_j C_j(S)$，其中 $S=e^{-D}$，$C_j$ 是移位 Chebyshev 多项式。系数快速衰减。由切片矩界，$\|Y\|_4\le C$；$C_j(S)Y$ 的 $L^2,L^4$ 范数分别至多 $C,C7^j$。在 $|X_a|\le A_0\sqrt{j+1}$ 上用前者，补集用后者及 $X_a$ 的次高斯尾，得到 $\|X_a C_j(S)Y\|_2\le C\sqrt{1+j}$。求和后 $\|X_a p(D)Y\|_2\le C$。谱分区上用 Cauchy–Schwarz，再用 (2) 即得有符号高能尾。[厚时间层的相同截尾估计](energy-transfer-bridge.md)

所有转移运算可先在有限圆柱上写，再固定 $R$ 耗尽。对当前测度，也可先将 $p$ 展成有限多项式，以包含切片插入的欧氏矩识别其对 $e^{-kD}$ 的积分，再按上述截尾估计取极限。总变差界仅对这个已经收缩到指定双局域试探态的一维测度作出。
