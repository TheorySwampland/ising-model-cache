# 两个倍率上的根簇跨阈值量与固定振幅

在三维临界最近邻零场 FK–Ising 原簇上记 $N=|C(0)|$，给定簇均匀取 $Z\in C(0)$。固定候选 $\alpha\in[1/5,1/3]$，设 $D=3/(1+\alpha)$、$p=6\alpha/(1+\alpha)$、$\gamma=3-p=D(1-\alpha)$，写
$$
 d=1+|Z|,\quad u=N^{1/D},\quad Y=d/u,\quad
 W=N^\alpha Y^{-\gamma}=N d^{-\gamma},\quad
 K(m)=E[Y^{-\gamma};N>m].
$$
只要求原根簇尾的一个上界 $P(N>m)\le C m^{-\alpha}$。引入在半径 $R$ 处两种阈值判定不一致时的带符号期望
$$
 J(R)=E\!\left[W\big({\bf1}_{d>R}-{\bf1}_{u>R}\big)\right].             \tag{1}
$$
两个判定分别读取同一真实簇中的一点距离和整簇体积。下面证明 $\sup_{R\ge1}E[W|{\bf1}_{d>R}-{\bf1}_{u>R}|]<\infty$。于是 $J$ 是两个有限的跨越贡献之差。若
$$
           J(2R)-J(R)\longrightarrow0,\qquad
           J(3R)-J(R)\longrightarrow0,                                 \tag{2}
$$
则有双向判据
$$
    m^\alpha K(m)\to h\in(0,\infty)
    \quad\Longleftrightarrow\quad
    G(x)\sim \frac{\alpha D h}{4\pi}|x|^{-p}
    \quad\text{对欧氏方向一致}.                                         \tag{3}
$$
还可交换已知量：若 $m^\alpha K(m)\to h>0$ 已成立，则 (2) 是 (3) 右侧的充要条件，且任一固定正振幅必取式中数值。这个检验允许 $m^\alpha P(N>m)$ 及给定大簇后的形状律分别振荡。若体积尾有常数 $c$，则 $h=c\lim E[Y^{-\gamma}\mid N>m]$。原模型的候选 $\alpha$、加权尾极限及两项差分均待估计。[全形状与单负矩判据](cluster-radius.md) · [球壳反演与旋转输入](ball-inversion.md)

## 只由体积尾上盖支付跨越费用

对 $a<N\le2a$、$0<\lambda\le1$，令 $s=\lambda(2a)^{1/D}$。若 $s<1$ 则 $Y\le\lambda$ 不可能。其余情形将根平移平均到半径 $\lfloor s\rfloor$ 的方盒，以半径 $2\lceil s\rceil$ 的盒 $Q$ 盖住对应根邻域，置 $n_C=|C\cap Q|$。局部磁化方差 $V_Q\le C s^{2D}$ 只需尾上界。独立簇着色、四矩配对与 Hölder 给
$$
 \begin{split}
 P(a<N\le2a,Y\le\lambda)
 &\le \frac{C}{a s^3}E\sum_{|C|>a}n_C^2\\
 &\le \frac{C}{a s^3}(C s^3 a^{-\alpha})^{2/3}(3V_Q^2)^{1/3}
 \le C a^{-\alpha}\lambda^{4D/3-1}.
 \end{split}
$$
其中 $4D/3-1=\gamma+\delta$、$\delta=2\alpha D/3>0$。积分小球概率给
$$
 E[Y^{-\gamma};a<N\le2a,\ Y\le v]\le C a^{-\alpha}v^\delta
 \qquad(0<v\le1).
$$
特别 $K(m)\le C m^{-\alpha}$，每个二倍体积层上的 $W$ 总期望有统一上盖。对从 $u\le R$ 到 $d>R$ 的跨越，以 $a\asymp 2^{-j}R^D$ 分层，$Y^{-\gamma}\le C 2^{-j\gamma/D}$。对从 $u>R$ 到 $d\le R$ 的跨越，以 $a=2^jR^D$ 分层，上式给每层费用 $\le C 2^{-j\delta/D}$。相加即证 (1) 的绝对有界性。两方向只取 $R^D/L\le N\le LR^D$ 时，丢失的费用统一为 $O(L^{-\min(\gamma,\delta)/D})$（$L\ge2$）。因此可先在有限的体积倍率窗估计 (2)，再扩大窗。[只用尾上界的局部方差估计 (3)](cluster-distance.md)

## 从两个倍率得到全部环

定义两个正的环质量
$$
 S(R,B)=\sum_{R<1+|x|\le BR}G(x)(1+|x|)^{-\gamma},\quad
 T(R,B)=E[W;\ R<u\le BR].
$$
均匀抽点的精确恒等式给 $S(R,B)-T(R,B)=J(R)-J(BR)$。若加权尾有式 (3) 的极限，分部积分立即给 $T(R,B)\to\alpha D h\log B$，对每个固定 $B>1$ 成立。配合 (2)，$S$ 在 $B=2,3$ 有同样极限。环的可加性以及以 $bR$ 代替 $R$（$b>0$ 固定），将结论延至所有 $B=2^j3^k>1$、$j,k\in\mathbb Z$；可用有向区间处理负幂。因 $\log2/\log3$ 无理，此集合稠密，正的环质量关于 $B$ 单调，遂给全部 $B>1$。

因此将离原点距离用 $1+|x|$ 记录时，$G(x)(1+|x|)^{-\gamma}$ 的尺度 $R$ 径向测度在 $(0,\infty)$ 上模糊收敛到 $\alpha D h\,ds/s$。乘回 $s^\gamma$，再用 $G(x)\le C(1+|x|)^{-p}$ 穿过原点（此界由局部方差及 MMS 给出），得到
$$
 R^{-\gamma}\sum_{|x|\le sR}G(x)\ \longrightarrow\
                   (\alpha D h/\gamma)s^\gamma\qquad(s>0).
$$
有限环上距离加一不影响极限，可用略微伸缩的端点夹逼。由 Qiu 预印本关于所有二点切向的旋转不变性及已发表的离点梯度界，[球壳到格点的证明](ball-inversion.md)给出 (3) 右侧。这个方向无需预设 $q(n)$ 正则变化。

反过来，若 $G(x)\sim A|x|^{-p}$，直接求格壳和有 $S(R,B)\to4\pi A\log B$。用 (2) 及同一正环延拓，此次对 $T$ 得到全部倍率极限。写 $m=R^D$，$s=N/m$，以 $W\,dP$ 推前的体积层测度遂在 $(0,\infty)$ 上模糊趋于 $(4\pi A/D)\,ds/s$。而 $m^\alpha K(m)$ 正是其在 $s>1$ 上乘 $s^{-\alpha}$ 的积分。每个二倍层的 $W$ 总量有统一上盖，$s>L$ 的积分费用为 $O(L^{-\alpha})$，故 $m^\alpha K(m)\to4\pi A/(\alpha D)$。

最后若加权尾极限与固定振幅二者已知，则 $J(BR)-J(R)\to(\alpha D h-4\pi A)\log B$。对任一固定 $B>1$，将差分连加 $k$ 次，再取 $R\to\infty$，有界的 $J$ 迫使此极限为零。故固定振幅确为 (3) 的数值，且 (2) 必要。

## 不检验倍率差分时的全尺度双侧幂界

保留体积尾上盖。此时有更粗的等价性，完全无须 (2) 或旋转不变性：
$$
 \liminf_{m\to\infty}m^\alpha K(m)>0
 \quad\Longleftrightarrow\quad
 c|x|^{-p}\le G(x)\le C|x|^{-p}\quad(|x|\text{ 充分大}).                \tag{4}
$$
上盖已由球方差和 MMS 得到。左侧成立时，$K(m)\le C m^{-\alpha}$ 仍一致成立。在 $R^D<N\le (BR)^D$ 上分部积分，以左侧下盖估计积分项，给 $T(R,B)\ge c\alpha D\log B-C$。由 (1) 的有界性，固定一个足够大的 $B$ 后，所有大 $R$ 都有 $S(R,B)\ge1$。环上每项的二点至多为 $q(\lfloor c_0 R\rfloor)$，总权重至多 $C_B R^{3-\gamma}$，由此得到轴向下盖。MMS 的另一方向 $G(x)\ge q(|x|_1)$ 给所有格点的下盖。反过来，若 (4) 的右侧成立，求壳和给 $S(R,B)\ge c\log B$（先固定 $B$ 再取大 $R$）。仍以充分大的固定 $B$ 得 $T(R,B)\ge1$，而 $m^\alpha K(m)\ge B^{-D\alpha}T(R,B)$、$m=R^D$。

(4) 左侧也可改成一次有界距离观测：存在固定 $L>1$、$\eta>0$、$c>0$，使全部充分大的 $m$ 满足
$$
 P(m<N\le Lm,\ \eta\le Y\le L)\ge c m^{-\alpha}.                       \tag{5}
$$
(5) 直接给加权下盖。要从加权下盖返回，$m^\alpha K(m)$ 中 $N>Lm$ 的贡献为 $O(L^{-\alpha})$，$Y>L$ 的贡献为 $O(L^{-\gamma})$，$Y<\eta$ 的贡献为 $O(\eta^\delta)$，最后一项由前述四矩层估计求和。去除三项后权重 $Y^{-\gamma}\le\eta^{-\gamma}$，即得 (5)。因此在候选 $\alpha<1/3$ 上，上尾控制加这一有限倍率的簇概率下界就足以选出 $p_*=p<3/2$。

若更有 $m^\alpha K(m)\to h>0$，从固定微观半径至 $R$ 对体积测度分部积分，再用 $J$ 的有界性，可得距离加权和的对数平均
$$
 \frac1{\log R}\sum_{1+|x|\le R}G(x)(1+|x|)^{-\gamma}
     \longrightarrow \alpha D h .
$$
这里两点的全尺度双侧幂与平均系数已经确定，(2) 进一步检验逐点固定振幅。核心待估量是同一真实大簇在自身尺度内的体积份额及两个倍率间的跨越差。

## 原模型与一列有限自由 FK 读数的误差

上面的三个标量都有有限图、可直接求和的近似。取体积参数 $m=R^D$。算 $J(R)$ 时仅保留 $m/L\le N\le Lm$，算 $m^\alpha K(m)$ 时仅保留 $m<N\le Lm$，$L\ge2$。前者的误差如上，后者由每个二倍层的 $W$ 上界得到 $O(L^{-\alpha})$。均匀抽点可对已发现簇的全部站点精确平均。截断后的两种读数在每个构形上绝对值均不超过 $Lm$，因为 $W\le N$，且在 $N>m$ 时 $m^\alpha Y^{-\gamma}\le W$。只需查看 $\Lambda_s$ 的边，$s=\lceil Lm\rceil+2$。从根开始探索，超过 $Lm$ 即返回零，否则在该盒内查完完整簇。

在外盒 $\Lambda_S$，$S\ge4s$，用有限自由边界替换原全空间边际。由 FK 空间 Markov 性与边界条件单调性，可在上方的全接线构形中由外边界探索开分量，同时耦合下方的自由及任意诱导边界条件。上方闭的外缘边在各构形中均闭，其内剩余的自由边际可共用。若上方边界分量不达 $\partial\Lambda_{s+1}$，内部读数完全一致。对这层的 $O(s^2)$ 个点分别以中心、半径 $\lfloor S/2\rfloor$ 的平移全接线盒作上盖，坏事概率至多 $C s^2 w_{\lfloor S/2\rfloor}$，其中 $w_l$ 是有限全接线盒的中心一臂。两种期望的边界替换费各为 $O(s^3 w_{\lfloor S/2\rfloor})$。[自由与全接线一臂的边界约定](cluster-radius.md)

还可将有限自由盒的逆温实际降至 $\beta_c-v$。在含 $O(S^3)$ 条边的 FK 权中，开边数与闭边数对对数密度的导数在 $\beta_c$ 邻域内至多为 $C S^3$；直接微分有限和，以读数同这个导数的协方差表示期望的导数。故温度替换费为 $O(s S^3 v)$。取 $\rho=\min(\alpha,\gamma/D,\delta/D)>0$，$L=[2+\log(2+m)]^{2/\rho}$。依次加倍外盒，取首次满足 $S\ge4s$ 且 $w_{\lfloor S/2\rfloor}\le s^{-3}[1+\log(2+m)]^{-2}$ 的 $S$。临界无自发磁化保证有限停机。再取 $v=[s S^3(1+\log(2+m))^2]^{-1}$，三个误差之和为 $O((1+\log(2+m))^{-2})$，在二倍尺度上可求和。计算 $J(2R)$、$J(3R)$ 时使用各自的体积参数。这条轨迹保持原最近邻耦合与 FK 簇权 $2$，以精确 $\beta_c$ 指定温度；外盒增长率及实际读数的收敛速度仍未知。
