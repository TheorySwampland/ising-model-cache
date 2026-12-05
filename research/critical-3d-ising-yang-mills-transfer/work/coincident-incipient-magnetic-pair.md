# 两枚源钉在同一格站时的平方损失

取三维精确临界最近邻零场自由态，反设所有标度子列高斯。取一条无白接触两点切核 $C$ 的尺度列，$U\asymp u_r$、$h_r=U/r^3$、$d=d_{Cr}^{\square}$。若存在 $l=o(r)$ 使
$$
         h_r u_{Cl}\longrightarrow0,\qquad
                  \sqrt d\,q(cl)/h_r\longrightarrow0,                 \tag{1}
$$
则即使两枚真正的有源 IIC 都**钉在同一格点**，总图的无限根的占站测度 $U^{-1}\sum_{z\in K^2}\delta_{z/r}$ 也趋于从零出发的两份独立 Markov 占时之和，过程的 Green 为 $C$。对正对数幂两点 $q(r)\asymp r^{-3/2}[\log(2+r)]^\alpha$，一个充分条件为
$$
                       J_r^2 d_{Cr}^{\square}\to0,\qquad
                       J_r=u_r^2/r^3 .                                \tag{2}
$$
这一步在一条有该振幅余量的列上消除了[同格起点与散开第二枚起点之间的余域方差 (4)](diffuse-incipient-magnetic-pair.md)。在 $\alpha<1/4$ 的参数范围，例如 $d_{Cr}^\square=O((\log r)^{-\gamma})$、$\gamma>4\alpha$，(2) 成立。实际 Ising 是否处于该范围仍需独立估计。

## 一个实际被删分量造成的磁腿跳跃

仍在 $O(r)$ 盒内按 $h(y/r)/U$ 对普通双无源整簇开钟，$0\le h\in C_c^\infty$。$D_t$ 是余域，$H_t(x)\in[0,1]$ 是该域至同一无穷端的原磁腿。记 $\delta_y(x)=H_t(x)-H_{D_t-C_y}(x)$，$C_y$ 来自尚未揭示的真空图；$y$ 已删时取零。以 $N=r^3$，定义归一平方跳预算
$$
  \mathcal B_r(t)=\frac1{NU}\sum_{x,y}h(x/r)h(y/r)\,
                                  E E_{00,D_t}\delta_y(x)^2 .
$$
给每个先固定 $0<\epsilon<1$，若 $1\le l<c\epsilon r$，
$$
 \mathcal B_r(t)\le C_h\frac{u_{C\epsilon r}}{U}
          +C_{h,\epsilon} h_r u_{Cl}
          +C_h d^{1/4}\sqrt{q(cl)/h_r}.                              \tag{3}
$$
常数对 $t$ 在固定段上一致。证明分别保留真空簇的半径与格站数。

首先 $0\le\delta_y(x)\le1$，且在给定余域内 $E_{00,D_t}\delta_y(x)=G_{D_t}(x,y)H_t(y)$。故 $|x-y|\le\epsilon r$ 的全部费用仅为 (3) 首项。在其余位置，若 $C_y\subset Q_l(y)$，确定删站与真空触簇的比较给
$$
  \delta_y(x)\le \sum_{w\in C_y}G_{D_t}(x,w)H_t(w)
                              \le C_\epsilon h_r |C_y\cap Q_l(y)| .
$$
首不等式先对固定剩余域 $D$ 和确定集合 $S$ 证明。删 $S$ 的磁损至多为删尽另一份普通双无源中一切触 $S$ 分量的平均磁损。后者为 $xb+0$ 源根碰到 $S$ 的概率乘 $G_D(x,b)$；对所访站作并界，所得每项恰是 $G_D(x,w)G_D(w,b)$。退远端再代固定的 $S=C_y$。末界用原阻隔尺度的 MMS，即 $G(x,w)\le C_\epsilon h_r$。

乘回同一跳的 $\delta_y(x)$。给同一删域中的实际 $w\in C_y$ 作一访，原磁损根的一标链在 $b\to\infty$ 给
$$
 E_{00,D_t}[\delta_y(x)\mathbf1_{\{w\in C_y\}}]
     \le C G(y,w)[G(x,y)+G(x,w)] .                                   \tag{4}
$$
这是[磁损同根的多标界 (2)](incipient-root-scale-transfer.md)取 $k=1$；有限远磁端一侧的每条腿除以原 $G(0,b)$ 后至多为一。因 $w$ 在 $Q_l(y)$，两条至 $x$ 的腿均不超过 $C_\epsilon h_r$。先对 $w$ 再对 $x,y$ 求和，归一 $NU$ 后便得 (3) 的第二项。

在 $\operatorname{rad}_y C_y>l$ 的部分仅用 $\delta^2\le\delta$。对 $(y,D_t,C_y)$ 及概率一起作 Cauchy–Schwarz。第一笔费用 $\sum_y E P_{00,D_t}(y\in D_t,\operatorname{rad}_y C_y>l)$ 至多 $CN q(cl)$，因为补图真空正是初始样本中所有尚未被钟触到的分量，根的无权大半径事件由初始原图上盖。第二笔费用 $\sum_y E E_{00,D_t}(\sum_{x\in Q}\delta_y(x))^2$ 至多 $C N^2 U\sqrt d$，这正是[任意余域的三近一远 Lee–Yang 估计 (3)](diffuse-incipient-magnetic-pair.md)撤去原规范后的读数。两者开方除以 $NU$，给 (3) 末项。这里没有对任意非对称删域假定六面反射界。

## 回到同一枚无限根

由 (1)、(3) 先送格尺度再令 $\epsilon\downarrow0$，无接触原子压低首项，故 $\sup_{0\le t\le s}\mathcal B_r(t)\to0$ 对每个固定 $s$ 成立。在正对数幂支取
$$
 \frac lr\asymp d^{1/9}J_r^{-4/9}.
$$
若 (2) 成立，则 $l/r\to0$，且 $d\ge r^{-o(1)}$ 使 $l$ 发散，$\log l\asymp\log r$。在固定 $\epsilon$ 下，(3) 的末两项至多 $C_{h,\epsilon}(J_r^2d)^{1/6}$。这说明了 (2) 的振幅门槛。

[同一清除流的平方预算与余域方差 (12)](incipient-root-mass-balance.md#真双-iic-的平方损与单臂回望)将其传为 $N^{-1}\sum h(x/r)\operatorname{Var}_{00}H_s(x)\to0$。为回到指定起点，$EH_s(x)$ 和 $E H_s(x)^2$ 分别为一份、两份同格真 IIC 避钟的概率。平移各自的根至零后，邻近宏观起点只改变所测的确定势，均值差受连续模乘固定倍盒的一访质量上盖，后者归一后有界。故当 $h(0)>0$ 时 $\operatorname{Var}H_s(0)\to0$。对 $h(0)=0$ 的测试先加 $\eta$ 倍原点正 bump，再用相同均值界送 $\eta\downarrow0$。因此
$$
 \lim_r E e^{-s U^{-1}\sum_{z\in K^2}h(z/r)}
                    =[(I+s C h)^{-1}\mathbf1](0)^2 .                 \tag{5}
$$
这确定的是同一枚真实双 IIC 总根的整份占站律。一访上盖给各紧集紧性。另一项可直接读回的量是局部播钟后对两个退远磁端的平均损失：[两窗损失矩阵的式 (5)](separated-magnetic-loss-matrix.md)中，下盖 $c_C(h)$ 在 (1) 下取等，原格磁容量的这一软剂量无需再支付余域方差。全部空间钟函数固定，未在此步交换无限剂量和格尺度。

据此，若能在同一无白尺度从真实两色并图独立下盖 (5) 与两份独立占时之间的正差，便须违反 (1)；在正对数幂支则 $J_r^2 d_{Cr}^{\square}$ 不能在这列趋零。即使两条过程的占时和已识别，实际两色仍可通过在 $U$ 单位下占站甚少的最近邻段接通；(5) 自身还没有给原场的非高斯性。

## 一枚单源簇的空间足迹可代替振幅条件

还有一个几何入口，它不要求 (2)。记 $K^1$ 为从零出发的一份有源 IIC 加独立真空的无限分量。若沿所取无白尺度，对每个固定 $L<\infty$ 有
$$
 \lim_{\delta\downarrow0}\limsup_{r\to\infty}
  r^{-3}E\big|\{z\in Q_{Lr}:\operatorname{dist}_\infty(z,K^1)\le\delta r\}\big|
            =0,                                                       \tag{6}
$$
则同格点双根的结论 (5) 仍成立。不需要 IIC 打到一枚预定小盒后必留下 $c u_l$ 个站，只需其真实占站集的增厚体积在这个次序中消失。

为证，给定普通钟余域 $D_t$，$\operatorname{rad}C_y\le l$ 时 $\delta_y(x)\le H_{D_t}(x)-H_{D_t-Q_l(y)}(x)$。后一项与 $C_y$ 无关。先对另一因子 $\delta_y(x)$ 取条件均值，至多为 $G(x,y)$。再对 $D_t$ 的确定盒磁损用上一节的触簇比较；这次保留源簇的整次命中：
$$
 E[H_{D_t}(x)-H_{D_t-Q_l(y)}(x)]
                \le P^{x\infty,0}_H(K_x^1\cap Q_l(y)\ne\varnothing).
                                                                         \tag{7}
$$
先用有限远端 $b$：在余域用真空簇清尽这枚盒，平均磁损是 $G_{D_t}(x,b)$ 乘同域 $xb+0$ 对盒的命中率。对最初的钟重新求和，准确得到 $G_H(x,b) E^{xb,0}_H[e^{-\sum_{w\in K} t h_w/U}\mathbf1_{\{K\cap Q_l(y)\ne\varnothing\}}]$，因为先揭触钟的全部中性分量只保留没被钟碰到的源根。丢掉指数、退远端即得 (7)。这一步没有要求任意删域的有源命中概率本身随域单调。

当 $|x-y|\ge\epsilon r$ 时用 $G(x,y)\le C_\epsilon h_r$，将 (7) 按 $x,y$ 求和。故 (3) 的中项可替为
$$
 C_{h,\epsilon}\,r^{-3}E\big|\{z\in Q_{Lr}:
                       \operatorname{dist}_\infty(z,K^1)\le l\}\big|
$$
其中 $L$ 仅由钟窗指定。取 $l=\delta r$、$\delta<c\epsilon$ 固定，(3) 的末项在格极限中趋零，因为 $q(c\delta r)/h_r\le C_\delta$。随后用 (6)，再送 $\epsilon\downarrow0$。因此在同格点的 Laplace 变换与 $v_h^2$ 保持固定差额的子列上，真实 $K^1$ 必有一条进一步子列，其增厚到 $o(r)$ 的格站集，在某个确定的 $Q_{Lr}$ 内以正常数概率覆盖正体积分数。结论来自 (6) 的否定、单调性和有界性，可对角选取增厚半径。

与此同时，单 IIC 的归一占站测度的极限是从属 Brownian 占时，其支撑在三维 Lebesgue 体积为零的随机集合中。确实它在空间中的取值包含于三维 Brownian 的闭轨迹中，三维 Brownian 漂向无穷，且对除起点外每个定点的命中概率为零。对有界盒用 Fubini 即给零体积。在有界稍大盒上同时取格站集的 Hausdorff 子极限与磁占站的弱极限，以上正体积事件会给出一批有正体积的极限足迹，归一占站仍在其中的零体积部分。这把不能用 (5) 消去的同点效应交给了**同一枚真实单源簇**的空间几何；单有占站测度收敛不会自动排除这种足迹。
