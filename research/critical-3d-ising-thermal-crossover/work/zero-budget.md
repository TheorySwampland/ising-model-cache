# 任意场强上的有限盒零点分布误差

在三维最近邻 Ising 高温相，令 $r=\lceil\xi_{\exp}\rceil$、$\chi=m_\beta'(0)$，$\Lambda$ 是边长 $L$ 的自由立方体。$\mathfrak n_\beta,\mathfrak n_\Lambda$ 分别是体相与自由盒的每站正虚场零点测度，包含重数及周期重复。比较按零场磁化率加权的概率律
$$
 d\mu_\beta(y)=\frac{2\,d\mathfrak n_\beta(y)}{\chi y^2},\qquad
 d\mu_\Lambda(y)=\frac{2\,d\mathfrak n_\Lambda(y)}{\chi_\Lambda y^2},
 \qquad \chi_\Lambda=|\Lambda|^{-1}\sum_x\chi_{\Lambda,x}.
$$
对任何 $a>0$、$0<\delta\le1$，令 $F_i(a)=\mu_i((0,a])$。有温度、盒长和所测场强一致的常数使
$$
 F_\Lambda(a)\le F_\beta(e^\delta a)+E,\qquad
 F_\beta(a)\le F_\Lambda(e^\delta a)+E,\qquad
 E=C\min\{1,r/(\delta L)\}.                                         \tag{1}
$$
因此对任意可随温度改变的单位 $a_0>0$，两者在 $\log(y/a_0)$ 上的 Lévy 距离至多 $C\min(1,\sqrt{r/L})$。这在 $L/r\to\infty$ 时允许对同一个移动场窗比较完整分布。下证还给每个内点的指数精度。

## 从根热迹得到可测的多项式矩

取根 $x\in\Lambda$，$d_x=\mathrm{dist}_\infty(x,\partial\Lambda)$ 为到内边界的距离。先用共同分母 $\chi$ 定义次概率测度
$$
 d\nu_x(y)=2(\chi y^2)^{-1}\,d\mathfrak n_{\Lambda,x}(y),\qquad
 \epsilon_x=1-\nu_x((0,\infty))=1-\chi_{\Lambda,x}/\chi
      \le C e^{-c d_x/r}.
$$
末步使用自由盒的六面镜像界和 $G_\beta/\chi$ 的指数矩。由增键完全单调性，体相与根的热迹 $K_i(s)=\int e^{-s y^2}d\mathfrak n_i(y)$ 满足 $K_\beta(s)\ge K_{\Lambda,x}(s)$。具体地，把盒嵌入更大自由图并恢复连边，根响应之差是 $u=h^2$ 的完全单调函数。高温耗尽时其逐点极限仍完全单调，Laplace 表示唯一性及热迹在 $s>0$ 连续给出所述次序。于是 $2(K_\beta-K_{\Lambda,x})\,ds/\chi$ 是总质量恰为 $\epsilon_x$ 的正测度。[根表示、增键定理 (7) 及边界估计 (2)](free-cube-turn.md)

固定 $a>0$，作变换 $v=v_a(y)=a^2/(a^2+y^2)\in(0,1)$。对所有整数 $k\ge0$，
$$
 0\le \int v^k\,d(\mu_\beta-\nu_x)\le\epsilon_x.                   \tag{2}
$$
事实上，给定 $y$，取速率 $y^2$ 的指数时间 $S$，再取条件均值 $a^2 S$ 的 Poisson 变量 $N$。直接积分给 $P(N=j\mid y)=(1-v)v^j$，所以 $P(N\ge k\mid y)=v^k$。在 $y$ 分别取 $\mu_\beta,\nu_x$ 权重时，$S$ 的密度分别是 $2K_\beta/\chi,2K_{\Lambda,x}/\chi$。用 $0\le P(\mathrm{Pois}(a^2s)\ge k)\le1$ 积分即得 (2)，包括 $k=0$。这一步同时控制在每个尺度的全部单项式矩。

## 在两道阈值之间逼近指示函数

对整数 $n\ge1$ 存在次数至多 $n$、$0\le P(v)\le1$（$0\le v\le1$）的实多项式，使
$$
 \begin{split}
  y\le a &\quad\Longrightarrow\quad P(v_a(y))\ge1-Ce^{-cn\delta},\\
  y\ge e^\delta a &\quad\Longrightarrow\quad P(v_a(y))\le Ce^{-cn\delta}.
 \end{split}                                                         \tag{3}
$$
把 $v=(1+\cos\theta)/2$ 写成 $\theta=2\arctan(y/a)\in[0,\pi]$。两阈值角为 $\theta_0=\pi/2$、$\theta_1=2\arctan(e^\delta)$。由于对数场导数为 $1/\cosh(\log(y/a))$，半间距 $\eta=(\theta_1-\theta_0)/2\asymp\delta$。在圆上以偶弧 $|\theta|\le(\theta_0+\theta_1)/2$ 的指示函数，卷积单位积分的非负核
$$
 J(\theta)\propto
 \left[\frac{\sin(k\theta/2)}{k\sin(\theta/2)}\right]^{2m},\qquad
 k=\lceil4\pi/\eta\rceil,\qquad m=\lfloor n/k\rfloor .
$$
当 $n\ge2k$ 时，$m\ge n/(2k)$，次数 $m(k-1)\le n$。原核在 $|\theta|\le1/(k\sqrt m)$ 上至少为绝对正常数，故其归一化前积分至少为 $c/(k\sqrt m)$。在 $\eta\le|\theta|\le\pi$ 上用 $[\pi/(k|\theta|)]^{2m}$ 积分，归一化后尾至多
$C k\eta\sqrt m\,(\pi/(k\eta))^{2m}/(2m-1)\le C e^{-cm}$。
卷积因此满足 (3)，它关于 $\theta$ 偶，故是 $\cos\theta=2v-1$ 的多项式。$n<2k$ 时 $n\delta$ 有绝对上界，扩大 (3) 的常数并取 $P=1/2$ 即可。

对任何上述 $P(v)=\sum b_jv^j$ 均有 $\sum|b_j|\le C_0^n$。将 $P((1+\cos\theta)/2)$ 展为余弦级数，每项系数至多为 $2$。Chebyshev 递推说明 $T_j(2v-1)$ 的单项式系数绝对值之和至多为 $7^j$，因为相邻递推的系数范数上界为 $6$ 和 $1$。求和后取绝对常数 $C_0$ 即可。

在 (2) 上用这一系数界，再用 (3) 两侧积分。对于 $(\rho,\rho')=(\mu_\beta,\nu_x)$ 以及互换顺序，皆有
$$
 \rho((0,a])\le\rho'((0,e^\delta a])+C e^{-cn\delta}+C_0^n\epsilon_x.
$$
取 $n=\max\{1,\lfloor c_0 d_x/r\rfloor\}$、$c_0>0$ 足够小，得到根误差 $C e^{-c\delta d_x/r}$。根在边界上时同式由总质量界成立。对根求平均，由每个边界层至多含 $CL^2$ 个站，指数和至多给 $C\min\{1,r/(\delta L)\}$。所有 $\nu_x$ 的平均为 $(\chi_\Lambda/\chi)\mu_\Lambda$；改用归一概率的附加误差 $1-\chi_\Lambda/\chi\le C\min\{1,r/L\}$。这证明 (1)。选 $\delta=\min\{1,\sqrt{r/L}\}$，应用实轴 Lévy 距离的两阈值定义即得开头结论。

## 任意谱窗及边界尺度

给定 $0<a<b$ 及 $I=(a,b]$，记 $I^\delta=(e^{-\delta}a,e^\delta b]$。由两端阈值和 (1)，对 $(i,j)=(\beta,\Lambda)$ 及其互换都有
$$
          \mu_i(I)\le\mu_j(I^\delta)+C\min\{1,r/(\delta L)\}.         \tag{4}
$$
若 $\mu_\beta(I)\ge p>0$，只在 $d_x\ge L/4$ 的中心根使用两侧阈值，误差降到 $C e^{-c\delta L/r}$。因此
$$
 L\ge C\frac r\delta\log(2/p)
  \quad\Longrightarrow\quad \mu_\Lambda(I^\delta)\ge c p,\qquad
  \mathfrak n_\Lambda(I^\delta)\ge c\chi a^2 e^{-2\delta}p.           \tag{5}
$$
此处实际先对中心根的 $\nu_x$ 得到 $p/2$，它们占固定站数份额，直接平均便得使用 $\chi$ 的计数下界。区间端点、宽度以及质量 $p$ 均可随温度而变。特别地，若体相首降 $H=H_1$ 所在的 $I_H=[H/4,8H]$ 有 $\mu_\beta(I_H)\gtrsim 1/M$，固定相对缓冲只须 $L\gtrsim r\log(2M)$。先前在该特定转折窗还能免去缓冲；(4)–(5) 对窗口的选择没有转折条件。闭区间版本由端点连续逼近得到。[指定首降窗内的计数 (3)](free-cube-turn.md)

去掉乘法缓冲后不存在由小热迹亏损保证的统一阈值误差，即使只比较真正的铁磁 Ising 图也是如此。两自旋之间给耦合 $J>0$，均匀场配分函数为 $2e^J\cosh(2h)+2e^{-J}$；第一正虚零点 $\alpha(J)=\tfrac12\arccos(-e^{-2J})$ 随 $J$ 严格下降。把 $J$ 增至 $J+s$，每站磁化率 $1+\tanh J$ 的增加为 $O(s)$，而在两个首零之间取阈值，原图累计计数为零，新图为每站 $1/2$，其磁化率加权质量也有固定正下界。这检验的是根热迹顺序与小总亏损所能推出的精度。式 (1) 给出自由盒实际测度的收敛速率；振幅目标仍需在匹配场 $h_0$ 的窗口中找到正常数质量。

## 原始计数在固定阈值上的表面积误差

对未加权的每站零点计数，有不需缓冲的另一种界。记 $N_L(a)=\mathfrak n_{\Lambda_L}((0,a])$，$N_\beta(a)=\mathfrak n_\beta((0,a])$。在三维最近邻模型，
$$
                \sup_{a\ge0}|N_L(a)-N_\beta(a)|\le 3/L .              \tag{6}
$$
此界对所有有限非负逆温度一致。每个正逆温度的体相零点测度均无原子。这里的误差单位是原始每站计数；在每相关体积只有常数个零点的窗内，(6) 单独保证相对精度要求 $L\gg r^3$。

证明先比较同一有限图的一条物理边取两个不同非负耦合 $J_0,J_1$。图有 $n$ 个站。取 $0<\theta<\pi$，将配分函数改写成 $w=\cot\theta$ 的实多项式
$$
 P_J(w)=(\sin\theta)^{-n} Z_J(i\theta)
       =\sum_\sigma e^{H_J(\sigma)}\prod_{v}(w+i\sigma_v).
$$
自旋翻转给实系数，首项系数为 $Z_J(0)>0$。由 Lee–Yang 圆定理，所有 $n$ 个根均实，含重数；$\theta=0,\pi$ 处无零点。对任意 $0\le u\le1$，$(1-u)P_{J_0}+uP_{J_1}$ 仍是中间铁磁系统的多项式乘正常数。事实上，在该边的两种自旋积 $\tau=\pm1$ 上，权因子为 $A_\pm=(1-u)e^{\pm J_0}+ue^{\pm J_1}$；有效耦合等于 $\tfrac12\log(A_+/A_-)\ge0$，共同常数是 $\sqrt{A_+A_-}$。

这样的实根多项式线段两端在任意阈值一侧的根数最多相差一。为兼顾重根和零耦合，固定一个不是两端根的阈值 $w_0$。多项式在 $w_0$ 的值对 $u$ 仿射，所以只可能在一个内部参数 $u_*$ 过零，且此时 $Q(w_0)\ne0$，其中 $Q=P_{J_1}-P_{J_0}$。若该根重数为 $m$，则附近根方程可写成 $u-u_*=-P_{u_*}(w)/Q(w)=c(w-w_0)^m(1+O(w-w_0))$，$c\ne0$。若 $m$ 偶数，$u_*$ 的一侧局部无实解；若 $m\ge3$ 为奇数，该实解析函数在 $w_0$ 左右严格同向单调，附近每个 $u\ne u_*$ 仅有一个简单实解。两种情形都与按重数局部有 $m$ 个根且各根均实矛盾。因此每个穿越至多一根，根连续性与恒正首项保证其余过程不改变阈值两侧的个数。最后单侧逼近可包括端点多项式本身的根。对连通正耦合图，这也可直接从 Hou–Jiang–Newman 的单边零点轨道互不相交结论读出。[单边零点运动定理](https://arxiv.org/abs/2208.00917)

将边长 $M=mL$ 的自由盒平铺为边长 $L$ 的盒，恢复三个方向一共 $3(m-1)M^2$ 条界面边。断开时每站累计计数等于 $N_L$，单边估计遂给 $\sup_{0\le a\le\pi}|N_M(a)-N_L(a)|\le3/L$。任意两种边长取公共倍数，故 $N_L$ 在阈值上一致 Cauchy，极限距 $N_L$ 至多 $3/L$。这也构造了每周期测度的一致累计极限；在高温相它与弱收敛定义的 $N_\beta$ 相同。各周期质量均为一，(6) 因此成立于全部 $a\ge0$。

若 $\beta>0$，连通自由盒的零点全为单根，故 $N_L$ 在每一点的跳跃至多 $L^{-3}$。一致逼近表明极限在该点的跳跃至多 $6/L+L^{-3}$，令 $L\to\infty$ 即得无原子，周期端点亦由同一估计控制。$\beta=0$ 时每站谱在 $\pi/2+\pi\mathbb Z$ 的正半轴处有单位原子，(6) 仍成立。[Nishimori–Griffiths 单根定理，Hou–Jiang–Newman 命题 1](https://arxiv.org/pdf/2208.00917#page=6)
