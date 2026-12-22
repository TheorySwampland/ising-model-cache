# 随机稀疏格点上检出原自旋关联的阈值

在 $\Lambda_R=[-R,R]^3\cap\mathbb Z^3$ 各站独立地以概率 $p$ 选取，观察所选的位置及各自旋。$P$ 表示原临界零场自由态的观测律，$Q$ 表示用独立公平自旋作相同观测的律。以下全变差取 $\sup_E|P(E)-Q(E)|$。写 $G_{xy}=E_0\sigma_x\sigma_y$，
$$
 S_R=\sum_{x<y\in\Lambda_R}G_{xy}^2,\quad
 v_R=p^2S_R,\quad \mathcal B_R=\sum_{|z|_\infty\le R}G(z)^2.
$$
任取格点的固定全序。因盒平移重叠、固定倍数壳比较及临界泡图发散，$S_R\asymp R^3\mathcal B_R$；$S_R$ 始终不计对角。则原格上有
$$
 v_R\to0\ \Longleftrightarrow\ d_{\rm TV}(P,Q)\to0,\qquad
 v_R\to\infty\ \Longleftrightarrow\ d_{\rm TV}(P,Q)\to1.          \tag{1}
$$
两假设的格点布局有同一分布，故这里的距离也等于给定布局的全变差在布局上的平均；在两个极限端点，给定布局的距离也依布局概率收敛。临界平均读取数为 $N_{\rm det}=|\Lambda_R|/\sqrt{S_R}\asymp R^{3/2}/\sqrt{\mathcal B_R}$。

相邻 FK 单元独立得到同一随机测站门槛，并在任意确定点集上给出小信号的首项。以下双向熵界将这个门槛联系到条件场律及完整似然。[确定点集的稀疏检验](../../critical-3d-ising-uniqueness-fk-geometry/work/sparse-spin-detection.md)

## 上界必须涵盖任意非线性检验

固定选中集合 $A$，依次揭开符号，令 $m_x$ 为揭开 $x$ 前的条件均值。相对公平二元律的熵至多 $m_x^2$（用相对熵不超过卡方散度）。此前每揭开一个 $y$，在原态预测 $\sigma_x$ 的鞅所增加的条件均方为
$\operatorname{Cov}(\sigma_x,\sigma_y\mid\mathrm{past})^2/\operatorname{Var}(\sigma_y\mid\mathrm{past})$。有限能量给分母一致正下界。固定的既往记录等于在一组格点钉住自旋；Ding–Song–Sun 任意外场比较将条件协方差上界于 $G_{xy}$（先在有限自由图施场，钉住后取极限）。由正交性、熵的链式法则及布局独立抽样，
$$
 D(P\Vert Q)\le C E_A\sum_{x<y\in A}G_{xy}^2=C v_R.             \tag{2}
$$
因此 $d_{\rm TV}\le\min\{\sqrt{Cv_R/2},\sqrt{1-e^{-Cv_R}}\}$。后一式由 Hellinger 亲和度下界 $e^{-D/2}$ 及 Cauchy–Schwarz 得出。[钉住自旋的外场比较](https://arxiv.org/abs/2107.09243) · [临界泡图发散，定理 1.8](https://arxiv.org/abs/2404.05700)

## 一个二次读数及一个普通磁窗足够

令 $\xi_x=\mathbf1_{\{x\in A\}}\sigma_x$，$T=\sum_{x<y}G_{xy}\xi_x\xi_y$。在 $Q$ 下均值为零、方差为 $v_R$；在 $P$ 下均值为 $v_R$。写 $H=(G_{xy})_{x,y\in\Lambda_R}$，其最大行和与算子范数至多 $C\chi_R$。原态中
$$
 \operatorname{Var}_P T\le C v_R(1+p\chi_R)^2 .                 \tag{3}
$$
同一条边的项至多贡献 $v_R$；恰有一个公共端点时，消去重复的自旋，贡献至多 $C p^3\operatorname{Tr} H^3$。四端点互异时用 Lebowitz 四点界，扣去两边内部配对后，余下两个交叉配对的贡献至多 $C p^4\operatorname{Tr}H^4$。$H$ 正定且 $\operatorname{Tr}H^2=2S_R+|\Lambda_R|\asymp S_R$，故有 (3)。

由 $\chi_R^2\le C S_R$（盒内二点和的 Cauchy–Schwarz），两假设下 $T$ 的二阶矩之和至多 $C(v_R+v_R^2)$。对 $P-Q$ 用 Cauchy–Schwarz，有 $d_{\rm TV}\ge c v_R/(1+v_R)$。若 $v_R\to\infty$ 且 $p\chi_R$ 有界，在 $T=v_R/2$ 分开两律的误判率由 (3) 趋零。若 $p\chi_R\to\infty$，取盒内一枚固定的非零正光滑窗。用 $(b_R/p)\sum \xi_x f(x/R)$ 估计其原场磁化，抽样均方误差为 $O((p\chi_R)^{-1})$。在 $Q$ 下这个估计量本身的方差为同一量级。原模型每个切线的该磁窗没有零点原子，故取一个充分慢地趋零的绝对值阈值即可分开两律。每个子列总能抽到上述两种情形之一；结合 (2) 得 (1)。

## 两点指数和两种读取预算

重建同一构型的入口磁化所需的点数阶是 $N_{\rm rec}=R^3/\chi_R$，见[最优线性估计和自适应下界](sparse-lattice-reconstruction.md)。设 $p_*=\liminf[-\log G(ne_1)]/\log n$。则
$$
 \liminf_{R\to\infty}\frac{\log N_{\rm det}}{\log R}=p_* .
$$
事实上 $p_*\le3/2$，由轴向上盖和 MMS 得 $\limsup\log\mathcal B_R/\log R\le 3-2p_*$；沿轴点接近下指数之列，在半径固定小分数的厚壳用 $G(x)\ge G(|x|_1 e_1)$ 得反向。等号端点用 $\mathcal B_R\ge1$。

令 $e_R=(N_{\rm det}/N_{\rm rec})^2\asymp(\chi_R/R^{3/2})^2/\mathcal B_R$。采用源流单元的原格平面删键比较 $G(ne_1)\asymp\chi_n/n^3$，有
$$
 \log\frac{\mathcal B_{2R}}{\mathcal B_R}\asymp e_R .
$$
这是因为整个倍径壳内 $G(x)\asymp\chi_R/R^3$，且泡图的倍径比有界。固定倍半径内 $e$ 亦彼此可比。因此 $p_*=3/2$ 当且仅当对每个 $\epsilon>0$，$e_R>\epsilon$ 的半径集有零上对数密度：在二进半径求和即给 $\log\mathcal B_{2^j}+O(1)$，再除以 $j$。等价地，在某个对数密度一的半径集上 $N_{\rm det}/N_{\rm rec}\to0$（对各阈值逐段对角选取）。在该集上可以选 $N_{\rm det}\ll p|\Lambda_R|\ll N_{\rm rec}$，将原自旋与独立符号区分到误判率趋零，同时这些稀疏符号只能解释原窗磁化的趋零方差比例。随机预算的后一结论可由二项计数集中后截断于 $o(N_{\rm rec})$ 的确定预算得到。若 $p_*<3/2$，两预算之比在一组正上对数密度的宽度上离开零。[平面删键的壳比较 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/2467757261e98671404edc2fefc2df05cc296e83/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

## 给定全部稀疏符号后的场律

(2) 还有反向熵界 $D(Q\Vert P)\le C v_R$。固定布局和揭开顺序，仍记 $m_x$ 为**按原模型**计算的条件均值，现在让既往符号在 $Q$ 下独立公平。有限能量给 $|m_x|\le1-c$，故公平符号相对于这个条件二元律的熵至多 $C m_x^2$。翻转所有既往符号使 $m_x$ 变号，所以它在 $Q$ 下均值零。只改变既往的第 $y$ 个符号，在其余既往符号已钉住的铁磁态中，$m_x$ 的变化量为两点条件协方差的二倍除以 $\sigma_y$ 的条件方差，故绝对值至多 $C G_{xy}$。独立坐标的方差不等式给 $E_Q m_x^2\le C\sum_{y<x,\,y\in A}G_{xy}^2$。与 (2) 同样求和即可。因此 $v_R$ 有界时原观测律与独立公平律的相互连续性也在序列意义下成立：若一方的事件概率趋零，则另一方的概率也趋零，由二元事件的相对熵下界即得。

对原态本身，有更强的不可预测结论。设 $\mathcal F_N$ 是至多 $N$ 个原自旋的读数，包括按历史选择的位置和独立随机种子；位置可以取在盒外。对任意固定有限个实光滑紧支磁窗 $\mathbf X_R$ 和任一 Lipschitz 函数 $F$，
$$
 \operatorname{Var}_P E_P[F(\mathbf X_R)\mid\mathcal F_N]
       \le C_{\mathbf f}\operatorname{Lip}(F)^2\, N/N_{\rm rec}.       \tag{4}
$$
给定历史后，对新查自旋取正、负的两种条件态作单调耦合。$F$ 的均值差由各测试的绝对权乘上逐站自旋差的期望上盖。单站均值差是钉住历史后该站与新查自旋的二点协方差的二倍除以新自旋的条件方差，至多 $C G_{xy}$。均匀地对新位置 $y$，$\sum_x|f(x/R)|G_{xy}\le C_f\chi_R$；窗旁直接用盒和，远处用轴壳比较。因此这一步的均值鞅增量平方期望至多 $C\operatorname{Lip}(F)^2 b_R^2\chi_R^2$。对历史取期望并求和证毕。若 $N=o(N_{\rm rec})$，给定整个记录的有限维磁窗条件律与无条件律的有界 Lipschitz 距离趋零于概率：先在固定大紧集取有限函数网，再用无条件紧性控制平均条件尾部。用一致高阶矩界截断，也得到每个固定混合矩的条件估计依 $L^1$ 回到它的真实值。随机独立二项预算可在一个确定的次临界预算处截断。

故在上节两道门槛分离的半径集上，全部稀疏数据可把原模型与独立自旋区分到趋零误判率，而同一份数据与每个固定宏观场读数仍渐近独立。在 (1) 的中间情形 $v_R\to v$ 且 $p\chi_R\to0$，此结论同样适用于完整似然的任意有界函数；最优检验的确切极限见[累积弱自旋对的似然](sparse-spin-likelihood.md)。
