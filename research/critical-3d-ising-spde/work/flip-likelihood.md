# 临界倾斜的局部翻转似然在交界时间的极限

2026-11-30，作者推导。采用[轨迹熵原稿](path-entropy.md)的两个路径律 \(Q_T,P_T\)、\(a_x,S,A,a_*,D,\epsilon=(D/3)^{1/4}\) 及同一个平稳倾斜初态。前稿确定全变差趋零和趋一的两个时间区间。本稿在中间区间计算出可观测的渐近检验。只有这里的极限实验假设 \(D_R\to0\)。这一假设在精确三维模型中仍待判定。

## 一个与临界动力学指数无关的系数

设 \(u_x=\beta_c\sum_{z\sim x}\sigma_z,\ m_x=\tanh u_x\)，原翻转率为 \(c_x(u)=(1-\sigma_x\tanh u)/2\)。令 \(g_x=c'_x(u_x)/c_x(u_x)\)，\(j_x=c_x(u_x)g_x^2\)。对原零场自由态，
\[
 J=\mu(j_0)=\tfrac12\mu(1-m_0^4)>0. \tag{1}
\]
这是先在给定邻居时求 \(\sigma_0\) 的条件均值得到的。\(g_x,j_x\) 仅依赖一个最近邻星形，且一致有界。

在 \(\nu\) 下有 \(J_R=\sum_xa_x^2 j_x/S\to J\) 于 \(L^2\)。证明同时处理辅助源 \(H\) 很大的情形。给定 \(H=h\)，自旋处于 \(\mu_h\)，各点场 \(ha_x\) 同号。GHS 沿固定非负场射线给 \(\operatorname{Cov}_{\mu_h}(\sigma_i,\sigma_j)\le\mu(\sigma_i\sigma_j)\)，负 \(h\) 用自旋翻转。由铁磁正关联，两个局部函数的协方差绝对值至多为按各坐标半振荡加权的两点协方差和。一个直接证明是以 \(L_f=\sum_i\|\delta_i f\|_\infty\sigma_i\) 及 \(L_g\) 作比较，对 \(L_f\pm f,L_g\pm g\) 的单调组合应用关联性并相加。在紧支撑区域，\(a_x^2/S\le C_\varphi R^{-3}\)。用 \(\chi_{C R}\le C'R^2\) 对扩大的支撑求和，可得 \(\operatorname{Var}_{\mu_h}J_R\le C_\varphi/R\)，一致于实数 \(h\)。这些是已有局域噪声估计的同号场版本。[零场局域方差推导](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/local-noise.md)

对 \(h\ge0\)，由单调耦合，固定星形内 \(\mu_h\) 与零场态出现自旋差异的概率至多为 \(C m_+(h a_*)\)，一致于星形位置；对负 \(h\) 同理。辅助表示 \(H=Y+G\)、\(|Y|\le A\) 以及 \(a_*A\to0\) 给出 \(|H|a_*\to0\) 依概率。在精确临界点 \(m_+(0+)=0\)，故条件均值 \(\mu_h J_R\) 在辅助场边际下于 \(L^2\) 趋于 \(J\)，从而得到上述结论。相同证明适用于任意固定形状的有界局部读数。这里允许宏观辅助源逃向无穷。

## 实际翻转的中心化读数

在 \(D_R\to0\) 的任意序列上，令 \(U_R=\epsilon Y_0\)。前稿 (1)–(2) 给出紧性、各阶矩有界，且每个子列极限 \(U\) 都满足 \(\mathbb P(|U|\le v)\le Cv\) 对 \(v>0\) 成立（用开区间和逼近即可）。固定 \(t>0\)，设 \(T=t\epsilon^2/S\)，在 \(Q_T\) 下记
\[
 b_x=c_x(u_x+a_x(Y-a_x\sigma_x)),\qquad
 Z_R(t)=\epsilon^{-1}\sum_x a_x\int_0^T g_x(dN_x-b_x\,ds).
 \tag{2}
\]
沿 \(U_R\Rightarrow U\) 的子列，\((U_R,Z_R(t))\Rightarrow(U,\sqrt{tJ}\,G_1)\)，其中 \(G_1\) 为独立标准高斯。跳幅被 \(Ca_*/\epsilon=o(1)\) 控制，这是因为前稿 (3) 给 \(\epsilon^{-2}\le 2Aq_R\)，且 \(a_*A\to0\)。括号过程在终点是
\[
 \epsilon^{-2}\int_0^T\sum_x a_x^2 b_x g_x^2\,ds
  = tJ+o_{L^1(Q)}(1).
\]
替换 \(b_x\) 为 \(c_x(u_x)\) 的误差由 \(\sup|a_x(Y-a_x\sigma_x)|=o(1)\) 控制；用平稳性对 \(J_R-J\) 作时间平均即可。括号同时有确定的常数上界 \(C t\)。对实 \(z\)，补偿跳特征指数 \(\int\sum b_x(e^{iz a_xg_x/\epsilon}-1-iz a_xg_x/\epsilon)\,ds\) 于是于 \(L^1\) 趋向 \(-z^2tJ/2\)。相应的指数鞅有界于只依赖 \(z,t\) 的常数，条件于初态的期望为一。因此在乘上任意绝对值至多一的初态测试后，(2) 的特征函数均可用 \(e^{-z^2tJ/2}\) 替换并产生 \(o(1)\) 的绝对误差。这给出了独立性。

沿同一子列，在 \(Q_T\) 下的实际跳轨迹似然满足
\[
 \ell_T=\log(dQ_T/dP_T)
    = U_R Z_R(t)+\tfrac12 t J U_R^2+o_{\mathbb P}(1).
 \tag{3}
\]
为验证它，记 \(\delta_x=a_x(Y_s-a_x\sigma_x)\)，将跳鞅系数 \(\log(b_x/c_x)\) 替换为 \(a_xY_0g_x\)。二次 Taylor 余项的鞅二阶矩至多 \(C\sup|\delta|^2\,\mathbb E_Q\int\sum\delta_x^2\,ds=o(1)\)，因为后一个积分为 \(O(t)\)。其余误差的二阶矩至多
\[
 C\int_0^T S\,\mathbb E_Q |Y_s-Y_0|^2\,ds+CTS a_*^2
       \le C(TS)^2+CTS a_*^2=o(1).
\]
使用的是前稿 (6) 的磁化增量上界。可预测漂移 \(b_x\log(b_x/c_x)-b_x+c_x\) 的二次项为 \(j_x\delta_x^2/2\)，三阶余项的期望总和为 \(o(1)\)。在其二次项中将 \(Y_s-a_x\sigma_x\) 替换成 \(Y_0\) 用同一误差和 Cauchy–Schwarz。余下 \((t/2)U_R^2 T^{-1}\int_0^T J_R\,ds\)，其中将 \(J_R\) 换成 \(J\) 由 \(U_R\) 的统一四阶矩和平稳 \(L^2\) 估计控制。这证明 (3)。

特别地，总变差在临界时间上的子列极限为
\[
 \lim\|Q_T-P_T\|_{\rm TV}=
  \mathbb E\!\left[2\Phi_{\rm N}\!\left(\frac{\sqrt{tJ}|U|}{2}\right)-1\right]\in(0,1).
 \tag{4}
\]
这里 \(\Phi_{\rm N}\) 是标准正态分布函数。将有界连续函数 \((1-e^{-x})_+\) 应用于 (3)，条件于 \(U\) 作一次高斯积分即可。允许 \(U\) 的分布随子列变化。实际检验只需记录探针支撑中发生的翻转和该支撑及其最近邻上的自旋；似然 (4) 所对应的观测信息在这些记录中已经齐备。

## 对恢复力策略的约束

即使在完全相同的时空记录上使用局部速率，\(\epsilon^{-2}\asymp D^{-1/2}\) 的典型初始磁化平方也会放大整个记录的可区分度。相反，消掉 (3) 中首个随机项须失去一部分路径信息，例如采用仅看粗场的观测。式 (3) 提供了这个首项的可计算局部 score 和非随机系数 \(J\)。在 \(D_R\to0\) 的假设下，它与初始大磁化产生上述高斯条件实验，没有给出原磁化的非高斯下界。
