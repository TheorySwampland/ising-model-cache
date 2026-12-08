# 原 FK 位移在相邻倍率上的严格增量

在三维最近邻临界零场无限自由态，记 $D(v)=\sum_y[G(y+v)-G(y)]^2$，$v\in\mathbb Z^3$。它由[两张真实 FK 图上公共占点计数的固定格移差](fixed-intersection.md)读取。沿轴记 $q(r)=G(\lfloor r\rfloor e_1)$。对 $R=|v|$ 充分大，所有方向一致有
$$
          c R^3q(R)^2\ \le\ D(2v)-D(v)\ \le\ C R^3q(R)^2 .               \tag{1}
$$
同一估计适用于任何固定整数倍率 $k>1$，常数可依 $k$。式 (1) 检测同一尺度的二点强度；$D(v)$ 本身还包括比 $R$ 小的全部尺度。

下面的定性证明使用仓内平面删键与严格增长给出的 $J(r)=\chi_r/r\asymp r^2q(r)$ 和 $c(r/t)^\eta\le J(r)/J(t)\le C(r/t)$，$1\le t\le r$，某个固定 $\eta>0$。这里 $\chi_r=\sum_{|y|_\infty\le r}G(y)$。再用 MMS 轴单调、已发表的一次离点格梯度界和 Qiu 关于原协方差切向旋转不变的预印本。保留仓内输入与旋转预印本各自的证明状态。[平面删键](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)；[原始梯度与旋转引文](ball-inversion.md)

由 (1) 和仓内[全半径边际振幅](../../critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)的 $R^{3/2}q(R)\to\infty$，得到实际格位移的全尺度严格增强
$$
             \inf_{|v|\ge R}\big[D(kv)-D(v)\big]\longrightarrow\infty
             \qquad(k=2,3,\ldots).
$$
在 $p_*=3/2$ 分支，每个固定倍率的增量仍是 $R^{o(1)}$。这没有预设端点振幅平滑。

## 球交体积选出的严格增量

记 $U(x)=G(\lfloor x\rceil)$ 为偶的单位格胞延拓。由上述轴向比例，$q(r)/q(t)\le C t/r$ 对 $r\ge t$ 成立，反向放缩时有 $q(t)/q(r)\le C(r/t)^{2-\eta}$。MMS 把两式传至固定倍率的欧氏壳。沿任意 $R_j=|v_j|\to\infty$ 取子列，使 $v_j/R_j\to e$，且 $U(R_j y)/q(R_j)$ 在分离零的紧集上一致收敛至 $F(y)$。可用线性插值构造紧性，再由一次梯度去掉插值。由 $\chi_R\asymp R^3q(R)$，此规范给 Qiu 盒易感率规范乘一个一致离零的有界因子，故 $F$ 径向，且由轴单调其径向剖面非增，$F(1)=1$。

固定 $t>0$，取整数向量 $z_j/R_j\to te$。则
$$
 \frac{D(z_j)-D(v_j)}{R_j^3q(R_j)^2}\longrightarrow W_F(t),\qquad
 W_F(t)=2\lim_{M\to\infty}\int\psi(y/M)F(y)[F(y+e)-F(y+te)]\,dy .       \tag{6}
$$
这里 $\psi$ 为光滑径向截断，单位球取一、二倍球外为零、径向非增。详情如下。远处 $|y|>M$ 在原差分平方表示下由一次梯度及滑动 $1/r$ 上盖控制；每个缩放后二幂壳 $|y|\asymp l$ 的归一费用为 $C_t/l$，故可先付 $C_t/M$ 截断。截断内展开平方，剩下的纯移位平方项可移平移至 $\psi$ 上。因原核为偶，取正负平移的平均扣去一阶导数，二阶导数费用为 $C_t M^{-2}$，仅支撑在 $|y|\asymp M$，该壳归一平方质量 $\le CM$。故纯平方项也是 $O_t(M^{-1})$。余下乘积各奇点分开，近任何一个奇点的小球质量上极限 $\le C_t\delta^{1+\eta}$，由上述轴向反向放缩求壳和；紧环可传极限。以上误差对紧含于 $(0,\infty)$ 的 $t$ 一致，乘积奇点 $-e$ 与 $-te$ 接近时，分别控制两项即可。因此 (6) 连续，且对每个固定 $t$ 一致有界。

为给 (6) 定号，先截 $F$ 的高度于 $N$，再截水平集的半径于 $N$，得径向函数 $F_N=\min(F,N)\psi(y/N)$。在全文中 $F_N$ 的无穷远、原点截断可取同一 $N\to\infty$。取 $F_N$ 的未截断乘积差积分；其极限即 (6)，用同一平方截断论证即可，因为 $F_N$ 的梯度仍在远壳 $l\ge1$ 有 $C/l^2$ 的统一上盖，局部质量亦不增。按球层饼展开，每对层贡献为两球在位移 $e$ 与 $te$ 的交体积之差。故 $W_F(t)$ 非减。为在 $t=2$ 时定量下盖，取固定大 $C_0$ 使 $F(C_0)\le1/2$。对于大 $N$，半径在 $[1,C_0]$ 的球层的总高度至少 $1/2$。将半径区间分为长度至多 $1/4$ 的格子，某一格中的总高度至少 $c(C_0)>0$。同一格两球半径 $a,b\ge1,\ |a-b|\le1/4$；在中心距 $1\le d\le3/2$ 时，交体积关于 $d$ 的负导数为
$$
          \frac{\pi[(a+b)^2-d^2][d^2-(a-b)^2]}{4d^2}\ge c .
$$
其余球对也贡献非负。于是 $W_F(2)\ge c>0$ 对所有这些切向一致，下盖与 (6) 的上盖遂给 (1)。单调性或同一球交计算给固定整数 $k\ge2$ 的对应估计。这里的严格增量不需要逐点的正谱近似。

## 正谱输入下的定量误差

若另外采用仓内的[原格逐点 Yukawa 展开](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md) $G(y)=K(|y|)+O(|y|^{-2})$，其中 $K(r)=L(r)/(4\pi r)$、$L(r)=\int e^{-rm}\rho(dm)$，$\rho$ 有限非负，则可把上面的切向极限替换为定量比较。全尺度下界给 $L(r)\asymp r q(r)$。

令 $V(r)=\int_{\mathbb R^3}[K(|x+r e_1|)-K(|x|)]^2dx$。置 $m_a=(1-a)m+an$。有
$$
 V(r)=\frac1{2\pi}\iint \int_0^1
          \frac{1-e^{-r m_a}}{m+n}\,da\,\rho(dm)\rho(dn),
 \qquad c L(r)^2\le V'(r)\le C L(r)^2 .                                \tag{2}
$$
当 $m=n=0$，先对 $a$ 积分，商的平均取连续延拓 $r/2$。恒等式来自两枚质量核的卷积：对正质量，距 $r$ 的值为 $(e^{-mr}-e^{-nr})/[4\pi r(n^2-m^2)]$，零距值为 $1/[4\pi(m+n)]$，同质量以连续极限定义。把两者之差乘二，再对谱积分即得。可先给每个质量加 $\delta>0$ 再送零；原点附近的 $1/|x|$ 与远处位移差的 $C_r/|x|^2$ 分别给平方可积包络，质量积分中的平均商至多 $r/2$。式 (2) 表明 $V$ 递增且凹。

微分后核中的平均 $\int_0^1 m_a e^{-r m_a}/(m+n)\,da$ 至少为 $e^{-r(m+n)}/2$。说明上界，写 $x=rm,y=rn$，对称地取 $y\ge x$。缩放后谱在 $[0,z]$ 的质量至多 $C(1+z)^{1-\eta}L(r)$（可先缩小 $\eta$）。确实 $1\le z\le r/r_0$ 时用 $\rho([0,z/r])\le eL(r/z)$ 及 $J(r)\asymp r L(r)$ 的增长；更大 $z$ 用谱总质量和 $L(r)\ge c r^{-1+\eta}$。在 $y\le 2\max(1,x)$ 时导数核至多 $e^{-x}$。在 $y>2\max(1,x)$ 时换元 $s=(1-a)x+ay$，上界为 $C(1+x)e^{-x}/y^2$。对第一区域用指数与多项式质量求和，对第二区域分别积分 $(1+x)e^{-x}$、$y^{-2}\mathbf1_{y>1}$，即得共同上盖 $C L(r)^2$。

令 $E(x)=U(x)-K(|x|)$。$E=O(|x|^{-2})$ 于无穷远，包括格胞替换的费用，此处用 $|K'(r)|\le C L(r/2)/r^2$。在原点附近 $|E(x)|\le C(1+|x|^{-1})$。对固定整数 $k>1$，
$$
 D(kv)-D(v)=V(kR)-V(R)+O_k(Rq(R)+R^{-1}).                             \tag{3}
$$
整数平移的 $D$ 恰等于 $U$ 的连续差分平方积分。纯 $E$ 项的两尺度之差至多 $C_k/R$，因为两个分离位置的误差包络卷积至多为 $C/(1+R)$（分近两端与外部二幂壳）。混合项取差后，由平移差分的伴随恒等式，只需估计 $E(x)$ 乘 $K(x\pm v)-K(x\pm kv)$ 的积分。这里 $K(x)$ 表示 $K(|x|)$。在 $|x|\le C_kR$，每个移位项的绝对积分至多 $C_k Rq(R)$：靠近零时用 $\int_{B_R}|E|\le CR$ 和 $K\le C_k q(R)$，靠近各移位奇点时用 $|E|\le C_k/R^2$ 及 $\int_{B_{C_kR}} K\le C_k R^3q(R)$，余处直接用两项上盖。在 $|x|> C_k R$ 取 $C_k$ 充分大；导数至多 $C_k R q(R)|x|^{-2}$，因此差分至多 $C_k R^2 q(R)|x|^{-2}$。乘 $|E|$ 积分仍为 $O_k(Rq(R))$。这也避免拆出可能发散的 $\int EK$。

$L(kR)\asymp_k L(R)$，故 (2) 给 $V(kR)-V(R)\asymp_k R L(R)^2\asymp_k R^3q(R)^2$。由 $q(R)\ge cR^{-3/2}$，(3) 的相对误差为 $O_k(R^{-1/2})$。此处只借助仓内正谱展开，即可恢复 (1) 而无需旋转预印本。

## 一个位移比值的严格指数判据

置 $A_k(R)=D(k\lfloor R\rfloor e_1)-D(\lfloor R\rfloor e_1)$，$H(R)=A_2(R)$，并记 $a=\log2$、$b=\log3$、$\lambda_0=b/a$。定义严格递增函数
$$
 L(\kappa)=\frac{3^\kappa-1}{2^\kappa-1},\qquad L(0)=\lambda_0.
$$
其单调性由 $L(\kappa)=\int_0^b e^{\kappa x}dx/\int_0^a e^{\kappa x}dx$ 直接得到。若 $\liminf A_3/A_2>\lambda_0$，则对任意 $\kappa>0$ 满足 $L(\kappa)<\liminf A_3/A_2$，有
$$
                     q(R)\ge c_\kappa R^{-(3-\kappa)/2}
                     \qquad(R\ \text{充分大}).                            \tag{8}
$$
特别地 $p_*<3/2$。此处不要求比值收敛。

写 $h(u)=D(\lfloor e^u\rfloor e_1)$。公式 (6) 及 (1) 给 $h(u+t)-h(u)=O(H(e^u))$ 于有界 $t$ 一致成立，而两种取整方式的误差为 $o(H(e^u))$（两个缩放向量趋于同一点）。由[原位移与截断泡图的双侧比较](fixed-intersection.md)，$h(u)\to\infty$，且 $H(e^u)\le C h(u)$；后者也由泡图最外壳 $\gtrsim R^3q(R)^2$ 得到。固定 $\lambda=L(\kappa)$ 如上，吸收取整误差后，大 $u$ 有 $h(u+b)-h(u)\ge\lambda[h(u+a)-h(u)]$。从固定 $u_0$ 积至 $U$，两边分别留下 $[U,U+b]$ 与 $[U,U+a]$ 上的积分及常数。故 $(\lambda a-b)h(U)\le C H(e^U)+O(1)$，最终 $H(e^U)\ge c h(U)$。

令 $X$ 以概率 $1-1/\lambda$ 取 $-a$、概率 $1/\lambda$ 取 $b-a$。上面的原不等式给 $h(v)\le E h(v+X)$ 于大 $v$ 成立，而 $E e^{\kappa X}=1$。固定足够大的下屏障 $l$，再固定 $u>l$ 使 $h(u)>1+\sup_{[l-a,l]} h$。从 $u$ 发出的随机游走停在首次退出 $(l,U)$ 时刻。每个固定屏障间距的退出几乎必然（一直取负步有一致正概率）；过冲有界。指数鞅给从上端退出的概率至多 $e^{-\kappa(U-u)}$。对有界停后次鞅 $h$ 取期望，再用 $h(u)$ 超过下端带的选择，得 $\sup_{[U,U+b]}h\ge e^{\kappa(U-u)}$。由上段固定倍率比较及 $H(e^U)\le C h(U)$，即得 $H(e^U)\gtrsim h(U)\gtrsim e^{\kappa U}$，(1) 给 (8)。

反过来，若 $\kappa>0$ 且 $\limsup A_3/A_2<L(\kappa)$，则
$$
                     q(R)\le C_\kappa R^{-(3-\kappa)/2}.                 \tag{11}
$$
事实上同一 $X$ 使 $h(v)\ge E h(v+X)$ 于大 $v$ 成立。指数鞅由下端与上端的有界过冲给 $P_u(\text{从上端退出})\ge(e^{\kappa u}-e^{\kappa l})e^{-\kappa(U+b)}$。正的停后超鞅 $h$ 遂给 $\inf_{[U,U+b]} h\le C e^{\kappa U}$；由 $h\asymp B_{e^u}$、泡图单调，左侧至少为 $c h(U)$。于是 $H(e^U)\le C h(U)\le C_\kappa e^{\kappa U}$，得 (11)。

这些估计对原轨迹给出无条件限制 $\liminf A_3/A_2\le2$ 与 $\limsup A_3/A_2\ge\lambda_0$。第一条由 (8)、$L(1)=2$ 和 $q(R)\le C/R$。若第二条不成立，(11) 的证明会给 $h(U)\le C_\kappa e^{\kappa U}$ 对每个 $\kappa>0$ 成立。另一方面，取 $\max(1,\limsup A_3/A_2)<\lambda<\lambda_0$，反向积分给 $(b-\lambda a)h(U)\le C H(e^U)+O(1)$。故 $h(U+a)\ge(1+c)h(U)$ 于大 $U$ 成立，与所有 $\kappa>0$ 的次幂上盖矛盾。在 $p_*=3/2$ 分支，(8) 因而给 $\liminf A_3/A_2\le\lambda_0\le\limsup A_3/A_2$。

## 比值有极限时的振幅反演

若 $A_3/A_2\to\lambda$，则恰有一个 $\kappa\in[0,1]$ 满足 $\lambda=L(\kappa)$，而 $H\in RV_\kappa$。当 $\lambda=\lambda_0$，仅此单比值极限即给端点式
$$
             G(x)\sim |x|^{-3/2}\sqrt{\frac{A_2(|x|)}{8\pi\log2}},         \tag{4}
$$
对欧氏方向一致。当 $\lambda>\lambda_0$，设 $p=(3-\kappa)/2$，则
$$
            G(x)\sim \sqrt{\frac{A_2(|x|)}
                   {(2^\kappa-1)I_p\,|x|^3}},\qquad
           I_p=\int_{\mathbb R^3}(|y+e_1|^{-p}-|y|^{-p})^2dy .            \tag{9}
$$
因此在严格分支，$A_2(R)/R^\kappa$ 的正有限极限 $K$ 给固定振幅 $\sqrt{K/[(2^\kappa-1)I_p]}$。反过来，在边际分支若 $G(x)\sim |x|^{-3/2}\ell(|x|)$ 方向一致、$\ell$ 正慢变，则每个固定整数 $k>1$ 都满足
$$
                       A_k(R)\sim 8\pi\log(k)\,\ell(R)^2 .               \tag{5}
$$

沿任意散向无穷的半径取子列使 $R^{3/2}U(Ry)/\sqrt{H(R)}\to F(y)$；除数与前述规范一致可比。(6) 给 $w(u)=W_F(e^u)$ 连续非减，$w(0)=0,\ w(a)=1$。同一球层饼下盖用于位移 $2\to3$（选半径在 $[2,C]$ 的球层）给 $w(b)-w(a)\ge c>0$，因此 $\lambda>1$。对于每个固定实 $u$，在 $e^uR$ 上应用单比值的假设再传极限，得
$$
      w(u+b)-w(u)=\lambda[w(u+a)-w(u)],\qquad w(u)=E w(u+X),              \tag{10}
$$
其中 $X$ 与上节相同。此处 $H(e^u R)/H(R)$ 对固定 $u$ 一致有界，故误差仍趋零。

当 $\lambda=b/a$，有 $EX=0$。对任何 $s>0$，函数 $w(u+s)-w(u)$ 是非负连续调和函数。从任一点出发，中心化的有界双步随机游走会命中每个非空开区间：停在有限上下屏障，零均值与有界过冲给走至任意高、任意低水平的概率为一（令另一边屏障送远），故无限次返回某个有界带；两步异号且比例无理，其非负整数组合稠密。从带内任点可用一个有限步序列到指定开区间，紧性给有限覆盖与一致正的成功概率。重复尝试即得命中。对非负调和函数的鞅停在首次进入指定开区间，用 Fatou，再将区间缩到点 $v$，得函数在 $u$ 的值至少为在 $v$ 的值。互换两点，所有 $s$-增量均为常数。由连续性与归一化得 $w(u)=u/a$。

对于一般 $\lambda$，可直接对 $\nu=dw$ 应用 Deny 的正调和测度定理。$w$ 在整条实轴连续非减，故 $\nu$ 是局部有限的非零正 Radon 测度，(10) 给 $\nu=\nu*\mathrm{Law}(-X)$。$-a,b-a$ 生成的闭群是整个 $\mathbb R$。定理给 $\nu$ 的 Lebesgue 密度为满足 $Ee^{zX}=1$ 的实指数 $e^{zu}$ 的正混合，无需全轴有限质量。该指数矩函数严格凸，在两端均趋于无穷；$EX\ne0$ 时，除了 $0$ 恰有一个非零根 $\kappa$，其关系正是 $\lambda=L(\kappa)$。所以 $dw=(c_0+c_1e^{\kappa u})du$。积分后代回 (10)，线性项须满足 $c_0EX=0$，故 $c_0=0$。归一化给 $w(u)=(e^{\kappa u}-1)/(2^\kappa-1)$。零均值时也可用此定理，严格凸性只留下常数密度。[Deny，定理 3′ 及第 6 节 (7)–(8)](https://www.numdam.org/item/SBCD_1959-1960__4__A5_0.pdf#page=11)

综上，每个切向的 $w$ 都相同，$w(\log t+a)-w(\log t)$ 给 $H(tR)/H(R)\to t^\kappa$，其中中心化情形取 $\kappa=0$。由 (1)、$H\to\infty$、滑动上界 $q(R)\le C/R$，必有 $0\le\kappa\le1$。当 $\kappa>0$，从 $R$ 向后按二幂累加 $h(\log R)-h(\log R-a)\sim H(R/2)$，由 Potter 界控制几何尾，得 $h(\log R)\sim H(R)/(2^\kappa-1)$。此时 $D(\lfloor R\rfloor e_1)\in RV_\kappa$，由[原位移正指数反演 (1)–(3)](displacement-inversion.md) 得 (9)。

在 $\kappa=0$ 时，$H$ 已慢变，(1) 在每个固定二幂半径上传极限给 $F(2^j)\asymp 2^{-3j/2}$，常数与 $j\in\mathbb Z$ 无关。故 $F(y)\asymp |y|^{-3/2}$，一次格梯度还给壳上的 Lipschitz 常数 $C|y|^{-5/2}$。此时 (6) 的乘积差在远处绝对可积。

令 $Z$ 为协方差 $2I$ 的三维 Gaussian，$\phi_a$ 为协方差 $a^2I$ 的 Gaussian 密度。对每个 $a>0$，有
$$
        2a^2\|\nabla(F*\phi_a)\|_2^2
         =\frac a2\partial_a E W_F(a|Z|)=\frac{1}{2\log2}.                \tag{7}
$$
可先对先前的 $F_N$ 用 Fourier 热核恒等式，再传极限。确实 $|W_{F_N}(t)|\le C(1+|\log t|)$ 一致：用 $F_N(y)\le C |y|^{-3/2}$ 与 $|\nabla F_N(y)|\le C|y|^{-5/2}$，在两倍较大位移以外对乘积作一次差分，内区分别控制两项乘积的奇点和两位移之间的对数壳数。这个上盖可对 Gaussian 径向密度的尺度导数积分。左侧卷积梯度在紧集收敛；无穷远由 Gaussian 衰减与 $C|y|^{-5/2}$ 给统一平方可积尾。格胞核到切向的同一热能收敛用[热位移反演 (4)–(6)](displacement-inversion.md)的紧区强收敛与远壳梯度估计；其紧性估计只需 $H(R)\asymp R^3q(R)^2$ 和滑动 $1/r$ 上盖，故 (7) 于 $a=1$ 给每个子列上实际 $\Theta(R)/H(R)\to 1/(2\log2)$。$H$ 已正慢变，热反演的端点常数 $J_{3/2}=4\pi$ 得出 (4)。使用额外正谱展开时，$O(|x|^{-2})$ 的格核余项也能独立给出切向旋转不变性。

为证 (5)，将 $D(kv)-D(v)$ 展成 $2\int U(x)[U(x+v)-U(x+kv)]dx$，按 (6) 合并差分。换元 $x=R y$，除以 $\ell(R)^2$。离开零及两个移位奇点并截去无穷远后，被积核趋于 $2|y|^{-3/2}(|y+e_1|^{-3/2}-|y+ke_1|^{-3/2})$。奇点的充分小邻域可用 Potter 幂上盖一致去掉；远尾用一次格梯度及 Potter 界，壳积分至多 $C l^{-1+2\epsilon}$（$l$ 为缩放后的二幂半径，取 $\epsilon<1/2$）。限定 $|y|\le M$ 时，两项中第二个积分换元后就是第一个在 $|y|\le M/k$ 的积分。因此差趋于 $2\cdot4\pi\log k$，给出 (5)。对 (4) 尚须控制原增量在实际临界模型上的倍率振荡。
