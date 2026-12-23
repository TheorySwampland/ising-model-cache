# 两条仍分离的原电流在弱化开始后的存活

沿用[原图热响应](intact-thermal-bound.md)的中间厚层、$\tau_R,A_R,B_R,S_R$ 和同一组四枚源。以 $\ell(t)=1+\log_+(1/t)$。对全部充分大的原 SQ 半径，有

$$
\boxed{\quad \Delta_R\ge c\,\frac{A_R^2}{B_R}\,
                   \frac{\tau_R}{\ell(\tau_R)^2}.\quad} \tag{1}
$$

固定 $3/2$ 次树也给同一式子，将 $A_R^2/B_R$ 换成 $A_R/S_R$。$\tau_R=0$ 时右端取零。特别地，在 $p_*<3/2$ 的严格记录子列，系数有正下界。此前的二次式直接比较弱化前后的两点势；(1) 保留了支付温度导数的那部分真实四源电流。这两种估计可取较大者。[记录选择与二次界](intact-thermal-bound.md)

## 未弱化时支付导数的记录

记 $e=\{u,v\}$，$T_e=\langle M_A M_B;\sigma_u\sigma_v\rangle_\Gamma$。交换公式把 $T_e$ 写成两项非负质量。第一项取从 $A$ 到 $u$ 及从 $B$ 到 $v$ 的两份独立有源整数电流，以两条原磁腿的乘积 $F_A(u)F_B(v)$ 加权，要求它们的并图有两个不同的源分量；第二项交换 $u,v$。这是因为匹配的两个二点积各减去同一个四点 Ursell 缺口的一半。[交换公式的避免事件](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/trace-current-avoidance.md) · [随机电流四点式](https://arxiv.org/html/1912.07973v4#S3)

现以 $v$ 在 $V$ 上、其最近邻 $u$ 在六个方向上取均匀的参考权重。把两种方向配对、磁化端点及两份电流按上述原二点积归一成概率律。总质量 $M$ 为两点积之和在这个参考权重下的平均，$M\asymp C h_R$，其中 $C=\langle M_A M_B\rangle_\Gamma$。令 $\mathcal A$ 为两源分量不同的事件，$b=\mathbb P(\mathcal A)\asymp\tau_R$，因为一条候选键在端点计数中出现一或两次。条件于已抽的 $v$，独立生成强制根到 $v$ 开通的树 $W$。

在 $\mathcal A$ 上记两个完整并图分量为 $K_1,K_2$，保留其内部两色的整数边数。固定这条四源记录后，它在一个自由图 $H$ 的未归一化权重为内部电流边权的乘积，再乘

$$
\left[ Z_{H\setminus(K_1\cup K_2)}(0)/Z_H(0)\right]^2 .
$$

这里 $Z_H=2^{-|H|}\sum_\sigma\exp(\sum_e J_e\sigma_e)$；余图两色都无源。减少任一键耦合只会增大配分比，因为对数导数是余图二点减全图二点。若 $F(W)$ 上的耦合乘 $1-s$，记录质量至少保留 $(1-s)^{N_F}$，$N_F$ 是这两个分量上两色曾经过候选键的总整数重数。对入选端点求和时允许重复两次，故

$$
D'_R(s)\ge c\, |V|\pi h_R\, b\;
      E[(1-s)^{N_F}\mid\mathcal A],\qquad 0\le s<1. \tag{2}
$$

这里的树条件只用来计算导数右侧的加权和，原来的 $D_R(s)$ 仍对未标记树作平均。

## 一枚根附近的确定性电势

取 $k_v(z)=q(\lfloor |z-v|_\infty/2\rfloor)$，固定 $3/2$ 次树取 $C(1+|z-v|_\infty)^{-3/2}$。对任一 $z\in V$，树中在 $v$ 入选下 $z$ 入选的概率至多 $k_v(z)$。给定每色每条边的零、正偶、奇三类以后，正边的重数按 $\beta_c^n/n!$ 在相应类中独立取样，平均值有一致上界。每条候选边均有一端在 $W$，每个顶点至多付六条边。树和整数重数依次取期望，给

$$
E[N_F\mid\mathcal A]\le C_1 E[Y_1+Y_2\mid\mathcal A],
\qquad Y_i=\sum_{z\in K_i\cap V} k_v(z). \tag{3}
$$

可只估各分量在分离事件上的占据矩。选第一种端点配对，先完整抽出 $K_1$。在对应的原 $A\to u$ 电流加一份独立真空的并图根分量律下，该记录的额外未归一化因子是 $\langle M_B\sigma_v\rangle_{\Gamma\setminus K_1}$，删掉 $v$ 时计零。因为余图第一色无源，第二色有 $B,v$ 两源，直接对余图求和就得到这个因子。它至多为原磁腿 $F_B(v)$。对第二分量及另一方向相同。因此在含 $\mathbf1_{\mathcal A}$ 的正期望中，要上界某个 $Y_i^m$，只须在该分量自己的“单个磁源加真空”根律上上盖；这一步没有把两支已分离的电流假定成条件独立。

对该单根 $l$（$u$ 或 $v$），源 $A$ 或 $B$ 的原源势记为 $F$。已有有限图全阶占据矩界给

$$
E_l Y^m\le D_m\,\frac{[(G_\Gamma D_k)^m F](l)}{F(l)},\qquad
D_k(z,z)={\bf1}_V(z)k_v(z),\qquad D_m^{1/m}\le C m^2. \tag{4}
$$

使用任意有限 $m$ 时，可先在源中加一枚趋零的正全盒背景并把测试率同乘足够小的数，齐次消去率因子后撤掉背景。它保留原来远处的源与固定的根。$F(z)/F(l)$ 在 $V$ 一致有上界。对实际二点树，取 $l$ 或 $V$ 中任一点 $x$，Cauchy–Schwarz 及固定倍半径的平方壳比较给 $\sum_{z\in V}G_\Gamma(x,z)k_v(z)\le C B_R$。固定树时有 $C S_R$ 上界：把 $G(x-z)$ 上盖为轴向单调的无穷范数径向函数，截到包含 $V-x$ 的固定倍半径。两份径向阶梯函数的平移乘积和在同心时最大，这由两个立方体交集的格点数直接得到。同心时用 $G(w)\ge q(|w|_1)$，把格点按固定倍数向内缩放，即可换回 $S_R$。故 (4) 至多为 $(C m^2 H_R)^m$，其中实际树 $H_R=B_R$、固定树 $H_R=S_R$。[原图全阶占据矩 OM1–OM2](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-all-occupation-moments.md) · [本单元的有限图延拓](separated-retarded-bound.md)

## 对实际分离质量取条件平均

以上给 $\|{\bf1}_{\mathcal A}(Y_1+Y_2)\|_m\le C m^2 H_R$，在事件外将两变量置零。若 $b>0$，取 $m=\max(1,\lceil\log(1/b)\rceil)$，条件均值至多 $b^{-1/m}C m^2H_R\le C H_R\ell(b)^2$。由 (3) 及 Jensen，(2) 的末项至少为 $(1-s)^{C H_R\ell(b)^2}$。因此除整个积分外，还得到初始阶段的显式下界

$$
D'_R(s)\ge c\,|V|\pi h_R\,\tau_R
        (1-s)^{C H_R\ell(\tau_R)^2}. \tag{5}
$$

用 $\int_0^1(1-s)^x ds=1/(1+x)$，再用[独立树损失到原四区的比较](native-fk-cut.md)，得到 (1)。整个论证没有假设双电流满足 FKG，亦不要求在降温前后保持同一抽样律。要由此得到常数下界，还需关于临界分离记录的原概率或实际候选边占据量的更强输入。
