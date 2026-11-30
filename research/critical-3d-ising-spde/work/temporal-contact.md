# 真实活动访问的年龄与同一环境中的中点响应

2026-11-30，作者推导。[空间相交估计](response-intersection.md)在固定外部立方窗中给两条独立 Langevin 响应路径许多共同的强活动格点。本文保留每个访问两侧实际共享的环境。给定在外部格点 \(i\) 有一次合格访问，从该路径在 \(i\) 的全部合格访问中均匀抽一次，其年龄落在任何长度为 \(L\) 的区间内的概率至多为 \(C L[\log(2+R)]^2/R^2\)。另一个等式允许直接在单条路径的时间中点读出带符号磁化响应，补偿量是同一半群的 Hessian 配对。

## 删去一个访问标签的逆算子

先在有限自由盒中使用[格点随机量子化](lattice-langevin.md)，\(H=-\mathcal L_{\mathbf h}\) 为当前外场下连续边际 \(\rho\) 的正标量生成元，\(A=H\otimes I+I-\sum_i v_i\ell_i\ell_i^\mathsf T\) 为一形式算子。记 \(v_i=\operatorname{sech}^2(p_i)\)、\(p_i=\ell_i\cdot z\)、\(c=c_a\) 为题面正磁化探针 \(Y=a\cdot\sigma\) 的格点行提升，\(C=c\cdot z\)，\(\tau=\|c\|^2\asymp1/\chi_R\)。在本盒保留所有访问的响应测度为 \(\Theta^{aa}\)，总质量 \(V=\operatorname{Var}_{\mu_{\mathbf h}}Y\le1\)。有限盒的 \(A\) 严格正，有 \(e^{-tA}c=\nabla P_t C\) 和 \(\langle c,A^{-1}c\rangle=V+\tau\)。所有时钟都是这个扩散的实际时钟。

在给定的 \(i\) 固定一个局域场区间 \(I\)，令 \(N_i\) 数 \(i\) 上满足 \(p_i\in I\) 的访问次数，\(h_i=\Theta^{aa}(N_i>0)\)。\(P_i\) 将标量函数 \(g\) 映到向量场 \(\ell_i\sqrt{v_i\mathbf1_{\{p_i\in I\}}}\,g\)。允许 \(I\) 依预定的格点和路径编号而异。给每次合格访问乘因子 \(1-\delta\)，\(0\le\delta\le1\)，等于在一形式算子里加 \(\delta P_iP_i^*\)。记
\[
 A_\delta=A+\delta P_iP_i^*,\qquad
 D_i=P_i^*A^{-1}P_i,\qquad w_i=P_i^*A^{-1}c,\qquad
 u_{i,\delta}=P_i^*A_\delta^{-1}c=(I+\delta D_i)^{-1}w_i .
\]
这里各辅助向量函数在 \(\rho\) 的同一个 \(L^2\) 空间中。由删去访问的正展开与逆算子公式，
\[
 \int[1-(1-\delta)^{N_i}]\,d\Theta^{aa}
    =\delta\langle w_i,(I+\delta D_i)^{-1}w_i\rangle,\qquad
 \|u_{i,\delta}\|^2\le h_i/\delta\quad(0<\delta\le1).                \tag{1}
\]
第二式使用左边至多 \(h_i\)，再用谱演算。零次高斯项在左边已经抵消。[真实区间访问的算子表示](response-intersection.md)

## 每个被访问点恰选一次

给定 \(N_i>0\)，在这 \(N_i\) 次实际访问中均匀选一次，从路径开始算起的年龄记为 \(T_i\)。它的未归一化 Lebesgue 密度为
\[
 f_i(t)=\int_0^1\langle P_i u_{i,\delta},e^{-tA_\delta}c\rangle\,d\delta,
 \qquad \int_0^\infty f_i(t)\,dt=h_i .                                \tag{2}
\]
证明是在一条记录中标定时刻 \(t\) 的一次合格访问，给其他每次合格访问乘 \(1-\delta\)。在标定处两侧按同一环境接续并积掉未来时间，给出 (2) 的被积式。对 \(\delta\) 积分用 \(\int_0^1(1-\delta)^{N_i-1}d\delta=1/N_i\)。这保留了返回同一格点的全部次数、等待时间和两侧的环境相关性。

若改选最后一次合格访问，其密度为 \(f_i^{\rm last}(t)=\langle P_i u_{i,1},e^{-tA}c\rangle\)，因为只有标定处以后的行程被禁止再次访问。两类选择均满足
\[
 0\le f_i(t)\le 2\sqrt{h_i}\,\|P_i^* e^{-tA}c\|,\qquad
 \sum_i\frac1{h_i}\int_0^\infty f_i(t)^2dt
       \le 2 b (V+\tau),\qquad b=s^2+12\beta_c .                     \tag{3}
\]
对 \(h_i=0\) 取零。各 \(e^{-tA_\delta}\) 的非负核由 \(e^{-tA}\) 的核逐项上盖，因其 Duhamel 展开仅减少非负插入，\(P_i,c,u_{i,\delta}\ge0\)。用 (1) 积掉 \(\delta^{-1/2}\) 得首界。随后 \(\sum_i P_iP_i^*\preceq bI\)，且 \(\int_0^\infty\|e^{-tA}c\|^2dt=(V+\tau)/2\)，即得第二界。

## 条件年龄的反集中

若 \(i\) 到所有磁化格点行的距离至少 \(\epsilon R\)，且 \(h_i\ge c u_R^2\)，\(u_R=\sqrt{\chi_R/R^3}\)，在 \(\chi_R\gtrsim R^{3/2}\) 的记录上
\[
 \sup_{t\ge0}\frac{f_i(t)}{h_i}
             \le C_{\epsilon,s,c}\frac{[1+\log(2+R)]^2}{R^2}.        \tag{4}
\]
该假设对[空间估计 (2a)](response-intersection.md)中的有效外部格点和任意预定的正宽度局域场区间成立。对较大普通场，只在同稿的共用正密度有效集上使用 (4)。常数对充分大的自由盒一致。取最后一次访问也有同一上界。

先证明传播估计。给格点行与边行组成的指标图赋图距离，两行同属某个非零列的支撑时连边。它与原格距离在定常数下可比。若源行和 \(P_i\) 的支撑相距 \(d\)，对实 \(t>0\) 有
\[
 |\langle P_i u,e^{-tA_\delta}c\rangle|
 \le C_s\|u\|\|c\|
      \exp[-c_s\min\{d,d^2/t\}].                                     \tag{5}
\]
取行指标上的截断到 \(d\) 的距离函数 \(\psi\)，源上为零，目标上为 \(d\)。标量微分算子对每个行指标相同，与 \(e^{\lambda\psi}\) 交换。对称的耦合势仅跨相邻行且绝对行和一致有界。共轭后对称部分的变化按行和至多 \(C_s(\cosh\lambda-1)\le C_s'\lambda^2\) 于 \(0\le\lambda\le1\)。这也适用于任意 \(\delta\)，被减掉的插入有同样的距离与强度界。由 \(A_\delta\succeq0\)，积分半群范数微分不等式得 \(\|e^{\lambda\psi}e^{-tA_\delta}e^{-\lambda\psi}\|\le e^{C_s' t\lambda^2}\)。优化 \(\lambda\) 给 (5)。行内函数可依赖整份环境，空间估计只对行指标作共轭。

再用非负性控制长时间的尖峰。式 (2) 在 \({\rm Re}\,z>0\) 给出全纯延拓，由谱收缩和 (1) 受 \(M_i=C_s\sqrt{\tau h_i}\) 一致控制。一般地，若这样的非负实轴密度有质量 \(m\)、半平面界 \(M\)，则
\[
          f(t)\le C\,\frac m t[1+\log(2+tM/m)]\qquad(t>0).           \tag{6}
\]
在 \([t-t/4,t+t/4]\) 上以 \(t\) 为中心作 \(k\) 阶 Taylor 逼近。用半径 \(t/2\) 的圆盘，余项至多 \(2M\,2^{-k}\)。在缩放成 \([-1,1]\) 的区间，任意 \(k\) 次多项式在中心的值至多 \(C(k+1)\) 乘其绝对值积分。事实上以第二类 Chebyshev 多项式 \(U_j\) 和半圆权作正交展开，\(|U_j(0)|\le1\) 且 \(|U_j(x)|\sqrt{1-x^2}\le1\)，故重现核乘权后的上界至多 \(2(k+1)/\pi\)。用非负 \(f\) 的积分至多 \(m\) 并取 \(k=\lceil\log_2(2+tM/m)\rceil\) 即得 (6)。

在题设外窗 \(M_i/h_i\le C/\sqrt{\chi_Ru_R^2}=C/\sqrt{J_R}\le C'\)，其中 \(J_R=\chi_R^2/R^3\)。对 \(t\le c_0R^2/\log(2+R)\)，(1)、(2)、(5) 给 \(f_i/h_i=O(R^{-4})\)，可选固定 \(c_0>0\) 足够小。更长年龄用 (6) 即得 (4)。因此在两条独立的真实路径上，给定它们均在同一有效外部格点合格地访问过，分别均匀选取一次合格访问，二者年龄差落入任何给定长度 \(L\) 区间的概率至多为 (4) 右侧乘 \(L\)。不需要预定该区间的中心。

## 同步能承担多少原几何质量

现在允许两条路径使用不同的场和合格区间。记四阶几何实验的两份未归一化访问质量为 \(h_i^1,h_i^2\)。独立抽取两份记录，对每份的每个合格格点按 (2) 选取一次访问。用 \(N_J\) 表示共有且所选年龄差在区间 \(J\) 中的不同格点数。以两份响应测度的积取积分。由 (3)、时间平移和 Cauchy–Schwarz，
\[
 \int N_J\ \le C_s |J|\max_i\sqrt{h_i^1 h_i^2}
                \sqrt{(V_1+\tau_1)(V_2+\tau_2)}\le C_s' |J| .        \tag{7}
\]
这条上界即便把格点取在整张有限图也成立。取固定外窗、在严格记录上令两种场的 \(V_j\gtrsim1\)，原[空间下界 (6a)](response-intersection.md)表明以常数概率有至少 \(cJ_R\) 个共同强活动点。对任何预定的 \(|J|=o(J_R)\)，(7) 与 Markov 不等式表明，在仍有常数概率的同一实验中至少 \(cJ_R/2\) 个共同点的所选年龄差落在 \(J\) 之外。即使按所有共同点的期望占用作大小偏置，在有效外窗的 (4) 还给落入 \(J\) 的质量比例至多 \(C |J|[\log(2+R)]^2/R^2\)。

可进一步以同一真实自旋的单点回归校准每个场的取样强度。在 \(F_i^j=(C_{\mathbf h_j}a)_i\asymp u_R\) 的共用外窗点，独立以概率 \(c(F_i^j)^2/h_i^j\) 保留该路径所选的访问，取固定小 \(c>0\) 使概率至多一。零场中 \(F_i^2\) 正是给出一个物理自旋后解释的 \(Y\) 方差。一般场的单点方差还需除以 \(1-\langle\sigma_i\rangle^2\) 才等于回归方差。在此取带场交叉协方差的平方作统一权。若有效集合有正体密度，全部时差上的校准共点期望质量为 \(c^2\sum_i(F_i^1F_i^2)^2\asymp J_R\)。但 (3) 给任何区间
\[
    \int N_J^{\mathrm{cal}}\le
           C_s |J|\max_i \frac{(F_i^1F_i^2)^2}{\sqrt{h_i^1h_i^2}}
          \le C_s' |J|u_R^2 .                                       \tag{8}
\]
这对有界 \(J\) 为 \(O(R^{-1})=o(R^{-2/5}[\log(2+R)]^{-7/5})\)。校准后的原路径仍保留每次访问两侧的完整共同环境。这给[独立两腿的时差和式 (4)–(7)](shared-interaction.md)以外的一种真实共同访问检验。

对重复访问也有一项可计算的限制。把一个合格访问按其后还有几次合格访问编号，\(j=1\) 表示末次。置 \(B_i=P_i^* A_1^{-1}P_i=D_i(I+D_i)^{-1}\)，其中 \(A_1=A+P_iP_i^*\) 是本节的完全删标算子。第 \(j\) 个倒序访问的密度为
\[
       f_{i,j}(t)=\langle P_i B_i^{j-1}u_{i,1},e^{-tA}c\rangle,
 \qquad
       \sum_{j\ge1}\|B_i^{j-1}u_{i,1}\|^2
           =\langle w_i,(I+2D_i)^{-1}w_i\rangle\le h_i .             \tag{9}
\]
式中未来的相邻两次标记之间只传播被完全删标的半群，这是精确计数 \(j-1\) 次未来访问的展开。范数和由对 \(0\preceq B_i\prec I\) 求几何级数得到。用 (9) 在 (7) 中加入访问序号：对预定的非负矩阵 \(M=(M_{jk})\)，若它在 \(\ell^2\) 上有界，则把每个同点、时差在 \(J\) 的访问对按两访问的倒序号赋权 \(M_{jk}\)，其总期望至多为 (7) 右侧乘 \(\|M\|_{2\to2}\)。事实上每个时刻的序号向量范数至多 \(\sqrt{h_i}\|P_i^*e^{-tA}c\|\)，随后对两条路径在序号、地点和年龄上用 Schwarz。特别对所有 \(|j-k|\le m\) 的匹配，费用为 \(C_s(2m+1)|J|\)。没有限制倒序号差且给每一对重复访问单位权时，该全一矩阵的范数不再有界。对这份不同的原始计数，(7)–(9) 尚未给出同样的结论。

## 单路径中点的有符号自旋读数

同一份环境还能直接测量一条路径的两侧年龄相等时所携带的磁响应。现在用固定的两枚正读数 \(F,G\)，其连续提升记为 \(C_F,C_G\)。设 \(g_t^F=\nabla P_t C_F=e^{-tA}c_F,\ j_i^F(t)=\ell_i\cdot g_t^F\)，并用 \(H_t^F=\nabla^2 P_t C_F\) 表示在连续格点行上的 Hessian。对 \(T,d\ge0\) 有
\[
 \begin{aligned}
  2\int_T^\infty\left\{\sum_i\mathbb E_\rho[v_i j_i^F(t)j_i^G(t+d)]
                -\mathbb E_\rho[H_t^F:H_{t+d}^G]\right\}dt
   &=\operatorname{Cov}_\rho(C_F,P_{2T+d}C_G)
          -\langle c_F,e^{-(2T+d)A}c_G\rangle.                     \tag{10}
 \end{aligned}
\]
冒号是矩阵 Hilbert–Schmidt 内积。第一项是按真实访问切开的一条路径的两侧年龄之差为 \(d\) 的密度，包括共同环境的条件相关。当 \(d=0\) 时它是在时间中点标一处访问得到的密度，按 \(dt\) 积分，不把精确相等当作具有正概率的事件。第二项可从同一平稳扩散的条件读数计算。

证明是加权欧氏 Bochner 恒等式的直接积分。令 \(E(t)=\langle g_t^F,g_{t+d}^G\rangle\)。一形式的 Dirichlet 型给
\[
 E'(t)=-2\left\{\mathbb E[H_t^F:H_{t+d}^G]+E(t)
                          -\sum_i\mathbb E[v_i j_i^F(t)j_i^G(t+d)]\right\}.
\]
又 \(2\int_T^\infty E(t)dt=\operatorname{Cov}_\rho(C_F,P_{2T+d}C_G)\)，且 \(E(T)=\langle c_F,e^{-(2T+d)A}c_G\rangle\)。积分上式即得 (10)。有限盒的正谱隙及有界 Hessian 势保证上述型积分存在。也可先截断时间，对单个对角用非负 Hessian 平方和 \(\sum P_iP_i^*\preceq bI\) 控制，再极化。一般的局部二阶扩散恒等式见 [Bakry–Ledoux 的迭代 carré du champ](https://www.math.univ-toulouse.fr/~ledoux/LevyGromov.pdf)。

在 \(T=d=0,\ F=G=Y\) 时，右边正好是物理自旋方差 \(V\)，因为辅助高斯方差和常梯度能量相消。故未扣除 Hessian 的真实中点强度至少为 \(V/2\)。在 \(0\le d\le c\chi_R\) 且 \(V\ge c'>0\) 时，取 \(c\) 足够小也有固定正下界。事实上两年龄强度的内积变化至多 \(C_s\sqrt{(V+\tau)d\tau}\)，由 \(\sum_i v_i\ell_i\ell_i^\mathsf T\preceq b I\)、梯度能量耗散和 \(\|(P_d-I)\bar C\|_2^2\le d\tau\) 得出。

还能对实际局域三次力给出一个只含非负 Hessian 能量的判断。仍取 \(F=G=Y,\ T=d=0\)，以 \(Q=\int\sum_i\mathbb E[v_i(j_i^Y)^2]dt\)，\(S=\int\mathbb E\|H_t^Y\|_{\rm HS}^2dt\)，则 \(Q=V/2+S\)。固定充分大的 \(s\)，使[加一次访问权后的条件局域三阶公式 (1)–(2)](shared-interaction.md)中 \(\alpha_1\ge c_0>0\) 于所有有界单点场。记 \(u(p)=-(\tanh)'''(p)\)。在中点的两个真实导数上应用该条件公式，得
\[
  \int\sum_i\mathbb E[v_i u(p_i)(j_i^Y(t))^2]\,dt
                    \ge c_0 Q-C_s\sqrt{Q S}.                          \tag{11}
\]
事实上被微分的权正是 \((j_i^Y)^2\)，其沿 \(\ell_i/|\ell_i|^2\) 的导数为 \(2j_i^Y \hat\ell_i^\mathsf T H_t^Y\hat\ell_i\)，\(\hat\ell_i=\ell_i/|\ell_i|\)。条件原函数一致有界，且 \(\sum_i|\hat\ell_i^\mathsf T H_t^Y\hat\ell_i|^2\le (b/s^2)\|H_t^Y\|_{\rm HS}^2\)，因为 \(\sum_i\hat\ell_i\hat\ell_i^\mathsf T\preceq(b/s^2)I\)。对时间、格点与环境作一次 Schwarz 即得。于是 \(V\gtrsim1\) 时，要么真实同龄中点的局域三次恢复力有固定正的积分，要么平稳扩散的二阶空间导数能量 \(S\) 有固定正下界。这项选择还没有把任一支单独换成自旋四阶缺口。

对[分隔面实验](separating-plane.md)的两个磁化探针，比较零场与位于它们之间的单层稀疏正场。沿其原电流尺度，静态跨面协方差下降至少 \(c_h d_R\)，\(d_R=R^{-2/5}[\log(2+R)]^{-7/5}\)。在两场分别使用 (10)，只要 \(2T+d\le c_0R^2/\log(2+R)\)，其右侧与本场静态跨探针协方差的误差均为 \(o(d_R)\)。第一项用[分开端点的短时响应界 (3)](crossed-noise.md)，第二项用 (5) 作用于 \(c_F,c_G\)，两者支撑相距 \(\epsilon R\)。取充分小的固定 \(c_0\)，误差对整个时间范围及自由盒一致。由此即使只用 \(d=0\) 的真实中点，并把两侧年龄都截在 \(T\asymp R^2/\log R\) 以后，(10) 的两场净差也保持至少 \(c_h' d_R\)。对[四个分开体源的混合场差分](separated-deficit.md)可同样传递其 \(D_R\) 级首项。每个 \(R\) 先穷竭自由盒，静态读数取题面无限自由态。

这项同步读数已明确支付 Hessian 补偿项，并继承了静态幅度。原场的非高斯子列仍需对实际四点净响应给出尺度一致的正下界。
