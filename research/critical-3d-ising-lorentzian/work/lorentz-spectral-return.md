# 四枚固定且依时序分离的实时间脉冲

令 $a_*=(\sqrt{13}-3)/2$。任给 $b>a_*$，在精确 $\beta_c$ 的三维最近邻无限自由态中，存在四枚**各自固定**的实光滑紧支撑脉冲 $A_{j,R}=\int h_j(t)X_{j,R}(t)\,dt$ 和无界 SQ 子列，使

$$
 \limsup_{R\to\infty} R^b
 \left|\omega(A_{4,R}A_{3,R}A_{2,R}A_{1,R})
       -\operatorname{Wick}_R(A_{4,R}A_{3,R}A_{2,R}A_{1,R})\right|=\infty .
 \tag{1}
$$

四个横向支撑两两分离，四个时间区间严格按 $1,2,3,4$ 排列，相邻时间间隔可取大于所有横向点对距离。各 $X_{j,R}$ 都用原方差归一化 $b_R R$。Wick 值由同一个尺度、同一个原转移真空的三个有序二点乘积构成。若在一条无界 SQ 子列上 $R^{3/2}h_R$ 有界，任给 $b>2$，还可在 (1) 中把 $R^b$ 换为 $[\log(2+R)]^b$。此前[固定时间区间的均方界](separated-retarded-bound.md)把同层的两枚自旋一起平移，取整段复读数的均方。式 (1) 允许独立施加四枚线性脉冲，只读一个固定的四线性泛函。读数的实部或虚部有一项在进一步子列达到该阶。这里的几何条件使用宏观坐标。

## 四个严格间隔的欧氏时间层

沿用[四枚分离圆盘及切片源预算](separated-retarded-bound.md)，也可把四盘分别放在整数层 $0,\lambda R,2\lambda R,3\lambda R$，其中 $\lambda\ge1$ 先固定为整数。记相应负四阶累积量为 $d_R$。在全部大 SQ 半径上有 $d_R\ge c_\lambda R^{-1/3}[\log(2+R)]^{-2}$。任给 $a>a_*$，在进一步无界子列上有 $d_R\ge c_{a,\lambda}R^{-a}$。在 $R^{3/2}h_R$ 有界时还可保留 $c_\lambda[\log(2+R)]^{-2}[1+\log\log(3+R)]^{-2}$。

任何一对不同源端点的距离均为 $\asymp_\lambda R$。在有固定面余量的自由盒，逐点二点均 $\asymp_\lambda h_R$，每条切片磁腿 $\asymp_\lambda R^4h_R$。对访问内区，每枚蓝切片源的势从下由 $c_\lambda R^2h_R$ 支付，全图上由二维壳对 $3/2$ 次 SQ 包络求和，上界 $C_\lambda R^2h_R$。红端点固定时，六个像点的逃逸费用至多 $C h_R/M_0$，可先选大 $M_0$。奇边数的 Laplace 下尾比较只用端点分母 $\gtrsim_\lambda h_R$ 和端点间距 $\asymp_\lambda R$。局部占据高阶矩以两枚红切片源之和上盖，系数仍为 $C_\lambda h_R$。以上正是两张切片证明使用的全部源预算，故相同的一访、二访及红分量核能量下界适用于此次指定的四个时层。两条物理电流在完整并图中的接通直接给原四点缺口，毋须端点交换对称。乘 $(b_RR)^4$ 和两条磁腿后只付固定常数。[内盒逐点二点下界](interior-point-correlation.md) · [切片端点下尾与局部矩](separated-retarded-bound.md) · [能量和及子列指数](tetrahedron-occupation.md)

## 紧时间滤波和低能误差

取一个实非负光滑函数的自相关 $\eta$，使 $\int\eta=1$，支撑在 $[-\delta,\delta]$，于是 $0\le\widehat\eta\le1$。选 $c>0$ 小，使 $|v|\le 4c$ 时 $\widehat\eta(v)\ge1/2$。对整数 $n\ge1$ 取

$$
 p_n(E)=1-[1-\widehat\eta(E/n)]^n,\qquad \widehat g_n=p_n .
 \tag{2}
$$

$g_n$ 实偶，支撑仍在 $[-\delta,\delta]$。这是因为每个卷积项至多把支撑在 $[-\delta/n,\delta/n]$ 的核相卷 $n$ 次。由 $0\le p_n(E)\le\min\{1,n\widehat\eta(E/n)\}$ 及 Fourier 反演，

$$
 \|g_n^{(j)}\|_\infty\le C_j n^{j+2},\qquad
 \|g_n\|_1\le C_\delta n^2.
 \tag{3}
$$

在固定比例低能区 $|E|\le 3cn$，$1-p_n$ 及其任意预先固定阶导数均 $O_j(n^{C_j}2^{-n})$，由幂的乘积求导即得。固定支撑及 (3) 还使 $p_n$ 的每个固定 Schwartz 半范数至多多项式增长。

以 $D=RH$，记 $X_{j,n}=\int g_n(t)e^{itD}X_{j,R}e^{-itD}dt$。用 $F_{R,n}(z)$ 表示下式的**原态值减去二点匹配高斯参考值**。

$$
 \langle\Omega,X_{4,n}e^{-\lambda zD}X_{3,n}
           e^{-\lambda zD}X_{2,n}e^{-\lambda zD}X_{1,n}\Omega\rangle ,
 \qquad \Re z\ge0 .
 \tag{4}
$$

高斯参考的真空项、两种跨组配对和原态的组内二点都由同一两点谱确定。对实时间边值，减法逐项正是 (1) 中的三个 Wick 配对。以未滤的 $X_{j,R}$ 写同式为 $F_R$，则 $F_R(1)=-d_R$。对固定 $R$，原切片自旋有界，半平面内解析、到边界连续，匹配高斯的计算只需至多四粒子扇区。固定 $R$ 先取横截面热力学极限，再用原无限自由态的转移算符及其匹配高斯参考计算。[原转移及热力学极限](one-step-bond.md) · [匹配高斯的 Fock 转移](energy-transfer-bridge.md)

在 $z=1$ 处将中央热核劈成两半。在每个双插入向量中，最终、中间能量 $x,y\ge0$ 上的滤后核及未滤核分别是

$$
 k_n(x,y)=e^{-\lambda x/2-\lambda y}p_n(x-y)p_n(y),\qquad
 k_0^{\mathrm{heat}}(x,y)=e^{-\lambda x/2-\lambda y}.
$$

将两个热因子都乘上在其自变量非负时为一、小于 $-1$ 时为零的固定光滑截断，得整平面的 Schwartz 延拓。当 $\max(x,y)\le cn$，两个滤波参数都在 $[-3cn,3cn]$，核差的固定阶导数至多为多项式乘 $2^{-n}$。当 $\max(x,y)>cn$，热因子及其固定阶导数以 $e^{-\lambda cn/2}$ 衰减，另取一半指数支付任意固定的 Schwartz 权，各 $p_n$ 的半范数由 (3) 支付。故 $k_n-k_0^{\mathrm{heat}}$ 的每个固定半范数至多 $C_j n^{C_j}e^{-c'n}$。式中能量变量的限制只用于估计光滑核，没有截去任何真实中间态。

对任一 Schwartz 核 $k$，[双插入的能量壳估计](smooth-pulse-transfer.md)给 $\|v_R(k)\|$ 以固定有限阶半范数之和为上界，在原态及其匹配高斯上都一致。该估计在二进壳上用有限阶分部积分控制 Chebyshev 系数，短于一格的壳用有限阶 Fourier $L^1$ 界，能量尾只需预留足够大的固定衰减幂。先对未滤向量、再对两个向量之差应用该界，将其 Gram 内积相减，得到

$$
 |F_{R,n}(1)-F_R(1)|\le C n^C e^{-c' n}.
 \tag{5}
$$

若有任何已付下界 $0<\delta_R\le d_R$，$\delta_R\to0$，取 $n=\lceil C'\log(2+1/\delta_R)\rceil$ 即可使误差至多为 $\delta_R/2$。$n$ 仅在证明中变化，最后四个测试函数都固定。

## 在同一无限自由态中固定四个波包

在实轴边值 $z=is$，将 (4) 写成两枚双插入向量的 Gram 读数，中间的实时间传播为幺正。每个向量的最终、中间能量核形如

$$
 k(x,y)=p_n(x-y)p_n(y)e^{\pm i\lambda s y}.
$$

再次使用双插入的有限半范数界。(3) 及对 $e^{\pm i\lambda s y}$ 求有限次导数给

$$
 |F_{R,n}(is)|\le C n^K(1+|s|)^K
 \tag{6}
$$

于固定有限 $K$。谱算符、切片形状及 $g_n$ 都在实结构中，故 $F_{R,n}(-is)=\overline{F_{R,n}(is)}$。给定 $0<u<v$，令 $J=[u,v]$ 和

$$
 m=\frac{2}{\pi}(\arctan v-\arctan u).
$$

在右半平面内 $z=1$ 处对 $F_{R,n}(z)/(1+z)^K$ 用调和测度的对数上界。固定 $R,n$ 时该解析函数有界，边界外部用 (6)，在 $J\cup(-J)$ 用其上确界。结合 (5) 得

$$
 \sup_{s\in J}|F_{R,n}(is)|\ge c \delta_R^{1/m} n^{-C_J}.
 \tag{7}
$$

实际到达的四个时间中心是 $0,\lambda s,2\lambda s,3\lambda s$。给定 $b>a_*$，先取 $a\in(a_*,b)$，再选 $J$ 使 $m>a/b$。随后取足够大的固定整数 $\lambda$，使 $\lambda u$ 大于四盘间的最大横向距离，并给 $\delta$ 留出余量。把 $J$ 分成有限个闭小区间，使各子区间全部允许时刻的四个时间窗都有严格的类时间隔。抽取无界子列，使 (7) 的最大值总落在同一个子区间。令 $K_1,\ldots,K_4$ 为该子区间对应的四个固定紧时间窗，容纳中心上的 $g_n$ 的平移。

记 $L_R(h_1,\ldots,h_4)$ 为 (1) 中的复数差。若对这些窗口内每组固定实光滑时间形状都满足 $\sup_R R^b|L_R(h_1,\ldots,h_4)|<\infty$，则由 Baire 定理，某个固定阶 $k$ 使

$$
 R^b |L_R(h_1,\ldots,h_4)|\le C\prod_{j=1}^4\|h_j\|_{C^k}.
 \tag{8}
$$

确实，在实 Fréchet 空间 $\prod_j C^\infty_{K_j}$ 上，给左边取所有 $R$ 的上确界后，每个有界次水平集闭。它们覆盖全空间，故有一个包含开集积。在四个变量上依次取差，得到零附近的联合有界性，再用齐次性。固定 $R$ 的连续性来自有界切片自旋及时间积分。将 (3) 的四个平移核代入 (8)，得到 $\sup |F_{R,n}(is)|\le C R^{-b} n^{4(k+2)}$，与 $\delta_R=c_{a,\lambda}R^{-a}$、$n=O(\log R)$ 和 (7) 矛盾。这证明了 (1)。同法在原全部 SQ 尺度的下界上出发，任给 $b>1/3$ 都能沿子列固定四个波包。

更一般地，在 (8) 用 $\delta_R^{-\gamma}$ 取代 $R^b$，则任给 $\gamma>1/m$ 都会与 (7) 矛盾，因为 $n=O(\log(2+1/\delta_R))$。在高度有界的 SQ 子列，给定对数幂 $b>2$，取 $m$ 靠近一，并选 $1/m<\gamma<b/2$。用上面的对数缺口作 $\delta_R$，得到 (1) 的对数版本。

## 单独延迟交换子的时间尺度

仅用奇谱、偶谱非负、二点 Wick 卷积和低能 $O(e^2)$ 质量，单独的延迟交换子可能把全部可见响应推迟到很晚。下述例子检验这些谱输入所允许的正时间尾，结论限于候选谱测度。

取非零 $\phi\ge0$ 光滑紧支撑在 $(1,2)$，令 $h(y)=(2/\pi)\int\phi(u)\sin(uy)du$。$h$ 实、奇、Schwartz，且 $|h(y)|\le C|y|$。取 $T\gg1$ 和

$$
 d\nu_T(E)=-T^{-1}h(TE)e^{-E^2}\,dE, \qquad E\ge0.
 \tag{9}
$$

可选一个明确的非负奇谱 $q(E)=e^{-E^2}\mathbf1_{E\ge0}$。两枚等谱奇腿的交叉谱取 $r q$，其中 $0<r<1$，其协方差矩阵为正。匹配高斯中心化双块的非负偶谱密度 $k=(1+r^2)(q*q)$ 满足 $k(E)\ge(1+r^2)E e^{-E^2}$。因为 $T^{-1}|h(TE)|\le CE$，$k(E)dE+\epsilon\,d\nu_T(E)$ 在某个与 $T$ 无关的 $\epsilon>0$ 上仍是非负的候选原偶谱。两方总质量有界、低能 $[0,e]$ 的质量至多 $Ce^2$，并有任意固定阶的指数谱矩。

设 $\mathcal R_T(s)=-\int\sin(sE)d\nu_T(E)$。去掉 (9) 的高斯因子时，正弦反演恰给 $T^{-2}\phi(s/T)$ 于 $s>0$。加回该因子相当于在全实轴把响应的奇延拓与正高斯密度 $e^{-s^2/4}/\sqrt{4\pi}$ 相卷。因此 $s>0$ 时 $\mathcal R_T(s)\ge0$，而在任意预先固定的正时间区间 $J$ 上，

$$
 \sup_{s\in J}\mathcal R_T(s)\le C_J T^{-2}e^{-c_J T^2}.
$$

在某个正比例于 $T$ 的时刻，响应却 $\asymp T^{-2}$。并且

$$
 -\int e^{-E}\,d\nu_T(E)
 =T^{-2}\int_0^\infty e^{-y/T-(y/T)^2} h(y)dy
 \sim \frac{2}{\pi T^2}\int_1^2\frac{\phi(u)}{u}du>0 .
$$

最后的常数可对正弦反演先加 Abel 阻尼后取极限。任意正欧氏时间的缺口也非负，由正时间响应与核 $2s/[\pi(s^2+t^2)]$ 的积分得到。若同时要求两磁腿的 Gram 行列式作下界，可再缩小一次固定 $\epsilon$。未乘 $\epsilon$ 的缺口至多 $C/(1+t)^2$，而 $k$ 的 Laplace 变换与行列式间恰有 $2r^2(\int e^{-tE}q(E)dE)^2\gtrsim_r(1+t)^{-2}$ 的余量。[原双块的行列式界](pair-threshold-temperature.md)

这说明从衰减的欧氏缺口 $d$ 保证单独正向响应时，已有 $T\asymp d^{-1/2}$ 的观测时长能被这组谱数据耗尽。式 (1) 读完整连通 Wightman 值，严格高斯的匹配参考在每个尺度精确给零。一个以幂次趋近高斯的原格子列仍可满足 (1)。要解决题面，还需给一枚固定真实读数与零之间的尺度一致间隔，或取得原 Ising 动力学才有的返回率估计。[正时间响应及尾界](separated-retarded-bound.md) · [固定平滑脉冲的高斯极限传递](smooth-pulse-transfer.md)
