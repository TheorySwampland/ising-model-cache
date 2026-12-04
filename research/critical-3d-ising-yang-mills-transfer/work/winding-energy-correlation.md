# 两道远温带之间的绕圈能量关联

取 $B=\Gamma\times C_n$，$\Gamma$ 为有限自由正方形，$n$ 偶；$\widetilde B$ 是真实 $2n$ 周覆盖。在相距半周的两道不交带 $U,V$ 内，把原最近邻键各自设为 $s,t$，其它键仍为 $c=\beta_c$。写 $D(s,t)=2\log Z_B(s,t)-\log Z_{\widetilde B}(s,t)$。下文用到的高斯输入只在 $n\sim t_0R,\ \Gamma=Q^{(2)}_{\lfloor MR\rfloor}$ 时取 $\liminf_R D(c,c)\ge c_{t_0}M^2\log M$，先固定充分大的 $M$，再送 $R$。有限图恒等式本身不需切向。[有限热迹及其适用的 Riesz 切向 (5)](periodic-film-magnetic-count.md)

## 两道带的有限差消去全部近键

记 $E_U,E_V$ 为两带各自的原自旋键积之和，加波浪线表示覆盖两份提升的和。在整张参数矩形上，
$$
 \begin{aligned}
 D(c,c)-D(s_*,c)-D(c,t_*)+D(s_*,t_*)
    &=\int_{s_*}^c\!\int_{t_*}^c\mathcal C(s,t)\,dt\,ds,\\
 \mathcal C(s,t)
    &=2\operatorname{Cov}_{B,s,t}(E_U,E_V)
         -\operatorname{Cov}_{\widetilde B,s,t}(\widetilde E_U,\widetilde E_V).
 \end{aligned}                                                         \tag{1}
$$
求两次真实配分导数即得。所有保留的协方差均在同一张图同一组耦合下读取，每对所测键的时间距至少为 $n/2-O(k)$，$k$ 为带宽。另令 $N_U,N_V$ 为普通 FK 的两带实开键数，则底图项可用 $4\operatorname{Cov}(N_U,N_V)/(p_s p_t)$ 代替，$p_h=1-e^{-2h}$，覆盖同理。这由给定自旋后的不同边独立得到。

每个单带终点的压强已由局部止挡上盖，而 $D(s_*,t_*)\ge0$ 是无奇绕圈概率的负对数。因此冷冷、热热两个矩形的 $\mathcal C$ 积分均至少为 $D(c,c)-O(1)$；一冷一热时，按正向积分的 $-\mathcal C$ 有同样下盖。$k=\lceil\exp((\log n)^{2/3})\rceil$ 时可共用确定的 $s_*,t_*\in\{c-\epsilon_n,c+\epsilon_n\}$、$\epsilon_n\downarrow0$，并保持自由横侧。两个温度值通常不同。冷冷矩形中，GKS 允许直接舍去覆盖项作上盖。[缩温带的两个物理止挡 (1)](film-layer-transfer.md#把热迹的下盖压进一段趋零的局部温差)

若只改两道各含 $|\Gamma|$ 条竖键的单层时间接缝，任一道降到零都使二覆盖变为两份底图，三个角的 $D$ 全为零。因此 $D(c,c)=\int_0^c\int_0^c\mathcal C(s,t)\,dt\,ds$ 没有终端误差。在两个缝均断时，$B$ 是两份独立的自由半条；$\widetilde B$ 是四份。相对自由面的磁二点矩阵记为 $K$。对底图两枚缝键，其键积乘积的均值为一对半条磁腿之积；覆盖上任取这两缝的提升，至少一份半条只留一枚自旋。因此 $\mathcal C(0,0)=2\|K\|_{\rm HS}^2$。

## 在齐次临界底膜上扣除能量的线性部分

两带由半周平移交换，零场均值以下均取普通齐次临界底膜。令 $L_\eta(U)=\exp(\eta\epsilon_n E_U)/E\exp(\eta\epsilon_n E_U)$，$\eta\in\{-,+\}$，$V$ 同样定义。有限温度改动仅用于证明，以下检验的采样律始终是 $(c,c)$。半周对称使两条带的混合权可同取。令
$$
 H_{\eta\xi}=E[(L_\eta(U)-1)(L_\xi(V)-1)] .
$$
底图对数配分的同号矩形差恰为 $\log(1+H_{\eta\eta})$，覆盖的同号矩形差由 GKS 非负。(1) 和两个单带止挡遂给 $1+H_{\eta\eta}\ge \exp[(D(c,c)-C)/2]$。异号矩形的底图对数配分差非正，故 $-1\le H_{+-}=H_{-+}\le0$。从而
$$
 \lambda_{\min}(H)\ge \exp[(D(c,c)-C)/2]-2.                           \tag{2}
$$
这是原态上两类归一热扰动的二阶矩阵结论。它可以绕开任意一枚预定实测试 $Y$：取 $a^2+b^2=1$ 使 $F(U)=a(L_+(U)-1)+b(L_-(U)-1)$ 在该临界态与 $Y$ 不相关，把相同系数用于 $V$。则仍有 $E F(U)F(V)\ge\lambda_{\min}(H)$。特别可取 $Y=E_U$。若希望测试非负，分别在正、负倾斜下的 $E_U$ 均值夹住未倾斜均值，故可取 $a,b\ge0,\ a+b=1$ 让 $aL_++bL_-$ 与 $E_U$ 不相关，其跨带截断至少为 (2) 的一半。

还可将每个 $L_\eta(U)$ 替为给定 $U$ 两侧紧邻格层全部自旋的条件均值。这是带内配分比的真实边界函数。两条带的内部在给定外部后独立，所以跨带的 $H$ 全部保持。对换过的两函数可重新选系数以去掉预定 $Y$。估计约束的是指数剂量响应；这些归一变量的自身二阶矩可很大，(2) 没给有界临界热探针的相关系数以正常数下盖。

## 只在被同一奇分量占据的套窗里计逆长度

对较冷的单带终点另给定量上盖。设 $q(r)\asymp r^{-3/2}\ell(r)$、$\ell(r)=(\log(2+r))^\alpha$、$\alpha>0$，$B_r=\sum_{Q_r}G_c^2$，$L(b)$ 为近临界自由态的 DCP 锐长度。在一条宽 $k=\lfloor\theta n\rfloor$ 的带 $W$ 中冷至 $b<c$，$0<\theta<1/8$ 固定，其余键临界。则对边长 $n^{1/2}\le\operatorname{side}(\Gamma)\le n^2$ 的截面，
$$
 D(b,c)\le C_\theta\,\frac{|\Gamma|}{n^2}\,
       B_n\ell(n)^2(\log n)^{5/2}
           \exp[-c_\theta k/(1+L(b))].                                \tag{3}
$$
指数中的 $c_\theta>0$ 为常数。在 $k/(1+L(b))\ge A_\alpha\log\log n$ 即可支付宏观面积；$A_\alpha$ 足够大时还能得 $o(|\Gamma|/n^2)$。

在 $W$ 内取同心全横窗 $W_0\subset\cdots\subset W_m$，初末宽分别约 $k/4,k/2$，每侧相邻间隔至少 $d=\lfloor k/(16m)\rfloor$，$m=\lceil C\log n\rceil$。每个接缝总数为奇的并图顶点分量 $C'$ 都访问全部时间层，所以 $|C'\cap W_0|\ge c k$，而 $|C'\cap W_m|\le|\Gamma|k$。于是可为**每个分量各自**选第一枚 $j<m$ 使 $|C'\cap W_{j+1}|\le2|C'\cap W_j|$。在 $C'\cap W_j$ 均匀标一点。二覆盖换源后，源骨架仍在该投影整分量内。令 $l_{j+1}$ 为这条骨架在 $W_{j+1}$ 两份提升内部走过的键数，则 $1\le l_{j+1}\le12|C'\cap W_{j+1}|\le24|C'\cap W_j|$。上界仅用了格点度及每点有两个提升。标点分母可由 $24/l_{j+1}$ 上盖，此后才放宽选窗规则、投影互斥等限制。

在 $1/l_{j+1}$ 的拉普拉斯积分中只对 $W_{j+1}$ 的提升内键作 $\tanh b(z)=e^{-z}\tanh b$ 的辅助降温。其它键保持原温度。高温骨架的偶图配分比在增键时不增，故在任意此前骨架产生的删域中，带 $e^{-z l_{j+1}}$ 的骨架权均由该辅助温度的原磁腿上盖。逐根从末根付回，按所有 $j$ 和所有标点求和；$h$ 枚奇分量的 $h!$ 分母仍给指数级数。标点 $x\in W_j$ 距辅助冷窗边缘至少 $d$，距真正冷带边缘至少 $k/5$。在其 $d/2$ 邻域用 $b(z)$ 的锐长度见证集反复作 Simon–Lieb，每步行和至多 $1/2$，再于仍留有 $ck$ 宽度的真 $b$ 区间继续射出。若某锐长度大于可用步长则相应阶段用一次平凡界。最后一腿时间距仍为 $n-O(k)$，经 GKS 增广、周期展开和轴向可和包络，至多 $Cq(n)$。靠横向自由侧壁的见证盒直接取交，出到缺失边的项为零。这样得到
$$
 D(b,c)\le C m|\Gamma|k q(n)e^{-c k/(1+L(b))}
             \int_0^\infty A_d(z)\,dz .                               \tag{4}
$$
在固定的高温路径和阈值 $z_*$ 以下，可用 $A_d(z)=C\exp[-c d/(1+L(c(z)))]$，其中 $\tanh c(z)=e^{-z}\tanh c$，因为 $b(z)\le c(z)$。$z\ge z_*$ 时改用 $C(C'e^{-z})^{\lfloor d/3\rfloor}$；这是先走出辅助窗内 $d/3$ 步的路径和，余留的真冷带射出不变。[二覆盖骨架的单点选择及冷积分 (3)–(4)](../../critical-3d-ising-lorentzian/work/film-pressure-bound.md)

上述积分至多 $C B_d\ell(d)d^{-3/2}$。具体令 $v=\chi(c(z))$；在 $v\le d^{15/8}$ 及固定近临界区，$|dz|\le C B_d\,|dv|/v^2$，原锐长度上盖是 $L(c(z))\le C(\ell(d)v)^{2/3}$。代入指数核并对 $v$ 积分给所需费用。$v>d^{15/8}$ 的温宽为 $d^{-15/8+o(1)}$；远离临界的有限 $z$ 区间有指数小因子。代 $d\asymp n/\log n$ 回 (4) 即得 (3)。这里的套窗使原冷穿越和逆长度积分在同一根上各付一次，未按全体 $|\Gamma|$ 个可能的稀有单臂作无权并集。[端点的亚临界锐长度和温宽](../../critical-3d-ising-lorentzian/work/endpoint-cylinder-pressure.md)

## 两端都各占一条真近邻键的分离见证

取上节宽度的两道互隔带。可用全格同温的实际 $\chi$ 决定孤立冷端 $b=b_n$：
$$
   \chi(b)=v_b=c_0 n^{3/2}\ell(n)^{-1/2}(\log\log n)^{-3/2},
       \qquad (c-b)v_b\le C B_n .                                    \tag{5}
$$
$c_0$ 足够小。确实，取 $a^{3/2}\ell(a)\asymp v_b$。DCP 在 $r=\lfloor c' L(b)\rfloor$ 的实际点态下盖和 MMS 给
$r^3\le C v_b[v_b+r(\sqrt a\,\ell(a)+v_b/a)]$：半径 $a$ 以外的轴向加权一阶和以 $C v_b/a$ 支付。故 $L(b)\le C v_b^{2/3}\ell(a)^{1/3}$，在 (5) 至多 $k/(A_\alpha\log\log n)$。这里直接在锐长度以内取 $r$；从轴向指数长度的小并不能反推这一步。因 $v_b\le u_n$，$(c-b)v_b\le C B_n$ 是原热微分积分界。[实际点态长度与温宽 (3)–(5)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

以 (3) 支付 (1) 的两个单冷角，保留底图正项。对每枚 $e=uv\in U$、$f=xy\in V$，真实能量协方差为两项之和。第一项为 $G(u,x)G(v,y)$ 乘两份独立 $ux,vy$ 有源电流的源分量在并图中相离的概率，另一项交换 $x,y$。这是普通四源换源恒等式。矩形中所有键都不超过 $c$，故裸磁腿的时间像上盖一致成立。设 $r$ 为两站横距，在 $r\le CMn$ 有 $G\le C\ell(n)/(n\sqrt{n+r})$；这是按时间距和横距的较大者支付各像，固定 $M$ 后 $\ell(Mn)/\ell(n)\to1$。二维壳和给每个第一横站一行两腿乘积至多 $CM\ell(n)^2/n$。对带深、第一横站及两温求和，全部裸源权至多
$$
 C (c-b)^2 k^2|\Gamma| M\ell(n)^2/n
       \le C M^3 B_n^2\ell(n)^3(\log\log n)^3 .                       \tag{6}
$$
若有文首高斯热迹下盖，先固定充分大 $M$，在同一原尺度列每个充分大半径，至少有一组真实温度 $(s,t)\in[b_n,c]^2$、一对相隔 $n/2-O(k)$ 的近邻键及一种配对，使
$$
  \Pr_{B,s,t}^{ux,vy}
    (\text{两份源分量在并图中相离})
    \ \ge\ \frac{c_{t_0}\log M}
                {M B_n^2\ell(n)^3(\log\log n)^3}.                    \tag{7}
$$
这两个伙伴也相距一格，所有四端及两电流属于同一份具有两道稍冷带的宿主。等价地，这一下盖适用于按 (6) 的真实裸两腿和温度 Lebesgue 测度作偏置后的平均概率。若能在该试验中给相离率以固定负幂上盖，则已排除相应 Riesz Gaussian 切向。原半空间的表面相离上盖使用自由面起点和在深层独立抽取的两个宽窗伙伴，尚未给出 (7) 这对相邻远端的同宿主上盖。[自由半空间的实际根距与伙伴律 (1)](surface-layer-return.md)

(1) 移走了所有同带近键，(2) 在齐次临界态消去一枚预定线性读数，(7) 给局部温差趋零的正配对试验。目前这些结果仍容许原热迹的超面积下盖。

## 整张膜处于同一实际温度

相离见证还能移到普通**齐次**近临界圆柱。牺牲的距离是一个明确的对数幂。存在固定 $K_\alpha<\infty$，使上述热迹列的每个充分大半径都可选一个 $s_R\in[b_n,c]$，以及时间距至少 $n/(\log n)^{K_\alpha}$ 的两枚近邻键，在所有键均为 $s_R$ 的同一有限圆柱上，其中一种双长源配对有
$$
 \Pr_{B,\mathrm{hom}\ s_R}^{ux,vy}(\text{两源相离})
       \ge \frac{c_{t_0}}{M^3 B_n^2\ell(n)^3(\log\log n)^3}.          \tag{8}
$$
$\Gamma$ 仍取自由侧壁，时间仍为周期，温度趋于 $c$。这里没有要求分离率随温度单调。

把 $U,V$ 取为两个**互补半周**。在两块交界的格层将横键作用各给一半，其余键分给所属的块，因此 $E_U+E_V$ 是全膜总键能。令 $T(s)$ 为一份 $s$ 温度的自由截面半周对称转移核，在端层各只计一半横键；未归一矩阵满足 $Z_B(s,t)=\operatorname{Tr}[T(s)T(t)]$，自旋数的固定因子在以下比值中抵消。只将一半设为 $b_n$ 时，中间仍含 (3) 所用的完整等温带；其余键至多 $c$，原套窗证明逐步相同。半权的分界层在标根和两次射出的区域外。因此 $D(b_n,c)=o(|\Gamma|/n^2)$，相反角也一样。GKS 对覆盖的温度矩形差仍成立，两面权虽有交叠，同键的方差也非负。令 $v_s=T(s)/\|T(s)\|_{\rm HS}$，得到
$$
 0<\langle v_{b_n},v_c\rangle_{\rm HS}
     =\frac{Z_B(b_n,c)}{\sqrt{Z_B(b_n,b_n)Z_B(c,c)}}
     \le \exp[-(D(c,c)-2D(b_n,c))/4] .
$$
在有限矩阵的 Hilbert 球面上，弧长至少是夹角；只对核的两个独立参数各求一次导数，有
$$
  \int_{b_n}^c\sqrt{\operatorname{Cov}_{B,\mathrm{hom}\ s}(E_U,E_V)}\,ds
     =\int_{b_n}^c\|v_s'\|_{\rm HS}\,ds
     \ge\arccos\langle v_{b_n},v_c\rangle_{\rm HS}.                  \tag{9}
$$
等号因为归一矩阵导数的模方等于 $\partial_s\partial_t\log Z_B(s,t)|_{t=s}$。固定足够大的 $M$ 后右边至少为一，故某一**全膜同温**的 $s_R$ 满足 $(c-b_n)^2\operatorname{Cov}_{s_R}(E_U,E_V)\ge1$。球面夹角有界，(9) 只回传正常数。

还须消掉紧贴分界层的键对。记两键的最小周期时间距为 $j$。在两个互补半周内选择这样的两层，可能性至多 $C(1+j)$，包括两端的半权键。在齐次 $s\le c$ 时，用时间像上盖两条交叉磁腿，每个第一横站对另一横面的乘积行和至多
$$
           C\ell(n)^2[(1+j)^{-1}+M/n].
$$
横距 $\rho\le n$ 时，以 $C\ell(n)[(1+j+\rho)^{-3/2}+n^{-3/2}]$ 上盖一腿后求二维平方和；$\rho>n$ 时用 (6) 的远横距上盖。交叉配对只差固定格步；重合端点、同键也由该近距上盖计入。因此 $j<h$ 的全部能量截断至多 $C|\Gamma|\ell(n)^2[h+Mh^2/n]$，所有 $j$ 的裸源权至多 $C M^3n^3\ell(n)^2$。取 $h=\lfloor n/(\log n)^{K_\alpha}\rfloor$，其中 $K_\alpha>7\alpha+2$；因 $B_n\asymp(\log n)^{2\alpha+1}$，(5) 给 $(c-b_n)^2|\Gamma|\ell(n)^2 h=o_M(1)$。在 (9) 给出的同一个 $s_R$ 扣除全部近项后，远键仍提供至少 $[2(c-b_n)^2]^{-1}$ 的能量协方差。对远键用两种原四源分离配对，再除以上述全体裸磁权，便得 (8)，也给相应裸磁权偏置下的同温平均下盖。未证明这一读数可从 $s_R$ 单调传到精确临界，或在横向、时间同步耗尽时保持同样的源条件。

## 在齐次精确临界态测两次添一层

还有一个保持所有采样温度为 $c$ 的读数，代价是允许在同一有限截面内选时间周长。记 $a_j=\log P_\Gamma(j)$，$\kappa_j=a_j-2a_{j+1}+a_{j+2}\ge0$。在齐次 $j$ 周膜一对相邻格层自旋 $u,v$ 上定义
$$
  L(u,v)=\exp[-c\sum_xu_xv_x]\,
    \sum_{z\in\{\pm1\}^\Gamma}
       \exp\!\left[c\sum_{x\sim y\in\Gamma}z_xz_y+
                           c\sum_x z_x(u_x+v_x)\right].
$$
它就是以增加一个真实自由横层替换一道时间键的权比。取两道不同竖缝，各自读取 $L_1,L_2$，可以选择相隔半周。真转移 $T$ 给 $L(u,v)=(T^2)_{uv}/T_{uv}$（取未归一的 $T$）。故
$$
 \log\frac{E_{B_j,c}L_1L_2}{E_{B_j,c}L_1\,E_{B_j,c}L_2}
       =\kappa_j,\qquad
 \sum_{j=n}^\infty(j-n+1)\kappa_j=\log P_\Gamma(n).                  \tag{10}
$$
前式因两次替换各插入完全相同的转移一步，故值甚至与所取两缝的位置无关。后式由有限截面唯一 Perron 态及其到其它态的正隙望远镜得到。$L$ 的对数去掉常量后是一组沿横面指数局域的有界密度之和。确实置 $h_x=c(u_x+v_x)$，二维自由层的场压力差可以写为 $\sum_x h_x\int_0^1\langle z_x\rangle_{\lambda h}\,d\lambda$。一项对于格距 $r$ 外输入的改动至多 $C e^{-\gamma r}$，由任意实场两点的零场上盖及二维指数聚类；亦可直接用 $4\tanh c<1$ 的单站收缩。该局域性说的是对数的每一项。整个 $L$ 仍是一个有限剂量指数观测。[三维临界耦合的严格上盖](https://arxiv.org/abs/2611.31872) · [任意场的两点比较](https://arxiv.org/abs/2107.09243)

同一个 $\kappa_j$ 还可在纯最近邻作用上积分，只读两道新层的局部键积。令 $K>c$ 满足 $\tanh^2K=\tanh c$。在两道缝各将原竖键换成经新站串联的两枚 $K$ 键；初始新增层内横键为零，积去新站恢复原 $j$ 周系统及逐站固定因子。给两道层独立强度 $v,w\in[0,1]$，每道按自己的参数把横键从零线性增至 $c$、两枚竖键从 $K$ 线性降至 $c$。在一道新层读
$$
  X=c\sum_{x\sim y}z_xz_y-(K-c)\sum_x z_x(u_x+v_x).
$$
四角配分依次给齐次 $j,j+1,j+1,j+2$ 周；串联常数及 Perron 因子在混合差内完全消去。因为两道读数的键集不交，
$$
             \kappa_j=\int_0^1\int_0^1
                   \operatorname{Cov}_{j+2;v,w}(X_1,X_2)\,dv\,dw .
                                                                         \tag{11}
$$
中间图为真正三维最近邻铁磁格，变的是每道新层的三批原键，法向、切向两种变化在同一试验中取相反符号。$\kappa_j$ 自身非负由热迹的对数凸性保证；(11) 保留内部热协方差的符号。

在正对数幂分支取 $N=\lceil n\sqrt{B_n[1+\log(2+J_n)]}\rceil$，$J_n=u_n^2/n^3$。(10) 在 $j<N$ 截断的尾至多 $a_N+(N-n)(a_N-a_{N+1})\le C a_{\lfloor N/2\rfloor}$；后一式用 $a_j$ 递减凸。已证有限热迹上盖及 $B_{N}\asymp B_n,\ \ell(N)\asymp\ell(n)$ 使此尾至多 $C|\Gamma|/n^2$。所以高斯切向迫使每个充分大的固定 $M$ 满足
$$
 \liminf_R\max_{n\le j<N}\frac{j^4}{|\Gamma|}\,
       \log\frac{E_{B_j,c}L_1 L_2}{E_{B_j,c}L_1\,E_{B_j,c}L_2}
                      \ge c_{t_0}'\log M.                             \tag{12}
$$
这里用 $\sum_{j\ge n}(j-n+1)j^{-4}\le C n^{-2}$，不会因允许选择周长而多损失一份对数。相反，在这些固定截面与所需周长内，若 (10) 的对数相关或 (11) 的有号积分一致至多 $C|\Gamma|/j^4$，便得宏观面积上盖。该速率仍待原格给出。(8) 是固定周长的齐次近临界源试验，(12) 是确切临界、可调周长的两道单层测量。[各截面适用的正对数幂热迹上盖 (9)](periodic-film-magnetic-count.md#正对数幂下每宏观面积的热宽)

## 在一张切片的各方片独立取对称部分

设 $T=e^{-H_\Gamma}$ 已按 Perron 值归一，$\Omega>0$ 为单位真空。在 $\Gamma$ 内取互不相交的格方片，在每片独立允许 $D_4$ 的八个横向方形对称和一次全片自旋翻号。未入片的格点保持原位。记由它们在**同一张实际切片**的自旋格局上产生的有限置换群为 $G$，$\Pi=|G|^{-1}\sum_{g\in G}U_g$ 是到共同不变函数的正交投影。若有 $b$ 枚方片，则 $\log|G|\le b\log16$。对每个整数 $j\ge1$，有
$$
 \begin{gathered}
  |G|^{-1}P_\Gamma(j)\le Z_\Pi(j):=\operatorname{Tr}(\Pi T^j)\le P_\Gamma(j),
  \qquad |G|^{-1}\le w_0:=\langle\Omega,\Pi\Omega\rangle\le1,\\
  a_j^\Pi=\log[Z_\Pi(j)/w_0],\qquad \kappa_j^\Pi=a_j^\Pi-2a_{j+1}^\Pi+a_{j+2}^\Pi\ge0,\\
  \left|\sum_{j\ge n}(j-n+1)(\kappa_j-\kappa_j^\Pi)\right|
               =|a_n-a_n^\Pi|\le \log|G| .                             \tag{13}
 \end{gathered}
$$
确实，$\operatorname{Tr}(T^jU_g)=\sum_\sigma T^j(\sigma,g\sigma)>0$；单是恒等置换就给第一项下盖。用 $\Omega$ 的正坐标作同一比较即给 $w_0$ 下盖。$Z_\Pi(j)$ 的各谱权都是 $\langle\psi,\Pi\psi\rangle\ge0$，因而 $a_j^\Pi$ 递减凸，趋于零。两条有限截面谱各自望远镜即得 (13)。若只取整张正方形任何一个**全局**对称群，它与转移对易，$Z_\Pi$ 是实际不变子空间上的迹；对独立方片，所用的是压缩 $\Pi T^j\Pi$，原相邻方片之间的耦合仍在。

相同的面积费用也可只在一个倍径窗内支付。令 $\phi\in C_c^2((1,2))$ 固定，令 $Q$ 为正整数。保持 $\Gamma,\Pi$ 固定，对 $a_j-a_j^\Pi$ 作两次离散分部求和，
$$
  \left|\sum_j Q\phi(j/Q)\,(\kappa_j-\kappa_j^\Pi)\right|
                       \le C_\phi\log|G| .                             \tag{14}
$$
因为权函数的二阶差绝对和至多 $C_\phi$，而 $a_j-a_j^\Pi$ 总在长度 $\log|G|$ 的同一区间内。取三角权时相应差恰为 $(a_Q-a_Q^\Pi)-2(a_{2Q}-a_{2Q}^\Pi)+(a_{3Q}-a_{3Q}^\Pi)$，其绝对值至多 $2\log|G|$。这两式控制投影前后曲率差的有号累计值。

$Z_\Pi$ 及其曲率有原格读法。在一条指定时间缝插入格局置换 $g$，以均匀先验对 $g$ 和自旋一起按其正 Boltzmann 权归一。等价地，可在普通齐次膜上用缝的转移权比 $T(u,gv)/T(u,v)$ 并对 $g$ 平均。每个 $g$ 实际出现的频率正比于它的配分。远离这条缝的两次真实添层仍按 (10) 读取，所得对数比恰为 $\kappa_j^\Pi$，因为每次插入把一个 $T$ 换成 $T^2$。

对一般双侧正则包络 $q(r)\asymp r^{-3/2}\ell(r)$，可取 $\Lambda_n=2+\max_{1\le r\le n^4}r^{3/2}q(r)$、$N=\lceil n\Lambda_n^2\sqrt{\log(2+n)}\rceil=n^{1+o(1)}$。端点圆柱上盖直接给 $a_{\lfloor N/2\rfloor}\le C|\Gamma|/n^2$，因为所需包络半径不超过 $n^4$。在 (13) 选定一次投影后，$j\ge N$ 的投影曲率加权尾至多 $C a^\Pi_{\lfloor N/2\rfloor}\le C[|\Gamma|/n^2+\log|G|]$。因此令 $F(M)=\sqrt{\log M}$，在已有较强下盖的纯 Riesz 分支可令 $F(M)=\log M$。若原切向高斯，$n\sim t_0R$、$\Gamma=Q_{\lfloor MR\rfloor}^{(2)}$，且 $\log|G|=o_M(M^2F(M))$ 一致于所选大 $R$，则
$$
       \liminf_R\max_{n\le j<N}\frac{j^4}{|\Gamma|}\kappa_j^\Pi
                              \ge c_{t_0} F(M)                         \tag{15}
$$
对每个充分大的固定 $M$ 成立。这里先送 $R$，再放大 $M$；投影可随 $R,M$ 改变，在整段 $j$ 上使用同一个。边长约 $R$ 的方片只需 $O(M^2)$ 枚，投影损失就是宏观面积阶。也可在中央以边长约 $R/(\log M)^\gamma$ 的方片铺盖，$0\le\gamma<1/4$ 时正则分支的超面积下盖仍保留。若对 $b=O(M^2)$ 的上述投影在所需窗内有 $\kappa_j^\Pi\le C|\Gamma|/j^4$，(13) 及尾估计即给原膜面积上盖。这里剔除的是横向方块上的非不变切片函数；时间轴与空间轴的互换另由下面的局部键观测检验。[一般正则磁谱的有限截面热迹 (2)](separated-magnetic-mass-count.md) · [原有限截面的端点迹上盖 (1)](../../critical-3d-ising-lorentzian/work/endpoint-cylinder-pressure.md)

## 用弱竖缝隔出局部无迹的添层响应

仍令 $c=\beta_c$。选取三种可放在同一个缝位的对称转移核。$A$ 保留原竖键 $c$，$B$ 只把这些竖键改成 $c_\sharp=\operatorname{atanh}(\tanh^2(2c))$，$C$ 插入一张全部邻键为 $c$ 的真实层。三者都按同一方式计邻近两端原横键的半权。$0<c_\sharp<c$，因为 $x=\tanh c<1/4$ 给 $\tanh^2(2c)=4x^2/(1+x^2)^2<x$。在 $j$ 周底膜上选相隔约半周的两个缝位，分别使用 $X,Y\in\{A,B,C\}$，记所得配分为 $Z_{XY}$，
$$
 \kappa_{XY}=\log\frac{Z_{XX}Z_{YY}}{Z_{XY}^2},\qquad
 f(u)=1-e^{-u/2}.
$$
特别 $\kappa_{AC}=\kappa_j$。以下两项都是同一自由横截面上的真实响应：
$$
 \begin{aligned}
 \kappa_{AB}
     &=\int_{c_\sharp}^c\int_{c_\sharp}^c
             \operatorname{Cov}_{s,t}(N_1,N_2)\,ds\,dt,\\
 \kappa_{BC}
     &=c^2\int_0^1\int_0^1
             \operatorname{Cov}_{v,w}(Q_1,Q_2)\,dv\,dw .             \tag{16}
 \end{aligned}
$$
首行的 $N_i$ 是第 $i$ 道**原竖缝**上的自旋键积总和。次行先将每枚 $c_\sharp$ 键拆为两枚串联的 $2c$ 键。新增层内横键为零时，积去新自旋精确恢复 $B$ 及逐站固定因子。每道新层独立令横键为 $vc$、两侧竖键为 $(2-v)c$；到 $v=1$ 即为 $C$。对一枚新层站 $z$ 写 $b_a(z)=\tfrac12\sum_{\pm:z\pm e_a\in V}\sigma_z\sigma_{z\pm e_a}$，第 3 轴为目前的法向。其真实得分为 $cQ_i$，其中
$$
 Q_i=\sum_{z\text{ 在第 }i\text{ 张新层}}
        [b_1(z)+b_2(z)-2b_3(z)] .
$$
每层横键在这个和中恰数一次，每站两枚法向键各数一次且取负号。换取三种轴向时，对应三个局部式 $\sum_a b_a(z)-3b_d(z)$ 的和逐站恒为零，在自由棱边也按实际邻键计。抵消的是局部键算符在三个轴向上的标量系数，沿途几何和 Gibbs 态可各向异性。两道得分的支撑不交，故两次真实配分导数给 (16)，串联常数在四角差中消去。

三种测量之间有一个无需估混合协方差的有限图不等式：
$$
  \big|\sqrt{f(\kappa_{AB})}-\sqrt{f(\kappa_{BC})}\big|
   \ \le\ \sqrt{f(\kappa_j)}
   \ \le\ \sqrt{f(\kappa_{AB})}+\sqrt{f(\kappa_{BC})}.               \tag{17}
$$
设两缝间未变的转移步数为 $h,k$，和为 $j-2$；可让两数至多差一。每个缝核 $K_X$ 实对称，把 $T^{h/2}K_XT^{k/2}$ 按 Hilbert–Schmidt 范数归一为 $v_X$。由迹的循环性及实对称性，$\langle v_X,v_Y\rangle=Z_{XY}/\sqrt{Z_{XX}Z_{YY}}>0$。故 $\kappa_{XY}\ge0$、$\|v_X-v_Y\|^2=2f(\kappa_{XY})$。(17) 是三向量的正反三角不等式；$h,k$ 若为奇数，其算子平方根只在这个有限矩阵证明中使用。

在 (15) 的时窗，固定 $M$ 后一致有 $0\le\kappa_j\le a_j-a_{j+1}\le C a_{\lfloor j/2\rfloor}/j=o_M(1)$，由原迹的凸性和端点上盖可见。故 $f(\kappa_j)\ge\kappa_j/3$ 对该窗所有充分大 $R$ 成立。结合 (17) 得到明确的两报告上盖
$$
  \kappa_j\le6\,[f(\kappa_{AB})+f(\kappa_{BC})]
         \le 6\,\big[\min(1,\kappa_{AB}/2)+\min(1,\kappa_{BC}/2)\big]. \tag{18}
$$
若 (16) 的弱缝和无迹剪切两项在同一时窗都由 $C|\Gamma|/j^4$ 上盖，则 (10)、(18) 与端点尾界给原膜宏观面积上盖。反之，在高斯反设下，取 (15) 的恒等投影，则每个充分大固定 $M$ 在同一原尺度列有
$$
 \liminf_R\max_{n\le j<N}\frac{j^4}{|\Gamma|}
           \max\{f(\kappa_{AB}),f(\kappa_{BC})\}
      \ \ge\ (c_{t_0}/12)F(M).
$$
这让任一个已获面积上盖的通道把必要超额全部交给另一个。现有结论尚未分别给出这两道实测的面积速率。
