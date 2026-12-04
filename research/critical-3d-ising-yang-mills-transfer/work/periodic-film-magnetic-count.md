# 周期薄膜中同一绕圈分量的降温与双面计数

令 $B=\Gamma\times C_n$，$\Gamma$ 为有限自由矩形，$n\ge8$ 为偶数。两份独立的原无源整数电流在 $B$ 的和记为 $N$。令 $\mathscr W$ 是 $N$ 在一条时间缝上的单位总数为奇的全部顶点分量，$U=\bigcup_{C\in\mathscr W} C$，$K=|\mathscr W|$。令 $\widetilde B=\Gamma\times C_{2n}$ 为真二重覆盖，$D_J=2\log Z_{B,J}-\log Z_{\widetilde B,J}=-\log\Pr^{00}_{B,J}(K=0)$，各点独立自旋数可除去。对时间齐次的原圆柱，用其自身 Perron 值归一的热迹满足 $\log P_\Gamma(n)\le D_J\le2\log P_\Gamma(n)$。下文用 $q(r)=G_c(0,re_1)$、$u_r=\sum_{Q_r}G_c$、$B_r=\sum_{Q_r}G_c^2$、$J_r=u_r^2/r^3$。[物理绕数与配分比 (1)、(3)](../../critical-3d-ising-lorentzian/work/film-pressure-bound.md)

## 只在真正携奇的分量上付温差

对底图任一组键作 $J'_e=J_e-\delta_e$，$0\le\delta_e$，改动的键满足 $0<b\le J'_e\le J_e\le b^{-1}$，覆盖两提升作同一改动。对奇分量顶点族的任意非负函数 $F$，有有限图比较
$$
 e^{D_{J'}} E_{J'} F(\mathscr W)
 \ \ge\ e^{D_J}E_J\!\left[F(\mathscr W)
             \exp\!\left(-C_b\sum_{e\subset U}\delta_e\right)\right].
 \tag{1}
$$
因而 $D_J-D_{J'}\le C_b\sum_e\delta_e\Pr_J(e\subset U)$。这里不需要温差效应有固定符号。也可在 (1) 的指数内只付奇分量中实际有正单位的键。

对每个奇分量均匀选一枚点，按所有顺序求和，每个 $k$ 点记录的几何权为 $(k!\prod_{i=1}^k|C_i|)^{-1}$。二覆盖的换源式把 $e^{D_J}$ 倍这份底图概率变成由原覆盖无源配分归一的源权，每个标点的两提升都取源。不同标点属于不同投影分量。覆盖方程迫使其余投影分量全部为偶。在覆盖上固定这些投影分量的顶点集、内部每枚提升键为零、正偶或奇，检查连通、各提升顶点奇偶和投影接缝奇偶后求和。内部每键的因子为 $1,\cosh J_e-1,\sinh J_e$ 之一，各正类的热冷比至多 $\exp(C_b\delta_e)$。两枚提升的费用并入常数。出 $U$ 的键全零，其余因子恰为 $Z_{\widetilde B-\pi^{-1}U,J}/Z_{\widetilde B,J}$。它在冷却时不减，在保留键上按 GKS 域单调逐键比较对数导数，在删键上只剩全图的非正导数。各固定图的比较求和即得 (1)。这里固定的是无色投影整分量，切换后无需辨认原来哪一色携奇。

若 $q(r)\asymp r^{-3/2}(\log(2+r))^\alpha$，$\alpha>0$，则 $u_n\asymp n^3q(n)$。同一论证也适用 $q(r)=r^{-p}\ell(r)$、$1<p<2$ 的正慢变 $\ell$。热端为 $\beta\le\beta_c$ 的齐次膜时，时间镜面与覆盖展开给
$$
 \Pr_\beta(x\in U)\le 2G_{B,\beta}(x,\vartheta x)
       \le C\sum_{j\in\mathbb Z}q(|2\lfloor n/4\rfloor+jn|)\le Cq(n).
 \tag{2}
$$
第一步把奇分量必碰的两张固定镜面作为同一个割集。最后一步只用 $p>1$ 的可和像。故全图同幅降温 $\delta$ 时，$D_\beta-D_{\beta-\delta}\le C (|\Gamma|/n^2)\delta u_n$。[整分量的镜面估计 (3)](../../critical-3d-ising-lorentzian/work/thin-winding-pressure.md)

在正对数幂分支可单列**原来已有的横向自由面**。对有一个端点 $x_e$ 位于该面的键，覆盖展开保持这一面自由，将其他横向边界增广至半空间，故 (2) 的磁像逐项可换成该面上切向的真实二点 $H$。面阻尼给 $H(k e_1)\le C q(k) d_{\lfloor k/4\rfloor}^{1/153}$，由面内 MMS 可处置取整。写 $\eta_n=\sup_{r\ge\lfloor n/10\rfloor}\min(1,d_r^{1/153})$，$d_r$ 用面阻尼所需的固定光滑宽窗。奇分量占据该键即含 $x_e$，所以
$$
 D_J-D_{J'}\le C q(n)\!
 \left[\sum_{e\notin E_\partial}\delta_e+
                       \eta_n\sum_{e\in E_\partial}\delta_e\right].
 \tag{3}
$$
其中 $J$ 为上述热端，$E_\partial$ 只收有真实自由面端点的键。在全高斯反设下 $\eta_n\to0$。对整批侧键的单键剂量 $\lambda_s/(n^2q(n))$，按 $O(n|\partial\Gamma|)$ 枚键合计至多 $C\lambda_s\eta_n|\partial\Gamma|/n$。面上可以支付渐增的自然剂量。这里用到 (1) 的下限 $b$，时间接缝没有自由面端点时仍用 (2)。[真实自由面阻尼 (1)](free-surface-damping.md)

令 $A_a=\{|C|<a u_n\text{ 对所有 }C\in\mathscr W\}$。冷端在排除大绕圈后剩下的压强满足
$$
 \log\frac{\Pr_{\beta-\delta}(A_a)}{\Pr_{\beta-\delta}(K=0)}
   \ge D_\beta-C\frac{|\Gamma|}{n^2}\left(\delta u_n+\frac1a\right).
 \tag{4}
$$
确实，用 (1) 的 $F={\bf1}_{A_a}$ 后，热端测试为逐分量乘 $z_C={\bf1}_{|C|<a u_n}\exp(-C\delta |C|)$。原奇分量族依分布是候选族 $\mathscr L$ 的独立公平稀释。故 $E\prod z_C=E\prod_{\mathscr L}(1+z_C)/2\ge\exp[-2(\log 2)E\sum_{\mathscr W}(1-z_C)]$；这是 $\log((1+z)/2)\ge-(1-z)\log2$ 和 Jensen。由 (2) 及 $1-z_C\le[(au_n)^{-1}+C\delta]|C|$ 得 (4)。[几何族的公平稀释](../../critical-3d-ising-lorentzian/work/thin-winding-pressure.md#所有可选几何分量的联合稀释)

具体设 $n\sim tR$，$\Gamma=Q^{(2)}_{\lfloor MR\rfloor}$，并有同一列的**有限自由截面热迹下界**
$$
        \liminf_R \log P_{\Gamma,\beta_c}(n)\ge c_t M^2\log M
                  \quad\text{对每个充分大的固定 }M .                 \tag{5}
$$
取 $a_M=(\log M)^{-1/2}$、$0\le\delta u_n\le c'_t\log M$，$c'_t$ 充分小。(4) 给冷端条件压强的下极限 $\gtrsim M^2\log M$，也给冷端实际归一热迹同阶对数下盖。冷端条件于 $A_{a_M}$ 后，候选族只按 $2^{-\#\text{大候选}}$ 倾斜，小候选仍独立公平稀释。用零次概率及二项下尾，便有至少 $c''_t M^2\log M$ 个实际小绕圈的条件概率下极限 $1-Ce^{-c'''_t M^2\log M}$。热端和冷端各用自身两份普通无源电流；无需耦合两份记录。固定 $M$ 后送 $R$，最后才可送 $M$。旧有限热迹定理给其所述 $1<p<3/2$ Riesz Gaussian 分支的 (5)；在端点单用双侧对数幂时，以下推论把 (5) 单列为假设。无限体积局部热映射的 $M^3$ 读数另有宿主。[有限磁热迹 (2)](../../critical-3d-ising-lorentzian/work/finite-magnetic-entropy.md) · [无限体积局部磁态](../../critical-3d-ising-lorentzian/work/local-lorentz-phase-space.md)

若另知所选端点切向本身为纯 $|x|^{-3/2}$ Riesz Gaussian，双侧对数幂也足够将旧有限磁热迹证明延至此端点，故可使用 (5)。具体地，时间层源所需的近对角包络 $G(z)\le C h_R(R/(1+|z|_\infty))^{3/2}$ 在固定紧窗内由双侧对数幂和 MMS 得到，$h_R=u_R/R^3$。切片平移的 $L^2$ 误差仍为 $O((\Delta t/R)^{1/4})$，所有固定阶切片矩由厚化及 GHS 传递。Riesz 质量平方的谱密度是 $c s^{-3/4}ds$，在旧制备的紧质量带内光滑而正；积分 $\int e^{-2E}d\nu/(2E)$ 在 $k=0$ 附近至多 $C(1+|k|^{-1/2})$，保零均值的空间截断仍可用。对固定 $M$ 先取 $R$ 极限，六面反射费用 $q(cMR)/q(R)$ 的上极限至多 $C M^{-3/2}$。旧 $N=\lfloor c_*\log M\rfloor$ 的 $d_M\asymp NM^2$ 枚试态于是有三个 Gram 差的平方 Hilbert–Schmidt 上界 $C d_M^2e^{CN}M^{-3}$；缩小 $c_*$ 后至多丢掉 $o(M^2)$ 维。相对于子圆柱自身的 Wick 极限用全格固定阶切片四点的正包络，压缩热迹仍至少给 $(1+c_t)^{c d_M}$。这些步骤只在固定 $M$ 时使用有限多个磁源；(9) 的尺度选择本身没有规定切向的质量谱。[端点切片的逐层误差 (1)](../../critical-3d-ising-lorentzian/work/sharp-time-trace.md) · [有限热迹的 Gram 比较及 Wick 乘积](../../critical-3d-ising-lorentzian/work/finite-magnetic-entropy.md)

## 两张时间面之间的真实分量数

固定相隔 $d\in[3,n-3]$ 的层 $A,B_1$，以 $L_{AB_1}$ 为双真空并图同时访问两层的不同顶点分量数（含偶绕数及零绕数）。在两层每站各开独立率一钟，各运行至 $s,t$，删除所有被标站所在的**完整**实际分量，余图记为 $D_{s,t}$，磁核在已删站补零。令 $I_1,I_2$ 为同时拿掉两层后的两条开弧，$i\in A,j\in B_1$ 的相邻内点用 $i_\nu,j_\nu$ 表示。令
$$
 H_{ij}=\beta^2\sum_{\nu=1,2}G_{I_\nu}(i_\nu,j_\nu).
$$
$H$ 只用真实自由条。对 $s,t\ge0$ 均有
$$
 E\sum_{\substack{C:\,C\cap A\ne\varnothing\\ C\cap B_1\ne\varnothing}}
       e^{-s|C\cap A|-t|C\cap B_1|}
 \ \le\ \sum_{i,j} H_{ij}\,E G_{D_{s,t}}(i,j).                   \tag{6}
$$
为证，对两个钟各自从 $s,t$ 积到无穷。给定清除历史，余图两色为独立无源。其两点同分量概率为 $G_D(x,y)^2$。对每枚兼碰两层的分量，若其两个足迹为 $k,l$，双积分的被积函数贡献 $kl e^{-ak-bl}$。因此左边等于 $\int_s^\infty\int_t^\infty E\sum_{x\in A,y\in B_1}G_{D_{a,b}}(x,y)^2\,db\,da$。

逐个余图 $D$，对 $G_D(x,y)$ 先从 $D-B_1$ 射出，再从该出口相邻内点所在的 $I_\nu\cap D$ 向 $A$ 射出。两次有限图 Simon–Lieb 和增域给
$$
       G_D(x,y)\le\sum_{i,j}G_D(x,i)H_{ij} G_D(j,y).
$$
乘上第二份 $G_D(x,y)$ 后可精确按两层剂量求积。写 $F_{ij}(a,b)=E G_{D_{a,b}}(i,j)$，单站 $x$ 的真空清除平均满足 $G_D(i,j)-E G_{D-C_x}(i,j)=G_D(i,x)G_D(x,j)$，由源交换或清整分量的单钟漂移。先对 $a$ 再对 $b$ 求导，所得混合导数为对 $x,y$ 求和的
$$
 E\left[G_D(i,x)G_D(x,j)
    -E_{C_y\mid D}\big[G_{D-C_y}(i,x)G_{D-C_y}(x,j)\big]\right]
 \ \ge\ E[G_D(i,x)G_D(x,y)G_D(y,j)] .
$$
最后一步在删图乘积的首因子使用 GKS，上式单站恒等式用于后因子。有限图各导数可由先在当前余图再追加独立钟得到。任一剂量无穷都删去 $i$ 或 $j$，双积分留下 $F_{ij}(s,t)$，证得 (6)。[真空清除的单钟漂移](../../critical-3d-ising-free-tangent/work/bulk-mask-increment.md)

取 $s=t=0$, $d=n/2$，由正磁腿的时间展开和横向 MMS 有 $G_B(i,j)\le Cq(n)$。记 $S_m^{\rm ff}$ 为横向无限、两端自由、端层相隔 $m-2$ 的开条上一枚端点对另一张整端面的真实二点行和。GKS 给
$$
  \log P_\Gamma(n)\le D_\beta\le 2(\log2) E K
       \le 2(\log2)E L_{AB_1}\le C |\Gamma|\,q(n) S_{n/2}^{\rm ff}.
 \tag{7}
$$
常数吸收两条弧和 $\beta^2$。因此 (5) 强迫沿该列 $n^2q(n)S_{n/2}^{\rm ff}\to\infty$；无热积分的面积上盖只需此量在相应子列有界。所测是开条对侧一整面的磁响应，且 (7) 上盖真正的全部兼碰分量数。

还可直接读出稀薄分量。认同两层横址后，$H$ 为半正定矩阵，这是每条全自由弧的对称正转移表示。清除的平均面内磁矩阵满足 $E G_{D_{s,t},AA}\preceq s^{-1}I$，另一端相同且用 $t^{-1}$。确实单面漂移为 $-E G_{D,AA}^2\preceq-(E G_{D,AA})^2$，从另一面的预清除态开始积分逆矩阵不等式即可，奇异时作极限。由整体协方差的块 Cauchy–Schwarz，(6) 右边至多 $\operatorname{Tr}H/\sqrt{st}$。取 $s=1/k,t=1/l$ 给双面足迹各不超过 $k,l$ 的真实分量数期望至多 $e^2\sqrt{kl}\operatorname{Tr}H$。对所有相隔 $[n/16,15n/16]$ 的有序层对平均：一个 $|C|\le nk$ 的奇分量在至少半数时间层有足迹 $\le2k$，所有层均有足迹，其中一固定比例的好层对还相距指定范围。于是
$$
 E\#\{C\in\mathscr W:|C|\le nk\}
     \le C |\Gamma| k\, \underset{n/16\le d\le15n/16}{\mathrm{avg}}\,
                   h_d^{\rm ff},
 \qquad
 E\#\{C\in\mathscr W: |C|>nk\}\le C |\Gamma|q(n)/k .             \tag{8}
$$
$h_d^{\rm ff}$ 指同横址自由端点磁腿，取整至弧长至少三。此处优化阈值的单点大小与旧自由条判据同阶；(6)–(8) 另给两侧各自足迹、分量几何及行和的计数。自由半空间的同面二点阻尼本身尚未给 (7) 所需的异面行和。[旧的自由条同横址迹界 (8)–(10)](../../critical-3d-ising-lorentzian/work/film-seam-purity.md#一个局部自由面对面必要条件)

同一式可在原格方环或两门的已探余图内使用。具体令 $V$ 为有限自由图，$A,B_1$ 为两道互不直接邻接的割口，$I=V\setminus(A\cup B_1)$，取
$$
 H_{ij}=\sum_{u,v\in I:\,u\sim i,\ v\sim j}J_{iu}G_I(u,v)J_{vj}.
$$
两次射出及清除混合导数逐图不变，给 (6)。只要环的奇路必过两道口，它的每一枚携奇整分量都在左边计一次。即便普通源试验先删了自己的完整带源分量，只要余图条件律为两份独立真空，就可条件套用，且最终 $H_{ij}$ 还可按 GKS 上盖为未删的开廊磁核。式 (1) 也可直接用在这张图的绕缝二覆盖。此时 $D_J$ 指该覆盖的配分差，几何割口无需具有时间转移结构。原有余图内单色双门绕圈的事件直接推出 $L_{AB_1}\ge1$，即使两色落在同一并分量而其绕数相消也成立。任意删域的双真空冷却供给也可用于这份兼碰分量。[两门源删除后的绕圈](../../critical-3d-ising-lorentzian/work/winding-after-source-deletion.md) · [任意删域的双真空供给 (1)–(2)](magnetic-annulus-guard.md)

## 正对数幂下每宏观面积的热宽

设 $q(r)\asymp r^{-3/2}m_r$，$m_r=(\log(2+r))^\alpha$、$\alpha>0$。此时 $B_r\asymp(\log(2+r))^{2\alpha+1}$、$J_r\asymp m_r^2$。令 $I(r)=\int_0^\infty q_{\beta(z)}(r)\,dz$，$\tanh\beta(z)=e^{-z}\tanh\beta_c$。对所有大 $n$，以及每个固定 $\epsilon>0$，有
$$
 \begin{aligned}
  n^3\sum_{j>0\ {\rm odd}}I(jn)&\le C B_n[1+\log(2+J_n)],\\
  \underset{n\in[R,R(\log R)^\epsilon]\ {\rm dyadic}}{\mathrm{avg}}\;
       n^3\sum_{j>0\ {\rm odd}}I(jn)&\le C_{\alpha,\epsilon} B_R .
 \end{aligned}                                                       \tag{9}
$$
两界乘上 $C|\Gamma|/n^2$ 均可用于相应尺度的原有限热迹，第二式可选同一窗内正比例的二幂 $n$、同时对所有自由截面使用。相比原上盖 $J_nB_n$，每个足够短的指定对数幂窗内可以省下整个 $J_n$。[原热迹的温度积分 (4)、(7)](../../critical-3d-ising-lorentzian/work/film-pressure-bound.md) · [旧端点上盖与锐长度](../../critical-3d-ising-lorentzian/work/endpoint-cylinder-pressure.md)

写 $v=\chi(\beta)$。固定的冷侧温区和大 $z$ 尾沿用原指数估计。近临界 $dz\asymp |d\beta|$，$d\beta/dv\le C(1+B_\beta)/v^2$。在 $v\le r^{15/8}$，$B_\beta\le CB_r$，内截断取 $r^{3/2}$，外侧以上盖 $Cq(r^{3/2})v$ 支付。真实冷侧锐长度 $L_\beta\le C(m_r v)^{2/3}$ 来自旧端点的亚临界逐点下盖。对见证盒作 Simon–Lieb 迭代，至少留出最后 $r/2$，用 MMS 的 $\sup_{|x|_\infty\ge r/2}G_\beta(x)\le Cv/r^3$ 支付这条余腿。令 $v_-(r)=r^{3/2}/m_r$、$v_+(r)=r^{3/2}m_r$，得到
$$
 r^3 q_\beta(r)\le C\min\left\{v_+(r),\,
             v\exp[-c(v_-(r)/v)^{2/3}]\right\}.
$$
因此 $v\le v_-(r)$ 的积是 $O(B_r)$，$v_-(r)\le v\le v_+(r)$ 的积是 $O(B_r\log(v_+(r)/v_-(r)))$，$v_+(r)\le v\le r^{15/8}$ 的积也是 $O(B_r)$。更高 $v$ 的温宽至多 $r^{-15/8+o(1)}$，乘 $v_+(r)$ 为 $o(1)$。对奇像作二幂分组，以 $I$ 单调性付 $2^{-2h}(2^hn)^3 I(2^hn)$，证明 (9) 首式。

取 $a,b$ 为窗的首末二幂。中段现在共同取 $v_-(a)\le v\le v_+(b)$。不同二幂 $r$ 在 $[a,b]$ 内满足 $\sum_r r^3q_\beta(r)\le C v$，因为每项可按 MMS 由一枚半径约 $r/8$ 的几何壳上磁质量支付，各壳重叠有界。对 $v\le v_-(a)$ 同样用真实冷侧指数上盖，对所有 $r$ 的指数和至多 $C\exp[-c'(v_-(a)/v)^{2/3}]$，因为 $m_b\asymp m_a$ 且 $r/a$ 二倍增长。对 $v\ge v_+(b)$ 用 $\sum_r v_+(r)\le C v_+(b)$。在整个共同近临界段先截到 $a^{15/8}$ 即可，剩余温宽乘 $v_+(b)$ 为 $o(1)$。全段热积之和至多 $CB_b[1+\log(b/a)+\log(m_a m_b)]$，除以窗中尺度数 $\asymp\log(b/a)$ 得 $O_{\alpha,\epsilon}(B_R)$。应用于位移后的窗 $[2^ha,2^hb]$，$h\le\log R$ 时 $B_{2^h b}\asymp B_R$ 且 $\log(m_{2^h a} m_{2^h b})=O(\log\log R)$。余像按首式与 $2^{-2h}$ 几何尾吸收，证得次式。

这个温度积分自身还有实测下界。取同一非负宽窗的半方差温度 $\beta_-(L)$ 和 $T_L=(1-\beta_-(L)/\beta_c)u_L$。固定充分大的 $K$，$L=Kr$。在半方差温度仍有 $\sum_{Q_{C L}}G_{\beta_-}\ge c u_L$，由宽窗方差的卷积和及有界权得到；而 $\sum_{Q_r}G_{\beta_-}\le u_r\le c u_L/2$，选 $K$ 时用 $u_r\asymp r^{3/2}m_r$。外侧每点按 MMS 至多 $Cq_{\beta_-}(r)$，故对该温度及更热者 $q_\beta(r)\ge c u_L/L^3$。以近临界的真实温宽相乘，
$$
                         r^3 I(r)\ge c_K T_{Kr}.                      \tag{10}
$$
正对数幂保证对数半径上的 $B_{\lfloor r^D\rfloor}/B_r$ 在 $D$ 取得足够大时一致大于某个 $e^{2\vartheta}$、$0<\vartheta<\log D$。既有真实半方差估计于是给某个 $\kappa>0$ 使每个大 $L$ 均有 $T_L\gtrsim(\log L)^\kappa$。所以旧方法右端的单张轴向正热积分已有发散费用，(9) 尚未消去 $B_r$。这一下界约束的是上盖所调用的磁积分。真实有限压力保留 (1)、(6) 中的整分量和自由端响应，仍可能有面积阶上盖。[真实温宽和好环的逐尺度下盖 (6a)](thermal-peak-return.md)
