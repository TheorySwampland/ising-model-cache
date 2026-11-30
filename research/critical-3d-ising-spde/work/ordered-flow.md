# 同噪声的有序翻转与磁化的三阶响应

2026-11-30，作者推导。在同一份零场格点 Langevin 扩散中，先后替换两个真实自旋，在它们的共同邻居可观测到正、负两种混合变化，各有与盒大小一致的正概率。对整个体磁化，将两次有序局部扰动的导数沿实际响应路径求和，得到两个显式非负量 \(L_T,P_T\)。它们的差 \(2L_T-6P_T\) 在有限自由盒中趋于原自旋的负四阶累积量。对固定且足够大的辅助参数，两个量在该盒中实际都趋于无穷。甚至在 \(T=K\log R\) 的有限时窗，其各自大小可超过预定的 \(R\) 幂次，净量仍至多为 \(C_s(\log R/\chi_R)^{3/2}\)。这些局部概率和有限时抵消都由动力学给出。

沿用原单元的有限自由盒 \(\Lambda\)，\(\beta=\beta_c\)，\(p_i=\ell_i\cdot z\)，\(m_i=\tanh p_i\)，\(v_i=\operatorname{sech}^2p_i\)，矩阵 \(Q=(\ell_i)_i\)，\(B=Q^\mathsf TQ\)。在源 \(a_i=\varphi(i/R)/\sqrt{V_R}\) 下令 \(c=c_a\) 为格点行提升，\(Q^\mathsf Tc=a\)，\(C=c\cdot z\)，\(\tau=|c|^2\)。\(V_R\) 保持题面的无限体积归一化。带场扩散的漂移是 \(-z+Q\tanh(Q^\mathsf Tz)+hc\)，布朗系数为 \(\sqrt2 I\)。基态的流导数记为 \(J_{t,r}\)，它逐项非负。以下均先固定 \(R,\Lambda\)。[局域原格点扩散及精确自旋读数](lattice-langevin.md) · [磁响应的正路径展开](langevin-response.md)

## 先后两次真实自旋替换

取内部三点 \(i=k+e_1,\ j=k-e_1,\ k\)。先从实自旋平衡态抽 \(\sigma\)，并取与它独立的标准高斯行噪声 \(\xi\)。在时刻零把 \(\sigma_i\) 分别替换为 \(\epsilon=\pm1\)，从 \(Z_0^\epsilon=Q\sigma+(\epsilon-\sigma_i)\ell_i+\xi\) 用同一零场、同一布朗运动演化。固定短时 \(u>0\)，用同一均匀数按两支的真实后验概率 \([1+\tanh p_j(Z_u^\epsilon)]/2\) 抽 \(S_j^\epsilon\)。将其替换为 \(\eta=\pm1\)，以 \(Z_u^{\epsilon\eta}=Z_u^\epsilon+(\eta-S_j^\epsilon)\ell_j\) 起动四条共噪声的原扩散。这一替换保持给定自旋时的高斯余量，其它自旋可以按给定 \(Z_u^\epsilon\) 的乘积核一起读出。预备步骤是干预实验，各分支随后的演化都使用原零场漂移。

令 \(\mathcal D X=\frac14\sum_{\epsilon,\eta=\pm1}\epsilon\eta X^{\epsilon\eta}\)。存在仅依赖 \(\beta_c,s\) 的 \(t_*,b,p>0\)，使每个 \(0<u\le t_*\) 都有
\[
 \begin{aligned}
 \Pr\big(\mathcal D C_{e_k}(Z_{u+t})\le-b(1-e^{-t})
                    \ \hbox{对全部 }0<t\le t_*,\ \hbox{四支有序}\big)&\ge p,\\
 \Pr\big(\mathcal D C_{e_k}(Z_{u+t})\ge b(1-e^{-t})
                    \ \hbox{对全部 }0<t\le t_*,\ \hbox{四支有序}\big)&\ge p .
 \end{aligned}                                                         \tag{1}
\]
此处有序指分别关于 \(\epsilon,\eta\) 的坐标偏序。条件于原先抽到的全体 \(\sigma\)，两条下界仍成立。

证明从一个标量公式开始。以 \(H(x;a,b)=\frac14\sum_{\epsilon,\eta}\epsilon\eta\tanh(x+\epsilon a+\eta b)\) 记矩形差，则
\[
 H(x;a,b)=
 -\frac{\sinh(2x)\sinh(2a)\sinh(2b)}
 {[\cosh(2x)+\cosh(2(a+b))][\cosh(2x)+\cosh(2(a-b))]} .               \tag{2}
\]
这来自 \(\tanh(x+y)+\tanh(x-y)=2\sinh(2x)/[\cosh(2x)+\cosh(2y)]\)。令 \(x=\ell_k\cdot(Q_{\widehat{i,j}}\sigma_{\widehat{i,j}}+\xi)\)。取 \(x\in[1,2]\)，同时限制初始 \(p_j(Z_0^\epsilon)\) 在一个固定有界区间。后者与 \(\epsilon\) 无关，因 \(B_{ji}=0\)。这两个局部高斯读数的协方差矩阵是 \(B\) 的 \(k,j\) 主子块，特征值在统一正上下界内，条件均值也一致有界，故事件有统一正概率。在 \([0,2t_*]\) 内，再要求 \(k,j\) 两个投影布朗增量的上确界足够小，其条件概率仍有统一正下界。单个 \(p_l\) 的漂移是 \(-p_l+\sum_n B_{ln}\tanh p_n\)，余和一致有界，可以先选创新量容差，再选 \(t_*\)，使每个所需区间内的局部场变化误差小于预定容差。此时两个后验的正负概率都有统一正下界，故共同均匀数以统一正概率使 \(S_j^+=S_j^-=\sigma_j\)。四支随之有序，并由合作漂移保持此序。在第二次替换后，四个 \(p_k\) 始终离 \(x+\epsilon\beta_c+\eta\beta_c\) 足够近。由 (2)，\(\mathcal D\tanh(p_k)\le-b\)。格点行恰满足 \(\partial_t\mathcal D C_{e_k}=-\mathcal D C_{e_k}+\mathcal D\tanh p_k\)，在第二次替换时混合初值为零。这给出第一式。取 \(x\in[-2,-1]\) 同样得到第二式。局部混合变号的原因在原漂移中已经可辨。

## 开场后割线与切线的路径差

从时刻 \(-T\) 的同一零场平衡初态出发，在同一布朗运动上分别施加物理场 \(+ha,-ha\)，\(h>0\)。记解为 \(Z^\pm\)，定义 \(M_T(h)=\mathbb E C(Z^+_0)\)，由对称性 \(M_T(-h)=-M_T(h)\)。令 \(\delta_i(t)=(p_i^+(t)-p_i^-(t))/2\ge0\)。两个解之差没有布朗项。其半差除以 \(h\) 从零出发，受力 \(c\)，线性时变漂移矩阵为 \(-I+Q\operatorname{diag}(\bar v_i)Q^\mathsf T\)，其中
\[
 \bar v_i=\frac{\tanh p_i^+-\tanh p_i^-}{2\delta_i}
    =\sqrt{v_i^+v_i^-}\,\frac{\sinh(2\delta_i)}{2\delta_i}.             \tag{3}
\]
商在零处按连续值解释。若在两支按共同均匀数读出同一个后验自旋，出现有序异号的条件概率正好是 \(\delta_i\bar v_i\)。

在 \(r\in[-T,0]\) 注入 \(c\)，在时刻零读 \(C\)。对传播矩阵作正项展开，一份有 \(n\ge1\) 次访问的底测度 \(d\omega_T\) 包含共同噪声及初态、\(dr\)、有序访问时刻 \(r<t_1<\cdots<t_n<0\)、格点序列 \(i_1,\ldots,i_n\)，并乘 \(e^r a_{i_1}a_{i_n}\prod_{j<n}B_{i_ji_{j+1}}\)。对访问的量简写下标 \(j=(i_j,t_j)\)。令
\[
 d\Theta^\pm=\prod_j v_j^\pm\,d\omega_T,\qquad
 d\Theta^\circ=\prod_j\bar v_j\,d\omega_T,\qquad
 \theta^\pm=d\Theta^\pm/d\omega_T .
\]
三者的零访问项都是 \(\tau(1-e^{-T})\)，已在上述测度中扣去。两份端点切线质量等于 \(M_T'(h)-\tau(1-e^{-T})\)，割线质量等于 \(M_T(h)/h-\tau(1-e^{-T})\)。故精确地
\[
 \frac{M_T(h)}h-M_T'(h)
  =\int\left[1-\prod_j\frac{2\delta_j}{\sinh(2\delta_j)}\right]d\Theta^\circ
      -\frac12\int(\sqrt{\theta^+}-\sqrt{\theta^-})^2\,d\omega_T .      \tag{4}
\]
第一项可以直接作为路径实验，按 \(\Theta^\circ\) 取记录后，在第 \(j\) 次访问独立以概率 \(1-2\delta_j/\sinh(2\delta_j)\) 标记。该项等于至少一次标记的概率乘割线总质量。第二项是两份端点路径权的平方根距离。两项都保留同一噪声产生的完整环境。

## 两个有序导数和物理 Binder

在 \(h=0\) 的一条实际平衡轨迹上写
\[
 \eta_i(u)=\ell_i^\mathsf T\int_{-T}^u J_{u,r}c\,dr,\qquad
 d\Theta_T=\prod_j v_j\,d\omega_T .
\]
\(\eta_i(u)\ge0\) 是自 \(-T\) 开场的线性变分。在 \(\eta_i(u)^2\) 中展开两个过去的时间积分，就得到在同一份噪声上依次施加两枚局域格点行脉冲的响应乘积，两个时间次序各占一半。由 (4) 得
\[
 \boxed{\quad -M_T'''(0)=2L_T-6P_T,\qquad
  L_T=\int\sum_j\eta_j^2\,d\Theta_T,\qquad
  P_T=\int\left(\sum_j m_j\eta_j\right)^2d\Theta_T .\quad}              \tag{5}
\]
事实上 \(\delta_j=h\eta_j+O_T(h^2)\)，\(\sinh(2\delta)/(2\delta)=1+2\delta^2/3+O(\delta^4)\)。两条端点路径的 \(\frac12\log(\theta^+/\theta^-)\) 对 \(h\) 在零处的导数是 \(-2\sum_jm_j\eta_j\)。用 \((\theta^++\theta^-)/(2\sqrt{\theta^+\theta^-})=\cosh[\frac12\log(\theta^+/\theta^-)]\) 展开 (4)。左侧的二次项为 \(-M_T'''(0)h^2/3\)，给出 (5)。固定 \(T,\Lambda\) 时，漂移的一切正阶导数有界，有限时变分亦有上界，访问次数的阶乘尾允许求导。

对每个有限自由盒，
\[
 \lim_{T\to\infty}[-M_T'''(0)]=-\kappa_{4,\mu^\Lambda}(a\cdot\sigma),
 \qquad
 |M_T'''(0)|\le \sqrt{6(1+\tau)}\,(\tau T/2)^{3/2}.                   \tag{6}
\]
第二式直接用常外力的 Brownian Girsanov 密度。其得分 \(B=c\cdot(W_0-W_{-T})/\sqrt2\) 在零场为方差 \(v_B=\tau T/2\) 的高斯，三阶导数是 \(\mathbb E[C(Z_0)(B^3-3v_B B)]\)。由零场次序与方差归一化，\(\mathbb E C^2\le1+\tau\)。这估计无需物理四点下界。

第一式的极限顺序可在实场上说明。记平衡均值 \(M_\infty(h)=\mu_h^\Lambda(a\cdot\sigma)+h\tau\)。固定盒、固定有界实场区间内，逐点热浴的谱隙有统一正下界，能量比较将其传给原扩散。初态相对于 \(\rho_h\) 的密度和终端读数均有一致二阶矩，所以 \(\sup_h|M_T(h)-M_\infty(h)|\le C_\Lambda e^{-\gamma_\Lambda T}\)。在任意此类实场 \(h\) 附近相对该场作 Girsanov，四次导数的绝对值至多 \(C_\Lambda(1+T)^2\)，因为四阶得分的二范数为 \(\sqrt{4!}\,v_B^2\)。终端 \(C\) 的二阶矩由线性 OU 解加有界余漂移一致控制。用步长 \(e^{-\gamma_\Lambda T/8}\) 的三阶有限差分，函数误差乘步长的负三次方，导数截断误差至多步长乘四次导数上界，二者均趋零。于是 \(M_T'''(0)\to M_\infty'''(0)=\kappa_{4,\mu^\Lambda}(a\cdot\sigma)\)。固定 \(R\) 再穷竭盒即得题面 \(D_R\)。[扩散与原热浴的谱隙比较 (5)](lattice-langevin.md)

## 在同一轨迹的实际访问处切开

将零场初态从双边平稳轨迹读取，固定终点时刻零。增大 \(T\) 同时扩大非负的访问记录及每个 \(\eta_i\) 的过去积分，所以 \(L_T\uparrow L_\infty\)。标定 (5) 的一次访问时间 \(u\)，两侧逐项积分给
\[
 L_T=\sum_i\int_{-T}^0
  \mathbb E\!\left[v_i(Z_u)\eta_i(u)^3\,c^\mathsf T J_{0,u}\ell_i\right]du .
                                                                         \tag{7}
\]
额外的一次 \(\eta_i\) 来自标记之前的真实入射段。令 \(\eta_i^-\) 表示在时刻零积至无穷过去的非负切线，\(g_i(z)=\ell_i\cdot\nabla(-\mathcal L)^{-1} C(z)\)。给定 \(Z_0=z\)，过去与未来条件独立。平稳扩散可逆，每个瞬时漂移矩阵对称，时间反演恰将有序 Jacobian 乘积转置。因此
\[
 \mathbb E[\eta_i^-\mid Z_0=z]
  = \int_0^\infty \mathbb E[c^\mathsf TJ_{t,0}\ell_i\mid Z_0=z]\,dt
  =g_i(z).
\]
这个一阶积分可积，因其均值是 \(\operatorname{Cov}(\ell_i\cdot z,C)\)，按正响应积分得到。由 Tonelli、(7) 与条件 Jensen，
\[
 L_\infty
  =\sum_i\mathbb E\!\left[v_i g_i\,\mathbb E[(\eta_i^-)^3\mid Z_0]\right]
  \ \ge\ \sum_i\mathbb E[v_i g_i^4]
  \ \ge\ \sum_i (G_\Lambda a)_i^4 .                                    \tag{8}
\]
最后一步用 \(\mathbb E[v_i g_i]=\operatorname{Cov}_\rho(\tanh p_i,C)=(G_\Lambda a)_i\)，来自扩散分部积分及给定连续场的真实自旋条件均值。对 \(\varphi\) 的正平台内一个定比例体窗，固定 \(R\) 的充分大自由盒中有 \((G_\Lambda a)_i\ge c_\varphi\sqrt{\chi_R/R^3}\)。故仅此窗在 (8) 中即支付 \(c_\varphi\chi_R^2/R^3\)。该下界从真实两点响应和同一过去中的有序脉冲获得。[固定体窗的二点下界](transport-quartic.md)

## 固定辅助参数下的切线增长

对足够大的固定 \(s\)，在所有有限自由盒上还有
\[
     L_T\ \ge\ c_s e^{\lambda_s T}\sum_i a_i^4\qquad (T\ge2)            \tag{9}
\]
其中 \(\lambda_s>0\)。这是同一单层实际随机流的高阶效应。记 \(b_i=B_{ii}\)。在 \(p\) 坐标，正切线满足
\[
 \dot\eta_i=(-1+b_i v_i)\eta_i+\sum_{j\sim i}\beta_c v_j\eta_j+a_i.
\]
到 \(-T+1\) 时 \(\eta_i\ge(1-e^{-1})a_i\)。其后保留同点传播，得 \(\eta_i(u)\ge(1-e^{-1})a_i\exp[\int_{-T+1}^u(-1+b_i v_i)dt]\)。在 \(u\in[-1,0]\) 又有 \(c^\mathsf T J_{0,u}\ell_i\ge e^{-1}a_i\)。因此 (7) 只需下界零场算子 \(\mathcal B_i=\mathcal L+3(-1+b_i v_i)\) 的 Feynman–Kac 配对 \(\langle1,e^{t\mathcal B_i}v_i\rangle_\rho\)。

用 \(v_i\) 本身作 Rayleigh 测试，由 \(\nabla v_i=-2v_i\tanh(p_i)\ell_i\)，
\[
 \frac{\langle v_i,\mathcal B_i v_i\rangle}{\mathbb E v_i^2}
     = b_i\!\left(7\frac{\mathbb E v_i^3}{\mathbb E v_i^2}-4\right)-3 .
                                                                         \tag{10}
\]
给定其它真实自旋，令 \(H_i=\beta_c\sum_{j\sim i}\sigma_j\)。\(p_i\) 的条件密度是
\(e^{-b_i/2}\cosh p_i\,N(H_i,b_i)(dp_i)/\cosh H_i\)，由给定全部自旋时的两个高斯条件律相加得到。因此条件矩比 \(\mathbb E(v_i^3\mid\sigma_{\hat i})/\mathbb E(v_i^2\mid\sigma_{\hat i})\) 是分别以 \(\operatorname{sech}^5 p,\operatorname{sech}^3 p\) 乘 \(e^{-(p-H_i)^2/(2b_i)}\) 的积分比。\(|H_i|\le6\beta_c\)，\(s^2\le b_i\le s^2+6\beta_c\)，该比在 \(s\to\infty\) 时一致趋于 \(3/4\)。同样结论适用于未条件化的比。取 \(s\) 使该比至少 \(2/3\) 且 \(2s^2/3>3\)，(10) 即至少为 \(\lambda_s=2s^2/3-3\)。固定这样的 \(s\)，条件密度还给 \(\inf_{i,\Lambda}\mathbb E v_i^2>0\)。由 \(0\le v_i\le1\)、Feynman–Kac 保正性与谱 Jensen，
\[
  \langle1,e^{t\mathcal B_i}v_i\rangle
       \ge\langle v_i,e^{t\mathcal B_i}v_i\rangle
       \ge (\mathbb E v_i^2)e^{\lambda_s t}.
\]
在 (7) 的最后一个单位时间积分即证 (9)。同一估计给所有 \(a_i>0\) 的点 \(\mathbb E[v_i(\eta_i^-)^3]=\infty\)，尽管 \(\mathbb E\eta_i^-<\infty\)。

由体探针和普通红外界 \(V_R\le C_\varphi R^5\)，有 \(\sum_i a_i^4\ge c_\varphi R^{-7}\)。因此任给 \(\alpha>0\)，可取固定 \(K\) 使 \(T=K\log R\) 时 \(L_T\ge R^\alpha\) 于充分大的 \(R\) 及包含探针的自由盒。在同一时窗 (6) 给
\[
       |2L_T-6P_T|\le C_{K,s,\varphi}(\log R/\chi_R)^{3/2},\qquad
       3P_T/L_T\longrightarrow 1 .                                    \tag{11}
\]
比值收敛只需 \(\chi_R\ge1\)。在固定有限盒先去掉 \(T\) 的情形，(6)、(9) 也迫使 \(P_T\to\infty\) 且 \(3P_T/L_T\to1\)。所以 (5) 的两个正项需要在时间截断下先作差，再传到物理 Binder。两次局部翻转的真实变号概率 (1) 以及在三维体窗中的正强度 (8) 都已脱离原四点下界。它们进入非高斯子列命题时，尚须估计 (4) 的标记质量减平方根距离，或等价地在去除时间截断后给 (5) 的净差一个尺度一致的正下界。

## 有限场下的实际标记概率

记 (4) 右边两个非负量为 \(A_T(h),B_T(h)\)，\(a_*=\max_i a_i\)，\(b=s^2+12\beta_c\)。对上述足够大的固定 \(s\)，存在 \(\epsilon_s,\lambda'_s,c_s>0\)，使 \(T\ge2\)、\(h a_*e^{bT}\le\epsilon_s\) 时有
\[
 A_T(h)\ \ge\ c_s h^2 e^{\lambda'_s T}\sum_i a_i^4.                  \tag{12}
\]
由于热浴铁磁磁化的 Lee–Yang 上界 \(\mu_h(a\cdot\sigma)\le h\,\operatorname{Var}_{\mu_0}(a\cdot\sigma)\)，以及在同场 \(+ha\) 中从有序初态演化的比较，有 \(M_T(h)\le M_\infty(h)\le h(1+\tau)\)。前一比较可从共同布朗过去构造一对有序的零场与正场平稳初态，再施加同一正场。故 (12) 除以 \(1+\tau\) 也是割线路径上至少一次标记的概率下界。[有序平稳初态](coupled-noise.md) · [正源的 Lee–Yang 乘积](magnetic-tail.md)

只在最后一次访问抛标记，便得到 \(A_T(h)\) 的下界
\[
 A_T^{\rm last}(h)=\frac1h\sum_i a_i\int_{-T}^0e^u
 \mathbb E\!\left[
  \frac{\tanh p_i^+(u)-\tanh p_i^-(u)}2
  \left(1-\frac{2\delta_i(u)}{\sinh(2\delta_i(u))}\right)\right]du .   \tag{13}
\]
末次访问前所有割线段恰积分为 \(\delta_i(u)/h\)，其后是没有访问的自由衰减。与同一轨迹的零场 \(p^0\) 比较，用 \(p\) 坐标中的最大范数和 \(\tanh\) 的 Lipschitz 常数给 \(\sup_{[-T,0]}\|p^\pm-p^0\|_\infty\le C_s h a_*e^{bT}\)。减小 \(\epsilon_s\) 可使此误差至多预定的 \(\zeta>0\)，因而 \(\bar v_i\ge e^{-2\zeta}v_i^0\)，\(1-2\delta_i/\sinh(2\delta_i)\ge c\delta_i^2\)。对 \(\delta/h\) 在割线方程中保留同点传播，与 (9) 相同，(13) 在最后一个单位时间产生的下界是 (12)，其中 Rayleigh 商替换为 \(b_i[(4+3e^{-2\zeta})\mathbb E v_i^3/\mathbb E v_i^2-4]-3\)。取 \(\zeta\) 小即可使该商保持一个统一正数 \(\lambda'_s\)。

若 \(h^2\tau T\le1\)，在 \(|x|\le h\) 的真实场上应用 (6) 的三阶 Girsanov 得分，还给出
\[
 |A_T(h)-B_T(h)|\le C\sqrt{1+\tau}\,h^2(\tau T)^{3/2}.               \tag{14}
\]
实际终端 \(C^2\) 的期望由零场四次矩与密度比的二阶矩 \(e^{x^2\tau T/2}\) 控制。故 \(\sup_{|x|\le h}|M_T'''(x)|\le C\sqrt{1+\tau}(\tau T)^{3/2}\)。由 \(M_T''(0)=0\) 积分即得 (14)。

对固定非零探针与固定有限盒，取 \(T_h=(2b)^{-1}\log(1/h)\)，令 \(h\downarrow0\)。由 (12)–(14)，两个真实有限场质量均至少为 \(c_{R,\Lambda,s}h^{2-\delta_s}\)，其中 \(\delta_s=\lambda'_s/(2b)>0\)。这一下界也能保留到平衡建立以后。把所有开场时间放入同一双边零场平稳轨迹，若 \(T'\ge T\)，较早开正场的 \(p^+\) 逐坐标更大，较早开负场的 \(p^-\) 逐坐标更小。(13) 中的两个非负因子都随该区间的包含而增大。故 \(A_{T'}(h)\ge A^{\rm last}_{T'}(h)\ge A^{\rm last}_{T_h}(h)\) 对所有 \(T'\ge T_h\) 成立。由 (6) 同样的有限差分论证传递一阶导数，
\[
 \lim_{T'\to\infty}[A_{T'}(h)-B_{T'}(h)]
   =\frac{\mu_h(a\cdot\sigma)}h-\operatorname{Var}_{\mu_h}(a\cdot\sigma)
   = O\!\left(h^2[-\kappa_{4,\mu_0^\Lambda}(a\cdot\sigma)]\right).
                                                                         \tag{15}
\]
具体地，在正源 Lee–Yang 乘积 \(\mu_0^\Lambda e^{hY}=e^{g h^2/2}\prod_n(1+c_nh^2)\) 中，(15) 的净量是 \(4h^2\sum_n c_n^2/(1+c_nh^2)^2\)，而 \(12\sum_n c_n^2=-\kappa_{4,\mu_0^\Lambda}(Y)\)。因此两个质量的长时下极限各至少为 \(c_{R,\Lambda,s}'h^{2-\delta_s}\)，而 (15) 的净量在小 \(h\) 下严格更小阶。这是一项单层真实共噪声实验的标记概率与补偿。小场常数允许依赖探针和盒。

对题面的宏观读数，还可以保持有界物理场强和盒一致的常数。任取固定 \(s>1,\ H<\infty\)。每个 \(0<h\le H\) 都有
\[
 \liminf_{T\to\infty} A_T^{\rm last}(h)
   \ \ge\ c_{s,H}h^2\sum_i a_i(G_\Lambda a)_i^3 .
                                                                         \tag{16}
\]
事实上所有 \(p^\pm\) 区间的半宽 \(\delta_i\) 逐路径至多 \(b+h a_*\)，由 \(\partial_t\delta_i=-\delta_i+\sum_jB_{ij}(\tanh p_j^+-\tanh p_j^-)/2+h a_i\) 得到。其间包含同噪声的零场 \(p_i^0\)。因此 \(1-2\delta_i/\sinh(2\delta_i)\ge c_{s,H}\delta_i^2\)，而 \(\mathbb E\bar v_i^{-1/2}\le C_{s,H}\)，后者由 \(\bar v_i\ge\sqrt{v_i^+v_i^-}\) 和零场有界均值的高斯混合边际得到。由 Hölder，\(\mathbb E[\bar v_i\delta_i^3]\ge (\mathbb E\delta_i)^3/(\mathbb E\bar v_i^{-1/2})^2\)。开场时间趋无穷后，对每个固定 \(u\) 有 \(\mathbb E\delta_i(u)\to h a_i+(B\mu_h^\Lambda\sigma)_i\)。正源 GKS 给 \(\mu_0^\Lambda[\sigma_i\sinh(hY)]\ge h(G_\Lambda a)_i\)，分母 \(\mu_0^\Lambda e^{hY}\le e^{h^2/2}\)，所以该极限至少为 \(c_H h (G_\Lambda a)_i\)。在 (13) 的最后一个单位时间上应用 Fatou 即得 (16)。

取体探针的正平台，固定 \(R\) 的充分大自由盒中，(16) 的和至少为 \(c_\varphi\chi_R/R^3\)。除以割线总质量的统一上界 \(1+\tau\)，这给出一枚实际末次访问标记的概率下界 \(c_{s,H,\varphi}h^2\chi_R/R^3\)，适用于全部大尺度，也允许固定 \(h\)。这项概率仍随尺度衰减，对净四点量还须保留 (15) 的平方根距离扣除。
