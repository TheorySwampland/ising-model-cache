# 原磁腿的首次命中与重复命中

在严格泡图记录上，可以从临界原单色骨架选到一批标记，使独立蓝色磁腿对它们的命中数 $N$ 满足 $c\le EN\le C$。从一次真实命中处换源后，原来“至少一次”的概率准确等于 $EN$ 乘以新律下的 $E_\star(1/N)$。因此，只要同一列上有正比例的标记根只产生有界次返回，就能得到固定磁窗四点的正常数下界。下面也给出任意非负线性占据测试所能得到的最佳二矩下界，以及该下界在三维的几何差额。

## 两访的精确删簇式

先在有限连通自由图 $H$ 上工作，$G$ 为零场二点。取非零的非负磁源 $f$，置 $F=Gf$、$V=f^{\mathsf T}Gf$。按 $f(a)f(b)G(a,b)/V$ 抽端，取一份 $ab$ 源电流加一份独立同温真空，$K$ 为其带标记源分量。端点相同时仍保留该根。另在两份普通真空的并图中删去 $y$ 的整个分量，余图记为 $D_y$，$F_{D_y}=G_{D_y}f$ 在已删点处补零。则

$$
\begin{aligned}
 V\Pr(x\in K)&=F(x)^2,\\
 V\Pr(x,y\in K)&=F(x)^2-E_{00}F_{D_y}(x)^2,\\
 F(x)-E_{00} F_{D_y}(x)&=G(x,y)F(y).
\end{aligned} \tag{1}
$$

第一式在 $x$ 换源。条件于这次访问，蓝图变为 $ax,xb$ 两条真正有源电流的并图，按 $f(a)G(a,x)/F(x)$ 独立抽取两个外端。其根分量避开 $y$ 的未归一权，等于在双真空中先揭完 $y$ 的簇，再在余图加入两对源，给 $E_{00}F_{D_y}(x)^2$。只加一对 $ax$ 源并在 $y$ 用一访恒等式，即得末式。逐记录的外部配分比保留了两条磁腿共用的同一张删图。[磁簇反向揭示](../../critical-3d-ising-lorentzian/work/macroscopic-root-switch.md) · [电流换源与访问链](https://arxiv.org/html/1912.07973v4#A1.SS2)

由 $0\le F_{D_y}(x)\le F(x)$，

$$
 F(x)G(x,y)F(y)
 \ \le\ V\Pr(x,y\in K)
 \ \le\ 2F(x)G(x,y)F(y). \tag{2}
$$

这给出真实两访对容量费用的反向约束。对独立红记录给出的有限靶 $T$，蓝查询为 $Z_w=\sum_{x\in T}w_x{\bf1}_{x\in K}$，$w_x\ge0$。记

$$
 C_F(T)=\sup_{\mu\ge0,\ \operatorname{supp}\mu\subset T,\ \mu\ne0}
    \frac{(\sum_x F(x)\mu_x)^2}{\sum_{x,y}\mu_xG(x,y)\mu_y},
 \qquad b(T)=\sup_{w\ge0}\frac{(E_K Z_w)^2}{E_K Z_w^2}.
$$

空靶和零测试均给零。将 $\mu_x=w_x F(x)$ 代入 (1)–(2)，有

$$
 \frac{C_F(T)}{2V}\le b(T)\le\frac{C_F(T)}{V},\qquad
 \sup_{w=w(\mathrm{红}),\ w\ge0}
       \frac{(E_{\mathrm{红},K} Z_w)^2}{E_{\mathrm{红},K} Z_w^2}
       =E_{\mathrm{红}} b(T). \tag{3}
$$

等号的上界是条件 Cauchy–Schwarz。下界可在每份红记录上取最优权，再乘以 $E_K Z_w/E_K Z_w^2$。此时两个条件矩都等于 $b(T)$。有限靶上归一后的权取自紧单纯形，也可用可数稠密权逼近。这个等式容许重新分配稀有红记录在一阶矩与二阶矩中的份额。

写 $Q_R=[-R,R]^3\cap\mathbb Z^3$、$u_R=\sum_{Q_R}G(0,x)$、$h_R=u_R/R^3$。对在 $Q_{M+2}$ 上等于一的固定紧光滑蓝磁源 $\psi$，取 $f(x)=\psi(x/R)$。在 $W=Q_{MR}$ 上 $F\asymp u_R$、$V\asymp R^3u_R$，$M$ 固定。因此 (3) 与 $h_R E_{\mathrm{红}}\operatorname{cap}_G(T)$ 上下常数可比，其中 $\operatorname{cap}_G$ 是非负单位电荷的最小自能倒数。原稿已给出这个量的树电阻算法及其作为原四点下界的方向，(3) 还限定了优化真实蓝色非负占据二矩所能返回的量级。[原磁容量与格盒树](../../critical-3d-ising-lorentzian/work/native-tree-charge.md)

## 从有界的一阶矩改读倒数

原红色取固定非负小体源 $f_0$ 的两端与真实有源电流，$\gamma$ 为其奇边有序骨架擦环后的简单路。令 $M_R(g)=\sum_x g(x/R)\sigma_x$、$p_R=-\kappa_4(M_R(\psi))/(2\operatorname{Var}(M_R(\psi))^2)$，其中固定大窗 $\psi\ge f_0$。若 $T$ 由红记录选出且 $T\subset\gamma\cap W$，蓝色独立按上节取 $K$，则

$$
                 H_R:=\Pr(T\cap K\ne\varnothing)\le C p_R . \tag{4}
$$

对两对实际外端先用原单色奇边与一条独立增广磁腿的单侧比较 $H_R\le 2p_{f_0,\psi}$。负四点核逐项非负，两项固定磁方差之比有正下界，遂得 (4)。先在有限自由图换色，每个 $R$ 固定后自由耗尽。[单侧接触与原磁窗](../../critical-3d-ising-free-tangent/work/two-line-compulsory-contact.md) · [原四点与首次相遇](../../critical-3d-ising-lorentzian/work/first-backbone-meeting.md)

取 $B_R=\sum_{Q_R}G(0,x)^2$、$J_R=u_R^2/R^3$。在 $B_R\le C J_R$ 的无界尺度列上，若原四点尚无正常数，下列选择成立。令 $\epsilon_R=1-\beta_-/\beta_c$，其中 $f_0$ 的方差在 $\beta_-$ 减半。旧稿给 $\epsilon_Ru_R\le C B_R$，且以尺度一致的正概率，$W$ 内的原红骨架至少有 $c/\epsilon_R$ 个不同顶点。后一结论在两条源腿分离的条件下成立，去掉分离条件仍有正概率，因为只需保留红路上的长度事件。因而

$$
 \epsilon_R^{-1}\ge c\,u_R/B_R\ge c/h_R .
$$

固定充分小的 $\delta>0$，在可得到时取 $n_R=\lfloor\delta/h_R\rfloor$ 个不同点，按红路的原顺序排列，否则取空集。蓝一访在整个 $W$ 上与 $h_R$ 可比，故 $N=|K\cap T|$、$\bar n_R=EN$ 满足 $c\le \bar n_R\le C$。当轴向最慢幂 $p_*=\liminf_{n\to\infty}[-\log G(ne_1)]/\log n<3/2$ 时，取 $p_*<a<3/2$，在 $R^aG(Re_1)$ 的二幂前缀记录，二点的内壳平方和给 $B_R\le C_aJ_R$。这一步容许跨尺度振荡。[临界长路及温差，式 (1)–(4)](../../critical-3d-ising-free-tangent/work/two-line-compulsory-contact.md) · [严格泡图记录](../../critical-3d-ising-lorentzian/work/intact-thermal-bound.md)

定义根律 $\Pr_\star$。先以 $\mathbf1_{w\in T}F(w)^2/(\bar n_R V)$ 对红记录和格点 $w$ 加权求和，再按 (1) 给出的根律独立抽两条从 $w$ 接到蓝磁窗的真实源电流。$N_\star$ 是它们的并图根分量在这批红标记上的占点数，包含 $w$。在原访问记录中按 $N/\bar n_R$ 加权、再从已访点中均匀选 $w$，得到完全相同的记录。因此

$$
 H_R=\bar n_R E_\star\frac1{N_\star},\qquad
 \frac{\bar n_R}{L}\Pr_\star(N_\star\le L)\le H_R
 \le \bar n_R\left[\Pr_\star(N_\star\le L)+\frac1{L+1}\right]\quad(L\in\mathbb N,\ L\ge1). \tag{5}
$$

对这个具体接触贡献，某列上 $H_R$ 有正下界当且仅当某个固定整数 $L$ 在根律中有正比例的 $N_\star\le L$ 记录。对单位权 $Z=N$，普通二矩只给 $\bar n_R/E_\star N_\star$，(5) 容许其它记录承载任意大的平均返回数。蓝磁源、红路径及全部返回均能在同一份换源前后的整数图上识别。

还有只从 $w$ 发出一条蓝磁腿的等价条件。保留上述红记录和 $F(w)^2$ 根权，令 $A_w$ 是 $T$ 中所有早于 $w$ 的标记。在一份与此独立的双真空中，删掉触及 $A_w$ 的全部完整分量，余图为 $D$，置 $X=F_D(w)/F(w)$。在根处取一条 $w\to\psi$ 源加独立真空时，其带标记分量避开 $A_w$ 的平均概率为 $S_1=EX$。在两条 $w\to\psi$ 源的并图中，相应概率为 $EX^2$。两式均由同一张余图加源得到。在原命中记录中首个已访标记恰有一个，故

$$
       S_1^2\ \le\ \frac{H_R}{\bar n_R}
          =\Pr_\star(w\text{ 是最早命中的红标记})=EX^2
          \ \le\ S_1 . \tag{5a}
$$

下界是 Jensen，上界来自 $0\le X\le1$。晚于 $w$ 的全部标记也可用同一式。因此在严格记录上，从这一个真实蓝磁臂加真空的避免概率给出正下界，就足以用 (4) 返回原四点。两条外蓝端使用同一非负宽窗，使共同删域中的乘积在此处成为平方。

## 原四点小时，返回须分布到红标记两侧

记 $N_{>r}^-,N_{>r}^+$ 为同一蓝根分量访问的红标记中，分别早于、晚于 $w$ 且距 $w$ 超过 $r$ 的数目。在上节的同一尺度及根律中，对每个 $k\ge1$ 有

$$
 \Pr_\star\{\min(N_{>r}^-,N_{>r}^+)<k\}
 \ \le\ C\left[kp_R+\sqrt{p_R\,u_r}\right]. \tag{6}
$$

给定原红、蓝图，按根律积分时每个已访点贡献相同权。任何有命中的记录至多有 $2m$ 个已访点排在最初或最后 $m$ 位，故这种根的总概率至多 $2mH_R/\bar n_R$。另一方面，对每个给定的红记录和根 $w$，由 (1)–(2) 得另一枚 $z\in W$ 也在该根分量中的概率至多 $2G(w,z)F(z)/F(w)\le C G(w,z)$。因此 $r$ 盒内的返回数期望至多 $C u_r$。若根两侧各有 $k+t$ 次访问，且其中至多 $t$ 次在该盒内，则两侧各有至少 $k$ 次远返回。用 $m=k+t$、Markov 不等式及 $t=\lceil\sqrt{u_r/p_R}\rceil$ 即得 (6)。

对事先指定的 $r=r(R)\le MR$ 还可把 (6) 中的 $u_r$ 换为

$$
             \min\{u_r,\ B_{Cr}\log(2+J_R)\}. \tag{7}
$$

此时从原红骨架只选满足 $\sum_{z\in\gamma\cap Q_r(w)}G(w,z)\le C B_{Cr}\log(2+J_R)$ 的点。原有序骨架的标定指数尾给超限点总数均值至多 $C u_R\exp[-t]$，阈值为 $CB_{Cr}t$。取足够大常数乘 $\log(2+J_R)$，超限点均值可压至 $\delta/(10h_R)$ 的任意固定小倍数。将 $\delta$ 取小并在原长路事件中留足余量，仍有正概率取到恰 $n_R$ 点，故 $\bar n_R\asymp1$。对这些根重用 (2) 得 (7)。[单色骨架标定指数尾，式 (9)](../../critical-3d-ising-free-tangent/work/two-line-compulsory-contact.md)

若固定探针的四点缺口趋零，(6) 已迫使两条有限蓝磁腿的并图，在同一原红标记前、后各有发散次远返回。可取任意 $k_R\to\infty$ 与 $r_R\to\infty$ 满足 $k_Rp_R\to0$、$u_{r_R}p_R\to0$。这些返回点到所选根都超过 $r_R$，它们之间的距离没有附加限制。

同样的几何必要条件还可放在 (5a) 中的一条真实蓝磁臂加真空上。以 $\Pr_1$ 表这份根律，有

$$
 \Pr_1\{\min(N_{>r}^-,N_{>r}^+)<k\}
      \le C\big[\sqrt{k p_R}+(p_R u_r)^{1/3}\big]. \tag{7a}
$$

对给定红记录和根，让每个前驱以概率 $1-z$ 入选，$0<z<1$。只对入选集在 (5a) 使用双真空删域，Jensen 给 $(E_1 z^{N^-})^2\le E_\star z^{N^-}$，$N^-$ 计全部已访前驱。对原记录 $N$ 个已访点按先后次序求和，右边等于 $\bar n_R^{-1}E[(1-z^N)/(1-z)]\le H_R/[\bar n_R(1-z)]$。取 $z=e^{-1/m}$ 得 $\Pr_1(N^-<m)\le C\sqrt{m p_R}$，后继同理。一臂根律对 $r$ 盒的访问均值由一访至多为 $Cu_r$。再取 $m=k+\lceil (u_r^2/p_R)^{1/3}\rceil$ 并在近邻次数上用 Markov，得到 (7a)。若已按 (7) 选好红点，(7a) 的 $u_r$ 也可用同一较小量。

若尺度上尚未得到严格泡图比较，可在原长路上只取 $\lfloor\delta\min\{\epsilon_R^{-1},h_R^{-1}\}\rfloor$ 点。此时 $\bar n_R\asymp a_R:=\min\{1,h_R/\epsilon_R\}$，式 (4)、(5)、(5a) 仍逐式成立。式 (6)、(7a) 中每个 $p_R$ 换成 $p_R/a_R$，上述证明直接给出相应结果。若 $a_R\to0$，这一选择即使在每次实际命中只有一个点时，也至多交付 $\bar n_R$；这量出三维边际还须从第一矩端支付的缺口。

## 同一根所在红弧前后的空间占据

把 $T$ 沿原红路等分成 $K_0$ 段，每段至多 $\lceil n_R/K_0\rceil$ 个标记，$1\le K_0\le n_R$。根 $w$ 仍按 (5) 的真实权 $\mathbf1_{w\in T}F(w)^2$ 抽取。只看根属于的那一段，$A_w^-$、$A_w^+$ 分别是该段内早于和晚于根的标记。令 $q(t)=G(\lfloor t\rfloor e_1)$。假设 $G(x,y)\le C_s(1+|x-y|_\infty)^{-s}$，$1<s<3/2$，置

$$
 \alpha=\max\{1,2s/(5-2s)\},\qquad
 0<\lambda<\frac{s-1}{2-\alpha}.
$$

固定 $C_0\ge1$。取二幂 $L,U$，$L\le U\le R$。对于 $A_w^-$、$A_w^+$ 中的某一侧，在每个 $L\le d\le U$ 的二幂壳 $d\le |x-w|_\infty<2d$ 中，若其点集可用至多 $C_0d/t$ 个边长 $t=\lceil d^\lambda\rceil$ 的格盒覆盖，记此根为事件 $\mathcal E$。同一侧须覆盖所考察的全部壳，各个壳的格盒可依红记录任意放置。特别地，一条长度至多 $C_0d$ 的可求长曲线的 $t$ 邻域在该壳只需这个数量级的格盒。

对 $L\ge L_0(s,\lambda,C_0)$ 有

$$
 \Pr_{\mathrm{红根}}(\mathcal E)
 \ \le\ C\left\{\frac{p_R}{a_R}
        \big[K_0(1+u_L)+n_R q(U)\big]\right\}^{1/2}. \tag{7b}
$$

$a_R=1$ 可用于严格泡图记录。在一般尺度用上节的 $a_R$ 和相应截取的 $n_R$。这已给原模型的正向判据。若固定 $K_0,L$、$U$ 为 $R$ 的固定比例，严格记录上有固定份额的红标记根出现 $\mathcal E$，则固定原磁窗的 $p_R$ 有正下界。这个判据允许球壳内的格点全部堆在所给的覆盖里。

先估单个壳。固定红记录和 $w$，只抽一条 $w\to\psi$ 源加真空，其分量为 $K_b$。对壳内任一格点集 $A$ 及 $1\le t\le d/8$，写 $A^{+t}=A+Q_t$。有

$$
 \Pr_{1,w}(K_b\cap A\ne\varnothing)
          \le C_s d^{-s}\, t^{-\alpha}|A^{+t}|. \tag{7c}
$$

当 $\alpha=1$，命中时 $K_b$ 的真实通路从 $A$ 走到外根 $w$，在 $A^{+t}$ 内至少经过 $t$ 个点。其占点均值至多 $C_s d^{-s}|A^{+t}|$，由一访 $G(w,y)F(y)/F(w)$ 得出。

当 $s>5/4$，用原模型的锐长度界 $1+\ell(\beta(v))\le C_s v^{-1/\alpha}$，其中 $\tanh\beta(v)=e^{-v/3}\tanh\beta_c$、$0<v\le1$。把已有的递增点钟证明用在这里的有限蓝端。对 $D'\subset D$，置 $N_D=|K_b\cap D|$、$f_D(v)=E_{1,w}(1-e^{-vN_D})$。逐记录比较指数函数，再在每个 $y\in D'$ 换源，给

$$
 f_{D'}(2v)-f_D(v)
 \le 2v E_{1,w}[N_{D'}e^{-vN_D}]
 \le 2v\sum_{y\in D'}\frac{F(y)}{F(w)}G_{H_{v,D}}(y,w). \tag{7d}
$$

$H_{v,D}$ 将键 $ij$ 的高温参数乘以 $\exp[-v(\mathbf1_D(i)+\mathbf1_D(j))/6]$。在 $y$ 的一访根律中，两条源分别接 $w$ 和蓝外端，选取真正的 $yw$ 单色分量作局部降温，故这条腿的归一分母被一访的 $G(y,w)$ 消去。另一条腿留下明确的 $F(y)/F(w)\le C$，对 $w\in W$ 一致。若 $D$ 含各 $y\in D'$ 的半宽 $b$ 保护盒、扩大的区域与 $w$ 相隔至少 $d/2$，在保护盒中逐次作 Simon–Lieb 分割，将 (7d) 上盖为 $C v|D'|d^{-s}\exp[-c b/(1+\ell(\beta(v)))]$。取 $v_j=2^j v_0$ 直到首次达到一，各步向外添宽 $\lceil C(j+1)(1+\ell(\beta(v_j)))\rceil$。总宽至多 $C'v_0^{-1/\alpha}$，可取 $v_0=(C''/t)^\alpha$ 使它不超过 $t$。起始软点钟花 $C v_0|A^{+t}|d^{-s}$，各步误差再乘可和的 $2^{-j}$。小 $t$ 直接用一访。这证明 (7c)，同时保留真实根、真实蓝终点律及常数。[点钟递增与无对数增厚，式 (12)–(15)](../../critical-3d-ising-lorentzian/work/magnetic-hitting-capacity.md) · [较强的三维锐长度指数，式 (3) 后](../../critical-3d-ising-lorentzian/work/visited-ball-mass.md)

现对每个同段前驱以概率 $\eta$ 独立保留。若用两源根律，在一份有 $N>0$ 次命中的原记录中，每个有命中的段至多贡献 $\sum_{j\ge0}(1-\eta)^j=1/\eta$ 给其各个根避开保留前驱的质量。于是按 (5a) 在同一删域上用 Jensen，一臂避开所有保留前驱的平均概率至多 $\sqrt{K_0H_R/(\eta\bar n_R)}$。倒序也成立。若由红记录和 $w$ 选择前后两侧中的任一侧，上界至多增加因子二。

对 $\mathcal E$ 上可覆盖的一侧，距离小于 $L$ 的保留标记命中率至多 $C\eta u_L$，距离至少 $2U$ 的至多 $C\eta\lceil n_R/K_0\rceil q(U)$，都来自这条有限蓝臂的一访。中间一壳的 $|A^{+t}|$ 至多为 $C C_0 d t^2$。由 (7c)，全部中间壳的原命中率之和至多

$$
 C_s C_0\sum_{d\ge L,\ d\ \mathrm{二幂}}
                d^{\,1-s+\lambda(2-\alpha)} .
$$

取 $L_0$ 使此和小于 $1/4$，再取 $\eta=c/[1+u_L+\lceil n_R/K_0\rceil q(U)]$ 使内外两段合计小于 $1/4$。因此每份 $\mathcal E$ 红根记录的一臂避免率至少为 $1/2$。与上一段的上界比较，使用 $H_R\le Cp_R$、$\bar n_R\asymp a_R$ 即得 (7b)。

还可把每壳的格盒预算提高至 $C_0(d/t)^\xi$，其中

$$
     1\le\xi<\frac{s-\lambda(3-\alpha)}{1-\lambda}. \tag{7e}
$$

壳内增厚体积此时至多 $C C_0t^3(d/t)^\xi$，(7c) 给每个二幂壳的支出 $C C_0d^{\,\xi-s+\lambda(3-\alpha-\xi)}$。指数严格为负，(7b) 的证明逐项保留。故在允许的 $\lambda$ 内，总能迫使某壳的格盒数比 $d/t$ 多一个固定正幂。例如 $s=7/5$、$\lambda=1/3$ 时，可取任意 $\xi<68/55$。

严格记录上 $q(U)/h_R\le C_a(R/U)^a$，其中 $p_*<a<3/2$。若 $p_R\to0$，可令 $K_0,L\to\infty$、$U/R\to0$ 均足够缓慢，使 (7b) 仍趋零。同一蓝臂的外端落在 $Q_U(w)$ 中的概率至多 $C u_U/u_R\le C_a(U/R)^{3-a}$，故其外端仍可保留在所考察的全部壳以外。给定红路成功选出恰 $n_R$ 点，先按普通红律抽取、再在这 $n_R$ 点中均匀选根，与本节红根律的密度比在两个正的常数之间，因为各点的 $F(w)^2\asymp u_R^2$。因此，在成功的同一条普通红路上，满足 $\mathcal E$ 的标记比例趋零于概率。绝大部分等长标记段的绝大部分根，在其段内前、后两侧各自至少有一枚中观壳超出所给盒数。两侧的壳半径可以不同。例如有 $s=7/5$ 的两点上盖时，$\alpha=14/11$，允许 $\lambda<11/20$。仅以整份单色奇分量的既有局部上下点数检验一条直管，所得宽度幂为 $5/11$。这里还使用了四点趋零对首次命中的制约，结论作用在同一批标记的单侧分段上。[先前由局部点数得到的直管宽度，式 (5)](../../critical-3d-ising-lorentzian/work/visited-ball-mass.md)

## 长度与局部计数能给多少容量

下面单独检验从红线空间计数推导 (3) 的精度。以 $g(x,y)=(1+|x-y|_\infty)^{-s}$ 为比较核，$1<s<3/2$，写 $D=3-s$。若实际二点两侧可比于 $g$，则 $h_R\asymp R^{-s}$。一条最近邻简单路 $P_R$ 跨越距离 $\asymp R$，有 $R^{\nu+o(1)}$ 个顶点，且每枚半宽 $r\le R$ 的格盒至多含 $r^D(\log R)^C$ 个路点，便有

$$
        \operatorname{cap}_g(P_R)\ge R^{\max\{1,\nu s/D\}-o(1)}. \tag{8}
$$

先在沿一条坐标轴依次经过的 $\asymp R$ 层中各取一点。均匀电荷的能量为 $O(R^{-1})$，因为 $\sum_t(1+t)^{-s}<\infty$。再给全路均匀电荷。在 $t$ 壳内，任一根的邻点质量至多为 $\min\{1,t^D(\log R)^C/|P_R|\}$。对二幂壳求和，以 $t^D\asymp |P_R|/(\log R)^C$ 分割，$D>s$ 给出另一项。

这个幂即使加上全尺度的局部计数下界也可以达到。给定 $1\le\alpha\le\nu<D$、$\nu>1$，存在一列跨距 $\asymp R$ 的最近邻简单路，满足

$$
 \begin{gathered}
 |P_R|\asymp R^\nu,\qquad
 c\,r^\alpha\le |P_R\cap Q_r(x)|\le C(1+\log R)r^D
       \quad (x\in P_R,\ 1\le r\le R),\\
 \operatorname{cap}_g(P_R)\le C(1+\log R)R^{\max\{1,\nu s/D\}} . \tag{9}
 \end{gathered}
$$

为构造这条路，先取平面内长度 $R=2^J$ 的格线。在每个二幂 $t\le R$ 上，沿格线每隔 $t$ 放一块边长 $\asymp t^{\alpha/D}$ 的连通点集，另放一块边长 $\asymp R^{\nu/D}$ 的同类大块。所有块以格线上一点为角，边长向下取最近二幂。边长 $b$ 的块可取

$$
 (\{0,\ldots,b-1\}\times A_b)\ \cup\
 (A_b\times\{0,\ldots,b-1\}).
$$

$A_b$ 是 $\{0,\ldots,b-1\}$ 中的一批整数。从低位起，第 $j$ 个二进位在 $\lfloor (D-1)j\rfloor>\lfloor(D-1)(j-1)\rfloor$ 时自由，其余取零。因此每个含有该集合格点的对齐二幂子段，在长度 $l$ 内恰容 $2^{\lfloor(D-1)\log_2 l\rfloor}$ 点。块内每点的 $r$ 盒在 $1\le r\le b$ 含 $\asymp r^D$ 个块点，两族横直线保证整块连通。

对给定 $r$ 盒，每个 $t>r$ 只遇 $O(1)$ 块，各付 $O(r^D)$。$t\le r$ 的每级至多付 $C(r/t+1)t^\alpha$。大块另付 $O(r^D)$。这给 (9) 的局部上界。取块中一点，若 $r$ 至多为所在块边长的固定倍数，块自身支付 $cr^\alpha$。对更大的 $r$，其 $r$ 盒包含格线上某个 $t\asymp r$ 级的小块，选择 $t$ 为 $r$ 的充分小固定比例即可。格线上的点也如此。大块已给总点数的下界，上界用 $\sum_t(R/t+1)t^\alpha+O(R^\nu)=O(R^\nu)$，在 $\alpha=1$ 时用 $\nu>1$ 吸收 $R\log R$。

在上述连通平面格点集取一棵生成树，将格距放大一个固定整数，在树周围以单位格厚画一个闭合的外轮廓。具体可用每顶点一枚小方块、每树边一条与方块侧面相接的窄矩形，取放大倍数使非入射的矩形互不接触。逐叶粘合表明边界是一条简单格圈，离每个树顶点有界距离，每顶点附近的轮廓格点数也有界。靠近格线一端切去一枚轮廓边，从其中一个新端点上移一格，沿平行格线走至远端。这给三维简单路，保住 (9) 的两侧计数、总长度与跨距。

正核容量对并集次可加。将任一单位电荷按覆盖块分配，每块的自能至少为其质量平方除以其容量，再用 Cauchy–Schwarz 即得。直径 $O(b)$ 的块至多贡献 $Cb^s$ 容量，格线至多给 $CR$。固定厚度的轮廓也由这些稍扩大的块和格线管覆盖，故容量至多

$$
 C\left[R+R\sum_{t\le R,\ t\ \mathrm{二幂}}
                     t^{\alpha s/D-1}+R^{\nu s/D}\right].
$$

这证明 (9)。在包含此路的有限自由盒中，还可令有源色在路上逐边恰有一单位，其余键及真空全部为零。它是原电流的一份正权记录，路上所有边都全局必经。这个构造只校准从计数推出容量的逻辑强度，未估计这些记录的总概率。

例如严格幂幅下，热长路的下界可供 $R^s$ 量级，旧稿的局部下幂 $\max\{1,2s/(5-2s)\}$ 不超过 $s$。取 $\nu=s$，(3)、(8)–(9) 给这种计数单独能保证的归一幂为

$$
 R^{-\min\{\,s-1,\ s(3-2s)/(3-s)\,\}+o(1)} .
$$

旧稿用其它空间信息还取得较强的子列幂。上述构造显示，若只增强长路长度、真必经性和逐盒点数这三项，仍需要从原红律证明点数如何分配给同一条路上相隔的盒，或用 (5) 保住低重数的首次命中。[真实局部计数](../../critical-3d-ising-lorentzian/work/visited-ball-mass.md) · [已用跨盒平方电荷得到的较强子列界](../../critical-3d-ising-lorentzian/work/local-mass-backbone-charge.md)

## 三维边际与四维对照

若比较核为 $g(r)=(1+r)^{-s}\ell(1+r)$，$\ell$ 正且慢变，取一块上节那样在所有半径均有 $\asymp r^s$ 个点的连通格点集并作轮廓路，即有

$$
 q(R)\operatorname{cap}_g(P_R)\asymp
       \frac{\ell(R)}{\sum_{j=0}^{\log_2 R}\ell(2^j)}
       \ \longrightarrow\ 0,\qquad q(R)=g(R). \tag{10}
$$

均匀电荷给能量上界。对任意电荷，半宽 $t$ 的覆盖只需 $O((R/t)^s)$ 个格盒，可由极大分离点和上述局部点数下界得到。因此同盒质量平方和至少为 $c(t/R)^s$。核在二幂间的相邻比趋于 $2^{-s}$，按壳差求和即给任意电荷的匹配能量下界。分母的最后任意固定 $m$ 项各与 $\ell(R)$ 渐近相等，推出极限。

三维的 $s=3/2$ 恰有 $D=s$，四维库仑核 $s=2$ 也有 $D=4-s=s$。前者可用 $\ell(r)=(\log(2+r))^{1/2}$ 观察对数差额，后者取 $\ell=1$ 时同为 $1/\log R$。这些是可直接核验的容量算例。四维最近邻临界 Ising 原磁场的高斯极限另有定理。三维严格区 $D>s$ 留有从真实磁律证明更强空间分散的余量，三维边际则还须控制慢变振幅和返回的低重数部分。这里尚未取得任一原模型子列上的常数四点下界。[四维最近邻原模型定理](https://annals.math.princeton.edu/2021/194-1/p03)
