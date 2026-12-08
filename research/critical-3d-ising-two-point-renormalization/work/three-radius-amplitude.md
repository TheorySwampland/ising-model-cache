# 用三个轴向距离读出固定振幅

取三维最近邻 Ising 临界无限自由态，记 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle$。对整数 $n\ge2$，在同一枚半宽 $W_n=\lceil n^6(1+\log n)^2\rceil$ 的自由立方内，以逆温 $\beta_c-v_n$ 测中心至轴点的二点 $g_n(k)$，其中 $v_n=[W_n n^6(1+\log n)^2]^{-1}$。只取 $k=n,n^2,n^3$，组成正数
$$
       D_n=\left[\frac{g_n(n)^5}{g_n(n^2)g_n(n^3)}\right]^{1/3}.        \tag{1}
$$
在 FK 表示中每一项都是实际连通概率，五次幂也可由五份独立图读出。

* $D_n\to A\in(0,\infty)$ 当且仅当存在一个指数 $p$ 使 $G(x)\sim A|x|^{-p}$ 对各方向一致；此时 $p=p_*<3/2$。
* 仅有 $\limsup_n D_n=M<\infty$ 已经给出 $-\log q(n)/\log n\to p_*$、$\limsup_n n^{p_*}q(n)\le M$，并有 $p_*<3/2$。若还有 $m=\liminf D_n>0$，则 $m\le\liminf n^{p_*}q(n)\le\limsup n^{p_*}q(n)\le M$。
* 允许先出现对数校正。若 $D_n/(\log n)^b\to K\in(0,\infty)$，则 $G(x)\sim 6^{b/3}K\,|x|^{-p_*}(\log |x|)^b$，方向一致。此时 $p_*=3/2$ 的分支另须满足[参与比的严格间隙](participation-gap.md)所给的 $b$ 下界。

第一、第三项的轴向渐近只用二点的多项式上下界和轴向反射正性。恢复所有方向接用 Qiu 预印本的定性旋转定理。得到严格指数时另外使用仓内原临界格的 $B_R/\log R\to\infty$，其中 $B_R=\sum_{[-R,R]^3}G^2$。真实模型上尚未证明 $D_n$ 的有限上界或正极限。[Qiu，定理 B、C](https://arxiv.org/abs/2611.35889) · [原格超对数平方泡](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

## 有限读数与连续半径

轴向多项式界为 $c n^{-2}\le q(n)\le Cn^{-1}$。镜像比较及宿主内的 Lebowitz 热导数界给 $0\le q(k)-g_n(k)\le C(W_n^{-1}+v_n W_n)$ 对上述三个距离同时成立。故各自的相对误差均为 $O((1+\log n)^{-2})$。[临界下界](https://arxiv.org/abs/2404.05700) · [自由盒镜像与热导数](cylinder-resolvent.md)

对 $r\ge2$ 在整数间线性插值 $\log q(r)$。轴向反射正性给出 $q(k)^2\le q(k-1)q(k+1)$，可把同一反射半空间上相邻两站的自旋作 Cauchy–Schwarz，按奇偶取格面或半格面。于是 $\log q(k)-\log q(k+1)\le C(\log k)/k$，由向前回看至 $\lfloor k/2\rfloor$ 并用多项式界得到。设
$$
 D(r)=\left[q(r)^5/\{q(r^2)q(r^3)\}\right]^{1/3}.
$$
在 $r\in[n,n+1]$ 上，三个对数二点各自的插值与取整费用至多 $C\log(n)/n$，因为远距离端的整数变动至多为 $O(n^{k-1})$，其位置约为 $n^k$，$k=1,2,3$。因此 $\sup_{r\in[n,n+1]}|\log D(r)-\log D_n|\to0$。

## 一个有界读数选出同一幂次

令 $u=\log r$、$F(u)=\log q(e^u)$。在半轴 $u\ge u_0>0$ 有 $|F(u)|\le C(1+u)$。定义
$$
 (Tf)(u)=\tfrac15[f(2u)+f(3u)],\qquad
        F-TF=\tfrac35\log D(e^u).                                      \tag{2}
$$
先假设 $D(e^u)\le M'$ 在尾部成立。$F_0=F-\log M'$ 满足 $F_0\le TF_0$。由于 $T$ 保持一次函数 $cu$，$T^jF_0$ 在该半轴上单调上升到有限函数 $H$，且 $TH=H$、$H(u)/u$ 有界。$H$ 是连续函数的递增极限，故下半连续。

下面直接解这个齐次方程。置 $h(t)=e^{-t}H(e^t)$，则
$$
 h(t)=\tfrac25 h(t+\log2)+\tfrac35 h(t+\log3).
$$
迭代 $j$ 次得到 $h(t)=E h(t+j\log2+N_j d)$，其中 $d=\log(3/2)$，$N_j\sim{\rm Bin}(j,3/5)$。将 $t$ 换成 $t+d$，两次期望之差至多为 $2\|h\|_\infty\max_k\Pr(N_j=k)=O(j^{-1/2})$，由二项分布的单峰性。于是 $d$ 是周期，原方程随即给出周期 $\log2$。两周期之比无理。以周期 $d$ 将半轴函数延拓到实轴后，它在稠密平移子群上不变，下半连续性迫使它为常数。因此 $H(u)=-pu$。

由 $F_0\le H$ 得 $q(r)\le M' r^{-p}$，故 $p\le p_*$。反向对任意 $\epsilon>0$，原下指数的定义给 $F_0(v)\le-(p_*-\epsilon)v+O(1)$ 于充分大的 $v$。固定 $u$，在 $T^j$ 中所有参数至少为 $2^ju$，常数项被乘以 $(2/5)^j$。令 $j\to\infty$ 得 $p\ge p_*-\epsilon$。于是 $p=p_*$。若 $\limsup D<\infty$，取每个 $M'>\limsup D$ 再下降，即给上界，包括极限上界为零的情形。若此时 $p_*=3/2$，MMS 及该轴向上盖给 $B_R=O(\log R)$，与仓内平方泡增长不等式冲突。这一步只需单侧上盖。

事实上，单侧有界还给 $-\log q(r)/\log r\to p_*$，即使归一振幅没有正下界。仍取上面的 $M'$，
$$
 z(t)=e^{-t}[H(e^t)-F_0(e^t)]\ge0 .
$$
$z$ 有界，并且以概率 $2/5,3/5$ 分别向右走 $a=\log2,b=\log3$ 时，$z$ 的条件期望不超过当前值。在固定起点 $t$ 走 $j$ 步后，其期望趋零，这正是 $T^jF_0(e^t)\uparrow H(e^t)$。若有晚时刻 $t_i\to\infty$ 满足 $z(t_i)\ge\epsilon>0$，由 $F_0$ 非增，在一段固定长度 $\ell>0$ 的 $[t_i,t_i+\ell]$ 上均有 $z\ge\epsilon/2$：用 $z(t_i+s)\ge e^{-s}(p_*+\epsilon)-p_*$ 取足够小的 $\ell$ 即可。

从任何足够早的起点命中该区间，都有一个与 $i$ 无关的正概率下界。确切地，选取 $0,b,\ldots,Jb$ 在模 $a$ 的圆上成为 $\ell/2$ 网，再固定 $M>Jb+a+b$。首次达到 $t_i-M$ 的超越量至多 $b$；从此处到 $t_i$ 的剩余距离 $w\in[M-b,M]$。某个 $la+kb\in[w,w+\ell]$，其中 $k\le J$、$l\ge0$ 也一致有界。因此按指定顺序走完这段有限路径的概率有正下界 $\rho$。先从固定起点走 $j$ 步，再取 $i$ 大到所有此时可能的位置都在 $t_i-M$ 以前。对其后的非负超鞅 $z$ 在命中或首次超过区间时停止，得第 $j$ 步的期望至少为 $\rho\epsilon/2$。步长下界 $a>0$ 保证每个这样的停止时间有确定的有限上界。这与期望趋零矛盾。故 $z(t)\to0$，得到全半径对数斜率极限。这里得到的是 $-\log q(r)/\log r$ 的极限，局部相邻轴点的差分斜率仍可波动。

若 $0<m\le\limsup D<\infty$，其中 $m=\liminf D$，把 (2) 的望远镜和写为
$$
 F(u)+p_*u=\tfrac35\sum_{j=0}^\infty T^j[\log D(e^{\,\cdot})](u).       \tag{3}
$$
这里 $T^jF(u)\to-p_*u$ 已由上述单侧推导给出；两侧有界时级数一致绝对收敛，各项的总权重为一。特别地，对充分晚的 $r$，
$$
 \inf_{s\ge r}\log D(s)\le \log[r^{p_*}q(r)]\le\sup_{s\ge r}\log D(s).
$$
若读数趋于 $A>0$，即得固定轴向振幅 $A$，且其对数误差由同一尾部读数的最大对数误差上盖。原式的必要性直接将纯幂代入 (1)。两个不同外尺度在证明中有实质作用：只留 $2u$ 的齐次方程，允许 $H(u)=uP(\log_2 u)$，$P$ 为非恒定连续周期函数。

## 对数因子及各方向

以 $F_b(u)=F(u)-b\log u$ 代入 (2)。它仍有相同的一次增长界；因 $(I-T)\log u=(3\log u-\log6)/5$，此时的读数变成 $6^{b/3}D(e^u)/u^b$。取其正极限并应用同一论证，得所述轴向对数振幅，空间幂指数不受 $b\log u$ 影响。

在任一轴向等价式下，MMS 与格壳计数给 $H_R=\sum_{|x|\le R}G(x)\asymp R^3q(\lfloor R\rfloor)$，此处 $p_*\le3/2$。在紧环上，以 $H_R/R^3$ 作单位，旋转后的点值与轴点差趋零，旋转及取整误差一致，可用 Qiu 的定理 B(ii)、C，亦可用定性旋转加格点梯度。两种单位可比，故方向一致的渐近与轴向有同一前因子。严格阶段目标因此可单独攻有限 FK 不等式 $g_n(n)^5\le C g_n(n^2)g_n(n^3)$，其中 $C$ 须与 $n$ 无关。

## 端点要求读数本身增长

上述单侧推导还可传递增长速度。设 $s(u)>0$ 连续、$s(u)\to\infty$、$s(u)=o(u)$ 且 $s(2u)/s(u),s(3u)/s(u)\to1$。则
$$
 \limsup_{r\to\infty}\frac{\log^+[r^{p_*}q(r)]}{s(\log r)}
 \ \le\ \limsup_{r\to\infty}\frac{\log^+ D(r)}{s(\log r)} .                   \tag{4}
$$
确实，右端若有限，取比它大的 $K$，则 $(5/3)(I-T)[Ks](u)=(K+o(1))s(u)$ 在尾部大于 $\log D(e^u)$。函数 $F-Ks$ 因而满足单侧递推，仍有同一个下指数。重复有界读数一节的单调迭代和二项分布证明，得 $F(u)-Ks(u)\le-p_*u$。令 $K$ 下降即得 (4)。

若 $p_*=3/2$，仓内[标记宽环给出的历史振幅增长](../../critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)配合 (4)，使无穷多个整数 $n$ 上有
$$
 D_n\ge\exp\big(c\sqrt{\log\log n\,\log\log\log n}\big).
$$
这里在 (4) 取 $s(u)=\sqrt{(\log u)\log\log u}$ 于足够大的 $u$；原历史下盖取到的半径越小，其自身的规范只会越小。因此只需把这个三点 FK 比值的上盖做到该速度以下，就能排除端点。在[拟合误差可求和的端点](annular-drift-budget.md)，无穷多个 $n$ 更须有 $D_n\ge(\log n)^c$，由 (4) 取 $s(u)=\log u$ 即得。两条速度均沿用各自链接中的仓内增长估计。

## 单一外半径的正谱检验

即使要求旋转对称和正 Yukawa 质量谱，只测 $q(r)^2/q(r^2)$ 也会遗漏真正振荡的空间幂次。取 $u$ 足够大，令
$$
 g(u)=u[a_0+\epsilon\cos(2\pi\log u/\log2)],\qquad
        0<\alpha\le g'(u)\le\beta<1/2 ,
$$
其中 $0<a_0<1/2$ 固定、$\epsilon>0$ 充分小。则 $g(2u)=2g(u)$、$|g''(u)|=O(1/u)$。对小 $m>0$ 用 $v=\log(1/m)$ 定义谱累计函数
$$
 N(m)=\frac{e^{-g(v)}}{\Gamma(1+g'(v))}.
$$
它随 $m$ 增加，因为对 $v$ 的对数导数是 $-g'(v)+O(1/v)$。在 $m=0$ 取零，越过固定小截止后延拓为常数，得到有限正测度 $dN$。由分部积分，
$$
 L(r)=\int e^{-rm}dN(m)=\int_0^\infty e^{-z}N(z/r)\,dz
                         =e^{-g(\log r)}(1+o(1)).
$$
确实，在 $u=\log r$、固定紧的 $0<z<\infty$ 范围内，$e^{g(u)}N(z/r)$ 与 $z^{g'(u)}/\Gamma(1+g'(u))$ 的差一致趋零，由 $g''$ 的界得到。全正轴上两者均由 $C(z^\alpha+z^\beta)$ 上盖，积分后的 Gamma 因子正好消去。

故 $q_0(r)=L(r)/(4\pi r)$ 的两点比值 $q_0(r)^2/q_0(r^2)\to1/(4\pi)$，但 $-\log q_0(r)/\log r$ 在 $1+a_0-\epsilon$ 与 $1+a_0+\epsilon$ 之间振荡。此校准保留正谱和临界允许的多项式区间；(1) 中加入 $r^3$ 消除了这类轨道。
