# 精确临界的局部键能相关与有序侧的热质量

取三维最近邻、单位耦合的零场无限自由 Ising 态，$c=\beta_c$，$u_R=\sum_{Q_R}G_c$，$h_R=u_R/R^3$，$J_R=u_R^2/R^3$，$B_R=\sum_{Q_R}G_c^2$。对 $e=\{0,e_1\}$ 写 $E_e=\sigma_0\sigma_{e_1}$，$\mathcal E_x=\sum_{v\sim x}\sigma_x\sigma_v$，$K_c(z)=\operatorname{Cov}_c(\mathcal E_0,\mathcal E_z)$。$\mathcal E$ 每站计六个有向近邻。记 $C_{\rm b}(n)=\operatorname{Cov}_c(E_e,E_{e+n e_1})$，$\mu_{\rm b}$ 是同一固定纵向键在法向正转移中的中心化谱测度，以转移能量 $\lambda\ge0$ 为参数。

在平方边际 $p_*=3/2$，全部充分大的整数距离、全部充分小的正频率都满足
$$
     C_{\rm b}(n)=n^{-3+o(1)},\qquad
     \mu_{\rm b}([0,t])=t^{3+o(1)}.                                  \tag{1}
$$
固定局部键的方向也可横于测距方向。在 $q_c(r)=G_c(0,re_1)\asymp r^{-3/2}[\log(2+r)]^\alpha$、$\alpha>0$ 的分支，令 $g_n=\log(2+n)$，则
$$
 c_\alpha n^{-3}g_n^{-6\alpha-4}\le C_{\rm b}(n)
             \le C_\alpha n^{-3}g_n^{2\alpha}.                         \tag{2}
$$
因此若原临界固定键能在一列 $n$ 上有 $C_{\rm b}(n)\le n^{-3-\eta}$ 或 $C_{\rm b}(n)\ge n^{-3+\eta}$、$\eta>0$ 固定，则有原磁化场的非高斯子列。较慢衰减方向由已有的 Lebowitz 上盖即得。以下证明较快衰减方向以及三维厚壳中的真实临界热量。已知无序侧某些变温键对能达到距离的 $-3-o(1)$ 次幂；此处读数全在 $c$，两端保持固定格距。[变温热尾 (13)](thermal-cluster-length.md#在齐次无限自由态上读到的远能量) · [固定临界键已有的正谱及局部完备化](../../critical-3d-ising-non-gaussian-tangent/work/bond-spectral-gap.md) · [已闭合的严格磁分支](bubble-four-point-bound.md)

## 从整个磁窗选出同侧的两个外端

大 $R$ 用 $f=\mathbf1_{Q_R}$，$M_f=\sum f_x\sigma_x$。对固定近邻键 $e=\{u,v\}$ 取 $u=0$，深平台原热导数给
$$
 \sum_{a,b} f_a f_b T_e(a,b)
    =\operatorname{Cov}_c(E_e,M_f^2)\ge
                 c_1 u_R^2/(1+B_{C R}),\qquad
 T_e(a,b)=\operatorname{Cov}_c(E_e,\sigma_a\sigma_b)\ge0.             \tag{3}
$$
立方指示从上支配原光滑子平台的缩放，由正热导数逐项比较得到 (3)。定义 $\rho(a)=[G_c(u,a)+G_c(v,a)]/2$，$U=\sum f_a\rho(a)\asymp u_R$，$\pi(a)=f_a\rho(a)/U$。原热端的 Gram 表示给实 Hilbert 空间中的单位向量 $v_a$，有准确的
$$
              T_e(a,b)=\rho(a)\rho(b)\|v_a-v_b\|^2.                  \tag{4}
$$
确实 $-\kappa_4(\sigma_u,\sigma_v,\,\cdot\,,\,\cdot\,)$ 在后两槽半正定，由任意实场的截断协方差比较在零场求二阶导数得到。将其除以 $2\rho(a)\rho(b)$ 作 Gram 表示，再添一坐标 $[G_c(u,a)-G_c(v,a)]/[2\rho(a)]$。重复标号的四阶恒等式给每个向量范数为一，展开距离平方即为 (4)。[深平台逐键下盖 (1)](../../critical-3d-ising-spde/work/magnetic-thermal-window.md#深平台内每条键的下界) · [分离热端的真实 Gram 恒等式 (1)](../../critical-3d-ising-free-tangent/work/massive-fusion-bias.md#幸存端点中有一半保留原磁腿的单点律)

设 $n\ge1$，$R\ge C_0 n$，且
$$
             u_{C_0 n}\le \epsilon_0\,u_R/(1+B_{C R}).                \tag{5}
$$
$C_0$ 固定充分大，$\epsilon_0>0$ 固定充分小。对六个有向坐标方向 $\nu=\pm e_i$ 置 $H_\nu=\{a\in Q_R:a\cdot\nu\ge 3n\}$，$A=\bigcup_\nu H_\nu$。去掉任一端在 $A^c$ 的热量，在 (4) 的 $\pi\otimes\pi$ 单位中至多 $8\pi(A^c)\le C u_{C_0 n}/u_R$。故 (3) 留在 $A\times A$ 的归一热量至少为 $c/(1+B_{C R})$。

对任何正交的 $\nu,\nu'$，有 $\pi(H_\nu\cap H_{\nu'})\ge c_2>0$，不需正则两点。具体在任意 $C_0n\le r\le R$，在 $k=\lfloor r/12\rfloor$ 的 $\ell^\infty$ 格壳中选择两个所需有向坐标均大于 $k/2$ 的站，有至少 $c k^2$ 枚，每站到 $u,v$ 的 $\ell^1$ 距离均至多 $r$。MMS 给其 $\rho$ 至少 $q_c(r)$。每个 $k$ 最多使用十二次，而 $\sum_{r\ge C_0n}^R r^2q_c(r)\ge c[u_R-u_{C_0 n}]$，由另一侧 MMS 得到。这证明了固定的交区质量。

写 $I_\nu=\int_{H_\nu^2}\|v_a-v_b\|^2d\pi(a)d\pi(b)$，$\bar v_\nu$ 为该半空间内的条件均值。$\int_{H_\nu}\|v_a-\bar v_\nu\|^2d\pi(a)=I_\nu/(2\pi(H_\nu))$。在正交半空间的交区对三角不等式平方取平均，得 $\|\bar v_\nu-\bar v_{\nu'}\|^2\le C(I_\nu+I_{\nu'})$。相对的两方向可经一枚正交方向连接。再按包含各端的半空间分组，便有 $\int_{A^2}\|v_a-v_b\|^2d\pi(a)d\pi(b)\le C\sum_\nu I_\nu$。故至少一个半空间保留正常数倍的 (3)。改读 $\mathcal E_0$，各键热导数非负，且六个半空间的总热导由立方对称完全相等。于是对每个**预定的**有向坐标方向均有
$$
       \operatorname{Cov}_c(\mathcal E_0,M_{\mathbf1_{H_\nu}}^2)
                       \ge c\,u_R^2/(1+B_{C R}).                     \tag{6}
$$

## 在固定法向距离同时反射热源和磁平方

取镜面 $x_1=n/2$，$\theta(x)=(n-x_1,x_2,x_3)$。中心热源集 $P\subset\{|x_1|\le n/8,\ |x_2|,|x_3|\le R/4\}$ 为任意非空确定子集。令 $F=\sum_{x\in P}\mathcal E_x$，$Y=\sum_{z\in Q_{2R},\,z_1\ge2n}\sigma_z$。对每个 $x\in P$，以它为中心平移 (6) 的正向磁源被 $Y$ 支配，所以 $\operatorname{Cov}_c(F,Y^2)\ge c |P|u_R^2/(1+B_{C R})$。$F,Y^2$ 位于镜面两侧。中心化后用整数或半整数坐标面的反射正 Cauchy–Schwarz，
$$
 \operatorname{Cov}_c(F,Y^2)^2\le
 \operatorname{Cov}_c(F,\theta F)\operatorname{Cov}_c(Y^2,\theta Y^2).
$$
右端第二项至多 $\operatorname{Var}_c(Y^2)\le 2(\operatorname{Var}_cY)^2\le C (R^3u_R)^2$。所以当 (5) 成立时，
$$
        \sum_{x,y\in P}K_c(\theta y-x)
                 \ge c |P|^2\,\frac{h_R^2}{(1+B_{C R})^2}.           \tag{7}
$$
所有 $K_c(z)$ 都非负。取 $P=\{0\}$ 立即给法向轴上 $K_c(ne_1)$ 的下盖。每个 $K_c(ne_1)$ 只是固定半径内两组近邻键协方差的正和。原双自旋的局部完备化在这两处固定小盒内把任一项上盖于 $C C_{\rm b}(n)$。它保留两条穿越的外部分量，分别在近、远端的有界小盒内送到指定键的两个端点，代价与 $n$ 无关。取任意固定键方向均可做同一操作。[坐标反射正性](https://arxiv.org/html/1912.07973v4#S5.SS3) · [两处固定小盒的键比较 (5)](../../critical-3d-ising-non-gaussian-tangent/work/remote-anchor-contrast.md#3-a-canonical-actual-thermal-target-after-fixed-local-surgery)

取 $P=Q_{\lfloor n/8\rfloor}$，同一位移在 (7) 中出现不超过 $|P|$ 次。当 $R$ 满足 (5)，便有整个轴向厚壳的原热量
$$
 \sum_{\substack{|z_1-n|\le n/4\\|z_2|,|z_3|\le n/4}}
       K_c(z)\ \ge\ c n^3\frac{h_R^2}{(1+B_{C R})^2}.               \tag{8}
$$
取足整个比较宽度 $|x_2|,|x_3|\le R/4$ 的热源时，(8) 的切向范围改为 $|z_2|,|z_3|\le R/2$，右端可将 $n^3$ 换为 $n R^2$。这两式都定位在原温度的正常距，且已去掉能量的接触项。

在一般 $p_*=3/2$，取 $R=\lceil n^{1+\epsilon}\rceil$，任意先固定 $\epsilon>0$。$u_R=R^{3/2+o(1)}$、$B_{C R}=R^{o(1)}$ 使 (5) 在全部大 $n$ 成立。由 (7) 的单点版及 $\epsilon\downarrow0$ 得到 (1) 的相关下盖，同一方法给 (8) 的右端 $n^{-o(1)}$。相关上盖由 Lebowitz 及 $q_c(n-O(1))=n^{-3/2+o(1)}$ 即得。在 (2) 的包络，取
$$
       R=\left\lceil C_\alpha n g_n^{(2/3)(2\alpha+1)}\right\rceil .
$$
因 $B_{C R}\asymp g_n^{2\alpha+1}$，$C_\alpha$ 充分大即保证 (5)。将 $h_R^2/(1+B_{CR})^2$ 代入 (7) 即为 (2)，(8) 给定向厚壳至少 $c g_n^{-6\alpha-4}$ 的热量，允许切向宽到 $R$ 时至少 $c g_n^{-(10\alpha+8)/3}$。于是即使临界比热有限，它的空间协方差也没有任何有限的严格正阶矩；在任一坐标方向上，$\widehat K_c(0)-\widehat K_c(e_1/n)\ge c g_n^{-6\alpha-4}$，由 (8) 中的 $1-\cos(z_1/n)$ 有正下界得到。后一个 Fourier 说法以 $K_c$ 可和为前提。

固定纵键的正转移矩有 $C_{\rm b}(n+3)=\int e^{-n\lambda}\,d\mu_{\rm b}(\lambda)$。在 (1) 的一般端点，先以 $N=\lceil 10 t^{-1}\log(1/t)\rceil$，$\lambda>t$ 的贡献至多 $e^{-Nt/2}C_{\rm b}(\lfloor N/2\rfloor+3)$，取整只改常数。剩余质量及完整正矩的下盖给 $\mu_{\rm b}([0,t])\ge t^{3+o(1)}$；反向上盖由 $n=\lfloor1/t\rfloor$ 的同一矩直接得到。在 (2) 中改取 $N=\lceil C_\alpha t^{-1}\log\log(1/t)\rceil$，用 (2) 的上盖控制上述高频尾，可具体写成
$$
 \mu_{\rm b}([0,t])\ge
     c_\alpha t^3[\log(1/t)]^{-6\alpha-4}[\log\log(1/t)]^{-3}.      \tag{9}
$$
已知原近根接通还使 (2) 的热相关为 $o(q_c(n)^2)$。这些定量下盖仍允许热能量、磁平方泡及原磁化场的四阶具有不同的对数振幅。[固定近根的热相关上盖 (9)](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md#有限远端冷侧及固定磁源)

(5) 在三维还给一个没有两点分支假设的多项式下盖。红外界在 $Q_l$ 内给 $B_l\le Cl$，外面到 $CR$ 用 $C u_{CR}/l$ 支付，因此 $1+B_{CR}\le C_C\sqrt{u_R}$。Duminil-Copin–Panis 的临界点态下盖及三维壳 Cauchy–Schwarz 给 $u_R\ge c R^3q_c(R)\ge c R^{3/2}/\sqrt{B_{CR}}$，两式合在一起给 $u_R\ge c R^{6/5}$。于是 $u_R/(1+B_{CR})\ge c R^{3/5}$，而 $u_{C_0n}\le Cn^2$。取 $R=\lceil C_1n^{10/3}\rceil$ 代 (7)，得原模型无条件 $C_{\rm b}(n)\ge c n^{-16}$。这里使用了确定的宏观半空间交区，未预设两点有下幂律。[临界点态下盖](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem3) · [三维壳求和与临界磁量](bubble-four-point-bound.md#从原临界格点到场子列)

## 让近端由它自己的热响应付费

继续取 (2) 的正对数包络。在同一近邻键 $e$ 定义正的实测数
$$
 p_R=u_R^{-2}\operatorname{Cov}_c(E_e,M_{\mathbf1_{Q_R}}^2).
$$
对 $R\ge C_3 n$，$C_3$ 固定充分大，有
$$
   p_R\le C_\alpha\left[
       \frac{\sqrt{C_{\rm b}(n)}}{h_R}
        +\frac{u_n}{u_R}\,p_{\lceil8n\rceil}\right].                 \tag{10}
$$
为证仍用 (4)，保留原向量。在 $A^c\subset Q_{3n}$，不以向量范数一估价。取 $D=Q_{8n}$、$B=D\cap H_{+e_1}$。在 (2) 的包络，$B$ 占 $D$ 的原 $\rho$ 权一固定正比例。以 $\bar v_B$ 记其条件均值，$\bar v_A$ 记 $A$ 的条件均值。把 $D$ 的权归一后，其相对 $\bar v_B$ 的方差至多为 $C p_{\lceil8n\rceil}$，由 $B$ 在 $D$ 中的正常数质量与 (4) 即得。同时 $\pi(A^c)\le C\pi(B)$，且 $\|\bar v_A-\bar v_B\|^2\le\int_A\|v-\bar v_A\|^2d\pi/\pi(B)$。将这两笔用于 $\int_{A^c}\|v-\bar v_A\|^2d\pi$，得到全过程方差由 $C\sum I_\nu+C(u_n/u_R)p_{\lceil8n\rceil}$ 上盖。此时各正交交区在 $Q_R$ 内仍有正常数权，因为 $R\ge C_3n$。各 $I_\nu$ 用上节反射正不等式从上估计：$U^2 I_\nu=\operatorname{Cov}_c(E_e,M_{H_\nu}^2)\le C R^3u_R\sqrt{C_{\rm b}(n)}$。两处固定小盒的方向比较在六个方向一致。即得 (10)。

原首次命中下盖另给 $p_{\lceil8n\rceil}\le C(d_n/J_n)^{1/4}$。具体把这个热键及其整个磁窗一同平移 $Q_n$ 的各个站，用同一更宽的平台逐坐标上盖磁源。在该窗的首次命中式中，对 $c n^3$ 枚所选有向键求和，每项至少 $c u_n^4p_{\lceil8n\rceil}^4$，而其总量至多是宽窗的 $C d_n n^6 u_n^2$。因而取
$$
  R=\left\lceil C_4 n\,\max\{1,B_n p_{\lceil8n\rceil}\}^{2/3}\right\rceil
$$
可吸收 (10) 的第二项到 (3) 的一半。$p_{\lceil8n\rceil}\gtrsim B_n^{-1}$，所有这类 $R$ 与 $n$ 只隔 $\log n$ 的固定次幂，尺度间的对数因子一致可比。剩余项给
$$
 C_{\rm b}(n)\ \ge\
   \frac{c_\alpha h_n^2}{B_n^4p_{\lceil8n\rceil}^2}
   \ \ge\ \frac{c'_\alpha h_n^2}{B_n^4}\sqrt{\frac{J_n}{d_n}}
   \ \asymp_\alpha\
        n^{-3}g_n^{-5\alpha-4}d_n^{-1/2}.                            \tag{11}
$$
若有一列实际距离满足 $C_{\rm b}(n)\le C n^{-3}g_n^{-5\alpha-4}$，(11) 直接给同一列 $d_n\ge c>0$，故原场有非高斯子列。这项外部输入只读一枚固定键的临界两点。近窗的真实热读数 $p_{\lceil8n\rceil}$ 较小时，(11) 的第一项给更强的要求。[原本色首次命中及逐键四次幂 (11)](current-encounter.md#从普通-fk-割键到四磁源首次命中)

对整段尺度的热上盖还可以少付两份泡。若某正慢变函数 $\ell_E$ 使所有大 $n$ 有 $C_{\rm b}(n)\le C n^{-3}\ell_E(n)$，则必须有
$$
                \ell_E(n)\ \ge\ c_\alpha g_n^{-2\alpha-2}
                          \qquad(n\ \text{充分大}).                  \tag{12}
$$
确实取固定大整数 $D$，在 (10) 置 $n=\lfloor R/(8D)\rfloor$，第二个热半径 $8n$ 等于 $R/D+O(1)$。可直接在 $R=(8D)^jR_0$ 等比网作估计，也可取 $r_{j+1}=8\lfloor r_j/(8D)\rfloor$ 递降至固定尺度，取整时保持同一立方定义。于是 $p_{r_j}\le C_D\omega(r_j)+\theta_D p_{r_{j+1}}$，其中 $\omega(r)=\sqrt{\ell_E(r)}/g_r^\alpha$，$\theta_D\le C D^{-3/2}$，固定选择 $D$ 使其小于 $1/2$。$\omega$ 正慢变，在所有充分大 $r_j$，同一固定倍率的 $\omega(r_{j+1})/\omega(r_j)$ 小于 $3/2$。迭代得 $p_R\le C_D\omega(R)$；最后的几何余项是 $R$ 的一项负幂，对正慢变 $\omega$ 可吸收。再用 $p_R\ge c/B_R$ 即证 (12)。例如 $C_{\rm b}(n)\asymp n^{-3}g_n^{-b}$ 的全尺度组合只容许 $b\le2\alpha+2$。这个结论约束有两点包络的原模型本身；(11) 另外容许只在稀疏尺度观察到热上盖。

## 在整个近临界温段保留热距离

在 $p_*=3/2$，给定任意固定 $0<\eta<2/3$，取 $\beta=c\pm\delta$，$n\to\infty$、$\delta\downarrow0$，且 $n\le\delta^{-2/3+\eta}$。以这一真实零场无限自由态读两键，则
$$
                    C_{\beta,{\rm b}}(n)=n^{-3+o(1)} .               \tag{13}
$$
这里的误差适用于两参数的任意所述共同数列。增大 $n$ 超过该温度的真实指数长度后，其热键相关有不同的指数衰减。

为证先取足够小的固定 $b>0$，$R=\lceil n^{1+b}\rceil$，$L=\lceil n^{1+2b}\rceil$，再取 $0<\zeta\ll b$。可令 $\delta L^{3/2+\zeta}\to0$。无序侧直接有 $G_\beta\le G_c$。有序侧在一枚半宽 $O(L)$ 的盒内，用临界 $r^{-3/2+\zeta}$ 的自由两点作初始核、临界 $k^{-3/4+\zeta}$ 的普通正壁磁化作初始剖面。正预解和已有的壁层热比较在所有 $O(R)$ 的观测站给
$$
  G_\beta(x,y)\le C_\zeta[(1+|x-y|_\infty)^{-3/2+\zeta}
                                     +L^{-3/2+2\zeta}].
$$
后一项在 $|x-y|_\infty\le C R$ 上也由第一项上盖，因 $R$、$L$ 隔一个固定幂。这是对齐次有序零场未截断二点的上盖；两个温度的热协方差在各自的完整图中读出。[两侧有限盒及普通正壁估计 (2)](thermal-energy-endpoint.md#两侧能量差的原自由盒上盖)

在本温度重新使用有限泡的局部热不等式，其一条磁腿的自由宿主是 $Q_{C R}$，另一条在整个格子。在该盒深处取固定比例的立方源 $M$。其自由子盒方差至少 $cR^3u_R$：$\beta\ge c$ 用自由域增键及临界六面镜像；$\beta<c$ 在该真子盒从 $c$ 到 $\beta$ 的总损失由 Lebowitz 至多为 $C\delta R^3u_R^2=o(R^3u_R)$。完整图的磁方差至多 $C_\zeta R^{9/2+\zeta}$，局部混合平方泡至多 $C_\zeta R^{2\zeta}$。局部热不等式先给源方差平方除以源的 $\ell^2$ 质量，再扣一份混合泡乘完整图方差；前者为 $\gtrsim R^3u_R^2$，后者为 $O_\zeta(R^{9/2+3\zeta})$，可吸收。于是固定比例盒中热导总和至少 $c_\zeta R^3u_R^2 R^{-2\zeta}$。按热键平移并将各平移源纳入同一个居中较宽立方，给 (3) 的同温版本：对一枚固定热键，整个外磁源的热权至少 $c_\zeta u_R^2 R^{-2\zeta}$。[有限子盒与完整图的局部热不等式 (2)](../../critical-3d-ising-spde/work/thermal-window-slope.md#一个自由子盒和完整图的热导)

从该热权扣去任一磁端在 $Q_{C_0n}$ 的份额，代价至多 $C_\zeta n^{3/2+\zeta}R^{3/2+\zeta}$，对 $\zeta\ll b$ 可吸收。$u_{\beta,CR}\gtrsim u_R$ 由上段的真正子盒方差及平移不变性给出。故同温裸磁端的半空间交区，仍由 (6) 以前的 MMS 壳计数占正常数权。(4)、同侧化及反射正性在各自的真温度使用，$\operatorname{Var}_\beta M\le C_\zeta R^{9/2+\zeta}$。这样得到 $C_{\beta,{\rm b}}(n)\ge n^{-3-O(b+\zeta)-o(1)}$。最后任缩 $b,\zeta$，上盖由同温局部两点的 Lebowitz 界，便有 (13)。

若先固定有序温度 $\beta_o>c$，记其自发磁化为 $m_o$，纯相截断两点的轴向指数长度为 $\xi_+$。此时固定纵键的正转移质量恰是
$$
            \inf\operatorname{supp}\mu_{{\rm b},\beta_o}=1/\xi_+ .
                                                                         \tag{14}
$$
对处在横向格距 $r$ 的两点取居中偶量 $Y_r=\sigma_0\sigma_{r e_2}-G_{\beta_o}(0,r e_2)$。在正相中先固定法向间隔 $n$、送 $r\to\infty$，聚类使 $\langle Y_r,T^nY_r\rangle\to2m_o^2q_o^{\rm T}(n)+q_o^{\rm T}(n)^2$。偶量在对称自由混合中相同。每个固定 $r$，两处原局部完备化将其法向矩上盖于 $C_{\beta_o,r}C_{\beta_o,{\rm b}}(n+O(1))$。该比较是两张有限补区的正键手术，先固定 $r$ 时同样适用于有序自由态。故每枚 $Y_r$ 的谱均无质量低于纵键谱底 $m_E$，且 $\|Y_r\|^2\le1$。现在才令 $r\to\infty$，在上面的极限矩中保留 $m_o^2q_o^{\rm T}(n)$ 可得 $m_E\le1/\xi_+$。

反向在纯正相中，对于每枚键 $e=\{i,j\}$，$L_e=\sigma_i+\sigma_j$ 的 $L_e\pm E_e$ 都是递增自旋函数。将两种异号组合的 FKG 协方差相加即有 $\operatorname{Cov}(E_e,E_f)\le\operatorname{Cov}(L_e,L_f)$，后者为四条纯相截断腿的和。其轴向指数衰减给 $m_E\ge1/\xi_+$。因而有序侧的 (14)、临界的 (1) 与无序侧的 $2/\xi_-$ 可分别在同一种固定键上测量，(14) 指谱支撑，并不指定临近谱底的权重。[固定局部键与横向双点的转移证明](../../critical-3d-ising-non-gaussian-tangent/work/bond-spectral-gap.md#2-fixed-local-comparison-transfers-support-without-its-growing-constant) · [有序纯相的指数衰减](https://arxiv.org/abs/1808.00439) · [无序偶量的两倍质量](https://www.unige.ch/~velenik/papers/OV18.pdf)

## 一个无序温度的真实场控制两侧能量差

另记 $e(\beta)=\langle\sigma_0\sigma_{e_1}\rangle_{\beta,0}^{\rm f}$，$\beta_\pm=c\pm\delta$，$B_-=\sum G_{\beta_-,0}^2$。在无序温度 $\beta_-$ 的真实均匀场中取 $H>0$ 使 $m_{\beta_-}(H)/H=1/(24\delta)$，写 $x=m_{\beta_-}(H)$、$K_-(H)=x^3/H$。该场存在，因为零场 $\chi(\beta_-)\ge1/(6\delta)$，正场割线磁化率连续并降至零。对所有充分小 $\delta>0$，
$$
       e(\beta_+)-e(\beta_-)\le C\delta[\,B_-+K_-(H)\,].            \tag{15}
$$
在 (2) 的正对数包络，由此可以把两侧热增量的上盖改进至 $C_\alpha\delta[\log(1/\delta)]^{6\alpha+3}$。对于一列实际 $K_-(H)\le C B_-$ 的无序温度，(15) 直接给较小的 $C'\delta B_-$。与只用临界边界磁化上盖的 $10\alpha+4$ 比较，这里允许在真实温段上从严格正场读截断磁腿。[已知两侧能量界 (1)–(3)](thermal-energy-endpoint.md#两侧能量差的原自由盒上盖)

在均匀正场 $h$ 写 $P_{ij}=\langle\sigma_i\sigma_j\rangle$、$\Gamma_{ij}=P_{ij}-m^2$，$\chi_h=\sum_j\Gamma_{ij}$。对任意两个点对的能量有
$$
 \operatorname{Cov}(\sigma_i\sigma_j,\sigma_k\sigma_l)
 \le \Gamma_{ik}P_{jl}+P_{ik}\Gamma_{jl}
                   +\Gamma_{il}P_{jk}+P_{il}\Gamma_{jk}.             \tag{16}
$$
把场写作同一鬼站，在标准四端换源式的每种分离配对中，两枚不同的源分量至少一枚避开该站。保留 $ik$ 分量避鬼的项，在完整图中揭尽这枚分量 $S$ 后，其未归一权为 $\Gamma_{ik}$ 乘余图未截断的 $P_{jl}^{D-S}$ 的条件平均，后者由 GKS 上盖于 $P_{jl}$。另一分量避鬼时对应 $P_{ik}\Gamma_{jl}$，交换配对得另一行。两枚均避鬼时所用上盖可以重计。在重合端点时用对称差源和带标签的孤点，或先用铁磁复制点后取极限。[正场分量揭示与余图磁权 (2)](field-work-flow.md#从一对相邻磁根读取场费用) · [有场电流换源公式](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=19)

令 $h=H/2=12\delta x$。沿 $\beta\in[\beta_-,\beta_+]$，定磁化 $x$ 的场满足 $\partial_\beta H_\beta(x)\ge-6x$，故 $H_\beta(x)\ge H-12\delta x=h$，于是 $m_\beta(h)\le x$、$\chi_{\beta,h}\le m_\beta(h)/h\le1/(12\delta)$。在固定 $h$ 下置 $B_{\beta,h}=\sum_z\Gamma_{0z}^2$。由 (16)、$P=\Gamma+m_\beta(h)^2$、$\partial_\beta m_\beta(h)\ge0$ 得
$$
    \partial_\beta B_{\beta,h}\le
          C\chi_{\beta,h} B_{\beta,h}+C m_\beta(h)^2\chi_{\beta,h}^2,
    \qquad
    \partial_\beta\langle E_e\rangle_{\beta,h}
            \le C[ B_{\beta,h}+m_\beta(h)^2\chi_{\beta,h}].           \tag{17}
$$
第一式用 $\partial_\beta\Gamma_{0z}\le\partial_\beta P_{0z}$。在两条截断腿的卷积里，固定一条最近邻键的一个端后，另两因子的平移内积至多为 $B_{\beta,h}$，最后一腿的行和为 $\chi_{\beta,h}$。含未截断常数项的两次行和给 $\chi_{\beta,h}^2$。第二式对相隔两键的两条截断磁腿用 Cauchy–Schwarz，含常数项只留一条行和。所有原求和都可先在有限环面进行。Gronwall 在这段真实温度给 $\sup_\beta B_{\beta,h}\le C[B_-+x^2/\delta]$，初端由 GHS。再积分第二式，初端开场费用 $\langle E_e\rangle_{\beta_-,h}- e(\beta_-)\le m_{\beta_-}(h)^2\le x^2$，这是截断两点随非负场递减。末端由 GKS 上盖零场能量，得到 (15)，因为 $x^2=24\delta K_-(H)$。固定 $\delta$ 后可在有限周期宿主各自选 $H_N$，再令边长趋无穷。严格亚临界的初始零场行和可积，正场处可用固定正场的指数聚类；等价地，先在无限态中只沿正场的紧温段求导再积分。

在 $p_*=3/2$，$H=24\delta x\le24\delta$。Aizenman–Fernández 的亚临界场区覆盖这一段 $H$，且 $m_{\beta_-}(H)\le C B_- H^{1/3}$。在正对数包络用 $Q_{\lceil\delta^{-2}\rceil}$ 截开真无序泡，外面以 $q_c(\lceil\delta^{-2}\rceil)\chi(\beta_-)=o(1)$ 支付，故 $B_-\le C_\alpha [\log(1/\delta)]^{2\alpha+1}$，$K_-(H)\le C B_-^3$，这正是 (15) 所述的 $6\alpha+3$。该能量估计没有证明从一个真实无序泡就能支付 $K_-(H)$。[亚临界场区及 Aizenman–Fernández 界的适用条件](boundary-marginal.md#用同一温度的磁响应恢复冷却键) · [Aizenman–Fernández，式 (2.4)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=9)

同一论证也适用于两份临界格之间的均匀同位键。记 $\pi_c(g)$ 为每站加到 $g>0$ 后的压力增量，在单层临界态取 $m_c(H)/H=1/(4g)$，$h=H/2$。增键参数 $s\in[0,g]$ 的邻接矩阵是两层的同位置换，行和为一。两层及各站等价，GHS 给 $\partial_s m\le m\chi_h$，$\chi_h$ 计两层的全部磁腿。故沿此段在 $h$ 有 $m\le m_c(H)$、$\chi_h\le1/(2g)$。(16)–(17) 用置换替代六枚格邻，初始的跨层截断磁腿为零，仍只需单层的 $B_{c,h}$。零场 $\pi_c'(s)$ 由同温图的正场同位键能上盖，后者在 $s=0$ 为 $m_c(h)^2$。积分得
$$
       \pi_c(g)\le C g^2[B_{c,h}+K_c(H)]
                  \le C_\alpha g^2[\log(1/g)]^{6\alpha+3}            \tag{18}
$$
于 (2) 的正对数分支。最后在 $u_l\asymp1/g$ 处分割正场平方和，内段 $\Gamma_{c,h}\le G_c$，外段用 $Cq_c(l)\chi_{c,h}\lesssim J_l\lesssim B_l$；初始场的 $\chi_{c,h}\le m_c(h)/h\le1/(2g)$。临界等温线的对数上盖给 $K_c(H)\lesssim[\log(1/H)]^{6\alpha+3}$，$H\gtrsim g^{3/2}$ 由平均场磁化下盖得到。既有原压力下盖仍为 $c g^2[\log(1/g)]^{2\alpha+1}$。两个幂次之间的热振幅及 (11) 所需的临界能量上盖尚未由原格确定。[真实同位耦合与下盖 (5)–(8)](thermal-energy-endpoint.md#同温两份原格之间的均匀耦合) · [临界等温线的对数上盖](thermal-field-amplitude.md#在等温线记录上逐枚剔除承担四阶的零点)
