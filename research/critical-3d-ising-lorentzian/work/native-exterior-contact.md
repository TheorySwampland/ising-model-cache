# 在两条原生磁腿之间用余图电流接通

在同一有限自由盒 $H$ 的齐次耦合 $\beta>0$ 抽两份独立带源电流。可逐个固定端点，也可按两条磁腿的原权重抽端点。只暴露每色连接其两个标记的整个**奇边**分量，包括其顶点集 $S_i$ 和内部奇边。两者若相交，真正两色整数并图已经接通。记给定这两份记录后的真正接通概率为 $p(S_1,S_2)$，以下记号省略内部奇边。

若两集合的格图距离至少为 2，令

$$
D=H\setminus(S_1\cup S_2),\qquad
U=\{u\in D:u\sim S_1\},\qquad V=\{v\in D:v\sim S_2\}.
$$

在 $D$ 取两份独立无源电流，其完整并图中的集合接通概率记为 $q_D(U,V)$。令 $a_\beta=1-\operatorname{sech}\beta$，则逐记录有

$$
p(S_1,S_2)\ \ge\ a_\beta^2 q_D(U,V). \tag{1}
$$

若集合不相交而有 $k$ 条直接相邻键，则另有 $p(S_1,S_2)\ge1-(1-\tanh^2\beta)^k$。以上估计在精确临界同样适用。对[四枚固定分离圆盘](separated-retarded-bound.md)平均时，源权重及归一化均已保留，$(1)$ 的正下界可以直接支付无限态的 Wick 减除延迟响应。此处允许两条原生分量始终没有公共格点。

## 余图的源只落在两组指定边界

条件于红色原生奇边记录，$H\setminus S_1$ 上的红色整数电流恰为自由无源电流，离开 $S_1$ 的红边均为偶重数，各自按 $\beta^j/j!$ 在偶数上独立抽取。内部奇偶已经固定。此分解由源约束逐项求和，因为所有跨边的偶数单位不改变端点奇偶。蓝色在 $H\setminus S_2$ 有相同的独立分解。[原生分量的条件记录](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md)

在上述两份余图无源电流中，再条件于各自不属于 $E(D)$ 的边。红色在 $D$ 内所得源集 $A$ 完全位于 $V$，蓝色所得 $B$ 完全位于 $U$。给定这些外部记录，内部两色是通常的独立 $A,B$ 电流。对集合接通事件有

$$
\mathbb P_D^{A,B}(U\leftrightarrow V)
\ge \mathbb P_D^{0,B}(U\leftrightarrow V)
\ge q_D(U,V).
$$

第一步暴露与 $U$ 相交的全部并图分量。在回避 $V$ 的每份内部记录上，它们的顶点并集 $T$ 与 $A$ 分离；相对于无红源的同一记录，归一化质量只多出 $\langle\sigma_A\rangle_{D\setminus T}/\langle\sigma_A\rangle_D\le1$。不可行记录计零。第二步交换两色及 $U,V$ 使用同一论证。这里用到的源均来自已抽到的可行扇区。[Duminil-Copin–Lis–Qian，引理 3.3](https://arxiv.org/html/2107.12880#S3.SS2)

若内部已有 $U$ 至 $V$ 的路径，按固定顺序选取它的首末端点。从首端到 $S_1$ 选一条红色跨边，从末端到 $S_2$ 选一条蓝色跨边，两者各自仍以概率 $a_\beta$ 正占据，且互相独立。$U\cap V\ne\varnothing$ 时允许零长度内部路径。乘以两次连接概率得 (1)。反过来，距离至少为 2 时，任何真正接通路径都含有一段完全在 $D$ 中的 $U,V$ 路径。若 $q_{\rm mix}$ 是上述实际有源余图接通率对外部记录的平均，则 $a_\beta^2 q_{\rm mix}\le p(S_1,S_2)\le q_{\rm mix}$。距离为 1 时直接跨边的两色都被约束为偶，合并后正占据概率为 $1-\operatorname{sech}^2\beta=\tanh^2\beta$，给前述 $k$ 键式。

## 从一组近遇读余图接通

可看过两条原生分量后，在 $U\times V$ 选点对 $(u_i,v_i)$ 与非负权 $w_i$。设 $g_i=G_D(u_i,v_i)$、$m=\sum_iw_i g_i^2>0$。对真空并图中这些点对的连接指示作二阶矩，有

$$
q_D(U,V)\ge
\frac{m^2}{\displaystyle
\sum_i w_i^2g_i^2+3m^2+
3\sum_{i\ne j}w_iw_j
\left[G_D(u_i,u_j)^2G_D(v_i,v_j)^2+
G_D(u_i,v_j)^2G_D(v_i,u_j)^2\right]}. \tag{2}
$$

单点对连接概率恰为 $g_i^2$。两个连接同时发生则四个形式标记在每个簇中均为偶数个。交换给后一个事件概率为 $\langle\sigma_{u_i}\sigma_{v_i}\sigma_{u_j}\sigma_{v_j}\rangle_D^2$，重复标签作模二消去。用 Lebowitz 的三个配对上界及平方和不等式，得到 (2) 的非对角项。[交换与四点界](https://arxiv.org/html/1912.07973v4#S3)

例如取 $N$ 对单位权，$g_i\ge g_*>0$，不同对之间所有端点距离至少 $L$。在三维精确临界，红外界使交叉的四个核均 $\le C/(1+L)$。只要 $N g_*^2$ 与 $(1+L)g_*$ 均有正下界，(1)–(2) 就给尺度一致的条件接通率。这里 $g_*$ 必须在同一实际穿孔自由图里成立。若这样的两份原生记录在一条 SQ 子列有正概率，便能回答原问题。

另一种只标一个 $u\in U$ 的估计是 $q_D(U,V)\ge E_D[E_D(\sigma_u\mid\sigma_V)^2]$。向由 $\sigma_V$ 生成的线性空间投影，给出 $q_D(U,V)\ge(\sum_{v\in V}b_vG_D(u,v))^2/\sum_{v,w\in V}b_v b_wG_D(v,w)$，分母为正时适用。它保留同侧多个可接入顶点之间的相关性。[单根边界预测定理](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md)
