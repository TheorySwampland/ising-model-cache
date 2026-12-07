# 原磁源两端的分叉协方差在普通对数尺度上有严格代价

令 $q(n)=G(ne_1)$，$a=3-\limsup\log\chi_R/\log R\in(1,3/2]$。采用本单元的[严格异常幂](susceptibility-power-bound.md)及相邻单元的[原格 Yukawa 格差展开](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)。这两项为仓内研究输入，尚待独立复核。以下平均对整数半径使用普通权 $1/n$，每个半径的协方差先在同一对真实磁源的高温图内计算。

在 $0,ne_1$ 两源奇边图取各端沿轴向外的一枚边 $f,g$，记 $\tau=\tanh\beta_c$，边读数 $Y_f=\tau^{1-2\eta_f}$，源星分叉数 $B_z=(\deg_\eta z-1)/2$。置
$$
 A_n=n(n+2)\frac{\operatorname{Cov}_{0,ne_1}(Y_f,Y_g)}
 {(E_{0,ne_1}Y_f)^2},\qquad
 W_n=4(\tau^{-1}-\tau)^2 n^4\operatorname{Cov}_{0,ne_1}(B_0,B_{ne_1}).
$$
有限个早期半径可以略去。有
$$
 \liminf_{N\to\infty}\frac{1}{\log N}\sum_{n\le N}\frac{A_n-1}{n}
       =a-1,\qquad
 \liminf_{N\to\infty}\frac{1}{\log N}\sum_{n\le N}\frac{W_n}{n}
       >4(a-1)a^2 .                                                       \tag{1}
$$
第一式的上极限是 $\limsup[-\log q(n)]/\log n-1$。特别地在边际 $a=3/2$，两星平均下极限严格大于 $9/2$。先前[边际动能稿](../../critical-3d-ising-yang-mills-transfer/work/marginal-kinetic-matching.md)在平方泡慢变时的泡权两星平均可以因所选核为单质量而等于零；(1) 检测普通对数尺度上须由其它半径支付的实际代价。结论不要求四阶缺口全尺度有正下界。

## 每个晚半径的磁谱矩

设 $\rho$ 是格动量轴的正有限 Stieltjes 测度在 $y\mapsto m=\sqrt y$ 下的推前。写 $L(r)=\int e^{-rm}\rho(dm)$，$K(x)=L(|x|)/(4\pi |x|)$。以 $\pi_r$ 记 $\rho$ 按 $e^{-rm}$ 归一倾斜后在 $m\mapsto X=rm$ 下的推前；令
$$
 \mu=E_r X,\quad v=\operatorname{Var}_r X,\quad h=E_r X^2,\quad
 c=\operatorname{Cov}_r(X^2,X),\quad w=\operatorname{Var}_r(X^2).
$$
这些量均非负。下文的撇号表示对 $t=\log r$ 求导。微分正谱积分给
$$
 \mu=-(\log L)',\qquad \mu'=\mu-v,\qquad h'=2h-c,\qquad c^2\le vw .      \tag{2}
$$
原磁源翻键恒等式精确给 $A_n=n(n+2)(q(n)q(n+2)/q(n+1)^2-1)$ 和
$$
 W_n=n^4\left[\frac{\Delta_d^2G(ne_1)}{G(ne_1)}
                    -\left(\frac{\Delta_dG(ne_1)}{G(ne_1)}\right)^2\right]
$$
于两星不接触时成立，$\Delta_d$ 是六邻格 Laplacian。[两端翻键及两次翻星](../../critical-3d-ising-yang-mills-transfer/work/marginal-kinetic-matching.md)

存在 $\eta'>0$，所有充分大的整数 $n$ 均有
$$
 A_n-1=v(n)+O(n^{-\eta'}),\qquad W_n=w(n)+O(n^{-\eta'}).               \tag{3}
$$
为检验这里对突变半径的一致性，先由 $\chi_R\le CR^{2-\eta}$ 和 $q(R)\le CR^{-1-\eta}$，在 Duminil-Copin–Panis 下盖 $q(n)\ge c/(\chi_{4n}+n\sum_{j\le4n}(j+2)q(j))$ 中得到 $q(n)\ge c'n^{-2+\eta}$，必要时减小 $\eta\in(0,1/2)$。[原轴下盖的形式](../../critical-3d-ising-uniqueness-fk-geometry/work/radial-increment.md) 格差展开给 $|\Delta^\alpha(G-K)(x)|\le C_\alpha |x|^{-2-|\alpha|}$，故 $K(ne_1)\gtrsim n^{-2+\eta}$。对每一固定 $j$ 有 $E_r X^j=O_j((1+\log r)^j)$：在 $X\le C_j\log r$ 上直接估计，在其余部分用 $X^j e^{-X}\le C'_j e^{-X/2}$ 及 $L(r)\gtrsim r^{-1+\eta}$。实半径下界由 $L$ 单调与整数下界得到。由此对 $|r-n|\le5$，$K(r)/K(n)=1+O((\log n)/n)$，任一 $j$ 阶空间导数由 $C_jK(n)n^{-j}(1+\log n)^j$ 上盖。

这些估计使任一阶固定格差可按 Taylor 展开，用真连续导数替换到所需的主阶。特别地，$n^2\Delta K/K=E_nX^2$、$n^4\Delta^2K/K=E_nX^4$，因为每个 Yukawa 核在离源处满足 $\Delta K_m=m^2K_m$。格差余项除以 $G$ 并付相应 $n$ 的幂，至多为 $C n^{-\eta}(1+\log n)^C+C n^{-1}(1+\log n)^C$。轴边式也可用 $q(n)q(n+2)-q(n+1)^2=q(n)\Delta_+^2q(n)-(\Delta_+q(n))^2$ 展开；主项为 $n^2(\log K)''_{\!r}(n)=1+v(n)$。缩小指数即得 (3)。同理由矩及其导数，$|v'|+|w'|=O((1+t)^5)$。因此将 (1) 的两个和分别换为 $\int_0^{\log N}v\,dt,\int_0^{\log N}w\,dt$ 只有 $O(1)$ 的未归一误差。

## 原两端键的平均

由 MMS 内盒与壳求和有 $a=\liminf[-\log q(n)]/\log n$，见[增长记录的选择](weighted-mass-spectrum.md)。故 $\int_0^T\mu\,dt=-\log L(e^T)+O(1)=O(T)$，其除以 $T$ 的下极限为 $a-1$。式 (2) 给 $\int_0^T v\le\int_0^T\mu+O(1)$。反向，因 $\mu(t)=O(1+t)$，
$$
 \mu(t)=\int_t^\infty e^{t-s}v(s)\,ds .
$$
取 $H=3\log(2+T)$，对 $0\le t\le T-H$ 积分；$s\le T$ 的部分至多为 $\int_0^T v$，$s>T$ 的部分至多为 $e^{-H}\mu(T)$。于是
$$
 \int_0^{T-H}\mu\,dt-o(1)\le \int_0^T v\,dt\le\int_0^T\mu\,dt+O(1).
$$
$T-H\sim T$ 且连续遍历所有晚时刻，故两积分均值的上、下极限分别相同，得到 (1) 第一式。

## 两源星的严格下界

对任意趋于无穷的 $T$，从 $[T-T^{4/5},T]$ 取一点 $t_*$ 使 $\mu(t_*)+v(t_*)=O(T^{1/5})$；这是因为两项的前缀积分都是 $O(T)$。故 $h(t_*)=\mu(t_*)^2+v(t_*)=o(T)$，$t_*/T\to1$。记横线为 $[0,t_*]$ 的普通平均，$b=\overline{\mu}$。由 (2) 得
$$
 \overline v=b+o(1),\qquad
 \overline c=2\overline h+o(1)
       =2\left(\overline{\mu^2}+b\right)+o(1),\qquad
 \overline w\,\overline v\ge \overline c^2 .
$$
$b$ 有界且下极限至少为 $b_0=a-1>0$。用 $\overline{\mu^2}\ge b^2$，再用 $w\ge0$ 延长至原 $T$，得到第二式的非严格版本。

若等号是某列前缀的极限，同样选取 $t_*$，则沿此列 $b\to b_0$ 且 $\overline{(\mu-b_0)^2}\to0$。从 $[0,t_*]$ 均匀抽 $\theta$。对每个固定 $s\ge1$，
$$
 L(e^\theta s)/L(e^\theta)
       =\exp\left[-\int_\theta^{\theta+\log s}\mu(u)\,du\right]
       \longrightarrow s^{-b_0}\quad\text{依概率}.
$$
端头固定宽区间的取样概率趋零，其余由 Cauchy–Schwarz 和平移平均得到。左侧为 $\pi_{e^\theta}$ 在 $s-1$ 的 Laplace 变换。取可数稠密的 $s\ge1$ 后用 Laplace 连续性定理，特别在零点的连续性排除逃往无限质量，故这些随机概率测度依概率弱收敛至 $\operatorname{Gamma}(b_0,1)$。$w=\frac12\int(x^2-y^2)^2\pi(dx)\pi(dy)$ 对弱收敛下半连续。用有界截断及取样期望得
$$
 \liminf \overline w\ \ge\
 \operatorname{Var}_{\operatorname{Gamma}(b_0,1)}(X^2)
     =b_0(b_0+1)(4b_0+6)>4b_0(b_0+1)^2 .
$$
这与触及下界的前缀矛盾，完成 (1)。严格差额未给出显式的数值。

## 一次原格涨落选取齐次协方差

记 $p_n=n\log(q(n)/q(n+1))$。按 (3) 的一阶版本，$p_n=1+\mu(n)+O(n^{-\eta'})$。因此若沿某列 $N_i\to\infty$ 有
$$
 \frac{1}{\log N_i}\sum_{n\le N_i}\frac{(p_n-a)^2}{n}\longrightarrow0,   \tag{4}
$$
则普通对数半径在这些前缀上以概率选中原窗归一化的齐次协方差 $c_{\psi,a}|x|^{-a}dx$。只要所有实际切线均欠缺这个协方差，(4) 左端就有全前缀严格正下极限。

这里还需排除远早于抽取半径的原格磁质量在原点留下接触。令 $T_i=\log N_i$，把 $|\mu-b_0|$ 在 $[0,T_i]$ 外延为零；(4) 给其 $L^1$ 范数为 $o(T_i)$。一维 Hardy–Littlewood 极大不等式给任意固定 $\delta>0$，除 $o(T_i)$ 的 $\theta$ 外，所有包含 $\theta$ 的区间上该函数的均值不超过 $\delta$。使 $\delta\downarrow0$ 慢对角。取 $R=e^\theta$，对所有 $1\le u\le R$ 同时得到 $L(u)/L(R)\le(R/u)^{b_0+\delta}$，对任意紧集的固定倍率还有 $L(sR)/L(R)\to s^{-b_0}$，略去固定宽的首末端。由原格全角 Yukawa 格差展开与 $L(r)\gtrsim r^{-1+\eta}$，$G(x)$ 在大 $|x|$ 对 $K(x)$ 的相对误差一致趋零。这给穿孔紧集上的幂核收敛；壳求和与全过去上盖给 $\chi_{\epsilon R}/(R^3q(R))\le C\epsilon^{3-a-\delta}$ 于 $\epsilon R\ge1$，中心格点同样由最小格壳支付。故无接触原子，固定归一窗的协方差趋于上述齐次核。取样范围以外的稀疏半径以及高阶源响应仍须单独选择。

还可量化较大端键曲率在普通尺度中变稀的代价。对任何非负随机变量 $X$，以 $\mu,v$ 记均值和方差，若 $\mu v>0$，Cauchy–Schwarz 给 $\mu E X^3\ge(E X^2)^2$，从而 $\operatorname{Cov}(X^2,X)\ge v(\mu+v/\mu)\ge2v^{3/2}$，故 $w\ge4v^2$。退化情形也成立。以 $[0,T]$ 的均匀概率 $\Pr_T$ 计算，任取 $0<d<b_0$ 有
$$
 \Pr_T(v>d)\cdot T^{-1}\int_0^T w
                 \ \ge\ 4\big(T^{-1}\int_0^T v-d\big)_+^2 .
$$
所以两星普通平均只要沿一列前缀有界，该列就有固定正比例的对数尺度，在真实端键读数 $A_n$ 上超出 $1+d$（先于 $d$ 和 $b_0$ 之间取一个阈值，再用 (3)）。该占比若趋零，同一列上的两星平均必须发散。这两种结果均允许泡权平均偏向其它半径。
