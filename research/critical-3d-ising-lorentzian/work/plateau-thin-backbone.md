# 小四点下，穿过易感率平台的真实骨架在多数分层首抵点很薄

在精确临界零场三维最近邻 Ising 无限自由态中，写 $G(z)=\langle\sigma_0\sigma_z\rangle$、$\chi_r=\sum_{z\in Q_r}G(z)$、$Q_r=[-r,r]^3\cap\mathbb Z^3$。$\mathcal B(r)$ 是固定非负宽体磁源的方差归一负四阶，所选形状在足够大的中心立方体上有正下界。假设有 $\delta>0$ 使全尺度 $\mathcal B(r)\le r^{-\delta}$。若对某条 $n\to\infty$ 和固定 $0<a<b$ 有
$$
             \log[\chi_{\lfloor2^{bn}\rfloor}/
                         \chi_{\lceil2^{an}\rceil}]=o(n),
                                                                    \tag{1}
$$
则存在 $\tau>0$ 和一列 $r=2^j$、$c_a n\le j\le (a+b)n/2$，满足下一项结论。$s$ 可以取 $\lfloor2^{bn}/4\rfloor$，也可取 $s/r=2^{\eta n+O(1)}$，其中 $0<\eta<(b-a)/4$ 可任意预定。按实际磁二点 $G(0,d)$ 在 $E=Q_S\setminus Q_{8s}$ 抽远端，$S$ 为 $\chi_S\ge2\chi_{8s}$ 的首个二幂。抽一份 $0d$ 原有源电流和一份独立真空，$K$ 是其完整源分量。沿原有源电流的单色骨架，在 $s$ 至 $2s$ 每隔 $C r\log(2+r)$ 层取一个首次抵达点 $x_i$，共 $m\asymp s/[r\log(2+r)]$ 个。以至少 $1-2^{-cn}$ 的概率，有
$$
 \#\{i: |K\cap(x_i+Q_r)|\ge 2^{-\tau n}\chi_r\}
                                      \ \le\ 2^{-cn}m .             \tag{2}
$$
这里 $c>0$ 可依 $\eta$，而 $\tau$ 在 $\eta$ 选择以前即可固定。同一个高概率事件适用于该记录中每一条至远端的路，包括观察完记录后选择的路。根盒内数的是整份真实分量的点，允许其中的点经盒外相连。此定理将[平台的磁桥负矩](plateau-root-volume.md)局部化至原单色路上多数分层过点。概率取在原始跨环试验上，没有按逆体积偏置。

## 对局部源取平方和的时钟估计

在边长 $O(r)$ 的固定几何窗内放支持有限的非负站点率 $V\le t/\chi_r$，$t\ge1$，清除原双真空中被钟击中的完整分量，时间从零走到一。允许从任意已删图 $D$ 开始，在删点零延拓协方差。写 $k_r=\chi_r/r^3$。取局部实源 $f$，$r^{3/2}\|f\|_2\le M$，远端可是一枚任意非负源 $d$，只需局部窗上 $\sup (Gd)\le H$。设一枚略大的宽盒在本尺度的四点缺口由 $\mathcal B(Cr)$ 支付。对 $1\le l\le r$ 置
$$
 \varepsilon_r(l)=
    \left[\frac{\chi_l}{\chi_r}
                  +\left(\frac r l\right)^3\sqrt{\mathcal B(Cr)}\right]^{1/2}.
                                                                    \tag{3}
$$
以下各式中 $C$ 可以依固定几何重新选取；若跨到最近二幂，固定倍率的方差只付共同常数。对于 $F(f)=E_D g_1(f,d)/H$、$F^0(f)=g_D(f,d)/H$ 有
$$
        |F(f)+F(Vg_D f)-F^0(f)|
                           \le C M (1+t)^C\varepsilon_r(l).         \tag{4}
$$
这里 $g_1$ 是 $D$ 中击钟后真实剩余图的核。此式允许 $r^3q(r)/\chi_r$ 很小，允许两个格点在所用尺度的近对角上留下显著平方质量。[原格矩阵漂移与预解代数 (2)–(4)](annular-screening-binder.md#有一枚任意远磁端时的局部预解)

说明 (4) 的两个范数预算。对任一确定实局部源 $w$，$r^{3/2}\|w\|_2\le M'$。原格跳鞅的平方预算由
$$
   C\sum_{y,z}V_yV_z G(y,z) W(|w|,|w|,y,z),\qquad W=-\kappa_4 ,
$$
上盖；这里可在未删全格评价所有右边的正量。对 $|y-z|\le l$，真四点换配对给 $W(|w|,|w|,y,z)\le2(G|w|)(y)(G|w|)(z)$。局部 Young 行和界给 $\|G|w|\|_{2,\mathrm{窗}}\le C\chi_r\|w\|_2$，再用截到 $l$ 的磁核之行和 $\chi_l$，这部分至多为 $C(tM')^2 k_r\chi_l/\chi_r$。

在远部分，MMS 给 $G(y,z)\le C\chi_r/l^3$。在 $w$ 的支撑窗上置 $B(i,j)=\sum_{y,z\in\mathrm{钟窗}} W(i,j,y,z)$。交叉配对使 $\sup_{i,j} B(i,j)\le C\chi_r^2$；由宽体输入，$\sum_{i,j}B(i,j)\le C r^6\chi_r^2\mathcal B(Cr)$。故 $\|B\|_{\rm HS}\le C r^3\chi_r^2\sqrt{\mathcal B(Cr)}$。$\langle |w|,B|w|\rangle\le\|B\|_{\rm HS}\|w\|_2^2$ 即付清远部。合起来跳鞅的平方预算至多 $C(tM')^2 k_r\varepsilon_r(l)^2$。只用一次行和和所有距离的原格四点。

按原预解代数写 $J=\sqrt V g_D\sqrt V$、$y=\sqrt Vg_D f$、$u=(I+J)^{-1}y$。Young 及谱收缩给 $\|u\|_2\le\|y\|_2\le CM\sqrt{t k_r}$，故 $r^{3/2}\|\sqrt V u\|_2\le C tM$。在清除过程上用上段平方预算处理源 $f-(1-v)\sqrt V u$，$0\le v\le1$。以 $\sqrt Vg_v f-[I+(1-v)\sqrt Vg_v\sqrt V]u$ 为误差向量，耗散漂移为非正，于是其全过程均方根至多 $C M (1+t)^C\sqrt{k_r}\varepsilon_r(l)$。远端向量 $\|\sqrt V g_v d\|_2\le C H\sqrt{t/k_r}$，配对并积到时刻一，误差为 $CM(1+t)^C H\varepsilon_r(l)$。最后对 $f$ 及 $Vg_D f$ 分别使用上述两式。后者的 $\ell^2$ 范数由 $C tM/r^{3/2}$ 支付，两份确定预解系数相加为 $y$，正好给 (4)。有限自由图先在固定 $r,t$ 操作；所有预算由原全格二点与四点上盖，再耗尽自由边界。

## 只在允许的强度读出有限端

令 $A=Q_{4s}\setminus Q_{\lfloor s/2\rfloor}$、$D(s)=\sum_A G$，记 $K_{xy}$ 为原 $xy+\varnothing$ 的完整源分量。对任意 $0\le t\le T$，若 $(1+T)^C\varepsilon_r(l)\le1$，有
$$
 \sum_{4s\le|w|\le2S}G(w)\,
 E_{0w,0}\exp\!\left[-\,t\frac{|K_{0w}\cap Q_r|}{\chi_r}\right]
                           \le \frac{C\chi_S}{1+t}.                 \tag{5}
$$
这是[正谱桥对照 (5b)](plateau-root-volume.md#普通体源的一项磁桥响应与正谱-markov-桥)的原格预算强度版本。证明直接利用实际余图均值的非负性。

将每对 $(0,w)$ 和其根盒共同平移一个 $Q_{\lfloor r/8\rfloor}$ 内的均匀位移 $x$。每枚 $x+Q_r$ 都含固定钟区 $Q_{\lfloor r/2\rfloor}$。将钟区缩小，并将非负远端计数源扩大至 $d=\mathbf1_{Q_{3S}}$，所得上盖是 $E g_1(f_{\rm in},d)$，其中 $f_{\rm in}$ 是 $Q_{\lfloor r/8\rfloor}$ 均匀概率，$V=(t/\chi_r)\mathbf1_{Q_{\lfloor r/2\rfloor}}$。精确的源分量清除恒等式允许钟区固定后直接评价这个磁腿。$Gd\le C\chi_S$ 于钟窗；$d$ 的支撑可与钟区相交，(4) 的证明对它只用了磁势上盖。取 $f$ 为 $Q_{\lfloor r/2\rfloor}$ 均匀概率，在 $Q_{\lfloor r/8\rfloor}$ 每点有 $Gf\ge c\chi_r/r^3$，由内部小盒和固定倍率易感率比较得到。故 $VGf\ge ct f_{\rm in}$。从原图 $D=H$ 起步，在 (4) 保留非负的 $F(VGf)$，即可得 (5) 的 $t\ge1$ 部分。小强度由原端点总权上盖。[原分量的清除恒等式](current-occupation-limit.md)

## 从截断负矩回到实际分层首抵

在 (2) 的原试验上记 $n_r(z)=|K\cap(z+Q_r)|$、$D_0=\chi_r/T$，取
$$
                   X=\sum_{z\in K\cap A}\frac1{\max(n_r(z),D_0)} .
$$
按 (5) 的小误差条件，有
$$
                    EX\le C\frac{D(s)}{\chi_r}\log(2+T).           \tag{6}
$$
首先 $1/\max(n,D_0)\le C\chi_r^{-1}\int_0^T\exp(-t n/\chi_r)\,dt$。固定 $z$ 的实际一访后，将两枚共享 $z$ 的 $z0,zd$ 有源颜色改为 $zd+\varnothing$，对避开任何独立钟集的概率只会上升。这是[同根换源与加源命中比较 (4)](plateau-root-volume.md#在真实访问点改变根)在有限强度的形式。去掉原试验归一 $Z_0=\sum_{d\in E}G(d)\ge\chi_S/2$，所余位置权为 $G(0,z)G(z,d)$。换元 $w=d-z$ 后，对固定 $w$ 所有 $z\in A$ 的首腿权至多 $D(s)$。因而 (5) 对 $t$ 的积分给 (6)。

沿任一路按题首的间隔取 $x_i$。以 $L=\lceil C_0\log(2+r)\rceil$ 写 $n_{kr}(x_i)$；选 $1\le k<L$ 使 $n_{(k+1)r}(x_i)\le2 n_{kr}(x_i)$。其存在仅因 $2^{L-1}>(2Lr+1)^3$。若 $n_r(x_i)\ge D_0$，内盒中每个 $z\in K$ 均有 $\max(n_r(z),D_0)\le2n_{kr}(x_i)$。这枚盒对 $X$ 至少贡献 $1/2$，不同 $x_i$ 的 $Lr$ 盒互不相交且全处于 $A$。因此逐整图、对每种选路，
$$
                         \#\{i:n_r(x_i)\ge D_0\}\le 2X .           \tag{7}
$$
尤其，普通随机根的快出球概率可以很小，原始跨环腿上分层过点的陈述仍有 (7)。

## 平台入口前的尺度选择

令 $U_i=\log_2\chi_{2^i}$。原上下界给 $i-O(1)\le U_i\le2i+O(1)$，固定倍率增量有一致上界。固定 $0<\gamma<1$，在 $0\le i\le\lfloor bn\rfloor$ 中取 $U_i-\gamma i$ 的极大点 $j$。其值至少是 $(1-\gamma)an-O(1)$，故 $j\ge c_a n$，其中 $c_a$ 也可依 $\gamma$。对 $i\ge(a+b)n/2$，平台使 $U_i-\gamma i$ 比在 $\lfloor an\rfloor$ 的值少至少 $\gamma(b-a)n/2-o(n)$。因此 $j\le(a+b)n/2$。在 $r=2^j$ 的两侧同一极大性给
$$
 \frac{\chi_{2^i}}{\chi_r}\le2^{\gamma(i-j)}
                   \qquad (0\le i\le\lfloor bn\rfloor).             \tag{8}
$$
取 $h=\lfloor\varkappa n\rfloor$、$l=2^{j-h}$，令 $0<\varkappa\ll\min(c_a,\delta c_a)$。于是 $\chi_l/\chi_r\le2^{-\gamma h}$，(3) 第二项至多为 $C2^{3h-\delta j/2}$。可以先固定 $\tau>0$ 足够小，使 $T=2^{\tau n}$ 有 $(1+T)^C\varepsilon_r(l)\le1$。

写 $M_0=s/r$。由 (8) 与固定倍率比较，题首两种选择均有 $D(s)/\chi_r\le C M_0^\gamma$。而 $m\ge cM_0/\log r$，$M_0$ 按 $n$ 的指数增长。代入 (6)、(7)，因 $\gamma<1$，Markov 不等式给共同好事件 (2)。第二种取法中，可在固定 $\tau$ 后再取 $\eta$，使 $T$ 大于 $M_0$ 的任意预先指定次幂。

在后一取法，整枚环中还能把质量定位到少量格盒。给定 $0<\zeta<(1-\gamma)/3$，取 $\eta$ 足够小，使 $T\ge M_0^5$。将 $\{s\le|z|\le2s\}$ 分为边长至多 $r/4$、体积与 $r^3$ 可比的小盒（边缘用完整盒覆盖）。只保留在本环与 $K$ 相交且含有 $n_r(x)\ge\chi_r/T$ 的格点 $x\in K$ 的盒。从这些点贪心取相距 $3Lr$ 以上的极大族，$L=\lceil C_0\log(2+r)\rceil$。上述倍增论证使每个入选点给 $X$ 至少贡献一半，故保留盒均位于至多 $2X$ 枚半径 $4Lr$ 的盒内。由 (6)、(8)，以 $1-O(M_0^{-\zeta})$ 的概率至多需要 $M_0^{\gamma+2\zeta}$ 枚这样的盒。其余小盒各硬性满足 $|K\cap B|\le \chi_r/T$，因为可在该盒选任一 $K$ 中格点，整盒都包含在其 $r$ 邻域内。合计质量至多 $C M_0^3\chi_r/T\le C M_0^{-2}\chi_r$。边缘的盒和倍增邻域均留在 $A$ 内。由此在同一真实分量中，少于 $M_0^{\gamma+2\zeta}$ 处的盒族容纳了几乎全部磁质量，而每条越环路的径向跨度是 $M_0r$。

以上空间结论也允许先固定任意充分大的倍率 $M_0$，再令格尺度增长。此时取 $T=M_0^5$，改用 $L=\lceil C\log(2+M_0)\rceil$。确实，由原端点试验的一访，$E|K\cap A|\le C D(s)\le C M_0^\gamma\chi_r$。除去 $O(M_0^{-\zeta})$ 的概率，整个环内至多有 $M_0^{\gamma+\zeta}\chi_r$ 个点。由一个 $n_r(x)\ge\chi_r/T$ 的格点起，在 $k\le L$ 内必有相同的倍增停止，因为 $2^{L-1}/T>M_0^{\gamma+\zeta}$ 且 $Lr<s/4$。这一取法只需原格预算能用至 $T=M_0^5$。故也统一于随 $n$ 任意缓慢增长的 $M_0$，具有的 $m\asymp M_0/\log(2+M_0)$ 枚径向过点中，例外比例至多为 $C M_0^{\gamma+2\zeta-1}\log(2+M_0)$。

## 平台入口的单根 IIC 占据极限

若 $p_*>1$，对 (8) 的根尺度可先在格上把第二磁端真正送至无穷。取其中一条二点聚点，空间协方差测度按 $\chi_r$ 归一后记作 $C$，其 $Q_1$ 质量为一。小球质量由 (8) 上盖于 $C_1 l^\gamma$，$0<l<1$，故没有接触原子。任意固定 $M\ge1$ 的 $Q_M$ 质量又至多 $C_1 M^\gamma$。写 $C=1/P(-\Delta)$，$P$ 是对应的完全 Bernstein 函数。令 $Y$ 从原点出发，空间特征指数为 $P(|k|^2)-P(0)$，另以常数率 $P(0)$ 杀灭，寿命为 $\xi$。在同一条子列，实际的 $0\infty+\varnothing$ 根分量满足
$$
       \frac1{\chi_r}\sum_{z\in K_{0\infty}}\delta_{z/r}
           \ \Longrightarrow\ \int_0^\xi \delta_{Y_v}\,dv           \tag{9}
$$
于局部有限正测度上。[所有原协方差切点的 Stieltjes 表示](positive-shell-jump.md#原两点的径向表示) · [有限两端的 Green 桥与原格测度紧性](current-occupation-limit.md)

确实，给定固定非负紧光滑势 $W$，在 (4) 从全格起步，取 $V(z)=W(z/r)/\chi_r$，$d$ 为有限单端。对每个先固定的 $r$ 令 $|d|\to\infty$，有限窗的全部远端二点除以 $G(0,d)$ 趋一，故可用这个磁腿作远端规范，误差只差一致常数。以 $F_r^W(x)$ 表从 $x$ 出发的有源 IIC 加真空避开这批钟的概率。它在紧集上具有统一的宏观平移连续模，因为移动起根可改为反向平移势，指数的期望差至多是势的最大差乘 $C\chi_{Cr}/\chi_r$，由原完整分量的一访给出。结合 (3)、(8) 取弱形式的 (4) 极限，就有
$$
             F^W + C*(W F^W)=1 .
$$
在紧支撑上可将 $|x-y|<l$ 的卷积先以 $Cl^\gamma$ 截断；其外用穿孔二点收敛，故所有进入配对的 $C$ 卷积都合法。这一积分式有唯一的有界解，若两个解之差为 $d_0$，在 $W$ 的紧窗有 $(I+\sqrt W C\sqrt W)\sqrt W d_0=0$，正性给零，再代回即可。按 Feynman–Kac 解正是 $E_x\exp[-\int_0^\xi W(Y_v)\,dv]$，即便 $P(0)>0$ 仍容许有限寿命。近根连续性可把弱式的解取至给定原点，局部期望一访界给紧性，得到整份占据律 (9)。这里的先后次序与两枚有限宏观磁源取完格距极限后再让其中一端走远不同。

当前 (2) 允许典型长腿依赖很细的连接段贯穿这些大盒，并将质量集中在少量其它位置。定理给每个保留过点的质量上界。把这样的密集快出球同真实有源电流的局部下界接合，仍是排除平台所需的步骤。

## 逆矩强度的上端

平台内选择接近外端的根半径，仍须支付 $t_{\max}\asymp(\chi_r/r)\log s$ 才能仅凭最近邻路径的 $N_r\ge r+1$ 去掉负矩积分的尾。原点态定理给每个 $1<p'<p_*$ 以 $\chi_r\ge c_{p'}r^{p'}$，故对 $r=2^{j}$、$j\ge c_a n$，上端至少是 $2^{c_a(p'-1)n}$。当给定的 Binder 幂 $\delta$ 可以任意小时，缩短平台里使用的 $s/r$ 无法保持这个上端位于 $2^{O(\delta)n}$ 内。[临界及锐长度内的点态下界，式 (6)](critical-field-alternative.md)

在标量层面，截断积分甚至可在所有平台内半径同时漏掉几乎整个负矩。取 $R\le r\le s=\lfloor R^{21/20}\rfloor$、$A=R^{8/5}$，以概率 $s/A$ 取 $N_r=r$，否则令 $N_r=r+A$，全体半径共用同一选择，取整可忽略。于是 $N_r$ 随 $r$ 增、$EN_r\asymp A$，且 $E[(EN_r)/N_r]\ge c s/r$。但在 $0<t\le A/s$ 有
$$
 t\,E e^{-t N_r/(EN_r)}
       \le C\left[t e^{-ct}+t(s/A)e^{-ctr/A}\right]\le C .
$$
这仅检验标量负矩与强度选择；原临界电流还有同一分量的空间结构。式 (6)、(7) 正是利用这种结构，把预算之内读到的上界换成了多数真实过点的同时约束。
