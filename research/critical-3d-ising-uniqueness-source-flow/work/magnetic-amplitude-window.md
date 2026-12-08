# 每个晚截止之前的振幅峰值与临界电流换源

在原三维临界自由态，记 $q(r)=G(re_1)$、$B_r=\sum_{|x|_\infty\le r}G(x)^2$ 和 $A_r=r^{-3/2}\sum_{|x|_\infty\le r}G(x)$。固定 $0<\alpha<1$。对每个充分大 $X$，任选满足 $B_t\le(\log X)^\alpha$ 的整数 $1\le t\le X$。存在 $a_\alpha>0$，使
$$
 \inf_{t:\,B_t\le(\log X)^\alpha}
    \frac{\max_{t\le R\le X} A_R}
         {\exp\{a_\alpha\sqrt{\log\log X\,\log\log\log X}\}}
       \longrightarrow\infty \qquad(X\to\infty).                       \tag{1}
$$
最大值可只取整数宽。因 $B_t\le C t$，对任意固定 $0<b<1$，用 $t=\lfloor(\log X)^b\rfloor$ 和 $b<\alpha<1$ 即可完全去掉窗口起点的观测条件。由 $q(R)\asymp\chi_R/R^3$，同一窗口必含有一整个定比格壳，其二点至少达到 (1) 的振幅。下文采用[标记多环的原电流估计](marked-current-amplitude-peak.md)及其仓内输入。只需这一窗口的振幅上盖即可作反证，远距离场律不需预设临界幂次。

## 在给定半径段内量化磁源换端

令 $\mathbf P^{\bf xy}$ 为固定 $s$ 份独立原电流，其中 $1\le k\le s$ 份有源，各有 $x_i,y_i$ 两端，其余无源。写 $Q_n=[-n,n]^3\cap\mathbb Z^3$。给定 $\delta>0$，存在固定 $D>1$，使以下局部条件足够：对 $n\le v\le n^D$ 有 $q(\lfloor v\rfloor)\le C_*v^{-1-\delta}$。若 $E$ 读 $Q_n$ 内的边、$F$ 读 $Q_{n^D}$ 外的边，全部内端在 $Q_n$、全部外端在 $Q_{n^D}$ 外，则
$$
 \begin{split}
 |\mathbf P^{\bf xy}(E\cap F)-\mathbf P^{\bf xy}(E)\mathbf P^{\bf xy}(F)|
       &\le C(\log n)^{-1/2},\\
 \sup_{\bf y,y'} |\mathbf P^{\bf xy}(E)-\mathbf P^{\bf xy'}(E)|
       &\le C(\log n)^{-1/2}.                                          \tag{2}
 \end{split}
$$
固定份数下常数统一，可依 $\delta,C_*$。第二式亦是整个内盒所见边变量的总变差界。用仓内尚待复核的反泡结论 $q(v)\le Cv^{-1-\eta}$ 时，(2) 对每个充分大的 $n$ 都成立。(1) 只在反设窗口内使用 (2)，无需此项反泡输入。[原临界反泡上盖及证明地位](susceptibility-power-bound.md)

先说明原模型在每个充分大二幂尺度都满足 Panis 定义 5.2 的全部正则条件。由平面删键与滑动红外，$q(r)\asymp\chi_r/r^3$，故各定比半径的 $q$ 可比且 $q(Tr)\le C q(r)/T$ 对 $T\ge1$ 成立。MMS 在整环给相同的定比比较，得到 P1、P4。壳下界 $\chi_{2r}-\chi_r\ge c r^3q(6r)\ge c'\chi_r$ 给 P3。原加性梯度为 $|\nabla G(x)|\le C q(\lfloor |x|_\infty/8\rfloor)/|x|_\infty$，除以 $G(x)\ge q(|x|_1)$ 即给相对梯度。对近邻点逐步连线、对较远的同环点直接用 P1，得到 P2。特别在所有充分远外端，Panis (5.3) 的许可转换点是整个环。这里只用临界温度，正则常数一律固定。[原平面分离及滑动红外](separator-scale-rigidity.md) · [Panis，定义 5.2、引理 5.4](https://arxiv.org/html/2406.15243v2#S5)

对原论文 (5.10)–(5.25) 的换源同时用三个原电流估计。令 $n<r<m<M<P<N=n^D$ 为 $n$ 的固定幂，依次充分分开。内外源的转换点 $u$ 位于 $m$ 到 $M$ 之间。

* 对任一删边子图的单真空电流，从 $\partial Q_v$ 穿至 $\partial Q_w$（$w\ge4v$）的概率至多 $C v^2 w^2 q(\lfloor w/2\rfloor)^2$。在同一删图加一份独立真空只增大接通，双真空两点恰为该图自旋二点的平方，再用 GKS 与两层边界求和。条件于一条有序骨架后的余图真空同样适用。取整边界只多用一层。
* 在 $uy$ 长源中，骨架从 $u$ 到达 $\partial Q_r$ 的概率由链式不等式上盖为 $C r^2/m$，远腿比由上述全尺度相对梯度支付。余图穿 $n,r$ 的费用用前一项。$\varnothing$ 穿 $n,m$ 及 $M,N$ 亦已支付。
* 在 $xu$ 短源中，骨架到达 $\partial Q_P$ 的概率至多
$$
   \sum_{v\in\partial Q_P}G(v-x)G(v-u)/G(x-u)
       \le C M^2 P^2 q(\lfloor P/2\rfloor)^2 .
$$
分母使用无条件折叠下界 $G(x-u)\ge c(1+M)^{-2}$。若骨架没有到达 $P$，其全部查询边都留在 $Q_{P+1}$；此时整张有源图穿 $M,N$，必须由条件真空余图从 $\partial Q_{P+2}$ 穿至 $\partial Q_N$，概率至多 $C P^2N^2q(\lfloor N/2\rfloor)^2$。先逐骨架比较再积分，不在同一有源图中硬套真空平方公式。[骨架的链式上界及分解，Panis 式 (5.13)–(5.16)](https://arxiv.org/html/2406.15243v2#S5) · [双真空开关](https://arxiv.org/html/1912.07973v4#S2)

例如先取 $r=n^H,m=r^H,M=m^4,P=M^H,N=P^H$，以固定 $H>10+10/\delta$ 使每段误差为 $O(n^{-1})$。所调用的 $q(\lfloor w/2\rfloor)$ 的半径均在 $[n,n^D]$ 内。$[m,M/2]$ 有 $c\log n$ 个定比间隔的正则环。引理 5.4 给换源集中误差 $C/\sqrt{\log n}$。因此 (5.28) 的乘积分解只付同量级误差。所有外端都有完整许可环，转换权与仅依内端及转换点的同一概率权在总变差中相差 $O(M/N)$，正是 (5.30)–(5.32) 的相对梯度比较。对两个外端表各取 $F=\Omega$ 即得 (2) 第二式。最后为使转换点本身也能用作这一比较的外端，先在半径 $n$ 内作上述实验，再取内半径 $n^{D}$ 作第二套转换，令最终的外箱为 $n^{D^2}$。第二套转换点均在第一套的外箱之外。对 $E$ 的换端比较与第二套分解相乘，并令 $E=\Omega$ 识别 $F$ 的原边际，即得 (2) 第一式。提高表述中的 $D$ 到这个固定幂，第二套所用各半径仍在所假设的二点控制区内。[原论文的远端权与内外事件独立误差，式 (5.26)–(5.34)](https://arxiv.org/html/2406.15243v2#S5)

## 在同一原格的有限窗口中迫出峰值

若 (1) 失败，沿一列 $X\to\infty$，在相应全部 $t\le R\le X$ 上有 $A_R\le C_0 e^{a\sqrt{J\log J}}$，其中 $J=\log\log X$、$a=a_\alpha$ 待固定。选 $\alpha<h_0<h_1<1$。对 $h_0 J\le s\le h_1 J$，$m_s=\lfloor\exp(\exp s)\rfloor$，有
$$
 s-O(1)\le \log B_{m_s}\le s+2a\sqrt{J\log J}+O(1).                  \tag{3}
$$
因为 $B_t\ge c\log t$，有 $\log t\le C(\log X)^\alpha$，故 $t<m_s$。头段 $B_t\le(\log X)^\alpha=o(e^s)$；其后逐壳应用此窗口的振幅上盖得到 (3)。下盖沿用临界 $G(x)\ge c|x|^{-3/2}$。

在 $[h_0J,h_1J]$ 选双对数长度 $8a\sqrt{J\log J}$ 的环段，以固定间隔容纳保护层和换源。每段及其全部保护、换源半径在
$$
   \exp\{c(\log X)^{h_0}\}\le v\le\exp\{C(\log X)^{h_1}\}.
$$
由 $q(v)\le C A_v v^{-3/2}$ 和窗口上盖，在上段各个所需半径统一有 $q(v)\le v^{-5/4}$。因此可用 (2) 取 $\delta=1/4$。对极远外源或真正的全格树图，外源比仍用全尺度相对梯度，四腿求和用滑动红外。其它原格概率均在已控制的半径上估计。取独立标记强度 $\lambda=e^{-h_0J/2}$；每个原电流中间环有 $B_{m_s}\ge c e^{h_0J}$，加权方差所得的真实访问足以命中标记。按[标记环及四源切换，式 (3)–(7)](marked-current-amplitude-peak.md)逐步计算，混合误差为 $Ce^{-c_{h_0}J}$，环的总数至少 $c_\alpha J/(a\sqrt{J\log J})$。故对每一枚 $X^{1/2}\le R\le X$ 的单位方差窗，
$$
 d_R\le CR^{-1}+ C A_R^2\exp[-(c_\alpha/a)\sqrt{J\log J}].            \tag{4}
$$
分离截止 $\lfloor\sqrt R\rfloor$ 远大于上列所有保护与换源半径。式 (4) 在每个反设窗口内同时成立，常数独立于 $t,X$。

选择小的 $a_\alpha>0$ 使 $(N+2)a_\alpha^2<c_\alpha$，其中 $N$ 是[固定窗 Binder 判据](binder-amplitude-rigidity.md)的指数。由 (4)，任何在这些窗口末段抽取的整数宽度列都满足该判据，故 $V_{2R}/V_R\to2^5$，且在末段对整数 $R$ 一致。沿 $X^{1/2}\le R\le X$ 中连续的二幂宽度相乘，首末方差的对数之差除以其半径对数之差趋于 $5$。另一方面首末均有 $V_R\asymp R^{9/2}A_R$、$c\le A_R\le C_0 e^{a_\alpha\sqrt{J\log J}}$，同一比值趋于 $9/2$。矛盾即证 (1)。这段选择排除了长窗口内全程振幅过小的原尺度轨道，尚容许相邻峰值之间的磁源形状漂移。

## 许多磁宽合计的平方振幅

同一选择法还给出平方泡的峰值。对任意 $0<b<1$，存在 $a_b>0$ 使
$$
 \frac{\displaystyle\max_{\exp((\log X)^b)\le r\le X}
                      B_r/\log r}
      {\exp\{a_b\sqrt{\log\log X\,\log\log\log X}\}}
                    \longrightarrow\infty .                           \tag{5}
$$
$B_r/\log r$ 与直到 $r$ 的二幂壳振幅平方 $A_{2^j}^2$ 的平均可比。由 $G(x)\asymp\chi_R/R^3$ 于定比格壳，将 $R\le |x|_\infty<2R$ 上的平方求和即得。因而 (5) 另外约束整段尺度积累的质量。

令 $\Phi=\sqrt{J\log J}$，反设在一列窗口有 $B_r\le C_0\log r\,e^{a\Phi}$ 于所列全部 $r$。取 $b<h_0<h_1<1$。在所有中间环直接有 (3)，其上界的 $2a$ 可换为 $a$。所需保护半径上 $q(v)\le C v^{-3/2}\sqrt{B_v}\le v^{-5/4}$，因为 $v$ 至少为 $\exp(c(\log X)^{h_0})$，且由 MMS 或盒质量 Cauchy–Schwarz 有 $A_v\le C\sqrt{B_v}$。因此仍得 (4)，其中 $c_\alpha$ 改为 $c_b$。

在 $\sqrt X\le R=2^j\le X/2$ 求和，有 $\sum_j A_R^2\le C B_X\le C\log X\,e^{a\Phi}$，而项数与 $\log X$ 可比。故 $A_R>e^{a\Phi}$ 的宽度比例至多 $Ce^{-a\Phi}$。在其余宽度，(4) 及 $(N+2)a^2<c_b$ 使 $(2+A_R)^Nd_R$ 一致趋零，所有这些宽度的 $\log_2(V_{2R}/V_R)$ 一致趋于 $5$。少数例外层的单步对数比有模型常数上盖和下盖，由 $V_R\asymp R^3\chi_R$ 及定倍磁化率比较得到。因此整个末段的平均方差斜率亦趋于 $5$。但两端均有 $c\le A_R\le C\sqrt{B_R}=R^{o(1)}$，方差斜率趋于 $9/2$。这证得 (5)，容许不同窗口的平方泡增长集中在不同半径。
