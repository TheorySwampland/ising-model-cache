# 弱重叠标签后验的异层磁响应与物理时钟

2026-11-30，作者推导。假设原单层 Binder 缺口在严格三维记录上趋零。只在第三个空间窗施加趋零强度的真实重叠标签，在另两个相离的窗分别读取第一、第二层磁化。对给定标签的平稳局部热浴或格点 Langevin，在物理时差 \(cR^2\) 可读到常数幅度、符号随标签变化的异层磁响应。零竖键处的整个一次响应在同一标签上只有 \(O(\sqrt{t_R})\) 的均方根。这给出了必须由非线性竖键响应承担的晚时电流。下文还在所有正频率比较了后验与原场生成元，比较中只使用真正生成元的漂移方差。一个直接的晚时 Poisson 试探即使在纯零场也有至少磁化率量级的局部方向方差，这阻碍了用该试探证明不可重构。[重叠恢复定理](overlap-reconstruction.md)

## 第三个窗所选的迟时电流

写 \(N=R^3,\ \chi=\chi_R,\ J=\chi^2/N,\ u^2=\chi/N\)。先抽两份独立原零场自旋 \(\sigma^1,\sigma^2\)，\(q_i^*=\sigma_i^1\sigma_i^2\)。在固定缩放窗 \(Q\) 中观测

\[
 h_i=s q_i^*+\sqrt{s}\,g_i,\qquad s=t_R/J,\quad t_R\to0,\quad
                              \sqrt{D_R}/t_R\to0 .                      \tag{1}
\]

其余格取 \(h_i=0\)。给定这些数后的两层 Gibbs 律记为 \(\pi_h\)，竖键正是 \(h_i\sigma_i^1\sigma_i^2\)。有限自由盒内先证明，固定 \(R\) 再穷竭原盒。令 \(a,b\) 为分别支持在两处相离平台的非负归一磁源，\(F=\sum a_i\sigma_i^1,\ G=\sum b_i\sigma_i^2\)。取 \(Q\) 与二者均相离，且 \((G_c a)_i,(G_c b)_i\ge c u\) 在 \(Q\) 中成立。可把记录上一处有外部两点下界的正平台分成两个固定分离的小立方体，按原归一化取其中的非负光滑源。记 \(\Psi=\chi^{-1}\sum_{i\in Q}\psi_i q_i^*\)，其中 \(\psi\) 非负光滑并在一处内窗为正。于是

\[
  E[FG\Psi]=\chi^{-1}\sum_{i\in Q}\psi_i(G_c a)_i(G_c b)_i\ge c_0.
                                                                         \tag{2}
\]

两算子核中的 \(G_c\) 均指原单层二点。以 \(M(h)=E[\Psi\mid h]\) 为标签读数，重构给 \(\|\Psi-M\|_2=o(1)\)。在每份固定标签中，两层同时整体反演，故 \(F,G\) 均条件居中。定义真正平稳时滞的条件协方差

\[
                 C_h(T)=\langle F,e^{-TH_h}G\rangle_{\pi_h},\qquad
                 K_R(T)=E[M(h) C_h(T)] .                              \tag{3}
\]

式 (2) 及 \(\|FG\|_2=O(1)\) 给 \(K_R(0)\ge c_0-o(1)\)。\(M\) 是奇函数，竖键全部换号并翻转第二层，也将 \(C_h(T)\) 换号。标签分布在此反演下不变。[原两点记录与三个窗的选择](response-intersection.md) · [重叠与磁化的固定阶矩](vertical-response.md)

逐点热浴可以给两层独立时钟。更一般地，每格的两层各以 \(1-\gamma\) 单独更新，另以 \(\gamma\) 同时按该格两枚自旋的真实条件 Gibbs 律更新，\(0\le\gamma\le1\)。零竖键时，共同时钟的两枚新自旋条件独立，每层边际的单独运动仍是原速率一热浴。对每个 \(h,\gamma\)，时间局域性给

\[
 |C_h(T)-C_h(0)|\le C\|b\|_1\|F\|_{1,h}e^{-cd}
     +C\|F\|_{2,h}\|G\|_{2,h}\exp[-c d^2/(1+T)],\qquad d\asymp R .    \tag{4}
\]

这里 \(d\) 是两个读数支撑的空间格距。固定外自旋仅更新一个支撑的 \(d-1\) 邻域，仍可逆且保持另一读数。截断误差需要 \(d\) 次依次相邻的更新，短时至多为 \(C\|b\|_1\|F\|_{1,h}(C T/d)^d\)，每格总提议率至多二。对单位时长的正自伴 Markov 算子使用 Chebyshev 展开及随机游走尾界，得到 (4)。常数统一于有符号的竖键。对 \(|M|\) 加权后的两个随机范数乘积，由条件 Jensen、Hölder 及原层磁化、重叠的固定阶矩一致控制。[原热浴短时估计与 Chebyshev 延时](low-frequency-response.md)

因此可取固定 \(\alpha,c>0\)，使 \(K_R(T)\ge c\) 对所有 \(0\le T\le\alpha R^2\) 成立。各固定大自由盒中长时条件协方差趋零，故

\[
 \int_{\alpha R^2}^{\infty}
     E\big[M(h)\mathcal E_h(F,e^{-vH_h}G)\big],dv
                         =K_R(\alpha R^2)\ge c .                      \tag{5}
\]

对每份标签，绝对时间积分至多 \(\|F\|_{2,h}\|G\|_{2,h}\)，由谱测度的总变差给出。热浴的 Dirichlet 配对只读取触及首窗的更新，以及第二窗磁化对该次更新的未来响应。在 \(h=0\) 的原双层中，该配对逐时刻等于零，因为 \(C_0(v)\) 恒为零，包括共同更新时钟。此时未来的单层函数仍只依赖本层初态。

还存在确定 \(\omega_R\le C/R^2\)，使

\[
 E\big[M(h)\langle F,{\bf1}_{[0,\omega_R]}(H_h)G\rangle_{\pi_h}\big]
                         \ge c'.                                      \tag{6}
\]

对 \(T=\alpha R^2\) 的 Laplace 变换截去 \(\lambda>C/R^2\)，误差至多 \(O(e^{-\alpha C})\)。保留部分是频带累积量在 \([0,C/R^2]\) 的正权平均，即得 (6)。Cauchy–Schwarz、条件四阶矩和反演对称给出这个异层频带响应在无序中各以固定正概率大于 \(c''\) 和小于 \(-c''\)。对 (3) 的物理时刻亦有同样的两尾结论。对任意预定 \(0<a_0<b_0<\infty\)，还有 \(\liminf_R\int_{a_0}^{b_0}|K_R(vR^2)|^2dv>0\)。确实该缩放函数在右半平面解析并统一有界。若有一串积分趋零，正规族子列极限在整个区间为零，解析唯一性与 \(K_R(\alpha R^2)\ge c\) 矛盾。此积分结论允许更迟时刻的带符号信号有零点。

## 全部物理滞后的原场一次响应

记 \(A_i(v)=\langle P_v F,\sigma_i\rangle_0\) 与 \(B_i(v)=\langle P_v G,\sigma_i\rangle_0\)，此处分别用一个原单层的磁化和热浴。两个函数非负递减，因热浴吸引，\(-A_i'(v)=\mathcal E_0(P_v F,\sigma_i)\ge0\)。定义 \(\ell_i^\gamma(T)=\partial_{h_i} C_h(T)|_{h=0}\)。独立时钟给出

\[
 \begin{aligned}
 \ell_i^0(T)
   &= A_i(0)B_i(T)+\int_0^T A_i(v)[-B_i'(T-v)]\,dv\\
   &=A_i(0)B_i(0)-
       \int_{v+w\le T,\ v,w\ge0}[-A_i'(v)][-B_i'(w)]\,dv\,dw .
 \end{aligned}                                                         \tag{7}
\]

首项来自对平衡态微分。半群导数按 Duhamel 展开，含第二层现场导数和第一层自旋 \(\sigma_i\)。第二层因子是 \(-B_i'(T-v)\)，由对单层站点场微分不变性 \(\mu_h L_h=0\) 得到。这是两份原热浴的实际响应时间卷积。共同更新时，Duhamel 项中的第一层自旋改取给定其邻点的均值 \(m_i\)，其与 \(P_vF\) 配对为 \(A_i(v)+A_i'(v)\)。单层测试函数在零竖键的共同更新半群下仍按原单层半群演化。因此

\[
 \ell_i^\gamma(T)=\ell_i^0(T)-
       \gamma\int_0^T[-A_i'(v)][-B_i'(T-v)]\,dv
                =\ell_i^0(T)+\gamma\partial_T\ell_i^0(T).              \tag{8}
\]

\(m_i\) 也是递增奇函数，故 \(0\le\ell_i^\gamma(T)\le(G_c a)_i(G_c b)_i\) 对所有 \(T,\gamma\) 成立。对实际植入的竖键保留整个一次项 \(L_h(T)=\sum_i h_i\ell_i^\gamma(T)\)。用 \(\operatorname{Cov}(h_i,h_j)=s\delta_{ij}+s^2G_c(i,j)^2\)、\(\sum_i[(G_c a)_i(G_c b)_i]^2\le CJ\)、\(\|G_c\circ G_c\|\le CJ\) 及 \(\sum_i\psi_i^2/\chi^2\le C/J\) 得

\[
 E L_h(T)^2\le C(t_R+t_R^2),\qquad
          |E[M L_h(T)]|=|E[\Psi L_h(T)]|\le C t_R .                    \tag{9}
\]

因此 (5) 的固定幅度需要非线性的迟时磁响应，均方有界的一次场读数无法承担它。取给定 \(q^*\) 的 \(h(r)=r q^*+\sqrt r\,g\)，只在 \(Q\) 中改变 \(r\)。对 \(C_h(T)\) 用高斯热方程，得同一结论的竖键微分形式

\[
 \frac1s\int_0^s\!\sum_{i\in Q} E\!\left[\Psi\left\{
  q_i^*\big(\partial_i C_{h(r)}(T)-\ell_i^\gamma(T)\big)
                  +\tfrac12\partial_i^2 C_{h(r)}(T)\right\}\right]dr
          \ge c/s=cJ/t_R,\qquad 0\le T\le\alpha R^2 .                 \tag{10}
\]

\(E[\Psi C_h(T)]=E[MC_h(T)]\) 恰为条件期望恒等式。有限盒中平衡分布及有限时热浴半群可逐项求导。式 (10) 是对真实有符号响应的预算，分别项可有任意符号。

## 原格点 Langevin 与按场条件化的频率比较

每层保留同一组原站点和边高斯提升行 \(Q_0\)，记连续坐标 \(z^1,z^2\)，\(m_i^a=\tanh[(Q_0^{\mathsf T}z^a)_i]\)，\(u_i=m_i^1m_i^2\)。给定前述竖键，使用势

\[
 V_h(z)=\tfrac12|z|^2-
       \sum_i\log\sum_{x,y=\pm1}
       \exp[(Q_0^{\mathsf T}z^1)_i x+(Q_0^{\mathsf T}z^2)_i y+h_i xy].
\]

运行 \(dz=-\nabla V_h dt+\sqrt2\,dW\)。这保留原水平 Gibbs 耦合，将全部有符号竖键精确留在同格条件配分函数中。站点行的固定提升系数记为 \(a_*>0\)，取相应磁化的线性读数 \(F,G\) 为站点行除以 \(a_*\) 后的加权和。给定原自旋它们的条件均值仍为原磁化。两层的额外高斯噪声独立，故 (2) 和静态条件协方差保持，全部固定阶矩一致有界。[原局域 Langevin 提升](lattice-langevin.md)

生成元的漂移导数是有固定作用距离且行和一致有界的矩阵，因为每格四状态协方差矩阵范数至多二，与 \(h\) 无关。从第一窗到第二窗的有序梯度传播在短时 \(v\le c d\) 满足 \(C e^{Cv}(C v/d)^{cd}\) 的尾界，这是该带状线性微分方程的迭代级数。将其用于 \(\int_0^v\langle\nabla F,\nabla P_u^hG\rangle du\)，再用与 (4) 相同的 Chebyshev 延时，得 (4)–(6)，短时项的预因子至多为 \(R\) 的固定次幂。式 (7) 取 \(A_i(v)=\langle P_vF,m_i^1\rangle_0\)、\(B_i(v)=\langle P_vG,m_i^2\rangle_0\) 同样成立。此处零场漂移的竖键导数正是 \(\nabla u_i\)，由乘积 Dirichlet 公式得到卷积项。水平原扩散的梯度保持非负，所以 \(-A_i',-B_i'\ge0\)，且 \(A_i(0)=(G_c a)_i\)。因此一次项和非线性必要量 (9)–(10) 也适用于这套独立布朗驱动的局域扩散。

给定 \(z\)，所有 \(h_i\) 相互独立。若 \(\nu_s=\tfrac12[N(s,s)+N(-s,s)]\)、\(\eta_i=\tanh h_i\)，则 \(h_i\mid z\) 的密度相对 \(\nu_s\) 为 \(1+u_i\eta_i\)。在未观测格取 \(\eta_i=0\)。对纯连续函数 \(f(z)\) 记 \(\Gamma(f,g)=\nabla f\cdot\nabla g\)，以 \(\mathcal H\) 表示各份 \(H_h=-\Delta+\nabla V_h\cdot\nabla\) 的直积分，\(P\) 把纯函数嵌入联合态。联合态中 \(z\) 的边际恰为零场。由每个局部似然因子的对数导数得

\[
 \begin{aligned}
 P^*\mathcal H P&=H_0,\\
 \|(\mathcal H P-PH_0)f\|^2
 &=\sum_{i\in Q}E_0\!\left[k_s(u_i)\Gamma(u_i,f)^2\right],\qquad
 k_s(u)=E_{\nu_s}\frac{\eta^2}{1-u^2\eta^2}.
 \end{aligned}                                                         \tag{11}
\]

事实上 \(H_hf-H_0 f=-\sum_i\eta_i\Gamma(u_i,f)/(1+u_i\eta_i)\)，独立中心项的方差即为 (11)。令 \(\rho_s=E_{\nu_s}\eta^2\le s\)，最后一界由单点高斯后验均值方差的导数至多为一得到。另有统一的 \(\rho_s\le k_s(u)\le E_{\nu_s}\sinh^2h=(e^{2s}\cosh(2s)-1)/2\asymp s\)。又因 \(k_s(u)\le\rho_s/(1-u^2)\)，且 \((m_y(1-m_x^2))^2\le 1-u^2\)，另一层亦同，故 (11) 至多为 \(2\|Q_0\|^2 s\langle f,H_0 f\rangle\)。漂移 Jacobian 真正跨层的局部因子为 \(\eta_i(1-(m_i^1)^2)(1-(m_i^2)^2)/(1+\eta_i u_i)^2\)，其绝对值至多为 \(|\eta_i|\)。所以 (5) 的扩散响应必须穿过 \(Q\) 的竖键。[单点高斯观测的方差导数](https://arxiv.org/abs/1004.3332)

以下给出物理时间的算子界。设 \(K=P^*\mathcal H P\)，且 \(\|(\mathcal H P-PK)f\|^2\le b\langle f,Kf\rangle\)。对每个物理频率 \(z_0>0\)，有

\[
 \frac{K}{K+z_0+b}\ \preceq+       P^*\frac{\mathcal H}{\mathcal H+z_0}P+          \preceq\ \frac{K}{K+z_0}.                                   \tag{12}
\]

中项是以速率 \(z_0\) 独立取指数滞后时，真实后验平稳平方增量的一半。上界由压缩后的逆算子不等式给出。下界将中项的变分式限制到试探 \(Pg\)，得到
\(\sup_g[2\langle f,Kg\rangle-\|\mathcal H Pg\|^2-z_0\langle g,Kg\rangle]\)。
以 \(K^2+bK\) 上盖二阶型并作谱演算即得。有限盒上先取生成元核上的正则化，最后令正则化趋零。在扩散中取 \(K=H_0,\ b=2\|Q_0\|^2 s\)。

在逐点热浴中取前面的同一 \(\gamma\)。联合态给定全部自旋后，各处 \(h_i\) 独立。任一次更新的条件分布中，报告只测量被更新格的二值乘积。只更新一层时，另一层已知。对任意二值信号及任意先验均值 \(m\)，已解释的方差比例至多为 \(\rho_s\)，因为剩余比例精确为 \(E_{\nu_s}[(1-\eta^2)/(1-m^2\eta^2)]\)。对多状态更新先对其乘积条件化，遂得

\[
 (1-\rho_s)H_0^\gamma\preceq K\preceq H_0^\gamma,\qquad
                 \|(\mathcal H P-PK)f\|^2\le C s\langle f,Kf\rangle .
                                                                         \tag{13}
\]

为证第二式，在给定出发构形时，一个更新结果 \(e\) 的条件概率 \(p_h(e)\) 满足 \(|\partial_h p_h(e)|\le2p_h(e)\)。由方差 \(s\) 的高斯 Poincaré 不等式，当 \(s\le1/8\) 时 \(\operatorname{Var}(p_h(e))\le8s(Ep_h(e))^2\le8s Ep_h(e)\)。在同格至多四种结果及三种时钟内作 Cauchy–Schwarz，再用异格条件独立，即得绝对常数 \(C\)。当 \(\gamma=0\)，\(K\) 确切是两个独立的原单层热浴，每格依其水平邻场 \(b_i\) 额外乘以局部速度 \(E_{\nu_s}[(1-\eta^2)/(1-\tanh^2(b_i)\eta^2)]\)。把 (13) 代入 (12)，物理比较下端可直接以 \(H_0^\gamma/[H_0^\gamma+(z_0+Cs)/(1-\rho_s)]\) 代替。

## 原场试探仍需的估计

令 \(z_0\downarrow0\)，(12) 中项就是给定标签的平均条件方差。对重叠的连续读数取 \(f_R=\chi^{-1}\sum_i\psi_i u_i\)。在联合态中，它与真重叠的均方差为 \(O(J^{-1})\)，由给定零场坐标后各点独立及 \(\sum\psi_i^2/\chi^2=O(J^{-1})\) 得到。因而重构要求原双层谱在频率 \(\gtrsim s\) 的总重叠权趋零。若此确定性读数的剩余方差为 \(\delta_R\)，则原场两个相隔 \(T\) 的此读数之差，其均方的一半至多为 \(C(1+sT)\delta_R\)，由 \(1-e^{-T\lambda}\le(1+bT)\lambda/(\lambda+b)\) 及 (12)–(13) 得到。

这一移频本身容许重构。硬自旋已有 \(D_R\ge c\chi_R/R^3\)，而 \(\chi_R\le CR^2\)，故 (1) 规定的 \(J/t_R=o(R^{3/2})\)。严格记录上，两份独立原逐点热浴的平滑重叠本已在所有 \(o(R^2)\) 物理时间上保持均方不变。[硬自旋下界](thermal-window.md) · [一层更新时的重叠平方增量](release-reversal.md)

保留 (11) 的逐格方向则有更直接的纯场判据。若能在原两层扩散中取一族不读标签的试探 \(g_R\)，满足

\[
 |\langle f_R,H_0g_R\rangle|\ge c,\qquad
 \|H_0g_R\|^2+\sum_{i\in Q}E_0[k_s(u_i)\Gamma(u_i,g_R)^2]\le C,       \tag{14}
\]

则由 (12) 的变分式及对试探的标量优化，给定完整弱标签后 \(f_R\) 仍有固定剩余方差，即排除该子列的高斯化。\(g_R\) 可以在有限盒中用原双层半群的时间积分选取。强度趋零只控制 (11) 的每个局部系数。在全部涉场格的平方和中建立 (14)，或独立上盖 (5) 的晚时跨层电流，仍待证明。

## 三个分离窗的纯场晚时梯度

(14) 的前两项可以用完全指定的试探满足。仍以 \(F,G\) 为两处外窗的站点行磁化。以固定小常数 \(\alpha'>0\) 取 \(L=\alpha'R^2\)，在两个独立、无竖键的原 Langevin 中令
\[
 W(z)=F(z^1)G(z^2),\qquad
 g_L=\int_L^\infty P_v^0 W\,dv,\qquad X_{i,L}=\Gamma(u_i,g_L).
                                                                    \tag{15}
\]
每个有限盒的零场连续律是有限个同协方差高斯的混合，具有有限 Poincaré 常数。也可先截断上积分，在每个盒中把尾项收至任意精度。于是 \(H_0g_L=P_L^0 W\)，其范数至多 \(\|W\|_2\le C\)。独立两层给出
\[
 \langle f_R,H_0g_L\rangle
       = \chi^{-1}\sum_{i\in Q}\psi_i A_i(L)B_i(L)\ge c .               \tag{16}
\]
在 \(L=0\) 这就是 (2)。各 \(A_i,B_i\) 均非负递减，替换到 \(L\) 的总损失至多为两项。第一项是 \(\langle (1-P_L)F,\chi^{-1}\sum_{i\in Q}\psi_i B_i(0)m_i\rangle_0\)，第二项交换 \(A,B\)。此处 \(m_i\) 为相应单层的条件均值。括号内第三窗的磁源系数至多 \(C u/\chi=C/\sqrt{N\chi}\)，故其 \(L^2\) 范数一致有界。它与各自外窗分离，对这两个内积使用扩散传播界 (4)，取充分小但固定的 \(\alpha'\)，损失至多为 (2) 的一半。这个论证基于原态，独立于 \(D_R\)。

每枚 \(X_{i,L}\) 的纯均值恰为 \(\langle u_i,H_0g_L\rangle=A_i(L)B_i(L)\)。因此 \(\sum_{i\in Q}(E_0X_{i,L})^2\le CJ\)。实际可将 (15) 的被积函数写成
\[
 m_i^2\,\Gamma_1(m_i^1,P_vF)\,P_vG
        +m_i^1\,P_vF\,\Gamma_2(m_i^2,P_vG).
\]
上标一、二是层号。两份未来读数及其局部梯度在两份独立原平衡环境中计算，之后对同一出发构形取未来期望。这里的物理年龄全部至少为 \(\alpha'R^2\)。

写 \(\delta_R=E\operatorname{Var}_{\rho_h} f_R\)，其中 \(\rho_h\) 是连续后验。由条件均值的最佳性，\(\delta_R\le2E\operatorname{Var}(\Psi\mid h)+C/J\)。在 (12) 取 \(z_0\downarrow0\)，只试 \(g_L\) 的标量倍数，再用 (11)，得到
\[
 \delta_R\ge
 \frac{|\langle f_R,H_0g_L\rangle|^2}
      {\|H_0g_L\|^2+
             \sum_{i\in Q}E_0[k_s(u_i)X_{i,L}^2]} .
\]
因为 \(k_s(u)\le C s\)，分母中全部均值平方至多贡献 \(CsJ=Ct_R\)。在假设重构使 \(\delta_R\to0\) 时，(16) 遂迫使
\[
   \sum_{i\in Q}\operatorname{Var}_0 X_{i,L}
                   \ge \frac{c}{s\delta_R}
                   =\frac{cJ}{t_R\delta_R}.                             \tag{17}
\]
一个更粗的检查是 \(\sum_i E_0 X_{i,L}^2\le C\mathcal E_0(g_L)\)，而乘积半群给 \(\mathcal E_0(g_L)=\int_{2L}^{\infty}\langle F,P_vF\rangle_0\langle G,P_vG\rangle_0\,dv\)。这个上盖保留全部慢磁化的平方时钟。式 (17) 只保留耦合到第三窗局部重叠的方向，并已经扣除它们的确定均值。下面给这笔方差的纯场本底。

## 一份独立原层自身造成的方差

对 (15) 这枚正的分离源试探，在相同记录上无条件地有
\[
                     \sum_{i\in Q}\operatorname{Var}_0 X_{i,L}
                                 \ge c\chi .                            \tag{18}
\]
为证，在第三窗的内立方 \(Q'\) 取单层测试 \(D=(Nu)^{-1}\sum_{i\in Q'}m_i\)。其 \(L^2\) 范数有界。记 \(d_F(v)=\langle P_vF,D\rangle\)、\(d_G(v)=\langle P_vG,D\rangle\)。二者均非负递减，且在 \(L\) 时均有固定正下界。后一项的证明与 (16) 相同，直接对 \(D\) 和各外窗使用 (4)。取低于两个下界一半的阈值 \(d>0\)，令 \(V\) 是 \(d_F,d_G\) 首次有一个降到 \(d\) 的时间。各有限盒内 \(V\) 有限。若 \(F\) 先降，\(d_F(L)-d_F(V)\ge d\)，而各格 \(0\le A_i(L)-A_i(V)\le C u\)。因此有至少 \(cN\) 个 \(i\in Q'\) 满足 \(A_i(L)-A_i(V)\ge c' u\)。若 \(G\) 先降则交换两层。

把第一层从 (15) 的梯度积分中平均，所得是第二层的函数
\[
 E_1X_{i,L}=
 m_i U_i+\int_L^\infty A_i(v)\Gamma(m_i,P_vG)\,dv,\qquad
 U_i=\int_L^\infty [-A_i'(v)]P_vG\,dv .                               \tag{19}
\]
第二项逐构形非负，因为原水平 Langevin 的梯度保持非负。这些期望与积分可先取有限上限，再利用有限盒谱隙在能量范数中取极限。\(U_i\) 是递增奇函数，并且
\[
 \langle U_i,D\rangle\ge d[A_i(L)-A_i(V)]\ge c u,\qquad
                 \|U_i\|_4\le \|G\|_4A_i(L)\le C u .
\]
第一式用 \(d_G(v)\ge d\) 于 \([L,V]\)，其余时间的配对非负。Cauchy–Schwarz 因此给 \(\|U_i\|_2\ge cu\)。由对称性和四阶矩，有固定正概率 \(U_i\ge c_1u\)。对于固定的提升参数，\(m_i\ge c_2>0\) 的概率也有一致正下界。事实上给定物理自旋时，\((Q_0^{\mathsf T}z)_i\) 是方差有正下界、均值一致有界的高斯。零场连续密度的对数交叉二阶导数非负，故它满足 FKG。两件递增事件同时发生的概率有固定正下界，(19) 于是给 \(E_0 X_{i,L}^2\ge c u^2\)。但 \((E_0X_{i,L})^2\le C u^4\)，对上述 \(cN\) 个格点求和即得 (18)。

在 (1) 的强度窗口，\(t_R\gg\sqrt{D_R}\gtrsim u\)，故 \(J/t_R=o(\chi)\)。因此具体试探 (15) 不能满足 (14)，即使它在三个分开区域读数、等待扩散时间，并去除了确定均值。剩余的原场途径须另找能抵消 (19) 中单层条件涨落的试探，或直接控制后验晚时电流 (5) 的非线性部分。式 (18) 的本底本身没有给出 (17) 所需的 \(1/\delta_R\) 增强。
