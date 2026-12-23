# 均匀外场的线性区与临界四点

取原三维最近邻无限自由态，记 $t=\beta_c-\beta\ge0$，$h\ge0$ 为直接进入 Gibbs 指数的均匀磁场。记磁化为 $m(t,h)$，$\chi(t,h)=\partial_hm(t,h)$，$\Pi(t,h)=p_\beta(h)-p_\beta(0)$。在 $t>0$ 时写

$$
 G(x)=\langle\sigma_0\sigma_x\rangle_{\beta,0},\quad
 \chi_0=\sum_xG(x),\quad B=\sum_xG(x)^2,\quad
 D=-\sum_{x,y,z}U_{4,\beta,0}(0,x,y,z).
$$

在全部充分小的 $t>0$ 上有以下无条件界。$h_{1/2}(t)$ 是 $m(t,h)/(h\chi_0)$ 首次降至 $1/2$ 的**正实场**。

$$
 \frac{c}{B^3}\ \le\ \frac{D}{\chi_0^4}\ \le\ \frac{C}{1+\log B},
 \qquad
 c\sqrt{1+\log B}\ \le\ h_{1/2}(t)\chi_0^{3/2}
                 \ \le\ C B^{3/2}.                                      \tag{1}
$$

特别地，在 $t\downarrow0$、$h^2\chi_0^3=o(1+\log B)$ 的整个范围，有

$$
 \frac{m(t,h)}{h\chi_0}\longrightarrow1,\qquad
 \frac{\chi(t,h)}{\chi_0}\longrightarrow1,\qquad
 \frac{2\Pi(t,h)}{h^2\chi_0}\longrightarrow1 .                          \tag{2}
$$

真实零场 $B$ 趋无穷。因此即使 $h\chi_0^{3/2}$ 趋于无穷，(2) 仍可成立。升温到精确临界后，对每个充分小的 $h>0$ 都有 $m(0,h)\ge c h^{1/3}[\log\log(1/h)]^{1/3}$ 和 $\Pi(0,h)\ge c h^{4/3}[\log\log(1/h)]^{1/3}$。下文还把同一个 $h_{1/2}$ 转成固定临界磁化块的四点下界，并分别计算 $p_*=3/2$ 与正 Coulomb 振幅两支受到的约束。[此前的亚临界平方和下界及临界等温线的对数平均](marginal-bubble-response.md)

## 自由端点的加权共同访问

标准换源和单侧增广给

$$
 \frac{D}{2\chi_0^4}\ \le\ {\mathbb E}_4\frac1{|T_4|}.                   \tag{3}
$$

这里先独立取 $a,b,c,d$，每个端点的分布均为 $G(v)/\chi_0$。由根 $0$ 到四端各取一份原有源电流。同组 $0a,0b$ 的并图根簇与同组 $0c,0d$ 的并图根簇之交为 $T_4$。具体来说，零场真实四端接通率由两份分别加独立无源电流后的磁腿相交率上盖。将相交指示写成 $\sum_{u\in T}|T|^{-1}$，逐 $u$ 换源得到 $\prod_{i=1}^4G(u-x_i)$ 乘以该根的四份电流期望。在 $x_1=0$ 固定时，对 $u,x_2,x_3,x_4$ 求和正好把四个相对端点变为独立的 $G/\chi_0$。亚临界树图的绝对和至多 $2\chi_0^4$，求和可先截断后用非负收敛。重复标记也服从换源公式。[原图的根切换和交集倒数](bubble-weighted-intersection.md) · [Aizenman–Duminil-Copin，式 (3.11)–(3.14) 及推论 A.2](https://arxiv.org/html/1912.07973v4#S3.SS2)

取一个 $G/\chi_0$ 端点 $a$，将 $0a$ 电流加一份独立真空，记根簇为 $K$。将固定端点的一访和两访公式对 $a$ 求和，得

$$
 {\mathbb P}(v\in K)=G(v),\qquad
 {\mathbb P}(v,w\in K)\le G(v-w)\,[G(v)+G(w)] .                        \tag{4}
$$

首式中 $\sum_a G(v-a)=\chi_0$，次式中两种访问次序各自的最后一腿也恰好求和为 $\chi_0$。这个平均对任意位置都准确。[原电流的多访公式，命题 A.3](https://arxiv.org/html/1912.07973v4#A1.SS2)

令 $B_r=\sum_{|v|_\infty\le r}G(v)^2$，在 $0<|v|\le M$ 放权 $W_v=1/B_{|v|}$，其余权为零。在两次独立上述试验 $K,K'$ 的交集上置 $X=\sum_{v\in K\cap K'} W_v$。令 $\Theta_M=\sum_{r=1}^M(B_r-B_{r-1})/B_r$。由 (4)，$EX=\Theta_M$，且

$$
       \operatorname{Var} X\le C(1+\Theta_M),\qquad
       1+\Theta_M\asymp1+\log B_M.                                    \tag{5}
$$

说明已有加权方差推导在此处的温度和端点范围。两访上盖正好为 $G(v-w)^2[G(v)+G(w)]^2$。MMS 与滑动红外在 $\beta_c/2\le\beta\le\beta_c$ 一致给 $B_r-B_{r-1}\le C B_{r-1}/r$、$B_j/B_s\le C j/s$。后式由 $q(j)\le C\sqrt{B_s}/(\sqrt{s}\,j)$ 对 $j\ge s$ 逐壳求和。故等半径数量级的配对总和为 $O(\Theta_M)$。在 $|w|>2|v|$ 的首项 $G(v)^2G(v-w)^2$ 中，将 $w$ 平移为 $w-v$ 时，权差至多给每行 $O(1)$，正反次序留下的主项系数为一，总计 $\Theta_M^2+O(1+\Theta_M)$。这一范围剩下的 $G(w)^2$ 项及 $2G(v)G(w)$ 项仍只花 $O(1+\Theta_M)$，分别用 $\sum_{|v|\le s}B_{|v|}^{-1}\le C s^3/B_s$ 与 $\sum_{|v|\le s}G(v)/B_{|v|}\le C s^{3/2}/\sqrt{B_s}$ 作二幂求和。这就是已给证明的各项，(4) 使其中的远端比率误差为零。全部估计允许半径越过亚临界锐长度。[完整逐项计算，式 (3)–(4)](bubble-weighted-intersection.md) · [滑动红外的温度范围，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)

对任意 $\lambda>0$，独立以概率 $1-e^{-\lambda W_v}$ 标记各点，再对这张确定标记表用原电流推论 A.2 的命中比较。于是
$E_4\exp(-\lambda\sum_{v\in T_4}W_v)\le E\exp(-\lambda X)$。由于根总在 $T_4$ 且权为零，积分 $e^{-\lambda}d\lambda$ 后有 $E_4|T_4|^{-1}\le E(1+X)^{-1}$。由 (5) 在 $X<\Theta_M/2$ 用 Chebyshev，其余直接取倒数，得上界 $C/(1+\log B_M)$。现在令 $M\to\infty$，(3) 给 (1) 的 $D$ 上界。固定 $\beta<\beta_c$ 时 $B<\infty$，随后才令 $\beta\uparrow\beta_c$。[命中比较，式 (A.5)](https://arxiv.org/html/1912.07973v4#A1.SS1)

## 实场响应的两侧

把外部读出取为 $\sigma_0$，施场源先取为有限盒中的全自旋和。混合 Lee–Yang 的正谱估计给 $m(t,h)\ge h\chi_0/(1+h^2D/(6\chi_0))$。具体地，盒源与根的二点和趋于 $\chi_0$，盒内三标记的负四点和由 $D$ 上盖，真正均匀正场由 GKS 支配此局部场。GHS 给另一侧 $m(t,h)\le h\chi_0$。以 $s=h^2\chi_0^3/(1+\log B)$ 记，两者给 $1-Cs\le m/(h\chi_0)\le1$。GHS 凹性再给 $\chi(t,h)\ge [m(t,2h)-m(t,h)]/h\ge(1-C's)\chi_0$。从零到 $h$ 积分同一磁化界得 (2) 的压强估计。场使每一截断二点降低，故 (2) 还给按 $G^T_{\beta,h}(x)/\chi(t,h)$ 抽样的端点律与原 $G(x)/\chi_0$ 律的全变差距离 $O(s)$。[混合实场估计，MR1–MR3](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) · [GHS 原不等式](https://doi.org/10.1063/1.1665211)

同一正谱还给 $0\le-\partial_h\chi(t,h)\le hD\le C h\chi_0^4/(1+\log B)$，适用于所有 $h>0$。在任意有限铁磁图的混合响应表示里，每一正质量的核为 $2h/(\alpha^2+h^2)$，其负二阶导数至多 $12h/\alpha^4$。积分 $12/\alpha^4$ 正是对应的零场负四点和。先对有限盒源取自由耗尽，再扩大施场盒，其局部磁化趋于真正均匀场磁化。二阶导数的不等式可先对非负光滑紧支撑测试积分两次传递，最后用正场解析性。这给 (2) 中磁化率损失的直接上界 $h^2D/2$。[混合正谱与四阶系数，MR11–MR12](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

$m(t,h)/h$ 连续、非增，从 $\chi_0$ 降至零。其首次减半处必有 $h_{1/2}^2\ge 6\chi_0/D$，给出 (1) 的场强下界。为得上界，在 $0<h\le h_{1/2}$ 用 $m\ge h\chi_0/2$。三维红外在半径 $\sqrt{\chi_0}$ 内外求和，给 $B\le C\sqrt{\chi_0}$，所以 $\tanh(h)B/m\le 2B/\chi_0=o(1)$。又 $h_{1/2}\le 2/\chi_0\to0$。Aizenman–Fernández 的 (5.33) 在该整段给

$$
     -\partial_h\chi(t,h)\ge c\, h\,\chi(t,h)^4/B^3 .
$$

积分 $\partial_h(\chi^{-3})$ 给 $\chi(t,h)\le C B h^{-2/3}$，再积分给 $m(t,h)\le C B h^{1/3}$。取减半点得到 (1)。同一微分式在固定 $t>0$ 令 $h\downarrow0$，用亚临界零场的磁压强导数与绝对可和的截断矩，得 $D/\chi_0^4\ge c/B^3$。这是 (1) 的另一端。论文中的 bubble 始终是该温度下的**零场**平方和。[Aizenman–Fernández，式 (1.15)、(2.2)–(2.4)、(5.33)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

## 全部小场的临界等温线

对每个充分小的 $h>0$，按真实亚临界易感率选 $t_h$ 使 $\chi(t_h,0)=h^{-2/3}$，令 $J(h)=1+\log B(\beta_c-t_h)$，这里自变量写为逆温的 $B(\beta)=\sum_x G_{\beta,0}(x)^2$。亚临界易感率连续、单调，趋临界时发散。于是对于全部 $t\ge0$ 充分小、$h>0$ 充分小，有

$$
 \frac{m(t,h)}h\ \ge\
 c\min\{\chi(t,0),\,h^{-2/3}J(h)^{1/3}\},\qquad
 J(h)\ge c'\log\log(1/h).                                                \tag{5a}
$$

确实，设 $Y=h^{-2/3}J(h)^{1/3}$。若 $\chi(t,0)\le h^{-2/3}$，则 $h^2\chi(t,0)^3\le1$。若 $h^{-2/3}\le\chi(t,0)\le Y$，由温度单调，$1+\log B(\beta_c-t)\ge J(h)$，故 $h^2\chi(t,0)^3\le1+\log B(\beta_c-t)$。两个情形都可在 (1) 的有理磁化下界中保留固定比例的 $h\chi(t,0)$。最后若 $\chi(t,0)>Y$，先在 $\chi=Y$ 的较小逆温取得同一磁化下界，再用 GKS。临界自由态可取 $t=0$，此时 $\chi(0,0)=\infty$。已有 $\chi(t_h,0)\le C t_h^{-2}$ 给 $t_h\le C' h^{1/3}$，且冷侧 $B(\beta_c-t_h)/\log(1/t_h)\to\infty$，得 (5a) 的最后一项。[两项零场不等式及其温度约定](marginal-bubble-response.md)

取 $t=0$ 即得开头的临界磁化和压强逐点下界。另令 $H_t(v)$ 为 $m(t,h)=v$ 的逆等温线。由 (5a) 及 $v\ge\tanh h$，对小 $t,v$ 一致有 $H_t(v)\le C[v/\chi(t,0)+v^3/\log\log(1/v)]$。GHS 使逆等温线凸，由 $H_t'(v)\le H_t(2v)/v$ 还得到

$$
 \chi(t,h)\ \ge\ c\min\!\left\{\chi(t,0),
                  \frac{\log\log(1/m(t,h))}{m(t,h)^2}\right\}.           \tag{5b}
$$

与两根真实电流给出的 $t\chi(t,0)\to\infty$ 合用，(5a)、(5b) 在 $t,h\to0$、$h>0$ 的整个两参数范围给

$$
 \frac{m(t,h)}{\min\{h/t,h^{1/3}\}}\longrightarrow\infty,\qquad
 \frac{\Pi(t,h)}{\min\{h^2/t,h^{4/3}\}}\longrightarrow\infty,\qquad
 \chi(t,h)[t+m(t,h)^2]\longrightarrow\infty .                           \tag{5c}
$$

在 $t=0$ 将正数除以零视作无穷。对 $t>0$，第一式的比至少为 $c\min\{t\chi(t,0),J(h)^{1/3}\}$。第三式取 (5b) 的倒数即可。特别在 $h=\lambda t^{3/2}$、$\lambda>0$ 固定时，$m(t,h)/\sqrt t$ 和 $\Pi(t,h)/t^2$ 都趋于无穷。[近根电流与温度轴，式 (2)](current-ergodic-intersection.md)

若 $X$ 按正场截断二点 $G^T_{\beta,h}(x)/\chi(t,h)$ 抽样，GHS 和三维红外给半径 $r$ 内的未归一权和至多 $Cr^2$。在联合极限中，$[t+m(t,h)^2]^{-1/2}$ 的所有固定倍数都只取得消失的端点概率。在精确临界线上，(5b) 更给 $\mathbb P(|X|\le a/m(0,h))\le C a^2/\log\log(1/m(0,h))\to0$，对每个固定 $a>0$ 成立。

## 一个固定临界块的四点判据

保留上节的 $h_{1/2}(t)$。取最小整数 $\ell(t)$ 使 $\sum_{|x|_\infty\le\ell}G(x)\ge0.9\chi_0$。取一个固定的 $0\le f\le1$ 光滑立方体探针，支撑于 $[-1,1]^3$，在只缩小足够小的固定比例的内立方体等于一。取预先固定的大 $K$ 和 $R=\lceil K\ell(t)\rceil$。令 $S=\sum_x f(x/R)\sigma_x$，$W=\sum_x f(x/R)$，$V_t=E_{\beta,0}S^2$，$V_c=E_{\beta_c,0}S^2$，记 $\chi_{c,R}=\sum_{|x|\le R}G_{\beta_c,0}(x)$。则

$$
 \frac{-\kappa_{4,\beta_c,0}(S)}{V_c^2}
 \ \ge\ c\,\frac{\chi_0}
                    {h_{1/2}(t)^2 R^3\chi_{c,R}^{\,2}} .                \tag{6}
$$

事实上，从探针平台的各面再向内退 $\ell$，剩余格点数可预先取到至少 $0.85W$，每个这种点的 $\ell$ 邻域都在平台内。因此 $V_t/W\ge(0.85)(0.9)\chi_0\ge 3\chi_0/4$，$W\asymp R^3$，且 $V_c\le C W\chi_{c,R}$。这里 $\ell\to\infty$ 由 $\chi_0\to\infty$ 给出。仅在 $f$ 上施加 $h$ 得到的 $S$ 均值至多为 $Wm(t,h)$。有限实场 Lee–Yang 下界给

$$
 -\kappa_{4,\beta,0}(S)
 \ \ge\ \frac{6V_t}{h^2}
       \left(\frac{hV_t}{Wm(t,h)}-1\right)_+ .
$$

在 $h=h_{1/2}(t)$ 括号至少为 $1/2$。零场负四点核关于铁磁耦合逐点单调，故临界负四点至少为同一 $R$ 的亚临界值，即得 (6)。该单调性只用两副本四态钟的四阶恒等式。[第四阶的时钟单调性，式 (10)–(13)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/local-magnetic-response.md#the-fourth-only-coupling-sign-and-its-source-boundary)

因此只要存在一列 $t\downarrow0$ 使 $h_{1/2}(t)^2R^3\chi_{c,R}^2/\chi_0$ 有界，同一个固定 $f$ 就有尺度无关的归一化负四点。对题面指定的非负归一化探针和上述平台块，方差均与 $R^3\chi_{c,R}$ 在固定倍数内。由原场紧性和同列矩收敛，(6) 随后给一个非高斯子列。判据中的 $\chi_0,\ell,h_{1/2}$ 均是实际亚临界量，$\chi_{c,R}$ 是原临界二点量。[原场与矩收敛的适用次序](../input/problem.md)

## 上端点的正场尺度

设 $p_*=\liminf_{n\to\infty}[-\log G_{\beta_c,0}(ne_1)]/\log n=3/2$。早先已得 $\chi_0=t^{-1+o(1)}$、$B=t^{-o(1)}$、零场锐长度 $L=t^{-2/3+o(1)}$、临界磁化 $m(0,h)=h^{1/3+o(1)}$。在两参数 $t,h\to0$、$h>0$ 中，令 $u=\max(t,h^{2/3})$，则

$$
 \chi(t,h)=u^{-1+o(1)},\qquad
 \frac{m(t,h)}h=u^{-1+o(1)},\qquad
 \frac{\Pi(t,h)}{h^2}=u^{-1+o(1)} .                                   \tag{7}
$$

上界由 $\chi(t,h)\le m(t,h)/h\le\min\{\chi_0,m(0,h)/h\}$ 给出，$t=0$ 时略去第一项。为得下界，固定 $0<\delta<1/3$，取 $r=\lfloor u^{-2/3+\delta}\rfloor$。令 $\eta>0$ 充分小于 $\delta$。在半径 $r$ 内，亚临界点态下界与临界包络给 $G(x)\ge c_\eta r^{-3/2-\eta}$，因为 $r\le c L$。而 $m(t,h)^2\le C_\eta u^{1-3\eta}=o(r^{-3/2-\eta})$。GKS 保证 $G^T_{\beta,h}(x)\ge G(x)-m(t,h)^2$，故 $\chi(t,h)\ge c_\eta r^{3/2-\eta}$。令 $\delta\downarrow0$ 即得二点响应与磁化下界，压强则用 GHS 的 $hm/2\le\Pi\le hm$。[端点两轴估计与锐长度内点态界，式 (1)、(4)、(6)](critical-field-alternative.md)

联合 (1) 得 $h_{1/2}(t)=t^{3/2+o(1)}$、$D=t^{-4+o(1)}$。同样 $\ell(t)=t^{-2/3+o(1)}$。下界用 $\chi_{c,r}\le C_\eta r^{3/2+\eta}$，上界在 $C L\log(2+L)$ 之外迭代锐长度的 Simon–Lieb 界，使剩余二点和至多为一。[锐长度的指数迭代](https://arxiv.org/html/2404.05700v2#S1.SS1)

在 $h=\lambda t^{3/2}$、$\lambda$ 属于 $(0,\infty)$ 的固定紧区间时，(7) 再给 $\tanh(h)B/m=o(1)$。Aizenman–Fernández 的 (5.32)、(5.33) 以 $C m^4/h^3$ 和 $c h\chi(t,h)^4/B^3$ 从两侧夹住真实齐次三阶压强导数的绝对值，故 $-\partial_h\chi(t,\lambda t^{3/2})=t^{-5/2+o(1)}$。它是负连通三点对两个位置的求和，第三个位置固定在原点。代入 (6) 的无量纲分母只得到 $t^{o(1)}$，仍容许它趋于无穷。[GHS 三点和与两侧微分不等式，式 (5.32)–(5.34)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

## 正 Coulomb 振幅的齐次必要条件

若真实 $R^{-5/2}$ 规范的 Coulomb 振幅 $A_c>0$，则在 $t,h\to0$、$h>0$ 的任意路径上有

$$
 \frac{m(t,h)}{\min\{h/t,h^{1/5}\}}\longrightarrow\infty,\qquad
 \frac{\Pi(t,h)}{\min\{h^2/t,h^{6/5}\}}\longrightarrow\infty,\qquad
 \chi(t,h)\,[t+m(t,h)^4]\longrightarrow\infty .                       \tag{8}
$$

在 $t=0$ 将含 $1/t$ 的正量视作无穷。证明所用的零场输入是在 $0\le tR^2\le\Lambda$ 的**真实齐次**自由态中，对任意预先固定的有限 $\Lambda$，$X_R=R^{-5/2}\sum_x f(x/R)\sigma_x$ 的方差及全部矩趋于同一非退化 Coulomb 高斯值。[正 Coulomb 振幅下的齐次降温定理](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/homogeneous-thermal-window.md)

取固定 $0\le f\le1$ 光滑非零测试。对每个固定 $S_0<\infty$，零场对称性、上述矩收敛及 Wick 偶矩上盖，给

$$
 \frac{E_\beta[X_R e^{sX_R}]}{sE_\beta[e^{sX_R}]}
       \longrightarrow V_f>0,\qquad 0\le s\le S_0                       \tag{9}
$$

一致成立。分子除 $s$ 后是 $E[X_R\sinh(sX_R)/s]$，在 $s=0$ 取方差，幂级数在该紧段有统一可和上盖。固定任意 $A>1$，令 $R=\lfloor A\min(t^{-1/2},h^{-2/5})\rfloor$。则 $tR^2\le A^2$、$s=hR^{5/2}\le A^{5/2}$。全格外场为 $h$ 时，由 GKS，其 $E X_R$ 至少为只施局部外场 $hf(x/R)$ 的均值，即 (9) 的分子除去指数矩。由于全格均值为 $R^{-5/2}m\sum f(x/R)$，得到 $m\ge c_f hR^2$。常数 $c_f$ 可独立于每个**先固定**的 $A$，允许所需起始尺度依赖 $A$。先令 $(t,h)\to(0,0)$ 再令 $A\to\infty$ 得 (8) 第一式，压强由 $hm/2\le\Pi$ 得到。

记 $H_t(v)$ 为满足 $m(t,H_t(v))=v$ 的逆等温线。第一式等价地给 $H_t(v)=o(tv+v^5)$，对所有 $t,v\to0$ 成立。GHS 使 $H_t$ 凸，由右侧割线，

$$
 \chi(t,H_t(v))^{-1}=H_t'(v)
       \le\frac{H_t(2v)-H_t(v)}v=o(t+v^4).
$$

这给出 (8) 最后一式，同时固定磁化的磁自由能代价 $\int_0^v H_t(w)\,dw=o(tv^2+v^6)$。正场的端点分布也能直接检验 (8)。令 $X$ 按 $G^T_{\beta,h}(x)/\chi(t,h)$ 取值。它是原正场双电流在带源分量避开 ghost 时的截断二点权。由 GHS 及三维红外，半径 $r$ 内的截断权和至多 $C r^2$。于是每个固定 $a<\infty$ 都有

$$
 {\mathbb P}\!\left(|X|\le a\,[t+m(t,h)^4]^{-1/2}\right)
 \longrightarrow0.                                                       \tag{10}
$$

特别在精确临界正场，$m^{-2}$ 的任何固定倍数只截得消失的磁化率份额。若在一条实际趋临界路径上找到相反的正份额，或发现 $\chi(t,h)[t+m^4]$ 有界，便可排除 $A_c>0$。现有无条件估计 (1)–(2) 只控制亚临界线性区，尚未给出这种路径或 (6) 所需的常数上界。[正场双电流的截断二点表示，§3](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)
