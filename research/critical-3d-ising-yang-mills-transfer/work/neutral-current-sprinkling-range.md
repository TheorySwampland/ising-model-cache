# 原零场整数分量之间的补键距离

在 $\mathbb Z^3$ 的同一最近邻温度 $0<\beta\le\beta_c$ 取一份普通源电流，其正支撑的每枚键可免费走。再在每条格键独立以率 $p$ 补开。$p_1=1-e^{-\beta}$ 对应真正 FK。这里给出原未改晶格中有多少独立补键可安全用于返回磁四点，也给真正 FK 连通时只计补键的最短距离下尾。所付费的边可以夹在任意长的整数分量之间。

## 原格的热量给每枚跨边付费

令 $e(t)=\langle\sigma_0\sigma_{e_1}\rangle_{t,0}$ 为原齐次零场近邻能量，定义
$$
 c_\beta=\int_0^\beta e(t)\,dt,\qquad p_\beta^*=1-e^{-c_\beta}.
                                                                         \tag{1}
$$
$c_\beta$ 也等于以独立公平站号归一的每站对数配分增量除以三。给不交的有限实站集 $A,B$，记 $n(A,B)$ 为一端在各集的原最近邻键数，$\Theta=Z_H Z_{H-A-B}/(Z_{H-A}Z_{H-B})$。在全格自由耗尽的规范下有
$$
 \log\Theta\ge c_\beta n(A,B),\qquad
 c_\beta\ge\log\cosh\beta+\tfrac14\log(1+\tanh^4\beta).
                                                                         \tag{2}
$$
先撤掉全部跨边。余图中分别恢复两组互不重合的、分别触 $A,B$ 的键，GKS 使对数配分的混合增量非负，即无直接跨边时 $\Theta\ge1$。在原图同时把跨边由零恢复至 $\beta$，分母和双删图均无跨边。中途每一被改键的自旋二点至少为全格所有键均取当前值 $t$ 时的 $e(t)$，由 GKS。固定两集先作有限自由比较，再耗尽给第一式。任一原键与一条绕它的三步路径组成一枚方格。在此方格近邻热能是 $(q+q^3)/(1+q^4)$，其中 $q=\tanh t$，全格上盖此方格的热量。积分给第二式。循环格上的这个严格增量，允许跨过独立第二色的正偶装饰率 $1-\operatorname{sech}\beta$。

取四个固定实站 $x,w,y,v$；$A_p$ 是 $xw$ 源补率 $p$ 的完整分量，$B$ 是独立普通双无源根条件于 $y\leftrightarrow v$ 的完整分量，$p_{\rm int}$ 是普通 $xw,yv$ 两有源流在并图的四标同通率。在所有 $0\le p<p_\beta^*$，有
$$
 p_{\rm int}\le P(A_p\cap B\ne\varnothing)
    \le \frac{4}{1-[-\log(1-p)]/c_\beta}\,p_{\rm int}.             \tag{3}
$$
对每一份不交报告，删域第一岸的实际密度中补币因子为 $(1-p)^{-n(A,B)}$。它由 (2) 上盖于 $\Theta^\alpha$，$\alpha=-\log(1-p)/c_\beta<1$。反向删去第一岸时，未加补币的第二岸只付 $\Theta^2$；磁腿平方在删图中非增。[两次揭根及逐端规范 (28)–(31)](warm-cluster-field-return.md) 遂给 (3)。有限自由图的边缘键未必看见完整晶格，应用时先在固定图形计算配分比，再取无限图。对 $\beta\le\beta_c$，$A_p$ 可用真正温度的 FK 包住（源电流时为给两端相通的 FK）；$B$ 在无序态及连续相变的临界自由态也几乎必然有限。故可截到有限图形后对非负记录求和。$c_\beta<\beta$ 因 $e(t)<1$，所以 (3) 保留了到真实 FK 补率的间隔。

## 物理 FK 长路至少须经过多少补键

取 $x=w$、$y=v$。这时第一岸是一份全无源单电流及其补币，第二岸包含 $y$，而 $p_{\rm int}=G_\beta(x,y)^2$。由 (3) 即有
$$
 P_p(x\leftrightarrow y)\le C_{\beta,p}\,G_\beta(x,y)^2
       \qquad (p<p_\beta^*).                                        \tag{4}
$$
若实际按 $p_1$ 先取得真正 FK，条件 $x\leftrightarrow y$ 后保留当时原单无源整数。令 $L(x,y)$ 为所有连接路中最少需用多少枚额外键，任一已被整数占据的键均不收费。在这份真实条件几何上
$$
  E\big[(p/p_1)^{L(x,y)}\mid x\leftrightarrow y\big]
             \le C_{\beta,p}G_\beta(x,y),\qquad 0<p<p_\beta^*.       \tag{5}
$$
选一条实现最少费用的路后，各补币独立按 $p/p_1$ 薄化，所选路留下的概率给 (4) 左端下盖。原 FK 连通率恰为 $G_\beta(x,y)$，故为 (5)。特别在三维全高斯所余的 $G_c(0,z)=|z|^{-3/2+o(1)}$ 分支，对任一固定
$$
  \lambda<\frac{3/2}{\log(p_1/p_{\beta_c}^*)}
$$
和每对宏距 $R$ 的预定站，真正 FK 连通后，$L(x,y)\le\lambda\log R$ 的条件概率至多为 $R^{-\delta_\lambda+o(1)}$，其中 $\delta_\lambda>0$。这里可先选足够接近 $p_{\beta_c}^*$ 的固定 $p$。这个下尾陈述只针对起初的一份普通无源整数；若两端已经被指定成同一色的奇源，两端本来就有整数路。

还有相应的有源实验。在普通 $xw$ 真 FK 根、独立的 $yv,yv$ 完整整数根已经相交的报告，最少补键数的折扣均值乘该相遇率至多为 (3) 右端。故若物理相遇得到常数份额而 $p_{\rm int}\to0$，典型相遇报告须在真实源分量之外经过增长多个原中性分量。亦可把一条路换成多条不复用补键的路，逐份费用按至少一条留下的概率核算。所需的三维几何输入可以是足够多的低费用独立替代路，或[不交补域内同一枚实际 FK 中继的上盖](warm-cluster-field-return.md#两次揭根后整数四点与真正-fk-邻边的费用)。单从 FK 已相连，不能省去 (5) 中有实际格键承担的距离。

## 一份原中性整数的容量与两色平方泡

(3) 还给出一个不依赖近临界温列的原格几何约束。现取 $\beta=\beta_c$。对有限 $S$ 以
$$
 \operatorname{Cap}_G(S)=
 \left(\inf_{\mu\text{ 为 }S\text{ 上的概率}}\sum_{u,v}\mu_u G(u,v)\mu_v\right)^{-1}
$$
记磁两点核的容量，空集取零。令 $C$ 是从原点出发的一份普通无源整数加 $p$ 补键的分量。对任意 $p<p_{\beta_c}^*$ 都有
$$
                     E\operatorname{Cap}_G(C)\le 2C_{\beta_c,p}.     \tag{6}
$$
无限集按有限集递增的容量定义。确实冻结 $S=C\cap Q_L$ 及其能量最小的概率 $\mu$，在 $z=Ne_1$ 抽另一份普通双无源根。$G(z,u)/G(z,0)\to1$ 于固定 $Q_L$ 一致。MMS 将比值夹在固定平移的轴磁腿之间；临界轴腿的正转移谱底为零，故这两侧的比值均趋一。双无源根按 $\mu$ 计数的均值为 $(1+o(1))G(z,0)^2$。其二矩由三访上盖为 $(2+o(1))G(z,0)^2\sum\mu_u G(u,v)\mu_v$。故命中概率至少为 $(1-o(1))G(z,0)^2\operatorname{Cap}_G(S)/2$。与 (3) 的固定双真空靶上盖相比，先送 $N\to\infty$，再送 $L\to\infty$，即得 (6)。[普通双真空的三访和远靶](reflected-root-contact.md)

还可将容量预算同时分给全部距离壳。下文取 $0\le p\le1-\operatorname{sech}\beta_c$，也允许只取原**奇数重边**的原点分量。此时 $C$ 可包含于普通双无源根，因为独立的第二色可由它的奇图再加独立的正偶补边发放，补率正是 $1-\operatorname{sech}\beta_c$。写 $w(z)=P(z\in C)$、$g_z=G(0,z)$。给确定的非负有限站权 $a$，先在实集 $C$ 上以 $a$ 作试探测度，再用 (6) 和双真空三访，得
$$
  \left(\sum_z a_z w(z)\right)^2
   \le C'\sum_{u,v}a_u g_u\,G(u,v)^2\,g_v a_v.                     \tag{7}
$$
左端是普通单根几何的一矩。证明时先逐报告用 $(\sum_{u\in C}a_u)^2\le\operatorname{Cap}_G(C)\sum_{u,v\in C}a_uG(u,v)a_v$，再对两项用 Cauchy–Schwarz。最后以 $\Pr(u,v\in C)\le2g_uG(u,v)g_v$ 即证。此式不要求两点已知幂律。

若原场所有切向高斯，临界平方泡 $B(r)=\sum_{Q_r}g_z^2$ 发散且慢变。令 $r_j=2^j$、$S_j=Q_{2r_j}\setminus Q_{r_j}$、$b_j=\sum_{S_j}g_z^2$、$w_j=\sum_{S_j}w(z)$。有
$$
 \boxed{\displaystyle
   \sum_{j\ge1}\frac{b_j}{B(8r_j)}
                 \left(\frac{w_j}{b_j}\right)^2<\infty,\qquad
   \sum_{j=1}^{m}\frac{b_j}{B(8r_j)}
                \sim\log B(2^{m+1}) .}                               \tag{8}
$$
给 (7) 取每壳常数 $a_j$。若 $|j-k|\le2$，将平方卷积核 $G^2$ 截到 $Q_{16\max(r_j,r_k)}$，其 $\ell^2$ 算子范数至多该处的泡，以两壳 $g$ 的 $\ell^2$ 范数相乘支付余因子。若 $k\ge j+3$，两壳所有站间距至少 $r_k/2$；MMS 及内球求和给 $G(u,v)^2\le C B(8r_k)/r_k^3$。分别在两壳用 Cauchy，则双壳系数上盖为 $C 2^{-3(k-j)/2}\sqrt{b_j b_k}B(8r_k)$。除以 $\sqrt{b_jB(8r_j)b_kB(8r_k)}$ 后此核可和，因为慢变给 $B(8r_k)/B(8r_j)\le C2^{k-j}$。由对称性及 Schur 上盖，(7) 右端至多为 $C\sum_j a_j^2 b_j B(8r_j)$。只在前 $m$ 个壳取 $a_j=w_j/[b_jB(8r_j)]$ 并送 $m\to\infty$ 得 (8) 第一式。因 $b_j/B(r_j)\to0$、$B(8r_j)/B(r_j)\to1$，第二式是 $\log B$ 的增量求和。

因此按 $b_j/B(8r_j)$ 重权，在任何占总权固定份额的壳上，一色中性根若长期保住两色同簇概率的固定比例，就可排除全高斯。更准确地，对任意固定 $\epsilon>0$，所有 $w_j\ge\epsilon b_j$ 的壳的**未归一总权也有限**。若 $q(r)\asymp r^{-3/2}(\log(2+r))^\alpha$、$\alpha>0$，此总预算就是 $\sum_j(w_j/b_j)^2/(1+j)<\infty$。另一方面，精确临界的不同小根联合磁损要求原奇分量满足 $E\sum_{z\in C}B(1+|z|_\infty)=\infty$，一般振荡时亦如此。两式约束同一原奇图；前者排去与双真空同阶的那一侧，后者排去加权体量可积的那一侧。两者之间的衰减率仍有空间。[真实两小孔给单份奇图的壳下界 (6)–(8)](vacuum-root-scale-flow.md)

这份可和预算也能把远磁窗所选的一枚普通双无源根推到由两点直接指定的距离。用 $R_j=2^j$ 及[两枚镜像体窗 (3)–(6)](vacuum-root-scale-flow.md)的几何，令 $P'$ 内的 $Y$ 为单位总权磁窗，在近盒 $P$ 内按 $F_x^2=G(x,Y)^2$ 选锚，条件根仍按 $Q_C(Y)/F_x^2$ 取权。记 $\pi_j(s)$ 为根半径至多 $s$ 的概率。$\mathcal G$ 是这些盒的对面磁量 $U=G(\theta Y,Y)\ge\kappa h_{R_j}$ 的半径集，$\kappa>0$ 固定足够小。全高斯时对任意 $1\le s_j\le c_0R_j$ 都有
$$
 \sum_{j\in\mathcal G}
      \frac{J_{R_j}}{B(R_j)}\,\frac{\pi_j(s_j)^4}{B(s_j)^4}<\infty .
                                                                         \tag{9}
$$
确实在普通近锚上，小根付出的未归一磁损为 $M_{s_j}=\pi_j(s_j)E_x F_x^2\ge\pi_j(s_j)U^2$。镜面投影及一份普通奇图的删孔比较依次给 $M_{s_j}^2/U^2\le\Phi_{s_j}\le C B(s_j)^2W_\eta(R_j)/R_j^3$。好半径上因此有 $W_\eta(R_j)\ge c J_{R_j}\pi_j(s_j)^2/B(s_j)^2$。这里 $W_\eta$ 的固定宽环只盖有界多个 $S_i$，每个 $b_i\le C J_{R_j}$（将轴向上盖与原立方内球比较），$B(8r_i)\asymp B(R_j)$。故 $\sum_j W_\eta(R_j)^2/[J_{R_j}B(R_j)]$ 由 (8) 及有界重叠上盖，证 (9)。

特别选不超过 $c_0R_j$ 的最大整数 $s_j$ 使 $B(s_j)^4\le\log(e+B(R_j))$。这些真实半径趋于无穷。好尺度的总权 $\sum_{j\in\mathcal G,\ j\le n}J_{R_j}/B(R_j)\asymp\log B(R_n)$；其两侧由[选好半径时的原磁壳费用 (8)](vacuum-root-scale-flow.md#在一份齐次普通奇图上测壳质量)取得。再除以 $\log(e+B(R_j))$ 后，总权仍以 $\log\log B(R_n)$ 的量级发散，由分部求和即可。按这份新权，任意固定 $\delta>0$ 的所有 $\pi_j(s_j)\ge\delta$ 事件只有有限总权。于是沿一列实际好尺度，远窗所选根以趋一概率超过这个两点半径。在包住两盒的固定倍大立方上，原盒窗根也以固定正概率达到该半径：只留锚在 $P$、两枚源端都在 $P'$ 的非负删域磁损，即已提供 $\gtrsim R_j^6U^2\gtrsim u_{R_j}^2$ 的近锚平均量。在正对数幂下 $s_j=\exp[\Theta((\log\log R_j)^{1/(8\alpha+4)})]$。热导的逐尺度下界在某些分支更强；(9) 另限制了距离壳的整段分配，容许磁振幅振荡。

(8) 也给原最近邻**键能两点**一个独立的速率检验。写 $E_z=\sigma_z\sigma_{z+e_1}$、$H_j=\sum_{z\in S_j}\operatorname{Cov}(E_0,E_z)$。原单色简单奇圈经过这两枚实键的概率至少为 $\beta_c^2\operatorname{Cov}(E_0,E_z)$；该圈必使 $0,z$ 在同一原奇分量。因此 (8) 对 $H_j$ 替 $w_j$ 仍成立。例如正对数幂支，若沿全部充分大半径的二幂壳均有 $H_j/b_j\gtrsim1/\sqrt{\log(2+j)}$，就能闭合，因为相应和至少按 $\log\log j$ 发散。这允许实际热两点与磁腿平方的比值趋零。[两枚指定格键的原简单奇圈和键能协方差 (3a)](parallel-line-current.md#经过两枚预定真键的奇圈已有无条件的多项式下盖)

在真实无序温度也能一致地用这一上盖。令 $a=\lceil\xi_{\rm ax}(\beta)\rceil$，固定 $K$，只量 $Q_{Ka}$ 中的站。取一个固定 $p<p_{\beta_c}^*$，对足够近临界的 $\beta$，(3) 中常数一致有界。先固定 $\beta$ 再送比较点 $Ne_1$ 到无穷，MMS 与该温度的轴向正转移使 $\liminf_N G_\beta(Ne_1,u)/G_\beta(Ne_1,0)\ge e^{-3K-O(1/a)}$，上极限至多 $e^{K+O(1/a)}$，于 $u\in Q_{Ka}$ 一致。故 (6) 的有限窗版本有只依赖 $K,p$ 的上盖。在 (7) 的原奇分量情形，把右端所有暖磁腿由 $G_c$ 上盖，即得
$$
  \sup_{\beta\uparrow\beta_c}
    \sum_{j:\,2r_j\le K a}
       \frac{\big[\sum_{z\in S_j}\operatorname{Cov}_\beta(E_0,E_z)\big]^2}
            {b_j B(8r_j)} <\infty                                    \tag{10}
$$
于全高斯反设；上确界取充分近临界的无序侧。分母两项仍是同一临界温度的可测两点，分子是在所选单一暖温度测取的全部相应壳。这里没有把每壳最有利的不同温度交换进和式。
