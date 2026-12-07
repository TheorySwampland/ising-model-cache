# 同一条磁平方记录在所有未来尺度的体积界

记 $R=2^j$，$h_j$ 是边长 $R$ 的格立方体平均自旋的方差，$T_j$ 为它的负四阶累积量，$d_j=T_j/h_j^2$。$h_j\asymp\chi_R/R^3$，而 $p_*=\liminf_j(-\log_2 h_j)/j$ 也等于轴向二点的对数衰减下指数。若所有实际磁化切向都是 Gaussian，则对每条从格距到 $R$ 有统一磁核上盖 $C(1+|x-y|)^{-b}R^b$（核已除 $h_j$）、$b<3/2$ 的尺度子列，有如下限制。取其任一联立聚点，记
$$
 H(D)=\lim_j h_{j+\log_2D}/h_j,\qquad s(D)=\lim_j d_{j+\log_2D}/d_j
                    \qquad(D=1,2,4,\ldots).
$$
各固定倍率的比可一起取极限。这个聚点满足
$$
                         \sup_{D=2^m,\ m\ge0}
                             \frac{D^3 H(D)^2}{s(D)}<\infty .        \tag{1}
$$
右端的有限常数可以依聚点。结合原小盒递推跨过平方控制暂时失去的区间，(1) 推出如下条件定理：
$$
  p_*<6/5\quad\Longrightarrow\quad
     \text{精确临界无限自由态的方差归一磁化场有非高斯标度子列}.     \tag{2}
$$
条件 (2) 允许两点没有正则变化，也允许其它真实尺度切向不满足平方核上盖。原模型的精确 $p_*$ 尚未确定。[原块规范、同步尺度紧性与各相邻尺度比](irregular-wick-amputation.md) · [跨记录的实际四磁质量及标量计数](strict-record-gap-drift.md)

对题面预先固定的任一光滑紧支、非负非零探针 $\varphi$，令 $Y_R=M_R(\varphi)/\sqrt{\operatorname{Var}M_R(\varphi)}$。本文用立方平均定价的 $d_j$ 与 $3-EY_{2^j}^4$ 一致可比：四点按已有四槽 Hölder 的有限平移覆盖在 $\varphi$ 与立方体之间换包络，二点用相同覆盖与方差三角不等式。格平移取整数即可。因此下文若在一串记录上得到 $\limsup d_j>0$，再取子列就为这个固定的 $\varphi$ 给出常数缺口，场紧性及矩传递直接适用。[既有的四槽平移覆盖 (2)](fractional-retarded-defect.md#从原四端建立齐次一阶极限) · [方差归一与子列的共同题面](../../../sidecar/history/20261201-unit-comment.md#两条路线都可引用的结果)

## 允许四枚磁根合并时的正截肢

沿所选子列提取实际协方差 $C$ 与归一的首阶四点 $U$。尖端磁核穿孔收敛，平方行可积使格距接触消失，$C$ 具有非零正 Yukawa 质量表示。以 $F$ 表单位立方指标、$F_D=D^{-3}F(\cdot/D)$，立方体边界对四个单槽边际均是零集，来自共同平移与其余三槽的宽包络。故对 $U$ 可用这类指标，格点代换给 $U(F^4)=1$、$U(F_D^4)=H(D)^2s(D)$。用平滑包络可推得相同的固定常数比较。$H(D)$ 在这里表示**盒平均磁方差**。对一般有质量的切核，它与某个指定点 $C(De_1)$ 可以有不同的远距行为。[原四源和两点的同一归一](strict-record-gap-drift.md#原尺度上的两种增量) · [穿孔紧性与协方差质量表示](positive-shell-jump.md#原两点的径向表示)

在有严格磁历史的每个记录上，直接用原格小盒递推与四叶振幅公式。前者用真八磁槽控制短回接；后者使四根同胞时只留下一个与外源及势均无关的常数 $\gamma\ge0$。对 $L=C^{-1}=P(-\Delta)$、$\mathcal T(q_1,\ldots,q_4)=\sum_i\int q_i\prod_{j\ne i}Cq_j$，有限稳定有号势的比较因而给出平移不变正 Radon 测度 $\widetilde V=L^{\otimes4}(U-\gamma\mathcal T/8)$。下面的体积比较只用这个带残量的版本。[真实格小盒 (1)–(8)](traceless-small-box-recursion.md) · [四根标量及稳定势公式 (1)–(2)](four-leaf-trace-compensation.md) · [正截肢 (5)](four-root-trace-residue.md)

## 去掉零动量并比较同一大盒

若 (1) 失败，选 $D\to\infty$ 使 $J_D=D^3H(D)^2/s(D)\to\infty$。对 $g\in C_c^\infty$ 非负、在单位球为一，令 $g^D(x)=g(x/D)$。由于 $a\mapsto a^3$ 递增，从属 Brownian 的 Dirichlet 型逐跳给 $\int (Lg^D)(g^D)^3\ge0$，扩散及杀灭项也非负。因此即使切核有杀灭，仍有
$$
 0\le \widetilde V((g^D)^4)
   \le U(|Lg^D|^4)
   \le C_g\,U(F_D^4)D^{12} P(D^{-2})^4
   \le C'_g D^3/J_D .                                               \tag{3}
$$
中间的四槽界先按 $D$ 倍的单位盒取上确界之和，原四点 Hölder 及有限个平移立方覆盖给每槽 $D^3U(F_D^4)^{1/4}$。Bernstein 表示使 $Lg^D$ 在这个盒范数中有上界 $C_g P(D^{-2})$。末式使用 $\widehat C(D^{-1}e_1)\asymp D^3H(D)$：对一个质量 $m$，半径 $D$ 球内的 Yukawa 质量正比于 $[1-(1+mD)e^{-mD}]/m^2$，与 $(D^{-2}+m^2)^{-1}$ 一致可比，$m=0$ 用连续值。归一立方的自重叠为有界帐篷权，在内球有正常数下界，以径向递减和固定倍球比较即得。此处不需要用远距单点读数从上控制体积。[一般逆核的格盒和范数 (8)–(13)](weak-scale-wick-amputation.md#非齐次逆协方差的增长矛盾)

共同平移分解 $\widetilde V=dx_1\,\nu(d(x_2-x_1),d(x_3-x_1),d(x_4-x_1))$。若 $\nu$ 非零，则它在某个相对有界球上有正质量，(3) 左端对所有大 $D$ 至少为 $c_gD^3$，故只能有 $\widetilde V=0$。由滑动红外或 Yukawa 表示，$H(D)\le C/D$。于是
$$
               U(F_D^4)=D^3 H(D)^4/J_D\longrightarrow0 .             \tag{4}
$$
令 $\Pi_D$ 为尺度 $D$ 的平滑低通，乘子在原点邻域为一。对紧光滑 $f$，$\Pi_D f$ 由正的、总质量有界的尺度 $D$ 快降包络支配。四槽格盒界将 $U(|\Pi_D f|^4)$ 支付给 (4)。$\mathcal T$ 中某个低通槽若带 $C$，其势至多为 $C_f H(D)\to0$；若是没有 $C$ 的那个槽，漫散的低通质量积分的其余三个势的积在无穷远趋零。这个论证对多于一枚低通槽也成立。在所有槽用 $C(I-\Pi_D)f_i$ 测 $\widetilde V=0$，该测试是 Schwartz 函数，因为 Stieltjes 乘子在穿孔动量上光滑。逐槽撤去低通后得到 $U=c{\cal T}$。[外腿零频的撤去](four-root-trace-residue.md#同一锥峰上的远尺度费用)

若 $c=0$，这与 $U(F^4)=1$ 矛盾。若 $c>0$，原二点在零外场达到最大保证 $U(f,f,g,g)\ge0$ 对一切实 $f$ 及非负 $g$ 成立。$\mathcal T$ 却违反它。取单位质量小团 $g_e$、$v=Cg_e$，用 $f=L[\chi(1+v)^{-1/2}]$ 作两枚有号磁源，得到 $\mathcal T(f,f,g_e,g_e)\le C-c_1\int g_e\log_+v\to-\infty$。这来自对称 Dirichlet 型中递减的 $(1+v)^{-1/2}$ 与递增的 $v^2(1+v)^{-1/2}$，截断 $\chi$ 选在 $v>1$ 的固定区域外。正 Yukawa 核使小团内 $\inf v\to\infty$，局部平方可积性控制远端截断。至此证明 (1)。[任意无接触正谱核的负 DSS 测试](trace-contact-dirichlet-test.md) · [截断与可积性 (6)](four-root-trace-residue.md#任意严格切核上的-dss-检验)

## 对全部尺度的下指数约束

记 $x_j=\tfrac32j+\log_2 h_j$、$y_j=\log_2 d_j$、$\alpha=3/2-p_*$。式 (1) 正是记录间计数所需的输入 (4)；该稿的原格小盒比较 (2) 已包括中间尺度失去平方控制的情形。对 $x_j-\delta j$ 的前缀最大记录直接用其 (5)，得到
$$
               2\alpha\le(3/2+\delta)b,\qquad
               \alpha\le\delta b+\tfrac12(1-b),
$$
其中 $b$ 是长记录间隔的时间比例。令 $\delta\downarrow0$ 即得全 Gaussian 时 $p_*\ge6/5$。[长间隙与记录的完整量词 (2)–(5)](strict-record-gap-drift.md#有无回到记录的两部分时间)

事实上，固定任一 $0<\delta<\min(\alpha,(5\alpha/2-3/4)/(\alpha+1/2))$。若只在该 $\delta$ 的全部前缀最大记录上有 $d_j\to0$，四阶余项比较及矩紧性就使所有这些记录的场切向都是 Gaussian。它们所在紧集中的每个固定比率环上都有严格平方磁历史，在短间隙的平稳极限上仍给 (1)。跨长间隙使用的 (8) 不需要其内部的场高斯，且终点 $y_N\le C$ 始终成立。因此上面两个不等式已经给 $\alpha(5/2-\delta)\le3/4+\delta/2$，与所选 $\delta$ 冲突。于是在这些实际记录上 $\limsup d_j>0$。提取 $d_j\ge c$ 的同一严格平方可积子列即可用固定的真实中心化双交换子检出。[记录与长间隙的完整量词 (2)–(5)](strict-record-gap-drift.md#有无回到记录的两部分时间)
