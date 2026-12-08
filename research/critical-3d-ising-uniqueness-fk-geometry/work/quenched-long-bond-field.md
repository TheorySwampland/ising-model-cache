# 真实随机长键的淬火磁化极限

取原三维临界自由态，令 $w_x=b_R\psi(x/R)$，$Y_R=\sum_x w_x\sigma_x$ 的方差为一，$a_R=\sum_x w_x\asymp(R^3/\chi_R)^{1/2}\to\infty$。为每一条新长键独立抽取两个端点，各端点取 $x$ 的概率为 $w_x/a_R$。固定 $\alpha=\tanh J\in(0,1]$，每条长键的自旋权重取 $1+\alpha\sigma_x\sigma_y$；$\alpha=1$ 表示强制两端相等。独立长键条数取均值 $t a_R^2/(2\alpha)$ 的 Poisson 分布。给定全部端点构成的环境 $\xi$ 后，在原临界 Gibbs 律上乘这些因子并除以其真实归一 $Z_\xi$。允许重复边及自环；自环因子是常数。记条件期望为 $\langle\cdot\rangle_\xi$。每个半径只有有限多个改动。

沿任一原场收敛子列，记极限为 $X$，$Y=X(\psi)$，$g$ 为单窗 Lee–Yang 分解 $\log \mathbb E e^{sY}=gs^2/2+\sum_j\log(1+\gamma_j s^2)$ 的二次系数。对 $0\le t<1/g$（$g=0$ 时取 $1/g=\infty$），有
$$
 Z_\xi \longrightarrow \mathbb E e^{tY^2/2}
          \qquad\text{于环境 }L^1.                                             \tag{1}
$$
淬火磁场律在环境概率下趋于以 $e^{tY^2/2}$ 加权并归一的该条实际切线，全部固定 Schwartz 混合矩在环境 $L^1$ 中收敛。因而约 $t a_R^2/(2\alpha)$ 枚可具有无穷强度的真随机长键，实现了[稠密二次铁磁耦合](quadratic-window-field.md)的同一磁化响应。若 $g>0$、$t\ge1/g$，则 $Z_\xi\to\infty$ 依环境概率，且对每个 $K<\infty$ 有 $\langle\mathbf1_{|Y_R|\le K}\rangle_\xi\to0$ 于环境 $L^1$。临界等号也在发散支。此前对[原图独立添加 Poisson 长键](seeded-cluster-merger.md)所得的门槛由 FK 小簇余方差决定；此处给每份长键环境重新归一实际自旋 Gibbs 权重。

## 两份原场的精确环境平均

写 $L_\xi(\sigma)=\prod_{xy\in\xi}(1+\alpha\sigma_x\sigma_y)$，$\mu_R$ 为原自旋律，也可同时抽给定自旋时的原最近邻 Edwards–Sokal 键及独立探针。对两份独立原样本 $\sigma,\tau$ 置 $D_R=\sum_x w_x\sigma_x\tau_x$。Poisson 乘积公式准确给出
$$
\begin{aligned}
 \mathbb E_\xi L_\xi(\sigma)&=\exp(tY_R(\sigma)^2/2),\\
 \mathbb E_\xi[L_\xi(\sigma)L_\xi(\tau)]
   &=\exp\left(\tfrac t2[Y_R(\sigma)^2+Y_R(\tau)^2+\alpha D_R^2]\right).
\end{aligned}                                                                  \tag{2}
$$
其中 $D_R$ 在原双副本的 $L^2$ 中趋零。确实 $\mathbb E D_R^2=\sum_{x,y}w_xw_yG(x-y)^2$；$|x-y|\le L$ 部分至多 $C_L R^3 b_R^2\to0$，其余至多 $\sup_{|z|>L}G(z)\operatorname{Var}Y_R$。临界二点在远处趋零。每个 $k\ge1$ 还有
$$
                    \mathbb E D_R^{2k}\le \mathbb E Y_R^{2k}.                 \tag{3}
$$
展开双副本矩，任一组端点的原偶自旋矩在 $[0,1]$，平方不超过自身，且全部源权非负。对任何 $v<1/g$，沿该原子列一致有界的 $\mathbb E e^{vY_R^2/2}$ 已由[原窗 Lee–Yang 估计](quadratic-window-field.md)证明。因此对每个 $t<1/g$，取 $t<v<1/g$，(3) 给 $e^{t\alpha D_R^2/2}$ 一致可积并在 $L^1$ 趋一。

令 $F_R$ 为不读环境的任一原样本测试，$|F_R|\le1$，先把它乘上 $\mathbf1_{|Y_R|\le K}$ 得 $F_{R,K}$。由 (2) 对角消去环境均值的平方，
$$
 \operatorname{Var}_\xi\mu_R(F_{R,K} L_\xi)
      \le e^{tK^2}\,\mathbb E_{\mu_R^{\otimes2}}(e^{t\alpha D_R^2/2}-1)=o(1)
$$
（复测试可用模平方）。截去部分的分子绝对值在环境 $L^1$ 中至多 $\mu_R(\mathbf1_{|Y_R|>K}e^{tY_R^2/2})$，其上极限随 $K\to\infty$ 趋零。得到对所有这样的预定测试一致的估计
$$
 \sup_{|F_R|\le1}\mathbb E_\xi
 \left|\mu_R(F_R L_\xi)-\mu_R(F_R e^{tY_R^2/2})\right|\longrightarrow0 .       \tag{4}
$$
取 $F_R=1$ 即得 (1)。逐项展开 $Z_\xi$ 只有非负的原偶自旋矩，故逐环境 $Z_\xi\ge1$，增加新的铁磁长键只使其增加。将 (4) 除以各自真实归一，仍有对每个预先选定测试的环境 $L^1$ 比较。在此上确界取在环境期望之外。对固定场多项式先裁剪数值；原临界场所有固定源有一致各阶矩，与 $\mathbb E e^{vY_R^2/2}$ 用 Hölder 便可使裁剪尾对两边均在环境 $L^1$ 中趋零。由原场紧性及同一指数矩界，稠密二次加权律沿原子列在强 $\mathcal S'$ 紧。对淬火律，任一紧集以外的环境平均概率由 (4) 和 $Z_\xi\ge1$ 控制。再在紧集上取可数判定测试，得到所称环境概率下的场律收敛。

当 $g>0$ 时，用同一个增量独立的 Poisson 过程依强度嵌套环境。对固定 $s<1/g$，有 $Z_{\xi_t}\ge Z_{\xi_s}$ 于 $t\ge1/g$。由 (1)，右端趋于 $\mathbb E e^{sY^2/2}$，该确定值在 $s\uparrow1/g$ 时趋无穷：高斯积分表示中使用 $\log\mathbb Ee^{uY}\ge gu^2/2$ 即得。故 $Z_{\xi_t}$ 在环境概率下发散。另一方面 $\mu_R(\mathbf1_{|Y_R|\le K}L_\xi)$ 的环境期望至多 $e^{tK^2/2}$。取分母下截断再送截断值到无穷，得有界区间的淬火概率在环境 $L^1$ 中趋零。

## 包含全部长键的 FK 分划

在 $t<1/g$ 时，先按原环境律抽长键、再按淬火律抽自旋与全部 FK 边。将环境平均后的**完整 FK 分划**，与对每一对不同点增加确定耦合 $t w_xw_y$ 的稠密模型比较；两者在全变差下趋近，且可同时读原自旋、原最近邻占键和独立探针的分划。这里可将同一对端点的所有新增开键合记为一个开键，自环略去。

证明先把环境律换为以 $Z_\xi/\mathbb E_\xi Z_\xi$ 加权的概率，保持给定环境后的 Gibbs 和 FK 条件律。两种联合律的总变差恰为 $\tfrac12\mathbb E_\xi|Z_\xi/\mathbb E_\xi Z_\xi-1|=o(1)$。在加权联合律中，由 (2) 自旋边际已准确等于稠密二次倾斜。给定自旋，环境的每对有序端点为独立 Poisson 计数，其强度乘 $1+\alpha\sigma_x\sigma_y$。在满意端点上按 FK 条件开概率 $1-e^{-2J}=2\alpha/(1+\alpha)$ 独立稀疏化，不满意边恒闭。把两个方向合并，对不同点 $x,y$，满意时的开边计数即为均值 $2t w_xw_y$ 的 Poisson 变量，各对独立，正好实现确定耦合 $t w_xw_y$ 的 Edwards–Sokal 键。抽原最近邻边的条件规则在整个过程中相同。这给环境平均后的全分划总变差比较；(4) 对给定环境的比较则适用于自旋和原最近邻键测试。两者都比较同一半径，可以沿任何原场子列使用。

若用确定条数 $m_R$，且 $2\alpha m_R/a_R^2\to t$，上述淬火磁场门槛、(1) 和固定混合矩的结论仍成立。此时 (2) 的单副本右端换为 $(1+\alpha Y_R^2/a_R^2)^{m_R}$，双副本换为 $(1+\alpha[Y_R(\sigma)^2+Y_R(\tau)^2+\alpha D_R^2]/a_R^2)^{m_R}$。在有界读数上两者分别与 (2) 的指数趋近；尾部用 $1+z\le e^z$、(3) 及稍大的严格亚门槛参数控制。临界与超临界端沿同一列候选长键用较少条数的亚门槛环境下夹。
