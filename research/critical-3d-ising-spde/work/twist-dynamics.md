# 热浴打开周期缝时的磁化响应

2026-11-30，作者推导。以两个独立的临界自由盒为初态，比较把相对端面接回本副本和接到另一副本时，共同磁化平方的响应。对盒位置与端面配对作平均，足够晚的线性响应受题面的无限自由态 Binder 缺口 \(D_R\) 控制，盒的宽高比可固定。另一个只读成功翻转时刻的检验在固定时间内已经能识别整个环面的反周期方向，甚至在高温也能识别。前一实验还缺临界态的正响应下界。[原模型与归一化](../input/problem.md)

## 开缝后的线性响应

在一个三维矩形自由盒 \(B=[u,v]\times A\) 中，\(A\) 是边长 \(\ell\) 的格点正方形。取两个独立的副本，初态为两份原零场平衡态。每个自旋有独立的速率一热浴时钟。选定 \(k\in(\mathbb Z/\ell)^2\)，将 \(x=(u,z)\) 配给 \(y=(v,z+k\bmod\ell)\)，记整个匹配为 \(E_k\)。将全部新增耦合的强度记为 \(\lambda\beta_c\)。两种实验都在各副本内接通第二、三方向的周期缝。在第一方向，实验 \(d\) 把 \(x^1\) 接给 \(y^1\)、\(x^2\) 接给 \(y^2\)，实验 \(s\) 把 \(x^1\) 接给 \(y^2\)、\(x^2\) 接给 \(y^1\)。\(\lambda=1\) 时是同层或交换副本的周期识别，允许预定的横向平移。每种图上的更新都只读取与该点相连的自旋。

令 \(Z=\sum b_i\sigma_i\)，\(X=(Z^1+Z^2)/\sqrt2\)。从上述同一初态出发，写
\[
 S_T=\left.\frac1{\beta_c}\partial_\lambda
 \big[\mathbb E_{s,\lambda} X_T^2-\mathbb E_{d,\lambda}X_T^2\big]\right|_{\lambda=0}.
\]
用 \(\kappa_B\) 表示**一份**原盒的平稳热浴联合累积量。则对每个 \(T\ge0\) 精确有
\[
 S_T=\sum_{xy\in E_k}
 \big[-\kappa_B(Z,Z,\sigma_x,\sigma_y)
       +\kappa_B(Z_T,Z_T,\sigma_x(0),\sigma_y(0))\big].                \tag{1}
\]
有限态下，若 \(\pi_\lambda\) 和 \(P_t^\lambda\) 是某一实验的平衡律及半群，且 \(H=\partial_\lambda\log\pi_\lambda|_0\)，对 \(\pi_\lambda P_T^\lambda=\pi_\lambda\) 求导得
\(\partial_\lambda(\pi_0P_T^\lambda F)|_0=\pi_0[HF]-\pi_0[H P_T^0F]\)。在两种实验相减时，相同的横向缝贡献消去。每条纵缝的得分差除以 \(\beta_c\) 是 \(-2V_xV_y\) 的中心化，其中 \(V_i=(\sigma_i^1-\sigma_i^2)/\sqrt2\)。用两副本独立性展开得
\[
 2\operatorname{Cov}\big(X_T^2,V_x(0)V_y(0)\big)
 =\operatorname{Cov}\big(Z_T^2,\sigma_x(0)\sigma_y(0)\big)
       -2\mathbb E[Z_T\sigma_x(0)]\mathbb E[Z_T\sigma_y(0)] .
\]
零时刻和 \(T\) 时刻各用一次即得 (1)。也可只取原零缝路径来测导数。用 \(N_i\) 记录成功翻转，\(c_i^\lambda\) 为在真实邻居条件下的翻转率，各实验在初态固定时的路径得分为 \(\sum_i\int_0^T(\partial_\lambda\log c_i^\lambda)|_0\,(dN_i-c_i^0\,dt)\)。将两个得分的差与末时 \(X_T^2\) 配对，给出同一个 \(\beta_c S_T\)。

## 固定宽高比上的比较

取一块 \(\varphi\ge b_0>0\) 的开立方体。其内部选定两个沿第一坐标分隔的区间及同一横向正方形，放大 \(R\) 后得到 \(I_-,I_+,A\)，各边长和两区间间距均为 \(\asymp R\)。在两区间之间取非负固定光滑探针 \(\psi\le\varphi\)，支撑与全部候选端面相距至少 \(\delta R\)，且在每个盒内。取 \(u,v,k\) 独立均匀分布于 \(I_-,I_+,(\mathbb Z/\ell)^2\)。用原题的 \(V_R=\mathbb E_\mu M_R(\varphi)^2\) 及 \(b_i=\psi(i/R)/\sqrt{V_R}\)，记
\[
 A_R(T)=b_0^2\,\frac{|I_-||I_+||A|}{V_R}\,\mathbb E_{u,v,k}S_T .
\]
有常数 \(C,c>0\)，使充分大的 \(R\) 满足
\[
 \begin{split}
 &0\le A_R(\infty)\le D_R,\\
 &|A_R(T)-A_R(\infty)|
       \le C R^3\exp[-T/(C R^3 e^{C R^2})],\\
 &\sup_{0\le T\le c R^2/\log R}|A_R(T)|\le C R^{-4}.                 \tag{2}
 \end{split}
\]
先证首行。每个有限盒遍历，(1) 的时滞项趋零。对 \(k\) 平均时固定 \(z\) 的另一端在整个 \(A\) 上均匀。再对 \(u,v\) 平均，\(A_R(\infty)\) 恰为
\[
 \frac{b_0^2}{V_R}
 \sum_{x\in I_-\times A,\ y\in I_+\times A}
       [-\kappa_{B_{x_1,y_1}}(Z,Z,\sigma_x,\sigma_y)].
 \tag{3}
\]
零场铁磁四阶 Ursell 函数的负值逐点非负，加入耦合时增加。把每个自由盒嵌进真正的无限自由态，再由 \(b_0/\sqrt{V_R}\le\varphi(x/R)/\sqrt{V_R}\) 及 \(\psi\le\varphi\)，(3) 受完整的四次求和 \(D_R\) 控制。这里先比较每一个自由盒，没有把闭合后的周期态换成无限体积态。[Camia–Jiang–Newman 的单调定理](https://arxiv.org/abs/2207.12247)与[修正证明](https://arxiv.org/abs/2611.09151)

设 \(\gamma_B\) 为单盒热浴谱隙。由正权探针的 Wick 上界，\(\mathbb E_B Z^4\le3\)，\(\mathbb E_B Z^2\le1\)。因此上面的时滞累积量绝对值至多 \(C e^{-\gamma_B T}\)。所有盒边长为 \(O(R)\)，按坐标顺序的标准翻转路径跨任一前缀至多有 \(O(R^2)\) 条原键，给 \(\gamma_B^{-1}\le C R^3e^{C R^2}\)。在 (1) 求和、平均并用 \(V_R\ge cR^3\)，总代价至多 \(C R^3\)，给第二行。[热浴典范路径及拥塞估计](physical-refresh.md)

为证末行，固定一条端面键。令 \(F=X^2\)，\(G\) 为中心化的 \(V_xV_y\)。二者支撑相距 \(d\ge\delta R\)，\(\|F\|_2,\|G\|_2,\|G\|_\infty\) 一致有界，\(G\) 至多依赖四个自旋。在零缝平稳链上将 \(G\) 的 \(d-1\) 邻域外冻住。受限半群可逆且固定 \(F\)。完整链与受限链共用区内时钟，短时 \(t\) 的两种 \(G\) 读数有别需要至少 \(d\) 个依时排序的最近邻更新。这给 \(|\langle F,(P_t-I)G\rangle|\le C(6et/d)^d\)。对 \(K=P_{T/\lceil T\rceil}\) 使用次数 \(\le d/100\) 的 Chebyshev 多项式部分，再以简单对称游走的尾概率控制余项，正自伴性给
\[
 |\langle F,(P_T-I)G\rangle|
       \le C[e^{-c'd}+e^{-c'd^2/(1+T)}].
\]
这里短时界只需要 \(G\) 的固定支撑点数。多项式的系数界和尾估计与原连续热浴推导相同。按第二行同样的 \(C R^3\) 计数，缩小 \(c\) 即可。[连续时间热浴的时间局域性](low-frequency-response.md)

因此在 \(T_R=C' R^3 e^{C R^2}\log R\) 取充分大的常数后，\(\limsup_R A_R(T_R)>0\) 就足以推出题目的正 Binder 上极限。未得这一正下界。这里测的是从自由盒开启周期识别的导数。端面在零耦合处有真实的自由边界，固定宽高比时 (3) 至无限体积的下界方向仍缺输入。对原单副本反周期自由能的已有静态估计见[环面奇绕数](../../critical-3d-ising-non-gaussian-tangent/work/critical-torus-odd-arm.md)。

## 隐去自旋后的环面扭转识别

另取边长 \(L\ge5\) 的立方环面，每条键的强度为 \(\beta\epsilon_{ij}\)，其中 \(\beta>0\) 固定，\(\epsilon_{ij}=\pm1\)。假设每个单位方形周围四个符号的乘积等于 \(+1\)。三条基本周期回路上的乘积组成 \(\mathfrak h(\epsilon)\in\{\pm1\}^3\)。只记录实际热浴在每个站点的成功翻转时刻 \(N_i\)。存在 \(c_\beta,C_\beta,T_\beta>0\) 和仅依赖这些记录的估计量，使得
\[
 \sup_{\epsilon,\sigma(0)}
 \mathbb P_{\epsilon,\sigma(0)}
  \big(\widehat{\mathfrak h}\ne\mathfrak h(\epsilon)\big)
    \le C_\beta e^{-c_\beta T L^2},\qquad T\ge T_\beta .              \tag{4}
\]
这里的时间阈值与体积、混合时间无关。对任意随机初态可先条件于初态应用 (4)。从 Glauber 轨迹学习相互作用的相关问题已有研究，这里使用平坦键场的三种方向奇偶和面积估计。[Bresler–Gamarnik–Shah](https://arxiv.org/abs/1410.7659)

**局部似然。** 给定初始自旋 \(\zeta\)，由翻转记录可知 \(r_i(t)=(-1)^{N_i(t)}\)。它从全正启动，实际键符号变为 \(\tau_{ij}=\zeta_i\epsilon_{ij}\zeta_j\)，所有回路乘积保持。对站点 \(i\) 的六邻居符号向量 \(w\) 逐个计算
\[
 c_i^w(r)=\tfrac12[1-r_i\tanh(\beta\sum_{j\sim i}w_jr_j)],\qquad
 \ell_i(w)=\int_0^T\log c_i^w(r_{t-})\,dN_i(t)-\int_0^T c_i^w(r_t)\,dt .
\]
取最大项，每条边使用预定一端的估计，得到 \(\hat\tau_e\)。存在 \(a_\beta>0,C_\beta'<\infty\)，对每组确定的边 \(E\) 有
\[
 \mathbb P\big(\hat\tau_e\ne\tau_e\text{ 对每个 }e\in E\big)
   \le \exp[-(a_\beta\lfloor T\rfloor-C_\beta')|E|]                   \tag{5}
\]
当括号为负时该界仍成立。为证此式，先取互距至少三的中心 \(I\)，为每处指定一个错误向量 \(w^i\)。将原链在 \(I\) 处的率 \(c_i\) 换成 \(\tilde c_i=c_i^{w^i}\)，余处率不动，作为有限态辅助链。新旧路径的对数密度比是 \(\sum_{i\in I}(\ell_i(w^i)-\ell_i(\tau_i))\)。所有指定向量都赢过真值的概率受两链 Hellinger 亲和 \(\mathbb E\sqrt{d\widetilde P/dP}\) 上盖。逐跳写密度，将速率改成 \(q_i=\sqrt{c_i\tilde c_i}\)，得亲和的精确表达
\[
 \mathbb E_q\exp\left[-\tfrac12\int_0^T\!
                \sum_i(\sqrt{c_i}-\sqrt{\tilde c_i})^2\,dt\right].
\]
各 \(q_i\) 都至少为 \(\delta_\beta=(1-\tanh(6\beta))/2>0\)。可用速率 \(2\delta_\beta\) 的独立公平自旋刷新，加上速率一候选时钟按 \(q_i-\delta_\beta\) 接受翻转，生成这条链。在每个完整单位时间内，要求中心 \(i\) 的六个邻居各自在前半段恰有一次公平刷新且取 \(r_j=\tau_{ij}\)，该段余下时间及后半段再无公平刷新，整个单位区间均无候选时钟。这些事件跨中心及区间独立，每个事件的概率是与体积无关的 \(p_\beta>0\)。一旦发生，后半段的两局域场分别为 \(6\beta\) 与至多 \(4\beta\)，该中心的杀死率在两种 \(r_i\) 下都至少为 \(v_\beta>0\)。故亲和至多
\([1-p_\beta(1-e^{-v_\beta/2})]^{\lfloor T\rfloor |I|}\)。对每中心至多 63 种错误向量求和。任意 \(E\) 可由其指定端点中选出至少 \(c|E|\) 个互距三的中心，因格点度数和半径二球大小有界。全部 \(E\) 判错要求这些中心均判错，给出 (5)。

**闭曲面计数。** 在全部平坦符号场中，取与 \(\hat\tau\) 键上不等数最少的一个 \(\tau'\)，输出其三个回路乘积。\(\tau'\) 与真值不同的键在对偶格上形成模二闭曲面，按对偶方形共边连通分成闭分量。若输出有误，至少有一个分量 \(H\) 的周期配对非零。沿对应方向的 \(L^2\) 条平行、不交周期直线每条都与 \(H\) 有奇数次相交，故 \(|H|\ge L^2\)。将 \(\tau'\) 只沿 \(H\) 反转仍给平坦符号场，由最小性知 \(H\) 上至少半数边被局部估计判错。大小 \(m\) 的连通对偶方形集至多 \(3L^3 C_0^m\) 个，可取其生成树作深度优先遍历计数。对曲面内的错误位置求和再用 (5)，总误判率至多
\[
 3L^3\sum_{m\ge L^2}(2C_0)^m
       \exp[-(a_\beta\lfloor T\rfloor-C_\beta')m/2].
\]
这证明 (4)。两种扭转仅有一张平缝不同时，对等先验的最小误判率也至少为 \(\tfrac12 e^{-2TL^2}\)，若同一初态可共用，两组端点的时钟全部沉默就可耦合全路径。各自在自己的平衡态启动时，两初态密度比由 \(e^{4\beta L^2}\) 控制，界改为 \(\tfrac12 e^{-(4\beta+2T)L^2}\)。

**短时对照。** 从独立公平自旋启动，若 \(T\le t_0\) 且 \(t_0>0\) 为充分小的固定数，则任意两扭转的翻转记录总变差至多 \(C e^{-cL}\)，即使也公布全部尝试更新时间。给定这些时钟，记 \(H\) 为至少一个端点尝试过更新的所有键。两扭转的比在 \(H\) 的每个回路上乘积均为正时，可逐顶点选符号将一组键变为另一组，且这仍保留公平初态和翻转决策的条件律。异常需要 \(H\) 中的一条非零绕行简单回路，长度 \(m\ge L\)。固定这样的回路至少一半顶点须有时钟。令 \(p=1-e^{-T}\)，该事件概率至多 \(2^m p^{m/2}\)。自回避回路计数至多 \(6 L^3 5^{m-1}\)，取 \(10\sqrt p<1\) 并求和即得所述界。此短时论证用到初态的独立符号对称性。

(4) 在任一固定高温 \(\beta>0\) 同样成立。取 \(6\tanh\beta<1\)，则高温路径求和给 \(\sum_x G(x)<\infty\)。标准四点树图界对固定非负体探针给 \(-\kappa_4(M_R)\le C R^3\)，而 \(V_R\ge cR^3\)，故无限自由态 \(D_R=O(R^{-3})\)。因此成功翻转对边界扭转的辨别力可以来自局部耦合的统计辨认。要用热浴得到原题，需要控制 (1) 中共同磁化读数的变化，目前 (2) 只给单向传递。[Aizenman–Duminil-Copin 的四点树图界](https://www.ihes.fr/~duminil/publi/20194dising.pdf)
