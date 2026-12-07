# 复制调节近场的仿射应变与扩散率校正

取 $a=1/R$，格距离以一为单位。单祖先基线向每个邻点以速率一跳，总运行时间 $u=\gamma R$，$\gamma>0$ 固定。两祖先之差的基线生成元为 $\eta\Delta$，这里 $\eta=2$，$\Delta=\sum_k(\tau_{e_k}+\tau_{-e_k}-2)$。记这一**相对**游走的半群、核为 $P_t,p_t$，令 $D_k=(\tau_{e_k}-\tau_{-e_k})/2$。记 $C_t(r)$ 为基线复制后等时两点，$G$ 为原临界 Ising 两点，$H(r)=\mathbb P_r(\tau_0<\infty)$。由[原格有限强度调节](voter-transport.md)，$G,H\lesssim(1+|r|)^{-1}$ 且 $C_u=H+O(u^{-1/2})$ 一致于起点。

## 切向漂移在近场留下多少应变

固定宏观中心 $z_0$ 与球 $B(z_0,d_0)$，$d_0>0$。所有近场读出取 $r=x-y$、$m=|r|$，两格点的物理中点在同一球的半径 $d_0/2$ 内。各节均取同一微观时间 $u=\gamma R$ 和 $1\ll m\ll\sqrt u$；此时两端点都与球边界相隔固定正距。先取 $i\ne j$。在球内令 $v_i(z)=z_j-z_{0,j}$，其它分量为零，向外作光滑有界紧支延拓。令从 $x$ 向 $x\pm e_k$ 的复制率为
$$
 1\ \pm \frac{\lambda R}{2u}v_k(ax).
$$
在 $\lambda=0$ 的一个固定邻域所有速率为正。每条磁祖先的累计宏观漂移的一阶是 $+\lambda v$。定义 $U_u(x,y)$ 为每个 $a$ 先在零处取 $\partial_\lambda\langle\eta_u(x)\eta_u(y)\rangle_\lambda$。比较的确定性连续应变是 $z\mapsto z+\lambda e_i(z_j-z_{0,j})$。对两点间距 $r=x-y$，去掉公共平移后是 $r\mapsto r+\lambda e_i r_j$。在下式中对截断仿射场另加 $O(e^{-cR})$，常数可依赖于缓冲宽度。仿射源的数学表达为
$$
 U_u(r)=r_jD_iP_uG(r)+\eta uD_iD_jP_uG(r)
        -\frac{r_i r_j}{4\eta u}\,[C_u(r)-P_u G(r)].                 \tag{1}
$$
在 $|r|=m\ll\sqrt u$ 上，
$$
 U_u(r)=-\frac{r_i r_j}{4\eta u}H(r)
         +O\big(|r_i r_j|u^{-3/2}\big).                              \tag{2}
$$
特别地，若 $m\to\infty$ 且 $r/m\to\theta$，$\theta_i\theta_j\ne0$，则相对响应 $U_u/C_u$ 为 $-r_i r_j/(4\eta u)(1+O(m/\sqrt u))$。对连续 Coulomb 核 $1/|r|$ 实行同一坐标剪切，其相对导数为 $-r_i r_j/|r|^2$。两者之比以 $m^2/(4\eta u)$ 衰减。

在对角外，真导数的驱动项为 $r_jD_i C_s(r)/u$，初值和对角边值为零。这由两祖先生成元的几何导数相加直接给出。该驱动在 $i,j$ 两个坐标反射下分别为奇；由零起点条件的唯一性，杀死在零处的传播在此等于自由热传播。仿射公式只作为**零处导数**使用；无需定义无界速率的过程。对紧支延拓与形式仿射线性项之差，用零参数的双祖先 Duhamel 公式比较。除非两条路径之一在时间 $u=\gamma R$ 内越过固定宏观缓冲，驱动项相同。该事件概率 $\le C e^{-cR}$，由简单游走的指数矩得到。未截断线性项最多随游走最大位移线性增长，Cauchy–Schwarz 吸收其多项式矩，故上述误差维持指数级。也可只对位于略小球内、满足 $|r|=o(R)$ 的两点一致使用此结论。

将基线方程全格写成
$$
 C_s=P_sG+\int_0^s q_l p_{s-l}\,dl,\qquad
 q_l=-\eta\Delta C_l(0).
$$
原因是 $C_s(0)=1$ 且离开零点满足自由热方程。$q_l$ 一致有界。格点恒等式
$$
 P_t(r_j f)=r_jP_t f+2\eta t D_jP_tf,\qquad
 r_j p_t(r)=-2\eta t D_jp_t(r)
$$
分别来自 $[\eta\Delta,r_j]=2\eta D_j$ 及作用于 $\delta_0$。将上式代入
$u^{-1}\int_0^u P_{u-s}(r_jD_i C_s)\,ds$。初值的积分组成 (1) 的前两项。对每个 $l$，置 $t=u-l$，其余核是
$$
 [t r_jD_i+\eta t^2D_iD_j]p_t
       =-\frac{r_ir_j}{4\eta}p_t .
$$
此处使用 $i\ne j$，故无同坐标差分的附加项。这证明 (1)。热核和 $G$ 的上界给 $\|P_{u/2}G\|_\infty\le C u^{-1/2}$。剩余半段细分给各差分，得 $\|\nabla^kP_uG\|_\infty\le C_k u^{-(1+k)/2}$。$D_iP_uG$ 关于 $r_i$ 为奇，$D_iD_jP_uG$ 对 $r_i,r_j$ 分别为奇。各自从零坐标望远镜，故 (1) 的前两项绝对值至多 $C|r_ir_j|u^{-3/2}$。再用 $C_u=H+O(u^{-1/2})$ 得 (2)。

## 用同一个几何源校正近场

上述缺口可以通过真实速率调节补上一个应变分量。取 $A=\operatorname{diag}(1,-1,0)$，$v(z)=A(z-z_0)$ 在同一球内成立并作光滑紧支延拓。取光滑紧支 $d_k$，在球内 $d=(1,-1,0)$，例如取 $d_k=\partial_kv_k$。把单祖先的实际复制率改为
$$
             1-2\lambda d_k(ax)
               \ \pm\ \frac{\lambda R}{2u}v_k(ax) .                    \tag{3}
$$
在固定小参数区间速率仍为正，零参数基线及近场 voter 律保持原取法。对 $m=|r|\to\infty$、$m=o(\sqrt u)$、球内缓冲点，这一次的真实导数满足
$$
 \frac{\partial_\lambda C_u^\lambda(x,y)|_0}{C_u(r)}
 =-\frac{r_1^2-r_2^2}{|r|^2}
        +O(m/\sqrt u+1/m).                                            \tag{4}
$$
它恢复了此源在连续 Coulomb 两点上的完整仿射一阶，而宏观平滑磁源仍接受同一漂移。扩散调节在单祖先的计数伴随生成元中增加 $-2\sum_k\Delta_k(d_k f)$，每格的光滑源误差 $O(R^{-2})$，运行时间 $u$ 后为 $O(u/R^2)$。对固定 $\lambda$ 的宏观输运，正半群加权稳定性和鞅估计与原证明相同（速率保持一致椭圆，$d,v$ 的物理导数有界）。对两两分离的固定磁窗，非碰撞祖先的真导数仍逐腿计算，碰撞误差指数小。[磁源输运的推导](voter-transport.md)

现证 (4)。分开求和 (3) 的漂移导数与扩散导数。局部化后所有驱动关于第 1、2 轴交换反对称，故离零杀死传播仍相当于自由传播。漂移部分用 (1) 的推导，将 $r_jD_i$ 改为 $r_1D_1-r_2D_2$。其初值项在 $m\le\sqrt u$ 为 $O(u^{-1/2})$。对角注入项所需的同坐标修正来自
$$
 D_k^2 p_t
   =\frac{r_k^2}{4\eta^2t^2}p_t
    -\frac{(\tau_{e_k}+\tau_{-e_k})p_t}{4\eta t}.
$$
因 $q_l$ 有界，带 $r_k^2$ 的积分至多 $C m^2/[u(1+m)]$，用 $\int_0^\infty p_t(r)dt\lesssim(1+|r|)^{-1}$。其余积分由 $u^{-1}\int_0^u t(1+t)^{-3/2}dt\lesssim u^{-1/2}$ 控制。故漂移的绝对贡献在该近场至多 $C u^{-1/2}$。

写 $\Delta_k=\tau_{e_k}+\tau_{-e_k}-2$，$B=-2\eta(\Delta_1-\Delta_2)$。扩散导数为
$$
 u B P_uG(r)+\int_0^u q_{u-t}\, t Bp_t(r)\,dt .
$$
由最近邻的 $C_l=H+O((1+l)^{-1/2})$ 得 $q_l=q_\infty+O((1+l)^{-1/2})$，$q_\infty=-\eta\Delta H(0)>0$。初值项至多 $C/\sqrt u$。因 $\sup_r|t Bp_t(r)|\le C(1+t)^{-3/2}$，将 $q_{u-t}$ 换为 $q_\infty$、把上限换成无穷，在所有 $r$ 上总计至多 $C/\sqrt u$（在 $u/2$ 处分段）。所得 $q_\infty\int_0^\infty t Bp_t(r)dt$ 恰是均匀各向异性游走的命中概率 $H_\lambda(r)$ 在零处的导数。其相对游走轴速率为 $\eta(1-2\lambda A_{kk})$。由于轴交换对称，原点 Green 值的一阶导数为零。

最后令 $Q_\lambda=\eta(I-2\lambda A)$。自由格 Green 核的主项为 $[4\pi\sqrt{\det Q_\lambda}\sqrt{r^\top Q_\lambda^{-1}r}]^{-1}$。该渐近及一次参数导数的绝对误差均为 $O((1+|r|)^{-2})$：在 Fourier 原点附近从逆格点符号中减去带光滑截断的 $(k^\top Q_\lambda k)^{-1}$；余项及其参数导数的 $k$ 阶数零、一次和二次导数分别为 $O(1),O(|k|^{-1}),O(|k|^{-2})$。后者在三维可积，沿最大坐标积分分部两次即可。截断的主符号给出的同阶误差由光滑截断或等价的快速衰减卷积得到。归一化到 $H_\lambda(0)=1$ 并求导，由 $\operatorname{tr}A=0$ 得相对值 $-(r_1^2-r_2^2)/|r|^2+O(1/m)$。结合 $H(r)\asymp1/m$ 与上述 $O(1/\sqrt u)$ 误差，得 (4)。

这项校正验证了一个无迹对角应变的近场两点几何响应。它没有识别原 Ising 混合场中的局部应力插入。下面先统一校准其它分量，再检验应变区的局部速率项对远磁窗的贡献。

## 一套速率覆盖全部无迹仿射应变

可在同一固定立方对称基线同时容纳各个无迹分量。此处换用一个新的终端比较族。单祖先基线生成元取
$$
 K=\alpha\sum_i\Delta_{e_i}
   +\delta\sum_{i<j}(\Delta_{e_i+e_j}+\Delta_{e_i-e_j}),
 \qquad \alpha,\delta>0,\quad s_0=\alpha+4\delta ,
$$
其中 $\Delta_d=\tau_d+\tau_{-d}-2$。其低频扩散矩阵是 $s_0 I$。时间仍取 $u=\gamma R$，漂移仍由轴向速率的正负差 $\pm\lambda Rv_i(ax)/(2u)$ 给出。把无向速率的导数同时取为
$$
 \dot c_{e_i}=-2s_0 E_{ii},\qquad
 \dot c_{e_i+e_j}=-s_0 E_{ij},\qquad
 \dot c_{e_i-e_j}=s_0 E_{ij},\qquad E=(\nabla v+\nabla v^\top)/2 .
$$
系数取在复制者的位置。于是 $\sum_d\dot c_d dd^\top=-2s_0 E$，在小参数区间有同一组正速率。紧支光滑延拓不影响下述球内检验。基线的近窗 voter 比较仍由双祖先的命中概率和热核上界得到，有限强度磁输运及分离磁窗的真导数也适用，所需跳幅有固定上界。此族不使用仅有轴向独立跳时的面行列式恒等式。

若 $v(z)=A(z-z_0)$ 在球内成立且 $\operatorname{tr}A=0$，令 $H$ 改取该新基线的相对命中概率，则在相同的 $1\ll m=|x-y|\ll\sqrt u$ 窗口有
$$
 \frac{\partial_\lambda C_u^\lambda(x,y)|_0}{C_u(x-y)}
 =-\widehat r^\top E\widehat r+O_A(m/\sqrt u+1/m),
 \quad \widehat r=r/|r|,\quad E=(A+A^\top)/2 .                        \tag{5}
$$
此式同时覆盖所有无迹对称应变，并使仿射场的反对称部分在极限中消失。

为证 (5)，以下 $P_t,p_t$ 是新相对生成元 $L=2K$ 的热半群。关于基线，$C_s$ 仍立方不变。漂移和扩散两项的线性驱动对 $(r,A)$ 同时施加立方变换时协变。在 $A$ 上作群平均只留下 $\operatorname{tr}(A)I/3=0$。因此这些驱动经自由热核传播后在零点仍取零，可用自由半群解相遇对角上的零边值问题。各个 $r_jD_i$ 满足
$$
 [P_t,r_j]=t J_j P_t,\qquad J_j=[L,r_j]
       =\sum_d 2 c_d d_j(\tau_d-\tau_{-d}).
$$
漂移项的初值贡献为 $\sum_{ij}A_{ij}[r_jD_i+(u/2)J_jD_i]P_uG$，在 $m\le\sqrt u$ 上为 $O(u^{-1/2})$。有限程核仍满足 $\|D_i^k P_uG\|_\infty\le C_k u^{-(1+k)/2}$，例如每段热半群分出同长度的独立轴向热过程，其它跳步作为概率卷积。对角注入贡献含核 $t r_jD_i p_t+(t^2/2)J_jD_i p_t$。逐项有
$$
 \sup_r |r_jD_i p_t(r)|\le C(1+t)^{-3/2},\qquad
 \|J_jD_i p_t\|_\infty\le C(1+t)^{-5/2}.
$$
第一式在 Fourier 环面上对 $(\sin k_i)\exp[-t\ell(k)]$ 作一次 $k_j$ 差商极限或微分，$\ell$ 为 $-L$ 的正符号。所得被积函数在原点附近由 $C(1+t|k|^2)e^{-ct|k|^2}$ 控制；远离原点指数小。第二式直接用两个一阶差分的符号。因此用有界 $q_l$ 积分、再除 $u$，漂移总绝对贡献为 $O(u^{-1/2})$。

扩散算符现在是 $B=2\sum_d\dot c_d\Delta_d$。其项仍为 $u B P_uG+\int_0^u q_{u-t}t Bp_t\,dt$，与均匀各向异性命中概率导数的绝对误差 $O(u^{-1/2})$，如上节。基线误差 $C_l-H=O((1+l)^{-1/2})$ 的证明只使用热核上盖和命中概率与 $1/(1+|r|)$ 可比，这两条对新立方核继续成立。原点 Green 导数关于 $A$ 是立方不变线性泛函，对无迹矩阵为零。相对游走的低频扩散矩阵为 $2s_0(I-2\lambda E)$ 至一阶，故求导给出 (5) 的归一化主项。这里获得的是同一近场磁二点对各几何源的响应；跨尺度的远磁源与局部应力的混合插入仍是不同的检验。

## 加入一个标量方向，同时校准六个分量

在上一节的固定基线上再给每个 $\pm2e_i$ 一个相同的正速率 $\epsilon$。仍以 $K$ 表示完整单祖先生成元，$L=2K$ 为相对生成元，令 $s_0=\alpha+4\delta+4\epsilon$。写 $E=E^0+\tau I$，$\tau=\operatorname{tr}E/3$。定义立方不变的固定微观方向
$$
 B_{\rm iso}=\sum_i(\Delta_{2e_i}-4\Delta_{e_i}),\qquad
 \omega=\left.\partial_\zeta\log\Gamma_{L+2\zeta B_{\rm iso}}(0)\right|_{\zeta=0},
 \qquad \Gamma_L(r)=\int_0^\infty p_t(r)\,dt .
$$
$B_{\rm iso}$ 的二阶空间矩严格为零，Fourier 乘子为 $16\sum_i\sin^4(k_i/2)\ge0$。若 $-L$ 的符号为 $\ell>0$（除零点），则 $\omega\Gamma_L(0)$ 是 $2\widehat B_{\rm iso}(k)/\ell(k)^2$ 在 Brillouin 区的归一化积分，有限且严格为正。$\omega$ 由零几何源的有限程核固定一次。

采用同一组空间局部速率导数
$$
 \dot c_{e_i}=-2s_0 E^0_{ii}-4\tau/\omega,\qquad
 \dot c_{2e_i}=\tau/\omega,\qquad
 \dot c_{e_i+e_j}=-s_0 E^0_{ij},\qquad
 \dot c_{e_i-e_j}=s_0 E^0_{ij}.
$$
每个无向速率增加 $\lambda\dot c_d(ax)$；正负轴向另加前述 $\pm\lambda Rv_i(ax)/(2u)$。这是一个模型族，所有分量使用同一基线、同一个 $\omega$ 和同一磁归一化。小参数时所有实际速率均为正。无迹部分改变扩散矩阵，标量部分改变格点 Green 核在原点的归一。对任意 $A$、$E=(A+A^\top)/2$，在 $v=A(z-z_0)$ 的缓冲球和 $1\ll m\ll\sqrt u$ 窗口，仍得到式 (5)，此时右边含完整的 $E$。

现处理标量下相遇边界的变化。对任意真实驱动先在全格用自由热传播求出零初值解 $V_t$。相遇处具有零边值的导数严格等于
$$
 U_t(r)=V_t(r)-\mathbb E_r[\mathbf 1_{\tau_0\le t} V_{t-\tau_0}(0)] .    \tag{6}
$$
直接将全格 Duhamel 积分按首次到零拆开即可。漂移项使用上一节同一交换子计算。在 $t=u$、$m\le\sqrt u$ 时，$|V_u(r)|\le C_A/\sqrt u$。在原点、任意 $0\le w\le u$ 处，初值项只留下 $O((w^2/u)(1+w)^{-3/2})$，对角注入项由 $u^{-1}\int_0^w C_A(1+t)^{-1/2}dt$ 控制。因此 $|V_w(0)|\le C_A(1+w)^{1/2}/u$。式 (6) 给出相同的 $O(u^{-1/2})$ 漂移上界。此处 $u$ 是预设运行总时间，漂移速率始终用 $1/u$。

扩散驱动的自由解为 $tBP_tG+\int_0^t q_{t-h}h Bp_h\,dh$，其中 $B=2\sum_d\dot c_d\Delta_d$ 取球内常系数。和上节一样，
$$
 V_t(r)=J(r)+O((1+t)^{-1/2}),\qquad
 J(r)=q_\infty\int_0^\infty h Bp_h(r)\,dh
 =\frac{\left.\partial_\lambda\Gamma_{L+\lambda B}(r)\right|_0}{\Gamma_L(0)} .
$$
这里 $q_\infty=1/\Gamma_L(0)$，因为 $H=\Gamma_L/\Gamma_L(0)$。用自由热核上界估计 $\mathbb P_r(t/2<\tau_0<\infty)\le\mathbb E_r[\mathbf 1_{\tau_0>t/2}H(D_{t/2})]\le C(1+t)^{-1/2}$，式中 $D$ 表示相对游走。按 $\tau_0\le t/2$ 与余部拆开 (6)，得
$$
 U_t^{\rm diff}(r)=J(r)-H(r)J(0)+O((1+t)^{-1/2})
       =\left.\partial_\lambda H_{L+\lambda B}(r)\right|_0+O((1+t)^{-1/2})
$$
一致于 $r$。这一步保留了几何源改变相遇概率所带来的归一项。

无迹源给 $J(0)=0$。标量源给 $J(0)=\tau$，且其扩散矩阵的一阶为零。故 Fourier 主项计算给 $J(r)/H(r)=-\widehat r^\top E^0\widehat r+O(1/m)$，减去 $J(0)$ 正好得到 $-\widehat r^\top E\widehat r+O(1/m)$。所有局部化与 $O(m/\sqrt u)$ 的有限时误差同前。对一般光滑宏观磁窗，附加无向速率在计数伴随一侧只产生形如 $\Delta_d(\dot c_d f)$ 的项，总时间 $u$ 的平滑源代价仍为 $O(u/R^2)$。紧支几何源的有限强度磁输运和两两分离磁窗的真导数对这一套速率成立。

六分量校准针对真实终端近场磁二点在仿射坐标变化下的一阶值。标量系数使用格点回返 Green 值，因而是一种具体的局部混合选择。其远磁窗上的实际导数及更一般的局部跃迁限制在下文给出。近场两点校准本身未确定局部应力与原磁场的一般重叠接触。

对这两个具体路径得分，还可直接保留原磁权重作远场检验。单独对无向速率的 $\dot c_d$ 求导，各条分离磁腿的一阶为 $\int_0^u P_s^{\rm one}\sum_d\Delta_d(\dot c_d P_{u-s}^{\rm one}f)\,ds$，$P^{\rm one}$ 是单祖先基线热半群。热卷积与格点差分交换，光滑紧支系数的乘积差分统一为 $O(R^{-2})$，在原磁范数中亦同阶。各腿碰撞的导数误差超多项式小。因此这个由应变局部调节速率得到的实际几何得分，在分离宏观磁源上的完整响应是 $O(u/R^2)+o(1)$，于本时间窗消失。取一个接触非零的相对平移测试，它留下的差额就是整个接触；含 $v$ 的有向漂移项承担了远场值。六分量近场校准没有消除这个差额。要接通两端，需要将漂移响应改写成可由原自旋局部应变插入承担的贡献。

对位移在每个源窗邻域内均为常数的相对平移，上界还可加强并推广。设一阶改动只作用于复制过程的转移（生成元每行之和为零，可改变总跳率），在微观时刻 $l$ 写成 $\mathcal B_l=\sum_{\alpha}q_{\alpha,l}(\eta)(T_{\alpha,l}-I)$。其中 $T_{\alpha,l}$ 是可随机的构形改动，所有被改自旋均在应变区的 $o(R)$ 邻域，离任一磁窗至少 $dR$，$d>0$。只需 $\sum_\alpha\|q_{\alpha,l}\|_\infty$ 一致为 $R$ 的某固定次幂上界；系数可依赖自旋。对任意固定磁源积 $\mathcal P$，Duhamel 的被积项为 $\mathbb E_0[\mathcal B_l P^{\rm voter}_{u-l}\mathcal P(\eta_l)]$。在同一组基线箭头上计算 $T_{\alpha,l}-I$ 两端：若反向祖先在时刻 $u-l$ 的所有端点都落在改动区域之外，自旋乘积之差逐构形为零。任意一个祖先在时间 $u=\gamma R$ 越过 $dR$ 的概率至多 $Ce^{-cR}$，多祖先允许合流，磁窗彼此可以重叠。磁腿取绝对权求和只损失 $(CR^3/A_R)^n$。故总响应至多 $R^C e^{-cR}$。在上述非零接触测试上，此类应变区跃迁的几何调节整体失败，即使以固定高次幂放大。证明只用跃迁生成元的差分形式。原 Gibbs 权重中与远磁源有长程关联的局部作用插入并不满足这个消元条件。
