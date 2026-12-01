# 恢复真实孔的边界键时，哪一项四阶磁响应必须累积

设精确 $\beta_c$ 的三维最近邻零场原模型满足 $G(ne_1)=n^{-p}\ell(n)$，$1<p<3/2$，且所有原磁化切向均高斯。沿稀有四端分量的记录，穿孔把固定正软源的磁响应转移到高动量。把该分量与补集之间的键逐一按原耦合接回，则在**任意恢复次序**上都必须积累有确定总符号的原四阶响应。四个槽中两个是刚接回的边界键两端，另两个是同一枚真实线性磁探针。每个步骤都测量零场、单一逆温 $\beta_c$ 的真实子图。探针的全部单自旋响应在各步预先固定为同一份穿孔软磁势。这使接触孔一端的两种 Wick 交叉配对逐键严格为零。

按每步真实方差把探针归一到一，所需的正四阶份额之和仍至少为 $c\log(1/\delta_R)$。在同一批边和同一批实际 Gibbs 态上，未经改形的固定软源之平方对边界键的能量协方差全部非负，其和在单孔试验中依概率趋零。这里的孔、成功概率和动量带直接取自[真实单个四端孔的软磁势](high-momentum-hole-response.md)和[加宽或联合删除的原磁孔](independent-magnetic-hole-response.md)。

## 固定穿孔磁势，逐步恢复边界

先取有限自由图 $H$，令 $K$ 为给定的孔，$D=H-K$。保留全部顶点，在起始图 $J_0=H|_K\sqcup D$ 中保留孔内边和补集内边。枚举实际跨界键 $e_j=\{u_j,v_j\}$，其中 $u_j\in K$、$v_j\notin K$，令 $J_j=J_{j-1}+e_j$，每条保留键的耦合均为 $\beta_c$。记 $h=q(R)$、$t=\tanh\beta_c$、$X_a=h^{-1/2}\sum_y a_y\sigma_y$，软源取上述两稿中固定的非负低通 $b_y=R^{-3}f(y/R)$。设

$$
  F=X_b,\qquad Y_0=X_{b{\bf1}_D},\qquad
  w_x=\langle\sigma_xY_0\rangle_{J_0}
      =h^{-1/2}\sum_{y\in D}G_D(x,y)b_y,\qquad w|_K=0 .
$$

对有限线性磁探针 $V=\sum_x v_x\sigma_x$，定义同一个线性泛函 $L(V)=\sum_x v_xw_x$。在 $J_j$ 的单自旋闭线性张成中取其 Riesz 代表 $Y_j$，置 $E_j=\langle Y_j^2\rangle_{J_j}=L(Y_j)$。具体地，有限图上 $Y_j$ 的格点系数就是 $G_{J_j}^{-1}w$。于是对所有 $x$ 及 $j$ 都有 $\langle\sigma_xY_j\rangle_{J_j}=w_x$。原输入 $F$ 在看见孔之前就已选定，$Y_j$ 可随所抽的孔和恢复次序改变。

记 $B_j=\sigma_{u_j}\sigma_{v_j}$、$g_j=\langle B_j\rangle_{J_j}$、$\alpha_j=t/(1-tg_j)$。用恢复完成该键后的 $J_j$ 来计算

$$
  d_j=-\kappa_{4,J_j}(Y_j,Y_j,\sigma_{u_j},\sigma_{v_j}).
$$

每一根边上有准确的带号等式

$$
 E_j-E_{j-1}+\langle(Y_j-Y_{j-1})^2\rangle_{J_{j-1}}
                    =\alpha_j d_j .                                  \tag{1}
$$

证明只需去掉这一根键。两个真实零场律的密度之比为 $d\mu_{j-1}/d\mu_j=(1-tB_j)/(1-tg_j)$。因此

$$
 \langle Y_j^2\rangle_{J_{j-1}}-\langle Y_j^2\rangle_{J_j}
      =-\alpha_j\operatorname{Cov}_{J_j}(Y_j^2,B_j)=\alpha_jd_j .
$$

末式用 $\langle Y_j\sigma_{u_j}\rangle_{J_j}=w_{u_j}=0$。由代表性，$\langle Y_{j-1}Y_j\rangle_{J_{j-1}}=L(Y_j)=E_j$。展开左边的平方即得 (1)。若在恒等式里取恢复前的最优探针，该图的二点交叉项通常会进入恢复后的一侧。此处 (1) 同时保留改变磁探针的非负代价。[有限图的一键重加权](deletion-bond-response.md#无符号抵消的逐键恒等式)

这还是直接可在物理自旋上读取的局部方差差。由于整体翻转，条件于 $B_j=+1$ 或 $-1$ 时 $Y_j$ 均为零均值。于是

$$
 d_j=\frac{1-g_j^2}{2}
 \left[\operatorname{Var}_{J_j}(Y_j\mid B_j=-1)
              -\operatorname{Var}_{J_j}(Y_j\mid B_j=+1)\right].        \tag{2}
$$

最近邻有限能量使 $1-g_j^2$ 有统一正下界，例如在固定 $v_j$ 及除 $u_j$ 外全部自旋后，两种 $\sigma_{u_j}$ 的条件概率均有统一正下界。每个 $Y_j$ 是普通磁化的线性观测，两个条件方差共用这一探针。

## 将普通边界磁势与两端条件涨落分开

在零场，给定两个自旋后的任何奇函数条件均值都是这两个自旋的线性组合。利用 $Y_j$ 的两点约束，有

$$
 E_{J_j}(Y_j\mid\sigma_{u_j},\sigma_{v_j})
      =\frac{w_{v_j}}{1-g_j^2}(\sigma_{v_j}-g_j\sigma_{u_j}).
$$

记减去此条件均值后的真实线性探针为 $Q_j$，写 $d_j^\perp=-\kappa_{4,J_j}(Q_j,Q_j,\sigma_{u_j},\sigma_{v_j})$。$Q_j$ 在两端的每一种自旋取值下都均值为零，故与条件均值的交叉项乘上 $B_j$ 仍均值为零。将条件均值的平方代入 (2)，得

$$
                d_j=\frac{2g_j}{1-g_j^2}\,w_{v_j}^2+d_j^\perp .       \tag{2a}
$$

这里 $g_j\ge t$ 由 GKS 对单键图的比较得到。首项只涉及最终删图固定软源在真实边界外沿的磁势。余项是两端均已投掉后，反向与同向边上余下条件方差之差的 $(1-g_j^2)/2$ 倍。于是下文发散的未归一四阶总和要求 $\sum_{\partial K}w_v^2$ 或 $\sum_j(d_j^\perp)_+$ 至少有同一发散量级，两个端点的线性条件均值无法支付后一个量。

首项也有两个**不同**物理格点上的固定软源实验。对每个格方向 $d\in\{\pm e_i\}$，在 $D$ 上只接回这一方向的跨界叶边 $u\in K$、$v=u+d\in D$，去掉孔内边，其他孔点孤立。记得到的真实子图为 $H_d$。在同一方向各 $u$ 都是不同的叶。给定 $D$ 后各叶独立且 $E(\sigma_u\mid\sigma_D)=t\sigma_v$。$D$ 的边际保持其自由态，故每根此类边满足

$$
  -\kappa_{4,H_d}(Y_0,Y_0,\sigma_u,\sigma_v)=2t\,w_v^2,\qquad
              \operatorname{Cov}_{H_d}(Y_0^2,\sigma_u\sigma_v)=0 .
                                                                    \tag{2b}
$$

两式分别由 $\sigma_v^2=1$ 和 $E(\sigma_u\sigma_v\mid\sigma_D)=t$ 给出。原固定 $F$ 比 $Y_0$ 多出孔内的非负软权，逐标签的负四阶非负，故在 (2b) 的左边以 $F$ 替换 $Y_0$ 只增大其值。再逐一恢复剩余原边，四阶 Ursell 单调性使原全图同一 $F$、同一对边端的读数仍上盖 $2t\,w_v^2$。由此只有六张同温子图就能按边逐点读取第一项。式 (2b) 还说明，固定软源平方的普通键能响应即使精确为零，边界磁势的四阶费用仍可严格为正。[原有符号 Ursell 单调性](https://arxiv.org/abs/2207.12247) · [原作者的更正证明](https://arxiv.org/abs/2611.09151)

## 原频带给边界四阶量的大小

记 $\mathcal E_{\mathcal B}(D;f)$ 为已给穿孔实验在指定格动量带 $\mathcal B$ 上的读数。其分子为 $|L(X_a)|^2=|\mathcal V_D(a,b)|^2$，其分母为 $\langle X_a^2\rangle_H$。故最后一图的 $E_{\rm fin}$ 至少为 $\mathcal E_{\mathcal B}$，而 $E_0=\mathcal V_D(b,b)\le \mathcal V_H(b,b)\le C_f$。相加 (1) 给

$$
 \sum_{j=1}^N\alpha_jd_j
     =E_{\rm fin}-E_0+\sum_{j=1}^N\|Y_j-Y_{j-1}\|_{J_{j-1}}^2
     \ \ge\ \mathcal E_{\mathcal B}(D;f)-C_f .                       \tag{3}
$$

其中 $N$ 是所有跨界键数。$K$ 在四端接通条件下取得以后，(3) 对每个实现逐一成立。可同时用于下列原记录。其中 $0<\gamma<3-2p$、$0<\zeta<1/6$，加宽时 $s=\lfloor\delta_R^{-\tau}\rfloor$ 且 $2\tau+3\zeta<1/2$。给定 $\eta>0$，以至少 $1-\eta$ 的概率，(3) 左端有下表所示的下界，常数可依赖 $\eta,\gamma,f$。

| 真实孔 | 高动量读数给出的下界 |
| --- | --- |
| 一枚完整四端孔，或一枚窗内孔加宽 $s$ 格 | $c_\eta\delta_R^{-\zeta\gamma}-C_f$ |
| $m=\lfloor c_\eta\delta_R^{-1/2}\rfloor$ 枚独立窗内孔 | $c_\eta'\delta_R^{-1/2-\zeta\gamma}-C_f$ |
| $m=\lfloor c_\eta\delta_R^{-1/2+2\tau}\rfloor$ 枚独立加宽孔 | $c_\eta'\delta_R^{-1/2+2\tau-\zeta\gamma}-C_f$ |

第一、三行的加宽试验只用 $\delta_R^{-\zeta}/R<|k|_\infty\le C_0\delta_R^\tau$ 的格动量。未加宽的两种试验使用同一动量下界。若多孔数再除以一枚足够慢的发散因子，已给频带下界亦在扣去 $C_f$ 前同除该因子。[原频带及三种幂次的证明](independent-magnetic-hole-response.md#将响应限制到两端都可控的格动量带)

若 $K$ 及其边界无界，先在原自由无限态中取两块的独立自由态 $J_0$，依任一穷尽的次序恢复跨界边。每个有限步骤的一键公式由自由盒耗尽得到。密度比及其逆有界，故实有限磁探针的 $L^2$ 完备化在该步前后可自然识别，$L$ 保持连续，(1) 对其 Riesz 代表仍成立。$Y_0$ 的 Schwartz 权通过 $\ell^1$ 截断定义。对每个固定有限支撑试探，$J_n$ 的两点趋于 $H$ 的两点，因为每个固定自由盒内的边最终齐备，且全图逐点上盖。用 $E_n\ge |L(V)|^2/\langle V^2\rangle_{J_n}$，先取 $n$ 的下极限再取试探上确界，得 $\liminf_n E_n\ge\mathcal E_{\mathcal B}$。可和的带限试探在这一变分不等式中按 $\ell^1$ 截断，固定 $R$ 时分子及全图分母均收敛。这把 (3) 左侧改成前 $n$ 项和的下极限，所计每条边仍是真实的孔边界。随机孔的条件律沿用原电流先作热力学极限的定义。

## 单位方差下的有号响应

若 $E_0>0$，写 $Z_j=Y_j/\sqrt{E_j}$、$\bar d_j=-\kappa_{4,J_j}(Z_j,Z_j,\sigma_{u_j},\sigma_{v_j})$。由逐键有界密度比，$E_j/E_{j-1}\le C_\beta$，这里两者是同一泛函的平方对偶范数。于 $E_j>E_{j-1}$，有 $\log(E_j/E_{j-1})\le C_\beta(E_j-E_{j-1})/E_j$。因而

$$
       \sum_{j\le n}(\bar d_j)_+\ \ge\
                   c_\beta\log(E_n/E_0).                              \tag{4}
$$

频带下界为正时 $L\ne0$，故 $E_0>0$。在每一种有正幂发散的记录中，(4) 在同一个成功事件上给 $c\log(1/\delta_R)-C_{\eta,f}$ 的下界。(2) 对 $Z_j$ 同样成立，且 $|\bar d_j|\le 2$，所以任何固定数目的边都无法承担当次所需的正份额。有限图上这可作为普通磁场实验，施加实场扰动 $sZ_j$，则该键平均能量 $\langle B_j\rangle_{sZ_j}$ 在零场的二阶导数就是 $-\bar d_j$。无限体积的相同二阶读数可用有限支撑线性探针的 $L^2$ 逼近定义，乘积中 $B_j$ 有界。式 (4) 允许不同步骤的四阶量具有不同符号。

这些四阶响应还可只从对固定软磁探针已经失去二点重叠的步骤中读取。设成功事件保证 $E_{\rm fin}\ge A_R\to\infty$，固定 $0<\theta<1$。只在 $E_j>A_R^\theta$ 的上升步求和 $\log(E_j/E_{j-1})$，其和至少是 $\log_+(E_{\rm fin}/A_R^\theta)$，这由截断函数 $\log_+(E/A_R^\theta)$ 的正变差直接得到。因此这批步骤的 $(\bar d_j)_+$ 之和仍至少为 $c_\beta(1-\theta)\log A_R$。对任何预定光滑软源 $g$，却在这些步骤一致有

$$
 |\langle Z_j X_{b^g}\rangle_{J_j}|
   =\frac{|\mathcal V_D(b^g,b)|}{\sqrt{E_j}}
   \le C_{g,f} A_R^{-\theta/2}.                                     \tag{4a}
$$

分子的共同上盖只需把两个格权取绝对值并用完整临界二点。有限组软源可同时使用。无界孔时先在一次有限的恢复阶段达到 $A_R$ 的任一固定比例，再用同一结论。

作为同次试验的另一读数，始终对同一枚原固定软源 $F=X_b$ 测量。零场 GKS 给每个 $\operatorname{Cov}_{J_j}(F^2,B_j)\ge0$。相加同一删键公式得

$$
 \sum_j\alpha_j\operatorname{Cov}_{J_j}(F^2,B_j)
   =\mathcal V_H(b,b)-\langle F^2\rangle_{J_0}
   \le \mathcal V_H(b,b)-\mathcal V_D(b,b).                           \tag{5}
$$

$J_0$ 的额外项是 $F$ 在孔内独立自旋系统的非负方差。在前述单孔以及总删除软损失为 $o(1)$ 的多孔版本，(5) 的右端依概率趋零。对 $b$ 的 Schwartz 尾先以全图正核及正则行和截断，固定紧窗上的软损失由原孔估计控制。取 $m\sqrt\delta$ 或加宽时 $ms^2\sqrt\delta$ 仅为小常数的版本，(5) 保留对应的期望上盖与全图 $O_f(1)$ 上盖。[固定正磁腿的消失损失](connected-current-response.md#两种实际带源分量的揭示次序) · [多孔的软磁损失](independent-magnetic-hole-response.md#合并原孔的费用)

(3) 和 (4) 把排除该高斯分支所需的上界转成真实边界键上的局部四阶量。若某种恢复顺序使 (3) 左端有一致的概率上界，或使 (4) 的正份额和为 $o_P(\log(1/\delta_R))$，便与已证的原频带下界不相容。已知的 (5) 针对固定软源。对保持穿孔磁势不动的 $Z_j$，其格点系数可以带符号并随恢复历史改变，现有固定软源四点控制没有给出上述上界。
