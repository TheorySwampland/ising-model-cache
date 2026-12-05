# 固定第一枚无限磁源，第二枚在小胞内取点

在三维临界零场最近邻原自由态，假设所有方差归一化磁场子列高斯。沿一列 $r\to\infty$，用 $U\asymp u_r$ 归一的原磁两点测度趋于无接触原子的非零核 $C$。取两份独立有源临界 IIC，第一枚的起点是指定格点 $x_r$，$x_r/r\to x$。第二枚起点 $z$ 从 $y$ 附近的格胞取样，独立于两流。所测的 $K_{x_r,z}$ 是两份真实整数流总图中含两个起点的无限分量。这两点在同一分量几乎必然成立，是 $rG(re_1)\to0$ 下三维双 IIC 的一端性。[两个不同近根与总图的唯一无限分量](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

令第二胞的格权为 $\rho_r(z)$，是平移至 $ry$、半宽 $\delta r$ 的固定非负光滑 bump 除以其站权和。先令 $r\to\infty$，再取 $\delta\downarrow0$。对任意光滑非负紧支撑 $h$，都有
$$
 E\exp\!\left[-U^{-1}\sum_{w\in K_{x_r,z}}h(w/r)\right]
     \ \longrightarrow\ v_h(x)v_h(y),\qquad
             v_h=(I+C h)^{-1}\mathbf1 .                                \tag{1}
$$
因此整枚真实分量的局部占站测度趋于**两条独立从属 Brownian 过程的占时测度之和**，它们分别从 $x,y$ 出发，Green 核同为 $C$，各走至自己的寿命终点。容许 $x=y$。第一枚源可始终钉在格原点；只须散开第二枚。正对数幂分支还可在同一格极限中取 $\delta=(d_{Cr}^\square)^\kappa$，任意固定 $0<\kappa<1/12$。若按原平方泡抽半径，在其短距包络有统一常数的高份额上可用同一选择。两源在格上的距离此时仍可能远大于一。[单 IIC 的极限及真正同格点双源夹界](incipient-magnetic-occupation.md)

## 一枚无穷磁端的标量鞅

在普通双无源图的有限支撑各站以速率 $V_w/U$ 开钟，$V_w=h(w/r)$；$D_t$ 是删去响钟分量的余域。$H_t(u)=\lim_{|b|\to\infty}G_{D_t}(u,b)/G(0,b)$ 取上一工作页的磁端。先固定所有格盒再送 $b$ 到无穷，$H_0=1$、$0\le H_t\le1$。在固定倍盒 $Q$ 上写 $N=r^3$、$\langle f,g\rangle=N^{-1}\sum f_u g_u$、$T_t=G_{D_t}/U$、$P=T_0$。$H_t$ 的条件漂移是 $-T_t V H_t$。这里需要一个比单源均值更强的结论。记 $d=d_{Cr}^\square$，$C$ 作为盒的倍率时取充分大常数，并令
$$
 E_r=\inf_{1\le l\le c r}
 \left\{\frac{u_{C'l}}{U}
            + d\,\frac{q(\lfloor c'l\rfloor)}{U/N}\right\}.
$$
对任何确定格测试 $f$、每个固定终时 $s>0$ 有
$$
 E\left|\langle f,H_s-(I+sPV)^{-1}\mathbf1\rangle\right|^2
 \le C_{s,h}\big(\sqrt d\,\|f\|_\infty^2+E_r\|f\|_2^2\big).
                                                                        \tag{2}
$$
$E_r\to0$ 只需无白原子。第一项是单个远端的磁腿价格；这里没有要求远端的自方差受 $U$ 控制。

在任一已揭余域 $D$，锚在 $w$ 的普通双无源簇记为 $C_w$。对有限远端 $b$，单根平方损式给
$$
 E_{00,D}\!\left[(G_D(b,Y)-G_{D-C_w}(b,Y))^2\right]
 \le G_D(b,w)\,[-\kappa_{4,D}(\sigma_b,\sigma_w,|Y|,|Y|)].
$$
$|Y|$ 表取每个磁系数的绝对值；对有号测试先由各个删损非负作此上盖。取 $Y=\sum f_u\sigma_u$，再将 $w$ 用 $V_w/U$ 求和。负四阶逐槽、逐键单调，$M=\sum_{u\in Q}\sigma_u$，故归一标量 $\langle f,H_t\rangle$ 的条件平方跳率至多
$$
 \frac{C\|f\|_\infty^2}{U N^2}
 \limsup_{b\to\infty}
 \frac{\max_{w\in Q}G(b,w)}{G(0,b)^2}\,
                      [-\kappa_{4,H}(\sigma_b,M,M,M)]
       \ \le C\|f\|_\infty^2\sqrt d .                                \tag{3}
$$
最后用混合 Lee–Yang 磁谱。零场 $m_b(tM)/t$ 的 Stieltjes 表示中，全部逆平方零点不超过 $\sqrt{-\kappa_4(M^4)/12}$，总权为 $G(b,M)$。比较一次矩给 $-\kappa_4(\sigma_b,M,M,M)\le C G(b,M)\sqrt{-\kappa_4(M^4)}$。远端先离开固定盒，$G(b,M)/G(0,b)\sim |Q|=O(N)$ 而 $\sqrt{-\kappa_4(M^4)}\le C N U\sqrt d$。这正好消去 (3) 的两个远腿规范。[单根平方损的有限图式 (2)](fixed-clock-magnetic-root.md) · [任一远磁端的混合 Lee–Yang 支撑](anchored-vertex-scale.md#只留一个没有方差上盖的槽)

对终端 $f$ 取 $b_t=(I+tVP)(I+sVP)^{-1}f$、$R_t=P(I+tVP)^{-1}$。$\|b_t\|_2\le C_{h,s}\|f\|_2$，并有 $\|b_t\|_\infty\le C_{h,s}\|f\|_\infty$。无穷范数可先把 $P$ 换成格 Markov 参照 $\widetilde P=F(\mathcal L)/U$。其带钟 Green $\widetilde P_s$ 非负且受原核上盖，$(I+s V\widetilde P)^{-1}=I-sV\widetilde P_s$ 的绝对行和有界。固定倍盒上 $\|P-\widetilde P\|_{\infty\to\infty}\le Cr^{-\zeta}$，故相同界传回 $P$。对确定 $w$，$(T_t w)$ 的向量鞅条件平方跳率至多 $C E_r\|w\|_2^2$ ，由将两个钟站的距离按 $l$ 切开、对其余端的平移平方平均得到。于是 $(T_t-R_t)b_t$ 的线性漂移及初值零给 $\sup_{t\le s}E\|(T_t-R_t)b_t\|_2^2\le C_{h,s}E_r\|f\|_2^2$。[原格参照的行和误差](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md) · [平移平方跳 (2)](bubble-short-magnetic-root.md) · [终端向量在同一余图的漂移 (3)](protected-root-distance-order.md)

现在标量 $\langle b_t,H_t\rangle$ 的漂移为 $\langle(R_t-T_t)b_t,VH_t\rangle$，其时间积分均方至多 $C_{s,h}E_r\|f\|_2^2$。它的标量鞅由 (3) 付 $C_{s,h}\sqrt d\,\|f\|_\infty^2$。把两项合并即为 (2)。这个步骤保住同一次删域里的两个磁端，未将平方平均改成均值的平方。

## 两源中只需散开一枚

固定格点 $i,j$ 时，钟未触及含源分量的概率为 $E_{00}H_s(i)H_s(j)$。在有限远端先揭所有响钟分量，两个剩余磁腿在同一删域相乘；送两端至无穷用局部成员的有限见证。对第二源代入 $f=N\rho_r$，实际总分量的 Laplace 变换即是 $E[H_s(x_r)\langle f,H_s\rangle]$。首因子有界，由 (2) 可将第二因子替为确定的预解平均。均值 $E H_s(x_r)\to v_{sh}(x)$ 来自单 IIC 的固定起点定理。对缩向 $y$ 的 bump，参照从相近起点出发所见的平均钟量之差受 $h$ 的连续模乘固定倍盒的 Green 行和上盖；加格参照误差即得确定平均趋向 $v_{sh}(y)$。取 $s=1$ 得 (1)。任意多个势可作非负线性组合，一访上盖 $P(w\in K_{i,j})\le G(i,w)+G(j,w)$ 给局部紧性，所以该式确定总占站的测度律。

若 $\delta$ 随 $r$ 缩小，$\|f\|_\infty\le C\delta^{-3}$、$\|f\|_2^2\le C\delta^{-3}$。正对数幂包络给 $E_r\le C\sqrt d$。在平方泡高份额短距包络 $3/2<b<2$ 上有 $E_r\le C_b d^{(3-b)/3}$。二者都使 (2) 在 $\delta=d^\kappa$、$\kappa<1/12$ 时趋零；原下界 $d\ge r^{-o(1)}$ 保证胞内仍有许多真站。

取 $x=y=0$ 并用同一钟实验。真正同格点双源的 Laplace 变换与仅将第二枚散开的双源之差，等于
$$
                       \operatorname{Var}_{00}H_s(0)+o(1).            \tag{4}
$$
故余下的同点差能够直接用同一原格上两种实际起点制备读出。物理上合并的两枚起点与在宏观坐标合并而格上仍可分开的两枚起点在此有明确的误差项。要将 (4) 继续配到原宏观四点，需要独立控制起点附近的删域磁势涨落，或在保持两个原远端时使用这一估计。

## 一端退到无穷时同一磁损根的半径

对普通 $C_0$ 用 $p_C(z)=1-H_{H-C}(z)$；在删点上取一。$B_r$ 是 $Q_{Cr}(0)$ 内非负磁窗，系数至多 $C/U$，且 $G(0,B_r)=1$。以 $Z_\infty=\sum_z B_r(z)p_{C_0}(z)$ 重新取权。这是恰有一枚真端已经退到无穷、另一端留在 $r$ 窗内的磁损律，$E_{00} Z_\infty=1$。式 (3) 还推出逐锚的
$$
 E_{00} Z_\infty^2\le C\sqrt d/h_r,\qquad
 E_{00}[Z_\infty;\operatorname{rad} C_0>l]
         \le C d^{1/4}\sqrt{q(cl)/h_r},\qquad 1\le l\le r .         \tag{5}
$$
确实，把锚与 $B_r$ 同时平移到 $y\in Q_r$，无限端的规范在固定平移下相同。所移的全部 $B_r$ 可用同一枚扩大常数倍的 $M/U$ 上盖。将单根平方损式对 $y$ 求和，混合 Lee–Yang 上盖正是 (3) 的未归一估计，再除以锚数和 $U^2$ 就给首式。次式是 Cauchy–Schwarz 及普通双无源一臂率上盖。

另一端亦可留在 $R\gg r$ 处。设 $A_R$ 非负、$G(0,A_R)=1$，它所有 $O(r)$ 平移均有同一非负磁源 $\widetilde A_R$ 逐站上盖，$G(y,\widetilde A_R)\le C$ 对全部 $y\in Q_{C'r}$ 成立。这由正对数包络自动给出，远窗可取离锚 $\Theta(R)$ 的固定比例平滑窗。此时 $Z=\Delta_{C_0}G(A_R,B_r)$ 同样满足 (5)，一致于两端的尺度比。为证，对每个 $y$ 按 $A_R(b)G(y,b)/G(y,A_R)$ 抽 $b$ 后用 Jensen 及单站平方损，有
$$
 E_{00}\!\left[(\Delta_{C_y}G(A_R,B_r))^2\right]
 \le G(y,A_R)[-\kappa_4(A_R,\sigma_y,B_r,B_r)] .                   \tag{6}
$$
这里左侧表示该实际损失的平方期望。两源与锚共同平移，分别用 $\widetilde A_R,M/U$ 上盖，将 (6) 对 $y$ 相加再除以锚数，得到与无限端相同的界。

正对数幂支因此令这份混合磁损取权的根半径为 $O_{\mathbb P}(r d^{1/3})$，即便另一枚端已在无穷远。再取 $r=\lfloor R^\theta\rfloor$、$0<\theta<1$，并将 $B_r,A_R$ 都放在离锚固定比例的实窗。取 $l=r d^\kappa$、$0<\kappa<1/3$，(5) 的混合大根权趋零，小窗自损的大根权由同尺度平方损也趋零。大窗的自损根却以正常数概率跨过 $r$。代入[有号远近窗的半径分类恒等式 (3)](magnetic-loss-annular-continuation.md)得
$$
 E_{00}\!\left[\mathbf1_{\{\operatorname{rad} C_0\le l\}}
       \{\operatorname{Var}_{H-C_0}(A_R-B_r)-\operatorname{Var}_H(A_R-B_r)\}
       \right]\ge c_\theta .                                          \tag{7}
$$
在这笔未归一均值中，整个所删原根处于预定的 $o(r)$ 小盒，离两个**事先指定且完整保留**的磁窗至少 $c r$。先前的近端扣除和较大半径选择在这项单根试验中均可撤回。在选根后直接证明这两个真窗的有号方差增益为 $o(1)$，即可排除此正对数分支。
