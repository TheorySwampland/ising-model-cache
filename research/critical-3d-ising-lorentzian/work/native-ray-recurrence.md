# 一条未增广磁腿与发散的轴线易感率

取精确临界、三维最近邻 Ising 无限自由态，写 $G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}$、$q(j)=G(je_1)$。若

$$
                        \sum_{j\ge1}q(j)=\infty , \tag{1}
$$

固定两枚不同根 $a,c$，令另两枚端点 $b,d$ 离这两根的距离都趋于无穷。抽一份 $ab$ 和一份独立 $cd$ 的原有源整数电流，在其完整并图中记四标记接通概率为 $p$。对所有远端方向一致，

$$
              p=\frac{-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)}
                               {2G(b-a)G(d-c)}\longrightarrow1. \tag{2}
$$

两枚远端可彼此相近，也可分离。冷侧齐次模型还满足

$$
   -\partial_\beta\chi(\beta)^{-1}\longrightarrow0,\qquad
              (\beta_c-\beta)\chi(\beta)\longrightarrow\infty .
                                                                  \tag{3}
$$

这里 (1) 包含两侧常数倍的 Coulomb 分支 $G(x)\asymp (1+|x|)^{-1}$。单凭 $p_*=1$ 并不能推出 (1)。正 Coulomb 振幅下 $(\beta_c-\beta)\chi(\beta)\to\infty$ 已由齐次降温窗口证明。此处的 (3) 扩至整个 (1) 分支，直接给逐温导数，并在两侧 Coulomb 界下提供双对数速率。原真实端点结论还允许近根按远距的次幂分开。[此前的齐次热窗口](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/homogeneous-thermal-window.md)

## 径向采样与几乎必中的有限远端试验

将 $c$ 平移到零。先抽红色 $ab$ 电流，只取一条实际奇边源路径。在它经过的每枚最大范数径向层 $j$ 选一个点 $z_j$，使 $|z_j|_\infty=j$。只要红线段从内半径以前走到外半径以后，所有所需层都有点；对 $i<j$，$|z_i-z_j|_\infty\ge j-i$。可给红色检查过程任意确定的选路与平局规则。冻结红色后，独立抽蓝色 $0d$ 电流加一份原真空，$K$ 为其源簇。原格一访、两访给

$$
\begin{aligned}
 p_i=P(z_i\in K)&=G(z_i)G(d-z_i)/G(d),\\
 P(z_i,z_j\in K)&\le\frac{G(z_i-z_j)}{G(d)}
             [G(z_i)G(d-z_j)+G(z_j)G(d-z_i)] .
\end{aligned} \tag{4}
$$

只对蓝色查询增广。对红路径命中概率 $h$，固定端点的原模型比较给 $1-h\ge(1-p)^2$。两访上界中保留了两种访问次序。以下也可全在自由盒中执行。先固定四个端点及全部径向层，耗尽自由盒使有限个磁腿收敛，红色必穿过每个所选层，最后用四点换源式传递 $p$。这样无需以无限当前非局部事件的弱收敛为假设。[单侧比较](first-backbone-meeting.md) · [带源双电流的两访上界](tetrahedron-contact.md)

一个输入是 $G(v-u)/G(v)\to1$，对每个固定有界 $u$ 一致。若 $\limsup_R\chi_R/R^2>0$，滑动红外和 MMS 给 $G(v)\asymp(1+|v|)^{-1}$，加性梯度给所需比。否则 $r q(r)\to0$，由梯度及原点态下界 $G(v)\ge c(1+|v|)^{-2}$ 仍有相同比率。[两分支的固定平移估计](marginal-current-tree.md)

给定 $k$ 及小的 $\eta>0$，取 $k$ 个互远的径向整数区间 $[m_l,M_l]$，$m_1>|a|+1$。每次先将 $m_l$ 放得足够远，使对全部较早位置 $z_i$ 和当前或更远的 $z_j$，均有 $G(z_j-z_i)/G(z_j)\le1+\eta$、$G(z_j)/G(z_i)\le\eta$。这只用固定平移估计、此前的半径有限及 $G(z)\to0$。然后令 $M_l$ 足够大，使 $\sum_{r\le M_l}q(r)\le C\sum_{r=m_l}^{M_l}q(3r)$。常数可固定：单调性给 $\sum_{r\le M}q(r)\le C[1+\sum_{r\le M}q(3r)]$，(1) 允许新块的和盖过固定前缀。最后令 $b$ 超出全部块，令 $d$ 足够远，使 (4) 中所有已选位置的远端比距一不超过 $\eta$。这些选择与红路径无关。

对每块记 $X_l=\sum_{i=m_l}^{M_l}{\bf1}_{z_i\in K}$，$m_l'=E_K X_l$ 先条件于已选红路径。MMS 给 $G(z_i)\ge q(3i)$；上述行和与 (4) 给

$$
       E_K X_l^2\le C m_l'\sum_{r\le M_l}q(r)\le C'(m_l')^2.
$$

第一步用 $G(z_i-z_j)\le q(|i-j|)$ 逐行求和，后者包含 $q(0)=1$。对不同块 (4) 除以 $p_i p_j$，新块放得远使第一种访问次序至多 $1+C\eta$，另一次序至多 $C\eta$。于是 $E_K[(k^{-1}\sum_l X_l/m_l'-1)^2]\le C/k+C\eta$。零命中概率亦被此量上盖，且对已冻结的红路径一致。先取任意大的固定 $k$ 和相应小的 $\eta$，再令两远端超出指定范围。由单侧比较即得 (2)，无需读取无限当前的非局部连通事件。

对一个固定短键 $ac$（也可为固定点对），换源把 $\operatorname{Cov}(\sigma_a\sigma_c,\sigma_b\sigma_d)$ 写为 $ab|cd$、$ad|cb$ 两配对的二点乘积各乘真实避让概率之和。故这项协方差是 $o(G(b-a)G(d-c)+G(d-a)G(b-c))$。这是相对真实远腿的小量，允许 $b,d$ 的分离尺度任意。[两种配对的准确协方差](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/trace-current-avoidance.md)

任取固定有限支撑 $A_0$ 上的有界偶观测 $F$。甚至不必假设 (1)，对两个都趋于无穷的端点有

$$
           |\operatorname{Cov}(F,\sigma_b\sigma_d)|
                    =o\big((1+|b|)^{-1}(1+|d|)^{-1}\big).
$$

为证固定局部观测的归约，取两份独立原自旋 $\sigma,\sigma'$，记 $s=\sigma\sigma'$。给定 $s$，$s=\pm1$ 两个诱导子图上的 $\sigma$ 是独立的零场铁磁模型，保留键的逆温度加倍。对支撑 $A_0$ 中偶数大小的子集 $A$，写 $s_A=\prod_{i\in A}s_i$。复制恒等式给

$$
 \operatorname{Cov}(\sigma_A,\sigma_b\sigma_d)
    =2E\big[{\bf1}_{s_A=s_bs_d=-1}\,
                    E(\sigma_A\sigma_b\sigma_d\mid s)\big].
$$

在该事件上 $b,d$ 分属两色，每色含奇数个 $A$ 中的点。对两色分别用 Wick 配对上界，$b,d$ 各须配到一个同色的 $i,j\in A$，其余二点至多为一。固定 $i,j$ 及其颜色方向，再扩大指示事件至 $s_i=s_b\ne s_j=s_d$。所得两条条件二点乘积的期望乘二，是 $\operatorname{Cov}(\sigma_i\sigma_j,\sigma_b\sigma_d)$ 复制公式中该颜色方向的非负贡献。于是

$$
 0\le \operatorname{Cov}(\sigma_A,\sigma_b\sigma_d)
 \le C_{|A|}\sum_{\{i,j\}\subset A}
                  \operatorname{Cov}(\sigma_i\sigma_j,\sigma_b\sigma_d).
$$

将 $F$ 作有限 Walsh 展开即可。若 (1) 成立，每一项已相对真实远腿为小量，再由红外界得所述结论。若轴线和有限，$q$ 单调给 $r q(r)\to0$，MMS 和普通四点 Wick 上界已使两个交叉乘积满足同一结论。两端都取固定支撑的偶观测时，同一复制证明在两色中各抽一枚跨支撑配对，得到两端各以一对自旋替代的有限项上界。

## 亚临界温度导数

在 $\beta<\beta_c$，独立以 $G_\beta(a,b)/\chi(\beta)$、$G_\beta(c,d)/\chi(\beta)$ 选择真实远端。蓝色 (4) 中先对 $d$ 按这个权重求和，一访成为 $G_\beta(z_i)$，两访上界成为 $G_\beta(z_i-z_j)[G_\beta(z_i)+G_\beta(z_j)]$。对已在临界构造的有限组块，全部这些二点趋于临界值，统一于这些有限格点。因此上述二阶矩证明在 $\beta\uparrow\beta_c$ 的混合蓝律中仍使零命中概率的上极限至多 $C/k+C\eta$。红端仍须越过 $M_k$，其失败概率至多 $\chi_{O(M_k)}(\beta)/\chi(\beta)\to0$。对逐端点的单侧比较求平均再用 Jensen，得到真实两电流在这种混合下的全局避让趋零。

Panis 的有限温恒等式给 $-\partial_\beta\chi(\beta)^{-1}$ 恰为 $2d$ 倍这个全局避让概率，取最近邻根 $a=0,c=e_1$。式子允许重复端点并保留原标记。这里只用各维度的换源恒等式 (4.1)–(4.4)，原文将全局避让替换为固定盒避让的引理 4.3 限于 $d>4$。本证明直接估计实际的全局试验，因而得 (3) 第一式。用 $\chi(\beta_c)^{-1}=0$ 积分即得第二式。[Panis，式 (4.1)–(4.8)](https://arxiv.org/html/2406.15243v2#S4.SS1)

逆否命题也区分两个临界分支。只要沿一列 $\beta\uparrow\beta_c$ 有 $(\beta_c-\beta)\chi(\beta)$ 有界，临界轴线和即有限，故 $r q(r)\to0$。再用 MMS 逐层求和得 $R^{-2}\chi_R\to0$，在 $R^{-5/2}$ 的 Coulomb 磁化规范下，固定测试函数的方差随之趋零。

## 两侧 Coulomb 界上的双对数与渐近融合

再假设全格 $c/(1+|x|)\le G(x)\le C/(1+|x|)$。令 $R=\min(|b-c|_\infty,|d-c|_\infty)$，$r=\max(2,|a-c|_\infty+1)$，考虑 $r\le R/8$。用同一组被红线段穿过的径向层，置 $M=\lfloor R/4\rfloor$、$w_i=1/\log(2+i)$ 以及

$$
       X=\sum_{i=r}^M w_i{\bf1}_{z_i\in K},\qquad
       \Theta=\sum_{i=r}^M\frac{1}{i\log(2+i)} .
$$

有 $E_K X\asymp\Theta$、$\operatorname{Var}_K X\le C\Theta$，均与路径选择无关。对 $i\le j<2i$，(4) 上盖两访为 $C/[i(1+j-i)]$，每行加权求和至多 $Cw_i^2\log(2+i)/i\le C w_i/i$。对 $j\ge2i$，加性梯度 $|G(x+e)-G(x)|\le C/(1+|x|)^2$、Coulomb 下界及 $j\le R/4$ 给

$$
  \frac{G(z_i-z_j)G(d)}{G(z_j)G(d-z_i)}\le1+C i/j,
       \qquad
  \frac{G(z_i-z_j)G(d)}{G(z_i)G(d-z_j)}\le C i/j .
$$

故远对的协方差至多 $C(i/j)p_ip_j$。每个 $j$ 的总和至多 $C(w_j/j^2)\sum_{i\le j/2}w_i\le Cw_j/j$。Cauchy–Schwarz 的正计数下界与单侧比较遂给

$$
       1-p\le\sqrt{\frac{C}{C+\Theta}},\qquad
                   p\ge c\frac{\Theta}{1+\Theta}. \tag{5}
$$

当 $r\le R^\alpha$、$0<\alpha<1$ 固定时，$\liminf\Theta\ge\log(1/\alpha)$，原 Wick 缺口已能支付两枚跨区磁腿价格的正份额。$r=R^{o(1)}$ 则使真实接通率趋一。若近根距与远距为固定比例，$\Theta$ 只有 $1/\log R$ 量级，(5) 仍未给固定宏观四盘的常数下界。

在 Coulomb 分支，(5) 和前述复制归约还给固定局部偶观测的显式速率。$R=\min(|b|,|d|)$ 充分大时，$|\operatorname{Cov}(F,\sigma_b\sigma_d)|\le C_F[(1+|b|)(1+|d|)\sqrt{1+\log\log R}]^{-1}$。若两个固定支撑的局部偶观测相距 $s$，即有 $O_F((1+s)^{-2}/\sqrt{1+\log\log s})$ 的远场上界，常数依赖两种观测。特别地，对另一枚平移的固定键在半径 $R$ 内求和，得临界键能协方差的和至多 $C R/\sqrt{1+\log\log R}$。

冷侧也有定量式。置 $\tau=\beta_c-\beta$、$L=\lfloor\tau^{-1/6}\rfloor$、$M=\lfloor\tau^{-1/12}\rfloor$。在 $|z|\le 2M$，有

$$
                1-C\tau^{1/12}\le G_\beta(z)/G(z)\le1.
$$

确实，临界自由 $Q_L$ 的六面镜像误差至多 $C/L$，而盒内从 $\beta_c$ 改到 $\beta$ 的整个自旋测度的密度比介于 $e^{-C\tau L^3}$ 与 $e^{C\tau L^3}$ 之间。以 $G(z)\ge c/(1+M)$ 除去两项绝对误差，得到 $CM/L+C\tau L^3 M$，满足所给上界。[原自由盒镜像比较](free-cylinder-variance.md)

在混合蓝律对 $2\le i\le M$ 作同一加权求和。远对协方差比只额外付 $C\tau^{1/12}$，故方差至多 $C\Theta+C\tau^{1/12}\Theta^2$。原导数恒等式自身给 $\chi(\beta)\ge1/(6\tau)$；红端未越过 $M$ 的概率由 $C M^2/\chi(\beta)$ 上盖。对小 $\tau$，$\Theta\asymp\log\log(1/\tau)$，于是

$$
 -\partial_\beta\chi(\beta)^{-1}\le
       C[1+\log\log(1/\tau)]^{-1/2},\qquad
 \chi(\beta)\ge c\tau^{-1}\sqrt{1+\log\log(1/\tau)} . \tag{6}
$$

最后取 $m_l(x)$ 为半宽 $l$ 小盒内以非负平滑归一权重取得的磁化平均。对紧支撑光滑 $f$，若 $l=l_N=N^{o(1)}$，则

$$
        N^{-2}\sum_x f(x/N)[m_l(x)^2-E m_l(x)^2]
                            \longrightarrow0\quad\text{于 }L^2 . \tag{7}
$$

将两个平方分别展开成两个端点。中心距离大于 $\epsilon N$ 时，近根距至多 $Cl$，两个交叉配对的远距至少 $c\epsilon N$。由 (5) 及正的协方差换源式，其实际协方差相对两项 Wick 预算一致趋零。中心距不超过 $\epsilon N$ 时只用普通 Lebowitz 界；两项交叉积由平方和上盖，对中心差及格点位移求和时 $\sum_{|z|\le\epsilon N}(1+|z+s|)^{-2}\le C(1+\epsilon N)$ 一致于位移 $s$。乘回 $N^{-4}$ 及 $O(N^3)$ 个首中心，得到 $C\epsilon+o(1)$。同一个平方内的两枚端点重合时，该项为常数，协方差为零。最后去掉 $\epsilon$ 得 (7)。同样对固定 $0<\alpha<1$ 的 $l=N^\alpha$，方差的上极限至多 $C_f[1+\log(1/\alpha)]^{-1/2}$。若正 Coulomb 振幅的磁化子列同时为高斯，则先固定宏观平滑宽、再去平滑会得到非零的 GFF Wick 平方。(7) 说明所有 $N^{o(1)}$ 宽度的格上原平方都不能实现这个替换。这区分了次幂融合与原单场的固定测试极限，本批仍未解决磁化场非高斯问题。[已有的固定宽度结果及慢对角选取](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/local-even-fusion.md)
