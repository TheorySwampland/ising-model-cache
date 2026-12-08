# 以零场磁化率定位首次转折及延迟时的零点谱

设 $t=\beta_c-\beta$，$f(h)=m_\beta(h)/h$，$d(h)=f(h)-f(2h)$，$H_1=\inf\{h>0:d(2h)\le d(h)\}$。用精确临界读数 $f_c(b(t))=1/(72t)$ 定义 $b=b(t)$，记 $W=t\chi$、$h_b=\sqrt{6\chi/D}$、$N=\lceil\log_2(b/h_b)\rceil$。在平方边际分支以及所有充分近临界的温度，
$$
 H_1\le C b\exp(C N/W).
                                                                    \tag{1}
$$
这里 $W\to\infty$。在正则对数分支 $q_c(n)\asymp n^{-3/2}(1+\log n)^a$、$a\ge0$ 上，置 $L_t=1+\log(1/t)$，得到逐温度上界
$$
 \frac{H_1}{b(t)}\le C_a\exp\!\left(\frac{C_a\log L_t}{t\chi}\right)
                    \le L_t^{o(1)}.                                  \tag{2}
$$
特别地，若某列 $t\chi\gtrsim\log L_t$，其上即有 $H_1\lesssim b(t)$。还有与此相容的严格排除：若 $t\chi/\log L_t\to\infty$，则 $H_1/b(t)\to0$。

取 $F=f_c(b)$。同温有 $f(b)\le F$、$f(h_b)\ge\chi/2$，后一式由 Lee–Yang 正测度及 Jensen 给出。相邻根热导结论 $W\to\infty$ 使 $b>h_b$、$N\ge1$。令 $y=2^{-N}b$，从 $y$ 到 $b$ 的 $N$ 个差分之和至少为 $\chi/2-F\ge\chi/3$，某项 $d_i\ge\chi/(3N)$。从 $b$ 起的剩余差分之和至多 $F$，故不超过 $1+6NF/\chi$ 步就有差分小于 $d_i$。其间必有一次下降，即得 (1)。四点树界 $D\le C\chi^4$ 给 $h_b\ge c\chi^{-3/2}$。临界场上盖给 $b\le C t^{3/2}L_t^{3a+3/2}$，故 $N\le C_a(1+\log W+\log L_t)$，得到 (2)。对任意固定 $0<\delta<1$，在上述预算中把右端场换成 $\delta b$，用磁化单调性得 $f(\delta b)\le F/\delta$，对充分近临界温度仍有 $f(h_b)\gg F/\delta$。若 $W/\log L_t\to\infty$，相应 $N f(\delta b)/\chi\to0$，于是 $H_1\le 2\delta b$ 于最终的温度，令 $\delta\downarrow0$ 即得所称排除。[临界场读数及其上盖](zero-window.md) · [Lee–Yang 与树界](thermal-sequence.md) · [温差乘磁化率趋于无穷](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

在正则对数分支，还可用[临界盒方差在逐温差场预算中的下界 (4)](thermal-transport.md)处理另一种情形。若沿列 $b(t)\lesssim a_0(t)=t^{3/2}L_t^a$，则同样有 $H_1/b(t)\to0$。任给固定 $0<\delta<1$，取充分大的固定 $D_0$，在 $u_k\asymp D_0/t$ 处用该式得到 $v\asymp D_0^{-3/2}a_0(t)$、$f_\beta(v)\ge cD_0/t$。在 $\delta b$ 则有 $f_\beta(\delta b)\le1/(72\delta t)$。两处的二幂步数至多 $C+ C\log D_0+|\log_2\delta|$（逐一固定 $D_0$ 后取温度极限，可比常数统一）。将第一节的差分预算用在这段，越过 $\delta b$ 后到首次下降所需的额外步数至多 $1+C(1+\log D_0+|\log\delta|)/(\delta D_0)$。选 $D_0$ 足够大，再令 $\delta\downarrow0$ 即得。特别地，达到最小对数等温线上盖的分支满足这个严格尺度分离。

## 正场中局部偶自旋律的热响应

在原三维格上另能直接比较真实外场 $h$ 与零场。对每个固定有限站集 $B$，存在由同温零场相关确定的 $e_\beta(B)\to0$，使
$$
 d_{\rm TV}\!\left(\left.\tfrac12(\mu_{\beta,h}+\mu_{\beta,-h})\right|_B,
                     \left.\mu_{\beta,0}\right|_B\right)
    \le e_\beta(B)\chi^2 h^2
    \le e_\beta(B)(1+(h/h_b)^2)^2 m_\beta(h)^2 .                    \tag{3a}
$$
这里 $h>0$ 可随温度变化。特别地，当 $h/h_b=o(e_\beta(B)^{-1/4})$ 时，原局部偶律改变的全变差是 $o(m_\beta(h)^2)$。同列对 $a,b\in B$，连通二点的变化还具有确定系数，
$$
  \frac{\langle\sigma_a\sigma_b\rangle_{\beta,0}
      -\langle\sigma_a;\sigma_b\rangle_{\beta,h}}{m_\beta(h)^2}
                         \longrightarrow 1.                           \tag{3b}
$$

记 $c_v(h)=\langle\sigma_0\sigma_v\rangle_{\beta,h}$。对 $v\ne0$ 取
$$
 e_\beta(v)=\frac{c_v''(0)}{2\chi^2}
  =1-\frac{1}{2\chi^2}\sum_{x,y}[-u_{4,\beta}(0,v,x,y)] .
$$
两端磁化乘积的二阶导数为 $2\chi^2$，而截断二点的二阶导数给上式中的有号四点和。随机电流换源将这个 $e_\beta(v)$ 写成两根 $0,v$ 在实际双有源电流并图内分离的概率，两远端分别独立按 $G_\beta(x)/\chi$、$G_\beta(y-v)/\chi$ 选择。平方边际分支满足 $r q_c(r)\to0$；对每个固定 $v$，两份临界有源无穷电流的近根几乎必然接通，且这一连接可由一个先固定的有限见证盒以任意高概率读取。带磁化率权的两远端在亚临界趋临界时给这份局部极限，故 $e_\beta(v)\to0$。[共同根接通、任意固定近根及热侧传递](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

在周期盒以独立耦合 $w$ 同时增强每条形如 $x,x+v$ 的无向键一次，取边长大于 $2|v|+2$。每站压强对 $w$ 求导为 $c_v(h)$，故在 $w=0$ 有 $c_v'(h)/h=\partial_w f(h)$。逐键实场增量关于 $h^2$ 的完全单调性给
$$
                0\le c_v'(h)/h\le c_v''(0).
$$
可先在有限盒由有向距离类求和，再在固定亚临界温度耗尽；零场二阶量收敛亦由指数聚类。积分得 $0\le c_v(h)-c_v(0)\le e_\beta(v)\chi^2 h^2$。[增键实场差的完全单调性](free-cube-turn.md)

最后把场写作每站到同一鬼点的铁磁键并让鬼自旋取公平正负号。所得自旋边缘正是式 (3a) 的对称混合。增加鬼点键时两张 FK 图可单调耦合；若 $B$ 上的簇划分改变，至少有一对 $a,b\in B$ 新接通，其概率恰为 $c_{b-a}(h)-c_{b-a}(0)$。两张图给 $B$ 同一划分时，公平独立的簇着色可以逐簇耦合为相同的 $B$ 上自旋。因此取 $e_\beta(B)=\sum_{\{a,b\}\subset B} e_\beta(b-a)$ 即得 (3a)，(3b) 随即来自扣除 $m_\beta(h)^2$。对角选择还允许盒边长和 $h/h_b$ 的允许上限同时缓慢趋于无穷。

同一估计在正场给温度导数以趋零的系数。最近邻每站三条无向键，$\partial_\beta f=3 c_{e_1}'(h)/h$。对所有 $h>0$，
$$
 0\le-\partial_\beta(1/f_\beta(h))
       \le 6 e_\beta(e_1)[\chi/f_\beta(h)]^2
       \le 6e_\beta(e_1)(1+(h/h_b)^2)^2 .                          \tag{3c}
$$
所以在 $h/h_b=o(e_\beta(e_1)^{-1/4})$ 的整段上，固定场求取的导数一致趋零。$h_0/h_b=\sqrt{A/6}$ 有界，入口场的任意固定倍数都包含在这一段。对更大场还可保留[删键微分不等式](bond-field.md)的一致系数。此处控制了真实正场的测量区间，尚缺把 (3c) 一直延续到全部临界等温线读数 $b(t)$ 的估计。

## 真实弱场的有源电流局部极限

设 $\beta\uparrow\beta_c$、$h>0$，并且 $f_\beta(h)/\chi\to1$。特别地 $h=o(h_b)$ 即足够。将均匀外场置于鬼边，取真实带源 $a,\mathfrak g$ 的一份电流。它在任意固定的有限物理边集上都以全变差收敛到临界单有源电流 $\mathbf n^{a\infty}$ 的同一边缘。与该边集相邻的鬼边，其重数同时为零的概率趋于一。

事实上，对有限物理边集 $E$ 固定各个 $0<z_e\le1$，将其耦合从 $\beta$ **减弱**为 $z_e\beta$。带撇表示减弱后的局部磁化与磁化率，$f'_a(h)=m'_a(h)/h$，此处撇号是模型标号。由[逐键磁化增量关于场递减](free-cube-turn.md)，在同一个有限宿主中先比较再耗尽，有
$$
 0\le \chi'_a-f'_a(h)\le\chi-f_\beta(h).
$$
左侧来自 GHS，右侧由逐键积分 $f_\beta(h)-f'_a(h)\le\chi-\chi'_a$ 重排得出。于是 $f'_a(h)/f_\beta(h)-\chi'_a/\chi\to0$。记 $Z'_h/Z_h$ 为这次有限改键的配分函数比，即 $\langle\exp[-\beta\sum_{e=ij\in E}(1-z_e)\sigma_i\sigma_j]\rangle_{\beta,h}$。它是局部有界偶函数的期望，$Z'_h/Z_h-Z'_0/Z_0\to0$。例如 $f/\chi\to1$ 给 $h\to0$，因 $m\le1$；临界磁化连续、GKS 与唯一性给局部临界零场极限，也可由 (3a) 与 $m\to0$ 得出。

对有源电流的边重数，减弱耦合恰好插入概率母函数 $\prod z_e^{n_e}$。鬼源律与零场按磁化率抽远端的源律分别给
$$
 E^{a\mathfrak g}_{\beta,h}\prod z_e^{n_e}
     =\frac{Z'_h}{Z_h}\frac{f'_a(h)}{f_\beta(h)},\qquad
 E^{a*}_{\beta,0}\prod z_e^{n_e}
     =\frac{Z'_0}{Z_0}\frac{\chi'_a}{\chi}.
$$
二者之差趋零，后式趋于 Panis 单有源 IIC 的对应母函数。该概率母函数在全一处连续，故确定物理边重数的联合弱极限。在有限个格点整数边重数上，两份概率律的弱收敛到同一概率即给全变差收敛。另有 $E^{a\mathfrak g}_{\beta,h} n_{x\mathfrak g}=h\langle\sigma_a\sigma_x\rangle_{\beta,h}/m_\beta(h)\le1/f_\beta(h)\to0$，这是鬼键上取出一个单位流后的换源式。[单有源 IIC 与磁化率加权，定理 3.1](https://arxiv.org/html/2406.15243v2#S3.SS1)

同一证明给出奇自旋的局部磁响应。若 $F$ 是固定有限站集上的有界奇函数，则
$$
 \frac{\langle F\rangle_{\beta,h}}{m_\beta(h)}
  -\frac{1}{\chi}\sum_y\langle F\sigma_y\rangle_{\beta,0}\longrightarrow0 .
$$
且右侧所减的归一和本身有极限。取一根 $a$；每个奇自旋单项式可写成 $\sigma_a$ 乘有限条最近邻键的自旋积（将余下偶数个奇标号用格路径配对）。局部函数 $\exp[-\beta\sum_{e=ij}(1-z_e)\sigma_i\sigma_j]$ 在每边取 $z_e=1$ 或 $1/2$ 的线性张成，包含这些偶键积：在单边上 $e^{-\beta\sigma_i\sigma_j/2}=\cosh(\beta/2)-\sigma_i\sigma_j\sinh(\beta/2)$，反解系数随 $\beta\uparrow\beta_c>0$ 收敛。乘 $\sigma_a$ 后的正场期望除以 $m_\beta(h)$ 及零场磁化率权和正是上面的两份电流母函数。线性组合即证。因此 (3a) 的偶部估计在真实线性响应区还配有规范的局部奇部极限。

## 首次下降以前的长频带

即使 $W/\log L_t$ 很小，原热态在 $H_1>b(t)$ 时也须出现一段长度趋于无穷的零点谱带。此结论仅需平方边际分支。沿任一满足这个严格不等式的趋临界列，令 $d_i=d(2^iy)$、$0\le i\le N$。这些值沿 $i$ 不减，且 $d_N\le F$。和式中舍去 $d_i<\chi/(6N)$ 的项，仍有至少 $\chi/6$ 的总和。取 $\eta=W^{-1/2}$，对剩余项按区间 $(F(1+\eta)^{-j-1},F(1+\eta)^{-j}]$ 分组，每组的指标连续。如果每组都少于 $M$ 个指标，则总和至多 $MF(1+\eta)/\eta$。因此至少有一段 $[l,l+m]$，其中 $m\ge c\sqrt W$、$d_*=d_l\ge\chi/(6N)$，且整段有
$$
                        d_*\le d_i\le(1+\eta)d_* .                    \tag{3}
$$
也有 $N\ge cW$，所以 (2) 的排除可由这里直接读出。

写 $\rho_\beta$ 为体相每站正虚 Lee–Yang 零点测度。对 (3) 的每个场 $h$，只要它与两端场在二幂网格上各相隔一个充分大的固定步数，均有
$$
             c h^2d_*\le \rho_\beta([c_0h,C_0h])\le C h^2d_* .      \tag{4}
$$
确实 $f(s)=2\int(s^2+v^2)^{-1}d\rho_\beta(v)$，所以 $d(s)$ 的核是 $6s^2/[(s^2+v^2)(4s^2+v^2)]$。相邻固定场比的差分可比；$d(h)$ 在任意两个网格点之间也与 $d_*$ 可比。在 $v\le2^{-p}h$ 与 $v\ge2^p h$ 处，分别用 $C2^{-2p}$ 乘 $d(2^{-p}h)$ 与 $d(2^p h)$ 的核控制。取固定大 $p$，两尾之和小于 $d(h)/2$，而中部核与 $h^{-2}$ 两侧可比，即得 (4)。它给同一温度、同一频带全部内部场的零点计数。

## 从长频带抽取热侧零点极限

可在上述频带内部选取 $s_j$，使归一的磁化率权零点测度
$$
 \mu_j(E)=\frac2{d_*}\int_{v/s_j\in E}v^{-2}\,d\rho_{\beta_j}(v)
$$
在 $(0,\infty)$ 上沿子列模糊收敛到非零 $\mu$。极限严格满足
$$
                  \mu(2E)=\mu(E),\qquad \mu([1,2))=1 .              \tag{5}
$$
所以按计数权 $y^2 d\mu(y)$ 观察时，放大两倍给精确的四倍质量。此处子列同时选择了温度、带内中心和计数归一。结论约束发生延迟的原热态所能具有的谱形状。

给出带内中心的选法。写 $L=\log 2$、$J(x)=d(e^x)/d_*$。在频带内 $J$ 一致有界且 $J(x+L)-J(x)\ge0$，前者用差分核的定比比较，后者用首次下降定义。故这份非负差在全带缩进一个周期后的积分一致有界，只需对两个平移积分相减并保留两端。把带的中央一半分成相邻的长度约 $\sqrt m L$ 的段，边界取二幂格点；其中至少一段的差积分为 $O(1/\sqrt m)$。令 $s_j$ 对应该段中心的二幂格点。对每个固定的紧对数区间，移至这个中心以后都有 $J(x+L)-J(x)\to0$ 于局部 $L^1$。

由 (4) 和核的中部下界，$\mu_j$ 在各个紧区间一致有界，得模糊子列。在任意固定 $s>0$，
$$
  d(s_js)/d_*\longrightarrow D(s)=\int [p(s/y)-p(2s/y)]d\mu(y),
       \qquad p(v)=(1+v^2)^{-1}.
$$
两个尾部在两侧 $p$ 个二幂步外一致为 $O(2^{-2p})$，因为该中心距带端趋于无穷，此处用的是 (4) 的核比较。极限收敛在紧 $s$ 区间上一致，例如差分核的一阶对数导数由核本身乘绝对常数控制。于是 $D(2s)=D(s)$ 且 $D(1)=1$。极限 $\mu$ 在每个二幂壳上的质量以同一个绝对常数控制，来自对应网格点上的 $J\le C$。

在对数坐标写 $\widetilde\mu$ 为 $\mu$ 的像。置 $b(x)=2e^{2x}/(1+e^{2x})^2$，$V=b*\widetilde\mu$。由逐壳上盖及 $b$ 的指数尾，$V$ 在整实线上有界连续。又有 $D(e^x)=\int_x^{x+L} V(u)du$。其导数 $V(x+L)-V(x)$ 是周期函数；迭代平移并使用 $V$ 有界，可知该导数恒为零。故 $D\equiv1$ 且 $V$ 本身具有周期 $L$。最后 $b$ 的 Fourier 变换为 $\Gamma(1+i\xi/2)\Gamma(1-i\xi/2)>0$，由 $u=e^{2x}$ 后的 Euler 积分直接得到。对平移有界测度 $\widetilde\mu$ 使用温和分布的 Fourier 变换，在每个紧频率区间均可除以这个光滑非零乘子。$V$ 的周期性遂给 $\widetilde\mu$ 同样的周期。将 $V=b*\widetilde\mu$ 在一个周期上积分，$\int b=1$，其值既是 $1$，又是 $\widetilde\mu([0,L))$，即得 (5)。

若 $H_1/b(t)$ 的上界仍无从比较到 $h_0$，(2) 和 (5) 分别限制了这一差距的大小与延迟时热零点的分布；入口 $H_1/h_0$ 的有界子列仍开放。
