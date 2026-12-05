# 四点达到反泡量级时哪批原格报告必须付费

在三维单位最近邻、精确临界、零外场无限自由态，设所有充分大半径有 $q(r)\asymp r^{-3/2}[\log(2+r)]^\alpha$，$\alpha\ge0$ 固定。写 $u_r=\sum_{Q_r}G(0,z)$、$h_r=u_r/r^3$、$J_r=u_rh_r$、$B_r=\sum_{Q_r}G(0,z)^2$，令 $b_R=J_R/B_R\asymp1/\log R$。本分支的宽窗四点已与 $b_R$ 双侧可比。下面在同一取样中定位承担这份量的真实磁损、窗间距离及原自旋线性预测的余项。[原四点的双侧量级 (1)](localized-magnetic-root-projection.md)

## 一对确定宏距标站所在的真空根

有限零场铁磁图中写 $g_{ij}=G(i,j)$，$C_x$ 为普通双无源原点 $x$ 的完整分量，$\Delta_CG(a,b)=g_{ab}-G_{H-C}(a,b)$，删站处的磁腿补零。$K$ 为一份 $ab$ 源加独立真空的带标总分量，$U(x,y,a,b)=-\kappa_4(\sigma_x,\sigma_y,\sigma_a,\sigma_b)$。则逐固定端点有
$$
 \begin{split}
 E_{00}[\mathbf1_{\{y\in C_x\}}\Delta_{C_x}G(a,b)]
     &=g_{ab}E^{ab,0}[g_{xy}^2-G_{H-K}(x,y)^2],\\
 \tfrac12g_{xy} U(x,y,a,b)&\le
 E_{00}[\mathbf1_{\{y\in C_x\}}\Delta_{C_x}G(a,b)]
                   \le g_{xy} U(x,y,a,b).
 \end{split}                                                         \tag{1}
$$
给 $a,b$ 各放一枚不同的形式场标 $s,t$。在鬼分量恒等式读 $st$ 的系数，普通 $C_x$ 一侧的 $1-e^{-2\Phi_{C_x}}$ 给 $2\Delta_{C_x}G(a,b)$；鬼分量碰到场时两枚鬼单位必在同一色，去掉它们给 $ab,0$，两种颜色合为 $2g_{ab}$。空鬼分量及其归一项由平方差同时扣掉。也可先以有限图的多元 Taylor 展开再耗尽。由 $0\le G_{H-K}(x,y)\le g_{xy}$，平方差与 $g_{xy}\Delta_KG(x,y)$ 在一倍到两倍间，完整磁根的删域恒等式给 $E^{ab,0}\Delta_KG(x,y)=U/(2g_{ab})$。左端的条件总整数给定 $y\in C_x$ 即两份独立 $xy$ 源的总根，下文用 $P_{xy,xy}$ 表这份律。[有限场原根及平方差 (8)–(10)](finite-field-thermal-spectrum.md#有限场和零剂量共用一枚普通双无源分量) · [完整带源分量的精确删域读数 (1)](../../critical-3d-ising-lorentzian/work/magnetic-component-deletion.md)

取 $|x-y|\asymp R$，两枚站权一的预定立方窗 $A,B$ 边长各为固定正倍 $R$，两窗及两点之间的各个间距均为 $\asymp R$。令 $D_C=\Delta_CG(A,B)/G(A,B)$。对任一固定实数 $p\ge1$，
$$
        E_{xy,xy}D_C\ge c b_R,\qquad
        \|D_C\|_{L^p(P_{xy,xy})}\le C_p b_R .                       \tag{2}
$$
下盖在每组确定 $a\in A,b\in B$ 上已成立。选边长 $\asymp R$ 且与四端均隔 $\asymp R$ 的试探盒，定端首碰不等式给 $U(x,y,a,b)\ge c R^3h_R^4/B_R$：分子开方为四磁腿和 $\asymp R^3h_R^4$，两种配对的二访分母均至多 $C R^3 h_R^4 B_R$。除 (1) 以 $P_{00}(y\in C_x)=g_{xy}^2$ 再对 $a,b$ 求和得首式。[固定四个原端的首碰估计 (14)](marked-arm-recoloring.md#首次碰到两个靶以前可换哪一条源)

上盖保留条件事件的真实概率。用盖住两窗的同尺度光滑平台及逐壳投影，$t_j=2^jR$、$K_j=C_x\cap Q_{c t_j}(x)$ 时有
$$
 \sqrt{D_C}\le C\sqrt{h_R}\sum_{j\ge0}
    (1+j)^C 2^{-3j/4}\sqrt{\operatorname{cap}_*(K_j)} .
$$
此处一直用真实 $G$ 计算磁损；$\operatorname{cap}_*$ 是同谱格 Markov 参照 $C_*$ 的容量。每个 $v\in K_j$ 取 $x,y$ 中离 $v$ 较远的 $b_v$，令 $l=|v-b_v|\ge cR$。在以 $v$ 为心的 $[l^{1/4},l^{1/2}]$ 壳读其根中的 $C_*$ 势。低于 $c_0B_l$ 的站组成 $E_j$。所有读势站都在 $Q_{c' t_j}(x)$。由 (7) 证明中的带钟三标比较，任意 $M_0<\infty$ 均有
$$
 P_{xy,xy}(v\in E_j)\le C_{M_0}[\log(2+l)]^{-M_0}
                             \frac{G(x,v)G(v,y)}{g_{xy}}.
$$
特别在给定确定的第二标 $y$ 后仍有这项小因子。确定平衡荷的最大势不超过一，故逐报告有 $\operatorname{cap}_*(K_j)\le C(N_j/B_R+|E_j|)$，其中 $N_j=|C_x\cap Q_{c't_j}(x)|$。[逐壳势延拓及平衡荷交换 (3)–(4)](localized-magnetic-root-projection.md#删方差时保留测试磁窗内的一次实访)

给出远壳及各固定矩的费用。令 $T$ 是该扩盒内的原磁矩阵。由普通真空的 $k+2$ 标 Hamilton 圈上盖，$E_{xy,xy}N_j^k$ 由有限多个
$(T^{m+1})_{xy}(T^{k-m+1})_{yx}/g_{xy}^2$ 的和上盖。单步保留 $g_{xy}$；两步卷积在固定倍 $R$ 内按靠近哪一端分开支付 $C J_R$，外部两腿平方在所有 $j+O(1)$ 张壳上至多 $C(1+j)^{C}J_R$。三步及以上用磁矩阵正谱、$\|T\|\le C u_{t_j}$ 及 Young 的三腿环界 $(T^3)_{vv}\le C h_{t_j}u_{t_j}^2$。于是
$$
 \|N_j\|_{L^k(P_{xy,xy})}
      \le C_k u_R(1+j)^{C_k}2^{(3j/2)(1-1/k)},\qquad k\ge1.
$$
这包含 $\|E_j\|$ 所需的未截高矩。其一矩有额外 $[\log(2+R)]^{-M_0}$，由三标比较及上述两步卷积。将一矩与某个固定 $k>p$ 的矩插值，$|E_j|\le N_j$，可使第 $p$ 矩范数相对于上述 $k=p$ 的右侧多一个 $o(B_R^{-1})$。$j$ 的指数在插值后仍为 $3j(1-1/p)/2$。将各壳能量平方根用 $L^{2p}$ 的三角不等式相加，余项按 $(1+j)^{C_p}2^{-3j/(4p)}$ 可和，证 (2)。[任意固定阶的真空单圈估计 (3)](../../critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md#用一条圈控制同一分量的多点访问)

可让造成这笔损失的两枚磁端与整根真正分开。对给定的 $D>0$ 取 $r=R/(\log R)^D$，在 $D_C$ 的正和中只留 $\operatorname{dist}(a,C),\operatorname{dist}(b,C)>r$ 的项，记为 $D_C^{\rm far}$，仍除以原 $G(A,B)$。若 $D$ 选为依 $\alpha$ 的充分大常数，则有固定 $c,C,L$ 使
$$
 P_{xy,xy}\{c u_R\le |C|\le C u_R,\ C\subset Q_{LR}(x),\
                              D_C^{\rm far}\ge c b_R\}\ge c .
 \qquad
 P_{00}\{\text{上述事件且 }C_x\text{ 到达第二标窗}\}\ge c h_R.          \tag{3}
$$
对任意 $a\in A$，$C$ 碰 $Q_r(a)$ 的两同源概率至多为单源加真空概率的两倍。这是揭去普通双真空碰 $Q_r(a)$ 的所有分量后，避免概率分别为 $E t^2,E t$，$t$ 是同一删域 $xy$ 腿相对于全格的比。原内盒命中上盖及 $x,y$ 离 $a$ 至少 $cR$，使此概率依 $D$ 可小于任意指定的负对数幂；$b$ 同理。因此 $E(D_C-D_C^{\rm far})=o(b_R)$，因逐对损失至多原两点。由 (2) 的二矩和一矩，$D_C^{\rm far}\ge c b_R$ 有正常数概率。六面反射及上述两倍比较给 $P_{xy,xy}(\rho>LR)\le C q(cLR)/g_{xy}$，可先选大固定 $L$；再由固定 $j$ 的 $N_j$ 一矩截去过大体量。若 $|C|\le\epsilon u_R$，各壳确定估计内的 $N_j/B_R$ 都至多 $\epsilon u_R/B_R$，坏势部分在同一律中的贡献为 $o(b_R)$。故这些小根对 $E D_C^{\rm far}$ 至多支付 $C\epsilon b_R+o(b_R)$。必要时用 (2) 把已丢的小概率事件对该均值的贡献也压小，再由二矩得第一式。最后将 $y$ 在一枚与 $x,A,B$ 各隔宏距的固定正比例立方内求和；$\sum_y g_{xy}^2\asymp J_R$，同一输出报告至多计 $C u_R$ 次，给普通率。两端所在的原窗保持预定，被实际计费的是窗中距根 $r$ 外的站对；(3) 未要求两枚整立方都避开根。[真实增广源的局部命中 (5)](magnetic-annulus-guard.md#一枚真实有源电流的整幅边图) · [完整源根的镜面界 (2)–(3)](../../critical-3d-ising-lorentzian/work/folded-brownian-barrier.md)

## 由磁损取权的根在每个尺度的实际半径

固定 $Y=\sum_{Q_R}\sigma_z$，$F_x=G(x,Y)\asymp u_R$。对每个 $x\in Q_R$，只按 $Q_C/F_x^2$ 给普通 $C_x$ 取权，$Q_C=\Delta_CG(Y,Y)$，得 $\nu_{x,R}$。以 $\rho=\max_{z\in C_x}|z-x|_\infty$、$N_s=|C_x\cap(Q_{2s}(x)\setminus Q_s(x))|$，置
$$
 a(s,R)=\frac{1+\log(R/s)}{\log(2+R)}.
$$
对 $\sqrt R\le s\le c_1 R$，$c_1$ 为固定小正数，统一于锚有
$$
 \nu_{x,R}(\rho\ge s)\asymp a(s,R),\qquad
 \nu_{x,R}(N_s\ge c u_s)\asymp a(s,R),\qquad
 E_{\nu_{x,R}}N_s^2\le C a(s,R)u_s^2.                                \tag{4}
$$
这也给固定比例处的 $1/\log R$ 下界，以及给定伸到该半径后在同一厚壳有正概率占 $c u_s$ 站。普通真空的一臂仍为 $\asymp h_s$；(4) 使用的是其删后方差所定根律。

为证，沿上述逐壳投影把 $Q_C/F_x^2$ 以 $\sum_j a_j \operatorname{cap}_*(K_j)$ 上盖，$a_j\le C(1+j)^C2^{-3j/4}$。此处用此前平方后的可和系数即可。平衡荷的高势阈值改为 $cB_s$，所需坏势只对 $|v-x|\ge s^{3/4}$ 报告，以 $x$ 为远端。更近的站全部计作例外。对事件 $\{\rho\ge s\}$，若 $|v-x|\le s/2$，六面反射给
$P_{00}(v\in C_x,\rho\ge s)\le C G(x,v)q(cs)$。确实 $C_x$ 必碰一枚实面，给 $x,v$ 同簇后那次碰面率由两同源的镜面上盖再除 $G(x,v)$ 支付。若 $|v-x|>s/2$，只需 $P_{00}(v\in C_x)=G(x,v)^2$。故扩盒中实际站数的一阶带权和至多为
$$
 C\{J_s+B_{C R}-B_{\lfloor c s\rfloor}+(1+j)^C J_R\}.
                                                                         \tag{5}
$$
高势项以 (5) 除 $B_s$。近例外合计 $C u_{\lceil s^{3/4}\rceil}q(cs)=o(b_R)$，远例外用给定 $v\in C_x$ 后的任意负对数幂低尾，求尽全格仍为 $o(b_R)$。各 $j$ 求和；在所定区间 $B_s\asymp B_R$，由双侧包络逐壳求和得到 (4) 的半径上盖。

同一确定容量比较乘上 $N_s^2$。对扩盒中 $w$ 付一访、对 $s$ 壳的 $z,z'$ 付两访，普通四标圈中若 $|w-x|\le C s$，总和至多 $C h_s u_s^3=C J_s u_s^2$，用 $T^4$ 在 $x$ 的对角及 $T^3$ 的 Young 界即可。若 $|w-x|>C s$，删去该圈在 $w$ 的两腿，各至多 $C G(x,w)$；余两腿对两枚壳站求和至多 $C u_s^2$。故高势部分只给 (5) 再乘 $C u_s^2/B_s$。若 $w$ 是 $|w-x|<s^{3/4}$ 的近例外，$x,w$ 在圈中相邻时贡献至多 $C u_s^2 h_s u_{\lceil s^{3/4}\rceil}$；二者不相邻时四腿都跨壳，贡献至多 $C u_s^2h_s^2 s^{9/4}$。两项均为 $o(b_Ru_s^2)$。其余例外在给 $w\in C_x$ 后有 $E[N_s^4\mid w\in C_x]\le C u_s^4$：对 $|w-x|\le Cs$，六标圈在 $x,w$ 处分为两链，每条除以一份真实 $g_{xw}$ 后， $m$ 个内标的链至多给 $C_m u_s^m$，两步链按靠近哪个端求和，三步及以上用正谱及 Young；若 $|w-x|>Cs$，两条触 $w$ 的远腿均至多 $C g_{xw}$，其余链的行和逐步积分。对远例外率用条件 Cauchy–Schwarz，再以 $G(x,w)^2$ 乘可任意选取的对数幂衰减求和，仍为 $o(b_R u_s^2)$。这给 (4) 的二矩。

最后 (1) 以 $a,b$ 都取 $Y$ 求和，使用 (8) 的两源相遇下盖（或直接用既有定端首碰下盖），得
$$
 E_{\nu_{x,R}}N_s\ge c a(s,R)u_s.                                    \tag{6}
$$
只需向窗内选同壳的一块八分环，那里 $F_z\asymp u_R$。由半径上盖，$0<N_s<c_2u_s$ 的部分至多支付 $C c_2 u_s a(s,R)$。取小 $c_2$，余下部分用 (4) 的二矩作 Cauchy–Schwarz 便给 (4) 的两项下盖。这里各尺度的厚壳始终在同一份真实磁损根律内测量。[原格两种首碰配对及壳份额下盖 (4)–(5)](incipient-root-scale-transfer.md#把两条远磁腿保留在同一份近源试验)

## 指定两枚近端的真实相遇率

设全尾 $q(r)\asymp (1+r)^{-3/2}[\log(2+r)]^\alpha$，$\alpha\ge0$ 固定。取边宽 $\asymp R$ 的非负体磁窗 $Y$，系数有界且在固定比例子窗有正下盖。两枚预定站 $y,z$ 在同一固定倍工作盒中，$s=|y-z|_\infty\le R$，各自到 $Y$ 的磁腿 $F_i=G(i,Y)\asymp u_R$。分别按 $Y_aG(y,a)/F_y$、$Y_bG(z,b)/F_z$ 抽真实远端，再抽两份独立的有源整数。记 $p_R(y,z)$ 为两份整数的并图连通 $y,z$ 的概率，$H_R(y,z)$ 为两枚原有源颜色各自的源分量确实共有格站的概率。对同一个 $Y$，两个交叉配对可交换，故 $p_R/2\le H_R\le p_R$。[指定配对的本色接触 (1)–(3)](magnetic-root-pair-return.md)
同一个 $Y$ 时，(8) 对两条按原流抽取的有序端间磁路自身相交也成立。固定四标，记三种配对的独立路磁权为 $C_\pi$，两条路相交率为 $H_\pi^{\rm 路}$，$u=U/2$。在独立路不交处，原四源展开的该配对密度至少为一，所以 $\sum_\pi C_\pi H_\pi^{\rm 路}\ge\sum_\pi C_\pi-G_4=2u$。每一项至多 $u$，因路相交蕴含两份有源流的四标全通。扣掉近端互配的一项，其余两项在同窗远端平均后相等，所得独立有序路相交率介于 $p_R/2$ 和 $p_R$。[有序磁路的三配对及独立不交权](routed-magnetic-intersection.md)


首先在一份普通双无源图上保留三个预定标签。用 $C_y$ 表 $y$ 的完整分量，给定测试站 $v$，令 $t=\max(|v-y|_\infty,|v-z|_\infty)$。$C_*$ 为原两点的径向格 Markov 参照。取 $t$ 大，置 $m_t=\log(2+t)$、$k_t=\lceil\sqrt{m_t\log(2+m_t)}\rceil$，
$$
 U_v(C)=\sum_{w\in C:\,t^{1/4}\le |w-v|_\infty\le t^{1/2}} C_*(v,w).
$$
有
$$
 P_{00}\{y,z,v\text{ 同簇},\ U_v(C_y)<c_0B_t\}
   \le C e^{-c k_t}\,G(y,z)G(y,v)G(z,v).                            \tag{7}
$$
令 $b$ 为 $y,z$ 中距 $v$ 较远的一端。在所用壳施非负钟势 $W$，钟与原双无源独立，删去每一枚碰钟的完整分量，余域为 $D$。冻结这些分量后，$D$ 内两色仍为独立真空；给定原图，$C_y$ 躲过所有钟的概率为 $e^{-\sum_{w\in C_y}W(w)}$。故三标同簇指标乘这个指数的均值，恰为 $E_D P_{00,D}(y,z,v\text{ 同簇})$，删去的标签计零。在同一 $D$ 用三访上盖；只将 $G_D(v,b)$ 留在余域，另外两条磁腿用全图 GKS 上盖。此时 $E_D G_D(v,b)/G(v,b)$ 正是一份 $vb+0$ 原源根避钟的概率。取已有多壳试验的钟，$W(w)\le\lambda_t C_*(v,w)$，$\lambda_t=C_1\log k_t/(k_t J_t)$，该概率至多 $C e^{-c k_t}$。由于 $\lambda_t B_t\le C k_t$，再用指数 Markov 并取小固定 $c_0$ 即得 (7)。这一步保住了三个实际磁腿；它在 $v=y$ 或 $v=z$ 时同样成立。[预定远端的负指数矩 (6)–(7)](magnetic-shell-potential-tail.md) · [三访与多标圈上盖 (1)、(3)](../../critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md)

对任意固定数目 $m\ge3$ 的预定标记，取 $v$ 为其中一枚，$t$ 改为距 $v$ 最远的标距。类似的低势坏率至多为 $C_m e^{-c_m k_t}$ 乘各 Hamilton 圈磁腿乘积之和，阈值改用 $c_m'B_t$。为了保住每条圈的全部磁腿，将 $[1/4,1/2]$ 分成足够多段，从一个固定有限表中取 $a<b<b'<a'$，使没有标距的 $\log_t$ 值落在 $[a,a']$，各幂次的间隙只依赖 $m$。每条圈有一条从内标 $i$ 到外标 $j$ 的边，$|i-v|\le t^a$、$|j-v|\ge t^{a'}$、$d=|i-j|\in[t^{a'}/2,2t]$。所有圈共用 $W=\lambda_t C_*(v,\cdot)\mathbf1_{[t^{1/4},t^{1/2}]}(|\cdot-v|)$，常数 $C_1$ 可随 $m$ 增大。在以 $i$ 为心、半径 $t^b$ 到 $t^{b'}$ 的子环上，此钟支撑完整，其磁势与以 $i$ 为心的参照核可比。因 $\log d/\log t$ 有固定正下盖，这个子环包含一段 $[d^h,d^{h'}]$，其中 $0<h<h'<1$ 可从只依赖 $m$ 的有限表选择，并有 $J_d\asymp_m J_t$、$k_d\asymp_m k_t$。故 $W$ 逐点上盖相应的 $ij$ 单源多壳钟。在余域单圈上盖中，只对这条边作负指数矩，其余边恢复全图，吸收 $e^{\lambda_t c_m' B_t}$ 即证。即使 $v$ 在某条圈中的两个邻标都很近，该圈仍须通过所选空隙。以上各式也可先对有限宿主写清除和换源，再在固定观测尺度作自由耗尽。

两个指定近端有逐尺度、逐站的双侧读数
$$
 H_R(y,z)\asymp p_R(y,z)
      \asymp\frac{1+\log(R/(1\vee s))}{\log(2+R)},
                 \qquad 0\le s\le R .                                 \tag{8}
$$
为证上盖，写 $Q_C=G(Y,Y)-G_{H-C}(Y,Y)$、$V=G(Y,Y)$。逐站删根一访及换源给
$p_R=-\kappa_4(\sigma_y,\sigma_z,Y,Y)/(2F_y F_z)
 \le E_{00}[\mathbf1_{\{z\in C_y\}}Q_{C_y}]/[G(y,z)F_y F_z]$。
在确定根的分壳投影上界中，$K_j=C_y\cap(y+Q_{b_0 2^jR})$，$Q_{C_y}/V\le C h_R\sum_{j\ge0}a_j\operatorname{cap}_*(K_j)$，$a_j\le C(1+j)^C2^{-3j/4}$。窗和锚的距离限制只改变固定扩大倍数。[逐站一访 (4)](critical-vacuum-root-radius.md) · [确定根的分壳投影及平衡荷交换 (3)–(4)](localized-magnetic-root-projection.md)

令 $L_j=C_y\cap(y+Q_{2b_0 2^jR})$，$b_0$ 取大。对 $v\in K_j$，有 $s/2\le t\le C2^jR$，定义 $U_v$ 的所有站均在 $L_j$。先设 $s\ge\sqrt R$。非例外站对 $\mathbf1_{L_j}$ 的势至少 $cB_{s/2}$。对 $K_j$ 的平衡荷求和、交换非负项，得容量至多为 $C|L_j|/B_{s/2}$ 加 $C$ 倍例外站数。两项均乘 $\mathbf1_{\{z\in C_y\}}$；首项用原三访，第二项逐站用 (7)。由于 $e^{-c k_t}\le C/B_{s/2}$，故
$$
 E_{00}[\mathbf1_{\{z\in C_y\}}\operatorname{cap}_*(K_j)]
  \le \frac{C G(y,z)}{B_{s/2}}
    \sum_{v\in y+Q_{2b_0 2^jR}}G(y,v)G(z,v).
$$
在距 $y$ 不超过 $C s$ 的区，至少一条腿至多 $C h_s$，另一条行和至多 $C u_s$，合计 $C J_s$。更远两腿可比，按真实平方泡壳求和。$R$ 以上至 $C2^jR$ 的贡献至多 $C(1+j)^{2\alpha+1}J_R$。以 $a_j$ 相加，$Vh_R\asymp F_y F_z$，所以 $p_R\le C[J_s+J_R+B_{CR}-B_{\lfloor c s\rfloor}]/B_{s/2}$。对 $\sqrt R\le s\le R$，该量至多 $C[1+\log(R/s)]/\log R$。更近处用概率至多一。

下盖采用保持两枚近端的首碰不等式。在 $Cs\le |v-y|\le cR$，两条近磁腿可比，每个倍径壳的原四腿供应可按该壳平方泡支付一次。在 $s\le\sqrt R$ 时，只取 $R^{3/5}$ 至 $R^{9/10}$ 的环即支付固定泡份额；在 $\sqrt R<s<c'R$ 时，所得下盖是 $c(B_{cR}-B_{Cs})_+/B_{CR}$。对全部 $s\le R$ 还可另在距 $y,z$ 均为 $\Theta(R)$ 的固定比例区取 $\asymp R^3$ 个地址，那里 $F_v\asymp u_R$，两条近腿均 $\asymp h_R$。同一首碰式提供 $cJ_R/B_{CR}$，补足两端少数壳。相加至常数因子即得 (8)，$s=0$ 时两个真根从同一站发出。[两种配对的首碰与环带下盖 (4)–(5)](incipient-root-scale-transfer.md)

## 同一对真源在什么距离内已经接通

将 $Y$ 选为距两近端均 $\Theta(R)$ 的预定宽窗。令 $E_t$ 为 $y,z$ 在两份真实有源流的并图中由一条完全留在 $y+Q_t$ 的实路接通，$t\ge2s$。只查询两端都在该盒内的键就能决定它。对 $w\ge C_\alpha\log\log(3+t)$、$e^{10w}\le t$，置 $m=\lceil 4t e^{8w}\rceil$，并假设 $m\le cR$、$Y$ 的支撑在 $y+Q_{t e^{8w}}$ 以外。则
$$
 P_R(E_t)\le C\left[
     \frac{1+\log(m/(1\vee s))}{\log(2+m)}+w^{-1/2}\right].          \tag{9}
$$
先固定两份电流各自的远端，应用有源电流的内区报告换远端式，取保护倍率 $D=e^w$。$D$ 满足历史泡的固定幂下界，$D^{10}\le t$，两近端均在内盒。将两远端换到距 $y$ 约 $m$ 的一枚预定宽窗，替代端也全部在保护带外；内键事件的误差一致至多 $C/\sqrt w$。再按新旧各自的真实两点端权平均。新图中 $E_t$ 蕴含全图接通，用 (8) 的上盖即得 (9)。此处改变了两枚真实远端，保留了产生原近端连通的全部内键。[保护环上的内外报告及换端 (7)](magnetic-annulus-guard.md)

例如 $s\to\infty$、$t=\lceil s\exp[(\log s)^{2/3}]\rceil$、$w=(\log s)^{2/3}$，只要 $m\le cR$，早接率便至多 $C(\log s)^{-1/3}$。若 $s=\lfloor R^\theta\rfloor$、$0<\theta<1$ 固定，两枚本色源分量以正常数概率实际共站，且在这些已相遇的报告中，以趋一概率不存在留在上述 $Q_t$ 的近端连路。取 $t=s^{1+\epsilon}$、同一 $w$，选充分小且固定的 $\epsilon=\epsilon_\theta>0$，仍有固定正概率真实本色相遇而所有近端连路都要先出这个更大的幂次盒。若 $s=\lfloor R e^{-v}\rfloor$、$(\log R)^{2/3}\ll v=o(\log R)$，取小固定 $c_1>0$ 和 $t=\lceil s e^{c_1v}\rceil$。式 (8) 的本色相遇率至少 $c v/\log R$，(9) 的早接上盖为 $C c_1 v/\log R+o(v/\log R)$；因此有 $c'v/\log R$ 的真实本色相遇必须经过盒外。两枚原色的共站本身可以位于盒内，此时至少一条从近端到该站的臂必须实际出盒再返回。在上述两点包络下，独立证明这对原源在这些较小盒中以较大概率已经接通，会与 (9) 直接冲突。

还可将同一结论定位到真正的有序奇边骨架共站。各色按确定格边次序查奇偶，从 $y,z$ 向自己的原远端走。固定四标全通的总整数图时，三配对的两条独立骨架命中条件率的和至少为二；每配对在全通图中的未归一权相同。减去近端互配的一项，再按同窗远端平均，得这两条实际奇骨架的共站概率至少 $p_R/2$。令 $t=s\exp[(\log s)^{2/3}]$、$l=s\exp[(\log s)^{2/3}/2]$。若它们在 $Q_l(y)$ 内共站，但 $E_t$ 没发生，至少一条真实奇轨迹必从自己的近端先出半宽 $t-s$ 的盒、再返半宽 $l+s$ 的盒。在 $Y$ 与两端相隔 $\asymp R$、$t\ll R$ 的实际端律下，两次有序访问的末腿比 $G(w,b)/G(y,b)$ 在内盒一致有界；晚返的原热估计给此事概率至多 $C_M(l+s)^{-M}+C W_{l+s}W_{t-s}[(l+s)/(t-s)]^{3/2-\eta}$，其中 $W_v$ 是固定对数幂。因而 $s=R^\theta$ 时，给定两奇骨架确实相交，以趋一概率其**全部共站**都在 $Q_l(y)$ 外。取 $t=s^{1+\epsilon},\,l=s^{1+\epsilon/2}$，则有固定正概率能要求共站且全部实际共站都在此固定较大幂距以外。这里按的是原两色在同图的确定查询规则，有限端晚返所需的末腿比由实际远窗支付。[定端全通总图的三种有序骨架 (6)](routed-pair-switch.md#同一结论适用于粗胞上已知的有序奇边骨架) · [有限端晚返的末腿及保护环 (2)](annular-contact-density.md#可以直接移走一条远处相遇的本色磁臂)

## 孔内的线性预测必须重现外邻的磁势

在有限零场铁磁图 $H$ 固定孔 $P$，记 $D=H-P$、$G$ 为原磁二点矩阵、$G_D$ 为自由余图磁二点，$S$ 为 $G$ 在 $P$ 上取 Schur 补后留在 $D$ 的矩阵。对磁窗 $Y$，写 $X=Y-\Pi_PY$，其中 $\Pi_P$ 是原自旋 $L^2$ 中到 $\{\sigma_z:z\in P\}$ 线性张成的正交投影，$\mathcal P_P=\operatorname{Var}(\Pi_PY)$，$Q_P=\operatorname{Var}_H(Y)-\operatorname{Var}_D(Y)$。对 $i\in D$ 置 $K_{ii}=\sum_{z\in P:z\sim i}\sinh^2 J_{zi}$，其它矩阵元为零。则
$$
 S^{-1}-G_D^{-1}\succeq K,\qquad
 \mathcal P_P-Q_P\ \ge\
       \sum_{i\in D}K_{ii}\,\langle X\sigma_i\rangle_H^2 .             \tag{10}
$$
这份修正在原键全部打开时度量。如果孔有悬枝，删损甚至可以为零；例如孔是一枚树叶，磁窗在其外，(10) 容许线性预测方差全部成为余项。

为证，将 $P,D$ 之间的出边从零单调恢复，其余键一直取原值。于中途一枚实边 $e=zi$，$z\in P,i\in D$，写 $g=G_t(z,i)$、$U_e=-\kappa_{4,t}(\sigma_z,\sigma_i,\sigma_\cdot,\sigma_\cdot)$。真实键的逆演化为 $\partial_{J_e}G_t^{-1}=-e_z e_i^{\mathsf T}-e_i e_z^{\mathsf T}+G_t^{-1}U_eG_t^{-1}$，Ding–Song–Sun 给 $U_e\succeq0$，$e_z,e_i$ 为坐标向量。由硬自旋平方为一，$U_e e_i=2gG_t e_i$、$U_e e_z=2gG_t e_z$。在该正矩阵中投到这两列后压缩到 $D$，得到 $\partial_{J_e}(G_t^{-1})_{DD}\succeq[2g/(1-g^2)]e_i e_i^{\mathsf T}$。由 $g\ge\tanh J_e$ 自零积分，至少给出 $\sinh^2 J_e$；在零耦合点用连续性。首末主块分别是 $G_D^{-1}$ 与 $S^{-1}$。(10) 次式用 $G_D-S-S(S^{-1}-G_D^{-1})S=(G_D-S)G_D^{-1}(G_D-S)\succeq0$，且 $S$ 作用在 $Y$ 的外部权上正给 $\langle X\sigma_i\rangle_H$。[原格有号测试的逆演化及正矩阵性](irreducible-magnetic-response.md#加一枚或两枚真实幽灵自旋)

给 $Y$ 取方差为一的固定非负光滑体窗，三维全尾 $q(r)\asymp r^{-3/2}[\log(2+r)]^\alpha$ 的分支上可留至少 $c h_R$ 的普通双无源原点根 $P$。同一批报告有 $|P|\asymp u_R$、$P\subset Q_{LR}$，至少 $cu_R$ 枚不同的外邻站，且 $\operatorname{cap}_*(P)\le C u_R/B_R$。取 $L$ 固定，再把窗心置于距 $Q_{LR}$ 为 $\Theta(R)$ 的确定位置。对各个外邻 $i$ 都有 $G_H(i,Y)\asymp\sqrt{h_R}$，并且
$$
 \mathcal P_P\asymp J_R/B_R,\qquad
  \frac1{|\partial_{\rm out}P|}\sum_{i\in\partial_{\rm out}P}
   \frac{|\langle (Y-\Pi_PY)\sigma_i\rangle_H|^2}
        {G_H(i,Y)^2}
       \ \le\ C/B_R .                                                  \tag{11}
$$
确实，真出边供应中有 $cu_R$ 枚不同的内端，各自到 $Y$ 的磁势 $\asymp\sqrt{h_R}$，表内每个磁行和至多 $CB_R$。以表上的均匀和作线性预测给 $\mathcal P_P\ge cJ_R/B_R$。整根容量在此固定体量带的未条件均值至多 $C J_R/B_R$；Markov 截去 $C'$ 足够大时 $\operatorname{cap}_*(P)>C'u_R/B_R$ 的报告，余率仍为 $c'h_R$。光滑窗原磁势在整孔的线性预测上盖为 $C h_R\operatorname{cap}_*(P)$。在 (10) 另用 $Q_P\ge0$ 与原单键强度即得 (11)。该不等式限制孔内线性磁读数对外邻的预测误差；两项同阶的四点界仍容许这个误差。[真实出边表与磁行和 (3)](ordinary-mass-magnetic-damage.md#大根有一批可单独减弱的真正出边) · [整根的平均平衡荷 (8)](magnetic-shell-potential-tail.md#在普通根上回收平衡荷和原四点) · [光滑磁势的全格预测上盖 (7)](magnetic-shell-equilibrium-charge.md#从平衡荷到真实删域方差)

三枚真实自旋的响应还能支付同一笔余项。以共同键强 $0\le t\le\beta_c$ 恢复全部出边，写 $X_t=Y-\Pi_{P,t}Y$、$b_v=\langle X_t\sigma_v\rangle_t$。每个 $e=zi$、每个 $t$ 可任取一站 $w$，置 $p=G_t(w,i)$、$q=G_t(w,z)$、$g=G_t(z,i)$、
$\gamma=q-2g(p-gq)/(1-g^2)$ 及 $\rho=2(p-gq)(q-gp)/(1-g^2)$。则
$$
 \begin{aligned}
 \mathcal P_P-Q_P
 &= \int_0^{\beta_c}\sum_{e=zi}
               -\operatorname{Cov}_t(X_t^2,\sigma_z\sigma_i)\,dt\\
 &\ge\int_0^{\beta_c}\sum_{e=zi}
    \left\{\frac{2g\,b_i^2}{1-g^2}
    +\frac{|\langle X_t(\sigma_z\sigma_i\sigma_w
                            -g\sigma_w-\gamma\sigma_i)\rangle_t|^2}
           {\rho}\right\}\,dt .                                      \tag{12}
 \end{aligned}
$$
首式微分最佳剩余方差 $\min_a\operatorname{Var}_{H_t}(Y-\sum_{z\in P}a_z\sigma_z)$；系数导数因正交而消掉。每一边有 $b_z=0$，故被积量就是 $U_e(X_t,X_t)$。从 $U_e$ 减去 (10) 所用的两列投影，余矩阵仍正，其 $w,w$ 元恰为 $\rho$，$X_t,w$ 元为分子内期望的负值。Cauchy–Schwarz 给次式，$\rho=0$ 时相应分子为零、按零项计。原有界度给 $g\le\tanh(6\beta_c)<1$，从而 $\rho\le C$。于 (11) 的每枚根，这些三站响应平方在真实出边及 $[\beta_c/2,\beta_c]$ 上的均值至多 $C h_R/B_R$。线性项的 (11) 在未改临界态成立；三站项的估计保留所示键强积分。有限域证明后，先固定 $R$ 和有限孔作自由耗尽，可由 $Q_{LR}$ 中只有有限种孔形传到所选普通报告。

## 在同一枚普通大根上抽一次真实的两源热试验

(3) 的正比例普通报告还给实际近邻分离试验一份下盖。写 $\ell=R/(\log R)^D$、$d_0=C_\alpha\log\log(3+R)$。只将完整 $C$ 的全部出边设为 $t\beta_c$，其余键保持 $\beta_c$，试验图记为 $H_t$。给定 $C$ 后，把两预定窗各自离 $C$ 不超过 $\ell$ 的站权置零，得到 $A_C,B_C$。先在实际出边中匀选 $ij$，$i\in C,j\notin C$，并在 $[c_0/\sqrt{B_R},1]$ 匀选 $t$。公平选择 $i\to A_C,j\to B_C$ 或相反分工。按各自在 $H_t$ 的两点选端，独立取两枚相应的有源整数，零权时计失败。以 $\mathcal H$ 表二者在总图中分离，而且从 $i$ 到自己远端的本色有序奇路使用另一枚出孔边，其内端离 $i$ 至多 $d_0$。则可保留
$$
 P_{00}\!\left(cu_R\le |C|\le C'u_R,\ C\subset Q_{LR}(x),\
                    \Pr(\mathcal H\mid C)\ge c'/B_R\right)\ge c''h_R .
                                                                         \tag{13}
$$
所有表均由这枚未经热偏置的普通分量确定，所计的两枚磁窗标各距整簇至少 $\ell$。

为证，取 (3) 中未标的普通事件 $\mathcal E$，其率 $\ge c h_R$，每份报告都有 $G(A,B)D_C^{\rm far}\ge c R^3u_R b_R$。该损准确等于从零恢复全部出边时 $A_C,B_C$ 两种有源分离权的温积分，因为窗端均在 $C$ 外。定义
$S(C)=\sum_{i,k\in C} e^{c_*|i-k|}G_C(i,k)$，其中 $G_C$ 是在诱导域重新放自由临界自旋的磁腿。已有带至多三个同簇标的内图严格衰减，$c_*$ 取足够小。对 $\mathcal E$ 不必再要求它在某个指定小窗有大体量；只用全簇 $M\ge c u_R$、$C\subset Q_{LR}(x)$，便有
$$
 E_{00}[\mathbf1_{\mathcal E} S(C)]
  \le C u_R^{-1}\sum_{i,v\in Q_{LR}(x)}
            P_{00}(x,i,v\text{ 同簇})
  \le C_L J_R .
$$
末步为三腿圈的 Young 上盖。因此在仍有 $c'h_R$ 的原报告上可要求 $S(C)\le C u_R$。以下对每份如此选出的根逐图估计。内端 $i$ 的磁腿用 $C$ 作为 Simon–Lieb 的自由切割内域，外端远腿一致上盖 $C u_R$。由每站度数有界，最初 $[0,\tau]$ 的全部热积分只费 $C \tau^2 u_R^2 S(C)$；取 $\tau=c_0/\sqrt{B_R}$，$c_0$ 足够小。若所抽分离磁路避开内端位于 $Q_{d_0}(i)$ 的全部出孔边，先删去这些边再作同一切割，对余边的两内端有 $|i-k|>d_0$，故这批热权只到 $C u_R^2e^{-c_*d_0}S(C)$。$C_\alpha$ 取大可使两批之和不足 (3) 所交权的一半；所保留路必避开 $j$，故使用的出孔边确与 $ij$ 不同。按两端原站权乘回的每种配对磁腿积至多为 $C u_R^2$，边数至多 $6|C|\le C u_R$。余下的真实热权除以这些上盖、再对均匀选边/选温/选向的概率作规范，便得 $c'/B_R$。这里使用了 $R^3u_R b_R/u_R^3=1/B_R$。[内图的严格亚临界衰减、两枚出孔键与有序路 (8)–(9)](ordinary-mass-magnetic-damage.md#给实际分量内部重新放入临界自旋)

(13) 是在变键图的真分离两源上已付的热量。每站的目标热费仍随 $B_R$ 增长而变小。要排除尚容许的两点历程，独立证这类报告的原热成功率为 $o(1/B_R)$，或反向提高未改两源在 (9) 小盒内的早接率至超过所示上盖，都是能抵达原四点的检验；已有估计尚未给这两项中的任何一项。
