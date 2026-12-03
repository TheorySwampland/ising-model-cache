# 用同温的第二次热插入读取 FK 必经键

在三维曲率记录的真实温度 $\beta$ 和真实热源分量 $K$ 上，独立抽取辅助磁窗的第二次热插入。将第二次插入中的无源电流换成一次独立 Bernoulli 补边，可以精确读出辅助 FK 磁连接的必经键。分离成功率的变化和一份报告中必经键被重复命中的次数，都有明确权重。另有一种读数保留两份热响应在同一张逐步揭示的图上，其平方和在全高斯反设下趋零。这两种读数均可限制在上游已选的同一远壳。[热插入定义、磁方差匹配与长壳 (1)–(5)](thermal-component-matching.md) · [温度、端点与自身方差 (16)–(17)](bond-magnetic-transfer.md)

## 一枚实键的两种补全

先在任意有限连通自由图 $H$ 上固定两枚辅助磁端 $x,y$ 和一条实键 $e=uv$。写 $J_e>0$、$v_e=e^{2J_e}-1$、$p_e=1-e^{-2J_e}$。以 $\phi$ 表示零场 $q=2$ 的自由 FK 律，$G(S)=\langle\sigma_S\rangle$，$S=\{x\}\triangle\{y\}\triangle\{u\}\triangle\{v\}$。取一份 $S$ 源整数电流 $n$，仍保留各端标记。给定 $n$，有两种相互独立于 $n$ 的补全，

* 加一份同图同温无源电流 $m$，令 $s_0(n)=\Pr(u\nleftrightarrow v\text{ 于 }n+m\mid n)$。
* 每键 $j$ 独立以 $1-e^{-J_j}$ 打开，开边集记为 $B$，令 $s_B(n)=\Pr(u\nleftrightarrow v\text{ 于 }\widehat n\cup B\mid n)$，其中 $\widehat n$ 是 $n$ 的正支撑。

令 $d\tau_{xy;e}(n)=G(S)s_0(n)\,dP^S_H(n)$。在真实热插入的两条分离分量中，交换含第二对源的完整分量上的颜色，即可先把四源放到同一色，再忘掉另一份无源电流。这给出 $\tau$，总质量恰为 $\partial_{J_e}G(x,y)$。如果还要保留该次热记录的分量，就在 $n$ 给定后保留条件于分离的 $m$。在 $\tau$ 的支撑上有 $s_0(n)>0$。

对完整 FK 图的任意有界非负函数 $g$，记 $\omega^+=(\widehat n\cup B)\cup\{e\}$。以 $\mathrm{Piv}_{xy}(\omega)$ 表删除整键即打断 $\omega$ 中全部 $xy$ 开路的开键集合，原两端未连时取空集。则

$$
 \phi\!\left[\mathbf 1_{\{e\in\mathrm{Piv}_{xy}(\omega)\}}g(\omega)\right]
  =\frac{v_e}{2}\int
       \frac{E_B[\mathbf 1_{\{u\nleftrightarrow v\text{ 于 }\widehat n\cup B\}}
                    g(\omega^+)\mid n]}{s_0(n)}\,d\tau_{xy;e}(n).       \tag{1}
$$

证明可直接按奇偶子图求和。$G(S)$ 乘 $S$ 源电流加上述补边的律，等于限制到每个 FK 分量均含偶数枚 $S$ 标签的未归一 $\phi$。在该事件且 $u\nleftrightarrow v$ 时，$e$ 必闭，$x,y$ 分别与 $u,v$ 的一个交叉配对相连。打开 $e$ 合并两个分量，权比恰为 $v_e/2$，此时 $e$ 是 $xy$ 的必经键。反过来闭合每一份这样的开桥，恢复唯一的原记录。$u,v$ 已在 $n$ 中相通时两种分离率都为零，有限图中其余 $n$ 均有 $s_0(n)>0$。这给 (1)，也包括 $x=y$ 时两边同为零以及一枚外端恰落在实键端点的情形。[带任意偶源集的电流–FK 耦合，命题 2.6](https://arxiv.org/html/2406.15243v2#S2.SS2)

作为核对，$\partial_{J_e}\log G(x,y)$ 乘 $\sinh J_e\cosh J_e$ 等于 $xy$ 源加真空中真实正支撑桥的概率。若 $\phi^{xy}=\phi(\cdot\mid x\leftrightarrow y)$，$\mathcal C_e$ 表 $e$ 在某条 FK 开圈上，则该桥概率还等于

$$
        \phi^{xy}(e\in\mathrm{Piv}_{xy})
       +\tfrac12\big[\phi^{xy}(\mathcal C_e)-\phi(\mathcal C_e)\big].  \tag{2}
$$

确实，按 $\log\tanh J_e$ 求磁腿对数导数，所得是 $xy$ 奇边图与无源奇边图在 $e$ 的占率差。前者可先取 $\phi^{xy}$，再在开放图上均匀抽取边界为 $xy$ 的模二子图。开圈上的任一键有一半概率为奇，图桥仅在它分隔 $x,y$ 时必为奇。无源子图中所有桥均偶。相减即得 (2)。圈事件递增，FK 正关联使方括号非负。取 $g=1$ 时，(1) 明确给出两种桥之间需要的补全比例。[原双电流的实键热导数](../../critical-3d-ising-lorentzian/work/magnetic-current-bridge.md) · [真空奇边与 FK 的耦合](https://arxiv.org/abs/1511.05524)

## 热记录击中第二条磁连接

现在固定第一份热记录给出的 $\beta,K$ 及上游任一移动宽磁源 $f$，$V=G_\beta(f,f)$。在完整图上独立按 $f_xf_yG(x,y)/V$ 取 $x,y$，再按 $\phi^{xy}$ 取 $\omega$。置 $E(K)=\{e:e\cap K\ne\varnothing\}$，$N_K(\omega;x,y)=|E(K)\cap\mathrm{Piv}_{xy}(\omega)|$。每个被计键至少有一个端点在 $K$，任何原有 $xy$ 开路都经过这个端点。对每个已命中键分摊 $1/N_K$，(1) 精确给

$$
 \begin{split}
 H_{\rm FK}(K,\beta)&:=\Pr_f^{\rm conn}(N_K>0\mid K,\beta)\\
 &=\frac1V\sum_{e\in E(K)}\frac{v_e}{2}
   \sum_{x,y} f_xf_y\int
      \frac{E_B[\mathbf1_{\rm sep}/N_K(\omega^+;x,y)\mid n]}
           {s_0(n)}\,d\tau^\beta_{xy;e}(n).
 \end{split}                                                        \tag{3}
$$

在分离事件外被积随机量取零。也可预定 $E(K)$ 的键序，把分离事件上的 $1/N_K$ 换为 $e$ 是第一个被命中键的指示，一样得到 (3)。式中两份热插入仅共享真实温度和第一份给定的磁窗位置。第二次在未删的原图计算，第一份热记录没有重新抽取。特别，若在 $\mathbb Q_R$ 上，(3) 右边位于 $s_B(n)/s_0(n)\ge\eta$ 且补边分离后 $N_K\le L$ 的部分有固定热权份额，就得到固定原磁窗的缺口。准确地，在不含补边比和 $1/N_K$ 的正测度

$$
 d\Pi_R=d\mathbb Q_R(K,\beta)\,
   \frac{v_e f_xf_y}{2V}\,\mathbf1_{\{e\in E(K)\}}\,d\tau^\beta_{xy;e}(n)
$$

上，若某集合的 $\Pi_R$ 质量至少 $b>0$，其上 $s_B/s_0\ge\eta$，且给定 $n$ 并条件于补边分离有 $\Pr_B(N_K\le L)\ge\zeta$，则 $E_{\mathbb Q_R}H_{\rm FK}\ge b\eta\zeta/L$。这里 $\Pi_R$ 是未归一测度。反之，原全高斯假设的 (16) 及原 FK 删域比较使 (3) 的**全部非负积分**为 $o(1)$。可把 $\mathbb Q_R$ 限于上游任一固定 $M$ 的指定长壳，条件期望仍趋零，因为该壳在同列有正概率下界。[同一热记录的 FK 删域下界 (5)](thermal-component-matching.md#在指定远壳保住热电流的正概率)

第一份热记录也可以从一份普通源加真空的实桥直接生成。对原外端 $a,b$ 按 $w_R(b-a)G_\beta(a,b)$ 取磁腿，给 $ab,0$ 总图中的每根实桥 $e$ 一份 $1/(\sinh J_e\cosh J_e)$ 的权，积分原温带再归一。除去所选桥上的全部单位并交换其中一个完整分量的两色，得到原来的 $\mathbb Q_R$，桥两端所在两岸的并 $K$ 正好是切桥前的整个源分量。此描述量出了热钟对普通源簇的桥数偏置。[实桥的两岸分解，式 (1)](../../critical-3d-ising-lorentzian/work/second-current-bridge.md)

## 同一张揭示图上的两份热响应

另取普通零场 FK 来揭示 $E(K)$ 上的全部开闭。仍固定 $\beta,K,f$，记 $M=\sum_x f_x\sigma_x$，$\rho_K=[V-V_{H\setminus K}(f)]/V$。令 $\mathcal A_K$ 为这些键的报告，$Z=E[M^2\mid\mathcal A_K]/V$。任一报告都满足

$$
          Z\ge 1-\rho_K,\quad EZ=1,\qquad
          \operatorname{Var} Z\le C\rho_K\log(e/\rho_K).             \tag{4}
$$

因为报告上的 FK 条件图由开键收缩、闭键删除而成，条件磁方差是该图按原权求和的方差。对于非负 $f$，把这些键全部关闭的方差为所有报告的下界，且至少为 $V_{H\setminus K}(f)$。从而 $E|Z-1|\le2\rho_K$。原 Ising 磁化的 Gaussian 偶矩上盖及条件 Jensen 给 $EZ^m\le E M^{2m}/V^m\le(2m-1)!!$。在 $T=C_1\log(e/\rho_K)$ 处截去由此得到的指数尾，留下的平方至多 $C T|Z-1|$，得 (4)，$\rho_K=0$ 时由前两式直接取得。还有一个不付对数的结论。先按磁腿抽 $x,y$ 再按已连 FK 取图，忘掉外端后，其在 $\mathcal A_K$ 上相对普通 FK 的密度就是 $Z$。因而这两份完整键报告的总变差至多 $\rho_K$。

按任意只依赖 $K,\beta$ 及此前报告的次序，实际查询 $E(K)$ 的每根键。令 $H_{j-1}$ 为第 $j$ 次查询前的条件图，$q_j$ 为该键 $e_j$ 的条件开率，$f^{(j-1)}$ 为收缩后合并的源权。则有

$$
 E_{\phi_\beta}\sum_j
  \frac{p_{e_j}^{\,2}\,[\partial_{J_{e_j}}V_{H_{j-1}}(f^{(j-1)})]^2}
       {4q_j(1-q_j)V^2}
       =\operatorname{Var}Z.                                       \tag{5}
$$

这是条件磁方差鞅的可预测二次变差。给定自旋，$e=uv$ 的开率为 $p_e(1+\sigma_u\sigma_v)/2$，所以本键与 $M^2$ 的条件协方差为 $p_e\partial_{J_e}V_{H_{j-1}}/2$，一个二值报告的方差贡献由此得出。收缩后自环的热导数取零。每一项的热导数平方均可由**同一张条件图**中两份独立的未归一分离热电流测度表示。[普通 FK 的逐键磁矩鞅及热协方差](../../critical-3d-ising-lorentzian/work/current-block-contraction.md)

因此在 $p_*=3/2$ 的同一曲率尺度，全高斯反设使 (5) 的 $\mathbb Q_R$ 平均为 $o(1)$，亦可在前述任一固定长壳内条件化。数量上至多为 $C\bar\rho_R\log(e/\bar\rho_R)$，$\bar\rho_R=E_{\mathbb Q_R}\rho_K$。此费用与键数无关，且总和没有异号项。热响应若只在条件图上累积成正的归一平方和，也已与 (16) 矛盾。每个 $R$ 可先在有限自由图运算，再取自由耗尽。原温带的端点严格亚临界，固定源记录的分量有限，可先截断于有限探测盒并用 (4) 的一致矩界传递。

这也同时控制全部中间的磁方差。令 $Z_j=V_{H_j}(f^{(j)})/V$，则 $Z_j-1+\rho_K$ 是起值 $\rho_K$ 的非负鞅，故

$$
 \Pr_{\phi_\beta}\{\sup_j (Z_j-1)>\epsilon\mid K,\beta\}
        \le\frac{\rho_K}{\epsilon+\rho_K},\qquad \inf_j Z_j\ge1-\rho_K. \tag{5a}
$$

适应选择查看哪根接触键也服从此界。改在已连磁腿 FK 的报告上检查同一事件，(4) 后的总变差界只增加 $\rho_K$。

## 原立方内补全比例可以指数小

给定同一温带中一枚实际 $\beta>0$ 及足够大的三维自由立方。选一条长 $L$ 的坐标格段 $U$，用一个宽度有界的连通格点集 $W$ 包含其全部外邻点并避开 $U$。例如取格段周围一格厚的侧面及两个端盖，再沿其一侧延长 $O(L)$ 格。选相邻的 $u\in U,v\in W$，$x\in U,y\in W$，使两条磁腿均可延伸 $\asymp L$，且 $|x-y|_\infty\asymp L$。给 $U,W$ 各取一棵生成树，在各自的 $xu,vy$ 路上放一单位，树上其余键各放两单位，其余全空。这是合法的 $S$ 源电流 $n$，两岸已各自连通。取本次配对真空全空是合法的分离记录，$K=U\cup W$ 只有 $O(L)$ 站。

记 $N=|\partial_E U|\asymp L$。每根边界键都将 $U$ 直接接到 $W$，从外部通往 $U$ 也必须穿过这些键。于是对固定上述 $n$，

$$
   s_B(n)=e^{-\beta N},\qquad
   s_0(n)=Z^0_{H-\partial_E U}/Z^0_H,\qquad
   \frac{s_B(n)}{s_0(n)}
       \le\left[e^{-\beta}\cosh\beta\,(1+\tanh\beta\,g_*)\right]^N. \tag{6}
$$

这里 $Z^0$ 是无源整数电流的配分，恢复一根被删键时其比为 $\cosh\beta(1+\tanh\beta\,G_{\rm 删前}(i,j))$，其中二点在尚未恢复该键的图上取值。可用 $g_*=\tanh(6\beta_c)<1$ 一致上盖，给定除 $i$ 以外的全部自旋即可。因为 $\cosh\beta(1+\tanh\beta)=e^\beta$，括号严格小于一，在趋于 $\beta_c>0$ 的温带中统一小于一。

还可取 $L\asymp_M R$ 使位移落在原指定的长壳。对于两端附近任一固定非负宽源，按上述具体记录删除 $K$ 的相对方差损失至多 $C_M R\,u_R/R^3=R^{-1/2+o(1)}$，在每份本温度方差与 $R^3 m_\beta$ 可比的原盒中成立。确实，对确定 $K$，删图磁腿损失由原有序骨架命中 $K$ 的概率上盖，再对源加真空作一访并集界，至多 $\sum_{z\in K}(G_\beta f_R)(z)^2/V_\beta(f_R)$。原温带上 $\|G_\beta f_R\|_\infty\le C m_\beta$，且 $m_\beta\le C u_R$。[删域与真骨架命中](../../critical-3d-ising-lorentzian/work/first-backbone-meeting.md) · [本温度宽窗范数](bond-magnetic-transfer.md#位移偏置与同一对分量的删除)

因此宏观分离与小磁方差损失可以同时发生在点态补全比很小的合法原记录上。这个构造没有估算这种记录在 $\mathbb Q_R$ 下的总概率。要在原模型得到正下界，仍需在共同温带控制 (3) 的分离留存及必经键重数，或直接从真实几何给 (5) 一个正的归一贡献。
