# 远窗硬符号的完整预测与首个非线性增量

设有限零场铁磁 Ising 图上有两份独立自旋。把一枚非负源的磁化归一到 \(E Y^2=1\)。指定 \(m\) 个不同格点，读取 \(U_i=\sigma_i\tau_i\)。记两项目标为 \(H=Y_\sigma^2-1\)、\(P=Y_\sigma Y_\tau\)。下述公式适用于自由立方盒，也适用于一般有限零场铁磁图。数值实验在有限自由三维盒中直接从纯模型取样。[盒长、采样和结果](../output/sparse-overlap-probe.md)

## 真资料的分母

对 \(D\subseteq[m]\)，写 \(g_D=E\sigma_D, u_D=E[Y\sigma_D], v_D=E[Y^2\sigma_D]\)，且 \(z_D=\prod_{i\in D}z_i\)。以 \(Q\) 记 \(m\) 枚独立公平位，定义

\[
 d(z)=\sum_D g_D^2 z_D,\qquad
 a(z)=\sum_D (v_D-g_D)g_D z_D,\qquad b(z)=\sum_D u_D^2 z_D .
\]

两个热副本独立，所以 \(d=dP_U/dQ\)，真平方与乘积的后验均值分别是 \(a/d,b/d\)。因此，若 \(n=a\) 或 \(b\)，完整解释方差为 \(E_Q[n^2/d]\)。独立公平位与同一物理源独立搭配时，解释方差恰为零。把物理接收器照搬到公平位上则会输出均方 \(E_Q[n^2/d^2]\)。前一实验的最优预测是常数零。

给 \(H\) 选择常数和全部二元单项式的指标集 \(B\)，给 \(P\) 选择全部一次项。整体反转一层使前者为偶、后者为奇。实际资料律中最优的次数至多二预测满足
\[
 C_{ST}=g_{S\triangle T}^2,\quad
 c_S=\widehat n_S,\quad
 \beta=C_{BB}^{-1}c_B,\quad
 F_2(z)=\sum_{S\in B}\beta_S z_S .
\]
被解释的方差为 \(c_B^{\mathsf T}\beta\)，完整预测超过它的增量是 \(E_Q[d(n/d-F_2)^2]\)。两种标记的预测彼此正交。预测 \( (Y_\sigma+Y_\tau)^2/2\) 与预测 \(-(Y_\sigma-Y_\tau)^2/2\) 的协方差为乘积的解释方差减去平方的解释方差。互补诱导子图的两个有符号平方投影都随全重叠递增，固定部分符号后仍有 FKG。两项方差之差因此在零与原源的四阶预算 \((3-EY^4)/2\) 之间。[原平方源的单调性与全协方差](overlap-reconstruction.md)

## 只需成对输入的有限界

写 \(G_{ij}=E\sigma_i\sigma_j, r_i=E[Y\sigma_i]\)。对偶集 \(D\)，令 \(W_D,L_D\) 分别为其所有完全匹配的成对积的和与最大值，\(W_\varnothing=L_\varnothing=1\)。铁磁 Wick 上盖和 GKS 给 \(L_D\le g_D\le W_D\)。用 \([Y,Y,D]\) 或 \([Y,D]\) 作为外部标签的 Wick 配对可以对源取正权平均。于是除空集外，真实标记的非负系数满足
\[
\begin{aligned}
 A_D&=W_D\!\left[W_D-L_D+
          \sum_{i\ne j\in D}r_i r_j W_{D\setminus\{i,j\}}\right]
                 \ge \widehat a_D &&(|D|\text{ 偶}),\\
 B_D&=\left[\sum_{i\in D}r_i W_{D\setminus\{i\}}\right]^2
                 \ge \widehat b_D &&(|D|\text{ 奇}).
\end{aligned}
\]
其余系数及空集的上盖设为零。第一式中两枚源标签互配贡献 \(W_D\)，否则两条跨边贡献有序的 \(i,j\)。当 \(|D|=2\)，第一式化为 \(2G_{ij}r_i r_j\)。源与查询可有重复的格点标签，零场逐项 Wick 上盖仍可使用。[铁磁偶矩配对及重复格点](observation-rate.md)

令 \(d^*_D=W_D^2\) 对非空偶集成立，其他集合取零。由 \(d\ge1-\sum_D d^*_D\) 得密度的直接下界。在六邻立方格中，逐个揭示不同的查询点。若额外知道前面各点两层的个别自旋，两层仍条件独立，且每一层在下一点的条件磁化由单点有限能量上盖。把这些附加资料再平均，下一点重叠的条件均值绝对值至多 \(\tanh^2(6\beta)\)。可用
\[
 \epsilon=\max\left\{1-\sum_Dd_D^*,\,[1-\tanh^2(6\beta)]^m\right\}.
\]
令 \(N_D^*=A_D\) 或 \(B_D\)，低阶集合 \(B'\) 取平方的二元集或乘积的单点。用 \(p_0(z)=\sum_{T\in B'}\widehat n_T z_T\) 作一个允许的预测。对 \(n-dp_0\) 的每个系数用三角不等式，再在公平底上用 Parseval，得到
\[
 \operatorname{Var}E[H\text{ 或 }P\mid U]\le\epsilon^{-1}\sum_D (N_D^*)^2,\qquad
 0\le\Delta_{>2}\le\epsilon^{-1}\sum_D
 \left[\mathbf1_{|D|>2} N_D^*+\sum_{T\in B'}N_T^*d_{D\triangle T}^*\right]^2 .
\]
两式对真实总体的成对输入为确定性不等式。数值表把同一批热样本得到的成对输入与未知的 \(E M^2\) 一同传播误差。[成对输入上盖及其热误差](../output/sparse-overlap-probe.bound.csv)

## 固定查询数时的次数

置 \(e=\max(\max_{i\ne j}G_{ij},\max_i r_i^2)\)。固定 \(m\) 时，非空偶集有 \(g_D^2=O_m(e^{|D|})\)，各自允许奇偶性的 \(\widehat a_D,\widehat b_D\) 都是 \(O_m(e^{|D|})\)。于是 \(d=1+O_m(e^2)\)。平方的完整解释方差为 \(O_m(e^4)\)、超二次增量为 \(O_m(e^8)\)。乘积对应为 \(O_m(e^2),O_m(e^6)\)。固定个数、所有查询互相及与源均宏观分离时，可把实际成对上盖直接代入 \(e\)。查询数增长时，匹配数与求和数也会增长。

还可用不超过四元的物理数据估计超二次增量的首项。令 \(q=3\) 对应 \(P\)，\(q=4\) 对应 \(H\)，则
\[
 \Delta_{>2}=\sum_{|D|=q}\left[
 \widehat n_D-\sum_{T\in B':\,T\subset D}\widehat n_T\,g_{D\setminus T}^2\right]^2
       +O_m(e^{2q+2}).
\]
确实，在含 \(B\) 及同一奇偶性全部剩余指标的 Walsh Gram 矩阵上，非对角都是 \(O_m(e^2)\)，主块及其逆均为 \(I+O_m(e^2)\)。消去低阶预测后，高阶矩向量为 \(c_{B^c}-C_{B^cB}C_{BB}^{-1}c_B\)，其能量由高阶 Schur 补的逆给出。对于奇目标，一次回归系数与 \(c_i\) 的差为 \(O_m(e^3)\)。对于偶目标，二次系数与 \(c_{ij}\) 的差为 \(O_m(e^4)\)，常数项也为 \(O_m(e^4)\)。在 \(|D|=q\) 的每行保留其中的低阶子集，误差为 \(O_m(e^{q+2})\)，更高行均为这个阶或更小。将向量平方并用高阶 Schur 补是 \(I+O_m(e^2)\) 即得。实测表保留了上述首项与完整增量。[首个高阶贡献](../output/sparse-overlap-probe.energy.csv)

## 从无色 FK 图恢复全部系数

给一张原零场 FK 图，记 \(w_C\) 为源在簇 \(C\) 上的非负总权，\(M=\sum_C w_C \varepsilon_C\)，其中簇色 \(\varepsilon_C\) 独立公平。令 \(D\) 在每一簇中的被查数按奇偶归类。没有奇簇时 \(E[\sigma_D\mid B]=1\)，\(E[M^2\sigma_D\mid B]=\sum_C w_C^2\)。仅有一个奇簇 \(C\) 时 \(E[M\sigma_D\mid B]=w_C\)。恰有两个奇簇 \(C,C'\) 时 \(E[M^2\sigma_D\mid B]=2w_C w_{C'}\)。其余项为零。每种奇簇选择对应查询指标二元向量空间中的一个陪集。程序只枚举这些有贡献的陪集，每个无色图产生完整的十二位系数，不按读到哪一种符号组合来分箱。[立方格、SW 转移和簇色](../../critical-3d-ising-current-numerics/work/fk.hpp) · [有限签估计程序](sparse-overlap-probe.cpp)

实际估计先保留单层未归一的 \(g_D=E\sigma_D, x_D=E[M\sigma_D], y_D=E[M^2\sigma_D], V=EM^2\)。对各面板使用不同热链的有序乘积估计 \(g_D^2, x_D^2, y_Dg_D-Vg_D^2\)，最后一项的三级积有三个不同链指标。完整及低次预测的能量再用独立的两个标记分子面板相乘，以第三面板估计 \(d,C_{BB}\)。对三个面板角色和两种预定的分组轮换取平均。剩余的倒数与 \(V^{-2}\) 用链删一监测。另用两个面板训练预测 \(f\)，一个独立面板评估变分值 \(2E[f\,\mathrm{目标}]-E[f^2]\)。这份变分值等于总体最优解释方差减去预测器与真实后验均值之间的均方误差。所有误差以独立整链为单位。单图的 48 种几何对称操作合用同一个统计单位。[统计复算](sparse-overlap-probe.py)
