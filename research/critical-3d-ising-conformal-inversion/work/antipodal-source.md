# 用同一镜面内的一对磁源读出完整反演响应

设同一实际原格子列的场律具有相似协变、Riesz 二点 $Q(x,y)=A|x-y|^{-2\Delta}$ 和入口的矩界。本稿取 $1/2<\Delta<3/2$。写 $k=3-\Delta$，$W(f)=\log\mathbb E e^{X(f)}$，$Kf(x)=|x|^{-2k} f(x/|x|^2)$。取一个固定单位向量 $e$，令 $P=e^\perp$，$R$ 是关于 $P$ 的反射。取 $e$ 沿一个原格坐标轴即可，这使下文的折叠也能直接在有限格实现。对任意非负紧支光滑 $f$ 取
\[
 A_\epsilon f(z)=\epsilon^{-k} f((z+e)/\epsilon),\qquad
 F_\epsilon=A_\epsilon f+(A_\epsilon f)\circ R .
\]
两项分别集中于单位球面的 $-e,+e$ 附近，宽度 $O_f(\epsilon)$。两种待比较的源 $F_\epsilon,KF_\epsilon$ 都关于**同一个** $P$ 对称。

**判据。** 全场反演协变等价于：对每个上述 $f$，有 $W(KF_\epsilon)-W(F_\epsilon)=o_f(\epsilon)$。只用一个固定的 $e$；甚至每个 $f$ 各自沿一条趋零列获得除以 $\epsilon$ 后的零极限也足够。此处取格距极限在先，$\epsilon\downarrow0$ 在后。

## 原格拼接的误差

对非负 $h,l$ 使用[正外场的矩形积分](positive-field.md)：$W(h+l)-W(h)-W(l)\in[0,Q(h,l)]$。它在有限盒即由 FKG 与非负外场下的 GHS 二点上界积分给出。记
\[
 q_\epsilon= Q(A_\epsilon f,(A_\epsilon f)\circ R)
 = A\epsilon^{2\Delta}\iint
 \frac{f(u)f(v)}{|2e+\epsilon(Rv-u)|^{2\Delta}}\,du\,dv
 = O_f(\epsilon^{2\Delta}).
\]
若 $f\ne0$，首项是 $A2^{-2\Delta}\epsilon^{2\Delta}(\int f)^2$。反演保持 $Q$ 且与 $R$ 交换，故在反演后两份源的拼接误差仍在**同一个**区间 $[0,q_\epsilon]$。相似对称性使单份 $A_\epsilon f$ 与 $f$ 的边缘相同。

对点变换 $g$，以 $T_g f(y)=|\det Dg^{-1}(y)|^{k/3} f(g^{-1}y)$ 表示携带权重输送测试源。取 $g_b=I\circ(x\mapsto x-b)\circ I$，即
\[
 g_b(x)=\frac{x-|x|^2b}{1-2b\cdot x+|b|^2|x|^2}.
\]
$S(x)=\epsilon x-e$ 将 $f$ 送成 $A_\epsilon f$。点变换 $I\circ S$ 后接相似变换 $z\mapsto(Rz-e)/\epsilon$，恰得 $g_{\epsilon e}$。因此 $W(KA_\epsilon f)=W(T_{g_{\epsilon e}}f)$。两次拼接相减遂给
\[
 \left|W(KF_\epsilon)-W(F_\epsilon)
       -2[W(T_{g_{\epsilon e}}f)-W(f)]\right|\le q_\epsilon.             \tag{1}
\]
右端在 $\Delta>1/2$ 为 $o(\epsilon)$。这一步未用假设中的反演协变；反演前后的二点成本严格一致只来自 Riesz 核。

具体地，令 $V_e(x)=2(e\cdot x)x-|x|^2e$，$D_e f=-V_e\cdot\nabla f-2k(e\cdot x)f$。$T_{g_{\epsilon e}}f=f+\epsilon D_e f+O_f(\epsilon^2)$ 于固定紧集的光滑范数成立。矩界和指数矩允许对 $W$ 求导，导数为该倾斜下的 $\mathbb E_f X(D_e f)$（例如差商在均方收敛，稍大指数的界给一致可积）。所以 (1) 的精确极限为
\[
 \lim_{\epsilon\downarrow0}\frac{W(KF_\epsilon)-W(F_\epsilon)}{\epsilon}
   =2\mathbb E_f X(D_e f).                                                \tag{2}
\]
若固定读数带有非零的 Ward 响应，这些**镜面对称**的实际源有线性阶缺陷。有限格上它们只读取墙和折叠的 $s=(\sigma+\sigma_R)/2$ 扇区，在给定占据集后取该扇区真实的铁磁条件律；占据集的原权重包括补图的零场配分函数。[折叠模型](hinge-comparison.md) · [镜面对称外场](tilted-odd-source.md)

## 从单一镜面走到任意有限反演

若判据成立，(2) 对任意 $f\ge0$ 给 $\mathbb E_f X(D_e f)=0$。事实上，每个 $f$ 仅需单向判据 $\liminf_{\epsilon\downarrow0}[W(KF_\epsilon)-W(F_\epsilon)]/\epsilon\le0$。由 (2) 得 $e$ 方向的导数非正；将 $f$ 作发送 $e$ 至 $-e$ 的半周旋转，对旋转后的源应用同一单向判据并利用候选的旋转不变性，得反方向的导数亦非正，故两者为零。旋转 $f$ 给所有方向的生成元，其线性组合亦然。对 $g_b$ 的路径，$g_{b+h}=g_h\circ g_b$。在沿途源支撑有界并避开极点时，处处可对当前的非负源用生成元等式并积分，故 $W(T_{g_b}f)=W(f)$。

对一般测试，支撑可能包围所选极点。可先证明分离点矩。固定欲变换的有限个互异端点，终点 $b_*$ 的极点避开它们。取 $b(t)$ 从 $0$ 到 $b_*$，避开这些非零端点的反演像（参数 $b$ 的坏集是有限点；端点 $0$ 本身无须剔除）。这条紧路径使各端点的充分小紧邻域的像沿途一致有界。取各邻域内的任意非负光滑源，及它们共享的任意正线性组合，由上述积分得到其 Laplace 泛函不变。于正参数取混合导数并趋零即得混合矩，局域化到给定分离点。再以入口的 Wick 配对支配、$2\Delta<3$ 与无接触项输入，积分回任意避开终点极点的测试，矩确定性给全场律。在已有相似协变下，任意非平凡 $g_b$ 是以其极点为中心的反演后接相似变换，故这些等式给出所需的全部反演比较。

也可以保持有限绕行步数。沿上述一条分离点邻域路径，取 $N$ 段长度 $O(1/N)$ 的参数增量，对当前源逐段用 (1)，必要时旋转 $e$。原格拼接的总误差为 $O_f(N^{1-2\Delta})$；有限反演误差由各段镜面源真实缺陷之和的半数控制，另加此渐消量。一般固定源的一阶响应是否消失，仍取决于 (2) 左侧的一阶系数。
