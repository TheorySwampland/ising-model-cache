# 在边际平方泡的真实尺度匹配原格动能

取三维最近邻、单位耦合、零场的临界无限自由态。记 $q(n)=G_c(ne_1)$、$u_r=\sum_{Q_r}G_c$、$H_r=u_r/r^{3/2}$、$B_r=\sum_{Q_r}G_c^2$。以下只考察 $p_*=3/2$ 和 $B_{2r}/B_r\to1$。已有 $u_r=r^{3/2+o(1)}$ 及 $B_r/\log r\to\infty$。本支仍允许振幅随尺度振荡。新的原四电流下盖要求局部三磁腿累计一笔 $\log B_R$ 量级的相互作用。实际近邻动能还要求一笔不消失的尺度平均，并可在真正增长的平方泡中辨明由哪种磁谱支付。[普通四电流下盖](bubble-four-point-bound.md) · [边际体振幅](../../critical-3d-ising-free-tangent/work/joint-record-amputation.md#端点的双向记录) · [平方泡的严格增长](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

## 原平方泡抽取的磁质量

沿轴取正转移插值 $q(s)=\int e^{-sE}\,d\rho(E)$，在整数格距上即原二点。置 $S_N=\int_1^N r^2q(r)^2dr$，以 $r^2q(r)^2dr/S_N$ 抽真实半径（涉及格图时取整）。MMS 与逐壳计数给 $S_N\asymp B_N$，且固定倍率内的 $S$ 增量受固定倍径的 $B$ 壳增量上盖。故 $S_{\lambda N}/S_N\to1$ 对每个固定 $\lambda>0$，$S_N/\log N\to\infty$。由于 $r^3q(r)^2\le C H_r^2$，在这份抽样中对每个固定 $L$ 都有 $\Pr(H_r\le L)\le C L^2\log N/S_N\to0$。

考虑按 $q(r)$ 归一的磁切核 $C_r(x)=G_c(\lfloor rx\rfloor)/q(r)$，只在穿孔区域作点值收敛，在含零区域作测度收敛。其体归一系数 $u_r/(r^3q(r))$ 依上述概率紧。更具体地，对 $0<\epsilon\le1$，
$$
 \limsup_{N\to\infty}E\frac{u_{\lfloor\epsilon r\rfloor}}{r^3q(r)}
                    \le C\epsilon^{3/2}.                              \tag{1}
$$
确实以 MMS 分解 $u_{\epsilon r}$ 的二幂壳。对每个相对尺度 $0<s\le1$，$\int_1^N r^2 q(r)q(sr)\,dr/S_N\le C s^{-3/2}$，由 Cauchy–Schwarz 与换元得到。各壳再乘 $s^3$ 并求和。最小格胞的期望趋零，亦可一直用有界的连续转移插值。已有磁测度紧性、穿孔区差分估计及正质量表示遂适用于任一取样极限。(1) 排除了极限核的白接触原子。其轴值在单位距离为一，故有条件概率 $\pi_C$ 使
$$
             C(ae_1)=a^{-1}\int e^{-(a-1)m}\pi_C(dm)
                         \qquad(a>0).
$$
这是把原 Yukawa 质量谱以 $e^{-m}$ 倾斜后的归一化。若只在 $a\ge1$ 读取，所有 Laplace 测试有界，质量律由这些读数唯一确定。紧性并未预先给一个确定的尺度不变切核。[原格协方差的径向正质量表示](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md#原两点的径向表示)

先按上述极限律选一枚 $C$，再条件于同一枚 $C$ 独立抽 $M_1,M_2\sim\pi_C$。每个这样的取样极限都满足
$$
  T=M_1+M_2\sim{\rm Exp}(1),\qquad
  U=M_1/T\ \text{与}\ T\ \text{独立}.                                \tag{2}
$$
其中 $\operatorname{Exp}(\lambda)$ 的参数是速率。证明中固定 $a\ge1$，对内尺度作 $r\mapsto ar$ 的换元。若 $C_a(x)=C(ax)/C(ae_1)$，则对固定有界连续的切核测试 $\Phi$，
$$
    E\Phi(C)=E\!\left[a^3 C(ae_1)^2\Phi(C_a)\right].
$$
端头的费用趋零由 $S_{aN}/S_N\to1$ 得到，且 $q(ar)/q(r)\le1$。特别 $E[(\int e^{-sm}\pi_C(dm))^2]=(1+s)^{-1}$，这给 $T$ 的分布和 $T>0$。在完整变换式中对两枚条件独立质量作测试，右边的质量按 $m\mapsto am$ 放缩并按 $e^{-(a-1)m}$ 倾斜。两份归一分母恰与 $C(ae_1)^2$ 抵消。于是 $e^{m_1+m_2}\mathcal L(M_1,M_2)$ 是一次齐次的 Radon 测度，对每一角区其径向质量在 $[0,t]$ 正比于 $t$。乘回 $e^{-T}$ 得独立性。特别地，泡权典型切核没有零质量原子。这与初始临界态无总磁质量隙相容。

## 同一对真实磁源的两枚近邻键与两颗星

固定物理端点 $0,ne_1$，在其奇边高温图令 $\eta_e\in\{0,1\}$ 是一枚键是否为奇。取两端分别沿轴向外的一枚键 $f,g$，置 $Y_f=v^{1-2\eta_f}$，$v=\tanh\beta_c$。逐端翻键给 $EY_f=q(n+1)/q(n)$、$E Y_fY_g=q(n+2)/q(n)$。记
$$
 A_n=n(n+2)\frac{\operatorname{Cov}_{0,ne_1}(Y_f,Y_g)}{(E Y_f)^2},
 \qquad P_n=-n\log E Y_f .
$$
轴上连续的三维单质量 Yukawa 函数 $e^{-mn}/n$ 对每个 $m$ 都恰有 $A_n=1$。另记 $B_x^{\rm star}=(\deg_\eta x-1)/2$ 为源星的分叉数，$c_v=2(v^{-1}-v)$，$\Delta$ 取六邻离散 Laplacian。原星两次独立翻键给
$$
 c_v^2\,\operatorname{Cov}_{0,x}(B_0^{\rm star},B_x^{\rm star})
     =\frac{\Delta^2G_c(x)}{G_c(x)}
                    -\left(\frac{\Delta G_c(x)}{G_c(x)}\right)^2
                                                                  \tag{3}
$$
于两星不接触时成立。[实际原星的两阶换键 (5)–(7)](../../critical-3d-ising-free-tangent/work/ym-kinetic-transfer.md#原单磁源的两阶分叉读法)

写 $\gamma=E(2U-1)^2$。沿每个泡权取样极限，先在同一对固定物理端点的源图取协方差，再对半径平均，可得
$$
 \begin{aligned}
 E_{\rm bubble}(A_n-1)&\longrightarrow E\operatorname{Var}_{\pi_C}m
                                          =\gamma,\\
 E_{\rm bubble}\!\left[c_v^2n^4
                 \operatorname{Cov}_{0,ne_1}(B_0^{\rm star},B_{ne_1}^{\rm star})\right]
                        &\longrightarrow E\operatorname{Var}_{\pi_C}(m^2)
                                          =12\gamma,\\
 E_{\rm bubble}\!\left[(P_n-3/2)^2\right]
                        &\longrightarrow \tfrac14-\tfrac12\gamma .
 \end{aligned}                                                       \tag{4}
$$
确实在单位轴点，$\partial_a^2\log C(ae_1)=1+\operatorname{Var}_{\pi_C}m$，$-\partial_a\log C(ae_1)=1+E_{\pi_C}m$。每枚三维 Yukawa 核离源满足 $\Delta C_m=m^2 C_m$，(3) 故给质量平方的条件方差。为传递格差和这些矩，对 $j=1,2$、任意固定 $k$，$|n^{2j}\Delta^jG_c(ne_1)/q(n)|^k\le C_{j,k}q(n/2)/q(n)$。沿原联合能量动量谱作 Jensen，法向二阶差与切向二阶差均由 $C\sinh^2(E/2)$ 上盖，再用 $e^{-nE/2}$ 支付一切固定阶。轴向的 $P_n,A_n$ 同样由正转移的差分矩控制，$EY_f\ge v$。右边在泡权下的均值由 Cauchy–Schwarz 和换元一致上盖，故可传递这些矩。最后
$$
 E\operatorname{Var}_{\pi_C}m=\tfrac12E[T^2(2U-1)^2],\qquad
 E\operatorname{Var}_{\pi_C}m^2=\tfrac12E[T^4(2U-1)^2].
$$
式 (2) 给前两式的系数。$1=\operatorname{Var}T=2E\operatorname{Var}_{\pi_C}m+4\operatorname{Var}(E_{\pi_C}m)$ 给最后一式。因此 $0\le\gamma\le1/2$。若 $\gamma>0$，一批实际高 $H_r$ 的半径在两星的**固定端点连通协方差**中必有严格正的归一读数。因 (1) 排除体接触，且各切核 $C(e_1)=1$，这些半径可再取固定正壳质量。若 $\gamma=0$，几乎每一枚切核都只有一个正质量，该质量随所抽尺度的分布恰为 $\mathrm{Exp}(2)$。

在 $\gamma=0$ 分支还能选取两条确定的高振幅原尺度列。先在质量落于一个紧正区间的正泡份额上取一列，得到一枚正质量 Yukawa 协方差且 $H_r\to\infty$。对它向内缩或向外扩固定倍率 $a$，$H_{\lfloor ar\rfloor}/H_r$ 都有严格正的固定极限，由该核的立方体质量读出。再使 $a\downarrow0$ 或 $a\uparrow\infty$ 作慢对角，保持新尺度上的 $H\to\infty$。以前一新尺度自身的方差归一得到无质量 Coulomb 协方差，以后一尺度自身的方差归一得到白接触协方差。因此 (2) 的无零质量原子是关于泡取样概率的结论。

一个原两点读数即可区分这两个分支。任取固定 $a>1$，有
$$
 \frac{2\sqrt a}{1+a}\ \le\
 \lim a^{3/2}\frac{\int_1^N r^2 q(r)q(ar)\,dr}{S_N}
                   \ \le\ 1                                         \tag{5}
$$
沿所选极限成立。写 $L_\pi(t)=\int e^{-tm}\pi(dm)$，用 $L_\pi(t/2)^2\le L_\pi(t)$ 及 (2) 得下盖，对均值用 Cauchy–Schwarz 得上盖。对一个 $a$ 在下端取等就要求 $\pi$ 几乎处处是点质量。

协方差本身允许取 (5) 的下端。例如连续正质量核可取
$$
 G_0(r)=r^{-1}\sum_{j\ge2}\frac{j^2}{\sqrt{j!}}e^{-r/j!}.
$$
在 $j!\le r\le(j+1)!$，下一质量项已使 $r^{3/2}G_0(r)\ge c j^{3/2}$。由前后质量的阶乘间隔，整个和给 $G_0(r)=r^{-3/2+o(1)}$。泡积分中第 $j$ 个自配项的全部质量为 $j^4/2$，与相邻不同质量的交叉总费到第 $J$ 峰为 $O(\sum_{j\le J}j^4/\sqrt j)$，更远项以阶乘的比值再衰减。故 $B_N/\log N\to\infty$，每一固定倍率只含 $o(B_N)$ 的费用。同一质量自配占比趋一。此例是广义自由协方差，只解释原两点约束为何容许单质量峰。原硬自旋还要支付[逐尺度的严格正四点下盖](bubble-four-point-bound.md)。

## 一枚近邻异号偶极与零横动量的波函数

固定 $0,-e_3$ 两站，分别钉为正、负。它们在高度 $n\ge1$ 的整张格面上诱导的总磁均值，乘 $1-G_c(e_3)$，恰为
$$
    D_n=\sum_{z\in\mathbb Z^2}[G_c(z,n)-G_c(z,n+1)] .
$$
各点差非负。以过 $0,-e_3$ 中点的时间面反射，给定正负半空间两个原自旋的重叠，只有异重叠域的附面源连接能贡献这项差，其耦合为 $2\beta_c$。等价地，$D_n$ 是临界零横动量转移测度乘 $r^n(1-r)$ 的正热矩。可先在亚临界温度及有限横截面取每面积的积分，再取无限横面与临界极限。原格一阶时间差的远横向行和由 $p_*>1$ 一致控制。令 $C_n=D_n-D_{n+1}$，则这也是真实磁化在两枚相邻层取差后的镜像协方差（每横面积），其正谱带因子 $r^n(1-r)^2$。[零横动量真实层差谱](../../critical-3d-ising-lorentzian/work/magnetic-layer-first-return.md)

在该边际分支所有充分大的 $n$ 均有
$$
  D_n=n^{-1/2+o(1)},\qquad C_n=n^{-3/2+o(1)}.                       \tag{6}
$$
原格梯度及 MMS 给每个横向 dyadic 壳的逐站差至多 $C q(cj)/j$，$j=\max(n,|z|_\infty)$。内盘有 $O(n^2)$ 个站，外壳的和由 $p_*=3/2$ 的任意略松幂上盖支付，得到 $D_n\le n^{-1/2+o(1)}$。写 $A(N)=\sum_{0\le n<N}D_n=\sum_z[G_c(z,0)-G_c(z,N)]$，反射也使后一逐点差非负。在半径 $r=N^{1-\eta}$ 的面内，第一项求和至少为 $c u_{\lfloor cr\rfloor}/r=r^{1/2+o(1)}$，第二项至多 $Cr^2q(N)=o(r^{1/2+o(1)})$，其中 $\eta>0$ 固定。配合上盖并令 $\eta\downarrow0$ 得 $A(N)=N^{1/2+o(1)}$。$D_n$ 是递减热矩，用 $A(n^{1+\eta})-A(n)$ 除以 $n^{1+\eta}$ 得其下盖。再用 $C_n$ 递减、$D_n-D_{n^{1+\eta}}$ 及 $D_{\lfloor n/2\rfloor}/n$ 上下夹住 $C_n$，得到第二式。

对 $F=D,C$ 定义 $\Theta_n(F)=\log[F_nF_{n+2}/F_{n+1}^2]\ge0$。若 $F_n=n^{-s+o(1)}$，写 $\lambda_n=\log(F_n/F_{n+1})\downarrow0$。由 $n\lambda_n\le C[\log F_{\lfloor n/2\rfloor}-\log F_n]=o(\log n)$，逐项求和得
$$
 \lim_{N\to\infty}\frac1{\log N}\sum_{n=1}^N n\,\Theta_n(D)
       =\tfrac12,\qquad
 \lim_{N\to\infty}\frac1{\log N}\sum_{n=1}^N n\,\Theta_n(C)
       =\tfrac32.                                                     \tag{7}
$$
在纯最近邻高斯的**零横动量**，一枚正质量给单个指数热核，二式的每个 Hankel 曲率都严格为零。无质量极限给常数 $D_n$ 与恒零的两边层差 $C_n$。因此即使 (4) 的泡权由单质量峰承担，整条对数历史仍须在真近邻偶极及层差中给出 (7)。若能用原四点小量把第一项的前缀上盖在一列压到严格小于 $1/2$，就排除边际。这个上盖尚未从单独的 $d_R\to0$ 得到。

## 同一远磁端累积的局部四次系数

写 $s_j=2^j$、$x_j=s_j^3q(s_j)^2$，取 $M$ 固定得足以容纳以下小盒。把 $q(2^{-M}s_j)\le K q(s_j)$ 的步称为可用。$K$ 取足够大的固定数，所有大截止 $R$ 均有
$$
       \sum_{\substack{s_j\le cR\\j\ {\rm 可用}}}
                     \frac{x_j}{B_{s_j}}\ \ge c'\log B_R-C .         \tag{8}
$$
因为 $B_{2r}-B_r\le C r^3q(r)^2$，相邻泡可比，故全部步骤的和至少为 $c\log B_R-C$。不满足条件的步有 $x_j/B_{s_j}\le 2^{3M}K^{-2}x_{j-M}/B_{s_{j-M}}$，只需取 $2^{3M}/K^2<1/2$。最后有限个步的费用有界。

选可用的大半径 $R$，以 $z=\lfloor R/2\rfloor e_1$ 为同一枚远端，$r_0=G_c(0,z)\asymp q(R)$。在每个 (8) 的尺度 $s$ 处取两枚与 $0$ 各相距 $\asymp s$、彼此也相距 $\asymp s$ 的小立方。令 $Y_s$ 为两盒磁化和除以 $s^3\sqrt{q(s)}$。在三近端之外另选一枚同尺度小盒作四电流共同点区，安排所有近腿距离在 $[2^{-M}s,s]$，远腿距离在 $[2^{-M}R,R]$。对两枚不同小盒各取一个端点，(14) 的一访和至少 $c s^3q(s)^3q(R)$，其两访分母至多 $C s^3B_s q(s)^3q(R)$。将原正四点求和，得到
$$
       -\kappa_4(\sigma_0,\sigma_z,Y_s,Y_s)\ge
                          c\,r_0\, x_j/B_s .
$$
这份四次匹配也可在同一对真正的钉根直接读。令 $a=G_c(\sigma_0,Y_s)$、$b=G_c(\sigma_z,Y_s)$，$T_s=\operatorname{Var}_{0+,z-}Y_s-\operatorname{Var}_{0+,z+}Y_s$。对两二值根求条件均值及二阶矩，有
$$
 (1-r_0^2)^2T_s
 =2(1-r_0^2)[-\kappa_4(\sigma_0,\sigma_z,Y_s,Y_s)]
       -4r_0(a^2+b^2-2r_0ab).
$$
由于 $a^2+b^2\le C[q(s)+q(R)^2/q(s)]$，这些修正对二幂 $s\le cR$ 的和有界。故
$$
       \sum_{\substack{s_j\le cR\\j\ {\rm 可用}}}
                T_{s_j}/r_0\ \ge\ c\log B_R-C .                     \tag{9}
$$
这里没有给每一尺度更换远根。式 (9) 要求的累积量确实发散，可是 $p_*=3/2$ 给 $\log B_R=o(\log R)$。它尚未上盖 (7) 的动能，亦未把一次宏观窗的四次系数压出正常数。[原四电流对任意四枚端点的式 (14)](marked-arm-recoloring.md#首次碰到两个靶以前可换哪一条源)

## 实际热时钟中三根保持分离的部分

在 $\beta<\beta_c$ 的全空间取 $v=\chi(\beta)$。从三根 $i,j,k$ 各自独立抽原有源电流，其远端按 $G_\beta(\text{根},x)/v$ 取样。写 $p_{ij}$ 为前两根在其两份完整电流并图里分离的概率。对任何三根，Finner 的乘积空间三角不等式给三对都分离的概率至多 $\sqrt{p_{ij}p_{ik}p_{jk}}$。这是对原独立源变量逐个 Cauchy–Schwarz 的结果，不要求三个两色分离事件独立。

还有 $\sqrt{p_{ij}}\le |i-j|_1\sqrt{p_{01}}$，$p_{01}$ 取一条物理最近邻。先在有限环面对均匀磁窗 $F$ 使用
$$
        Q_{ij}=\frac{-\kappa_4(F,F,\sigma_i,\sigma_j)}{2v^2},
              \qquad Q_{ii}=1,\qquad  p_{ij}=1-Q_{ij}.
$$
末式由两磁配对的换源得到，不需要增加远程键。对任意带号磁源施外场，由 DSS 的比较，$\operatorname{Var}F$ 在零场达到最大，在零处取两次方向导数便给 $Q$ 正半定。故 $Q$ 是单位向量 Gram 核，$\sqrt{p_{ij}}$ 是 Hilbert 距离乘固定常数。沿物理最近邻路逐段累加后取热力学极限。非均匀非负体端权 $f$ 时，分母改为 $2G_\beta(f,i)G_\beta(f,j)$，同一论证成立，沿路用各段自己的 $\sqrt{p_e^f}$。

对于实际邻键 $ij$，$p=p_{ij}=v'(\beta)/(6v^2)\to0$。第三根距该键至多 $r$ 时，三根在三色并图全都分离的概率至多 $C(r+1)^2p^{3/2}$。因此即使 $r=r(v)\uparrow\infty$，只要 $(1+r(v))^2\sqrt p\to0$，对 $v_R=R^{O(1)}$ 有
$$
 \int_{\beta(v_0)}^{\beta(v_R)}
      v\,\Pr_\beta(\text{三根均分离})\,d\beta=o(\log R).               \tag{10}
$$
这正是将上述界代入 $dv=6v^2p\,d\beta$ 后所得的 $o(1)\,dv/v$ 积分。在[真实热波函数 (4)](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md#精确扣掉质量)中，$p_*=3/2$ 要求 $d\log(l_v^2/v)/d\log v$ 的长期平均至少 $1/3-o(1)$。式 (10) 只上盖确有第三根分离且被积系数为 $O(v)$ 的部分。第三根接到其中一岸时外端可仍严重偏置，两色并图的接通也可能使用其余真空分量。两根分离产生的原动能项尚未被三根估计支付。[真实近邻根的接通](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md) · [两实槽 DSS 正型](../../critical-3d-ising-lorentzian/work/first-order-magnetic-cluster.md)

在已选择的[实际热曲率记录 $\mathbb Q_R$ (11)–(17)](bond-magnetic-transfer.md)中同样可以排除第三根一直分离，包含 $v/u_R\to\infty$ 的温段。该报告按 $w_R(Z)\le1$ 接受外端位移，温带分母 $D\asymp u_R$，且 $Z/R$ 紧。先取定 $A$ 限制 $|Z|_\infty\le AR$，将第一外端均匀平移到 $Q_R$。以 $f(x)=e^{-|x|_1/R}$ 作第三根的实际体端权，写 $g_i=G_\beta(f,i)$。在温带上 $\delta_R=\sup_{\beta,\ i\sim j}p^f_{ij}\to0$。对任意固定 $N$，新人端点落在起根 $N$ 邻域的概率至多 $C_N\chi_N(\beta)/\chi_R(\beta)$，因为 $g_i\ge c f(i)\chi_R(\beta)$。温带热端趋于临界，后者的分母一致发散。其余端点用两份远端电流从固定邻根出发的共同有限接通见证。[联合温度和远端的局部见证](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md#有限体积中相邻磁根的热斜率)

对每个有向键 $ij$，把第三根 $k$ 放在 $i$ 的一个物理邻站。相应三分离率至多 $C\sqrt{\delta_R}(p^f_{ij}+p^f_{ik})$，因为 $p^f_{jk}\le4\delta_R$。按原热键的 $g_i g_j$ 求和，邻位的 $g$ 比至多 $e^{2/R}$，所得至多 $C\sqrt{\delta_R}\,\partial_\beta G_\beta(f,f)$。这一步用的是 $\partial_\beta G_\beta(f,f)=2\sum_{i j} g_i g_j p^f_{ij}$，求和按无向键。截断外端在 $Q_{(A+1)R}$，其物理权由 $C_A f$ 上盖。将前一不等式沿温带积分并除以 $|Q_R|D$，得到原热报告再抽第三腿后，三对都分离的概率受 $C_A\sqrt{\delta_R}G_c(f,f)/(|Q_R|D)=o_A(1)$ 上盖。最后用位移紧性去掉截断。这个结论保持原热插入键及两个外端的同一报告。要把它用在波函数余项上，还需从第三色的双色接通推到原热根所占的实际宽窗磁方差，或对仅有两根分离的外端偏置作有号抵消。
