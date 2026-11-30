# 局部温度脉冲后的真实磁化回返

2026-11-30，作者推导。让精确临界的二次倾斜态从典型的大磁化起步，只在探针四周的立方内将最近邻逆温度暂时降到 \(\beta_R<\beta_c\)。在原格点 Langevin 时钟的 \(R^\theta\) 时间内可以使实际自旋磁化回到任给的固定区间，\(0<\theta<1\)。恢复 \(\beta_c\) 并继续运行 \(c\log R\) 后，回返概率仍趋于一。若原 Binder 缺口趋零，只记录末时磁化是否位于这个区间，临界路径上该结果的概率已小到 \(\exp[-c/(S_R\sqrt{D_R}\,R^\theta)]\)。初末读数都使用同一个临界自旋条件核。

## 同一噪声上的温度脉冲

采用[题面](../input/problem.md)的原归一化，\(Y=\sum_i a_i\sigma_i\)，\(S=\sum_i a_i^2\)，\(A=\sum_i a_i\)，\(D=3-\mathbb E_{\mu_c}Y^4\)，\(\epsilon=(D/3)^{1/4}\)。原临界态给 \(S\asymp_\varphi1/\chi_R\)、\(S\le C_\varphi R^{-4/3}\)。固定 \(R\) 后先耗尽外部自由盒。下文分析 \(D\to0\) 的任一序列。在临界二次倾斜态 \(\nu_c=Z_c^{-1}e^{Y^2/2}\mu_c\) 中，设

\[
 \mathcal A_R=\{1\le\epsilon |Y_0|\le4\}.
\]

有 \(\nu_c(\mathcal A_R)\ge c>0\)，且 \(\nu_c(|Y|\le K)\le C(K+1)\epsilon\)。事实上 \(\epsilon(Y+G)\) 的密度在 \([2,3]\) 上有固定正下界，\(G\) 为在 \(\nu_c\) 下独立的标准高斯。两个过程都从 \(\nu_c\) 在 \(\mathcal A_R\) 上的条件律启动。[二点的探针比较 (7)](source-geometry.md) · [Lee–Yang 密度界、核心质量及 \(S\) 界 (1)–(3)](path-entropy.md)

取固定 \(s>1\)。在[逐格点、逐键的噪声矩阵](lattice-langevin.md)上添加一行 \(a^\mathsf T\)，所得矩阵记为 \(Q\)。格点行是 \(s e_i^\mathsf T\)，边 \(e=ij\) 的行是 \(\sqrt{\beta_e}(e_i+e_j)^\mathsf T\)。新行对应二次倾斜。对固定的 \(\beta_e\)，以下联合律给出精确的自旋边际和条件采样，

\[
 d\pi(\sigma,z)\ \propto\ e^{-|z|^2/2+z\cdot Q\sigma}\,dz,\qquad
 \pi_\sigma\ \propto\ e^{Y^2/2}\mu_{\{\beta_e\}},\qquad
 z\mid\sigma=Q\sigma+\zeta,\quad \zeta\sim N(0,I).
 \tag{1}
\]

给定 \(z\)，各自旋独立，均值为 \(\tanh(Q^\mathsf Tz)_i\)。对一条预定的局部变温过程使用独立单位布朗运动，

\[
 dz=(-z+Q_t\tanh(Q_t^\mathsf Tz))\,dt+\sqrt2\,dW,\qquad
 C(z)=s^{-1}\sum_i a_i z_i,\qquad
 \tau=|\nabla C|^2=S/s^2 .
 \tag{2}
\]

\(C\) 只读格点行，各温度下的平衡联合律均有 \(C=Y+N(0,\tau)\)，其中噪声与该时刻的自旋独立。初态先抽上述临界自旋，再按 (1) 生成全部坐标。给定末时坐标，按当时的条件核抽一次真实自旋。连续时间属于 (2) 的扩散。

取边长 \(O_\varphi(R)\) 的立方 \(B\)，探针支撑至其边界的距离至少 \(R\)。在 \(0<t<T_R=R^\theta\) 将 \(B\) 内部键置于 \(\beta_R\)，其余键可以始终保持 \(\beta_c\)。在 \(T_R\) 恢复全部临界键，再运行 \(0\le u\le c_\theta\log R\)。令 \(\ell_R=\log\log(e^e+R)\)，\(\eta>0\) 为原二点红外改进中的指数。下列是两种充分的温度条件，第一种直接指定一个脉冲，

\[
 \beta_c-\beta_R=\frac{K_\theta}{\log R\,\ell_R^{3\eta}},
 \qquad\text{或}\qquad
 \beta_c/2\le\beta_R<\beta_c,\quad
 \xi_{\beta_R}\le k_\theta\log R\,\ell_R^{2\eta}.
 \tag{3}
\]

\(K_\theta\) 取足够大，\(k_\theta\) 取足够小，\(\xi_\beta\) 是无限体积轴向指数关联长度。在任一条件下，对每个固定 \(K>0\)，脉冲过程 \(\mathbb Q\) 满足

\[
 \inf_{0\le u\le c_\theta\log R}
 \mathbb Q\bigl(|Y_{T_R+u}|\le K\mid\mathcal A_R\bigr)\ \longrightarrow\ 1 .
 \tag{4}
\]

这是一族确定观察时刻的概率下界，亦适用于在该段独立均匀抽取一个观察时刻。端点 \(u=0\) 按恢复后的临界条件核读取。

## 亚临界扩散的指数弛豫

先在有限自由立方中研究固定 \(\beta\in[\beta_c/2,\beta_c)\) 的 (1)。写 \(\chi(b)=\sum_xG_b(0,x)\)，\(I_\beta=\int_0^\beta\chi(b)\,db\)，假设 \(v=S\chi(\beta)\le1/2\)。若 \(\rho_\beta\) 是连续边际，则

\[
 {\rm Ent}_{\rho_\beta}(f^2)
 \le 2H_\beta\int|\nabla f|^2\,d\rho_\beta,\qquad
 H_\beta\le C_\varphi\exp(C_\varphi I_\beta).
 \tag{5}
\]

沿 \(0\le r\le1\) 同时把 \(\beta\) 与秩一自旋耦合 \(aa^\mathsf T\) 乘 \(r\)。用标量高斯 \(h\) 展开秩一项，普通自旋的条件场为 \(\sqrt r\,h a\)。\(h\) 的负对数密度二阶导数至少 \(1-rS\chi(r\beta)\)，因为任意该实场下的协方差逐项受 \(G_{r\beta}\) 上盖。对任意实向量 \(d\)，\(d\cdot\sigma\) 的条件自旋方差至多 \(\|d\|_2^2\chi(r\beta)\)，条件均值关于 \(h\) 的导数绝对值至多 \(\sqrt{rS}\,\chi(r\beta)\|d\|_2\)。在 \(h\) 的一维 Poincaré 界里代入，再作全方差分解，得到此耦合下零场自旋协方差的算子范数至多

\[
 \frac{\chi(r\beta)}{1-rS\chi(r\beta)}\le2\chi(r\beta).
\]

原自旋相互作用矩阵的范数至多 \(6\beta_c+S\)，由添加对角和常数重标可符合 Bauerschmidt–Dagallier 定理 1.1 的归一化。按该文注 1.3 用上述协方差范数沿 \(r\) 积分，得到真实倾斜自旋律相对于逐点翻转型的对数 Sobolev 常数倒数至多 \(C e^{C I_\beta}\)。[Ding–Song–Sun 的外场协方差比较](https://arxiv.org/abs/2107.09243) · [Bauerschmidt–Dagallier，定理 1.1、注 1.3](https://arxiv.org/abs/2202.02301)

将自旋估计传给 (2)。按 (1) 对 \({\rm Ent}(f^2)\) 条件分解，给定自旋的项由平移高斯的对数 Sobolev 界处理。另一项对 \(g(\sigma)=(\mathbb E[f^2\mid\sigma])^{1/2}\) 使用自旋不等式。固定其余自旋并置 \(l_i=Q_{\cdot i}\)。相邻两高斯中心写为 \(v_0\pm l_i\)，中间高斯 \(N_t=N(v_0+t l_i,I)\)，\(-1\le t\le1\)。\((N_tf^2)^{1/2}\) 的导数绝对值至多 \([N_t(l_i\cdot\nabla f)^2]^{1/2}\)。中间密度至多为两端点密度的凸组合乘 \(e^{|l_i|^2/2}\)，由高斯配方和加权算术几何均值即得。这里 \(\sup_i|l_i|^2\le C\)，单点条件自旋的两个概率均有常数下界，因为 \(\max_i a_i A\le C_\varphi S\)。所以翻转差的平方求平均后至多 \(C\mathbb E_{\rho_\beta}(l_i\cdot\nabla f)^2\)。用 \(\|Q\|^2\le s^2+12\beta_c+S\) 对 \(i\) 求和得到 (5)。

在 \(B\) 的边界先将跨界键置零。内部的初始自旋律可以任取，条件高斯使用临界 \(Q_c\)；只需保留内部行及秩一行。它的连续边际相对于 \(\rho_\beta\) 的初始熵至多 \(C|B|\)。事实上自旋目标律最小原子至少 \(e^{-C|B|}\)，用到 \(A^2\le |B|S\)，两个条件高斯中心的距离平方也至多 \(C|B|\)。先在自旋与高斯的联合律比较，再作投影。沿 (2) 的熵耗散给任意 \(t\ge0\)

\[
 \big\|\mathcal L(z_t)-\rho_\beta\big\|_{\rm TV}
 \le C |B|^{1/2}e^{-t/H_\beta}.
 \tag{6}
\]

在亚临界条件核下抽取的末时真实自旋满足

\[
 \mathbb Q_{\rm cut}(|Y_t|>K)
 \le \frac{2}{\sqrt{1-v}}e^{-(1-v)K^2/(2v)}
       +C|B|^{1/2}e^{-t/H_\beta}.
 \tag{7}
\]

为见第一项，将 \(e^{Y^2/2}\) 展成一维高斯积分，对普通零场自旋用 \(\mathbb E_\beta e^{hY}\le e^{v h^2/2}\)。加上测试实场并完成平方，所得倾斜矩母函数至多 \((1-v)^{-1/2}e^{v h^2/[2(1-v)]}\)；对双侧尾分别优化 \(h\) 即得。

温度积分由原模型的对数改进控制。在 \(t=\beta_c-\beta\downarrow0\) 时，

\[
 I_\beta\le C\frac{\sqrt{\chi(\beta)}}{[\log(2+\chi(\beta))]^{3\eta/2}}
 \le C\min\left\{
       \frac{\xi_\beta}{[\log(2+\xi_\beta)]^{2\eta}},
       \frac{1}{t[\log(2+1/t)]^{3\eta}}
       \right\}.
 \tag{8}
\]

第一式来自把温度微分不等式沿磁化率积分，第二式分别代入质量界和温差界。结合 (3)，有 \(\chi(\beta_R)\le C_\theta(\log R)^2\ell_R^{3\eta}\)、\(v=o(1)\)，也可使 \(H_{\beta_R}\le R^{\theta/2}\)。这给出了 (7) 在亚临界段的实际弛豫时间。[热窗口中的泡图与温度积分](thermal-window.md) · [从临界红外界到亚临界质量，式 (11)](coulomb-rate.md)

## 恢复原逆温度

在截断边界的过程中，到 \(T_R\) 时已可用 \(\rho_{\beta_R}\) 作初态，(6) 给出的误差在此后任意 Markov 转移下仍受同一上界控制。令 \(P_u^c\) 为重新使用临界 \(\beta_c\) 的 (2)，\(f(z)=a^\mathsf T\tanh(Q_c^\mathsf Tz)\) 是实际临界条件读数的均值。自旋翻转给 \(\rho_{\beta_R}P_u^cf=0\)，\(\|\nabla f\|_\infty^2\le C S\)。临界漂移的导数范数统一有界，故 \(\|\nabla P_w^cf\|_\infty^2\le CS e^{Cw}\)。给定起点的末时方差等于 \(2\int_0^u P_w^c|\nabla P_{u-w}^cf|^2\,dw\)，至多 \(C S e^{Cu}\)。对于初态造成的方差用 (5) 的 Poincaré 推论。最后再加入给定末时 \(z\) 时实际自旋独立采样的方差，至多为 \(S\)，得到

\[
 \mathbb E_{\rho_{\beta_R}P_u^c}Y^2
       \le C S(1+H_{\beta_R})e^{Cu}.
 \tag{9}
\]

同式适用于公共线性读数 \(C(z)\)，其梯度平方为 \(\tau\)。由于 \(S\le CR^{-4/3}\) 且 \(H_{\beta_R}\le R^{\theta/2}\)，取足够小的正 \(c_\theta\) 后，(9) 一致趋零到 \(u=c_\theta\log R\)。这里的自旋实现和读数都在恢复后的原临界温度。

接回实际跨界键。将截断与未截断的两条 (2) 从同一临界初态用同一噪声耦合，外部键在两份实验中取相同的值。仅由跨界键改变产生的漂移差支撑在距 \(\partial B\) 有界距离的行上，范数至多 \(C R\)，因为双曲正切有界，而且新添的秩一行只读取探针支撑。两轨迹的其它漂移差可写成 \((-I+Q_t V_tQ_t^\mathsf T)(z_t-\tilde z_t)\)，\(V_t\) 为对角矩阵，取值在 \([0,1]\)。每个因子 \(Q_t V_tQ_t^\mathsf T\) 的算子范数至多固定 \(b\)。从边界传播到任一探针的格点行、关联边行或秩一行，至少须 \(cR\) 次因子。迭代积分方程，在 \(t\le R^\theta+c_\theta\log R\) 上，这些读数行的坐标差范数至多

\[
 C R t \sum_{n\ge cR}\frac{(bt)^n}{n!}\le e^{-c'R}.
 \tag{10}
\]

两份末时自旋用相同均匀数逐格抽取。探针支撑内有任一读数自旋不同的概率，至多为 \(C R^{3/2}\) 乘 (10) 的坐标差，因为双曲正切是 1-Lipschitz 且 \(\|Q_t\|\) 有界。这个比较对包含 \(B\) 及其邻边的全部外盒一致。故 (4) 适用于只在 \(B\) 内改变逆温度的原扩散，也适用于均匀温度脉冲。每个固定 \(R\) 可在有限外盒先取极限，局部记录也由同一尾和在更远的截断边界下逼近。

## 终点一个比特的似然

令 \(\mathbb P\) 为不施加脉冲、从相同临界倾斜条件初态 \(\mathcal A_R\) 运行的 (2)。对任意 \(T\ge0\)、固定 \(K\)，有

\[
 p_T=\mathbb P(|Y_T|\le K\mid\mathcal A_R)
 \le C_K\min\left\{\epsilon,\
         \exp\!\left[-\frac{c}{S\epsilon^2(1+T)}\right]\right\}.
 \tag{11}
\]

第一项由无条件临界平稳性、核心质量上界及 \(\nu_c(\mathcal A_R)\ge c\) 得到。对第二项，先在无条件临界平稳扩散上使用

\[
 \mathbb E e^{h(C_T-C_0)}\le e^{h^2\tau T}.
\]

事实上 \(\|e^{-hC}P_T^c e^{hC}\|_{2\to2}\le e^{h^2\tau T}\)。对光滑截断的线性 \(C\) 共轭 Dirichlet 型，生成元实部至多 \(h^2\|\nabla C\|_\infty^2\)，再取截断极限即可。两个端点的 \(C_j-Y_j\) 边际均为 \(N(0,\tau)\)。Hölder 不等式作用于这三段增量，给 \(\mathbb E e^{h(Y_T-Y_0)}\le e^{3h^2\tau(1+T)}\)。在 \(\mathcal A_R\) 与末时核心的交集上 \(|Y_T-Y_0|\ge1/\epsilon-K\)，取双侧尾并优化 \(h\) 得 (11)。同理，末时只读 \(|C_T|\le K\) 也满足 (11)，其无条件核心上界由独立高斯卷积和 \(\nu_c(|Y|\le K+|g|)\le C(K+|g|+1)\epsilon\) 得到。

令 \(q_T\) 是某个协议在相同条件初态下得到末时核心的概率，\(L_{\rm bit}\) 为该比特相对临界记录的似然。两个 Bernoulli 律直接给

\[
 {\rm KL}_{\rm bit}\ge q_T\log(1/p_T)-\log 2,\qquad
 \mathbb E_{\mathbb P}L_{\rm bit}^2\ge q_T^2/p_T.
 \tag{12}
\]

对 (3)–(4)，\(T=R^\theta+u\) 时 \(q_T\to1\)。故这一个比特的相对熵已有 \(c/(S\epsilon^2 R^\theta)\) 下界，二阶似然矩至少是该量的指数。对其它任何能在 \(T\asymp 1/(S\epsilon^2)\) 的实际慢时间上产生固定正终点核心概率的协议，(11)–(12) 仍给 \(c\log(1/\epsilon)\) 的比特相对熵下界。

也可以读真正的首次进入。给定预定的 \(M\) 个时刻 \(0<t_1<\cdots<t_M=T\)，每次由当时条件核抽取原自旋并报告磁化，保留「至少有一次进入核心」这个比特。在临界参考过程上，

\[
 \mathbb P\!\left(\min_{j\le M}|Y_{t_j}|\le K\mid\mathcal A_R\right)
 \le C\left\{
         e^{-c/[S\epsilon^2(1+T)]}
         +(M+1)e^{-c/(S\epsilon^2)}
       \right\}.                                             \tag{12a}
\]

令 \(f(z)=a^\mathsf T\tanh(Q_c^\mathsf Tz)\)。在未条件化的平稳过程中，\(f(z_t)-f(z_0)\) 的两倍等于前向 Dynkin 鞅与反向 Dynkin 鞅相应增量的差。两鞅在 \([0,T]\) 的二次变差都至多 \(CST\)，因为 \(\|\nabla f\|_\infty^2\le CS\)。指数鞅的极大不等式给 \(\mathbb P(\sup_{t\le T}|f(z_t)-f(z_0)|>1/(4\epsilon))\le C e^{-c/(ST\epsilon^2)}\)。每次实际报告及初态的 \(|Y-f(z)|\) 在给定该时刻坐标后都有 \(2e^{-c/(S\epsilon^2)}\) 的 \(1/(4\epsilon)\) 越界概率，由条件自旋的独立性即得。扣除这些事件并除以 \(\nu_c(\mathcal A_R)\) 得 (12a)。在 (4) 的短时钟上，即使 \(\log(M+1)=o(1/(S\epsilon^2))\)，这个首次进入比特的临界概率仍至多为 \(C e^{-c/(S\epsilon^2 R^\theta)}\)，而脉冲下末次报告已使其概率趋一。

还可在公共读数 \(C_t\) 自身的过滤下识别必须付出的磁力。对路径律 \(U=\mathbb P,\mathbb Q\)，记

\[
 \widehat m_U(t,C_{[0,t]})
 =\mathbb E_U[a^\mathsf T\tanh(Q_t^\mathsf Tz_t)\mid C_{[0,t]}].
\]

保持同一条件初态，记 \(U_C\) 为其 \(C\) 路径边际。在这个过滤下 \(C\) 的漂移是 \(-C+\widehat m_U\)，扣掉漂移所得连续鞅的二次变差为 \(2\tau t\)。两条路径的初始 \(C\) 同律，且 \(|\widehat m_U|\le A\)。在各固定 \(R,T\) 上分别相对于同初态的 OU 律应用 Girsanov，得到精确式

\[
 {\rm KL}(\mathbb Q_C\Vert\mathbb P_C)
  =\frac1{4\tau}\int_0^T
      \mathbb E_{\mathbb Q}|\widehat m_{\mathbb Q}-\widehat m_{\mathbb P}|^2\,dt.
 \tag{13}
\]

用 (9) 与 (10) 检验公共 \(C_T\) 的核心，再对其单个指示量使用 (11)–(12)。在本脉冲时钟上，(13) 中未除以 \(4\tau\) 的积分至少为 \(c/(\epsilon^2 R^\theta)\)。这里驱动力的条件平均只读取一个磁化方向的连续记录。两个固定磁端点下的外场响应路径似然和短刷新造成的冷启动核心信号分别已有其它估计。本实验在相同的临界大磁化准备与末时临界测量核之间给出强回返，然而该回返对应的临界单比特概率仍可指数小。原题的固定正回返或 Binder 下界仍需原临界空间结构的输入。[外场响应似然的投影](langevin-compensation.md) · [真实逐点刷新与冷启动](physical-refresh.md)
