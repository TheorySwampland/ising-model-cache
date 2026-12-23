# 两个小盒的位移二阶矩如何约束同一个大盒

此前的[平移计数](translation-volume-cube.md)将两次抽出的原分量相对移动。搬动一个有限自由盒会改变物理域。下面只把小盒用于一个**上界**。由此可在同一个嵌入大盒内下界四点缺口，且没有需要从接触概率中扣掉的加性边界误差。

每色各取两个固定非负平滑源，端点所跨的分离距离为 $\asymp R$ 且落在原 SQ 二点下界的裕量内。以 $\nu_i^H$ 记在自由域 $H$ 的完整记录**未归一化**测度。其总质量 $C_i^H=\sum_{a,c}f_{a,R}g_{c,R}G_H(a,c)$。记录含两端点、完整带源奇边分量 $S$ 及其奇边集 $\xi$。在相同内耦合的诱导子图上有

$$
\nu_i^{H'}(a,c,S,\xi)\le\nu_i^H(a,c,S,\xi)\quad(S\subset H\subset H').
\tag{1}
$$

因为记录的原权重是 $f_{a,R}g_{c,R}t^\xi Z_{\rm ev}(H\setminus S)/Z_{\rm ev}(H)$，其中偶图配分比随外域增大而减小。结论也适用于带两个不同形状的球源；每个固定端点权重直接乘在同一比值上。无限自由态取固定 $R$ 耗尽。[原完整记录的删域式 (3)–(7)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md)

先取一个固定充分大的 $M$，用 $C=Q_{MR}$ 作为各色**未平移**的计算盒。原无限源混合的分量以概率 $\ge3/4$ 留在 $C$；两色的磁腿均满足 $b_R^2 C_i^\infty\ge c>0$。在每个盒内完整记录上选非负顶点权重 $\mu_i$，总质量一，支撑在原生分量上。规则只依赖记录和原点约定，平移时约定随源移动。可用整分量的均匀权重，也可用其中一条确定性源间路径。计算盒里的归一化单色位移分布记为

$$
K_i^C(h)=\frac1{C_i^C}\int\sum_x\mu_i(x)\mu_i(x+h)\,d\nu_i^C .
$$

允许丢弃部分记录并将其权重置零，只须所保留权重在无限源测度中、同时 $S\subset C$ 时有正的平均质量。前面的 $3/4$ 用[带物理磁腿的包含比较](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md)；$M$ 只为保证这项平均质量而选择。

取 $Z=Q_{2\lceil MR\rceil}$ 的整数平移，选一个共同的自由盒 $\Gamma$ 包含所有 $C$ 与 $z+C$。固定 $z$，红、蓝源都在 $\Gamma$，蓝色源先确定性平移 $z$ 再抽电流，记它的未归一化测度为 $\nu_{2,z}^{\Gamma}$。当两分量各自留在对应小盒内，令 $J_z$ 为两份物理顶点权重在同一站点的乘积和，其他记录置 $J_z=0$。在记录与 $z$ 的正测度之和上，(1) 给出方向相反的两项预算：

$$
\begin{aligned}
\sum_{z\in Z}\int J_z\,d\nu_1^\Gamma d\nu_{2,z}^\Gamma
&\ge c\, C_1^\infty C_2^\infty,\\
\sum_{z\in Z}\int J_z^2\,d\nu_1^\Gamma d\nu_{2,z}^\Gamma
&\le C_1^C C_2^C \sum_h K_1^C(h)K_2^C(h).
\end{aligned}\tag{2}
$$

第一行把两份保留记录的原权重下换成无限自由态的权重，再用**无限态**平移不变性把蓝记录移回。所有可能的顶点差都在 $Z$，求和恰好给两份保留质量的乘积。第二行则将保留记录的原权重上换成各自小盒的权重；移回时蓝色的整个计算盒也移回。此时可用[位移二阶矩恒等式](translation-energy.md)。两次比较针对同一物理试验的不同矩，不要求带源分量在增边后依集合包含关系耦合。

在 (2) 上用 Cauchy–Schwarz，再用 $C_i^C\le C_i^\infty$、固定四个源对应的两电流交换公式和 $|Z|\asymp_M R^3$，得到

$$
\frac1{|Z|}\sum_{z\in Z}
-\kappa_{\Gamma}\!\left(\Psi_R(f_1),\Psi_R(f_{2,z}),\Psi_R(f_3),\Psi_R(f_{4,z})\right)
\ \ge\ \frac{c_{M,f}}{R^3\sum_h K_1^C(h)K_2^C(h)} . \tag{3}
$$

因此只要**一个足够大而固定宽度比**的有限自由盒里，正确抽取平滑磁化端点的两种单色位移分布有一致有界的右端分母，原问题即可解决。若所有平移中包括端点靠近的情形，可用固定大包络上盖，再用[四区分离传递](one-spin-commutator.md)。这条充分条件不要求把有限盒二阶矩本身证明收敛到无限盒值。此前固定点端的数值与这里所需的平滑磁化源混合仍有区别。
