# 从半壳温度的一枚自由簇接回临界余图

设 $H$ 为[半壳温度与双窗](free-cluster-cut.md)使用的真实有限自由盒。$A,B$ 是相隔 $cR$ 的固定比例小体窗，以下写指标权；其格点数均为 $\asymp R^3$。$u_R=\chi_R(\beta_c)$，$h=u_R/R^3$，$V\asymp R^3u_R$。用 $G_J(X,Y)$ 表示图 $J$、所示温度的两点对两个非负权的求和。记 $C_\beta=G_{H,\beta}(A,B)$，在整个 $[\beta_0,\beta_c]$ 有 $cV\le C_\beta\le CV$，并且 $s u_R\to\infty$，$s=\beta_c-\beta_0$。用 $a_C,b_C$ 表普通物理 FK 簇在两窗中的质量，$Z=\sum_C a_C b_C$。给定温度，先取格点 $x\in A,y\in B$ 及整图，联合权为 $\mathbf1_{x\leftrightarrow y}\,d\phi_\beta/C_\beta$（两端用计数测度）。记 $C=C_x=C_y$，以 $\widehat E_\beta$ 表该带根期望。给定簇顶点集，$x,y$ 在相应窗内簇迹上独立均匀，补图 $H-C$ 是同温自由 FK。

若在临界有固定概率出现 $a_C,b_C\ge c\sqrt V$，即可接回原稿的双侧命中节点；这个条件单独尚未证明 Binder 正常数。以下反设每个固定的这样的质量门槛的临界概率都趋零。令 $S_4=\sum_C(a_Cb_C)^2$，则所有温度一致有 $E S_4=o(V^2)$，$\operatorname{Var}Z\le ES_4$。宽窗 $f\ge A+B$ 的 $X=\sum_C f(C)^2$ 及 $Z$ 在 $V$ 单位有一致的固定矩上盖。这些都由原稿 (6) 的单调性及 ES 颜色的 Lebowitz 界给出。

## 实温度积分在典型标签周围留下空隙

给定一枚已揭跨窗簇，记
$$
 U_B(C)=\sum_{v\in C,\ z\notin C:\,v\sim z}G_{H-C,\beta}(z,B).
$$
零势点按零计。$U_A$ 同理。这是一次额外开边可接入的剩余磁质量，保留原邻键的重数。存在与尺度无关的常数使
$$
 \partial_\beta C_\beta\ \ge c C_\beta\,\widehat E_\beta\left[U_B(C)/b_C+U_A(C)/a_C\right].      \tag{1}
$$
为证，对每条边 $e$ 分解 $\operatorname{Cov}(Z,\omega_e)$。给定其余边，条件协方差是 $r_e(1-r_e)\Delta_e Z$。另一个协方差在 $E(Z\mid\omega_{\ne e})$ 与 $r_e$ 之间非负，因为两者都是递增量，而 FK 的边际满足 FKG。条件开率 $r_e$ 在此温区离开零和一。若 $e$ 两端分别属不同物理簇 $i,j$，打开后 $\Delta_e Z=a_ib_j+a_jb_i$。在原图只数已闭的不同簇间键仍是下界。乘上 FK 参数的实际对数赔率导数，求和。保留第一头已经双侧的 $i$，揭出整个 $i$ 后，另一头在 $B$ 上的期望质量正是余图磁势。两窗互换再取半即得 (1)。

从 $\beta_0$ 至 $\beta_c$ 积分 (1) 的对数导数，令 $\overline E$ 先均匀选实际逆温再取该温度的上述带根律。则
$$
 \overline E\,[U_B(C)/(b_Cu_R)+U_A(C)/(a_Cu_R)]\le C/(s u_R).
$$
更进一步，把 $C$ 内的余图磁势延为零，在距宿主边界 $\gg r$ 的窗口有
$$
 \overline E\,\max_{|z-y|_\infty\le r}\frac{G_{H-C,\beta}(z,B)}{u_R}
       \le \frac{C(2r+1)^3(\tanh\beta_0)^{-3r}}{s u_R}.             \tag{2}
$$
对 $z\notin C$ 取一条 $y$ 至 $z$ 的最短格路。记 $v$ 为其最后一个 $C$ 站、$v'$ 为下一站。GKS 沿仍在余图的路段给 $G_{H-C}(v',B)\ge(\tanh\beta_0)^{3r}G_{H-C}(z,B)$。给定 $C$ 在 $b_C$ 个 $y$ 之间平均，每条外沿键只可能服务 $v$ 周围半径 $r$ 内的 $y$。这同时上盖球内最大值。取 $r=\lfloor c_1\log(su_R)\rfloor\to\infty$，$c_1>0$ 足够小，则 (2) 趋零。这个标签是均匀温度下按真正的已连 $AB$ 对取得。若在一段正比例温度上，能以正概率在该标签球中找到余磁势仍为 $\epsilon u_R$ 的一点，则 (1) 的总热增量已不够支付；因而任何可行的几何合并必须考虑这种局部遮挡。

反设无大簇时，上述局部遮挡和宏观剩余同时出现。给定 $C$ 后余图自由，故
$$
 \widehat E_\beta[G_{H-C,\beta}(A,B)]
     =\frac{E_\beta[Z^2-S_4]}{C_\beta},\qquad
 \widehat E_\beta[C_\beta-G_{H-C,\beta}(A,B)]=o(V).                 \tag{3}
$$
后一式也用 $G_{H-C}\le G_H$。宽磁窗亦有 $\widehat E[V_H(f)-V_{H-C}(f)]=o(V)$，因为 $E[ZX]\ge E Z E X$，而同一簇的重复项满足 $E\sum a_Cb_C f(C)^2\le E[(\max a_Cb_C)X]=o(V^2)$。选 $f$ 覆盖整个平台及 $B$，其方差损失上盖 $\sum_{z\in B}[G_H(z,B)-G_{H-C}(z,B)]$。在平台内部原热磁势有 $c u_R$ 下盖。因此多数普通体积站仍读到宏观磁势，实际带根标签周围增长的球却读不到。这项区分只用同温的原热律。

## 只在第一根外沿付温差，余域直接取临界

回到 $\beta_0$。对每组固定的第一个端对 $x,y$，用同一次查询逐边探索热图的 $C_x$，读完它的全部入射键。与临界图耦合时，每次以前面各温度各自的开边收缩、闭边删除。临界的条件边界划分较大，即使两边都只读热政策指定的边也如此。令 $H_e$ 为下一边仅按热前史处理的残图，$i,j$ 是该边的端点，且 $p_b=1-e^{-2b}$。热闭边可保留下列概率的新开币，
$$
 q_e=\frac{p_c[1+G_{H_e,c}(i,j)]-p_0[1+G_{H_e,0}(i,j)]}
             {2-p_0[1+G_{H_e,0}(i,j)]}\ge(p_c-p_0)/2\asymp s.      \tag{4}
$$
这里温度下标 $0,c$ 表 $\beta_0,\beta_c$。ES 给边开率 $p_b(1+G_b)/2$，用同一个均匀数开边；在热端已闭时，另用新均匀数实现临界相对热端的额外开率。给定完整热报告，各被保留的币可用独立的均匀数按各自 $q_e$ 产生，因为这些下盖只依热前史，未来热报告也不使用临界随机数。保留币与真实临界开边作包含耦合。式 (4) 中的二点差是同一残图的正热导数积分，可以大于固定温差币。

对 $z\notin C$，令 $\lambda_z=1-\prod_{e:C\leftrightarrow z}(1-q_e)$，空积取一。各 $z$ 依这些概率独立激活，记为 $S$。完整揭露以后，未查的临界边受现有开闭形成的划分所约束，支配一份独立的 $J=H-C$ 临界自由 FK。这个步骤只在热端确有 $y\in C$ 时记权，但临界图的边际是先为每一组固定的 $x,y$ 正确生成，再对两个第一磁端求和。因此
$$
 E_c S_4\ \ge\ E_0\sum_C a_C b_C\,
 E_S\left[G_{J,c}(A,B)-G_{J-S,c}(A,B)\right].                         \tag{5}
$$
当一份余图中已连的第二对端点的簇碰 $S$，它与最初 $C$ 都在一个真的临界簇内，正是四个磁标签的事件。余图里所有未碰 $S$ 的已连点对的总期望不超过 $G_{J,c}(A,B)$，而**碰到**的期望至少为 (5) 中的差。事实上揭尽碰 $S$ 的实簇后，未揭图为自由删域，属于 $J-S$，故未碰的期望至多 $G_{J-S,c}(A,B)$。临界四磁标签事件对每组有序端点只计一次。

由 (3)，$G_{J,c}(A,B)\ge G_{J,0}(A,B)\ge cV$ 于概率趋一。式 (5) 要求这一真实临界磁权在再删随机外沿 $S$ 后仅损失 $o(V)$，其平均取于热磁根和实际币。作为无需先做删图差的检验，置 $U=G_{J,c}(\lambda,\lambda)$，$P_X=G_{J,c}(X,\lambda)$，$V_X=G_{J,c}(X,X)$，$X=A,B$。条件于热报告，被激活 $S$ 命中的余图实簇携带的 $X$ 质量期望至少为
$$
 R_X=\frac{P_X^2}{P_X+\sqrt{3V_X}\,U},                               \tag{6}
$$
分子为零时取零。事实上每一余簇的 $X$ 质量和 $\lambda$ 质量记为 $v_i,l_i$，命中率至少 $1-e^{-l_i}\ge l_i/(1+l_i)$。对所有簇及图作一次 Cauchy–Schwarz，分母为 $P_X+E\sum v_il_i^2$。最后一项由 Cauchy–Schwarz 与 ES、Lebowitz 上盖为 $\sqrt{3V_X}U$。命中的两侧质量随 $S$ 与余图开边一同递增，FKG 遂给
$$
                 E_c S_4\ \ge C_{\beta_0}\,
                   \widehat E_0[(a_C+R_A)(b_C+R_B)].                  \tag{7}
$$
这直接用四磁标签计价：先固定第一对，其所在的真临界簇含原热簇及全部被击中的余簇，再计第二对。若在有正常数概率的热报告中同时有 $U\ge c$ 且 $P_X/\sqrt{V_XU}\ge c$ 对 $A,B$ 都成立，则 (3) 的宽窗版本还保有 $V_X\asymp V$（热端每窗的原方差有正常数下盖），(6)–(7) 迫出临界双侧大簇。这里的磁角用临界删域二点，不是独立两点在全格的卷积。

所需的交叉磁势已有一个无角度的下盖。若 $X=A$ 令 $Y=C\cap B$，若 $X=B$ 令 $Y=C\cap A$，写 $Q_Y=\max_{v\in C}G_{H,0}(v,Y)$。在这几何中相距跨窗的热二点有 $c h$ 点态下盖，$|X\setminus C|\asymp R^3$ 于热磁根概率趋一。这最后一步可由 (3) 与删去一窗多数体积的方差损失得到；也可用 $\max f(C)/R^3\to0$ 及磁端加权的矩界。对 $X\setminus C$ 与 $Y$ 在 $J$ 的边界作 Simon–Lieb 切割，得到
$$
 c u_R |Y|\le G_{H,0}(X\setminus C,Y)
    \le \beta_0 Q_Y\sum_{z\sim C}^{\rm 边}G_{J,0}(X,z),\qquad
 P_X\ge c s u_R |Y|/Q_Y\ge c s u_R\longrightarrow\infty .            \tag{8}
$$
每外站至多六条入边，故 (4) 给 $\lambda_z\ge c s$ 乘该处的边数。式 (8) 同时适用两窗，仍少了 (6) 的 $\sqrt{V_XU}$ 归一。不能把两笔未归一势发散当作正磁角下界。[半壳在内窗的原磁腿](arm-scale-return.md#新高区段中保留一半壳质量的温度)

## 两个实根之间只向两端撒边

也可一开始固定两对窗端，依次探原热图上两个**不同**的已连簇 $C,D$。其未归一磁权为 $a_C b_C a_D b_D$，总期望为 $E(Z^2-S_4)\asymp V^2$。查询完两根的入射键，给每根至 $J'=H-C-D$ 的外站保留独立的下盖币 $\sigma=(p_c-p_0)/2$，中间仍可用整个临界自由余图。原两簇间的直接边可另用预留币。用边重数写 $\lambda_C(z)=\sigma n_{Cz}$，$\lambda_D(z)=\sigma n_{Dz}$，令
$$
 T=G_{J',c}(\lambda_C,\lambda_D),\quad
 U_C=G_{J',c}(\lambda_C,\lambda_C),\quad U_D=G_{J',c}(\lambda_D,\lambda_D).
$$
同一余簇同时承接两枚币就能把两热根接通。对成功币对数作二阶矩，条件于余图，各簇两端的币计数为独立 Bernoulli 和，其二阶矩至多为同均值的 Poisson 二阶矩。ES 与 Lebowitz 给出的条件后成功率下盖为
$$
 \frac{T^2}{T+3U_CU_D+\sqrt3(U_C\sqrt{U_D}+U_D\sqrt{U_C})}.          \tag{9}
$$
证明及对称列的常数可见[同簇两列的二阶矩](probe-distance.md#同块对称探针的自由并事件有双向界)。若其在上述归一四磁端报告中的平均有正下界，四枚端点在普通临界 FK 同簇的权就达 $cV^2$。

还可把中间传播同本来的宽窗传播作确定比较。取 $X\subset C\cap A,Y\subset D\cap B$，$Q_X=\max_{u\in C}G_{H,0}(u,X)$，$Q_Y$ 对 $D$ 同义，$n_{CD}$ 为两者间的直接边数。先从 $Y$ 向 $X$ 在 $H-C$ 作 Simon–Lieb 切割；其外端若已在 $D$ 即为直接边，否则再从外端向 $Y$ 在 $J'$ 切割。恢复两端源图及将 $J'$ 的温度升至临界均保持上盖，因而
$$
 G_{H,0}(X,Y)\le C Q_XQ_Y\,[n_{CD}+T/\sigma^2].                       \tag{10}
$$
例如在宏观窗的真跨腿下盖上，右边至少为 $c h|X|\,|Y|$。这一比较在不同簇间相距很多格时，仍只在两处真实端口付温差；(9) 中两次在同侧成团的费用继续需要原几何控制。

## 真能量的积分长度

对同一温度，记 $N_{\rm same}=\sum_{e=uv}\mathbf1_{u\leftrightarrow v}$，$\mathcal E=\sum_{e=uv}\sigma_u\sigma_v$，取宿主全部原边。对 $\operatorname{Cov}_{\rm spin}(AB,\mathcal E)$ 给定 FK 图抛公平色，得到
$$
 \partial_\beta C_\beta=D_{\rm adj}+\operatorname{Cov}_\phi(Z,N_{\rm same}),\qquad
 D_{\rm adj}=E\sum_{i<j} n_{ij}(a_i b_j+a_j b_i).                    \tag{11}
$$
两端异簇时颜色的条件协方差是首项的一对交叉质量，同簇时局部能量恒为一。还有 $\operatorname{Cov}_\phi(Z,N_{\rm same})\ge(\tanh\beta)D_{\rm adj}$。具体对单边以其余边为条件，两端未通时 $\mathbf1_{u\leftrightarrow v}$ 就是本边开闭，条件协方差为 $t(1-t)(a_i b_j+a_j b_i)$，$t=\tanh\beta$。其中 $1-t$ 是本边闭后仍为不同簇的概率。两份条件均值随其余边递增，故剩项亦非负。

置 $\varepsilon_c=E_c S_4/V^2$。由 $\operatorname{Var}Z\le E_\beta S_4$、条件 Jensen 的 $\operatorname{Var}_\phi N_{\rm same}\le\operatorname{Var}_\beta\mathcal E$，(11) 给任一实际温段 $[b,c]$ 的两端比较
$$
 \varepsilon_c\ge
 \frac{c_1[(C_c-C_b)/V]^2}{[\int_b^c\sqrt{\operatorname{Var}_\beta\mathcal E}\,d\beta]^2}
 \ge\frac{c_1[(C_c-C_b)/V]^2}{(c-b)(E_c\mathcal E-E_b\mathcal E)}.    \tag{12}
$$
在固定 $O(R)$ 宿主内，Lebowitz 按原格键求和只给积分长度的粗上盖 $C_M(c-b)\sqrt{R^3\sum_{|x|\le CR}G_c(0,x)^2}$，其有界性没有证出。若真实积分长度有界且 $C_c-C_b\gtrsim V$，则 (12) 给 $E_cS_4\gtrsim V^2$，原一致矩界遂给临界双侧大簇。

半壳定义确实可以选择供 (12) 使用的窗。将无限态的非负差 $G_c(x,y)-G_0(x,y)$ 对 $x\in Q_R$、$R<|y-x|_\infty\le2R$ 求和，总量 $\gtrsim V$。用有限组边长 $\epsilon R$ 的固定小立方覆盖两端，在一对间隔 $\gtrsim R$ 的小窗内保住 $\gtrsim_\epsilon V$。取充分大的固定 $M$ 以六面镜像把此对临界端的自由盒误差压到该下界的一半；半壳温度的自由盒由同温无限自由态上盖。再在这个同一盒选择 $\beta_1\in[\beta_0,c]$ 使 $C_{\beta_1}=(C_c+C_{\beta_0})/2$，剩余增量和当前值均 $\asymp V$。有限宿主内，正包络磁方差在任一固定 $T/u_R$ 末段上的变动为 $o(V)$，由仓内热窗刚性；同段二点差逐项非负，故 $(c-\beta_1)u_R\to\infty$。这样可在新窗上同时用 (1)–(7) 和 (12)。此选择本身只给窗的积分下界；(8) 或 (10) 如需逐点热端下界，仍用各自的几何假设。[有限自由盒内的热导数与热窗](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

## 顺次查簇后的可用通道

在同温普通 FK 中按任意只看过去的政策揭出完整簇及其闭边界，可用独立种子。补图 $D_j$ 为自由律，条件 $Z$ 的鞅恰为已揭的 $\sum a_C b_C$ 加 $G_{D_j,\beta}(A,B)$。无大簇时 Doob 二阶不等式使这条鞅沿整条轨迹与 $C_\beta$ 相差 $o_P(V)$。选 $l_R\uparrow\infty$ 足够慢，使 $l_R\max_C a_C b_C=o_P(V)$。已揭贯穿簇数不超过 $l_R$ 时，即使另查许多未贯穿簇，仍一致有 $G_{D_j,\beta}(A,B)=C_\beta-o_P(V)$。剩域各格连通域 $D'$ 满足 $G_{D_j}(A,B)\le C h\sum_{D'}|A\cap D'||B\cap D'|$，故至少一个同一格连通域在两窗各占正体积分数。任一分隔 $A,B$ 的顶点截集须有 $c/h$ 个站，因为每个站能供给的原磁骨架两段权至多 $C u_R^2$。由 Menger，还有 $c/h$ 条顶点不交的可用格路。此处尚未使这些格路同时打开。

一个确定性三维构形说明，跨窗质量、磁能与大量可用格路无法单独证出独立撒边合并。取 $N=\lfloor\log R\rfloor$、$b=\lfloor R^{1/2}\rfloor$，在模 $b$ 的坐标中选间距 $\asymp b/N$ 的 $N$ 个偏移 $d_i$。第 $i$ 网由至少两个坐标距 $d_i+b\mathbb Z$ 不超过 $t=\lfloor b h^{1/4}N^{-1/4}\rfloor$ 的点组成。各网内部开足，其余站均为孤点，在能容纳窗口的固定大立方截断。可将宿主选到含外面一圈完整周期，使各窗网迹在宿主中相连。由 $u_R\gtrsim R^{3/2}$ 和红外上盖有 $\log R\ll t\ll b/N$。不同网的两组受限坐标必有一坐标相同，故不同网相距 $\gtrsim b/N$。每个固定比例内窗的每网质量为 $\asymp R^3(t/b)^2\asymp\sqrt{V/N}$。每网窗迹的均匀权亦有 $O(h)$ 的真实磁能：网点周围 $r$ 球内占数在 $r\le t$、$t\le r\le b$、$b\le r\le R$ 分别上盖于 $Cr^3,Ct^2r,C(t/b)^2r^3$。用记录的 $G(z)\le C h[R/(1+|z|)]^{3/2}$ 分壳求和再除以该网的窗质量，小尺度的额外费用至多 $C h(b/R)^{3/2}\sqrt{b/t}$。删去若干网后，仍有 $\asymp R^2$ 条直线绕过全部网，三个轴向均成立。独立撒入参数 $O(s)=o(1)$ 的边，纯新边路径的最大直径以趋一概率至多 $C\log R$，由自避路联合界。因此各网仍分离，其增厚仅为 $O(\log R)=o(t)$，最大双侧质量仍 $o(\sqrt V)$。这是几何推导的限制，没有把这些边图当作真实热样本。

均匀币的单根近场还可在原热律定价。只在固定 $O(R)$ 盒用 $\lambda_z\le C s n_{Cz}$ 时，新增 $X$ 质量的期望至多 $P_X\le C s u_R |C\cap Q_{MR+1}|$，因未删全格到 $X$ 的磁势至多 $Cu_R$。置 $\varepsilon_0=E_0S_4/V^2$。由 Cauchy–Schwarz 及 $E\sum_D|D\cap Q_{MR+1}|^2=O_M(V)$ 得 $\widehat E_0|C\cap Q_{MR+1}|\le C_M\sqrt{\varepsilon_0 V}$。若 $\varepsilon_0=o((su_R)^{-2})$，均匀前沿所能新增的期望质量在 $\sqrt V$ 单位趋零。此限定只涉及固定宏观近场的一根，未计真正增益 (4)、多根联合与超出盒的远游段。

当前无条件结果是 (2) 的典型标签邻域遮挡、(3) 及顺次揭簇的宏观余量，以及 (8) 的两笔未归一前沿响应。尚未证明实际临界剩图同时给 (7) 的正常数磁角，或所选两窗的真实能量积分长度有界。

(12) 的温度长度还可以只付真实分隔簇所能读到的那部分能量。令 $S$ 是分开两源的确定格截面，揭出全部碰 $S$ 的 FK 簇顶点集，记并集 $U$、报告 $\mathcal R_S$。$Z$ 已由这些簇决定。于是
$$
 L_S=E[N_{\rm same}\mid\mathcal R_S]
 =\#\{e:\text{两端属于同一已揭簇}\}
       +\sum_{e\subset H-U}G_{H-U,\beta}(e_-,e_+).
$$
其余域是同温自由 FK；已揭与未揭簇之间不能相连。式 (11) 的协方差可直接写作 $\operatorname{Cov}(Z,L_S)$。因此 (12) 的第一项分母还可换成
$$
           \left[\int_b^c\inf_S\sqrt{\operatorname{Var}_\beta L_S}\,d\beta\right]^2 .
$$
这是有限图中逐温选择截面，毋须把不同温度的报告拼成同一条簇史。即使全宿主的能量长度发散，若这份可见能量的积分长度有界，仍能推出双侧大簇。第一项的已揭同簇键数与第二项的余域能量可能相互补偿，未得到各自分开的统一方差界。

两根中继的宽磁方差同样已付清。对 (9) 的真实不同簇权 $a_Cb_Ca_Db_D$，总权 $E(Z^2-S_4)\asymp V^2$，删去两根后 $V_{J',0}(f)$ 相对原热方差的平均损失为 $o(V)$。事实上将余图条件期望复原到同一张热图，上式的未归一剩余方差是
$$
 E[(Z^2-S_4)X]-
 E\sum_{C\ne D} a_Cb_Ca_Db_D[f(C)^2+f(D)^2].
$$
首项中 $E[Z^2X]\ge E[Z^2]E[X]$，而 $E[S_4X]=o(V^3)$ 由矩界。重复项至多 $2E[Z(\max_C a_Cb_C)X]=o(V^3)$。由删域单调性得结论。故 (9) 的确还剩两份高容量的源窗；这个估计没有保证删域损失不会集中在它们所须使用的两个稀疏前沿上。
