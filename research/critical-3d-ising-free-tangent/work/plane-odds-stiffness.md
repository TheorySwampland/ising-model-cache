# 积掉两个半空间后平面有效作用的二点增量

取三维最近邻各向同性 Ising 的临界零场无限自由态。把第三轴的零层 $B$ 完整保留，其余自旋积分掉。边际层作用含有多体相互作用。条件于 $B$ 内除 $u,v$ 外的全部自旋，以剩下的两自旋条件优势比定义实际的条件耦合
$$
 J_{uv}(\eta)=\frac14\log\frac{\pi_{++}\pi_{--}}
                                      {\pi_{+-}\pi_{-+}},\qquad u\ne v .
$$
这给出重整化作用在确定边界构型上的混合差分。以下推导其原态平均值、平方预算及对应的自旋翻转比较。

## 半空间响应的精确权重

先用镜面对称的有限自由图，中层横键完整保留。上半的边界第一层站点 $u^+=(u,1)$ 接受外场 $\beta_c\eta_u$。记除此以外均为原上半图耦合的配分函数为 $Z_+(h)$。平面自旋律正比于
$$
 \exp\!\left(\beta_c\sum_{\langle uv\rangle\subset B}\eta_u\eta_v\right)
 Z_+(\beta_c\eta)^2 .
$$
若 $h(\xi,\zeta)$ 在 $u^+,v^+$ 上取 $\xi,\zeta$，其余场保持不变，取两次有限差得到
$$
 J_{uv}=\beta_c\boldsymbol 1_{u\sim v}
 +\tfrac12\int_{-\beta_c}^{\beta_c}\!\int_{-\beta_c}^{\beta_c}
       \operatorname{Cov}_{+,h(\xi,\zeta)}
           (\sigma_{u^+},\sigma_{v^+})\,d\xi\,d\zeta .              \tag{1}
$$
FKG 使后一项逐构型非负。只改变被测试两点的场 $s,t$ 时，原来的 $2\times2$ 自旋概率表每行、列分别乘以 $e^{s\sigma}$、$e^{t\sigma}$，再除以 $Z_{s,t}=\langle e^{s\sigma_{u^+}+t\sigma_{v^+}}\rangle$。两表行列式之比恰为 $Z_{s,t}^{-2}$；自旋协方差恰为行列式的四倍。因此 (1) 中的每个被积量与实际 $h=\beta_c\eta$ 的同一条件协方差相差至多 $e^{8\beta_c}$ 倍，反向也成立。在整层原律中平均，镜面条件独立性给出
$$
 \mathbb E J_{uv}-\beta_c\boldsymbol 1_{u\sim v}
 \asymp_{\beta_c} G((u-v,0))-G((u-v,2))
 \le \frac{C}{(1+d)^2}\,q(\lfloor c d\rfloor),\qquad
 d=|u-v|_\infty,\quad q(l)=G(le_1).                                  \tag{2}
$$
此处两个 $G$ 依次取位移 $(u_1-v_1,u_2-v_2,0)$ 和 $(u_1-v_1,u_2-v_2,2)$。最后一步沿横向距离较大的轴作无限格点原时间转移，用[磁谱锥与镜像差 (3a)](dipole-slab-repulsion.md)。逐构型还可用任意有号外场的协方差比较，给 $J_{uv}-\beta_c\boldsymbol1_{u\sim v}\le C_{\beta_c}q(d)$。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

为取无限格上的条件优势比，可先固定 $u,v$ 附近的层构型，再将围住它们的距离 $N$ 立方体外部边界任取。两种外部选择对点 $u$ 磁化之差，受全加和全减边界差所界；即便给定近层带符号自旋及 $v$ 的符号，Ding–Song–Sun 对背景场的影响比较再以相同自由立方体的无钉外壁磁化差为上盖。具体先删去已固定近点，保留它们对邻点的有号场，清去这些背景场后补回近点及耦合，用正场下 GKS。全加立方体的中心磁化随 $N\to\infty$ 趋零。单点给定任意其余层自旋后的两个条件概率亦均大于等于 $(1+e^{12\beta_c})^{-1}$，因全格真实单点 Gibbs 条件律有此界。对两个站点依次条件化可知，$J_{uv}$ 可由这些有限柱函数一致逼近。这样先在对称有限图写 (1)，再对实际有限图边界律耗尽，便得到无限态的平均比较 (2)；谱锥仅在耗尽后使用。[任意背景场的单点硬钉影响](https://arxiv.org/html/2107.09243v3#S1) · [临界自发磁化连续性](https://arxiv.org/abs/1311.1937)

## 穿过宏观间隙的直接条件信息

对固定的其余构型，两个二值自旋的所有条件概率均有上述有限能上下界。其条件互信息与 $J_{uv}^2$ 常数倍可比：逐个比较 $u=+$ 和 $u=-$ 时 $v=+$ 的两个 Bernoulli 参数，差与 $J_{uv}$ 常数倍可比，再对它们相对于边际参数的相对熵用二次上下界。取原态平均。在层上取相距 $\asymp R$ 的两只边长 $c_0R$ 小窗 $A,C$，使所有相关距离在固定尺度内。用 (2) 和逐构型上盖，可得
$$
 \sum_{u\in A,v\in C} I(\eta_u;\eta_v\mid\eta_{B\setminus\{u,v\}})
       \le C R^2 h_R^2,qquad h_R=\chi_R/R^3 .                      \tag{3}
$$
这里取[原增长记录 (1)](dipole-slab-repulsion.md)，各个 $q(cR)$ 至多是 $C h_R$。若 $Rh_R\to0$，(3) 趋零。左端每次只释放两枚自旋，窗口内的其他自旋也参与条件。要从 (3) 估计同时释放两座窗得到的互信息，还需支付各窗内部的集体响应。仅有各格点有限能不足以完成这一步。

## 层自旋翻转分数及零动量质量

记 $m_u=\mathbb E[\eta_u\mid\eta_{B\setminus\{u\}}]$、$s_u=\eta_u-m_u$、$\nu=\mathbb E[1-m_u^2]>0$。给定除 $u$ 外的自旋，按该位的两个取值求和给
$$
 \mathbb E[s_u\eta_v]=\nu\boldsymbol1_{u=v},\qquad
 \mathbb E[s_u s_v]=-\mathbb E[(1-m_u^2)\partial_u m_v]
                    =:-A(v-u)\quad(u\ne v),
$$
$\partial_u$ 是两个值之差除以二。在两自旋条件表中 $m_v(\eta_u)=\tanh(h+J_{uv}\eta_u)$。有限能使 $|h\pm J_{uv}|\le6\beta_c$，故 $0\le A(z)\asymp\mathbb E J_{0z}$。原红外上界 $q(d)\le C/(1+d)$ 与 (2) 使 $A$ 在二维平面绝对可和。以归一 Haar 测度计，分数场的谱密度因此连续，写成
$$
 I(k)=I(0)+\sum_{z\ne0} A(z)[1-\cos(k\cdot z)],\qquad
 I(0)=\nu-\sum_{z\ne0}A(z)\ge0 .
$$
对 $|k|\le C_0/R$，在上述 $p<2$ 的记录上有
$$
                  0\le I(k)-I(0)\le C_{C_0,p} h_R .                 \tag{4}
$$
对 $1\le d\le R$ 用 $1-\cos(k\cdot z)\le C(d/R)^2$ 和 $q(cd)\le Ch_R(R/d)^p$。在二维环上只需加 $R^{p-2}\sum_{d\le R}d^{1-p}$。对 $d>R$，滑动红外及 MMS 给 $q(cd)\le C Rh_R/d$，所以尾和至多 $Ch_R$。最近邻项 $O(R^{-2})$ 也可支付，因为这些记录上 $R^2h_R\gtrsim R^{a-1}$ 且 $a>1$。[滑动红外界，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)

写 $g_B(k)$ 为层自旋协方差谱密度。对 $k_R=(1,1)/R$，有 $g_B(k_R)\le C R^2h_R$。确实，原层谱是三维谱对法向动量积分所得，且其版本在横向正象限内随两坐标分别单调不增。取一枚非负光滑平面源，以 $R^{-2}$ 归一，支撑比例取得足够小，使其 Fourier 模在 $[0,1/R]^2$ 有统一正下界。其方差至多 $Ch_R$，因 (1) 的平面 $p<2$ 壳和有界。单调性将小方块的积分上盖传给 $g_B(k_R)$。在正象限内部可用同一连续版本，或用由象限内典型点组成的微小频带。沿正象限趋原点，$g_B(k)\to\infty$：非负原磁核的二维总和发散，因为沿记录在半径 $R$ 的平面小盒内已付 $cR^2q(R)\to\infty$。用平面双 Fejér 核在原点近似恒等，其谱平均按位置和也发散。各坐标单调性使原点成为本质上确界，从而任意两坐标趋零的正象限序列取同一发散值。[格点磁谱的单调性与非零坐标上的连续版本](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md)

假设记录还满足 $Rh_R\to0$。例如 $p_*>1$ 已保证 $Rq(R)\to0$，记录上 $h_R\asymp q(R)$。由联合谱矩阵半正定，
$$
                    I(k)g_B(k)\ge\nu^2 .
$$
因此 $I(0)>0$。若为零，(4) 将使 $I(k_R)g_B(k_R)\le C R^2 h_R^2\to0$，与 $\nu>0$ 矛盾。于是 $I(k)$ 的常数部分确实保留下来，直接的自旋翻转比较无法仅靠 (4) 推出磁刚性的上界。

还可量出这项差距。以 $\Pi$ 表示投到所有平移层单自旋闭线性张成的正交投影，置 $s^\perp=(1-\Pi)s$。由与每枚平移自旋的精确配对，其谱密度在几乎处处为
$$
       I_\perp(k)=I(k)-\nu^2/g_B(k).
$$
可将原点值按上述正象限极限取 $I_\perp(0)=I(0)$。沿相同记录，
$$
 \left|\frac{I_\perp(0)-I_\perp(k_R)}
                 {\nu^2/g_B(k_R)}-1\right|
       \le C R^2 h_R^2\longrightarrow0 .                           \tag{5}
$$
所以在 $Rh_R\to0$ 的原磁分支，区域间的直接条件耦合虽有两个距离次幂的收益，层分数的非线性部分却必须独自承担逆磁谱的领先动量变化。把 (2) 直接用作已移去常数质量的有效高斯动能会漏掉 (5)。使这一比较有机会闭合的额外输入，应当约束多站共同释放后的响应或相应的非线性投影。本文没有建立这种约束。

## 同时释放两块增长的层窗

式 (3) 可以越过逐点条件，支付第一段块释放。将相距 $\asymp R$ 的两座宏观横窗，各自分成边长 $\ell$ 的小块，边界残块也允许。每次只释放左边一块 $U$、右边一块 $V$，给定其余全部平面自旋。仍在同一实际记录上，
$$
 \sum_{U,V} I(\eta_U;\eta_V\mid\eta_{B\setminus(U\cup V)})
       \le C \exp(C\ell^2)\,\ell^4 R^2 h_R^2 .                       \tag{6}
$$
特别在 $p_*>1$ 时，可固定充分小的 $c>0$，取 $\ell=\lfloor c\sqrt{\log R}\rfloor$，右侧仍趋零。即便只知 $Rh_R\to0$，取足够慢但趋无穷的块宽度也可支付。

给定外部的原条件分布写为 $w(u,v)>0$，$u,v$ 是整块构型，$m=|U|+|V|$。把 $u$ 逐位改为 $u'$，再对每一位将 $v$ 逐位改为 $v'$。任一块交叉的对数优势比由此至多为
$$
    D=4\sum_{x\in U,y\in V}\max_{u,v}J_{xy}(\eta).
$$
选择固定 $u_0,v_0$，用正比于 $w(u,v_0)w(u_0,v)$ 的乘积律 $w_0$。$w$ 是 $w_0$ 的指数倾斜，未归一的倾斜函数可取 $L(u,v)=\log[w(u,v)w(u_0,v_0)/(w(u,v_0)w(u_0,v))]$，所以 $|L|\le D$。从 $0$ 到 $1$ 沿倾斜强度积分方差，有 $D_{\rm KL}(w\Vert w_0)=\int_0^1 t\operatorname{Var}_{w_t}L\,dt\le D^2/2$。给定外部的互信息不超过这个量。令 $\epsilon=(1+e^{12\beta_c})^{-1}$，每种整块构型在 $w$ 下的概率至少 $\epsilon^m$，故 $\max_{u,v}J_{xy}^2\le\epsilon^{-m}\mathbb E[J_{xy}^2\mid\eta_{B\setminus(U\cup V)}]$。Cauchy–Schwarz、(2) 的均值与逐构型上盖给
$$
 I(\eta_U;\eta_V\mid\eta_{B\setminus(U\cup V)})
     \le C\epsilon^{-m}(|U||V|)^2 h_R^2/R^2.
$$
块对数至多 $C(R/\ell)^4$，得到 (6)。若 $p_*>1$，在记录上 $h_R\le C_\delta R^{-p_*+\delta}$，故可按指数余量挑选 $c$。当前指数损失来自释放块内所有构型的有限能费用；宏观上同时松开两整窗时还没有同等级比较。

## 以磁化能读到的抽样密度同时积分一组站点

采用更稀疏、覆盖整个窗口的集合，可以避开 (6) 中构型总数带来的指数费用。在两个横距 $\asymp R$ 的小窗中用相同格距
$$
           L=\lceil R\sqrt{h_R/t}\rceil
$$
取正方网，记两网为 $A,C$，并集为 $S$。$t>0$ 足够小且固定，$L\to\infty$、$|A|,|C|\asymp t/h_R$。两网与其并集都在同一固定宏观几何，以下亦允许只用一个网或删除一定比例的网点。两网磁和按各自站数的平方根归一后，原态中它们的互协方差与 $t$ 常数倍可比，因为记录上每根跨腿都与 $h_R$ 可比。给定层上所有其他站点 $\tau=\eta_{B\setminus S}$，却有
$$
                     I(\eta_A;\eta_C\mid\tau)\le C_t R^{-2}.        \tag{7}
$$
这是整份同时释放的两组构型之间的互信息，无需 $p_*>1$。

为证，记 $\mu_\tau$ 为给定其余层后的真实条件律。条件 Dobrushin 影响矩阵逐项受对称矩阵 $Cq(|i-j|_\infty)$ 上盖，因翻转 $j$ 时 $i$ 的 Bernoulli 概率变化至多 $J_{ij}$，而网点间无最近邻横键。由 (1) 所用平面记录包络及网格计数，
$$
 \sup_{i\in S}\sum_{j\in S\setminus i}\sup_\eta J_{ij}(\eta)
 \le C h_R\sum_{2^d L\lesssim R}2^{2d}(R/(2^dL))^p
 \le C' t .
$$
这里 $p<2$。令 $C't<1/2$，则上盖矩阵的 $\ell^2$ 算符范数小于 $1/2$。这个条件对任意 $\tau$ 和在网内额外硬钉任意子集仍有效。单站条件概率下界为固定的 $\epsilon$。Marton 定理 2 因而给出常数 $K$ 的熵近似张量化
$$
 \operatorname{Ent}_{\mu_\tau}f
 \le K\sum_j \mathbb E_{\mu_\tau}\operatorname{Ent}_{j|S\setminus j} f .
$$
网点数、其余层构型均不进入 $K$。同一不等式传给任意边际：取只依赖边际变量的 $f\ge0$，增加单点更新时的条件只会减小平均条件熵，这是 $u\log u$ 的凸性。对硬钉后的边际也一样。二阶展开还给相同常数的方差张量化。[Marton，定理 2 及式 (1.7)](https://arxiv.org/pdf/1507.02803#page=7)

对固定 $\tau$，取 $C$ 的边际，依次将熵不等式用于 $f_a(c)=\mathbb P(A=a\mid C=c,\tau)/\mathbb P(A=a\mid\tau)$ 并按 $a$ 加权。所得 $I_{\mu_\tau}(A;C)\le K\sum_{j\in C}I_{\mu_\tau}(A;\eta_j\mid C\setminus j)$ 来自条件互信息的链式恒等式。再逐个固定 $C\setminus j$，对 $A$ 边际及 $\eta_j$ 作相同计算，得到
$$
 I(\eta_A;\eta_C\mid\tau)\le K^2 \sum_{i\in A,j\in C}
                       I(\eta_i;\eta_j\mid \eta_{B\setminus\{i,j\}}).
$$
每项的上盖为 $C h_R^2/R^2$，所以两组各有 $\asymp t/h_R$ 个释放站点仍给 (7)。

这一比较也可给空间上真正的多块近似乘积。将保留的稀网分到边长 $s=\lceil R^{2/3}\rceil$ 的块，并在块间留宽 $s$ 的不释放走廊，仍能保留固定比例的网点。各块条件边际的乘积相对于实际联合律的比较取 $D_{\rm KL}(\mu_\tau\Vert\prod_j\mu_{\tau,j})$。链式法则将它从上盖在各块与其余块的互信息之和，每项使用上一双重张量化。因此在对 $\tau$ 平均后，费用至多为跨块的两点条件互信息和的 $2K^2$ 倍。$s\gg L$ 由 $h_R\le C/R$ 保证。对任一网点，逾 $s$ 的二幂壳内点数至多 $C(2^d s/L)^2$，每项互信息至多 $C[h_R(R/(2^d s))^p]^2/(2^d s)^2$。于是总费用为
$$
       O_t\!\left(R^{-2}(R/s)^{2p}\right)=o(1).
                                                                    \tag{8}
$$
这里各块的内部条件律完整保留。若 $p_*<\sqrt2$，还可在 $p_*<p<\sqrt2$、$a=3-p$ 的严格历史记录上取 $s=L$，一站即一块。此时 (8) 的上盖为 $O_t(R^{-2}h_R^{-p})$，而同一记录上 $h_R\gtrsim R^{-p}$，故上盖 $O(R^{p^2-2})\to0$。这个额外分支使用 $a<3-p_*$ 构造无界记录，$(1)$ 的 $p<2$ 预算继承到该列。[严格历史记录的选择](shell-thermal-response.md)

## 条件涨落的高斯积分及留下的磁项

在上述任一个稀网 $S$ 上（两网并集亦可），写 $M=|S|\asymp t/h_R$、$X=M^{-1/2}\sum_{i\in S}\eta_i$。在确定的 $\tau$ 下只积分网内自旋。无需假定原磁化高斯，对固定实 $u$，
$$
 \lim_R \mathbb E\left|
 \mathbb E\big[e^{iu(X-\mathbb E[X\mid\tau])}\mid\tau\big]
                       -e^{-\nu u^2/2}\right|=0,\qquad
                 \nu=\mathbb E(1-m_0^2).                           \tag{9}
$$
这给出了可直接消去的一份有确定方差的高斯涨落。$\mathbb E[X\mid\tau]$ 的原态分布仍然需要研究。

具体地，第 $j$ 站一次翻转对 $\sum_{i\in S}m_i/\sqrt M$ 的半差至多 $M^{-1/2}\sum_{i\ne j}J_{ij}$。由条件方差张量化和 $\sup\sum_iJ_{ij}\le C't$，
$$
 \mathbb E\operatorname{Var}_{\mu_\tau}\!
    \left(M^{-1/2}\sum_{i\in S}m_i\right)
 \le \frac{C t}{M}\sum_{i\ne j\in S}\mathbb E J_{ij}
 \le C_t\log(2R)/L^2=o(1).
$$
最后只需在各二幂环上用 (2) 的 $C/d^2$ 上盖，且 $L^2\gtrsim R^{a-1}$。$M^{-1}\sum_{i\in S}(1-m_i^2)\to\nu$ 在 $L^2$ 成立，因为不同网点间距至少 $L\to\infty$，$m_i$ 可由有界局部函数一致逼近。临界唯一态对这组局部函数聚类；亦可将外方盒分别置加减，局部各自旋的不匹配概率受趋零的全加边界磁化控制，然后取单调耦合。

置 $Y=X-\mathbb E[X\mid\tau]$、$Z=M^{-1/2}\sum_{i\in S}s_i$。上式给 $\mathbb E|Y-Z|^2=o(1)$。单点条件恒等式 $\mathbb E_{\mu_\tau}[s_i f]=\mathbb E_{\mu_\tau}[(1-m_i^2)\partial_i f]$ 对 $f=e^{iuY}$ 可直接核算，半差等于 $iu e^{iuY}/\sqrt M+O_u(M^{-1})$。因此若 $\phi_\tau(u)=\mathbb E_{\mu_\tau}e^{iuY}$，则 $\mathbb E|\phi'_\tau(u)+\nu u\phi_\tau(u)|\to0$ 于每个有界 $u$ 窗一致。在固定窗从 $0$ 积分即得 (9)。对若干不交网的有界线性组合，同理得到按系数平方定方差的联合独立高斯涨落。此处只消去单个磁密度稀网；原窗口还需 $\asymp R^2h_R$ 枚这样的网才会填满，逐次积分以后有效条件耦合会改变。一次积分的控制没有覆盖这串后续作用。

## 积分一个稀网后保留另外两站的有效耦合

上一节的积分还保留了下一步所需的一项核估计。令 $S$ 是上述格距 $L$ 的网或其子集，位于固定的 $O(R)$ 横窗。$u,v\notin S$ 是该几何内任意两枚不同的保留站点，容许它们紧邻 $S$。在层边际中真正积分所有 $S$ 自旋，剩余构型记为 $\eta'$，相应的新两自旋条件优势比耦合记为 $J'_{uv}$。进一步减小固定 $t>0$ 后，设 $d=|u-v|_\infty$，则
$$
             \mathbb E J'_{uv}\le
             C_{p,\beta_c}\frac{h_R}{(1+d)^2}
                           \left(\frac{R}{1+d}\right)^p.           \tag{10}
$$
这给原平均耦合 (2) 的同一记录包络，包括远处额外两个距离次幂。任意层站集合积分后的确定性上盖另有 $J'_{uv}\le C_{\beta_c}q(d)$：在原三维图只固定仍保留的其他层自旋，DSS 上盖两点条件协方差，两站条件表的有限能再把协方差换成耦合。后面证明 (10) 时要求积分集合稀疏。

固定剩余层、除去 $u,v$ 的构型 $\tau$，记 $W_{ab}(y)>0$ 为两位 $a,b\in\{+,-\}$ 及 $S$ 构型 $y$ 的条件权。以 $-1\le s,t'\le1$ 定义
$$
 V_{s,t'}(y)=\sum_{a,b}\frac{(1+sa)(1+t'b)}4\log W_{ab}(y),
 \qquad \mu_{s,t'}(y)\propto e^{V_{s,t'}(y)} .
$$
两次积分 $\partial_s\partial_{t'}\log\sum_y e^V$，除以四，即得 $J'_{uv}$。被积量为
$$
        \mathbb E_{\mu_{s,t'}} J_{uv}
              +\operatorname{Cov}_{\mu_{s,t'}}(F,G),\qquad
       F=\partial_s V,\quad G=\partial_{t'}V .                     \tag{11}
$$
第一项中的 $J_{uv}$ 恰与 $a,b$ 无关。改变被钉的两个符号对每个 $W_{ab}(y)$ 的比只付有限能常数，故所有中间律对给定 $\tau$ 的实际 $S$ 边际有共同密度上盖。其每一站条件对数优势是四项实际对数优势的凸组合，也保有同一有限能。每个 $i\in S$ 的 $\partial_i F$ 是 $J_{ui}$ 在两种 $v$ 符号下的凸组合，$\partial_i G$ 同样是 $J_{iv}$ 的凸组合。对于 $i\ne j\in S$，中间律的条件耦合是四种 $a,b$ 定值下 $J_{ij}$ 的凸组合。这三类量都非负。以 $c_{ij}=C_{\beta_c}q(|i-j|_\infty)$ 作逐项上盖，内部站对的行、列和至多 $\kappa=C't$；任一端点到 $S$ 的行和仅需 $O_{\beta_c}(1)$，因为 $L$ 邻域内只可能有固定个网点，余下环仍付 $C't$。

以下把 (11) 中的中间律记为 $\mu$。作有限网内的连续参数单站热浴，条件期望算子为 $K_i$，生成元 $\mathcal L=\sum_i(K_i-I)$，条件均值为 $m_i^\mu$。时间参数只用于评估这个有限条件积分。有限可逆链给出的协方差为
$$
 \int_0^\infty\sum_i\mathbb E_\mu[
     (1-(m_i^\mu)^2)\,\partial_i F\, g_i(b)]\,db,
     \qquad g_i(b)=\partial_i e^{b\mathcal L}G .
$$
每个 $g_i$ 是删掉第 $i$ 位后的函数。对 $j\ne i$，将 $i=+$ 的第 $j$ 位条件律用于 $\partial_i$ 主项，余项在 $i=-$ 读取 $\partial_j$，精确得到
$$
 \partial_b g_i=(\mathcal L^{i+}-I)g_i+
    \sum_{j\ne i}(\partial_i m_j^\mu)
                       \,g_j\big|_{i=-}.
$$
这里 $\mathcal L^{i+}$ 在固定 $i=+$ 后只更新其余各站，保持 $\mu(\cdot\mid i=+)$；$\partial_i m_j^\mu$ 至多是上述凸组合的真实 $J_{ij}$。Duhamel 展开因此沿路径 $u,i_1,\ldots,i_{k-1},v$ 求正项，$k\ge2$，内点全在 $S$，相邻内点不同，允许重访。两个端点权是 $\partial_{i_1}F$ 与 $\partial_{i_{k-1}}G$。每个停留段是保常数半群乘 $e^{-b_j}$；积分所有 $b_j\ge0$ 后这些指数的总因子为一。由内部行和小于一，逐路径使用确定上盖所得级数可和，也可先作有限时间的正展开再取极限。

在一条给定路径上保留任一条边 $e$ 的**实际平均**，对其余边只用 $c_{ij}$。开始的环境分布去掉 $1-(m_i^\mu)^2\le1$ 后受 $\epsilon^{-1}\mu(\cdot\mid i=+)$ 上盖。在每次由 $i$ 换到 $j$ 的余值评价中，将原第 $i$ 位设为负并忘掉第 $j$ 位。对 $\mu(\cdot\mid i=+)$ 这样推前的分布，受 $C_\epsilon\mu(\cdot\mid j=+)$ 上盖：先用有限能比较两枚标签以外各站的边际，再用 $\mathbb P(i=-\mid j=+,\text{其余})\ge\epsilon$。停留半群的平稳性保证该密度上盖不随时间增长。保留的边各个定值凸组合，在这个环境下的均值至多 $C_\epsilon\mathbb E[J_e\mid\tau]$；中间律与真实律的密度比较、再固定至多四枚标签，均只付有限能常数。后续步骤直接以上确界积分。故在原 $\tau$ 律平均后，每一路径的贡献至多
$$
            C_\epsilon^k\,\mathbb E J_e
                          \prod_{e'\ne e} c_{e'} .
$$
乘积按路径上的边位置计，即使同一格点对出现数次，也只保留其中一个位置的平均。

取 $e$ 为路径上的最长边，其长度至少 $d/k$。原 (2) 及记录幂上盖使 $\mathbb EJ_e$ 至多为 (10) 右侧去掉常数再乘 $C k^{p+2}$；对于 $d/k<1$，记录有 $h_R R^p\gtrsim1$，同一式仍支付有限能。保留边位置有至多 $k$ 种。把它从路径积断开后，两侧分别按行和与列和求和。$k\ge3$ 时至多需两份端点的 $O(1)$ 费用，其余至少 $k-3$ 份为内部 $\kappa$。$k=2$ 的费用同样有界。取 $C_\epsilon\kappa<1/2$ 后，$\sum_{k\ge3} k^{p+3} C_\epsilon^k\kappa^{k-3}$ 有限，给出协方差项的同一包络；(11) 第一项由 (2) 和共同密度比较直接支付。最后积分 $s,t'$ 即证 (10)。

(10) 把一轮真实稀网积分后的平均非局域作用传给剩余层，确定性的 $Cq(d)$ 则可每次从原图的硬钉比较重新取得。反复使用 (10) 时，常数和对前轮包络的依赖尚未得到对轮数一致的控制，而填满宏观窗口需要的轮数会发散。单轮结论没有给出所有精度下的逆谱刚性。

## 有磁性权重的平面割

固定 $x=(0,0)$、$y=(\lfloor 2R/3\rfloor,0)$ 于层 $B$。令 $A=\{u\in B:|u|_\infty\le R/4\}$、$C=B\setminus A$、$\overline J_{uv}=\mathbb E J_{uv}$。两根各与割的轮廓相距 $\asymp R$，且 $|x-y|_1<R$，故记录上 $G(x,y)\gtrsim q(R)\asymp h_R$。考虑把层的实测平均优势比放进 Simon 型割后的量
$$
 S_R=\sum_{u\in A,\,v\in C}G(x,u)\,\overline J_{uv}\,G(v,y).
$$
在 $p_*>1$ 分支，$\sum_{n\ge1}q(n)<\infty$ 且 $Rh_R\to0$。有
$$
             S_R\le C(Rh_R^2+R^2h_R^3)=o(G(x,y)).                 \tag{12}
$$
取充分小的固定 $\epsilon_0>0$。当 $|u-v|_\infty\le\epsilon_0R$，跨割两站必在轮廓的狭带内，两条磁腿均至多 $C h_R$。每个位移 $w=v-u$ 的跨割站对数至多 $C R |w|_\infty$，而位移的二维整数壳有 $O(n)$ 项。由 (2)，这部分的耦合和至多 $C R[1+\sum_{n\ge1}q(\lfloor cn\rfloor)]$。若 $|u-v|_\infty>\epsilon_0R$ 且 $|v|_\infty\le K R$，耦合至多 $C h_R/R^2$，各磁腿的位置和至多 $C_K R^2h_R$，使用内侧包络的 $p<2$。最后取固定充分大的 $K$。在 $|v|_\infty> K R$ 的部分，滑动红外界使 $\overline J_{uv}G(v,y)\le C R^2h_R^2/|v|_\infty^4$，先对二维 $v$ 求和即得其贡献至多 $C R^2h_R^3$。三段合起来就是 (12)。同证适用于缩放后的固定方窗，只需两个磁根与轮廓有固定比例间隙，根间的 $\ell^1$ 距离受 $R$ 上盖。

### 原图的两次 Simon 割

先取以 $B$ 为对称面的有限自由长方体 $H$，令 $C_H=C\cap H$、$\widetilde A=H\setminus C_H$，并使 $A$、$y$ 及其法向最近邻在盒内。上、下开半盒记为 $H^+,H^-$。写 $b=\tanh\beta_c$、$u^\pm=(u,\pm1)$。原图上改进的 Simon 不等式给
$$
 G_H(x,y)\le\sum_{u\in A,\,v\in C_H}G_{\widetilde A}(x,u)
 \left[b\boldsymbol1_{u\sim v}
  +b^2\sum_{\delta=\pm}G_{H^\delta}^{\rm f}(u^\delta,v^\delta)\right]
 G_H(v,y).                                                         \tag{13}
$$
对不存在的端点或键，将相应项取零。从 $x$ 向 $y$ 第一次割出 $\widetilde A$，横键从 $A$ 进入 $C_H$。法向键则由 $v^\delta$ 进入 $v$。在前段 $G_{\widetilde A}(v^\delta,x)$ 上自 $v^\delta$ 出发第二次割出开半盒 $H^\delta$，其出边必须由某个 $u^\delta$ 进入 $u\in A$，得到 (13)。这里保留两根及三段传播，代价是中段的半盒表面具有自由边界。式 (2) 所控制的是有整层实际带号自旋时的条件协方差平均；(13) 中的自由表面核并未取得相同的两个距离次幂。[Duminil-Copin–Tassion，引理 2.7 的有限图骨架证明](https://arxiv.org/html/1502.03050v3#S2.SS5)

### 只标记一个磁根的精确割

可在原图上改用一次有符号的簇翻转，把实际钉扎下的响应保留到最后。令 $F(\xi)=\mathbb E_H[\sigma_x\mid\eta_{C_H}=\xi]$。在 $H$ 取自由 FK–Ising，把 $y$ 所在簇记为 $K_y$，其余簇独立等概染为正负。在 $C_H$ 上任选一个确定次序。若 $v\in K_y$，把 $K_y\cap C_H$ 中排在 $v$ 前的点取正，排在其后的取负，其他点沿用簇的原颜色，记所得 $C_H\setminus v$ 构型为 $\xi^{(v)}$。则有正项恒等式
$$
 \begin{aligned}
 G_H(x,y)&=\sum_{v\in C_H}G_H(v,y)\,
    \mathbb E_{\rm FK,col}\big[\partial_vF(\xi^{(v)})\mid v\in K_y\big],\\
 \partial_vF(\xi)&=
 \frac{\operatorname{Cov}_H(\sigma_x,\sigma_v\mid\eta_{C_H\setminus v}=\xi)}
      {1-\mathbb E_H[\sigma_v\mid\eta_{C_H\setminus v}=\xi]^2}\ \ge0 .
 \end{aligned}                                                     \tag{14}
$$
给定无色 $K_y$ 和其他簇的颜色，$\mathbb E[\sigma_y F]$ 是所有标记点染正、染负两种 $F$ 值的半差。沿次序逐站改色，恰拆成相应的半差 $\partial_v F$；再用 $\mathbb P(v\in K_y)=G_H(v,y)$。第二行来自单个二值条件变量的回归恒等式及有号场 FKG。混合符号的 $\xi^{(v)}$ 用原三维硬钉条件律读取，所钉构型可以拆开正在标记的簇。只需一个标记根 $y$。其无色 FK 配置也可由一份无源随机电流的迹叠加参数 $1-e^{-\beta_c}$ 的独立 Bernoulli 边得到。[Lupu–Werner，定理 1](https://arxiv.org/abs/1511.05524)

特别地，$\partial_vF$ 是固定其他层钉后，将 $v$ 从负改正时 $x$ 取正的概率增量。在此处应用任意背景场的 Ding–Song–Sun 影响比较，将其上盖为删去 $C_H\setminus v$ 后的零场自由两点函数。这一步又丢去 (2) 中由带号边界带来的抵消。单纯按 $\sigma_y=+$ 重加权，反而因全局翻转对称而不改变 $J_{uv}$ 的均值。式 (14) 定量指明更强的重加权来自 $v\leftrightarrow y$ 条件及同一簇的局部改色。[Ding–Song–Sun，定理 1.1](https://arxiv.org/html/2107.09243v3#S1)

写 $L_R(v)=\sum_{u\in A}G(x,u)\,\overline J_{uv}$，沿每个固定 $R$ 取足够大的自由盒使 $G_H(x,y)\ge c_0h_R$。由于 $G_H(v,y)\le G(v,y)$，由 (12)、(14) 对任意 $M>0$ 得
$$
 \sum_{v\in C_H}G_H(v,y)\,
    \mathbb E\big[(\partial_vF(\xi^{(v)})-M L_R(v))_+
                        \mid v\in K_y\big]
    \ \ge\ c_0h_R-M S_R .                                        \tag{15}
$$
$\overline J$ 及 $L_R$ 均用无限原态，故此有限盒对角选取无需对无限簇的着色次序取极限。特别取 $M=c_1/(R h_R)$，$c_1>0$ 足够小，右侧仍至少为 $c_0 h_R/2$。于是即使将未标记割的平均核放大一个发散因子，标记根与部分翻色造成的超额响应仍承担固定比例的原磁相关。若能在全高斯反设下把 (15) 的左侧以 $o(h_R)$ 上盖，就在 $p_*>1$ 分支产生矛盾。直接绑定一枚自旋或仅靠 (2) 尚未控制这种簇条件混合边界。

### 只用真实揭示历史的单根割

另有无混合着色的选择。将 $C_H$ 的点按任意确定次序揭示，并使 $y$ 最后出现，$P_v$ 表示排在 $v$ 前的点集。记 $K_P(i,j)=\operatorname{Cov}_H(\sigma_i,\sigma_j\mid\eta_P)$、$V_P(v)=K_P(v,v)$。两份磁化条件均值的鞅差，在看到 $v$ 时分别等于 $(\eta_v-\mathbb E[\eta_v\mid\eta_{P_v}])K_{P_v}(z,v)/V_{P_v}(v)$，$z=x,y$。末端已知 $y$。由鞅差正交及 FKG，
$$
 \begin{aligned}
 G_H(x,y)&=\sum_{v\in C_H}
    \mathbb E\frac{K_{P_v}(x,v)K_{P_v}(v,y)}{V_{P_v}(v)}\\
 &\le \sum_{v\in C_H} G_H(v,y)\,\mathbb E K_{P_v}(x,v).             \tag{16}
 \end{aligned}
$$
第二行使用 DSS 硬钉影响，真实历史上的 $K_{P_v}(v,y)/V_{P_v}(v)$ 至多是删点图上的零场 $G^{\rm f}_{H\setminus P_v}(v,y)\le G_H(v,y)$。故把 (15) 的求和项换成 $G_H(v,y)(\mathbb E K_{P_v}(x,v)-ML_R(v))_+$，右侧仍成立，对任一揭示次序都成立。这次用的是未做标记偏置的真实过去，左根的响应只钉住已揭示部分。原图零场两根均可作硬钉比较。[Ding–Song–Sun，定理 1.1](https://arxiv.org/html/2107.09243v3#S1) · [分隔壳的单点揭示](annular-interface.md)

这也给出一段可以跳过的真实前史。令 $D_w=\{v\in B:R/3\le v_1<R/3+w\}$ 是横贯整张平面的带，$1\le w=o(1/(Rh_R))$ 可趋无穷。先揭示 $D_w\cap H$。对 $P\subseteq D_w$ 各新增一枚 $v$，上述恒等式连同两根 DSS 使平均条件协方差的减少量至多 $G(x,v)G(v,y)$。条带内 $|v_2|\le K R$ 的点每条纵线贡献至多 $C R h_R^2$；远尾由滑动红外 $G(x,v)G(v,y)\le C(Rh_R)^2/|v_2|^2$ 支付相同的每线费用。故
$$
 0\le G_H(x,y)-\mathbb E K_{D_w\cap H}(x,y)
                 \le CwR h_R^2=o(h_R).                             \tag{17}
$$
逐历史还有 $0\le K_{D_w\cap H}(x,y)\le G_H(x,y)$。在上述耗尽盒的选取下，$K_{D_w\cap H}(x,y)/G_H(x,y)\to1$ 于真实条带历史的 $L^1$。同一论证容许 $o(1/(Rh_R))$ 条互异的整层直线任选于固定比例的两根间隙内，或先揭示 $A$ 外周一条相同宽度的完整方环。以方环开场时这些首项合计 $o(h_R)$，故 (16) 中造成 $\gtrsim h_R$ 超额的其余响应已具有一道宽度发散、构型实际取样的平面钉扎环。式 (17) 估计该前史带走的质量；它没有估计后续释放整个方窗时的左根响应。
