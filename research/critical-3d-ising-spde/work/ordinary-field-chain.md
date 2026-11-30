# 从零外场启动的辅助抽样与高斯假设下的扩散

2026-11-30，作者推导。[单同伴热浴](feedback-return.md)的全时间静态比较使用倾斜初态。本稿研究另一种辅助动力学，其第一步直接取原始零场样本。每步需要在指定的普通实外场中抽一个平衡自旋构型。它消去初始平方倾斜与未知微观混合时间在数学判据中的位置；实际施行一次完整平衡抽样仍有其计算代价。

## 任意缓慢发散的步数足够

沿用[题面](../input/problem.md)的方差一探针 \(Y\)，其零场律所属的临界自由态为 \(\mu\)，普通实外场态为 \(\mu_h\propto e^{hY}\mu\)。从 \(H_0=0\) 开始，每一步依次独立按相应的条件律抽样：
\[
  \sigma^{(j+1)}\sim\mu_{H_j},\qquad H_{j+1}=Y(\sigma^{(j+1)})+G_{j+1},
       \qquad G_{j+1}\sim N(0,1).
 \tag{1}
\]
第二步的高斯噪声独立于本步自旋和以往记录。该 Gibbs 采样器保持[联合辅助场测度](path-entropy.md)：自旋边际是 \(\nu\propto e^{Y^2/2}\mu\)，场边际是 \(\pi(h)\propto e^{-h^2/2}\mu(e^{hY})\)。只有辅助步数 \(j\) 是这里的时间。

任取固定 \(K>0\)，任取预定的整数 \(n_R\to\infty\)，均有
\[
 \limsup_{R\to\infty}D_R>0
 \quad\Longleftrightarrow\quad
 \limsup_{R\to\infty}\mathbb P_{R,0}(|H_{n_R}|\le K)>0 .
 \tag{2}
\]
右端始终采用 (1) 的零外场启动，首次自旋抽样取自原临界自由态。该结论没有要求 \(n_R\) 足以在每个 \(R\) 混合。

证明用到折叠链 \(|H_j|\) 的单调性。给定 \(|h|\)，\(|Y|\) 的条件律相对零场幅值律的密度正比于 \(\cosh(h|Y|)\)。当 \(|h|\) 增大时该族具有单调似然比。再给定 \(|Y|=y\)，\(|y+G|\) 对 \(y\ge0\) 随机递增，由中心区间的高斯积分求导即得。因此折叠核保持随机序。从最小初态零起步，它的单时分布随时间随机递增，且每一时刻均由折叠平稳律从上支配。如果 \(D_R\ge d>0\)，已有 \(Z_R\le C d^{-1/4}\)，而在 \([-K,K]\) 上 \(\mu(e^{hY})\ge1\)，故 \(\pi([-K,K])\ge c_{K,d}>0\)。这给出正向蕴含，且在这串尺度上对所有 \(n\) 同时成立。

若 \(D_R\to0\)，零场 \(Y\Rightarrow N(0,1)\)。这由 Lee–Yang 乘积中 \(\sum p_i^2=D_R/3\to0\) 与 \(\max p_i\to0\) 得到。在任意固定的有界实场区间，指数矩一致可积。因此若 \(h_R\to h\)，\(\mu_{h_R}\) 下的 \(Y\) 收敛到 \(N(h,1)\)，可对 (1) 的各固定步逐步取极限。特别地 \(H_n\Rightarrow N(0,2n)\) 对每个固定 \(n\ge1\) 成立。由时间单调性，\(n_R\ge n\) 时的中心区间概率至多是第 \(n\) 步的值。先令 \(R\to\infty\)，再令 \(n\to\infty\)，右端概率趋零。这个极限次序给出 (2) 的反向蕴含和任意慢时钟的自由度。

## 这个辅助时钟的弛豫尺度

写 \(M(h)=\mu(e^{hY})\)，\(\epsilon=(D_R/3)^{1/4}\)。链 (1) 在 \(L^2(\pi)\) 中的谱隙满足
\[
 c\epsilon^2\ \le\ {\rm gap}\ \le\ C\epsilon^2.                 \tag{3}
\]
这里的一步允许完整重抽有外场的自旋，式 (3) 不给出原逐点热浴的谱隙。

证明。由 GHS 及翻转对称，\((\log M)''(h)=\operatorname{Var}_{\mu_h}Y\le1\) 在整个实轴成立。故 \(\pi\) 对称且对数凹。对 \(x\ge0\)，对数凹性给 \(\int_x^\infty\pi(s)\,ds\le\pi(x)/(2\pi(0))\)：把 \(\pi(x+z)/\pi(x)\) 与 \(\pi(z)/\pi(0)\) 比较后积分。在正半轴对 \([f-f(0)]^2\) 使用分部积分与 Cauchy–Schwarz，再用对称性处理负半轴，得到 \({\rm Var}_\pi f\le\pi(0)^{-2}\mathbb E_\pi|f'|^2\)。可先取光滑有界函数，再逼近。这里 \(\pi(0)^{-2}=2\pi_{\mathrm{num}}Z_R^2\)，\(\pi_{\mathrm{num}}\) 是圆周率。

给定任意有界自旋观测 \(F\)，\(g(h)=\mu_h F\) 有 \(|g'(h)|^2=|\operatorname{Cov}_{\mu_h}(F,Y)|^2\le{\rm Var}_{\mu_h}F\)。于是
\[
 {\rm Var}_\nu F
 \le[1+\pi(0)^{-2}]\,\mathbb E_\pi{\rm Var}_{\mu_h}F .
\]
右端的方差平均是自旋到场再回到自旋的一步 Dirichlet 型。条件期望算子 \(T:F(\sigma)\mapsto g(h)\) 在中心化 Hilbert 空间上与其伴随分别给出场链 \(TT^*\) 和自旋链 \(T^*T\)；二者范数均为 \(\|T\|^2\)。这证明下界，使用了 \(Z_R\asymp\epsilon^{-1}\)。场链上试取 \(f(h)=h\)，其 Dirichlet 型是 \(\mathbb E_\nu{\rm Var}(H\mid\sigma)=1\)，而 \({\rm Var}_\pi H\asymp\epsilon^{-2}\)，得上界。[静态包络及二阶矩](path-entropy.md) · [一维对数凹等周估计的背景](https://www-users.cse.umn.edu/~bobko001/papers/1999_AOP_Isop.pdf)

## 假设高斯化时的两种时间尺度

若 \(D_R\to0\)、整数 \(n\to\infty\)、\(n\epsilon^2\to0\)，则从零启动时 \(H_{\lfloor nt\rfloor}/\sqrt n\) 在有界时间区间趋向方差率为二的布朗运动。在交界时钟 \(n=\epsilon^{-2}\) 上，极限可为非线性扩散。具体地，Lee–Yang 乘积
\[
 M(h)=e^{g h^2/2}\prod_i(1+p_i h^2/2),\quad
 g+\sum_i p_i=1,\quad \sum_i p_i^2=\epsilon^4
\]
给 \(z_i=p_i/\epsilon^2\le1\)、概率测度 \(\alpha_R=\sum_i z_i^2\delta_{z_i}\)。在任意 \(\alpha_R\Rightarrow\alpha\) 的子列上，\(\epsilon H_{\lfloor t/\epsilon^2\rfloor}\) 趋于从零启动的
\[
 dX_t=-\frac{X_t^3}{2}\left(\int_{[0,1]}
             \frac{\alpha(dz)}{1+z X_t^2/2}\right)dt+\sqrt2\,dB_t .
 \tag{4}
\]
这里允许零点权重逃向 \(z=0\)。静态端点乘积及其谱形状依赖已有先例；(4) 指定的是普通外场完全刷新核的过程极限。[Camia–Jiang–Newman](https://arxiv.org/abs/2111.05146) · [本机 Lee–Yang 乘积原稿](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md)

证明要点如下。令 \(m=(\log M)'\)，\(d(h)=h-m(h)\)。一步增量可写为 \(-d(h)+\eta\)，其中 \(\mathbb E[\eta\mid h]=0,\ \mathbb E[\eta^2\mid h]=1+m'(h)\)。由 \((\log M)''\le1\) 在 \([h,h+s]\) 积分并加入独立高斯噪声得 \(\mathbb E[e^{s\eta}\mid h]\le e^{s^2}\)，包括负 \(s\)。对实 \(h\)，乘积公式给
\[
 d(h)=\frac{\epsilon^4 h^3}{2}
       \int\frac{\alpha_R(dz)}{1+z\epsilon^2 h^2/2},
 \qquad 0\le d'(h)\le 3\epsilon^4 h^2/2 .
\]
又有 \(|m(h)|\le |h|\)，故 \(\mathbb E[H_{j+1}^2\mid h]\le h^2+2\)；用统一四阶创新矩并展开 \(m(h)+\eta\)，从零起步得 \(\mathbb E H_j^4\le C(1+j)^2\)。在第一个时钟，将最多 \(nt\) 步漂移绝对值之和除以 \(\sqrt n\)，期望至多 \(C_t\epsilon^4 n^2=o(1)\)。条件括号除以 \(n\) 一致趋于 \(2t\)，因为方差误差的期望至多 \(C_t\epsilon^4 n\)；统一四阶矩给 Lindeberg 条件。鞅功能中心极限定理得到布朗运动。

在第二个时钟，令 \(x=\epsilon h\)。每单位时间的条件漂移为 \(-d(x/\epsilon)/\epsilon\)，在紧集上一致收敛到 (4) 的漂移，条件方差率趋于二；其误差由 \(d'(x/\epsilon)\le 3\epsilon^2 x^2/2\) 控制。高阶增量的 Lindeberg 条件来自同一创新界。首次离开 \([-b,b]\) 时停住 \(x\)，用每步条件平方增量界 \(\mathbb E[x_{j+1}^2\mid x_j]\le x_j^2+2\epsilon^2\) 得有限时间的离开概率至多 \(2(t+1)/b^2\)。停前漂移有界、鞅在短时间段的二阶增量有界于时间长度加一步，给出紧性与连续极限；对紧支撑光滑测试作二阶 Taylor 展开识别极限鞅问题。极限漂移局部 Lipschitz 且朝内，具有唯一非爆炸解，从而去掉停止。式 (4) 的小振幅三次系数总是 \(-1/2\)，即使它正是在原场高斯化的假设下导出的。观察到辅助过程的非线性不蕴含原零场非高斯。

## 用稀疏普通外场实现发散步数

用[稀疏源原稿](sparse-tilt.md)的 \(X\) 表示每个 \(L^3\) 胞内只留一个自旋、按自己的零场方差重新标准化后的正线性探针。令 \(b=L/R+L^3S\le c\)。对给定 \(h\)，在相同普通外场参数处，细、粗自旋条件律 \(\mu_{hY},\mu_{hX}\) 的正向 KL 至多 \(Cb h^2\)。同稿的场平移估计和带符号协方差比较给
\[
 \mu_{hY}[(X-Y)^2]\le C(b+b^2h^2).
\]
具体说，归一化使系数和的差增加一个 \(O(b)Y\)，其均值至多 \(O(b|h|)\)，总零场方差至多 \(Cb\)；在同号场下带符号方差仍由零场控制。给定自旋后，两种高斯更新的条件相对熵恰为 \((X-Y)^2/2\)。路径链式法则和 \(\mathbb E H_j^2\le 2j\) 从零外场起步给出前 \(n\) 步完整辅助记录的相对熵至多 \(Cbn^2\)。粗过程只需锚点上的外场；若要求完整记录，可由原态在锚点给定时的条件律还原其它自旋。

故在 \(b_R\to0\) 时可取任意 \(n_R\to\infty\)、\(b_Rn_R^2\to0\)，保留 (2) 的区间判据。这个结论对零外场启动的有限步实验有效。比如取 \(L=\lfloor R^{4/9}/\log R\rfloor\)、\(n_R=\lfloor\log R\rfloor\)，由 \(S\le CR^{-4/3}\) 可用。要将方法转成非高斯证明，仍需在**无界步数**上证明中心区间有尺度无关的正质量。只控制原态准备后的固定步，或只识别 (4) 的非线性，均未支付这一点。
