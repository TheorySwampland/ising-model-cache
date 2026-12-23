# 拆开有线边界后两枚触壁点的同簇概率

取临界最近邻 Ising 的有限盒 $D=Q_{2s}$ 及其物理外邻层 $B$，保留原本从 $D$ 连到 $B$ 的键，$A=Q_s$。先在真实有线 FK 盒抽边，再拆开边界顶点的人工认同，只沿实开边划分物理簇。记触及 $B$ 的簇在 $A$ 的质量为 $a_C=|C\cap A|$，总和为 $W$。$W>0$ 时在这 $W$ 点中独立均匀抽两点。对任一可能的触壁簇顶点集 $C$，写

$$
 L(C)=\frac{\phi^{\rm w}_D(C\text{ 是物理簇})}{\phi^{\rm f}_D(C\text{ 是物理簇})}.
$$

两点属于同一物理簇 $C$ 时，以概率 $\min(1,1/L(C))$ 接受。$W=0$ 或两点异簇时记失败。设 $p_s$ 为这次试验的成功概率，$V=\operatorname{Var}_{\mu_c}(\sum_{x\in A}\sigma_x)$ 用无限自由态。则

$$
                   (\mathbb E_{\rm w} W)^2 p_s\le 4V.                 \tag{1}
$$

似然 $L(C)$ 可由删去这一个触壁簇后的余域严格计算。下文将其对数写成一个有界簇重区间上外层分量数差的积分，保留因删孔时原分量分裂所产生的抵消。由此得到原态匹配尺度上的单项充分条件，也得到正边界磁化过大时对物理簇碎裂或出口代价的必要估计。

## 自由二点为同簇抽样付费

写 $\bar w=\mathbb E_{\rm w}W$。有线簇固定为正、其余簇抛独立公平号时，$W$ 是 $\sum_{x\in A}\sigma_x$ 给定 FK 边图的条件均值。故 $\operatorname{Var}_{\rm w}W\le V$，用到原正边界自旋的截断协方差由原无限自由二点上盖。旧稿给出了更强的中心化浓度界。[普通有线质量的 WM2–WM5](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/wired-mass.md)

记给定有线图的接受概率为 $H$。对各确定顶点集的物理簇事件分别换测度，得到

$$
 \mathbb E_{\rm w}(W^2H)
 \le \mathbb E_{\rm w}\sum_{C\text{ 触壁}}a_C^2/L(C)
 =\mathbb E_{\rm f}\sum_{C\text{ 触壁}}a_C^2
 \le \operatorname{Var}_{D\cup B,\rm f}\Big(\sum_A\sigma_x\Big)\le V.          \tag{2}
$$

有限自由方差是全部物理簇质量平方和的期望，最后一步为自由域单调性。由 $0\le H\le1$ 和 $L^2$ 三角不等式，

$$
 \bar w\sqrt{\mathbb E_{\rm w}H}
 \le \|W\sqrt H\|_2+\|(W-\bar w)\sqrt H\|_2\le 2\sqrt V,
$$

即 (1)。若直接要求同簇且 $\log L(C)\le a$，其概率 $p_s(a)$ 满足更精确的 $\bar w^2 p_s(a)\le(1+e^{a/2})^2V$，证明只须在 (2) 中用该门槛的指示代替接受权。

## 一个孔的边界分量代价

在同一物理键图上令 $k_0$ 为未触及 $B$ 的簇数，$N$ 为触及 $B$ 的物理簇数，含孤立顶点。对 $0\le u\le\log 2$，边图权为原伯努利边因子乘 $2^{k_0}(2e^{-u})^N$，记为 $\phi_{D,u}$，$D$ 下标包含其原有的外层。两端正好是自由和有线 FK 的实边律。固定可能的触壁簇 $C$，给定它出现，通往余域的键全闭，余域的律是 $\phi_{D\setminus C,u}$，外层只留 $B\setminus C$。故对该确定簇事件的概率取对数微分并积分，得到

$$
 \log L(C)=\int_0^{\log 2}\left[
  \mathbb E_{D,u}N-1-\mathbb E_{D\setminus C,u}N
 \right]du.                                                         \tag{3}
$$

式 (3) 也可只用零场自由 Ising 配分比计算。自由边图下所有外层自旋取正的条件概率为 $2^{-N}$，所以

$$
 L(C)=\frac{\mu_{D\setminus C,\rm f}(\sigma_{B\setminus C}\equiv+)}
               {2\,\mu_{D,\rm f}(\sigma_B\equiv+)}.                 \tag{4}
$$

为在 (3) 中扣除未受孔影响的分量，取一份完整 $\phi_{D,u}$ 实边图，并与一份余域图单调耦合，使余域的开边均在完整图内打开。确有此耦合。对某条边，若其端点已由实边相连，开闭赔率为原伯努利赔率。若未连通且两端所在簇各自已触壁，则赔率除以 $2e^{-u}$，其余情形除以 $2$。打开更多边或恢复顶点只可提高条件赔率，由单边热浴的有序耦合可得结论。

在完整图中记 $M_C$ 为全部外层触点都落在 $F=C\cap B$ 的触壁分量数。其余 $N-M_C$ 个分量在 $B\setminus C$ 上给出一个划分。余域划分细化它，多出的块数记为 $J_C\ge0$。于是 (3) 的被积函数等于 $\mathbb E(M_C-1-J_C)$。这里 $C$ 始终是给定的孔，完整图无须含有该簇。特别有

$$
 \log L(C)\le\int_0^{\log2}(\mathbb E_{D,u}M_C-1)\,du
                 \le (|F|-1)\log2.                                  \tag{5}
$$

式 (5) 给出只用独立完整图或只用出口数的充分上盖。若宏观簇有大量出口，(3) 中余域分裂项仍可抵消这些出口，故检验 (1) 时可保留它。

## 只读取内窗中的簇迹

为免完整簇形在外壁携带大量无关信息，对非空 $T\subset A$，令 $E_T$ 表示存在物理簇满足 $C\cap A=T$，$E_T^B$ 另要求它触壁。每个 $T$ 在一张图上最多出现一次。两点落在同一个有线物理簇时，可只读 $T$，用 $L_A(T)=\phi^{\rm w}(E_T^B)/\phi^{\rm f}(E_T)$ 替代 $L(C)$。同样得到 (1)，因为对新的接受概率 $H_A$ 有

$$
 \mathbb E_{\rm w}[W^2 H_A]=
 \sum_{T\ne\varnothing}|T|^2\min\{\phi^{\rm w}(E_T^B),\phi^{\rm f}(E_T)\}\le V .
$$

右侧和式至少为 $\mathbb E_{\rm w}[W^2H]$，因为先按 $T$ 合并各簇形的权，再取两端的较小值，会保留更多共同权，而且自由端可以使用未触壁簇。这里比较的是带 $W^2$ 的量。新代价也可由 (3) 计算的各 $L(C)$ 平均得到，明确地说，$L_A(T)$ 是在自由律给定 $E_T$ 后 $\mathbf1_{\{C\text{ 触壁}\}}L(C)$ 的条件均值，未触壁时该项约定为零。故下游允许典型的大簇在外壁有许多出口，只须它在内窗留下的簇迹和自由图仍有足够的共同权。

## 匹配截止

设 $r=\lfloor\rho R\rfloor$，$0<\rho<1$ 固定，$s=\lfloor r/4\rfloor$。每个 $x\in A$ 周围半径 $r$ 的盒包含 $D$，正边界域单调性给出 $m^+(r)\le \bar w/|A|$。又 $V\le |A|\chi_{2s}\le |A|\chi_R$，故对充分大的 $R$，

$$
           \frac{m^+(r)^2}{\chi_R/R^3}\ p_s\le C_\rho .              \tag{6}
$$

在已固定足够小 $\rho$ 的无接触尺度上，$\limsup p_s>0$ 即可接入单截止推论。反之，若此列的标准化正边界磁化趋于无穷，则对每个固定 $a$，有线内窗的两枚触壁点同属一个代价 $\log L(C)\le a$ 的物理簇的概率均趋零。特别是同属一个只有固定有界数目外层触点的簇的概率趋零。分量数很多以及少数大分量的接线代价很高，都会使 (6) 的输入退化。当前缺口是三维原有线盒在所需尺度上的接受概率下界。[单截止与尺度选择](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/wired-cutoff-certificate.md)

旧自由磁化链接测量同一自由 FK 图中一个共享簇对两磁块变号的贡献。旧双硬壁环带判据研究把内外两层都钉住后完全不贯穿的概率。自由面通量估计使用一条原自由两点磁腿。这些结果均未给出 (3) 的孔代价或有线端点 (6) 所需的双点接受概率。关于无限 FK 单臂与二点关系，已有原文将三维固定倍率的同簇比较列为预期，并区分有限有线和无限边界条件。[共享簇读数](../../critical-3d-ising-magnetization-link/output/fk-angle.md) · [环带不贯穿与边界影响](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/annular-screening.md) · [自由面磁通量](magnetic-flux.md) · [One-arm exponents, 式 (1.27) 与其后讨论](https://arxiv.org/html/2510.23423v1)
