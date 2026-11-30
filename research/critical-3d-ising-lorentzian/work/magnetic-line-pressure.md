# 整条原磁线的自由能与 Lee–Yang 零点密度

设三维最近邻精确临界无限自由态的轴向二点 \(q(n)=n^{-p}\ell(n)\)，\(1<p<3/2\)，\(\ell\) 正慢变，\(q(0)=1\)。令 \(M_R=\sum_{t=1}^R\sigma_{(0,t)}\)、\(P_R(h)=\log Ee^{hM_R}\)，仅给这一条格柱施磁场。记

\[
 \Phi(h)=\lim_{L\to\infty}\frac{P_L(h)}L,\qquad
 \chi_\parallel=1+2\sum_{n\ge1}q(n),\qquad
 D(h)=\frac{\chi_\parallel h^2}2-\Phi(h),\qquad
 h_R=\frac1{R\sqrt{q(R)}} .
\]

对全部充分大的 \(R\) 有 \(0\le D(h_R)\le C/R\)，且在一列无界的整数上有

\[
                 \frac1R e^{-C\sqrt{\log R}}\le D(h_R)\le\frac CR.
                                                                    \tag{1}
\]

因此 \(\Phi''(0)=\chi_\parallel\)，\(\liminf_{h\downarrow0}\log D(h)/\log h=2/(2-p)\)，且 \(D(h)/h^4\to\infty\) 沿整个正半轴趋零成立。相应的原线磁场首个非二次项不能有有限四阶 Taylor 系数。慢变长度由 \(h_R\) 保留。沿子列改得 \(D(h_R)\ge c/R\)，与原格柱宏观分离四阶缺口的常数下界等价，也与每单位列长的真实 Lee–Yang 零点在某个固定比例环 \([a h_R,A h_R]\) 有质量至少 \(c'/R\) 等价。(1) 尚未取得这个系数。[同列四个真实点与固定 Kubo 读数的识别](all-scale-worldline-transfer.md)

## 有限段保留了多少自由能余项

实正场的 FKG 给 \(P_{L+K}(h)\ge P_L(h)+P_K(h)\)，而 \(P_L(h)\le Lh\)，故上述压力存在。写 \(V_L=EM_L^2\)、\(\delta_L(h)=h^2V_L/2-P_L(h)\)、\(D_4(L)=-\kappa_4(M_L)\)。对相邻两段，压强超过各自压强之和的量等于在两个段场强的 \([0,h]^2\) 矩形上积分混合磁协方差。GHS 使该协方差不超过零场对应量，FKG 使它非负。依次并段知 \(\delta_{L+K}\ge\delta_L+\delta_K\)。\(V_L/L\to\chi_\parallel\) 及 \(P_L/L\to\Phi\) 因而给每个有限 \(L\) 以两边比较

\[
       \frac{\delta_L(h)}L\le D(h)
       \le\frac{\delta_L(h)}L+
                  \frac{h^2}2\left(\chi_\parallel-\frac{V_L}L\right).
                                                                    \tag{2}
\]

右侧是 \(P_L/L\le\Phi\)。有限段方差的确切亏额为

\[
 \chi_\parallel-\frac{V_L}L
       =2\sum_{n\ge1}\min(n/L,1)q(n)
       \sim 2\left[\frac1{2-p}+\frac1{p-1}\right]Lq(L).            \tag{3}
\]

由有限段真实 Lee–Yang 零点 \(\pm i y_j\) 的成对乘积，有

\[
 \delta_L(h)=\sum_j k(h/y_j),\qquad
 k(t)=t^2-\log(1+t^2),\qquad D_4(L)=12\sum_j y_j^{-4}.             \tag{4}
\]

四个有序时刻的原四点负量受交叉两腿 \(2q(x+y)q(y+z)\) 上盖，\(x,y,z\) 是排序间隔。从而 \(D_4(L)\le C L^4 q(L)^2\)，包含全部重复格点。实际上固定 \(y\) 求 \(x,z\) 的和各为 \(O((1+y)q(y))\)，再用 \(2p<3\) 对 \(y\le L\) 求和，最后公共起点有 \(L\) 种。于是所有 \(y_j\ge c/(L\sqrt{q(L)})\)，而 \(k(t)\asymp_M t^4\) 对 \(0\le t\le M\) 成立。因此

\[
 \delta_L(h)\le h^4D_4(L)/24,\qquad
 \delta_L(\lambda h_L)\asymp_\lambda h_L^4D_4(L)
                  \qquad(0<\lambda<\infty\text{ 固定}).             \tag{5}
\]

第一式用 \(k(t)\le t^4/2\)，对所有实场成立。取 \(L=R\) 代入 (2)–(5)，即得 (1) 的全尺度上界。以前得到的同孔传递在一列无界尺度上给四个宏观分离的同列点以 \(e^{-C\sqrt{\log R}}\) 的归一四点下界；在四个有正间距的时间窗中积分四个时刻，以较大的固定倍长覆盖它们，得 \(D_4(L)\ge c L^4 q(L)^2 e^{-C'\sqrt{\log L}}\)。代入 (2) 的左侧及 (5) 即得 (1) 的下界。对全部 \(h\downarrow0\) 可用 \(h_{R+1}/h_R\to1\) 和 \(D\) 单调插值，所以全尺度上界及 (1) 确给所写的对数下极限。[原格柱的交叉配对求和及其好尺度下界 (2)–(4)](fixed-rate-column-deficit.md) · [原有限磁源 Lee–Yang 乘积](local-lee-yang-zero.md#正场-ghs-不等式给出可叠加的计数)

若 \(R D(h_R)\ge c>0\)，取 \(L=\lfloor AR\rfloor\)。由 (3) 知 (2) 最右误差乘 \(R\) 至多 \(C A^{1-p}\) 的上极限。先取固定大 \(A\) 将它压到 \(c/2\)，再用 (5) 即得 \(D_4(L)/(L^4q(L)^2)\ge c_A>0\)。反向由 (2)、(5) 直接成立。若只在 \(\lambda h_R\) 有常数，\(\lambda>0\) 固定，同一论证可用；亦可借 (4) 的正核直接在固定倍率间比较。四个时刻中有任一相邻间距 \(\le\eta L\) 的总贡献至多 \(C L(\eta L)^3q(\eta L)^2\)，见同列求和式 (3)。取 \(\eta\) 小后，此常数下界可放在固定的四个互相分离的原时间窗，再由原世界线结果识别。

## 每单位列长的低零点环

给有限正零点的全套周期提升（按重数，不把每 \(i\pi\) 的重复去掉）置 \(\nu_L=L^{-1}\sum_j\delta_{y_j}\)。这给 \((0,\infty)\) 上唯一的模糊极限 \(\nu\)。可先看单位圆上次数 \(L\) 的多项式 \(e^{Lz}Ee^{zM_L}\)，变量为 \(s=e^{2z}\)。按次数归一的零点测度是圆上的对称概率，在正实 \(z\) 的压强导数由其 Poisson 核确定。亦可直接用压力值之差：对 \(s>1\) 展开 \(\log|1-e^{i\theta}/s|\)，两个子极限的压强差只容许与 \(s\) 无关的常数，送 \(s\to\infty\) 消去此常数，再逐 Fourier 系数识别对称测度。周期提升所需的正高度取 \(2y=\theta\bmod 2\pi\)。每长度 \(\pi\) 的总质量有统一界；在零处 \(\nu_L((0,t])\le Ct^2\) 来自 (4) 的二阶系数 \(V_L/L\le\chi_\parallel\)，故极限无零点原子。

\(y\to\infty\) 时 \(y^{-2}\) 对所有周期重复一致可积。在零处，\(\log(1+h^2/y^2)\) 以 \(\nu_L((0,t])\le Ct^2\) 作分部积分即可一致去尾，所以

\[
 \Phi(h)=\int\log(1+h^2/y^2)\,d\nu(y),\quad
 2\int y^{-2}\,d\nu(y)=\chi_\parallel,\quad
 D(h)=\int k(h/y)\,d\nu(y).                                        \tag{6}
\]

中式用 \(D(h)=o(h^2)\) 及 \(\log(1+h^2/y^2)/h^2\uparrow y^{-2}\)。同理 \(k(h/y)/h^4\uparrow 1/(2y^4)\) 当 \(h\downarrow0\)；(1) 的好尺度与 \(3-2p>0\) 已迫使 \(\int y^{-4}\,d\nu=\infty\)。所以 \(D(h)/h^4\) 在所有趋零实场都发散。还可在正实轴微分。逐项有 \(2k(t)\le tk'(t)\le4k(t)\)、\(k'(t)\le t k''(t)\le3k'(t)\)，故 \(\chi_\parallel-\Phi''(h)\asymp D(h)/h^2\)，压强余项等价于原正线场的微分磁化率损失。

令 \(R(t)\) 为 \(h_R\) 的渐近反函数，取 \(R(h_R)\sim R\)，并令 \(G_*(t)=1/R(t)\)。它在 \(t\downarrow0\) 的正则变化指数为 \(\gamma=2/(2-p)\in(2,4)\)。由 \(k(1)>0\) 及全尺度上界，\(\nu((0,t])\le C G_*(t)\)。对任取 \(0<e<\min(\gamma-2,4-\gamma)\)，将 (6) 的区间按 \(y/h\) 分二进壳，Potter 界给

\[
 \int_{y<a h} k(h/y)\,d\nu(y)
 +\int_{y>A h} k(h/y)\,d\nu(y)
 \le C_eG_*(h)\,[a^{\gamma-2-e}+A^{-(4-\gamma-e)}]+O(h^4)          \tag{7}
\]

对 \(a\le1\le A\) 及 \(h\) 充分小；大于某个固定高度的周期尾用 \(k(h/y)\le h^4/(2y^4)\)。在有常数下界的子列，先固定小 \(a\)、大 \(A\)，(7) 使中间固定比例环至少承载 \(cG_*(h)\)。环上核有固定正上下界，故这等价于 \(\nu([a h_R,A h_R])\ge c'/R\)。从 (1) 实际已知，在好尺度取 \(a=1/A=e^{-C_1\sqrt{\log R}}\)，令 \(C_1\) 足够大即可留下中间环。环内 \(k(h/y)\le a^{-2}\)，因此

\[
 \nu\big([h_R e^{-C_1\sqrt{\log R}},h_R e^{C_1\sqrt{\log R}}]\big)
                         \ge R^{-1}e^{-C_2\sqrt{\log R}} .           \tag{8}
\]

这是先取整条柱长极限后的零点密度。
