# 原局域动力学的两时四点与磁化半衰

2026-12-01，作者推导。令 \(Y\) 为方差一的平稳磁化，\(r(t)=E[Y_0Y_t]\)，\(d=3-EY^4\)。在真实单位率热浴上，对题面每个固定正体探针及每个 \(\alpha<2/15\)，两时连通四点 \(E[Y_0^2Y_t^2]-1-2r(t)^2\) 在 \(0\le t\le R^\alpha\) 一致等于 \(-(1+o(1))d\)。真实无漂移圆旋子的单谐波在任意固定有界物理时窗有同一结论。改用 \(E[Y_0^4](1+2r(t)^2)/3\) 校准时，结果在项目已有的一列无界尺度上取**负号**。在真半衰时，对同一未更改的临界格点动力学，还可用非负的多尺度探针得到正号、负号及精确的零。题面固定形状探针在其自身半衰时的符号仍然未知。[给定开簇运行独立圆相位的正四时公式](rotor-cluster-phase.md)

## 两种四点的精确关系

记 \(P_t=e^{-tH}\)，\(H\ge0\) 为实际可逆生成元，\(\mathcal E(f,g)=\langle f,Hg\rangle\)。置 \(M=Y^2-1\)，\(b(t)=\langle M,P_tM\rangle\)，\(u(t)=1-r(t)\)。考察

\[
 K(t)=b(t)-2r(t)^2,\qquad
 Q(t)=E[Y_0^2Y_t^2]-\frac{1+2r(t)^2}{3}EY^4
     =K(t)+\frac d3(1+2r(t)^2).
 \tag{1}
\]

\(K\) 只用正时差的二点与四点。遍历时 \(Q(0)=0,\ Q(\infty)=d/3\)。记 \(q(s)=\mathcal E(Y,P_sY)=-r'(s)\)，\(A(s)=\mathcal E(Y^3-3Y,P_sY)\)。对任意这样的可逆过程有

\[
 \begin{split}
 K(t)+d&=-\frac43\int_0^t A(s)\,ds+\frac16\kappa_4(Y_t-Y_0),\\
 Q(t)&=-\frac{4d}{3}u(t)+\frac{2d}{3}u(t)^2
                 -\frac43\int_0^t A(s)\,ds+\frac16\kappa_4(Y_t-Y_0).
 \end{split} \tag{2}
\]

确实，时反给 \(E[Y_0^3Y_t]=E[Y_0Y_t^3]\)，故 \(E(Y_t-Y_0)^4=8(EY^4-E[Y_0^3Y_t])-6(EY^4-E[Y_0^2Y_t^2])\)。前一个差是 \(3u(t)+\int_0^t A\)，而 \(\operatorname{Var}(Y_t-Y_0)=2u(t)\)。代入即得。两个修正均来自原物理轨迹。

下文把硬磁化写作 \(Y^{\rm h}=\sum_i a_i\sigma_i\)，\(a_i=\varphi(i/R)/\sqrt{\operatorname{Var}_\mu M_R(\varphi)}\)，\(D_R=3-E_\mu(Y^{\rm h})^4\)。令 \(S=\sum_i a_i^2\asymp_\varphi\chi_R^{-1}\)、\(h=\chi_R/R^3\)、\(a_*=\max_i a_i\)、\(F_i=(Ga)_i\)。用 \(a_*^2\lesssim S/R^3\)，\(\sum_i a_i a_*\lesssim S\)，\(\max F_i\lesssim_\varphi\sqrt h\)。圆上 \(X_i=(\pi/2)\sin(2\pi w_i)\)，\(Z=\sum_i a_i X_i\)，\(v=E_\pi Z^2=1+(m_2-1)S\)，\(m_2=\pi^2/8\)，\(Y=Z/\sqrt v\)。端口四阶配矩给 \(v^2d=D_R+O_\varphi((R^3\chi_R)^{-1})\)，故 \(d/D_R\to1\)。这里用全尺度硬下界 \(D_R\gtrsim h\)，它来自场 \(s=2\sum_i a_i\) 处的 Lee–Yang 不等式和逐态磁化上界。热浴直接取 \(Y=Y^{\rm h}\) 和 \(d=D_R\)。先在有限自由图写恒等式，再穷竭至指定临界态。[原磁化的体积归一](spatial-field-screen.md) · [硬下界与临界磁化率输入](thermal-window.md) · [圆平衡矩](rotor-spin-diffusion.md)

## 零时间斜率

置 \(e=\mathcal E(Y,Y)\)，\(e_M=\mathcal E(M,M)\)。由 (1) 有 \(Q'(0)/(4e)=1-d/3-e_M/(4e)\)。圆上写 \(H=-\sum_i c_i\partial_i^2\)、\(r_i=E_\pi c_i\)、\(\omega_i=r_i a_i^2/\sum_jr_j a_j^2\)。从**自由删点图**定义 \(\ell_i=1-E_{\mu_{-i}}(\sum_{j\ne i}a_j\sigma_j)^2\)。则

\[
 \frac{Q'(0)}{4e}=-\frac d3+\eta,\qquad
 \eta=\frac1v\sum_i\omega_i[\ell_i-(1-m_2/2)a_i^2],
 \qquad 0\le\eta\le C_\varphi h .
 \tag{3}
\]

\(e=4\pi^2m_2\sum r_i a_i^2/v\)。在 \(e_M/4=E[Y^2\sum_i c_i(\partial_iY)^2]\) 中，\(\pi c_i\) 的本站相位均匀，其余服从自由删点律。用 Haar 恒等式 \(\int(A_0^2-X_i^2)=m_2,\ \int X_i^2(A_0^2-X_i^2)=m_2^2/2,\ A_0=\pi/2\)，以及删域其余软磁化的二矩 \(1-\ell_i+(m_2-1)(S-a_i^2)\)，得 (3)。GKS 给 \(\ell_i\ge a_i^2\)，单星删域比较给 \(\ell_i\le C_\varphi h\)。因此 \(-3Q'(0)/(4e)\) 是圆磁化缺口的单侧下界，绝对误差至多 \(C_\varphi h\)。\(Q\) 的定义本身含有等时四矩。下文 (8)、(11) 给出只用分时观测或真实局部速率的读法。[单点自由删域及近键估计，式 (1)、(7)](rotor-harmonic-force.md)

在单位率热浴，令 \(m_i=\tanh(\beta_c\sum_{j\sim i}\sigma_j)\)、\(v_i=1-m_i^2\)、\(U_i=Y-a_i\sigma_i\)。条件方差给 \(e=\sum_i a_i^2Ev_i,\ e_M=4\sum_i a_i^2E[v_i U_i^2]\)。下节的局域界给 \(|\operatorname{Cov}(Y^2,v_i)|\le Ch\)。另有 \(|E[v_i\sigma_iY]|\le C\sqrt h\)，将 \(v_i\sigma_i\) 作为星上的局部函数，按下节的一磁腿估计即可。于是热浴有 \(Q'(0)/(4e)=-d/3+O_\varphi(h)\)。

## 任意有限块上的磁场温导

在硬态取任意有限点集 \(B\) 和任意有界 \(f(\sigma_B)\)。则

\[
 |\operatorname{Cov}_\mu((Y^{\rm h})^2,f)|
 \le 2\|f\|_\infty\sum_{\{i,j\}\subset B}
                    \operatorname{Cov}_\mu((Y^{\rm h})^2,\sigma_i\sigma_j)
 \le C\|f\|_\infty |B|^2 h.
 \tag{4}
\]

先把 \(f\) 换成整体翻号下的偶部。给原图加一枚公平鬼自旋，以非负耦合 \(s a_i\) 将它接到各点。给普通点着均匀簇色，其偶观测均值等于场 \(sY^{\rm h}\) 下的均值。将零场图和此图的 FK 键作单调耦合。只要在 \(B\) 上诱导同一分区，两组普通自旋便能用完全相同的簇色。分区变动的概率至多为所有不同点对的连通概率增量之和，后者等于相应 \(E_s\sigma_i\sigma_j-E_0\sigma_i\sigma_j\) 的和。除以 \(s^2/2\)，令 \(s\downarrow0\)，得第一界。每个非负温导再由 Lebowitz 上盖于 \(2F_iF_j\)。同一着色还给一磁腿界 \(|E_\mu[Y^{\rm h}g(\sigma_B)]|\le\|g\|_\infty\sum_{j\in B}F_j\)，因为与 \(B\) 不相交的磁腿簇的颜色均值为零。磁源换成逐点较小的非负源时，各界仍可用原 \(F\)。

圆态亦有

\[
 |\operatorname{Cov}_\pi(Y^2,f(w_B))|\le C\|f\|_\infty |B^+|^2 h ,
 \qquad B^+=B\cup\partial B.                                           \tag{5}
\]

给定全部硬符号 \(q\)，\(f_0=E_\pi[f(w_B)\mid q]\) 只依 \(q_{B^+}\)。将格边因子的乘积展开，在 \(B\) 外逐站积分，任何相异端口的乘积均值都是一，故纯外部边因子从归一化中消去。在外站 \(j\) 再插入一或二次幅度也只额外乘该次的 Haar 矩。因此 \(Z_{\rm out}=\sum_{j\notin B}a_jX_j\) 满足

\[
 E_\pi[f Z_{\rm out}^2\mid q]
    =f_0\left[\left(\sum_{j\notin B}a_jq_j\right)^2+
                         (m_2-1)\sum_{j\notin B}a_j^2\right].
\]

取协方差消去常数，再用 (4)。外内交叉项逐站是外部硬磁腿配 \(E[X_i f\mid q]\) 这个有界局部函数，故其协方差至多 \(C\|f\|_\infty |B|a_* |B^+|\sqrt h\)。纯内项至多 \(C\|f\|_\infty |B|^2a_*^2\)。由 \(a_*\le\max F_i\) 得 (5)。这个块估计容许 \(f\) 非单调，常数对块的基数只有所示的二次依赖。

## 三阶恢复力的实际时间窗

对单位率热浴，在 \(0\le s\) 有

\[
        |A(s)|\le C_\varphi S h(1+s)^9.                                \tag{6}
\]

用 \(\delta_i g=[g(\sigma^{i,+})-g(\sigma^{i,-})]/2\)、\(z_i=1-\sigma_i m_i\)，设 \(V_s=\sum_i a_i z_i\delta_iP_sY\)。条件热浴给 \(EV_s=q(s)\)。在每站把三次函数的导数在 \([U_i-a_i,U_i+a_i]\) 上的平均换成两端平均，两者相差 \(2a_i^2\)。因吸引耦合给 \(\delta_iP_sY\ge0\)，有 \(|A(s)-3\operatorname{Cov}(Y^2,V_s)|\le2a_*^2q(s)\)。亦可直接展开该站的三次硬差分。[热浴三次梯形恒等式与真实影响链](filtered-force.md)

令 \(k_0=\lceil C(1+s)\rceil\)。将 \(\delta_iP_sY\) 先截成 \(|j-i|\le k_0\) 的读数，并在 \(B_{2k_0}(i)\) 内用固定外边界演化。该函数只读此球，上确界至多 \(C a_* k_0^3\)。随后逐壳加回半径 \(k>k_0\) 的差，每份支撑在 \(B_{2k}(i)\)，上确界至多 \(C a_*e^{-ck}\)。确实有序更新链跨过 \(k\) 层的概率至多 \((6es/k)^k\)，取 \(C\) 足够大便可吸收格壳计数。乘 \(a_i z_i\) 后，对首球用 (4) 支付 \(O(hk_0^6)\)，对余球加权求和，最后用 \(\sum_i a_i a_*\lesssim S\)。又 \(q(s)\le e\lesssim S,\ a_*^2\lesssim h\)，即得 (6)。

同一结论适用于**任意固定作用半径、统一有正上下界的可逆单点翻转率**。细致平衡将其唯一写作 \(r_i^{\rm flip}(\sigma)=\gamma_i(\sigma_{\ne i})(1-\sigma_i m_i)/2\)，其中 \(\gamma_i\) 是给其余自旋后两种初始符号的翻率之和。用上界 Poisson 时钟和局部接受签，可以在这套动力学自身构造有序影响链。其每步格距和总尝试率有共同上界，仍给上述逐壳估计，特别有 \(\|\delta_iP_sY\|_\infty\le C a_*(1+s)^3\)。现在取 \(V_s=\sum_i a_i\gamma_i z_i\delta_iP_sY\)。三次梯形公式逐站仍成立，即使梯度变号，其误差的绝对值也至多 \(C a_*^2 S(1+s)^3\)。首球和余球用 (4) 时只须装下固定范围的 \(\gamma_i\)。因此 (6) 的常数只另依赖速率界与半径。这包括单位热浴及实际指数单翻时钟。零时热浴的 \(O(h)\) 误差同理，只要把条件方差因子换成 \(\gamma_i v_i\)。

对平滑固定端口的真实圆旋子，每个 \(T<\infty\) 有

\[
                  \sup_{0\le s\le T}|A(s)|\le C_{\varphi,T} S h .        \tag{7}
\]

这里 \(A(s)=3\operatorname{Cov}_\pi(Y^2,\sum_i c_i\partial_iY\,\partial_iP_sY)\)。对每个 \(i\)，\(\partial_iP_sY\) 可写作支撑于 \(B_{2k+1}(i)\) 的壳函数之和，壳幅至多 \(C_Ta_*e^{-ck}\)，半径零的常数项可并入首球。说明误差的速率如下。固定初态，随机流切向量 \(J_{ji}=\partial_i w_j(s)\) 满足近邻线性 Itô 方程。其四阶矩按距离加权，经 Itô 公式及 Grönwall 有 \(\|J_{ji}\|_4\le C_Te^{-c|j-i|}\)，故弃去 \(|j-i|>k\) 的终端至多花 \(C_Ta_*e^{-c'k}\)。对球内其余终端，在 \(B_{2k+1}(i)\) 内以同一布朗驱动截断。内外两解的四阶坐标差，在深度 \(l\) 处至多 \(C_Te^{-cl}\)（用周期提升，边界差只作为有界系数误差）。切向差方程的附加项是扩散系数的一阶导数之差乘旧切向量，系数二阶导数有界。按距截断边界的指数权，对坐标差用四阶、切向差用二阶的 Itô–Grönwall 估计，再用 Hölder，得深度 \(l\) 处的切向二阶范数至多 \(C_Te^{-c'l}\)。在 \(|j-i|\le k\) 求和，格点数吸入指数。半径相邻两次截断之差给所称壳分解。乘 \(c_i\partial_iY\) 后用 (5) 逐壳相加，\(\sum_k(1+k)^6e^{-ck}<\infty\)。[原随机流的切向方程](rotor-speed-energy.md) · [自由域中切向与截球近似](rotor-punctured-clock.md)

两种动力都有 \(cS\le e\le CS,\ \|HY\|_2^2\le CS\)。后式可将真实单站力按 \(i\) 求和，格距至少二的两项内积严格为零，因为每个力在给本站以外的一切后均值为零。用 \(\lambda\,d\langle Y,\Pi_\lambda Y\rangle/e\) 为概率测度的 Jensen 不等式，\(q(s)\ge e\exp(-Cs)\)，所以 \(cS\min(t,1)\le u(t)\le CSt\)。平稳可逆过程的正反向鞅分解还给

\[
 E|Y_t-Y_0|^4\le C\,[S^2t^2+tS a_*^2].
\]

圆上只需首项，因为可预测括号的速率逐态至多 \(CS\)。热浴中每跳至多 \(2a_*\)，二次跳速率和至多 \(CS\)，四次跳速率和至多 \(CSa_*^2\)。对两个鞅分别用四阶 BDG 及可选括号的补偿即得。因 \(u(t)^2\le C S^2 t^2\)，这也控制增量四阶累积量的绝对值。

代回 (2)，单位热浴得到有限尺度误差

\[
 |K(t)+D_R|
 +\left|Q(t)+\tfrac43D_Ru(t)-\tfrac23D_Ru(t)^2\right|
 \le C_\varphi\{t(1+t)^9S h+t^2S^2+tSa_*^2\}.                       \tag{8}
\]

圆上 \(t\le T\) 时将 \(D_R\) 换成 \(d\)，将首项换成 \(C_T t S h\)。特别地，用 \(D_R\gtrsim h,\ \chi_R\gtrsim R^{4/3}\)，有

\[
 \sup_{0\le t\le R^\alpha}\left|K(t)/D_R+1\right|\longrightarrow0
       \quad\text{（单位热浴，\(0<\alpha<2/15\)）}.                    \tag{9}
\]

确实首项除以缺口至多 \(Ct(1+t)^9/\chi_R\)，第二项至多 \(Ct^2 R^3/\chi_R^3\)，第三项更小。圆上在任一 \(0\le t\le T<\infty\) 有 \(K(t)/D_R\to-1\)，一致于该时窗。有限时差的混合连通四点由此测量全部大尺度的原硬缺口。这里的 \(R^{4/3}\) 用项目从 Duminil-Copin–Panis 不等式推出的磁化率界。[项目中的使用范围](tilted-heat.md) · [Duminil-Copin–Panis 的原始二点不等式](https://arxiv.org/abs/2404.05700)

再使用本项目已有、尚待独立复核的 PC1、PC20 的同一列无界尺度。它给 \(\chi_R\ge cR^{3/2}\)、\(D_R\ge c_\varphi\chi_R/[R^2\log(2+R)]\) 以及 \(D_R\ge c'_\varphi R^{-1/2}\)。于是 \(h/D_R\lesssim \log(2+R)/R\)，\(S/D_R\lesssim1/R\)。用 \(u(t)\ge cS\min(t,1)\) 除 (8)，得到

\[
 \sup_{0<t\le R^\alpha}\left|\frac{Q(t)}{D_R[1-r(t)]}+\frac43\right|
          \longrightarrow0
       \quad\text{（单位热浴，\(0<\alpha<1/10\)）}.                   \tag{10}
\]

圆上在任意固定 \(0<t\le T\) 有同一一致结论。严格负号覆盖每个这样的真实时差，包括趋零的序列。对每个充分大的记录，混合性又给 \(Q(\infty)=d/3>0\)，故在此早段之后至少穿零一次。这项反号采用了所列的原静态尺度输入。(8) 本身独立于 PC1、PC20。[原生电流尺度与紧支探针转移](slow-force-response.md)

式 (8)–(10) 的热浴时窗也逐个适用于 (6) 后的一般局部可逆翻率。此时 \(e\asymp S\)，单站力 \(\gamma_i(\sigma_i-m_i)\) 在给定其余自旋后仍中心，内积只可能出现在固定格距内，四次跳率亦有同一上界。圆速率若取 \(\widehat c_i=c_i\gamma_i(w_{\ne i})\)，其中 \(\gamma_i\) 只看固定半径、有统一正上下界及两阶光滑界，(7) 及全部固定 \(T\) 结论亦保持。其局部力 \(4\pi^2\widehat c_i X_i\) 同样条件中心。瞬时比的 \(O(h)\) 误差直接对各局部括号率 \(\widehat c_i(X_i')^2\) 用 (5) 求和；(3) 给具自由删域表示的原速率更精确的单侧符号。

## 在真实半衰时测量

记 \(T\) 为任一正时长，可以由实际二点曲线指定为 \(r(T)=1/2\)。设 \(j(s)=\langle M,H P_sM\rangle=\mathcal E(P_{s/2}M,P_{s/2}M)\)。这是真正的非负、递减谱量。给整数 \(n\ge1\)、\(\Delta=T/n\)，有

\[
 2-b(T)-\Delta\sum_{k=0}^{n-1}j(k\Delta)\ \le\ d\
 \le 2-b(T)-\Delta\sum_{k=1}^{n}j(k\Delta),\qquad
 \text{区间宽度}=\Delta[j(0)-j(T)]\le C\Delta S.                     \tag{11}
\]

由 \(d=2-b(T)-\int_0^T j(s)\,ds\) 及单调性即得。\(b(T)\) 只读分时四点，\(j(0)=e_M\) 由 (3) 附近的局部速率式直接求。对 \(s>0\)，可用真力与分时平方 \(j(s)=E[(HM)_0 M_s]\)，亦可用显示的正 Dirichlet 型。圆上 \(HM=2YHY-2\sum c_i(\partial_iY)^2\)，热浴的逐态式将末项换成 \(\sum_i r_i^{\rm flip}(\sigma)[Y(\sigma^i)-Y(\sigma)]^2\)。因此 (11) 没有输入等时四点。还可写成 \(d=2-b(T)-T e_M+\int_0^T(T-s)\langle HM,P_s HM\rangle\,ds\)，其末项是非负的真实平方恢复力谱积分。这是恢复力面积核在平方磁化通道的有界时间形式。选择 \(\Delta=o(d/S)\) 即有相对精度，网格的成本随真实 \(T\) 计算。[线性通道的物理面积与三角谱核](rotor-force-area.md) · [连续时间四点核的局部并行逼近](rotor-parallel-clock.md)

半衰条件本身容许两种符号。下述构造只改变非负磁源，固定三维最近邻 \(\beta_c\)、全部本地时钟及观察时刻。取快源 \(B\) 为一枚标准化的本站读数，硬热浴用 \(\sigma_x\)，圆上用 \(X_x/\sqrt{m_2}\)。固定足够大的有限 \(T\)，使 \(r_f=r_B(T)<1/2,\ |K_f|=|K_B(T)|<d_f/4\)，其中 \(d_f=2\) 或 \(3/2\)。这由尾平凡性和真实局域 Dirichlet 零空间只含尾函数得到。对硬单点甚至有 \(K_f=-2r_f^2\)。慢源取题面通常的固定形状探针 \(L_R\) 并按所处动力学的方差归一。由 (9)、圆的有界时窗式及 \(u(T)\le CTS\)，其 \(r_s\to1,\ K_s=-d_s(1+o(1))\)，\(d_s=3-EL_R^4>0\)。这里半衰反例使用全部大尺度的结论 (9)。[临界自旋态唯一性的原始定理](https://arxiv.org/abs/1311.1937) · [旋子尾部与物理混合](rotor-magnetic-memory.md)

先对相互独立的平移副本作计算。把总方差比例 \(p=(1/2-r_f)/(r_s-r_f)\) 给慢源，其余给快源，各组内部方差份额可任意分拆。两个时刻均用相同的非负系数，即每份单位方差读数乘其份额的平方根。总相关精确为 \(1/2\)。若慢、快的各份份额分别为 \(p_j,q_k\)，则累积量可加，在半衰时

\[
 d_{\rm mix}=\sum_j p_j^2 d_s+\sum_k q_k^2d_f,\qquad
 Q_{\rm mix}(T)=\sum_j p_j^2(K_s+d_s/2)+\sum_k q_k^2(K_f+d_f/2).
 \tag{12}
\]

保留一个慢块，快份额均分到 \(n_R\gg 1/d_s\) 个点，得 \(Q(T)/d_{\rm mix}\to-1/2\)。保留一个快点，把慢份额均分到足够多的慢块，得严格正号，因为 \(K_f+d_f/2>d_f/4\)。

每个 \(R\) 和有限副本数先固定，将各个有限支撑彼此平移得足够远，就能在**同一份临界无限格平衡轨迹**上把 (12) 的全部二阶、四阶矩逼近到任意预定精度。热浴在固定物理时间的有序因果链给截球误差。圆角的有限时坐标差用 (7) 中的原驱动截球估计，固定相位谐波有界。各截球的驱动相互独立。硬场初态的远距有限块趋乘积，可在每块外给任意边界，再由最大最小边界及临界唯一性夹逼。圆态给定硬符号后各远距块独立，其边际只读各自一格邻居的符号。有限维多项式矩的逼近对同一有限组归一权连续一致。

实际半衰可精确调回。令 \(\mathcal L,\mathcal F\) 为实际慢、快两组，按各自方差归一。读数 \(x\mathcal L+\mathcal F\) 的相关等于 \(1/2\) 归结为 \(A x^2+2Bx+C=0\)。当两组分别保持 \(r_{\mathcal L}>1/2>r_{\mathcal F}\) 时有 \(A>0>C\)，故有唯一正根且连续依赖两组权。在间距足够大时，此根任意接近独立计算值。再按实际总方差归一。可连续改变有限组内的权，从保留一慢块走到保留一快点，同时按该根维持 \(r(T)=1/2\)，中途必有 \(Q(T)=0\)。总静态缺口严格正，硬自旋来自正源 Lee–Yang 下界，圆读数还可直接逐站用端口四阶矩公式，三、四阶幅度接触项均增加负累积量。自相关由正谱严格下降，所以 \(T\) 确是每个所构造读数的真实半衰时间。

这些反例的空间探针随尺度改变，包含许多远隔的分量。它们排除了对所有非负源仅凭半衰和局域可逆性给 \(Q(T)\) 指定符号，或用 \(|Q(T)|\) 一项下盖正的 Binder 缺口。对题面同一固定形状在其宏观半衰时间的估计仍需新的等时四阶或真实偶频谱约束。式 (9) 给原固定源的一项正时差等价读数，其绝对量仍可能随原 Binder 一起趋零。
