# 真实 FK 接触点对在缩小空间半径上的自平均

取原三维临界自由 FK，$R=1/a$ 为实尺度，$1\le r\le R$ 为格点长度，$\chi_r=\sum_{|z|_\infty\le r}G(z)$。固定紧支光滑权 $h_x=b(1/R)h(x/R)\ge0$，共同比例满足 $b(1/R)^2\asymp1/(R^3\chi_R)$。对每个格距可选不同的确定探针 $|k(x,y)|\le1$，定义真正的近对连通量
$$
 M_{R,r}(k)=\sum_{|x-y|_\infty\le r}h_x h_y k(x,y)\mathbf1_{\{x\leftrightarrow y\}} .
$$
其中连通性在整张原图上判定。对所有上述尺度，
$$
 \left\|M_{R,r}(k)-\mathbb E M_{R,r}(k)\right\|_2
 \le C_h\,\frac rR\,\frac{\chi_r}{\chi_R}.
 \tag{1}
$$
$k=1$、$h$ 在一固定开球上严格正时，均值与 $\chi_r/\chi_R$ 可比，因此相对均方根误差至多 $C_h r/R$。在同一原 FK 样本上，沿 $R_j$、$r_j$ 满足 $\sum_j(r_j/R_j)^2<\infty$ 的任意序列，相对于 $\chi_{r_j}/\chi_{R_j}$ 的误差几乎处处趋零。

对任意固定紧支光滑探针 $f,g$，把 $h_xh_y k$ 换作 $b(1/R)^2 f(x/R)g(y/R)$，记结果为 $M_{R,r}(f,g)$。一阶 Taylor 和格点 Riemann 和给
$$
 \left\|\frac{M_{R,r}(f,g)}{b(1/R)^2R^3\chi_r}
                  -\int_{\mathbb R^3} f(x)g(x)\,dx\right\|_2
 \le C_{f,g}\frac rR .
 \tag{2}
$$
故即使实际接触部分的量级本身趋零，原近对核在其自身的确定质量归一化后仍趋于白噪声协方差。这个量对整簇中的点对作空间截断；簇的其它位置仍可在远处。(2) 本身没有分割颜色或选出独立的白噪声场。

## 原格点协方差

对四个格点（允许重复），Edwards–Sokal 条件着色给
$$
 0\le\operatorname{Cov}_{\rm FK}
  (\mathbf1_{\{x\leftrightarrow y\}},\mathbf1_{\{z\leftrightarrow w\}})
 \le\operatorname{Cov}_{\rm spin}(\sigma_x\sigma_y,\sigma_z\sigma_w)
 \le G(x-z)G(y-w)+G(x-w)G(y-z).
 \tag{3}
$$
第一个不等式是 FK 正关联；中间差是给定键后两个颜色乘积的协方差期望。其条件协方差非负，因为两个相同的非平凡符号单项式给 $1$，不同的符号单项式正交，而常数项给零。最后用零场四点 Lebowitz 不等式。

把首端 $x$ 限制在边长 $\lfloor r\rfloor$ 的格盒 $B$，余端 $y$ 必在固定扩大盒 $B^*$ 内。将所得近对量记 $M_B$。令 $v=b(1/R)^2r^3\chi_r$。对两盒 $B,B'$，用 (3)、绝对点权及两个保护盒得
$$
 |\operatorname{Cov}(M_B,M_{B'})|\le C K_{BB'}^2,\qquad
 K_{BB'}=b(1/R)^2\sum_{x\in B^*,\,z\in(B')^*}G(x-z)
 \le C v\min(1,r/d).
$$
$d$ 为中心距，$d=0$ 时取括号为一。邻盒用方差的 Cauchy–Schwarz 与盒磁化率比较，远盒用[滑动红外界](free-box-screen.md) $G(z)\le C\chi_r/(r^2|z|)$。盒数至多 $C(R/r)^3$；每盒第 $l$ 层另有 $O(l^2)$ 盒，而协方差权至多 $C v^2/l^2$。求和给总方差至多 $C v^2(R/r)^4$，开方即 (1)。在 (2) 的均值计算中，将 $g((x+z)/R)$ 换成 $g(x/R)$ 是相对 $O(r/R)$ 的绝对归一化误差，余下的求和误差是 $O(R^{-1})$。这里不需 $f,g$ 的积分正。

## 同一小质量簇内的多次空间取样

用正窗的簇质量 $u_C=\sum_{x\in C}h_x$ 与概率形状 $\nu_C=u_C^{-1}\sum_{x\in C}h_x\delta_{x/R}$。任取 $m\ge2$ 及 $|k|\le1$，只要 $k$ 支撑在至少一指定端点对相距 $\le r/R$ 上，原全簇观测 $Z=\sum_C u_C^2\nu_C^{\otimes m}(k)$ 满足
$$
 \mathbb E|Z-\mathbb EZ|
 \le C_{h,m}(r/R)^{1/2}(\chi_r/\chi_R)^{1/6}.
 \tag{4}
$$
对质量至多 $\delta$ 的簇用[确定的终端形状估计 (7)](deterministic-fk-dust.md)，中心化 $L^1$ 至多 $C_m\delta$。大质量部分的平均绝对值至多 $\delta^{-2}\mathbb E\sum_{C,B}u_C^2 a_{CB}^2$，其中 $a_{CB}=\sum_{x\in C\cap B^*}h_x$；这里已对指定近端对之外的坐标积分。任意两个非负源的[混合单簇四点界 (1)](fk-response-law.md)给每盒期望至多 $C\sqrt v K_{Bh}$，其中 $K_{Bh}=\mathbb E\sum_Ca_{CB}u_C$。保护盒重数有界，故 $\sum_B K_{Bh}\le C\mathbb E\sum_Cu_C^2\le C_h$。两种误差相加后用 $\delta=v^{1/6}$ 得 (4)。对 $m>2$，归一化形状使其余端点可读取同一远伸簇的整体质量分布。对纯近对的相对量宜直接使用 (1)。

## 近点与远点共处的尺度占比

固定 $\rho>0$ 及任何 $s_j\downarrow0$，在几何网格 $R_j=2^j$ 的同一原 FK 样本读取
$$
 A_j=\sum_C u_{j,C}^2\,
  \nu_{j,C}^{\otimes2}(|x-y|_\infty>\rho)\,
  \nu_{j,C}^{\otimes2}(|x-y|_\infty\le s_j).
$$
则 $N^{-1}\sum_{j\le N}A_j\to0$ 几乎处处且在 $L^1$ 中成立。这是同一簇两次独立点对抽样的乘积；不限制簇中心或直径。

取任意前缀子列的场律与质量形状记录的联合经验极限。后者指在前缀内均匀选择尺度并抽取原 FK 几何；[形状强度的紧性](deterministic-fk-dust.md)给联合提取。给定场律坐标 $\mu$，完整形状强度的二点平均就是 $\mu$ 的二点函数乘原窗双点权，因为这一步恒等在每个原尺度成立，连续双点测试与共同矩界使之传递。由[场律经验极限分类](logarithmic-selection.md)，几乎每个 $\mu$ 是纯白噪声或无接触切线。前者的完整协方差支撑在对角，故其平方质量几乎每份形状均为 Dirac；后者协方差对角质量为零，故其平方质量几乎每份形状均无原子。用连续函数从上控制远对指示（在距离 $\le\rho/2$ 时为零），再以支撑在距离 $\le2s$ 的连续函数控制 $s_j\le s$ 的近对指示。先取经验极限，再令 $s\downarrow0$，两种场分支的乘积均为零。于是原 $A_j$ 的平均期望趋零。

对逐样本结论，$\nu\mapsto\nu^{\otimes2}(F)\nu^{\otimes2}(F')$ 的 TV-Lipschitz 常数对所有可测 $F,F'$ 一致。由[两窗标记的距离估计 (2)、(4)](fk-response-law.md)，中心化平均方差至多 $C/N$。在 $N=l^2$ 上使用 Borel–Cantelli，再由 $A_j\ge0$ 及相邻平方之比趋一填满间隙。该原格点结论说明完整簇提取白噪声的形状障碍在对数平均中消失；它仍允许个别格距子列具有同时含原子和分散质量的终端形状。
