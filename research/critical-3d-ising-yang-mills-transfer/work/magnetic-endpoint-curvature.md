# 两端多格换配所能迫出的真实分离

令 $q(s)=G(0,se_1)$、$D_s=q(s-1)q(s+1)/q(s)^2-1$。沿单一正质量旧切核，已有一列真实轴端 $s$ 满足 $s^2D_s\to\infty$。精确临界以及保住该旧核的一组真实无序温度均有此结论。以下将这笔小的单位端点响应放大到两根的普通概率，再把已有的固定四端下盖放在相同格站上。[旧核、温度及端距的选择 (1)–(7a)](incipient-mixing-magnetic-response.md)

## 均未取权的两根可以近乎总是分离

在同一实际轴线上取四枚不同格站 $0,k,s,s+k$，$1\le k<s$；坐标 $i$ 代表 $ie_1$。记 $W$ 为两份有源电流四端全连的未归一权，电流配分各除以本图的零源配分。交换源使 $W=-\kappa_4(0,k,s,s+k)/2$，不依赖如何配对。分别记嵌套配对 $(0,s+k),(k,s)$ 和平行配对 $(0,s),(k,s+k)$ 的实际接通率为 $p_{\rm 嵌},p_{\rm 平}$。则
$$
 \begin{aligned}
 p_{\rm 嵌}
 &=p_{\rm 平}\frac{q(s)^2}{q(s-k)q(s+k)}\\
 &\le \operatorname{sech}\!\bigl[k\,\operatorname{arcosh}(1+D_s)\bigr].
 \end{aligned}                                                          \tag{1}
$$
用正轴转移写 $q(j)=\int e^{-jE}\rho(dE)$。以 $e^{-sE}$ 倾斜后独立抽两枚能量 $E,E'$，则 $q(s-k)q(s+k)/q(s)^2=E\cosh(k(E-E'))$。在 $[1,\infty)$ 上 $z\mapsto\cosh(k\operatorname{arcosh}z)$ 凸。例如置 $z=\cosh t$，其导数是 $k\sinh(kt)/\sinh t$，对整数 $k$，后一比率是若干成对的 $\cosh(jt)$ 及一个可能的常数之和，因此递增。Jensen 及 $p_{\rm 平}\le1$ 即证。沿 $s^2D_s\to\infty$ 可取 $k=o(s)$ 且 $k\sqrt{D_s}\to\infty$，例如就近取整 $s/(s^2D_s)^{1/4}$。近临界时 $D_s$ 由相邻磁腿的 GKS 比一致上盖，故 (1) 已给指数小的接通率。把内侧的整份有源流作任意固定切向格移 $v\perp e_1$，MMS 使交叉配对的磁权至多 $q(s)^2$，嵌套两腿的磁权保持，所以上盖对所有这些移位一致。一侧读取裸根、另一侧另补一份同温真空时，命中率至多增加到两倍。[一侧增广与两源接通 (4)](physical-arm-encounter.md)

## 在相同的四个指定站结算下盖

考虑已有的稀疏质量两点对照。下面只在原齐次临界两点满足相应双侧包络的分支上作推论。设 $a_i=(i!)^\gamma$、$\alpha_i=i^p/\sqrt{a_i}$，$\gamma>0,\ p>\gamma/4$。在所用的空间距离上假设 $G(0,x)$ 与 $\sum_i\alpha_i e^{-|x|/a_i}/(1+|x|)$ 以固定常数双侧可比。也可用给出相同壳估计的格 Yukawa 混合。记 $a=a_n$、$\rho_n=\alpha_n/\alpha_{n+1}\asymp n^{\gamma/2}$、$s=\lfloor a\log\rho_n\rfloor$，取 $k=\lfloor\epsilon s\rfloor$、$0<\epsilon<1$ 固定。此时三条实际磁腿满足
$$
 q(s)\asymp q(s+k)\asymp\alpha_{n+1}/s,\qquad
 q(s-k)\asymp(\alpha_{n+1}/s)\rho_n^\epsilon.                         \tag{2}
$$
所用全泡 $B_{Ca}\asymp n^{2p+1}$，单峰 $J=\alpha_n^2 a=n^{2p}$。[稀疏质量、相邻带和原平方泡的规范 (5)](bubble-short-magnetic-root.md#曲率记录与白接触的量词)

对同一四枚格站、同一临界整数源，存在 $c_\epsilon>0$ 使
$$
 c_\epsilon q(s)^2/n\le W\le q(s)^2,\qquad
       c_\epsilon \rho_n^{-\epsilon}/n
                 \le p_{\rm 嵌}\le C_\epsilon\rho_n^{-\epsilon}.
                                                                         \tag{3}
$$
具体取横向半宽 $\sqrt{as}$ 的管 $T$，轴心为 $(s+k)/2$，纵向半长 $(s-k)/8$。每个管站到每枚端的纵距 $d_i$ 在 $[c_\epsilon s,(1-c_\epsilon)s]$，欧氏距为 $d_i+O_\epsilon(a)$。故每条端腿在管上与 $(\alpha_n/s)e^{-d_i/a}$ 可比。纵距之和恰为 $2s$，四腿乘积在全管可比于 $L_0=(\alpha_n/s)^4\rho_n^{-2}$，且 $|T|\asymp_\epsilon a s^2$。

取四定端换源下盖中的站权为 $\mathbf1_T$，使用平行与嵌套这两种配对。其一访分子至少 $c|T|L_0$。对任一配对，二访分母的每个被加数由 $C L_0 G(x,y)^2 e^{2|x_1-y_1|/a}$ 上盖。因同组两端一左一右，两种访问次序至多各引入 $e^{|x_1-y_1|/a}$。管内 $|x-y|\le(1-c_\epsilon)s$ 于所有大 $n$。在这段，$i>n$ 的和受第 $n$ 项上盖，第 $n$ 项的倾斜平方行和至多 $C\alpha_n^2s$。对 $i<n$，倾斜只把各衰减长度至多放到 $2a_i$，格平方行和的全部自配和交叉项至多 $C n^{2p+1}$。具体地第 $i$ 项的自配费是 $O(\alpha_i^2a_i)$，$i<j$ 的交叉为 $O(\alpha_i\alpha_j a_i)$，相邻权比 $O(i^{-\gamma/2})$ 且更远项可和。故总行费不超过 $C[n^{2p+1}+n^{2p}\log n]\le C'B_{Ca}$。代回固定四端原式得 $W\gtrsim |T|L_0/B_{Ca}\asymp q(s)^2/n$。上盖是平行配对的普通概率至多一，再除各配对自己的磁权即证 (3)。[原四个确定磁端的共站下盖 (14)](marked-arm-recoloring.md#首次碰到两个靶以前可换哪一条源)

因此 (1) 的小率与已有普通共站供给可以在同一端距、同一温度、相同四源上直接相遇，但两侧都含有 $\rho_n^{-\epsilon}$。在这个对照上两者还隔 $n$ 倍。若有一项从同一嵌套两根几何出发的下盖 $p_{\rm 嵌}\ge n^{-c+o(1)}$，且 $\gamma\epsilon/2>c$，则该稀疏历程被排除。现有宽窗裸根的投影或穿层下盖使用自己宽窗的端权，不能消掉 (3) 的两腿归一。

## 同一温段中必须重付的旧磁腿

对上述稀疏支还有一项无需先假设暖易感率匹配的物理检验。取 $r=C a\log n$，$C=C_\gamma$ 充分大，令真实无序温度 $\gamma_1<\gamma_2$ 使 $\xi_{\gamma_1}=r,\ \xi_{\gamma_2}=2r$。下文温度字母只在带下标时表示温度，$\gamma$ 仍为固定的质量间距指数。置 $U=\alpha_n a^2$，$W_n=r^2\alpha_{n+1}\asymp U n^{-\gamma/2}(\log n)^2$。$W_n$ 是这个真实长度倍程的临界壳磁量。若 $\gamma/4<p<\gamma/2$，在整段的每个温度 $\beta$ 上有
$$
 \chi_\beta\gtrsim U n^{\gamma-4p},\qquad
 P_{\beta,L}\lesssim_L n^{\,4p-3\gamma/2}(\log n)^2,\quad L\ge1 .     \tag{4}
$$
$P_{\beta,L}$ 是实际零横向动量谱中 $E\le L/\xi_\beta$ 占易感率的份额。取 $h$ 为 $\xi_\beta$ 的一个小固定倍数，使 $h$ 小于真实锐长度。$C$ 大到 $q_c(h)\le C'\alpha_{n+1}/h$。Duminil-Copin–Panis 点态下界与 $q_\beta\le q_c$ 给
$$
 \chi_\beta+h\sum_{j\le4h}(j+2)q_\beta(j)\gtrsim h/\alpha_{n+1}.
$$
对任意 $l\ge1$，轴腿和至多 $C[\alpha_{n-1}a_{n-1}+\alpha_n l+\chi_\beta/l]$。在 $j\le l$ 用旧混合与几何递减的权，第 $n$ 层以前的全轴和已含于第一项；$j>l$ 用 $j^2q_\beta(j)$ 的和受 $C\chi_\beta$ 上盖。取 $l$ 与 $\sqrt{\chi_\beta/\alpha_n}$ 可比。由于 $p<\gamma/2$，$\alpha_{n-1}a_{n-1}=o(1/\alpha_{n+1})$。若第一项 $\chi_\beta$ 付款，$h/\alpha_{n+1}\gg 1/(\alpha_n\alpha_{n+1}^2)$；若轴腿和付款，也需 $\chi_\beta\gtrsim1/(\alpha_n\alpha_{n+1}^2)$。这就是首式。此倍程上的低带按真实层和由 $\chi_\beta P_{\beta,L}\lesssim_L W_n$ 上盖，得次式。[Duminil-Copin–Panis 定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1) · [真实谱底的倍程层费 (9)](incipient-mixing-magnetic-response.md#谱底在真实温度获得多少磁量)

令 $\omega(\gamma_1)$ 为两枚相邻真源在所有相反指数倾斜下的分离率上包络，它随 $\gamma_1\uparrow\beta_c$ 趋零。由同一倍程的质量热导，$\gamma_2-\gamma_1\gtrsim1/[\omega(\gamma_1) W_n]$。实际暖平方泡至多 $C n^{2p+1}$，而 $d\chi_\beta/d\beta\gtrsim\chi_\beta^2/B_\beta$。所以
$$
 \frac{\chi_{\gamma_2}-\chi_{\gamma_1}}{W_n}
 \ \gtrsim\ \frac{n^{3\gamma-10p-1}}
                   {\omega(\gamma_1)(\log n)^4}.                      \tag{5}
$$
终温距原点 $\ge c_0 r$ 的全部实际磁量至多 $C W_n$，其中 $c_0>0$ 可固定，先相应选大 $C$。在此段用极点指数上盖 $q_{\gamma_2}(j)\le q_c(\lfloor c_0r/2\rfloor)\exp[-(j-c_0r/2-O(1))/(2r)]$ 并按壳求和即可。于是当 $\gamma>2$ 且 $\gamma/4<p<(3\gamma-1)/10$ 时，旧范围 $|x|_\infty<c_0r$ 自身在两温之间增加的磁量必须超过 $W_n$ 一个固定的 $n$ 幂。如果这个普通两温局部磁量增量沿一列至多 $W_n n^{o(1)}$，就排除该开参数区。只有既有的普适热上盖时，(5) 仍容许这个物理增长。

## 局部极限相同的精确临界反例

以下图族限定一种上盖思路能使用的前提。给定 $w$，使整条第一坐标轴周围的柱 $\mathbb Z\times[-w,w]^2$ 保留三维立方格的全部内键。再保留横向最大范数 $\ge w+L$ 的整块三维外域。在每个整数轴坐标，从柱壁 $(w,0)$ 向外域 $(w+L,0)$ 留一条沿第二坐标、长 $L$ 的直格链；不同链的中间站之间没有轴向键。所有保留键的耦合都等于原 $\beta_c$。遗漏的键全在一枚有限横宽的无限柱中，其空间密度为零。图沿第一坐标逐格平移及反射不变；其沿该方向的转移为正。可先截断横面、作自由耗尽，每列内权在转移两侧各分一半，未设纵键的站给常数耦合核，仍为半正定。这个图自身的临界逆温度也是 $\beta_c$。一侧由作为全格子图的单调性给出，另一侧因外域含真实半空间，其中厚度足够大的 slab 在每个 $\beta>\beta_c$ 有序；柱与它由有限条实键可达。[Bodineau，Ising slab 临界点](https://arxiv.org/abs/math/0309300)

记柱心轴腿为 $q_{w,L}(s)$。在固定 $w$ 的孤立自由柱中，有限截面转移矩阵严格正，奇扇区的磁谱与偶基态有正隙；轴向对数斜率的极限 $m_w>0$。在上述连通图中对每个有限 $w,L$，该斜率的极限却为零。确实在外半空间内可放一根任意指定有限横宽的满耦合柱，以两条长度只依 $w,L$ 及该横宽的实格路从两个相同轴向位置接过去。GKS 下盖轴腿时，这两条接线只给与 $s$ 无关的因子。外柱横宽增大时其磁质量趋零。给定 $\eta>0$，原临界轴质量为零，先取某个 $j$ 使 $q_c(j)>2e^{-\eta j}$，再取有限横宽自由耗尽使柱内同腿 $>e^{-\eta j}$，最后沿轴用 GKS 逐段相接。这样在连通图的任一固定 $w,L$ 都排除了正磁质量。

对每个固定 $w$、固定有限站表，当 $L\to\infty$，中心柱局部自旋律趋于孤立柱的唯一零场 Gibbs 态。把每条长链的内点先加总，剩余的端耦合是 $\lambda_L=\operatorname{atanh}[(\tanh\beta_c)^L]$。给外域的任意自旋后，中心柱每个截面只在一个壁站受到至多 $\lambda_L$ 的场。取任一局部弱极限，DLR 条件核随场一致收敛到固定横宽柱的零场核，有限截面的唯一性给所述结论。特别每个固定 $j$ 上的 $\ell_j(w,L)=\log[q_{w,L}(j)/q_{w,L}(j+1)]$ 也趋于孤立柱的相应斜率。

任给 $w_n\to\infty$ 及任意 $A_n\to\infty$，先选 $r_n$ 使 $m_{w_n}r_n\ge 10 A_n$，再取有限 $L_n$ 保住 $\ell_{r_n}(w_n,L_n)\ge m_{w_n}/2$。对每个所选图，正轴转移给 $\ell_s\downarrow0$。分部总量 $\sum_{s>r_n}\log(1+D_s)=\ell_{r_n}$ 与 $\sum_{s>r_n}s^{-2}\le1/r_n$ 给某个真实 $s_n>r_n$ 满足
$$
               s_n^2D_{s_n}\ge A_n,\qquad
               s_n^2(p_{\rm 外}-p_{\rm 平})\ge c_{\beta_c} A_n .     \tag{6}
$$
第二式的两率在这里都是 $k=1$ 的分离率，按原端键恒等式 (7a) 计。近端邻键在两份电流中至少有一枚正单位的条件概率至少 $1-(\cosh\beta_c)^{-2}$：给边奇偶后，偶键的空率为 $1/\cosh\beta_c$，奇键必正。因此平行配对的全连概率有一致正下界，且 $D_s$ 由近邻 GKS 比上盖。式 (1) 同时给一列 $k_n=o(s_n)$ 的嵌套两源近乎全分离。任一固定局部观测窗、乃至四枚轴端各自的整个 $Q_{w_n}$，都具有原三维近邻格的局部键。该族沿横向存在确切的分隔带，完整原模型则有两条横向上的全部真实键。(6) 说明要排除它所实现的分离，必须在与端距配平的尺度使用横向几何或定量热量。原格在 (3) 所差的一倍 $n$ 迄今没有由只在近端施行的奇性、反射或临界性补足。
