# 体内拆点后的角精度与原自旋律

在原三维最近邻临界全格的固定宏观内窗中选一族格点 $D$，彼此格距至少四，$n=|D|$。每个 $c$ 选两枚不同内邻 $a,b$，把原边 $ca,cb$ 改接到新点 $c'$，用耦合 $K$ 接 $c,c'$，其他边原样取 $\beta=\beta_c$。置 $\varepsilon=e^{-2K}>0$。在这四份共用的有限 $K$ 模型中，任一原磁源的负四阶仍由原图上盖，因为把 $K$ 增至无穷即恢复原图。在每个拆点另用一套保持其真实三端边际的铁磁装饰，可以从辅助自旋的四副本乘积给以下两个量作条件无偏估计：

$$
 k_a=\#\{i:\sigma_a^i\ne\sigma_c^i\},\quad
 k_b=\#\{i:\sigma_b^i\ne\sigma_c^i\},\quad
 Q_c=\#\{i:\sigma_a^i\ne\sigma_c^i,\ \sigma_b^i\ne\sigma_c^i\},\quad H_c=(-1)^{Q_c}.
$$

给定全部四份保留自旋，$Q_c$ 的估计方差至多 $C/\varepsilon$，$H_c$ 的至多 $C/\varepsilon^2$，各中心的读取条件独立。这两个最坏条件方差阶对所有具有相同三端边际的零场铁磁装饰均为必需，即使额外准确给出 $k_a,k_b$。

## 三端实际有多少耦合可用

积去 $c'$，一份原自旋的权重相对未拆点准确乘 $1+\varepsilon W_c$，其中

$$
 W_c=\exp[-2\beta(\sigma_c\sigma_a+\sigma_c\sigma_b)].
$$

其余常数与自旋无关。有效三角耦合为

$$
 j_{ca}=j_{cb}=\tfrac14\log\frac{\cosh(K+2\beta)}{\cosh(K-2\beta)}
         =\beta-\tfrac12\varepsilon\sinh(4\beta)+O(\varepsilon^2),\qquad
 j_{ab}=\tfrac14\log\frac{\cosh(4\beta)+\cosh(2K)}{1+\cosh(2K)}
         =\varepsilon\sinh^2(2\beta)+O(\varepsilon^2).                    \tag{1}
$$

每个测量中心都只使用这三枚正数的预算；积分后的任何剩余耦合由正直接键补全。有限 $K$ 时的物理自旋服从经此三角改动的真实边际。[三端星的积分与可见乘积](three-terminal-angle.md)

## 稀少的锚点翻号能准确测出角计数

记 $s_i=\sigma_c^i\sigma_a^i$、$t_i=\sigma_c^i\sigma_b^i$。置两条向 $a,b$ 的小正臂为 $A,B$，锚点到 $c$ 的强度为 $K_z$，$e^{-2K_z}=z$。若 $Y_z=P_cP_{h_z}$，则

$$
 E[Y_z\mid\sigma]=\prod_{i=1}^4\frac{1-z\theta_i}{1+z\theta_i},
 \qquad \theta_i=e^{-2(As_i+Bt_i)}.                                      \tag{2}
$$

$\Pr(Y_z=-1\mid\sigma)\le Cz$。为在增长的窗上免去 Taylor 偏差，取 $16$ 个互异固定正数 $d_j\le1$，在 $z_j=d_j\varepsilon$ 测量。置公共分母 $D_0(z)=\prod_{s,t\in\{\pm1\}}(1+ze^{-2(As+Bt)})^4$。则 $D_0(z)(1-E[Y_z\mid\sigma])$ 是次数至多 $16$、常数为零的多项式，零点导数为 $2\sum_i\theta_i$。在节点 $0,d_1,\ldots,d_{16}$ 作一次 Lagrange 导数，得到只依这些节点的线性组合，用 $D_0(z_j)(1-Y_{z_j})$ 无偏估计 $2\varepsilon\sum_i\theta_i$。其条件方差至多 $C\varepsilon$，因为被读取的是固定多个稀事件，所有系数一致有界。

用 $C_A=\cosh(2A), S_A=\sinh(2A)$ 及同样的 $C_B,S_B$，有

$$
 \sum_i\theta_i=4C_A C_B-S_A C_B\sum_i s_i-C_A S_B\sum_i t_i
                                    +S_A S_B\sum_i s_i t_i .
$$

另用常数个两端星在 $ca,cb$ 各自估计单边表。具体地，用固定两臂 $A_0>B_0>0$ 的两端星，规约至 $c$ 后，四副本报告均值为 $v(k)=\tanh(A_0+B_0)^{4-k}\tanh(A_0-B_0)^k$，五个 $k$ 值均异。四枚独立同型读数的各阶乘积与常数可按五节点插值，给出 $k$ 的任意固定函数的有界条件无偏估计。两边各取独立一套，也可估计任意 $f(k_a,k_b)$。从 (2) 扣除上述两条单边项，再用 $4Q_c=4-\sum s_i-\sum t_i+\sum s_it_i$，得条件无偏估计 $\widehat Q_c$，方差至多 $C/\varepsilon$。

固定 $k_a,k_b$ 时，$Q_c$ 的可取整数区间是 $[\max(0,k_a+k_b-4),\min(k_a,k_b)]$，至多含三个整数。在该区间可把 $(-1)^Q$ 写成 $a(k_a,k_b)+b(k_a,k_b)Q+d(k_a,k_b)Q^2$，所有系数有共同常数上界。取两套条件独立的 $\widehat Q_c$ 估计平方，再用独立的单边表估计系数，得 $\widehat H_c$ 的条件方差上盖 $C/\varepsilon^2$。

在一组由真正原 $P$ 可直接选出的格点上，角符号本身只需较小的方差预算。置 $I_c=\mathbf1_{P_cP_a=-1\ \mathrm{或}\ P_cP_b=-1}$。此时 $k_a,k_b$ 至少一个属于 $\{1,3\}$，所以可行 $Q$ 至多有两个连续整数，$(-1)^Q$ 已是 $Q$ 的仿射函数。用单边表的一套独立报告给出其两个系数，便能条件无偏估计 $I_c H_c$，方差至多 $C/\varepsilon$。更一般地，只剔除 $(k_a,k_b)=(2,2)$ 仍可如此估计，虽然后一筛选未必从 $P$ 可逐点判定。普通全格中 $E I_c\ge[1-G_0(c,a)^4]/2>0$，对固定方向的周期阵列，原局部聚类使入选份额依概率趋向该正密度。$P_cH_c$ 正好是对三枚真正原自旋各自取多数后、四份多数符号的乘积。

这些固定数目的测量星可以同时安装。一枚强锚三端星的 $ca,cb$ 耦合分别趋 $A,B$，其 $ab$ 耦合是 $z_j\sinh(2A)\sinh(2B)+O(z_j^2)$。先固定足够小的 $A,B,A_0,B_0$，令各边预算严格小于 (1)；单边测量星不使用 $ab$ 耦合。故对所有充分小 $\varepsilon$，最后的三条直接键均为铁磁。

## 任意三端实现的角精度上限

对于同一三端边际的任意有限零场铁磁实现，把四份的 $c$ 各自规约成正。记 $\nu_{s,t}$ 为给定 $a=s,b=t$ 后整份隐藏符号向量的律。星号表示逐坐标乘积的卷积。存在概率律 $\rho$ 使

$$
    \nu_{++}*\nu_{--}=(1-\pi)\,\nu_{+-}*\nu_{-+}+\pi\rho,
                     \qquad \pi=1-e^{-4j_{ab}} .                           \tag{3}
$$

为证，固定两副本的整张重叠 $\eta$。两种卷积都在 $c$ 有 $\eta=+$、在 $a,b$ 有 $\eta=-$。写其一为 $\sigma$，另一份为 $\eta\sigma$，则在 $\eta$ 的两个同号域上分别是双倍耦合的 Ising，相互独立。负域只有 $a,b$ 被固定；两处同号的未归一权不小于异号的未归一权，因其自由二点非负。正域的条件权相同。对固定 $\eta$ 已有逐记录支配。归一化之前的两总权之比是 $Z_{++}Z_{--}/(Z_{+-}Z_{-+})=e^{4j_{ab}}$，得 (3)。这项比较保留了三端中已给定的同一基点。

给定 $k_a,k_b$，令 $\ell=Q_c-Q_{\min}$，$m=Q_{\max}-Q_{\min}\le2$。每增加一单位 $\ell$，四个副本中以一对 $++$、$--$ 替换一对 $+-$、$-+$。约去端差表中所有固定的副本后，其余正好是 $m$ 对卷积，其中 $\ell$ 对取 (3) 的左边。因此给定 $k_a,k_b,P_c$ 后，任意实现的全体可见辅助乘积都是一枚 $J\sim\operatorname{Bin}(\ell,\pi)$ 计数的随机后处理：将 $J$ 份 $\rho$、$m-J$ 份异号对卷积及固定副本相乘即可。

取 $k_a=k_b=2$，此时 $Q_{\min}=0$。若估计 $Q$ 必须对全部原构形条件无偏，把估计量回归到 $J$，在 $J=0,1$ 必分别为 $0,1/\pi$。$\ell=1$ 时条件方差至少 $(1-\pi)/\pi$。对于无偏估计 $(-1)^Q$，$J=0,1,2$ 的回归值必为 $1,1-2/\pi,(1-2/\pi)^2$。$\ell=2$ 时，仅 $J=2$ 便给最坏条件方差至少 $c/\pi^2$。若要求有界于一且条件均值准确为 $d(-1)^Q$，则 $|d|\le\pi^2/(2-\pi)^2$。由 (1) 的 $\pi\asymp\varepsilon$ 得篇首的精度限制。

## 稀疏拆点保留远磁腿的费用

设宏观窗外的固定两磁端 $x,y$ 及窗彼此相隔至少 $cR$，$h=q(R)=R^{-p}L(R)$，下文取 $1<p<3/2$ 的正则分支。原全格的两点为 $G_0$，拆点保留边际的两点为 $G_\varepsilon$。保留原星臂降温、暂舍新增 $ab$ 正键，用 Lebowitz 对每条失去的耦合积分；各插入到端点的两腿都由 $Ch$ 上盖。反向在实际分裂图令 $K\uparrow\infty$。因此

$$
     0\le G_0(x,y)-G_\varepsilon(x,y)\le C\varepsilon n h^2 .              \tag{4}
$$

当 $\varepsilon n h=o(1)$ 时，真实远二点的比趋一。同时读 $n$ 个角的算术平均，计数估计的纯测量方差是 $O(1/(n\varepsilon))$，符号估计的为 $O(1/(n\varepsilon^2))$。例如固定 $0<\eta<1$，可在同一宏观体窗内选 $n=\lfloor h^{-2+\eta}\rfloor$ 个分开的真中心，取 $\varepsilon=h^{1-3\eta/4}$，此时 $n\varepsilon^2\to\infty$、$n\varepsilon h\to0$。这个稀疏结论保持远腿相对精度，未对整张自旋记录的总变差作相同承诺。

## 密集体窗中保留全部原格自旋

令 $N=R^3$、$B_R=Nh^2\to\infty$，取固定正密度的分离中心 $n\asymp N$。记原无限自由态为 $\mu_0$。由于只改有限个中心，拆点留下的全部原自旋律准确是

$$
  d\mu_t=Z_t^{-1}\prod_{c\in D}(1+tW_c)\,d\mu_0,\qquad 0\le t\le\varepsilon.                    \tag{5}
$$

每个 $t>0$ 都由耦合 $-\frac12\log t$ 的真实拆点图实现。令 $D_2=\sum_{c,d\in D}G_0(c-d)^2$、$A_s=\sum_{c\in D}W_c/(1+sW_c)$。在 $0\le s,t,r\le\varepsilon$，各 $A_s$ 的局部项是常数与 $\sigma_c\sigma_a,\sigma_c\sigma_b,\sigma_a\sigma_b$ 的有界线性组合，只需展开两枚端差的四个函数值。$\mu_r$ 的保留边际仍是铁磁两体律，且其格点二点由收缩拆点的 $G_0$ 上盖。Lebowitz 与有界距离平移的二点比较给 $|\operatorname{Cov}_{\mu_r}(A_s,A_t)|\le C D_2$。故两种方向的相对熵各至多 $C\varepsilon^2D_2$。例如 $D(\mu_0\|\mu_\varepsilon)=\int_0^\varepsilon(E_s A_s-E_0 A_s)\,ds$，再对 $r\in[0,s]$ 积分相应协方差；反向只要改用 $E_\varepsilon A_s-E_s A_s$。固定尺度先取有限自由盒极限可得相同积分式。特别对任意阵列都有总变差上盖 $C\varepsilon\sqrt{D_2}$。

密集窗有更强的无条件结论。对每个固定 $\lambda>0$，取 $\varepsilon=\lambda/(Nh)$，则 $\|\mu_\varepsilon-\mu_0\|_{\rm TV}\to0$。确实，完整原格中任意固定局部偶函数的绝对协方差行和是 $o(B_R)$，用到的方向只有有限种。因而 $\operatorname{Var}_{\mu_0}\sum_c W_c=o(N B_R)$。又 $N\varepsilon^2=O(1/B_R)$。在 $\mu_0$ 下，$\sum_c\log(1+\varepsilon W_c)-\varepsilon E_0\sum_c W_c\to0$ 于均方。上述相对熵上盖与 $D_2\le C N B_R$ 使归一密度在 $\mu_0$ 下统一可积。中心化的未归一密度趋一于概率，其归一常数因而趋一：若归一常数有有限子列极限，统一可积性与均值一迫使它为一；若趋无穷则归一密度不能仍有均值一，趋零则违背 Jensen 和前述中心化均方。于是得到总变差收敛。对固定四份独立副本及任意共同附加的条件报告核同样成立。[原局部偶函数的严格热行和 (9)](current-ergodic-intersection.md)

可取缓慢的 $\lambda_R\to\infty$ 保持这份总变差收敛，同时令 $\varepsilon_R=\lambda_R/(Nh)\to0$。对于只读全部保留原 $P$ 的任意自适应系数 $|w_c(P)|\le1$，乃至另外使用与角估计条件独立的读数，有

$$
 E\left|\frac{1}{N\sqrt h}\sum_{c\in D}w_c(P)(\widehat Q_c-Q_c)\right|^2
                      \le\frac{C}{N\varepsilon_R h}\longrightarrow0 .     \tag{6}
$$

原律上也可从保留自旋抽同一条件报告核，逐记录仍有这个噪声估计。对任意有界预测器 $b$，四份方差规范的非负软磁源乘积 $X$ 在两律下都有一致高矩；拆点原自旋边际的各偶自旋矩从上受融合回原图的同一矩支配。于是沿这条对角线，原全格负四阶至少为 $2|E_{\mu_0^{\otimes4},\,\mathrm{报告}}[Xb]|-o(1)$，只要 $b$ 在所构造的 $P$ 和辅助报告上有界于一。这里实际先在有限 $K$ 的合法扩展使用 Ellis–Monroe，再用总变差及截断传递。这一误差是软磁方差规范下的误差；单枚尖点二点的相对精度须另估，例如 (4)。[真实四副本的条件预测](four-replica-prediction.md)

由上面的仿射读取，(6) 同样适用于在整张 $P$ 可见的 $I_c=1$ 部分用 $\widehat{I_cH_c}$ 估计 $I_cH_c$，并可再乘任意 $w_c(P)$。特别可把它乘 $P_c$，直接得到这些被选择的真实局部多数符号乘积的加权和。

对于确定光滑权，$Q_c$ 本身是四份有限偶函数的和，其按 (6) 规范的中心涨落趋零。(6) 可用于依完整 $P$ 选择符号或窗的角电荷，这时上述确定权消去不能直接代入。两个软磁场的乘积尺度 $1/(Nh)$ 所需的计数测量费用仍是 $1/(N\varepsilon_R h^2)$，当前缓慢对角选择没有支付这一项。

## 有时间缓冲的原尖点与整份未来规则

固定 $\lambda$ 的 (5) 密度 $L_W=d\mu_\varepsilon/d\mu_0$ 实际在每个固定整数 $p'\ge2$ 的 $L^{p'}(\mu_0)$ 中趋一。对每份配置，$\prod_c(1+\varepsilon W_c)^{p'}$ 除以 $\prod_c(1+p'\varepsilon W_c)$ 的对数绝对值至多 $C_{p'}N\varepsilon^2=o(1)$。上一节对 $\lambda$ 与 $p'\lambda$ 的中心化归一常数都趋一，故 $E_0L_W^{p'}\to1$；结合原概率收敛，得所称结论。以下慢对角保持 $L^2$ 结果及 $\varepsilon_RNh\to\infty$。

若不同尖点 $x,y$ 相距正宏观距离，且同在探窗的一侧、至一张分隔格反射面至少 $cR$，则 $|G_\varepsilon(x,y)-G_0(x,y)|=o(h)$。在原态的反射内积中，过去向量 $\sigma_x\sigma_y$ 的范数是 $\langle\sigma_x\sigma_y\sigma_{\theta x}\sigma_{\theta y}\rangle_0^{1/2}\le Ch$，因为各镜点互相分离；未来向量 $L_W-1$ 的反射范数至多其普通 $L^2$ 范数。若 $x,y$ 分居整个探窗的时间前后并留正宏观缓冲，也有同一相对精度。在隔开 $x$ 与 $W,y$ 的格面反射，右态 $L_W\sigma_y$ 的范数平方至多

$$
   E_0[\sigma_y\sigma_{\theta y}L_W L_{\theta W}]
       \le G_0(y,\theta y)E_0[L_W L_{\theta W}]\le C h\|L_W\|_2^2 .
$$

第一步将互不相交的 $W,\theta W$ 及其所有近邻一并作真实拆点，收缩这些克隆即回到原图，故归一后的二点由原二点上盖。在 $x$ 的小球内移动 $O(\delta R)$，左态单格自旋的范数差至多 $C\sqrt{\delta h}$，由反射二点的格梯度求三项差得到。$y$ 的移动用另一端缓冲同理。故两个端点各用固定宏观半宽 $\delta$ 的小球平均只付 $C\sqrt\delta h$。平均量由整自旋总变差及归一软磁的高矩得误差 $o_\delta(h)$，再送 $\delta\downarrow0$ 即得原尖点界。两类几何的远磁腿均在 (6) 的对角线上保持原相对精度。[原格反射态的移动预算](slender-prefix-capacity.md) · [分离尺度的格梯度](sharp-time-trace.md)

特别，令 $x_i$ 为四个原尖端，每个分别落于第 $i$ 份副本，均比公共格反射面早至少 $cR$。若 $|b|\le1$ 只读该面以后所有真正的 $P$ 与体角报告，且 $W$ 及其邻键亦在未来，则下界可保留到点态四磁尺度：

$$
 -\kappa_{4,0}(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4})
 \ge 2\left|E_{\mu_0^{\otimes4},\,\mathrm{报告}}
             \left[b\prod_{i=1}^4\sigma_{x_i}^{i}\right]\right|-o(h^2),                 \tag{7}
$$

误差对这些有界规则一致。将报告的私有随机数先按保留构形条件积分，所得 $b_0$ 仍只读未来。拆点与原四副本期望之差由未来项 $b_0(\prod_i L_W^{(i)}-1)$ 支付。其原反射范数至多普通 $L^2=o(1)$，因为四份密度独立且各自趋一于均方。过去态每副本只含一枚尖磁，真实反射范数为 $\prod_i\sqrt{G_0(x_i,\theta x_i)}\le Ch^2$。在同一原反射内积用 Cauchy–Schwarz，再用合法扩展的 Ellis–Monroe 判据和收缩单调性，便得 (7)。

由此还可在判据中直接使用原格**无噪**角和。令 $S_R=(N\sqrt h)^{-1}\sum_c w_c(P)Q_c$，或用 $I_cP_cH_c$ 替换 $Q_c$，其中 $w_c$ 只读未来 $P$ 且 $|w_c|\le1$。取固定有限个这样的 $S_R$ 组成向量。对任意 $|F(P,S)|\le1$、对后一向量有共同 Lipschitz 上界而对未来 $P$ 依赖任意的规则，(7) 右端可换成完全在原图中计算的 $2|E_0[X F(P,S_R)]|-o(h^2)$。先在真实扩展选 $F(P,\widehat S_R)$，再用 (6) 和同一过去反射态，换成无噪读数的费用至多 $C_F h^2/\sqrt{\lambda_R}$。原四个分离暗磁端同这些新角读数的尺度无关相关仍待证明。
