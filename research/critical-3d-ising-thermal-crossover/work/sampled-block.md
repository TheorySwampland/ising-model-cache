# 抽样观测给出的有源流簇体积下尾

在三维高温原模型中按 $G(0,b)/\chi$ 抽端点 $b$，抽两份独立零场整数流，源分别为 $\{0\}\triangle\{b\}$ 和空集。$C$ 为两流并图中含原点的完整分量。将格点分成边长 $l$ 的不交立方块，再独立均匀平移分块的原点模 $l$。令 $N_l(C)$ 是被 $C$ 碰到的不同块数，置
$$
 \bar\chi_l=l^{-3}\operatorname{Var}_\beta
       \Big(\sum_{i\in[1,l]^3}\sigma_i\Big),\qquad m_l=\chi/\bar\chi_l .
$$
块方差使用相同温度的全格自由态。对每个 $l\ge1$、$t>0$ 均有
$$
 \mathbb E_* e^{-tN_l(C)}\le\frac1{1+(e^t-1)m_l},\qquad
 \Pr_*\{N_l(C)\le \delta m_l\}\le e\delta\quad(0<\delta\le1).       \tag{1}
$$
右边的变换恰为均值 $m_l$、支撑从一开始的几何分布的 Laplace 变换。$l=1$ 时 $N_l=|C|$、$m_l=\chi$。虽然 $\mathbb E_*|C|=\chi$，(1) 还控制体积落在远低于均值处的概率。例如任意 $0<s<1$ 都有 $\sup_{\beta<\beta_c}\mathbb E_*(\chi/|C|)^s\le1+es/(1-s)$。当 $\bar\chi_l=o(\chi)$，(1) 迫使有源簇以趋一概率访问发散多个不同的 $l$ 块。直接使用其最远端点只能给出距离。

## 从观测自旋预测未钉扎磁化

先在有限自由图 $J$ 上固定非负且非零的源 $w$，$S=\sum w_a\sigma_a$、$V=\operatorname{Var}(S)$。在零场按照 $w_aw_bG_J(a,b)/V$ 抽两个有序端点，$C$ 是上述以 $a,b$ 为源的分量。将顶点任意划分为不交的观察块 $B$，令 $S_B=\sum_{a\in B}w_a\sigma_a$、$W=\sum_B\operatorname{Var}(S_B)$。每块独立以概率 $p$ 入选，$P$ 为所有入选块的并集。给定 $P$，观察原平衡自旋 $\eta=\sigma_P$。有
$$
 V\,\mathbb E_*[(1-p)^{N(C)}]
 \le\mathbb E\operatorname{Var}(S\mid P,\eta)
 \le V\,\frac{(1-p)W}{(1-p)W+pV}.                                  \tag{2}
$$
$N(C)$ 是分割中 $C$ 所碰的块数。左端先对固定 $P$ 用[混合标号的分量公式 (6)–(7)](current-deletion.md)：在 $C\cap P=\varnothing$ 时，删簇前后自旋边缘概率比的平方对原平衡标号的平均至少为一。按非负的两根权求和，再抽观察块，即得左侧。

右侧可用观测量 $Y=\sum_{B\text{ 入选}} S_B$ 的一个线性函数预测 $S$。在自旋与抽块的联合律中，
$$
 \operatorname{Cov}(S,Y)=pV,\qquad
 \operatorname{Var}Y=p^2V+p(1-p)W .
$$
最小化 $\mathbb E(S-cY)^2$ 即得 (2)，因为条件均值能够使用全部观测记录。更具体地，以 $c=V/[pV+(1-p)W]$ 代回，两端之差恰为以下两项之和：
$$
 \mathbb E(\mathbb E[S\mid P,\eta]-cY)^2+
 V\,\mathbb E_{*,P}\!\left[1_{C\cap P=\varnothing}
    d_{\chi^2}(\mu_P^{\setminus C}\Vert\mu_P)\right].
$$
这里 $\mu_P$ 为原零场的标号律，$\mu_P^{\setminus C}$ 是删簇图上的同一边缘。这同时保留观察信息超出线性预测的部分和删簇改变标号概率的部分。

取固定高温，在全格态中先只测 $w=1_{[1,L]^3}$，$L$ 为 $l$ 的倍数。其支撑分割为对齐的 $l$ 块，只对这些块抽样；式 (2) 左侧只数碰到的受测块。先耗尽宿主图，前稿的有限根、有限 $P$ 分量公式适用。此时 $W=L^3\bar\chi_l$，$V/L^3\to\chi$。为看清左侧的极限，先把第一根均匀放在源盒，第二根以其为原点按 $G/\chi$ 取位移，再以第二根也在源盒为条件。这正是 (2) 的根律；条件事件概率为 $V/(L^3\chi)\to1$。移到第一根后，分块相位均匀。高温时 $C$ 几乎必然有限（$\mathbb E_* |C|=\chi$）；先截簇半径再忽略源盒的相对边层，恢复全格的 $N_l(C)$。令 $p=1-e^{-t}$ 得 (1) 首式。对 $t=(\delta m_l)^{-1}$ 用 Markov 及 $e^t-1\ge t$，得到第二式。负矩界由积分这个下尾得到。每个温度、每个块宽均先完成空间极限，所得常数一致。

## 多数流簇的实际删除代价

记 $\mathcal V(C)=\sum_{ij}(G(i,j)-G^{\setminus C}(i,j))$，$B=1+\sum G^2$、$b=\chi'(\beta)/3$。在充分接近临界的高温区，有温度一致的常数 $c,C>0$，使
$$
 \Pr_*\!\left\{\mathcal V(C)<c\delta^3\frac{b^2}{\chi B}\right\}
                      \le C\delta\qquad (0<\delta<1).                 \tag{3}
$$
用 (1) 取 $l=1$，除去概率至多 $e\delta$ 的事件 $|C|<\delta\chi$。以 $C$ 中每个点发出一条同向最近邻键作为测试边，记它们在[热导数插值的二次型](thermal-deletion.md)中的总能量为 $J(C)$。两访上盖及平移后的泡图 Cauchy–Schwarz 给 $\mathbb E_*J(C)\le C_0\chi B$，故除去概率至多 $\delta$ 后还有 $J(C)\le C_0\chi B/\delta$。取所有测试边等权，从全耦合降下 $t=c_0\delta^2 b/(\chi^2 B)$。$b\le 2\chi^2$，$c_0$ 可统一选到使 $t\le\beta$。一次增益 $t b|C|$ 与余项 $t^2\chi^2 J(C)$ 给出 (3)。这把同温下界推到任意指定的高概率；相对于入口的目标单位 $r^3u_r^2/\chi$，比例 $b^2/(B r^3u_r^2)$ 仍需估计。

这个几何截取也能针对承担四阶响应的簇。令 $\Pr_{\mathcal V}$ 表示以 $\mathcal V(C)/\mathbb E_*\mathcal V(C)$ 重加权，$M=3\chi D_6/(10D^2)$。利用 $\mathbb E_*\mathcal V^2\le D_6/(12\chi)$ 和 Cauchy–Schwarz，(1) 给
$$
 \Pr_{\mathcal V}\{N_l(C)\le\delta m_l\}\le C\sqrt{M\delta}.
$$
再由[混合占据恒等式 (7)–(8)](thermal-deletion.md)，同一律下 $\Pr_{\mathcal V}(|C|>K\chi)\le 2/K$。在平方边际分支，任意固定 $0<\theta<1$、$\epsilon>0$，取 $l=\lfloor r^\theta\rfloor$。$\bar\chi_l\le u_l\le r^{3\theta/2+o(1)}$、$\chi=r^{3/2+o(1)}$ 且 $M=r^{o(1)}$。故对任意固定 $K$，至少 $1-2/K-o(1)$ 的**实际四阶响应**由同时满足
$$
    |C|\le K\chi,\qquad
    N_l(C)\ge r^{\frac32(1-\theta)-\epsilon}
$$
的簇承担。所取 $l$ 块的相位仍均匀随机。这给出各个中间尺度的空间分布约束，允许总振幅 $A$ 趋零。
