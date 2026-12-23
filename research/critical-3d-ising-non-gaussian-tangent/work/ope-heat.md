# 固定扩散时刻的 OPE 缺口：三维 Coulomb 校准

主仓 [deletion-transfer §5–6](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/deletion-transfer.md#5-a-single-diffusive-scale-and-the-noncommuting-limits) 的正热核平均及 [even-port-transfer §2–3](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-port-transfer.md#2-exact-positive-source-weights-for-the-two-near-ports) 的原始双带源电流表示，已把固定正扩散时刻的连通率下界转成正 Binder 缺陷。后者 §7 以 \(G=I\) 校准了 Gram 方法，但其删除余量有负非对角元。本笔记给出一个更强的**代数反模型**：用真实三维格点 Green 函数作 \(G\)，同时保留余量逐项非负与 Loewner 非负、原端点下界和任意预定次宏观尺度上的强融合，固定扩散时刻的缺口仍可消失。

## 构造

取 \(\mathcal D\) 为 \(\mathbb Z^3\) 的正最近邻 Laplacian，\(G(x-y)=\kappa \mathcal D^{-1}(x,y)\)，其中 \(\kappa\) 使 \(G(0)=1\)。这里指瞬态 Green kernel，不要求 \(\mathcal D^{-1}\) 在整个 \(\ell^2\) 上有界。标准格点 Green 渐近给 \(G(z)\asymp(1+|z|)^{-1}\)；见 [Lawler–Limic, Theorem 4.3.1](https://www.cambridge.org/core/books/abs/random-walk-a-modern-introduction/greens-function/6745F44829BAD0D3C0E10F5D1C3157DB)。它本身有 Coulomb 尺度律、\(\chi_N=\sum_{|z|\le N}G(z)\asymp N^2\) 和最近邻马尔可夫 Green 结构。固定非零 \(g\ge0\) 光滑紧支撑，令
\[
 w_x=g(x/N)^2,\quad F=Gw,\quad V=w^TGw,\quad
 a_x=F_x/\sqrt V,\quad \nu_x=w_xF_x/V .
\]
比较球壳求和，及在正源球内给 \(V\) 下界，得到
\[
 V\asymp_gN^5,\qquad F_x\asymp_g N^3/(N+|x|),\qquad
 \|a\|_\infty\lesssim_g N^{-1/2},\quad
 \|\nabla a\|_\infty\lesssim_g N^{-3/2}.
\]
最后一式直接把一个格距差分移到 \(w\) 上：差分系数绝对值至多 \(C_g/N\)，支撑位于一个 \(O(N)\) 的盒。特别地 \(\|\nu\|_\infty\lesssim_gN^{-3}\)。

任取 \(1\ll\ell=\ell_N\ll N\)，设 \(q=e^{-1/\ell}\)，\(K_\ell(x,y)=q^{|x-y|_1}\)，\(\varepsilon_N=B/\ell\)，其中固定 \(B\) 下面选定。对大 \(N\) 定义
\[
 R=(1-\varepsilon_N)K_\ell+\varepsilon_N{\bf 1}{\bf 1}^T,\qquad
 L_{xy}=a_xa_y R_{xy},\qquad
 C_{xy}=2F_xF_y(1-R_{xy}).
\]
\(K_\ell\) 是正定核：每一坐标独立在相邻坐标值间以概率 \(1-q\) 切开，两个点同在一个所得长方盒的概率是 \(q^{|x-y|_1}\)，而每个划分的同盒矩阵半正定。\(R\) 也可看成再混入一个全空间单盒事件。因此 \(0\le R_{xy}\le1\)、\(R_{xx}=1\)、\(L\succeq0\)、\(L_{xx}=F_x^2/V\)、\(C_{xx}=0\)，且 \(\eta=C/(F_xF_y)=2(1-R)\)。

## 同时核对两种删除支配

逐项：由 \(F_x\) 的全空间估计，
\[
 \frac{a_x a_y}{G(x-y)}
 \lesssim_g \frac{N(1+|x-y|)}{(N+|x|)(N+|y|)}\lesssim_g 1 .
\]
另用 \(\sup_x a_x^2\lesssim_g N^{-1}\)，有
\[
 \sup_{x,y}\frac{a_xa_y K_\ell(x,y)}{G(x-y)}
 \lesssim_g \frac{\sup_{d\ge0}(1+d)e^{-d/\ell}}{N}
 \lesssim_g \ell/N.
\]
故 \(G-L\ge0\) 逐项，且 \(L_{xy}/G(x-y)\le C_g(\ell/N+\varepsilon_N)\) 一致趋零。

二次型：令 \(M_a\) 为乘以 \(a\)。\(K_\ell\) 的 Fourier multiplier 是
\[
 k_\ell(p)=\prod_{i=1}^3 \frac{1-q^2}{(1-q)^2+2q(1-\cos p_i)}.
\]
于是 \(\|K_\ell^{1/2}\|^2\lesssim\ell^3\)，
\(\|\nabla K_\ell^{1/2}\|^2\lesssim\ell\)：每个含 \(2(1-\cos p_i)\) 的乘积，其第 \(i\) 项至多 \(C/\ell\)，其余两项各至多 \(C\ell\)。由差分乘法公式，
\[
 \|\mathcal D^{1/2} M_a K_\ell^{1/2}\|^2
 \lesssim_g \ell/N+(\ell/N)^3.
\]
对任意有限支撑 \(h\)，以 \(\langle h,M_aK_\ell^{1/2}v\rangle
=\langle\mathcal D^{-1/2}h,\mathcal D^{1/2}M_aK_\ell^{1/2}v\rangle\) 对偶，得到
\(M_aK_\ell M_a\preceq C_g(\ell/N+(\ell/N)^3) G\)。秩一项 \(aa^T\preceq G\) 则直接是 \(G\) 的 Cauchy–Schwarz：\((h^TGw)^2\le(h^TGh)V\)。因此 \(G-L\succeq0\) 对全格点的每个有限限制同时成立。

此外，可保留 even-port-transfer (2.7) 的端点下界
\(R_{xy}\ge G(x-y)\max(F_x/F_y,F_y/F_x)\)。因为 \(F_x\asymp_g N^3/(N+|x|)\)，右边总至多 \(C_g[(1+d)^{-1}+N^{-1}]\)，其中 \(d=|x-y|_1\)。当 \(d>\ell\) 时由 \(\varepsilon_N=B/\ell\) 支付；当 \(d_0\le d\le\ell\) 时，取固定 \(d_0\) 足够大，由 \(K_\ell\ge e^{-1}\) 支付。最后当 \(1\le d<d_0\)，由 \(F_{x+z}/F_x=1+O_g(d_0/N)\) 一致及 \(\sup_{z\ne0}G(z)<1\)，对大 \(N\) 也成立。该相对控制可将差分移到 \(w\) 来得到：在任一距固定原点 \(O(N)\) 的扩大盒中，\(F_x\gtrsim N^2\) 且绝对差分 \(O(N)\)；在外部，最大差分至多 \(C N^2/(N+|x|)\)。严格的 \(\sup_{z\ne0}G(z)<1\) 来自 \(\langle\delta_0-\delta_z,G(\delta_0-\delta_z)\rangle>0\) 与 \(G(z)\to0\)。

## 微观融合与固定时刻的冲突

按原文设 \(D_{xx}=\sqrt{w_x/F_x}\)，\(u_x=\sqrt{w_xF_x}\)，\(A=DLD\)。确切有
\[
 \operatorname{Tr}A=1,\quad
 \delta:=w^TLw/V=\sum_{x,y}\nu_x\nu_yR_{xy},\quad
 \operatorname{Tr}A^2\le\delta,\quad
 A=uu^T/V-DCD/(2V).
\]
因为 \(\sum_y K_\ell(x,y)\lesssim\ell^3\)，
\[
 \delta\lesssim_g(\ell/N)^3+\varepsilon_N\longrightarrow0.
\]
与此同时 \(0\le\eta_{xy}\le2|x-y|_1/\ell\)，所以任意预定的 \(s_N=o(\ell_N)\) 窗内可以一致融合。比如取 \(\ell_N=N/\log N\)，对每个固定 \(\gamma<1\)，所有 \(|x-y|\le N^\gamma\) 的 \(\eta\) 都一致趋零。

若 \(P_{N,t}\) 是原文的正 Dirichlet 扩散核，令 \(b_N(t)=u^TP_{N,t}u/V\)。与原文同样 \(b_N(t)\ge 1-C_gt\)：其平滑几何证明仅用正二点核、平移和源方差比较，这些在这里成立。另一方面，直接用 \(\max(P_{N,t})\lesssim (N^2t)^{-3/2}\) 和 \(\sum_xu_xu_{x+z}\le V\) 给
\[
 0\le\operatorname{Tr}(AP_{N,t})
 \lesssim t^{-3/2}(\ell/N)^3 +\varepsilon_N b_N(t).
\]
即使 Coulomb 二点尺度律和所有上述支配同在，任一固定物理 \(t>0\) 的热连接平均仍趋零。取趋零时刻 \(t\ll(\ell/N)^2\) 确能进入融合窗口，但其热核质量不能替代固定 \(t\) 的下界。

## 多源对称性的检验

不能只用上一构造回答「同一个四点张量」的问题。另构造一个与源无关的四点测试张量。设 \(P_1,P_2,P_3\) 为三种配对的 \(G_{ij}G_{kl}\)，
\(m=\min_jP_j\)、\(S=\max_i\prod_{j\ne i}G_{ij}\)，并记四点最小间距 \(d\)、直径 \(b\)。令
\[
 Q^{\rm sym}(x_1,x_2,x_3,x_4)
 =2\{S+(m-S)\exp[-d/\max(1,b/\log(2+b))]\}.
\]
这与原构造是**不同**的反模型，不声称同时保有其逐源 Loewner 性质。该张量平移不变、全对称，统一用于所有源的二次收缩。格点归一化 Green 函数是随机游走命中概率，强马尔可夫性给 \(G_{jk}\ge G_{ji}G_{ik}\)，所以 \(S\le m\)。因此保留了所有配对的 Lebowitz 上界和 source-star 下界；若两个点重合在 \(x\)，则 \(S=m=G_{ax}G_{bx}\)，保留精确重复标签 \(Q^{\rm sym}(a,b,x,x)=2G_{ax}G_{bx}\)。

这个张量也可兼容「无宏观缺陷、强次宏观融合」。计算 Binder 时以归一化的乘积 \(w_aw_bw_xw_yG_{ax}G_{by}/V^2\) 取样；若某一距离小于 \(\epsilon N\)，在同一 Wick 对内的概率至多 \(C_g(\epsilon+N^{-1})^2\)（局部 Green 求和），在两个独立对之间至多 \(C_g(\epsilon+N^{-1})^3\)（各端点边缘密度 \(O_g(N^{-3})\)）。其余构形 \(S/P_1=O_{\epsilon,g}(N^{-1})\)，且 \(d\ge\epsilon N,\ b\lesssim_g N\)，故 \(Q^{\rm sym}/(2P_1)\to0\) 一致。先取 \(N\to\infty\) 再取 \(\epsilon\downarrow0\)，得 \(\delta^{\rm sym}_N\to0\)。

对支撑内的固定根 \(x,y\) 及 \(|x-y|\le N^\gamma,\ \gamma<1\)，用 \(\pi_x(a)\pi_y(b)=w_aw_bG_{ax}G_{by}/(F_xF_y)\) 取样。剔除 \(|a-x|\) 或 \(|b-y|\le\epsilon N\) 的 \(O_g((\epsilon+N^{-1})^2)\) 质量。余下两种交叉 Wick 比例一致趋于 1（Green 渐近和 \(x,y\) 距离次宏观）；近对乘积 \(G_{xy}G_{ab}\) 则至少为交叉项的 \(c_{\epsilon,g}N^{1-\gamma}\) 倍。又 \(d\le N^\gamma,\ b\gtrsim\epsilon N\)，故指数项趋于 1。先取 \(N\to\infty\) 再取 \(\epsilon\downarrow0\)，得归一化核 \(R^{\rm sym}_w(x,y)=\sum_{a,b}w_aw_bQ^{\rm sym}(a,b,x,y)/(2F_xF_y)\) 一致趋于 1。由此，单独加入全张量对称性、共同源、三个配对的逐点正性和重复标签，并不足以排除次宏观融合与宏观缺陷消失并存。

**本构造明确失去的一条强跨尺度约束。** 在真 Ising 模型，对每一对 \((a,b)\)，原 [DSS Hessian 论证](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/deletion-transfer.md#1-independently-checked-matrix-input) 给 \(Q(a,b,\cdot,\cdot)\succeq0\)，不只是收缩后 \(L_w\succeq0\)。归一化
\[
 K_{ab}(x,y)
 =\frac{Q(a,b,x,y)}{2\sqrt{G_{ax}G_{bx}G_{ay}G_{by}}}
\]
必须是单位 Gram。取 \(a=(-n,0,0),b=(n,0,0),x=(0,2n,0),y=(0,-2n,0)\)，以及 \(z=(0,0,T)\)。对上面的 \(Q^{\rm sym}\)，\(K_{ab}(x,y)\to0\) 随 \(n\to\infty\)；而对每个足够大的固定 \(n\)，\(K_{ab}(x,z),K_{ab}(y,z)\to1\) 随 \(T\to\infty\)。确实 \(G_{ax}=G_{bx}=G_{ay}=G_{by}<G_{ab}\) 对大 \(n\) 由 Coulomb 渐近成立，\(G_{xz}/G_{az}\to1\) 且 \(G_{az}=G_{bz}\)；故远 \(z\) 时最小 Wick 乘积为两相等的交叉项，指数因子也趋于 1。单位 Gram 的距离三角不等式会迫使 \(K_{ab}(x,y)=1\)，矛盾。可见将一个共同远端用于不同局部源的耦合，是适合排除此类反模型的真实结构；不是已经证明全部真实约束仍不足。

**远端锚点判据。** 对真正的 \(Q=-U_4\)，对每个 \(a,b\) 可各选同一远端 \(z=z(a,b,N)\) 用于所有 \(x\)（无须在 \(w\) 的支撑内）。DSS 的二次型 Cauchy–Schwarz 给
\[
 \boxed{\quad \delta_N \ \ge\
 \frac{1}{V_N^2}\sum_{a,b}w_aw_b
     \left(\sum_xw_x\,\frac{Q(a,b,x,z)}{2\sqrt{G_{az}G_{bz}}}\right)^2 .
 \quad}
\]
证明是对固定 \(a,b\) 的 PSD 切片以 \(w,\mathbf 1_z\) 两个向量测试，并用 \(Q(a,b,z,z)=2G_{az}G_{bz}\)，最后对 \(a,b\) 作同权收缩。选择 \(z\) 时可先固定 \(N\)，再任取远端极限；不能分别为不同 \(x\) 优化后代入同一个和的平方。对原切换公式，
\[
 \frac{Q(a,b,x,z)}{2\sqrt{G_{az}G_{bz}}}
 =G_{ax}\sqrt{G_{bz}/G_{az}}\,
   {\mathbb P}^{ax,bz}(a\leftrightarrow b\text{ in the union}).
\]
所以在该判据的右边，\(z\) 可先走到无穷。借 [长对源局部 IIC 传递](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-window-pair-source-iic.md) 的固定窗极限及固定平移二点比，正下界可用 \(ax\) 原有限对源电流与一条 \(b\)-根原 IIC，在给定有限窗内并集相连的概率代入；无需把 \(ax\) 电流也换成 IIC，无真空增广，无需交换移动窗口和远端极限。这是合法的「三个有限点加一个远端」目标。对每个固定 \(N\)，\((a,b,x)\) 只有有限和，窗口可按 \(N\) 选有限再取远端极限。若对一个良好源区域，\(\sum_x w_xG_{ax}\mathbb P^{ax,b\infty}(\text{窗内相连})\) 为 \(\chi_N\) 同阶，且有 \(cN^6\) 个 \((a,b)\) 的权重下界，则右边有正常数。 现有 source-star 在分离构形只保住多一个衰减的 \(G\) 因子；独立双增广 IIC 的旧相交估计也不给所需的原有限对源–IIC 并集概率。该估计仍未支付。

**与容量路线可直接合接。** 在取远端之前，用 [固定端点 native–augmented 比较 (9)–(10)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md#2-fixed-endpoint-comparison-on-an-arbitrary-finite-graph)，把物理连通率下界成原 \(ax\) 奇边分量 \(S_{ax}\) 与独立 \(bz\) 对源加真空分量相交率的一半。对每个固定 \(N\) 可先限制相交点为任意给定有限集合 \(W\)，然后送 \(z\to\infty\)。保留有限窗口内的增广侧路径再扩大窗口，所得是真正增广 \(b\)-IIC；其 [一、二点命中公式](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-mixed-local-iic-meeting.md#2-gaussian-roots-and-their-true-one-hit-intensity) 是 \(p_b(u)=G(u-b)\) 和 \(P(u,v\text{ 都命中})\le G(u-v)[p_b(u)+p_b(v)]\)。没有假设两个增广分量能替代原物理电流。

对实际 \(S=S_{ax}\cap W\) 条件二阶矩，得
\[
 \liminf_{|z|\to\infty}\mathbb P^{ax,bz}(a\leftrightarrow b)
 \ \ge\ \tfrac12\, E^{ax}\, \mathfrak C_b(S),\qquad
 \mathfrak C_b(S)
   :=\sup_{\substack{\xi\ge0\\ 0\ne\xi\text{ 支撑于 }S}}
 \frac{(\sum_u\xi_u p_b(u))^2}
      {\sum_{u,v}\xi_u\xi_v G(u-v)[p_b(u)+p_b(v)]}.
\]
空集值为零。取计数 \(\sum_{u\in S}\xi_u\mathbf 1_{\{u\text{ 命中}\}}\) 即证二阶矩比；有限 \(W\) 上最优权重可依赖 \(S\)，仍独立于增广 IIC。若 \(W\) 是 \(p_b\asymp h_N\) 的宏观区域，则 \(\mathfrak C_b(S)\asymp h_N\operatorname{Cap}_G(S)\)，这里普通容量的分子是 \((\sum_u\xi_u)^2\)，分母是 \(\sum_{u,v}\xi_u\xi_vG(u-v)\)。例如在假设 \(A_c>0\) 的 Coulomb 支上，\(W\) 与 \(b\) 距离同阶 \(N\)，需要 \(E\,\operatorname{Cap}_G(S)\gtrsim N\)（或相应的正容量下位数）在一个固定相对几何的三点源分区上付清。取 \(x,y\) 在同一个直径 \(\rho N\) 的正源窗即可让锚点平方落在近对 OPE 构形；\(\rho>0\) 先固定。已知确定性强制路径在 Coulomb 核下靠首个径向代表只给 \(N/\log N\) 量级容量证书，不能在这里得常数。新判据移掉了第二条有限长腿及移动窗的 TV 比较，未移掉这笔本征容量费用。

**固定近对窗口的混合形式。** 令 \(u,v,h\ge0\) 分别位于远标记窗 \(A,B\) 与近对窗 \(X\)，令 \(F_h(a)=\sum_x h_xG_{ax}\)，\(D_{\rm mix}=\sum_{a,b,x,y}u_av_bh_xh_yQ(a,b,x,y)\)。在同一个 \(a,b\) 切片中，两次投影向量都取 \(h\)，锚点仍对所有 \(x\) 共用。于是
\[
 \boxed{\quad \frac{D_{\rm mix}}{2}\ \ge\ \frac14
 \sum_{a,b}u_av_b\!
 \left[\sum_x h_xG_{ax}\,
       E^{ax}\mathfrak C_b(S_{ax}\cap W_{abx})\right]^2 .\quad}
\]
有限 \(W_{abx}\) 可随 \(a,b,x,N\) 选，极限仍先固定这些量后送共同 \(z\) 到无穷。原 Wick 值是 \(2(\sum_a u_aF_h(a))(\sum_b v_bF_h(b))\)。若 \(F_h(a)\asymp F_h(b)\)（例如 \(A,B\) 同在一个远于 \(X\) 的相对小窗，二点核在这些距离同阶），则只需在此 Wick 原权下，让 \(h_xG_{ax}/F_h(a)\) 平均的 \(E^{ax}\mathfrak C_b\) 在一批正权重的 \(a,b\) 上有固定下界。可以让 \(A,B\) 位于同一直径 \(\rho N\) 的远窗、\(X\) 也取直径 \(\rho N\)，且两窗隔开 \(\asymp N\)。这是双近对 OPE；也可不要求 \(A,B\) 靠拢来检验单近对。若这些窗的 Wick 权相对于原固定正源的 \(V_N^2\) 有正下界（例如 Coulomb 下固定非零窗比例），取原源逐点支配 \(u,v,h\) 后，逐项非负便把该混合判据转回原 Binder。没有证明这些窗中的容量下界。

## 留下的研究目标

两种校准均**不是 Ising 自旋场**。第一种只给定增长源的响应矩阵，没有共同四点张量，也没有把 \(G-L\) 表示为真实带源电流删域后的平均；随机划分的同盒解释不等于原始电流并集连接。第二种有共同四点张量，但恰好违反了固定端点 DSS 正性。

因此停止只靠「二点自相似 + Gram/删除支配 + 次宏观融合」推出固定 \(t\) 缺口的尝试。下一步需要能区分上述校准的真实跨尺度输入。例如：在正源平台对 \(r\asymp\sqrt t\,N\) 的端点，控制原始远端权重下两条带源电流在 \(O(r)\) 守卫域中的并集连接；或者用多个源的同一四点张量，比对局部块热响应和宏观源热响应。所需不等式仍是 \(\limsup_N\operatorname{Tr}(A_NP_{N,t})>0\)（一个固定 \(t>0\) 即可），未证。
