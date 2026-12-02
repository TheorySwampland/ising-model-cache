# 分离磁腿对各距离热扰动的累计响应

取三维最近邻、零外场的临界 Ising 无限自由态，记 $G(x)=\langle\sigma_0\sigma_x\rangle$，$q(r)=G(re_1)$，$\chi_R=\sum_{|x|_\infty\le R}G(x)$。下面给出以一次正热扰动取得非高斯子列的充分条件，独立于洛伦兹单元的一倍率条件定理。每个尺度上的辅助扰动只在一个有限区域内作零强度微分，最终使用的是原模型在零扰动时的磁化场。

## 选择原模型的尺度

可固定任意 $0<\eta<2^{3/2}-1$，取无界的二幂 $R$ 满足
$$
                        \chi_{2R}\ge(1+\eta)\chi_R.                 \tag{1}
$$
事实上，已发表的反射不等式给 $p_*=\liminf[-\log q(r)]/\log r\le3/2$，不要求指数存在。MMS 比较 $q(|x|_1)\le G(x)\le q(|x|_\infty)$ 使 $\limsup_n n^{-1}\log_2\chi_{2^n}\ge3/2$。若 (1) 从某级起一直失败，连乘与该下界冲突。在 (1) 上还得到
$$
                  c_\eta\chi_R\le R^3q(R)\le C\chi_R .              \tag{2}
$$
左式来自 $\chi_{2R}-\chi_R\le C R^3q(R)$，右式来自内侧 $\ell^1$ 球。这个选择保证三个预定区域间的每一条宏观磁腿都有原方差单位下的正幅度。[Duminil-Copin–Panis，定理 1.3](https://arxiv.org/html/2404.05700v2#S1) · [临界慢指数推论](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md)

固定三个闭包两两分离的小立方体 $D_1,D_2,D_3\subset\mathbb R^3$，使其并集的 $\ell^1$ 直径严格小于一。在前两个中各取一枚非零非负紧光滑测试 $a_i$，令 $A_i=\sum_xa_i(x/R)\sigma_x$。写 $B_R=R D_3\cap\mathbb Z^3$，$M_B=\sum_{x\in B_R}\sigma_x$，$g_i(x)=\langle A_i\sigma_x\rangle$，$m_R=\langle A_1 A_2\rangle$。由 (2) 和固定几何，
$$
         g_i(x)\asymp\chi_R\quad(x\in B_R),\qquad
         m_R\asymp V_R:=R^3\chi_R .                                \tag{3}
$$
下界只需保留每个 $a_i$ 大于一固定正数的小盒，每对格点的距离都在 MMS 下界的适用范围。上界用有界测试及 $\chi_R$。下文常数只依赖这些固定选择和 $\eta$。

## 单次扰动的有限尺度界

固定 $\rho>0$ 小于 $D_3$ 边长的十六分之一。给任意整数 $1\le\ell\le\rho R$，在第三个盒内定义只含长为 $[\ell,\rho R]$ 的对的作用
$$
 T_{R,\ell}=\frac{1}{\chi_R}
 \sum_{\substack{x,y\in B_R\\\ell\le|x-y|_\infty\le\rho R}}
 \frac{\sigma_x\sigma_y}{(1+|x-y|_\infty)^3},
 \qquad
 S_{R,\ell}=\left.\partial_t\log\langle A_1 A_2\rangle_t\right|_{0}
            =\frac{\operatorname{Cov}(A_1 A_2,T_{R,\ell})}{m_R}.
                                                                    \tag{4}
$$
$\langle\cdot\rangle_t$ 表示对原态乘 $e^{tT_{R,\ell}}$ 再归一，求和按有序对计数。$R$ 固定时它是有限支撑的有界扰动。对不同尺度 $R$，$\chi_R$ 与各测试均取自未扰动原态。引入
$$
 W_R(x,y)=-\kappa_4(A_1,A_2,\sigma_x,\sigma_y),\qquad
 d_{1233}(R)=V_R^{-2}\sum_{x,y\in B_R}W_R(x,y).
$$
则存在 $c,C>0$，在 (1) 的每个充分大 $R$ 上，
$$
           d_{1233}(R)+(\ell/R)^3\ \ge\ c\exp[-C S_{R,\ell}].       \tag{5}
$$

确实，Lebowitz 不等式给 $W_R(x,y)\ge0$，而第二 Griffiths 不等式给
$$
 0\le\operatorname{Cov}(A_1 A_2,\sigma_x\sigma_y)
     =g_1(x)g_2(y)+g_1(y)g_2(x)-W_R(x,y).
                                                                    \tag{6}
$$
故在 (4) 中可以丢弃任何距离壳的整项。对 $\ell\le s\le \rho R/4$，只留 $s\le|x-y|_\infty\le\rho R$。对于前两项，再把 $x$ 限于第三盒的内半盒；每枚整二幂壳有 $\gtrsim R^3u^3$ 个有序对，其中 $u$ 是壳的内半径。按 (3) 及壳权 $\asymp u^{-3}$，每壳付给 $S$ 至少一个固定正数。对于扣除的 $W_R$，在全部保留对上一次用权上界 $s^{-3}$ 和总质量 $V_R^2d_{1233}$。于是
$$
 S_{R,\ell}\ \ge\ c_0\log(R/s)-C_0-C_1d_{1233}(R)(R/s)^3.          \tag{7}
$$
取 $s=\max\{\ell,\lceil R d_{1233}^{1/3}\rceil,1\}$。若它超过 $\rho R/4$，则 (5) 左端已有固定下界，且 $S\ge0$。其余情形中 (7) 给出 $\log[1/(d_{1233}+(\ell/R)^3)]\le C(1+S)$，整点取整所加的 $1/R$ 由 $\ell/R$ 支付。这证明 (5)。

## 从热响应到四个分离的磁化探针

只需在 (1) 的无界子列上有一种 $\ell(R)=o(R)$ 使 $S_{R,\ell(R)}$ 有统一上界。例如，允许 $\ell(R)=\lfloor R/\log\log R\rfloor$。固定上界后，由 (5) 得 $d_{1233}(R)\ge c'>0$ 于该列尾部，这一步允许丢弃所有较短磁偶极的热响应。

由 (3)、(6) 有 $W_R(x,y)\le C\chi_R^2$。当 $|x-y|_\infty\le\delta R$ 时，全部有序对在 $d_{1233}$ 单位下至多贡献 $C(\delta+R^{-1})^3$。固定足够小的 $\delta>0$，正缺口至少一半来自 $|x-y|_\infty>\delta R$。把 $D_3$ 分成有限个直径小于 $\delta/8$ 的格子，选一对共同子列上贡献有正下界的格子；它们的闭包有正距离。各用非负紧光滑磁源从上盖住格子，支撑仍两两分离且避开前两探针。$W_R\ge0$ 使四枚固定光滑测试的负联合累积量至少为 $c''V_R^2$。任一固定方差归一参考源的未归一方差与 $V_R$ 可比。原场的紧性及混合矩收敛遂在同一子列的进一步聚点上给出非高斯磁化场。[原场及矩紧性](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

由 Wick 四阶上盖及 (3)，还有
$$
 S_{R,\ell}\le\frac{\sqrt{\operatorname{Var}(A_1A_2)}}{m_R}
                         \sqrt{\operatorname{Var}(T_{R,\ell})}
                  \le C\sqrt{\operatorname{Var}(T_{R,\ell})}.
$$
因而只对第三个区域中的偶观测证明统一方差上界也是充分条件。直接限制 (4) 中与远磁腿的协方差所需信息更少。

## 机制与尚缺估计

对单个距离壳，在 Wick 扣除很小时，两条原二点磁腿在 (4) 的归一化下贡献常数。权重 $|x-y|^{-3}$ 使每个距离倍径对总和具有同一量级。式 (7) 把四点的总预算只付一次。若无非高斯子列，(5) 将迫使这些壳上的正热响应持续积累。早期的固定倍率融合设想会用随 $r/R$ 的正幂衰减来抑制热响应；本条件只要求沿一列尺度，保留的壳响应之和有界。当 $\ell/R$ 很慢地趋零时，所需控制的尺度数也可以十分缓慢地增长。[固定外端的融合条件](../../critical-3d-ising-non-gaussian-tangent/work/critical-ope-cutoff.md)

二维或四维作相同的壳计数时权重改为 $|x-y|^{-d}$。在能够选择宏观磁腿有正幅度的高斯化记录上，(7) 同样会强迫累计响应发散；计数本身不提供三维独有的抑制。尚缺的原模型输入，是最近邻三维中 (4) 在一列增长尺度上的独立上界，或相应的第三盒涨落估计。仅有单壳的 Wick 上盖会给 $O(\log(R/\ell))$，仍容许高斯化。

## 严格增长记录上的第三盒方差

当 $p_*<3/2$ 时，固定 $3/2<a<3-p_*$。可以选择 (1) 的同一批尺度，使得
$$
          \frac{\chi_s}{\chi_R}\le C_a(s/R)^a
             \qquad(1\le s\le R).                                  \tag{8}
$$
确实，$\limsup_n n^{-1}\log_2\chi_{2^n}\ge3-p_*$，故有任意晚的严格历史最高点 $S=2^n$，使 $\chi_S/S^a$ 大于所有先前二幂读数。取 $R=S/2$。最高点性质给 $\chi_{2R}/\chi_R\ge2^a>2^{3/2}$，并把每个 $s\le R$ 向上取到二幂后给 $\chi_s\le C(s/S)^a\chi_S$。固定倍率的 $\chi_S\le C\chi_R$ 给出 (8)。同样，任意固定 $D\ge1$ 均有 $\chi_{Ds}\le C_{a,D}(s/R)^a\chi_R$ 于 $1\le s\le R$；先用固定倍率比较再用 (8)。这里仅为一个无界记录列上的内侧包络，未假定全尺度正则变化。

在 $\operatorname{Var}(T_{R,\ell})$ 的展开中，取长度壳 $s\le r$ 的两对 $(x,y),(z,w)$，长对的尺度为 $r$、短对的尺度为 $s$，各壳采用二幂半径及其两倍之间的格距。端点截断可只留该壳的一部分。给定固定 $D>0$，若至少一个跨对距离不超过 $Ds$，则这一壳对在方差中的总贡献至多
$$
            C_D\frac{R^3\chi_s\chi_r}{r^3\chi_R^2}
            \le C_{a,D}(s/r)^a(r/R)^{2a-3}.                        \tag{9}
$$
证明使用原态的 $0\le\operatorname{Cov}(\sigma_x\sigma_y,\sigma_z\sigma_w)\le G(x-z)G(y-w)+G(x-w)G(y-z)$。交换端点标记后可令 $|x-z|_\infty\le Ds$。在第一项中对 $z$ 的磁腿求和付 $\chi_{Ds}$；$w$ 在距 $z$ 至多 $2s$ 的球内，有 $O(s^3)$ 种选择。固定 $w$ 后，$y$ 到 $w$ 的距离至多 $(D+4)r$，求和再付 $\chi_{(D+4)r}$。根 $x$ 有 $O(R^3)$ 个，两壳权的乘积至多 $C/(r^3s^3\chi_R^2)$。第二项交换 $z,w$ 后用 $D+2$ 作近距常数即可。固定倍率比较及 (8) 给 (9)。由于 $a>3/2$，对 $s\le r\le\rho R$ 的所有二幂半径求和为常数，统一于 $R,\ell$。

因此，对这一分支，方差充分条件只剩短磁偶极与长偶极的两枚端点均至少相隔一倍短偶极长度的项。还可给出一个具体的充分衰减估计。记 $t$ 为最小跨对距离所在的二幂壳，$t\ge 4s$。若上述 Lebowitz 上盖在这些记录、这些分离对上还可乘 $\omega(s/t)$，其中 $\omega\ge0$ 在倍径变化下有统一常数比较，且
$$
                     \sum_{j\ge0}(1+j)\omega(2^{-j})<\infty,       \tag{10}
$$
则剩余方差也一致有界。为验算，若 $s\le t\le 4r$，对最近的跨腿求和付 $\chi_{C t}$，同 (9) 得每个 $(s,t,r)$ 的基准费用 $C(t/r)^a(r/R)^{2a-3}$。先对 $s$ 求和用 (10)，再对 $t,r$ 用几何和。若 $t>4r$，两条跨腿均与 $t$ 等距到常数倍，MMS 给各自 $C\chi_t/t^3$ 上盖。对 $x,y,z,w$ 计数得基准费用 $C R^3\chi_t^2/(t^3\chi_R^2)\le C(t/R)^{2a-3}$。固定 $t,s$ 时可选的 $r$ 有 $O(1+\log(t/s))$ 种，正由 (10) 支付。$D_3$ 的直径选择使 $t\le R$。这项估计只要求对较短一枚偶极给出抑制。它强于直接上盖远磁响应 (4)，目前为待证条件。边际 $a=3/2$ 时，(9) 的外层求和可随尺度数增长；(5) 在该端点仍然有效。
