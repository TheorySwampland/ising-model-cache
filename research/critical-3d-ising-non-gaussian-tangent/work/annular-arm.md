# 好环带尺度上的单臂与簇质量

**结论。** 对 AV19 使用的同一批尺度，给出不假定临界指数的自由单臂下界。进一步，待证的 wired 上界等价于一个跨边界条件的比较：wired 单臂概率至多为自由态中「远环带含有至少涨落量级质量」的概率的常数倍。本笔记证明等价及下界，不证明上界。

## 定义

沿用 [AV5–AV6](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md#3-a-finite-annulus-and-an-exact-covariance-sum) 的内块 \(B_R\) 和环带 \(D_R\)，其中 \(D_R\subset B_{\widehat R}\setminus B_{3R+1}\)，\(\widehat R\le C R\)。记
\[
n=|B_R|,\quad s=\sqrt{V_R},\quad C_R=\operatorname{Cov}_\mu(S_R,\sum_{y\in D_R}\sigma_y).
\]
独立地从 \(B_R\) 均匀取根 \(x\)，在无限体积零场自由 FK-Ising 中设 \(Z=|C(x)\cap D_R|\)，\(H=\{x\text{ 连到 }B_{2R}\text{ 的外邻边界}\}\)。令 \(q_R=M_R^+/n\) 为对应普通 wired 有限箱的一臂概率（同样平均根）。走到 \(D_R\) 必须经过外邻边界，且条件外部边给出的 FK 边界划分被 fully wired 支配。因此
\[
\Pr(Z>0)\le \Pr(H)\le q_R.
\tag{1}
\]
这里 \(H\) 只需边界首次抵达以前的边；有无更远的自由态连通不改变支配方向。

## 三阶矩、自由单臂下界

设 \(G(y)=\mu(\sigma_0\sigma_y)\)、\(\chi_R=\sum_{y\in B_R}G(y)\)。对固定倍数 \(a\ge1\)，
\[
V_R\asymp R^3\chi_R,\qquad \chi_{\lceil aR\rceil}\le C_a\chi_R.
\tag{2}
\]
证明：对每个位移 \(y\in B_R\)，\(B_R\cap(B_R-y)\) 至少有 \((R+1)^3\) 个点，所以 \(V_R\ge (R+1)^3\chi_R\)。另一方面 \(V_R\le n\chi_{2R}\)。为比较 \(\chi_{\lceil aR\rceil}\) 与 \(\chi_R\)，也可直接用 [sliding infrared bound](https://arxiv.org/html/1912.07973v4#S5.SS3) §5.3 的轴线比较加 MMS；以下给出一个只需正定性的积分比较。对任意 \(z\in\mathbb Z^3\)，方差正定给出
\(\sum_{x,y\in B_R}G(z+x-y)\le V_R\)。
以至多 \(C_a\) 个 \(B_R+z\) 覆盖 \(B_{\lceil aR\rceil}\)，并在每个平移求和中保留 \(|x-y|_\infty\le R\) 的项，可得
\(\chi_{\lceil aR\rceil}\le C_a V_R/R^3\)。
为得到反向的 \(V_R\lesssim R^3\chi_R\)，应用 [MMS 比较](https://arxiv.org/html/1912.07973v4#S5.SS1)：记 \(g(j)=G(je_1)\) 非增，则 \(g(3j)\le G(y)\le g(j)\) 对 \(|y|_\infty=j\) 成立。将轴线壳层按固定倍数 \(3\) 分组（\(j<6\) 的有限项由 \(\chi_R\ge1\) 吸收），得 \(\chi_{2R}\lesssim\chi_R\)。明确地，对 \(6\le j\le 2R\) 取 \(k=\lfloor j/3\rfloor\ge2\)，则 \(g(j)\le g(3k)\)、\(j^2\le C k^2\)，且 \(k\le R\)。因此 \(\sum_{j\le2R}(1+j)^2g(j)\le C \sum_{k\le R}(1+k)^2g(3k)\lesssim\chi_R\)。这证明 (2)。

Edwards–Sokal 给出 \(\mathbb E Z=C_R/n\)。对固定 \(x\)，将 [van Engelenburg–Garban–Panis–Severo, Prop. 4.11](https://arxiv.org/html/2510.23423v2#S4.SS6.SSS1) 对 \(y,z,t\in D_R\) 求和。四点同簇概率由三个二点配对上界控制，允许标签重合；或者先由 Edwards–Sokal 将其界于四自旋矩，再直接用 Lebowitz。三个配对的求和相同，因此
\[
\mathbb E[Z^3\mid x]\le 3\Big(\sum_{y\in D_R}G(y-x)\Big)
 \Big(\sum_{z,t\in D_R}G(t-z)\Big)
 \le C V_R\,\mathbb E[Z\mid x].
\tag{3}
\]
最后一步由 \(|D_R|\le C R^3\)、\(\chi_{2\widehat R}\lesssim\chi_R\) 与 (2)。平均根的位置后用 Hölder：
\[
\Pr(Z>0)\ \ge\ \frac{(\mathbb E Z)^{3/2}}{(\mathbb E Z^3)^{1/2}}
 \ \ge\ c\frac{C_R}{ns}.
\tag{4}
\]
当 \(C_R\ge V_R\) 时，由 (1) 得
\[
c\sqrt{\chi_R/R^3}\le \Pr(H)\le q_R,\qquad u_R=\frac{n q_R}{s}\ge c.
\tag{5}
\]
故所求是与这个下界同量级的 wired **上**界；(5) 本身不提高 Binder 下界。

## 质量比较的等价形式

在同一批好尺度上，固定上界 \(u_R\le U\) 蕴含存在只依赖 \(U\) 和固定几何的 \(a,b,c>0\)，使
\[
\Pr(a s\le Z\le b s)\ge c\,s/n .
\tag{6}
\]
证明：由 (1)，\(\Pr(Z>0)\le U s/n\)；取 \(a=1/(2(1+U))\) 得
\(\mathbb E[Z;Z\ge as]\ge\mathbb E Z-a s\Pr(Z>0)\ge V_R/(2n)\)。
由 (2) 有 \(\mathbb E Z\le C V_R/n\)，故 (3) 界 \(\mathbb E Z^3\le C s^4/n\)。对事件 \(Z\ge as\) 用 Hölder 得其概率至少 \(c s/n\)。Markov 给出 \(\Pr(Z>b s)\le C s/(bn)\)，取 \(b\) 足够大即得 (6)。

反过来，只要在无穷多个好尺度上证明对固定 \(a>0\)
\[
q_R\le C\,\Pr(Z\ge a s),
\tag{7}
\]
由 \(\Pr(Z\ge as)\le C s/(a n)\) 即得有界 \(u_R\)，再由 AV19 得所需 Binder 下界。若已知 \(u_R\le U\)，(6) 又推出 (7)（带依赖 \(U\) 的常数）。所以「存在适当固定 \(a,C\) 使 (7) 在无穷多个好尺度成立」与原来的有界子列条件等价。新表述需要证明的是 **wired 的一臂确实对应自由态的宏观簇质量**；仅把自由事件换成「走到边界」并不给 (7)。未证明这一步，也不声称新的文献上界。
