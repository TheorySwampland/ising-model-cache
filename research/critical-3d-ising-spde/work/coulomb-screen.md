# Coulomb 尺度上的硬钉平面与四点损失

2026-11-30，作者推导。取精确临界的三维最近邻 Ising 无限自由态 \(\mu\)。在 \(p_*=1\) 的一列对数占比趋一的尺度上，两张相距 \(\asymp R\) 的稀疏面各钉约 \(1/u_R\) 个正自旋。两组钉全部为正的互作用自由能有严格正的 Gaussian 极限。但在每个充分大的入选尺度，以实际钉对的零场二点函数之和预测这项自由能，会以趋一概率**高估至少 \(R^{-o(1)}\)**。同一尺度上的原题磁化四阶缺口也有这个下界，并且趋于零。若经典归一化有正 Coulomb 振幅，下界变为 \(c/\log R\)，适用于全部充分大的整数尺度。

## 尺度与单壳容量

记 \(q(l)=G(le_1)\)、\(\chi_R=\sum_{|x|_\infty\le R}G(x)\)、\(u=u_R=\sqrt{\chi_R/R^3}\)，体场取 \(X_R(f)=(R^3u)^{-1}\sum f(x/R)\sigma_x\)。沿用库中端点 \(p_*=\liminf[-\log q(l)]/\log l=1\) 的尺度定理。它给出截止二幂层 \(N_j\to\infty\)、层集合 \(A_j\) 满足 \(|A_j|/N_j\to1\)。对这些层中的任意整数 \(R\)，光滑体场及固定阶矩收敛到协方差 \(C(x)=1/(I_Q|x|)\) 的 GFF，其中 \(I_Q=\int_{[-1,1]^3}|x|^{-1}dx\)。下列界在每个固定 \(M\) 的 \(|z|_\infty\le MR\) 内一致，\(\epsilon_j\downarrow0\)。

\[
 G(z)\le C_M u^2 \left(\frac{R}{1+|z|_\infty}\right)^{1+\epsilon_j},
 \qquad R u^2\ge cR^{-\epsilon_j},\qquad u^2\le C/R.                 \tag{1}
\]

中间一项取 \(z=0\)，末项用红外上界。格点高阶函数的离对角定理进一步给 \(G(x-y)/u^2\to C((x-y)/R)\) 的局部一致逼近，\( -\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)/u^4\to0\) 在两两分离的紧构型集上一致。归一化常数由单位立方体的易感率固定。[端点选尺度与内区上界 (3)–(6)](../../critical-3d-ising-lorentzian/work/coulomb-scale-selection.md) · [格点高阶函数的离对角定理](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)

固定四个小窗口，使 \(a,b\) 的物理中心距离为很小的固定正数，\(c,d\) 离 \(b\) 远得多，且四窗两两分离。选 \(b\) 中心、半径为 \(R\) 的固定小比例的立方壳，使 \(a\) 在内、\(c,d\) 在外，各有固定比例的余量。定义

\[
 L_{\rm ax}(R)=1+\sum_{l=1}^R q(l),\qquad
 e_R=\frac{R u^2}{L_{\rm ax}(R)}.
\]

原 \(ac\) 有源电流的奇边路径必穿过此壳。每个整数半径取一点，得到 \(\asymp R\) 点，两层编号相差 \(l\) 时点距至少为 \(l\)。MMS 上界给这些点的均匀概率权的 \(G\)-能量至多为 \(C L_{\rm ax}(R)/R\)。壳可选在半径小于 \(R/2\) 内。独立增广 \(bd\) 腿在壳上的一访权为 \(G(b,x)G(x,d)/G(b,d)\asymp u^2\)。同壳二访权至多 \(C u^2G(x-y)\)。这是单壳容量比较所需的两个估计，使用的位移均在固定的离对角紧集，\(G(x-y)\) 自身保留到原格。由条件二阶矩及原双电流的单侧比较，得到在这些固定窗口上一致的下界

\[
 {\mathbb P}^{ac,bd}(a\leftrightarrow b)\ \ge c e_R,\qquad
 U_{abcd}:=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
      \ \ge c u^4 e_R,\qquad
 e_R\ge\frac{cR^{-\epsilon_j}}{\log(2+R)}.                            \tag{2}
\]

第二式用精确切换因子 \(2G(a,c)G(b,d)\)，末式用 \(q(l)\le C/(1+l)\)。因此对每个 \(\delta>0\)，所有充分大的入选 \(R\) 都有 \(e_R\ge R^{-\delta}\)。离对角四点收敛同时迫使 \(e_R\to0\)。在原题固定非零正探针 \(\varphi\) 的一处正值开球内安排这四个窗口，正核求和、再除以 \(\operatorname{Var}(X_R(\varphi))^2\) 得 \(D_R\ge c_\varphi e_R\)。同一列上 \(D_R\to0\)。单原生路径的容量及更早的 \(p_*=1\) 次幂下界均已有推导，此处在上述同一批长 Coulomb 窗口保留了它们，并可将四个位置限制在薄面上。[单壳容量式 (3) 及径向路径](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md#conditional-capacity-over-separated-shells) · [先前的稀子列次幂读数](../../critical-3d-ising-lorentzian/work/all-radius-pulse.md)

另有一个更强的条件分支。若实际 SQ 半径上 \(\limsup R h_R>0\)，其中 \(h_R=q(n_R)\)、\(n_R\asymp16R\)，MMS 在固定小球内给 \(G(x-y)\ge h_R\)。正测试的经典归一化方差沿子列有正下界。按库中经典全场定理，其唯一振幅 \(A_c>0\)，故 \(G(z)\sim A_c/|z|\) 于全部大位移，\(\chi_R/R^2\to A_c I_Q\)。上面的归一化 GFF 收敛与内区上界遂覆盖全部大 \(R\)，且 \(e_R\asymp1/\log R\)。单有 \(p_*=1\) 时，以上只在所选 Coulomb 窗口使用。[SQ 记录的二点输入](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md) · [经典归一化全场定理](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md)

## 确定面网的接触方差

取有限张法向相同、物理距离为正的仿射平面。令 \(E:\mathbb R^2\to\mathbb R^3\) 的两列为固定的切向格基，\(c_{j,R}/R\to c_j\)。设 \(L=\lceil R u\rceil\)、\(m=L/R\sim u\)。由 (1) 确有 \(Ru\to\infty\)。对有界紧支撑的连续测试或矩形示性函数定义

\[
 V_{j,R}(t)=u\sum_{z\in\mathbb Z^2}t(mz)\sigma_{c_{j,R}+LEz}.
\]

固定有限组体、面读数联合收敛，含全部固定阶矩。极限为 GFF 的体读数以及各面上的 \(T_j(t)+W_j(t)\)。\(T_j\) 是同一 GFF 在 \(s\mapsto c_j+Es\) 上按参数面积 \(ds\) 积分的迹。\(W_j\) 是按 \(ds\) 的单位白噪声，各面独立，并与 GFF 独立。旧结果给出整坐标平面 Bernoulli 抽样的对应迹加白噪声，此处面网预先固定。下节的随机抽取在这张网中再作真实的全正条件化。[中间抽样密度的原态读数](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit/work/coulomb-sampling-channel.md)

证明时把每个读数写作 \(u^{-1}\int \sigma\,d\lambda_R\)，体原子权为 \(R^{-3}f(x/R)\)，面原子权为 \(u^2t(mz)\)。先取非负测试。核 \(H=G/u^2\) 在一方测度下的行和一致有界。对体测度用 (1) 的三维壳和；对面测度去掉最近的一个网点，半径 \(\eta R\) 内的余和至多 \(C\eta^{2-s}+o(1)\)，其中固定 \(1<s<3/2\) 且 \(1+\epsilon_j\le s\)。最近点自身的贡献至多 \(C\)，因 \(G\le1\)。同一面上两格均在网中时，最近项恰是相同点，给出 \(\int t(s)t'(s)\,ds\)。体与面配对可先对体积分，小球行和趋零。离开对角的 Riemann 和给全部其余二点量。

对于四点核 \(U/u^4\)，遇到指定的一对坐标相距至多 \(\eta R\)，选将该对**分开**的配对。切换界 \(0\le U_{1234}\le2G_{13}G_{24}\) 可用任何配对。乘积核的两条独立边各自端点边际由刚才的行和控制。因此这对坐标接近的积分至多为 \(C\sup_x\lambda_R(B(x,\eta))=O(\eta^2)+o(1)\)，包括面网点完全相同的情形。离对角的积分由四点局部一致收敛趋零。任何固定非负线性组合的四阶累积量由此趋零。Lee–Yang 四阶判据和一致 Gaussian 矩界给标量高斯收敛，正系数开锥上的矩多项式确定全部混合矩，符号测试可拆成正负部。接触项留在二点函数中。[Lee–Yang 四阶判据与符号包络](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md)

## 典型硬钉的自由能

在第 \(j\) 张面上选固定正面积方形 \(Q_j\)，令 \(P_j\) 为其中网点，\(n_j=|P_j|\)，\(B_j=b_j\sum_{i\in P_j}\sigma_i\) 取方差一。设

\[
 v_j=|Q_j|+\iint_{Q_j^2} C(E(s-t))\,ds\,dt,\quad
 \rho_j=|Q_j|/v_j,\quad
 \Gamma_{jk}=(v_jv_k)^{-1/2}\iint_{Q_j\times Q_k}
 C(c_j-c_k+E(s-t))\,ds\,dt .
\]

则 \(b_j/u\to v_j^{-1/2}\)、\(n_jb_j^2\to\rho_j\)，\(\lim\operatorname{Cov}(B_j,B_k)=\Gamma_{jk}+\mathbf1_{j=k}\rho_j\)。固定强度 \(h_j>0\)，各网点独立以 \(p_j=\tanh(h_jb_j)\) 选入 \(S_j\)，记 \(S=\bigcup_j S_j\)。令 \(Z(S)=2^{|S|}\mu(\sigma_S=+)\)。在独立掩码律 \(\pi\) 下，

\[
 \log Z(S)\ \longrightarrow_{\mathbb P}\
 \tfrac12\sum_{j,k}h_jh_k\Gamma_{jk}.                                 \tag{3}
\]

给定这些钉为正，任何上述固定有限组体、面读数，其条件律依概率收敛到零场联合 Gaussian 律在 \(\sum h_jB_j\) 下的指数倾斜。因而协方差保持极限值，体读数的均值移动是这组面电荷的 Newton 单层势。以一张面为例，归一化面读数均值的极限为 \(h\)，已钉格点本身贡献 \(b|S|\to h\rho\)，其余读数贡献 \(h(1-\rho)\)。

为证 (3)，面网各行非对角和为 \(O(1)\)，平方和为 \(O(u)\)。同面用 \(G\le C u^{2-s}k^{-s}\) 对第 \(k\) 圈求和得平方和 \(O(u^{4-2s})\)；异面各项至多 \(C u^2\)。有限面并集沿用独立掩码的 Efron–Stein 计算，将最大选点率取为 \(C u\)，故 \(\operatorname{Var}_\pi Z/(\mathbb E_\pi Z)^2=O(u)\)。精确平均为 \(\mathbb E_\pi Z=\mu(e^{\sum h_j B_j})/\prod_j\cosh(h_jb_j)^{n_j}\)。上节的矩收敛与 Gaussian 矩上界允许取指数矩；分母的对数趋于 \(\sum h_j^2\rho_j/2\)，正好扣除接触方差。[精确混合与相对方差 (5)–(6)](random-plane-pin.md)

对条件律，取读数向量的有界 Lipschitz 函数 \(F\)。正场吸引性给加一钉前后的自旋单调耦合。在该耦合下，任一线性读数绝对改变量的期望不超过其正系数包络与被钉自旋的零场协方差。由行和对体和面都是 \(O(u)\)。故 \(\operatorname{Var}_\pi(\mu_S F)=O(u)\)。以 \(Z/\mathbb E Z\) 重加权后精确混合为软场，和普通掩码平均相差 \(O(u)\)。对矩的截断，\(Z\ge1\)、\(\mathbb E Z=O(1)\) 使未截断尾的掩码平均至多为常数倍软场的尾；该尾由一致指数矩控制。这也给出条件协方差的收敛。

## 两面互作用的非线性损失

取上述两张相离的面。实际钉全正事件 \(E_j=\{\sigma_{S_j}=+\}\) 的互作用和它的逐对预测为

\[
 I(S_1,S_2)=\log\frac{\mu(E_1\cap E_2)}{\mu(E_1)\mu(E_2)},\qquad
 H(S_1,S_2)=\sum_{i\in S_1,\,j\in S_2}G(i-j).
\]

对每个不交掩码，\(0\le I\le H\)。确实，按次序加入 \(S_1\) 的每点 \(i\)。取其前缀 \(T\)，对数互作用的增量是 \(\log(1+\mu_{T\cup S_2}\sigma_i)-\log(1+\mu_T\sigma_i)\)，其下界由吸引性得到，上界由逐一加入 \(S_2\) 时均值增量至多 \(G(i-j)\) 得到。两量均依概率趋于 \(h_1h_2\Gamma_{12}>0\)，但有

\[
 \mathbb P_\pi\!\left(H(S_1,S_2)-I(S_1,S_2)\ge c_{h_1,h_2}e_R\right)
 \longrightarrow1,\qquad H-I\longrightarrow_{\mathbb P}0.            \tag{4}
\]

以确定的 \(h_1h_2\operatorname{Cov}_0(B_1,B_2)\) 取代 \(H\)，同一概率下界成立。为证，先令 \(I_{\rm soft}=\log[\mu e^{h_1B_1+h_2B_2}/(\mu e^{h_1B_1}\mu e^{h_2B_2})]\)。它等于在 \([0,h_1]\times[0,h_2]\) 对 \(\operatorname{Cov}_{sB_1+tB_2}(B_1,B_2)\) 作积分。GHS 使被积函数至多为 \(\operatorname{Cov}_{sB_1}(B_1,B_2)\)。在 \(s\in[h_1/2,h_1]\)，零场与后者的差至少为 \(c_{h_1}K(B_1,B_2,B_1,B_1)\)，其中 \(K=-\kappa_4\)。在第一张面的内部分别取很近但分开的 \(a,b\) 小方片及远离它们的 \(d\) 小方片，\(c\) 取在第二张面。面间正距使单壳几何 (2) 对这些位置一致成立。每个方片有 \(\asymp u^{-2}\) 点，每点系数 \(\asymp u\)，故 \(K(B_1,B_2,B_1,B_1)\ge c e_R\)。积分给出确定的有限场损失。[固定强度逐根比较 (1)](source-geometry.md)

(3) 的相对方差证明给 \(I-I_{\rm soft}=O_{\mathbb P}(\sqrt u)\)，逐项对并集与两个单面用即可，含钉数的因子在比值中严格相消。两张面正距使交叉单项 \(G(i-j)\le C u^2\)。独立选点下，\(H\) 的均值为 \(h_1h_2\operatorname{Cov}_0(B_1,B_2)+O(u^2)\)。一枚点的加入使 \(H\) 增加另面选点行和，该增量的二阶矩为 \(O(u^2)\)，故 \(\operatorname{Var}_\pi H=O(u)\)。式 (1)–(2) 给 \(\sqrt u=o(e_R)\)，证得 (4)。这里比较的是同一尺度、同一样本的真实钉对二点总和，免去了 Coulomb 两点趋向极限的未知速率。

两张面分别均匀选择恰好 \(\lfloor n_j p_j\rfloor\) 点时，(4) 亦成立。令 \(\delta_R=e_R/\log(2+R)\)，在每张面按相同均匀随机数排序，用强度 \(h_j\pm\delta_R\) 夹住规定钉数。由 \(\delta_R\gg\sqrt u\) 和二项式浓缩，夹住概率趋一。\(I\) 随任一组钉的增加而单调，因加一点的对数增量如上非负；\(H\) 也逐项单调。两端的确定预测相差 \(O(\delta_R)=o(e_R)\)，以上估计对邻近强度一致，结论随之传递。

同样的单壳下界适用于一张面两侧的固定光滑体包 \(F,G\)。令 \(a\) 在一侧靠近面上的 \(b\)，另一侧的 \(c\) 及第二片面源 \(d\) 均远离 \(b\)，四片仍有固定正间隔。由 (2) 求和得 \(K(F,G,B,B)\ge c e_R\)。逐根比较及原掩码相对集中遂给固定强度软面和典型硬面的两侧协方差损失至少为 \(c_h e_R\)，而上面的 Gaussian 移位给其极限为零。完整半空间的 Dirichlet 条件涨落已有证明。严格正的壳层非线性跳跃使用 \(p_*>1\)；原生路径的多圆柱判据仍需原电流穿越上界。有限张硬钉平面已可有常数级互作用、次幂级连通损失和 Gaussian 体场极限同时出现。[相离体包的硬钉协方差](separating-plane.md) · [Coulomb 半空间预测](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit/work/coulomb-boundary-saturation.md) · [严格壳层跳跃](../../critical-3d-ising-lorentzian/work/positive-shell-jump.md) · [原生路径的多圆柱判据](native-tortuosity.md)
