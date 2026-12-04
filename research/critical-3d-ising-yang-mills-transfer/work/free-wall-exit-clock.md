# 用自由壁的真实温度增量控制盒心出口

取精确临界的三维最近邻模型，假设齐次轴向二点 $q(r)\asymp r^{-3/2}\ell(r)$，$\ell>0$ 慢变。记 $u_R=\sum_{Q_R}G_c$、$H_R=u_R/R^{3/2}$、$J_R=H_R^2$，$c=\beta_c$。自由半空间的两个边面站之间记 $h_\beta(z)=G_{\mathbb H,\beta}((0,0),(z,0))$，$z\in\mathbb Z^2$。另记 $m_R$ 为原临界自由立方的盒心 Simon–Lieb 出口总量。对每个充分大的整数 $R$ 有
$$
              m_R^2\le C R u_R h_c(4Re_1).                              \tag{1}
$$
确实，盒各面的磁通量相等，各自由同尺度半空间的面到体磁通 $\Phi_R$ 从上支配。已有的面内反射及体内二访比较给 $\Phi_R^2\le C R u_R h_c(4Re_1)$。该证明需要的过去侧 $u_s/u_R\le C(s/R)^a$、$a>1$ 在此可对所有 $R$ 由慢变取任意 $1<a<3/2$。深处两点的传播及二维层行和因而也在每个半径成立。[自由面磁通的原图比较 (1)](../../critical-3d-ising-free-tangent/work/defect-plane-propagator.md#横向分离的自由面二点下界) · [厚壳中的盒心出口判据 (9)](separator-root-occupation.md#厚壳中只测盒心的出口总量)

所以若 $\liminf_R R u_Rh_c(4Re_1)<\infty$，原场已有非高斯子列。全高斯则要求 $R^{5/2}\ell(R)h_c(Re_1)\to\infty$。特别，体面二点同时为互补幂 $r^{-3/2}\ell(r)$ 和 $r^{-5/2}/\ell(r)$，各带常数倍上盖的情形已足以排除全高斯。下面把 (1) 的临界量换成同一对表面站所属宏观壳上的真实热增量。

## 相隔固定倍率的壳可吸收温度下端

令 $R_j=2^j$，$E_j=\{z:R_j\le|z|_\infty<2R_j\}$。固定充分大的 $K$，对每个 $j$ 可任选一个实际 $\beta_j<c$ 使齐次轴向指数长度 $\xi(\beta_j)\le R_j/K$。定义
$$
 A_j=R_j u_{R_j}h_c(4R_j e_1),\qquad
 Z_j=\frac{u_{R_j}}{R_j}\sum_{z\in E_j}[h_c(z)-h_{\beta_j}(z)] .
$$
有
$$
 A_j\le\tfrac12 A_{j-3}+C Z_j,\qquad
 \liminf_{n\to\infty}\frac1n\sum_{j=j_0}^n Z_j<\infty
 \quad\Longrightarrow\quad\text{原临界非高斯子列存在}.                  \tag{2}
$$
面内 MMS 给 $h_c(z)\ge h_c(4R_j e_1)$ 于整壳。沿面切向平移的正谱及 MMS 给 $h_{\beta_j}(z)\le e^{-R_j/(2\xi(\beta_j))}h_c(R_je_1/2)$：半空间轴向谱的质量下端至少为 $1/\xi(\beta_j)$，这由 GKS 对全格指数二点的上盖得到。对 $E_j$ 求和，其大小与 $R_j^2$ 可比。$R_ju_{R_j}/(R_{j-3}u_{R_{j-3}})$ 有统一上盖，选大 $K$ 即得第一式。对 $j$ 求和会吸收一半先前的总量，故第二式使一列 $A_j$ 有界，再应用 (1) 和盒心出口判据。这里全程保留普通自由盒的出口，取出图的六个面都与磁根相距 $R_j$。[半空间的面内反射和轴向二点](../../critical-3d-ising-free-tangent/work/defect-plane-propagator.md)

只在一列半径上测量也可使用：若全高斯，则 $A_j\to\infty$。在充分晚的前缀新高 $j$ 上，(2) 迫出 $Z_j\ge c A_j\to\infty$。若所有大 $j$ 都有已知上盖，便不必辨认这些新高。各 $Z_j$ 是从 $\beta_j$ 到精确临界的同一半空间自由热历程的差，含的每一对端点都在一个宏观面壳。可以从有限半空间盒的逐键正温导积分，再取体积极限。用各端点的单调性可以直接取温差极限。

在此正则分支有一项仅按全格真实易感率定下温段的选择，
$$
       \chi(\beta_j,0)=v_j,\qquad
       v_j=\epsilon\,u_{R_j}/(1+J_{R_j}).                               \tag{3}
$$
相应温度确实满足 (2)。记 $P_R=R^{-1/2}\sum_{k\le R}(k+2)q(k)\asymp H_R$，已有三维长度界给 $\xi/R\le C[(v_jH_R/u_R)^{2/3}+\sqrt{(v_jH_R/u_R)(P_R+v_jH_R/u_R)}]$。取 $\epsilon$ 只依赖 $K$ 且足够小即可，$v_j\to\infty$。这一选择的壳半径与热端实际指数长度之比可取固定下限，吸收冷项无须再扩大一个 $\log R$ 倍。[实温指数长度上盖 (3) 及温差 (4)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

若真实自由面易感率 $s_\partial(c)=\sum_z h_c(z)<\infty$，可用总差 $s_\partial(c)-s_\partial(\beta_j)$ 上盖 (2) 的壳差。若 $s_\partial(c)-s_\partial(c-t)\le C t^\theta$、$\theta>1/3$，则 (3) 处 $t=R_j^{-3/2+o(1)}$，(2) 即闭合。对于 $q(r)\asymp r^{-3/2}(\log r)^\alpha$、$\alpha>0$，还可保留等号端点。写真实热幅 $\tau(v)=v[c-\beta(v)]$。若在 (3) 的温度上 $\tau(v_j)\lesssim(\log R_j)^a$，则
$$
 s_\partial(c)-s_\partial(c-t)
     \ \lesssim\ t^{1/3}[\log(1/t)]^{-b},\qquad
                 b\ge(4\alpha+a)/3                                   \tag{4}
$$
已经足够。确实 $v_j\asymp R_j^{3/2}(\log R_j)^{-\alpha}$、$u_R/R\asymp R^{1/2}(\log R)^\alpha$，所以代回 $Z_j$ 后对数幂为 $(4\alpha+a)/3-b$。原热幅的上盖 $\tau(v_j)\lesssim B_{R_j}\asymp(\log R_j)^{2\alpha+1}$ 给无需额外热时钟假设的门槛 $b\ge 2\alpha+1/3$。这项面热响应正则性尚未经三维原模型验证。若 $s_\partial(c)$ 发散，(2) 的有限壳读数仍有定义。[冷侧全格真实泡与热幅上盖](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md#温差与泡图在同一幅度上比较)

## 将普通冷见证升至临界时的内部费用

另可在真实 $\beta<c$ 先取得一个全为宏观出口的自由盒。设锐长度 $L$ 的见证满足 $\varphi_\beta(S)\le1/2$ 且直径至多 $2\lceil L\rceil$。在距离 $n(2\lceil L\rceil+1)$ 以外迭代正的 Simon–Lieb 核后对终点求和，得该区域的二点质量至多 $2^{-n}\chi(\beta,0)$。在 $R\le r\le2R$ 上平均实际自由立方的出口，每个站的边权至多计六次，故某个 $r$ 有 $m_{r,\beta}\le C[\chi(\beta,0)/R]\,2^{-\lfloor R/(2\lceil L\rceil+1)\rfloor}$。取 $R=C(1+L)[1+\log_+(\chi(\beta,0)/(1+L))]$，就有仅宏观出边且 $m_{r,\beta}\le1/2$ 的确定冷盒。

在所选自由盒中用 $W=\sum_{i\in\partial Q_r}w_i\sigma_i$ 读面，$w_i$ 为实际出口键数。写 $g_s=G_{Q_r,s}(0,W)$、$D_s=-\kappa_{4,Q_r,s}(\sigma_0,W,W,W)$、$b_s(t)=E_{Q_r,s,tW}\sigma_0$，$\Delta$ 表示从 $\beta$ 至 $c$ 的真实差。混合读出的两分量热公式给
$$
      e^{-t^2\Delta D/(6\Delta g)}
             \le \frac{\Delta b(t)}{t\Delta g}\le1 .                    \tag{5}
$$
具体地，第一枚外磁端固定为 $0$，第二枚按边界权 $W$ 取。沿热记录的质量 $d\Lambda$ 恰为 $\Delta g$。设 $X,Y$ 为在边界源 $W$ 上依次删除两个真实分量的方差损失，则 $\int (X+Y/3)\,d\Lambda=\Delta D/6$。用逐记录删域磁功上盖，再对同一个 $\Lambda$ 及剂量参数作 Jensen 即得 (5)。因 $X+Y/3\le V_{c,Q_r}(W)$，可取 $t=[2V_{c,Q_r}(W)]^{-1/2}$，得到 $\Delta g\le\sqrt{2eV_{c,Q_r}(W)}\,\Delta b(t)$。若自由面易感率有限，由六面方差的 Cauchy–Schwarz 与同面 GKS 有 $V_{c,Q_r}(W)\le C r^2s_\partial(c)$。于是取固定 $t=\kappa/r$ 只改常数，(5) 给这列确定冷盒一个真壁场检验：若 $r[b_c(\kappa/r)-b_\beta(\kappa/r)]$ 有界，则 $m_{r,c}$ 有界，(9) 的几何已在这些盒子上满足。全高斯会迫使该量在这列上发散，即使壁场本身趋于零。[同图增耦的有限剂量与删域磁功 (7)](thermal-screening-tail.md#有限剂量只需同一删除造成的四点损失)

但直接将冷见证的正跳核升温会产生一笔大的内部费用。具体可把 $S$ 内的临界键拆成强度 $\beta$ 和 $c-\beta$ 的两条平行物理键，外侧维持临界。在真实骨架首次使用额外内键或首次出 $S$ 时停止，按相应末键作前缀上盖。冷的内部前缀可由 $G_{S,\beta}$ 支配，故额外内键的总预算是 $\tanh(c-\beta)\sum_{u\in S}\deg_S(u)G_{S,\beta}(0,u)$。对普通冷见证，在首出不等式中保留未出 $S$ 的端点再对全格终点求和，得 $\sum_{u\in S}G_{S,\beta}(0,u)\ge(1-\varphi_\beta(S))\chi(\beta,0)$。取含根的连通分量，其内部度至少一（单站在近临界不可能是这样的见证）。因 $(c-\beta)\chi(\beta,0)\to\infty$，这套不保留延续信息的纯正内跳账不能支付原临界壳。它与在精确临界直接选 DCP 折叠域、或对固定短跳核作指数停时的条件不同。[真实骨架的前缀比较](critical-flux-feedback.md#首出边本身受自由磁通量控制) · [既有短跳与出界停时](../../critical-3d-ising-lorentzian/work/optimized-shell-exit.md) · [冷侧热幅的严格发散](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)
