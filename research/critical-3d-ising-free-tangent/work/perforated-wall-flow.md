# 逐站恢复环带时的双壁接触

在[环带界面](annular-interface.md)的有限图 $H$ 上释放两壁自旋 $a,b$，保持各壁内部的收缩。在任一当前子图 $D$ 写 $r_D=\langle\sigma_a\sigma_b\rangle_D$，$F(D)=2\operatorname{artanh}r_D=\log(Z_{++}/Z_{+-})$，这里二点始终取零外场。取中间层或具有宏观厚度的中间环带 $T$。删除整个 $T$ 会断开 $a,b$。对 $T$ 的任意次序 $x_i$ 置 $D_i=H\setminus\{x_1,\dots,x_{i-1}\}$。已有好尺度上的物理 Binder 缺口 $d_R\ge c/(1+F(H))$，其探针与尺度见[原方差与环带好指标](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md)。

本页把 $F(H)$ 从两侧比较到逐站恢复产生的真实局域接触数。对任意固定的正稀释密度，宏观厚层的全部累积贡献都随 $R$ 趋零。未支付的部分位于稀释密度趋零的窗口。

## 剔除另一壁已解释的磁腿

取当前图 $D$ 和一枚待删的普通站 $x$。写 $r=r_D$、$A=G_D(a,x)$、$B=G_D(b,x)$，并置
$$
 u=(A-rB)/(1-r^2),\qquad v=(B-rA)/(1-r^2).
$$
在固定壁符号为 $s,t\in\{\pm1\}$ 时，$\mathbb E[\sigma_x\mid s,t]=su+tv$。这是零场三自旋的精确边际。GKS 或壁符号单调性给 $u,v\ge0$。因 $x$ 的度至多六，$u+v\le\tanh(6\beta_c)$。给定 $\sigma_x=+$ 后，以两壁四种固定符号配分函数的交比定义 $F_{x+}=\tfrac12\log[Z^x_{++}Z^x_{--}/(Z^x_{+-}Z^x_{-+})]$，可容许两壁有效偏场不为零。三自旋边际给
$$
 F(D)-F_{x+}=\tfrac12\log\frac{1-(u-v)^2}{1-(u+v)^2} .
$$
在 $G=D\setminus x$ 中，固定 $x$ 产生邻接场。对剩余变量积分后两壁仍服从精确的二自旋 Ising 律。在 $b$ 施加一个确定的补偿场，使 $b$ 自身的有效单体场为零，便能在 $a=\pm$ 两种实验间达到概率差 $\tanh(F_{x+}/2)$。Ding–Song–Sun 对任意共同背景场的硬钉影响比较给 $\tanh(F_{x+}/2)\le G_G(a,b)$。GKS 另给 $r_G\le r_D$。由此在零场的确定删点图上逐步有
$$
 0\le F(D)-F(G)\le 2\cosh^2(6\beta_c)u v .                       \tag{1}
$$
也可只给出 $b$ 的壁符号，对改变 $a$ 的实验使用同一任意场比较，得 $u\le G_{D\setminus b}(a,x)$，而 $v\le G_{D\setminus a}(b,x)$。式 (1) 中 $B=rA$ 时这站贡献为零，例如只经 $a$ 向 $b$ 传递的支枝。两壁刚性造成的共同响应已经在分子相减。[Ding–Song–Sun，定理 1.1](https://arxiv.org/html/2107.09243v3#S1)

## 精确费用是原格两个互斥分量的邻接

现在在 $G=D\setminus x$ 抽两份**独立** Ising 自旋，第一份固定 $a,b$ 为 $++$，第二份固定为 $+-$。写重叠 $\eta_z=\sigma_z^1\sigma_z^2$，故 $\eta_a=+,\eta_b=-$。在 $\eta=+$ 与 $\eta=-$ 的两个诱导图中，条件于重叠，分别抽耦合为 $2\beta_c$ 的自由 FK-Ising 边；令 $C_a,C_b$ 为相应壁分量。无歧义的生成方式也可以在已抽两副本后，只在重叠相等且第一份自旋也相等的键上独立以 $1-e^{-4\beta_c}$ 开边。每个域里只有一枚壁标志，其固定自旋符号只指定该簇着色，未改变自由 FK 的几何边际。

令 $N$ 为 $x$ 在 $G$ 中保留的原邻居，定义
$$
 L(G,x)=\mathbb E[|C_a\cap N|\,|C_b\cap N|],\qquad
 P(G,x)=\mathbb P(C_a\cap N\ne\varnothing,\ C_b\cap N\ne\varnothing).
$$
每个内部顶点度至多六，两色分量不交，故 $P\le L\le9P$。取同一环带中间的普通站，所有邻居互异且不含两壁。存在仅依赖 $\beta_c$ 的正常数，使
$$
 c_\beta P(G,x)\ \le\ F(D)-F(G)\ \le C_\beta P(G,x).            \tag{2}
$$

证明时以 $G$ 的两份零场自由壁副本开始，条件于 $\eta_a\ne\eta_b$。该条件的概率是 $(1-r_G^2)/2$。对调副本和各自的整体翻号，可将壁取成上述 $++,+-$；所有下列连接事件对这两个操作不变。对固定重叠，第一份自旋作用量只在重叠相同的边上保留并翻倍，给出条件 FK 表示。对 $U\subset N$ 为偶数集，令 $\sigma_U=\prod_{y\in U}\sigma_y$。使用两个副本差的乘积，有
$$
 Q_U=\frac{\operatorname{Cov}_G(\sigma_a\sigma_b,\sigma_U)}{1-r_G^2}
 =\mathbb E\big[\mathbf1_{\eta_U=-1}\,
        \mathbb E(\sigma_a^1\sigma_b^1\sigma_U^1\mid\eta)
            \mid\eta_a\ne\eta_b\big] .                              \tag{3}
$$
内层使用固定重叠后的自由符号律。若 $\eta_U=-1$，两个域各有奇数个 $U$ 中的点；两域分别连同其壁的自旋乘积均为偶数阶，故固定每域壁的颜色也给相同期望。FK 条件着色表明 (3) 是两域各簇标点数为偶的概率，要求两个壁簇都碰到 $U$。特别地，$Q_U\le P(G,x)$。当 $U=\{y,z\}$ 时，(3) 恰是 $y\in C_a,z\in C_b$ 与反向配对两事件的概率和。于是 $\sum_{\{y,z\}\subset N}Q_{\{y,z\}}=L(G,x)$。[双副本与分歧簇的经典表示](https://arxiv.org/abs/cond-mat/9806312)

恢复 $x$ 后只需乘一个 $2\cosh(\beta_c\sum_{y\in N}\sigma_y)$。将 $\cosh$ 除以 $\cosh(\beta_c)^{|N|}$，所得
$$
 K(\sigma)=1+\sum_{\varnothing\ne U\subset N,\ |U|\ {
m even}}
                 t^{|U|}\sigma_U,\qquad t=\tanh\beta_c .
$$
翻号对称性给 $\langle\sigma_U\rangle_{++}-\langle\sigma_U\rangle_{+-}=2Q_U$。令 $K_-=\langle K\rangle_{+-}$，它在只依赖 $\beta_c$ 的两个严格正数之间，因原余弦的自变量绝对值至多 $6\beta_c$。故
$$
 F(D)-F(G)=\log\left(1+\frac{2}{K_-}
                  \sum_{\varnothing\ne U\subset N,\ |U|\ {
m even}}
                   t^{|U|}Q_U\right).
$$
正系数的二元项之和为 $t^2 L(G,x)$，全部有限多项由 $C_\beta P(G,x)$ 上盖，且对数的自变量一致有界，证得 (2)。此比较自动保留磁腿各自能到达邻域但两者在同一构形内未共同抵达所造成的抑制。

## 宏观厚层的接触只需考察弱稀释端

取 $T$ 为位于两壁之间的同心厚环，例如半径 $5R/4$ 至 $7R/4$ 的全部格点。每个 $T$ 站独立以概率 $p$ 保留，其余永久保留，记所得图为 $H_p$。若指定 $x$ 缺失，其余各站同样抽取，记为 $H_p^{x,0}$，并写
$$
 \mathcal N_R(p)=\sum_{x\in T}\mathbb E_{\rm holes} P(H_p^{x,0},x).
$$
有限乘积测度微分与 (2) 给
$$
 c_\beta\mathcal N_R(p)\le\frac{d}{dp}\mathbb E F(H_p)
              \le C_\beta\mathcal N_R(p),\qquad
         c_\beta\int_0^1\mathcal N_R(p)dp\le F(H)
              \le C_\beta\int_0^1\mathcal N_R(p)dp .                \tag{4}
$$
对每个固定 $p_0<1$，有 $\int_0^{p_0}\mathcal N_R(p)dp\le C(p_0)e^{-c(p_0)R}$。证明使用站点硬稀释的确定降温比较。在 $T$ 的每点置三枚独立定向键标记，至少有一标记时删站，标记的存活率均为 $p_0^{1/3}$。只删这些被标键使零场壁二点增大。对独立删键后的归一 FK 律作无序平均，其连接概率受确定铁磁图上盖，原点在 $T$ 的定向键满足 $\tanh\beta'=p_0^{1/3}\tanh\beta_c$。在 $T$ 中央半厚度内，全部键都采用 $\beta'<\beta_c$。[定向删键与归一 FK 律的比较](../../critical-3d-ising-spde/work/pin-dilution.md)

对这个确定图在中间球壳切一次 Simon–Lieb。至多 $CR^2$ 个切边，每条边的一个端点到 $b$ 的二点至多 $C(p_0)e^{-c(p_0)R}$：对该普通站取半径 $cR$ 的盒，条件于 $\sigma_b=+$ 后再用全加小盒支配其均值。亚临界小盒全加中心磁化的指数上界亦可由 Simon–Lieb 展开到盒缘、用自由二点的指数衰减并付 $O(R^2)$ 个边得到。[亚临界指数衰减与有限尺寸判据](https://arxiv.org/abs/1502.03050) 因此 $\mathbb E G_{H_{p_0}}(a,b)$ 指数小。所有样本的 $F(H_{p_0})$ 至多 $C_\beta R^2$，因为翻转一侧物理自旋至多改变一张面积 $O(R^2)$ 的切边能量。$r\ge1/2$ 的概率至多 $2\mathbb E r$，而在 $r<1/2$ 有 $F\le C r$。故 $\mathbb E F(H_{p_0})$ 也指数小，给出所称结论。

窗口亦可按确定纯模型的相关长度定位。写 $\beta(p)=\operatorname{artanh}(p^{1/3}\tanh\beta_c)$，$\xi_p$ 是相应亚临界轴向指数相关长度。GKS 的轴向超乘性和 MMS 给 $G_{\beta(p)}(z)\le\exp(-|z|_\infty/\xi_p)$。在上面的小盒内，再用 Simon–Lieb 从中心走到距离 $cR/2$ 的截面，保留自由内盒的磁腿并用一上盖其余磁腿，得小盒全加中心磁化至多 $CR^2\exp(-cR/\xi_p)$。合并中层切边的 $O(R^2)$、全样本面积上盖的 $O(R^2)$，得对所有 $0<p<1$ 及大 $R$ 的统一估计
$$
       \int_0^p\mathcal N_R(s)ds\le C R^6\exp(-cR/\xi_p).        \tag{5}
$$
常数与 $p$ 无关。特别地，凡 $\xi_p\le c'R/\log R$、$c'>0$ 足够小时，(5) 已将此前费用支付至 $o(1)$。可沿子临界温度取 $p_R\uparrow1$ 满足这一截断条件；只用每个固定子临界温度具有有限相关长度。[指数长度的轴向上盖，式 (1.31) 前](https://arxiv.org/html/2404.05700v2#S1.SS2)对原环带好尺度，$\int_{p_R}^1\mathcal N_R(p)dp$ 一致有界即给非高斯磁化子列。若全高斯，则在这些尺度上该积分须趋于无穷。所余目标只涉及两枚相反重叠色的壁簇在同一处实际抵达，并保留近临界密度窗的宽度。单臂平方预算给出的独立相遇机会可以远大于 (2) 的真实接触概率。现有估计尚未在稀释趋零时一致压住这个积分。

## 确定温度的同一接触及边际端点

还可直接保持最近邻格图不穿孔，用均匀温度来实现这一步。将图中所有物理键设为 $\lambda$，壁内部仍然收缩，忽略不影响配分比的自环。用该温度的 $++,+-$ 两份独立副本按 (3) 构造 $C_a,C_b$，以 $M_R(\lambda)$ 记期望的跨簇邻边总数，每条无向物理键计一次，保留收缩后平行键的重数。配分函数求导及 (3) 的二元情形给出
$$
 \frac d{d\lambda}F_R(\lambda)=2M_R(\lambda),\qquad
 F_R(\beta_c)=2\int_0^{\beta_c}M_R(\lambda)\,d\lambda.             \tag{6}
$$
若键接到壁，固定壁符号以后同一双副本差公式仍成立。这次积分无需抽取删点图。旧的单层切边恢复已经给出双副本一致域表示和导数的两条单臂乘积上盖；这里保留的是互斥簇的同图接触，同时使整个厚度进入低温度端的屏蔽。[先前的单层切边恢复](../../critical-3d-ising-spde/work/wired-exterior.md)

对所有原三维临界模型的尺度都能给出一个幂窗口。对 $\beta<\beta_c$ 记齐次磁化率为 $\chi$、平方泡为 $B$。全格红外上盖 $G_{\beta_c}(z)\le C/(1+|z|)$ 和域单调性给 $B\le C\sqrt\chi$：在 $L=\sqrt\chi$ 以内按壳平方求和，其外用 $C\chi/L$。磁化率的热微分不等式给 $\partial_\beta\chi\ge c\chi^2/(1+B)$ 于临界左邻域，故 $\chi\le C(\beta_c-\beta)^{-2}$。另一方面，MMS 的一维壳质量比较和红外上盖使 $\sum_{k\ge0}(k+2)G_\beta(ke_1)\le C(L+\chi/L)\le C\sqrt\chi$。Duminil-Copin–Panis 的点态下界及 $\chi\ge c n^3 G_\beta(ne_1)$ 遂给 $\chi^2+n\chi^{3/2}\ge c n^3$ 于 sharp length 以内。两种占优项都给 $n\le C\chi^{3/4}$，于是
$$
       \xi(\beta_c-\delta)\le C\delta^{-3/2}.
$$
这使用的是三维的 sharp length 内点态下界，而非四维以上的相关长度指数。由此对每个固定 $K$，可选 $A_K<\infty$ 使 $s_R=A_K(\log R/R)^{2/3}$ 时，(4) 在 $p\le1-s_R$ 及 (6) 在 $\lambda\le\beta_c-s_R$ 的整个积分至多 $C_KR^{-K}$。[Aizenman–Fernández 热微分不等式及局部推导](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md) · [原点态下界与长度比较](https://arxiv.org/html/2404.05700v2#S1)

取 $p_*=\liminf_{r\to\infty}[-\log G(re_1)]/\log r=3/2$。此时 (4)、(6) 中已能去掉的窗口有明确的幂尺度。任取 $0<\epsilon<1/4$，置 $s_R=R^{-3/2+\epsilon}$。对某个 $c_\epsilon>0$，
$$
 \int_0^{1-s_R}\mathcal N_R(p)\,dp+
 \int_0^{\beta_c-s_R}M_R(\lambda)\,d\lambda
 \le C_\epsilon R^6 e^{-R^{c_\epsilon}} .                           \tag{7}
$$
确实，$p_*=3/2$ 与 MMS 给对每个固定 $5/4<q<3/2$ 的全格上界 $G(z)\le C_q(1+|z|)^{-q}$。已有三维齐次近临界长度推导仅凭这个上盖给 $\xi(\beta_c-\delta)\le C_q\delta^{-1/\alpha_q}$，其中 $\alpha_q=2q/(5-2q)$。其依据为磁化率的热微分不等式、sharp length 内的 Duminil-Copin–Panis 下界及其外的指数上盖。取 $q$ 使 $\alpha_q>3/2-\epsilon$，并用 $\beta_c-\beta(1-s_R)\asymp s_R$，则 (5) 与纯温度同一 Simon 切割均有 $R/\xi\ge c R^\kappa$，$\kappa>0$。吸收常数并略减指数即得 (7)。这个论证不要求 $G(r)r^{3/2}$ 有界。[齐次长度原推导 (10)–(17)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/current-local-growth.md) · [最慢指数分支的适用条件](../../critical-3d-ising-lorentzian/work/visited-ball-mass.md)

因此边际分支的环带好尺度上，只须上盖**一个确定的纯近临界积分** $\int_{\beta_c-s_R}^{\beta_c} M_R(\lambda)d\lambda$。若原高斯反设使 $d_R\to0$，便有 $\int_{\beta_c-s_R}^{\beta_c} M_R(\lambda)d\lambda\ge c/d_R-C$。窗口外即使有很多近壁自相关，也无法承担这份硬壁相互作用。对三维的最后一段，需要两种相反重叠色实际相邻的总强度。仅将每个跨簇接触上盖为两条独立单臂，仍未获得有界积分。
