# 真源根在未动外域留下的旋子热响应

2026-12-01，作者推导。固定三维临界自由 Ising 和原方差一的非负体磁源 $Y=a\cdot\sigma$，写 $d=-\kappa_4(Y)$、$F=Ga$、$h=\chi_R/R^3$。按 $a_o a_zG(o,z)$ 抽端点，再取有源、无源双电流的真根分量 $C$，余域为 $D=\Lambda\setminus C$。取磁源外相距宏观距离的体窗 $W$，$|W|\asymp R^3$，在该窗及其一个宏观余量上 $F_x\asymp\sqrt h$。以下先固定 $R$ 穷竭自由盒，再沿 $1<p_*<3/2$ 的严格二点记录取极限。令 $q(r)=G_c(0,re_1)$。下文的细管估计只需 $rq(r)\to0$；在此分支，任取 $1<a<p_*$ 就有 $q(r)\le C_a(1+r)^{-a}$。[远窗磁腿及温导的尺度输入](palm-thermal-saturation.md) · [严格记录上的热容上界 (4)](fusion-descent.md)

记 $b_x(H)=E_{\pi_H}c_x$ 为实际零场自由域 $H$ 的平衡旋子速度，$c_xdt=2dt+d[U_x,V_x]$，$x$ 仍在域中。固定整数 $\ell\ge2$，令 $e_x=\{x,x+e_2\}$。若 $d\to0$，则

$$
\begin{split}
 \liminf_R\frac1{\chi_R}\sum_{x\in W}
 E_C\!\left[\mathbf1_{\{\operatorname{dist}_\infty(x,C)>\ell\}}
   \big(G_\Lambda(e_x)-G_D(e_x)\big)\right]&>0,\\
 \liminf_R\frac1{\chi_R}\sum_{x\in W}
 E_C\!\left[\mathbf1_{\{\operatorname{dist}_\infty(x,C)>\ell\}}
   \big(b_x(D)-b_x(\Lambda)\big)\right]&>0 .
\end{split} \tag{1}
$$

下界允许依赖 $\ell$。第一行是观察键的真实平衡能量损失，第二行是同一站双绕数的交叉变差速率增量。在两项中，观察站及其 $\ell$ 邻域内的所有原键都保留。每个被计入的增量非负，所有观察站使用同一份真实穿孔外域。

## 一条完整细管将删域信号送到观察星

约定端点被删时 $G_D(u,v)=0$。令 $\Delta_{uv}=G_\Lambda(u,v)-G_D(u,v)$、$T_{uv}=\operatorname{Cov}_\Lambda(Y^2,\sigma_u\sigma_v)$。逐对删域恒等式和四阶累积量的定义给

$$
 E_C\Delta_{uv}=F_uF_v-\tfrac12T_{uv},\qquad
 \mathbb P_C(u\in C)=F_u^2 .
\tag{2}
$$

固定 $r$，对 $x\in W$ 取 $y=x+re_1$。令 $K_x$ 是这段轴向格路的闭二格邻域，$K_x^+$ 再加一层。保护集 $P_x=K_x^+\cup B_\ell(x)\cup B_\ell(y)$ 体积至多为 $C(r+1+\ell^3)$。在被触及的样本上 $\Delta_{xy}\le q(r)$，联合上界遂给

$$
 E_C[\mathbf1_{\{P_x\cap C\ne\varnothing\}}\Delta_{xy}]
    \le C (r+1+\ell^3) q(r)h .
\tag{3}
$$

先把 $r=r(\ell)$ 固定到此项至多是 $F_xF_y/4$ 的程度，再取 $R$ 充分大。细管的截面始终固定，半径 $\ell$ 的保护只需放在两端。

在 $K_x^+\cap C=\varnothing$ 的记录上，保持全体顶点，把所有接到 $C$ 的键从 $\beta_c$ 连续降至零。这个过程中 $K_x$ 的内部及越界键始终满强。对任一正在改变的键 $f$，它的两端均在 $K_x$ 外。任取 $K_x$ 内两枚不同站点 $i,j$，则

$$
 \operatorname{Cov}_{H_s}(\sigma_i\sigma_j,\sigma_f)
 \asymp_{\ell,r}
 \operatorname{Cov}_{H_s}(\sigma_{e_x},\sigma_f).
\tag{4}
$$

此处 $H_s$ 可已有任意穿孔或有边耦合降至零。证明用双层交换簇。给定 $K_x$ 外的两份自旋及外部 FK 键，成功配对须有两个处在相反重叠域的外部入口，其尾段分别接至 $f$ 的两端。反向给定这项外部事件，$K_x$ 是二顶点连通的实心格长方体。由 Menger 定理可把任意指定的两枚内点各用一条顶点不交路接至两个入口的某个排列。沿两路及越界边指定两副本符号和开键，有限热能给只依赖 $\ell,r,\beta_c$ 的正条件概率。各内点对的协方差都是同一事件的概率乘同一固定因子，得到 (4)。若给 $x$ 的一颗星单独取耦合 $\theta\in[\beta_c/2,\beta_c]$，同一比较仍成立。改有限条局域耦合时，两份自旋的密度比上下有界，外部条件边际亦可比，内部所需开键率保有正下界。[固定区域更换两端的交换簇比较](palm-hole-probe.md)

原图中，对源支撑的两个站点施同一手术并以非负系数加总，得 $T_{xy}\le C_{\ell,r}T_{e_x}$，因为磁源在 $K_x$ 外。对于每个细管未动的删域记录，沿正在降温的各键积分 (4)，得 $\Delta_{xy}\le C_{\ell,r}\Delta_{e_x}$。另用高温规范的准确速度 $b_x(H)=c_0 Z_{H-x}/Z_H$。令 $G_{H_s,\theta}$ 仅把 $x$ 星上的键调至 $\theta$。对远处的正在降温键 $f$，由对数配分函数微分，

$$
 -\partial_{J_f}\log b_x(H_s)
  =G_{H_s}(\sigma_f)-G_{H_s,0}(\sigma_f)
  =\int_0^{\beta_c}\sum_{\alpha\ni x}
           \operatorname{Cov}_{H_s,\theta}(\sigma_\alpha,\sigma_f)\,d\theta
  \ \ge\ c_{\ell,r}\operatorname{Cov}_{H_s}(\sigma_x\sigma_y,\sigma_f).
\tag{5}
$$

下界只取 $\theta\in[\beta_c/2,\beta_c]$ 和 $\alpha=e_x$。逐键积分便有 $\Delta_{xy}\le C_{\ell,r}[\log b_x(D)-\log b_x(\Lambda)]$。平衡平均速度有一致正上下界，对数差与速度差可比。对任何 $\operatorname{dist}_\infty(x,C)>\ell$ 的记录，逐键 GKS 使这两个近邻、速度损失均非负，即使细管的远端恰被触及。

令 $B_R(\ell)$ 为 (1) 任一行在取极限之前的量。由 (2)–(5)，求和后得到同一形式的无条件二择

$$
 c_\ell\ \le
 \frac{C_\ell}{\chi_R}\sum_{x\in W}T_{e_x}+C_\ell B_R(\ell)
 \ \le\ C'_\ell d\,[1+\log(1/d)]^2+C_\ell B_R(\ell).
\tag{6}
$$

最后一式在 $d$ 足够小时使用已有同磁源温导定理，有限盒误差按上述穷竭消除。若在任何所选固定 $\ell$ 上能使共同外域实测的 $B_R(\ell)\to0$，(6) 给原 Binder 正下界。若 $d\to0$，它给 (1)。[真实删域公式](source-geometry.md) · [热容与同磁源温导 (1)](fusion-descent.md)

两端保护也可以随 $R$ 增长。取同一正磁源两次，原图热核的 Gram 式为 $T_{uv}=F_u F_v\|w_u-w_v\|^2$，其中各 $w_u$ 是单位向量。沿 $r$ 步格路使用平方三角不等式，再平移求和，每条键至多使用 $r$ 次。窗内磁腿上下同阶，得到 $\sum_{x\in W}T_{x,x+re_1}\le C r^2\chi_R d[1+\log(1/d)]^2$。令 $r=r_R\to\infty$、$r=o(R)$，且 $r^2d[1+\log(1/d)]^2$ 小于一个固定的足够小常数。取任一 $1<a<p_*$ 和 $\ell=o(r^{a/3})$。由 (2)、(3) 有

$$
 \frac1{\chi_R}\sum_{x\in W}E_C\!
   \left[\mathbf1_{\{P_x\cap C=\varnothing\}}\,
          \Delta_{x,x+re_1}\right]\ \ge\ c>0 .
\tag{6a}
$$

这个下界对已增长的两测点距离和两端保护厚度一致。若一定要测最近邻键或单站速度，(4) 的代价可取 $\exp(Cr)$，因为区域的宽度固定、指定的局部符号和所需开键均只有 $O(r)$ 枚。对于固定 $\ell$ 在 (3) 取 $r$ 为足够大常数倍的 $(1+\ell)^{3/a}$，则 (1) 的下界可取 $c_a\exp[-C_a(1+\ell)^{3/a}]$。这些常数没有作数值优化。[磁腿相同的 Gram 式是原两源式 (2) 的特例](dynamic-wick-square.md)

实际上可把第二行拆成外部速度间的正协方差。逐点按任意次序删 $z\in C$，$H_z$ 为删该点前的域。当 $\operatorname{dist}_\infty(x,C)>\ell$，$x,z$ 不相邻，旋子乘积精确消去两颗不重叠的星，故

$$
 b_x(D)-b_x(\Lambda)=\sum_{z\in C}
       \frac{\operatorname{Cov}_{\pi_{H_z}}(c_x,c_z)}{b_z(H_z)} .
\tag{7}
$$

每一项均非负。(1) 由此排除了尺度 $\chi_R$ 的全部热变化只由观察星或其固定邻域的缺键产生的解释。各步的速度可由同站两份真实布朗绕数在任一确定时长的协方差读取。[旋子的同时消星与布朗读数 (1)、(3a)](rotor-speed-energy.md)

当 $\operatorname{dist}_\infty(x,C)>2$ 时，还可作与距离无关的局部换算。对 $x+[-1,1]^3$ 使用 (4)，右边只保留固定的 $e_x$。在 (5) 中降单星 $\theta$ 至零，双自旋及越界开键的未归一有限修改给温导相对满强上界，在右半温区另有下界。积分得到

$$
 b_x(D)-b_x(\Lambda)\asymp_{\beta_c} \Delta_{e_x}.
\tag{7c}
$$

由 (2) 可知 (1) 两行在根平均下也都至多为 $\chi_R$ 的常数倍。

## 同根稀化的二阶费用

限制到 $C\cap W$ 同一个棋盘色的点集 $P_C$，逐点独立以概率 $\rho$ 保留，得到 $S$。采用旋子的高温配分函数规范，记 $Z_{-A}=Z_{\Lambda\setminus A}$，定义不可加部分

$$
 J(S)=\log(Z_{-S}/Z)-\sum_{z\in S}\log(Z_{-z}/Z).
$$

以任意次序添加缺点，对一个 $x$ 的增量和它在原图的单点增量作差。再用 (7) 的消星恒等式，对 $\log b_x$ 逐个展开此前添加的 $z$。所得每项准确为 $\log[1+\operatorname{Cov}_{\pi_H}(c_x,c_z)/(b_x(H)b_z(H))]$，$H$ 是当时同一个已经穿孔的域。所有项非负。在任何这样的 $H$ 中，两颗星零场温导的逐项上盖加上 Lebowitz 交叉乘积界给

$$
 0\le J(S)\le C\sum_{\{x,z\}\subset S}
      q\bigl((|x-z|_\infty-2)\vee0\bigr)^2,\qquad q(0)=1 .
\tag{7a}
$$

同棋盘色保证两星无公共边，近距离上界只需有限常数。对真根二访概率使用 $2F_xG(x,z)F_z$，再对独立稀化取均值。由于 $a>1$ 时 $\sum_{r\ge1}r^2(1+r)^{-3a}<\infty$，得

$$
 0\le E J(S)\le C\rho^2\chi_R,\qquad
 E J_{>L}(S)\le C_a\rho^2\chi_R(1+L)^{3-3a}.
\tag{7b}
$$

$J_{>L}$ 指上述确定次序展开中仅保留 $|x-z|_\infty>L$ 的正项。若 $\rho=\lambda/(\chi_R^2/R^3)$，与期望孔数 $\asymp\rho\chi_R$ 相比，不可加费用至多为 $O(\rho)$。这控制真实共同外浴的零场对数配分函数。对磁化平方再求两次外场导数需要混合热响应，(7b) 本身没有其符号。

还可在 $\rho=\rho_R\to0$ 时确定这项的首个系数。记 $P_0$ 为 $W$ 中所选棋盘色的全部站点，$I_{xz}^\Lambda=\log[1+\operatorname{Cov}_{\pi_\Lambda}(c_x,c_z)/(b_x(\Lambda)b_z(\Lambda))]$。则

$$
 \frac{E J(S)}{\rho^2\chi_R}=
   \frac1{\chi_R}\sum_{\substack{x,z\in P_0\\x<z}}
            \mathbb P(x,z\in C) I_{xz}^\Lambda+o(1).
\tag{7d}
$$

顺序 $<$ 任意固定。先固定 $L$；公式两侧的 $|x-z|_\infty>L$ 部分均受 (7b) 控制。对于近对，条件于根以及两点被留取，先前的孔碰到 $B_K(x)$ 的概率至多为 $C\rho K^3$。未碰到时，中间域包含这只完整盒。删点配分比可在普通 Ising 中读作有限个邻键因子 $(1+t\sigma_e)^{-1}$ 的乘积均值，同棋盘的双星也可这样读取。这些是内部有限个自旋的偶函数。将它们作 Walsh 展开，逐个偶单项用 GKS 夹在 $B_K(x)$ 与无限自由格的对应矩之间。对固定 $L$，先 $R\to\infty$ 再 $K\to\infty$，有限个矩的误差对所有这样的中间域均趋零，配分比的分母一致有正下界。所有近对的二访概率之和至多为 $C_L\chi_R$。最后 $L\to\infty$ 即得 (7d)。

(7d) 的主项在正的两个常数之间。上界已证。下界取 $z=x+e_1+e_2$，两站为同色方格对角，由下文 (9) 有 $\mathbb P(x,z\in C)\ge c h$。在真实观察区域内，每对这样的 $I^\Lambda_{xz}$ 有正的统一下界。确实选方格的两条对边为各自的热键，两副本沿方格两侧取相反重叠色，再令另两条边的相应交换簇键开启，就实现这两颗星的温导正事件。只需指定固定枚数的符号与开键，且两颗星的耦合均可限在 $[\beta_c/2,\beta_c]$；于是两星对数配分差有固定正下界。取 $\asymp R^3$ 个平移即证。此结论解释了稀释展开的二阶效应确由可测的共同浴速度协方差给出，并同时限定将零场热费用直接当作磁方差损失的推理范围。

## 原重叠热标记的补偿

取两份独立原自旋 $\sigma,\tau$，$O_i=\sigma_i\tau_i$。把联合律按 $L=(Y_\sigma+Y_\tau)^2/2$ 标记，原方差规范给 $EL=1$、$EL^2\le C$。用 $P$ 记原重叠律，$g(O)=E[L\mid O]$ 为标记重叠的密度。在正标记的真根表示中，$O_i=+1$ 于 $C$，根外整体服从两份独立 $D$ 自由自旋的逐点乘积。对任意两个不同标号 $i,j$，写 $G=G_\Lambda(i,j)$，有

$$
 E_{\rm mark}(O_iO_j)=G^2+G T_{ij}
    =\mathbb P(i,j\in C)+E_C G_D(i,j)^2 .
\tag{8}
$$

第一项展开磁化平方并用原单层反演对称，第二项条件于真根。结合 (2) 消去 $T_{ij}$，得到一个逐对的二访亏损恒等式和双边界

$$
 \mathbb P(i,j\in C)+E_C\Delta_{ij}^2=2G F_iF_j,\qquad
 GF_iF_j\le\mathbb P(i,j\in C)\le2GF_iF_j .
\tag{9}
$$

下界用 $\Delta_{ij}^2\le G\Delta_{ij}$ 及 $T_{ij}\ge0$。带有两个不同标记的公式在 $i=j$ 时按同点约定也成立。对于一条真键 $e=ij$，(8) 将标记热预算逐项写成

$$
 \begin{split}
 (1-G^2)\mathbb P(i,j\in C)
    ={}&G^2\mathbb P(|\{i,j\}\cap C|=1) +G T_{ij}\\
       &+ E_C\!\left[\mathbf1_{\{i,j\notin C\}}
                           (G^2-G_D(i,j)^2)\right].
 \end{split}\tag{10}
$$

根内边被正着色后贡献完全相同的符号，是左端唯一的正补偿。跨界边、根外净损失以及原已知的正磁热响应出现在右端。对 (1) 中的未动观察键有 $G_D(e)\ge\tanh\beta_c$，所以在 $d\to0$ 时，(10) 的最后项仅保留离根超过 $\ell$ 的那些记录、再对 $e_x$ 求和，就已至少为 $c_\ell\chi_R$。原热响应 $\sum G T_{e_x}=o(\chi_R)$。根内键数量的期望确能付出这一量级，因为 (9) 与 $F_x^2\asymp h$ 给每条真键的两访概率上下同阶于 $h$。这量化了共同外部热质量与原正标记热质量间的补偿。[正、负平方标记的条件染色](root-overlap-channel.md)

最短的符号证书只计 $O_i=O_j=-$ 的邻键。在正标记中，两端必在 $D$。但这枚指示与纯态的均值差准确等于 $(G T_{ij}-F_i^2-F_j^2)/4$，因为 $E_{\rm mark}O_i=F_i^2$。两个线性重叠项合计已经有 $\chi_R$ 的量级。更一般，任意两符号实读数写成 $A+B O_i+C O_j+D' O_iO_j$。若保留同号的外域热亏损 $D'>0$，并要求全为正的根内记录读数不超过纯态均值，则必有 $B+C\le-D'(1-G^2)$。对于固定最近邻平移、固定有界系数和 $D'>0$，这一约束给整窗一个负的 $\chi_R$ 阶标记均值差，因为 $\sum_{x\in W}F_x^2\asymp\chi_R$，而两平移窗只在 $O(R^2)$ 个边界站点不同。$G$ 逐边一致小于一来自单站有限热能。在 $d\to0$ 时 $\sum_xG T_{e_x}=o(\chi_R)$。由标记密度的有界 $L^2$ 范数，这类读数的纯态中心化标准差必须至少为 $c\chi_R$。因此单条热键的两符号校准无法兼得上述根内上限和纯热容的集中精度。

## 只读符号的可执行遮罩

给定一个候选根 $C$，只在远离它的观察键读取

$$
 H(C,O)=\sum_{\substack{x\in W\\\operatorname{dist}_\infty(x,C)>\ell}}
                 [O_xO_{x+e_2}-G_\Lambda(e_x)^2].
\tag{11}
$$

若先抽真根 $C$、再给全部站点独立于它的一份原重叠 $O\sim P$，则 $EH=0$，且 $\operatorname{Var}H=o(\chi_R^2)$。确实在原律中不同键重叠的协方差为 $\langle\sigma_e\sigma_f\rangle^2-\langle\sigma_e\rangle^2\langle\sigma_f\rangle^2$，非负且至多为两倍原热键协方差。每个确定子集的中心化热和的方差均受全窗原热和上盖，可在根的条件下使用。这一步使用 $d\to0$ 及 (6) 所引热容定理。

令 $\widehat P$ 为正标记的根、符号联合律。在同一测试上，$E_{\widehat P}H\le-c_\ell\chi_R$，由 (1)、(8) 的条件根外律得到。并且存在 $v_\ell,w_\ell>0$，使在充分大的记录上

$$
 \widehat P(H<-v_\ell\chi_R)\ge w_\ell .
\tag{12}
$$

设 $H_{\rm all}=\sum_{x\in W}(O_xO_{x+e_2}-G_\Lambda(e_x)^2)$。由纯热容及 $\|g\|_2\le C$，$E_{\widehat P}|H_{\rm all}|=o(\chi_R)$。而 $|H-H_{\rm all}|$ 至多为 $C_\ell|C\cap W^{+\ell}|$；这里 $W^{+\ell}$ 表示加厚 $\ell$ 的窗。由二访界、$\sup F_x^2\le Ch$ 及定比窗的易感率比较，这个数的二阶矩为 $O_\ell(\chi_R^2)$。于是 $-E_{\widehat P}H\le v_\ell\chi_R+o(\chi_R)+C_\ell\chi_R\sqrt{\widehat P(H<-v_\ell\chi_R)}$。选小 $v_\ell$ 得 (12)。

相同论证应用于 $A(C)=-E_{\widehat P}[H\mid C]\ge0$，因为它至多为 $E_{\widehat P}[|H_{\rm all}|\mid C]+C_\ell|C\cap W^{+\ell}|$，期望又至少为 $c_\ell\chi_R$。故至少固定正比例的真根实现有 $A(C)\ge v'_\ell\chi_R$。未动真键的 $G_D$ 有固定正下界，配合 (7c)，同一批根上的实际共同外域热键损失和旋子速度增量均达到 $\chi_R$ 量级的下界。

只给一份符号快照 $O$ 也可以实行同一遮罩。用正标记的精确有限盒后验核 $K(O,dC)=\widehat P(dC\mid O)$ 抽一个候选根，对 $O$ 和它计算 (11)。该核可以逐集加权求得。候选 $C$ 的权重是其先验概率乘 $\mathbf1_{\{O|_C=+\}}$，再乘 $D$ 上独立双自旋重叠取得指定符号图的概率，最后归一。在标记概率零的输入上任取核的延拓。对纯态符号也运行同一核，得到的联合律记为 $P K$。按构造

$$
 \frac{d\widehat P}{d(P K)}(O,C)=g(O),\qquad
 (P K)(H<-v_\ell\chi_R)\ge w_\ell^2/\|g\|_2^2 .
\tag{13}
$$

因此即使实际算法只能使用符号和新的取样硬币，纯态下这种后验遮罩也会以固定正概率留下尺度 $\chi_R$ 的负偏差。把确定遮罩的纯热容集中应用给这张数据选择的遮罩，会漏掉 (13)。

还可以只给出遮罩本身及所保留的真键读数，比较正标记共同外浴与独立纯态、独立同律根的参考实验。两边由这些数据都能计算 (11)。令 $u_R=d[1+\log(1/d)]^2$、$\alpha=(3-2p')/(3-p')>0$，其中 $p_*<p'<3/2$ 是所用记录的包络指数。纯态热容界给参考实验中 (12) 的事件概率至多为 $C_\ell u_R^\alpha$。二元相对熵的数据处理便给上述两个数据律之间的相对熵下界 $c_\ell\log(1/u_R)-C_\ell$。它测得共同外域的改变；同一后验遮罩应用于纯态的实验则服从 (13)。[原热容的定量指数 (4)](fusion-descent.md)

用有限分辨率的整窗热资料，反而能上盖距根很远的真实外浴。将 $W$ 的观察站分为边长 $L$ 的方格，共 $M\le C(1+R/L)^3$ 格。给每格 $B$ 记 $H_B=\sum_{x\in B\cap W}(O_xO_{x+e_2}-G_\Lambda(e_x)^2)$。纯态各键之间的协方差非负，故 $\sum_B\operatorname{Var}_P H_B\le\operatorname{Var}_P H_{\rm all}\le C\chi_R^2 u_R^\alpha$。按正标记计，下式同时对全部格块成立，

$$
 E_{\widehat P}\sum_B|H_B|
 \le\|g\|_2\sum_B\sqrt{\operatorname{Var}_P H_B}
 \le C\chi_R\sqrt{M u_R^\alpha}.
$$

在 $C$ 避开 $B$ 加一层的实现中，给定 $C$ 的 $H_B$ 均值恰是该块全部共同外域平方键损失的负值。若 $x$ 与 $C$ 的距离大于 $L+1$，则含 $x$ 的格块加一层必未被触及。由各项损失非负、$G_D(e_x)\ge\tanh\beta_c$ 及 (7c)，对 $3\le L\le R$ 得

$$
 \frac1{\chi_R}E_C\!\sum_{\substack{x\in W\\
          \operatorname{dist}_\infty(x,C)>L+1}}
   [b_x(D)-b_x(\Lambda)]
 \ \le\ C(R/L)^{3/2}u_R^{\alpha/2}.
\tag{13a}
$$

同一上界适用于真实邻键的净损失，无需推测根是否经过给定格块。在 $d\to0$ 时可取 $L_R/R\to0$ 且 $L_R/(R u_R^{\alpha/3})\to\infty$；例如取 $\lceil R\max\{u_R^{\alpha/6},R^{-1/2}\}\rceil$。距根超过 $L_R+1$ 的热预算便为 $o(\chi_R)$。结合 (1) 及其正概率版本，对任一**固定** $\ell$，至少固定正比例的真根在 $\ell<\operatorname{dist}_\infty(x,C)\le L_R+1$ 的共同外浴中产生 $c_\ell\chi_R$ 的真实旋子速度净增量。这里 $c_\ell$ 依赖固定内半径。

事实上可以逐空间位置估计原标记的补偿。令 $H_i=\mathbf1_{\{i\in C\}}$。对每个观察键 $e=xy$，在 $x/R$ 放置下列两种质量，各自除以 $\chi_R$，得到共同外域的正测度 $\mu_C$ 与可仅从根的几何求出的有符号测度 $\nu_C$，

$$
 \mathbf1_{\{x,y\notin C\}}[G_e^2-G_D(e)^2],\qquad
 (1+G_e^2)H_xH_y-G_e^2(H_x+H_y).
$$

在任何一格上，$\chi_R(\nu_C-\mu_C)(B/R)=E_{\widehat P}(H_B\mid C)$。而 $E_C(\|\mu_C\|_{\rm TV}+\|\nu_C\|_{\rm TV})\le C$，几何项由一访和有界度控制，外域正项用 $G_e^2-G_D(e)^2\le2\Delta_e$ 及 (2)。将任一有界 Lipschitz 测试在每格替换为一个取值，统一误差至多为 $C(L/R)(\|\mu_C\|_{\rm TV}+\|\nu_C\|_{\rm TV})$。因此

$$
 E_C\sup_{\|f\|_\infty\le1,\ {\rm Lip}(f)\le1}
       |(\mu_C-\nu_C)(f)|
 \le C\left[\frac LR+(R/L)^{3/2}u_R^{\alpha/2}\right]
 \le C'\bigl[u_R^{\alpha/5}+R^{-1}\bigr],
\tag{13b}
$$

最后取 $L=\max\{3,\lceil R u_R^{\alpha/5}\rceil\}$。由此，$d\to0$ 时这两份随机测度有共同的宏观极限点。每个这样的极限都是正测度；由于 $\nu_C$ 的正部逐点由 $\chi_R^{-1}H_x$ 上盖，极限也受同一份根占据测度的联合极限支配。外浴热亏损在微观上发生在仍存的真实邻键上。

特别令 $z_R=E_C\sup_{0\le f\le1,\ {\rm Lip}(f)\le1}[-\nu_C(f)]_+$。由于 $\mu_C$ 为正，得到只依赖真根几何及原二点函数的 Binder 检验

$$
 d[1+\log(1/d)]^2\ \ge\
       c[z_R-C/R]_+^{\,5/\alpha}.
\tag{13c}
$$

若测试 $0\le f_R\le1$ 是预定的，即使它随格距改变，可直接把带权原热和的方差上盖为全窗热容，得到 $E_C[-\nu_C(f_R)]_+\le C u_R^{\alpha/2}$。正部在逐根计算之后再作平均至关重要。对于平滑空间测试，主项近似为定向内部近邻对数乘 $1+G(e_2)^2$，再减去根点数乘 $2G(e_2)^2$，两端的平移只差一个格距。若能在正概率的带质量窗口中证明该定向近邻比例低于 $2G(e_2)^2/(1+G(e_2)^2)$ 并保有固定归一差额，(13c) 即给原 Binder 正下界。本文证明的是这一可直接采样的充分条件。

有一个无需后验且对整体反号不变的符号证书。围绕源外的某一小块，取相邻的两个完整方壳，要求 $O$ 在内壳恒为 $\varepsilon$、在外壳恒为 $-\varepsilon$，两个取向均接受。已知正根从壳外起步且在根上 $O=+$，这个证书使它无法进入内壳包围的核心。另一方面用 $(\sigma,O)$ 表示双自旋，最近邻权为 $\exp[J\sigma_i\sigma_j(1+O_iO_j)]$。给定两壳取向，穿过这两层之间的每一条键权均为一。两侧的双自旋条件律严格因子化，原试验磁源在外，重标记的平方权也全在外侧。对于只读核心的任意偶重叠测试 $f$，内侧整体翻转一份副本使两种壳取向给出同一常数 $m_f$。因此 $1_{\rm 证书}(f-m_f)$ 的条件均值在纯态及正标记两边都严格为零。这类证书虽可靠地拿掉根内正补偿，也在同一物理测量中切断热传递。

## 根的连通性迫出的壳对净损失

汇总一层壳上所有方向，(8) 中的正补偿还给出逐根的外域约束。记 $\mathcal S_r=\{(x,y):x\in W,\ |x-y|_\infty=r\}$，两端有序。令

$$
 A_{r,\ell}(C)=\sum_{\substack{(x,y)\in\mathcal S_r\\
           \operatorname{dist}_\infty(\{x,y\},C)>\ell}}
        [G_\Lambda(x,y)^2-G_D(x,y)^2] .
$$

给定每个固定 $\ell$ 和任意 $\varepsilon>0$，可先选固定 $r$ 足够大，使 $d\to0$ 的严格记录上

$$
 A_{r,\ell}(C)\ge |C\cap W|-\varepsilon|C\cap W^{+(r+\ell)}|
                       -Z_{r,R}(C),\qquad E_C |Z_{r,R}|=o_r(\chi_R).
\tag{14}
$$

证明先对纯态总壳热读数 $H_r=\sum_{\mathcal S_r}(O_xO_y-G_\Lambda(x,y)^2)$ 估计方差。两个距 $r$ 的端点可用宽度固定、长度 $O(r)$ 的格长方体或含两者的固定立方体连接。对空间分离的两对端点，在两端区域各用一次 (4) 的固定区手术，原单层热协方差由两条指定邻键的热协方差乘 $C_r$ 上盖。重叠热协方差至多为那份单层协方差的两倍。两个端点区域相邻的配对在固定 $r$ 时仅有 $O_r(R^3)$ 组。每个指定邻键的使用次数也有 $r$ 控制，得 $\operatorname{Var}_P H_r\le C_r[\operatorname{Var}_\Lambda E_{W^{+O(r)}}+R^3]=o_r(\chi_R^2)$。这里 $E$ 计该窗的所有真实热键，$R^3/\chi_R^2\to0$。取 $Z_{r,R}=|E_{\widehat P}(H_r\mid C)|$，由 $\|g\|_2\le C$ 得 (14) 中的误差。

对 (11) 之前的条件染色式逐对求和，现在有

$$
 \sum_{\mathcal S_r}(G_\Lambda^2-G_D^2)
       =\sum_{(x,y)\in\mathcal S_r}\mathbf1_{\{x,y\in C\}}
                         -E_{\widehat P}(H_r\mid C).
$$

对于 $x\in C\cap W$，从 $x$ 沿同一连通 $C$ 走向真实源，必穿过距 $x$ 正好 $r$ 的一枚站点，因为源的支撑在宏观远处。因此右边的内对数至少为 $|C\cap W|$。删掉离根过近的候选对时，每一对的平方损失至多为 $q(r)^2$。每一距根点至多 $\ell$ 的端点至多对应 $C(1+r)^2$ 个相配端点，故所丢失的总量至多为 $C(1+\ell)^3(1+r)^2q(r)^2 |C\cap W^{+(r+\ell)}|$。由 $r q(r)\to0$ 预选 $r$ 使系数小于 $\varepsilon$，得到 (14)。对固定 $r,\ell$，$E_C |C\cap(W^{+(r+\ell)}\setminus W)|=O_{r,\ell}(\chi_R/R)$。所以外域平方热亏损由真实根在窗内的质量直接下盖，系数可预先任取到一以下。这个壳对测试对两个远离根的测量站设限；(6a) 还保护两者之间的一条细管。

式 (6) 留下的物理问题是，真源根外的速度增量是否确实能在所有大尺度维持所需量级。标记的根内正项及后验遮罩各自有足够大的预算，当前估计尚未得到原 Binder 的固定正下界。
