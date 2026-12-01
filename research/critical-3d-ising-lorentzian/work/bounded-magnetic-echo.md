# 用有界的幺正磁脉冲读取真空交换子

在原临界无限自由态取四个横向分离的固定光滑磁盘。$X_i$ 是时零的题面规范磁化，$X_i(t)=e^{itRH}X_ie^{-itRH}$。一次脉冲取
$$
      U_i(\alpha,t)=e^{i\alpha X_i(t)},\qquad
      c_{ij,R}(t,s)=\omega([X_i(t),X_j(s)])\in i\mathbb R .
$$
在格上 $e^{i\alpha X_i}$ 是盘内各个真实自旋旋转的乘积，各自的旋转角由磁化系数确定。下面的相位只使用同尺度的真空磁二点。以 $f_i$ 为各自固定实时间形状，设置
$$
 \begin{split}
 B_{ij,R}(\lambda)={1\over4}\sum_{\alpha,\beta=\pm1}\alpha\beta
  \iint f_i(t)f_j(s)\big[&
 U_i(\alpha\lambda,t)U_j(\beta\lambda,s)\\
 &-e^{-\alpha\beta\lambda^2 c_{ij,R}(t,s)}
       U_j(\beta\lambda,s)U_i(\alpha\lambda,t)\big]\,dt\,ds,\\
 \mathcal A_R={}&\int_0^1
      \left|\langle B_{12,R}(\lambda)\Omega,
                         B_{34,R}(\lambda)\Omega\rangle\right|^2
                 \frac{d\lambda}{\lambda[1+\log(1/\lambda)]^2}.
 \end{split}                                                        \tag{1}
$$
该强度律质量为一，在开始选择格尺度之前已定。$\|B_{ij,R}\|\le2\|f_i\|_1\|f_j\|_1$。每一个强度、每一对时刻在二点匹配的线性高斯场中都使方括号作为算符严格为零，这是 Weyl 关系。原试验测有界幺正的次序差，四个磁盘仍彼此不同。

令 $K_{ij,R}=[A_i,A_j]-\omega([A_i,A_j])1$，$A_i=\int f_i(t)X_i(t)dt$，记 $d_R=|\langle K_{12,R}\Omega,K_{34,R}\Omega\rangle|$。在所用 SQ 尺度，当时间形状有充分高的一个固定阶绝对矩且全部导数具同阶矩时，有
$$
          \mathcal A_R\ge
       \frac{c\,\min(d_R,1)^6}{[1+\log^+(1/d_R)]^2}.               \tag{2}
$$
$d_R=0$ 时右侧取零。因而在不假设二点幂律的原模型中，这一预定的有界读数已有子列有限幂下界。在 $q(r)=r^{-p}\ell(r)$、$1\le p<3/2$ 的正慢变分支，它保有 $(\log R)^{-C}$ 的下界。若只知二点对数幂指数存在，或其下极限为 $1$、$3/2$，则已有固定 Schwartz 时间形状使 $\mathcal A_R\ge R^{-o(1)}$。在 Gaussian SQ 切向上，(1) 必趋零。于是若能在此有界实验中测得与尺度无关的正份额，也能证明所求非高斯子列。[原格线性双交换子的分支估计](subpower-vacuum-commutator.md)

## 在真正两次磁插入的真空向量中展开强度

在 SQ 上 $\|X_i\Omega\|\le C$，真实单层磁化的零场分布有一致次高斯尾。因此 $|c_{ij,R}(t,s)|\le C$，一致于两实时间。两次插入的热壳估计允许将 $X_i$、$X_j$ 分别换成任意由固定多项式 $C(1+|X_i|)^a$、$C(1+|X_j|)^b$ 上盖的实或复乘法函数。所得的双插入向量范数有统一上盖，只取决于 $a,b$、包络及两枚固定时间形状的有限组半范数。这里 $a,b\le3$ 即够。

具体地，在部分能量壳上使用[原 Markov 转移的 Chebyshev 展开](smooth-pulse-transfer.md#随能量缩短重建所用的时间层)。对其中的基项 $\|F(X_i)C_l(T^n)G(X_j)\Omega\|_2$，先在 $|X_i|\le C_1\sqrt{1+l}$ 上用 $L^2$ 收缩，给 $C(1+l)^{a/2}$。余集以 $\|C_l(T^n)\|_{4\to4}\le7^l$、$\|G(X_j)\|_4\le C_b$ 及 $F$ 包络的次高斯截尾支付，$C_1$ 固定足够大。后续展系数只需固定阶的分部积分；宏观能量超过 $cR$ 的壳可直接用有限 $R$ 的点磁化算符范数的固定幂及快速下降的外频核。所需 Fourier 导数阶是有限数，而高频衰减可通过真实时间形状的任意固定阶导数获得，故可预先为所有本文用途选一个足够大的共同时间权阶。此估计也适用于两个可分离时间核的逆序。

在每对时刻作 (1) 的符号和。简写 $S_X=\sin(\lambda X_i(t))$、$C_X=\cos(\lambda X_i(t))$，另一变量 $Y$ 同理，记 $z=\lambda^2 c_{ij,R}(t,s)$。被积算符为
$$
       -[S_X,S_Y]+\sinh(z) C_Y C_X
                           +(\cosh(z)-1)S_Y S_X.                    \tag{3}
$$
$\sin(\lambda x)=\lambda x+O(\lambda^3|x|^3)$，且 $|\sin(\lambda x)|\le\lambda |x|$。上述两插入估计使首项在积分后的真空向量上与 $-\lambda^2[A_i,A_j]\Omega$ 相差至多 $C\lambda^4$。其余项无需把依赖两时间的相位当作可分离核。两个余弦都是收缩，逐时刻有 $\|(C_YC_X-1)\Omega\|\le C\lambda^2$，因为各单层四矩一致有界。$\sinh z-z=O(\lambda^6)$、$\cosh z-1=O(\lambda^4)$，且正弦是有界算符。故
$$
             \|[B_{ij,R}(\lambda)+\lambda^2 K_{ij,R}]\Omega\|
                                     \le C\lambda^4,\qquad
                    \|K_{ij,R}\Omega\|\le C.                        \tag{4}
$$
给 $\lambda\in[c_0\sqrt{\min(d_R,1)},2c_0\sqrt{\min(d_R,1)}]$，取小的固定 $c_0$。两份 (4) 的内积与 $\lambda^4\langle K_{12,R}\Omega,K_{34,R}\Omega\rangle$ 相差 $O(\lambda^6)$，故绝对值至少为 $\lambda^4 d_R/2$。平方后乘这个区间在预定律下至少 $c[1+\log^+(1/d_R)]^{-2}$ 的质量，给 (2)。实际积分覆盖整个固定的 $(0,1]$。

## Gaussian 切向与固定的非零强度

在具有[磁盘尖时迹与固定阶混合矩](sharp-time-trace.md#固定阶混合矩)的 Gaussian SQ 列，有限个实欧氏层上各盘的磁化收敛到相应 Gaussian 层的联合律。一致次高斯矩和 Gaussian 矩决定性足以识别弱收敛；同一格层的重复插入可先合并。故任意有限组有界连续的单层磁化函数，同任意固定非负整数宏观热步构成的矩也收敛。

这已足以将有界旋转换回真实幺正时间。取由上段单层函数及 $e^{-nRH}$ 构成的任意一个有限线性组合真空向量 $v_R$。它在 $x=e^{-RH}\in[0,1]$ 的正谱测度包括零次矩在内的全部多项式矩收敛到 Gaussian 模型中对应向量的测度。后者在 $x=0$ 无原子，因为 Gaussian 时间生成元是自伴算符。于是先在 $x\ge\epsilon$ 上用多项式逼近 $e^{itRH}=x^{-it}$，在整个 $[0,1]$ 保持多项式一致有界，再用小 $x$ 的谱质量撤掉 $\epsilon$。这样的逼近同时适用于原尺度和极限向量。下一枚有界单层函数对范数误差至多乘其上确界。从右至左迭代，任意固定实时间和固定强度的有序 Weyl 字均收敛。$c_{ij,R}$ 自身也收敛，只须对两枚单盘真空向量作同一谱测度逼近，或在它们的零层次高斯尾上先用有界截断。

在极限的线性 Gaussian 磁场中，Weyl 的交换相位恰为 $e^{-\alpha\beta\lambda^2c_{ij}(t,s)}$。因而四槽的每个时间与强度被积真空矩阵元趋零。固定的 $L^1$ 时间核和归一强度律允许支配收敛，得 $\mathcal A_R\to0$。反之，若某列的 $\mathcal A_R$ 有正下界，有界性还使趋于零的强度区间不能独自承受这笔质量：可选固定 $\lambda_0>0$ 及某个 $\lambda\in[\lambda_0,1]$，使相应固定强度矩阵元的模有正上极限。最后这一步先用小区间的质量趋零，再用有界函数的反向 Fatou 不等式。当前 (2) 的定量读数仍容许趋零。
