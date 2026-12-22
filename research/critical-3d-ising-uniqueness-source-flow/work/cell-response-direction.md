# 固定自旋胞的磁响应方向及边界放大

在题面的三维临界零场无限自由态中写 $b_R=b(1/R)$、$N_R=R^3b_R\asymp\sqrt{R^3/\chi_R}$。外场为 $b_R f(\cdot/R)$，用 $P_f,E_f$ 表示这一真实带场律。先取 $f$ 为有限个正强度平移高斯的和；中心、观察位置可在任一固定宏观紧集内移动。记 $m_R(v;f)=E_f\sigma_v$。下文始终允许全部实半径。

对任意固定有限自旋胞 $D\ni0$，每种格点图样 $\alpha\in\{\pm1\}^D$ 有一个由原零场选出的系数
$$
 c_D(\alpha)=\lim_{|y|\to\infty}
 \frac{P_0(\sigma_D=\alpha\mid\sigma_y=+)-P_0(\sigma_D=\alpha)}{G(y)}.
                                                                    \tag{1}
$$
它独立于远端方向。令 $p_\alpha=P_0(\sigma_D=\alpha)>0$。对格点 $v/R$ 在紧集内一致有
$$
 \frac{P_f(\sigma_{v+D}=\alpha)-p_\alpha}{m_R(v;f)}
       =c_D(\alpha)+o(1).                                             \tag{2}
$$
故任意两次充分晚的实验，即使源、位置或原场切线不同，归一后的整个有限胞概率响应之差一致趋零。系数满足 $\sum_\alpha c_D(\alpha)=0,\ c_D(-\alpha)=-c_D(\alpha)$。对任意有限胞观测 $O$ 置 $c(O)=\sum_\alpha O(\alpha)c_D(\alpha)$。

证明还给真格键上的首阶差。若 $O$ 是奇观测，且 $c(O)\ne0$，则 $E_f O(\tau_v\sigma)$ 在紧集内最终与 $c(O)$ 同号，且
$$
 R\log\frac{E_f O(\tau_{v+e_1}\sigma)}{E_f O(\tau_v\sigma)}
    -R\log\frac{m_R(v+e_1;f)}{m_R(v;f)}\longrightarrow0 .           \tag{3}
$$
任意奇观测，不论系数是否为零，还满足
$RN_R(E_f O(\tau_{v+e_1}\sigma)-E_f O(\tau_v\sigma)
-c(O)[m_R(v+e_1;f)-m_R(v;f)])\to0$。这直接比较同尺度上的原格键差，随后 (2) 可跨任意晚尺度比较。格键共同留下的磁化剖面对数斜率仍可能依切线变化。[已有格键读数及原格平移公式](bond-magnetization-response.md)

## 两端电流与固定胞投影的来源

对胞内奇基数集合 $A$ 取有限边集 $P_A$，使其模二边界为 $A\triangle\{0\}$。令 $t=\tanh\beta_c$，对单个真实电流的奇偶 $\zeta_e=n_e\bmod2$ 定义 $T_A=\prod_{e\in P_A} t^{1-2\zeta_e}$。奇边展开在 $P_A$ 上取对称差给
$\mu(\sigma_A\sigma_y)/G(y)=E^{0y}T_A$，其中 $\sigma_A=\prod_{a\in A}\sigma_a$。故 $\lambda_A=E^{0\infty}T_A$ 为此比值的全方向极限。两个固定奇集合相距 $|y|\to\infty$ 时，在两端的不交边上翻转，电流的两窗混合给 $\mu(\sigma_A\sigma_{y+B})/G(y)\to\lambda_A\lambda_B$。偶集合的单端系数为零。用有限 Walsh 展开即得 (1)。特别地，$G(y-u)/G(y)\to1$ 对每个固定位移 $u$ 成立。极限的存在来自单端式，平移给其随 $u$ 乘法，反演对称给 $u,-u$ 的极限相等且为正。[Panis，定理 2.5 (2.8)–(2.9) 和定理 3.1](https://arxiv.org/html/2406.15243v2#S2.SS1)

此前原模型的固定局部奇观测投影及其扩展已经证明，对任一固定奇 $O$ 和光滑紧窗 $w$，
$$
 \left\| b_R\sum_v w(v/R)\,[O(\tau_v\sigma)-c(O)\sigma_v]\right\|_2
             \longrightarrow0.                                      \tag{4}
$$
短距项只占 $O_w(1/\chi_R)$，远距项的协方差绝对值由上面的两端式给 $o(1)G(v-u)$。这是格距为实数时同一求和估计。此前亦有局部及可求和尾奇观测的完整实源替换。本稿采用这些投影作为输入；下面要控制的是带源态在一个固定胞内的逐图样导数、格键差和信息量。[原模型固定胞定理 (1)–(2)](../../critical-3d-ising-lorentzian/work/local-spin-projection.md) · [既有非线性奇源与实指数矩替换](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/quasilocal-odd-matching.md)

## 在一枚固定胞上恢复任意位置导数

用格点 $0$ 的实际奇标记定义对实位置 $x$ 连续的剖面
$$
 P_R^O(f,x)=N_R\frac{E_0[O(\sigma)e^{Y_R(f(x+\cdot))}]}
                         {E_0 e^{Y_R(f(x+\cdot))}} .
$$
在 $x=v/R$ 处由平移不变性恰为 $N_R E_f O(\tau_v\sigma)$。高斯中心与位置允许复移，在每枚固定复紧集用一个正快降包络 $F$ 盖住各测试绝对值。对 $\sigma_A$ 的分子展开真实磁矩，原格 Wick 上盖中至少一枚胞内自旋须与带窗槽配对，这条腿至多 $C_F b_R\chi_R=O_F(N_R^{-1})$。内内配对至多一，窗窗配对由固定窗方差上盖支付，其余内外腿亦有界。若有 $k$ 枚带窗槽，相对标准的高斯矩系数只多依 $|A|$ 的多项式因子和 $C_F^{k+1}$；除 $k!$ 后全盘可和。有限 Walsh 和给任意固定奇 $O$ 的分子乘 $N_R$ 后也是复局部有界。分母实轴至少一；其复导数局部有界，所以每个实紧集均有一片统一无零复邻域。各剖面在这些邻域成正规族。

对任意实际切线及任意 $w\in C_c^\infty$，格和
$R^{-3}\sum_v w(v/R)(P_R^O(f,v/R)-c(O)P_R^\sigma(f,v/R))$
等于 (4) 的残量在 $e^{Y_R(f)}/E_0e^{Y_R(f)}$ 下的期望。倾斜密度 $L^2$ 一致有界，故该格和趋零。任一抽出的解析差剖面因而在全部 $w$ 上为零。结合原自旋剖面的切线识别及唯一延拓，得到
$$
 P_R^O(f,x)\longrightarrow c(O)P_\mu^\sigma(f,x)
 \quad\text{沿 }Y_R\Rightarrow\mu,
                                                                    \tag{5}
$$
且有每个固定阶位置导数的局部一致收敛。若中心也变化，可同时抽取复中心，再由实参数取稠密集及连续性识别。特别地，$P_R^O-c(O)P_R^\sigma$ 的每个固定阶导数沿全实半径趋零。将一阶导数沿从 $v/R$ 到 $(v+e_1)/R$ 的线段积分即给未取对数的格键式。原 $P_R^\sigma$ 在实紧集有一致正下界，由单窗的一条正磁腿及分母上界得到。若 $c(O)\ne0$，对 $\log|P_R^O|-\log P_R^\sigma$ 作相同积分即得 (3)。无需从定性电流混合中取得 $o(R^{-1})$ 的误差速度。

对于偶胞标记 $A$ 还须减普通零场期望。若 $A,B$ 均偶，电流换源给
$$
 0\le\operatorname{Cov}_0(\sigma_A,\sigma_B)
 \le \sum_{a\in A,b\in B}
       G(a-b)\,\mu(\sigma_{A\setminus a}\sigma_{B\setminus b}).
$$
原协方差对应 $A\triangle B,0$ 双流中存在含奇数个 $A$ 标记的分量，故该分量有一对相连的 $A,B$ 标记；将这对换源并舍弃事件即可。重复格点保留原标签，重合两槽的单次换源为空；也可先在外叶表达。剩下的两列标记均奇，用 Wick 上盖必再有一条跨腿。将 $B$ 中每槽给快降包络 $b_R F$，两条腿各花 $O(N_R^{-1})$，同样的绝对可和级数给
$$
 E_f\sigma_{v+A}-E_0\sigma_A=O_{A,f}(N_R^{-2}).
$$
该估计对实紧位置一致；用复紧包络也可取每个固定位置导数。对图样指标取奇偶分解、代入 (5)，再除 $m_R(v;f)\asymp N_R^{-1}$，即得 (2)。

## 固定胞的信息量

定义 $S_D(\alpha)=c_D(\alpha)/p_\alpha,\ I_D=E_0 S_D^2$。全体图样概率严格为正，(2) 的概率向量和为一。有限单纯形内二阶 Taylor 展开给
$$
 D_{\rm KL}(P_f^{v+D}\Vert P_0^{D})
        =\tfrac12 I_D\,m_R(v;f)^2+o(m_R(v;f)^2).                    \tag{6}
$$
此处以平移识别同形胞。对两个任意晚半径、两个正源的概率向量，记相应单自旋磁化为 $m_1,m_2$。相同展开把相对熵写成 $\tfrac12I_D(m_1-m_2)^2+o(m_1^2+m_2^2)$。(1) 使各有限胞上的 $S_D$ 相容，若 $D\subset E$，则 $E_0[S_E\mid\sigma_D]=S_D$。而且
$S_D(\alpha)=\lim_{|y|\to\infty}E_0[\sigma_y\mid\sigma_D=\alpha]/G(y)$。
原 Gibbs 规格使这个函数只依赖 $D$ 的内顶点边界，FKG 使它递增，翻转自旋使它为奇函数。

对半边长 $L$ 的立方 $D$，有 $\|S_D\|_\infty\le|\partial D|$。最大值发生在全正边界。把边界逐点用正外场钉牢，GHS 使目标站磁化对这些正场次可加；单个正自旋钉在 $u$ 所致的磁化恰为 $G(y-u)$。相加、除以 $G(y)$ 并令 $|y|\to\infty$ 即得，负端由对称性控制。

在同一立方记 $M_D=\sum_{u\in D}\sigma_u,\ s_D^2=\operatorname{Var}_0M_D\asymp L^3\chi_L$。因为 $c(\sigma_u)=1$，有 $E_0 S_D M_D=|D|$。于是
$$
 I_D\ \ge\ |D|^2/s_D^2\ \gtrsim\ L^3/\chi_L,\qquad
 E_0|S_D|\ \gtrsim\sqrt{\frac{L^3}{\chi_L}}.                         \tag{7}
$$
第一式由 Cauchy–Schwarz。对第二式取 $s=s_D,\ M=M_D,\ A>1$，令 $T_A=\max(-1,\min(1,M/(As)))$。函数 $M-AsT_A$ 与 $M^3/(3A^2s^2)-(M-AsT_A)$ 都是递增奇函数。故与远端自旋 $\sigma_y$ 的相关非负；又 $E_0[\sigma_y M^3]\le3 E_0[\sigma_y M]s^2$。于是
$$
 (1-A^{-2})|D|/(As)\le c(T_A)\le |D|/(As).
$$
用 $A=2$ 及 $c(T_A)=E_0 S_D T_A\le E_0|S_D|$ 得 (7)。将 $T_A$ 取零场下给定 $\partial D$ 的条件期望，因 $S_D$ 边界可测，系数不变。最优有界解码器可取 $\operatorname{sign}S_D$，在零处赋零。

## 预设增长的边界上读取原格键

在以 $v$ 为中心、半边长 $1\le L\le R/4$ 的对称格立方 $D_v$ 上，定义同形边界读数
$$
 B_{v,L,A}=E_0[T_A\mid\sigma_{\partial D_v}],\qquad
 M=\sum_{u\in D_v}\sigma_u,\quad s^2=E_0 M^2,\quad A\ge1 .
$$
它是仅依一层实际边界自旋的递增奇函数，取值在 $[-1,1]$，可由原零外场、给定边界的有限胞 Gibbs 规格计算。对固定正高斯源及上述紧宏观位置有
$$
 \left|\frac{As}{|D_v|}\frac{E_f B_{v,L,A}}{m_R(v;f)}-1\right|
 \le C_f\left[e^{-A^2/2+C_f A}+(L/R)^2+
                      \frac{\chi_{C L}}{\chi_R}\right].               \tag{8}
$$

先付截断误差。记 $H=Y_R(f),\ u=E_0 MH,\ v_H=E_0H^2$，则 $u>0,\ u/s\le\sqrt{v_H}\le C_f$。由自旋翻转及 FKG，任一递增奇函数在非负场下期望非负。由于 $1_{\{|M|>As\}}\le\cosh(AM/s)/\cosh(A^2)$，比较从零起的原函数可得
$$
 0\le E_f[M-AsT_A]
 \le\frac{s}{A\cosh(A^2)}E_f\sinh(AM/s).
$$
两份非负空间权允许把 $E_0[e^H\sinh(AM/s)]$ 的绝对收敛级数逐项用带真实协方差的 Wick 配对上盖，其高斯和恰为 $e^{v_H/2+A^2/2}\sinh(Au/s)$。又 $E_0[M e^H]\ge u$。用 $\sinh(t)/t\le e^t$ 除两式，即得第一项的相对误差。

再付条件预测误差。冻结实际边界后，胞内态从无外场规格到有 $b_R f$ 的规格按随机偏序递增。由于 $M-AsT_A$ 是递增函数，$As$ 倍的 $T_A$ 条件期望变化介于零与条件总磁化的变化之间。在胞内实外场上积分二点协方差；Ding–Song–Sun 的任意实场上盖允许固定边界产生正负不一的有效场，给条件磁化变化至多 $C_f b_R |D_v|\chi_{C L}$。边界本身的自旋在两次条件期望中相同。对真实带场边界求平均即得 $0\le As\, E_f(T_A-B_{v,L,A})\le C_f b_R |D_v|\chi_{C L}$。除以 $|D_v|m_R(v;f)$，用 $N_R m_R(v;f)\ge c_f$、$N_R b_R\asymp1/\chi_R$，付清 (8) 的最后一项。[Ding–Song–Sun 的任意外场协方差比较](https://arxiv.org/abs/2107.09243)

最后 $E_f M$ 是胞内实际一阶磁化之和，$N_Rm_R(w;f)=P_R^\sigma(f,w/R)$。此剖面在稍大紧集上的一、二阶导数一致有界，$D_v$ 对称使线性项精确相消。故 $E_f M/(|D_v|m_R(v;f))=1+O_f((L/R)^2)$，证毕。

例如全程预定 $L=\lfloor R^{1/8}\rfloor,\ A=\sqrt{K\log R}$，$K$ 为足够大的固定数。通常红外上盖与已有原格下盖给
$\chi_{C L}/\chi_R\le C R^{1/4-4/3}=C R^{-13/12}$。故 (8) 的相对误差为 $O_f(R^{-13/12})$，且真实边界读数相对单个自旋的响应至少放大 $c_f R^{1/16}/\sqrt{\log R}$。在一个邻点使用同形、同 $L,A$ 的解码器，正的换算常数在比值中精确相消，从而
$$
 \left|R\log\frac{E_f B_{v+e_1,L,A}}{E_f B_{v,L,A}}
       -R\log\frac{m_R(v+e_1;f)}{m_R(v;f)}\right|
                \le C_f R^{-1/12}.                                   \tag{9}
$$
这保证同一指定增长方案的两个任意晚格距，真实格键差的替换误差为两个负幂之和。使用的绝对易感率下盖为 $\chi_R\gtrsim R^{4/3}$，此处无需严格异常幂。公式 (8)–(9) 支付边界磁响应的尺度及放大量，尚须确定共同留下的宏观磁化剖面。[原格易感率下盖](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)
