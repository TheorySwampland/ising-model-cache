# 三维时间带内有限强度的实际自旋预测

取原临界无限自由态的一个方差归一化高斯场子极限 \(X\)。写 \(b=b_R\)、\(a=b^2R^3\asymp1/\chi_R\)，\(C\) 为 \(X\) 的位置差协方差测度，\(\gamma=C(\{0\})\)。无需子列满足 SQ 记录。设 \(D\) 为有界开集，边界 Lebesgue 零测，\(D_R=\{x:x/R\in D\}\)。在每个 \(D_R\) 格点开独立速率 \(a\) 的 Poisson 时钟，到 \(t\) 为止响过就报告该点的实际原自旋和位置。记 \(Z_z={\bf1}_{\{\mathrm{报告}\}}\sigma_z\)，\(U_R=\Psi_R(A)\) 为固定非负光滑紧支撑体源。若 \(\gamma=0\)，则

$$
\sup_{0\le t\le T}
E\left|E[U_R\mid Z]-
 \left([(1-p)I+pG_{D_RD_R}]^{-1}F_R\right)^{\mathsf T}Z
\right|^2\longrightarrow0,\qquad T<\infty ,
\tag{1}
$$

其中 \(p=1-e^{-at}\)，\(F_R(z)=E[U_R\sigma_z]\)。右边的线性系数只取决于原二点函数、窗口和强度；带正负符号的实际观测值才是随机量。以下证明采用[有限图协方差流 (1)–(27)](https://github.com/TheorySwampland/ising-model/blob/18cfbfb38e5737cf6ed73278376a59634ab1a7a2/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-covariance-flow.md)。三维所需的空间估计在下文给出。

## 给三维时钟的协方差流付清噪声

先取有限自由外盒。给两份独立无源整数电流加上 \(D_R\) 的独立时钟；未删根第一次响时清除其完整分量。记 \(B_s\) 为剩余图，\(G_{B_s}\) 的删点行列补零。对非负源系数 \(w=bA(\cdot/R)\) 或 \(w=b{\bf1}_{D_R}\)，记

$$
J_s=aG_{B_s,D_RD_R},\qquad
f_s=\sqrt a\,(G_{B_s}w)|_{D_R},\qquad
\ell_s=C_0(w,w)-C_{B_s}(w,w).
$$

\(C_0(w,w)\) 是初始图中的磁化方差。上述原文的 (1)、(3)、(5)–(7) 对任意有限根集成立，根集的几何没有进入换源推导。使用未再除以 \(C_0(w,w)\) 的规范，

$$
dJ_s=-J_s^2ds+d\mathsf M_s,\qquad
df_s=-J_s f_s ds+dN_s,\qquad
E\ell_t=E\int_0^t\|f_s\|^2ds .
\tag{2}
$$

在原图写 \(U_w(y,z)=-\kappa(M_w,M_w,\sigma_y,\sigma_z)\ge0\)。原根二阶矩恒等式、未删图上盖及带源四阶缺口的退火收缩给

$$
E\sup_{s\le T}\|N_s\|^2
\le 4T a^2\sum_{y,z\in D_R}G(y,z) U_w(y,z).
\tag{3}
$$

所有确定性上界可先在原无限自由态求得，再以固定 \(R\) 的有限个矩收敛用于外盒耗尽；随机的剩余图仍在相应有限盒中。正源的原始势有

$$
\sup_y (G w)(y)\le C b\chi_{cR}\le C b\chi_R
          \le \frac{C}{\sqrt a\,R^{3/2}},\qquad
\sup_s\|J_s\|_{\rm op}\le\sup_y a\sum_{z\in D_R}G(y,z)\le C .
\tag{4}
$$

这里各固定紧集可并入同一 \(cR\) 盒，使用固定倍数的磁化率比较及原方差 \(b^{-2}\asymp R^3\chi_R\)。第一式只需在 \(D_R\) 上。固定配对的四点 Hessian 正性给 \(U_w(y,z)\le2(Gw)(y)(Gw)(z)\)。在 (3) 的 \(|y-z|\le\epsilon R\) 部分，用 (4) 及 \(|D_R|\le C R^3\)，得到 \(C T a\chi_{\lfloor\epsilon R\rfloor}\)。在 \(|y-z|>\epsilon R\)，MMS 给 \(G(y,z)\le C_\epsilon\chi_R/R^3\le C_\epsilon/(aR^3)\)。这一部分至多

$$
C_{\epsilon,T}\,b^2\sum_{y,z\in D_R} U_w(y,z)
=C_{\epsilon,T}\mathcal D(w,w,b{\bf1}_{D_R},b{\bf1}_{D_R}),
\tag{5}
$$

其中 \(\mathcal D=-\kappa_4\) 为四线性形式。各源由同一枚固定平滑非负包络的 \(b\) 倍逐点上盖。该包络的原归一化四阶缺口沿高斯子列趋零，利用四点缺口逐点非负即得 (5) 消失。这一步对两种 \(w\) 同时成立。

协方差格点测度 \(a\sum_zG(z)\delta_{z/R}\) 收敛至 \(C\)，在宏观原点以外仅有连续密度。因此

$$
\lim_{\epsilon\downarrow0}\limsup_R a\chi_{\lfloor\epsilon R\rfloor}
=\gamma .
\tag{6}
$$

先固定 \(\epsilon\) 令 (5) 消失，再用 (6)。无接触时两种源的 (3) 都趋零。[原场尺度及接触项的测度识别](slab-markov-spectrum.md)

## 随机清除与真实后验

令 \(n_R=R^3\) 仅用于写出空间向量的量级。由 (4)，\(\|f_0\|_\infty\le C/\sqrt{n_R}\)、\(\|f_0\|_2\le C\)。对任意确定性的时变向量 \(\|v_s\|_\infty\le B/\sqrt{n_R}\)，每次真实跳跃的矩阵减量逐项非负，故

$$
\|\Delta J\,v_s\|_2
\le \frac{aB}{\sqrt{n_R}}\|\Delta G_{D_RD_R}{\bf1}_{D_R}\|_2
=B\,\|\Delta f_s^{\,b{\bf1}_{D_R}}\|_2 .
$$

用到了 \(\sqrt a=b\sqrt{n_R}\)，故 (3) 对窗口源的界正好控制测试后的矩阵鞅。平方求和、Doob 不等式使 \(\int d\mathsf M_s\,v_s\) 的固定时限均方上确界趋零。

以下给出稳定化所需的代数。对任何确定 \(v\) 满足同一坐标界，\(X_s=J_s(I+sJ_0)v-J_0v\) 满足

$$
dX_s=-J_sX_s\,ds+d\mathsf M_s(I+sJ_0)v .
$$

原矩阵的行和界保持右端测试的坐标预算。对每个固定次数的 \(J_0^jv\) 同理。以多项式在固定 \(s\in[0,T]\)、\(\lambda\in[0,C]\) 上一致逼近 \((1+s\lambda)^{-1}\)，先取固定次数的格点极限，再提高次数，得 \((J_s-J_0(I+sJ_0)^{-1})v\) 的均方上确界趋零。取 \(v=f_0\)，再对 \(Y_s=f_s+sJ_s f_0-f_0\) 使用 \(dY_s=-J_sY_sds+dN_s+s\,d\mathsf M_s f_0\)，可得

$$
E\sup_{s\le T}\|f_s-(I+sJ_0)^{-1}f_0\|_2^2\longrightarrow0 .
$$

两边的空间范数有一致上界。结合 (2) 得 \(E\ell_t-Q_R(t)\to0\) 在固定强度区间上一致，其中 \(Q_R(t)=t f_0^{\mathsf T}(I+tJ_0)^{-1}f_0\)。在真实单层自旋测度，投影到三值向量 \(Z\) 所张成线性空间的解释方差恰为 \(Q_R((e^{at}-1)/a)\)。给出全部 \(Z\) 的非线性解释方差，上界是同一掩码律的原双无源电流命中权 \(E\ell_t\)。因 \(Q_R\) 递增，真实后验与最佳线性统计的均方差至多 \(E\ell_t-Q_R(t)\)。这证明 (1)。固定 \(R\) 时真实自旋与掩码仅有有限个原子，非零自旋原子的分母由有限能控制。先令自由外盒耗尽再令 \(R\to\infty\)，无需在无限图上定义适应时钟历程。[精确自旋预测夹逼 (24)–(27)](https://github.com/TheorySwampland/ising-model/blob/18cfbfb38e5737cf6ed73278376a59634ab1a7a2/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-covariance-flow.md#actual-revealed-spin-posterior)

## 宏观线性预测与完整时间带的差

把 \(D_R\) 上的数组延拓为格胞常值函数。记 \(C_D\) 为 \(L^2(D)\) 上先零延拓、再同 \(C\) 卷积并限制回 \(D\) 的有界正算子，\(F_D=(C*A)|_D\)。在固定大盒的 \(L^2\) 中，\(aG_{D_RD_R}\) 按格胞平均、常值嵌入后强算子收敛至 \(C_D\)。先对光滑函数在整盒卷积：\(a\sum G\delta_{z/R}\) 在固定紧集上一致有界且弱收敛，光滑测试的平移构成紧函数族，给一致收敛和可忽略的格胞误差。再利用 (4) 的 Schur 界作 \(L^2\) 逼近，\(D_R\) 的格胞指示函数因边界零测而强收敛。类似地 \(bR^3 F_R\) 在 \(L^2(D)\) 强收敛至 \(F_D\)。这些强收敛即使有接触项也成立，届时 \(C_D\) 含 \(\gamma I\)。

在真实原自旋给定时对掩码取平均，(1) 右边的预测变成 \(b\sum_{z\in D_R}l_R(z)\sigma_z\)。其格胞系数满足

$$
l_R=\tau_R(I+\tau_R aG_{D_RD_R})^{-1}(bR^3F_R)
\longrightarrow l_t=t(I+tC_D)^{-1}F_D\quad\text{于 }L^2(D),
\qquad \tau_R=\frac{e^{at}-1}{a}\to t .
$$

收敛来自预解式恒等式和正算子预解范数 \(\le1\)。原自旋上的均方误差由同一 Schur 界乘系数的 \(L^2\) 误差控制，故 \(l_t\) 可由固定带内光滑紧支撑函数任意逼近。真实后验在对掩码作相同条件平均后，由 Jensen 保留 (1) 的逼近。未对掩码平均的最佳线性统计本身含有抽样噪声。

若 \(D\Subset S\) 位于[有正厚度的时间带](slab-markov-spectrum.md)中，\(U_R\) 位于其一侧，令 \(m_R=E[U_R\mid\sigma_{S_R}]\)，\(N_A=\lim_R E m_R^2\) 为该文由原反射二点给出的常数。无接触时 (1) 给精确的有序极限

$$
\lim_R E|m_R-E[U_R\mid Z]|^2
=N_A-t\langle F_D,(I+tC_D)^{-1}F_D\rangle .
\tag{7}
$$

确实，带内报告加上独立掩码是完整时间带与独立掩码的子信息，故 \(E[m_R\mid Z]=E[U_R\mid Z]\)。强算子收敛使最佳线性解释方差收敛至 (7) 右侧的减项。该减项等于

$$
\sup_{l\in L^2(D)}
  \{2\langle l,F_D\rangle-\langle l,C_D l\rangle -t^{-1}\|l\|_2^2\}.
$$

先取 \(t\to\infty\)，再以有界开盒耗尽 \(S\)，极限是 \(\|P_S X(A)\|_2^2\)。因此 (7) 在这两个外极限后恰保留 \(e_A=N_A-\|P_S X(A)\|_2^2\)。对时间带判据所选的两枚测试，两个 \(e_A\) 均严格为正，乘积至少为该文的 \(\delta^2\)。这精确指出了证明非高斯尚须控制的强度极限：有限强度的实际自旋预测已回到原格，随 \(R\) 增长的强度仍可能携带额外信息。

## 有接触原子时的局部费用

有 \(\gamma>0\) 时，(3) 的近对角粗上界在有序极限至多 \(C T\gamma\)。充分消去的实际量是两种源各自的

$$
\lim_{\epsilon\downarrow0}\limsup_R
a^2\sum_{\substack{y,z\in D_R\\|y-z|\le\epsilon R}}
G(y,z)\mathcal D(w,w,e_y,e_z).
\tag{8}
$$

若 (8) 为零，(1)、(7) 照样成立。仅从固定平滑测试的高斯极限，目前未推出这项局部估计。

即使目标与观察区分离，弱高斯收敛也容许微观重复报告留下正的非线性增益。作如下概率对照：两个分离的单位体窗各均匀排列 \(N\) 个小块，每块由 \(s\) 枚完全相同的微观符号组成，\(N,s\to\infty\)。给定一个标准高斯 \(\Theta\)，所有块符号条件独立，均值为 \(\tanh(\lambda\Theta/\sqrt N)\)，\(\lambda>0\) 固定。取第二窗归一化和 \(U=N^{-1/2}\sum_{j\in D_2}\sigma_j\)，只在第一窗各格点以 \(p=1-e^{-t/s}\) 报告。条件中心极限定理再对 \(\Theta\) 积分，给固定平滑体测试的联合高斯极限：密度归一后是独立白噪声加共同的高斯常数模 \(\lambda\Theta\)。不同块符号的协方差是 \(E[\tanh^2(\lambda\Theta/\sqrt N)]=(\lambda^2+o(1))/N\)。

令 \(K_i\) 为第一窗第 \(i\) 块的报告数。真实数据可读取 \(N^{-1/2}\sum_i{\bf1}_{K_i>0}\sigma_i\)，故投影到这个统计已给解释方差的极限下界 \(\lambda^4 q/(1+\lambda^2 q)\)，其中 \(q=1-e^{-t}\)：它与 \(U\) 的协方差趋于 \(\lambda^2 q\)，自己的方差趋于 \(q+\lambda^2q^2\)。原微观三值向量的最佳确定性线性估计则因块和块内位置的置换对称，只需投影到 \(N^{-1/2}\sum_iK_i\sigma_i\)。此时协方差趋于 \(\lambda^2 t\)，方差趋于 \(t+t^2+\lambda^2t^2\)，故线性解释方差是同一表达式中取 \(q=t/(1+t)\)。对 \(t>0\) 两者严格分开。这个概率模型说明了 (8) 可能涉及的微观重复信息；三维最近邻 Ising 的该项仍须在原图估计。
