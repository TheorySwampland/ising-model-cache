# 边际尺度上四条原磁臂的局部接触

写 $u_R=\sum_{Q_R}G_c(0,x)$、$B_R=\sum_{Q_R}G_c(0,x)^2$、$J_R=u_R^2/R^3$、$h_R=u_R/R^3$。在真实零场中，原四点已有 $p_R\gtrsim J_R/B_R$。当平方泡慢变时，这一比值可以在 $J_R\to\infty$ 的实际记录上趋零。下面去掉内盒的整个 $B_s$，留下用同一份四臂样本可读的重复接触分位数。结论在四维仍成立，归一的格点接触数在四维受到红外上盖，在三维则有发散的振幅记录。[原四点的反泡图下界](bubble-four-point-bound.md)

## 翻色时保留每个配对自己的接触倒数

先在有限自由铁磁图 $D$ 取非零非负磁窗 $f$，令 $F=G_Df$、$V=f^{\mathsf T}G_Df$、$p=-\kappa_4(M_f)/(2V^2)$。独立抽两套 $ff$ 源电流加同温零源电流，各取含磁端的完整分量 $K_1,K_2$。取一枚固定观察窗 $Q$，$N=|Q\cap K_1\cap K_2|$、$\mu=EN=\sum_{x\in Q}F_x^4/V^2>0$。按 $N$ 偏置再均匀选一枚共同站，得到根 $x$ 的权 $F_x^4/(\mu V^2)$。给定 $x$，四份整数电流 $n_i$ 独立，各按 $f(b_i)G_D(x,b_i)/F_x$ 抽端、取 $xb_i$ 源。

对 $j=2,3,4$，将 $1,j$ 配为一组、剩余 $k,l$ 配为另一组。在原四臂样本上令 $K_{ij}$ 是 $n_i+n_j$ 中 $x$ 的全分量，
$$
 N_j=|Q\cap K_{1j}\cap K_{kl}|,\qquad
 N_{(1)}\le N_{(2)}\le N_{(3)}
$$
是三个计数的递增排序。它们都至少为一。则有限图有
$$
 \boxed{\qquad
  \frac{6p}{\mu}\ \ge\
  E_\star\!\left[\frac1{N_{(2)}}+\frac1{N_{(3)}}\right].
 \qquad}                                                          \tag{1}
$$

对每个预先指定的伙伴 $j$，从 $b_1$ 查询第一色的奇边，首次触到另外两臂的指定实路并集即停。若总图扣除已查整边后仍有 $x b_j$ 路，可沿一条确定的编号单位路翻色，产生一份 $b_1b_j$ 本色根实击对侧完整根的输出。逆向按同一靶重走即可恢复检查集；固定总图的两个合法单位着色类等数。每份四臂输入至少有两种可翻的伙伴，由三条对侧路首次被访问的次序得到。对固定伙伴的单射乘 $1/N_j$，这份权只读该伙伴的两张总图，逐项不受重拆影响。去掉该固定配对的共点权，有
$$
 E_\star[\mathbf1_{\{j\ {\rm 可翻}\}}/N_j]
 \le \Pr(S_1\cap K_2\ne\varnothing,\ N>0)/\mu\le 2p/\mu,
$$
其中 $S_1$ 为第一套真实有源本色根，末项是普通律的单侧增广比较。对三个固定配对分别计数再相加，最小的两份倒数已由至少两个成功项覆盖，得到 (1)。这里不能在输出上重新挑选一个较小的 $N_j$ 来收费。[首触可逆单射与去偏置](bubble-four-point-bound.md#在真实共同点选择配对)

## 删除内盒平方泡

在三维取 $f=f_0(\cdot/R)$ 为固定正体窗，$Q$ 为其正平台内的一枚固定比例立方。先固定 $R$ 自由耗尽，使 $F_x\asymp u_R$ 于 $Q$、$V\asymp R^3u_R$、$\mu\asymp J_R$。在根 $x$ 的 $s$ 盒及其补部计数
$$
 A_{j,s}=|Q\cap (x+Q_s)\cap K_{1j}\cap K_{kl}|,\qquad
 T_{j,s}=N_j-A_{j,s}.
$$
令 $A_{(2),s}$ 为三个 $A_{j,s}$ 的中位数，$\eta=\Pr_\star(A_{(2),s}\le L)$，$L\ge1$。则
$$
 \boxed{\qquad
  p_R\ \ge\ c\,\frac{J_R\,\eta^2}{\eta L+B_{CR}-B_s}.
 \qquad}                                                           \tag{2}
$$
$C$ 固定并盖住 $Q$ 的直径，只取 $s$ 不大于该直径。给定 $x$，一组 $xB,xB$ 的根分量访问 $y$ 的概率至多 $2G_D(x,y)F_y/F_x$，由原一访、两访之比。互补两组独立，故 $E_\star T_{j,s}\le C'(B_{CR}-B_s)$。在 $A_{(2),s}\le L$ 时至少两份 $N_j$ 至多为 $L+\sum_jT_{j,s}$。在该事件上用 (1) 与 Cauchy–Schwarz 积分它的倒数就得 (2)。只对远于 $s$ 的两标记取两访矩。

特取 $R$ 为 $u_R/R^{3/2}$ 的二幂前缀创高半径。每个较小二幂壳的平方质量至多为 $CJ_R$，因 $B_{2r}-B_r\le C u_r^2/r^3$。$R$ 至 $CR$ 用固定倍率比较。因此
$$
 \Pr_\star(A_{(2),s}\le L)\ \le\
 C\left[\frac{p_R L}{J_R}+
             \sqrt{p_R\,[1+\log(R/s)]}\right].                      \tag{3}
$$
在 $J_R\to\infty$ 的这些半径，只需某个固定 $0<\epsilon<1$ 下，至少两种配对在同一个 $x+Q_{\epsilon R}$ 内均至多有 $C J_R$ 个共同站，且这样的四臂记录占正份额，(2) 即给非高斯子列。若全高斯，则对每个 $0<a<1$，可取 $s=\lfloor R\exp(-p_R^{-a})\rfloor$。已证 $p_R\gtrsim J_R/B_R\gtrsim1/\log(2R)$，故 $s=R^{1-o(1)}$ 且 $s/R\to0$。在同一典型四臂记录上，至少两种配对各有超过 $J_Rp_R^{-a}$ 枚共同站落在这个内盒，例外概率至多 $C_a p_R^{(1-a)/2}$。四维用 $J_R=u_R^2/R^4$；其有界性使 (2) 的常数缺口要求的局部预算为 $O(1)$，三维可以容纳随 $J_R$ 增长的站数。[三维振幅确有无界前缀记录](wired-crossing-mass.md#目标子列应在哪些原尺度寻找) · [原一访与两访](current-encounter.md#两访的精确删簇式)

## 由四枚单色根和零场键能读出局部费用

(2) 中的近处分位数也能先在四枚普通单色根上检验。给定 $x$，从每个 $n_i$ 只揭示含 $x,b_i$ 的**完整整数支撑分量** $U_i$，保留内部重数和跨界零边。令 $D_i=D-U_i$。尚未查询的四份电流分别是 $D_i$ 上的独立真空。对任一对 $i,j$ 和格点 $y$，设
$$
 v_{ij}(y)=\Pr(y\in K_{ij}\mid x,U_1,\ldots,U_4).
$$
若 $y\in U_i\cup U_j$ 则 $v_{ij}(y)=1$。否则令 $E=D-U_i-U_j$，独立抽 $E$ 上两份普通真空，以 $W$ 记 $y$ 的完整并图分量。$Z_H$ 表按逐站独立自旋归一的零场配分函数。则
$$
 \begin{aligned}
 v_{ij}(y)&=E_{00,E}\!\left[1-e^{-\Psi_i(W)-\Psi_j(W)}\right],\\
 \Psi_i(W)&=\log\frac{Z_{D_i}Z_{E-W}}{Z_{D_i-W}Z_E}\ \ge0 .
 \end{aligned}                                                      \tag{4}
$$
确实，在 $D_i,D_j$ 的剩余真空中，$y$ 未接到任一已揭根，当且仅当其完整并图分量全在 $E$ 且没有开边通往已揭根。按这枚有限分量的全部内部整数求和，相较在 $E,E$ 中的报告，补图的两份配分比各为 $e^{-\Psi}$。对求和后的不接通概率取补即为 (4)。四图的配分增益随恢复键单调，给 $\Psi\ge0$。

这笔费用有只读零场能量的表示。在 $D_i$ 中令 $\mathcal A$ 是添回 $U_j\setminus U_i$ 时要恢复的键（端点至少一枚在该集合），$\mathcal B$ 是所有接 $W$ 的键。先将两者都置零，分别用参数 $z,w\in[0,1]$ 将 $\mathcal A\setminus\mathcal B,\mathcal B\setminus\mathcal A$ 恢复到各自的原耦合。然后在 $z=w=1$ 恢复公共键，此段的配分压力增量记为 $P_{\cap}$。孤立站的归一配分为一。按两变量的有限差分，
$$
 \Psi_i(W)=P_\cap+
 \int_0^1\!\!\int_0^1
 \sum_{\substack{e\in\mathcal A\setminus\mathcal B\\
                 e'\in\mathcal B\setminus\mathcal A}}
 J_eJ_{e'}\,\operatorname{Cov}_{z,w}(\sigma_e,\sigma_{e'})
 \,dz\,dw,\qquad
    0\le P_\cap\le\sum_{e\in\mathcal A\cap\mathcal B}J_e .          \tag{5}
$$
每条被积键与其对应的两端均是真实物理站。包括相邻分量直接接触的费用，(4) 还保留任意远处的真空交替连接。

对配对 $\alpha=(1j)|(kl)$，算
$$
 D_{\alpha,s}(U)=\sum_{y\in Q\cap(x+Q_s)}v_{1j}(y)v_{kl}(y),
 \qquad D_{(2),s}=\operatorname{med}_{\alpha}D_{\alpha,s}(U).
$$
给定四枚单色根后，每种配对的两组余真空独立，所以 $D_{\alpha,s}=E_\star[A_{j,s}\mid x,U]$。不同配对间无需独立。对 $\zeta=\Pr_\star(D_{(2),s}\le L)$，有
$$
 \boxed{\qquad
 p_R\ \ge\ c\,\frac{J_R\zeta^2}{\zeta L+B_{CR}-B_s}.
 \qquad}                                                           \tag{6}
$$
在 $D_{(2),s}\le L$ 的根记录上挑条件均值最小的两组。$N_{(2)}$ 至多为所挑两组的 $N_j$ 之和。这两组近点的条件均值至多 $2L$，其余远点可由三组的总远点付费。在根事件上对 (1) 的倒数作 Cauchy–Schwarz 即得 (6)。这给 (2) 的独立物理输入：实际猜测的局部费用能在四枚真实单色根和 (5) 的普通热积分中检验，已把该部分的无条件 $G^2$ 总和全部撤去。$s=\epsilon R$ 的高振幅记录上，正份额的 $D_{(2),s}\le C J_R$ 足以闭合。尚缺对原三维根律的这一份额给出下界。

## 确定站权保留的近程代价

在平台 $Q$ 内，单套真两访还有下盖 $F_xG_D(x,y)F_y/V$。取自由耗尽后的原全格；或对固定 $R$ 取足够大的自由宿主，使平台上有限多项逼近这一全格下盖。令 $w\ge0$ 为任意确定权、$N_w=\sum_{x\in Q}w_x\mathbf1_{\{x\in K_1\cap K_2\}}$。对 $1\le s\le cR$，有
$$
 E\!\sum_{\substack{x,y\in Q\\|x-y|_\infty\le s}}
 w_xw_y\mathbf1_{\{x,y\in K_1\cap K_2\}}
 \ \ge\ c\,\frac{(EN_w)^2}{J_R}\, B_{\lfloor c's\rfloor}.           \tag{7}
$$
两套独立，两访乘积至少为 $c h_R^2G_c(x,y)^2$。对归一的站权 $\pi=w/\sum w$，将 $Q$ 划为直径至多 $l$ 的格盒，盒数至多 $C(R/(1+l))^3$。由同盒质量平方和，
$(\pi\otimes\pi)(|x-y|_\infty\le l)\ge c((1+l)/R)^3$。MMS 给 $G_c(x,y)\ge q(3|x-y|_\infty)$，$q(l)=G_c(le_1)$ 递减。对 $q(3l)^2\mathbf1_{l\le s}$ 作分部求和，得到 $R^{-3}\sum_{l\le s}(1+l)^2q(3l)^2\gtrsim R^{-3}B_{\lfloor c's\rfloor}$。再用 $EN_w\asymp h_R^2\sum w$ 即得 (7)。若外部独立地随机挑非负权，可先条件于权，再对其条件均值用 Jensen。因此确定空间权、独立稀疏代表、或普通平方核的非负能量优化都要付这一真实内泡；(2) 与 (6) 使用的是看过原磁臂后的条件分位数。

## 两个相隔的实际磁根能否熔合

还有一项直接从原四源得到的近胞估计。固定宽窗 $f$ 的内平台中两站 $a,b$，它们距平台外至少 $\delta R$。取 $s\ge1+|a-b|_\infty$，令 $n^{af}$、$n^{bf}$ 为分别按实际磁势抽端的独立同温源电流。$\rho(a,b)$ 是两套带源分量在其整数并图中接通的概率。对 $s\le c_\delta R$ 有
$$
 \begin{aligned}
  \rho(a,b)
   &=\frac{-\kappa_4(\sigma_a,M_f,\sigma_b,M_f)}{2F_aF_b}
     =1-\frac{\operatorname{Cov}(\sigma_a\sigma_b,M_f^2)}{2F_aF_b},\\
  \rho(a,b)&\ \ge\
        c_\delta\frac{[B_{\lfloor c_\delta R\rfloor}
                      -B_{\lceil C s\rceil}]_+^2}
                    {B_{\lceil C R\rceil}
                     \,[B_{\lceil C R\rceil}-B_{\lfloor c s\rfloor}]} .
 \end{aligned}                                                       \tag{8}
$$
取 $0/0=0$。它允许两个根的距离随 $R$ 发散。分子使用两根以外的实际平方泡。

为证，先分别补一份独立物理真空。共同访问某个 $z$ 后，换出的四臂是 $za,zf,zb,zf$。由真实站 $a$ 向 $z$ 沿本色奇边进行首触查询，预定伙伴只取两枚同律的 $zf$，靶为未配的另一枚 $zf$ 路与 $zb$ 路之并。在两个选择中至少一个可翻，仍按固定伙伴逐项注入。这两种输出的源配对都是 $af,bf$，可能不同的 $a,b$ 归一完全保留。故在 $z$ 共访的 Palm 中，原 $af$ 单色根碰另一完整分量的概率至少是 $1/2$；在原律中此单侧命中率至多是 $2\rho(a,b)$，固定各外端的比较再按真实磁势权积分即可。[固定四端的单侧比较 (9)–(10)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md)

只在以 $a$ 为心、内半径 $2s$、外半径 $c_\delta' R$ 的壳 $\mathcal A$ 数共同站。置 $r_a(z)=G(a,z)F_z/F_a$，另一项 $r_b$ 同理。共同站数 $X$ 满足
$$
 EX=\sum_{z\in\mathcal A} r_a(z)r_b(z),\qquad
 EX^2\le C B_{CR}\sum_{z\in\mathcal A}
                                  [r_a(z)^2+r_b(z)^2] .
$$
单套 $af$ 的两访上盖是 $G(z,w)[G(a,z)F_w+G(a,w)F_z]/F_a$。平台上磁势相当，故它至多为 $C G(z,w)[r_a(z)+r_a(w)]$；另一套同理。相乘、用平方和上盖各乘积并沿 $w$ 求和，得到第二式。由 MMS 及 $|a-b|\le s$，壳上两根距 $z$ 的相关都至少是 $q(C|z-a|_\infty)$；对其平方求和给 $EX\ge c[B_{c_\delta R}-B_{Cs}]_+$。平方行和的上端则至多是 $C[B_{CR}-B_{cs}]$，因为壳也避开 $b+Q_{cs}$。用首触 Palm 的 $EX/2$ 与原单侧命中 Cauchy–Schwarz 即为 (8)。

在 $J_R$ 创高的记录，每个固定倍率端壳只花 $O(J_R)$。因此 $B_R-B_s\ge C_\delta J_R$ 时，(8) 简化成 $\rho(a,b)\ge c_\delta(B_R-B_s)/B_R$。例如当一半平方泡在 $s$ 之外时，这批相隔实际格距的两根有统一正概率熔合。这可用于同一粗胞内随机选出的两根，无须以一条给定的 $s$ 步路线逐键开通。若为了用 (2) 把远处预算压至 $O(J_R)$，在只剩 $B_R-B_s\asymp J_R$ 的尺度，(8) 一般只能交付 $J_R/B_R$ 阶的单对下盖。在 $B_R/J_R\to\infty$ 的边际，直接将这两条估计的最坏费用相乘，仍需控制多个近胞碰撞时同一真实样本里的重接。

## 可在未着色总图上选择根

还可允许查询一份普通四流总图本身。在原两套 $ff+0$ 中，$M$ 记四种颜色的总单位多图及四个外端的无序多重集。设 $\pi_x(M)$ 是给定这一报告后 $x\in K_1\cap K_2$ 的条件概率。对任一观察窗 $Q$ 有
$$
 p\ \ge\ \tfrac13 E\max_{x\in Q}\pi_x(M),\qquad
 p\ \ge\ \tfrac29 E\sup_{w\ge0}
       \frac{(E[N_w\mid M])^2}{E[N_w^2\mid M]} .                  \tag{9}
$$
只取支撑于 $Q$ 的权，零分母项记零。确实，(1) 之前的三伙伴首触在给定 $x,M$ 后仍可进行。被翻的是两种颜色的若干单位，四流总整数及无序外端始终保留。$x$ 处的四份 $xf$ 源在给定 $M$ 后仍交换，故逐 $x,M$ 有
$$
 \Pr(S_1\cap K_2\ne\varnothing,\ x\in K_1\cap K_2\mid M)
       \ge\tfrac23\pi_x(M).
$$
在未标记律上先根据 $M$ 挑 $\pi_x$ 最大的站，或选取最优非负站权后作条件 Cauchy–Schwarz，最后用单侧增广上盖 $2p$，即得 (9)。有限图亦可用可数稠密权取上确界。外端的有序配对会破坏这里所用的交换性，故报告只记无序多重集。

$\pi_x$ 可由这份多图上的合法着色数计算。给定有序磁端的一种分组 $(i,j)|(k,l)$，将可辨单位先分成 $\xi$ 与其补，对每个满足 $\partial\xi=b_i\mathbin{\triangle}b_j$ 的选择，其相对计数为 $2^{c(\xi)+c(M-\xi)}$，其中分量数在同一全顶点集上统计。确实，在每组内再分源色与真空色，合法着色数为该组循环空间的大小；两枚循环秩之和等于 $|E(M)|-2|V|+c(\xi)+c(M-\xi)$。然后对外端所有有序指派按原标签重数求和。若某枚 $z\in Q$ 是真实总图中分开四个不同端标记的割点，删去后各磁端分属四个分支且四者原本同属 $z$ 的分量，则任一合法配对的两条真端路都经过 $z$，故 $\pi_z=1$。更一般地，全高斯迫使 $E\max_{x\in Q}\pi_x(M)\to0$，同时 $E\sum_{x\in Q}\pi_x(M)=\mu\asymp J_R$ 可趋于无穷。(9) 允许根据真实未着色几何选择见证，(7) 所述确定权的预算不适用于这种选择。尚无三维估计保证在相同半径能从未着色图选到条件概率保持为正的站。
