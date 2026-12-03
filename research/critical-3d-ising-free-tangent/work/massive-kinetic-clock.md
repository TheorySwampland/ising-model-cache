# 按实际易感率追踪两点函数的动能系数

在三维齐次最近邻 Ising 无限自由态，始终取 $0<\beta<\beta_c$，记 $g(z)=G_\beta(0,z)$，$v=\chi(\beta)=\sum_zg(z)$，$P_v(z)=g(z)/v$，$l_v^2=\sum_z|z|_2^2P_v(z)$。$l_v^2/6$ 是二阶矩关联长度的平方。$P_v$ 是一条磁腿自由外端的位置律。下面只使用真实温度的亚临界两点与整数电流，将质量调节交给严格递增的参数 $v$。这是将动能系数作为单独观测跟踪的 Ising 实现。[Wilson 构造的动能系数与其模型假设](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Progress/CLASSICAL_KIN_RECURSION)

## 两根从相邻点出发的精确合并

在温度 $\beta=\beta(v)$ 独立抽 $X,Y\sim P_v$ 及一枚均匀有向最近邻步 $e$。令 $Z=X+e+Y$，从 $-X$ 到 $0$、从 $e$ 到 $e+Y$ 各抽一份独立有源电流，$S$ 为两条磁腿在完整并图中处于**不同**分量的事件。重复端点按换源恒等式的重复标签处理，一对端点恰重合时取无源流并标记该端点所在分量。则对任何有界 $f$，
$$
 \frac{d}{d\beta}\sum_z f(z)G_\beta(z)
       =6v^2\mathbb E_\beta[f(Z)\mathbf1_S],\qquad
 \frac{d}{dv}\sum_z f(z)G_{\beta(v)}(z)
       =\mathbb E_{\beta(v)}[f(Z)\mid S].                           \tag{1}
$$
对 $f=1$ 得 $v'=6v^2\Pr(S)>0$。在热微分中对每条无向键展开 $\operatorname{Cov}(\sigma_0\sigma_z,\sigma_u\sigma_w)$；两种跨键磁配对分别乘以其两源电流分离率，二者相加即为此协方差。取有向键之和包含这两项，平移键至 $(0,e)$ 即得 (1)。亚临界指数衰减及 Lebowitz 乘积上盖使二阶矩权和有界 Fourier 权的同一求和、微分成立，可从有限自由盒取极限。亚临界紧温区可用较高亚临界温度的上盖。[热微分及随机电流换源](https://arxiv.org/html/1912.07973v4#S3)

对 $v=1$ 的零耦合起点，(1) 写成无符号分布递推
$$
 vP_v=\delta_0+\int_1^v \mathcal L_w(Z\mid S)\,dw .                \tag{2}
$$
若暂时取不带选取的合并律，每步拼合两条独立磁腿及一个最近邻步。这套替代递推的 Fourier 解为 $\widehat G^{\rm ref}_v(k)^{-1}=1-\varphi(k)+\varphi(k)/v$，$\varphi(k)=\frac13\sum_{j=1}^3\cos k_j$。原模型与此解的差别完全进入按 $S$ 选取端点的位置偏差。无需假定稀有的 $S$ 有统一概率下界。

## 精确扣掉质量

对 $k$ 在开 Brillouin 区内部且 $\widehat G>0$ 的点，令
$$
 b_v(k)=\mathbb E_v[\cos(k\cdot Z)\mid S]
                       -\varphi(k)\widehat P_v(k)^2 .
$$
倒数的链式法则给
$$
 \widehat G_{\beta(v)}(k)^{-1}
     =1-\varphi(k)+\frac{\varphi(k)}v
          -\int_1^v\frac{b_w(k)}{\widehat G_{\beta(w)}(k)^2}\,dw.  \tag{3}
$$
这在 $k=0$ 给准确的 $1/v$。对每个有限 $v$，展开在零动量处的二次项，等价地直接在 (1) 取 $f(z)=|z|^2$，得到
$$
 \frac{d\log(l_v^2/v)}{d\log v}
        =\frac{\mathbb E_v[|Z|^2\mid S]}{l_v^2}-2.                 \tag{4}
$$
$\widehat G(k)^{-1}=v^{-1}+[l_v^2/(6v)]|k|^2+O_\beta(|k|^4)$，所以 (4) 是实际动能流。未筛选时 $\mathbb E|Z|^2=2l_v^2+1$，多出的一是那枚格步。取任意固定 $v_0>1$，(4) 自 $v_0$ 积分，纯格步在参考扩散流上只给有限的对数改变量。若要直接在原流中扣掉这一步，由滑动红外界 $v\le C l_v^2$（半数磁质量在 $O(l_v)$ 球内）得 $\int_{v_0}^\infty l_v^{-2}\,d\log v<\infty$。故实际长期动能增长只由分离事件对端点二次矩的**超额**承担。

## 可直接达到非高斯门槛的亚临界条件

实际临界轴向最慢幂记为 $p_*=\liminf[-\log G_{\beta_c}(re_1)]/\log r$。MMS 给 $\chi_R(\beta_c)\le C_\epsilon R^{3-p_*+\epsilon}$。亚临界磁腿的二阶矩界与温度单调性给
$$
 v/2\le \chi_{\lceil 2l_v\rceil}(\beta)\le
               \chi_{\lceil 2l_v\rceil}(\beta_c)
               \le C_\epsilon(1+l_v)^{3-p_*+\epsilon}.
$$
因此不要求任何临界指数存在就有
$$
 \liminf_{v\to\infty}\frac{\log(l_v^2/v)}{\log v}
                 \ge\frac{p_*-1}{3-p_*}.                           \tag{5}
$$
在全高斯反设中，采用洛伦兹单元 $p_*\ge6/5$ 的推论，(4) 在**每个充分大的截止** $V$ 前均须支付
$$
 \frac1{\log(V/v_0)}\int_{v_0}^{V}
       \left(\frac{\mathbb E_v[|Z|^2\mid S]}{l_v^2}-2\right)
                           d\log v\ \ge\ \frac19-o(1).             \tag{6}
$$
若 $p_*=3/2$，右端加强为 $1/3-o(1)$。证明其左端沿无穷多个截止严格低于 $1/9$ 一个固定量，就闭合非高斯子列；也可独立直接证明 (5) 左端 $<1/9$。这是亚临界原两点估计，允许温度逐步逼近。可把 (6) 的未除对数的积分改为
$$
 6\int_{\beta(v_0)}^{\beta(V)}
        v\,\mathbb E_\beta\left[\mathbf1_S
                       (|Z|^2/l_v^2-2)\right]d\beta ,
$$
$\Pr(S)$ 在换时后精确抵消。可以另选指标以减少罕见长腿的影响。例如若某个 $b<5/9$ 满足 $\liminf_v\mathbb E_{P_v}\log(1+|X|)/\log v<b$，则沿一列有一份固定正的磁质量留在半径 $v^b$ 的盒中，由同一个临界上包络即得 $p_*<6/5$。[原格两点的非高斯充分条件](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)

(6) 尚未给出所需上界。曲率现在归结为相邻两根在分离条件下的真实偏置，可以分别调节所用径向测试与温度窗口。普通相遇概率的上界不能代替端点位置与相遇的相关。直接把 $S$ 略去会预设参考扩散结果，恰好丢掉所需估计。
