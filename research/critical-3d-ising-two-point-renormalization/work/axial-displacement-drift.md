# 原轴位移的单调性与边际比值的累计超出量

取原临界零场无限自由态。记 $d(r)=D(\lfloor r\rfloor e_1)$，$D(v)=\sum_y[G(y+v)-G(y)]^2$。有一个不依赖角向极限的精确格不等式
$$
                       d(n+1)\ge d(n)\qquad(n\ge0).                     \tag{1}
$$
与[固定倍率增量](marginal-displacement.md)合用，给原格轨迹一个带符号的限制。置 $A_k(n)=d(kn)-d(n)$、$a=\log2$、$b=\log3$、$\lambda_0=b/a$。若 $p_*>1$，则在所有充分大的整数 $N$，
$$
 c A_2(N)\le \sum_{n\le N}\frac{A_3(n)-\lambda_0 A_2(n)}n
                   \le C A_2(N).                                      \tag{2}
$$
这包括尚未排除的 $p_*=3/2$。在所引用的仓内全尺度增益下，$A_2(N)\to\infty$。因此真实比值必须无穷多次严格超过 $\lambda_0$，且在 $A_2(n)>0$ 的尾部，
$$
 \sum_{n_0\le n\le N}\frac{(A_3(n)/A_2(n)-\lambda_0)_+}{n}
                         \ge c'\log A_2(N)-C'.                         \tag{3}
$$
另一方面，在端点下其下极限至多 $\lambda_0$。要得到严格空间幂，仍须把这种累计超出加强为一个持久的正间距或取得另一种原模型估计。

## 时间切片的原生比较

在两个横向坐标作 Fourier 变换，固定横动量 $p\in\mathbb T^2$，记 $g_p(j)$ 为全格谱密度 $\widehat G(k,p)$ 关于纵动量 $k$ 的第 $j$ 个 Fourier 系数。红外上盖及 $G(x)\to0$ 给绝对连续谱；对几乎每个 $p\ne0$，$\widehat G(\cdot,p)$ 有界，从而 $g_p\in\ell^2(\mathbb Z)$。对任何有限支撑的同层线性自旋窗 $f$，其相隔 $j$ 层的协方差等于 $\langle f,T^j f\rangle_{\rm OS}$，其中 $T$ 是正的自伴压缩。故 $j\ge0$ 时该协方差非负且随 $j$ 不增。写成横动量积分后，这对所有三角多项式平方模 $|\widehat f(p)|^2$ 成立；取逼近恒等的正核即可得到 $g_p(j)\ge g_p(j+1)\ge0$ 几乎处处。取可数交，与格反射给出的 $g_p(-j)=g_p(j)$ 合用。[格面和半格面反射正性](axial-precision.md) · [三维红外界](cylinder-resolvent.md)

于是每个这样的序列都是居中整数区间指标的正混合。其自相关 $c_p(n)=\sum_j g_p(j)g_p(j+n)$ 在 $n\ge0$ 非增，因为两个居中区间在相对平移 $n$ 后的重合长度非增。逐个 $p$ 展开平移差平方，再作横向 Plancherel，
$$
 d(n)=2\int_{\mathbb T^2}[c_p(0)-c_p(n)]\,\frac{dp}{(2\pi)^2}.
$$
也可直接从全格的乘子 $|e^{ink}-1|^2\widehat G(k,p)^2$ 积分得到此式；红外上盖使该乘积在三维零频附近可积。每个 $n$ 的差均可积，因而 (1) 得证。

## 用尺度区间的边界项计算带号和

先用实尺度 $w(t)=d(e^t)$。对 $U>T$，平移积分给出准确恒等式
$$
 \int_T^U [w(t+b)-w(t)-\lambda_0(w(t+a)-w(t))]\,dt
   =F(U)-F(T),\quad
 F(U)=\frac1a\int_a^b\int_0^a [w(U+t)-w(U+s)]\,ds\,dt .              \tag{4}
$$
由 (1) 积分项非负。取 $s$ 在零的固定右邻域，取 $t$ 在 $b$ 的固定左邻域，使 $e^{t-s}>2$。这部分被积项下盖为 $A_2(\lfloor e^{U+s}\rfloor)$，由固定倍率增量及点态倍径比较与 $A_2(\lfloor e^U\rfloor)$ 同阶。全矩形上的上盖可取 $d(4\lfloor e^U\rfloor)-d(\lfloor e^U\rfloor)$，也是同阶。故 (4) 给连续积分形式的 (2)，此形式适用于所有 $p_*$。

将 $r=e^t$ 分成 $[n,n+1)$，$d(kr)$ 与 $d(kn)$ 的差在 (1) 下至多 $d(kn+k)-d(kn)$。再将该区间的对数长度换为 $1/n$。各项的累计绝对误差，至固定倍数，至多为
$$
 C\sum_{n\ge1}\frac{d(4n)}{n^2}
 +C\sum_{j\ge1}\frac{d(j+1)-d(j)}{j}.
$$
当 $p_*>1$，由 $D(v)\asymp B_{|v|}$ 及平方泡壳和，有某个 $\delta>0$ 使 $d(n)\le C n^{1-\delta}$。第一和有限，第二和经分部求和也有限。这给 (2)。记 $e_n=(A_3(n)/A_2(n)-\lambda_0)_+$ 于大 $n$；固定倍率比较使 $e_n$ 有界。(2) 给 $A_2(N)\le C+C\sum_{n\le N}e_n A_2(n)/n$，忽略初段并把 $n=N$ 项吸收到左边。离散 Gronwall 不等式即给 (3)。[位移与平方泡两侧比较](fixed-intersection.md)

若另有 $A_3(n)/A_2(n)\to\lambda_0$，倍率反演已给 $p_*=3/2$，且 $(w(U+t)-w(U))/A_2(\lfloor e^U\rfloor)\to t/a$ 对固定 $t$ 成立。由 (1) 和紧区间的统一上盖，(4) 可用支配收敛算出 (2) 左侧带号和除以 $A_2(N)$ 的精确极限 $b(b-a)/(2a)$。特别，在 $G(x)\sim |x|^{-3/2}\ell(|x|)$、$\ell$ 正慢变的候选轨迹上，带号和渐近于 $4\pi b(b-a)\ell(N)^2$，这里的常数保留原格振幅。[原增量的边际反演与常数](marginal-displacement.md)

## 严格分支上足以锁定绝对振幅的误差总量

记 $\lambda_n=A_3(n)/A_2(n)$。若 $\lambda_n\to\lambda>\lambda_0$ 且
$$
                    \sum_{n\ge n_0}|\lambda_n-\lambda|/n<\infty ,       \tag{5}
$$
则原模型有真正的固定纯幂振幅。具体地，令 $0<\kappa\le1$ 为 $(3^\kappa-1)/(2^\kappa-1)=\lambda$ 的唯一解，$p=(3-\kappa)/2$。此时 $d(R)/R^\kappa\to C\in(0,\infty)$，故 $G(x)\sim\sqrt{C/I_p}\,|x|^{-p}$，$I_p$ 为[原位移的绝对常数](displacement-inversion.md)。这个判据只要求实际 FK 位移的无量纲比值及其尺度误差总量。

由[单比值反演](marginal-displacement.md)，$d(R)$ 以 $\kappa$ 正则变化，$A_2(R)\sim(2^\kappa-1)d(R)$。置 $f(u)=e^{-\kappa u}w(u)$，
$$
 P(u)=3^\kappa\int_u^{u+b} f(v)\,dv
       -\lambda 2^\kappa\int_u^{u+a} f(v)\,dv .
$$
慢变的一致收敛给 $P(u)/f(u)\to c_\kappa=3^\kappa b-\lambda 2^\kappa a>0$。最后的严格符号等价于 $(3^\kappa-1)/(2^\kappa-1)$ 对正 $\kappa$ 的导数为正。$P$ 局部绝对连续，几乎处处有
$$
 P'(u)=e^{-\kappa u}\{w(u+b)-w(u)-\lambda[w(u+a)-w(u)]\}.
$$
取 $n=\lfloor e^u\rfloor$，将大括号换成 $(\lambda_n-\lambda)A_2(n)$ 的误差至多 $C(1+\sqrt{d(4n)})$。这是因为 $\sqrt{D(v)}$ 为平移差的 $\ell^2$ 范数，增减一个有界位移只能将这个范数改变有界量。用 $d(n)=n^{\kappa+o(1)}$、$P(u)\asymp e^{-\kappa u}d(n)$ 除上式，得
$$
      |(\log P)'(u)|\le C\bigl(|\lambda_n-\lambda|+e^{-\kappa u/3}\bigr)
$$
于充分大 $u$。由 (5) 可积，$\log P$ 遂有有限实极限，$P/f\to c_\kappa$ 给所需的正有限 $C$。原轨迹是否满足 (5) 仍待证明。
