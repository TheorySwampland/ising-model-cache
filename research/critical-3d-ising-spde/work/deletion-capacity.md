# 用源电流覆盖 FK 分割集的容量下界

2026-11-30。本文给出一个作用于整个窗口的有限图下界。先在真实的普通 FK 样本中找出这样的区域，其内部有若干小的连通顶点集，删掉其中任意一个集就能切断已标记的两点。再让独立的原模型根电流分量从这个区域第一次进入。利用偶数边重数的剩余随机性，只需支付补全一个小集的概率，即可得到原场四阶亏损的下界。可允许每个单点都有绕行路径。

## 有限图结论

在有限自由零场铁磁图 \(H=(V,E)\) 上写 \(Y=\sum_z a_z\sigma_z\)，\(a_z\ge0\)，\(\mathbb EY^2=1\)。记 \(G_{ij}=\mathbb E\sigma_i\sigma_j\)，\(F_z=(Ga)_z\)，\(D=3-\mathbb EY^4\)。取两组独立的几何记录。

* 源电流律 \(Q\) 先按 \(a_xa_yG_{xy}\) 抽有序端点，再抽源分别是 \(x\triangle y,\varnothing\) 的两路零场整数电流。\(C\) 是两路正计数并图中包含第一个根的分量。重复根照常标记。
* 普通 FK 律为 \(\phi\)。带标记的概率测度为 \(\widehat\phi(d\omega,u,v)=a_ua_v\mathbf1_{\{u\leftrightarrow v\text{ in }\omega\}}\phi(d\omega)\)。它与整份电流记录独立。

给定 FK 记录，可在指定的窗口内选取一族有限连通子图 \(\mathcal P\)。每个 \(P\in\mathcal P\) 满足 \(u,v\notin V(P)\)，且在 \(\omega\) 中删去 \(V(P)\) 后 \(u,v\) 断开。\(P\) 的连接边选自环境图，其边在 \(\omega\) 中可开可闭。允许不同 \(P\) 重叠，\(u=v\) 时取空族。设 \(S=\bigcup_{P\in\mathcal P}V(P)\)，
\[
 \mathrm{Cap}_{G,F}(S)
 =\sup_{\substack{b\ge0,\ b\ne0\\\mathrm{supp}(b)\subset S}}
 \frac{(\sum_z b_zF_z)^2}{\sum_{z,z'}b_zG_{zz'}b_{z'}},\qquad
 \mathrm{Cap}_{G,F}(\varnothing)=0.
\]
这是以真实自旋二点函数为能量的非负试探电荷容量，单位方差下至多为一。若 \(J_e=\beta_c\) 且每个 \(P\) 至多有 \(k\) 条边，令 \(p=\tanh^2\beta_c\)。则
\[
 \boxed{\displaystyle
       D\ \ge\ p^k\,\mathbb E_{\widehat\phi}\mathrm{Cap}_{G,F}(S).}
 \tag{1}
\]
对于一般有限正耦合，记录内的 \(p^k\) 可替换为 \(\min_{P\in\mathcal P}\prod_{e\in E(P)}\tanh^2 J_e\)，空族贡献零。窗口大小和可选择的小集数量均未计入这项补全成本。

下面复用旧稿中已有的三项输入。源电流删域恒等式 \(\mathbb E_Q[1-\operatorname{Var}_{H\setminus C}Y_{H\setminus C}]=D/2\) 及对应的带源配分函数平方分解已见原稿。普通 FK 的全切除分解此前曾用于独立随机交错轨迹（random interlacements）切除；这里使用源电流 \(C\)，其击中概率不能套用该随机轨迹的指数避让律。非负试探电荷和电流的一访、二访估计此前已用于原生奇边路径。式 (1) 把实际的源电流用于整个可分割窗口，并为第一次进入后填满一个多顶点分割集给出代价。[旧稿 WR5](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/weighted-root-deletion-kernel-obstructions.md) · [旧稿删域恒等式 (1)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/deleted-charge-trace-boundary-layer.md) · [全切除 FK 分解 C3–C7](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/whole-cut-fk-severing-capacity.md) · [原生路径容量 (5)–(8)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-path-capacity-defect.md)

## 删域与第一次进入

固定电流分量 \(C\)。令 \(A(\omega)\) 为全 FK 图分量源质量的平方和，\(T_C(\omega)\) 为直接删去 \(C\) 后剩余分量源质量的平方和。令 \(B_C\) 表示所有与 \(C\) 相接的边均闭。条件于 \(B_C\)，剩余边恰服从 \(H\setminus C\) 的自由 FK 律。\(T_C\) 是增函数而 \(B_C\) 是减事件，由 FK 正关联得到
\[
 1-\operatorname{Var}_{H\setminus C}Y_{H\setminus C}
 =\mathbb E_\phi(A-T_C)+\mathbb E_\phi T_C-\mathbb E_\phi[T_C\mid B_C]
 \ge\widehat\phi(u,v\text{ 删去 }C\text{ 后不再连通}).
 \tag{2}
\]
右侧含端点被删；也可将事件收紧为两端均保留。对确定的 FK 记录，只要 \(C\supset V(P)\) 对其中某个 \(P\) 成立，右侧的断开事件就发生。

在固定该 FK 记录后，源电流仍服从原律 \(Q\)。它的一访、二访满足
\[
 Q(z\in C)=F_z^2,\qquad Q(z,z'\in C)\le 2G_{zz'}F_zF_{z'}.
 \tag{3}
\]
这些是对零场切换及双访问估计进行非负源求和的结果。取任意非负试探向量 \(b\) 支持在 \(S\)，忽略 \(F_z=0\) 的顶点。将二阶矩不等式用于 \(\sum (b_z/F_z)\mathbf1_{\{z\in C\}}\)，得到 \(Q(C\cap S\ne\varnothing)\ge\mathrm{Cap}_{G,F}(S)/2\)。[Aizenman–Duminil-Copin，附录 A，命题 A.3](https://arxiv.org/abs/1912.07973v4)

固定电流的根和两路奇偶边集。每条至少一路取奇数的边必开；其余各边条件独立，两路偶数均为零的概率为 \(\operatorname{sech}^2 J_e\)。故同一并支撑可用“两路奇边并集加一层独立开边”抽样，附加层在每条边上的开率为 \(\tanh^2 J_e\)。

先保留 \(\bigcup_{P\in\mathcal P}E(P)\) 上的全部附加层开闭位不读，其余位照常抽样。从第一个电流根出发，能否到达 \(S\) 已经完全确定。每条尚未读取的边的两端都在 \(S\) 内，因此通向 \(S\) 的任意路径，其首次进入之前不需要读取这些位。根已在 \(S\) 内的情形相同。若已到达，按确定性顺序选择一个已经可达的 \(z\in S\)，再选一个包含 \(z\) 的 \(P\)。要求其所有附加层边都打开的条件概率至少为 \(p^k\)，成功时 \(C\) 包含 \(V(P)\)。于是
\[
 Q\big(\exists P\in\mathcal P:\ C\supset V(P)\big)
 \ge p^k Q(C\cap S\ne\varnothing).
 \tag{4}
\]
将 (2)–(4) 代回 \(D=2\mathbb E_Q[1-\operatorname{Var}_{H\setminus C}Y_{H\setminus C}]\) 得 (1)。这个论证不需要电流测度在所有边上满足 FKG。

同一次保留读位还给出多次补全的版本。设未读取位全部暂闭时，从根已能到达 \(m\) 个两两边不相交的小集，各至少有一个顶点已到达。可按固定顺序从已知图中选择最大的这种子族。条件成功概率至少为 \(1-(1-p^k)^m\)。\(m\) 必须在保留位打开前数，事后数出的相遇数不能代入此界。

## 保留两端及有限窗口考验

给定 \(u,v,\omega\)，根据 (3)，移除事件 \(u\in C\) 或 \(v\in C\) 的概率至多为 \(F_u^2+F_v^2\)。因此两端保留且断开的条件概率至少为
\[
 \left[\frac{p^k}{2}\mathrm{Cap}_{G,F}(S)-F_u^2-F_v^2\right]_+ .
 \tag{5}
\]
对于实际紧支撑正探针，其支撑内 \(F_u^2\le C_\varphi\chi_{\epsilon R}/R^3\le C_\varphi/R\)。第一个估计由前稿式 (7) 证明中 \(F_u\le C\chi_{A R}/\sqrt{V_R}\) 及定比例盒比较得到，第二个来自临界红外界 \(\chi_r\le Cr^2\)。有限自由盒可在每个固定 \(R\) 先穷竭并使用其自身的方差归一化，后者趋于真正的无限体积方差。因而若式 (1) 的右端有正的宏观下界，两端存活的额外代价趋零。[紧支撑方差比较](source-geometry.md) · [红外界的模型与边界约定](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/local-noise.md)

一个窗口的平均能量也足够。可在 FK 记录上选择 \(b\ge0\) 支持于 \(S\)，令 \(X=b\cdot F\)，\(E=b^\mathsf T G b\)。Schwarz 不等式给 \(\mathbb E_{\widehat\phi}\mathrm{Cap}_{G,F}(S)\ge(\mathbb E_{\widehat\phi}X)^2/\mathbb E_{\widehat\phi}E\)，其中允许空记录取 \(b=0\)，要求分母有限且为正。故在固定 \(k\) 下，只需从独立的带标记普通 FK 记录证明一项窗口平均的一、二点估计。若其下界先通过固定 \(R\) 的盒极限，再在 \(R_j\to\infty\) 上保持为正，就能走到[本题的非高斯子列判据](../input/problem.md)。这里只要求有限图的下界先取 \(\limsup\) 盒极限，因为左端 \(D_{R,\Lambda}\) 在每个固定 \(R\) 上收敛。

为检验多顶点切除，取 \(2\times3\) 开边界梯图，三列的顶点依次为 \((0,1),(2,3),(4,5)\)。七条边均取 \(\tanh J=1/2\)。所有顶点赋等权，原总磁化的方差为 \(1575/73\)，按此方差归一化。考察 \(\widehat\phi\) 记录中两端为 \(0,4\)（允许互换），且单独去掉 \(2\) 或单独去掉 \(3\) 都仍连通的事件。该事件要求两条外侧绕行通道均开，中间横档 \(\{2,3\}\) 可开可闭。其标记概率为 \(2/525\)。这些记录上中间窗口没有单个分割点；取一个小集 \(P=\{2,3\}\) 及其横档即可切断。由于 \(G_{23}=97/146\)，对称性给 \(\mathrm{Cap}_{G,F}(\{2,3\})=21/25\)。仅这些记录就给 \(D\ge (2/525)(1/4)(21/25)=1/1250\)。

校准采用完整枚举。每个 FK 边子集的相对权为 \(2^{|\omega|+k(\omega)}\)，\(k(\omega)\) 是分量数；满足两次单独删除测试的普通 FK 权占 \(3/73\)。独立源电流的奇边集按 \((1/2)^{|A|}\) 加权，条件偶边并支撑按 \(1/4\) 补全。枚举得到 \(Q(C\cap\{2,3\}\ne\varnothing)=1536/1825\)，\(Q(\{2,3\}\subset C)=2031/3650\)，且 \(Q(\{2,3\}\subset C,\ C\cap\{0,4\}=\varnothing)=648/12775\)。两端保留的断开事件确有正贡献。直接自旋枚举给原图 \(D=428879/275625\)。该梯图仅检验机制和常数。

真正缺少的是精确临界三维 FK 图上，宏观分离窗口中有足够容量的有界大小分割集，或保留读位前即有足够多次可补全的机会。大簇、长路径或普通占用容量本身不足以保证这项条件。并行开放通道可以在窗口内保持分离，使删除一段有界直径的顶点集后仍有另一条通道。已有关于整个根电流分量的容量下界与此处 FK 分割集的容量属于不同随机量。[已有根占用容量与适用边界](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-capacity-and-deletion.md)
