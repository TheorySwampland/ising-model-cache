# 原两副本的局部非线性转动项与单根四累积量

用[基础稿](../input/foundation.md)的同一临界最近邻零场自由态，取两个独立副本 $\sigma,\tau$，$m_R^2=\chi_R/R^3$，$X_\sigma(f)=(R^3m_R)^{-1}\sum_xf(x/R)\sigma_x$，第二副本同理。[相对流](relative-replica-current.md)的散度以 $D_R$ 表示，格场与光滑窗之间用 $R^{-3}\sum$ 配对。下面给一个支撑只达一个最近邻的有号自旋多项式；其与四只外磁窗的**连通**测量可以把原四累积量归到预先指定的一只磁窗附近。

## 条件旋转得分的有限格分解

给任一副本 $s$，记 $m_x(s)=\tanh(\beta_c\sum_{y\sim x}s_y)$，$E_x(s)=(s_x-m_x(s))/(1-m_x(s)^2)$。设 $C=\cosh(2\beta_c), S=\sinh(2\beta_c)$，$e_j(s)$ 为 $x$ 的六个邻自旋的第 $j$ 个初等对称多项式。精确展开为
$$
 E_x(s)=a s_x-b e_1(s)+H_x(s),\quad a=(1+C^6)/2,\quad b=C^5S/2,
$$
$$
 H_x(s)=\tfrac12 s_x\sum_{j=2,4,6} C^{6-j}S^j e_j(s)
              -\tfrac12\sum_{j=3,5} C^{6-j}S^j e_j(s).
$$
这是把 $s_x\cosh^2(\beta_c\sum s_y)-\sinh(2\beta_c\sum s_y)/2$ 逐项相乘。定义
$$
 A_x=\sigma_x H_x(\tau)-\tau_x H_x(\sigma),\quad
 L_x=\sigma_x E_x(\tau)-\tau_x E_x(\sigma),\quad
 \lambda_R=Rm_R^2=\chi_R/R^2.
$$
$A_x$ 的每个 Walsh 单项总度是四、六或八；单格项逐点相消。因而有精确原格恒等式
$$
 \sum_x h(x/R) A_x=\sum_x h(x/R)L_x+b\lambda_R\,D_R(h).               \tag{1}
$$
此处格点 Laplace 用六邻之和减六倍中央值，与所引向后散度的方向相同。

给定其余自旋，$E_x(s)$ 对单格函数 $u+s_xv$ 的期望为 $v$。故 $L_x$ 实现 $Q\tau=\sigma,\ Q\sigma=-\tau$ 的原格转动接触。对于固定阶光滑外磁积 $P$，$\sum h L_x$ 的混合测量等于分别以 $QX(hf)$ 替代 $P$ 中一只外磁 $X(f)$ 的期望之和，误差 $O(1/\chi_R)$。展开每只外磁的本站项后，误差的每项至少带两个因子 $(R^3m_R)^{-1}$；局部自旋和得分有界，余下磁窗删除本站项后仍有统一固定阶矩。求和花 $O(R^3)$，给所述误差。联合紧支光滑测试亦成立：固定其余变量，对碰撞的至少两个外标号用同一本站格点求和，其余标号用固定大正窗的磁矩作上界（展开条件得分后其余磁矩可逐项用零场正性及有界数目的局部自旋的奇偶展开，或先以带可和 Fourier 系数的积测试展开）。在两两分离的外窗上误差逐格为零。由原磁矩及相对流的锚测度极限，沿 $\lambda_R\to\lambda$ 的每条原磁收敛子列，(1) 左侧对所有固定磁阶有同列局部分布极限：它是转动接触加 $b\lambda\partial_iJ_i$。红外界使 $\lambda_R$ 有界。当上增长指数小于二时，$\lambda_R=O(R^{-\epsilon})$ 对某个 $\epsilon>0$，故此非线性项独自实现全磁接触。若上增长指数等于二，则已有[共同尺度的 Coulomb 磁子列](joint-shear-scale.md)及其原格应力构造。

## 预先指定一只外窗的有号测量

令 $X_i=X_\sigma(f_i),Y_i=X_\tau(f_i)$，四只非负光滑窗紧支、两两有正距。$h$ 恒为一于第一窗邻域，支撑可限制在第一窗的任一预定邻域内而避开另三窗。对任意插入 $V$ 定义
$$
 \mathcal C_R(V)=\mathbb E[VY_1X_2X_3X_4]-
     \sum_{j=2}^4\mathbb E[VY_1X_j]\,\mathbb E[X_kX_l],\quad
                        \{k,l\}=\{2,3,4\}\setminus\{j\}.
$$
这是五个变量的真实联合累积量，因两个独立零场的各自奇偶性，其余分拆皆零。写 $\kappa_{4,R}$ 为单个原副本对这四窗的四累积量。接触式在格点上**精确**给
$$
 \mathcal C_R\left(\sum_x h(x/R)L_x\right)=\kappa_{4,R},\qquad
 \mathcal C_R\left(\sum_x h(x/R)A_x\right)=
                    \kappa_{4,R}+b\lambda_R\mathcal C_R(D_R(h)).       \tag{2}
$$
事实上第一项的 $Y_1$ 被换成 $X_1$，三个减项分别取出原 Wick 配对。更一般地，对任意 $h$，右端接触部分正是原四累积量在第一窗以 $hf_1$ 替代的值；其它三根各自的反向转动均在对应减项中逐一消去。锚测度证明直接给 $|\mathcal C_R(D_R(h))|\le C_{h,f}$，不必取已收敛子列：格差放在测试上，紧集的两个独立锚磁测度分别由临界磁矩预算一致控制，旁观两磁矩同样有界。在 $\lambda_R\to0$ 的非高斯切线上，(2) 的极限在任意如此选的四只正窗均严格负，见[指定正窗的严格亏损](rooted-current-imbalance.md)。在高斯切线上四源连通接触为零。

[共同宽度四源估计](four-source-arm-bias.md)给无界二幂列上的四个固定比例小盒，其中任取各一格点都有 $-U_4\ge c m_R^4/\log R$。在四盒内部固定积分正的光滑窗，则 $-\kappa_{4,R}\ge c_f/\log R$。若上增长指数小于二，(2) 的余项为 $O_{h,f}(R^{-\epsilon})$。于是在同一无界二幂列的所有充分大尺度有
$$
             -\mathcal C_R\left(\sum_x h(x/R)A_x\right)
                         \ge c_f/(2\log R).                            \tag{3}
$$
可选 $0\le h\le1$。由求和及 $|\mathrm{supp}(h(\cdot/R))|=O_h(R^3)$，在指定第一窗邻域里已有一处 $x$ 满足 $-\mathcal C_R(A_x)\ge c_{h,f}/(R^3\log R)$。非线性算子和符号与外窗、尺度无关，选作第一窗的根可任意。该检测包含副本得分在源位置的接触；没有从 (3) 得出分离壳上的应力或单副本守恒。
