# 平移不变的三键链与热响应集中的耦合区间

设 $q_b(n)=\langle\sigma_0\sigma_{ne_1}\rangle_b$，$b$ 为三维原格的均匀耦合，$S_b(R)=\sum_{n\ge0}(n+1)e^{-n/R}q_b(n)$，简记 $S=S_{\beta_c}$。下面构造只改变一种铁磁键的轨迹，在整条轨迹上使用同一对磁端。无条件地，原响应的领先振幅全部来自一段随 $\log R$ 向右移动的耦合区间。若 $p_*=3/2$，这份正响应的位置除以 $\log R$ 后收敛到 $3/4$。这一结论只用公开的原模型不等式和[自由柱比较](cylinder-resolvent.md)。

## 固定两枚磁端的精确消元

对每个格点 $x$ 放中心自旋 $\sigma_x$，对六个有向格边方向 $d$ 放端口自旋 $\tau_{x,d}$。中心和它的每个端口以 $h\ge0$ 相连，每对 $\tau_{x,d},\tau_{x+d,-d}$ 之间以 $\beta_c$ 相连。消去中心后，每个格胞的权为 $2\cosh(h\sum_d\tau_{x,d})$，格胞之间维持上述二体键。这个只含端口的模型在立方格平移和旋转作用下顶点传递。反过来，给定所有中心，连接两个中心的各条三键链内部独立。消去端口后，中心精确服从均匀原 Ising 模型，耦合为
$$
 b(h)=\operatorname{artanh}(\tanh\beta_c\,\tanh^2 h),\qquad
 u(h)=\beta_c-b(h)=2\sinh(2\beta_c)e^{-2h}+O(e^{-4h}).                 \tag{1}
$$
两种消元均为有限图恒等式，故在自由耗尽下成立。

固定 $d=e_1$。每个 $n$ 始终读取 $O_n=\tau_{0,d}\tau_{nd,d}$，定义 $P_h(R)=\sum_{n\ge0}(n+1)e^{-n/R}\langle O_n\rangle_h$。置 $k=\operatorname{artanh}(\tanh h\tanh\beta_c)$、$c_1\pm c_2=\tanh(h\pm k)$。给定中心，第一端口的条件均值为 $c_1\sigma_x+c_2\sigma_{x+d}$。任意 $n\ge1$ 的两个端口属于两条不同的链，因此
$$
 \langle O_n\rangle_h=(c_1^2+c_2^2)q_{b(h)}(n)
       + c_1c_2\,[q_{b(h)}(n-1)+q_{b(h)}(n+1)].                         \tag{2}
$$
$n=0$ 时读数恒为一。$h\to\infty$ 时 $1-c_1$ 和 $c_2$ 均为 $O(e^{-2h})$，而将 (2) 的移位各自带入正权和最多给 $CS_{b(h)}(R)$，常数对 $R\ge2$ 一致。所以 $P_h(R)/S_{b(h)}(R)=1+O(e^{-2h})$。这一步保留了磁源本身的归一化。

$h=0$ 时不同二聚体独立，故 $P_0(R)=1$。GKS 给 $P_h(R)$ 非减，$P_\infty(R)=S(R)$；临界时可用有限图自由耗尽与 $h\uparrow\infty$ 两个单调极限交换。定义正概率测度
$$
 d\nu_R(h)=\frac{dP_h(R)}{S(R)-1}.                                       \tag{3}
$$
其分子在有限图上就是所有中心至端口键的磁能协方差乘 $(n+1)e^{-n/R}$ 后对 $n$ 求和、再乘 $dh$。对有限 $h>0$，(1) 的中心律严格亚临界；也可以直接用 (2) 和亚临界衰减求导。式 (3) 只需单调函数的 Stieltjes 测度。

## 由原空间幂上界控制亚临界热响应

若对某个 $1\le r<3/2$ 有 $q_{\beta_c}(n)\le C_r(1+n)^{-r}$，令 $\chi_b=\sum_xG_b(x)$、$B_b=\sum_xG_b(x)^2$。MMS 与 GKS 给 $G_b(x)\le C_r(1+|x|_\infty)^{-r}$。内外空间在 $L\ge1$ 处分割，有
$$
 B_b\le C_r[L^{3-2r}+L^{-r}\chi_b],\qquad
 J_b:=\sum_{n\ge0}(n+1)q_b(n)\le C_r[L^{2-r}+L^{-1}\chi_b].
$$
第二式的尾项用 $G_b(x)\ge q_b(|x|_1)$ 在每个 $\ell^1$ 球壳求和。取 $L=\chi_b^{1/(3-r)}$，得 $B_b\le C_r\chi_b^\theta$，$J_b\le C_r\chi_b^{(2-r)/(3-r)}$，其中 $\theta=(3-2r)/(3-r)<1$。

Ising 易感率微分不等式给 $-\partial_b(\chi_b^{-1})\ge c/(1+B_b)$，故近临界 $\partial_b\chi_b\ge c_r\chi_b^{2-\theta}$。从 $b$ 积分至 $\beta_c$，用亚临界易感率在临界点发散，得到
$$
 \chi_{\beta_c-u}\le C_r u^{-(3-r)/r},\quad
 B_{\beta_c-u}\le C_r u^{-(3-2r)/r},\quad
 S_{\beta_c-u}(R)\le J_{\beta_c-u}\le C_r u^{-(2-r)/r}.                 \tag{4}
$$
常数可依赖于 $r$。$r=1$ 的原空间前提由红外界无条件给出。若 $1\le r<p_*$，该前提也直接来自下指数定义。[Aizenman–Fernández，附录 A 式 (A.4)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=49)

## 随尺度移动的正积分

对每个固定 $0<\epsilon<1/4$，有
$$
 \nu_R\!\left(\left[(1/4-\epsilon)\log R,(1+\epsilon)\log R\right]^c\right)
       \le C_\epsilon R^{-\epsilon}.                                  \tag{5}
$$
左尾将 $r=1$ 的 (4) 与 (1)–(2) 代入 $P_h/(S-1)$，用原响应 $S(R)\ge c\sqrt R$，得 $O(R^{-2\epsilon})$。在右端 $u(h)\asymp R^{-2-2\epsilon}$，取 $W=\lceil R^{1+\epsilon}\rceil$。同温度的全格响应至少为自由柱响应，故自由柱比较的 $R/W+uRW$ 与 (2) 的 $O(e^{-2h})$ 一起给 $O(R^{-\epsilon})$。

于是取 (5) 区间上的未归一正积分 $I(R)=\int dP_h(R)$，有 $I(R)/S(R)=1+O_\epsilon(R^{-\epsilon})$。任意 $0<p<2$ 下，若 $R^{p-2}I(R)\to C_0\in(0,\infty)$，则原轴向振幅恰为 $C_0/\Gamma(2-p)$。反向也成立。这里的极限取所有大 $R$，所用 Tauber 步骤和方向恢复的假设见[原响应与固定振幅，式 (8)](cylinder-resolvent.md)。

在待排除的端点 $p_*=3/2$，耦合位置进一步满足，对任意 $0<\epsilon<1/4$，存在 $c_\epsilon>0$ 使
$$
 \nu_R\!\left(\left|h/\log R-3/4\right|>\epsilon\right)
       \le C_\epsilon R^{-c_\epsilon}.                                 \tag{6}
$$
左端取 $h=(3/4-\epsilon)\log R$，令 $r<3/2$ 充分接近 $3/2$。由 (4)，左尾至多为 $C_rR^{(3/2-2\epsilon)(2-r)/r-1/2}$，指数严格小于零。右端取 $h=(3/4+\epsilon)\log R$，则 $u\asymp R^{-3/2-2\epsilon}$。对 $1<r<3/2$，全格临界二点的柱内平方和 $B^{\rm cyl}(W)\le C_r W^{3-2r}$，由柱宽以内的三维壳与以外每层 $O(W^2)$ 的格点数得到。[自由柱热导数界 (4)、(6)](cylinder-resolvent.md) 给
$$
 0\le 1-S_{\beta_c-u}(R)/S(R)
 \le C R/W + C_r u R^{3/2}W^{3-2r}.
$$
取 $W=\lceil R^{1+\epsilon}\rceil$，取 $r$ 使 $(1+\epsilon)(3-2r)<\epsilon$。连同 (2) 的费用，右尾为 $O(R^{-\epsilon})$。所有 $r$ 先固定再送 $R$ 至无穷，未用端点常数包络。

在未先指定 $p_*$ 时，有两个定量检验。若某个 $1/2<a<3/2$ 及一列 $R\to\infty$ 满足 $\nu_R([0,(a/2)\log R])\ge\delta>0$，则
$$
 p_*\le \frac{4a}{2a+1}<\frac32 .
$$
否则可选 $4a/(2a+1)<r<\min(p_*,3/2)$，(4) 左尾的指数 $a(2-r)/r-1/2<0$。若 $3/2<a<2$，且同样条件下 $\nu_R([(a/2)\log R,\infty))\ge\delta$，则 $p_*\le3/2-(a-3/2)/2$。后者取固定 $W=\lceil MR\rceil$ 使横向费用小于 $\delta/2$，余下的热费用为 $O_{r,M}(R^{3/2-a+3-2r})$，再用 (2)。

## 相对原盒易感率的加性偏移

还有一个精细到 $o(\log R)$ 范围内的单边定位。写 $X_R=\sum_{|x|_\infty\le R}G_{\beta_c}(x)$。若 $p_*>1$，对每个固定 $T$ 有
$$
 \sup_{0\le uX_R\le T}\frac{S(R)-S_{\beta_c-u}(R)}{S(R)}
       \longrightarrow0,\qquad
 \nu_R\big([\tfrac12\log X_R-K,\infty)\big)\longrightarrow0
       \quad(K\in\mathbb R\text{ 固定}).                                 \tag{7}
$$
这里接用仓内[单位磁化率温差中的临界二点轮廓，式 (1)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)，其近根电流输入的条件 $nq_{\beta_c}(n)\to0$ 由 $p_*>1$ 保证。该稿已有宏观体窗的半值温差乘 $X_R$ 发散。轴上带 $n+1$ 权的读数还要支付小于宏观间距的各壳。

固定 $C>2$，在二幂壳 $r\le n<2r$、$r\le CR$ 上，滑动红外界给 $uX_r\le C_C T$。上述点态差一致至多 $\eta_{C,T}(r)X_r/r^3$，其中 $\eta_{C,T}(r)\to0$。一个壳的轴权和遂至多 $C'\eta_{C,T}(r)X_r/r$。由 MMS 与二幂几何和交换次序，
$$
 \sum_{r\le CR,\ r=2^j}\frac{X_r}{r}
  \le C'\sum_{n\le 2CR}(1+n)^2 q_{\beta_c}(n)
                  \sum_{r\ge \max(1,n),\ r=2^j}\frac1r
  \le C_C S(R).
$$
任意固定的初始段相对 $S(R)\ge c\sqrt R$ 消失，剩余壳取 $\eta_{C,T}$ 的尾上确界。$n>CR$ 的权重用轴向单调性和 $S(R)\ge cR^2q_{\beta_c}(\lceil R\rceil)$ 控制在 $O((C+1)e^{-C})S(R)$。先送 $R\to\infty$ 再送 $C\to\infty$ 即得首式。取 $h=\tfrac12\log X_R-K$ 时，(1) 给 $u(h)X_R=O_K(1)$，(2) 的相对费用趋于零，得到次式。

特别在 $p_*=3/2$，DCP 上下界给 $\log X_R=(3/2+o(1))\log R$。任一固定响应分位数 $h_\alpha(R)$，$0<\alpha<1$，既满足 $h_\alpha(R)/\log R\to3/4$，也满足 $\tfrac12\log X_R-h_\alpha(R)\to+\infty$。这个有符号偏移以实际 $X_R$ 作基准，保留了它的次幂变化。

## 正则边际上只需一次平方泡的温度窗

再设 $q_{\beta_c}(n)=n^{-3/2}\ell(n)$，$\ell$ 正且慢变。置 $B_R=\sum_{|x|_\infty\le R}G_{\beta_c}(x)^2$，在实际测度 (3) 下读取 $T_R(h)=X_R u(h)$。对 $K\ge1$，
$$
 T_R\longrightarrow\infty\ \text{依概率},\qquad
 \limsup_{R\to\infty}\nu_R(T_R\ge K B_R)\le C K^{-1/3}.              \tag{8}
$$
第一式重述 (7)。第二式在 $u=K B_R/X_R$ 的温度读数上证明。$B_R/X_R\to0$ 由临界二点趋零、$X_R\to\infty$ 得到，因而每个固定 $K$ 对应 $h\to\infty$。[近临界长度与泡图的幅度界，式 (4)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md) 给
$$
 \frac{\chi_{\beta_c-u}}{X_R}
 \le C\left[\frac{B_R}{uX_R}
        +\left(\frac{X_R^2/R^3}{uX_R}\right)^2\right]\le C'/K,
$$
最后用 $X_R^2/R^3\le C B_R$。对固定 $0<d\le1$，将 $S_{\beta_c-u}(R)$ 在 $n=dR$ 分割。内段至多 $e S(dR)$，外段至多 $C\chi_{\beta_c-u}/(dR)$，用的是各 $\ell^1$ 球壳的原磁下盖。又 $X_R\le CR S(R)$。正则变化给 $S(dR)/S(R)\to d^{1/2}$，故所求上极限至多 $C[d^{1/2}+1/(dK)]$，取 $d=K^{-2/3}$。端口归一的 (2) 费用随 $R$ 消失。

每个固定分位 $h_\alpha(R)$ 因而满足
$$
 \tfrac12\log(X_R/B_R)-O_\alpha(1)\le h_\alpha(R),
 \qquad \tfrac12\log X_R-h_\alpha(R)\longrightarrow\infty .
$$
若 $\ell(R)=(\log R)^a$，$a\ge0$，则 MMS 壳比较给 $B_R\asymp (\log R)^{2a+1}$。分位数相对 $\tfrac12\log X_R$ 的位移虽发散，绝对值至多 $O_\alpha(\log\log R)$。式 (8) 的原量是未截肢、保留两端原权的正磁响应。

## 按实际的磁端距离定位热窗

把 (3) 中原有的轴距 $N$ 一并读出，联合概率为 $d\nu_R(n,h)=(n+1)e^{-n/R}d\langle O_n\rangle_h/(S(R)-1)$，$n\ge1$。$N$ 的边际正是 $(n+1)e^{-n/R}q_{\beta_c}(n)/(S(R)-1)$。在这份原权下，即使 $q_{\beta_c}$ 没有正则变化，仍有
$$
 \limsup_{R\to\infty}\nu_R\big(u(h)X_N\ge K B_N\big)\le C/K
 \quad(K\ge1),\qquad
 u(h)X_N\longrightarrow\infty\ \text{依概率}\quad(p_*>1).             \tag{9}
$$
首式无需 $p_*>1$。两端温度按同一次观测到的 $N$ 选定。其代价由一项原格不等式支付，
$$
 \sum_{n\ge1}(n+1)e^{-n/R}\frac{X_n}{n^3}\le C S(R).
$$
事实上 $X_n\le C\sum_{k\le n}(1+k)^2q_{\beta_c}(k)$，交换正和后使用 $\sum_{n\ge k}e^{-n/R}n^{-2}\le C e^{-k/R}/k$，$k=0$ 的项单列。

固定 $K$，在每个充分大的 $n$ 令 $u_n=K B_n/X_n$。如同 (8) 的证明，$u_n\to0$，在该真实温度有 $\chi_{\beta_c-u_n}\le C X_n/K$。MMS 在内接球给 $q_{\beta_c-u_n}(n-1)\le C\chi_{\beta_c-u_n}/n^3$，同一个上界覆盖 (2) 中的全部位移。因为 $u(h)$ 随 $h$ 递减，固定 $n$ 的热端积分正是 $\langle O_n\rangle_{h(u_n)}$。对 $n$ 求和即得 $C/K$，有限个小 $n$ 的概率随 $R$ 消失。

对冷端取 $u_n=T/X_n$，其中 $T$ 固定、$p_*>1$。[单位温差的原格点态估计](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md) 给 $q_{\beta_c}(n)-q_{\beta_c-u_n}(n)=o(X_n/n^3)$。端口修正亦在此预算内，因为 (2) 给出的可能附加损失至多 $O(u_n)q_{\beta_c-u_n}(n)$，而后者的二点部分由 $C X_n/n^3$ 上盖。故 $\nu_R(u(h)X_N\le T)\to0$。特别在 $p_*=3/2$，$\log N/\log R\to1$ 依概率。其下尾 $n\le R^{1-\epsilon}$ 用 $q_{\beta_c}(n)\le C_\eta n^{-3/2+\eta}$ 和 $S\ge c\sqrt R$ 求和，上尾 $n\ge R^{1+\epsilon}$ 由指数权支付。式 (9) 保留各条磁腿实际看到的 $X_N,B_N$，因此同样适用于不同尺度间存在振荡的端点。

## 端点要求的物理热尺度

仍假设 $p_*=3/2$。令 $r\uparrow3/2$ 用于 (4)，再用 Lebowitz 界 $\partial_b\chi_b\le C\chi_b^2$ 积分所得 $\chi_b\ge c/u$，得到
$$
 \chi_{\beta_c-u}=u^{-1+o(1)},\qquad B_{\beta_c-u}=u^{-o(1)} .
$$
这里平方泡的结论意为 $\log B_{\beta_c-u}/\log(1/u)\to0$。令 $L=L(b)$ 为 Duminil-Copin–Panis 的 sharp length，$\xi$ 为轴向指数相关长度，$\xi_t^t=\chi_b^{-1}\sum_x|x|^t G_b(x)$，$t>0$ 固定。对每个 $\eta>0$，在 $N_0\le n\le L$ 上，定理 1.3 给 $q_b(n)\ge c_\eta n^{-3/2-\eta}$，因为其分母 $\chi_{4n}(b)+n\sum_{k\le4n}(k+2)q_b(k)$ 由临界的 $3/2-\eta$ 上包络控制在 $C_\eta n^{3/2+\eta}$。MMS 将这项下界传到内接 $\ell^1$ 球。上界用临界包络至 $L(\log L)^2$，以外用该文 (1.11) 的 $C L^{-1}e^{-c|x|/L}$ 尾。球壳求和给每个 $t\ge0$ 的 $\sum_x|x|^tG_b(x)=L^{3/2+t+o(1)}$（$t=0$ 取权一），轴向求和给 $J_b=L^{1/2+o(1)}$。亚临界的 $\xi\le CL$，而在轴向 $n=\lfloor L/2\rfloor$ 用 $q_b(n)\le e^{-n/\xi}$ 和上述下界，得到 $\xi\ge cL/\log L$。于是
$$
 L(\beta_c-u),\ \xi(\beta_c-u),\ \xi_t(\beta_c-u)
       =u^{-2/3+o(1)},\qquad J_{\beta_c-u}=u^{-1/3+o(1)}.             \tag{10}
$$
这些是对数幂结论。[Duminil-Copin–Panis，定义 1.1、式 (1.11) 及定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1)

关于 $\chi_b$、$B_b$ 与 $\xi$ 的已有原稿比较见[热温差、指数长度和历史泡图的共同幅度](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)。上述推导给出了同一端点热响应推导中各长度的来源。另由 $B_{\beta_c-u}\le C_\zeta u^{-\zeta}$ 对每个 $\zeta>0$，直接代入 Aizenman–Fernández 的式 (1.8)–(1.10) 并令 $\zeta\downarrow0$，同一端点还要求有序侧自发磁化 $m_+(\beta_c+u)=u^{1/2+o(1)}$、临界均匀外场下的磁化 $m(\beta_c,H)=H^{1/3+o(1)}$。这里 $H$ 为实际磁场，$h$ 始终是端口之间经中心传递的耦合。[Aizenman–Fernández，式 (1.8)–(1.10)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=4)

式 (6) 把端点的检验压到同一对磁源上的真实均匀热响应。它仍允许质量全部留在 $h=(3/4)\log R+o(\log R)$，也允许 $S(R)/\sqrt R$ 缓慢漂移；取得正幂尾质量或确定 (5) 中积分的固定振幅还需要原模型估计。
