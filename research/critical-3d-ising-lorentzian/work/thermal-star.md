# 逐渐减弱删点附近的键时，磁腿如何响应

固定精确临界自由盒、原磁化源与独立树集合 $W$，使用[带绕行通道的几何](deletion-bond-response.md)。$F(W)$ 为至少一端在 $W$ 的无向键。$H(s)$ 在这些键上取 $(1-s)\beta_c$，其余键取 $\beta_c$，$0\le s\le1$。写 $X=M_A M_B$，$C=\langle X\rangle_\Gamma$，并令

$$
D_R(s)=1-E_W\langle X\rangle_{H(s)}/C .
$$

$D_R(0)=0$，$D_R(1)$ 是此前的真实自由磁腿损失。在有限图上微分得到定号公式

$$
D_R'(s)=\frac{\beta_c}{C}\,E_W\sum_{\{u,v\}\in F(W)}
             \langle X;\sigma_u\sigma_v\rangle_{H(s)}\ge0. \tag{1}
$$

在任何温度弱化阶段都可在该阶段的**两份独立原自旋**上测右端，每份取相同的 $H(s)$。

## 两份自旋的相邻簇公式

令两份自旋为 $\sigma,\tau$，给定乘积标记 $\eta_x=\sigma_x\tau_x$。条件于 $\eta$，$\sigma$ 在 $\{\eta=+1\}$、$\{\eta=-1\}$ 两个诱导图上独立，其各自边耦合为原值的两倍。取两图中这两个 Ising 模型的 FK 表示，记 $K_x$ 为 $x$ 的开边簇，$A_K=\sum_{a\in K}f_A(a)$，$B_K$ 类同。在一个已有的自旋对上，可在两枚自旋分别都相等的边独立以 $1-e^{-4J_e}$ 开边。给定标记和簇以后，各簇的 $\sigma$ 符号独立均匀。复制自旋图形法的背景见 [Chayes–Machta–Redner](https://arxiv.org/abs/cond-mat/9806312)。

任意一条候选键的精确协方差为

$$
\langle X;\sigma_u\sigma_v\rangle =
2E\!\left[{\bf1}_{\eta_u\ne\eta_v}
 (A_{K_u}B_{K_v}+A_{K_v}B_{K_u})\right]. \tag{2}
$$

对单个端点对 $a,b$，用独立复制将协方差写成两份二点乘积之差的乘积期望的一半。给定 $\eta$，只有 $a,b$ 标记相异、$u,v$ 标记相异时有贡献。再对独立簇符号求平均，同一标记里出现的两枚自旋必须同簇。两种匹配各贡献系数 $2$，求和端点即得 (2)。同一簇记录还给 $\langle X\rangle=E\sum_K A_K B_K$。若 $s=1$，候选键至少一端是无源的孤立点，故 (1) 的末端导数精确为零。

## 移除一个顶点的星形边集

在任意有限零场铁磁图上，对有限偶集 $U$ 有

$$
0\le\langle X;\sigma_U\rangle
\le\sum_{\{i,j\}\subset U}\langle X;\sigma_i\sigma_j\rangle . \tag{3}
$$

仍先取单个 $a,b$。用刚才的两份自旋，第一对必须有相反标记，$U$ 在两种标记中均须有奇数枚。为使条件簇符号期望非零，含 $a$ 的簇必须至少包含一枚同标记的 $i\in U$，含 $b$ 的簇也须包含一枚另一标记的 $j\in U$。这两个匹配的指示函数求和，上界了全部标记均按簇成偶的指示函数。按 (2) 还原即得 (3)。这里外部源系数非负。

现在把一个无源顶点 $v$ 的 $d\le6$ 条边一起恢复到相同耦合 $k$，其余耦合可任意固定。记 $t=\tanh k$，$C_v(k)=\langle X\rangle_k$，$N(v)$ 为邻点集；下标 $0$ 表示 $v$ 为孤立点。直接把 $\sigma_v$ 求和得到

$$
C_v(k)-C_v(0)=\frac{N(t)}{Z(t)},\quad
N(t)=\sum_{\substack{U\subset N(v)\\ |U|>0\ {\rm even}}}
    t^{|U|}\langle X;\sigma_U\rangle_0,\quad
Z(t)=\sum_{\substack{U\subset N(v)\\ |U|\ {\rm even}}}
    t^{|U|}\langle\sigma_U\rangle_0 .
$$

令 $P_v=\sum_{i<j\in N(v)}\langle X;\sigma_i\sigma_j\rangle_0$。所有系数非负，按给定邻点对数其所在偶子集，用 (3) 得

$$
t^2P_v\le N(t)\le t^2(1+6t^2+t^4)P_v. \tag{4}
$$

在整个 $0\le k\le\beta_c$ 区间，一致地有

$$
c\,kP_v\le \frac{d}{dk}C_v(k)\le C_0\, kP_v. \tag{5}
$$

事实上 $2N\le tN'\le6N$。$Z\le1+15t^2+15t^4+t^6$，且 $2Z-tZ'\ge2-30t^4-4t^6$。由平面子图的临界值和良性耦合单调性，$t_c^{(3)}\le t_c^{(2)}=\sqrt2-1$，上述最后一个下界仍大于一。于是 $t(N/Z)'$ 从下方由 $N/Z$ 的固定正倍数控制，从上方由 $6N/Z$ 控制。用 $dt/dk=1-t^2$ 与 (4) 即得 (5)，包括 $P_v=0$ 的情形。[平面正方格临界点](https://arxiv.org/abs/1006.5073)

对 $H(s)$ 的每个 $v\in W$ 应用 (5)，其中 $H(s)-v$ 保留其余所有实际部分降温的键。每条候选键在端点求和中只出现一或两次，所有单键响应非负，故若 $P_v(s)$ 是在 $H(s)-v$ 读取的邻点对和，则

$$
D_R'(s)\asymp \frac{1-s}{C}\;E_W\sum_{v\in W}P_v(s). \tag{6}
$$

常数与顶点数、删点形状和降温阶段无关。Lebowitz 不等式及远离源的 SQ 腿预算给 $P_v(s)\le C_1 C h_R$，故 $D_R'(s)\le C_2(1-s)|V|\pi h_R$，其中 $\pi=\mathbb P(v\in W)$。只有环境的入选率和原磁腿出现在这个上界。反方向需证有足够多已去掉中心自旋的邻点对确实有热响应。
