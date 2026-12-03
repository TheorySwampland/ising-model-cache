# 有限费用曲率锚的实温度与库仑尺度窗

在三维最近邻、精确临界、零场无限自由态的 $p_*=3/2$ 分支，取[全频幂下盖 (2)](thermal-spectrum.md)在 $\theta=3/4$ 的**同一列**原曲率半径 $R$。记 $q_\beta(r)=G_\beta(re_1)$、$c=\beta_c$，并置

$$
 U=\chi_R(c),\quad J_R=\sum_{j\le R}(j+2)q_c(j),\quad
 H=U/R^{3/2},\quad P=J_R/\sqrt R,\quad E=HP .
$$

假设此列的 $E\le E_0<\infty$。由 Duminil-Copin–Panis 下界与 MMS 有 $E\gtrsim1$、$H^2\lesssim E$。若 $P$ 有界于某进一步子列，则临界切核为 GFF，滤波均值为一，与 $3/4$ 矛盾。因此 $H\to0,\ P\to\infty$。旧有限费用定理保证原锚的临界切核有严格正库仑极点；无空间接触时必须是 GFF，故这枚形状还必须有正接触质量。其余质量谱仍可存在。[有限费用与无接触的等号场](../../critical-3d-ising-lorentzian/work/gaussian-scale-orbit.md) · [有界平面质量的原 GFF 定理](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

从该锚定义两个**实际格距**

$$
             r_-=\frac{U}{J_R}=\frac{R H^2}{E},
             \qquad S_R=\frac R{H^2}.
$$

二者取整不影响以下估计。因 $p_*=3/2$ 有 $U=R^{3/2+o(1)}$，二者均趋无穷。以下可比常数允许依赖 $E_0$。

## 在显式上端之前恢复原临界 GFF

在 $1\le D\le H^{-2}$ 上一致有

$$
 \chi_{\lfloor DR\rfloor}(c)\asymp D^2 U,\qquad
 q_c(\lfloor DR\rfloor)\asymp \frac{U}{D R^3},\qquad
 E_{\lfloor DR\rfloor}:=\frac{\chi_{\lfloor DR\rfloor}J_{\lfloor DR\rfloor}}
                                 {\lfloor DR\rfloor^2}\lesssim1 .     \tag{1}
$$

沿这段内**任意** $D=D_R\to\infty$，原临界磁化场按自身方差归一趋向同一个无质量 GFF。由此将有限费用切向向大尺度流到 GFF 的先后极限，扩为一段长度由原磁幅度指定的原尺度窗。

滑动红外及 MMS 给 $q_c(n)\le C U/(R^2 n)$ 于 $n\ge R$，故

$$
      J_{4DR}\le J_R+C D U/R,\qquad u_{4DR}\le C D^2 U .
$$

临界或亚临界，只要 $\lfloor DR\rfloor$ 在该温度的锐长度内，Duminil-Copin–Panis 的点态下界因此给

$$
             q_\beta(\lfloor DR\rfloor)
               \ge \frac{c_1 U}{D R^3(E+D H^2)}\qquad(D\ge1).       \tag{2}
$$

在临界取此式及 MMS 内球即得 (1)；将 $J_{DR}$ 的上盖代回费用得末式。取任意膨胀 $D_R\to\infty$。对每个固定 $0<a<1$，上述窗中 $\chi_{aD_R R}/\chi_{D_R R}\le C a^2$。实际切核因而无原点接触，而 (1) 给同一尺度的有限费用，旧定理直接辨认 GFF。右端 $S=S_R$ 有 $H_S,P_S\asymp1$。还可读出其平面轮廓里来自原小半径的份额。取子列使 $E\to e$、$S^{3/2}q_c(\lfloor S\rfloor)\to\lambda>0$，则对每个固定 $s>0$ 有

$$
                J_{\lfloor s S\rfloor}/\sqrt S\longrightarrow e+\lambda s .
                                                                         \tag{3}
$$

确实 $J_R/\sqrt S=E$，且从 $R$ 到 $\epsilon S$ 的增量除以 $\sqrt S$ 至多 $C\epsilon$。在 $[\epsilon S,sS]$ 按格距求和，GFF 的穿孔空间点值收敛给 $\lambda(s-\epsilon)$；最后送 $\epsilon\downarrow0$。故平面轮廓的常数项恰是先前曲率锚的费用极限。两端由公式 $S=R/H^2$ 相联。[滑动红外及原有限费用轨道](../../critical-3d-ising-lorentzian/work/gaussian-scale-orbit.md) · [有界 $P$ 的平面轮廓 (1)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

## 同一原易感率钟的平方根增长区间

取实际亚临界温度 $\beta(w)$，令 $w=\chi(\beta)=VU$。在 $A_0\le V\le H^{-4}$ 上，$A_0$ 为充分大的固定常数，有

$$
          \xi_{\beta(w)}\asymp R\sqrt V,\qquad
          \bigl(\mathbb E_{G_\beta/w}|X|_2^p\bigr)^{1/p}
                        \asymp_p R\sqrt V \quad(p>0).                 \tag{4}
$$

更一般地，$V\ge A_0$ 时有 $\xi_\beta/R\le C(\sqrt V+H^2 V)$。由 $w\le C u_{\lceil\xi_\beta\rceil}$ 和滑动红外得反向 $\xi_\beta/R\gtrsim\sqrt V$。在 $r=\lfloor c_2\xi_\beta\rfloor$，选小的绝对 $c_2>0$ 使原锐长度界适用。$A_0$ 可取到保证 $r\ge R$。由 (2) 和 $w\ge c r^3 q_\beta(r)$，写 $D=r/R$ 即有 $V\gtrsim D^2/(E+D H^2)$，解得所称上盖。在 (4) 的整个实际窗内 $H^2 V\le\sqrt V$。正阶矩上盖来自原转移的指数尾，下盖用在 $aR\sqrt V$ 以内的磁质量至多 $C a^2 VU$（固定足够小的 $a$，并可加大 $A_0$）。这些结论不需选取一列另行匹配的温度。[无对数的真实端点矩与长度 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

例如记 $\ell_w^2=\mathbb E_{G_\beta/w}|X|_2^2$；从有向相邻格根抽两条磁腿，$Z=X_1+e+X_2$ 为两外端位移，$S_{\rm sep}$ 为两份有源电流在并图分离的事件。在 (4) 的任一 $w_1<w_2$ 子区间有

$$
 \left|\int_{w_1}^{w_2}
       \left(\frac{\mathbb E_w[|Z|_2^2\mid S_{\rm sep}]}{\ell_w^2}-2\right)
                              \frac{dw}{w}\right|\le C .             \tag{5}
$$

真实热微分使左端等于 $|\log[(\ell_{w_2}^2/w_2)/(\ell_{w_1}^2/w_1)]|$，由 (4) 得证。特别是在该锚承担的长对数温段上，净二阶矩超额的对数平均必趋零。对真实易感率减半试验，平方磁端抽样的成功率为 $a(w)=\ell_{w/2}^2/(2\ell_w^2)$；该区间任意 $m\to\infty$ 个连续翻倍步的几何平均均趋于 $1/4$。在 $p_*=3/2$ 的全部时钟上 $\ell_w=w^{2/3+o(1)}$（端点幂包络和 DCP 上盖），故从固定起点的全前缀成功率几何平均是 $2^{-7/3}$。两种量词可相容，但在有界费用曲率锚内的偏置无法由此前缀平均替代。[真实热动能恒等式 (4)–(5)](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md) · [易感率减半的真实概率](../../critical-3d-ising-free-tangent/work/thermal-halving-geometry.md) · [长度与易感率上盖 (6)](../../critical-3d-ising-free-tangent/work/massive-pole-weight.md)

## 普通磁端与平方磁端位于不同尺度

在 (4) 的同一温度，记 $B(\beta)=\sum_xG_\beta(x)^2$。则

$$
 \begin{aligned}
 B_{\lfloor C r_-\rfloor}(\beta)&\ \gtrsim\ J_R^3/U\ \asymp\ H^{-4},\\
 \frac{\sum_{|x|_\infty>k r_-}G_\beta(x)^2}{B(\beta)}
             &\ \le C(k^{-3}+H^4) \qquad(k\ge1).
 \end{aligned}                                                        \tag{6}
$$

第一行也适用于更广的 $\xi_\beta\ge R/4$，包括临界。取 $s=c_3R$ 为锐长度内半径。因 $q_\beta(\lfloor s\rfloor)\le C U/R^3$，DCP 下界迫使 $u_{4s}(\beta)+s J_{4s}(\beta)\gtrsim R^3/U$。第一项至多 $C U$，而 $U^2/R^3=H^2\to0$，故 $J_{4s}(\beta)\gtrsim R^2/U\asymp J_R$。在 $[k r_-,4s]$ 上用 $q_\beta(j)\le CU/j^3$，这段对 $J_{4s}(\beta)$ 的贡献至多 $C J_R/k$。选固定的大 $k$，保留下段及用 Cauchy–Schwarz，有 $J_R^2\lesssim r_- B_{C r_-}(\beta)$；这里用 MMS 将 $\sum_{j\le C r_-} j^2 q_\beta(j)^2$ 支付给立方泡。代入 $r_-=U/J_R$ 得第一行。

从 $k r_-$ 到 $2R$ 的平方尾至多 $C U^2/(k r_-)^3=C k^{-3} J_R^3/U$。在 $|x|_\infty>2R$ 用实际轴转移的指数移位、MMS 和 (1) 的原红外上盖，得 $G_\beta(x)\le C U (R^2|x|_\infty)^{-1}\exp[-c|x|_\infty/\xi_\beta]$。故该区总泡至多 $C H^2(\xi_\beta/R)\le C$。这证明 (6)。在原临界内盒还总有 $u_{\epsilon r_-}(c)\le C\epsilon U$，因为 $u_s(c)\le Cs J_s$。若 $B_R H^4\to\infty$，上述到 $R$ 的平方尾界进一步表明，可选 $k_R\downarrow0$，使 $Q_{k_R r_-}$ 含临界 $B_R$ 的 $1-o(1)$ 而仅含 $o(U)$ 磁质量。例如缓选 $k_R$ 使 $k_R^{-3}=o(B_R H^4)$、$k_R r_-\to\infty$。此结论只用原临界内盒，未给同一温度下的长臂相遇率。

这还确定了 (4) 的同一温度处普通磁端的**调和半径**。用 MMS 将 $\sum_x G_\beta(x)/(1+|x|_2)$ 与 $\sum_{j\ge0}(j+2)q_\beta(j)$ 作两侧比较。后者的 $R$ 内部分已夹在 $J_R$ 的两个正倍数之间；外部由指数移位及红外上盖至多 $C U\xi_\beta/R^2\lesssim J_R H^2\sqrt V\lesssim J_R$。故

$$
 \bigl(\mathbb E_{G_\beta/w}(1+|X|_2)^{-1}\bigr)^{-1}
       \asymp V r_-,\qquad
 \ell_w\,\mathbb E_{G_\beta/w}(1+|X|_2)^{-1}
       \asymp \frac{1}{H^2\sqrt V}
       \asymp \frac{\ell_w^3}{w^2}.                                \tag{6a}
$$

所以这段实际历程在起端须有两个尺度相差发散，至 $V=H^{-4}$ 时二者又相当。右侧表明 DCP 的原热半径上盖在此段取到常数倍。中项也等于易感率减半时在真实辅助根簇内标点的反距离读数。[辅助根簇的实测半径式 (4)–(5)](../../critical-3d-ising-free-tangent/work/thermal-halving-geometry.md)

## 去掉依赖总泡的裸两腿费用

仍在 (4) 的温段，令 $W_R(z)=\exp(-|z|_2^2/R^2)$，用 $X_1,X_2$ 独立按 $G_\beta/w$ 抽取，自由有向近邻步 $e$ 与两端独立。没有按 $S_{\rm sep}$ 筛选时，整段有**双侧**可比式

$$
          c V^{-3/2}\ \le\ p_R^{\rm free}(w):=\mathbb E_w W_R(Z)
                              \ \le C V^{-3/2}.                       \tag{7}
$$

上盖可将每条腿按边长 $R$ 的整块求和。块指标 $j\in\mathbb Z^3$ 的磁质量 $m_j$ 至多 $C U(1+|j|)^{-1}e^{-c|j|R/\xi_\beta}$（中央有限个块用 $u_{C R}\lesssim U$）。核 $W_R(X_1+e+X_2)$ 给可和块卷积的上盖 $C e^{-c|i+j|^2}$。故未规范的双腿总权至多 $C\sum_j m_j^2\le C U^2(1+\xi_\beta/R)$。下盖在 $c_4 R\sqrt V\le |x|_\infty\le2c_4R\sqrt V$ 抽一端，再让另一端落在 $-x+Q_{R/4}$。$c_4$ 小、$A_0$ 大可使这些腿的 $\ell^1$ 半径都在锐长度内，且大于 $R$。(2) 和 $H^2\sqrt V\le1$ 使每腿至少 $c U/(R^3\sqrt V)$。两次求和有 $c(R\sqrt V)^3 R^3$ 项，各付正常数的空间权，合计至少 $cU^2\sqrt V$。除以 $w^2$ 即得。对更冷的 $V\ge H^{-4}$，只用这份上盖和一般长度比较仍给 $p_R^{\rm free}(w)\le C(V^{-3/2}+H^2/V)$。

用原空间窗倾斜后，两根分离概率相对于普通分离概率的比值记为

$$
    b_R(w)=
       \frac{\mathbb E_w[W_R(Z){\bf1}_{S_{\rm sep}}]}
            {p_R^{\rm free}(w)\Pr_w(S_{\rm sep})}.
$$

这是一枚物理同温读数。条件于分离的核均值为 $p_R^{\rm free}(w)b_R(w)$，在易感率时钟上的尾积分恰为原宽窗热损失。[正的端点热钟 (11)–(14)](thermal-spectrum.md)

特别若 $B_R H^4$ 有界，$V=H^{-4}$ 时 $t=(c-\beta)U\le C[B_R H^4+H^4]$，故上端已恢复临界四个动量和临界空间窗。在这组实际曲率锚上，只要存在 $\gamma>0$ 和固定 $C$，使 $A_0\le V\le H^{-4}$ 内 $b_R(VU)\le C V^{1/2-\gamma}$，就有

$$
  \limsup_R
  \frac{\sum_z W_R(z)[G_c(z)-G_{\beta(AU)}(z)]}
       {\sum_z W_R(z)G_c(z)}
                         \le C_\gamma A^{-\gamma}
                         \qquad(A\ge A_0).                            \tag{8}
$$

的确只须将 (7) 乘上所给比值、对 $dV$ 从 $A$ 积至 $H^{-4}$，再付上端的 $o(1)$。固定足够大 $A$ 即可满足四频端点的既有误差门槛；此时 $\xi_{\beta(AU)}\lesssim R\sqrt A$，可以使用要求固定长度倍率的内部平滑估计。反过来，若此子类上空间窗尾的两次取限不为零，则有进一步的真实 $R$ 和 $V_R\to\infty$、$V_R\le H^{-4}$，使 $\limsup \log b_R(V_RU)/\log V_R\ge1/2$；否则对某个较小固定幂有统一上盖，便由 (8) 矛盾。$B_R H^4$ 不有界时可分取趋于无穷的子列，(6) 后给出的深层泡与磁质量分离适用于它。证明未排除这类历史，也未在任何分支预设真实分离倾斜只有常数费用。

## 轴向四频在固定长度温带内已有正净增量

若 $B_RH^4\le B_0<\infty$，可以不估计 $b_R(w)$，改选一个轴向滤波。存在仅依这组锚的上界的常数 $0<d<D<\infty,\ c_*>0$、固定易感率倍率 $V_*<\infty$，及只在四个正法向动量取值的线性泛函 $\mathcal T_h$，使每个充分大的所选 $R$ 有

$$
     U\int_{\beta_d(R)}^{\beta(V_*U)}
                 \mathcal T_h e_\beta\,d\beta\ \ge c_*,
      \qquad dR<\xi_\beta\le DR
             \quad\bigl(\beta_d(R)<\beta\le\beta(V_*U)\bigr).       \tag{9}
$$

其中 $\beta_d(R)=\sup\{\beta<c:\xi_\beta\le dR\}$。$\mathcal T_h$ 消去常数与原格动能。该带内四个真实结构因子均至少为 $c_d U$，且 $w$-钟长度至多 $V_* U$，可使用[等易感率速度比较 (9)–(10)](kinetic-remainder.md)支付平滑内部插入。这里在一个实际的有限长度倍率处读到了正曲率；没有要求该处的谱等于临界谱，也没有用 (8) 的额外概率假设。

**同温接触的质量。** 在 $\xi_\beta\ge R$ 的全部温度，(6) 证明中已在 $j\le k r_-$ 保留至少 $c_0 J_R$ 的同温 $(j+2)q_\beta(j)$ 权，其中 $k,c_0>0$ 固定。$j\le\epsilon r_-$ 的权至多

$$
        C\sqrt{\epsilon r_- B_R}\le C_{E_0,B_0}\sqrt\epsilon\,J_R ,
       \qquad r_- B_R/J_R^2=B_R H^4/E^3 .
$$

取固定的小 $\epsilon$，中间的半径 $\epsilon r_-\le j\le k r_-$ 仍有 $c_0J_R/2$ 权。对其再乘 $j$，用 $\ell^1$ 球壳和 MMS，即得

$$
                   \chi_{\lceil k r_-\rceil}(\beta)
                             \ge c_2 r_- J_R=c_2 U .                \tag{10}
$$

因为 $r_-/R\to0$，这份空间接触在整段真实长长度温度都保留。同时，若 $\xi_\beta/R\to\infty$，对每个固定 $a\ge1$，(2) 在 $aR$ 的内接球上给 $\liminf_R\chi_{\lfloor aR\rfloor}(\beta)/U\ge c_3 a^2$，其中 $c_3$ 与 $a$ 无关。此处先固定 $a$ 再送 $R$，故 $aH^2\to0$，且该球仍在真实锐长度内。两个下界在同一温度使用。

**从盒磁质量到轴动量。** 置 $g_\beta(s)=\widehat G_\beta(2\arcsin(\sqrt{s}/(2R))e_3)$、$q_\beta(s)=1/g_\beta(s)$，本节 $q_\beta$ 专指该逆谱，横向动量精确取零。亚临界下绝对可和，不含选择纤维代表的问题。对于所有充分小的 $k>0$、$r=\lfloor1/k\rfloor$，近临界温度一致有

$$
         c_4\,\chi_r(\beta)\le\widehat G_\beta(ke_3)
                                      \le C_4\chi_r(\beta)+C_4 .    \tag{11}
$$

给空间二点乘正高斯窗并作 Fourier 变换，可将 $\chi_r(\beta)$ 与 $r^3\int e^{-c r^2|p|^2}\widehat G_\beta(p)\,dp$ 作统一比较（高斯可按 Brillouin 区周期化，固定指数常数不影响可比性）；空间外壳用 MMS 支付。在动量空间逐坐标的转移单调性给 $\widehat G_\beta(p)\le\widehat G_\beta(\|p\|_\infty e_3)$。沿该轴，各 Poisson 核的比值又把后项上盖为 $C\max\{1,k^2/\|p\|_\infty^2\}\widehat G_\beta(k e_3)$。在三维积分，得 (11) 左侧。反向只留 $\|p\|_1\le k$，由原动量比较 $\widehat G_\beta(p)\ge\widehat G_\beta(k e_3)-C/\beta$，得右侧。此步骤在每个真实亚临界温度比较正的频率平均，未将实空间的点态下盖直接作 Fourier 变换。[原动量推论 5.5 及式 (5.27)–(5.30)](https://arxiv.org/html/1912.07973v4#S5.SS3)

在 $\xi_\beta/R\to\infty$ 的任一原尺度列上，将磁转移按 $s=1$ 倾斜，记 $X=[1+2R^2(\cosh\mathcal E-1)]^{-1}\in[0,1]$，$\mathcal E$ 为真实时间转移能量。沿任一进一步子列可取概率弱极限 $\pi$，原格精确核比给

$$
   F(s)=\lim \frac{g_\beta(s)}{g_\beta(1)}
      =\int_0^1\frac{\pi(dx)}{1+(s-1)x}
      \ge c_5\max\{1,1/s\}\qquad(s>0).                            \tag{12}
$$

这里 $g_\beta(1)\le C U$ 由 (11) 右侧及 GKS。每个固定 $s\ge1$ 的空间半径 $\asymp R/\sqrt s$ 最终包含 $k r_-$，故 (10) 和 (11) 给不依 $s$ 的分子下盖。每个固定 $s\le1$ 则用 $a\asymp1/\sqrt s$ 的磁质量下盖及 (11)；取整只改绝对常数。由支配收敛，$\lim_{s\to\infty}F(s)=\pi(\{0\})$、$\lim_{s\downarrow0}sF(s)=\pi(\{1\})$。故同一极限的两个端点各有至少 $c_5$ 质量，方差至少 $c_5^2$（用两个独立副本之差的平方）。这个轴向结论不需要变温切核旋转不变。这些原子描述放缩转移变量，固定亚临界温度自身仍有正质量隙。

**在有限倍率处结账。** 取 $\nu=c_5^2/2$。证明 (12) 的量词蕴含有某个固定 $A<\infty$，使所有充分大所选 $R$ 与 $\xi_\beta\ge AR$ 均有 $\operatorname{Var}_\beta X\ge\nu$。否则可对递增整数 $j$ 各取任意晚的反例 $R_j$ 且 $\xi_{\beta_j}\ge jR_j$，它的任何概率弱聚点均与 (12) 矛盾。取固定 $V_*$ 足够大，(4) 的下盖保证 $\xi_{\beta(V_*U)}\ge AR$，其上盖又给 $\xi_{\beta(V_*U)}\le DR$，$D$ 固定。

在 $s=1$ 写 $A_2=-q''/2,\ B_3=q'''/6$。对所有真实温度有 $A_2/q=\operatorname{Var}X$、$B_3/q=\mathbb E[X(X-\mathbb EX)^2]\ge(\operatorname{Var}X)^2/\mathbb EX$，后者沿用同一原格 Schur 补或 Cauchy–Schwarz。取 $\alpha=\nu/2$，在 $\beta(V_*U)$ 有 $(B_3-\alpha A_2)/q\ge\nu^2/2$，因 $\mathbb EX\le1$。在四个固定节点 $s_i=1+ih$ 上改用差商

$$
 A_{2,h}=-[s_0,s_1,s_2]q,\qquad B_{3,h}=[s_0,s_1,s_2,s_3]q,
 \qquad \mathcal T_h=B_{3,h}-\alpha A_{2,h}.
$$

由 $0\le X\le1$ 的统一导数界，先定足够小的 $h$ 使冷端 $\mathcal T_h q/q(1)\ge\nu^2/4$。热端取固定 $d>0$ 使 $d^2<\alpha$；当 $\xi_\beta\le dR$，原轴转移的法向质量参数 $t$ 全部不低于 $R^2/\xi_\beta^2$。原一维 Stieltjes 倒数的正差商表示给 $0\le B_{3,h}\le(s_3+R^2/\xi_\beta^2)^{-1} A_{2,h}$，所以 $\mathcal T_h q\le0$；按温度从左延到所定 $\beta_d(R)$。在轴上 $\lambda=s/R^2$ 精确仿射，原微分 $\partial_\beta q=\lambda-6+e_\beta$ 积分即得 (9)，用 $q_{\beta(V_*U)}(1)\ge c/U$。在 $dR\le\xi_\beta\le DR$ 内用较小的 $c_d R$ 在锐长度内实行 DCP，取分母上盖 $C_d[U+RJ_R]$ 即有 $\chi_{c_d R}(\beta)\ge c'_d U$；(11) 从下控制四个轴向 $g_\beta(s_i)$。因此真实带上的等易感率速度比较适用，余项是**最近邻步与平滑步各自条件于分离的磁端位置律之差**。[有隙热侧差商符号及相同易感率速度的平滑估计](kinetic-remainder.md)

(9) 的适用范围还可用更小的原磁输入表达。令 $\tau_R$ 是在 $j/r_-$ 放质量 $(j+2)G_c(je_1)/J_R$（$j\le R$）的概率。其上尾至多 $C/k$ 于 $j>kr_-$，故沿所选锚紧。上面唯一使用 $B_RH^4\le B_0$ 的地方，是在 (10) 前把 $j\ll r_-$ 的 $J$ 权压到 $c_0J_R/2$。只要 $\tau_R$ 的某个弱极限在原点质量小于该同温下盖 $c_0$，沿这一子列也可取小的固定 $\epsilon$ 得到 (9)。所以仍会挡住此接法的有限费用曲率锚，必须有一份**固定正比例的原平面磁历史**落在 $o(r_-)$，而该处只含 $o(U)$ 原体磁质量，并须有 $B_R H^4\to\infty$（沿相应子列）。这些都是原格两点量，未假定它们在所有边际锚上可同时排除。

**实际温段内的占比与固定探针。** 将 (9) 换到易感率钟，写 $I_R=[\chi(\beta_d),V_*U]$。这个区间长度至多 $V_*U$。若 $\mathcal T_h q=\sum_i a_i q(s_i)$、$g_i=g_\beta(s_i)$，置

$$
       f_w(z)=\sum_i a_i(g_0/g_i)^2\cos(k_{i,R}z_3),\qquad
       k_{i,R}=2\arcsin(\sqrt{s_i}/(2R)).
$$

同一转移纤维给 $g_0/g_i\le s_i/s_0$，故 $f_w$ 一致有界。普通磁端有 $\mathbb E_w f_w(Z)=0$，因为各余弦均值为 $\varphi(k_{i,R}e_3)(g_i/w)^2$ 而 $\mathcal T_h\varphi=0$。有源热时钟给

$$
      -U\int_{I_R}\mathbb E_w[f_w(Z)\mid S_{\rm sep}]
                                   \frac{dw}{g_0^2}\ \ge c_* .       \tag{13}
$$

因 $g_0\ge c_dU$，存在与 $R$ 无关的 $\kappa>0$，使 $-\mathbb E_w[f_w\mid S_{\rm sep}]\ge\kappa$ 的实际时刻总长度至少 $\kappa U$。否则小读数部分至多花 $C V_*\kappa$，大读数部分至多花 $C\kappa\sup_w\|f_w\|_\infty$，与 (13) 矛盾。将四项分别扣掉普通均值再相加没有改变 $f_w$。按四个频率及偏差正、负号分组，再抽一条尺度子列，可固定同一 $i$ 和同一符号，使相应的单个余弦在至少 $\kappa' U$ 历时上都有固定正差。由 [同速平滑步的真实换源估计](kinetic-remainder.md)，固定小 $\epsilon$ 先令 $R\to\infty$，平滑步条件于分离时的余弦均值与其普通独立磁腿值一致相差 $o(1)$；后者与最近邻步的普通值相差 $O(\epsilon^2)$。故在这些时刻也得到最近邻步和平滑步的条件磁端之间的固定偏差。

这种差可用一个与 $R$ 无关的光滑紧支撑函数在 $Z/R$ 上读到。对任何 $T>1$，由按 $w$ 求导的原正时钟及带末温度的实际指数长度，

$$
      \int_{I_R}\Pr_w(|Z|>TR\mid S_{\rm sep})\,dw
          \le\sum_{|z|>TR}G_{\beta(V_*U)}(z)\le C U e^{-cT}.
$$

普通两磁腿的相同尾界在段上逐点成立。取固定大 $T$，Markov 使所选时刻中除去小比例后，两种读数都可乘一个等于一于 $Q_T$ 的固定光滑截断。在此支撑上 $k_{i,R}z_3$ 与 $\sqrt{s_i}\,z_3/R$ 相差 $o(1)$。由此得到最近邻步分离条件相对于普通磁腿的**固定宏观端点读数**，其偏差和所占 $dw/U$ 均有严格正下界。分离事件自身可以稀有；本结论没有把此条件律与原零场四根宽磁源的 Binder 读数等同。
