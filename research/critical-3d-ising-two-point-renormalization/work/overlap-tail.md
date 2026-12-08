# 两枚原点簇公共体积的临界矩与远壳下界

在三维最近邻临界零场无限自由 FK–Ising 中独立抽两份原图，记 $C_i=C_i(0)$、$O=|C_1\cap C_2|$、$N_i=|C_i|$，$F(n)=\Pr(N_i>n)$。写 $Q_R=[-R,R]^3\cap\mathbb Z^3$、$B_R=\sum_{Q_R}G^2$、$\pi(R)=\Pr(C_1\cap\partial Q_R\ne\varnothing)$（半径取整）。以下推导使用原 Ising 偶矩配对上界，避开磁窗四阶累积量的反泡下界。

## 指定远壳的真实公共站点

定义 $X_R=|C_1\cap C_2\cap(Q_{2R}\setminus Q_R)|$，$D_R=E X_R=B_{2R}-B_R$。全部整数 $R\ge1$ 都有
$$
 \Pr\!\left(X_R\ge\frac{D_R}{2\pi(R)^2}\right)
       \ge c\frac{D_R^2}{R^{3/2}B_{6R}^{3/2}} .                         \tag{1}
$$
确实，令 $O_r=|C_1\cap C_2\cap Q_r|$。将根在 $Q_R$ 中平移平均，从任一新根起的 $Q_{2R}$ 邻域都落在 $Q_{3R}$。将两份图在后者上的共同分划块体积记为 $n_j$，按根相加给
$$
 E X_R^2\le E O_{2R}^2\le |Q_R|^{-1}E\sum_j n_j^3
 \le |Q_R|^{-1}\big(E\sum_j n_j^2\;E\sum_j n_j^4\big)^{1/2}
 \le C R^{3/2}B_{6R}^{3/2}.
$$
最后一步来自[实际交块的二矩与四矩界 (4)](root-intersection.md)。$X_R>0$ 要求两枚独立的原点簇都达到半径 $R$，故其概率 $v\le\pi(R)^2$。在 $X_R>0$ 下作 Paley–Zygmund，给 $\Pr(X_R\ge D_R/(2v))\ge D_R^2/(4E X_R^2)$，即 (1)。

若 $p_*=3/2$，端点的折叠二点下界与 MMS 给 $D_R=R^{o(1)}$（从两侧夹逼），$B_{6R}=R^{o(1)}$；原无限体积的一臂为 $R^{-3/4+o(1)}$。于是 (1) 在指定远壳上给出门槛 $R^{3/2+o(1)}$、概率下盖 $R^{-3/2+o(1)}$。对任意 $\epsilon>0$ 取 $R=\lceil m^{2/3+\epsilon}\rceil$，门槛最终大于 $m$，再令 $\epsilon\downarrow0$。反方向在 $r=\lceil m^2\rceil$ 用 $\Pr(O>m)\le B_r/m+\pi(r)^2$，得到
$$
                   \Pr(O>m)=m^{-1+o(1)}\qquad (p_*=3/2).                \tag{2}
$$
因此[给定公共体积的距离、半径及两枚完整簇体积集中 (3)](root-intersection.md)也可使用这条全尺度下盖。这里的两点和一臂输入见[端点温度与边界磁化的推导](cluster-radius.md)。在 (2) 及该条件几何中均不必使用仓内反泡下界；对两份图各自择出某一枚最大簇的命题仍有其原假设。

## 临界分数矩在所有大截止的增长

设原轴向 $q(R)\asymp R^{-p}$，$1\le p<3/2$，令 $s=p/(3-p)\in(0,1)$。由 MMS，$B_R\asymp R^{3-2p}$。[交块四矩与截断一矩 (5)](root-intersection.md)给出 $E(O\wedge t)\ge c t^{1-s}$ 于全部充分大 $t$：其截断尺度 $\sqrt{R^3B_R}\asymp R^{3-p}$，在 $R\asymp t^{1/(3-p)}$ 中取充分小的固定倍率即可。对任意非负随机变量有精确分部积分式
$$
 E[(O\wedge M)^s]
 =sM^{s-1}E(O\wedge M)+s(1-s)\int_0^M E(O\wedge t)t^{s-2}\,dt.
$$
因此
$$
                     E[(O\wedge M)^s]\ge c\log M.                     \tag{3}
$$
这包括临界阶 $s$ 本身的发散，不需要完整单簇体积尾的上界。

一般若 $q(R)=R^{-p}\ell(R)$，$\ell$ 正慢变且 $p<3/2$ 在同一区间，则 $B_R\asymp R^{3-2p}\ell(R)^2$。以 $t_R=\sqrt{R^3B_R}$，有 $t_R^{s-1} B_R\asymp\ell(R)^{1+s}$。在离散倍率 $R=2^j$ 的相邻截断之间对上式积分，得
$$
 E[(O\wedge M)^s]\ge c\sum_{j_0\le j:\,C t_{2^{j+1}}\le M}
                                \ell(2^j)^{1+s}.                       \tag{4}
$$
相邻的 $t_{2^j}$ 之比至少为 $2^{3/2}$，又由 MMS 或壳计数有固定上界；这里的 $C$ 取到能使用前引截断一矩的原常数。右端等价至固定倍率于相应半径的 $\int \ell(r)^{1+s}dr/r$。当慢变因子趋零时，此积分是否发散要另行判断。

## 一个单簇尾上界给精确阈值

在 $q(R)\asymp R^{-p}$ 的上述分支，只额外假设
$$
                  F(n)\le C n^{-\alpha},\qquad \alpha=p/(6-p).
$$
则公共体积有全尺度双侧界，并且分数临界矩的截断增长阶恰为对数：
$$
 \Pr(O>m)\asymp m^{-s},\quad
 E[(O\wedge M)^s]\asymp\log M,\quad
 E O^t<\infty\ \Longleftrightarrow\ t<s\quad(t>0).                    \tag{5}
$$
无须假设单臂上界、单簇尾下盖或自然半径条件下的形状紧性。

证明对单图取 $G_{\le n}(x)=\Pr(0\leftrightarrow x,N_1\le n)$。其格点和是 $E[N_1;N_1\le n]$。在两枚簇都大于 $n$ 的事件上付 $F(n)^2$；其余按哪一枚小于等于 $n$ 分开并用 Markov，独立性给
$$
 \begin{split}
 \Pr(O>m)
 &\le F(n)^2+\frac{2}{m}\sum_x G(x)G_{\le n}(x)\\
 &\le F(n)^2+\frac C m\left[B_R+R^{-p}E[N_1;N_1\le n]\right].
 \end{split}                                                           \tag{6}
$$
第二行只按半径分和，盒外用 MMS。取 $R\asymp m^{1/(3-p)}$、$n\asymp R^{3-p/2}$。由 $E[N_1;N_1\le n]\le C n^{1-\alpha}$，(6) 的所有项均为 $O(m^{-s})$。积分得 $E(O\wedge m)\le C' m^{1-s}$。取固定 $K>1$ 使 $cK^{1-s}>2 C'$，用 (3) 的证明所得一矩下盖：
$$
 (K-1)m\Pr(O>m)\ge E(O\wedge Km)-E(O\wedge m)
                      \ge (cK^{1-s}-C')m^{1-s}.
$$
这证明 (5)。给定的单簇尾上界目前仍是附加条件；仅凭纯幂二点所得的结论为 (1)、(3) 以及更高阶矩的发散。

若只设 $q(R)=R^{-p+o(1)}$、$F(n)\le n^{-\alpha+o(1)}$，其中仍有 $\alpha=p/(6-p)$、$1\le p<3/2$，(6) 同样给 $\Pr(O>m)\le m^{-s+o(1)}$。原截断一矩下盖为 $m^{1-s+o(1)}$；在 $[m,m^{1+\epsilon}]$ 相减再送 $\epsilon\downarrow0$，得到全尺度 $\Pr(O>m)=m^{-s+o(1)}$。该精度决定严格高于或低于 $s$ 的矩，临界阶需用 (3)–(4) 的更精细输入。

## 最大簇相交的另一项充分输入

在 (5) 的两项幂界下，另可直接证明两份图**各自选定的盒内最大簇**以一致正概率共享至少 $c\chi_R$ 个盒内站。令 $n=R^{3-p/2}$、$u_C=|C\cap Q_R|$、$V=E\sum_C u_C^2\asymp n^2$。完整体积 $|C|\le\epsilon n$ 的平方质量总期望至多 $|Q_R|E(N_1\wedge\epsilon n)\le C\epsilon^{1-\alpha} n^2$。在 $|C|>\epsilon n$ 且 $u_C\le\delta n$ 上以 $u_C^2\le\delta n u_C$ 上盖，总期望至多 $\delta n|Q_R|F(\epsilon n)\le C\delta\epsilon^{-\alpha}n^2$。先取小的固定 $\epsilon$ 再取小的固定 $\delta$，便有 $u_C>\delta n$ 的部分至少贡献 $V/2$。条件簇着色、Jensen 与零场磁化四矩给 $E(\sum_Cu_C^2)^2\le3V^2$；Cauchy–Schwarz 故给 $\Pr(\max_C u_C>\delta n)\ge c$。

选出的簇记为 $C^*$，按本图的固定规则破平局。两份图独立，最大簇公共站数 $I$ 的期望至少为 $(E|C^*\cap Q_R|)^2/|Q_R|\ge c\chi_R$；其二矩至多 $C R^3 B_{2R}\asymp\chi_R^2$。于是 $\Pr(I\ge c'\chi_R)\ge c''$ 包含全部充分大的半径。此时 $\chi_l/\chi_R\le C(l/R)^{3-p}$ 于 $1\le l\le R$，故[公共占点测度的紧性、支撑与 Hausdorff 下界](intersection-measure.md)也可以沿任意趋于无穷的半径列应用，指数用 $p$。这一分支以单簇体积尾上界支付正概率输入。
