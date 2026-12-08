# 两个正交镜面的对边混合差

在关于两个正交坐标站点面 $P_1,P_2$ 都对称的自由盒中，记反射为 $R_1,R_2$。取 $x,y\in P_2$ 同处 $P_1$ 的一个开半空间，$z,w\in P_1$ 同处 $P_2$ 的一个开半空间，选取相应半空间作正侧。将 $x$ 替换为 $R_1x$，将 $z$ 替换为 $R_2z$，可分别独立改变两条对边；四条交叉边的距离在四种构型中都不变。记 $\delta_1$ 与 $\delta_2$ 为各自正侧值减镜面值，则有
\[
 \delta_1\delta_2 S_4(x,y,z,w)
 =\tfrac14\left\langle
 (\sigma_x-\sigma_{R_1x})(\sigma_y-\sigma_{R_1y})
 (\sigma_z-\sigma_{R_2z})(\sigma_w-\sigma_{R_2w})
 \right\rangle \ \ge 0.                                                \tag{1}
\]
因 $R_1$ 固定 $z,w$，$R_2$ 固定 $x,y$，交换正负侧平均各产生一个 $1/2$，给出等式。非负性需要同时跟踪两个反射。

对反射群 $\mathbb Z_2^2$ 的每个四点轨道，取正象限代表 $p$；以 $\sigma_{ab}=\sigma_{R_1^aR_2^b p}$ 记四个符号，置
\[
 c_{ij}=\tfrac14\sum_{a,b=0}^1 (-1)^{ia+jb}\sigma_{ab},\qquad i,j\in\{0,1\}.
\]
在所有轨道统一将 $c_{11}$ 换号。均匀独立自旋下，每个轨道的局部单项式在新变量中均有非负均值。事实上，若四个原符号的乘积为正，则恰有一个 Fourier 分量为 $\pm1$，其余为零。若乘积为负，则原四个 Fourier 分量均为 $\pm1/2$，其符号积为负；换号使之为正，八种积正的符号型等概率。该支下单项式的均值在四个幂次奇偶相同时为正，其余为零。两点的墙轨道只有和、差两种分量且恰一个为 $\pm1$；交线上为一个符号，仍有单项式非负均值性质。

盒中每一轨道边的相互作用为同一字符的相邻分量乘积之和，系数非负：在正象限代表边上的平移反射求和后，字符正交性消去不同字符，墙上缺失的字符取零。最近邻站点镜面不容许一条边跳过墙，故可在闭正象限选择同时为两个正代表的端点。全局改变 $c_{11}$ 的符号保留同字符乘积。将所有边的指数因子按幂级数展开，均匀参考测度下先逐轨道积分，每个系数都非负，配分函数严格为正。因此 Gibbs 期望下任何这些变量的单项式也有非负均值。(1) 右边只含墙上的 $c_{10}$ 与 $c_{01}$，换号选择不改变它。这是对原模型的有限盒证明；可先取盒极限，再按分离点输入沿指定格距子列取极限。一次刚体旋转传递至任意正交镜面对。

特别地，写 $g_{ij}=A|x_i-x_j|^{-2\Delta}$，$U=H-S_4$ 为 Wick 缺口。在非共面四面体中，若面 $xzw$ 与面 $zxy$ 沿 $xz$ 的二面角是直角，则
\[
 \partial_{g_{xy}}\partial_{g_{zw}}S_4\ge0,
 \qquad
 \partial_{g_{xy}}\partial_{g_{zw}}U\le1.                                \tag{2}
\]
取 $P_1=xzw$、$P_2=zxy$。在 $P_2$ 内将 $x$ 朝与 $y$ 同侧的 $P_1$ 法向微移，在 $P_1$ 内将 $z$ 朝与 $w$ 同侧的 $P_2$ 法向微移，再镜像这两处微移。四个角点可作为六条边变量中以 $g_{xy},g_{zw}$ 为坐标的矩形，其中另四个坐标共同且趋于原值。$y,w$ 到相应镜面的正距离保证两条 $g$ 增量非零。除以增量之积，以局部实解析性取极限即得第一式；$H$ 的相应混合偏导为一。该结果约束一条边的响应怎样随另一条边改变；尚未给出反演所需的两条归一化一阶响应相等。

有限盒中的论证只使用坐标站点面和同一盒上的两个反射，作用于三个可能的对边配对中的任意指定一组；对未满足相应正交条件的那组对边没有声称导数符号。连续步骤先以乘上共同四次归一化的 (1) 取分离点极限，再在连续空间内取两组微移趋零，不在格点上对间距求导。四个交叉边在矩形各角一致，例如从 $x$ 到 $z$ 的距离在任何角点都是同一个值，因为 $z,R_2z\in P_1$，$x,R_1x\in P_2$。两个内积正向的二点差严格为正来自已接入的 Riesz 核。各角点附近的六边坐标可用正定 Gram 矩阵局部解出；所以对解析函数的混合矩形差应用两次微积分基本定理即可。共同归一化、分离点解析性和 Euclidean 不变性按[单元基础](../input/foundation.md)采用。单镜面的响应区间见[四端点绕对边转动时的比较](hinge-comparison.md)。上述正系数展开沿用铁磁矩不等式的经典方法；两个镜面的变量变换及符号选择已在文内证明。[Ginibre, General formulation of Griffiths' inequalities (1970)](https://doi.org/10.1007/BF01646537)

## 额外磁源与高阶矩

令 $\Gamma=\langle R_1,R_2\rangle$，对任意站点 $u$ 置 $\bar\sigma_u=\frac14\sum_{\gamma\in\Gamma}\sigma_{\gamma u}$。它正是相应轨道的 $c_{00}$，在两站点及单站点轨道也成立。因此 (1) 的四个差自旋乘上任意多个 $\bar\sigma_{u_j}$，联合期望仍非负；这些额外因子在平均产生 $1/4$ 的步骤中保持不动。对任意 $m\ge0$ 得到
$$
 \delta_1\delta_2\left\langle\sigma_x\sigma_y\sigma_z\sigma_w
                       \prod_{j=1}^m\bar\sigma_{u_j}\right\rangle\ge0 .
$$
取有限个分离的轨道后即可逐点通过连续极限。在线性磁源的语言中，令 $h_j$ 为非负、光滑紧支、对两个反射不变的测试。以 $\mathcal Z_X(\mathbf t)$ 表示带四个固定自旋插入的**未归一化**磁矩母函数，即按候选的分离 Schwinger 函数，将四个端点与 $\exp(\sum_jt_j\Phi(h_j))$ 的幂级数积分。每个积分变量都可先取轨道平均，故 $\delta_1\delta_2\mathcal Z_X(\mathbf t)$ 的全部 Taylor 系数非负。级数在任意固定参数紧集绝对收敛：对 $m$ 个积分变量用 Ising 配对上界，每个固定点到源的卷积有界，源间配对积分有限，固定四点保持分离。偶数 $m$ 的总量至多 $C^{m+4}(m+3)!!$，指数级数的 $m!$ 吸收这一增长，奇数项为零。碰撞集由入口的配对可积上盖处理。由此得到所有非负参数上、任意阶混合偏导的符号，也得到除以相同正配分函数后的倾斜四点混合反射差非负。偏导数的符号指除法前的泛函。

若 Kelvin 反演中心位于两平面交线，它与两次反射交换；同一反射轨道内的源权重相同。非负对称源因而可在反演前后分别应用此不等式（取支撑避开反演中心）。两侧的混合差各有符号，其相等仍需独立估计。

## 另一侧符号在原格上失败

在有限盒 $(\{-1,0,1\})^2\times\{0,1\}$ 取全部最近邻边、单位耦合和自由边界，取 $P_1=\{x_1=0\},P_2=\{x_2=0\}$。端点依次为 $(1,0,0),(1,0,1),(0,1,0),(0,1,1)$。记 $A=(\sigma_x-\sigma_{R_1x})(\sigma_y-\sigma_{R_1y})/4$，$B=(\sigma_z-\sigma_{R_2z})(\sigma_w-\sigma_{R_2w})/4$。于是 $\delta_1\delta_2 S_4=4\langle AB\rangle$，$\delta_1\delta_2 H=4\langle A\rangle\langle B\rangle$（两个交叉配对在镜像下均不变）。在此盒内对**任何** $\beta>0$ 都有 $\langle AB\rangle>\langle A\rangle\langle B\rangle$。因此直接把 (1) 的非负号施于 $U$ 会失败，且失败并不依赖把温度从 $\beta_c$ 改至某个专门值。此有限盒现象只排除对所有盒使用该符号；无限体积连续导数的另一侧仍待研究。

以下给出可复算的整数证书。若 $m$ 为 33 条边中自旋相等的边数，令 $v=e^{2\beta}-1$；去掉共同因子后，每个构型的权重是 $(1+v)^m$。记 $Z_F(v)=\sum_\sigma F(\sigma)(1+v)^{m(\sigma)}$。枚举 $2^{18}$ 个构型求 $P=Z_1Z_{AB}-Z_AZ_B$，其 $v^0$ 至 $v^5$、$v^{59}$ 至 $v^{66}$ 系数为零，$v^6$ 至 $v^{58}$ 系数全部严格正；首末非零系数分别为 $2684354560$、$64$。具体可运行以下标准库代码。

```python
from itertools import combinations, product
from math import comb

sites = list(product(range(-1, 2), range(-1, 2), range(2)))
edge = [(i, j) for i, j in combinations(range(18), 2)
        if sum(abs(a-b) for a, b in zip(sites[i], sites[j])) == 1]
idx = {p: i for i, p in enumerate(sites)}
hist = [[0] * 34 for _ in range(4)]
for sig in product((-1, 1), repeat=18):
    m = sum(sig[i] == sig[j] for i, j in edge)
    a = ((sig[idx[1, 0, 0]] - sig[idx[-1, 0, 0]]) *
         (sig[idx[1, 0, 1]] - sig[idx[-1, 0, 1]])) // 4
    b = ((sig[idx[0, 1, 0]] - sig[idx[0, -1, 0]]) *
         (sig[idx[0, 1, 1]] - sig[idx[0, -1, 1]])) // 4
    for row, val in zip(hist, (1, a, b, a*b)):
        row[m] += val
Z, ZA, ZB, ZAB = [
    [sum(row[m] * comb(m,k) for m in range(k,34)) for k in range(34)]
    for row in hist
]
coef = [sum(Z[i]*ZAB[k-i] - ZA[i]*ZB[k-i]
            for i in range(max(0,k-33), min(k,33)+1)) for k in range(67)]
assert all(c >= 0 for c in coef)
assert [k for k,c in enumerate(coef) if c] == list(range(6,59))
assert (coef[6], coef[58]) == (2684354560, 64)
```

## 每组交比上的必要凸性

令 $p=g_{xy}g_{zw}$，$q=g_{xz}g_{yw}$，$r=g_{xw}g_{yz}$。按[对边等长代表的构造](antipodal-comparison.md)，对于严格 Ptolemy 三角不等式对应的每一组 $(p,q,r)$，在具有这三个配对积、每条边与其对边等长的四面体上读取原候选的 $S_4$，记为 $F(p,q,r)$。这三个数还固定了总尺度。$F$ 在该开域实解析，且共同比例缩放使 $F$ 一次齐次。四点协变恰要求任意一般构型的 $S_4$ 等于 $F(p,q,r)$：相同交比的四点由 Möbius 变换联系，三个配对积及 $S_4$ 在协变时取得相同的权。

每个这样的交比都能在式 (2) 的直二面角处实现。先用几何反演送 $x$ 至无穷远，取 $z'=e_3$。剩余两点形成的三角形 $z'y'w'$ 的边长比确定交比。设从 $z'$ 至 $y',w'$ 的两向量长为 $a,b>0$、夹角为 $0<\theta<\pi$。可选
$$
 y'=e_3+a(\sin\alpha,0,\cos\alpha),\qquad
 w'=e_3+b(0,\sin\beta,\cos\beta),\qquad
 \cos\alpha\cos\beta=\cos\theta .
$$
取 $\cos\alpha=\sqrt{|\cos\theta|}$、$\cos\beta=\operatorname{sgn}(\cos\theta)\sqrt{|\cos\theta|}$ 即可，两水平分量均非零。以原点为中心反演，得 $x=0,z=e_3$，另两点分别落在两个互相垂直的坐标面内。共同比例伸缩再恢复指定的 $p,q,r$。这个构造只涉及点位，不需要对场作共形假设。

若四点协变，把 $S_4=F(p,q,r)$ 在此直角构型代入 (2)，以 $g_{xy},g_{zw}$ 为两个独立变量，便有
$$
 \partial_p F+p\,\partial_p^2 F\ \ge 0,\qquad
 \frac{\partial^2}{\partial(\log p)^2}F(p,q,r)\ge0.           \tag{3}
$$
重标号给出另外两种配对的同一结论。因此只用对边等长的实际四点读数，就可以检验每组非退化交比上的三个对数方向凸性。式 (3) 只对单个对数变量求二阶导数。证明未给出三变量 Hessian 的正半定性。

还有一个有限读数的下界。取式 (1) 的任一矩形，四角记作 $X_i$，在每个角配上具有相同配对积的对边等长代表，读数为 $F_i$。若 $\delta_1\delta_2 F=-\eta<0$，则
$$
 \max_i |S_4(X_i)-F_i| \ \ge \eta/4 .                       \tag{4}
$$
因为原候选的 $\delta_1\delta_2 S_4\ge0$。在 (3) 的任何严格反例处，上述直角代表及充分小的两个微移就给出 (4) 的矩形。目前没有测得临界候选的严格反例。
