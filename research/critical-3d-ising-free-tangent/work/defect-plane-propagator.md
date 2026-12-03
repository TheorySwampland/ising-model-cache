# 自由半空间的面磁腿与弱接缝的体传播

在三维最近邻零场 Ising 的精确临界耦合，取 $D=\mathbb Z^2\times\mathbb Z_{\ge0}$ 的自由态，记 $G_D$ 为其二点，$H(z)=G_D((0,0),(z,0))$。取[全格实际接缝的同一批磁化率记录 (1)](physical-plane-coupling-window.md)，记 $u_R=\sum_{Q_R}G_c$、$s_R=u_R/R$、$\rho_R=u_R/R^3$。自由面上两块横距与边长都为 $R$ 量级的磁化之间，存在下界 $c/\rho_R$。若自由面磁化率有限，强度足够小的真实无限缝在同一列上却不能将正常数的归一磁化从一个深体窗传到对面。两项都使用实耦合零场二点。

## 横向分离的自由面二点下界

记面到体的磁通为
$$
 \Phi_R=\sum_{|z|_\infty\le R}G_D((z,0),(0,R)),\qquad
 P=([-2R,2R]^2\cap\mathbb Z^2)\times\{0\}.
$$
$\Phi_R\ge c>0$ 对所有整数 $R$ 成立。以 $(0,R)$ 为心在 $D$ 内放半宽 $R$ 的自由立方体。临界有限体积判据使六面的定向出边通量之和至少为一，六面贡献相等。边棱和角落按每张所及的面各计一次。由 GKS 将底面的自由盒磁腿增至 $D$，得到所称下界。[Duminil-Copin–Tassion，有限集合判据及临界阈值](https://arxiv.org/pdf/1502.03050#page=8)

以 $\theta$ 表示沿面内第一坐标关于 $x_1=4R$ 的反射，$G_D(P,Q)$ 表示两方的自旋总和之协方差。在上述记录上有
$$
 G_D(P,\theta P)\ \ge\ c\,\Phi_R^2/\rho_R,\qquad
 H(R,0)\ \ge\ c\,\frac{\Phi_R^2}{R u_R}.                             \tag{1}
$$
为将磁通引出自身正下方，先说明可用的体内二点。若两个体点在固定的横向 $O(R)$ 窗内，高度均在 $[hR,HR]$，其中 $0<h<H$ 固定，则 $G_D(v,w)\ge c_{h,H}\rho_R$，常数也依横窗。若另有 $|v-w|_\infty\ge\eta R$，还有 $G_D(v,w)\le C_\eta\rho_R$。这些结论与接缝的记录使用同一尺度。具体地，滑动红外界给 $u_{\lambda R}\ge c\lambda^2u_R$，记录过去侧给 $u_{r}\le C(r/R)^a u_R$，$a>1$。舍去 $r=c_0\lambda^{2/a}R$ 的内盒，$c_0$ 足够小，剩余磁质量至少 $c'\lambda^2u_R$。MMS 上下比较给 $|v-w|_1\le r$ 时 $G_c(v-w)\ge c\rho_R/\lambda$。把任一体点附近半宽 $hR/2$ 的自由盒嵌入 $D$，六面镜像代价至多 $C_h\rho_R$。先选 $\lambda$ 足够小，即在 $|v-w|_\infty\le\epsilon R$ 得到体内下盖。将有效距离每步扩大至原来的 $3/2$，在新两端的中点取一个半宽 $\epsilon R/16$ 的访问小盒，再用下式 (2)；两条旧腿各在 $[c\rho_R,C\rho_R]$，小盒的每行磁和至多 $C u_R$。有限步覆盖所需窗，高度余量可用中点小盒与原高度带之交保留。[滑动红外界，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) · [六面镜像](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md) · [体内接续的原电流证明](../../critical-3d-ising-lorentzian/work/interior-point-correlation.md)

对两枚非负磁源 $A,y$ 和访问集合 $U$，写 $f_v=G_D(A,v)$、$g_v=G_D(v,y)$。有源电流与真空电流并图中的一次访问和两次访问给
$$
 G_D(A,y)\ \ge\ \frac{(\sum_{v\in U}f_vg_v)^2}
                         {2\sum_{v,w\in U}f_v G_D(v,w)g_w}.         \tag{2}
$$
这里将两个端点按各自源权与真实二点的乘积取样后，对同一连通簇的访问站数作二阶矩比较；故 (2) 也适用于有许多站的 $A$。取 $A=P$，$U=([-R/2,R/2]^2\cap\mathbb Z^2)\times\{R\}$，$y=(12R,0,R)$。$U$ 中任一站正下方半宽 $R$ 的底面都包含在 $P$ 中，故 $f_v\ge\Phi_R$。又有 $c\rho_R\le g_v\le C\rho_R$，且 $\sup_v\sum_{w\in U}G_D(v,w)\le C s_R$，后者是临界记录中二维壳的行和。由 (2)
$$
 G_D(P,y)\ge c(\rho_R/s_R)\sum_{v\in U} f_v\ge c'\Phi_R.
$$
$P$ 与 $\theta y$ 位于反射面的同一侧。面内反射正性给 $G_D(P,y)^2\le G_D(P,\theta P)G_D(y,\theta y)$，末项至多 $C\rho_R$，得 (1) 首式。每对 $P,\theta P$ 的第一坐标差均至少 $4R$。面内坐标反射与平移给 $H(n,j)\le H(n,0)$，轴向 $H(n,0)$ 非增；因此整项和至多 $|P|^2H(4R,0)$。这也证明 (1) 的第二式并可将左端取为 $H(4R,0)$。

反向的面内比较 $H(i,j)\ge H(|i|+|j|,0)$ 也成立。取 $i,j\ge0$，沿 $x_1-x_2=i$ 镜映 $(i,j)$，像为 $(i+j,0)$。这张格站面保留 $D$，给定全镜面的自旋后两侧独立；原侧的条件自旋协方差非负，便可减去反射二点。另一个上比较也可沿 $x_1=n/2$ 对 $G_D((0,0),(n,j))$ 作反射 Cauchy–Schwarz，或者用沿第一坐标的正转移。于是 (1) 在固定比例的整个二维壳提供逐点下盖。在 $u_R=R^{3-p+o(1)}$ 的该列上，统一幂上盖 $H(z)\le C(1+|z|)^{-q}$ 必满足
$$
                               p+q\le4.                              \tag{3}
$$
这也限制慢变振幅。对任意固定 $d>0$，令 $B_{2/3}(R)=\sum_{|z|_\infty\le dR}H(z)^{2/3}$。取 (1) 支付的一枚内接壳，则 $s_R B_{2/3}(R)^{3/2}/R\ge c_d\Phi_R^2$。因此在 $s_H=\sum H<\infty$ 时，[剪面临界层宽 (2)](sewn-surface-critical-window.md) 中的显式上界自身至少为 $c\Phi_R^2/s_H^2$。无论调整幂还是慢变振幅，这个 Wick 上界都无法证实层宽指标趋零。指标自身仍需四点下界，(3) 亦容许原区间内的每个体慢幂。

## 真弱缝两侧的体磁腿

取固定形状的光滑非负体窗 $X_R=\sum_x w_x\sigma_x$，支撑横宽及深度均为 $R$ 量级，距自由面至少 $hR$；用齐次全格方差归一，$w_x\le C/(R^3\sqrt{\rho_R})$。设 $g_X(z)=G_D(X_R,(z,0))$。对上述同一记录，有
$$
 \sum_{z\in\mathbb Z^2}g_X(z)^2\le C\sum_{|z|_\infty\ge cR}H(z).      \tag{4}
$$
右端在可和分支趋零。为看出近端口也要支付表面长腿，将源的横向中心平移到零。若 $|z|_\infty\le K R$，取 $y$ 在同一深度带，第一坐标既与 $z$ 又与源窗相隔固定比例 $R$，常数可依 $K$。以 $z$ 作自由面源、所有体源支撑作 $U$ 在 (2) 中求和。$g_v$ 在 $[c\rho_R,C\rho_R]$，体行和至多 $Cu_R$，故 $G_D(z,y)\ge cR^{-3}\sum_{v\in U}G_D(z,v)$。再作一次面内反射：反射面取 $z$ 与 $y$ 的第一坐标中点，两个镜像对的距离都至少 $cR$。由反射正性，$G_D(z,y)^2\le C\rho_R H(\lfloor cR\rfloor,0)$。结合系数上界，得到 $g_X(z)^2\le C H(\lfloor cR\rfloor,0)$。其 $O(R^2)$ 倍可由一个半径与 $R$ 可比的二维壳上 $H$ 的总和支付，因为有上述下比较。

若 $|z|_\infty>K R$ 且 $K$ 足够大，对每一体源站 $x$ 沿横向差最大的轴取中垂镜面。表面镜像对由 $H(\lfloor c|z|_\infty\rfloor,0)$ 上盖，体镜像对由 $C\rho_R$ 上盖。按 $w_x$ 求和并平方，得到 $g_X(z)^2\le C H(\lfloor c|z|_\infty\rfloor,0)$。按二幂壳求和，每个 $r^2 H(\lfloor c r\rfloor,0)$ 仍可用一枚横向距离与 $r$ 可比的面壳支付，缩放后的壳只有有界重叠，得 (4)。奇数距离取跨键镜面，其反射正性由镜面对接铁磁键的非负展开给出。

将两半沿所有对应端口以 $k$ 接回，对面同形体源记为 $X_R'$。令 $t=\tanh k$，并在 $s_H<\infty$ 分支置
$$
 L_H=(s_H-1)^2-\sum_{z\ne0}H(z)^2,
       \qquad \Theta(t)=t^2 L_H.
$$
在 $0<t\le\tanh\beta_c$ 且 $\Theta(t)<1$ 时，有真实的双边比较
$$
 c_t\,t\sum_z g_X(z)^2
 \ \le\ G_k(X_R,X_R')\ \le\ \frac{t}{1-\Theta(t)}\sum_zg_X(z)^2. \tag{5}
$$
$c_t>0$ 可以在 $0\le t\le t_1$、$\Theta(t_1)<1$ 上一致选取。右边用[有序奇边骨架的真实端口切割](physical-seam-magnetic-mode.md#全强度镜面端口的自避阈值)。跨缝要走 $2j+1$ 枚端口，首末两腿按分离半图由 $g_X$ 上盖。中间 $2j$ 步每两步成组，其非负卷积核以 $tH(z)\mathbf1_{z\ne0}$ 计步，删除组内立即折返后每组行和至多 $\Theta(t)$。由卷积的 $\ell^2$ 上界再求几何级数得右侧。相同计数允许偶数穿越，给每个 $\Theta(t_1)<1$ 的弱缝，其双面二点矩阵 $\operatorname{Cov}_k(\sigma^++\sigma^-,\sigma^++\sigma^-)$ 的行和受仅依 $s_H,t_1$ 的常数控制。奇数个中间半图段只额外支付 $t(s_H-1)$。

为得左侧，在每个已接端口加一枚符号 $\eta_z$，利用
$$
 1+t\sigma^+_z\sigma^-_z=
 \tfrac12\sum_{\eta_z=\pm1}(1+\sqrt t\,\eta_z\sigma^+_z)
                                (1+\sqrt t\,\eta_z\sigma^-_z).
$$
给定全体 $\eta$ 两半独立同分布，所以 $G_k(X_R,X_R')=\mathbb E[\mathbb E(X_R\mid\eta)^2]$。反过来，给定两半自旋时 $\eta$ 条件独立，条件均值是 $b_t(\sigma_z^++\sigma_z^-)$，$b_t=\sqrt t/(1+t)$。故 $\operatorname{Cov}(X_R,\eta_z)\ge b_t g_X(z)$，且对实权 $a$ 有 $\operatorname{Var}(\sum_z a_z\eta_z)\le (1+C b_t^2)\sum_z a_z^2$，这里用刚证的弱缝行和和单个条件方差至多一。在有限端口取 $a_z=g_X(z)$，对条件均值作 Cauchy–Schwarz 即得左侧。可先在对称有限自由盒对有限集合的端口实施此等式，条件均值的平方给该盒中的真实镜像二点，行和由无限自由半格统一上盖。用 GKS 耗尽有限端口和自由盒，并以 (4) 控制 $\ell^2$ 尾，即得无限面结论。

若体窗在一个内接体盒上有固定的正形状，令 $\overline\Phi_R=(\sum_xw_x\Phi_{x_3})/(\sum_xw_x)\ge c$。用一块面积 $O(R^2)$ 的面板盖住窗内每个 $x$ 正下方半宽 $x_3$ 的方形。这块板内的 $g_X$ 总和至少是 $\overline\Phi_R\sum_xw_x\asymp\overline\Phi_R/\sqrt{\rho_R}$，因而其平方和至少是 $c\overline\Phi_R^2/s_R$。式 (4)–(5) 对真正弱缝于是给出可区分的两端量级
$$
 \frac{c_t t\overline\Phi_R^2}{s_R}\ \le\ G_k(X_R,X_R')\ \le\
       \frac{C t}{1-\Theta(t)}\sum_{|z|_\infty\ge cR}H(z).          \tag{5a}
$$
据此，$s_H<\infty$ 时每段固定的 $\Theta(\tanh k)<1$ 强度上，(4)–(5) 使弱缝两侧归一宏观体窗交叉二点趋零。两枚镜像窗在全强度时的交叉二点有正常数下盖；可直接用体内二点传播或选择原磁腿下盖中的固定窗。记 $k_{1/2}(R)$ 为其从剪面起接到齐次值一半的真实强度。有限支撑观测的连续性和单调性确保减半点存在，且
$$
 \liminf_R\tanh k_{1/2}(R)\ge L_H^{-1/2},\qquad
              (\beta_c-k_{1/2}(R))s_R\longrightarrow\infty.         \tag{6}
$$
第一项来自 (4)–(5)，先前的自避阈值保证 $L_H^{-1/2}\le\tanh\beta_c$。第二项由[实际无限缝的上端稳定窗，式 (7)](physical-plane-coupling-window.md) 对分离体窗的两枚源逐点求和得到。若减半点低于第一项的有限尺度阈值，还可定量读出 $1-\Theta(\tanh k_{1/2})\le C\sum_{|z|\ge cR}H(z)$。当 $s_H=\infty$，(1)–(3) 保持，(4) 的无限尾上盖失去信息；这里没有给出 (6) 的正强度下界。

还可返回两枚原自旋自身的减半点。取一对深度及边长都与 $R$ 可比的镜像体盒 $U_R,U_R'$，指标按全格方差归一。齐次格内任意 $x\in U_R,y\in U_R'$ 的磁腿都有 $G_c(x-y)\ge c\rho_R$，这可用前述体内估计，将辅助自由半空间的底面平移至两盒以下。记 $k_{1/2}(x,y)$ 为此对两点的真实减半强度，$T_H(R)=\sum_{|z|_\infty\ge cR}H(z)$。从按正权相加的 (5a) 及逐对单调性得到
$$
 \frac{\#\{(x,y)\in U_R\times U_R':\ \tanh k_{1/2}(x,y)\le t\}}
              {|U_R|\,|U_R'|}
    \le \frac{C t\,T_H(R)}{1-\Theta(t)}\qquad (0<t<L_H^{-1/2}).     \tag{7}
$$
因此可令 $t_R\uparrow L_H^{-1/2}$，只须 $T_H(R)=o(1-\Theta(t_R))$，绝大多数单自旋对都越过这个残余强度才达到齐次磁腿的一半。若要把两枚实空间位置也先固定，选子列使 (7) 的比例可和；按 $x=\lfloor Ru\rfloor,y=\lfloor Rv\rfloor$ 在对应连续两盒中积分后，几乎每个固定 $u,v$ 在该子列最终满足 $\tanh k_{1/2}(x,y)>t_R$。同一对点在上端仍满足 $(\beta_c-k_{1/2}(x,y))s_R\to\infty$，由齐次格宏观下盖及原无限面窗口的统一点估计。$u,v$ 在两盒内独立选取；此推论没有声称适用于指定的零横距镜像点对。

(1) 的临界自由面下界限制表面衰减，(6) 把自由面有限磁化率分支上的物理接缝转变约束在两端之间。要由此收紧三维体慢幂，尚需自由面壳磁质量或真实面到体通量的独立幂界。用高斯自由场作维数检验，在三维 Dirichlet 格 Green 核的第一内层，体核衰减如 $R^{-1}$、第一层横向核衰减如 $R^{-3}$，两者恰好满足 $p+q=4$。因此自由面下界本身尚未提供四点缺口的正常数。
