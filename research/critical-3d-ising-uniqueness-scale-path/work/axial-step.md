# 相邻两个轴向自旋对的比较

设 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle$，考察同一原无限临界自由态上的
$$
 s_n=n\log\frac{q(n)}{q(n+1)}\qquad(n\in\mathbb N).
$$
这个量只比较相隔一个格步的两个轴向自旋对。它沿全整数序列有有限极限，当且仅当原光滑窗归一化的协方差沿**全实格距**唯一。若 $s_n\to s$，则 $1\le s\le3/2$，唯一核为 $c_{\psi,s}|x|^{-s}\,dx$。还有不需假设该读数收敛的实际代价：在 $s_n$ 大的单个半径，任意固定的分离正源协方差均受 $C(1+s_n)^3 e^{-c s_n}$ 控制。下面先给这种与原距离直接相关的估计。

## 一个陡降格步决定此前的空间范围

轴向自旋二点有正转移谱，故 $\ell_n=\log(q(n)/q(n+1))$ 非负、非增。具体地，正 Laplace 表示给 $q(n+1)^2\le q(n)q(n+2)$；也可先在亚临界温度证明再传至临界。只需 $n\ge1$，有限个起始格步并入常数。另用 MMS 的 $q(|z|_1)\le G(z)\le q(|z|_\infty)$。[轴向谱表示和单调性的原模型推导](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/two-point-regularity.md)

以 $H_n$ 及 $E_n$ 表示原热权磁化率和位移律，如[球边界估计](ball-boundary.md)。对任意固定 $\alpha>0$，
$$
 E_n[(|z|/n)^\alpha]\le C_\alpha(1+s_n)^{-\alpha}.                     \tag{1}
$$
对 $s_n\le4$，由固定阶热矩的原格壳比较即得。对 $s_n>4$，置 $r=\lceil n/(1+s_n)\rceil$。由于 $\ell_n\le\ell_1<\infty$，取整后 $r\asymp n/(1+s_n)$。内 $\ell^1$ 球在热权下给 $H_n\ge c r^3 q(r)$。对 $r\le j\le n$，
$$
 q(j)\le q(r)\exp[-(j-r)s_n/n].
$$
先处理 $|z|_\infty\le2r$，此处的 $\alpha$ 阶矩至多 $(2\sqrt3\,r/n)^\alpha$ 乘该区概率。在 $2r<|z|_\infty\le n$，上式与 MMS 给指数截尾 $C q(r)e^{-c|z|/r}$，求和后以 $C_\alpha(r/n)^\alpha$ 控制归一化贡献。在 $|z|_\infty>n$ 用 $q(n)\le C q(r)e^{-c s_n}$；热核的总加权矩为 $O_\alpha(n^3)$，归一后只余 $O_\alpha((1+s_n)^3e^{-c s_n})$，可吸收进 (1)。

若 $f,g$ 是固定紧支光滑实源，支撑距离严格为正，则所有相关位移均有 $|z|_\infty\ge c_{f,g}n$。同一证明给
$$
 |\operatorname{Cov}(X_{1/n}(f),X_{1/n}(g))|
 \le C_{f,g}(1+s_n)^3 e^{-c_{f,g} s_n}.                                \tag{2}
$$
在足够大的 $s_n$ 上对 $c_{f,g}n\le|z|_\infty\le n$ 用前一段指数界，越过 $n$ 用 $q(n)$；有界的 $s_n$ 由方差界处理。两源求和至多 $C n^6$ 项，归一化 $b_n^2\asymp(n^3 H_n)^{-1}$，所以这个相对空间截尾直接作用于原场。在四枚两两分离的源上，电流四点界 $|U_4|\le2G_{12}G_{34}$ 与绝对值包络给两个这种界的乘积。固定重叠源上的原窗四阶缺口则有 $B_n\le C(1+s_n)^{-3}$，由 (1) 的一、二阶与[原四源估计](ball-boundary.md)得到。原方差与白噪声方差的差为 $O_f((1+s_n)^{-2}+n^{-3})$，沿用[实际热权界](white-endpoint.md)。因此任何 $s_n\to\infty$ 的子列在这些原半径上就产生白噪声。已有无接触项切线随即给出严格非唯一性。是否有这种陡降格步仍未知。

## 由格步极限恢复协方差

若 $s_n\to s<\infty$，在 $[n,tn]$ 上直接望远镜求和 $\log q(j)-\log q(j+1)=s_j/j$，得到
$$
 q(\lfloor tn\rfloor)/q(n)\longrightarrow t^{-s}
$$
于正的紧 $t$ 区间上一致。这也适用于实基准半径取整。红外界 $q(n)\le C/n$ 迫使 $s\ge1$。又因 $q(n)=n^{-s+o(1)}$、$G(z)\le q(|z|_\infty)$ 及 $\chi_n\gtrsim n^{4/3}$，得到 $s\le5/3<3$。

此时对任一 $0<\varepsilon<3-s$，将 $s_j\le s+\varepsilon$ 在 $j\le n$ 上求和并吸收有限个早期格步，得到 $q(j)/q(n)\le C_\varepsilon(n/j)^{s+\varepsilon}$。结合内 $\ell^1$ 球下界与 MMS 壳求和，
$$
 \chi_n\asymp n^3 q(n),\qquad
 \limsup_{n\to\infty}\frac{\chi_{\lfloor\delta n\rfloor}}{\chi_n}
 \le C_\varepsilon\delta^{3-s-\varepsilon},\quad 0<\delta<1.           \tag{3}
$$
这排除了点源读数看不到的接触质量。沿原场任一子列取场切线、再取 $b_R^2R^6 q(\lfloor R\rfloor)$ 的极限。由 (3) 它具有统一的正上下界。有序分离点上的原自旋关联沿同一律子列局部一致收敛，故径向切线核在距离 $t$ 处等于该常数乘 $t^{-s}$。由 (3) 无接触项，原窗方差一固定了常数，每个子列返回同一协方差。原模型存在一枚短距核受 $C|x|^{-3/2}$ 上盖的无接触项切线，故还得到 $s\le3/2$。[分离点、归一化及特选切线输入](../input/foundation.md)

反向，若全协方差唯一，精确尺度流和[球方差选择定理](ball-variance.md)已给其形状为 $c|x|^{-s}$，$1\le s\le3/2$。分离点局部一致收敛及 $c>0$ 使原轴值比 $q(\lfloor tn\rfloor)/q(n)$ 沿全体趋于 $t^{-s}$。轴向对数凸性现在允许对这个极限取一个格步的斜率：对固定 $0<\delta<1/2$，在 $[n,\lceil(1+\delta)n\rceil]$ 及 $[\lfloor(1-\delta)n\rfloor,n]$ 的各步上夹住 $\ell_n$，得到
$$
 \frac{s\log(1+\delta)}{\delta}\le\liminf s_n
 \le\limsup s_n\le\frac{-s\log(1-\delta)}{\delta}.
$$
令 $\delta\downarrow0$ 即得 $s_n\to s$。这一步不把协方差的普通点态收敛直接微分。

还有一个对判读白噪声有用的门槛。若 $\limsup s_n<3$，上面 (3) 的证明只需把 $s+\varepsilon$ 换成一个严格小于三的统一上界，即可在所有晚尺度排除接触项。因此若原模型出现白噪声切线，必有 $\limsup s_n\ge3$。另一方面，若 $\limsup s_n>3/2$，即使它有界，选择定理已经排除全协方差唯一。这些条件均只需观察相邻两枚轴向自旋对。

## 单枚轴向自旋对的质量与白噪声

在整数半径 $n$ 设
$$
 \omega_n=\frac{n^3q(n)}{H_n},\qquad \Lambda_n=1+\log^+(1/\omega_n).
$$
对同一序列 $n\to\infty$，原场收敛至白噪声当且仅当 $\omega_n\to0$。有限尺度还有
$$
 E_n[(|z|/n)^\alpha]\le C_\alpha\Lambda_n^{-\alpha},\quad
 |\phi_{1/n}(t;f)-\phi_{\rm white}(t;f)|
       \le C_{f,t}(\Lambda_n^{-2}+n^{-3}),\quad B_n\le C\Lambda_n^{-3}. \tag{4}
$$
任一固定分离源对的原协方差在 $\omega_n\le1$ 时还以 $C_{f,g}\omega_n^{c_{f,g}}$ 控制。

证明以 $\ell^\infty$ 范数分壳，其与欧氏范数等价。$\omega_n\le C$ 来自内 $\ell^1$ 壳的 MMS 下界，且该壳给 $h_n\ge c\omega_n$。反向只须处理 $\omega_n$ 小。对 $4/n\le u\le1/2$，令 $k=\lfloor un\rfloor$，$l=\lfloor k/2\rfloor$。内球给 $q(l)\le C H_n/k^3$。轴向对数凸性给
$$
 q(k)\le q(l)^{1-\theta}q(n)^\theta,\qquad
 \theta=\frac{k-l}{n-l}\ge c u .
$$
因此壳 $k\le |z|_\infty<2k+2$ 的热权概率至多
$C[(k/n)^3\omega_n]^\theta\le C e^{-c u\Lambda_n}$，壳内位移矩还可乘 $C_\alpha u^\alpha$。用 $u=2^{-j}$ 求和，$u\le1/\Lambda_n$ 部分是几何级数，其余部分指数可和，得到 $C_\alpha\Lambda_n^{-\alpha}$。对 $|z|_\infty\ge n/2$ 用 $q(\lfloor n/2\rfloor)$ 的同一插值及热核尾求和。$|z|_\infty\le 5$ 的项至多 $C_\alpha n^{-\alpha}$；$\ell_n\le\ell_1$、$H_n\le Cn^2$ 给 $\Lambda_n\le Cn$。这证明矩界。若两源固定分离，只需对 $|z|_\infty/n$ 有正下界的区间求和，即得所述幂次。代入热权白噪声界与 (5) 的一、二阶矩乘积估计（见[球边界稿](ball-boundary.md)）即得 (4)。逆向若原场沿给定序列为白噪声，则已有[固定实频探针式 (8)](axial-heat-comparison.md)给 $h_n\to0$，故 $\omega_n\to0$。

这个读数还从**两个端点的真自旋对**选出原场的中间白噪声尺度。令 $v_i=2^{3i}q(2^i)$、$T_i=\sum_{k=0}^i v_k$。逐壳用 MMS 上、下界有 $T_i\asymp H_{2^i}$；下界在各不交的 $\ell^1$ 壳上取 $q(2^k)$，上界在 $\ell^\infty$ 壳上用 $q(2^{k-1})$。假设对某个 $j,m$ 有 $v_{j+m}/v_j\le e^{\epsilon m}$，$\epsilon\ge0$。在这段 $m$ 步中至少有一个 $j<i\le j+m$ 满足
$$
 \omega_{2^i}\le C\left[\epsilon+\frac{\log(2+m)}{m}\right].           \tag{5}
$$
确切地，令 $\delta=\min_{j<i\le j+m}v_i/T_i$。由 $T_i\ge T_{i-1}/(1-\delta)$，
$\delta e^{\delta m}v_j\le v_{j+m}\le e^{\epsilon m}v_j$。若 $\delta<1/m$ 已足够，否则取对数给 $\delta\le\epsilon+(\log m)/m$。式 (4) 将选到的原半径的误差传给全场，允许中途多个半径不满足该小量。例如当 $q(2^{j+m})/q(2^j)\le C_0 2^{-3m}$ 时，该半径的特征函数误差为 $O_{f,t,C_0}((\log(2+m))^{-2}+2^{-3i})$。

等价地，原模型**没有白噪声切线**当且仅当存在 $\eta>0,c>0$，使所有充分大的整数 $N\ge n$ 均有
$$
             \frac{q(N)}{q(n)}\ge c(N/n)^{-3+\eta}.                   \tag{6}
$$
事实上，若没有白噪声切线，(4) 迫使晚二幂尺度上 $\inf v_i/T_i>0$。按 (5) 的证明迭代给出 $v_i/v_j\ge c\,2^{\eta(i-j)}$，再用轴向单调性把端点向相反方向取整至二幂。反向，(6) 给 $\chi_n\le Cn^3 q(n)$ 和 $\chi_{\delta n}/\chi_n\le C\delta^\eta$（对固定 $\delta>0$ 取晚尺度），从而所有实格距的切线都无接触项。特别地，两端足够长时若实际轴值衰减达到或超过三次方的对数平均，(5) 已经选择到真正的白噪声子列并严格否定唯一性。原模型是否有这种区间仍待判定。

