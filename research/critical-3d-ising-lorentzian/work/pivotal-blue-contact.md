# 另一枚磁化源看见多少条临界桥

在同一自由盒 $\Gamma=Q_{MR}$ 取[两个时间层上的四个分离圆盘](separated-retarded-bound.md)，红色跨层源为 $A,B$，蓝色为 $C,D$。固定盒宽比，使四枚源与中心小立方体 $U$ 同在有宏观余量的内区，$|U|\asymp R^3$，$U$ 离每枚源的距离均 $\asymp R$。同一论证适用于[四枚分离体源](tetrahedron-contact.md)。记 $m_i$ 为源的系数和，$C_{ij}=\langle M_iM_j\rangle_\Gamma\asymp m_i m_j h$，$F_i(v)=\langle M_i\sigma_v\rangle_\Gamma$，$h=h_R$。平方和 $B_R=\sum_x e^{-|x|^2/(4R^2)}G(x)^2$ 取精确临界全格自由二点 $G$。

独立抽两份带源加无源的双电流，一份连接 $A,B$，其两标记间的桥集记为 $P$；另一份连接 $C,D$，记完整源分量为 $K$。按各自的磁腿权重抽端点。读数

$$
Z=\sum_{e\in P}\sum_{v\in e}\mathbf1_{\{v\in K\}},\qquad j_R=E Z
$$

以桥的每个可见端点计一次。在所有充分大的原 SQ 半径上，

$$
j_R\ \ge\ c_M\,\frac{R^3h^2}{B_R}. \tag{1}
$$

特别地，若轴向二点最慢衰减幂 $p_*<3/2$，在[严格记录子列](intact-thermal-bound.md)上 $j_R\ge c>0$。在全部 SQ 半径上 (1) 至少给 $c/[1+\log R]$。这里每条红桥均位于带源红电流本身的奇边分量内，位置可一直到自由面。

## 两份独立查询在同一内点相遇

写 $G_0=G_\Gamma$。固定任意 $v\in\Gamma$，分别取蓝源中的任意 $c,d$。两份辅助查询独立，分别有标记 $v,c$ 和 $v,d$，各自加一份真空。以 $Y$ 计两源分量在 $U$ 的共同顶点数，记 $g_z=G_0(v,z)$。未归一化的一访公式给

$$
G_0(v,c)G_0(v,d)E Y
=\sum_{z\in U}g_z^2G_0(z,c)G_0(z,d)
\ \ge\ c_1 h^2\sum_{z\in U}g_z^2 .
$$

对一份查询，$z,w$ 同在源分量内的未归一化概率至多 $G_0(z,w)[g_zG_0(w,c)+g_wG_0(z,c)]$。另一份将 $c$ 换为 $d$。因 $U$ 离两枚源均有宏观距离，四项末腿均 $\le C h$。由 $(g_z+g_w)^2\le2(g_z^2+g_w^2)$，且 $\sup_z\sum_{w\in U}G_0(z,w)^2\le C_M B_R$，得到

$$
G_0(v,c)G_0(v,d)E Y^2
\ \le\ C_M h^2 B_R\sum_{z\in U}g_z^2.
$$

对 $Y$ 用 Cauchy–Schwarz，然后按 $c,d$ 的源系数相乘求和。真实蓝查询的一访概率 $d_v=F_C(v)F_D(v)/C_{CD}$ 满足

$$
d_v\ \ge\ c_M\,\frac{h}{B_R}\sum_{z\in U}G_0(v,z)^2
\qquad(v\in\Gamma). \tag{2}
$$

只有从 $U$ 到 $c,d$ 的腿需要内点下界。$v$ 在表面甚至角落时也使用同一个估计。证明中的两次独立查询只用来估 $\smash{d_v}$，读 $Z$ 时仍只抽一份蓝源分量。[有限图一访与二访](interior-point-correlation.md) · [自由内区二点标度](interior-point-correlation.md)

## 插入原磁腿的热响应

设 $\nu_e=\mathbb P(e\in P)$。在 $U$ 中每个 $z$ 上，[重复插入的局部响应不等式](critical-bridge-mass.md)及[单桥恒等式](magnetic-current-bridge.md)给

$$
\sum_e \nu_e\sum_{v\in e}G_0(v,z)^2\ge c_M h.
$$

其中端点项为 $O(C_{AB}h^2)$，已由左侧 $\gtrsim C_{AB}h$ 吸收。先对 $z$ 求和，再用 (2)。红蓝独立给 $j_R=\sum_e\nu_e\sum_{v\in e}d_v$，即得 (1)。这保留了支付热响应的每条桥与另一跨层分量的实际空间关系。

## 两个分离蓝源在自由面处的比较

后续估计二访时，还可对所有 $v\in\Gamma$ 使用

$$
\frac{F_C(v)}{m_C}\asymp\frac{F_D(v)}{m_D},\qquad
\mathbb P(v,w\in K)\le C\, G_0(v,w)\sqrt{d_vd_w}. \tag{3}
$$

固定 $c\in C$，对 $v,c$ 查询，使用[单份查询的加权访问式 (2)](interior-point-correlation.md)，测试权取 $a_z=f_D(z)/m_D$。因 $z\in D$，有 $G_0(z,c)\asymp h$；整个自由盒上又有 $\sup_x\sum_z a_z G_0(z,x)\le C h$。后式由 SQ 上包络在二维圆盘或三维球上的可积性得到。若 $\bar g=\sum_z a_z G_0(v,z)$，加权访问式的分子至少 $c h^2\bar g^2$，分母至多 $C h^2\bar g$。故 $G_0(v,c)\ge c_2\bar g$；平均 $c$ 再交换两源，得第一式。第二式把第一式代入蓝二访上界 $G_0(v,w)[F_C(v)F_D(w)+F_D(v)F_C(w)]/C_{CD}$ 即得。

若 $Z>0$，红色原生分量与蓝色增广分量相遇。由逐端点的单侧比较，真正两色完整并图的四标记接通率至少 $\mathbb P(Z>0)/2$。式 (1) 提供的是次数期望；要读到常数阶的原实时间响应，仍须估计一次出现时的重复次数。[原生与增广的单侧比较](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md)
