# 同一磁场极限中的两源应力与四源平移检验

原态固定为三维临界最近邻 Ising 自由态。取任一实际磁矩收敛子列，记其矩为 $M_n$、协方差为 $K$、截断矩为 $\kappa_n$。在这个子列上可以用三个独立的**原 Ising 模型**作一次局部调节。它逐格距精确保留磁两点函数，极限中保留所有磁矩，同时给出局部对称张量，使其两磁源响应有正确的平移接触。对四磁源，这个张量遗漏的量可以用同一原态的四个分离磁窗直接测出。两源检验在这里可以完整算完，且原四点对四源 Ward 的代价也有定量下界。

## 调节与一次插入

在第 $i$ 份模型中记原磁读数为 $X_R^i(f)$，$i=0,1,2$。用同一个线性局部读数
$$
 \widetilde X_R(f)=\sqrt{1-2\epsilon_R^2}\,X_R^0(f)
             +\epsilon_R [X_R^1(f)+X_R^2(f)],\qquad 0<\epsilon_R<1/\sqrt2 .
$$
三份各自保留原耦合和原磁单位 $A_R^2=R^3\chi_R$。系数平方和为一，故任意格距、任意磁源的两点函数与原态精确相同。若 $\epsilon_R\to0$，由同一原态的固定阶矩包络，$\widetilde X_R(f)-X_R^0(f)\to0$ 于每个有限 $L^p$，全磁矩随之恢复。有限格的读数是实数值的局部线性组合。

写 $K=c_0\delta_0+\int Y_m\rho(dm)$，$Y_m=e^{-m|x|}/(4\pi |x|)$。沿用[原格质量滤波][filter]，先截断、分割质量轴，选正交阶梯函数 $e_j=1_{I_j}/\sqrt{\rho(I_j)}$ 及 $s_j=\int m^2 e_j^2\,d\rho$。该文的原自旋槽可写成
$$
 Y_j(g)=X_R(P_j(-\Delta)g)-E_R(B_j*g),\quad
 E_R(g)=\frac{A_R}{R^3}\sum_y g(y/R)\,
       \frac{\sigma_y-\tanh(\beta_c\sum_{v\sim y}\sigma_v)}
            {1-\tanh^2(\beta_c\sum_{v\sim y}\sigma_v)} .
$$
$P_j$ 为多项式、$B_j$ 是支撑于半径 $2\eta$ 的反项分布，$g$ 是半径 $\eta/10$ 的光滑单位积分核。该局部构造的**单外腿**性质只用二点谱和精确单点条件积分：$Y_j$ 与 $X_R(f)$ 的交叉核逼近 $\int e_j(m)Y_m*f\,\rho(dm)$，$E_R$ 的交叉核是单位核在格点的 Riemann 和。中心导数可同时逼近。外腿、质量权和阶段误差的界见[该构造式 (2)–(5)][filter]。

将正槽放在模型 1 的 $x+4\eta e_1$，负槽放在模型 2 的 $x-4\eta e_1$。取
$$
 T_{i\nu,R}=\epsilon_R^{-2}\left\{
 \sum_j [\partial_iY_j^1\,\partial_\nu Y_j^2]_{\rm sym}
 -\frac{\delta_{i\nu}}2
 \left[\sum_{jk}\partial_kY_j^1\partial_kY_j^2
       +\sum_j s_jY_j^1Y_j^2+c_0E_R^1E_R^2\right]\right\}.             \tag{1}
$$
方括号交换 $i,\nu$ 取均值。亦可交换两槽位置取均值。此张量均值为零，支撑于半径 $O(\eta+R^{-1})$ 的两份原自旋内。改进项取零。极限磁场所在的第 0 份通过 $\widetilde X_R$ 参与测试。对两源 $f,g$，非零项必须从模型 1 和模型 2 各取一腿，系数正好抵消 $\epsilon_R^{-2}$。这一点在每个格距即成立。极限张量为
$$
 B_{i\nu}(f,g)=\int\left[
 \partial_i u_f\partial_\nu u_g+\partial_i u_g\partial_\nu u_f
 -\delta_{i\nu}(\nabla u_f\cdot\nabla u_g+m^2u_fu_g)\right]\rho(dm)
 -c_0\delta_{i\nu}fg,\qquad u_f=Y_m*f .
$$
其散度为 $-f\partial_\nu(K*g)-g\partial_\nu(K*f)$，包括重叠磁窗及原点接触。只要 $K$ 有传播部分，移动两个分离磁窗之一给出严格非零的两源响应。

对 $n$ 个外源，按每条腿所取的模型标签展开。两辅助模型的槽都是自旋翻转奇函数；分配给每份的外腿数都须为奇数，最少各一条。恰各一条的总和在极限为
$$
 \mathcal B_{i\nu,n}(f_1,\ldots,f_n)=
    \sum_{a<b} B_{i\nu}(f_a,f_b)\,
                      M_{n-2}(f_1,\ldots,\widehat f_a,\ldots,\widehat f_b,\ldots,f_n).     \tag{2}
$$
其余分配至少再有两条辅助磁腿，故在 (1) 归一后仍带 $\epsilon_R^2$。固定每一质量分割、$P_j,B_j,\eta$ 后，各单槽与任意固定数磁腿的混合矩对 $R$ 一致有界：纯磁项用原矩包络，条件得分项在该格点摘去一条腿，重合标签由额外的 $A_R^{-1}$ 及单点条件展开控制。这些界在紧支固定测试球及 $x$ 紧集上一致。先使每阶段的两源核逼近和质量积分误差小，再将相应的 $\epsilon$ 取小，使高辅助腿项低于该阶段容差。最终取格点阈值足够大，并逐阶段增加磁阶与测试支撑，即得磁子列上**一个**半径收缩、$\epsilon_R\downarrow0$ 的张量族。没有对 $\chi_b$ 或四点衰减假定幂率。该过程保留一般紧支测试的一次分布。

## 原磁权重给出的四源差额

记 $\mathcal W_h S_n=\sum_a S_n(f_1,\ldots,\nabla\cdot(h f_a),\ldots,f_n)$ 为题面散度右端的平滑接触，$h$ 是紧支向量场。对 $n=4$，(2) 的散度恰为 $\mathcal W_h$ 作用于 $M_4$ 的三个断开配对之和。因此其与完整所求值的差（目标减读数）为
$$
                      \mathcal R_4=\mathcal W_h\kappa_4.              \tag{3}
$$
这给一个可预先固定的分离窗检验。四个非负、非零、单位积分光滑窗位于半径 $1/10$ 的球，中心依次取 $0,-2e_1,-4e_1,-6e_1$。第一窗改用 $f_{1,t}(x)=f_1(x-te_1)$，$t\ge0$，其它三窗固定。令
$$
 d(t)=-\kappa_4(f_{1,t},f_2,f_3,f_4).
$$
取无散度位移 $h_t$ 在第一窗附近等于 $e_1$ 且在另外三窗附近为零。可将产生 $e_1$ 的线性向量势乘以支撑在首窗中心半径 $1/2$ 球内的截断后取旋度，由平移得到全族。于是 $\mathcal R_4(t)=d'(t)$，整个应变支撑与全部磁窗有正距。

在每条**非 Gaussian 的实际 Ising 子列**上，$d(0)>0$。理由是 $-\kappa_4$ 为正测度，被三个交叉配对分别控制，因此在碰撞对角无质量；在互异构形上具有[实解析代表][analytic]。四阶为零则由[原格全阶 Wick 缺口界][wick]整场 Gaussian。故非 Gaussian 时这非负解析函数不恒为零，在连通的互异构形空间的任何开子集上都不能恒为零。四窗各自为正的开集的乘积遂有严格正积分。相同论证给所有 $t\ge0$ 的 $d(t)>0$。在每个紧的正距离区间上把解析代表与固定四个窗配对，紧集上一致的局部解析导数界使 $d(t)$ 为实解析函数。原配对界和径向协方差的 $O(r^{-1})$ 远场界给
$$
             d(t)\le C_K/(1+t),\qquad
             \int_0^L\mathcal R_4(t)\,dt=d(L)-d(0).                 \tag{4}
$$
常数可从同一二点函数读取：例如对 $(12)(34)$ 用 $2\sup_{r\ge t+1.8} k(r)\,\sup_{r\ge1.8} k(r)$ 并用各窗单位质量。故取 $L$ 使该上界小于 $d(0)/2$，至少一处 $|\mathcal R_4|\ge d(0)/(2L)$。即使预先仅留 $0<t<1$，$d$ 的解析性和衰减也保证 $\int_0^1|\mathcal R_4(t)|^2dt>0$，该短区间结论没有统一数值下界。Gaussian 时 $d\equiv0$，且 (2) 在每个固定磁阶给出完整 Ward。因此这一个四窗平移族区分该调节能否把正确的两源 Ward 传到全磁阶。

## 对返回原自旋的约束

给全部第 0 份自旋作条件期望，(1) 的每一项都**精确为零**。把 $\widetilde X_R$ 换成同一切线的 $X_R^0$，会失去已算得的非零两源接触。原磁场两点逐格距相同、全磁矩在极限相同，这两项控制仍不能支付 $\epsilon_R^{-2}$ 放大后几何与磁源的联合误差。这里的正结果属于局部的三副本模型。

式 (4) 同时约束任何试图返回**单份原律**的张量。若一个原格候选已通过两源检验，令 $N_{i\nu,4}$ 为它与四个磁腿的联合累积量。标量真空项先减去。对自旋反演偶的张量，分裂成连通分块后，$N$ 的散度须补足 (3)；跨两源配对直接使用已通过的测试。因此其平移读数在 (4) 的同一族上有相同的必要积分与绝对幅度。对于含两个原自旋槽 $A,B$ 的中心化项，在原有限格逐项有
$$
 \operatorname{cum}(AB,F_1,F_2,F_3,F_4)
 =\kappa_6(A,B,F_1,F_2,F_3,F_4)
 +\sum_{i=1}^4\left[
   \langle AF_i\rangle\,\kappa_4(B,F_{\ne i})
  +\langle BF_i\rangle\,\kappa_4(A,F_{\ne i})\right] .                \tag{5}
$$
各槽和 $F_i$ 均取自旋翻转奇、中心化。证明是展开六个槽的矩分割：要把合在一起的 $AB$ 与全部外腿连为一组，至多有两个块；两个块各含一个内槽，偶性要求外腿数为 $1+3$。即使槽支撑重叠，代数恒等式仍成立。故给真实原格二次候选的要求是 (5) 的**总带符号响应**，其非零大小由同一原磁权重的 $d(0),d(L)$ 决定。各单项的极限及一般非 Gaussian 子列上的原格应力仍待确定。

[filter]: https://github.com/TheorySwampland/ising-model-cache/blob/51699a138d09e91f6fd84085df6762a297e4b123/research/critical-3d-ising-stress-renormalization/work/spectral-contact.md
[analytic]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md
[wick]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md#coulomb-covariance-forces-a-gaussian-ising-tangent
