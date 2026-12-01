# 从单标量模长恢复临界磁化场的偶观测

2026-11-30，作者推导。取[单标量最近邻扩散 (3)–(5)](scalar-radial-energy.md)，记硬符号为 \(\sigma_i\)，模长的径向坐标为 \(u_i\)。选择一个足够接近一、与 \(R\) 无关的可靠度 \(r<1\)。在原三维临界自由态、题定的 \(Y_R=M_R(\varphi)/\sqrt{V_R}\) 上，存在正的尺度无关常数，使所有充分大的 \(R\) 满足
\[
 \frac{c}{\chi_R}
 \ \le\ \mathbb E\,{\rm Var}(Y_R^2\mid(u_i)_i)
 \ \le\ \mathbb E\,{\rm Var}(Y_R^2\mid(y_e)_e)
 \ \le\ \frac{C}{\chi_R}.
 \tag{1}
\]
此处 \(y_e=\sigma_i\sigma_j n_e\) 是由真实模长用逐站独立随机币生成的边报告，\(n_e\) 独立、与全部 \(\sigma\) 独立，\(\mathbb E n_e=r\)。中间不等式是对两个观测实验的 Bayes 风险比较。三维格的一个对偶填面算法给出上界及同一全局翻号下的整场估计。低噪格点同步已有任意远点对的弱恢复定理；以下直接控制解码后整张误码场的空间相关及全部固定阶矩。[Abbe–Massoulié–Montanari–Sly–Srivastava](https://ems.press/journals/msl/articles/15749)

## 用对偶格填补观察到的闭链

全部链均在 \(\mathbb F_2\) 上计算。将负误码边的对偶方片组成二链 \(E\)，每个方片以 \(p=(1-r)/2\) 独立占据。对每张原格方片，将它四边的 \(y\) 相乘。每个硬符号出现两次，所得负方片对应的对偶边恰组成 \(\Gamma=\partial E\)。因此从 \(y\) 可以直接读出 \(\Gamma\)。对偶顶点有偶数条 \(\Gamma\) 边入射，\(\Gamma\) 的每个有限连通分量 \(S\) 都是闭一链。

令 \(B(S)\) 为包含 \(S\) 的最小坐标长方盒，含其全部格胞。选取如下确定、平移等变的填面 \(F(S)\subset B(S)\)。先将 \(S\) 沿第一坐标投到盒的最小第一坐标面，投影记为 \(\pi_1S\)。把每条横向边至其投影间的一格宽矩形条带用方片填入，平行于第一轴的边不给方片，全部模二相加。对每条边，条带的边界加上两端点至其投影的线段，等于原边加投影边，这一等式对纵边亦成立。因每点入射次数为偶数，按 \(S\) 求和后端点线段全部消去，所得方片边界为 \(S+\pi_1S\)。在投影面沿第二坐标再做一次条带填充。余下投影是在一条直线上的有限闭一链，故为零。两步合并得 \(\partial F(S)=S\)，退化盒也适用。操作数为 \(O(|S|(1+\operatorname{diam}S))\) 个单位方片的模二增删。

令 \(\widehat E=\sum_S F(S)\)。对边 \(e\) 输出修正符号 \(\widetilde y_e=y_e(-1)^{\mathbf1_{\{e^*\in\widehat E\}}}\)。下文证明有关求和几乎处处局部有限。此时 \(\partial\widehat E=\Gamma\)，修正符号在每张原格方片上乘积为一。固定原点 \(o\)，沿任一路径从 \(o\) 乘到 \(x\)，所得 \(\widehat\sigma_x\) 只依赖 \(y\) 和端点。原格的有限闭路径均由方片边界生成。改变各点的规范 \(y_{ij}\mapsto g_i y_{ij}g_j\) 时，输出变为 \(g_og_x\widehat\sigma_x\)。

为分析实际误码，把占据方片按共享至少一个顶点分成分量 \(C\)。其邻接图度数至多 \(\Delta=48\)。包含指定方片、大小 \(k\) 的连通方片集至多 \(\Delta^{2(k-1)}\) 个，可沿其一棵生成树作深度优先遍历。故在 \(\Delta^2p<1\) 时所有 \(C\) 都有限，大小有指数尾。不同 \(C\) 连一顶点都不共享，所以每个观察分量 \(S\) 都来自唯一 \(C\) 的 \(\partial C\)。对每个 \(C\)，
\[
 H_C=C+\sum_{S\ {\rm 为}\ \partial C\ {\rm 的连通分量}}F(S)
       =\partial V_C .
 \tag{2}
\]
左侧是 \(B(C)\) 内的闭二链，盒的可缩性使填充三链 \(V_C\subset B(C)\) 存在。任何非空有限三链在最外坐标层有边界方片，故有限填充唯一。以 \(x^*\) 表示中心在原格点 \(x\) 的对偶立方胞，置
\[
 \zeta_x=(-1)^{\sum_C\mathbf1_{\{x^*\in V_C\}}},\qquad
 \widehat\sigma_x=(\sigma_o\zeta_o)\,\sigma_x\zeta_x .
 \tag{3}
\]
第二式由 \(E+\widehat E=\partial\sum_C V_C\) 逐边积分得到。\(\zeta\) 是纯粹由独立噪声产生的平稳场，与真实自旋独立。举例说，一枚孤立错边的对偶方片由其正方形边界唯一恢复。若一个孤立分量是某个对偶立方体的六个面，其边界为空，该立方体的 \(\zeta_x=-1\)。这给一种确实存在的局部剩余误码。

若大小 \(k\) 的 \(C\) 的坐标盒碰到指定单位胞，至少一枚方片距该胞在 \(O(k)\) 内，因此可作根的方片数至多 \(C_0(k+1)^3\)。从而
\[
 \mathbb P\{\exists C:\ B(C)\text{ 碰到指定单位胞},\ |C|\ge l\}
 \le C_0\sum_{k\ge l}(k+1)^3\Delta^{2(k-1)}p^k .
 \tag{4}
\]
这证明 (2)–(3) 的局部有限性。一个可直接选用的 \(p_0\) 是 \(10^{-5}\)。大小 \(k\) 的分量在各坐标的跨度至多 \(k\)，故在 (4) 可用 \(3(2k+5)^3\le1029k^3\) 计数碰到单位胞时可能的根方片。置 \(v=48^2p\)，\(l=1\) 的右端至多 \(1029p(1+4v+v^2)/(1-v)^4<1/4\) 对 \(p\le10^{-5}\) 成立。因此 \(\mathbb P(\zeta_x=-1)<1/4\)，\(m=\mathbb E\zeta_x>1/2\)。以 \(x\) 周围半径 \(L\) 的盒中的误码方片截断，盒外设成空，按同样规则计算 \(\zeta_x^{[L]}\)。若某个截断分量的盒碰到 \(x^*\)，其全图母分量的盒亦碰到 \(x^*\)。除非某个这样的母分量跨出截断盒，截断值与真值相同。跨出时母分量大小至少为 \(cL\)，故
\[
            \mathbb P(\zeta_x^{[L]}\ne\zeta_x)\le C_p e^{-c_p L}.
 \tag{5}
\]
这给出独立局部数据的指数精度逼近。\(m\) 是已知 \(p\) 的常数，用截断盒的有限 Bernoulli 和计算它，误差亦由 (5) 给出。解码规则和校准都不使用自旋先验。

## 归一化磁化的均方误差

记 \(X_i=\zeta_i-m\)。对于任意确定、自旋可取的符号 \(s_i\)、实权 \(b_i\) 及整数 \(k\ge1\)，
\[
        \mathbb E_n\left|\sum_i b_i s_i X_i\right|^{2k}
                      \le C_{k,p}\|b\|_2^{2k}.
 \tag{6}
\]
给出高阶控制以处理磁化平方。对 \(l\ge2\) 个给定站点，其最小生成树的最长边至少为它们直径的 \(1/(l-1)\)；删掉这条边得到两组，其间最近距离至少为该边长。在两组分别将 (5) 截到此距离的四分之一，适当下取整，使两组近似量独立。跨独立两组的联合累积量为零。用联合累积量对分拆的有限矩公式和各变量绝对有界，逐项替换的误差至多 \(C_{l,p}e^{-c_{l,p}\operatorname{diam}}\)。直径有界或下标重复时直接用同一常数上界。于是对 \(l\) 阶累积量核求绝对值，再与 \(\prod |b_{i_j}|\) 相乘求和，所得最多为 \(C_{l,p}\|b\|_l^l\)。确实，固定所有相对位移 \(h_j\)，Hölder 给 \(\sum_i\prod_j|b_{i+h_j}|\le\|b\|_l^l\)，位移的指数权可和。回到 \(2k\) 阶矩的分拆式，中心化消掉单点块，每个其余块有 \(\|b\|_l\le\|b\|_2\)，即得 (6)。它对给定整份真实 \(\sigma\) 后的误差仍成立。

令 \(a_i(f)=f(i/R)/\sqrt{V_R(\varphi)}\)，\(Y_R(f)=\sum a_i(f)\sigma_i\)，仅用边报告构造
\[
 \widehat Y_R(f)=m^{-1}\sum_i a_i(f)\widehat\sigma_i,\qquad
 \widehat Y_R(f)=(\sigma_o\zeta_o)[Y_R(f)+\delta_R(f)],\quad
 \|\delta_R(f)\|_{L^{2k}(n\mid\sigma)}\le C_{k,p}\|a(f)\|_2 .
 \tag{7}
\]
同一个 \(\sigma_o\zeta_o\) 适用于全部测试。题给正探针在小立方体上有固定正平台，有 \(V_R(\varphi)\asymp_\varphi R^3\chi_R\)。例如半径 \(R\) 的立方体磁化方差从下支配 \(cR^3\chi_R\)，由计算位移不超过 \(R\) 的点对数得到。用有界个数的较小平台平移覆盖这个立方体，协方差非负及 \(L^2\) 三角不等式把下界传给 \(V_R(\varphi)\)。反向以有界个数的半径 \(R/3\) 的格盒覆盖支撑，每个小盒的方差至多 \(CR^3\chi_R\)。故 \(\|a(f)\|_2^2\le C_f/\chi_R\)，常数可由一个 Schwartz 半范数平方控制。临界 \(\chi_R\to\infty\)。原场 \(Y_R(f)\) 的各固定矩有统一上界，由对 \(|f|\) 的零场 Wick 界和正平台的平移覆盖得到。[临界二点下界](https://arxiv.org/abs/2404.05700) · [原场的 Schwartz 紧性及矩界](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

取 \(f=\varphi\)，写 \(Y=Y_R(\varphi),\delta=\delta_R(\varphi)\)。以 \(\widehat Y_R(\varphi)^2\) 估计 \(Y^2\)。全局符号消去，均方误差至多 \(8\mathbb E[Y^2\mathbb E_n(\delta^2\mid\sigma)]+2\mathbb E\delta^4\le C_p/\chi_R\)。由于正核仅依赖 \(u\)，把这个显式估计在给定 \(u\) 时对其额外随机币取平均即得仅用模长的确定性估计，Jensen 使误差至多相同。也可直接取模长下的后验均值。这证明 (1) 的两个上界。

更一般，若 \(P_0:\mathbb R^j\to\mathbb R\) 满足 \(P_0(-z)=P_0(z)\) 且为多项式，或 \(C^1\) 并有多项式增长的梯度，则对于任意固定 Schwartz 测试 \(f_1,\dots,f_j\)，
\[
 {\mathbb E}\left|P_0(\widehat Y_R(f_1),\dots,\widehat Y_R(f_j))-
                    P_0(Y_R(f_1),\dots,Y_R(f_j))\right|^2
                       \le C_{P_0,f,p}/\chi_R .
 \tag{8}
\]
用均值公式与 (7) 的条件高阶矩分别控制原磁化及其增量即可。这包括有符号探针之间的乘积。对任意有界连续偶柱函数，紧集上一致连续及原场紧性给误差趋零。对整份分布值场，\(\sqrt{\chi_R}\delta_R\) 的二阶测试矩由统一 Schwartz 半范数平方控制，故其特征泛函在原点等度连续，核空间紧性给 \(\delta_R\Rightarrow0\) 于 \(\mathcal S'\)。沿原场任一收敛子列，解码场和原场在全局翻号商空间汇合。极限场上的任一平方可积偶泛函可在其极限律下以有界连续偶柱函数作 \(L^2\) 逼近。式 (8) 的明确速率适用于其中所述的正则读数。[分布值场紧性接口](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

对于紧支撑测试，可用有限输入实现这个精度。在包含原点、全部读数和一棵连接它们的固定格点树的 \(O(R)\) 格盒周围加 \(L\) 层缓冲，在缓冲内计算对偶负边的连通分量，只对与计算边界有至少一格距离的完整分量填面。沿固定树读取修正边积。若树上一条边与无限算法不同，则有全图母分量的盒碰到该边，且这个母分量伸出缓冲内区。依 (4) 对树边求和，失败概率至多 \(C R^3 e^{-c_p L}\)。即便失败，读数绝对值仍至多 \(C\sum_i|a_i(f)|\)。取 \(L=K\log(2+R)\)，对任一固定阶估计可使失败产生的均方误差低于 \(1/\chi_R\)，并可用同半径预先计算的 \(m_L\) 替代 \(m\)。有限报告中的触边分量直接舍弃，故无须在边界给出真实符号。

## 原模长仍有不可消去的单点误差

给定全部模长 \(u\)，式 (3) 的原标量模型使硬符号取最近邻零场 Ising 律，各键的条件耦合为
\[
  J_{ij}(u)=\operatorname{arctanh}
       [\theta F_{i,ij}(u_i)F_{j,ij}(u_j)],\qquad
  |J_{ij}(u)|\le\operatorname{arctanh}\theta<\infty .
\]
这里的 \(F_{i,ij}\) 是取值于 \([-1,1]\) 的半边函数。与 (5) 的编码可靠度分别由不同参数给定。[连续平衡密度及半边函数](scalar-radial-energy.md)

在 \(u\) 之外再公开棋盘的一色硬符号，记所得资料为 \(\mathcal H\)，未公开一色为 \(S\)。给定 \(\mathcal H\)，所有 \(i\in S\) 的硬符号独立，条件方差 \(v_i\ge v_*=\operatorname{sech}^2(6\operatorname{arctanh}\theta)>0\)。这在无限格上亦逐有限组由单点条件律给出。记 \(h_i=\mathbb E[\sigma_i\mid\mathcal H]\)、\(\bar Y=\mathbb E[Y\mid\mathcal H]\)，其中 \(a_i=a_i(\varphi)\)。将 \(Y^2\) 投影到互相正交的 \(\sigma_i-h_i\)，得
\[
 {\rm Var}(Y^2\mid\mathcal H)\ge
           4\sum_{i\in S}a_i^2v_i(\bar Y-a_i h_i)^2 .
 \tag{9}
\]
确实，与 \(\sigma_i\) 的条件协方差恰为 \(2a_i v_i(\bar Y-a_i h_i)\)，由给定其余站点先展开平方即可。又有 \({\rm Var}(Y\mid\mathcal H)\le\sum_{i\in S}a_i^2\le C/\chi_R\)，所以 \(\|\bar Y\|_2\ge(1-C/\chi_R)^{1/2}\)，而 \(\max_i|a_i h_i|\le\max_i|a_i|=o(1)\)。取 (9) 期望，下界为 \(c_\theta\sum_{i\in S}a_i^2\asymp c_{\theta,\varphi}/\chi_R\)，最后一步由固定光滑正探针在两色子格上的平方 Riemann 和得到。撤去额外的棋盘信息即给 (1) 的下界。单独对 \(y\) 也可同法证明，条件键为 \(\beta_c+y_e\operatorname{arctanh}r\)，只需以 \(\operatorname{sech}^2[6(\beta_c+\operatorname{arctanh}r)]\) 支付单点方差。

## 真实扩散中的时滞

令 \(N_R(u)=\mathbb E[Y^2\mid u]\)，\(D_R=3-\mu Y^4\)。由 (1)，\({\rm Var}\,N_R=2-D_R-\Theta(1/\chi_R)\)。在同一固定标量模型的平稳 Langevin 时间中还有
\[
     \mathbb E_\rho\left|N_R(u(T))-N_R(u(0))\right|^2
                            \le C(1+T)/\chi_R .
 \tag{10}
\]
为证此式，取一枚额外的固定光滑奇磁读数 \(H_i(x_i)\)，其端口均值设为一，令 \(A_R=\sum_i a_i H_i(x_i)\)。在给定全部 \(\sigma\) 和 \(u_{j\ne i}\) 时，本站密度为 \(w_i\) 乘至多六个对不同半边端口各自一次的因子。原稿的不同端口矩公式逐项给 \(\mathbb E[H_i-\sigma_i\mid\sigma,(u_j)_{j\ne i}]=0\)。展开 \(A_R-Y\) 的二、四阶矩后，任何只出现一次的站点都使该项在给定 \(\sigma\) 时为零，其余项以固定端口的有界性支付。由此 \(\mathbb E[(A_R-Y)^2\mid\sigma]\le C\sum a_i^2\)，\(\mathbb E[(A_R-Y)^4\mid\sigma]\le C(\sum a_i^2)^2\)，且 \(\|A_R^2-Y^2\|_2^2\le C/\chi_R\)。结合 (1)，\(\|N_R-A_R^2\|_2^2\le C/\chi_R\)。实际扩散的 Dirichlet 能量满足 \(\mathcal E_\rho(A_R^2)=4\mathbb E_\rho[A_R^2\sum_i a_i^2|H'_i|^2]\le C/\chi_R\)，用可逆半群的 \(1-e^{-T\lambda}\le T\lambda\) 及平稳性即得 (10)。固定 \(R\) 可在充分大自由盒中先计算这些局域型，再耗尽外盒。[标量局域生成元与精确磁端口](scalar-spin-diffusion.md)

式 (1) 与 (10) 鉴定了模长在该固定模型中保存的偶磁化涨落及其持续时间。\(D_R\) 的正上极限仍是原问题中的未决估计。
