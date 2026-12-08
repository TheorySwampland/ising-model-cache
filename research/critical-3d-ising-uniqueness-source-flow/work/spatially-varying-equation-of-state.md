# 由二点 Dirichlet 型控制非均匀实磁场的局部压力

在任意有限零场自由铁磁 Ising 图上置 $P(h)=\log E_0e^{\sum_x h_x\sigma_x}$，$G(x,y)=E_0\sigma_x\sigma_y$。设 $m_x(t\mathbf1)$ 是全图处于齐次实场 $t$ 时站点 $x$ 的平均磁化，并令
$$
 p_x(a)=\int_0^a m_x(t\mathbf1)\,dt .
$$
对每一份任意符号、任意强度的场 $h=(h_x)$，有
$$
 0\le \sum_x p_x(h_x)-P(h)
    \le\frac14\sum_{x,y}G(x,y)(h_x-h_y)^2.                          \tag{1}
$$
求和对有序站点对。上界的系数在零场的二次变分已取到。这个结果只用真实自旋协方差，也适用于无平移对称的边强及有限自由盒。

## 按磁场值逐层积分

令 $a=\min_xh_x$，$h^t_x=\min(h_x,t)$。从均匀 $a\mathbf1$ 积分此路径至 $h$。因为 $\sum_x p_x(a)=P(a\mathbf1)$，两边从同一点起，所求的差为
$$
 \sum_x\int_a^{h_x}\big[m_x(t\mathbf1)-m_x(h^t)\big]\,dt .
$$
FKG 给每一项非负。沿 $h^t$ 到 $t\mathbf1$ 的线段积分磁化导数，Ding–Song–Sun 给每个两点协方差在任意场下均至多为 $G(x,y)$。于是被积差至多 $\sum_{y:h_y<t}G(x,y)(t-h_y)$。对 $a\le t\le h_x$ 积分得到 $\tfrac12\sum_{h_x>h_y}G(x,y)(h_x-h_y)^2$，由对称性即有 (1)。把 $h$ 换为 $\epsilon h$，二次 Taylor 展开给 (1) 右端正是差的 $\epsilon^2$ 系数。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

在 $\beta<\beta_c$ 的最近邻三维无限格，若 $h$ 有限支撑，取自由盒耗尽即有 (1)。左侧 $p_x$ 变成同一函数 $p_\beta(t)-p_\beta(0)$，其中 $p_\beta$ 是每站齐次热力学压力。体积极限中各固定站的齐次磁化在 $t\ne0$ 唯一，$t=0$ 时为零；由有界支配可交换磁化的实积分。右侧二点非负被可和 $G_\beta$ 支配。无限格的右式也等于 $\tfrac12\int[\chi-\widehat G_\beta(k)]|\widehat h(k)|^2\,d^3k/(2\pi)^3$。

## 关联体积中的完整磁状态方程

写 $\ell=\chi/J_\infty$，$n=(R/\ell)^3$，$Y_R=(R^3\chi)^{-1/2}\sum f(x/R)\sigma_x$。在每个站点施加实场 $h_x=t f(x/R)/\sqrt{\chi\ell^3}$，其中 $f$ 可带号、光滑紧支。定义
$$
 \Phi_\beta(t)=\ell^3[p_\beta(t/\sqrt{\chi\ell^3})-p_\beta(0)] .
$$
将 (1) 除以 $n$，对于全部实 $t$、$R\ge\ell$ 有
$$
 0\le R^{-3}\sum_x\Phi_\beta(t f(x/R))
       -n^{-1}\log E_\beta\exp(t\sqrt n\,Y_R)
       \le C_f t^2(\ell/R)^2.                                      \tag{2}
$$
在 $\beta_c/2\le\beta<\beta_c$ 常数统一。确实，任意格移 $z$ 的窗差平方和至多 $C_f R^3\min(1,|z|^2/R^2)$，由 Lipschitz 界和两份紧支窗的支撑大小可得。真实二点的二阶位移总和至多 $C\chi\ell^2$。[热二点的正阶矩](near-critical-pointwise-correlation.md)

(2) 的格和还可以用 $\int\Phi_\beta(t f(x))dx$ 替代，另付 $O_f(t^2/R^2)$，连续形式只保留绝对误差。由齐次协方差上盖，$\Phi_\beta'(0)=0$ 且 $0\le\Phi_\beta''\le1$，后式也可由有限盒的统一 Lipschitz 常数传递。因此复合函数 $\Phi_\beta(t f)$ 的一阶导数 Lipschitz 常数至多 $C_f t^2$。在每个以取样格点为中心的格胞上，一阶 Taylor 项的积分为零；对支撑邻域求和给这个求积误差。于是固定 $t$、$R/\ell\to\infty$ 时，即使整条 $\Phi_\beta$ 随温度变化，真实宏观压力也读出该温度的完整磁状态方程。取固定 $\beta$、固定值 $h$ 的大盒指示源，亦可由 (1) 直接趋近齐次热力学压力；边缘费用除以体积为 $O(h^2\chi\ell/R)$。

## 一个固定实剂量与精确临界磁源

对固定 $t\ne0$，四阶重整化耦合 $g_4=-\sum U_{4,\beta}/(\chi^2\ell^3)$ 与一次齐次读数有同一零阈值。存在 $c_t,C_t>0$ 使
$$
       c_t g_4(\beta)^2\le t^2/2-\Phi_\beta(t)\le C_t g_4(\beta).
                                                                        \tag{3}
$$
可在边长 $R$ 的锐盒磁化上用 Lee–Yang 公式。将盒内原自旋和除以 $\sqrt{\chi\ell^3}$，记对应正根权 $s_j$，盒的关联体积数为 $N=|Q|/\ell^3$。设 $M_k=N^{-1}\sum_j s_j^k$。沿固定 $\beta$ 耗尽盒，$M_2\to g_4/12$，$M_3\to g_6/240$，且 $g_6$ 有温度统一上界。确实 $-\kappa_4=12\sum s_j^2,\;\kappa_6=240\sum s_j^3$，而每站格点累积量及方差的极限由[带直径权的可和性 (2)](thermal-nonlinear-susceptibility.md)与锐盒平移重叠的体积比趋一给出。这项盒磁化可在无限零场态上取，有限体积 Lee–Yang 乘积极限许可独立二次项。其每关联体积的压力极限是 $\Phi_\beta$，由上节对盒指示源的估计，方差极限则给 $t^2/2$。

对 $u\ge0$ 有 $u^2/[2(1+u)]\le u-\log(1+u)\le u^2/2$。左侧对 $u=t^2s_j$ 求和后用带权 Cauchy–Schwarz，所得下盖为 $t^4 M_2^2/[2(M_2+t^2 M_3)]$；上盖为 $t^4 M_2/2$。取极限及统一矩界得 (3)。因此沿任意温度列，若一次齐次压力有固定非零的二次偏离，且 $\chi(\beta)/\chi_{\ell}(\beta_c)$ 有正下界，则题面原临界场在对应宽度 $R=\ell$ 的每枚聚点都有非零四阶缺口。这里用的是[近临界至原格临界的四阶单调比较 (6)](thermal-nonlinear-susceptibility.md)，仍须在实际温度上控制上述磁化率比和压力偏离。
