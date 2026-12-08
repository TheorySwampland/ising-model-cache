# 两个独立原点簇的公共体积

在三维最近邻精确临界零场的无限自由态，独立抽两份 FK–Ising 图，原点簇各记 $C_i$，$N_i=|C_i|$、$T_i=\max_{x\in C_i}|x|_\infty$。取
$$
 O=|C_1\cap C_2|,\qquad O_R=|C_1\cap C_2\cap Q_R|,\qquad
 Q_R=[-R,R]^3\cap\mathbb Z^3 .
$$
$O$ 数两份图各自从原点可达的共同站点。两条路径可以不同。写 $\chi_R=\sum_{Q_R}G$、$B_R=\sum_{Q_R}G^2$，于是 $EO_R=B_R$。这也是[重叠场球质量](../../critical-3d-ising-uniqueness-fk-geometry/work/overlap-field-selection.md)的未归一读数。下文直接研究有限的随机整数 $O$ 自身。

阶段目标有一个零场几何判据：
$$
 p_*<3/2\quad\Longleftrightarrow\quad
           EO^s=\infty\ \text{对某个 }0<s<1.                            \tag{1}
$$
如果 $p_*<3/2$，则所有 $p_* /(3-p_*)<s<1$ 都满足右式。若 $p_*=3/2$，则有更强的全尺度形状。给定两图，从公共站点中均匀抽取 $Z$。此时
$$
 \Pr(O>m)=m^{-1+o(1)}.                                                   \tag{2}
$$
且对每个 $\epsilon>0$，给定 $O>m$，下面的事件同时成立，概率至少为 $1-O_\epsilon(m^{-c_\epsilon})$，其中 $c_\epsilon>0$：
$$
 \begin{gathered}
 m^{2/3-\epsilon}\le |Z|_\infty\le\min(T_1,T_2)
       \le\max(T_1,T_2)\le m^{2/3+\epsilon},\\
 m^{3/2-\epsilon}\le N_i\le m^{3/2+\epsilon},\qquad i=1,2 .              \tag{3}
 \end{gathered}
$$
(2) 的全尺度下盖和 (3) 使用仓内[磁化四阶累积量的反泡下界](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)。判据 (1) 可单独由下述矩估计与[端点的单根簇指数](cluster-tail.md)推出。

## 用交集的实际矩检验严格指数

每份图的完整簇在 $Q_R$ 上诱导一个分划，取两分划的所有非空交集，记体积为 $n_{CD}=|Q_R\cap C\cap D|$。有
$$
 V_2=E\sum_{C,D}n_{CD}^2=\sum_{x,y\in Q_R}G(x-y)^2\asymp R^3 B_R .
$$
固定倍数的 $\chi,B$ 比较来自 MMS、内接 $\ell^1$ 球及立方壳计数。对每个整数 $k\ge1$，
$$
 E\sum_{C,D} n_{CD}^{2k}\le[(2k-1)!!]^2 V_2^k .                       \tag{4}
$$
确实，展开左端后是每个 $2k$ 元组在单图同簇概率的平方。该概率至多为对应偶自旋矩，因为此矩等于所有簇都含偶数个标号的概率。原 Ising 的配对上盖再给配对乘积之和。对配对和的平方用 Cauchy–Schwarz，然后对全部标号求和，每个平方配对都恰给 $V_2^k$。重复标号也适用。单份图相应只有一个 $(2k-1)!!$。[原磁矩配对及双副本矩界](../../critical-3d-ising-uniqueness-fk-geometry/work/overlap-field-selection.md)

取 $k=2$、$b=\sqrt{18V_2}$。$n_{CD}>b$ 的平方质量贡献至多 $9V_2^2/b^2$。在其余块内逐站分派 $n_{CD}$，它至多为该站完整公共体积与 $b$ 的较小者。因而
$$
 E(O\wedge b)\ge cB_R,\qquad b\asymp\sqrt{R^3 B_R}.                    \tag{5}
$$
若 $EO^s<\infty$、$0<s<1$，则 $E(O\wedge b)\le b^{1-s} EO^s$，解出 $B_R\le C_s R^{3(1-s)/(1+s)}$。由 $R^3q(R)^2\le C B_R$，必有 $p_*\ge 3s/(1+s)$。这证明 (1) 的正向及所述指数区间。反过来若 $p_*=3/2$，原二点有 $G(x)=|x|^{-3/2+o(1)}$，$B_R=R^{o(1)}$，且 $\Pr(N_i>r)=r^{-1/3+o(1)}$。在 $R=\lceil m^2\rceil$，若某公共点在盒外，两簇各有至少 $R$ 个站。独立性给
$$
 \Pr(O>m)\le B_R/m+\Pr(N_1\ge R)^2\le m^{-1+o(1)} .
$$
全部小于一的矩因而有限。另一方面 $EO=\lim_R B_R=\infty$，端点的期望与严格小于一的矩在此分开。更定量地，$O\wedge m\ge O_R$ 在 $|Q_R|\le m$ 时逐配置成立。仓内 $B_R/\log R\to\infty$ 遂给 $E(O\wedge m)/\log m\to\infty$，以及 $\limsup_m m\Pr(O>m)=\infty$。[临界平方和的全尺度增长](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

## 有限半径的重簇相交下界

令 $\theta_R=\chi_R^2/(R^3B_R)$，$\theta_R\le C$。在每份图中选取占据 $Q_R$ 站点最多的一枚完整簇 $C^*$（平局在盒内按固定次序决定），写 $n_C=|C\cap Q_R|$、$V=E\sum_C n_C^2\asymp R^3\chi_R$。窗磁化的标准化四阶缺口 $d_R$ 满足 $d_R\ge c\theta_R$。此式直接由反泡式 (1) 取窗指示、试验站权取内半盒得出。独立簇着色给
$$
 d_R=2E\sum_C (n_C/\sqrt V)^4-3\operatorname{Var}\!\left(\sum_C n_C^2/V\right).
$$
置 $U=\max n_C/\sqrt V$、$S=\sum n_C^2/V$。由着色后条件 Jensen 及自旋偶矩配对，$ES^4\le105$，并有 $\sum_C(n_C/\sqrt V)^4\le U^2S\le U^{1/2}S^{7/4}$。故 $EU\ge c\theta_R^2$。对两份独立图所选的簇，记 $I=|Q_R\cap C_1^*\cap C_2^*|$。逐站用独立性再用 Cauchy–Schwarz 得
$$
 EI=\sum_{x\in Q_R}\Pr(x\in C^*)^2
       \ge(E n_{C^*})^2/|Q_R|\ge c\,\theta_R^4\chi_R .                \tag{6}
$$
同时 $EI^2\le V_2$，Paley–Zygmund 给 $\Pr(I\ge c\theta_R^4\chi_R)\ge c'\theta_R^9$。将 $I$ 在 $I\ge EI/2$ 的取值分派给其中每个站，且从每一站出发 $Q_{2R}$ 已覆盖原盒。这些站的两根簇正是所选两簇。因此
$$
       \Pr(O_{2R}\ge c\,\theta_R^4\chi_R)
                         \ge c'\,\theta_R^4\chi_R/R^3 .                 \tag{7}
$$
若 $p_*=3/2$，则 $\chi_R=R^{3/2+o(1)}$、$\theta_R=R^{o(1)}$，在 (7) 选 $R=\lfloor m^{2/3+\eta}\rfloor$。对每个固定 $\eta>0$，下盖为 $m^{-1-3\eta/2+o(1)}$ 且体积门槛最终超过 $m$。令 $\eta\downarrow0$，即补全 (2) 的另一侧。

## 公共体积条件下的距离和两枚完整体积

在端点分支，(4) 优化 $k$ 给
$$
 \Pr\big(\max_{C,D} n_{CD}\ge u\sqrt{V_2}\big)\le C e^{-c u}
 \qquad (u\ge1).
$$
对 $r_-=\lfloor m^{2/3-\eta}\rfloor$，$\sqrt{r_-^3 B_{r_-}}=m^{1-3\eta/2+o(1)}$，所以除超多项式小的概率外 $O_{r_-}\le m^{1-\eta}$（取小的正 $\eta$）。在 $O>m$ 上均匀公共点落于此盒的条件概率便为 $O(m^{-\eta})$，利用 (2) 支付坏事。若 $\max T_i>r_+=m^{2/3+\epsilon}$ 且该点在 $Q_{r_-}$ 外，则一份图达到 $r_+$ 而另一份至少达到 $r_-$。由独立性与[端点的全尺度一臂](cluster-radius.md)，联合概率至多 $2r_+^{-3/4+o(1)}r_-^{-3/4+o(1)}$。取 $0<\eta<\epsilon$ 后除以 (2)，得到 (3) 第一行，包括两份完整簇的最远点。

为估计 $N_i$，再选任意足够小的 $\zeta>0$，先用第一行将两整簇限制在 $Q_r$，$r=\lceil m^{2/3+\zeta}\rceil$，条件失败率为负幂。以下无条件罕见事件亦由 (2) 转入给定 $O>m$。对给定格点集合 $A$，单份图的 $\max_C |C\cap A|$ 由偶矩配对有次高斯上尾，尺度为 $[\sum_{x,y\in A}G(x-y)]^{1/2}$。对两份图、$Q_{2r}$ 内所有格点中心及 $1\le l\le4r$ 的二幂盒作并集估计。对任意固定 $\zeta>0$，除超多项式小概率，所有簇在这些盒中的质量至多 $C_\zeta m^\zeta l^{9/4+\zeta}$，因为盒方差至多 $C_\zeta l^{9/2+2\zeta}$。在 $l\asymp r$ 这给出 (3) 的体积上界，只需依 $\epsilon$ 取小 $\zeta$。

对体积下界，固定第一份图，令 $A=C_1(0)\cap Q_r$。在上述第一图好事件内，MMS 二点的端点上盖及逐二幂壳求和给
$$
 \sup_{x\in A}\sum_{y\in A}G(x-y)\le C_\zeta m^\zeta r^{3/4+2\zeta}.
$$
若 $N_1\le m^{3/2-\epsilon}$，则第二图在这个预定 $A$ 上的次高斯尺度平方至多 $C_\zeta m^{3/2-\epsilon+\zeta} r^{3/4+2\zeta}\le m^{2-\epsilon/2}$，最后一步选小 $\zeta$。任一第二图簇在 $A$ 中占据多于 $m$ 个站的概率因而至多 $C\exp(-cm^{\epsilon/2})$。与两簇半径同时受限时的 $O>m$ 合并，得 $N_1$ 下界的条件失败率为负幂。交换两份图即得 (3)。这些量的任一固定幂偏移若在无穷多个体积上留下正比例条件概率，均会排除端点。哪一种偏移真正出现在临界模型仍须证明。

## 同一批有限自由盒的标记概率恢复下指数的数值

上述矩界还能直接用于一次有限尺度改温。固定充分大的整数 $M$ 再固定充分小的 $\kappa>0$，常数对全部半径相同。对整数 $r$，在自由盒 $Q_{Mr}$ 取 $\beta_r=\beta_c-\kappa r^{-2}$，写 $G^{(r)}$ 为该有限图的二点，定出标记尺度
$$
 m_r=\left(18\sum_{x,y\in Q_r}G^{(r)}(x,y)^2\right)^{1/2}.
$$
在稍大的自由盒 $Q_{(M+1)r}$、同一 $\beta_r$ 下独立取两张 FK 图。只在 $Q_{2r}$ 内以强度 $1/m_r$ 给每站独立放 Poisson 标记，以 $D_r$ 记两个原点簇有至少一个共同标点的概率。则有
$$
 m_r\asymp\sqrt{r^3 B_r},\qquad D_r\asymp B_r/m_r,\qquad
 \boxed{\ \liminf_{r\to\infty}\frac{-\log D_r}{\log m_r}
                          =\frac{p_*}{3-p_*}.\ }                        \tag{8}
$$
两个盒的纵横比固定，参数以精确 $\beta_c$ 指定。此式直接选出原下指数的数值；要实现严格阶段界，仍须证明这些真有限图读数的下指数小于一。

首先将 $Q_r$ 中的整格平方和换成有限、降温的平方和。对 $x,y\in Q_r$，镜像比较使自由边界的二点损失至多 $C\chi_r/(Mr^3)$。在该宿主内由 Lebowitz 热导数比较，每个二点的改温损失至多 $C_M\kappa r^{-2} B_r$。若每点损失至多 $d$，整个平方和损失至多 $C d\,r^3\chi_r$。原平方和与 $r^3B_r$ 可比，故两项相对费用至多 $C/M$、$C_M\kappa\,\chi_r/r^2\le C'_M\kappa$，用了 $\chi_r^2\le C r^3 B_r$ 及红外界。上述顺序选常数使总损失小于一半。这证明 $m_r$ 的比较。[有限边界、热导数与滑动红外](cylinder-resolvent.md)

在 $Q_{Mr}$ 内用同一 (4) 的有限图配对证明。截去 $n_{CD}>m_r$ 后仍有至少一半平方和。将各块剩余质量逐站分派给 $x\in Q_r$，每一站的份额至多为其两簇在 $Q_r$ 中的公共质量与 $m_r$ 的较小者。将 $x$ 移至零，原宿主包含于 $Q_{(M+1)r}$，被观测的盒包含于 $Q_{2r}$。自由 FK 的体积单调性可在两图分别耦合，故较大宿主给出一个共同的中心上盖。于是其中心读数满足 $E(O_{2r}\wedge m_r)\ge c B_r$；另一侧 $E O_{2r}\le B_{2r}\le C B_r$。由 $(1-e^{-1})\min(z,1)\le1-e^{-z}\le\min(z,1)$ 即得 $D_r$ 的两侧比较。

最后 MMS 给 $r^3 q(r)^2\le C B_r$；按球壳用每个 $p_0<p_*$ 的上盖，得 $\limsup\log B_r/\log r=3-2p_*$，其中使用已知 $p_*\le3/2$，端点也成立。将两个有限读数的比较写成对数，左侧下指数就是 $(3-(3-2p_*))/(3+(3-2p_*))$。式 (8) 独立于四阶反泡估计，也无须假设根簇体积尾的任何预定幂律。
