# 原场高斯会迫使同一重叠图两侧的磁化响应渐近独立

令 $M_I^+(q)=E[\prod_{i\in I}U(g_i)\mid q]$，$M_J^-(q)=E[\prod_{j\in J}V(g_j)\mid q]$，其中形状均非负，列表长度为偶数，允许重复探针。可取有限自由盒，也可用[无限重叠域的条件自由律](infinite-overlap-domain.md)。$q$ 增大时，第一类条件矩递增，第二类递减，这是域内自旋的 GKS 单调性。零场条件下奇矩恒为零。对两种有限的列表族，用 $X=(M^+_I)_I$、$Z=(-M^-_J)_J$ 表示同时递增的两组变量。

## 有限尺度上的估计

设 $F,G$ 分别是两组变量上的有界函数，坐标 Lipschitz 常数分别为 $l_I,k_J$。有

$$
 \begin{aligned}
 |\operatorname{Cov}(F(X),G(Z))|
 &\le \sum_{I,J} l_Ik_J\operatorname{Cov}(M_I^+,-M_J^-),\\
 \operatorname{Cov}(M_I^+,-M_J^-)
 &=-\operatorname{Cov}(\textstyle\prod_{i\in I}U(g_i),
                         \textstyle\prod_{j\in J}V(g_j))\ge0. \tag{1}
 \end{aligned}
$$

后一等式是给定全图 $q$ 的两域独立。写 $L=\sum l_I X_I$、$K=\sum k_JZ_J$。$L\pm F$ 和 $K\pm G$ 都对 $q$ 递增，在重叠律下两两满足 FKG。相同符号和相反符号各加一遍即得前一界。若 $|I|=|J|=2$，右侧该项恰为这四个原磁化探针的负四阶累积量的一半。这是旧稿 (27) 经本单元正交归一换算后的读数。[四探针的原条件协方差](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/fk-fourth-defect.md#a-rotated-replica-connection-criterion)因此任一域二点向量的非线性读数同对域读数的协方差，已能被指定的一组原四点严格控制。

例如仅取两张分离切片的同一磁腿 $g,h$，写 $A=M^+_{gh}$、$B=M^-_{gh}$。两者同分布，固定 $s,t$ 有 $P(A>s,B>t)\le P(A>s)P(B>t)$。层饼公式给

$$
 \frac12 d^\sigma_{gghh}=\int_0^\infty\!\int_0^\infty
     [P(A>s)P(B>t)-P(A>s,B>t)]\,ds\,dt . \tag{2}
$$

这个读数只需同一批原重叠图上的两个域二点核。每个阈值的联合亏损都贡献同一符号。在严格记录上 $A,B$ 各自有方差下界且有一致高阶矩界，但 (2) 还须证明它们在共同取值上的约束。

## 两侧都承载同一空间几何的四点作用

反设沿某条严格记录子列原无限磁化场高斯，则 (1) 右侧每个固定阶的项都趋于零。独立的两原场趋于相同协方差的高斯，正交和差 $U,V$ 也趋于独立高斯。矩传递允许取每个固定乘积，[切片平滑](sharp-time-trace.md)处理同层插入。在固定宽高比的自由盒也成立：任一固定阶大于二的偶 Ursell 函数有固定符号且绝对值随加键递增，逐项用同探针的原无限态累积量上盖。盒的二点若有多个聚点可继续选子列；每个聚点的同阶矩都服从相应的高斯配对。因此即使盒二点改变，右侧仍趋零。[Camia–Jiang–Newman 定理](https://arxiv.org/abs/2207.12247) · [更正后的证明](https://arxiv.org/abs/2611.09151)

两种条件矩向量由条件 Jensen 及原场矩界而紧。由 (1)，每个联合聚点都是两边边际的乘积。两边取同一组列表时，去掉 $Z$ 的负号，两侧边际相同。这一独立性还传给两个向量各自的连续函数，特别是由条件二、四点构成的域内四点缺口。

由[异号域的分离四点下界](disagreement-slice-deficit.md)，可在进一步子列上固定两层的四枚分离探针 $A,B,C,D$，使一侧 $P(d^-_{ABCD}\ge c)\ge p>0$。选连续的截断 $0\le\phi\le1$，在 $[c,\infty)$ 上为一，在 $(-\infty,c/2]$ 上为零。两边均有 $E\phi(d^\pm)\ge p$。上述因子分解便给

$$
 \liminf P_q(d^+_{ABCD}>c/2,\ d^-_{ABCD}>c/2)\ \ge\ p^2. \tag{3}
$$

截断二点腿的过大尾部仍保住正常数概率，因各条件腿有任意固定阶的一致矩界。故在同一个 $q$ 上，两侧各自都能以尺度无关的条件概率接通同一四盘的域内带源电流。独立在两域中抽取这些电流时，两套接通图实际完全不共顶点。因而若能证明如此同时承载四盘的两域事件概率低于 (3) 的要求，就会排除原高斯子列。当前未排除三维中两张互不共点的图并行经过这些盘。计入临界原域几何的同时发生率仍是必要步骤。
