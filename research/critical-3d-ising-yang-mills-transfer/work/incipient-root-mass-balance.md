# 一枚有限磁端与真正无穷磁端在旧胞内的区分

在三维精确临界、零场的最近邻原格记 $g(x,y)=G(x,y)$。设一列旧长度 $a=a_n\to\infty$ 与磁量 $U=U_n\asymp u_a$ 给出无接触的概率 Yukawa 切核
$$
 U^{-1}\sum_y g(0,y)\delta_{y/a}\ \longrightarrow\
 C_m(y)\,dy,\qquad C_m(y)=\frac{m^2e^{-m|y|}}{4\pi|y|},\quad m>0 .
 \tag{1}
$$
在所余 $p_*=3/2$ 分支，$a^3g(0,\lfloor a y\rfloor)/U\to C_m(y)$ 在避开零点的每个紧集上一致。确实原两点有相对幂误差的正径向 Yukawa 混合，径向单调性把弱收敛升级到这些紧集的一致收敛。记 $B_b$ 为欧氏球，$Q_b$ 为最大范数立方。$\mathbb P^{0z}$ 是单份有限端原电流，$\mathbb P^{0\infty}$ 是 Panis 定理给出的单份临界有源 IIC。以下 (2)–(7) 只需要两点输入及原电流的换源。最后的标站占时识别另用全高斯反设。[原两点的逐点比较 (1)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md) · [固定格盒中的临界有源极限，Panis 定理 3.1](https://arxiv.org/html/2406.15243v2#S3.SS1)

给定 $\varepsilon>0$，存在固定 $D_0<\infty$ 与 $L_0>2D_0$。对每个固定 $L\ge L_0$，沿 (1) 所有充分大 $n$，每个 $(L-1)a\le |z|\le (L+1)a$ 的格端都满足
$$
 \left\|\mathbb P^{0z}\big|_{E(Q_{D_0a})}
       -\mathbb P^{0\infty}\big|_{E(Q_{D_0a})}\right\|_{\rm TV}
       \ge 1-\varepsilon .                                             \tag{2}
$$
读数是盒内各键的实际整数，对远端方向一致。两侧再乘同一份独立 $0\infty$ 流，(2) 对两个颜色的实际边报告仍成立。在同一枚较小旧球内，仅报**总图的根成员**亦能以同样精度区分 $(0z,0\infty)$ 与 $(0\infty,0\infty)$。这个成员检验容许连通路在球外折返。有色边检验则全在固定旧胞内。两项结论分别证明如下。

## 一个只用原两点的有限格混合下限

取 $S=B_{Ba}$、$D=Q_{Ha}$，$H>B$，可先在一枚自由大盒作试验再耗尽。独立给被测单流补一份全格真空，只用它在 $D$ 内的边。记 $X_D$ 为 $S$ 中在两流的 $D$ 内并图可接到原点的站数，$X$ 为容许在全格连接所得的站数。置
$$
\begin{aligned}
 M_z&=\sum_{y\in S}g(0,y)\,r_z(y),&
 r_z(y)&=g(y,z)/g(0,z),&
 M_\infty&=\sum_{y\in S}g(0,y),\\
 Q_z&=\sum_{y,w\in S}g(y,w)\{g(0,y)r_z(w)+g(0,w)r_z(y)\},\\
 A_z&=\sum_{y\in S}r_z(y)\sum_{i=1}^{6}g(0,\theta_i y).
\end{aligned}                                                          \tag{3}
$$
$\theta_i$ 是 $D$ 六个外面的格反射，移动一层可按同一约定取整。一访给 $E^{0z,0}X=M_z$。有序两访给 $E^{0z,0}X^2\le Q_z$，两类访问次序的系数各是一。具体地，把普通双真空经 $y$ 的簇删去，在点 $w$ 的原一访分子 $g(0,w)g(w,z)$ 中扣去未访 $y$ 的部分。展开删前删后乘积，两个一次损是 (3) 的两条有序链，两枚实际磁腿损失的乘积非负，带负号。这个推导对 $y=w$ 及端点重合仍可用零延拓。[两访的精确删域与极化](current-encounter.md#两访的精确删簇式)

设 $E_{D,y}=\{0\leftrightarrow_D y\}$。只在见证 $E_{D,y}$ 的路径上换源，总整数与这个事件均保持，故
$$
 P^{0z,0}(E_{D,y})=g(0,y)r_z(y) P^{0y,yz}(E_{D,y}),\qquad
 E^{0z,0}(X-X_D)\le A_z.                                               \tag{4}
$$
末概率至少为本色 $0y$ 的原有序骨架留在 $D$ 的概率。骨架如走出 $D$，逐个首碰面反射，其未归一权由六个像端磁腿之和上盖。这样绕出 $D$ 才接回的站已经逐站支付。真单 IIC 加真空的整个根的一访是 $g(0,y)$，故其 $E X_D\le M_\infty$。[原有序骨架出盒的六面磁费](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md#两点的镜像费用) · [单 IIC 一访 (3)](incipient-magnetic-occupation.md)

取检验 $X_D>M_z/2$。在有限端若 $X>3M_z/4$ 且 $X-X_D<M_z/4$，该检验成立。分别作二矩及一矩估计，在 IIC 用一矩，得到对任何上述原格参数都可直接计算的
$$
 \left\|\mathbb P^{0z}\big|_{E(D)}-\mathbb P^{0\infty}\big|_{E(D)}\right\|_{\rm TV}
 \ \ge\ 1-\frac{16(Q_z-M_z^2)}{M_z^2}
            -\frac{4A_z+2M_\infty}{M_z}.                              \tag{5}
$$
补入的真空在两侧独立同律。把它积分掉即得盒内一份原流的 $[0,1]$ 值检验，总变差数据处理给 (5)。该式可用于每个单独的 $z$，无需拟合远距指数。

## 单质量旧胞内出现线性增长的真实站数

取 $H=3B$。先固定 $B,L$ 作 (1) 极限，再令 $L\to\infty$。沿任一远端方向子列记 $e=\lim z/|z|$，则在 $B_B$ 上 $r_z(a y)\to e^{m e\cdot y}$，这里包含上述两个先后极限。于是 $M_z/U$、$Q_z/U^2$ 分别成为一枚持续运动的 Brownian 在 $B_B$ 的全部占时 $T_B$ 的一、二矩。其生成元为 $m^{-2}\Delta+(2/m)e\cdot\nabla$。理由是 $C_m(w-y)e^{m e\cdot(w-y)}$ 恰为该过程的 Green 核，二访的两条有序链恰好给 $E T_B^2$。离散二访中 $|y-w|\le\delta a$ 或 $|y|\le\delta a$ 的部分，在对称两条链分别处理对应奇点后，由行和及 $u_{C\delta a}/U$ 支付，先固定 $B,L$ 再令 $\delta\downarrow0$。方向紧性及球的旋转不变性给一致结论。六面像距原点至少 $(2H-B)a-O(1)$，故在这两个极限中 $A_z/U\le C_m B^3 e^{-c_m B}$，而 $M_\infty/U\le1+o(1)$。

对上述带漂移 Brownian，
$$
                         T_B/B\longrightarrow m/2\quad\hbox{于 }L^2 .
                                                                            \tag{6}
$$
按 $t=Bs$ 缩放，在任意固定有界 $s$ 段，轨迹除以 $B$ 依概率一致趋于 $(2/m)e s$，边界只涉及零测时刻。对 $s\ge m+1$，落回 $B_B$ 的概率至多 $C_m e^{-c_m Bs}$。Minkowski 以这些概率的平方根积分，给余时的均方控制。因此 $Q_z/M_z^2\to1$、$M_z/(BU)\to m/2$，其中最外层极限为 $B\to\infty$。代入 (5) 就是 (2)。也可预先对所有方向和端点共用门槛 $mBU/4$。此时在有限端的局部 $X_D/(BU)$ 依上述三层极限在概率中趋 $m/2$，而真正单 IIC 的相应读数在概率中趋零。这里用到完整根一访的准确首项及二访上盖的系数；单有站数均值不足以作出这个区分。

总图根成员的版本可保留原来的第二份有源流。对任一独立于电流的有限站集 $V$，令 $C(V)$ 为在**全图**与 $V$ 相接的所有分量之并。固定第一份源 $0z$，从第二份真空添入源 $0b$，其不触概率满足
$$
 P^{0z,0b}\{K_0\cap V=\varnothing\}\le P^{0z,0}\{K_0\cap V=\varnothing\}.
                                                                            \tag{7}
$$
在原两流上先揭 $C(V)$，避开 $0,b$ 的各报告在第二色补图中多乘 $G_{H-C(V)}(0,b)/g(0,b)\le1$。两端能自由耗尽，固定站集再送 $b\to\infty$。[Aizenman–Duminil-Copin 引理 A.1 及推论 A.2 的证明](https://arxiv.org/html/1912.07973v4#A1.SS1)

在 $S$ 每站以率 $t/(BU)$ 放一次独立 Poisson 钟，$V$ 为响钟站。对 $X=|K_0\cap S|$，(7) 比较两侧的 $Ee^{-tX/(BU)}$。由 (6) 及真实两访集中，$0z+0$ 一侧的三层极限为 $e^{-tm/2}$。因此对任意 $c<m/2$，真正 $0z+0\infty$ 的 $P(X\le cBU)$ 上极限至多 $e^{-t(m/2-c)}$，再让 $t\to\infty$。真正 $0\infty+0\infty$ 对同一球的 $EX\le2M_\infty$，这来自同根双源一访上盖 $2g(0,y)$，亦可在远端平方磁腿删损式中利用 $1-H_D^2\le2(1-H_D)$。故只读总图的根成员也能近乎完全区分。这一次使用全图的 $C(V)$，(2) 使用的则是已局部化的有色边。

## 何时可以把有限端换成 IIC

给固定格盒 $Q_s$ 及精度 $\delta$，令 $N_\delta(s)$ 为最小的 $N$，使所有 $|z|\ge N$ 的单流在该盒原边上的律距 IIC 至多 $\delta$。对每个固定 $s$ 此数有限。对任给 $0<\delta<1$，沿 (1) 存在固定 $D_0$ 使
$$
                           N_\delta(\lfloor D_0a\rfloor)/a\to\infty .
                                                                            \tag{8}
$$
这是任意大的**固定** $L$ 均可用于 (2) 的结果。在任何实际尺度上，(5) 还可给出以原 $g$ 检查的 $N_\delta(s)$ 下限。若独立的原格混合上盖能在该列对这个 $D_0$ 把比值保持有界，便排除这种旧核；结合平方泡中其余已闭合的分支方能到达原场终点。

Panis 的原证明在三个不同位置花费尺度。中间从 $m_0$ 到 $M/2$ 选有间隔的正则二幂壳，$k$ 枚这样的壳给换源密度 $O(k^{-1/2})$ 的 $L^1$ 误差。正则性 (P3) 要求 $u_{2r}-u_r\ge c_*u_r$。任选很大固定 $K$ 使 $C_m(Q_K)>1/(1+c_*)$，则对每个固定 $L>K$，沿 (1) 所有 $Ka\le r\le La$ 都违反 (P3)，因为 $u_{2r}/u_r\le u_{2La}/u_{Ka}$。故有一列缓慢增长的 $k_n$，其 $[Ka,k_n a]$ 整段不给这项换源浓缩增加一枚正则壳。P3 的首次返回可直接由原两点检测。该论文在 $\gamma>2$、外端达内径的 $\gamma$ 次幂时给普适的正则壳数下盖。[Panis 定义 5.2、定理 5.3 与引理 5.4](https://arxiv.org/html/2406.15243v2#S5)

两侧另付外腿与真空的实际穿越费。为解开 $\partial Q_n$ 与 $\partial Q_m$，原证从 $n<r<m$ 支付 $\phi_c(\partial Q_n\leftrightarrow\partial Q_r)$ 及外腿骨架费用 $C r^2/m$。为解开 $Q_M$ 与更外的 $Q_N$，在精确临界可用 $\phi_c(\partial Q_M\leftrightarrow\partial Q_N)/g(x,u)$，$x,u$ 为已选近段的两端，费用来自以 FK 包住源流再按 $x\leftrightarrow u$ 条件化的直接上盖。论文为统一一段温度还使用较小耦合 $\beta_c/2$ 的逆磁腿。只给旧两点的指数衰减没有支付这些 FK 穿越或生成中间正则壳。[Panis 引理 5.6，式 (5.11)–(5.25)](https://arxiv.org/html/2406.15243v2#S5)

在剩余全高斯反设 $q(r)=r^{-3/2+o(1)}$ 下还可限制这段增长速度。任何 $k_n\to\infty$ 若在端处仍有 $q(\lfloor k_na\rfloor)/q(a)\le C e^{-c k_n}$，就有 $k_n=o(\log a)$。这是将两端原下上幂代入取对数所得的 $c k_n\le o(\log a)+(3/2+o(1))\log k_n+O(1)$。固定倍率切核可以选出满足该指数式的一条慢对角，不能据此把 $k_n$ 指定到任意多项式距离。故 (8) 指出真有源混合在这里必须付出的尺度，仍未与一个足够小的原格混合上盖相遇。

## 在同一枚 IIC 上取一枚真实标站

现加上全高斯反设。令 $K^1$ 为 $0\infty+0$ 的原点根，$\mu^1_a=U^{-1}\sum_{w\in K^1}\delta_{w/a}$。对局部有限测度 $\nu$ 写 $\tau_x\nu(A)=\nu(x+A)$。取非负紧支撑连续 $\psi$，以及有界连续的测度和位置联合泛函 $F$。以 $\mu^{0,-y;0,\infty}_a$ 记两份所列有源流的**同根**总分量计站测度。原格逐站换源给
$$
 \frac1U E\!\sum_{y\in K^1}\psi(-y/a)\,
          F(\tau_{y/a}\mu^1_a,-y/a)
 =\frac1U\sum_y\psi(-y/a)g(0,y)\,
          E^{0,-y;0,\infty}F(\mu^{0,-y;0,\infty}_a,-y/a).
                                                                         \tag{9}
$$
先以 $0b+0$ 取样。给定 $y\in K$ 换源为 $0y,yb$，磁权为 $g(0,y)g(y,b)/g(0,b)$。固定格距再送 $b\to\infty$，平移 $-y$，即得 (9)。先用有限站报告，极限中有限连接或有限的闭边界给成员的实际见证，再单调扩张测试盒。格尺度的 $\psi$ 紧支撑使每次换源只需有限项。[原格 IIC 的有限连接见证](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

在 (1) 处 $\mu^1_a$ 趋于从原点出发、在独立 $\operatorname{Exp}(1)$ 时刻终止的 Brownian 占时。两访的有序磁链给每个紧盒 $\sup_a E[\mu^1_a(Q)^2]<\infty$，所以 (9) 左端随测度收敛，在所选紧盒内积分一次标站仍一致可积。极限可显式计算。将标站时刻记为 $s$，余寿命记为 $t$，原路径积分再标一次所给的权为 $e^{-s-t}\,ds\,dt$。把前段从所标位置倒走，后段从同一位置向前走；平稳独立增量和对称性给两份独立 Brownian，各自寿命率一。有限磁端的相对标记位置是第一段的终止位置，$\psi$ 只按此位置重权。[单 IIC 的占时与起点连续性 (1)](incipient-magnetic-occupation.md)

取 $\psi$ 顺次趋于全空间的一。先在每个紧支撑下做 $a\to\infty$，再扩大支撑；(1) 的连续总质量为一。此顺序下，(9) 右侧的真有限端与 IIC 混合律给**准确的两枚**独立停止 Brownian 占时之和，且保留第一枚终点的联合律。原格 $K^1$ 无穷，不能在固定 $a$ 时把全格的无穷多个站归一成均匀标记。若另把 $\psi$ 取在 $Le$ 附近的一枚固定球，有限端那一臂给定抵达该球，其初段趋于 (6) 的带漂移过程。具体地，在任意给定时长 $t$ 后仍活着的前缀，其相对普通 Brownian 权为
$$
 e^{-t}\frac{\int \psi_L(z) C_m(z-B_t)\,dz}
                {\int \psi_L(z) C_m(z)\,dz}\ \longrightarrow\
             e^{-t+m e\cdot B_t},\qquad \psi_L(z)=\psi_0(z-Le).
                                                                         \tag{10}
$$
到时长 $t$ 前已在远球终止的归一权随 $L$ 趋零，分子用固定时间 Gaussian 尾，分母量级 $e^{-mL}/L$。右端均值一，故前缀的密度也在 $L^1$ 收敛。另一臂仍是独立的原杀死过程。与 (7) 的真双 IIC 比较，先在旧谱窗取有限端的极限，或先把原远端送至无穷，在所测同一旧胞得出不同报告。

## 真双 IIC 的平方损与单臂回望

给有限站集非负钟率 $\lambda_y$，在普通双真空删除截至 $t$ 响钟触到的所有整簇，记余域为 $D_t$。在每个实际余域令 $H_t(y)=\lim_{|b|\to\infty}G_{D_t}(y,b)/g(0,b)$。$\mathcal N_i^x(\lambda)=\sum_{y\in K^i_x}\lambda_y$ 从 $x$ 的真单 IIC 加真空或真双 IIC 取根。单臂从远处回望一个有限钟组的量，准确读出发自钟站的真双臂
$$
 \lim_{|x|\to\infty}
 \frac{1-Ee^{-\mathcal N_1^x(\lambda)}}{g(0,x)}
   =\int_0^1\sum_y \lambda_y E H_t(y)^2\,dt
   =\int_0^1\sum_y\lambda_y E e^{-t\mathcal N_2^y(\lambda)}\,dt .
                                                                         \tag{11}
$$
单臂零命中率是 $E H_1(x)$，给既有删域，站 $y$ 的钟使 $H_t(x)$ 的期望下降 $G_{D_t}(x,y)H_t(y)$。所有已揭分量与钟率支撑在每次试验几乎必然有限。先在原格送 $x\to\infty$，对同一余域 $G_{D_t}(x,y)/g(0,x)\to H_t(y)$，其上盖 $g(x,y)/g(0,x)$ 对各固定 $y$ 趋一，故得 (11)。这项配平保留了二矩与均值平方之间的原格差额。[真实删域的漂移与双 IIC 的平方读数 (2)–(4)](incipient-magnetic-occupation.md)

这笔差额也可在整段实际清除中直接量取。在 $Q_{La}$ 固定 $\lambda_y=h(y/a)/U$，$h$ 为非负光滑紧支撑，写 $h_x=h(x/a)$。若 $C_y$ 是当前余域内经 $y$ 的普通双真空簇，记 $\Delta_y H_t(x)=H_{D_t}(x)-H_{D_t-C_y}(x)$，在已删站上取零。定义
$$
 \mathcal B_a(t)=\frac1{Ua^3}\sum_{x,y}h_xh_y
                    E\,E_{00,D_t}[(\Delta_y H_t(x))^2].
$$
在任一无白切核与全高斯反设下，对固定有限 $T$，
$$
 e^{-C_h T}\int_0^T\mathcal B_a(t)\,dt-o(1)
 \le a^{-3}\sum_x h_x\operatorname{Var}H_T(x)
 \le \int_0^T\mathcal B_a(t)\,dt+o(1).                                \tag{12}
$$
为证取 $P=G/U$、$T_t=G_{D_t}/U$、$V=\operatorname{diag}(h_x)$、$R_t=P(I+tVP)^{-1}$，全压在固定测试盒。以 $a^{-3}\sum$ 为内积，$e_t=V^{1/2}[H_t-(I+tPV)^{-1}\mathbf1]$ 的漂移为 $-A_t e_t-\eta_t$，其中 $A_t=V^{1/2}T_tV^{1/2}$，并有 $\eta_t=V^{1/2}(T_t-R_t)V(I+tPV)^{-1}\mathbf1$。$0\preceq A_t\preceq C_h I$，由正性与未改行和。确定测试族在二范数紧，前引 (4) 给 $\int_0^T E\|\eta_t\|^2 dt=o(1)$，且 $\|e_t\|$ 一致有界。$\|e_t\|^2$ 的平方跳率均值恰为 $\mathcal B_a(t)$。积分其漂移即给 (12) 对 $E\|e_T\|^2$ 的形式。起点平移与 $h$ 的连续模使 $EH_T$ 在紧盒一致趋于 $v_{Th}$，而确定预解在二范数趋同一解，故与左侧所写空间加权方差只差 $o(1)$。

因此真双 IIC 是否在无白尺度给出两条独立过程，可由同一原格清除过程中的平方损判断。若每个 $h$ 和 $T$ 的整段预算消失，空间连续模再给 $H_T$ 在 $h>0$ 内点的方差趋零。对欲测固定原点但 $h(0)=0$ 的势，可先在原点加 $\epsilon$ 倍固定 bump，再令 $\epsilon\downarrow0$，一访的上盖支付。此时其 Laplace 确为 $v_{Th}(0)^2$。仅由单臂和双臂的 Jensen 夹逼不能识别该值。例如取两条独立停止 Brownian 占时和的一半，其 Laplace 是 $v_{h/2}(0)^2$，同时满足 $v_h(0)^2\le v_{h/2}(0)^2\le v_h(0)$；总质量却为率二的 $\mathrm{Gamma}(2,2)$。这是对夹逼所允许的连续测度的检验。要由真双 IIC 的局部律回到四个原磁端，仍须在 (12) 上给独立的磁损估计，或控制 (8) 中已定位的真实混合距离。

## 一枚固定无限根在多个原尺度的稀薄壳

取任一使泡抽样切核律收敛的截止 $L_j\to\infty$，写 $\pi_{L_j}$ 为归一的 $r^2q(r)^2\,dr$。全高斯时这些切核几乎处处无白接触。选一枚光滑壳势，覆盖物理壳 $\{1\le|x|\le2\}$ 并避开原点，令 $p(C)>0$ 是其对应过程一生都不占该势的概率。写 $q_0=E_{\rm tan}p(C)^2>0$。对 $i=1,2$，在**一份固定的**真单 IIC 加真空或真双 IIC 上，令 $N_r^i$ 为根在 $r\le|y|\le2r$ 的占站。则几乎必然
$$
 \lim_{\delta\downarrow0}\ \limsup_{j\to\infty}
       \pi_{L_j}\{r:N_r^i/u_r<\delta\}\ \ge q_0.                     \tag{13}
$$
两种根的结论各自在自己的原临界概率律下成立。特别 $\liminf_{r\to\infty}N_r^i/u_r=0$ 几乎必然。

对每个先固定的 $\delta,t>0$，概率下盖可用 $Ee^{-tN_r^i/u_r}-e^{-t\delta}$。沿所选泡律先取极限、再送 $t\to\infty$，得 $\liminf_j E\,\pi_{L_j}\{N_r^i/u_r<\delta\}\ge q_0$。[原泡切核中同一壳的避访概率 (5)](incipient-magnetic-occupation.md)

对固定格盒 $Q_s$，去掉它后总图几乎必然有唯一无限分量，它与原标根只差有限多站。确实与盒相邻的分量有限多枚，除了那一枚无限分量，其余加入或移去时都只改有限多个站。于是上述随机 $\limsup_j$ 可只用 $Q_s$ 外的整数重数计算；泡测度中的任何固定有限前缀质量趋零。对所有 $s$ 成立，所以该量是尾可测。Panis 定理 2.5 的内外事件去耦 (2.8) 先用外部有限柱近似再送磁端无穷，给这两种原联合流的尾平凡性。因此 $\limsup_j$ 是常数，由有界性和反向 Fatou 至少为 $q_0$。在有理 $\delta>0$ 上同时取交，得到 (13)。这给同一实际无限簇上反复出现的低占壳；连续无限格路仍可逐层只留 $o(u_r)$ 个站。[临界流的内外混合，Panis 定理 2.5](https://arxiv.org/html/2406.15243v2#S2.SS1) · [原同根并图去有限盒后的一端性](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

对正对数幂支，[增长剂量壳估计 (1)](incipient-shell-clock.md)还能固定阈值随尺度下降的速度。预先取任意确定 $r_j\to\infty$，在同一枚真正的 $K^i$ 上几乎必然有
$$
 \limsup_{n\to\infty}\frac1n\sum_{j=1}^n
   \mathbf1_{\{N_{r_j}^i\le C_0 u_{r_j}(d_{Cr_j}^\square)^{1/8}\}}
     \ge c_0 .
$$
每一项的普通均值至少 $c_0$，上述尾平凡性使样本的频率上极限为常数，反向 Fatou 给出所写下盖。对振荡情形可在该估计选出的正泡份额截止子列以同样方法取泡频率上极限和 $d^\eta$，$0<\eta<1/8$。这些是同一条原无限簇跨壳的实际次数约束。
