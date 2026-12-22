# 原零场随机流簇的删除代价

在 $\beta<\beta_c$ 的原模型中以 $G(0,x)/\chi$ 抽取 $x$。给定 $x$，抽取两份独立零场随机流，源分别是 $\{0\}\mathbin{\triangle}\{x\}$ 和空集。记 $C$ 为两流之和中含零点的顶点集，$\mathbb E_*$ 包括端点和两流的抽样。以下删去 $C$ 时同时删除所有关联键，$G^{\setminus C}$ 是剩余图的零场自由二点函数；若任一端在 $C$ 内，约定其值为零。有精确恒等式
$$
 \frac{D}{2\chi}=\mathbb E_*\mathcal V(C),\qquad
 \mathcal V(C)=\sum_{i,j\in\mathbb Z^3}[G(i,j)-G^{\setminus C}(i,j)].
                                                                    \tag{1}
$$
同一抽样有 $\mathbb E_*|C|=\chi$。直接去掉带 $C$ 内端点的点对，对 (1) 右端的贡献至多 $2\chi^2$。在平方边际分支，$D/\chi=r^{9/2+o(1)}$ 而 $\chi^2=r^{3+o(1)}$，所以主项来自两端都在簇外的协方差损失。

有限支撑磁源的零场方差删除恒等式已有随机流推导。下文从同一个分量保留整段实场的配分比，取二、四阶系数，并处理均匀源的高温耗尽及硬钉标号。[既有有限源删除公式](https://github.com/TheorySwampland/ising-model/blob/ba9afde9f5d20f2fc6641e636dccfa7d51f17833/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/physical-iic-deficit-interface.md)

对[稀疏钉扎](sparse-pin.md)的同温壳、密度 $p=\tanh(\lambda h_0)$ 及独立点集 $P$，也可在同一原零场流抽样上计算损失。对图 $J$ 和有限 $P\subset J$ 定义 $W_J(P)=2^{|P|}\Pr_{J,0}(\sigma_P=+)$。写 $W(P)$ 表示原图，定义
$$
 K(P)=\mathbb E_*\!\left[{\bf1}_{C\cap P=\varnothing}
      \left(1-\frac{W_{\mathbb Z^3\setminus C}(P)^2}{W(P)^2}\right)\right],
$$
其中只在不相交事件上计算括号。则
$$
 K(P)=1-m'_\beta(\lambda h_0)/\chi+o_{L^1(P)}(A).                    \tag{2}
$$
因此产生匹配损失的，是删去流簇后**其余钉点同时取正的概率**发生变化。由流簇直接撞上一个钉点所能产生的期望损失至多 $p\chi=o(A)$。这里对 $P$ 的抽样与零场带源流相互独立。

## 固定外场的分量分解

先在有限自由图 $J$ 上做计算，给任意有限集合 $E$ 加实场 $s\ge0$。写
$$
 L_J(s,E)=\left\langle e^{s\sum_{i\in E}\sigma_i}\right\rangle_{J,0},
 \qquad V_J(E)=\operatorname{Var}_{J,0}\sum_{i\in E}\sigma_i.
$$
对端点 $a,b$，当 $G_J(a,b)>0$ 时，记 $\mathbb E_{ab,0}$ 为上述两份原图零场流的期望，此处 $C$ 取含 $a$ 的分量。真实场的截断二点满足
$$
 C^{s1_E}_{ab}
   =G_J(a,b)\,\mathbb E_{ab,0}\!
    \left[\frac{L_{J\setminus C}(s,E\setminus C)^2}{L_J(s,E)^2}\right].
                                                                    \tag{3}
$$
分子不包含已删点的独立自旋因子。两端相同也适用，此时第一份流同样无源，但 $C$ 始终取标记点的分量。两端不连通时两侧均为零。

为证 (3)，加入幽灵顶点 $g$，以耦合 $s$ 连到 $E$。在扩图上使用零场流；把 $g$ 的自旋钉成正等同于所需外场。换源公式将截断二点写成两流权重和除以扩图无源配分和的平方。两流源为 $\{a\}\triangle\{b\},\varnothing$，求和限制 $a\not\leftrightarrow g$。这是从扩图二点中减去两点各自通向 $g$ 的磁化乘积得到的。限制事件中，$a$ 的分量完全在 $J$ 内，且所有离开 $C$ 的键在两流中均取零。固定 $C$ 及其内部两流后，每份外部流都是无源的，恰在 $(J\setminus C)\cup\{g\}$ 上自由求和。相对原图同一分解，内部分量权重相同，外部权重乘 $L_{J\setminus C}(s,E\setminus C)^2$。总归一化则乘 $L_J(s,E)^2$。确实，采用 $w(n)=\prod_e J_e^{n_e}/n_e!$ 时，无源求和等于均匀自旋乘积律下的玻尔兹曼权重平均，增添幽灵点和键后与原无源求和之比正是 $L_J$。这给出 (3)。[有场换源公式，Aizenman–Fernández §3](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) · [零场换源](https://arxiv.org/abs/1912.07973)

在 $s=0$ 对 (3) 求两次导数。$L_J(0,E)=1$，一阶导数为零，二阶导数为 $V_J(E)$。左端的二次导数是 $\sum_{i,j\in E}u_4(a,b,i,j)$，所以
$$
 \sum_{i,j\in E}[-u_4(a,b,i,j)]
   =2G_J(a,b)\mathbb E_{ab,0}
         [V_J(E)-V_{J\setminus C}(E\setminus C)].                    \tag{4}
$$
若 $E=\{y\}$，括号就是 $\mathbf1_{y\in C}$。另一种换源直接给出
$$
          G_J(a,b)\Pr_{ab,0}(y\in C)=G_J(a,y)G_J(y,b).
$$
这与 $-u_4(a,b,y,y)=2G_J(a,y)G_J(y,b)$ 一致，并在对 $b,y$ 求和后给出无限格的 $\mathbb E_*|C|=\chi$。

先固定 $a,b,E$ 取自由盒耗尽。在正常数 $G(a,b)$ 下，上式给出的 $\sum_{y\notin Q_T}G(a,y)G(y,b)/G_J(a,b)$ 是流簇伸出 $Q_T$ 的统一上盖，固定高温时随 $T\to\infty$ 消失。在固定有限区域上可取流的局部极限；对每个固定有限 $C$，删后图的有限源自旋期望亦有自由边界极限。这使 (3)、(4) 传给无限格，高温有限簇可按直径截断。再令 $E$ 耗尽，GKS 给 $G-G^{\setminus C}\ge0$，Lebowitz 给 $-u_4\ge0$，可在 (4) 两侧单调求和得到 (1)。全部量有限也可由逐键恢复看出：确定的有限 $C$ 至多有 $6|C|$ 条关联键；Lebowitz 热导数上界对每键的两端总和至多 $2\chi^2$，故 $\mathcal V(C)\le 2\chi|C|+12\beta\chi^2|C|$。

## 钉正极限

在 (3) 取 $E=P$，再令 $s\to\infty$。有限个点满足
$$
 e^{-s|P|}L_J(s,P)\longrightarrow \Pr_{J,0}(\sigma_P=+).
$$
当且仅当 $C$ 避开 $P$ 时，分子的最高指数与分母一致。对不相交的 $C$，两边使用同一个因子 $2^{|P|}$ 得到 $W$ 的比。所有 $s$ 的比值均在 $[0,1]$ 内：把删后图补回孤立顶点，恢复铁磁键或非负场都会增大归一化的零场矩母函数（可展开成非负偶自旋矩并用 GKS）。因而固定 $P$ 时可取有界收敛，得到
$$
 1-\frac{C^+_{0x}(P)}{G(0,x)}
  =\Pr_{0x,0}(C\cap P\ne\varnothing)
   +\mathbb E_{0x,0}\!
       \left[{\bf1}_{C\cap P=\varnothing}
        \left(1-\frac{W_{\mathbb Z^3\setminus C}(P)^2}{W(P)^2}\right)\right].
                                                                    \tag{5}
$$
$x\in P$ 时截断协方差为零。右侧第一项等于一。两项均非负，且不相交项只测簇外的联合钉扎权重。

按 $G(0,x)/\chi$ 求和。由于 $P$ 独立稀释，对命中项再取 $\mathbb E_p$ 至多得到 $p\mathbb E_* |C|=p\chi$。全空间协方差损失与 [稀疏钉扎的 $S(P)$](sparse-pin.md) 的差由壳外端点、钉点自身及纯删点支付，除以 $\chi$ 后其期望至多 $(\chi-v)/\chi+p+C p\chi=o(A)$，其中 $v=\sum_EG(0,x)$。这证明 (2)。

还可把所需的常数振幅表成固定概率的检验。沿同一列温度，$A$ 有固定正下界，当且仅当存在固定 $\eta>0$，使独立抽取的 $(P,C)$ 满足
$$
 \Pr\!\left(C\cap P=\varnothing,\quad
 \Pr_{\mathbb Z^3\setminus C,0}(\sigma_P=+)\le
              (1-\eta)\Pr_{\mathbb Z^3,0}(\sigma_P=+)\right)\ge\eta .
$$
这是由 (2)、$1-m'_\beta(\lambda h_0)/\chi\asymp_\lambda A$ 及 (5) 中被平均量介于零和一推出。现有直接命中界已在比 $A$ 更小的尺度上排除了碰钉本身；尚需估计没有碰钉时，删除整簇对联合钉扎概率的影响。

## 簇间波动

再取 (3) 的四阶系数，可以控制删除代价的二阶矩。对有限 $E$ 写 $U_J(E)=-\kappa_{4,J}(\sum_{i\in E}\sigma_i)$，$\Delta_C U(E)=U_J(E)-U_{J\setminus C}(E\setminus C)$，并用 $\Delta_C V(E)$ 记同一方差差。按标号展开，$\Delta_C U(E)$ 的每项都非负，这里使用原零场负四阶 Ursell 函数随铁磁键增加的单调性。当某个端点被删除，删后项取零。[Camia–Jiang–Newman 定理 1](https://arxiv.org/abs/2207.12247) · [定理 1 的证明勘误](https://arxiv.org/abs/2611.09151)

对固定 $a,b,E$，(3) 右边的四阶系数是
$G_J(a,b)\mathbb E_{ab,0}[(\Delta_C V(E))^2/2+\Delta_C U(E)/12]$，来自对数母函数的二、四阶系数及指数展开。左边是 $\sum_{i,j,k,l\in E}u_6(a,b,i,j,k,l)/24$。在 $E=\{y\}$ 的局部检验中，两个差分别为 $\mathbf1_{y\in C}$ 和 $2\mathbf1_{y\in C}$，故四阶系数为 $(2/3)G(a,y)G(y,b)$。直接条件化单个自旋亦给 $C^{s1_y}_{ab}=G(a,b)-G(a,y)G(y,b)\tanh^2 s$，具有相同的四阶系数。

先保持 $a,b,E$ 固定取自由盒耗尽。由于 $|S_E|\le|E|$，括号中的四阶系数有仅依赖 $|E|$ 的常数上盖，故 (3) 下的流簇截断论证也适用于系数。此步直接对有限图的系数恒等式取极限。随后对无限格逐项增大 $E$ 并对 $b$ 求和。左侧的六点量非负，右侧的 $\Delta_C V(E)$ 和 $\Delta_C U(E)$ 都是固定非负阵列在 $E$ 各笛卡尔幂上的和，因而两侧均可用单调收敛。令 $\mathcal U(C)=\lim_{E\uparrow\mathbb Z^3}\Delta_C U(E)$，得
$$
 \frac{D_6}{24\chi}=\tfrac12\mathbb E_*\mathcal V(C)^2
                       +\tfrac1{12}\mathbb E_*\mathcal U(C),
 \qquad D_6=m_\beta^{(5)}(0).
$$
由 (1) 和 Paley–Zygmund 不等式，
$$
 \Pr_*\left(\mathcal V(C)\ge \frac{D}{4\chi}\right)
   \ge \frac{3D^2}{4\chi D_6}
   \ge c\frac{\sqrt g}{(1+\log_+(1/g))^{3/2}} .
$$
第二步为[同温六点积分上界 (3)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md)。在平方边际分支，此概率下界为 $r^{-o(1)}$ 或常数。直接去掉端点的代价超过 $D/(8\chi)$ 的概率至多 $16\chi^3/D=r^{-3/2+o(1)}$。因而仅计两端都在簇外的代价达到 $D/(8\chi)$ 的概率仍至少为上述下界的固定比例。这排除了由多项式稀有的流簇承担全部外部响应。

设 $M_\beta=r^3u_r^2/\chi$，只计两个端点都在 $C$ 外的代价为 $\mathcal V_{\rm out}(C)$。于是也有完全在原零场中检验的等价条件：沿一列温度 $A\ge a>0$，当且仅当存在固定 $c>0$ 使 $\Pr_*[\mathcal V_{\rm out}(C)\ge cM_\beta]\ge c$。必要方向由 $D/\chi=A M_\beta$、$A=g z^2$、$z\le C$ 及上面的概率界得到。充分方向是 (1) 的非负平均给 $A\ge2c^2$。

## 平衡自旋标号下的钉扎概率

固定点集 $P$，允许以任意标号 $\eta\in\{\pm1\}^P$ 钉扎。记原零场在 $P$ 上的自旋边缘律为 $\mu_P$；当 $C\cap P=\varnothing$ 时，删簇图的对应边缘律为 $\mu_P^{\setminus C}$。在有限图上 $\mu_P(\eta)>0$。给定标号后的截断协方差 $C_{ab}^\eta$ 满足
$$
 \frac{C_{ab}^\eta}{G_J(a,b)}
 =\mathbb E_{ab,0}\!\left[\mathbf1_{C\cap P=\varnothing}
                \left(\frac{\mu_P^{\setminus C}(\eta)}
                           {\mu_P(\eta)}\right)^2\right].              \tag{6}
$$
为证这一点，把 (3) 中的 $s1_E$ 换成 $P$ 上逐点独立的实场变量。非负分量上的随机流证明逐字成立。乘去两侧共同的原图矩母函数平方后，左边是两个有限自旋指数和的乘积之差，右边按有限个可能的 $C$ 求和，也是整函数。逐变量在全正实场开集上的等式唯一延拓到任意实场。改取 $h_i=s\eta_i$ 并令 $s\to+\infty$；最高指数的系数分别是原图、删后图选取指定标号的概率。若 $P$ 碰簇，删后图的最高指数严格较低，得到 (6)。固定 $P$ 在高温侧耗尽自由盒时，$\mu_P(\eta)$ 趋于严格正数（有限能量），删后图概率至多一。因而前述流簇直径截断亦适用于此式。任意标签的概率比可以大于一，故 (5) 中逐项的正性只用于钉正情形。

定义 $d_{\chi^2}(\nu\Vert\mu)=\sum_\eta(\nu(\eta)-\mu(\eta))^2/\mu(\eta)$。按原平衡标签 $\eta\sim\mu_P$ 平均 (6)，用 $\sum\nu^2/\mu=1+d_{\chi^2}(\nu\Vert\mu)$ 得
$$
 \mathbb E_{ab,0}\!\left[\mathbf1_{C\cap P=\varnothing}
                    d_{\chi^2}(\mu_P^{\setminus C}\Vert\mu_P)\right]
 =\Pr_{ab,0}(C\cap P\ne\varnothing)
    -\frac{G_J(a,b)-\mathbb E_{\mu_P} C_{ab}^{\eta}}{G_J(a,b)}
 \le\Pr_{ab,0}(C\cap P\ne\varnothing).                                \tag{7}
$$
最后一项的符号可逐点揭示 $P$ 上原自旋检验。给定已揭示标号，揭示新点 $y$ 使条件协方差的条件平均减少 $C_{ay}C_{by}/(1-m_y^2)$，因为两个条件均值都是二值变量 $\sigma_y$ 的仿射函数。这里的量都在已揭示标签下求值，FKG 使两个协方差均非负；未揭示点由有限能量有 $|m_y|<1$。因此每一步的平均损失均非负。[随机标号与钉正的比较](signed-pin.md)

最后令 $a=0$ 并以 $G(0,b)/\chi$ 抽取端点，再独立抽 Bernoulli$(p)$ 的 $P$，由 (7) 及 $\mathbb E_*|C|=\chi$ 有
$$
 \mathbb E_{p,*}\!\left[\mathbf1_{C\cap P=\varnothing}
                d_{\chi^2}(\mu_P^{\setminus C}\Vert\mu_P)\right]
 \le p\chi .
$$
在匹配密度此上界是 $r^{-3/4+o(1)}$。与 (2) 联用可见，删簇对全正标签概率的相对改变量可以在 $A$ 的尺度上被读出，而对原平衡标签平均的平方相对误差已比 $A$ 低一个幂次。

## 实场磁化率的正 Laplace 表示

在有限图及有限观测集合 $E$ 上固定 $C$，写 $u=s^2$ 和
$$
 R_C(u)=L_{J\setminus C}(\sqrt u,E\setminus C)^2/L_J(\sqrt u,E)^2.
$$
[实场增键公式和完全单调性](free-cube-turn.md)还有一个关于实际截断协方差的推论。沿场形 $1_E$，
$$
 -\frac{d}{du}\log R_C(u)=
 \sum_{y\in E}\frac{m_{J,y}(\sqrt u\,1_E)}{\sqrt u}-
 \sum_{y\in E\setminus C}\frac{m_{J\setminus C,y}(\sqrt u\,1_{E\setminus C})}{\sqrt u}
$$
是完全单调函数。确实，未删点的每个差由恢复铁磁键得到；被删点的每个原图单站项本身也是 Stieltjes 函数。因 $R_C(0)=1$，$-\log R_C$ 是在零取零的 Bernstein 函数。于是有非负的无限可分变量 $T_C$，条件于 $C$ 的 Laplace 变换正是 $R_C$。等价地可从导出测度直接构造：若上式等于 $d+\int_{(0,\infty)}e^{-u t}\,d\rho(t)$，则 $T_C$ 是漂移 $d$ 与 Lévy 测度 $d\rho(t)/t$ 的正随机变量。从零场系数读得
$$
 \mathbb E(T_C\mid C)=\Delta_C V(E),\qquad
 \operatorname{Var}(T_C\mid C)=\Delta_C U(E)/6 .
$$
由 (3)，在任何两个读出点上，截断协方差随场强平方完全单调。

在高温全格均匀场下，有一个非负随机变量 $T_\beta$ 满足
$$
 \frac{m'_\beta(h)}{\chi}=\mathbb E e^{-h^2 T_\beta},\qquad
 \mathbb E T_\beta=\frac{D}{2\chi},\qquad
 \mathbb E T_\beta^2=\frac{D_6}{12\chi}.                              \tag{8}
$$
可直接用全自由盒的均匀场磁化率并在两端求和。每个有限盒的归一化磁化率都是上述条件律的概率混合；其一阶矩按零场系数等于 $D_\Lambda/(2\chi_\Lambda)$，在固定高温有界，因而概率律紧。实轴上磁化率收敛（正实场解析，或按截断二点的 $G$ 上盖耗尽），变换唯一确定极限。无限态在零场解析，变换在零的前两阶导数即为 (8) 的矩。$T_\beta$ 的混合律本身无需假设无限可分。

由 (8) 从零积分，令 $\phi(v)=\int_0^1e^{-v s^2}ds$，则 $f(h)/\chi=\mathbb E\phi(h^2 T_\beta)$。由于 $1-\phi(v)\asymp\min(v,1)$，匹配场的真实损失相当于 $\mathbb E\min(h_0^2T_\beta,1)$。于是沿一列温度 $A$ 的固定正下界，等价于存在常数 $c>0$ 使 $\Pr(h_0^2T_\beta\ge c)\ge c$。这里的分布由每个温度的全部实场磁化率唯一确定，有限体积中可从零场有源分量按上述删除公式抽样。
