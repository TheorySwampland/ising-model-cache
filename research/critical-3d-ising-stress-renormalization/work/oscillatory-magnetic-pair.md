# 平面磁窗的高频磁对估计维三自旋二权

在[单平面窗](planar-charge-lee-yang.md)的条件下，令 $X$ 为二点已经单位化的原正则磁根，或任一单位正荷磁根。固定非负平面窗 $f$，在某开圆盘上严格正；记 $V_f=\mathbb E X(f)^2$、$d=-\kappa_4(X(f))/V_f^2$。$b_X$ 是该磁对四点中全部维三自旋二初级的权。则对每个 $s>1$ 有
$$
       b_X\le C_{s,\Delta,f}\,d[\log(e+1/d)]^{2s(5-2\Delta)},
                    \qquad 1/2<\Delta<1 .                            \tag{1}
$$
在 $d=0$ 处右端取零。此前[缩小平面磁窗](planar-spin-two-weight.md)给 $d^{(2\Delta-1)/6}$。这里仅变化两只磁窗的相位，所有测量仍用同一平面上四个普通实磁窗的有限线性组合。证明只需单位标量的多变量 Lee–Yang 平面磁矩、四点球反射以及三点定标。

## 单位窗高度下的连通界

取磁窗面 $H$。在 $f$ 的正圆内取直线及其两旁互为反射的两只闭小圆盘 $D,D'$。以垂直 $H$ 的那张三维平面为镜 $\Theta$，故 $D,D'$ 各仍在 $H$。取 $z$ 在镜的外侧、与 $D,D'$ 均有缓冲，且 $z\in H$。所有支撑于这些圆盘的复磁窗 $g_i$ 若满足 $|g_i|\le C f$，则
$$
        |\kappa(X(g_1),\ldots,X(g_4))|\le C' V_f^2d .                 \tag{2}
$$
对实或虚部各自用一只稍大的固定正光滑窗将它分成两只非负光滑窗之差，两只都不超过 $C'f$。对各非负窗及其子集和使用同向加窗的零点比较和四重极化，见前稿。所有常数只看高度，测试的导数可以增大。

取 $w\ge0$ 为 $D$ 内非零、紧支的二维 Gevrey 窗，阶数 $s>1$，即 $|\partial^j w|\le A^{j+1}(j!)^s$（任选一个坐标方向亦可）；例如在略小球内缩放 $\exp[-(1-|x|^2)^{-1/(s-1)}]$ 后在球外延零。固定平面单位轴 $e$，令
$$
       g_k(x)=w(x)|z-x|^3 e^{ik e\cdot x},\qquad
       A_k=X(g_k)X(\overline{g_k})-\mathbb E[X(g_k)X(\overline{g_k})].
$$
$w |z-x|^3$ 保持同一 Gevrey 阶；全部窗高度与 $k$ 无关。四根平面矩的反射范数由前稿的二维可积界定义，允许两只内部磁窗重叠。对同协方差广义自由磁根，$\langle(\Theta A_k)A_k\rangle_{\rm G}$ 仅为两组跨镜配对之和。任取其中一条二点腿，两个端点分别落在 $D,D'$，其核 $|x-y|^{-2\Delta}$ 对 $x$ 在固定复缓冲区解析。把振荡端 $e^{ik e\cdot x}$ 分部积分 $j$ 次，紧支窗及核的导数界给该二点积分至多 $C^{j+1}(j!)^s k^{-j}$。取 $j\asymp k^{1/s}$ 得 $C\exp(-c k^{1/s})$，另一条腿用定常上界即可。真实磁矩与此 GFF 范数之差正是 (2) 的四点连通量，所以
$$
           \langle (\Theta A_k) A_k\rangle\le C(d+ e^{-c k^{1/s}}).
                                                                         \tag{3}
$$

## 分数次幂的 Fourier 尾

若 $b_X>0$，把 $X\times X$ 在维三自旋二初级的投影单位化，取沿 $H$ 法向的无迹极化，记为 $U(z)$。两标量磁根和 $z$ 都在 $H$，三点结构中的单位方向也在 $H$，故与该极化的缩并是固定非零常数。分母恰由 $g_k$ 的 $|z-x|^3$ 吸收。球反射态给 $U(z)$ 固定的镜面范数，且
$$
   |\langle U(z)A_k\rangle|
     =c_\Delta\sqrt{b_X}\left|\iint w(x)w(y)e^{ik e\cdot(x-y)}
                              |x-y|^\alpha\,dxdy\right|,
                              \qquad \alpha=3-2\Delta\in(1,2).         \tag{4}
$$
可先将内磁对的重合区截掉：相应差双磁态的真镜范数趋零由[平面磁窗的部分对角估计](planar-charge-lee-yang.md)得出，(4) 右侧亦局部可积。因而真实磁对的高能投影与这次普通平面平滑相容。

说明 (4) 积分对所有充分大 $k$ 至少为 $c_w k^{-2-\alpha}$ 的绝对值。用
$|u|^\alpha=c_\alpha\int_{\mathbb R^2}(1-\cos(\xi\cdot u))|\xi|^{-2-\alpha}d\xi$，由对称性、旋转和缩放即证，$0<\alpha<2$ 保证积分收敛。设 $F=|\widehat w|^2$，被测数于是为
$$
 c_\alpha\int
     [F(ke)-\tfrac12F(ke+\xi)-\tfrac12F(ke-\xi)]|\xi|^{-2-\alpha}d\xi.
$$
$|\xi|<k/2$ 用二阶余项及 $F$ 导数的 Schwartz 衰减得 $O_N(k^{-N})$。外区的正项也为 $O_N(k^{-N})$；两个负项同号，在 $|\xi-ke|<1$ 的子集上 $F(ke-\xi)$ 的积分有固定正下界，因为 $\widehat w(0)>0$。故全式严格为负并有上述大小。结合 (3)、(4) 的真镜 Schwarz 即得
$$
      b_X\le C k^{2(5-2\Delta)}[d+\exp(-c k^{1/s})].
$$
当 $d$ 小，取 $k$ 为足够大的常数乘 $[\log(e+1/d)]^s$；$d$ 在紧的正区间以固定 $k$ 处理。由真实单窗方差及 Jensen，$d\le2$。这证明 (1)。

## 正磁荷的可见质量

对原荷谱 $\lambda>0$，记 $p_\lambda=\|s_\lambda\|^2$，$b$ 为原磁总权，另记 $\nu_\lambda=-\kappa_4(s_\lambda(f))/V_f^2$。则 $b_X=b\lambda/p_\lambda$、$d=\nu_\lambda/p_\lambda^2$。令 $B=2s(5-2\Delta)$。由 (1)，固定 $b,\Delta,f,s$ 后有
$$
 \nu_\lambda\ \ge\ c\,\frac{p_\lambda b\lambda}
                      {[\log(e+p_\lambda/(b\lambda))]^B} .             \tag{5}
$$
在小量区可代入 $d=c b_X/[\log(e+1/b_X)]^B$ 估计 $d[\log(e+1/d)]^B$，该函数在零点邻域严格递增；大于固定阈值的情形，$b_X$ 有共同上界，可调整常数。各正荷的真窗四累积量同号，(5) 可对任意谱集求和。令 $y_1(\lambda)$ 表示未单位化场 $s_\lambda(f)$ 的首个正虚 Lee–Yang 零点。由 $\sum_j y_j^{-2}\le p_\lambda V_f/2$ 和 $12\sum_j y_j^{-4}=\nu_\lambda V_f^2$，
$$
      y_1(\lambda)\le C(b\lambda)^{-1/2}
                          [\log(e+p_\lambda/(b\lambda))]^{B/2}.         \tag{6}
$$
故 $\lambda\ge h$ 的所有正荷各自在原磁同一窗的半径 $C(bh)^{-1/2}[\log(e+1/(bh))]^{B/2}$ 内贡献至少一个正虚零，重数须相加。它给定指定荷尺度时实际需要测到的有限虚场范围。有限或无穷荷能否从原临界模型的磁测量辨认，仍取决于其实际权重和零点。
