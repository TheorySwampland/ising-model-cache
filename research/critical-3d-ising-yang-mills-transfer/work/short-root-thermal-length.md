# 同一短根约束的实际暖磁长度与单键热割线

设三维临界两点 $q_c(r)\asymp r^{-3/2}[\log(2+r)]^\alpha$，$\alpha\ge0$，$c=\beta_c$。记 $u_R=\sum_{Q_R}G_c$、$h_R=u_R/R^3$、$J_R=h_Ru_R$。$d_*=d^\square_{C_0R}$ 为原临界宽窗的方差归一负四阶。以下 $s$ 使用闭厚壳短根式的原剂量区间：在每个所需的大尺度 $s_0\le s\le c_0d_*^{-1/8}$；原向后纪录列可至 $c_0[d_*\log(e/d_*)]^{-1/5}$。令 $\delta=c-\gamma$，$c/2\le\gamma<c$。同一临界根给两种实际长度的下盖
$$
 \boxed{\quad
 \frac{R}{1+L(\gamma)},\quad \frac{R}{\xi_{\rm ax}(\gamma)}
   \ \le\ C_\alpha\left[1+\log s+\frac{\delta u_R}{s^2}\right].
 \quad}                                                               \tag{1}
$$
$L$ 是无序态的真锐长度，$\xi_{\rm ax}$ 是其齐次轴向指数长度。两端相隔固定比例 $R$。原短根估计 (6) 为全盒降温付 $\delta u_R/s$，(10) 为厚壳降温付 $\delta u_R/s^2$ 并另收 $O(\log\log R)$ 的定位费。式 (1) 保留后一剂量，在全部相同 $R,s$ 上免除定位费，并直接测量指数长度。[宏距短根及同一份报告的中壳站数 (6)–(10)](critical-short-magnetic-root.md)

## 第一枚额外键与两张齐次余腿

在任意有限自由图，设 $J\ge j\ge0$ 为两组铁磁键强。每条无向边分别取两个方向。源端可按任意非负权相加。两套实际磁腿有
$$
 0\le G_J(x,y)-G_j(x,y)
     \le\sum_{u\to v}(J_{uv}-j_{uv})G_j(x,u)G_J(v,y).               \tag{2}
$$
将第一份整数拆成耦合 $j$ 的基本色及耦合 $J-j$ 的额外整数，第二份独立基本色也取 $j$。对比两色各带 $xy,\varnothing$ 和 $\varnothing,xy$ 的配分，公共分母为 $Z_J Z_j$。当两份基本色的并图 $x\leftrightarrow y$ 时，只沿基本色换源即令两项相消；第二种源法的其余权为零。在剩余的第一项中，$x$ 的基本分量不含 $y$，必有一枚有额外单位的 $u\to v$ 离开它。用全部可选额外单位上盖，抽走该额外单位付 $J_{uv}-j_{uv}$，再沿仍相连的基本色交换 $x,u$。这留下第一份合并整数的源 $v,y$ 与第二份基本色的源 $x,u$；放开连通限制即得 (2)。此式对多边及耗尽的零耦合子图也适用。

取短根试验允许的两枚小体窗 $A,B$，各归一总权为一。绕 $A$ 取确定的闭立方厚壳 $M$，壳两壁间距、两窗离壳的距离均至少 $c_1R$，$B$ 在外侧；壳仍深在母盒内。以 $J$ 在 $M$ 的内部键取 $\gamma$，其余取 $c$，记 $g_{\rm mix}=G_J(A,B)$。由同一份短根报告 (7)，只改壳内键给
$$
       g_{\rm mix}\ge c_2 h_R s^{-2}
                           \exp[-C\delta u_R/s^2].                    \tag{3}
$$
未标原报告的概率为 $\gtrsim s^{-2}$，壳内全部实站至多 $C u_R/s^2$。在每个有源加真空分量内比较两色非零键的类别权，根外零源配分比在减键时只增。没有按壳站另行取权。

令 $j$ 在整个内立方直到壳的外壁都取 $\gamma$，外部取 $c$。格边的边界归类可移动一层；$J-j$ 只在壳内壁以内及其邻层，距 $j$ 的所有外部临界键至少 $c_1 R-O(1)$。对每条这样的额外键，其任一端 $u$ 与 $B$ 也相隔 $\asymp R$。将 (2) 的弱腿放在 $B$ 一侧，另一腿对内域求和至多 $C u_R$，得
$$
 g_{\rm mix}\le (1+C\delta u_R)\!
       \sup_{u\ {\rm 在内域或其邻层}}G_j(u,B).                       \tag{4}
$$
从这种 $u$ 出发，只要 $L(\gamma)\ll R$，可连续使用至少 $c_3R/(1+L(\gamma))$ 次 $\varphi_\gamma<1/2$ 的真实出口见证。其平移及出边全在 $j=\gamma$ 的区域，末站仍与 $B$ 相隔固定比例 $R$，末腿由 $C h_R$ 支付。若锐长已与 $R$ 可比，直接用相同的临界磁腿上盖。于是 (4) 至多是 $C h_R(1+\delta u_R)e^{-c_4 R/(1+L(\gamma))}$。[真实锐长度的定义及出口收缩 (1.9)–(1.11)](https://arxiv.org/html/2404.05700v2#S1.SS1)

指数长度可在 (4) 的同一张 $j$ 图上另行取得。设 $R\ge\xi=\xi_{\rm ax}(\gamma)$，否则 (1) 已成立。将 (2) 再用一次，从 $u$ 侧用齐次 $\gamma$ 的腿，实际额外键这次全部在外域。任一此键 $i\to i'$ 离 $u$ 至少 $c_1R-O(1)$，有
$$
 G_\gamma(u,i)\le Cq_c(\lfloor |i-u|_\infty/2\rfloor)
                                  e^{-c_5|i-u|_\infty/\xi}.
$$
这是同温正转移的质量下缘与 MMS 比较，常数不含 OZ 前因子。另一腿 $G_j(i',B)\le G_c(i',B)$。在 $|i-u|_\infty\le C_6R$ 对这条临界腿求和至多 $C u_R$。更远按二幂壳求和，每层两个临界上盖的乘积和至多 $C J_{2^kR}$，乘原指数 $e^{-c_5 2^kR/\xi}$。由 $J_{2^kR}/J_R\le C_\alpha(1+k)^{2\alpha}$，全部额外键的磁腿乘积至多为 $C h_Ru_R e^{-c_7R/\xi}$。直达的 $G_\gamma(u,B)$ 至多 $C h_Re^{-c_7R/\xi}$。先在有限宿主作 (2)，这些可和上盖允许耗尽。故
$$
                 g_{\rm mix}\le C h_R(1+\delta u_R)^2
                                           e^{-c_7 R/\xi}.            \tag{5}
$$
(3) 分别与两种上盖比较；对 $s\ge1$，$\log(1+t)\le2\log s+t/s^2$。取 $t=\delta u_R$ 即为 (1)。两次换源分别将内域和外域的改温量付一次，均未选择穿壳的首次格站。[真实暖磁腿的滑动指数上盖](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

## 每个真实无序温度及同列的振幅门槛

若所有临界子列高斯，令 $r=r_\delta$ 使 $u_r\asymp1/\delta$，例如取首次达阈值的格半径，置 $D(r)=\sup_{r\le t\le r^2}d^\square_{C_0t}$。在每个充分小的 $\delta>0$ 有
$$
 \frac{\min\{1+L(c-\delta),\xi_{\rm ax}(c-\delta)\}}{r_\delta}
     \ge c_8\frac{D(r_\delta)^{-1/6}}{[\log(e/D(r_\delta))]^{1/3}}.
                                                                         \tag{6}
$$
取 $s=c_9D(r)^{-1/8}$、$R\asymp r[s^2\log(e+s)]^{2/3}$。反泡界 $D(r)\gtrsim1/\log r$ 保证 $r\le R\le r^2$，对数因子在 $r,R$ 可比，故 $\delta u_R\asymp s^2\log(e+s)$。将 (1) 取在这枚实际半径便得 (6)。对全盒降温旧费 $\delta u_R/s$ 而言，以其全尺度 $s\asymp D^{-1/6}$ 作相同优化，只给 $D^{-1/9}$ 的幂。

更强的全温度估计只需将临界缺口略向前取上包络。令 $E(r)=\sup_{r^{1/2}\le t\le r^2}d^\square_{C_0t}$。每个足够小的 $\delta>0$ 均有
$$
      \frac{\min\{1+L(c-\delta),\xi_{\rm ax}(c-\delta)\}}{r_\delta}
               \ge c_{10} E(r_\delta)^{-4/15}
                              [\log(e/E(r_\delta))]^{-3/5}.           \tag{7}
$$
取 $s=c_9[E(r)\log(e/E(r))]^{-1/5}$，仍令 $R\asymp r[s^2\log(e+s)]^{2/3}$。反泡界使 $R/r$ 至多为 $\log r$ 的固定次幂。原短根推导中，在 $R^{2/3}\le t\le R$ 各二幂壳的三种噪声费为 $C\min\{(t/R)^{3/2},d_*(R/t)^{3/2},(J_t/J_R)\sqrt{d^\square_{C't}d_*}\}$。所有出现的固定倍半径均能用 $E(r)$ 上盖；$C_0$ 可覆盖原局部窗，其余固定倍只需有限平移和四槽 Hölder。$J_t/J_R\le C$，故第三项至多 $C E(r)$，低于 $R^{2/3}$ 的首项合计 $O(R^{-1/2})$。先取首项至 $(t/R)^{3/2}\asymp E(r)$，再按每壳 $C E(r)$，总噪声率至多 $C E(r)\log(e/E(r))$。原中壳标记估计 (9) 因而至多花 $C[s^{-4}+sE(r)\log(e/E(r))]$，未标短根 (7) 在这里所定的 $s$ 仍有 $c s^{-2}$ 的普通概率。原向后纪录只在要将全部费用写成末端的实际 $d_*$ 时才用到。将此组同温参数代入 (1) 即证 (7)。如坚持只读末端 $d_*$，在原向后纪录 $R$ 处定 $s=c_9[d_*\log(e/d_*)]^{-1/5}$、$\delta=s^2\log(e+s)/u_R$，同式对这列温度成立，右端换成相应 $d_*$。

例如若实测 $d^\square_{C_0R}\le C(\log R)^{-\rho}$ 于全尾，$0<\rho\le1$，则任一无限温列上的长度上盖 $\xi_{\rm ax}(c-\delta)/r_\delta=O([\log(1/\delta)]^\lambda)$ 与 $\lambda<4\rho/15$ 不相容。指数恰为 $4\rho/15$ 时，再除以 $[\log\log(1/\delta)]^{3/5+\eta}$、任意固定 $\eta>0$，仍与 (7) 不相容。这里 $r_\delta\asymp\delta^{-2/3}[\log(1/\delta)]^{-2\alpha/3}$。

此前真实半方差温窗另有独立下盖。只要 $\delta u_q\le c'(J_q/d^\square_{Cq})^{1/4}$，暖窗就保住固定临界质量。舍去小固定倍内盒后，由 MMS 得 $q_\gamma(c'q)\gtrsim h_q$，滑动指数上盖遂给 $\xi_\gamma\gtrsim q$。在上述 $\rho$ 幂包络下，这已给 $\xi_\gamma/r_\delta\gtrsim[\log(1/\delta)]^{\alpha/3+\rho/6}$。因此 (7) 新排除的对数主幂区间为 $\alpha/3+\rho/6\le\lambda<4\rho/15$，其非空条件是 $\alpha<3\rho/10$。其余参数仍取两项较强者；(6) 自身主要说明省掉壳定位的逐尺度效果。[原半方差温宽 (13)](current-encounter.md) · [真实暖温的质量带与半方差窗](spectral-width-thermal-flow.md)

## 同一温线的单键热割线可平方求和

取固定近邻能量 $e_\beta=G_\beta(0,e_1)$，$A_-(\delta)=(e_c-e_{c-\delta})/\delta$。除了逐温度的 $A_-=o(B_{r_\delta})$，还有独立的积分上盖
$$
      \int_0^{\delta_0}\!
      \left[\frac{A_-(\delta)}{[\log(1/\delta)]^{2\alpha+1}}\right]^2
                    \frac{d\delta}{\delta\log(1/\delta)} <\infty .    \tag{8}
$$
原局部比较对 $u_r\asymp1/\delta$ 给 $A_-(\delta)\le C[W(2r)+J_r]$，其中 $W(R)$ 是一份普通临界无源整数根在 $Q_R$ 的平均站数，$J_r$ 来自真实出盒磁腿。记 $w_i$ 为该根在 $2^i$ 倍径壳中的一矩。原单色容量给 $\sum_{i\ge1}(w_i/i^{2\alpha})^2/i<\infty$。设 $p=2\alpha+1>0$，则
$$
 \frac{W(2^j)}{j^p}
   \le \frac{C}{j^p}
        +C\sum_{i\le j}\left(\frac{i}{j}\right)^p
                                          \frac{w_i}{i^{2\alpha}}\frac1i .
$$
此核在测度 $1/i$ 上各行列和一致有界，Schur 因而给左侧的平方在 $1/j$ 下可和。$J_{2^j}/j^p=O(1/j)$。取 $\delta\in[1/u_{2^{j+1}},1/u_{2^j}]$，该真实温段的 $d\delta/[\delta\log(1/\delta)]$ 质量至多 $C/j$，整段用 $W(2^{j+2})$ 支付，得 (8)。[单色根对原局部温差的上盖 (3)–(5)](local-magnetic-erasure-temperature.md) · [真实单色壳的一次可和预算 (8)](neutral-current-sprinkling-range.md)

取 $t=\log\log(1/\delta)$。在任给 $[T,2T]$ 依 $dt$ 均匀读数时，$\sqrt T\,A_-(\delta)/[\log(1/\delta)]^{2\alpha+1}\to0$ 依概率成立，因为 (8) 的尾积分趋零。在这批高份额实际温度，(7) 对同一温度给出磁长度下盖。特别是 $A_-(\delta)\gtrsim[\log(1/\delta)]^{2\alpha+1}/\sqrt{\log\log(1/\delta)}$ 的全尾热历程也被排除。若改用单末端 $d_*$ 的向后纪录版本，定率的高份额热上盖未保证该另外指定的温列也有相同速率。式 (1)–(8) 尚允许指数长度按要求放大、同时单键热割线落在 (8) 以内的温线。


## 固定原剂量的正概率薄壳

将原盒剂量固定为大常数 $s=s_1$。在每个大半径令 $\Xi_R=d_*^{2/3}$；向后纪录上也可用 $\Xi_R=d_*\log(e/d_*)$。取 $T=c_{s_1}\Xi_R^{-1/2}$。先固定 $s_1$ 使短壳估计中的 $C'/s_1<1/8$，再取 $c_{s_1}$ 使 $C's_1^2c_{s_1}^2<1/8$。大 $R$ 时 $T\ge s_1$、$T=R^{o(1)}$，且格上余项趋零。于是条件于 $N\le C_0u_R/s_1$，以至少一半概率有 $N_M\le C u_R/T$。这个条件本身在普通 $AB+0$ 磁根下有正概率 $\asymp s_1^{-2}$，不随 $R$ 改变。逐报告只降 $M$ 内的真实键，完全沿用 (3) 的两色比较，得到
$$
          g_{\rm mix}/h_R\ge c_{s_1}\exp(-C_{s_1}t/T),
                       \qquad t=\delta u_R .                         \tag{9}
$$
此处不按壳站再标根。$T$ 吸收的是同一闭厚壳内的站数上盖，外端区域仍可有 $O(u_R)$ 个站。[固定剂量的中壳条件尾 (7)](short-root-shell-return.md)

对实际指数长度，可比 (5) 少付一份磁量比。令 $\chi_\gamma=\sum_zG_\gamma(0,z)$、$\xi=\xi_{\rm ax}(\gamma)$。齐次暖正转移在任一坐标的整层磁行和中仍有质量下缘 $1/\xi$，所以 $\sum_{|x|_\infty\ge c'R}G_\gamma(0,x)\le C\chi_\gamma e^{-c'' R/\xi}$。对 (4) 的 $u$，远端窗的单站权至多 $C R^{-3}$，从而 $G_\gamma(u,B)\le C R^{-3}\chi_\gamma e^{-c''R/\xi}$。第二次 (2) 的每个外域键 $i\to i'$ 则有 $G_j(i',B)\le C h_R$，因为宽窗平均对任一 $i'$ 的临界磁势均受 $C R^{-3}u_R$ 上盖。对远离 $u$ 的 $i$ 同样以整层暖尾求和。代回 (4) 便有
$$
       \frac{g_{\rm mix}}{h_R}
          \le C(1+t)\left[\frac{\chi_\gamma}{u_R}
                                  +\delta\chi_\gamma\right]e^{-c'R/\xi}
          = C\frac{\chi_\gamma}{u_R}(1+t)^2 e^{-c'R/\xi}.          \tag{10}
$$
若 $R\ge\xi$，则 $\chi_\gamma\le C u_{\lceil\xi\rceil}\le C' u_R$，(10) 可以同 (5) 取小。大 $t$ 下，新项的前因子为 $O(t\,\delta\chi_\gamma)$，只用同一个真实温度。平均磁窗的宽度和单站权界均用在这一改善里。[同温整层磁尾 (2)](../../critical-3d-ising-non-gaussian-tangent/work/critical-ope-cutoff.md) · [易感率与真指数长 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

对锐长度用 (4) 后的单次出口上盖，对指数长度用 (5)、(10) 的较小者。合 (9)，每一枚允许的 $R,T$ 都满足
$$
 \frac R{1+L(\gamma)},\quad \frac R{\xi_{\rm ax}(\gamma)}
      \ \le C_{s_1}\,[1+\log(1+t)+t/T].                             \tag{11}
$$
固定 $s_1$ 后伸长壳不再引入 $\log T$ 的原报告概率费。式 (11) 的对数来自恢复冷热区域的两点前因子。对指数长度，当 $R\ge\xi$ 时还可保留更细的
$C_{s_1}[1+t/T+\log^+\!\min\{(1+t)^2,(\chi_\gamma/u_R)(1+t)^2\}]$。对数中的第二项在大 $t$ 时仍至少为 $ct$，因为 $\delta\chi_\gamma\ge 1/6$。故这项改进本身不消除对数的阶。

在每个充分近临界的实际温度，选 $u_r\asymp1/\delta$，用 (6)、(7) 的两份包络 $D(r),E(r)$。可以分别取
$$
        T_D=c_{s_1}D(r)^{-1/3},\qquad
        T_E=c_{s_1}[E(r)\log(e/E(r))]^{-1/2}.
$$
对每种 $T$ 都取 $R\asymp r[T\log(e+T)]^{2/3}$。反泡下盖保证 $R/r$ 至多为 $\log r$ 的固定次幂，因而 $u_R/u_r\asymp(R/r)^{3/2}$，并有 $t\asymp T\log(e+T)$。$T_D^2d_*^{2/3}$ 在此处受所定常数控制。对 $T_E$，在 $R^{2/3}\le j\le R$ 的平方噪声按 (7) 前的三项求和至多 $C E(r)\log(e/E(r))$。短壳条件尾 (7) 的误差只用了这项对任意确定终端向量的平方噪声上盖，故以此公共上盖代 $\Xi_R$ 可在该 $R$ 直接实施同一试验。这里不要求 $R$ 是末端纪录；若只读该尺度的 $d_*$，更强噪声仍只在已证纪录使用。于是
$$
 \frac{\min\{1+L(c-\delta),\xi_{\rm ax}(c-\delta)\}}{r_\delta}
   \ge c\max\left\{
     \frac{D(r_\delta)^{-2/9}}{[\log(e/D(r_\delta))]^{1/3}},
     \frac{E(r_\delta)^{-1/3}}{[\log(e/E(r_\delta))]^{2/3}}
                       \right\}.                                     \tag{12}
$$
这一选择在 (11) 的无额外输入上盖中达到最优量级。事实上 $t\le T\log(e+T)$ 时，$t^{2/3}/[1+\log(1+t)]$ 在大 $t$ 递增；超过该处则 $t^{2/3}/(t/T)$ 递减。故最优比值为 $\asymp T^{2/3}/[\log(e+T)]^{1/3}$，若只选 $t\asymp T$ 将多失一个 $[\log(e+T)]^{2/3}$。式 (12) 对 (8) 的每批好热温也同时成立。

若已测得全尾 $d^\square_{C_0R}\le C(\log R)^{-\rho}$，$0<\rho\le1$，则 (12) 的后一项给 $\xi_{\rm ax}(c-\delta)/r_\delta\gtrsim [\log(1/\delta)]^{\rho/3}/[\log\log(1/\delta)]^{2/3}$。因此相对半方差窗，新增排除 $\alpha/3+\rho/6\le\lambda<\rho/3$ 的纯对数上盖，非空条件为 $\alpha<\rho/2$；相对本页先前 (7)，还需扣除已排除的 $\lambda<4\rho/15$。在 $\lambda=\rho/3$，若沿任何温列还除以 $[\log\log(1/\delta)]^{2/3+\eta}$、$\eta>0$ 固定，也与 (12) 不相容。没有对 $d$ 给出此速率时，结论为 (9)–(12) 的实际缺口与温度关系。
