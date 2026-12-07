# 按真实窗质量排序后的 FK 尾协方差

在任一实格距的原自由 FK 律或任一自由诱导域，取可和的确定点权 $h_x\ge0$，写 $u_C=\sum_{x\in C}h_x$、$Q=\sum_Cu_C^2$、$H=\mathbb EQ$。按质量递减排列正质量簇；并列时按每簇独立均匀标签由小到大排，缺项以零补。对任意确定双点核 $|k|\le1$，记
\[
 m_C(k)=\sum_{x,y\in C}h_xh_y k(x,y),\qquad Z_J(k)=\sum_{i>J}m_{C_i}(k).
\]
则每个整数 $J\ge1$、每个固定 $1\le p<\infty$ 都满足
\[
 \boxed{\ \|Z_J(k)-\mathbb E Z_J(k)\|_p\le C_p H/\sqrt J.\ }       \tag{1}
\]
常数与空间、格距、点权、核和可能的并列质量无关。证明先在总质量探针上估计经验排序边界，再将该边界用于所有带符号的几何探针。取 $H=0$ 时全部量为零。

## 原格点上超过阈值的簇数

设 $N(t)=\#\{C:u_C>t\}$，$n(t)=\mathbb EN(t)$。逐簇有
\[
 t^2N(t)=\sum_Ct u_C\mathbf1_{u_C>t}-\sum_Ct(u_C-t)_+ .
\]
右边两类权在不交簇合并时都超可加，且均受 $tu_C$ 支配。由[删簇指数矩界](deterministic-fk-dust.md)与两项的三角估计，
\[
 n(t)\le H/t^2,\qquad
 \mathbb P(|N(t)-n(t)|>s)\le C\exp(-cts/\sqrt H),\quad s\ge0.       \tag{2}
\]
这里严格超过的约定对含原子质量的有限自由图仍然成立。令
\[
 z_J=2\int_0^\infty t(n(t)-J)_+\,dt,\qquad
 Z_J(1)=2\int_0^\infty t(N(t)-J)_+\,dt .                               \tag{3}
\]
第二式逐样本成立，因排序头部占据了每一高度最先的 $J$ 个位置。对 $0<t\le t_0=\sqrt{2H/J}$，两个正部之差的 $L^p$ 范数至多 $C_p\sqrt H/t$。在 $t>t_0$，$n(t)\le J/2$，由 (2) 在 $J/2+s$ 以上积分得到
\[
 \|(N(t)-J)_+\|_p\le C_p(\sqrt H/t)\exp(-c_p Jt/\sqrt H).
\]
以 $2t\,dt$ 对两段分别积分，用 Minkowski 不等式，得 $\|Z_J(1)-z_J\|_p\le C_p H/\sqrt J$。此处积分上端可至无穷，无需预设最大簇质量。

## 确定阈值、并列簇与一般核

令 $\lambda=\mathbb E\sum_{u_C>0}\delta_{u_C}$。若其总质量大于 $J$，选 $a>0$ 使 $\lambda((a,\infty))\le J\le\lambda([a,\infty))$。由二阶质量界有 $a\le\sqrt{H/J}$。以 $A$ 表示所有 $u_C>a$ 的簇，再加入 $u_C=a$ 且均匀标签小于 $\theta$ 的簇。取 $\theta\in[0,1]$ 使 $\mathbb E|A|=J$，若无等号簇则任取。这个规则使 $A$ 总是原排序的一个前缀。若 $\lambda((0,\infty))\le J$，令 $a=0$ 且 $A$ 为所有正质量簇；可能有单个样本的簇数超过 $J$，前缀性质仍成立。

记 $T_A(k)=\sum_{C\notin A}m_C(k)$。在 $a>0$ 时，按标签条件平均后它是硬阈值 $u<a$ 与 $u\le a$ 两尾量的确定凸组合。两者的中心化 $L^p$ 范数均至多 $C_pa\sqrt H$，严格阈值由从下逼近得出。给定几何后，各并列簇还贡献一个独立的中心化 Bernoulli 和，其条件 $L^p$ 范数由对称化与 Khintchine 不等式控制在
\[
 C_p\Big(\sum_{u_C=a}u_C^4\Big)^{1/2}\le C_p a\sqrt Q .
\]
对一个全窗磁化 $Y=\sum_C\varepsilon_Cu_C$，$Q=\mathbb E(Y^2\mid\omega)$。条件 Jensen 与铁磁 Wick 矩上界给 $\|\sqrt Q\|_p\le C_p\sqrt H$（$p<2$ 时直接用二阶矩）。因此 $\|T_A(k)-\mathbb ET_A(k)\|_p\le C_pa\sqrt H$。对 $a=0$ 同式显然成立。

此外 $\mathbb ET_A(1)=z_J$。确实 $t<a$ 时高于 $t$ 的簇有 $|A|$ 个已入选，故剩余个数期望为 $n(t)-J$；$t>a$ 时高于 $t$ 的簇已全部入选。$a=0$ 时 (3) 的确定积分为零。因 $A$ 与前 $J$ 名逐样本嵌套且 $|m_C(k)|\le u_C^2$，
\[
 |Z_J(k)-T_A(k)|\le|Z_J(1)-T_A(1)|.
\]
将右端插入共同的确定中心 $z_J$，用 (3) 和 $T_A(1)$ 的界，再对一般核中心化即证 (1)。这一步不需要在排序边界比较大簇的形状。

也可以使用完全确定的排序。固定格点的一次枚举，让 $l(C)$ 是簇中最小的站点编号，并列簇按此编号递增排列。取
\[
 A_m=\{u_C>a\}\cup\{u_C=a,\ l(C)\le m\}.
\]
这仍是前缀，且是集合包含下的向上条件。每个编号在每个配置中至多成为一个簇的最小编号，故 $m$ 加一时 $\mathbb E|A_m|$ 最多增加一。允许 $m=0,\infty$，可使 $|\mathbb E|A_m|-J|\le1$。在硬阈值的行和证明中，改用 $A_m$ 的向上谓词乘截顶权，两权均超可加，差恰好是 $T_{A_m}(k)$；仍有中心化误差 $C_pa\sqrt H$。逐层积分给 $\mathbb ET_{A_m}(1)-z_J=a^2(J-\mathbb E|A_m|)$，绝对值至多 $H/J$。因此 (1)–(5) 对这个无需随机标签的排序也成立。任意依赖外部几何的并列选择未包含在证明内。

## 用前几个簇比较真实磁化场

固定共同包络和有限组探针。对任意实线性组合 $g$，令 $|g_x|\le B h_x$，$b_i(g)=\sum_{x\in C_i}g_x$，以 $v(g)=\mathbb E\sum_i b_i(g)^2$ 表示原归一场的实际方差。定义
\[
 K_J(g,g)=v(g)-\mathbb E\sum_{i\le J}b_i(g)^2.
\]
极化给出的 $K_J(f,g)$ 是确定正半定矩阵，保留共同窗中所有交叉项。给定全部键、并列标签和前 $J$ 个簇的颜色，尾部颜色和的条件特征函数为 $\prod_{i>J}\cos b_i(g)$。由 $u_{J+1}^2\le Q/(J+1)$、$\mathbb E Q^2\le3H^2$、$|\cos s-e^{-s^2/2}|\le C s^4$ 及 (1)，
\[
 \mathbb E\left|\prod_{i>J}\cos b_i(g)-e^{-K_J(g,g)/2}\right|
 \le C\left( B^2 H/\sqrt J+B^4H^2/(J+1)\right).                         \tag{4}
\]
故可乘上任意模至多一的上述已知量。特别地，完整特征函数与 $e^{-K_J(g,g)/2}\mathbb E\prod_{i\le J}\cos b_i(g)$ 之差有同一估计。不同尺度共用同一 FK 配置时，可将各自的原归一化吸收到探针中，再用共同包络排序。

具体比较两个原实格距 $R,S$，使各自包络的 $H,B$ 有共同上界。以任意耦合配对两侧前 $J$ 个簇向量（也可在耦合内排列），记
\[
 d_J(g)=\left(\mathbb E\sum_{i\le J}|b_i^R(g)-b_i^S(g)|^2\right)^{1/2}.
\]
由 $|\cos x-\cos y|\le(|x|+|y|)|x-y|$ 逐项伸缩乘积，并用同一界估计平方和之差，Cauchy–Schwarz 给
\[
 |\Phi_R(g)-\Phi_S(g)|\le C_{B,H}\{J^{-1/2}+|v_R(g)-v_S(g)|+d_J(g)\}.       \tag{5}
\]
常数独立于 $J$。在固定 $J$ 时若有簇向量的弱收敛，原场四阶上界给平方的一致可积性，即可使用二阶 Wasserstein 耦合。若整数半径的[原点 FK 球质量比](spectral-band-selection.md)收敛，则所有实格距的 $v_R(g)$ 已有唯一极限；此时只须对决定族比较有限排序簇向量，或在 (5) 中令 $\lim_{J\to\infty}\limsup_{R,S\to\infty}d_J(g)=0$。先固定 $J$ 后取大尺度，最后令 $J\to\infty$，由共同紧性即得场律唯一。这里没有证明原临界簇的头部联合律已经收敛。
