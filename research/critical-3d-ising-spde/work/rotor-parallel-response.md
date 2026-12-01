# 并行热浴的首个类时响应与原电流分量

2026-12-01，作者推导。对原三维最近邻铁磁 Ising 的真实可逆并行更新，一段全格硬位移即使加上全部共用边币的同异图，也会漏掉原磁化平方的固定部分。两段有向硬位移却足以无偏测量包含相邻根和重根的完整 Binder 缺口。只要 \(\epsilon^2\chi_R\ge b>0\)，每次读数的方差一致有界，每个磁窗可在线性于体积的时间内计算，见 (16)、(18)–(21)。

另取格距 \(d\) 的两个点，读数从第 \(d\) 步推迟至第 \(d+1\) 步时首次离开精确等律的时空切面。对一切许可正步长，这个差额是一类原 \(yx\) 源电流分量的正测量。远处同时读取其它自旋时，响应按所选电流分量将其真正自由删去。对满足 (8) 距离条件的四个互异标记，首次类时读数的负四累积量夹在原等时值与原值的 \(1-(2\epsilon)^{d+1}/2\) 倍之间。这项相对误差不要求已知 Binder 的尺度。[原并行步与精确时空切面](rotor-parallel-update.md)

## 从两个物理时刻测原奇源分量

先取有限自由立方格子图 \(\Lambda\)，允许各最近邻边有不同的正 \(J_e\)。写
\(\bar Z_G=2^{-|G|}\sum_q\exp(\sum_{ij\in E(G)}J_{ij}q_iq_j)\)。
使用每边两份独立的条件边币 \(b_e^1,b_e^2\)，
\(\Pr(b_e^\ell=b\mid q)\propto e^{k_e b(q_i+q_j)/2}\)，
\(\cosh k_e=e^{J_e}\)。给定 \(q,b\) 时，各站独立以概率
\(\epsilon d_i\) 翻号，其中
\(d_i=\tfrac12\sum_{\ell=1}^2\exp[-q_i\sum_{e\ni i} k_e b_e^\ell]\)。
取 \(0<\epsilon\le[2\cosh(\max_i\sum_{e\ni i}k_e)]^{-1}\)，全步 \(P\) 可逆且非负。\(q(m)\) 表示由原平衡启动的同一条轨迹。写 \(\mu_G\) 为图 \(G\) 上的自由态，\(G(u,v)=\mu_\Lambda(q_uq_v)\)。

取 \(x\ne y\)、图距 \(d=d(y,x)\)。最短路区间及其第 \(j\) 层为

\[
  I(y,x)=\{v:d(y,v)+d(v,x)=d\},\qquad I_j=\{v\in I(y,x):d(y,v)=j\}.
\]

在一份原热源电流 \(\mathbf n\) 中取 \(\partial\mathbf n=\{y,x\}\)，\(C=C_y(\mathbf n)\) 是正电流边构成的 \(y\) 的连通分量的顶点。定义 \(\mathcal A_{yx}\) 为以下事件。分量 \(C\subset I(y,x)\)，且在每枚中间顶点 \(v\in C\cap I_j\) 上，所有通向 \(I_{j-1}\) 的电流整数之和为奇，所有通向 \(I_{j+1}\) 的和亦为奇。起点和终点的源条件已使它们各自在唯一方向上为奇。令 \(F\) 是任意只用 \(\{z:d(y,z)\ge d+1\}\) 中自旋的函数。则

\[
 \begin{split}
 &\mu_\Lambda(q_yq_xF)-
   E\!\left[q_y(0)\,q_x(d+1)\,F(q(d+1))\right]\\
 &\hspace{10mm}=G(y,x)\,
     E^{yx}_\Lambda\!\left[(2\epsilon)^{|C|}
             {\bf1}_{\mathcal A_{yx}}\ \mu_{\Lambda\setminus C}(F)\right].
 \end{split}                                                            \tag{1}
\]

在左侧第一项也可直接从同一条平稳轨迹读取第 \(d\) 步的 \(q_x F\)。若 \(F=1\)，(1) 为严格正数。除以这个真实二点响应后，远处任意读数的首步定向响应是所选自由删域 Gibbs 律的概率混合。即使 \(F\) 有任意符号，该测量仍作用于同一正测度。

特别地，若 \(\gamma=(y=v_0,\ldots,v_d=x)\) 是唯一最短路，例如轴向两点，则每层只有一个站，故

\[
 \mu_\Lambda(q_yq_xF)-
 E[q_y(0)q_x(d+1)F(q(d+1))]
   =(2\epsilon)^{d+1}
     \frac{\bar Z_{\Lambda\setminus\gamma}}{\bar Z_\Lambda}
                  \prod_{e\in\gamma}\sinh J_e\
                        \mu_{\Lambda\setminus\gamma} F .                \tag{2}
\]

这里的系数也等于
\((2\epsilon)^{d+1}p_\gamma\prod_{e\in\gamma}\tanh J_e\)，
其中 \(p_\gamma=\bar Z_\gamma\bar Z_{\Lambda\setminus\gamma}/\bar Z_\Lambda\)。此处删去的是整条真格径，切断它到外部的每一条键。式 (2) 只在两个时刻读原场，无需等待全路径同时真翻号。

## 一张二分前沿的精确消去

对有限不交集合 \(U,W\)，设 \(U\) 是一色，\(B=W\cap N(U)\) 也是一色，\(f\) 只用 \(W\)。记 \(\nabla_U f=2^{-|U|}\sum_{\eta\in\{\pm1\}^U}(\prod_{u\in U}\eta_u)f(\eta,\cdot)\)。写 \(\mathcal E(U,T)\) 为 \(U,T\) 间的全部原键。对 \(T\subset B\) 定义

\[
 w(U,T)=
 \sum_{\substack{D\subset\mathcal E(U,T)\\\partial D=U\cup T}}
       \prod_{e\in D}\sinh J_e
       \prod_{e\in\mathcal E(U,T)\setminus D}\cosh J_e .               \tag{3}
\]

这里 \(\partial D\) 是在 \(D\) 中度数为奇的顶点集。于是

\[
 \mu_{G\setminus U}(\nabla_U P^G f)=
 \sum_{T\subset B}(2\epsilon)^{|T|} w(U,T)
       \frac{\bar Z_{G\setminus(U\cup T)}}{\bar Z_{G\setminus U}}
                    \mu_{G\setminus(U\cup T)}(\nabla_T f).             \tag{4}
\]

为证，先固定 \(U\) 的符号 \(\eta\)，从 \(G\setminus U\) 的两份原条件边币开始。与被更新的 \(W\) 相接的其余 \(U\)-边逐条独立积分。对 \(v\in B\)，给剩余边币及旧符号后，更新后自旋均值为

\[
 q_v\left[1-2\epsilon d_v^{G\setminus U}
      \prod_{u\sim v,\,u\in U}
             (\cosh J_{uv}-q_v\eta_u\sinh J_{uv})\right].
                                                                         \tag{5}
\]

给定剩余边币，各站的末符号仍条件独立。此处同一条留存边用于相邻两站。将 \(f\) 多仿射延拓后逐站展开 (5)。选 \(T\) 为均值中实际用了至少一个 \(\eta_u\) 的接收站，每个 \(v\in T\) 选非空边集 \(D_v\subset\mathcal E(U,\{v\})\)。未选的站使用 (5) 的常数项，相当于在 \(G\setminus U\) 把该站步长乘 \(\prod_{u\sim v,\,u\in U}\cosh J_{uv}\)。这一二元转移仍正，因为其翻号概率是把已除边端点独立公平均匀后得到的原合法概率。其可逆性也保持。对 \(U\) 中每个符号作奇性抽取，保留每个 \(u\) 在 \(D=\bigcup_v D_v\) 中为奇度的项。

在 \(v\in T\)，系数另有 \(2\epsilon d_v^{G\setminus U}(-1)^{|D_v|+1}q_v^{|D_v|+1}\)。展开 \(d_v\) 相当于公平选择一份边币层并乘以 \(\exp[-q_v\sum k_e b_e^\ell]\)。在 \(G\setminus U\) 的平衡联合权中，这等价于将所选层在 \(v\) 的入射场换成反号。由于 \(T\) 内无边，两层币在每条由 \(T\) 出去的边上积分后，给出
\(\cosh(k_e(q_v+q_j)/2)\cosh(k_e(-q_v+q_j)/2)=\cosh k_e\)，与自旋无关。等价地，该权重在消去边币后正好将全部 \(T\) 的入射原耦合置零。其总质量是 (4) 的配分函数比，\(q_T\) 成为与其余原删域自旋独立的公平符号。

还要允许 \(\nabla_T f\) 依赖其它站的**新**取值。固定上述选层、\(q_T\) 及剩余两份边币。倾斜只涉及 \(q_T\) 和边币，因此其余旧自旋仍是以各自原入射场为参数的独立二态。对这些站运行剩余的同步转移，包括上述改变步长的站后，条件乘积律保持。故其它站的末值在撤去边币后仍有原删域律，独立于 \(q_T\)。任一 \(v\) 的 \(|D_v|\) 为正偶数时，前述系数中该站留一枚 \(q_v\)，平均为零。所有 \(|D_v|\) 为奇时，余下符号均为正。这样每处父、子顶点都为奇，正好得到 (3)–(4)。将相邻站的共用边币换成独立抽样，会破坏这一步的条件保测性。

## 最短路层与原电流的逐项识别

由精确时面定理，\(\langle q_y,P^d(q_xF)\rangle=\mu(q_yq_xF)\)。一步磁漂移给 \((1-P)q_y=2\epsilon q_y r_y\)，\(r_y=\exp[-q_y\sum_{z\sim y}J_{yz}q_z]\)。可逆性及在 \(q_y r_y\mu\) 中直接积分该站，得到 (1) 左侧为

\[
   2\epsilon\frac{\bar Z_{\Lambda\setminus y}}{\bar Z_\Lambda}
                    \mu_{\Lambda\setminus y}\nabla_y P^d(q_xF).
                                                                         \tag{6}
\]

令 \(S_0=\{y\}\)。在第 \(j\) 次应用 (4) 时，已删去 \(S_0,\ldots,S_{j-1}\)，当前 \(U=S_j\subset I_j\)。要作用一步的 \(f=P^{d-j-1}(q_xF)\) 仅用其末支撑的半径 \(d-j-1\) 邻域。因 \(F\) 的距离条件，这个邻域的任何当前后继都必在 \(I_{j+1}\)。前面已删的站距该邻域至少两格，因此这一步所需的币和自旋可以直接在当前删域图上生成。每层 \(I_{j+1}\) 都是一色。迭代至 \(S_d=\{x\}\)，终端 \(\nabla_x(q_xF)=F\)。若某层为空，(3) 在前一非空 \(S_j\) 下为零。配分函数比望远镜相消，所得每项为

\[
 (2\epsilon)^{|C|}\frac{\bar Z_{\Lambda\setminus C}}{\bar Z_\Lambda}
            \prod_{j=0}^{d-1}w(S_j,S_{j+1})\,\mu_{\Lambda\setminus C}F,
                  \qquad C=\bigcup_{j=0}^d S_j .                       \tag{7}
\]

在原随机电流权 \(J_e^{n_e}/n_e!\) 下，对奇、偶整数各求和分别给 \(\sinh J_e,\cosh J_e\)。因此每个 \(w\) 是这两个相邻层之间、在每一个选中顶点向该侧出奇电流的准确配分函数。原立方格是二分图，而且最近邻使 \(C\) 的全部内边只在连续两层之间。外面是自由无源电流，全部割边取零。每个选中站有一条正电流边通向前层，一直可回到 \(y\)，故这些站确是 \(y\) 的整个分量。不同的分层给出互不相交的原电流事件。除去原 \(yx\) 源电流的归一常数 \(\bar Z_\Lambda G(y,x)\) 后，(7) 就是 (1)。这一识别只用了原静态电流展开与该并行过程的局域一步。

## 真正四点的相对控制

取互异 \(y,x,z,w\)，\(d(y,z),d(y,w)\ge d+1\)。令 \(Q_0=-\kappa_\mu(q_y,q_x,q_z,q_w)\)，\(Q_1\) 为 \(y\) 读时间零、其他三站读 \(d+1\) 时的负连通四点。因 \(y\) 与 \(z,w\) 的所有二点仍为等时值，(1) 的四腿与两腿之差给

\[
 \begin{split}
 Q_0-Q_1
   &=G(y,x)E^{yx}\!\left[(2\epsilon)^{|C|}{\bf1}_{\mathcal A_{yx}}
           \big(G(z,w)-G_{\Lambda\setminus C}(z,w)\big)\right],\\
 \left[1-\tfrac12(2\epsilon)^{d+1}\right]Q_0
   &\le Q_1\le Q_0 .
 \end{split}                                                            \tag{8}
\]

第一行非负来自零场 GKS。再独立抽一份原无源电流 \(\mathbf m\)，两电流并图的根分量 \(C^*=C_y(\mathbf n+\mathbf m)\) 包含 \(C\)。原删根四点恒等式是 \(Q_0=2G(y,x)E^{yx,\varnothing}[G(z,w)-G_{\Lambda\setminus C^*}(z,w)]\)。因 \(|C|\ge d+1\)、\(2\epsilon\le1\)，这个完整的原四点支付全部第一行。[原四点的双电流删根恒等式](source-geometry.md) · [只删除一枚最近邻键时的桥接触比较](rotor-bridge-contact.md)

故沿格距增长的任何上述四点组合，负累积量在第一个类时步的相对误差按距离指数衰减。各根可按非负系数求和，只须它们满足同一距离安排。先固定探针和时刻再穷竭自由盒，也直接给无限临界自由态的带权删域公式。该相对界本身没有产生固定正的宏观四点下界。

## 在原格中选定测量的空间路径

每步允许把各站活动参数 \(\epsilon_i(m)\) 独立地设为许可区间中的确定数。给两层边币后的单站转移各自可逆，因此每一整步仍保持同一原 \(\mu_\Lambda\)。在固定的诱导子图 \(H\) 内启用站点，图外步长置零，原态及切到图外的全部耦合和边币均保留。取 \(d=d_H(y,x)\)，用 \(H\) 的最短路区间定义各层；冻结在 \(H^c\) 的任何站点可加入读数 \(F\)，而 \(H\) 内的其它探针仍须距 \(y\) 至少 \(d+1\)。那么 (1)–(8) 的推导保持，各个活跃顶点在权中分别给 \(2\epsilon_v(j)\)，属于从时间 \(j\) 至 \(j+1\) 的真步，且所有配分函数与最终删域仍针对原完整图 \(\Lambda\)。这里 \(C\) 必在 \(H\) 的所选区间内，且所有通向 \(\Lambda\setminus C\) 的电流取零。

确实，条件于图外不动的所有自旋，\(H\) 内各步仍是可逆局域转移。切面等律的归纳只计算活跃格的依赖距离。应用 (4) 时，冻结点永不产生一条后继边，即使它与当前前沿相邻。它的旧值与新值相同，作为外部变量始终保留至最后的自由 Gibbs 积分。各层的不同步长则只改变 (5) 的对应站点系数。尤其可将 \(H\) 取成任何预定的无弦自避路径 \(\gamma\)，即使在全格另有大幅抄近的通路。两端的首个类时差额除以其同样实测的二点差额，便是 \(\mu_{\Lambda\setminus\gamma}F\)，这里 \(F\) 可以依赖整份外部自旋，包括紧贴路径的点。该比值的分子和分母本身可以很小。

在全格的 (1) 中变换不同站的活动率，也给非负多仿射多项式
\(\sum_C[\prod_{v\in C}(2\epsilon_v(d(y,v)))]\,W(C)\mu_{\Lambda\setminus C}F\)，其中 \(W(C)=G(y,x)P^{yx}(C_y=C,\mathcal A_{yx})\ge0\)。当 \(F\ge0\) 时全部系数均非负。对 \(F=1\) 可逐站以有限差分区分每种原电流分量，而同一系数比值测得相应的外部删域律。

## 归一首达响应中分叉的真实密度

固定均匀 \(\epsilon>0\) 并按 (1) 的 \(F=1\) 正权归一。每层 \(S_j\) 的顶点数都与前层同奇偶，因为 (3) 中两边的度数和相同。故
\(|C|=d+1+2m\)，\(m\ge0\)。设 \(Z_{\rm path}\) 为只保留 \(m=0\) 时的响应。它对每条最短路取 (2) 的显式权再求和，路权包括删除整条路的真实配分函数。对足够小且与 \(d\) 无关的 \(\epsilon\)，存在只依赖最大度与耦合上界的 \(C_0,C_1,c>0\)，使

\[
 1\le\frac{G(y,x)-\langle q_y,P^{d+1}q_x\rangle}{Z_{\rm path}}
       \le(1-C_0\epsilon^2)^{-(d+1)},\qquad
 P_{\rm front}\{|C|-d-1\ge2m\}
       \le \exp[C_1\epsilon^2(d+1)-cm].                                \tag{9}
\]

为证，在任一符合 (3) 的各层奇边上，选一条从 \(y\) 沿正向奇边走到 \(x\) 的最短路 \(\gamma\)。对所有可能的 \(\gamma\) 作并界。给定 \(C\supset\gamma\)，将该路奇边从高温子图中对称差掉，剩余是 \(C\) 内的偶图，沿 \(\gamma\) 已付 \(\prod_{e\in\gamma}\tanh J_e\)。因此全体包含指定奇路的 (7) 权，除以其单路权，至多为
\[
 (2\epsilon)^{2m}\,
 \frac{\bar Z_{\Lambda\setminus C}}{\bar Z_{\Lambda\setminus\gamma}}\,
 \frac{\bar Z_C}{\bar Z_\gamma}
                       \le (2\epsilon e^{\Delta J_{\max}})^{2m}.
\]
第一配分函数比至多一，第二个比至多由 \(2m\) 枚新点的入射边按逐边最大权支付。归一配分函数没有自由孤点的因子。若给定各层的整数 \((|S_j|-1)/2\)，固定 \(\gamma\) 后，只需在分叉层 \(j\) 中选额外的 \(S_j\)，它总为前层邻点的子集。该层最多 \(2^{\Delta|S_{j-1}|}\) 种。对所有分叉层求和，\(\sum|S_{j-1}|\le m+2m=3m\)。这些层大小的分配数至多 \(\binom{d+m}{m}\)。因此相对 \(Z_{\rm path}\)，恰有 \(m\) 对额外点的质量至多 \(\binom{d+m}{m}(C_0\epsilon^2)^m\)。求和即得第一式。指数倾斜 \(m\) 再求和给第二式。若 \(\epsilon_R^2d_R\to0\)，真正首达响应中的归一分量律在 TV 上以 \(O(\epsilon_R^2(d_R+1))\) 逼近上述单路混合。

## 原 Binder 权重要求的迂回

在齐次三维格、矩形自由盒或全格，\(\theta=\tanh\beta_c\) 满足 \(3\theta<1\)。例如 Fröhlich–Simon–Spencer 的三维红外界给 \(\beta_c<0.253\)，已足够。若 \(\omega=\{e:n_e\text{ 为奇}\}\)，对每条指定自避路 \(\gamma:y\to x\)，有

\[
 G(y,x)P^{yx}(\gamma\subset\omega)
   =\theta^{|\gamma|}P^{\varnothing}(\omega\cap\gamma=\varnothing)
   \le\theta^{|\gamma|}.
\]

这是将奇边图同 \(\gamma\) 作对称差的高温展开。取一个坐标符号方向使 \(x-y\) 的投影为 \(d=|x-y|_1\)。每一步有至多三种前进及三种后退选择，故恰有 \(\ell\) 步且终点为 \(x\) 的路数至多 \(3^\ell\binom{\ell}{(\ell-d)/2}\)。由 \(3\theta<1\)，可固定 \(\eta,c>0\)，使 \(3\theta\exp[H(\eta/(2+2\eta))]<1\)，\(H\) 为二元熵。对所有 \(d\le\ell\le(1+\eta)d\) 求和，得

\[
 G(y,x)P^{yx}\{\text{存在长度不超过 }(1+\eta)d
                  \text{ 的全奇边 }yx\text{ 路}\}\le C e^{-c d}.
                                                                         \tag{10}
\]

特别有 \(G(y,x)P^{yx}(\mathcal A_{yx})\le(3\theta)^d\)，因为在该事件上总有一条完全单调的奇边路。因此连 (8) 的响应放大 \((2\epsilon)^{-(d+1)}\) 后，也仍只取指数小的临界源权。[Fröhlich–Simon–Spencer，定理 3.1 及三维积分](https://math.caltech.edu/SimonPapers/65.pdf#page=6)

在原双电流删根式中，去掉第一份有源电流满足 (10) 内事件的全部记录，所失去的未归一四点至多为 \(C e^{-c d}G(z,w)\)。对四个两两相距 \(\asymp R\) 的归一化源积分后误差仍为 \(R^{O(1)}e^{-c'R}\)，因为各磁源的系数总和最多是 \(R\) 的固定次幂。已有一串尺度及四个固定分离源承担 \(D_R\) 的正比例，同时 \(D_R\) 有多项式下界。因此在这份真实 Binder 权重中，要求有源电流的**每条**全奇边路在宏观位移的有向投影中都至少后退 \(\eta d/2\) 步，只损失相对 \(o(1)\) 的四点。这一几何必要条件不要求原场高斯化。首达率给的正部分仍不足以独自证明固定正的 Binder 缺口。[承担原四阶缺口正比例的分离四根，式 (2)–(4)](separated-deficit.md)

有限图上还核对了分叉与外部观测。用 \(J=0.221654626\) 枚举 \(2^3\) 立方的全部硬态和一步条件掩码，取 \(\epsilon=0.1\)、两个体对角端点。(1) 两侧差小于 \(3\times10^{-17}\)，三枚同时后继的分叉给 \(5.629382\times10^{-12}\) 的正项。在 \(3\times3\) 自由方格取 \(\epsilon=0.055\)，用轴向及斜向两组根并加外部两自旋乘积，两侧差均低于 \(5\times10^{-17}\)。这些数用于核对恒等式的组合系数。

## 一步中整张共用边图与硬自旋翻号

记 \(L_e={\bf1}_{b_e^1=b_e^2}\)，\(\mathcal F=\{i:q_i'\ne q_i\}\)。下面的构造同时保留真实旧自旋、整张边币同异图和新自旋的联合律。在原自旋 \(q\) 上抽标准 Edwards–Sokal 图 \(\omega\)。给它的每条闭边独立掷公平币，正面便添入 \(L\)，原开边全纳入 \(L\)。另取确定的交错构形 \(q^\mathrm{alt}\)，在给定这张 \(L\) 下让它走一次原同步步，得到翻号集 \(H\)。具体在每边取独立公平的 \(b_e^1\)，置 \(b_e^2=(2L_e-1)b_e^1\)，再用原站点币。则

\[
 (q,L,\mathcal F)\ \stackrel{\rm law}=
 \big(q,L,H\cap\{i:\deg_\omega i=0\}\big).                             \tag{11}
\]

空间相邻的站在右侧可同时留存。给 \(\omega\) 后，\(L,H\) 都与全部簇色独立。于是将右侧翻号集作用于原硬构形，就给整套真实一步转移。特别地，一切含开边的原 FK 簇在这份耦合中整簇原样穿过该时间步。[Edwards–Sokal 的原联合分布](https://doi.org/10.1103/PhysRevD.38.2009) · [相离翻号星的孤点表示，式 (14) 的证明](rotor-flip-timing.md)

先证边图部分。给 \(q\) 时，\(P(L_e=0\mid q)=e^{-J_e(1+q_iq_j)}/2\)。给整张 \(L\)，旧场是只在 \(L\) 上有耦合 \(J'_e=\tfrac12\log\cosh(2k_e)=\tfrac12\log(2e^{2J_e}-1)\) 的零场铁磁体。在 \(L\) 内同号键按 \(1-e^{-2J'_e}\) 再开边。给原 \(q\) 后所得 \(\omega\) 正好是原 \(J_e\) 的 FK 条件边，且每条闭边仍在 \(L\) 的概率恰为 \(1/2\)，与两端符号无关。

为证全翻号集部分，固定待翻的一组 \(A\)。将每一待翻站的 \(d_i\) 写成公平选层 \(\alpha_i=\pm1\) 后的单指数。给 \(q,L\)，在 \(L_e=1\) 上两币相同，方向 \(b\) 的条件权为 \(\exp[k_e b(q_i+q_j)]\)。若只有一个端点被选中，乘入该站指数后，本边积分为 \(\cosh k_e/\cosh(k_e(q_i+q_j))\)。两个端点都被选中则为 \(1/\cosh(k_e(q_i+q_j))\)。相对交错构形，这两类边的同一因子都是 \(1/\cosh(k_e(q_i+q_j))\)，恰为给 \(q,L\) 后该边在 \(\omega\) 关闭的概率。

在 \(L_e=0\) 上两币反号，方向公平。只选一端时积分为 \(\cosh k_e\)。两端都选时为 \(\cosh[k_e(\alpha_iq_i+\alpha_jq_j)]\)。在全部被选站同时用独立公平的 \(\alpha_i q_i\) 换元，这些边的平均贡献与 \(q^\mathrm{alt}\) 时相同，且 \(L_e=1\) 的结果不含任何 \(\alpha_i\)。因此

\[
 P(A\subset\mathcal F\mid q,L)
   =P(A\subset H\mid L)\,
      P(\text{\(\omega\) 中 \(A\) 的每个站均孤立}\mid q,L).
                                                                         \tag{12}
\]

所有 \(A\) 的包含概率决定整个有限掩码的分布。这样 (11) 使用了原两枚共用边币的实际同异资料，并保留全部相邻翻号的联合权。局部读数及自由盒穷竭给相同的无限格结论。

对任意 \(A\) 的割边，单步只需等待 \(D_A=\{L_e=0,\ e\in\partial A\}\)。置 \(p_A=\bar Z_A\bar Z_{\Lambda\setminus A}/\bar Z_\Lambda\)。逐条使用上述条件概率便得

\[
 P(D_A)=2^{-|\partial A|}e^{-\sum_{\partial A}J_e}p_A,\qquad
 \mathcal L(q\mid D_A)=\mu_A\otimes\mu_{\Lambda\setminus A}.             \tag{13}
\]

给 \(\omega,L,H\) 后，各簇色相互独立公平，且翻号只作用于已知的孤点。因此在任意站点各自读旧或新符号，条件于 \(D_A\) 仍有 (13) 的乘积律。等待约束只按割边数付费，且 \(p_A\ge e^{-\sum_{\partial A}J_e}\)。

只用真硬自旋的两个相继时段也可制备 (13)。写 \(A_0,A_1\) 为 \(A\) 的偶、奇点。条件事件 \(E_A\) 要求全部 \(A_0\) 在 \(-1\to0\) 翻号、全部 \(A_1\) 在 \(0\to1\) 翻号。两步给中片 \(q\) 后独立，倒向步用可逆性。每色内站点无公共边，给 \(q\) 后其翻号独立。故 \(P(E_A\mid q)=\epsilon^{|A|}\prod_{i\in A}r_i(q)\)。中片密度乘该权后，割边全消、\(A\) 内耦合全部变成 \(-J_e\)。在 \(A_1\) 读时间一、其余站读时间零，正是将其中一色实物反号。因此此截面在 \(E_A\) 下亦有 (13) 的乘积律，且 \(P(E_A)=\epsilon^{|A|}p_A\)。

对固定根 \(y,x\)，(13) 可逐项恢复完整的原双电流根权。对含两根的诱导子图 \(A\)，记 \(\pi_A=P_A^{yx,\varnothing}(C_y=A)\)，若两根不连则置 \(G_A\pi_A=0\)。在 \(A\) 内将两份电流按准确根分量 \(B\) 求和，得到有限递推

\[
 G_A\,\pi_A=G_A-
   \sum_{\{y,x\}\subseteq B\subsetneq A}
           (p_{B\mid A})^2G_B\,\pi_B,\qquad
 p_{B\mid A}=\frac{\bar Z_B\bar Z_{A\setminus B}}{\bar Z_A},
 \qquad G_A=\mu_A(q_yq_x).                                              \tag{14}
\]

这是因为两电流在割边均取零，余域内各自无源。给 \(\Lambda\) 中的 \(D_A\) 后，\(A\) 内边币仍按该自由域的原规则产生，故 (13) 的条件概率给全部 \(p_{B\mid A}\)，同时给各 \(G_A\)。对任意四个互异根，包括没有距离排列的情况，原四点因此有全部可由一步观测的展开

\[
 Q_0=2\sum_{\{y,x\}\subseteq A\subseteq\Lambda}
           p_A^2(G_A\pi_A)
           [G(z,w)-G_{\Lambda\setminus A}(z,w)].                         \tag{15}
\]

若根已删则删域二点置零。每个求和项非负。限制到少量具体分量即可给严格单向检验，(14) 提供这些项只用真实边币与硬自旋的测法。递推的集合数及稀有切割的抽样代价仍可随尺度迅速增长。

## 硬位移与有向边币分别测得的磁化平方

取题设 \(Y_R=\sum_i a_i q_i\)、\(E Y_R^2=1\)，\(a_i=\varphi(i/R)/\sqrt{V_R}\)，\(V_R\asymp_\varphi R^3\chi_R\)。记录整张真实有向位移 \(\mathcal J_i=(q_i'-q_i)/2\) 以及整张 \(L\)。由 (11) 的辅助耦合，给 \(\omega,L,\mathcal F\) 后，\(\mathcal J\) 只揭开被翻的单点簇色。它们是公平独立的，并与全部几何及其余簇色独立。令 \(S=\sum_{i\in\mathcal F}a_iq_i=-\sum_i a_i\mathcal J_i\)。于是

\[
 \begin{split}
 E(Y_R\mid L,\mathcal J)&=S,\\
 E(Y_R^2\mid L,\mathcal J)-E(Y_R^2\mid L,\mathcal F)
                 &=S^2-\sum_{i\in\mathcal F}a_i^2,\\
 E\operatorname{Var}(Y_R^2\mid L,\mathcal J)
      &\ge E\operatorname{Var}(Y_R^2\mid\omega)
                     -2\Big(\sum_i a_i^2\Big)^2
       \ge c_\varphi-O_\varphi(\chi_R^{-2}).                              \tag{16}
 \end{split}
\]

第二行给出的额外解释方差正好是 \(4E\sum_{i<j,\ i,j\in\mathcal F}a_i^2a_j^2\)。而 \((L,\mathcal F)\) 在 (11) 中只从原无色 FK 取得，故其解释方差至多等于揭晓整个 \(\omega\) 的结果。最后一个正数来自两份分离子源在原 FK 簇中的颜色涨落，在所有充分大尺度上成立。这样即使收齐一次更新全格硬位移的符号与幅度，原磁化平方仍有固定剩余误差。[原无色 FK 上的磁化平方方差，式 (2)–(4)](radial-bond-information.md)

同一步的有向边币具有另外一项准确的灵敏度。在齐次无限立方格令 \(T=\tanh k\)，读一层 \(b_e^1\)，置

\[
 \widehat Y=\frac1{6T}\sum_i a_i\sum_{e\ni i}b_e^1,\qquad
       \|\widehat Y-Y_R\|_4+\|\widehat Y^2-Y_R^2\|_2
                                      \le C_\varphi\chi_R^{-1/2}.         \tag{17}
\]

给 \(q\) 后各边独立，且 \(E(b_{ij}^1\mid q)=T(q_i+q_j)/2\)。若 \(\bar a_i=\tfrac16\sum_{j\sim i}a_j\)，预测均值为 \(\sum_i(a_i+\bar a_i)q_i/2\)。光滑离散二阶差给 \(\sum_i|a_i-\bar a_i|\le C_\varphi R/\sqrt{V_R}\)。条件独立有界边的中心四矩至多 \(C_\varphi(\sum_i a_i^2)^2\)，且 \(\sum_i a_i^2=O_\varphi(\chi_R^{-1})\)。这就给出第一项，利用 \(E Y_R^4\le3\) 及 Hölder 得第二项。式 (16) 与 (17) 比较了同一次真实时空步里的两套逐格记录，均容许原 Binder 缺口趋零。

## 两步有向硬位移的全格四点校正

在相继两个真实时间段中，记 \(D=\{i:q_i(-1)\ne q_i(0),\ q_i(0)\ne q_i(1)\}\)，以下 \(q=q(0)\)。在 \(D\) 上可只从有向位移读出端点符号 \(-q_i\)。对任意有限 \(A\)，包括由相邻站点构成的 \(A\)，有

\[
 E\left[
   \frac{{\bf1}_{A\subset D}}{\epsilon^{2|A|}\bar Z_A^2}
     \exp\!\left(2\sum_{e=ij\subset A}J_e q_iq_j\right) f(q^A)
   \right]=\mu_\Lambda(f),                                               \tag{18}
\]

其中 \(q^A\) 只翻转 \(A\)。为证，写 \(r_A=\sqrt{\mu(q^A)/\mu(q)}\)。在一个正步中，要 \(A\) 同时翻号，条件概率为 \(\epsilon^{|A|}R_A(q)\)。对所选层的公平分色 \(\alpha_i\) 积分，跨出 \(A\) 的边给 \(r_A\)，内部边给 \(\exp(-\sum_{e\subset A}J_e q_iq_j)\,E_\alpha\exp(\sum_{e=ij\subset A}J_e\alpha_i\alpha_j q_iq_j)\)。后一个平均恒为 \(\bar Z_A\)。两时段给中片后独立，故 \(R_A^2\) 正好支付 (18) 的局部校正和将 \(q\) 变成 \(q^A\) 的密度比。[原两步在一个无内边点集上的准确抽样，式 (2)–(4)](rotor-double-flip.md)

特别地，给至多四枚任意标记，先把重复的偶次符号配去，令 \(A\) 是余下站点。用 (18) 读出它们的端点乘积，校正里的每个内键积也只读这些端点。这样得到原等时磁矩的无偏估计，允许全部相邻根及重根。对题设的方差一磁化，按四个原源权求和再从三中减去，直接无偏测得全 \(D_R\)。每组至多四标记只需一个有限局部因子。若取四个两两隔着至少一层站点的正磁窗，并在各窗读取 \(L_f=-\epsilon^{-2}\sum_i a_i^f q_i{\bf1}_{i\in D}\)，任一跨窗展开中的不同标记之间均无内边。因此 \(L_f\) 的整个跨窗四累积量精确为这些窗的原同层四累积量，任意许可 \(\epsilon>0\) 均成立。稀疏双翻的未加权频数会影响采样的方差。

对完整磁窗的单次物理读数，写 \(L_R=-\epsilon^{-2}\sum_i a_i q_i{\bf1}_{i\in D}\)。此量还给以实际中片 \(Y_R\) 为目标的界

\[
 \|L_R-Y_R\|_4^4
 \le C\left[\epsilon^{-4}\Big(\sum_i a_i^2\Big)^2
                              +\epsilon^{-6}\sum_i a_i^4\right].          \tag{19}
\]

在每个棋盘色上给定对侧中片 \(\eta\)。同色各点的中片和两侧翻号资料条件独立，令 \(H_i=\sum_{j\sim i}J_{ij}\eta_j\)。残差 \(W_i=-(1+\epsilon^{-2}{\bf1}_{i\in D})q_i\) 此时均值为零，因为 \(E(q_i e^{-2q_iH_i}\mid\eta)=-E(q_i\mid\eta)\)。而 \(P(i\in D\mid\eta)=\epsilon^2\)，故 \(E(W_i^2\mid\eta)=3+\epsilon^{-2}\)，\(E(W_i^4\mid\eta)\le C\epsilon^{-6}\)。对独立中心变量展开四矩后，以三角不等式合回两色，得 (19)。有 \(\sum_i a_i^4=O_\varphi(R^{-3}\chi_R^{-2})\)。若 \(\epsilon^2\chi_R\to\infty\)，也有 \(\epsilon^2R^3\to\infty\)，故 \(\|L_R-Y_R\|_4+\|L_R^2-Y_R^2\|_2\le C_\varphi(\epsilon^2\chi_R)^{-1/2}\)。在同一原磁化平方上，全格一段有向位移由 (16) 留下固定误差，两段的真实有向硬位移则使误差消失。这个时间分辨率结论适用于任意原 Binder 子列。

对 (18) 的完整无偏统计量也可控制重复根和相邻根的抽样噪声。记 \(\widehat m_4\) 为将该式的端点单项式按原 \(a_{i_1}\cdots a_{i_4}\) 求和所得的一次读数。对任意固定 \(b>0\)，原齐次三维无限格满足

\[
 \epsilon^2\chi_R\ge b
   \quad\Longrightarrow\quad
 E\widehat m_4=E Y_R^4,\qquad
 E\widehat m_4^2\le C_{\varphi,b}.                                      \tag{20}
\]

为证，记 (18) 对奇数次标记集 \(A\) 的读数为 \(M_A\)，并令 \(E_K(q)=\sum_{e=ij\subset K}J q_iq_j\)。展开两个四次读数，令 \(A,B\) 分别为其中奇数次出现的点集，\(U=A\cup B\)。再次用 (18) 的包含概率并将 \(q^U\) 换回 \(q\)，得到

\[
 E(M_A M_B)=
 \epsilon^{-2|A\cap B|}
 \frac{\bar Z_U^2}{\bar Z_A^2\bar Z_B^2}
 E_\mu\!\left[q_{A\triangle B}
        \exp\!\left(2(E_A+E_B-E_U)(q)\right)\right].                   \tag{21}
\]

现将这八个标记中相同或最近邻的位置连边。每个分量直径至多七。固定其分划以及每个分量相对其代表位置的位移，只有与尺度无关的有限种可能。配分函数因子有界，指数只含分量内部至多常数条键。将指数逐键展开为常数与键积的和，取系数绝对值。每个所得自旋单项式在一个分量内的奇偶，总等于该分量原标记数 \(m\) 的奇偶。

用原 Ising 偶矩的配对上界。每个二点中的站可改到自己分量的代表位置，代价至多一个统一常数，因为分量内部距离至多七、\(G(i,j)\ge(\tanh J)^7\)，且 GKS 给 \(G(i,k)G(k,j)\le G(i,j)\)。配对边移到代表位置后，所成多重图正以各奇 \(m\) 分量为奇度点。将其边分拆为配对奇度点的路及回路。每条路的二点乘积至多为两端一个二点，回路的乘积至多一。故只须支付奇数标记分量代表之间的一份二点配对。

令 \(n=R^3\)，\(r=|A\cap B|\) 在某个分量内的计数，总有 \(2r\le m\)。该分量的源权连同步长代价至多 \(C(n\chi_R)^{-m/2}\epsilon^{-2r}\)。若 \(m\) 为偶数，单独对其 \(O_\varphi(n)\) 个位置求和后，因 \(\epsilon^{-2}\le\chi_R/b\)，所得至多为常数。若 \(m\) 为奇数，则 \(r\le(m-1)/2\)，其逐位置权至多 \(C_{\varphi,b}(n\chi_R)^{-1/2}\)。每对奇分量的两位置求和，由 \(\sum_{u,v\in\operatorname{supp}(\varphi(\cdot/R))+B_7}G(u,v)\le C_\varphi n\chi_R\) 支付。有限求和即证 (20)。这里 \(B_7\) 是格距七的球，固定倍数窗口的 \(\chi_R\) 可用滑动红外界比较。[原磁场的 Gaussian 配对上界及滑动二点界](https://arxiv.org/abs/1912.07973)

每份读数只需 \(O_\varphi(R^3)\) 次运算。对本次观察的数 \(M_A\) 用通常的矩与累积量分划公式，定义 \(K(i_1,\dots,i_k)\)，在每个分划块内取其奇数次位置集对应的 \(M_A\)。若这 \(k\) 枚标记的重合、最近邻关系图不连通，则 \(K=0\)。确实，分开的两组之间没有内键，(18) 的每份 \(M_A\) 都严格分解成两组各自的数，因此形式联合对数母函数的混合项为零。令 \(c_k=\sum_{i_1,\dots,i_k}a_{i_1}\cdots a_{i_k}K(i_1,\dots,i_k)\)。在 \(k\le4\) 时，给定第一枚标记，只需枚举半径三内的有界个连通标记组，继而计算 \(\widehat m_4=c_1^4+6c_1^2c_2+3c_2^2+4c_1c_3+c_4\)。这个计算只处理当前样本的有限局部数表，不必构造一个以其为矩的正概率律。

因此取 \(N\) 个相互独立的平稳三片实验，只收取两段有向硬位移，\(3-N^{-1}\sum_{j=1}^N\widehat m_{4,j}\) 在任一尺度都对原 \(D_R\) 无偏，均方误差至多 \(C_{\varphi,b}/N\)。它允许 \(\epsilon\) 降到 \(b^{1/2}\chi_R^{-1/2}\)。这给出了以固定绝对精度检验原 Binder 的时间资料及样本数。抽取独立临界初态所需的混合时间仍待估计。

在非均匀四点方格上，对所有中片、所有 \(L\) 与每个翻号包含事件直接枚举原边币，(12) 的最大绝对误差为 \(1.2\times10^{-16}\) 以下。另枚举全部两步双翻事件，(18) 对四点方格每个目标构形的误差低于 \(7\times10^{-17}\)。一个方差一源的原四矩为 \(1.858951427999078\)，双翻读数均值为 \(1.858951427999079\)。在非均匀 \(2\times3\) 格上，(15) 的正分量和与直接四累积量相差 \(3\times10^{-18}\) 以下。
