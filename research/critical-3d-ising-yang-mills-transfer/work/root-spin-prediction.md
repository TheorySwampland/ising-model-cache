# 连续删磁根后，原本色根记录的自旋与键能

在有限零场铁磁图 $H$ 上固定非负磁窗 $f$，记 $M=\sum f_x\sigma_x$、$V_D=G_D(f,f)$、$V=V_H>0$、$d_H=-\kappa_{4,H}(M)/V^2$。所有删域都取诱导子图的自由态。先独立抽原图一枚普通 $ff$ 有源电流的本色根 $S$。再从 $D_0=H$ 开始，在每个余图 $D$ 中按 $f_xf_yG_D(x,y)/V_D$ 抽带标端点，取一份 $xy$ 有源色及独立一份真空，将两色中端点所在的整个分量 $K$ 删去，得下一余图。$V_D=0$ 即停车。固定任意步数上限 $k$。在三维剩余平方边际，即使看到整串删域后再选测量位置，原根 $S$ 的每条垂线上最大的真实近邻键能变化也受同一个 $O(kd_H)$ 预算约束，见 (6)。

## 避开观察集的整串删域

对确定 $T\subset H$，记 $\mu_{D,T}$ 为 $D$ 的零场自旋在 $T\subset D$ 的边际。原全场最佳非线性预测为 $N_T=V^{-1}\operatorname{Var}_H E_H(M\mid\sigma_T)$，一次 $ff+0$ 根命中 $T$ 的概率为 $A_T$。写 $p_D(K)$ 为上述增广根的站集律。旧稿已证 $N_T\le A_T$ 和非负的精确余项；其条件方差式在每个 $\eta\in\{-1,1\}^T$ 上写成
$$
 \sum_{K\cap T=\varnothing}p_D(K)
 \left[\frac{\mu_{D-K,T}(\eta)}{\mu_{D,T}(\eta)}\right]^2
 =\frac{\operatorname{Var}_D(M\mid\sigma_T=\eta)}{V_D}\le1 .
 \tag{1}
$$
条件化后钉住的磁窗项为常数；其余站所受的有号边界场由 Ding–Song–Sun 的协方差上盖逐项比较到自由零场，再以 GKS 增域到 $D$。将 (1) 在 $\eta\sim\mu_{H,T}$ 上平均，旧余项等于 $A_T-N_T=E[\mathbf1_{K\cap T=\varnothing}\chi^2(\mu_{H-K,T}\Vert\mu_{H,T})]$。本文取 $\chi^2(P\Vert Q)=E_Q[(dP/dQ-1)^2]$。[旧有限图删域恒等式 (6)、(12)–(14)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md) · [任意场下的协方差比较](https://arxiv.org/abs/2107.09243)

取只读 $T$ 及删域几何的有界停时 $\tau\le k$。基础试验在首次命中 $T$ 时终止，记 $U$ 为直至停车均避开的事件。另取 $\eta\sim\mu_{H,T}$，在每份存活历史按 (1) 左端各项作为继续到 $D-K$ 的概率，余下的概率作为当步终止。记 $B$ 为这个第二试验在计划停车前或最后一步因概率缺额而终止的事件。于是
$$
 \boxed{\Pr(U^c)=\Pr(B)+
 E[\mathbf1_U\chi^2(\mu_{D_\tau,T}\Vert\mu_{H,T})].}             \tag{2}
$$
沿一条存活路径，各步平方密度比相乘只剩末态对初态的平方比。对初态的 $\eta$ 求和，每条这样的路径在第二试验的存活质量就是基础质量乘 $1+\chi^2$，相减得 (2)。路径与停车规则在两试验中相同，均不得依据 $\eta$ 调整。一次删域时 $\Pr(B)=N_T$。$T$ 可先用独立的几何报告冻结。

## 一枚普通本色根保留多少信息

现在取 $T=S$。为对命中概率计费，可预先独立生成整串余图，再在其上判读碰到 $S$ 的首步。在任意确定余图 $D$，来自原图、且完整位于 $D$ 的普通根子概率由 $(V_D/V)p_D^{\rm bare}$ 逐记录上盖。确实，同一内部本色记录的权在两域中分别正比于 $Z_{H-S}/(VZ_H)$ 与 $Z_{D-S}/(V_DZ_D)$，分子分母均用归一零场配分和。由 GKS，在 $D$ 外从零接回铁磁键时，$Z_{H-S}/Z_H$ 至多为原来的 $Z_{D-S}/Z_D$。即将发生的首中在给定此前独立删域记录时的**未条件化**权至多为
$$
 \frac{V_D}{V}\Pr_D(S^{\rm bare}\cap K\ne\varnothing)
 \le \frac{V_D}{V}d_D=\frac2V E_D(V_D-V_{D-K}).
$$
最后两步用单侧增广的原相遇界和完整删根的方差漂移。沿整条独立链求和，首次命中的概率至多为 $2E(V-V_{D_k})/V$。再由未归一负四点的增键单调性，有 $E(V_D^2-V_{D-K}^2\mid D)\le d_D V_D^2\le d_HV^2$。合并 (2)，对可看 $S$ 的上述停车规则得到
$$
 E[\mathbf1_U\chi^2(\mu_{D_\tau,S}\Vert\mu_{H,S})]
 \le \Pr(U^c)\le 2(1-EV_{D_k}/V)\le 2k d_H .                           \tag{3}
$$
若计划停时仅看独立删根历史，中项可直接使用计划停时的方差。式 (3) 控制整条删域后对原根的**完整联合自旋报告**。当 $kd_H\to0$，原根以趋于一的概率避开整串删除，初末两种报告的总变差在该事件上依概率趋零。[普通根与一侧增广的界](bubble-four-point-bound.md#去掉共点偏置) · [删根的方差漂移](free-cluster-cut.md) · [未归一负四点的比较](free-box-transfer.md)

预算还同时控制沿程的非线性预测。记 $I_j$ 为基础试验在 $D_j$ 仍有下一步且此前存活，$N_{D_j,S}$ 以各自的 $V_{D_j}$ 归一，则
$$
 E[\mathbf1_U\chi^2]+\sum_{j<k}E[\mathbf1_{I_j}N_{D_j,S}^2]\le\Pr(U^c).
 \tag{3a}
$$
固定 $S$，写 $b_D(\eta)=1-\operatorname{Var}_D(M\mid\eta)/V_D\in[0,1]$。第二试验在这一步的死亡质量相对基础存活路径的权为 $\sum_\eta \mu_{D,S}(\eta)^2 b_D(\eta)/\mu_{H,S}(\eta)$。Cauchy–Schwarz 及 $\sum\mu_{H,S}b_D\le1$ 将其下盖于 $(\sum\mu_{D,S}b_D)^2=N_{D,S}^2$，第一步可原样保留 $N_{H,S}$。求和后用 (2) 即得。

连通的 $S$ 可取其原本色实边的任一生成树。初末两律均有整体自旋反演对称性，其树上全部键自旋积，加上一枚独立的公平锚自旋，恰能还原 $S$ 的自旋。故 (3) 中的 $\chi^2$ 也正好是整棵树上真实键自旋积的联合律之差。单步中 $A_S-P_S$ 的其余一项为 $N_S-P_S$，其中 $P_S$ 为最佳线性预测；这两项都非负。[原根线性预测与平方泡](root-magnetic-linear-prediction.md#线性投影与原色相遇的差)

## 在每条垂线上取最强键能

取 $\beta_c$ 的三维自由盒。在 $U$ 上可事后选择端点都在 $S$ 中的任意原最近邻键集 $E$，令 $x_e$ 为键 $e$ 的一个端点，$s_e$ 为其自旋积，写
$$
 \Delta_e=\langle s_e\rangle_H-\langle s_e\rangle_{D_\tau}\in[0,1],
 \quad L=\sum_{e\in E}\Delta_e^2,\qquad
 b=\frac{\sum_{e,j\in E}\Delta_e\Delta_jG_H(x_e,x_j)^2}{L}\ge1 .
$$
$L=0$ 时约定 $L/b=0$。存在只依原耦合的 $c>0$ 使
$$
 E\left[\mathbf1_U\left(\exp(cL/b)-1\right)\right]
 \le 2k d_H .                                                            \tag{4}
$$
逐份报告取 $w_e=\Delta_e$、$X=\sum w_e s_e$。在原 $H$ 上将各键耦合从 $\beta_c$ 降至 $\beta_c-tw_e$，$0\le t\le\beta_c/2$。整个过程中键仍铁磁，Lebowitz 的交叉乘积上盖及 GKS 给
$$
 \operatorname{Var}_t X\le C\sum_{e,j}w_e w_jG_H(x_e,x_j)^2=CbL .
$$
这里先将交叉两点上盖于原 $H$ 的值，再用 $G_H(x,y')\le G_H(x,y)/\tanh\beta_c$ 将键端移到选定端点。故 $\log E_H\exp[-t(X-E_HX)]\le Ct^2bL/2$。两边际在 $X$ 上的均值差等于 $L$，相对熵变分式给
$$
 \log(1+\chi^2)\ge D_{\rm KL}(\mu_{D_\tau,S}\Vert\mu_{H,S})
             \ge tL-Ct^2bL/2 .                                         \tag{5}
$$
取 $t=c_0/b$，以 (3) 得 (4)。因 (5) 在每份确定的存活记录上成立，允许选择键的位置、方向与权之后才使用指数预算。

具体取投影 $\pi:\mathbb Z^3\to\mathbb Z^2$ 遗忘一个坐标，原键任选固定定向端点 $x_e$。令 $m_a$ 为同一垂线 $\pi x_e=a$ 上、两端均在 $S$ 的所有原键中最大的 $\Delta_e$，空集记零。在 $p_*>1$ 时，取一个 $1<p'<p_*$，原二点与 MMS 给 $G_H(x,y)\le C(1+|x-y|_\infty)^{-p'}$。每条垂线只取一枚达到最大值的键，每行平方核和至多 $C\sum_{a\in\mathbb Z^2}(1+|a|_\infty)^{-2p'}<\infty$。由 $2uv\le u^2+v^2$ 得 $b\le C$，进而
$$
 \boxed{E\!\left[\mathbf1_U\left(\exp\!\left[c\sum_{a\in\mathbb Z^2}m_a^2\right]-1\right)\right]
             \le 2k d_H .}                                               \tag{6}
$$
任意高度选择、任意三种坐标投影中的逐报告最优者均适用。固定 $k$ 时，若在正概率存活报告中有 $m$ 条不同垂线各具 $\Delta_e\ge c_0/\sqrt m$，则原窗四点缺口有正下界。若让 $k$ 增大，(6) 则对除以 $k$ 的期望收费。各 $R$ 的有限自由宿主只需保留同窗无限自由态方差的固定份额，未归一负四点即可传回原态。

树给出精确限制。在有限树（包括任意长的链）上取连通 $S$，每个外部枝只在一站接回 $S$。删去任何避开 $S$ 的集合，各枝在该附着自旋正负时的配分和相等，$S$ 的边际完全保持。每个外站给定 $S$ 的磁化等于沿唯一接入路径的 $\prod_{e}\tanh J_e$ 乘附着自旋，因而 $A_S=N_S=P_S$ 且全部 $\Delta_e=0$。在有圈图中也可删去只在一站接回的整片外部而维持边际。三维待证的是跨越不同垂线的一批真实绕行对键能的共同作用，或更一般地 (3) 中初末根报告的可辨性。原根的直径、穿面次数及高斯反设下可连续删除的根数本身都不给 (6) 所需的热差。
