# 一张真实平衡自旋面的磁屏蔽

记 $c=\beta_c$，$G$ 为原零场无限体积自由态两点，$q(b)=G(0,be_d)$。在齐次最近邻原格只读第零格面 $\Pi$ 上的全部自旋 $\eta$。对于 $r\ge1$，取同一半空间中的两个体端 $a_r=(0,r)$、$v=(0,b+r)$，其中零表示横坐标。另记 $g_{b,r}$ 为删去第零格面、使正半空间边界自由后这两点的原零场关联。三维全高斯要求
$$
 \frac{E_\eta\operatorname{Cov}(\sigma_{a_r},\sigma_v\mid\eta)}
      {g_{b,r}}
 \ \le\ \frac{C b r q(\lfloor b/2\rfloor)}{\phi_b}
 \ \le\ r\,b^{-1/2+o(1)}\qquad(1\le r\le b).                       \tag{1}
$$
$\phi_b=c\sum_{i\in Q_b,j\notin Q_b,\,i\sim j}G_{Q_b}(0,i)\ge1$ 是通常的临界自由出口。$\eta$ 是同一份原平衡自旋上的一张面。这一估计在只有一张壁的真实图上比较两种读数，远端 $v$ 继续向正法向接着体格。取 $r=b^\gamma$、$0<\gamma<1/2$ 时，两枚原磁端同壁都有发散的幂次距离，筛选仍具严格幂差。[临界自由出口与有限集锐长](https://arxiv.org/html/2404.05700v2#S1.SS1) · [两张自由面的原四点及正场判据](film-surface-field.md)

## 自由端到深部和给定壁号后的两条原磁腿

先可将横截面取为任意含 $[-b,b]^{d-1}$ 的原点居中自由方形 $\Gamma$，法向取整条整数线，记其中磁核为 $q_\Gamma(n;x,y)$，两横址相同时也写 $q_\Gamma(n;x,x)$。给定 $\Gamma\times\{0\}$ 的真实自旋后，两个半柱各自在第 1 层受 $c\eta$ 的场，条件独立且互为镜像。于是对第 $r$ 层横址 $x$ 和第 $b+r$ 层横址 $y$，
$$
 E_\eta\operatorname{Cov}_{\Gamma\times[1,\infty),c\eta}
       (\sigma_{(x,r)},\sigma_{(y,b+r)})
       =q_\Gamma(b;x,y)-q_\Gamma(b+2r;x,y)\ge0.                      \tag{2}
$$
右边的后一项正是给定 $\eta$ 后两磁化乘积的原期望。左边逐壁号非负来自铁磁正关联。对有限横截面可直接用平稳的正转移链，亦可先在对称有限柱给中面自旋再取长柱极限。使横截面耗尽，得到全格的同式。对固定签号的条件期望，在临界点可从有限侧壁、顶壁逼近。极端外边界造成的差由零场全正、全负外壁的磁化差上盖，后者趋零；此界对于固定在第零面的符号一致。[任意共同外场与外壁影响比较，Ding–Song–Sun](https://arxiv.org/abs/2107.09243)

正转移归一为 $0\preceq T\preceq1$，在两个端向量之间有 $T^b(1-T^{2r})$。留两边各 $\lfloor b/4\rfloor$ 层，剩余算子范数至多 $Cr/b$，由 $\sup_{0\le t\le1}t^{b-2\lfloor b/4\rfloor}(1-t^{2r})\le Cr/b$。两端范数的平方均是横址固定的轴向磁腿，由全格 $q(2\lfloor b/4\rfloor)$ 上盖。取整常数可用一枚真键消去。另一方面，将 $Q_b$ 居中放在 $v$，其底面在高度 $r$。整张底面至 $v$ 的磁量在自由半柱至少是 $\phi_b/(2dc)$。真自由方柱内，横向逐坐标向中心折叠使这条腿在底面中心取最大；短侧镜像在长侧内，外缺键取零。因而在任何上述截面上都有
$$
 q_\Gamma(b;x,y)-q_\Gamma(b+2r;x,y)
        \le C(r/b)q(\lfloor b/2\rfloor),\qquad
 g_{b,r}^\Gamma\ge \frac{\phi_b}{2dc(2b+1)^{d-1}}.                 \tag{3}
$$
横向无限时第二式也由有限柱增域得到。(2)、(3) 给三维的 (1)。此处 $r$ 是距外壁的深度，两个原磁端之间的法向距离始终等于 $b$。[有限自由盒内的横向折叠 (5)–(6)](free-film-face-flow.md)

## 单壁的原四点读数和弱正场

在同一半柱或半空间，仅在第 1 层加场 $t\ge0$。写 $C^\Gamma_{b,r}(t)$ 为相应两端截断二点，$R^\Gamma_{b,r}$ 为 (2) 在中心两端的值除以 $g_{b,r}^\Gamma$。对 $t>0$、$s=\min(1,t^2/c^2)$，
$$
 \left[\frac{C^\Gamma_{b,r}(t)}{g^\Gamma_{b,r}}\right]^{1/s}
                         \le R^\Gamma_{b,r}\le1 .                    \tag{4}
$$
为证强场部分，对任意有限铁磁图及其实磁场向量 $h$，两份独立自旋报同号站集 $A$。给 $A$ 后，$\sigma$ 在 $A$ 中取双倍耦合、双倍场，在 $A^c$ 中取双倍耦合、零场。因而截断磁腿为随 $A$ 递减的 $2\mathbf1_{\{a,v\in A^c\}}G_{2J,A^c}(a,v)$ 的均值。给两份都加 $|h|$ 时，$A$ 的边际 $\propto Z_{2J,A}(2|h|)Z_{2J,A^c}(0)$ 正关联。其对数超模由 GKS 对各正键及非负场的混合导数、以及两站都在 $A$ 才保留内键得到。$h$ 律相对于 $|h|$ 律的密度 $\propto Z_{2J,A}(2h)/Z_{2J,A}(2|h|)$ 随 $A$ 增大而下降。新站孤立时其 $\cosh$ 因子在比中相消，恢复其键时绝对场下的键能支配有号场下的键能；此比较将两套自旋作和、差变量展开即可。由 FKG，固定 $c\mathbf1$ 给两端截断腿的值至多为任何同幅 $c\eta$ 的值，因此至多为 (2)。弱场部分沿用同一普通 $av+0$ 根删域后磁压差除以 $t^2$ 非增的逐根比较及 Jensen；$t\ge c$ 用 GHS。Ding–Song–Sun 对有号场的零场上盖给 $R^\Gamma_{b,r}\le1$。[同号域的比较与平方剂量插值 (3)–(5)](film-surface-field.md)

由 MMS 的 $G(0,x)\ge q(|x|_1)$，有 $q(\lfloor b/2\rfloor)\le C b^{-d}u_b$。故 (3) 在每个维数都给 $u_b\ge c_1 b^2\phi_b R_{b,r}^\Gamma/r$。在三维代原四点下盖，在每个厚度和每个以上横截面有
$$
   d_b\ \ge\ \frac{c_\varphi b\,\phi_b^2}{r^2 B_b}
                          (R^\Gamma_{b,r})^2
       \ \ge\ \frac{c_\varphi b\,\phi_b^2}{r^2 B_b}
                     \left[\frac{C^\Gamma_{b,r}(t)}
                                  {g^\Gamma_{b,r}}\right]^{2/s}.      \tag{5}
$$
$d_b$ 是原固定非负光滑体窗的负四阶除以原方差平方。$R^\Gamma$ 也可只取真实零场核，由两个未改温柱读出式 (2) 的轴向差及自由半柱的两点。对 $r=1$，在一列上原场比值 $R^\Gamma\gtrsim\sqrt{B_b}/(\sqrt b\,\phi_b)$ 即可闭合。若全高斯，单张正面使截断二点减半的首个剂量至多 $(c\sqrt{2\log2}+o(1))/\sqrt{\log b}$。四维真实模型的 $q(b)\le Cb^{-2}$ 与 $g^\Gamma_{b,1}\gtrsim b^{-3}$ 在此只强制有界比；一般维数相应的 $u_b^2/b^d$ 下盖含 $b^{4-d}$。[原宽窗下盖与 MMS (2)](bubble-four-point-bound.md)

## 全部平衡壁号的单站影响

在原全格固定 $v=(0,b+1)$。给定第零面号 $\eta$，令 $f_b(\eta)=E(\sigma_v\mid\eta)$，用上一节的半空间条件期望取其版本。以 $\eta^{z,\pm}$ 记只将第零面横址 $z$ 改成 $\pm1$，其余所有壁号原样保留。定义
$$
 I_b=\sum_{z\in\mathbb Z^{d-1}}
       E_\eta [f_b(\eta^{z,+})-f_b(\eta^{z,-})],\qquad
 A_b=\sum_{z\in\mathbb Z^{d-1}}[G(0,(z,b))-G(0,(z,b+2))].
$$
每项非负。两个量逐站可比，常数只依 $c$。为此在给定其余壁号的正半空间，先将第 1 层与所翻站相邻的 $w=(z,1)$ 的场置零，记此图的磁化为 $m_w$、$w,v$ 截断腿为 $C_0(w,v)$。置 $\tau=\tanh c$，对任一选定的符号有
$$
 f_b(\eta^{z,+})-f_b(\eta^{z,-})
          =\frac{2\tau C_0(w,v)}{1-\tau^2m_w^2},\qquad
 \operatorname{Cov}_{c\eta}(\sigma_w,\sigma_v)
          =\frac{(1-\tau^2)C_0(w,v)}{(1+\eta_z\tau m_w)^2}.          \tag{6}
$$
$(1\pm\tau m_w)$ 均在 $[1-\tau,1+\tau]$，故 (2) 在 $r=1$ 立即给比较。临界点有限能使单个翻号不改变壁号律的零测集。

$A_b$ 有一个与横截面无关的读法。格面 $[-M,M]^{d-1}$ 的自旋和除以站数平方根记为 $F_M$。令物理时间平移为 $T$ 的正转移表示。$\langle F_M,T^b(1-T^2)F_M\rangle$ 对 $b$ 完全单调，是 $A_b$ 各横移项乘重叠面积比例后的和。它在 $b=0$ 时是 $F_M$ 与其法向平移两格之差的方差的一半。真实格红外上盖使其一致有界，因为 $\lvert1-e^{2ik_d}\rvert^2/\sum_i(1-\cos k_i)\le8$，横向权的平方和为一。各项非负，正方块重叠比例随 $M$ 增至一。故 $A_b$ 有限且随 $b$ 非增，全维数有 $I_b\le C_c$。[MMS、红外界与正转移，§5](https://arxiv.org/html/1912.07973v4#S5)

在三维还可直接控制无限横面上的远尾。若主导的横向坐标 $z_i\ge L\ge b$，格面对角镜 $x_i-x_d=z_i-b$ 把 $(z+2e_i,b)$ 送至 $(z,b+2)$，原点与后一站在同一侧。MMS 给
$$
 0\le G(0,(z,b))-G(0,(z,b+2))
           \le G(0,(z,b))-G(0,(z+2e_i,b)).
$$
改变坐标符号可覆盖另三个主方向。固定另一横坐标 $j$，从 $z_i=\max(L,|j|)$ 望远镜至无穷，至多剩下两项，均不超过 $q(\max(L,|j|))$。内部区域 $|z|_\infty\le b$ 用 (3) 的正转移上盖。故对 $L\ge b$，
$$
 \begin{aligned}
 \sum_{|z|_\infty\ge L}
     [G(0,(z,b))-G(0,(z,b+2))]
      &\le C\left[Lq(L)+\sum_{m\ge L}q(m)\right],\\
 A_b&\le C\left[bq(\lfloor b/2\rfloor)+\sum_{m\ge b}q(m)\right].
 \end{aligned}                                                       \tag{7}
$$
下盖可从同一个全格核获得。对任意 $m\ge b$，沿 $b,b+2,\ldots,b+2m-2$ 求和后，只留 $|z|_\infty\le b$。用单调性及 MMS 得
$$
 m A_b\ \ge\
  (2b+1)^{d-1}[q(db)-q(b+2m)].                                      \tag{8}
$$
三维全高斯的剩余幂是 $q(t)=t^{-3/2+o(1)}$。取 $m=\lceil b^{1+\epsilon}\rceil$，第二个磁腿比第一个低严格幂，最后送 $\epsilon\downarrow0$。四维真实 $q(t)=t^{-2+o(1)}$ 时相同推理结合红外的 $A_b\le C$。由 (6)–(8) 在每个大深度有
$$
 \begin{array}{ll}
 I_b\asymp A_b=b^{-1/2+o(1)}, &d=3\quad\text{在全高斯反设下},\\
 b^{-o(1)}\le I_b\asymp A_b\le C,&d=4\quad\text{在真实临界点}.
 \end{array}                                                        \tag{9}
$$
若三维 $q(b)\asymp b^{-p}\ell(b)$，$1<p<2$、$\ell$ 正慢变，则 (7) 与 (8) 中取充分大的固定 $m/b$ 给 $I_b\asymp bq(b)$。四维使用的是原临界两点的对数精度下盖。[四维原两点的下盖，定理 1.4](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem4)

因而在三维，若每个 $\epsilon>0$ 的上盖 $I_b\le b^{-1/2+\epsilon}$ 中有一项沿一列失效，就排除所有子列高斯；同样可用严格小于 $-1/2$ 的幂检验 (9) 下端。$I_b$ 是逐一翻动真实平衡壁号时的非负总响应。对同尺寸的自由半柱，把全壁号撤去改在第 1 层从零施场，深部体站的线性响应至少为 $\phi_b/(6c)$。真实壁号在三维反设下所需的半幂抑制在四维没有出现。独立估计这个真实响应的衰减幂，或直接控制 (5) 中同一壁的抑制比例，仍是回原非高斯所需的输入。

## 同一张自由面给三个彼此分开的磁端

还有一项只在原零场铁磁图取数的绝对供应。取有限真自由盒 $D=[-b,b]^2\times[1,2b+1]$，$v=(0,0,b+1)$，只有底面 $P$ 用作磁源。写 $S=\sum_{x\in P}\sigma_x$、$\Phi=G_D(v,S)$、$m_*=\sup_{t\ge0}\langle\sigma_v\rangle_{D,t\mathbf1_P}$，令 $U_D=-\kappa_{4,D}$。这是以 $v$ 为心的原自由立方，故 $\Phi=\phi_b/(6c)$。离底面 $b$ 格处的 $m_*$ 至多是全正壁中心磁化 $b_+(\lfloor b/2\rfloor)$。对一枚真实 $vS$ 均配磁路先开其与场端相连的第一腿，在所余访表重测 $S$ 的零场方差；同一场端的三个配对等权，磁化不超过 $m_*$。由此在纯零场有
$$
 \frac{U_D(\sigma_v,S,S,S)}{\Phi}
       \ \ge\ 6e^{-2}(\Phi/m_*)^2
       \ \ge\ c_2\,\phi_b^2/b_+(\lfloor b/2\rfloor)^2 .             \tag{10}
$$
这里完整的实际场路论证给 $m_v(t)/[t\Phi]=E[M_l(tS)/M_0(tS)]$，且其负对数逐路至多为 $t^2[\operatorname{Var}_D S-G_l(S,S)]/2$；取 $t=e m_*/\Phi$ 并用 Jensen 即得。所有探针都留在同一有限盒。[真实磁路的混合四阶与磁化饱和 (9)–(10)](nested-face-return.md)

设 $L(s)=\max_{x\in P}\sum_{y\in P:\,|y-x|_\infty\le s}G_D(x,y)$。$U_D(v,a,x,y)\le2G_D(v,x)G_D(a,y)$ 等三个配对上盖均可用。若 $a,x$ 相距至多 $l$，在相应的两点乘积中先求 $y$，再数 $a$，全部近对至多为 $C\Phi(1+l)^2 L(2b)$。三枚面标交换可任取一对；若三标横径至多 $s$，用含 $G_D(v,a)$ 的上盖，先在 $a$ 邻域求 $x,y$，只花 $C\Phi(1+s)^2 L(2s)$。于是
$$
 \frac1\Phi\!\sum_{\substack{a,x,y\in P\\
               \min_{i\ne j}|i-j|_\infty>l,\quad
               \operatorname{diam}\{a,x,y\}>s}}\!\!\!
        U_D(v,a,x,y)
 \ \ge\ c_2\frac{\phi_b^2}{b_+(\lfloor b/2\rfloor)^2}
       -C(1+l)^2 L(2b)-C(1+s)^2 L(2s),                             \tag{11}
$$
其中最短距离取三个带标槽中的两槽，重复站的距离为零。三维反设给 $L(s)\le (1+s)^{1/2+o(1)}$，随 $s\to\infty$ 对盒宽统一。故对任意小的固定 $\epsilon>0$，可在 (11) 同时取
$$
              l=\lfloor b^{1/2-\epsilon}\rfloor,\qquad
              s=\lfloor b^{3/5-\epsilon}\rfloor .
                                                                         \tag{12}
$$
所留原四点除以 $\Phi$ 仍至少为 $b^{3/2-o(1)}$。每个厚度都成立，一枚体端到另外三端的距离本来至少是 $b$。沿面行和有界的尺度，(11) 允许三组面间距均超过 $b^{3/4-\epsilon}$。若把 $v$ 在距该壁 $\asymp b$ 的体窗内求和，在稍宽固定比例横截面为每个 $v$ 嵌入上述立方，逐槽负四阶的增域单调性保留这些下盖。$\Phi$ 是体端到壁的单份磁权；与四个固定分离体窗的方差规范相比，这项下盖仍可趋零。

## 在壁上只选两个相距很远的站

两磁端也可都放在同一张自由面。令 $H(t)=G_{\mathbb H}((0,1),(te_1,1))$（横向 $e_1$），$\eta$ 仍为原全格第零面的平衡号。在给这张真壁后两点的保留比为
$$
 P(t)=\frac{E_\eta\operatorname{Cov}_{\mathbb H,c\eta}
                   (\sigma_{(0,1)},\sigma_{(te_1,1)})}{H(t)}
     =\frac{q(t)-G(0,te_1+2e_d)}{H(t)} .
$$
切向轴的两格二阶差上盖使 $P(t)\le Cq(\lfloor a t\rfloor)/[t^2H(t)]$ 于某一固定 $a>0$。取原平方泡 $\mu_N$ 抽 $r$，[多厚度表面检验 (9)–(10)](surface-magnetic-scale.md) 已由体两点指定 $Q_r=r^{o(1)}$。于是全高斯时
$$
 \min_{\lceil r/Q_r\rceil\le t\le r}
       \frac{t P(t)}{u_t q(\lfloor a t\rfloor)}
               \longrightarrow0\qquad\text{依 }\mu_N\text{ 的概率}.
                                                                         \tag{13}
$$
确实在 $t u_tH(t)$ 取最大处，左边至多为 $C/[t u_t H(t)]$，而此最大值依泡概率发散。特别，若在一列泡的固定正份额上，于这些半径的全部所读 $t$ 有 $P(t)\ge c u_tq(\lfloor a t\rfloor)/t$，即得到原场非高斯子列。足够的严格幂版本是 $P(t)\ge t^{-1+\epsilon}$、$\epsilon>0$ 固定。实际判据对整个窗口取下界，不能只用其中一枚事后选出的 $t$。它需要的是单壁两枚普通表面站对于真实平衡壁号的截断腿保留率；两点首返磁路与独立双真空给出另一个可联测的热费。[切向磁差的轴向上盖](anisotropic-bond-channel.md#法向磁差及无迹量的全空间上盖) · [首返路在原图中实际接到的真空站 (5)–(7)](first-return-wall-pressure.md)

对深部体端，若只翻动原全格中有限面片 $|z|_\infty\le Kb$ 的站，记 (6) 中所余振荡之和为 $I_b(K)$，$K\ge1$。逐站的正转移上盖直接给 $I_b(K)\le C K^2b q(\lfloor b/2\rfloor)\le C K^2u_b/b^2$。在三维每个 $b$ 无条件有
$$
                 d_b\ge \frac{c_\varphi b I_b(K)^2}{K^4B_b}.         \tag{14}
$$
其余壁号始终按同一原全格平衡律取样，只有被翻的站限制在面片。若 $q(b)\asymp b^{-p}\ell(b)$、$1<p<2$ 且 $\ell$ 正慢变，(7) 的远尾和 (8) 给 $I_b(K)\asymp bq(b)$ 于任意充分大的固定 $K$。

## 真实壁号的影响落在哪些横向位置

在全格，令 $\Delta_b(z)=G(0,(z,b))-G(0,(z,b+2))$。若 $n=|z|_\infty\ge1$，沿实现 $n$ 的横轴作正转移，剩余坐标的相关由横向非负谱的 Fourier 变换给出。各坐标可独立反射，法向频率为 $\omega$ 的两槽因子之差满足
$$
 |\cos(b\omega)-\cos((b+2)\omega)|
           =2|\sin((b+1)\omega)\sin\omega|
           \le (b+1)(1-\cos(2\omega)).
$$
其余横坐标的余弦绝对值至多一。所得谱积分就是轴向两枚反对称格差的磁腿；两格切差由 $C n^{-2}q(\lfloor a n\rfloor)$ 上盖，$a>0$ 固定。于是在三、四维均有
$$
 0\le\Delta_b(z)\le C(b+1)n^{-2}q(\lfloor a n\rfloor),\qquad
 \sum_{|z|_\infty\ge L}\Delta_b(z)
               \le C(b+1)\sum_{n\ge L}n^{d-4}q(\lfloor a n\rfloor). \tag{15}
$$
以 $A_b$ 或 $I_b$ 归一为壁上的概率，用 (15) 扣除 $|z|>b^{1+\epsilon}$、用 (3) 的逐站界扣除 $|z|<b^{1-\epsilon}$，对每个固定 $\epsilon>0$，所余概率趋一。这在三维反设和四维实际临界都成立，所用的是各自 (9) 的总量。故一枚深度 $b$ 的探针将典型壁翻号的物理地址确定在横距 $b^{1+o(1)}$，三、四维不同的是总磁量。[横轴正谱与格切向二阶差](anisotropic-bond-channel.md#法向磁差及无迹量的全空间上盖)

在三维，还能在已识别出径向切核的尺度上标定振幅。设同一列 $b$ 有 $u_b\le C b^3q(b)$、$q(\lfloor b/2\rfloor)\le Cq(b)$，并有 $G(0,\lfloor b y\rfloor)/q(b)\to K(|y|)$ 于每个 $y\ne0$，局部收敛到连续径向核。取 $K(1)=1$，$K$ 在 $[1,\infty)$ 可微、$K(s)\to0$；实际的 Riesz 或正质量 Yukawa 切核及满足这些条件的质量混合均可用。则
$$
 \frac1{b q(b)}\sum_{z\in\mathbb Z^2}\Delta_b(z)\,
                   \delta_{z/b}(d\xi)
    \ \longrightarrow\
 \frac{-2K'(\sqrt{1+|\xi|^2})}{\sqrt{1+|\xi|^2}}\,d^2\xi,\qquad
                         \frac{A_b}{bq(b)}\longrightarrow 4\pi.       \tag{16}
$$
为证，法向距离在 $[b/2,2b]$ 时，真实法向二阶格差统一至多 $Cq(\lfloor b/4\rfloor)/b^2$。这里 $q(\lfloor b/4\rfloor)\lesssim q(b)$ 亦由 $u_b\le C b^3q(b)$、MMS 在一个小立方的下盖得到。先用法向步长 $\lfloor\alpha b\rfloor$ 的差商逼近一步差，再送 $\alpha\downarrow0$，扣去的一阶差商误差除以 $q(b)/b$ 至多 $C\alpha$。于是在任意固定横向紧块可用有界收敛作黎曼和。对 $n\ge b/a$，滑动红外及 MMS 给 $q(\lfloor an\rfloor)\le C u_{C n}/n^3\le C u_b/(b^2n)\le C bq(b)/n$。故 (15) 在 $L=Tb$ 的尾除以 $bq(b)$ 至多 $C/T$，未让遥远横址的磁量逸出。在极限中令 $s=\sqrt{1+|\xi|^2}$，总积分为 $-4\pi\int_1^\infty K'(s)\,ds=4\pi$。$\Delta_b(z)$ 恰为当次真实背景下的截断腿均值，或 (6) 中翻号幅度乘上给定壁号可读的有界正系数再平均。未加该系数的 $I_b$ 在此只断言双侧可比。式 (16) 数出各个宏观壁块所能接收的真实磁量；系数 $4\pi$ 来自径向核，式 (9) 的维数差另用临界两点幂。[滑动红外，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) · [原泡尺度的径向质量切核](marginal-kinetic-matching.md)
