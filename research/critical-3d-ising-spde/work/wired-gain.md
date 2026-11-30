# 双层随机量子化中远侧开场的激发频率与等待时间

2026-11-30，作者推导。取原临界三维最近邻 Ising 的双层局域 Langevin 扩散。在两块相距 \(\asymp R\) 的区域 \(A,B\) 上使用同位铁磁竖键。先只打开 \(A\) 并达到平衡，再在 \(B\) 打开预定竖键，全程读取 \(A\)。若单层方差归一的 Binder 缺口 \(d\to0\)，两侧都开启的平衡态通常在 \(A\) 有至少 \(c/\sqrt d\) 的竖键重叠激发。仅开 \(A\) 的真实平衡轨迹到达该高度的频率至多为 \(C e^{-c/\sqrt d}/\mathcal T_R\)，其中

\[
                    \mathcal T_R=\chi_R^2/R^3 .
\]

远侧真正开场后，在 \(c\mathcal T_R/\sqrt d\) 的整段时间内，提前看到该激发的概率仍至多 \(e^{-c'/\sqrt d}\)。要使指定时刻在 \(A\) 看到它的概率达到固定正数，至少需 \(c\max(R,\mathcal T_R/\sqrt d)\) 的时间。全耦合平衡下，同一处局部重叠还能保持在该量级达 \(c\mathcal T_R/d\) 时间。这里分别采用已有的有界扩散系数 Langevin 时钟和率一逐点热浴时钟。推导保留原物理竖坐标开关，下面的局域正交投影用于去掉对读数不可见的独立 OU 噪声。

## 在一个源区读出竖键

在 \(p_*<3/2\) 的严格二点记录上工作。取固定镜像对称的光滑非负双峰探针，支撑为两块有正距离的 \(A,B\)（格点集合随 \(R\) 放大），其正平台都有 \(\asymp R^3\) 点。写 \(Y=\sum a_i\sigma_i\)、\(\mu Y^2=1\)、\(d=-\kappa_4(Y)\)，按 \(F_i=(Ga)_i\) 取 \(w_i=a_i/F_i\)。与原题固定正探针的方差及四次缺口比较由有限格平移覆盖给出，故原题高斯化假设也使此处的 \(d\to0\)。下述概率先在足够大的对称自由盒内计算，每个固定 \(R\) 的静态量由自由盒耗尽保留，不要求盒半宽取固定比例。记 \(O_A=\sum_{i\in A}w_i\sigma_i^1\sigma_i^2\)，\(O_B\) 同理。严格记录给 \(w_i\le C/\chi_R\)，在正平台 \(w_i\asymp1/\chi_R\)，所以 \(\sum_{i\in A}w_i^2,\sum_{i\in B}w_i^2\asymp\mathcal T_R^{-1}\)。[原模型竖键、谱隙与实场配分函数 (1)–(4)](vertical-response.md) · [固定探针间的四点比较](separated-deficit.md)

令 \(P\) 为只开 \(A\) 的平衡律，\(Q\) 为两区都开至系数一的平衡律。对某 \(a>0\)，以及每个 \(\eta>0\) 的某 \(h_\eta>0\)，有

\[
              P(e^{a O_A})\le C,\qquad
              Q(O_A\ge 2h_\eta/\sqrt d)\ge 1-\eta                     \tag{1}
\]

于所有充分大的记录。为明确局部读数，令 \(T=W^{1/2}GW^{1/2}\)，其 Perron 特征值为一，其余谱 \(\le1-c\)，\(\operatorname{Tr}T^2\le C\)。单位 Perron 向量在 \(A,B\) 各有一半平方质量，所以两个压缩矩阵的范数均至多 \(1-c/2\)。只开 \(A\) 的配分函数在 \(1+a\) 仍由两独立 Gaussian 的行列式一致上盖，给第一式。在全图只将 \(A\) 的系数降 \(\delta\) 时，控制 Gaussian 行列式的矩阵与 \(T^{1/2}(I-\delta\mathbf1_A)T^{1/2}\) 同非零谱。它是 \(T\) 与压到 \(B\) 的相应矩阵之凸组合，主特征值至多 \(1-c\delta/2\)，其余特征值仍有统一间距。零场 Wick 上界及全耦合配分函数的 \(c d^{-1/4}\) 下界因而给

\[
       Q(e^{-L\sqrt d\,O_A})\le C L^{-1/2},\qquad
       L\ge1,\quad L\sqrt d\le1/2.                                   \tag{2}
\]

固定足够大的 \(L\)，再取 \(h_\eta\) 小，得到 (1)。概率估计同样适用于扩散中的局部读数

\[
 H_A(z)=\sum_{i\in A}w_i
   \tanh((\mathsf L^\mathsf T z)_{i,1})
   \tanh((\mathsf L^\mathsf T z)_{i,2})
       =\mathbb E[O_A\mid z],\qquad
             |\nabla H_A|^2\le C/\mathcal T_R .                        \tag{3}
\]

\(\mathsf L\) 是原图的格点及边矩阵，扩散为 \(dz=(-z+\mathsf L\tanh(\mathsf L^\mathsf Tz))dt+\sqrt2\,dW\)。每行只接有界个自旋且系数有界，给出梯度界。给定 \(z\)，不同格点的自旋对相互独立，因此 \(\mathbb E[(H_A-O_A)^2]\le\sum_Aw_i^2\)；(1)–(2) 的指数矩还可直接由条件 Jensen 传给 \(H_A\)。只在 \(B\) 切换时，(3) 在 \(A\) 的物理坐标和函数保持相同。[原格点局域随机量子化 (1)–(3)](lattice-langevin.md)

## 平稳激发的频率和持续时间

记 \(H=H_A\) 用于扩散，\(H=O_A\) 用于热浴。在 \(P\) 下，所有 \(K\ge2,T\ge0\) 满足

\[
 \mathbb P_P\big(\sup_{0\le t\le T}H(t)\ge K\big)
       \le C(1+T/\mathcal T_R)e^{-a' K}.                              \tag{4}
\]

取在 \(H\le K-1\) 为零、\(H\ge K\) 为一的截断线性函数 \(f\)。由 (1) 有 \(P(f^2)\le C e^{-a'K}\)。扩散的梯度只在该单位带非零，热浴一步改变量至多为 \(2w_i\)，仅在距带多至 \(2\max w_i\) 处有贡献。因此在两个时钟下均有 \(\mathcal E_P(f,f)\le C\mathcal T_R^{-1}e^{-a'K}\)。这也上盖从 \(H\le K-1\) 到 \(H\ge K\) 的平衡 Dirichlet 容量，对应从低集离开、在返回低集前到达高集的平衡反应频率。另有直接的有限时窗证明。平稳可逆轨迹的正向鞅及反向鞅相减，两个生成元积分严格相消，得到 \(2(f(X_t)-f(X_0))\)。鞅在长度 \(T\) 上的二阶矩为 \(2T\mathcal E_P(f,f)\)，最大不等式给 \(\mathbb E\sup_{t\le T}|f(X_t)-f(X_0)|^2\le C T\mathcal E_P(f,f)\)。对逐点热浴可先在有理时刻取该恒等式，再用右连续性；扩散中的截断可用光滑近似。结合初值即得 (4)。在 \(K=h_\eta/\sqrt d\) 时，单侧平衡启动的平均首次到达时间至少为 \(c\mathcal T_R e^{c_\eta/\sqrt d}\)。

在全耦合 \(Q\) 下，对 \(H\) 本身有 \(\mathcal E_Q(H,H)\le C/\mathcal T_R\)。同一最大不等式和 (2) 给，对每个固定 \(\eta>0\) 可取 \(c_\eta,h_\eta>0\) 使

\[
     \mathbb P_Q\big(\inf_{0\le t\le c_\eta\mathcal T_R/d}
                    H(t)\ge h_\eta/\sqrt d\big)\ge1-2\eta .           \tag{5}
\]

这个时间控制的是一个实际源区的局部竖键重叠。对归一化共同磁化也有单侧稀有激发频率的改进。取 \(X=(Y_1+Y_2)/\sqrt2\)，扩散读其条件均值。只开一侧时，正磁化方差有统一上界：在单侧算子范数 \(<1-c/2\) 的条件下，单层二点和几何级数上盖双层二点。具体地，两层独立时的对角分块矩阵为 \(G_0\)，竖边矩阵为非负非对角分块 \(J\)。逐边的 Lebowitz 界给 \(G_t'\le G_t J G_t\) 逐项成立，比较其非负级数解即给 \(G_t\le G_0^{1/2}(I-tG_0^{1/2}JG_0^{1/2})^{-1}G_0^{1/2}\) 逐项。对 \(X\) 的正系数求和得所述方差界。GHS 随之给 \(P(|X|\ge K)\le2e^{-cK^2}\)，条件 Jensen 传给扩散读数。其梯度平方或单点跳幅平方和为 \(O(1/\chi_R)\)。故到达 \(|X|\ge h d^{-1/4}\) 的每单位缓冲带容量至多为 \(C_h\chi_R^{-1}e^{-c_h/\sqrt d}\)。在全耦合稍下方 \(1-\lambda\sqrt d\)，已有共同磁化的矩及正概率下界保证该高度确实出现。[原模型共同磁化 (6)](vertical-response.md)

## 真正开场所付的路径相对熵

从 \(P\) 平衡启动，在时刻零把 \(B\) 的竖键从零开至 \(w_i\)，保持 \(A\) 的耦合，全程观察同一 \(H\)。对率一热浴，两种轨迹使用相同的候选更新时间。在 \(B\) 的格点，一次条件 Bernoulli 抽样的对数外场只改变 \(\pm w_i\)。\((\log 2\cosh v)''\le1\) 使每次相对熵至多 \(Cw_i^2\)。链式法则给前 \(T\) 时间内开场轨迹相对只开 \(A\) 的平稳轨迹的熵至多 \(CT/\mathcal T_R\)。

对 Langevin，照原表示保留每站的两枚自旋自坐标（系数 \(s>1\)）与一枚竖坐标。基线中零竖键的行只是独立 OU 坐标。只在开关位置 \(i\in B\) 写出这三行：

\[
 L_0=\begin{pmatrix}s&0\\0&s\\0&0\end{pmatrix},
 \qquad L_1=\begin{pmatrix}s&0\\0&s\\\sqrt{w_i}&\sqrt{w_i}\end{pmatrix},
 \qquad J_1=L_1^\mathsf T L_1=s^2I+w_i\mathbf1\mathbf1^\mathsf T .
\]

在开场后的真实旧初态上，用等距嵌入 \(U_1=L_1J_1^{-1/2}\) 将三行坐标投到 \(U_1^\mathsf Tz_i\)。其正交补在新动力学中是独立 OU 漂移且不会进入任何局部自旋场，初态相关也不影响其余坐标的轨迹边际。投影后的两行因子为 \(J_1^{1/2}\)；基线用 \(U_0=L_0/s\) 投影，因子为 \(sI\)。两者相差 \(O_s(w_i)\)。**原开关前的平衡初态也可在这一投影精度比较。** 给定从同一 \(P\) 抽出的旧自旋对 \(\sigma_i\)，开关后的投影初值是单位协方差 Gaussian，其均值为 \(U_1^\mathsf T L_0\sigma_i=s^2J_1^{-1/2}\sigma_i\)。对照初值的均值为 \(s\sigma_i\)，两者相差 \(O_s(w_i)\)。给定全部自旋，各坐标块的初始高斯噪声独立，故投影初值的相对熵至多为 \(C_s\sum_Bw_i^2\)。\(A\) 的坐标在两套轨迹中完全相同。

投影后的布朗协方差相同。两套漂移在同一点的平方差至多为 \(C_s\sum_{i\in B} w_i^2(1+|U_1^\mathsf Tz_i|^2)\)，这里按投影后的共同坐标理解右边；横向边只受相邻站点的改变。各坐标都有 \(-z\) 漂移和有界的附加漂移，旧平衡初态的二阶矩一致有界，故每个时刻右边的期望均为 \(O(\mathcal T_R^{-1})\)。固定盒与支撑时漂移差也有确定的有界包络，可以使用 Girsanov。由此，**原**开关路径在这些活跃坐标上的相对熵满足

\[
        {\rm Ent}(\mathbb P_{\rm on}^{[0,T]}\Vert
                   \mathbb P_P^{[0,T]})
              \le C_s(1+T)/\mathcal T_R .                              \tag{6}
\]

这是对原始开关作局部正交投影后的结论，保留 \(A\) 的全部重叠读数。若直接比较刚加入的 \(\sqrt{w_i}\) 竖行本身，会把不可见的 OU 方向也计入路径熵。

同一投影还保住二阶路径似然。令 \(\mathscr L_T\) 为 (6) 中的密度，则
\[
          \log\mathbb E_P\mathscr L_T^2\le C_s(1+T)/\mathcal T_R .     \tag{6a}
\]
为证可保留同律抽取的初始自旋作标记；丢去标记只减小二阶密度矩。在给定标记的 Gaussian 初值上，均值平移似然的平方等于均值平移两倍后的密度再乘 \(e^{|\Delta m|^2}\)，其中 \(|\Delta m|^2\le C_s\sum_Bw_i^2\)。同样，Girsanov 鞅的平方等于两倍漂移差的指数鞅再乘 \(e^{\int_0^T|\Delta b|^2dt/2}\)。所得动力学漂移为 \(2b_{\rm on}-b_{\rm old}=-z+\text{一致有界的局部函数}\)。用相同布朗运动及初始独立高斯噪声，每个坐标均与一条平稳单位 OU 过程 \(U_v(t)\) 相差至多常数，因为初始均值有界且确定核 \(e^{-t}\) 的积分至多为一。各 \(U_v\) 相互独立。于是上式的附加指数只需支付 \(\exp(C_s T\sum_Bw_i^2)\) 及各更改坐标的 \(\mathbb E\exp(C_s w_i^2\int_0^T U_v(t)^2dt)\)。平稳 OU 在此区间的协方差核为 \(e^{-|t-t'|}\)，算子范数至多二，迹为 \(T\)。对充分小 \(a\)，其 Gaussian 行列式给 \(\mathbb E e^{a\int U_v^2}\le e^{CaT}\)。取 \(a=C_sw_i^2=o(1)\) 并相乘即得 (6a)。对逐点热浴，一次 Bernoulli 似然的条件二阶矩至多 \(1+Cw_i^2\)，因为局部场有界、概率有统一的双侧下界。逐次迭代并对各率一 Poisson 时钟取平均即可得到同一估计。

对事件 \(E\)，熵的数据处理给 \(\mathbb P_{\rm on}(E)\log(1/\mathbb P_P(E))\le {\rm Ent}+\log2\)。由于单侧平稳律在**每个指定时刻**有 \(\mathbb P_P(H\ge h_\eta/\sqrt d)\le Ce^{-c_\eta/\sqrt d}\)，两个时钟都得到

\[
 \mathbb P_{\rm on}(H(T)\ge h_\eta/\sqrt d)
              \le C_\eta\sqrt d\,[1+(1+T)/\mathcal T_R].              \tag{7}
\]

进一步，(6a) 及路径 Cauchy–Schwarz 可直接作用于 (4) 的首次到达事件：
\[
 \mathbb P_{\rm on}\!\left(\sup_{t\le T}H(t)\ge h_\eta/\sqrt d\right)
  \le C(1+T/\mathcal T_R)^{1/2}
           \exp\{C_s(1+T)/\mathcal T_R-c_\eta/\sqrt d\}.              \tag{7a}
\]
因此对足够小而固定的 \(c'_\eta\)，在 \(T\le c'_\eta\mathcal T_R/\sqrt d\) 内发生该激发的概率至多为 \(\exp[-c''_\eta/\sqrt d]\)。这里严格记录有 \(\chi_R^2/R^3\to\infty\)。

两个源相隔 \(cR\)，还可用同一局部噪声耦合开关与基线。在热浴中，任何影响必须有顺次更新的最近邻路径从 \(B\) 抵达 \(A\)。从 \(O(R^3)\) 个可能起点计数，在 \(T\le c_0R\) 内其概率至多 \(CR^3\sum_{k\ge cR}(C T)^k/k!\le Ce^{-c'R}\)。对扩散可直接用原来的未投影坐标及完全相同的原始初值、布朗运动。每一行的漂移只读有限距离、统一 Lipschitz；两套漂移在相同状态下的差只支撑在 \(B\) 的固定邻域且一致有界（双曲正切有界）。两轨迹之差满足的积分不等式用距 \(B\) 的指数权求上确界，得到在 \(A\) 的每行差至多 \(C e^{-cR+C'T}\)。对 (3) 求和，至多 \(C R^3e^{-cR+C'T}\)，所以在 \(T\le c_0R\) 的任何指定时刻，(1) 的低激发概率仍与只开 \(A\) 时一致至指数小的阈值误差。结合 (7) 与 (1) 的平衡高分位数，得到开场后的下界 \(c\max(R,\mathcal T_R/\sqrt d)\)。

## 共同磁化建立所需的时间

在 \(1-\lambda\sqrt d=\gamma_\lambda\) 处取同一个开关：先只开 \(A\) 至 \(\gamma_\lambda\)，再将 \(B\) 从零开至 \(\gamma_\lambda\)，\(\lambda>0\) 固定。本次读取整个双峰上的共同磁化。在目标平衡态，有 \(p_\lambda,h_\lambda>0\) 使 \(\Pr(|X|\ge 2h_\lambda d^{-1/4})\ge p_\lambda\)。从只有 \(A\) 的平衡态启动，若在 \(T\) 时已达到 \(\Pr(|X(T)|\ge h_\lambda d^{-1/4})\ge p_\lambda/2\)，则两个物理时钟均满足

\[
                    T\ \ge\
        c_\lambda\frac{\chi_R}{\sqrt d\log(e/d)} .                    \tag{8}
\]

热浴直接用 \(X=(Y_1+Y_2)/\sqrt2\)。扩散取目标活跃坐标的线性自旋读数 \(C\)。在每站的两个自坐标和竖坐标中使用上文的局域等距映射，记目标 \(J_i=s^2I+\gamma_\lambda w_i\mathbf1\mathbf1^\mathsf T\)。在投影后的两坐标上取向量 \(v_i=J_i^{-1/2}a_i\mathbf1/\sqrt2\)，并令 \(C\) 为这些线性读数之和。目标平衡时 \(C=X+N\)，其中 \(N\) 是独立 Gaussian、方差 \(\sum_i|v_i|^2\le C_s/\chi_R\)，故略调 \(h_\lambda\) 即有同一正概率。旧投影初态下，给定自旋的 \(C\) 均值仍为正系数的共同磁化，只在 \(B\) 将 \(a_i\) 乘以 \(s^2/(s^2+2\gamma_\lambda w_i)\le1\)。前述单侧二点上界给 \(\mathbb E_\mathrm{old}|C|\le C_\lambda\)；热浴的初值也有此界。

旧自旋平衡相对目标平衡的熵为
\[
 \log\!\left({Z_{\rm full}(\gamma_\lambda)}/{Z_A(\gamma_\lambda)}\right)
        -\gamma_\lambda \mathbb E_{\rm old}O_B
       \le C_\lambda+\tfrac14\log(1/d).
\]
这里用 \(Z_{\rm full}(\gamma_\lambda)\le C_\lambda d^{-1/4}\)、\(Z_A\ge1\) 和 GKS。对旧扩散初值在目标活跃坐标上的律，条件高斯均值 \(s^2 J_i^{-1/2}\sigma_i\) 与目标平衡初值 \(J_i^{1/2}\sigma_i\) 相差 \(O_s(w_i)\) 于 \(B\)，在 \(A\) 完全相同。保留自旋标记再丢去给额外熵至多 \(C_s/\mathcal T_R\)。两种初值相对目标平衡的总熵因此均至多 \(C_\lambda\log(e/d)\)。

取 \(K=h_\lambda d^{-1/4}\)，截断 \(f=\min(1,|C|/K)\)（热浴用 \(X\)）。它的梯度平方、或按更新率求和的跳幅平方，都逐状态至多 \(C/(\chi_R K^2)\)。在开关后的目标生成元下，设 \(I_t\) 为相对目标平衡的熵耗散，则 \(\int_0^T I_t\,dt\) 至多为初始熵。扩散由分部积分与 Schwarz 给 \(|\partial_t\mathbb E f|^2\le C I_t/(\chi_R K^2)\)。热浴在每条跳边对两端的密度 \(a,b>0\) 用 \((a-b)^2\le(a+b)(a-b)(\log a-\log b)/2\)，再在边测度下取 Schwarz，得到同一式。时间再取 Schwarz，故
\[
 \mathbb E f(T)\le C_\lambda/K+
        C_\lambda\sqrt{T\log(e/d)/(\chi_R K^2)} .
\]
到达所述正分位数即给 (8)。这个下界针对从单侧原平衡真正建立双层共同磁化；所用时间和此前目标平衡自相关的 \(\chi_R/\sqrt d\) 时窗相差一个 \(\log(e/d)\) 因子。[目标平衡的共同磁化与原扩散能量](vertical-response.md)

一个可量化的弱 Coulomb 情形是 \(S_{2^n}=\chi_{2^n}/2^{2n}\asymp n^{-\alpha}\)，其中 \(\alpha>0\)。这时对数尺度的相对四点尾和给 \(\sum_{j=n}^{2n}d_j\le C\)，因而至少半数 \(j\in[n,2n]\) 有 \(d_j\le C'/n\)。这里 \(d_j\) 可取本文双峰探针的缺口。所需的谱与行和输入在这些层成立：由 \(S_{2^j}\asymp j^{-\alpha}\)、MMS 和固定大倍数的易感率环差得到壳上 \(G\asymp S_{2^j}/2^j\)，全部内区按壳有 \(G(z)\le C(S_{2^j}/2^j)[2^j/(1+|z|)]^{p'}\)，任取固定 \(1<p'<3/2\) 即可用幂差吸收两层编号的多项式比。于是沿这些实际层，\(R=2^j\)，(7a) 的时间至少为 \(cR j^{1/2-2\alpha}\)，而 (8) 给
\[
          T_{\rm common}\ge
              c_\lambda R^2\frac{j^{1/2-\alpha}}{\log(2+j)} .
\]
若 \(0<\alpha<1/2\)，在每个充分大的 \([n,2n]\) 窗的正比例层上，普通扩散时间 \(R^2\) 仍不足以建立目标共同磁化。静态红外界给某个正的对数幂，尚未确定原模型具有这段指定形状。[易感率记录与相对四点尾和](coulomb-rate.md) · [相对尾和的原模型推导](quartic-window.md)

这些频率、持续时间与开关时间都允许 \(d\to0\)。若要据它们完成非高斯子列，仍需在原模型同一时钟上证明远侧激发的发生比 (7) 所容许的更快，或在全耦合平衡态排除 (5) 所需的长时间重叠。
