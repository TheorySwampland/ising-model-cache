# 无需次序参照的有界四磁盘迟滞响应

取[四个固定强度的 Hadamard 正弦磁盘](finite-strength-four-disk.md) $V_i$，每个磁盘测量都由四份独立原自旋的真实旋转给出。横向支撑两两分离，强度 $\lambda_i\in(0,\lambda_0]$ 任意预定。下层对 $A=V_1 V_2$ 施场，上层读取 $B=V_3 V_4$；同层各盘精确交换，$A,B$ 自伴且范数至多一。其真空均值均为零。用原转移 $D=RH$（四副本能量之和）记

$$
 f_R(u)=\langle B\Omega,e^{-uD}A\Omega\rangle,\qquad
 J_R(t)=\frac{1}{2i}\,\omega([B(t),A(0)])=\Im f_R(it).
$$

在 Gaussian 场中 $A,B$ 由两组完全独立的磁模式产生，它们在所有时刻作为算符交换。无需附加次序参照或扣去 Wick 项。在原模型中，$f_R(n/R)\le0$ 对所有整数 $n\ge0$ 同时成立，包括上、下磁盘属于同一格层的情形。这一符号来自四个有界正弦在真实欧氏层上的同号展开。以下两个固定的实际迟滞读数满足

$$
 \begin{split}
 \frac2\pi\int_0^\infty\frac{t}{1+t^2}J_R(t)\,dt
       &=-f_R(1)\ \ge\ c_\lambda\,d_R,\\
 \lim_{\epsilon\downarrow0}\int_0^\infty e^{-\epsilon t}J_R(t)\,dt
       &\ge c_\lambda\,b_R^{\,*}-C/R .
 \end{split}                                                         \tag{1}
$$

这里 $d_R$ 是原四枚线性磁盘在热间隔 $R$ 格的负四阶累积量，$b_R^{\,*}$ 是间隔从 $R$ 到 $2R$ 格的同一负累积量平均，星号量区别于题面的方差归一。第一项可直接承接原四盘的 $c_\varepsilon R^{-120/649-\varepsilon}$ 子列下界；第二项由分离构形的统一换端承接同一指数并可任加小幂损。正则 $1\le p<3/2$ 时两项在已给好尺度均为逆对数下界。在 Gaussian SQ 列两项均趋零。第一项是实际交换子的正时间加权，第二项是对一个恒定磁盘乘积扰动的零频线性响应。[原四盘的几何下界](local-mass-backbone-charge.md) · [指定热间隔的统一原点端](prescribed-magnetic-worldline.md#将真实四源的接通从任意固定点传给四个面片)

## 固定强度的偶磁盘乘积仍有两条跨时磁腿

在有限铁磁图上，对两个各含偶数个形式槽的单项式 $\sigma_I,\sigma_J$，连接它们的协方差有如下非负上盖：

$$
 \operatorname{Cov}(\sigma_I,\sigma_J)\le
 \sum_{\substack{i,k\in I,\ i\ne k\\ j,l\in J,\ j\ne l}}
 G(i,j)G(k,l)\,
 \operatorname{Wick}(I\cup J\setminus\{i,k,j,l\}).                   \tag{2}
$$

先按有源电流交换取一对跨组端 $i,j$，上盖为 $\sum G(i,j) E\sigma_{(I\cup J)\setminus\{i,j\}}$。余下两组各奇，普通 Wick 上盖的每个合法配对必须再跨组一次，选这第二对便得 (2)。重复的格点按不同形式槽计；也可先消去每组内部同点出现的偶数份，再给上盖增加这些固定同点配对。此处两组可位于不同的欧氏时间。四个无互耦合的副本组成同一铁磁图，不同副本间 $G=0$。[原有限图的跨层换色式 (2)](parity-gap-order.md#逐个接通所有奇数端点分量)

在 $\operatorname{Cov}(A(0),A(n/R))$ 中展开四个真实正弦，各侧都含偶数个原磁槽。取磁权和系数的绝对值，以 (2) 支付。两次不同跨组配对的磁腿在 $n\ge R$ 时各至多 $C R/n$，由固定盘的 $\ell^1$ 磁权及 SQ 的滑动红外估计；其余磁腿在任意仿射组合的固定盘之间各有统一上界。全部阶数的求和一致有限：将每枚正弦的绝对系数以上盖指数的幂级数代替，两条已标跨腿分别消去四个形式槽对应的阶乘因子，剩余的正 Wick 图之和至多是有限组方差有界 Gaussian 变量的指数矩。被标槽在哪几枚盘中只有有限种选择，同一枚盘选两槽时用下降阶乘。所得实际对角谱估计为

$$
 0\le \langle A\Omega,e^{-(n/R)D}A\Omega\rangle
       \le C_\lambda(R/n)^2,\qquad n\ge R .                         \tag{3}
$$

$B$ 同理。这也可看作固定强度非线性偶磁读数的低频估计。对角谱正性把它延至一切实热间隔 $u\ge1$（至多改常数）。交叉谱 $f_R(u)=\int_0^\infty e^{-uE}\,\mu_R(dE)$ 是实的有符号测度，由物理自旋表象的真实真空和实切片函数给出，$\|\mu_R\|_{\rm TV}\le1$。谱 Cauchy–Schwarz 与 (3) 给 $|\mu_R|([0,a])\le C_\lambda a^2$，$0<a\le1$；故没有零能原子，且 $\int E^{-1}d|\mu_R|\le C$。这些式子可先在固定 $R$ 的无限自由态建立；整数热层和有界单层字给其实际转移与幺正时间识别。[逐尺度转移的有界函数逼近](bounded-magnetic-echo.md#gaussian-切向与固定的非零强度) · [SQ 滑动红外估计](transverse-momentum.md)

## 固定时间权与零频磁响应

由 $J_R(t)=-\int\sin(tE)\mu_R(dE)$ 和正半轴的 Cauchy 核变换得到 (1) 的第一等号。具体取光滑窗 $\chi(t/T)$，$\chi=1$ 于 $[0,1]$、支撑于 $[0,2]$；对 $ET>1$ 在尾部分部积分，对 $E\le1/T$ 使用 (3) 的低谱质量，舍去尾的误差为 $C/T^2$。故在 $T\ge C d_R^{-1/2}$，真正有限时间里也有 $\sup_{0<t<2T}J_R(t)\ge c_\lambda d_R/\log(2+T)$。真实正强度四盘的热下界来自[每枚磁盘均为奇次的展开 (3)](finite-strength-four-disk.md#四个正弦直接选出四槽全奇的源)。[正半轴变换与截断误差](separated-retarded-bound.md#有限正时间读数的误差)

对第二项，Abel 阻尼给 $-\int E/(E^2+\epsilon^2)\,d\mu_R$。用 (3) 的低谱估计在 $E\le\epsilon$ 与更高的倍增壳上分别积分，其与 $-\int E^{-1}d\mu_R$ 之差至多 $C\epsilon$。另一方面

$$
 \left|\int E^{-1}d\mu_R-\frac1R\sum_{n\ge1} f_R(n/R)\right|
 \le\frac1R ,
$$

因为 $0\le E^{-1}-[R(e^{E/R}-1)]^{-1}\le1/R$。所有格距热项的负号相同，保留 $R\le n<2R$ 即得 (1)。特别在全部 $0<\epsilon\le c_\lambda b_R^{\,*}$ 的实际指数开启率上仍有同阶正响应，只要 $R b_R^{\,*}\to\infty$。这里给出的零频读数取得方式是先固定 $R$ 并耗尽空间，再令开启率趋零。沿 Gaussian SQ 列，任一固定热间隔的有界偶字趋零；其 $[0,T]$ 热积分由有界性和支配收敛趋零，(3) 将 $[T,\infty)$ 尾统一上盖于 $C/T$，故第二项亦具有 Gaussian 零检验。

直接展开 $[V_3(t)V_4(t),V_1(0)V_2(0)]$，得到四项，其中每项均含一个原有界磁盘之间的真实交换子，并带另两枚普通有界磁盘作为真空矩阵元的端或中间插入。Gaussian 时每项中的交换子均为零算符。因而在上述有限正时间区间，至少一种这样的交换次序能给 $c_\lambda d_R/\log(2+T)$ 量级的复模；各项只涉及这四枚规定磁盘。下界尚允许读出时刻随尺度移动。
