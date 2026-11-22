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
证明：对每个位移 \(y\in B_R\)，\(B_R\cap(B_R-y)\) 至少有 \((R+1)^3\) 个点，所以 \(V_R\ge (R+1)^3\chi_R\)。另一方面 \(V_R\le n\chi_{2R}\)。固定 \(a\)，取 \(r=\lfloor R/2\rfloor\ge 1\)，用有界数量（依赖 \(a\)）的 \(B_r+z\) 覆盖 \(B_{\lceil aR\rceil}\)。由 Cauchy–Schwarz，
\(\sum_{x,y\in B_r}G(z+x-y)\le V_r\)；每个 \(\|y-x\|_\infty\le r\) 的位移至少出现 \((r+1)^3\) 次，故 \(\sum_{v\in B_r+z}G(v)\le V_r/(r+1)^3\lesssim\chi_R\)，最后一步用 \(2r\le R\)。这给出 (2)；有限小尺度由常数吸收。

Edwards–Sokal 给出 \(\mathbb E Z=C_R/n\)。对固定 \(x\)，将 [van Engelenburg–Garban–Panis–Severo, Prop. 4.11](https://arxiv.org/html/2510.23423v2#S4.SS6.SSS1) 对 \(y,z,t\in D_R\) 求和。四点同簇概率由三个二点配对上界控制，允许标签重合；或者先由 Edwards–Sokal 将其界于四自旋矩，再直接用 Lebowitz。三个配对的求和相同，因此
\[
\mathbb E[Z^3\mid x]\le 3\Big(\sum_{y\in D_R}G(y-x)\Big)
 \operatorname{Var}_\mu\!\Big(\sum_{z\in D_R}\sigma_z\Big)
 \le C V_R\,\mathbb E[Z\mid x].
\tag{3}
\]
最后一步亦可直接用有限平铺和 \(L^2\) 三角不等式：\(D_R\) 由固定数目的 \(B_R\) 平移组成。平均根的位置后用 Hölder：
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

## 把未证比较拆成两个检验

记 \(p_R=\Pr(H)\)、\(\ell_R=s/n\)。在好尺度上，(4) 给 \(p_R\ge c\ell_R\)，且 \(q_R\ge p_R\)。因此
\[
u_R=q_R/\ell_R=(q_R/p_R)(p_R/\ell_R)
\]
有界，当且仅当两个因子都在**同一无穷好尺度集**有界。第一个因子量化边界 wiring 会把单臂事件放大多少。

第二个有独立的自由态判据：\(p_R/\ell_R\) 有界，当且仅当存在固定 \(a,\delta>0\) 使 \(\Pr(Z\ge as\mid H)\ge\delta\)。正向将 (6) 的证明中 \(\Pr(Z>0)\le U\ell_R\) 换为同样足够的 \(p_R\le U\ell_R\)，再除以 \(p_R\)。反向用
\[
a s\,\delta\,p_R\le\mathbb E Z=C_R/n\le C V_R/n .
\]
这两个检验分别排除「自由态的臂抵达边界，但在远处承载不了足够质量」与「更换边界条件使单臂概率膨胀得过多」。只做固定窗口的 IIC 收敛不支付其中任何一个；也不能把分别发生在不同尺度集的两个有界性拼接起来。下一个可用的结果应控制至少一个因子，或者给出 (7) 的联合比较。
