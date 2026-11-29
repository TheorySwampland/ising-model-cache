# 第二条桥与删去第一段后的能量响应

在[真实双电流桥试验](magnetic-current-bridge.md)中取不同的两条键 $e=\{u,v\},f$，设 $s_j=\sinh J_j\cosh J_j$。对某个可取正耦合的端点 $l$，$Q_l^A$ 表示一条原 $A\to l$ 电流加一份真空的源分量律，$F_A(l)=\langle M_A\sigma_l\rangle_H$。以下式中若源或观测端点被删，涉及该点的原形状系数或该项读数取零。定义

$$
Y(e,f;A,B)=\sum_{(l,r)=(u,v),(v,u)}
 F_A(l)\, E_{K\sim Q_l^A}\!\left[
 {\bf1}_{\{r\notin K,\ f\subset H\setminus K\}}\,
 \langle M_B\sigma_r;\sigma_{f^-}\sigma_{f^+}\rangle_{H\setminus K}\right].
$$

保留两个磁化端点原系数的精确式为

$$
C_H\,\mathbb P_H^{AB,\varnothing}(e,f\in P)
=s_e s_f\, [Y(e,f;A,B)+Y(e,f;B,A)]. \tag{1}
$$

先在 $e\in P$ 的完整记录上切掉 $e$ 的所有单位。它们的边权之和给 $s_e$。余图有两条互不连接的源分量，交换含 $b$ 的整条分量两色，得到 $A\to l,B\to r$ 的两种分离配对。重放 $e$ 后的桥链依次由第一条分量的 $a,l$ 桥链、$e$ 及另一分量的 $r,b$ 桥链组成。若 $f$ 在后者，先完整求出 $K$；其权重为单 $A\to l$ 加真空的未归一化记录。剩余两色在 $H\setminus K$ 上等价于一份 $r,B$ 电流加真空。对这个余图使用单键桥导数恒等式，$C_{H\setminus K}^{rB}$ 与该步概率分母精确相消，得到 $s_f$ 乘以式中的未归一化协方差。再把 $f$ 在另一边的互斥情形相加，即得 (1)。这是同一原电流有两条桥的联合质量。[单桥恒等式](magnetic-current-bridge.md) · [两源分量的完整记录](thermal-current-survival.md)

取独立树的候选边概率 $w_e=\mathbb P(e\in F(W))$，$w_{ef}=\mathbb P(e,f\in F(W))$。令 $m=\sum_e w_e s_e\langle M_A M_B;\sigma_{e^-}\sigma_{e^+}\rangle_H/C_H$。于是有一项完全由正热响应给出的充分条件

$$
\Delta_R\ \ge\ c\,
\frac{m^2}{
m+C_H^{-1}\sum_{e\ne f}w_{ef}s_e s_f[Y(e,f;A,B)+Y(e,f;B,A)]}. \tag{2}
$$

这里只需把真正桥命中的二阶矩按相等和不同边分开，再用 Cauchy–Schwarz。若能在一条临界子列上证明分母为 $O(m^2)$ 且 $m>0$，就可得到常数。为防少数很密的记录使二阶矩失真，原公式 $E_P\mathbb P_W(M>0)$ 也可直接使用。

## 允许调节树的幂

若 $p_*<s\le3/2$，取 $(1+n)^sG(ne_1)$ 的无界历史最大值。它们也是原 SQ 记录，在这些尺度上 $G(x-y)/h_R\le C_M[R/(1+|x-y|)]^s$。故 $s$ 次树的桥命中都可下界原四区读数。$s=3/2$ 在全部原 SQ 尺度已付清。$s$ 改变时所有两色整数电流及其桥保持原物理抽样，只改变检查几何分散程度的独立树。[严格记录的选择](intact-thermal-bound.md)

例如取与空间内区相交的桥集 $P_V$，$n_R=E|P_V|>0$。若对上面的某个 $s$、某个 $d>s$ 以及所有二进 $1\le t\le C_MR$，能证

$$
E\#\{(e,f)\in P_V^2:\operatorname{dist}(e,f)\le t\}
\ \le\ C n_R^2 (t/R)^d, \tag{3}
$$

则在这些记录上已有尺度一致的 $\Delta_R>c$。确实 $EM\asymp R^{-s}n_R$，而树给不同边的二次命中概率至多 $C R^{-s}(1+\operatorname{dist}(e,f))^{-s}$，近邻和相同键也符合该上界。逐壳应用 (3)，$d-s>0$ 使总代价 $E M^2\le C R^{-2s}n_R^2$。式 (1) 给出了估计 (3) 中物理联合概率的一条精确途径。当前已证的桥总质量和一次命中数值，都还不能代替这项空间上的双桥估计。
