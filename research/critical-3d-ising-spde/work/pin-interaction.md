# 宏观硬钉对的接通、产生率与删域

2026-11-30，作者推导。沿[普通硬钉研究](random-plane-pin.md)的同一无界 SQ 尺度与零场自由态。\(Y\) 是原归一化体磁化；\(P\) 是一张预定平面的稀疏方网；\(u=(\chi_R/R^3)^{1/2}\)、\(n=|P|\asymp u^{-2}\)、\(B=b\sum_{i\in P}\sigma_i\)、\(b\asymp u\)、\(\operatorname{Var}_\mu B=1\)。普通掩码独立地以 \(p=\tanh(hb)\) 选点，\(h>0\) 固定。本文得到一个常数概率的原 FK 几何事件：在相隔固定比例 \(R\) 的两个子区中，有选中的两钉已由原 FK 边连接。要产生常数磁化损失，进一步需要这种接通能以常数概率被体源电流的删域操作破坏。

## 单同伴实验

设 \(v_i=\mu(Y\sigma_i)\)、\(g_{ij}=G(i-j)\)、
\(K_{ij}=-\kappa_\mu(Y,Y,\sigma_i,\sigma_j)\)、\(J=b^2\sum_{i,j\in P}K_{ij}\)。已有 \(0\le K_{ij}\le2v_iv_j\le Cu^2\)、\(K_{ii}=2v_i^2\)，并有 \(1-\operatorname{Var}_{hB}Y\asymp_h J\) 与 \(J\gtrsim d_R=R^{-2/5}[\log(2+R)]^{-7/5}\)。下文特别用到 \(u=o(J)\)。当 \(i\ne j\)，在只钉住 \(i\) 的状态下测量加入 \(j\) 时的三阶产生量，得到
\[
 k_{j|i}:=-\kappa_{\mu_i}(Y,Y,\sigma_j)=K_{ij}-2g_{ij}v_i^2\ge0.   \tag{1}
\]
单钉态密度为 \(1+\sigma_i\)。其中 \(\mu_iY=v_i,\ \mu_i\sigma_j=g_{ij},\ \mu_iY^2=1,\ \mu_i(Y\sigma_j)=v_j\)，\(\mu_i(Y^2\sigma_j)=g_{ij}+2v_iv_j-K_{ij}\)，代入三阶累积量即得。GHS 给最后的符号。这是已有逐钉递推在零背景下的特例。[单钉递推 OA14 与一次钉扎的来源比较](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/ordinary-pin-asymptotics.md) · [稀疏平面标准化](spatial-field-screen.md)

给选出的 \(S\) 任排次序，记 \(i\prec j\) 表示先钉 \(i\)。定义 \(\mathcal P(S)=\sum_{i\prec j}k_{j|i}\)，每一项各自在只钉一个同伴的状态下计算。则
\[
 \mathcal P(S)=(1+o_{\mathbb P}(1))\,h^2J/2,                         \tag{2}
\]
相对误差对所有次序同时成立。

证明。设 \(T(S)=\sum_{i<j\in S}K_{ij}\)，\(U(S)=\sum_{i<j\in S}g_{ij}\)，此处 \(<\) 是任意固定编号。依 (1)，\(0\le T-\mathcal P\le Cu^2 U\)。对非负边权 \(w_{ij}\)，独立 Bernoulli 抽点的无序对总权满足
\[
 {\rm Var}\sum_{i<j} w_{ij}I_iI_j
 \le p^2\sum_{i<j}w_{ij}^2+p^3\sum_i\left(\sum_{j\ne i}w_{ij}\right)^2. \tag{3}
\]
这由展开方差得到，只有共享端点的两条不同边可能有协方差。对 \(g\) 使用平面行和界 \(C\)、非对角平方行和界 \(Cu\)，得到 \(\mathbb EU=O(1),\ {\rm Var}\,U=O(u)\)。对 \(K\) 使用最大权 \(Cu^2\)、行和至多 \(Cnu^2\le C\)，并保留每行权和的一次幂，得到 \({\rm Var}\,T\le C(u^2+p)\mathbb E T\)。又
\[
 \mathbb E T=\tfrac12(p/b)^2J-\tfrac12 p^2\sum_iK_{ii}
             =h^2J/2+O_h(u^2).
\]
得到 (2)。无放回固定钉数 \(\lfloor np\rfloor\) 时，\(T,U\) 均随掩码单调，用共享均匀数及 \(p(1\pm (u/J)^{1/4})\) 的二项掩码夹住，得到相同结论。[硬钉行和、固定计数耦合及实际累积量 (10)](random-plane-pin.md)

实际依次在**完整前缀**中加入每一钉的三阶量之和为 \((1+o_{\mathbb P}(1))A(h)\)，其中 \(A(h)=1-\mathrm{Var}_{hB}Y\)。这个结论沿用前批，(2) 单独定位了只有一个同伴时各实验之和。已有逐根比较的显式上下常数给 \(A(h)=(h^2J/2)(1+O(h^2))\)，误差对 \(0<h\le1\) 与所有尺度一致。因此先固定小 \(h\) 再取大尺度时，完整前缀产生量之和与 \(\mathcal P(S)\) 的相对差由 \(O(h^2)+o_{\mathbb P}(1)\) 控制。比较的是有符号总差，未逐项忽略其余同伴。[逐根界的显式常数](source-geometry.md)

## 一次 FK 采样就有宏观相连钉对

在 \(P\) 内选两块固定物理宽度、相距 \(\delta R\) 的方形子区 \(P_1,P_2\)，\(\delta>0\)，使它们都在 SQ 记录的内部范围内。典型掩码在两块中都选出 \(\asymp_h u^{-1}\) 枚钉，且 \(U(S)\le C_h\)，其概率趋一。对冻结后的这一个 \(S\)，独立采样原零场 FK 配置，记 \(N_{12}\) 为两块之间已相连的选中钉对数。在 SQ 尺度上 \(g_{ij}\ge c u^2\) 对每个跨区对成立，所以 \(\mathbb E_{\rm FK}[N_{12}\mid S]\ge c_h\)。

设 \(k_C\) 为 FK 簇 \(C\) 承载的选中钉数，\(D(S,\omega)=\sum_C(k_C-1)_+\) 为重复落入同簇的总次数。由零场 FK 独立簇符号，
\[
 \mathbb E_{\rm FK}[2^{D(S,\omega)}\mid S]
  =2^{|S|}\mu(\sigma_S=+)=Z(S)\le e^{U(S)} .                         \tag{4}
\]
最后一步可逐个加点，因单钉因子 \(1+\mu_T\sigma_i\le\exp(\sum_{j\in T}g_{ij})\)。记 \(N_{\rm all}=\sum_C\binom{k_C}{2}\)。逐簇相加给 \(N_{12}\le N_{\rm all}\le D(D+1)/2\)，于是 \(N_{\rm all}\) 在上述典型掩码上具有统一的 \(C e^{-c\sqrt y}\) 尾界及有界二阶矩。由二阶矩法，
\[
 \mathbb P_{\rm FK}(N_{12}\ge1\mid S)\ge c'_h>0.                      \tag{5}
\]
在给定掩码且将自旋全钉为正后的实际 FK 几何律中，零场边配置的相对权重为 \(2^D/Z(S)\)。这是增函数，\(N_{12}\ge1\) 亦为增事件，FK 正关联保证 (5) 的同一下界适用。这里数的是原格边上的接通，无需将所有正钉在人为的公共顶点连接。

## 哪些接通能进入四阶量

先在包含所有支撑的有限自由盒 \(\Lambda\) 作下述删域实验，以盒内方差归一到一的 \(a_x=\varphi(x/R)/\sqrt{V_R}\) 记体探针系数。独立于 \(S\)，先按 \(a_xa_yG_{xy}\) 抽一个有序体源对（权重总和一），再按零场两电流 \(xy,\varnothing\) 的并支撑抽出根分量 \(C_x\)。给定该记录，使用单调耦合比较原零场自由 FK 图与删除 \(C_x\) 后的自由 FK 图。对每组钉，统计前图相连而后图断开的无序钉对数 \(N_{\rm del}\)，一个被删除的端点按断开计。将已有删域方差公式对两种线性源极化，即得每对 \(i\ne j\) 的确切断开概率
\[
 \mathbb E_{\rm root}[G_{ij}-G_{\Lambda\setminus C_x}(i,j)]
       =K_{ij}/2,\qquad
 \mathbb E[N_{\rm del}\mid S]=T(S)/2 .                                \tag{6}
\]
式 (6) 中的自旋量先取同盒数值。在固定 \(R,S\) 下穷竭自由盒，右侧收敛到原无限体积 \(T(S)/2\)。式 (4) 在盒内也成立，且 \(U_\Lambda(S)\le U(S)\)，故下述截尾对盒一致。关于删域事件的概率下界一律取盒穷竭的下极限；不另作无限带源电流律识别。下界适用于各盒内任意上述单调耦合。[根分量删域公式 (2)–(3)](source-geometry.md)

在典型 \(S\) 上，(2)–(4) 给 \(N_{\rm del}\le N_{\rm all}\) 且期望 \((1+o(1))h^2J/4\)。令 \(M=C_h[1+\log(2/J)]^2\)，由 (4) 可取足够大的常数使 \(\mathbb E[N_{\rm all}\mathbf1_{\{N_{\rm all}>M\}}\mid S]\le c_h J\)，其中 \(c_h\) 可以小于 (6) 下界的一半。故
\[
 \mathbb P(N_{\rm del}>0\mid S)
 \ \ge\ c_h\,\frac{J}{[1+\log(2/J)]^2}.                              \tag{7}
\]
相反，若在一串尺度上以普通掩码的非消失概率有 \(\mathbb P(N_{\rm del}>0\mid S)\ge\eta>0\)，则 (6) 与 \(\mathbb E_\pi T=(h^2/2)J+O_h(u^2)\) 给 \(J\) 的正下界。[平面比较式 (3)](spatial-field-screen.md) 随即给原 \(D_R\) 的正下界。这是由原 FK 接通受损给出的条件判据；(5) 自身没有支付被删概率。

还能专门选择 (5) 的两块，使每一跨区钉对都有已知的真正三阶贡献。取两处小面窗，在其近处、但与它们各隔固定正比例距离的体内再取两个小球，均位于 \(\varphi>c_\varphi\) 的区域内。安排一个体窗和一个面窗在壳的内侧，另外两个在壳外，保留原生路径贯穿壳层的几何及 SQ 裕量。四个窗口均先固定。已给的点态电流容量界 (60) 在这四个区域内对所有格点成立，故面标记无需占据三维体积。取两面标记 \(i,j\)，用 switching 将 (60) 乘以两条互为远端的原二点权 \(2G_{ac}G_{ij}\asymp u^4\)，再以 \(a_a a_c\) 对两个体窗求和。由 \(V_R\asymp R^6u^2\)，
\[
 K_{ij}\ge c u^2 L_R,\quad k_{j|i}\ge c' u^2 L_R,\qquad
 L_R=\frac{R g_R}{1+\log_+(R^3g_R^2)}\gtrsim R^{-1/2} .            \tag{8}
\]
\(g_R\asymp u^2\) 是原 SQ 高度，\(g_{ij}\le C u^2\) 在这两个分离面窗之间，故 (1) 的扣除为 \(O(u^4)=o(u^2L_R)\)。对于每块均有 \(\asymp_h u^{-1}\) 枚钉的同一典型样本，跨区单同伴实验总量至少 \(c_hL_R\)，只统计这两块之间的删域断连时，其概率至少 \(c_hL_R/[1+\log(2/L_R)]^2\)，由 (4)、(6) 重复截尾即得。全体钉对用 (7) 保留较强的 \(d_R\) 量级（除以对数平方），而 (8) 给出每个相隔宏观距离钉对的保证。[固定比例窗口中的点态路径容量 (60)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md#a-fixed-ratio-path-payoff-on-actual-sq-scales)

## 检验由接通直接推出正缺口的尝试

考虑 \(n\) 个自旋的比较模型，零场独立公平自旋以 \(\exp[\lambda(\sum_i\sigma_i)^2/(2n)]\) 倾斜，\(0<\lambda<1\) 固定。归一化总磁化趋向高斯。证明是对独立自旋的中心极限定理加上述倾斜；任取 \(\lambda<\lambda'<1\)，用标准高斯线性化及独立自旋的高斯矩母函数上界得到 \(\mathbb E_{\rm iid} e^{\lambda'(\sum\sigma_i)^2/(2n)}\le(1-\lambda')^{-1/2}\)，故所有所需矩均可传递。另一方面，该模型的零场 FK 边在给定其它边时开通概率至少 \(\tanh(\lambda/n)\)。在两个互不相交的指定区域各固定 \(\Theta(\sqrt n)\) 枚钉，\(\Theta(n)\) 条跨区边中至少一条开启的概率有严格正的统一下界。此比较模型的相互作用图有别于三维方格；它校准了从 (5) 到 (7) 的逻辑缺口。原临界几何已经在未删图产生宏观钉对接通，尺度一致的体源删域损失仍待证明。
