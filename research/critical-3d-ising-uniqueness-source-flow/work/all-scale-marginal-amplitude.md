# 每一尺度的临界二点振幅下界

原三维最近邻临界无限自由态中，记
\[
 \chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
 A_R=\chi_R/R^{3/2},\qquad B_R=\sum_{|x|_\infty\le R}G(x)^2,\qquad
 L_R=1+\log B_{\lfloor R^{1/25}\rfloor}.
\]
采用本单元的原格滑动下指数 \(p_->1\) 以及邻单元的加权四点树图和有限强度清除估计。存在与 \(R\) 无关的 \(\sigma>0\)，使
\[
 \frac{A_R}{L_R^\sigma}\longrightarrow\infty,\qquad
 \inf_{cR\le |x|_\infty\le CR}
       \frac{R^{3/2}G(x)}{L_R^\sigma}\longrightarrow\infty
             \quad(0<c<C<\infty).                                      \tag{1}
\]
由于 \(B_u\ge c'\log(2+u)\)，分母可改用 \((\log\log R)^\sigma\)。原有的 \(B_R/[\log R(\log\log R)^{\sigma_0}]\to\infty\) 控制二点平方的历史总和。式 (1) 直接约束当前原格壳中的每一对点，容许历史振幅起伏。[本单元的原格滑动下指数](separator-scale-rigidity.md) · [累积 bubble 的原估计](../../critical-3d-ising-lorentzian/work/iterated-bubble-growth.md) · [加权原格树图](../../critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md)

## 记录的协方差与精度

选固定 \(1<s<\min(p_-,3/2)\)。于是 \(\chi_r/\chi_R\le C(r/R)^s\) 对 \(1\le r\le R\) 一致成立。MMS 给 \(q(r)=G(re_1)\le C\chi_r/(1+r)^3\)。固定充分大的 \(m\) 使 \(\chi_{mR}\ge2\chi_R\)，在两盒之差逐点用 \(G(z)\le q(R)\)，可得反向 \(q(R)\ge c\chi_R/R^3\)。各固定倍率的 \(\chi\) 可比，且 \(q(|x|_1)\le G(x)\)，故 (1) 第二式由第一式推出。另外
\[
 J_R=\sum_{k\le R}(1+k)q(k)\le C\chi_R/R                                    \tag{2}
\]
由分二幂环求和及 \(s>1\) 得到。于是 \(A_R\to\infty\)。否则有一列 \(J_R/\sqrt R\) 有界，在邻单元的有界记录轮廓 (1) 中，\(J_{\lfloor vR\rfloor}/\sqrt R\to\lambda v+\zeta\)，其中 \(\zeta>0\)；但 (2) 在 \(vR\) 配合滑动界给上界 \(C v^{s-1}\sup A_R\)，令 \(v\downarrow0\) 矛盾。[有界记录的原格折叠轮廓](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

反设 \(A_N/L_N^\sigma\) 沿无界整数列有界。在 \(1\le r\le N\) 选择令 \(A_r/L_r^{2\sigma}\) 最小的整数 \(R\)。这些历史最小值趋零，故 \(R\to\infty\)，并有 \(A_R\le C L_R^{2\sigma}\)。对任一固定 \(0<v\le1\)，平方和的固定倍数比较 \(B_{2u}\le C B_u\) 给 \(L_{\lfloor vR\rfloor}/L_R\to1\)。在这列记录上，
\[
 v^{3/2}\le\liminf\frac{\chi_{\lfloor vR\rfloor}}{\chi_R}
 \le\limsup\frac{\chi_{\lfloor vR\rfloor}}{\chi_R}\le C v^s .             \tag{3}
\]
取进一步原格协方差聚点。其位置测度在原点外有连续密度，(3) 排除原点接触质量，且立方体的边界为零质量集，故 (3) 的界限适用于极限的盒质量。原正质量表示使其逆谱为 \(P(|k|^2)\)，\(P\) 为完全 Bernstein 函数。若 \(P(u)=\alpha+\beta u\) 且 \(\beta>0\)，Yukawa 或 Coulomb 的盒质量至多 \(C'v^2\)，与 (3) 矛盾；\(\beta=0\) 时非零常谱给原点原子，亦被 (3) 排除。由此同一批低振幅记录给出非仿射逆谱。[径向质量表示及其倒数](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md)

## 用当前振幅支付清除误差

以 \(b_R=(R^3\chi_R)^{-1/2}\) 归一原格体源 \(b_R\sum_xw_x\sigma_x\)，记 \(\|w\|_*=\|w\|_\infty+R^{-3}\sum_x|w_x|\)。四个可依 \(R\) 的任意实源的混合四阶缺陷至多 \(C e_R\prod_i\|w_i\|_*\)，其中
\[
 e_R=R^{-1}+A_R^2/L_R.                                                    \tag{4}
\]
确实，在最短端点间距不足 \(\lfloor R^{1/2}\rfloor\) 处用交叉配对及 \(\|G*|w|\|_\infty\le C\|w\|_*\chi_R\)，近碰花 \(O(R^{-3/2})\)。其余配置用加权树图，其系数至多 \(C/L_R\)。将四条腿分别以 \(\|G*|w|\|_4\le C\|w\|_* R^{3/4}\chi_R\) 求和，归一后给 \(C A_R^2/L_R\)。后一卷积估计在距离 \(R\) 内用核的 \(\ell^1\)，在外部用滑动红外的 \(\ell^4\) 尾界，对全格成立。[加权树图，式 (1)](../../critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md) · [移动带号源的卷积预算](../../critical-3d-ising-lorentzian/work/logarithmic-current-mixing.md)

设 \(U=2+A_R,\ \delta=U^{-4}\)。在反设记录上 \(L_R=O(\log R)\)，所以 \(\delta R\to\infty\)；取 \(\sigma<1/4\) 时亦有 \(e_R\to0\)。设 \(I\) 为半径 \(\lfloor\delta R\rfloor\) 的内盒，\(S\) 为它与固定宏观外盒之间的整壳，\(O\) 为外部。令 \(C_R(x,y)=G(x-y)/\chi_R\) 为格点矩阵，\(Q=C_R^{-1}\)，\(C_t=(Q+t{\bf1}_S)^{-1}\)。\(\mathcal K_t(u,v)\) 表示壳上每格以速率 \(1/\chi_R\) 运行原清除至 \(t\) 的平均余图源二点。对 \(\|u\|_*,\|v\|_*\le D\)，有限强度比较给
\[
 |\mathcal K_t(u,v)-\langle u,C_t v\rangle_R|
      \le C D^2(1+t)^7 e_R^{1/6},\qquad
 |\mathcal K_t(u_I,v_O)|\le C D^2 U^2 t^{-1/2}.                       \tag{5}
\]
第一式的核上盖在任一固定倍数盒内为 \(C R^{-3}[R/(1+|z|)]^\gamma\)，\(\gamma=3-s<2\)，直接由滑动界及 MMS 得到。因而以 \(\varepsilon=e_R^{1/3}\) 分割清除鞅的平方跳跃，近、远两部分分别支付 \(C\varepsilon^{3-\gamma}\)、\(C\varepsilon^{-\gamma}e_R\)，总计 \(C e_R^{s/3}\)。原矩阵有一致行和，其卷积核在固定盒上的 \(\ell^{4/3}\) 范数至多 \(CR^{-3/4}\)，因为 \(4\gamma/3<3\)。代入确定性矩阵与随机向量的耗散估计，平方根给 \(e_R^{s/6}\le e_R^{1/6}\)，时间费用仍为 \((1+t)^7\)。[有限强度耗散证明](../../critical-3d-ising-lorentzian/work/logarithmic-shell-exclusion.md#有限强度的双线性误差)

第二式在固定外半径的六面折叠中，先用 (2) 得总出口期望 \(Cq(cR)(\chi_{CR}+R J_{CR})\le C U^2\)；回到内盒的短跳费用至多 \(Cq(cR)\chi_{2\delta R+2}\le C U^2(\delta+R^{-1})^s=o(1)\)。可以选同一含根确定域使短跳总质量至多 \(1/2\)，出口至多 \(C U^2\)。在每张清除余图上迭代内盒停止核，得到支撑在壳中且 \(\ell^\infty\) 范数至多 \(C U^2D\) 的壳源。其清除方差至多 \(C U^4D^2/t\)，外源原方差至多 \(C D^2\)，故 Cauchy–Schwarz 给 (5)。带号源分正负部分。每次先在固定 \(R,t\) 耗尽有限自由盒，\(\ell^1\) 源可先截断再用 \(*\) 范数撤去截断。[折叠短跳及停止壳源](../../critical-3d-ising-lorentzian/work/stopped-shell-contact.md) · [一般精度源的真实清除上界](../../critical-3d-ising-lorentzian/work/logarithmic-shell-exclusion.md#真实厚壳对内外源的全部交叉项)

## 在同一列支付逆谱测试

上述非仿射聚点给固定外测试和缩小到原点的内测试，其三轴三阶差分记为 \(g,f\)。取壳外半径小于外测试到原点的正距离。存在与所选聚点无关的固定整数 \(K\)，使
\[
 |\langle f,Qg\rangle_R|\ge c_0>0,\qquad
 \|Qf\|_*+\|Qg\|_*\le C\delta^{-K}.                                    \tag{6}
\]
这里 \(\prod_i k_i^6 P(|k|^2)\) 非多项式，故其逆 Fourier 分布与某个支撑在原点外的固定测试有非零配对。近似单位元的频域多项式上界与外测试的快速衰减足以在当前 \(\delta R\to\infty\) 下传递配对。\(*\) 范数的指数只由统一的格点乘子多项式上界、Stieltjes 单轴导数界和所取差分阶数给出。[非仿射精度及移动内源估计](../../critical-3d-ising-lorentzian/work/bubble-growth-window.md#沿非仿射协方差记录取逆谱配对)

\(C_tQf=f,C_tQg=g\)，且两原测试均在壳上为零。由对称性消去内盒与内盒项，把 (6) 左侧写成两项内盒对壳、两项内盒对外部的精度源配对。前者用 \((C_t)_{SS}\preceq t^{-1}I\)，后者用 (5) 两式，得到
\[
 c_0\le C U^{8K}\big[(1+U^2)t^{-1/2}+(1+t)^7 e_R^{1/6}\big].          \tag{7}
\]
固定 \(D_0=20(K+1)\)，取 \(t=U^{D_0}\)。因 \(U\to\infty\)，第一项消失。第二项中令 \(M=8K+7D_0+1\)，由 (4) 有上界
\[
 C U^M (R^{-1/6}+L_R^{-1/6}).
\]
固定 \(\sigma=1/[24(M+1)]\)，反设给 \(U\le C L_R^{2\sigma}\)，故这两项也消失，与 (7) 冲突。这对任何有界比值的反例子列成立，即得 (1)。结论容许 \(\liminf\log\chi_R/\log R=3/2\)。[原格精度对偶恒等式，式 (8)](../../critical-3d-ising-lorentzian/work/logarithmic-shell-exclusion.md#精度配对与矛盾)
