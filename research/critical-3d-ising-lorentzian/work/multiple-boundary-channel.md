# 同时累加穿孔余图的多个弱接入

固定两份不交的原生磁腿，取[实际穿孔自由图及独立接入点](thinned-magnetic-boundary.md) $D,U',V'$。以下允许任意有限自由零场铁磁图及任意独立保留率 $0<\pi_i,\eta_j\le1$。同一顶点在两组中出现时也各自独立保留。记 $G=G_D$，给 $U,V$ 各取非负对角权 $P=\operatorname{diag}(a_i),Q=\operatorname{diag}(b_j)$。定义

$$
\begin{aligned}
A&=P^{1/2}\big[G_{UU}+\operatorname{diag}(\pi^{-1}-1)\big]P^{1/2},\\
B&=Q^{1/2}\big[G_{VV}+\operatorname{diag}(\eta^{-1}-1)\big]Q^{1/2},\\
C&=P^{1/2}G_{UV}Q^{1/2},\qquad M=\operatorname{tr}(CC^{\mathsf T})=\sum_{ij} a_i b_jG(i,j)^2 .
\end{aligned}
$$

当 $M>0$，有

$$
E q_D(U',V')\ \ge\ \frac{3M}{37M+68\|A\|_{\rm op}\|B\|_{\rm op}}. \tag{1}
$$

因此只要实际原生记录以正概率给出 $M/(\|A\|_{\rm op}\|B\|_{\rm op})$ 的常数下界，该部分就足以支付[固定四盘的原延迟响应](separated-retarded-bound.md)。权重可以依两条原生磁腿及其穿孔图选取。在实际外邻点上，每条接入边的独立成功率是 $\tanh^2\beta$，一个点的保留率由对应原键数确定。

## 三个真空标记与重复计数

对完整双真空并图的根簇 $K_i$，有

$$
\mathbb P(j,k\in K_i)\le 4G(i,j)G(j,k)G(k,i). \tag{2}
$$

对[根分量带场恒等式及有符号 Ursell 分拆](vacuum-magnetic-angle.md)只取 $\partial_j^2\partial_k^2$。零场右端保留指定的两个二阶因子即给 $4\mathbb P(j,k\in K_i)\le\mathcal U_6(i,i,j,j,k,k)$。六个标记槽的连通链分拆给 $4\cdot2+4\cdot2=16$ 项，全是同一个三角乘积。两个形式标记重合时同样成立，也可直接用 $\mathbb P(i\leftrightarrow j)=G(i,j)^2$。

设 $\xi_i,\zeta_j$ 为两组独立保留指示，取

$$
T=\sum_{ij}a_i b_j\,\xi_i\zeta_j(\pi_i\eta_j)^{-1}
                     \mathbf1_{\{i\leftrightarrow j\}}.
$$

$ET=M$，且 $T>0$ 必有连接。对两个标记点对 $(i,j),(k,l)$，独立稀疏化给二阶矩多乘
$(1+\mathbf1_{i=k}(\pi_i^{-1}-1))(1+\mathbf1_{j=l}(\eta_j^{-1}-1))$。写 $A=A_0+D_a,B=B_0+D_b$，其中 $D_a,D_b$ 是由稀疏化新增的对角项。在没有这两个新增因子的常数项中，以[四标记同簇圈估计](vacuum-magnetic-angle.md)从上控制，得 $(37/3)M^2+(68/3)\operatorname{tr}(A_0CB_0C^{\mathsf T})$，这里无须预先归一化权重。

仅重复左点的附加项中，两个连接必同簇，(2) 给 $4\operatorname{tr}(D_a CB_0 C^{\mathsf T})$。仅重复右点得到 $4\operatorname{tr}(A_0 CD_b C^{\mathsf T})$；两点都重复时由精确的二点平方得到 $\operatorname{tr}(D_a CD_b C^{\mathsf T})$。这些迹逐项非负，三个系数都至多 $68/3$。因而

$$
ET^2\le (37/3)M^2+(68/3)\operatorname{tr}(ACBC^{\mathsf T})
\le (37/3)M^2+(68/3)\|A\|_{\rm op}\|B\|_{\rm op}M.
$$

二阶矩不等式即证 (1)。例如可取 $a_i=[\pi_i^{-1}+\sum_{k\in U,k\ne i}G(i,k)]^{-1}$；相应 $A$ 的算子范数为一，由正向量的带权行和恒等式得出。用任何确定性逐项上包络替换行和中的非对角二点仍给 $\|A\|_{\rm op}\le1$，$B$ 同理。计算 $M$ 时，两份独立普通 FK 分割的簇编号对相同的两个点贡献 $a_i b_j$，在固定权重下其均值恰是 $M$。

## 弱接入可以各自趋零

在 $N$ 个互不相连的单键图，两边分别取每条键的一个端点，磁化二点为 $G_{UV}=g I_N$，$0<g<1$。以固定 $\pi,\eta$ 稀疏化两组点，取 $a_i=\pi,b_j=\eta$，有 $\|A\|_{\rm op}=\|B\|_{\rm op}=1$、$M=N\pi\eta g^2$。精确接通概率是 $1-(1-\pi\eta g^2)^N$。任何一对线性磁化的稀疏化角度平方都至多 $\pi\eta g^2$，而 (1) 可以在 $g\downarrow0$ 且 $N\pi\eta g^2\ge1$ 时给常数。对真实立方格的关键输入是实际穿孔图中的平方二点之和以及两侧自相关的行和或算子范数。独立键的例子仅检验这些量所能辨别的机制。
