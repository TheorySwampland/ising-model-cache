# 稀疏平面外场下的长程 Langevin 响应

2026-11-30，作者推导。在[局域格点 Langevin 方程](lattice-langevin.md)中，真实自旋磁化率有一条正权路径展开。对[事先固定的一张稀疏平面](spatial-field-screen.md)，固定归一化外场使这一磁化率下降。在既有电流估计给出的无界尺度上，至少一半的净下降来自一组同时满足空间分离、长时间以及局域导数活跃条件的路径。下界的幅度继承自静态四点估计。时间和空间定位以及正负两份路径权的显式比较在下面给出。

## 逐个端点的正权展开

沿用前稿的 \(Q,\ell_i,B,b,s\)，场施加在 \(w\ge0\)，读数是 \(Y=a\cdot\sigma\)，\(a_x=\varphi(x/R)/\sqrt{V_R}\ge0\)。\(a,w\) 保留原无限体积零场归一化，先在包含支撑的有限自由盒 \(\Lambda\) 中计算。设 \(v_i(z)=\operatorname{sech}^2(\ell_i\cdot z)\)，这是局部后验自旋均值对其场的导数。平稳扩散对初态的导数矩阵 \(J_t\) 满足
\[
 \dot J_t=\left[-I+\sum_i v_i(z_t)\ell_i\ell_i^\mathsf T\right]J_t,\qquad J_0=I.
\]
对任意两个线性读数 \(C_f,C_g\)，其协方差等于 \(\int_0^\infty\mathbb E_{\rho_h}[c_g^\mathsf T J_t c_f]\,dt\)。事实上，对 \(\langle C_f,P_t C_g\rangle\) 求负导数，分部积分给 \(\langle\nabla C_f,\nabla P_tC_g\rangle\)，再对初态求导即得被积式。漂移的有界导数允许在每一有界时间内微分，有限盒遍历性给上限 \(t\to\infty\)。这种对梯度动力学求导的协方差表示也用于梯度界面场；本稿的系数与不均匀外场直接取自最近邻自旋的平衡律。[梯度界面场中的协方差表示](https://arxiv.org/abs/1612.02385)

令 \(S=\sum_i a_i^2,\ \tau_a=S/s^2\)。迭代 \(e^tJ_t\) 的积分方程。零次项 \(e^{-t}\tau_a\) 积分正好给读数自身的独立高斯方差。去掉它后，定义正测度 \(\Theta_{h,\Lambda}\)，其记录含 \(t>0\)、\(n\ge1\) 次格点访问 \(i_1,\ldots,i_n\)、时刻 \(0<u_1<\cdots<u_n<t\)，以及整段平稳扩散轨迹。相对于 \(dt\,du_1\cdots du_n\)、格点计数与该场下的路径律，其密度为
\[
 e^{-t}a_{i_1}a_{i_n}\prod_{j=1}^{n-1} B_{i_j i_{j+1}}
           \prod_{j=1}^n v_{i_j}(z_{u_j}).                            \tag{1}
\]
相邻的两个格点相同或互为最近邻。所有系数非负，允许逐项积分。特别地，
\[
 \Theta_{h,\Lambda}\{i_1=x,\ i_n=y\}
   =a_xa_y\operatorname{Cov}_{\mu_h^\Lambda}(\sigma_x,\sigma_y),
 \qquad \Theta_{h,\Lambda}(1)=\operatorname{Var}_{\mu_h^\Lambda}Y.     \tag{2}
\]
对第一式只需分别取单点读数 \(z_x/s,z_y/s\)，从得到的协方差中扣除 \(\mathbf1_{x=y}/s^2\)。式 (2) 也包括重根。

单自旋时可以独立校准这个扣除。取 \(a=w=1,\ s=1.5\)，以 \(b_h(z)=-z+s\tanh(sz)+h/s\) 记标量漂移。解一维方程 \(-(\mathcal L_h+b_h')u=1\) 得到时间积分的导数响应，读数为 \(s^{-2}(\int u\,d\rho_h-1)\)，精确值是 \(\operatorname{sech}^2h\)。在 \([-12,12]\) 上取边值 \(u(\pm12)=1\)，用 19201 个等距点的中心差分及条件高斯混合密度积分，\(h=0,0.7\) 分别给 \(1.000000734,0.634739982\)，绝对误差均小于 \(8\times10^{-7}\)。它核对了噪声方差与零次项的系数。

## 两个外场下可同时扣除的路径

设 \(G\) 为零场无限体积两点函数。所需的空间条件是
\[
        a^\mathsf T G w\le 1,\qquad
        \max_x a_x(Gw)_x\le C_\varphi R^{-3}.                         \tag{3}
\]
对 \(w=a\)，它已由[逐根比较式 (7)](source-geometry.md)证明。对 \(w\cdot\sigma=B_R\) 是[单层网格原稿](spatial-field-screen.md)的归一化场，它在该稿表面行和条件 (2) 下同样成立。具体地，网格的系数是 \(O(u_R)\)，\(u_R=\sqrt{\chi_R/R^3}\)。对任意体格点，把它投影到网格的坐标平面，再把两个平面坐标分别截到网格方形的坐标区间，至各网点的最大范数距离只会减小。用轴向单调上界 \(G(x-y)\le q(|x-y|_\infty)\) 沿网格的方环求和，任意投影位置的行和至多 \(C[1+L^{-2}\sum_{k\le C_0R}(k+1)q(k)]\le C'\)。这里 \(L\asymp\sqrt{\chi_R/R}\) 是网格间距，最近的有界个网点单列。于是 \((Gw)_x\le C u_R\)，且 \(\max a_x\le C/\sqrt{R^3\chi_R}\)。第一式来自两种源的单位方差与 Schwarz。

固定 \(h>0\) 和充分大的 \(s\)，取 \(v_*=(2b)^{-2}\) 以及 \(0<\eta<1/[4\log(2b)]\)。令 \(\mathcal A(r,T)\) 为满足以下全部条件的记录，

* 两个端点的最大范数距离大于 \(r\)。
* 总时间 \(t\ge T\)，且 \(n\ge\eta t\)。
* 至少 \(n/2\) 次访问满足 \(v_{i_j}(z_{u_j})\ge v_*\)。同一空间点上的多次访问分别计数。

写 \(\Delta_\Lambda=\Theta_{0,\Lambda}-\Theta_{h,\Lambda}\)，\(A_h(w)=1-\operatorname{Var}_{\mu_h}Y\)，其中最后的方差取原无限体积态的实场倾斜。对 \(r,T\ge1\) 有
\[
 \limsup_{\Lambda\uparrow\mathbb Z^3}
   |\Delta_\Lambda(\mathcal A(r,T))-A_h(w)|
 \le C_{\varphi,h}\left(\frac{1+r}{R}\right)^3+2\tau_a T+C_bS e^{-c_b T}.
 \tag{4}
\]
第一项要在所有访问次数和时间上先按端点求和。原态与带场态逐根协方差之差在 \(0\) 与 \(h^2(Gw)_x(Gw)_y\) 之间，下界由 GHS，上界由 GKS 给原始二点的增长以及 GHS 给磁化的线性上界。有限自由盒的零场二点逐点受 \(G\) 控制。在距离至多 \(r\) 的根对上按 \(a_xa_y\) 求和，(3) 给出该误差。其余扣除在两个外场各自的正测度中分别估计。

时间截断使用了同一读数的谱正性。在任一场下，包含零次项的时刻密度为 \(\langle C_a,(-\mathcal L_h)P_t C_a\rangle=\|(-\mathcal L_h)^{1/2}P_{t/2}C_a\|_2^2\le \tau_a\)。于是两份早期路径的总量至多 \(2T\tau_a\)。将 \(v_i\) 全换成 1 后，第 \(n\) 项的格点权至多 \(a^\mathsf TB^{n-1}a\le S b^{n-1}\)。对 \(n<\eta t,\ t\ge T\) 再用 \(e^{-t}t^n/n!\le 2^n e^{-t/2}\)，这部分至多 \(C_b S e^{-T/4}\)。在剩余 \(n\ge\eta T\) 中，若活跃次数不足一半则导数乘积至多 \(v_*^{n/2}\)。整段时间单纯形的积分为 \(\int_0^\infty e^{-t}t^n/n!\,dt=1\)，故再扣除的权重至多 \(C_b S\sum_{n\ge\eta T}2^{-n}\)。这给 (4)，其中总量用 (2) 在固定 \(R\) 先取盒极限。证明没有交换无穷时间积分和热力学极限。

这个活跃条件对普通时空采样有实际限制。给定自旋，\(\ell_i\cdot z\) 的方差为 \(B_{ii}\)，均值为 \(B_{ii}\sigma_i+\beta\sum_{j\sim i}\sigma_j+h w_i\)。对方差一正源有 \(w_i\le1\)；阈值条件要求 \(|\ell_i\cdot z|\le\operatorname{arcosh}(2b)\)。直接用高斯尾，充分大而固定的 \(s\) 给 \(\sup_{i,\Lambda}\rho_h(v_i\ge v_*)\le 2e^{-c s^2}\)，零场也如此。式 (4) 却保留了至少半数访问活跃的响应路径。这里估计的是相互作用背景中的加权轨迹，允许各次访问高度相关。[辅助场单点边际的精确计算](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-instability.md)

## 在原临界尺度上的大小

沿既有电流原稿式 (64) 选出的无界尺度，记
\[
 d_R=R^{-2/5}[\log(2+R)]^{-7/5}.
\]
同一尺度的轴向记录给 \(\chi_R\ge cR^{3/2}\) 与上述表面行和界。固定体探针的 \(D_R=3-\mu Y^4\ge c_\varphi d_R\)，一张预定的稀疏面在固定正场下满足 \(A_h(w)\ge c_{\varphi,h}D_R\)，并有 \(S\le C_\varphi/\chi_R\)。前两个输入的探针转移及第三个输入的网格构造见[稀疏平面式 (2)–(4)](spatial-field-screen.md)。静态下界及其尺度选择来自[电流容量式 (64)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md#combined-lower-bound-without-a-bounded-height-hypothesis)和[轴向记录 WC4–WC6](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md)。

在 (4) 中取 \(r_R=\lfloor kR d_R^{1/3}\rfloor,\ T_R=kR^{3/2}d_R\)，其中 \(k>0\) 充分小且固定。前两项分别为 \(O(k^3d_R)+o(d_R)\) 和 \(O(kd_R)\)，最后一项为 \(o(d_R)\)。从而
\[
 \liminf_{\Lambda\uparrow\mathbb Z^3}
    \Delta_\Lambda\big(\mathcal A(r_R,T_R)\big)
       \ge \tfrac12 A_h(w)\ge c'_{\varphi,h}d_R.                     \tag{5}
\]
例如，取较短的阈值 \(r=R^{5/6}, T=R\) 时，保留的有符号质量与全部损失之差为 \(O(R^{-1/2})=o(d_R)\)。式 (5) 是两份非负路径权在同一限制下的**净差**。每条记录的差值可以有两种符号。所有时间均为 (3) 的格点扩散时间。

## 平面噪声上的剩余估计

两份测度还可放在同一份零场记录上。记 \(\mathcal L_0\) 为零场扩散生成元，\(\tau_w=\sum w_i^2/s^2,\ M_\Lambda(h)=\mu_0^\Lambda e^{h w\cdot\sigma}\)。对 (1) 中任一固定时间 \(t\)，平稳初态的密度比与常漂移的 Girsanov 公式给
\[
 K_t=C_w(z_0)+\frac{c_w\cdot W_t}{\sqrt2}
    =\tfrac12\left[C_w(z_0)+C_w(z_t)-\int_0^t\mathcal L_0 C_w(z_u)\,du\right].
\]
对全局翻转不变的记录事件 \(E\)，因 (1) 的导数因子为偶函数，精确地有
\[
 \Delta_\Lambda(E)=\int_E
 \left[1-\frac{\cosh(hK_t)\exp(-h^2t\tau_w/4)}
                  {M_\Lambda(h)\exp(h^2\tau_w/2)}\right]\,d\Theta_{0,\Lambda}. \tag{6}
\]
先对每个场的非负项逐个积分即可；各自总质量在 (2) 中有限。这里驱动 \(K_t\) 的显式布朗增量只取自有外场的格点。零场普通路径律下 \(W_t\) 与初态独立，括号内的普通期望逐时为零。净响应完全取决于这些平面噪声、初始磁化和 (1) 的路径权之间的相关性。在线性漂移的高斯扩散中 \(J_t\) 确定，加恒定外力只改变均值，任意仅按时刻筛选的净方差损失都为零。直接保留 (6) 的时间指数会遗漏 \(\cosh(hK_t)\) 的补偿。

返回原题需要在某串尺度上证明 \(A_h(w)\) 有固定正下界。例如，若能用三维动力学给出 (6) 在 \(\mathcal A\) 上的固定正下界，并令 (4) 的误差趋零，稀疏面估计 \(A_h(w)\le C_h\sqrt{D_R}\) 就推出所需的正 Binder 上极限。式 (5) 只在衰减的 \(d_R\) 量级验证了这个符号。
