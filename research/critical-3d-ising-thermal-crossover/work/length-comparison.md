# 指数长度环中的磁化率质量

假设 $q_c(n)=G_c(ne_1)\asymp n^{-3/2}(1+\log n)^a$，$a\ge0$。记 $r=\lceil\xi_{\exp}\rceil$、$l=1+\log r$、$z=\chi/u_r$。以 $G_\beta(x)/\chi$ 抽位移 $X$，对固定 $p>0$ 取 $s_p=\lceil(E(1+|X|_\infty)^p)^{1/p}\rceil$。存在与温度无关的 $0<c_1<c_2<1$，使
$$
 P(c_1r\le |X|_\infty\le c_2r)
       \ \ge\ c z^{-4/3} l^{-2a}.                                  \tag{1}
$$
特别地，当 $z$ 与已有下界 $l^{-3a/2}$ 同阶时，指数长度环承担固定比例的真实磁化率。对全部近临界温度，
$$
 \frac{s_p}{r}\gtrsim_p
 \max\{z^{2/3},z^{-4/(3p)}l^{-2a/p}\}
 \gtrsim_p l^{-2a/(p+2)} .                                         \tag{2}
$$
这些界将原稿的磁壳与矩比估计写成实际振幅 $z$ 和对数幂 $a$。原稿式 (2)–(4) 已含一般矩阶的中位数估计以及正则变化时的二阶矩特例。正振幅若首先在 $s_p$ 上取得，(2) 限制将场强换回 $h_0$ 所付的代价。[磁壳原式及两段正谱例](../../critical-3d-ising-free-tangent/work/massive-sharp-window.md)

## 两段磁腿

取最小整数 $b$ 使 $u_b\ge\chi$。有 $u_b\asymp\chi$，$b/r\asymp z^{2/3}$。具体地，$z\le C$ 给 $b\le Cr$，而[已有反射估计](first-turn.md)给 $b\gtrsim r l^{-a}$，所以 $\log b\asymp\log r$，再用两端 $u_n\asymp n^{3/2}(1+\log n)^a$ 即得。选小常数 $c$ 使 $u_{\lfloor cb\rfloor}\le\chi/2$，便有 $P(|X|_\infty>cb)\ge1/2$。这贡献 (2) 的第一项。

另一方面，锐长度 $L(\beta)\gtrsim r$。固定足够小的 $\eta>0$，取 $m=\lfloor\eta r\rfloor\le L(\beta)$。Duminil-Copin–Panis (1.13) 给
$$
 q_\beta(m)\gtrsim
 \left[\chi+m\sum_{k\le4m}(k+2)q_\beta(k)\right]^{-1}
 \gtrsim [\chi(1+r/b)]^{-1}.
$$
和式在 $k\le b$ 的部分用临界上盖，得 $C b^{1/2}(1+\log b)^a\lesssim \chi/b$；其余用 MMS 球壳下盖给出的 $\sum_{k\ge0}(k+2)^2 q_\beta(k)\le C\chi$。选最大范数半径在 $[m/8,m/4]$ 的格点，其 $\ell^1$ 距离小于 $m$。MMS 给这些点的 $G_\beta(x)\ge q_\beta(m)$。故环中质量除以 $\chi$ 至少为
$$
 \frac{c r^3}{\chi^2(1+r/b)}
 \gtrsim\frac{r^2 b}{\chi^2}
 \asymp z^{-4/3}l^{-2a} ,
$$
其中用到 $b/r\le C$。吸收取整即得 (1)。它给出 (2) 的第二项。写 $v=z^{2/3}$，两项为 $v$ 与 $(v^{-2}l^{-2a})^{1/p}$；由 $\max(A,B)^{p+2}\ge A^2 B^p$ 得末界。[近临界反射不等式 (1.13)](https://arxiv.org/html/2404.05700v2#S1.SS1)

## 接回首次转折

指数尾给 $s_p\le C_p r$。故 (2) 保证 $\log s_p\asymp\log r$，从而
$$
 \frac{h_{s_p}}{h_0}
 =\left(\frac{r}{s_p}\right)^{3/2}\frac{u_r}{u_{s_p}}
 \asymp_p\left(\frac{r}{s_p}\right)^3
 \lesssim_p l^{6a/(p+2)},\qquad
 \frac{A_{s_p}}{A}
 =\left(\frac{r}{s_p}\right)^3\frac{u_r^2}{u_{s_p}^2}
 \lesssim_p l^{12a/(p+2)} .                                         \tag{3}
$$
对 $p\ge2$，若 $A_{s_p}$ 沿列有正下界，则 $A_{s_2}\ge A_{s_p}$。为在 $h_{s_p}$ 单位得到场强上界，可直接在 $s_p$ 截取原四点：$s_2\le s_p$、$\chi\le C u_{s_p}$ 及[二阶矩直径尾](second-moment-window.md)使 $K s_p$ 外的费用至多 $C s_p^3 u_{s_p}^2/K$，近对费用同样可压低。于是固定窗给 $H_1\le C h_{s_p}$，由 (3) 得 $H_1/h_0\lesssim_p l^{6a/(p+2)}$。若进一步 $p>6$，也可直接使用[实场与矩半径的双向判据](intrinsic-response.md)。这些结论保留了对本温度 $A_{s_p}$ 的正下界要求。

## 热侧重整化耦合有下界时

记 $B=1+\sum_xG_\beta(x)^2$。旧稿用四根电流共同访问的加权二阶矩证明了 $D/\chi^4\le C/(1+\log B)$，其中 $B\to\infty$。写回本单元振幅，
$$
 g\le \frac{C(\chi/r^{3/2})^2}{1+\log B},\qquad
 A\le \frac{C z^4 (u_r/r^{3/2})^2}{1+\log B}.                     \tag{4}
$$
因此任何 $\chi/r^{3/2}=o(\sqrt{1+\log B})$ 的高温趋临界列上，$g\to0$、$A\to0$，首次转折 $H_1/h_0\to\infty$。此项排除不要求正则对数假设。[真实亚临界共同访问估计 (1)、(3)–(5)](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md) · [首次转折与 $A$ 的关系](first-turn.md)

在本节的正则对数分支有 $B\asymp l^{2a+1}$。上界由临界上盖及指数尾给出。为得下界，记 $t=\beta_c-\beta$。Lebowitz 温度积分给一致于 $x$ 的 $G_c(x)-G_\beta(x)\le6\int_0^t B(s)ds=t^{1-o(1)}=r^{-3/2+o(1)}$，其中 $B(s)$ 指温差 $s$ 的平方和，使用端点分支的幂次估计。在 $Q_{\lfloor r^{1/2}\rfloor}$ 上，MMS 和临界下盖使此误差一致为 $o(G_c(x))$。该盒的临界平方和已与 $l^{2a+1}$ 可比。[热微分与端点幂次 (2)、(3)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md)

于是沿 $g\ge c>0$ 的温度列，$z\gtrsim l^{-a}\sqrt{1+\log l}$；由已有 $H_1/h_0\asymp1/z$ 得到
$$
                 H_1/h_0\lesssim \frac{l^a}{\sqrt{1+\log l}}.       \tag{5}
$$
若 $a>0$ 且 $z\asymp l^{-3a/2}$，尽管 (1) 给定宽外环以正磁质量，$g$ 仍至多为 $Cl^{-a}/(1+\log l)$。原六阶响应还给 $H_1/h_0\gtrsim [z\,g^{1/4}(1+\log_+(1/g))^{3/4}]^{-1}$。后两个因子的乘积在充分小的 $g$ 上随 $g$ 增大，代入该上界得到
$$
                  H_1/h_0\gtrsim_a
                    l^{7a/4}/\sqrt{1+\log l}
       \qquad (a>0,\ z\asymp l^{-3a/2}).                              \tag{6}
$$
这里首次转折比 $1/z$ 还多出一个发散因子。[原首次转折下界 (6)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md)

仓内另一个临界结果已排除全尾 $a=0$：其无条件结论是 $\limsup_n \log(2+n^{3/2}q_c(n))/\log\log n>0$。式 (4) 的排除对象包括临界轴幅不固定时的高温子列。[轴幅峰值的无条件结论 (5)](../../critical-3d-ising-yang-mills-transfer/work/adaptive-bubble-doubling.md)

## 检查两点估计的分辨率

下面的正谱核给出 (1)–(2) 中各对数幂的相容性检验。它只验证所列两点输入；四点估计仍须来自 Ising 原律。固定 $0\le d\le a$，取大实数 $r$、$b=r/l^d$，令 $L(t)=\log(e/t)$。定义
$$
 w_r(t)=
 \begin{cases}
 0,&0<t<1/r,\\
 t^{1/2} L(t)^{d/2-a},&1/r\le t<1/b,\\
 t^{1/2} L(t)^a,&1/b\le t\le1 ,
 \end{cases}
 \qquad G_r(x)=c\int_0^1 e^{-t|x|_1}w_r(t)\,dt\quad(x\ne0),
$$
并设 $G_r(0)=1$，$c$ 足够小。各轴上的核为 Laplace 变换，坐标反射正性来自 $e^{-t|x|_1}$ 的乘积表示以及原点的非负对角补项。随 $r$ 增大，$b$ 也增大，谱密度逐点不减。临界核具有规定的对数衰减，指数长度恰为 $r$。

对任意固定 $j\ge0$，空间和 $\sum_x(1+|x|_\infty)^j e^{-t|x|_1}\asymp_j t^{-(3+j)}$ 于 $0<t\le1$。对 $d>0$ 在两段谱上积分，得到
$$
 \sum_x(1+|x|_\infty)^j G_r(x)
 \asymp_j b^{3/2+j} l^a + r^{3/2+j} l^{d/2-a}.
$$
对于 $d=0$ 只有第一段非零贡献（即 $[1/b,1]$）；上式第二项被第一项控制。因此 $z\asymp l^{-3d/2}$，且
$$
 s_p/r\asymp_p \max\{l^{-d},l^{(2d-2a)/p}\}.
$$
为检验折叠后使用的点态下界 (1.13)，在 $1\ll n\le b$ 可保留 $[1/n,2/n]$ 谱质量，得到 $q_r(n)\gtrsim n^{-3/2}(1+\log n)^a$，故 $q_r(n)\sum_{Q_{4n}}G_r\gtrsim1$。在 $b\le n\le r$，整个 $[1/n,2/n]$ 上的谱密度至少为 $t^{1/2}L(t)^{d/2-a}$，故
$$
 n q_r(n)\sum_{k\le b}(k+2)q_r(k)
 \gtrsim (b/n)^{1/2}l^{d/2}\ge c .
$$
$d=a$ 时重现 $z\asymp l^{-3a/2}$，$d=2a/(p+2)$ 时重现 (2) 末端的矩半径损失。要沿正则对数分支改善这些幂次，还需约束同一温度中短腿与长腿的相对谱质量。目前 (1) 提供的是实际 Ising 环质量的下界，$\limsup A>0$ 仍开放。
