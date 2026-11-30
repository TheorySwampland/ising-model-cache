# 原热浴时间积分中的多项式替换误差

2026-11-30，作者推导。原三维临界最近邻 Ising 热浴中，将一枚磁化力、两处分离磁化乘积的力、或三处分离磁化 Wick 乘积的力，在时间积分内换成当前磁化和最近邻键能的任意三次多项式，会留下 \(T/\chi_R\) 量级的均方误差。这个量级在每个趋于无穷的真实时间 \(T\) 上成立，容许读取所有位置及系数随尺度增长。对三处分离的力只要求题面 \(d=D_R\) 充分小。另对固定有限组慢读数，可以确定第二、三阶 Hermite 力的最优替换误差之差，从中恢复原 \(d\)。所有期望均在原平稳单层热浴上，替换函数在每个时刻读取当时的自旋。

## 时间积分的精确二次型

写 \(H=\sum_i(I-E_i)\) 为率一热浴的非负生成元，\(\langle u,v\rangle=\mu(uv)\)。下文取中心读数。对于 \(T>0\)，
\[
 [u,v]_T=\frac1{2T}\operatorname{Cov}\!\left(\int_0^T u(\sigma_t)dt,
                                  \int_0^T v(\sigma_t)dt\right)
          =\langle u,h_T(H)v\rangle,\qquad
 h_T(\lambda)=\int_0^T(1-s/T)e^{-s\lambda}\,ds .
\]
记 \(\eta_T(\lambda)=(1-e^{-T\lambda})/(T\lambda)\)、\(k_T=1-\eta_T\)，在零点按连续延拓。可逆性与一次积分给
\[
 [Hg,F]_T=\langle g,k_T(H)F\rangle,\qquad
 [Hg,Hg]_T=\mathcal E(g,g)-T^{-1}\ell_g(T),\qquad
 \ell_g(T)=\langle g,(I-e^{-TH})g\rangle.                              \tag{1}
\]
尤其同一时刻 \(\langle Hg,F\rangle\) 与长时间配对所用的算子不同。还将使用 \(c(T^{-1}+\lambda)^{-1}\le h_T(\lambda)\le\min(T,\lambda^{-1})\)。下界只需在 \(s\le\frac12\min(T,\lambda^{-1})\) 积分。

取 \(Y=\Psi_R(\varphi)\)、\(\tau=\mathcal E(Y,Y)=\mu(v_0)\sum_i a_i^2\asymp\chi_R^{-1}\)，\(a_i=\varphi(i/R)/\sqrt{V_R}\)，\(v_i=1-(E_i\sigma_i)^2\)。先用先前带符号的三邻点投影 \(Q_3\) 看 (1) 的后果。令 \(U=Q_3HY\)，已知 \(Q_3Y=0,\ 3Q_3\preceq H,\ \|U\|_2^2\asymp\tau\)。其显式表达是系数为 \(a_x\) 的固定半径有界局部函数之和，所以逐点差分给 \(\mathcal E(U,U)\le C\tau\)。由 \(Q_3\preceq H/3\) 的对偶式 \(\|H^{-1/2}U\|_2\le\|U\|_2/\sqrt3\)，以及 \(h_T\) 的下界和谱 Jensen，得 \([U,U]_T\asymp\tau\) 对 \(T\ge1\) 一致。另由 \(Q_3Y=0\) 有
\[
 \frac{|[U,HY]_T|}{\tau}
   =\frac{|\langle U,\eta_T(H)Y\rangle|}{\tau}
   \le C\sqrt{\frac{\ell_Y(T)}{T\tau}}
   \le C'\sqrt{\frac{\chi_{\lceil C\sqrt T\rceil}}{T}}
   \longrightarrow0\qquad (T\to\infty).                               \tag{2}
\]
第二步用 \(\lambda\eta_T(\lambda)^2\le(1-e^{-T\lambda})/T\)，最后用原热浴的真实扩散距离界及全尺度红外增益。因而在任意发散时钟上，\([U,(I-Q_3)HY]_T=-[U,U]_T+o(\tau)\)。同时刻 \(U\) 与 \((I-Q_3)HY\) 正交，长时间的两项却产生与 \(U\) 自身积分方差同阶、符号相反的交叉项。[三邻点投影及其局部表达，式 (2)–(3)](update-projection.md) · [实际热浴的时滞增量，式 (1)–(2)](time-slice-noise.md) · [红外衰减](coulomb-rate.md)

## 所有磁化与键能的四次多项式仍有残差

设 \(\mathcal P_4\) 包含所有有限组自旋线性读数和最近邻键能线性读数的次数至多四的多项式，含任意确定的实系数及加减常数。这里允许所用位置、探针数、读数系数和多项式系数随 \(T,R\) 改变。固定下列任一种 \(g\)。

* 一枚非零、非负光滑体磁化 \(Y_A=\Psi_R(f_A)\)。
* 两个相离宏观窗的乘积 \(Y_A Y_B-\mu(Y_A Y_B)\)。
* 三个两两相离宏观窗的 Wick 乘积 \(Y_A Y_B Y_C-\sum_{\rm cyc}\mu(Y_iY_j)Y_k\)。此处取 \(d\) 充分小。

各源均固定、非负、非零，按题面同一方差归一化。存在仅依赖形状与模型的 \(c,C,T_0>0\)，使充分大的 \(R\) 及所有 \(T\ge T_0\) 有
\[
 c\tau\ \le\ \inf_{F\in\mathcal P_4}[Hg-F,Hg-F]_T\ \le\ C\tau.      \tag{3}
\]
平稳均方误差取 \((2T)^{-1}\) 才得到这里的单位。上界直接取 \(F=0\)，由 \(\mathcal E(g,g)\le C\tau\) 得到。对于分离乘积，一次更新只改变一处磁源，其它因子的固定阶矩一致有界。以下建立下界。

给定全部奇子格自旋，偶点独立。每个最近邻键恰含一枚偶点，所以 \(F\in\mathcal P_4\) 的条件多项式在偶自旋中的次数至多四。两子格互换时同样成立。条件乘积上的正交展开按非零中心坐标的个数给单点热浴能量，因此
\[
                 \mathcal E(F,F)\le 8\operatorname{Var}_\mu F.         \tag{4}
\]
这里各取一次条件方差，每项都至多为无条件方差。对中心化 \(F\) 及 \(T\ge1\)，(4) 与 \(h_T\) 下界给 \([F,F]_T\ge c\|F\|_2^2\)。因此只需考虑 \(\|F\|_2\le C\sqrt\tau\) 的候选，误差已经超过取零函数上界的候选可删去。这个归约允许任意大的原系数。

在源 \(A\) 的每个奇点 \(x\) 取六个邻点中的固定五个 \(D_x\)。它们的唯一共同近邻是 \(x\)。以 \(m_x=E_x\sigma_x=\tanh(\beta_c\sum_{i\sim x}\sigma_i)\)、\(r_i=\sigma_i-m_i\) 表示原单点更新。五枚邻自旋的混合半差为常数
\[
 c_5=\partial_{D_x}m_x
     =\frac{\tanh(6\beta_c)-4\tanh(4\beta_c)+5\tanh(2\beta_c)}{32}
     =\frac{z^5}{2(1+z^2)(1+3z^2)}>0,\qquad z=\tanh(2\beta_c).
                                                                         \tag{5}
\]
翻转剩余的一枚邻点不改变此半差。式 (5) 对所有 \(\beta_c>0\) 的代数都成立，无需临界点的数值。

在条件偶子格乘积空间，将恰用 \(D_x\) 五个中心坐标的分量相加，允许其系数任意依赖奇子格，记为 \(Q_5\)。各 \(x\) 互相正交，\(5Q_5\preceq H\)，且 \(Q_5F=0\) 对所有 \(F\in\mathcal P_4\) 精确成立。若 \(K=1,\ Y_B,\ Y_BY_C-\mu(Y_BY_C)\) 分别对应上述三种 \(g\)，写 \(\widetilde K=E(K\mid\sigma_{\rm odd})\)。观察窗有正宏观距离，故在源 \(A\) 上此投影给
\[
  Z:=Q_5 H g=-c_5\widetilde K\sum_{x\ {\rm odd\ in}\ A}
                              a_x^A\prod_{i\in D_x}r_i .                \tag{6}
\]
事实上 \(Hg\) 中 \(A\) 窗的项是 \(K H Y_A\)。给定奇自旋后，\(K\) 的偶点与 \(H Y_A\) 的偶点不相交，故系数因式分解。其余窗口的更新项在 \(A\) 内只带一次普通线性源，对 \(D_x\) 的混合半差为零。

有 \(\|Z\|_2^2\asymp\tau,\ \mathcal E(Z,Z)\le C\tau,\ \|Hg\|_2\le C\sqrt\tau\)。说明其中的条件和空间依赖。由偶子格独立，每枚固定源 \(Y_B-E(Y_B\mid\sigma_{\rm odd})\) 的每个固定阶范数为 \(O(\sqrt\tau)\)，条件 Hoeffding 界即可。不同源的偶点互不相交，因此 \(\|K-\widetilde K\|_2=O(\sqrt\tau)\)。三源情形有
\[
 \operatorname{Var}(Y_B Y_C)=\mu(Y_B^2)\mu(Y_C^2)+\mu(Y_B Y_C)^2
                     +\kappa_4(Y_B,Y_B,Y_C,Y_C)\ge c-Cd .
\]
两个正源自身方差有固定正下界，混合缺口由正包络的同尺度 \(Cd\) 支付。于是三种情形均有 \(E\widetilde K^2\asymp1\)。每枚 \(\prod r_i\) 的条件平方范数 \(\prod v_i\) 一致远离零，(6) 的正交性遂给双边范数。计算能量时，\(A\) 邻域中五点和的每处差分由固定邻域的 \(\sum|a_x^A|\) 支付，另乘远源 \(\widetilde K\)。远窗中 \(E(Y_B\mid\sigma_{\rm odd})\) 是原来的奇点线性源加上偶点各自的 \(m_i\)。其差分同样由局部源权支付。条件于奇子格后五点和的方差逐背景至多 \(C\tau\)，远窗乘积的另一个因子有有界二阶矩。两项合给所述能量上界。最后，\(K H Y_A\) 的二阶矩中两个更新点不相邻且不同时，该项因 \(r_i\) 条件中心化而为零，\(K\) 的支撑在远窗。剩余项由有限邻居数与 \(\mu K^2\) 支付。对每个窗口重复即得 \(\|Hg\|_2\) 的上界。[同尺度固定正形状与四点包络](separated-deficit.md)

正交性给 \(\langle Hg-F,Z\rangle=\|Z\|_2^2\)。由 \(Q_5\preceq H/5\) 的对偶式，\(\|\eta_T(H)Z\|_2^2\le T^{-1}\|H^{-1/2}Z\|_2^2\le C\tau/T\)。故在 (4) 已约化的候选上，
\[
 |[Hg-F,HZ]_T|=|\langle Hg-F,k_T(H)Z\rangle|
     \ge c\tau-C\tau/\sqrt T .
\]
又有 \([HZ,HZ]_T\le\mathcal E(Z,Z)\le C\tau\)。对时间积分作 Cauchy–Schwarz，得到 (3)。对线性 \(g=Y_A\)，次数四的界限在容许任意多个微观读数时也是精确的：六邻零场 \(\tanh\) 的自旋多项式只有一、三、五次，五次的微观自旋读数足以逐态重写 \(HY_A\)。这个代数重写所用的格点数随 \(R\) 增长。

对少数实际观测位置还可以完全去掉多项式限制。给定任意确定格点集 \(E_R\)，令 \(n_R=|E_R|\)。如果 \(n_R=o(R^3)\)、\(n_R=o(T_R)\) 且 \(T_R\to\infty\)，则 (3) 同样成立，候选换成 \(\sigma_{E_R}\) 的**一切函数**。这包括有限枚边长 \(\ell_R\) 的局部块磁化及键能读数的任意函数，只要这些块及其近邻总共使用 \(o(\min(R^3,T_R))\) 枚格点。

为证此项，在 (6) 只保留 \(D_x\not\subset E_R\) 的中心。每个 \(x\) 有一枚预定的邻点 \(x+e\in D_x\)，对应是单射，故至多删去 \(n_R\) 个中心。所删权平方至多 \(C n_R/V_R=o(\tau)\)，所有见证量的上下界保持。给定奇子格后，每个保留的五元组至少有一枚没有被读取的偶自旋，故与 \(F(\sigma_{E_R})\) 精确正交。对这种任意函数有 \(\mathcal E(F,F)\le n_R\operatorname{Var}F\)，因为只有 \(E_R\) 内的条件方差进入。于是 \(T\ge1\) 时，\([F,F]_T\ge c(1+n_R)^{-1}\|F\|_2^2\)。所有可能优于零函数的候选只需 \(\|F\|_2\le C\sqrt{(1+n_R)\tau}\)。时间核余量 \(|\langle Hg-F,\eta_T(H)Z\rangle|\) 遂至多 \(C\tau\sqrt{(1+n_R)/T}\)，正是所给时间条件。故即使允许通过无穷精度的块读数解码其内部所有自旋，指定范围内仍留下同阶的积分误差。

## 有限枚慢读数的最优误差

现在允许对另一份候选空间 \(\mathcal S_R\) 内的每个读数作任意实系数线性组合。用 \(\Pi_{\le 1/L}\) 表示原 \(H\) 的谱投影。只要求有 \(L_R\to\infty\) 使
\[
 \|\Pi_{\le1/L_R}F\|_2^2\ge b\|F\|_2^2\quad(F\in\mathcal S_R),
 \qquad \tau L_R\to\infty,\qquad b>0.                                 \tag{7}
\]
固定有限组光滑宏观磁化的多项式满足此条件，只要删去依赖方向后的静态 Gram 矩阵最小特征值有固定正下界。具体取 \(L_R=\tau^{-1}[\log(2+\tau^{-1})]^{\varepsilon/2}\)。真实磁化时滞界及红外改进给 \(\ell_{Y_j}(L_R)\le C\chi_{\lceil C\sqrt{L_R}\rceil}/\chi_R\to0\)。在这些磁化绝对值均小于固定上限时，多项式 Lipschitz，去掉截断用统一高阶矩，故每个基向量在 \(L_R\) 也冻结。有限维性与 Gram 下界使之对单位球一致，得到 (7)。对规范化的实际键能读数或其与磁化的混合函数，可以直接检验 (7)。仅固定了它们的单时刻方差还不足以保证此项。[原单层磁化时滞界](time-slice-noise.md) · [有界分辨率的当前观测及所需的额外预测条件](surface-prediction.md)

取生成元定义域内、二阶矩有界的中心目标 \(g\)，写
\[
 \mathcal R_g(T)=\tau^{-1}\inf_{F\in\mathcal S_R}[Hg-F,Hg-F]_T.
\]
对全部 \(T\ge a/\tau\)，固定 \(a>0\)，一致有
\[
 0\le \frac{\mathcal E(g,g)}{\tau}-\mathcal R_g(T)
 \le C_{a,b}\left[\ell_g(a/\tau)+\frac{\|g\|_2^2}{\tau L_R}\right].   \tag{8}
\]
事实上优化所省的未归一费用是 \(\sup_F|\langle g,k_T(H)F\rangle|^2/[F,F]_T\)。(7) 给 \([F,F]_T\ge c_b\min(T,L_R)\|F\|_2^2\)。在 \(T\le L_R\) 用 \(0\le k_T(H)\le I-e^{-TH}\)，配对平方至多 \(\ell_g(T)\|F\|_2^2\)。在 \(T\ge L_R\) 直接用 \(\|g\|_2^2\|F\|_2^2\)。最后 \(\ell_g(T)/T\) 随 \(T\) 递减，(1) 的端点费用亦被右侧上盖。此处没有把 \(T\) 限于某个预估的混合时间。对于 \(T=\tau^{-1}\)，若只许候选的瞬时 \(L^2\) 范数不超过固定常数乘 \(\tau\)，(1) 也直接给其与 \(Hg\) 的归一交叉贡献至多 \(C\sqrt{\ell_g(T)}\)，无需 (7)，可包括具有任意时间行为的当前能量读数。

取 \(g_2=Y^2-1,\ g_3=Y^3-3Y\)。原单点热浴 Dirichlet 形式给
\[
 \begin{aligned}
 \mathcal E(g_2,g_2)/\tau &=4+O(e_R),\\
 \mathcal E(g_3,g_3)/\tau &=18-9d+O(e_R),\qquad
 e_R=\sqrt{\chi_R/R^3}+\max_i a_i.
 \end{aligned}                                                         \tag{9}
\]
具体地，令 \(B_i=Y-a_i\sigma_i\)，两个半差分别为 \(2a_i B_i,\ a_i(3B_i^2+a_i^2-3)\)。对各半差平方乘 \(v_i\) 求和。以 \(Y\) 替换 \(B_i\) 的误差除以 \(\tau\) 是 \(O(\max a_i)\)，由统一次高斯矩支付。余下局部活动度 \(\sum_i(a_i^2/\sum_j a_j^2)v_i\) 与 \(\mu v_0\) 的均方根误差至多 \(C\sqrt{\chi_R/R^3}\)。这是实际有界局部函数的关联估计，各权至多 \(C/R^3\)。再使用 \(\mu(Y^2-1)^2=2-d\) 即得。[局部活动度的同一二点预算，式 (13)–(14)](memory-response.md)

结合 (8)–(9)，对上述有限慢空间及所有 \(T\ge a/\tau\) 同时有
\[
         \frac12\mathcal R_{g_2}(T)-\frac19\mathcal R_{g_3}(T)
                                  =d+o(1).                             \tag{10}
\]
因此在原静态高斯候选下，两种积分后的最优替换误差各有正下界，它们的这个特定差趋零。若独立测得同一差在无界尺度有固定正下界，(10) 才推出原静态非高斯子列。两种正残差本身不能支付该差。

在已有 \(4/3\le p=p_*\le3/2\) 的原记录上，固定有限个磁化多项式的 (10) 还可把误差收紧为 \(o(d)\)。这里使用同批已有的尺度输入 \(\chi_R=R^{3-p+o(1)}\)、\(d\ge R^{-\alpha(p)-o(1)}\)，\(\alpha(p)=\min\{p-1,p(3-2p)/(3-p)\}\)。取 \(L_R=R^2/\log R\)，记录内二点包络给 \(\chi_{\lceil C\sqrt{L_R}\rceil}/\chi_R\to0\)，满足 (7)。此时 \((\tau L_R)^{-1}=R^{-(p-1)+o(1)}=o(d)\)。对 \(g_k\) 在 \(|Y|\le\sqrt{C\log(1/\eta)}\) 截断，可得 \(\ell_{g_k}(a/\tau)\le C\eta[\log(e/\eta)]^{k-1}\)，\(\eta=C\chi_{\lceil C/\sqrt\tau\rceil}/\chi_R\)。全尺度的 \(p-o(1)\) 上幂界给 \(\eta\le R^{-(3-p)(p-1)/2+o(1)}\)。在上述闭区间，这个衰减指数严格大于 \(\alpha(p)\)，而且 \(e_R=o(d)\)。因此同一原磁化的四点缺口以其自身精度出现在任意长真实热浴积分的**两种**最优误差之差中。[已有记录与指数比较，式 (6)–(8)](langevin-memory.md)

式 (3) 允许任意多个即时磁化和键能读数，适用范围由多项式次数决定。式 (8) 对满足 (7) 的空间允许任意非线性基读数。(2) 则在原三邻点条件力上识别了积分后的负交叉补偿。目前尚缺独立的三维热浴估计使 (10) 的误差差值在物理归一化下保持固定正量。
