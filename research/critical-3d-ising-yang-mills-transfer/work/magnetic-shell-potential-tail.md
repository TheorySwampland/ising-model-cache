# 真实有限端磁根的多壳势低尾

在三维最近邻、单位耦合、精确临界零场的无限自由态，设全部充分大半径都有 $q(r)=G(0,re_1)\asymp r^{-3/2}[\log(2+r)]^\alpha$，$\alpha\ge0$ 固定。写 $u_R=\sum_{Q_R}G(0,z)$、$h_R=u_R/R^3$、$J=J_R=u_Rh_R$、$B=B_R=\sum_{Q_R}G(0,z)^2$，于是 $J\asymp(\log R)^{2\alpha}$、$B\asymp J\log R$。用原零横动量谱的格 Markov 参照 Green 核 $C_*$ 计算势与容量。固定任意 $0<a<a'<1$。两端是 $0,y$，$K$ 是一份 $0y$ 源与独立真空的完整根，或是两份独立 $0y$ 真源的共有分量。令 $m=\log(2+R)$、$n=\lceil\sqrt{m\log(2+m)}\rceil$。对每个固定 $L<\infty$，在 $Re^{-Ln}\le |y|_\infty\le Re^{Ln}$ 内逐点一致有
$$
 \mathbb P\!\left\{\sum_{z\in K:\,R^a\le |z|\le R^{a'}}C_*(0,z)
                         <c_0 B\right\}\le C e^{-c n}.                \tag{1}
$$
常数允许依赖包络与固定幂区间。(1) 用的仍是两点和真实电流；同一枚远端和同一枚根贯穿所有壳。此前同一壳区的二访比较给 $C/\log R$ 的低尾。[同一根的两次实际访问及核的位移估计 (2)–(3)](magnetic-shell-equilibrium-charge.md#一条普通源的两次实际访问)

## 外块已经开钟时的内块方差

在 $\log_2 R^a+2$ 至 $\log_2 R^{a'}-2$ 的整数中交替选 $n$ 个连续指数及 $n$ 个空位，得 $k\asymp m/n$ 个实块 $I_i$，按尺度递增编号，端部余数舍去。固定非零、非负、光滑的 $\phi$，支撑在 $1<|x|<2$。定义
$$
 W_i(z)=\sum_{j\in I_i}q(2^j)\phi(z/2^j),\qquad
 X_i=\sum_{z\in K} W_i(z),\qquad \mu_i=\sum_z W_i(z)G(0,z).
$$
在此整段 $\sum_iW_i(z)\le C C_*(0,z)$，$\mu_i\asymp nJ$，常数对全部块相同。写 $g_z=G(0,z)$。实际两访的纯核上盖在第 $i$ 块满足
$$
 S_i=\sum_{z,w}W_i(z)W_i(w)G(z,w)(g_z+g_w)
                 \le \mu_i^2+C nJ^2 .                                  \tag{2}
$$
对相距固定倍数内的两壳，先对 $w$ 求短腿行和，得 $O(J^2)$。对 $|z|\asymp s\ll t\asymp |w|$，除去 $g_zg_w$ 后的顺次比 $G(z,w)/g_w$ 至多 $1+C(s/t+R^{-c_1})$，反次比 $G(z,w)/g_z\le C(s/t)^{3/2}$。两点的全方向相对位移上盖来自正径向磁谱比较，见上引 (2)–(3)。各指数差的余项可和，$n^2R^{-c_1}=o(1)$，给 (2)。

先用平滑的真实远端窗 $f$。设其支撑及一小段平移都在 $|y|\asymp t$，$Re^{-Ln}/C\le t\le CRe^{Ln}$，且 $f\ge0$、$\sum_y f(y)\asymp1$、$\|f\|_\infty\le Ct^{-3}$、$\|\nabla f\|_\infty\le Ct^{-4}$。这些条件对随后用到的所有平移平台一致。写 $g_f=\sum_y f(y)g_y\asymp q(t)$，以 $f(y)g_y/g_f$ 选一次真实端 $y$，再抽真根 $0y+\varnothing$，期望记作 $E_f$。

令 $v=C_1\log n/(nJ)$，$C_1$ 稍后固定。置 $V=v\sum_{j>i}W_j$，$F=\exp[-\sum_{z\in K}V(z)]$。在一份普通双真空中按各站剂量 $V(z)$ 独立开 Poisson 钟，揭掉全部碰钟分量，留下 $D$。将 $G_D$ 在已删站处延拓为零，写
$$
 e=E_f F=\frac{E G_D(0,f)}{g_f},\qquad
 L(w)=\frac{E G_D(w,f)}{g_f}.
$$
这里对删域的期望包括该真空和钟。对本块支撑内 $w$，有
$$
                   |L(w)-e|\le C e^{-c_2 n}.                          \tag{3}
$$
确实，利用一份源的插入，把起点、终点及其完整根同时平移 $-w$。所得是原起点的源律，端窗变为 $f(y+w)$，外钟变为 $V(z+w)$。前者按原规范的绝对误差至多 $C|w|/t$。后者用 $|e^{-x}-e^{-x'}|\le |x-x'|$ 和真根一访。时钟各壳上，$G(z,y)/g_y\le C$，一张宽 $s$ 的光滑环的均值误差至多 $C vJ |w|/s$，支撑只扩大 $|w|$。沿外壳求和不超过 $CvJ 2^{-n}$；$|w|/t\le R^{-c_3}$。这个比较对没有外钟的末块也成立。[原钟与一、两份同端源的确切删域式 (1)](short-root-mass-transport.md#退去两枚宏观端标)

内块短腿满足
$$
          0\le 1-\frac{E G_D(0,z)}{g_z}\le C e^{-c_2 n}
                    \qquad (W_i(z)>0).                                \tag{4}
$$
已有外钟的首个半径 $s_{\rm out}$ 至少为本块外径的 $c2^n$ 倍。该损只可能来自一枚真正的 $0z+\varnothing$ 完整根达到 $Q_{c s_{\rm out}}$ 的面。每个格面的未归一逃逸权至多 $2G(0,\theta z)$，$\theta$ 为相应反射；故六面之和除以 $g_z$ 至多 $C(|z|/s_{\rm out})^{3/2}$。涉及的壳全在同一固定幂区间，两个对数振幅之比有界。末块短腿零损。[有限端源不触面的下盖 (2)–(3)](../../critical-3d-ising-lorentzian/work/folded-brownian-barrier.md#真不触面的完整记录)

在同一次外钟清除中，把余下的普通两色改成一份有源及一份真空，避钟根的完整律即是余图源律乘 $G_D(0,y)/g_y$ 后取平均。因此一访给
$$
 E_f(F X_i)=g_f^{-1}\sum_z W_i(z)E\{G_D(0,z)G_D(z,f)\}.
$$
在这一下盖中用 (4) 恢复短腿时，长腿逐图至多 $G(z,f)\le Cg_f$；由 (3)，得到 $E_f(F X_i)\ge (e-Ce^{-c_2 n})\mu_i$。二访的两个次序各带系数一，在同一 $D$ 中先恢复两条短腿到全格，分别留下 $L(w)$ 和 $L(z)$。由 (2)–(3) 有 $E_f(F X_i^2)\le(e+Ce^{-c_2n})S_i$。中心化后
$$
 E_f[F(X_i-\mu_i)^2]\le C nJ^2 E_f F+
                                    C\mu_i^2 e^{-c_2 n}.               \tag{5}
$$
外钟的平均避开率在两条主项中完全相同；误差以未施钟的原磁腿为单位。(5) 保留了外块低势和内块测试可能来自同一磁历史的相关性。

据 (5)，在 $X_i<\mu_i/2$ 上所余避钟权至多 $C(E_fF)/n+Ce^{-c_2n}$。选 $C_1$ 足够大使每块 $e^{-v\mu_i/2}\le1/n$。逐块剥去最内的一块，得
$$
 E_f e^{-v\sum_{i=1}^kX_i}
       \le (C/n)^k+C'e^{-c_2n}\le C e^{-c_4n},                       \tag{6}
$$
因 $k\log n\asymp n$。同时 $vB=O(n)$，故可在累加的势上取固定正份额的阈值。

## 恢复每个预先指定的远端

对任一上述远端 $y$，取 $t=\lfloor|y|_\infty/10\rfloor$。确定的移动自由域出口核 $p_t$ 支撑于 $Q_{t/2+1}$，在此包络下逐点至多 $C(1+J_t)[g_z/u_t+t^{-3}]$。在任一真实删域，只要外端不在这枚盒内，Simon–Lieb 可逐图以此原核从端站出界。先从 $y$ 出一次，再从所得站出一次，$0$ 始终在两次出口盒外，因此
$$
 G_D(0,y)\le\sum_z(p_t*p_t)(z)G_D(0,y+z),\qquad
 \|p_t*p_t\|_\infty\le\|p_t\|_2^2
    \le C t^{-3}[\log(2+t)]^{4\alpha+1}.                             \tag{7}
$$
末步用 $B_{Ct}/u_t^2\lesssim t^{-3}\log t$。取平滑平台 $f$ 在 $y+Q_{t+2}$ 上至少 $t^{-3}$，支撑在 $y+Q_{2t}$，则 $g_f\asymp g_y$。将 (7) 用于所有选定壳一起开钟的 $D$，对真空、钟取期望。多对数费由 (6) 吸收，给 $E^{0y,0}\exp(-v\sum X_i)\le C e^{-c_5n}$。对相同预定的 $0,y$，两真源的 Laplace 量为 $E(G_D(0,y)/g_y)^2$，由逐图 $0\le G_D(0,y)/g_y\le1$ 被同一单源 Laplace 量上盖。最后用 $\sum X_i\le C\sum_{K\cap\{R^a\le |z|\le R^{a'}\}} C_*(0,z)$、$vB\le C'n$，在两律中取固定小 $c_0$ 作指数 Markov，即得 (1)。每次用端窗只为了上盖预定端点的删后磁腿。[实际删域的确定出口核 (7)](graded-separator-absorption.md#把内源铺在互相分离的自由小盒)

## 在普通根上回收平衡荷和原四点

设 $C$ 为普通双无源原点根，$M=|C|$、$U_C(0)=\sum_{z\in C} C_*(0,z)$。固定 $0<w<b<\infty$、$E_R=\{w u_R\le M\le b u_R\}$，则
$$
 P_{00}\{E_R,\ U_C(0)<c_0B\}\le C_w h_R e^{-c_6 n},\qquad
 E_{00}[\mathbf1_{E_R}\operatorname{cap}_*(C)]\le C_{w,b}J/B.        \tag{8}
$$
在整簇中匀选一个伙伴 $y$，取 $\epsilon=e^{-n}$。$|y|_\infty<\epsilon R$ 的未条件费用至多 $C_w h_R\epsilon^{3/4}$，由三访二矩及 $P(E_R)\le C_w h_R$。$|y|_\infty>R/\epsilon$ 的费用至多 $C h_R\epsilon^{3/2}$，由原真空六面逃逸。中间的 $O(n)$ 张壳，每壳 $\sum_y g_y^2\lesssim J$；保留同簇 $y$，换成两份同端源，到 (1) 收低势费后再除以 $wu_R$。此处所有端半径的 $\log |y|$ 与 $m$ 之比趋于一。平衡荷 $e_C$ 有 $E[\mathbf1_{E_R}e_C(0)U_C(0)]=P(E_R)$，低势例外另用 $e_C(0)\le1/C_*(0,0)$。再用 $E[\mathbf1_{E_R}\operatorname{cap}_*(C)]=E[\mathbf1_{E_R} M e_C(0)]$，即得 (8)。若 $P(E_R)\ge c_1 h_R$，则 $h_R E[\operatorname{cap}_*(C)\mid E_R]\lesssim J/B\asymp m^{-1}$。这里收的是允许最优荷选择全部外露站的整根容量。[普通簇的平衡荷重标 (5)–(6)](magnetic-shell-equilibrium-charge.md#在普通未标根上控制低势站)

对原立方磁窗按真实删簇方差损失选根，记为 $\nu_R$。任给固定 $A>1$，取 $w=m^{-A}$、$b=m^A$。在全带 $E_R$ 上带 $M$ 作上述输运，高势项至多 $E[M\mathbf1_{E_R}]/(c_0B)\le C_A J\log(2+m)/B$。低势项直接展开 $M$：近、远伙伴各至多 $C_A J w^{-1/2}\epsilon^{3/4}$、$C_A b J\epsilon^{3/2}$，中间合计 $C nJ e^{-c n}$。$M>bu_R$ 的普通率至多 $C_A h_R/b$。原确定删域方差上界及各阶真实占站矩因而给，对每个固定 $p\ge2$，
$$
 \begin{split}
 \nu_R(M\ge m^{-A}u_R)&\le C_A\left[\frac{J\log(2+m)}{B}+m^{-A}\right],\\
 d_R^\square&\le C_{A,p}
       \left[m^{-A}+\left(\frac{J\log(2+m)}{B}+m^{-A}\right)^{1-1/p}\right].
 \end{split}                                                          \tag{9}
$$
第二式是原损失律上分小、大体量后作 Hölder；此处可任意增大固定矩阶。原反泡下盖同时给 $d_R^\square\gtrsim J/B$，故对每一枚固定 $\alpha\ge0$ 的全尾包络都有 $d_R^\square=(\log R)^{-1+o(1)}$，于是所有方差归一的场子列高斯。与原向后纪录的 $d_R^\square\gtrsim J_R^{-8/3}[\log(e+J_R)]^{-65/3}$ 合用，三维原格排除 $0<\alpha<3/16$ 的这类双侧包络；$\alpha=0$ 已由原临界纪录排除。端值 $3/16$ 的两条对数指数相同。对更大的固定 $\alpha$，这里得到的是该两点包络若成立所强迫的高斯性。全部推论只在所述全尾条件下使用；逐单列的振幅纪录尚未提供中间各幂段的磁腿。[损失律、原磁窗及各阶真实占站矩 (8)–(11)](boundary-magnetic-transport.md#真实磁损选根的对数量级) · [三组反射下盖 (1)](reflected-source-escape-rate.md) · [原临界反泡下盖](bubble-four-point-bound.md)
