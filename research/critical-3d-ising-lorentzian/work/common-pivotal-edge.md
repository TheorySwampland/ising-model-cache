# 两条原磁腿共用一条必经键

在同一自由盒独立抽两份带源加真空的双电流，磁腿分别为 $A,B$ 和 $C,D$。以 $P_1,P_2$ 记各份记录的标记间桥集，$X=|P_1\cap P_2|$。若 $X>0$，两份原带源电流的奇边分量已经共用一条键。令 $p$ 为只取这两份带源电流时，四端点在完整整数并图中连通的概率。逐次抽样有共桥蕴涵原生相遇，故

$$
 \frac{-\kappa_\Gamma(M_A,M_B,M_C,M_D)}{2C_{AB}C_{CD}}=p
 \ \ge\ \mathbb P(X>0)
 \ \ge\ \frac{S^2}{S+\sum_{e\ne f}\nu_{ef}^{AB}\nu_{ef}^{CD}},\qquad
 S=\sum_e\nu_e^{AB}\nu_e^{CD}. \tag{1}
$$

$\nu_e,\nu_{ef}$ 是一份真实磁腿的单桥与双桥概率。独立性给 $EX=S$ 及式中分母 $EX^2$。因而可用两条磁腿对同一键的普通对数导数乘积，直接读取一阶量

$$
S=\sum_e(\sinh J_e\cosh J_e)^2
       \,\partial_{J_e}\log C_{AB}\, \partial_{J_e}\log C_{CD}. \tag{2}
$$

对四个固定分离圆盘，这里每一种发生共桥的记录都给指定的原延迟响应贡献一个正的概率下界。式 (1) 的分母只数其他**共桥**；容许两个独立的真空缩小各自的必经键集。[单桥导数](magnetic-current-bridge.md) · [两点以外的另一条桥](second-current-bridge.md) · [原固定算符](separated-retarded-bound.md)

## 两条不同桥序的平方估计

仍取原 SQ 自由盒。$A_R=R^{3/2}h$，$B=B_R$ 如[桥与蓝磁化源的接触](pivotal-blue-contact.md)。有

$$
\mathbb P(X>0)\ge
\frac{c S}{B[1+\log_+(A_R^2/S)]^2}, \tag{3}
$$

$S=0$ 时右侧取零。固定 $e$，在 $m$ 条有序且互异的候选键 $f_i\ne e$ 上求和。[单磁腿的有向桥链界 (2)](ordered-pivotal-contact.md)分别上盖两色概率，端腿各付 $C h$。两条磁腿可用不同次序经过这些键。对每一对次序，先在整组 $f_1,\ldots,f_m$ 的求和上用 Cauchy–Schwarz；两因子的平方各沿其自己的链从两端求和到固定的 $e$。每一步的核是键间二点和的平方，其行和 $\le C B$。在所有次序和方向上累加，得到

$$
E\!\left[\mathbf1_{\{e\in P_1\cap P_2\}}(X-1)_{\underline m}\right]
 \le C h^2[(m+1)!]^2(C B)^m .
$$

下降阶乘仅在指示函数非零时读取，$X-1<m$ 时为零。$X\ge2m$ 时 $X^m\le2^m(X-1)_{\underline m}$；其余情况用 $(2m)^m$。单桥上界给 $S\le C A_R^2$，全盒求和遂给 $E X^{m+1}\le C A_R^2(C_1 m^2 B)^m$，$m\ge1$。在按 $X/S$ 抽样的概率律下取 $m$ 次根，选 $m=\max(1,\lceil\log_+(A_R^2/S)\rceil)$ 得条件加权均值 $EX^2/S\le C B[1+\log_+(A_R^2/S)]^2$，即 (3)。

## 在同一对形状上有无条件下界

若两份磁腿独立使用相同的 $A,B$ 形状，它们的端点仍各自独立移动。由[全盒的桥数下界](critical-bridge-mass.md)及 $|E(\Gamma)|\asymp R^3$，

$$
S=\sum_e(\nu_e^{AB})^2
\ge\frac{(E|P_1|)^2}{|E(\Gamma)|}
\ge c\frac{A_R^2}{B^2},\qquad
\mathbb P(X>0)\ge \frac{c A_R^2}{B^3(1+\log B)^2}. \tag{4}
$$

这给重复形状的原混合累积量 $-\kappa(M_A,M_B,M_A,M_B)$ 一个全由共用奇边支付的下界。它可用两个平方磁化块的 Wick 减除延迟响应读取，取自同一切片的四次矩有界且跨层距离为 $R$；正谱支撑及长时二次聚类的证明与[四盘谱公式](separated-retarded-bound.md)相同。若这种共桥概率在无界 SQ 子列保有常数，则尖锐层高斯传递排除高斯极限，继而[四区分离判据](one-spin-commutator.md)提供固定分离探针。当两份磁腿的外源本来就两两分离时，适用的是 (1)–(3)，(4) 中的平方下界用到了源形状相同。
