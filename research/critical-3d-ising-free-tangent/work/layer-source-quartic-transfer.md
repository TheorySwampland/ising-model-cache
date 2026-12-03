# 真实格层之间在原四点精度上的磁源传递

在三维最近邻 Ising 的精确临界无限自由态上取面正方形的指标 $w$，其边长是 $R$ 的固定倍数。置
$$
 S_k=\sum_{z\in\mathbb Z^2}w_z\sigma_{(z,k)},\qquad
 N=\sum_z w_z^2,\quad V=\mathbb E S_0^2,\quad
 X_k=S_k/\sqrt V,\quad s_\Sigma=V/N,\quad d_\Sigma=-\kappa_4(X_0).
$$
对原最近邻接缝，把只施在一侧的线性场平分到两侧，在自然大场 $h\asymp d_\Sigma^{-1/4}$ 上的对数配分函数代价仍趋零。这个场强上，原面磁化相对高斯的对数配分函数差本身在正常数之间。在同一列增长尺度上，四个磁源还可分别移到一条有幂次宽度的层带中，它们的连通四点与 $d_\Sigma$ 的比值趋一。下文用同一未扰动的 $d_\Sigma$ 衡量这两个结论。

## 镜面上同时保留两份带源配分函数

把有限镜像自由盒在第 $0,1$ 层之间切开。两半的全部内部权可以任意改变，只须互为镜像。记 $P_{\rm ev}$ 为接回原缝键后、外场亦互为镜像的概率。对任意面向量 $b$ 有
$$
 1\ \le\ \mathbb E_{\rm ev}
     \exp\!\left(\sum_z b_z(\sigma_{(z,0)}-\sigma_{(z,1)})\right)
       \ \le\ \exp\!\left(\frac{\|b\|_2^2}{2\beta_c}\right).       \tag{1}
$$
在两个面对的边界赋值 $a,a'$ 上，真实缝键因子正比于 $\exp[-\beta_c\|a-a'\|^2/2]$。各半图的带源分配权为同一有限正测度 $\mu$。加上反向场后完成平方，除去右侧的显式指数，只需比较高斯核平移 $b/\beta_c$ 前后的 $\mu\otimes\mu$ 积分。其 Fourier 表示的非负权是 $e^{-|\xi|^2/(2\beta_c)}|\widehat\mu(\xi)|^2$，平移后多乘一个余弦，故积分至多原值。反射对称及 $\cosh\ge1$ 给左界。自由耗尽传给原无限态。(1) 在任意强度的对称外场中使用完全相同的常数。

令 $Y_\theta=((1+\theta)X_0+(1-\theta)X_1)/2$，$|\theta|\le1$，$P_\theta(h)=\log\mathbb E e^{hY_\theta}$。在真实对称场 $hY_0$ 用 (1)，直接得到
$$
             0\le P_\theta(h)-P_0(h)
                        \le\frac{\theta^2 h^2}{8\beta_c s_\Sigma}.   \tag{2}
$$
这里 $\theta=1$ 是原单层磁源。分母始终是同一原格的真实零场配分函数，允许先取任意固定有限支撑、任意有限 $h$ 再耗尽。[实际接缝的端口和与零场方差](physical-seam-magnetic-mode.md)

## 用原体磁窗标定面四点的精度

写 $G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}$，$u_R=\sum_{Q_R}G$，$B_R=\sum_{Q_R}G^2$，$J_R=u_R^2/R^3$。取未决分支 $p=p_*=\liminf_{n\to\infty}[-\log G(ne_1)]/\log n\in[6/5,3/2]$。MMS、轴向单调性及内接立方给 $\limsup\log u_R/\log R=3-p$。对任意 $1<a<3-p$，$u_R/R^a$ 有无界的过去最大记录。可取同一列 $R\to\infty$ 和 $a_R\uparrow3-p$，使 $u_s\le (s/R)^{a_R}u_R$ 于 $1\le s\le R$（将 $s,R$ 限制为整数即可），并使 $u_R=R^{3-p+o(1)}$。原轴向上盖及平面壳计数给
$$
 B_R\le R^{3-2p+o(1)},\qquad
 V\asymp R u_R,\qquad s_\Sigma=R^{2-p+o(1)}.                      \tag{3}
$$
面行和的上盖用 $\sum_{s\ {\rm dyadic}\le CR}u_s/s\le C'u_R/R$，因 $a_R$ 有大于一的固定下界。下盖也可由高 $O(R)$ 的同底立方磁方差 $\asymp R^3u_R$ 得到，各层之间的协方差均至多 $V$。[面行和与磁化迹](physical-seam-magnetic-mode.md#贴着真缝的磁模及外部体源)

原四点的近碰估计给一个固定紧支撑非负体源 $\psi$，其方差归一缺口 $d_\psi\ge c J_R/[B_R^2\log(2+B_R)]$。在上式选择的面正方形中放入 $\psi_R$ 支撑的投影，依 $R$ 的平移不影响各层缺口。对其每一分层的四点，用非负逐项上盖，再对四个层源用零场的四槽 Hölder 界，得
$$
 -\kappa_4(\sigma(\psi_R))\le C R^4[-\kappa_4(S_0)],\qquad
 d_\Sigma\ge c\,d_\psi \ge R^{-(3-2p)-o(1)}.                       \tag{4}
$$
第一不等式先去掉 $\|\psi\|_\infty$ 以外的层内系数，再以四个相同方差的平移面方形比较每项。第二不等式用 $\operatorname{Var}\sigma(\psi_R)\asymp R^3u_R$ 和 (3)。于是 $s_\Sigma\sqrt{d_\Sigma}\ge R^{1/2-o(1)}$，$s_\Sigma d_\Sigma\ge R^{p-1-o(1)}$。这两个余量都来源于原格。[近碰的全窗下盖，式 (10)](two-line-compulsory-contact.md#只向近接触收取内半径泡图) · [同温四槽比较](../../critical-3d-ising-lorentzian/work/first-order-magnetic-cluster.md)

对每个固定 $t>0$，代 $h=t d_\Sigma^{-1/4}$ 入 (2)，所有 $P_\theta(h)$ 彼此的差均为 $O_t(R^{-1/2+o(1)})$。作为比较，单层的 Lee–Yang 乘积在同一真实磁场给
$$
 \frac{t^4}{24(1+t^2/\sqrt{12})}
          \ \le\ \frac{h^2}{2}-P_1(h)\ \le\ \frac{t^4}{24}.         \tag{5}
$$
事实上若 $ia_j$ 为正虚零点，则 $\sum a_j^{-2}=1/2$，$12\sum a_j^{-4}=d_\Sigma$，逐项使用 $x^2/[2(1+x)]\le x-\log(1+x)\le x^2/2$ 即得。平分、偏置和集中到一侧的磁源均保留 (5) 的严格余量，各自的方差项代替 $h^2/2$ 也只改变 $O_t(R^{-1/2+o(1)})$，这由 (1) 的方差界得到。若 $d_\Sigma\to0$，这个检测所需的归一磁场仍会趋向无穷。

## 将同一个强场分到远隔的两层

以第 $k$ 层代替第 $1$ 层，记相应的压力为 $P_{\theta,k}$。在原齐次格上，所有 $k\ge1$ 均有
$$
       0\le P_{\theta,k}(h)-P_{0,k}(h)
                      \le C_{\beta_c} k\theta^2 h^2/s_\Sigma.        \tag{5a}
$$
其证明须在真实非零对称场下控制反向差。在关于两层中点反射的自由盒中折叠，取 $q_x=\sigma_x\sigma'_x$，$A=\{q=+\}$，$D=A^c$。给定 $q$，和与差自旋在 $A,D$ 中分别是独立的双倍耦合自由 Ising。匹配缝键给 $q$ 单点倾斜。穿过格点的反射面可用两份共同面自旋、令其匹配耦合趋于无穷实现，并在各半内将面内键平分。对任意非负镜像场 $g$，$D$ 中仍无外场，$q$ 的零场律只额外乘以 $Z_{2J,A}(2g)/Z_{2J,A}(0)$。此因子随 $A$ 增大，由 $\cosh,\tanh$ 展开及 GKS 可见。原 $q$ 律对 $A$ 满足 FKG，因为零场权正比于 $Z_{2J,A}(0)Z_{2J,D}(0)$ 乘各缝键的单点因子，而诱导子图的自由配分函数对站集对数超模。后者由 GKS 增键和键对之间的正混合导数得到，顶点的二倍计数只添模函数。因此开对称场使 $D$ 随机缩小。给定 $D$，任一非负源 $b$ 的反向指数矩是 $\mathbb E_{2J,D,0}\exp[2\sum_{x\in D}b_x\sigma_x]$，它随 $D$ 增大。故任意强度的非负镜像场中的该指数矩至多为同一几何的零场值。全体场同时翻转处理负的 $h$，反射处理负的 $\theta$。

先取自由耗尽，零外场的一端现为原全格。在原格上把 $\theta h w_z/(2\sqrt V)$ 的磁源沿第 $0$ 至第 $k$ 层的同一条法向线输送，边流平方和为 $k\theta^2h^2/(4s_\Sigma)$。Fröhlich–Simon–Spencer 的边流高斯支配给零场指数矩上盖，得到 (5a)。这一支配先用于零场偶环面，临界态唯一性识别其耗尽极限。左界由反射给出。因而在 (5) 的自然强场，任意固定 $\epsilon>0$，所有 $1\le k\le R^{1/2-\epsilon}$ 和 $|\theta|\le1$ 的压力与原单层压力之差均为 $O_t(R^{-\epsilon+o(1)})$。这仍保留 (5) 的正常数对数修正。[边流规范与临界自由态](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-fluctuation.md#3-a-positive-original-state-estimate-from-gaussian-domination) · [Fröhlich–Simon–Spencer，定理 2.1](https://math.caltech.edu/SimonPapers/65.pdf)

## 四个物理槽分别移动多层

设 $1\le H\le R$，$\omega_H=\min\{1,(H/R)^{a_R-1}\}$。对任意四个 $0\le k_j\le H$，
$$
 \left|-\kappa_4(X_{k_1},X_{k_2},X_{k_3},X_{k_4})-d_\Sigma\right|
                  \le C\omega_H\log(2/\omega_H).                   \tag{6}
$$
由[原磁化面迹的方差模量，式 (8)](physical-seam-magnetic-mode.md#贴着真缝的磁模及外部体源)，$D_j=X_{k_j}-X_0$ 满足 $\mathbb E D_j^2\le C\omega_H$，常数沿上述记录一致，因 $a_R$ 位于 $(1,2)$ 的一个紧子区间。每个 $X_k$ 的零场 Lee–Yang 矩母函数由 $e^{t^2/2}$ 上盖。有限个 $X_k$、它们的平均和差都有一致的次高斯尾。在包含两枚差的四阶累积量中，先截断所有变量的绝对值在 $L=C_0\sqrt{\log(2/\omega_H)}$ 以内。四重矩用 $|D_iD_j|\le(D_i^2+D_j^2)/2$ 支付，至多 $C L^2\omega_H$。尾部由一致的八阶矩与次高斯尾付 $O(\omega_H)$，各二点配对由 Cauchy–Schwarz 也只付 $O(\omega_H)$。

多线性展开中仅剩恰一枚差的项。写 $A_j=(X_0+X_{k_j})/2$。关于两层中点的真实反射使奇数枚 $D_j$ 与任意枚 $A_j$ 的累积量为零。故 $\kappa_4(X_0,X_0,X_0,D_j)$ 展开后每个存活项都至少有两枚差，仍用上一段的界，得到 (6)。特别可使四条磁腿位于四张不同的真实格层，所有读数均在同一未扰动临界态。

取任意固定 $0<\lambda<(p-1)/(2-p)$ 及 $H=\lfloor R^\lambda\rfloor$。由 $(1-\lambda)(2-p)>3-2p$ 和 (4)，(6) 的右侧为 $o(d_\Sigma)$。在慢幂端点 $p=3/2$，任意固定 $\lambda<1$ 均可采用。把四个槽分别平均在该厚度内任意四份概率权上，所得绝对四点也等于 $(1+o(1))d_\Sigma$。层带平均的方差为 $1+o(1)$，因此按其自身方差归一后的 Binder 缺口也有这个相对精度。

由强场比较还能得到一个与 $p$ 无关的半径幂。写 $T(A,B,C,D)=-U_4(A,B,C,D)$、$d=d_\Sigma$，则
$$
 0\le d-T(X_{k_1},X_{k_2},X_{k_3},X_{k_4})
       \le C d\min\!\left\{1,\sqrt{\frac{H}{s_\Sigma\sqrt d}}\right\}
              \quad(\max k_i-\min k_i\le H).                        \tag{6a}
$$
先取 $Y=(X_0+X_k)/2$，$d_Y=T(Y^4)\le d$，因所有十六项均由四槽 Hölder 盖在 $d$ 以下。记 $Q_Y(h)=h^2\operatorname{Var}(Y)/2-\log\mathbb E e^{hY}$。由 (5a) 及其在零场的二阶极限，$|Q_Y(h)-Q_{X_0}(h)|\le C k h^2/s_\Sigma$。用 (5) 的原零点界在一般 $h$ 上下盖 $Q_{X_0}$，并用 $Q_Y(h)\le d_Y h^4/24$，得到
$$
        0\le d-d_Y \le C\big[d^{3/2} h^2+k/(s_\Sigma h^2)\big].
$$
优化 $h^2$ 即得 (6a) 右侧在单个平均上的界，记作 $C d e$，其中 $e=\min(1,\sqrt{H/(s_\Sigma\sqrt d)})$。十六项的缺口分别非负，故在任意两层中选取任意四槽，均有 $T\ge d-C'd e$。

四个不同层也保持同一误差。对固定非负源 $A,B$，由 DSS 在零场对有号磁场取二阶导数，$T(A,B,\cdot,\cdot)$ 是半正定型。先固定一层 $A$ 两次。在此型中任一同带的 $B$ 与 $A$ 的距离平方不超过 $2d-2T(A^3,B)\le Cde$。对 $B-A,C-A$ 用 Cauchy–Schwarz，并展开 $T(A,A,B,C)$ 于 $A$，得到凡重复一个槽的四点均至少为 $d-C'd e$。再固定 $B,C$，在 $T(B,C,\cdot,\cdot)$ 中任何 $A$ 到 $B$ 的距离平方也不超过 $2d-2T(B,C,A,B)\le C'd e$。同样展开 $A-B,D-B$，得到四个彼此不同的槽的 (6a)。[半正定型与四槽 Hölder](../../critical-3d-ising-lorentzian/work/first-order-magnetic-cluster.md#对四个正磁源的-hölder-不等式)

结合 $s_\Sigma\sqrt d\ge R^{1/2-o(1)}$，(6) 与 (6a) 将可作相对精确传递的层带扩到任一固定
$$
              0<\lambda<\max\{1/2,(p-1)/(2-p)\},\qquad H=R^\lambda .
$$

式 (6)、(6a) 还可将一枚面缺口定量交给固定宏观体探针。若 $1\le H\le cR$ 且任一误差上盖至多 $d_\Sigma/2$，在一个包含上述方形和 $R$ 层的立方内，至少 $c R H^3$ 个有序层四元组的高度跨度至多 $H$。逐项正性及平移不变性给出
$$
                  d_{\rm bulk}\ \ge\ c(H/R)^3 d_\Sigma .            \tag{7}
$$
体探针取在这座立方上为一、支撑在其固定比例扩张内的任一固定光滑非负函数，方差仍与 $R^2V$ 可比。若 $d_\Sigma$ 在某一子列有正常数下界，可在 (7) 直接取固定小比例的 $H/R$，便得到题面的非高斯子列。这不要求将分布意义的磁场直接限制到一张零厚度的面上。

这在原最近邻格上保住了一列真实表面四点穿过多层的份额。若起始 $d_\Sigma$ 趋零，传到对面仍可能只有同样的趋零幅度。要返回非高斯子列，需要证明接回或合并多块时有能积累的四阶增益，或者直接在固定宏观归一磁场上取得 (5) 型的正常数余量。[临界强度的胞内正作用](critical-block-magnetic-mode.md)
