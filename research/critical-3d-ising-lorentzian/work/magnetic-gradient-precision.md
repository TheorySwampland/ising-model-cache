# 有向时间差的弱精度、完整位表与四个分离磁源

在精确临界原无限自由态写 $M_R(f)=b_R\sum_x f(x/R)\sigma_x$、$\chi_R=(R^3b_R^2)^{-1}$。沿第三轴取原报告 $Z_e=\sqrt t\,d_e+\xi_e$，$d_e=\sigma_{e^+}-\sigma_{e^-}$，$\xi_e$ 是逐键独立的标准高斯。每个 $Z_e$ 只是将同一份有噪时间差乘以 $\sqrt t$。

* 保留跨越一张完整无限空间切面的全部原始实数报告，允许对它们作任意联合非线性预测。解释固定软磁化的方差至多为 $C_f t\sqrt{\chi_R/R}\sqrt{\log(2+R)}$。因此在 $t^3\chi_R$ 有界时仍留下原方差加 $o(1)$ 的均方误差。这适用于任意固定磁化形状及全部临界尺度。
* $t^3\chi_R\to0$ 时，全格原始实数报告中，所有固定直径局部函数之和的最优均方投影趋零。这允许每项是任意 Borel 函数，各项重叠，系数随位置、尺度改变。$t^3\chi_R\to\infty$ 时，已知有限直径的三次读数即可完全重建。[原三次重建](magnetic-gradient-reconstruction.md)
* 将连续的两段报告确定性地压成一位，在包含源的固定宏观窗内给出整张位表。其**所有联合非线性预测器**的解释方差与 $\min\{1,t^3\chi_R\}$ 同阶，目标取题面参考磁化或任一方差有正下界的固定磁化。强端的误差趋零。上界通过逐位条件方差比较和真实自旋的单点影响给出。
* 在 $t^3\chi_R\to\tau\in(0,\infty)$ 时，四个互异宏观窗里的位平均可检测**指定的四枚分离原磁源**的 Wick 亏额。将最佳线性回归的余项配到三枚报告的 Wick 三次，再按原二点和已知的噪声方差解一个四维线性方程，该读数与所指定的裸四点之差趋零。整个非线性是否能利用散布于任意远处的未压缩实数报告提前恢复，仍属开放。

## 原始报告中任意固定直径的非线性

令 $\mathcal A_m$ 为所有局部报告函数之和在真实 $L^2$ 中的闭线性空间，每项所用的格边集直径至多固定 $m$。先只准使用 $BR$ 内的报告边 $E_R$，其中 $B$ 为固定有界格窗。对 $M=M_R(f)$、$0<t\le1$ 有

$$
  \|\Pi_{\mathcal A_m}M\|_2^2
   \le C_{m,B,f}\left[t\sum_{e\in E_R}|\langle M d_e\rangle|^2
                                  +t^3\chi_R\right].                    \tag{1}
$$

第一项中的和一致有界。全部最近邻有向时间差的协方差算子由原格红外界一致上盖，因为 $|e^{ik_3}-1|^2\widehat G(k)\le C$。因此从时间差族到 $L^2$ 的合成算子及其伴随的平方范数至多 $C$，可用于 $\|M\|_2=O_f(1)$。这里没有对原磁场作高斯假设。

取任一这样的有限和 $F$。把它换成在 $Z\mapsto-Z$ 时的奇部，保持与 $M$ 的内积并使范数只减。在纯噪声的乘积律 $\varphi$ 下对 $F$ 作 Hoeffding 正交分解 $F=\sum_{A\ne\varnothing}F_A$。每项关于其参数集 $A$ 的每一枚噪声单独积分都为零，而且某原局部函数的支撑须包含 $A$。各 $F_A$ 均是奇函数。有限和可从各有限维 $L^2$ 的读数开始，最后再取闭包。

对真实输入，有一个无需限制 $R$ 的反向范数估计

$$
              \|F\|_{L^2(Z)}^2\ \ge\ c_m
                              \sum_A\|F_A\|_{L^2(\varphi_A)}^2 .       \tag{2}
$$

确实，给定全部原自旋后，各报告是独立的移位正态。再按这个条件乘积律作同一支撑分解。其 $A$ 项只收到纯噪声展开中 $A'\supseteq A$ 的贡献。所有这样的 $A'$ 都位于以 $A$ 的某个端点为心的固定邻域。若邻域内原自旋全同号，则相关边的位移均为零。此时每个 $A'\supsetneq A$ 的额外坐标积分为零，条件分解的 $A$ 项精确为原 $F_A$，其条件平方范数也就是纯噪声范数。单点有限能量给这一局部事件与位置、体积无关的概率下界 $c_m>0$。按条件方差的正交和相加即证 (2)。不同的 $A$ 可以在不同事件上取这个下界。

在条件均值中将高斯移位密度按 Hermite 次数展开。对每个 $A$ 都有

$$
 E[F_A(Z_A)\mid\sigma]
    =\sqrt t\sum_{e\in A}\langle F_A,\xi_e\rangle_{\varphi_A}d_e
                      +r_A(\sigma),\qquad
    \|r_A\|_\infty\le C_m t^{3/2}\|F_A\|_{\varphi_A}.                 \tag{3}
$$

移位向量长至多 $2\sqrt{t|A|}$。从总阶三开始的移位密度的平方范数由 $\sum_{k\ge3}(4t|A|)^k/k!$ 上盖，偶次数与 $F_A$ 正交。只有 $A=\{e\}$ 时一次项才可能非零，故这组系数的平方和由 (2) 控制。

$r_A$ 是固定邻域的奇自旋函数。将其作有限 Walsh 展开，每一个奇单项式与任一 $\sigma_y$ 的相关都由 $C_m G(y-z_A)$ 上盖，其中 $z_A$ 是 $A$ 的一个锚点。可在固定邻域选边链将该单项式的奇标签切换成 $z_A$，高温奇偶展开的权比至多 $(\tanh\beta_c)^{-C_m}$。因而 $|\langle M r_A\rangle|\le C_m t^{3/2}\|F_A\|_{\varphi_A}\, b_R\sum_y |f(y/R)|G(y-z_A)$。每个位置的锚点数至多 $C_m$，窗内单行和至多 $C_{B,f}\chi_R$。在 $O_B(R^3)$ 个位置求平方，$b_R^2R^3\chi_R^2=\chi_R$。结合 (2)、(3) 和 Cauchy–Schwarz 即得 (1)。[原有限奇邻域的换源与行和](local-spin-projection.md)

弱端的消失结论还能对**全格**的 $\mathcal A_m$ 取上确界。沿任一协方差收敛子列，在 $M$ 的放缩 Fourier 形状乘一枚光滑紧截断，使其支撑 $K$ 远离三个坐标面，所得磁化记为 $M_K$。这些截断可使 $\limsup_R\|M-M_K\|_2$ 任意小，因为原谱聚点关于 Lebesgue 绝对连续，原格每单位放缩动量盒的谱质量一致有界，光滑测试的 Fourier 尾快速衰减。在 $K$ 上，$\sup\widehat G(k/R)\le C_K\chi_R$ 来自原格单坐标谱比和局部谱收敛。[原格穿孔紧动量区的局部一致谱界](microscopic-shell-prediction.md#放缩后格点逆谱的一致上界)

对任一固定局部奇单项式 $O$，$M_K$ 写成格权 $v$ 的自旋和。由联合平移谱的矩阵正性及 Plancherel，

$$
 \sum_z|\langle M_K\,O_z\rangle|^2
       \le \sup_{k\in K/R}\widehat G(k)\,
                    \operatorname{Var}\!\left(\sum_z v_z O_z\right)
       \le C_{K,O,f}\chi_R .                                         \tag{4}
$$

具体地，$\sigma,O$ 的交叉谱对 Lebesgue 的密度模平方至多为 $\widehat G$ 乘 $O$ 的谱密度的绝对连续部分。后一方差一致有界，因为 $v$ 有固定 Schwartz 形状的 $b_R$ 倍包络，而两端切换有限边链给 $|\langle O_x O_y\rangle|\le C_O G(x-y)$。用有限 Walsh 基逐项将 (4) 代入 (3)，锚点可遍及全格，(1) 的右边上盖相应变为 $C_{K,m,f}(t+t^3\chi_R)$。先取弱精度极限，再撤去 $K$。任一原子列都可进一步使协方差收敛，故全尺度结论成立。逐个固定 $m$ 做对角选择，也允许某一充分缓慢发散的局部直径。

## 每两段报告只保留一位

依原三次重建取固定格距 $d$，使 $2G(de_3)+G(2de_3)<1/2$。记 $L=2d$，各横列在 $x_3\equiv0\pmod L$ 处开始一组，锚点集合记为 $\Lambda$。令 $U_x,V_x$ 为两段各 $d$ 条实际 $Z$ 报告之和除以 $\sqrt d$，令 $z_0$ 为 $|N(0,1)|$ 的中位数。每组保留一个确定性可读的符号

$$
  W_x=\operatorname{sgn}(|U_x|-z_0)\operatorname{sgn}(V_x).
$$

令 $a,b,c$ 为该组的三个原端自旋，$q_x=(b-a)^2(c-b)/8\in\{-1,0,1\}$。条件于自旋，所有 $W_x$ 相互独立，且有逐格恒等式

$$
 E[W_x\mid\sigma]=k_t q_x,\qquad
 k_t=\left[2P\{|N+2\sqrt{t/d}|>z_0\}-1\right]
              \left[2P\{N+2\sqrt{t/d}>0\}-1\right]\asymp_d t^{3/2}
                                                                    \tag{5}
$$

于 $0<t\le1$，其中 $N$ 为标准正态。真段差只有 $0,\pm2$。第一项的条件均值在零差为零，在另外两值相同且严格正。平移量为 $\mu$ 时，绝对值超过 $z_0$ 的概率等于 $1/2+z_0\varphi(z_0)\mu^2+O(\mu^4)$，此处 $\varphi$ 为标准正态密度。第二项为正且一次起始。各段噪声没有重叠，给出 (5)。未增加独立随机化或额外观测。

在磁化规范下，$q_x=(c-b+a-abc)/4$ 的磁系数为 $\lambda=(1-\lambda_{\{0,de_3,2de_3\}})/4>1/8$。在观测盒中包含 $f$ 的支撑及两段格距的余量。置

$$
 Y_R(f)=\frac{L b_R}{k_t\lambda}\sum_{x\in\Lambda} f(x/R)W_x,
 \qquad \bar Q_R(f)=E[Y_R(f)\mid\sigma] .
$$

局部奇投影定理允许周期系数 $L{\bf1}_{\Lambda}$。此外 $b_R\sum f(x/R)(L{\bf1}_{\Lambda}-1)\sigma_x\to0$ 于均方，因为该周期差的 Fourier 频率均为非零的 $2\pi j/L$。将 $\widehat f$ 局限在这些移位的固定小邻域内，格红外上盖为常数，方差至多 $C b_R^2 R^3$；余部由固定光滑测试的快速 Fourier 衰减及 $\int\widehat G=1$ 支付。因此 $\bar Q_R(f)-M_R(f)\to0$ 于均方。所有固定高阶矩也可传递。在任意 $2m$ 枚局部奇单项式的联合矩里，将每一簇的奇标记切换至其锚点，总权比损失至多 $(\tanh\beta_c)^{-C_d 2m}$，重叠的边取模二即可。故带绝对值系数的联合矩上界归结到原正磁源的 $2m$ 阶矩。在固定高阶一致可积性下再使用均方替换。[原 IIC 磁系数及其正下界](magnetic-gradient-reconstruction.md#一个三次局部读取)

条件独立给

$$
 E|Y_R(f)-\bar Q_R(f)|^2\le C_{d,f}/(k_t^2\chi_R),\qquad
 \operatorname{Cov}(M_R(f),Y_R(f))=\operatorname{Var}M_R(f)+o(1).
                                                                    \tag{6}
$$

因此 $k_t^2\chi_R\to\infty$ 时可完全恢复。只要 $\liminf\operatorname{Var}M_R(f)>0$，对全部大 $R$、任意 $0<t\le1$，单一线性位平均即可解释至少 $c_{d,f}\min(1,k_t^2\chi_R)$ 的方差。取直径 $m$ 足以包含这两段，(1) 也具有相同的三次下界，此外其一次项还可由普通线性回归读取到常数倍。确实，报告的协方差矩阵是 $I+t\,\operatorname{Cov}(d,d)$，该矩阵的谱位于 $[1,1+Ct]$。这样 (1) 给出了在有界宏观窗内全阶局部可加函数最优投影的匹配量级，上界还可截于 $\operatorname{Var}M$。

## 给出整张位表时的任意联合投影

对有界宏观观测窗内的所有 $W_x$，不作可加性、阶数或局部范围限制。目标为 $M=M_R(f)$。有

$$
       \operatorname{Var}E[M\mid(W_x)_{x\in\Lambda\cap BR}]
                  \le C_{B,d,f}\min\{1,k_t^2\chi_R\}.                 \tag{7}
$$

证明将每一位与一次真正的自旋揭示比较。设已有的其他观测为 $\mathcal H$，待比较的位 $W$ 在给出本组三枚端自旋 $S$ 后独立于 $(M,\mathcal H)$，且 $E[W\mid S]=kq(S)$、$|q|\le1$。在 $\mathcal H$ 下揭示这一位给条件均值平方的增量恰为

$$
     \frac{k^2\operatorname{Cov}(M,q\mid\mathcal H)^2}
          {1-k^2 E[q\mid\mathcal H]^2}
        \le k^2\operatorname{Var}(E[M\mid S,\mathcal H]\mid\mathcal H).
$$

因为 $\operatorname{Var}(q\mid\mathcal H)\le1-E[q\mid\mathcal H]^2$。右侧正是以独立概率 $k^2$ 公开三个端自旋、否则报空时的增量。逐位替换并将其余原位及其他已替换记录纳入 $\mathcal H$，证得完整位表被独立稀疏的实际端自旋揭示在均方预测意义下上盖。同一端被两组列入时保留全部位置信息。

固定已抽中的位置表，逐个揭其自旋。在此前任意固定符号下，下一点 $z$ 的符号改动使 $E[M]$ 的变化幅度至多 $2 L_z$，这里 $L_z=b_R\sum_y|f(y/R)|G(y-z)$。这是铁磁 Ising 的单点边界影响在零外场下最大，再用 GKS 上盖原零场二点。二元揭示的方差增量至多 $L_z^2$，重复点的增量为零。平均随机位置，便有 $k_t^2\sum_{x\in\Lambda\cap BR}\sum_{z\in S_x}L_z^2$ 的上盖。按 (1) 中的行和至多为 $C_{B,d,f}k_t^2\chi_R$。固定尺度可先在自由盒中使用再耗尽。[Ding–Song–Sun，定理 1.1](https://arxiv.org/abs/2107.09243) · [多次原自旋揭示的方差增量](sparse-channel-obstruction.md#逐点预测与全部原副本信息)

同一论证还控制随机条件方差本身。对有限个目标磁化及其任一固定 Lipschitz 函数 $g$，在改动已揭示的一枚符号时，对两种剩余自旋律取铁磁单调耦合。每一站的绝对自旋差期望等于其均值差，故两组磁化向量之差的期望范数由上面各目标 $2L_z$ 之和支付。这样 (7) 对 $g$ 也成立，常数再乘其 Lipschitz 常数平方。因此 $t^3\chi_R\to0$ 时，有限个软磁化的条件律与未观测律在每一枚有界 Lipschitz 测试上的差于均方趋零。对平方作固定 Lipschitz 截断，再由磁化的统一高阶矩撤去截断，可得

$$
 \big\|\operatorname{Var}(M_R(f)\mid(W_x))
                     -\operatorname{Var}M_R(f)\big\|_{L^2}\longrightarrow0 .
                                                                    \tag{7'}
$$

这里条件均值的平方也于 $L^2$ 趋零，由 (7)、条件 Jensen 及高阶一致可积性得到。

对窗内**未经压缩**的全部实报告，同一方法无条件给任意联合预测器以 $C_{B,f}\min(1,t\chi_R)$ 的上界。确实，条件于任一其他历史，待比较的单边只依赖 $d\in\{0,\pm2\}$。记其三种正态输出密度为 $p_s$、输入权为 $\pi_s$、$\bar p=\sum_s\pi_s p_s$。该报告解释的条件方差至多是揭示 $d$ 所能解释的条件方差乘

$$
 \sum_s\pi_s\int(p_s-\bar p)^2/\bar p
 \ \le\ \sum_{s,s'}\pi_s\pi_{s'}\!\left[\int p_s^2/p_{s'}-1\right]
 \ \le\ e^{16t}-1.
$$

第一步用中心化的 $E[M\mid d]$ 和 Cauchy–Schwarz，上式中间的不等式由 $1/u$ 的凸性给出。三种平移均值之差至多 $4\sqrt t$。以 $\min(1,e^{16t}-1)$ 的独立概率改报两端自旋再迭代即得。因而全实数表在 $t\chi_R\to0$ 时也无任意非线性收益。式 (7) 的 $t^3$ 使用 (5) 筛出的三阶信息。

## 一张无限切面的全部原始实报告

令 $\mathcal P$ 为原全格中从 $(\bar z,0)$ 到 $(\bar z,1)$ 的全部时间键，$\bar z\in\mathbb Z^2$。对任意固定实光滑紧支撑 $f$，全部 $R\ge2$ 及 $0<t\le1$ 有

$$
       \operatorname{Var}E[M_R(f)\mid (Z_e)_{e\in\mathcal P}]
             \le C_f\,t\sqrt{\chi_R/R}\sqrt{\log(2+R)}.               \tag{7a}
$$

先取关于 $\theta(\bar x,n)=(\bar x,1-n)$ 对称的有限自由盒。在正半格 $n\ge1$ 写 $u_x=(\sigma_x+\sigma_{\theta x})/2$、$v_x=(\sigma_x-\sigma_{\theta x})/2$。额外公开每一镜对上的乘积 $\sigma_x\sigma_{\theta x}$，记为 $\mathcal T$。给定 $\mathcal T$，$u,v$ 各有确定且互不交的非零域，两组符号是各自诱导子图上独立的零场铁磁自旋。成对的原键给 $2\beta_c(u_xu_y+v_xv_y)$，穿过镜面的键只给已经固定的 $\beta_c\sigma_x\sigma_{\theta x}$。因此 $\mathcal T$ 单独对 $M_R(f)$ 的条件均值为零。切面上的原报告则只有 $2\sqrt t\,v_{(\bar z,1)}+\xi_z$。

置 $a_y=|f(y/R)-f(\theta y/R)|$，$V=b_R\sum_{n_y\ge1}a_y v_y$。对 $z=(\bar z,1)$ 令 $L_z=E[v_zV\mid\mathcal T]\ge0$。$u$ 域对目标的均值始终为零。在给定的 $v$ 域中，对每个有效切面自旋应用前节的实数报告与独立揭示比较，揭示概率至多 $C t$。Ding–Song–Sun 用该域自己的零场磁腿上盖各次原自旋揭示的影响，目标系数取 $a_y$ 作绝对值包络。故任一有限切面边集 $\mathcal P'$ 的解释方差至多为 $Ct\sum_{z\in\mathcal P'} E L_z^2$，这里把切面边以其上端 $z$ 标记。

这些随机非负磁腿的均值有原二点表达式。耗尽对称盒后写 $m_z=\lim E L_z$，则

$$
 m_z=\frac{b_R}{2}\sum_{\bar y,n\ge1}a_{(\bar y,n)}
       [G(\bar y-\bar z,n-1)-G(\bar y-\bar z,n)] .
$$

横向 $\bar y$ 取遍 $\mathbb Z^2$。同时 $E\exp(c_f L_z^2)\le C_f$ 在有限盒、所有 $z$ 上一致。事实上 $|L_z|\le E(|V|\mid\mathcal T)$，而 $V$ 是原两半盒的有号软磁和，以系数绝对值的两点方差上盖其全部 Wick 偶矩即可。对具有这个尾界和均值 $m$ 的非负量，先在 $C_f\sqrt{\log(C_f/m)}$ 截断，再对尾部用指数矩，得二阶矩至多 $C_f m\sqrt{\log(C_f/m)}$，$m=0$ 作连续延拓。固定 $\mathcal P'$ 和 $R$ 后即可耗尽，实际有限个高斯报告的后验矩也收敛。后一点可先按参与格点的有限种自旋型写出联合密度，在紧报告窗上用正态混合正分母，再撤去有共同正态尾的外窗。由此只需完整原格上的 $m_z$。此步骤无需辨认无限随机诱导图在 $2\beta_c$ 的 Gibbs 态。

设 $a_R=b_R\chi_R/R$。有全横面可和的上盖

$$
                    m_z\le C_f a_R(1+|\bar z|/R)^{-3}.               \tag{7b}
$$

在 $|\bar z|\le C_fR$，沿 $n$ 分部一次。$a_{(\bar y,1)}\le C_f/R$，其相邻差的绝对值也至多 $C_f/R$。留下的二点在固定倍 $R$ 大小的体窗中一次求和，至多 $C_f\chi_R$。对于 $l=|\bar z|>C_fR$，$|\bar y-\bar z|\asymp l$ 且 $n\le C_f'R$。取占优的横向坐标 $i$，使其投影及两个面对角方向 $e_i\pm e_3$ 的投影都有固定比例 $l$。这些法向上二阶格差有 $C q(cl)/l^2$ 的上界，$q(l)=G(le_1)$，这是原坐标和面对角面的正转移矩界。该界也给垂直方向的二阶差。确实写 $H_w=T_w+T_{-w}-2I$，则

$$
       2H_{e_3}=H_{e_i+e_3}+H_{e_i-e_3}-2H_{e_i}-H_{e_3}H_{e_i}.
$$

最后一项只用三个相邻位置处已受控的 $H_{e_i}G$。从 $n=0$ 的法向对称性起，将 $H_{e_3}G$ 在至多 $n$ 层求和，得到 $|G(\bar y-\bar z,n-1)-G(\bar y-\bar z,n)|\le Cn q(cl)/l^2$。因 $q(cl)\le C\chi_R/(R^2l)$ 于这些远壳成立，求和 $O_f(R^3)$ 个 $y$ 即得 (7b)。[坐标与面对角法向的原谱差界](field-scale-orbit.md) · [远壳的滑动红外上盖](free-cylinder-variance.md)

对半径 $2^j R$ 的平面环逐项使用 (7b)，该环有 $O(2^{2j}R^2)$ 个点，而 $m_z$ 的上盖多出 $2^{-3j}$。二阶矩截断所增的因子至多 $C\sqrt{\log(2+R)+j}$，因为 $\chi_R$ 有固定正下界且红外给 $\chi_R\le CR^2$。由此 $\sum_z m_z\sqrt{\log(C_f/m_z)}\le C_f R^2 a_R\sqrt{\log(2+R)}$。先对各有限 $\mathcal P'$ 用这个界，再递增给出全平面，证得 (7a)。特别当 $t^3\chi_R=O(1)$ 时，$t\sqrt{\chi_R/R}\le C\chi_R^{1/6}R^{-1/2}\le C'R^{-1/6}$。同一中间精度在一个三维体窗已经能解释常数方差，而集中在一张无限切面的所有原始实数报告仍无法解释宏观磁化。

## 中间精度的最佳线性回归与裸四点

令 $k_t^2\chi_R\to s\in(0,\infty)$，按 (5) 这等于选在 $t^3\chi_R$ 的正有限窗口。沿任一原磁化场收敛子列，对于有限组固定源，原磁化 $X_R=(M_R(f_i))_i$ 与校准的位平均 $Y_R=(Y_R(f_i))_i$ 有联合极限

$$
      (X_R,Y_R)\ \Longrightarrow\ (X,Y),\qquad
      Y=X+\eta,\quad \eta\ \hbox{为独立于 }X\hbox{ 的中心高斯向量},\quad
      N_{ij}=E[\eta_i\eta_j]=\frac{L}{s\lambda^2}\int f_i f_j .
                                                                    \tag{8}
$$

给定原自旋，$W_x-k_tq_x$ 独立、有界，方差 $1-k_t^2 q_x^2$ 一致趋一。对任一固定线性组合先以 $\sqrt{L/R^3}$ 归一，最大单项趋零，条件方差趋于确定的 Riemann 和。条件特征函数的三阶余项之和为 $O(R^{-3/2})$，这给与原自旋的联合收敛。再乘上 $\sqrt{L}/(k_t\lambda\sqrt{\chi_R})$，使用 (6) 的磁化替换即得 (8)。条件 Hoeffding 指数界与 $\bar Q_R(f)$ 的固定高阶矩界使所有固定混合矩也收敛。这里的白噪声由报告误差产生，原 $X$ 的联合律保持原状。[相邻三次实读数的中间精度噪声](parity-assisted-magnetic-gradient.md#临界精度的独立白噪声)

取四枚非零、支撑两两有正距的光滑磁源 $f_0,f_1,f_2,f_3$。这时 $N$ 是正定对角阵。事实上即使 $R$ 尚未取极限，只要四组位的噪声支撑互不相交，条件独立就给

$$
 \kappa_4(Y_R(f_0),Y_R(f_1),Y_R(f_2),Y_R(f_3))
  =\kappa_4(\bar Q_R(f_0),\bar Q_R(f_1),\bar Q_R(f_2),\bar Q_R(f_3))
  =\kappa_4(M_R(f_0),M_R(f_1),M_R(f_2),M_R(f_3))+o(1).             \tag{9}
$$

第一式逐个子集的混合矩均精确分解，故适用于所有 $t>0$。第二式只用无噪声的均方替换和高阶一致可积性，误差与 $t$ 无关。中间窗口使 (9) 的四个实际输出同时有一致有界的高阶矩。

还有一个扣去最佳线性预测的检验。令 $C=\operatorname{Cov}(X)$，$A=C(C+N)^{-1}$，取 $w^{\mathsf T}=e_0^{\mathsf T}(I-A)^{-1}$。因 $I-A=N(C+N)^{-1}$，这里不需要 $C$ 可逆。原有限尺度用实际二点矩阵确定 $A_R=\operatorname{Cov}(X_R,Y_R)\operatorname{Cov}(Y_R)^{-1}$，充分大 $R$ 时可逆的是 $\operatorname{Cov}(Y_R)$，且 $A_R\to A$。记

$$
 T_R=Y_{1,R}Y_{2,R}Y_{3,R}
       -\sum_{\{i,j\}\subset\{1,2,3\}}\operatorname{Cov}(Y_{i,R},Y_{j,R})Y_{k,R},
 \qquad \{k\}=\{1,2,3\}\setminus\{i,j\}.
$$

则在实际原磁化及这四枚实际报告上，

$$
 E\!\left[w^{\mathsf T}(X_R-A_RY_R)T_R\right]
       -\kappa_4(M_R(f_0),M_R(f_1),M_R(f_2),M_R(f_3))
           \longrightarrow0 .                                       \tag{10}
$$

证明用 (8) 的混合矩收敛。在极限中，对 $T$ 的每一个向量配对，减除三种二点积后只剩相应四阶累积量。独立高斯 $\eta$ 使 $\kappa_4(X_\ell,Y_1,Y_2,Y_3)=\kappa_4(Y_\ell,Y_1,Y_2,Y_3)=\kappa_4(X_\ell,X_1,X_2,X_3)$。因而 $E[(X-AY)T]$ 是 $I-A$ 作用在这四个四阶量组成的向量上。左乘上述 $w^{\mathsf T}$ 即只留下第零项。

特别地，把 $T_R$ 加入原四枚 $Y_{i,R}$ 的线性空间，可以使目标 $w^{\mathsf T}X_R$ 的解释方差在原最佳线性值上至少增加 $|E[w^{\mathsf T}(X_R-A_RY_R)T_R]|^2/E[T_R^2]$，只在分母非零时取此比。分母在该窗口有固定上界。反向，若 (10) 的带号读数有非零聚点，所指定的四个分离原磁源本身就有同一四点缺口。各系数只读二点和可校准的噪声。位表在中间精度对普通磁化已有常数相关，这单独仍与 $X$ 高斯相容。要借时间差回答原题，尚需对 (9) 或 (10) 的分离读数取得与尺度无关的严格下界。

## 原实数整表的最优非线性首项

取任一有限报告边表，写 $d=(d_i)_i$、$K=E[dd^{\mathsf T}]$、$c=E[dM]$、$Z=\sqrt t\,d+\xi$。令 $\mathcal D(t)=\operatorname{Var}E[M\mid Z]$，$\mathcal D_{\rm lin}(t)=tc^{\mathsf T}(I+tK)^{-1}c$。对**未经压缩的全部报告**，固定源及边表后有

$$
 \lim_{t\downarrow0}
  \frac{\mathcal D(t)-\mathcal D_{\rm lin}(t)}{t^3}
      =\frac16\sum_{i,j,k}\mathcal K_{ijk}^2,\qquad
          \mathcal K_{ijk}=\kappa_4(M,d_i,d_j,d_k).                  \tag{11}
$$

该张量是裸四阶磁累积量在三个槽各取一次真实格时间差。求和包含相同、相邻和分离的格边。为证 (11)，用标准高斯输出律作参考，记实际输出密度为 $p$、插入 $M$ 后的密度为 $n$。它们分别是 $\exp(\sqrt t\,z\cdot d-t|d|^2/2)$ 的原期望及乘 $M$ 的原期望。对标准正态的各阶 Wick 张量记为 $H_j(z)$，冒号表示张量全收缩。按原翻号奇偶展开，

$$
 p=1+\tfrac t2 K:H_2+O(t^2),\qquad
 n=\sqrt t\,c\cdot z+\tfrac{t^{3/2}}6 E[M d^{\otimes3}]:H_3+O(t^{5/2}).
$$

余项成立于每个固定有限 $L^a$ 高斯范数。固定边表时信号有界，且 Jensen 给 $p\ge\exp[-tE|d|^2/2]$。展开 $n/p$，将一次 Hermite 与二次 Hermite 的乘积拆成三次及一次。一次部分恰是最佳线性系数 $\sqrt t\,c^{\mathsf T}(I+tK)^{-1}z$ 到 $t^{3/2}$ 为止的展开，剩下 $t^{3/2}\mathcal K:H_3/6+O_{L^2}(t^{5/2})$。改用实际输出密度所带的权仍给同一主项。三阶 Wick 等距式 $\|\mathcal K:H_3\|^2=6\|\mathcal K\|_{\rm HS}^2$ 即得 (11)。该展开的余项常数允许依赖报告边数。

在覆盖固定 $f$ 的三维体窗中，(11) 的系数本身至少为 $c_f\chi_R$，若 $\liminf_R\operatorname{Var}M_R(f)>0$。令 $D_{1,x},D_{2,x}$ 为 (5) 中两段**无噪真实**时间差之和，则 $D_{1,x}^2D_{2,x}=8q_x$。在 $b_R\sum_{x\in\Lambda} f(x/R)\kappa_4(M,D_{1,x},D_{1,x},D_{2,x})$ 中，Wick 减项是 $M$ 与固定系数的两种局部段差的磁窗配对，其极限为零，因为每种段差的局部磁系数为零。余下为 $8\lambda\operatorname{Var} M/L+o(1)$。对这些 $O_f(R^3)$ 个位置作 Cauchy–Schwarz，再将每段差拆为固定 $d$ 个格边。不同组的边集合不交，故完整三边张量的平方和至少为 $c_f/(R^3b_R^2)=c_f\chi_R$。这给最优非线性信息曲线的三阶系数一个真实格点来源。

不用取 $t\downarrow0$ 也能提取其分离部分。为抵消最佳线性回归在目标上引入的四阶量，设 $\widetilde M=M+t c^{\mathsf T}d$，它与 $M$ 的均方范数距离至多 $C_f t$，来自 $\|K\|_{\rm op}\le C$ 和 $\|c\|_2^2\le C\operatorname{Var}M$。$\widetilde M$ 对 $Z$ 的最佳线性系数逐格精确为 $\sqrt t\,c$。对任一实对称三阶张量 $B$，令 $T_B$ 为 $B$ 作用于三份 $Z$ 的三次积后按实际二点作 Wick 减除。则

$$
 E[(\widetilde M-\sqrt t\,c^{\mathsf T}Z)T_B]
                        =t^{3/2}(B:\mathcal K).                       \tag{12}
$$

这是因为线性残差恰为 $M-\sqrt t\,c^{\mathsf T}\xi$，独立正态噪声对四阶累积量无贡献。允许 $B$ 只在三组彼此宏观分离的边上取值，或在指定格距以上取值。令 $\mathcal S$ 为所准许的任一张量线性子空间。将这些三次读数都加入最佳线性预测，所得对 $\widetilde M$ 的额外解释方差为

$$
 \sup_{B\in\mathcal S,\ B\ne0}
       \frac{t^3 |B:\mathcal K|^2}
            {\|T_B-\Pi_{\rm lin}T_B\|_2^2}
            \ \le\ \frac{t^3}{6}\|\Pi_{\mathcal S}\mathcal K\|_{\rm HS}^2 .
                                                                    \tag{13}
$$

分母至少为 $6\|B\|_{\rm HS}^2$，因为给定整个原自旋场以后，三阶纯噪声部分仍为 $B:H_3(\xi)$，减去任何线性报告都保存这部分。式 (13) 允许三枚报告的距离及张量秩都随 $R$ 增长。局部读数足以令 (11) 的系数发散，还没有证明它的分离部分能让 (12) 在有界均方成本下有正常数读数。

对长度为 $n_E$ 的未压缩报告表，另有一个统一弱区。只要 $t\sqrt{n_E}\to0$，$\mathcal D(t)\to0$ 对原规范固定软磁源成立。取独立的第二份 $(M',d')$、$Q=d\cdot d'$。原最近邻模型的时间梯度 Gaussian domination 给 $E e^{zQ}\le e^{C n_E z^2}$，因为给定 $d'$ 后其平方范数至多 $4n_E$。该界可先用于包住报告的周期膜再作自由横截面耗尽，传到完整临界态。[真实时间差的指数界，式 (3)](gradient-film-weak-precision.md#有时间梯度耦合时仍可逐域去掉交换缝)

于是 $\int(p-1)^2d\varphi=Ee^{tQ}-1=O(n_Et^2)$。同时 $\int n(z)^2d\varphi=E[MM'e^{tQ}]$，此处 $n(z)$ 表示插入磁源的密度。常数项及二次项因单副本翻转为零，一次项为 $t\sum_i c_i^2\le C_f t$。三次后的总余项由 $C_f(t\sqrt{n_E})^3$ 上盖，使用 $Q/\sqrt{n_E}$ 的上述次高斯矩以及 $M,M'$ 的一致四矩即可。于 $p\ge1/2$ 将 $\int n(z)^2/p(z)$ 由两倍平方积分支付。于 $p<1/2$，真实输出的该事件概率为 $O(n_Et^2)$，条件 Jensen 和 $E M^4\le C_f$ 将该部分上盖于 $C_f t\sqrt{n_E}$。

对任一有一致四矩的中心化目标 $J$，可直接用 $|E[JJ'(e^{tQ}-1)]|\le E[J^2]\|e^{tQ}-1\|_2=o(1)$ 代替奇偶展开，坏密度部分仍以同一方法处理。故在三维宏观盒，将此项与 $t\chi_R\to0$ 时对 Lipschitz 目标的稀疏揭示上盖合并，当 $t\min(\chi_R,R^{3/2})\to0$ 时，未经压缩的全部实报告也保留式 (7′) 的随机条件方差结论。只加 $t^3\chi_R\to0$ 于完整三维实报告表时还有更大的精度区间待判定。
