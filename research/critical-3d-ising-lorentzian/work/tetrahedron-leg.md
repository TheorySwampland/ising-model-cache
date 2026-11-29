# 一个自由立方盒中四个源之间的磁腿

取 $D_R=[-MR,MR]^3\cap\mathbb Z^3$，自由边界，所有保留的键均取精确 $\beta_c$。以下 $M>r+\eta$ 为任意固定数，$0<\eta<r$。四枚非负光滑球源中心为

$$
A=(r,r,r),\quad B=(r,-r,-r),\quad C=(-r,r,-r),\quad D=(-r,-r,r).
$$

使用同一径向函数，支撑于半径 $\eta$ 的球，球心邻域上有正下界。记 $M_i=\sum_x f_i(x/R)\sigma_x$，$V=\langle M_A^2\rangle_{D_R}$，$C_2=\langle M_A M_B\rangle_{D_R}$。立方体对称性使六条互异二点相等，四个自身方差也相等。四枚源在前两坐标的投影互相分离。

在[原临界 SQ 尺度](ordered-packet-supply.md)上，有

$$
c_{M,r,f}\le b_R^2 C_2\le b_R^2 V\le C_{M,r,f}. \tag{1}
$$

常数可依内点距自由面的比例。下面的反射迭代允许把外盒固定在实际使用的宽度，不需额外假设六个远像点的费用小于这条长磁腿。证明对换成任意足够小但固定的球心子形状仍有效。

## 对角切片上的反射

只需处理 $B\to A$。取 $s=y+z,\ q=y-z$，它们同奇偶。平面 $s=k$ 上的反射 $(x,y,z)\mapsto(x,k-z,k-y)$ 保持最近邻格图，且不同侧间的任一路径都经过该平面。取小的固定 $\gamma,b>0$。对接近 $s_-=-2rR,\ s_+=2rR$ 的一对整数 $l,l'$，考虑一族自由管

$$
H_j=\{\,|x-rR|\le\gamma R,\ |q|\le\gamma R,\
       l-\lfloor bR\rfloor\le s\le l+2^j n+\lfloor bR\rfloor\,\},\qquad
l'-l=2^J n .
$$

把 $\gamma,b$ 及两端切片区间的半宽比例选到足够小，使终管 $H_J$ 及其一个固定正比例的邻域包含在 $D_R$ 内。这里的层坐标 $s$ 是立方格的一条面对角投影，仅用于二点比较。在各层以相同系数取较窄的补丁 $P_k=\{|x-rR|\le\tau R,\ |q|\le\tau R,\ s=k\}$，$0<\tau\ll\gamma,b$，记 $X_k=b_R R\sum_{v\in P_k}\sigma_v$。每片有 $\asymp_\tau R^2$ 个点。由 SQ 平面壳求和，$\sup_k\langle X_k^2\rangle_{D_R}\le C$；斜面每个半径 $h$ 的格壳仍只有 $O(1+h)$ 个点。

基管 $H_0$ 中，两端补丁可放进半宽 $cR$ 的普通自由立方体之中央区域，其中 $c>0$ 只依管的余量。由[六面镜像比较](free-cylinder-variance.md)，每个源对的像误差合计 $\le C_c h_R$。由[SQ 内尺度增长 (1)](ordered-packet-supply.md)，可先选固定 $\lambda$ 使 $c_1/\lambda>2C_c$，再将 $\tau$ 及 $n/R$ 选小，使任意跨补丁位移处于该内下界 $c_1 h_R/\lambda$ 的范围内。GKS 遂给 $H_0$ 内两片间的原二点和 $\langle X_l X_{l+n}\rangle\ge c_2 b_R^2R^6h_R\ge c_3>0$。$J$ 只需取一个足够大的固定整数，便可使 $n/R$ 达到这一要求。

对 $j\ge1$，管 $H_j$ 关于中面 $s=k=l+2^{j-1}n$ 对称。给定该层自旋，两侧独立且互为反射，故

$$
\langle X_l X_{l+2^jn}\rangle_{H_j}
=\mathbb E_{H_j}\big[\mathbb E(X_l\mid\sigma_{s=k})^2\big]
\ \ge\ \frac{\langle X_l X_k\rangle_{H_j}^2}{\langle X_k^2\rangle_{H_j}} .
$$

分子中的二点和由 $H_{j-1}$ 内已得的值从下方控制，分母有统一上界。有限次迭代遂给 $H_J$、从而给 $D_R$ 中两片间的一个正下界。取 $l,l'$ 分别在两球球心的固定小比例层区间内，并限制 $l'-l$ 是 $2^{J+1}$ 的倍数。这样 $n$ 为正偶数，两端补丁在反射下严格对应，仍有 $\gtrsim R^2$ 组层对。两枚 bump 在这些补丁上有正下界，将片间不等式相加并除去两枚切片的额外 $R$ 因子，得到 (1)。上界直接用全格协方差和题面归一化。

## 从内部一个点到远处一个球

给定足够小的固定 $\kappa>0$。对 $|v-RA|_\infty\le3\kappa R$ 的每个格点，以及另外三个固定球中任一球 $i$，都有

$$
c R^3 h_R\ \le\ F_i(v):=\sum_z f_i(z/R)G_{D_R}(v,z)\ \le\ C R^3 h_R . \tag{2}
$$

为证下界，先在稍小的同心自由盒内对 $A,i$ 的两个很小子球应用 (1)。两子球的半径选到比原球的正下界区与外盒余量都小，再选 $\kappa$。未归一化的跨球二点和 $\ge cR^6h_R$。对第一子球中每个端点 $x$，把整个小盒和端点一起平移 $v-x$，所得图仍嵌在 $D_R$ 内，另一端 $z+v-x$ 仍落在 $f_i$ 的正下界区。GKS 使原小盒中该行的二点和至多 $C F_i(v)$。求和 $O(R^3)$ 行即得下界。上界由全格磁化率支配。这个移位发生在确定性的二点比较中，没有移动所测四点函数的自由边界。
