# 穿壁根的少次访问与两侧自由磁势

在三维精确临界零场，令 $P=\partial Q_R$，两枚正体源 $f,g$ 分别在壁内外，且都有固定宏观余量。用全格宽窗的方差归一，使 $Z=G(f,g)\ge c>0$，$G(f,f)+G(g,g)\le C$。记 $L=\rho(G|_P)\asymp u_R/R$，其中 $u_R=\sum_{Q_R}G$。从原 $fg$ 源电流及一份独立真空读穿壁根 $K$ 和 $N=|K\cap P|$，写 $b=EN\asymp L$。按一访磁权 $(Gf)(z)(Gg)(z)/(bZ)$ 抽壁站 $z$，再抽两枚独立本色 $fz,z g$ 电流，$N_z$ 是两色并图在壁上的足迹数。这份律记为 $\Pr_\star$。[原壁站的磁权与换源 (1)](separator-root-occupation.md#对访问数去偏置)

令 $H_\partial(j)=\langle\sigma_0\sigma_{je_1}\rangle_{\mathbb H}^{\rm f}$ 为自由半空间内两枚表面站的轴向二点。取固定几何常数 $c_2>0$，记 $E_R=R^2 H_\partial(\lfloor c_2R\rfloor)$。在有固定深体磁腿下盖的壳增长记录，例如 $q(r)\asymp r^{-3/2}\ell(r)$、$\ell>0$ 慢变的全部大尺度，有
$$
 \begin{split}
 \Pr(N\le n)&\le C\min\{1,\sqrt{n E_R}\},\\
 \Pr_\star(N_z\le n)&\le C\frac{n}{b}\min\{1,\sqrt{n E_R}\}
                                \qquad(n\ge1).                         \tag{1}
 \end{split}
$$
若两体球各放在自己的一枚立方壁内，两壁相距 $cR$，则对它们的并集及相应的 $N,b,N_z$，两式中的 $\sqrt{nE_R}$ 均可换成 $nE_R$。仍用事前给定的格壁与两端。立方壁的有限并保留面积行和上盖，若协方差切核的逆有非零跳跃，直接从一端球跳至另一端球仍给与壁上剂量无关的正剩余。[闭壁有限剂量及两球跳跃 (11)–(13)](antisymmetric-plane-transport.md#闭合格壁上必访而只访低阶次数的根)

特别地，若自由面二点可和，则 $E_R\to0$。这是面内 MMS 与半径 $c_2R$ 的二维壳计数所得。全部 $n=o(E_R^{-1})$ 的层上，(1) 都使未偏置概率趋零，Palm 概率为 $o(n/b)$。仅需所选半径的 $R^2H_\partial(c_2R)\to0$ 也有同样结论。例如 $H_\partial(r)\le r^{-2-\kappa+o(1)}$ 时可取所有 $n\le R^{\kappa-\epsilon}$，$0<\epsilon<\kappa$ 固定。在宏观门槛 $n=\lfloor\delta L\rfloor$，若另有 $L E_R=O(1)$，单壁交付 $\Pr_\star(N_z\le n)\lesssim\delta^{3/2}$，双壁交付 $O(\delta^2)$。单独的可和性没有给出 $L E_R=O(1)$。

## 在同一张清除余图从两端走向壁

先取有限自由图，以下 $L>0$ 可任意预定。设 $I_-,I_+$ 分别包含两源，互不相交，它们各自的出界站都在 $P$；单壁可用其内、外两侧，双壁可用两枚内域。在任一留下的诱导图 $D$，定义实际出口势
$$
 a_{-,D}(z)=\mathbf1_{\{z\in D\}}\!
    \sum_{\substack{x\in I_-\cap D\\x\sim z}}J_{xz}
                        (G_{I_-\cap D}f)(x),\qquad z\in P,
                                                                         \tag{2}
$$
且仅对 $z\notin I_-$ 计入。$a_{+,D}$ 同理用 $I_+,g$。在 $P$ 上每站以速率 $1/L$ 发独立的钟，从两份普通无源电流中删除所有碰到响钟的完整分量，$D_\tau$ 为剂量 $\tau$ 后的真实余图。给定所揭的分量及响钟位置，余下仍为 $D_\tau$ 上两份独立真空。下一段钟与原记录独立，故可在 $D_\tau$ 重新使用清除恒等式。$a_{\pm,D_\tau}$ 能依赖整份第一段报告。

给定 $D$，再用每站强度 $1/n$ 的新钟，记第二次剩下的图为 $D'$。在 $D'$ 从 $I_-\cap D'$ 用 Simon–Lieb，再从 $I_+\cap D'$ 用同一不等式。内腿分别增域至 $I_-\cap D$ 和 $I_+\cap D$，得逐图界
$$
 G_{D'}(f,g)\le \langle a_{-,D},G_{D'}|_P\,a_{+,D}\rangle .
$$
条件于 $D$，第二次清除后的面子块满足 $0\preceq E[G_{D'}|_P\mid D]\preceq n I$，由同一余图上的磁势耗散与反矩阵积分得到。只用一侧出口时，还可在平均全协方差上作 Cauchy–Schwarz。写
$$
 A_D=\frac{L}{Z}\|a_{-,D}\|_2\|a_{+,D}\|_2,\qquad
 B_D=\frac{\sqrt L}{Z}\|a_{-,D}\|_2\sqrt{G_D(g,g)} .
$$
交换两端亦有对应的 $B_D$。用原 $N$ 的 Laplace 等式及 $1_{\{N\le n\}}\le e^{1+\tau n/L}e^{-(1/n+\tau/L)N}$，得到
$$
 \Pr(N\le n)\le e^{1+\tau n/L}\,
 E\min\left\{\frac{G_{D_\tau}(f,g)}Z,\
               \frac nL A_{D_\tau},\
                    \sqrt{\frac nL}\, B_{D_\tau}\right\}.              \tag{3}
$$
在 $\Pr_\star$ 下的倒数截尾正好是左侧除以 $b$，且 $\Pr_\star(N_z\le n)=b^{-1}E[N\mathbf1_{\{N\le n\}}]\le(n/b)\Pr(N\le n)$。这里对原 $fz,z g$ 的**同一并图**直接去偏；两枚本色根在另加真空时的几何均未充当其分母。[清除漂移及面子块上盖 (5)–(6)](separator-root-occupation.md#在确定的内域只测一份自由二点)

例如，若在任一固定第一剂量 $\tau\ge0$，$A_{D_\tau}$ 有一致正阶矩 $E A_{D_\tau}^{\gamma}\le C$、$0<\gamma\le1$，则 (3) 给全部 $1\le n\le L$ 的 $\Pr_\star(N_z\le n)\le C_\tau(n/b)(n/L)^\gamma$。若仅有 $A_{D_\tau}$ 的紧性，也已给先取尺度极限后 $\delta\downarrow0$ 的倒数尾消失，因为 (3) 可将被积量先截在一。还可取 $\tau=L/n$，检验同一门槛所对应的真实预清除。反过来，若全剂量高斯读数在无限剂量留下 $\alpha>0$，则在每个固定 $\tau$ 后，对于每个固定 $M$，有 $\liminf_R\Pr(A_{D_\tau}>M)\ge\alpha$。确实，第一阶段之后再发任意固定剂量 $T$，最终的归一交叉磁权至多 $E\min\{1,A_{D_\tau}/T\}\le \Pr(A_{D_\tau}>M)+M/T$。先取尺度下极限，再令 $T$ 任意大。这项要求落在真正保留的随机自由图上，容许初图的出口量发散。

为得 (1)，在 $\tau=0$ 的 (3) 选 $B_H$。从内立方走到任何一枚出口，其内端可看作相应支承半格的一枚自由面站。自由域单调性将内源至这枚站的磁势上盖在真正半空间中。在所述记录上，当端口与体窗的切向投影相距 $O(R)$、体窗深度与 $R$ 可比时，已有逐端口估计
$$
       G_{\mathbb H}^{\rm f}(f,(w,0))^2
                         \le C H_\partial(\lfloor c_2R\rfloor).
$$
具体地，在深体另选与端口及源均横向相距 $cR$ 的点；原增广一、二访先将源区中全部边至体磁腿的平均传到该点。面内反射 Cauchy–Schwarz 再给一条距离 $cR$ 的真实面二点与一条 $O(u_R/R^3)$ 的体二点。恢复源的 $\sqrt{R^3u_R}$ 方差单位即为上式。所用半空间磁腿的体内下盖及远距上盖在正则分支可用固定宽度自由盒的镜像与有限步接续取得。工作壁有 $O(R^2)$ 站，故 $\|a_{-,H}\|_2\le C\sqrt{E_R}$。双壁时对第二内域也有同样的上盖，遂改取 $A_H$。单壁外部是非凸域，(1) 的单壁式只用了内侧的支承半格。[真实自由半空间边至体估计 (4) 的近端口部分](../../critical-3d-ising-free-tangent/work/defect-plane-propagator.md#真弱缝两侧的体磁腿)

## 两枚本色腿各自的实际弱壁读数

另有不放任何新真空的单色低尾上盖。对每个 $s\ge0$，在所有至少一端属于 $P$ 的键上将耦合改为 $J_e e^{-s/C_0}$，其余不动。记 $F_s(z)=(G_{J(s)}f)(z)$、$H_s(z)=(G_{J(s)}g)(z)$。$C_0$ 仅依格度和原耦合上盖。对原两色并图仍有
$$
 \Pr(N\le k)\ \le\ \frac{e}{Z}
                  \int_{1/k}^{\infty}\sum_{z\in P}F_s(z)H_s(z)\,ds .
                                                                         \tag{4}
$$
固定一枚 $zf$ 本色根的完全正支撑和各键奇偶，设它的壁站数为 $M_f$。其接壁正键至多 $6M_f$ 枚。单键奇、正偶报告权分别为 $\sinh J$、$\cosh J-1$，对 $\log J$ 的对数导数在 $0<J\le\beta_c$ 均有统一上盖。完整根的外部配分比 $Z_{H-S}/Z_H$ 在降温过程中由 GKS 增大。因此对所有 $s$ 有 $F_0(z)E_{zf}e^{-sM_f/2}\le F_s(z)$，常数并入 $C_0$。在 $zg$ 色作同一比较。两枚源电流在 $z$ 给定后独立，$N_z\ge(M_f+M_g)/2$，于是 $F_0(z)H_0(z)E_z e^{-sN_z}\le F_s(z)H_s(z)$。对 $m\ge1$ 用 $\mathbf1_{\{m\le k\}}/m\le e\int_{1/k}^\infty e^{-sm}ds$，代入原 (1) 的磁权去偏式即得 (4)。同一证明给单色乘积 $\sum\pi_z q_z^f(n)q_z^g(n)\le e\,\sum_zF_{1/n}(z)H_{1/n}(z)/(bZ)$。固定有限图且两源离壁时，积分远尾可和，因两端势从壁站外出均须使用一枚被削弱的键。

在 (1) 的正则列，(4) 的确定热上盖自身不能支付 $n=\delta L$。确切地，对任意固定 $T>0$，
$$
 \sup_{\substack{0\le s\le T/L\\z\in P}}
 \left(\frac{F_0(z)-F_s(z)}{F_0(z)}
       +\frac{H_0(z)-H_s(z)}{H_0(z)}\right)\longrightarrow0 .         \tag{5}
$$
保留六个面的所有接壁键包括切向键时，裸热微分中的各方向配对行和至多 $C L F_0(z)$。事实上 $z$ 至工作壁邻层的二点行和至多 $CL$，另一端的体磁势上盖与 $F_0(z)$ 可比。固定 $m$ 后，邻根处于 $z+Q_m$ 中的项合计至多 $C_m F_0(z)$。其余各热键的未归一权须乘以从两枚相邻热根发出的两源仍然分离的指示，两个远端分别为 $z$ 与体端。对任意 $\epsilon>0$，先固定一枚见证盒，再让 $m$ 足够大，原临界邻根试验未在盒内接通的概率至多 $\epsilon$。对已削壁图，读取这枚固定盒中两种颜色的全部整数；未归一的非负报告质量由原临界报告乘 $1+o(1)$ 上盖。其理由是余图残源的 GKS 增键和两套有限删键配分比的比较，削键幅度 $O(T/L)=o(1)$ 时这两项固定盒费用趋一，一致于所选壁键位置。由此整个热斜率除以 $L F_0(z)$ 趋零。实际耦合对此处参数的导数有统一上盖，积分至 $T/L$ 即得 (5)。[原物理弱缝的局部报告比较 (5) 及有限端点式 (7)](../../critical-3d-ising-free-tangent/work/physical-plane-coupling-window.md#有源电流在局部减弱后仍可比较)

因 $\sum_zF_0(z)H_0(z)=bZ$，对每个固定 $u>0$，将 (4) 的积分只取 $[u/L,T/L]$ 再除以 $Z$，下极限已至少为 $c(T-u)$。$T$ 可以任意大。这同时指出确定热削弱与随机删域 (3) 的差别。即使已有 $E_R\to0$ 的半空间输入，(1) 也还容许 $E_R^{-1}\lesssim N=o(L)$ 的记录承载正的穿壁磁权。
