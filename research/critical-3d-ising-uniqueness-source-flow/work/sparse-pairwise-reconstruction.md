# 用原二点重建整份稀疏自旋记录

任取有限零场自由铁磁 Ising 图及不同观测站 $I$。记 $P_I$ 为真实边缘分布，$U_I$ 为独立公平符号。仅从原二点 $g_{ij}=E\sigma_i\sigma_j$ 建立同一符号空间上的正规化成对律
$$
 Q_I(s)=\frac{2^{-|I|}}{Z_I}\prod_{i<j\in I}(1+g_{ij}s_i s_j),\qquad
 \iota(g)=\tfrac12[(1+g)\log(1+g)+(1-g)\log(1-g)].
$$
$Q_I$ 的成对耦合是 $\operatorname{arctanh}g_{ij}$。以自然对数计熵，有两个有限图界
$$
 \begin{split}
 0&\le \sum_{i<j\in I}\iota(g_{ij})-D(P_I\Vert U_I)\le\log Z_I,\\
 0&\le D(P_I\Vert Q_I)\le\log Z_I
       \le\sum_{C\text{ 简单圈于 }I}\prod_{ij\in C}g_{ij}.             \tag{1}
 \end{split}
$$
各无向简单圈只数一次，最短长度为三。尤其它允许读数相对于公平符号的熵任意大；整份原读数到成对律的误差由圈权单独计价。固定有限个站时传自由容器极限，适用于原临界无限自由态。

## 两自旋的信息与环境钉扎

先在任意外场、任意预先钉住的自旋值下考察两个未钉站 $i,j$。其两点边缘写作常数乘 $\exp(Jst+as+bt)$，其中 $J\ge0$ 由 FKG。只在这两站加反向外场 $-a,-b$ 后，两边的偏场恰被消去，耦合 $J$ 不变，协方差变为 $\tanh J$。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)允许任意混合正负背景与无限钉场，给出 $\tanh J\le g_{ij}$，其中右端总是原自由零场图的二点。

对任意严格正的二元联合表 $p_{st}$，记其互信息为 $\mathsf I$。保持两个边际固定，使优势比从一连续变到给定的 $e^{4J}=p_{++}p_{--}/(p_{+-}p_{-+})$。以 $v=p_{++}$ 作坐标，四格对 $v$ 的导数为 $(1,-1,-1,1)$；$m=E st$ 的导数为 $4$，$4\,dJ/dv=\sum_{st}1/p_{st}$，又 $d\mathsf I/dv=4J$。因此
$$
       \frac{d\mathsf I}{dJ}=J\frac{dm}{dJ},\qquad
       \frac{dm}{dJ}=\frac{16}{\sum_{st}1/p_{st}}\le\operatorname{sech}^2 J .
$$
最后一界取 $u=\sqrt{p_{++}p_{--}}, w=\sqrt{p_{+-}p_{-+}}$：$u+w\le1/2$，$u/w=e^{2J}$，故 $\sum1/p_{st}\ge2(1/u+1/w)\ge16\cosh^2J$。从独立表积分（或由连续性处理零概率端点）得到对每份预钉记录
$$
   \mathsf I(\sigma_i;\sigma_j\mid\text{该记录})
     \le \iota(\tanh J)\le \iota(g_{ij}).                                    \tag{2}
$$
此处 $\int_0^J u\operatorname{sech}^2u\,du=J\tanh J-\log\cosh J$。

由条件互信息的链式法则，对不交站集 $A,B$ 即使已有其它外场或固定钉值，也有 $\mathsf I(\sigma_A;\sigma_B)\le\sum_{i\in A,j\in B}\iota(g_{ij})$。依次在两个向量里展开，每项对更早的钉值平均，(2) 对这些钉值逐一成立。在原零场将 $D(P_I\Vert U_I)=\sum_i\mathsf I(\sigma_i;\sigma_{<i})$ 也逐对展开，即得 $D(P_I\Vert U_I)\le\sum \iota(g_{ij})$。另一方面，因每对符号的积为 $\pm1$ 且均值恰为 $g_{ij}$，精确换测度给
$$
 D(P_I\Vert Q_I)=D(P_I\Vert U_I)-\sum_{i<j}\iota(g_{ij})+\log Z_I .
$$
这证明 (1) 的熵部分。对 $Z_I$ 的正展开只保留每站次数皆偶的简单边集。每个这种边集可拆成边不交的简单圈。将各边集任选一种拆法，取消圈之间的边不交限制，用 $\prod_C(1+w_C)\le\exp(\sum_Cw_C)$ 给最后一界。

## 次磁源预算的熵与整份原记录

在边长与 $R$ 同阶的原格立方 $D$（$M$ 站）均匀不放回抽 $n\ge2$ 站。置 $\theta=n/M$，$b=\theta\chi_R$，$a=n/\sqrt{M/B_R}$，其中 $B_R=\sum_{|z|_\infty\le R}G(z)^2$。令 $A$ 为整盒的零对角磁二点矩阵。其谱半径至多为最大行和 $C\chi_R$，$\operatorname{tr}A^2\asymp MB_R$；此处 $B_R\to\infty$。[整盒平方质量与临界泡增长](sparse-spin-likelihood.md) 任一 $k$ 枚不同站全被抽到的概率是 $(n)_k/(M)_k\le\theta^k$。对 (1) 逐圈平均，用 $2k$ 个起点和方向的表示，取消互异限制后的正闭行迹给
$$
 E_I\log Z_I\le\sum_{k\ge3}\frac{\theta^k}{2k}\operatorname{tr} A^k
       \le C \theta^2\operatorname{tr} A^2\,b\le C a^2 b              \tag{3}
$$
于 $b$ 足够小。虽 $A$ 可有负特征值，按绝对谱幂有 $\operatorname{tr}A^k\le\|A\|^{k-2}\operatorname{tr}A^2$。所以每条 $b\to0$ 的真实尺度列，不论其 $a$ 有无界，整份观测相对于独立符号的平均熵满足
$$
 E_I D(P_I\Vert U_I)
    =\big[1+O(b+B_R^{-1})\big]
       \frac{(n)_2}{2(M)_2}\sum_{i<j\in D}G(i-j)^2.                  \tag{4}
$$
事实上 $\iota(g)=g^2/2+O(g^4)$ 在 $0\le g\le1$ 一致，$\sum_{z\ne0}G(z)^4<\infty$ 由三维红外点态上界。成对熵的平均剩余相对于其首项故为 $O(1/B_R)$，而 (3) 相对首项至多为 $O(b)$，因 $n\ge2$。含位置的联合熵正是该冻结熵平均。

写 $n_h=M/\chi_R$，$n_c=\sqrt{M/B_R}$。当 $\rho=n_c/n_h\to0$ 时，取 $n$ 为 $n_c\rho^{-1/4}$ 的整数近似，则 $a\to\infty$、$a^2b\to0$。由 (1)、(3) 与 Pinsker，$E_I d_{\rm TV}(P_I,Q_I)\to0$。同时[临界相关的稀疏检测阈值](sparse-correlation-detection.md)给 $E_I d_{\rm TV}(P_I,U_I)\to1$。两句均对依概率趋一的冻结位置成立。因此在可把真实态与独立符号几乎完全区分的同一份记录上，仅用原模型二点就能重建整份符号分布至消失的总变差。若 $P=\limsup\log\chi_R/\log R=3/2$，上述宽度可以占二幂宽度的密度一。

## 支撑宽度上的整段重建

若在某列实际宽度有对所有 $1\le r\le R$ 的界 $\chi_r/\chi_R\le C(r/R)^s$，其中某一固定 $s>1$，则 $b$ 足够小时可把 (3) 改为
$$
                        E_I D(P_I\Vert Q_I)\le C_s b^3 .             \tag{5}
$$
于是对于该列上**全部**预算 $n=o(n_h)$，真实冻点记录和成对律的总变差都趋零，纵使 $a^2b$ 很大。为证 (5)，恢复对角一得到正半定协方差矩阵 $G_D$，$\|G_D\|\le C\chi_R$。有 $\operatorname{tr}G_D^3\le C_s\chi_R^3$。具体地，把格立方等分为站胞，用 $M/\chi_R$ 乘胞二点得到 $H_R$。MMS 及所设历史比给 $H_R(x,y)\le C(|x-y|+R^{-1})^{-(3-s')}$（$s'=\min(s,3/2)>1$）；这连同站也成立。三个核的环积分是 $\operatorname{tr}G_D^3/\chi_R^3$，一致有界：两个点靠近只有一条奇性指数 $3-s'<3$ 的边，三点同时靠近需要 $3(3-s')<6$。该三点积分也由[森林积分判据](matched-covariance-test.md)直接验证。将 (3) 中每项的正闭行迹改用 $G_D$，其迹 $\operatorname{tr}G_D^k\le\|G_D\|^{k-3}\operatorname{tr}G_D^3$，求几何级数得 (5)。

这样的宽度无条件在原模型中占正下对数密度：对固定 $1<s<4/3$ 数 $\chi_{2^j}/2^{sj}$ 的前缀最大点，利用 $\chi_R\gtrsim R^{4/3}$ 及二倍增长一致有界，每个长前缀都含正比例记录；其固定倍率邻域继承同样的历史界。[记录计数与格胞估计](native-wick-record.md) 在[原轴上支撑指数 $P$ 的宽度](supporting-momentum-tangent.md)也成立，因为 $P\ge3/2$。式 (5) 提供低于磁源预算时整份二元取样律的重建。达到磁源预算或丢掉历史控制后，简单圈的贡献仍需另行估计；原模型完整场的跨尺度选择尚待证明。
