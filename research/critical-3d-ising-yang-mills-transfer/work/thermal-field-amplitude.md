# 真实热磁路径上的首零点、近邻能量与磁功

取三维最近邻、单位耦合 Ising 原无限自由态，$c=\beta_c$。场 $h$ 进入 Gibbs 指数，$m_\beta(h)$ 为均匀场磁化，$S_\beta(h)=m_\beta(h)/h$，$w=\chi(\beta(w),0)$。记每站压强为 $P_\beta(t)$，其热导数 $\mathcal E_\beta(t)=\partial_\beta P_\beta(t)=3\langle\sigma_0\sigma_{e_1}\rangle_{\beta,t}$。以下分别保留同一条真实热路径上能量的三个正场值，以及同一枚磁零点所指定的原半径。

令 $u_R=\sum_{Q_R}G_{c,0}$，$H_R=u_R/R^{3/2}$，$J_R=H_R^2$。固定 $0\le f\le1$ 的非零光滑紧支磁窗，在中心立方取值一。令 $f_R(x)=f(x/R)$，$M_R=\sum f_R\sigma$，$W_R=\sum f_R$，$V_R=\operatorname{Var}_{c,0}M_R\asymp R^3u_R$，$D_R=-\kappa_{4,c,0}(M_R)$，$d_R=D_R/V_R^2$。$iy_j(R)$ 是 $Ee^{tM_R}$ 的正虚轴零点，含全部重数。记 $p_j=2/(V_Ry_j^2)$，$\rho_R=\max p_j$。于是 $\sum p_j=1$，$\sum p_j^2=d_R/3$，$d_R/3\le\rho_R\le\sqrt{d_R/3}$。[原格首零点和普通磁根碰撞](root-collision-zero-spectrum.md) · [原宽窗的反泡图下盖](bubble-four-point-bound.md)

## 三个正场只支付在该剂量变化的热响应

给场的实函数 $F$ 写
$$
             \mathcal Q_h F=5F(2h)-4F(h)-F(4h).
$$
对均匀场和近邻键 $e$，若 $g_e(t)=\langle\sigma_{e_-}\sigma_{e_+}\rangle_{J,t}$，则每张零场铁磁宿主上 $\mathcal Q_h g_e\ge0$。对于均匀热路径，记 $P_v(t)$ 为无场近邻热记录在真实 $t$ 场中的保留率，$v=\chi(\beta,0)$。有
$$
 \begin{split}
 \mathcal Q_h P_\beta&=4\int_h^{2h} t[S_\beta(t)-S_\beta(2t)]\,dt,\\
 \mathcal Q_h\mathcal E_\beta&=4\,\partial_\beta\chi(\beta,0)
          \int_h^{2h}t[P_v(t)-P_v(2t)]\,dt \qquad (\beta<c).
 \end{split}                                                         \tag{1}
$$
第一式是三段真实磁压的积分恒等式。第二式由同一近邻键的 $g_e'(t)/t$ 等于无场热响应乘 $P_{e}(t)$，该保留率是两个真实热分量的正删域压力权，随 $t$ 非增。对三方向求和即得。不均匀耦合时也可在有限宿主逐条热键作同一计算。因此热键能中共同的常数项和二次场响应在 (1) 精确消去。$P_v(t)$ 与 $P_v(2t)$ 可以都相当大，只有二者相差的份额进入该温段的费用。[同一热分量及任意实剂量 (1)–(2)](field-work-flow.md#从一对相邻磁根读取场费用)

定 $0<\eta<1$。在 $S_c(2h)\le(1-\eta)S_c(h)$ 的任意实际小场，$\mathcal Q_h P_c\asymp_\eta h m_c(h)$。上界用 $S_c$ 非增，下界在 $h\le t\le(1+\eta/4)h$ 上用 $S_c(t)\ge h S_c(h)/t$、$S_c(2t)\le S_c(2h)$。在 $p_*=3/2$ 有 $S_c(h)=h^{-2/3+o(1)}$，故可以取固定 $\eta>0$ 及无限多个这样的实际 $h$。若晚段所有 $h=2^{-j}$ 均没有这项下降，逐个倍程相乘将使 $S_c$ 的指数小于 $2/3$。若实际等温线在小场正则变化指数为 $1/3$，则每个充分小的 $h$ 都可用。[端点的真实等温线](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)

只要 $w\le\epsilon_\eta S_c(h)$，$\mathcal Q_h P_{\beta(w)}\le C h^2 w$，因此
$$
        c_\eta h m_c(h)\ \le\
        \int_{\beta(w)}^c\mathcal Q_h\mathcal E_\beta\,d\beta
                         \ \le C h m_c(h).                           \tag{2}
$$
这里 $\epsilon_\eta>0$ 固定充分小。上端可从严格亚临界区单侧逼近，正场下压强连续。右端积分仅需读取原均匀态中一枚真实近邻键在 $h,2h,4h$ 的能量。与用零场易感率的所有未被压低的热增量求和相比，(1) 允许两剂量共享很长的热尾。

## 首零点规定的真实场与可以跳过的热段

以下取尚未排除的正对数幂端点
$$
       G_{c,0}(re_1)\asymp r^{-3/2}(\log r)^a,\qquad a>0 .          \tag{3}
$$
只使用固定常数的上下比较。预定 $0<b\le1$，对上述每个实际小场 $h$，取使 $h=b\,y_1(R)$ 的实半径 $R$。该半径总能取到。$f_R$ 随 $R$ 连续，在每个紧半径区间只涉及有限个自旋，矩母函数在复平面紧集上一致连续。Hurwitz 与一个包住第一虚零点的小圆给 $y_1(R)$ 连续。由 $d_R\gtrsim J_R/B_R\gtrsim1/\log R$ 和 $V_R\asymp R^3u_R$ 有 $y_1(R)\to0$。在一般 $p_*=3/2$ 端点也有 $d_R\ge R^{-o(1)}$、$V_R=R^{9/2+o(1)}$，故同样成立。介值定理即够用，所有小场根的选法均使 $R\to\infty$。[有限支撑原态的真实零点 (2)–(3)](../../critical-3d-ising-lorentzian/work/dominant-magnetic-zero.md#置正一枚格点后的严格无零性)

写 $u=u_R$、$d=d_R$、$\rho=\rho_R$。在这些场和半径上有
$$
        S_c(h)\ge c_{a,b}u\,(\rho/d)^{1/5},\qquad
        R^3h m_c(h)\ge c_{a,b}\rho^{-1}(\rho/d)^{1/5}
                                      \ge c'_{a,b}d^{-3/5}.           \tag{4}
$$
为证，对任意整数倍率 $A\ge1$ 以 $O_f(A^3)$ 枚固定宽窗的平移覆盖 $f_{AR}$。真实负四点逐坐标非负，四槽 Hölder 给 $D_{AR}\le C_f A^{12}D_R$，不需要不同小窗独立。对 $A$ 在 $\log R$ 的任一固定次幂以内，MMS 和 (3) 给 $u_{AR}\asymp A^{3/2}u$、$V_{AR}\asymp A^{9/2}V_R$。取 $A$ 与 $\max(1,(\rho/d)^{2/15})$ 常数倍可比，这满足所述范围，因 $d\gtrsim1/\log R$。用 $h^2V_R=2b^2/\rho$ 得 $h^2D_{AR}/V_{AR}\le C_b A^{15/2}d/\rho=O_b(1)$。对 $AR$ 这一枚更大的真实磁窗，标量 Lee–Yang 的 Jensen 下界及 GKS 给
$$
       W_{AR}S_c(h)\ge \frac{V_{AR}}{1+h^2D_{AR}/(6V_{AR})}.
$$
于是 $S_c(h)\gtrsim u_{AR}$，得第一式。乘 $R^3h^2\asymp1/(u\rho)$，再用 $\rho\le\sqrt{d/3}$，即得其余两式。当 $\rho\gg d$ 时，同一首零点实剂量能够使比原窗更大的磁窗仍保持其线性响应的固定份额。[原四槽覆盖](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md) · [标量实场下界与均匀场比较](field-scale-matching.md)

因此在 (1) 选出的同一批场与原半径上，可以从实际的
$$
  w=\epsilon_{\eta,a,b}\,u\,\max\{1,(\rho/d)^{1/5}\}
$$
起算；此前的热段无需估计。代入 (2) 有
$$
  R^3\int_{\beta(w)}^c\mathcal Q_h\mathcal E_\beta\,d\beta
       \asymp_\eta R^3h m_c(h)
       \ \ge\ c_{\eta,a,b}\rho^{-1}(\rho/d)^{1/5}.                   \tag{5}
$$
这给一个只需真实均匀场、单键能量和此窗首零点的充分条件。若 (5) 左端在这个场列的一条无界子列有界，则 $d_R$ 有正常数下界，原场有非高斯子列。很强的首零点与很弱的其余四阶可以同时检验。例如 $d_R\asymp1/\log R$ 且 $\rho\asymp\sqrt d$ 时，新起始易感率可达 $c u(\log R)^{1/10}$，剩余温段仍须交出至少 $c(\log R)^{3/5}$ 的左端读数。若 $\rho\asymp d$，对应需要 $c\log R$。这些是对真实读数的要求，未假定实际模型遵照上述任一零点历程。

也可只向原最近邻键组成的面收费。选一枚边长 $n\asymp R$ 的整数立方体，使均匀胞磁源的平移受 $f_R$ 的平台支配。用这种全等胞平铺周期边长为 $n$ 倍数的立方，在 $\beta_c$ 只将跨胞原键由零同步增至 $c$，其余键原样保留。记 $\langle\mathcal Q_h g_e\rangle_{\parallel}$ 为所有跨胞键的平均，$\lambda\in[0,1]$ 时这些键的实际耦合为 $\lambda c$。断开时每胞对 $\mathcal Q_h\log Z$ 的贡献至多 $C h^4D_{n,{\rm free}}\le C h^4 D_R$。前式逐零点用
$$
 0\le 5\log(1+4x)-4\log(1+x)-\log(1+16x)\le C x^2,\qquad x\ge0 .
$$
后式来自未归一负四阶的增键单调性及正源比较。每站的初值乘 $R^3$ 至多 $C_f b^4 d/\rho^2$。终态乘 $R^3$ 至少 $c_{\eta,f} b^2/\rho$，此处只用本窗 $0<h\le y_1$ 时 $S_c(h)\ge V_R/(2W_R)$。因 $d/\rho\le3$，预先取 $b=b(\eta,f)>0$ 足够小，整项初值至多付终值的一半。沿实际跨胞耦合积分，并按胞数除回，得
$$
       R^2\int_0^1\langle\mathcal Q_h g_e\rangle_{\parallel}\,d\lambda
                      \asymp_{\eta,f} R^3 h m_c(h).                  \tag{6}
$$
在 (6) 下盖仍可用 (4) 的全部增益。每个格键的被积量逐项非负。周期宿主先在固定 $R,h$ 作热力学极限，亦可直接使用积分的两端压强；开放正场的实测没有改变原临界无限自由态的定义。(6) 不要求该能量差随其它格键耦合单调。只需对同一批原键的非线性能量差给出上盖。其整笔单场能量增量中由二次场响应承担的部分可以很大。[任意铁磁图的逐键真实场公式](field-work-flow.md) · [未归一四阶的耦合单调性](https://arxiv.org/abs/2611.09151)

## 在等温线记录上逐枚剔除承担四阶的零点

一般 $p_*=3/2$ 端点存在 $h\downarrow0$ 及 $\epsilon=\epsilon(h)\downarrow0$，使 $s=2/3-\epsilon$ 满足 $S_c(Ah)\le A^{-s}S_c(h)$ 于 $1\le A\le h_0/h$。特别可在 (2)、(6) 固定同一个 $\eta>0$。在每个这样的场仍取 $h=b\,y_1(R)$。任取零点指标集 $I$，允许观察完该窗全部零点后选择，只要求 $\sum_{j\in I}p_j\le1/2$。写
$$
 d_{\rm out}=3\sum_{j\notin I}p_j^2,\qquad
 X=\max\{1,(\rho/d_{\rm out})^{s/2}\}.
$$
同一原窗有
$$
 \begin{split}
 S_c(h)&\ge c_{f,b}u_R X, \qquad w=\epsilon_0 u_R X,\\
 R^3\int_{\beta(w)}^c\mathcal Q_h\mathcal E_\beta\,d\beta
 &\asymp_\eta R^3h m_c(h)
     \ \ge c_{f,b}\rho^{-1}X
     \ \ge c'_{f,b}d_R^{-2/3+\epsilon/4} .                         \tag{7}
 \end{split}
$$
这里 $\epsilon_0$ 是与记录无关的充分小正数。(6) 的面能量也有同一下盖。若已知 $d_{\rm out}$ 的另一个上盖，可用它定较小的 $X$ 和热起始点，(7) 相应成立。[原等温线全部过往剂量的记录 (8)](odd-end-screening.md#同一真长根要由多远的独立场标命中)

具体地，对每个可用的 $A$，均匀场的 GKS 比较及本窗的精确零点展开给
$$
  \frac{S_c(h)}{u_R}\ge c_f A^s
           \sum_j\frac{p_j}{1+b^2A^2p_j/\rho}.                      \tag{8}
$$
在 $I$ 外有至少 $1/4$ 的方差质量落在 $p_j\le 2d_{\rm out}$，由 $\sum_{j\notin I}p_j^2=d_{\rm out}/3$ 得到。取 $A=\max\{1,\sqrt{\rho/d_{\rm out}}\}$。当 $A=1$ 时所有分母均有界；当 $A>1$ 时上述 $1/4$ 质量的分母有界。这个剂量一定在记录内。事实上令 $z=2d_{\rm out}$，取 $t=(V_R z)^{-1/2}$，在同一批 $p_j\le z$ 上实场因子 $(1+t^2 V_R p_j/2)^{-1}\ge2/3$。故 $W_R\ge E_{tf_R}M_R\gtrsim tV_R$，即 $V_R d_{\rm out}\gtrsim(V_R/W_R)^2\gtrsim u_R^2$。因此 $A h\lesssim_b h+1/u_R\to0$。式 (8) 给第一行。再用 $R^3h^2\asymp_b1/(\rho u_R)$、$d_{\rm out}\le d_R$ 和 $\rho\le\sqrt{d_R/3}$，得到 (7)。

在 (3) 及 $d_R\asymp1/\log R$ 的实际分支，若 $\rho\asymp\sqrt{d_R}$，即使 $I$ 为空，(7) 的起始点也至少是 $c u_R(\log R)^{1/6-o(1)}$，剩余热费用至少是 $(\log R)^{2/3-o(1)}$。若一枚首零点承担了除 $O(d_R/\omega_R)$ 以外的四阶平方和，$\omega_R\to\infty$，取 $I$ 只含此枚后，两个下界各再乘 $\omega_R^{1/3-o(1)}$。若 $\rho\asymp d_R$，则费用至少为 $c\log R$。这些比较把原零点的四阶集中程度接到同一温段；它们各自要求 (7) 的真实能量上盖才会排除相应的历程。[实际碰撞对首零点的选择](root-collision-zero-spectrum.md)

也可在同一等温线记录取**自然场** $h^2V_R=b^2$，半径由 $V_R$ 的连续性与发散取得。此时以 $A=\max\{1,d_{\rm out}^{-1/2}\}$ 在本窗使用 (8) 的证明，分母改为 $1+b^2A^2p_j/2$。仍在 $I$ 外的 $p_j\le2d_{\rm out}$ 保住至少 $1/4$ 的方差，且 $Ah\lesssim h+1/u_R$。因此
$$
     S_c(h)/u_R\ \ge\ c_{f,b}\max\{1,d_{\rm out}^{-1/3+\epsilon/2}\}.
                                                                         \tag{8a}
$$
自然场记录上 $S_c(h)=O(u_R)$ 已可直接给原半径的常数四阶缺口。只用 (3) 时，任意自然场列满足这项割线磁化率上盖，也可按原匹配定理将半径扩大固定倍数后得到非高斯子列。[场和半径的真实匹配 (2a)](field-scale-matching.md#先指定真实外场的全部取值)

还有一项适用于每个充分大 $R$ 的实际排除。由原均匀等温线取 $t_R>0$ 满足 $S_c(t_R)=V_R/(8W_R)$，记 $K(t)=m_c(t)^3/t$。对每个 $\sum_{j\in I}p_j\le1/2$ 的集合，有
$$
 \frac{c}{d_{\rm out}}\ \le\ \#\{j\notin I:y_j(R)<t_R\}\
       \le \tfrac12 V_R t_R^2,\qquad
 d_{\rm out}\ \ge\ c_f\,\frac{J_R}{K(t_R)}.                          \tag{8b}
$$
原窗在 $t_R$ 剂量的磁化除以 $t_R V_R$ 至多 $1/8$，而 $y_j\ge t_R$ 的方差份额至少保留一半，因此它们的全部方差份额至多 $1/4$。在 $I$ 外且 $y_j<t_R$ 的零点上仍至少保有 $1/4$ 的方差。其数量的下盖是 Cauchy–Schwarz；上盖来自每枚 $p_j>2/(V_R t_R^2)$。最后 $1/(V_R t_R^2)\asymp_f J_R/K(t_R)$，只用同一个匹配式。

在 (3) 的全尺度历程，令 $g=\log R$。对任一小 $t$ 的上盖 $m_c(t)\le C t^{1/3}[\log(1/t)]^{b_1}$，(8b) 给 $d_{\rm out}\gtrsim g^{2a-3b_1}$。这里均匀场的平均场下盖与 $t_R$ 的定义给 $t_R\gtrsim u_R^{-3/2}$。仅从 (3) 本身，即有
$$
              d_{\rm out}\ \ge\ c_a(\log R)^{-4a-3}
                 \qquad\text{于全部大半径和上述全部 }I .              \tag{8c}
$$
事实上写 $\delta=c-\beta>0$。在 $Q_{\lceil\delta^{-2}\rceil}$ 内用临界两点上盖；在外用 $q_c(\lceil\delta^{-2}\rceil)$ 上盖一根腿并对另一根求和，费用至多 $C q_c(\lceil\delta^{-2}\rceil)\chi(\beta)=o(1)$。这里已知 $\chi(\beta)=\delta^{-1+o(1)}$。真实亚临界平方泡因而至多 $C[\log(1/\delta)]^{2a+1}$。Aizenman–Fernández 的对数情形给出 $b_1=2a+1$，适用于这条三维原模型历程，代 (8b) 即得 (8c)。例如 $d_R\asymp1/\log R$ 时，首枚乃至任意合计占用不超过半数方差的首批零点，不能将余下四阶压到 $o((\log R)^{-4a-3})$。若实际等温线还有 $b_1=(2a+1)/3$ 的上盖，余下零点必须承担固定正比例的总四阶。这两项只约束原谱内部的分配，仍容许 $d_R\to0$。[Aizenman–Fernández，对数泡情形 (1.8)、(1.10) 及 (2.4)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=4) · [剩余端点的亚临界幂次 (1)](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)

## 在自由盒的均匀场谱中读取同一温段的磁功

在精确 $c$ 的一枚自由立方 $D$ 中施均匀场，边长 $L$，体积 $N$，以 $m_D(t)$ 记每站磁化、$iy_j(D)$ 记盒总自旋的正虚轴零点。$b_+(k)$ 为零场加边界盒 $Q_k$ 的中心磁化。每个 $t\ge0$ 有
$$
 0\le m_c(t)-m_D(t)
        \le \frac C L\left[1+\sum_{k\le L}b_+(k)\right].             \tag{9}
$$
第一侧是增键 GKS。第二侧先以加边界支配外部自旋，再把每站的加边界与自由边界差升至零场值：两边界沿相同均匀场求导，GHS 使加边界的所有截断对不大于自由边界的对应值。零场自由磁化为零；站到外壁的距离为 $k+1$ 时，以它为心的 $Q_k$ 加边界支配盒壁的作用。按实际层面积除以 $N$ 即得 (9)。在 $p_*=3/2$，$b_+(k)\le k^{-3/4+o(1)}$，而 $\sqrt{u_R/R^3}=R^{-3/4+o(1)}$。因此可选 $L=R^{1+o(1)}$ 使右端 $o(\sqrt{u_R/R^3})$。在 (3) 可具体取 $L=\lceil R(\log R)^\zeta\rceil$，任意固定 $\zeta>(16a+8)/3$。确实 $B_k\asymp(\log k)^{2a+1}$、$P_k=k^{-1/2}\sum_{j\le k}(j+2)q_c(j)\lesssim(\log k)^a$，代 $b_+(k)\lesssim k^{-3/4}B_k^2(1+P_k)^{1/2}$ 后逐层求和即可。[加边界在原尺度的上盖 (1)](boundary-marginal.md)

取 (2) 的实际下降场，半径满足 $h=b y_1(R)$ 或 $h^2V_R=b^2$。这两个选择均有 $m_c(h)\gtrsim_b\sqrt{u_R/R^3}$，由原窗的实场响应即得。于是上述 $D$ 对各固定 $\lambda>0$ 满足 $m_D(\lambda h)=m_c(\lambda h)+o(m_c(h))$。有常数 $0<l<1<K$，只依 $\eta$，使
$$
   \#\{j:l h\le y_j(D)\le K h\}\asymp_\eta N h\,m_c(h).             \tag{10}
$$
写 $S_D(t)=m_D(t)/t=(2/N)\sum_j(y_j(D)^2+t^2)^{-1}$。先由 (9) 得 $S_D(h)-S_D(2h)\ge(\eta-o(1))S_c(h)$。在 $y_j>K h$ 的部分，每个差项与其 $h$ 场项之比至多 $3/(4+K^2)$。在 $y_j<l h$ 的部分，零点数至多 $N(l h)^2 S_D(lh)$，而 $S_D(lh)\le m_c(h)/(lh)$，故对差的总贡献至多 $2l S_c(h)$。余下每项至多 $2/(Nh^2)$，遂得 (10) 的下界；上界由 $S_D(h)\le S_c(h)$ 直接给出。这里 $iy_1(R)$ 来自**嵌在无限自由态中的原窗**，$iy_j(D)$ 来自**自由盒的全体均匀源**，比较仅经过正实场。

于是 (7) 的同一个 $\rho^{-1}X$ 也下盖 (10) 中的零点数除以 $N/R^3$。自然场的等温线记录上，相应下盖为 $c d_R^{-1/3+\epsilon/2}$。若这些原临界自由盒在一条上述记录子列的环带里至多有 $C N/R^3$ 枚零点，就有非高斯子列。在一般 $p_*=3/2$ 两项均能用于 $R^{1+o(1)}$ 的盒，(3) 给出了确定的对数倍数。

若另外知道 $m_c$ 在原点正则变化、指数为 $1/3$，可确定每对固定端点 $0<l<K$ 的精确密度，
$$
 \frac{\#\{j:l h\le y_j(D)\le K h\}}{N h\,m_c(h)}
    \longrightarrow \frac{3\sqrt3}{8\pi}(K^{4/3}-l^{4/3}).           \tag{10a}
$$
令 $\nu=2\sum_j\delta_{y_j(D)/h}/(N h m_c(h))$。对每个固定 $q>0$ 有 $\int (z^2+q^2)^{-1}d\nu=S_D(qh)/S_c(h)\to q^{-2/3}$，用 (9)。加权测度 $(1+z^2)^{-1}\nu$ 在 $0$ 附近的质量上极限为 $O(l^{4/3})$，由 $q=l$ 的式给出；在 $K$ 以上为 $O(K^{-2/3})$，以两倍的 $q=K$ 核支配即可。Stieltjes 变换唯一性和 $\int_0^\infty z^{1/3}(z^2+q^2)^{-1}dz=\pi q^{-2/3}/\sqrt3$ 给出极限密度 $(\sqrt3/\pi)z^{1/3}\,dz$。由此得到 (10a)。只给定端点幂次 $h^{1/3+o(1)}$ 时使用 (10) 的实际下降场。

## 同一热段上只控制一根正场两点的远尾

取自然场 $h^2V_R=b^2$，$U=u_R$，$r=\lfloor c_0 R\rfloor$，任意固定 $c_0>0$。置 $v=\chi(\beta,0)$、$u_{\beta,k}=\sum_{Q_k}G_{\beta,0}$，
$$
  T_{\beta,t}(r)=\sum_{|z|_\infty>r-1}
      \big(\langle\sigma_0\sigma_z\rangle_{\beta,t}-m_\beta(t)^2\big).
$$
对任一 $0<a\le1/2$ 及每个 $\beta<c$ 有
$$
 \partial_\beta S_\beta(h)\ \le\
 C\left[\partial_\beta u_{\beta,2r+2}
              +a\,\partial_\beta\chi(\beta,0)+S_\beta(h)T_{\beta,ah}(r)\right].
                                                                         \tag{11}
$$
近区的热积分为 $O(u_R)$，即使温宽乘 $u_R$ 发散也成立。

为证，固定键 $e=uv$，$N_r(e)=Q_r(u)\cup Q_r(v)$。由逐键真实场公式 $g'_e(h)/h$ 非增，
$$
      \frac{g'_e(h)}h\le
          \frac{2[g_e(h)-g_e(ah)]}{(1-a^2)h^2}.
$$
先使 $N_r(e)$ 的场由 $ah$ 升至 $h$，再将补集的场也升至 $h$。第一段的键能导数有两种有向配对；在 $z\in N_r(e)$ 处求导选定第一磁端，余图的磁化再沿当前场向量 $\mathbf H$ 从零积分，选出第二端 $y$ 并带因子 $H_y$。真实删分量压力使这两端相对于同一零场热测度的密度至多为一，因整个场向量非负。对 $y\in N_r(e)$ 有 $H_y\le h$、$|y-z|_\infty\le2r+1$，对其余的 $y$ 有 $H_y=ah$。第一段的场长度至多 $h$。以三个方向的键求和，零场热测度的总量恰是 $\partial_\beta\chi$，限制外端差在 $Q_{2r+2}$ 的量恰是 $\partial_\beta u_{\beta,2r+2}$。第二段的每个共存场至少是均匀的 $ah$，磁化至多 $m_\beta(h)$。由 GHS，
$$
 \partial_{H_z}\langle\sigma_u\sigma_v\rangle_{\beta,\mathbf H}
 \le m_\beta(h)\,[G^{\rm T}_{\beta,ah}(u,z)+G^{\rm T}_{\beta,ah}(v,z)] .
$$
只对 $z\notin N_r(e)$ 积分和求和，费用至多 $2h m_\beta(h)T_{\beta,ah}(r)$。代回并用 $\partial_\beta S_\beta(h)=3g'_e(h)/h$，即证 (11)。可先在有限环面求和，固定亚临界温度后用零场两点的可和性取极限。[任意非负场向量的真实热分量证明 (2)](field-work-flow.md#从一对相邻磁根读取场费用) · [两端差对应的原热导数](thermal-peak-return.md#一个真实温度的局部磁斜率)

取任一固定 $0<\nu<1/2$，令 $a(v)=\tfrac12 (U/v)^{1+\nu}$ 于 $v\ge U$。有 $\int_U^\infty a(v)\,dv=U/(2\nu)$。因此任意 $\beta_*\ge\beta(U)$ 都满足
$$
 \log_+\frac{S_{\beta_*}(h)}{U}
       \le C+C\int_{\beta(U)}^{\beta_*}T_{\beta,a(v)h}(r)\,d\beta .   \tag{12}
$$
这由 (11) 的 Gronwall 不等式及 $u_{2r+2}\le C_{c_0}U$ 得到。左端单侧取至 $c$ 合法。若右端沿一条自然场的等温线记录有界，(8a) 给非高斯子列。在 (3) 的分支，任意自然场列有界即够用。和先前的 $r\asymp R[(c-\beta(U))U]^{-2/3}$ 相比，(12) 的两点始终处于至少固定倍 $R$ 的距离。[远钉的原热宽判据 (2)–(3)](thermal-screening-tail.md#一条正场热流的上界)

可以截在确定温差。写 $g=\log R$，$\beta_*=c-g^{-k}/U$，$k>0$ 固定。GHS 给 $\partial_\beta S_\beta(h)\le 6 S_\beta(h)^2$，故 $S_{\beta_*}(h)/U\ge[(S_c(h)/U)^{-1}+6g^{-k}]^{-1}$。实际零场热钟给 $v_*/U\le C[B_R g^k+(J_Rg^k)^2]$。若成立 (3) 并有 $m_c(h)\gtrsim h^{1/3}(\log(1/h))^{b_1}$、$b_1>2a/3$，则在所有充分大的 $R$，
$$
    \int_{\beta(U)}^{c-g^{-k}/U}T_{\beta,a(v)h}(r)\,d\beta
          \ \ge\ c_1\min\{k,b_1-2a/3\}\log\log R-C_1 .               \tag{12a}
$$
这里 $S_c(h)/U\gtrsim(\log R)^{b_1-2a/3}$，所用各实场介于 $h/(\log R)^C$ 与 $h/2$ 之间。反过来，若该积分在一列半径有界，刚才的 $S_{\beta_*}$ 下盖与 (12) 先给 $S_c(h)/U=O(1)$，随后真实匹配给非高斯。所取场在整个温段满足 $(a h)^2v^3\asymp J_R(v/U)^{1-2\nu}\gg\log B(\beta)$，末式用 (3)、当温的实际泡和 $v_*/U$ 的对数幂上盖。故已知零场线性区中保留下来的总磁化率不会在这段上自动给出 (12a)。[真温差与磁量的上盖 (4)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md#温差与泡图在同一幅度上比较) · [线性区与非线性正场](field-work-flow.md#等磁化线上去掉内泡)

同样可以在 (11)–(12a) 逐温保留远端磁腿对相邻磁化的实际反馈。$\sigma_e=\sigma_u\sigma_v$，令
$$
 \Theta_{\beta,t}(r)=\frac{\sum_{z\notin N_r(e)}
                    \operatorname{Cov}_{\beta,t}(\sigma_e,\sigma_z)}
                           {2m_\beta(t)},\qquad
 T^{\,*}_{\beta,a,h}(r)=
 \min\left\{T_{\beta,ah}(r),\frac{S_\beta(ah)}{S_\beta(h)}
                                      \Theta_{\beta,ah}(r)\right\}.   \tag{13}
$$
式 (11)–(12a) 中的 $T_{\beta,ah}(r)$ 均可换成 $T^{\,*}_{\beta,a,h}(r)$。事实上，在第二段给远端 $z$ 的键能导数中，取其连到 $u$ 的那一项。在给定真实零场磁腿 $K$ 后，这项的有场权含 $e^{-2W_D(\mathbf H;K)}m_{D-K,\mathbf H}(v)$。该段 $ah\le\mathbf H\le h$ 逐站成立。升场使 $W$ 增大，且 GKS、沿均匀场的 GHS 依次给 $m_{D-K,\mathbf H}(v)\le m_{D-K,h}(v)\le m_{D-K,ah}(v)/a$。于是该导数至多是均匀 $ah$ 的相应原键导数的 $1/a$，交换 $u,v$ 后同样成立。付回第二段至多 $h$ 的场长及原分母 $h^2$，即得 (13)。等价地，$\Theta$ 是远处的两种定向截断磁腿，分别乘删除其完整物理分量后邻站保留的实际磁化比例，再取两方向平均。故 (13) 容许未乘这项比例的整个远尾在温带内很大。

在 $p_*=3/2$ 的自然场记录，将 (8a) 的本窗余下四阶直接代入 (12)–(13)。对任意固定 $k>0$，在同一原半径有
$$
 \int_{\beta(U)}^{c-(\log R)^{-k}/U}
             T^{\,*}_{\beta,a(v),h}(r)\,d\beta
     \ \ge\ c_2\min\!\left\{k\log\log R,\
               (1/3-\epsilon/2)\log_+(1/d_{\rm out})\right\}-C_2 .   \tag{13a}
$$
温段非空由实际热钟 $\delta_U U\ge1/6$ 即可。此处对原等温线只使用记录的存在。若 (3) 成立，则**每个**充分大的自然半径都有 (13a) 的另一版本，第二个数换成 $\tfrac15\log_+(1/d_R)$。确实，在 (4) 的大窗证明中，自然场满足 $h^2V_R=b^2$，取 $A\asymp\max\{1,d_R^{-2/15}\}$，得 $S_c(h)/U\gtrsim d_R^{-1/5}$。若对全部大半径的实际余谱都已有 $d_{\rm out}\le C(\log R)^{-\sigma}$，则 (8b) 还给**每个**充分小的 $t$ 都有 $K(t)\gtrsim(\log(1/t))^{2a+\sigma}$。这是因为 $V_R/(8W_R)$ 连续并趋于无穷，可对这个 $t$ 反过来取匹配半径，且 $\log R\asymp\log(1/t)$。于是 (12a) 与 (13) 可把 $\min(k,\sigma/3)\log\log R$ 的下盖送给 (3) 的每个自然半径。证得的量是这条真温段上的混合远端热面积；若原格能给较低的上盖，就排除了对应的余谱历程。

远尾积分若误用太弱的固定场，原热记录本身会迫出发散。具体地，固定均匀场 $t$ 与 $r=c_0R$，取 $v\in[LU,VU]$，$L$ 是充分大的固定常数、$V\to\infty$。原零场分离热记录对两种配对平均，第一外端落在 $N_r(e)$ 的概率至多 $1/2+C_{c_0}U/v$，由其原 Gram 恒等式。这些报告的正场保留率逐条至多一。在上述区间若 $S_{\beta(v)}(t)=(1-o(1))v$ 一致，余下的远端热权和 $S_\beta(t)\le v$ 给
$$
 \int_{\beta(LU)}^{\beta(VU)}\Theta_{\beta,t}(r)\,d\beta
 \ \ge\ c\int_{LU}^{VU}
     \left[\partial_v S_{\beta(v)}(t)-\tfrac12-C_{c_0}/L\right]
                  \frac{dv}{v}
 \ \ge\ c'\log(V/L)-O(1).
$$
最后把第一项按 $v$ 分部积分。左边的归一把逐键对全部外端求和的热响应除以至多 $Ctv$；原分离律在 $t$ 场的全部保留率恰为 $\partial_v S_{\beta(v)}(t)$。这给了使用 (13) 时实际需避开的线性热段。即使 $t>0$，只要 $t^2(VU)^3=o(\inf_{[LU,VU]}\log B(\beta))$ 且这些泡发散，以前的正场线性区足以给上述一致性。(12a) 选用逐温变化的 $a(v)$，能使原观察落在该线性区之外。此非线性温段的 $T^*$ 上盖仍待证明。[分离热端的边际上盖 (2)](../../critical-3d-ising-free-tangent/work/massive-fusion-bias.md#幸存端点中有一半保留原磁腿的单点律) · [严格正场的线性区 (2)](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md#实场响应的两侧)

## 两个正场端点与定磁化热容

在同一自然场记 $m_0=hU$。取任一 $1\le w\le U/2$，$\delta_w=c-\beta(w)$，$h_0=hU/w$。同一原模型两种真实温度、两种严格正场的局部能量满足
$$
     \frac{m_c(h)}{m_0}\le1+
       \frac{2w\delta_w}{m_0^2}
          [\mathcal E_c(h)-\mathcal E_{\beta(w)}(h_0)]_+.             \tag{14}
$$
确实，每站压强对 $(\beta,h)$ 联合凸。其梯度在两端的差与参数差的内积非负，故 $(h_0-h)[m_c(h)-m_{\beta(w)}(h_0)]\le\delta_w[\mathcal E_c(h)-\mathcal E_{\beta(w)}(h_0)]$。再用 $m_{\beta(w)}(h_0)\le wh_0=m_0$、$h_0-h\ge m_0/(2w)$ 即得。(14) 的右端有界时，(8a) 所取自然记录或 (3) 的任意自然场列都给非高斯子列。两处能量均是每站的三枚最近邻键平均。

还可沿同一个均匀场 $h$，只计定场热容超过定磁化热容的部分。写 $C_{\beta,h}=\partial_\beta\mathcal E_\beta(h)$，令 $C^{\rm fix}_{\beta,m}$ 为沿 $m_\beta(H_\beta(m))=m$ 的热导数 $d[\mathcal E_\beta(H_\beta(m))]/d\beta$。记 $\chi_h=\partial_hm_\beta(h)$、$C^{\rm exc}_{\beta,h}=C_{\beta,h}-C^{\rm fix}_{\beta,m_\beta(h)}$。沿这条真实等磁化线求导与压强的混合偏导交换给 $C^{\rm exc}_{\beta,h}=(\partial_\beta m_\beta(h))^2/\chi_h$。由 GHS 的 $\chi_h\le m_\beta(h)/h$ 及 GKS，
$$
    2h\,[\sqrt{S_c(h)}-\sqrt{S_{\beta(w)}(h)}]
          \le \int_{\beta(w)}^c\sqrt{C^{\rm exc}_{\beta,h}}\,d\beta . \tag{15}
$$
这些热容均按 Gibbs 指数的 $\beta$ 参数取导。可先在有限周期宿主或严格亚临界的正场段取导，再由端点正场磁化取极限。取 $w=\varepsilon U$，任一固定 $0<\varepsilon<1$。若 $R^{3/2}$ 乘 (15) 的积分有界，则 $S_c(h)=O(U)$，分别如 (14) 返回。在 (3) 的分支，若实际 $\delta_w U\le C(\log R)^\tau$ 且全温段的 $C^{\rm exc}_{\beta,h}$ 平均不超过 $C(\log R)^\sigma$，则 $\tau+\sigma/2\le a$ 即足够。这里用 Jensen 和 $U/R^{3/2}\asymp(\log R)^a$。该条件允许原定场热容含有远大于所需上盖的共同背景，实际定磁化导数要在同一 $(\beta,h)$ 配准。正对数幂分支的一般情形仍缺 (12)、(13) 或 (14)–(15) 所需的上盖。

## 从低温有序侧的自发磁化接回临界窗

本节令 $\beta_o=\beta_c+\delta$、$\delta>0$，$m_o=m(\beta_o,0+)$ 为真实自发磁化。$h$ 始终是无量纲正场。定义 $h_\beta(m)$ 为给定磁化的正场反函数，取 $m=m(\beta,0+)$ 的右极限为零。对每个 $\delta>0$，
$$
       h_{\beta_c}(m_o)\le6\delta m_o,\qquad
       m_o\le m_c(6\delta m_o).                                      \tag{16}
$$
在正场内，设 $e=(0,e_1)$、$E_e=\sigma_0\sigma_{e_1}$，$g_\beta(h)=\langle E_e\rangle_{\beta,h}$，$\chi_{\beta,h}=\partial_h m(\beta,h)$。平移及三轴对称给 $\partial_\beta m=3\partial_h g_\beta$。每个远磁端 $x$ 有
$$
 0\le\operatorname{Cov}_{\beta,h}(\sigma_x,E_e)
   \le m(\beta,h)\,[\operatorname{Cov}(\sigma_x,\sigma_0)
                         +\operatorname{Cov}(\sigma_x,\sigma_{e_1})].
$$
两边来自 GKS、GHS。故 $0\le r_\beta(m):=3\partial_h g_\beta/(6m\chi_{\beta,h})\le1$，在 $h=h_\beta(m)$ 读取。定磁化实曲线上有 $\partial_\beta h_\beta(m)=-6m r_\beta(m)$。先在 $m>m_o$ 积分，再从上趋于 $m_o$，得到 (16) 及
$$
 \bar r_\delta:=
    \lim_{m\downarrow m_o}\frac1\delta\int_{\beta_c}^{\beta_o}r_\beta(m)\,d\beta
     =\frac{h_{\beta_c}(m_o)}{6\delta m_o},\qquad
 K(h_{\beta_c}(m_o))=\frac{m_o^2/\delta}{6\bar r_\delta}.             \tag{17}
$$
这样处理只需要严格正场里的热导数。取热力学极限可先在平移不变有限环面验证响应恒等式，再用正场内的唯一性及解析性。这里的 $r_\beta$ 是一根实近邻键对场的响应与同温磁化率的比。

特别在剩余的 $p_*=3/2$，临界等温线 $m_c(h)=h^{1/3+o(1)}$ 与 (16) 给所有充分小 $\delta$ 的 $m_o\le C_\epsilon\delta^{1/2-\epsilon}$，对任意 $\epsilon>0$。确实对任意 $a<1/3$ 有 $m_o\le C_a(\delta m_o)^a$，再令 $a\uparrow1/3$。尖锐性定理另一方面给 $m_o\ge\sqrt{1-(\beta_c/\beta_o)^2}$。因此
$$
             m(\beta_c+\delta,0+)=\delta^{1/2+o(1)}.                  \tag{18}
$$
若这根低温轴有一列 $m_o\ge\delta^{1/2-\epsilon}$、固定 $\epsilon>0$，即排除全高斯；这个推论不要求幂指数预先存在。[临界两点端点及全场等温线 (1)](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md) · [Duminil-Copin–Tassion 的自发磁化下界，定理 2.1](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf)

在所有 $\delta$ 的真实场 $h=h_{\beta_c}(m_o)$ 上，按临界割线选原零场半径 $R=R(h)$，有
$$
      d_R\ \ge\ c_f\,\frac{J_R}{m_o^2/\delta}\,\bar r_\delta .       \tag{19}
$$
这由原场匹配 $d_R\ge cJ_R/K(h)$ 和 (17) 得到。在 $q_c(s)\asymp s^{-3/2}(\log s)^a$ 的分支，(18) 及同一等温线给 $\log R\asymp\log(1/\delta)$。若 $m_o^2/\delta$ 沿一列至多为 $C[\log(1/\delta)]^{2a}$，沿此列的 $\bar r_\delta$ 有正下界便可证明非高斯。若有界的是 $m_o^2/\delta$ 本身，全高斯要求真实平均 $\bar r_\delta=o([\log(1/\delta)]^{-2a})$。下游需要低温正场中这笔有号三点损失之后仍有的近邻能量响应。[先给任意真实场再选原半径 (2a)](field-scale-matching.md#先指定真实外场的全部取值)

还可读出 $m_o^2/\delta$ 很大时第一份四阶由何处给出。任取有限非负磁源 $F=\sum f_x\sigma_x$，$W=\sum f_x$，齐次有序侧的**无限自由态**总有
$$
                    -\kappa_{4,\beta_o}^{\rm f}(F)\ge2W^4m_o^4 .     \tag{20}
$$
将 $F$ 的所有立方平移取算术平均 $\bar F_L$。同温零场的四槽 Hölder 及平移不变性给 $D_{\beta_o}(\bar F_L^4)\le D_{\beta_o}(F^4)$。无限自由态平移不变且翻号对称，依 Bodineau 的相分解是等权的正负纯相。在各相内，空间遍历定理使 $\bar F_L$ 按四阶矩趋于 $\pm Wm_o$。再在对称混合中取矩即得 (20)。先固定 $\delta$ 和 $F$ 再送 $L$，不要求此温度的相关长度与窗宽可比。[Bodineau 的平移不变相分解](https://arxiv.org/abs/math/0409079) · [零场四槽 Hölder (2)](../../critical-3d-ising-lorentzian/work/linearized-fourpoint-spectrum.md#铁磁二次型给出的四线性-hölder-界)

现在以另一枚原半径 $s$ 使 $h_s=u_s/s^3\asymp m_o^2$，例如首个 $h_{2^j}\le m_o^2$；一步至多下降八倍。在上述正对数幂包络，两种半径均有 $\log s,\log R\asymp\log(1/\delta)$。若沿一列 $A_\delta=m_o^2/\delta$ 满足 $A_\delta/J_s\to\infty$，则 $\delta u_s\asymp J_s/A_\delta\to0$。在全高斯反设中取
$$
            M=c_0\min\{(\delta u_s)^{-1/2},d_s^{-1/24}\}\to\infty .
$$
对支撑于固定 $O(s)$ 窗的 $F=M_s(\varphi)$，只在 $Q_{\lceil Ms\rceil}$ 内把所有原近邻键从 $\beta_c$ 加到 $\beta_o$，余下宿主仍在 $\beta_c$。这张真实非齐次图与全域 $\beta_o$ 的负四阶分别满足
$$
 \frac{D_{\rm loc}(F^4)}{V_{c,s}^2}\le C\sqrt{d_s},\qquad
 \frac{D_{\beta_o,\infty}^{\rm f}(F^4)}{V_{c,s}^2}\ge c_f>0 .        \tag{21}
$$
有限图上将局部加键联到原四点输运 (1)。其转移正预解的行和有界，因为原支撑邻接矩阵度至多六，$\delta u_{C M s}\le C\delta M^2u_s\le Cc_0^2$，用的是原滑动红外界。在 $c_0$ 充分小时，转回的每个非负槽逐点不超过 $2\|\varphi\|_\infty$，且支撑均在加键盒和原窗内。以 $O(M^3)$ 枚原窗平移的平台覆盖它，四槽 Hölder 给 $D_{\rm loc}(F^4)\le C M^{12}d_s V_{c,s}^2$。取自由耗尽即得首式。次式直接由 (20) 和 $W^2/V_{c,s}\asymp1/h_s$。因此若有序侧振幅超过上述门槛，全高斯要求在相同的内盒已经全部加强后，单是再加强外面距离超过 $Ms$ 的键就使该原窗四阶增加一个临界方差平方量级。(19) 与 (21) 分别给较小、较大的有序侧磁化振幅留下一个真实可测的缺口。[原有限掩码上由正预解控制四阶 (1)](positive-coupling-transport.md#有限图的四阶输运)
