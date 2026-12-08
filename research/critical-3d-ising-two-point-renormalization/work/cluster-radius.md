# 原根簇的一臂概率与大体积条件下的空间半径

取三维临界最近邻 FK–Ising 原点簇，记 $N=|C(0)|$、$T=\max_{x\in C(0)}\|x\|_\infty$，给定此簇在其中均匀取一站 $Z$。以 $u_n=\Pr(T\ge n)$ 为无限体积一臂，以 $w_n$ 为半径 $n$ 立方中接至全接线边界的一臂。边界置于最外一层或其外邻层只差一个格距。原格 Gibbs 与 FK 对应给 $u_n\le w_n$，$w_n$ 亦即正边界下中心磁化（按相应的外邻层约定）。若 $p_*=3/2$，则
$$
 u_n=n^{-3/4+o(1)},\qquad w_n=n^{-3/4+o(1)}.                    \tag{1}
$$
并且对任意固定 $\epsilon>0$，存在 $c_\epsilon>0$ 使
$$
 \Pr\!\left(m^{4/9-\epsilon}\le\|Z\|_\infty\le T
         \le m^{4/9+\epsilon}\;\middle|\; N>m\right)
       \ge 1-O_\epsilon(m^{-c_\epsilon}).                         \tag{2}
$$
两侧均在同一个体积阈值条件下，同时控制一枚均匀点及整个簇的最远点。将范数换成欧氏距离并略减 $\epsilon$ 有相同结论。因而任一真实一臂的对数衰减率沿一列尺度偏离 $3/4$ 达固定量，或 (2) 的窗口外在无穷多体积上留有固定份额，均推出 $p_*<3/2$。证明只用近临界二点与磁化不等式；不涉及格点 Yukawa 展开。

## 无条件的无限体积一臂下界

写 $\Lambda_r=[-r,r]^3\cap\mathbb Z^3$、$\chi_r=\sum_{x\in\Lambda_r}G(x)$、$J(r)=1+\sum_{k=1}^r kq(k)$。对全部 $n\ge1$，
$$
 \boxed{\quad u_n\ge \frac{c}{\chi_n^{1/4}J(n)^{3/4}}\ge c' n^{-5/4}.\quad}       \tag{5}
$$
若存在全尺度对数衰减指数，即 $q(n)=n^{-p+o(1)}$，还有 $u_n\ge n^{-p/2+o(1)}$。仓内的一臂研究已由磁化方差导出 $n^{5/4}u_n\to\infty$，正边界的端点指数也有热场证明。这里保留首次倍增半径及其对 $\chi_n,J(n)$ 的依赖，并用两种边界的估计定位按体积条件的原根簇。[原 FK 一臂](../../critical-3d-ising-uniqueness-fk-geometry/work/one-arm.md) · [端点的正边界磁化](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)

已有三维无限体积一臂定理在假设该指数存在时给 $n^{-5/4+o(1)}$ 的下界。这里用同一个平移方盒中 FK 局部质量的一矩与四矩代替固定原点的三点估计。[van Engelenburg 等，定理 1.12](https://arxiv.org/html/2510.23423v2#S1.SS2)

任取整数 $R\ge n$，在 $D=\Lambda_{2R}$ 中写 $s_C=|C\cap D|$，$V_D=E\sum_C s_C^2$。设 $A_{R,n}$ 为 $D$ 内两端距离 $\|x-y\|_\infty>2n$ 的同簇有序对的期望数。只保留第一站在 $\Lambda_R$、位移在 $\Lambda_R\setminus\Lambda_{2n}$ 的项，得到
$$
 A_{R,n}\ge |\Lambda_R|(\chi_R-\chi_{2n}).
$$
另一方面，只需考虑直径大于 $2n$ 的簇，其中每站到该簇某站的距离均大于 $n$。以联合测度 $dP(\omega)\sum_C$ 应用 Hölder，并以平移不变性对第一矩求和，给
$$
 A_{R,n}\le E\!\sum_{\mathrm{diam}_\infty C>2n}s_C^2
 \le (|D|u_n)^{2/3}(E\!\sum_C s_C^4)^{1/3}
 \le (|D|u_n)^{2/3}(3V_D^2)^{1/3}.
$$
末步是独立簇着色和零场 Ising 四矩配对上界。MMS 使 $V_D\le |D|\chi_{4R}\le C R^3\chi_R$。这里用到对固定 $b\ge1$，$\chi_{br}\le C_b\chi_r$：盒外壳每点的二点均至多 $q(r)$，且盒内接 $\ell^1$ 球给 $r^3q(r)\le C\chi_r$。因此只要 $\chi_R\ge2\chi_{2n}$，就有
$$
                      u_n\ge c\,\sqrt{\chi_R}/R^{3/2}.                \tag{6}
$$

取 $R$ 为 $2n$ 起连续加倍首次使 $\chi_R\ge 2\chi_{2n}$ 的半径，临界易感率发散保证存在。固定倍率界给 $\chi_R\asymp\chi_n$。内接 $\ell^1$ 壳的 MMS 下盖给 $\sum_{k\le R} k^2q(k)\le C\chi_R$，而外接 $\ell^\infty$ 壳的上盖给 $\chi_n\le C n J(n)$。从而
$$
 J(R)\le J(n)+C\chi_R/n\le C'J(n).
$$
三维 Duminil-Copin–Panis 近临界下界在临界点给 $q(R)\ge c/[R J(R)]$；其原分母的 $\chi_{4R}$、$R J(2R)$ 都至多 $CRJ(R)$，由壳求和及 $q$ 单调。结合 $R^3q(R)\le C\chi_R$，得到 $R\le C[\chi_n J(n)]^{1/2}$。将此代入 (6) 得 (5) 第一项。红外界使 $\chi_n\le C n^2$、$J(n)\le C n$，从而得第二项。[二点下界，定理 1.3](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf#page=5) · [FK 簇质量的四矩界](cluster-distance.md)

同一下界还能在确定的有限自由盒内实现。取上述首次倍增的 $R$、固定大整数 $M$，先在宿主 $\Lambda_{MR}$ 中重复长对计数。对 $\Lambda_{2R}$ 内任意一对，有限自由与全格二点的差至多为六个面的镜像二点之和，故至多 $6q(\lfloor cMR\rfloor)$。滑动红外给 $q(\lfloor cMR\rfloor)\le C\chi_R/(MR^3)$，各常数独立于 $M\ge10$。总损失至多 $C R^3\chi_R/M$；固定充分大的 $M$ 后，至少保住原长对下界的一半。有限自由盒的四矩仍受全格方差平方控制。对每个 $z\in\Lambda_{2R}$，由体积单调性，有限盒中从 $z$ 至 $z+\partial\Lambda_n$ 的概率至多为较大盒 $\Lambda_{(M+2)R}$ 中的中心一臂。于是 (6) 对这一较大自由盒的中心一臂也成立。特别有固定 $C_0$ 使 $\Lambda_{\lceil C_0n^{3/2}\rceil}$ 的自由中心一臂满足 (5)，因为 $R\le C(\chi_n J(n))^{1/2}\le C n^{3/2}$。[自由长方体镜像比较与滑动红外](cylinder-resolvent.md)

若 $q(n)=n^{-p+o(1)}$，则 MMS 给 $\chi_n=n^{3-p+o(1)}$。这里 $1\le p\le3/2$，对每个固定 $\eta>0$，取 $R=\lfloor n^{1+\eta}\rfloor$ 即有 $\chi_R\ge2\chi_{2n}$。式 (6) 给 $u_n\ge n^{-(1+\eta)p/2+o(1)}$，令 $\eta\downarrow0$ 得上述加强。若原二点有固定振幅纯幂，固定充分大倍率 $R/n$ 已给同样结论 $u_n\ge c n^{-p/2}$（径向一致的纯幂直接给 $\chi_{bn}/\chi_n\to b^{3-p}$）。

没有对数指数极限时也能保留原来的下指数。始终有
$$
 \liminf_n\frac{-\log u_n}{\log n}\le p_*/2,\qquad
 \limsup_n\frac{-\log u_n}{\log n}\le 9/4-p_* .                     \tag{7}
$$
第二式直接在 (5) 中使用任意 $a<p_*$ 的 MMS 幂上盖。第一式取 $q(k_j)=k_j^{-p_*+o(1)}$，令 $n_j=\lfloor k_j/20\rfloor$，在 $D=\Lambda_{3n_j}$ 内取两块固定比例的站点对，使间距大于 $2n_j$ 而 $\ell^1$ 距离小于 $k_j$。MMS 给长对期望至少 $c n_j^6 q(k_j)$，同一 Hölder 界以 $V_D\le n_j^{6-p_*+o(1)}$ 给 $u_{n_j}\ge n_j^{-p_*/2+o(1)}$。结合 (4)，在端点分支两种边界的一臂指数遂由全部尺度共同选出。

## 从轴向上界到热长度

取 $9/7<a<p_*$，且 $a<3/2$。写 $t=\beta_c-\beta$、$X(t)=\sum_xG_\beta(x)$、$L(\beta)$ 为 Duminil-Copin–Panis 的 sharp length。由 MMS 和 GKS，$G_\beta(x)\le C_a(1+\|x\|_\infty)^{-a}$。他们的定理 1.3 给 $n\le L(\beta)$ 时（略去有界小 $n$）
$$
 G_\beta(ne_1)\ge
 \frac{c}{\chi_{4n}(\beta)+n\sum_{1\le k\le 2n} kG_\beta(ke_1)}
 \ge c_a n^{-(3-a)}.
$$
对 $\|x\|_1\le n$ 使用 MMS 下盖再对球求和，得 $X(t)\ge c_a L(\beta)^a$。已知的磁化率与临界磁化估计随之给
$$
 L(\beta_c-t)\le C_a t^{-(3-a)/a^2},\qquad
 X(t)\le C_a t^{-(3-a)/a},\qquad
 M(H)\le C_a H^\kappa,\quad \kappa=\frac{7a-9}{9a-9}.
                                                                    \tag{3}
$$
后两式分别来自亚临界热微分不等式与 Aizenman–Fernández 的等温线界。这里 $L$ 由一个有限集合的自由边界 Simon–Lieb 出流量低于 $1/2$ 定义，其指数尾界适用于同一 $\beta$。[Duminil-Copin–Panis，定义 1.1、式 (1.10) 及定理 1.3](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf#page=4) · [原模型导出 (3) 的热、磁输入](cluster-tail.md)

特别地，若 $p_*=3/2$，则 $X(t)=t^{-1+o(1)}$、$L(\beta_c-t)=t^{-2/3+o(1)}$。确实，Lebowitz 四点配对上界给 $dX/d\beta\le C X^2$，积分至发散点得 $X(t)\ge c/t$。在 $r\le A L\log(2L)$ 用临界幂上界，之外用 Duminil-Copin–Panis 式 (1.10) 的指数上界 $C e^{-cr/L}$，取 $A$ 足够大，得到 $X(t)\le C_a[L\log(2L)]^{3-a}+O(1)$。再令 $a\uparrow3/2$ 即得两个指数。相同指数 $2/3$ 也适用于各 $s>0$ 的矩长度 $(\sum_x |x|^sG_\beta(x)/X)^{1/s}$ 及轴向指数相关长度 $\xi$。前者上界将截断常数 $A$ 依 $s$ 增大，下界由半径 $L/10$ 的固定比例壳及上述近临界下盖得分子至少为 $c_aL^{a+s}$；后者用 $G_\beta(kne_1)\ge G_\beta(ne_1)^k$ 取 $n=\lfloor L\rfloor$，得 $\xi\ge c_a L/\log(2L)$，指数尾给 $\xi\le CL$。

## 原正边界磁化的上界

在 (3) 的范围内可以证明
$$
   w_n\le C_{a,s} n^{-s}\quad
   \left(0<s<\frac{a(7a-9)}{2(3-a)}\right).                       \tag{4}
$$
使用 van Engelenburg、Garban、Panis 与 Severo 的局部热场插值。他们用四维及以上的热长度、体磁化控制正边界磁化；这里将两个幂输入换成 (3)。实际使用的边界切割引理和 GHS 在三维也适用。以下列出产生指数的归纳。[一臂论文，引理 2.10 及式 (3.22)–(3.30)](https://arxiv.org/html/2510.23423v2#S3.SS2.SSS2)

选 $v<a^2/(3-a)$ 使 $s<v\kappa/(1-\kappa)$，记 $d=s/\kappa$、$H_n=B n^{-d}$，其中 $B\ge1$ 待固定。于是 $v>d-s$。在二幂半径 $n$ 上证明 $U_n=\langle\sigma_0\rangle^+_{\Lambda_n,\beta_c,H_n}\le K n^{-s}$，其中 $K=K_0 B^\kappa$。将 $\Lambda_{n/2}$ 的内部键降至 $\beta_n=\beta_c-n^{-v}$，外部保持原耦合，记此配置为 $J$。对大 $n$，(3) 给 $L(\beta_n)\le Cn^{1-\eta}$，某个 $\eta>0$。取 $S=\Lambda_{\lfloor n/3\rfloor}$，其原自由出流量
$$
 \varphi_{\beta_n}(S)
 =\beta_n\sum_{x\in S,\,y\notin S,\,x\sim y} G_{S,\beta_n}(0,x)
 \le Cn^2 e^{-c n^\eta}.
$$
因此引理 2.10 给 $\langle\sigma_0\rangle^+_{\Lambda_n,J,H_{n/2}}\le M(H_{n/2})+C n^2 e^{-c n^\eta}$，这里自由体积磁化由无限体积临界磁化控制。

从这组参数恢复至 $(\beta_c,H_n)$ 时，以单位速率同时升高内键并线性降低全场。GHS 给单键磁能协方差上界
$\langle\sigma_0;\sigma_x\sigma_y\rangle\le\langle\sigma_0;\sigma_x\rangle\langle\sigma_y\rangle+\langle\sigma_0;\sigma_y\rangle\langle\sigma_x\rangle$。归纳中每个受控键端点在插值上的磁化均至多 $U_{n/2}$，因其周围放得下半径 $n/2$ 的平移方块且当前场至多 $H_{n/2}$。按配位数求和，若
$$
 6U_{n/2}\le (H_{n/2}-H_n)n^v=(2^d-1)B n^{v-d},
$$
则该交变过程的中心磁化非增。取与 $B$ 无关的充分大 $K_0$，使 $M(H_{n/2})\le K n^{-s}/2$ 且指数边界余量最多为 $K n^{-s}/2$。再将 $B$ 取大，利用 $\kappa<1$、$v-d+s>0$，保证此前不等式对全部归纳步成立，并以 $U_n\le1$ 处理有界小半径。由此闭合；将场撤去并以正边界磁化的体积单调性补齐任意半径，得到 (4)。

## 在真实根簇上按体积条件抽点

在端点分支，取 $a\uparrow3/2$，(4) 给出 $w_n\le n^{-3/4+o(1)}$。此前以原零场磁化四矩得到全尺度体积尾 $F(m)=\Pr(N>m)=m^{-1/3+o(1)}$，同一分支也有 $\chi_n=\sum_{\|x\|_\infty\le n}G(x)\le n^{3/2+o(1)}$。若 $N>m$ 且 $T<n$，则根簇在盒内已占超过 $m$ 个站点，故
$$
   u_n\ge F(m)-\chi_n/m .
$$
取 $m=\lceil n^{9/4+\gamma}\rceil$，第二项至多 $n^{-3/4-\gamma+o(1)}$，第一项为 $n^{-3/4-\gamma/3+o(1)}$。令 $\gamma\downarrow0$ 即得 (1)。[体积尾的端点全尺度估计](cluster-tail.md)

给定 $N>m$ 后，整簇越过 $r_+=m^{4/9+\epsilon}$ 的概率至多为 $u_{\lfloor r_+\rfloor}/F(m)\le m^{-3\epsilon/4+o(1)}$。另一端用均匀抽点的精确定义：
$$
 \Pr(\|Z\|_\infty\le r_-,\ N>m)
 = E\!\left[\mathbf1_{N>m}\frac{|C(0)\cap\Lambda_{\lfloor r_-\rfloor}|}{N}\right]
 \le \chi_{\lfloor r_-\rfloor}/m,\qquad r_-=m^{4/9-\epsilon}.
$$
除以 $F(m)$ 得 $m^{-3\epsilon/2+o(1)}$（先取小 $\epsilon$，其余由包含关系得到）。这证明 (2)。它允许 $T/m^{4/9}$ 仍有慢变逃逸，也未消除内部距离分布的子列依赖。要由[根簇固定振幅公式](cluster-distance.md)恢复原二点前因子，仍需控制这一倍率层及体积尾本身。

## 体积尾正则时可积的负矩

设 $F(m)=m^{-\alpha}\ell(m)$，$1/5\le\alpha\le1/3$，$\ell$ 正慢变，$D=3/(1+\alpha)$、$p=6\alpha/(1+\alpha)$、$\gamma=3-p=2D-3$。取 $r(m)=(m/F(m))^{1/3}$，记广义逆为 $m_R$，$Y=(1+|Z|)/r(N)$（$|\cdot|$ 为欧氏长度）。加一处理两次抽中同站的事件。对任意 $0<d<2\alpha D/3$，存在统一常数使对全部充分大的 $m$、$0<\lambda\le1$，
$$
  \Pr(Y\le\lambda\mid N>m)\le C_d\lambda^{\gamma+d}.                 \tag{8}
$$
因此 $Y^{-\gamma}$ 在大体积条件下自动一致可积，也可将负矩阶数再增大一个充分小的正常数。

为证 (8)，只看体积层 $a<N\le2a$，设 $R=\lambda r(2a)$；$R<1$ 时贡献为零。对 $R\ge1$ 将根在 $\Lambda_{\lfloor R\rfloor}$ 上平移平均，所有半径 $R$ 的根邻域均在 $D'=\Lambda_{2\lceil R\rceil}$ 内。给定簇均匀抽点的分母至少为 $a$。一四矩插值如 (5)，[正则尾的局部磁方差界](cluster-distance.md)给该盒 $V\le C m_R^2$（立方内接于固定倍率的球）。因此
$$
 \Pr(a<N\le2a,\ Y\le\lambda)
 \le \frac{C}{aR^3}E\sum_{|C|>a}|C\cap D'|^2
 \le \frac{C}{aR^3}(R^3F(a))^{2/3}m_R^{4/3}.
$$
除以 $F(a)$ 后，右侧即 $C[r(a)/R](m_R/a)^{4/3}$。$r(2a)/r(a)\asymp1$，且对每个 $\delta>0$ 有 $m_R/a\le C_\delta\lambda^{D-\delta}$，这由广义逆的正则变化与 Potter 界得到（有界 $R\ge1$ 用常数吸收）。因 $4D/3-1=\gamma+2\alpha D/3$，再取 $a=2^j m$ 按层求和，$\sum_{j\ge0}F(2^j m)\le C F(m)$，即得 (8)。

## 用一个负矩标定固定振幅

现在取纯体积尾 $F(m)\sim c m^{-\alpha}$，并改用 $Y_*=(1+|Z|)/N^{1/D}$；(8) 对这个只相差渐近常数的距离仍成立。设
$$
 b_m=E[Y_*^{-\gamma}\mid N>m]\longrightarrow b\in(0,\infty).        \tag{9}
$$
则对固定 $B>1$，有与 $B$ 无关的常数 $C$ 使
$$
 \limsup_{R\to\infty}\left|
  \sum_{R<1+|x|\le BR}\frac{G(x)}{(1+|x|)^\gamma}
     -c\alpha D b\log B\right|\le C.                                \tag{10}
$$
若原二点的形状已选定为 $q\in{\rm RV}_{-p}$，则在仓内径向展开下得到
$$
            G(x)\sim A|x|^{-p},\qquad A=c\alpha D b/(4\pi).          \tag{11}
$$
即使归一化距离的分布随尺度改变，或其一部分概率逃往无穷，(9) 仍可作为振幅输入。

为证 (10)，根簇均匀抽点恒等式把左边环和写成 $E[N^\alpha Y_*^{-\gamma};\ R<1+|Z|\le BR]$。对每一截面 $t\ge1$，将 $1+|Z|>t$ 换为 $N^{1/D}>t$，绝对费用至多一常数。确实在 $N\asymp a$、$a<t^D$ 的向外跨越上，$Y_*^{-\gamma}\le C(a/t^D)^{\gamma/D}$；在 $a>t^D$ 的向内跨越上，(8) 及尾积分给
$$
 E[Y_*^{-\gamma};\ a<N\le2a,\ Y_*\le t/a^{1/D}]
      \le C F(a)(t/a^{1/D})^d .
$$
$a^\alpha F(a)$ 有界，以 $t^D$ 为起点向两侧按二幂求和，费用有界，包含有界小体积。两端截面可在同一有限环中作指标差，毋须两个发散的半无限和相减。另一方面，(9) 给加权体积尾 $E[Y_*^{-\gamma};N>m]\sim cb m^{-\alpha}$，分部求和得到
$$
 E[N^\alpha Y_*^{-\gamma};\ R^D<N\le(BR)^D]\longrightarrow c b\alpha D\log B .
$$
这就证明了 (10)。纯尾上界经局部四矩给 $q(R)\le CR^{-p}$。若 $q\in{\rm RV}_{-p}$，仓内径向展开的相对误差及紧倍率上的一致收敛给环和 $4\pi R^p q(\lfloor R\rfloor)\log B+o(1)$。先固定 $B$ 取上极限，再令 $B\to\infty$，得 (11)。[从轴向到全方向的原格展开](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)

也可以用更弱的簇形状稳定性，直接代替 (11) 所用的二点正则变化假设。令 $P_m=\mathcal L(Y_*\mid N>m)$，在紧化区间 $[0,\infty]$ 上用任一刻画弱收敛的距离。若每个固定 $s>0$ 都有 $\mathrm{dist}(P_{sm},P_m)\to0$，同时 (9) 成立，则 (11) 仍成立。确实，任给子列可取更细子列使 $P_m\Rightarrow P$，同一子列上 $P_{sm}\Rightarrow P$ 对每个固定 $s$ 成立。式 (8) 保证 $P(\{0\})=0$ 且 $\int y^{-\gamma}dP=b$，约定 $\infty^{-\gamma}=0$。[原球方差的体积截尾与球重叠公式 (3)–(5)](cluster-distance.md)在这条子列上原样适用：紧的体积层上联合测度趋于 $c\alpha s^{-1-\alpha}ds\,P(dy)$，球重叠测试取 $w(\infty)=0$，将 $1+|Z|$ 换回 $|Z|$ 的尺度误差为 $O(R^{-1})$。所得方差极限对每个子列都只依赖 $b$。故全尺度方差有同一固定振幅，再经[球窗反演 (1)](ball-inversion.md)得到 (11)。这允许不同聚点具有不同的距离分布；原三维模型上 (9)、体积尾与所用形状稳定性仍须建立。
