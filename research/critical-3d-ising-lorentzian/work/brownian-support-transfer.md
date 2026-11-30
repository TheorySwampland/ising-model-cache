# Brown 磁桥的占据如何传给真实格点的删孔试验

假定原方差归一化磁化场有一个正 Coulomb 高斯切点。写 $a_R=b_R^2R^3$、$h_R'=(a_RR^3)^{-1}\asymp R^{-1}$ 及 $c_R=a_R^2R^3\asymp R^{-1}$。这里使用正经典振幅分支，实际格点核有 $G(z)\le C/(1+|z|)$。取四枚分离的固定光滑非负体源 $A,B,C,D$，两枚源组成一个磁端点对，按本对的真实二点权取样。在与四源有正余量的固定内窗中取非负非零 $f\in C_c^\infty$。先在固定 $R$ 耗尽三维自由外盒。下文 $\Gamma$ 表示红 $AB$ 原单电流的有序奇边骨架，$K$ 表示独立蓝 $CD$ 源加真空的完整标记分量。$K_0$ 为独立于 $K$ 的红 $AB$ 源加真空分量。

按每一蓝点 $z\in K$ 的概率 $1-\exp[-\lambda c_R f(z/R)]$ 独立取标记集 $M$，$\lambda>0$ 先固定。直接删去这些格点，红磁腿的相对损失趋零。如果清除这些**相同标记**实际接到的所有独立双真空分量，红磁腿却损失一个确定正数量。该数量是两条独立 Brown 磁桥在此窗相交局部时的 Laplace 读数。还能在同一次原红骨架试验中定位这份差额。以固定正概率，至少 $cR$ 个不同的蓝簇点与该骨架通过同一张独立双真空图接通，而整条骨架与整个蓝簇的格距仍在发散。下面给出这个距离与原四点缺口的定量关系。[单磁腿占据定理](current-occupation-limit.md) · [真实共同格点的局部时 (9)](macroscopic-root-switch.md)

## 用同一批标记作两次删除

在有限自由图 $H$，写 $C_H(A,B)$ 为红二点，删除顶点时将相应源系数置零。令 $V(T)$ 为一张独立的双真空图中所有碰到确定点集 $T$ 的完整正分量之并。记 $\operatorname{loss}(T)=1-C_{H-T}(A,B)/C_H(A,B)$。有

$$
 \begin{aligned}
 E_{00}\operatorname{loss}(V(T))&=P(K_0\cap T\ne\varnothing),\\
 0\le\operatorname{loss}(T)&\le P(\Gamma\cap T\ne\varnothing),\\
 E_K\operatorname{loss}(K)&=p_R,\qquad
 P(\Gamma\cap K\ne\varnothing)\le 2p_R-p_R^2 ,
 \end{aligned} \tag{1}
$$

其中 $p_R$ 是只抽红、蓝两条有源整数电流时，四端在并支撑中相通的条件概率。第一式在双真空揭完 $T$ 所碰全部分量后，把余图的一色真空配分和改为 $AB$ 源配分和即得。第二式因为每条避开删点的骨架在余图的未归一权只会增加。末行分别是完整蓝磁腿的删点恒等式及单侧增广的骨架比较。两条磁腿的归一二点有正常数极限，因此原场沿此列高斯就给 $p_R\to0$。[清除分量与任意标记](current-occupation-limit.md) · [真实磁腿的硬删除](magnetic-component-deletion.md) · [真实骨架的双侧比较](first-backbone-meeting.md)

记

$$
 I_R=c_R\sum_{z\in K\cap K_0} f(z/R),\qquad
 Y_R=c_R\sum_{z\in K\cap V(\Gamma)} f(z/R).
$$

构造 $Y_R$ 时 $\Gamma,K$ 与双真空图彼此独立。固定蓝记录及 $M$，将 (1) 逐项使用并再对标记平均，得到有限尺度关系

$$
 E\operatorname{loss}(M)\le p_R,\qquad
 E\operatorname{loss}(V(M))=E(1-e^{-\lambda I_R})
                  \le E(1-e^{-\lambda Y_R}).                       \tag{2}
$$

最后一步用到 $\{\Gamma\cap V(M)\ne\varnothing\}=\{M\cap V(\Gamma)\ne\varnothing\}$。对格胞作积分时，$c_R=R^{-3}(h_R')^{-2}$ 正是两个独立源分量在相同格点相乘时的系数。用格点值 $f(z/R)$ 代替胞平均费用趋零，因为共同点的加权一阶矩一致有界。真实相交局部时定理遂给

$$
 E\operatorname{loss}(V(M))\longrightarrow
 d_f(\lambda)=E[1-e^{-\lambda\Lambda(f)}]>0,                      \tag{3}
$$

其中 $\Lambda$ 是两个独立极限磁桥的相交局部时。正性来自两条桥在 $f$ 正区域上的一访密度均严格正。固定 $R$ 的 (2) 也允许先给定某一蓝簇，或者使标记率依赖蓝记录；(3) 的显式识别这里仅使用所写的固定 $f,\lambda$。

设 $\eta>0$ 足够小而 $1-e^{-\lambda\eta}<d_f(\lambda)/4$。(2)、(3) 给 $\liminf_R P(Y_R>\eta)\ge d_f(\lambda)/2$。在这个事件上，$\operatorname{supp} f$ 中至少 $\eta/(c_R\|f\|_\infty)\ge cR$ 枚不同蓝点各有一条双真空路径抵达原红骨架。分量之间可以重合，计数只要求蓝点不同。

这个差额也发生在**同一份冻结后的蓝记录**上。令 $\nu_R=a_R\sum_{z\in K}f(z/R)\delta_{z/R}$，$m_R=\nu_R(1)$，$B_R=\sum_{z,z'}\nu_R\{z/R\}\nu_R\{z'/R\}G(z-z')/h_R'$。给定 $K$，实际红一访和两访分别给

$$
 E[I_R\mid K]\ge c\,m_R,\qquad E[I_R^2\mid K]\le C B_R .
$$

一旦 $m_R\ge m>0,\ B_R\le B<\infty$，同一蓝记录的 $E[\operatorname{loss}(V(M))\mid K]$ 就至少为 $c(m,B,\lambda)>0$。这样的蓝记录有正概率。事实上 $Em_R\ge c$、$Em_R^2\le C$，且 $E B_R\le C$，后一式仅用蓝两访及三维局部可积的平方 Coulomb 核。先按二阶矩取 $m$，再按 Markov 取 $B$ 即可。另一方面 $\operatorname{loss}(M)\le\operatorname{loss}(K)$ 逐蓝图及逐标记成立，且 $E\operatorname{loss}(K)=p_R$。所以在上述蓝记录的一个仍有固定正概率的子事件上，任意直接删除蓝点的损失都至多 $\sqrt{p_R}$，而同一批稀薄标记清除整簇的条件损失有正常数下界。

## 将骨架与整条蓝簇间的格距从零推开

选固定小 $\delta>0$，使平移距离 $\delta$ 之内两枚蓝源仍与红源及彼此分离。以两个固定光滑正包络压住蓝源的全部这些平移。记 $p_R^*$ 为用扩大的蓝源与原红源计算的原四端概率。全格开头的端点概率空间先自由耗尽，核和蓝分量的抽样平移协变。故对每个 $|h|_\infty\le\delta R$，

$$
 P(\Gamma\cap(K+h)\ne\varnothing)\le C p_R^*.                    \tag{4}
$$

事实上，平移只改变蓝源系数。逐端点使用 (1) 的命中上界，按扩大源从上计未归一化分子，再用原蓝二点与扩大蓝二点的固定比值。四个包络仍是预先固定的磁化，因此 $p_R^*\to0$。该推导避免在平移蓝记录时改变共同的有限自由边界。

蓝两端的格距至少为 $dR$。若 $\operatorname{dist}_\infty(\Gamma,K)\le s$，取相距至多 $s$ 的一对 $x\in\Gamma,z\in K$。从 $z$ 沿 $K$ 可走至距它至少 $dR/2$ 的一个蓝端点。因此在 $s\le dR/4$ 时可在 $z+Q_s$ 找到 $s$ 个不同的蓝点 $z_j$。每个 $h=x-z_j$ 均在 $Q_{2s}$，且 $\Gamma$ 与 $K+h$ 接触。比较有命中的平移数和 $Q_{2s}$ 的体积，得

$$
 P\{\operatorname{dist}_\infty(\Gamma,K)\le s\}
       \le C(1+s)^2p_R^*,\qquad 1\le s\le c_0R.                 \tag{5}
$$

特别取 $s_R=\max(1,\lfloor\min(c_0R,\epsilon/\sqrt{p_R^*})\rfloor)$ 且 $\epsilon$ 为充分小的固定正数，可将 (5) 的费用压至 $d_f(\lambda)/4$ 以下。在仍有统一正概率的 $Y_R>\eta$ 记录上，每个付费蓝点通往红线的双真空分量直径都超过 $s_R\to\infty$。同一尺度内，若只清除碰到 $M$ 且直径至多 $s$ 的双真空分量，所有删点都处于 $K+Q_s$。由 (1)、(5)，它们造成的平均红磁腿损失至多 $C(1+s)^2p_R^*$。相较 (3)，真正需要的是磁腿与双真空中介之间的费用。

还可在不排除近遇记录的期望下截断直径。记 $Y_{R,\le s}$ 只数与 $\Gamma$ 相接且双真空分量直径至多 $s$ 的蓝点。每个蓝点的一访至多 $C/R$，双真空中 $z,w$ 接通的概率为 $G(z-w)^2$。对 $1\le s\le c_0R$，取稍大的固定内窗 $U^+$（缩小 $c_0$ 以避开外源）。本色带源分量的质量界给 $E|\Gamma\cap RU^+|\le C R^2\sqrt{p_R^*}$，其中归一 bubble $L_R=O(1)$ 来自三维 Coulomb 上界。三张记录独立，按候选红点 $w$ 求和得

$$
 E Y_{R,\le s}\le {C\over R^2}
 E|\Gamma\cap RU^+|\sum_{|j|_\infty\le s}G(j)^2
 \le C(1+s)\sqrt{p_R^*}.                                         \tag{6}
$$

因此即使观察所有蓝点而不实际投掷标记，只收取短中介也不能给 (2) 的 Laplace 读数。现有推导给 $s_R$ 的格点发散，尚未将其提升至固定的宏观长度。[原单色分量的质量界 (3)](single-current-distance.md)

## 冻结红线后，蓝簇可探测增厚到 $R^\alpha$ 的电荷

现在只用 $\Gamma$ 与 $K$，撤去上一节的第三张双真空图。取一枚固定内窗 $U$，与四个外源均有正距离。令 $T_s=(\Gamma+Q_s)\cap RU$，在非空时写

$$
 \operatorname{cap}_{G}(T_s)^{-1}
 =\inf_{\substack{\mu\ge0,\ \sum\mu=1\\ \operatorname{supp}\mu\subset T_s}}
   \sum_{z,z'}\mu(z)G(z-z')\mu(z').
$$

空集容量为零。对每个固定 $0<\alpha<1$，**原两电流四端率**满足

$$
 p_R\ \ge\ c_\alpha\,E_\Gamma\!
             \left[{\operatorname{cap}_{G}(T_{\lfloor R^\alpha\rfloor})\over R}\right].
                                                                    \tag{7}
$$

因此格距 $R^\alpha$ 以下的红线细节可以不进入容量试验。估计对一个仍有正概率的红记录成立时就能作证。它用真正的蓝磁腿补上从近邻到同一个格点的这段距离。

为证 (7)，先固定一整条红线及蓝端点 $c,d$。在 $z\in RU$ 条件于 $z\in K$ 时，$K$ 的律恰为两条独立 $zc,zd$ 有源电流在并图中的根分量律，来自一次换源。对每个冻结的目标 $\Gamma$，该根分量命中 $\Gamma$ 的概率至少是 $zc$ 源加真空的根分量命中 $\Gamma$ 的概率。具体地，从 $\Gamma$ 倒序交替揭两色分量，直至耗尽。按两份真空给每条尚未达 $z$ 的揭示历史计权，再添加 $zc,zd$ 两对源，其权重乘两个落在 $[0,1]$ 的余图二点比。只加 $zc$ 时保留第一个因子，故两对源的避让率从上受单对源加真空的避让率控制。有限图可先截断目标，耗尽后再放宽；下段实际只用有限个确定的红点。[分根电流对确定目标的反向揭示式 (1)、(2)](macroscopic-root-switch.md)

若 $\operatorname{dist}_\infty(z,\Gamma)\le s$，则 $\Gamma$ 从距 $z$ 至多 $s$ 的位置连向距 $z$ 至少 $4d_0R$ 的红端点。$d_0>0$ 可固定到使全部蓝端也在这范围外。每个 $s+1\le j\le d_0R$ 的整数半径选一个红点 $w_j$。在 $zc$ 源加真空律中，对 $w_j$ 的一访为 $G(z-w_j)G(c-w_j)/G(z-c)\asymp 1/j$，且 $|w_i-w_j|_\infty\ge|i-j|$。把访问指标乘 $1/\log(2+j)$ 后求和，实际均值至少 $c\Theta$，方差至多 $C\Theta$，其中

$$
 \Theta=\sum_{j=\max(2,s+1)}^{\lfloor d_0R\rfloor}{1\over j\log(2+j)}.
$$

这是近根估计中的确定性径向试验。相近半径用两访的两个顺序和 $G(w_i-w_j)\le C/(1+|i-j|)$；在 $j\ge2i$ 的远对，用 Coulomb 下界及梯度使归一化协方差至多 $C i/j$。这些界对选点、冻结路径和远端统一。由二阶矩不等式，命中概率至少 $c\Theta/(1+\Theta)$。当 $s\le R^\alpha$ 时，$\liminf\Theta\ge\log(1/\alpha)>0$。故存在 $\delta_\alpha>0$ 使

$$
 P\{K\cap\Gamma\ne\varnothing\mid z\in K,\Gamma,c,d\}
       \ge\delta_\alpha,\qquad z\in T_{\lfloor R^\alpha\rfloor}.
                                                                    \tag{8}
$$

这里第一次访问 $z$ 的是蓝增广簇，最终命中的目标始终是原红骨架。[实际单腿的径向加权访问计算及式 (5)](native-ray-recurrence.md)

取任意冻结红线决定的 $T_s$ 上单位电荷，记 $Z=\sum\mu(z)\mathbf1_{z\in K}$。蓝端点离窗有宏观余量，故一访至少 $c/R$，两访至多 $(C/R)G(z-z')$，包括对角。令 $B=\{K\cap\Gamma\ne\varnothing\}$。对 (8) 先乘一访概率再积分，得 $E[Z\mathbf1_B\mid\Gamma]\ge c\delta_\alpha/R$。另有 $E[Z^2\mid\Gamma]\le(C/R)\mathcal E_G(\mu)$。Cauchy–Schwarz 下界 $P(B\mid\Gamma)$，选最小能量并用 (1) 的 $P(B)\le2p_R$，即得 (7)。更一般地，对任意 $RU$ 中的非负电荷，分子可逐点用 $\Theta_z/(1+\Theta_z)$ 加权，其中 $\Theta_z$ 把下限换成离 $\Gamma$ 的实际距离。完全不用补偶边的强制开路。

在正 Coulomb 分支，$G\asymp(1+|z|)^{-1}$。若一条红记录只在固定宏观网格上逼近给定 Brown 支撑，网格以下的付费仍要达到某个 $R^\alpha$。例如 $s=R/\log R$ 时，$\Theta$ 的量级只有 $\log\log R/\log R$。即使已经知道某个收敛速率未定的格距 $o(R)$ 上的几何逼近，单用 (8) 仍可能失去常数。

## 同一张红图的占据与单色可达集

这里特取 $K_0$ 为产生 $\Gamma$ 的**同一条红有源电流**再加一份真空后的完整正分量。令 $A_1$ 为该有源电流的全部单色正边源分量，由 $A_j$ 开始纳入另一颜色一切碰到它的完整正分量，交替得到 $A_k$。每个 $A_k$ 都连通且包含 $\Gamma$ 和两个红端点。第二张蓝磁簇 $K$ 保持独立。在任意固定 $0<\alpha<1$、$s=\lfloor R^\alpha\rfloor$ 上有

$$
\begin{aligned}
 E\,\mathcal L_{0,R}\!\left(f\,\mathbf1_{\{\operatorname{dist}
                   (\,\cdot\,,A_k)\le s\}}\right)
       &\le C_\alpha\sqrt{kp_R},\\
 P_{\rm mark}\{\operatorname{dist}(w,A_k)\le s\}
       &\le C_\alpha\sqrt{kp_R}.
\end{aligned} \tag{8a}
$$

式中距离均用格点单位。第二行的 $w$ 以 $f$ 在两色的真实共同格点中取样，且整份记录按 $I_R$ 加权归一。第一行使用原来的未加权红分量律。在任何 $k_R p_R\to0$ 的层数上，$A_{k_R}$ 的 $R^\alpha$ 邻域只承载趋零的红 Brown 归一占据。$k_R$ 可选为一个趋于无穷的整数序列。

令 $J=c_R\sum_{z\in K_0\cap K}f(z/R)\mathbf1_{\{\operatorname{dist}(z,A_k)\le s\}}$。冻结**整个**红记录后，$A_k$ 的连通性已足以把 (8) 中的红目标换为 $A_k$。于是

$$
 \delta_\alpha E J
 \le E\!\left[J\mathbf1_{\{A_k\cap K\ne\varnothing\}}\right]
 \le (E I_R^2)^{1/2}\,P(A_k\cap K\ne\varnothing)^{1/2}
 \le C\sqrt{kp_R}.
$$

末步用每次换色的原四点费用 $P(A_k\cap K\ne\varnothing)\le 2kp_R$。除以有正极限的 $EI_R$ 就得标记律结论。对独立蓝色先求一访，每个候选 $z$ 的 $P(z\in K)\ge c/R$，且 $c_R/R\asymp a_R$，即得第一行。用 $f$ 从上包络任一紧子窗的指示函数也成立。两色可以互换。因此一个由真实相交局部时选出的点，离任一色的全部前 $k_R$ 层都超过 $R^\alpha$ 的概率趋一。这把高斯假设所需的空间分离定位在原有源分量与它自己的增广占据之间。[有限换色层的原测度比较 (1)](magnetic-color-generation.md) · [实际交点的二阶矩 (9)](macroscopic-root-switch.md)

## 从一个可检测的真实格点穿出固定体窗

将 $f$ 的支撑取在一个固定球 $U$ 的内部。在稍大的球内选光滑 $0\le W\le1$，其支撑避开四外源，且在 $\operatorname{supp}f$ 的固定 $r$ 邻域恒为一。独立的两张完整磁簇用真实共同格点权 $I_R$ 作 Palm 加权，记 $P_{\rm mark}$ 为归一后的律。可另外按 $f$ 在共同点中标出一枚真格点。对原红增广簇的占据 $\mathcal L_{0,R}=a_R\sum_{z\in K_0}\delta_{z/R}$，有

$$
 \limsup_R P_{\rm mark}\{\mathcal L_{0,R}(\operatorname{supp}W)
                          \le u\}\le C e^{-c/u}
             \qquad (0<u<u_0).                                    \tag{9}
$$

蓝簇同时满足相同下尾估计。它们必须从被标的内部格点向外部磁端连出，这一处跨窗的实际占据可有统一下尾。

具体地，令 $C_{tW}=(C^{-1}+tW)^{-1}$，$L_b(z)= (C C_{\rm src})(z)(C D_{\rm src})(z)/C(C_{\rm src},D_{\rm src})$ 为蓝桥的一访密度（这里 $C_{\rm src},D_{\rm src}$ 是蓝源）。真实共同格点读数的联合收敛、一致二阶矩和 Brown 时间积分给

$$
 \lim_R E\,[I_R e^{-t\mathcal L_{0,R}(W)}]
 = \int f(z)L_b(z)
     {(C_{tW}A)(z)(C_{tW}B)(z)\over C(A,B)}\,dz .
                                                                    \tag{10}
$$

在 Brown 路径积分中以红占据标一个时刻，使其位置为 $z$。标记前后均用 $tW$ 杀灭，两个 Green 势相乘即为右式。也可先对相交局部时在空间平滑，分别对独立两桥取期望，再用其均方极限撤去平滑。固定 $t$ 后，(10) 只用了对同一批格点及固定连续测试的联合收敛。[真实格点的相交局部时 (9)](macroscopic-root-switch.md) · [任意局部势的 Brown 表示](current-occupation-limit.md)

对 $z\in\operatorname{supp}f$，从 $z$ 抵达任一远源前须先离开 $B_r(z)$，出球后无杀灭的远源势有固定上界。从球心的 Brown 生成元写作 $D_0\Delta$。在球内解径向方程 $D_0\Delta v=tv$、球面值一，得到 $E_z e^{-t\tau_{B_r(z)}}=\zeta/\sinh\zeta$，其中 $\zeta=r\sqrt{t/D_0}$。强 Markov 性使 (10) 至多为 $C e^{-c\sqrt t}$。$E I_R$ 的极限严格为正，故 Palm 下小占据概率的上极限至多 $C\exp(tu-c\sqrt t)$。先对给定 $u$ 取 $t$ 为固定的 $c^2/(4u^2)$ 即得 (9)。同一论证允许 $W$ 只覆盖一张把内部标记与全部外源隔开的固定厚球壳，在壳中面停下后使用内接小球的首出界。[双真空两标记厚壳估计 (9)](vacuum-palm-occupation.md)

若仅要求红单色骨架进入这个球，(9) 的 Palm 权不再存在。Brown 桥的占据泛函可在标出的实际共同格点上排除低质量穿窗，(7) 也把亚线性固定幂尺度的近遇传给真实红线。目前没有证明这样的共同格点靠近红线的概率有尺度一致下界，也未证明进入任意内球的单色段都带有 (9) 所需的占据质量。式 (2)–(6) 给出了同一批 Gibbs 标记在这一缺口上实际发生的硬删除与清除差异。
