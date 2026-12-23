# 用全阶局部占据矩改进临界接触下界

对[正四面体的同盒实验](tetrahedron-contact.md)，固定四枚球源后，可选一个充分大而固定的外盒半宽比 $M$。令 $h=h_R$ 为 SQ 高度参数中的二点值，$A=R^{3/2}h$，$w_R(x)=e^{-|x|^2/(2R^2)}$，记

$$
\lambda=\sum_x w_R(x)G(x),\qquad
B=\sum_x e^{-|x|^2/(4R^2)}G(x)^2,\qquad L=1+\log B .
$$

在每个充分大的原 SQ 尺度上，指定的一条配对的真实奇分量相遇率满足

$$
p_o\ \ge\ c\,\frac{h\lambda}{B^2 L^2},
\qquad p_o\ \ge\ c R^{-1/3}[\log(2+R)]^{-2}. \tag{1}
$$

若 $A$ 有界，第一式给 $c[\log(2+R)]^{-2}[1+\log\log(3+R)]^{-2}$。在这几式中四个宏观源的横向支撑两两分离，且其原场磁腿也有下界。从 $p_o$ 到原归一化混合缺口的系数有统一正下界。下面的 $G$ 均为精确临界无限自由态二点。

## 把有足够质量的实际红记录留在公共内区

以 $s=R$ 的完整高斯权重 $w_R$ 作为单红源端点混合的参考，$\lambda\asymp R^3h$、其源方差 $\asymp R^3\lambda$。红色 $A\to B$ 两个指定形状在紧支撑上由 $Cw_R$ 上盖，而其跨区二点和 $\gtrsim R^6h$，故完整记录的密度比有统一上界。原生质量线性下尾及包含估计遂给固定 $M_0,b>0$，使无限红测度中

$$
\mathcal A=\{S\subset Q_{M_0R},\ N:=|S|\ge b\lambda/B\}
$$

的概率至少 $1/2$。确实，可将参考测度中两种坏事件的概率各压到密度比上界倒数的四分之一。[带源质量与包含 NMT4–NMT5](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md) · [原端点密度比较](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md)

在任意固定倍数 $T$ 的空间范围内，所选 SQ 尺度还有 $G(z)\ge c_T h$（$|z|_1\le TR$）。为见超出原 SQ 裕量时的结论，用同一枚固定非负空间切片 $X$。$C(t)=\langle X,e^{-tRH}X\rangle$ 的 $C(0)\le C_0$、$C(1)\ge c_0$；谱正性与 Jensen 给 $C(T)\ge C(0)[C(1)/C(0)]^T$ 于整数 $T\ge1$。每一条跨切片腿由轴向 $G(TRe_1)$ 上界；切片两份系数和之积为 $O(b_R^2R^6)=O(1/h)$。得轴向下界，再用 MMS 及轴向单调性。[原切片磁腿](interior-cylinder-scale.md)

现在选足够大的固定 $M$，令 $\Gamma=Q_{MR}$。对 $v\in Q_{M_0R}$ 和蓝球源的任一端点 $z$，上述全格下界减去六面镜像费用 $C h/(M-M_0-O(1))$ 后，仍有 $G_\Gamma(v,z)\ge c_{M_0}h$。各蓝源势 $F_i(v)=\sum_z f_i(z/R)G_\Gamma(v,z)$ 在内区因而都 $\asymp R^3h$。完整原生记录在 $\mathcal A$ 上由有限 $\Gamma$ 从上支配，磁腿归一化在有限图只会变小，故有限红源同样有 $\mathbb P_\Gamma(\mathcal A)\ge1/2$。[原记录支配](common-box-energy.md) · [自由面费用](free-cylinder-variance.md)

给红记录放质量 $\mu(v)={\bf1}_{\mathcal A}{\bf1}_{v\in S}/N$。在蓝色的辅助源加真空查询上，内区一访概率 $\ge c h$，二访概率 $\le C h G(v-w)$。给定红记录，对 $\sum\mu(v){\bf1}_{v\in K}$ 作二阶矩下界，再平均红色。原单侧比较、正四面体配对对称与 $\mathbb P_\Gamma(\mathcal A)\ge1/2$ 共同给

$$
p_o\ \ge\ \frac{c h}{E_\Gamma\mathcal E},\qquad
\mathcal E=\sum_{v,w}\mu(v)\mu(w)G(v-w). \tag{2}
$$

这里在 $\mathcal A$ 上有单位质量，平均能量取倒数的步骤用 $E[{\bf1}_{\mathcal A}/\mathcal E]\ge\mathbb P(\mathcal A)^2/E\mathcal E$；坏记录不取倒数。蓝色辅助查询仅用于估计原生相遇率。

## 允许矩阶随有限盒增长

对站点小盒 $U\subset\Gamma$，设 $d_U=\max_{x\in U}\sum_{y\in U}G(x-y)$。同一个物理红测度在每个整数 $m\ge2$ 满足

$$
E_\Gamma |S\cap U|^m
\ \le\ C_{\rm geom}\,D_m\,\frac{\lambda}{R^3}|U|\,d_U^{m-1},\qquad
D_m=2^{1-m}\left|(\operatorname{sech}^4)^{(2m-2)}(0)\right|. \tag{3}
$$

推导使用已建立的有限图全阶占据矩 OM2。先在红源的未归一化端点和中，以常数倍的全盒源 $w=1$ 上盖 $f_Af_B$，仍除以原红磁腿 $C_2\gtrsim R^3\lambda$。原生分量包含于加独立真空后的实际源分量。对后者的每个根 $k$，取测试率 $q_i=\epsilon{\bf1}_U(i)$，$\epsilon>0$ 取到 $\epsilon(G_\Gamma w)_i\le1$。OM2 上下齐次的 $\epsilon^m$ 可消去。最后按未归一化权重 $w_k(G_\Gamma w)_k$ 对根求和，得分子至多 $D_m F_U^{\mathsf T}(G_\Gamma|_{U\times U})^{m-1} F_U$，其中 $F=G_\Gamma w$。由 $\sup F\le C_M\lambda$ 及逐项非负的行和界即得 (3)。这只借增广上界，分母 $N$ 始终取原红记录自己的顶点数。[OM1–OM2 及完整推导](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-all-occupation-moments.md) · [全阶 Ursell 单调性](https://arxiv.org/abs/2207.12247) · [该定理的勘误](https://arxiv.org/abs/2611.09151)

以边长约 $r$ 的格盒覆盖 $Q_{M_0R}$ 并向各方向扩大一倍，覆盖重数有界。以 $a_j=|S\cap U_j|$ 计扩大盒中的原点数。由 (3)，$\sum_j E a_j^m\le C D_m\lambda\,\chi_{6\lceil r\rceil}^{m-1}$ 于 $1\le r\le C_{M_0}R$，其中 $\chi_r=\sum_{|z|_\infty\le r}G(z)$。同一记录上的 $r$ 内点对数至多 $\sum_j a_j^2$，且

$$
\sum_j a_j^2\le (C N)^{(m-2)/(m-1)}
                 \left(\sum_j a_j^m\right)^{1/(m-1)} .
$$

除以 $N^2$，在保留事件用 $N\ge b\lambda/B$，再用 Jensen。$\operatorname{sech}^4 z$ 在单位复圆内解析有界，故 $D_m^{1/(m-1)}\le C m^2$。取 $m=\max\{2,1+\lceil\log B\rceil\}$ 得

$$
E_\Gamma\sum_{|v-w|_\infty<r}\mu(v)\mu(w)
\ \le\ \min\left\{1,\,C L^2\,\frac{B}{\lambda}\,\chi_{6\lceil r\rceil}\right\}.
\tag{4}
$$

这里用的是每个有限图上的全阶不等式，没有对随 $R$ 增长的场矩取连续极限。固定四阶的同样插值曾给出 $B^{4/3}/\lambda$ 的系数。[四阶插值 NLA13–NLA16](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-local-occupation-kernel-average.md)

对 $\mathcal E$ 按距离作二进分解。MMS 给半径 $r$ 壳上 $G\le C\chi_{Cr}/r^3$。用 (4) 的第二个上界后，所收的壳和满足 $\sum_{r=2^j\le C_{M_0}R} r^{-3}\chi_{Cr}^2\le C_{M_0}B$。这是把各二进内壳的 $G$ 平方和开根后，与可和权 $2^{-3j/2}$ 卷积的离散 Hardy 不等式；在固定倍数的 $R$ 内，高斯截权有正下界。原点另付 $1/N\le C B/\lambda$。于是 $E\mathcal E\le C L^2B^2/\lambda$，代入 (2) 得 (1) 第一式。[壳平方和 NBS7–NBS13](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-kernel-bubble-summation.md)

在 SQ 上 $\lambda\asymp R^3h$，且 $B\le C A^2\log(2+R)$：记录内平方壳求和，记录外用轴向单调性及高斯尾。红外还给 $A\le C R^{1/2}$，故 $L\le C\log(2+R)$。第一式至少给 $c A^{-2}\log(2+R)^{-4}$；[路径下界](tetrahedron-contact.md)同时给 $c A R^{-1/2}/\log(2+R)$。取两者按 $1/3,2/3$ 的加权几何平均即得 (1) 第二式。$A$ 有界时保留 $L=O(1+\log\log(3+R))$ 即得所述对数改进。这些已付下界均可趋零。

## 不假设临界指数的进一步子列

上式 (4) 还保留了大距离处的单位上界。利用它，任给 $\varepsilon>0$，在无界的原 SQ 子列上有

$$
p_o\ \ge\ c_\varepsilon R^{-(\sqrt{13}-3)/2-\varepsilon}.
\tag{5}
$$

外盒、耦合和四枚宏观磁源与 (1) 相同。设 $q(k)=G(ke_1)$，以
$p_*=\liminf_{k\to\infty}[-\log q(k)]/\log k$ 记录最慢的多项式衰减。红外及原 SQ 下界给 $1\le p_*\le3/2$，无需假定比值有极限。任取小 $\delta>0$，全尺度有 $G(z)\le C_\delta(1+|z|_\infty)^{-p_*+\delta}$。还有一条 SQ 子列满足 $h\ge c_\delta R^{-p_*-\delta}$。若 $p_*<3/2$，取足够小的 $\delta<3/2-p_*$，在 $q(n)\ge n^{-p_*-\delta}$ 的无界时刻选此前 $(1+k)^{3/2}q(k)$ 的最大值点 $k$。这些记录无界，且该最大值至少是 $c(1+k)^{3/2-p_*-\delta}$；取 $R=\lfloor k/16\rfloor$。若 $p_*=3/2$ 则原 SQ 即可。[实际记录的两种选择](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md)

写 $p=p_*$。在所选子列，$\lambda\ge c R^{3-p-\delta}$，$\chi_r\le C_\delta (1+r)^{3-p+\delta}$，$B\le C_\delta R^{3-2p+2\delta}$，故 $L^2 B/\lambda\le C_\delta R^{-p+4\delta}$。取 $k=p/(3-p)$，把能量和分在 $r_*=R^k$。在此以下的二进壳，用 (4) 的第二项与全尺度二点上界，每壳至多 $C_\delta R^{-p+4\delta}r^{3-2p+2\delta}$。增长幂严格正，求和至 $r_*$ 花 $C_\delta R^{-kp+(4+2k)\delta}$，对角点已包含。在此以上用单位总质量及二点上界，至多 $C_\delta R^{-kp+k\delta}$。所以 (2) 给

$$
p_o\ \ge\ c_\delta R^{-p(3-2p)/(3-p)-(5+2k)\delta}.
$$

另一方面，[原生路径估计](tetrahedron-contact.md)在这条子列上至少给 $c_\delta R^{-(p-1)-2\delta}$。因此可取两个主指数的较小者。$p-1$ 递增，$p(3-2p)/(3-p)$ 在 $[1,3/2]$ 的导数为 $(9-12p+2p^2)/(3-p)^2<0$。两者在 $p=(\sqrt{13}-1)/2$ 相等，最坏主指数约 $.302776$。取 $(5+2k)\delta<\varepsilon$ 即得 (5)。在两端 $p=1$ 或 $3/2$ 还可给出任意小负幂的子列下界，仍不能由此推出正的尺度上极限。

## 原无限态中不同相遇平移的数目

在正四面体形状上，固定配对的未归一化真实奇分量相遇质量 $J_H$ 满足 $D_{4,H}/3\le J_H\le D_{4,H}/2$，有限立方盒与无限立方格都适用。逐点 Ursell 单调性由此给出不带加性误差的

$$
J_\infty\ge D_{4,\infty}/3\ge D_{4,\Gamma}/3\ge 2J_\Gamma/3.
$$

把四个源各略扩成一个固定光滑包络，扩展后仍相互横向分离，且蓝色两个包络在任意 $|z|_\infty\le\eta_0 R$ 的平移后都逐点上盖原蓝源，$\eta_0>0$ 固定且充分小。对每个 $z$，以原无限电流的非负记录权重比较，扩展后的同一配对的原生相遇质量至少为 $J_\infty$。两枚扩展磁腿的未归一化二点和都至多 $C R^6h$，原有限磁腿均至少 $c R^6h$。无限态平移不变性允许把第二记录移回，从而对于扩展源的两个独立原生奇分量有

$$
\mathbb E\big|(S_1-S_2)\cap Q_{\eta_0 R}\big|
\ \ge\ c R^3 p_o^{\Gamma}.
$$

因此 (5) 给实际无限态至少 $c_\varepsilon R^{3-(\sqrt{13}-3)/2-\varepsilon}$ 个不同三维相遇平移的期望，且平移前后四个外源都维持宏观横向分离。若要求两条源位移在前两轴的投影不平行，可取对称等价的 $AD\mid BC$ 配对并收窄原球。这一结论限制相对平移的范围，接触点本身可在全格任意处。[平移与原记录的关系](translated-path.md)
