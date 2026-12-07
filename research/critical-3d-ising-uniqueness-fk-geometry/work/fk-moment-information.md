# 从无色 FK 标记的单个整数读数判定尺度信息

固定一扇有内部的有界窗 $D$、常数标记率 $m>0$ 和实探针 $f\in C_c^\infty(\operatorname{int}D)$。给定半径 $r$ 的格点窗，在每站放强度 $m b_r$ 的独立 Poisson 标记，各观察窗用独立云，共用同一原 FK 几何。只保留同一原簇中至少两枚标记的无色组和组内位置。每窗平均保留点数以及全部固定阶矩对格距一致有界。[原标记矩界](paired-mark-window.md)

取任意偶数 $k\ge2$。在一个窗中，从记录中有序选 $k$ 个互异编号，保留每个选中组均出现偶数次的选法，把其相对坐标的 $f$ 值相乘。对选法求和后除以 $m^k$ 得 $Y_{r,z}$，$z$ 为窗中心。置 $a(r)=\mathbb E X_{1/r}(f)^k$。在上层半径 $R$ 下，令 $r=sR$，$0<s\ll1$，在边长 $R$ 的固定格盒内的规则网格上取 $M^3$ 个中心（取最近整数），其中 $M=\lceil s^{-2/3}\rceil$。取 $R$ 对 $s$ 充分大，记录单个整数
\[
 J_{R,s}=\Big\lfloor s^{-1}\,\operatorname{clip}_{[-H,H]}
                      \big(M^{-3}\textstyle\sum_zY_{sR,z}\big)\Big\rfloor ,
 \qquad H>1+\sup_{r\ \rm large}|a(r)|.
\]
$H$ 可由正包络 Wick 矩界给出。只需按 $b_{sR}$ 确定云强度，读取约 $s^{-2}$ 扇分划，不用给簇着色，也不需要查询不同观察窗之间的连通。实际保留的总标记数期望为 $O(s^{-2})$。

对 $R\ge T$ 的实半径选任意有限先验，标签是所选半径，输出是 $J_{R,s}$。令 $I_s$ 为这些先验所能给出的互信息之上确界在 $T\to\infty$ 的极限，以自然对数计；上确界随 $T$ 单调递减。给 $\Delta=\limsup_{r\to\infty}a(r)-\liminf_{r\to\infty}a(r)$。有
\[
 \begin{array}{ll}
 \Delta=0: & I_s\le C_{f,k,m,D},\\
 \Delta>0: & \log(1/s)-C_{f,k,m,D,\Delta}\le I_s\le\log(1/s)+C_H .
 \end{array}                                                                  \tag{1}
\]
原场全实尺度唯一，**当且仅当**在任一固定球内部的可数稠密探针族及各偶数 $k$ 上，每个这样的原 FK 整数读数满足 $\liminf_{s\downarrow0}I_s/\log(1/s)<1$。唯一时各固定探针和阶数甚至有有界信息。任一对不同的场切线必在这个固定球中的某个重复槽偶矩上分开，由[局部磁矩识别](paired-mark-window.md)、矩确定性和极化得到。故 (1) 给真正磁场唯一性的双向判据，允许同一磁场有不止一种完整簇几何描述。

## 两个原偶矩之间的两次跨窗配对

对非负格点包络 $h,h'$，记 $H_h=\mathbb E X(h)^2$、$K=\mathbb EX(h)X(h')$，这里 $X(h)=\sum h_x\sigma_x$。对 $p,q\ge1$ 及模被 $h,h'$ 控制的源，两个条件颜色偶矩的 FK 协方差满足
\[
 |\operatorname{Cov}_{\rm FK}(\mathbb E_{\rm col} X(f)^{2p},
                    \mathbb E_{\rm col} X(g)^{2q})|
     \le C_{p,q} H_h^{p-1}H_{h'}^{q-1}K^2 .                                  \tag{2}
\]
同一上界也控制直接使用原自旋的两个偶矩的协方差。关键是无论阶数多高，都须有两次跨窗配对。

具体地令 $A,B$ 为两个偶长度的标号位置列（各自和彼此均可有重合），$\sigma_A$ 表示自旋乘积。给定簇时该乘积的颜色均值是每簇均收到偶数个 $A$ 端点的指示量，记为 $F_A$。它随键的添加递增。且逐样本 $F_{A\cup B}-F_AF_B\ge0$，此处并按标号计数。故
\[
 0\le\operatorname{Cov}_{\rm FK}(F_A,F_B)
 \le\langle\sigma_A\sigma_B\rangle-\langle\sigma_A\rangle\langle\sigma_B\rangle
 \le\sum_{a\in A,\,b\in B}G(a,b)\,
                 \langle\sigma_{A\setminus a}\sigma_{B\setminus b}\rangle .    \tag{3}
\]
最后一步可直接在零场有限自由图用流切换。以第一流源为全部端点模二、第二流无源的双流权重求和（归一于两个零源配分函数），截断关联正是有连通分量收到奇数个 $B$ 端点的那部分权重。该分量也收到奇数个 $A$ 端点，故含某个相连的 $a,b$。对所有这些对取并集界，再把 $a,b$ 的源切换到第二流，即得到右端的乘积；$a=b$ 时两源相消、$G(a,a)=1$，同式有效。自由耗尽给无限图。(3) 的双流事件亦见[Ott 与 Velenik，随机流与偶关联](https://www.unige.ch/~velenik/papers/OV19.pdf)。

余下的两列各有奇数个槽，Wick 上盖的每个配对至少还有一对跨窗。逐槽按正包络求和，这一对和 (3) 已取出的那一对各给 $K$；其余配对按自方差或 $K\le\sqrt{H_hH_{h'}}$ 支付。先对逐项协方差取绝对值允许带符号源，得到 (2)。同理可用不同槽源。当 $p=q=1$ 时由[偶磁观测的平方窗公式](even-window-correlation.md)可取更精确的常数。

## 网格误差及信息

[Poisson 阶乘矩](paired-mark-window.md)给 $\mathbb E[Y_{r,z}\mid\omega]=\mathbb E_{\rm col}[X_{1/r,z}(f)^k\mid\omega]$：只要各簇被选偶数次，删去未配对标记不会漏掉任何选法。给定键，不同云的记录独立，故不同中心的协方差由 (2) 控制。单个中心的二阶矩由保留标数的 $2k$ 阶矩给出。用[原格平移红外估计](fk-response-law.md)，两个中心相距 $d$ 的正包络有 $K\le C\min(1,r/d)$，包络自方差一致有界。写 $T_{R,s}=M^{-3}\sum_zY_{sR,z}$，则
\[
 \mathbb E T_{R,s}=a(sR),\qquad
 \mathbb E|T_{R,s}-a(sR)|^2\le C(M^{-3}+s^2)\le C's^2 .                      \tag{4}
\]
因为在三个维度按网格距离求和，非对角项均值为 $O(s^2)$。固定 $s$ 后半径可任意大，中心取整带来的距离因子一致有界。截断到 $[-H,H]$ 只会减少到真实均值的距离。因此 $J_{R,s}-a(sR)/s$ 的二阶矩一致有界。

若 $a(r)\to a_*$，对每个固定 $s$ 取 $T$ 足够大，使所有 $R\ge T$ 满足 $|a(sR)-a_*|\le s$。对任何先验，整数 $J_{R,s}-\lfloor a_*/s\rfloor$ 的二阶矩均有同一常数上界，故其熵有界（与离散高斯权重比较）。这给第一行。若 $\Delta>0$，$a(r)$ 关于实半径连续，任意充分晚的尾都穿过上下极限之间同一个长度 $\Delta/2$ 的闭区间。对其中的每个整数倍 $si$ 选一个 $sR\ge sT$ 使 $a(sR)=si$。在这些半径上给均匀先验，$\mathbb E|J_{R,s}-i|^2\le C$，从而 $H(i\mid J_{R,s})\le H(i-J_{R,s})\le C$，$H(i)=\log(1/s)+O_\Delta(1)$。输出字母数给相反上界。这完成 (1)。其中先取全部充分大原半径，再缩小窗与大盒的比例。跨尺度原 FK 律是否满足有界信息分支仍待证明。
