# 磁场中的单色骨架与临界长度

取三维最近邻铁磁 Ising 模型，直边的检查次序固定。记零场二点函数为
$G$，$Q_k=[-k,k]^3\cap\mathbb Z^3$。本文的长度计数只属于一个有源流的有序骨架。所有计数和概率先在有限自由图上定义。

## 从零场源到磁场源

设 $a$ 是根，$S$ 是加同一正场 $h$ 的点集，$u=\sum_{z\in S}G(a,z)$。
先以 $G(a,z)/u$ 选 $z\in S$，再抽取零场 $a,z$ 有源流，按固定次序取骨架 $\gamma$，首次到 $z$ 即停。
用 $P_*$ 记这个联合律，$V$ 是骨架点集，$N=|V|$。当 $z=a$ 时取空边径和 $V=\{a\}$。

把场写为连到虚点 $g$ 的边；每次到新点先查该点的虚边，再按原次序查物理边。每条 $a,g$ 骨架剥去最后的虚边便给出一条上述 $a,z$ 骨架：若此前已经访问过 $z$，其虚边已查为偶，不能用来结束。反之每个这样的物理前缀恰有一个以 $zg$ 结束的延伸。以 $H_\gamma$ 表示从原图 $H$ 删去前缀查过的物理边。定义
$$
 I_H(S)=\frac{\langle\exp(h\sum_{x\in S}\sigma_x)\rangle_{H,0}}
 {(\cosh h)^{|S|}},\qquad
 W_h(\gamma)=\frac{I_{H_\gamma}(S\setminus V)}{I_H(S)}.
$$
奇偶展开中，已查边只留下各自规定的奇偶性，剩余未查边的权重为偶子图配分函数。故加虚边前后的骨架权重之比恰为
$\tanh(h) W_h(\gamma)$。将 $I$ 展为偶自旋矩的正系数和，GKS 给出 $0<W_h\le1$。于是
$$
 E_*W_h=\frac{m_a(h1_S)}{u\tanh h},\qquad
 \frac{dP^{ag}_{\rm prefix}}{dP_{*,\rm path}}
 =\frac{W_h}{E_*W_h}.                                      \tag{1}
$$
这里比较的是路径分布。构造同时给出均匀场和有限支撑场的表示。

令 $v=\max(1,\sup_i\sum_{x\in S}G_H(i,x))$。对 $\beta\le\beta_c$ 和最近邻自由子图，
$$
 -\log W_h(\gamma)\le C h^2 v^2 N.                          \tag{2}
$$
事实上，先在 $V\cap S$ 关场。相对零场的对数配分函数损失至多 $h^2vN$，因为全过程中各点磁化不超过 $hv$（GHS 的零场切线界和 GKS）。再依次移去物理边。每条耦合 $J_{ij}$ 的导数是有场与零场的 $\langle\sigma_i\sigma_j\rangle$ 之差；GHS 给出截断二点函数随正场下降，故此差至多 $m_i m_j\le h^2v^2$。每个访问点至多检查六条物理边，且 $\log\cosh h$ 的归一化只改善此界。特别地，$u>0$ 时取 $h_L=(v\sqrt L)^{-1}$ 即得
$$
 P_*(N\le L)\le C\frac{m_a(h_L1_S)}{u h_L}\qquad (L\ge1).  \tag{3}
$$

另一方向用有序骨架的首次到点分解和两段上界：
$$
 P_*(x\in V)\le G(a,x)\,\frac{\sum_{z\in S}G(x,z)}{u}.      \tag{4}
$$
第一段在首次到 $x$ 截断，后段在已查边删除的图上求和，GKS 将后段以原图 $G(x,z)$ 控制。骨架基本公式见 [Aizenman–Duminil-Copin, §4.2](https://arxiv.org/html/1912.07973v4#S4.SS2)。

## 原临界晶格上的长度指数

假设本单元的裸分支 $p_*=3/2$。写 $u_k=\sum_{Q_k}G_c(0,z)=k^{3/2+o(1)}$，用已有壳层界 $G_c(0,x)\le |x|_\infty^{-3/2+o(1)}$ 和临界状态方程 $m_c(h)/h\le h^{-2/3+o(1)}$（见 [critical-zero-density.md](critical-zero-density.md)）。对**无限临界晶格**上的有源流，取 $S=Q_k,a=0$。则
$$
 \frac{\log N}{\log k}\ \xrightarrow{\ P_*\ }\ \frac32.       \tag{5}
$$
确有 $v\le k^{3/2+o(1)}$：在距盒中心 $2k$ 以内以 $u_{3k}$ 控制各行，其余以 $Ck^3\sup_{|x|\ge k}G_c(0,x)$ 控制。式 (3) 中使用 $h_L=(v\sqrt L)^{-1}$ 和 $u=u_k$。有限支撑场的磁化由均匀临界场上界。取 $L=k^{3/2-\epsilon}$，得到
$$
 P_*(N\le L)\le k^{-\epsilon/3+o(1)}\quad (0<\epsilon<3/2).
$$

上界须处理走出端点盒再返回的骨架。设 $R=k^2$，$v_k(x)=\sum_{z\in Q_k}G_c(x,z)$。由 (4)，
在 $Q_{2k}$ 内的期望点数至多 $k^{3/2+o(1)}$；在 $2k<|x|_\infty\le R$ 内用
$v_k(x)\le k^3 |x|_\infty^{-3/2+o(1)}$，逐倍壳层求和仍至多 $k^{3/2+o(1)}$（仅有 $O(\log k)$ 个壳层）。在 $\partial Q_R$ 上单独求和则给出
$$
 P_*(V\not\subset Q_R)\le
 \sum_{x\in\partial Q_R}G_c(0,x)v_k(x)/u_k
 \le k^{3/2+o(1)}R^{-1+o(1)}=k^{-1/2+o(1)}.
$$
Markov 不等式即给出上尾。以上有限自由图界可先把母盒送至无穷；固定 $k$ 时同一边界估计随 $R\to\infty$ 趋零，保证物理骨架紧。骨架不重用边，故边数加一与点数相差至多常数倍；二者同具 (5) 的指数。端点也满足 $\log(1+|z|_\infty)/\log k\to1$ 依概率收敛，因为内盒的权重正是两个 $u$ 的比。

## 高温侧和磁场交叉

令 $\beta\uparrow\beta_c$，$r=\lceil\xi_{\exp}\rceil$，$\chi=\sum_xG_\beta(0,x)$，$B=1+\sum_xG_\beta(0,x)^2$。取 $S$ 为全点集，$u=v=\chi$，先对每个次临界温度取无限体积极限。(4) 给出 $E_*N\le\chi$，控制了前缀的紧性。[first-turn.md](first-turn.md) 的状态方程上界 $m_\beta(h)/h\le CBh^{-2/3}$ 与 (3) 给出
$$
 P_*(N\le L)\le C B(L/\chi)^{1/3},\qquad E_*N\le\chi.        \tag{6}
$$
因此在 $\chi=r^{3/2+o(1)}, B=r^{o(1)}$ 的裸分支上，$\log N/\log r\to3/2$ 依概率收敛。实际正场虚源流的一段物理骨架也具有此结论，只需沿该序列 $m_\beta(h)/(h\chi)\ge c>0$。这是 (1) 对任意路径坏事件的常数倍支配。特别包括固定倍数的 [quartic-field.md](quartic-field.md) 场窗中满足该响应界的场。

## 保持有限响应比例时的原流局域极限

在同一高温序列或一般 $\chi\to\infty$ 的次临界序列上，设 $m_\beta(h)/(h\chi)\ge c>0$。那么删去虚边后的**整个** $a,g$ 有源流在局域拓扑收敛到零场单源 IIC。这里用 [thermal-transport.md](thermal-transport.md) 中的零场加权端点极限和 Panis 的单源 IIC 混合性；论证并不假设响应比例趋向一。

给定物理前缀，已查物理边上的流重数分别为带指定奇偶性的独立 Poisson 权重。未查边是删边图上的无源流；场模型只在 $S\setminus V$ 有虚边。对于固定有限物理边集 $E$，这两种无源流在 $E$ 的全变差距离为 $o_E(1)$，且对所有删边图、场支撑一致。事实上，对未查边集合 $E'\subset E$ 的给定重数 $n$，其概率是
$$
 \left(\prod_{ij\in E'} J_{ij}^{n_{ij}}/n_{ij}!\right)
 \left\langle e^{-\sum_{ij\in E'} J_{ij}\sigma_i\sigma_j}\right\rangle_{H',\bm h}
 \left\langle\sigma_{\partial n}\right\rangle_{H'\setminus E',\bm h}
$$
（$H'$ 为未查图）。自旋单调耦合下，开场造成的任一固定点自旋翻转概率至多 $m_c(h)/2$，对两个期望均一致适用，且可按阶乘上界对 $n$ 求和。由 $h\chi\le1/c$ 得 $h\to0$。因此 (1) 给出任何局域极限 $\nu\le c^{-1}\mu_{\rm IIC}^{a\infty}$；常数独立于柱事件，故支配扩及全体可测事件。

两者满足相同的零场物理流 DLR 核：给定有限边集外重数，其内重数是带边界奇偶约束的 Poisson 权重，物理源为 $a$。取极限时只需排除有限顶点上非零的虚边，其概率由
$E^{ag} n_{xg}=h\langle\sigma_a\sigma_x\rangle_{\beta,h}/m_\beta(h)\le1/(c\chi)$
控制。对有限边集内外的柱函数验证条件期望等式时只有有限种相邻边的奇偶模式，故该核关系传到极限。两个满足同一核且绝对连续的测度，其密度对每个有限边集的外部均可测；由逆向鞅收敛为尾可测。单源 IIC 的尾平凡性遂给出 $\nu=\mu_{\rm IIC}^{a\infty}$。混合性见 [Panis, Theorem 2.5](https://arxiv.org/abs/2406.15243)。

同一结论也适用于**恰在临界温度**的局域场 $h1_{Q_k}$，只要 $h>0$ 且 $h^2 |Q_k| u_{2k}\le C$。事实上写 $M=\sum_{Q_k}\sigma_x$。GKS 给出 $\langle\sigma_a\sinh(hM)\rangle\ge h u_k$，GHS 给出 $\langle\cosh(hM)\rangle\le\exp(h^2 |Q_k|u_{2k}/2)$，故 $m_a(h1_{Q_k})/(h u_k)$ 一致有正下界。零场加权端点逃向无穷，Panis 的远端点极限给出同一单源 IIC；(1)、局域无源流比较及尾平凡性的证明逐项适用。此探针允许缩放场变量保持非零常数。
