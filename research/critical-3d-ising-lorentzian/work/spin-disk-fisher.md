# 只读时间零原自旋盘的磁脉冲 Fisher 信息

令 $q(R)=R^{-p}\ell(R)$、$1<p<3/2$，取二点切向为 $A|x|^{-p}$ 的正则分支。大小 $M$ 的菱形内有一组在严格过去实施的真实磁旋转。仅观测时间零一枚半径 $MR$ 的**原自旋盘构型**，其中至少 $c M^2\log\log M$ 个独立的微小磁参数方向，在零振幅处的经典 Fisher 信息特征值有正常数下界。该信息下界只用两点；在 Gaussian 反设下，任意固定精度的宏观时间零磁盘读数合计至多保留 $C M^2$ 的 Fisher 迹。因此，真实盘中至少 $c M^2\log\log M$ 的响应须隐藏在这批宏观读数以外。先固定 $M$ 和一切探测与精度，再令真实 $R$ 趋于无穷。

## 原自旋读数的精确切向

用[近光锥的过去脉冲](null-mass-memory.md#过去和未来的共振磁脉冲)，取 $\delta=(p-1)/2$、$b=1-\delta$。在真实 $\mathcal H_R=L^2(\mu_\Pi)$ 内，$K_R$ 是关于原切面构型的逐点复共轭，$K_R\Omega_R=\Omega_R=1$，真实时间反射由 $K_R e^{itD_R}K_R=e^{-itD_R}$ 给出。给各过去模板独立的实幅 $\lambda_i$；在 $\lambda=0$ 真实归一波函数对第 $i$ 个振幅的导数为 $i u_{i,R}^-$，其中 $u_{i,R}^-$ 是各时层 $e^{itD_R}X_{h_t,R}\Omega_R$ 的实权和。所有控制在原点都是单位算符，故这一步不涉及四点。

任意实切面子 $\sigma$ 代数 $\mathcal D$ 的条件期望投影记为 $P_\mathcal D$。在 $\mathcal D$ 中观测原构型，在 $\lambda=0$ 的经典 Fisher 矩阵严格为
$$
 \mathcal I_{\mathcal D,ij}
      =4\langle P_\mathcal D s_{i,R},P_\mathcal D s_{j,R}\rangle,
 \qquad
 s_{i,R}=\Re_{K_R}(i u_{i,R}^-)
            =\tfrac i2(u_{i,R}^--u_{i,R}^+).                         \tag{1}
$$
这里 $u_{i,R}^+=K_Ru_{i,R}^-$ 正是镜像未来的实磁模板。具体地，完整构型密度相对于 $\mu_\Pi$ 为 $|\psi_\lambda|^2$，其在零处的导数为 $2s_{i,R}$；读子代数时，对此密度作条件期望便给相应 score。平方根密度的二次均方导数也成立，因为 $|1+\epsilon v|=1+\epsilon\Re v+o_{L^2}(\epsilon)$ 对任意 $L^2$ 切向 $v$ 由逐点导数和支配收敛得到。原点每一次有限盘磁旋转都可强求导。

在每个 $M$ 对有限真时序采样后，(1) 中的全部 Gram 由锐层正转移给出的二点能谱收敛识别。此处只需对单磁向量做能量谱紧性及 $e^{itE}$ 的有界逼近。[真实尖层与正转移](local-lorentz-phase-space.md#真幺正制备读出和能量) 在 Riesz 切向中，同一标号的 $\|s_i\|^2$ 极限随 $L\to\infty$ 正比于
$$
  \int |\widehat a(k)|^2(2|k|)^{-b}\,d^2k\,
                   \int_0^\infty z^{-b}(\Im\widehat h(z))^2\,dz>0 .
$$
母函数 $h\ge0$ 支于 $(1,2)$，$\Im\widehat h(z)=z\int th(t)\,dt+O(z^3)$。所有非对角项由[尺度和空间的可和 Gram 界](null-mass-memory.md#对数个质量层的正交计量)支付。取稀疏度充分大、采样误差充分小，完整真实平面的 $\mathcal I_{\Pi}$ 在极限中有 $cI\le\mathcal I_\Pi\le CI$。用全部 $N\asymp M^2\log M$ 个标号亦成立。

## 真实二维盘的半径

要把读数压至 $D=[-MR,MR]^2\cap\Pi$，只保留 $L_0\le L\le(\log M)^\alpha$ 的几何级数，其中 $0<\alpha<1/(2+\delta)$。中心仍有 $cM^2$ 个，位于半径 $M/8$ 的宏观盘。以下逐标号在 $L^2$ 中以常数精度 $\eta>0$ 逼近 $s_{i,R}$，使 $\|(I-P_D)s_{i,R}\|$ 的上极限小于 $C\eta$。$\eta$ 可先任取小常数。

先在正能上以实光滑截止 $\chi(E)$ 截至 $E_*$，在 $E\le E_*/2$ 等于一。由[统一质量集中](null-mass-memory.md#过去和未来的共振磁脉冲)及每个 $L$ 的有限采样范数近似，可取 $E_*$ 只依 $\eta,p,a,h$，使截尾在单磁 Hilbert 范数中的误差小于 $\eta$。对每一锐时磁源，用 $w=e^{-E}\in[0,1]$ 上的 Bernstein 多项式逼近 $\chi(E)\sin(tE)$，在 $w=0$ 令其为零。化成单项式后系数绝对和至多 $3^n\|\chi\|_\infty$，来自 $\sum_j\binom nj 2^{n-j}=3^n$；一致误差至多 $C_{E_*}(1+|t|)/\sqrt n$，由二项抽样的方差和 Lipschitz 界即得。各锐时形状 $\cos(t\sqrt{-\Delta})a$ 的单磁范数因空间余弦乘子有统一上盖，所有切片系数的绝对和至多 $C L^{\delta/2}$。故
$$
                  n_L=\lceil C_\eta(1+L)^{2+\delta}\rceil
$$
已使第二项误差小于 $\eta$。多项式常数系数为零。总共得到一个投影到真实整层的**线性欧氏磁源** $h_{F_{i,R}}=E[F_{i,R}\mid\sigma_\Pi]$，都在严格正整数宏观时刻 $j\le n_L$；归一的空间形状与原脉冲相同。以格时 $\lfloor jR\rfloor$ 实现，固定 $M$ 后的二点极限保持上述误差。

每个空间形状支撑在半径 $r_a+2L$，且由面积和波动算子的 $L^2$ 收缩，$\|\cos(t\sqrt{-\Delta})a\|_{L^1}\le C(1+|t|)$。于是其全部真实格点系数的绝对和，在 $R\to\infty$ 时至多 $(C+o(1))q(R)^{-1/2}3^{n_L} L^{1+\delta/2}$。对这枚欧氏源和其时间反射，真实马尔可夫性质以及[条件协方差的原删盘上界](local-magnetic-shear.md#只看有限盘造成的条件协方差)给出
$$
 \|(I-P_D)h_{F_{i,R}}\|^2
  =E\,\operatorname{cov}(F_{i,R},\theta F_{i,R}\mid\sigma_D)
  \le C\,\frac{q(\lfloor cMR\rfloor)}{q(R)}\,
                          9^{n_L}L^{2+\delta}(1+o_R(1)).            \tag{2}
$$
所有磁盘到 $D$ 的侧边至少隔开 $cMR$，$c>0$ 固定，故 (2) 不依赖其法向源高度。正则变化在固定 $M$ 的原格极限给前因子 $(cM)^{-p}$。$n_{L_{\max}}=o(\log M)$，所以 (2) 对所有标号一致趋零。这给每枚 $s_{i,R}$ 所需的有限盘近似；它从真实条件自旋估计得来，无须假设 $\log T$ 的算符范数传播界。

保留标号数 $N\asymp M^2\log\log M$。由 (1)，损失矩阵 $\mathcal I_\Pi-\mathcal I_D$ 半正，且迹在真实极限中至多 $C\eta^2N$。完整平面矩阵已有统一的正下界与上界，因此盘矩阵至少有 $(1-C'\eta^2)N$ 个特征值 $\ge c/2$。这是一枚真正的微观构型盘上可直接定义的局部谱计量。

## Gaussian 候选所需的条件响应

另假设磁场切向为 Gaussian。在零层原盘 $D$ 内先选任意固定有限个宏观磁盘读数及其有限精度分箱，记为 $Y_R$；形状和精度可任依 $M$。令 $P_{Y_R}$ 是该读数的真实条件投影。归一误差不随所给宏观读数个数增长的界为
$$
   \limsup_R \operatorname{Tr}\mathcal I_{Y_R}\le C M^2,\qquad
   \liminf_R\operatorname{Tr}(\mathcal I_D-\mathcal I_{Y_R})
                                 \ge c M^2\log\log M .              \tag{3}
$$
分箱取 Gaussian 边界概率为零，正概率的每个格可直接由 Gram 极限识别；对极限为零的格，先将 $s_{i,R}$ 以任意精度作上述有限欧氏线性源逼近。该固定近似的真实四矩由条件 Jensen 和 Ising 磁化矩界一致控制，故零概率格的 $L^2$ 贡献可先去掉。再让逼近误差趋零。于是有限分箱真实投影的极限就是 Gaussian 对应投影。对于单粒子实向量 $s_i$，全部时间零磁化的有界函数在一粒子扇区中至多占用每横动量一个质量方向，即使允许使用整个宏观平面。对 $u^\pm$ 分别使用[纤维 Bessel 估计](null-mass-memory.md#少数磁层所漏的质量方向)给 $\sum_i\|P_{\rm plane}s_i\|^2\le C M^2$，推出 (3)。

此处全原盘的 Fisher 迹大于面积已经由二点强制，单独给其取面积上界会连真实的反常二点也一起排除。检验 Gaussian 分支要上盖的是 (3) 中**给定宏观磁读数以后**的局部 Fisher 损失，或者证明某批固定宏观观测已能取回大于面积的这份原盘响应。单个微小振幅试验本身也不给有限振幅时的大码字集合以统一误差保证；[严格过去到未来的有限振幅试验](null-mass-memory.md)另有此项控制。
