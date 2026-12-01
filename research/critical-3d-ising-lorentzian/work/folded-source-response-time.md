# 单侧折叠磁源的邻根避让与余图扩散时间

取[轴向上端点窗口式 (6)–(7)](endpoint-axial-window.md)的真实试验。关于 $x_1=R$ 反射记为 $\theta$，单份 $0x$ 有源整数电流的折叠源分量条件于不接镜面，$S$ 包括该分量及其镜像，$D=\Lambda\setminus S$。原格近邻 $y\sim x$ 所留的磁腿是 $p_y H_R=G_D(y,\theta y)$，其中 $p_y=G_\Lambda(y,\theta y)$。先固定 $R$、取反射对称的自由外盒；所有下面的动力学估计先在每张这样的有限余图上成立。

## 与两份原有源流的近根分离相联

对一根预定的 $x,y$ 写 $a_x=G_\Lambda(0,x)-G_\Lambda(0,\theta x)$。另从**一份无源整数电流**折叠并揭尽附着镜面的分量，在源的一侧记其顶点为 $B$，余下半域为 $L$。在 $a_x>0$ 时有

$$
  a_xp_y E[H_R\mid x,y]=E_B[\mathbf1_{y\in B}G_L(0,x)].           \tag{1}
$$

先在一侧有源抽样中留住 $0,x$ 不附面而 $y$ 附面的记录，按源分量揭示，余图中 $y$ 附着的无源概率恰是 $G_D(y,\theta y)$。若改为先揭附面分量，余域两层分别为 $0x$ 源和真空，与无源揭示权相比恰多 $G_L(0,x)$。两次分解使用同一未归一质量。[Duminil-Copin–Panis，原式 (2.23)–(2.27)](https://arxiv.org/html/2404.05700v2#S2.SS2)

置 $u(L_0)$ 为两个相邻固定格根和距两根均至少 $L_0$ 的两个远端在原两份独立有源电流中的分离率上确界，允许格根取各坐标方向、远端相对位置任意。固定近根接通定理给 $u(L_0)\to0$。对 $|x|_\infty,R-x_1\ge 2L_0$，耗尽后有逐键上盖

$$
       a_x p_y E[H_R\mid x,y]
               \le C G(0,x)q(2|R-y_1|)\,u(L_0).                   \tag{2}
$$

事实上对 $\tau_z=(\sigma_z-\sigma_{\theta z})/\sqrt2$，$\sigma_y\sigma_{\theta y}=1-\tau_y^2$，附面分量的精确差场展开给

$$
 \begin{split}
 E_B[\mathbf1_{y\in B}G_L(x,0)]
 &+E_B[(G(y,x)-G_L(y,x))G_L(y,0)]\\
 &=\operatorname{Cov}(\sigma_y\sigma_x,\sigma_{\theta y}\sigma_0)
   -\operatorname{Cov}(\sigma_y\sigma_x,\sigma_{\theta y}\sigma_{\theta0}).
 \end{split}                                                        \tag{3}
$$

可先用 $E[\sigma_y\sigma_{\theta y}\tau_x\tau_0]=E_B[\mathbf1_{y\in B}G_L(x,0)-G_L(y,x)G_L(y,0)]$，再减两边的近对独立乘积，并用 $E_B G_L(y,0)=G(y,0)-G(y,\theta0)$。左边第二项和右边第二协方差均非负。右边第一协方差是两个交叉磁腿乘积各乘其真实分离率之和。$G(y,0)/G(x,0)$ 与 $G(x,\theta y)/G(y,\theta y)$ 均至多 $1/\tanh\beta_c$，由 GKS 的一格延伸即得 (2)。式 (3) 只用有限图代数，适用于 $p_*=3/2$，无需 Coulomb 振幅或标度场假设。[折叠差场的带标记展开 (9)](folded-vacuum-dirichlet.md#从同一份孔集旁的磁点向远源出发) · [固定邻根的一致接通 (2)](current-ergodic-intersection.md)

记 $M=M_{4R}=2+\max_{k\le4R}k^{3/2}q(k)$。临界 DCP 总通量下盖与 (2) 合起来，对 $1\ll L_0\le R/8$ 给

$$
     c\le C M^2\left[\sqrt{L_0/R}+u(L_0)\sqrt{R/L_0}\right].      \tag{4}
$$

根的 $2L_0$ 内盒只用 $H_R\le1$；其两腿和上盖 $Cq(R)\chi_{2L_0}\le CM^2(L_0/R)^{3/2}$。镜面领圈只用原差腿的格导数上盖 $C(j/R)q(\lfloor R/4\rfloor)$，$j=R-x_1$；各层计点后总费用至多 $CM^2\sqrt{L_0/R}$。其余用 (2)。$x_1\le R/2$ 部分裸磁腿乘积的和至多 $CM^2$。另一半 $G(0,x)\le CM R^{-3/2}$，按层求和剩 $CR^2M\sum_{j\ge L_0}(1+j)^{-3/2}$，得到 (4)。所有靠近 $R$ 的二点可用固定倍率轴向上盖，整数平移只改变常数。[真正的有源边界通量与镜面导数](endpoint-axial-window.md#真正要抑制的余图磁腿)

特别若 $p_*=3/2$，$M=R^{o(1)}$。取小的固定 $c_0$，令 $L_0=\lfloor c_0 R/M^4\rfloor$ 使 (4) 第一项小于左端的一半，于是

$$
                   u(\lfloor c_0 R/M^4\rfloor)\ge c'/M^4.         \tag{5}
$$

实际可以在 (2) 出现的配对、远端 $0,\theta y$ 或其平移中取此例，远近距离均位于 $[L_0,CR]$。因此每个充分大截止前，某对相邻根的真实磁流避让仍至少为 $R^{-o(1)}$。已知的无速率接通与 (5) 相容；若能在这些远距几何把该避让率统一上盖为固定负幂，便能排除端点。

## 同一余图内磁响应离开近邻的时间

以下从已抽出的**有源** $S$ 开始，在其真实镜像余图 $D$ 运行最近邻 Ising 的棋盘热浴。在 $L^2(\mu_D)$ 上令 $P,Q$ 分别把偶、奇子晶格全部自旋按其真实条件律更新，置 $T=PQP$。$P,Q$ 是自伴正交投影，$0\le T\le I$，一次 $T$ 对应三次全子晶格更新。有限自由图上热浴遍历。取 $f=\sigma_y$，$g=\sigma_{\theta y}$，$C=G_D(y,\theta y)>0$，$d=\operatorname{dist}_D(y,\theta y)$ 是保留的实际最近邻边给出的内在格距。定义

$$
 J_D(t)=\langle f,(I-T)T^t g\rangle_{\mu_D},\qquad t\ge0 .        \tag{6}
$$

$J_D(t)\ge0$ 且 $\sum_{t\ge0}J_D(t)=C$。事实上 $I-PQP=(I-P)+P(I-Q)P$。对两个递增函数，每项相应的单子晶格条件协方差非负，因为给定另一子晶格后，该子晶格上的自旋独立。$P,Q$ 都由铁磁的保序热浴实现，故 $f,T^tg,Pf,PT^tg$ 均递增。望远求和及有限图零场中心性给总质量。因此 $J_D/C$ 是一份正时间分布，测量这两个真实磁标记的平衡相关逐轮减少多少。

若 $3k<d$，有 $\langle f,T^kg\rangle=C$。一次子晶格投影可分为互相交换的单站热浴。作用于当前函数时，只须更新其支撑内的站，支撑至多向外扩一格。尚未抵达 $y$ 的每次更新都可在内积中移到 $f$，而 $f$ 在该批站以外，故这一步保持内积。于是对次数 $\le m=\lfloor(d-1)/3\rfloor$ 的每一多项式 $U$，有 $\langle f,U(T)g\rangle=C U(1)$。

对任意正整数 $n$，将 $z^n$ 在 $[0,1]$ 展开为 $\sum_{k=0}^n a_{nk}\mathsf T_k(2z-1)$，其中 $\mathsf T_k$ 为 Chebyshev 多项式，$a_{nk}=\Pr(|S_{2n}|=2k)$，$S_{2n}$ 是辅助的一维公平符号和。代 $z=(1+\cos\theta)/2$ 即是 $\cos^{2n}(\theta/2)$ 的初等恒等式。由于每个 Chebyshev 项的谱范数至多一，前 $m$ 项都给准确的 $C$，其余由公平和尾界支付，得

$$
    0\le\sum_{t<n}J_D(t)=C-\langle f,T^n g\rangle
             \le4\exp[-(m+1)^2/n].                                \tag{7}
$$

右边的公平和只给多项式展开及其界。左边的空间、穿孔、探针、温度、平衡态与更新全属于实际余图。因此对给定 $0<\eta<1$，在 $n\le(m+1)^2/\log(4/(\eta C))$ 时，至少 $1-\eta$ 的归一磁响应在 $n$ 轮以后。镜面对称保持格子两侧的奇偶，$T$ 与镜像交换。由 Cauchy–Schwarz 和 $T\ge0$，同一时刻的本地自相关 $\langle f,T^nf\rangle$ 至少为 $\langle f,T^ng\rangle\ge(1-\eta)C$。

还能分辨该点自己的低谱。令 $\nu_y^D$ 为 $T$ 在 $f$ 上的谱测度。对 $0<\delta<1$，将 $\mathsf T_m(2z/(1-\delta)-1)$ 除以其在 $z=1$ 的值。结果在 $[0,1-\delta]$ 上绝对值至多 $2e^{-2m\sqrt\delta}$，在 $[1-\delta,1]$ 上至多一，且上述交叉矩仍为 $C$。两反射点的谱范数相同，故

$$
                  \nu_y^D([1-\delta,1])\ge C-2e^{-2m\sqrt\delta}. \tag{8}
$$

有限图中 $f$ 与常数正交，(8) 的质量没有常数模贡献。由 DCP 端点窗口，几何概率至少 $c/D_R=R^{-o(1)}$ 的真实记录有 $j=R-y_1\ge R^{1-\kappa}-O(1)$ 且 $C\ge c q(2j)/D_R\ge R^{-3/2-o(1)}$。在每份这样的余图上，(7) 给至少一半磁响应必须经历 $c d^2/\log R$ 轮；(8) 在 $\delta=C_1(\log R)^2/d^2$ 内给至少 $c q(2j)/D_R$ 的近一谱质量。$d\ge2j$，实际源簇造成的任何更长绕行都会提高时间下盖。这一结论读到具体邻孔自旋，而不只检测大外盒的整体谱隙。端点、尺度与时间阈值固定后先作自由耗尽；也可在各个充分大的自由盒上取上述几何概率的下极限，不预设无穷孔图上的全局谱隙。$T$ 是原 Ising 平衡态上的辅助随机动力学；它的近一谱与题面的实时间转移生成元尚未建立识别。
