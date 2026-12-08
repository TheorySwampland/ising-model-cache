# 一个反演缺陷控制任意 Möbius 极点

采用[弱耦合解析性](analytic-replica.md)中的同一相似协变候选、球面归一体积与 Riesz 二点。令 $N=(0,0,0,1)$ 是原立体投影的北极，$S=-N$，$R(v,w)=(v,-w)$ 是单位反演的球面作用。令 $T$ 是 $n$ 点的实 $L^2$ 张量，按每个磁端维数 $\Delta$ 变换，并恰好具有原场的全相似协变性。例如取 $T=c_n$（偶数 $n\ge4$）或磁 Wick 矩 $T_n=\mathbb E[:X^{\otimes n}:_G]$；在 $0<\Delta<9/8$，两类张量的平方可积性分别见[各阶累积量](all-order-replica.md)及[阶乘求和](analytic-replica.md)。以下定量常数中的 $b=3-2\Delta>0$。

对球面 Möbius 变换 $g$，令 $\omega_g$ 为其线元放大率，故 $dm(gu)=\omega_g(u)^3dm(u)$。约定
$$
 (\pi_n(g)T)(g u_1,\ldots,g u_n)=T(u_1,\ldots,u_n)\prod_i\omega_g(u_i)^{-\Delta}.
$$
记 $d_n(\theta)=\|\pi_n(g)T-T\|_2$，$\theta=\angle(N,gN)$。此量只依赖 $\theta$，并满足
$$
 \tfrac12\sin(\theta/2)\,d_n(\pi)\le d_n(\theta)
 \le C(1+nb)d_n(\pi),\qquad 0\le\theta\le\pi.                       \tag{1}
$$
特别地，每一个移动 $N$ 的变换都检测到单位反演的同阶误差。上界对平移、伸缩参数任意大的 Möbius 变换也成立。关键输入是原场的相似性，并未假定它关于反演不变。

## 极点与实际缺陷密度

$N$ 的稳定子 $P$ 恰为欧氏相似群。对每个 $p\in S^3$ 选 $k_p\in O(4)$ 满足 $k_pN=p$，设 $F(p)=\pi_n(k_p)T$。任何两个选择相差一个固定 $N$ 的转动，故 $F$ 定义唯一。因为 $k_{gN}^{-1}g\in P$，恒有 $\pi_n(g)T=F(gN)$。同理 $F(gp)=\pi_n(g)F(p)$。特别 $O(4)$ 在此 $L^2$ 上酉，$F$ 连续且其两点距离是夹角的函数。

记 $W=F(S)-F(N)=\pi_n(R)T-T$。以北极投影的欧氏坐标作平移 $x\mapsto x+a$，记对应球面变换为 $s_a$，其把 $S$ 送到夹角 $\theta$ 的 $p$ 时，$|a|=\cot(\theta/2)$。因 $s_a$ 固定 $N$，有 $F(p)-F(N)=\pi_n(s_a) W$。直接变元代换给出整个角剖面的精确公式
$$
 d_n(\theta)^2=\int_{(S^3)^n}|W(u_1,\ldots,u_n)|^2
   \prod_{i=1}^n
   \left[1+a\cdot v_i+\tfrac12 |a|^2(1-w_i)\right]^{-b}\,dm^n,
 \qquad u_i=(v_i,w_i).                                                 \tag{2}
$$
方括号的倒数即 $\omega_{s_a}$，来源是 $(1+|x|^2)/(1+|x+a|^2)$。这使单次单位反演的空间误差平方密度足以恢复所有极点夹角的整体平方误差。对每个有界实 $a$ 紧集，分母有统一正下界，在小复邻域可选同一解析支并受控，故 (2) 在 $0<\theta<\pi$ 实解析，且在 $h=\pi-\theta=0$ 有偶的解析延拓。

例如若 $d_n(\pi)>0$，以 $|W|^2dm^n/d_n(\pi)^2$ 取期望。由其 $O(3)$ 不变性和 $R$ 不变性，(2) 在 $a=0$ 的展开给出
$$
 \frac{d_n(\theta)^2}{d_n(\pi)^2}=1+|a|^2\!
 \left[-\frac{bn}{2}+\frac b6\mathbb E\sum_i |v_i|^2
                    +\frac{b^2}{6}\mathbb E\Big|\sum_i v_i\Big|^2\right]+O_{n,b}(|a|^4).       \tag{3}
$$
这里 $W$ 在同时反射所有端点时变号，因而每个 $w_i$ 的期望为零。式 (3) 只用误差的平方积分，没有对原相关函数逐点求导。

## 角谱中的偶数阶

令 $A_l$ 为 $F\in L^2(S^3;L^2((S^3)^n))$ 对极点变量的第 $l$ 次球谐投影的范数平方。以均匀 $p$ 为中心，对夹角 $\theta$ 的 $q$ 再作均匀平均。球面球谐的加法公式给
$$
 d_n(\theta)^2=2\sum_{l\ge1} A_l[1-\varphi_l(\theta)],\qquad
 \varphi_l(\theta)=\frac{\sin((l+1)\theta)}{(l+1)\sin\theta},\qquad
 d_n(\pi)^2=4\sum_{l\ {\rm odd}} A_l .                                 \tag{4}
$$
例如作用于第 $l$ 次球谐的定角平均乘子是取值于该夹角的归一化纬向球谐，$S^3$ 上即 $U_l(\cos\theta)/(l+1)$。各求和均绝对收敛。奇数 $l=2j+1$ 时，在 $0\le\theta\le\pi/2$ 有 $\varphi_l(\theta)=\cos\theta\, U_j(\cos2\theta)/(j+1)\le\cos\theta$。此区间上若 $\varphi_l(\theta)<0$，则 $(l+1)\theta\ge\pi$，故 $|\varphi_l(\theta)|\le1/2$。在另一半区间用奇宇称，得到对所有奇数 $l$ 的 $1-\varphi_l(\theta)\ge(1-\cos\theta)/4$，证明 (1) 左界。

尽管 (4) 的最后一式只直接测量奇次分量，相似性也约束偶次。令 $h=(1+nb)^{-1}$，取 $\theta=\pi-h$。此时 $|a|=\tan(h/2)\le h$，平移的最大线元放大率为 $\exp(2\operatorname{arsinh}(|a|/2))\le e^{|a|}$。式 (2) 给 $d_n(\pi-h)^2\le e\,d_n(\pi)^2$。偶数 $l\ge2$ 上 $\varphi_l(\pi-h)=\varphi_l(h)$，且
$$
 1-\varphi_l(h)\ge c\min(1,l(l+2)h^2).
$$
当 $(l+1)h\le3$ 时，把 $\varphi_l(h)$ 写成对 $j=0,\ldots,l$ 的 $\cos((l-2j)h)$ 平均，用 $1-\cos x\ge c x^2$ 及这些整数的平方平均 $l(l+2)/3$。在余下范围用 $|\varphi_l(h)|\le[(l+1)\sin h]^{-1}\le\pi/6$。代入 (4) 遂得
$$
 \sum_{l\ge2,\ l\ {\rm even}}\min\!\left(1,\frac{l(l+2)}{(1+nb)^2}\right)A_l
 \le C\sum_{l\ {\rm odd}} A_l.                                         \tag{5}
$$
于是 $\sum_{l\ge1} A_l\le C(1+nb)^2d_n(\pi)^2$，由 (4) 给 (1) 右界。特别是 $l\gtrsim1+nb$ 的全部偶次能量只付绝对常数。该结论单靠球面旋转不变性并不能给出，(2) 中的原场相似协变至关重要。

## 从一次反演控制整族场律

对[匹配协方差的高斯观察](analytic-replica.md) $\sqrt\lambda X+(I-\lambda G)^{1/2}\xi$，以 $B_{\lambda,p}$ 记输入为 $g_*\mu$（$gN=p$）时相对标准白噪声的密度。这里 $g_*$ 含磁场的共形权重；$g_*\mu=(k_p)_*\mu$，因而各输入都有相同 Riesz 协方差。写
$$
 E_\lambda(\theta)=\tfrac12\|B_{\lambda,N}-B_{\lambda,p}\|_2^2
  =\tfrac12\sum_n \frac{\lambda^n}{n!}d_n(\theta;T_n)^2 .
$$
Parseval 等式在某个 $\lambda_0>0$ 成立。对 $0<\lambda'<\lambda\le\lambda_0$，由 (1) 逐项相加可得
$$
 \tfrac14\sin^2(\theta/2) E_{\lambda}(\pi)\le E_{\lambda}(\theta),
 \qquad
 \sup_\theta E_{\lambda'}(\theta)\le
 \frac{C_b}{(1-\lambda'/\lambda)^2}E_{\lambda}(\pi).                   \tag{6}
$$
最后一步用 $(1+nb)^2(\lambda'/\lambda)^n\le C_b/(1-\lambda'/\lambda)^2$。若首个不同矩出现在 $n$ 阶，(1) 还给每个 $p\ne N$ 的同阶 Wick 矩差严格为正，比 $n$ 低的张量由 (1) 右界保持相同。因此任意这样的 Möbius 变换都在同一首阶留下可测差异。

对实际双层磁耦合，在任意固定弱强度 $t$，同向与 $g$ 配对的重整化配分函数之差也至少是单位反演之差的 $\sin^2(\theta/2)/4$ 倍。事实上将输入场律换成 $(k_p)_*\mu$，连续双副本证明中的两点、正磨光与有符号能量比较原样成立。按[连续双副本的内积公式](continuum-replica.md)，该差正比于 $\|L_{\mu,t}-\pi(k_p)L_{\mu,t}\|_2^2$，比例常数与 $p$ 无关。加权通道密度仍固定于稳定 $N$ 的 $O(3)$，故 (4) 的奇次下界直接适用。全场反演问题仍要求单位反演的实际缺陷为零。

## 碰撞中心与两个极点

任取两极点 $p\ne q$，记相应张量差为 $W_{p,q}=F(p)-F(q)$。在以 $S$ 为原点、以 $N$ 为无穷远的立体坐标 $u(x)$ 中，取 $k_z S=z$ 的球面等距，定义 $C_\epsilon(z)=k_z u(\{|x|<\epsilon\})$。这就是球面角半径 $2\arctan\epsilon$ 的球帽。若 $W\ne0$，有一个与 $p,q,z$ 无关的 $A_T>0$ 使
$$
 \lim_{\epsilon\downarrow0}\epsilon^{-nb}
     \int_{C_\epsilon(z)^n}|W_{p,q}|^2\,dm^n
   = A_T\,\mathbf1_{\{z=p\ \mathrm{或}\ z=q\}}.                      \tag{7}
$$
因而由平方缺陷在全体端点共同碰撞时的局部质量，可以确定这两个极点的无序位置。此处 (7) 是每个给定中心的数值极限。

写 $d_\epsilon:u(x)\mapsto u(\epsilon x)$、$g=k_zd_\epsilon$。将 (7) 左侧积分变元换回 $C_1(S)^n$，被积函数恰为
$$
 |F(g^{-1}p)-F(g^{-1}q)|^2\,
 \prod_i\left(\frac{1+|x_i|^2}{1+\epsilon^2|x_i|^2}\right)^b.
$$
权在固定积分区间一致有界并一致收敛。若 $z$ 与 $p,q$ 都不同，$g^{-1}p,g^{-1}q$ 同趋北极，$F$ 的 $L^2$ 连续性给零；在远离 $p,q$ 的闭集上趋零一致。若 $z=p$，则 $g^{-1}p=S$ 而 $g^{-1}q\to N$，故
$$
 A_T=\int_{C_1(S)^n}|W|^2\prod_i(1+|x_i|^2)^b\,dm^n .
$$
$z=q$ 同理。共同伸缩固定 $N,S$，故也固定 $W$。若 $W$ 在此球帽乘积上为零，放大球帽到任意半径就会得到 $W=0$ 几乎处处，证明了严格正性。

式 (7) 给一个临界可积性约束。令 $p_c=3/\Delta>2$。在任一极点 $z=p,q$，取 $C_\epsilon(z)^n\setminus C_{\epsilon/2}(z)^n$，其平方缺陷积分为 $[A_T(1-2^{-nb})+o(1)]\epsilon^{nb}$。该环带的乘积体积为 $O(\epsilon^{3n})$；Hölder 不等式于是使 $|W_{p,q}|^{p_c}$ 在每个小二进环带的积分有同一个严格正的下界，幂指数因 $3n-n\Delta p_c=0$ 正好相消。甚至可把各环带限于所有端点两两距离均与 $\epsilon$ 可比的固定形状区域：在单位环带选取 $W$ 的平方积分为正且离开部分对角线的紧子集，再使用同一个缩放极限。因此，只须在一个极点附近对此类构型证明 $L^{3/\Delta}$ 局部可积，就能排除该张量的反演缺陷；有缺陷时，累加 $j$ 个这样的充分小尺度至少产生与 $j$ 成正比的积分。此阈值描述全体端点向指定极点收缩，与只融合部分端点时的[短对碰撞质量](replica-collision.md)不同。

## 原场四点在普通中心的首个非零项

现在专取磁场的四点连通核 $T=c_4$（也就是四阶磁 Wick 矩），仍取 $0<\Delta<9/8$。原格的镜面斜率界把 (7) 在 $z\ne p,q$ 处的零极限改善了整整两个尺度幂。存在同一候选的一个常数 $B_4\ge0$，使每个这样的 $z$ 满足
$$
 \lim_{\epsilon\downarrow0}\epsilon^{-(4b+2)}
 \int_{C_\epsilon(z)^4}|W_{p,q}|^2\,dm^4
 =16 B_4\frac{|p-q|^2}{|p-z|^2|q-z|^2}.                              \tag{8}
$$
右侧距离均为球面弦长。等式还在 $L^1(dm(z))$ 成立。$B_4>0$ 当且仅当四点层破坏反演；若破坏，则一个普通中心也足以用 (8) 识别，且其位置依赖由三个弦长完全确定。

**四点极点导数可平方积分。** 对固定球面端点 $\mathbf u$，令 $H_{\min}(\mathbf u)=\min_{ij|kl}G_{ij}G_{kl}$，选实现最小值的配对 $\pi$。改变立体投影极点不会改变三个配对的比。由原场[四点电流与镜面斜率比较](conformal-comparison.md)，沿极点变化有
$$
 F(p)(\mathbf u)=-2H_{\min}(\mathbf u)p_\pi(X_p),\qquad
 |\nabla_p F(p)(\mathbf u)|
 \le C\Delta H_{\min}(\mathbf u)\sum_i|p-u_i|^{-1}.                  \tag{9}
$$
这里 $X_p$ 是以 $p$ 投影所得的欧氏四点。简要地，平直磁二点的对数导数由 $1-u_i\cdot p$ 的对数导数给出；$|\nabla\log(1-u_i\cdot p)|\le 2/|p-u_i|$。四点缺口对六条边的斜率非负，按六边的二次齐次性，各边对数变化的加权和至多为其最大绝对值乘二。除以选定配对并用 $0\le p_\pi\le1$ 得 (9)，在几乎处处的可微点成立，分离区内用局部 Lipschitz 延拓。整体负号来自 $c_4=M_4-\sum_\pi G_\pi$。

$H_{\min}^2$ 的积分至多为 $\operatorname{Tr}G^4$，因为可用两个不同配对的乘积上盖。它在四个坐标同时作 $O(4)$ 旋转下不变，每个单坐标的边缘因此都恰为其总质量乘以 $dm$。由 $\int |p-u|^{-2}dm(u)<\infty$，得到 $\|\nabla_p F\|_{L^2(dm^4)}^2\le C\Delta^2\operatorname{Tr}G^4$ 的一致上界。沿大圆弧积分 (9) 即得 $F$ 到 $L^2(dm^4)$ 的全局 Lipschitz 界：几乎所有端点组的四个标记均不在弧上，可先逐组积分，再用 Minkowski 不等式。

实际上 $F:S^3\to L^2(dm^4)$ 为强 $C^1$。对任一平面转动的一参数酉群，前述差商有界使 $F(N)$ 属于该群生成元的定义域；这是对谱测度用 $2(1-\cos(h\xi))/h^2$ 和 Fatou，随后由支配收敛得到强导数。有限个坐标平面的生成元均可如此使用。它们指数的乘积给出单位元邻域的局部坐标，利用酉作用强连续、逐个因子取差，并以群共轭把各方向输回单位元，所得微分随群元强连续。等价地，在极点的光滑局部转动截面上得到 $dF$。特别 $\lim_{h\to0}d_4(h)^2/h^2=\|(dF)_N e\|_2^2<\infty$（$e$ 为任一单位切向）。(1) 保证非零缺陷时该导数范数严格为正。

**中心放大。** 对 $z\ne p,q$ 的 (7) 证明，记 $x_p=u^{-1}(k_z^{-1}p)$，同理取 $x_q$，容许 $x=\infty$；设 $I x=x/|x|^2$、$I\infty=0$。放大后的两极点均在 $N$ 附近，切向位移之差为 $\epsilon v+O(\epsilon^2)$，其中 $v=2(Ix_p-Ix_q)$。因此在 $L^2$ 中有
$$
 \epsilon^{-1}[F(g^{-1}p)-F(g^{-1}q)]\longrightarrow (dF)_N v .
$$
加权帽积分的极限即为 $B_4|v|^2$，其中
$$
 B_4=\int_{C_1(S)^4}|(dF)_N e|^2\prod_i(1+|x_i|^2)^b\,dm^4 .
$$
$O(3)$ 各向同性使该常数不依赖单位切向 $e$。当 $W\ne0$ 时它严格为正：$F(d_Lp)=\pi_4(d_L)F(p)$ 在 $N$ 的导数给 $\pi_4(d_L)(dF)_N e=L^{-1}(dF)_N e$。若导数在此帽乘积上为零，将帽伸缩至任意大即会使其在全空间为零。最后，弦长公式给 $|v|=4|p-q|/(|p-z||q-z|)$，即 (8)。

对中心变量也可取极限。放大后的弦长精确等于 $|p-q|\sqrt{\omega_{g^{-1}}(p)\omega_{g^{-1}}(q)}$。令 $a_p=|p-z|/2$，则 $\omega_{g^{-1}}(p)=\epsilon/[a_p^2+\epsilon^2(1-a_p^2)]$。故强 Lipschitz 界及固定积分域权上界把 (8) 左边控制为常数乘 $|p-q|^2/(|p-z|^2|q-z|^2)$。该函数对不同的 $p,q$ 在三维球面可积，支配收敛遂给 $L^1(dm(z))$ 结论。

因而对所有碰撞中心求平均还有显式极限
$$
 \lim_{\epsilon\downarrow0}\epsilon^{-(4b+2)}
   \int dm(z)\int_{C_\epsilon(z)^4}|W_{p,q}|^2dm^4
 = 16 B_4 (\pi-\theta)\tan(\theta/2),\qquad \theta=\angle(p,q).
$$
$\theta=\pi$ 时右边取连续值 $32B_4$。事实上核 $|p-z|^{-2}$ 的第 $l$ 次球谐乘子为 $1/(l+1)$，可由 $(1-2s\cos\theta+s^2)^{-1}=\sum_{l\ge0}s^l U_l(\cos\theta)$ 与球谐加法公式令 $s\uparrow1$ 得到。两核卷积在 $p\ne q$ 时为 $\sum_{j\ge1}\sin(j\theta)/(j\sin\theta)=(\pi-\theta)/(2\sin\theta)$；也可先取 Abel 参数，分离点的空间积分用两个可积端点奇性支配。再乘弦长平方即得上式。
