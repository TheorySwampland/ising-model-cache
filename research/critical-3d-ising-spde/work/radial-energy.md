# 原格点边幅的布朗括号与热能频带

2026-11-30，作者推导。在原格点 Langevin 提升中只保留边行的绝对值，条件磁化方差的布朗括号可以精确计算。沿物理温度积分后，一个无补偿的正括号直接由临界四阶缺口支付。实际 Langevin 轨迹上测出的有时滞边幅平方也给出这一判据。每一种有符号的边幅平方和都有一部分在固定的正频带中；趋零频带能够容纳的额外方差由真实自旋键能量控制。

## 从布朗观测走到平衡态边幅

在有限自由图取普通的铁磁 Ising，全部耦合先取 $b>0$、零磁场。记 $Y=\sum_i a_i\sigma_i$，$a_i\ge0$，$B_e=\sigma_x\sigma_y$ 对 $e=xy$，$m=EY^2$、$d=3m^2-EY^4$。系数在更换温度时固定。用[局域 Langevin 提升](lattice-langevin.md)的记号，给定自旋时边行 $z_e=\sqrt b(\sigma_x+\sigma_y)+\xi_e$，站点行 $z_i=s\sigma_i+\xi_i$，各噪声独立标准高斯，$s>1$ 固定。

另抽独立布朗运动，给每条边观测 $O_e(u)=W_e(u)+u\sqrt b(\sigma_x+\sigma_y)$，只报告 $r_e(u)=|O_e(u)|$，$0\le u\le1$。在纯布朗参考律下，给定全部绝对值历史，终端符号仍为独立公平符号。这由各坐标单独翻转整条路径的对称性得到。对终端高斯似然平均后，当前原自旋后验仍是零场 Ising，各边耦合为

$$
 K_e(u)=b(1-u)+\tfrac12\log\cosh(2\sqrt b\,r_e(u))\ge0.                 \tag{1}
$$

确实，给定 $B_e=-1$ 时该边的径向似然为一，给定 $B_e=1$ 时为 $e^{-2bu}\cosh(2\sqrt b\,r_e)$。$u=1$ 得到实际平衡边幅 $|z_e|$ 的联合律。任意站点行绝对值给定自旋的分布恒为 $|N(s,1)|$，而且与其他行条件独立，故添加这些站点幅度不改变后验。

写 $M_u=\langle Y^2\rangle_{K(u)}$，$c_e(K)=\operatorname{Cov}_{K}(Y^2,B_e)\ge0$，$V_b(u)=\operatorname{Var}M_u$。条件方差 $M_u$ 是观测过滤中的连续鞅。各 $r_e$ 的二次变差为 $du$，不同边交叉变差为零；零点反射局部时不进入括号，且 $\partial_{r_e}M=0$ 在 $r_e=0$ 成立。于是

$$
 V_b'(u)=E\sum_e b\tanh^2(2\sqrt b\,r_e(u))c_e(K(u))^2,\qquad
 E[-\kappa_4(Y\mid r_{[0,u]})]=d+3V_b(u).                              \tag{2}
$$

后式对有界观测停时也成立，右侧用相应的 $\operatorname{Var}M$。在固定图上，$r_e(u)/\sqrt u$ 随 $u\downarrow0$ 趋于标准高斯的绝对值，各 $K_e(u)\to b$，有限和及高斯矩支配给

$$
 V_b'(0)=0,\qquad V_b''(0+)=4b^2\sum_e c_e(b)^2 .                     \tag{3}
$$

终点导数则有实际动力学的解释。写 $A_b=-\Delta+\nabla U_b\cdot\nabla$ 为全体有符号行的原 Langevin 正生成元，$P_v^b=e^{-vA_b}$，$F_b(z)=\langle Y^2\rangle_{K(|z_{\rm edge}|)}-m$。因为其边行梯度为 $\sqrt b\tanh(2\sqrt b\,z_e)c_e(K)$，有

$$
 V_b'(1-)=\langle F_b,A_bF_b\rangle
      =-\left.\frac{d}{dv}\operatorname{Cov}_b(F_b(z_0),F_b(z_v))
          \right|_{v=0+}.                                               \tag{4}
$$

式 (1) 的 $u$ 是对同一份物理自旋逐渐提高精度的观测时钟，式 (4) 的 $v$ 是原平稳格点扩散的时间。两者在终点给同一能量，无需将真实边幅路径假设成自主 Markov 过程。

整个补偿 $V=V_b(1)$ 还约束实际轨迹的慢部分。在平稳全行空间写 $C=a\cdot z_{\rm site}/s$，$H=C^2-EC^2$，$e_H=\langle H,A_bH\rangle=4\|a\|_2^2 EC^2/s^2$。站点行高斯噪声独立于自旋与边幅，故 $E(H\mid |z_{\rm edge}|)=F_b$，$\langle F_b,H\rangle=V$。由可逆性与 $\|(I-P_v^b)H\|^2\le v e_H$ 得

$$
 \operatorname{Cov}_b(F_b(z_0),F_b(z_{2v}))
     \ \ge\ \frac{(V-\sqrt{v e_HV})_+^2}{\|H\|_2^2}.                   \tag{4a}
$$

这是因为 $\langle P_v^b F_b,H\rangle\ge V-\sqrt{v e_HV}$，而 $\|P_v^bF_b\|^2$ 就是左侧。在临界方差归一化下 $e_H=O_s(\chi_R^{-1})$，$\|H\|_2$ 一致有界。若 (2) 的条件负四阶量有正下界，而原 $D_R$ 趋零，边幅条件磁化方差在真实 Langevin 时差 $c\chi_R$ 上仍须保留固定正协方差。反过来，在任一 $v_R=o(\chi_R)$ 上测得该协方差趋零便迫使 $V\to0$，此时条件四阶下界直接传给原物理量。这里每端的读数均由对应时刻的边幅及其零场铁磁条件律确定。

## 单一物理键的曲率支付正括号

固定其它全部铁磁键，只改一条边 $e$ 的 $K\ge0$。写 $p(K)=P_K(B_e=+1)$，$p_0=p(0)\ge1/2$。固定 $B_e$ 后其余自旋的条件律与该边耦合无关，故 $m$ 与 $EY^4$ 均对 $p$ 仿射。令 $\Delta=E(Y^2\mid B_e=1)-E(Y^2\mid B_e=-1)$，则

$$
 \frac{d^2d}{dp^2}=6\Delta^2,\qquad
 c_e(K)=2p(1-p)\Delta,\qquad \frac{dp}{dK}=2p(1-p).
$$

铁磁零场的负四点 Ursell 函数随每一键耦合增加，非负源求和后给 $(dd/dp)(p_0)\ge0$。该单调性采用 Camia、Jiang 和 Newman 的定理及其证明勘误。由
$\frac{p-p_0}{p(1-p)}=(1-e^{-2K})[1+p_0(e^{2K}-1)]\ge\sinh(2K)$ 得

$$
 \partial_{K_e}d\ \ge\ 3\sinh(2K_e)\,c_e(K)^2.                         \tag{5}
$$

在 $K=0$ 处用连续性。这还逐环境控制 (2) 的瞬时密度。$b\tanh^2(2\sqrt b\,r_e)\le b(1-e^{-4K_e})$，所以该边的密度至多 $(2b/3)e^{-2K_e}\partial_{K_e}d$。[Ursell 耦合单调性](https://arxiv.org/abs/2207.12247) · [证明勘误](https://arxiv.org/abs/2611.09151)

四枚空间分开的非负探针也有同号式。记 $d_{1234}=-\kappa(Y_1,Y_2,Y_3,Y_4)$，$c_e^{ij}=\operatorname{Cov}(Y_iY_j,B_e)\ge0$。各 $m_{ij}=E(Y_iY_j)$ 对 $p$ 仿射，故 $d_{1234}$ 的二阶 $p$ 导数等于三个配对的 $2\sum_{ij|kl} m'_{ij}m'_{kl}$。在删除端仍用相同的 Ursell 单调性，得

$$
 \partial_{K_e}d_{1234}\ge \sinh(2K_e)
          \sum_{ij|kl}c_e^{ij}c_e^{kl}.                                  \tag{5a}
$$

对每个配对，右边两个因子正是 (2) 中用 $Y_iY_j$、$Y_kY_l$ 作读数时同一条边、同一份观测历史的交叉括号因子。因此可指定四个远区的原物理磁根，并在一条真实格键上同时测两个热响应。

在齐次普通温度上按所有边求和，再积分，给出无减项的原四阶下界

$$
 d(\beta_c)\ \ge\ d(b_0)+
  3\int_{b_0}^{\beta_c}\sinh(2b)\sum_e c_e(b)^2\,db
  =d(b_0)+\frac34\int_{b_0}^{\beta_c}
                \frac{\sinh(2b)}{b^2} V_b''(0+)\,db,\quad b_0>0.        \tag{6}
$$

另一项原自旋试验允许真正停在零耦合和有限正耦合处。在当前 $\mu_K$ 下，以独立单位布朗噪声直接观察单个键积 $B_e$，给出 $O(v)=W(v)+vB_e$，在 $K+O$ 首次到 $K_-\in[0,K)$ 或 $K_+>K$ 时停止。后验正是对应的两种铁磁耦合，终端值已包含整段路径对自旋的信息。若 $p_-=p(K_-),p_+=p(K_+)$，本次真实条件磁化方差鞅的期望括号为

$$
 \Gamma=(p-p_-)(p_+-p)\Delta^2.
$$

这是二值终端鞅的方差公式。由上面的二阶导数，$d(K)-d(K_-)\ge3\Delta^2(p-p_-)(p+p_--2p_0)$。特别地，取对称阈值 $K_\pm=K\pm h$，$0<h\le K$，由 $p(K)$ 在 $K\ge0$ 的凹性得 $3\Gamma\le d(K)-d(K_-)$，包括 $K_-=0,K_+=2K$。可依已见历史选择下一条边及 $h$，在首次上退出时结束全试验。此前每次都确实下退出，故将最后一次的下退出值用于预算后可沿实际访问的前缀求和。对任一预定有限步数截断，物理方差鞅在整段试验满足

$$
          3\,E\!\left([M]_{\rm stop}\right)=3E\sum_{\rm visited}\Gamma\le d_{\rm initial}.
                                                                            \tag{7}
$$

这里 $[M]$ 是随机二次变差，$\Gamma$ 是下一步尚未揭示时的条件期望括号。式 (7) 也说明单次试验的限制。对称阈值的上退出概率为 $(p-p_-)/(p_+-p_-)\ge1/2$，故访问次数的期望至多二；这本身不足以累计大量微小键响应。式 (6) 可在不同普通温度独立测量，其求和没有这一停时限制。

## 真正 Langevin 时滞下的面积

在温度 $b$ 的上述平稳全行扩散取 $C=a\cdot z_{\rm site}/s$，$H=C^2-EC^2$，$Z_e=z_e^2-Ez_e^2$，$L_e(v)=\langle H,P_v^b Z_e\rangle$。独立条件高斯给

$$
 L_e(0)=2b\,c_e(b),\qquad
 \|(L_e(v)-L_e(0))_e\|_{\ell^2}
       \le C_s v\,\|a\|_2\sqrt{\operatorname{Var}_{\beta_c}Y+
                                      \|a\|_2^2/s^2}.                    \tag{8}
$$

事实上任取 $\sum g_e^2=1$，$Z_g=\sum g_eZ_e$ 的原 Dirichlet 能量为 $4\sum g_e^2 E z_e^2\le4(1+4\beta_c)$，而 $H$ 的能量为 $4\|a\|_2^2 EC^2/s^2$。真实可逆半群的 $1-e^{-v\lambda}\le v\lambda$ 给 (8)，且 $\langle H,A_bZ_g\rangle=0$ 因两者的非零梯度位于不同行。

取[题面的临界无限态分母](../input/problem.md)，$\|a\|_2^2\le C_\varphi/\chi_R$，有限自由盒的临界方差至多一。对任意温段 $I_R\subset[b_0,\beta_c]$、时滞 $v_R$ 和预定边集 $E_R$，(6)–(8) 与 $L^2(db;\ell^2)$ 三角不等式给

$$
 \left(\int_{I_R}\sum_{e\in E_R}|L_e(v_R)|^2db\right)^{1/2}
 \le C_{b_0}\sqrt{D_R}+
       C_{\varphi,s}\,v_R\sqrt{|I_R|/\chi_R}.                           \tag{9}
$$

原始四点缺口随自由盒耗尽单调增加，故有限盒中即可使用右侧无限态的 $D_R$。可令 $v_R\to\infty$ 且 $v_R\sqrt{|I_R|/\chi_R}\to0$。此时只要实际边幅平方与站点磁化平方的这项时滞面积保持正下界，即得非高斯子列。与[四次 Hermite 热响应](thermal-window.md)相比，(9) 中不同边及温度的信号在平方后相加。

面积本身已有一个由方差支付的下界。在含 $N_E$ 条边的给定自由盒内，选温段 $I=[b_1,b_2]\subset[b_0,\beta_c]$ 使 $m(b_2)-m(b_1)=\delta>0$，取全边集。由 $\partial_bm=\sum_e c_e(b)$ 和 Cauchy，$\left(\int_I\sum_e |L_e(0)|^2 db\right)^{1/2}\ge 2b_0\delta/\sqrt{N_E|I|}$。在 $v\le c_{b_0,\varphi,s}\delta\sqrt{\chi_R}/(\sqrt{N_E}|I|)$ 内，其一半仍由真实时滞读数保留。这一下界随盒大小及实际温段宽度变化。

## 边幅平方和的快慢频带

对任意有符号权重 $g$，记 $E_g=\sum_e g_e B_e$、$Z_g=\sum_e g_e Z_e$。固定 $s>1$、$0<b_0\le b\le\beta_c$。存在只依赖这几个固定参数的 $0<\lambda_-<\lambda_+<\infty$ 及 $c>0$，对每一盒及所有 $g$ 均有

$$
 \|\mathbf1_{[\lambda_-,\lambda_+]}(A_b)Z_g\|_2^2\ge c\|g\|_2^2,\qquad
 \|\mathbf1_{[0,\lambda]}(A_b)Z_g\|_2
       \le 2b\sqrt{\operatorname{Var}_\mu E_g}+C\sqrt\lambda\,\|g\|_2 .
                                                                            \tag{10}
$$

为证第一式，记 $D_g$ 为只在边行取 $g_e$ 的对角矩阵，$\partial_eU_b=z_e-\sqrt b (m_x(z)+m_y(z))$，$m_x(z)=\tanh((Q^{\mathsf T}z)_x)$。于是 $A_b Z_g=2\sum_e g_e(z_e\partial_eU_b-1)$。给定真实自旋及所有**有符号**边行，$m_x(z)$ 的剩余随机性来自相互独立的站点行，因此

$$
 E\operatorname{Var}(A_bZ_g\mid\sigma,z_{\rm edge})
 =4b\sum_x E\!\left[
      \left(\sum_{e\ni x}g_e z_e\right)^2
              \operatorname{Var}(m_x\mid\sigma,z_{\rm edge})\right]
 \ge c_{s,b_0}\|g\|_2^2 .                                               \tag{11}
$$

下界可逐星形证明。将与 $x$ 相接的至多六条边幅全部限制在 $[1,2]$。给定自旋，这一事件的概率有统一正下界，因各边是独立、有界均值的高斯。此时站点高斯的均值为 $\pm s$，其余边在 $\tanh$ 中产生的偏移有统一界，故条件 $\operatorname{Var}(m_x)$ 有正下界。再给定这些边幅及原自旋，边符号仍独立，每个符号的方差至少 $\operatorname{sech}^2(4\sqrt{\beta_c})$。因此星形线性和的条件二阶矩至少为 $c\sum_{e\ni x}g_e^2$，任意符号的权都适用。

对 $Z_g$ 的原谱测度 $\nu_g$，(11) 给 $\int\lambda^2d\nu_g\ge c\|g\|_2^2$。由 (8) 的原能量有 $\int\lambda d\nu_g\le C\|g\|_2^2$。又 $\nabla A_bZ_g=2D_g\nabla U_b+2U_b''D_gz$，$U_b''$ 的算子范数由 $\|Q\|^2\le s^2+12\beta_c$ 控制，边行上 $E|\partial_eU_b|^2$、$Ez_e^2$ 一致有界。故 $\int\lambda^3d\nu_g\le C_s\|g\|_2^2$。在二阶谱矩中扣去 $\lambda<\lambda_-$ 的 $C\lambda_-\|g\|_2^2$ 及 $\lambda>\lambda_+$ 的 $C_s\|g\|_2^2/\lambda_+$，剩余即给第一式。

第二式用给定自旋的独立高斯有 $E(Z_g\mid\sigma)=2b(E_g-EE_g)$，$E\operatorname{Var}(Z_g\mid\sigma)\le C\|g\|_2^2$。对慢带内的单位测试 $f(z)$，给定自旋的高斯 Poincaré 给 $E\operatorname{Var}(f\mid\sigma)\le\langle f,A_bf\rangle\le\lambda$。分解 $\langle f,Z_g\rangle$ 并取上确界即得 (10)。反向地，全方差公式与一阶谱矩给

$$
 \|\mathbf1_{[0,\lambda]}(A_b)Z_g\|_2^2
 \ge 4b^2\operatorname{Var}_\mu E_g-C\|g\|_2^2/\lambda .
$$

若某组权的真实热能方差远大于 $\|g\|_2^2$，可在任何满足 $\|g\|_2^2/(\lambda_R\operatorname{Var}E_g)\to0$ 的趋零频带保留主项。独立站点噪声仍强制 (10) 的固定正频带。对原题，原自旋布朗观测中条件磁化方差的正括号受 (6)–(7) 控制，其在真实格点 Langevin 的对应读数满足 (8)–(11)。仍缺 (9) 左侧在误差趋零的温段与时滞上具有尺度一致的正下界。
