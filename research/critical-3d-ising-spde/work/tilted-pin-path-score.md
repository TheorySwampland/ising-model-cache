# 一条单钳场轨迹要观察多久才能辨认原磁四点

2026-12-01。对于固定刚度、磁腿质量校准的一枚角钳，已知一张平衡场图与匹配高斯图的总变差同阶于原缺口 \(d=D_R\)。在同一制备下连续观察一条轨迹，有效的单位时间信息是 \(d^2/N\)，其中 \(N\asymp R^3\) 为辅助盒的站数。下文给出首项常数以及只需空间平均与角点两条实曲线的检验。路径定理针对每时刻用原有场 Ising 条件磁化作漂移的边际 Langevin 方程，另给真正硬自旋与白噪声同时运动时可转移的均值恒等式。[单钳平衡的首阶似然 (5)–(8)](tilted-harmonic-memory.md) · [两种时钟及沿常数方向的导数 (5)](tilted-local-rejection.md)

## 逐站非线性力

原自旋取题面的无限体积临界自由态 \(\mu\)。令 \(a_i=\varphi(i/R)/\sqrt{V_R},\ Y=\sum a_i\sigma_i,\ \mu Y^2=1,\ P_{ij}=a_i a_j\mu(\sigma_i\sigma_j),\ \pi=P\mathbf1\)。取角钳 \(x\) 在源外，\(L\) 是辅助盒上的 Neumann 图 Laplace，固定刚度 \(K\) 取原单钳定理的范围。置
\[
 B=KL+\operatorname{diag}\pi+e_xe_x^{\mathsf T},\quad M=B-P,\quad
 \Delta(H)=H^{\mathsf T}PH/2-\log\mu e^{\sum_i a_iH_i\sigma_i},\quad T=N^{-1}\sum_i H_i .
\]
以 \({\sf Q}=N(0,M^{-1})\) 和 \(d{\sf P}\propto e^{-\Delta}d{\sf Q}\) 记软源与原硬源的场边际。记 \(v=E_{\sf Q}T^2=1+g_{*,R}\)，它随 \(R\) 趋于有限正数。将原四根亏损的权写成
\[
 b_{ijkl}=-a_i a_j a_k a_l\,\kappa_\mu(\sigma_i,\sigma_j,\sigma_k,\sigma_l),
 \qquad q_i=\sum_{jkl}b_{ijkl},\qquad h_R=N\sum_i q_i^2/d^2 .
\]
有 \(q_i\ge0,\ \sum_iq_i=d,\ 1\le h_R\le C_\varphi\)。沿任意 \(R\to\infty,\ d\to0\) 的序列，以下估计对 \({\sf P}\) 和 \({\sf Q}\) 同时成立：
\[
 E\left\|\nabla\Delta(H)-\tfrac16 T^3 q\right\|_2^2
                         =o(d^2/N).                                      \tag{1}
\]
已有的常数方向导数是 \(\mathbf1^{\mathsf T}\nabla\Delta\)。路径似然要对每站的力先平方再加，因而还须控制各站的剩余力。

先在平移不变的原态上固定一根。令 \(b\ge0\) 为有限个 \(a\) 的平移的固定倍数之和，使它同时上盖所有 \(|z|_\infty\le R\) 的 \(\tau_z a\)。可由原探针的正平台覆盖其平移支撑构造这份 \(b\)。原四点正锥三角不等式给 \(-\kappa_4(b\cdot\sigma)\le C d\)，Lee–Yang 系数给 \(\kappa_6(b\cdot\sigma)\le C d^{3/2}\)。对每个 \(i\) 把 \(a\) 的已标根 \(i\) 和源一起平移，将 \(O(N)\) 个不同的根在 \(b\) 上的正权相加。四、六阶 Ursell 的符号给
\[
          q_i\le C d/N,\qquad
       a_i\,\kappa_\mu(\sigma_i,Y,Y,Y,Y,Y)\le C d^{3/2}/N.              \tag{2}
\]
此处只平移原自旋的核。单钳高斯场不具有平移不变性。[平移覆盖与原四点正锥](separated-deficit.md) · [Ursell 符号和含标根的系数](dipole-connected-vertex.md)

为证明 (1)，先将 \(\partial_i\Delta\) 的三次主部记为 \(D_i(H)=\sum b_{ijkl}H_jH_kH_l/6\)。对每一 \(\|z\|_\infty\le1\) 在复线 \(H+s z,\ |s|\le1\) 上使用原有符号磁压的四阶展开。在 \({\cal B}([a(|H|+1)]^4)\le c\) 上，Cauchy 给一阶导数余项至多为该四根总权的 \(3/2\) 次幂，常数对 \(z\) 一致。\({\cal B}\) 是未乘源的正四点核。取全部 \(z\) 的上确界便是逐站误差的 \(\ell^1\) 范数。在补集可用 \(\|\nabla\Delta\|_1\le2\sum_j\pi_j|H_j|\)，由带符号场的逐项协方差比较沿场射线积分即得。逐站场矩一致有界，而该四根总权在每个固定 \(L^p\) 中为 \(O_p(d)\)。用高阶矩处理补集即有
\[
                 E\sum_i|\partial_i\Delta-D_i|\le C d^{3/2}.             \tag{3}
\]
这一步沿用实轴导数的原解析圆盘，只将统一方向从常值扩为单位立方。[原展开 (7)](tilted-harmonic-memory.md) · [常数方向的 Cauchy 估计](tilted-local-rejection.md)

还需逐站排除高峰。以 \(r_{ij}=1-\operatorname{Cov}_{\mu_{aH}}(\sigma_i,\sigma_j)/G_{ij}\) 记有符号磁跳拒绝率。对 \(u\in[0,1]\)，沿用完整电流分量 \(C\)、其删域二点损失 \(b_C\)、四点损失 \(\delta d_C\) 和条件分量律 \(Q_{ij}\)。原估计 (8) 的逐对证明，在对 \(j\) 加和以前给
\[
 \|r_{ij}(uH)\|_p
        \le C_p\{E_{Q_{ij}}(b_C+\delta d_C)+d^{3/2}\}.
\]
确实二次项按正删域核求和、四次差按正 Ursell 差求和；其余按两域四根包络的 \(3/2\) 次幂控制，缩放 \(u\) 不增成本。对未归一的源方向 \(ta\) 展开同一逐对分量公式至 \(t^4\)，其二、四阶系数分别给 \(P_{ij}E b_C=\tfrac12\sum_{kl}b_{ijkl}\) 和 \(P_{ij}E(12 b_C^2+2\delta d_C)=a_i a_j\kappa_\mu(\sigma_i,\sigma_j,Y,Y,Y,Y)\)。结合 (2)、\(\pi_i\le C/N\)、Hölder 以及
\(\partial_i\Delta(H)=\int_0^1\sum_j P_{ij}r_{ij}(uH)H_j\,du\)，得到 \(\|\partial_i\Delta\|_p+\|D_i\|_p\le C_p d/N\)。这些分量公式可先在有限自由自旋盒使用，再对固定源穷竭。给独立均匀站点 \(I\)，由 (3) 可知 \(N|\partial_I\Delta-D_I|/d\) 的一阶矩趋零，每个固定高阶矩有界。插值给 \(E\|\nabla\Delta-D\|_2^2=o(d^2/N)\)。[逐端点删域估计 (1)、(4)、(8)](tilted-physical-killing.md)

最后在固定根 \(i\) 后按 \(b_{ijkl}/q_i\) 独立抽两组三根，根权取 \(q_i^2\)；零权站可跳过。取 \({\sf Q}\) 的原分解 \(H_j=T+\eta_j\)，\(\eta\) 是零空间平均的高斯网。组内近根的不归一权除以 \(\sum q_i^2\) 后至多 \(C r^3/(Nd)\)，因为 \(q_i\le Cd/N\) 且已有的无条件四根近距估计适用。跨组根 \(j,j'\) 共享同一根 \(i\)；写 \(q_{ij}=\sum_{kl}b_{ijkl}\le2\pi_i\pi_j\le C/N^2\)，有
\[
 \sum_i\sum_{|j-j'|\le r}q_{ij}q_{ij'}\le C d r^3/N^2 .
\]
靠近角点也只付同阶或更小的归一质量。取 \(r\to\infty,\ r^3=o(Nd)\)，这是原硬自旋下界 \(Nd\gtrsim\chi_R\to\infty\) 允许的。其余不同根的 \(\eta\) 之间、及它们与 \(T\) 的协方差一致趋零。按 Wick 配对，对这六个根用原单钳磁压的远根估计，便有 \(E_{\sf Q}\|D-T^3q/6\|_2^2=o(\sum q_i^2)\)。归一残量所有固定阶矩均由逐站场矩及正的根权一致上盖，单时总变差 \(O(d)\) 把结论送到 \({\sf P}\)。这证完 (1)。[分离根的协方差与真实场的转移](tilted-harmonic-memory.md)

## 一次长时间观测

两种实验均从各自平衡起步、使用站点独立白噪声 \(\sqrt2\,dW\)。匹配高斯方程的漂移是 \(-MH\)，原 Ising 条件磁化驱动的漂移是 \(-MH-\nabla\Delta(H)\)。记 \(\mathbb P_\tau,\mathbb Q_\tau\) 为观察至时间 \(\tau=\tau_R\) 的整条路径律。两个方向的相对熵都满足
\[
 D_{\rm KL}(\mathbb P_\tau\Vert\mathbb Q_\tau)
    =d^2[v^4/12+o(1)]
       +\tau\,{d^2\over N}\,[5v^3 h_R/48+o(1)],                         \tag{4}
\]
反向交换两律亦是此式。在 \(\tau d^2/N\to s\in(0,\infty)\) 时，取 \(h_R\to h,\ v\to v_\infty\) 的任一子列，令 \(J=5v_\infty^3h/24\)。则
\[
 \left.\log{d\mathbb P_\tau\over d\mathbb Q_\tau}\right|_{\mathbb Q_\tau}
       \Longrightarrow N(-sJ/2,sJ),\qquad
 \|\mathbb P_\tau-\mathbb Q_\tau\|_{\rm TV}
       \longrightarrow 2\Phi(\sqrt{sJ}/2)-1 .                          \tag{5}
\]
在小于该尺度的 \(\tau d^2/N\to0\) 情形，总变差趋零；若 \(\tau d^2/N\to\infty\)，总变差趋一。

Girsanov 公式使两个方向的熵分别等于各自初态熵加 \(\tau E\|\nabla\Delta\|^2/4\)，期望取相应平衡律。每个有限 \(R,\tau\) 上的两项漂移为全局 Lipschitz 且至多线性增长，可由停时局部化及非爆炸取得路径密度。(1)、原初态熵和 \(E T^6=15v^3+o(1)\) 给 (4)。在高斯路径下对数似然为初态对数比加连续鞅减其二次变差的一半。鞅的二次变差是 \(\tfrac12\int_0^\tau\|\nabla\Delta\|^2dt\)，由 (1) 和平稳性可在 \(L^1\) 中换成 \((\sum q_i^2/72)\int_0^\tau T^6dt\)，当 \(s\) 有限费用为 \(o(1)\)。高斯时钟的谱隙至少 \(c_K/N\)，因为单钳 Green 矩阵各元有界。因此时间平均 \(T^6\) 的方差至多 \(C_K N/\tau\)。鞅中心极限定理给 (5) 首式，初态比在该尺度可忽略。总变差正好为 \(E_{\mathbb Q}(1-e^{\log(d\mathbb P/d\mathbb Q)})_+\)，所以有界连续收敛即给其极限。大时间下也可截取任意固定 \(s\) 的起始时间窗，再令 \(s\) 增大。

## 只记录平均场与角点

定义一条可由两条实记录算出的曲线及其 Itô 积分，
\[
 dI(t)={N\,dT(t)+H_x(t)\,dt\over\sqrt{2N}},\qquad
 U_\tau=-{1\over\sqrt{15v^3\tau}}\int_0^\tau T(t)^3\,dI(t).
                                                                            \tag{6}
\]
在 \(\mathbb Q\) 中 \(I-I(0)\) 是标准布朗运动；在 \(\mathbb P\) 中其附加漂移为 \(-\ell(H)/\sqrt{2N}\)，\(\ell=\mathbf1^{\mathsf T}\nabla\Delta\)。旧的沿常数方向导数给 \(\ell=dT^3/6+o_{L^p}(d)\)。在 \(\tau d^2/N\to s\in(0,\infty)\) 时，\(U_\tau\) 在高斯源和硬源下分别趋于均值为零和 \(\sqrt{5s v_\infty^3/24}\) 的单位方差正态。真实边际时钟也有谱隙 \(\ge c_K/N\)，因为其 Hessian 按半正定序至少为 \(KL+e_xe_x^{\mathsf T}\)；用 Brascamp–Lieb 方差界即可。在两律下时间平均 \(T^6\) 都趋于 \(15v_\infty^3\)，鞅部分用同一个中心极限定理，漂移误差由平稳 \(L^p\) 界支付。故仅这一个统计已达到整条路径极限信息的 \(1/h\) 份额，构造时不需要知道四根剖面 \(q\)。当 \(\tau d^2/N\to\infty\) 时，两条实记录也能以趋一概率区分两种实验。[校准 Hessian 及 Dirichlet 比较](tilted-local-rejection.md) · [Brascamp–Lieb 方差界的矩阵形式](https://link.springer.com/article/10.1007/s00220-019-03553-x)

在每站硬自旋仍按真实热浴运动的局域联合时钟中，同一 \(dI\) 的额外漂移为 \((Y-\pi^{\mathsf T}H)/\sqrt{2N}\)。平稳给定当时的 \(H\)，这个漂移的条件均值正是 \(-\ell(H)/\sqrt{2N}\)。因此 (6) 的期望与边际 Langevin 在每个有限尺度和任意时长都精确相同。还可消去随机积分，
\[
 \sqrt{2N}\int_0^\tau T^3\,dI
       ={N\over4}(T_\tau^4-T_0^4)+\int_0^\tau(T^3H_x-3T^2)\,dt .
                                                                            \tag{7}
\]
真实联合时钟的路径方差还含同一份硬自旋的多时相关，(4)–(5) 的路径律及 (6) 的正态误差目前只对边际 Langevin 证得。若能沿无界尺度证明在 \(O(N)\) 的边际时间内这两条曲线已有固定辨识力，(4) 便推出原非高斯子列。这项大尺度下界仍缺。

## 从轨迹读出四根的空间剖面

把归一单根密度写作 \(\rho_i=Nq_i/d\)。它在宏观尺度平滑，独立于 \(d\) 消失的快慢。对任一固定阶的离散差分 \(\nabla^j\)，有
\[
       \sup_i|\nabla^j\rho_i|\le C_{j,\varphi}R^{-j}.                    \tag{8}
\]
事实上将已标根平移一个格距，可用原核的平移不变性把变化全写到四份源的共同平移上。反复作差，每一项是四个移位源的差分乘积，各因子阶数之和为 \(j\)。原 \(\varphi\) 的光滑紧支撑使其逐点绝对值由 (2) 的同一有限平移包络乘 \(C_j R^{-j}\) 上盖。再作 (2) 的已标根求和即得 (8)。这里只需要原核的平移与固定探针的光滑性。

令 \(w_\ell=\sqrt N\,v_\ell\) 为对站点均匀概率归一的 Neumann 余弦，\(w_0=1,\ c_\ell=\sum_i w_{\ell,i}q_i/d\)。把源放在辅助盒内并距边界固定比例，保持单钳网的原几何。对离散 Laplace 反复作分部求和，由 (8) 及余弦本征值，对于每个固定 \(p\) 有
\[
       \sum_\ell c_\ell^2=h_R,\qquad
       \sum_{|\ell|>m}c_\ell^2\le C_p m^{-2p}.
\]
所有选定的模式可事先规定。将 (6) 换成
\[
 dI_\ell={w_\ell^{\mathsf T}(dH+MH\,dt)\over\sqrt{2N}},\qquad
 U_{\ell,\tau}=-{\int_0^\tau T^3\,dI_\ell\over\sqrt{15v^3\tau}} .
                                                                            \tag{9}
\]
每个通道只需 \(w_\ell^{\mathsf T}H,(M w_\ell)^{\mathsf T}H\) 和公共平均 \(T\)。在 \(\tau d^2/N\to s\in(0,\infty)\) 时，任意固定组 \(U_{\ell,\tau}\) 在两律下都有单位协方差的联合正态近似。高斯源均值为零，硬源均值在 \(o(1)\) 内为 \(\sqrt{5s v_\infty^3/24}\,(c_\ell)_\ell\)。由 (1)，投影漂移的积分误差在此时间窗为 \(o_{\mathbb P}(1)\)；相互正交的白噪声给对角鞅变差，各对角共用同一个 \(T^6\) 时间平均。这便证明上述联合结论，允许沿子列取 \(c_\ell\) 的极限。在 \(|\ell|\le m\) 中沿 \(c_\ell\) 投影作阈值判决，得到 (5) 的判别优势，至多损失 \(C_{p,s}m^{-2p}+o(1)\)，因 \(c_0=1\)。这给可预选的有限通道数，判决权重由已标单根的真实剖面确定。

在更长的硬源路径中还能反求这个剖面。对每个保留通道取
\[
       \widehat{d c_\ell}=-6\sqrt{2N}\,
                   {\int_0^\tau T^3\,dI_\ell\over\int_0^\tau T^6\,dt}.
                                                                            \tag{10}
\]
如 \(m\to\infty,\ m^3=o(\tau d^2/N)\)，这些估计作余弦合成并将其余系数置零，在站点均匀概率的 \(L^2\) 范数中以 \(o_{\mathbb P}(d)\) 的误差恢复 \(Nq_i\)。零模也直接估计 \(d\)。证明用 (1) 和 Parseval 将所有通道的漂移误差一起以 \(o_{\mathbb P}(d)\) 控制，截断尾由 (8) 控制。所有保留鞅的二阶误差求和是 \(O(Nm^3/\tau)\)，时间分母除以 \(\tau\) 收敛到 \(15v_\infty^3\)。这个读法只输入已知局域矩阵和实际场曲线。它估计原四根的一根空间边际；四根的联合几何仍需电流或多源读数。

## 原热浴中需要估计的两枚磁化

对真实硬自旋与场同时运动的同一条平稳轨迹，可以把额外的时间方差精确定位。令 \(l=\mathbf1/N,\ X_i=a_i\sigma_i\) 并定义
\[
 m=l^{\mathsf T}B^{-1}X,\quad n=e_x^{\mathsf T}B^{-1}X,\quad
 c=l^{\mathsf T}B^{-1}l,\quad b=l^{\mathsf T}B^{-1}e_x,\qquad
 A(\sigma)=n(m^3+3cm)+3(b-1)(m^2+c).
\]
这两枚带权磁化的权只用已知的局域弹簧矩阵。给定硬自旋后 \(H\sim N(B^{-1}X,B^{-1})\)，故 \(A(\sigma)=E[T^3H_x-3T^2\mid\sigma]\)。对任何 \(\tau>0\)，有
\[
 \left\|{\sqrt{2N}\over\tau}\int_0^\tau T^3\,dI
            -{1\over\tau}\int_0^\tau A(\sigma_u)\,du\right\|_2
       \le C_K\left[\sqrt{N/\tau}+N/\tau\right].                         \tag{11}
\]
式 (11) 取真正的原热浴与 Langevin 联合时钟，常数对原自旋的外部体积一致。证明令 \(F=T^3H_x-3T^2,\ V=F-A\)。给任何生成元的测试 \(g\)，条件均值为零使 \(\langle V,g\rangle=\langle V,g-E(g\mid\sigma)\rangle\)。给定自旋的高斯 Poincaré 不等式以及 \(\|B^{-1}\|\le C_K N\) 给 \(|\langle V,g\rangle|^2\le C_K N E\sum_i|\partial_{H_i}g|^2\)。这里 \(\|V\|_2\le C_K\) 由原平稳场矩控制，右端由完整过程的 Dirichlet 形式上盖到常数倍。因而 \(V\) 的逆生成元平方范数 \(\langle V,\mathcal H^{-1}V\rangle\le C_KN\)。由平稳自相关的谱积分可知其时间平均的方差 \(\le 2 C_K N/\tau\)。(7) 的端点差另付 \(C_K N/\tau\) 的二范数，即得 (11)。这些界不要求临界硬自旋有正谱隙。

例如若沿某段尺度，中心化 \(A\) 在全联合生成元下满足 \(\langle A-EA,\mathcal H^{-1}(A-EA)\rangle\le C N\)，两条现场曲线在 \(\tau d^2/N\to\infty\) 时也能在真热浴上以趋一概率认出这个 \(d\) 阶均值。反之，\(F\) 的同一逆生成元范数若比 \(N\) 大任意倍，\(A\) 的范数也有相同首阶，由逆生成元的三角不等式及上述 \(V\) 的界即得。故硬自旋更新带来的额外低频方差，已归结为两枚指定磁化在同一动力上的一个四次读数。
