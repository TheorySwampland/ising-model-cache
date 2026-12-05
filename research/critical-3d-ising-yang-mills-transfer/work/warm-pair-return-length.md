# 真暖磁路的复返长度与两点转移谱

在三维零场无序温度 $\beta<c=\beta_c$，两条跨越平行截面的真源足够长时，在完整双电流中以趋一概率相连。Ott–Velenik 的偶关联定理在每个固定温度、每组固定端集给出这个结论。以下用精确临界的宽窗四阶 $d=d_{Cb}$，量化这项复返在随温度变化的窗宽 $b$ 上最早能在何处发生。记 $u_b=\sum_{Q_b}G_c$、$h_b=u_b/b^3$；下文取 $L=\log(1/d)$ 大。所有切片概率和转移谱均属同一个实际 $\beta$。[Ott–Velenik，定理 1.1、1.2](https://www.unige.ch/~velenik/papers/OV18.pdf#page=3)

## 两份正转移矩和同温两条真源

在正半空间法向深度 $[b/4,b/2]$ 内取两枚固定形状的非负体平均 $X_1,X_2$。每窗权和为一，系数至多 $Cb^{-3}$，各含一枚正平台。两窗可取相同，亦可取彼此切向平移 $Cb$ 的两个互不相交副本。以 $\vartheta$ 表法向站镜，$U$ 表沿正法向平移 $b$。记
$$
 g_{ij}(n)=E_\beta[(\vartheta X_i)U^nX_j],\quad
 K_n=g_{11}(n)g_{22}(n)+g_{12}(n)g_{21}(n),\qquad
 H_n=\operatorname{Cov}_\beta(\vartheta(X_1X_2),U^n(X_1X_2)).
$$
镜与两窗之间始终留固定比例 $b$ 的缓冲；两侧的实际法向间距为 $(n+O(1))b$。设 $T$ 为反射正性空间上一步正转移，$x_i$ 为实窗向量。$H_n$ 是中心化双窗向量在 $T^b$ 上的正矩。$K_n$ 则是 $\sqrt2\,\mathrm{sym}(x_1\otimes x_2)$ 在 $T^b\otimes T^b$ 上的正矩，故允许 $g_{12}$ 单独没有正谱。两份测度支撑于 $[0,1]$ 的转移乘子，零次质量各至多 $C h_b^2$，由 GKS、Lebowitz 及原体窗方差上盖得到。

零场换源给 $K_n-H_n=-\kappa_{4,\beta}(\vartheta X_1,\vartheta X_2,U^nX_1,U^nX_2)\ge0$。以两种横跨镜面的 Wick 配对取权，各自按实际二点乘积抽四端并独立抽相应两源整数流。则
$$
           p_n=1-H_n/K_n                                           \tag{1}
$$
正是两个源分量在两份电流并支撑中的接通率。重合的外标亦按原整数流恒等式解释。对每个 $n$，先在同温图用原负四阶的四槽 Hölder，再以临界同窗的未归一负四阶上盖每个局部槽，可得
$$
                0\le K_n-H_n\le C d h_b^2 .                        \tag{2}
$$
这一步常数与横跨的法向距离无关。各个单窗都能平移到原平台；四端无须共同装入这个平台。对每个固定 $b,\beta$，将 $X_1X_2$ 展开为有限个偶自旋单项式；相同站产生的常量在协方差中消去。Ott–Velenik 给 $H_n/K_n\to0$。该文的常数及开始适用的距离可同时依温度和全部端集。这里把 $\ell_b=\inf\{n\ge1:p_n\ge1/2\}$ 当作一次有限试验，不假设 $p_n$ 单调。[原四槽 Hölder (3)](../../critical-3d-ising-lorentzian/work/first-order-current-diagonal.md) · [原两配对和有限截面的区别 (1)–(5)](../../critical-3d-ising-lorentzian/work/cylinder-pair-threshold.md)

若 $K_0,K_1\asymp h_b^2$，正矩的对数凸性给 $K_n\ge K_0(K_1/K_0)^n$。故 $p_n\le Cd e^{Cn}$，特别是 $\ell_b\ge cL$。这个短磁腿条件在原窗的真实半方差温度 $\beta_b$ 以及 $[\beta_b,c)$ 都可按一份临界泡给出。取固定小 $\lambda>0$，以 $R=\lfloor\lambda b\rfloor$ 的原体窗选温；在 $u_{\lfloor\epsilon R\rfloor}\le\theta_f u_R$ 的半径，暖全格的 $q_\beta(c_1\epsilon R)\ge c_f h_R$，用固定段数的真两访给 $K_1\gtrsim_{f,\epsilon}h_b^2$，$K_0\ge K_1$。任给高泡份额可固定一个 $\epsilon$。后面没有用到 $\beta_b$ 恰为半值之外的温度外推。[同一半值温带的暖近腿及泡份额 (1)–(6)](bubble-wall-amplitude.md)

## 由三个有限暖读数消去共同指数

只设 $K_0,K_1\asymp h_b^2$；令 $W_j=K_j/K_0$、$E_j=H_j/K_0$。两组矩质量不超过一，$W_1\ge c_0$，且各短矩之差至多 $Cd$。定义
$$
            \mathcal R_n=\frac{K_0K_{2n}}{K_n^2}\ge1 .
$$
当 $X_1=X_2$ 时就是 $[g_{11}(0)g_{11}(2n)/g_{11}(n)^2]^2$。这个量在 $K_j$ 乘上任何共同的几何指数后不变。对 $0<\tau<1$ 和整数 $1\le k\le n$，有
$$
 p_n\le 2\tau+\frac{C\mathcal R_n}{\tau}
            \left[d C_0^k+e^{-c k^2/n}\right].                       \tag{3}
$$

令 $u=\min\{1,[W_{2n}/(\tau W_n)]^{1/n}\}$。正矩给 $W_{2n}\ge W_n^2$、$W_n\ge W_1^n$，故 $u\ge c_0$，且 $u^n/W_n\le\mathcal R_n/\tau$。若 $u<1$，两份谱在 $x>u$ 的 $n$ 次矩分别由 $u^{-n}W_{2n}=\tau W_n$ 上盖，$E_{2n}\le W_{2n}$ 也用在这里。若 $u=1$，这段为空。

设 $P_k(t)$ 为 $t^n$ 关于 $T_j(2t-1)$ 的前 $k$ 阶 Chebyshev 展开，包含常数项。令 $2t-1=\cos\theta$，则 $t^n=\cos^{2n}(\theta/2)$。二项展开给各阶非负系数，总和为一，舍去系数之和至多 $2e^{-c k^2/n}$。故在 $[0,1]$ 上有此一致余差；在 $t\ge1$ 上所有 $T_j(2t-1)\ge1$，从而 $0\le P_k(t)\le t^n$。用 $u^nP_k(x/u)$ 代替 $x^n$。两谱在 $[0,u]$ 的误差合计至多 $4u^n e^{-ck^2/n}$，在 $(u,1]$ 合计至多 $2\tau W_n$。三项递推给 $T_j(2t-1)$ 的普通幂系数绝对和至多 $C^j$；由 (2)，该多项式在两谱上的积分之差至多 $Cd u^n(C/u)^k$。除以 $W_n$ 即证 (3)。这一截谱同时保留了两份实际正谱，也允许最低磁质量处的谱重任意小。

固定 $\tau<1/8$，在 $n\ge cL$ 取 $k=\lfloor c' L\rfloor$，$c'$ 充分小。于是每个 $p_n\ge1/2$ 且 $cL\le n\le L^2$ 的实际距离都必须有
$$
                     \mathcal R_n\ge c'\exp(c''L^2/n).               \tag{4}
$$
若交叉已在 $n=O(L)$ 发生，这三次实际暖测量的比值至少是 $d$ 的一个严格负幂。若在 $cL\le n\le L^2$ 有 $\mathcal R_n\le C(1+n)^B$，或仅在首个合格 $n$ 有此上盖，则 $\ell_b\gtrsim_B L^2/\log(2+L)$。真实距离为 $b\ell_b$ 的量级。(4) 直接比较相遇率和单个暖温的磁谱弯曲；仅用远两窗的未归一四点会付完整的共同指数。[固定无序温度的原规范截断 (1)–(4)](../../critical-3d-ising-non-gaussian-tangent/work/critical-ope-cutoff.md)

## 在真实磁长度上测谱底的份额

这一节另取 $b=a=\lceil1/m\rceil$，其中 $m=-\lim_{r\to\infty}r^{-1}\log q_\beta(r)>0$ 是当前真实暖磁隙。设 $m\le1/2$。这里的 $d=d_{Ca}$ 仍在精确临界测量，并不要求该温度恰在前述半方差温带。令
$$
 A_\beta(j)=\sum_{z\in\mathbb Z^2}G_\beta(je_1+z)
             =\int_{[m,\infty)}e^{-Ej}\,\nu_\beta(dE),\qquad
 \zeta(\delta)=\min\left\{1,\frac{a}{u_a}
          \nu_\beta([m,m+\delta/a])\right\},\quad 0\le\delta\le1/2 .
$$
这里 $z$ 属于切向格面。$\delta=0$ 测的是真正极点在平面磁行和中的残数。正谱的存在及支撑下缘可用有限正横截面平均再耗尽得到；原易感率为 $\int\coth(E/2)\nu_\beta(dE)$。[实际平面谱与指数截断](../../critical-3d-ising-non-gaussian-tangent/work/critical-ope-cutoff.md)

写 $\zeta=\zeta(\delta)>0$。在 $j=Na$，上式的窄带有 $A_\beta(j)\ge (u_a/a)\zeta e^{-mj-\delta N}$。另一方面，所有 $|z|_\infty>2j$ 的站按切向壳求和，MMS 和轴磁正转移给
$$
 \sum_{|z|_\infty>2j}G_\beta(je_1+z)
   \le C a^2 q_\beta(a)(1+N)e^{-2mj}
   \le C(u_a/a)(1+N)e^{-2mj}.
$$
首式用 $q_\beta(r)\le e^{-m(r-a)}q_\beta(a)$ 及 $1\le ma\le3/2$。第二式只需 $q_\beta(a)\le q_c(a)\le C u_a/a^3$。当 $N\ge C[1+\log(1/\zeta)]$ 时，因 $ma-\delta\ge1/2$，这段尾至多付掉窄带下盖的一半。其余 $O(j^2)$ 个站各至多为 $q_\beta(j)$，故
$$
 q_\beta(Na)\ge c\zeta\,h_a(1+N)^{-2}e^{-maN-\delta N}.
$$
对较小正整数 $N$，以 $N_0=\lceil C[1+\log(1/\zeta)]\rceil$ 的轴距和单调性下估；将 $e^{-(ma+\delta)N_0}(1+N_0)^{-2}$ 吸收入 $c\zeta^{C'}$。由此只需将上式的 $\zeta$ 换成 $\zeta^{C'}$ 即适用于所有 $N\ge1$。原两枚体窗上的每对端由 $\ell^1$ 距离的轴腿下盖，取 $N=n+O(1)$ 即得
$$
       e^{2man}K_n/h_a^2
           \ge c\zeta^{C_1}(1+n)^{-4}e^{-2\delta n}.                 \tag{5}
$$
所有下盖都先用同温实际磁带，只在 $u_a$ 和 $d$ 的规范中使用精确临界值。

每枚窗的对角奇转移谱以 $m$ 为能量下界，因为其法向两点至多为原轴磁腿在 $(n+O(1))a$ 的值，且为正谱。交叉项在两自旋的循环子空间内。故 $K_n$ 的 Wick 谱在能量 $2m$ 以上；由 $0\le H_n\le K_n$，暖偶测度同样没有低于 $2m$ 的谱重。让转移乘子乘上 $e^{2ma}$，两份测度仍支撑于 $[0,1]$，零次质量至多 $C h_a^2$。这次直接在整个 $[0,1]$ 上用上述 $P_k$。短矩绝对误差由 (2) 上盖为 $Cd h_a^2 e^{2maj}$，因 $ma\le3/2$，代 (5) 后有
$$
       p_n\le C\zeta^{-C_1}(1+n)^4e^{2\delta n}
                  [d C_2^k+e^{-c k^2/n}],\qquad 1\le k\le n.         \tag{6}
$$
取 $k=n$ 时多项式准确等于 $t^n$，第二项可置零。特别地，若真实极点 $Z_\beta=\nu_\beta(\{m\})$ 给 $aZ_\beta\ge c_0u_a$，则每个这类暖温对应的真实复返距离至少为 $c aL^2/\log(2+L)$。先用 (2)、(5) 在 $n<c'L$ 控制 $p_n$，在其余 $n$ 用 (6) 的 $k=\lfloor c''L\rfloor$。若 $\chi_\beta\ge c_0u_a$ 且 $Z_\beta\coth(m/2)\ge c_0\chi_\beta$，上述极点条件自动成立。较弱的原子份额 $\zeta(0)$ 在 $\log(1/\zeta(0))=o(L)$ 时仍给至少
$$
          \frac{c\,a L^2}{\log(2+L)+\log(1/\zeta(0))}.              \tag{7}
$$
若只测薄带，则在 $cL\le n\le L^2$ 且 $p_n\ge1/2$ 的尺度，$4\log(1+n)+\inf_{0\le\delta\le1/2}\{C_1\log(1/\zeta(\delta))+2\delta n\}\ge cL^2/n-C$，零份额按无穷计。

原暖模型在固定参数的长距复返已成立。要用早复返回到临界宽窗，仍需在上述真实变化温度沿列独立上盖它的**开始距离**；若只用极点支的 (7)，还须保住所写的实谱份额。有限横截面的严格偶谱空缺与固定温度的 Ott–Velenik 前因子均未提供这样的统一上盖。
