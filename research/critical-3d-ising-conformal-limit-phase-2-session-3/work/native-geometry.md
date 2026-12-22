# 原始双电流的偶边簇截断与固定窗口几何

日期：2026-10-28（America/Los_Angeles）。本单元基线：`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`。状态：作者推导；没有声称独立复核或文献首创。

本稿服务于 [方向 3](../input/direction.md) 的原始双电流事件。得到的是一个对原始源与奇偶配置一致的误差估计：在固定物理窗口内，可删除独立偶边补充中顶点数超过 $C\log R$ 的簇；原始连接事件的加性误差为 $O(R^{-\kappa})$，且没有添加无源电流。再结合本批 [pin-budget.md](pin-budget.md) 的实际衰减下界 PB28，取 $\kappa>2$ 可使这个原源平均误差为 $o(B_R)$，即使 $B_R\to0$ 也成立。这仍没有给宏观相互作用的正下界。

来源边界需要先说明。Phase 1 的 [native-collision-bridge.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-collision-bridge.md)，以下简称 NB，已经证明了原始 parity/偶边分解、$5p<1$、确定性双种子的指数屏蔽、分枝过程质量尾，以及合法但罕见的条件化反例。本稿完整读取该稿，保留其归属。本批增加的是其小簇估计对**任意原始奇偶背景、整个固定窗口的耦合误差**的应用，以及相应的局部连接、源加权、外盒极限与相对误差边界；不把 NB 的结果重新登记为新发现。

## 1. 固定模型与精确原始分解

先取有限自由盒 $H\subset\mathbb Z^3$，每条最近邻边的耦合为 $\beta_c=\beta_c(\mathbb Z^3)$。两个电流的源分别为 $A_1,A_2$；在四标记实验中，$A_1=\{a\}\triangle\{b\}$、$A_2=\{c\}\triangle\{d\}$。重复标记仍保留物理位置，只在奇偶源集合中相消。

记

$$
w(n)=\prod_{e\in E(H)}\frac{\beta_c^{n_e}}{n_e!},\qquad
\zeta_i=\{e:n_{i,e}\text{ 为奇数}\},\qquad t=\tanh\beta_c.
\tag{NG1}
$$

对单色电流直接求和给出

$$
\mathbb P^{A_i}_H(\zeta_i=F)
=\frac{t^{|F|}\mathbf1_{\{\partial F=A_i\}}}
 {\sum_{\partial F'=A_i}t^{|F'|}}.
\tag{NG2}
$$

给定 $\zeta_i$，所有边计数条件独立。奇边必占据；偶边计数为零的概率是 $1/\cosh\beta_c$。因此可在所有边上独立生成 $\mathcal B_i$，每条边以 $1-\operatorname{sech}\beta_c$ 的概率开通，且使 $\mathcal B_i$ 独立于全部源标记和两个奇偶图。单色支撑的条件分布为 $\zeta_i\cup\mathcal B_i$。在奇边上，额外 Bernoulli 变量只是无关的辅助随机性。

令

$$
O=\zeta_1\cup\zeta_2,\qquad
\mathcal B=\mathcal B_1\cup\mathcal B_2,\qquad
p=1-\operatorname{sech}^2\beta_c=t^2.
$$

于是有精确的支撑耦合

$$
\boxed{\quad
\operatorname{supp}(n_1+n_2)\ \overset{\rm law}=\ O\cup\mathcal B,
\qquad \mathcal B\sim\operatorname{Ber}(p)^{E(H)},
\qquad \mathcal B\perp(\text{标记},\zeta_1,\zeta_2).
\quad}
\tag{NG3}
$$

这是原来两条电流的支撑表示；没有第三条或第四条电流。$O$ 含**全部**奇边分量，包括不含任何源的分量。不能把它换成两条选择的源路径。

公开文献中的无源版本见 Klausen, *On monotonicity and couplings of random currents and the loop-O(1)-model*, [arXiv:2006.15897v2](https://arxiv.org/pdf/2006.15897v2)，式 (2)、(4)。NG1–NG3 的直接 $\sinh/\cosh$ 计算同时证明这里所需的带源版本。仓库中相同带源分解还见 NB 的 NB3 及 [frozen-parity-connection-flow.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/frozen-parity-connection-flow.md)，式 (1)–(3)。

## 2. 偶边簇具有统一指数尾

删除三维模型的层间耦合，留下独立二维平面。有限体积非负场铁磁单调性，依次经过体积极限与场趋零，给出

$$
\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)
=\tfrac12\log(1+\sqrt2).
\tag{NG4}
$$

二维临界值是 Beffara–Duminil-Copin, [*The self-dual point of the two-dimensional random-cluster model is critical for $q\ge1$*](https://arxiv.org/html/1006.5073v2)，Theorem 1 的 $q=2$ 特例，结合 $p_{\rm FK}=1-e^{-2\beta}$。本次核对了该原始论文的定理陈述与 $q=2$ 说明；不把其二维交叉性质用于三维。

所以

$$
p\le p_*:=3-2\sqrt2,\qquad
\rho:=5p\le\rho_*:=15-10\sqrt2<1.
\tag{NG5}
$$

这些数是**条件偶边补充**的参数。NG5 不声称原电流、奇偶图或它们的分量商图是次临界独立渗流。

### 命题 NG-A：半径与质量尾

令 $C_{\mathcal B}(v)$ 为 $v$ 的纯 $\mathcal B$ 簇，包含孤立根。在任意有限立方格子图、任意固定源与奇偶配置下，对整数 $\ell\ge1$，

$$
\mathbb P\{\text{存在从 }v\text{ 出发、长 }\ell\text{ 的自避免 }\mathcal B\text{ 路径}\}
\le \frac65\rho_*^\ell.
\tag{NG6}
$$

此外存在只依赖 $p_*$ 的 $s_*>1,A_*<\infty$，使

$$
\mathbb E\,s_*^{|C_{\mathcal B}(v)|}\le A_*,\qquad
\mathbb P\{|C_{\mathcal B}(v)|>m\}\le A_*s_*^{-m}.
\tag{NG7}
$$

可以明确取

$$
s_*=e^{1/200},\qquad A_*=e^{43/200}.
\tag{NG8}
$$

**证明。** 长 $\ell$ 的自避免路径至多 $6\cdot5^{\ell-1}$ 条，且每条全开概率不超过 $p_*^\ell$，故有 NG6。这里数的是长度恰好 $\ell$ 的初段，不必再对更长路径求和。

对 NG7，以根开始逐边探索 $\mathcal B$ 簇。根至多有六个新边试验；每个后来发现的顶点至多有五个，因发现它的边已读。补上未使用的独立试验后，簇大小由一个根后代数为 $\operatorname{Bin}(6,p_*)$、其他后代数为 $\operatorname{Bin}(5,p_*)$ 的分枝树总顶点数控制。这个比较只探索 $\mathcal B$，不探索 $O\cup\mathcal B$。

以下给出指数矩的具体常数。取 $h=6/5$。因为 $p_*<7/40$、$\log(1+x)\le x$、$\log(1+x)\ge x-x^2/2$ 对 $x\ge0$ 在这里适用，

$$
\log\{s_*(1-p_*+p_*h)^5\}
\le\frac1{200}+p_*
<\frac9{50}
\le\log\frac65.
\tag{NG9}
$$

设 $T_j$ 是非根型分枝树截至第 $j$ 代的总顶点数。由生成函数递推与 NG9，归纳得 $\mathbb E s_*^{T_j}\le h$；单调收敛传到全树。根型总数 $T_0$ 因而满足

$$
\mathbb E s_*^{T_0}
\le s_*(1-p_*+p_*h)^6
\le\exp\left(\frac1{200}+\frac{6p_*}{5}\right)
<e^{43/200}.
$$

指数 Markov 不等式给 NG7。边界删边只减少新试验数，常数与外盒、源和奇偶图都无关。证毕。

NG6–NG7 的分枝过程原理与 NB §5 相同。这里列出常数是为后面的全窗口误差；不是对 NB 的独立重新认证。

## 3. 全窗口小簇截断

对整数 $m\ge1$，定义

$$
\mathcal B^{[m]}
=\{e\in\mathcal B:|C_{\mathcal B}(e)|\le m\},
\qquad
\Omega=O\cup\mathcal B,\quad
\Omega^{[m]}=O\cup\mathcal B^{[m]}.
\tag{NG10}
$$

这里 $C_{\mathcal B}(e)$ 是开边 $e$ 的整个纯偶边簇。只删除大 $\mathcal B$ 簇的边，保留 $O$ 的每一条边。$\mathcal B^{[m]}$ 仍独立于源和奇偶图，但其边不再相互独立；不对它直接套用独立 Bernoulli 公式。

### 定理 NG-B：任意奇偶背景下的局部耦合

令 $W\subset H$ 为任意确定性有限顶点集，$E(W)$ 为其诱导边集。条件于任意可行的完整标记、$\zeta_1,\zeta_2$，有

$$
\boxed{\quad
\mathbb P\{\Omega|_{E(W)}\ne\Omega^{[m]}|_{E(W)}\mid
\text{标记},\zeta_1,\zeta_2\}
\le A_*|W|s_*^{-m}.
\quad}
\tag{NG11}
$$

故两种受限支撑分布的全变差距离不超过右端（并可与 $1$ 取最小）。对任意 $[0,1]$ 值、只依赖标记与窗口支撑的观测量，条件或非条件期望的绝对误差也不超过该数。

**证明。** 若 $\Omega$ 和 $\Omega^{[m]}$ 在 $E(W)$ 不同，至少有一条在大纯偶边簇中的边与 $W$ 相交。因此必有 $v\in W$ 使 $|C_{\mathcal B}(v)|>m$。对 NG7 作并集界即得 NG11。$\mathcal B$ 与完整条件信息独立，故同一个界在每个可行条件纤维成立，随后可按任意原始源概率平均。证毕。

小簇截断本身是局部可决定的：从一条边的端点作探索，簇耗尽且不超过 $m$ 个顶点则保留；发现 $m+1$ 个顶点即删除。这一决定只用距该边 $m+1$ 以内的边变量。因此 $\mathcal B^{[m]}$ 有有限依赖范围，且每个保留的纯偶边簇有至多 $m$ 个顶点、直径至多 $m-1$。这两项都不限制 $O\cup\mathcal B^{[m]}$ 的分量大小。

固定 $M<\infty$、$\kappa>0$，取

$$
W_R=\mathbb Z^3\cap[-MR,MR]^3,\qquad
m_R=\left\lceil200(3+\kappa)\log(R+2)\right\rceil.
\tag{NG12}
$$

则对所有实数 $R\ge1$ 及所有包含 $W_R$ 的自由外盒，

$$
A_*|W_R|s_*^{-m_R}
\le C_M(R+2)^{-\kappa},\qquad
\frac{m_R}{R}\longrightarrow0.
\tag{NG13}
$$

若需要所述局部决定与无限格 Bernoulli 耦合完全一致，可要求外盒包含 $W_R$ 的 $m_R+1$ 邻域。误差界本身不需要这个额外条件。取 $\kappa>1$ 时，NG13 对整数尺度可求和；对二进尺度，任意 $\kappa>0$ 即可求和。

## 4. 同一源权重下的原始局部连接

固定 $f\in C_c^\infty(\mathbb R^3)$ 非负、非零，令

$$
Y_{R,H}=\sum_x f(x/R)\sigma_x,\qquad
V_{R,H}=\langle Y_{R,H}^2\rangle_H,\qquad
\nu_{R,H}(a,b)=\frac{f(a/R)f(b/R)G_H(a,b)}{V_{R,H}}.
\tag{NG14}
$$

方差归一化的场为 $X_{R,H}=Y_{R,H}/\sqrt{V_{R,H}}$，Binder 比值为 $B_{R,H}=-\kappa_4(X_{R,H})$。此处不更换源轮廓、不更换源对概率，也不使用猜测幂律。

取 $M$ 使 $\operatorname{supp}f\subset(-M,M)^3$。对四标记都在 $W_R$ 的实验，定义

$$
\begin{aligned}
q^W_H(a,b,c,d)
&=\mathbb P_H^{ab,cd}\{a\leftrightarrow c
                   \text{ 使用完全位于 }W_R\text{ 的路径}\},\\
q^{W,[m]}_H(a,b,c,d)
&=\mathbb P\{a\leftrightarrow c
                   \text{ 于 }\Omega^{[m]}|_{E(W_R)}\}.
\end{aligned}
\tag{NG15}
$$

后者仍使用 NG2 的原始两色奇偶概率。由于 $\Omega^{[m]}\subseteq\Omega$，

$$
0\le q^W_H-q^{W,[m]}_H
\le A_*|W_R|s_*^{-m},\qquad
q^{W,[m]}_H\le q^W_H\le q_H.
\tag{NG16}
$$

令 $D_R(\varepsilon)$ 是方向文档的两两距离至少 $\varepsilon R$ 的集合。用**相同**的 $\nu_{R,H}^{\otimes2}$ 对 NG16 加权，限制到 $D_R(\varepsilon)$，得到

$$
\begin{aligned}
0\le&\sum_{D_R(\varepsilon)}\nu_{R,H}(a,b)\nu_{R,H}(c,d)
       [q^W_H-q^{W,[m_R]}_H]
\le C_M(R+2)^{-\kappa},\\
\frac12 B_{R,H}\ge&
\sum_{D_R(\varepsilon)}\nu_{R,H}(a,b)\nu_{R,H}(c,d)
       q^{W,[m_R]}_H(a,b,c,d).
\end{aligned}
\tag{NG17}
$$

第一行利用被限制源概率的总质量至多为 $1$。第二行是原始 switching 公式和四点亏损的非负性，没有使用新增电流或不同的端点概率。对不同标记的 switching 公式可见 Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，§3.2；本稿只在 $D_R(\varepsilon)$ 使用该式，因而无须将重复标记解释留给隐含约定。

固定 $R$ 先取自由外盒极限。$f(x/R)$ 的格点支撑有限，所有所需自旋矩及 $V_{R,H}>0$ 收敛，所以 $B_{R,H}\to B_R$。NG17 给出不依赖无限体积电流构造的明确结论

$$
\frac12 B_R\ge
\limsup_{H\uparrow\mathbb Z^3}
\sum_{D_R(\varepsilon)}\nu_{R,H}(a,b)\nu_{R,H}(c,d)
       q^{W,[m_R]}_H(a,b,c,d).
\tag{NG18}
$$

对局部连接量与其截断版本，NG17 的加性差仍在先取外盒极限后保留。若能够证明同一个 $M,\varepsilon$ 下 NG18 右端沿指定无界尺度族有正下界，便得到 RC 的相应正下界。**本稿没有证明这一正下界。**

### 相对于原始 Binder 量的截断误差

本批 [pin-budget.md](pin-budget.md) PB28 已在同一无限体积自由态、同一固定非负紧支轮廓与方差归一化下证明

$$
B_R\ge c_f\frac{\chi_R}{R^3},\qquad
\chi_R=\sum_{\|z\|_\infty\le R}G(z).
\tag{NG18a}
$$

其证明使用正回归预算及 Jensen，不以正 Binder 极限为前提。与 NG17 合并，得到新的原源平均相对支付：

$$
\boxed{\quad
\limsup_{H\uparrow\mathbb Z^3}
\frac{\displaystyle\sum_{D_R(\varepsilon)}
 \nu_{R,H}(a,b)\nu_{R,H}(c,d)
 [q^W_H-q^{W,[m_R]}_H]}{B_{R,H}}
\le C_{f,M}\frac{R^{3-\kappa}}{\chi_R}
\le C_{f,M}R^{2-\kappa}.
\quad}
\tag{NG18b}
$$

最后一步采用 PB29 之后已列出的原临界 Simon 两点下界所给
$\chi_R\ge cR$；其公开来源为 Duminil-Copin–Panis,
[*New lower bounds for the (near) critical Ising and $\varphi^4$ models' two-point functions*](https://arxiv.org/html/2404.05700v2)，式 (1.7)。固定 $R$ 时先令外盒趋于无限，$B_{R,H}\to B_R>0$，所以该除法及极限次序合法。因而取任何 $\kappa>2$，局部小簇截断误差都是 $o(B_R)$。即使只使用 $\chi_R\ge G(0)=1$，取 $\kappa>3$ 也已足够。

NG18b 的分母是**完整原始 Binder 量**。它不要求 $\liminf B_R>0$，也不声称窗口内连接量本身与 $B_R$ 可比。窗口内连接可能远小于 $B_R$，因此不能把分母换成窗口内连接量；逐奇偶纤维的相对 $q$ 比较同样是不同问题。

## 5. 误差的准确边界

### 5.1 不把局部截断当作全连接的截断

NG11 控制所有与 $W_R$ 相交的纯 $\mathcal B$ 簇；NG16 控制路径完全留在 $W_R$ 的事件。原始全事件 $q_H$ 可以沿窗口外的奇偶分量与偶边簇绕行。因此不能从 NG13 写出 $|q_H-q_H^{[m_R]}|\le C R^{-\kappa}$，也不能说“任何仅穿过窗口一次的全局连接路径的每段偶边都短”。尚未控制的是全连接与窗口内连接之间的差：

$$
\sum_{D_R(\varepsilon)}\nu_{R,H}^{\otimes2}(q_H-q_H^W).
\tag{NG19}
$$

把 $|W_R|$ 换成 $|H|$ 虽可控制整个有限盒的支撑误差，却不允许固定 $R$ 后先令 $H\uparrow\mathbb Z^3$。这里保留题面要求的极限次序。

### 5.2 独立偶边次临界，不表示分量商图次临界

将所有 $O$ 分量收缩后，大分量之间可以有很多候选偶边，或者由多个未标记奇偶分量接力。NG5 的度六路径计数属于原格点上的纯 $\mathcal B$ 簇；它不能用于这个商图。NG10 全部保留这些未标记分量，因而没有该偷换。

同理，保留偶边簇都只有 $O(\log R)$ 个顶点，也不意味着整个原始源簇具有这个大小，不意味着源簇是一条近似随机游走，不意味着两条源簇会相交。

### 5.3 原源 Binder 相对误差与逐纤维相对误差须分开

NG17 的加性误差结合真实衰减下界 NG18a，已经在 NG18b 升级为原源平均的 $o(B_R)$；这在 $B_R\to0$ 的假设分支上仍成立。尚未得到的是以未条件化的**窗口内连接量**为分母的相对保持，以及对每个固定奇偶纤维以其自身 $q_H$ 为分母的统一相对保持。

后一种逐纤维要求实际上有明确阻碍。沿用 NB §5–§7 的合法条件化构造：给定两个源奇偶图恰为两条互不相交的路径，间距 $D$，且没有其他奇边。每个这样的纤维在包含路径的有限自由盒中具有正概率，原模型仍是相同临界耦合。在这个纤维上，若 $m\le D$，则

$$
q_H^{[m]}=0,\qquad q_H>0.
\tag{NG20}
$$

证明：任何连接在最后离开第一条路径、首次到达第二条路径之间，必须是一条纯 $\mathcal B$ 路径，至少有 $D$ 条边、$D+1$ 个顶点。NG10 删除包含此路径的纯偶边簇，故截断后不可能连接；而一条固定连接路径在原独立偶边变量下全开的概率严格为正。因而不存在对所有合法奇偶纤维统一的 $q_H^{[m]}\ge c q_H$，其中 $c>0$ 固定而 $D>m$ 可增长。

NB 已给这类纤维的原始概率至多 $e^{-cR^3}$ 的估计及更强的质量/分枝校准；本稿不重算例子。NG20 只排除逐纤维统一的相对 $q$ 保持，完全不否定已在 NG18b 得到的实际未条件化源平均 Binder 相对误差，也不反驳 RC。以窗口内连接量为分母的平均保持仍须另付局部量的下界或直接相对控制。

## 6. 下一条实际几何估计

一个较强但直接可检验的充分下界，不必先引入分枝数。对已经读取的原始标记、$\zeta_1,\zeta_2$，令

$$
d^W_O(a,c)=\min_{\gamma:a\to c,\,\gamma\subset W_R}
                  |E(\gamma)\setminus O|,
\tag{NG21}
$$

无路径时取无穷，已被 $O$ 连通时取零。所有奇偶分量都按零成本保留，其他边的成本为一。按预定次序选择一条达到最小值的路径；这个选择只依赖源和奇偶图，尚未观察 $\mathcal B$。独立性立即给

$$
q^W_H(a,b,c,d\mid\zeta_1,\zeta_2)
\ge p^{d^W_O(a,c)},\qquad p^\infty:=0.
\tag{NG22}
$$

因为所选路径的全部非 $O$ 边开通已经足够，且其概率恰为右端。这里的 $p=\tanh^2\beta_c>0$ 固定，不用上界 $p_*$ 代替它作下界。

设 $\mathsf P_{R,H}$ 是 NG14 的原始两对源概率，再抽两个原始源奇偶图的联合律。对任何固定整数 $K\ge0$，因此有

$$
\boxed{\quad
\frac12B_{R,H}
\ge p^K\mathsf P_{R,H}
   \{(a,b,c,d)\in D_R(\varepsilon),\ d^W_O(a,c)\le K\}.
\quad}
\tag{NG23}
$$

若改用 NG17 的小簇截断局部连接量，同一右端减去 $C_M(R+2)^{-\kappa}$ 仍是有效下界。NG22 是 NB 的零/一补全距离证书在尚未拆分偶边层的 $O$ 背景上的直接特例，不是新的 switching 定理。

**尚未证明的下一估计**是：存在同一个 $M,\varepsilon,K$ 和无界尺度族，使 NG23 右侧事件在先取自由外盒极限后仍有固定正概率。该估计比 RC 更强；原连接也可能由许多成本增长的候选路径共同产生，故这里没有声称两者等价。把 $K$ 任意增大或者允许 $K=K_R\to\infty$ 而不另付 $p^{K_R}$，不产生所需固定正量。

本批可无条件支付的是：相同原始源权重、任意奇偶背景、固定物理窗口内的“大纯偶边簇”误差，且错误概率随 $R$ 多项式衰减。结合真实衰减下界，原源平均误差进一步为 $o(B_R)$。仍须支付的是窗口内原始奇偶几何带来的正连接量及 NG19 的窗口外绕行。一个可继续研究的具体对象是：在未观察的真实独立偶边下，所有原始奇偶分量组成的商图中，两个标记分量是否以固定原始概率具有受控的多条连接证书。NB 的重叠证书二阶矩和门链估计可直接用于它；这里没有证明其平均成本有界。

一条典型源路径、源簇质量或容量的正量，都必须连同**真实外部奇偶分量的分布**使用。合法纤维上的统一下界已经被 NB 的屏蔽例子排除；改求未条件化的平均几何仍然开放。此处也不把“全源下正贡献存在于某处”替换成它留在一个固定 $M$ 窗口内。

本稿未建立非高斯幅度、固定纯幂归一化、全序列场律、完整矩收敛或特殊共形协变。它把可处理的独立偶边长度误差从仍须发现机制的原始奇偶分量几何中明确分开。
