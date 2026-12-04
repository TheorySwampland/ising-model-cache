# 真实热增量怎样进入临界均匀场的磁功

记 $c=\beta_c$，$v=\chi(\beta,0)$ 从 $1$ 增至无穷，$\beta(v)$ 为其逆。$h$ 是 Gibbs 指数中的均匀场。临界割线磁化率可按零场易感率的各个热增量在真实场中保留的份额求和，
$$
 \frac{m_c(h)}h=\frac{\tanh h}h+\int_1^\infty P_v(h)\,dv,
 \qquad 0\le P_v(h)\le1.                                                \tag{1}
$$
可用同一格图中两枚热分量的实际删域费用给 $P_v(h)$ 上盖。以下先在有限平移不变环面写公式，再固定 $\beta<c,h>0$ 取热力学极限。

## 从一对相邻磁根读取场费用

固定朝向的相邻站 $0,e$。在 $\beta=\beta(v)$ 按 $G_\beta(0,a)G_\beta(e,b)$ 的权选两个外端 $a,b$，抽各自的一份有源电流，条件于在二流并图中两对源分离。记它们在同一并图内的完整磁分量为 $K_1,K_2$，依次对应 $0,e$。这就是 $\partial_\beta\chi$ 的零场近邻热记录。对图 $A$、站集 $K$ 定义
$$
 W_A(h;K)=\log E_{A,0}e^{hM_A}-\log E_{A-K,0}e^{hM_{A-K}},
 \qquad M_A=\sum_{x\in A}\sigma_x .
$$
对非均匀非负场也用这个定义。GKS 给它随每个站场不减，且 $W_A(0;K)=0$。有精确公式
$$
 P_v(h)=\frac{\partial_\beta[m_\beta(h)/h]}{\partial_\beta\chi(\beta,0)}
 =\int_0^1 E_v^{\rm sep}\!
  \left[e^{-2W_D(h;K_1)-2W_{D-K_1}(th;K_2)}\right]dt .                 \tag{2}
$$

证明时对 $h>0$ 引进场端 $g$。在 $\operatorname{Cov}_h(\sigma_a,\sigma_0\sigma_e)$ 的四个标签 $a,g,0,e$ 中保留两种交叉分离配对。$a$ 与 $0$ 配对的贡献恰为 $G^T_h(a,0)\,E[m_{D-K_1,h}(e)]$，其中 $K_1$ 是 $a0$ 有源电流加一份真空后的分量，条件于避开 $g$。交换 $0,e$ 给另一项。揭尽 $K_1$ 时，其上必无场边。相对无场，未归一的物理分量权只乘以余图与全图两份真空的配分比 $e^{-2W_D(h;K_1)}$。再将 $m_{D-K_1,h}(e)/h$ 写成 $\int_0^1\sum_bG^T_{D-K_1,th}(e,b)\,dt$，在余图重复一次，就得到第二因子。在 $h=0$ 两份分量按此顺序揭示，恰还原上面的热记录，因第一分量以余图中 $e$ 的零场磁化率偏置。对外端和近邻朝向求和便得 (2)。公式也涵盖重合标记。固定亚临界 $\beta$ 时，外端和分量具有可和尾；固定有限 $K$ 的 $W$ 可通过撤去其站场和有限条邻键的配分比取无限态极限。对 $\beta<c$ 积分后再单调取 $\beta\uparrow c$ 即为 (1)。[零场热记录](thermal-peak-return.md) · [场端的有源分量与余图，Aizenman–Fernández §3](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

给定原图零场测试 $0\le f\le1$，记 $V_A(f)$ 为其磁方差、$D_A(f)$ 为负四阶累积量，记 $\Delta_K V_A(f)=V_A(f)-V_{A-K}(f)\ge0$。在 $D-K$ 中删去 $f$ 的对应坐标。定义
$$
 A_{\beta,h}(K)=\sup_f\min\left\{h^2\Delta_K V_D(f),
                 \ \frac{[\Delta_K V_D(f)]^2}{D_D(f)}\right\}.
$$
上确界可只取一个指定半径的有限窗及其平移，也可取所有有限支撑测试。零测试的贡献取零。对 $0\le s\le h$，先把场降至 $sf$。全图 Lee–Yang 四阶下盖和余图的零场次高斯上盖给 $W_D(h;K)\ge s^2\Delta_K V_D(f)/2-s^4D_D(f)/24$。优化 $s$ 得 $W_D(h;K)\ge c_1 A_{\beta,h}(K)$。对 (2) 的两个正费用，先将第一项降至 $th$，相加恰为 $W_D(th;K_1\cup K_2)$。由于 $A_{\beta,th}\ge t^2 A_{\beta,h}$，有
$$
 P_v(h)\le \min\!\left\{E_v^{\rm sep}e^{-2c_1 A_{\beta,h}(K_1)},\
              C E_v^{\rm sep}
                 (1+A_{\beta,h}(K_1\cup K_2))^{-1/2}\right\}.            \tag{3}
$$
这里的测试可在冻结热记录以后选，所有方差都在其对应的零场物理格图内读出。[有限实场的四阶与高斯界](../../critical-3d-ising-lorentzian/work/centered-ghost-window.md)

例如取二幂 $R$，$u_R=\sum_{Q_R}G_c$，预先取固定 $h=b/\sqrt{R^3u_R}$，$b>0$。若有固定 $C_0$、$w=\epsilon u_R$ 使 (3) 右侧在 $v\in[w,\infty)$ 的积分至多 $C_0 w$，且 $(1+C_0)\epsilon u_R$ 小于固定宽窗的 $a_R=V_R/(2W_R)$ 的一个固定严格比例，则 (1) 给 $m_c(h)/h\le a_R$。原匹配半径 $R(h)\le R$ 且 $R(h)^3h\,m_c(h)\le C_f b^2$，一列这样的热尾就有非高斯子列。这条上盖只需真实热增量的零场读数。[磁功与临界缺口 (2a)](field-scale-matching.md#先指定真实外场的全部取值)

事实上上述上盖只需在一个有限温段验证。取固定 $\lambda>0$，置 $\beta_* =c-\lambda/u_R$、$v_*=\chi(\beta_*,0)$、$S_\beta=m_\beta(h)/h$。GHS 给 $\partial_\beta m_\beta\le6m_\beta\partial_hm_\beta$、$\partial_hm_\beta\le m_\beta/h$，故 $\partial_\beta S_\beta\le6S_\beta^2$。若 $\int_w^{v_*}P_v(h)\,dv\le C_0w$，则由 (1) 的有限温度版有 $S_{\beta_*}\le(1+C_0)w$。只要 $6\lambda(1+C_0)\epsilon\le1/2$，整个剩余温段自动满足 $S_c\le2(1+C_0)w$。选 $\epsilon$ 使此值不超过 $a_R$，即有同一磁功上盖。真实热钟给
$$
 \frac{v_*}{u_R}\ \le\ C_\lambda (B_R+J_R^2),\qquad
 \frac{v_*}{u_R}\ \le\ B_R^{1+o(1)}\quad\text{若全高斯}.               \tag{3a}
$$
第一式直接取热钟的 $\delta u_R=\lambda$。第二式用 $v'\in[u_R B_R^{1+\eta},u_R B_R^4]$ 上的实际亚临界泡 $B(\beta(v'))\le B_R^{1+\eta/2}$，对任意先固定的 $0<\eta<1$、所有充分大的 $R$ 成立。在 $\delta(v)\le C\int_v^\infty B(\beta(v'))\,dv'/(v')^2$ 中取 $v=u_R B_R^{1+\eta}$，初段乘 $u_R$ 后至多 $C B_R^{-\eta/2}$；从 $v'=u_R B_R^4$ 起的尾，由 $B(\beta(v'))\le B_R+C J_R\sqrt{v'/u_R}$ 给 $O(B_R^{-1})$。于是 $\delta(v)u_R<\lambda$，即 $v_*\le v$。另一方面 $\delta\chi(\beta,0)\to\infty$ 给 $v_*/u_R\to\infty$。因此只需控制 $O(\log B_R)$ 个真实易感率倍增段，但在其末端，原实场需要压低 $1-O(u_R/v_*)$ 的总零场响应；小场 Taylor 系数单独给的绝对份额不足。[原温差上盖 (4)–(5)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md#温差与泡图在同一幅度上比较) · [同温泡的真温带幅度 (6)](thermal-peak-return.md#同温历史泡的幅度) · [真实热钟的严格发散](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

新反泡图已付出的量也可在同一记录上辨认。记 $\mathcal D(v)=-p_{\beta(v)}^{(4)}(0)$，在有限环面的每站压强上定义，取 $f=\mathbf1$。在 (2) 取 $h^2$ 的系数，得到
$$
 \frac{\mathcal D'(v)}6=E_v^{\rm sep}\left[
    \Delta_{K_1}V_D(\mathbf1)
   +\tfrac13\Delta_{K_2}V_{D-K_1}(\mathbf1)\right].                     \tag{4}
$$
在无限态可先把 (4) 对一紧亚临界温段积分。对确定 $K$ 撤去相邻键，用 Lebowitz 的两点乘积上盖对所有宽端求和，每键至多支付 $2\beta\chi^2$，再删孤点。故 $\Delta_K V_D(\mathbf1)\le(1+12\beta\chi^2)|K|$。热记录的第一分量相对普通磁腿只按余图邻站的易感率偏置，偏置密度在此温段上一致有界。普通根腿的一访是 $G_\beta(0,y)$，其盒外质量可任意小。第二分量由配对对称有同一估计，故分量体积及上述损失一致可积。两个端点的 $\mathcal D$ 由亚临界截断矩的可和性传递。因两项损失非负且相加为并集损失，反泡图 $\mathcal D(v)\ge v^4/(9B_\beta)$ 给 $\int_1^v E_\eta^{\rm sep}\Delta_{K_1\cup K_2}V_D(\mathbf1)\,d\eta\ge(\mathcal D(v)-2)/6$。按热历时平均、再乘自然场的 $h^2$，当 $v\asymp u_R$ 时，由此得到的下盖为 $cJ_R/B_\beta$（充分大的 $v$），$J_R=u_R^2/R^3$。已证供应是一阶矩，尚无 (3) 所需的小损失概率上盖。[亚临界每站的反泡图](bubble-four-point-bound.md)

同一个分解也给原**固定半径**的双向热损预算。在有限宿主取外端权及施场形状同为 $f_R$。对每枚有向交叉热键给两个外端权 $f_R(a)f_R(b)$，和两种配对及所有键，得到质量正好为 $\partial_\beta V_\beta(f_R)$ 的热测度 $\nu_{\beta,R}$。在 (2) 的有限体积证明中将场改为 $h f_R$，所读磁化改为 $E_{h f_R}M_R$，对 $h^2$ 求系数，与 (4) 相同。写 $K=K_1\cup K_2$，便有
$$
 2\int\Delta_K V_\beta(f_R)\,d\nu_{\beta,R}
 \ \le\ \partial_\beta D_\beta(f_R)
 \ \le\ 6\int\Delta_K V_\beta(f_R)\,d\nu_{\beta,R}.                    \tag{4a}
$$
这里两项依次删除的非负损失相加等于 $\Delta_K V_\beta(f_R)$。事实上 $K_1,K_2$ 在交换两个同权外端和两种交叉配对后等律，故更对称的精确式为
$$
 \tfrac12\partial_\beta D_\beta(f_R)
 =\int\left[\Delta_K V_\beta(f_R)+\Delta_{K_1}V_\beta(f_R)
                         +\Delta_{K_2}V_\beta(f_R)\right]d\nu_{\beta,R}. \tag{4b}
$$
特别地，令 $V=V_c(f_R)$、$d_R=D_c(f_R)/V^2$。在 $V_{\beta_0}(f_R)\le\sqrt{d_R}\,V/2$ 的真实温度起算，$D_{\beta_0}(f_R)\le2V_{\beta_0}(f_R)^2\le D_c(f_R)/2$。于是 $\int_{\beta_0}^c\int \Delta_K V_\beta(f_R)\,d\nu_{\beta,R}\,d\beta\ge d_R V^2/12\gtrsim (J_R/B_R)V^2$。固定 $R$ 时先在有限图对温差积分，再耗尽；正测度在全温段和所有键上的质量由端点方差差给出，尾部可先截到严格亚临界再趋临界。先前的混合窗结果对任意 $y,f$ 给 (4a) 的左边。右边用到施场与两个外端同窗，直接把原反泡图供应转给这批同半径热分量。[以前的逐键预算 (1)–(3)](thermal-component-matching.md#逐键的正增量)

## 等磁化线上去掉内泡

另一种估算 (1) 的方法沿实际逆等温线 $H_\beta(x)$ 走，$m_\beta(H_\beta(x))=x$。令 $\chi_h=\partial_h m_\beta(h)$、$a=-\partial_\beta H_\beta(x)/x$，这里 $h=H_\beta(x)$。取两份无源的场端电流，删去 $g$ 的并图分量，余图记作 $\Omega$，$F_\Omega(y)=\sum_zG_\Omega(y,z)$，删去的站上置零。各 $G_\Omega$ 均为零场两点。对整数 $s\ge0$ 定义
$$
 \Gamma_{\beta,h}(s)=\sum_{|r|_\infty>s}
   \max_{|y-r|_\infty\le2}G_{\beta,0}(y)\,
   \frac{E[F_\Omega(0)^2G_\Omega(0,r)]}{E F_\Omega(0)^2}.              \tag{5}
$$
写 $\zeta=E F_\Omega(0)^2/\chi_h^2\ge1$。对任意 $\beta<c$ 充分接近 $c$、$h>0$，有
$$
 H_\beta''(x)\ge c_2\zeta\min\left\{
  \frac{x a}{(1+s)^3},\
  \frac{H_\beta(x)a^2}{H_\beta'(x)\Gamma_{\beta,h}(s)}\right\}.         \tag{6}
$$
在有内部保护距离时，二阶误差只见泡的外部。具体地，$R>s+4$ 时
$$
 \Gamma_{\beta,h}(s)\le C[B_{\beta,R+2}-B_{\beta,(s-2)_+}]
       +C\,q_\beta(R-2)\frac{E F_\Omega(0)^3}{E F_\Omega(0)^2}          \tag{7}
$$
（$s\le2$ 时允许补常数）。近段用 $G_\Omega\le G_{\beta,0}$ 和 Cauchy–Schwarz，远段用 MMS 上盖裸腿后求和。末项保留同一删鬼图的磁势偏置。

屏蔽必须发生在非线性场。事实上由 $F_\Omega\le v$、$E F_\Omega^2\ge\chi_h^2$、$E G_\Omega(0,y)=G^T_{\beta,h}(y)\ge G_{\beta,0}(y)-x^2$，可将 (5) 中的最大值先降到 $G_{\beta,0}(r)$，再从全泡扣去非负差，得
$$
 \Gamma_{\beta,h}(s)\ \ge\ B_\beta-B_{\beta,s}
                    -\frac1\zeta\left(\frac{v}{\chi_h}\right)^2 x^2v .  \tag{7a}
$$
这里对每个 $r$ 用
$E[F_\Omega^2(G_{\beta,0}(r)-G_\Omega(0,r))]\le v^2(G_{\beta,0}(r)-G^T_{\beta,h}(r))\le v^2x^2$。若全高斯，(3a) 所用的真温带给 $B_\beta=B_R^{1+o(1)}$，同时 $B_{\beta,s}\le B_{c,\lceil B_R^2\rceil}=B_R^{o(1)}$ 在 $s\le B_R^2$ 上一致。在 $z=h^2v^3=o(1+\log B_\beta)$ 的旧实场线性区，$\chi_h/v\to1$、$1\le\zeta\le v/\chi_h\to1$ 且 $x^2v\le z$，故 $\Gamma_{\beta,h}(s)\ge(1-o(1))B_\beta$。在 $s>B_R^2$ 时，(6) 的第一项除以 $x$ 后仅为 $O(B_R^{-6})$，因为 GHS 给 $a\le6$。这证明在这段真场中，从 (6) 右侧本身取得的曲率下盖至多为 $O(x/B_\beta)$，小场极限也有同一限制。[亚临界实场线性区 (2)](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md#实场响应的两侧)

在 $v\asymp u_R$、$x\asymp\sqrt{u_R/R^3}$、$J_R=o(B_\beta)$ 的同温带，已有真实正场下盖 $\chi_h\gtrsim\min\{v,\log\log(1/x)/x^2\}$。记 $r_h=\chi_h/v$，则 $r_h\gtrsim\min\{1,(\log\log R)/J_R\}$。要从 (6) 右侧取得量级 $x/J_R$，即使保留 $\zeta$，也需要
$$
 \frac{E F_\Omega(0)^2}{v^2}\lesssim \frac{J_R}{B_\beta},
 \qquad B_\beta(\log\log R)^2\lesssim J_R^3 .                           \tag{7b}
$$
事实上 $H_\beta/(xH_\beta')\le1$，故需要 $(1+s)^3\lesssim J_R\zeta$ 及 $\Gamma\lesssim J_R\zeta$。因 $\zeta\le1/r_h$，上述磁化率下盖及 $J_R\lesssim B_R$ 使 $s\le B_R^2$。再由 (7a) 得 $B_\beta\lesssim J_R(\zeta+1/(\zeta r_h^2))\le 2J_R/(\zeta r_h^2)$，即 (7b) 首式。$r_h^2\le\zeta r_h^2\to0$，故次式也随之成立。例如 $q_c(r)\asymp r^{-3/2}(\log r)^\alpha$、$\alpha>0$ 时，$B_\beta\asymp B_R\asymp J_R\log R$。确实 $\delta u_R\lesssim B_R$，故 $\delta u_{\lfloor\sqrt R\rfloor}=o(1)$，小温差泡稳定给 $B_\beta\gtrsim B_{\lfloor\sqrt R\rfloor}\asymp B_R$，上界由一次外腿求和得到。(7b) 要求 $J_R\gtrsim\sqrt{\log R}\,\log\log R$。所以 $0<\alpha\le1/4$ 时，这个温带的硬核去内泡下盖本身达不到所需曲率。式 (1) 的两分量估计和 (9) 中其它温段仍可使用。[真实正场磁化率下盖 (5b)](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md#全部小场的临界等温线) · [小温差泡的稳定性](../../critical-3d-ising-lorentzian/work/marginal-bubble-response.md#比较近临界真实二点的平方和)

为证 (6)，在 Aizenman–Fernández (5.41) 的任意抽边集合上使用原一次项和二次误差。先独立稀疏选键，只留端点距离 $s$ 内没有别的候选的键，再作独立抽稀。具体可先取候选概率 $c_3(1+s)^{-3}$，每个候选被保留的条件概率有统一正下界。每键最终入选概率可取任一 $p\le c_4(1+s)^{-3}$，近键对同时入选概率为零，其余不同键对至多 $C p^2$。该构造先在周期图上做。原 (5.42)、(5.44)、(5.47) 的一次项在以泡替代热导之前，恰为 $p\beta(\partial_\beta m_\beta(h))\,T$，其中 $T=E F_\Omega(0)^2\ge\chi_h^2$。在 (5.43) 的二次项，同一无向键的项由 (5.5) 非正。对不同键，先给定抽边集合和电流中的改键域，再对外端 $y$ 求和。原 (5.4) 每个正上盖项有一条接 $y$ 的正场截断腿，一条两键间的零场腿和一枚磁化。在改键后的图上，GHS 给截断腿的和至多为该站磁化除以 $h$，所以连同另一枚磁化至多 $m_\beta(h)^2/h$。零场腿可用原图两点上盖。现在插值核的上盖已与抽边集合无关。[原一次、二次项与第三阶插值核，式 (5.41)–(5.51)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=46)

剩下 (5.45) 的同一源分量访问两枚远键。冻结场端分量，在 $\Omega$ 内用原两访上盖 (5.13)，从第一键端 $u$ 至第二键端 $b$ 出现 $G_\Omega(u,b)$，两种次序的其余因子为 $G_\Omega(0,u)G_\Omega(u,z)$ 或 $G_\Omega(0,b)G_\Omega(b,z)$。对另一外端 $z$ 求和，再平移近邻键和上述访问次序的首站，各得 $E[F_\Omega(0)^2G_\Omega(0,r)]$，其中 $r=b-u$ 或 $u-b$。先前的裸腿位移与 $\pm r$ 至多相差两格。于是 (5.41) 给
$$
 -\partial_h\chi_h\ \ge\
 T\left[p\beta\,\partial_\beta m_\beta(h)
       -C p^2\beta^2\,\frac{m_\beta(h)^2}{h}\Gamma_{\beta,h}(s)\right].
$$
优化允许的 $p$，代 $\partial_\beta m_\beta(h)=x\chi_h a$、$H_\beta'=1/\chi_h$、$H_\beta''=-(\partial_h\chi_h)/\chi_h^3$，得 (6)。在每个固定 $\beta<c$，$F_\Omega\le\chi(\beta,0)$，亚临界裸腿足以传热力学极限。积分到 $c$ 时只需从 $\beta<c$ 取单侧极限。[删鬼分解及两访，式 (5.13)、(5.49)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=47)

对固定 $m>0$ 且 $2m<1$，记 $\Delta_\beta=\int_m^{2m}H_\beta''(x)/\zeta(x)\,dx\le H_\beta'(2m)-H_\beta'(m)$，$\Gamma_*=\sup_{x\in[m,2m]}\Gamma_{\beta,H_\beta(x)}(s)$。反解 (6) 后在这条真实磁化带上用 Cauchy–Schwarz，得到有方向的热损上盖
$$
 I_\beta:=\int_m^{2m}(-\partial_\beta H_\beta(x))\,dx
 \le C\left[(1+s)^3\Delta_\beta+
  m\sqrt{\Gamma_*\,\Delta_\beta
                    \log\!\left(\frac{H_\beta(2m)}{H_\beta(m)}\right)}\right].
                                                                            \tag{8}
$$
$s$ 可在各实际温度分别选择。令 $w=\chi(\beta_0,0)$，$a_0(\beta)=\partial_\beta\chi(\beta,0)/\chi(\beta,0)^2$。线性质量可在流中精确消去，
$$
 \int_m^{2m}H_c(x)\,dx
 =\int_m^{2m}[H_{\beta_0}(x)-x/w]\,dx
    -\int_{\beta_0}^c [I_\beta-\tfrac32m^2a_0(\beta)]\,d\beta.           \tag{9}
$$
首项确有原反泡图的供应。当 $m^2 w\le c_5 B_{\beta_0}^{1/4}$ 时，将原真实非线性界用于 $x=m_{\beta_0}(h)$ 并用 $h^2w^3\ge x^2w$，得 $H_{\beta_0}(x)-x/w\ge c_6 x^3/B_{\beta_0}$ 于 $[m,2m]$。因此可在 $m=\sqrt{u_R/R^3}$ 的原记录、$B_{\beta_0}\le J_R$ 时从至少 $c_7m^4/B_{\beta_0}$ 的真实初始磁功启动。如果 (8) 所给的补偿后净损失留下 $c_8m^4/J_R$，则 $H_c(2m)\gtrsim m/u_R$。沿有任意长前向定比磁量增长的高振幅记录，这一结论经一个固定倍数放大即可应用 (2a)：在 $h=c_9m/u_R$ 有 $m_c(h)/h\le C u_R$，取固定倍数 $L$ 使 $a_{LR}\ge C u_R$，则 $R(h)^3h m_c(h)\lesssim L^3$。[真实正场非线性与匹配场](field-scale-matching.md) · [原高振幅前向记录](../../critical-3d-ising-lorentzian/work/centered-ghost-window.md)

式 (7) 去掉内泡时在 (8) 支付 $(1+s)^3\Delta_\beta$。目前尚未从原模型在一列高记录上同时控制这笔稀释成本及余图远尾，使 (9) 留下所需份额。由 (2b) 已有的临界磁幅下盖在 (9) 对应较小的 $H_c$，方向与这里所需的正磁功下盖相反。[原磁幅的下盖 (2b)](field-scale-matching.md#先指定真实外场的全部取值)
