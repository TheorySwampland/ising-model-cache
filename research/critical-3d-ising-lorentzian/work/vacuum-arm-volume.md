# 双真空长臂的带权反射与根边体积

设 $C_x$ 是三维最近邻临界自由 Ising 的两份独立无源整数电流中 $x$ 所在的完整并图分量，$A_R=\{0\leftrightarrow\partial Q_R\}$，$M_r=|C_0\cap Q_r|$，$Q_r$ 取最大范数盒。正 Coulomb 分支取 $G(0,y)\asymp(1+|y|)^{-1}$、$|y|G(0,y)\to A_c>0$。一张坐标面上的真实碰面概率，即使保留任意非负整簇观测，仍由一份总质量恰为镜像二点两倍的正测度控制。对体积的指数权，这把尚待证明的细臂下尾化为三张具体余图中、一个格点上的对角存活差。另可证明原长臂在每一较小半径的条件平均体积都为该半径平方阶，而且有同一批正比例长臂在越来越多级半径同时取得体积下界。以下分别给出格点权和极限次序。[原细臂判据及总臂率，式 (9)–(11)](nonconvex-current-barrier.md)

## 一张面给每种整簇记录的正测度

在关于 $\Pi$ 对称的有限自由图 $H$ 取 $x$ 于开半域 $D$，$\theta$ 是镜像，$B\subset D$ 是折叠一份完整真空后连到镜面的点，$L=D\setminus B$。按 $H$、$D$ 两张图各自两份独立真空的根分量记录定义概率测度 $P_H,P_D$。另定义次概率测度 $P_L^*(F)=E_B[{\bf1}_{x\in L}E^{00}_LF(C_x)]$。把三种有限记录推到同一空间，保留带根顶点集或同时保留内部整数记录都可以。则

$$
 \Theta_x=P_H+P_D-2P_L^*\ \ge\ P_H(\,\cdot\,,\ C_x\cap\Pi\ne\varnothing),
 \qquad \Theta_x(1)=2G_H(x,\theta x).                                      \tag{1}
$$

固定一个完全在 $D$ 内的可行记录 $C$，令 $u(C)$ 为其内部双电流权。记 $r_C$ 为固定镜面自旋时 $D$ 删 $C$ 的半侧配分比，$r_0=Z_{D-C}/Z_D$，期望取原镜面自旋边际。令 $a=E r_C$、$b=E r_C^2$。同一记录在三测度中质量依次是 $u(C)a^2,u(C)r_0^2,u(C)b$。镜面边界多项式的非负 Walsh 系数与 GKS 给 $b\le r_0 a$，故这条记录的差至少为 $u(C)(a-r_0)^2$。凡真实碰镜面的记录只有 $P_H$ 有质量。最后 $P_L^*(1)=1-G_H(x,\theta x)$ 由一次折叠换源得到。这证明 (1)，也说明带权后该差仍逐记录非负。[边界配分比的原证明，式 (10)–(14)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md) · [同图折叠与孔集的一访](folded-vacuum-dirichlet.md)

对任意 $F\ge0$，把 $u(C)F(C)b\le u(C)F(C)r_0a$ 相加再用 Cauchy–Schwarz，可保留如下平方形式，其中 $P_D(F)>0$。

$$
 P_H(F;C_x\cap\Pi\ne\varnothing)
 \le P_H(F)-\frac{P_L^*(F)^2}{P_D(F)}\le\Theta_x(F).                      \tag{2}
$$

当 $P_D(F)=0$ 时 $P_L^*(F)=0$，仍可直接用 (1)。$F$ 既可读 $D$ 中的质量，也可读另一侧的质量，后两张图中的分量自带在其余点为零的延拓。

## 同一格点的软钟与镜像预算

令 $W_R(z)=W(z/R)$，$0\le W\le1$ 紧支撑，$F_t(C)=\exp[-tR^{-2}\sum_{z\in C}W_R(z)]$。给图 $J$ 中各点放强度 $R^{-2}W_R(z)$ 的独立时钟，至时刻 $s$ 清除所有触钟分量，记余图为 $J_s$。根已被清除时二点在根处按零延拓。用三份各自正确的清除律，定义

$$
 T_R(t)=E\,G_{H_t}(x,x)+E\,G_{D_t}(x,x)-2E\,G_{L_t}(x,x).
$$

最后一项先取 $B$ 再在 $L$ 抽双真空及钟。恰有 $T_R(t)=\Theta_x(F_t)$。每次在存活分量上再标 $z$，两点同簇率等于删后二点平方，因此

$$
 \begin{split}
 T_R(t)&=2G_H(x,\theta x)-R^{-2}\!\int_0^t\sum_z W_R(z)\,k_R(s;x,z)\,ds,\\
 k_R(s;x,z)&=E\,G_{H_s}(x,z)^2+E\,G_{D_s}(x,z)^2-2E\,G_{L_s}(x,z)^2\ \ge0 .           \tag{3}
 \end{split}
$$

逐点非负来自 $k_R=\Theta_x({\bf1}_{z\in C}F_s)$。外域项若 $z\notin D$ 为零，完整图项依旧保留。有限盒中这也可直接对各记录的指数权微分，毋须断言三份随机余域可以嵌套耦合。

这项预算在零时刻有显式内部密度。对 $z\in D$ 写 $g=G_H(x,z)$、$h=G_H(x,\theta z)$、$g_D=G_D(x,z)$。有 $E_B G_L(x,z)=g-h$，而逐孔 $0\le G_L(x,z)\le g_D$，从而

$$
 k_R(0;x,z)\ge g^2+g_D^2-2g_D(g-h)
             \ge 2gh-h^2.                                               \tag{4}
$$

这里已把原两标记的镜像成本保留下来。例如 $x=0$，坐标面距原点 $R$，$W$ 取在距原点与镜面均为正宏观距离的一枚内部球。若其在子球上有正下界，(4) 给 $-R T_R'(0)\ge c_W>0$。还能取一个与 $R$ 无关的小时间区间。确实，$0\le\Theta_0\le P_H+P_D$，而两张确定图中 $E[(R^{-2}\sum W_R{\bf1}_{z\in C_0})^2]\le C_W/R$，由三点同簇率至多 $2G(0,y)G(y,z)G(z,0)$ 求和得到。故 $R T_R(t)\le 2R G(0,\theta0)-c_Wt+C_Wt^2$，先固定格距耗尽关于该面的对称外盒即可。[三点同簇的精确余项，式 (5)](vacuum-palm-occupation.md)

对于任意 $L_0>0$ 可在 $Q_{L_0}$ 内取这样的非负 $W$，然后在六张面分别使用 (1)。当 $M_{\lfloor L_0R\rfloor}\le\epsilon R^2$ 时 $F_t\ge e^{-t\epsilon}$。若每张面以合适固定 $W$ 均有 $\lim_{t\to\infty}\limsup_{R\to\infty}R T_R(t)=0$，便得到所求的细臂结论。在正 Coulomb 分支每张面的起始预算 $2R G(0,2Re_i)\to A_c$。因此这个充分条件在 (3) 中精确要求各钟的非负积分按先 $R$ 后 $t$ 的次序耗尽 $A_c$。无源根在 $J_t$ 中的 $G_{J_t}(x,x)$ 就是其存活指示函数。已知的平滑源预解式给离对角的平均磁腿，(3) 涉及同一格点对上的平方期望及其一阶对角差。仅凭 (4) 还只能保证消耗一部分预算。[双真空软钟的平方核界，式 (1)–(2)](vacuum-palm-occupation.md) · [折叠域内光滑端点的带权传递](folded-brownian-barrier.md)

这份对角缺口有一个不需取高斯极限的分裂端点对照。对 $x,y\in D$ 写

$$
 T_R(t;x,y)=E G_{H_t}(x,y)+E G_{D_t}(x,y)-2E G_{L_t}(x,y).
$$

把 (1) 的内部 $u(C)$ 换成一份 $xy$ 有源、另一份真空的连通权，外部三个比因子完全相同。现在用未归一的磁腿权，故在整个时段有 $0\le T_R(t;x,y)\le T_R(0;x,y)=G_D(x,y)-G_H(x,y)+2G_H(x,\theta y)\le2G_H(x,\theta y)$。特别在距镜面 $\asymp R$ 的一枚小宏观球上，$RT_R$ 在整个对角附近逐点一致有界，包括格点重合时。

设 $f$ 是确定概率权，支撑于 $W_R=1$ 的点，对 $J=H,D$ 分别置 $v_J(t)=E\langle f,G_{J_t}f\rangle$，内积用逐格点求和。在每一步新根的删簇漂移给 $v'_J=-R^{-2}E\|\sqrt{W_R}G_{J_t}f\|_2^2\le -v_J^2/(R^2\|f\|_2^2)$。删点补零后这项 Cauchy–Schwarz 仍成立。积分、舍去 $T_R$ 中被减去的非负二次型，得到

$$
      0\le R\sum_{x,y} f(x)f(y)T_R(t;x,y)
                          \le \frac{2R^3\|f\|_2^2}{t}.                       \tag{3a}
$$

若原细臂沿子列具有概率 $\ge c_1/R$，体积门槛为 $\epsilon_RR^2$、$\epsilon_R\to0$，取 $0<\delta<\min(1/8,L_0/8)$，$f$ 为 $Q_{\lfloor\delta R\rfloor}$ 上的均匀根。令正法向固定面的坐标为 $\lfloor(1-2\delta)R\rfloor$，取在该根盒上为一、支撑于 $Q_{L_0/2}$ 的 $W$。任一这样的根若在正法向抵达自己的距离 $R$，必先到达固定面。由平移及立方对称，指定正向的薄臂概率至少是六面并事件的六分之一。于是

$$
 \liminf R\sum_x f(x)T_R(t;x,x)\ge c_1/6,
 \qquad \limsup R\sum_{x,y}f(x)f(y)T_R(t;x,y)\le C/(t\delta^3).                \tag{3b}
$$

第一项对每个固定 $t$ 成立，因 $F_t\ge e^{-t\epsilon_R}$。所以若薄臂造成遗漏，即使两个标记抽自同一枚任意小但固定的根盒，强钟也会清除独立抽两点的响应，却在重复同一格点时留下固定差额。式 (3b) 对应同一张面、同一组时钟速率和同一个有界二元核。它把待控的一致性具体定位于两个磁标记合并时的局部读数。[有限图单根清除漂移](current-occupation-limit.md)

## 长臂中真实奇边的长度

还有一个逐支撑的源变换约束。设 $q=\tanh\beta_c<1$。若真实双真空的正重支撑连通 $x,y$，只从该支撑选一条确定简单路径 $\gamma_{xy}$。可在预定窗中选路，也可用整图，选路不读取正重数的奇偶。记路径上两份电流之和为正偶数的边数为 $n_e$，为奇数的边数为 $n_o$。对任何有限自由图，

$$
       \Pr_{00}(x\leftrightarrow y,\ n_e-n_o\ge m)\le q^m G(x,y)
                           \qquad(m\ge0).                                   \tag{4a}
$$

固定真实连通支撑 $E$ 及其顶点集，再固定各边总重的奇偶 $\eta\subseteq E$。给总重的半边独立分红蓝时，分配满足指定红边界的比例为 $2^{-(|V(E)|-1)}$，因为对连通支撑，边界映射在偶基数顶点集上满秩。蓝边界由总奇偶确定。把正重数求和，每条奇边给 $\sinh(2\beta_c)$，每条正偶边给 $\cosh(2\beta_c)-1$，二者之比为 $1/q$。路径由 $E$ 决定，故 $\eta\mapsto\eta\triangle\gamma_{xy}$ 单射到同一支撑、总边界为 $xy$ 的记录，可固定红边界为 $xy$、蓝边界为空。新权除以旧权正好为 $q^{n_o-n_e}$。外部真空配分和在此变换下相同。对原事件求和，转换后的未归一磁腿总质量至多 $G(x,y)$，即得 (4a)。若选路只在一部分支撑上有定义，左侧也只计这部分。

设 $b_E(x,y)$ 是删除后会断开两端的割边数，$d_E(x,y)$ 是正重支撑中的最短路长。双真空总奇偶在每个顶点为偶，故每条割边的总重必为正偶。用只读支撑的最短路，(4a) 给 $\Pr_{00}(x\leftrightarrow y,\ 2b_E(x,y)-d_E(x,y)\ge m)\le q^m G(x,y)$。对固定 $L_0$ 并合 $Q_{L_0R}$ 中的 $O_{L_0}(R^6)$ 对端点，取 $m=K\log R$ 且 $K$ 充分大，例外概率为 $o(R^{-1})$。条件于 $A_R$，甚至条件于概率至少 $c_1/R$ 的细臂子群，仍以趋一的概率同时有 $2b_E(x,y)\le d_E(x,y)+K\log R$。长串纯割边因而不足以承担这批长臂。

若要在一条完整穿越路上定位奇边，可在 $Q_R$ 的正重支撑上选取有一致子路的最短路，例如按正的微小通用边权打破等长平局。对每对相连顶点的这条路应用同一个并集界。任一从原点到所达盒面的选中最短路，其任一子段长度 $k$ 都至少含 $(k-K\log R)/2$ 条实际总奇边。每条这样的边在一色无源电流中的重数为奇，并属于该色奇图的一条圈，这是临界真空各分量有限及偶度给出的。如此即使臂的平方归一体积消失，其沿途仍需反复经过实际单色奇圈。局部小圈可以反复提供这些边，(4a) 尚未给其中任一枚圈的宏观直径。

## 站在真空根旁的第二个标记

在全格固定 $|y|_\infty\le R/2$。六面反射与同端点双源换色给

$$
 \Pr_{00}(0\leftrightarrow y,\ A_R)\le \frac{C}{R}G(0,y).                 \tag{5}
$$

对每个面 $\Pi$，条件于 $0,y$ 同簇的整份并图是两份独立的同端点 $0y$ 有源电流之和。在另一张双真空中先清除一切碰 $\Pi$ 的分量，记删后 $0y$ 二点与原二点之比为 $X\in[0,1]$。条件双源簇碰面的概率为 $1-EX^2\le 2(1-EX)$，而 $1-EX$ 是一份 $0y$ 有源加真空碰面的概率。其乘 $G(0,y)$ 后至多 $2G(0,\theta y)$。最后再乘同簇概率 $G(0,y)^2$ 即得逐面上盖 $4G(0,y)G(0,\theta y)$。$y=0$ 时直接用原六面式。这里各 $y$ 都是原簇中实际被标记的格点。[同端点双源的确定障碍清除式](vacuum-palm-occupation.md) · [近远侧真实分量的反射比较](folded-brownian-barrier.md)

存在 $b,c,C>0$，使每个 $1\le r\le R/8$ 满足

$$
 E_{00}[M_r\mid A_R]\le C r^2,\qquad
 \Pr_{00}(M_r\ge b r^2\mid A_R)\ge c.                                  \tag{6}
$$

第一式把 (5) 对 $Q_r$ 求和，再用 $\Pr(A_R)\asymp R^{-1}$。为证下界，在远处固定宏观球 $U\subset Q_3\setminus Q_2$ 取 $y$。给定 $0\leftrightarrow y$，三访三角积下界在 $Q_r$ 求和给 $E[M_r\mid 0\leftrightarrow y]\ge c r^2$。四访的每条圈在 $y$ 有两条长度 $\asymp R$ 的边。除以 $G(0,y)^2$ 后，余下在 $0,z,z'$ 间有两条边，求和的上盖是 $C r^4$，重合点也可用同样的核 $1/(1+|z-z'|)$。故该条件下 $M_r\ge br^2$ 的概率一致为正。令 $Y_R=|C_0\cap RU|$，有 $E[Y_R{\bf1}_{M_r\ge br^2}]\ge c R$，而三访三角积上界给 $E Y_R^2\le C R^3$。Cauchy–Schwarz 得原概率至少 $c/R$，再用总臂率上盖。这同时给 $E[M_r\mid A_R]\ge c' r^2$。[真空四访的圈估计](vacuum-multiple-disk.md) · [相同宏观半径的厚臂估计](nonconvex-current-barrier.md)

全簇大小已有匹配的双侧尾。任意大 $m$ 取 $r=\lfloor\sqrt m\rfloor$，$\Pr(|C_0|\ge m)\le\Pr(A_r)+E M_r/m\le C/\sqrt m$，其中 $E M_r=\sum_{z\in Q_r}G(0,z)^2\le Cr$。反向在 (6) 选 $r\asymp\sqrt{m/b}$、$R=8r$，厚臂本身即给 $c/\sqrt m$。从而在普通根处

$$
                     c m^{-1/2}\le \Pr_{00}(|C_0|\ge m)\le C m^{-1/2}.   \tag{7}
$$

这些分别控制半径尾和大小尾。半径很长且体积很小的联合概率仍可藏在二者的边缘。

## 按远格点选臂时的根边下尾

继续用 $Y_R$ 给普通的真空分量加权。对每个固定 $0<a\le1/8$ 和 $0<\epsilon\le1$，有与 $a,\epsilon$ 均无关的 $C,c>0$，满足

$$
 \limsup_{R\to\infty}\frac1R E_{00}\!\left[Y_R\,{\bf1}_{M_{\lfloor aR\rfloor}\le\epsilon(aR)^2}\right]
                   \le C e^{-c/\epsilon}.                              \tag{8}
$$

为使固定原点合法进入平滑源定理，将根和远点同时平移。根以归一光滑概率放在 $Q_{a/8}$ 内，对每个根按相对位移取 $R U$，原期望由平移不变性保持。相对远球可用一个固定非负光滑窗上包络，距所有根均有统一正距。取 $0\le W_a\le1$，支撑于 $Q_{a/2}$、在 $Q_{a/3}$ 取一。它支撑在每个可能的根盒 $u+Q_a$ 内。用 $\lambda a^{-2}W_a$ 标记时，事件上的指数权至少为 $e^{-\lambda\epsilon}$。格胞规范 $R^{-2}$ 下，双真空远近两标记平方核的上端是 $C(u,v)C_{\lambda a^{-2}W_a}(u,v)$，其中 $C(u,v)=A_c/|u-v|$。对 Green 加权 Brown 运动，在以起点为心、半径 $a/8$ 的小球首次出球前，势始终等于 $\lambda a^{-2}$。出球点到终点的 Green 核统一有界。Brown 缩放和短时出球上界给 $E e^{-\lambda a^{-2}\tau_{a/8}}\le C e^{-c\sqrt\lambda}$，常数与 $a$ 无关。格点上 $R^{-2}$ 双标记求和的规范恰给平移根期望前的 $R^{-1}$，因为根的归一位移权为 $R^{-3}$。在 $e^{\lambda\epsilon-c\sqrt\lambda}$ 中优化便得 (8)。每个 $a,\lambda$ 都先固定后取极限。[两枚平滑端点的真空 Palm 界，式 (1)](vacuum-palm-occupation.md) · [原占据在正 Coulomb 分支的 Brown 桥表示](current-occupation-limit.md)

式 (8) 也给同时多尺度的普通根事件。置 $r_j=\lfloor2^{-j-2}R\rfloor$，可取 $b,c_0>0$，使对每个固定 $k$ 都有

$$
 \liminf_{R\to\infty}R\Pr_{00}\!\left(A_R,\quad
           M_{r_j}\ge\frac{b r_j^2}{\log(j+2)}\ \text{对所有 }1\le j\le k\right)\ge c_0.       \tag{9}
$$

事实上 $E Y_R\asymp R$。选择 $b$ 足够小，使 (8) 对 $\epsilon_j=b/\log(j+2)$ 的上界可求和且总和小于 $\liminf E Y_R/(2R)$。对有限多个坏尺度并集求和，余下好事件仍分到 $cR$ 的 $Y_R$ 权。再用 $E Y_R^2\le CR^3$ 与 $Y_R>0\Rightarrow A_R$ 即得 (9)。慢对角可取一列 $k_R\to\infty$，仍在同一批原长臂上实现这些下界。相反，若 $M_{\lfloor aR\rfloor}\le\epsilon(aR)^2$ 的长臂仍以 $c_1/R$ 的概率出现，(8) 只推出这批记录上远环的条件平均质量 $E[Y_R/R^2\mid A_R,\ M_{\lfloor aR\rfloor}\le\epsilon(aR)^2]\le (C/c_1)e^{-c/\epsilon}+o(1)$。它们可用极少的远点达到边界，一次远点选根会相应降低其权重。排除这种记录仍需 (3) 的全部对角预算，或对未加远点权的普通根另作下尾估计。
