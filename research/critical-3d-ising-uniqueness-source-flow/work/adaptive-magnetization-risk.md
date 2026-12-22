# 任意自适应查询后的磁化误差与磁源相对熵损失

固定原三维临界自由态 $P$，取非零实 Schwartz 磁源 $f$，记 $U=X_R(f)$、$A_R=R^3/\chi_R$。用单自旋查询估计**同一份构形的** $U$。位置可在全格中自适应选择，可以随机化和依此前读数停机；查询次数只要求在零场下期望至多 $n$。令 $T$ 为带随机种子的查询记录。存在 $c_f>0$，使所有充分大的实半径、$0\le n\le c_fR^3$ 都有
$$
 \inf_{T,\widehat U(T)} E_P(\widehat U-U)^2
                       \asymp_f (1+n/A_R)^{-1}.                       \tag{1}
$$
更强地，每个估计量都有至少 $c'_f$ 的概率误差大于 $c'_f(1+n/A_R)^{-1/2}$。因此各固定 $p>0$ 的最优 $L^p$ 误差都与 $(1+n/A_R)^{-1/2}$ 同阶。可取锐盒指标作 $f$。对固定非零实剂量 $h$ 及 $dQ=e^{hU}dP/E_Pe^{hU}$，同一范围还有
$$
 \begin{split}
 \inf_T [D(P\Vert Q)-D(P^T\Vert Q^T)]&\asymp_{f,h} (1+n/A_R)^{-1},\\
 \inf_T [D(Q\Vert P)-D(Q^T\Vert P^T)]&\asymp_{f,h} (1+n/A_R)^{-1}.
 \end{split}                                                          \tag{2}
$$
此前已经知道 $O(A_R)$ 个读数能区分这两态、$n/A_R\to\infty$ 个可恢复完整相对熵。这里给出适用于所有自适应规则的剩余损失下界。在任何固定倍预算上都须留下正量磁源信息。[原单自旋预算及熵上界](spin-query-budget.md)

## 把各盒外的整份自旋也交给估计量

在 $f$ 符号固定且 $|f|\ge a_f>0$ 的一个物理立方内，放入 $\asymp(R/r)^3$ 个边长 $\asymp r$ 的互不相邻格立方 $D_i$，其中 $r_0\le r\le c_0 R$。令 $\mathscr E$ 为其并集以外的全部原自旋。给定这些自旋，盒内相互独立。记 $Y_i$ 为 $U$ 在 $D_i$ 内的部分。有
$$
   E_P\operatorname{Var}(U\mid\mathscr E)
        =\sum_i E_P\operatorname{Var}(Y_i\mid\mathscr E)
                        \ \ge c b_R^2 R^3\chi_r.                      \tag{3}
$$
这里采用相邻单元已给出证明的[原格核心条件方差 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/dd324ed78275a27427d766d0cf588f50752a51c3/research/critical-3d-ising-uniqueness-scale-path/work/block-fourier.md)，其六面反射屏蔽输入保留原证明地位。具体地，对盒中心边长 $r/K$ 的小立方，总磁化的条件均值方差至多 $C(r/K)^6\chi_r/r^3$，零场总方差至少 $c(r/K)^3\chi_{r/K}$。滑动比使前者至多为后者的 $C/K$ 倍。固定大 $K$，用条件铁磁 FKG 及盒中磁权的同号下界，得到每盒 $E\operatorname{Var}(Y_i\mid\mathscr E)\ge c_f b_R^2 r^3\chi_r$。实际外部自旋只以最近边界决定盒内核。

现在允许从这份额外信息开始继续查询。每次给定全过程历史，再查一个尚未知的 $\sigma_x$，其平均条件方差降幅恰为
$$
    \frac{\operatorname{Cov}(U,\sigma_x\mid\text{历史})^2}
         {\operatorname{Var}(\sigma_x\mid\text{历史})}.
$$
这是二值变量的一维回归恒等式。每个确定历史及随机种子都只固定已经出现的自旋，因而各剩余盒仍独立，所选站只可能从其所在盒收费用。分母有六邻边有限能量给出的统一正下界；条件于具体边界及此前钉点的盒协方差，逐站由 Ding–Song–Sun 的任意外场界及零场 GKS 增域比较给 $G_c$ 作上界。因此分子平方根至多为 $C_f b_R\chi_r$，只需求该盒内的一行二点。查已知站的费用为零。对于随机停止步，先在第 $k$ 步截断，对第 $j$ 次费用乘以可在此前判定的继续指示，再对 $j$ 求和；费用上界只乘零场下查询次数的期望。令 $k$ 趋于无穷，用条件均值的 $L^2$ 鞅收敛即可。于是若 $T'=T\vee\mathscr E$（合并随机种子），不论规则，有
$$
     E_P\operatorname{Var}(U\mid T')
       \ge b_R^2\{cR^3\chi_r-C n\chi_r^2\}.                          \tag{4}
$$
实际规则可以忽略预先给出的外部自旋；故对其原记录 $T$ 的下界同样成立。[任意外场下的协方差上盖](https://arxiv.org/abs/2107.09243)

取最大的允许二幂 $r\le c_0R$ 使 $n\chi_r\le cR^3/(2C)$，其中 $c,C$ 为 (4) 的常数。取 $c_f$ 充分小保证起始尺度 $r_0$ 总可用。若到达最大格宽则 $\chi_r\asymp\chi_R$；否则由 $\chi_{2r}\le C'\chi_r$ 得 $\chi_r\asymp R^3/n$。两种情形均有
$$
  \kappa=b_R^2R^3\chi_r\asymp(1+n/A_R)^{-1},\qquad
                E_P\operatorname{Var}(U\mid T')\ge c\kappa.           \tag{5}
$$
给定任一具体 $T'$，$Z=U-E_P(U\mid T')$ 还满足 $E_P(e^{tZ}\mid T')\le e^{C\kappa t^2/2}$。沿附加实源 $tU$ 积分方差，此时每盒的逐点协方差上盖在任何已固定自旋及剂量下仍有效，总方差至多 $C b_R^2(R/r)^3r^3\chi_r$。由此每份条件方差至多 $C\kappa$，而至少固定概率的历史有条件方差 $\ge c_1\kappa$，称为好历史。

按给定 $T'$ 的条件律独立抽两份 $U,U'$，则无条件 $E(U-U')^2\ge c\kappa$、$E(U-U')^4\le C\kappa^2$。Paley–Zygmund 给 $|U-U'|\ge c\sqrt\kappa$ 的概率有正下界。两份都使用同一个估计值，至少一份在此事件上误差大于 $c\sqrt\kappa/3$。这证明 (1) 及其概率下界。反向，对 $n\le A_R$ 直接用零估计及原场统一磁矩界；对 $n>A_R$，按 $|f(x/R)|$ 比例独立有放回抽 $n$ 站，将带号读数均值乘 $b_R\sum_x|f(x/R)|\asymp_f\sqrt{A_R}$。给定自旋时无偏且误差次高斯参数至多 $C_f A_R/n$。这一个规则同时达到所有所述误差阶。

## 有限剂量下完整磁源信息的代价

给定好历史，把 $Z$ 的条件律写作 $L$，令 $L_t$ 为 $e^{tZ}$ 倾斜。对 $|t|\le|h|$ 一致有 $\operatorname{Var}_{L_t}Z\ge c_{f,h}\kappa$。为证明，取两个独立 $L$ 副本。由中心次高斯界，取一个充分大的固定 $K$ 后，在两者都满足 $|Z|,|Z'|\le K\sqrt\kappa$ 时，$E[(Z-Z')^2;\text{此事件}]\ge c_1\kappa$，因为去掉的尾二阶成本可任意小于 $c_1\kappa$。在这个区间两份倾斜密度都至少 $e^{-|h|K\sqrt\kappa-C h^2\kappa/2}\ge c_{f,h}$。两独立副本方差公式即证下界。对数配分函数的二阶导数是此方差，故 $L$ 和 $L_h$ 的两个方向条件相对熵都至少为 $c_{f,h}\kappa$。

给定 $T'$ 时，$Q$ 关于 $P$ 的条件密度就是 $e^{hZ}/E_L e^{hZ}$，所以这些亦是完整自旋的条件相对熵。好历史在 $P$ 下概率有正下界，在 $Q$ 下也如此，因为 $E_Q[(dP/dQ)^2]=E_Pe^{hU}E_Pe^{-hU}\le C_{f,h}$。对两个方向分别用相对熵链式法则，$T'$ 后的损失均至少 $c_{f,h}\kappa$，改回信息较少的 $T$ 仍然成立。上界对少数查询用原两态完整相对熵的固定上界；对许多查询，用上节同一带号抽样均值和[两方向的恢复估计 (3)](spin-query-budget.md)，损失均至多 $h^2(b_R\sum|f(x/R)|)^2/(2n)$。这就得到 (2)。所有推导都用实际临界磁化率和同一原微观样本；两个晚尺度的磁化边缘分布是否接近仍是选择问题。
