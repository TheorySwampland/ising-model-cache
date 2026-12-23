# 反向标记位置的副本重叠与四阶混合

在[格块反向标记展开](ym-matching-tile.md)中，设 $M$ 记录一切微观位置而隐藏每条标记的方向。真实格块惩罚态在给定 $M$ 后仍自旋翻转对称。下证位置混合对完整四阶累积量的贡献是 $o(d_r)$。四阶响应因而可在给定所有位置、仍对真实方向作积分的自旋态中计算，然后按位置作普通平均。

## 原态、参考位置与结论

用零场临界无限体积原态 $\mu$，$m=L^3$ 个边长 $r$ 的胞，$n=r^3$，$v_r=\operatorname{Var}S_i\asymp n\chi_r$，$X_i=S_i/\sqrt{v_r}$，$h=\chi_r/n$，$\mu_0=Z^{-1}e^{-\sum X_i^2/(2\tau)}\mu$。$\tau>0$ 是任意固定常数。先固定 $L$ 令 $r\to\infty$。本文所有依赖 $L$ 的界可在同一条充分慢增长的 $L(r)\to\infty$ 上以 $r^{o(1)}$ 支付，也可同时满足事先给出的任何趋无穷上盖。取 $Y=\sum e_i X_i$，$\|e\|_1\le(\log(2+r))^{a}$，$a$ 固定。候选边的两个不同端点在同胞，每一候选只取一次。

写 $p=1-e^{-2/(\tau v_r)}$。给定 $\sigma\sim\mu_0$，独立以 $p\,\mathbf1_{\sigma_x\ne\sigma_y}$ 的概率标记候选边 $\{x,y\}$。所得位置律记为 $P$。取对所有候选边独立以概率 $p/2$ 标记的参考律 $Q$，令
$$
 H(M)=\frac{dP}{dQ}(M),\qquad
 A(\sigma)=Y^2-\mathbb E_{\mu_0}Y^2,\qquad
 N(M)=H(M)\mathbb E[A\mid M].
$$
有
$$
 \mathbb E_Q N^2\le r^{-1+o(1)},\qquad
 \mathbb E_Q(H-1)^4\le r^{-2/3+o(1)},\qquad
 \operatorname{Var}_P\!\big(\mathbb E[Y^2\mid M]\big)
                              \le r^{-5/6+o(1)}=o(d_r).             \tag{1}
$$
于是
$$
 \kappa_{4,\mu_0}(Y)=\mathbb E_P\kappa_4(Y\mid M)
                       +3\operatorname{Var}_P(\mathbb E[Y^2\mid M]).
                                                                        \tag{2}
$$
这保留了任意多个标记及其空间相关性。下面也说明如何在全部端点已作微观分离的实际正权模型中使用同一结论。

## 两根原磁腿的平滑观测比较

对 $k=2,4$ 个微观槽 $U=(u_1,\ldots,u_k)$ 记 $\sigma_U=\prod\sigma_{u_j}$。允许重复。$F$ 是 $\mathbb R^m$ 上有界的光滑函数，至 $k$ 阶偏导一致有界。$W=\sum_i X_i$ 的每个微观系数均非负。存在只依赖这些导数的常数 $C_F$ 使
$$
 |\operatorname{Cov}_\mu(F(X),\sigma_U)|
   \le C_F\sum_{j=2,4,\ldots,k}\operatorname{Cov}_\mu(W^j,\sigma_U).
                                                                        \tag{3}
$$
取两独立副本 $\sigma,\sigma'$，令 $t=(\sigma+\sigma')/2$，$s=(\sigma-\sigma')/2$。给定重合站集后，$t,s$ 在互补子图上是独立的零场双倍耦合铁磁态。先在有限自由图证明，再固定磁槽及窗口取极限。在每张子图上各作 FK 着色。协方差等于 $\mathbb E[F(X(\sigma))(\sigma_U-\sigma'_U)]$。展开后，所有保留项的系数为正，$s$ 槽及 $t$ 槽的个数都为奇数。给定两张 FK 图，在这些槽中各出现奇数次的 FK 簇共有 $j$ 个，$2\le j\le k$ 且 $j$ 偶。各簇符号独立等可能。将 $F$ 对这 $j$ 个符号逐次取中心差分，绝对值至多是 $j$ 阶偏导上界乘以这 $j$ 个簇各自在 $W$ 中的系数之积。对 $W^j$ 做同一件事再积分其余符号，恰给 $j!$ 倍该积。对其它偶次正多项式，其相同符号系数的期望也非负，由展开式立即可见。因此各项相加即得 (3)。若同一站重复，可先抵消重复对，或直接保留槽位。

对正多项式右侧，两个偶源组间的协方差至多为两组之间至少有两条配对磁腿的 Wick 图之和，容许只依赖阶数的倍数。事实上，对两组微观槽 $U,V$，在 $U\triangle V,\varnothing$ 电流的切换公式中，协方差保留的是 $V$ 在某一分量具有奇数槽的事件。该分量亦有奇数个 $U$ 槽。任选组间一对连通槽 $u,v$，切换这两个端点，得上盖 $G(u,v)\langle\sigma_{U\setminus u}\sigma_{V\setminus v}\rangle$，再按候选槽对取和。余下两组均为奇数，在 Wick 上盖中还须出现至少一条组间腿。重合槽可用 $G(u,u)=1$ 及零长连通处理。[电流切换与偶自旋矩上盖](https://arxiv.org/html/1912.07973v4#S3)

取 $F(x)=(Y(x)^2-\mathbb E_{\mu_0}Y^2)e^{-\sum x_i^2/(2\tau)}$；此时 $\mathbb E_\mu F=0$。$Z\ge e^{-m/(2\tau)}$，$\operatorname{Var}_\mu W\le m^2$，任一微站 $u$ 有 $\langle W\sigma_u\rangle_\mu\le C_L\sqrt h$。所以 (3) 及两根腿计数给
$$
 \begin{aligned}
 |\mathbb E_{\mu_0} A\sigma_x\sigma_y|&\le C_L(1+\|e\|_1)^2h,\\
 |\mathbb E_{\mu_0} A\sigma_{u_1}\cdots\sigma_{u_4}|
    &\le C_L(1+\|e\|_1)^2
            \left(h\sum_{j<k}G(u_j,u_k)+h^2\right).
 \end{aligned}                                                         \tag{4}
$$
这些常数依赖 $\tau$。二阶与四阶函数的偏导界均只支付源的二次幂。

## 副本重叠的指数尾

对 $s\ge2$ 个独立原态副本，$T_i^{[s]}=\sum_{x\in C_i}\prod_{a=1}^s\sigma_x^a$。任意固定整数 $s\ge2,j\ge0$、$K>0$ 以及固定 $L$ 上，有
$$
 \mathbb E_{\mu^{\otimes s}}\!\left[|T_i^{[s]}|^{2j}
                         e^{Kp|T_i^{[s]}|^2}\right]
                       \le C_{s,j,K,L}(nr)^j .                       \tag{5}
$$
对有限个胞及副本子集可在指数中同时求和，用 Hölder 或用最大值分拆。$\mu_0^{\otimes s}$ 可按有界密度 $e^{sm/(2\tau)}$ 转移同一估计。

对任一 $2j$ 个微站，其自旋矩介于零和一之间，故 $s$ 次幂由平方上盖。用 Wick 上盖两次得 $T=T_i^{[s]}$ 的偶矩不大于 $\sum_{x\in C_i}g_xg'_x$ 的相同矩，其中 $g,g'$ 是协方差 $G_C$ 的独立中心高斯向量。$T$ 对称。由高斯矩母函数 $\det(I-t^2G_C^2)^{-1/2}$，标量 Chernoff 给
$$
 \mathbb P(|T|>z)\le 2\exp[-c\min(z^2/B,z/D)],\qquad
 B=\operatorname{tr}G_C^2\le Cnr,\quad D=\|G_C\|\le C\chi_r .
$$
这里用三维红外 $G(x)\le C/(1+|x|)$ 及胞磁质量。还需大偏差端。对任何固定 $\theta>0$ 有 $\mathbb P(|T|>\theta n)\le C_\theta e^{-c_\theta n}$。取固定小盒的网格分隔面，给定所有副本在面上的自旋，各小盒内部独立。距分隔面至少 $b_0$ 的站，在任意已知边界下均值绝对值由 $b_0$ 盒的正边界中心磁化上盖。由临界磁化连续性先令 $b_0$ 足够大，再令小盒边长为足够大的固定倍数，使靠面站总数（含 $C_i$ 边缘）小于 $\theta n/4$。重叠的条件总均值绝对值遂小于 $\theta n/2$。剩余小盒是独立有界和，条件 Hoeffding 给体积指数。这一步允许 $c_\theta$ 随 $\theta$ 变小。[临界磁化连续性](https://arxiv.org/abs/1311.1937)

选小的固定 $\theta$ 使 $Kp\theta nD<c/4$，并用 $KpB\lesssim_K r/\chi_r=o(1)$。在 $z\le\theta n$，指数 $Kpz^2$ 可由上述 Chernoff 指数的一半吸收。积分得 $C_j(B^j+D^{2j})\le C_j'(nr)^j$。在 $z>\theta n$，最大代价 $e^{Kpn^2}=e^{O_K(n/\chi_r)}$ 由体积指数支付，得到 (5)。

## 双副本给出带源似然的二次矩

令 $L_\sigma=dP(M\mid\sigma)/dQ$。逐候选边相乘便有
$$
 \mathbb E_Q[L_\sigma L_{\sigma'}]
   = (1-c^2)^{m\binom n2/2}
       \exp\left[\gamma\sum_i((T_i^{[2]})^2-n)\right],
      \qquad c=\frac p{2-p},\quad \gamma=\tfrac12\operatorname{arctanh}c .
                                                                        \tag{6}
$$
在右侧对 $\mu_0^{\otimes2}$ 积分并插入 $A(\sigma)A(\sigma')$ 即为 $\mathbb E_Q N^2$。省去共同的确定因子（其值不超过一），展开正指数至二阶。常数项为零。一次项等于 $\gamma\sum_{i,x,y\in C_i}(\mathbb E_{\mu_0}A\sigma_x\sigma_y)^2$，由 (4) 上盖 $C_L(1+\|e\|_1)^4h$。二次项有四个微观槽的同样平方和。未配对槽各有 $O_L(n)$ 种选择，配对的平方和至多 $\sum_{u,v\text{ 在窗口}}G(u,v)^2\le C_Lnr$。由 (4) 得二次项上盖
$$
 C_L(1+\|e\|_1)^4 p^2(h^2 n^3r+h^4 n^4)
                 \le C_L'(1+\|e\|_1)^4(r/n+h^2).
$$
余项令 $S=\sum_i(T_i^{[2]})^2$，用 $|e^x-1-x-x^2/2|\le C|x|^3e^{|x|}$、Cauchy–Schwarz 和 (5)，得到 $C_L(1+\|e\|_1)^4(pnr)^3$。源的固定矩由零场 Wick 上盖与有界密度转移。因此
$$
 \mathbb E_Q N^2\le C_L(1+\|e\|_1)^4
              \left[h+r/n+h^2+(r/\chi_r)^3\right].
$$
用 $r^{4/3}\lesssim\chi_r\lesssim r^2$ 得 (1) 第一式。[三维易感率下界](../../critical-3d-ising-lorentzian/work/gaussian-scale-orbit.md)

## 四副本控制位置归一化的小值

对每条参考边，用变量 $w=-1$ 于占据、$w=c$ 于未占，故 $\mathbb E_Q w=0$，$\alpha_j=\mathbb E_Q w^j=O_j(p)$（$j\ge2$）。其似然因子为 $1+w\sigma_x\sigma_y$。对 $S\subset\{1,2,3,4\}$，条件于所需的全部自旋，设 $D_S=\log\mathbb E_Q\prod_{a\in S}L_{\sigma^a}$。逐边的 $\log(1+x)=x+O(x^2)$ 给一致余项
$$
 D_S=\tfrac12\sum_{\substack{B\subset S\\|B|\ge2}}\alpha_{|B|}
                \sum_i[(T_i^B)^2-n]+O(mn^2p^2).
$$
这里 $T_i^B$ 用 $B$ 中的副本相乘。由 (5) 在 $\mu_0^{\otimes4}$ 下，一次展开 $e^{D_S}$ 的余项期望至多 $C_L((r/\chi_r)^2+\chi_r^{-2})$。将各 $S$ 按 $(-1)^{4-|S|}$ 相加得到 $\mathbb E_Q(H-1)^4$。一次项中只有 $B=\{1,2,3,4\}$ 保留。它的期望绝对值至多 $C_L/\chi_r$，因为四副本下 $\mathbb E_{\mu^{\otimes4}}(T_i^B)^2=\sum_{x,y\in C_i}G(x,y)^4\le Cn$，向 $\mu_0$ 转移只付固定 $L$ 常数。得到 (1) 第二式。

取 $t=r^{-1/6}$。真位置律有 $P(H<t)\le t(1-t)^{-4}\mathbb E_Q(H-1)^4\le r^{-5/6+o(1)}$。在 $H\ge t$，
$$
 \mathbb E_P\left[(\mathbb E[A\mid M])^2\mathbf1_{H\ge t}\right]
              \le t^{-1}\mathbb E_Q N^2 .
$$
在其补集用任意固定 $k>1$ 的 Hölder 与条件 Jensen，代价至多 $\|A\|_{L^{2k}(\mu_0)}^2P(H<t)^{1-1/k}$。令 $k$ 逐次趋大，必要时同时放慢 $L(r)$，即得 (1) 最后一式。即使固定 $k=20$，幂 $19/24>3/4$ 已足以得到 $o(d_r)$。[原场四点下界](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md)

## 在实际分离位置中保留同一界

令 $E$ 为[分离定理 (7)](ym-matching-tile.md)的确定位置事件，要求全体端点两两周期距离大于 $q=(\log(2+mn))^2$，$u=(2\lfloor q\rfloor+1)^3$。其概率本身可以很小。记 $Q_E=Q(\cdot\mid E)$，$P_E=P(\cdot\mid E)$，后者对应的自旋态即 $\mu_{\mathrm{sep}}$。对 $P_E,Q_E,\mu_{\mathrm{sep}}$，(1)–(2) 同样成立。

为支付条件化，给定 $s=1,\ldots,4$ 个微观副本，先将 $Q$ 按 $\prod_a L_{\sigma^a}$ 重权并归一化，称为 $R_s$。各候选边仍独立。设一个微站的型为 $v_x=(\sigma_x^1,\ldots,\sigma_x^s)$。只允许 $v_y=-v_x$ 的边，其占据率为
$$
 p_s=\frac{2^s p/2}{2^s p/2+(1-p/2)(1-c)^s}
           =2^{s-1}p(1+O_s(p)).
$$
记 $T_i^B=\sum_{x\in C_i}\prod_{a\in B}\sigma_x^a$，单副本时即胞磁化。在 $x\in C_i$ 的可用度数精确等于该胞内型 $-v_x$ 的频数，
$$
 d_s(x)=2^{-s}\left[n+
       \sum_{\varnothing\ne B\subset[s]}(-1)^{|B|}
                              \Big(\prod_{a\in B}\sigma_x^a\Big)T_i^B\right].
$$
重复分离定理的逐候选顶点展开，二冲突主项为 $-p_s^2\sum_{x\sim y}d_s(x)d_s(y)/2$。与 $Q$ 的相同项相比，它的常数部分只差 $O_{L,s}(u/\chi_r^2+u/\chi_r^3)$，因为 $Q$ 中的度为 $n-1$、占据率为 $p/2$。线性项在周期微站的固定邻数 $u$ 下逐胞求和，产生的每个磁项都是 $(T_i^B)^2$；两个非恒定因子相乘则用 $2|ab|\le a^2+b^2$。令 $\Delta_s=\log(R_s(E)/Q(E))$，一致有
$$
 \left|\Delta_s\right|
 \le C_{L,s}\left\{\frac{nu^2}{\chi_r^3}
             +\frac{u}{\chi_r}+\frac{u^2}{\chi_r^2}
             +\frac{u}{n\chi_r^2}
                        \sum_{i,\varnothing\ne B\subset[s]}(T_i^B)^2\right\}.
                                                                        \tag{7}
$$
候选短边的成本、重复近遇的成本及三个以上冲突的余项均由同一最大度 $Cnu$ 支付。该计数对所有型的具体位置统一。

将 $\mathbb E_Q\prod L_{\sigma^a}$ 改在 $Q_E$ 下取，只需乘 $e^{\Delta_s}$。对 $|B|\ge2$ 用 (5)，对单副本项用 $(u/(n\chi_r^2))S_i^2\le C(u/\chi_r)X_i^2$ 和原态单胞次高斯性。于是所有上文使用的 $s$ 副本矩在积分后均只有 $r^{-1+o(1)}$ 绝对误差，容许插入 $A(\sigma^1)A(\sigma^2)$。具体而言，$|e^{\Delta_s}-1|\le|\Delta_s|e^{|\Delta_s|}$；其余似然指数由 $C_{s,L}p\sum_{i,|B|\ge2}(T_i^B)^2+O_{s,L}(1/\chi_r)$ 上盖。用 Hölder 与上述指数矩，依次支付 (7) 的确定项、单副本项和其余重叠项，分别至多 $r^{-1+o(1)}, r^{-4/3+o(1)}, (ur/\chi_r^2)r^{o(1)}$。对单副本指数，固定 $L$ 后 $u/\chi_r\to0$，足够吸收 Hölder 的任意固定倍数。

特别地，$a_E=P(E)/Q(E)=\mathbb E_{Q_E}H=1+O(r^{-1+o(1)})$。给定容许 $M$ 的自旋条件律保持原样，且 $dP_E/dQ_E=H/a_E$。第二、四矩的上述转移和相同的坏集阈值给
$$
        \operatorname{Var}_{P_E}(\mathbb E[Y^2\mid M])
                                   \le r^{-5/6+o(1)} .                \tag{8}
$$
其中 $A$ 仍可先用 $\mu_0$ 中的均值中心化，方差由对任何常数中心的二次矩上盖。若将带源似然也改按 $\mu_{\mathrm{sep}}$ 中的均值中心化，两个均值依[实际自旋测度的 $L^2$ 比较 (8)](ym-matching-tile.md)仅差 $r^{-1+o(1)}$，同样满足 (1)。这样在真实分离模型中，所有微观位置的四阶混合费用已经支付。给定位置后的方向仍按原反向标记的条件权积分；对这些方向所处的真实自旋态需要四阶下界。

## 普通方向的分歧域四阶比较

在真实分离位置上给定每个方向后，得到原铁磁图及混合硬钉。以下对任意有限铁磁图和实场 $h$ 成立，硬钉可取极限。取非负源 $Y=\sum f_x\sigma_x$，令 $v_h=\operatorname{Var}_hY$，$d_h=-\kappa_{4,h}(Y)$。两个条件独立副本的分歧站集记为 $D_h$。在给定分歧集后，差场 $s=(\sigma-\sigma')/2$ 在 $D_h$ 上为零场双倍耦合铁磁体，域外为零；原外场及全部硬钉都只出现在两副本重合的一侧。用 $V_D=\operatorname{Var}_{2J,D}(\sum_{x\in D}f_xs_x)$，$d_D=-\kappa_{4,2J,D}(\sum_{x\in D}f_xs_x)$，有
$$
       v_h=2\mathbb E_{D_h} V_D,\qquad
       d_h=8\mathbb E_{D_h}d_D-24\operatorname{Var}_{D_h}V_D.          \tag{9}
$$
这是 $Y(\sigma)-Y(\sigma')=2Y(s)$ 的二、四阶累积量公式；右边给域后场的均值为零。

若 $g\ge|h|$ 逐站成立，$D_h$ 在站集包含序下随机支配 $D_g$。确实，分歧集 $D$ 的权重正比于 $Z_{2J,0}(D)Z_{2J,2h}(D^c)$，$Z(A)$ 在诱导站集 $A$ 上求和。对 $x\notin A$，向 $A$ 中加入 $x$ 的配分函数比在 $h$ 下至多为在 $g$ 下的相应比。将 $x$ 的星形键按 $\tanh(2J)$ 展开后，系数只含正的 $\cosh$、对应场的 $\tanh(2h_x)$ 及旧站集自旋矩。各旧矩的绝对值由 $g$ 下的相同矩上盖：在 $g,h$ 两独立场间取重合/分歧分区，其两域具有非负场 $g+h,g-h$；展开两副本的 $\sigma_A\pm\sigma'_A$ 后即可用逐域 GKS。星形展开由此逐项比较。对 $g\ge0$，其配分函数的加站比又随 $A$ 增大而增加，由同一正系数展开与 GKS 的耦合单调性可见。因此 $D_g$ 的权重对站集满足 FKG 格条件，而 $D_h$ 对 $D_g$ 的密度随 $D$ 增大。FKG 给所述随机支配。

对非负源，$V_D$ 与 $d_D$ 均是 $D$ 的递增函数。前者由 GKS，后者由零场偶 Ursell 函数的耦合单调性。可先加入独立新站，再把相连键由零增加；新增磁槽的 $-U_4$ 亦非负。因此随机支配给出 $\mathbb E_{D_h}d_D\ge\mathbb E_{D_g}d_D$。[Camia–Jiang–Newman 定理 1](https://arxiv.org/abs/2207.12247) · [同一作者的 2026 勘误](https://arxiv.org/abs/2611.09151)

特别地有真实混合边界四阶下盖
$$
 d_h\ge d_g-24\big(\operatorname{Var}_{D_h}V_D
                            -\operatorname{Var}_{D_g}V_D\big)
      \ge d_g-C_k K^{4-2\alpha}(v_h-v_g)^\alpha,\qquad
 \alpha=\frac{k-2}{k-1},\quad k>2.                                  \tag{10}
$$
这里 $K^2=f^\top G_0 f$，$G_0$ 为同一原图无场二点。DSS 的任意实场比较使 $Y$ 减去其真实均值后次高斯，方差代理 $K^2$；因此由两副本差及条件 Jensen，$\mathbb E V_D^k\le C_k K^{2k}$，对 $h,g$ 均成立。按上述包含关系耦合 $A=V_{D_h}\ge B=V_{D_g}$，则方差差至多 $\mathbb E[(A+B)(A-B)]$。用 $A-B\le A+B$ 再用 Hölder，得 $(\mathbb E[A-B])^\alpha(\mathbb E[(A+B)^k])^{1-\alpha}$，并由 (9) 代入二点差。对固定位置及任意真方向，(10) 中可取 $g$ 为同一位置全正钉。把它用于确定非高斯子列仍需同一尺度上实际的域方差超额、全正钉基准四点和混合普通方向的均值响应。[DSS 任意实场下的二点比较](https://arxiv.org/abs/2107.09243)

还有一项能在副本似然中辨认出普通方向为什么与位置不同。把参考律扩成 $Q$ 下每个占据边另抽独立公平方向。取两份源自旋，每边的似然二次核精确为
$$
 1+c\sigma_x\sigma_y\sigma'_x\sigma'_y
                 +\tfrac p2(\sigma_x-\sigma_y)(\sigma'_x-\sigma'_y).
$$
在对数中逐边取一次项，整个误差一致至多 $Cmn^2p^2$。新增部分为 $(pn/2)\sum_i[\sum_{x\in C_i}\sigma_x\sigma'_x-S_iS'_i/n]$。结合两个副本原有的格块惩罚，得到逐站铁磁复制间耦合 $(pn/2)\sum_x\sigma_x\sigma'_x$ 和 $-\sum_i(S_i+S'_i)^2/(2\tau v_r)$，另有 $O_\tau(m/\chi_r^2)$ 一致误差。差场避开粗平方惩罚，但额外的逐站耦合影响双副本分区。位置似然 (6) 中只有重叠平方，方向证据还可读取胞内的中性线性重叠。[全窗口原零场中性偶极的谱上盖](ym-matching-tile.md)
