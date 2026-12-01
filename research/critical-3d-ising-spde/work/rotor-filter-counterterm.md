# 固定全部二点的硬翻转滤波与同源四次响应

在精确固定全部二点的硬翻转滤波中，同一张九点诱导立方子图容许两枚非负磁源的四次首导数分别严格为正和严格为负。这一结论覆盖三维临界括区，重复根在此路径上导数恰为零。在完整临界盒上另有两个无需假设 Binder 大小的定向结论。保留原最近邻作用直接滤波时，固定同一磁源的负四阶累积量以严格可计量的速度减小。在保持全部二点的概率集合中，原横向翻转活动还可向上提高正比例体积，同时令同一宏观正源的四次向任一侧移动。[原真实滤波与速率方程](rotor-signed-filter.md) · [三路诱导图的原矩计算](rotor-freeze-endpoint.md)

## 首个约束导数

对有限零场 Ising 图令 \(p=\mu_J,\ \psi=\sqrt p,\ F_i\psi(q)=\psi(q^i),\ \mathcal X=\sum_iF_i\)，记
\[
 r_i=\psi(q^i)/\psi(q)=e^{-q_i\sum_jJ_{ij}q_j},\qquad U=\sum_i r_i,
 \qquad p_s=\frac{(e^{s\mathcal X}\psi)^2}{\|e^{s\mathcal X}\psi\|_2^2}.
\]
设 \(Q_e=q_iq_j\)，指标 \(e\) 跑遍所有相异无序站对。\(P\) 是 \(L^2(p)\) 到 \(1,(Q_e)\) 张成的投影，\(R=I-P\)。滤波后用 \(e^{b(s)\cdot Q}\) 重加权并归一，选择 \(b(0)=0\) 使所有 \(E Q_e\) 精确不变，得到 \(\widehat p_s\)。当 \(s\) 靠近零时反项存在且解析，因为雅可比 \(C_{ef}=\operatorname{Cov}_p(Q_e,Q_f)\) 由全支撑及不同 Walsh 字符线性独立而正定。故有
\[
 b'(0)=-2C^{-1}\operatorname{Cov}_p(Q,U),\qquad
      \left.\frac d{ds}\widehat p_s f\right|_0=2\langle RU,Rf\rangle_p .
 \tag{1}
\]
把反项加到输入的原作用，再对其平方根滤波，相同的隐函数定理给相同的 (1)。逐点调节一族连续反项保持二点也给同一切向量。三者在二阶的区别见下文。

对硬自旋，含重复根的四次单项式必为二点或常数，在精确约束下每阶变化都为零。给定四个互异点 \(S\)，若非负源只支撑在 \(S\)，有全参数恒等式
\[
 (\widehat p_s-p)(a\cdot q)^4
      =24\Big(\prod_{j\in S}a_j\Big)(\widehat p_s-p)q_S ,
 \qquad q_S=\prod_{j\in S}q_j .                                      \tag{2}
\]
因此裸四点的正负响应可用一枚非负磁源的四次直接读出。

## 同一九点图的两枚正探针

沿等耦合 \(K\) 的三条内部不交路径连接两端 \(u,v\)。端点度三时，\(r_u\) 的唯一超过二次的 Walsh 系数为 \(-\sinh^3 K\)，对应其闭星积 \(T_u=q_u\prod_{x\sim u}q_x\)。度至多二的内点没有超过二次的系数，故
\[
       RU=-\sinh^3 K\,R(T_u+T_v).
\]
在硬端软振幅的既有计算中，相异四根的系数是 \(c_S^{\rm soft}=w\langle R(T_u+T_v),Rq_S\rangle\)，\(w=(\sinh^3(2K)/8)[3K\coth(2K)-E L_u-1/2]>0\) 对 \(0<K\le0.23\) 成立。因此新的四点首导数恰为
\[
                    \widehat p'_0 q_S=-\frac{2\sinh^3K}{w}\,c_S^{\rm soft}.    \tag{3}
\]
已有的三条 Markov 桥公式给出，当四个内部根按 \((2,1,1)\) 分配时 (3) 严格正。若标记一枚端点再加三路各一枚内部根，则 (3) 严格负。将 (3) 代入 (2) 并按原方差归一，即得同一真实图上两枚单独的正源产生相反变化。[全部二点的三路桥投影、公式 (18)–(21)](rotor-freeze-endpoint.md)

具体取 \(u=(0,0,0),v=(1,1,0)\)。两条短路的中点为 \(a=(1,0,0),b=(0,1,0)\)。长路经 \(c=(0,0,1),(0,0,2),(1,0,2),(1,1,2),d=(1,1,1)\)。保留这九点间的全部格距一边。用每枚源各四个等权站，按其自身原方差归一。\(K=0.221654626\) 时，\(\{a,b,c,d\}\) 的四次首导数约为 \(+8.42145\cdot10^{-9}\)，\(\{u,a,b,c\}\) 的首导数约为 \(-0.01402898\)。数值用 512 个原构形及全部 36 个非对角点对复算。解析符号在 \([0.21642,0.22940]\) 全段严格成立。在每个未列出的顶点加同一个足够小的正源权，两枚探针可在九点上处处严格正，连续性与温区紧性保留两侧符号。

## 原树的任意偶阶

对任意有限树、任意有限正边耦合，令 \(D\) 是以相异偶根集 \(S\) 为奇边界的唯一边集。写 \(t_e=\tanh J_e,\ G_D=\prod_{e\in D}t_e,\ h_v=p r_v=\prod_{e\ni v}\operatorname{sech}J_e\)。有精确公式
\[
       \widehat p'_0 q_S=-2G_D\sum_{v:\deg_Dv\ge3}
                        h_v\binom{\deg_Dv-1}{2}\le0 .                 \tag{4}
\]
在树中边符号 \(\xi_e=q_iq_j\) 独立，均值为 \(t_e\)。\(r_v=\prod_{e\ni v}[\operatorname{sech}J_e-\sinh(J_e)(\xi_e-t_e)]\)。局部次数至多二的边积属于真实点对空间，至少三条中心化关联边的乘积与每条物理路径积正交。向 \(q_S=\prod_{e\in D}\xi_e\) 配对时，一条被选边的因子相对于 \(h_vG_D\) 恰为 \(-1\)。对 \(k\ge3\) 求二项式和得到 (4)。这也说明一个端点隔开 \(m\ge3\) 条任意带圈支路、每条仅测一枚相对奇根时的贡献仍为 \(-2(pr_v)\binom{m-1}{2}\prod_jG(v,x_j)\)（奇数支路时另标 \(v\)）。把 \(r_v\) 乘进真支路权正好删除全部根边，该支相对奇函数的加权均值为零。去根后的支路独立和全二点张成给与树相同的中心化相乘。

## 固定真实近邻作用的 Binder 导数

本节的滤波保留原耦合 \(J\)，源 \(Y=\sum_i a_iq_i\) 取固定的非负系数。记 \(V=pY^2,\ D=3V^2-pY^4\)。将第 \(i\) 站的全部真实键删去，让孤立自旋仍留在 \(Y\) 中，所得量写作 \(V_i,D_i\)，令 \(h_i=pr_i,\ \delta_i=V-V_i\)。插入 \(r_i\) 恰给 \(h_i\) 乘该删星律。原未加反项的 \(D(s)=3(p_sY^2)^2-p_sY^4\) 因而满足
\[
    -D'(0)=2\sum_i h_i[\,D-D_i+3\delta_i^2\,],\qquad
    \sum_i(D-D_i)\ge2\left(D-2\sum_i a_i^4\right).                     \tag{5}
\]
第一式只需配 \(Y^4-6VY^2\)。对第二式，逐键单调性给 \(D-D_i\) 展开成逐四根非负项。任何至少有两个不同站的四元组，在删除其任一标记站的星后联合累积量变为零。它因此至少被计两次。同点四根的负累积量在原律及删星律均为二。这里使用 Camia、Jiang 和 Newman 的逐键偶 Ursell 单调性及其修正证明。[原定理](https://arxiv.org/abs/2207.12247) · [证明勘误](https://arxiv.org/abs/2611.09151)

在最大度六的一致正耦合温区，\(h_i\) 有体积无关的正下界，\(\delta_i\ge2a_i[(Ga)_i-a_i]\) 由零场 GKS 得到。真实单星导数还给 \(\sum_i h_i\delta_i\asymp_J \partial_J V\)，其中 \(\partial_J\) 把原最近邻同时升温并固定源系数。这是先逐星积分、再将升温星上的真原键协方差与满强度同一协方差比较的结果。因此有限自由盒有
\[
 -D'(0)\ge c_J\left[D-2\sum_i a_i^4+
               \frac{(\partial_J V)^2}{|\Lambda|}\right].             \tag{6}
\]
(5) 也逐点保留 \(\sum_i a_i^2[(Ga)_i-a_i]^2\) 的下界。对过滤后另行归一方差的缺口 \(g(s)=D(s)/(p_sY^2)^2\)，其真实导数为
\[
 V^2g'(0)=-2\sum_i h_i\left[D-D_i+3\delta_i^2-2D\delta_i/V\right].
\]
例如 \(g'(0)\ge0\) 且 \(\sum h_i\delta_i>0\) 将强制 \(D/V^2\ge (3/(2V))\sum h_i\delta_i^2/\sum h_i\delta_i\)。这些都是同一原近邻磁源的结论，原自由无限态的局部删星式也可逐有限求和穷竭。[星导数的两个方向](rotor-activity-bilayer.md) · [有限星上的真实协方差比较](rotor-speed-energy.md)

精确固定全部二点后，同一量 (1) 写成
\[
  \widehat p'_0Y^4=2\sum_i h_i[D-D_i+3\delta_i^2]
                        -\sum_e b'_e(0)\,\partial_{J_e}D .             \tag{7}
\]
所以任何使实际冻结方向为零或负的二体调节，其带符号热贡献必须至少达到 (5) 的正预算。式 (3) 给一张真正原格子图中该抵消可以严格超出的例子。

## 完整方盒内的同源两侧与广延活动差

对任意正的硬符号律 \(m\)，定义平方根振幅的总翻转活动
\[
        \mathcal A(m)=\langle\sqrt m,\mathcal X\sqrt m\rangle
            =\sum_{i,q}\sqrt{m(q)m(q^i)} .
\]
它在正概率单纯形上的梯度为 \(U_m=\sum_i\sqrt{m(q^i)/m(q)}\)。由几何平均的凹性及翻转超立方体的连通性，\(\mathcal A\) 在正概率单纯形严格凹。下述构造直接从原完整三维自由盒的真实 \(p=\mu_J\) 出发。

设 \(\partial_Qf=2^{-4}\sum_{q_Q}(\prod_{j\in Q}q_j)f\)，在求和时固定所有外部自旋。在体内取 \(Q\) 为 \(i\) 的四枚不同近邻，或取 \(i\) 连同三枚不同近邻。由于立方格上别的闭星无法覆盖全部四点，有
\[
 \begin{array}{ll}
 Q\subset N(i),\ |Q|=4:&
       \partial_Q U=(\sinh J)^4e^{-q_i\eta}>0,\\
 i\in Q,\ |Q\cap N(i)|=3:&
       \partial_Q U=-(\sinh J)^3\cosh\eta<0 ,
 \end{array}
 \qquad \eta=J\sum_{j\sim i,\,j\notin Q}q_j .                      \tag{8}
\]
两符号在任意固定正温度紧区间有一致严格余量。

取互相隔开至少四个格步的一批面，使原 Gibbs 在给定外部后于各面独立。保持外部律和该条件独立性，将每份四点条件概率改为
\[
     p_Q^\epsilon(q_Q\mid q_{Q^c})
       =p(q_Q\mid q_{Q^c})+\frac{\epsilon}{16}\prod_{j\in Q}q_j .
 \tag{9}
\]
有限能量使固定 \(|\epsilon|\le\epsilon_0(J)\) 时每份条件律均严格正。所有真子集条件边际精确保留，跨面的一、二点由条件独立也完全保持。若 \(\mathcal B\) 为所选面族，\(p^\epsilon\) 表示同时实施后的律，直接按各面求和得
\[
   p^\epsilon Y^4-pY^4=24\epsilon\sum_{Q\in\mathcal B}\prod_{j\in Q}a_j,
   \qquad D_{\rm KL}(p^\epsilon\|p)\le C_J|\mathcal B|\epsilon^2 .       \tag{10}
\]
第二式对条件乘积的相对熵相加，并对每份有正下界的条件概率用二阶界。第一式对整个 \(\epsilon\) 区间成立，一项四次不可能同时含有两个完整面。

记 \(\Psi_Q=(\prod_Qq_j)/[16p(q_Q\mid q_{Q^c})]\)，则 \(p^\epsilon/p=\prod_Q(1+\epsilon\Psi_Q)\)。每个因子只依赖该面及其邻点。第 \(i\) 站的活动若碰到一枚面，由翻转详细平衡、其余面的条件归一和一致 Taylor 余项给
\[
 \mathcal A_i(p^\epsilon)-\mathcal A_i(p)
      =\epsilon\,p(r_i\Psi_Q)+O_J(\epsilon^2).
\]
具体地，翻转亲和度中的因子是 \(\sqrt{(1+\epsilon\Psi_Q(q))(1+\epsilon\Psi_Q(q^i))}\)。其两个一次项在对称测度 \(p(q)r_i(q)\) 下相等。不碰任何面的站活动不变。故取足够小固定 \(\epsilon\)，取大小为 \(c|\Lambda|\) 的近邻型面且 \(\epsilon>0\)，或取含中心型面且 \(\epsilon<0\)，分别给两份原格律 \(p^+,p^-\)，满足
\[
 \begin{split}
 &p^\pm q_iq_j=pq_iq_j\quad(\text{每一对}),\qquad
           \mathcal A(p^\pm)-\mathcal A(p)\ge c_J|\Lambda|,\\
 &p^+Y^4>pY^4>p^-Y^4 .
 \end{split}                                                        \tag{11}
\]
取两种面于固定周期坐标子格中。当盒边与 \(R\) 同阶且包含整支撑时，题面的 \(a_j=\varphi(j/R)/\sqrt{\operatorname{Var} M_R}\) 在某个宏观球上有固定正分子下界。因此 (11) 的每侧四次差均至少 \(c_{J,\varphi}R^3/(\operatorname{Var} M_R)^2\)。这些律给出同一二点约束集合及同一物理活动方向下的实际可行变化。由此还得 \(\sup_{m:\,E_m Q=E_pQ}\mathcal A(m)-\mathcal A(p)\ge c_J|\Lambda|\)。特定滤波的四次值仍由 (1) 决定。

## 真实有限强度滤波的二体相对熵下界

存在与盒大小无关的 \(s_0(J)>0\)，在 \(0<|s|<s_0\) 时，对任意有限实二体矩阵 \(b\) 都有
\[
 D_{\rm KL}\left(p\,\middle\|\,
         \frac{e^{b\cdot Q}p_s}{E_{p_s}e^{b\cdot Q}}\right)
                    \ge c_J |\Lambda|s^2 .                            \tag{12}
\]
因此 (12) 也适用于精确冻结各点对的真实滤波律。该律在这一体积一致的 \(s\) 区间对每张有限图都存在。原矩在点对特征凸包的相对内部，\(p_s\) 全支撑使对偶对数配分对 \(b\) 严格凸且减去目标线性项后强制趋于正无穷，故达到唯一匹配参数。

证明时令 \(L_s=\log(p_s/p)\)。对每个上述四点面，原滤波的局部聚合物展开逐外部构形给
\[
                          \partial_Q L_s=2s\partial_Q U+O_J(s^2).
\]
确实未归一振幅比按 \(\tanh(s)\) 展开的连通翻转集只在割边上读构形。改变 \(Q\) 内自旋时，删除 \(Q\cup N(Q)\) 后两份聚合物系统一致。删点配分比在同一个复圆盘上有一致对数界，故局部对数差扣去一次项后为 \(O_J(s^2)\)，再取四点差即得。[原振幅的正性与删点估计](rotor-signed-filter.md)

取 (9) 中的 \(\epsilon\) 使 \(\epsilon s\partial_Q U\) 为正。在给定全部面外自旋后，各面相互独立，逐面替换时，无论其余面处于哪一种条件律，给定它们的 \(\partial_Q L_s\) 均有一致定号。因此
\[
       (E_{p^\epsilon}-E_p)(L_s+b\cdot Q)\ge c_J |\mathcal B|\,|s\epsilon|.
\]
由配分函数的熵变分式，左侧减去 \(D_{\rm KL}(p^\epsilon\|p)\) 即是 (12) 左侧的下界。取 \(|\epsilon|=c'_J|s|\) 用 (10) 得证。对精确匹配的 \(b\)，还有 \(D_{\rm KL}(p\|p_s)=D_{\rm KL}(p\|\widehat p_s)+D_{\rm KL}(\widehat p_s\|p_s)\)。这些相对熵都在原全体硬自旋上计算。(12) 本身对某个宏观边际的相对熵没有下界。

## 同一探针的真实棋盘热浴时窗

在 \(\widehat p_s\) 中制备，随后撤去滤波，只在一种颜色 \(O\) 的各站跑原速率一独立热浴，\(E=\Lambda\setminus O\)。令 \(P_t^O\) 为这个原转移，\(m_j=\tanh(J\sum_{i\sim j}q_i)\)。对同一源 \(Y=a\cdot q\) 的真实测量
\[
 p_4(z)=\left.\partial_s\widehat p_s(P^O_{-\log z}Y^4)\right|_0,
                 \qquad 0<z\le1 ,
\]
在 \(z\) 上恰为至多四次的多项式。其最高系数是
\[
 [z^4]p_4(z)=48(\sinh J)^4
    \sum_{i\in E}\sum_{S\subset N(i),\ |S|=4}\!
        \left(\prod_{j\in S}a_j\right)
        E_p\left[\prod_{j\in S}(1-m_j^2)
                  \prod_{j\in N(i)\setminus S}(\cosh J-q_i m_j\sinh J)\right].
 \tag{13}
\]
给定 \(E\) 后 \(O\) 上是原乘积律，单站中心化自旋在热浴下乘 \(z\)。\(Y^4\) 的四阶条件分量为 \(24\sum_{|S|=4}(\prod_Sa_j)\prod_{j\in S}(q_j-m_j)\)。一切二次调节项对此条件四阶均正交，\(O\) 内的 \(r_i\) 也至多一次。\(i\in E\) 时展开六个局部因子 \(e^{-Jq_iq_j}\)，条件协方差给 (13)。同一最高系数适用于 \(\partial_s[p_{s,t}Y^4-3(p_{s,t}Y^2)^2]|_0\)，因为原热浴平稳且二次读数的初态响应在 \(z\) 上次数至多二。

(13) 的每个被积因子有一致严格正下界。令 \(A=[z^4]p_4\)，任意固定 \(0<z_0<z_1\le1\) 内取 \(h=(z_1-z_0)/4\)。五份指定真实时间的响应满足
\[
            \sum_{k=0}^4(-1)^k\binom4k p_4(z_0+kh)=24h^4 A>0 .
\]
因此其中至少一个响应的绝对值不小于 \(24h^4 A/16\)。对题面固定宏观探针，\(A\ge c_{J,\varphi}R^3/(\operatorname{Var} M_R)^2\)。此结论针对同一源、同一完整三维盒和指定的一色原热浴，五次读取的低条件阶自动消去。

## 连续调节的全时活动下界

若把二体反项连续加到振幅的演化方程中，每一刻都令全部点对导数为零，则归一概率满足
\[
       \dot m=2m R_m U_m,\qquad m(0)=p,\qquad
                    \frac{d}{ds}\mathcal A(m)=2\|R_mU_m\|_{L^2(m)}^2.     \tag{14}
\]
这是固定二点约束下 \(\mathcal A\) 的 Fisher 梯度流，\(R_m\) 用当前概率的二次投影。每一有限图全时有正解。在完整的三维自由方盒上，任意正时满足
\[
                      \mathcal A(m_s)-\mathcal A(p)
                       \ge c_J|\Lambda|\min(s,1) .                   \tag{15}
\]
证明取任意具有相同二点的律 \(n\)。二次投影对 \(n,m_s\) 的均值相同，\(\mathcal A\) 凹，故
\[
 \frac d{ds}D_{\rm KL}(n\|m_s)
  =-2[ E_n U_{m_s}-\mathcal A(m_s)]
  \le-2[\mathcal A(n)-\mathcal A(m_s)] .
\]
先取严格正的 \(n=p\)。因 \(0\le\mathcal A\le|\Lambda|\)，在任何有界时间上相对熵有界，有限配置中的每一份正概率因而不能趋零。内点的 Gram 矩阵一直可逆，常微分方程即全时延拓。再积分并用活动单调性，得
\[
     \mathcal A(m_s)\ge \mathcal A(n)-D_{\rm KL}(n\|p)/(2s).
\]
取 (9) 的增活动律，\(\mathcal A(p^\epsilon)-\mathcal A(p)
\ge(c_J|\epsilon|-C_J\epsilon^2)|\mathcal B|\)。对 \(0<s\le1\) 选 \(|\epsilon|=c'_J s\)，用 (10) 即得 (15)，较大时间用单调性。\(s\downarrow0\) 也给原硬端剩余 Fisher 信息 \(4\|RU\|_2^2\ge c_J|\Lambda|\)。

约束集合紧，活动最大值在正内点取得。若某个构形质量为零且邻接正质量构形，混入 \(\epsilon p\) 对这条翻转边的收益为 \(\Omega(\sqrt\epsilon)\)，已满占边损失至多 \(O(\epsilon)\)。翻转立方体连通，故边界不能最大。严格凹性给唯一最大态 \(m_*\)。取 \(n=m_*\) 得 \(\mathcal A(m_*)-\mathcal A(m_s)\le D_{\rm KL}(m_*\|p)/(2s)\)，在每一固定有限图 \(m_s\) 因而趋于 \(m_*\)。此外 \(\|\mathcal X\|=|\Lambda|\) 使 (15) 给 \(1-\langle\sqrt{m_s},\sqrt p\rangle\ge c_J\min(s,1)^2\)。最大态的正振幅满足 \(U_{m_*}=P_{m_*}U_{m_*}\)，即为加上某一二体对角作用的横向翻转算子的最大特征态。按 (1) 的原滤波后作一次静态二体校准，与 (14) 具有相同的初始导数。

## 静态反项先后次序与路径上的首个二阶

记 \(L f(q)=\sum_i r_i(q)[f(q^i)-f(q)]\)，\(g=2RU\)。将各曲线在零时的二阶概率导数除以原 \(p\)，三者分别为
\[
 \begin{array}{ll}
 \text{先滤波，再调输出的二体权}:&R[g^2+2LU],\\
 \text{先调输入的真实二体作用，再滤波}:&R[g^2+2LU-4L(PU)],\\
 \text{沿时间连续调节 (14)}:& R[g^2+2L(RU)] .
 \end{array}                                                         \tag{16}
\]
取概率的二阶导数给一次对数导数的平方 \(g^2\)。未调滤波的 \(\partial_s U_s|_0=LU\)。初始原作用按 \(B'\cdot Q\) 变动另给 \(\partial_{B'}U=\tfrac12 L(B'\cdot Q)=-L(PU)\)，输入调整前后的二次交叉项即 \(-4L(PU)\)。对连续调节，(14) 给 \(\dot U_{m}|_0=\tfrac12 Lg\)，二次空间内的项由 \(R\) 消掉。三个二阶密度比都与 \(1,Q\) 正交。连续调节的二阶导数恰是两种静态顺序的平均。

最大度至多二时，\(U\) 已在二次空间，因而一阶为零，连续调节从原 \(p\) 起保持平稳。对一条有限路径可直接计算另两种曲线的首个可能非零系数。若 \(D\) 是四个相异根 \(S\) 的唯一奇边界边集，在路径上沿三个连续边 \(e_-,e_0,e_+\) 的模式 \(101\) 表示两侧边在 \(D\) 而中边不在 \(D\)。对先滤波后加反项者，得
\[
 \left.\frac{d^2}{ds^2}\widehat p_s q_S\right|_0
   =-8G_D\sum_{101}t_{e_0}^2\operatorname{sech}J_{e_-}
                              \operatorname{sech}J_{e_+}.             \tag{17}
\]
先调输入者取此式的相反号。相同计算适用于任意偶根集。四枚连续受测原自旋给严格二阶首项。若两支磁区间之间有至少两条未用边，此二阶项也为零。

为证 (17)，逐点翻转得到
\[
 LU=\sum_i(1-r_i^2)+2\sum_{ij\in E}r_ir_j(e^{2J_{ij}q_iq_j}-1).
\]
路径中第一和为二次量，第二和对连续四个顶点 \(a,i,j,b\) 的唯一四次系数为 \(2\sinh J_{ai}\sinh J_{jb}(1-\cosh(2J_{ij}))\)。把这三个边的符号写成 \(\xi_-,\xi_0,\xi_+\)，其原二点正交补严格为
\[
 R q_aq_iq_jq_b=(\xi_--t_-)(\xi_+-t_+)(1-t_0\xi_0).
\]
右边与任何连续路径积正交，因为同时经过两侧时必中间边，\(E[\xi_0(1-t_0\xi_0)]=0\)。扣去原四次字符后只余真正的路径点对与常数。与 \(q_S\) 配对只留下 \(101\)，再乘 (16) 的二得到 (17)。

## 无反项真实滤波的全时竖键预算

允许每站有各自正的滤波时间 \(s_i\)。在真实三层铁磁图中，两外层各保留原水平耦合 \(J/2\)，中层没有水平边，每站中点通向两外层的竖键分别都是
\[
  K_i=-\tfrac12\log\tanh s_i,\qquad
          \sinh(2K_i)=|K_i'(s_i)|=1/\sinh(2s_i).
\]
以中层测量同一 \(Y\) 得到的分布就是 \((e^{\sum_i s_i F_i}\sqrt p)^2\) 归一后的真磁律。因为单站核同号、异号两种输入的振幅比为 \(1:\tanh s_i\)，将两份核与两外层的平方根 Gibbs 权相乘即得。写中层 \(V=EY^2,\ D=3V^2-EY^4\)。对每个站以及每个正时间都有
\[
        -\partial_{s_i}D\ge\tfrac32(\partial_{s_i}V)^2 .               \tag{18}
\]
事实上对两个真竖键 \(e_+,e_-\)，有 \(c_e=\partial_{K_e}V\ge0\)，单真键曲率给 \(\partial_{K_e}D\ge3\sinh(2K_i)c_e^2\)。乘 \(|K_i'|\)，使用以上双曲恒等式，二键的平方和至少为和平方的一半，即得 (18)。这一步在 \(s_i\downarrow0\) 时容许实际竖键趋于无穷。混合四个正源的版本也将各个两腿响应代回同一竖键曲率。[单真键曲率式 (5)–(6)](radial-energy.md)

各站同取 \(s\) 时，\(-D'(s)\ge(3/2)\sum_i(\partial_{s_i}V)^2\ge 3|V'(s)|^2/(2|\Lambda|)\)。\(s\to\infty\) 的中层自旋独立公平，故每张有限自由盒还有
\[
 \begin{split}
  D(0)-2\sum_i a_i^4
     &\ge \frac32\int_0^\infty\sum_i(\partial_{s_i}V)^2\,ds\\
     &\ge \frac{3[V(0)-V(t)]^2}{2|\Lambda|t}\qquad(t>0).
 \end{split}                                                          \tag{19}
\]
若仅同步驱动一组 \(B\) 内的真实滤波站，第一行把积分截在终时、求和限于 \(B\)，左边换为原点到终时的 \(D\) 损失。第二行相应只付 \(|B|\)。竖键越强时单键曲率里的增长因子精确补回真实滤波时间的导数，所以 (19) 的系数在端点保持非零。时窗中足够快的宏观方差下降可直接下盖原缺口，当前尚未证明题面所需的固定正极限。
