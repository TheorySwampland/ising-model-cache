# 严格证明能从洛伦兹次序得到什么

以下给出有限圆柱的算符恒等式及其条件推论。单元如今已将固定平滑实时间脉冲接回原场，并得到随尺度变化的四盘下界。证明非高斯子列所需的尺度无关信号仍待建立。[当前状态](../output/status.md)

## 精确消去高斯真空项

对线性自旋探针 $\Phi_i$，令 $K_{ij}=i[\Phi_i,\Phi_j]$，记 $\omega(X)=\langle\Omega,X\Omega\rangle$。一个离散观测量是

$$
D_{14,23}=\omega(K_{14}K_{23})-\omega(K_{14})\omega(K_{23}).
$$

展开两个交换子，交叉的 Wick 配对在不同次序之间逐项相消，剩下的 Wick 项恰是两个交换子均值之积。因此对于高斯线性场 $D_{14,23}=0$，可直接检验四个分离波包。连续 CFT 的反演公式在相应因果构形中读取交换子乘积，另带约定的运动学因子。完整双不连续度仍可收到交叉通道恒等算符的贡献。格点上直接构造算符次序，无需先给有限矩阵的关联函数定义共形交比绕行。[Caron-Huot](https://arxiv.org/abs/1703.00278) · [Simmons-Duffin、Stanford、Witten](https://arxiv.org/abs/1711.03816)

## 从一次跃迁给四点量下界

取两个实的宏观波包 $A_R,B_R$，在[原场归一化](../input/problem.md)下写 $K_R=i[A_R,B_R]$，$\widetilde K_R=K_R-\omega(K_R)\mathbf 1$。给定 $I=[a,b]\subset(0,\infty)$，令 $P_I=\mathbf 1_I(RH_L)$。对 $P_I$ 值域中的任一单位向量 $\chi_R$ 有

$$
|\langle\chi_R,K_R\Omega\rangle|^2
\ \leq\ \|P_I K_R\Omega\|^2
\ \leq\ \|\widetilde K_R\Omega\|^2
=\omega(K_R^2)-\omega(K_R)^2 .
$$

第一步是 Cauchy–Schwarz，第二步用到 $P_I\Omega=0$。两个奇自旋的交换子保持自旋翻转宇称，从真空只能到达偶扇区。试探态可取 $P_I(Y_R-\omega(Y_R))\Omega$ 归一化后的向量，其中 $Y_R$ 是抹平键能或支撑分离的双自旋。要证明的是归一化后的跃迁振幅在无界尺度上有正下界。键能谱延伸到零只说明那里存在态，没有确定自旋交换子能以多大权重到达它。[已有偶通道谱结果](../../critical-3d-ising-non-gaussian-tangent/work/bond-spectral-gap.md)

这个不等式允许把试探态和能带都留在格点上。若下界得证，向标度子列传递时，只需右端那组固定波包的二点和四点泛函收敛到同一重建场的值，无须证明 $\chi_R$ 或锐谱投影本身收敛。右端是分别抹平各次插入后的对角范数。一般四个互异波包的 $D_{14,23}$ 是非对角内积，单个态对它的贡献可被其他态抵消。若采用时空能量截断，还须控制两次插入之间的中间态；投影 $P_I$ 只限制交换子作用完毕后的能量。

## 能看到哪种物理机制

取同一个实切片探针 $M$ 在时间 $t/2$、$-t/2$ 的插入。设 $\lvert e\rangle$ 为一个偶激发，$E_\Omega=0$。插入完整的奇扇区能量本征基，得到

$$
\langle e|i[M(t/2),M(-t/2)]|\Omega\rangle
=2\sum_{m\ {\rm odd}} \langle e|M|m\rangle
   \langle m|M|\Omega\rangle\,
   \sin[(E_m-E_e/2)t].
$$

这使两种次序相消的条件很具体。关于 $E_e/2$ 对称的中间态权重给零；有定量的不对称性才可能留下振幅。求和中的矩阵元乘积有符号。谱正性保证的是求和之后的模平方，不能逐项取绝对值来证明下界。

在预期的幺正 CFT 中，交叉通道、扭度为 $\tau$ 的共形块在双不连续度中带有 $2\sin^2[\pi(\tau-2\Delta_\sigma)/2]$。广义自由场里 $\tau=2\Delta_\sigma+2n$ 的整个算符族消失。Ising 能量算符的数值量 $\Delta_\epsilon-2\Delta_\sigma\simeq0.3763$ 指向一个可能留下信号的偶通道。这个选择规则负责选探针，格点上实际可用的是前面的精确算符恒等式。[反演公式](https://arxiv.org/abs/1703.00278) · [Ising 谱的数值基准](https://doi.org/10.1007/JHEP03(2025)136)

## 与欧氏路线比较

* 欧氏 Binder 量本已有 Lebowitz 符号，随机电流还给出正概率表示。洛伦兹路线的额外收益是把一类高斯贡献精确消去，并能让一个低能偶态单独给对角范数作证。旧路线需要控制宏观电流接通，或临界响应中的联合抵消。[随机电流推导](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md) · [OPE 响应传递](../../critical-3d-ising-ope-scale/work/tilt-binder-transfer.md)
* 代价是实时间演化的相位和多种算符次序。欧氏热核的衰减、FK 权重和相关不等式不能直接给上述有符号振幅下界。幺正性、谱条件与因果性都与高斯场相容；下界必须用到原临界 Ising 的动力学。
* 这个判据充分但未必必要。例如单个横场自旋 $H=-hX$ 的基态里，$Z$ 的四阶累积量为 $-2$，而 $i[Z(t),Z]=2\sin(2ht)X$ 作用于基态只有真空分量。一次探针读零只淘汰该探针或该能带。
