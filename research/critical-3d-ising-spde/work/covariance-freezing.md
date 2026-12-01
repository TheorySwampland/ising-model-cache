# 固定原二点约束的四次 Langevin 冻结

2026-11-30，作者推导。给定有限自由图上的真实最近邻 Ising 律，可以在从连续高斯到硬自旋的整条四次势插值上，**精确固定指定的原二点函数**。若只固定每站方差和原边的两点，插值的 Langevin 漂移始终只用该站及其原来的邻居。若指定所有站点对，起点就是协方差完全相同的高斯场，沿途可能需要非局域二次漂移。在两种插值的硬端，整个符号阵列都收敛到原来的最近邻 Ising 律。对有界度图，硬端的熵误差有体积一致的密度上界。下述构造也给出一项全程的正积分和原 Binder 的一项有符号积分。

## 约束的连续平衡态

设原自由图 \(V,E\) 有 \(n\) 个点，最大度 \(\Delta\)，边耦合 \(0\le J_{ij}\le J_0<\infty\)，记其零场 Ising 律为 \(\mu\)，全部二点为 \(G\)。取包含所有对角和原边的指标集 \(\mathcal A\)，每个无序对只列一次；它可以包含所有点对。以 \(T(x)=(x_ix_j)_{ij\in\mathcal A}\) 为约束量，规定 \(E T=G|_{\mathcal A}\)。

用 \(\rho_\lambda(dx)\propto \exp[-\lambda(x^2-1)^2-b_\lambda x^2]dx\) 作单站参照，其中 \(b_\lambda\) 唯一选到 \(E_{\rho_\lambda} x^2=1\)。\(\lambda=0\) 时 \(b_0=1/2\)。任意 \(\lambda>0\) 时，相对熵最小化
\[
       \min_{P:\,E_PT=G|_{\mathcal A}}
                          D(P\Vert\rho_\lambda^{\otimes n})
 \tag{1}
\]
有唯一解，记 \(\nu_\lambda\)。它的密度和实际可逆扩散为
\[
 \frac{d\nu_\lambda}{dx}\ \propto\
       \exp[-\tfrac12 x^{\mathsf T}K_\lambda x-\lambda\sum_i x_i^4],
 \qquad
 dX_i=-\big[(K_\lambda X)_i+4\lambda X_i^3\big]\,dv+\sqrt2\,dW_i .
 \tag{2}
\]
\(K_\lambda\) 只在 \(\mathcal A\) 支撑。表述 (1) 中的单站二次项被吸收入该矩阵。有限 \(\lambda>0\) 时正的四次项保证非爆炸及平衡可积，允许二次系数随 \(\lambda\) 变号。

为证存在性，\(G\) 正定，因为有限耦合使所有符号构形都有正质量。具有该协方差的连续高斯有全支撑，故所需均值位于 \(T\) 的凸支撑内部。事实上非零的线性组合 \(v\cdot(T-E T)\) 是非常数的中心二次多项式，在该高斯下既取正值也取负值。因此对单位球中任一 \(v\) 有一块开集使此多项式至少为正常数，有限覆盖可统一该常数及各开集在 \(\rho_\lambda^{\otimes n}\) 下的正质量。指数族的对偶目标遂在参数范数趋于无穷时趋于无穷。其 Hessian 是 \(T\) 的正定协方差矩阵，唯一临界点满足 (1)。在 \(\lambda=0\)，解为满足约束的最大行列式高斯协方差，逆矩阵仅在 \(\mathcal A\) 非零。所需正定可行点由 \(G\) 提供，固定对角的闭可行集紧，奇异边界行列式为零。特别是给出全部约束时，初态恰为 \(N(0,G)\)。

## 同时在每个站点撤去少量独立误码

这里需保证全部二点可在接近硬端的连续竞争态中实现，且代价不随图的直径变坏。令 \(F_i\) 翻转第 \(i\) 枚符号，\(T_r\) 是各点独立、可靠度为 \(r\) 的二元对称通道，作为线性算子作用于符号密度。存在只依赖 \((\Delta,J_0)\) 的 \(r_0<1\)，使每个 \(r_0\le r\le1\) 均有真正的概率律 \(\mu^{[r]}\) 满足
\[
 T_r\mu^{[r]}=\mu,\qquad
 E_{\mu^{[r]}}\prod_{i\in D}\sigma_i
      =r^{-|D|}E_\mu\prod_{i\in D}\sigma_i,\qquad
 \left|\log\frac{\mu^{[r]}(\sigma)}{\mu(\sigma)}\right|\le C n(1-r).
 \tag{3}
\]
后一个结论在全阵列上逐构形成立。证明需核对逆向通道的正性。写 \(u=(r^{-1}-1)/2,\ q=u/(1+u)\)。逆通道是 \(\prod_i[(1+u)I-uF_i]\)。作用在 \(\mu\) 上，再除以 \((1+u)^n\mu(\sigma)\)，得到
\[
 Z(V)=\sum_{A\subset V}(-q)^{|A|}
                 \exp[-2\!\sum_{ij\in\partial_E A}J_{ij}\sigma_i\sigma_j].
 \tag{4}
\]
把 \(A\) 分解为非空连通分量 \(P\)，所得权 \(w(P)\) 的绝对值至多 \((q e^{2\Delta J_0})^{|P|}\)；互相兼容的分量既不接触也不相邻。对任意 \(S\subset V\) 限制所有分量在 \(S\) 中，用原图的权 \(w(P)\)。沿一枚 \(x\in S\) 有精确删点递推
\[
 Z(S)=Z(S\setminus x)+\!\sum_{x\in P\subset S,\ P\ {\rm 连通}}
                  w(P)Z(S\setminus N[P]).
\]
\(N[P]\) 是闭邻域。每个 \(k\) 点连通集有一条从 \(x\) 出发的深搜往返路径，故包含 \(x\) 的这类集合至多 \(\max(2,\Delta)^{2(k-1)}\)。若在较小集合上已有删点比介于 \(1/2\) 与 \(3/2\)，则上式除以 \(Z(S\setminus x)\) 后，所有误差的绝对值之和至多
\(\sum_{k\ge1}\max(2,\Delta)^{2(k-1)}
 (q e^{2\Delta J_0}2^{\Delta+1})^k\le Cq\)。
取 \(q\) 足够小，归纳给 \(Z(S)>0\) 及各删点比 \(1+O(q)\)。再沿所有站点相乘便得对数界。逆通道保持总质量，且在 Walsh 单项式上的特征值为 \(r^{-|D|}\)，证明 (3)。该步骤同时适用于热力学极限之前的所有有限自由盒。

## 硬端的全配置比较

记 \(r=E_{\rho_\lambda}|x|\)，\(\varrho_\lambda\) 为 \(|x|\) 的律。若 \(\lambda\ge\lambda_0(\Delta,J_0)\)，则
\[
 D\!\left(\nu_\lambda\Big\Vert
   \mathcal L\big((\sigma_i R_i)_{i\in V}\big)\right)\le C_{\Delta,J_0}\,n/\lambda,
 \qquad
 \sigma\sim\mu,\quad R_i\stackrel{\rm iid}{\sim}\varrho_\lambda
 \ \text{独立于 }\sigma .
 \tag{5}
\]
因而真实软符号的全配置 TV 至多 \(C\sqrt{n/\lambda}\)。这里允许任选上述约束集，包括在涨落剧烈的原临界点固定全部 \(G_{ij}\)。

所需的一维估计是 \(1-r=O(1/\lambda)\)，并且对每个固定 \(A<\infty\) 及独立的 \(R_1,R_2\)，
\[
     \sup_{|b|\le A}\log E\exp[b(R_1R_2-1)]\le C_A/\lambda .
 \tag{6}
\]
取 \(y=x^2\)，其密度正比于 \(y^{-1/2}\exp[-\lambda(y-1)^2-b_\lambda y]\)。在 \(y=1\) 展开光滑因子，对两端用高斯尾，可得对固定 \(b\) 的均值
\(1-(b+1/2)/(2\lambda)+O_b(\lambda^{-2})\)。用 \(b=-2,1\) 夹持唯一的 \(b_\lambda\)，故它一致有界。相同积分给 \(E(y-1)^4=O(\lambda^{-2})\)，并在乘任意固定 \(e^{A y}\) 后仍有同阶界。由 \(E R^2=1\) 得 \(1-r=E(R-1)^2/2=O(1/\lambda)\)；对 (6) 的指数展开到一次，用 \(R_1R_2\le(R_1^2+R_2^2)/2\) 支付余项即得。

令 \(\widehat P\) 取独立的上述模长，但符号改用 (3) 的 \(\mu^{[r]}\)。因每个非对角符号相关被放大 \(r^{-2}\)，\(\widehat P\) 恰满足**全部**原二点，因而在 (1) 可行。记 \(U\) 为公平独立符号律。其熵代价满足
\[
 D(\widehat P\Vert\rho_\lambda^{\otimes n})
 =D(\mu^{[r]}\Vert U)\le D(\mu\Vert U)+C n/\lambda .
\]
确实 (3) 控制相对 \(\mu\) 的熵，剩余的原边能量均值只改变
\((r^{-2}-1)\sum_{ij\in E}J_{ij}G_{ij}=O(n/\lambda)\)。令 \(P_0\) 为 (5) 的参照。由于原边已列入约束，应用 (1) 的最优性并在硬能量中加入与减去实际的软边读数，得
\[
 D(\nu_\lambda\Vert P_0)\le C n/\lambda+E_{\nu_\lambda}F,\qquad
 F=\sum_{ij\in E}J_{ij}\operatorname{sgn}(x_ix_j)(|x_i x_j|-1).
\]
按 \(P_0\) 条件于符号。将边分成至多 \(2\Delta\) 个匹配，对匹配用 Hölder，同一匹配内用模长独立性及 (6)。这给 \(\log E_{P_0}e^{2F}\le C n/\lambda\)，统一于符号配置。相对熵的变分不等式使 \(E_{\nu_\lambda}F\le[D(\nu_\lambda\Vert P_0)+\log E_{P_0}e^{2F}]/2\)，移项即得 (5)。

对单位方差的正磁源写 \(Y=\sum_i a_i\sigma_i,\ L_a=\sum_i|a_i|\)。硬符号四阶亦有定量转移
\[
 \left|E_{\nu_\lambda}\Big(\sum_i a_i\operatorname{sgn}x_i\Big)^4-E_\mu Y^4\right|
       \le C\big[\sqrt{n/\lambda}+(n/\lambda)L_a^2\big] .
 \tag{7}
\]
原纯铁磁 Wick 给 \(E_\mu e^{vY}\le e^{v^2/2}\)。所以在 \(0\le c'\le c/L_a^2\) 上，中心化 \(Y^4\) 的正负两向对数矩母函数均至多 \(C(c')^2\)：用 \(|Y|\le L_a\) 控制指数余项后，只需一致有界的 \(E_\mu (1+Y^8)e^{cY^2}\)。对 (5) 的符号边际取熵变分，选择 \(c'=\min\{c/L_a^2,\sqrt{n/\lambda}\}\) 即得。同样的方法给符号方差差至多 \(C[\sqrt{n/\lambda}+n/\lambda]\)。固定有限图后趋于硬端时，连续四阶矩也趋于硬四阶。事实上由 (1) 的竞争律和熵变分，\(E_{\nu_\lambda}\sum_i(x_i^2-1)^2\le C_n/\lambda\)，此处 \(\rho_\lambda\) 的半强度指数矩由一维积分一致有界。于是每个连续变量与其符号在 \(L^4\) 中趋同。

## 投影后的四次恢复力

取全部二点约束，以 \(\mathcal P_\lambda\) 表示 \(L^2(\nu_\lambda)\) 中投影到常数和所有 \(x_ix_j\)，设 \(\mathcal R_\lambda=1-\mathcal P_\lambda,\ V_4=\sum_i x_i^4\)。在有限图对每个多项式 \(A\) 有
\[
       \frac d{d\lambda}E_{\nu_\lambda}A
           =-\langle\mathcal R_\lambda A,\mathcal R_\lambda V_4\rangle .
 \tag{8}
\]
因为对二次系数微分使每个约束的导数为零，所以负对数密度的总导数恰是 \(V_4\) 扣掉它的二次投影和常数。有限 \(\lambda>0\) 的参数光滑由 (1) 对偶 Hessian 的正定性得到；在零端从右微分，两次所需的高斯矩有限，正定初始精度的邻域给一致的导数控制。对较小的 \(\mathcal A\)，同式使用其列入的二次量。

在全部约束下 \(a^{\mathsf T}Ga=1\) 沿全流固定，因此
\[
 \begin{split}
  3-E_\mu Y^4
    &=\int_0^\infty
        \langle\mathcal R_\lambda(a\cdot x)^4,\mathcal R_\lambda V_4\rangle
            \,d\lambda,\\
  2n&=\int_0^\infty\|\mathcal R_\lambda V_4\|_2^2\,d\lambda .
 \end{split}\tag{9}
\]
第一式为硬端极限的有符号广义积分。第二式来自 \(E_{\nu_0}V_4=3n,\ E_{\mu}V_4=n\)，是全程的非负积分。起点的首项已是正的。写 \(F=Ga\)，从高斯 Wick 多项式得到
\[
 \begin{split}
  K_\lambda&=G^{-1}-12\lambda I+96\lambda^2 G^{\circ3}+O_V(\lambda^3),\\
  3-E_{\nu_\lambda}(a\cdot x)^4
      &=24\lambda\sum_i F_i^4
        -864\lambda^2\sum_{ij}F_i^2G_{ij}^2F_j^2+O_{V,a}(\lambda^3).
 \end{split}\tag{10}
\]
有限图的泰勒系数从右计。一次二次补偿把扰动换成 \(\sum_i:x_i^4:_G\)。两点的二阶图为 \(96 F^{\mathsf T}G^{\circ3}F\)，要对**每个方向**消去它，所需的二次精度正是 \(96G^{\circ3}\)。四条外腿的二阶图则有两条内部跨点线；其系数为 \(4!\binom42^2\,2!/2=864\)，在 Binder 中取负号。这一计算沿用同类局域质量冻结的 Wick 系数。此处 \(G\) 是指定的真实 Ising 协方差，硬端由 (5) 保证为同一个模型。[模长冻结的 Wick 计算](overlap-renormalization.md)

两种约束提供不同的实际扩散。只固定对角与原边时，(2) 全程是最近邻局部扩散，沿途的远距磁化率需另测；固定全部二点时，这些磁化率均被精确维持，二次漂移可以是长程且有不同符号。两者的强冻结控制均在有限自由图成立。回原题时，对每个源尺度先选足够大的自由盒逼近无限体积，再使用该盒的 \(n\) 和 \(L_a\) 于 (5)–(7)。式 (9) 的可测四次积分在无穷多尺度上的正下界仍开放。调质量的局域软模型另有在 \(\lambda=g/R\) 的真实正四次窗口及相应的 Langevin 迟时检验。[局域软窗口、裸冻结流及其硬端缺口](freeze-langevin-response.md)

## 近邻调节的体积一致精度与局部热浴

在边长为偶数的三维周期立方上，取均匀原耦合 \(\beta\) 及每个对角、每条原边的约束，无外场。此处周期盒用于固定平移、坐标方向等对称性；精确临界无限 Gibbs 态的唯一性使下面的局部极限仍属题面模型。严格凸性给平移及立方对称的调节。可写连续律正比于
\[
 \exp[-\lambda\sum_i(x_i^2-1)^2-b(\lambda)\sum_i x_i^2+
                       j(\lambda)\sum_{ik\in E}x_i x_k].
\]
对所有充分大的 \(\lambda\)，在整个有限体积序列上有
\[
              |j(\lambda)-\beta|\le C_\beta/\sqrt\lambda,
                   \qquad |b(\lambda)|\le C_\beta .
 \tag{11}
\]
这些参数产生实际单站方程中的近邻系数与局部恢复力。

为证，令 \(F_\lambda(j)\) 为 \(jE\sum_e x_ix_k-D(P\Vert\rho_\lambda^{\otimes n})\) 在 \(E\sum_i x_i^2=n\) 下的上确界，\(F_\infty(j)=\log E_U e^{j\sum_e\sigma_i\sigma_k}\)。对称化可使软优化的每个站点方差均为一。在任一固定紧 \(j\) 区间有
\[
                    |F_\lambda(j)-F_\infty(j)|\le C n/\lambda .
\]
下界使用硬 \(j\) 模型和独立模长，边均值乘 \(r^2=1-O(1/\lambda)\)。上界先撤去二次约束，再按 (6) 的边匹配比较积分。设 \(m=F_\infty'(\beta)\)。硬对偶 \(F_\infty(j)-jm\) 在 \([\beta-1,\beta+1]\) 上二阶导数至少为 \(c_\beta n\)。确实，给出所有奇子格自旋后，偶点条件独立且各有统一正的条件方差。边总能量的条件方差于是至少 \(c\sum_{i\text{ 偶}}(\sum_{k\sim i}\sigma_k)^2\)。每个至多六点的邻域全取正的无条件概率由有限能量给统一下界，条件方差再取均值即得。在区间两端，硬对偶严格高于在 \(\beta\) 处的值 \(cn\)。软对偶的相应差异只付 \(O(n/\lambda)\)，凸性将其最小点 \(j(\lambda)\) 留在该区间内，再用强凸下盖即得第一式。单站对 \(x_i\) 积分分部，利用 \(Ex_i^2=1\)，得 \(2b(\lambda)=1+j(\lambda)\sum_{k\sim i}G_{ik}-4\lambda\,E(x_i^2-1)^2\)。由 (1) 的竞争律所得 \(\sum_iE(x_i^2-1)^2\le C n/\lambda\) 在平移对称下逐站成立，从而得 (11) 的第二式。

(5) 还可局部化为实际热条件律的比较。记 \(P\) 为该周期盒平衡软场的**符号**边际。在边长 \(L\) 的小窗 \(W\) 内取 \(B\) 且其全部外邻点也位于 \(W\)。让 \(\mathcal G_B^\eta\) 为具有真实原邻边及给定外壁 \(\eta\) 的 Ising 条件律。整个周期盒边长至少 \(4L\) 时，
\[
 E_P D\!\left(P(\sigma_B\in\cdot\mid\sigma_{W\setminus B})\Vert
                      \mathcal G_B^{\sigma_{\partial B}}\right)
                             \le C_\beta L^3/\lambda .
 \tag{12}
\]
取至少 \(cn/L^3\) 个两两有间隔的 \(W\) 平移副本。给定这些 \(B\) 的共同外部，在原 \(\mu\) 中各核相互独立。对 (5) 的符号边际用相对熵链式法则，先保留全部核心的条件熵，再向下估为各自条件熵之和。每项撤去共同外部中除本 \(W\setminus B\) 以外的已知值只会降低平均条件熵，因为原参考核只用外邻点。平移后各项相同，即得 (12)。该论证也适用于在相同周期盒固定全部二点的软插值，其正则化参数仍具有平移对称性。

因此对任何趋于无穷的盒宽与任意速度 \(\lambda\to\infty\)，符号边际的每一局部弱极限满足原 DLR 方程。先在固定的 \(B,W\) 用 (12) 及 Pinsker，再让 \(W\) 增大即得这一断言。在 \(\beta_c\) 处，局部极限唯一。对随尺度长大的探针，另有可测误差。设源支撑在 \(B\) 的中心，距外壁至少 \(l\)。对以原硬方差归一的 \(Y=\sum a_i\sigma_i\)，以及 \(|f|\le1,\ {\rm Lip}(f)\le1\)，
\[
 \big|E_P f(Y)-E_{\mu_{\beta_c,\infty}}f(Y)\big|
              \le C \sqrt{L^3/\lambda}
                          +2\Big(\sum_i |a_i|\Big)m^+(l-1).
 \tag{13}
\]
可取 \(W\) 为包含 \(B\) 及一层邻点的方窗。在同一软壁下先将内核按**真实**热浴条件律重抽，前项由 (12) 给出。不同壁下的原内核及无限硬模型的内核都可夹在同一对全正、全负壁的单调耦合中，原站点的平均上下差至多 \(2m^+(l-1)\)，给出后项。这条判据可在任意更大的周围体盒使用。它没有认定在小耦合 \(\lambda=g/R\) 的正 Binder 软窗口内已经达到这样的硬端精度。
