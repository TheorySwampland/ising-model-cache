# 共用真空对原磁腿近碰的反向估计

取三维临界最近邻零场 Ising。先在有限自由立方 $H$ 记 $t=\tanh\beta_c$，$z_D=\sum_{\partial\eta=\varnothing}\prod_{e\in\eta}t_e$ 是图 $D$ 的偶图和。$F(S)$ 是接触顶点集 $S$ 的全部格键。对删键集 $U,W$ 记

$$
 \Delta(U,W)=\log\frac{z_{H-(U\cup W)}z_H}{z_{H-U}z_{H-W}} .
$$

下列近碰使用两份独立磁样本，空间位置保留到最终的原临界四点。共同真空的配分权按每次近碰严格增加，既适用于两枚独立原生奇分量，也可把第二个对象换为从蓝源分量中选出的随机格键。后一个版本给出了确实发生的二元近碰事件下界。

## 格键靠近时的正费用

对内部格键，$N_\square(U,W)$ 数有序对 $(e,g)\in U\times W$，其中两键相同或同属一枚单位方格。存在仅依 $\beta_c$ 的 $c>0$ 使

$$
                       \Delta(U,W)\ge c\,N_\square(U,W).             \tag{1}
$$

不要求不同有序对所用的格圈互不相交。令 $x_e=\log t_e$。则 $\partial_{x_e}\log z=\mathbb E\eta_e$，$\partial_{x_e}\partial_{x_g}\log z=\operatorname{Cov}(\eta_e,\eta_g)$。同键为方差，异键为 $\operatorname{Cov}(\sigma_e,\sigma_g)$ 乘正因子 $t_et_g/[(1-t_e^2)(1-t_g^2)]$，其中 $\sigma_e$ 是两个端点自旋的乘积。这些量由 GKS 非负。将 $U,W$ 上的 $x_e$ 分别减去 $s,t'$，重合格键减去二者之和。从零到无穷作双重积分就得到 $\Delta$。只保留 $0\le s,t'\le1$，其中全图耦合都夹在两个正常数之间。

若 $e,g$ 是同一方格的不同边，四源加真空的换源表明 $\operatorname{Cov}(\sigma_e,\sigma_g)$ 是未归一的正事件质量除以两个无源配分和，所要事件为 $g$ 的两个端点不连通。让源色恰走方格删去 $e,g$ 后剩下的两段，真空在方格上为空，并把所有接触方格顶点的其余键在两色都关闭。相邻边共享端点时其中一段为空，交换后仍是正确的模二奇端。余图的无源配分比因只删固定个数的键，有与体积无关的正下界。若 $e=g$，条件于一枚方格外的奇边，该格圈的两种填法使 $\eta_e$ 可取两个值，条件赔率夹在正常数间。代入上述双重积分即得 (1)。同法对落在一枚长为 $L$ 的简单格圈上的两条不同格键给 $c e^{-CL}$ 的逐对费用。[原热协方差及换源](https://arxiv.org/html/1912.07973v4#S3)

## 独立原生奇分量之间的严格余量

同一固定非负磁源下，独立抽两份原有源电流的完整奇边根分量 $S_1,S_2$。记 $p_{\rm o}=\Pr(S_1\cap S_2\ne\varnothing)$，$d=-\kappa_4(M)/V^2$、$V=\langle M^2\rangle$。令 $p_\star$ 为按 $\prod f_{a_j}\langle\prod\sigma_{a_j}\rangle$ 选择四标签后，单份四源奇图已经将四标签放在同一奇分量的概率。真空配分恒等式给

$$
 p_{\rm o}-d/3=
    \mathbb E_{\rm ind}\!\left[\mathbf1_{\{S_1\cap S_2=\varnothing\}}
             \big(e^{\Delta(F(S_1),F(S_2))}-1\big)\right]
        +(1-d/3)p_\star\le d/6 .                                   \tag{2}
$$

固定两个互不相交的完整记录，它们在单份四源奇图里的未归一权与在两独立原磁腿里的未归一权之比正是 $e^\Delta$。对三种配对求和，使用 $\langle M^4\rangle/(3V^2)=1-d/3$；每个有标签的奇分量都含偶数个标签，故只余两对或四个一起。这给等式。原生奇分量相遇必使原两有源流全连，故 $p_{\rm o}\le d/2$。同一展开对 $m$ 个独立原生奇分量揭露真空时，可逐次用 $\Delta(\bigcup_{i<j}F(S_i),F(S_j))$。尤其两两不交时，每枚横跨两朵分量的格键在这两个删集各计一次，以 (1) 得到全部这种近路的线性对数费用。[共用真空的完整记录展开](successive-magnetic-component.md#将独立原磁腿放入同一个真空)

式 (2) 左边有一项真实的列面下界。在 $u_R/R^b$ 创二幂历史新高的增长记录上取某个固定 $0<b<3/2$，$u_R=\sum_{Q_R}G_c$。可固定一枚非负紧光滑测试 $\psi$，使

$$
  \mathbb E_{\psi,\mathrm{ind}}
       [\,\mathbf1_{\rm disj}(e^\Delta-1)\,]\ge c/R,\qquad
                       p_{{\rm o},\psi}\ge d_\psi/3+c/R.            \tag{3}
$$

取一枚立方对称的小光滑体源 $f$。在增长记录上，两端相距 $\lambda R$ 以上有趋近一的预定下界，取 $\lambda$ 充分小即可；这是 $u_{\lambda R}/u_R\le C_b\lambda^b$ 的端点计数。完整奇分量落在固定大 $Q_{MR}$ 的概率也可取足够高，紧源由同尺度 Gaussian 源的有界密度比较传递。对两份独立记录作立方对称变换，存在一个固定坐标平面，使两源位移的投影行列式绝对值至少 $cR^2$ 有正常数概率。确实，对一个向量作均匀带号坐标置换，两个向量的叉积平方均值是其长度平方乘积的 $2/3$。由投影余类引理，差集 $S_1-S_2$ 至少投影到 $cR^2$ 个不同的二维格点。[增长记录及端点距离](successive-magnetic-component.md#三维的局部必经单位同时出现在许多分量中) · [全尺度完整原生分量的包含 NMT4](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md) · [投影余类引理](../../critical-3d-ising-lorentzian/work/translated-path.md)

在每个这样的竖列取**全部差集**的最高点，再向上移一格。这枚平移使两份完整奇分量不相交，但有一枚最近邻横跨键。各列所得相对平移不同，且都落在半宽 $2MR+2$ 的盒里，(1) 给每枚平移至少一个正常数的费用。按全格平移不变性，固定平移后的蓝源是同一形状的平移。在上述盒内平均，并用固定大紧光滑 $\psi$ 逐点上盖所有红、蓝端点权，$V(f_R)/V(\psi_R)$ 有正常数下界。这给 (3)；它强迫的是已分开的独立奇分量所付的真空费用。有限自由图的 (1)–(2) 可先对有限记录求和，再作自由耗尽；完整奇分量在原临界自由态中有限，所用非负局部费用也可由下极限传递。

## 从共享边压力接回普通四点

现用两枚固定非负紧光滑测试 $f,\psi$。红色按 $f_R$ 抽实际有源流，$\Gamma$ 是按固定边序得到的原有序奇边骨架，允许重访顶点；其逐键检查集为 $I_\Gamma$。蓝色按 $\psi_R$ 抽另一份独立有源流加独立真空，$K$ 为其完整源分量。令 $p_{f,\psi}$ 为相同两对端点的两份普通源电流全连概率。给定 $K$ 和独立随机数，任选 $A\subset F(K)$，它是要删去的**格键**。对红骨架访问过的格键集 $E(\Gamma)$ 有

$$
 \mathcal I(A):=
 \mathbb E\!\left[\mathbf1_{\{E(\Gamma)\cap A=\varnothing\}}
           (e^{\Delta(I_\Gamma,A)}-1)\right]
 \le \Pr(E(\Gamma)\cap A\ne\varnothing)\le 2p_{f,\psi}.             \tag{4}
$$

确实，对固定 $A$，每条避开删键的可行骨架在 $H-A$ 中仍可行，检查集是 $I_\Gamma\setminus A$。其未归一磁权变为原磁权乘 $e^{\Delta(I_\Gamma,A)}$。求和用 $V_{H-A}\le V_H$ 得第一界。若红骨架实走 $A$ 内键，就访问了 $K$ 的顶点。第二界由红色原生奇分量对独立蓝增广分量的一侧比较得到。它不用于红色的全重数正支撑。[骨架原权及一侧相遇比较](../../critical-3d-ising-lorentzian/work/first-backbone-meeting.md) 若 $A$ 是一整顶点集 $K$ 的所有入射键，改对完整红奇分量 $S$ 展开还有精确式 $\Pr(S\cap K\ne\varnothing)-p_{f,\psi}=\mathbb E[\mathbf1_{S\cap K=\varnothing}(e^{\Delta(F(S),F(K))}-1)]$，因为 $\mathbb E_K V_{H-K}/V_H=1-p_{f,\psi}$。

## 不打中红骨架实走键也能出现的蓝近碰

取 $V_{\beta_-}(f_R)=V_c(f_R)/2$，$\epsilon=1-\beta_-/\beta_c$，$T_R=\epsilon u_R$，$J_R=u_R^2/R^3$、$B_R=\sum_{Q_R}G_c^2$。采用[固定源的临界局部必经供应及温差](two-line-compulsory-contact.md)。例如 $p_*=3/2$ 时，在每个大尺度、每个固定 $0<\theta<1$，可在一份普通临界红源中以正常数概率于 $W=Q_{MR}$ 留下至少 $c/\epsilon$ 枚局部必经单位，判定半宽 $R^{1-\theta}$。若使用强红加弱真空的供应，可随后去掉该真空，沿用红色实走的单位。$p_*\ge6/5$ 时，任意固定 $0<a<5/26$ 的 $R^a$ 局部盒也足够。四点已经有正常数的分支可直接保留；不经穿孔在原图用 $V_-/V_c=1/2$ 也能得到同一供应。

指定过每枚必经单位 $e$ 的一枚格上方格。其余三键中至少一枚 $b_e$ 在判定的总图中完全没有单位，否则这三步就绕过 $e$。因此 $b_e$ **没有被原有序红骨架走过**，而 $e\in I_\Gamma$。任一这样的 $b_e$ 或其一个端点至多被固定个数的 $e$ 选中。以常数代价使 $b_e$ 及所选端点 $y_e\in b_e$ 各自互异。取固定 $\psi$ 在 $Q_{M+3}$ 上为一且上盖 $f$，各 $y_e$ 处蓝一访概率均至少 $c u_R/R^3$。

把已认证单位的根进一步限制到满足下式的点：

$$
       \sum_{x\in V(\Gamma)\cap Q_{MR+4}}G_c(y_e-x)
                          \le C B_R\log(2+T_R).
$$

有序骨架的标定指数尾给坏根总数均值至多 $C u_R e^{-t}$，阈值为 $C B_R t$。若 $y_e$ 与原根不同，一两格的移位由 GKS 和最近邻二点下界支付。取足够大的固定系数乘 $\log(2+T_R)$，再用 Markov。因此以正常数概率仍可选固定数目 $n=\lfloor c'/\epsilon\rfloor$ 的好单位。整个红色选择在读取蓝流前完成。[有序磁路的磁势尾及固定源归一](two-line-compulsory-contact.md#只向近接触收取内半径泡图)

给定蓝 $K$，在 $Q_{MR+3}$ 中所有属于 $F(K)$ 的格键各以独立概率 $\lambda=c/[B_R\log(2+T_R)]$ 选入 $A$，其中常数小且 $\lambda<1$。记 $B=\sum_e\mathbf1_{\{y_e\in K\}}$，$N=|E(\Gamma)\cap F(K)\cap E(Q_{MR+3})|$。在给定上述好红记录后，一访及两访给

$$
 \mathbb E_K B\ge c\,\frac{u_R n}{R^3},\qquad
 \mathbb E_K(B^2+BN)\le C\,\frac{u_R n}{R^3}B_R\log(2+T_R).
$$

第二式对任意两个查询顶点用 $C(u_R/R^3)G_c(x-y)$。$N$ 可由红骨架查询窗内顶点中被蓝访问的个数乘六上盖，每个 $y_e$ 是一个不同红单位的有界距离邻点，遂能按保留根的磁势预算求和。在蓝记录中，$B$ 个候选空键和 $N$ 个红骨架实走键互不相交。因此 $A$ 完全避开后者却至少选中前者之一的条件概率为 $(1-\lambda)^N[1-(1-\lambda)^B]$。用一次 Bonferroni 下盖后，不超过 $C\lambda^2\mathbb E_K(BN+B^2)$ 的误差由所选的小常数支付。于是，**这个具体的二元近碰事件**满足

$$
 \Pr\!\left\{E(\Gamma)\cap A=\varnothing,\
        \exists e:\ y_e\in K,\ b_e\in A\right\}
       \ \ge\ c\,\frac{J_R}{T_R B_R\log(2+T_R)} .                 \tag{5}
$$

$A$ 的抽样只需蓝记录及独立币。事件发生时，$I_\Gamma$ 和 $A$ 有两枚同方格的不同键，(1) 使 $\Delta(I_\Gamma,A)\ge c$。由 (4)，(5) 的概率至多 $C p_{f,\psi}$，并由 $-U_4\ge0$ 返回单枚固定 $\psi$ 的临界 Binder。$p_*=3/2$ 时 (5) 至少为 $R^{-o(1)}$。该事件允许蓝 $K$ 在未选中处与红骨架相交；式 (2)–(3) 则对两份**完整原生奇分量确实互不相交**的事件计价。这两个条件的不同关系决定了已能付到的量级。

式 (5) 在数量级上达到已有全窗四点下界，但现在它完全由共同真空的候选近碰支付：甚至所有入选键都避开红骨架走过的边。剩余问题是在提高入选密度时，控制一次蓝磁腿在红骨架上留下的多个已用键，或在两份完整奇分量已经分离的更强条件下提高 (3) 的反向下界。这里没有取得尺度无关的 Binder 正下界。
