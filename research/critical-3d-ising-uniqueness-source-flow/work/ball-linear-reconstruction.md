# 用球外全部格点作线性预测

固定三维最近邻临界零场无限自由态，一枚固定开球 $A$，以及任意预先选定的 $0\ne f\in C_c^\infty(A)$，$f\ge0$。令 $X_R(f)=b_R\sum_x f(x/R)\sigma_x$，$A_R=RA\cap\mathbb Z^3$。给定球外全部格自旋时，$X_R(f)$ 的条件均值 $M_R$ 只由贴着球的一层外部自旋决定。定义
$$
 e_R=\inf_{a}\ E\left|M_R-\sum_{x\notin A_R}a_x\sigma_x\right|^2 .
$$
所有有限支撑实系数都参加下确界，容许逐宽改变位置、网格频率和系数。**若沿 $R_j\to\infty$ 有 $e_{R_j}\to0$，则这整列的体场与全部固定混合矩均趋于参考窗方差为一的无质量高斯自由场。** 只须测这一枚正窗。结论容许此前未知的非高斯场作为候选聚点。

这个误差也可用两份磁化读数测量。固定同一层边界自旋，按其真实条件律独立抽取两份球内构形，读数记为 $Y_1,Y_2$。全期望给 $E(Y_1-Y_2)^2/2=E\operatorname{Var}(X_R(f)\mid\sigma_{A_R^c})$。因此 $e_R$ 等于球外最优线性预测 $X_R(f)$ 的均方误差减去这个双副本读数。

在共同讨论的端点 $p_*=3/2$，存在 $c,\eta>0$，对每个充分大的 $N$ 有
$$
 \#\{j\le N: j\ge1,\ e_{2^j}\ge c\}\ \ge\ \eta N .                 \tag{1}
$$
这给出了最近邻模型在该分支必须保留的非线性边界信息。有关所有球外连续场的非线性函数在高斯切线上的误差，见[两球的外部条件磁化](exterior-source-residual.md)。

## 格点外部线性投影的极限

沿任一场律收敛列取体场 $X$，其协方差乘子为 $S(k)=g(|k|^2)$。记 $P_{A,R}$ 为到球外全部格自旋的闭线性张成的正交投影，$P_A$ 为到 $X(h)$、$h\in C_c^\infty(\mathbb R^3\setminus\bar A)$ 的闭线性张成的投影。以下投影收敛只依赖二点函数，
$$
 \|(I-P_{A,R})X_R(f)\|_2^2\longrightarrow \|(I-P_A)X(f)\|_2^2.       \tag{2}
$$
格点源 $v$ 的 Fourier 变换取 $\widehat v_R(k)=R^{-3}\sum_x v_x e^{-ikx/R}$，积分测度为 $d^3k/(2\pi)^3$，格频域为 $B_R=[-\pi R,\pi R]^3$。令 $S_R(k)=b_R^2 R^3\widehat G(k/R)$。已有原格谱比较与切线谱收敛给出
$$
 S_R(k)\longrightarrow S(k)\quad (\text{几乎处处 }k),\qquad
 S_R(k)^{-1}\le C(1+|k|^2),\qquad
 \sup_{B_R\cap\{|k|\ge\delta\}} S_R(k)\le C_\delta\quad(\delta>0).
$$
在小格动量用 $\widehat G(p)\asymp\chi_{1/|p|}$、$\chi_R/\chi_r\le C(R/r)^2$ 与 $b_R^2R^3\asymp1/\chi_R$。离开格动量原点，用红外上界及 $\widehat G(p)\ge c$。后一界可直接验证：给定奇子格，偶子格自旋条件独立，每站条件方差有一致正下界；交换两色，再取两个下界的平均即得。[原格谱乘子及其逐点极限](signed-half-space-response.md) · [原格动量比较](relative-momentum-profile.md)

写 $q_R(v)=\int_{B_R}|\widehat v_R|^2/S_R$，$q(v)=\int |\widehat v|^2/S$。在协方差 Hilbert 空间用对偶变分式，(2) 左侧精确等于
$$
 \sup_{v:\,\mathrm{supp}\,v\subset A_R}
 \left\{2R^{-3}\sum_x f(x/R)v_x-q_R(v)\right\}.                    \tag{3}
$$
确实，与每个球外单自旋正交的向量，其协方差势 $v$ 在球外为零；其范数平方即逆谱乘子的能量 $q_R(v)$。反过来，有限支撑的这些 $v$ 借助 $1/S_R$ 均有 Hilbert 空间代表。连续侧同样在 $\mathrm{supp}\,v\subset\bar A$ 上取上确界。这里无零动量原子，$S$ 在零附近可积、高频有界，所以有限能量势的低频部分 Fourier 可积、高频部分平方可积，紧支撑势属于 $L^2$。

固定球上 $q_R(v)\ge c_A R^{-3}\sum |v_x|^2$。事实上，格 Fourier 级数在 $|k|<\delta$ 的平方积分至多是其总平方积分的 $C_A\delta^3$ 倍，由有限支撑和 Cauchy–Schwarz 即得。取小 $\delta$，在补集用 $S_R\le C_\delta$。对 (3) 的近极大元逐格作分片常数延拓，于是它们在固定有界集上 $L^2$ 有界。任取弱聚点 $v$，有 $\mathrm{supp}\,v\subset\bar A$。各固定 $k$ 的格 Fourier 值趋于 $\widehat v(k)$，因为格胞平均指数与胞心指数之差为 $O_k(R^{-1})$。Fatou 引理给 $q(v)\le\liminf q_R(v_R)$，它与线性项收敛给 (3) 的上极限。

反向取 $v\in C_c^\infty(A)$ 作格点采样。Poisson 求和给 $B_R$ 内任意阶的统一 Fourier 衰减，再用 $1/S_R\le C(1+|k|^2)$ 得 $q_R(v_R)\to q(v)$。这些测试在球支撑的能量空间稠密。具体地，将 $v$ 向球心稍微收缩，再于球内磨光。收缩对能量范数一致有界且强连续，因为 $1/g(\lambda)$ 是完全 Bernstein 函数，$1/g(c\lambda)\le \max(1,c)/g(\lambda)$；先对频域光滑紧支函数验证连续性即可。磨光由 Fourier 有界乘子和支配收敛得到。这个论证亦包含位于极限球面上的线性迹观测。于是 (2) 成立。

特别地，选一列固定球外测试 $h_n$ 逼近 $P_AX(f)$。按有限宽投影的勾股公式，从 (2) 得
$$
 \lim_{n\to\infty}\limsup_{j\to\infty}
 \|P_{A,R_j}X_{R_j}(f)-X_{R_j}(h_n)\|_2^2=0 .                     \tag{4}
$$
这一步使逐宽任意选取的格点线性估计也受连续谱约束。

## 一个正窗怎样选择单质量谱

取不交的镜像球 $B$ 与镜像窗 $f_B$，格上可绕最近的格反射面精确反射 $A_R$；边界偏移 $O(R^{-1})$ 不影响上节的紧支撑与能量逼近。记 $M_{A,R},M_{B,R}$ 为两个原格条件均值。它们都由两球之外的一层格点决定，最近邻条件独立给
$$
 E M_{A,R}M_{B,R}=E X_R(f)X_R(f_B)
$$
（镜像窗在格上同步取整）。若 $e_R\to0$，在两端均可用各自的最优线性投影替换条件均值，因为 $P_{A,R}M_{A,R}=P_{A,R}X_R(f)$，且镜像误差相同。用 (4) 传递两个投影的内积，就有
$$
 E X(f)X(f_B)=E[P_AX(f)\,P_BX(f_B)].                              \tag{5}
$$

设 $Q$ 的乘子为 $1/S$，$u_A=Q_A^{-1}f$、$u_B=Q_B^{-1}f_B$ 是单球支撑的零延拓势。它们对应于两个线性投影的残差。由于对端窗位于球外，各残差与对端窗正交，故 (5) 的左侧减右侧等于 $-\langle u_A,Q u_B\rangle$。由 Stieltjes 谱倒数的表示，两球间 $-Q$ 的核是正 Yukawa 核的混合，当且仅当 $1/g$ 为仿射时混合测度为零。单球逆保正，故对所选正窗，两势均非负非零。若混合测度非零，该积分严格为正。这些计算只在二阶 Hilbert 空间使用，[核的表示与保正性](exterior-source-residual.md)给出详细公式。于是 (5) 强制 $1/g(\lambda)=a+b\lambda$。原场无接触项且质量谱触及零（见[平面分隔的尺度下界](separator-scale-rigidity.md)），故 $b>0$、$a=0$。原格的库仑协方差刚性将整份场律选为无质量高斯自由场，参考窗固定其系数。对每个聚点用同一结论，再用场紧性与矩的一致可积性即得开头的整列结论。[库仑协方差刚性](relative-momentum-profile.md) · [场与矩的紧性](../input/foundation.md)

## 端点上的尺度比例

令 $V(R)=b_R^{-2}\asymp R^3\chi_R$，$a_j=\log_2[V(2^{j+1})/V(2^j)]$。参考窗非负且径向非增，故 $a_j\ge0$。当 $p_*=3/2$，由轴值与磁化率比较有 $\limsup \log\chi_R/\log R=3/2$，故每个充分长的二幂前缀中 $a_j$ 的平均至多 $9/2+o(1)$。于是其中有一致正比例的 $a_j\le19/4$。在这些宽度上 $e_{2^j}$ 有最终统一正下界，否则取误差趋零的子列，由上述定理它趋于库仑场。该场满足 $E X(\psi(\cdot/2))^2=2^5$（$\psi$ 为规范参考窗），而每个所选宽度的相应方差是 $2^{a_j}\le 2^{19/4}$，矛盾。这证明 (1)。端点本身以及全实宽场律唯一性仍待判定。[轴值与磁化率指数](shell-order-threshold.md) · [参考方差的伸缩](signed-half-space-response.md)
