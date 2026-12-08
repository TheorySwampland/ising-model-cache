# 自由全空间临界单臂在每个半径选出远点 IIC

设 $\phi$ 为 $\mathbb Z^d$ 上最近邻、零外场、$q=2$ 的临界自由 FK 律，$d\ge3$，$B_R=[-R,R]^d\cap\mathbb Z^d$，$\partial B_R=\{x:|x|_\infty=R\}$。记 $\nu$ 为 Panis 的远点条件 IIC，$P_R=\{x:x_1=R\}$。对每个固定物理键窗 $K$，有
$$
 \phi(\omega_K\in\cdot\mid0\leftrightarrow P_R)\longrightarrow \nu_K,\qquad
 \phi(\omega_K\in\cdot\mid0\leftrightarrow\partial B_R)\longrightarrow \nu_K
 \quad\text{于全变差}.                                                       \tag{1}
$$
极限走过所有整数半径。写 $p_R=\phi(0\leftrightarrow P_R)$、$\pi_R=\phi(0\leftrightarrow\partial B_R)$，还有 $p_{R+1}/p_R\to1$ 与 $\pi_{R+1}/\pi_R\to1$。第二个局部极限正是 [Panis §1.4.1，公开问题 1，式 (1.25)](https://arxiv.org/html/2406.15243v2#S1.SS4.SSS1)。这里始终在自由全空间样本上以命中事件取条件，允许物理簇穿出盒后折返。证明先对单个坐标面取条件，再用相邻根点的同一条开边确定概率比。

## 首个命中的终端与剩余自由图

对远离原点的确定点集 $S=S_R$，令 $m(w)=\phi(w\leftrightarrow S)$。先在自由盒 $\Lambda$ 内把 $S\cap\Lambda$ 按与根点无关的固定顺序排列。到达候选点 $y$ 前，已逐个揭开排在它之前的点的**整个开簇**，包括这些簇通向剩余图的所有闭边。已揭开的点直接跳过。记 $h$ 为到达未删除候选 $y$ 时的历史，$\rho_y(dh)$ 为未经根点条件的历史权重，$D=D(h)$ 为剩余顶点的诱导子图。给定历史，$D$ 内是自由 FK 律 $\phi_D$。写 $g_D(w,y)=\phi_D(w\leftrightarrow y)$；任一端点已删除时定义为零。以下用 $\sum\rho$ 表示对 $y$ 求和、对相应历史积分。若 $F$ 是固定键窗的读数，则 $F_h$ 把历史中已揭开的键按原值填回。有限盒内恰有
$$
 m_\Lambda(w)=\sum\rho\,g_D(w,y),\qquad
 \phi_\Lambda(F;w\leftrightarrow S\cap\Lambda)
 =\sum\rho\,g_D(w,y)\phi_D(F_h\mid w\leftrightarrow y).                    \tag{2}
$$
每个命中样本只由根簇中序号最小的终端贡献一次。零质量项一律省略；$\sum\rho$ 本身无需归一化。

在 (2) 右侧，以 $g_D(w,y)/m_\Lambda(w)$ 给历史加权。若某个已删除的簇进入固定的 $B_L$，则存在不同于 $C(w)$ 的开簇同时碰到 $B_L$ 和 $S$。给定 $C(w)$（含其所有离簇闭边），命中与否已确定，其外是自由 FK 律，受 $\phi$ 支配。因此
$$
 \sum\rho\,g_D(w,y)\,\mathbf1_{\{B_L\not\subset D\}}
 \le m_\Lambda(w)\,|B_L|\,\pi_{\operatorname{dist}_\infty(B_L,S)}
 \qquad(B_L\subset\Lambda).                                                \tag{3}
$$
此界在各个根点同样成立。临界无无限簇给右侧相对误差在固定 $L$、目标趋远时趋零。[临界磁化的连续性](https://arxiv.org/abs/1311.1937)

对于固定 $a,b$ 和固定窗的任意 $|F|\le1$，$B_L\subset D$ 时，随着 $L\to\infty$ 一致有 $g_D(a,b)\to G(b-a)$ 及 $\phi_D(F\mid a\leftrightarrow b)\to\phi(F\mid a\leftrightarrow b)$，其中 $G(x)=\phi(0\leftrightarrow x)$。用 $\phi_{B_L}\preceq\phi_D\preceq\phi$ 的有序耦合，窗内出现不同键以及上下两端对 $a\leftrightarrow b$ 回答不同的概率均趋零。后一概率是 $G(b-a)-g_{B_L}(a,b)$，因为连接有有限开路见证。对全空间的 (2)–(3) 及以下估计，始终先固定 $R$ 和有限组缓冲点，后作 $\Lambda\uparrow\mathbb Z^d$。物理窗读数和各 $m_\Lambda(w)$ 经同样的单调耦合收敛；$S$ 无限也适用，因为命中有有限开路见证。这个次序允许只在有限图上使用换流。

## 两个根点权重与局部换源

把 (2) 中 $w=0$ 的条件律实现为混合：选历史的概率是 $\rho\,g_D(0,y)/m_\Lambda(0)$，随后在 $D$ 取源分别为 $0y,\varnothing$ 的独立流 $n_1,n_2$。在 $n_1$ 的支撑上独立按 $1-e^{-\beta_c}$ 添边，再填回历史，得到 (2) 的物理键配置。记 $I_u$ 为 $u$ 在总流根分量内的指标。令
$$
 J_u=\frac{m_\Lambda(0)}{m_\Lambda(u)}I_u .
$$
两点换源与按两种次序经过 $u,v$ 的链图上界给
$$
 \begin{aligned}
 E J_u
 &=\frac{\sum\rho\,g_D(0,u)g_D(u,y)}{m_\Lambda(u)},\\
 E J_u J_v
 &\le G(v-u)\left(G(u)\frac{m_\Lambda(0)}{m_\Lambda(u)}
                    +G(v)\frac{m_\Lambda(0)}{m_\Lambda(v)}\right).           \tag{4}
 \end{aligned}
$$
第一式来自 $P_D^{0y,\varnothing}(I_u)=g_D(0,u)g_D(u,y)/g_D(0,y)$。第二式例如次序 $0,u,v,y$ 的分子为三个剩余图两点函数之积，前两项上盖于全格值，末项对历史求和准确给 $m_\Lambda(v)$。若 $u=v$，直接用一阶式及 $G(0)=1$ 即可。按根 $u$ 使用 (3)，保留下来的图包含 $B_L$，故对每个固定 $u$，先耗尽自由盒再取 $R\to\infty$，有 $EJ_u\to G(u)$，这里及下文均可用按此次序的上下极限表述。[Aizenman–Duminil-Copin，附录 A 的 (A.10)–(A.11)](https://arxiv.org/pdf/1912.07973)

设 $K_0$ 为 $K$ 的端点集，$|F|\le1$ 只读 $K$。在候选 $y$ 与缓冲点 $u$ 间沿总流中避开 $K$ 的确定路径交换流副本。交换成功时 $n_1$ 的内窗不变，换后为 $0u,uy$ 的两份流。失败时换后的 $uy$ 源分量碰到某个 $z\in K_0$；添入独立无源流并用 (4) 的单点换源公式，上盖此概率。先积分窗内独立的 FK 添边，历史固定后所用读数只依赖剩余图中 $K$ 上的流。于是
$$
 \left|E[FJ_u]-
  \frac{\sum\rho\,g_D(u,y)g_D(0,u)\,\phi_D(F_h\mid0\leftrightarrow u)}
       {m_\Lambda(u)}\right|
 \le 2G(u)\sum_{z\in K_0}G(z-u)\frac{m_\Lambda(z)}{m_\Lambda(u)}.             \tag{5}
$$
具体地，交换后的失败权乘 $g_D(0,u)g_D(u,y)$ 至多
$\sum_z g_D(0,u)g_D(u,z)g_D(z,y)$，故即便某个剩余图上的命中概率很小也无需其倒数的统一界。此处用到的有限图局部交换详见[固定窗换源估计 (4)](ghost-root-selection.md)。按根 $u$ 的 (3) 和自由域夹逼，(5) 中主项对固定 $u$ 在两次极限中趋于 $G(u)\phi(F\mid0\leftrightarrow u)$。

下面用两类缓冲区 $\mathcal H$：已知对其中每个固定 $u$ 有
$\limsup_{R\to\infty}m(0)/m(u)\le1$；$\mathcal H$ 取全格或任何含原点的坐标半格。FK 正关联给 $m(0)\ge G(z)m(z)$，因为 $0\leftrightarrow z$ 与 $z\leftrightarrow S$ 同时发生即蕴含 $0\leftrightarrow S$。故在自由盒耗尽后，(5) 的相对误差上极限不超过
$$
        2\sum_{z\in K_0}G(z-u)/G(z),                                         \tag{6}
$$
随缓冲点远去一致趋零。这里 $G(x)\to0$ 也由 $G(x)\le\pi_{|x|_\infty}$ 得到。

## 临界质量上的二阶平均

先说明任一固定 $u$ 的 $G(v-u)/G(v)\to1$。在连接原点至 $u$ 的固定简单格路 $T$ 上置 $B_T=\prod_{e\in T}(2\omega_e/p_c-1)$，$p_c=1-e^{-2\beta_c}$。Edwards–Sokal 着色给 $\mathbb E(\sigma_0\sigma_v\mid\omega)=\mathbf1_{0\leftrightarrow v}$；给定自旋，路径乘积均值为 $\sigma_0\sigma_u$。故 $\phi(B_T\mid0\leftrightarrow v)=G(v-u)/G(v)$。Panis 的确定远端局部收敛给一个与 $v$ 趋远方向无关的极限。用 $u-v$ 代替 $v$ 使该比成为其倒数，正关联又将比夹在 $G(u)$ 与 $1/G(u)$ 之间，故极限为一。[Panis 定理 1.1 与命题 2.6](https://arxiv.org/html/2406.15243v2#S1.SS1)

写 $\chi(r)=\sum_{B_r}G(v)$。它在临界发散且至多为 $|B_r|$。固定 $l$，令 $H_j=\mathcal H\cap(B_{r_j}\setminus B_l)$，$a_j=\sum_{u\in H_j}G(u)$。由反射 $a_j\ge(\chi(r_j)-\chi(l))/2$。可以取任意大 $r_j$ 使 $\chi(2r_j)\le2^{d+1}\chi(r_j)$，否则沿二进尺度增长将超过体积上界。设 $W_j=a_j^{-1}\sum_{u\in H_j}J_u$，$W=k^{-1}\sum_{j=1}^k W_j$。一阶矩在盒耗尽和 $R\to\infty$ 后趋一。由 (4)，选 $\chi(r_j)\ge2\chi(l)$ 时，对角二阶矩上极限至多 $2\chi(2r_j)/a_j\le C_d$。对 $i<j$，固定 $u\in H_i$、令 $r_j$ 趋大，有
$$
 \frac{\sum_{v\in H_j}G(v-u)}{a_j}\longrightarrow 1,\qquad
 \frac{\sum_{v\in H_j}G(v)G(v-u)}{a_j}\longrightarrow 0 .
$$
前者用已证的二点比和 $a_j\to\infty$，后者用 $G(v-u)\to0$。故逐次选好 $k$ 个有限半径后，所有非对角混合矩的上极限至多 $1+\epsilon$。虽各 $H_j$ 可以交叠，链图上界已经计入重合点。由此
$$
 \limsup_{R\to\infty}\limsup_{\Lambda\uparrow\mathbb Z^d}E(W-1)^2
                      \le C_d/k+\epsilon.                                    \tag{7}
$$
读数乘上 $W$ 所带来的误差由 (7) 的平方根控制。由 (5)–(6)，$E[FW]$ 的双极限误差另至多为 (6) 在 $|u|_\infty>l$ 的上确界，加上
$\sup_{|u|_\infty>l}|\phi(F\mid0\leftrightarrow u)-\nu(F)|$，因为主项的临界权重 $G(u)/(ka_j)$ 总和为一。先使 $k$ 大、$\epsilon$ 小并使 $l$ 大，再选定有限组半径，即得
$$
            \phi(F\mid0\leftrightarrow S_R)\longrightarrow\nu(F)              \tag{8}
$$
在上述全格或半格条件下成立。固定键窗的状态数有限，所以也是全变差收敛。

## 单个平面给出全部半径的加法正则性

对 $S_R=P_R$ 取 $\mathcal H=\{u:u_1\ge0\}$。对每个固定的此类 $u$ 和 $R>u_1$，平移及格点路径必穿过中间平面给 $m(u)=p_{R-u_1}\ge p_R=m(0)$。由 (8) 得 (1) 的平面结论。令 $\mu_R=\phi(\cdot\mid0\leftrightarrow P_R)$，$e^\pm=\{0,\pm e_1\}$。若 $e^+$ 开，则其两端命中 $P_R$ 的事件完全相同，平移一格遂得
$$
       p_R\,\mu_R(e^+\text{ 开})=p_{R-1}\,\mu_{R-1}(e^-\text{ 开}).            \tag{9}
$$
两侧局部因子均趋于同一正数：远点极限由反射不变，根簇无穷，故任一指定邻边在 $\nu$ 下的开概率至少 $1/(2d)$。因此 $p_R/p_{R-1}\to1$。

立方盒单臂是 $2d$ 个有向坐标面的命中事件之并。若抵达半径 $R$ 而未抵达 $R+1$，至少有一个方向的第 $R$ 层被命中而同方向第 $R+1$ 层未命中。由旋转反射对称及 $p_R\le\pi_R$，
$$
       0\le 1-\frac{\pi_{R+1}}{\pi_R}
            \le 2d\frac{p_R-p_{R+1}}{\pi_R}
            \le 2d(1-p_{R+1}/p_R)\longrightarrow 0 .                          \tag{10}
$$
最后取 $S_R=\partial B_R$。对于每个固定 $u$ 和 $a=|u|_\infty<R$，以 $u$ 为中心的盒嵌套给 $\pi_{R+a}\le m(u)\le\pi_{R-a}$。由 (10) 得 $m(u)/m(0)\to1$，可在 (8) 中取整个格点集，从而得到立方盒的 (1)。证明只使用目标远去、有限图换源、临界无穷簇消失和远点 IIC 的局部极限；单臂指数及单臂的尺度振幅均无需预设。
