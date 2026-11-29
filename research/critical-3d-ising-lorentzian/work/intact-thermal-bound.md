# 未删原模型的热响应给四区缺口的下界

在[两个原磁化源及中间厚层](deletion-bond-response.md)的几何中，$\Gamma$ 是精确临界自由盒，$F(V)$ 是与可删区 $V$ 相接的格键集。取 $X=M_A M_B$、$C=\langle X\rangle_\Gamma$。在原 SQ 半径上定义

$$
\tau_R=
\frac{\sum_{\{u,v\}\in F(V)}\langle X;\sigma_u\sigma_v\rangle_\Gamma}
     {|F(V)|\, C\,h_R},\quad
A_R=R^{3/2}h_R,\quad
B_R=\sum_z e^{-|z|_2^2/(4R^2)}G(z)^2.
$$

$\tau_R$ 只用**未删、未降温**的模型。$0\le\tau_R\le C_0$ 由 GKS 和 Lebowitz 成立。四个原源的归一化负累积量 $\Delta_R$ 满足

$$
\Delta_R\ \ge\ c\,\frac{A_R^2}{B_R}\,\tau_R^2. \tag{1}
$$

在两张指定时间切片上，左侧就是原无限态四区 Wick 减除后的加权延迟交换子。若改用预先指定的 $3/2$ 次删点树，下界系数为 $c A_R/S_R$，其中

$$
S_R=1+\sum_{|z|_\infty\le C_M R} G(z)(1+|z|_\infty)^{-3/2}.
$$

每个原 SQ 半径都有 $B_R\le C A_R^2\log(2+R)$、$S_R\le C A_R\log(2+R)$。若轴向二点的最慢幂衰减 $p_*<3/2$，则有无界的原 SQ 子列，使 (1) 和固定树版本都给 $\Delta_R\ge c\tau_R^2$。这些结论不预设临界指数的存在。[原 SQ 与 $p_*$](tetrahedron-occupation.md)

## 扰动中每一条磁腿的代价

在独立树集合 $W$ 的所有候选键上取 $(1-s)\beta_c$，记 $F_i^s(y)=\sum_a f_i(a)G_{H(s)}(a,y)$，$m_i=\sum_a f_i(a)$。对 $u$ 在 $V$ 及其一格邻域内，有 $c m_i h_R\le F_i^0(u)\le C m_i h_R$，且 $C\asymp m_A m_B h_R$。[自由盒内部磁腿](interior-point-correlation.md)

对任一固定 $W$，沿 $[0,s]$ 积分二点的键导数。Lebowitz 将该导数上界为两个跨键积，再用 GKS 以上述原图磁腿和全格 $G$ 上盖所有中间图的磁腿，得到

$$
0\le F_i^0(u)-F_i^s(u)
\le C s\,m_i h_R \sum_{z\in W}G(u-z). \tag{2}
$$

所有候选键端点都远离两个原源。单步平移的核至多相差固定因子，因为 GKS 给 $G(x)\ge G(x+e)G(e)$。把每条键的费用上盖到两端候选点即得 (2)。

令 $T_e^s=\langle X;\sigma_u\sigma_v\rangle_{H(s)}$，$P_e^s=F_A^s(u)F_B^s(v)+F_A^s(v)F_B^s(u)$。$T_e^s-P_e^s$ 是磁化系数非负的四点 Ursell 函数之和。$-U_4$ 随铁磁耦合增大，故 $T_e^s\ge T_e^0-(P_e^0-P_e^s)$。在两条腿的积上用 (2)，给

$$
T_e^s/C\ \ge\ T_e^0/C
 - C_1 s h_R\sum_{z\in W}[G(u-z)+G(v-z)]. \tag{3}
$$

这里从下控制的是物理键响应本身。它在降温时的导数不需要有固定符号。[Camia–Jiang–Newman 的 Ursell 单调性](https://arxiv.org/abs/2207.12247) · [证明的勘误](https://arxiv.org/abs/2611.09151)

## 带一个标记叶的树势

若 $v$ 是入选叶，另一叶 $z$ 的条件入选概率等于 $u_j/u_0$，其中 $j$ 是最小共同祖先的层；叶层取 $u_0$。两点无穷范数距离 $d$ 满足 $d<2^j$。实际二点树具有 $u_j=q(2^{j-1})$，$q(k)=G(ke_1)$，于是

$$
\sup_{v\in V} E_W\!\left[\sum_{z\in W}G(v-z)\ \middle|\ v\in W\right]\le C B_R. \tag{4}
$$

确实，离对角外 $u_j\le q(\lfloor d/2\rfloor)$。半径 $C_M R$ 以内 $G^2$ 的和由 $C B_R$ 控制；同一范围内 $q(\lfloor d/2\rfloor)^2$ 的和也满足这个界，将坐标按固定倍数向内缩短，并用 $G(x)\ge q(|x|_1)$ 及格点原像数有界即可。Cauchy–Schwarz 得 (4)，对角花费一。人工 $3/2$ 树直接给 $C S_R$ 上界。

令 $D_R(s)=1-E C_{H(s)}/C$，$\pi=\mathbb P(v\in W)$。每条 $F(V)$ 键入选的概率在 $\pi$ 与 $2\pi$ 之间。对候选键求和时，（3）的误差可以先挂到一个入选端点，再用 (4)。因此在全部 $0\le s\le1$ 有

$$
D_R'(s)\ \ge\ |V|\pi h_R (c_1\tau_R-C_2 s B_R). \tag{5}
$$

在固定树上把 $B_R$ 换为 $S_R$。(5) 中真模型仍有 $D_R'(s)\ge0$。实际树上取 $s_*=c_3\tau_R/B_R\le1$，使右括号在 $[0,s_*]$ 上至少为 $c_1\tau_R/2$。于是 $D_R(1)\ge D_R(s_*)\ge c |V|\pi h_R\tau_R^2/B_R$。$|V|\asymp R^3$，实际树 $\pi\asymp h_R$、固定树 $\pi\asymp R^{-3/2}$。由[四区实时间删点比较](separated-retarded-bound.md)得 (1) 及固定树版本。这里直接使用降温刚开始的一段，尚未有任何键被完全删掉。

若 $p_*<3/2$，选 $p_*<p'<3/2$，取 $(1+n)^{p'}q(n)$ 的无界历史最大值时刻。它们也是 $(1+n)^{3/2}q(n)$ 的历史最大值时刻，故对应原 SQ 半径 $R=\lfloor n/16\rfloor$。此时在 $d\le n$ 有 $G(z)\le C h_R(R/(1+d))^{p'}$，$d>n$ 用单调性上界 $h_R$。平方核及 $3/2$ 次加权核的壳和内指数分别为 $3-2p'>0$、$3/2-p'>0$。因而 $B_R\le C_{p'} A_R^2$、$S_R\le C_{p'}A_R$，得到所述子列结论。

## 固定阶段的另一种测量

也可在实际二点树的每一枚开放叶上额外独立保留比例 $b=1/B_R$。删去剩下的 $W'$，仍只使用原容量命中所允许的子集。其点密度为 $\pi/B_R$。给定 $v\in W'$，除去对角后 (4) 的和再乘 $b$，所以带根树势有尺度一致的常数上界。相应 (5) 成为 $D'_R(s)\ge c (A_R^2/B_R)(\tau_R-C_4s)$。在上述严格 $p_*<3/2$ 记录上，若 $\tau_R$ 有正下界，就可在一段固定的弱化区间内实测，不必令扰动幅度趋零。若原场沿这些记录为高斯，(1) 反过来迫使未改动原盒中的 $\tau_R\to0$；目前尚缺它或其他原观测量足以排除高斯的尺度下界。
