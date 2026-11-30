# 有限范围高斯分解中的四点流与真实热浴

2026-11-30，作者推导。对原临界自旋的方差归一化探针 \(Y=a\cdot\sigma\)，在一个秩一高斯协方差步内逐步打开 \(tY^2/2\)。令 \(D\) 为原 Binder 缺口，\(d_t\) 为中间自旋律按自身方差计算的缺口。在 \(0\le t\le1\) 上，\(d_t\asymp D/(1-t+\sqrt D)^2\)。特别地 \(d_1\ge12/25\)，即使原缺口趋零亦然。另一有限范围的正半定协方差步能将全过程精确倒转。两个步骤的算子范数都是 \(O(\chi_R^{-1})\)。在真实的倾斜逐点热浴中，去掉线性回归的恢复力读出这个非消失的中间四点量，磁化自相关也在其自然时钟上出现固定正的单指数偏差。从中间尺度比较回原自旋时，除去四条方差因子的四点系数在这段流程内始终与 \(D\) 同阶。[题面](../input/problem.md) · [原格点 Langevin 表示](lattice-langevin.md) · [临界 Curie–Weiss 扰动的文献先例](https://arxiv.org/abs/2111.05146)

## 原自旋的秩一热流

先取有限自由盒中的任意零场铁磁 Ising 律 \(\mu\)，以及非零的非负自旋权重 \(a\)，归一到 \(\mu Y^2=1\)。令

\[
 d\mu_t=\frac{e^{tY^2/2}}{\mu(e^{tY^2/2})}\,d\mu,\qquad
 V_t=\mu_t Y^2,\qquad A_t=-\kappa_{4,t}(Y),\qquad
 d_t=A_t/V_t^2,\qquad D=d_0.
\]

这保留全部原键，并在 \(i\ne j\) 增加 \(ta_i a_j\) 的铁磁对耦合。其生成函数 \(K_t(h)=\log\mu_t e^{hY}\) 满足精确的秩一 Polchinski 方程

\[
 2\partial_t K_t(h)=K_t''(h)+K_t'(h)^2-K_t''(0).                  \tag{1}
\]

这是把 \(e^{tY^2/2}\) 对 \(t\) 求导所得，也等于对与 \(Y\) 耦合的一个标量高斯增量积分。于 \(h=0\) 求二阶、四阶导数给

\[
 V_t'=V_t^2-\tfrac12 A_t,\qquad
 A_t'=4V_tA_t-\tfrac12\kappa_{6,t}(Y).                             \tag{2}
\]

有限图的 Lee–Yang 乘积可写成 \(e^{g h^2/2}\prod_j(1+p_jh^2/2)\)，其中 \(g,p_j\ge0\)，\(g+\sum_jp_j=V_t\)。有限自旋和的整函数为指数型，有限图上可取 \(g=0\)。因此 \(A_t=3\sum_jp_j^2>0\)、\(\kappa_{6,t}=30\sum_jp_j^3\)。所有 \(t\ge0\) 的中间律均适用这一乘积。令 \(ds=V_tdt\)，分别用 \(\sum p_j^3\le(\sum p_j^2)^{3/2}\) 和 \((\sum p_j^2)^2\le V_t\sum p_j^3\)，得到

\[
 2d_t+d_t^2-\frac{5}{\sqrt3}d_t^{3/2}
 \ \le\ \frac{d d_t}{ds}
 =2d_t+d_t^2-\frac{\kappa_{6,t}}{2V_t^3}
 \ \le\ 2d_t-\frac23 d_t^2.                                         \tag{3}
\]

通常的矩不等式给 \(d_t\le2\)。式 (3) 的左端在 \(0<d_t<4/3\) 严格为正。这给出小四点系数沿这一高斯模式的增长方向。[带权 Lee–Yang 零点](https://arxiv.org/pdf/2207.12247#page=2) · [同一探针的乘积参数](ordinary-field-chain.md)

## 临界扰动处的显式下界

对任意上述有限图，有

\[
 \boxed{\displaystyle d_1\ \ge\ \frac{12}{(5-\sqrt{3D})^2}\ \ge\ \frac{12}{25}.}       \tag{4}
\]

写 \(B=\sqrt{A/3}\)、\(w=B/V=\sqrt{d/3}\)、\(\theta=\sum_jp_j^3/(\sum_jp_j^2)^{3/2}\le1\)。式 (2) 给 \(V'=V^2-3B^2/2\)、\(B'=2VB-5\theta B^2/2\)。选用在原模型和比较方程中均由零走到一的坐标 \(u=1-(1-t)V_t\)。确实 \((1/V)'=-1+3w^2/2\)，故 \(0\le u\le1\)，而

\[
 \frac{du}{ds}=u+(1-u)\frac32w^2>0,\qquad
 \frac{dw}{du}\ \ge\
 \frac{w(1-w)(1-3w/2)}{u+(1-u)3w^2/2}.                              \tag{5}
\]

右侧在 \(w>0\) 局部 Lipschitz。用相同初值 \(p=\sqrt{D/3}>0\) 解等号方程，即在 \((V,B)\) 方程中取 \(\theta=1\)。若 \(b=V-B\)，该比较方程化为 \(b'=b^2\)、\(B'=2bB-B^2/2\)。设 \(b_0=1-p\)，显式解为

\[
 b(t)=\frac{b_0}{1-b_0t},\qquad
 B(t)=\frac{p}{(1-b_0t)(1-b_0t+pt/2)}.
\]

这个解也有 \(u(0)=0,u(1)=1\)，且在两端间严格递增，因 \((1/V)'=-1+3w^2/2\) 及 (5) 的第一式同样成立。初值 \(p\le\sqrt{2/3}<1\) 保证解始终有限且为正。比较解在 \(u=1\) 的 \(w\) 等于 \(2/(5-3p)\)。对 (5) 用标量微分比较，原解的 \(w(1)\) 至少为此值，即得 (4)。比较方程仅用了 Lee–Yang 零点的三次幂和上界。

## 全窗口的方差与四点系数

对每个 \(0\le t\le1\)，用绝对常数有

\[
 \boxed{\displaystyle
 V_t^{-1}\asymp(1-t)+\sqrt D,\qquad
 d_t\asymp\frac{D}{((1-t)+\sqrt D)^2},\qquad
 \frac{A_t}{V_t^4}\asymp D.}                                        \tag{6}
\]

证明中取 \(h=1/8\)。在 \(d_t\le h\) 的区段，(3) 给 \(d d_t/ds\ge (11/10)d_t\)。置 \(g_t=A_t/V_t^4\)，由 (2) 得

\[
 \frac{d}{ds}\log g_t=2d_t-\frac{\kappa_{6,t}}{2A_t V_t},\qquad
 \left|\frac{d}{ds}\log g_t\right|\le C\sqrt{d_t}.                 \tag{7}
\]

若 \(D<h\)，记第一次到达 \(h\) 的时刻为 \(\tau\)。式 (4) 给 \(\tau<1\)。截至 \(\tau\)，(3) 的增长率将 \(\int_0^{s(t)}\sqrt d\,ds\) 上盖于 \(C\sqrt{d_t}\)，故 \(g_t=D\exp[O(\sqrt{d_t})]\)。写 \(y_t=1/V_t\)，有 \(y_t'=-(1-d_t/2)\)、\(y_t\ge1-t\) 和 \(d_t\asymp D/y_t^2\)。于是 \(y_t\gtrsim\sqrt D\)，并且

\[
 0\le y_t-(1-t)=\tfrac12\int_0^t d_v\,dv
 \le C D\int_0^t y_v^{-2}\,dv\le C D/y_t .                         \tag{8}
\]

最后一步使用 \(-y_v'\ge1-h/2\)。这证明截至 \(\tau\) 的 (6)。在 \(\tau\) 有 \(y_\tau\asymp\sqrt D\)、\(1-\tau\le y_\tau\)。由 (3) 在 \(h\) 的严格正导数，以后 \(h\le d_t\le2\)。因此

\[
 \tfrac h2 y_\tau\le y_\tau-(1-h/2)(1-\tau)\le y_t\le y_\tau\qquad (\tau\le t\le1),
\]

得到后段的 (6)。若 \(D\ge h\)，全程都有 \(h\le d_t\le2\)、\(h/2\le y_t\le1\)，同样给出结论。对于 \(\sqrt D/(1-t)\to0\) 的尺度，(7)–(8) 还给 \(V_t=(1-t)^{-1}[1+O(D/(1-t)^2)]\) 与 \(d_t=D(1-t)^{-2}[1+O(\sqrt D/(1-t))]\)。

在题面的无限自由态，先对每个固定 \(R\) 用有限盒自身的方差归一化，再穷竭。这时 \(a\) 的支撑固定，各有限盒探针都有同一个有界包络，二次倾斜的配分函数与所有所用矩均收敛。故 (1)–(8) 适用于规定的热力学极限。尤其 \(A_1\asymp D^{-1}\)，而 \(A_1/V_1^4\asymp D\)。

## 真实热浴的三阶检验

设 \(L=\sum_i a_i^2\)、\(a_*=\max_i a_i\)、\(X=Y/\sqrt{V_t}\)、\(H_3(x)=x^3-3x\)、\(T_t=V_t/L\)。在原格点上按 \(\mu_t\) 的真实单点条件律作热浴，取邻居决定的有界更新速率 \(k_i=\cosh^2 u_i\)，其中 \(u_i=\beta_c\sum_{j\sim i}\sigma_j\)。这一可逆时钟已用于从普通外场初态识别平均漂移。这里在每个中间态直接检验其平稳生成元。写 \(\mathcal A_t\) 为该生成元的负值，\(\gamma_t=T_t\langle\mathcal A_tX,X\rangle_{\mu_t}\)。对题面的大尺度，统一于 \(0\le t\le1\)，有

\[
 \boxed{\displaystyle
 \big\langle T_t\mathcal A_t X-\gamma_t X,H_3(X)\big\rangle_{\mu_t}
       =d_t[1+O_\varphi(R^{-1/2})],\qquad
 \gamma_t=1+O_\varphi(R^{-1/2}).}                                  \tag{9}
\]

特别地，在临界二次倾斜态，去掉线性回归后的恢复力有至少 \(12/25-o(1)\) 的正三阶投影。把 (9) 的读数再乘 \(V_t^{-2}\)，全窗口内所得量均与原临界缺口同阶。[可逆邻域时钟](local-clock.md)

令 \(W_i=Y-a_i\sigma_i\)、\(b_i=a_i/\sqrt{V_t}\)、\(v_i=\operatorname{sech}^2(u_i+t a_iW_i)\)。因为 \(k_i\) 在更新 \(i\) 时保持固定，热浴的条件协方差公式给

\[
 \begin{aligned}
 \gamma_t&=\sum_i\frac{a_i^2}{L}\,\mu_t(k_i v_i),\\
 T_t\langle\mathcal A_t X,H_3(X)\rangle
 &=\sum_i\frac{a_i^2}{L}\,\mu_t\!\left[k_i v_i
       \big(3(W_i/\sqrt{V_t})^2+b_i^2-3\big)\right].
 \end{aligned}                                                       \tag{10}
\]

这里第二行使用 \((H_3(x+b)-H_3(x-b))/2=b(3x^2+b^2-3)\)。一致有 \(|k_i v_i-1|\le C t a_i|W_i|\)，因为 \(u_i\) 有界且 \(\operatorname{sech}^2\) 的导数有界。每个中间态都满足 \(\mu_t X^2=1\)、\(\mu_t X^4\le3\)，以及 \(V_t\ge1\)、\(0\le b_i\le1\)。用 \(W_i/\sqrt{V_t}=X-b_i\sigma_i\) 在 (10) 中替换，得到 \(|\gamma_t-1|+T_t|\langle\mathcal A_t X,H_3(X)\rangle|\le C a_*\sqrt{V_t}\)。又有 \(\langle X,H_3(X)\rangle=-d_t\)。按 (6)，\(a_*\sqrt{V_t}/d_t\le C a_*/D\)。原有硬自旋估计 \(D\ge 3/[4(\sum_i a_i)^2]\)、\(\sum_i a_i\le C_\varphi R^{5/6}\) 及 \(a_*\le C_\varphi R^{-13/6}\) 给 \(a_*/D\le C_\varphi R^{-1/2}\)，从而得到 (9)。[探针的硬上界与临界方差，式 (3)](path-entropy.md)

同一临界扰动点还有**通常速率一**的结论。令 \(q=\mu[\operatorname{sech}^2(\beta_c\sum_{j\sim0}\sigma_j)]>0\)。此时 (10) 中取 \(k_i=1\)。由于 \(a_*\sum_i a_i=o(1)\)，每项 \(v_i\) 都与 \(\operatorname{sech}^2 u_i\) 一致相差 \(o(1)\)。在 \(\mu_1\) 下，已有的加权局域平均估计给 \(\sum_i(a_i^2/L)\operatorname{sech}^2 u_i\to q\) 于 \(L^2\)。用 \(\mu_1X^4\le3\) 将该平均同 \(3X^2-3\) 配对，再用 (10) 及 \(\max b_i\to0\) 得 \(\gamma_1=q+o(1)\) 和 \(T_1\langle\mathcal A_1 X,H_3(X)\rangle=o(1)\)。因此通常时钟的 (9) 左边等于 \(q d_1+o(1)\)，下极限至少为 \(12q/25\)。[在倾斜平衡态下的局域读数，第一节](flip-likelihood.md)

真实轨迹也保留非零异时四点。对上述两种热浴均令 \(P_s=e^{-s\mathcal A_t}\)，\(\Pi_\lambda=\mathbf1_{[0,\lambda]}(\mathcal A_t)\)。有

\[
 \begin{aligned}
 |\langle P_sX,H_3(X)\rangle+d_t|&\le C s/T_t,\\
 |\langle\Pi_\lambda X,\Pi_\lambda H_3(X)\rangle+d_t|&\le C/(\lambda T_t).
 \end{aligned}                                                       \tag{11}
\]

确实，条件方差公式、以上三次多项式的离散导数及 \(\mu_t X^4\le3\) 给 \(\langle X,\mathcal A_t X\rangle+\langle H_3(X),\mathcal A_t H_3(X)\rangle\le C/T_t\)。对两个能量作 Cauchy–Schwarz，然后在谱表示中用 \(1-e^{-sz}\le sz\) 或 \(\mathbf1_{z>\lambda}\le z/\lambda\)，就得到 (11)。在 \(t=1\)，首行左侧内的未平移配对就是真实平稳轨迹的 \(\kappa(X_s,X_0,X_0,X_0)\)。对某个 \(c>0\)，所有 \(s\le cT_1\) 的这一累积量均至多 \(-6/25\)。取 \(\lambda=C'/T_1\) 且 \(C'\) 充分大，低频投影同样保留该界。这里 \(T_1\asymp \chi_R/\sqrt D\) 与已知固定区间回返所需的最小时钟同阶。两种可逆动力学都可在无限格点直接取有界率的平稳过程，给定 \(R\) 后附加场只依赖有限个格点，上述柱函数的 Dirichlet 公式继续成立。[倾斜热浴的回返必要时间，式 (6)–(7)](path-entropy.md)

这个三阶检验还强制真实磁化自相关在同一时钟上偏离单指数。令 \(\mathcal B=T_t\mathcal A_t\)、\(C_t(s)=\langle e^{-s\mathcal B}X,X\rangle\)，使 \(C_t(0)=1\)、\(C_t'(0)=-\gamma_t\)。在邻域时钟的整个 \(0\le t\le1\) 窗口，以及通常时钟的 \(t=1\) 处，对每个紧区间 \(I\subset(0,\infty)\) 都有

\[
 C_t(s)-e^{-\gamma_t s}\ \ge\ c_I d_t^2\qquad (s\in I)             \tag{11a}
\]

对充分大 \(R\) 一致成立。取 \(U=H_3(X)+d_tX\)，则 \(\langle X,U\rangle=0\)。上面的生成元检验给 \(\eta=\langle\mathcal B X,U\rangle\ge c d_t\)。置 \(n=\|U\|_2^2+\langle\mathcal B U,U\rangle\)。式 (11) 的能量估计及标准化 Lee–Yang 读数的统一六阶矩给 \(0<n\le C\)。具体说，乘积公式给 \(\mu_t e^{hX}\le e^{h^2/2}\)，故各固定绝对矩均有界。将 \(\langle X,(1+\mathcal B)^{-1}X\rangle\) 的变分公式限制在 \(X,U\) 的张成空间，直接消去 \(U\) 的系数得到

\[
 \langle X,(1+\mathcal B)^{-1}X\rangle
 \ge\frac{1}{1+\gamma_t-\eta^2/n}
 \ge\frac{1}{1+\gamma_t}+\frac{\eta^2}{n(1+\gamma_t)^2}.
\]

最后在 \(X\) 的谱概率测度上使用其均值 \(\gamma_t\)。若 \(r(z)=1/(1+z)\)、\(f_s(z)=e^{-sz}\)，则 \(z\ge0\) 上 \(f_s(z)-f_s(\gamma)-f_s'(\gamma)(z-\gamma)\) 从下控制 \(c_I[r(z)-r(\gamma)-r'(\gamma)(z-\gamma)]\)，一致于 \(s\in I\) 和上述有界的 \(\gamma=\gamma_t\)。两余项之比在 \(z=\gamma\) 连续延拓为正的二阶导数比，\(z\to\infty\) 时一致趋于 \(s e^{-s\gamma}(1+\gamma)^2>0\)，余下紧区间用严格凸性。积分即给 (11a)。因此在 \(t=1\) 和每个固定正时滞 \(sT_1\)，自相关比其初始斜率确定的单指数至少高出一个正常数。原临界态在这条估计右边保留的是 \(D^2\)。

## 倾斜热浴的有效漂移与布朗鞅

在假设 \(D\to0\) 的序列上，令 \(\epsilon=(D/3)^{1/4}\)、\(Z=\epsilon Y\)、\(T=(L\epsilon^2)^{-1}\)。以下只在 \(t=1\) 的真实平稳热浴中取物理时间 \(Ts\)。用原零场 Lee–Yang 权重定义 \(z_j=p_j/\epsilon^2\)、\(\alpha_R=\sum_j z_j^2\delta_{z_j}\)。沿 \(\alpha_R\Rightarrow\alpha\) 的子列，记

\[
 F_\alpha(0)=0,\qquad F_\alpha'(x)=\frac{x^3}{2}
       \int_{[0,1]}\frac{\alpha(dz)}{1+zx^2/2},\qquad
 \rho_\alpha(x)=\frac{e^{-F_\alpha(x)}}{\int e^{-F_\alpha(y)}dy}.
\]

此时 \(Z\) 的平稳单时律趋于 \(\rho_\alpha(x)dx\)。事实上对辅助量 \(H=Y+N\)，其中 \(N\) 与倾斜自旋独立且标准正态，\(\epsilon H\) 的密度正比于 \(e^{-F_{\alpha_R}}\)，这是原零场乘积公式。未归一化密度由 \((1+x^2/2)e^{-x^2/2}\) 上盖，且 \(\epsilon N\to0\)。以下对通常时钟取 \(q_k=q\)，对邻域时钟取 \(q_k=1\)。任意 \(f\in C_c^2(\mathbb R)\) 有

\[
 T\langle\mathcal A_1 Z,f(Z)\rangle_{\mu_1}
 \longrightarrow q_k\int f'(x)\rho_\alpha(x)\,dx
 =q_k\int F_\alpha'(x) f(x)\rho_\alpha(x)\,dx .                     \tag{11b}
\]

在有限尺度，上式左边的条件协方差公式是以 \(a_i^2/L\) 加权的 \(k_iv_i\) 乘以 \(f\) 在 \(\epsilon W_i\pm\epsilon a_i\) 的中心差商。差商与 \(f'(Z)\) 一致相差至多 \(2\|f''\|_\infty\epsilon a_*\)。如 (10) 所证，加权平均的 \(k_iv_i\) 在 \(L^1(\mu_1)\) 中趋于 \(q_k\)。故得 (11b)。这把同一势函数的三次漂移直接测在原格点单自旋热浴的零时滞导数上。[辅助量的势函数与刷新链极限，式 (4)](ordinary-field-chain.md) · [密度包络，式 (1)](path-entropy.md)

实际翻转轨迹的 Dynkin 鞅

\[
 M_R(s)=Z(\sigma_{Ts})-Z(\sigma_0)+\int_0^{Ts}\mathcal A_1Z(\sigma_v)\,dv
 \quad\Longrightarrow\quad \sqrt{2q_k}\,B_s                           \tag{11c}
\]

在每个有界时间区间成立，且极限布朗运动与初始的 \(\rho_\alpha\) 读数独立。若 \(c_i=[1-\sigma_i\tanh(u_i+a_iW_i)]/2\)，宏观时间的可预测二次变差速率为 \(4\sum_i(a_i^2/L)k_i c_i\)。把 \(c_i\) 中的 \(a_i W_i\) 去掉一致只花费 \(O(a_*\sum_i a_i)=o(1)\)。余下是有界的固定星形读数，其加权平均在倾斜平衡态的 \(L^2\) 中趋于零场均值。给定邻居求该均值，得到二次变差速率的极限 \(2q_k\)。平稳性使累计二次变差一致于有界时间区间在 \(L^1\) 逼近 \(2q_ks\)。跳幅至多 \(2\epsilon a_*\to0\)，鞅功能中心极限定理给出 (11c)。用有界非负初值函数对路径律加权，鞅性质保持，二次变差仍依概率收敛，据此得到与初值独立。

完整读数 \(Z(\sigma_{Ts})\) 也有连续的子列极限。平稳可逆性把其相对初值的增量写成前向 Dynkin 鞅及同一区间上逆向 Dynkin 鞅增量差的一半，两者分别由 (11c) 连续紧，跳时左右极限的最大差趋零。式 (11b) 检验的是只给定当下磁化读数的弱漂移。给定整段磁化历史后的漂移仍可能依赖隐藏的格点自旋，目前只能在辅助刷新链中识别相应的闭合一维方程。[真实轨迹的前后向分解，式 (6)](path-entropy.md) · [局域翻转读数的平稳集中](flip-likelihood.md)

## 正半定协方差步的返回

令 \(S=\operatorname{supp}a\)、\(L=\|a\|_2^2\)，\(I_S\) 是 \(S\) 的坐标投影。格点 Langevin 提升先积分所有原最近邻键行，保留方差尚待分解的格点高斯行。自旋边际此时已经是原 \(\mu\)。在格点变量中依次加入独立高斯增量，取其与自旋耦合的物理协方差为

\[
 C_1=aa^{\mathsf T},\qquad C_2=L I_S-aa^{\mathsf T}.                \tag{12}
\]

二者均正半定，算子范数至多 \(L\)，且在距离超过 \(\operatorname{diam}(S)=O(R)\) 时核为零。可直接从固定提升的格点行方差 \(s^2 I\) 中拨出 \(L I_S\)，余下对角协方差以后积分。对题面充分大尺度 \(L\asymp\chi_R^{-1}\to0\)。在第一步累计到 \(t C_1\) 时，完成平方给出上述 \(\mu_t\)。全部 \(C_1\) 后再累计 \(r C_2\)，则自旋边际恰为 \(\mu_{1-r}\)，因为 \(\sigma^{\mathsf T}I_S\sigma=|S|\)。全部中间边际都是铁磁自旋律。若原 \(D\to0\)，两个步骤各自使 \(A_t\) 的总变差至少达到 \(c/D\)，第二步末端的净缺口精确回到 \(D\)。[提升的格点与键行](lattice-langevin.md) · [探针系数的范数](sparse-tilt.md)

对一般有限图，这种自由度来自对角相互作用的不可观测性。以 \(\tfrac12\sigma^{\mathsf T}J\sigma\) 为指数耦合，任意有限范围的分段 \(C^1\) 对称相互作用路径 \(J(r)\) 都可以用独立高斯增量实现，其协方差导数取

\[
 \dot C(r)=\dot J(r)+\|\dot J(r)\|_{2\to2}I\succeq0.               \tag{13}
\]

从 \(J(0)\) 起步，积分到任意 \(r\) 的自旋律就是耦合 \(J(r)\) 的自旋律。闭合相互作用路径的总新增协方差为对角矩阵。反之，若要求各协方差增量逐项非负，且总非对角耦合只有原最近邻键，所有增量在非最近邻的异点对上逐项为零。[Ising 对角项与 Polchinski 方程的原始应用](https://arxiv.org/abs/2202.02301)

这个现象也可在纯最近邻的中间模型上观测。沿每条自由盒内的边 \(xy\) 先加 \(\delta(e_x+e_y)(e_x+e_y)^{\mathsf T}\)，再加 \(\delta(e_x-e_y)(e_x-e_y)^{\mathsf T}\)。各阶段对所有键同时操作，两个阶段的算子范数均至多 \(12\delta\)，其核的范围均为一。中间逆温度依次走过 \(\beta_c,\beta_c+\delta,\beta_c\)。对每个固定 \(\delta>0\) 先穷竭自由盒，有序区的平移不变自由态是等权正负纯相混合。由各纯相的遍历性，\(M_R(\varphi)/\sum_x\varphi(x/R)\) 在两相中分别趋于 \(\pm m(\beta_c+\delta)\)，其中 \(m>0\)。光滑正权的结论由阶梯函数逼近各长方体平均得到，且原读数绝对值至多一。因此中间的方差归一化缺口趋于二。按 \(\delta=1/k\) 作缓慢对角选择，可令 \(\delta_R\downarrow0\)，仍使中间缺口趋于二。每个 \(R\) 的两个端点始终为原题的精确临界自旋。[有序区自由态的纯相分解](https://arxiv.org/abs/math/0409079)

式 (6)、(9) 允许从临界二次倾斜态的真实热浴测量除去四条方差因子的系数，并按常数双向传回原模型。式 (12)–(13) 表明仅有高斯增量的正半定性、有限作用范围和中间铁磁性时，中间的归一化四点下界可以在返回原模型时消失。还需让式 (9) 的恢复力乘 \(V_1^{-2}\) 后在一串原尺度上保持正量，或独立证明同一时钟上的倾斜有界区间占用下界。
