# 由两枚亚临界温度读出空间幂与固定振幅

取三维最近邻、单位耦合、零场无限自由态。以实际易感率 $v=\chi(\beta)$ 为温钟，记 $g_v(x)=G_{\beta(v)}(0,x)$、$g_c(x)=G_{\beta_c}(0,x)$。采用同一对温度的正增量
$$
  D_v(x)=g_{2v}(x)-g_v(x),\qquad K_v(x)=D_v(x)/v,\qquad
  I_4(v)=\sum_x K_v(x)^4 .
$$
$\chi(0)=1$，亚临界 $\chi$ 连续严格递增，并在 $\beta_c$ 发散，故每个实数 $v\ge1$ 对应唯一原温度。严格单调也可由被测近邻键自身的正方差及其余键的 GKS 看出。由逐点单调及 $\sum D_v=v$，$K_v$ 是概率律。它也是从 $[v,2v]$ 均匀选一个易感率，在其相邻热键的两份有源电流分离条件下，读取两外端位移的律。因而 $I_4$ 是四份独立报告给出同一位移的概率。下面所有检验也可直接用两个原 Gibbs 态的两点计算。[原电流的热微分 (1)](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

## 热增量在何次范数改变增长方向

写 $p=p_*=\liminf[-\log g_c(ne_1)]/\log n\in[1,3/2]$，$1<m<\infty$，取
$$
  \lambda(m)=\limsup_{v\to\infty}
            \frac{\log\|D_v\|_{\ell^m(\mathbb Z^3)}}{\log v},
  \qquad k=\left(\frac p{3-p}\right)^2 .
$$
则 $\operatorname{sign}\lambda(m)=\operatorname{sign}(3/m-p)$。特别地，
$$
 \frac{p(3/2-p)}{(3-p)^2}\ \le\ \lambda(2)\
                       \le\ \frac{3/2-p}{3-p}.                       \tag{1}
$$
所以只用这一对温度的平方增量，沿任一温度子列证出 $\|g_{2v}-g_v\|_2\ge v^\epsilon$，即有 $p_*\le(3/2-3\epsilon)/(1-\epsilon)<3/2$。反向若有严格空间纪录，(1) 给它必须留下的固定热增长率。

先证明对任一 $1\le b<3/2$、$g_c(x)\le C_b(1+|x|)^{-b}$ 有全格一致估计
$$
 \sup_x[g_c(x)-g_v(x)]\le C_b(\beta_c-\beta(v))^{b/(3-b)}
                        \le C'_b v^{-(b/(3-b))^2}.                   \tag{2}
$$
$b=1$ 无条件可取，对 $1<b<p$ 的上盖来自 MMS。若 $|x|_\infty\le L/3$，在自由盒 $Q_L$ 先做临界六面反射，六个像点的损失至多 $C_b L^{-b}$。在这个自由盒降温 $\delta=\beta_c-\beta(v)$，Lebowitz 乘积上盖、Cauchy–Schwarz 和临界平方壳计数给损失 $C_b\delta L^{3-2b}$。同温全格支配这个盒；在剩余 $x$ 直接用临界上盖 $C_bL^{-b}$。取 $L=\lceil\delta^{-1/(3-b)}\rceil$ 即得第一式。暖泡 $B_w=\sum g_w^2\le C_b w^{(3-2b)/(3-b)}$ 来自在半径 $w^{1/(3-b)}$ 内逐壳求和，外面一条腿取上确界，另一条腿求和。Aizenman–Fernández 的 $\chi'(\beta)\ge c\chi^2/B_\chi$ 给 $\delta\le C\int_v^\infty B_w\,dw/w^2\le C_b v^{-b/(3-b)}$，得到 (2)。[自由宿主与原热比较 (6)](thermal-drift.md) · [Aizenman–Fernández，(A.4)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

若 $3/m>p$，用 $D_v\le g_c$ 且 $\sum D_v=v$，在 $r=v^{1/(3-b)}$ 内外拆开 $\sum D_v^m$，得到上盖 $C_b[r^{3-bm}+v r^{-b(m-1)}]$。反向在轴向选 $R_j\to\infty$，令 $q_j=g_c(R_j e_1)=R_j^{-p+o(1)}$。MMS 给半径 $R_j/4$ 的欧氏球内所有站点 $g_c(x)\ge q_j$。取最小二幂 $V$ 使 (2) 的上盖至多 $q_j/2$。于是 $\log V\le [p/(b/(3-b))^2+o(1)]\log R_j$，且 $\|g_V\|_m\ge cR_j^{3/m}q_j$。沿 $1,2,\ldots,V$ 逐次倍增，对至多 $1+\log_2V$ 个增量用三角不等式，其中一个的范数至少为 $(c R_j^{3/m}q_j-1)/(1+\log_2V)$。此增量趋于无穷，所选温钟也趋于无穷。让 $b\uparrow p$（若 $p=1$ 直接取 $b=1$）得
$$
 \frac{k}{p}(3/m-p)\le\lambda(m)\le\frac{3/m-p}{3-p}
                   \qquad (3/m>p).                                  \tag{3}
$$
若 $3/m<p$，任选 $3/p<s<m$。$\sum g_c^s<\infty$，将 $\|D_v\|_\infty^{m-s}$ 留给 (2)，令 $s\downarrow3/p$，得 $\lambda(m)\le-k(1-3/(mp))<0$。在 $3/m=p$，同一内外拆分令 $b\uparrow p$ 给 $\lambda(m)\le0$（$p=1$ 时可取 $b<1$ 只作这次壳上盖）。若严格小于零，则用 $\|D_v\|_1=v$ 和 Hölder 插值，使某个 $s<m$ 仍有 $\lambda(s)<0$，与 (3) 矛盾。由此得到全部符号与 (1)。

在 $p=3/2$ 分支还能在**每个**充分大 $v$ 读出
$$
              \|D_v\|_m=v^{\,2/m-1+o(1)}\qquad(1<m<\infty).          \tag{4}
$$
(2) 给 $\|D_v\|_\infty\le v^{-1+o(1)}$，与 $\|D_v\|_1=v$ 插值得上界。原暖指数长度 $\xi_{\beta(2v)}\le v^{2/3+o(1)}$ 来自端点的锐长度、易感率以及 $\xi\le C L$。对任意固定 $\epsilon>0$，$g_{2v}$ 在半径 $v^{2/3+\epsilon}$ 的球外总质量为 $o(v)$，由暖态磁腿二阶矩上界得到。故 $D_v$ 至少 $v/2$ 的质量落在 $O(v^{2+3\epsilon})$ 个站上，Hölder 并令 $\epsilon\downarrow0$ 即得下界。[端点温度与锐长度 (1)](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md) · [指数长度与磁腿矩 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

## 同一温度对上的四份位移重合

设 $U_R=\sum_{|x|_2\le R}g_c(x)$、$H_R=U_R/R^{3/2}$。每个充分大的 $R$ 都有一个 $v$ 使
$$
  cU_R\le v\le C_b(R^3/U_R)^{1/k_b},\qquad
  v^6 I_4(v)\ge c H_R^6,\qquad k_b=(b/(3-b))^2,                    \tag{5}
$$
其中 $b$ 可取 (2) 的任一包络指数。特别地对每个充分大的截止 $W$，$t=\log\log W$，
$$
 \log\!\left(2+\sup_{1\le v\le W}v^6 I_4(v)\right)
                  \ge c\sqrt{t\log t}.
$$
为见此式，取 $b=1$，由 $U_R\ge1$ 得 (5) 中 $v\le C R^{12}$。MMS 给 $H_R\ge c R^{3/2}g_c(Re_1)$，在 $R\le\lfloor (W/C)^{1/12}\rfloor$ 的轴向历史中取纪录即可。即使处于 (4) 的边际，四份位移的同位概率仍有这笔次幂增益。[原空间振幅纪录](tree-rate.md#轴向记录传到同一根簇和真实磁场)

事实上，对 $V\ge2$ 精确地有
$$
 \int_1^V K_w(x)\,dw
   =\int_V^{2V}g_w(x)\frac{dw}{w}-\int_1^2g_w(x)\frac{dw}{w}.        \tag{6}
$$
取 $V=C_b(R^3/U_R)^{1/k_b}$ 且常数充分大，(2) 保证右端在球内的和至少为 $(\log2)U_R/2-O(1)$。此估计连同 $\sum g_{2V}=2V$ 也保证 $V\ge cU_R$。$w\le cU_R$ 的贡献至多 $cU_R$，取小 $c$。其余温钟用 $K_w(B_R)\le C R^{9/4} I_4(w)^{1/4}$。若 $M=\sup_{cU_R\le w\le V}w^6 I_4(w)$，此段贡献至多 $C R^{9/4} M^{1/4} U_R^{-1/2}$，即得 (5)。

令 $d=\liminf_{v\to\infty}[-\log I_4(v)]/(3\log v)$，则
$$
 \frac43+\frac{p(4p-3)}{3(3-p)^2}\ \le d\le\frac{3}{3-p}.
$$
左式由 $d=4(1-\lambda(4))/3$ 及上述 $3/m<p$ 的严格上盖。右式可直接由整个正温钟取得。取任一 $4/3<d'<d$，则 $K_w(B_R)\le \min\{1,C R^{9/4} w^{-3d'/4}\}$，将 (6) 积分至无穷给 $U_R\le C_{d'}R^{3/d'}$，其中常数吸收有界的初始温钟。MMS 的 $R^3g_c(Re_1)\le C U_R$ 给 $d'\le3/(3-p)$，让 $d'\uparrow d$。若 $d\le4/3$ 右式自动成立。因此单独测量四份报告的同位概率也有 $d<2$ 当且仅当 $p_*<3/2$。

例如 $q_c(r)\asymp r^{-3/2}(\log r)^h$、$h>0$ 时，在每个大 $R$ 都可将 (5) 的区间缩为
$$
 cR^{3/2}(\log R)^h\le v\le C R^{3/2}(\log R)^{3h+2},\qquad
                 v^6 I_4(v)\ge c(\log v)^{6h}.                        \tag{7}
$$
此时暖泡给 $\delta\le C v^{-1}(\log v)^{2h+1}$。在 (2) 的自由盒论证取 $L=\lceil\delta^{-1}\rceil$，像损失至多 $C L^{-3/2}(\log L)^h$，温损失至多 $C\delta(\log L)^{2h+1}$。由 $\delta\ge1/(6v)$ 得 $\sup_x(g_c-g_v)\le C v^{-1}(\log v)^{4h+2}$，代入 (6) 即得 (7)。[候选对数轨迹的暖泡与温宽](thermal-drift.md)

## 允许暖位移形状缓慢变化的固定振幅

固定 $3/2<a\le2$。边界 $a=3/2$ 的四份重合上盖已被 (5) 排除。当 $X_v\sim K_v$，令 $\rho_v$ 为 $(1+|X_v|_2)/v^{1/a}$ 在紧化区间 $[0,\infty]$ 上的律。以下三条均只涉及亚临界温度对。假设对全部大 $v$ 有 $I_4(v)\le C v^{-9/a}$；对每个固定 $t>0$，$\rho_{tv}$ 与 $\rho_v$ 对任一连续测试函数的期望差趋零；且
$$
  \mathbb E_{\rho_v}[y^{-a}]\longrightarrow h,\qquad 0<h<\infty .
$$
那么所有方向一致地有
$$
               G_{\beta_c}(0,x)\sim
                  \frac{a h}{4\pi\log2}\,|x|^{-(3-a)}.              \tag{8}
$$
若 $\rho_v$ 自身弱收敛，慢变化条件自动成立。不同子列也可有不同的暖半径形状，只须它们留下同一负矩。

为证，四份报告重合的上盖及 Hölder 给
$\rho_v([0,y])\le C y^{9/4}$。当 $y<v^{-1/a}$ 左端为零，其余范围用球内至多 $C(yv^{1/a})^3$ 个站。因此 $y^{-a}$ 在零端一致可积。在 (6) 令 $V\to\infty$，得到 $(\log2)g_c$ 是正测度 $\int_1^\infty K_w\,dw$ 加上总质量一的起始测度。以 $1+|x|\le R$ 截断并除以 $R^a$，换 $w=tR^a$。任意 $R_j\to\infty$ 再选 $\rho_{R_j^a}\Rightarrow\rho$；对固定 $t$，慢变化给 $\rho_{tR_j^a}\Rightarrow\rho$。除至多可数个 $t$ 外，积分核趋于 $\rho([0,t^{-1/a}])$。小 $t$ 由一支配，大 $t$ 由 $C t^{-9/(4a)}$ 支配，后者可积。Tonelli 与负矩的一致可积性给极限 $\int y^{-a}\rho(dy)=h$，在无穷端取零。由此 $U_R\sim hR^a/\log2$，最后以球易感率反演及 Qiu 预印本的定性旋转不变性取得 (8)。原模型能否满足其中某个固定 $a$ 的暖半径与重合概率输入，尚待证明。[球易感率的角向反演](ball-inversion.md) · [Qiu 的旋转不变性预印本](https://arxiv.org/abs/2611.35889)
