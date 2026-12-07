# 任意普通锐盒磁化值的原格概率与外部条件密度

设 $Q_1,\ldots,Q_d$ 是固定两两不交、有非空内部的半开轴向立方，允许相邻。用[原窗归一化](../input/foundation.md)记 $M_{R,j}=b_R\sum_{x/R\in Q_j}\sigma_x$，$T=\|y\|_\infty$。存在常数 $c,C>0$，使所有充分大的实 $R$ 和所有**实际可达**的奇偶格读数 $y$ 满足
$$
              (2b_R)^{-d}\Pr(M_R=y)\ \ge c\exp[-C(1+T)^6].             \tag{1}
$$
因此每条场切线在所有普通盒磁化值处都有严格正的光滑联合密度，具有同一个 (1) 下盖。更强地，在每个 $Q_j$ 内任取闭包严格在内部的非空开立方 $O_j$，令 $O=\bigcup_j O_j$。给定 $\mathbb R^3\setminus\overline O$ 的全部外部场读数后，几乎每份外部条件律的这些盒磁化密度仍在**整个** $\mathbb R^d$ 上严格正。取任何确定的精确磁化值作条件，所得外部场律与原外部场律互相绝对连续。以下平均仍以最近邻原临界零场自由态进行。

## 一个保留局部概率的立方与许多可调小盒

每个 $O_j$ 内选两个有正间距的固定小立方，一个作保留盒 $U_j$，另一个排入 $N_j\asymp (R/m)^3$ 枚互不相邻的格立方 $D_{ji}$，每边 $m$ 个格点；全部立方之间留至少一层格点。设 $L=R/m$，先取 $m\ge m_0,L\ge L_0$。给定这些格盒与 $U_j$ 并集以外全部原自旋，记作 $\mathcal E$。最近邻 DLR 给各盒条件独立；每份条件核只依赖本盒的外邻层。用 $Y_{ji}$ 表示小格盒的原磁化，$Z_j$ 表示保留盒磁化。$\mathcal E$ 已决定其余部分。以下常数除盒外可依赖允许的坏环境概率 $\epsilon>0$。

记 $w=b_R(m^3\chi_m)^{1/2}$，$\chi_m=\sum_{\|z\|_\infty\le m}G(z)$。[原格分块估计 (2)–(5)](block-fourier.md)给出如下环境事件。在每个 $j$ 取 $t=\sqrt{\alpha}/w$，$\alpha$ 为固定小数，$F_{ji}=|E(e^{itY_{ji}}\mid\mathcal E)|$。有
$$
 \Pr\left(\sum_i(1-F_{ji})<e N_j\right)\le \exp[-c(N_j w)^2],
 \quad E|Y_{ji}-E(Y_{ji}\mid\mathcal E)|^4\le Cw^4.                   \tag{2}
$$
所引证明的单盒四阶界、中央小芯的平均条件方差下界及 $\sum F_{ji}$ 的正关联指数比较直接给 (2)；这里额外未揭示的其它盒与这些胞不相邻，其条件核相同。由于 $1-F_{ji}\le t^2\operatorname{Var}(Y_{ji}\mid\mathcal E)/2$（先去条件均值再用余弦下界），在 (2) 的好事件上，至少 $c N_j$ 个盒的条件方差大于 $c w^2$。再按 Markov 剔除条件中心四阶矩大于 $Kw^4$ 的盒。$K$ 取足够大，除去概率至多 $\epsilon$ 的环境，各 $j$ 仍有至少 $c N_j$ 个同时满足两界的盒。称这些盒为可调盒。确实滑动红外和 $b_R^{-2}\asymp R^3\chi_R$ 给
$$
           N_j w\ge c L^{1/2},\qquad w\le C L^{-3/2},\qquad
                       N_j w^2\le C.                                   \tag{3}
$$
先增大 $L_0$ 即使 (2) 的失败概率小于任给常数。

对每个可调盒，$W=(Y-E[Y\mid\mathcal E])/w$ 条件中心、二阶矩至少 $c$、四阶矩至多 $K$。由矩插值 $E|W|\ge( EW^2)^{3/2}/(EW^4)^{1/2}$，且 $EW_+=EW_-=E|W|/2$（在此均取条件期望）。将两侧截断到一对固定区间 $[a,A]$、$[-A,-a]$，小端损失至多 $a$，大端至多 $K/A^3$。从而两个区间皆有条件概率至少 $p>0$，常数统一于全部可调盒。

对保留盒 $U_j$，条件格点密度 $k_{U_j}(z)=\Pr(Z_j=z\mid\mathcal E)/(2b_R)$ 的一阶差商最大值有一致的期望上界。由[外部条件密度 (2)](exterior-magnetic-density.md)，对 $U_j$ 的严格内芯外自旋已有此界，再由条件 Jensen，给定 $U_j$ 外全部自旋时亦成立；在 $\mathcal E$ 下同一核取相同值。另有 $E Z_j^2\le C$。所以在概率至少 $1-\epsilon$ 的环境集上，每个 $j$ 都有 $E(Z_j^2\mid\mathcal E)\le C_\epsilon$、$\sup|\Delta k_{U_j}|\le C_\epsilon$。固定紧区间 $[-B,B]$ 于是至少含一半条件质量，按格点数估计其中存在 $z_j^*$ 满足 $k_{U_j}(z_j^*)\ge c_\epsilon$。以差商界向两侧延伸，得到固定 $a_0>0$，使每个与 $U_j$ 奇偶相容且 $|z-z_j^*|\le a_0$ 的格点均有 $k_{U_j}(z)\ge c'_\epsilon$，同时 $|z_j^*|,|E(Z_j\mid\mathcal E)|\le C_\epsilon$。

## 逐盒调整有符号偏差并保留确切奇偶值

再除去至多 $\epsilon$ 的环境，可同时要求所有 $|E(M_{R,j}\mid\mathcal E)|\le C_\epsilon$ 且 $\sum_i\operatorname{Var}(Y_{ji}\mid\mathcal E)\le C_\epsilon$。前一项由原二阶界，后一项由 $\sum_i E Y_{ji}^2\le C N_jw^2$。先揭示不可调盒。它们的中心量和由条件独立性和上式，具有一致有界的条件方差，因而以条件概率至少 $1/2$，每个 $j$ 的此和绝对值均不超过 $C'_\epsilon$。

此时在各组只剩可调盒和 $U_j$ 待揭示。令未揭示部分先取各自条件均值，把 $U_j$ 的约定读数换成上述 $z_j^*$。所得第 $j$ 组总磁化与目标 $y_j$ 的距离至多 $T+C''_\epsilon$。依固定次序逐个揭示可调盒：若尚低于目标，就要求本盒相对其条件均值增加 $[a w,A w]$，若高于目标则要求减少同一区间（恰相等可任选）。在给定全部先前选择后，每次成功率仍至少为 $p$。一旦越过目标，距离至多 $Aw$，随后每次成功都仍处于这一区间；若此前一直未越过，每一步至少靠近 $aw$。因此只要
$$
       c\,\min_j N_j aw\ge T+C''_\epsilon,qquad Aw<a_0,              \tag{4}
$$
所有调整成功后，留给各 $U_j$ 的确切磁化与 $z_j^*$ 相距小于 $a_0$。目标及已经揭示的自旋确定其正确奇偶。各保留盒互相条件独立并各有单点条件概率至少 $2b_R c'_\epsilon$。整体得到同一 $\mathcal E$ 好事件上、**所有** $\|y\|_\infty\le T$ 允许格点的界
$$
  \Pr(M_R=y\mid\mathcal E)\ge (2b_R)^d c_\epsilon\exp(-C_\epsilon L^3).
                                                                         \tag{5}
$$
好事件只依赖于环境和所取的胞宽，与各目标的调整选择无关。上述分项坏概率之和可吸入预定的 $\epsilon$。

取 $m=\lfloor R/[A_\epsilon(1+T)^2]\rfloor$；只要 $m\ge m_0$，(3) 保证 (4)，且 $L^3\le C_\epsilon(1+T)^6$。固定如 $\epsilon=1/4$ 并平均，给 (1)。若 $m<m_0$，则 $(1+T)^6\ge cR^3$；对每个可达 $y$ 指定在全部盒中给出 $y$ 的一份有限自旋图样。有限温度和有限度数使逐点指定符号的条件概率有统一正下界，总代价至多 $CR^3$，故 (1) 对这部分也成立。沿每一条收敛的场子列，用[原奇偶格局部极限](block-fourier.md)即把 (1) 传到任一 $y\in\mathbb R^d$；固定紧集在晚格距上有越来越密的可达格点，因为 $b_R R^3\ge c R^{1/2}$。

若另采用[原四点反泡图与定量 Yukawa 展开下的磁化率比较 (1)、(4)](attainable-magnetic-tail.md)，相同证明把原先的单正窗上尾估计提升到普通联合精确扇区。沿用该文的 $\beta,\eta,D=1+(1+\beta)\eta$，令 $T_1=1+T$，对每个可达 $y$ 都有
$$
 -\log\frac{\Pr(M_R=y)}{(2b_R)^d}
 \le C\min\{R^3,T_1^6,(T_1^2R^{\beta\eta})^{3/D}\}.                 \tag{6}
$$
该文最后一节给 $N_j w\ge c L^{1/2}\max(1,L^{\eta/2}(R/L)^{-\beta\eta/2})$。取第一个二幂 $L\ge A(T_1^2R^{\beta\eta})^{1/D}$，以 $m=\lfloor R/L\rfloor$ 代入 (4)–(5)，或在 $m<m_0$ 时直接指定图样，便有第三项。

## 已知整份外部磁场时的严格正性

固定 $T,\epsilon$ 并按上文选宽度，将一次好环境事件记为 $G_R$，$\Pr(G_R)\ge1-\epsilon$。对任意给定的场切线列，取一组可数外部光滑测试生成所需的外部 $\sigma$ 域，并用它们全部读数组成 $H_R\in\mathbb R^{\mathbb N}$；其每个分量均为 $\mathcal E$ 可测。各分量的共同二阶界给这个乘积空间的紧性。将 $1_{G_R}$ 加权的 $H_R$ 律沿进一步子列取弱极限 $\lambda$，则 $\lambda\le\mathcal L(H)$、$\lambda(1)\ge1-\epsilon$，其中 $H$ 是切线的同组读数。由 (5)，在开立方 $(-T,T)^d$ 内的联合测度有
$$
              \mathcal L(H,M)(dh,dy)\ge c_{T,\epsilon}\lambda(dh)\,dy. \tag{7}
$$
可先测非负有界连续柱函数乘非负紧支连续磁化函数，再用格点 Riemann 和与单调类。$\mathcal L(H,M)$ 的极限由原场及锐盒的二阶逼近识别。取 $u=d\lambda/d\mathcal L(H)\in[0,1]$。由 (7)，$\mathcal L(H)$ 几乎处处的条件盒磁化密度 $k_h$ 在此立方上至少为 $c_{T,\epsilon}u(h)$，先得 Lebesgue 几乎处处，再用[几乎处处的光滑版本](exterior-magnetic-density.md)延至全部点。因 $\Pr(u(H)>0)\ge1-\epsilon$，令 $\epsilon\downarrow0$ 并取整数 $T\uparrow\infty$，得几乎每份 $h$ 上 $k_h$ 在每个紧集有严格正的下界。此随机下界容许依赖外部观测。

最后记 $K_y$ 为[整场条件极限](exact-sector-field.md)，$p_\mu(y)$ 为原切线盒密度。对每个确定 $y$，$K_y$ 的外部边缘由 $k_h(y)/p_\mu(y)$ 乘 $\mathcal L(H)(dh)$ 给出。条件分解先给几乎处处的 $y$。对每个有界连续外部柱测试，两边的积分对 $y$ 连续：右端由 $E\sup_z k_H(z)<\infty$ 及逐样本连续性，左端由 $K_y$ 弱连续且 $p_\mu>0$。故等式延伸到所有 $y$，再由柱测试识别外部边缘。外部条件密度严格正，遂有两律相互绝对连续。相隔尺度同时固定任意两个有界的相容奇偶格值也可直接使用[联合扇区比较 (5)–(9)](exact-sector-field.md)；此时分母在紧集中一致有正下界。

## 精确条件对外部律的双向熵代价

上述下盖还能给外部条件密度的对数矩。对所有 $s\ge2,T\ge1$，一致于各原切线，
$$
 \Pr\!\left(\inf_{\|y\|_\infty\le T} k_H(y)
        < \exp[-C(1+T)^6 s^{16}]\right)\le C e^{-s}.                  \tag{8}
$$
取 $s$ 为矩阶（非整数可向上取整）。在 (2) 中，$Y_{ji}/w$ 的无条件零场 $L^v$ 范数至多 $C\sqrt v$，由 Wick 配对上盖和其方差上界。条件 Jensen 及 Minkowski 因而使一组胞各条件中心四阶矩的平均除以 $w^4$ 后有 $L^s$ 范数 $Cs^2$，总条件方差则有 $L^s$ 范数 $Cs$。$|E(M_{R,j}\mid\mathcal E)|$ 有 $L^s$ 范数 $C\sqrt s$。按这些界的 $e$ 倍截断，坏概率至多 $C e^{-s}$。于是可调盒的四阶阈值取 $K=C s^2$（再吸收使剔除比例足够小的常数）。矩插值及两侧截断的证明随即允许 $a=c/s,A=Cs,p=c/s^2$。

保留盒条件密度的一阶差商上确界有 $L^s$ 范数 $C s^5$。确实，条件特征函数 $\varphi$ 的模至多一，且 $E|\varphi(v)|\le C\exp(-c|v|^{2/5})$。对其格点逆变换用 Minkowski，上界为 $C\int |v|\exp(-c|v|^{2/5}/s)dv\le C's^5$（此处保留盒为一维读数）。保留盒条件二阶矩的 $L^s$ 范数为 $Cs$。仍以 $e$ 倍截断，中心位置及均值绝对值至多 $C\sqrt s$，某个格点密度至少 $c/\sqrt s$，半径 $a_0=c s^{-11/2}$ 内至少 $c'/\sqrt s$。取胞宽比 $L\asymp C(1+T)^2 s^5$。式 (2) 的例外概率至多 $e^{-cL}$；式 (3) 使 (4) 成立，要求调整的初始距离只需 $T+C\sqrt s$。因此 $\mathcal E$ 好事件概率至少 $1-Ce^{-s}$，且在其上 (5) 的归一化下盖可取 $\exp[-C(1+T)^6 s^{15}\log(2+s)]$。以上取每个固定 $T,s$ 后让 $R$ 充分大。应用 (7) 于稍大的开立方，所得 $u\in[0,1]$ 满足 $\Pr(u(H)<1/2)\le 2Ce^{-s}$，即得 (8)。

写 $P$ 为外部律，$P_y$ 为在 $M=y$ 处的外部律，$r_y=dP_y/dP=k_H(y)/p_\mu(y)$。由 (8) 有 $\|(\log r_y)_-\|_{L^p(P)}\le C_T p^{16}$ 对 $\|y\|_\infty\le T,p\ge2$；此处 $p_\mu$ 一致有上界。又 $E\sup_y k_H(y)^2<\infty$，由同一 Fourier 积分（用 $d$ 维零阶和矩阶二）。加上 (1)，$r_y$ 的 $L^2(P)$ 范数和其对数正部的各固定矩在紧集中一致有界。故任意两个确定扇区 $y,z$ 的外部律彼此具有有限的双向相对熵，并且每个扇区与无条件外部律也有此性质：在 $P_y$ 下积分 $|\log r_z|$ 时使用 Cauchy–Schwarz。联合律 $\mathcal L(H,M)$ 与 $P\otimes\mathcal L(M)$ 的两个方向相对熵亦有限。反向直接对独立 $M$ 积分 (8) 的一阶矩界 $C(1+\|y\|)^6$，正向用 $\log^+\sup k_H$ 和 (1) 控制联合律下的正对数损失，磁化有共同次高斯尾。

对更远外部生成的 $\sigma$ 域 $\mathcal A\subset\sigma(H)$，记 $r=E(r_y\mid\mathcal A)$，$\delta^2=E|r-1|^2$。凸性给 $\|(\log r)_-\|_p\le C_T p^{16}$。当 $0<\delta\le1/4$ 时，无条件律相对指定扇区的反向熵满足
$$
 D(P|_{\mathcal A}\,\|\,P_y|_{\mathcal A})
      \le C_T\delta^2(1+|\log\delta|)^{16}.                            \tag{9}
$$
在 $r\ge1/2$ 上用 $-\log r+r-1\le C(r-1)^2$，余集 $B$ 的概率至多 $4\delta^2$，而 $E[(\log r)_-1_B]\le C_T p^{16}\Pr(B)^{1-1/p}$，取 $p=2+2|\log\delta|$。正向熵直接至多为 $\delta^2$。这些外部熵结论在连续场上成立。固定原格距时，若可调内芯体积小于一半，则观察者看到盒中其余自旋全正的事件可使指定零附近的磁化值无法达到；此时精确扇区对该近处外部事件赋零概率，反向熵可以无限。
