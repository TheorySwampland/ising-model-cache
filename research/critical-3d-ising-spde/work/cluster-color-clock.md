# 给定真实随机磁场后，临界 FK 簇的颜色和几何

2026-11-30，作者推导。三维严格二点记录上，任取固定 \(t>0\)。在独立普通场 \(h_i=\sqrt{t w_i}\,g_i\) 的真正 Gibbs 制备中，给定无色 Edwards–Sokal 键图后，重新抽全部簇的符号所产生的宏观磁化方差趋零。仅用每个簇上磁场和的符号即可重建磁化。因而真实热方差及三阶等连通响应的非消失部分必须来自**给定外场后键图的变化**。该结果对原 Binder 没有假设。它也给本单元计算热矩所用的 Swendsen–Wang 时钟一个限制：任意固定数目的簇更新，在这些带场尺度上渐近保留全部磁化相关。原逐点热浴的物理时间另由其生成元确定。

## 一张无色键图上还可改变多少磁化

取与原题相同的非负单位方差磁化 \(Y=\sum_i a_i\sigma_i\)，\(F_i=(Ga)_i,\ w_i=a_i/F_i\)。严格记录给 \(w_*=\max_iw_i\le C/\chi_R\to0\)，且 \(F_*\sum_i a_i\le C\)，其中 \(F_*=\max_{a_i>0}F_i\)。对更大的正平台包住的固定体窗，也可用常权 \(w_i=R^3/V_R\asymp1/\chi_R\) 与相同比例的体源。给定原自旋，以 \(1-e^{-2\beta_c}\) 独立打开相等自旋间的键，得无色图 \(\omega\)。在零场，自由临界 FK 簇几乎必然有限，给定图后各簇符号独立公平。局部普通场制备与零场互相绝对连续，故仍可用同一有限簇表示。[临界自发磁化的连续性](https://arxiv.org/abs/1311.1937) · [本单元实际簇色热矩的产生方式](lobe-cumulant-plan.md)

沿用普通制备 \(\mathsf Q=\gamma(dg)\mu_h(d\sigma)\) 与植入制备 \(\mathsf P=L_t(g)\mathsf Q\)，两者都在给定自旋后按上述同一核抽键。对每个簇记
\[
 A_C=\sum_{i\in C}a_i,\qquad S_C=\sum_{i\in C}w_i,\qquad
 H_C=\sum_{i\in C}h_i .
\]
两种制备中，给定 \(\omega,g\) 后各簇符号独立、条件均值均为 \(\tanh H_C\)。反过来，在 \(\mathsf P\) 中先生成原零场 \(\omega\) 和独立公平颜色 \(\varepsilon_C\)，则各个 \(H_C\) 条件独立且为 \(N(t S_C\varepsilon_C,t S_C)\)。对单个公平二元信号，这一观测的最优符号误判率恰为 \(\Phi_{\rm N}(-\sqrt{tS_C})\)，其中 \(\Phi_{\rm N}\) 是标准高斯分布函数。

定义两种读数和颜色方差
\[
 M(\omega,g)=\sum_C A_C\tanh H_C,\qquad
 M^\#(\omega,g)=\sum_C A_C\operatorname{sgn}(H_C),\qquad
 D_{\rm col}(\omega,g)=\sum_C A_C^2\operatorname{sech}^2 H_C .
\]
若 \(S_C=0\) 则 \(A_C=0\)。对植入实验按独立颜色积分，得
\[
 E_{\mathsf P}(Y-M)^2=E_{\mathsf P}D_{\rm col}
 \ \le\ E_{\mathsf P}(Y-M^\#)^2
   =4E_{\omega,0}\sum_C A_C^2\Phi_{\rm N}(-\sqrt{t S_C}) .           \tag{1}
\]
末式的交叉项在给定零场图后为零。给定这张图，单独看解码出的符号，它们本身也独立公平，故植入下 \(M^\#\) 与原 \(Y\) 具有相同边际分布。

对任意 \(b>0\)，(1) 右侧至多为
\[
  C\big[b+t^{-1}\,\mathbb P_{\rm FK,0}(|C(0)|>b/w_*)\big].           \tag{2}
\]
确实，\(A_C\le F_* S_C\)，且 \(F_*\sum_i a_i\le C\)。把一因子 \(A_C\) 写成按根点的和，另一因子与误判率一起由 \(CF_* S_C e^{-t S_C/2}\) 控制。在 \(S_C\le b\) 付 \(b\)，其余付 \(C/t\)；\(S_{C(i)}>b\) 要求根的原零场簇总量超过 \(b/w_*\)。用平移不变性，再令 \(R\to\infty,\ b\downarrow0\)，即可。该步只需原临界态没有无穷簇，亦说明以 \(A_C^2\) 加权抽簇时，所见的 \(S_C\) 逃离每个有界区间。

真实白场律下，\(\|Y-M^\#\|_{L^k(\mathsf Q)}\to0\) 对每个固定有限 \(k\) 成立。由 (1)–(2) 先在 \(\mathsf P\) 中取极限，\(Y,M^\#\) 的所有更高阶矩由单层零场 Wick 界控制，再用 \(L_t^{-1}\) 在植入律的任意固定矩换回 \(\mathsf Q\)。还可直接对 \(D_h=E[D_{\rm col}\mid g]\) 换律：\(0\le D_h\le V_h=\operatorname{Var}_hY\le1\)。由全方差公式
\[
 E_\gamma D_h\longrightarrow0,\qquad
  V_h=D_h+\operatorname{Var}_{\omega\mid h}M(\omega,g).                \tag{3}
\]
热均值、磁化的任意固定阶热矩都可用只含键和磁场标签的 \(M^\#\) 代替，误差在白场的每个固定有限矩中趋零。对有限组正体源同时应用再极化，可保留远瓣混合累积量。[普通外场和植入制备的比较](continuum-white.md)

## 原热采样的簇更新时钟

在实际给定 \(h\) 的一整步标准 Swendsen–Wang 中，先按当前自旋更新全部键，再在固定键图上从真实条件分布重抽各簇符号。令 \(P_h^{\rm SW}\) 为这一自旋转移。两次颜色给定图后独立，故
\[
 \langle Y,(I-P_h^{\rm SW})Y\rangle_{\mu_h}=D_h,\qquad
 \operatorname{Cov}_h(Y_0,Y_1)=V_h-D_h .                              \tag{4}
\]
该转移是条件期望算子及其伴随的乘积，谱在 \([0,1]\)。对每个 \(k\)，\(0\le V_h-\operatorname{Cov}_h(Y_0,Y_k)\le kD_h\)。零场时 \(M\equiv0\)，一步后所有奇磁化与初态的相关精确为零。在任何固定 \(t>0\) 的白场，\(V_h\) 具有一致的下尾控制，可用真实协方差的负四分之一阶矩（两源均取 \(Y\)）。于是 \(D_h/V_h\to0\) 依概率；任意固定数目的簇更新后，磁化自相关系数趋一。对奇磁化，比较这些钟上的固定步数需要计入真实外场，即使在相同的临界晶格上也如此。[真实场协方差的逆矩](screening-clock.md)

更弱的外场已经能产生这个效应。在 (2) 先取 \(b_R=\sqrt{w_*}\)，再取足够慢的 \(t_R\downarrow0\)，使 \(\mathbb P(|C(0)|>1/\sqrt{w_*})/t_R\to0\)。此时植入与白资料的总变差趋零；原观测均值的创新方差给 \(E_{\mathsf P}(1-V_h)=E_{\mathsf P}\mu_h(Y)^2\le C t_R\)。由 \(0\le V_h\le1\) 换回白底，\(V_h\to1\)，而 (3)–(4) 仍给一步相关趋一。同时隐藏场后的整份初态自旋律趋于零场。这个结论没有给出任一有限盒实际使用多少步才已混合；可将 \(D_h\) 和步间相关从同一热采样分别测量。

## 两份独立白场从同一图读取颜色

将实际场写成 \(h_i=\sqrt{t w_i/2}(g_i^1+g_i^2)\)，其中两份标签在 \(\mathsf Q\) 下完全独立。解码者 \(a=1,2\) 只看无色图和标签 \(g^a\)，对每簇按 \(\sum_{i\in C}\sqrt{w_i}\,g_i^a\) 的符号着色。植入下每份都是强度 \(t/2\) 的单簇高斯观测，故 (1)–(2) 分别适用。两枚解码磁化之差在每个固定有限矩中趋零。在给定同一图却独立于图的白标签下，两套符号则是该图的两次独立公平着色。

这个差异给出一个不依赖 Binder 的信息量结论。在固定体立方窗取均匀 \(w=q_R\asymp1/\chi_R\)，\(S=\sum_i w_i\)。令 \(\omega\) 保留整张无色 FK 键图（也可仅保留它在窗上诱导的连通划分）。真实白场制备中
\[
                         I_{\mathsf Q}(\omega;g)\to\infty,\qquad
                         I_{\mathsf Q}(\omega;g)=o(S).                 \tag{5}
\]
先将立方窗等分为 \(k^3\) 块，固定 \(k\) 后取 \(R\to\infty\)。每块用自己的纯零场标准差归一磁化，仅在本块用两份独立标签给簇着色。这个局部读数仍以全图的连通关系划分块内格点。其有效强度 \(t q_R\chi_{\lfloor R/k\rfloor}/2\) 对每个固定 \(k\) 有正下界，由滑动红外可取 \(c t/k^2\)。因此在实际制备中，两份局部解码磁化之差趋零。

在 \(\mathsf Q_\omega\) 与该块独立白标签的乘积底测度下，两个解码之差在给定图时的方差为 \(2J_B=2\sum_C A_{C,B}^2\)，第四矩至多 \(C J_B^2\)。在原零场图上，单位方差给 \(E J_B=1\)，而 \(E J_B^2\le E Y_B^4\le3\)，故 \(J_B\ge1/2\) 有一致正概率。植入下正是这份零场图；因 \(E_{\mathsf Q} L_t^{1+\epsilon_t}\) 有统一界，同一图事件在 \(\mathsf Q_\omega\) 下也有只依赖 \(t\) 的正概率。于是两份局部解码之差在上述乘积底测度下超过固定正幅度的概率有统一正下界。Pinsker 给每块的实际图与其标签对之间至少 \(c_t>0\) 的互信息。不同块的原始标签在 \(\mathsf Q\) 下独立，链式法则给总互信息至少为这些块的互信息之和。图只依赖两个标签之和，差标签为独立噪声，故 \(\liminf_R I_{\mathsf Q}(\omega;g)\ge c_t k^3\)。对每个 \(k\) 先取极限，再让 \(k\to\infty\) 即得发散。

为证上界，植入下给定零场图 \(\omega\) 的数据密度为 \(L_\omega(g)=\prod_C e^{-t S_C/2}\cosh H_C\)。其对数的条件期望等于 \(\sum_C J(t S_C)\)，其中 \(J(x)=x/2-I(\varepsilon;\sqrt x\,\varepsilon+n)\) 且 \(\varepsilon=\pm1\) 公平。\(0\le J(x)\le \min(x/2,Cx^2)\)：小 \(x\) 时一簇资料的 \(\chi^2\) 散度是 \(\cosh x-1\)。按根点求和，
\[
   E_{\omega,0}\sum_C J(t S_C)/S
       \le C_t E_{\rm FK,0}\min\{1,q_R|C(0)|\}\longrightarrow0 .
\]
该归一和本身有确定的常数上界。给定图后各簇独立，\(\log\cosh H_C\) 的条件方差至多 \(t S_C\)：固定公平色应用高斯 Poincaré，两个颜色给同一个条件均值。于是 \(E_{\mathsf P}[\{(\log L_\omega)/S\}^2]\to0\)。由植入下逆似然的二阶矩，\(E_{\mathsf Q}|\log L_\omega|=o(S)\)。最后
\[
 I_{\mathsf Q}(\omega;g)\le
 D(\mathsf Q_{\omega,g}\Vert\mathsf P_{\omega}\otimes\gamma)
 \le D(\mathsf Q\Vert\mathsf P)+E_{\mathsf Q}\log L_\omega=o(S).
\]
因此真实无色几何保存着发散的外场信息，却只动用了整份自旋与外场间信息标尺的一小部分。到原非高斯命题还缺的是同一普通场下几何磁化的三阶响应平方，或几何热方差的场间涨落，能否在无界尺度上保持非零。[固定强度的正三阶检验](continuum-filter.md) · [热方差涨落的标量判据](screening-curvature.md)
