# 单个有限盒比值的误差怎样改变原二点振幅

在三维最近邻临界零场无限自由态，以欧氏格球计算
$$
 H_R=\sum_{|x|\le R}G(x),\qquad B_R^{\rm E}=\sum_{|x|\le R}G(x)^2,\qquad
 c_R=\frac{H_R^2}{\omega R^3 B_R^{\rm E}},\qquad \omega=4\pi/3.
$$
$H_R$ 是一个原点 FK 簇的平均球内体积，$B_R^{\rm E}$ 是两份独立原点簇在球内的平均公共体积。邻单元证明 $c_R\to c>0$ 选择全尺度的二点形状。在本单元的衰减指数约定下，写
$$
 Y(z)=\frac1{1+\sqrt{1-z}},\qquad g=3Y(c),\qquad p=3-g .
$$
实际可取的正极限 $c\le3/4$，$0<p<3/2$。以下给出从这一比值的误差恢复**未归一**振幅的推导。它使用邻单元的正极限选择定理以及原格逐点 Yukawa 展开的解析、谱支撑输入。[欧氏球比值的正极限定理](../../critical-3d-ising-uniqueness-scale-path/work/participation-ratio.md) · [原格逐点展开](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)

记 $\widehat c_R$ 为下节的有限自由盒、实际降温读数；也可以全文取 $\widehat c_R=c_R$。设候选常数 $0<c<1$；考察比值趋于 $c$ 的分支。下列绝对可积、有符号积分收敛或式 (1) 的误差假设都会自动保证这一极限，无须另行验证。

- 若 $\int_{R_0}^\infty|\widehat c_R-c|\,dR/R<\infty$，则存在固定 $0<A<\infty$ 使各方向 $G(x)\sim A|x|^{-p}$。若差最终同号，该积分有限也是固定振幅的必要条件。差非负且积分发散时 $|x|^pG(x)\to\infty$；差非正且积分发散时该量趋零。
- 若实际读数满足 $\widehat c_R=c+b/\log R+e(R)$，其中 $e$ 在 $dR/R$ 下绝对可积，则存在有限正常数 $A$ 使
$$
        G(x)\sim A|x|^{-p}(\log|x|)^{\,3Y'(c)b} .                      \tag{1}
$$
这里的等价式也固定了对数校正以外的前因子。
- 对可改变符号的误差，令 $l_R=(1+\log R)^{-2}$，$D_R=(\widehat c_{R e^{l_R}}-\widehat c_{R e^{-l_R}})/(2l_R)$。若有符号积分 $\int(\widehat c_R-c)\,dR/R$ 收敛，固定振幅成立当且仅当
$$
       \int_{R_0}^\infty [(\widehat c_R-c)^2+D_R^2]\,\frac{dR}{R}
                <\infty .                                               \tag{2}
$$
在同一有符号积分前提下，(2) 发散时 $|x|^pG(x)\to\infty$。一般有符号漂移与平方项的完整公式见 (5)。原模型上 $\widehat c_R$ 是否有正极限、其误差是否可积，均未确定。这条轨迹无须先选择单根簇体积尾的指数。

## 只用有限自由盒的读数

取 $W=\lceil R(1+\log R)^6\rceil$，在横纵三向均有限的自由立方 $Q_W$ 取同一逆温 $\beta_c-v$，其中 $v=[W R^2(1+\log R)^6]^{-1}$。取上述球中相对于盒心的有限二点和与平方和，代回同一个比值定义 $\widehat c_R$。对所有充分大的 $R$ 都有
$$
                  |\widehat c_R-c_R|\le C(1+\log R)^{-6}.             \tag{3}
$$
事实上每个位移的自由边界损失由六个面镜像二点之和上盖，在球中至多 $Cq(\lfloor c_0W\rfloor)\le C H_R/(R^2W)$，最后一步用滑动红外。温度损失由 Lebowitz 四点上界沿 $\beta$ 积分，单个位移至多 $C v B_{C W}^{\rm E}\le C' v W$，其中对邻接边两腿用 Cauchy–Schwarz，末步用三维红外。GKS 使两项损失非负。若每点总损失至多 $d$，则两种球读数的相对损失分别至多 $C R^3d/H_R$ 及 $2H_Rd/B_R^{\rm E}\le C R^3d/H_R$。临界 $G(x)\ge c(1+|x|)^{-2}$ 给 $H_R\ge cR$，代入 $W,v$ 即得 (3)。这里半径可取实数，立方外盒取整不改变界。该温度按精确 $\beta_c$ 指定。[自由边界镜像、滑动红外与热导数](cylinder-resolvent.md)

上述积分条件能够自行选择极限。对 $0<h<1/2$，欧氏格壳 $R<|x|\le e^hR$ 含至多 $C R^3(h+R^{-1})$ 个站。壳上的二点与平方二点分别至多 $C H_R/R^3$、$C B_R^{\rm E}/R^3$，由 MMS 及内接小球求和。因此 $|c_{e^hR}-c_R|\le C(h+R^{-1})$，再用 (3) 即有有限读数在对数尺度上的渐近等度连续性。若 $\int(\widehat c_R-c)\,dR/R$ 收敛，在某列仍离 $c$ 固定距离便会产生固定对数宽度、固定符号且积分绝对值有正下界的区间，违反 Cauchy 条件。对于式 (1) 的假设，将 $c$ 换为 $c+b/\log R$ 作同样判断。因此第一条充分条件只需检验一个有限盒标量相对某个正常数的绝对可积误差。

## 比值导数的非负二阶项

设对数半径 $u=\log R$。用原格展开中的正 Laplace 振幅 $L$ 置 $f(t)=L(t^{1/3})/(4\pi t^{1/3})$，$t=R^3$。引入
$$
 F(t)=\int_0^t f(v)\,dv,\qquad U(t)=\int_0^t f(v)^2\,dv,\qquad
 C(u)=F(t)^2/[t U(t)],\qquad y=t f(t)/F(t).
$$
原点的两个积分均有限。$f$ 单调，故 $0\le y\le1$。逐格积分及原格绝对余项给
$H_R=\omega F(R^3)+O(R)$，$B_R^{\rm E}=\omega U(R^3)+O(\log(2+R))$。第一项的单点误差为 $O(r^{-2})$，第二项为 $O(r^{-3})$，球面边层的对应费用至多 $O(R)$、$O(1)$。格胞内微分估计使用 $L\le C,\ |L'|\le C/r$。由 (3) 及邻单元正极限定理，$q(R)$ 正则变化、指数 $-p$，方向一致恢复由径向展开给出。于是 $H_R=R^{3-p+o(1)}$、$B_R^{\rm E}=R^{3-2p+o(1)}$，存在 $\eta>0$ 使 $C(\log R)-c_R=O(R^{-\eta})$。特别 $\widehat c_R-C(\log R)=O((1+\log R)^{-6})$。

以撇号表 $u$ 导数。$C$ 在尾部具有一致有界的前三阶导数。确实 $|(r\partial_r)^j[L(r)/r]|\le C_j L(r/2)/r$，其与 $f(r^3)$ 的比由已选的正则变化有界。对两个积分的上端微分，再用 $tf/F\le1$、$tf^2/U\le1$ 即得所述界。因 $C\to c$，有 $C',C''\to0$，可依次用固定短步差商与一致有界高阶导数证明。因此
$$
 C'(\log R)=D_R+O((1+\log R)^{-4}).
$$
这里光滑中心差分的误差为 $O(l_R^2)$，有限盒值误差为 $O((1+\log R)^{-6}/l_R)$。后者在整个对数半轴可积。

写 $d(z)=2\sqrt{1-z}$、$\Delta=y-Y(C)$。由定义直接微分，
$$
  (\log C)'/3=2y-1-Cy^2=d(C)\Delta-C\Delta^2,\qquad
  (\log F(e^{3u}))'=3y .                                               \tag{4}
$$
解根时 $1-Cy>0$，故 $y=(1-\sqrt{1-C-C'/3})/C$。将 (4) 解为 $3y=3Y(C)+C'/[C d(C)]+3C\Delta^2/d(C)$。中项是 $C$ 的一个光滑原函数的全导数，因 $C\to c>0$，积分趋于有限常数。定义
$$
 P_c(z,w)=3\left[Y(z)-Y(c)-Y'(c)(z-c)
 +\frac{z}{d(z)}
       \left(\frac{1-\sqrt{1-z-w/3}}{z}-Y(z)\right)^2\right].
$$
在 $(c,0)$ 的邻域此函数非负，且 $P_c(z,w)\asymp_c (z-c)^2+w^2$。第一项用 $Y''(c)>0$，第二项中括号对 $w$ 的导数在 $(c,0)$ 严格为正，对 $w=0$ 恒为零。最后 $y\to Y(c)>0$，格点与连续二点相对渐近一致，所以 $\log[R^p q(\lfloor R\rfloor)]-\log[F(R^3)/R^g]$ 趋于常数。积分 (4)，把光滑变量换回 $\widehat c_R,D_R$，更换的误差绝对可积，得某个有限实数 $k_0$ 使
$$
 \log[R^p q(\lfloor R\rfloor)]
  = k_0+3Y'(c)\int_{R_0}^R(\widehat c_s-c)\frac{ds}{s}
      +\int_{R_0}^R P_c(\widehat c_s,D_s)\frac{ds}{s}+o(1).           \tag{5}
$$
因此即使一次漂移的原函数有极限，平方项仍单独决定能否保留有限振幅。这一步已经支付真实格距、降温及外盒误差。

## 绝对可积误差与单侧漂移

若 $\int|C-c|\,du<\infty$，对 $\int(C')^2du$ 分部积分，边界项 $(C-c)C'$ 有界，体项 $-\int(C-c)C''du$ 绝对收敛。故 (2) 自动成立。若 $\widehat c_R-c$ 最终同号且绝对积分发散，记 $A(u)=\int^{u}|C-c|\,dv$，由 $C-c\to0$、$C''\to0$ 得
$\int^{u}(C-c)^2dv=o(A(u))$、$\int^{u}(C')^2dv=o(A(u))$，第二式用同一次分部积分。有限盒替换的绝对积分费用有界，故 (5) 中一次漂移的符号决定振幅的极限方向。

在 (1) 的分支，$C(u)=c+b/u+\widetilde e(u)$，其中 $\widetilde e$ 绝对可积、有界，且具有有界的二阶导数（由 $C$ 的导数界）。同一分部积分给 $\int(\widetilde e')^2<\infty$，从而 $\int[(C-c)^2+(C')^2]<\infty$。式 (5) 留下 $3Y'(c)b\log\log R$ 和一个收敛的加数，即得 (1)。这一结论给实际有限读数的 $1/\log R$ 系数规定了可在原格量上检验的对数校正。

[正 Yukawa 谱的振荡例](oscillating-spectrum.md)给出一次漂移积分收敛但 (2) 发散的显式例子，原径向振幅按对数正幂增长。它检验了 (5) 中平方项对正谱类的必要性。
