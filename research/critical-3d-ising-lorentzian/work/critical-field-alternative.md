# 由亚临界磁化率控制端点的四盘延迟响应

令 \(G_\beta(x)=\langle\sigma_0\sigma_x\rangle_{\beta,0}\)，\(q(n)=G_{\beta_c}(ne_1)\)，沿用本单元的 \(p_*=\liminf_{n\to\infty}[-\log q(n)]/\log n\)。对原指定四个分离圆盘的 Wick 减除加权延迟交换子，每个充分大的整数 \(R\) 均有无条件的 \(\mathcal D_R\ge cR^{-3}/\log(2+R)\)。在 **\(p_*=3/2\)** 这一分支，整个整数序列还满足 \(\mathcal D_R\ge c_\varepsilon R^{-\varepsilon}\)，对每个 \(\varepsilon>0\) 成立。两项结果均适用于无限自由态，也适用于预先固定大半宽比 \(M\) 的横向自由圆柱，全程沿用原无限态的方差归一化。证明在文末。端点分支所需的热与磁尺度可单独确定为

$$
\begin{aligned}
G_{\beta_c}(x)&=|x|^{-3/2+o(1)},&
\chi(\beta_c-t)&=t^{-1+o(1)},&
L(\beta_c-t)&=t^{-2/3+o(1)},\\
m(\beta_c,H)&=H^{1/3+o(1)},&
m_n^+&=n^{-3/4+o(1)}. \tag{1}
\end{aligned}
$$

\(H\) 为无量纲均匀磁场，\(m_n^+\) 为半径 \(n\) 的加号方盒中心在零场的磁化，\(L\) 为自由子图 Simon–Lieb 边界和阈值 \(1/4\) 的锐长度。以上幂次在全部尺度成立，作为输入的 \(p_*\) 只规定轴向的最慢幂次。由此得到一个固定实时间区间的下界。令 \(A,B\) 为两个固定形状、原场归一化的切片磁化，\(C=B^3-3\langle B^2\rangle B\)，\(C(s)\) 用原转移矩阵的宏观哈密顿量 \(RH_{\rm tr}\) 演化。在任意固定 \(0<u<v\) 上，

$$
\left(\int_u^v|\langle C(s) A\rangle|^2\,ds\right)^{1/2}
\ge R^{-o(1)}. \tag{2}
$$

这里 \(D_R\ge R^{-o(1)}\) 表示任给 \(\varepsilon>0\)，有 \(c_\varepsilon>0\) 使 \(D_R\ge c_\varepsilon R^{-\varepsilon}\) 于全部充分大的整数 \(R\) 成立。三枚 \(B\) 来自同一切片上的同一个光滑空间探针。匹配高斯线性场的 \(\langle C(s)A\rangle\) 对每个 \(s\) 恒为零。这两个下界仍容许振幅趋零。

## 从零场空间包络得到外场上界

先设 \(9/7<p<3/2\)，并假设全格 \(G_{\beta_c}(x)\le C(1+|x|_\infty)^{-p}\)。任取 \(p<p_*\) 时，轴向定义、MMS 不等式及有限小距离即给这个假设。令 \(t=\beta_c-\beta>0\)，\(\chi=\sum_x G_\beta(x)\)，\(B_0=\sum_x G_\beta(x)^2\)。在 \(|x|\le r\) 用临界包络，在外面给 \(G_\beta(x)^2\) 的一个因子用 \(C r^{-p}\)，由 GKS 得

$$
B_0\le C(r^{3-2p}+r^{-p}\chi)
\le C'\chi^\theta,\qquad
\theta=\frac{3-2p}{3-p}.
\tag{3}
$$

第二步取 \(r=\lceil\chi^{1/(3-p)}\rceil\)。Aizenman–Fernández 的零场 Ising 微分不等式给 \(\partial_t(\chi^{-1})\ge c/(1+B_0)\)。因 \(\chi^{-1}(0)=0\)，积分 (3) 得

$$
c\,t^{-1}\le\chi\le C t^{-(3-p)/p},\qquad
B_0\le C t^{-\zeta},\qquad
\zeta=\frac{3-2p}{p}<\frac13.
\tag{4}
$$

左界用 Lebowitz 的 \(\partial_\beta\chi\le 6\chi^2\)。Aizenman–Fernández 的情形 3 直接以亚临界 \(B_0\) 的幂上界为前提，故 (4) 在本三维图上给出

$$
cH^{1/3}\le m(\beta_c,H)\le C H^\alpha,\qquad
\alpha=\frac{1-3\zeta}{3(1-\zeta)}
       =\frac{7p-9}{9(p-1)},\qquad 0<H\le1.
\tag{5}
$$

式 (1.8)、(1.10) 的适用对象是平移不变铁磁 Ising 模型，情形 2、3 的输入分别是亚临界零场 bubble 的对数、幂次上界。论文在最近邻 \(d\ge4\) 用红外界验证这些输入。本推导在 \(d=3\) 由单独假设的临界空间包络、三维格点求和 (3) 与 Ising 专用的 (A.4) 验证所需输入。包络常数和 \(p\) 都可影响 (3)–(5) 的常数。[Aizenman–Fernández，式 (1.8)、(1.10)、(A.4)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

## 支付冷却所需的有限距离

取阈值 \(1/4\) 的锐长度。Duminil-Copin–Panis 的点态定理及阈值变体，对 \(k\le cL\)、\(\beta\) 充分接近 \(\beta_c\)，给

$$
G_\beta(ke_1)
\ge
\frac{c}{\sum_{|z|\le4k}G_\beta(z)+k\sum_{j\le4k}(j+2)G_\beta(je_1)}
\ge c'(1+k)^{-(3-p)}.
\tag{6}
$$

此处用 \(G_\beta\le G_{\beta_c}\) 给分母上界。MMS 将 (6) 传到相应立方内的所有点，求和得到 \(\chi\ge c L^p\)。反向在平移的见证集合上迭代 Simon–Lieb。在 \(|x|>4(L+1)\) 迭代 \(\lfloor |x|/[2(L+1)]\rfloor\) 次，每次总费用至多 \(1/4\)，最后一条腿离目标仍至少 \(|x|/2\)，由临界包络上盖。在内区直接用包络。因此

$$
cL^p\le \chi\le C L^{3-p},\qquad
L(\beta_c-t)\le C t^{-(3-p)/p^2}.
\tag{7}
$$

用半径定义或直径条件定义的锐长度至多相差固定因子，见所引论文的阈值变体。令 \(u=p^2/(3-p)\)。给定充分大且固定的 \(D\)，在 \(t_n=Dn^{-u}\) 时，(7) 提供一个含原点的 \(S\subset\Lambda_{n/2-1}\)，其 \(\varphi_{\beta_c-t_n}(S)<1/4\)。[Duminil-Copin–Panis，定理 1.3、式 (1.11) 前的迭代及注 2.6](https://arxiv.org/html/2404.05700v2)

## 有限盒加号磁化

写

$$
b=\frac{u\alpha}{1-\alpha}=\frac{p(7p-9)}{2(3-p)},\qquad
H_n=A n^{-(u+b)},\qquad
W_n(H)=\langle\sigma_0\rangle^+_{\Lambda_n,\beta_c,H}.
$$

对二幂 \(n\) 证明 \(W_n(H_n)\le K n^{-b}\)。将 \(\Lambda_{n/2}\) 内部键的耦合从 \(\beta_c\) 同步降到 \(\beta_c-t_n\)，全盒均匀场从 \(H_n\) 升至 \(H_{n/2}\)。沿直线插值，任一降温键两端的局部磁化均不超过 \(W_{n/2}(H_{n/2})\)，由加号边界的单调性及平移小盒比较。GHS 将中心自旋对 \(xy\) 的键响应上界于 \(\langle\sigma_0;\sigma_x\rangle\langle\sigma_y\rangle+\langle\sigma_0;\sigma_y\rangle\langle\sigma_x\rangle\)。每个点至多关联六条降温键。因此当

$$
H_{n/2}-H_n\ \ge\ 6t_n W_{n/2}(H_{n/2}) \tag{8}
$$

时，改动后的中心磁化上盖原磁化。改动后的自由盒中心磁化至多 \(m(\beta_c,H_{n/2})\)，改动后加号与自由盒之差由 (7) 的见证集和加场 Simon–Lieb 引理上盖于 \(W_{n/2}(H_{n/2})/4\)。故

$$
W_n(H_n)\le \tfrac14 W_{n/2}(H_{n/2})+C H_{n/2}^{\alpha}.
\tag{9}
$$

由于 \(b=(u+b)\alpha\)、\(2^b/4<1\)，取 \(K=C_1A^\alpha\) 且 \(C_1\) 足够大，(9) 即闭合。再取 \(A\) 足够大，使 \(A(2^{u+b}-1)\ge 6D\,2^b K\)，即在归纳假设下支付 (8)，同时覆盖固定的初始尺度。由半径和场的单调性，全体整数 \(n\) 遂有 \(m_n^+\le C n^{-b}\)。这里沿用 van Engelenburg 等人的冷却与增场插值；(4) 与 (7) 供应本模型下的参数。[van Engelenburg–Garban–Panis–Severo，引理 2.10 及 §3.2](https://arxiv.org/html/2510.23423v2)

现在设 \(p_*=3/2\)，以上结果可对任意趋近 \(3/2\) 的 \(p\) 使用。(6) 在 \(\beta_c\) 对任意 \(k\) 有效，给 \(G_{\beta_c}(x)=|x|^{-3/2+o(1)}\)。(4)、(5)、(7) 的两侧给出 (1) 的 \(\chi,m,L\) 渐近。加号磁化的上界取 \(b\uparrow3/4\)。其下界可把以 \(0,3ne_1\) 为中心的两个不邻接半径 \(n\) 盒的外面全部揭示。两中心在给定外部时条件独立，各自条件均值的绝对值至多 \(m_n^+\)，故 \(G_{\beta_c}(3ne_1)\le (m_n^+)^2\)。这完成 (1)。

若更强的全格包络 \(G_{\beta_c}(x)\le C(1+|x|)^{-3/2}\) 成立，(6) 同时给匹配的常数倍下界。(3) 此时取 \(r=\lceil\chi^{2/3}\rceil\) 给 \(B_0\le C\log(2+\chi)\)。将相同微分不等式积分，得 \(\chi\le C t^{-1}\log(2+1/t)\)，所以 \(B_0\le C\log(2+1/t)\)。Aizenman–Fernández 情形 2 给 \(m(\beta_c,H)\le C H^{1/3}\log(2+1/H)\)。因 \(\chi\ge c L^{3/2}\)，可取 \(t_n=D n^{-3/2}\log(2+n)\)。在 (8)、(9) 改取

$$
H_n=A n^{-9/4}[\log(2+n)]^3,\qquad
W_n(H_n)\le K n^{-3/4}[\log(2+n)]^2.
$$

(8) 两侧的对数幂均为三，外场项的对数幂为二，归纳常数仍可按先前顺序选取。于是 \(c n^{-3/4}\le m_n^+\le C n^{-3/4}[\log(2+n)]^2\)。单有 \(p_*=3/2\) 时不使用这一对数界。

## 三次切片观测量的实时间响应

取二维切片上的两枚固定光滑非负非零圆盘探针 \(f,g\)，支撑半径小于 \(1/8\)。分别令 \(A=b_R R\sum f(x/R)Z_x\)，\(B=b_R R\sum g(x/R)Z_x\)，\(b_R\) 取自题面的三维磁化方差。在原欧氏层 \(0,R\) 分别放置 \(A,B\)，记 \(d_R=-\kappa(A_0,B_R,B_R,B_R)\)。这里 \(B_R\) 的下标仅表示欧氏时间层。选离 \(A\) 的中心半径约 \(R/3\) 的方盒，使 \(A\) 距各面 \(\ge cR\)，而 \(B_R\) 在盒外。[混合源边界不等式 AV16](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md) 给

$$
d_R\ge\frac32\,
\frac{\langle A_0 B_R\rangle^3}{(\langle A_0\rangle_{\mathrm{box},+})^2},
\qquad
\langle A_0\rangle_{\mathrm{box},+}\le C b_R R^3m^+_{\lfloor cR\rfloor}.
\tag{10}
$$

端点的全格上下幂给 \(b_R=R^{-9/4+o(1)}\)、\(\langle A_0 B_R\rangle=R^{o(1)}\)，后一式含 \(R^{-\varepsilon}\) 型下界。在同一切片上，二维距离核的幂 \(3/2<2\) 可积，得到 \(\langle A^2\rangle,\langle B^2\rangle\le R^{o(1)}\)。与 (1) 合入 (10)，即有 \(d_R\ge R^{-o(1)}\)。在常数倍 \(3/2\) 包络下，上述各原归一化二点有尺度无关的预算，(10) 给 \(d_R\ge c[\log(2+R)]^{-4}\)。

在原转移的奇扇区定义实有符号交叉谱 \(d\mu_R(E)=\langle C\Omega,P_{RH_{\rm tr}}(dE)A\Omega\rangle\)，其中 \(C=B^3-3\langle B^2\rangle B\)。先固定 \(R\) 再取横截面极限。固定 \(R\) 的切片源有有限支撑，有限多个自旋单项的一步共轭仍有与外盒无关的范数界，故按既有切片谱方法可取极限。Wick 矩上界给 \(\|C\Omega\|\le(\sqrt{15}+3)\langle B^2\rangle^{3/2}\)，故 \(\|\mu_R\|_{\rm TV}\le R^{o(1)}\)。取固定 Schwartz 函数 \(k\) 使其傅里叶变换在正半轴等于 \(e^{-E}\)，得到

$$
W_R(s)=\langle C(s) A\rangle=\int e^{-isE}\,d\mu_R(E),\qquad
-\int_{\mathbb R} k(s)W_R(s)\,ds=d_R.
\tag{11}
$$

在右半平面给 \(\int e^{-zE}d\mu_R\) 的对数模用 Poisson 不等式，令 \(m=(2/\pi)\int_u^v (1+s^2)^{-1}ds\)。\(z=1\) 的模为 \(d_R\)，\(I\cup(-I)\) 外的上界为 \(\|\mu_R\|_{\rm TV}\)，区间内用 Jensen。得到 \(I=[u,v]\) 上的均方根下界 \(c_{u,v}d_R^{1/m}\|\mu_R\|_{\rm TV}^{-(1-m)/m}\)，给出 (2)。此处读的是完整复振幅。在常数倍包络分支，(2) 的下界可显式取 \(c_{u,v}[\log(2+R)]^{-4/m}\)。[正谱核与固定区间的推导](separated-retarded-bound.md) · [原切片热力学极限](sharp-time-trace.md)

还可保留有符号的延迟交换子 \(\operatorname{Im}W_R(s)=\langle[C(s),A]\rangle/(2i)\)。对角热核 \(\langle B^3 e^{-TRH_{\rm tr}}B^3\rangle\) 用六点 Wick 上界，每种配对至少一腿跨层。取整数 \(TR\) 时有

$$
0\le\langle B^3e^{-TRH_{\rm tr}}B^3\rangle
\le 9\langle B^2\rangle^2\,\langle B e^{-TRH_{\rm tr}}B\rangle
 +6\langle Be^{-TRH_{\rm tr}}B\rangle^3.
$$

单腿跨距 \(TR\) 在任意 \(T\ge1\) 给 \(C_\epsilon R^{O(\epsilon)}T^{-3/2+\epsilon}\) 上界。对 \(C\) 用热核范数三角不等式，再对交叉谱用 Cauchy–Schwarz，在任意 \(0<a\le1\) 取 \(T\asymp1/a\) 且 \(TR\) 为整数，得 \(|\mu_R|([0,a])\le C_\epsilon R^{O(\epsilon)}a^{3/2-\epsilon}\)。按上述正谱核证明中的光滑截断，

$$
\frac2\pi\int_0^\infty \frac{s}{1+s^2}\operatorname{Im}W_R(s)\,ds=d_R.
\tag{12}
$$

把积分光滑截在 \([0,2R^\rho]\)，对于任意固定 \(\rho>0\)，误差为 \(O_\eta(R^{-3\rho/2+\eta})\) 于每个 \(\eta>0\)。故该正时间窗内的有符号上确界也至少 \(R^{-o(1)}\)。固定有限窗内有符号虚部的相同下界仍待证明。

## 同层插入的距离

给任意固定 \(0<\delta<1\)，从 \(B^3\) 的格点三重和筛掉任一对横距 \(\le R^{1-\delta}\) 的项，相应三个 Wick 收缩使用相同筛选。原欧氏负四点核逐点非负。随机电流换源给 \(-U_4(a,y_1,y_2,y_3)\le2G_{\beta_c}(a-y_3)G_{\beta_c}(y_1-y_2)\)，也允许重复格点。若 \(y_1,y_2\) 接近，前一因子因跨层为 \(R^{-3/2+o(1)}\)，后一因子在二维半径 \(R^{1-\delta}\) 内的和至多 \(R^{(1-\delta)/2+o(1)}\)。\(a,y_1,y_3\) 各有 \(O(R^2)\) 个位置，权重总因子 \((b_RR)^4=R^{-5+o(1)}\)。三种近对总计对 \(d_R\) 的费用至多 \(R^{-\delta/2+o(1)}\)。在谱总变差估计中，保留的正三重和的平方矩可由未筛选的六点矩上盖，各个收缩的平方矩同理。因此 (2) 与 (11) 对这种筛选仍成立。筛选本身所给的物理横距下限 \(R^{-\delta}\) 随尺度减小。

## 四个固定分离圆盘

取[已指定的四盘及双块延迟交换子 \(\mathcal D_R\)](separated-retarded-bound.md)。它在每一固定 \(R\) 恰等于归一化的负混合四点累积量。挑一红、一蓝两条跨层配对，令 \(C_j\) 为各自未归一化的源二点和，去掉外部公共切片系数 \(b_R R\)。在端点分支，(1) 给 \(C_j=R^{5/2+o(1)}\)；每枚切片源的势 \(F_i(v)=\sum_x f_i(x/R)G_{\beta_c}(x-v)\) 在全格至多 \(R^{1/2+o(1)}\)。后者来自二维壳上的求和，在任意 \(v\) 用圆盘内格点的距离分布上盖。以下所有电流均在原临界无限自由态，亚临界只用于估计红分量的质量下尾。

固定 \(0<\delta<1/2\)，令 \(Q=\Lambda_{\lceil R^{1+\delta}\rceil}\)。红端点 \(a,b\) 按原二点加权，\(S\) 为单红实际奇边图的带源分量，\(\xi\) 为其奇边集。取 \(n=\lfloor R^{3/2-\delta}\rfloor\)、\(w=1/n\)，\(\tanh\beta(w)=e^{-w}\tanh\beta_c\)。由已有原始奇边 Laplace 比较、\(|\xi|\le3|S|\) 和 MMS，

$$
\Pr_{ab}(|S|<n)
\le e^3\frac{G_{\beta(w)}(a,b)}{G_{\beta_c}(a,b)}
\le C\frac{\chi(\beta(w))}{R^3G_{\beta_c}(a,b)}
\le R^{-\delta+o(1)}.
$$

最后一步用 (1) 及 \(\beta_c-\beta(w)\asymp w\)。对 \(Q\) 的每张面，红分量到达该面的概率至多 \(2G_{\beta_c}(a-\vartheta b)/G_{\beta_c}(a-b)\)，其中 \(\vartheta\) 为关于该面的反射。因此 \(\Pr_{ab}(S\not\subset Q)\le R^{-3\delta/2+o(1)}\)。两个误差对所取端点均匀。[原生质量的固定端点比较](../../critical-3d-ising-non-gaussian-tangent/work/native-source-attenuation.md) · [六面反射的原图用法](separated-retarded-bound.md)

在 \(E=\{|S|\ge n,\ S\subset Q\}\) 上放置均匀单位电荷 \(\mu(v)={\bf1}_{v\in S}/|S|\)，其他记录放零电荷。将红电流加一份独立无源电流，只作两访上界。两访公式和 \(F_i,C_j\) 的预算给

$$
\Pr(v,w\in S)\le R^{-3/2+o(1)}G_{\beta_c}(v-w).
$$

端点的 \(\sum_{z\in Q-Q}G_{\beta_c}(z)^2=R^{o(1)}\)，这是全格上幂逐壳求和的结果。于是红电荷能量满足

$$
\mathbb E\sum_{v,w}\mu(v)\mu(w)G_{\beta_c}(v-w)
\le n^{-2}R^{-3/2+o(1)}|Q|\sum_{z\in Q-Q}G_{\beta_c}(z)^2
\le R^{-3/2+5\delta+o(1)}. \tag{13}
$$

令 \(K\) 为独立蓝配对加一份无源电流的实际源分量。对 \(v\in Q\)，两条蓝源势均至少 \(R^{2-3(1+\delta)/2+o(1)}\)，因为蓝源至任一这样的 \(v\) 距离至多 \(O(R^{1+\delta})\)。蓝一访概率 \(F_3(v)F_4(v)/C_{\mathrm{blue}}\) 因而至少 \(R^{-3/2-3\delta+o(1)}\)，两访则与红色的上界相同。给 \(Z=\sum_v\mu(v){\bf1}_{v\in K}\) 作二阶矩，

$$
\mathbb EZ\ge R^{-3/2-3\delta+o(1)}\Pr(E),\qquad
\mathbb EZ^2\le R^{-3+5\delta+o(1)},\qquad
\Pr(Z>0)\ge R^{-11\delta+o(1)}. \tag{14}
$$

原单侧比较把 \(S\cap K\ne\varnothing\) 概率的一半交回两条**未增广**物理电流的完整并图接通。该有限图不等式可在固定 \(R\) 耗尽。交点及到红蓝端点的有限见证路径先限制到固定子盒，取自由极限后才扩大见证盒；左侧的原接通率由自旋四点表达式直接收敛。最后乘以 \(2(b_RR)^4C_{\rm red}C_{\rm blue}=R^{o(1)}\)，对任意小固定 \(\delta\) 用 (14)，即得

$$
\boxed{\ \mathcal D_R\ge c_\varepsilon R^{-\varepsilon}
\quad\text{于每个充分大的整数 }R,\quad \varepsilon>0.\ }
\tag{15}
$$

同一四盘复振幅在固定正时间区间的均方根亦有 (15) 的量级，因两枚双块及 Wick 卷积的谱总变差至多 \(R^{o(1)}\)，可用 (11) 后的 Poisson 估计。两项均使用原来的固定形状与原场归一化。[一访、两访与单侧比较](tetrahedron-contact.md) · [原四盘的正谱与实时间关系](separated-retarded-bound.md)

若有常数倍 \(3/2\) 包络，取 \(n=\lfloor c R^{3/2}/\log(2+R)\rfloor\)、\(Q=\Lambda_{MR}\)。先取小 \(c\) 再取大 \(M\)，上面的磁化率对数界和六面反射给 \(\Pr(E)\ge1/2\)。此时一访在 \(Q\) 上至少 \(c_M R^{-3/2}\)，两访至多 \(C R^{-3/2}G_{\beta_c}(v-w)\)，(13) 右侧为 \(C_MR^{-3/2}[\log(2+R)]^3\)。故所有充分大整数 \(R\) 的同一 \(\mathcal D_R\) 至少 \(c[\log(2+R)]^{-3}\)。要在原问题中得到非高斯子列，仍须消除随尺度增长的损失，或证明另一个读数有正上极限。

### 固定半宽比的自由边界

只假设 \(p_*=3/2\) 时，存在固定的 \(M<\infty\)，使 (15) 对 \(\Gamma_R=\Lambda_{\lceil MR\rceil}\) 的自由边界欧氏四盘缺口成立，方差仍用全格的 \(b_R\)。关键是给两种温度各安排一种用途。第一次降温比较全格与自由盒的磁腿，第二次只在一个端点周围降温，以控制原临界红分量在内区的质量。

先固定 \(D>1\) 使全部圆盘及它们的一倍尺度邻域都在 \(I=\Lambda_{\lceil DR\rceil}\) 内，取 \(s=\lceil 6DR\rceil+6\)、\(K>13D+20\)。在平移不变模型里选择 \(\beta_R\) 使

$$
\min_{0\in T\subset\Lambda_{\lceil KR\rceil}}\varphi_{\beta_R}(T)=1/4.
\tag{16}
$$

这里是有限个连续函数的最小值，它在 \(\beta=0\) 为零，而在 \(\beta_c\) 至少为 \(1/2\)。任意固定 \(\beta<\beta_c\) 在某个有限集合上已满足严格阈值 \(<1/4\)，故 (16) 的解趋于 \(\beta_c\)。直径不超过 \(2s\) 的含原点集合全部包含在 (16) 的大盒内。DCP 的严格 \(<1/4\) 阈值版点态下界和 (6) 遂给 \(q_{\beta_R}(s)\ge R^{-3/2-o(1)}\)。另一方面，(16) 的某个见证集 \(T\) 的射出权重恰为 \(1/4\)。取固定 \(M\) 充分大，使 \(I\) 的任意两点 \(x,y\) 关于 \(\Gamma_R\) 各面的像位移满足 \(|x-y^{(i)}|_\infty>3(\lceil KR\rceil+1)+s\)。向每个像点迭代三次平移的 \(T\)，剩余距离至少 \(s\)，故 \(G_{\beta_R}(x-y^{(i)})\le4^{-3}q_{\beta_R}(s)\)。原位移有 \(|x-y|_1\le s\)，MMS 给 \(G_{\beta_R}(x-y)\ge q_{\beta_R}(s)\)。六面误差同时支付后，GKS 给

$$
G_{\Gamma_R,\beta_c}(x,y)
\ge G_{\Gamma_R,\beta_R}(x,y)
\ge (1-6/64)q_{\beta_R}(s)
\ge R^{-3/2-o(1)}
\quad (x,y\in I). \tag{17}
$$

这是有限自由图中的全内区下界，\(D,K,M\) 均独立于 \(R\) 和目标幂 \(\varepsilon\)。[DCP，定理 1.2、1.3 及注 2.6](https://arxiv.org/html/2404.05700v2) · [六面比较式 (2)](free-cylinder-variance.md)

现在固定红端点 \(a,b\)。在 \(a\) 周围取 \(U=a+\Lambda_{\lfloor c_0R\rfloor}\subset I\)，其中固定 \(c_0>0\) 使 \(b\notin U\)。只将 \(E(U)\) 上的 \(\tanh\beta_c\) 乘 \(e^{-w}\)，\(w=R^{-3/2+\delta}\)，其余键取临界值。称改后模型为“局部降温”。在原临界自由盒中，原生奇边的逐记录比较给

$$
\Pr_{\Gamma_R,\beta_c}^{ab}\{|\xi\cap E(U)|\le1/w\}
\le e\,\frac{G_{\Gamma_R,\mathrm{loc}}(a,b)}{G_{\Gamma_R,\beta_c}(a,b)}.
\tag{18}
$$

确实，原记录权为奇边权乘 \(Z_{\mathrm{ev}}(\Gamma_R\setminus S)/Z_{\mathrm{ev}}(\Gamma_R)\)。减弱指定键时此配分比增大，事件上奇边权的损失至多因子 \(e\)。冷区的齐次锐长度由 (1) 为 \(L_w=R^{1-2\delta/3+o(1)}\)。以该温度的射出和 \(<1/4\) 的集合，从 \(a\) 向 \(b\) 迭代 \(\lfloor c_0R/[2(L_w+1)]\rfloor\) 步。每步的内部边和射出键均留在 \(U\) 内，余下的含温度变化的二点至多一。局部降温分子因此至多 \(\exp[-R^{2\delta/3+o(1)}]\)。分母由 (17) 支付，故 \(S\cap I\) 以概率 \(1-o(1)\) 至少含 \(R^{3/2-\delta}/3\) 个顶点。此估计对端点均匀。[局部降温的逐记录不等式](visited-ball-mass.md)

在 \(S\cap I\) 的这些顶点放均匀电荷。由于 \(|I|=O(R^3)\)，(13) 的能量改善为 \(R^{-3/2+2\delta+o(1)}\)。二访仍由扩大至全格的 \(G\) 上盖；一访在整个 \(I\) 上由 (17) 给 \(R^{-3/2-o(1)}\)。重新作 (14)，得到 \(\Pr_{\Gamma_R}(Z>0)\ge R^{-2\delta+o(1)}\)。对任意小固定 \(\delta\) 使用有限图单侧比较即得 (15) 的固定自由盒版本。

在常数倍包络分支还可保存 \(c[\log(2+R)]^{-3}\) 的显式下界。保留全格试验中的 \(Q=\Lambda_{M_0R}\)，把自由外盒半宽比选择为另一固定的 \(M\gg M_0\)，使六面费用不超过 \(Q\) 至外源二点的一半。全格中 \(|S|\ge cR^{3/2}/\log(2+R),\,S\subset Q\) 的红记录在该自由盒内同样有至少固定的正概率。其未归一化逐记录权重从全格移至自由子图时增大，盒内磁腿分母又不超过全格分母。故同一对数能量估计在自由盒成立。[原生记录的自由域比较式 (1)](common-box-energy.md)

有限立方盒给出的量是欧氏缺口。包含它的横向自由、时间无限圆柱，由逐点负四点核的铁磁耦合单调性取得同一下界，继而过渡到该圆柱自己的平稳正谱及实时间读数。全格的结论亦可直接用前一节的无限自由态证明。[自由圆柱向全格的传递及 Ursell 单调性来源](embedded-cylinder-transfer.md)

### 全部整数尺度的无条件下界

保留 (16) 的选择及其固定几何。仅用三维红外界 \(G_{\beta_c}(z)\le C/(1+|z|)\) 代入 DCP 分母，即给 \(q_{\beta_R}(s)\ge cR^{-2}\)。三次射出与六面比较同 (17)，故在每个充分大整数 \(R\) 和所有 \(x,y\in I\) 上都有 \(G_{\Gamma_R,\beta_c}(x,y)\ge cR^{-2}\)。红、蓝跨盘腿各自在原自由盒满足 \(C_j\ge cR^2\)，每枚二维蓝源在整个 \(I\) 的势 \(F_i\ge c\)。

在单红原奇分量连接端点的路径上，以红端点为中心，对一段固定比例的半径逐层选一个顶点 \(v_i\)。半径区间可预定，使这 \(N\asymp R\) 个点均在 \(I\) 且 \(|v_i-v_j|_\infty\ge|i-j|\)。给定红记录，取独立蓝增广源分量 \(K\)，并令

$$
Z=\sum_{i=1}^{N}\frac{{\bf1}_{v_i\in K}}{\max(F_3(v_i),F_4(v_i))}.
$$

一访公式给 \(\mathbb E(Z\mid\mathrm{red})=\sum_i\min(F_3(v_i),F_4(v_i))/C_{\rm blue}\ge cR/C_{\rm blue}\)。在二访上界的每个交叉势乘积 \(F_j(v_i)F_k(v_l)\) 中，两个分母分别上盖其所在顶点的势，因而

$$
\mathbb E(Z^2\mid\mathrm{red})
\le\frac{2}{C_{\rm blue}}\sum_{i,l}G_{\beta_c}(v_i-v_l)
\le\frac{CR\log(2+R)}{C_{\rm blue}}.
$$

二阶矩及原单侧比较给物理接通概率至少 \(cR/[C_{\rm blue}\log(2+R)]\)。红外界还给题面的三维磁化方差至多 \(C R^5\)，故 \((b_R R)^4\ge c R^{-6}\)。将两条原磁腿及这个外源系数放回，得到

$$
\boxed{\quad \mathcal D_R\ge
c(b_RR)^4 C_{\rm red}\frac{R}{\log(2+R)}
\ge \frac{c'}{R^3\log(2+R)} .\quad} \tag{19}
$$

式 (19) 不依赖 \(p_*\) 的值，也不选择 SQ 记录。其单色奇路径与蓝色两访沿用已有的原图比较，倒数势权允许两枚蓝源在途经红路径时有不同的大小。[原生路径的逐层选点及单侧比较](tetrahedron-contact.md) · [DCP 的三维红外与锐长度定理](https://arxiv.org/html/2404.05700v2)

### 与原尺度记录的关系

[原桥序结果式 (1)](ordered-pivotal-contact.md) 在每个充分大的 SQ 尺度给同一四盘 \(\mathcal D_R\ge c A_R^2/[B_R^2(1+\log B_R)]\)。端点时 \(B_R=R^{o(1)}\)、SQ 上 \(A_R\ge c\)，所以该结果本已在 **SQ 尺度**给 \(R^{-o(1)}\)。若 SQ 高度有界，其 \(c/[\log^2(2+R)(1+\log\log(3+R))]\) 更强。另有[两阶梯实时间结果](two-staircase-response.md) 给所有充分大整数尺度上的严格非零。式 (15)、(19) 把定量估计放到**同一指定四盘与每个充分大整数尺度**，(16)–(18) 使自由边界的半宽比可预先固定。
