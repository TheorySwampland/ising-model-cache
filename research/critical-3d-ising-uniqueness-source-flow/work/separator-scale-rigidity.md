# 平面删键排除临界磁化率的缓增长长区间

取三维最近邻 Ising 在 $\beta_c$、零场的无限自由态。记 $G(x)=E\sigma_0\sigma_x$，$q(k)=G(ke_3)$，$\chi_R=\sum_{|x|_\infty\le R}G(x)$，$J_R=\sum_{0\le k\le R}(1+k)q(k)$，$D_R=RJ_R/\chi_R$。以下半径容许一切实数。存在模型常数 $C<\infty$、$\epsilon>0$，使
$$
   \sup_{R\ge1}D_R\le C,\qquad
   \chi_r/\chi_R\le C(r/R)^{1+\epsilon}\quad(1\le r\le R),\qquad
   q(\lfloor R\rfloor)\asymp\chi_R/R^3 .                            \tag{1}
$$
所以此前[尖锐平面方差判据](sharp-plane-scale-criterion.md)的有界分支对原模型全程成立。每一枚真实体场切线都有坐标平面均方迹，同一列的原尖层以全部固定混合矩趋于这些迹，没有额外平面白噪声。原归一磁化场不可能有纯白切线。此结论及下列 $\chi_R\ge cR^{3/2}$ 只需原格耦合、已发表的二点比较及折叠输入。再接入相邻单元的折叠壳定理，可加强为
$$
           \frac{\chi_R}{R^{3/2}}\longrightarrow\infty,\qquad
          \inf_{R\le |x|_\infty\le2R} R^{3/2}G(x)
                          \longrightarrow\infty .                    \tag{2}
$$
最后两个发散结论继承折叠壳定理的仓内证明状态。(1)–(2) 均无需假定正则变化，亦未断定严格超过 $3/2$ 的磁化率下增长指数。

## 一个平面预测若失去信号，两侧必须脱耦

取任一固定实 $f\in C_c^\infty(\mathbb R^3)$，写 $X_R(f)=b_R\sum_x f(x/R)\sigma_x$，$b_R^2\asymp(R^3\chi_R)^{-1}$。以 $P_\Pi$ 表示原态 $L^2$ 到 $\Pi=\{x_3=0\}$ 上全部单自旋的闭线性张成的投影。证明
$$
    D_R\longrightarrow\infty\quad\Longrightarrow\quad
                \|P_\Pi X_R(f)\|_2\longrightarrow0 .                \tag{3}
$$
记原结构因子为 $g(k)=\widehat G(k)$、$H(p)=g(pe_3)$。其在三维环面为非负可积密度。在小动量 $g(k)\asymp\chi_{1/|k|}$；所有 $1\le r\le R$ 有 $\chi_R/\chi_r\le C(R/r)^2$。这些到常数的界来自轴 Stieltjes 表示、Messager–Miracle-Solé 比较及格高斯窗，不需角向相对误差的速率。[原动量比较 (2)](relative-momentum-profile.md) · [Aizenman–Duminil-Copin，§5](https://arxiv.org/html/1912.07973v4#S5)

令 $k'\in\mathbb T^2$ 为平面动量，$S(k')=\int g(k',p)dp/(2\pi)$。平面线性统计的 Fourier 权只依赖 $k'$，故投影平方是把三维 Fourier 权按每个 $k'$ 的条件谱取平均后的平方积分。令 $u=R k'$、$v=R p$、$h_R(u,v)=g((u,v)/R)/\chi_R$、$F_R(u,v)=R^{-3}\sum_x f(x/R)e^{-i(u,v)\cdot x/R}$，则
$$
 \|P_\Pi X_R(f)\|_2^2=
 b_R^2 R^3\chi_R
 \int_{[-\pi R,\pi R]^2}
  \frac{|\int h_R(u,v)F_R(u,v)\,dv/(2\pi)|^2}
       {\int h_R(u,v)\,dv/(2\pi)}\,\frac{d^2u}{(2\pi)^2}.           \tag{4}
$$
$v$ 取 $[-\pi R,\pi R]$。三角多项式在平面谱测度的 $L^2$ 中稠密；也可只用等式的上盖方向。给定任意固定 $u$，对 $p\in[1/R,p_0]$，$|(u/R,p)|$ 与 $p$ 的比有只依 $u$ 的上下界，取固定小 $p_0$。于是 (4) 的分母在充分大 $R$ 上至少为
$$
  c_u(R/\chi_R)\int_{1/R}^{p_0}H(p)dp\ \ge c'_u D_R .
$$
最后积分与 $J_R$ 可比，由二幂环 $p\asymp2^{-j}$ 的贡献 $\asymp2^{-j}\chi_{2^j}$ 及轴壳求和；有限端项可吸收，因为临界 $\chi_R\gtrsim R^{4/3}$ 给 $J_R\to\infty$。[轴折叠前史](folded-susceptibility-excursion.md)

由滑动界及远离零动量的红外上盖，
$h_R(u,v)\le C[1+(|u|^2+v^2)^{-1}]$ 于整个元胞。Poisson 求和给 $|F_R|\le C_N(1+|u|+|v|)^{-N}$。对 $u\ne0$，(4) 的分子因而有逐点有限的共同上界，分母随 $D_R\to\infty$ 发散。对整个商用一次带权 Cauchy–Schwarz，上盖为 $\int h_R|F_R|^2dv/(2\pi)\le C_N(1+|u|)^{-N}(1+|u|^{-1})$。这个上盖在二维可积，元胞外延零。归一化前因子有界；支配收敛即得 (3)。这里保留了低切向动量，未把其点态无界的部分取上确界。

现在删去从 $x_3=0$ 到 $x_3=1$ 的全部法向键，记删后为 $Q'$、原态为 $Q$。它们是相应格自旋的二点矩阵。任一实格源 $w$ 有
$$
          w^T(Q-Q')w\le \|P_\Pi\textstyle\sum w_x\sigma_x\|_2^2 .    \tag{5}
$$
给出该输入的有限图依据。在零场有限自由图，设 $H_B$ 为标准 Bethe Hessian。$Q^{-1}-H_B$ 随每条铁磁键按二次型递增；其单键导数为删边图的负四点矩阵经 $Q^{-1}$ 合同后的正常数倍。该四点矩阵的半正定性来自任意带号磁场下两点协方差在零场取最大值的 Ding–Song–Sun 定理。对消失于删键的顶点覆盖 $F$ 的向量 $v$，$v^T(H'_B-H_B)v\le0$，从而 $v^TQ'^{-1}v\le v^TQ^{-1}v$。在 $w^T Q'w=\sup_v(2w^Tv-v^TQ'^{-1}v)$ 中限制到 $v_F=0$，即得 (5) 的有限图版本。[单键恒等式 (1)](bethe-residual.md) · [顶点覆盖变分界 (2)](line-defect.md) · [Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

先删有限多个穿面键，用其有限顶点覆盖，固定 $R$ 耗尽自由盒，有限覆盖协方差矩阵可逆；再以整平面投影上盖右端。增大有限删键集，由局部 DLR 及零临界自发磁化（删弱键后正边界磁化亦为零），极限为断开图的唯一 Gibbs 态，两侧独立。原图与断开图中非负权窗的各自内部方差损失均非负，由逐键 GKS。因此对支撑严格位于两侧的两枚固定非负光滑非零窗 $f_1,f_2$，(5) 给
$$
 2 E X_R(f_1)X_R(f_2)\le \|P_\Pi X_R(f_1+f_2)\|_2^2 .            \tag{6}
$$
取两个小球使其所有跨窗点对的格 $\ell^1$ 距离在 $R$ 内。MMS 给这些二点每个至少 $q(\lfloor R\rfloor)$，每个窗在一块正体积上有固定正下界。故沿**每条** $D_R\to\infty$ 的列，(3)、(6) 强制
$$
                  R^3 q(\lfloor R\rfloor)/\chi_R\to0.              \tag{7}
$$

## 从单宽脱耦到全尺度排除

MMS 逐层上盖 $\chi_{2R}-\chi_R\le C R^3q(\lfloor R\rfloor)$。由 (7)，存在固定 $M,R_0$，使每个 $R\ge R_0$、$D_R\ge M$ 都有 $\chi_{2R}/\chi_R\le 3/2$；否则可取一列 $D_R\to\infty$ 的反例。由于 $J$ 单调，
$$
                D_{2R}\ge \tfrac43 D_R\qquad(D_R\ge M,\ R\ge R_0).
$$
只要有一个这样的 $R$，它的全部未来 $2^j R$ 就保留该条件，给 $\chi_{2^jR}\le(3/2)^j\chi_R$。这与临界 $\chi_L\ge cL$ 矛盾（已有更强的 $L^{4/3}$ 下界）。故 $D_R$ 有界。前述[平面方差与历史指数的等价条件](sharp-plane-scale-criterion.md)立即给 (1) 的中式。再固定足够大的 $K$，使 $\chi_{KR}\ge2\chi_R$。外环的 MMS 上盖 $\chi_{KR}-\chi_R\le C_K R^3 q(\lfloor R\rfloor)$ 补出 $q\gtrsim\chi_R/R^3$，另一侧已由盒内计数得到。由此任意固定形状的两个相隔正距离的非负窗，在全部晚宽上的归一二点均有正常数下界。对 (7) 的一个定量而无小动量对数损失的证法，见[闭立方面的原格回归](closed-surface-susceptibility.md)。

## 临界振幅与纯幂规范

Duminil-Copin–Panis 原格折叠给 $\chi_R J_R\ge cR^2$。因 $D_R\le C$，有 $J_R\le C\chi_R/R$，故所有充分大实宽均满足 $\chi_R\ge cR^{3/2}$。该下盖及 (1) 的尖层性质无需边际改进树图。[临界折叠定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1)

若 $\chi_R/R^{3/2}$ 有有界子列，则相邻单元的[边际折叠壳轮廓 (1)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)经[有界振幅的前史 (1)–(2)](marginal-variance-and-plane.md)，要求对于同一子列及任一 $s>1$，$\sup_{1\le r\le R}(\chi_r/\chi_R)(R/r)^s\to\infty$。这与 (1) 的中式矛盾，给出 (2) 第一项；第二项由 (1)、MMS 的 $G(x)\ge q(|x|_1)$ 及固定倍径比较得出。相应的 $R^{-9/4}\sum_x\psi(x/R)\sigma_x$ 在每条趋晚宽度列上均不紧：其方差与 $\chi_R/R^{3/2}$ 可比，且原四矩至多为方差平方的三倍。这个结论专指 $\Delta=3/4$ 的固定纯幂规范。

每个真实体聚点的核在所有宏观半径 $s>0$ 满足
$$
 c\min(s^{-1},s^{-2+\epsilon})\le K_X(s)\le
         C\max(s^{-1},s^{-2+\epsilon}).
$$
确实其格上二点在 $sR$ 与 $\chi_{sR}/(sR)^3$ 可比，而 $\chi_{sR}/\chi_R$ 的两侧由 (1) 和滑动红外给出；归一后的分离点核沿同一列局部一致收敛。小球质量上盖排除了体白接触。各场的非接触质量谱均触及零：若有正质量隙，Yukawa 混合的远尾会以指数衰减，与上述统一幂下界矛盾。当前仍须选择这些无质量隙、有尖层迹的切线之间的协方差与高阶磁源响应。
