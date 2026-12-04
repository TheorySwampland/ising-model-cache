# 原本色根的磁容量上盖与镜面命中的一次计数

在三维最近邻精确临界零场自由态，记 $G$ 为两点，$u_R=\sum_{Q_R}G$、$B_R=\sum_{Q_R}G^2$、$h_R=u_R/R^3$、$J_R=u_R h_R$。取固定非负光滑宽窗 $f=f_R$，$V=G(f,f)\asymp R^3u_R$，$F=Gf$、$d_R=-\kappa_4(M_f)/V^2$。按 $f_a f_b G(a,b)/V$ 取两体端，$S$ 是该份有源整数电流的完整**本色**根，$K$ 是补一份独立全图真空后的完整根。下面先在有限自由图保留全部整数和重合标签，需要齐次估计时对固定 $R$ 作自由耗尽。以 $W\subset U$ 表两个固定倍 $R$ 的盒，$W$ 周围有宽 $cR$ 的完整缓冲留在 $U$。

## 覆盖一枚本色根已经花掉整个平方泡

对非负荷的普通磁容量，取约定
$$
 \operatorname{Cap}_G(T)=
 \sup_{\substack{\mu\ge0,\ {\rm supp}\,\mu\subset T\\ \mu\ne0}}
   \frac{\mu(1)^2}{\sum_{z,w}\mu_zG(z,w)\mu_w},\qquad
 \operatorname{Cap}_G(\varnothing)=0 .
$$
在每个尺度及每个固定窗倍数上，无须任何高斯假设，有
$$
  E_S\operatorname{Cap}_G(S\cap W)\le C\,\frac{u_R}{B_R},\qquad
  \Pr_S\{h_R\operatorname{Cap}_G(S\cap W)\ge a\}
                  \le \frac C a\,\frac{J_R}{B_R},\quad a>0 .         \tag{1}
$$
期望是未经标点偏置的普通有源色。关键是其真实续流已经为容量的每一个单位在空间中支付 $B_R$ 个覆盖站。

具体地，先冻结 $S$、内部整数及向外零边，令 $m_x(S)=\Pr(x\in K\mid S)$。另抽与它无关的全图双真空，$C_x$ 为含 $x$ 的分量，孤点亦计。写 $p_T(x)=\Pr^{00}(C_x\cap T\ne\varnothing)$。有限图的归一比较是 $m_x(S)\le p_S(x)\le 2m_x(S)$：在 $D=H-S$ 的两色真空揭出 $x$ 的簇 $C$，一次恢复全图的避免权给 $E\theta_C$、两次恢复为 $E\theta_C^2$，其中 $\theta_C=Z_{H-C}Z_D/(Z_H Z_{D-C})\in[0,1]$。$x\in S$ 时两项均为一。[完整分量的条件密度 (6a)](annular-contact-density.md#冻结本色根后的一张真实条件方差预算)

双真空的三站界是
$$
 G(x,z)G(z,w)G(w,x)\ \le\
 \Pr^{00}(x,z,w\text{ 同簇})\
 \le 2G(x,z)G(z,w)G(w,x).                                           \tag{2}
$$
可从同一删除报告推得两个方向。在 $x,z$ 处换源后，两份 $xz$ 源的总根避开 $w$ 的概率为 $E L^2$，其中 $L=G_{H-C_w}(x,z)/G(x,z)\in[0,1]$，$C_w$ 取自另一次双真空。只在一色加 $xz$ 源时，避免率为 $EL$。一次在 $w$ 的访问换源给 $G(x,z)(1-EL)=G(x,w)G(w,z)$。将 $1-L\le1-L^2\le2(1-L)$ 乘以双真空的 $xz$ 一访 $G(x,z)^2$ 即得。零分母用连通分量分开；重合标签仍保留，譬如 $w=z$ 时概率恰为 $G(x,z)^2$。[真空三站的换源下盖](../../critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md#三点的精确磁腿乘积下界)

给定 $S$ 后可任选 $T\subset S\cap W$，也可看过整根后再选 $\mu$。令 $Z_x=\sum_{z\in T}\mu_z\mathbf1_{\{z\in C_x\}}$。在无限自由态，每个 $z$ 的 $cR$ 邻域都在 $U$；固定倍径有 $B_{cR}\asymp B_R$。于是
$$
 \begin{aligned}
 \sum_{x\in U} E_{00} Z_x
     &=\sum_z\mu_z\sum_{x\in U}G(x,z)^2
       \ge c B_R\mu(1),\\
 \sum_{x\in U} E_{00} Z_x^2
     &\le2\sum_{z,w}\mu_z\mu_wG(z,w)
                              \sum_{x\in U}G(x,z)G(x,w)
       \le C B_R\sum_{z,w}\mu_zG(z,w)\mu_w .
 \end{aligned}
$$
最后一步对 $x$ 用 Cauchy–Schwarz 及 $B_{CR}\lesssim B_R$。再在格站计数与真空的乘积测度上对 $Z_x\mathbf1_{Z_x>0}$ 用一次 Cauchy–Schwarz，便有确定性的
$$
       B_R\operatorname{Cap}_G(T)
           \le C\sum_{x\in U}p_T(x)
           \le C'\sum_{x\in U}m_x(S).                                \tag{3}
$$
故优化荷、选子集均在平均 $S$ 以前完成。未偏置时 $E m_x(S)=F_x^2/V\le C h_R$，在 $U$ 求和只为 $C u_R$，得 (1)。若从有限图证明，先固定 $R$ 使有限个 $G$ 行及其平方行接近无限态；单色根和独立真空的有关标记可依原镜面逃逸估计截在大盒中，再撤截断。无需在穿孔余图中作反射。

因此若 $J_R/B_R\to0$，以固定概率在原本色根的固定倍窗内选非负单位荷、令其**无修正的 $G$ 自能**不超过 $C h_R$，在模型本身已不可能。[访胞容量判据 (1)–(2)](marginal-root-distribution.md#只在本色根访问的胞上求能量)一旦成立，就会在同一批本色样本上构成这种荷，故它所需的固定概率亦被 (1) 排除。$J_R/B_R$ 有正下界的子列已经由宽窗反泡定理闭合。在剩余端点，需改变用普通磁容量从一枚本色根向独立磁腿转移的步骤。这里没有上盖真实本色相遇概率：真实击中可以大幅超过用正荷二矩取得的下盖。[临界反泡下界 (2)](bubble-four-point-bound.md#从原临界格点到场子列)

上述限制也直接作用于远真空试验。若 $x$ 到已选 $T\subset S\cap W$ 各站的距离在 $[\eta R,CR]$，则 $G(x,z)\le C_\eta h_R$，由 MMS、壳质量及固定倍径比较。由 (2) 下盖，令 $\nu_z=\mu_zG(x,z)$，对每个非零的非负观测都有
$$
 \frac{(E Z_x)^2}{E Z_x^2}
   \le\frac{(\sum_z\nu_zG(x,z))^2}{\sum_{z,w}\nu_zG(z,w)\nu_w}
   \le C_\eta h_R^2\operatorname{Cap}_G(S\cap W).                   \tag{4}
$$
即使 $T,\mu$ 随 $S,x$ 分别取最优，在普通 $S$ 和独立确定的外窗 $x$ 律下，这个数除以期望所需的单站单位 $h_R$，仍至多 $C_\eta J_R/B_R$。允许全部记录先合并作一次二矩也不能绕过 (4)，因为总的一阶矩平方除以二阶矩至多是条件二矩比的平均；每个条件荷的总振幅也可任取。若后选记录使某些测试为空，就对它们计零。正荷二矩在远处的费用无法仅靠把原本色根放入紧管而改善。

## 第一次命中的精确归一及一条单源的回返

令 $X$ 为体积 $\asymp R^3$ 的确定宏观窗，$F_x\asymp u_R$ 于 $X$。$x$ 在 $X$ 均匀抽取，独立于原本色根。在每份 $(S,x)$ 报告中自由选择有限测试集 $T=T(S,x)\subset S\cap W$ 及次序；在 $\operatorname{dist}(x,S)\le\eta R$ 的记录上置空。$W,X$ 均在固定倍数工作盒中。记
$$
  N=|C_x\cap T|,\qquad M=E_{S,x,00}N=E_{S,x}\sum_{z\in T}G(x,z)^2,
  \qquad m=M/h_R .
$$
在 $M>0$ 时选择 $(S,x,z)$ 的根律，是将原 $(S,x)$ 对每个 $z\in T$ 乘 $G(x,z)^2/M$，再抽两份独立同端点 $xz$ 源的完整并图。由两点换源，该总图正是双真空条件 $z\in C_x$ 的真总图，$N$ 在此律中包含 $z$。于是
$$
  \frac{E_{S,x}p_T(x)}{h_R}=m\,E_\star(1/N),\qquad
             d_R\ \ge\ c_\eta [m E_\star(1/N)]^3 .                   \tag{5}
$$
首式将按 $N$ 的偏置准确撤去；次式由 $p_T\le2m_x(S)$ 及[原远标记预算 (9)](annular-contact-density.md#全格双真空的镜面费用与本色根的足迹)得到。原预算在每个 $\rho_x=F_x^2/V\asymp h_R$ 的固定正体积窗上均可照用，不要求 $f_x$ 本身非零。$q(2\eta R)\le C_\eta h_R$，故右端的均值单位为 $h_R$。这给一次命中而非平均交点数的充分条件。若 $E p_T(x)\ge c h_R$ 而 $J_R/B_R\to0$，则由 (4) 和总二矩比较，必有
$$
              E_\star N\ E_\star(1/N)\ \ge\ c_\eta B_R/J_R .         \tag{6}
$$
这里 $E_\star N=E N^2/M$。因此在同一真实的命中根律中，把倒数均值替换成均值的倒数，会漏掉必须达到发散倍数的份额。

只抽一份 $xz$ 源加一份同域真空也可检验这个差别。令 $T^-(z)$ 为早于 $z$ 的标点，$N_1^-$ 是这份单源的完整分量所访前驱数；$(S,x,z)$ 仍按同一 $G(x,z)^2/M$ 律选。对任意整数 $L\ge0$ 有
$$
 \Pr_{\star,1}(N_1^-\le L)
       \le C\sqrt{(L+1)\,\frac{E p_T(x)}{M}}
       \le C_\eta\sqrt{\frac{(L+1)d_R^{1/3}}{m}} .                  \tag{7}
$$
把顺序倒过来可对后继作同样检验。特别，当 $m\ge c>0$、有固定份额的 $(S,x,z)$ 与单源样本只产生有界次前驱访问时，原四点有正常数下界。

为证，对前驱各自独立以概率 $1-e^{-v}$ 插旗。在另一双真空中清除全部碰到旗站的分量，余图为 $D$，置 $L_D=G_D(x,z)/G(x,z)$，删掉磁端时置零。单源完整分量避开所有旗的概率为 $E L_D$，两份同端 $xz$ 源的总根避旗的概率为 $E L_D^2$，可逐个冻结旗站用相同的补域源配分比验证。因此对标记和点币用 Jensen，单源前驱数的 Laplace 变换的平方至多是真两源同端根律下的相应 Laplace 变换。对一份未偏置真空记录，给所访站按序编号，前驱访问数恰为 $0,\ldots,N-1$。将标记求和，后者的变换等于
$$
       \frac{E_{S,x,00}(1-e^{-vN})}{M(1-e^{-v})}
       \le\frac{E_{S,x}p_T(x)}{M(1-e^{-v})} .
$$
取 $v=1/(L+1)$ 得 (7)。比例 $m$ 和候选中间窗的大小均保留在式中，没有把远真空预算换成一份近端条件概率。[同一份真空清除与相同两端的两源读数](../../critical-3d-ising-lorentzian/work/vacuum-palm-occupation.md#同端点两份有源电流及两次独立真空增广)

这套试验有一项确实能供应标点的原尺度分支。取 $q(r)\asymp r^{-3/2}\ell(r)$、$\ell$ 正慢变，或直接要求下述远观察窗满足 $G(x,z)\asymp h_R$（对 $x\in X,z\in W$）及 $F_x\asymp u_R$。令 $\beta_-$ 使真实 $f$ 窗方差减半，$T_R=(1-\beta_-/\beta_c)u_R$。当原接通率未过固定门槛时，已有两线热比较使真实本色 $ff$ 迹以固定正概率在 $Q_{M_0R}$ 给出至少 $c u_R/T_R$ 枚不同站。还可让**整个**普通本色根 $S$ 留在 $Q_{M_1R}$：对源加真空使用六面镜像上盖，按 $f_af_bG(a,b)/V$ 求和后的逃出概率至多 $C R^3q(cM_1R)/u_R\le C'/M_1$，最后一步用滑动红外。先取固定大 $M_1>M_0$，即保住热长事件的正份额。取 $X$ 为与 $Q_{M_1R}$ 相隔 $cR$ 的固定比例小窗，$W=Q_{M_0R}$。在保留事件外置空，保留事件内从同一实际路径依次选定标点，测量前已经得到 $m\gtrsim J_R/T_R$，只要取数与 $u_R/T_R$ 可比。[真实半温差与临界有序路的长度 (1)–(2)](../../critical-3d-ising-free-tangent/work/two-line-compulsory-contact.md) · [六面镜像与滑动红外](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md#两点的镜像费用)

若 $T_R=o(J_R)$，可贪心保留 $\lfloor c/h_R\rfloor$ 个两两格距超过 $l_R=\lfloor c'(J_R/T_R)^{1/3}\rfloor$ 的真站，每选一站至多抹去 $O((1+l_R)^3)$ 站，按它们原来的路径次序排列。此时 $m\asymp1$、$l_R\to\infty$。由 (7)，若原四点仍趋零，真正从远观察站到一个被选本色站的单源加真空分量，以概率趋一在该站**两侧次序中**各访问趋于无穷多个其它标点；这些点均已在 $l_R$ 邻域以外。若实际取回的根律有正常数份额未这样回返，(5)–(7) 就把它交给原磁窗。这个冷宽分支已支付同一枚紧本色根、接收侧的 宏观距离和一次命中强度。尚未取得有界回返的正份额。在 $T_R$ 大于 $J_R$ 的列，仅这一热长下盖还不足以保证 $m\gtrsim1$。

## 镜面探针保留任意指定的一批真实落点

对确定有限靶 $T$，令 $C(T)$ 为独立双真空所有触靶分量之并。矩阵
$$
 L_T(a,b)=G(a,b)\Pr^{ab,0}(K_{ab}\cap T\ne\varnothing)
         =G(a,b)-E_{00}G_{H-C(T)}(a,b)
$$
半正定，且 $L_T(x,x)=p_T(x)$。事实上，依预定顺序逐个从靶站清除当前的双真空分量。若所查站已删，增量为零；否则在当前域 $D$ 清除 $z$ 的条件平均损失是正的秩一矩阵 $G_D(\cdot,z)G_D(z,\cdot)$。前式的分量删除恒等式可用同一次揭露逐固定端点验证。故对每对 $x,y$ 都有
$$
        G(x,y)\Pr^{xy,0}(K_{xy}\cap T\ne\varnothing)
                         \le\sqrt{p_T(x)p_T(y)} .                    \tag{8}
$$
相对于仅用第一枚确定站的单访，(8) 保留了命中集合的非线性和真实的源配分分母。[有序清除的秩一分解](../../critical-3d-ising-lorentzian/work/bridge-vacuum-capacity.md)

特别在全格格点镜面 $\Pi$ 上取任意 $T\subset\Pi$，令 $\theta$ 为反射、$x$ 离 $\Pi$ 的格距为 $l$。两对角由反射相等。由 (8) 和原双真空触面的上盖，得到逐个靶的实物比较
$$
  \Pr^{00}(C_x\cap T\ne\varnothing\mid C_x\cap\Pi\ne\varnothing)
       \ \ge\ \tfrac12\Pr^{x,\theta x;0}(K_{x,\theta x}\cap T\ne\varnothing).
                                                                         \tag{9}
$$
未归一的分子至少为 $q(2l)$ 乘右侧命中率，分母至多 $2q(2l)$。有限靶可由相应对称盒耗尽取得；试验可先冻结独立 $S$ 再取 $T=S\cap\Pi$ 的任何有限部分。右边还可只数 $x,\theta x$ 本色奇边迹的首达站是否落在 $T$。这是一条有实际远端的镜面送达律；不同 $T$ 同时捕捉到的条件命中构成是否能按包含关系耦合，(9) 并未断言。

(8) 对远本色足迹还有同时性。在上述 $X$ 上将 $p_S(x)$ 在 $\operatorname{dist}(x,S)>\eta R$ 的部分平均，由 (6a) 和原远标记界得 $E_{S,x}[\mathbf1_{\rm far}p_S(x)]\le C_\eta h_R d_R^{1/3}$。对任一给定 $S$，若 $y$ 在固定工作盒中亦满足 $\operatorname{dist}(y,S)>\eta R$，则 $p_S(y)\le12q(2\eta R)\le C_\eta h_R$。在 $G(x,y)\ge c h_R$ 的两端区域，(8) 因而给
$$
 E_{S,x}\!\left[\mathbf1_{\rm far}(x)
      \sup_{\substack{\operatorname{dist}(y,S)>\eta R\\G(x,y)\ge c h_R}}
       \Pr^{xy,0}(K_{xy}\cap S\ne\varnothing)\right]
             \le C_{\eta,c}d_R^{1/6}.                                 \tag{10}
$$
空上确界取零。这里第二个远端可以看过 $S$ 和 $x$ 后再定，不付候选站数。反过来，只需在两远端可这样选择的正份额报告上，让相应的真实磁腿以正常数概率被 $S$ 拦住，就会留下非零四点。一次命中的几何仍待下盖，普通容量测试已被 (1) 定量限住。

## 两份独立本色根在指定中层的真实格点接触

对两枚相距 $cR$ 的固定小体窗 $A,B$ 选择同一物理端点配对律，四个端点在两套重复试验之间独立抽取，窗权非负有界。设 $G(A,B)\asymp R^3u_R$；例如在有上述规则两点包络时，可用一对关于中面反射的固定比例小窗。取一枚实际壳 $\mathcal D$ 围住 $A$、与 $B$ 分离，壳厚为 $c'R$ 且离两窗均有固定比例距离。记两份普通 $AB$ 源电流的本色根为 $S_1,S_2$。有
$$
 \Pr(S_1\cap S_2\cap\mathcal D\ne\varnothing)
 \ \ge\ c\,\frac{J_R}{B_{CR}D_R^2[1+\log(2+D_R)]^4},\qquad
 D_R=u_R/k_R, \quad
 k_R\ge\frac{c u_R}{(1+B_{CR})^2[\log(2+R)]^2}.                    \tag{11}
$$
右侧读的是两份未经增广的整数支撑在同一格站相遇；这个站与全部四个外端都有宏观间距。$k_R$ 还可用下述同一局部冷却实验的实际值。

取冷锐长度至多 $cR/(M\log R)$ 的真实冷温，令 $v=\log(\beta_c/\beta)$，$k_R=\lfloor1/v\rfloor$。在剩余平方端点，使 $\chi(\beta)=u_b/(1+B_{Cb})$，$b=\lfloor R/(C_M\log R)\rfloor$，由近临界锐长度与温差估计可取得 (11) 的 $k_R$。每条本色真端路必碰壳的中心层。在中心层候选 $z$ 的一枚 $c''R$ 盒内冷却，该盒完全留在 $\mathcal D$ 中。若根在整个壳不足 $k_R$ 站，整根热冷比至多付 $\exp(Cv k_R)$。冷图的一访以独立同温真空换源，两端都在盒外，至少一根冷腿要付 $\exp[-cR/(1+L(\beta))]$。对候选站求和，分母只用原 $G(A,B)$，故 $\Pr(|S_i\cap\mathcal D|<k_R)\le C_M R^{-M}$。自由耗尽只在每个 $R$、冷盒和磁端选定后进行。[本色根实际访站的局部降温](marginal-root-distribution.md#降温给实际访胞补足格点) · [一般平方端点的厚度标定](mixed-root-bridge.md#仅有平方泡慢变时的费用)

写 $Y=|S_1\cap S_2\cap\mathcal D|$。两个源使用相同分布且彼此独立，所以 $\sum_{z\in\mathcal D}\Pr(z\in S_1)^2\ge c k_R^2/R^3=c J_R/D_R^2$。上盖重复命中时才给每根独立补上一份同域真空，记两个完整分量的交数为 $\overline Y$。固定一枚共同标记，在两套全阶访问链中将其它 $k$ 枚共同站按排列求和；对每对排列用 Cauchy–Schwarz，平方链的每次消点至多付 $B_{CR}$，两套一访合计至多 $C h_R^2$。于是求原标点以后有
$$
 E[Y\mathbf1_{\{Y>C B_{CR}t^4\}}]\le C J_R e^{-t},\qquad t\ge1 .
$$
可直接把左边由 $\overline Y\mathbf1_{\{\overline Y>CB_{CR}t^4\}}$ 上盖；未将带标的本色律误作增广律。具体的矩费用是每次添站 $C k^4 B_{CR}$，取 $k$ 与 $t$ 成小固定比例即给上式。选 $t=C'[1+\log(2+D_R)]$ 留下至少一半 $EY$，按剩余交数的上截除回，得 (11)。[带上第一枚共同站的两套高阶链计数 (5)](root-translation-volume.md)

若只问某个固定倍窗内两宽窗本色根相遇，可以把中层的 $k_R$ 换为真实两线热长 $c u_R/T_R$；原接通率过固定门槛时本已得到非高斯，否则该热长以固定正概率出现，以上一阶下盖和同一尾截断仍可使用。这些是真接触的衰减下盖，在 $J_R/B_R\to0$ 时还不够取得正常数。(5)–(7) 测一次真空交通的低返回部分，与 (1) 排除的正容量下界要求不同。
