# 观察或挖去细管时的原两磁响应

原最近邻临界自由态中令 $A$ 为任意给定自旋集合，$F=X_R(f)$、$G=X_R(g)$ 取非负权，$m_F=\mathbb E[F\mid\sigma_A]$、$m_G=\mathbb E[G\mid\sigma_A]$。记 $C=\mathbb E[FG]$、$C_{\setminus A}$ 为挖去 $A$ 后零场自由图上用同一规范及剩余窗所得的二点。则在原条件律中有
$$
\begin{split}
 0&\le C-C_{\setminus A}\le\mathbb E[m_Fm_G],\\
 \|\mathbb E[FG-C\mid\sigma_A]\|_1
      &\le\mathbb E|m_Fm_G|+\mathbb E[m_Fm_G]
       \le2\|m_F\|_2\|m_G\|_2.                                      \tag{1}
\end{split}
$$
后一个上界对任意实窗也成立于一个常数倍，右侧用固定非负光滑包络的预测范数。由此只用球内或整条格棱薄管内的全部原自旋，任何 $|J_R|\le1$ 的局部读数都有
$$
 \limsup_R |\operatorname{Cov}(J_R,FG)|\le
 \begin{cases} C_{f,g}s,& A\text{ 在物理半径 }s\text{ 球内},\\
 C_{f,g}/\log(1/s),& A\text{ 在宽 }s\text{ 的整条坐标管内}.
 \end{cases}                                                          \tag{2}
$$
两个光滑窗可穿过 $A$。若球或线段承受一个固定非零两磁读数，普通一致范数的代价分别至少为 $c/s$ 和 $c\log(1/s)$，先固定物理半径再取实际磁子列。原两点在上述部位被挖去或铁磁键从原值调低到零时，正窗的二点损失也有相同的上界；对于削弱与 $A$ 相接的键，比较时允许 $A$ 中的自旋仍参加原测量，挖去模型只取 $A$ 外的正窗。

## 两条条件磁腿

在有限自由盒给定 $A$ 的每个符号后，其余图仍有原铁磁键，只有边邻接到这些固定自旋所产生的场。Ding–Song–Sun 的任意外场协方差比较逐点给 $0\le\operatorname{Cov}(F,G\mid\sigma_A)\le C_{\setminus A}$，左端用条件 FKG；原来已经固定的窗部分在条件协方差中为零。Griffiths 单调性给 $C_{\setminus A}\le C$。而全协方差公式给 $C-\mathbb E\operatorname{Cov}(F,G\mid\sigma_A)=\mathbb E[m_Fm_G]$。因为逐边界的损失非负，中心化二磁预测的绝对期望直接满足 (1)。对有号窗取 $f=(g_f+f)/2-(g_f-f)/2$ 等非负光滑分解，$g_f\ge|f|$；分量的预测范数可用条件 FKG 的单调性和正权和的方差控制。[Ding–Song–Sun，Corollary 1.3](https://arxiv.org/abs/2107.09243)

有限 $A$ 时自由盒穷尽给原无限态的条件结果。无限 $A$ 的条件窗读数由有限集合穷尽在 $L^2$ 中作鞅极限；删点零场二点也可先删越来越多的点。就无限管的自由挖洞态而言，有限删除后的自由 FK 原路径到固定两点若受远处边界影响，必有原自由簇到达相应的大距离。由零场临界无无限自由簇（或用临界唯一性从全图加正边界作支配），远边界影响趋零，故得到同一自由挖洞态。对 (2) 的中心化条件读数无需辨认删点态的穷尽。把[穿过球心的窗预测](local-magnetic-information.md)和[整棱的预测](line-magnetic-information.md)代入即得。对任何中间的削弱铁磁模型，保留的非负窗项按耦合单调性夹在两端之间。

## 可达到这两个有界读数的量级的谱分支

若实际正则磁场为高斯、$0<M=\rho([0,\infty))<\infty$，且传播至支撑内的两磁窗读数均非零并可选同号，则 (2) 的两种阶数都可达到。取 $A$ 内的正、单位质量测试 $q_s$，支在球中央的相似小球，或支在线段内的细管。令 $Z_s=Y(q_s)$、$V_s=\mathbb E Z_s^2$。$K\le M/(4\pi r)$ 给 $V_s\le C/s$ 或 $C\log(1/s)$，与各外窗的正则协方差均有固定非零下界。对真高斯联合律，
$$
  \operatorname{Cov}(\cos(Z_s/\sqrt{V_s}),FG)
   =-e^{-1/2}\,\operatorname{Cov}(Z_s,F)\operatorname{Cov}(Z_s,G)/V_s .
$$
同一原格子列上以局部 Gibbs 预测的去白磁和制备该余弦，固定 $s$ 的矩界与联合律收敛给该读数，且格上逐配置有界。由此得到匹配的下界，白噪声可存在。一般非高斯切线的上界保留完整条件协方差，不用此高斯计算。
