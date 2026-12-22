# 逐格搬运块磁化给出对数次数的单点 Ward 力

在原临界自由态，以 $\chi_l=\sum_{|x|_\infty\le l}G(x)$ 记盒磁化率，$V_b=\operatorname{Var}(d_{b,0,i})\asymp\chi_b/b^5$ 取[原环磁导数](quartic-translation-force.md)。对每个充分大的 $l$，存在奇的立方标量 $U_{l,x}$，给定本站以外所有自旋时中心化，读取半径 $Cl$，原磁多项式次数至多 $Cl^2$，且
$$
 q(U_l)=1,\qquad \lambda(U_l)=0,\qquad \Gamma(U_l)\le C/\chi_l .
                                                                        \tag{1}
$$
这里平均条件摘腿荷、真实 Wick 一次总系数和单位体积方差均沿用[单点得分松弛稿](single-site-score-relaxation.md)。因此对次数至多 $d$ 且读取半径不超过 $C\sqrt d$ 的单点类，最小方差有上界 $C/\chi_{\lfloor c\sqrt d\rfloor}\le C'd^{-2/3}$。取 $l=\lfloor c_0\sqrt{\log R}\rfloor$、$b=\lfloor R^{27/29}\rfloor$，$c_0>0$ 充分小而固定，则同一格力满足
$$
 \begin{aligned}
 J_R(h)&=R\sum_{x,i}h_i(x/R)\,U_{l,x}d_{b,x,i},\\
 \operatorname{Var}J_R(h)&\le C_h R^5 V_b/\chi_l
                  \le C'_h R^5 V_b(\log R)^{-2/3},\qquad
 \mathbb E[J_R(h)P(X_R)]=\mathbb E[(\mathcal L_h P)(X_R)]+o(1).
 \end{aligned}                                                          \tag{2}
$$
适用于任意紧支光滑位移及每个固定磁阶，包括重叠窗。这个定量实现写成真实的单点条件得分乘一只外部平滑磁腿，磁次数 $O(\log R)$、物理半径趋零。下面使用有界的块内瞬时重排，无需临界动力学的混合时间。

## 条件块上穿过截面的两个样本

取边长 $2l+1$ 的格立方 $D$，$M_D=\sum_{z\in D}\sigma_z$，$H_l=\mathbb E\operatorname{Var}_\eta M_D\asymp v_l=l^3\chi_l$，$\eta$ 是一层外边界。该比较来自[条件磁方差下尾](conditional-block-moment.md)及原磁矩界。将 $F_D=(M_D-\mathbb E_\eta M_D)/H_l$ 分为真正的单点条件中心项。对 $D$ 按坐标字典序排序，设 $x$ 为此次搬动的点。对两份独立的 $\mu_\eta$ 样本 $s,t$，令 $u$ 取 $x$ 之前的 $t$ 与从 $x$ 开始的 $s$，令 $v$ 取互补拼法。令 $s_x(z)$ 在此前缀上为 $-1$，其余为 $1$（下标表示切换的位置）。这是双射，换元权
$$
 r_x(u,v)={\mu_\eta(s)\mu_\eta(t)\over\mu_\eta(u)\mu_\eta(v)}
$$
只读由前缀截断的键的端点；每个截面有 $O(l^2)$ 条最近邻键。各自内部的键及固定边界场在两份总能量中抵消。故 $0<r_x\le e^{Cl^2}$。对任意块测试 $B$ 写条件协方差为两个独立副本差乘积的一半，在 $B(s)-B(t)$ 中逐个替换前缀，得
$$
 \mathbb E_\eta[(M_D-\mathbb E_\eta M_D)B]
      =\sum_{x\in D}\mathbb E_\eta[d_{D,x}(u)\partial_x B(u)] .
$$
其中 $d_{D,x}$ 只读 $u_{\ne x}$ 和 $\eta$，是下式先按 $v\sim\mu_\eta$、再按真实 $u_x\mid u_{\ne x},\eta$ 的期望，
$$
 {1\over2}\, r_x(u,v)\,(u_x-v_x)
                         \sum_{z\in D}s_x(z)(u_z-v_z).
$$
因 $B$ 的这一步差恰为 $(u_x-v_x)\partial_x B(u)$，原临界统计权全部保留。令
$$
 F_{D,x}={ (\sigma_x-m_x) d_{D,x}\over H_l(1-m_x^2)} .
$$
单点分部积分给 $F_D=\sum_{x\in D}F_{D,x}$ 在每个给定边界上逐构形成立。每一项条件中心，绝对值及单点条件摘腿权均至多 $e^{C'l^2}$。在 $v$ 求和后，其依赖 $u$ 的方式为截面端点和边界 $\eta$ 的任意函数，乘至多一个 $u$ 的线性统计量，另有 $x$ 及其六个邻点。外边界也只有 $O(l^2)$ 个点。即使这些函数按全部原自旋作精确多重线性展开，每一个单项也最多 $Cl^2$ 次。两样本同时反号给 $d_{D,x}$ 偶，$F_{D,x}$ 奇。

对所有平移的同一立方，汇集 $U^0_{l,x}=\sum_{D\ni x}F_{D,x}$，再按立方群平均（亦即同时对不同排序取有限平均）。读取半径、次数及 $e^{Cl^2}$ 界保持。由单点条件中心，
$$
 q(U_l^0)=\mathbb E[F_D M_D]=1 .
$$
这里对所有 $D\ni0$ 求和并平移回一只 $D$；若磁根不在 $x$，其与 $F_{D,x}$ 配对为零。固定 $l$ 时单位体积方差 $\Gamma(U_l^0)$ 等于所有 $F_D$（每中心一块）的单位体积方差：在大周期格上总和逐构形相等，再穷尽；两场各自的协方差只有有限多项。$F_D$ 的二矩为 $H_l^{-1}$，间隔足够远的两块因条件中心化无协方差，故 $\Gamma(U_l^0)\le Cl^3/H_l\le C/\chi_l$。按[真实一次 Wick 总荷恒等式](single-site-score-relaxation.md)，$|\lambda(U_l^0)|\le C/\sqrt{\chi_l}$。减去 $\lambda(U_l^0)V_0$，其中固定三次 $V_0$ 满足 $q=0,\lambda=1$，便是 (1) 的 $U_l$。

## 原格平移定标

固定每种排序时，(3) 型的逐块分解、$e^{Cl^2}$ 的单点乘子上界、$O(l)$ 的支撑以及单点条件中心，这四项正是[热浴稿的换锚估计 (4) 及增长半径的接触估计](positive-single-site-score.md)所用的条件。将该估计用于这里的 $F_{D,x}$，再作立方群的有限平均，得到用 $U_l^0$ 的 (2)。调零 $\lambda$ 所加固定零荷槽的系数至多 $C/\sqrt{\chi_l}$，所以保留同一方差界和全磁阶接触。$b=\lfloor R^{27/29}\rfloor$、$l=\lfloor c_0\sqrt{\log R}\rfloor$ 的选择对所有固定外阶共用。在[全半径严格磁化率下界](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)下，(2) 中显式的 $(\log R)^{-2/3}$ 还可写成小 $o$。增益所需的原磁次数仅为 $O(\log R)$；将有号接触分解成应变区的局部对称张量仍待证明。
