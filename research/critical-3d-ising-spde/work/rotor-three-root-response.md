# 三枚热根的磁臂变化与逐键热费

2026-12-01，作者推导。任意有限零场铁磁 Ising 图上，给定 $Y=\sum_x a_x\sigma_x$，$a_x\ge0$，$F_i=\mu(\sigma_iY)>0$，$C_{ij}=\operatorname{Cov}(Y^2,\sigma_i\sigma_j)$，则 $\theta_{ij}=C_{ij}/(2F_iF_j)$ 满足普通三角不等式。此比值与磁源的归一无关。沿原最近邻移动磁根时，其完整热响应的变化可由所经键的热响应直接相加。在三维原弱磁边扩散，至尚余固定热预算为止，仅用热响应至多 $\epsilon$ 的键使总磁臂增加固定比例，概率至多为 $\exp(-c/\epsilon)$。在临界正平台内，每对相距 $r\le cR$ 的站还满足 $\theta_{ij}\ge c r/R$。

## 一般铁磁图的三根不等式

**定理。** 对三个任意原站，

$$
 F_k C_{ij}\le F_j C_{ik}+F_i C_{kj},\qquad
 \theta_{ij}\le\theta_{ik}+\theta_{kj}.                                \tag{A}
$$

后一式只在所用分母为正时书写。记 $G_{uv}=\mu(\sigma_u\sigma_v)$，$M_A=\mu(\prod_{v\in A}\sigma_v)$，$K^{xy}_{ij}=\operatorname{Cov}(\sigma_x\sigma_y,\sigma_i\sigma_j)$。先在连通有限正耦图中，取五个不同的标号 $i,j,k,x,y$。所需的有向两源式是

$$
 H=G_{xj}K^{xy}_{ik}+G_{xi}K^{xy}_{jk}-G_{xk}K^{xy}_{ij}\ge0.         \tag{B}
$$

对偶集 $D=\{i,j,k,y\}$、$D'=\{i,j,k,x\}$，以 $E^{A,B}$ 表示独立的 $A$ 源和 $B$ 源电流的期望，$U$ 为二者迹的并图。置 $L(U)=\mathbf1_{x\leftrightarrow i}+\mathbf1_{x\leftrightarrow j}-\mathbf1_{x\leftrightarrow k}$。按 $xj,xi,xk$ 分别切换，得 $H=M_D E^{D,\varnothing}L-G_{xy}M_{D'}E^{D',\varnothing}L$。将第一项按 $x\leftrightarrow y$ 拆开，在连通事件上切换 $xy$，得到恒等式

$$
 H=M_D E^{D,\varnothing}[L\,\mathbf1_{x\not\leftrightarrow y}]
    +G_{xy}M_{D'}\big(E^{D',xy}L-E^{D',\varnothing}L\big).             \tag{C}
$$

第一项中 $x$ 所在分量若避开 $y$，所含 $i,j,k$ 的数目必须是偶数。于是 $L$ 只在该分量含 $i,j$ 时为二，在其余可行情况为零。

第二项先固定第一份 $D'$ 源流 $n$。它在四根上或全连通，或给出两两配对。若其中两分量分别配 $x,k$ 与 $i,j$，则对任一额外布线 $m$，有 $L(n\cup m)=2\mathbf1_{x\leftrightarrow i\text{ 于 }n\cup m}-1$。在其余三种情况，不论加什么布线，$L=1$，因为尚余的两根在 $n$ 中已经彼此相连。

对任意固定布线 $B$，第二份流带 $xy$ 源会增加 $x$ 在 $B\cup m$ 中抵达固定目标 $i$ 的概率。为证，暴露**目标** $i$ 的整个并图分量 $W$。若 $x\notin W$，在 $xy$ 源下 $y$ 也不在 $W$，因为 $m$ 自身已把 $x,y$ 接通。凡满足这些条件、由若干 $B$ 分量并成的 $W$，有

$$
 \Pr^{xy}\big(\mathcal C_{B\cup m}(i)=W\big)
  =\Pr^\varnothing\big(\mathcal C_{B\cup m}(i)=W\big)
       \frac{G_{xy}^{G[V\setminus W]}}{G_{xy}^{G}}.                    \tag{D}
$$

确实，两种流在 $W$ 内均为空源，对整分量的内部连通有相同的限制，所有跨界边的流强都必须为零。余域只需分别取双源、空源配分函数。GKS 使该比值至多为一。若 $y\in W$ 而 $x\notin W$，双源侧概率直接为零。对 $x\notin W$ 求和，得上述连通比较。因此固定 $n$ 后 (C) 第二括号也非负，证得 (B)。同一暴露还适用于任意确定的目标集，改为暴露接触它的全部分量的并。[随机电流切换引理，§3](https://arxiv.org/html/1912.07973v4#S3)

最后在任意所求原图外加两个不同的自由幽灵 $x,y$，各自以耦合 $t a_v$ 接至每个源站 $v$。在增广的真实零场图应用 (B)。给定全部物理自旋，两个幽灵独立、均值为 $\tanh(tY)$，自旋边际相对原律的密度正比于 $\cosh^2(tY)$。固定有限图，故 $G_{xp}=t F_p+O(t^3)$ 且 $K^{xy}_{uv}=t^2 C_{uv}+O(t^4)$。因此 $H/t^3\to F_jC_{ik}+F_iC_{jk}-F_k C_{ij}$，即 (A)。重复热根的结论直接来自 $C_{ii}=0$ 和 GKS。删边与不连通可由有限配分函数连续性取极限。由此也证得下文 (10) 的原正场四点比较。

## 原近邻磁臂与剩余热费

对任意当前非负磁臂 $x_i$，置 $S=\sum_ix_i$、$u_i=\sum_j\theta_{ij}x_j$、$Q=\sum_i x_i u_i$。将 (A) 分别乘一枚和两枚磁臂求和即得

$$
 |u_i-u_j|\le S\theta_{ij},\qquad 2S u_i\ge Q\quad\text{对每个 }i.     \tag{E}
$$

在真实弱磁原边扩散，每条开启的 $ij$ 使用速率 $\lambda_{ij}$ 的独立布朗读数，$S$ 是连续局部鞅。其括号和热费满足 $d[S]=\sum_{i<j}\lambda_{ij}x_i x_j (u_i-u_j)^2/(u_i u_j)\,dt$ 及 $-dQ=2\sum_{i<j}\lambda_{ij}x_i x_j\theta_{ij}\,dt$。若只用 $\theta_{ij}\le\epsilon$ 的边，(E) 给 $d[1/S]\le2\epsilon(-dQ)/Q^2$。令 $Q_0>q>0$, $S_0=1$。至 $Q$ 首达 $q$ 前，在任意适应且局部可积的原边开钟政策下，

$$
 \Pr\!\left(\sup_{t:\,Q_t\ge q} S_t\ge b\right)
 \le\exp\!\left[-\frac{(1-1/b)^2}{4\epsilon(1/q-1/Q_0)}\right],
 \qquad b>1 .                                                         \tag{F}
$$

确实 $1/S$ 的 Itô 漂移非负，其鞅部分的累计括号至多为 $2\epsilon(1/q-1/Q_0)$，连续鞅指数不等式给 (F)。在此区间 $S^2\ge Q$，可先停在 $S$ 有界处再取极限。所有短对在任一时刻携带的总热至多 $\epsilon S_t^2$。故仍余固定热预算时，若 $\epsilon\to0$，把固定热量聚在这些对上的概率至多 $\exp(-c/\epsilon)$。严格记录上，原正平台全部近邻可取 $\epsilon=C D_R[1+\log(1/D_R)]^2$。这里的事件允许许多中继站预先带有磁臂。[原边的实际观测方程 (3)–(4)](rotor-ghost-diffusion.md) · [原键的逐边上盖](fusion-descent.md)

对于单臂 $a$ 向新站移动、其余磁浴 $y$ 固定的完整离散接收分支，令 $T=\sum y_i$、$U(i)=\sum_j\theta_{ij}y_j$。一步沿 $j\to i$ 给 $a'=aU(j)/(U(i)+a\theta_{ij})$。由 (E) 有 $a'\le\max(a,T)$。特别地只有两枚载臂时，每个可适应的移动步都不能增加两臂的最大值。两臂从等质量起步时，送至一枚原近邻的末交叉热与初交叉热之比至多是末、初两根 $\theta$ 的比。

若路径两端为 $v,w$ 且势为正，一条有限物理路径的实际热倒数增量还至少为 $|U(v)^{-1}-U(w)^{-1}|/T$，因为每步 $ij$ 的这一增量是 $\theta_{ij}/[U(i)U(j)]$，而 (E) 给 $T\theta_{ij}\ge|U(i)-U(j)|$。这项端点费用对任意绕行长度一致。

对半格反射的真实轴线实验，令第 $s$ 轮两臂的初、末热根响应分别为 $K_s,K_{s-1}$，两条对称的物理步边均为 $e_s$，$B_s=e_s/\sqrt{K_s K_{s-1}}$。此处 $e_s$ 表示该键的 $\theta$ 值。(A) 给 $|K_s-K_{s-1}|\le2e_s$。因此 $B_s\ge\sinh(|\log(K_s/K_{s-1})|/2)$。真实连续仪器逐步按接收者末磁权取样时，已有每轮累积的平均交付上盖 $\exp[-(2/3)\sum_s\log(1+B_s)]$。用 $\log(1+\sinh t)\ge t/\sqrt2$，其导数最小值是 $1/\sqrt2$，得到所有可适应的轮内左右先后顺序均满足

$$
 E_{\rm 顺收}\frac{E_{\rm 末}}{E_{\rm 初}}
     \le \exp\!\left(-\frac{|\log(K_{\rm 初}/K_{\rm 末})|}{3\sqrt2}\right).  \tag{G}
$$

所以末键趋于零而初对有固定正热响应时，连续接收者重权下传来的平均热份额也趋零。[两载臂的真实接收核与镜像轮式 (5)、(15)](rotor-moving-magnetic-bath.md)

对于各向同性原格的指数体源和半径 $s$ 的静止磁浴，设 $\theta_R$ 为体源中心一枚原轴边的热响应，$1\le s\le cR/8$。在固定宏观窗中每枚原键与 $\theta_R$ 相差有界倍数。由距离 $cR$ 外至 $B_{2s}$ 首入点，任何单臂的真实剩余交叉热的一半 $E_{\rm 入}$ 均有

$$
 E_{\rm 入}\le \frac{C T^2}{R\theta_R+1/[(1+s)\theta_R]}
        \le C T^2\sqrt{\frac{1+s}{R}} .                                \tag{H}
$$

确实每过一条物理键 $uv$，增加的交叉热倒数正是 $\theta_{uv}/(U(u)U(v))$。进入前最后 $c'R$ 步都在体窗内，每一步的两处势至多为 $T$，给分母首项。从半径 $3s+1$ 降到 $2s$ 时，每一步的端点距所有浴站至多 $C(1+s)$ 个原步。沿这条短路用 (A)，使两势均至多 $C T(1+s)\theta_R$。各层只取首次下降键便有至少 $s$ 条，给第二项。两项有重叠时用其较大者。(H) 对全部 $s=o(R)$ 及任何初始载臂成立，无需四阶亏损趋零。[固定原磁浴与物理走廊倒数公式 (14)、原指数源的逐键比较](rotor-ghost-capacity.md)

同一条度量还缩短了真正单本 Wick 平方的窄宽度估计。令 $a_R=D_R[1+\log(1/D_R)]^2$，在 $p_*<p'<3/2$ 且 $p'>1$ 的严格记录，沿正体平台的原格路有 $\theta_{ij}\le C|i-j|_1a_R$。对包络磁源 $Y_{\rm env}$，原推导的 $A_{ij}=\operatorname{Cov}(Y_{\rm env}^2,\sigma_i\sigma_j)$ 因平台磁腿可比，现有 $A_{ij}\le C\sum_{e\in\gamma_{ij}}A_e$。将 $O(r)$ 个坐标步随近端平移求和，其余远端估计照旧得到

$$
 \operatorname{Var}\mathcal W_{R,r}(f)
   \le C_f[\delta^{3-2p'}+\delta^{-2p'}r a_R],\qquad
                 C_\rho r/R\le\delta\le\delta_0.                        \tag{I}
$$

因此 $r=o(1/a_R)$ 时原单本的中心平方在原平衡 $L^2$ 中消失。这里 $r/R\to0$ 也由同记录的 $D_R\ge cR^{-1/3}/\log^2(2+R)$ 保证，故可取 $\delta\downarrow0$ 足够慢。对任意同轨迹时间及任意统一 $L^2$ 有界的读数，其相应两时协方差也趋零，由平稳性与 Cauchy–Schwarz 即得。[原空间平方、远端分散与路径求和 (9a)](dynamic-wick-square.md) · [该严格记录的近邻温导及热融合式 (4)](fusion-descent.md)

## 四根切换和实际磁端

写 $G_{ij}=\mu(\sigma_i\sigma_j)$，$M_{ijxy}=\mu(\sigma_i\sigma_j\sigma_x\sigma_y)$，$K^{xy}_{ij}=M_{ijxy}-G_{ij}G_{xy}$。对四枚带标号的根，抽取一份以这些根按奇偶为源的电流与一份独立空源电流。在它们的并图中，定义 $w_{ix|jy}$ 为两根 $i,x$ 同一分量、两根 $j,y$ 在另一个分量的概率乘 $M_{ijxy}$，其余配对类似。重复站上的标号属于同一分量。切换引理给

$$
 K^{xy}_{ij}=w_{ix|jy}+w_{iy|jx},\qquad
 G_{ix}G_{jy}-G_{iy}G_{jx}=w_{ix|jy}-w_{iy|jx} .                     \tag{1}
$$

这是因为每个二点乘积的权等于匹配的两个标号在同一分量中的权，从两种配对相减时全连通项抵消。特别地 $K^{xy}_{ij}\ge|G_{ix}G_{jy}-G_{iy}G_{jx}|$。[Aizenman–Duminil-Copin 的切换引理与四点表示，§3](https://arxiv.org/html/1912.07973v4#S3)

给定起点 $i$，以原单源磁腿抽另一端 $P_i(x)=a_x G_{ix}/F_i$。逐 $x,y$ 将 (1) 用 $a_xa_y$ 相加，得到

$$
 \|P_i-P_j\|_{\rm TV}
 \le \|P_i\otimes P_j-P_j\otimes P_i\|_{\rm TV}
 \le\theta_{ij}.                                                       \tag{2}
$$

第一个不等式只需投影到头一枚端点。第二个不等式的余项精确等于 $\sum_{x,y}a_xa_y\min(w_{ix|jy},w_{iy|jx})/(F_iF_j)$。因此对任意正子源 $0\le b_x\le a_x$ 和任意物理格路 $v_0,\ldots,v_m$，

$$
 \left|\frac{(Gb)_{v_0}}{F_{v_0}}-\frac{(Gb)_{v_m}}{F_{v_m}}\right|
        \le\|P_{v_0}-P_{v_m}\|_{\rm TV}
        \le\sum_{r=1}^m\theta_{v_{r-1}v_r}.                            \tag{3}
$$

这个热费没有额外的路径长度因子。还可以先给两个独立根电流的总和乘同一绝对值至多一的测试，再在 (1) 的两种配对间取差。特别地，若每条边取 $|z_e|\le1$，以 $G_{ix}(z)=Z_\varnothing^{-1}\sum_{\partial n=i\triangle x}w(n)\prod_e z_e^{n_e}$ 替代 (1) 第二式中的 $G_{ix}$ 等四条磁腿，所得行列式的绝对值仍至多 $K^{xy}_{ij}$。因为两份电流产生的乘积因子只依赖总流，切换时全连通部分照旧消失。取 $z_e=0$ 可检测原臂是否避开预定的边，分母始终是原无源配分函数。

## 原三维正平台上每个格距的代价

令 $N=R^3,\ h=\chi_R/N$，$a_x=\varphi(x/R)/\sqrt{\mu M_R(\varphi)^2}$。在一只固定小立方及其固定缩放余量内取 $\varphi\ge c>0$。此处 $a_i\asymp(N\chi_R)^{-1/2}$、$F_i\asymp\sqrt h$。用到的均是原格点估计

$$
 G(z)\le C\chi_{|z|_\infty}/(1+|z|_\infty)^3,\qquad
 \chi_s/\chi_R\ge c(s/R)^2\quad(1\le s\le R).
$$

下式在这个平台再缩一个固定比例后，对每个充分大的 $R$ 及所有 $1\le |w|_\infty\le c_0R$ 满足下面的下界。

$$
 \theta_{i,i+w}\ge c_\varphi\frac{|w|_\infty}{R},\qquad
 C_{i,i+w}\ge c_\varphi\frac{\chi_R |w|_\infty}{R^4}.                \tag{4}
$$

证明。选固定小 $b>0$，取整数 $m\asymp bR/|w|_\infty$，使 $|mw|_\infty\asymp bR$，缩小 $c_0$ 保证可取。小立方 $B=\{|z|_\infty\le\delta R\}$ 与 $B+mw$ 的质量差至少为 $c\delta^2\chi_R-C_b\delta^3\chi_R$，由上面的两个不等式得到。固定足够小的 $\delta$。沿 $m$ 个 $w$ 作差，小盒及其各次平移都落在半径 $2bR$ 内，故

$$
 \sum_{|z|_\infty\le2bR}|G(z)-G(z-w)|
     \ge c_\varphi\chi_R/m\ge c'_\varphi\chi_R |w|_\infty/R .
$$

现在在 (2) 第一项取 $x=i+z$，并同时取关于两根的点反演 $x'=2i+w-x$。两处仍在正平台，二点的两个值互换。对任意 $A,B\ge0,\ f,f'>0$ 有 $|A/f-B/f'|+|B/f-A/f'|\ge(1/f+1/f')|A-B|$。用 $f=F_i,f'=F_{i+w}$ 并支付重复求和的固定因子，即得 (4)。在每个固定 $R$ 后充分耗尽的自由盒中，有限个磁相关逼近无限态，所有下界可同时保留固定比例。[原归一化、滑动红外与轴向二点比较](spatial-field-screen.md)

特别地，每个原最近邻至少支付 $c_\varphi\chi_R/R^4$。在该立方内只取一个格轴方向的键族 $E_R$，原态中将这些耦合同时增加 $s$，有

$$
 \left.\partial_s\right|_0 E_s Y^2
        =\sum_{e\in E_R}\operatorname{Cov}(Y^2,\sigma_e)
        \ge c_\varphi\chi_R/R .                                       \tag{5}
$$

这是同一份临界格点磁化的真热导。在任一严格记录，如已有上盖 $C\chi_R d_R\log^2(e/d_R)$ 也适用于该温导，则 $d_R\log^2(e/d_R)\ge c/R$。式 (5) 本身无需该上盖。[原键总热费所用的上盖](rotor-ghost-merger.md)

## 与两枚磁源均分离的真实动力热费

在 $p_*<3/2$ 的严格记录上，可固定两枚非负光滑磁源的形状 $A,B$ 及一条轴向长方走廊，只取走廊中一个方向的原近邻键 $E_R$。两源与所有这些热键均隔至少 $cR$。各磁源以 $(N\chi_R)^{-1/2}$ 归一，以 $Y_A,Y_B$ 记物理磁化，则

$$
 \operatorname{Cov}\!\left(Y_A Y_B,\sum_{e\in E_R}\sigma_e\right)
                       \ge c\chi_R/R .                                  \tag{5a}
$$

走廊沿 $e_1$ 延伸，两个端面的中心相距一个固定宏观长度。给左端中心的左侧放一小磁窗，对 $\eta R\le-z_1\le\delta R,\ |z|_\infty=-z_1$ 的帽区域取系数至少 $c/\sqrt{N\chi_R}$，光滑支撑可置于 $-2\delta R\le z_1\le-\eta R/2$ 以及 $|z|_\infty\le2\delta R$。先取固定小 $\delta$，再取足够小的固定 $\eta$。严格记录上近区有 $\chi_{\eta R}\le C\eta^{3-p}\chi_R$，其中 $p<3/2$。原滑动红外给 $\chi_{\delta R}\ge c\delta^2\chi_R$。六个坐标帽对称，这一帽的二点质量至少为 $c'\delta^2\chi_R$。扩宽磁源的正平台一小步，使这个下界也适用于左端面中心的 $c\eta R$ 横向邻域。右端面及其右侧的源 $B$ 作反射构造。远端对该源的磁腿至多 $C\delta^3\sqrt h$，故两端的 $p_z=(GA)_z/(G(A+B))_z$ 分别大于 $3/4$、小于 $1/4$。这里 $A,B$ 包含上述格点归一。严格记录在所需固定宏观范围有 $G(z)\ge c h$，因而整条走廊均有 $G(A+B)\ge c_{\delta}\sqrt h$。这些几何可一并缩放置于原固定正平台中。[严格记录的二点包络](vertical-response.md)

将 (1) 的行列式先乘 $A_x B_y$ 再求和，得到每个走廊键 $uv$ 的

$$
 \operatorname{Cov}(Y_A Y_B,\sigma_u\sigma_v)
    \ge (G(A+B))_u (G(A+B))_v |p_u-p_v|.
$$

每条同方向直线上的 $p$ 变化总量至少为 $1/2$。在两端面间取至少 $c_\eta R^2$ 条互不共边的直线，得到 (5a)。

在平稳的原速率一热浴，(5a) 把磁性乘积改在未来时刻 $t$ 测量后，对 $0\le t\le cR$ 仍有同阶下界。事实上 $\operatorname{Cov}(B_E,F)-\operatorname{Cov}(B_E,P_tF)=\int_0^t\mathcal E(B_E,P_sF)ds$，其中 $B_E=\sum_e\sigma_e,\ F=Y_A Y_B$。$B_E$ 的差分只在走廊，幅度有界。若从走廊起点的单站变号已在时刻 $s$ 影响源窗，则图形热浴中有长度至少 $c_0R$ 的有序提议链。其概率至多 $\sum_{n\ge c_0R}(6s)^n/n!$，对 $s\le cR$ 且 $c$ 充分小为指数小。乘以 $\|F\|_\infty\le CR^3/\chi_R$ 和走廊的格点数再积分，误差仍为 $o(\chi_R/R)$。这个估计对足够大的外自由盒一致。

在单标量最近邻 Langevin 的相同平衡实验中，可把时段延至 $0\le t\le c'R^2/\log(2+R)$。用四个不同的平滑标号分别构成热键的两端及两枚磁源，零时协方差精确为 (5a)。走廊能量 $\mathcal B_E$ 的梯度 $L^2$ 范数至多 $C\sqrt N$，磁化乘积 $\mathcal F$ 的梯度至多 $C/\sqrt\chi_R$。后者用磁化的统一二阶矩及每站的有界导数。两组梯度的空间支撑相距 $c_0 R$。原扩散一形式半群的离区上界和 Dirichlet 积分因此给

$$
 \left|\operatorname{Cov}_\rho(\mathcal B_E(0),\mathcal F(t))
       -\operatorname{Cov}_\rho(\mathcal B_E(0),\mathcal F(0))\right|
             \le Ct\sqrt{N/\chi_R}\exp(-cR^2/t).                      \tag{5b}
$$

在所述时段取充分小的固定 $c'$ 即可。在两种动力中都先固定原空间尺度再耗尽外自由盒。[标量读数的条件矩 (5)](scalar-spin-diffusion.md) · [实际梯度半群与时移式 (3)、(6)](scalar-spin-propagation.md)

## 分隔三个根的割点

设 $o$ 的三个互不相连的删点分量分别含 $i,j,k$，允许其中一根等于 $o$。只在这一节才要求这种图结构。固定 $\sigma_o=+$ 后各分量独立，给定后的期望记为 $E_+$。记 $m=F_o=E_+Y$，$Y_p$ 为 $p$ 所在分量内的原磁源，$m_p=E_+Y_p$，并设

$$
 r_p=\operatorname{Cov}_+(Y,\sigma_p),\quad
 u_p=r_p/F_p=1-mG_{op}/F_p,\quad
 t_p=\theta_{po},\quad \alpha_p=u_p-t_p .
$$

$0\le u_p\le1$。对 $p=o$ 令 $u_p=t_p=\alpha_p=0$，该根不占分量。对其余根有

$$
 0\le\alpha_p\le u_p m_p/m .                                          \tag{6}
$$

左端来自 $C_{po}=\operatorname{Cov}_+(Y^2,\sigma_p)=2mr_p+\kappa_{3,+}(Y,Y,\sigma_p)$ 及钉正后非负外场的 GHS。右端来自 $C_{po}=\operatorname{Cov}_+(Y_p^2,\sigma_p)+2(m-m_p)r_p$。第一项等于原零场的 $\operatorname{Cov}(Y_p^2,\sigma_p\sigma_o)\ge0$，由 GKS。若某根或割点 $F=0$，对应不除分母的式子可由微弱正源取极限。[Griffiths–Hurst–Sherman 的非负外场三阶不等式](https://doi.org/10.1063/1.1665211)

在两个不同的根分量展开 $Y^2$，把中心化跨项保留，得 $C_{pq}=G_{oq} C_{po}+G_{op} C_{qo}+2r_pr_q$。故 $\theta_{pq}=(1-u_q)t_p+(1-u_p)t_q+u_pu_q$，也允许一根为 $o$。于是

$$
 \theta_{ik}+\theta_{kj}-\theta_{ij}
  =(2-u_i-u_j)t_k+u_k(\alpha_i+\alpha_j)
        +u_i u_j-u_j\alpha_i-u_i\alpha_j\ \ge0,                        \tag{7}
$$

最后用 $m_i+m_j\le m$ 及 (6)。任意树上取三个根的中位点，即证其所有三角。图块内部仍可有任意多真实回路及磁源。一个无内部磁源、只有三个边界站的零场网络还可替换成正星而不改变外部边际。其三站联合律只含三个二点矩，取 $t_i=(G_{ij}G_{ik}/G_{jk})^{1/2}\le1$ 作星的三条传递率即可，零二点由极限处理。特别地，所有二连通块都是边或三角形的图，可把每个三角形换成这样一颗无源星，故对任意正磁源及三根也满足 (7)。

一枚根所在的整枝还可从一般图的三角不等式中单调移走。设枝只在割点 $o$ 接触其余图，含唯一一枚指定根 $p$，写 $Y=W+Y_D$，$W$ 是外部源。设 $A=\sigma_oY_D,\ R=\sigma_p\sigma_o$。$(A,R)$ 与全部外部自旋独立，其律为该枝钉 $o=+$ 时的 $(Y_D,\sigma_p)$。令 $m=EA,\ t=ER,\ v=\operatorname{Cov}(A,R),\ g=\operatorname{Cov}(A^2,R)$。有 $v\ge0,\ 0\le g\le2mv$，理由同 (6)。将枝源合并到 $o$，使用外部零场模型及源 $W+m\sigma_o$，记其量为撇号。展开条件矩得外部的 $F_q,C_{qr}$ 精确保留，且

$$
 F_p=t F'_o+v,\qquad C_{pq}=t C'_{oq}+2v F_q(W)+gG_{oq}.              \tag{7a}
$$

若 $p$ 是待证三角的一个端点，记 $q$ 为另一个端点，$r$ 为中间根。原未除分母的余量 $F_qC_{pr}+F_pC_{qr}-F_rC_{pq}$ 减去 $t$ 倍合并后余量，恰为

$$
 v C_{qr}(W)+2mv K^{oW}_{qr}
       +(2mv-g)[G_{oq}F_r(W)-G_{or}F_q(W)]\ge0 .                     \tag{7b}
$$

这里 $K^{oW}_{qr}=\operatorname{Cov}(\sigma_o W,\sigma_q\sigma_r)$。将 (1) 对 $W$ 的源系数求和知 $K^{oW}_{qr}\ge|G_{oq}F_r(W)-G_{or}F_q(W)|$，故能支付括号的任意符号。若 $p$ 是中间根，同一余量之差为

$$
 v[2F'_rF_q(W)+2F'_qF_r(W)-C'_{qr}]
      +g[F'_rG_{oq}+F'_qG_{or}]\ge0 .
$$

括号中不含 $m$ 的部分是 $4F_r(W)F_q(W)-C_{qr}(W)$，一次部分是 $2m[G_{or}F_q(W)+G_{oq}F_r(W)-K^{oW}_{qr}]$，两项用 Lebowitz 上界非负。无根枝只需把 $Y_D$ 变为 $m\sigma_o$，因为给定外部后的附加方差是常数。因此从块割树的外向内逐次应用 (7a)–(7b)，只须在连接三根的中心二连通块上检验三角。中心为割点时已由 (7) 证明。若中心块的三个替代根与全部合并后的磁源并起来不超过四个站，则可用下节的完整结论。

## 任意图上四个标号的完整结论

固定热根 $i,j,k$。若 $Y$ 支持于 $\{i,j,k,l\}$，则即使整张图没有割点，也有 $F_j C_{ik}+F_i C_{jk}-F_k C_{ij}\ge0$。下面给出其三次多项式的非负系数证明。记

$$
 H_x(p,q)=G_{jx}K^{pq}_{ik}+G_{ix}K^{pq}_{jk}-G_{kx}K^{pq}_{ij}.
$$

所需多项式正是 $2\sum_{p<q,x}a_p a_q a_x H_x(p,q)$。有两类通用比较。若一枚热插入的标签是 $k$，则 $H_x(k,l)\ge0$ 对任意 $x,l$ 成立。确实，钉 $k=+$ 后，$K^{kl}_{ij}=\operatorname{Cov}_+(\sigma_i\sigma_j,\sigma_l)\le G_{ik}K^{kl}_{jk}+G_{jk}K^{kl}_{ik}$ 正是 GHS。又 $G_{ix}\ge G_{ik}G_{kx}$ 且 $G_{jx}\ge G_{jk}G_{kx}$，各个 $K\ge0$。第二类令

$$
 D_l=M_{ijkl}+G_{ij}G_{kl}-G_{ik}G_{jl}-G_{il}G_{jk}
       =2w_{ij|kl}\ge0 .
$$

这直接来自 (1) 的配对。代数展开有 $H_i(i,l)=H_j(j,l)=D_l$ 及 $H_l(i,l)=G_{il}D_l,\ H_l(j,l)=G_{jl}D_l$。而 $H_i(i,j)=H_j(i,j)=0$。这样已覆盖含重复源标签的所有非零系数。

三个源标签都不同，若其中含 $i,j$，把源写为 $c\sigma_i+d\sigma_j+\epsilon\sigma_l$，允许 $l=k$。记 $p=(1+G_{ij})/2,\ q=1-p$，$P_\pm=\operatorname{Cov}(\sigma_l,\sigma_k\mid\sigma_i=+,\sigma_j=\pm)$。对回到原多项式的一次 $\epsilon$ 系数，精确有

$$
 4(c^2+d^2)(p^2P_+-q^2P_-)+8cd(p^3P_++q^3P_-).
$$

可直接代入 $E(\sigma_l\mid +,\pm)=(G_{il}\pm G_{jl})/(1\pm G_{ij})$ 及 $E(\sigma_l\sigma_k\mid +,\pm)=(G_{kl}\pm M_{ijkl})/(1\pm G_{ij})$ 验证。第一括号等于 $D_l/2$，第二个括号由两种固定边界下的 FKG 非负。最后，对源标签 $i,k,l$，有 $H_i(k,l)+H_k(i,l)=2G_{il}(G_{ij}-G_{ik}G_{jk})\ge0$，而余项 $H_l(i,k)\ge0$ 已由上面的钉 $k$ 比较得到。标签 $j,k,l$ 交换 $i,j$ 即可。这证明四标号结论，不要求图只含四个站。

## 分离平面边界弧上的三角

取平面自由图，三个热根按所用次序位于一条外边界弧，全部源在另一条不交外边界弧。将源弧从反方向编号，使两弧的端点次序相容。对任意两个源标签，(1) 中两种分开的配对有一个因交叉而不能出现。因此 (2) 的第二个不等式成为等式。由边界二点矩阵的二阶全非负子式，若根 $i$ 先于 $j$，则

$$
 \theta_{ij}=E\operatorname{sgn}(X_j-X_i),
 \qquad X_i\sim P_i,\ X_j\sim P_j\text{ 独立}.                         \tag{8}
$$

若 $i,k,j$ 为依次三个根，独立抽三个端点。三个次序符号之和 $\operatorname{sgn}(X_k-X_i)+\operatorname{sgn}(X_j-X_k)-\operatorname{sgn}(X_j-X_i)$ 在端点有重合时等于零，否则是相应排列的符号。因而

$$
 \theta_{ik}+\theta_{kj}-\theta_{ij}
       =\sum_{x<y<z}\det[P_v(w)]_{v=i,k,j\ ;\ w=x,y,z}\ge0.           \tag{9}
$$

该三阶子式是原二点矩阵乘以正的行列因子。Lis 的边界矩阵定理给其非负。二阶全非负还说明 $P_i,P_k,P_j$ 随根序随机递增，故端根间的 $\theta_{ij}$ 最大，其余两个三角也成立。这个结论容许带任意多个回路的平面区域和任意多枚源。[Lis，推论 2.2](https://arxiv.org/pdf/1606.06068)

## 与正场四点响应的等价

在所有零场图和所有正源上证明原三角，等价于在任意非负外场 Ising 图上对四个标号证明

$$
 m_j\operatorname{Cov}(\sigma_i\sigma_k,\sigma_y)
  +m_i\operatorname{Cov}(\sigma_j\sigma_k,\sigma_y)
  \ge m_k\operatorname{Cov}(\sigma_i\sigma_j,\sigma_y),
      \qquad m_p=E\sigma_p .                                           \tag{10}
$$

一向把非负场变成钉正一个共同幽灵 $x$ 的铁磁边。在未钉的零场图上取 $Y=\sigma_x+\epsilon\sigma_y$，则 $C_{uv}=2\epsilon K^{xy}_{uv}$ 精确成立。让 $\epsilon\downarrow0$ 得 (10)。反向给任意原磁源加两个不同幽灵 $x,y$，每个都以 $\epsilon a_v$ 连接原格点 $v$。钉 $x=+$ 并应用 (10)。原来未钉的增广图上 $G_{px}=\epsilon F_p+O(\epsilon^3)$，$K^{xy}_{uv}=\epsilon^2 C_{uv}+O(\epsilon^4)$。这是给定真实自旋后两个幽灵独立、均值均为 $\tanh(\epsilon Y)$，且自旋边际正比于 $\cosh^2(\epsilon Y)$ 乘原律的结果。除以 $\epsilon^3$ 取极限即得原三角。

在传递图的均匀正场 $h$ 下各站 $m_p$ 相同。因此对任一 $y$ 都有 $\operatorname{Cov}_h(\mathbf1_{\sigma_i=\sigma_j\ne\sigma_k},\sigma_y)\le0$，将指标写成 $(1+\sigma_i\sigma_j-\sigma_i\sigma_k-\sigma_j\sigma_k)/4$ 即得。令所有场一起增加并积分，任意 $0\le h_1\le h_2$ 的真实二点增量 $G_{h_2}(u,v)-G_{h_1}(u,v)$ 本身也满足普通三角。这个有限场结论在三维原临界格给出能量的下盖。以 $m(h)$ 为无限体均匀场磁化，$e$ 为一枚单位轴向量，有

$$
 G_h(0,e)-G_0(0,e)
 \ge\sup_{r\ge1}\frac{[m(h)^2-G_0(0,re)]_+}{r}
 \ge c m(h)^4 .                                                       \tag{10a}
$$

先在各向同性的有限环面上沿轴使用上面的有限场度量，再在固定 $r,h$ 取热力学极限。GKS 给 $G_h(0,re)\ge m(h)^2$。原临界轴二点的红外上盖是 $C/(1+r)$，取 $r=\lceil2C/m(h)^2\rceil$。三维近邻模型在临界零场的唯一性保证周期极限与题面自由态一致。[三维临界连续性](https://arxiv.org/abs/1311.1937) · [原轴二点与红外包络](spatial-field-screen.md)

## 两个钉点的外场比较与割对

对任意两组逐站非负的外场 $h,l$，同一有限铁磁图满足

$$
 \operatorname{Cov}_{h+l}(\sigma_i,\sigma_j)
      \le \operatorname{Cov}_{h-l}(\sigma_i,\sigma_j).                 \tag{11}
$$

证明。在场 $H$ 抽两个独立自旋本，令 $S$ 为两本自旋相同的站集。给定 $S$，其中的第一本自旋是耦合 $2J$、场 $2H$ 的 Ising，补集上是耦合 $2J$ 的无场 Ising，两边独立。因此 $S$ 的权正比于 $Z_S(2H)Z_{S^c}(0)$，两个配分函数均使用 $2J$。场 $H=h+l$ 的这个集合律满足 FKG 格条件。确实，非负场下，配分函数对原边耦合及场的对数混合导数非负，且一阶导数非负，均由 GKS。将边坐标置为 $2J_{uv}\mathbf1_{u,v\in S}$，将场坐标置为 $2H_u\mathbf1_{u\in S}$，可得 $Z_S(2H)$ 的对数超模性，补集因子同理。孤立顶点的归一常数对格条件正好相消。

另在 $S$ 上把 $2h,2l$ 各接至一枚自由幽灵 $g_1,g_2$。两个幽灵的同号、异号权之比为

$$
 \frac{Z_S(2h+2l)}{Z_S(2h-2l)}=
 \frac{1+G_{g_1g_2}^{S}}{1-G_{g_1g_2}^{S}}.
$$

此比值随 $S$ 增大，由零场 GKS。故 $h-l$ 的集合律相对于 $h+l$ 的集合律是递减密度，FKG 给出后者对前者的随机支配。在任意 $H$，所求原协方差恰为 $2E_H[\mathbf1_{i,j\in S^c}G_{ij}^{S^c}(2J)]$，括号对 $S$ 递减，证得 (11)。这个比较固定铁磁耦合和两组场的绝对强度，也允许任意针脚的极限。

取原图上的两个站 $x,y$，记 $g=G_{xy}<1$。两者分别固定为 $+,+$ 和 $+,-$ 时，余图的场正属于 (11)。写

$$
 E(\sigma_i\mid\sigma_x,\sigma_y)=u_i\sigma_x+v_i\sigma_y,
 \quad u_i=\frac{G_{ix}-gG_{iy}}{1-g^2},\quad v_i=\frac{G_{iy}-gG_{ix}}{1-g^2}.
$$

两系数由 GKS 非负。记 $V_\pm(i,j)=\operatorname{Cov}(\sigma_i,\sigma_j\mid\sigma_x=+,\sigma_y=\pm)$。直接分解两种边界的二点矩得

$$
 \frac{K^{xy}_{ij}}{1-g^2}
  =u_i v_j+u_j v_i+\frac{V_+(i,j)-V_-(i,j)}2
  \le u_i v_j+u_j v_i .                                               \tag{12}
$$

与 (1) 的下界合用，对任意两源 $Y=a\sigma_x+b\sigma_y$，令 $s=a+bg,\ t=b+ag,\ z_i=t v_i/F_i$，则 $F_i=su_i+tv_i$。定义 $D_{ij}=st\,\theta_{ij}/[ab(1-g^2)]$，有

$$
 |z_i-z_j|\le D_{ij}\le f(z_i,z_j),\qquad f(z,w)=z+w-2zw.            \tag{13}
$$

当 $i,j$ 分居删去 $x,y$ 所得的两个分量，或任一根本身是钉点时，(12) 的两个条件协方差均为零，(13) 的右界成为等式。$f(z,w)$ 是参数 $z,w$ 的两个独立 Bernoulli 变量异值的概率，对每个自变量都是 $1$-Lipschitz。若三根未全部落在同一删点分量，则令同分量的根为 $i,j$，其余为 $k$。$D_{ij}\le f(z_i,z_j)\le f(z_i,z_k)+f(z_k,z_j)=D_{ik}+D_{kj}$，这里可在同一空间抽三个独立 Bernoulli 变量。另两式由 $f(z_i,z_k)\le|z_i-z_j|+f(z_j,z_k)$ 得到。若三个根各在一分量，直接用三个独立变量即可。这证明磁源割对上的全部三角，内部图可有任意铁磁回路。对单圈图的任意两枚磁源，同一删点分量内的根由 (8)–(9) 覆盖，故所有三角均成立。

将 (12) 对任意正磁源的两个端点系数求和也有一个逐键后果。这次 $x,y$ 是原热根，$Y$ 的支持任意。给定 $\sigma_x,\sigma_y$ 后 $E(Y)$ 的两个回归系数为 $(F_x-gF_y)/(1-g^2)$ 及 $(F_y-gF_x)/(1-g^2)$。(12) 对原协方差的上界即

$$
 \theta_{xy}\le \frac{(F_x-gF_y)(F_y-gF_x)}{(1-g^2)F_xF_y}
   =\frac{1-g}{1+g}-\frac{g(F_x-F_y)^2}{(1-g^2)F_xF_y}.              \tag{14}
$$

在铁磁连通的原近邻键上，(14) 给出只用原二点与两根磁腿的严格上界。逐 $i,j$ 的四点版本是 $-U_4(i,j,x,y)\ge2g\,\langle\Pi\sigma_i,\Pi\sigma_j\rangle$，其中 $\Pi$ 是原零场 $L^2$ 内向 $\operatorname{span}\{\sigma_x,\sigma_y\}$ 的正交投影。这由 (12) 同 $\langle\Pi\sigma_i,\Pi\sigma_j\rangle=(G_{ix}G_{jx}+G_{iy}G_{jy}-gG_{ix}G_{jy}-gG_{iy}G_{jx})/(1-g^2)$ 直接展开得出。

三根定理 (A) 和上述真实动力学估计均适用于含圈的三维原格。严格记录上仍缺题面固定源的尺度一致 Binder 正下盖。
