# 单尺度的折叠壳费用、Coulomb 体场与平面接触

在三维最近邻 Ising 的临界无限自由态写

\[
q(k)=\langle\sigma_0\sigma_{ke_1}\rangle,\qquad
J_R=\sum_{k=0}^{R}(1+k)q(k),\qquad P_R=J_R/\sqrt R,\qquad
B_R=\sum_{|x|_\infty\le R}\langle\sigma_0\sigma_x\rangle^2 .
\]

若整数 \(R\to\infty\) 的某条子列满足 \(P_R\le A<\infty\)，则其方差归一体磁化场沿整条子列趋于同一个无质量 GFF，保留每个固定光滑混合矩。其厚壳穿越磁分量有统一的低质量尾界。在这样的子列上进一步抽取后，存在 \(\lambda,\zeta>0\) 使

\[
R^{3/2}q(R)\longrightarrow\lambda,\qquad
P_{\lfloor sR\rfloor}\longrightarrow
                     \lambda\sqrt{s}+\frac{\zeta}{\sqrt{s}}\quad(s>0),
\qquad \lambda\zeta\ge c>0 . \tag{1}
\]

这使 \(P_R\le A\) 的整数半径在对数坐标中至多成簇稀少出现。由此无条件得到 \(B_R/\log R\to\infty\)，其中 \(B_R=\sum_{|x|_\infty\le R}G(x)^2\) 是三维临界 bubble。若 \(q(r)=r^{-3/2}\ell(r)\) 且 \(\ell\) 为慢变函数，则 \(\ell(r)\to\infty\)。此前排除全尺度常数上包络只给 \(\limsup\ell(r)=\infty\)。

## 单尺度原格预算

MMS 与壳计数给 \(\chi_r\le C r J_r\)、\(J_r\ge c r^2q(r)\) 及 \(J_{tr}\le C(1+t)^2J_r\)（\(t\ge1\)，半径取整）。Duminil-Copin–Panis 的三维点态下界给

\[
q(r)\ge \frac{c}{\chi_{4r}+r\sum_{k\le4r}(k+2)q(k)}
       \ge \frac{c'}{rJ_r}\qquad(r\ge1). \tag{2}
\]

因此 \(P_R\le A\) 时 \(\chi_R\asymp_A R^{3/2}\)。下界来自 \(\chi_R\ge cR^3q(R)\)。在 \(0<\delta\le1\)、\(\delta R\ge1\) 时还得到

\[
\frac{\chi_{\lfloor\delta R\rfloor}}{\chi_R}\le C_A\delta,\qquad
R^{3/2}q(\lfloor tR\rfloor)\ge c_A(1+t)^{-3}\quad(t\ge1). \tag{3}
\]

前一界排除三维协方差在原点的接触质量。后一界用于排除有质量的远尾，两界均只在当前一列半径上使用。同一组比较及原二点梯度给核 \(R^{3/2}G(\lfloor Rz\rfloor)\) 在每个离原点的紧集上一致有界且等度连续。[Duminil-Copin–Panis，定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1) · [MMS、梯度及易感率比较](https://arxiv.org/html/1912.07973v4#S5)

## 用同一半径的四点界和壳筛分

取 \(n\) 为 \(R\) 的一个固定正比例。在 \(Q_n\) 的六个面折叠一份独立无源电流，保留未接至任一面的 \(D\subset Q_{n-1}\)。对含根的记录取原自由 Simon–Lieb 出口核，根未保留时费用置零。每条出界键 \(x\sim y\) 的期望通量至多常数乘六面之和，每面项是 \([G(x)-G(\theta x)]G(y-\theta y)\)。当 \(y\) 到该面距离至少 \(n/2\) 时，总费用至多 \(Cq(cn)\chi_{Cn}\)，其中 \(c>0\) 固定。若面距为 \(l\le n/2\)，原梯度使第一因子至多 \(C(l+1)q(cn)/n\)，另一因子至多 \(C q(l)\)（固定个边界层可直接用一）。每层有 \(O(n^2)\) 项。因此所有通量及短跳通量的期望分别满足

\[
\mathbb E m_D\le C q(cn)\big(\chi_{Cn}+nJ_{Cn}\big)\le C_A,\qquad
\mathbb E\!\sum_{|y|_\infty\le\delta n}p_D(y)
  \le C q(cn)\chi_{\lfloor\delta n\rfloor+1}
  \le C_A(\delta+n^{-1}). \tag{4}
\]

用到了 \(q(cn)\le C_A R^{-3/2}\)、\(J_{Cn}\le C_A\sqrt R\)。根未保留的概率至多 \(6q(2n)=o(1)\)。先固定充分小的 \(\delta>0\)，同时对 (4) 两项用 Markov 不等式，便可选一个含根的确定域，使总费用有界而短跳质量至多 \(1/2\)。这是原格单尺度结论，无需过去各尺度曾满足 \(q(k)\le C k^{-3/2}\)。[折叠逐键估计，式 (2.18)–(2.28)](https://arxiv.org/html/2404.05700v2#S2.SS2) · [停止核与所有清除余图的同域比较](stopped-shell-contact.md)

现固定足够厚的立方壳，把光滑非负体源 \(u,v\) 分别置于内核和壳外并留正余量。两个源先各归一为格点总重一，(2)–(3) 及 MMS 给 \(C(u,v)\asymp_{A,u,v}R^{-3/2}\)、\(V_v\le C_{A,v}R^{-3/2}\)。令 \(K\) 为按这两源的真实二点定价的一份源加真空电流的完整源分量，\(a_R=b_R^2R^3\asymp_A R^{-3/2}\)。在每个删点图，卷积迭代 (4) 已选核，把内端移为同一个壳源 \(g\)，\(\|g\|_2^2\le C_{A,u}R^{-3}\)。固定有限自由图先用清除恒等式及壳源方差耗散，随后在固定 \(R\) 耗尽，得到

\[
E_{Q_{uv}}\exp[-t a_R|K\cap S_R|]\le
           \min(1,C_{A,u,v,S}/\sqrt t)\qquad(t>0). \tag{5}
\]

完整分量、两源及稀疏时钟都是同一原测度上的对象。[有限图清除和逆矩的推导，式 (3)–(5)](stopped-shell-contact.md)

另一方面，\(\chi_R/R^{3/2}\) 有界，定性改进树图已使每个体场聚点高斯。(3) 排除三维接触项，所以实际有限强度清除与高斯线性预测的识别适用于这条子列。由 (5) 先取尺度极限再取 \(t\to\infty\)，每对这样的内外正源在给定壳内全部宏观磁化后都具有零条件协方差。原最近邻切点的正质量表示给其谱密度 \(F(|k|^2)\)，倒数是完全 Bernstein 函数。只要倒数存在跳跃部分，每两枚分离小球之间都有严格正的跳跃核。让两枚正源支撑在壳两侧的小球内，限制到只在这两个球中存活，一次跳跃已经给与 \(t\) 无关的正残差，和 (5) 矛盾。故倒数为 \(\alpha+\beta|k|^2\)。纯常数与无接触且有正远隔二点矛盾。若 \(\alpha,\beta>0\)，Yukawa 核指数衰减，与 (3) 对全部固定 \(t\ge1\) 的多项式下界矛盾。因此 \(\alpha=0,\beta>0\)，任一体极限都是由题面测试 \(\varphi\) 固定振幅的无质量 GFF。原场紧性及共同矩界给整条 \(P_R\le A\) 子列收敛。[定性改进树图，式 (5)](marginal-current-tree.md) · [体掩码的真实后验](volume-mask-prediction.md) · [正质量表示及双球一次跳跃下界，式 (2)–(5)](positive-shell-jump.md)

## 轴向尺度轮廓与出现频率

由 (2)–(3) 与 MMS，\(R^{3/2}q(R)\) 在两个仅依 \(A\) 的正常数之间。抽出它及 \(P_R\) 均收敛的进一步子列，前者极限为 \(\lambda\)。体场已是 Coulomb 核，局部一致的核抽取以及归一化标量 \(b_R^2R^{9/2}\asymp_A1\) 使

\[
R^{3/2}q(\lfloor tR\rfloor)\longrightarrow\lambda/t
\]

在 \(0<t<\infty\) 局部一致。归一化标量若有多个进一步极限，用 \(t=1\) 的 \(\lambda\) 即确定同一未归一核的振幅。于是 \((J_{\lfloor sR\rfloor}-J_R)/\sqrt R\to(s-1)\lambda\)，由避开原点的环上黎曼和直接得到。写 \(\zeta=\lim P_R-\lambda\)，得 (1) 的轮廓。把 (2) 的 \(r q(r)J_r\ge c\) 用在 \(r=\lfloor sR\rfloor\)，给 \(\lambda(\zeta+s\lambda)\ge c\)。令 \(s\downarrow0\) 得到 \(\lambda\zeta\ge c\)。特别地 \(\lambda,\zeta\) 均有依赖 \(A\) 的共同正下界。

给定 \(A\)，选常数 \(B>1\) 足够大使每个这种轮廓在 \(s\ge B\) 时都大于 \(A\)。对任一固定 \(D>B\)，充分大的两枚 \(P\le A\) 的整数半径之比均不在 \([B,D]\)。若有反例，取该比值的收敛子列及 (1) 的系数极限，轮廓在紧区间上一致，得到矛盾。将一段对数半径分割成长 \(\log D\) 的块，每块中这样的半径在对数坐标的跨度小于 \(\log B\)。各整数半径赋权 \(1/R\)，与相应对数区间长度的总误差在起始半径趋无穷时趋零。故任意固定 \(A\) 都有

\[
\limsup_{W\to\infty}\ \limsup_{T\to\infty}
\frac{1}{W}\sum_{\substack{e^T\le R<e^{T+W}\\P_R\le A}}\frac1R=0 .
\tag{6}
\]

确实上极限至多 \(\log B/\log D\)，再令 \(D\to\infty\)。通常的对数平均也取遍全部截止半径。对于每个固定 \(D>B\)，存在 \(T_0(A,D)\) 使上述每块估计在 \(T_0\) 之后有效。将 \([T_0,\log R]\) 分块，先令 \(R\to\infty\)，有限前缀和最后一块的权重除以 \(\log R\) 后均消失，再令 \(D\to\infty\)。这给通常的上对数密度为零。

再取任意 \(A\) 后令其趋于无穷，得 \((\log R)^{-1}\sum_{r\le R}P_r/r\to\infty\)。交换求和，并用 \(\sum_{k\le r\le R} r^{-3/2}\le C k^{-1/2}\)，即可把这个量上盖于 \(C[1+\sum_{k=1}^R \sqrt{k}\,q(k)]/\log R\)。由此和 MMS 可得

\[
\frac{1}{\log R}\sum_{k=1}^R \sqrt{k}\,q(k)\longrightarrow\infty,\qquad
\frac{1}{\log R}\sum_{k=1}^R\frac{\chi_k}{k^{5/2}}\longrightarrow\infty,
\qquad
\frac{B_R}{\log R}\longrightarrow\infty . \tag{7}
\]

第二项使用 \(\chi_k\ge c k^3q(k)\)。第三项利用 \((\sum_{k\le R}\sqrt{k}\,q(k))^2\le(\sum_{k\le R}k^2q(k)^2)(\sum_{k\le R}k^{-1})\)。MMS 的 \(G(x)\ge q(|x|_1)\) 且三维 \(\ell^1\) 球壳有至少 \(c k^2\) 个顶点，给 \(B_R\ge c\sum_{k\le R}k^2q(k)^2\)。式 (7) 是对全部整数截止半径的极限。

若 \(q(r)=r^{-3/2}\ell(r)\) 且 \(\ell(\lfloor tr\rfloor)/\ell(r)\to1\) 对每个固定 \(t>0\)，慢变函数的幂和比较给 \(J_R\sim 2\sqrt R\,\ell(R)\)。也可直接在 \([\delta R,R]\) 用慢变一致性作黎曼和，再用任一指数 \(0<\eta<1/2\) 的 Potter 界控制 \(k<\delta R\) 的尾。若 \(\ell(R)\) 有有界子列，则 \(P_R\) 在其上有界，(1) 的轴向原核给 \(q(2R)/q(R)\to1/2\)，与慢变前提的 \(2^{-3/2}\) 冲突。因此实际端点在此额外正则性下必须有 \(\ell(R)\to\infty\)。目前 (4) 的典型上界随 \(\ell(R)^2\) 增长，尚不能对这样的发散修正推出固定的壳筛分。

## 同一尺度的尖锐平面

有界 \(P_R\) 的体场虽趋于 GFF，同尺度直接取格点平面时有额外可检测的接触噪声。对任一固定平面 \(x_i=t\)，读 \(T^i_R(t,g)=b_R R\sum_{u\in\mathbb Z^2}g(u/R)\sigma_{(u,\lfloor tR\rfloor)_i}\)，\(g\) 为实光滑紧支撑测试。在 (1) 的子列进一步抽取后，任意固定有限组体源及尖锐平面源联合趋高斯。每个不同的坐标平面有其自己的正强度二维白噪声，独立于共同的体 GFF 及其余平面的噪声。每个平面观测的极限是体 GFF 在该处的通常迹，加上本平面的白噪声。

为见二点，缩放后的同层位移测度为 \(b_R^2R^4\sum_uG((u,0))\delta_{u/R}\)，有界窗内总质量受 \(C_A\) 控制，因为该和在半径 \(CR\) 内至多 \(C J_{CR}\)。离原点局部一致趋于同一 Coulomb 核的二维限制。另一方面平面半径 \(sR\) 内的未缩放质量至少 \(c J_{\lfloor sR\rfloor}-C\)，由 \(G((u,0))\ge q(2|u|_\infty)\) 按平面壳求和得到。配合 \(b_R^2R^4\asymp_A R^{-1/2}\) 和 (1)，先取 \(R\to\infty\) 再取 \(s\downarrow0\)，二维原点接触系数 \(\gamma\ge c_A\zeta>0\)。立方对称使其与坐标方向无关，平移使其与层高无关。不同固定平行平面有正法向距离。两个不同法向的平面，对于每个位移至多有 \(O(R)\) 对起点，故近对角费用至多 \(C b_R^2R^3\chi_{\delta R}\le C_A\delta\)。一体一面时每个位移至多 \(O(R^2)\) 对，同样由 (3) 支付。因而这些交叉二点只留下通常的 GFF 配对。

为将二点提升为实际联合律，可用所有固定源的非负绝对值包络 \(a_x\)，体项系数 \(O(b_R)\)，每枚平面项 \(O(b_R R)\)。有 \(\sum_x a_x=O_A(R^{3/4})\)。在固定倍数的源窗内，\(F(z)=\sum_xa_xG(z-x)\le C_A R^{-3/4}\)，因为一枚平面上的和至多 \(C J_{CR}\)，一枚体源上的和至多 \(C\chi_{CR}\)。窗外由滑动红外 \(F(z)\le C_A R^{1/4}/|z|\)。于是 \(\sum_z F(z)^4\le C_A\)。若某对端点相距至多 \(L\le R\)，用交叉的极小配对，将该部分四点缺陷上界为 \(C_A R^{-3/2}\sum_x a_x\sum_{|y-x|\le L}a_y\le C_A((L+1)/R)^2\)。其余部分用 (1) 型改进树图至多 \(C_A\varepsilon(L)\)。先送 \(R\to\infty\)，再送 \(L\to\infty\)，四阶缺陷消失。对原 Ising 线性组合用同一非负包络的 Wick 缺陷或 Lee–Yang 界，即得到联合高斯及固定阶混合矩收敛。[全分支原电流树图](marginal-current-tree.md)

这里识别了固定有限组平面的联合分布。正接触与通常 GFF 迹的均方时间连续性不同，三维体平均会消去这项额外噪声。它给出非平稳有界 \(P_R\) 尺度上必须存在的微观预测差异，方差归一的三维体磁化在这些尺度上仍为高斯。
