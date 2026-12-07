# 临界取样预算上的极限似然

在[均匀稀疏自旋实验](sparse-correlation-detection.md)中，把 $D_R$ 取为边长 $\lfloor R\rfloor$ 的立方，$M=|D_R|$、$B_R=\sum_{|x|_\infty\le R}G(x)^2$。设 $R$ 沿任何满足下式的实宽序列趋于无穷：
$$
 \frac{\chi_R}{\sqrt{MB_R}}\longrightarrow0,\qquad
 \frac{n}{\sqrt{M/B_R}}\longrightarrow a,\quad 0<a<\infty .
 \tag{1}
$$
记 $v=a^2/2$。给点图 $I$，写 $Q^I$ 为独立公平符号律、$P^I$ 为原临界边缘律。无需引入独立的场样本。在这张点图的符号上计算一个二次统计量
$$
 T_I(s)=\sum_{\{x,y\}\subset I}G(x-y)s_xs_y .
$$
以趋一的选点概率，下述极限成立（即各误差依选点概率趋零）：
$$
 \left\|\frac{dP^I}{dQ^I}-e^{T_I-v/2}\right\|_{L^2(Q^I)}\to0,
 \qquad
 d_{\rm TV}(P^I,Q^I)\longrightarrow
       2\Phi\!\left(\frac{a}{2\sqrt2}\right)-1 .                       \tag{2}
$$
在公平符号下 $T_I\Rightarrow N(0,v)$，在真实自旋下 $T_I\Rightarrow N(v,v)$。只比较 $T_I$ 与 $v/2$ 即达到极限最优的判别误差。还有 $\chi^2(P^I\Vert Q^I)\to e^v-1$ 和 $D_{\rm KL}(P^I\Vert Q^I)\to v/2$。条件 (1) 的第一项只用原二点核；当磁化率上增长指数为 $3/2$，它在上一稿选出的密度一的二幂尺度集上成立。

## 有限磁图上的小特征值极限

先给确定点表。以 $A_{ij}=G(x_i-x_j)$、$A_{ii}=0$ 组对称矩阵，$E=\sum_{i<j}A_{ij}^2$。若一列点表满足 $E\to v$ 和 $\|A\|_{\rm op}\to0$，则已有 (2) 的似然及统计量结论。证明只用铁磁 GKS、逐标记 Wick 上盖和符号对称。

设 $L=dP^I/dQ^I$、$T=T_I$，并设
$$
       D(s)=\prod_{i<j}(1+A_{ij}s_i s_j).
$$
对充分晚的点表各因子为正。$D$ 的各个 Walsh 系数均非负；在偶集合 $S$ 的系数中，包含 $S$ 上每种完全配对的乘积。$L$ 的该系数恰为 $E_P\prod_{i\in S}\sigma_{x_i}$，在零与所有配对的和之间。又由 GKS，它至少为每个单独的配对乘积。因此 $0\le\widehat L(S)\le\widehat D(S)$。$\max A_{ij}\to0$ 及 $E$ 有界给逐配置的一致展开
$$
   \log D(s)=T(s)-E/2+o(1).
$$

任意固定 $t\ge0$，独立符号的母函数满足
$$
 \prod_{i<j}\cosh(t A_{ij})\le E_Q e^{tT}
      \le\det(I_{\rm id}-t A)^{-1/2}
            =\exp(t^2 E/2+o(1)).
$$
下界由正系数乘积保留每边偶项。上界将独立符号各坐标的矩换作独立标准高斯矩，所有幂展开系数非负；有限维高斯积分在 $t\|A\|<1$ 成立，展开也可在 $|g_i|$ 上支配，因 $A$ 逐元非负且范数足够小。行列式展开用 $\operatorname{tr} A=0$、$\operatorname{tr} A^2=2E$，三阶以上迹的绝对值至多 $\|A\|^{j-2}\operatorname{tr}A^2$。下界同样趋于 $\exp(t^2v/2)$。$T$ 方差为 $E$，故紧；每个弱聚点的正实矩母函数由更高正实强度的一致可积性得到。Laplace 唯一性给 $N(0,v)$。特别有 $\|D\|_2^2\to e^v$。

再给 $\|L\|_2^2$ 的下盖。对每个固定 $k$，将标记数 $2k$ 上的 Walsh 质量相加。每个匹配 $\pi$ 记边权积为 $w_\pi$。对相同端集 $S$，
$$
 \widehat L(S)^2\ge \max_\pi w_\pi^2
 \ge \sum_\pi w_\pi^2-\sum_{\pi\ne\pi'}w_\pi w_{\pi'}.
$$
在全部端集上，前项之和趋于 $v^k/k!$，因为允许重复站时有序独立选边的权平方和恰为 $E^k$；两边共享顶点的总代价以 $C_k E^{k-1}\max_i\sum_j A_{ij}^2=o(1)$ 上盖。后项的每对不同匹配至少产生一个长度 $\ell\ge4$ 的交替环，取消端点互异限制后，对其标签求和得到 $\operatorname{tr} A^\ell\le2E\|A\|^{\ell-2}=o(1)$。其余有限个环均有界。对有限个 $k$ 先求和再让项数增长，得到 $\liminf\|L\|_2^2\ge e^v$。Walsh 系数逐项有序，遂有
$$
 \|D-L\|_2^2\le\|D\|_2^2-\|L\|_2^2\longrightarrow0 .
$$
联合 $T$ 的母函数收敛及 $\log D$ 的一致误差便得 (2)。在 $P^I$ 下用 $L$ 作换测度即给正态均值位移；总变差的显式常数是 $E|e^{Z-v/2}-1|/2$，$Z\sim N(0,v)$。前向熵用 $L^2$ 上盖给 $L\log L$ 的一致可积性。

## 在同一临界格上实现矩阵条件

写 $\theta=n/M$。临界 $B_R\to\infty$：折叠下界给 $\sum_{j\le J}2^{3j/2}G(2^j e_1)\ge cJ$，再用 Cauchy–Schwarz 及 MMS 对不交内环取下界，得 $B_{2^J}\gtrsim J$。[原格折叠式](magnetic-tail-equivalence.md) 另有 $\sum_{z\ne0}G(z)^4<\infty$ 来自三维红外点态上界。对每个固定 $\epsilon>0$，$\epsilon R\le |z|_\infty\le R$ 的平方质量至多 $C_\epsilon \chi_R^2/R^3=o(B_R)$，因为 MMS 给单腿上盖 $C_\epsilon\chi_R/R^3$。对 $|z|_\infty<\epsilon R$，盒与其平移的重叠体积至少 $M(1-C\epsilon)$。去掉对角的一项后得 $\sum_{x<y\in D_R}G(x-y)^2=(1+o(1))MB_R/2$，故 $E_{\rm pos} E\to a^2/2$。

沿用[四步迹的逐格计数](sparse-correlation-detection.md)，这次对两顶点项保留 $G^4$ 的可和性。得
$$
 \begin{split}
 \operatorname{Var}_{\rm pos} E &\le C[\theta^2 M+\theta^3 M B_R^2],\\
 E_{\rm pos}\operatorname{tr} A^4
 &\le C[\theta^2 M+\theta^3 M B_R^2
                +\theta^4 M B_R\chi_R^2]\longrightarrow0.
 \end{split}
$$
各项趋零分别用 $B_R\to\infty$、$\theta B_R=O(\sqrt{B_R/M})\to0$ 及 (1) 给的 $\theta\chi_R\to0$，而 $\theta^2 M B_R$ 有界。于是 $E\to v$、$\|A\|_{\rm op}^4\le\operatorname{tr}A^4\to0$ 均依选点概率成立。任意子列再取同时几乎处处收敛子列，应用确定点表结论，得到冻结点图的 (2)。

## 信息与宏观场分开

(1) 还给 $n/(M/\chi_R)\to0$。对任意固定 Schwartz 源 $h$，原临界态与按 $\exp X_{1/R}(h)$ 倾斜后的态，在全部 $n$ 枚读数上的总变差趋零，由[单自旋查询上界 (1)](spin-query-budget.md)得到。因此在任意 $X_{1/R}\Rightarrow X$ 的子列，用同一份真实自旋及独立选点时，
$$
               (X_{1/R},T_I)\ \Rightarrow\ (X,Z'),\qquad
         Z'\sim N(v,v),\qquad Z'\text{ 与 }X\text{ 独立}.
$$
确实，对 $T_I$ 的任何有界连续测试，插入固定磁源后的期望和零场期望差趋零；联合紧性、原场各剂量的统一指数矩和 Laplace 唯一性将这一恒等式传给每个联合聚点。故在这一取样预算，记录已以确定优势检出临界相关，但被检出的二次波动与整份标度极限独立。一般增长分支若 $\chi_R/\sqrt{M B_R}$ 保持正量，以上小特征值证明不再给同一个临界似然。
