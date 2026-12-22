# 两份自旋的互补区域与四点缺口

在同一有限自由盒中抽两份独立的零场 Ising 自旋 $\sigma,\tau$，记 $q_x=\sigma_x\tau_x$，$D_\pm=\{q=\pm1\}$，$U=(\sigma+\tau)/2$、$V=(\sigma-\tau)/2$。给定 $q$，在 $D_+,D_-$ 的诱导图中各抽一份自由 FK 图，耦合为原来的两倍；给各自簇独立公平颜色，就分别得到 $U,V$（区域外取零）。这是双副本图表示的一个条件形式。因为原耦合只连最近邻，两个网络的每条连接都是顶点互不相交的两类区域中的格点路径。以下把这种互斥如何进入四点缺口，以及高斯极限怎样约束两类网络的**无色几何**写成定量估计。[Chayes–Machta–Redner 的双副本表示](https://arxiv.org/abs/cond-mat/9806312) · [短程性的跨尺度传递](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md)

## 原格上相反的单调性

将两个副本的 Gibbs 权相乘，每条边的指数为 $\beta J_{xy}\sigma_x\sigma_y(1+q_xq_y)$。故给定 $q$ 的两份条件 Ising 律恰好独立。$q$ 的概率权正比于 $Z(D_+)Z(D_-)$。它对 $q_x=-1<+1$ 满足 FKG 格条件。证明时将 $Z(S)$ 用所有顶点的公平自旋积测度归一化，只保留两端在 $S$ 内的耦合，原来的顶点计数因子在两区域的乘积中为常数。对任一组边耦合，$\log Z$ 的一阶导数非负、全部二阶混合导数非负，由两条 GKS 不等式可知。故对边集的对数配分函数单调且超模。诱导边集满足 $E(A\cap B)=E(A)\cap E(B)$、$E(A\cup B)\supset E(A)\cup E(B)$，所以对顶点集仍超模。取补集也保留超模性，即得结论。

两份条件 FK 图合在一起，对“正图增大且负图减小”的偏序正关联。给定 $q$ 用两份独立的 FK 正关联，随后用 $q$ 的 FKG：正区域扩大时正图依自由边界的随机单调性增大，负图缩小；未纳入区域的顶点视作缺席。设 $A^\pm_{xy}$ 为两站都在相应区域且同簇的指标，包括 $A^\pm_{xx}=1_{\{x\in D_\pm\}}$。令 $G_{xy}=\mathbb E\sigma_x\sigma_y$，$D_4(a,b,c,d)=\sum_{\rm pair}GG-\mathbb E\sigma_a\sigma_b\sigma_c\sigma_d$。两个区域独立着色及直接展开四个自旋给
\[
 \mathbb E A^\pm_{ab}=\tfrac12G_{ab},\qquad
 -\operatorname{Cov}(A^+_{ab},A^-_{cd})=\tfrac18D_4(a,b,c,d).                \tag{1}
\]
具体地，$\mathbb E[U_aU_bV_cV_d]=(\mathbb E\sigma_a\sigma_b\sigma_c\sigma_d+G_{ab}G_{cd}-G_{ac}G_{bd}-G_{ad}G_{bc})/8$，重合站点也适用。所有有限阶结论可在自由盒穷尽中取联合子列；自旋的边际极限为指定无限自由态。对跨越盒外再返回的连通，保留从有限图得到的完整同簇分划。若采用无限自由原 FK 构造，相同的有限实验可由足够大的自由盒逼近。

## 控制所有正质量簇的定量估计

同列使用原自旋场的归一因子 $b_R$。设每枚条件 FK 簇 $C$ 的质量测度为 $\mu_C=b_R\sum_{x\in C}\delta_{x/R}$，非负紧支窗 $w$ 的质量为 $u_C=\mu_C(w)$。定义
\[
 Q^\pm(w)=\sum_{C\subset D_\pm}u_C^2,\quad
 F^\pm_\phi(w)=\sum_{C\subset D_\pm}\phi(u_C),\quad
 \Delta_R(w,v)=b_R^4\sum_{a,b,c,d}w(a/R)w(b/R)v(c/R)v(d/R)D_4(a,b,c,d).
\]
取 $\phi(0)=\phi'(0)=0$、$0\le\phi''\le2L_\phi$，允许二阶导数只几乎处处存在且一阶导数局部绝对连续。$\phi$ 与 $L_\phi u^2-\phi(u)$ 都凸且非负，因而在非负半轴上超可加。添站或合簇时 $F_\phi$ 与 $L_\phi Q-F_\phi$ 都单调增大。这给出
\[
 0\le-\operatorname{Cov}\!\left(F^+_\phi(w),F^-_\psi(v)\right)
     \le L_\phi L_\psi\,\Delta_R(w,v)/8 .                                   \tag{2}
\]
只需先把第一项函数换成 $L_\phi Q^+$，再替换另一项，按相反的 FK 单调性比较；最后用 (1)。

更直接地，给正负两类网络各取有限组这样的窗和函数，写 $S^\pm=\sum_i t_i^\pm F^\pm_{\phi_i^\pm}(w_i^\pm)$，其中 $t_i^\pm\ge0$。在任一类网络中，$1-e^{-S}$ 和 $\sum_i t_i L_i Q(w_i)-(1-e^{-S})$ 都随格点连接增加。因此
\[
 0\le \mathbb E e^{-S^+}\,\mathbb E e^{-S^-}
                 -\mathbb E e^{-S^+-S^-}
 \le \frac18\sum_{ij}t_i^+t_j^-L_i^+L_j^-\Delta_R(w_i^+,w_j^-).             \tag{3}
\]
这是对原副本律的上界；在选择宏观两点或四点时不曾删去可能抵消的项。

## 高斯体场与两类无色几何的独立

对每一类网络，局部几何由正质量簇测度的无序族与 $Q$ 的极限合在一起记录。$Q(w,v)$ 可用极化读取，包含所有微小簇的剩余二阶质量。该几何沿任何体场收敛列联合紧：条件公平色对磁化平方的均值就是 $Q(w)$，两副本的次高斯矩界及 Jensen 给 $Q(w)$ 的所有矩一致有界。于是每个保护窗中质量大于 $\eta$ 的簇数至多 $Q(w)/\eta^2$，可先提取有限头部，再对紧支窗穷尽取对角子列。

(3) 中一族可数的测试足以读出这种完整几何。$u^2$ 给 $Q$；对任意整数 $n\ge3$，把 $u^n$ 的二阶导数在 $T$ 以上截平，积分两次得到允许的 $\phi_{n,T}$。对质量趋零的簇，当 $T>0$ 时 $\phi_{n,T}(u)=u^n$，其总和至多 $\eta^{n-2}Q(w)$。故这些测试沿几何收敛列连续，且可先取格距极限再令 $T\to\infty$。对每枚极限样本 $\sup_C\mu_C(w)\le\sqrt{Q(w)}$，于是恢复 $\sum_C\mu_C(w)^n$。以非负有理组合改变窗 $w$ 并极化，恢复所有次数至少三的混合幂和。在一组有限窗的支撑上取保护窗 $W\ge1$，这些幂和就是有限测度 $\sum_C\mu_C(W)^3\delta_{(\mu_C(W),\mu_C(w_1),\ldots)}$ 的各阶矩。给定样本，各坐标有界，矩唯一确定这份测度；在 $\mu_C(W)>0$ 处除去三次权即可恢复点计数。可数窗穷尽给出所称无序族。

若体场切线是高斯，所有 $\Delta_R(w,v)\to0$，由原磁化的均匀矩界即可传递四阶矩。式 (3) 使两类几何测试的联合 Laplace 变换因子化。因此**每个联合几何切线上，两类完整无色几何独立且同分布**。反过来，只要某一联合切线上两类 $Q$ 独立，(1) 和一致高阶矩就给 $\Delta(w,v)=0$。极化及非负窗的分解得所有四阶 Wick 缺口为零，Ising 的[四点高斯判别](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)给出整场高斯。若一对有界的单调簇质量统计沿无穷多个尺度保持严格负协方差，(2) 则给出原模型四点缺口的定量下界。

## 互斥在多小的尺度上消失

这一结论还给出微观与宏观两种接触测量之间的差。假定某个平稳联合切线上两类几何独立，其中一个区域以正概率有正质量簇。选非负光滑紧支 $w$ 及连续截断 $0\le h\le1$，$h=0$ 于 $[0,\eta]$、$h=1$ 于 $[2\eta,\infty)$，定义
\[
 M^\pm(dy)=\sum_{C\subset D_\pm}h(\mu_C(w(\cdot-y)))\,\mu_C(dy).
\]
取 $w$ 在某紧窗 $K$ 的差集上至少为一，并选 $\eta$ 使某正簇在 $K$ 上质量超过 $2\eta$ 的概率为正，则 $\mathbb E M^\pm=c\,dy$，$0<c<\infty$。平稳性给恒定强度，保护窗内总量以 $Q(W)/\eta$ 控制。相同定义可直接用于原格。对非负紧支 $f$ 及任一固定宏观宽度的单位质量平滑核 $\rho_\delta$，有限头部收敛、平移窗的一致连续性及 $Q(W)$ 的高阶矩给
\[
 \lim_R\mathbb E\iint f(x)\rho_\delta(x-y)dM_R^+(x)dM_R^-(y)=c^2\int f(x)\,dx .
\]
而用单格点核 $R^3 1_{\{x=y\}}$ 时，同一个积分在每一格距严格等于零。对给定切线可取某个足够慢的 $\delta_R\downarrow0$ 仍保持左边的正极限。它说明高斯分支若有正质量簇，微观两类路径的禁交与宏观正质量的接触可以同时出现。控制从这些宏观薄邻域一直降至原格的误差，或证明 (2) 的协方差在实际尺度保持非零，仍是排除该分支所需的输入。幂律端点本身并未提供这种控制。
