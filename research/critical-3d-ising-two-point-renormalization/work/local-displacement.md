# 半格面异号簇的相交与穿层

在 $H=\{y_1\ge0\}$ 把原三维最近邻临界 Ising 构形沿半格面作镜像 $y\mapsto\bar y=(-1-y_1,y_2,y_3)$。在 $H$ 内保留异号站 $\sigma_y=-\sigma_{\bar y}$，在相邻且左侧自旋同号的两个保留站间独立地以概率 $1-e^{-4\beta_c}$ 开边。以 $C(x)$ 记所得真实格簇，未保留的根取空集。令 $x=ne_1,z=he_1$，$0\le h\le n/2$，取两份独立的这种折叠图。写 $q(n)=G(ne_1)$、$d_n=\sum_y[G(y+ne_1)-G(y)]^2$。有
$$
 8\,E|C^1(x)\cap C^2(z)|
      =d_{n+h+1}-d_{n-h}\asymp(h+1)n^2q(n)^2 .                         \tag{1}
$$
这是无限原态中有限格路径的等式。下文先证明异号图没有无限簇，再去掉有限盒。量级使用上稿[单格轴位移的双边律](displacement-flow.md)，保留其中仓内输入的证明状态。

## 折叠与无限图

先在镜像对称的自由格盒中，令 $\xi_y=(\sigma_y+\sigma_{\bar y})/2$，$\zeta_y=(\sigma_y-\sigma_{\bar y})/2$。成对的原键贡献 $2\beta_c(\xi_u\xi_v+\zeta_u\zeta_v)$，穿镜面的原键贡献 $\beta_c(\xi_y^2-\zeta_y^2)$。因此给定两种点集，两个符号场是分别在各自诱导最近邻子图上的独立自由 Ising，异号图上的耦合是 $2\beta_c$。Edwards–Sokal 染色给有限盒中的准确等式
$$
   P_L(u\leftrightarrow v)=E_L[\zeta_u\zeta_v]
      =\tfrac12\{E_L[\sigma_u\sigma_v]-E_L[\sigma_{\bar u}\sigma_v]\}.
                                                                         \tag{2}
$$
定义 $P(u,v)=[G(u-v)-G(\bar u-v)]/2$。热力学极限先给每个有限点对 $P_L(u\leftrightarrow v)\to P(u,v)\ge0$。在无限原态中附加独立的边硬币，所得实际图有限路径连通的概率首先满足 $P_\infty(u\leftrightarrow v)\le P(u,v)$：可先限制路径在固定小盒内再送盒至无穷。证明反向需要控制逃逸。

令 $F(j)=\sum_{b\in\mathbb Z^2}P(0,(j,b))$。有 $F(j)\le F(0)\le C$ 于所有 $j\ge0$。为此用横向三角权 $\prod_{i=1}^2(1-|b_i|/K)_+$ 加权，最后单调收敛；其 Fourier 变换是归一的二维 Fejér 核。在横动量 $p$ 纤维，由[原轴转移谱](displacement-flow.md)，加权和的频率被积项为 $[c_p(j)-c_p(j+1)]/2=\int z^j(1-z)\nu_p(dz)/2$，介于零和 $j=0$ 项之间。而 $j=0$ 的项是 $\int(1-\cos k)\widehat G(k,p)dk/(4\pi)$，由三维红外界 $\widehat G(k,p)\le C/[\omega(k)+\omega(p_1)+\omega(p_2)]$ 一致有界。一般根 $u$ 深度为 $b$ 时，纵向核为 $[c_p(|j-b|)-c_p(j+b+1)]/2$，拆成 $2\min(b,j)+1$ 个相邻差，即得
$$
           \sum_{v_1=j}P(u,v)
                \le (2\min(b,j)+1)F(0).                                 \tag{3}
$$

每个固定有限深度带内，实际根簇的总站数由 (3) 有有限期望。对 $j\ge b$，只看深度不超过 $j$ 的子图，令 $N_j$ 为截断根簇在层 $j$ 中的站数，$s_j=P_\infty(N_j>0)$。$EN_j\le C(b+1)$。给定全部原自旋和层 $j$ 以下（含层内）的开边结果，前缘的 $N_j$ 个向上键仍各有独立硬币；它们全闭的条件概率至少为 $e^{-4\beta_c N_j}$。最近邻路径要达 $j+1$ 必第一次跨过这里。因此由 Jensen，
$$
       s_j-s_{j+1}\ge s_j\exp[-C(b+1)/s_j] .
$$
这迫使 $s_j\downarrow0$。更定量地，若 $s_j\ge 2C(b+1)/\log j$，对 $b\le i<j$ 逐步应用同一式会给 $s_b\ge s_j(1+(j-b)j^{-1/2})$，故对 $j\ge2b+2$ 有 $s_j\le C'(b+1)/\log(2+j)$（上盖大于一时自动成立）。结合深度带期望可知没有无限根簇。对任一根连至距离 $t$ 的壳是局部事件，随 $t\to\infty$ 其无限图概率现在趋零。故有限盒中固定点对连通可能远绕的费用也趋零，(2) 的极限 $P$ 等于实际无限图概率，无需另设临界指数或场的振幅。

固定 $u,v$，向量 $G(u-\cdot)-G(\bar u-\cdot)$ 属于 $\ell^2$。两个这样的镜像差的内积由极化准确等于 $d_{n+h+1}-d_{n-h}$，各半格贡献相等。在 $H$ 内镜像差就是 $2P$，故内积为 $8\sum_{y\in H}P(x,y)P(z,y)$。Tonelli 与独立性给 (1) 的期望表达。右边是 $2h+1$ 个单格轴增量之和，每项可比 $n^2q(n)^2$，常数统一于 $0\le h\le n/2$。

## 交叠发生的位置

存在常数 $\delta,c>0$ 和 $M<\infty$，使对任意充分大的 $n$、$0\le h\le n/2$，在区域
$$
 W=\{y\in H:\ y_1\ge\delta n,\ |y|\le Mn,\ |y-x|\ge\delta n,\ |y-z|\ge\delta n\}
$$
中至少有 $cn^3$ 个格点同时满足
$$
       P(z,y)\ge c\frac{h+1}{n}\,q(n),\qquad P(x,y)\ge c q(n).          \tag{4}
$$
这两项也分别是 $W$ 上的一致上盖的量级；(1) 的交叠期望有固定正比例来自 $W$。

说明截断。所用仓内轴向比例为 $q(t)/q(n)\le C(n/t)^{2-\eta}$ 于 $t\le n$，$q(t)/q(n)\le Cn/t$ 于 $t\ge n$，故 $\sum_{|v|\le t}G(v)\le Ct^3q(t)$。在远壳 $|y|\asymp r\ge Mn$ 直接对两处镜像差作一次梯度，给 $P(x,y)P(z,y)\le C n(h+1)q(r)^2/r^2$。远尾占 (1) 右端的比例 $O(1/M)$。在 $|y-x|\le\epsilon n$ 处，$P(x,y)\le G(x-y)$，$P(z,y)\le C(h+1)q(n)/n$：当 $h$ 小时沿根镜像差用梯度，否则用两个分离尺度协方差上盖即可。在 $|y-z|\asymp r\le\epsilon n$ 处，将深根 $P(x,y)$ 改写为对 $y,\bar y$ 的镜像差，得 $P(x,y)\le C(h+r+1)q(n)/n$；这里若平移与 $n$ 同阶亦可用两点上盖。浅根则有 $P(z,y)\le C q(r)\min\{1,(h+1)/r\}$。两球内各自的总贡献比例为 $O(\epsilon^{1+\eta})$，$r=0$ 按 $r=1$ 上盖纳入。

去掉两球及远尾后，$P(x,y)\le C_{M,\epsilon}q(n)$、$P(z,y)\le C_{M,\epsilon}(h+1)q(n)/n$。所余离墙不满 $\delta n$ 的条带仅有 $O_M(\delta n^3+n^2)$ 个站。先选大 $M$，再选小 $\epsilon$，最后选更小 $\delta$，即可将上述三区总贡献压至 (1) 主量的一半。余下至多 $C_M n^3$ 个站，每个乘积有上述统一上盖，因此其中至少 $cn^3$ 个站的乘积达 $c(h+1)q(n)^2/n$。分别用另一因子的上盖即给 (4)。若 $W$ 的两处删球最后统一使用较小的 $\delta$，上盖常数随最终选定的 $\delta$ 调整即可。

## 异号臂

(4) 给一个真实几何下界
$$
 P\{C(z)\cap W\ne\varnothing\}
    \ge c\frac{h+1}{n}\frac{\sqrt{q(n)}}{\sqrt{\log(2n)}},
 \qquad
 P\{C(x)\cap W\ne\varnothing\}
    \ge c\frac{\sqrt{q(n)}}{\sqrt{\log(2n)}} .                          \tag{5}
$$
确实 $E|C(z)\cap W|\ge c(h+1)n^2q(n)$，$E|C(x)\cap W|\ge c n^3q(n)$。在有限自由盒，$C_{\max}(W)=\max_C|C\cap W|$ 的 $2k$ 阶矩由 $\sum_{y\in W}\zeta_y$ 的 $2k$ 阶矩控制：给定簇，对各簇作独立公平染色，展开偶矩包含最大簇质量的相应次幂。镜像表示与 Minkowski 将其 $L^{2k}$ 范数上界化为原磁化窗的范数；由[原 Ising 偶矩配对上界](root-intersection.md)及 $\sum_{u,v\in W}G(u-v)\le C_M n^6 q(n)$，得到 $\|C_{\max}(W)\|_{2k}\le C\sqrt{k}\,n^3\sqrt{q(n)}$（自由盒二点由无限自由态上盖）。对于固定 $W$，无无限簇给各点所在簇连接划分的收敛，故同一界传至无限图。用 Hölder 将期望站数与命中概率分开，取 $k=\lceil\log(2n)\rceil$；$q(n)\ge c n^{-3/2}$ 确保将下盖升至 $2k/(2k-1)$ 次仅损失固定常数。于是得 (5)。对 $h\le\delta n/2$，这里的浅根臂必须用真实最近邻异号键穿过从深度 $h$ 至 $\lfloor\delta n\rfloor$ 的每一层。这一要求不能由有跳跃长键的图直接继承。

对于穿过指定深度的臂，可用另一个有界磁化窗去掉对数。在所有 $0\le h\le n$ 上，有
$$
 P\{ C(he_1)\text{ 到达深度 }h+n\}
       \ge c\frac{h+1}{n}\sqrt{q(n)} .                                  \tag{6}
$$
取 $Q_j=je_1+\{0,\ldots,n-1\}^3$，$M_j=\sum_{y\in Q_j}\sigma_y$，$V=n^3\sqrt{q(n)}$，$\psi(m)=\operatorname{clip}(m,-BV,BV)/(BV)$，其中 $B$ 为充分大的固定常数。令 $L(j)=\langle\sigma_0\psi(M_j)\rangle$。由 FKG，$E[\varphi(M_j)\mid\sigma_0=+1]\ge E[\varphi(M_j)\mid\sigma_0=-1]$ 对任意递增 $\varphi$ 成立。对 $H(m)=m-\operatorname{clip}(m,-BV,BV)$，$H(m)$ 与 $m^3/(3B^2V^2)-H(m)$ 都递增。Lebowitz 配对上界给 $\langle\sigma_0 M_j^3\rangle\le3\langle\sigma_0 M_j\rangle\langle M_j^2\rangle$，而 $\langle M_j^2\rangle\le C V^2$。故
$$
 \frac{\langle\sigma_0 M_j\rangle}{2BV}
       \le L(j)\le \frac{\langle\sigma_0 M_j\rangle}{BV}.
$$
特别 $L(j)\ge c\sqrt{q(n)}$ 对 $2n\le j\le4n+1$ 一致；由滑动上盖，$L(j)\le C\sqrt{q(n)}/K$ 对 $j\ge Kn$ 一致。

令 $w=2h+1$。两种平移给 $L(j)-L(j+w)=2E[\zeta_{he_1}\psi(M_{j+h})]$。按折叠簇染色，右端在根簇不碰 $Q_{j+h}$ 时为零。命中时翻根簇改变盒内磁化 $2|C(he_1)\cap Q_{j+h}|$；$\psi$ 递增且 Lipschitz 常数 $1/(BV)$。由此 $L(j)-L(j+w)$ 非负，既至多为 $2P(C(he_1)\cap Q_{j+h}\ne\varnothing)$，又至多为 $2\sum_{y\in Q_{j+h}}P(he_1,y)/(BV)$。上述两种染色界也可先在有限自由盒验证，再用无逃逸传极限。对 $2n\le j\le Kn$，镜像差逐站上盖为 $C_K (h+1)q(n)/n$，故单差至多 $C_K w\sqrt{q(n)}/n$。另一方面，选大 $K$，将差从 $j=2n$ 求和至 $Kn$，首尾两个宽 $w$ 的窗口给下盖 $c w\sqrt{q(n)}$。因此至少 $cn$ 个不同纵向位置都有 $P(C(he_1)\cap Q_{j+h}\ne\varnothing)\ge c (h+1)\sqrt{q(n)}/n$。每条这样的路径必经过深度 $h+n$，得 (6)。

穿层簇的截断前缘也须有真实的宽度。令 $A=\{N_{h+n}>0\}$，对于 $0<a<1/(4\beta_c)$ 及 $4\beta_c a<\gamma<1$，
$$
 P\!\left(\#\{h\le j<h+n:N_j\le a\log n\}\ge n^\gamma
             \,\middle|\,A\right)
     \le C n^C \exp[-n^{\gamma-4\beta_c a}].                            \tag{7}
$$
给定原自旋，逐层揭示时，每个已到达的薄层下一步失败的概率至少为 $d=n^{-4\beta_c a}$。把生存指标每经过一个已到达的薄层乘以 $(1-d)^{-1}$，得到非负超鞅（当下一层未到达时取零）；故未条件化的分子至多 $(1-d)^{\lceil n^\gamma\rceil}$。用 (6) 和 $q(n)\ge c n^{-3/2}$ 除以 $P(A)$ 即得 (7)。所以在同一份穿层簇中，以趋一概率至少 $n-n^\gamma$ 个前缘各含 $a\log n$ 个站，总共至少 $c n\log n$ 个真实异号站。这些站都可从根在相应截止深度内到达，结论没有要求它们分别延伸成互不相交的贯通路径。

## 墙根在一个深度层内的横向分布

若采用仓内[原格 Yukawa 余项的一阶差分估计 (1)](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)，无需先假设正则变化便可算出墙根的实际期望占点数。对每个固定 $a\ge0$，取 $s=n\sqrt{1+a^2}$，有
$$
 E\,\#\{(n,b)\in C(0):|b|>an\}=\pi n q(s)+O_a(1/n),\qquad
 E\,\#\{(n,b)\in C(0)\}=\pi n q(n)+O(1/n).                             \tag{8}
$$
这里 $q(s)=G(\lfloor s\rfloor e_1)$。记 $K(t)=L(t)/(4\pi t)$，$L(t)=\int e^{-tm}\rho(dm)$，$\rho$ 有限非负。引用的额外输入给 $|\Delta_1(G-K)(y)|\le C|y|^{-3}$；故在 $|b|>an$ 的单层上用 $K$ 替换 (2) 的像差，绝对误差至多 $C\sum_{b\in\mathbb Z^2}(n^2+|b|^2)^{-3/2}\le C/n$。用单位格胞作平面积分，胞内误差用 $|\nabla_b[K(n,b)-K(n+1,b)]|\le C(n^2+|b|^2)^{-3/2}$，这是 $K$ 的 Hessian 上盖。圆边的 $O_a(n+1)$ 个格胞上，绝对被积值 $O(n^{-2})$，同样只付 $O_a(1/n)$。设 $B=an$，两个径向积分相减恰为
$$
     \pi\int_{\sqrt{n^2+B^2}}^{\sqrt{(n+1)^2+B^2}}tK(t)dt
         =\pi n K(s)+O_a(1/n).
$$
如单项无穷远积分发散，可先在横向截到同一有限半径，再相减送远；被减去的上端积分区间长度 $O(n/|b|)$ 且 $tK(t)$ 有界。末步用 $|(tK(t))'|\le C/t$。原格逐点余项与取整给 $q(s)=K(s)+O(s^{-2})$。$a=0$ 时补回轴上一个 $O(n^{-2})$ 的单站，得全层式。

以该层期望总站数归一，半径 $an$ 外的期望份额等于 $q(n\sqrt{1+a^2})/q(n)+O_a((n^2q(n))^{-1})$。在 $q\in RV_{-p}$ 时，此量趋于 $(1+a^2)^{-p/2}$，即占点数加权抽样的横向半径有明确的尾函数。这里没有把给定一次存活的簇作等权抽样。严格纯幂若存在，则该层期望直接给固定振幅 $A=\lim n^{p-1}F(n)/\pi$。

(8) 还强化穿层概率上盖。对 $h+n/2\le j<h+n,\ 0\le h\le n$，(2) 逐层望远镜给 $EN_j\le\sum_{t=j-h}^{j+h} F(t)\le C(h+1)n q(n)=:m$。沿这段的灭绝不等式有 $s_i-s_{i+1}\ge s_i e^{-4\beta_c m/s_i}$。若 $s_{h+n}>8\beta_c m/\log n$，则 $1\ge s_{h+n}(1+c\sqrt n)$，并且更强地 $1\ge s_{h+n}(1+n^{-1/2})^{\lfloor n/2\rfloor-1}$：每一步的生存率至多 $1-n^{-1/2}$。由 (6) 给出的多项式下界，这对于大 $n$ 不可能。因此
$$
      s_{h+n}\le C\min\!\left\{1,\frac{(h+1)nq(n)}{\log(2+n)}\right\}
             \qquad(0\le h\le n).                                      \tag{9}
$$

(1) 与 (4) 给出从壁到体内的线性深度因子，(6)–(7) 给出指定深度的穿层概率及条件前缘宽度，(8) 保留单层期望的绝对振幅。真实 $q(n)$ 是否有固定幂增益或严格分支的振幅极限，仍待确定。
