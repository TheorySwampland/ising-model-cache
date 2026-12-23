# 一条真实磁腿命中冻结红轨迹的容量上界

在原三维最近邻精确临界无限自由态，记 $Q_o$ 为一份 $o\infty$ 有源 IIC 加一份独立真空的律，$K_o$ 是其根分量。$G$ 为原二点，$q(r)=G(0,re_1)$。给定独立的原红 IIC 有序轨迹 $\Gamma$ 后，蓝色仍服从 $Q_o$。以下先对任一确定有限目标 $A$ 证明上界，再逐红记录取 $A=\Gamma\cap\{r\le|x-o|_\infty<2r\}$。单次命中的质量将由一枚真实访问点完全分摊。已有蓝红原磁接通结果给几乎每条红轨迹、每个固定蓝根的共同点无穷多。[真实两源及 IIC 的构造](https://arxiv.org/html/2406.15243v2#S3.SS1) · [单色真红轨迹与独立蓝源加真空的无穷相交 (13)–(16)](magnetic-capacity-recursion.md)

## 对一次原命中分一单位质量

任取 $A$ 上严格正的格点权 $d_y$，写 $W(C)=\sum_{z\in A\cap C}d_z$。在 $y\in A$ 取两份独立真实有源电流 $yo,y\infty$，$C_y$ 为它们的并图中含 $y$ 的分量。则

$$
 \begin{split}
 Q_o(K_o\cap A\ne\varnothing)
   &=\sum_{y\in A}G(o,y)d_y\,E^{yo,y\infty}\frac1{W(C_y)}\\
   &\le \sum_{y\in A}G(o,y)d_y\,E_{Q_y}\frac1{W(K_y)} .          \tag{1}
 \end{split}
$$

读数均为正，因所标的 $y$ 在各自分量中。等式先在 $ob$ 有限远端的蓝源加真空中写成 $\sum_{y\in A}d_y\mathbf1_{y\in K_o}/W(K_o)$，空访问取零。在每个候选 $y$ 真正被访问时换源，将 $ob,\varnothing$ 变成 $oy,yb$，保留完整总整数图；准确系数为 $G(o,y)G(y,b)/G(o,b)$。在全格固定 $A,o$ 后送 $b$ 至无穷，两条二点的固定平移比趋一。源加真空的唯一无限分量是根分量；固定两源 $yo$ 的单色源分量有限。它与有源 IIC 合并时也可在局部极限中识别有限窗的根簇成员。一个直接论证是抽两条单色骨架，$yo$ 腿有限，避开两骨架的双真空余部分不会从固定盒无穷延伸，因两层并集的远连接由 $C m^2q(m/2)^2=o(1)$ 上盖；另一条有源 IIC 的尾部连着 $y$。每个不在根簇的固定点遂有有限闭分量见证。相同论证适用于 $Q_o,Q_y$。于是传得 (1) 首式。[点根的完整源交换及未查双真空估计 (4)–(5)](current-ergodic-intersection.md)

要取上界，先在每个 $z\in A$ 独立以 $1-e^{-td_z}$ 布标，再平均避开所有标记的事件。对确定标记集，从它反向揭示双真空所有相触分量，留图 $J$。设 $Y_c=G_J(y,c)/G(y,c)$，端点已删取零；逐图 $0\le Y_c\le1$。在根为 $y$ 的两真源 $yo,yb$ 中，避免标记的概率恰为 $E_{00}Y_oY_b\le E_{00}Y_b$，后者是一份 $yb$ 源加真空的避免概率。对 $t$ 从零积分到无穷，用 $u^{-1}=\int_0^\infty e^{-tu}dt$，再取 IIC 极限即得 (1) 次式。这样先用已访问一枚指定点的真条件律，再分摊该记录的一单位，避免把“首次命中 $y$”误作普通 $y$-Palm 事件。[真实余图乘积与两个磁端的反向揭示 (1)](macroscopic-root-switch.md)

定义仅用本地靶和在其各点新取的独立蓝试验的数

$$
 D(A)=\inf_{d>0}\ \sum_{y\in A}d_y E_{Q_y}\frac1{W(K_y)},
  \qquad D(\varnothing)=0 .                                      \tag{2}
$$

它与电荷的共同倍数无关。每一项也等于先在 $A$ 各点抽独立速率 $d_z$ 的指数优先级、再由 $Q_y$ 抽一份蓝根簇时，$y$ 是该簇所访问靶点中优先级最早者的概率。格上只需关心有限个靶点；若需要纯有限窗上界，可将 $K_y\cap A$ 换为在 $Q_m(y)$ 内沿真实边连回的靶点，随后令 $m\uparrow\infty$。由 MMS、(1) 及第一 Borel–Cantelli 引理，

$$
 Q_o(K_o\cap A\ne\varnothing)\le q(r)D(A)
       \quad(A\subset\{r\le|x-o|_\infty<2r\}),\qquad
 \sum_{j\ge1}q(2^j)D(\Gamma\cap A_j(o))=\infty
                           \quad\text{对几乎每条真红轨迹}.          \tag{3}
$$

无须假定壳之间独立。有限个格点访问无限次不会造成此处的结论，因为引用的相交定理给的是无穷多个不同共同格点。若轴向比较采用固定格距余量，第一式只需将 $r$ 换成 $\lfloor r\rfloor$。

## 两条真正独立的单色续腿

精确 (1) 还允许保留两个真正不同的独立机会。令 $S_{yc}$ 为单份 $yc$ 电流的完整单色源分量，$c=\infty$ 时取相应 IIC。$S_{yo}$、$S_{y\infty}$ 均含于 $C_y$，二者独立。由于 $\max(u,v)\ge\sqrt{uv}$，

$$
 Q_o(K_o\cap A\ne\varnothing)\le
 \sum_{y\in A}G(o,y)d_y
 E^{yo}[W(S_{yo})^{-1/2}]
 E^{y\infty}[W(S_{y\infty})^{-1/2}].                             \tag{4}
$$

可分别以任一条包含 $y$ 的真实单色骨架代替 $S$，代价是进一步放宽上界。两份负半次矩由各自的电流单独测量，远 $o$ 仍是原蓝起点。这个版本不要求两份新增真空在同一张原总图内独立。

取普通磁核容量 $\operatorname{cap}_G(A)^{-1}=\min_{\pi\in\mathcal P(A)}\langle\pi,G\pi\rangle$。有限 $A$ 有极小解 $\pi$，令 $e=\operatorname{cap}_G(A)\pi$。一阶变分给 $Ge\ge1$ 于 $A$，且 $\sum e=\operatorname{cap}_G(A)$。为容许极小电荷为零的靶点，令 $d=e+\delta\operatorname{cap}_G(A)/|A|$，使 $d>0$、$Gd\ge1$，并有 $d(A)=(1+\delta)\operatorname{cap}_G(A)$。由 (1) 或 (4)，若各点相应的倒数占据因子按 $d_y/d(A)$ 平均有统一上界，即得到所求 $Cq(r)\operatorname{cap}_G(A)$。更一般，对两种因子可逐点取较小者，记为 $b_y$，则对任一常数 $L>0$ 可直接使用

$$
 Q_o(K_o\cap A\ne\varnothing)\le q(r)
 \left[(1+\delta)L\operatorname{cap}_G(A)
                    +\sum_{y\in A}d_y(b_y-L)_+\right].             \tag{5}
$$

这时 Wiener 和若不能由普通容量支付，就必须由同一列上超过阈值的局部负矩付出。每个 $b_y$ 都可进一步用任一有限保护盒内读数作上界。对 $\sup_{y\in A}\sum_{z\in A}G(y,z)\le B$ 的薄靶，单用 $D(A)\le|A|\le B\operatorname{cap}_G(A)$ 已给普通容量的上界；后一式在均匀电荷上试变分即可。

## 在跳跃分支把两真源换成一份真空会损失一个负矩

现取 $q(s)=s^{-p}L(s)$，$1<p<3/2$，并暂设方差规范磁化没有非高斯子列。令 $A=Q_s$ 为整格盒。三维行和和直径给 $\operatorname{cap}_G(Q_s)\asymp q(s)^{-1}$；常数电荷 $d_y=[s^3q(s)]^{-1}$ 使 $Gd$ 在**整盒**有共同正上下界，且 $d(A)\asymp\operatorname{cap}_G(A)$。尽管如此，

$$
 \frac{\displaystyle\sum_{y\in Q_s}
             E_{Q_y}[|K_y\cap Q_s|^{-1}]}
      {\operatorname{cap}_G(Q_s)}\longrightarrow\infty .          \tag{6}
$$

确实，$Q_s\subset Q_{2s}(y)$ 故分子下盖 $|Q_s|E_{Q_0}[|K_0\cap Q_{2s}|^{-1}]$。取一个非负紧支撑光滑 $W\ge1$ 于 $Q_2$，其支撑包括在一枚固定球 $B$ 内。原单根 IIC 加真空的 $[s^3q(s)]^{-1}\sum_{x\in K_0}W(x/s)$ 依分布趋于 $T_W=\int_0^\infty W(X_t)dt$，$X$ 是指数 $3-p<2$ 的对称稳定过程。固定 $s$ 时先用真 IIC 近似该有限窗占据，可对角选远端距 $s$ 超过任意指定倍数；沿此列使用近远单源极限即得所述收敛。[原近远磁腿的稳定占据 (2)](jump-palm-contact.md)

对任意充分小 $u>0$ 有 $P(T_W\le u)\ge c u$。将稳定过程分成大于固定长度的复合 Poisson 跳与独立余项。先要求首次大跳在 $u/(2\|W\|_\infty)$ 以内，落入足够远的固定环，余项至此的位移小于固定的一。这批记录的概率至少 $cu$。从该远环永不再回 $B$ 有统一正概率，由瞬态稳定核与球的有限容量可得。于是 $E(1/T_W)=\infty$。连续有界函数 $\min(M,1/t)$ 在 $t=0$ 取 $M$，先传格点极限再令 $M\to\infty$，得到 $s^3q(s)E_{Q_0}|K_0\cap Q_{2s}|^{-1}\to\infty$，即 (6)。这一障碍已经发生在一个圆整实心靶和势处处可比于一的简单电荷上。式 (6) 检验 (1) 的单腿上盖及这枚电荷，未给原两磁端的命中概率或 (2) 中对所有电荷优化后的量作反例。

在同一稳定参考中，若从与边界有固定余量的两点独立各取一条过程，$W$ 在两起点附近有正下界，则各自 $E e^{-tT_W}\le C/(1+t)$。从内部小球逃出的时间 $\tau$ 满足 $P(\tau<u)\le C u$：固定阈值以上的跳率有限，截断小跳有二阶矩，可对补偿小跳鞅作最大不等式。故两份独立占据和的负一次矩有限。真两源在 (1) 中使用的则是同一个双真空清除记录上的 $E_{00}(Y_oY_b)$。从独立参考或普通一访、两访下界尚未控制这一共享清除的负一次矩；(4) 给的是原单色分量上可以单独验证的半次条件。

## 用确定性局部降温读取两条原单色腿

在格外将电荷 $d$ 延为零。以 $H_u$ 表示只将每条边 $ij$ 的高温参数 $\tanh(\beta_c J_{ij})$ 乘以 $\exp[-u(d_i+d_j)/6]$ 的确定图，定义 $L_c(y,u)=G_{H_u}(y,c)/G_H(y,c)$。对单份 $yc$ 电流的实际单色源分量，逐点有

$$
                    E^{yc}e^{-u W(S_{yc})}\le L_c(y,u).            \tag{7}
$$

先在有限自由图抽奇边图，标出其完整奇边源分量和内部奇边 $\xi$。这份源分量包含在正整数源分量 $S_{yc}$ 中，且 $\sum_{ij\in\xi}(d_i+d_j)/6\le W(S_{yc})$。逐边削弱后固定这份旧记录，其内部附加因子恰为 $\exp[-u\sum_{ij\in\xi}(d_i+d_j)/6]$，外部乘删掉奇分量后无源偶图的配分比。后者至少是未删全图的偶配分比，因为沿相同逐边削弱插值，偶图一条键为奇的概率随自由域扩大而不减。该概率在高温参数 $v$ 上等于 $v[G(i,j)-v]/(1-v^2)$，故此处的域比较是普通二点 GKS。以全图的偶配分比作归一得到 (7)；每条边的插值速度可依自身的 $d_i+d_j$。有限靶固定后耗尽即可。[完整奇分量记录与外部偶图比的原推导 NMT18–NMT19](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md)

等式 (1) 中在有限远端 $b$ 先作两次 (7)。由于 $W(C_y)\ge d_y$ 且 $W(C_y)\ge[W(S_{yo})+W(S_{yb})]/2$，有完全确定的上界

$$
 Q_o(K_o\cap A\ne\varnothing)\le\sum_{y\in A}G(o,y)d_y\,
  \limsup_{b\to\infty}\int_0^\infty
       e^{-t d_y/2}L_o(y,t/4)L_b(y,t/4)\,dt .                       \tag{8}
$$

其中 $G(y,b)/G(o,b)\to1$。保留的根因子使有限靶上积分统一可积，即使 $t\to\infty$ 时余图完全断开。两个二点比的乘积来自两份原有源电流的独立性。

## 球形靶的热长度上界

设 $r/2\le |x-o|_\infty\le 3r$，$1\le s\le r/16$，并设 $q(r)$ 于固定倍率局部可比；下述正则变化分支满足此条件。记 $L(\beta)$ 是 Simon–Lieb 边界和阈值 $1/4$ 的锐长度。对 $n\ge n_0$ 将 $\tanh(\beta_c J)$ 乘 $e^{-1/(3n)}$ 所得的均匀最近邻逆温度写为 $\beta_n$，其中 $J>0$ 为固定键强度。只用原单腿有

$$
 Q_o\{K_o\cap Q_s(x)\ne\varnothing\}
  \le Cq(r)\left[\frac{s^3}{n}
              +s^2\exp\!\left(-\frac{cs}{1+L(\beta_n)}\right)\right]. \tag{9}
$$

为证明它，令 $N=|K_o\cap Q_{3s}(x)|$。一访给 $E N\le C s^3q(r)$。当 $K_o$ 已访 $Q_s(x)$ 而 $N\le n$ 时，沿实际边接回在外面的 $o$，在 $Q_{2s}(x)$ 内至少有 $s$ 个不同真见证 $y$。逐个以 $G(o,y)$ 对这些见证作 Palm 计数。在对应两真源并图中，只保留从 $y$ 到 $o$ 的真实单色源分量。其在 $Q_s(y)\subset Q_{3s}(x)$ 至多有 $n$ 点。由指数 Markov 和 (7)，这个概率至多 $e L_o(y,1/n)$，其中 $d=\mathbf1_{Q_s(y)}$。

在该盒的内部键上，$H_{1/n}$ 恰有常温 $\beta_n<\beta_c$。在距 $y$ 至多 $s/2$ 的每个接力点，用 $\beta_n$ 的锐长度见证域作 Simon–Lieb 分解。域直径及过界一步至多 $C(1+L(\beta_n))$，其全套过界磁权之和至多 $1/4$。全部当前域和过界键保持在降温盒内，未分解的远腿上盖于原 $G(z,o)$。可做 $\lfloor c s/(1+L(\beta_n))\rfloor$ 次；对每个终点 $|z-y|\le s/2$，固定倍率比较给 $G(z,o)/G(y,o)\le C$。故 $L_o(y,1/n)\le C\exp[-cs/(1+L(\beta_n))]$。面积因子来自 $O(s^3)$ 个候选 $y$ 除以每份薄穿越至少 $s$ 个见证。再对 $N>n$ 用均值上盖，即得 (9)。这项温度输入在冻结红图以前已经确定。[锐长度的局部见证及 Simon–Lieb 迭代](https://arxiv.org/html/2404.05700v2#S1)

特别地，若 $q(r)=r^{-p}\ell(r)$，$1<p\le3/2$，可固定 $9/7<p'<p$，写 $a=p'^2/(3-p')$。这次不假设磁化高斯。临界 $G(z)\le C(1+|z|)^{-p'}$ 的原热界给 $L(\beta_c-t)\le C t^{-1/a}$；$\beta_c-\beta_n\asymp1/n$。在 (9) 取 $n$ 为 $(s/[C_0\log(2+s)])^a$ 量级，$C_0$ 足够大。小尺度单独用一访。也可在同一组见证上单用确定性至少 $s$ 个点的代价。于是

$$
 Q_o\{K_o\cap Q_s(x)\ne\varnothing\}\le C q(r)\,
      w_a(s),\qquad w_a(s)=\min\{s^2,\ s^{3-a}[\log(2+s)]^a\}.     \tag{10}
$$

当 $p>(\sqrt{13}-1)/2$ 时可令 $a>1$，从而对球形靶严格改进面积费用。$p=3/2$ 时，对任一 $\epsilon>0$ 可取 $w_a(s)\le C_\epsilon s^{3/2+\epsilon}$。普通磁容量在这条正则变化分支为 $s^{p+o(1)}$。对任意冻结的壳目标用 (10) 作覆盖，并写 $\mathcal H_{a,r}(A)=\inf\sum_i w_a(s_i)$，其中覆盖 $A$ 的整数格盒满足 $1\le s_i\le r/16$ 且盒心在所指固定余量壳。则

$$
 \sum_{j\ge1}q(2^j)\mathcal H_{a,2^j}(\Gamma\cap A_j(o))=\infty
                             \quad\text{对几乎每条实际红轨迹}.      \tag{11}
$$

可逐壳取 (2) 与上述覆盖费用的较小者，所得 Wiener 和亦发散。该盖价由冻结的路径直接计算；在一般 $1<p<3/2$ 时还大于普通磁容量可能要付的代价。[由临界空间包络支付亚临界锐长度 (3)–(7)](critical-field-alternative.md)

## 逐步增加探测强度，去掉球上界的对数

在上一节的温度条件下，任意有限靶 $A$ 和任意 $s\ge1$ 的实际格距增厚 $A^{+s}=A+Q_s$ 满足下式。设所有点到 $o$ 的距离在 $[r/2,3r]$，且 $s\le cr$。则

$$
 Q_o(K_o\cap A\ne\varnothing)
     \le C q(r)\,s^{-a}|A^{+s}|,\qquad
 Q_o(K_o\cap Q_s(x)\ne\varnothing)
     \le C q(r)\min\{s^2,s^{3-a}\}.                               \tag{12}
$$

因此 (11) 中的 $w_a(s)$ 可在每个格尺度换成 $\min\{s^2,s^{3-a}\}$。式 (12) 第一项也允许一次处理距离很近的一组分支，它们的格距增厚在交叠处只计一次。

写 $N_D=|K_o\cap D|$ 和 $F_D(t)=E[1-e^{-tN_D}]$。若 $D'\subset D$，逐记录有

$$
 F_{D'}(2t)-F_D(t)
    \le 2tE[N_{D'}e^{-t N_D}]
    \le 2t\sum_{y\in D'}G_{H_{t,D}}(y,o),                          \tag{13}
$$

其中 $H_{t,D}$ 是 (7) 取 $d=\mathbf1_D$ 的确定降温图。首式由 $e^{-v}-e^{-u}\le(u-v)_+ e^{-v}$ 得到。次式在每个 $y$ 以原 $G(o,y)$ 真换源，给定共点后的总簇含真实单色 $yo$ 分量，(7) 的分母正被一访系数消掉。因此使用 Simon–Lieb 尾界时无需额外的点态二点比下界。若 $D$ 包含每个 $y\in D'$ 的半径 $b$ 保护盒，按 (9) 的同一锐域迭代，上式至多

$$
  C t |D'|\max_{z\in D}G(o,z)\,
     \exp\!\left[-\frac{c b}{1+L(\beta(t))}\right],\qquad
 \tanh(\beta(t)J)=e^{-t/3}\tanh(\beta_cJ),                        \tag{14}
$$

这里要求迭代盒避开 $o$。设 $t_k=2^kt_0$，$m$ 为 $t_m\ge1$ 的首个整数。取各层格宽 $b_k=\lceil C_1(k+1)[1+L(\beta(t_k))]\rceil$，$0\le k<m$。令 $D_m=A$，依次向外取 $D_k=D_{k+1}+Q_{b_k}$。只要整个扩大区避开 $o$，(14) 的每步指数可由 $2^{-2k-2}$ 上盖。最后 $\mathbf1_{N_A>0}\le(1-e^{-1})^{-1}(1-e^{-t_mN_A})$，最初 $F_{D_0}(t_0)\le t_0 \sum_{D_0}G(o,z)$。故在任意轴向衰减分支，不代入任何热指数亦有

$$
 Q_o(K_o\cap A\ne\varnothing)
   \le C t_0 |A^{+b}|\max_{z\in A^{+b}}G(o,z),\qquad
 b=\sum_{k=0}^{m-1}\left\lceil C_1(k+1)[1+L(\beta(2^k t_0))]\right\rceil .
                                                                    \tag{15}
$$

对 $0<t\le1$，上节热界给 $1+L(\beta(t))\le C t^{-1/a}$。等比和 $\sum_{k\ge0}(k+1)2^{-k/a}<\infty$ 于是给 $b\le C' t_0^{-1/a}$。取 $t_0=(C''/s)^a$ 可使 $b\le s$；$s$ 小到 $t_0\ge1$ 时直接以一访求和即可。这样得到 (12)。从小概率的软读数逐次增到一次真实硬命中，前一级允许的保护层按后一级实际热长度缩小。总宽度没有按最冷一级的长度重复支付 $\log s$ 次。

实际热长度也给这种替换划出了界限。若 $q(s)=s^{-p}\ell(s)$、$1<p<3/2$，则每个先固定的 $v>0$ 均有

$$
       \frac{L(\beta_c-v/[s^3q(s)])}{s}\longrightarrow\infty .      \tag{16}
$$

因为 $d_{c,s}^2\asymp s^3\sum_{|z|\le s}G(z)^2\asymp s^6q(s)^2$，这个降温量在 $s$ 及任意固定倍 $Ms$ 都落在原热稳定定理的固定强度窗中。若一条子列 $L\le C_0 s$，选相距 $Ms$、各宽 $Ms/10$ 的两枚光滑体源，以 $Ms$ 规范它们。在冷态沿锐域迭代 $c M/C_0$ 次，终点距另一源仍为 $Ms$ 的固定正倍数，其二点可用临界 $Cq(Ms)$ 上盖。冷态跨源协方差至多是临界同尺度二点量纲的 $C e^{-c M/C_0}$ 倍，其中 $C,c$ 仅依两枚单位尺度的固定形状。临界的归一跨源协方差则有与 $M$ 无关的正下界。先把 $M$ 取成一个足够大的固定数再取子列极限，违反冷热两磁化的均方接近。由此得 (16)。球形靶若要仅靠 (15) 的体积因子达到普通磁容量，名义上的 $t_0$ 应至多为 $C/[s^3q(s)]$；(16) 表明其第一个实际热保护层已经比靶半径大任意倍。原共享清除仍可比降温界更强。(16) 检验的是热替代路径，不是对所求普通磁容量命中上界的否证。[原全空间的真实热稳定性 (1)](thermal-operator-weight.md)

## 普通容量以外只留下两个无源超额

对任一固定有限非空 $A$，以下两个实际远场系数都存在且相等：

$$
 V(A):=\lim_{|b|\to\infty}\frac{P_{00}(b\leftrightarrow A)}{G(0,b)^2}
      =\lim_{|o|\to\infty}\frac{Q_o(K_o\cap A\ne\varnothing)}{G(0,o)}
      =\sum_{y\in A}d_y E^{y\infty,y\infty}\frac1{W(C_y)} .       \tag{17}
$$

在第一项的同一双无源图中，$b\leftrightarrow A$ 指 $b$ 的正整数总分量真碰到 $A$。两份 $y\infty$ 是独立有源 IIC，总和的根分量仍记 $C_y$。最后的总量与任何严格正的 $d$ 无关。对双真空的命中分一单位后，给定 $b\leftrightarrow y$ 得到恰好两份独立 $yb$ 真源，其系数为 $G(b,y)^2$。固定 $A$ 后，原两有源 IIC 并图的唯一无限分量及有限闭分量见证使所有有关的成员指标收敛；固定平移的二点比趋一，得首式。再在 (1) 等式中将 $o$ 送远，用同一识别得第二个远场。故 $V$ 还随靶的包含单调，且对并集次可加。[同根并图的唯一无限分量与本地识别](current-ergodic-intersection.md)

取上文的普通平衡电荷 $e$，$c_A=\operatorname{cap}_G(A)$，并令 $g_e(u)=\sum_{y\in A}G(u,y)e_y$。则有直接以普通磁容量为主项的原蓝命中上界

$$
 \left|Q_o(K_o\cap A\ne\varnothing)-g_e(o)\right|
 \le\sqrt{\left[P_{00}(o\leftrightarrow A)-g_e(o)^2/c_A\right]
              \left[V(A)-c_A\right]}.                              \tag{18}
$$

两个方括号都非负。$A$ 在 $r$ 壳时首项 $g_e(o)\le q(r)c_A$。特别 $V(A)=c_A$ 时原磁命中等于 $g_e(o)$，无需取远壳近似。一般情形可以直接用双无源图的有限起点接通率及其远场系数测量两个超额。

为证，在一张双无源图中揭出所有碰 $A$ 的分量，删后余图为 $J$。把删端点处的二点取零，写 $D_A=G-E_{00}G_J$。按任意顺序一个个揭 $A$ 中的点。给定当前余图 $J'$，在尚存的 $y$ 揭其分量时，二点 $u,v$ 的条件平均损失恰为 $G_{J'}(u,y)G_{J'}(y,v)$，已删点贡献零。此式来自一次源加真空的精确一访。把列向量的外积逐步求和，得 $D_A$ 是半正定核，且逐 $u,v$ 有 $D_A(u,v)=G(u,v)P^{uv,0}(K\cap A\ne\varnothing)$。对角特别给 $D_A(u,u)=P_{00}(u\leftrightarrow A)$。又因 $J$ 删掉全部 $A$，$D_A e=Ge$、$e^\mathsf T D_A e=c_A$，所以 $D_A-g_e\otimes g_e/c_A$ 半正定。取 $o,b$ 的二阶主子式、除以 $G(o,b)$ 并送 $b$ 至无穷，用 (17) 即证 (18)。这次不涉及普通协方差逆矩阵的非对角符号，也允许平衡电荷只支撑在 $A$ 的一部分。

因此针对 $A_j=\Gamma\cap A_j(o)$，若普通 Wiener 和有限，则必须有

$$
 \sum_{j:A_j\ne\varnothing}
  \sqrt{\left[P_{00}(o\leftrightarrow A_j)-g_{e_j}(o)^2/c_j\right]
                  [V(A_j)-c_j]}=\infty                              \tag{19}
$$

于几乎每条这样的原红轨迹，其中 $c_j=\operatorname{cap}_G(A_j)$。这是普通容量路线余下的一项原图必要条件，空靶不计。还未证明该超额在所需格壳上可由 $q(2^j)c_j$ 统一支付。
