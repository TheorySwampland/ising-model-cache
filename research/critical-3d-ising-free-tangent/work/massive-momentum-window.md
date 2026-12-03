# 亚临界动量窗中的两份磁谱

在三维最近邻 Ising 的零场无限自由态，固定 $0<\beta<\beta_c$，用实际易感率 $v=\chi(\beta)$ 计时。记 $G_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta$，临界轴向慢幂为 $p_*=\liminf_{r\to\infty}[-\log G_{\beta_c}(re_1)]/\log r$。下文的原格估计均可直接使用假设 $1<p_*\le3/2$。采用[洛伦兹单元的条件定理](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)时，全高斯反设给 $p_*\ge6/5$。慢幂的上界用[临界点态下界](https://arxiv.org/html/2404.05700v2#S1)。

取法向为 $e_3$，记 $H_n=\sum_{a,b\in\mathbb Z}G_\beta(a,b,n)$，$H=H_0$。全高斯反设有两个后果。在**每个**充分靠近临界的温度，动量 $k_\beta\asymp v^{-1/2}$ 处的轴向结构因子占 $v$ 的比例至多 $v^{-1/10+o(1)}$。同时在至少 $1/17$ 的对数易感率密度上，按真实双电流分离事件择取的融合磁腿回到该平面的概率至多为单腿回平面率的 $17/36$。前者能够用两份正的磁谱精确测量，后者给出了一个有统一上界的温度微分观测。

## 斜面反射给出的轴向动量估计

对整数 $a,n\ge0$，在平面 $x_1-x_3=a$ 作对角反射。原点和 $(a,b,n)$ 位于同侧，后者的反射点为 $(a+n,b,0)$。坐标反射与这次斜面反射给出

$$
 G_\beta(a,b,0)\ge G_\beta(a,b,n)\ge G_\beta(a+n,b,0).
$$

按 $|a|$ 配对后对 $a$ 求和，最右端平移使尾部望远镜相消。由临界包络 $G_\beta(x)\le C_\epsilon(1+|x|_\infty)^{-p_*+\epsilon}$，当 $0<\epsilon<p_*-1$ 时，

$$
 0\le H-H_n\le 2\sum_{a=0}^{n-1}\sum_bG_\beta(a,b,0)
        \le C_\epsilon n^{2-p_*+\epsilon}.                       \tag{1}
$$

外段 $|b|>n$ 的上界是 $C_\epsilon n\sum_{b>n}b^{-p_*+\epsilon}$。常数对所有亚临界温度一致。[MMS 坐标和对角反射](https://arxiv.org/html/1912.07973v4#S5.SS1)

在固定温度先取无限体积，再以横向有限平面的归一示性向量 $|D|^{-1/2}\mathbf1_D$ 取 $D\uparrow\mathbb Z^2$ 的方盒极限。亚临界绝对可和给每个时距的矩极限 $H_n$，正转移矩阵给唯一的正测度 $\rho=\rho_\beta$，使 $H_n=\int e^{-|n|E}\,\rho(dE)$。零频绝对可和排除了 $E=0$ 的原子。对 $0<k\le1$、$n=\lceil1/k\rceil$，

$$
 \widehat G_\beta(k e_3)=\int\frac{\sinh E}{\cosh E-\cos k}\,d\rho(E)
       \le C n\int(1-e^{-nE})\,d\rho(E)
       \le C_\epsilon k^{-(3-p_*+\epsilon)}.                      \tag{2}
$$

第一界在 $E\le1/n$ 用核的上界 $C E n^2$，在 $E\ge1/n$ 用上界 $Cn$。这个证明也适用于两个横向动量恰好为零，无需在穿孔动量上的收敛中识别坐标轴边界值。[正转移谱表示](https://arxiv.org/html/1912.07973v4#S5.SS3)

## 在实际质量与动能的交点切谱

写 $\lambda=2(\cosh E-1)$，$d\nu=2\sinh E\,d\rho$，$s_\beta=\int d\nu$。原最近邻转移的一步反交换子给

$$
 s_\beta=2[\cosh(2\kappa_\beta)-G_\beta(e_3)],\qquad
 \tanh\kappa_\beta=e^{-2\beta}.
$$

因而在 $\beta\uparrow\beta_c$ 时 $0<c\le s_\beta\le C$。对有限支撑横向测试函数，这个等式的右边乘该函数的平方范数。上段的方盒极限也保留等式，两步共轭的有限支撑给 $\int\sinh(2E)\,d\rho_D\le C\|\mathbf1_D/\sqrt{|D|}\|_2^2$，故一步权一致可积，亦排除 $E=+\infty$ 原子。上述共轭代数在任何固定 $\beta>0$ 相同，常数在 $\beta_c$ 附近有界。[一步交换子及两步界](../../critical-3d-ising-lorentzian/work/valley-transfer-noise.md#真转移的和规则)

置 $w=4\sin^2(k/2)$，则 $\widehat G_\beta(ke_3)=\int(\lambda+w)^{-1}d\nu$。振子强度概率 $\pi=d\nu/s_\beta$ 与易感率概率 $\mu=d\nu/(v\lambda)$ 由同一原磁观测产生。取 $w_\beta=s_\beta/v$、$4\sin^2(k_\beta/2)=w_\beta$（$v$ 充分大），记 $R(v)=\widehat G_\beta(k_\beta e_3)/v$。在 $L=\lambda/w_\beta$ 坐标下，$d\pi=L\,d\mu$，$R(v)=\int L/(1+L)\,d\mu$，故

$$
 R(v)\le\pi(\lambda\le w_\beta)+\mu(\lambda>w_\beta)
       =\int\min(1,L)\,d\mu\le2R(v).                              \tag{3}
$$

由 (2)，

$$
 \liminf_{v\to\infty}\frac{-\log R(v)}{\log v}
                    \ge\frac{p_*-1}{2}.                            \tag{4}
$$

因此在全高斯反设中，实际易感率几乎全在切点以下，原格振子强度几乎全在切点以上。两项尾质量之和至多 $v^{-1/10+o(1)}$，在 $p_*=3/2$ 处至多 $v^{-1/4+o(1)}$。还有一段幂宽的余量。对 $h>0$，$\mu(L>v^{-h})+\pi(L\le v^h)\le 2(1+v^h)R(v)$，故任何 $h<(p_*-1)/2$ 都给趋零的上界。在一列温度上使 (3) 任一项 $\ge v^{-1/10+\delta}$，其中 $\delta>0$ 固定，即足以走到非高斯子列。这允许振子强度的低能份额趋零。

## 一枚真自旋翻转的分歧分布

还可在原空间把 (3) 的两份谱合为一项正概率。定义

$$
 \Pr_v(J=j)=\frac{j}{v}(H_{j-1}-H_{j+1}),\qquad j\ge1.
$$

分子非负，望远镜求和恰为 $H_0+2\sum_{n\ge1}H_n=v$。在第零层按原态抽取原点之外的切片自旋 $\xi$，分别把原点钉为正负，对未来半空间取单调耦合。设 $D_j$ 为第 $j$ 层发生分歧的格点数，则 $H_{j-1}-H_{j+1}=2\mathbb E[w_\beta(\xi)D_j]$。其中 $w_\beta$ 是转移反交换子的单点边界权，在近临界温区有共同正上下界。该恒等式在任意固定亚临界温度由同一个原格转移证明，正性允许先对有限平面求和，再令其耗尽。[原边界自旋的分歧恒等式 (2)–(3)](../../critical-3d-ising-lorentzian/work/plane-flip-response.md)

记 $N=\lfloor\sqrt{v/s_\beta}\rfloor$。有一对与温度无关的常数，使

$$
 \Pr_v(J\le N)=\frac{2}{v}\sum_{j=1}^{N}j\,\mathbb E[w_\beta D_j]
                 \asymp R(v).                                      \tag{4a}
$$

实在地，写 $t=e^{-E}$，则 $H_{j-1}-H_{j+1}=s_\beta\int t^j\,d\pi$。对 $N\ge2$、$0<t<1$，

$$
 N^{-2}\sum_{j=1}^N jt^j
           \asymp\frac{1}{1+N^2(1-t)^2/t}.
$$

当 $N(1-t)\le1$，前 $N$ 项之和与 $N^2$ 同阶；当 $N(1-t)>1$，前 $N$ 项含无穷和 $t/(1-t)^2$ 的固定比例，因为所占份额是 $1-t^N[1+N(1-t)]$。利用 $\lambda=(1-t)^2/t$ 和 $s_\beta N^2\asymp v$ 得 (4a)。于是只需沿一列温度对正的单点分歧总量证明 $\sum_{j\le N}j\,\mathbb E D_j\ge N^{9/5+\delta}$，其中 $\delta>0$ 固定，即达非高斯门槛。一次分歧的总点数可以大于一，目标中的期望按点数计重。

## 原格在窗内实际保留的谱质量

近临界原两点也给 (3) 的**下界**。固定 $1<q<p_*$，令 $\ell$ 为同温的 sharp length。临界上盖和锐长度指数尾上盖分别用于 $r\le K\ell\log(2+\ell)$ 及其外，得到 $v\le C_q[\ell\log(2+\ell)]^{3-q}$，因而 $N=\lfloor1/k_\beta\rfloor\asymp\sqrt v=o(\ell)$。写 $M=\chi_{4N}(\beta)$，$q_\beta(j)=G_\beta(je_1)$。在 $j=M^{1/(3-q)}$ 切分，加权和满足

$$
 \sum_{j\le4N}(j+2)q_\beta(j)\le C_q M^{a_q},\qquad
 a_q=\frac{2-q}{3-q}.
$$

内段用临界包络，外段用 $\sum_{j\le4N}(1+j)^2q_\beta(j)\le C M$。在 $N<\ell$ 用 Duminil-Copin–Panis 定理 1.3，再用 $q_\beta(N)\le C M/N^3$，得 $M^2+N M^{1+a_q}\ge c_q N^3$。于是 $M\ge c_q N^{2/(1+a_q)}$。这将同温总易感率的估计局限在当前 Fourier 窗能观测的尺度上。[近临界点态下界和指数尾](https://arxiv.org/html/2404.05700v2#S1) · [同温加权和分割](ym-propagator.md#温度带的两个边缘)

实际 $\widehat G_\beta(k_\beta e_3)\ge c M$。为见此，给 $M$ 加高斯权得到 $M\le C N^3\int e^{-cN^2|p|^2}\widehat G_\beta(p)\,dp$，积分在 Brillouin 区上，权可用 Poisson 求和取得。令 $u=\|p\|_\infty$，逐坐标谱单调及 $u^2\widehat G_\beta(ue_3)$ 的单调性给 $\widehat G_\beta(p)\le\max(1,k_\beta^2/u^2)\widehat G_\beta(k_\beta e_3)$。该上盖可积用到了 $d>2$。同 (4) 合并后令 $q\uparrow p_*$，得到

$$
 \frac{p_*-1}{2}\ \le\
 \liminf_{v\to\infty}\frac{-\log R(v)}{\log v}\ \le\
 \limsup_{v\to\infty}\frac{-\log R(v)}{\log v}\ \le\
      \frac{2-p_*}{5-2p_*}.                                       \tag{4b}
$$

在 $p_*=6/5$ 处，原下界给出的衰减幂上限为 $4/13$，与非高斯所需的严格 $1/10$ 之间仍有距离；在 $p_*=3/2$ 处有精确结论 $R(v)=v^{-1/4+o(1)}$，对全部真实亚临界温度成立。[结构因子的单调性与高斯测试](https://arxiv.org/html/1912.07973v4#S5.SS3)

在 $p_*>4-\sqrt7$ 的分支，(4b) 的第一个不等式取等。取一列整数 $n$ 使 $q_c(n)=n^{-p_*+o(1)}$，令 $v=n^2$。由原磁化率的同温泡图热微分界有 $\delta=\beta_c-\beta(v)\le C_q n^{-2q/(3-q)}$。在半宽 $m=\lceil n^{1+h}\rceil$ 的自由盒中，临界轴向磁腿 $0,ne_1$ 与无限体积的差至多 $C_q m^{-q}$，因为六个反射像点均与原点相距至少 $m$。对这个盒内的实际磁腿从 $\beta(v)$ 积分到 $\beta_c$，Lebowitz 不等式、Cauchy–Schwarz 及临界包络将每单位温度的损失上盖为 $C_q m^{3-2q}$。故

$$
 q_{\beta(v)}(n)\ \ge\ q_c(n)-C_q m^{-q}-C_q\delta m^{3-2q}.
$$

选 $h>0$ 小而 $q<p_*$ 充分接近 $p_*$，令 $(1+h)q>p_*$ 且 $2q/(3-q)>(1+h)(3-2q)+p_*$。这可行恰由 $2p_*>(3-p_*)^2$ 保证。两项费用均小于 $n^{-p_*}$ 一个固定幂，得到 $q_{\beta(v)}(n)=n^{-p_*+o(1)}$。同一温度 $k_\beta\asymp1/n$，上述高斯测试与 MMS 给 $\widehat G_\beta(k_\beta e_3)\ge c n^3 q_{\beta(v)}(n)$，在这些 $v=n^2$ 上达到 (4) 的指数。这一步将实际临界慢幂子列与质量窗配准；它未给出 $p_*$ 的新上界。[六面像点比较](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md) · [热微分与近临界磁化率](ym-propagator.md#温度带的两个边缘)

## 正密度的平面回返条件

先在 $|u|_\infty\le N$ 以临界包络求和。在外侧半径 $j$ 的平面壳上，$G_\beta(u,0)\le G_\beta(je_1)$；三维 $\ell^1$ 半径 $j$ 的壳有至少 $cj^2$ 点，关联均大于等于 $G_\beta(je_1)$。故对 $N\ge1$，

$$
 H\le C_\epsilon N^{2-p_*+\epsilon}+C v/N.
$$

令 $N=\lceil v^{1/(3-p_*+\epsilon)}\rceil$，得到

$$
 \liminf_{v\to\infty}\frac{\log(\sqrt v/H)}{\log v}
          \ge \gamma(p_*),\qquad
 \gamma(p)=\frac{p-1}{2(3-p)}.                                    \tag{5}
$$

令 $X,Y$ 为独立磁腿端点，律为 $G_\beta/v$，$e$ 为独立均匀最近邻步，$Z=X+e+Y$。两份电流分别取源 $(-X,0)$ 与 $(e,e+Y)$，$S$ 为两根在完整并图内分离。写 $B=H/v$、$C=\{Z_3=0\}$。由[真实温度的电流融合公式](massive-kinetic-clock.md)，$dH/dv=\Pr(C\mid S)$。定义

$$
 d(v)=\frac{d\log(\sqrt v/H)}{d\log v}
     =\frac12-\frac{\Pr(C\mid S)}{B}\le\frac12.                   \tag{6}
$$

积分 (6) 并用 (5)。对 $0<b<\gamma(p_*)$、任一固定 $v_0>1$，有

$$
 \liminf_{V\to\infty}\frac{1}{\log(V/v_0)}
    \int_{v_0}^V\mathbf1_{\{d(v)\ge b\}}\,d\log v
       \ge\frac{\gamma(p_*)-b}{1/2-b}.                            \tag{7}
$$

因为 $\gamma(6/5)=1/18$，取 $b=1/36$ 即得密度 $1/17$ 上的回返界。若 $p_*=3/2$，则 $\gamma=1/6$，回返率至多 $5B/12$ 的密度至少 $1/5$。这些结论容许 $\Pr(S)$ 随温度趋零。

## 两个独立磁端与分离比值

取 $t=e^{-E}$，$a=(1-t)/(1+t)$。上述易感率测度满足 $d\mu=d\rho/(va)$，故单腿法向坐标是几何律 $q_a(n)=a t^{|n|}$ 对 $\mu$ 的混合，$\mathbb E_\mu a=B$。令 $a,b$ 在此律下独立，$U=\Pr(C)$。同坐标回返与平移一步回返的几何级数分别为 $ab(1+ab)/(a+b)$ 与 $ab(1-ab)/(a+b)$。真实三维最近邻步有 $2/3$ 的概率平行于平面，故

$$
 U=\mathbb E\frac{ab(1+ab/3)}{a+b},\qquad
 d(v)=W(v)+\frac{U}{B}\left(1-\frac{\Pr(S\mid C)}{\Pr(S)}\right)-J_{\rm step}(v),
                                                                    \tag{8}
$$

其中 $W=\mathbb E[(a-b)^2/(a+b)]/(4B)$，$J_{\rm step}=\mathbb E[a^2b^2/(a+b)]/(3B)$。有 $0\le W\le1/2$、$0\le J_{\rm step}\le B/6$。后一界用 $a+b\ge2\sqrt{ab}$ 及 $a,b\le1$。原格红外界给 $H\le C\sqrt v$（在上述平面壳估计使用指数 $1$），所以格步项 $J_{\rm step}$ 按 $d\log v$ 可积，且 $U/B\le1/2+B/6$。

(7) 的温度上须有 $W\ge1/72$，或者 $\Pr(S\mid C)/\Pr(S)\le1-1/48$。这由 $b=1/36$、$J_{\rm step}\ge0$ 和 $U/B\le2/3$ 直接推出。第一项可从未筛选的原两点测量，第二项是同温度、有无回返标记的正分配函数比值。要推出非高斯，可在一列累计截止前把 (8) 的对数平均上界压到 $1/18$ 以下一个固定量。控制第二项需在分离事件上比较两种端点采样；控制第一项需估计真实磁转移的谱宽。

## 动量幂界的锐度

固定 $0<\eta<1$，考虑格点高斯协方差的正混合

$$
 F_m(k)=\int_0^1\frac{s^{\eta/2-1}\,ds}{m^2+s+4\sum_{j=1}^3\sin^2(k_j/2)}.
$$

每个组分都是最近邻格点高斯场，混合协方差保留坐标反射正性和立方对称。取 $s=m^2t$，得 $v_m=F_m(0)\asymp m^{-2+\eta}$。在轴向 $w\asymp1/v_m$ 有 $m^2\ll w$，同一换元给 $F_m(k)/v_m\asymp v_m^{-\eta/2}$。其零质量极限的轴向幂为 $1+\eta$，例如由最近邻热核表示 $s^{-1}$ 型 Green 核，再对质量积分，得到临界核的大距离阶 $r^{-1-\eta}$。振子总强度为 $\int_0^1s^{\eta/2-1}\,ds$，与 $m$ 无关。因此 (4) 的幂在这些具有固定动能总和的高斯协方差上可达。磁端的 Ising 分离比值或原自旋的低能振子强度下界，才会使这一对照失效。当前没有原模型超过 (4) 门槛的下界。
