# 对一条原电流优化电荷及其随机删点试验

精确临界零场三维最近邻 Ising 全格自由二点记为 $G$。对任意非空有限格点集 $T$，记

$$
E_G(T)=\min_{\mu\ge0,\ \sum_{x\in T}\mu(x)=1}
\sum_{x,y\in T}\mu(x)G(x-y)\mu(y).
$$

选择一个边长 $L=2^J\ge2$ 的格点立方体包含 $T$，用连续二分的立方体格直到单个顶点，网格不需要随机平移。下面的树电阻给出 $E_G(T)$ 的双边常数估计。它也给原带源电流一个独立、可逐层生成的随机删点试验。

## 实际协方差与树电阻

设 $q(k)=G(ke_1)$，$u_0=q(0)$，$u_j=q(2^{j-1})$ 于 $1\le j\le J$。在每个边长 $2^j$ 的格盒 $B$ 记 $m_B=\mu(B)$，定义

$$
\mathcal T(\mu)=u_J+\sum_{j=0}^{J-1}(u_j-u_{j+1})\sum_{\ell(B)=2^j}m_B^2.
$$

存在绝对常数 $c,C>0$ 使每一份这样的电荷满足

$$
c\mathcal T(\mu)\ \le\ \sum_{x,y}\mu(x)G(x-y)\mu(y)\ \le\ C\mathcal T(\mu). \tag{1}
$$

写 $D(s)=\sum_{|x-y|_\infty\le s}\mu(x)\mu(y)$，$S_j=\sum_{\ell(B)=2^j}m_B^2$。MMS 将 $G(x-y)$ 夹在 $q(3|x-y|_\infty)$ 和 $q(|x-y|_\infty)$ 之间。将轴向单调函数按 $q(k)-q(k+1)$ 拆开，临界 $q(k)\to0$。对整数 $2^{j-1}\le k<2^j$，$j\ge1$，距离 $\le k$ 的两点所属格盒至多相邻，邻盒乘积用平方均值上界得 $D(k)\le27 S_j$。每枚 $2^j$ 盒再分至多 $8^3$ 个边长 $2^{\max(0,j-3)}$ 的子盒，同一子盒的点对满足 $3|x-y|_\infty\le k$，遂有 $D(\lfloor k/3\rfloor)\ge8^{-3} S_j$。在 $k=0$ 两边均为 $S_0$。从 $k\ge L/2$ 起用根盒，始终有 $8^{-3}\le D(\lfloor k/3\rfloor)\le D(k)\le1$。乘差值求和即为 (1)。整个比较不要求相邻尺度的 $q$ 有固定比值。

记 $e(T)=\min_\mu\mathcal T(\mu)$。根节点的代价系数为 $u_J$，其他第 $j$ 层节点为 $a_j=u_j-u_{j+1}$。删去不含 $T$ 的分支。叶子的单位能量为其系数，每个内部节点的单位能量为

$$
e_B=a_B+\left(\sum_{B'\ {\rm child\ of}\ B}e_{B'}^{-1}\right)^{-1}. \tag{2}
$$

这由将单位流按子树电导比例分配得到，根值就是 $e(T)$。遇到零能量子树可用代价加正数再取极限，或将全部入流分给零能量子树。与 (1) 联用，$e(T)\asymp E_G(T)$，允许 $T$ 逐条电流变化。

## 从一次命中到磁化源缺口

在[正四面体源实验](tetrahedron-contact.md)内，取固定内盒 $I\subset Q_{MR}=\Gamma$，包含红源、与外面相距至少 $\delta R$。蓝源也在距面固定比例处。取 $T=S_{\rm red}\cap I$，$L\asymp R$。由[自由盒内点估计](interior-point-correlation.md)，蓝色两枚源势在整个 $I$ 内均 $\asymp R^3h_R$，且 $q(L/2)\asymp h_R$。[SQ 在固定外倍数的下界](tetrahedron-occupation.md)

固定红记录，对蓝源加一份无源电流所得的源分量 $K$，用 $Z=\sum_{v\in T}\mu(v){\bf1}_{v\in K}$ 查询。单访和双访公式分别给 $E Z\ge c h_R$，$E Z^2\le C h_R \sum_{v,w}\mu(v)G(v-w)\mu(w)$。选 (2) 的树最优流，再用原单侧比较及三配对对称，原两条未增广奇分量的接触率满足

$$
p_o^\Gamma\ \ge\ c\,\mathbb E\,\frac{h_R}{e(S_{\rm red}\cap I)}. \tag{3}
$$

只截取红电流的可用顶点，路径本身可自由出入 $I$，比较对任意固定的外盒比例成立。原 SQ 包络给 $G(x-y)/h_R\le C_M [R/\sqrt{1+|x-y|_2^2}]^{3/2}$ 于该根盒；若 $R h_R$ 有正下界，红外界还允许用指数 $1$。相应归一化 Riesz 能量的倒数给 (3) 一个从下的可计算量。

现在为每个子盒独立抽一枚 Bernoulli 变量。第 $j+1$ 层到第 $j$ 层的边以概率 $u_{j+1}/u_j$ 开放，根恒开放。以 $W$ 表示与根连通的叶顶点，$\pi_j=u_J/u_j$ 为到某一节点的开通概率。对任意确定 $T$，

$$
\frac{u_J}{e(T)}\ \le\ \mathbb P(W\cap T\ne\varnothing)
\ \le\ \frac{2u_J}{e(T)}. \tag{4}
$$

确实，对测试电荷取 $Y=\sum_{x\in T}\mu(x){\bf1}_{x\in W}/\pi_0$，则 $EY=1$，$EY^2=\mathcal T(\mu)/u_J$，因为两条祖先线最小公共祖先在层 $j$ 时二访比为 $1/\pi_j$。取最优电荷并用二阶矩得下界。为得上界，按固定字典序排列树叶，令 $\nu$ 为命中时最左命中点 $X$ 的条件律，在 $Y$ 中取 $\mu=\nu$。给定 $X=x$，若 $y>x$，从两者最小公共祖先通往 $y$ 的后缀边独立于这个条件；若 $y=x$ 后缀为空。故

$$
1=EY\ \ge\ \mathbb P(W\cap T\ne\varnothing)
\sum_{x\le y}\frac{\nu(x)\nu(y)}{\pi_{\operatorname{lca}(x,y)}}
\ \ge\ \tfrac12\,\mathbb P(W\cap T\ne\varnothing)\,e(T)/u_J .
$$

这是有限树渗流与容量比较的直接证明。[Lyons–Peres，树渗流与容量](https://rdlyons.pages.iu.edu/prbtree/book.pdf)

给定 $W$ 后，从 $\Gamma$ 删去 $W\cap I$ 及其邻接边，剩余图仍取自由边界、同一 $\beta_c$。记 $C_{\rm del}(W)$ 为红端点按原系数取和的跨源二点，删除的端点计零，$C_\Gamma$ 为原跨源二点。完整记录的删域比较给

$$
\begin{aligned}
\mathbb E_W[1-C_{\rm del}(W)/C_\Gamma]
&\le\mathbb P(W\cap S_{\rm red}\cap I\ne\varnothing)\\
&\asymp\mathbb E_S[h_R/e(S_{\rm red}\cap I)]
\ \le C p_o^\Gamma. \tag{5}
\end{aligned}
$$

第一行因每条避开删点的原记录，在删后图中未归一化权重只会增大；GKS 给损失非负。第二行用 (3)、(4) 和 $u_J\asymp h_R$。[原记录的删域不等式](common-box-energy.md)

因此只须证明这个明确的、独立于电流的随机删点试验在无界 SQ 子列上损失固定比例的红跨源二点，即可推出原四区非高斯性。即使许多源记录命中 $W$，删后其他记录的权重仍可能增加；(5) 的第一项目前只作充分条件。

## 固定高温时，最优电荷仍须支付的能量

四个源与自由外盒照旧，$\beta$ 固定在 $(0,\beta_c)$。令 $I$ 包含红源的固定正比例邻域，$T=S_{\rm red}\cap I$。用 $K_p(v,w)=[R/\sqrt{1+|v-w|_2^2}]^p$ 定义最小单位能量 $E_p(T)$。在真实跨区端点混合下，以概率 $1-O_\beta(\exp(-c_\beta R^{1/3}))$，

$$
c_\beta\log R\le E_1(T)\le C\log R,\qquad
c_{\beta,p}R^{p-1}\le E_p(T)\le C_pR^{p-1}\quad(p>1\text{ 固定}). \tag{6}
$$

两项上界是确定性的。从红端点 $a$ 到另一端的原生路径必在 $I$ 中先后访问以 $a$ 为心的 $cR$ 个整数半径。在每个半径选一点，给它们等重电荷。不同层点距至少是层差，能量至多 $C_pR^{p-1}\sum_{j\le CR}(1+j)^{-p}$。

对第一个下界，令 $a,b$ 保持为实际端点。以同一红源加无源电流的分量上盖 $S$，其通过 $v$ 的概率为 $G_\Gamma(a,v)G_\Gamma(v,b)/G_\Gamma(a,b)$。两项分子由全格二点上盖。端点距面固定比例，故分母由六面像比较及全格 Ornstein–Zernike 渐近从下控制为 $c_\beta G_\beta(a-b)$。[有限自由面的指数余量](tetrahedron-contact.md)

记 $\xi_\beta$ 为逆关联长度范数，$\ell=[a,b]$ 为实线段。其支撑函数在球面切向上的曲率半径有统一正下界，故存在 $c_\beta>0$ 使 $\xi_\beta-c_\beta|\cdot|_2$ 凸。具体地，支撑函数的一阶齐次延拓在单位球面切空间的 Hessian 特征值为对偶凸体主曲率的倒数；光滑紧边界及严格正曲率保证这些值均有正下界，且径向 Hessian 为零。全空间的三角超额遂至少是欧氏三角超额的常数倍。若 $v\in Q_{MR}$ 距线段超过 $R^{2/3}$，后者至少为 $c R^{1/3}$。投影落在线段内时分别对两个平方根有理化即可，投影落在外面时超额至少为至较近端点的距离。因此 (方向一致的) 二点渐近将全部这类 $v$ 的访问概率之和上界为 $C R^C e^{-c_\beta R^{1/3}}$。缩小指数常数即知整条奇分量以所述概率留在该管中。[Campanino–Ioffe–Velenik，定理 A、B](https://arxiv.org/html/math/0111274)

在这件事上，任何尺度 $R^{2/3}\le t\le R$ 的二进格盒至多有 $C R/t$ 个与 $T$ 相交。任意单位电荷 $\mu$ 都有 $\sum_{\ell(B)=t}\mu(B)^2\ge c t/R$。对 $K_1$ 用 (1) 的同一格盒证明，径向系数在上述每层为 $\asymp R/t$，有 $\asymp\log R$ 层。层层相加得 (6) 第一项。对 $p>1$，固定亚临界 FK 簇体积有指数尾；除以两端原二点至少 $(\tanh\beta)^{C R}$ 后，原奇分量仍以概率 $1-e^{-c_\beta R}$ 满足 $|S|\le C_\beta R$。能量的对角部分至少为 $R^p/|S|$，给出第二项。[原生分量与亚临界体积尾](translated-path.md) · [Hutchcroft 的簇体积定理](https://arxiv.org/abs/1901.10363)

整个外盒中 $K_p$ 都有常数下界，故稀有事件也被控制。(6) 给 $\mathbb E[E_1(T)^{-1}]\asymp_\beta1/\log R$、$\mathbb E[E_p(T)^{-1}]\asymp_{\beta,p}R^{1-p}$。这里高温控制的是完全相同的几何核；临界式 (3) 对实际蓝色磁腿的估计仍在精确临界 SQ 尺度使用。
