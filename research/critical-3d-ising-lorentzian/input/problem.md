# 三维临界 Ising 磁化场的洛伦兹判据

在 $\mathbb Z^3$ 上取最近邻、单位耦合、零场铁磁 Ising 模型，逆温为精确的 $\beta_c$，取无限体积自由态 $\mu_c$。目标是用洛伦兹关联函数证明，方差归一化的原磁化场至少有一个非高斯标度子列。

## 原场与时间方向

取固定非零非负 $\varphi\in C_c^\infty(\mathbb R^3)$，在格点单位中定义

$$
M_R(\varphi)=\sum_{z\in\mathbb Z^3}\varphi(z/R)\sigma_z,\qquad
b_R=\mu_c[M_R(\varphi)^2]^{-1/2},\qquad
\Psi_R(g)=b_R M_R(g).
$$

沿第三轴作时间转移。横截面先用边长 $L$ 的二维周期方格，时间方向无限。正定对称转移矩阵 $T_L$ 的最大本征值为 $\lambda_0$，对应单位向量为 $\Omega_L$。取时间格距为一，

$$
H_L=-\log(T_L/\lambda_0),\qquad
Z_x(t)=e^{itH_L} Z_x e^{-itH_L}.
$$

$Z_x$ 是时间切片上的自旋乘法算符。整数 $t$ 给出离散实时间读数；同一个自伴生成元也规定了格点时间之间的插值。[原 Ising 转移矩阵及源矩阵元，P1、P5–P6](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/thermal-matrix-response.md#native-parity-transfer-and-the-missing-thermal-matrix-element)

宏观线性探针的一种选择是

$$
A_{L,R}(f)=b_R\,R\sum_x\int_{\mathbb R}ds\,f(s,x/R)Z_x(Rs).
$$

这里 $s$ 是宏观时间，$R\,ds$ 对应格点时间单位，所有外部自旋源共用同一个 $b_R$。可取实光滑时空波包，使两次插入的中心类时分离，支撑避开接触与光锥。类时构形按候选连续时空选择，格点局域性与极限因果性须在实际使用处论证。仅作整数时间采样时，要处理频率混叠；直接用 $H_L$ 的谱可区分相差 $2\pi$ 的格点能量。

## 何种结论足以回答问题

* 一条充分路线是在固定宏观波包上，得到连通交换子乘积或真空正交交换子范数的统一非零信号，取 $R_j\to\infty$ 后能识别为同一原磁化场子列的抹平 Wightman 泛函。只需一个高斯场必为零的泛函。另一种写法是反设该欧氏子列高斯，只证明对选定泛函这会迫使格点读数趋零。
* 优先在固定 $R$ 下作空间热力学极限，随后取 $R_j\to\infty$；联合令 $L/R\to\infty$ 时需有相应的外盒误差控制。波包形状、类时距离比、以 $1/R$ 为单位的能带先固定。光锥或 Regge 参数的进一步极限另行控制。
* 可调用原场的欧氏紧性及沿收敛子列的混合矩收敛。这里跳过的是先为欧氏 Binder 缺口找下界的步骤。把实时间证据认作原场的证据，仍须控制所用有序乘积的极限；仅有虚时间矩收敛并未给出这个推论。完整共形谱、固定幂指数、全序列唯一性及完整反演公式均不作为输入。[原场紧性与矩收敛](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md) · [Osterwalder–Schrader 重建定理](https://doi.org/10.1007/BF01608978)

数值用于辨别机制，与精确临界命题分别标识。沿用先决定能区分成败的估计、再比较尺度和外盒的研究原则。[缓存仓的研究原则](../../../sidecar/history/20261123-non-gaussian-principle.md)
