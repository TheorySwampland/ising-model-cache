# 有限磁化支撑上的 Lee–Yang 零点计数

在精确临界、零场的三维最近邻 Ising 无限自由态中，取题面的任一非负非零固定光滑探针 \(\varphi\)。置 \(F_R=\sum_x\varphi(x/R)\sigma_x\)、\(V_R=E F_R^2\)、\(X_R=F_R/\sqrt{V_R}\)。令 \(N_R(T)\) 为 \(E e^{zX_R}\) 在正虚轴 \((0,iT]\) 上按重数计的零点个数，\(y_{j,R}>0\) 为相应虚部。写 \(Q_R=[-R,R]^3\cap\mathbb Z^3\)、\(\chi_R=\sum_{Q_R}G(x)\)、\(T_R=\sqrt{V_R}/\chi_R\)。以下估计都作用在这一有限支撑的真实边缘律上。[题面](../input/problem.md)

* 不预设任何临界指数。每个 \(\epsilon>0\) 都有无界整数子列和 \(\delta>0\)，使 \(N_R(R^{(\sqrt{13}-3)/4+\epsilon})\ge R^\delta\)。在可能的 \(p_*=1\) 分支，窗宽可降至任意预定的 \(R^\epsilon\)。这里 \(p_*=\liminf_{r\to\infty}[-\log G(re_1)]/\log r\)。
* 在**全部**充分大整数上，任给 \(c>0\)，有 \(N_R(cT_R)\to\infty\) 且 \(2\sum_{y_{j,R}>cT_R}y_{j,R}^{-2}\to0\)。后一式意味着这个窗内的零点承担趋近一的方差份额。
* 在 \(p_*=3/2\) 分支，每个固定 \(0<u<9/4\) 均有 \(N_R(R^u)=R^{4u/3+o(1)}\)。高度超过 \(R^u\) 的零点承担 \(R^{-2u/3+o(1)}\) 的自方差，却只承担 \(R^{-u+o(1)}\) 的分离两磁区协方差。这两个幂次都有匹配的上下界，取全部整数半径。

## 正场 GHS 不等式给出可叠加的计数

对任一有限非负权 \(f\) 写 \(P_f(t)=\log E e^{tF}\)、\(F=\sum f_x\sigma_x\)。用 \(r_j\) 记此处**未归一化** \(F\) 的正零点高度。给定有限支撑，可先在自由盒证明多变量 Lee–Yang 无零性，再耗尽自由盒。有限支撑自旋的边缘概率收敛，指数和在每个复紧集上一致收敛，极限在正实轴严格正，故 Hurwitz 定理保留无零半平面。所得偶整函数有有限指数型，其成对零点的乘积给出

\[
 P_f(t)=\sum_j\log(1+t^2/r_j^2),\qquad
 E F^2=2\sum_jr_j^{-2},\qquad -\kappa_4(F)=12\sum_jr_j^{-4}. \tag{1}
\]

这一步允许非公度权重。[Fröhlich–Rodriguez，多变量 Lee–Yang 定理](https://arxiv.org/abs/1205.6643) · [有限支撑乘积 LY1–LY2](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-scaling.md)

在有限非负格点场 \(\mathbf h\) 下记 \(m_x(\mathbf h)=E_{\mathbf h}\sigma_x\)、\(C_{xy}(\mathbf h)=\partial_{h_y}m_x(\mathbf h)\)，定义

\[
 W_x(\mathbf h)=m_x(\mathbf h)-\sum_yh_y C_{xy}(\mathbf h),
 \qquad Q(\mathbf h)=\frac14\sum_x h_x W_x(\mathbf h).
\]

在零场 \(W_x=0\)，而 \(\partial_{h_z}W_x=-\sum_y h_y\kappa_{\mathbf h}(\sigma_x,\sigma_y,\sigma_z)\ge0\) 由 GHS 得到，包括重复指标。故 \(W_x\) 对每个场坐标单调且非负。对任意有限多组非负源，只要 \(\mathbf h\ge\sum_i\mathbf h_i\)，逐点分配外层权 \(h_x\) 便有

\[
 Q(\mathbf h)\ge\sum_i Q(\mathbf h_i),\qquad
 Q(tf)=\frac{tP_f'(t)-t^2P_f''(t)}4
       =\sum_j\left(\frac{t^2}{t^2+r_j^2}\right)^2. \tag{2}
\]

在同一个有相互作用的无限模型中，各个小源可以相邻。所有正场导数均可在固定支撑下以有界自旋矩取热力学极限。这个有界零点核与仅取 \(t=0\) 的四阶导数有不同的用途，每个零点在 (2) 中至多贡献一。[Griffiths–Hurst–Sherman，正场三阶不等式](https://doi.org/10.1063/1.1665211)

对方差一的小源 \(Y\)，令 \(d=-\kappa_4(Y)>0\)、\(s=(12/d)^{1/4}\)。若有零点高度至多 \(s\)，它在 \(Q\) 中至少贡献 \(1/4\)。若所有零点均高于 \(s\)，则 (1) 给 \(Q(sY)\ge s^4\sum_j r_j^{-4}/4=1/4\)。这里 \(Q(sY)\) 是在 \(Y\) 的格点系数上施加 \(s\) 倍正场。因而每个小源在自身标准差单位的强度 \(s\) 都至少支付 \(1/4\)。

取单元四面体的四枚固定光滑体源，用同一个固定非负光滑函数 \(g\) 从上盖住其和。写 \(V_{g,r}=\operatorname{Var}M_r(g)\)、\(d_r=-\kappa_4(M_r(g))/V_{g,r}^2\)。逐点 Lebowitz 符号和四面体的原模型下界给出任意 \(\eta>0\) 均有无界的 \(r\) 满足

\[
 d_r\ge c_\eta r^{-a-\eta},\qquad a=(\sqrt{13}-3)/2 .
 \tag{3}
\]

确实，包络四阶和保留四个不同源的全部混合缺口，且固定非负非零体源的方差都与 \(r^3\chi_r\) 相当。四面体下界从固定比的自由盒传到全格已有逐点 Ursell 比较。若保留 \(p=p_*\)，(3) 的 \(a\) 还能取 \(\min\{p-1,p(3-2p)/(3-p)\}\)。[四面体占据估计 (5) 及其全格传递](tetrahedron-occupation.md) · [体方差比较及滑动红外界](free-cylinder-variance.md)

设 \(L=R/r\) 充分大。在 \(\varphi\) 有正下界的开立方体内，可安放 \(k\ge cL^3\) 份支撑互不交的 \(g(\cdot/r)\) 格点平移。固定 \(c_0>0\) 使 \(c_0\) 倍这些权重之和逐点不超过 \(\varphi(\cdot/R)\)。取未归一化的正场强度 \(t=(12/d_r)^{1/4}/(c_0\sqrt{V_{g,r}})\)。由 (2) 得 \(Q(t\varphi(\cdot/R))\ge k/4\)。写 \(\tau=t\sqrt{V_R}\)。对于 \(y_{j,R}>T\)，(2) 的权重至多 \(\tau^4/(T^2y_{j,R}^2)\)，故

\[
 N_R(T)\ge k/4-\frac{\tau^4}{2T^2}.
\]

用滑动红外 \(\chi_R\le C L^2\chi_r\)，有 \(V_R/V_{g,r}\le C L^5\)。选择 \(T\ge 2\tau^2/\sqrt{k}\) 得到

\[
 \boxed{\displaystyle N_R\!\left(C\,d_r^{-1/2}L^{7/2}\right)\ge cL^3 .} \tag{4}
\]

在 (3) 的序列上取 \(R=\lfloor r^{1+\gamma}\rfloor\)。对预定的 \(\epsilon>0\)，先将 \(\eta,\gamma>0\) 选得足够小，使 \((a+\eta)/2+7\gamma/2<(1+\gamma)(a/2+\epsilon)\)。于是 (4) 的窗落在 \(R^{a/2+\epsilon}\) 内，而 \(k\ge c r^{3\gamma}\) 给出正幂个数。这证明第一项。所用大半径 \(R\) 可以离开原来选择的小块记录。

## 全尺度上的方差份额

以下 \(P_R(h)=\log E e^{hF_R}\) 采用未归一化磁场。记 \(m(h)\) 为同一 \(\beta_c\) 下均匀正磁场的全格磁化。只要 \(h>0\)，FKG 单调性给

\[
 0\le P_R'(h)\le C_\varphi R^3m(C_\varphi h),\qquad
 P_R(h)\le C_\varphi R^3 h\,m(C_\varphi h). \tag{5}
\]

对每个非零权点，用全格均匀场 \(h\|\varphi\|_\infty\) 上盖其磁化即可得到第一式。固定 \(R,h\) 时可先在自由盒中比较，两端分别耗尽。临界磁化连续性给 \(m(h)\to0\)。由 (1) 的实导数，对 \(y_{j,R}\ge h\sqrt{V_R}\) 的项有

\[
 2\sum_{y_{j,R}\ge h\sqrt{V_R}}\frac1{y_{j,R}^2}
 \le\frac{2P_R'(h)}{hV_R}
 \le C\frac{m(C h)}{h\chi_R}. \tag{6}
\]

取 \(h=c/\chi_R\) 即付清方差尾，使用了临界 \(\chi_R\to\infty\)。[Aizenman–Duminil-Copin–Sidoravicius，临界自发磁化连续性](https://arxiv.org/abs/1311.1937) · [原格体方差与 \(\chi_R\)](free-cylinder-variance.md)

为同时计数，取 \(0<s\le h\)，记原磁场单位中的零点数为 \(n_R(h)=N_R(h\sqrt{V_R})\)。此时有

\[
 \frac12P_R(s)\le P_R(s)-P_R(s/2)
 \le (\log4)n_R(h)+\frac1{\log2}\left(\frac{s}{h}\right)^2P_R(h). \tag{7}
\]

左侧用 \(P_R(0)=0\) 和凸性。高度不超过 \(h\) 的每项对数差至多 \(\log4\)。高于 \(h\) 的每项用 \(\log(1+s^2/r_j^2)\le(s/h)^2(h/r_j)^2\)，并用 \(x\le\log(1+x)/\log2\) 于 \(0\le x\le1\)。

固定任意充分大的 \(K\)，在 \(\varphi\) 有正下界的子盒内留 \(k\ge c K^3\) 个边长 \(\ell\asymp R/K\) 的立方体。在每个立方体上放相同常数权 \(a_0>0\)，使其和逐点受原探针上盖。令 \(v_\ell=\operatorname{Var}(a_0\sum_{B_\ell}\sigma_x)\)、\(s=v_\ell^{-1/2}\)。正场磁化非负，故可在正场矩母函数中逐点降低源权。FKG 对各块的递增正函数 \(e^{s a_0\sum_{B_\ell}\sigma_x}\) 给乘积下界。由自旋翻转对称及 \(\cosh z\ge1+z^2/2\)，

\[
 P_R(s)\ge k\log(3/2). \tag{8}
\]

固定 \(K\) 时 \(v_\ell\asymp_K R^3\chi_R\)。取 \(h=c/\chi_R\)，则 \(s/h\le C_{K,c}\sqrt{\chi_R/R^3}\to0\)，其中 \(\chi_R\le C R^2\) 由三维红外界给出。(7) 最后一项由 (5) 上盖于 \(C_{K,c}m(Cc/\chi_R)\to0\)。先令 \(R\to\infty\) 得 \(\liminf_R n_R(c/\chi_R)\ge c'K^3\)，再让 \(K\) 任意增大，即得所述计数。磁化上界 (6) 独自只控制方差权，(8) 与有界差分排除了少数单零点付清全部计数的可能。

## \(p_*=3/2\) 时每个幂次窗的计数

此分支已有 \(G(x)=|x|^{-3/2+o(1)}\)、\(m(h)=h^{1/3+o(1)}\)。于是任何内部非退化立方块和原固定光滑探针都满足 \(v_\ell=\ell^{9/2+o(1)}\)、\(V_R=R^{9/2+o(1)}\)。取未归一化场 \(h=R^{-b}\)、\(0<b<9/4\)。对每个这样的固定 \(b\)，

\[
 P_R(R^{-b})=R^{\,3-4b/3+o(1)} . \tag{9}
\]

上界来自 (5)。下界取 \(\ell=\lfloor R^{4b/9}\rfloor=o(R)\)，在正下界子盒放 \(k\ge c(R/\ell)^3\) 个立方体。每份磁压强至少为 \(\log(1+h^2v_\ell/2)\)。因 \(h^2v_\ell=R^{o(1)}\)，其对数因子至少 \(R^{-o(1)}\)。如 (8) 以 FKG 相乘，即给所需下界。[端点的二点与均匀磁化定律 (1)](critical-field-alternative.md)

由 (1) 有 \(n_R(h)\log2\le P_R(h)\)。为证相反方向的幂次，取 \(s=R^{-b-\gamma}\)，其中 \(0<\gamma<9/4-b\) 固定。(7) 的窗外项与 \(P_R(s)\) 之比至多 \(R^{-2\gamma/3+o(1)}\)。故 (7)、(9) 给 \(n_R(R^{-b})\ge R^{3-4(b+\gamma)/3+o(1)}\)，再令 \(\gamma\downarrow0\)。以相邻的两个固定 \(b\) 夹住 \(R^u/\sqrt{V_R}=R^{u-9/4+o(1)}\)，就得题首的 \(N_R(R^u)=R^{4u/3+o(1)}\)。特别地，对固定 \(0<v<u<9/4\) 亦有 \(N_R(R^u)-N_R(R^v)=R^{4u/3+o(1)}\)。

进一步在 (6) 取 \(h=R^u/\sqrt{V_R}\)，此时 \(\chi_R=R^{3/2+o(1)}\)，故

\[
 2\sum_{y_{j,R}\ge R^u}y_{j,R}^{-2}
 \le R^{-2u/3+o(1)},\qquad 0<u<9/4. \tag{10}
\]

这个幂在指数意义下达到。对固定 \(\gamma>0\) 且 \(u+\gamma<9/4\)，区间 \((R^u,R^{u+\gamma}]\) 有 \(R^{4(u+\gamma)/3+o(1)}\) 个零点，各贡献至少 \(2R^{-2(u+\gamma)}\) 的方差。先令 \(R\to\infty\) 再令 \(\gamma\downarrow0\)，得 (10) 左端为 \(R^{-2u/3+o(1)}\)。大于等于 \(9/4\) 的截止也可用任何较小幂的上界控制。

## 同一组零点在远磁区的极点权

仍设 \(p_*=3/2\)，把原有限体源记为 \(B=F_R\)，另取一枚距它至少 \(cR\) 的非零非负固定光滑体形状，记其未归一化磁化为 \(A\)。写 \(C_R=E[AB]=R^{9/2+o(1)}\)，这个幂次由分离支撑上的二点定律和两个测试的正子盒得到。沿 \(hB\) 施真实非负局部场，以 \(r_A(h)=E[Ae^{hB}]/Ee^{hB}\) 观测远磁区。混合 Lee–Yang 表示给出一个概率测度 \(\nu_R\)，支撑在 \(Ee^{zB}\) 未被分子消去的正虚轴零点的高度 \(\alpha\) 上，满足

\[
 \frac{r_A(h)}{h C_R}=\int\frac{\alpha^2}{\alpha^2+h^2}\,d\nu_R(\alpha).
\]

每个 \(A\) 的支撑点周围放半宽 \(c'R\) 的零磁场盒，使它避开整个 \(B\) 支撑。条件于实际外部，最近邻 Gibbs 规格与全加边界比较给 \(r_A(h)\le C R^3 m^+_{\lfloor c'R\rfloor}=R^{9/4+o(1)}\)，统一于所有 \(h>0\)。因此

\[
 \nu_R\{\alpha\sqrt{V_R}\ge R^u\}
 \le \frac{2r_A(h)}{h C_R}\le R^{-u+o(1)},
 \qquad h=R^u/\sqrt{V_R},\quad u>0. \tag{11}
\]

这个尾界也有匹配的下界。将 \(\nu_R\) 映至方差单位得到 \(\widehat\nu_R\)，写

\[
 p_R(t)=\frac{\sqrt{V_R}\,r_A(t/\sqrt{V_R})}{t C_R}
       =\int\frac{y^2}{y^2+t^2}\,d\widehat\nu_R(y).
\]

由 GKS，\(E[A B^{2k+1}]\ge0\) 于每个 \(k\ge0\)。在 \(h_0=1/\sqrt{V_R}\) 处，分子 \(E[A e^{h_0 B}]\ge h_0 C_R\)，分母由 (1) 和 \(\log(1+x)\le x\) 上盖于 \(e^{1/2}\)。又因 \(r_A'(h)=\operatorname{Cov}_{hB}(A,B)\ge0\)，对全部 \(t\ge1\) 均有 \(p_R(t)\ge e^{-1/2}/t\)。令 \(U_R=\sqrt{V_R}\,r_A(+\infty)/C_R\)，其中 \(r_A(+\infty)\) 是只将 \(B\) 的正权支撑置正时 \(A\) 的实际均值。于是 \(p_R(t)\le U_R/t\)。对 \(t>T\)，在 \(y\le T\) 上积分核不超过 \(2(T/t)^2y^2/(y^2+T^2)\)，从而

\[
 \widehat\nu_R((T,\infty))\ge p_R(t)-2(T/t)^2p_R(T).
\]

取 \(t=4e^{1/2}(1+U_R)T\)，扣除项至多第一项的一半。结合在 \(y>T\) 时 \(y^2/(y^2+T^2)\ge1/2\)，得到直接依赖于物理置正均值的双边窗尾

\[
 \frac{1}{8e(1+U_R)T}\le\widehat\nu_R((T,\infty))\le\frac{2U_R}{T},
 \qquad T\ge1 .
\]

这对任意零场有限非负磁源 \(A,B\) 及任意 \(C_R>0\) 都成立。回到分离的临界端点磁源，上段的普通加号盒估计给 \(e^{-1/2}\le U_R\le R^{o(1)}\)。故每个固定 \(u>0\) 都有 \(\widehat\nu_R((R^u,\infty))=R^{-u+o(1)}\)。

这里由零场 \(C_R\) 归一化的是混合协方差的极点权，可以在某些零点为零。以 \(\mu_R=\sum_j2y_{j,R}^{-2}\delta_{y_{j,R}}\) 记 \(B\) 自己的方差权。用两个截止的匹配尾幂作差，任给固定 \(0<u<v<9/4\)，有

\[
 \frac{\widehat\nu_R((R^u,R^v])}{\mu_R((R^u,R^v])}
 = R^{-u/3+o(1)}. \tag{12}
\]

这是同一批真实零点被两枚宏观分离磁源读取时的差额。两个概率测度各自的总质量都是一。(11) 把远区的协方差权集中在比 (10) 更低的高度，但两者仍可共同逃出每个固定窗。[混合正谱及固定源热力学极限 MR9–MR13](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) · [普通加号盒中心磁化的端点定律](critical-field-alternative.md)

各结论所给窗口都可增长。即便每个正幂窗的计数与方差尾已定，首零点仍可能以慢于任意正幂的速度趋向无穷。要由这些零点取得原磁化场的非高斯子列，尚须在同一固定探针上证明一个固定高度窗实际含有零点。
