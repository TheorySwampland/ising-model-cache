# 在同一张物理壁上冻结稀疏端口

三维振幅刷新前的一步上，有限软场可以由真实硬钉格点实施，且同一批针脚在整段调温中均有效。全窗小簇时，泊松接点也可移到真正的两张壁上。把稀疏针脚补成整壁会改变达到固定壁自由能的实际耦合。下面给出这段差额的下界，以及从反方向测它时所得的四点判据。

## 体磁窗和两枚物理面

记 $u=u_R=\sum_{x\in Q_R}G_c(x)$、$h=u/R^3$。取 $H_r=u_r/r^{3/2}$ 刷新最大值之前的二幂步 $R$，故 $H_R\to\infty$，$u_{2R}/u_R\ge 2^{3/2}$，且 $u_s\le C(s/R)^{3/2}u$ 于 $1\le s\le R$。取两枚同心立方硬壁 $\Sigma_A,\Sigma_B$，例如 $Q_{\lfloor R/12\rfloor}$ 与 $Q_{\lfloor R/6\rfloor}$ 的边界。取二者之间一枚固定正比例厚、足以断开两侧的完整键带 $D$。参数 $k\in[0,\beta_c]$ 只改变 $D$ 中的原近邻耦合，其余物理键保持 $\beta_c$。两壁厚度和距离取整只差有界格数。

用 $A,B$ 表示两壁上自旋的面和，站权有界、非负，两面各有一片面积 $\asymp R^2$ 的正平台。可取各面的全指标，边棱的有界重数无影响。取原来宽度 $O(R)$ 的非负体窗 $f$，其正平台包含两壁及固定比例邻域，$V=G_c(f,f)\asymp R^3u$。记 $V_\partial=Ru$ 及
$$
 z(k)=G_k(A,B)/V_\partial,\quad
 d=-\kappa_{4,c}(f)/V^2,\quad e_R=E_{\phi_c^{\rm f}}\sum_Cm_f(C)^4/V^2 .
$$
同一归一化下，以 $A+B$ 和 $V_\partial$ 代替 $f,V$ 定义 $d_\partial,e_\partial$。两层处于原增长壳的固定距离范围，MMS 和壳质量给 $z(\beta_c)\ge c_0>0$，而 $z(0)=0$。在这些记录上，每个物理点到两壁站的临界二点行和至多 $Cu/R$。事实上距离为 $s$ 的二幂壳最多有 $Cs^2$ 个面站，每站二点至多 $Cu_s/s^3$。面方差也由 $CV_\partial$ 上盖。先写有限自由宿主，对固定 $R$ 作热力学极限。下述临界面迹可先在全格读取，再以任意预定精度选宿主。所有较小 $k$ 的正磁矩与普通无色 FK 均用临界上盖。[振幅新高与壳供给](wired-crossing-mass.md#目标子列应在哪些原尺度寻找) · [原面方差与体磁腿](../../critical-3d-ising-free-tangent/work/physical-seam-magnetic-mode.md#贴着真缝的磁模及外部体源)

临界两种面量分别满足
$$
 e_\partial\le C e_R^{1/9}\log(2+1/e_R),\qquad
 d_\partial\le C(d^{1/17}+R^{-1/4}).                                \tag{1}
$$
取一张面的磁和 $S$，用沿法向平移不超过 $\delta R$ 的面和的平均 $\bar S$ 近似。刷新前缀的真面迹给 $E(S-\bar S)^2/V_\partial\le C\sqrt\delta$，$R^{-1}\le\delta\le c$。对各面求有限和亦然。在格点上给这个尖锐指标作估计时，横向距 $r\le\delta R$ 的二点用 $C h(R/(1+r))^{3/2}$。较远位移的 $(\delta R)$ 次法向差分，用原梯度上盖 $C G(\lfloor r/4\rfloor e_1)/r$ 逐步求和。乘每个位移的 $O(R^2)$ 个格点后，二者均给 $C V_\partial\sqrt\delta$。[三维尖锐面迹 (1)](../../critical-3d-ising-lorentzian/work/sharp-time-trace.md)

在同一份临界普通 FK 图中，用 $x_C,y_C$ 表示簇在尖锐面和厚化面所带的质量，各除以 $\sqrt{V_\partial}$。原公平簇色给 $E\sum_C(x_C-y_C)^2\le C\sqrt\delta$。令 $Z=\sum_C(x_C-y_C)^2\le2\sum_C(x_C^2+y_C^2)$。着色及磁 Wick 矩给每个 $n$ 下 $E(\sum_Cx_C^2)^n\le (2n-1)!!\,C^n$，对 $y$ 也成立。因此 $Z$ 有一致指数尾，截在 $C\log(2/\delta)$ 即有 $E Z^2\le C\sqrt\delta\log(2/\delta)$。厚化面的逐站权在体规范中至多 $C f/\delta$，故 $E\sum_Cy_C^4\le C\delta^{-4} e_R$。取 $\delta\asymp e_R^{2/9}$ 得 (1) 首式。$e_R\ge c/R^3$ 由窗内至多 $CR^3$ 个簇及 Cauchy–Schwarz 保证取整。对于四点，尖锐及厚化面的归一四阶矩和二阶矩平方之差各至多 $C\delta^{1/4}$，用同一 $L^2$ 误差及一致六阶矩。厚化面的负四阶累积量由其非负四槽和体窗的 $C\delta^{-4}d$ 上盖。取 $\delta=\max\{R^{-1},d^{4/17}\}$，即得次式，小尺度取整常数吸收在 $C$ 中。各 $k$ 的未归一面簇四次和负四点都分别受临界值上盖，前者用 FK 增键，后者用 Ursell 增键。[Camia–Jiang–Newman 定理](https://arxiv.org/abs/2207.12247) · [证明勘误](https://arxiv.org/abs/2611.09151)

因此在 $e_R\to0$ 分支，[两源普通 FK 的 Poisson 定理 (10)](free-cluster-cut.md#没有宏观簇时两枚磁源实际接到哪些自由簇) 可以用在这两枚真正的分隔面。源场为 $t A/\sqrt{V_\partial}$、$t B/\sqrt{V_\partial}$。对 $m$ 个箱对，连同整份普通物理边报告，其真实双接点计数的逼近误差至多 $C[t^2\sqrt{m e_\partial}+t^4e_\partial]$，总 Poisson 均值为 $2t^2z(k)$。各面站权被同一个 $A+B$ 控制，证明不需要给面窗再套一个体积因子。若只知 $d\to0$，应使用 (1) 次式控制磁压力。它同样覆盖 $e_R$ 有正下界而[两钉方差差的加权份额 (9)](cluster-magnetic-prediction.md#穷尽普通自由簇后的两钉边界公式)趋零的情形。

## 同一份冻结的物理硬针脚

设 $w_x$ 为两面站权之和，$p_x=tw_x/\sqrt{V_\partial}$。每站独立取 Poisson 数 $N_x$，均值 $p_x$，将 $P=\{x:N_x>0\}$ 的原自旋真正钉住，内壁这一侧取正、外壁一侧分别取正或负。两种配分函数的对数比记为 $I_P(k)$，相应有限场的同反号对数比记为 $I_t(k)$。针脚个数的均值在下述范围内为 $\asymp tR^2/\sqrt{V_\partial}=t/\sqrt h$。普通端源与稀疏硬针每点的作用不同，以下估计比较它们的整张压力曲线。

对两种壁号之一 $\epsilon_x$，置 $L_P^\epsilon=E_k\prod_x(1+\epsilon_x\sigma_x)^{N_x}$，零次幂为一。各针脚的重数只在比值中给相同常数。Poisson 生成函数给 $E_P L_P^\epsilon=E_k\exp(\sum_x p_x\epsilon_x\sigma_x)$。两个独立的 $k$ 自旋副本 $\sigma,\tau$ 可用来计算二阶矩。在这两个已加软场的副本之间另加键 $\sum_xp_x\sigma_x\tau_x$，所得配分比就是 $E_P(L_P^\epsilon)^2/(E_P L_P^\epsilon)^2$。当 $K_0=Ct\sqrt h\le1/2$，对全部 $k$ 及两个壁号都有
$$
 \frac{\operatorname{Var}_P L_P^\epsilon}{(E_P L_P^\epsilon)^2}
 \ \le\ \exp\!\left[C\left(t^2\,\frac{R\log(2+R)}{u}
                             +t^3\sqrt h\right)\right]-1.           \tag{2}
$$
证明将复本间的正键乘 $s\in[0,1]$，对配分比取对数微分。设 $G=G_k$，$M=\operatorname{diag}(\sqrt p)G\operatorname{diag}(\sqrt p)$ 只取面支撑。面行和给 $\|M\|\le\sup_x\sum_y p_yG(x,y)\le K_0$。零权站略去。三维红外上盖 $G_c(x,y)\le C/(1+|x-y|)$ 以及每枚二幂面壳有 $O(j^2)$ 个站给
$$
       \operatorname{Tr}M^2=\sum_{x,y}p_xp_yG(x,y)^2
                    \le C t^2 R\log(2+R)/u .
$$
在两层的零场梯图上，Lebowitz 的逐边微分给二点矩阵微分上界 $G_s'\le G_s J G_s$（逐项），其中 $J$ 只连两层相同的面站，权为 $p_x$。有限非负矩阵的比较或 Neumann 级数给加权跨层对角和至多 $s\operatorname{Tr}M^2/(1-s^2K_0^2)$。对两层在源方向 $p$ 的总行和至多 $K_0/(1-sK_0)$。具体地，面上加权跨层块的上盖依次为 $sM^2+s^3M^4+\cdots$，加权行和逐次至多乘 $sK_0$。任意所用混场的跨层截断二点由 DSS 以上述零场二点上盖，其单体磁均值的绝对值由全正场磁均值上盖，后者至多为总行和。因此对数微分中磁均值乘积之和至多 $[K_0/(1-sK_0)]^2\sum_x p_x\le Ct^3\sqrt h$。在 $s$ 上积分即得 (2)。此处没有假设面磁场是高斯的。[任意场下的截断比较](https://arxiv.org/abs/2107.09243)

若 $t\ge1$ 且
$$
             t^4 R\log(2+R)/u+t^5\sqrt h\longrightarrow0,           \tag{3}
$$
则在同一批已冻结的随机针脚上，
$$
              \sup_{0\le k\le\beta_c}|I_P(k)-I_t(k)|
                     \ \xrightarrow{\ \mathrm{prob.}\ }\ 0 .        \tag{4}
$$
两曲线都随 $k$ 递增。对硬钉，把各侧的针脚分别认同为一枚自由根，壁费为根相关的两倍反双曲正切。有限软场同样用两枚自由辅助根，故均可用 GKS。没有针脚的一侧费用定义为零。有限场的总赔率由 $Ct^2$ 上盖。对确定的 $I_t$ 按值间隔 $\varepsilon$ 选 $O(1+t^2/\varepsilon)$ 个温度，(2) 及 Chebyshev 同时控制两号配分因子的相对误差。由 (3) 可令 $\varepsilon\downarrow0$ 足够慢，使所有网格误差依概率趋零。网格之间以单调性夹住。这个证明也适用从较低耦合到临界的任意确定逐键递增路径。由 $u\ge cR^{3/2}$ 及 $u\le CR^2$，任意 $1\le t\le R^\gamma$、$\gamma<1/10$ 均满足 (3)。在 $p_*=3/2$ 的这批记录上 $u=R^{3/2+o(1)}$，可取任意 $\gamma<1/8$。这些范围比较的是硬针脚与软磁场本身。要采用前一节的泊松计数或下节的二次压力，仍须相应的四次量小。

## 软端的符号信息由哪些实报告承担

将针脚先验 $\pi$ 按 $L_P^\epsilon/E_\pi L_P^\epsilon$ 重加权为 $\pi_\epsilon$，再给定针脚抽真正硬钉物理 FK 图 $\omega$。这时联合实验恰是原软端。确实给定原自旋 $\sigma$，每站 $N_x$ 独立 Poisson，强度为 $p_x(1+\epsilon_x\sigma_x)$。符号符合时的占用率 $1-e^{-2p_x}$ 正是实接键率。若用原先验冻结针脚，两个联合实验的全变差最多为式 (2) 右侧的平方根的一半。因此小簇支上的泊松定理可直接转给随机针脚加原硬钉物理边的联合实验，额外误差仅为这项全变差。对一组固定或足够慢增加的温度，能选同一组针，使多个不同物理簇同时真接两侧的高概率事实成立。固定针脚后，命中数是物理图的函数。与全图独立的泊松数是对随机化前述全部针脚后的比较。[实际磁源接点与删除后存活 (10)–(12)](free-cluster-cut.md#没有宏观簇时两枚磁源实际接到哪些自由簇)

上述带针脚的联合报告记为 $Q_\pm(P,\omega)$，单独的物理边际为 $\phi_\pm$。$Q_-$ 等于 $Q_+$ 条件于没有物理簇同时碰到两侧实际针脚，因此两者的相对熵恰为 $I_t$。给定 $P$ 后，同一条件作用于真正硬钉的原物理图，费用为 $I_P$。反过来，若只读取整张物理边图，在 $t\ge1$ 的小簇范围有
$$
 D(\pi_-\Vert\pi_+)=o(1)\quad\text{于 (3) 下},\qquad
 0\le D(\phi_-\Vert\phi_+)\le C(t^2+t^4)\sqrt{e_\partial}.          \tag{4a}
$$
第一式用 $D(\pi_-\Vert\pi_+)=I_t-E_{\pi_-}I_P$。在一个温度上，设 (2) 的右端为 $\eta$，两号的对数配分误差超过 $\varepsilon\le1$ 的先验概率至多 $C\eta/\varepsilon^2$。用 $\pi_-$ 的密度再作 Cauchy–Schwarz，其概率仍至多 $C\eta/\varepsilon^2$。好报告的压力误差至多 $2\varepsilon$，坏报告用 $I_t-I_P\le Ct^2$。(3) 保证 $t^2\eta\to0$，可取足够慢的 $\varepsilon\downarrow0$。估计对 $k$ 一致。

对第二式，在原零场图上令 $\alpha_C=m_A(C)/\sqrt{V_\partial}$、$\gamma_C=m_B(C)/\sqrt{V_\partial}$。两号的物理边际密度分别正比于 $\prod_C\cosh[t(\alpha_C\pm\gamma_C)]$。令
$$
 K(\omega)=\sum_C\log\frac{\cosh[t(\alpha_C+\gamma_C)]}
                            {\cosh[t(\alpha_C-\gamma_C)]}\ge0 .
$$
于是 $D(\phi_-\Vert\phi_+)=I_t-E_{\phi_-}K$。在 $\phi_0$ 原零场 FK 律下，$\sum_C\alpha_C\gamma_C$ 均值为 $z(k)$，方差至多 $e_\partial$。正参数的逐簇 Taylor 界给 $0\le 2t^2\sum_C\alpha_C\gamma_C-K\le C t^4\sum_C(\alpha_C+\gamma_C)^4$。为了估计 $D(\phi_0\Vert\phi_-)$，先把正向压力用单变量 Wick 上盖，减去下节 (5) 得反向压力的二次近似上盖。原图平均对数密度由 $\log\cosh x\ge x^2/2-x^4/12$ 下盖，二次项相消，故该熵至多 $Ct^4e_\partial$。这里临界 $d_\partial\le2e_\partial$ 来自普通簇着色。将 $K$ 从上截在 $2t^2z(k)$，用 Pinsker 移动到 $\phi_-$，代入 $I_t\le2t^2z(k)$ 得 (4a)。当 $t^8 e_\partial\to0$ 而 $t^2z(k)\to\infty$ 时，针脚位置单独的符号熵和物理边单独的符号熵均趋零。结合同一份针脚和实际物理簇，联合符号熵仍为 $2t^2z(k)+o(1)$。

## 整面与稀疏针脚达到同一赔率的两个耦合

以 $I_{\mathrm w}(k)$ 表示两枚真正硬壁的同反号配分差。将这两壁全部钉死以后，内域和外域的配分和各不依赖其唯一壁的正负，故它就是相同环带的物理硬壁费用。利用两正源之间的真实混场压力矩形，有
$$
        0\le 2t^2z(k)-I_t(k)\le C t^4d_\partial .                   \tag{5}
$$
矩形内截断二点上盖为零场二点，下盖为在两面施最大同号场的截断二点。零场与该场的总协方差损失由 $A+B$ 的 Lee–Yang 方差界支付。把零场未归一负四点以上端的临界值上盖即得。这个估计只用两面站权非负。[混场压力矩形式 (3)](../../critical-3d-ising-free-tangent/work/physical-seam-magnetic-mode.md)

整壁的另一方向可用任意试验场 $s\ge0$。同号源的 Lee–Yang 下界为 $\tfrac12s^2\operatorname{Var}_k(A+B)/V_\partial-s^4d_\partial/24$。异号源的压力由 FKG 的递增、递减因子比较及单面 Wick 上盖为 $\tfrac12s^2[\operatorname{Var}_k A+\operatorname{Var}_k B]/V_\partial$。从有限场到真正硬壁只须将两侧所有站至对应自由辅助根的耦合增到无穷，根相关单调。若某些权为零，亦可加上其余站。因此
$$
            I_{\mathrm w}(k)\ge \sup_{s\ge0}
                   [s^2 z(k)-s^4 d_\partial/24]
                         =6z(k)^2/d_\partial .                       \tag{6}
$$
以普通 FK 簇着色、Jensen 及 $\log\cosh x\ge x^2/2-x^4/12$ 替代 Lee–Yang，同一证明给 $I_{\mathrm w}(k)\ge 3z(k)^2/e_\partial$。对位于两个真正分隔面内外的宽体窗也可使用这两条下盖，只需先认同这两张物理面，内磁根、内壁、外壁、外磁根三段串联使两磁根相关至多为环带壁根相关。因此在临界且体窗跨磁量有固定归一份额时，[原入口数 (3k)](annular-wall-budget.md#在真实入口选热端消去全部内部中继)的低尾至多 $\exp(2\beta_c K-c/e_R)$ 于至多 $K$ 个真着陆。泊松多簇分支的作用方向由此确定。

对任一 $k_2\ge k_1$，在 (4) 的好针脚上有
$$
 \left[\frac{I_P(k_2)-o(1)}{2t^2}-C u(k_2-k_1)\right]_+^2
                  \le \frac{d_\partial}{6}\, I_{\mathrm w}(k_1).     \tag{7}
$$
这里的 $o(1)$ 是同一路径上统一的加性压力误差。确实 $z(k_2)\ge[I_P(k_2)-o(1)]/(2t^2)$。对 $D$ 的 $O(R^3)$ 枚真键作 Lebowitz 热微分，每条键两磁腿各由 $Cu/R$ 上盖，除以 $V_\partial=Ru$ 即得 $0\le z'(k)\le Cu$。再用 (6) 得 (7)。

取 $t$ 为足够大的固定数使 $2t^2c_0>2$。在 $d\to0$ 的分支，两曲线均从零达到一。更一般可使 $t\to\infty$，保留 (3) 和 $t^4d_\partial=o(1)$。令 $k_{\mathrm w}$、$k_P$ 分别为整面和同一批稀疏硬针脚首次达到一的耦合。整面包含所有针脚，故 $k_{\mathrm w}\le k_P$。在同一份高概率针脚上，
$$
 \begin{aligned}
 I_P(k_{\mathrm w})&\le 2t^2\sqrt{d_\partial/6}+o(1),\\
 I_{\mathrm w}(k_P)&\ge (1-o(1))\,\frac{3}{2t^4d_\partial},\\
 u(k_P-k_{\mathrm w})&\ge c/t^2-C\sqrt{d_\partial}.
 \end{aligned}                                                       \tag{8}
$$
这个差额可由环带中同一批真实近邻能量计量。对 $S=\mathrm w,P$ 令 $L_S(e,k)=\langle\sigma_x\sigma_y\rangle_{S,++}-\langle\sigma_x\sigma_y\rangle_{S,+-}$，其中 $e=xy\in D$。在这份已选针脚上 $\sum_{e\in D}L_S(e,k)=I_S'(k)$。故 (8) 也给
$$
 \int_{k_{\mathrm w}}^{k_P}\sum_{e\in D}
                 [L_{\mathrm w}(e,k)-L_P(e,k)]\,dk
       \ge (1-o(1))\,\frac{3}{2t^4d_\partial}-2 .                   \tag{9}
$$
两端均使用原硬钉 Gibbs 律，逐键差的符号无须预设。在稀疏面首次传递固定赔率之前，完整壁已经积累上述额外热量。固定 $t$ 时两门槛至少相距 $c_t/\chi_R$ 的实际带耦合。

反过来，如果在同一批增长尺度的式 (4) 典型针脚上，两物理壁费在 $o(1/\chi_R)$ 的间距内都达到一，(7) 就给 $d_\partial\ge c/t^4$。由 (1) 可得 $\limsup d\ge c' t^{-68}$，$t$ 固定。若在相同两门槛之间能直接证明 (9) 的有号积分有界，也排除了 $d\to0$。结合[普通簇与两钉方差的公式 (9)](cluster-magnetic-prediction.md#穷尽普通自由簇后的两钉边界公式)，同一尺度的宏观簇质量及其加权两钉响应必须同时供给正份额。这两项原三维输入目前均待证明。单从小簇下的面泊松强度和真实硬针脚匹配，得到的是 (8)–(9) 所示的分离。
