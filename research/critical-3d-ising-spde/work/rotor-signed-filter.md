# 正负翻转滤波的热位移与原速率的演化

2026-11-30，作者推导。沿无漂移旋子的硬条件翻转率，可把原自由 Ising 磁场作一族可逆的局部翻转滤波。全格同时采用任意充分小的正、负参数，均可对读出的每一个磁偶矩作纯铁磁温度夹逼。在原精确临界点，参数的两侧分别有指数衰减与长程有序。负侧也有正概率的原格边图。整个滤波族的硬自旋率满足一条闭合的演化方程。

## 同一概率曲线的两个读数

在有限自由立方格取零场 \(\psi(q)=\sqrt{\mu_J(q)}\)。设 \(F_i f(q)=f(q^i)\) 为翻号算子，\(\mathcal X=\sum_i F_i\)，\(a=\tanh s\)。滤波后的硬自旋概率定义为
\[
 \mu_s(q)=\psi_s(q)^2,\qquad
 \psi_s=\frac{e^{s\mathcal X}\psi}{\|e^{s\mathcal X}\psi\|_2}.
 \tag{1}
\]
每个有限 \(s\) 都使此制备归一，并可通过单站正算子 \(I+aF_i\)（整体常数省略）逐站实施。由[半温奇偶分布](rotor-flip-source.md)，\(\psi_s\) 的酉 Walsh 振幅在其支撑上仍为正，所读奇偶位的概率恰为 \(\nu_0\) 乘 \(\exp[2s\sum_i(-1)^{1_{i\in S}}]\) 再归一。\(s>0\) 时，在[活动加权的真实路径](rotor-activity-bilayer.md)中，\(\mu_s\) 是总时长 \(2s\) 的中时刻律，来自独立率一转移核的半群乘法。下文的负参数用 (1) 定义。

为同时处理两端，令 \(\gamma=\tanh(2s)\)，\(K_\gamma=\prod_i(I+\gamma F_i)\)。对任一实 \(|\gamma|<1\)，\(\langle\psi,K_\gamma\psi\rangle>0\)。在通常的 \(\mu_J\) 下翻一组 \(A\)，平方根密度比为 \(r_A(q)=\prod_{ij\in\partial A}e^{-J q_iq_j}\)。有
\[
 \langle\psi,K_\gamma\psi\rangle
       =\sum_A\gamma^{|A|}\mu_J(r_A)
       =E_{\phi_J}H_\gamma(\omega),\quad
 H_\gamma(\omega)=\sum_{\substack{A\subset\Lambda\\\omega\cap\partial A=\varnothing}}
                         \gamma^{|A|} e^{J|\partial A|}.
 \tag{2}
\]
证明在 \(\mu_Jr_A\) 中将剩余边写成 \(e^{-J}[1+(e^{2J}-1){\bf1}_{q_i=q_j}]\)，因切去的边少一个 \(e^{-J}\) 而产生 (2) 的割面积因子。对每个允许的 \(A,\omega\)，给 \(\omega\) 的每个连通分量独立公平符号即可计算全部同层磁矩。

## 负参数的正边图与整星比较

对任意固定的 \(0<J_1\le J\le J_2<\infty\)，存在与体积无关的 \(\epsilon>0\)，使每个实 \(|\gamma|<\epsilon\) 下对每份 \(\omega\) 均有 \(H_\gamma(\omega)>0\)。故可将 (2) 的 FK 权按 \(H_\gamma\) 正地重加权，记为 \(\phi_{J,\gamma}\)。存在 \(0<c<C\)（同样与体积无关），使
\[
 \begin{array}{lll}
 0<\gamma<\epsilon:&
 \phi_{J-C\gamma}\preceq\phi_{J,\gamma}\preceq\phi_{J-c\gamma},\\[2mm]
 -\epsilon<\gamma<0:&
 \phi_{J+c|\gamma|}\preceq\phi_{J,\gamma}\preceq\phi_{J+C|\gamma|}.
 \end{array}                                                            \tag{3}
\]
参数区间可缩小使所有比较温度为正。这里的随机支配对全部边的递增事件成立。

给出局部展开的界。将 \(A\) 分成在原格最近邻相连的点集 \(U\)，不同分量距离至少二。每一分量的权为 \(z_U=\gamma^{|U|}e^{J|\partial U|}{\bf1}_{\{\omega\cap\partial U=\varnothing\}}\)，绝对值至多 \((|\gamma|e^{6J_2})^{|U|}\)。对限制所有聚合物在 \(B\) 内的配分函数 \(Z(B)\)，按是否覆盖 \(x\in B\) 展开。覆盖项为 \(\sum_{U\ni x}z_U Z(B\setminus[U\cup N(U)])\)。若较小集上删一站的配分比及其倒数至多二，每一项除以 \(Z(B\setminus x)\) 的绝对值至多 \(|z_U|2^{7|U|}\)。含一站的 \(m\) 点连通集至多 \(6^{2(m-1)}\) 个，由生成树深度遍历得到。选择固定小圆盘使总和至多 \(C_0|\gamma|\le1/2\)。从空集归纳即对复 \(\gamma\) 一致有
\[
         |Z(B)/Z(B\setminus x)-1|\le C_0|\gamma|.
 \tag{4}
\]
该界允许各聚合物活动随 \(U,\omega\) 任意变号或置零。对实参数配分比从一连续变动且不为零，故为正。若两种活动只在碰到某个 \(m\) 点集的聚合物上相异，先删除这 \(m\) 个点，剩余配分函数一致。因此它们的对数差解析于同一固定圆盘，绝对值至多 \(C m|\gamma|\)。对固定一颗星改变 \(\omega\)，只需去掉中心及邻点。Cauchy 余项使其对数差在扣去一次项后统一为 \(O(\gamma^2)\)。这用的是有限体积硬核聚合物的删点递推。[抽象聚合物展开的原始文献](https://doi.org/10.1007/BF01211762)

在一颗星的所有外边给定后，取普通 \(J\) 的 FK 星条件律 \(\pi_\xi\)。\(\log H_\gamma\) 随星内构形变化的一次项为 \(\gamma K\)，其中 \(K\) 是中心及其邻点内真孤点 \(i\) 的 \(e^{J\deg i}\) 总和；外边固定后可再减去一常数。故对星上的真递增事件 \(E\)（非空且不含全闭态），
\[
  P_\gamma(E\mid\xi)=
    \pi_\xi(E)+\gamma\operatorname{Cov}_{\pi_\xi}({\bf1}_E,K)
                          +O(\pi_\xi(E)\gamma^2).
\]
\(K\) 的每一项都是递减函数，由普通 FK 的 FKG，全部协方差均非正。中心一项恰为 \(-e^{J\deg i}\pi_\xi(E)\pi_\xi(\text{全闭})\)。于是一次变化除以 \(\pi_\xi(E)\) 后夹在两个严格负的体积一致常数之间。另一方面普通 FK 星内的 \(\partial_J\log\pi_\xi(E)\) 夹在两个严格正的常数之间。对边赔率取对数导数后，这是开边数与事件的归一协方差；至少有一条边可使事件从假变真，概率为正，其余 FKG 项非负。也可逐边条件于其余边，所取边的条件开率随环境递增，用条件方差分解直接保留下该枢轴项。边数至多六，外部只留下有限种边界连通划分，\(J\) 在给定紧区间。比较这些导数和统一余项，再于同一棋盘色的整星作热浴耦合，得到 (3)。只在普通 FK 一侧使用外部边界单调性。

## 同层、跨层及滤波中点的真磁矩

对给定 \(\gamma\)，把 (3) 中靠左、靠右的原温度分别记为 \(J_{\rm lo},J_{\rm hi}\)。写 \(q_E=\prod_{x\in E}q_x\)。先看归一的跨端插入量
\[
 B(E,F)=\frac{\langle q_E\psi,K_\gamma q_F\psi\rangle}
                   {\langle\psi,K_\gamma\psi\rangle}.
\]
在给定 \(\omega\) 后，须每个分量都含偶数枚 \(E\triangle F\) 标记，再将包含 \(F\) 标记奇数枚的每个聚合物 \(U\) 的活动乘以 \(-1\)。因此其条件权为这一 FK 偶性事件的指示，乘改动后的聚合物配分比。由 (4) 该比在 \(e^{\pm C|F||\gamma|}\) 内且严格为正。FK 偶性事件递增，故 \(B(E,F)\) 上下受相同常数因子乘 \(\mu_{J_{\rm hi}},\mu_{J_{\rm lo}}\) 的 \(q_{E\triangle F}\) 矩夹住。特别当 \(E=\{x\},F=\{y\}\)，在两点已连接的记录上覆盖 \(y\) 的聚合物必须含完整连接分量，体积至少为 \(1+\operatorname{dist}(x,y)\)。沿 (4) 前的级数从这个体积起求和，故跨端磁相关和只按 \(\phi_{J,\gamma}\) 测 \(x\leftrightarrow y\) 的相对误差至多 \(C(C_1|\gamma|)^{1+\operatorname{dist}(x,y)}\)。

对实际滤波硬自旋 (1) 另有直接计算。单站 \(q_i\) 与 \(F_i\) 反对易，
\[
    (I+aF_i)q_i(I+aF_i)=(1-a^2)q_i .
\]
不含标记时 \((I+aF_i)^2=(1+a^2)(I+\gamma F_i)\)。因此原磁矩 \(\mu_s(q_T)\) 等于 \([(1-a^2)/(1+a^2)]^{|T|}\)，乘 FK 偶性事件在 \(\phi_{J,\gamma}\) 下的平均，其中还要乘一个聚合物配分比，要求聚合物完全避开 \(T\)。(4) 同样给这个比 \(e^{\pm C|T||\gamma|}\) 的正界。对任意 \(Y=\sum_i a_i' q_i,\ a_i'\ge0\) 及 \(k\ge1\)，逐项求和就有
\[
 e^{-C k|\gamma|}\mu_{J_{\rm lo}}(Y^{2k})
       \le\mu_s(Y^{2k})
       \le e^{C k|\gamma|}\mu_{J_{\rm hi}}(Y^{2k}).                    \tag{5}
\]
同一夹界适用于 \(\langle Y^k\psi,K_\gamma Y^k\psi\rangle/\langle\psi,K_\gamma\psi\rangle\)。所用状态 \(Y^k\psi\) 的完整奇偶报告有[原电流的正抽样](rotor-flip-source.md)。于是 (5) 也控制仅按原两种奇偶记录的位总数作正指数加权后，它们的配分比。

取 \(J=\beta_c\)。每个固定充分小的 \(s>0\)，滤波后真实磁二点是指数衰减的；\(s<0\) 的一侧，在穷竭极限上则有一致正的长距二点下界。对题面正探针，前一侧的方差至多 \(C_s/\chi_R\)，后一侧至少为 \(c_s R^3/\chi_R\)，并且 (5) 覆盖相应每一固定阶偶磁矩。选择收敛的局部有限体积子列即可得到这些结论，不需要先对整族有效作用证明唯一性。棋盘上只测一色时，较大的参数范围可由独立星条件律直接处理。[棋盘横向测量与真实热浴](rotor-flip-information.md)

## 活动率自身的热方程

对于足够小的 \(|s|\)，(1) 的每个硬构形振幅都严格为正。确实它相对 \(\psi(q)\) 的未归一比为 \(\sum_A a^{|A|}r_A(q)\) 乘一个与 \(q\) 无关的因子。同样按连通集分解，\(|r_U(q)|\le e^{6J_2|U|}\)，(4) 给正性。令 \(r_i^s(q)=\psi_s(q^i)/\psi_s(q)\)、\(V_s(q)=\sum_i r_i^s(q)\)，以这些正速率翻转的生成元记 \(L_s\)。改变 \(q_i\) 在聚合物权中只影响割边经过该站的聚合物，可用 (4) 删除中心及邻点得到 \(r_i^s/r_i=e^{O(|s|)}\)，故该动力可逆且有体积一致的速率上下界。速率可以含远处的硬自旋。

沿这条曲线，有有限图的准确关系
\[
 \partial_s\log\mu_s(q)=2[V_s(q)-\mu_s V_s],\qquad
 \partial_s V_s=L_s V_s,\qquad
 \partial_s\mu_s V_s=2\operatorname{Var}_{\mu_s}V_s .                  \tag{6}
\]
第一式直接对归一振幅使用 \(\partial_s e^{s\mathcal X}=\mathcal X e^{s\mathcal X}\)。作单次翻号的差得 \(\partial_s\log r_i^s=V_s(q^i)-V_s(q)\)，乘回并求和给第二式。再用 \(L_s\) 的平衡律得到第三式。在 \(s=0\)，\(\partial_s\mu_s(Y^2)=2\operatorname{Cov}_\mu(Y^2,\sum_i r_i)\)，等于 \(-2\sum_i(E r_i)(\ell_i-\mu_{\{i\}}Y_{\{i\}}^2)\)，其幅度与原热导数同阶，见[割边与热导数的比较 (6)](rotor-activity-bilayer.md)。同一磁化的二阶零场导数及其四点可沿 (6) 直接查询。加权两侧的磁序已经确定；原临界 \(s=0\) 的归一四阶缺口是否保有固定正值，仍须控制滤波强度随 \(R\) 收缩时的响应。
