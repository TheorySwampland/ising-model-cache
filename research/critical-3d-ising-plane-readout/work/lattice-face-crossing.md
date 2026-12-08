# 两张实际格面间不同 FK 簇数的有限尺度下界

在三维最近邻精确临界无限自由态，取边长 $R$ 的两张平行格点方片 $P,P'$，切向位置相同，法向相隔 $m$ 个格步，$1\le m\le R$。在一张普通无色 FK 图上，记 $a_C=|C\cap P|,\ b_C=|C\cap P'|$。设 $N_{R,m}$ 为 $a_C b_C>0$ 的不同簇数。置
\[
 A(r)=1+\sum_{k=1}^{\lfloor r\rfloor} k\,G(0,k e_1),\qquad
 L_j=\min_{|\mathcal F|\le j}\sum_{C\notin\mathcal F}a_C b_C .
\]
允许看完原图后任意删去 $j$ 枚簇。对整数 $j\ge0$ 和实数 $e\ge0$ 有
\[
 \Pr\{L_j\le e R^2 A(R)\}
       \le C\min\{1,\sqrt{(j+1)[A(m)/A(R)+e]}\}.                     \tag{1}
\]
取 $e=0$ 得到 $\Pr(N_{R,m}\le j)$ 的上界。进一步，只计在两片围成的棱柱内确有一条开路从一面通到另一面的整簇，(1) 对这个更小的簇数及其剩余权仍成立。各簇的不同性在整个无限体积原图中判定。$R^2 A(R)$ 与单面总磁化的实际方差同阶。(1) 对一般宽度使用仓内原二点的逐点 Yukawa 余项估计。下面另给纪录宽上只用原格一阶梯度的推导。

## 从单面磁化到不同的整簇

记 $q(k)=G(0,k e_1)$。MMS 给 $G(0,x)\le q(|x|_\infty)$ 及 $G(0,x)\ge q(|x|_1)$。因此单面边长 $l$ 的方片总磁化方差与 $l^2 A(l)$ 同阶：上界逐圈计数；下界以中心半片为起点，计入格距至多 $l/4$ 的位移，得 $c l^2 A(l/8)$。$q$ 递减保证 $A(l/8)\asymp A(l)$，小 $l$ 取同点项。并有
\[
             A(R)/A(l)\le C R/l\qquad (1\le l\le R).                 \tag{2}
\]
事实上滑动红外给 $\chi_r\le C(r/l)^2\chi_l$ 于 $r\ge l$，盒内下盖给 $q(r)\le C\chi_r/r^3$，而壳上界给 $\chi_l\le C l A(l)$。对 $l<r\le R$ 将 $r q(r)\le C A(l)/l$ 求和即得。[原轴谱与滑动红外界](../../critical-3d-ising-uniqueness-source-flow/work/scale-averaged-fourth-response.md)

在 $P$ 内铺 $n\asymp(R/l)^2$ 个互不相交的边长 $l$ 小方片，$1\le l\le R/4$，镜像处取同样的片。$X_i,Y_i$ 是一对小片上的原自旋总和。写 $a_{i,C},b_{i,C}$ 为簇在小片上的站数。置 $V=\sum_i |X_i|,\ Q=\sum_C a_C^2$。正窗的四矩上盖给 $E|X_i|\ge (EX_i^2/3)^{1/2}$，故 $EV\ge c (R^2/l)\sqrt{A(l)}$。又 $EQ\le C R^2A(R)$ 且 $\operatorname{Var}V\le C R^2A(R)$。后一式使用原自旋的正关联：对 $X_i,X_k$ 的上水平指示，其协方差非负，将绝对值函数的导数置于两重积分再取绝对值，给 $|\operatorname{Cov}(|X_i|,|X_k|)|\le\operatorname{Cov}(X_i,X_k)$。这些估计与[相接体窗的变差证明](distinct-layer-cluster.md)使用同一份原簇颜色。

下面用两张实际格面的差异量
\[
 D_m(R)=\sum_{|v|_\infty\le R,\ v\in\mathbb Z^2}
                   |G((v,0))-G((v,m))|.
\]
给定原 FK 图，各簇颜色为独立公平号，故
\[
 E\sum_C(a_{i,C}-b_{i,C})^2=E(X_i-Y_i)^2\le2l^2D_m(R).
\]
取达到 $L_j$ 的簇表，给定图仍可自由着色。在事件 $L_j\le eR^2 A(R)$ 上，这些被选簇对 $V$ 的贡献至多 $\sqrt{jQ}$。对其余簇，用 $a_{i,C}^2\le(a_{i,C}-b_{i,C})^2+2a_{i,C}b_{i,C}$，先按颜色作条件均方估计，再对 $i$ 用 Minkowski。由于小片不交，$\sum_i\sum_{C\ \mathrm{余}}a_{i,C}b_{i,C}\le L_j$；它们对 $V$ 的总贡献限制在该事件后的 $L^2$ 范数不超过
\[
           Cn l\sqrt{D_m(R)}+\sqrt{2n e R^2 A(R)}.
\]
用 $EV/2$ 划分 $V$ 的下尾及上述贡献的上尾，Chebyshev 给
\[
 \Pr\{L_j\le eR^2 A(R)\}
 \le C\left[(j+1)(l/R)^2\frac{A(R)}{A(l)}
                +\frac{D_m(R)+e A(R)}{A(l)}\right].                  \tag{3}
\]

## 两个格层的二点差

有 $D_m(R)\le C A(m)$。用原格逐点展开 $G(x)=K(|x|)+E(x)$，其中 $K(r)=H(r)/(4\pi r)$、$H(r)=\int e^{-r t}d\rho(t)$ 为正测度的 Laplace 变换，$G(x)\asymp K(|x|)$ 对大半径一致成立，且 $|\nabla_d E(x)|\le C|x|^{-3}$。[逐点 Yukawa 展开 (1) 及相对误差](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)

在 $|v|_\infty\le2m$ 两项用 MMS 求和至多 $C A(m)$。在其外，沿法向求和余项差的绝对值，每站费用至多 $C m/|v|^3$，全部格点费用 $O(1)$。正径向部分用 $-K'(r)\le C H(r/2)/r^2$，它来自 $u e^{-u}\le C e^{-u/2}$。半径增量不超过 $m^2/(2r)$，故每站的差至多 $C m^2 H(r/2)/r^3$。用 $H$ 单调及格圈计数，费用至多 $C m H(m)$，由 $G(0,k e_1)\asymp H(k)/k$ 及 $1\le k\le m$ 求和可知至多 $C A(m)$。这给出 (3) 中所需的格层差，无须两维格层分别可求和。

将此估计与 (2) 代入 (3)，右边至多是 $C[(j+1)l/R+(R/l)(A(m)/A(R)+e)]$。令 $l$ 取 $R\sqrt{[A(m)/A(R)+e]/(j+1)}$ 附近的整数即得 (1)。如所得上盖已超过固定小常数，可直接用概率至多一。余下情形中 $A(R)\le C R$ 及 $A(m)\ge1$ 保证向上取整只付固定因子；必要时将 $l$ 截在 $R/4$。

## 将开路留在原来的棱柱内

令 $\mathcal T$ 为至少有一条开路在 $P\times[0,m]$ 内连接上下两面的全空间簇，水平投影把 $P$ 视为平面方形。置 $L_j^{\rm in}=\min_{|\mathcal F|\le j}\sum_{C\in\mathcal T\setminus\mathcal F}a_C b_C$，$N^{\rm in}=|\mathcal T|$。则 (1) 左端可换成 $\Pr\{L_j^{\rm in}\le e R^2 A(R)\}$；$e=0$ 恰是 $N^{\rm in}\le j$。权 $a_Cb_C$ 给这枚真正穿过棱柱的全簇计两面站对。每枚被计簇至少有一条棱柱内的开路，计权的其它站对仍可通过棱柱外连接。

取 $m\le R/C_0$，在原方形中心一块小固定比例的方形上铺同样的小片。取边长与 $R$ 成固定比例的一枚立方盒 $D$，中心在两层中间，水平投影含小片且在 $P$ 内，小片离六个盒面有 $cR$ 间隔。对于两个位于上下小片的站 $x,y$，原态中两点全格相连而没有盒内开路的概率至多
\[
 G(x-y)-G_D^{\rm free}(x,y)\le C h_R .
\]
第一步由原图在盒内的 FK 边律支配自由盒；第二步是[自由盒的逐点反射估计 (4)](../../critical-3d-ising-uniqueness-fk-geometry/work/free-box-screen.md)，在其中将源区取为半径 $R/C_0$ 的内盒，用固定倍径磁化率比较。倘若确有盒内路，取它首次到达上面之前最后一次离开下面的子段：因原格键最近邻，法向坐标全在 $[0,m]$，横向全在 $P$。这段路就在所指定的棱柱内。因此对每个内区小片有
\[
 E\sum_{C\notin\mathcal T} a_{i,C}b_{i,C}\le C l^4 h_R.
\]

在 $L_j^{\rm in}\le eR^2 A(R)$ 事件上只从 $\mathcal T$ 中选最大的 $j$ 枚簇。未选簇的交叉权分成两项：$\mathcal T$ 内部的剩余总权至多 $eR^2A(R)$，其外在各小片的交叉权具有刚得的期望上盖。对各项按前文取条件均方根，前一次界中的右侧只需增加 $C n l^2\sqrt{h_R}$。其平方除以 $(EV)^2$ 至多为 $C l^2h_R/A(l)\le C(l/R)^2 A(R)/A(l)$，已包括在 (3) 的第一项中；最后一步由 $\chi_R\le C R A(R)$。中心铺片的固定面积比例只改变常数；若最优 $l$ 大于该片的固定比例半宽，则所需概率上盖已有固定正下界，可用平凡估计。$m>R/C_0$ 时 (2) 给 $A(m)/A(R)\ge c/C_0$，也可这样处理。这证明了棱柱内的加强式。已有[薄棱柱自由穿越定理](../../critical-3d-ising-stress-renormalization/work/free-interface-crossing.md)对顶点不交路径给出更多条数；这里同时控制这些路径在全格 FK 图中是否属于不同的簇。

## 同一列逆对数四端见证宽上的格面穿越

在[轴向纪录宽](record-scale-pairing.md)上有 $q(r)\le C b_n (1+r)^{-3/2}$ 对全部 $1\le r\le R=2^n$ 成立，$b_n=R^{3/2}q(R)$。因 $A(R)\ge cR^2q(R)$，(1) 给
\[
    \Pr\{N_{R,m}\le j\}\le
              C\min\{1,\sqrt{j+1}\,(m/R)^{1/4}\}.                    \tag{4}
\]
特别是对任何与这些宽度同时选择的整数 $m=m(R)=o(R)$ 及 $j=o(\sqrt{R/m})$，属于不同全空间簇的棱柱内穿越多于 $j$ 条的概率趋于一。单次联合极限允许 $m$ 随 $R$ 发散。在同时保留原磁权时，用 (4) 右侧的 $C\sqrt{(j+1)[(m/R)^{1/2}+e]}$ 即可估计 (1) 的事件。

在这同一批宽上也可绕过一般宽的 Yukawa 余项。上述轴估计直接给 $D_m(R)\le C b_n\sqrt m$：近区逐圈求和，远区每一法向格步的原梯度至多 $C q(\lfloor c|v|\rfloor)/|v|\le C b_n |v|^{-5/2}$，将 $m$ 步之和对 $m<|v|\le C R$ 的二维圈求和即得。该原梯度界由所引证明的 (5.49)–(5.50) 取最大坐标方向得到，使用 $q(n)\log[2q(\lfloor n/2\rfloor)/q(n)]\le C q(\lfloor n/2\rfloor)$，有限格偏移由选小 $c$ 吸收。[格差估计及 MMS，Aizenman–Duminil-Copin](https://arxiv.org/html/1912.07973v4#S5.SS5) 与 $A(R)\ge c b_n\sqrt R$ 合用，(2)、(3) 同样推出 (4)。在[按平方泡抽取的宽度](bubble-weighted-pairing.md)上，内区指数可取任意 $\alpha=3/2+\xi<2$，代入给 $A(m)/A(R)\le C(m/R)^{2-\alpha}$。因此在那里也允许 $m$ 与 $R$ 同时变化。

这些不同簇的估计不区分原电流奇边的四端配对。在 $m/R$ 固定的原镜像窗中，仍需估计原权下改变配对的概率，才能使四阶缺口具有正常数下界。
