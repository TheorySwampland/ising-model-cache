# 用一个磁窗的镜像平移恢复质量区间的谱重

取水平方向的实高斯窗 $g$，定标使 $|\widehat g(p)|^2=e^{-a|p|^2}$，$a>0$。深度剖面用固定非零 $0\le h\in C_c^\infty((0,\infty))$，记 $l(E)=\int h(t)e^{-Et}dt$。按[平面预测](plane-prediction-rank.md)定义第 $j$ 个平移的实际磁化 $Y_{j,R}$、面条件均值 $B_{j,R}$，平移距离为 $j\tau$，$\tau>0$ 固定。每个格距只测实标量
$$
 T_{j,R}=E[B_{0,R}B_{j,R}]=E[Y_{0,R}\,\theta Y_{j,R}],\qquad j=0,1,\ldots .
$$
右边只需两枚窗，毋须估计高维条件期望。归一始终为题面的 $b_R$。下文给出由这些读数恢复**同一个原格距**的有限质量区间谱重的显式系数和误差。

写 $S(u)=d_0+\int(u+y)^{-1}\rho_{\rm lat}(dy)$ 为原轴 Stieltjes 函数，取原格质量变量 $m=R\sqrt y$，置 $\rho_R=b_R^2R^5(R\sqrt{\cdot})_*\rho_{\rm lat}$。其 $(1+m^2)^{-1}$ 加权总质量一致有界。以下对 $\rho_R$ 的定量结论采用[原动量密度的定量径向估计 (1)](../../critical-3d-ising-lorentzian/work/spectral-binder-sum.md)。仅对固定 $j$ 的切线公式用相对径向收敛即可。定义 $y_E=e^{-\tau E}$。则
$$
 \left|T_{j,R}-\int_0^\infty y_E^j\,d\omega_R(E)\right|\le C R^{-1/3},
 \quad
 d\omega_R(E)=\frac{l(E)^2 e^{-aE^2}}{4\pi}
      \left[\int_{[0,E]}e^{am^2}\rho_R(dm)\right]dE .                  \tag{1}
$$
常数与平移次数 $j$ 无关。具体从原三维频率积分出发，时间因子为 $H_{0,R}(w)H_{j,R}(w)$。连续变换第二项是 $e^{-ij\tau w}\widehat h(w)$，采样带来的每个别名只多单位模相位，故在[预测费用 (3) 的径向近似](plane-prediction-rank.md)中误差对 $j$ 一致。轴 Stieltjes 常项仅给接触，镜像窗支撑分离使其积分为零。对每个质量 $m$，先对时间频率反演，得到 $l(E)^2e^{-j\tau E}/(2E)$，$E=\sqrt{|p|^2+m^2}$。在二维水平频率上用极坐标 $|p|d|p|=E\,dE$，积掉高斯窗即得 (1) 的系数。$j=0$ 的等式与分离窗的二阶上盖给 $\sup_R\omega_R([0,\infty))<\infty$；也可直接用加权总谱重估计。

给定 $\phi\in C_c^2([0,\infty))$，允许 $\phi(0)\ne0$。在 $0<y\le1$、$E=-\log(y)/\tau$ 上定义
$$
 W_\phi(y)= -4\pi\frac{e^{aE^2}}{l(E)^2}
                       \frac{d}{dE}\big[e^{-aE^2}\phi(E)\big],
 \qquad W_\phi(0)=0.
$$
这是 $[0,1]$ 上的 Lipschitz 函数。对 (1) 方括号中的累积量作 Stieltjes 分部积分，有
$$
 \int \phi(m)\rho_R(dm)=\int W_\phi(y_E)\,d\omega_R(E).               \tag{2}
$$
等价地先交换 $m,E$ 的次序，再从 $E=m$ 积微分直至无穷远；故 $m=0$ 处的原子也完整计入。沿任何固定的真实场切线，相同公式对其非接触谱 $\rho$ 精确成立。所有 $T_j$ 是有限测度在紧区间 $0\le y\le1$ 上的 Hausdorff 矩，故决定这份测度，继而由 (2) 决定整个 $\rho$。即使有三维接触项，其强度也由原来的 $E X(\psi)^2=1$ 随即确定。因此全体实际协方差有唯一极限，当且仅当这一个固定窗的每个整数深度镜像读数在全实格距上收敛。

## 有限格距的反演精度

若 $P_N(y)=\sum_{j=0}^N c_jy^j$ 在 $[0,1]$ 上逼近 $W_\phi$，则
$$
 \left|\int\phi\,d\rho_R-\sum_{j=0}^N c_jT_{j,R}\right|
 \le C\left(\|W_\phi-P_N\|_\infty+R^{-1/3}\sum_j|c_j|\right).        \tag{3}
$$
取 $w(\theta)=W_\phi((1+\cos\theta)/2)$ 的偶周期延拓。以归一化的正核
$[\sin(m\theta/2)/\sin(\theta/2)]^4$ 作圆周卷积，$m=1+\lfloor N/2\rfloor$，所得偶三角多项式的次数至多 $N$，即 $y$ 的多项式。该核的归一积分为 $\asymp m^3$，用 $\min(m,\pi/|\theta|)^4$ 积分知归一化一阶绝对矩为 $O(1/m)$。因而一致误差至多 $C\operatorname{Lip}(W_\phi)/N$。卷积系数皆由 $2\|W_\phi\|_\infty$ 上盖；将 $\cos(j\theta)$ 换为 $T^{\rm Ch}_j(2y-1)$，三项递推给其幂系数绝对和至多 $7^j$。故 (3) 的右侧至多
$$
 C\big[N^{-1}\operatorname{Lip}(W_\phi)
            +7^N R^{-1/3}\|W_\phi\|_\infty\big] .                     \tag{4}
$$
对固定的光滑 $\phi$ 还可直接截断 $w$ 的余弦级数；周期光滑性和逐次分部积分使 (4) 第一项对任意固定 $b>0$ 改为 $C_{\phi,b} N^{-b}$。此构造给两格距同一个线性读数，若实际的 $T_{j,R}$ 各有绝对测量误差至多 $\xi$，在第二项把 $R^{-1/3}$ 换成 $R^{-1/3}+\xi$ 即可。

具体取 $N=\lfloor c\log R\rfloor$、$c\log7<1/3$。对任一固定 $M_0<\infty$，在 $\delta\le M\le M_0$ 用两枚从一平滑降至零的质量截止函数夹住 $1_{[0,M]}$，过渡带分别为 $[M-\delta,M]$、$[M,M+\delta]$。它们给 $\|W\|_\infty\le C_{M_0}/\delta$、$\operatorname{Lip}(W)\le C_{M_0}/\delta^2$。例如 $\delta=(\log R)^{-1/3}$ 时，两份用原格 $0\le j\le N$ 读数算出的估计分别为所选平滑下、上界谱重加 $O_{M_0}((\log R)^{-1/3})$。因此可以在逐渐缩小的质量带宽下夹住原格低质量谱重；两界之间还含过渡带中真实的谱重。邻近截止的集中质量和格点无穷端的逃逸仍须由数据判定。以上反演给固定磁窗以外的二点谱作跨起点比较，一般非高斯切线的高阶律仍须另外选择。
