# 原连通四端上的磁树与复合尺度记录

令 $G(x)=\langle\sigma_0\sigma_x\rangle$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，$\chi_R=\sum_{Q_R}G$，$M_R=\sum_{Q_R}\sigma_i$。以 $B=-\kappa_4$ 在 $Q_R^4$ 中的总质量 $A_R=B(M_R^4)$ 归一，得有序四端接通的概率 $\mathbb P_R$。实际磁边为 $C_R(x,y)=R^3G(x-y)/\chi_R$。以下所有盒、距离和常数只涉及固定形状；取最大范数。此前在协方差全尺度唯一且指数处于边际时，分别用连通质量记录及磁边的正则变化，支付了不交直接回接。原格可以在同一条记录上同时计入磁边及端点，而且允许三条边共享端点。[原四端接通与二槽正性](connected-endpoint-record.md)

## 任意森林的多尺度管界

对 $1\le r\le R$ 写 $L_R(r)=(R/r)^3 A_{Cr}/A_R$，其中 $C$ 取充分大的固定几何常数。在四个有序端点上取任一简单无圈图 $D$，每条边 $e=ij$ 各给半径 $1\le r_e\le R$。则
$$
 \mathbb P_R\{ |x_i-x_j|\le r_e\ \text{对每条 }e\in D\}
       \le C'\prod_{e\in D} L_R(r_e)^{1/3}.                              \tag{1}
$$
单边及两条不交边是此前的管界。两条相邻边交换其非公共端后可设 $r\le s$。以格宽 $r$ 的格盒对公共端分区，将其所在小盒扩大为 $I$ 以容纳距离 $r$ 的第二端。以格宽 $s$ 的盒定位公共端，扩大为 $J$ 以容纳 $I$ 及距公共端 $s$ 的第三端；可在两级均取二幂宽，或让每枚细盒只归给有界多个粗盒。所有指标同大盒相交。写 $F=M_R$，并简记 $I,J$ 为相应自旋和。对固定两枚非负槽，另两槽是半正定二次型。由此及原两源插值得
$$
 B(I^2,J,F)\le[B(I^2,J^2)B(I^2,F^2)]^{1/2}
 \le [B(I^4)B(I,J^3)B(I,F^3)]^{1/3} .                                \tag{2}
$$
第二步用 $B(I^2,Z^2)\le B(I^4)^{1/3}B(I,Z^3)^{2/3}$。对细盒求和，三个因子的和依次至多为 $C(R/r)^3A_{Cr}$、$C(R/s)^3A_{Cs}$、$C A_R$；中间因子用同一粗盒内的细盒有界重叠及 $I\subset J$。求和 Hölder 即给 (1)。

三条边必为生成树。按半径排序 $r\le s\le t$，四个端点全部落在一枚直径 $O(t)$ 的盒里；取 $O((R/t)^3)$ 枚这种盒覆盖。对每枚盒用前两条边的局部估计，两条边可相邻亦可不交。每盒贡献至多
$$
 C A_{Ct}^{1/3}[(t/r)^3 A_{Cr}]^{1/3}[(t/s)^3A_{Cs}]^{1/3}.
$$
乘盒数、除 $A_R$ 后恰为三条边的 (1)。证明中不同固定倍率的 $A_{Cr}$ 可统一，因为大盒的有限平移覆盖与四槽 Hölder 给固定倍数可比。这个证明没有把条件于一枚端点的其余端点视作独立。

## 直接记录磁边与接通质量的乘积

令 $T_R=A_R\chi_R^3$，$\lambda=\limsup_{R\to\infty}\log T_R/\log R$。若 $12<\omega<\lambda$，取 $2^n$ 使 $\log_2 T_{2^n}-\omega n$ 达到此前的最大值。沿实现 $\lambda$ 的二幂前缀这样的 $n$ 占固定正比例，因 $T$ 单调、二倍比有统一上界，运行最大值每步至多增加定常数。在这些 $R$ 上，$T_{Cr}/T_R\le C_\omega(r/R)^\omega$，对 $1\le r\le R$ 同时有效；固定相邻实倍率也继承此式及以下估计。

把每条边限制在 $|x_i-x_j|\asymp r_e$ 的壳，最内层取 $|x_i-x_j|\le1$。MMS 的轴向上盖及内接球下盖给 $C_R\le C(R/r_e)^3\chi_{Cr_e}/\chi_R$。和 (1) 合用，每条边的费用至多
$$
 C (R/r_e)^4(T_{Cr_e}/T_R)^{1/3}
            \le C_\omega(r_e/R)^{\omega/3-4} .                         \tag{3}
$$
所以对每个森林 $D$，$R^{-1}\le e_{ij}\le1$，$\tau=\omega/3-4>0$，有
$$
 E_R\prod_{ij\in D}\!\left[ C_R(x_i,x_j)
         {\bf1}_{|x_i-x_j|\le e_{ij}R}\right]
           \le C_\omega\prod_{ij\in D}e_{ij}^{\tau}.                   \tag{4}
$$
这里对各边半径独立作二进求和。对部分边以大盒直径作上限同样成立，故在任一指定边的短管中，整棵树的磁权积分也趋零。(4) 同时适于链、星及两条共享同一端点的边。同一对上的两条平行边形成圈，不在 (1) 之内。两个与四端分离的重叠位置之间的真空平方收缩仍有自己的费用。[临界平方的真空接触](../../critical-3d-ising-lorentzian/work/critical-square-vacuum-contact.md)

## 原格中可用的指数

写 $P=\limsup\log\chi_R/\log R\in[3/2,2]$。原单自旋下界 $A_R\ge cR^3\chi_R^3$ 给 $\lambda\ge3+6P$。因此 $P>3/2$ 时，任何 $0<\tau<2P-3$ 都适用于一批正上对数密度的实际尺度，无需反泡输入。

若采用仓内尚待独立复核的反泡下界 $d_R\gtrsim\chi_R^2/(R^3 B_R)$，其中 $B_R=\sum_{Q_R}G^2$，则
$$
 \limsup \frac{\log A_R}{\log R}=6+2P,\qquad \lambda=6+5P .           \tag{5}
$$
确实，MMS 给 $B_R\le C\sum_{2^j\le 2R}2^{-3j}\chi_{2^j}^2$。对任意 $\delta>0$ 代入 $\chi_r\le C_\delta r^{P+\delta}$，得到 $B_R\le R^{2P-3+o(1)}$（指数上界意义）。沿任一实现 $P$ 的前缀末端，反泡与 $d_R\le2$ 夹出 $\log d_R=o(\log R)$。再用 $A_R\asymp d_R R^6\chi_R^2$ 即取到 (5) 的两个上界；总上界由 $d_R\le2$ 给出。因此 (4) 中任意 $\tau<5P/3-2$ 都能在这些前缀上的正比例尺度使用。[反泡估计及状态](susceptibility-power-bound.md)

特别地，$P=3/2$ 时已有 $1\le B_R\le R^{o(1)}$。写 $q(k)=G(ke_1)$。Duminil-Copin–Panis 定理 1.3 的临界下界中，分母第一项 $\chi_{4R}\le C R^{3/2}\sqrt{B_{4R}}$；第二项 $R\sum_{k\le4R}(k+2)q(k)\le C R^{3/2}\sqrt{B_{CR}}$，因为 MMS 的内球下盖与二进分壳给 $\sum_{k\le4R}(k+2)^2q(k)^2\le C B_{CR}$，再作 Cauchy–Schwarz。因而 $\chi_R\gtrsim R^3q(\lfloor R\rfloor)\gtrsim R^{3/2}/\sqrt{B_{CR}}$，这给 $\chi_R=R^{3/2+o(1)}$ 于**全部**实半径。所采用的反泡再给 $d_R=R^{o(1)}$，故 $A_R=R^{9+o(1)}$、$T_R=R^{27/2+o(1)}$ 于全部半径。于是任意 $0<\tau<1/2$ 的 (4) 在每个足够长的前缀都占正比例。这里允许二点切线随尺度改变，所选的是原端点及原磁边乘积的可积性。该结论没有证明四点形状沿所有尺度收敛。[Duminil-Copin–Panis，定理 1.3](https://arxiv.org/html/2404.05700v2) · [临界下界与磁化率的连接](recurrent-interacting-field.md#两个高斯端点占据全部平稳质量的特例)
