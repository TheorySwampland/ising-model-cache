# 不同壁钉的共同压强与普通零场的四阶差

记 $P=[-b,b]^2\times\{0\}$，$v=(0,0,b)$。自由临界半空间为 $H$。给定普通 $vi+0$ 的完整电流分量 $K$，同时向 $P$ 施场的压强损失可以由恢复 $K$ 的实际格键后一对互避磁根下盖。所用磁量均可在零场量出。

## 任意两套铁磁键之间的压强下盖

在相同的有限站集取两套耦合 $0\le J_0\le J_1$。正磁源 $S=\sum_a f_a\sigma_a$，$f\ge0$。写 $P_J(s)=\log\langle e^{sS}\rangle_{J,0}$，$V_J=\langle S^2\rangle_{J,0}$，$D_J=-\kappa_{4,J}(S)$。以下 $\Delta$ 表末态减初态，$k(z)=(1-e^{-z})/z$，$k(0)=1$。对 $s\ge0$、$\Delta V>0$ 有
$$
 \boxed{\qquad
 \frac{s^2\Delta V}{2}\,
       k\!\left(\frac{s^2\Delta D}{6\Delta V}\right)
       \le \Delta P(s)\le \frac{s^2\Delta V}{2}.\qquad}              \tag{1}
$$
$\Delta V=0$ 时 $\Delta P(s)=0$。式中四阶是同一磁源在两个宿主之间的差，故已扣去未改耦合时就存在的四阶。此比较对任意非负场型成立。

沿直线 $J=J_0+z(J_1-J_0)$ 恢复各枚键。固定其中一枚 $e=xy$。对 $u\ge0$，[逐键的一次换源](field-current-sampling.md#任意正场下全部带标分量的命中只用一枚普通本色根定价)给
$$
 \partial_e m_a(u)=\sum_{(x',y')=(x,y),(y,x)}
           G_J(a,x') E_{K_1}^{ax'}\!\left[e^{-2W_J(u;K_1)}
                                       m^{J-K_1}_{y'}(u)\right],
 \qquad W_J(u;K)=P_J(u)-P_{J-K}(u).
$$
删点同时去掉该点的磁源，磁化及两点在缺点处作零延拓。对右端余图的 $m_{y'}(u)$ 从零积分；第二次换源给
$$
 m_{y'}^{J-K_1}(u)=\int_0^u\!
   \sum_a f_a G_{J-K_1}(y',a)
           E_{K_2}^{y'a}\exp[-2W_{J-K_1}(v';K_2)]\,dv' .
$$
每次都是有源电流加同域独立真空。若两个源槽同站，取该站在双真空中的完整分量。第二枚根在第一根的真实补图抽，两者互不交。

对外面的 $a$ 乘 $f_a$ 求和，将 $u$ 从零积分至 $s$，因为 $\partial_s P_J(s)=\langle S\rangle_{J,sf}$。再按 $(J_1-J_0)_e\,dz$ 求和积分。先不放两个指数因子，所得非负测度的总质量为 $s^2\Delta V/2$，可由 $s\downarrow0$ 的二阶系数直接核对。按此质量归一选 $z,e$、键端次序、两个磁端和两条根。另独立取 $T,U$ 均匀于 $[0,1]$，三角积分中的 $u=s\sqrt T$、$v'=s\sqrt T\,U$。所得期望给精确式
$$
 \frac{2\Delta P(s)}{s^2\Delta V}
   =E\exp[-2W_J(s\sqrt T;K_1)-2W_{J-K_1}(s\sqrt T\, U;K_2)] .
                                                                         \tag{2}
$$
在该记录写 $A=V_J-V_{J-K_1}$，$B=V_{J-K_1}-V_{J-K_1-K_2}$。两数非负。每个删根的场压强分别至多为相应场强平方乘其方差损失的一半。[普通零场根的压强上盖 (2a)](field-current-sampling.md) 因而 (2) 右边至少 $E k(s^2[A+U^2B])$。同一真实记录中还有
$$
             E[A+B/3]=\frac{\Delta D}{6\Delta V}.                   \tag{3}
$$
事实上在有限图内，$2W_J(u;K)=u^2 A+O(u^4)$，第二枚根同理。$E T=1/2$、$E U^2=1/3$，将 (2) 两侧展开至 $s^2$ 即得 (3)。$k(z)=\int_0^1e^{-tz}dt$ 为凸函数，Jensen 得 (1)。保留 (2) 和 (3) 的联合权也容许直接测 $A,B$ 的分布。

## 只量剩在根外且互相分离的四枚壁标

按 $g_i=G_H(v,i)$ 取 $vi+0$ 根 $K_i$，写 $f_i=\mathbf1_{P\setminus K_i}$。先冻结整根，再在 $H$ 与隔离 $K_i$ 关联键的宿主上都用这个相同的 $f_i$。记二者对此源的差为 $Q_i=\Delta V$、$L_i=\Delta D$，则
$$
 Q_i=\sum_{j,k\in P\setminus K_i}
       [G_H(j,k)-G_{H-K_i}(j,k)] .
$$
$Q_i$ 是未删壁对的有序和。$H-K_i$ 上施 $s$ 于全 $P$ 等于只施在 $f_i$；$H$ 上添回 $P\cap K_i$ 处的场只会增加压强。于是对 $0<s\le1$，
$$
 \frac{M_b(s)}s\le
 C\sum_{i\in P}g_i E_{K_i}\!
   \left[(1+s^2Q_i)^{-1/2}
                +\exp\!\left[-c\,Q_i^2/L_i\right]\right] .         \tag{4}
$$
当 $Q_i>0$ 而 $L_i=0$ 时第二项取零，$Q_i=0$ 的记录用一上盖原倍率。为证，先在原 $P$ 面场下对 $M_b(s)$ 作一次场强积分，未归一积分核为 $\sum_i g_i E e^{-2W_H(ts;K_i)}$，$0\le t\le1$。以 (1) 在 $f_i$ 上的下盖及 $k(z)\ge c/(1+z)$，每份记录的指数至多
$\exp[-c\min\{t^2s^2Q_i,Q_i^2/L_i\}]$，积分即得。所有比较可先在大自由半盒建立，先固定壁片，再自由耗尽。在所用的三维平方边际，固定 $b,i$ 后，完整 $vi+0$ 根从两端所在处伸到远半径 $R$ 的未归一权至多为该格壳的一访和 $\sum_{|x|_\infty=R}G(v,x)G(i,x)\le R^{-1+o(1)}$，对有限自由宿主一致。故可先截去伸出远壳的根，再耗尽并让 $R$ 增长。

若表面易感率 $X=\sum_{j\in\partial H}G_H(0,j)$ 有限，$L_i$ 中至少有一对场端相距至多 $r$ 的全部项合计至多 $C |P|(1+r)^2 X^2$，统一于 $i,K_i$。负四点逐项随耦合不减，故其差在零和原半空间的负四点之间。固定一对近端 $j,k$ 后，上盖用另一个交叉磁配对 $2G_H(j,l)G_H(k,m)$，两条远腿分别求和至多 $X$。对六种近端选择求和。由此，取 $s=b^{-3/4+o(1)}$、$r=b^{1/2-\epsilon}$，有
$$
 0\le s^4(L_i-L_i^{\rm far})\le b^{-2\epsilon+o(1)},                \tag{5}
$$
其中 $L_i^{\rm far}$ 只计 $P\setminus K_i$ 内四个两两相距大于 $r$ 的真壁站，误差为确定量。(4) 可把两个归一量写成 $X_i=s^2Q_i$、$Y_i=s^4 L_i^{\rm far}$，第二个指数的分母用 $Y_i+b^{-2\epsilon+o(1)}$。所以当首项已小的普通根仍有大的真实磁化斜率时，局部或碰根的四标无法单独解释这笔损失。所需的实际四阶是同一根两边的大格距四壁标差。在好半径，(4) 右侧沿 $s=T\sqrt{h_b}$ 趋零即同[原弱场的线性下盖 (1)](half-space-field-scale.md)矛盾。此前[全正概率逆矩及远壁对 (11)–(14)](sparse-surface-seed.md)给出 $Q_i$ 的幂次低尾；其在场强 $s$ 上的无幂损规范仍须保留。

## 分隔壁胞中一整张早针的全正赔率

现在设 $X<\infty$，$s=b^{-3/4+o(1)}$，按真实弱场针距取 $\ell\asymp s^{-1/2}$。在[稀疏壁钉 (1)](sparse-surface-seed.md)的九类中固定一类方胞 $\mathcal C$，各胞边长 $[\ell,2\ell]$，不同胞互隔至少 $\ell$。每胞独立以任意预定率 $t_Q\in[0,1]$ 放一枚匀针；取相同的 $t_Q=t$ 便是给当前时刻 $t$ 的其它早针。可预先去掉当前胞。给任意固定删站集 $K$，抽到 $j\in K$ 的针先跳过，对跳过后的真针集 $B'$ 写
$$
 \begin{aligned}
 f_Q(j)&=\mathbf1_{Q\setminus K}(j)/|Q|,&
 f&=\sum_{Q\in\mathcal C}t_Q f_Q,\\
 w(f;K)&=P_H(f)-P_{H-K}(f),&
 a(f;K)&=\tfrac12\sum_{Q\in\mathcal C}t_Q^2
                         [V_H(f_Q)-V_{H-K}(f_Q)] .
 \end{aligned}
$$
这里 $P_G(f)=\log\langle e^{\sum_j f(j)\sigma_j}\rangle_G$，$V_G(f_Q)$ 是相应线性和的零场方差。对任何预定实数 $\lambda$ 都有
$$
 \log E_{B'}e^{\lambda W_{B'}(K)}
       =\lambda[ w(f;K)-a(f;K)]
                    +O_\lambda(b^2s^3 X^2),\qquad
 W_{B'}(K)=\log\frac{\Pr_H(\sigma_{B'}=+)}
                          {\Pr_{H-K}(\sigma_{B'}=+)}.                 \tag{6}
$$
误差对全部 $K$、胞率和 $b$ 一致。$w$ 使用确定的弱场，$a$ 是各胞被限定至多一针后少掉的同胞自项。$w$ 保留不同胞之间的一切实相互作用，同一物理簇可以碰任意多个胞。

先在 $G=H$ 或 $H-K$ 写 $U_G(B')=\log[2^{|B'|}\Pr_G(\sigma_{B'}=+)]$。给其它胞的针全部固定，在当前胞从无针变为 $j$ 所增的 $U_G$ 是 $\log(1+m_j)$。$m_j$ 至多是到旧针的原自由面磁腿之和，逐次钉正由 GHS 直接得此上盖。各较远针互隔 $\ell$，每格二幂面壳先数分隔站，再用切向 MMS 和 $X$ 求和，得到 $m_j\le CsX$。从无针、跳过或任一位置改到另一种选择，每胞振幅至多 $CsX$。对独立胞逐个揭示，Hoeffding 给 $\log E e^{\lambda(U_G-EU_G)}\le C\lambda^2 b^2s^3X^2$，因为胞数至多 $Cb^2s$；$W=U_H-U_{H-K}$ 有相同量级的振幅与估计。这同时控制两宿主的对数均值，并可在指数中控制同一份针所生的 $W$。

在固定宿主 $G$，先对针取期望得到
$$
 Ee^{U_G}=\left\langle\prod_{Q\in\mathcal C}(1+t_Q S_Q)\right\rangle_G,
                  \qquad S_Q=\sum_j f_Q(j)\sigma_j .
$$
将各因子逐胞换成 $e^{t_Q S_Q}$。当前胞以前换过的因子是真弱场，每站至多 $Cs$。暂留的其它线性因子展开为真实硬针的正混合；固定其中全部硬针后，它们仍互隔 $\ell$ 且与当前胞分隔。当前任何 $j$ 的磁化仍至多 $CsX$，其中真实弱场部分由 GHS 积分及 $X$ 支付。于是 $0\le m=\langle S_Q\rangle\le CsX$，而
$$
 0\le \langle S_Q^2\rangle-V_G(f_Q)\le C s^2 X^2,\qquad
   0\le \langle S_Q^3\rangle\le C s^2 X^2,\qquad
       \langle S_Q^4\rangle\le C s^2 X^2.
$$
这些界先给固定硬针的正场态，故也给实际正混合。首式用 GKS 的普通二点下盖和截断二点的零场上盖。$V_G(f_Q)\le C sX$，第三矩由 GKS 保非负，GHS 给其上盖 $m^3+3m V_G(f_Q)$。第四矩的正尾由正向 GHS 的亚高斯矩母函数控制；负尾由增场的随机序以上盖于零场负尾，后者有同一亚高斯界。$|S_Q|\le1$。逐项展开两个因子的期望并取对数，换一胞的对数增量为 $t_Q^2 V_G(f_Q)/2+O(s^2X^2)$，$sX\to0$。对所有胞相加，两宿主相减，再用前段的指数集中即得 (6)。

回到真实早针，不跳过 $K$，只在所有早针均避 $K$ 时才保住 (2) 的增量。写 $J(K)=E_B[\mathbf1_{B\cap K=\varnothing}e^{-2W_B(K)}]$。跳过与这一操作只在某枚针直接碰 $K$ 时有差，该率至多 $Cs|P\cap K|$。取 $K=K_i$，在未归一的普通磁权 $\sum_i g_i E_{K_i}$ 下，同时有
$$
 \sum_i g_i E a(f;K_i)\le b^{-3/16+o(1)},\qquad
 \sum_i g_i E[Cs|P\cap K_i|]\le Cs\Phi_b X .                       \tag{7}
$$
第一项用 $|Q|^{-2}\le Cs^2$，每对同胞站距至多 $C\ell$，不同胞均可撤掉限制，再以[局部壁对亏损 (13)](sparse-surface-seed.md)在 $L=C\ell=b^{3/8+o(1)}$ 支付。第二项用普通源的一访，$\Phi_b=\sum_i g_i\le b^{1/4+o(1)}$。胞类、时刻和是否跳过当前胞都可预先依 $i$ 选择。综上，$\sum_i g_i E J(K_i)$ 与 $\sum_i g_i E e^{-2w(f;K_i)}$ 只差 $e^{O(b^{-1/4+o(1)})}$ 的乘法和 $O(b^{-3/16+o(1)}+s\Phi_bX)$ 的加法。确切地，(6) 取 $\lambda=-2$；由于 $0\le E_{B'} e^{-2W_{B'}}\le1$、$a\ge0$，剔除 $2a$ 所产生的加法误差至多 $Ca$，对 $a\ge1$ 直接用一。归一至普通根概率律后，整套随机早针的绝对误差随一个固定幂消失。

## 两枚远壁端在深处一对实际邻站上的热导

仍取有限表面易感率和全高斯反设留下的体两点包络。固定 $\epsilon\in(0,1/4)$。在 (2) 的普通热测度中仅保留下列记录：恢复键两端距壁都至少 $b^{1/4-\epsilon}$，两枚壁端之间的横距大于 $b^{1/2-\epsilon}$。写 $Q_i^*$ 为其零场磁权，规范与 $Q_i=\Delta V$ 相同。对各 $i$ 取 $f_i=\mathbf1_{P\setminus K_i}$，有
$$
 \sum_i g_i E_{K_i}(Q_i-Q_i^*)\le b^{3/2-\epsilon+o(1)} .           \tag{8}
$$
因此 $s=b^{-3/4+o(1)}$ 时，未保留的全部记录在同一真实场压强中至多支付 $b^{-\epsilon+o(1)}$ 的未归一磁权。此处两条护腿在同一插值宿主上顺次抽，各从一枚深站到一枚壁端，第二条始终避开第一条完整源分量。原普通外根用于决定恢复哪些键。

为证，令 $\Phi(x)=\sum_{j\in P}G_H(x,j)$。在任一插值宿主 $J$ 中，即使把 $f_i$ 放大到全 $P$，$\partial_e V_J\le2\Phi(x)\Phi(y)$，由两个交叉磁配对求和。完整 $vi+0$ 根碰到 $x$ 的未归一磁权为 $G_H(v,x)\Phi(x)$，碰到 $y$ 的式子相同。恢复的键必至少一端属于该根。固定一枚原邻键的两端，$\Phi$ 及 $G_H(v,\cdot)$ 在相邻两站的比值有固定上下盖，由 GKS 及实际邻站二点的正下盖。因此浅键过账至多为 $C\sum_x G_H(v,x)\Phi(x)^3$，其中 $0\le x_3\le b^{1/4-\epsilon}+2$。在任一如此的层，横距至多 $Cb$ 时用 $G_H(v,x)\le b^{-3/2+o(1)}$、$\Phi(x)\le b^{1/4+o(1)}$，层内至多 $b^{5/4+o(1)}$。更远的二幂壳 $r\ge Cb$ 中，两条上盖分别是 $r^{-3/2+o(1)}$ 和 $b^2r^{-7/4+o(1)}$，后者用[混合磁腿的真实半空间比较 (12)–(13)](sparse-surface-seed.md)。同层这些壳共计仍至多 $b^{5/4+o(1)}$。对所选深度求和支付第一项。所有键上的两枚过近壁端，其热导合计就是各相应零场二点的差，故 (13) 在 $L=b^{1/2-\epsilon}$ 给至多 $b^{3/2-3\epsilon/2+o(1)}$，证 (8)。

在 (2) 内先作上述限制，再积分和用 Jensen，(1) 下盖中的 $\Delta V$ 可用 $Q_i^*$，$\Delta D$ 仍可用 $L_i$。事实上受限的 (3) 分子至多为原分子，因 $A,B$ 非负。$Q_i-Q_i^*$ 在实际压强中的上盖是 $s^2(Q_i-Q_i^*)/2$，两个有场指数皆至多为一。(5) 中的四枚壁标距离扣除仍然适用。

还有一个可完全在单份普通自由 FK 中测的下盖。固定同一 $K_i,f_i$、同一条恢复键 $e=xy$、同一插值宿主 $J$。记 $C_x,C_y$ 是零场自由 FK 的物理簇，$n_C=\sum_{j\in C}f_i(j)$。在 $w(sf_i;K_i)$ 的逐键积分中，该键的实际能量增量至少为
$$
       E_{J,0}^{\rm FK}\!\left[
            \mathbf1_{C_x\ne C_y}\tanh(s n_{C_x})\tanh(s n_{C_y})
                              \right].                               \tag{9}
$$
给 FK 分割，各物理簇的公平号在正场中被独立倾斜。分割本身的基准自由 FK 律乘以 $\prod_C\cosh(s n_C)$ 后重新归一。该重权随开边只增，因为 $\cosh(a+b)\ge\cosh a\cosh b$；给定分割的键能 $\mathbf1_{C_x=C_y}+\mathbf1_{C_x\ne C_y}\tanh(s n_{C_x})\tanh(s n_{C_y})$ 亦随开边只增。FK 的正关联允许撤去重权作下估，再扣回普通键能便得 (9)。可分别只数两簇在两块预定互隔磁片上的站，或在 (8) 的深度范围内积分。每个簇不论占多少针位均只付一个有界因子。对与 (8) 同一总方差的零场账，另有非负的分割重权响应：在 $J$ 下，
$$
 \partial_e V_J=
 2E^{\rm FK}_{J,0}[\mathbf1_{C_x\ne C_y} n_{C_x}n_{C_y}]
       +\operatorname{Cov}^{\rm FK}_{J,0}
          (\mathbf1_{C_x=C_y},\,\sum_C n_C^2).
$$
这是在同一分割内先作簇号协方差，再作分割协方差。后一项随开边正相关，可以在 (9) 的单项检验中失去。完整的两电流根式 (2) 保留它。

## 全部独立早针在同一固定剂量的真实赔率

这一步可恢复全部壁胞中的独立早针，包括相邻站同时出现。设 $0<p\le1/2$、$pX\le1/4$，$s=\operatorname{arctanh}p$。给普通 $vi+0$ 的整根 $K_i$ 后，在 $P\setminus\{i\}$ 各站独立以率 $p$ 抽 $B$。对每一次实际抽样定义
$$
 S_i(p)=\mathbf1_{B\cap K_i=\varnothing}\,e^{-W_B(K_i)},\qquad
 A_i(p)=e^{-W_H(s;K_i)}.
$$
$A_i$ 的真实确定场施在原来整个 $P$，也包括根所删掉的壁站。则
$$
 \boxed{\quad
 \sum_i g_i E_{K_i}\Big[
       E_B(S_i(p)-A_i(p))^2+
       \big|E_B S_i(p)^2-A_i(p)^2\big|\Big]
                     \le C\Phi_b\sqrt{pX}.\quad}                     \tag{10}
$$
在三维有界表面易感率支，$p=b^{-3/4+o(1)}$、$\Phi_b\le b^{1/4+o(1)}$，故 (10) 的**未归一**误差至多 $b^{-1/8+o(1)}$。不需固定哪一种壁对来自哪一物理簇。整张针表真实全正的联合赔率在这次磁试验中可以按相同剂量的确定弱场定价。

先固定 $K=K_i$，在 $P\setminus K$ 取独立率 $u$ 的针。在这份乘积律上用 $2^{|B|}\Pr_G(\sigma_B=+)$ 重权，记作 $\nu_{G,u}$。条件于全部其余选择，站 $j$ 被选的赔率为 $u[1+m_j^G(B\setminus j)]/(1-u)$，故随机序有
$$
 {\rm Bern}(u)\preceq\nu_{G,u}
      \preceq {\rm Bern}\big(2u/(1+u)\big).
$$
两宿主 $H$、$D=H-K$ 的似然比为 $e^{W_B-w_u}$，其中 $w_u$ 是 $H,D$ 均在 $P\setminus K$ 施场 $\operatorname{arctanh}u$ 的归一压强差。这由逐站的 $E_B 2^{|B|}\mathbf1_{\sigma_B=+}=\prod_{j\in P\setminus K}(1+u\sigma_j)$ 得到。$W_B$ 随 $B$ 增，单站增量为 $\log[(1+m_j^H(B))/(1+m_j^D(B))]\ge0$。故在根外的 Bernoulli 律下，对 $j=1,2$，
$$
 E e^{-jW_B}\ge E_{\nu_{D,u}}e^{-jW_B}
                  \ge (E_{\nu_{D,u}} e^{W_B})^{-j}=e^{-jw_u}.
$$
其余早针避开 $K$ 的概率为 $(1-u)^{F_i-1}$，$F_i=|K_i\cap P|$；恢复原场在 $P\cap K$ 的作用只增加 $W_H$。于是保住给定这枚根的逐项下盖
$$
                         E_B S_i(u)^j\ge A_i(u)^j-uF_i.              \tag{11}
$$

令 $m(u)=E_{{\rm Bern}(u)\ {
m on}\ P}\langle\sigma_v\rangle_{B=+}$。上述同一重权在全 $P$ 上准确给真实弱场，因此 $m(u)\le M_b(\operatorname{arctanh}u)$。$m$ 对每个选择率多重线性，沿公共率求导就是逐位硬针增量之和。以[硬针增量的原根公式 (2)](sparse-surface-seed.md)代入，有
$$
 0\le \sum_i g_i E S_i(u)^2-m'(u)
    =\sum_i g_i E\!\left[S_i(u)^2\frac{m_i^H(B)}{1+m_i^H(B)}\right]
    \le uX\Phi_b .
$$
最后用 $m_i^H(B)\le\sum_{j\in B}G_H(i,j)$ 并撤掉 $S_i^2\le1$。确定弱场的相应导数精确为 $(1-u^2)^{-1}\sum_i g_i E A_i(u)^2$。从零到 $p$ 积分，由 $m(p)\le M_b(\operatorname{arctanh}p)$、$X\ge1$ 及 (11) 下盖负部，得到
$$
 \int_0^p \sum_i g_i E_{K_i}\big|E_B S_i(u)^2-A_i(u)^2\big|\,du
                                      \le C p^2 X\Phi_b .             \tag{12}
$$
负部费用使用 $\sum_i g_i E F_i\le X\Phi_b$，是完整单源的一访。因而这一步控制的是各份 $K_i$ 的条件期望之差的绝对值。

最后把实际剂量固定为 $p$。(2) 中 $W_J(s;K)$ 随 $s$ 不减，因其导数是两图正场磁化之差。故对任意增键差 $\Delta P(s)/s^2$ 随 $s$ 不增。隔离 $K$ 时保留其站上的场，然后减去这些孤站的场配分，还会在 $W_H(s;K)$ 中加上各点的 $\log\cosh(s f_j)$；每个孤站项除以 $s^2$ 同样不增，由 $\tanh x/x$ 递减得出。对 $p(1-\eta)\le u\le p$、$0<\eta\le1/2$，$\operatorname{arctanh}u/\operatorname{arctanh}p\ge1-C\eta$，且该比值有统一正常数下盖。因此
$$
                 0\le A_i(u)^2-A_i(p)^2\le C\eta
$$
一致于每份 $K_i$。这里用 $\sup_{x\ge0}x e^{-cx}<\infty$。按统一时钟增长 $B$，$S_i$ 逐记录不增。于是 $E_B S_i(p)^2-A_i(p)^2$ 的正部至多是 $u$ 处的正部加 $C\eta$。在上述宽 $\eta p$ 的区间平均并用 (12)，再以 (11) 处理 $p$ 处负部，得 (10) 的绝对值项至多 $C\Phi_b(pX/\eta+\eta)$。取 $\eta=\sqrt{pX}$。对于单张针的平方偏差，展开并应用 (11) 在 $j=1$ 的下盖，其额外项至多 $2pF_i$。这就证得 (10)。

(1)、(5)、(8) 可和 (10) 使用同一批普通未施场根。它们消去早针位置涨落及同胞自项，又把两条壁腿的热供应定位在深部。要在匹配剂量上独立压低 $M_b(s)/s$，仍须控制 $s^2Q_i$ 的低尾及 $L_i^{\rm far}/Q_i^2$；(10) 本身不对这两个零场量作上界假设。

## 两份真实自旋共享同一张针表的重权

可用独立自旋副本精确计算早针的二阶位置偏置。给定壁片 $P'\subseteq P$，取两套零场宿主 $J,J'$，其壁两点均由自由半空间壁核逐项上盖。令 $H_J$ 是 $P'$ 上的零场两点矩阵，$U_J(B)=\log[2^{|B|}\Pr_J(\sigma_B=+)]$，$B$ 在 $P'$ 独立以率 $p$ 放针。置 $g=\tfrac14\log[(1+3p)/(1-p)]$，$P_J(g)$ 是 $P'$ 上统一场的归一压强。若 $g X\le1/2$，则
$$
 \log E_B e^{U_J(B)+U_{J'}(B)}
    = |P'|[\log(1-p)+g]+P_J(g)+P_{J'}(g)
        +\tfrac12g^2\operatorname{Tr}(H_J H_{J'})
                              +O_X(|P'|g^3).                          \tag{13}
$$
对任何孔和两套域一致。同站两个自旋记 $\sigma,\tau$；抽不抽该针的准确因子是
$1-p+p(1+\sigma)(1+\tau)=(1-p)e^g e^{g(\sigma+\tau+\sigma\tau)}$。
所以除了两份独立的真面场外，仅多出同位跨键 $g$。$J'$ 可以与 $J$ 不同，两份报告独立，取针位置相同。

先不加面场。跨键强度为 $t$ 时，跨层两点矩阵逐项受
$t H_J H_{J'}+t^3 H_J H_{J'} H_J H_{J'}+\cdots$ 上盖。含场前的全部同层及跨层壁行和受 $X/(1-tX)$ 上盖。这可从 $\partial_t G\le G A G$ 的交叉磁配对直接积分，$A$ 是两层之间的同位矩阵；零阶的两侧壁矩阵是块对角。[原铁磁加键输运 (1)–(2)](positive-coupling-transport.md) 故各站同位磁腿至多 $C_X t$，而跨键对数配分的上盖为 $g^2\operatorname{Tr}(H_J H_{J'})/2+O_X(|P'|g^4)$。下盖在 $\partial_t\langle\sigma_i\tau_i\rangle$ 内只留 $|i-j|_\infty\le R$ 的跨键；其余热导非负。保留的每项由 GKS 至少是 $H_J(i,j)H_{J'}(i,j)-C_X t^2$，因为普通四自旋随 $t$ 增，需扣去的两枚同位磁腿各自至多 $C_Xt$。漏掉的零场核逐行至多 $C_X/(1+R)^2$，由有限表面易感率与面内 MMS 给 $H_\partial(z)\le C_X(1+|z|)^{-2}$。取 $R=\lfloor g^{-1/2}\rfloor$，积两次的总误差至多 $C_X|P'|(g^2/(1+R)^2+g^4(1+R)^2)=O_X(|P'|g^3)$。

在两个真实面场 $g$ 同时开着时，随跨键 $t$ 积分的每站能量至少是无面场时的跨键能，至多只多两端磁化的乘积。前者因 GKS，后者因正场截断磁腿受相同耦合的零场腿上盖。两个磁化由上面的全壁行和和 GHS 都至多 $gX/(1-tX)$，故开场额外的积分至多 $C_X|P'|g^3$，证 (13)。

设 $\rho_{J,J}$ 为以 $e^{2U_J(B)}$ 归一重权的针律。取 $J=H$、$J'=H-K_i$、$P'=P\setminus K_i$，在同一候选集内有
$$
 -\log\sum_B\sqrt{\rho_{J,J}(B)\rho_{J',J'}(B)}
       =\tfrac14 g^2\sum_{j,k\in P'}
                [G_J(j,k)-G_{J'}(j,k)]^2+O_X(b^2g^3).               \tag{14}
$$
这是 (13) 的两套自配对平均后扣去交叉配对。平方和的普通未归一根均值乘 $g^2$ 至多 $b^{-13/16+o(1)}$，因为 $D_K^2\le H_\partial D_K$，去掉对角后壁核矩阵的算子范数至多 $X$，可直接用[任意壁对表 (14)](sparse-surface-seed.md)。$g=b^{-3/4+o(1)}$ 下，按 $g_i/\Phi_b$ 归一的典型外根，其两套二阶偏置针律的亲和度趋一。故在此直接共享针的双副本中，二阶位置重权的区别亦不能单独承担匹配剂量上的真实压强变化。
