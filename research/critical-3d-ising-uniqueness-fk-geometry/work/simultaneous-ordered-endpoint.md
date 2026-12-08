# 真实超临界远点与温度同时取极限

在三维最近邻零场 FK–Ising 原律上，对 $\beta\ge\beta_c$ 写 $G_\beta(y)=\phi_\beta(0\leftrightarrow y)$，$n=|y|_\infty$。存在与 $\beta$ 无关的 $C$，使对每个单位格点方向 $e$ 及 $n\ge2$，
\[
               |\log G_\beta(y+e)-\log G_\beta(y)|\le C\,\frac{\log^2(2+n)}{n}.            \tag{1}
\]
因此在任意 $\beta_j\to\beta_c$、$\beta_j\ge\beta_c$ 和 $|y_j|\to\infty$ 上，对实际确定的终端有
\[
                \phi_{\beta_j}(\,\cdot\mid0\leftrightarrow y_j)
                          \ \longrightarrow\ \nu
                \quad\text{在每个固定有限键窗上}.                            \tag{2}
\]
可同时读出任意趋远区域的全部外部边和全局同簇分划，并在局部全变差中与根环境分离。端点距离可以任意穿过超临界的热转折尺度。对两个端点各自的固定局部窗，它们的联合极限尤其是两份独立的临界 IIC。以下在原格点上证明 (1)，同时保留二阶差分的独立估计。

## 一阶差分由二阶差分和正性控制

记 $q(j)=G_\beta(je_1)$、$v(j)=G_\beta((j,b))$，$b\in\mathbb Z^2$。沿第一轴有正收缩转移算子 $T$ 和等范自旋向量 $\xi_0,\xi_b$，使
\[
 v(j)=\langle\xi_0,T^j\xi_b\rangle,\qquad
 \langle\xi_0,T^j\xi_0\rangle=\langle\xi_b,T^j\xi_b\rangle=q(j).
\]
这个格点反射正性表示在有序相仍成立，也允许 $T$ 有本征值一。可先取有限横向环面及无限纵向圆柱：相邻层转移矩阵是层内正对角权对若干 $2\times2$ 矩阵 $(e^{\beta st})_{s,t=\pm1}$ 的张量积作对角共轭，故为正定；再除以最大特征值，即为正收缩。用 Perron 向量插入一层上的单点自旋得到上述矩阵元。横向体积趋无穷时，平移不变的零场极限的偶关联等于原模型偶关联，见 [Raoufi 的平移不变 Gibbs 态定理](https://arxiv.org/abs/1710.07608)。对每组有限横向点的矩阵谱测度在 $[0,1]$ 上取弱极限并对角化，得到上式的共同谱表示。这也是 [Aizenman–Duminil-Copin，命题 5.3、5.9 的转移矩阵论证](https://arxiv.org/pdf/1912.07973)。

写 $q(\infty)=\lim_{j\to\infty}q(j)$，等于 $\xi_0$ 在 $T=1$ 谱子空间的平方范数。对 $n/2\le j\le3n/2$、$l=\lfloor n/4\rfloor$，谱演算和 Cauchy–Schwarz 给
\[
 \begin{split}
 |\Delta^2 v(j)|
 &\le \sup_{0\le\lambda<1}\lambda^{j-l}(1-\lambda)^2
                              [q(l)-q(\infty)]\\
 &\le C n^{-2}[q(l)-q(\infty)] .                                             \tag{3}
 \end{split}
\]
在 $T=1$ 的投影上二阶差分严格为零，故两侧向量在 Cauchy–Schwarz 中已各自去掉该投影。

说明下文所用的有序侧界 $q(l)-q(\infty)\le C/(1+l)$。正相磁化记为 $m_+(\beta)$，截断关联 $H(x)=G_\beta(x)-m_+(\beta)^2$ 非负，由正相 GKS 即得。其谱测度由 $C|p|^{-2}\,dp$ 上盖，对 $\beta\ge\beta_c$ 常数统一。事实上，在零场周期盒内 [红外界 (5.8)–(5.10)](https://arxiv.org/pdf/1912.07973)在所有非零 Fourier 模式上成立，系数为 $C/\beta$。取体积极限后，离零的谱仍受同一密度支配；全部可能的余项为零点原子。该原子质量为 $m_+^2$，因为零场周期态与遍历的正相具有相同偶关联，且正相空间平均自旋在 $L^2$ 趋于 $m_+$。于是 $H$ 的谱满足所称界。对 $B_r$ 内的自旋和，谱积分在 $|p|\le1/r$ 处由 $C r^6\int_{|p|\le1/r}|p|^{-2}\,dp$ 控制，其外由 $C r^2$ 乘窗指标的平方 Fourier 范数控制。所得正相方差至多 $C r^5$。取 $r$ 为 $l$ 的小固定倍数使 $2dr\le l$；MMS 轴向比较给所有 $x,y\in B_r$ 有 $G_\beta(x-y)\ge q(l)$，故 $q(l)-m_+^2\le C r^5/|B_r|^2\le C/l$。又 $q(\infty)\ge m_+^2$。代入 (3) 得 $|\Delta^2 v(j)|\le C n^{-3}$。

在 $|b|_\infty\le n+O(1)$，有 $v(n)\ge G_{\beta_c}((n,b))\ge c n^{-2}$。前者为耦合 GKS，后者是临界的 Simon–Lieb 及 MMS 下界，见上文所引 [Aizenman–Duminil-Copin，推论 5.8](https://arxiv.org/pdf/1912.07973)。对 $1\le t\le n/3$，沿正、反方向用离散 Taylor 求和，并用 $v(n\pm t)\ge0$，得
\[
 |\Delta v(n)|\le v(n)/t+C t/n^3.
\]
取 $t=\lfloor\sqrt n\rfloor$，除以 $v(n)$ 即得沿长轴的相对差分界 $C/\sqrt n$。若长轴坐标固定地平移 $\pm d$，横向坐标仍至多为新长轴长度加 $O(d)$，同一估计给有限串相邻值两两之比为 $1+O(n^{-1/2})$。选取 $y$ 的一个绝对值最大坐标作长轴，再用 MMS 镜面对角比较，将其它坐标一步差的绝对值上盖于 $v(n-d)-v(n+d)$，见同文 (5.50)。刚证的有限串估计以原 $v(n)$ 为分母上盖这个差，故得每个方向的 $C/\sqrt n$ 相对界。沿格点路求和还给
\[
 \sup_{\beta\ge\beta_c,\ |s|_1\le l}
       \left|\log\frac{G_\beta(y-s)}{G_\beta(y)}\right|
       \le C l/\sqrt n\qquad(0\le l\le n/2).                                \tag{4}
\]

## 单调性与复时间转移给出的对数改进

在 $j\ge0$ 的整数上 $0\le v(j+1)\le v(j)$。确实，取垂直第一轴且经过 $j+1/2$ 的反射面，原点和 $(j,b)$ 在同侧；反射后 $(j,b)$ 变为 $(j+1,b)$。这是任意横向偏移都可用的 [MMS 反射比较 (5.2)](https://arxiv.org/pdf/1912.07973)。另一方面，转移算子的谱演算给右半平面上的解析函数 $v(z)=\langle\xi_0,T^z\xi_b\rangle$，谱点零的贡献规定为零。由单个 Ising 自旋平方等于一，$|v(z)|\le1$ 对 $\Re z>0$ 成立。

令 $a=\lfloor n/4\rfloor$，$c=n+a/2$。在 $[n,n+a]$ 上用 $c$ 处 Taylor 多项式 $P$ 近似 $v$。以 $n/2$ 为 Cauchy 半径，截断到次数 $l=\lceil C_0\log(2+n)\rceil$ 时，全区间的余项至多 $\sum_{j>l}(a/n)^j\le n^{-5}$，适当放大 $C_0$ 即可。各整数节点上 $|P|\le v(n)+n^{-5}$。在这个长 $a$ 的区间，经典 Markov 多项式不等式给 $\|P'\|_\infty\le(2l^2/a)\|P\|_\infty$（$P$ 在实轴实值）。每一点距某个整数节点至多 $1/2$，故
\[
 (1-l^2/a)\|P\|_\infty\le v(n)+n^{-5},\qquad
       \|P\|_\infty\le 2[v(n)+n^{-5}]
\]
对充分大 $n$ 成立。将 $v(n),v(n+1)$ 都换成 $P$ 并用导数界，得
\[
 \frac{|v(n+1)-v(n)|}{v(n)}
 \le C\frac{l^2}{n}\left(1+\frac{n^{-5}}{v(n)}\right)
              +\frac{2n^{-5}}{v(n)}
 \le C'\frac{\log^2(2+n)}{n} .
\]
这里仅需有序侧的临界多项式下界 $v(n)\ge c n^{-2}$，不需要上一节的红外估计。对长轴的固定个邻接点使用同一界，再用上节的对角反射比较，便得 (1) 对任意方向成立。于是 (4) 的右端进一步降为 $C l\log^2(2+n)/n$（此处 $l$ 表示位移上界），包括 $o(n/\log^2 n)$ 的所有平移。这一论证在具有临界多项式下界的其它固定维数同样有效，只需增加 Taylor 截断常数。

## 有限缓冲区及任意确定终端

在[超临界 IIC 识别](rooted-limit-selection.md)的有穷图证明中改用单一终端 $y_j$。对每一 $j$ 先耗尽自由盒。选定固定的 $u,v,z$ 及有限组缓冲半径后，(4) 使所有 $G_{\beta_j}(y_j-u)/G_{\beta_j}(y_j)$ 均趋一，$G_{\beta_j}(u-v)\to G_{\beta_c}(u-v)$。于是该文 (2) 的权重均值、二阶上界与局部换源误差 (3) 给出相同的极限，只须将原来的终端环带平均换为这个实际的 $y_j$。每个固定 $u$ 的源律先传到临界，再放大 $u$ 的最小距离，用 Panis 远点 IIC 的内窗收敛定理即得 (2)。[超临界内外混合证明](supercritical-exterior-mixing.md)的外部切换也只额外使用该文 (3) 中同样的固定平移比。故在任何趋远外区，完整外部边配置与根窗渐近独立；用极限的单端性绕开固定内盒，外部各顶点的全空间分划也可一起保留。最后，将外部测试取为 $y_j$ 周围的窗；平移到 $y_j$ 为根同样适用 (2)，就得到两个端点的独立 IIC 边际。

从无序侧趋近时 [Panis 定理 2.5 及 (3.8)](https://arxiv.org/html/2406.15243v2#S3.SS1) 已给任意远终端的条件局部律。对轴向终端还可在此直接检验缓冲区所需的二点比，包括 $n\gg\xi(\beta)$。正收缩的轴向矩序列 $q_\beta(j)$ 对数凸，故对任意固定 $l$ 及 $n_j\to\infty$ 有
\[
 1\ge q_{\beta_j}(n_j+1)/q_{\beta_j}(n_j)
       \ge q_{\beta_j}(l+1)/q_{\beta_j}(l)
       \longrightarrow q_{\beta_c}(l+1)/q_{\beta_c}(l).
\]
临界的多项式下界及对数凸性使右侧随 $l\to\infty$ 趋一，对从任意侧趋近的 $\beta_j\to\beta_c$ 都成立。若 $y_j=n_j e_1+O(1)$，对每个固定平移 $s$，MMS 将 $G_{\beta_j}(y_j-s)$ 夹在 $q_{\beta_j}(n_j\pm C_s)$ 之间，两端之比趋一。因此同一有限缓冲区证明在这种几何中只需轴向对数凸性、MMS 及临界的二点下界。
