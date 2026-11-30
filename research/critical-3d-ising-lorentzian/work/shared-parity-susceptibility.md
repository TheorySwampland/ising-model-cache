# 只在零外场重抽双真空的偶边，就能下界指定四个分离磁源

取精确临界自由盒 $\Gamma=Q_{MR}$，四个预定非负探针 $A,B,C,D$ 位于两个分离时间层，及一个与四盘分离的正体积内窗。保持原无限态的 $b_R$ 归一化，以窗内固定光滑密度 $\pi$ 抽格点。令 $h=h_R$。抽两份无源原电流，记总电流的奇边集为 $F$。在每个 $F$ 分量上缩点，单点也保留。在原闭奇边上放铁磁耦合

$$
      J_0=\tfrac12\log\cosh(2\beta_c),\qquad \tanh J_0=\tanh^2\beta_c .
$$

平行边逐条计，环边可略。在这张图上取零外场自由 Ising 二点 $C_F(x,z)$，同一缩点内取一。定义

$$
     L_F(x)=\sum_z\pi_z C_F(x,z),\qquad
     H_R=h^{-4} E_F\sum_x\pi_x L_F(x)^2. \tag{1}
$$

对每个充分大的原 SQ 半径，有逐指定四盘的下界

$$
       -\kappa_{4,\Gamma}(M_A,M_B,M_C,M_D)
         \ \ge\ c\, H_R^{-2},\qquad c'\le H_R\le C/h. \tag{2}
$$

所有 $M_i$ 已作原切片归一化。$H_R$ 只含无源、零外场的原双真空资料。一条无界 SQ 子列上 $H_R=O(1)$ 就足以证明原四盘非高斯性，不另要求 $p_*<3/2$，也无需逐个控制带正负符号的钉点历史。原格四阶缺口随加键递增；该自由盒下界直接传到无限自由态，再用[切片与原场的极限识别](sharp-time-trace.md)及[分离延迟读数](separated-retarded-bound.md)。

## 给定总奇边后的实际条件模型

在[双真空分量上赋重叠符号](overlap-vacuum-color.md)。反向给定 $q$ 后，总整数电流是在同号边上耦合 $2\beta_c$ 的单个无源电流。对各键分奇偶求和，$(F,q)$ 的联合权与以下量成正比：

$$
 {\bf1}_{\partial F=\varnothing}\, (\tanh 2\beta_c)^{|F|}
 {\bf1}_{q\text{ 在 }F\text{ 上常值}}\,
 (\cosh 2\beta_c)^{\#\{xy:q_x=q_y\}} .
$$

故 $q\mid F$ 正是上述缩图上的普通零场 Ising。亦可固定 $F$ 后用 FK 概率 $1-1/\cosh(2\beta_c)$ 在剩余原键上作簇权二的自由补边，得到原双真空的完整正支持。这由总电流权中的 $2^{k(N)}$ 及每条额外正偶键的权 $\cosh(2\beta_c)-1$ 得到。因而 $EC_F(x,z)=G_\Gamma(x,z)^2$。

## 无需对晚期随机外场作高阶展开

令 $Y=\sum\pi_zq_z/h$。取 $n$ 枚独立窗内位置及相应真实符号 $\mathcal L_n$。将 $F$ 额外交给观察者后，$E[Y\mid F]=0$。在固定 $F$ 的普通铁磁模型中，任何先前的正负报告只是固定某些缩点的自旋。对尚未固定的 $x$，再将其从负边界改为正边界，对 $z$ 的条件均值增量不超过零外场时的 $2C_F(x,z)$。这是 Ding–Song–Sun 定理 1.1 对单个无限边界场的情形，允许其余位置有任意符号边界；$z=x$ 时直接成立。若 $x$ 所在缩点已固定，本次无增量。[原论文](https://arxiv.org/abs/2107.09243)

因此该步对 $Y$ 的平均方差削减至多 $[L_F(x)/h]^2$，使用二元揭示的 $p(1-p)(\Delta Y)^2$。逐步求和再平均位置，得到**全次数**的上界

$$
      \operatorname{Var} E[Y\mid\mathcal L_n]
      \le \operatorname{Var} E[Y\mid F,\mathcal L_n]
      \le n h^2 H_R. \tag{3}
$$

对整份重叠直接套普通 Ising 的任意外场定理是不成立的；[稀疏钉点的环例](sparse-cycle-pinning.md)说明了这一问题。(3) 先固定一份真实奇边图，再控制条件铁磁模型。

## 对两对指定磁腿分别保住同一个新位置的响应

取 $u=m^+_{AB}$、$v=-m^-_{CD}$，两者对 $q$ 均递增且方差有统一上界 $V$。原缺口为 $2\operatorname{Cov}(u,v)$。两函数对 $x$ 的初始协方差 $b_u(x),b_v(x)$ 分别是 $F_A(x)F_B(x)$、$F_C(x)F_D(x)$，$F_i(x)=\langle M_i\sigma_x\rangle_\Gamma$。在指定内窗逐点均至少 $c_0h$，由[自由盒磁腿下界](interior-point-correlation.md)及 $b_R^2R^6h\asymp1$ 得到。

固定已抽位置表 $S$ 和一个新位置 $x$（可以重复），写 $r_u(S,x)=E\operatorname{Cov}(u,q_x\mid q|_S)$，对 $v$ 同样定义。条件 FKG 及条件均值关于已见符号的单调性给 $0\le r_u\le b_u$，全协方差公式给

$$
 E_{S,x}[b_u(x)-r_u(S,x)]
   = h\operatorname{Cov}(E[u\mid\mathcal L_{|S|}],E[Y\mid\mathcal L_{|S|}])
   \le h\sqrt{V n h^2 H_R}
$$

当 $|S|\le n$，最后一步用 (3)。对 $v$ 亦然。因此只要 $n h^2H_R$ 至多某个足够小的固定数，按 Markov 不等式，每一步有至少一半的位置表和新点，同时满足 $r_u,r_v\ge c_0 h/2$。

沿用[依次用公平二进位生成报告](sparse-overlap-reconstruction.md)的构造。对任何固定位置表，映射到 $E[u\mid\mathcal L_n],E[v\mid\mathcal L_n]$ 均递增。每个新均匀数的最高位在两函数上的 Walsh 系数分别至少为 $r_u(S,x)/2,r_v(S,x)/2$，这里已对符号前缀平均。所有一阶系数非负，两函数的一阶系数内积 $W_1$ 对位置平均后至少为 $cnh^2$。对相关系数 $t$ 的独立公平位噪声，递增性和 Walsh 展开给 $\operatorname{Cov}(u,v)\ge tW_1-t^2 V$；条件于已见数据的剩余协方差亦非负。取 $t=W_1/(2V)$ 并平均位置，用 Jensen 得原缺口至少 $c(nh^2)^2$。此处不要求四盘两两相同，也没有将两套独立位置表上的响应相乘。

最后取 $n=\lfloor c_1/(h^2 H_R)\rfloor$。下限 $H_R\ge c'$ 由 $EC_F=G_\Gamma^2$、内区磁腿下界及 Jensen 得到。独立取两份给定同一个 $F$ 的完整补边，$h^4H_R$ 等于它们在同一 $\pi$ 根处的分量 $\pi$ 质量乘积的均值。条件 Jensen 将其上盖到单份完整双真空的三访 $E\sum_K\pi(K)^3\le Ch^3$，见[三访的无对数估计](sparse-vacuum-oracle.md)。故 $h^2H_R\le Ch\to0$，整数取整不损失固定比例，得到 (2)。若原场所有子列高斯，原 SQ 半径上两张只共享总奇边的补图必须有 $H_R\to\infty$。目前没有得到足以排除这种共同波动的上界。
