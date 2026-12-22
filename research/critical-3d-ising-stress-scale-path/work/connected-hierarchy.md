# 同一对分离磁窗上的全偶阶连通 Ward 响应

固定原临界自由 Ising 态任一条**非 Gaussian 的实际磁切线** $\mu$，沿它使用原稿的归一化和普通三维磁窗。任取两个闭包不交的开球 $U,V$ 及固定单位向量 $e$。存在同一对非负光滑窗 $f,g$，分别紧支在 $U,V$，使每一项
$$
             \kappa_{2m,\mu}(\partial_e f,g,\ldots,g)\ne0,
                     \qquad m=1,2,3,\ldots .                              \tag{1}
$$
这里普通窗 $g$ 可以任意重复。取一个紧支光滑位移 $v$ 在 $f$ 支撑附近恒等于 $e$，在 $g$ 支撑附近为零。固定这一次位移及两窗，真正平移 Ward 要求应变与**每个**偶磁阶的连通响应均有非零读数。非 Gaussian 是本命题的条件；本单元另有 Gaussian 切线下的[既有构造](recurrent-tangent.md)。

## 正窗的定量全阶下界

在有限自由盒内令 $S=\sum_i w_i\sigma_i$（$w_i\ge0$），以 $\kappa_j$ 表示 $S$ 的标量累积量。在正权直线上，多元 Lee–Yang 定理使偶整函数 $\mathbb E e^{zS}$ 的零点都在虚轴；零权由 Hurwitz 极限涵盖。[Newman–Wu](https://arxiv.org/html/1708.08820v3) 与[原稿的有限盒证明][ly]给出所用的加权版本。$S$ 有界，所以函数为指数型；Hadamard 分解配对相反零点，偶性和原点归一化消去指数线性因子，得到
$$
 \mathbb E e^{zS}=\prod_{j}(1+t_j z^2),\qquad
 t_j>0,\quad \sum_j t_j<\infty,\qquad
 c_m:=\frac{(-1)^{m-1}m\kappa_{2m}}{(2m)!}=\sum_j t_j^m.               \tag{2}
$$
$t_j$ 是正虚轴零点高度平方的倒数，按重数计。若方差 $V>0$，以 $t_j/c_1$ 作权，在 $t^{m-1}$ 上用 Jensen，得
$$
 c_m\ge c_1(c_2/c_1)^{m-1},\qquad
 (-1)^{m-1}\kappa_{2m}\ \ge\ \frac{(2m)!}{m}\frac V2
           \left(\frac{-\kappa_4}{6V}\right)^{m-1},\qquad m\ge2.        \tag{3}
$$
方差为零时所有累积量均零。将 (3) 写成无分母的 $c_m c_1^{m-2}\ge c_2^{m-1}$，先取自由盒极限，再沿原磁子列取极限。每次只需一项固定阶磁矩收敛，切线可有 Gaussian 协方差接触。对 $h\ge0$ 普通窗、$S=\Phi(h)$，(3) 同样成立。由[四阶检验及其修正证明][ly]，在非 Gaussian 切线上 $-\kappa_4$ 为非零正测度；其在碰撞面无质量，在互异构形上有实解析密度。[原稿的接触定理][contact]和[已有正窗检验](recurrent-tangent.md)遂给出每个非零 $h\ge0$ 都有 $-\kappa_4(h,h,h,h)>0$。于是 (3) 在每个此类窗、每个偶阶均给定量非零下界。只在全同正窗上作这个符号及量值断言。

## 从正窗移至两座分离球

记 $n=2m\ge4$。由[接触消去定理][contact]，连接累积量 $K_n$ 是局部绝对连续的有符号测度，碰撞面均无质量；在 $\operatorname{Conf}_n(\mathbb R^3)$ 上其密度 $k_n$ 是[实解析函数][analytic]，由普通磁矩密度和下阶乘积给出。(3) 说明 $k_n$ 不恒零。由平移聚类，一根测试窗平移到无穷远时，连接累积量趋零。此处只用原稿的[磁矩聚类](../input/foundation.md)，逐分拆展开累积量，极限等价于第一根与其余各根独立，再用混合累积量消去。

任给 $e$，$\partial_{1,e}k_n$ 不可能在全部互异构形上为零。否则由同时旋转不变性，第一根的三个方向导数都恒零。固定其余互异根后，第一根在删去这有限个点的连通空间上取同一值。于是将一个积分为一的第一窗平移至任意远处，和其余相互分离的短窗配对所得结果恒同；碰撞面无质量确保这也是完整累积量。由聚类，此常值为零。任意定位其余短窗便得 $k_n=0$，矛盾。因此 $\partial_{1,e}k_n$ 为连通互异构形上的非零解析函数；它在每个非空开构形集上都有非零点。

在 $U,V$ 内各固定一座更小的闭球 $K_U,K_V$，取第一点在 $K_U^\circ$、其余点互异且都在 $K_V^\circ$ 的上述非零构形。围绕这些点选彼此分离的非负小窗 $h_1,\ldots,h_n$，让导数在其乘积支撑上严格同号；分部积分即给
$$
                    K_n(\partial_e h_1,h_2,\ldots,h_n)\ne0.              \tag{4}
$$
令 $g=\sum_{j=2}^n t_j h_j$，$t_j>0$。多项式
$B_m(h_1,g)=K_n(\partial_e h_1,g,\ldots,g)$ 的 $\prod_{j=2}^n t_j$ 系数是 $(n-1)!$ 倍 (4)，故某个正系数组合给 $B_m(h_1,g)\ne0$。这一步的重复窗允许内部碰撞，使用的是完整累积量。

二阶也可加入同一列条件：非 Gaussian 磁切线有非零传播，否则由纯白协方差判据为 Gaussian；两点径向传播核在正距的导数严格为负。任意一对开球中能取两点使连线在 $e$ 上的投影非零，两个小正窗即可得到 (4) 的二阶版本。

最后在固定支撑的 Fréchet 空间 $C^\infty_{K_U}\times C^\infty_{K_V}$ 中，用闭条件 $f\ge b_U,g\ge b_V$ 取一完备空间，$b_U,b_V$ 分别为在对应闭球内点严格正的光滑紧支底窗。每个 $B_m\ne0$ 的集合相对开，因其是连续多项式。它也稠密：从任意一对窗出发，加上 $\varepsilon(h_1,g_m)$，其中 $g_m$ 是刚才给出的非负组合。所得关于 $\varepsilon$ 的多项式最高项系数为 $B_m(h_1,g_m)\ne0$，任意小的正 $\varepsilon$ 均可避开有限个零点。Baire 定理给出同时满足所有 (1) 的一对窗；事实上这在上述空间中为稠密 $G_\delta$ 条件。

## 同一固定应变的约束

对磁源 $J=tf+sg$，正规化插入的连通系数可逐阶理解为形式幂级数。磁源一侧的平移作用对 $\log\mathbb E_\mu\exp\Phi(J)$ 求导。取主动位移 $f(x)\mapsto f(x-u e)$，则 $t s^{2m-1}$ 的系数为
$$
                 -\frac{1}{(2m-1)!}
                    K_{2m}(\partial_e f,g,\ldots,g).                    \tag{5}
$$
任选前述固定 $v$，其应变支撑与两磁窗均有正距离，故 (5) 对所有 $m\ge1$ 皆须由应变区的应力读出。普通混合矩 Ward 若已对各阶成立，对正规化生成函数求系数等价地给出此连通 Ward。于是任何把固定应变的**连通磁响应**截在有限外磁阶的构造都无法通过此检验。有限次局部自旋多项式仍可通过非 Gaussian 磁矩产生无穷阶连通读数，(5) 对它所施加的是实际读数约束。各阶的原格收敛均沿给定同一条实际磁子列，(1) 未要求随阶统一的原格误差界。

[ly]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md
[contact]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md
[analytic]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md
