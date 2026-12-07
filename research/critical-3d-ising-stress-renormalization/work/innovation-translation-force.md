# 一个局部平移力作用于全空间磁源

在[原磁矩的同一子列](../input/foundation.md)设 $X=Y+W$，$W$ 为强度 $c>0$ 的独立白创新，$Y$ 是[同一原格的方格 Gibbs 预测](contact-lift.md)，正则二点为 $K$。以下不要求 $Y$ 高斯。局部预测和创新给出一个现成的全空间向量插入，它与全部磁源的配对只支撑在源位置。我们计算这个具体原生力的普通方差，以及在只保留两磁响应时其中有多少能由有界的全空间观测实现。

## 预测和创新的相对导数

取光滑径向偶的紧支单位质量核，写 $S_\epsilon$ 为其卷积，$U_\epsilon=S_\epsilon U$。将下面的正规序及乘积理解为同一平滑、同一原磁子列的混合分布极限。定义
$$
 B_j=\frac{W\partial_jY-Y\partial_jW}{2c},\qquad
 C=\frac{WY+:W^2:}{c},\qquad F_j=B_j+\tfrac12\partial_j C .
$$
对任意紧支光滑 $h$ 和任意有限个平滑磁源，有
$$
 \left\langle F(h)\prod_aX(y_a)\right\rangle
   =\sum_a h(y_a)\cdot\nabla_{y_a} S_n(y),\qquad
 B(h)=F(h)+\tfrac12 C(\operatorname{div}h).                         \tag{1}
$$
等号按外变量分布理解，$S_n$ 为全磁矩。因而 $B$ 单独实现[半密度拉回](half-density-translation.md)，同时作用于任意远的外部磁窗，不需要 $K\in L^2_{\rm loc}$。

确实，$F_j=c^{-1}W\partial_jY+(2c)^{-1}\partial_j:W^2:$。第一项的内部白槽摘一只标号 $a$，在 $x=y_a$ 插入 $\partial_jY$，其余根维持 $X$。把完整矩展开成外部白配对和正则矩，这正是对余下正则腿求导的总和。每对白腿的标量拉回导数为 $-c(\operatorname{div}h)(y_a)\delta(y_a-y_b)$，由第二项的两个有序摘腿恢复。半密度另在各腿加半个散度，正好是 $C$ 的混合作用。固定平滑时原格创新及预测的联合矩收敛；将内部位移和一阶导数放到光滑联合测试，再用平移不变的锚磁测度在紧集总质量有界，得去平滑极限。这允许所有外根彼此重叠。各阶的紧集估计只花联合测试至多一阶导数；按[接触提升](contact-lift.md)选慢对角、平均格网余类即得同一列支撑收缩的原生槽。两个这种向量插入若支撑互有正距，真空交叉二点为零，因为每边都有白槽，跨支撑没有白收缩。与磁源相撞时 (1) 则有指定的非零接触。寻找对称局部张量的散度，仍须把 $F$ 对位移的作用改写为对其对称梯度的局部作用。

## 这个力的普通方差

固定非零实光滑紧支、无散度的 $h$。在正则化尺度 $\epsilon$，按分部积分 $B_\epsilon(h)=c^{-1}\int W_\epsilon h\cdot\nabla Y_\epsilon$。以下先取原格距极限，再送 $\epsilon$ 降零。设 $k(s)=\int (s+m^2)^{-1}\rho(dm)$ 为原正则磁协方差的 Fourier 乘子，$s=|\xi|^2$，以 $d\bar\xi=d\xi/(2\pi)^3$。由独立性其方差精确等于
$$
 \frac1c\int d\bar p\,d\bar\xi\, k(|\xi|^2)
     |\widehat\rho_0(\epsilon\xi)|^2|\widehat\rho_0(\epsilon(p-\xi))|^2
     |\widehat h(p)\cdot\xi|^2,                                      \tag{2}
$$
其中 $\rho_0$ 是平滑核，$\rho$ 才是质量谱。若 $K\ne0$，(2) 在充分小的 $\epsilon$ 上与 $c^{-1}\epsilon^{-5}k(\epsilon^{-2})$ 相差上下两个固定正因子。令 $\xi=u/\epsilon$；Stieltjes 表示给 $k(s|u|^2)/k(s)$ 在 $\min(1,|u|^{-2})$ 与 $\max(1,|u|^{-2})$ 之间。上界用第一只平滑因子的迅速下降；下界取一小固定球环使两只平滑因子的模均远离零，再在 $p$ 的固定有界区取 $\widehat h$ 的非零平方质量，角积分给 $|u|^2|\widehat h(p)|^2/3$。任何非零有限质量区间的谱权使 (2) 至少为 $C_h\epsilon^{-3}$。对纯幂 $K(r)=a r^{-p_0}$，其确切阶为 $\epsilon^{-(p_0+2)}$。该发散依赖于所写局部原生代表，即使盒内或全空间存在普通两磁得分，它仍然发生。

## 两磁投影与任意远的外窗

令 $L_h=h\cdot\nabla$，$D_h=[L_h,K]$ 的核为 $(h(y)-h(z))\cdot\nabla K(y-z)$。固定 $h$。若 $K\in L^2_{\rm loc}$，则 $D_h\in L^2((\mathbb R^3)^2)$。近对角用 $r|K'(r)|\le C K(r/2)$ 及 Lipschitz 差，且至少一点在紧支内；远端用 $|K'(r)|\le C r^{-2}$，其三维平方尾可积。令 $I^W_2$ 为原白创新的二重正规积分，$\mathbb E I^W_2(H)^2=2c^2\|H\|_2^2$。那么
$$
          J_h=I^W_2(D_h)/(2c^2),\qquad
          \mathbb E[J_h X(f)X(g)]=\langle f,D_h g\rangle                \tag{3}
$$
在全空间对所有紧支光滑窗同时成立。若只在半径 $R$ 内读取白创新，截去 (3) 两变量之一在外的部分，其 $L^2$ 误差为 $O_h(R^{-1/2})$。任一固定截断核用盒内有限个平滑积测试逼近，再以原格槽制备；条件化至全空间原磁场也给式 (3) 的原磁可测代表。

记 $\Pi_2$ 为普通概率中投到**所有中心化两磁观测的闭线性张成**，这里无需原磁场有高斯分解。逐项白收缩给 $B_\epsilon(h)$ 的两磁响应核恰为 $S_\epsilon D_h S_\epsilon$。卷积在 Hilbert–Schmidt 范数下将此核送到 $D_h$，由 (3) 同式作用于差核及正交投影的收缩性，有
$$
            \Pi_2 B_\epsilon(h)\longrightarrow \Pi_2 J_h
               \quad\text{于普通概率 } L^2 .                            \tag{4}
$$
故 (2) 的发散具体落在与全体两磁测量正交的余量中。若 $K$ 局部平方发散，则对[固定无迹仿射剪切](white-contact-shear.md)连小盒的普通两磁解也不存在；此时 (1) 的一次局部混合分布仍有定义。
