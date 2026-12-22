# 窗方差给出的无限体积 FK 单臂下界

在零场三维临界无限体积自由 FK–Ising 律下，记
\[
 \pi(n)=\phi(0\leftrightarrow\partial[-n,n]^3),\qquad
 \chi_R=\sum_{|x|_\infty\le R}\phi(0\leftrightarrow x).
\]
边界取格点内顶点边界。原点的开路在到达该边界时停止。以下主张都在这同一无限体积律上，且无须取格距子列。

## 从承载方差的簇到单臂

取单元的固定非负窗，令 \(m_C=b_R\sum_{x\in C}\psi(x/R)\)，\(Q=\sum_Cm_C^2\)，\(Z=\sum_{\operatorname{diam}_\infty C>2n}m_C^2\)。颜色条件二阶矩给出 \(\mathbb E Q=1\)，条件 Jensen 和铁磁 Ising 四阶界给出 \(\mathbb E Q^2\le\mathbb EX_{1/R}(\psi)^4\le3\)。对短簇的每个点对有 \(|x-y|_\infty\le2n\)，取期望并对位移用 Cauchy–Schwarz，得到
\[
 \mathbb EZ\ge 1-C_\psi\chi_{2n}/\chi_R.
\]
对 \(Z\ge0\)，Hölder 给出 \(\mathbb EZ\le(\mathbb E\sqrt Z)^{2/3}(\mathbb EZ^2)^{1/3}\)。每个直径大于 \(2n\) 的簇从其任一顶点都能通到以该点为中心的半径 \(n\) 处。因此
\[
 \frac{(\mathbb EZ)^{3/2}}{\sqrt3}\le\mathbb E\sqrt Z
 \le\mathbb E\sum_{\operatorname{diam} C>2n}m_C
 \le b_R\sum_x\psi(x/R)\,\pi(n).
\]
归一化比较 \(b_R\asymp(R^3\chi_R)^{-1/2}\) 遂给出有限尺度式
\[
 \boxed{\quad \pi(n)\ge c_\psi
  \sqrt{\chi_R/R^3}\,[1-C_\psi\chi_{2n}/\chi_R]_+^{3/2}.\quad}
 \tag{1}
\]
这是把短簇删除误差用回几何概率的一种方式；保留了全部原始 FK 质量。

**全尺度推论。** 取 \(R=\lceil n^{3/2}\rceil\)。滑动红外界给出 \(\chi_{2n}\le C n^2\)。仓库的严格磁化率增长结论给出 \(\chi_R/R^{4/3}\to\infty\)，于是 (1) 的方括号趋于一，而 \(\sqrt{\chi_R/R^3}/n^{-5/4}\to\infty\)。故
\[
 \boxed{\displaystyle\lim_{n\to\infty} n^{5/4}\pi(n)=\infty .} \tag{2}
\]
若仅采用较弱的 \(\chi_R\ge cR^{4/3}\)，取 \(R=\lceil A n^{3/2}\rceil\) 和足够大的固定 \(A\)，已得到 \(\pi(n)\ge c' n^{-5/4}\)。这些结论均未假设 \(\eta\) 存在。输入见[严格磁化率下界及其反射、红外输入](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)。

**固定比例。** 在[磁化率记录尺度](logarithmic-selection.md) (8) 上，任取记录参数 \(0<q<4/3\)。选择仅依赖于 \(q,\psi\) 的小常数 \(\varepsilon>0\)，即对所有充分大的此类 \(R\) 有 \(C_\psi\chi_{2\lfloor\varepsilon R\rfloor}/\chi_R\le1/2\)。从而在正下对数密度的尺度上，
\[
 \pi(\lfloor\varepsilon R\rfloor)\ge c\sqrt{\chi_R/R^3}.
 \tag{3}
\]
这里的概率是几何单臂概率；(3) 没有控制穿越簇如何在窗内彼此连接。

## 可直接检测远源的单臂不等式

其实可以在单个尺度上选取窗的形状。对任何非负、有限支撑且与 \(\Lambda_{n-1}\) 不交的格点权重 \(f\)，有
\[
 \pi(n)\ge
 \frac{\sum_x f_xG(x)}{\sqrt{3\sum_{x,y}f_x f_y G(x-y)}}.
 \tag{1a}
\]
分母正时右边可对 \(f\) 取上确界。令 \(Y=\sum_x f_x\mathbf1_{\{0\leftrightarrow x\}}\)。四点同簇概率由自旋四点函数控制，再用 Lebowitz 配对上界，逐项求和给出 \(\mathbb E Y^3\le3(\mathbb E Y)\sum f_x f_yG(x-y)\)。同时 \(\mathbb P(Y>0)\le\pi(n)\)，而 Hölder 给出 \(\mathbb P(Y>0)\ge(\mathbb E Y)^{3/2}/(\mathbb E Y^3)^{1/2}\)。这证明 (1a)。

取 \(f=\mathbf1_{\Lambda_R\setminus\Lambda_{n-1}}\)。在这个窗上 \(\sum f_x f_yG(x-y)\le C R^3\chi_{2R}\le C'R^3\chi_R\)，故还有
\[
 \pi(n)\ge c\frac{\chi_R-\chi_{n-1}}{\sqrt{R^3\chi_R}},\qquad R\ge n.
 \tag{1b}
\]
这给出 (2) 的另一条直接证明，并把同阶两点配对留在了原格点上。

还有一个与场切线选择相容的无条件子列结论。记 \(\rho=\limsup \log\chi_R/\log R\in[3/2,2]\)。对任意 \(0<q<\rho\)，\(\chi_{2^j}/2^{qj}\) 有无界的严格纪录值。在这些纪录上令 \(R=2^j\)、\(n=R/2\)，则 \(\chi_n\le2^{-q}\chi_R\)，且充分大纪录上 \(\chi_R\ge R^q\)。代入 (1b)，最后令 \(q\uparrow\rho\)，得到
\[
 \limsup_{n\to\infty}\frac{\log\pi(n)}{\log n}
 \ \ge\ -(3-\rho)/2\ \ge\ -3/4.
 \tag{1c}
\]
这个结论只选择单臂概率的子列。数值 \(3/2\le\rho\) 来自[临界 bubble 发散与 MMS 比较](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)。

在 \(3/4\) 端点还可以去掉子列下界的次幂损失：
\[
 \limsup_{j\to\infty}2^{3j/4}\pi(2^j)>0 .
 \tag{1d}
\]
先证 \(\limsup_n\chi_n/n^{3/2}>0\)。反设此比趋零，令 \(q(k)=G(ke_1)\)。MMS 蕴涵 \(q(k)\le C\chi_{Ck}/k^3=o(k^{-3/2})\)，从而 \(H_n=\sum_{k\le n}(k+2)q(k)=o(\sqrt n)\)。反射两点下界 \(q(n)\ge c/(\chi_{4n}+nH_{4n})\) 随即给出 \(n^{3/2}q(n)\to\infty\)，矛盾。反射式及原论文出处见[磁化率原稿 (3)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)。磁化率单调，故在二次幂上也有这个正上极限。

其次取 (1b) 中的 \(R=2r,n=r\)，得到
\[
 \sqrt{\chi_{2r}}-\sqrt{\chi_r}\le C r^{3/2}\pi(r).
\]
若 \(2^{3j/4}\pi(2^j)\to0\)，在 \(r=2^j\) 望远镜求和即得 \(\sqrt{\chi_{2^N}}=o(2^{3N/4})\)。具体地，将任意固定初段的和除以 \(2^{3N/4}\) 后趋零，尾部则由 \(\sup_{j\ge J}2^{3j/4}\pi(2^j)\) 乘一个可求和几何级数控制。这和第一步矛盾，证明 (1d)。

## 在假设二点指数存在时

若 \(G(x)=|x|^{-1-\eta+o(1)}\) 于所有 \(|x|\to\infty\)，则 \(\chi_R=R^{2-\eta+o(1)}\)，且已知 \(0\le\eta\le1/2\)。对任意固定 \(t>0\) 在 (1) 取 \(R=\lceil n^{1+t}\rceil\)，有 \(\chi_{2n}/\chi_R\to0\)。取对数后令 \(t\downarrow0\) 得到
\[
 \liminf_{n\to\infty}\frac{\log\pi(n)}{\log n}
       \ge-\frac{1+\eta}{2}\ge-\frac34 .
 \tag{4}
\]
(4) 也可用文献中的单根环带计数直接得到。令 \(A=\Lambda_{2n}\setminus\Lambda_{n-1}\)，\(Y=|C(0)\cap A|\)。同簇四点概率由三个两点配对之和控制，因而
\[
 \mathbb E Y^3\le3 (\mathbb E Y)|A|\chi_{4n},\qquad
 \pi(n)\ge\frac{(\mathbb E Y)^{3/2}}{(\mathbb E Y^3)^{1/2}}
 \ge\frac{\sum_{x\in A}G(x)}{\sqrt{3|A|\chi_{4n}}}.
 \tag{5}
\]
在分子与分母同时代入所假设的二点指数，就得到 (4)。该核对还说明使用窗方法时并未把接线边界条件的概率误用于自由无限体积律。

van Engelenburg、Garban、Panis 与 Severo 在 arXiv:2510.23423v2 的定理 1.12 在假设 \(\eta\) 存在时给出 \(n^{-5/4+o(1)}\) 下界。其证明 (4.101)–(4.104) 对三阶矩使用了与 \(\eta\) 无关的红外上界。以上比较针对该定理的这一版本；没有给出单臂概率的匹配上界或证明其指数存在。[论文定理与原证明](https://arxiv.org/html/2510.23423v2#S4.SS6.SSS4)
