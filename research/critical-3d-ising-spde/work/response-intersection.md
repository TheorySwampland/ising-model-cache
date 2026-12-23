# 两条独立 Langevin 响应路径在源区外的共同访问

2026-11-30，作者推导。取[原最近邻临界 Ising 态的局域 Langevin 表示](lattice-langevin.md)。在某个与磁化探针支撑相隔正宏观距离的立方窗 \(Q\) 内，对两条独立响应记录的每次访问，按实际的局域自旋响应 \(\operatorname{sech}^2\) 加权。令
\[
 u=\sqrt{\chi_R/R^3},\qquad J_R=R^3u^4=\chi_R^2/R^3,\qquad
 B_R=\sum_{|z|_\infty\le R}G(z)^2,\qquad b_R=1+B_R/J_R .
\]
下文证明，以至少 \(c/b_R\) 的概率，两条路径有至少 \(cJ_R\) 个共同的**不同格点**，在每个点两条路径各自都有一次访问落在预定的局域场区间。特别可以要求两边的 \(\operatorname{sech}^2\) 均超过 \(5/6\)。在严格记录分支 \(p_*<3/2\) 上这给出常数概率，两条路径的总时长还可以都要求至少 \(c'R^2\)。在一般 SQ 记录上得到 \(c/\log(2+R)\) 的概率下界。这些是原自旋磁化率的正响应路径，空间相交允许两条路径在不同时间经过同一格点。

## 带实际局域响应的访问标记

使用有限自由盒、[题面](../input/problem.md)的 \(Y=\sum a_i\sigma_i\)、格点提升、普通实场及[零次项已扣除的路径测度](langevin-response.md)。在物理外场 \(\mathbf h\) 下记 \(C_{\mathbf h}\) 为自旋协方差矩阵，\(F^{\mathbf h}=C_{\mathbf h}a\)，\(V_{\mathbf h}=a^\mathsf T C_{\mathbf h}a\)。以 \(\mathbb P_{\mathbf h}=\Theta_{\mathbf h}^{aa}/V_{\mathbf h}\) 抽一条响应记录。第 \(j\) 次访问格点 \(i_j\) 时，记 \(v_j=\operatorname{sech}^2(\ell_{i_j}\cdot z_{t_j})\)。固定 \(0<r<1\)，给定整条记录，独立地按概率
\[
             \alpha_r(v_j)=\frac{r^2v_j}{1-r^2+r^2v_j}
 \tag{1}
\]
保留每次访问，令 \(A\) 为至少保留一次的格点集。

对于任意确定的 \(S\)，在一份独立的原自旋实验中，以保真系数 \(r\) 的二元对称通道分别观测 \((\sigma_i)_{i\in S}\)，所得符号记为 \(\zeta_S\)。有
\[
 \Theta_{\mathbf h}^{aa}(A\cap S\ne\varnothing)
  \ \ge\ {\rm Var}_{\mu_{\mathbf h}}\big(\mathbb E[Y\mid\zeta_S]\big)
  \ \ge\ \sup_{\substack{e\ge0,\ e\ne0\\{\rm supp}(e)\subset S}}
     \frac{(e\cdot F^{\mathbf h})^2}
          {e^\mathsf T C_{\mathbf h}e+(r^{-2}-1)\|e\|_2^2}.            \tag{2}
\]
这里左边包含 (1) 的额外独立随机性。给出第一步的推导，因为仅保留局域响应大的访问与普通删点不同。给定 \(z\)，各自旋独立。若 \(\sigma_i\) 的条件均值为 \(m_i=\tanh(\ell_i\cdot z)\)，则进一步给出 含噪符号 \(\zeta_i\) 后的平均剩余方差，按二元回归精确等于
\[
 v_i-\frac{r^2v_i^2}{1-r^2m_i^2}=v_i(1-\alpha_r(v_i)).
\]
给定整组观测 \(\zeta_S\) 后，连续平衡密度中的每个相应 \(\cosh(\ell_i\cdot z)\) 变成 \(\cosh(\ell_i\cdot z+\operatorname{arctanh}(r)\zeta_i)\) 乘常数。其一形式算子的乘法势仍为 \(I-\sum_i v_i^\zeta\ell_i\ell_i^\mathsf T\)，各 \(v_i^\zeta\) 是这些条件自旋的方差。对 \(\zeta_S\) 的后验混合还原原 \(z\) 边际。同一向量测试函数的一形式能量因而平均为保留原梯度能量、且只把 \(i\in S\) 的插入改为 \(v_i(1-\alpha_r(v_i))\) 的能量。后者的逆算子以常数梯度 \(c_a\) 测试时，Duhamel 展开就是 \(\tau_a+\Theta_{\mathbf h}^{aa}(A\cap S=\varnothing)\)。逆型的变分公式允许每份 \(\zeta_S\) 各选测试函数，所给上界为 \(\mathbb E {\rm Var}(C_a\mid\zeta_S)=\tau_a+\mathbb E{\rm Var}(Y\mid\zeta_S)\)。可先给全部算子加 \(\lambda I\)，由有限盒梯度缠结与标量谱定理取 \(\lambda\downarrow0\)。这证明第一个不等式。第二步用 \(\sum_i e_i\zeta_i/r\) 的最佳标量回归。其额外噪声方差为 \((r^{-2}-1)\|e\|_2^2\)。真钉与不加访问标记的情形是先前的[自旋条件化及逆型比较式 (4)](visited-environment.md)。

## 把真实局域场限制在给定区间

还可直接要求访问时的 \(p_i=\ell_i\cdot z\) 落入预定区间 \(I\subset[-M,M]\)。两条路径的区间可以分别指定，也允许其宽度随尺度趋零。置 \(\lambda_I=\int_I\operatorname{sech}^2 x\,dx>0\)，\(A_I=\{i:\exists j,\ i_j=i,\ p_i(t_j)\in I\}\)。此段假设每个候选点的原物理单点外场有固定绝对上界。则
\[
 \Theta_{\mathbf h}^{aa}(A_I\cap S\ne\varnothing)
 \ \ge\ c_{M,s}\sup_{\substack{e\ge0,\ e\ne0\\{\rm supp}(e)\subset S}}
   \frac{(e\cdot F^{\mathbf h})^2}
        {e^\mathsf T G e+\lambda_I^{-1}\|e\|_2^2}.                    \tag{2a}
\]
常数可依赖单点场上界，不依赖区间宽度。这里使用全格零场 \(G\) 上盖盒内二点。

写 \(H_1\) 为当前场的真正一形式算子，\(P\) 将 \(S\) 上的向量函数 \((g_i)\) 送为 \(\sum_{i\in S}\sqrt{v_i\mathbf1_{\{p_i\in I\}}}\,\ell_i g_i\)。舍去每个 \(p_i\in I\) 的指定地点访问，把算子从 \(H_1\) 变为 \(H_1+PP^*\)。由有限盒正谱隙及逆算子恒等式，其读数损失为
\[
 \big\langle P^* H_1^{-1}c_a,(1+P^*H_1^{-1}P)^{-1}P^*H_1^{-1}c_a\big\rangle .
\]
在它的变分下界中取 \(g_i=e_i\sqrt{v_i\mathbf1_{\{p_i\in I\}}}\)。此时 \(Pg=\nabla W_e\)，其中 \(W_e=\sum_{i\in S}e_i T_I(p_i)\)，\(T_I(x)=\int_0^x \operatorname{sech}^2(y)\mathbf1_I(y)\,dy\)。梯度缠结和可逆性给出的商为
\[
 \frac{\operatorname{Cov}_{\rho_{\mathbf h}}(C_a,W_e)^2}
      {\operatorname{Var}_{\rho_{\mathbf h}}W_e+
                         \sum_i e_i^2\,\mathbb E_{\rho_{\mathbf h}}[v_i\mathbf1_{\{p_i\in I\}}]} .
\]
截断函数是 Lipschitz 的，导数只在两端点处需要取任一版本，连续边际中这两点为零测集。

给定 \(\sigma\)，\(p_i\) 的均值为 \(m=(B\sigma)_i+\mathbf h_i\)，方差为 \(B_{ii}\in[s^2,s^2+6\beta]\)。写 \(f_i(m)=\mathbb E T_I(m+\sqrt{B_{ii}}Z)\)，\(Z\) 为单位高斯。在这些可能的均值上，高斯密度对整个 \([-M,M]\) 有统一正下界及有限上界，故 \(c\lambda_I\le f_i'(m)\le C\lambda_I\)。条件于自旋，\(\operatorname{Cov}(C_a,p_i\mid\sigma)=a_i\ge0\)，高斯分部积分给 \(\operatorname{Cov}(C_a,T_I(p_i)\mid\sigma)=a_i f_i'(m)\ge0\)。而 \(f_i((B\sigma)_i+\mathbf h_i)-c'\lambda_I\sigma_i\) 是递增的自旋函数，因为 \(B_{ij}\ge0\)，且 \(B_{ii}\ge s^2\)。对自旋边际用 FKG 得 \(\operatorname{Cov}(C_a,W_e)\ge c'\lambda_I e\cdot F^{\mathbf h}\)。

对分母，条件高斯在 \(i,j\) 距离超过一时相互独立。其余条件协方差的绝对值至多 \(\lambda_I^2\)，因 \(T_I\) 的振幅至多 \(\lambda_I\)。函数 \(f_i\) 随邻域自旋递增，且 \(C\lambda_I\sum_{w\in\{i\}\cup N(i)}\sigma_w-f_i((B\sigma)_i+\mathbf h_i)\) 也递增，因各单点振幅至多 \(C'\lambda_I\)。两次用 FKG 得这两个高斯条件均值的协方差至多 \(C\lambda_I^2\sum_{w\in\{i\}\cup N(i),z\in\{j\}\cup N(j)} C_{\mathbf h,wz}\le C'\lambda_I^2G(i-j)\)，最后用 DSS 与零场 GKS 的固定距离比较。于是 \(\operatorname{Var}W_e\le C'\lambda_I^2 e^\mathsf T G e\)。单点高斯密度上界另给 \(\mathbb E[v_i\mathbf1_{\{p_i\in I\}}]\le C\lambda_I\)。三界代入商即得 (2a)。

对不截断的真实活动访问量也有逐点校准。记 \(g=H_1^{-1}c_a\)、\(K_i=v_i\,\ell_i\cdot g\)。在 \(i\) 把每次插入乘 \(1-\epsilon v_i\)，并在 \(\epsilon=0\) 求右导数。由逆算子导数与正路径的单调极限，
\[
 \int \sum_{j:i_j=i}v_j\,d\Theta_{\mathbf h}^{aa}
     =\mathbb E_{\rho_{\mathbf h}}K_i^2
     =(F_i^{\mathbf h})^2+\operatorname{Var}_{\rho_{\mathbf h}}K_i .
\]
这里 \(F_i^{\mathbf h}=\operatorname{Cov}_{\rho_{\mathbf h}}(C_a,\tanh p_i)=\mathbb E K_i\)。这些局域量的一阶矩也可直接很大，下面用真实微观交点数的概率下界补充它。

## 真实二点函数决定的有限树

先取一种或两种实场，要求各自的零场归一化正源方差至多一、场强 \(h\) 有界。相应盒内 \(e^{-h^2}G^\Lambda_{ij}\le C_{\mathbf h,ij}\le G^\Lambda_{ij}\) 且 \(V_{\mathbf h}\le1\)。后一界在用无限体积零场归一化时也成立。写 \(Q\) 为边长 \(L=2^n\asymp R\) 的格立方。只需某确定子集 \(E\subset Q\) 满足 \(|E|\ge cL^3\)，且对 \(x\in E\) 两种场均有 \(F_x^{\mathbf h}\ge c u\)。此时 (2) 的分母对非负电荷至多为 \(r^{-2}e^\mathsf T G e\)，其中 \(G\) 是原无限体积零场二点矩阵。[有限场协方差比](langevin-compensation.md)

在当前的 SQ 记录上可取 \(Q\) 与探针支撑分离，\(E=Q\)。在 \(\varphi>0\) 中选一个靠近支撑某坐标极面的固定小正平台，然后在极面外选一个小立方，相隔正距离，且二者的点对格距都在记录的下界区内。\(Q\) 取在这个外部立方内。两处间有 \(G(x-y)\ge c u^2\)，故 \((Ga)_x\ge c R^3u^2/\sqrt{V_R}\ge c'u\)。这是原自由态与先取自由盒极限的结论。对固定 \(R\) 及 \(Q\) 的有限个点，取充分大的盒可同时保留其常数倍。只取探针平台内部的 \(Q\) 时，可对所有尺度用定比例磁化率比较得到 \((Ga)_x\gtrsim u\)。[轴向记录 WC4–WC6](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md) · [外部测试的选择](tilted-spatial-fluctuation.md)

以下比较只在 \(Q\) 内进行。令 \(q(j)=G(je_1)\)，\(s_k=L2^{-k}\)。定义递增树权
\[
 H'_k=\max\{1,q(s_{k+1})/u^2\}\quad(0\le k<n),\qquad
 H'_n=\max\{1,u^{-2}\},\qquad H_k=H'_k/H'_0 .
\]
由于 \(L\asymp R\)，MMS 与壳计数给 \(1\le H'_0\le C\)。在八叉树中，将 \(Q\) 的格点视为第 \(n\) 层叶。每条从 \(k-1\) 层指向 \(k\) 层的边独立以 \(H_{k-1}/H_k\) 开放，存活至叶的集合记为 \(T\)。对 \(e\ge0\) 定义树能量
\[
 I_H(e)=\sum_{x,y}e_xe_y H_{|x\wedge y|}
   =\Big(\sum_xe_x\Big)^2+
       \sum_{k=1}^n(H_k-H_{k-1})\sum_{D\in\mathcal D_k}e(D)^2 ,
\]
其中 \(|x\wedge y|\) 是最深共同祖先的层数，\(\mathcal D_k\) 是第 \(k\) 层的格盒。记 \(\mathrm{cap}_H(S)=(\inf_{\nu\text{ 概率于 }S} I_H(\nu))^{-1}\)，空集取零。对 \(d=|x-y|_\infty\)，有 \(G(x-y)\le q(d)\)。\(q(d)/u^2\) 被 \(H'_0+\sum_{k\ge1}(H'_k-H'_{k-1})\mathbf1_{d\le s_k}\) 上盖。在第 \(k\) 层，相距至多 \(s_k\) 的两个格点只能落在相同或相邻的格盒。相邻格盒质量乘积由两盒质量平方的半和控制，故 \(e^\mathsf T G e/u^2\le C I_H(e)\)。这一步保留了分居相邻格盒的近点对。

有限树的两侧命中估计为
\[
 \mathrm{cap}_H(S)\ \le\mathbb P(T\cap S\ne\varnothing)
                  \le 2\,\mathrm{cap}_H(S).
\]
对概率电荷 \(\nu\) 考虑 \(Z_\nu=H_n\sum_{x\in S}\nu_x\mathbf1_{\{x\in T\}}\)。其均值是一，二阶矩是 \(I_H(\nu)\)，给出左界。对右界，按树枝的字典序取首枚开放目标叶，在成功时记其条件分布为 \(\nu\)。若首枚叶是 \(x\)，对 \(y\ge x\) 的分叉后路径尚未暴露，故 \(\mathbb P(y\in T\mid x\text{ 首枚})=H_{|x\wedge y|}/H_n\)，包括 \(y=x\)。于是 \(1=\mathbb E Z_\nu\ge\mathbb P(\text{成功})\sum_{x\le y}\nu_x\nu_yH_{|x\wedge y|}\ge\mathbb P(\text{成功})I_H(\nu)/2\)。树容量及用分形检验不同路径交集的方法来自 Lyons 与 Peres。邻近单元已将真实轴向二点树用于临界键降温。本稿的输入是 (2) 中实际 Langevin 导数访问的命中。[Lyons 的树渗流容量定理](https://doi.org/10.1214/aop/1176989540) · [Peres 的路径相交比较](https://doi.org/10.1007/BF02101900) · [实际二点树与热响应](../../critical-3d-ising-lorentzian/work/intact-thermal-bound.md)

综上，对每个确定 \(S\subset E\)，
\[
        \mathbb P_{\mathbf h}(A\cap S\ne\varnothing)
                         \ge c\,\mathbb P(T\cap S\ne\varnothing).     \tag{3}
\]
令 \(A_1,A_2\) 是两个独立环境、各按上述真实场抽出的标记范围，\(T_1,T_2\) 为独立树。先给定第二个范围，在其与 \(S\) 的交集上用 (3)。再给定第一棵独立树，重复 (3)，即得
\[
 \mathbb P(A_1\cap A_2\cap S\ne\varnothing)
  \ge c^2\,\mathbb P(T_1\cap T_2\cap S\ne\varnothing)
  \ge c^2\,\mathrm{cap}_{H^2}(S).                                    \tag{4}
\]
因为两树共同存活的叶恰服从权 \(H_k^2\) 的树。此比较只用命中各确定集合的概率，无须逐点包含耦合。一条路径若换成独立的零场标记源电流加真空电流的完整根分量，其[一访、二访估计 (3)](deletion-capacity.md)同样给 (3)。两份各加真空电流的占用容量此前已有专门的[源电流容量分析](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-capacity-and-deletion.md)。

## 共同格点数与局域导数

设 \(N_T=|T_1\cap T_2\cap E|\)。由于 \(|E|\ge cL^3,\ H_n\asymp u^{-2}\)，有 \(\mathbb E N_T=|E|/H_n^2\asymp J_R\)。均匀概率电荷在 \(Q\) 的 \(H^2\) 能量为 \(1+\sum_{k=1}^n(H_k^2-H_{k-1}^2)2^{-3k}\le C b_R\)。确实 \(L^3\sum_{k<n}2^{-3k}q(s_{k+1})^2\le C\sum_{j\le L}(j+1)^2q(j)^2\)，逐个求和区间取 \(s_{k+1}/2\le j\le s_{k+1}\)。最后一和由 \(CB_R\) 控制，因 \(|x|_1\le j\) 时 \(G(x)\ge q(j)\)，可将固定比例的缩小壳分配给每个二进尺度。最后一叶的对角成本为 \(O(1/J_R)\)。对正密度 \(E\) 使用其均匀概率时，能量至多再乘 \(C\)。因此 \(\mathbb E N_T^2\le C b_R J_R^2\)。

在 \(E\) 上再独立以 \(\delta=1/(1+b_RJ_R)\) 保留每个叶，得测试集 \(S\)。数 \(T_1\cap T_2\cap S\) 时，均值 \(\delta\mathbb E N_T\asymp 1/b_R\)，二阶矩至多 \(\delta\mathbb E N_T+\delta^2\mathbb E N_T^2\le C/b_R\)。这里 \(b_RJ_R=J_R+B_R\ge1\)。二阶矩法及 (4) 给两条标记路径共同命中 \(S\) 的概率至少 \(c/b_R\)。若两条标记路径共有 \(N\) 个位于 \(E\) 的格点，该命中条件概率至多 \(\min(1,\delta N)\)。扣除 \(N<c_1J_R\) 的贡献，得到
\[
       \mathbb P\bigl(|A_1\cap A_2\cap E|\ge c_1J_R\bigr)
                                  \ge c_2/b_R .                         \tag{5}
\]
可进一步消去所有抽取访问的随机数。对第 \(k\) 条未标记响应记录置
\[
       L_i^{(k)}=\sum_{j:i_j^{(k)}=i}\operatorname{sech}^2
                         (\ell_i\cdot z^{(k)}_{t_j^{(k)}}).
\]
给定两条原记录，某个 \(i\) 分别被保留过的概率至多 \(C_r(1\wedge L_i^{(k)})\)。两条记录的抽取相互独立，于是共同命中 \(S\) 的条件概率至多 \(\min\{1,C_r^2\delta\sum_{i\in E}(1\wedge L_i^{(1)})(1\wedge L_i^{(2)})\}\)。同一扣除给出
\[
 \mathbb P\left(\sum_{i\in Q}(1\wedge L_i^{(1)})(1\wedge L_i^{(2)})
                                      \ge c_3J_R\right)\ge c_4/b_R .   \tag{6}
\]
单个格点对这项读数最多贡献一，每次轨迹访问按真实非线性导数计入。它允许同一格点的多次弱访问累加到一，不给单次访问设硬阈值。

由 (2a) 可进一步要求一次真正落入 \(I\) 的访问。对两条路径分别取 \(I_1,I_2\subset[-M,M]\)，\(\lambda_j=\lambda_{I_j}\)。在相应的树中保持前 \(n-1\) 级的权，只将末级 \(H_n\) 乘上 \(1+\lambda_j^{-1}\)。这使树能量再支付 \(C\lambda_j^{-1}u^{-2}\sum_i e_i^2\)，足以覆盖 (2a) 的额外对角项。两棵树的交改用两种权的逐层乘积，于是均匀电荷的额外末级能量至多 \(C/(\lambda_1\lambda_2 J_R)\)，共同叶的期望个数变为 \(\asymp\lambda_1\lambda_2 J_R\)。用这两个量重复 (5) 的最终稀释证明，有
\[
 \mathbb P\!\left(|A_{I_1}^{(1)}\cap A_{I_2}^{(2)}\cap Q|
                      \ge c_M\lambda_1\lambda_2 J_R\right)
              \ge \frac{c'_M}{\,b_R+1/(\lambda_1\lambda_2 J_R)\,}.     \tag{6a}
\]
例如固定两段使 \(\operatorname{sech}^2 p>5/6\)，得到与 (5) 同阶的共同格点数，且两条路径各自有一次在该点满足 \(-(\tanh)'''(p)=6v^2-4v>5/6\)。也可分别选在相反局部三次响应符号的区间。在 \(b_R=O(1)\) 的严格记录上，即使将两段分别缩至长度 \(J_R^{-1/2}\)，只要在预定紧集内，(6a) 仍给至少一个满足两段限制的共同格点以常数概率。此时可分别把两处访问的局域场夹在两个预定值的趋零邻域内。对于固定区间，下文 (7) 的多尺度容量证明同样适用。

一般 SQ 半径有 \(B_R\le C J_R\log(2+R)\)。相邻单元关于强端点包络的排除还给出 \(J_R\to\infty\) 于增长的轴向记录。若 \(p_*=\liminf[-\log q(n)]/\log n<3/2\)，取任意 \(\max\{1,p_*\}<p<3/2\)。在 \((1+n)^p q(n)\) 取历史最大值的相应尺度上，\(G(z)\le C u^2[R/(1+|z|_\infty)]^p\) 于 \(|z|_\infty\le R\)，故 \(B_R\le C_p J_R\)。这些尺度上的 (5)–(6) 给出固定正概率。[严格记录的平方泡界](../../critical-3d-ising-lorentzian/work/intact-thermal-bound.md) · [全尺度有界 \(3/2\) 上包络的排除](../../critical-3d-ising-lorentzian/work/stopped-shell-contact.md)

在这种严格记录上，共同范围还有分辨各尺度的结论。在 (3) 中可采用 \(H_k=2^{pk}\)，同样控制空间能量。在 (4) 所比较的两树之外，取独立的 \(2^{\alpha k}\) 测试树，\(0<\alpha<3-2p\)。三树共同存活的叶恰服从 \(2^{(2p+\alpha)k}\) 树，均匀于正密度 \(E\) 的概率电荷的相应能量是一致有界的几何级数。因此两路径的共同标记范围命中该测试树的概率至少为常数。条件于两路径，对测试树用有限树上界及前述相邻格盒估计，得到
\[
 \mathbb E\,\mathrm{Cap}_\alpha\bigl(A_1\cap A_2\cap E\bigr)\ge c_\alpha ,
 \qquad
 \mathrm{Cap}_\alpha(S)^{-1}
  =\inf_{\nu\text{ 概率于 }S}\sum_{x,y}\nu_x\nu_y
                         \left(\frac{L}{1+|x-y|_\infty}\right)^\alpha .
 \tag{7}
\]
同一证明只使用一个响应范围时，允许 \(0<\alpha<3-p\)。在树能量与欧氏能量的上界方向，近点对分别落在至多 27 个相邻格盒。在反向，同盒点对的距离至多是该层盒边长。空集容量取零，(7) 包含格点对角代价。

## 宏观时长和较强外场

在严格记录上，(5)–(6) 各自还可要求四个端点两两相隔至少 \(\epsilon R\)，且两条轨迹总时长都至少 \(\epsilon'R^2\)。同一路径的相近两根响应质量至多 \(\|a\|_2^2\chi_{\lceil\epsilon R\rceil}\le C(\epsilon+R^{-1})^{3-p}\)，由实际带场协方差上界及记录包络求和得到。单端点的边际质量 \(a_x F_x^{\mathbf h}/V_{\mathbf h}\le C R^{-3}\)，因为 \(\max a_x\le C/\sqrt{R^3\chi_R}\)、\(F_x^{\mathbf h}\le (Ga)_x\le C u\)，而 \(V_{\mathbf h}\) 有固定正下界。两条记录独立，故跨记录的每对根相距至多 \(\epsilon R\) 的概率为 \(O((\epsilon+1/R)^3)\)。先取小的固定 \(\epsilon\)。把根的整个支撑切成边长至多 \(\epsilon R/8\) 的格盒。对有上述分离的根，两盒之间仍相隔至少 \(\epsilon R/2\)。[扩散短时界 (3)](crossed-noise.md)在这两个格盒内的原源系数上给 \(t\le\epsilon'R^2\) 的质量上界 \(C(e^{-c\epsilon R}+e^{-c\epsilon^2/\epsilon'})\)，该证明也容许格盒截断。格盒对数为 \(O(\epsilon^{-6})\)，故可取 \(\epsilon'\) 使两条路径的全部额外损失小于 (5) 或 (6) 下界的一半。选择前述外部 \(Q\) 时，共同格点严格位于四个根的支撑之外。固定两种场序列时，有限个端点窗组合中还可在进一步子列上固定一个承担正概率的组合，并用支撑两两分离的固定光滑截断从上覆盖该组合。

对一般 SQ 记录，同样可令 \(\epsilon=c b_R^{-2/3}\) 和 \(\epsilon'=c'\epsilon^2/[1+\log(2+b_R)]\)。用 \(p=3/2\) 的包络，相近两根的费用为 \(O(c^{3/2}/b_R)\)，另一根对和短时费用也可压在相应概率界的一小部分。由于 \(b_R\le C\log(2+R)\)，在 (5)–(6) 的同一量级，四根距离至少可达 \(c R[\log(2+R)]^{-2/3}\)，且两条时长都至少为 \(c'R^2/([\log(2+R)]^{4/3}[1+\log\log(3+R)])\)。

若外场方向 \(W\) 本身是预定光滑紧支撑的方差规范磁化，则常数还可统一到 \(|h|\le \eta/\sqrt{D_R}\)，其中 \(D_R=3-\mu Y^4\)，\(\eta>0\) 是足够小的固定数。对两条路径可选择不同的这类方向和场强。具体地，由[原真实外场的混合 Hessian 界 (1)](tilted-spatial-fluctuation.md)，
\[
  0\le\sum_{i\in Q}\big[(Ga)_i-(C_{hW}a)_i\big]
       \le C h^2D_R\sqrt{V_R}\le C'\eta^2 R^3u,
       \qquad V_{hW}\ge1-C\eta^2 .
\]
对窗口指标的上界也可用固定正光滑包络从上覆盖，因为协方差差逐项非负。去掉两个场中任一个 \(F_i^{\mathbf h}\) 小于原下界一半的点，至多去掉 \(C\eta^2R^3\) 个，留下同一个正密度确定集合 \(E\)。在 (2a) 所需的单点物理场也一致有界。事实上，零场四阶缺口的非负格点核给 \(D_R\ge\sum_i a_i^2[-\kappa_4(\sigma_i,\sigma_i,Y,Y)]=2\sum_i[a_i(Ga)_i]^2\ge 2/|\mathrm{supp}(a)|\gtrsim R^{-3}\)。故 \(|h|\lesssim R^{3/2}\)，固定光滑方向的每个格点场至多 \(C R^{3/2}/\sqrt{V_R}=O(1/\sqrt{\chi_R})\)。此后的探针预测、树能量和短时界都可在此窗口使用。对于 (6a)，只要 \(\lambda_1\lambda_2J_R\gtrsim1/b_R\)，同量级的长时与分根限制也同时有效。每个 \(R\) 均先穷竭自由盒，概率下界取盒极限下极限。只需使有限个自旋二点及场响应在该 \(R\) 接近无限体积数值。

## 静态返回的界面

在严格记录和零场，取 \(p<\alpha<3-p\)，由单范围版 (7)，以正常数概率可在一条活动标记范围内选取概率电荷 \(\nu\)，使 \(\nu^\mathsf T G\nu\le C u^2\) 而 \(a^\mathsf T G\nu\ge c u\)。这是一个真实的静态实验。在该电荷上独立有放回抽取 \(m=\lceil u^{-2}\rceil\) 次，经验电荷的平均 \(G\) 能量至多 \(C u^2+1/m\)。因所有点在有效区，相关性下界逐样本保留。故有一组不超过 \(m\) 个被访问格点，向一份新自旋样本询问这些自旋的符号，可解释 \(Y\) 的固定正份额方差。已知的正场 Schur 比较还允许在这些点逐点施加同一个固定正场。其 ridge 能量额外项为 \(\sinh^{-2}(h)\|\nu\|_2^2\)，受该经验电荷的 \(G\) 能量控制。[原格点的有限场 Schur 比较式 (5)–(6)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/schur-pinning-capacity.md)

这个实验对每枚读到的自旋可以施加固定单点场强，总场的零场方差没有固定归一化。原四点缺口使用的是零场两源电流及自由删域损失，条件化一组自旋与直接自由删去这些点给出不同的协方差。一个校准取三维格点 Gaussian free field，作用量精度为 \(I-P\)，\(P\) 为被盒外吸收的简单随机游走转移矩阵。线性 Langevin 的积分导数就是 \(G=(I-P)^{-1}=\sum_{n\ge0}P^n\)，而删去固定点集后的 Green 函数恰数出避开该集的路径。因此 Gaussian 条件协方差的 Schur 公式也给相同的命中容量下界。三维游走的 \(G(x,y)\asymp(1+|x-y|)^{-1}\) 在自由场热力学极限中使上述树比较具有严格的 \(p=1\) 幂次。原场的四阶累积量恒为零。Ising 路径中新获得的是 (6) 的真实局域导数加权空间接触。要从它推出原题，仍须把此接触转为实际自旋四阶量中的正净损失。
