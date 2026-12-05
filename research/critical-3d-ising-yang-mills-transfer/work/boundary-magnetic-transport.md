# 普通大根出边的磁行和与随机删键

在三维最近邻临界自由态，设轴向两点有双侧包络 $q(r)\asymp r^{-3/2}[\log(2+r)]^\alpha$，$\alpha\ge0$。取普通双无源原点簇 $C$，$u_R=\sum_{Q_R}G(0,x)$、$h_R=u_R/R^3$、$J_R=u_Rh_R$、$B_R=\sum_{Q_R}G(0,x)^2$。每个充分大的 $R$，至少 $ch_R$ 的普通报告上，$|C|\asymp u_R$、$C\subset Q_{LR}$，$L$ 固定。这些报告有两个可分别核查的性质。将全部出边以任意共同概率独立保留，按端口数除以最大磁行和预付的额度至多为 $O(u_R/B_R)$。在原图从一枚出边的内端抽远磁源，完整磁根以正常数概率确实使用 $cB_R$ 枚不同的奇出边。另一方面，在真正支付两远窗损失的两源分离律，可以只按仍有未配奇端的出边付费。这份分离律中的实际费用仍可低于单源读数。[普通大根的软降键估计 (3)、(6)–(7)](ordinary-mass-magnetic-damage.md)

## 同一批普通大根的整张出边表

在距原点 $\Theta(R)$ 的固定比例立方 $W$ 中，取
$$
 P=\{i\in C\cap W:i+e_1\notin C\},\qquad
 r_i=\sum_{k\in P}G(i,k),\quad S=\sum_{i\in P}r_i .
$$
每个 $i\in P$ 配一枚实际格键 $f_i=(i,i+e_1)$。有常数 $c,C',L>0$，使至少 $ch_R$ 的普通报告同时满足
$$
 c u_R\le |P|\le |C|\le C'u_R,\qquad C\subset Q_{LR},\qquad
 S\ge c u_R B_R,\qquad \sum_{i\in P}r_i^2\le C'u_R B_R^2 .         \tag{1}
$$
证明先固定 $i,k\in W$，二者相距大于一枚固定小盒的两倍。原三站同簇率介于 $G(0,i)G(i,k)G(k,0)$ 与其两倍之间。在条件 $0,i,k$ 同簇的律中，分别在包住 $i,i+e_1$ 和 $k,k+e_1$ 的不交小盒，令 $i+e_1,k+e_1$ 孤立。每盒删去该站后仍连通。对每色先在其余站配好给定边界奇性，再给第一色的一棵生成树加两单位，使所有其余站和边界相通。此完成保住所有可行的原同簇报告的三个标签，条件概率有固定下盖，两盒可依次操作。因此 $P_{00}(i,k\in P)\ge c h_R^2G(i,k)$。取内缩的 $i$ 窗并将 $k$ 求到固定比例半径，丢去有界距离只减去有界行和，而 $B_R$ 发散。故 $E S\ge c J_R B_R$。[三站下盖及多站单圈上盖 (1)、(3)](../../critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md) · [条件有限盒手术 (8)](ordinary-mass-magnetic-damage.md)

上盖 $E S^2$ 时，将四个表标及原点计为五个形式槽，用五站同簇的 Hamilton 圈上盖。去掉两条原点腿，各至多 $C h_R$，余下是 $W$ 内四站的三步链乘指定的两条配对腿。其总和至多 $C R^3 u_R B_R^2$。若配对是链首、尾两条边，各重边付 $C B_R$，中间一腿付 $C u_R$。若两对交叉，分别对两个链端用 Cauchy–Schwarz，各付 $C B_R$，中间边独立求和。若外对包住内对，先积掉一个链端付 $C B_R$，再积掉另一端付 $C u_R$，剩下的重边付 $C B_R$。所有行和只用固定倍盒。于是 $E S^2\le C h_Ru_R^2 B_R^2$。类似地，$\sum_i r_i^2$ 的四标上盖去掉两条原点腿后，是三个窗站的二步链乘 $G(i,k)G(i,l)$。两条重边或一条重边加一次 Cauchy–Schwarz 都给 $C R^3 B_R^2$，故 $E\sum_i r_i^2\le C J_R B_R^2$。单圈上盖容许物理站重合。

$S>0$ 要求原点簇抵达 $W$，原率至多 $C h_R$。在这个事件上用前述一、二矩，舍去 $S<c_1u_R B_R$ 的报告仍有 $c_2 h_R$ 的概率。用 Markov 截去过大的 $\sum r_i^2$，$S^2\le |P|\sum r_i^2$ 就逼出表长下盖。由原体量尾和六面一臂上盖，再取大固定的 $C',L$ 即得 (1)。[普通全格体量尾 (7)](ordinary-vacuum-mass-spectrum.md) · [真空根的六面上盖](critical-vacuum-root-radius.md)

## 独立稀释及原有源分量的重复经过

固定 (1) 中一份根。每枚真实出边配独立均匀数，取小于 $p$ 的全部出边。记其数为 $N_p$，$D_p$ 为保留表的最大内端磁行和，按出边计重；空表的比值置零。在指定方向的子表，写 $S_p=\sum_{i,k\in P}\mathbf1_{f_i,f_k\text{ 保留}}G(i,k)$、$N=|P|$。独立性给
$$
 E S_p=pN+p^2(S-N)\asymp pN(1+pB_R),\qquad
 \operatorname{Var}S_p\le C N(p+p^2 B_R+p^3 B_R^2).               \tag{2}
$$
上式用 (1) 和 $S\le\sqrt{N\sum r_i^2}$。方差中两对不同指标只有共享一端才发生关联，共享一端项付 $p^3\sum r_i^2$；两端相同或含对角的项由 $G^2\le G$ 及 $S$ 支付。全部出边至多 $6|C|$，其稀释数满足普通二项尾界。对 $p\ge B_R^{-1}$，$D_p\ge S_p/N_p$，而 (2) 的相对方差为 $O((pu_R)^{-1})$。取以 $B_R^{-1}$ 开始的二倍网格，用 $S_p,N_p$ 的单调性填充网格之间的 $p$。网格失败率之和为 $O(B_R/u_R)$ 加趋零的二项尾。当 $p<B_R^{-1}$ 时，只需 $D_p\ge1$ 或表为空，并用 $N_{1/B_R}$。故对同一份独立均匀数，以趋一概率有
$$
                 \sup_{0\le p\le1}\frac{N_p}{D_p}
                         \le C\frac{u_R}{B_R}.                       \tag{3}
$$
在这些普通大根上，即使看到稀释结果才选共同阈值，原表长与行和提供的归一额度 $h_R N_p/D_p$ 也至多为 $C J_R/B_R$。

还有一个原格非条件热试验。固定该 $C$，在 $P$ 中匀选 $i$，按 $G(i,a)$ 从预定远窗 $A$ 取 $a$，再在原图取一份 $ia$ 源和独立真空。记完整源分量为 $K$。数满足以下条件的不同 $k\in P\setminus\{i\}$，所得为 $Z$。要求 $k\in K$ 且第一色在 $k$ 恰有两条奇邻边，一条是 $f_k$，另一条连到 $C$ 内的一站。则
$$
                   E Z\ge c B_R,\qquad E Z^2\le C B_R^2,
                   \qquad \Pr(Z\ge c' B_R)\ge c'.                    \tag{4}
$$
实际一访为 $G(i,k)G(k,A)/G(i,A)\asymp G(i,k)$。因 $|C|>1$，可先选 $k$ 的一个 $C$ 内邻点 $k_0$。在 $k$ 周围固定小立方上先避开 $k$ 完成两色余奇性；第一色若有原源在盒内，该源也要配入。$k$ 不是原源。取一条经过 $f_k,kk_0$ 的固定简单格圈，在第一色沿圈各添一单位。两键不共线时可用方格，共线时可用长六的矩形。再沿小盒的一棵生成树给第一色各边添两单位。若 $k\in K$ 原本可行，保存盒外记录后，新的树连接全部实入口、$k$ 及可能在盒内的起点，故 $k$ 仍在 $K$。在 $k$ 恰留下所需两个奇位。给定盒外的可行余源只有有限种，局部每个指定重数一致有界，这份完成有固定正条件率。求和并对 $i$ 平均即给首式；丢 $k=i$ 只损常数。用完整磁根的二访链上盖，次式的非对角项至多
$$
 \frac C{N}\sum_{i,k,l\in P}
       [G(i,k)G(k,l)+G(i,l)G(l,k)]\le \frac{2C}{N}\sum_{k\in P}r_k^2 .
$$
二矩比较证得 (4)。因此在一枚未改温长源的真实整数报告中，这批边连同实际奇位一起出现。独立 $p$ 稀释后，条件于 $Z\ge c' B_R$，这些键的保留数是 $\mathrm{Bin}(Z,p)$；$pB_R\to\infty$ 时至少 $c'pB_R/2$ 枚以趋一概率留存。这个实验没有要求另一枚远源同时与它保持分离。[完整根的实际一访与多访链](../../critical-3d-ising-lorentzian/work/conditional-arc-scale.md)

## 在真实分离热权中按奇端付费

先固定任意有限零场铁磁图、一个待删站集 $C$、两枚非负且在 $C$ 外的磁窗 $A,B$，以及任意出边表 $P'\subset\partial_E C$。为简化记号，$P'$ 的耦合均为 $\beta$。令 $T_{e,H}=\operatorname{Cov}_H(\sigma_i\sigma_j,AB)$，$e=ij$。将它写成两种有源配对 $ia,jb$ 及 $ib,ja$ 的真实分离磁权之和，外端按窗权求和。每种配对的分母均为全图零场电流配分平方。除以 $T_{e,H}$ 得分离概率律 $\mathsf S_e$，零热权的边略去。给一份 $\mathsf S_e$ 报告，只揭两个不同的有源总分量，其站并记为 $U$；保留两色在其中的全部整数。计费边 $e$ 的两个端在不同分量，故其整数都为零。

对 $F\subset P'\setminus\{e\}$ 令 $D=H-F$。记 $\eta_c$ 为第 $c$ 色在 $U$ 内的真奇边。对每个有固定 $F$ 的删图有
$$
 T_{e,D}\ge T_{e,H}\,
 \mathsf S_e\{\partial(\eta_1\cap F)=\partial(\eta_2\cap F)=\varnothing\}.
                                                                        \tag{5}
$$
为证，把只取 $F$ 的无源图和 $D$ 置于相同站集；孤站在配分中按归一先验计。每色在 $D$ 中取原有源，另在 $F$ 中独立取真空。要求增广后的两个有源总分量仍分离，比只在 $D$ 中分离更严，其未归一磁量至多 $T_{e,D}$。固定从原 $H$ 取得的两个完整有源分量的内部整数及全部出边零。在 (5) 的条件上，每色内部的 $F$ 限制能作为无源整数，全部原源留给 $D$ 限制。这两部分的划分逐键唯一，允许 $F$ 中有未使用键、正偶重数，以及每色分别闭合的若干奇圈。

设 $Z_L$ 为图 $L$ 的零场电流配分，$L-U$ 删除所有触 $U$ 的键及 $U$ 中的站。新旧试验中同一份内部记录的权比为
$$
 \left(\frac{Z_H}{Z_D Z_F}
          \frac{Z_{D-U} Z_{F-U}}{Z_{H-U}}\right)^2\ge1,qquad
 \frac{Z_H}{Z_D Z_F}=\sum_T G_D(T)G_F(T).                            \tag{6}
$$
$G_L(T)$ 是有限偶集的自旋积期望，空集项为一；公式把全图真空按 $F$ 上源集分解。删除 $U$ 后的同一正和只含外部源集，且每个余项由 GKS 至多为原项。内部单位权的乘积完全抵消。由此可在增广试验中对所有可行分离报告求和，得 (5)。两色的余奇端须**各自**在 $U$ 内消尽，只靠两色相互抵消不能使用 (6)。

为 $P'$ 各边独立掷连续均匀数 $s_f$，按号从小到大一次删一键。轮到 $e$ 以前已删的集合为 $F_e=\{f\in P':s_f<s_e\}$。当前图 $D$ 删除 $e$ 的实际磁损是 $\tanh\beta\,T_{e,D}/[1-\tanh\beta\,G_D(i,j)]$，由单边展开得出。最终再删整个 $C$ 只会增加损失。于是
$$
 \begin{split}
 \Delta_CG(A,B)&\ge \tanh\beta\sum_{e\in P'}T_{e,H}\,
  E_{\mathsf S_e}\Pr_s\{\partial(\eta_1\cap F_e)
                     =\partial(\eta_2\cap F_e)=\varnothing\}\\
 &\ge \tanh\beta\sum_{e\in P'}T_{e,H}\,
       E_{\mathsf S_e}\frac1{1+|P'\cap(\eta_1\cup\eta_2)|}.
 \end{split}                                                          \tag{7}
$$
末式只取 $e$ 排在两个实际根内全部有关奇键之前的次序。首式还保留前缀之内各色均为偶图的次序。对 (1) 所用的同向边表，这张图是森林，首式的偶性等价于前缀中两色均无有关奇键；对全部出边可有闭圈。即使取全部出边，(4) 每一处 $k$ 在第一色的出键奇图中度数恰为一；若使用该色的相同完整记录，含 $f_k$ 的前缀不可能在 $k$ 消掉这个奇端。

有限窗及有限出边表的式子可先在有限自由宿主证明，再作自由耗尽。原普通根几乎必有限，可先限制其半径；前两节的事件再由所给六面和体量上盖截断。(3)–(4) 限制独立稀释与未加分离条件的单源试验。(7) 中采样的是两条真远源已经分离的热权，其逆费用仍有可能高于 $1/B_R$。能否从近处的两个实出孔端在这份热权上取得足够多的低费用报告，直接决定这项删键估计能否超过原有的 $J_R/B_R$ 量级。

## 全格任意真孔的容量与实际远窗损失

对上述双侧包络，全格参照 $C_*=F(\mathcal L)$ 是同一零横动量磁谱确定的暂态 Markov 过程的 Green 核，$\operatorname{cap}_*$ 指**此参照**对实际格站集的容量。原自旋二点 $G$ 与 $C_*$ 有矩阵序 $G\succeq c C_*$，且在远格距逐项可比。下面用参照的平衡势来上盖实际损失；无需把 $G^{-1}$ 认作 Markov 生成元。取非负固定紧支撑光滑磁窗 $f_R=(R^3u_R)^{-1/2} f(\cdot/R)$，原方差 $\asymp1$。均匀于整格上任意有限站集 $K$，
$$
       0\le \Delta_KG(f_R,f_R)
                       \le C_f h_R\operatorname{cap}_*(K).            \tag{8}
$$
起点是确定删孔的真实方差上盖 $g_K^{\mathsf T}G_{KK}^{-1}g_K$，$g=G f_R$，它来自正场协方差矩阵序及逐站 Schur 补。于是只需在 $K$ 上延拓这份**原**磁势，再由 $G\succeq c C_*$ 用参照的 Dirichlet 能量上盖所需代价。[原格比较与固定盒试探 (7)](magnetic-shell-equilibrium-charge.md#从平衡荷到真实删域方差)

为使常数与 $K$ 的直径无关，以磁窗为心取一枚 $O(R)$ 核心和半径 $s_j=2^jR$ 的各倍径环，作光滑单位分割 $\eta_j$，各自在固定扩环内有界重叠，$\|\nabla\eta_j\|_\infty\le C/s_j$。置 $a=g/\sqrt{h_R}$、$a_j=\eta_j a$。在核心有 $|a|+R|\nabla a|\le C_f$；在外部第 $j$ 环（包括一格缓冲）有 $|a|+R|\nabla a|\le C_f h_{s_j}/h_R$。这里的差分移到光滑源 $f_R$ 上，再用原两点双侧包络；邻近核心的固定几环仍可用全格上盖。每个 $a_j$ 的零延拓因而有相应的全格振幅与 Lipschitz 上界。令 $b_j$ 是 $K_j=K\cap\operatorname{supp}\eta_j$ 在中心盒 $Q_{c_0s_j}$ 内的平衡势，盒外取零。$c_0$ 用同一充分大的常数，空集取零。杀死后 Green 在 $K_j^2$ 上逐项至少有全格的一半，因为首次到盒外所损的核至多 $\sup_{|x|\ge(c_0-C)s_j} C_*(x)$，此数至多是 $|x|\le C s_j$ 上极小值的一半。对正单位荷作最小能量及盒内 Green 的行和比较，得
$$
 \mathcal E_*(b_j)\le 2\operatorname{cap}_*(K),\qquad
 \|b_j\|_2^2\le C u_{s_j}\mathcal E_*(b_j).
$$
参照格跳率在截距 $R$ 的二阶矩 $\sum_z j_*(z)\min(1,|z|^2/R^2)$ 至多为 $C/u_R$，由从属前格游走的截断二矩及 Bernstein 表示。对 $a_jb_j$ 作乘积差分，再用能量范数的三角不等式。延拓 $\sqrt{h_R}\sum_j a_jb_j$ 在 $K$ 上恰为 $g$，其能量平方根至多为
$$
 C_f\sqrt{h_R\operatorname{cap}_*(K)}
 \left[1+\sum_{j\ge0}
       \frac{h_{2^jR}}{h_R}\sqrt{1+\frac{u_{2^jR}}{u_R}}\right].
$$
双侧对数包络使括号一致有界，例如任意小固定 $\epsilon>0$ 时其第 $j$ 项至多 $C_\epsilon 2^{(-3/4+\epsilon)j}$。这就证得 (8)，可在 $K$ 看完后逐报告应用。盒指标窗的原损失由逐对 GKS 用覆盖它的同尺度平滑平台上盖，故除以原盒方差也有同一规范。

## 真实磁损选根的对数量级

写 $s=\log(2+R)$。令 $\mathcal E_v=\{v u_R\le M<2v u_R\}$、$M=|C_0|$。对每个固定 $A_0>1$，以下估计在 $s^{-A_0}/2\le v\le 2s^{A_0}$ 一致。普通体量上盖 $\Pr(\mathcal E_v)\le C_{A_0}h_R/v$ 来自 $P(M\ge n)\lesssim [\log(2+n)]^{2\alpha}/n$。记 $e_C$ 为整簇的参照平衡荷、$U_C(0)=\sum_{z\in C}C_*(0,z)$。则
$$
 \begin{split}
 P_{00}\{\mathcal E_v,\ U_C(0)<c B_R/\log(2+s)\}
      &\le C_{A_0}\frac{h_R}{v}\frac{\log(2+s)}s,\\
 E_{00}[\mathbf1_{\mathcal E_v}\operatorname{cap}_*(C)]
      &\le C_{A_0}J_R\log(2+s)(B_R^{-1}+s^{-1}).                    \tag{9}
 \end{split}
$$
给出质量带常数的依赖。给定 $\mathcal E_v$，在整根匀选一枚伙伴 $y$；下述费用均在未条件普通律中。对 $|y|<R s^{-D}$，用 $1/M\le 1/(v u_R)$、Cauchy–Schwarz 及真空三访二矩，费用至多 $C h_R v^{-3/2}s^{-3D/4}$。对 $|y|>R s^D$，六面上盖给 $C h_R s^{-3D/2}$。选固定 $D$ 足够大，使这两笔在所用全部 $v$ 上都至多 $h_R/(vs)$。在余环上，对每个 $y$ 给 $0,y$ 同簇后按两份 $0y$ 真源计算。壳势低尾为 $C/s$，统一于这枚 $D$ 所选的两端。具体先在 $0y+\varnothing$ 根上，利用实际两访中系数各为一的两个磁次序，使远隔各倍径壳的相对协方差按壳距可和；再以 $C\log(2+s)/B_R$ 的真实软针将低尾送到两份 $0y$ 源。中间环的 $\sum_y G(0,y)^2$ 至多 $C_D J_R\log(2+s)$，再除 $v u_R$ 正得 (9) 首式。[壳势的方差、真实软钟及原站重标 (2)–(5)](magnetic-shell-equilibrium-charge.md#在普通未标根上控制低势站)

$\mathcal E_v$ 对同一整簇的各锚相同，故质量输运给 $E[\mathbf1_{\mathcal E_v}e_C(0)U_C(0)]=P(\mathcal E_v)$，且 $E[\mathbf1_{\mathcal E_v}\operatorname{cap}_*(C)]=E[\mathbf1_{\mathcal E_v}M e_C(0)]$。第一式在高势记录上估 $e_C(0)$，低势记录只用 $e_C(0)\le 1/C_*(0,0)$。再在第二式用 $M\le2v u_R$，恰好消去首式中的 $1/v$，得到 (9) 次式。这个步长容许逐倍程覆盖所有对数幂体量。

取母窗 $Y=\sum_{Q_R}\sigma_i$，$F_x=G(x,Y)\asymp u_R$，$V=G(Y,Y)\asymp R^3u_R$。先以 $F_x/V$ 选锚 $x$，再按 $\Delta_{C_x}G(Y,Y)/F_x^2$ 选根，记联合律为 $\nu_R$。由 (8)，任一质量带的 $\nu_R$ 权至多是 (9) 次式的固定倍数；$Vh_R/F_x^2\asymp1$。对 $s^{-A_0}u_R\le M<s^{A_0}u_R$ 只需 $O_{A_0}(\log(2+s))$ 枚带。其余大于上端的普通率至多 $C h_R s^{-A_0}$，实际方差损至多 $V$。

合计低势事件还可一起去掉伙伴标记，省去一份迭代对数。置 $w=s^{-A_0}$、$b=s^{A_0}$、$E=\{wu_R\le M<bu_R\}$。先将 $M$ 保留在 (9) 的质量输运中。高势项用 $E[M\mathbf1_E e_C(0)U_C(0)]=E[M\mathbf1_E]\le C_{A_0}J_R\log(2+s)$，后一个量由体量尾沿全带积分。低势项有 $E[M\mathbf1_{E \cap\{U_C(0)<cB_R/\log(2+s)\}}]=\sum_y P_{00}(y\in C,E,U_C(0)<cB_R/\log(2+s))$。近端 $|y|<R s^{-D}$ 只收 $C J_R w^{-1/2}s^{-3D/4}$，远端 $|y|>Rs^D$ 只收 $C b J_Rs^{-3D/2}$，内环用 (9) 首式证明中的两同源低尾，对所有体量只求一次 $\sum_y G(0,y)^2$，共付 $C_{A_0}J_R\log(2+s)/s$。取大 $D$，加上 $M\ge b u_R$ 的普通率及损失的平凡上盖，即有
$$
 \nu_R\{M\ge s^{-A_0}u_R\}
       \le C_{A_0}\{J_R([\log(2+s)]^2/B_R+\log(2+s)/s)+s^{-A_0}\}.
                                                                         \tag{10}
$$
只要 $0\le\alpha<1/2$，右端为 $s^{-(1-2\alpha)+o(1)}$。要从 (10) 返回原四点，可保留任意固定阶的占站矩。令
$$
 L_x(C)=\frac{F_x}{V}\sum_{z\in C\cap Q_R}\frac1{G(x,z)} .
$$
原两源换色给 $d_R^\square/2\le E_{\nu_R} L_x(C)$。又 $L_x\le C |C\cap Q_R|/u_R$。在给定 $x$ 的 $\nu_R$ 律中，对所有固定整数 $m\ge2$ 有 $E_{\nu_x}L_x^m\le C_m$。确实密度至多 $C/h_R$，而普通 $00$ 的 $m+1$ 标单圈上盖给
$$
 E_{00}|C_x\cap Q_R|^m\le C_m(T^{m+1})_{xx}
                    \le C_m h_R u_R^m,\qquad T=G|_{Q_R\times Q_R}.
$$
第二步只用 $T\succeq0$、$\|T\|\le C u_R$ 及 $(T^3)_{xx}\le C h_Ru_R^2$。最后一个三腿环由 Young 上盖为 $\|G\,\mathbf1_{Q_{4R}}\|_{3/2}^3$，双侧包络给出了所列量级。于是 $M<s^{-A_0}u_R$ 时直接用 $L_x\le Cs^{-A_0}$，在余事件应用 Hölder。对每个固定 $m$、$A_0>1$ 得
$$
 d_R^\square\le C_{m,A_0}\left\{s^{-A_0}
    +\big[J_R([\log(2+s)]^2/B_R+\log(2+s)/s)+s^{-A_0}\big]^{1-1/m}\right\}.
                                                                         \tag{11}
$$
令 $R$ 先趋无穷，再让固定 $m$ 任意大，给 $\limsup \log d_R^\square/\log\log R\le -(1-2\alpha)$。这里的簇是整格真实整数分量；即使接回两端的极少数格站携带全部最优荷，(9) 也已经把其真正费用计入。[原相遇、磁损选根及占站 (2)–(4)](critical-vacuum-root-radius.md#有限图中的方差损和实际占站) · [普通真空多标单圈 (3)](../../critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md#用一条圈控制同一分量的多点访问)

对 $0\le\alpha<1/14$，(11) 的上指数 $-(1-2\alpha)$ 已严格低于临界反射逐半径的下指数 $-12\alpha$。对全部 $0\le\alpha<1/10$，(11) 先给 $d_R^\square\to0$，故原向后纪录下盖可用，在同一列有 $d_R^\square\log(e/d_R^\square)\ge s^{-8\alpha-o(1)}$；同样发生严格矛盾。因而原三维临界轴向二点**不可能在所有充分大半径有 $r^{-3/2}(\log r)^\alpha$ 的双侧包络，若 $0\le\alpha<1/10$**。在 $1/10\le\alpha<1/2$，本支所得的是该包络若成立则全部场子列高斯。真实两点仍可能偏离这些双侧历史；两个指数相等的边界 $\alpha=1/10$ 不能由所列对数幂直接排除。[原格临界反射的逐半径及纪录下盖 (2)](critical-reflection-magnetic-excess.md)
