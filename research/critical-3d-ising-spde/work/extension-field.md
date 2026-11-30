# 格点 Langevin 扩展通量的噪声与恢复力

2026-11-30，作者推导。在原最近邻 Ising 的站边 Langevin 扩散中，边布朗运动提供了一组与整个站点磁化读数独立的驱动。用其时间历史补入扩展通量所需的高斯量，可以使两个分离测试的噪声二次协变在每个有限格上严格为零。真实生成元的两枚漂移仍以正量耦合。对于 \(f(\lambda)=c^{-1}\lambda^\alpha,\ 1/2<\alpha<1\)，乘上 \(T_R=V_R/R^3\) 后，该耦合有显式正常数极限。剔除每一个瞬时线性观测之后，单单 \(\tanh\) 恢复力的非线性部分仍给固定正比例，见 (D4a)。这项动力结论对所选探针在原临界态直接成立。若 \(f\) 又是某个方差归一协方差极限的逆，同一构造将等时自反射量也消为零。原自旋的半格扩展与整格扩展之间，还有一个可用三阶 Hermite 读数在正时间测出的四阶修正，见 (5)、(D8)。

## 原格扩散上的驱动与漂移

使用已经构造的局域站边扩散，先取由完整立方格块组成的有限自由盒，最后固定 \(R\) 穷竭。把原稿中的辅助参数记为 \(s_0>1\)。在零场有
\[
 dz=(-z+Qm(z))\,dt+\sqrt2\,dW,\qquad
 m_i=\tanh(\ell_i\cdot z),\qquad \ell_i=Q_{\cdot,i}.
\]
对格点系数 \(a\)，\(C_a=c_a\cdot z\) 只取站点行且 \(c_a|_{\rm site}=a/s_0\)。正生成元记为 \(\mathcal H\)。精确恒等式为 \(\mathcal H C_a=C_a-\sum_i a_i m_i\) 及 \(\mathcal E(C_a,C_b)=s_0^{-2}\langle a,b\rangle_{\ell^2}\)。在任一时刻，给定原自旋，\(C_a\) 为其线性读数加独立高斯，所有三阶以上累积量与原自旋相同。[原格扩散的方程及平衡律](lattice-langevin.md)

边行内可给每个站点 \(x\) 分配一个正交单位向量 \(r_x\)，使 \(Q^\mathsf T r_x=0\)，且这一分配与本文的坐标镜面交换。构造只需要固定格距。用以 \(5\mathbb Z^3\) 为中心的 \(5^3\) 点立方格分块，每块的内部边上，端点无向关联矩阵的核有 \(300-124=176\) 维。秩为 \(124\)，因局域格连通且二分，矩阵转置的零空间在站点上仅为交错常数。在镜面对称的块上，站点表示有 \(75\) 个偶方向与 \(50\) 个奇方向。内部边的反射迹为 \(40\)，即中间一层的切向边数。站点空间的迹为 \(25\)，交错常数为偶，故边核的反射迹为 \(40-(25-1)=16\)。核的偶、奇维数分别为 \(96,80\)，足以将全部站点方向等距嵌入并保持镜面。其余块成对镜像分配即可。不同块的内部边互不相交。

于是 \(W_x^\circ=r_x\cdot W\) 是原方程中相互独立的标准布朗运动。瞬时边变量 \(\xi_x=r_x\cdot z\) 满足 \(d\xi_x=-\xi_xdt+\sqrt2\,dW_x^\circ\)。平衡密度为 \(e^{-|z|^2/2}\prod_i2\cosh(\ell_i\cdot z)\) 乘常数，正交分解使全部 \(\xi\) 独立于其正交补。后者的动力学闭合，包含全部站点行 \(C_a\) 和后验均值 \(m_i\)。这些过程也与整段 \(W^\circ\) 的增量独立，可直接取双边平稳版本。

取 (1) 的完全 Bernstein 函数 \(f\)，固定 \(q>0\)，令切线 \(\ell(\lambda)=f(q)+f'(q)(\lambda-q)\)、\(J=\ell-f\ge0\)。本文在此段对边列使用下标 \(\ell_i\)，无下标的 \(\ell\) 始终是这个仿射函数。设 \(A_R=R^2(-\Delta_{\rm lat})\)，有限图上用自由图 Laplacian。用上述已有的边驱动解
\[
 d\zeta=-K_R\zeta\,dt+\sqrt{2K_R}\,dW^\circ,\qquad
 K_R=\frac{\ell(A_R)+f(A_R)}{s_0^2 T_R},\qquad
 T_R=\frac{V_R}{R^3}.
 \tag{D1}
\]
当 \(f\) 非仿射时，\(\ell(0)>0\)，所以可从无限过去积分给出单位平衡协方差的解。给每一枚 \(g_R(x)=g(x/R)\) 的边界通量加上这一实际噪声带来的读数
\[
 u_g=f(A_R)g_R/\sqrt{V_R},\qquad
 \mathcal N_R(g)=C_{u_g}+Z_R(g),\qquad
 Z_R(g)=R^{-3/2}\langle J(A_R)^{1/2}g_R,\zeta\rangle .
 \tag{D2}
\]
\(Z_R\) 是原扩散的边驱动历史的线性函数。在给受力过程求生成元时使用闭合的状态 \((z^\perp,\zeta)\)，其中 \(z^\perp\) 是前段的正交补。两分量平稳、可逆且彼此独立。对任意格测试 \(g_R,h_R\)，整个过程的鞅二次协变精确为
\[
 \frac{d[\mathcal N_R(g),\mathcal N_R(h)]_t}{dt}
 =\frac{2}{s_0^2V_R}\langle g_R,\ell(A_R)^2h_R\rangle_{\ell^2}.
 \tag{D3}
\]
事实上原站点给 \(f(A_R)^2\)，补入项由 \(J(\ell+f)=\ell^2-f^2\) 给出。结果仅跨至多两条格边，固定宏观分离支撑的二次协变逐路径为零。在 (6) 的协方差子列，\(\mathcal N_R\) 的等时协方差趋于局域算子 \(\ell(-\Delta)\)。原站点附加的高斯方差为 \(O(1/T_R)\)，临界截断易感率发散给 \(T_R\to\infty\)。补入项的极限用 \(R^{-3}\langle g_R,J(A_R)h_R\rangle\to\langle g,J(-\Delta)h\rangle\)，由格 Fourier 符号及 \(J(\lambda)\le C(1+\lambda)\) 得到。

漂移协方差可以在同一扩散中算出。记 \(v_i(z)=\operatorname{sech}^2(\ell_i\cdot z)\)，无限体积平移不变量 \(\bar v=\mathbb E v_0\)。有限盒内有
\[
 \langle\mathcal H C_a,\mathcal H C_b\rangle
 =\mathbb E[\nabla C_a\cdot\nabla(\mathcal H C_b)]
 =\sum_i (s_0^{-2}-\mathbb E v_i)a_i b_i .
\]
无限体积中取 \(s_0\) 充分大而固定，\(c_0=s_0^{-2}-\bar v>0\)。给定其余自旋，\(p_i=\ell_i\cdot z\) 的密度正比于 \(\cosh p_i\) 乘方差 \(\lambda_i=s_0^2+\beta\deg(i)\)、中心为有界邻居场的高斯。显式归一化给 \(\mathbb E v_i\le e^{-\lambda_i/2}(\int\operatorname{sech}p\,dp)/\sqrt{2\pi\lambda_i}\)，统一于自由盒。[单点密度及其归一化](activated-spin-clock.md)

写 \(A=-\Delta\)，\(K_{g,h}(t)=\mathbb E[\mathcal N_R(g,0)\mathcal N_R(h,t)]\)，先穷竭自由盒。由于可逆性，以下也是两枚实际漂移的等时协方差
\[
 \begin{split}
 K_{g,h}''(0)
 &=\frac{c_0}{V_R}\langle g_R,f(A_R)^2h_R\rangle
 +\frac{\langle g_R,J(A_R)(\ell(A_R)+f(A_R))^2h_R\rangle}
              {s_0^4 R^3 T_R^2},\\
 T_R K_{g,h}''(0)&\longrightarrow c_0\langle g,f(A)^2h\rangle .
 \end{split}\tag{D4}
\]
最后一项的分子为 \(O_{g,h}(R^3)\)。所有涉及的乘子均为有限多项式增长，对固定光滑测试可由格 Fourier 符号与快速衰减控制。固定 \(R\) 穷竭时，(1) 的热公式先截断大、小时间，再用游走耦合给格系数的 \(\ell^1\) 收敛。边噪项的 \(\ell^2\) 收敛也可在固定格算子谱区间上用多项式逼近得到。站点处的 \(\mathbb Ev_i\) 只用局部平衡律的热力学极限。有限时滞的站点半群也可先截断为有限空间观测。原漂移有限程且每行有一致 Lipschitz 界，对有界时间作 Picard 迭代，每迭代一次仅增加固定格距，第 \(n\) 次以后在固定行的 \(L^2\) 余项为 \(O_t((C_{s_0}t)^n/n!)\)。初态每行的二阶矩由条件高斯表示一致有界，故有限观测的平稳两时分布可随自由盒穷竭传递。

把所有瞬时站点行、边行及 (D1) 的噪声坐标张成的线性闭包记为 \(\mathscr L\)，将两枚漂移都投影至 \(\mathscr L^\perp\)。其剩余力为 \(N_g=-(I-\Pi_{\mathscr L})\sum_i (u_g)_i m_i\)。\(z^\perp\) 之外的原边方向与物理站点独立，即使 (D1) 与这些边方向在同一时刻相关，它们也不参与 \(m\) 的线性预测。写 \(B=Q^\mathsf TQ\)、\(G=\operatorname{Cov}(\sigma)\)。有限盒内 \(\operatorname{Cov}(m)=G-\operatorname{diag}(\mathbb E v_i)\)、\(\operatorname{Cov}(m,z)=GQ^\mathsf T\)、\(\operatorname{Cov}(z)=I+QGQ^\mathsf T\)，分别由真实后验自旋的条件独立及 \(z=Q\sigma+\) 独立单位高斯得到。减去线性回归后，剩余协方差矩阵为
\[
 G-GQ^\mathsf T(I+QGQ^\mathsf T)^{-1}QG-\operatorname{diag}(\mathbb Ev_i)
   =(G^{-1}+B)^{-1}-\operatorname{diag}(\mathbb Ev_i).
\]
无限格可在平移谱中逐动量作同样的线性回归。有限线性组合在谱范数下的闭包允许逐动量投影，具体可将回归乘子先截断于 \(g_c\) 有界的集合，再在有限矩阵谱权重下逼近为三角多项式。对 \(g_c(k)=\widehat G(k)\) 得
\[
 \begin{split}
 n(k)&=\frac{g_c(k)}{1+B(k)g_c(k)}-\bar v,\qquad
 B(k)=s_0^2+\beta_c\big(6+2\textstyle\sum_i\cos k_i\big),\\
 T_R\,\mathbb E[N_g N_h]&\longrightarrow
       \left[(s_0^2+12\beta_c)^{-1}-\bar v\right]\langle g,f(A)^2 h\rangle .
 \end{split}\tag{D4a}
\]
这里使用 \(g_c(k)\to\infty\) 的全方向低频结论。原格动量轴夹界将 \(g_c(k)\) 从下界于 \(g_c(\|k\|_1e_1)-C\)，从上界于 \(g_c(\|k\|_\infty e_1)\)。若非增的轴函数在零点有界，配合其余区域的红外界便给出本质有界的 \(g_c\)。Parseval 将推出 \(\operatorname{Var}M_R(\varphi)/\sum_x \varphi_R(x)^2\) 一致有界，与临界 \(\chi_R\to\infty\) 及 \(V_R\asymp R^3\chi_R\) 矛盾。于是 \(n(k)\) 在零点趋于 (D4a) 中的常数，且全谱有界。用 Fourier 缩放和格测试的快速衰减即得 (D4a)。前述单点估计保证该常数在固定大 \(s_0\) 下为正。其与 (D4) 系数的比值在 \(s_0\to\infty\) 时趋一。[原格临界动量轴夹界](coulomb-rate.md)

在有限盒中还可计算这个剩余力与真实站点 Wick 三次的配对。对任意 \(a\) 写 \(Y=a\cdot\sigma\)、\(H_3(C_a)=C_a^3-3\operatorname{Var}(C_a)C_a\)、\(\mathbf k_i=\kappa_4(\sigma_i,Y,Y,Y)\)，则
\[
 \mathbb E[N_g H_3(C_a)]=-u_g^\mathsf T(I+GB)^{-1}\mathbf k .
 \tag{D4b}
\]
给定 \(z\) 或给定 \(\sigma\) 分别积分，就有 \(\mathbb E[mH_3(C_a)]=\mathbf k\)。又有 \(\mathbb E[zH_3(C_a)]=Q\mathbf k\)，因为 \(z=Q\sigma+\) 独立高斯，独立高斯向量的四阶累积量为零。将这两个配对带入同一线性回归，再用 \(I-GQ^\mathsf T(I+QGQ^\mathsf T)^{-1}Q=(I+GB)^{-1}\) 得 (D4b)。从而实际非线性力的两点下界与它对立方磁化的作用可以分别量化。

令 \(h=\theta g,\ g\ge0,\ g\ne0\) 支撑紧含于正侧，并取 \(f(\lambda)=c^{-1}\lambda^\alpha\)、\(1/2<\alpha<1\)、\(c>0\)。此时 \(p=2\alpha\in(1,2)\)，有
\[
 m_{g,\alpha}:=\langle g,f(A)^2\theta g\rangle
 =\frac{c^{-2}}{\Gamma(-p)}
   \int_0^\infty u^{-1-p}\langle g,e^{-uA}\theta g\rangle\,du>0 .
 \tag{D5}
\]
这里 \(\Gamma(-p)>0\)，通常谱积分中的 \(-I+uA\) 两项在分离支撑上精确为零。相同公式的格积分在距离超过一条边时也严格为正。特别地，(D4a) 中非线性力贡献的正量在时间中也能维持。后验 \(m_u\) 的梯度为 \(Q(v_i u_i)_i\)，线性预测的梯度为 \(Q(G^{-1}+B)^{-1}u\)。两者的型范数均至多为 \(C_{s_0}\|u\|_{\ell^2}\)，利用 \((G^{-1}+B)^{-1}\le s_0^{-2}I\)。无限格用同一有界乘子。因此 \(\mathcal E(N_g)=O_g(1/T_R)\)，谱 Schwarz 给 \(|\mathbb E[N_g(0)N_{\theta g}(t)]-\mathbb E[N_g N_{\theta g}]|\le C_gt/T_R\)。结合 (D4a)–(D5)，对某个固定小 \(t_0>0\)，所有充分大的 \(R\) 都有
\[
   \inf_{0\le t\le t_0}T_R\,\mathbb E[N_g(0)N_{\theta g}(t)]>c_g>0 .
 \tag{D5a}
\]

总漂移在线性通量本身的两时读数中还给出下式。对所有充分大的 \(R\)，有固定 \(t_*>0\)、\(b_g>0\) 使
\[
 K_{g,\theta g}(t)-K_{g,\theta g}(0)\ \ge\ b_g\, t^2/T_R
                      \qquad(0<t\le t_*).
 \tag{D6}
\]
一阶导数由 (D3) 与可逆性给零。三阶导数可用 \(\mathcal E(\mathcal H C_{u_g})\le C_{s_0}\sum_i (u_g)_i^2=O_g(1/T_R)\) 控制，因 \(\nabla(\mathcal H C_a)=c_a-Q(v_i a_i)_i\) 且 \(\|Q\|\) 一致有界。两测试的有符号配对用谱 Schwarz 后，所有 \(t\ge0\) 都受相应自身三阶谱矩的几何平均控制。边噪的自身三阶谱矩为 \(O_g(T_R^{-3})\)。在小固定 \(t_*\) 使用 Taylor 积分余项和 (D4)–(D5) 即得 (D6)。等时极限的收敛速度可以慢于 \(1/T_R\)，式 (D6) 比较同一 \(R\) 的两个时滞。

也可只用瞬时边变量 \(\xi\) 代替 (D1) 的 \(\zeta\)。这样无需保留历史，等时补入相同的协方差 \(J\)。但在 (6) 且 \(f\) 非仿射时，记 (7) 给出的 \(k>0\)，这套真实速率一 OU 的反射协方差为
\[
 K_{g,\theta g}^{\rm inst}(t)
    =-k(1-e^{-t})+o(1)+O_g(t/T_R).
 \tag{D7}
\]
原站点配对在时间 \(t\) 内至多变化 \(t\mathcal E(C_{u_g})=O_g(t/T_R)\)，边过程的配对准确乘 \(e^{-t}\)，且其等时值趋于 \(k\)。所以 \(1\ll t\ll T_R\) 已产生固定负偏差。即使给历史滤波以统一慢速率 \(\gamma\)，(D7) 中也仅将 \(e^{-t}\) 换成 \(e^{-\gamma t}\)。若要在全部 \(t=o(T_R)\) 保留等时相消，必要且充分的是 \(\gamma_R T_R=O(1)\)。若该乘积沿子列无界，取 \(t_R=\sqrt{T_R/\gamma_R}=o(T_R)\) 即见必要性。单位方差下，以同一真实边布朗运动从过去生成的速率 \(\gamma\) 滤波与原瞬时 \(\xi\) 的相关系数为 \(2\sqrt{\gamma}/(1+\gamma)\)，由两个指数核内积直接算出。故当 \(\gamma_R=O(1/T_R)\)，这份补入噪声的方差中趋一的比例须从过去恢复。动量相关的 (D1) 还准确落实了 (D3) 所要求的局域驱动协方差。

## 原格构造

记 \(V_R=\mu M_R(\varphi)^2\)、\(Y_R=M_R(\varphi)/\sqrt{V_R}\)、\(D_R=3-\mu Y_R^4\)。对格点系数 \(v\) 简写 \(X_R(v)=V_R^{-1/2}\sum_x v(x)\sigma_x\)。设 \(L=-\Delta_{\rm lat}\)、\(A_R=R^2L\)、\(H=\{x_1>0\}\)，镜面反射记作 \(\theta\)，在随机变量上记作 \(\Theta\)。固定 \(0\ne g\in C_c^\infty(H)\)、\(g\ge0\)，写 \(g_R(x)=g(x/R)\)。取
\[
 f(\lambda)=a+b\lambda+
       \int_{(0,\infty)}\frac{\lambda}{\lambda+t}\,\eta(dt)
  =a+b\lambda+\int_0^\infty(1-e^{-u\lambda})\,\pi(du).
 \tag{1}
\]
这里 \(a,b\ge0\)、\(\eta\ge0\)、\(\int(1+t)^{-1}\eta(dt)<\infty\)，且 \(\pi(du)=du\int t e^{-tu}\eta(dt)\)。以下镜面修正的正下界要求 \(\eta\ne0\)。这些函数也有一维弦的局域扩展。[Kwaśnicki–Mucha 的扩展定理](https://arxiv.org/abs/1707.02475)

定义整格通量、Dirichlet 半格通量及二者之差
\[
 F_R=X_R(f(A_R)g_R),\qquad
 B_R=X_R\big(\mathbf1_H f(A_R)(g_R-\theta g_R)\big),\qquad
 B_R-F_R=X_R(b_R).
 \tag{2}
\]
在原坐标镜面杀死最近邻连续时间游走，其热半群由反对称延拓准确给出。因为步长为一，游走从 \(H\) 进入负侧前必经镜面。故 \(B_R\) 是用真正半格 Dirichlet 算子 \(A_R^D\) 对 \(g_R|_H\) 施加 \(f\) 后的自旋读数。式 (1) 提供了逐质量的直接实现。每个 \(u_{R,t}=(A_R+t)^{-1}g_R\) 解格上局域方程 \((A_R+t)u_{R,t}=g_R\)，相应通量系数是 \(g_R-tu_{R,t}\)。相同构造可在半格进行。所有系数完全由确定性算子和测试给出。

特别地，对 \(f(\lambda)=\lambda^s,\ 0<s<1\)，在真实格点变量上增加连续坐标 \(y>0\)，定义
\[
 U_R(y,g)=X_R\!\left(\frac1{\Gamma(s)}
       \int_0^\infty v^{s-1}e^{-v}e^{-y^2 A_R/(4v)}g_R\,dv\right).
 \tag{3}
\]
对测试取该积分与对原自旋先取游走平均给相同读数。系数解 \(\partial_y(y^{1-2s}\partial_y U)=y^{1-2s}A_R U\)，边值为 \(g_R\)。有 \(F_R=-c_s\lim_{y\downarrow0}y^{1-2s}\partial_y U_R(y,g)\)，其中 \(c_s=2^{2s-1}\Gamma(s)/\Gamma(1-s)\)。这由热半群公式或对每个谱值解 Bessel 方程得到。在固定 \(R\)，\(A_R\) 在 \(\ell^1\) 上有界，公式的系数及通量可在 \(\ell^1\) 中取极限。用 \(A_R^D\) 取代 \(A_R\) 即得到只读正侧自旋的同一扩展。[Caffarelli–Silvestre](https://arxiv.org/abs/math/0608640) · [Stinga–Torrea 的半群公式](https://arxiv.org/abs/0910.2569)

## 镜面修正的二点与四点下界

对所有充分大的 \(R\)，\(b_R\) 关于镜面为偶，且
\[
 b_R(x)=
 \begin{cases}
   -f(A_R)\theta g_R(x),&x\in H,\\
   -f(A_R)g_R(x),&x\notin H.
 \end{cases}
 \qquad
 b_R(x)\ge0,\qquad
 \inf_{x/R\in K}b_R(x)\ge c_{K,f,g}>0
 \tag{4}
\]
对每个固定紧集 \(K\) 成立。镜面上的两种表达相等。每一侧所用的输入均在相反开半空间，距镜面有正的宏观余量。于是 \(a+bA_R\) 对 (4) 的贡献为零，剩下的是 \(\int e^{-uA_R}(\theta g_R)(x)\,\pi(du)\) 或其镜像。取 \(0<u_0<u_1<\infty\) 使该区间有正 \(\pi\) 质量。在此区间及任一紧空间集上，格热流一致趋于连续热流。可从 Fourier 乘子 \(\exp[-4uR^2\sum_i\sin^2(k_i/(2R))]\) 作用于取样的光滑函数得到，也可用游走中心极限定理。连续热流在这些紧集上有严格正的最小值。这证明 (4)。

给任一固定非负非零的 \(h\in C_c^\infty(\mathbb R^3)\)，写 \(Y_{R,h}=X_R(h_R)\)。有只依赖固定测试及 \(f\) 的常数，使
\[
 \begin{split}
 c&\le\mu[(B_R-F_R)Y_{R,h}]\le C,\\
 cD_R&\le-\kappa_4(B_R-F_R,Y_{R,h},Y_{R,h},Y_{R,h})\le C D_R .
 \end{split} \tag{5}
\]
其中 \(h\) 可完全放在与 \(g\) 相反的一侧。证明中，(4) 给 \(b_R\ge c_h h_R\)。用原二点函数及原核 \(-\kappa_4(\sigma_{x_1},\ldots,\sigma_{x_4})\) 的逐项非负性，便从下控制两行。固定个格平移的 \(h\) 正平台可覆盖 \(\varphi\) 的支撑，反向覆盖亦成立。因此 \(\mu Y_{R,h}^2\asymp1\) 且 \(-\kappa_4(Y_{R,h},Y_{R,h},Y_{R,h},Y_{R,h})\asymp D_R\)。四点处用正系数四次根的三角不等式。[四点比较与平台覆盖](separated-deficit.md)

为证上界，对任一系数取绝对值后分别用二点平方根、正四点四次根计量，并包括 \(X_R\) 的归一化。任一固定支撑、绝对值一致有界的宏观测试族在这两种计量中的上界为 \(C\) 和 \(CD_R^{1/4}\)。相同估计对 \(g_R,A_Rg_R\) 及其任意格平移成立。热半群是格平移的凸平均。小时间用
\[
 |(I-e^{-uA_R})g_R|
       \le\int_0^u e^{-vA_R}|A_Rg_R|\,dv ,
\]
大时间用 \(|g_R|+e^{-uA_R}|g_R|\)。由 \(\int(1\wedge u)\pi(du)<\infty\)，式 (1) 对 \(|f(A_R)g_R|\) 给出相同的两种上界，也就控制其两个镜面截取之和 \(b_R\)。正四线性式的混合值至多为四个四次根计量之积的常数倍，得到 (5)。相同论证容许对三枚读数用不同的正测试，上界沿用，且下界保留相应四线性核的比较。例如 \(b_R\ge c_\varphi\varphi_R\)，逐项给 \(-\kappa_4(B_R-F_R,Y_{R,h_1},Y_{R,h_2},Y_{R,h_3})\ge c_\varphi[-\kappa_4(Y_R,Y_{R,h_1},Y_{R,h_2},Y_{R,h_3})]\)。

## 不可由半空间自旋预测的通量

现在只假定沿所考察的尺度，方差归一二点形式在紧光滑测试上收敛到 Fourier 乘子 \(C(A)\)，其中 \(A=-\Delta\)，
\[
 C(\lambda)=d+\int_{[0,\infty)}\frac{\rho(dt)}{\lambda+t}>0,\quad
 d\ge0,\quad \rho\ge0,\quad
 \int(1+t)^{-1}\rho(dt)<\infty,\qquad f(\lambda)=C(\lambda)^{-1}.
 \tag{6}
\]
这是一个明示的子列前提。Stieltjes 函数的非零倒数有 (1) 的表示。比例常数已包括在 \(C\) 内，以下二点推论也适用于有该协方差的非高斯场。[Schilling–Song–Vondraček，定理 7.3](https://www.degruyterbrill.com/document/doi/10.1515/9783110269338.16/html)

二点收敛传给 (2) 的整格通量。上节的小、大时间界可在普通 \(L^2(\mu)\) 中一致删去 \(u\downarrow0\) 和 \(u\uparrow\infty\) 的积分尾。在紧时间区间，格热半群给游走终点平移的混合。删去 \(|x|/R>M\) 的终点代价 \(O(u/M^2)\)，因为每个被平移的读数有一致范数。其余平移对组成紧测试族，利用 \(g\) 的一阶导数界和平台覆盖可将二点收敛提升为平移参数上一致收敛。游走终点的弱收敛遂同时给一枚或两枚热测试的连续极限。\(A_Rg_R\) 用连续二阶差分公式处理。于是对任意紧光滑的 \(h\) 有
\[
 \begin{split}
 \lim\mu[F_R X_R(h_R)]&=\langle g,h\rangle,\\
 v:=\lim\mu F_R^2&=\langle g,f(A)g\rangle,\\
 \lim\mu[(\Theta F_R)F_R]
  &=\langle\theta g,f(A)g\rangle
    =-\int_{(0,\infty)}t\,\langle\theta g,(A+t)^{-1}g\rangle\,\eta(dt)
     =:-k .
 \end{split} \tag{7}
\]
每个分辨率的 Yukawa 核 \(e^{-\sqrt t|x-y|}/(4\pi|x-y|)\) 在分开的两片支撑间严格为正。故 \(f\) 非仿射时 \(k>0\)。式 (7) 的积分可先截断，再用 (1) 的形式收敛。若 \(h\ge0\) 非零且支撑于负侧，(5) 与 (7) 给 \(\liminf\mu[B_R X_R(h_R)]>0\)。正侧反射 Schwarz 不等式和 \(X_R(\theta h_R)\) 一致有界的二阶矩进而给 \(\liminf\mu[(\Theta B_R)B_R]>0\)。

对别的半空间实现也有定量约束。写 \(\mathscr F_+=\sigma(\sigma_x:x_1\ge0)\)，则沿 (6) 的尺度
\[
 \liminf_R \big\|F_R-\mu[F_R\mid\mathscr F_+]\big\|_2
       \ \ge\ \frac{\sqrt{v+k}-\sqrt{v-k}}2>0\qquad(\eta\ne0).
 \tag{8}
\]
事实上，对实随机变量 \(W\) 写 \(W^\pm=(W\pm\Theta W)/2\)。每个 \(W\in L^2(\mathscr F_+)\) 满足 \(\|W^+\|_2\ge\|W^-\|_2\)，这是原格的镜面正性。反三角不等式与两子空间正交性给
\(\sqrt2\|F_R-W\|_2\ge\|F_R^-\|_2-\|F_R^+\|_2\)。由 (7)，右边趋于 \((\sqrt{v+k}-\sqrt{v-k})/\sqrt2\)。取最优条件期望得到 (8)。

经典归一的局域格 Laplacian 也可直接与 (7) 对照。若 \(e_R(g)\) 为其自反射量，在 (6) 的尺度，\(e_R(g)/(V_R/R^5)\to\int_{[0,\infty)}t^2\langle\theta g,(A+t)^{-1}g\rangle\,\rho(dt)\)。可先截断质量积分，再在分开的两片支撑间把每一枚 Laplacian 换成 \(-t\)，因为 Yukawa 核的接触项为零。若质量支撑中有正质量，该极限严格为正。写 \(S_R=\chi_R/R^2\)。已有尾界因此给 \(\sum_{\{j\ge a:\, e_{2^j}(g)\ge\delta V_{2^j}/2^{5j}\}}S_{2^j}\le C_g S_{2^a}/\delta\)，其依据是 \(V_R/R^5\asymp S_R\)。此代价在 \(S_{2^j}\) 几何衰减时可以全尺度支付。[原格 Laplacian 的反射尾界](reflection-tail.md)

## 半格扩展的 Hermite 响应

对 (5) 的 \(h\)，在原站点扩散中取 \(a=h_R/\sqrt{V_R}\)、\(b=b_R/\sqrt{V_R}\)，令 \(H_3(C_a)=C_a^3-3\,\mathbb E C_a^2\,C_a\)。给定原自旋时，联合读数的额外噪声为独立高斯，故 \(-\mathbb E[C_b H_3(C_a)]\) 恰为 (5) 的四阶量。现在两枚读数放在不同的真实时间。有 \(c_1,c_2>0\)，对所有充分大的 \(R\) 及 \(0\le t\le c_1 T_R D_R\)，
\[
 -\mathbb E\!\left[C_b(0)\,H_3(C_a(t))\right]\ge c_2D_R .
 \tag{D8}
\]
事实上 \(\mathcal E(C_b)=O(1/T_R)\)，由 (4) 的两片表达及 \(\|f(A_R)g_R\|_{\ell^2}^2=O(R^3)\) 得到。另有 \(\mathcal E(H_3(C_a))=9|c_a|^2\operatorname{Var}(C_a^2)=O(1/T_R)\)，利用正探针的 Ising 四阶矩界及站点高斯读数。谱 Schwarz 于是将两时配对的改变界为 \(Ct/T_R\)，同 (5) 合用即得。一阶时间导数在零点还精确消失，因为 \(\mathcal E(C_b,H_3(C_a))=3(c_a\cdot c_b)\mathbb E[C_a^2-\mathbb E C_a^2]=0\)。在原电流给出 \(\chi_R\ge c R^{3/2}\)、\(D_R\ge c R^{-2/5}[\log(2+R)]^{-7/5}\) 的尺度上，(D8) 至少维持到 \(c'R^{11/10}[\log(2+R)]^{-7/5}\) 的原扩散时间。[尺度与空间探针的转移](separated-deficit.md)

(D1) 加入的噪声在任意时滞与这枚站点 Hermite 多项式独立。因此 (D3) 对驱动的精确补齐也保留了 (D8) 中的物理四阶问题。(D4)–(D6) 确定了分离的漂移耦合及其时间尺度，正的 Binder 上极限仍需要从原非线性恢复力取得独立于 \(D_R\) 的下界。
