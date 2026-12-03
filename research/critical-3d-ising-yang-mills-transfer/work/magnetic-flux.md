# 自由面通量在移动镜面下的骨架占时

在三维最近邻单位耦合、零场、精确 $\beta_c$ 的无限体积自由态，记 $G(x)=\langle\sigma_0\sigma_x\rangle$，$q(n)=G(ne_1)$，$\chi_n=\sum_{|x|_\infty\le n}G(x)$，$p_*=\liminf[-\log q(n)]/\log n$。令 $J_n=\chi_n^2/n^3$。在易感率增长记录上，$J_n$ 既给同协方差软端四磁首项的下界，也给下面真实自由磁骨架在远离终端面区域的穿孔费用的上界。若 $J_n=o(\log n)$，三维 $p_*\ge6/5$ 所需的对数费用必须出现在终端面附近。根部还可按明确的负幂舍去。[旧单元的指数充分条件，尚待独立复核](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)

对同一非负宽磁窗 $a_x=\varphi(x/n)$，软端首项为 $24\sum_z(Ca)_z^4/\operatorname{Var}(a\cdot\sigma)^2$。在窗内一个固定比例的小立方，$\varphi$ 有正下界，再缩一次，内部每个 $z$ 都有 $(Ga)_z\ge c\chi_{c'n}\gtrsim\chi_n$。原方差至多 $C n^3\chi_n$。仅计这些 $z$ 即得 $cJ_n$，每个固定 $n$ 可先用足够大的有限自由盒实现。这一宽窗计算在 $p_*=3/2$ 时也成立。[同协方差轨道的格上首项，式 (11)](../../critical-3d-ising-free-tangent/work/block-quartic-flow.md#保持全协方差的软自旋轨道)

## 独立移动真空镜面

取自由立方 $S_n=[-n,n]^3\cap\mathbb Z^3$，一个完整面 $F_n=\{x\in S_n:x_1=n\}$。写

$$
g(u)=G_{S_n}(0,u),\qquad s(u)=\sum_{x\in F_n}G_{S_n}(u,x),\qquad Z_n=s(0).
$$

以 $g(x)/Z_n$ 抽 $x\in F_n$，从独立的 $0x$ 源电流按固定有向边序取骨架 $\gamma$。另取一份镜面对称自由大盒中的无源整数电流，在格点面 $x_1=n+h$ 上折叠，令 $B_h$ 为近侧连至该面的点，$h\ge1$ 为整数。先固定 $n,h$，对外盒取自由耗尽。对下列有限点集的回避，亦可取孔指示的任一子列极限。记 $d_h(u)=n+h-u_1$，$\ell(t)=-\log(1-q(2t))$。在全部 $n\ge2$、$1\le h\le n$ 上有

$$
\begin{split}
Z_n&\ge (6\tanh\beta_c)^{-1},\\
Z_n\,\mathbb E_\gamma e^{-T_{n,h}}
&\le Z_n\,\mathbb P(\gamma\cap B_h=\varnothing)
\le C h n q(\lfloor n/2\rfloor),\\
T_{n,h}&=\sum_{u\in{\rm range}\,\gamma}\ell(d_h(u)).
\end{split}\tag{1}
$$

第一式是临界锐性和立方对称性。对给定的有限点集，依次披露已经检查且未附面的完整折叠分量。余图的无源电流保持原律，下一点的附面率至多为全格镜像二点 $q(2d_h(u))$。逐次相乘给第一处比较。对最后一处比较，将避孔骨架放入 $S_n\setminus B_h$，删域内每条保留骨架的权增加，再用 GKS 扩大到近半图的余域。折叠换源后，一个端点 $x=(n,k)$ 的平均余域二点为 $G(n,k)-G(n+2h,k)$。单磁转移谱的时间因子满足 $e^{-nE}(1-e^{-2hE})\le C(h/n)e^{-\lfloor n/2\rfloor E}$，横向相位的模为一。对 $(2n+1)^2$ 个端点求和即得 (1)。因此可用 $h=\lceil n^\delta\rceil$ 把整条测试骨架与真空镜面隔开，只在通量上支付 $n^\delta$。旧直链延伸同样距离支付 $(\tanh\beta_c)^{-h}$。[临界锐性与骨架 P1、P3](https://arxiv.org/pdf/1502.03050) · [原折叠换源，§2.2](https://arxiv.org/html/2404.05700v2#S2.SS2) · [逐点完整披露与直链延伸，式 (9)–(11)](../../critical-3d-ising-free-tangent/work/mirror-flux-intersection.md#披露未附面分量后逐段相乘)

## 同一批记录上的占时上界

固定 $1<b<3-p_*$，取 $2n$ 为 $\chi_{2n}/(2n)^b$ 的严格二幂历史记录。MMS 的轴向上下比较给 $\limsup_n\log\chi_n/\log n=3-p_*$，所以这批记录无界。写 $\rho_n=\chi_n/n^3$。对固定 $0<\epsilon<1/4$，沿这些记录有

$$
\begin{aligned}
\frac1{Z_n}\sum_{u_1\le(1-\epsilon)n}g(u)s(u)
  &\le C_{\epsilon,b}\chi_n,\\
\frac1{Z_n}\sum_{u\in Q_r}g(u)s(u)
  &\le C_b\chi_n (r/n)^b[1+\log(n/r)]
       \qquad(1\le r\le n/4),
\end{aligned}\tag{2}
$$

第一式在 $S_n$ 中求和，$Q_r=\{u:|u|_\infty\le r\}$。两个左侧恰为有源电流加独立无源电流后，源分量在相应集合中的不同站数之期望。它们同时上盖单色骨架的占时。这里的 $Z_n$ 保留了同一有限自由立方的实际面通量。

证明先在任一自由图上作两次访问。记 $K$ 为上述并图的源分量。换源给 $Z_n P(v\in K)=g(v)s(v)$，另有 $Z_n P(v,w\in K)\le G_{S_n}(v,w)[g(v)s(w)+g(w)s(v)]$。对 $|K\cap U|$ 用二阶矩，得

$$
\left(\sum_{v\in U}g(v)s(v)\right)^2
\le 2 Z_n\sum_{v,w\in U}s(v)G_{S_n}(v,w)g(w).
$$

若 $U$ 中 $g$ 的最大值不超过其最小值的两倍，便可将右端的 $g(w)$ 换作 $2g(v)$，消去一份正和。所得每个水平集的占时上界是 $4\sup_{v\in U}\sum_{w\in U}G(v-w)$。这一步不要求知道从 $U$ 到自由面的 $s(v)$。[同一源分量的一访与二访公式](../../critical-3d-ising-lorentzian/work/interior-point-correlation.md#带两点源的中间访问)

记录性质及固定倍率比较给 $\chi_t\le C(t/n)^b\chi_n$ 对 $1\le t\le n$ 成立。MMS 遂给 $g(u)\le C\rho_n[n/(1+|u|_\infty)]^{3-b}$。另一方面，在距六面至少 $\epsilon'n$ 的整个内盒，$g(u)\ge c_{\epsilon',b}\rho_n$。为说明记录的适用范围，滑动红外界先给 $\chi_{\lfloor\lambda n\rfloor}\ge c\lambda^2\chi_n$。扣除 $t=\lfloor c_0\lambda^{2/b}n\rfloor$ 的内盒，再用 MMS，得到 $|z|_1\le t$ 时 $G(z)\ge c'\rho_n/\lambda$。内点周围的一个自由小盒用六面镜像作比较，每个像点的费用至多 $C_{\epsilon'}\rho_n$。先取足够小的固定 $\lambda$，即得近内点对的自由二点下界。在两端中点放固定比例的小盒，应用上一段的二访不等式，将能传播的距离增加到原来的 $3/2$ 倍。小盒行和至多 $C\chi_n$，有限次即覆盖整个内盒。此论证只用 $b<2$ 和上述记录界，包含 $b>3/2$ 时存在的记录。[滑动红外界，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) · [自由盒内的镜像及中点迭代](../../critical-3d-ising-lorentzian/work/interior-point-correlation.md#从近邻域传到整个内盒)

在此内盒按 $|u|_\infty\asymp 2^{-j}n$ 分壳，最小一壳包括原点。由刚证的上下界，每壳中 $g$ 的取值只需 $C_{\epsilon',b}(1+j)$ 个二倍水平集。每一水平集的行和至多 $\chi_{\lceil C2^{-j}n\rceil}\le C2^{-bj}\chi_n$，固定倍率用滑动红外比较。求和的尾自 $2^{-j}n\asymp r$ 开始即给 (2) 的根球式，在固定内盒上求全和给 $O_{\epsilon',b}(\chi_n)$。

为涵盖另五个物理面，把 $u_2,u_3$ 的绝对值各向零缩至一半取整，负的 $u_1$ 也作此缩短，正的 $u_1$ 保留。所得映射有有界原像数，把 $u_1\le(1-\epsilon)n$ 的所有点送入一个固定内盒。$g$、$s$ 在每一步均不减。具体地，用相邻待比较位置的中间键面反射，将较大半图取作近侧。给定每对镜点是同号还是异号，把近减远的符号取作异号变量。配对片内的同类符号由正键相连，未配对的近侧自旋也以正键连到活跃符号，故条件符号律是零场铁磁律。切向反射时，$F_n$ 的磁化和展开为两倍同号变量加未配对自旋，系数皆非负，根亦在近侧。两种磁源与近减远的相关都非负。在负 $u_1$ 处作法向反射时，整个 $F_n$ 位于未配对近侧，根仍在近侧。逐步比较并用有界原像数，即将第一式延至所列的整个区域。

## 可按负幂舍去的根球

在 (2) 的区域，$d_h(u)\ge\epsilon n$，且 $\ell(d_h(u))\le C_\epsilon\rho_n$，用 MMS 及 $q(2)<1$。于是对全部 $1\le h\le n$，

$$
\begin{aligned}
\mathbb E_\gamma\sum_{\substack{u\in{\rm range}\,\gamma\\n-u_1\ge\epsilon n}}
        \ell(d_h(u))&\le C_{\epsilon,b}J_n,\\
\mathbb P(B_h\cap\gamma\cap Q_r\ne\varnothing)
&\le C_b J_n(r/n)^b[1+\log(n/r)] .
\end{aligned}\tag{3}
$$

第二式先对独立真空用逐点并集，再用 (2)。如果 $p_*\ge6/5$，任给

$$
0<\tau<\frac{p_*-1/5}{3-p_*},
$$

可选固定 $b<3-p_*$ 和 $\zeta>0$，使沿该批记录、对 $r=\lfloor n^\tau\rfloor$ 有碰孔概率 $O(n^{-1/5-\zeta})$。确实全格包络 $q(t)\le C_\eta t^{-p_*+\eta}$ 给 $J_n\le C_\eta n^{3-2p_*+2\eta}$，代 (3) 后用 $b(1-\tau)>3-2p_*+1/5$ 即可。这个归一概率可以直接从给定剩余路段的无条件避让概率下界中扣除。最弱的 $p_*=6/5$ 允许任意 $\tau<5/9$，平方临界端点 $p_*=3/2$ 允许任意 $\tau<13/15$。这里估计了真骨架与孔在根球中的相遇。整颗球内可以有别处的孔。[原整球覆盖估计，式 (4)–(5)](../../critical-3d-ising-free-tangent/work/mirror-flux-intersection.md#已能支付的穿孔损失)

## 小首项分支迫出的单面占时

固定 $0<\delta<1/5$，取 $h=\lceil n^\delta\rceil$。由 (1)，若 $p_*\ge6/5$，对任意 $0<c<p_*-1-\delta$ 有

$$
\mathbb P_\gamma(T_{n,h}\le c\log n)
\le C_\eta Z_n^{-1} n^{-(p_*-1-\delta-c)+\eta} .
\tag{4}
$$

若记录的一条子列上 $J_n=o(\log n)$，(3) 和 Markov 不等式使 $n-u_1\ge\epsilon n$ 中的费用为 $o_{\mathbb P}(\log n)$。因此每个固定 $\epsilon>0$ 的终端领圈都须在概率趋一的骨架上支付至少 $(p_*-1-\delta-o_{\mathbb P}(1))\log n$，这里读作对任意更小的固定系数成立。若 $J_n/\log n$ 在一列记录上有正下界，则同尺度软端四线首项至少是对数量级，硬端的有号积分仍需比较。特别地，$p_*<3/2$ 时可选 $b>3/2$，在这些记录上已由 $\chi_n\gtrsim n^b$ 得到多项式首项。

还可以让领圈内密集回访获得几何折扣。以法向距离 $d_0=n-u_1$ 把领圈分成 $0\le d_0<h$ 及 $t\le d_0<2t$（$t=h,2h,\ldots<\epsilon n$），第一层也以 $t=h$ 计。对每层真实骨架的站集取立方覆盖，中心取在该层，半径 $0\le r_i\le t/8$，令 $A_t$ 为所有覆盖的最小 $\sum_i(1+r_i)^2$，第一层与相邻层分别记分。每枚球都在镜面一侧。附面分量进入其中必经过其内顶点边界，所以只要求避开这些边界即可。外球可伸出 $S_n$。用逐点完整披露，给定整条骨架，

$$
\mathbb P(\gamma\cap B_h=\varnothing\mid\gamma)
\ge\exp\!\left[-T^{\rm bulk}_{n,h}
               -C\sum_{\rm 领圈层} q(\lfloor t/2\rfloor) A_t\right].
\tag{5}
$$

$T^{\rm bulk}_{n,h}$ 是 (3) 第一行的骨架被积量，层与内区在整数截止处不留空隙。每个边界至镜面的距离至少 $7t/8$，面积至多 $C(1+r_i)^2$，所以 $C$ 在所有层一致。把 (4) 的推导用于 (5) 的指数，又用 (3)，可在 $J_n=o(\log n)$ 的子列上得到，对每个固定 $\epsilon>0$，以概率趋一存在一层

$$
n^\delta\le t\le \max(h,\epsilon n),\qquad
A_t\ge\frac{c_{\delta,p_*}}{q(\lfloor t/2\rfloor)}
       \ge c_{\delta,p_*,\eta}t^{p_*-\eta}\quad(\eta>0).
\tag{6}
$$

因为领圈至多有 $C\log n$ 层。取各层都达不到的小系数将与所需的对数总费用矛盾。可对角取 $\epsilon\downarrow0$ 使选中层的 $t/n\to0$ 依概率成立。单点覆盖亦在候选中，所以 (6) 同时下界不同骨架点数。将局部许多点圈在同一小球内，仍需满足同一界。

实际仍缺的量是终端面领圈中低覆盖费用骨架的原权。例如若 $J_n=o(\log n)$ 的一列记录上，(5) 的领圈和乘其常数 $C$ 以固定正概率不超过 $a\log n$，其中 $a+\delta<1/5$，则 (3) 可在该事件上舍去 $o(\log n)$ 的体费用，(1) 便给 $p_*<6/5$。四维的同一移动镜面估计右端是 $Chn^2q(\lfloor n/2\rfloor)$，已发表的四维两点定理给 $q(n)=n^{-2+o(1)}$。(4) 的相应可用系数为 $p_*-(4-2)-\delta=-\delta$，故此对照没有迫出 (6) 中的正幂余量。原三维模型中尚未排除 (6)，定倍率的全尺度严格增长亦为开放输入。[四维两点下界及红外上界](https://arxiv.org/html/2404.05700v2#S1.SS2)

## 以终端面自身的占时控制薄层

令 $L_j=|K\cap\{u_1=n-j\}|$，$K$ 仍是同一源电流加真空后的源分量。在全部 $0\le j\le n/4$（含非记录尺度）有

$$
\mathbb E L_j\le C\left[\frac{(2j+1)^2}{Z_j}\right]^2\mathbb E L_0
\le C'(1+j)^4\mathbb E L_0,\qquad Z_0:=1 .
\tag{7}
$$

按 (2) 的切向反射，把该层的 $g(u)s(u)$ 之和上盖于其中央半宽横窗之和的常数倍。对窗内站 $u=(n-j,k)$ 取 $w=(n,k)$，以 $u$ 为心的 $S_j$ 全含于 $S_n$。由切向反射，自由小立方中心到该面各站的二点在面中心取最大值，故 $G_{S_n}(u,w)\ge Z_j/(2j+1)^2$。同一图中的 GKS 给 $g(w)\ge g(u)G_{S_n}(u,w)$ 及 $s(w)\ge s(u)G_{S_n}(u,w)$。相乘后对中央横窗一一映至 $F_n$，除以 $Z_n$ 即得 (7)。

在独立镜面 $h=\lceil n^\delta\rceil$ 下，最浅 $m+1$ 层被积的平均费用、以及该段骨架碰孔概率，均至多 $C q(2h)(1+m)^5\mathbb E L_0$，其中 $m\le n/4$。原面量 $\mathbb E L_0=Z_n^{-1}\sum_{w\in F_n}g(w)s(w)$ 可直接由同图两点读取。若临界自由半空间的表面行和 $s_H$ 有限，则各 $s(w)\le s_H$ 给 $\mathbb E L_0\le s_H$。在这一分支对每个 $\kappa<\delta p_*/5$，$m=\lfloor n^\kappa\rfloor$ 的全部浅层费用是 $o(1)$。在 (5) 中将这些站改作逐点披露，同样的 (6) 必须由剩余站在各自层内的覆盖承担。[自由半空间表面行和的适用分支](../../critical-3d-ising-free-tangent/work/defect-plane-propagator.md#真弱缝两侧的体磁腿)

## 中央面平均通量的相对误差

固定二幂 $K=2^k\ge2$，$R=2^j$，$L=KR$，令 $I_L=[3L/4,L]\cap\mathbb Z$。端点改从中央面 $F_n^\circ=\{(n,u):|u|_\infty\le\lfloor n/2\rfloor\}$ 按同一自由立方的二点取样，写 $Z_n^\circ=\sum_{F_n^\circ}g(x)$，$P_n^\circ$ 为相应骨架律与独立折叠真空的联合律。切向反射给 $Z_n^\circ\ge c Z_n\ge c'>0$。对同一窗口中的所有 $n$ 先固定同一二幂镜距 $1\le h\le L/8$。令

$$
D_R(h)=h\chi_R/R^2,\qquad
\mathcal F_R(h)=|I_L|^{-1}\sum_{n\in I_L}
 Z_n^\circ P_n^\circ(B_h\cap\gamma=\varnothing),\qquad
\theta_{K,e}=\frac{16(K^{3/2+e}-1)}{3K^2}.
$$

中央面桥给 $\chi_L-\chi_R\ge(3L^2/16h)\mathcal F_R(h)$。所以任一镜距上的 $\mathcal F_R(h)/D_R(h)>\theta_{K,e}$ 都给出该真实起点的倍率增长。以下将任意这些窗口上的一部分曲线从半径平均的避孔事件中舍去，在这个原单位中精确比较。半径 $n$ 无需满足 (2) 的记录条件。[中央面平均与前缀增长](susceptibility-record.md#同一原壳上的自由面通量)

对任何确定的非空 $U\subset S_n$，令 $N_U=|U\cap{\rm range}\,\gamma|$，$D_U=\sup_{v\in U}\sum_{w\in U}G_{S_n}(v,w)\ge1$。对任意 $M>0$，有

$$
 Z_n^\circ P_n^\circ(N_U>C_M D_U\log n)\le C_M n^{-M}.
 \tag{8}
$$

确实，展开 $(1+s)^{N_U}$，将每组被选的不同格点依骨架首次访问顺序排列。在这些访问处依次切开骨架，余下真实图中的后段用 P2、P3 及 GKS 上盖于未删图二点。求和时放宽各站互异的限制。$m\ge1$ 个标记的未归一系数至多为

$$
\sum_{v_1,\ldots,v_m\in U}g(v_1)
 G_{S_n}(v_1,v_2)\cdots G_{S_n}(v_{m-1},v_m)s^\circ(v_m)
\le |U|D_U^{m-1}|F_n^\circ|,
$$

其中 $s^\circ(v)=\sum_{x\in F_n^\circ}G_{S_n}(v,x)$。首末端点如被选可用零长段，或先去掉这两个点再支付 $(1+s)^2$。取 $s=(2D_U)^{-1}$ 求几何级数，得指数矩乘 $Z_n^\circ$ 至多 $Cn^5$。由 $\log(1+s)\ge1/(4D_U)$ 即得 (8)。对 $O(n^3)$ 个预定集合可同时使用 (8)，只需增大 $C_M$。因此允许按真实磁端点选择其中一枚球。[有序骨架 P1–P3 及引理 2.7 的切割证明](https://arxiv.org/pdf/1502.03050)

记 $p=p_*\in[6/5,3/2]$。在每个 $n\in I_L$ 内，始终舍去根球 $Q_{\lfloor n^\tau\rfloor}$，其中可取 $0<\tau<p/(3-p)$。若该窗的 $h\ge cL^\delta$，$0<\delta<1$ 固定，还可**同时**舍去随机端点 $x$ 周围半径 $n^\nu$ 的球，以及所有横坐标的最浅 $n^\kappa$ 层。可取的正指数为

$$
 \nu<\frac{\delta p}{3-p},\qquad
 \kappa<\delta p-(2-p).
 \tag{9}
$$

若右边非正，相应区域不计。另在 $s_H<\infty$ 分支，薄层可用 $\kappa<\delta p/5$。各区域只取 $S_n$ 中的站，幂次取整。写 $U=U_{n,x,h}$ 为所选区域的并，$\mathcal F_R^{\rm rem}(h)$ 为将实际避孔改为仅要求 $B_h\cap(\gamma\setminus U)=\varnothing$ 后的相同平均。存在 $\eta_L\to0$，对每个先固定的 $M$ 一致有

$$
 e^{-\eta_L}\big[\mathcal F_R^{\rm rem}(h)-C_M L^{-M}\big]
 \ \le\ \mathcal F_R(h)\ \le\ \mathcal F_R^{\rm rem}(h).
 \tag{10}
$$

证明时，对根球用 $D_U\le\chi_{2n^\tau+2}\le C_\xi n^{\tau(3-p+\xi)}$。其镜距至少 $n/2$，(8) 的好事件上，这一部分的 $\sum\ell$ 至多 $C_{M,\xi}n^{-p+\xi+\tau(3-p+\xi)}\log n=o(1)$。端点球对所有候选中心同时用 (8)，只将镜距的下界换为 $h$。对厚 $m+1$ 层的集合，按切向距离逐壳求和，每一层的行和至多 $C_\xi n^{2-p+\xi}$，所以 $D_U\le C_\xi(1+m)n^{2-p+\xi}$。乘 $q(2h)\log n$ 后用 (9)。在 $s_H<\infty$ 分支还可放大至自由半空间。对深度 $i,j$ 的两站，借垂直投影至表面的两条腿作两次 GKS，原半空间二点至多 $C(1+i)^2(1+j)^2H(w_\parallel-v_\parallel)$。垂直腿的下界是 (7) 中的临界小立方，每一表面站均可平移。因此整段的行和至多 $C(1+m)^5s_H$。各估计都用同一原模型的全尺度包络 $q(t)\le C_\xi(1+t)^{-p+\xi}$，严格的指数余量容许选择小的固定 $\xi$。

给定整条骨架，先披露不在 $U$ 中的部分是否全避孔。条件于它全避开，逐站避开剩余部分的概率至少为 $\exp(-\sum_{\gamma\cap U}\ell)$，由 (1) 的完整披露即得。好事件上这个因子至少 $e^{-\eta_L}$，坏事件的**未归一**磁权由 (8) 控制。对 $I_L$ 平均给 (10)。因 $D_R(h)\ge R^{-2}$，余项相对于桥的门槛趋零。若完整通量在某窗低于门槛，则删去这些区域后的通量也至多是 $(\theta_{K,e}+o(1))D_R(h)$。若后者在一个可选镜距超过门槛一个固定相对余量，原通量保有严格增长所需的余量。

这个相对误差对整窗共同的任意实际 $0<\beta\le\beta_c$ 都一致。确实 (8) 保留了该温度的未归一端点权，所用的图内行和与条件附面率全由临界二点上盖。因此也可在所剩部分同时优化 $\beta,h$，$D_R(h)$ 仍取原精确临界值。若 $\beta$ 选得使 $Z_{n,\beta}^\circ$ 本身很小，其真实损失仍在通量中。[同一原壳的温度比较](susceptibility-record.md#同一原壳上的自由面通量)

## 两个指数端点的真实坏窗

置 $X_j=\log_2\chi_{2^j}-3j/2$，$u_{j,k}=(X_{j+k}-X_j)/k$。在 $p=6/5$ 端点，(10) 使所有前缀、所有实际 $n$ 上的根球均可取任意 $\tau<2/3$。例如选 $h$ 为不超过 $L^{1/6}$ 的最大二幂，随机端点球还可选任意 $\nu<1/9$。此时绝对尺度的 $D_R(h)\le R^{-1/30+o(1)}$，实际分母仍逐窗按 $\chi_R$ 读取。

若全部原磁场切向高斯，取库仑占比定理中同一列达到 $\log_2\chi_{2^N}/N\to9/5$ 的前缀。固定 $0<e<1/2$。可取归一库仑协方差的一个有限倍率窗邻域，使其中的 $R$ 已满足 $\chi_{KR}/\chi_R>K^{3/2+e}$，因为库仑核的该比为 $K^2$，且立方边界为零质量集。这些中心的前缀占比下极限至少为 $3/5$。在此实际前缀，前缀不等式 (1) 取 $t=1/e$，右侧趋 $2/5$。每个低增长窗的正部至多 $1+3/(2e)$，其余为零，所以低增长窗在全前缀至少占 $(2/5)/(1+3/(2e))$。它们全部落在库仑邻域以外。因而在邻域补集内，至少以下比例的真实起点满足，对全部可选 $h$ 有

$$
 \text{补集内的比例下极限}\ \ge\ \frac{2e}{3+2e},
 \qquad
 \frac{\mathcal F_R^{\rm rem}(h)}{D_R(h)}\le\theta_{K,e}+o(1).
 \tag{11}
$$

这时 $h$ 小于所选幂宽下限的窗只剔根球，其他镜距还可用 (9)。例如 $e=1/4$ 时补集中有至少 $1/7$ 的低增长窗。如果在严格多于补集 $6/7$ 的起点上能以统一正余量反转 (11)，便和上述全高斯必要条件矛盾。用于这项反证的前缀须是库仑占比定理的达到前缀，或直接证明相应比例对所有达到前缀成立。(10) 在这些起点已经独立支付两端的剔除费用。[库仑占比所需的实际前缀](covariance-spectrum.md) · [前缀必要不等式 (1)](susceptibility-record.md)

在 $p=3/2$ 端点无需高斯假设，$\limsup_N X_N/N=0$。对固定 $k$ 的重叠增量 $u_{j,k}$，前缀均值为 $X_N/N+O(k/N)$，并且 $u_{j,k}\ge-3/2$。因此每一列前缀都必须有至少 $e/(3/2+e)$ 的低增长起点，否则其均值严格为正。这给 (11) 同一比例 $2e/(3+2e)$ 和同一几何上盖，但此处的分母是**整个前缀**。特别选 $h$ 为不超过 $L^{2/5}$ 的最大二幂，已知此分支上 $\chi_R=R^{3/2+o(1)}$，故 $D_R(h)=R^{-1/10+o(1)}$。对任意固定 $0<\xi<1/10$，在这些低增长窗中 (11) 仍成立，所测的只是骨架余部

$$
 \left\{u\in{\rm range}\,\gamma:
 |u|_\infty>n^{1-\xi},\
 |u-x|_\infty>n^{2/5-\xi},\
 n-u_1>n^{1/10-\xi}\right\}.
 \tag{12}
$$

例如 $e=1/4$ 时，每列前缀都有至少 $1/7$ 的起点在上述余部只留下至多 $(\theta_{K,e}+o(1))D_R(h)$ 的中央面平均存活磁权。故端点本身已经强制有一批几何失败窗。另在 $J_n=o(\log n)$ 的历史记录子列上，(6) 才将费用进一步定位到 $o(n)$ 的终端领圈。这批记录与 (12) 的低增长窗口之间的重叠比例仍待估计。[端点全尺度二点幂](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md)

两种端点上的相对下界都可由一个正的原几何事件检验。例如对每条余部取一个隔开它与镜面的有限近侧顶点集，令 $V_{n,h}$ 为该集的 $\ell(d_h)$ 之和，也可对所有这些集合取下确界，站点自身给出有限候选。对任一固定 $A>0$，若在给定 $R,h$ 上

$$
 |I_L|^{-1}\sum_{n\in I_L}P_n^\circ\!\left(
 V_{n,h}\le\log\frac{Z_n^\circ}{A D_R(h)}\right)\ge s,
$$

则 $\mathcal F_R^{\rm rem}(h)/D_R(h)\ge As$，来自逐点完整披露。于是 $As>\theta_{K,e}$ 的统一余量足以把一个起点计入增长。这里可把实际覆盖、避孔事件和相对门槛放在同一窗口测量。已证的两端占时界尚未将 (11) 所要求的补集失败比例或 (12) 的端点失败比例进一步压低。

剩余费用也能完全在有限自由立方的原两点函数中计价。所有低增长起点 $u_{j,k}<e$，所有可选镜距，都必须满足

$$
\begin{split}
E^{\rm rem}_{n,h}
 &=\frac{1}{Z_n^\circ}\sum_{x\in F_n^\circ}
       \sum_{u\in S_n\setminus U_{n,x,h}}
       \ell(d_h(u))\,G_{S_n}(0,u)G_{S_n}(u,x),\\
\frac1{|I_L|}\sum_{n\in I_L}
\left[E^{\rm rem}_{n,h}-\log\frac{Z_n^\circ}{D_R(h)}\right]
 &\ge-\log\theta_{K,e}-o(1).
\end{split}\tag{13}
$$

在每个固定终点 $x$，使骨架带上独立真空后的一访公式上盖其余部的平均 $\ell$ 费用。端点掩码 $U_{n,x,h}$ 在这一步已确定。逐 $n$ 的条件披露与 Jensen 给 $\mathcal F_R^{\rm rem}(h)\ge |I_L|^{-1}\sum_n Z_n^\circ \exp[-E^{\rm rem}_{n,h}]$。除以 $D_R(h)$ 后，(11) 把方括号 $Y_n$ 的 $\exp(-Y_n)$ 的半径平均上盖于 $\theta_{K,e}+o(1)$。再用一次 Jensen 得 (13)。在整窗选择另一温度时，两点、$\ell$ 和 $Z_n^\circ$ 取该温度，只有 $D_R(h)$ 仍按精确临界计算。

因此只要在足够比例的真实起点上，让 (13) 左端比 $-\log\theta_{K,e}$ 小固定常数，便可供应所需的增长窗。大固定 $K$ 时，坏窗在相对费用中还要支付 $(1/2-e)\log K-\log(16/3)+o_K(1)$。更细地，在每个这样的窗中，对于任意 $a\ge0$，满足 $Y_n\le-a$ 的整数半径所占比例至多 $(\theta_{K,e}+o(1))e^{-a}$。在 (12) 的临界端点取 $t<1/10$，因 $Z_n^\circ\ge c'$，$E^{\rm rem}_{n,h}\le t\log R$ 的半径所占比例至多 $R^{\,t-1/10+o(1)}$。这将真正中间部分必须承担的对数费用落在同一坏窗里的多数实际立方上。
