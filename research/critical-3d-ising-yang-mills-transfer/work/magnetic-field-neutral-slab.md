# 真实弱场跨过零场长膜时的格面辨认与开路

取宽度 $O(b)$、无限轴向的三维最近邻自由侧壁柱 $\Gamma\times\mathbb Z$，$0<\beta\le\beta_c$，也可先用有限对称轴长。轴截面 $\Gamma$ 是正方格片。$u_b=\sum_{Q_b}G_c$、$S_b=\sqrt{b^3u_b}$ 与 $d=d_{Cb}$ 均用未改临界原格的固定体窗测量。给格面两岸各放一枚非负权 $f_-,f_+$，关于中央站镜反射，$0\le f_\pm\le1$，每窗含固定比例 $b$ 的平台且支撑直径 $O(b)$。记 $A=\sum f_-\sigma$、$B=\sum f_+\sigma$，$C_n=E_{\beta,\Gamma}AB$。下标 $n$ 表将两窗额外向两侧各平移 $nb$ 格，因此零场间隔为 $(2n+O(1))b$。只在这两窗施场 $H(f_-+f_+)$，$T=HS_b$。所有场和所有跨膜路径均置于原耦合的同一铁磁柱。

## 一张实际自旋格面读出的全部号信息

记 $\pi_s$ 为两端同时施场 $s(f_-+f_+)$ 后中央一层的普通自旋边缘律。定义
$$
 {\cal I}_n(s,t)=-\log\sum_\eta\sqrt{\pi_s(\eta)\pi_t(\eta)} .
$$
括号中的和即两个概率律的 Hellinger 亲和度。令 $Z(s,t)$ 表左右分别施 $sf_-,tf_+$ 的配分比。给定中央全部自旋，两半独立且镜像同构。因此
$$
 {\cal I}_n(s,t)=\tfrac12\log\frac{Z(s,s)Z(t,t)}{Z(s,t)^2}
    =\tfrac12\int_t^s dp\int_t^s dq\,\operatorname{Cov}_{p f_-+q f_+}(A,B).
                                                                    \tag{1}
$$
式中导数只对有限磁窗。当两个半窗在中央共用一层时，可各收该层一半的场权，恒等式仍成立。站镜条件化已经包括该层内的全部切向键。固定温度和截面时可由正转移耗尽柱长。

对所有实数 $s,t$，令 $U=\max(|s|,|t|)$。式 (1) 给出一致于窗距的双侧式
$$
 0\le \tfrac12(s-t)^2 C_n-{\cal I}_n(s,t)
       \le C_1 (s-t)^2 U^2 d\,S_b^4 .                               \tag{2}
$$
具体地，任意 $|g|\le U(f_-+f_+)=g_*$ 的实际外场下，逐对截断磁两点介于 $\Gamma_{g_*}(x,y)$ 与 $G_{\beta,\Gamma}(x,y)$ 之间。上侧是 Ding–Song–Sun 定理。下侧用两份同场自旋的分歧域，$\Gamma_g(x,y)$ 等于在随机分歧域中测量零场双耦合磁两点再乘二；$D_g$ 随机包含 $D_{g_*}$，域中两点随包含增加。对于正场，给 $xy$ 源补一枚真空并揭完整根 $K$。写 $F=A+B$、$\Delta_K V(F)$ 为删根造成的零场方差损。真实截断磁腿的保留率是 $E\exp[-2\Phi_K(g_*)]$，其中 $2\Phi_K(g_*)\le U^2\Delta_K V(F)$。在零场对该等式作二阶导又得 $2G(x,y)E\Delta_K V(F)=-\kappa_4(\sigma_x,\sigma_y,F,F)$。故 (1) 每个被积协方差的亏损至多为 $-U^2\kappa_4(A,B,F,F)/2$。四槽 Hölder、增键单调及各局部窗分别平移至同一临界平台使末项至多 $C U^2 d S_b^4$，常数不随 $n$ 改变。[任意场的零场比较](https://arxiv.org/abs/2107.09243) · [两实际场之间的分歧域比较](../../critical-3d-ising-free-tangent/work/ym-matching-overlap.md#普通方向的分歧域四阶比较) · [完整根的磁功及四槽识别](film-surface-field.md)

若 $C_0,C_1\ge c_0 S_b^2$，两者又至多 $C S_b^2$。镜像两窗的转移正谱给 $C_n/C_0\ge(C_1/C_0)^n$。于是可取只依这批短程读数的常数 $c_2>0$，使
$$
 n=\lfloor c_2\log(1/d)\rfloor,\qquad
 C_n/S_b^2\ge c\,d^{1/8},\qquad H=d^{-1/4}/S_b.                    \tag{3}
$$
若 $d\to0$，在这个增长的零场间隔后，单取实际中央墙号就有
$$
 \sum_\eta\sqrt{\pi_H(\eta)\pi_{-H}(\eta)}
      \le \exp[-c d^{-3/8}].                                         \tag{4}
$$
等先验时，判别两窗共同场号的最优错误率至多为该亲和度的一半。场强仍趋零，因为三维反设给 $u_b=b^{3/2+o(1)}$ 且 $d_{Cb}\ge b^{-o(1)}$。在同一批短磁腿上，两份各跨两窗的普通零场源以双电流换源计的接通率却至多 $C d/(C_n/S_b^2)^2\le C d^{3/4}$。这里两种 Wick 配对的两侧窗口各重用一次，四枚标签依配对分别取样。[普通双源的接通率及距离一致上盖 (1)–(2)](warm-pair-return-length.md)

## 同一批原格正场的物理开路

在 (3) 的真场图中，除了端区，其余整段都无场。以 Edwards–Sokal 方式给自旋加物理边，$\mathcal N$ 计端区之间的最大顶点不交物理开路数。取向任意的这些路径全都实际贯穿中央中性膜。对每个合格的 $b,\beta,\Gamma$，
$$
 \Pr_{\beta,H(f_-+f_+)}\{\mathcal N<c d^{-3/8}\}
     \le C e^{-c' d^{-3/8}}.                                        \tag{5}
$$
同样的上盖适用于整柱以至整个原格施齐次场 $H$。这里数的路径可以在端区以外同属一个物理 FK 簇。

为证 (5)，从零场 FK 的簇号表示展开 $E\cosh(HF)$。给图按 $E(F^{2j}\mid\omega)$ 倾斜，并以 $H^{2j}EF^{2j}/[(2j)!\,E\cosh(HF)]$ 混合，物理边的边缘恰是端区正场的真实 FK 律。$j$ 的生成函数为 $E\cosh(\sqrt z HF)/E\cosh(HF)$。由 Lee–Yang 乘积，它是独立 Bernoulli 变量数之和，参数分别为 $p_l=H^2c_l/(1+H^2c_l)$，这里 $\sum_l c_l=V/2$、$12\sum_l c_l^2=D$，$V=E F^2\asymp S_b^2$、$D=-\kappa_4(F)\le C d S_b^4$。故
$$
 0\le H^2V/2-Ej\le H^4D/12,\qquad
 \Pr\{j\notin[cT^2,C T^2]\}\le 2e^{-c'T^2}.
$$
可先在有限图使用实零点乘积及 Chernoff 界，再作自由耗尽。对上述每个 $j$，$p=2C_n/V\ge c d^{1/8}$，而 $jD/V^2=O(d^{1/2})\le p/32$。单份 $2j$ 源电流加真空的穿越估计给至少 $jp/4$ 枚不同并图分量，各带一对异岸磁标，失败概率至多 $2e^{-jp/20}$。每枚相应的源色奇边含真实跨路。给源色加独立 FK 补边后物理图边缘就是上面的第 $j$ 份倾斜。不同奇路的顶点不交性得以保留，合计即 (5)。非负场随站增大时，物理 FK 可单调耦合，两个簇合并的单键赔率乘子为 $(1+\tanh h(C_1)\tanh h(C_2))/2$，其中 $h(C)$ 为真实簇的总场。增大宿主也可用含鬼点的普通 FK 单调耦合。[给定磁矩的 FK 边缘及源色开路](wired-crossing-mass.md) · [小配对率的原多源指数尾 (6)](aperture-magnetic-packing.md)

此外在端区场的实际物理 FK 律下，记 $n_C^\pm=\sum_{z\in C}f_\pm(z)$。逐簇求和符号恰给
$$
 e^{-{\cal I}_n(H,-H)}
  =E_{\beta,H(f_-+f_+)}
      \prod_C\frac{\cosh[H(n_C^+-n_C^-)]}{\cosh[H(n_C^++n_C^-)]}.
\tag{6}
$$
每簇所付负对数至多 $2H\min(n_C^+,n_C^-,H n_C^+n_C^-)$。因此除去概率 $e^{-c d^{-3/8}}$，各簇这三个量取小再求和，至少为 $c S_b d^{-1/8}$。该和在合并真实分量时非减，故也传至整格均匀正场。这给同一对远窗上的真实体量，允许用一枚大的物理簇负担多条路径。若只保留预定的 $O(1)$ 枚真实路，仍需恢复它们在零场中的共同取样概率。

在 $b$ 为真实指数长 $a=\lceil\xi_\beta\rceil$ 的固定倍且 $C_0,C_1\gtrsim S_b^2$ 的支上，(5) 中的匀场还远低于真正将截断易感率减半的场 $h_\chi$。事实上 $C_0\gtrsim S_b^2$ 要求 $\chi_\beta\gtrsim u_a$，反向由指数尾及临界两点上盖给出。若 $\chi_{\beta,h_\chi}=\chi_\beta/2$，则在 $2h_\chi$ 处磁化割线至多为 $3\chi_\beta/4$。取 $R=K a$ 的固定大临界窗以收够这次磁损，暖方差和临界负四阶的比较给 $h_\chi S_b\gtrsim d_{K'a}^{-1/2}$；直接用未归一上盖时只需这一个 $d$。实施 (2)–(5) 时从一开始用同一固定大平台 $d=d_{K'a}$，故 $H/h_\chi\le C d^{1/4}$。这一热匹配条件也能在正则支用普通零场量核验。若 $q_c(r)\asymp r^{-3/2}\ell(r)$、$\ell$ 慢变且 $\chi_\beta\gtrsim u_a$，取固定小 $\epsilon$ 和固定大 $K$，$\epsilon a$ 以内的质量至多 $\chi_\beta/4$，$Ka$ 以外至多 $\chi_\beta/4$。壳求和给 $q_\beta(\lfloor\epsilon a\rfloor)\gtrsim u_a/a^3$。选 $b$ 为充分小的固定倍 $a$，两组短窗对的 $\ell^1$ 间距都小于 $\epsilon a$。截面侧壁距窗 $K'a$，自由反射损失至多 $Cq_\beta(K'a)\ll u_a/a^3$。此时短磁腿条件确在同一个真自由柱内成立。[任意固定份额的暖场损失](warm-magnetic-field-scale.md) · [自由壁像点的两点费用](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md)

式 (4)–(6) 给两种原模型的回传机会。在上述匹配温列，若这个真实弱场的单面号辨认或长膜内物理通路达不到其下盖，则原临界场有非高斯子列。另一端若要直接借助三维的双源长程复返，仍须把已在合适方向上穿过整膜的带场路送回普通双源，或压住同一暖柱实际的两体谱隙及磁权之间的差额。
