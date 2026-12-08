# 成对稀疏重建的临界预算与比相对熵

沿任一实际方差归一的场收敛列，设极限在有界立方 $Q$ 内无白接触，二点为规则核 $K_Q$。不要求原宽有幂律历史。沿用[成对稀疏实验](gaussian-sparse-pair-limit.md)：$N_R=R^3b(1/R)$，在 $M\sim R^3|Q|$ 个站中均匀不放回取 $n\sim\lambda |Q|N_R^2$ 个，$0<\lambda<\infty$。$P_I$ 是原磁态，$Q_I$ 是用原二点 $g_{ij}$ 作 $\tanh J_{ij}=g_{ij}$ 的正规化成对律。记 $\iota(t)=[(1+t)\log(1+t)+(1-t)\log(1-t)]/2$。则对冻结的均匀位置，依选点概率有
$$
 \frac{1}{n}D(P_I\Vert Q_I)\ \longrightarrow \mathcal F_\lambda=\frac1{|Q|}
  \sup_{m:Q\to[-1,1]}\left\{
       \frac\lambda2\langle m,K_Qm\rangle-\int_Q\iota(m(x))\,dx\right\}.
                                                                        \tag{1}
$$
期望也趋同一值。临界数 $\lambda_c=\|K_Q\|^{-1}$，零算子约定为无穷。若 $\lambda>\lambda_c$，则 $\mathcal F_\lambda>0$ 且 $d_{\rm TV}(P_I,Q_I)\to1$。若 $\lambda=\lambda_c<\infty$，(1) 的极限为零，但对任意 $\eta>0$ 有 $\Pr_I(d_{\rm TV}(P_I,Q_I)\ge1/3-\eta)\to1$。若 $\lambda<\lambda_c$，比相对熵为零。此前支撑宽度的[次临界高斯成对极限](gaussian-sparse-pair-limit.md)另给有限总熵上盖；固定正的次临界 $\lambda$ 本身没有给整份记录的总变差趋零。

## 仅用二点的变分极限

$K_R=N_R^2g_{ij}$ 表示站胞核（同站取相应二点一）。在 $Q^2$ 上 $K_R\to K_Q$ 强于 $L^1$：避开对角用分离点一致收敛；全二点测度由场子列收敛，碰撞管的上极限质量随管宽趋零，因为极限无对角质量，边界胞可用固定光滑窗逼近。故无需泡积分控制。非负核 $K_Q$ 给紧算子，删小距管用局部可积平移不变核的行积分，再以有界远距核作逼近即可。以下 $B$ 取原二点核在互相分离的小盒对上的下确界减小量、截在零，相邻盒取零的对称块阶梯下近似。它最终逐点小于 $K_R$，并可使 $\|K_Q-B\|_1$ 与算子范数差趋零，见前稿。

令 $Z_I$ 为 $E_U\prod_{i<j}(1+g_{ij}s_is_j)$，$U$ 是公平独立律。把 $g_{ij}$ 换成 $B(x_i,x_j)/N_R^2$ 的配分因子记为 $Z_I^B$。对不同站 $g_{ij}\le g_*<1$ 一致：有限度有限耦合的单站条件分布对两号有共同正下界。因对每组符号对数因子关于边权在此区间一致 Lipschitz，
$$
 E_I\frac{|\log Z_I-\log Z_I^B|}{n}
 \le C\,\frac{n}{|Q|^2N_R^2}\|K_R-B\|_{L^1(Q^2)} .
$$
格胞取整有趋零的误差，可将 $B$ 用站胞阶梯版本，上盖差同样趋零。不包括同站的积分只使右侧增大。

固定块核时按各块的平均符号 $m_a$ 分组。含 $n_a$ 个抽中站的块在公平律下取此磁化的概率介于 $(n_a+1)^{-1}e^{-n_a\iota(m_a)}$ 与 $e^{-n_a\iota(m_a)}$ 间，来自二项系数的类型计数。可能类型总数至多 $(n+1)^{\#\text{块}}$。各块抽中数量满足 $n_a/n\to |Q_a|/|Q|$（依概率），使各块可取的 $m_a$ 稠密。$B$ 有界，逐边 $\log(1+B s_i s_j/N_R^2)=B s_i s_j/N_R^2+O_B(N_R^{-4})$，平方余项和及去重自项均为 $O_B(1)$。故 $n^{-1}\log Z_I^B$ 趋于 (1) 右侧以 $B$ 替 $K_Q$ 的变分值，且其有界性给期望收敛。对块核只在块磁化上取上确界即足够，因为能量只看块平均，熵的代价在块常值时最小。任意 $|m|\le1$ 的能量误差至多 $\lambda\|K_Q-B\|_1/(2|Q|)$，故取细块极限给 $n^{-1}\log Z_I\to\mathcal F_\lambda$，在选点的 $L^1$ 下也成立。

由[条件互信息界及精确熵换算](sparse-pairwise-reconstruction.md)，$0\le\log Z_I-D(P_I\Vert Q_I)\le\sum_{i<j\in I}\iota(g_{ij})$。该和的期望为 $o(n)$：$\iota(g)\le Cg^2$，而整盒的行平方和 $B_{CR}=o(\chi_R)$，因二点远处趋零、$\chi_R\to\infty$ 与固定倍径行和相比。再用 $n/M=O(1/\chi_R)$。遂得 (1)。因 $\iota(m)\ge m^2/2$，$\lambda\|K_Q\|\le1$ 时极大值为零；严格超临界时，可选有界非负测试 $v$ 的 Rayleigh 商大于 $1/\lambda$（核非负，先取绝对值、再截断）。取 $m=\epsilon v$，小剂量展开 $\iota(m)=m^2/2+O(m^4)$ 即给正值。

## 超临界与临界记录的可分性

取 $T_I=\sum_{i<j\in I}g_{ij}s_i s_j$。在原态下含位置的期望为 $E_I\sum_{i<j\in I}g_{ij}^2=o(n)$，总方差为 $O(\theta^2MB_{CR}(1+\theta\chi_{CR})^2)=o(n)$，其中 $\theta=n/M$。这一实际二次型的方差界来自[四点 Wick 上盖与四步迹的原站计数 (2)](sparse-correlation-detection.md)。故 $T_I/n\to0$ 依联合原态概率成立。逐符号有 $\log\prod_{i<j}(1+g_{ij}s_i s_j)\le T_I$。若 $\mathcal F_\lambda>0$，对普遍位置有 $\log Z_I\ge (3/4)n\mathcal F_\lambda$。取事件 $T_I\le n\mathcal F_\lambda/2$，原态冻结概率趋一，成对律冻结概率至多 $\exp(-n\mathcal F_\lambda/4)$，得所称总变差。这里“冻结概率趋一”均指依选点概率收敛。

在临界 $\lambda\|K_Q\|=1$，以 $f=1_Q$ 测量 $S_I(f)=\sqrt{|Q|/n}\sum_{i\in I}s_i$。对任意固定 $0<c<1$，用 $cB$ 作固定块下核，其成对模型为严格次临界；GKS 及前稿固定块高斯倾斜证明给冻结二矩的下极限至少为 $\langle f,(I-c\lambda K_Q)^{-1}f\rangle$（依概率，先令块细化）。该值随 $c\uparrow1$ 发散：紧的非零正核在谱顶有非负本征向量，与常数的内积严格正。故 $v_I=E_{Q_I}S_I(f)^2\to\infty$ 依选点概率。铁磁 Wick 界给 $E_{Q_I}S_I(f)^4\le3v_I^2$，对任意固定 $h>0$ 用 Paley–Zygmund，有 $Q_I(|S_I(f)|>h)\ge (1-h^2/v_I)_+^2/3$。而真实态冻结线性读数收敛到 $W(f)+\sqrt\lambda X(f)$；[有限总体两副本证明](native-wick-record.md)的线性部分在任意场收敛列适用，盒指标用其边界二点质量为零。因此取 $h$ 足够大、在连续点送格距极限，得临界处的正分离界。此步未确定临界点总变差的准确极限。成对重建的临界值以这枚实际切线的算子范数给出；原模型是否只选出一枚切线仍未决。
