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
 \ \le\ C\,\frac{p_R}{a_R}
        \big[K_0(1+u_L)+n_R q(U)\big]. \tag{7b}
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

现对每个同段前驱以概率 $\eta$ 独立保留。若用两源根律，在一份有 $N>0$ 次命中的原记录中，每个有命中的段至多贡献 $\sum_{j\ge0}(1-\eta)^j=1/\eta$ 给其各个根避开保留前驱的质量。故两臂避开保留前驱的平均概率至多 $K_0H_R/(\eta\bar n_R)$。倒序也成立。若由红记录和 $w$ 选择前后两侧中的任一侧，上界至多增加因子二。

对 $\mathcal E$ 上可覆盖的一侧，距离小于 $L$ 的保留标记命中率至多 $C\eta u_L$，距离至少 $2U$ 的至多 $C\eta\lceil n_R/K_0\rceil q(U)$，都来自这条有限蓝臂的一访。中间一壳的 $|A^{+t}|$ 至多为 $C C_0 d t^2$。由 (7c)，全部中间壳的原命中率之和至多

$$
 C_s C_0\sum_{d\ge L,\ d\ \mathrm{二幂}}
                d^{\,1-s+\lambda(2-\alpha)} .
$$

取 $L_0$ 使此和小于 $1/4$，再取 $\eta=c/[1+u_L+\lceil n_R/K_0\rceil q(U)]$ 使内外两段合计小于 $1/4$。每份 $\mathcal E$ 红根记录的一臂避免率至少为 $1/2$。固定这份红记录和根，对保留标签与双真空删域一起用 (5a) 的条件 Jensen，两臂避免率便至少为 $1/4$。此后才对红根积分，与上一段的两臂上界比较，使用 $H_R\le Cp_R$、$\bar n_R\asymp a_R$ 即得 (7b)。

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

## 从普通 FK 割键到四磁源首次命中

取有限自由立方子图 $H$、零场、非负磁源 $f$，写 $M=\sum f_x\sigma_x$、$F_x=(G_H f)(x)$、$V=\langle M^2\rangle$、$D=-\kappa_4(M)$。先固定一个坐标正向，仅对该方向的实际键 $e=(u,v)$ 求和，$t_e=\tanh J_e$。置

$$
 \tau_e=\frac{\operatorname{Cov}(\sigma_u\sigma_v,M^2)}{2F_uF_v}.
$$

按 $f(a)G_H(a,u)/F_u$、$f(b)G_H(v,b)/F_v$ 独立抽两端，$\tau_e$ 正是 $au,vb$ 两份有源电流在其整数并图中分离的概率。在 $au$ 电流中保留含 $u$ 的完整奇边分量 $S$，包括重合的端点标记。令 $g_S=F_{H-S}(v)/F_v$，$\bar g_e=E_{fu}g_S$。零分母的零分子项均按零处理。则

$$
 \boxed{\quad D\ \ge\
  \sum_{e=(u,v)}\frac{t_e}{1+t_e}\,
       F_u F_v^3\,\frac{\tau_e^4}{\bar g_e}
 \ \ge\ \sum_{e=(u,v)}\frac{t_e}{1+t_e}\,F_u F_v^3\,\tau_e^4 .
 \quad} \tag{11}
$$

这里每个 $v$ 都可充当首次命中点。把红色 $ff$ 源有序骨架与独立的蓝色 $ff$ 源加真空放在原图上，首遇概率至多 $D/V^2$。在每个红色顶点优先查询所选正向的边。给定从 $a$ 到首次到达 $u$ 的骨架 $\gamma$，令 $A$ 含其全部顶点。限制下一步走向 $v\notin A$，并要求蓝色在 $v$ 首次碰红。此时 $e$ 尚未检查，前缀权 $\rho(\gamma e)\ge[t_e/(1+t_e)]\rho(\gamma)$，因为偶图配分比 $z_L/z_{L-e}=1+t_eG_{L-e}(u,v)\le1+t_e$。只保留红外端不在 $A$ 的续段。前缀检查过的键都邻接 $A$，故续段的磁势至少为 $F_{H-A}(v)$。蓝色一访的未归一权为 $F_v^2$，在 $v$ 换作两条真正的 $vf$ 源。若一条 $vf$ 源加真空避开 $A$ 的概率为 $s_A$，这两条源避开的概率由 (5a) 至少为 $s_A^2$。各个 $v$ 对应互斥的首次命中。这些步骤只用换源保持的同一个蓝色整数总图。[首次命中的前缀分解 (1)–(2)](../../critical-3d-ising-lorentzian/work/first-backbone-meeting.md)

将红色 $au$ 的其余奇边补齐，$S\supset A$。若 $v\in S$，所需下盖为零。其余记录的续段及避免率分别下界为 $F_v g_S$ 及 $s_S^2$。给定 $S$，令 $d_S$ 为原两份 $au,vf$ 源的条件分离率。对固定蓝端 $b$，令 $g_b=G_{H-S}(v,b)/G_H(v,b)$、$d_b$ 为该端的分离率、$s_b$ 为独立 $vb$ 源加真空避开 $S$ 的概率。两次完整分量揭示给 $s_b\ge d_b^2/g_b$。对 $b$ 按真实磁端权做 Cauchy–Schwarz，得 $s_S\ge d_S^2/g_S$。于是 $g_Ss_S^2\ge d_S^4/g_S$。积掉 $S$ 并用 Hölder，

$$
 E_{fu}\frac{d_S^4}{g_S}
 \ \ge\ \frac{\tau_e^4}{(E_{fu}g_S^{1/3})^3}
 \ \ge\ \frac{\tau_e^4}{\bar g_e}.
$$

前缀的红入腿贡献 $F_u$，红续腿和蓝两腿贡献 $F_v^3$，分别保住同一份记录上的余图势和真实分离率，得到 (11)。[固定端逐记录的两条揭示式 (11)–(12)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md)

这个下盖也能在原来没有磁源的单份自由 FK 上取数。对实际开割键 $e$，记 $A_e,B_e$ 为删去该键后原簇的两岸，$m(C)=\sum_{x\in C}f_x$、$X=\sum_Cm(C)^2$。Edwards–Sokal 独立着色给

$$
 \begin{aligned}
 2F_uF_v\tau_e
 &=\operatorname{Cov}_{\rm FK}(\mathbf1_{u\leftrightarrow v},X)
     +2 E_{\rm FK}[\mathbf1_{u\not\leftrightarrow v}m(C_u)m(C_v)],\\
 F_uF_v\tau_e
 &\ge \frac{1-t_e}{t_e}
    E_{\rm FK}[\mathbf1_{\{e\ {\rm 开且为割键}\}}m(A_e)m(B_e)] .
 \end{aligned} \tag{12}
$$

第一项因 $f\ge0$、$X$ 随开边递增而非负。给定其余边，若两岸在余图分开，$e$ 的条件开率正是 $t_e$，得到第二行（只用 $t_e>0$ 的键）。将右侧期望乘 $2/V$，就是按 $f(a)f(b)G(a,b)/V$ 抽端、条件于二端已连接的真实 FK 中，$e$ 对这对端点必经的概率。两岸原来在同一 FK 簇。(11) 对这些未钉物理割键贡献的四次方求和。它从首次进入点直接下盖四磁源，没有按访问总数的二阶矩扣除重访。[磁端偏置的普通 FK 必经键](thermal-pivotal-contact.md)

对任意固定非零非负光滑紧支磁窗 $f_R(x)=f(x/R)$，令 $\beta_-$ 使原无限自由态该窗的方差恰为临界的一半，$\epsilon_R=1-\beta_-/\beta_c$、$T_R=\epsilon_Ru_R$、$p_R(f)=-\kappa_{4,c}(M(f_R))/(2V_c^2)$。有一个对每个充分大整数 $R$ 的原温带推论，

$$
 \boxed{\qquad p_R(f)\ \ge\ c_f\,\frac{J_R}{T_R^4},\qquad
     J_R=\frac{u_R^2}{R^3} .\qquad} \tag{13}
$$

取固定充分大的 $M_0$ 和真正的自由盒 $B=Q_{\lceil M_0R\rceil}$。六面镜像给 $V_{c,B}\ge3V_c/4$，GKS 给 $V_{-,B}\le V_c/2$。对任意固定 $\beta<\beta_c$，$V_\beta=O_{\beta,f}(R^3)$ 而 $V_c\asymp_f R^3u_R$，故 $\beta_-\to\beta_c$，带内 $t_e/(1+t_e)$ 有统一正下界。分别将三个坐标正向置于查询首位，(11) 控制全部实边之和。沿 $\beta_-\le\beta\le\beta_c$ 有 $F_x\le C_f u_R$，由热响应的实际微分和 Hölder 得

$$
 (\partial_\beta V_{\beta,B})^4
    =\Big(2\sum_{e}F_uF_v\tau_e\Big)^4
    \le C D_{\beta,B}
                 \Big(\sum_e F_u F_v^{1/3}\Big)^3
    \le C_{f,M_0}D_{\beta_c,\infty}\,R^9u_R^4 .
$$

最后一步使用未归一负四阶的铁磁耦合单调性。积分后左侧方差差至少为 $V_c/4$，得到 (13)。因此在振幅 $\mathcal H_R=u_R/R^{3/2}$ 创高的半径，若 $T_R/\sqrt{\mathcal H_R}$ 保持有界，原临界宽磁窗已有非高斯子列。反之，任何 $p_R(f)\to0$ 的列都要有 $T_R/J_R^{1/4}\to\infty$。旧长路线给出带泡图费用的 $J_R/(B_RT_R^2)$ 等下盖。两式都可用实际 $T_R$，(13) 在 $T_R^2\ll B_R$ 时严格提高此项。它尚不能从已知 $T_R\lesssim B_R$ 推出正常数。[自由盒的镜像费用与原半方差温带](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md) · [长路的温差下盖 (8)](../../critical-3d-ising-free-tangent/work/two-line-compulsory-contact.md) · [Camia–Jiang–Newman 的增键单调性及勘误](https://arxiv.org/abs/2611.09151)

## 可由观察图后挑选的中观格盒截断的穿越

用固定内外磁窗 $A,B$ 和中间无源子环带，取与[原环带的壳质量比较 (4)](wired-crossing-mass.md)相同的半径。令 $f=A+B$、$p=2\langle A B\rangle/V$、$d=D/V^2$。把实测环带切成边长 $r$ 的格盒，至多 $C(1+R/r)^3$ 枚，它们离磁源都至少 $cR$。允许在看到开边图后挑盒。$L_R(r)$ 是使内表面与外表面之间全部实开路断开的最少删盒数。路径只用环带内的实边，外界认同只用于 FK 权。在普通全接线环带写 $Q_{R,r}^{\rm w}(k)=\Pr(L_R(r)\le k)$。一个小盒里可以挤进许多顶点不交的路径；这一事件包含既有的 $N_R\le k$。

取 $1<s<3/2$ 且全格有 $G(x)\le C_s(1+|x|_\infty)^{-s}$。令 $\alpha=\max\{1,2s/(5-2s)\}$、$b=3-\alpha$。对 $1\le r\le c'R$、$1\le k$ 和 $md\le p/32$ 有
$$
 Q_{R,r}^{\rm w}(k)\le 2e^{-mp/20}
    +C(1+R/r)^3
       \min\left\{1,
        \left(\frac{C k h_R r^b}{p}\right)^{\lceil mp/(4k)\rceil}\right\}.
 \tag{14}
$$

先估任意余图 $U$ 中以 $f$ 抽两端的源加真空，$K$ 是这份图的带源分量，$B_0$ 为一枚待删盒。其未归一权有一致的上盖
$$
 V_U\Pr^{ff,0}_U(K\cap B_0\ne\varnothing)
          \le C_s u_R^2 r^{3-\alpha} . \tag{15}
$$
$V_U=0$ 时左侧记零。若 $\alpha=1$，从盒内命中处到其外磁端的实路在扩大盒内至少占 $r$ 个点，每个点的未归一一访至多为 $F_U(y)^2\le C u_R^2$。若 $\alpha>1$，在 (7d) 的递增点钟中保留 $V_U$。根 $y$ 的一访换成两条 $yf$ 腿，在其中一条使用相同降温。右侧逐项成为 $F_U(y)F_{U_{v,S}}(y)$，$S$ 是保护区。二者均不超过 $C u_R$。若 $y$ 距保护区外至少 $d_0$，且保护区避开 $f$，在降温腿上迭代 Simon–Lieb，另得 $C\exp[-c d_0/(1+\ell(\beta(v)))]$。余图中的删键仅减小每次分割系数，用同一齐次见证与同一二幂点钟即得 (15)。这一步控制了每次真实删簇后的未归一命中权，分母可任意小。

在同一份 $2m$ 源加真空的整数图中，设 $X_{B_0}$ 数只含两枚标签、且访问 $B_0$ 的不同分量。对 $\ell$ 对互异的指定标签顺次揭示完整分量。上式每步至多支付 $Vt_r$、$t_r=C h_Rr^b$，因为自由大盒的 $V\asymp R^3u_R$。其余磁矩由原图的 $\langle M^{2m-2\ell}\rangle$ 上盖。因此
$$
 E(X_{B_0})_\ell\le
 \frac{(m)_\ell t_r^\ell}{\prod_{j=m-\ell+1}^m r_j},
 \qquad
 r_j=\frac{\langle M^{2j}\rangle}
 {(2j-1)V\langle M^{2j-2}\rangle}\ge1-(j-1)d/3 .
$$
至少 $mp/4$ 个不同的两标签分量有跨环带的奇边路，失败率至多 $2e^{-mp/20}$。这批路若被 $k$ 个可选盒截断，其中一盒至少有 $\ell=\lceil mp/(4k)\rceil$ 个分量。下降阶乘的 Markov 界在每盒花 $(C m t_r/\ell)^\ell$。先补边到磁矩加权 FK，再在无源环带用普通全接线 FK 支配递增事件 $\{L_R(r)>k\}$，即得 (14)。不同原路在补边后可以处于同一实际 FK 簇。[同图标签揭示与阶乘矩 (5)–(6)](aperture-magnetic-packing.md) · [环带去掉磁矩倾斜](wired-crossing-mass.md)

特别在 $u_{2R}/u_R-1\ge c_0>0$ 的半径，$p\ge p_0(c_0)>0$。对固定 $k$ 及 $r=\lfloor R^\lambda\rfloor$、$0<\lambda<s/b$，基数 $Ckh_Rr^b/p\le R^{-\varepsilon}$ 于充分大的 $R$，因 $h_R\le C_sR^{-s}$。取 $m=\lfloor p/(32d)\rfloor$，当 $mp\ge C_{\varepsilon}k$ 且 $\log R\ge C_{\varepsilon} k$，格盒总数由幂次尾吸收，右侧至多 $C e^{-c mp}$。在 $mp<C_\varepsilon k$ 时 $d$ 已有相应下盖。故这些半径满足
$$
 d\ \ge\ \frac{c_{s,\lambda,c_0}\,p^2}
       {1+k+\log(2/Q_{R,r}^{\rm w}(k))}\quad(R\ge R_0(k)). \tag{16}
$$
例如 $s=7/5$ 时所有 $\lambda<77/95$ 都可用。$\mathcal H_R$ 创高区段已供给固定正比例的壳增量半径。因此即使真实顶点不交路数无界，在这批半径若有正常数机会可用固定个中观格盒截断全部路径，也足以闭合原磁窗。普通自由 FK 上，把整个磁矩密度以 Cauchy–Schwarz 扣回只给相反方向的见证概率，(16) 使用的低尾仍取自普通接线环带。[自由 FK 上的去倾斜费用](thermal-current-report.md)

## 在同一片未钉几何中随机减弱一张分隔面的键

在上节中间子环带内取一张闭合格面 $S$，围住内表面并与外表面相隔 $cR$。$S$ 由某个真实格点域通向补集的全部格键组成。令这些键的实际 Ising 耦合变成 $\beta_c e^{-t}$，其余键仍为 $\beta_c$。先按一个与原样本独立的几何律抽 $S$，再抽这份普通非均匀 FK；忘去 $S$ 后的边律为 $\bar\phi_t$。下面给出这个几何律。在自由盒或无限自由态取 $S_R^0=B_R=\sum_{Q_R}G_c^2$；在普通全接线环带取 $S_R^{\rm w}=B_R+b(cR)^2u_R$，其中 $b(l)$ 是临界正边界盒的中心磁化。令 $S_R^\partial$ 指相应量。对每个固定 $\lambda$ 可取
$$
 t=\frac{\lambda}{\sqrt{R S_R^\partial}},\qquad
 1+\chi^2(\bar\phi_t\Vert\phi_c)\le C_\lambda . \tag{17}
$$
这在每个充分大的整数半径成立。若事件 $E$ 只读真实开边，例如实开顶点流 $\le k$ 或 $L_R(r)\le k$，则
$$
       \phi_c(E)\ge C_\lambda^{-1}
                   \big(E_S\phi_{S,t}(E)\big)^2 . \tag{18}
$$
在严格泡图记录 $B_R\asymp J_R$，自由图的强度恰与 $R/u_R$ 同阶。此时接线图达到该强度的附加费用由 $b(cR)^2/h_R$ 决定。在其他振幅创高区段，(17) 保留了同一半径泡图历史的实际费用。

**两张面之间的费用。** 对独立抽取的两张面 $S,T$，令 $L_S=d\phi_{S,t}/d\phi_c$。FK 中单键的自然参数为 $\log(e^{2J_e}-1)$，物理降温在此坐标上的改变量为常数 $O(t)$。$\log E_{\phi_c}L_SL_T$ 是两参数矩形上的混合导数积分，被积量为 $\sum_{e\in S,e'\in T}\operatorname{Cov}(\omega_e,\omega_{e'})$。对相异键，条件于自旋的独立补边将协方差化为 $p_ep_{e'}/4$ 倍的两键能量协方差，$p_e=1-e^{-2J_e}$。同键的方差至多为一。在自由情形，Lebowitz 将相异项上盖于两种临界二点的交叉乘积；在接线情形，离全接线边界 $cR$ 的点的加边界磁化至多为 $b(c'R)$，有场四点比较至多另加 $C b(c'R)^2 q(c'd)$，$d$ 是格键距离、$q(j)=G_c(je_1)$。常数 $c$ 以下统一取小。[带场的逐键协方差比较 BT5–BT6](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/bond-score-concentration.md)

将表面参数化在一个边长 $\asymp R$ 的基准立方的六个面上，记径向高度为 $h_S(x)$。若各高度非负、统一 Lipschitz 且最高不超过一个小常数乘 $R$，每个半宽 $r$ 的盒内至多有 $C(1+r)^2$ 枚割键。连续径向图的方程为 $|y|_\infty=r_0+h_S(r_0 y/|y|_\infty)$，取其内的格点域即可。每枚割键在距该图 $O(1)$ 处，可按最近的基面格点 $x$ 分配，每个 $x$ 至多分到 $C$ 条。径向投影和径向图映射皆有统一 Lipschitz 常数，也给该割键距 $T$ 至少 $c|h_S(x)-h_T(x)|-C$。将距该键的 $T$ 上各键作二幂分层，得到一个非增核 $K_R$，使
$$
 \log E_{\phi_c} L_S L_T
     \le Ct^2\sum_{x\ {\rm 在基面}} K_R(|h_S(x)-h_T(x)|),\qquad
 K_R(0)+\int_0^\infty K_R(z)\,dz\le C S_R^\partial . \tag{19}
$$
具体可取固定距离的指示项，再加 $\sum_{1\le l\le CR,\ l\ {\rm 二幂}} l^2[q(\lfloor cl\rfloor)^2+b(cR)^2q(\lfloor cl\rfloor)]\,\mathbf1_{\{z\le Cl\}}$ 的固定倍数。自由时去掉磁化项。积分后得到的 $\sum l^3q(\lfloor cl\rfloor)^2$、$\sum l^3q(\lfloor cl\rfloor)$ 由 MMS、立方壳求和及固定倍率比较分别是 $O(B_R)$、$O(u_R)$。相邻面共用棱上的高度，(19) 包括不同面间的近距离键对。

**保住同一半径的最后一级高度。** 在各面选嵌套二幂方格，边长 $L_0<\dots<L_n$。每级每个网点各取一个独立的 $[0,1]$ 均匀数，公共棱同一网点只抽一次。作双线性插值，再乘 $w_jL_j$，其中 $w_j=2^{j-n-1}$，各级相加得到 $h_S$。总 Lipschitz 常数受 $\sum_jw_j$ 控制。在一个网胞的任何点，四个插值系数中至少一个不小于 $1/4$。对两份独立高度之差、任意其余偏移，积分该网点的一对噪声，就把非增核 $K_R$ 的均值上盖于 $C S_R^\partial/(w_jL_j)$，包括网胞的边缘。

为核对指数矩，令 $\eta_j=\eta\,4^{j-n}$，固定小 $\eta>0$。取充分小的常数 $c_\lambda$，向下取二幂
$$
 L_0\simeq c_\lambda \sqrt{\eta_0 R},\qquad
 L_j\simeq c_\lambda\sqrt{\eta_j R}\,(w_{j-1}L_{j-1})^{1/2}
                   \quad(1\le j\le n). \tag{20}
$$
令 $2^{-n}\log R$ 落在 $[K,2K]$，$K$ 是取决于 $\lambda$ 及环带缓冲的充分大固定数。从递推可得 $\log L_j=(1-2^{-j-1})\log R+O_\lambda(n-j+1)$。取大 $K$ 后每一级至少增倍，$L_n\asymp_\lambda R$，且其上端是能装入缓冲带的小比例。可将基准立方的边长选为 $L_n$ 的整数倍而仍留在该环带。

按细至粗的顺序积分 (19) 的指数。第零级每胞的指数支付至多 $Ct^2 L_0^2 S_R^\partial$。第 $j\ge1$ 级，给定未积分的几何，把已积分高度作用的条件均值在一个 $L_j$ 胞内求和，至多支付 $Ct^2L_j^2 S_R^\partial/(w_{j-1}L_{j-1})$。这个上盖来自上一级的单网点积分，对全部其余层的偏移一致。由 (20) 每项至多是 $\eta_j$ 的小常数倍。每级网胞按共用顶点图用固定 $K_1$ 色着色，同色噪声相互独立。对色用 Hölder 后，在每胞用 $E e^{K_1X}\le\exp[K_1(1+C\eta_j)EX]$，其中 $0\le K_1X\le\eta_j$。于是可将下一层的被积费用换成此前各细层的条件均值，整段系数的增长至多为 $\prod_j(1+C\eta_j)=O(1)$；$c_\lambda$ 可一次选定以覆盖该系数和着色数。最后的总指数至多 $Ct^2 R^2 S_R^\partial/(w_n L_n)=O_\lambda(1)$。独立 $S,T$ 积分恰为 $1+\chi^2$，得到 (17)。以上构造的各层只选择同一张格面上的高度，所测物理内外表面与 $R$ 保持固定。

**在真磁流上保留报告。** 对未决的 $p_*\ge6/5$，原近邻两色 IIC 已有有限接通见证。在距真实自由边界趋于无穷、逐键耦合落在 $[\beta_c-o(1),\beta_c]$ 的区域，其逐远键对的能量协方差上盖可取为上述两种交叉乘积的任意 $\delta>0$ 倍，距离小于固定 $r_\delta$ 的键对另计。在 (19) 的自由核中，这给
$$
 K_R(0)+\int K_R \le C\delta B_R+C_\delta
$$
的一族上盖。因 $B_R\to\infty$，先固定 $\delta$ 送 $R\to\infty$，再送 $\delta\downarrow0$。仍用 $S_R^0=B_R$ 选择 (20)，末级费用便是 $o(1)$。因此在每个大半径，$t=\lambda/\sqrt{RB_R}$、$\lambda$ 任意先固定时，原自由 FK 与混合冷却 FK 的 $\chi^2$ 趋零。也可对角选一列足够慢的 $\lambda_R\to\infty$ 及相应的面律。[自由能量逐远键对的小量及其 IIC 输入，式 (4)](boundary-thermal-entropy.md#自由内部热费用的小量)

同一结论在总变差意义可同时用于固定多份真实整数电流、真空或已按磁腿抽端并连接的 FK。所有副本在给定 $S$ 后相互独立，使用同一张面的同一实际耦合。对真空整数电流，在 $\log J$ 中，两枚相异键重数的协方差恰为 $J_eJ_{e'}\operatorname{Cov}(\sigma_e,\sigma_{e'})$，同键二矩在该温带一致有界。故同一 (19) 及远键对小量也给真空密度的二阶比较，加上任意固定个副本只改常数。

对一份 $f,g\ge0$ 的磁端电流，令 $C_J=f^{\mathsf T}G_Jg$ 且 $C_c\ge c\sqrt{V_c(f)V_c(g)}$。等窗自动满足，壳质量增长半径的两侧磁窗也满足。普通 FK 的连接读数 $W=\sum_{a,b}f_ag_b\mathbf1_{a\leftrightarrow b}$ 的均值为 $C_J$。由条件着色和 Wick 上盖，$\|W\|_{2,\phi_c}\le\sqrt{3V_c(f)V_c(g)}$。上段 FK 的 $\chi^2=o(1)$ 给 $E_S C_{J_S}/C_c\to1$，再由铁磁单调性，除去概率 $o(1)$ 的面即可使各份端权同时为 $(1-o(1))C_c$。带端点的整数电流密度 $L_S^{fg}$ 在临界磁端混合律中满足
$$
 E_{fg} L_S^{fg}L_T^{fg}
   =E_{0} L_S^{0}L_T^{0}\,
           \frac{C_c C_{J_{ST}}}{C_{J_S}C_{J_T}}, \tag{21}
$$
其中 $J_{ST}$ 是两次 $\log J$ 减量叠加的真实耦合。该式由整数权和端点归一直接相除。磁因子在所留面上至多 $1+o(1)$，因 $C_{J_{ST}}\le C_c$。对带连接磁端的 FK，同样直接在含端点的权 $\phi_J(\omega)f_ag_b\mathbf1_{a\leftrightarrow b}/C_J$ 中相除，叠加改用 FK 的对数键权。多份副本将这些因子相乘。各真空或普通 FK 因子的固定次幂仍由 (19) 的同一指数矩支付到 $1+o(1)$，也可用 Hölder 合并。恢复所去掉的面只花 $o(1)$ 的总变差。以上先在有限自由盒证得，对固定 $R$ 也可自由耗尽。

这样，严格记录上在 $t=\lambda R/u_R$ 随机冷却同一张必经的物理格面后，可对原四磁源首次相遇、以相同的条件核从可见记录中选择的根、以及允许同一 FK 簇内出现多路的低尾，逐事件传回 $o(1)$ 的加性误差。面的位置在两种待比较的报告中都不显示。若要求见证恰在指定的膜键上，或再按无界的根数对整个记录重加权，仍需相应的联合控制。对于无磁源的接线环带，(17)–(18) 已允许在混合耦合下建立正低尾，再与 (16) 或原路数判据接合。尚需在这些真实弱化强度下实际取得相应的低尾概率。

## 在实际减键图上重估环带低尾

对界面类的四点推论还可免去比较两种接线律。取 (14) 的固定内外磁窗及中间实测环带，令 $C_c=\langle AB\rangle_c$、$D_c=-\kappa_{4,c}(A+B)$。在 $p_*\ge6/5$ 且 $u_{2R}/u_R-1\ge c_0>0$ 的半径上，$C_c\asymp R^3u_R$。在离两磁窗都至少 $cR$ 的环带内，确定性地把各键耦合由 $\beta_c$ 减去 $\delta_e\in[0,\beta_c]$。对给定尺度列假定
$$
 \sum_e\delta_e\le T/h_R,\qquad
 \text{对每个固定 }l,\quad
 \limsup_{R\to\infty}\ \sup_{\delta_e>0}
              \sum_{e'\,\text{距 }e\le l}\delta_{e'}\le K ,
 \tag{22}
$$
其中 $T,K$ 固定，$K$ 对 $l$ 一致。若 $\max_e\delta_e\to0$ 可取 $K=0$。记 $J=\beta_c-\delta$ 为所得耦合，有
$$
 \frac{C_J}{C_c}\longrightarrow1,\qquad
 \boxed{\quad
 D_c\ \ge\ \frac{c C_c^2}
  {1+k+\log(2/\phi_{\Omega_R,J}^{\rm w}(N_R\le k))}\ .\quad} \tag{23}
$$
右侧是每一张确定减键图自己的普通接线 FK，统计全部真实顶点不交路，允许路径属于同一实际簇。(22) 的渐近条件只用在第一式，第二式适用于该列充分大的半径。

为证磁通保持，沿 $J(z)=\beta_c-z\delta$ 插值。$\partial_{J_e}C_{J(z)}$ 是两种交叉配对的两点积，分别乘两枚邻根在相应有源整数并图中分离的概率，再以磁窗权积分。对每个 $\eta>0$ 取一份固定有限的近根键集 $P$。原临界 IIC 两条邻根源在 $P$ 内仍分开的概率可小于 $\eta$。由于所有磁端距根至少 $cR$，相同上盖（放宽至 $2\eta$）可同时用于原临界的有限磁端。对当前非均匀图的一色，固定 $P$ 上的各键重数后，其非归一质量至多是原临界该局部报告的质量乘 $\exp\{L_c(P)-L_{J(z)}(P)\}$，$L_J(P)=\log(Z_J^\varnothing/Z_{J,-P}^\varnothing)$。这是局部电流权逐项比较及余图插源的 GKS 单调性。[局部报告的比较及近根见证](boundary-thermal-entropy.md#自由内部热费用的小量)

即使某些键已被完全删除，这个因子仍能独立于 $P$ 控制。令 $Q_l$ 以活动根为中心、包含 $P$，暂时取固定 $l$。$L_J(P)$ 随全部耦合递增且对各耦合的导数有统一界，因为导数是保留 $P$ 与删去 $P$ 的两项键能之差（$e\in P$ 时只留第一项）。因此
$$
 L_{J(z)}(P)\ge L_{\beta_c,Q_l}(P)
           -2\sum_{e'\subset Q_l}\delta_{e'} .
$$
先取 $R\to\infty$，再令 $l\to\infty$，(22) 使两色报告的额外系数至多 $e^{4K+o(1)}$。固定 $P$ 后外盒自由耗尽也成立。以原二点腿积积分，磁端势均 $\le C u_R$，再令 $\eta\downarrow0$，得所有活动键及 $0\le z\le1$ 上一致的 $\partial_{J_e}C_{J(z)}=o(u_R^2)$。乘 (22) 的总量并积分，损失为 $o(R^3u_R)$。

在这同一张减键图用[多源的真实不交路界 (3)–(5)](wired-crossing-mass.md)，得 $D_J\ge c C_J^2/[1+k+\log(2/q_J(k))]$。四阶耦合单调性给 $D_J\le D_c$，即得 (23)。若 $C_c^2/D_c\to\infty$，则在 $k<c C_c^2/D_c$ 时更可直接用多源指数尾，得到 $q_J(k)\le2\exp[-c'C_c^2/D_c]$。对于中观删盒事件，在 (14) 的幂上盖前提下也可于同一减键图应用 (15)–(16)：未归一命中使用的齐次冷区见证仍上盖所有余图系数，而减键图的 $V\ge2C_J\asymp R^3u_R$。

例如在 $\mathcal H_R$ 创高区段的壳增长半径，任选面积 $\le C R^2$ 的真实分隔面，各穿键实际耦合均可降 $T R/u_R$。这个量趋零且满足 (22)。也可在中间面完全删除 $O(1/h_R)$ 枚彼此距离趋于无穷的键，在每个固定邻域至多付一枚键的全部耦合。任何一张这样的减键图若有正的固定路数低尾，就由 (23) 给原临界磁窗正常数四点下界。这里所需的冷却预算不含泡图历史或正边界磁化。式 (17)–(21) 另控制普通自由 FK 和磁源电流的整个可见报告。(23) 仍需证明三维的一个实际减键界面在允许预算内产生正低尾。

还可以用 (11) 的首次命中给出每个整数半径的定量比较。令 $p=2C_c/V_c$、$d_c=D_c/V_c^2$，$\|\delta\|_{4/3}=(\sum_e\delta_e^{4/3})^{3/4}$。对任意有限支撑的实际减键剖面 $0\le\delta_e\le\beta_c$，包括相邻的任意多枚硬删键，有
$$
 p\le C\sqrt{h_R}\,d_c^{1/4}\|\delta\|_{4/3}
       +C\sqrt{d_c\,[1+k+\log(2/q_J(k))]},\qquad
 q_J(k)=\phi_{\Omega_R,J}^{\rm w}(N_R\le k). \tag{23a}
$$
给三个正向分别使用 (11)。记 $a_e(z)=\tanh J_e(z)/(1+\tanh J_e(z))$，原磁势上盖 $F_x\le Cu_R$ 对整段插值及自由耗尽一致。由于 $(\partial_{J_e}V)^4=16 F_u^4F_v^4\tau_e^4$，有
$$
 \sum_e a_e(z)(\partial_{J_e}V)^4
    \le C u_R^4D_c,\qquad a_e(z)\ge c(1-z).
$$
最后一个下盖允许将键完全删掉。在 $z$ 上用 Hölder 并积分，端点奇性 $(1-z)^{-1/4}$ 可积，故 $(V_c-V_J)/V_c\le C\sqrt{h_R}\,d_c^{1/4}\|\delta\|_{4/3}$。由 GKS，$2(C_c-C_J)\le V_c-V_J$。剩下的 $C_J/V_c$ 在实际减键图由多源界及 $D_J\le D_c$ 支付，得到 (23a)。当 $C_J=0$ 时只须第一项。特别在壳增幅有固定下界的半径，可将 $O(h_R^{-2/3})$ 枚任意位置的键全部删除。若这样得到的普通接线图有正常数的低尾，原 $d_c$ 有正常数下界。这个结论容许删键任意聚集，适用于全部 $p_*$。对面积 $O(R^2)$ 的膜均匀减小 $t$，第一项为 $Ct\sqrt{u_R}\,d_c^{1/4}$；在有实际四点上盖的尺度可与 (22) 得到的无速率小量逐尺度取小。

## 用一次实顶点修复读普通 FK 的低路数概率

还有直接作用在原开边图上的恒等式，可在 (23) 的某张候选图中检验低尾。两实测表面记为 $I,O$，$N$ 统计两者间顶点不交实开路的最大条数。记 $E_z$ 为实测环带内邻接 $z$ 的键，$\omega^{-z}$ 将这些键全部置闭。在 $N(\eta)=j+1$ 的图中令 $B_{j+1}(\eta)=|\{z:N(\eta^{-z})=j\}|$。一枚顶点至多切掉一条不交路，而 Menger 的最小截集中的每个顶点都使流数下降，故 $B_{j+1}\ge j+1$。令 $v_e=e^{2J_e}-1$、$\Delta c(\omega,U)$ 表示补开 $U$ 后 FK 的连通分量数减少量。若 $\phi(N=j)>0$，则同一普通自由或接线 FK 有
$$
 \frac{\phi(N=j+1)}{\phi(N=j)}
  =E_{\phi(\cdot\mid N=j)}
     \sum_{z:\,\omega\cap E_z=\varnothing}
     \sum_{\substack{U\subset E_z\\N(\omega\cup U)=j+1}}
      \frac{\prod_{e\in U}v_e\,2^{-\Delta c(\omega,U)}}
           {B_{j+1}(\omega\cup U)} . \tag{24}
$$
对每份输出 $\eta$，它恰有 $B_{j+1}(\eta)$ 个按 $z$ 区分的逆像。比值的分子逐图是实际 FK 权之比。人工接线可改变权重中的 $\Delta c$，只有真实格键可用于计算 $N$。

$j=0$ 时可把分母完全放回两侧的可观测几何。取实测子环带内部 $z\notin I\cup O$，在 $\omega^{-z}$ 选有序邻点 $u,v$，其中 $I$ 能沿实开路到达 $u$，$v$ 能到达 $O$。令 $b_I(u)$ 数所有 $I$ 到 $u$ 的路都经过的顶点（含 $u$），$b_O(v)$ 类同。由于 $N=0$ 两侧实际分开；补开 $zu,zv$ 后，必经顶点恰为 $z$ 和两侧各自的必经顶点。只用这两条键且它们的 $J_e$ 有固定正下界时，(24) 给
$$
 \phi(N\le1)\ \ge\ \phi(N=0)
 \left[1+c\,E_{\phi(\cdot\mid N=0)}
    \sum_{\substack{z,u,v\ {\rm 如上}}}
         \frac{1}{1+b_I(u)+b_O(v)}\right]. \tag{25}
$$
这里删星后的 $u,v$ 与两个必经数只读星外。给定星外和 $N=0$，整星闭合的条件概率有统一正下界，由有界度数及 $J_e\le\beta_c$ 的有限能量得到。这支付 (24) 中整星闭合的条件。若测两个真正边界层且边界全接线，$\phi(N=0)=Z_{+-}/Z_{++}$，方括号则是在同一相反壁分隔报告中可计算的修复贡献。它允许修复后的每条路径留在同一实际 FK 簇。由 (23)，若某列上的乘积有下界，即使单独的无路概率趋零，仍能给出原模型非高斯子列。当前对这笔带两岸必经深度的修复数尚无三维尺度下界。
