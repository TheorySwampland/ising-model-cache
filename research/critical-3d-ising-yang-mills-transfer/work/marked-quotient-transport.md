# 完全未查的胞怎样把两岸端口接回原四点

在有限零场铁磁图上工作。整胞的内部奇偶和重数都留待取样，外部只读两份真实电流的总整数。这样可以在已经到达两岸的样本上估计一批胞的联合响应。[冻结偶键的原四源规范 (1)–(4)](connected-vertex-return.md#冻结奇偶后得到一份自由-ising-商图)

## 整块键尚未揭露时的原条件律

先固定四个原标签 $S=(a,b,c,e)$，从四源加同域真空律抽总流 $N$。奇偶计算用标签的模二边界，连通事件仍计四个形式标签。设未读键构成 $B=\bigsqcup_i B_i$，各 $B_i$ 顶点不交。先只用外键的总整数作报告 $\mathscr F$。记 $\pi$ 为外部正支撑造成的站点识别，$P=\partial S\mathbin\triangle\partial N_{\rm out}$ 为内键尚应补上的奇点，$P_i=P\cap V(B_i)$。在有正权的报告上，每枚 $P_i$ 均可由其胞内的边补足。将其余站视为 $B$ 的孤点不影响公式。对胞的选择可以使用外部的整数。准确的取样时机是从预定未读区开始，依已查报告选择下一枚要读的键或整块，到停时才保留所余的互不交胞。对每个保留胞，最终报告不可另含由其内键奇偶、重数或接通所挑出的信息。范围和停时先在有限图中确定。

设 $n$ 为内键总整数，$k_\pi(n)$ 计将外部分量识别以后的正支撑分量数，含孤点。将分色计数中与 $n$ 无关的因子并入归一，即有
$$
 \Pr(n\mid\mathscr F)=\frac{\mathbf1_{\partial n=P}}{Z_{\mathscr F}}\,
                    2^{k_\pi(n)}\prod_{j\in E(B)}\frac{(2J_j)^{n_j}}{n_j!}.
                                                                         \tag{1}
$$
因为四源全归第一色时，给定全部总整数后每个合法单位分色都等重，第二色遍历单位多图的圈空间。这里仅将已读外图收缩以计算 $k_\pi$；内部各物理站的奇偶 $P$ 仍按收缩前的站逐个满足。

在两份**自由胞图**自旋中写 $\eta_v=\sigma_v\tau_v$。对 $\pi$ 的每个块用一棵树施加 $\eta_u=\eta_v$，$\langle\cdot\rangle_{B,\pi}$ 表两份普通自旋条件于这些等号的期望。对于两枚物理站 $u,v$，(1) 给其终局同通率
$$
 p_{\mathscr F}(u,v)
 =\frac{\langle\sigma_P\eta_u\eta_v\rangle_{B,\pi}}
             {\langle\sigma_P\rangle_{B,\pi}}
 \ \ge\ \langle\eta_u\eta_v\rangle_{B,\pi}.                           \tag{2}
$$
先不加 $\pi$。在 $P,0$ 的自由双电流每个终局分量上赋独立公平符号，任取一列测点 $L$，符号积的均值为 $G_B(P\triangle L)G_B(L)/G_B(P)$，由将 $L$ 换源所得。这正是 $\sigma_P$ 插入下两份自由自旋的 $\eta_L$ 矩。有限符号组的全部矩确定其分布。现在要求符号在各 $\pi$ 块内相同，对原格图带来的权因子是 $2^{k_\pi(n)-k(n)}$；给定此事以后，各终局商分量的符号仍独立公平。于是 (1) 的二点同通恰为 (2) 的比值，分母在实际外报告上为正。

(2) 的不等式用在**没有插入** $\sigma_P$ 的铁磁自旋律上。将每个等号先写成耦合 $t\sigma_u\sigma_v\tau_u\tau_v$，再令 $t\to\infty$。对任意非负多体 Ising 耦合，任意两个自旋单项式的协方差非负。具体可将协方差写成两个独立副本上两项差的乘积的半期望；对每个自旋用两副本之和、差展开。耦合指数的和及单项式的差各有非负展开系数，单站先验下和差变量的任何混合矩均为零或非负。此为所用的 GKS 第二不等式。取单项式 $\sigma_P$ 和 $\eta_u\eta_v$ 即证；同一不等式还保证加强任一正的等号耦合只会增加普通 $\eta$ 二点。

## 多枚未读胞共用两岸的端口

若外图已将四标接在一起，条件成功率为一。若外图的两枚不同分量 $\mathcal A,\mathcal D$ 各带两标，选每胞已真实到达的两组端口 $U_i\subseteq\mathcal A\cap V(B_i)$、$W_i\subseteq\mathcal D\cap V(B_i)$。这些选择均在 $\mathscr F$ 后、抽胞内电流前完成。对只在 $B_i$ 内取的两层自由自旋，让 $\eta$ 在 $U_i$ 内恒定、在 $W_i$ 内亦恒定。两组恒定符号的二点记为 $c_i$，有一侧空时取零。以 $p_{\mathscr F}$ 记同一外报告的终局四标全通率，则有
$$
 p_{\mathscr F}\ \ge\
    \tanh\left(\sum_i\operatorname{arctanh}c_i\right)
              \qquad\text{于上述两岸各带二标的报告}.                    \tag{3}
$$
在 (2) 降掉 $P$ 后，去除外图的其它符号识别，只留下各 $U_i$ 共用一枚岸符号 $s_1$、各 $W_i$ 共用 $s_2$。这一步以多体 GKS 保持下盖。给定 $s_1,s_2$ 后各胞的自旋配分分别相乘。一胞同时翻转两岸符号可用翻转该胞第一层全部自旋实现，故其依赖 $s_1,s_2$ 的权正比于 $1+c_i s_1s_2$。乘积的二点就是 (3)。这允许同一批端口出现在许多胞内且外界已有其它站相互识别，无须令各胞的最终接通事件独立。

若用同一非负体窗 $f$，按 $\prod_{a\in S}f_a\,G_H(S)/\langle M_f^4\rangle$ 抽四标再作上述试验，四点换源给 $E\,p_{\mathscr F}=d/[2(3-d)]$，其中 $d=-\kappa_4(M_f)/\langle M_f^2\rangle^2$。在这一普通外报告律上，可将已全通的指示与 (3) 在两岸报告上的下盖相加取期望，其余标签分布给零。也可用[同窗原两源的配对倾斜 (3)](connected-vertex-return.md#冻结奇偶后得到一份自由-ising-商图)；未经说明不可把罕见外报告换成按端口数偏置的取样。

## 一胞中只用自由平方二点的多端口估计

略去胞指标。所有自旋矩 $G_B(L)$ 均在未读胞本身的自由边图中求取。对非空的两组异站 $U,W$，先给两辅助公平自旋分别以有限非负耦合接各自的 $\eta_z$，记耦合双曲正切为 $t_z\in[0,1]$。以 $t^L=\prod_{z\in L}t_z$ 记权。辅助两岸的二点为
$$
 c(t)=
 \frac{\displaystyle\sum_{\substack{L\subseteq U\cup W\\
             |L\cap U|,\ |L\cap W|\ {\rm odd}}} t^L G_B(L)^2}
      {\displaystyle\sum_{\substack{L\subseteq U\cup W\\
             |L\cap U|,\ |L\cap W|\ {\rm even}}}t^L G_B(L)^2}
 \ \le\ c_i .                                                         \tag{4}
$$
将每条三自旋因子写为 $1+t_z s_j\eta_z$ 后，两枚辅助符号积分给正是这两个奇偶和。把耦合增至无穷即接成 (3) 中的两岸，多体 GKS 给末项。

写 $H_{uv}=G_B(u,v)^2$，给 $U,W$ 上各选非零非负权 $\alpha,\gamma$。置
$$
 S_U(\alpha)=\|\alpha\|_\infty^2+
             \sum_{\substack{u,u'\in U\\u\ne u'}}\alpha_u\alpha_{u'}H_{uu'},
 \qquad
 S_W(\gamma)=\|\gamma\|_\infty^2+
             \sum_{\substack{v,v'\in W\\v\ne v'}}\gamma_v\gamma_{v'}H_{vv'} .
$$
则存在绝对常数 $c>0$ 使
$$
 c_i\ \ge\ c\min\left\{1,\
       \frac{\displaystyle\sum_{u\in U,v\in W}\alpha_u\gamma_v H_{uv}}
            {\sqrt{S_U(\alpha)S_W(\gamma)}}\right\}.                   \tag{5}
$$
两边自费用均只收一次最大站权平方，余下求和没有同站对角。因此可以令许多胞内弱相关的端口共同出力。每个胞的权向量均可在外报告上分别优化。

为证，取对角为零的对称矩阵 $C_{uv}=\sqrt{t_ut_v}\,G_B(u,v)$ 于 $u\ne v$。令 $\|C\|<1$。零场 Ising 的 Wick 配对上盖使 (4) 分母至多
$$
 \exp\!\left(\sum_{j\ge1}\frac{\operatorname{tr} C^{2j}}{2j}\right)
                =\det(I-C^2)^{-1/2}.
$$
确实，同一站集的两份完全匹配叠在一起分成顶点不交的交替偶圈。双边圈计一次，由 $\operatorname{tr} C^2/2$ 覆盖。长 $2j$ 的简单圈有两种匹配颜色，两个方向和 $2j$ 个起点在迹中出现，故 $\operatorname{tr} C^{2j}/(2j)$ 足以覆盖。放宽不同圈不得共站、容许重复的闭走后，指数展开给上述上盖。分子只留 $u,v$ 各一站，即至少为 $\sum_{u,v}t_u t_v H_{uv}$，求和分别在 $U,W$。

先取 $t_u=\alpha_u/(4\sqrt{S_U})$、$t_v=\gamma_v/(4\sqrt{S_W})$。各自岸内的平方迹费用不超过 $1/16$，所有 $t_z\le1/4$。若跨岸和大于 $1/16$，将全部 $t_z$ 等比缩小，直至跨岸和等于 $1/16$。如此 $\operatorname{tr}C^2\le1/4$，其余各迹的几何和使分母有绝对常数上盖，分子保有 (5) 所列量的固定份额。整条论证使用胞内真实自由磁核。在有自由面的实体块，不能把它直接换成较大的全格二点。
