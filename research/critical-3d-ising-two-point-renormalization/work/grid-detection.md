# 稀疏自旋名单的对数似然与磁场

从临界零场三维最近邻 Ising 的同一份构形取有限个不同站的自旋，真实名单律记作 \(P\)，同样多个独立公平符号的律记作 \(U\)。写 \(G_{ij}=E_P[\sigma_i\sigma_j]\)，
\[
 A_{ij}=\mathbf1_{i\ne j}G_{ij},\qquad
 \Delta=\max_i\sum_j A_{ij},\qquad J=\sum_{i<j}A_{ij}^2,\qquad
 T=\sum_{i<j}A_{ij}\sigma_i\sigma_j .
\]
若 \(\Delta\to0,\ J\to v\in(0,\infty)\)，则整个原名单有
\[
 \left\|\frac{dP}{dU}-e^{T-J/2}\right\|_{L^2(U)}\longrightarrow0,
 \qquad
 \log\frac{dP}{dU}\ \Longrightarrow\
 \begin{cases}N(-v/2,v)&\text{在 }U\text{ 下},\\
               N(v/2,v)&\text{在 }P\text{ 下}.
 \end{cases}                                                              \tag{1}
\]
于是 \(\|P-U\|_{\rm TV}\to2\Phi(\sqrt v/2)-1\)。当 \(J\to0,\ \Delta\to0\) 时总变差趋零；
当 \(J/(1+\Delta)^2\to\infty\) 时总变差趋一。这里 \(J\) 直接由所选原格点对的平方相关给出，可用于任意几何的有限名单。

## 从真实 Walsh 系数得到似然

在 \(U\) 的 Walsh 基中，\(dP/dU\) 的 \(S\) 项系数为 \(\mu_S=E_P\prod_{i\in S}\sigma_i\)；
奇数项为零。对偶数 \(S\)，令 \(h_S\) 为 \(S\) 上所有完美匹配的权 \(w(M)=\prod_{\{i,j\}\in M}A_{ij}\) 的和。由 GKS 的乘积下界与[零场偶矩的配对上界](root-intersection.md)，
\(\max_M w(M)\le\mu_S\le h_S\)，故
\[
 (h_S-\mu_S)^2\le h_S^2-\sum_M w(M)^2 .
\]
取 \(h_\varnothing=\mu_\varnothing=1\)。记 \(W_A(\sigma)=\sum_S h_S\prod_{i\in S}\sigma_i\)。
[复高斯单项式正交](axial-trace.md)给 \(\sum_S h_S^2\le\det(I-A^2)^{-1/2}
=\exp[J+O(J\Delta^2)]\) 于 \(\Delta\le1/2\)。确切地，\(h_S=[z_S]\exp(z^\top A z/2)\)，对独立标准复高斯的模平方积分即给此上界。

另一方面，\(\sum_{M\ {\rm 匹配}}\prod_{e\in M} A_e^2=e^J[1-O(J\Delta^2)]\)：
在各边上独立取均值 \(A_e^2\) 的 Poisson 个数，其总数构成没有重复和公共顶点的匹配的概率恰为左边乘 \(e^{-J}\)。碰撞对数的期望至多
\(C\sum_i(\sum_j A_{ij}^2)^2\le C J\Delta^2\)。两界相减，得
\(\|dP/dU-W_A\|_2=o(1)\) 于 \(J=O(1),\Delta\to0\)。

令 \(t_e=\tanh A_e\)，并以这些边权构成 \(W_t\)。由于 \(t_e=A_e[1+O(\Delta^2)]\)，
同样的推导给 \(\|W_t\|_2^2=e^J+o(1)\)。各 Walsh 系数非负且逐项 \(W_A\) 的系数较大，故
\(\|W_A-W_t\|_2^2\le\|W_A\|_2^2-\|W_t\|_2^2=o(1)\)。
对 \(T\) 的真实指数作恒等展开
\[
 Q_t=\frac{e^T}{\prod_e\cosh A_e}=\prod_{\{i,j\}}(1+t_{ij}\sigma_i\sigma_j).
\]
\(W_t\) 的各匹配逐项包含在此乘积中。记 \(u_e=2t_e/(1+t_e^2)\)。
则
\[
 E_U Q_t^2=\prod_e(1+t_e^2)\sum_{F:\,\partial F=\varnothing}\prod_{e\in F}u_e
           =e^J[1+o(1)].
\]
其中乘积为 \(\exp[J+O(J\Delta^2)]\)。对非空偶子图取一份确定的互不重边简单圈分解，
允许任意简单圈集合只会抬高总和。其上界是 \(\exp(\sum_C\prod_{e\in C}u_e)\)，而每个简单圈至少长三，故指数至多
\(\sum_{k\ge3}\operatorname{Tr}[(2A)^k]/(2k)=O(J\Delta)\)，使用 \(\|A\|\le\Delta\)。
逐 Walsh 系数的包含再给 \(\|Q_t-W_t\|_2=o(1)\)。最后
\(\sum\log\cosh A_e=J/2+O(J\Delta^2)\)，得到 (1) 的 \(L^2\) 结论。

在硬币律下按序揭示站点，\(T\) 的鞅增量是 \(\sigma_i\sum_{j<i}A_{ij}\sigma_j\)，绝对值至多 \(\Delta\)。其可预测二次变差均值为 \(J\)，方差至多
\(2\|A_<^\top A_<\|_{\rm HS}^2\le 2\Delta^2 J\)，其中 \(A_<\) 为严格下三角部，行、列和均至多 \(\Delta\)。鞅中心极限定理给 \(T\Rightarrow N(0,v)\)。指数极限严格为正，(1) 的 \(L^2\) 相依关系允许取对数并给似然比一致可积；按似然比倾斜得到 \(P\) 下的极限与总变差公式。\(J\to0\) 时亦由上述平方范数估计得到总变差趋零。对大 \(J\) 分支则无需展开似然：\(E_U T=0,\operatorname{Var}_U T=J,\ E_P T=J\)。Lebowitz 四点界给
\[
 \operatorname{Var}_P T\le\tfrac12\operatorname{Tr}[A(I+A)A(I+A)]
                         \le J(1+\Delta)^2 .
\]
在 \(T=J/2\) 处作一次判决，两边的错误概率由 Chebyshev 同时趋零。

## 端点处两种可分辨尺度

取[确定性三维网格](axial-trace.md)中的 \(m i,\ i\in\{0,\ldots,\ell-1\}^3,\ \ell=\lfloor R/m\rfloor\)，
\(H_R=\sum_{Q_R}G,\ \rho=H_R/m^3\)，\(q(r)=G(\lfloor r\rfloor e_1)\)。原格平面删键及 MMS 给 \(G(z)\asymp q(|z|),\ H_R\asymp R^3q(R)\)，并有 \(\Delta\le C\rho\)。
令 \(p_*=3/2,\ u=\log R,\ a(u)=e^{3u/2}q(e^u)\)。
轴向下指数及[原格全半径边际增益](../../critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)给 \(\log a(u)=o(u)\)，且 \(a(u)\to\infty\)。
对任一固定 \(0<\rho_0<\infty\)，在 \(m\sim(H_R/\rho_0)^{1/3}\) 上有
\[
 \|P-U\|_{\rm TV}\longrightarrow1
 \quad\text{在一个按 }dR/R\text{ 密度为一的半径集上}.                    \tag{2}
\]
可取同一集合用于每个固定 \(\rho_0>0\)。

为看清来自哪些点对，若 \(m\le R^{3/5}/10\)，按相对位移计数得到
\[
 J\ \ge\ c\,\rho^2\,\frac{\displaystyle\int_{3u/5}^{u-\log 8} a(v)^2dv}
                              {a(u)^2}.                                  \tag{3}
\]
确实，选 \(R^{3/5}\le r\le R/8\) 的倍径壳。其可用网格位移数至少 \(c(r/m)^3\)，每个位移可作至少 \(c\ell^3\) 对，壳内 \(G\asymp q(r)\)；与连续积分的末个截断壳用相邻完整壳的固定倍径比较吸收。将
\(J\gtrsim R^3m^{-6}\int r^2q(r)^2dr\) 及 \(H_R\asymp R^3q(R)\) 合并即得。上界另有
\(J\le C R^3B_R/m^6,\ B_R=\sum_{Q_R}G^2\)，由原格点在各稀疏位移附近放互不相交的小盒得到。

(3) 中的商按 \(u\) 的自然密度趋无穷。取任意大 \(U\) 及 \(U\le u\le6U/5\)，写 \(h(u)=\int_{3U/4}^u a(v)^2dv\)。分母归一的 \(a(u)^2/h(u)\) 在该区间的积分为
\(\log h(6U/5)-\log h(U)=o(U)\)，因 \(\log a(v)=o(v)\) 在固定比例区间内给一致的上下盖。
又 \(3u/5\le3U/4\)，末端长 \(\log8\) 的一段积分至多 \(C a(u)^2\)，由固定倍径上下界。
因此每个固定 \(K\) 的商小于 \(K\) 的尺度，在该窗仅占 \(o(U)\)。按倍率 \(6/5\) 拼接并对阈值作对角选取，得到所述密度一集合。固定正强度使 \(\log m/u\to1/2\)，于是 (3) 与大 \(J\) 判决给 (2)。

在**同一密度一集合的每个充分大半径**，对每个目标 \(v\in(0,\infty)\)，还可确定性选整数 \(m=m(R,v)\)，使 \(J\to v,\ \rho\to0\)。从 \(m_0=\lceil H_R^{1/3}\rceil\) 起按整数网距递增，至 \(m_1=\lceil R^{11/20}\rceil\) 为止，取首次 \(J(m)\le v\)。
起点由 (3) 趋无穷；终点由 \(B_R=R^{o(1)}\) 与上界 \(CR^3B_R/m_1^6=o(1)\)。
全区间相邻网距满足 \(J(m+1)/J(m)=1+o(1)\)，误差一致。具体地，由原格离点一次差分
\(|G(z+w)-G(z)|\le C |w|\,H_{|z|}/|z|^4\)（\(|w|\le c|z|\)）及 \(G(z)\asymp H_{|z|}/|z|^3\)，同一非零位移索引 \(k\) 的两点只付相对 \(O(1/m)\)。
格盒边长改变的点数比例为 \(O(1/m+1/\ell)\)。有限格盒的最大非对角行平方和与平均行平方和可比：内部半盒贡献所有 \(|k|_\infty\le\ell/4\) 的位移，至 \(\ell\) 的其余项由 \(\ell/8\le|k|_\infty\le\ell/4\) 的壳和固定倍径比较吸收。因此删去这些边点亦只付上述比例。首次穿越给 \(J\to v\)；对每个固定 \(C\)，整个 \([m_0,Cm_0]\) 内的 (3) 下界仍发散，故 \(m/m_0\to\infty\)。取目标 \(J\) 缓慢趋无穷亦可得到 \(\rho\to0,\ J\to\infty\)：例如在该集合取目标为 (3) 中积分商的平方根，即使 \(m\) 只放大固定倍数，(3) 仍高于此目标。
所以稀疏宏观场的白噪声极限可与任意严格介于零、一的最优总变差同时出现，亦可与总变差趋一同时出现。

## 检测统计量、白噪声和完整磁场

在 (1) 的网格上，硬币下的任何有限组线性观测
\(Y_R(f)=\ell^{-3/2}\sum_i f(i/\ell)\sigma_i\) 与 \(T\) 一起满足联合鞅中心极限定理。确切地，对权 \(c_i=f(i/\ell)/\ell^{3/2}\)，交叉可预测括号为
\(\sum_i c_i\sum_{j<i}A_{ij}\sigma_j\)，其二阶矩至多 \(\Delta^2\|c\|_2^2\)。各线性括号是普通 Riemann 和，故极限是相互独立的白噪声与 \(N(0,v)\)；改到 \(P\) 的测度只平移后二次统计量。特别地，在原模型中 \(Y_R\) 与 \(\log(dP/dU)\) 联合趋于独立的白噪声、\(N(v/2,v)\)。

再记 \(M_R(g)=(R^3H_R)^{-1/2}\sum_x g(x/R)\sigma_x\)。只要 \(\rho\to0\)，对任何固定有限组紧支宏观窗和有界 Lipschitz 函数 \(\Psi\)，有
\[
 \operatorname{Var}_P\!\left(E[\Psi(\boldsymbol M_R)\mid \sigma_{\rm grid}]\right)
 \le C_{\Psi,\boldsymbol g}\rho .
\]
按点揭示名单，用[任意符号历史下的单点影响比较](observed-spin-line.md)，同一网格站使下一步的条件期望半差至多
\((R^3H_R)^{-1/2}\sum_x\|\boldsymbol g(x/R)\|G(x-mi)\le C\sqrt{H_R/R^3}\)。
将条件方差在 \(\ell^3\) 步求和即得。此结论对任何 \(J\) 成立。沿磁场的任意弱极限，(1) 的对数似然、稀疏线性白噪声及完整临界磁场三者因此相互独立；即使名单的总变差趋一，其与宏观磁场的有界 Lipschitz 相关仍消失。端点在这些密度一尺度上产生可调的统计实验，实际空间指数和固定振幅尚未选出。

## 两个真实稀疏方块的固定振幅读数

以下实验沿全部大整数 \(R\) 使用同一确定设计。取两枚相同的三维格块，一枚中心在原点附近，另一枚平移 \(Re_1\)；各块边长 \(r\asymp R^{7/8}\)，其中稀疏放置 \(n=k^3\) 枚原自旋，\(k=\lfloor R^{1/24}\rfloor\)，每边 \(k\) 枚，间距 \(\asymp r/k\)。
记两块真实联合律为 \(P_{12}\)，各自真实边际为 \(P_1,P_2\)。有无条件渐近
\[
 \|P_{12}-P_1\otimes P_2\|_{\rm TV}\sim\frac{n q(R)}{\pi},\qquad
 E_{P_{12}}[\operatorname{sgn}S_1\operatorname{sgn}S_2]
             \sim \frac{2nq(R)}{\pi},                                   \tag{4}
\]
其中 \(S_i\) 是各自的未加权自旋和，平票记零或用独立公平符号打破。判别两块是否来自同一份构形时，两块多数相同的事件达到总变差的首项（平票用公平符号）。
因此若 \(\mathcal V_R\) 为 (4) 的总变差，\(q(R)\sim A_0R^{-p}\) 等价于
\(R^p\mathcal V_R/n\to A_0/\pi\)；[Qiu 的切向旋转定理及从轴到各方向的反演](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md)再给各方向的同一振幅。

为证，仍以 \(U\) 表示所有站上的公平硬币。在两块合并的名单中，
\[
 \|dP_{12}/dU-1-T\|_2^2\le\det(I-A^2)^{-1/2}-1-J
                              \le C(J^2+J\Delta^2).
\]
因为零阶及所有二阶 Walsh 系数真实值已是 \(1,A_{ij}\)，其余平方和由正系数配对上界控制。
以格间距 \(l\asymp r/k\) 在每块中用红外 \(G(z)\le C/|z|\) 求和，得
\(\max_i\sum_{j\ne i}G_{ij}\le C k^2/l=Cn/r\)，
\(\max_i\sum_{j\ne i}G_{ij}^2\le C k/l^2=Cn/r^2\)，另一块的贡献满足相同上盖。
故 \(\Delta+\sqrt J\le Cn/r\)，上述余项范数至多 \(C(n/r)^2\)。
在 \(U\) 下不同块独立，真实边际各自亦有相同的二阶展开，两个边际密度乘积与 \(1+T_1+T_2\) 的 \(L^2\) 差至多 \(C(n/r)^2\)，其中 \(T_i\) 只含块内边。减去后只剩跨块项。
原格全半径下盖 \(q(R)\ge cR^{-3/2}\) 使 \((n/r)^2/(nq(R))=O(R^{-1/8})\)。
各跨块边的权为 \(q(R)[1+O(r/R)]\)，由离点格梯度及 \(H_R/R^3\asymp q(R)\)。
不同边的硬币单项式正交，故两真实密度之差等于 \(q(R) S_1S_2+o_{L^2(U)}(nq(R))\)。
由硬币中心极限定理与二阶矩控制，\(E_U|S_1S_2|/n\to2/\pi\)，得 (4) 及判决结论。与单根预测不同，此处保留两枚所选方块的全部真实内部依赖。

## 在平方可积切向上分辨单一磁振幅

若 \(p_*<3/2\)，沿[磁化率纪录](intersection-measure.md)可取 \(s_j\to3-p_*>3/2\)，使所有 \(l\le C R_j\) 上
\(H_l/H_{R_j}\le C(l/R_j)^{s_j}\)。在这样的序列再取原二点切向 \(K\)，令 \(m\to\infty,\ R/m\to\infty,\ \rho=H_R/m^3\to0\)。
则
\[
 \frac{\|P-U\|_{\rm TV}}{\rho}\ \longrightarrow\
      \frac14 E\,|I_2(K)|,\qquad
 I_2(K)=\iint_{D\times D}^{\mathrm{Wick}}K(x-y)\,dW(x)dW(y),\
 D=[0,1)^3.                                                              \tag{5}
\]
这里的对称双重 Wiener 积分满足 \(E I_2(K)^2=2\int_{D^2}K(x-y)^2dxdy\)，由 \(K\) 在固定分离窗的正下界，(5) 的常数为正。
具体地，每个网格小立方 \(D_i\) 配正交归一基元 \(\ell^{3/2}{\bf1}_{D_i}\)，故矩阵 \(A/\rho\) 在 \(D_i\times D_j\) 上给出的核值为 \(\ell^3 A_{ij}/\rho\)。此核在距对角 \(b\) 的平方质量至多 \(Cb^{2s_j-3}\)，由纪录估计及 MMS 对二倍壳求和。结合离对角局部一致收敛，得到 \(L^2(D^2)\) 强收敛到 \(K(x-y)\)。特别地 \(J=O(\rho^2),\Delta=O(\rho)\)，故上节的二阶 Walsh 余项范数为 \(O(\rho^2)\)。
在 \(U\) 下，\(2T/\rho\) 对应嵌入核的二阶硬币积分。其与任一分块常值、对角分块为零的对称近似核所给读数，均方误差至多两核平方距离的两倍（在网格上取单元平均）。对有限分块，可先将边界对到最近网格面，代价趋零；不同分块上的归一化硬币和共同趋于独立高斯。再利用上述二阶等距及这类近似核的 \(L^2\) 稠密性，得到 \(2T/\rho\Rightarrow I_2(K)\)。一致二阶矩允许取绝对矩，得 (5)。

若原两点实际满足 \(G(x)\sim A_0|x|^{-p}\) 且 \(p<3/2\)，这一步无需纪录，对所有大半径均适用。
因此在 \(R^{3-p}/m^3\to0,\ R/m\to\infty\) 时，
\[
 \frac{\|P-U\|_{\rm TV}}{R^{3-p}/m^3}
      \longrightarrow \frac{A_0}{4} E|I_2(|x-y|^{-p})|.
\]
这里仅硬币白噪声出现在常数中，未归一振幅完整保留。是否确有该全尺度幂次，以及原模型属于密度一端点实验还是严格分支，仍需独立确定。
