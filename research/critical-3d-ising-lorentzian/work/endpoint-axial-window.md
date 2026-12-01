# 上端点的轴向振幅在每个截止前的窗口

取原三维最近邻临界无限自由态的 \(q(k)=G(ke_1)\)，置

\[
 A(k)=k^{3/2}q(k),\qquad M_R=2+\max_{1\le k\le R}A(k),\qquad
 p_*=\liminf_{k\to\infty}\frac{-\log q(k)}{\log k}.
\]

若 \(p_*=3/2\)，则 \(M_R=R^{o(1)}\)。结合原模型已有的单尺度结果，每个充分大整数截止 \(R\) 均满足

\[
 \frac1{\log M_R}
 \sum_{\lceil R/M_R^8\rceil\le k\le R}\frac{A(k)}{k}\longrightarrow\infty,
 \qquad
 \frac1{\log M_R}
 \sum_{\lceil R/M_R^8\rceil\le k\le R}\frac{A(k)^2}{k}\longrightarrow\infty.
 \tag{1}
\]

因此无界振幅可以在每个截止之前的 \(R^{1-o(1)}\le k\le R\) 中取得。要在无穷多个半径上得到 \(k^3q(k)^2\ge k^\epsilon\) 且 \(\epsilon>0\) 固定，仍须排除整个 \(p_*=3/2\) 分支。精确地，\(\limsup_k\log(k^3q(k)^2)/\log k=3-2p_*\)。

## 原论文的下界

Duminil-Copin–Panis 定理 1.3 在三维临界点给出

\[
 q(r)\left[\chi_{4r}+r\sum_{j\le4r}(j+2)q(j)\right]\ge c,\qquad
 \chi_r=\sum_{\|x\|_\infty\le r}G(x).                                    \tag{2}
\]

按平方和 \(B_r=\sum_{\|x\|_\infty\le r}G(x)^2\) 放松分母，原文 (1.41) 给 \(A(r)^2B_{4r}\ge c\)。注 1.9 的 \(B_{16r}^2\ge c\log r\) 是对累计平方和的结论。若 \(p_*>3/2\)，取 \(0<\epsilon<\min\{p_*-3/2,1/2\}\)，则 \(q(r)\le C r^{-3/2-\epsilon}\)。利用 MMS 逐壳求和，(2) 方括号至多 \(C r^{3/2-\epsilon}\)，乘积趋零，矛盾。故 \(p_*\le3/2\) 不需要先假定指数存在。[Duminil-Copin–Panis，式 (1.13)、(1.41) 和 (1.42)](https://arxiv.org/html/2404.05700v2#S1)

原文更早的定理 1.2 直接下盖反射和。它的二点形式同样允许达到 \(p_*=3/2\)。例如，仅用来检查不等式的标量核可取

\[
 g(x)=\frac1Z\int_0^{e^{-1}}
    t^{1/2}\exp\bigl(\sqrt{\log(1/t)}\bigr)e^{-t\|x\|_1}\,dt,\qquad g(0)=1 .
 \tag{3}
\]

它为坐标反射正的正定核，因为每个 \(e^{-t\|x\|_1}\) 都是三个一维指数协方差的乘积。其轴值渐近于 \(c r^{-3/2}\exp(\sqrt{\log r})\)。令 \(u=rt\) 直接用支配收敛即可，在 \(0<u<1\) 的慢变比至多 \(\exp(\sqrt{|\log u|})\)，在 \(u\ge1\) 至多一。对反射面 \(x_1=r\)，只留 \(x\in[r/8,r/6]^3\) 及其近邻有向边，则 \(g(x)-g(\mathcal R_r x)\ge c g(re_1)\)、\(g(y-\mathcal R_ry)\ge c g(re_1)\)。其余边均非负。故未放松的反射和本身至少 \(c r^3g(re_1)^2\to\infty\)，而该剖面仍有 \(r^3g(re_1)^2=r^{o(1)}\)。将 (3) 中的慢变因子取一，同一盒中的贡献就能支付正常数下界。这检验了两点不等式的推论范围，(3) 没有原最近邻 Ising 规格。[原论文定理 1.2 与折叠电流的证明](https://arxiv.org/html/2404.05700v2#S2.SS2)

## 原反射和的增长指数

对实际无限原格定义未放松的

\[
 D_r=\beta_c\sum_{\substack{x,y\in[-r,r]^3\cap\mathbb Z^3\\y\sim x}}
  [G(x)-G(\mathcal R_r x)]q(2|r-y_1|).
\]

无需假设轴向指数存在，有

\[
      \limsup_{r\to\infty}\frac{\log D_r}{\log r}=3-2p_* . \tag{4}
\]

为证下界，取 \(3r/5\le x_1\le13r/20\)、\(|x_2|+|x_3|\le r/5\)，每个 \(x\) 只留一枚横向近邻 \(y\)。此时 \(\|x\|_1<r\)、\(\|\mathcal R_r x\|_\infty\ge 5r/4\)、\(2|r-y_1|<r\)。MMS 及单调性保证这 \(c r^3\) 项各自从下贡献 \(q(r)[q(r)-q(\lfloor 5r/4\rfloor)]\)，其余项也非负。令 \(r_0=r,\ r_{i+1}=\lfloor5r_i/4\rfloor\)。于是

\[
 q(r_i)^2-q(r_{i+1})^2\le \frac{C D_{r_i}}{r_i^3}.
\]

在第一个 \(m\) 使 \(q(r_m)\le q(r)/2\) 时停止，用 \(\sum_{i<m}r_i^{-3}\le C r^{-3}\) 得 \(\max_{i<m}D_{r_i}\ge c r^3q(r)^2\)。若 \(q(r)\ge r^{-p_*-\eta}\)，从全尺度 \(q(k)\le C_\eta k^{-p_*+\eta}\) 可得 \(r_m\le C_\eta r^{(p_*+2\eta)/(p_*-\eta)}\)。选无界的这类 \(r\) 并令 \(\eta\downarrow0\)，对 \(p_*<3/2\) 即有 (4) 下界。端点 \(p_*=3/2\) 时用原定理 \(D_r\ge c\) 即可。上界直接取论文证明中对同一个 \(D_r\) 分区得到的 \(C q(\lfloor r/4\rfloor)[\chi_r+r\sum_{j\le r}(j+2)q(j)]\)，代入任意 \(\eta>0\) 的全尺度幂上包络。[Duminil-Copin–Panis，式 (1.12)、(1.14)–(1.19)](https://arxiv.org/html/2404.05700v2#S1.SS1)

若原轴向二点更有 \(q(r)=r^{-p}\ell(r)\)，\(1\le p\le3/2\)、\(\ell\) 正慢变，则这个原反射和在全体整数上有明确的首项。令 \(\theta u=(2-u_1,u_2,u_3)\)，则

\[
 \lim_{r\to\infty}\frac{D_r}{r^3 q(r)^2}
   =6\beta_c\!\int_{[-1,1]^3}
       \bigl[|u|_2^{-p}-|\theta u|_2^{-p}\bigr]
                  [2(1-u_1)]^{-p}\,du \ \in(0,\infty). \tag{5}
\]

确实，MMS 及正则变化给 \(\chi_r\asymp r^3q(r)\)。Qiu 的旋转不变性及穿孔空间的点态紧性使每个按 \(q(r)\) 归一的二点聚点径向，在轴上它由正则变化等于 \(|u|_2^{-p}\)。因此整个离散核在穿孔空间局部一致趋于此函数。去掉根与镜面的固定 \(\epsilon\) 邻域后，每个键方向的黎曼和给 (5) 中相同的积分。侧面边界缺少的方向在这里为零体积。[Qiu，三维旋转不变性与格点取值](https://arxiv.org/html/2611.35889)

根的 \(\epsilon r\) 盒中，反射磁腿至多 \(C q(r)\)，剩余一条磁腿由 Potter 界逐壳求和。归一费用至多 \(C_\eta(\epsilon+r^{-1})^{3-p-\eta}\)。在镜面领圈记 \(j=r-x_1\)。原式 (1.17) 给第一项差至多 \(C(j/r)q(r)\)，包括 \(j=0\) 时差为零。第二因子至多 \(C_\eta q(r)[r/(1+j)]^{p+\eta}\)，可覆盖近邻 \(y\) 恰落在镜面的情形。每层有 \(O(r^2)\) 个顶点，故归一费用至多 \(C_\eta(\epsilon+r^{-1})^{2-p-\eta}\)，取 \(0<\eta<2-p\) 即可撤去。积分在立方体内部除零测集外为正。特别地，在正则端点 \(D_r\) 与 \(\ell(r)^2\) 有确定的渐近比值。

## 在截止前保留平方壳

写 \(J_r=\sum_{k\le r}(1+k)q(k)\)、\(P_r=J_r/\sqrt r\)。此前利用真实厚壳筛分、四点树图和场极限证明，对每个固定 \(K\)，在起点和对数长度都趋于无穷的对数窗口中，\(P_r\le K\) 的对数比例趋零。具体而言，已有式 (6) 是先令起点趋无穷，再令窗口长度趋无穷。对移动窗口可选择一个充分大的固定子窗长度，将移动窗口分成这些子窗及一段余项。各个子窗起点均可超过固定长度对应的统一阈值，余项所占比例趋零，得到上述量词。已有结果还给 \(M_R\to\infty\)。[单尺度轮廓与低值的对数密度 (6)–(7)](marginal-shell-scale.md) · [历史振幅下界](marked-bubble-annulus.md)

取 \(W=8\log M_R\)、\(r=\lceil R e^{-W}\rceil\)、\(u=\lceil R e^{-W/2}\rceil\)。端点假设保证 \(W=o(\log R)\)，故 \(r\to\infty\)。在 \([u,R]\) 上，以上低值密度估计给

\[
 \frac1W\sum_{u\le n\le R}\frac{P_n}{n}\longrightarrow\infty.
\]

对每个 \(n\ge u\)，半径 \(k<r\) 对 \(P_n\) 的贡献至多 \(C M_R\sqrt{r/n}\le C/M_R\)，由 \((1+k)q(k)\le C M_R/\sqrt k\) 求和即得。其余部分交换有限求和次序，并用 \(\sum_{n\ge k}n^{-3/2}\le C/\sqrt k\)，可得

\[
 \sum_{u\le n\le R}\frac{P_n}{n}
    \le \frac{CW}{M_R}+C\sum_{r\le k\le R}\frac{A(k)}{k}.
\]

这给 (1) 第一式，第二式由 Cauchy–Schwarz 及 \(\sum_{r\le k\le R}1/k\asymp W\) 得到。按 MMS 的 \(G(x)\ge q(\|x\|_1)\) 计三维 \(\ell^1\) 球壳，亦有

\[
 \frac{B_R-B_{\lfloor r/4\rfloor}}{\log M_R}\longrightarrow\infty .
\]

式 (1) 的增长使用了原格厚壳提供的低值密度，保留了当前截止附近的实际环。要将它提高至固定正幂，需要对原折叠试验或其他临界观测取得带有该幂次的余量。发散的对数平均容许 \(A(k)=\exp(\sqrt{\log k})\) 这样的次幂量级。

同一定位也适用于未放松的 \(D_k\)。在 \(R/M_R^{10}\le n\le R/M_R^2\) 重复 (1) 的证明，仍可用 \(M_R\) 支付左端以前的历史，窗口的对数长度仍为 \(8\log M_R+o(1)\)。于是存在 \(n\) 在此窗口满足 \(A(n)\to\infty\)。由 \(n\le R/M_R^2\) 及 \(A(\lfloor R/2\rfloor)\le M_R\)，有 \(q(\lfloor R/2\rfloor)/q(n)\le C M_R^{-2}/A(n)\)。上面的倍率序列从 \(n\) 开始，首个达到 \(R/2\) 的半径小于 \(R\)，到该时已足以使轴值减半。故

\[
       \max_{\lceil R/M_R^{10}\rceil\le k\le R} D_k\longrightarrow\infty .
\]

这已把已发表的常数反射和下界改进成靠近每个截止的无界子读数。可用来产生额外正幂的原格量，是论文式 (2.15) 中随机折叠域的真实边界通量，或式 (2.25) 中保留源簇以后余图的磁腿与未删磁腿之比。原文在前者使用锐长度的常数下界，在后者使用 Griffiths 上界一。这两步的固定正幂收益仍待估计。

## 真正要抑制的余图磁腿

保留原证明最后一次 Griffiths 比较以前的读数。在关于 \(\mathcal R_R\) 对称的自由外图先作以下抽取。以 \(D_R\) 中各项的权重选择有向邻边 \(x,y\)，两点皆用该外图的二点。按 \(0x\) 有源电流抽取，条件于折叠图中的源分量不触及镜面。令 \(S\) 为含 \(0\) 的这个折叠分量及其镜像的并集。对初始权重为零的边无需抽条件律。记

\[
       H_R=\frac{G_{\Lambda\setminus S}(y,\mathcal R_R y)}
                   {G_\Lambda(y,\mathcal R_R y)}\in[0,1],
\]

删掉端点时分子取零。固定 \(R\) 后作自由耗尽，等价地可对以下不等式取有限外图的下极限。论文 (2.23)–(2.27) 正是将端点 \(y\) 的折叠磁腿留在该余图，分母中的源避面权为 \(G_\Lambda(0,x)-G_\Lambda(0,\mathcal R_R x)\)。结合 (2.15)–(2.18) 各域的单向扩大及临界锐长度下界，得

\[
                          D_R\,E[H_R]\ge c . \tag{6}
\]

在有限图归一的 \(D_R\) 先用同图二点，再取到上述全格值。此处只借原论文证明已用的同向不等式。[原真实折叠域、标边与条件余图，式 (2.15)–(2.28)](https://arxiv.org/html/2404.05700v2#S2.SS2)

若 \(p_*=3/2\)，则 \(q(s)=s^{-3/2+o(1)}\) 在全体大整数上成立。上界是 \(p_*\) 的定义，下界将每个 \(q(s)\le C_\eta s^{-3/2+\eta}\) 代回 (2)。固定 \(0<\kappa<1\)、\(b=\lfloor R^{1-\kappa}\rfloor\)。在 \(\|x\|_\infty\le b\) 部分，未除 \(D_R\) 的源端权至多 \(Cq(R)\chi_b\)（可把 \(R\) 换为固定倍数），故至多 \(R^{-3\kappa/2+o(1)}\)。在 \(0\le R-x_1\le b\) 的镜面领圈用原式 (1.17)，未归一权至多

\[
 C R q(\lfloor R/4\rfloor)\sum_{j\le 2b+2}(j+2)q(j)
    \le R^{-\kappa/2+o(1)} .
\]

于是 (6) 的正常数仍可只在
\(\mathcal I_R=\{\|x\|_\infty>b,\ R-x_1>b\}\) 读取。由 (4) 及 (6)，所有充分大的 \(R\) 都有

\[
  \mathbb P\{\mathcal I_R,\ H_R\ge c' /D_R\}
             \ge c'/D_R=R^{-o(1)}. \tag{7}
\]

这条长磁腿的两个端点 \(y,\mathcal R_R y\) 分别紧邻去掉的 \(x,\mathcal R_R x\)，而且相距至少 \(2b-O(1)\)。若能对 \(E[{\bf1}_{\mathcal I_R}H_R]\) 在无穷多个尺度上给出任何固定负幂上界，就与 (6)–(7) 矛盾。这样的原格屏蔽会排除端点，目前实际得到的是 (7) 对端点分支的必要条件。
