# 用普通磁化二点相关下界两份真空的集合接通率

取任意有限自由零场 Ising 铁磁图 $D$。在两组点 $U,V$ 上放非零非负磁化源 $X=\sum_i x_i\sigma_i,\ Y=\sum_j y_j\sigma_j$。记 $q_D(U,V)$ 为两份独立无源整数电流的完整并图将两组点接通的概率，允许零长度连接。则

$$
\boxed{\displaystyle
q_D(U,V)\ge
\frac1{35}\,\frac{\langle X Y\rangle_D^2}
{\langle X^2\rangle_D\langle Y^2\rangle_D}.} \tag{1}
$$

常数与温度、体积、点数和系数无关。两组都是单点时精确答案为 $G_D(i,j)^2$。式 (1) 对整组磁化作方差归一，能保留多处弱接入的共同贡献。特别地，可在[实际两条原生磁腿的穿孔余图](native-exterior-contact.md)中，观察记录后选择 $X,Y$。如果实际余图中这两枚磁化的相关系数有常数下界，该记录就支付常数阶的原四区条件接通率。

## 同一真空分量里的四个标记

先证逐点界。把 $x,y,z,w$ 作为四个形式标记，允许物理位置相同。令 $\mathfrak C$ 为这四个标记的三种无向 Hamilton 圈，$G=G_D$。有

$$
\mathbb P_D^{0,0}(x,y,z,w\text{ 在同一分量})
\le \frac{34}{3}\sum_{\gamma\in\mathfrak C}\prod_{ij\in\gamma}G(i,j). \tag{2}
$$

对 $x$ 的双真空根分量 $K$，写 $\phi_K(h)=\log[Z_{D\setminus K}(h)/Z_D(h)]-\log[Z_{D\setminus K}(0)/Z_D(0)]$，删掉的外场坐标在余图中忽略。两色电流的有限图带场分量恒等式给

$$
\operatorname{Cov}_h(\sigma_x,\sigma_x)=E_{0,0}\exp(2\phi_K(h)).
$$

这是将带场协方差按避开 ghost 的根分量逐个求和；在源标签重复时真空根仍被标记。[带任意实外场的有限图恒等式 (6)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md)

记 $\mathcal U_{2j}=(-1)^{j-1}\kappa_{2j,0}$。在零外场，$\phi_K$ 的奇阶导数为零，$(-1)^j\partial^{2j}\phi_K$ 是全图 $\mathcal U_{2j}$ 与零延拓的余图 $\mathcal U_{2j}$ 之差，逐标记非负。用到的外部定理是有限铁磁 Ising 有符号 Ursell 函数随耦合的单调性，含重复标记。在被删标记处，单个有符号 Ursell 的非负性也由从零耦合积分及单个自旋的符号得到。尤其 $-\partial_i^2\phi_K(0)=\mathbf1_{\{i\in K\}}$。[Camia–Jiang–Newman，定理 1](https://arxiv.org/abs/2207.12247) · [原作者的证明勘误](https://arxiv.org/abs/2611.09151)

对上式施加 $-\partial_y^2\partial_z^2\partial_w^2$ 并取零外场。右边的指数求导按标记划分后各项非负，只保留三个指定同标记二阶导数的乘积，便有

$$
8\,\mathbb P_D^{0,0}(y,z,w\in K)
\le \mathcal U_8(x,x,y,y,z,z,w,w). \tag{3}
$$

下一步保留三个内部变量的次序。对任一有符号 Ursell 因子的两个标记槽 $a,b$，其余槽集合为 $L$，有

$$
\mathcal U(a,b,L)\le
\sum_{\substack{I\subset L\\ |I|\ {\rm odd}}}
\mathcal U(a,I)\mathcal U(b,L\setminus I) .
$$

此式由 $\partial_{J_{ab}}\mathcal U(L)\ge0$ 和 $\partial_{J_{ab}}\log Z=(\log Z)_{ab}+(\log Z)_a(\log Z)_b$ 求导得到。耦合不存在时从零取右导数；相同物理点用 $\sigma_a^2=1$，给同样的等式。这里只需至六阶的耦合单调性。[有标记槽的分拆式 OM9–OM13](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-all-occupation-moments.md)

把两个 $x$ 作为不同的形式端点，把每对 $y,z,w$ 形式槽分别接到一个度二变量。起初只有 (3) 中的一个八阶因子。在当前连通关联图上取一条端点到端点的 Euler 路，一个度数至少四的因子会被多次访问。取某次离开它和下一次回到它的两个槽为 $a,b$，二者在该因子之外已由路段相连。上述分拆把两槽放入不同子因子，每一项的图仍连通。反复到所有因子度数为二，必得到两个形式端点之间的一条链，三个内部变量各经过一次。由于端点的物理位置相同，每个末项都是 (2) 中的一项圈乘积。这一步在固定的物理点上进行，还未求和。

单个二、四、六、八阶因子完全分拆的项数依次为 $1,2,16,272$，用上式按奇数子集的大小递推。例如末次系数为 $6\cdot16+20\cdot2^2+6\cdot16=272$。将三个内部变量的六种重标记取平均，每个末项均匀分摊到三种无向圈。由 (3) 得 (2)。这也说明为何仅以四自旋矩的平方上盖同簇事件会多收一项完全在两组内部配对的费用。

## 把同簇矩转为磁化相关系数

令 $F_i=\sum_{r\in U}G(i,r)x_r$，$L_j=\sum_{s\in V}G(j,s)y_s$，仅在正系数处取 $a_i=x_i/F_i,\ b_j=y_j/L_j$。记

$$
A=\operatorname{diag}(\sqrt a)G_{UU}\operatorname{diag}(\sqrt a),\quad
B=\operatorname{diag}(\sqrt b)G_{VV}\operatorname{diag}(\sqrt b),\quad
C=\operatorname{diag}(\sqrt a)G_{UV}\operatorname{diag}(\sqrt b).
$$

$A$ 的正向量 $(\sqrt{x_i F_i})$ 是本征值一的向量，$B$ 同理；由带权行和界 $\|A\|_{\rm op}=\|B\|_{\rm op}=1$。取 $T=\sum_{i,j}a_i b_j\mathbf1_{\{i\leftrightarrow j\}}$，$M=ET=\operatorname{tr}(CC^{\mathsf T})$。Cauchy–Schwarz 给

$$
M\ge\frac{(\sum_{i,j}x_iG(i,j)y_j)^2}
{(\sum_i x_i F_i)(\sum_j y_j L_j)}=:\rho^2 .
$$

算 $ET^2$ 时，若两对点各自连接且处于不同分量，先抽第一对首点的全部真空分量，余图仍是两份自由真空。GKS 使第二对的余图连接概率至多为全图二点平方。故不同分量的贡献至多 $M^2$。四点同簇使用 (2)；两组交替的圈求和为 $\operatorname{tr}[(CC^{\mathsf T})^2]\le M^2$，其余两圈分别为 $\operatorname{tr}(ACBC^{\mathsf T})\le M$。这包括选中的点重复出现的情形。因此

$$
ET^2\le (1+34/3)M^2+(68/3)M .
$$

$M=0$ 时 (1) 平凡；其余情形用 $\mathbb P(T>0)\ge M^2/ET^2$、$M\ge\rho^2$ 及 $\rho^2\le1$ 得 (1)。整个证明只在同一物理自由图里使用无源电流，集合及系数均可先确定。

对于[临界局部近遇式 (3)](critical-near-contact.md)构造的 $a,b$ 源，余图交叉二点至少 $G_Q(x,y)$。两个自方差各至多 $C(1+s)^3$，用的是同一个红外行和与平方和上界。结合 (1)、自由盒点到面下界及[真实边界接入](native-boundary-completion.md)，逐记录结论进一步成为

$$
p(S_1,S_2)\ge c(1+s)^{-10}. \tag{4}
$$

若只掌握两份原生分量在宏观上靠近，(4) 仍可趋零。要从 (1) 得到非高斯子列，还需在实际余图与实际原生记录概率上支付一个尺度一致的磁化角度，或以多个空间近遇累加出同样的下界。
