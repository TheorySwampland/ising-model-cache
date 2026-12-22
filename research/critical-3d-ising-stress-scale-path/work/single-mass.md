# 单一 Yukawa 协方差决定原四点响应

设原临界三维 Ising 的一条实际磁矩子列具有协方差
$$
 K=cY_M+\gamma\delta_0,\qquad
 Y_M(x)=\frac{e^{-M|x|}}{4\pi |x|},\quad c>0,\quad M,\gamma\ge0 .
$$
则这条子列的原四点累积量作为**全分布**为零，场为具有该协方差的 Gaussian 场。前提只指定两点函数。这使按 $\chi_b$ 定标的候选在这条分支上的有符号连通检验可判定。$\gamma=0,M>0$ 时，它在无散度相对平移测试上匹配全部接触，可选分离磁窗使接触严格非零；$\gamma>0$ 时，同一未经补偿的候选在这样的测试上遗漏整个接触。以下不假定原磁场必有这种子列。

纯 Coulomb 且无接触的结论已由[原仓端点定理][endpoint]得到。下面直接从格点继承的九个方向反射正性、四点随机电流配对界及一个超调和函数推出单质量结论，包括原点接触。该证明不要求预先获得全部 Schwinger 函数的旋转不变性或分离区域的实解析性。

## 原四点的符号与局部方程

令 $\mathcal U=-\kappa_4$。由四点切换，对四个不同格点的每一种配对 $(ij)(kl)$，有 $0\le-\kappa_4\le2G_{ij}G_{kl}$，重复格点也满足相同的配对界（可直接代入 $\sigma_x^2=1$）。在原磁归一化下取极限，得到正 Radon 测度及测度不等式
$$
       0\le\mathcal U\le 2K_{ij}K_{kl}\qquad
       \text{对三个配对分别成立}.
$$
任取部分对角 $x_i=x_j$，使用把 $i,j$ 配给不同标号的上界，并以 $x_i,x_j$ 为两个 Lebesgue 锚。它不给该对角质量，即使 $K$ 有接触原子。因此 $\mathcal U$ 在碰撞集上无质量，在互异构形有密度，满足
$$
 0\le F(x_1,x_2,x_3,x_4)\le C\min_{(ij)(kl)}(d_{ij}d_{kl})^{-1},
 \qquad d_{ij}=|x_i-x_j| .                                             \tag{1}
$$

可用的平面法向为 $e_i$ 和 $e_i\pm e_j$（取 $i<j$）。原格图关于相应的格点平面反射对称，一步边不能从平面的一个开侧越过平面到达另一个开侧。在反射对称有限自由盒中，以平面自旋为条件的拼接给出反射正性，取自由态穷尽即得无限格结论。以格点平面逼近所需物理截距，并在紧支测试中用矩收敛，得到这些方向的任意仿射物理平面的多项式反射正性。

若 $a$ 支撑严格位于一个这样的半空间，$P=-\Delta+M^2$，则 $\Phi(Pa)$ 的反射范数平方为零：$K*(Pa)=ca+\gamma Pa$ 与反射测试支撑分离。用反射 Cauchy–Schwarz 与另一半空间内三个磁场相配，得到 $P$ 作用于该腿的四点矩为零。断开配对同样为零。因此，只要根 $i$ 可由某一个允许平面与其余三根严格分开，就有
$$
                       (\Delta_i-M^2)F=0                               \tag{2}
$$
作为该开几何中的分布。乘积测试给出局部结论，再用分布核定理延拓。

## 在每个互异构形选出一个可用的根

给定四个互异点，任意预先剔除一个候选标号。其余三点中存在一个可用九个法向之一与其余全部三根严格分开的根。事实上，对这三个点取其三对非零差向量的线性型之积 $P_3(n)$。若在全部九个方向都为零，在三个轴上测试先消去三个纯立方系数；在每一坐标对的和、差方向测试又将相应两个混合立方系数同时消去。于是 $P_3(n)=a n_1n_2n_3$。左侧不是零多项式，但三个差向量线性相关；右侧非零时的三个一次因子法向线性无关，矛盾。因此有法向使这三点投影互异。第四点最多遮住其最高和最低中的一个，另一端是严格极值。

预先剔除离四点重心最远的一个标号，选出上述严格极值 $i$。存在普适常数 $\zeta>0$，使这一选择满足
$$
 \frac{|\sum_{j\ne i}v_j|^2}{\sum_{j\ne i}|v_j|^2}\le3-\zeta,\qquad
 v_j=(x_i-x_j)/d_{ij}^2 .                                              \tag{3}
$$
否则沿一列构形把三向量按其平方和归一。取紧致子列，Cauchy 等号迫使三向量趋于同一个非零向量。反演 $v\mapsto v/|v|^2$ 后，在以 $i$ 为原点并取相应公共缩放的坐标中，其余三个点趋于同一非零点。此时 $i$ 是唯一离重心最远的点，与所选 $i$ 不同于被剔除标号矛盾。

## 用原配对上界消去全部碰撞边界

取 $1/3<\beta<1/(3-\zeta)$，设
$$
 B_\beta=\prod_{i<j}d_{ij}^{-\beta},\qquad V=\sum_{i<j}d_{ij}^{-1}.
$$
对互异构形的选定根，由三维径向微分和 (3)，
$$
 \frac{\Delta_i B_\beta}{B_\beta}
     =\beta^2\Big|\sum_{j\ne i}v_j\Big|^2-\beta\sum_{j\ne i}|v_j|^2<0,
 \qquad\Delta_i V=0 .                                                   \tag{4}
$$
三种配对上界之最小不超过其几何平均，故 (1) 给 $F\le C B_\beta^{1/(3\beta)}$。这个指数严格小于一。

为处理局部方程的分布意义，将 $F$ 在四个坐标各用非负半径 $\eta$ 的平滑单位核卷积得 $F_\eta$。卷积保留平移不变性与非负性。固定 $0<r<L$，在
$$
    \min_{i<j}d_{ij}\ge r,\qquad D=\max_{i<j}d_{ij}\le L
$$
的区域中将公共平移商掉，即固定重心为零，所得集合紧致。给定其任一点，(2)、(4) 的同一根和分离平面在一个邻域内仍可用（超调和性严格）。用有限覆盖选择充分小的 $\eta$，便使每一点至少有一个 $i$ 满足 $\Delta_i F_\eta=M^2F_\eta$ 及 (4)。平滑尺度取 $\eta<r/4$ 后，所有进入卷积的距离与中心构形距离相差至多因子二，故 (1) 的各上界对 $F_\eta$ 仍成立，采用一个统一放大的 $C$。

给定 $\delta>0$，以 $F_\eta-\delta(B_\beta+V)$ 作比较。先取 $L>C/\delta$。在 $D=L$ 的边界，选一条直径边 $(ij)$ 与余下一对 $(kl)$ 作配对，得 $F_\eta\le C/(L d_{kl})\le\delta V$。在最小距离等于 $r$ 的边界，$B_\beta\ge(rL^5)^{-\beta}$，故对足够小的 $r$，$C B_\beta^{1/(3\beta)}\le\delta B_\beta$。两面边界上比较函数都非正。若其有正的内部最大值，对 (4) 的一个可用根，比较函数的 $\Delta_i$ 严格为正，与最大值条件矛盾。固定重心不影响此论证：单独移动根后再对四根作公共平移，比较函数值相同。

由此对每个互异 Lebesgue 点先取 $\eta\downarrow0$，得 $F\le\delta(B_\beta+V)$。再让 $\delta\downarrow0$ 即得 $F=0$ 几乎处处。结合无对角质量，$\kappa_4=0$ 为完整分布。原铁磁 Ising 的任意固定磁阶也成为 Gaussian 配对：可直接用[原仓式 (33)][endpoint]所引的 [Aizenman 命题 7.2][aiz]，把非负测试的高阶 Wick 缺口控制于该测试的四阶缺口乘以固定次的二阶矩。对有符号测试用非负包络或正锥极化。原矩包络给出矩确定性。

## 返回两个固定磁窗

[原格的完整散度公式][tangent]中，每个固定分裂比 $s$ 的有符号连通项 $D_s^c$ 都严格为零；它用的是上述实际磁场的四点分布。按原稿同一缓慢收缩半径回到真实截止，无需任何四点衰减速率。记 $I_Q=\int_{[-1,1]^3}(4\pi|z|)^{-1}dz$。

* 若 $\gamma=0$，则 $s^2/M(s)\to(c I_Q)^{-1}$。取原得分的系数 $\lambda=-\bar w_*I_Q$，[该候选的两点配对计算][sus]给出 $M=0$ 的全部平移接触。$M>0$ 时无散度位移的检验也给出全部接触；一般位移多出显式的质量梯度，相同原稿的质量标量反项可将其消去。取两个小的非负非零磁窗沿第一轴前后分离，取紧支无散度位移只在第一窗上等于 $e_1$，接触的绝对值严格为正，因为 $Y_M$ 的定向导数在两窗差集中保持严格同号。
* 若 $\gamma>0$，则 $s^2/M(s)\to0$，相同候选的两点配对散度也趋零。仍取上一对固定分离磁窗，接触原子不参与其相对平移，而 $cY_M$ 的接触严格非零。故这条子列上该未经补偿的 $\chi_b$ 候选留下完整的非零差额。前提不含 Gaussian 假设。若改用已知的按质量分辨构造，则需按其[独立的磁槽与接触反项][spectral]计算。

上述结果只以单一非接触质量为谱输入。一般正 Yukawa 混合没有 (2) 这个二阶齐次方程，具有指数谱矩且满足长程旋转输入的混合谱见[谱判据](spectral-rigidity.md)；更一般的原四点角响应仍待估计。

[endpoint]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md#coulomb-covariance-forces-a-gaussian-ising-tangent
[tangent]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/tangent-four-point.md
[sus]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/susceptibility-shear.md
[spectral]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/spectral-contact.md
[aiz]: https://arxiv.org/html/2112.04248
