# 局部降温与临界接续

**结论。** 可以在一个确定性宏观界面上先稍降耦合，再独立补开一批边，且最后的图仍被原临界自由 FK 支配。在一个明确的速率下，降温保留好环带的跨区协方差，并至多损失涨落量级的平均穿越质量。因此若自由单臂上界失败（穿越质量远大于涨落），可在较冷图上尝试合并原有穿越根；不必假设补边前后的穿越比例事件单调。当前未证所需的合并几何。

## 保留环带配对

保持原无限临界背景，只将确定性边集 \(\mathcal E_R\subset E(B_{L R})\) 上的 \(J_e=\beta_c\) 改为 \(\beta_c-\delta\)，其中 \(L\) 固定，\(0\le\delta\le\beta_c/2\)。下标 \(-\) 表示该非均匀、零外场的自由态。GKS 与 Lebowitz 给
\[
0\le \partial_{J_{ab}}\langle S_R G_R\rangle
\le\sum_{x\in B_R,y\in D_R}
   \big(G_{\mathrm{spin}}(x-a)G_{\mathrm{spin}}(y-b)
       +G_{\mathrm{spin}}(x-b)G_{\mathrm{spin}}(y-a)\big)
\le C_L\chi_R^2 ,
\]
因为在整个插值上两点函数被原临界自由态支配。故若 \(C_R\ge V_R\)，且
\(\delta|\mathcal E_R|\le c_L R^3/\chi_R\)，则 \(C_R^-\ge V_R/2\)。无需把整个无限模型移到次临界，也不需假设二维面上的临界指数。

令 \(T_{\mathrm{pair}}=\sum_K |K\cap B_R||K\cap D_R|\)，求和在较冷态的完整 FK 簇上。Edwards–Sokal 给 \(E_- T_{\mathrm{pair}}=C_R^-\)。展开 \(T_{\mathrm{pair}}^2\) 后，两个指定配对连通保证各簇标记为偶数，故由四点 Wick 界
\[
E_-T_{\mathrm{pair}}^2\le
\operatorname{Var}_-(S_R)\operatorname{Var}_-(G_R)+2(C_R^-)^2\lesssim V_R^2.
\]
因此 Paley–Zygmund 给 \(P_-(T_{\mathrm{pair}}\ge cV_R)\gtrsim1\)。这只保留**总配对质量**；不能替代一个簇同时在两区有大质量。

## 界面的能量预算保留穿越根

假设 \(\mathcal E_R\) 落在固定数目的坐标面或其固定格距邻层（例如一个方盒的割边），故在任一半径 \(s\) 球中的边数 \(O((1+s)^2)\)。令 \(W\) 为[物理穿越根数](crossing-mass.md)，\(Y=\sum_{e\in\mathcal E_R}\omega_e\)。沿同一 \(J\) 改变所选边时，有限 FK 密度微分给
\[
\frac{d}{dJ}\mathbb E W=\frac{2}{p_J}\operatorname{Cov}(W,Y),
\qquad p_J=1-e^{-2J}.
\]
完整簇删除的方差证明适用于非均匀自由态，并给 \(\operatorname{Var} W\le V_R\)。对两条不同边，Edwards–Sokal 的**给定自旋的边独立性**使 \(\operatorname{Cov}(\omega_e,\omega_f)\) 等于相应自旋能量协方差乘 \(p_ep_f/4\)。Lebowitz 及红外上界给
\(\operatorname{Cov}(\omega_e,\omega_f)\le C(1+\operatorname{dist}(e,f))^{-2}\)（重合或邻接边按有界量处理），从而
\(\operatorname{Var}Y\le C R^2\log(2+R)\)。
同样可用实际轴向两点 \(g(j)=G_{\mathrm{spin}}(je_1)\)，将对数改为 \(1+\sum_{j\le CL R}(j+1)g(j)^2\)，由 MMS、定维界面壳层计数和有限邻近项得到。以下只用红外对数版。

取
\[
\delta_R=\frac{c_0}{R\sqrt{\log(2+R)}} .
\]
由 Cauchy–Schwarz 积分，\(0\le\mathbb E_{\rm crit}W-\mathbb E_-W\le C\sqrt{V_R}\)。又因 \(|\mathcal E_R|\lesssim R^2,\ \chi_R\lesssim R^2\)，此速率满足上节保留协方差的预算（调整 \(c_0\)）。以上均可先在有限自由耗尽域进行：GKS 和图比较统一用原无限两点，微分后只传递积分不等式，不在无限分区函数上形式微分。

## 按同一速率独立补开所选边

将较冷样本和在 \(\mathcal E_R\) 上独立的 Bernoulli 边作并；取补边率 \(\theta=\tanh\delta_R\)。并图被原临界 FK 随机支配。有限证明：被改边的端点若在并图的其它边中未连通，则在较冷图其它边中也未连通，其条件开率为
\(\theta+(1-\theta)\tanh(\beta_c-\delta_R)\le\tanh\beta_c\)。
端点若已连通，条件开率至多
\(\theta+(1-\theta)(1-e^{-2(\beta_c-\delta_R)})\le1-e^{-2\beta_c}\)。
未改边使用相同比较、取 \(\theta=0\)。将这两个界与临界单边条件律的单调性合用，按单边热浴耦合得支配，再传到自由耗尽极限。这提供同一耦合
\[
\omega^-\ \le\ \omega^-\vee\mathrm{Ber}(\theta)\ \le\ \omega^{\rm crit}
\]
而不要求临界条件边独立。

## 可检验的下轮几何目标

设 \(W^{\rm crit}/\sqrt{V_R}\) 的均值沿所考察好尺度发散。由[穿越质量集中](crossing-mass.md)及上节的期望差，在任一上述单调耦合上有
\[
\frac{W^{\rm crit}-W^-}{W^{\rm crit}}\ \longrightarrow\ 0
\quad \text{依概率}.
\]
对分母为零的情形任设零；它的概率趋零。于是若能在较冷图加独立界面补边的实验中，以固定正概率让一个完整簇包含 \(\varepsilon W^-\) 个**原已穿越的根**，就会在原临界图里得到有固定正概率的有效穿越簇数上界。这与自由侧发散矛盾。这里没有把「一个簇占当前全部穿越根的比例」当作递增事件：只向临界图转移同一批已捕获的根，再用上式付新增根。

当前缺口是实际较冷簇之间在界面上有多少可补开的真实连接，以及这些连接组成的图能否以 \(\theta\) 保留足够大的连通分量。只知总配对质量和总候选边数不能支付该输入。即使此法解决自由侧，ordinary wired 放大仍需处理。

## 直接检验补边图

在较冷样本中，记 \(w_i\) 为第 \(i\) 个完整簇所含的原穿越根数，\(n_{ij}\) 为将簇 \(i,j\) 直接相连的所选物理边数（同一簇不计）。补边后的 \(Q_{\rm new}\) 以**旧根**重新按合并后的簇分组，再平方求和。条件于较冷样本，独立补边给
\[
E[Q_{\rm new}\mid\omega^-]
\ge \sum_i w_i^2+2\sum_{i<j}w_iw_j\bigl(1-(1-\theta)^{n_{ij}}\bigr).
\tag{1}
\]
只用了至少一条直接补边的概率；多跳归并可额外提高它。这些权重乘积数的是旧根点对，故临界支配给 \(E Q_{\rm new}\le V_R\)。于是 (1) 右端整体有同一个 \(V_R\) 上界（取期望后）。

另一方面，\(Q_{\rm new}/(W^-)^2\in[0,1]\)，且它不超过最大归并簇占旧根的比例。若 (1) 右端／\((W^-)^2\) 在一批固定正概率的较冷样本上有固定正下界，就得到上节所需合并事件。可把它读成一个具体的两根试验：从较冷态的已穿越根均匀独立取两点；若不同簇时常有 \(\gtrsim \theta^{-1}\) 条直接候选边连接它们的两簇，就足够。没有证明真实界面的这项条件。

## 一般的能量窗口

上述保留协方差也可以用和穿越根**相同的能量预算**，而不先用逐边 \(\chi_R^2\) 界。事实上对 \(T_{\rm pair}\) 也有精确的 FK 密度微分 \(\partial_J E T_{\rm pair}=(2/p_J)\operatorname{Cov}(T_{\rm pair},Y)\)。在全部中间图中，\(\operatorname{Var} T_{\rm pair}\le E T_{\rm pair}^2\lesssim V_R^2\)（上节 Wick 比较并未要求已保留均值）。因此只要
\[
\int_0^\delta \sqrt{\operatorname{Var}_{s}Y}\,ds\le c
\tag{2}
\]
（\(s\) 是所选边的降温量，且不超过 \(\beta_c/2\)），就同时得到 \(\Delta E W=O(\sqrt{V_R})\) 和 \(\Delta E T_{\rm pair}\le V_R/2\)；第二项取 \(c\) 充分小。在有限图作证，若有统一预算再传极限。界面使用的 \(1/(R\sqrt{\log R})\) 是证明 (2) 的一个办法。若能用真正的截断能量协方差改进 \(\operatorname{Var}_sY\)，补边率可相应提高；不必再另受逐边协方差上界限制。此改进的能量估计和合并图估计都是开放的。

## 单个均衡平面割上的独立补边为何不够

以下限制**上面的独立补边实验**，不是对临界分量真实合并能力的上界。取所选边为 \(B_{\lfloor3R/2\rfloor}\) 的物理割，记原无限自由的中心单臂 \(a(r)=\Pr(0\leftrightarrow\partial B_r)\)。在 \(a(\lfloor R/4\rfloor)\le M p_R\) 的尺度上，若 \(u=\mathbb E_{\rm crit}W/\sqrt{V_R}\to\infty\)，上述速率 \(\theta\) 的独立补边不能以固定正概率将一个固定比例的较冷穿越根聚为一簇。证明实际适用于任何满足 \(C\theta R<1/2\) 且仍把 \(\Delta E W\) 控制在 \(O(\sqrt{V_R})\) 的预算。

证明：在较冷完整簇的商图里，任意两组被补边合并的**不同原穿越簇**有一条不重复经过簇节点的路径。若用了 \(k\) 条经定向的所选边 \((u_i,v_i)\)，每段 \((v_i,u_{i+1})\) 在同一较冷完整簇内，且 \(u_1,v_k\) 各在其原穿越簇中连到 \(B_R\)，所以各有到距离至少 \(\lfloor R/4\rfloor\) 的较冷臂。路径上这 \(k+1\) 个较冷簇不同；逐个揭示完整簇后其余律为自由，故任给边序列的见证概率不超过
\[
\theta^k\,a(\lfloor R/4\rfloor)^2
 \prod_{i=1}^{k-1}G_{\rm spin}(v_i-u_{i+1}).
\]
这一步先在有限较冷自由耗尽域做、把各概率用原临界全空间上界，然后取极限。沿面求和，每个固定 \(v_i\) 的下一条定向边起点贡献至多 \(CR\)，由二维打包与 \(G_{\rm spin}(z)\le C/(1+|z|)\)；第一条定向边至多 \(2|\mathcal E_R|\) 个。因此被补边连接的原穿越簇对数 \(N_{\rm joined}\) 满足
\[
\mathbb E N_{\rm joined}
 \le \frac{2|\mathcal E_R|\theta\,a(\lfloor R/4\rfloor)^2}{1-C\theta R}
 \lesssim u^2 ,
\tag{3}
\]
最后用面面积、\(p_R=u\sqrt{V_R}/|B_R|\) 与 \(\chi_R\lesssim R^2\)。在实际选用的 \(\theta\asymp (R\sqrt{\log R})^{-1}\) 下还有 \(1/\sqrt{\log R}\) 的节省。该计数包括经过非穿越簇的多跳路径。

另一方面，\(W^-\asymp u\sqrt{V_R}\) 依概率成立（相对误差趋零），且 \(\sum_i w_i^2=O_{\Pr}(V_R)\) 由 Edwards–Sokal。若一个补边簇捕获固定比例的 \(W^-\)，Cauchy–Schwarz 迫使其包含 \(\gtrsim u^2\) 个旧穿越簇，因而产生 \(\gtrsim u^4\) 重量不计的不同簇对。精确地可先以任意高概率把 \(\sum w_i^2/V_R\) 截在一个固定常数，再用 (3) 与 Markov；捕获概率趋零。

固定倍数的单臂比较并非额外指数律。\(a(r)\) 非增，并有 \(a(r)\ge G_{\rm spin}((2r+2)e_1)\gtrsim r^{-2}\)，由 [Duminil-Copin–Panis](https://arxiv.org/html/2404.05700v2#S1) 定理 1.3 与红外界。原来的几何网格上，选固定整数 \(L'\) 使 \(R_{j-L'}\le\lfloor R_j/4\rfloor\)、\(3R_j+2\le R_{j+L'}\)（除掉有限前缀）。比值 \(a(\lfloor R_j/4\rfloor)/a(3R_j+2)\) 的对数前缀和由 \(\sum_j\log(a(R_{j-L'})/a(R_{j+L'}))=O(N)\) 控制，系数常数来自首尾相消和多项式下界。取阈值 \(M\) 足够大，超阈值上密度小于好环带的下密度；又 \(a(3R_j+2)\le p_{R_j}\)。故好环带内确有正下密度的尺度满足 (3) 所需的比较。

路线取舍：不要再用单个均衡割的这个小速率独立补边来证明局部唯一性。若继续补边，必须改到不能被此面路径和控制的机制，例如用真实条件连接而非独立补边，或为更强的区域耦合变化证明新预算及路径估计。原临界穿越低分位数与 wired 放大仍开放。
