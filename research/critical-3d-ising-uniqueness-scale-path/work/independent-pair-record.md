# 独立的 Poisson 点对与跨格距记录比较

对[上一批的 FK 碰撞记录](fk-collision.md)作固定的物理平滑后，其小簇可以用**确定强度、独立于大簇**的 Poisson 点对过程替换。下面的总变差界统一于格距，且仍能从这个观测识别原场律。

## 用同一个观测空间保存位置

取总体积一的三维环面 $T=\mathbb R^3/\mathbb Z^3$。将物理点 $v\in\mathbb R^3$ 逐坐标映到 $T$ 的开单位立方体，记作 $\iota(v)$；例如坐标映射取 $1/2+\arctan(v_i)/\pi$。取一个固定正时间的环面热核 $k$，对每个被抽中的位置独立加上密度 $k$ 的位移。保持它的簇标号，删掉未被重复抽中的簇，最终忘记簇名。模糊后位置在同一环面上，可对不同格距的整份记录使用普通总变差。

使用[共同截断](deterministic-tail.md)中的原格点权 $b_R h(x/R)$。给定 FK，簇 $C$ 在环面上的质量密度为
$$
 g_C(z)=b_R\sum_{x\in C} h(x/R) k\big(z-\iota(x/R)\big),\qquad
 \int_T g_C=u_C,\qquad 0\le g_C\le \|k\|_\infty u_C.
$$
各簇以相互独立的强度 $r g_C(z)dz$ 作 Poisson 取样，$r>0$ 固定。一个位置所属的簇由真实格点 FK 决定。格点内重复抽样也计入。原观测和下述中间观测均仅保留至少二命中的簇组。

此平滑仍能识别原场。对实三角多项式 $b$ 在一组 $A$ 上读出 $\operatorname{Re}\prod_{z\in A}(1+it b(z)/r)$，再对所有组作积。其期望恰为 $\mathbb E e^{itX_{1/R}(h[(k*b)\circ\iota])}$，空组和单点的因子都是一。这个读取函数在小 $|t|$ 有共同二阶矩，由[原 Poisson 读取证明](fk-collision.md)逐字计算，界中 $\|f/h\|_\infty$ 换成 $\|b\|_\infty$。环面热核的 Fourier 系数全部严格为正，故任一实三角多项式 $P$ 都可写成 $k*b$。对紧支光滑 $f$，将 $(f/h)\circ\iota^{-1}$ 在立方体的面上置零可得环面连续函数，三角多项式可一致逼近它。若误差为 $\epsilon$，用原二点正性有 $\|X_{1/R}(f-h P\circ\iota)\|_2\le\epsilon\sqrt{\mathbb E Q_h}$。因此这些读取识别任意子列的完整场律。小 $|t|$ 足够，由共同指数矩，或先固定多项式后作一维解析延拓。

## 先匹配每簇的点对强度

沿用 $d_C=\min(1,\delta/u_C),\ c_C=\sqrt{1-d_C}$。新模型保留该簇强度 $r c_C g_C$ 的原有分组过程，并加入一批条件独立的无序点对，强度为 $r^2 d_C g_C(z)g_C(z')\,dz\,dz'/2$ 推到无序点对空间。合并观测时，每个新增点对单独成组。以下证明单簇替换的总变差至多 $C d_C (r u_C)^3$。这一步在原物理位置也成立。

固定单簇位置概率 $\mu$。令 $P_y$ 表示均值 $y$ 的 Poisson 抽样保留下的一组，抽中零或一次都输出空记录。记 $E$ 为空记录律，$J$ 为两个独立 $\mu$ 点组成的一组的律。用 $*$ 表示把独立记录并列。按点数展开，$P_y=e^{-y}(1+y)E+e^{-y}y^2 J/2+\sum_{n\ge3}e^{-y}y^n J_n/n!$。在有限符号测度的变差范数中有
$$
 \|P_y'-y(J-E)*P_y\|\le C y^2 \quad(y\ge0).                       \tag{1}
$$
当 $y\le1$，空记录系数的导数为 $-y+O(y^2)$，一对系数导数为 $y+O(y^2)$，余项导数之和按绝对值为 $O(y^2)$，且 $\|P_y-E\|=O(y^2)$。当 $y\ge1$，增加速率只需增加一次 Poisson 取样的耦合给出 $\|P_y'\|\le2$，另项至多 $2y$，同样得到 (1)。

写 $x=r u_C$，并令 $\Pi_s$ 为强度总量 $s$、每个原子按 $J$ 产生一组的 Poisson 过程。沿
$P_y*\Pi_{(x^2-y^2)/2}$ 从 $y=c_Cx$ 积到 $x$。由于 $\partial_s\Pi_s=(J-E)*\Pi_s$，首项抵消，(1) 将变差代价控制在 $C x^3(1-c_C^3)\le C' x^3 d_C$。对所有簇独立耦合并叠合后，取平均得到总变差上界
$$
 C r^3\mathbb E\sum_C d_C u_C^3\le C r^3\delta\,\mathbb E Q_h.      \tag{2}
$$

## 再把点对过程从几何中独立出来

条件点对强度密度中的核为 $W_\delta(z,z')=\sum_C d_C g_C(z)g_C(z')$。对每个 $z,z'$，使用[共同窗估计 (2)](deterministic-tail.md)，其中源相对 $h$ 的系数为 $k(z-\iota(\cdot))$ 与 $k(z'-\iota(\cdot))$，统一有界。证明 (2) 只需要此包络条件。故
$$
 \mathbb E\int_{T^2}|W_\delta(z,z')-\mathbb E W_\delta(z,z')|\,dz\,dz'
 \le C\|k\|_\infty^2\,\delta\sqrt{\mathbb E Q_h}.
$$
两份 Poisson 过程可共用强度的逐点最小部分；发生差异的概率至多剩余强度总和。于是把新增点对改成与所有大簇独立、强度核为 $\mathbb E W_\delta$ 的过程，另付 $C r^2\|k\|_\infty^2\delta\sqrt{\mathbb E Q_h}$。结合 (2)，这个原簇模型到确定点对模型的**整份记录总变差为 $O_{r,k,h}(\delta)$**。固定阈值上仅 $u_C>\delta$ 的簇仍需作为随机几何输入。平滑使强度核在普通 $L^1(T^2)$ 中可比较；这里没有对未模糊的全部格点位置声称同一总变差估计。

## 剩下的是哪两个跨格距量

令 $\mathcal H_{R,\delta}$ 为用 $r c_C g_C$ 产生并删去单点后的保留组之律，令
$S_R(z,z')=\mathbb E\sum_C g_C(z)g_C(z')$ 为原二点核经过上述位置变换和平滑后的密度，则
$$
 E_{R,\delta}(z,z')=S_R(z,z')
               -\mathbb E\sum_{u_C>\delta} c_C^2g_C(z)g_C(z')
$$
恰为新模型的确定点对核。若 $\mathcal A_R$ 是原平滑记录，则在任意起点 $R,S$ 上
$$
 d_{\rm TV}(\mathcal A_R,\mathcal A_S)
 \le C_{r,k,h}\delta+
       d_{\rm TV}(\mathcal H_{R,\delta},\mathcal H_{S,\delta})
       +\frac{r^2}{2}\|E_{R,\delta}-E_{S,\delta}\|_{L^1(T^2)}.       \tag{3}
$$
第一项含两端改模误差。后两项分别只使用大簇，以及普通二点函数与大簇的平均二次质量。式 (3) 的左边控制可识别场律的共同读取；右边的两个跨格距差仍须在临界格点模型上控制。
