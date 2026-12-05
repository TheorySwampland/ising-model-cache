# 无限磁根占了多少格胞与无源簇的反向一臂

取三维最近邻精确临界无限自由态，写 $g(x)=G_c(0,x)$、$u_r=\sum_{Q_r}g(z)$、$h_r=u_r/r^3$。$K^1_x$ 是一份 $x\infty$ 有源电流加独立真空的完整根，$K^2_x$ 是两份独立 $x\infty$ 有源流总图的根。本文把[同一点双臂占时的足迹条件 (6)](coincident-incipient-magnetic-pair.md#一枚单源簇的空间足迹可代替振幅条件)换为一枚有限实盒对远处**普通双无源根**的作用。不需要知道同一次命中在盒中留下多少站。

## 先取远点极限的原格数

对确定的非空有限站集 $S$，令 $C_b$ 为两份独立无源电流的 $b$ 分量。定义
$$
 A(S)=\lim_{|b|\to\infty}\frac{\Pr_{00}(C_b\cap S\ne\varnothing)}{g(b)^2}.
$$
在有 IIC 极限且固定格移的远端磁腿比趋一的当前分支，有
$$
 A(S)=\sum_{y\in S} E\frac1{|K^2_y\cap S|}
     =\lim_{|x|\to\infty}
           \frac{\Pr(K^1_x\cap S\ne\varnothing)}{g(x)} .              \tag{1}
$$
第一式在格上去标。对每个已连通报告用 $|C_b\cap S|^{-1}$ 分摊给 $S$ 中各实际命中站。给 $b\leftrightarrow y$ 后总整数恰是两份独立 $yb,yb$ 的总图，权为 $G_c(y,b)^2$。各项送远端到无穷，有限站集的成员可用唯一无限分量的有限见证传极限。证明末式时，在 $S$ 各站用同一剂量 $T$。已有的远端清除恒等式给
$$
 \lim_{|x|\to\infty}\frac{E[1-e^{-T|K_x^1\cap S|}]}{g(x)}
       = \sum_{y\in S}E\frac{1-e^{-T|K^2_y\cap S|}}{|K^2_y\cap S|}.
$$
两端用整数计站，在命中时至少有一站，硬指标与软指标之比介于 $1$ 和 $(1-e^{-T})^{-1}$，再送 $T\to\infty$ 即得 (1)。此处 $S$ 固定，不需要远端极限对增长的站表一致。[同端换色及格站成员的极限](incipient-vacuum-magnetic-loss.md) · [单臂从无穷回望的有限剂量恒等式 (11)](incipient-root-mass-balance.md#真双-iic-的平方损与单臂回望)

同一真空清除还给点态及有限源的比较。只在 $S$ 各站以速率一开钟，至 $t$ 的余图为 $D_t$。对固定非负有限权 $f$ 写 $F=\sum f_x\sigma_x$，有
$$
 \left[\sum_xf_x\Pr(K_x^1\cap S\ne\varnothing)\right]^2
 \le A(S)\,G_c(F,F)\Pr^{FF,0}(K\cap S\ne\varnothing).              \tag{1a}
$$
确实，将 $E H_{D_t}(x)$ 的准确漂移从零积分至无穷，左边开方即 $\int_0^\infty\sum_{y\in S}E[G_{D_t}(F,y) H_{D_t}(y)]\,dt$。两因子各自的平方积分分别为 $G_c(F,F)-E G_{D_\infty}(F,F)$ 及 $A(S)$。前者由余图磁腿的一访漂移给出，亦即原 $FF+0$ 磁根确实命中 $S$ 的未归一权；后者由 $E H_{D_t}(y)^2=E\exp(-t|K_y^2\cap S|)$ 积分得到。Cauchy–Schwarz 给 (1a)。特别 $f=\mathbf1_{\{x\}}$ 给逐点上盖 $\Pr(K_x^1\cap S\ne\varnothing)^2\le A(S)\Pr_{00}(C_x\cap S\ne\varnothing)$。只关心单 IIC 足迹时，直接取 $S=Q_\ell$、$f=r^{-3}\mathbf1_{Q_{Lr}}$，有 $P_\ell(r)^2\le C_L h_r A(Q_\ell)$，也可保留另一枚普通有限源的实际命中率。此处 $S$ 的半宽与边长相差固定倍数。

以边长 $\ell$ 的整格立方 $S_\ell$ 定义无量纲量
$$
                      a_\ell=\frac{u_\ell}{|S_\ell|}\,A(S_\ell).
$$
若平移整个 $\ell$ 格胞网的原点，平移在一胞内的所有格剩余类上独立均匀，记 $W_\ell$ 为含原点的格胞。则 $a_\ell=E[u_\ell/|K^2_0\cap W_\ell|]$。随机移胞保留源点相对盒壁的真实位置。对正对数包络 $g(re_1)\asymp r^{-3/2}[\log(2+r)]^\alpha$、$\alpha\ge0$，有 $c\le a_\ell\le C[\log(2+\ell)]^{4\alpha+1}$。下盖用双 IIC 一访上盖 $2g$ 及 Jensen；上盖直接将[真单胞命中界 (10)](incipient-crossing-renewal.md)用于 (1) 的第三项。该上盖并未给 $a_\ell$ 一致有界。

## 从含原点的胞返回宏观足迹

固定 $L<\infty$，对 $1\le\ell\le r/8$ 记
$$
 P_\ell(r)=r^{-3}E\big|\{z\in Q_{Lr}:\operatorname{dist}_\infty(z,K^1_0)
                                                \le\ell\}\big|.
$$
每个 $M\ge1$ 均有
$$
        P_\ell(r)\le C_L/M+C_L M h_r A(S_\ell).
                                                                  \tag{2}
$$
同式对 $K^2_0$ 成立。在同一钟图分别测 $E H$ 和 $E H^2$ 的硬钟极限，每个确定有限盒的单根命中率至多为双根命中率，故只需处理双根。取独立均匀平移的格胞网。一枚被访的 $\ell$ 胞对增厚体积至多贡献 $C\ell^3$；只需计 $Q_{(L+2)r}$ 内的命中胞。对这每一份样本，胞数是其访站各付 $1/|K^2_0\cap\operatorname{cell}(x)|$ 之和。保留 $E(0)=\{|K^2_0\cap Q_{(2L+5)r}|\le M u_r\}$，其余样本只贡献 $C_L/M$，由双根一访给出。给每一实际 $x\in Q_{(L+2)r}$ 发其胞倒数份额。双 IIC 的换根恒等式可保留这个独立平移的网；换根后，收到的份额恰是含原点胞的倒数乘满足 $E(x)$ 的可能发送站数。若存在一个这样的 $x$，整个发送窗口均在 $Q_{(2L+5)r}(x)$，发送站数至多 $M u_r$。将此上盖乘 $C\ell^3/r^3$ 并用 (1) 即得 (2)。整个推导只按实际命中胞付一次，不要求随机胞含以原点为心的固定比例球。[真实双无限根的换根（式 (5) 后）](incipient-crossing-renewal.md#同一真实双源根从指定原点的退出与返回)

例如在正对数幂分支，若 $a_\ell$ 对所有充分大的 $\ell$ 有界，则先令 $r\to\infty$ 再令 $\ell/r=\delta\downarrow0$，(2) 给出 (6) 的零体积分数。还可允许这个逆矩发散。设在一列相应无白尺度，某个固定非负光滑测试的同点双根 Laplace 变换相对两份独立极限占时的乘积保有固定正差 $\Delta$。记 $d=d^\square_{Cr}$。存在固定 $C_\Delta,c_\Delta>0$，使
$$
 \ell=\lceil C_\Delta r d^{1/3}\rceil,\qquad
             P_\ell(r)\ge c_\Delta,\qquad a_\ell\ge c_\Delta d^{-1/2}.
                                                                  \tag{3}
$$
只在正对数幂包络且全高斯的分支使用这个明确尺度。为证，双根与单根两份的差就是同一余域无穷磁腿的方差。先在起点加小固定正 bump（若有需要），以连续模及有界一访将固定起点的差送至一个固定体积的起点邻域，故[真实平方跳的时间积分 (12)](incipient-root-mass-balance.md#真双-iic-的平方损与单臂回望)须有正下盖。在[单跳分割 (3)、(7)](coincident-incipient-magnetic-pair.md)先以足够小的固定近区 $\eta$ 支付 $C u_{C'\eta r}/u_r$，再用上述 $\ell$，使远簇项 $C d^{1/4}\sqrt{g(c'\ell e_1)/h_r}$ 只占差额的一小部分。最后一步因 $\log\ell\asymp\log r$，上盖为 $C C_\Delta^{-3/4}$。尚存的项至多为 $C_{\eta,L}P_\ell(r)$，得中式。代入 (2) 取固定大 $M$，并用 $u_\ell/(h_r\ell^3)\asymp(r/\ell)^{3/2}$ 得末式。故在这一中间尺度独立证 $a_\ell=o(d^{-1/2})$ 就足以排除相应的固定差额；要排除所有固定差额，可对每个足够大固定倍率 $C_\Delta$ 使用该界。所恢复的是双 IIC 的同点占时律；原临界磁场非高斯仍需下游的四端回传。

## 用一份原自旋或真无序温度检验

在 $S$ 各站施相同正场 $t$，记 $m_b(tS)=\langle\sigma_b\rangle_{tS}$。对有限域（随后可耗尽）有
$$
 \Pr_{00}(C_b\cap S\ne\varnothing)\le
                        \frac{m_b(tS)^2}{\tanh^2 t},\qquad t>0.       \tag{4}
$$
令 $Z_D(tS)$ 只在剩余域 $D\cap S$ 保留原场，$\chi_D(t)=Z_D(tS)/Z_D(0)$。给普通 $b$ 真空根，实场的截断自相关准确为
$$
       1-m_b(tS)^2
           =E_{00}\left[\left(\frac{\chi_{H-C_b}(t)}{\chi_H(t)}\right)^2\right].
$$
逐个放回被删站及正键，场矩之比受 $\cosh(t)^{-|S\cap C_b|}$ 上盖：单个孤立已施场站先给 $\cosh t$，接回铁磁键使非负场矩只增。因此命中时右侧的被积量至多 $\operatorname{sech}^2t$，一般至多为一，得到 (4)。全钉时还有精确等式
$$
 m_b(+S)^2=\Pr_{00}(C_b\cap S\ne\varnothing)
     +E_{00}\left[\mathbf1_{C_b\cap S=\varnothing}
       \left(1-\frac{\Pr_{H-C_b}(\sigma_S=+ )^2}
                       {\Pr_H(\sigma_S=+)^2}\right)\right].           \tag{5}
$$
故对固定 $S_\ell$，用 $\limsup_{|b|\to\infty}m_b(tS_\ell)/g(b)$ 的实量代 (1)；无需假定这条有场远腿的比值存在。若 (3) 的差额保正，每个 $t>0$ 都必须有
$$
 \frac{\sqrt{u_\ell/|S_\ell|}}{\tanh t}\,
          \limsup_{|b|\to\infty}\frac{m_b(tS_\ell)}{g(b)}
                              \ge c_\Delta d^{-1/4}.                 \tag{6}
$$
反向上盖可以在一个所选的真实 $t$ 验证，$t$ 可随 $\ell$ 改变。未碰根的磁功在 (5) 有正贡献，所以单独观测大磁化不推出普通无源远臂也大。[同一真空根与正场截断方差的精确配分比 (1)](physical-arm-encounter.md#任意前沿场下的四点费用)

若改测一对有区别的磁端 $a,b\notin S$，上述根分解同样给
$$
 \begin{split}
 G_c(a,b)\Pr^{ab,0}(K\cap S\ne\varnothing)
 &\le G_c(a,b)-\operatorname{Cov}_{+S}(\sigma_a,\sigma_b)\\
 &=m_a(+S)m_b(+S)-[G_{\mathrm{wired}(S)}(a,b)-G_c(a,b)].            \tag{7}
 \end{split}
$$
左端是原两源命中，右端只用原格自旋。全正时 $S$ 可先焊成一个自由号，钉号保持外面自旋的二次偶观测，因此非截断两点恰等于焊盒值。对有限站集先送一端 $b\to\infty$，(7) 除以未改磁腿还可上盖单 IIC 命中，相应比值可用上极限；然后对另外一个磁端的平移求空间平均检验原条件 (6)。此式保留焊盒原两点的真实增幅，避免只用两枚正磁化的乘积支付。

这里还可令两个磁端独立趋于无穷。对每个固定的 $S$，
$$
  \lim_{|b|,|b'|\to\infty}
  \frac{G_c(b,b')\Pr^{bb',0}(K\cap S\ne\varnothing)}
       {g(b)g(b')}= A(S).                                             \tag{7a}
$$
实际上分子准确为 $\int_0^\infty\sum_{y\in S}E[G_{D_t}(b,y)G_{D_t}(y,b')]dt$，仍是 (1a) 的真实删域漂移。在每一固定 $t$，$S$ 所触的双无源簇有限，两个磁腿比同趋 $H_{D_t}(y)$。固定 $y$ 的初始腿比均有界，且它自己的速率一时钟一旦响过，两腿均为零；对该项期望遂有 $Ce^{-t}$ 的可积上盖。取极限即得 (7a)。结合 (7)，由两枚远自旋实测的有线均值乘积减去其有线非截断两点增幅，经 $g(b)g(b')$ 归一取下极限也上盖 $A(S)$。它允许在两个单独的有线读数都大时检验剩余量；$S$ 的尺度只在远端极限以后增加。

最后，(3) 也给无需选无穷磁端的真热宽试验。沿差额列有一枚确定 $Q_\ell(z)$，$|z|\asymp_\Delta r$，其被 $K^1_0$ 命中率至少 $c'_\Delta$：对 $P_\ell(r)$ 用 Fubini，并先剔除原点附近一枚足够小的固定宏观球。令 $t=\lfloor c_\Delta\ell/\log\log r\rfloor$；在 $c/2\le\gamma<c$ 中把 $L(\gamma)$ 降至至多 $t$ 时，所需的最小减温量记为 $\Delta_L(t)$（下确界可作任意近似）。同一个确定尺度还须满足
$$
             \Delta_L(t)u_t\ge
                  \frac{c_\Delta d^{-1/2}}{\sqrt{\log\log r}} .        \tag{8}
$$
为证，记 $N_j=|K^1_0\cap Q_{j\ell}(z)|$。一访给 $E N_4\le C_\Delta h_r\ell^3$。在固定正率的报告上可同时保有 $N_1\ge1,\ N_4\le n=C_\Delta' h_r\ell^3$。给 $\ell$ 胞应用[原热量单胞低尾 (10)](incipient-crossing-renewal.md)，取 $\lambda=c'/\sqrt{\log\log r}$ 足够小，使 $N_1\ge1$ 而 $N_2<k=\lambda c''\ell^{3/2}(\log \ell)^{-3\alpha-1}$ 的普通率小于上述下盖的一半。这里 $h_r\ell^3/k$ 至多为固定多对数，且 $\ell\ge r/(\log r)^{C}$。在留下的报告上，每个 $w\in K^1_0\cap Q_{2\ell}(z)$ 都有 $|K^1_0\cap Q_\ell(w)|\le n$，使同一报告至少有 $k$ 枚真实过薄锚。

现选任一 $L(\gamma)\le t$ 的实际无序温度，写 $\delta=c-\gamma$。上文所引单胞界的逐站局冷比较给每个 $w$ 的过薄率至多 $Ch_r\exp(C\delta n-c_1\ell/(1+L(\gamma)))$。对内站求和并除以实有的 $k$ 枚，固定正概率遂至多为 $C_\Delta(h_r\ell^3/k)\exp(C\delta n-c_1\ell/(1+t))$。取 $t$ 前的固定常数充分小，锐收缩超过所有多对数前因子的对数，得 $\delta h_r\ell^3\ge c_\Delta\log\log r$。用 $u_t/(h_r\ell^3)\asymp_\Delta d^{-1/2}(\log\log r)^{-3/2}$ 即得 (8)。这个温度只依 $r,d$ 与所选固定误差，未按实际 IIC 根调整。当前一般的热宽上盖仍大于 (8)；凡能沿差额列压低 (4) 的远磁响应、(1) 的无源一臂，或 (8) 的真实热宽，方能从此支恢复同点双源占时。

若允许测一个预先指定的小温宽区间，(8) 的迭代对数还可消去。对一切充分大的 $\ell$，置
$$
 \Omega_\ell=1+\sup_{\ell/(B_\alpha\log\log \ell)^3\le t\le\ell}
                         \Delta_L(t)u_{\lfloor t\rfloor}.
$$
这里作格点取整，$B_\alpha$ 是一个充分大的固定数。若 $|x|\asymp r$、$1\ll\ell\ll r$，则
$$
 \Pr(K^1_0\cap Q_\ell(x)\ne\varnothing)
             \le C h_r\,\ell^3\,\Omega_\ell/u_\ell.
 \qquad\text{因此在 (3) 的半径有 }\quad\Omega_\ell\ge c_\Delta d^{-1/2}.
                                                                      \tag{9}
$$
给出 (9) 的去标细节。取 $C_j=Q_{\lfloor\ell+\ell/(j+1)\rfloor}(x)$，$k=c'u_\ell/\Omega_\ell$，$k_j=k2^{-j}$。若 $k<1$，直接对原胞用一访；否则取首个 $k_n<1$，有 $n=O(\log\ell)$。若命中最内胞却 $|K_0^1\cap C_0|<k$，在某层 $j<n$，$C_{j+1}$ 中有至少 $k_{j+1}$ 枚已访站，而每站周围半宽 $l_j=\lfloor c_1\ell/(j+1)^2\rfloor$ 的小盒少于 $k_j$ 站。选真无序锐长至多 $t_j=l_j/[C_1(j+1)]$ 的温度，可令温差至多 $2\Delta_L(t_j)$。$C_1$ 充分大，为每枚过薄站提供 $C h_r\exp[C\delta_j k_j-C_2(j+1)]$ 的上盖，$C_2>\log 2+1$ 可预定。在 $t_j$ 属于 $\Omega_\ell$ 的范围时，$\delta_jk_j\le C c'(j+1)^{9/2}2^{-j}$；常数可依已选的 $C_1$。此处用 $u_\ell/u_{t_j}\le C(j+1)^{9/2}$，因为至 $n$ 的全部温长都有 $\log t_j\asymp\log\ell$。剩余 $j$ 皆至少为一充分大固定倍数的 $\log\log\ell$，由选大 $B_\alpha$ 保证。在这些步使用已有的宽上盖 $\Delta_L(t_j)u_{t_j}\le C(\log \ell)^{4\alpha+1}$，其中对数损失被 $2^{-j}$ 吸收。取小 $c'$ 后，对本层所有站求和并除以 $k_{j+1}$，得到 $C h_r\ell^3 2^j e^{-C_2(j+1)+1}/k$。各层求和，再以普通一访支付 $C_0$ 已有 $k$ 站的情形，得 (9)。这一局部估计没有假定真实磁根在每个候选格站都厚。[原无序锐长与热宽上盖 (4)](magnetic-crossing-mass-cost.md)
