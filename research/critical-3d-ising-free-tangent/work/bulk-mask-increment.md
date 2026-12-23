# 真实体掩码的跨壳预测随报告强度的增量

取三维临界最近邻 Ising 无限自由态，$b_R^{-2}\asymp R^3\chi_R$ 为固定光滑磁化源的方差规范，$a=b_R^2R^3\asymp\chi_R^{-1}$。在一枚固定有界宏观开壳 $D$，每个格点以独立速率 $a$ 响钟，到 $T$ 时报告全部响过的站点和它们的实际自旋。写 $Z_i=\boldsymbol1_{\rm 报告}\sigma_i$。以 $m^w_T=\mathbb E[X_w\mid Z]$ 表示固定体源 $X_w=b_R\sum w(x/R)\sigma_x$ 的真实预测，$L^w_T$ 是对三值向量 $Z$ 取确定系数的最优线性预测。先在有限自由盒证明各界，再在每个固定 $R,T_R$ 耗尽。以下将增长强度处的实际预测与同一壳的穿孔磁屏蔽相接。

## 冻结终端线性系数的正误差

沿[体掩码实际清除](../../critical-3d-ising-lorentzian/work/volume-mask-prediction.md)，$H_s$ 是真实双无源电流清除已标分量后的余图。记 $K_s=aG_{H_s,D_RD_R}$、$f_s=\sqrt a\,(G_{H_s}b_Rw)|_{D_R}$、$v_s=\operatorname{Var}_{H_s}X_w$、$\ell_s=v_0-v_s$，删除的行列补零。给定终端 $T>0$，只算一次确定回归系数
$$
 h=(I+TK_0)^{-1}f_0,\qquad Q(T)=T\langle h,f_0\rangle,
 \qquad Y_s=f_s-[I+(T-s)K_s]h.
$$
则有精确的正公式
$$
 0\le\mathbb E|m_T^w-L_T^w|^2
 \le\mathbb E\ell_T-Q(T)
       =\int_0^T\mathbb E\|Y_s\|_2^2\,ds .                         \tag{1}
$$
上盖使用原自旋后验的清除夹逼。三值报告的实际线性解释方差是 $Q((e^{aT}-1)/a)\ge Q(T)$。右边的等式只用原余图漂移 $dK=-K^2ds+d\mathsf M$、$df=-Kf ds+dN$、$dv=-\|f\|_2^2ds+dM^v$。将 $r=T-s$ 代入 $v_s-2r\langle h,f_s\rangle+r^2\langle h,K_s h\rangle+r\|h\|_2^2$，其漂移恰为 $-\|Y_s\|_2^2$。初值 $v_0-Q(T)$，终值 $v_T$。$Y_0=0$，其漂移为 $-K_sY_s$，联合噪声为 $dN-r\,d\mathsf M h$，故耗散性给
$$
 \mathbb E\ell_T-Q(T)\le
 2T\,\mathbb E\sum_{s\le T}\|\Delta f_s\|_2^2+
 2T^3\,\mathbb E\sum_{s\le T}\|\Delta K_s h\|_2^2 .               \tag{2}
$$
此处只反演初始格点矩阵。已有首标换端在分离远根的双线性期望上使用相同的确定终端系数；(1) 对实际自旋的均方预测保留正平方积分。[有限图预测夹逼 (24)–(27) 和时变岭 (58)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-covariance-flow.md) · [分离远根上的终端测试](../../critical-3d-ising-lorentzian/work/annular-screening-binder.md)

## 可增长的报告强度

取[增长记录 (1)](dipole-slab-repulsion.md)，$n=R^3$、$h_R=\chi_R/n$、$p<2$。固定非负光滑包络 $\phi$，使它在壳及全部待测源的支撑上至少等于一，写 $d_R=-\kappa_4(X_\phi)$。可用固定正倍数的 $\phi$ 吸收其余固定有界源。对所有 $T\ge1$，
$$
 \sup_{s\le T}\mathbb E|m_s^w-L_s^w|^2
             \le C_{p,D,w,\phi}\, (1+T)^6\sqrt{d_R}.                 \tag{3}
$$
若记录给出 $p<3/2$，有加强
$$
 \sup_{s\le T}\mathbb E|m_s^w-L_s^w|^2
             \le C_{p,D,w,\phi}\,(1+T)^5 d_R^{1-p/3}.               \tag{4}
$$
故 $T_R=o(d_R^{-1/12})$ 时 (3) 趋零，(4) 则允许 $T_R=o(d_R^{-(3-p)/15})$。结论同样适用于负源或两种源剩余的交叉协方差，以两枚正包络及 Cauchy–Schwarz 支付。

记 $\mathcal D=-\kappa_4$、$w'=b_R w$、$U(y,z)=\mathcal D(w',w',e_y,e_z)$、$F(y)=(G w')_y$，先取非负 $w$。根平方恒等式给 $\mathbb E\sum_{s\le T}\|\Delta f_s\|^2\le T a^2\sum_{y,z\in D_R}G(y,z)U(y,z)$；对 $w=\boldsymbol1_D$ 的势 $f^D$ 也成立。对固定正对的四点 Hessian 用 Cauchy–Schwarz，有
$$
 U(y,z)^2\le2\mathcal D(w',w',w',e_z) F(y)G(y,z),
 \qquad U(y,z)\le 2 F(y)F(z).
$$
$\sup F\le C\sqrt{h_R}$，$\sum_{z\in D_R}\mathcal D(w',w',w',e_z)\le C d_R/b_R$；后者用正源逐项支配。由于 $3p/2<3$，$\sup_z\sum_{y\in D_R}G(y,z)^{3/2}\le C n h_R^{3/2}$。将第一式代回根平方预算，对 $z$ 的平方根再作一次 Cauchy–Schwarz，即给 $C T\sqrt{d_R}$；这里 $an h_R\asymp1$、$b_R n\sqrt{h_R}\asymp1$。另一种上盖在 $|y-z|\le\eta R$ 用 $U\le C h_R$，花 $C\eta^{3-p}$，其余用 $G\le C h_R\eta^{-p}$ 和两枚壳源的混合四点，花 $C d_R\eta^{-p}$。取 $\eta=d_R^{1/3}$，给 $CT d_R^{1-p/3}$。该截断在格距以上，因为正源的重复根不等式给 $d_R\gtrsim h_R\gtrsim R^{-p}$；也可保留格距截断的显式余项。[根平方与四点 Hessian (3)–(4)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-covariance-flow.md#positive-form-estimate)

设 $g_R(z)=Ca h_R(R/(1+|z|_\infty))^p\boldsymbol1_{|z|_\infty\le C_DR}$ 为壳内非负矩阵核上盖。$\|g_R\|_{3/2}\le C n^{-1/3}$，故三重 Young 不等式给 $\|K_0^{3/2}\|_{2\to\infty}^2=\max_i(K_0^3)_{ii}\le C/n$。原源与壳的协方差块半正定给 $\|K_0^{1/2}T h\|_2\le\sqrt{v_0}$ 和 $\|h\|_2\le C\min(1,T^{-1/2})$。精确展开 $h=f_0-TK_0 f_0+T^2K_0^2 h$，配合 $\|f_0\|_\infty\le C/\sqrt n$、$K_0$ 的行和界与三重估计，得 $\|h\|_\infty\le C(1+T)/\sqrt n$。若 $p<3/2$，原行平方可积直接给 $\|K_0\|_{2\to\infty}\le C/\sqrt n$；代 $h=f_0-TK_0h$ 得 $\|h\|_\infty\le C(1+\sqrt T)/\sqrt n$。逐次清除使矩阵减量逐项非负，且 $\sqrt{a/n}=b_R$，于是 $\|\Delta K_s h\|_2\le \sqrt n\|h\|_\infty\|\Delta f_s^D\|_2$。与 (2) 和上述两项根平方预算合起来，分别恰给 (3)、(4)。

## 同一原始报告在高强度处的非线性预测

设 $p_*>1$，采用旧的[完整微观壳线性投影定理](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md)所选的二幂方差记录、协方差子列、壳 $D$、非负内外体源 $u,v$。写 $C_R(u,v)=\mathbb E X_uX_v$。该定理已证明，用 $D_R$ 中全部微观自旋、允许依赖 $R$ 的任意确定线性系数作最佳回归后，有非零的极限残余 $d$。以下用此结果控制一张密度趋零的实际壳。任取 $T_R\to\infty$、$\pi_R=1-e^{-aT_R}$。只要 $\pi_R/a\to\infty$（这里 $a\to0$，故自动成立），就有
$$
 C_R(u,v)-\mathbb E[L_{T_R}^u L_{T_R}^v]\longrightarrow d .           \tag{5}
$$
对每种源及其和分别比较解释方差。报告线性统计对掩码平均成为全壳线性统计，范数只减；全部报告线性方差因而受全壳投影上盖。反过来，对任意固定壳内光滑 $g$ 用 $b_R\sum g(i/R)Z_i/\pi_R$。它同无掩码 $X_g$ 的均方差是 $b_R^2(\pi_R^{-1}-1)\sum g(i/R)^2=O_g(a/\pi_R)\to0$。旧定理的完整壳最优线性方差恰收敛至壳内固定光滑测试闭包中的最优值。上下界及极化即证 (5)，对 $T_R$ 没有增长速率的上限。

再设 $\pi_R\to0$ 且 $R/[\xi(\beta(\pi_R))\log R]\to\infty$，$\tanh\beta(\pi)=(1-\pi)^{1/3}\tanh\beta_c$。在同一组实际报告上，
$$
 \mathbb E\operatorname{Cov}(X_u,X_v\mid Z)\to0,\qquad
 \mathbb E[(m_{T_R}^u-L_{T_R}^u)(m_{T_R}^v-L_{T_R}^v)]\to d.         \tag{6}
$$
给定报告位置与符号，Ding–Song–Sun 将条件协方差逐项上盖于删去报告站的自由二点。独立定向删键再以上述确定降温壳的二点从上支配。在壳中央一张立方轮廓应用 Simon–Lieb，至多 $CR^2$ 枚切边。对每一切端在降温区内取一枚半径 $cR$ 的盒，从中心向盒壁再割一次，内腿至多 $\exp[-cR/\xi(\beta(\pi_R))]$，余下磁腿至多一。故原点对的无序平均上界 $CR^4\exp[-cR/\xi]$，对两枚正体源求和至多再付 $C b_R^2R^6\le C R^3$。前式随即成立，且因 FKG 也是条件协方差的 $L^1$ 收敛。全协方差公式、线性统计与回归残差的正交性及 (5) 给后式。每一侧的单源均方非线性增益下极限均为正常数，由有界原方差与 Cauchy–Schwarz 即得。全程可以使用报告的真实自旋，毋须指定其符号分布。[硬钉至确定温移的比较](../../critical-3d-ising-spde/work/pin-dilution.md) · [原壳在穿孔中的屏蔽与长度幂界](perforated-wall-flow.md)

## 上端点分支的同尺度读数

(3) 的增长记录与 (5) 的方差记录一般可以不同。在 $p_*=3/2$ 分支，任一充分大 $R$ 有 $h_R=R^{-3/2+o(1)}$，同时 $G(z)\le R^{o(1)}h_R(R/(1+|z|_\infty))^{3/2}$ 于固定倍数窗口。MMS 与临界 DCP 点态下界给账面下界：对每个 $q<3/2$，$G_c(ne_1)\ge c_q n^{-(3-q)}$，上盖 $G_c(ne_1)\le C_q n^{-q}$ 来自 $p_*$。将 $q$ 逐次趋于 $3/2$ 得所称 $o(1)$；常数无需在 $q$ 上一致。于是根 $3/2$ 次幂和与行平方分别至多 $R^{o(1)} n h_R^{3/2}$ 和 $R^{o(1)} n h_R^2$，后者容许对数。方差与行和原本在任一尺度都一致有界。上述证明在**同一**方差记录上给
$$
 \sup_{s\le T}\mathbb E|m_s^w-L_s^w|^2
           \le R^{o(1)}(1+T)^5\sqrt{d_R},\qquad T\ge1.               \tag{7}
$$
这里的 $o(1)$ 只随 $R$，与 $T$ 无关。

固定任意 $0<\epsilon<1/4$，以 $\pi_R=R^{-3/2+\epsilon}$ 报告，则 $T_R=R^{\epsilon+o(1)}$。上端点的齐次锐长度上盖给 $\xi(\beta(\pi_R))\le R^{1-c_\epsilon}$ 对某个 $c_\epsilon>0$ 成立，故 (6) 必有正常数非线性预测。选择 $\phi$ 盖住 $u,v,D$，与 (7) 对同一实际读数比较，得 $d_R\ge R^{-10\epsilon-o(1)}$。该子列及 $\phi$ 的选择与 $\epsilon$ 无关，所以
$$
                   \liminf_R\frac{\log d_R}{\log R}\ge0 .            \tag{8}
$$
(8) 给的是同一批上端点方差记录上原体磁化的四点缺口；它允许慢于任一幂地趋于零。其证明还给出在一张密度趋零的实际体壳掩码上，正常数的非线性增益如何出现在 $T_R=R^{\epsilon+o(1)}$ 以前。把强度上端压到有界，或对 (1) 在这条过渡带中获得与 $T$ 无关的上界，仍是通向正常数四点缺口所需的估计。[DCP 下界和冷侧长度的原格推导](ym-propagator.md) · [上端点稀释给出的有效温度窗 (7)](perforated-wall-flow.md)

### 正则边际支的历史泡图费用

若进一步有 $q(r)=r^{-3/2}\ell(r)$，$\ell$ 正慢变，则设 $B_R=\sum_{Q_R}G^2$、$J_R=\chi_R^2/R^3$。对任意固定 $M>13/4$，可选同一组 $u,v,D,\phi$ 使**每个充分大** $R$ 满足
$$
 d_R\ge c_M B_R^{-10M}(1+B_R/J_R)^{-2}
                \ge c'_M B_R^{-10M-2}.                              \tag{9}
$$
此时协方差的每个聚点都是同一固定幅度的 $|x|^{-3/2}$ 核：正则变化给轴上形状，既有旋转不变性给离原点的核，Potter 上盖给零接触质量，参考源方差固定幅度。故 (5) 的同一壳和磁源可用于整个尺度列；(5)、(6) 的这一用途只依赖二点。原模型还满足 $B_R/\log R\to\infty$ 和 $J_R\asymp\ell(R)^2\to\infty$。[正则二点的旋转极限](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md) · [历史泡图及边际振幅](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

具体令报告率 $\pi_R=B_R^M/\chi_R$，则 $\pi_R\to0$ 且 $T_R\asymp B_R^M$。确定降温量 $\delta=\beta_c-\beta(\pi_R)\asymp\pi_R$。以 $v=\chi(\beta_c-\delta)$、$V=v/\chi_R$ 作温度匹配，已有同尺度热上盖给 $V\le C B_R^{1-M}$。取 $s$ 为 $\chi_s$ 首次达到 $v$ 的尺度，$s\le R$，$v\to\infty$。Potter 给每个固定 $\eta>0$ 的 $s/R\le C_\eta V^{1/(3/2+\eta)}$；在 $s$ 处的长度界给 $\xi\le Cs\sqrt{B_s}\le Cs\sqrt{B_R}$。若 $M>13/4$，能取足够小的 $\eta$，使 $\xi/R\le C B_R^{-1-\epsilon_0}$ 于某个 $\epsilon_0>0$，所以 (6) 已经实屏蔽。[长度与同温易感率的比较 (3)–(4)](near-critical-length-amplitude.md)

低强度端对任意固定 $3/2<p<2$ 可用 Potter 包络支付 $CT\sqrt{d_R}$ 的根平方预算，常数独立于 $R$。终端系数可直接保留真实泡图：$\|K_0\|_{2\to\infty}^2\le C a^2 B_{C_D R}\le C(B_R/J_R)/n$，固定倍率泡图可比。于是 $\sqrt n\|h\|_\infty\le C[1+\sqrt{T B_R/J_R}]$。由 (2)，均方非线性增益至多 $C(1+T)^5(1+B_R/J_R)\sqrt{d_R}$。代入 $T_R$ 并用 (6) 的单源正常数下界即得 (9)。当历史泡图发散时，此定量比较仍容许 Binder 缺口随尺度衰减。

## 不可由线性壳读数取得的方差在哪段真实历史产生

以 $L_\infty^u,L_\infty^v$ 表示给出整个格点壳时的最优线性预测，置 $U^\circ=X_u-L_\infty^u$、$V^\circ=X_v-L_\infty^v$。它们同每一枚未加掩码的壳自旋都严格正交。令 $T_-(R)\to\infty$ 是两枚源的真实均方非线性增益均趋零的强度；在满足 (3) 且 $d_R\to0$ 的同一证人列上可取 $T_-=d_R^{-1/13}$。令 $T_+(R)$ 满足 (6) 的物理屏蔽条件并在 $T_-$ 之后。给所有响钟及报告的历史记为 $\mathcal F_s$。对每个未响点 $z$，令
$$
 H_w(s,z)=\operatorname{Cov}(X_w-L_\infty^w,\sigma_z\mid\mathcal F_s),
 \qquad V(s,z)=\operatorname{Var}(\sigma_z\mid\mathcal F_s).
$$
已响点的下式被积项定义为零。则
$$
 a\int_{T_-}^{T_+}\sum_{z\in D_R}
       \mathbb E\frac{H_u(s,z)H_v(s,z)}{V(s,z)}\,ds
                         \longrightarrow d\ne0 .                     \tag{10}
$$
将两个 $H$ 同取 $u$ 或同取 $v$ 时，各自的非负积分下极限均严格为正。$V(s,z)$ 在未响站有逐历史的模型常数下界。这次读的是接受整段带号钉扎后、尚未报告的某一真实自旋同外磁源的热协方差。$s=0$ 时两个 $H$ 对所有 $z$ 均精确为零。

为证，$U^\circ$ 对所有 $Z_z$ 亦线性正交。因而 $L_T^u$ 同时是 $L_\infty^u$ 在三值报告线性空间的投影。由 (5) 的方差版本，任意 $T_R\to\infty$ 上 $\|L_\infty^u-L_{T_R}^u\|_2\to0$。故 $\mathbb E[U^\circ\mid\mathcal F_{T_R}]$ 与 $m_{T_R}^u-L_{T_R}^u$ 的均方之差趋零；响钟的具体历史时刻在已知位置后独立于自旋。对 $v$ 同样成立。低端的两个条件均值趋零，高端两者的乘积期望由 (6) 趋于 $d$。一枚未响的 $z$ 首次报告时，$U^\circ$ 条件均值的真实鞅差恰等于 $(\sigma_z-\mathbb E[\sigma_z\mid\mathcal F_{s-}])H_u(s-,z)/V(s-,z)$。未响点的条件率为 $a$，故两端鞅的二次协变补偿公式给 (10)。这是实际单自旋揭示的等式，未用辅助双电流余图。

若希望只读取固定光滑源，可用壳内一枚 $g_u$ 将 $L_\infty^u$ 换为 $X_{g_u}$，并对 $v$ 类似替换。由原格完整投影定理及其光滑逼近，$\limsup_R\|L_\infty^u-X_{g_u}\|_2$ 可任意小。上式积分对误差方向的平方能量至多是该方向的原方差，这是鞅条件投影的收缩。对混合积分再用 Cauchy–Schwarz；两端源的原方差有统一上界，故固定一次充分好的逼近即可保留 $|d|/2$。如此得到的 $H$ 只含固定带号磁化测试和未报告的单自旋。要把 (10) 的正常数转成极限四点缺口，需要从原自旋或实际电流对整个强度区间的这种后验协方差平方给出更小的上盖。
