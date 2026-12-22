# 下端点的 Coulomb 尺度与尖锐时间切片

取三维最近邻 Ising 临界无限自由态，令 \(q(r)=G(re_1)\)、\(\chi_r=\sum_{|x|_\infty\le r}G(x)\)、\(p_*=\liminf_{r\to\infty}[-\log q(r)]/\log r\)。设 \(\varphi\ge0\) 为本单元固定的非零归一化测试，\(\Psi_R(f)=b_R\sum_x f(x/R)\sigma_x\)，其中 \(\operatorname{Var}\Psi_R(\varphi)=1\)。

若 \(p_*=1\)，存在整数 \(N_j\to\infty\) 和集合 \(A_j\subset[2j,N_j-2j]\cap\mathbb Z\)，满足 \(|A_j|/N_j\to1\)。对任取 \(n_j\in A_j\)、\(|r_j-n_j|\le j\)，以及该层内任一整数 \(2^{r_j}\le R_j\le2^{r_j+1}\)，实际场 \(\Psi_{R_j}\) 及其全部固定阶光滑混合矩都收敛到方差归一的无质量 Gaussian free field（GFF）。三轴上空间抹平、时间尖锐的固定有限组插入也收敛，允许插入同层或跨不同方向。所有这些尺度同时保有直至原格的近平方易感率上界。相应整数半径在截止 \(2^{N_j}\) 处的对数占比趋一。

单条精确 GFF 子列的存在已有证明。旧库在 \(\limsup \log\chi_R/\log R=2\) 下直接得到 Coulomb 协方差并证明场高斯。旧库还证明，对于任一给定子列，\(\chi_{2R}/\chi_R\to4\) 等价于整个子列上光滑场的 GFF 收敛。以下增加的是占比、长双侧窗口、同一批尺度上对所有微观历史的控制，以及尖锐时间磁化的结论。旧库的旋转结论针对每个原场切点的协方差，从三轴及格点镜面对称证明。正质量表示允许接触项，Coulomb 强制高斯使用格点 OS 正性及 Ising 的四点极小配对界。上述两步均适用于方差归一场，所换的正标量在式 (5) 中显式给出。[任意切点的协方差旋转](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md#application-to-arbitrary-ising-tangents) · [正质量表示，式 (4)](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/radial-mass-representation.md#positive-mass-representation) · [二次增长与 Coulomb 强制高斯](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md#the-quadratic-upper-growth-branch) · [单次比率，式 (18)](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md#one-scalar-saturation-determines-the-field-limit)

## 易感率的平均对数损失

写 \(S_n=2^{-2n}\chi_{2^n}\)、\(\ell_n=-\log_2 S_n\)，并记

\[
d_n=\ell_n-\ell_{n-1}=\log_2\frac{4\chi_{2^{n-1}}}{\chi_{2^n}} .
\]

MMS 给 \(q(|x|_1)\le G(x)\le q(|x|_\infty)\)。固定 \(a<p_*\)，外壳上界 \(q(r)\le C_a(1+r)^{-a}\) 给 \(\chi_R\le C_a R^{3-a}\)。反向在 \(q(r_j)\ge r_j^{-p_*-o(1)}\) 的一列半径上，内立方体给 \(\chi_{r_j}\ge c r_j^3q(r_j)\)。向上取二幂只改常数，故 \(\limsup_n \log_2\chi_{2^n}/n=3-p_*\)。这里使用本题已有的 \(1\le p_*\le3/2\)。此外全部原场切点的单位立方体质量满足 \(M(2)\le4M(1)\)，含接触项亦然。因此 \(\limsup_R\chi_{2R}/\chi_R\le4\)，即 \((d_n)_-\to0\)。将 \(|d_n|=d_n+2(d_n)_-\) 求和得到对所有分支成立的等式

\[
\liminf_{N\to\infty}\frac1N\sum_{n=1}^N|d_n|=p_*-1. \tag{1}
\]

滑动红外界已给 \(S_n\le U_n:=\sup_{m\ge n}S_m\le C S_n\)。在 \(p_*=1\) 下，\(L_n=-\log_2(U_n/U_0)\) 非减且 \(\liminf L_n/n=0\)。取任意大的前缀最小记录 \(k\) 于 \(L_k-j^{-3}k\)，它们存在是因为该量沿子列趋于负无穷。令 \(n=k-j\)。全部历史有 \(L_n-L_{n-m}\le j^{-3}(m+j)\le j^{-3}(1+j)m\)（\(m\ge1\)），而整窗 \([k-2j,k]\) 的总变差至多 \(2j^{-2}\)。于是 \(\chi_{2^r}\asymp S_n2^{2r}\) 在此窗成立。选固定二幂 \(B\) 足够大，在半径 \(l,Bl\) 同处窗内时，\(\chi_{Bl}\ge2\chi_l\)。由 \(\chi_{Bl}-\chi_l\le C(Bl)^3q(l)\) 及 \(\chi_l\ge c l^3 q(l)\)，得 \(q(l)\asymp S_n/l\)。故仅用滑动红外与 MMS 即有一个切点的全空间常数倍 Coulomb 包络，原点的质量由历史界排除。下面在真实 \(S_n\) 上用 (1) 取得比率趋一及尺度占比。[Aizenman–Duminil-Copin，滑动红外定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) · [临界轴向指数的范围](tetrahedron-occupation.md) · [任意切点的立方体质量，式 (3)、(10)–(11)](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md#a-positive-spectral-defect)

在 \(p_*=1\) 下按 (1) 选择递增 \(N_j\ge j^3\) 使 \(\sum_{i=1}^{N_j}|d_i|\le j^{-6}N_j\)。给点 \(0\) 赋权零，点 \(i\ge1\) 赋权 \(|d_i|\)。令 \(B_j\) 是 \([0,N_j]\) 中落在某个平均权重 \(>j^{-3}\) 的整数区间里的点集。按区间长度递减贪心选两两不交区间，所有被舍区间都在某个选中区间的三倍扩张内，故 \(|B_j|\le3j^3\sum|d_i|\le3j^{-3}N_j\)。从 \([2j,N_j-2j]\) 去掉离 \(B_j\) 至多 \(j\) 的点，留下 \(A_j\)。去掉的比例为 \(O(j^{-2}+j/N_j)\)。

对任意 \(n\in A_j\)、\(|r-n|\le j\)，含 \(r\) 的任一整数区间平均权重至多 \(\epsilon_j=j^{-3}\)。立即有

\[
\begin{aligned}
\sum_{i=r-m+1}^{r}|d_i|&\le\epsilon_j m &&(1\le m\le r),\\
\sum_{i=r+1}^{r+m}|d_i|&\le\epsilon_j(m+1) &&(1\le m\le N_j-r).
\end{aligned} \tag{2}
\]

于是所有历史损失均至多 \(\epsilon_j m\)。前后 \(j\) 层的实际 \(S_{r+h}/S_r\) 与一的差一致至多 \(2^{(j+1)\epsilon_j}-1\)，且每个这样的 \(r\) 都有 \(|d_{r+1}|\le2\epsilon_j\)。内向估计给出

\[
\frac{\chi_{2^{r-m}}}{\chi_{2^r}}\le 2^{-(2-\epsilon_j)m}\qquad(0\le m\le r). \tag{3}
\]

这是沿一列前缀的占比结论。若还知道 \(\log\chi_R/\log R\to2\)，(1) 左方的均值本身趋零，对任一固定容差，偏离相应 GFF 邻域的整数半径集合的对数密度就是零。

## 整数半径及尖锐切片

先以 \(Y_R(f)=(R^3\chi_R)^{-1/2}\sum_x f(x/R)\sigma_x\) 计。由 \(|d_{r+1}|\le2\epsilon_j\) 及单次比率的充要条件，在所有入选 \(r\) 上 \(Y_{2^r}\) 的光滑场及矩一致趋于单位立方体归一的 \(\mathsf G\)。在这里“一致”是对任意给定的有限测试族或任一度量化的紧场律簇而言。若失败，取违反的一条尺度序列即可和该充要条件矛盾。方差归一的极限记为 \(\mathsf G_\varphi\)，其核是

\[
C_\varphi(z)=\kappa_\varphi |z|^{-1},\qquad
\kappa_\varphi^{-1}=\iint \frac{\varphi(x)\varphi(y)}{|x-y|}\,dx\,dy. \tag{4}
\]

记 \(K=2^r\)。对于任意 \(M\in[K,2K]\cap\mathbb Z\)、\(t=M/K\)，原格恒等式为

\[
\Psi_M(f)=\frac{Y_K(f(\cdot/t))}
                 {\sqrt{\operatorname{Var}Y_K(\varphi(\cdot/t))}} . \tag{5}
\]

对 \(t\in[1,2]\) 的测试族在 Schwartz 空间紧，原场的公共矩界可将 \(t_j\to t\) 代入聚点。Coulomb 协方差在 (5) 的分子方差及分母平方都乘 \(t^5\)，故整段整数半径均给 (4)。每个二幂层的权重 \(\sum_{K\le M<2K}M^{-1}=\log 2+O(K^{-1})\)，从而 \(A_j\) 对应的整数半径在 \(2^{N_j}\) 前的对数占比趋一。[原场紧性与归一化流，式 (1)–(5)](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md#normalization-and-compact-flow)

由 (3)、取整及 MMS，对整数 \(M\in[K,2K]\) 及 \(1\le l\le M\)，一致有

\[
\frac{\chi_l}{\chi_M}\le C(l/M)^{2-\epsilon_j},\qquad
G(z)\le C\frac{\chi_M}{M^3}
                  \left(\frac{M}{1+|z|_\infty}\right)^{1+\epsilon_j}
                  \quad(|z|_\infty\le M). \tag{6}
\]

二点上界用 \(\chi_l\ge c l^3 q(l)\)，在 \(z=0\) 用 (3) 的 \(m=r\)。半径 \(M\) 的固定倍数以内可用轴向单调性延伸，并在常数上计入该倍数。因而三维归一化行质量在原点半径 \(\delta\) 内为 \(O(\delta^{2-\epsilon_j})\)（\(\delta M\ge1\)），二维切片行质量在相同范围内为 \(O(\delta^{1-\epsilon_j})\)。两者常数对窗口及中心一致。

令 \(T^i_M(t,g)=b_M M\sum_{u\in\mathbb Z^2}g(u/M)\sigma_{(u,\lfloor Mt\rfloor)_i}\)，其中 \(i\) 指定时间坐标。对任意固定 \(1<s<2\)，最终 \(1+\epsilon_j<s\)。把 (6) 代入切片平移估计，对格点层距 \(1\le k\le M\) 得

\[
\|T^i_M(k/M,g)-T^i_M(0,g)\|_2^2\le C_{g,s}(k/M)^{2-s}. \tag{7}
\]

具体地，对于切向距离 \(|u|\le k\)，两端按二维壳求和的费用为 \(C(\chi_M/M^3)M^s k^{2-s}\)。较远处用原二点的加性梯度，把移动 \(k\) 层的费用界为 \(Ck(\chi_M/M^3)M^s |u|^{-1-s}\)，壳和仍为同一量。乘上 \(O(M^2)\) 个起点及 \((b_M M)^2\)，用 \(b_M^2 M^3\chi_M\asymp1\) 得 (7)。平移不改方差，共同 GHS 正包络付清每个固定高阶矩。每枚插入独立改用宽度 \(\delta\) 的光滑时间平均，用 Cauchy–Schwarz 和其余各枚的矩界付清 (7) 的平方根误差。固定 \(\delta\) 先用光滑场收敛，再令 \(\delta\downarrow0\)，即可在所有选中尺度把三轴尖锐层的任意固定混合矩传到同一 \(\mathsf G_\varphi\)。[格点梯度与尖锐时间层误差](sharp-time-trace.md) · [方差与易感率的统一比较](free-cylinder-variance.md)

例如任取非零实空间测试 \(g\)，极限切片给出明确的小时间读数

\[
\lim_{h\to0}\frac{\mathbb E_{\mathsf G_\varphi}
        |T^i(h,g)-T^i(0,g)|^2}{|h|}
     =4\pi\kappa_\varphi\int_{\mathbb R^2}g(x)^2\,dx . \tag{8}
\]

确实，二维核 \((|u|^{-1}-(|u|^2+h^2)^{-1/2})/|h|\) 非负，积分为 \(2\pi\)，随 \(h\to0\) 为该质量的近似恒等核。式 (8) 的原格顺序是先取所选 \(M\to\infty\)，再送 \(h\to0\)。同一批尖锐切片的四阶连通矩由已经得到的联合 GFF 收敛趋于零。

## 厚带屏蔽与磁化四阶缺陷

另有一个只用三轴谱分类的判据。设某高斯原场切点的全空间协方差在 \(0<|z|<\infty\) 介于 \(c/|z|\) 和 \(C/|z|\) 之间且没有接触项。若沿每个坐标方向每条正厚度带的宏观光滑观测都能使两侧条件独立，厚带定理给其谱密度的倒数

\[
P(k)=a_0+a_1\sum_i k_i^2+
     a_2\sum_{i<l}k_i^2k_l^2+a_3 k_1^2k_2^2k_3^2,\qquad a_i\ge0. \tag{9}
\]

对非负、单位积分的光滑 \(f_\lambda(x)=\lambda^{-3}f(x/\lambda)\)，卷积下界给任意 \(\lambda>0\) 有 \(\operatorname{Var}X(f_\lambda)\ge c_f/\lambda\)。若 \(a_0>0\)，则 \(1/P\le1/a_0\) 给 \(\lambda\to\infty\) 的上界 \(C_f\lambda^{-3}\)。所以 \(a_0=0\)，且局部谱有限性迫使 \(a_1>0\)，否则谱在原点至少为 \(c|k|^{-4}\)。若 \(a_2\) 或 \(a_3\) 为正，则 \(\lambda^{-2}/P(q/\lambda)\) 在 \(\lambda\downarrow0\) 时几乎处处趋零，并被 \((a_1|q|^2)^{-1}\) 控制。乘 \(|\widehat f(q)|^2\) 积分可得 \(\lambda\operatorname{Var}X(f_\lambda)\to0\)，又违背下界。因此 \(P=a_1|k|^2\)，整场即方差归一的无质量 GFF。故在全局 Coulomb 包络下，任何不同的高斯场必在某条正厚度带见到非零条件协方差。实际的入选整数尺度已经满足 (4)，其厚带条件协方差及连通四点在极限消失。[厚带逆协方差定理](slab-markov-spectrum.md) · [三轴多项式分类](plane-markov-spectrum.md)

可以由原格磁化四阶缺陷出现的频率反推端点。固定非零实 Schwartz 测试 \(f\) 及 \(\alpha>0\)，令 \(D_M=|\kappa_4(\Psi_M(f))|/\operatorname{Var}(\Psi_M(f))^2\)。由单次比率充要条件与 (5) 的紧参数性，存在 \(\eta=\eta(f,\alpha)>0\)，使得对充分大的 \(r\)，若 \([2^r,2^{r+1}]\) 某个整数 \(M\) 有 \(D_M\ge\alpha\)，则 \(d_{r+1}\ge\eta\)。否则取反例序列，\((d_{r+1})_-\to0\) 使对应比率趋四，整段场与四阶矩就趋于 GFF。按二幂层计数并用 (1)，得到

\[
p_*-1\ \ge\ \eta\,\liminf_{X\to\infty}
       \frac{1}{\log X}\sum_{\substack{2\le M\le X\\D_M\ge\alpha}}\frac1M . \tag{10}
\]

常数 \(\eta\) 来自紧性，当前没有显式值。因而正下对数密度的统一磁化缺陷会严格排除 \(p_*=1\)。目前掌握的是端点上占满一列前缀的 GFF 窗口以及相应的必要条件，尚未在该分支构造出不同于 GFF 的原格磁化聚点。
