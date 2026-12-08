# 给定普通轴线自旋后的磁化涨落

在一份原三维临界零场无限自由态中，观察
$$
 F_R=\{j L_R e_1: |j|L_R\le R^2\},\qquad L_R=\lceil(1+\log R)^2\rceil .
$$
所有答案保留其原 Gibbs 概率。写 $\mathcal F_R=\sigma(\sigma_z:z\in F_R)$、$m_R(x)=E[\sigma_x\mid\mathcal F_R]$，它是随机磁化；$q_r=G(\lfloor r\rfloor e_1)$。对 $x=Re_2$，有
$$
 S_R^2=\sum_{z\in F_R}G(x-z)^2,\qquad
 E\,m_R(x)^2=(1+O(1/\log R))S_R^2,\qquad
              m_R(x)/S_R\ \Rightarrow\ N(0,1).                         \tag{1}
$$
这个分布极限沿全部半径成立。只要将整个对照自旋按原条件律独立重抽一次，旧、新两份在 $x$ 的乘积期望就等于 $E m_R(x)^2$。强制两个独立样本在 $F_R$ 上碰巧相等会改变共同答案的概率；该实验已有另一个统一误差界，两种实验的首项均为 $S_R^2$。[硬约束的副本线](pinned-replica-line.md)

## 普通条件律的精确主项

对任意有限点集 $F$ 和 $x\notin F$，写 $b_z=G(x-z)$、$\rho=\max_{z\in F}\sum_{y\in F\setminus\{z\}}G(z-y)$。逐点边界影响和线性投影分别给
$$
 \frac{\|b\|_2^2}{1+\rho}\le E\big(E[\sigma_x\mid\sigma_F]^2\big)
              \le\|b\|_2^2,\qquad
 \left\|E[\sigma_x\mid\sigma_F]-\sum_{z\in F}b_z\sigma_z\right\|_2
              \le\sqrt{\rho}\,\|b\|_2.                                \tag{2}
$$
完整推导见[平面预算的鞅与投影](plane-spin-budget.md)：其中的单点边界影响、(3) 和创新和的中心极限定理适用于任意有限点集。此处红外界给 $\rho\le C\log(2+R)/L_R$。滑动红外比较 $q_t\le C(R/t)q_R$ 于 $t\ge R$，固定倍率内两侧可比，配合 MMS 得 $S_R^2\asymp(R/L_R)q_R^2$。故最大权与 $\|b\|_2$ 的比为 $O(\sqrt{L_R/R})$。代入 (2) 及创新和的极限定理即得 (1)。若 $p_*>1$，由轴向可和上盖，任意整数间距 $L_R\to\infty$、$L_R=o(R)$ 都有同一高斯极限和单位首项；此时相对误差改为 $O_\eta(L_R^{-p_*+\eta})$，其中 $0<\eta<p_*-1$。

用定性旋转把 $S_R^2$ 替成径向积分，得到以普通预测方差表述的全向双向反演：
$$
 L_R E m_R(Re_2)^2\sim\int_{\mathbb R}q_{\sqrt{R^2+s^2}}^2\,ds .
$$
特别若左端以 $1-2p$ 正则变化，$1\le p\le3/2$，那么 $G(x)\sim[L_r E m_r(re_2)^2/(C_p|x|)]^{1/2}$，$r=\lfloor|x|\rfloor$，$C_p=\sqrt\pi\,\Gamma(p-1/2)/\Gamma(p)$。反向，若 $q_r$ 以 $-p$ 正则变化，左端渐近于 $C_p Rq_R^2$。全部实际尺度的固定振幅仍取决于该预测方差的前因子。[径向积分的原格误差与 Abel 唯一性](pinned-replica-line.md)

## 离轴多个位置上的同一高斯涨落

沿任一使 $G(\lfloor Rv\rceil)/q_R$ 在离原点紧集上一致趋于 $K(v)$ 的子列，取有限个 $v_a$ 与轴的欧氏距离为正。原点外的这种子列紧性来自点态倍径比较与格梯度。则
$$
 \frac{\sqrt{L_R/R}}{q_R}m_R(\lfloor Rv_a\rceil)
 \ \Longrightarrow\ \int_{\mathbb R} K(v_a-t e_1)\,dW(t) ,             \tag{3}
$$
各位置共用同一份轴上一维标准白噪声 $W$。确实，由 (2) 各分量的线性近似误差在该规范下趋零。权重的归一 Gram 矩阵由 Riemann 和趋于 $\int K(v_a-t e_1)K(v_b-t e_1)\,dt$，远尾由 $\int_{|t|>T} C(1+|t|)^{-2}dt$ 一致控制。在任意实线性组合的极限方差为正时，其最大格权相对标准差趋零，套用同一创新和证明；极限方差为零时由二阶矩直接得零。Cramér–Wold 遂给 (3)。这里并没有假定 $K$ 已是齐次幂。在纯幂候选上，$K(v)=|v|^{-p}$，积分核及全部交叉协方差均被确定。

## 与整个宏观磁场的独立性

记 $H_R=\sum_{Q_R}G$，$X_R(g)=(R^3H_R)^{-1/2}\sum_y g(y/R)\sigma_y$。对有限个固定紧支磁窗和任一有界一阶 Lipschitz 函数 $\Phi$，有
$$
 \operatorname{Var}\big(E[\Phi(\boldsymbol X_R)\mid\mathcal F_R]\big)
                         \le C_{\boldsymbol g}\frac{H_R}{R^2 L_R}.     \tag{4}
$$
常数按 $\Phi$ 的 Lipschitz 常数平方放缩。给定任意历史，翻转下一站 $z$ 的回答后，用两条件律的单调耦合，各站 $y$ 的分歧概率至多 $G(y-z)$。因此条件期望之差的一半至多
$$
 c_R(z)=\frac1{\sqrt{R^3H_R}}\sum_y \|\boldsymbol g(y/R)\|G(y-z).
$$
逐步求鞅条件方差，得到 $\sum_{z\in F_R}c_R(z)^2$ 的上界。距窗口 $O(R)$ 的站，其卷积未归一分子至多 $CH_R$，按该距离的固定倍数增大盒即可。在 $|z|>C R$ 上，滑动估计将分子上盖为 $C H_R R/|z|$。沿线平方求和给 (4)。这一论证还给以 (4) 右端为方差参数的次高斯上尾，由条件 Hoeffding 不等式逐步相乘即可。[滑动红外界](cylinder-resolvent.md) · [任意符号历史的影响比较](https://arxiv.org/abs/2107.09243)

因 $H_R\le C R^2$，给定普通稀疏轴线后，任一固定有界 Lipschitz 磁场测试的条件均值在 $L^2$ 中回到原均值。故 (3) 的高斯向量与同列原宏观磁场的任何极限独立：将任意有界的预测向量函数先从条件期望中提出，用 (4) 控制与原磁场测试的协方差。可数决定类识别与整个极限磁场的独立性。

式 (4) 甚至允许取 $L_R=1$ 并观察**整条无限轴**；先揭示有限段，再由鞅收敛与可和平方尾取极限。此时上盖为 $C H_R/R^2\asymp C Rq_R$。每当 $Rq_R\to0$，给定完整轴线仍不改变宏观磁场的弱子列极限，精确意义是每个有界 Lipschitz 窗测试的条件均值与原均值之差依均方趋零。例如在 $p_*=3/2$ 分支，(4) 对全轴给方差上盖 $R^{-1/2+o(1)}$。相同论证在 $p_*>1$ 时还给全轴的单根预测方差 $\asymp Rq_R^2$，下界对 $|j|\le R$ 用 (2) 及轴向可和性，上界对全部整数用滑动红外。记 $m_{\rm all}$ 为全轴后验。因两份信息相互包含，$E[m_{\rm all}m_R]=E m_R^2$。所以稀疏网格的标准化后验与全轴后验的相关系数为 $\asymp L_R^{-1/2}$；(1) 确定了稀疏网格本身所保留的那部分涨落。

## 完整轴的最优线性预测常数

即使全轴磁化率发散，也可对完整轴的最优**线性**预测给出精确首项。记 $b_j=G(Re_2-je_1)$、$s_R=\sum_{|j|\le R}q_{|j|}$，$\mathcal P$ 为到所有轴自旋的闭线性张成的正交投影。则
$$
       \|\mathcal P\sigma_{Re_2}\|_2^2
              \sim \frac{1}{s_R}\sum_{j\in\mathbb Z} b_j^2.             \tag{5}
$$
这包括库仑候选 $q_r\sim A/r$；用角向旋转时，此时 (5) 为 $\pi A/(2R\log R)$。若 $p_*>1$，在全轴后验的非线性方差下盖中，可将前因子取为 $(1+o(1))/s_\infty$ 乘 $\sum b_j^2$，上盖仍为 $\sum b_j^2$。

记 $S(k)$ 为原轴协方差 Fourier 密度，频率取在 $[-\pi,\pi]$。它有统一正下界，且 $S(k)=s_{\lfloor1/|k|\rfloor}+O(1)$ 于小非零 $|k|$；证明用轴向正谱及红外 $q_j\le C/j$，见[原轴精度的符号估计](axial-precision.md)。有限线性预测的变分上确界精确为 $\int|\widehat b(k)|^2/S(k)\,dk/(2\pi)$，因为三角多项式在有限测度 $S(k)\,dk$ 的 $L^2$ 中稠密。若 $s_\infty$ 有限，$S$ 在零连续；若发散，对每个 $0<d<M<\infty$，在 $d\le R|k|\le M$ 有 $s_R/S(k)\to1$ 一致，因 $q_j\le C/j$ 使固定倍率的两部分和之差有界。此外
$$
 s_R/S(k)\le C[1+\log_+(R|k|)] .
$$
对 $|k|>1/R$ 把缺少的轴壳以调和和控制，对小频率用 $s_r$ 单调及统一谱下界。

最后令 $D_R=\sum b_j^2\asymp R q_R^2$。由滑动界 $b_j\le Cq_R\min(1,R/|j|)$，删去 $|j|>R/\sqrt d$ 的平方余量至多 $C\sqrt d\,D_R$；其余项的绝对和至多 $C Rq_R(1+|\log d|)$。所以在 $R|k|<d$ 的 Fourier 平方质量除以 $D_R$ 随 $d\downarrow0$ 一致趋零。对高频，原点外一阶梯度给 $\sum_j|b_{j+1}-b_j|^2\le C D_R/R^2$。Plancherel 将 $R|k|>M$ 的加权尾除以 $D_R$ 上盖为 $C\sup_{t>M}(1+\log t)/t^2$。在中间频带应用上段的一致比值，再扩展两端，即得 (5)。库仑常数由 $\sum b_j^2\sim\pi A^2/R$ 及 $s_R\sim2A\log R$ 得到。
