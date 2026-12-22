# 临界动量协方差的相对角向误差与径向选择

固定题面中的三维最近邻临界无限自由态。令 $G(x)=\langle\sigma_0\sigma_x\rangle$，$g_c(p)$ 为其典范动量二点函数，$H(s)=g_c(se_1)$。动量范数未标下标时均为欧氏范数。下述结论包括经典振幅为零的情形。

$$
 \boxed{\quad
 \lim_{s\downarrow0}\ \sup_{\omega\in S^2}
 \left|\frac{g_c(s\omega)}{H(s)}-1\right|=0 .
 \quad}                                                        \tag{1}
$$

因此在同一尺度只需保留函数 $H$ 的径向变化。对共同光滑窗归一化，**全部协方差有唯一极限，当且仅当 $H$ 在零处正则变化**。本稿末尾把这个条件化成一个真实谱概率的方差收敛，并检验试图靠绝对可积性支付它的代价。

**来源补记（2026-12-07）。** 相邻单元此前已用同一轴谱证明全角绝对误差 $|\widehat G(k)-S_0(|k|^2)|\le C/|k|$。分别对球上的一点和轴端使用该界，结合 $H(1/R)\asymp\chi_R\gtrsim R^{4/3}$，即得本稿 (1) 的定量版本 $O(R^{-1/3})$。下文给出另一推导；本单元在此基础上识别了全部径向协方差与谱方差 $V$ 的收敛条件。另有较早的伸缩红外研究稿直接推出 $A_c=0$，其证明仍待独立复核。[原格定量角向比较，式 (1)](../../critical-3d-ising-lorentzian/work/spectral-binder-sum.md) · [伸缩红外估计](../../critical-3d-ising-lorentzian/work/stretched-infrared-bound.md)

## 已有端点与本稿的归一化

[主仓的动量原稿][mom] 已给出 $g_c(p)=\lim_{\beta\uparrow\beta_c}g_\beta(p)$ 对每个非零动量存在，包括坐标面。其 $H(s)=S_c(2(1-\cos s))$，$S_c$ 是正 Stieltjes 函数且 $S_c(0+)=\infty$。该稿还给出 $|x|G(x)\to A_c\ge0$；[经典场极限][classic] 已证明 $R^{-5/2}\sum f(x/R)\sigma_x$ 在全部实尺度收敛到协方差 $A_c/|x|$ 的高斯场。$A_c>0$ 时，除以固定窗的标准差已经得到本单元要求的唯一场律。$A_c=0$ 时，经典归一化给出零场，题面归一化仍保持单位窗方差。(1) 以实际 $H(s)$ 作分母，特别适用于后一分支。这里采用主仓端点定理作为输入。

## 把任意尺度的径向轴剖面接回原协方差

记 $R=1/a,\ \chi_R=\sum_{|x|_\infty\le R}G(x)$。ADC 的坐标单调性、轴上 $s^2H(s)$ 非减、傅里叶比较及红外界，先用于次临界模型，再用上述逐点热极限。这给出原点固定小邻域内
$$
 H(\|p\|_1)-C\le g_c(p)\le H(\|p\|_\infty).
                                                               \tag{2}
$$
$H$ 非增，$\log H$ 对 $\log s$ 的斜率在 $[-2,0]$。远离原点的 $g_c$ 一致有界。[ADC 命题 5.4、推论 5.5 及定理 5.6 的证明][adc]

先说明 $\chi_R\asymp H(1/R)$。ADC (5.27)–(5.28) 把 $\chi_R$ 与 $\sum G(x)e^{-|x|^2/R^2}$ 比到常数。对离散高斯作 Poisson 求和，该和等于一个常数乘以 $R^3$ 乘动量高斯与 $g_c$ 的积分，含周期像。零元胞内令 $k=Rp$。在小动量区，(2) 给出可积高斯权下的上盖
$$
 g_c(k/R)/H(1/R)\le \max(1,\|k\|_\infty^{-2}).
$$
积分的下界只取 $1/2\le\|k\|_1\le1$，比值至少 $1-C/H(1/R)$。其余原点外动量由红外界控制，非主高斯像指数小。由此得到所需比较。特别地，除以 $H(1/R)$ 与除以 $\chi_R$ 的测度紧性相同。

给任意 $R_j\to\infty$，令
$$
 h_j(r)=H(r/R_j)/H(1/R_j),\qquad F_j(k)=g_c(k/R_j)/H(1/R_j).
$$
正函数 $h_j$ 可在 $0<r<\infty$ 局部一致抽取极限 $h$，且 $h(1)=1$。测度 $\sum_x G(x)\delta_{x/R_j}/H(1/R_j)$ 在缓增分布中子列紧，任一极限径向。这用的是[任意实格距协方差切线的径向性][rad]和上面的标量比较。其傅里叶变换在每个固定紧集上恰为 $F_j(k)\,dk$ 在相同傅里叶约定下的弱极限。通过格上指数作分布变换可得周期密度 $F_j$，而每个固定紧集最终位于中心元胞。原点附近的一致上盖 $C|k|^{-2}$ 在三维可积，故无额外的动量原点原子。

设径向弱极限密度为 $F(|k|)$。用非负测试将 (2) 传到极限，得
$$
 h(\|k\|_1)\le F(|k|)\le h(\|k\|_\infty)\quad\text{a.e.}
$$
对几乎每个半径 $r>0$，该式在球上几乎处处成立。取其中趋向坐标轴的一列方向，连续性给 $F(r)=h(r)$。这个识别只用附近正测度的方向。

## 在整个动量球面上的一致性

[隔离壳原稿][orth] 已在坐标面外证明子列局部一致收敛；这里保留其内部步骤并补上坐标面、与原格轴读数之间的相对误差。在开正卦限的任一紧集上，$F_j$ 逐坐标非增，弱极限 $h(|k|)$ 连续，故收敛局部一致。具体地，对任意 $k_j\to k$ 用 $k$ 两侧的两个小矩形平均夹住 $F_j(k_j)$，先取 $j$ 的极限，再将矩形缩至 $k$。

还需处理趋近坐标面的方向。利用立方对称性，令 $k_j\ge0$ 逐坐标成立，位于固定环带 $a_0\le|k_j|\le b_0$；抽取 $k_j\to k$。增加所有坐标 $\epsilon>0$ 给下界 $F_j(k_j)\ge F_j(k_j+\epsilon{\bf1})$。为给上界，选 $k_j$ 最大的坐标作为供给坐标。对每个小于 $\epsilon$ 的其余坐标，从供给坐标移 $\epsilon$ 给它，得到 $k'_j$。取 $\epsilon<a_0/(10\sqrt3)$，两次以内的操作均保持所调整的两坐标从不平衡向平均移动，不越过相等点。新点的全部坐标至少为 $\epsilon$，且 $|k'_j-k_j|\le 3\epsilon$。

在实际动量上，每次调整量为 $\epsilon/R_j$。ADC 命题 5.4(iii) 在两坐标之和固定时，使修正密度 $g(p)+g(p+\pi(e_i+e_l))$ 随此均衡操作非减。移位项远离原点，由红外界至多为常数。逐点热极限允许在坐标面也采用此比较。因此
$$
 F_j(k_j)\le F_j(k'_j)+2C/H(1/R_j).
$$
在内侧紧集应用已证局部一致收敛，再让 $\epsilon\downarrow0$。两界均给 $F_j(k_j)\to h(|k|)$。由于 $h_j(|k_j|)$ 有同一极限且在固定环带上一致离零，任意原尺度序列均满足 (1)。无须任何径向比值已收敛的先验。特别地，固定方向上 $\log[g_c(s\omega)/H(s)]$ 在任意两个晚尺度间的端点差一致趋零。

对所有坐标都离零的方向，还可对角向误差求一次导数。在这样的紧环带内，$F_j$ 逐坐标的二阶导数一致有界。固定其它动量，次临界密度作为 $u=2(1-\cos p_i)$ 的函数为正 Stieltjes 型，满足 $|u^m D^m S|\le m!S$（$m=1,2$）。取逐点热极限保持局部正 Stieltjes 表示，方法是将表示测度在一个正参考值处加权后弱抽取，包括无穷远常数项。换回 $k_i=R_jp_i$ 时在紧集只付 $C/|k_i|$、$C/|k_i|^2$。同样的二阶界适用于 $h_j(|k|)$。应用一步中心差商估计于本已一致趋零的差，得到
$$
 \sup_{k\in K}|\partial_{k_i}(F_j(k)-h_j(|k|))|\longrightarrow0
$$
对任一不碰坐标面的紧集 $K$ 成立。此处只控制角向替换的导数，径向斜率可以随尺度改变。

## 协方差唯一性的精确一维条件

用 $\widehat f(k)=\int e^{-ikx}f(x)\,dx$。沿上述 $h_j\to h$ 的任一序列，题面归一化协方差的极限为
$$
 Q_h(f,g)=
 \frac{\int \overline{\widehat f(k)}\,\widehat g(k)\,h(|k|)\,dk}
      {\int |\widehat\psi(k)|^2 h(|k|)\,dk}.                          \tag{3}
$$
格上测试的离散傅里叶变换经 Poisson 公式在中心元胞趋于 $\widehat f$；在该胞可用任意固定快速下降幂控制周期像之和。小动量使用前述可积上盖，原点固定邻域以外用红外界和测试尾界。取 $f=g=\psi$ 时分母为正。故所有 Schwartz 配对沿同一列通过。反向，(3) 的协方差确定径向谱密度到一个常数，连续性与 $h(1)=1$ 确定这个常数。由是，协方差唯一当且仅当所有 $h_j$ 趋同。唯一比值极限满足连续乘法律，必为 $r^{-p}$。反之正则变化即给 (3)。只要 $H(2s)/H(s)$ 与 $H(3s)/H(s)$ 沿全部实 $s\downarrow0$ 各有极限，便可在 $2^m3^n$ 上迭代，并由对数等连续性补上整个正实轴。此处的两个比值也可据此作为充要条件。

在此分支，$\chi_R\asymp H(1/R)$、滑动红外界及临界泡图发散给 $3/2\le p\le2$。下界可由 MMS 的 $G(x)\le C\chi_{|x|_\infty}/|x|_\infty^3$ 验证；若 $p<3/2$，取 $p<p'<3/2$ 并按壳平方求和即矛盾。[临界泡图发散，定理 1.8][bubble] 场的磁标度维数相应为 $(3-p)/2$（这里只断言二点标度）。$p=2$ 的齐次协方差由[库仑切线刚性][coul]选择完整高斯场；此结论也允许 $s^2H(s)\to0$。内部指数仍须选择高阶源响应。

## 一个有界谱方差与真正的未付项

写 $u=2(1-\cos s)$，采用[典范轴谱表示][mom]
$$
 S(u)=d+\int_{[0,\infty)}(u+y)^{-1}\rho(dy).
$$
将 $(u+y)^{-1}\rho(dy)/S(u)$ 推到 $z=u/(u+y)\in[0,1]$，再把 $d/S(u)$ 放在 $z=0$，得概率 $P_u$。令 $t=-\frac12\log u,\ \alpha(t)=2E_u z,\ V(t)=\operatorname{Var}_u z$。直接微分被积函数与概率归一化，得到
$$
 \partial_t\log S=\alpha,\qquad
 \alpha'=8V-\alpha(2-\alpha),\qquad 0\le\alpha\le2.                 \tag{4}
$$
**只要 $V(t)$ 有极限，协方差即唯一。** 若 $V\to v$ 而 $\liminf\alpha<\limsup\alpha$，在两者之间选一个不是 $8v-x(2-x)$ 零点的水平。式 (4) 使晚时刻在该水平附近的穿越只能有一个方向，与两个不同聚点矛盾。故 $\alpha\to p$，其导数依据 (4) 有极限，因 $\alpha$ 有限收敛，该极限为零。积分第一式给 $H$ 的正则变化。

反向若指数为 $p$，对每个 $c>0$ 有
$$
 E_u\big[(1+(c-1)z)^{-1}\big]=S(cu)/S(u)\longrightarrow c^{-p/2}.
$$
在 $c=1$ 附近展开可唯一确定 $[0,1]$ 上的概率（对任一弱子列极限作展开）。当 $0<p<2$ 它为 $\mathrm{Beta}(p/2,1-p/2)$，由 Beta 积分或其矩验证；当 $p=2$ 它为 $\delta_1$。因此 $V(t)\to p(2-p)/8$。这给出不预设指数的必要充分条件。

零留数分支上可对一个自然的绝对收敛尝试作原模型检验。由 $S(u)\to\infty,\ uS(u)\to0$，有 $\int^\infty\alpha\,dt=\int^\infty(2-\alpha)\,dt=\infty$。倘若 $\int^\infty V\,dt<\infty$，积分 (4) 和 $\alpha$ 有界给 $\int^\infty\alpha(2-\alpha)\,dt<\infty$。(4) 给有界导数，故后一非负被积函数一致连续且趋零。连续性迫使 $\alpha\to0$ 或 $\alpha\to2$，分别与前述两个发散积分之一矛盾。遂有
$$
 A_c=0\quad\Longrightarrow\quad\int^\infty V(t)\,dt=\infty .
$$
这个发散与 $V$ 自身收敛相容。原尺度上须控制的是 (4) 中两项的平衡或谱方差的晚时刻振荡。所有角向误差已在 (1) 中消去，尚缺对这个一维量的选择，以及一般情形的高阶场律选择。

## 谱宽如何限制真实场律

(4) 还给出无需猜测指数的单尺度后果。若沿一列 $V(t_j)\to0$，抽取后 $P_{u_j}\to\delta_b,\ 0\le b\le1$。上一节的变换给 $h(r)=[1+b(r^2-1)]^{-1}$；将 $s_j$ 取为 $2(1-\cos s_j)=u_j$ 的正解，$2(1-\cos(rs_j))/u_j\to r^2$，在紧半径区间可直接替换。由 (3)，$b=0$ 给白噪声协方差，$b=1$ 给库仑协方差，$0<b<1$ 给质量 $m=\sqrt{(1-b)/b}$ 的单个 Yukawa 协方差。三者在实际切线类内均确定完整高斯场。白噪声情形用[纯接触判据][white]。单质量情形的论证为：对严格半空间测试 $f$，$\Phi((-\Delta+m^2)f)$ 的单场 OS 范数为零，因为 Yukawa 核的源点不在反射的两个支撑之间。由 OS Schwarz 及分离点解析性，连通四点在每个磁腿上于互异构形满足齐次 $(-\Delta+m^2)U_4=0$。临近任一其余端点，用不把这两个端点配在一起的 Ising 最小配对上界，得 $U_4$ 有界。截去半径 $\epsilon$ 的小球，作用在光滑测试截断上的二阶误差积分为 $O(\epsilon)$，可消去孤立点。整个空间的有界解在 $m>0$ 时由傅里叶变换为零；$m=0$ 时再用远端衰减。无接触的 Wick 配对上盖排除四点对角面质量，再用[修正的全阶高斯判据][repair]。所以在任何与这些高斯律分开的场律紧集附近，实际径向谱宽有严格正的下限。判别 $V(t_j)\to0$ 可允许有质量的子列，全尺度 $V(t)\to0$ 则由 $p\ge3/2$ 及 (4) 只选库仑场。

最后令 $B(t)=S(e^{-2t})$。从 (4) 可直接求出
$$
 \frac{d}{dt}\frac{2-\alpha(t)}{B(t)}=-\frac{8V(t)}{B(t)},\qquad
 2-\alpha(t)=8B(t)\int_t^\infty\frac{V(w)}{B(w)}\,dw .             \tag{5}
$$
无穷端边界由 $B\to\infty$ 与 $0\le\alpha\le2$ 支付。因此只有带 $B(t)/B(w)$ 权重的未来谱宽才直接给当前的库仑斜率缺口。一般候选 $p\in[3/2,2]$ 也有精确式，令 $v_p=p(2-p)/8$，则
$$
 \alpha(t)-p=-8\int_t^\infty
   \frac{B(t)}{B(w)}e^{(2-p)(w-t)}[V(w)-v_p]\,dw.                 \tag{6}
$$
将 (4) 写成 $(\alpha-p)'=(\alpha+p-2)(\alpha-p)+8(V-v_p)$，用积分因子即得。因 $B(w)\asymp\chi_{\lfloor e^w\rfloor}\gtrsim e^{4w/3}$（[原格全尺度下界][growth]），无穷边界消失且积分在每一固定 $t$ 绝对收敛。当前仍缺随 $t\to\infty$ 的统一小性，这一点即使核对每个固定 $t$ 可积也不能推出。

## 与已有非高斯条件定理的交点

先只用二点输入。若 $\limsup V<3/32$，可取 $\eta>0,\ \delta>0$ 使晚时刻 $\alpha\in[1,3/2+\eta]$ 时由 (4) 有 $\alpha'\le-\delta$。若任意晚时刻仍有 $\alpha\le3/2+\eta$，它至迟在有限时间内低于一，并且不能向上穿过一。这与泡图给出的 $\limsup_{t\to\infty}t^{-1}\log B(t)\ge3/2$ 矛盾。故最终 $\alpha>3/2+\eta$，从而在一切晚尺度上 $B(t+w)/B(t)\ge e^{(3/2+\eta)w}$。用 $\chi_R\asymp B(\log R)$（以 $s$ 或 $\sqrt u$ 作动量只付有界因子），取足够大的固定二幂 $K$，便有
$$
 \liminf_{R\to\infty}\chi_{KR}/\chi_R>K^{3/2}.                    \tag{7}
$$

[相邻单元的一倍率定理][four] 主张 (7) 能推出实际磁场有非高斯子列，其[状态页][fourstatus]标示尚待独立复核。若采用此项输入，则全高斯反设迫使 $\limsup V\ge3/32$。若二点极限同时唯一，则 $V$ 收敛且 $p\in[3/2,2]$，公式 (4) 只允许 $p=3/2,\ \Delta=3/4$ 这一全高斯分支。相同依赖下，$A_c>0$ 所要求的全高斯、$p=2$ 组合也被排除。这里结论的证明地位继承 (7) 到非高斯子列的那一步；(1)–(7) 的二点推导和单质量识别均未使用它。

[orth]: https://github.com/TheorySwampland/ising-model-cache/blob/3638886d25ef687528511aab3326a6f659dd9d23/research/critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md
[four]: https://github.com/TheorySwampland/ising-model-cache/blob/3638886d25ef687528511aab3326a6f659dd9d23/research/critical-3d-ising-lorentzian/work/stieltjes-four-leg-growth.md
[fourstatus]: https://github.com/TheorySwampland/ising-model-cache/blob/3638886d25ef687528511aab3326a6f659dd9d23/research/critical-3d-ising-lorentzian/output/status.md

[white]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-white-noise-criterion.md
[repair]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md
[growth]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md

[mom]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md
[classic]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md
[rad]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md
[coul]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md
[adc]: https://arxiv.org/html/1912.07973v4#S5.SS3
[bubble]: https://arxiv.org/html/2404.05700v2#S1.Thmtheorem8
