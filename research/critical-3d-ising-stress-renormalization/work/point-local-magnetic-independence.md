# 收缩到一点的全部原自旋信息与宏观磁场独立

固定[任一实际方差归一磁子列](../input/foundation.md)。球心取原点，半径用物理单位，$\mathcal F_{R,s}=\sigma(\sigma_z:|z|\le sR)$ 读球内的全部原自旋。对每个支撑离原点固定正距的光滑紧支窗 $f$，有
$$
 \limsup_R\|\mathbb E[X_R(f)\mid\mathcal F_{R,s}]\|_2\le C_f\sqrt s
                         \qquad(0<s<s_f).                              \tag{1}
$$
这里允许任意次数的非线性预测以及磁极限未保留的微观数据。若正则质量谱有非零有限总质量，且 $(K*f)(0)\ne0$，则左侧的下极限也至少为 $c_f\sqrt s$，包括带有独立白接触的实际切线。

对这些远窗的任意固定 $n$ 磁积 $P_R$（各窗可彼此重叠），还有
$$
 \limsup_R\|\mathbb E[P_R\mid\mathcal F_{R,s}]-\mathbb EP_R\|_2
       \le C_P\sqrt{s}\,(1+|\log s|)^{(n-1)/2}.                       \tag{2}
$$
有界 Lipschitz 磁柱只付 $C\sqrt s$。因而给定任意 $s_R\downarrow0$，任一由 $\mathcal F_{R,s_R}$ 可测的紧随机量，与整条宏观磁场的每个联合子列极限都是独立耦合；这里也允许磁窗穿过球心。对单次有号混合读数，任何 $p>1$ 的一致普通 $L^p$ 预算均使中心化配对趋零。例如在实际两磁实验中要把有非零读数的局部应力密度压到一点，即使只校准一对**固定**远窗，其普通 $L^p$ 范数也须发散。这个结论补充[整片平板在两磁平移族上的推断](separated-slab-translation-cost.md)与[有号线性磁槽的容量](magnetic-interface-capacity.md)。

## 从六张原格面辨认同一质量测度

先固定 $s$。取任意实 $J_R$，支于球内，$\|J_R\|_2\le1$。对 $\ell_R(f)=\mathbb E[J_R X_R(f)]$ 可在所给子列继续提取，使其在全部测试上收敛至分布 $\ell$。这是 Cauchy–Schwarz、原磁二点的共同半范数及可数稠密性。下面的界对所有这样的 $\ell$ 一致。设切线二点为 $c\delta+K$，$K=\int G_m d\rho(m)$，采用 $G_m(x)=e^{-m|x|}/(4\pi|x|)$。

对三条坐标轴分别取正负方向 $n$，在高度 $x\cdot n=2s$ 处取最近的原格面，记其反射为 $\Theta_R$。若 $u$ 严格支于面的远侧，[临界无限格层的 Markov 分解](parallel-shear-seam.md)给
$$
 |\ell_R(u)|\le\|\mathbb E[X_R(u)\mid\text{整张格面}]\|_2
                =\langle X_R(u)X_R(\Theta_Ru)\rangle^{1/2}.
$$
两侧有正距，原白接触不进入极限的反射内积。由[单磁质量纤维表示](plane-magnetic-mass-resolution.md)，$\ell$ 在该开半空间上是一只连续单磁 OS 泛函，范数至多一。在切向动量 $p$、质量 $m$ 的直积分中以一只向量代表它，必要时把闭单磁空间等距嵌入直积分。对距切面 $d>0$ 的点 $y$，其单磁向量在纤维内为平面波乘 $e^{-dE}$，$E=(|p|^2+m^2)^{1/2}$，测度为 $d^2p/[(2\pi)^2 2E]$。将这个点向量与泛函的纤维作内积，记为 $b_n(y,m)$。于是 $\ell$ 在该半空间有逐点代表 $\int b_n(y,m)d\rho$；对任一质量区间 $I$，
$$
   \int_I |b_n(y,m)|\,d\rho
        \le \left(\int_I\frac{e^{-2dm}}{8\pi d}\,d\rho\right)^{1/2}.   \tag{3}
$$
所有点导数在严格内域也有同类界，可缩小缓冲来吸收 $E$ 的固定幂。六个方向均只用原格坐标反射。

在任两半空间的交中，$\ell$ 的两个逐点代表相等，因为作为分布相等，且各自在内部实解析。纤维平面波满足 $\Delta_y b_n=m^2 b_n$。所以对任意 $k\ge0$，测度 $b_n(y,m)d\rho$ 的 $2k$ 阶质量矩都是 $\Delta_y^k\ell(y)$。由 (3) 及缓冲，两种有号测度均有某个正指数绝对矩。将差偶延拓到全质量实轴，其 Fourier 变换在条带内解析且零点的全部 Taylor 系数为零，故测度相同。因此六个密度可在外域黏合为 $b(y,m)$。具体可先在交域的可数稠密点选共同 $\rho$-满测集，再以每一纤维的内部连续性延拓；点导数来自同一平面波的局部指数阻尼。整个 $|y|\ge8s$ 区域在这些半空间的并中。在每一点均可选使切面距离 $d\ge c_1 |y|$ 的一面。

## 球外的 Yukawa 屏蔽与点容量

将质量分为 $I_j=[j,j+1)$，$j=0,1,\dots$，写
$V_j(y)=\int_{I_j}|b(y,m)|d\rho(m)$。它连续并在分布意义下满足
$$
                        (\Delta-j^2)V_j\ge0 \quad(|y|>8s).
$$
确实每个纤维满足 Helmholtz 方程，用 $(|b|^2+\delta^2)^{1/2}$ 光滑逼近模长即得 $\Delta|b|\ge m^2|b|$；局部导数受 (3) 的内域版本控制，可积分。$r_0=8s$ 的球面上有 $V_j\le C\sqrt{\rho(I_j)/s}$，在无穷远趋零，均由 (3)。与相同边值的径向外区解比较，得到
$$
             V_j(y)\le C\sqrt{\rho(I_j)/s}\,
                \frac{r_0}{|y|}e^{-j(|y|-r_0)},\qquad |y|\ge r_0.        \tag{4}
$$
可先在有限环上以边界余量常数作上解再送外半径至无穷，$j=0$ 亦如此。对每个 $d_0>0$，$\sum_j e^{-j d_0}\sqrt{\rho(I_j)}<\infty$，因为正则二点核在全部正距离有限，或用 $\int(1+m^2)^{-1}d\rho<\infty$。故在固定的离心正距紧集上，对充分小 $s$ 有 $|\ell(y)|\le C\sqrt s$。在每个 $R$ 用真实条件预测除以其二范数作 $J_R$（为零时无需选），沿实现上极限的子列应用此界，即得 (1)。纯白时该外域的单磁空间为零。

有限非零谱重的匹配下界直接用[已支付的局部 Gibbs 磁预测分裂](contact-lift.md)。固定 $s$，以正光滑概率窗 $q_s$ 支于半径 $s/2$ 的球，取原去白预测磁和 $Y_R(q_s)$，其附加读取厚度趋零，故最终支于原球。若 $M=\rho([0,\infty))<\infty$，$K\le M/(4\pi r)$ 给 $\lim_R\|Y_R(q_s)\|_2^2\le C M/s$。它同 $X_R(f)$ 的极限协方差为 $\int q_s(K*f)$，随 $s\downarrow0$ 趋于非零。用这个真实球内读数取归一化，得到所述下界。

## 条件铁磁序把单腿估计传给全部磁柱

令 $P_R=F(X_R(f_1),\ldots,X_R(f_n))$，$F$ 有界且各坐标 Lipschitz。选固定非负光滑远窗 $g\ge\sum_i \mathrm{Lip}_i(F)|f_i|$，令 $U_R=X_R(g)$。则逐格翻转任一自旋检验得 $U_R\pm P_R$ 均为递增函数。给定球中全部自旋后，其条件均值对于这些被给定的自旋仍单调递增，这是有限盒铁磁条件比较及自由盒穷尽的结果。对固定 $R,s$，球内符号型有限并有正概率，故可先取该穷尽。球自旋的边缘也满足 FKG。于是
$$
 0\le\mathrm{Cov}\big(\mathbb E[U_R+P_R\mid\mathcal F_{R,s}],
                    \mathbb E[U_R-P_R\mid\mathcal F_{R,s}]\big)
  =\operatorname{Var}\mathbb E[U_R\mid\mathcal F_{R,s}]
      -\operatorname{Var}\mathbb E[P_R\mid\mathcal F_{R,s}] .
$$
复值取实虚部即可。对磁积逐个将磁窗值裁在 $[-L,L]$，裁后乘积的各 Lipschitz 常数至多 $L^{n-1}$，其普通二范数误差至多 $C_n(1+L)^{C_n}e^{-c_PL^2}$，由原磁次高斯矩界。取 $L=C_P\sqrt{1+|\log s|}$，磁柱估计和条件期望的压缩性给 (2)。

对任一 $s_R\downarrow0$，先用最终包含在固定 $s$ 球内及条件期望范数的单调性，再令 $s\downarrow0$。穿过球心的固定磁窗可先切掉半径 $\delta$ 的一小邻域；在所给子列上这一删除的普通磁二范数上极限随 $\delta\downarrow0$ 趋零，因为 $c\delta_0+K$ 在有界差集上为有限测度，$K$ 局部可积，光滑窗幅度有界。对特征函数这已控制删除误差；对多项式用次高斯高矩和插值。因而中心化有界磁柱的球条件预测趋于零。对球内变量任一有界连续函数配对可直接用 Schwarz；磁特征泛函确定场律，于是得到联合极限独立。若 $J_R$ 只具有一致 $L^p$（$p>1$）预算，先截断 $J_R$，高磁矩及 Hölder 一致控制余项，同样得到全部固定磁阶的有号配对趋零。这里的定量式 (1)–(2) 先取原子列极限再缩固定物理球，独立性和范数发散则适用于任意同步收缩速度。

正的局部似然还有熵代价。固定实的 Lipschitz 远磁柱 $|P_R|\le1$，令 $Q_R$ 对原 Gibbs 律的概率密度只读 $\mathcal F_{R,s}$。若在同一子列上 $|\mathbb E_{Q_R}P_R-\mathbb E P_R|$ 的下极限至少为 $\delta>0$，置 $G_R=\mathbb E[P_R\mid\mathcal F_{R,s}]-\mathbb E P_R$。$|G_R|\le2$，由密度的可测性，$|\mathbb E_{Q_R}G_R|$ 最终至少为 $3\delta/4$。对事件 $A_R=\{|G_R|>\delta/2\}$ 有 $Q_R(A_R)\ge\delta/8$，而 (1) 及条件 FKG 给原概率上极限 $\le C_P s/\delta^2$。相对熵在二元事件上的数据处理给
$$
  \liminf_R D(Q_R\Vert\mathbb P_R)
       \ge (\delta/8)\log(\delta^2/(C_P s))-\log2
$$
于充分小的固定 $s$。沿任意同步收缩球，出现同样固定的读数变化即迫使熵趋于无穷；证明先把这些球包进固定 $s$ 球，再令 $s\downarrow0$。
