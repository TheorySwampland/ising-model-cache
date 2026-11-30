# 稀疏重叠观测后还剩多少方差，可在四副本图上逐簇读取

固定任意有限格点集 $S$ 与一组符号 $r$，记 $\nu_S(r)=P(q|_S=r)>0$。作[四副本彩色开边](four-color-charge.md)，把前两原副本与后两原副本的重叠分别记为 $q^1,q^2$。事件 $E_{S,r}=\{q^1|_S=q^2|_S=r\}$ **只限制振幅**：在 $S$ 上必为轴形点，若 $r_x=+$ 则轴属色 1 或 2，若 $r_x=-$ 则轴属色 3 或 4。固定这项事件，四副本等于两份相互独立的后验双副本，并且给定振幅和开边后的二元字符平均完全保留。下文先在有限自由图写条件期望 $E_r^*=E[\cdot\mid E_{S,r}]$。

对非负权 $w$ 写 $Q_w=\sum_z w_zq_z$，$\mu_l=\sum_{z\in H:s(z)=l}w_z$。保留源对的两个标签质量 $P_l,Q_l$，$m^+,m^-$ 分别为这两对探针在同号域和异号域的条件二点。则有一组同时成立的等式

$$
 \begin{aligned}
 \operatorname{Var}(Q_w\mid r)&=2 E_r^*\|\mu\|^2,\\
 \operatorname{Cov}(Q_w,q_x\mid r)&=2 E_r^*[{\bf1}_{x\in H}\,\mu_{s(x)}],\\
 \operatorname{Cov}(m^+,Q_w\mid r)&=2 E_r^*\langle P,\mu\rangle,\qquad
 -\operatorname{Cov}(m^-,Q_w\mid r)=2E_r^*\langle Q,\mu\rangle,\\
 -\operatorname{Cov}(m^+,m^-\mid r)&=2E_r^*\langle P,Q\rangle .
 \end{aligned} \tag{1}
$$

前两式来自 $B_z=(q_z^1-q_z^2)/2$ 的字符身份；两份后验独立而同分布。对后两行，将第一份双副本的和差记作 $U_1,V_1$，第二份记作 $U_2,V_2$，单位范数旋转。色 1、2 分别是 $(U_1+U_2)/\sqrt2,(U_1-U_2)/\sqrt2$，色 3、4 分别是 $(V_1+V_2)/\sqrt2,(-V_1+V_2)/\sqrt2$。给定 $q^1,q^2$，四个域自旋独立而中心化。因此两种源对的乘积在各自两色上分别给 $(m^+(q^1)-m^+(q^2))/2$、$(m^-(q^2)-m^-(q^1))/2$。乘上 $B_z$ 或将两对相乘，得 (1)。该证明同样适用于 $S$ 上含两种符号的记录。

特别地，后验 $q$ 两点协方差是两点同在 $H$ 且标签 $s$ 相等的概率的两倍。读完 $r$ 后再查询一枚未见的 $x$，对 $Q_w$ 的平均方差削减量恰为

$$
  2P_r^*(x\in H)
      \left(E_r^*[\mu_{s(x)}\mid x\in H]\right)^2. \tag{2}
$$

二元观测的方差削减为协方差平方除以其方差，$\operatorname{Var}(q_x\mid r)=2P_r^*(x\in H)$，故得此式。若 $x$ 已报告，两端都取零。独立取两张给定同一 $r$ 的四副本图，记其标签簇为 $C,C'$，$\mu_C=\sum_{z\in C}w_z$。若下一点按 $\pi$ 抽取，将 (2) 平均得到

$$
 4 E_{r}^{*\otimes2}\!
   \sum_{C,C'}\mu_C\mu_{C'}\!
    \sum_{x\in(C\cap C')\setminus S}
       \frac{\pi_x}{\operatorname{Var}(q_x\mid r)} . \tag{3}
$$

分母在未报告点有一致正下界：进一步知道第二份原自旋及第一份在 $x$ 之外的全部自旋，仍有至少 $\operatorname{sech}^2(6\beta_c)$ 的局部方差；$r$ 已由这些信息决定。式 (3) 读的是两张后验图的交，两个根簇只共享此前的观测，没有共享额外隐藏环境。

## 原四点的一个分离事件检验

取 $w=\pi/h_R$ 与分离切片磁腿 $g,h$，令两域均用该磁腿。在严格记录上 $\operatorname{Cov}(m^+,Q_w)\ge c_0>0$，$\operatorname{Var}m^+\le C$。若在 $n=\lfloor\theta/h_R^2\rfloor$ 前，逐步记录的 (3) 的无条件期望在各步都小于 $C_1h_R^2$，则观测所解释的 $Q_w$ 方差至多 $C_1\theta$。故剩余条件协方差 $A_n\ge c_0-\sqrt{C C_1\theta}$。选固定小 $\theta$，由[稀疏揭示界](sparse-overlap-reconstruction.md)得原切片四点的尺度无关下界。只需对前 $n$ 步的平均成立。在尚无任何记录时，(3) 恰是 $\sum_x\pi_x\operatorname{Cov}(Q_w,q_x)^2\le Ch_R^2$。在许多随机钉点之后维持这一数量级仍未证明。

亦可不用逐次观察。对 $S$ 上所有符号求和得到

$$
 E\operatorname{Var}(Q_w\mid q|_S)
   =2E\left[
       \frac{{\bf1}_{S\cap H=\varnothing}}{\nu_S(q^1|_S)}\,\|\mu\|^2
       \right]. \tag{4}
$$

归一化权的均值为一，来自每个 $r$ 在未改动试验中有 $\nu_S(r)^2$ 的概率。可在不改动格点 Hamiltonian 的有限自由盒计算这一正读数。对任一固定 $R$ 和有限的采样与探针，左侧条件量由有限个原自旋矩及正分母决定，可先耗尽自由盒，域响应亦由[无限条件自由核](infinite-overlap-domain.md)逼近。无须为无限商空间额外选择符号边界。
