# 一枚普通奇簇的体量与必经键的磁损

在三维单位最近邻、零场、精确临界无限自由态，设全尾 $q(r)=G(0,re_1)\asymp(1+r)^{-3/2}[\log(2+r)]^\alpha$。记 $L_R=\log(2+R)$，$u_R=\sum_{Q_R}G$、$h_R=u_R/R^3$、$J_R=u_Rh_R\asymp L_R^{2\alpha}$、$B_R=\sum_{Q_R}G^2\asymp L_R^{2\alpha+1}$。取**一份**普通零源电流，只留奇重数的格键。$N=|C_0|$ 是原点在这张奇图中的分量站数，孤点取一。两个可在未偏、无外标的同一律中检验的结论为
$$
 \begin{split}
 EN<\infty\quad&\Longrightarrow\quad \alpha\ge13/45,\\
 89/390\le\alpha<13/45\quad&\Longrightarrow\quad
 \liminf_{R\to\infty} E\!\left[N\,;\,L_R^\delta<N\le u_R L_R^\lambda\right]
                     \ge\kappa^{-1}>1,                               \tag{1}\\
 &0<\delta<3(13/45-\alpha),\qquad
          \lambda>(390\alpha-89)/45 .
 \end{split}
$$
常数 $\kappa<1$ 只依原格单键强度与固定小立方。后一式对每个充分大尺度都要求一笔尚未被小分量承担的**未加权一矩**，不需要预设单色簇是否具有有限均量。此前双真空的 $E|K_0|=B_\infty$ 与这里的 $EN$ 是不同的量。[同一原格的包络分界及必经键门槛 (15)–(16)](native-layer-magnetic-amplitude.md#强钟余项对同一枚必经键的要求) · [单色奇簇已知的平方泡加权发散 (8)](vacuum-root-scale-flow.md#在一份齐次普通奇图上测壳质量)

## 大孔的磁损可由同一磁源的一访吸收

先在有限自由图作高温奇图展开。对非负磁窗 $Y=\sum f_a\sigma_a$、$V=G(Y,Y)>0$，按 $f_af_bG(a,b)/V$ 抽有序两端，再取一份 $ab$ 奇图，$S$ 为标记的裸奇分量。重合磁端时保留该站的普通分量。对任意确定有限站集 $A$，定义 $Q_A(Y)=V-G_{H-A}(Y,Y)$，删掉的磁端权补零。对普通零源奇图的 $C_x$ 有
$$
 E_\varnothing Q_{C_x}(Y)=V\,P_{ff}(x\in S),\qquad
 Q_A(Y)\le V\,P_{ff}(S\cap A\ne\varnothing).                        \tag{2}
$$
对第一式，冻结零源奇图中的整个 $C_x$，将两磁端都放在余图，其配分恰计 $ff$ 源分量未含 $x$ 的图。第二式同理先揭尽所有碰到 $A$ 的零源奇分量，记其并为 $U$。则 $V P_{ff}(S\cap A=\varnothing)=E_\varnothing G_{H-U}(Y,Y)\le G_{H-A}(Y,Y)$。两式用的是同一奇边展开，没有正偶补边。[单整数色的对应删域恒等式 (5)](bare-root-neutral-energy.md#一色清除与真空孔的大小)

现取 $Y_R=M_{Q_R}$。记
$$
 m_R(x)=\frac{V_R}{u_R^2}P_{ff,R}(x\in S),\qquad
 m_R^*=\sup_{x\in\mathbb Z^3}m_R(x),\qquad
 p_R^*=\sup_{e\ {\rm 原近邻键}}\frac{\operatorname{Cov}_c(E_e,Y_R^2)}{u_R^2}.
$$
$m_R^*\le C$，因为给源补一份独立真空，一访的精确归一量为 $G(x,Y_R)^2/u_R^2\le C$。对所有连通 $A$、$|A|\ge2$，有严格的同图上盖
$$
                       Q_A(Y_R)/u_R^2\le\kappa |A|\,m_R^*.           \tag{3}
$$
给一对相邻站 $i,j$ 取一个包含它们的 $3\times3\times3$ 格点立方，固定磁端和立方内键以外的全部奇性。该立方有两棵边不交生成树。在第一棵全取奇边，再在第二棵上补唯一的奇性校正，使所得局部图符合每站的既定奇偶。给定外图该补全的条件概率至少为 $\rho=[\tanh c/(1+\tanh c)]^{54}>0$，$c=\beta_c$。它连接立方全部站，只要某一可行补全能让 $S$ 碰到 $i,j$ 之一，此补全就能让两站都在 $S$。故 $P(i,j\in S)\ge\rho P(i\in S\text{ 或 }j\in S)$，对磁端和外图积分后仍成立。在 $A$ 的原格边中取极大不交匹配。由于度数至多六、$A$ 连通且有至少两站，它至少含 $|A|/12$ 对。每对的并访效率至多 $2m_R^*/(1+\rho)$，其余站各至多 $m_R^*$，代 (2) 可取 $\kappa=1-\rho/[6(1+\rho)]$。若只用普通并界，以下所有结论仍有 $\kappa=1$ 的版本。[小立方两棵原格生成树的确切证书](../../critical-3d-ising-lorentzian/work/four-arm-wiring.md)

这里必须允许上确界中的热键远离 $Q_R$。存在固定整数 $C_0$，每个大 $R$ 都有
$$
                         (p_R^*)^4\le C B_R^{-1}m_{C_0 R}^*.          \tag{4}
$$
为证，固定任一位置的定向键 $e$，将 $e,Y_R$ 一起平移全部 $z\in Q_R$。$Y'=Y_{C_0R}$ 盖住全部平移窗，故每个 $e'=e+z$ 有 $H_{e'}(Y',Y')\ge H_e(Y_R,Y_R)$，其中 $H_e(Y,Y)=\operatorname{Cov}(E_e,Y^2)$。记 $F_i=G(i,Y')$。对 $e'=ij$，原首次命中下界的该项为 $c_1 H_{e'}^4/(F_i^3F_j g_{e'})$，$g_{e'}$ 是一枚 $fi$ 裸奇根删掉后从 $j$ 出发的相对磁行和均值。奇边桥恒等式恰给 $2\tanh(c)F_iF_j g_{e'}=V' P_{ff,Y'}(e'\text{ 为必经奇边})$。必经事件蕴含 $i\in S$，又 $F_i\le C u_R$ 在全格一致，故每个分母均至多 $C u_R^4 m_{C_0R}^*$。相加 $|Q_R|$ 项，与 $-\kappa_4(Y')\le C (J_R/B_R)(R^3u_R)^2$ 比较即得 (4)。整个证明不需要平移后的 $e'$ 仍在磁窗内。[同一裸奇源的逐键恒等式 (2)、同窗四阶 (3)](native-layer-magnetic-amplitude.md) · [保留删后磁腿的首次命中 (11)](current-encounter.md#从普通-fk-割键到四磁源首次命中)

## 有限均量时的逐半径上盖

若 $EN<\infty$，取固定 $K$ 使 $\kappa E[N;N>K]<1/2$。当 $N\le K$，将 $C_x$ 的全部入射键减弱至零，至多 $6K$ 键。沿途每个热导的未归一分离权不超过原图权，分母所需的双配分比至多 $e^{12cK}$。末端孤站带走的磁方差至多为 $K$，故这部分 $E Q_{C_x}/u_R^2\le C_K(p_R^*+u_R^{-2})$，一致于 $x$。原窗内取一枚近邻键，只留重合的磁端就有 $p_R^*\ge c_2/u_R$。大根应用 (3) 并在 (2) 的第一式取全格上确界，得 $m_R^*\le C_Kp_R^*+\frac12m_R^*$。合入 (4)，
$$
 \begin{gathered}
 (p_R^*)^4\le C_K B_R^{-1}p_{C_0R}^*,\qquad
                 p_R^*+m_R^*\le C'_K B_R^{-1/3}.                    \tag{5}
 \end{gathered}
$$
迭代时 $B_{C_0^jR}\ge B_R$，常数以 $1/4+1/4^2+\cdots=1/3$ 入幂，末项 $p_{C_0^jR}^*$ 一致有界，故 (5) 保留常数倍。对上一稿 $Q_{6R}$ 普通源的必经键数 $N_{\rm br}(Q_R)$ 及大奇根的实际磁损 $z_R(s)$，由必经边在 $S$ 内及 (3) 分别得到
$$
 b_R=\frac{E N_{\rm br}(Q_R)}{u_R}\lesssim B_R^{-1/3},\qquad
 z_R(s)\le C_K B_R^{-1/3}E[N;\operatorname{rad}_0C_0\ge s]
     =o(B_R^{-1/3})\quad(s\to\infty).                               \tag{6}
$$
第二式保留原大根和恢复后的原磁窗，适用于同时 $R,s\to\infty$ 的任意取法。由强钟判据，若 $0\le\sigma\le1$ 且 $b_r\lesssim(\log R)^{-\sigma}$ 在一列 $[c_1R/L_R^{K_0},C_1R]$ 的整窗成立，则 $\alpha\ge(89+45\sigma)/390$。所有 $\alpha<13/45$ 都可代入 $\sigma=(2\alpha+1)/3<1$，得到 $\alpha\ge13/45$ 的矛盾。这里的热估计与普通奇簇均在精确临界取得。[有限真孔的热恢复与重合端的正下盖](vacuum-root-boundary-response.md) · [强钟的同窗门槛 (16)](native-layer-magnetic-amplitude.md#强钟余项对同一枚必经键的要求)

## 只保留普通奇图的一段体量

对 (1) 第二式允许 $EN=\infty$。设在某列 $R$ 上 $E[N;K<N\le M]\le a<\kappa^{-1}$，其中 $K=\lfloor L_R^\delta\rfloor$、$M=u_R L_R^\lambda$。固定任意整数 $j$，让 $r$ 遍及 $[c_1R/L_R^{K_0},C_1 C_0^jR]$，全部这些 $r$ 使用同一对 $K,M$。中档由 (3) 付至多 $\kappa a\,m_r^*$。大于 $M$ 的原根用 $Q_C(Y_r)\le V_r$ 及双无源原点簇的真实体量尾，至多付
$$
 C h_r^{-1}\frac{[\log(2+M)]^{2\alpha}}{M}
                 \le C_j L_R^{-\lambda}.                            \tag{7}
$$
这里 $h_r^{-1}\lesssim_j h_R^{-1}$，且 $h_R u_R=J_R\asymp L_R^{2\alpha}$。普通奇图是双无源并图的子图，因而这一远尾上盖已由原两点支付。[未偏双无源簇的全尾双侧界 (7)](ordinary-vacuum-mass-spectrum.md#原格自身的双侧体量界与方差损选根)

还需在 $K$ 增长时支付小根。在独立普通临界 FK 中，取最小整数 $T\ge4K+8$ 使 $C K b_+(\lfloor T/4\rfloor)\le1/2$，$b_+$ 为正边界立方的中心磁化。$b_+(t)\le t^{-3/4+o(1)}$ 给 $T\le K^{4/3+o(1)}$。任何 $N\le K$ 的根都在 $Q_K(x)$，这枚独立 FK 从该根不达到 $x+\partial Q_T$ 的概率至少为一半。先撤掉磁窗在 $x+Q_T$ 内的源。恢复时，普通奇根可嵌在双无源整根 $K_x^{00}$ 中，$Q_{C_x}(Y_r)-Q_{C_x}(Y_{r,{\rm 外}})$ 逐磁端由整根同一差额上盖。双无源准确一访使恢复费均值至多 $C u_r u_{2T}$，一致于 $x$。对余下外源使用同一 FK 决策树，只查被孔内各站的真实簇连到的键，确定 $A=C_x$ 的热费至多 $C p_r^* |A| u_{3T}$ 个 $u_r^2$ 单位。$E[N;N\le K]\le B_K$，因为这些站均在 $x+Q_K$，普通奇根的一访受双无源的 $G^2$ 上盖。三档合计并吸收中档给
$$
 m_r^*\le C_a\big[L_R^{2\delta+o(1)}p_r^*
                               +C_jL_R^{-\lambda}\big].              \tag{8}
$$
$u_{2T}/u_r$ 为 $R$ 的负幂，每个有限扩窗上一致。$T,K$ 由同一真实临界律选取，(8) 的 $o(1)$ 对该窗内的 $r$ 一致。[普通 FK 的查键界 (2) 及恢复两枚真磁端 (11)](vacuum-root-boundary-response.md#对普通根先平均查键费再恢复孔内的磁端)

记 $P=2\alpha+1$。从 $p_r^*\le C$ 出发，在 (4)、(8) 间来回取任意固定次数，每次只放大半径 $C_0$。若 $m_r^*\le L_R^{-v+o(1)}$，则下一轮给指数 $\min\{\lambda,(P+v)/4-2\delta\}$。从 $v=0$ 开始，此迭代收敛到 $\min\{\lambda,(2\alpha+1-8\delta)/3\}$，在 (1) 的参数范围该数为正。因而对小于这一极限的任意 $\sigma$，只需预定有限次，即在强钟的整段原窗获得 $b_r\lesssim L_R^{-\sigma}$。由 (1) 的严格参数界，此处可以取
$$
 \frac{390\alpha-89}{45}<\sigma<
       \min\!\left\{1,\lambda,\frac{2\alpha+1-8\delta}{3}\right\}.
$$
这与强钟判据矛盾，证 (1)。小孔、高于 $M$ 的大孔和中间的同一批普通奇簇没有按不同温度取样。

## 同一未偏体量窗在真实无序温度的下盖

写 $N_\beta$ 为单位最近邻、齐次耦合 $\beta$ 的普通零源奇图原点簇站数。对任意 $0<\beta<c$、$M\ge1$ 和任意只在 $N\le M$ 非零的非负根观测 $F$，
$$
 E_{\beta}F(C_0)\ge \exp\!\left[-3M\log\frac{\tanh c}{\tanh\beta}\right]
                          E_cF(C_0).                                  \tag{9}
$$
在有限图冻结根的站集 $C$ 与其上全部奇键 $\xi$，$z_H$ 记只用 $\tanh J_e$ 的高温偶配分。该记录的权是 $(\prod_{e\in\xi}\tanh J_e)z_{H-C}/z_H$。若 $e=ij$ 属于补域，则 $\partial_{J_e}\log(z_H/z_{H-C})=G_H(i,j)-G_{H-C}(i,j)\ge0$，因为两项的 $\tanh J_e$ 微分项相消。若 $e$ 触 $C$，导数是 $G_H(i,j)-\tanh J_e\ge0$，后式由保留该键自身的图给出。从 $\beta$ 增至 $c$ 时，补域配分比因而只会减小，且 $|\xi|\le3|C|$。对所需的有限记录求和并自由耗尽即证。这里调的是全格真实均温。

设 $89/390\le\alpha<13/45$，取 (1) 允许的任意 $\delta$，再预定 $\zeta>0$。对每一列 $t\downarrow0$ 都有
$$
 \liminf_{t\downarrow0}
 E_{c-t}\!\left[N_{c-t}\,;\,[\log(1/t)]^\delta<N_{c-t}
              \le\frac{1}{t[\log(1/t)]^\zeta}\right]\ \ge\ \kappa^{-1},
 \qquad E_{c-t}N_{c-t}\gtrsim\log^*(1/t).                             \tag{10}
$$
第一式取 $\delta'$ 严格介于 $\delta$ 与 (1) 的上端之间。令 $R$ 为 $u_R L_R^\lambda\le[t(\log(1/t))^\zeta]^{-1}$ 的最大整数，$\lambda$ 满足 (1)。$u_R\asymp R^{3/2}L_R^\alpha$ 给 $\log R\asymp\log(1/t)$，因此 $L_R^{\delta'}>(\log(1/t))^\delta$。在 (9) 对整个所选窗用同一个 $M=[t(\log(1/t))^\zeta]^{-1}$，指数损失为 $o(1)$。

对第二式，记 $H(X)=E_c[N;N\le X]$，$\log^*X$ 为将自然对数反复作用至不超过二所需的次数。在 (1) 固定 $\delta'<1$ 及 $\lambda$，按 $u_RL_R^\lambda\le X$ 选最大整数 $R$，有 $L_R^{\delta'}\ge\log\log X$。故每个充分大的 $X$ 都有 $H(X)-H(\log\log X)\ge\kappa^{-1}-o(1)$。每次跨两次对数求和，得 $H(X)\gtrsim\log^*X$。在同一温度 $\beta=c-t$，只需把 (9) 用在整个 $N\le M$ 的集合一次，得到 $E_{c-t}N_{c-t}\ge(1-o(1))H(M)\gtrsim\log^*(1/t)$。在一列真实无序温度，独立压低 (10) 的中档均量便排除相应包络；同一删孔不需要再作冷热耦合。现有的临界单色奇簇 $n^{-1+o(1)}$ 体量尾本身仍容许该增长，尚未证明 (10) 在原格上有严格反向偏离。[原点奇簇已知的体量幂 (5)](parallel-line-current.md#一枚预定键所属的真奇分量)

所有自由耗尽均在固定观测尺度先做。原临界普通奇图的根几乎必有限，固定磁端的奇图可由普通图翻转一条预定有限格路取样并作有限密度校正，故根事件与确定孔可先截半径再取极限。

## 两档原磁钟配准后的端值

[同一格温的强弱钟与必经键 (5)–(7)](matched-uniform-magnetic-exit.md#同一真实剂量的三项比较)将 (6)、(8) 所需的原热源门槛提高到 $\alpha\ge(19+9\sigma)/78$。其中 $\sigma$ 仍是同一列真实近宏观窗上 $b_r=O((\log R)^{-\sigma})$ 的指数。因此
$$
 \begin{split}
 E_c N<\infty &\quad\Longrightarrow\quad \alpha\ge11/36,\\
 19/78\le\alpha<11/36,\quad
 0<\delta<3(11/36-\alpha),\quad \lambda>(78\alpha-19)/9
 &\quad\Longrightarrow\quad
 \liminf_R E_c[N;L_R^\delta<N\le u_R L_R^\lambda]\ge\kappa^{-1}>1 .
 \end{split}                                                         \tag{11}
$$
第一行将 (6) 的 $\sigma=(2\alpha+1)/3$ 代入新门槛；排除 $\alpha<11/36$ 时有 $\sigma<1$。第二行用 (8) 的同一吸收迭代，从 $(78\alpha-19)/9$ 到 $\min\{1,\lambda,(2\alpha+1-8\delta)/3\}$ 的区间内取严格中间指数即可。由 (9) 的原温换权，(10) 也在 (11) 的整段 $\alpha,\delta$ 上成立，$\zeta>0$ 仍可预选。故 $19/78$ 的端值即使可能，未偏单色奇簇也必须具有发散的一矩并在指定的真实无序体量窗承担足额磁量。是否有这样的临界单色簇仍需独立判定。
