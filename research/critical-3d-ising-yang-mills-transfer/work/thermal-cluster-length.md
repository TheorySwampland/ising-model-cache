# 在半壳温段定位生成自由簇的能量

取 [半壳及两枚磁窗的有限自由宿主](free-cluster-merger.md)。$H$ 是边长 $M R$ 量级的自由盒，$M$ 足够大但固定。两窗 $A,B$ 相距 $c_0R$，各有 $\asymp R^3$ 个站。写 $U=\chi_R(\beta_c)$、$V=R^3U$、$H_R=U/R^{3/2}$、$c=\beta_c$、$\delta=c-b$；$C_\beta=G_{H,\beta}(A,B)$。用自由盒六面像选择两窗和 $b$，使 $C_c-C_b\ge\eta V$，两端均在固定的临界邻域。下述比较也可用于这种几何的任何两个真实热端。半壳选择时 $p_*=3/2$ 给

$$
           U=R^{3/2+o(1)},\qquad
           \delta\le C B_R/U=R^{-3/2+o(1)},\qquad
           B_R=\sum_{Q_R}G_c^2.                                    \tag{1}
$$

在慢变泡分支还可用新高区段的 [半壳温度记录 (7)](covariance-spectrum.md) 选尺度。把保壳分数从 $\tau$ 升至固定 $\tau_1<1$ 的温段，确实建立 $\asymp U$ 的无限格壳磁量；若用这段的两个亚临界端点选择有限盒窗，须把**较冷端**的六面像误差一并付清。齐次亚临界的该误差由全格临界的像点上盖，固定 $M$ 足够大即可。窗对从有限组中选，故可抽子列固定。以下所有增量、方差与查询均在同一张这样的有限图内；供给的临界同簇概率可用自由 FK 域单调性传入无限自由态。

记普通 ES 簇在两窗中的质量为 $a_i,b_i$，$Z=\sum_i a_i b_i$，$S_4=\sum_i(a_i b_i)^2$，$e=E_{H,c}S_4/V^2$。$E_\beta Z=C_\beta$，$\operatorname{Var}_\beta Z\le E_\beta S_4\le e V^2$，且 $e$ 有统一上界。以下的目标是 $e$ 有正常数下界；原四点的 Binder 结论还使用[两钉方差响应](cluster-magnetic-prediction.md)。

只改未投影路径的次序有一项硬代价。在同一自由二分格盒内，任意 $0\le J_g\le c$、任意有号速度 $h_g$ 都有 $\operatorname{Var}_J(\sum h_g\sigma_{g_-}\sigma_{g_+})\ge\operatorname{sech}^4(6c)\sum h_g^2$。先给定偶点自旋，奇点条件独立且每站方差不低于 $\operatorname{sech}^2(6c)$，于是第一步留下 $\sum_{x\,{\rm odd}}E(\sum_{y\sim x}h_{xy}\sigma_y)^2$ 乘这个常数。再给定奇点，对每项用邻偶点的独立条件方差即得。故连接同样两个齐次端点的非均匀路径，全能量长度仍至少为 $c'\delta R^{3/2}$。即使更换端点，若每时刻只改变至多 $N$ 条边，Lebowitz 及原临界磁势上界给 $|\partial C|\le C U^2\sqrt N\,\|h\|_2$；要供应 $cV$ 磁增量，全能量长度至少为 $c'R^3/(U\sqrt N)$。当 $N=O(R^2)$、$p_*=3/2$ 时这必发散，允许活动平面随时间移动。下面用实际报告决定的能量部分消去这类费用。

## 分隔面报告消去所有较短的能量相关

取一张完整格面 $S$ 分开两窗。在同温普通自由 FK 图揭完触及 $S$ 的各簇，$W$ 为它们的并，$D=H-W$；报告记为 $\mathcal R$。$\mathcal E_H=\sum_{uv\in H}\sigma_u\sigma_v$，$L=E[\mathcal E_H\mid\mathcal R]$。沿用[原热增量 (11)–(12)](free-cluster-merger.md)的正性分解，$\partial_\beta C_\beta\le C\sqrt{e}\,V\sqrt{\operatorname{Var}L}$。对 $m\ge1$ 定义同一有限盒内真实的长程能量方差和

$$
     K_\beta(>m)=\sum_{\operatorname{dist}(g,g')>m}
          \operatorname{Cov}_{H,\beta}(\sigma_{g_-}\sigma_{g_+},
                                        \sigma_{g'_-}\sigma_{g'_+}) ,
$$

每一项均非负；距离取两键端点的最小立方距。对每个固定 $0<\kappa<1$ 都有

$$
    \frac{C_c-C_b}{V}
        \le C\sqrt e
              \left[o(1)+\int_b^c\sqrt{K_\beta(>R^\kappa)}\,d\beta\right].
                                                                      \tag{2}
$$

于是若实际的远键对积分长度有界，临界双窗已有宏观自由簇。若 $e\to0$，这份真正的长程长度必须发散，即使 $R^\kappa$ 比任何事先指定的小幂都大。可对 $\kappa\uparrow1$ 慢对角选取截止。此处只取正的能量相关，不对不同温度的导数取差。

证明使用 ES 颜色及同温余域。给定 $\mathcal R$ 和 $D$ 内的自旋，剩余已揭各簇的独立公平号仍可平均。条件能量均值等于 $\mathcal E_D$ 加已揭同簇边数，跨越两个不同簇的项平均为零。迭代取方差给

$$
        \operatorname{Var}L\le
        \operatorname{Var}_{H,\beta}\mathcal E_H
                   - E\,\operatorname{Var}_{D,\beta}\mathcal E_D.    \tag{3}
$$

看一对键 $g,g'$。余域中有缺端点时将其能量协方差计零，$G_D$ 对缺站也补零。能量协方差等于两个跨键配对的磁腿乘积减负四累积量。未归一负四累积量从 $D$ 恢复到 $H$ 只增大，故 (3) 中这对键的差至多为两个磁腿乘积差之和，也至多为原能量协方差。重复站直接用同一有限图公式，缺站的余项计零时方向仍成立。真实的塔式等式为

$$
       G_H(x,y)-E G_D(x,y)
             =\phi_{H,\beta}(x\leftrightarrow y,\ C_x\cap S\ne\varnothing).
$$

故每个配对 $(x,y),(z,w)$ 的乘积差至多为
$G_H(x,y)\phi(z\leftrightarrow w,\ C_z\cap S\ne\varnothing)$ 加交换两对的项。长距部分直接以 $K_\beta(>m)$ 支付；短距部分从此处才需要探得的真实同簇事件。[自由域的负四累积量单调性及勘误](https://arxiv.org/abs/2611.09151)

例如固定 $z$ 及 $|w-z|_\infty\asymp r$ 的一壳，另一磁腿至多 $Cq_c(\lfloor r/C\rfloor)$，其中 $q_c(n)=G_c(ne_1)$。对 $w$ 求和的费用由

$$
  E[|C_z\cap Q_{Cr}(z)|{\bf1}_{C_z\cap S\ne\varnothing}]
       \le C r\, U_{Cr}^{2/3}\,
                     \phi_{H,\beta}(z\leftrightarrow S)^{2/3}       \tag{4}
$$

支付。事实上该交集站数的三阶矩至多为 $\sum_{i,j,k\in Q_{Cr}(z)}
\langle\sigma_z\sigma_i\sigma_j\sigma_k\rangle$：四站全属同簇是 ES 偶标签事件的一部分。三个磁配对之和给 $C r^3 U_{Cr}^2$ 的上盖，再用 Hölder。距 $S$ 为 $l$ 时，真实碰面概率由原临界正边界半径 $l-O(1)$ 的单臂上盖。在 $p_*=3/2$ 时后者至多 $(1+l)^{-3/4+o(1)}$。固定面每一距离层仅有 $O_M(R^2)$ 个站，故 (4) 中概率的 $2/3$ 次幂按 $z$ 的体积平均至多 $R^{-1/2+o(1)}$。在 $p_*=3/2$，$q_c(\lfloor r/C\rfloor)\,r U_{Cr}^{2/3}\le C_\zeta r^{1/2+\zeta}$ 对每个 $\zeta>0$。因此 $r\le m$ 的二幂壳合计至多 $C_\zeta |H|R^{-1/2+o(1)}m^{1/2+\zeta}$，有界距离的重合键包括在首壳。取 $m=R^\kappa$、$\zeta$ 足够小，并用 (1)，这部分乘上 $\delta^2$ 为 $o(1)$，一致于整个温段。由 $\sqrt{x+y}\le\sqrt x+\sqrt y$ 证明 (2)。证明没有假定键能协方差随图增大而单调。[临界正盒单臂上盖 (1)](boundary-marginal.md)

若 $R$ 本身为高振幅且具有 $\sup_{s\le C_MR}H_s\le C_M H_R$ 的原记录，截止可直接用实测的 $m=R/B_R^{7+\zeta}$，$\zeta>0$ 固定。这里采用原边界估计 $m^+_c(l)\le C l^{-3/4}B_l^{9/4}$。壳上 $q_c(r)\lesssim H_R r^{-3/2}$、$U_{Cr}\lesssim H_R r^{3/2}$，故体积平均的短端方差至多 $C(m/R)^{1/2}H_R^{5/3} B_R^{3/2}$。令 $t=\delta U$；由 $t\lesssim B_R$、$H_R\ge1$，乘 $\delta^2 |H|$ 后至多 $C t^2 H_R^{-1/3}B_R^{3/2}(m/R)^{1/2}=o(1)$。只余 $O(\log B_R)$ 个物理壳，每壳裸的跨键磁腿乘积至多 $C_M |H|H_R^2$。从而还有

$$
        e\ \gtrsim\ [\,1+t^2\log(2+B_R)\,]^{-1} .                   \tag{5}
$$

式 (5) 取决于实测温差；(2) 保留原长程能量协方差，可比这个裸配对上盖更强。在端点被移到另一尺度时，使用带记录幅度的 (5) 前须在该尺度核对记录条件；(2) 无此要求。

在该记录上还必须有 $e\,t^2\log(2+B_R)\to\infty$。用双流热换源把每一长距离键能协方差写成两个跨配对磁腿乘积，各乘两个相邻近根在两份源流中仍分离的概率。对距宿主边界至少 $R^{1/2}$ 的第一键，分离可由某固定见证盒中尚未接通的真实局部报告从上盖住。把该盒的未归一双源报告传至全格临界，只付 $1+o(1)$ 乘价；先定见证盒，再送温度至临界和两外端至远处，裸临界配对的系数趋零。此操作控制的是未归一磁腿，无需主张任意自由删盒的归一分离率也小。边缘键的全部行和由 $C B_{C_MR}$ 支付，乘 $\delta^2$ 及边缘站数仅为 $R^{-1/2+o(1)}$。故 (2) 中长尾长度平方至多 $o(1)t^2\log(2+B_R)+o(1)$，与固定磁增量比较即得。[有限自由盒的近根见证与未归一报告，式 (3)–(5)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

还可只抽**一次热端报告**并冻结余图。让 $\mathcal R$ 同时读完 $W$ 的全部入射物理边（包括簇内边），$P_{H,\beta}^{\cal R}$ 为报告律。则

$$
 \begin{aligned}
 D_{\rm KL}(P_{H,b}^{\cal R}\Vert P_{H,c}^{\cal R})
    &=D_{\rm KL}(\phi_{H,b}\Vert\phi_{H,c})
                       - E_{\mathcal R_b}D_{\rm KL}(\phi_{D,b}\Vert\phi_{D,c})\\
    &=\int_b^c(c-\beta)\!
       \left[\operatorname{Var}_{H,\beta}\mathcal E_H
                   - E_{\mathcal R_b}\operatorname{Var}_{D,\beta}\mathcal E_D\right]d\beta
                      +O(\delta^2 E_b|W|).                          \tag{5a}
 \end{aligned}
$$

第一式是报告及余下自由边律的相对熵链式法则。在 FK 自然参数 $\lambda=\log(e^{2\beta}-1)$，每份固定图的相对熵等于 $\int_{\lambda_b}^{\lambda_c}(E_\lambda N_{\rm open}-E_{\lambda_b} N_{\rm open})d\lambda$。写 $p_\beta=1-e^{-2\beta}$、$n_D$ 为从 $H$ 删除的边数、$\Theta_D(\beta)=E_{H,\beta}\mathcal E_H-E_{D,\beta}\mathcal E_D$。整图与固定余图的平均开键数差为 $p_\beta[n_D+\Theta_D(\beta)]/2$，而 $d\lambda/d\beta=2/p_\beta$。所以保留的主项为 $\int_b^c[\Theta_D(\beta)-\Theta_D(b)]d\beta$；其余为 $\int_b^c(1-p_b/p_\beta)[n_D+\Theta_D(b)]d\beta$。在 $b$ 对同一份报告取均值，塔式公式给 $E_b\Theta_D(b)\le C E_b|W|$，且 $n_D\le6|W|$，故得 (5a)。$E_b|W|\le R^{9/4+o(1)}$ 来自上述单臂分层，因而这笔误差为 $o(1)$。

由于 $Z$ 由报告决定，且两端均值相隔 $\eta V$，在 $e\to0$ 时将 $Z$ 以两均值中点二分，用 Chebyshev 及二元相对熵有 $D_{\rm KL}\ge(1-O(e))\log(1/e)-O(1)$。所以在 (5a) 中只需上盖**有号的余域方差差**便足以推出宏观簇。更可只保留 $R^\kappa$ 以外的键对作这一上盖。确实共同单调耦合下 $W_b\subset W_\beta$，在同一 $\beta$ 温度的二点上，删 $W_b$ 导致的损失至多为删 $W_\beta$ 的损失。用 CJN 先丢去负四点差，再用这个磁腿比较，就可按 (4) 支付 (5a) 的短距**正侧**共 $o(1)$。这并没有将能量协方差本身按域排序。整个温段的余域固定取自 $b$，所以原热报告中不可见的长程能量也可以在同一余域中抵消。

## 单根热增量中第一枚真开边承担多少

另对每个 $x\in A$ 单独从 $x$ 探一枚自由 FK 簇；时刻 $j$ 开过的根只收缩成一个顶点 $v$，其余顶点仍是原单站。从该根向尚未并入的站 $y$ 查询下一枚边，物理键依预定或已知历史的次序；自环不必查。终值 $K_x=|C_x\cap B|$，令 $M_j=E_\beta[K_x\mid{\cal F}_j]$。同一个历史由热端或冷端计算时，始终使用它自身的开边收缩、闭边删除。$p_j$ 为开率，$a_j$ 为开与闭两种结果的**下一步条件均值之差**。在当前的零场商图，

$$
 p_j=(1-e^{-2\beta})(1+r_j)/2,\qquad r_j=G_j(v,y),\qquad
 a_j=\frac{\operatorname{Cov}_{v+}(\sum_{z\in B}\sigma_z,\sigma_y)}
                  {(1-p_j)(1+r_j)}\ge0 .                            \tag{6}
$$

将根内的 $B$ 质量视作加在 $v$ 上的权即可。$p_j$ 与 $1-p_j$ 在所用温区都有正下盖。在固定有限图，对完整的变长报告求导，终值本身不依赖温度，逐步 Bernoulli 得分与终值的协方差正好为 $E_\beta[p'_j a_j]$。于是

$$
 C'_\beta=\sum_{x\in A} E_\beta\sum_j p'_j a_j,\qquad
 \sum_x E_\beta\#j\le C V,\qquad
 \sum_x E_\beta\sum_j a_j^2\le C V^{3/2}\sqrt e .                  \tag{7}
$$

键数至多为根簇体积的六倍，求和后用 $\sum_{x\in A,z\in H}G_{H,\beta}(x,z)\le C_M V$。末式为单根鞅平方等距、$\sum_x\operatorname{Var}K_x\le E\sum_i a_i^{\rm win}(b_i^{\rm win})^2$ 及 Cauchy–Schwarz，其中上标表示窗质量：$E\sum_i(a_i^{\rm win}b_i^{\rm win})^2\le e V^2$，$E\sum_i (b_i^{\rm win})^2\le C V$。这里各根的报告分别按本来的 FK 抽取，不把不同根的余图接在一起。[商图单步与开闭预测差](cluster-magnetic-prediction.md)

特别是 [实际 FK 热公式 (11)](free-cluster-merger.md) 中的直接邻簇合并项 $D_{\rm adj}$ 满足

$$
    D_{\rm adj}\le\sum_x E_\beta\sum_j a_j\le C V^{5/4}e^{1/4},
       \qquad \frac1V\int_b^c D_{\rm adj}\,d\beta
                       \le C e^{1/4}\delta V^{1/4}=R^{-3/8+o(1)}
                       \quad\text{或更小}.                          \tag{8}
$$

从完成的物理根簇向一个不同簇的每枚实边都曾被查且关闭。给定此前史与闭边报告，在同一余边构型上强制打开此边即可接入对侧簇的 $B$ 质量。FK 的条件开端对其余边支配闭端，所以这一直接新增量的条件均值至多 $a_j$；其报告概率不超过一。对根和边求和正好支付两个窗方向的 $D_{\rm adj}$。随后用 (7)。故有无临界大簇，在此半壳段内直接开一枚邻键的异簇并项都只占 $o(1)$ 的宏观增量。其余的 $\operatorname{Cov}_\phi(Z,N_{\rm same})$ 必须给出整份首阶。

## 固定根场以后，热响应在新站多远

把 (6) 的待查根钉为正。从根以外的自由单站看，商图是在原格删边、删站后加非负场 $h_z=\beta n_z$，$n_z$ 是余下 $vz$ 键的物理重数。既有热端均值 $r_j=m_y=\langle\sigma_y\rangle_h$。对根以外的未删实边 $g=zw$，有

$$
 0\le \partial_{J_g}m_y
   \le m_z\,G_c(y-w)+m_w\,G_c(y-z),\qquad
 0\le\sum_z n_z\partial_{h_z}m_y\le 1/\beta .                      \tag{9}
$$

第一项从 GKS 得非负，展开三阶累积量、用 GHS 及正场的截断协方差受同图零场二点上盖，再恢复原格即为右边。第二项在固定余边下沿射线 $\lambda h$ 用 GHS 凹性得 $\sum h_z\partial_{h_z}m_y\le m_y(h)-m_y(0)\le1$。故任意多已收缩根键的场强一起改变，每次查询也只花固定常数的热导数。此步依赖单根探索；把其它实际簇预先任意接线不能自动用同一正场上盖。

对 $l=R^\kappa$，定义 $p'_{j,{\rm far}}$ 为 $p'_j$ 中只让距 $y$ 超过 $l$ 的**未揭、两端均非已收缩根**的实边升温所给的部分；其余量包括显式 FK 赔率、全根的 pin 场、近区的未揭实键。两部分皆非负。每个固定 $\kappa<1/2$ 有

$$
 \frac{C_c-C_b}{V}
    =\frac1V\int_b^c \sum_{x\in A}E_\beta\sum_j
                      p'_{j,{\rm far}}\,a_j\,d\beta +o(1).          \tag{10}
$$

为证，只用 (9) 与 $m_z\le1$ 已能消去 $\kappa<1/4$。更强的范围需要把 $m_z$ 作为**该次真实报告的预测概率**：同温有 $m_z=\phi_\beta(z\in C_x\mid{\cal F}_{j-})$。在任何宿主中心及任意二幂 $1\le r\le C_MR$，以 $1-R^{-L}$ 的概率同时有

$$
   \max_{C}|C\cap Q_r|\le C_L\sqrt{\log(2+R)}\,(r^3 U_{Cr})^{1/2}.
$$

给定簇，各给独立公平号；格盒自旋和的偶矩支配最大簇质量的偶矩，其原 Ising Wick 上盖给次高斯尾，再对所有中心及尺寸取并。$L$ 可预先任意大，常数按它选定。由 MMS 与 $p_*=3/2$ 分壳得，在此事件上，对于所有 $C,y$，

$$
    \sum_{\substack{z\in C\\ |z-y|_\infty\le l+2}}
         q_c((|y-z|_\infty-2)_+)
                  \le C_\zeta\sqrt{\log(2+R)}\,l^{3/4+\zeta} .
$$

每个固定 $\zeta>0$ 均可用。对坏事件指示的后验概率用 Doob 极大不等式，除去概率小于任意反多项式的一批实际报告，余下每个前史上这个加权和的条件均值也受同阶上盖；极坏构型上的粗 $O(R^3)$ 可吸收。这样 (9) 中的近边导数和至多为 $R^{o(1)}l^{3/4+o(1)}$；严谨的幂选择是先留 $\zeta$ 再取 $R$。对每份固定温度和各根，这些概率/矩界一致，无需在连续温度轴上耦合全部报告。坏报告费用以 $O_M(R^3)$ 查询数、$O_M(R^3)$ 的每步导数及可任取的尾指数支付。由 (7) 和 Cauchy–Schwarz，漏掉的磁增量在 $V$ 单位至多

$$
 C_\zeta e^{1/4}\,\delta V^{1/4}
        \big[1+\sqrt{\log(2+R)}\,l^{3/4+\zeta}\big]+o(1).
$$

(1) 给 $\delta V^{1/4}\le R^{-3/8+o(1)}$，故选 $\zeta$ 足够小即得 (10)。它定位的是实际正积分；把该报告的根 pin 变动或截断半径内的局域格点作用解释为宏观增量的主要来源，都与 (10) 不相容。[真实自由簇的同时局部质量界 (2)](free-cluster-cut.md)

$p'_{j,{\rm far}}a_j$ 有同一商图上的有源读数。对某远边 $uv$、商图根 $v_0$，$\partial_{J_{uv}}r_j$ 的两项分别是 $G(v_0,u)G(y,v)$ 乘 $v_0u,yv$ 两源并图中 $v_0$ 与 $y$ 分离的概率，及其交换。$a_j$ 的分子是 $\sum_{z\in B}[G(y,z)-G(v_0,y)G(v_0,z)]$，每项等于 $G(y,z)$ 乘一份 $yz$ 源加真空的并图避开 $v_0$ 的概率（这里指 $y$ 不连 $v_0$）。两次试验可在同一物理报告上独立做。因此 (10) 的磁增量同时要求一支避开已揭根的 $y$ 至远热边磁臂，以及另一次从 $y$ 至 $B$ 而避开该根的磁查询。控制这两个真实事件的联合费用仍需几何输入。

这些热记录还必须具有大的未查根边界。令 $n_j=\sum_z n_z$。对根场用 GHS，$m_z\le C\sum_w n_wG_c(z-w)$；与 (9) 中的另一磁腿卷积，在该宿主的两根截断泡上用 Cauchy–Schwarz 给 $p'_j\le C_M(1+B_{C_M R}n_j)$。因此对任意 $\eta>0$，在 (10) 只保留 $n_j\ge R^{3/8-\eta}$ 也只损 $o(1)$。所舍部分用这一上盖和 (7) 支付，因 $B_{C_MR}=R^{o(1)}$。所数的是当时实际的未查原键重数；可以改变探索政策，此限制仍落在承载该政策正热响应的同一批报告上。

## 单个跨窗簇质量的两温判据

可以完全用两个端点给 $e$ 定价。对每个 $x\in A$，$P_{\beta,x}$ 为单个标量 $K_x$ 的律，置

$$
  d_x^2=\sum_{k\ge0}\big(\sqrt{P_{b,x}(k)}-\sqrt{P_{c,x}(k)}\big)^2 .
$$

对 $(P_c-P_b)K_x=(\sqrt{P_c}-\sqrt{P_b})(\sqrt{P_c}+\sqrt{P_b})K_x$ 在 $x,k$ 上求和并用 Cauchy–Schwarz，再用 (7) 对单根终质量二阶矩的估计，有

$$
     e\ge c_\eta\,
          \frac{V}{\big(\sum_{x\in A}d_x^2\big)^2}
                  \qquad (C_c-C_b\ge\eta V).                       \tag{11}
$$

只要平均单根标量的 Hellinger 距离平方至多 $C\sqrt{U/R^3}$，临界双侧大簇就有正供应。该量只读是否碰到 $B$ 及碰到以后有多少站。若 $q_i=P_{i,x}(K_x>0)$，它精确等于两端 Bernoulli 命中指标的 Hellinger 距离平方加 $\sqrt{q_b q_c}$ 乘两份命中后质量律的 Hellinger 距离平方。

还有只须在普通临界报告上核查的充分上盖。给定同一历史，首先将根钉正，在余格中**仅**把距 $y$ 大于 $l=R^\kappa$ 的自由内部键从 $b$ 升至 $c$，根场仍为 $b n_z$，其余内部键仍为 $b$。以 $\delta^{\rm ext}_j$ 表新站磁化 $m_y$ 在这两份正场 Ising 律之间的差，逐项非负。对任意固定 $\kappa<1/2$，

$$
       \frac{1}{\sqrt V}\sum_{x\in A} d_x^2
       \le C\,\frac{1}{\sqrt V}\sum_{x\in A}
                    E_{c,x}\sum_j(\delta^{\rm ext}_j)^2+o(1).       \tag{12}
$$

$E_{c,x}$ 是只探一枚真实临界根簇的前史律。右端有界就足够给大簇；反过来，无大簇时右端的实际平方和在 $\sqrt V$ 单位至少以 $c/\sqrt e-o(1)$ 增长。这与要求上盖整段似然导数的绝对值不同。

证明时标量报告的数据处理给 $d_x^2\le D_{\rm KL}(\mathcal R_{c,x}\Vert\mathcal R_{b,x})$。逐个前史的 Bernoulli 相对熵至多 $C(p_{j,c}-p_{j,b})^2$，因为在整个温区开闭率均有固定正下盖。有限树形报告的链式公式正好按 $E_{c,x}$ 将它们累加。在刚才的非均匀端点已经先改变远边；再改变剩余近边，最后改变根场。由 (9)，这后两笔的均值差至多 $\delta$ 乘已证明的近边导数上盖加 $C\delta$。这里可以沿不同耦合剖面使用同一临界报告的预测上盖，因为由正场 GKS，混合模型的 $m_z$ 都不超过全冷商图的 $m_z(c)=\phi_c(z\in C_x\mid{\cal F}_{j-})$；其截断磁腿仍由原全格临界二点上盖。显式开率的变化也只有 $C\delta$。故 (12) 中漏去的平方总费用除以 $\sqrt V$ 至多

$$
        C_\zeta\delta^2\sqrt V\big[1+\log(2+R)\,l^{3/2+2\zeta}\big]+o(1)
                           =o(1).
$$

单根端点试验与 (10) 各有用途。前者允许中途的磁化响应出现后又消退，且对不同的第一根不共享一个余图；后者保留真正升温时同一份报告的正热权与磁预测跳跃。两式都已去掉显式局部开率、整根 pin 的场强变化，以及所述多项式半径内的热费用。目前缺少对剩余远边单根响应、或对 (2) 中宏观能量尾的充分上盖。

## 在齐次无限自由态上读到的远能量

有一项不需把有限盒能量协方差单调传至无限格的推论。在 $p_*=3/2$ 的这些真壳步上，存在严格亚临界的实际温度 $\beta_R\to c$、一对同向近邻键、一个轴向距离 $r=R^{1+o(1)}$，使

$$
           \operatorname{Cov}_{\mathbb Z^3,\beta_R}
              (\sigma_{g_-}\sigma_{g_+},\sigma_{g'_-}\sigma_{g'_+})
                                       \ge r^{-3-o(1)} .             \tag{13}
$$

这排除整段真实近临界热律上的统一上盖 $C(1+r)^{-3-\eta}$（任一 $\eta>0$）。两温度次序为先在每个严格亚临界点取无限体积，再送 $R$；(13) 没有把变温的能量相关认作同距的精确临界值。

直接在原无限自由态选取相距 $\asymp R$ 的两窗，$C_{c}-C_b\ge\eta V$。冷端改为 $b'=c-1/U$，有界热窗的原局部磁质量稳定给 $C_{b'}-C_b\gtrsim V$。对实际亚临界热导数，只将**被测能量**截在 $Q_D$，$D=\lceil(R+\xi_{b'})(\log R)^2\rceil=R^{1+o(1)}$；最后一式用端点 $U=R^{3/2+o(1)}$ 以及 $p_*=3/2$ 的 $\xi_{c-\delta}\le\delta^{-2/3-o(1)}$。在 $b\le\beta\le b'$，区外各键的磁热导数由两根跨配对磁腿乘积上盖，原亚临界指数移位和 MMS 使其总量比任何负幂都小（窗站数和 $\xi_{b'}$ 等因子均为 $R^{O(1)}$）。故截后仍给同阶净磁增量。这里始终是齐次模型，不把截断后的温度剖面用于磁观测。[原冷窗稳定 (1)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md) · [实际长度幂上盖 (3)](../../critical-3d-ising-free-tangent/work/ym-propagator.md)

用围住 $A$ 且不含 $B$ 的闭立方表面作 $S$。式 (11) 的 ES 分解及直接项的 FKG 比较可逐边只对 $Q_D$ 内能量求和，故本页 (2)–(4) 的推导用于这一部分导数。每个固定亚临界温度下触 $S$ 的簇几乎必然有限，余图自由；也可对固定温度和尺度先作自由耗尽。短壳估计中的 $z$ 只在 $Q_D$ 中，与 $S$ 距离为 $l$ 的站数至多 $C(R+l)^2$，于是 $\sum_{z\in Q_D}\Pr_\beta(z\leftrightarrow S)^{2/3}\le R^{5/2+o(1)}$。仍能删去任意固定 $m=R^\kappa,\ \kappa<1$ 以内的全部键能协方差。缓选 $\kappa_R\uparrow1$ 使实际短程长度误差仍趋零。该论证只需临界簇四次质量的一致上界，因而无需反设其趋零。

在 $Q_D$ 的余下 $O(\log R)$ 个壳中，最大的真实单位壳行质量在某个所选温度至少为 $R^{-o(1)}$，否则其实际温长乘 $|Q_D|^{1/2}$ 无法支付正常数；精确下盖为 $c/[(b'-b)^2|Q_D|\log(2D)]$。一壳内每个起点有 $O(r^3)$ 个终边，所以某对相距 $r$ 的真实键达到 (13) 的数值，其中 $R^{\kappa_R}\lesssim r\lesssim D$。在位移最大坐标的中分面用反射正 Cauchy–Schwarz，平面选整数或半整数使两键分处两侧。两侧各自与自身反射像构成同向轴隔的键对，键中心的取整只改 $O(1)$；至少一对达到原协方差下盖，得 (13)。原换源公式再表明，这个真实温度的两个交叉磁配对中，至少有一对的双近根分离率 $\ge r^{-o(1)}$：每条磁腿至多 $r^{-3/2+o(1)}$，两项均非负。

也可直接去掉能量接触项。令 $E_z=\sum_{j=1}^3\sigma_z\sigma_{z+e_j}$，$K_\beta(z)=\operatorname{Cov}_\beta(E_0,E_z)\ge0$。齐次亚临界时其 Fourier 变换绝对收敛。长程行质量受 $\sum_{|z|_\infty\ge m-O(1)}K_\beta(z)$ 支付。对三个轴及 $1\le t\le2$ 平均 $1-\cos(t z_j/m)$；当 $|z|_\infty\ge m-O(1)$ 时该平均有固定正下盖。因此还可取一枚上述温段内实际温度和一枚 $|k|=R^{-1+o(1)}$ 的轴向动量，使 $\widehat K_\beta(0)-\widehat K_\beta(k)\ge R^{-o(1)}$。固定接触对这份差完全消去。所示次幂读数仍可趋零；足以供给临界宏观簇的是 (2) 或 (12) 的相反方向估计。
