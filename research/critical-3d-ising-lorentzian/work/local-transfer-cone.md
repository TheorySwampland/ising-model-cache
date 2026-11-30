# 有限支撑时间零观测与整个原转移的谱锥

取单元的各向同性最近邻临界 Ising 无限自由态、原时间转移 $T=e^{-H}$ 和两枚横向平移。以格点单位计的真能量、真动量记为 $(h,k_1,k_2)$，其联合谱投影记为 $\mathsf E$。则

$$
  \mathsf E\!\left\{\sinh(h/2)<
                    \max_{i=1,2}|\sin(k_i/2)|\right\}=0 .         \tag{1}
$$

这推广了[单磁化谱锥](lattice-magnetic-cone.md)到整个转移 Hilbert 空间，包括偶、奇两扇区和局部多自旋产生的态。对于远离零动量的小角度，(1) 给相应坐标方向的显式能量空窗。结论用原无限格的对角反射；有限横截面的边界会破坏这些反射。

## 有限支撑源在对角转移中的远距系数

固定一个有界的时间零局部函数 $A$，不要求它在对角反射下保持不变。为证明 $k_1$ 方向的界，直接取 $A$ 沿原 $(t,x)$ 两个格轴平移的二维自相关 $C_A(t,x)$，即在其 Bochner 谱中先积去另一横向动量。$C_A(t,x)=\langle A\Omega,e^{-|t|H}U_x A\Omega\rangle$（平移符号可作一致的 Fourier 约定）。这也等于原欧氏概率下两个平移的 $A$ 的期望，故其二维 Bochner 测度 $\gamma_A$ 有限且非负。若 $A$ 复值，左因子取共轭。

只保留 $t+x$ 偶的中心，在 $u=(t+x)/2,\ v=(t-x)/2$ 坐标下记测度为 $\gamma_{\rm e}$。它是环面映射 $(\tau,k)\mapsto(\alpha,\beta)=(\tau+k,\tau-k)$ 对 $\gamma_A$ 的推前。对角面 $t+x=j$ 及 $t-x=j$ 的原条件平方同时可用。以 $u$ 为转移方向，一个整步为 $a_u=(1,1)$，横移 $a_v=(1,-1)$。沿 $a_u$ 的转移 $S$ 是正自伴收缩，并与横向酉平移 $V$ 对易。确实，两相邻层间作一次条件期望是 $L^2$ 收缩；整步经过偶、奇两层，在中间顶点层反射给 $S=S_1^*S_1$。亦可用两个相邻对角反射面直接作 OS 构造。此处两种对角坐标只用于原全格相关的重构，不改变原最终选择的 $H$。[原最近邻模型的对角正转移，命题 5.4、图 4](https://arxiv.org/html/1912.07973v4#S5.SS3)

取整数 $m$ 使 $A$ 沿 $u$ 方向的支持含于 $[-m,m]$。在 $u$ 正半空间取两个局部源 $\xi=\tau_{m a_u}A$、$\eta=\Theta_u\tau_{-m a_u}A$，其中 $\tau$ 表平移，$\Theta_u$ 在此表示只反射自旋位置，内积自带的共轭另计。两枚对角 OS 向量的范数均至多 $\|A\|_{L^2}$。 对 $n\ge2m$，精确有

$$
    C_A(n a_u+j a_v)
           =\langle \eta,S^{\,n-2m} V^j\xi\rangle_{\rm diag}.
$$

故正 $n$ 远尾是 $[0,1]\times\mathbb T$ 上某个有限**复**测度 $\mu_+$ 的 $(\lambda^{n-2m},e^{ij\beta})$ 混合矩，$\|\mu_+\|_{\rm TV}\le\|A\|_2^2$。负 $n$（可取 $|n|\ge2m+1$ 以避重）类同，所得记为 $\mu_-$。余下有限个 $n$ 中，$j\mapsto C_A(n a_u+j a_v)$ 依然是横向圆周上的有限复测度系数，直接用原经典概率的平移酉算子及 Cauchy–Schwarz 即得。以 $v$ 为法向也有完全相同的远尾加有限项公式。

## 不预设 Fourier 密度的联合解析

在 $0<\alpha<2\pi$，将这些 $n$ 系数求和。作为 $\beta$ 上的复测度，$\gamma_{\rm e}$ 在 $\alpha$ 方向具有相对于 $d\alpha/(2\pi)$ 的密度。它是有限个 $e^{in\alpha}$ 乘横向有限测度，加上正、负号两项

$$
     \int_{[0,1]}\frac{e^{\pm i n_\pm\alpha}}
                           {1-\lambda e^{\pm i\alpha}}
                                \,\mu_\pm(d\lambda,d\beta) .       \tag{2}
$$

其中 $n_\pm$ 是相应远尾的起点。可先将第 $n$ 项乘 $\varrho^{|n|}$ 再令 $\varrho\uparrow1$；在离开 $\alpha=0$ 的紧区即使 $\lambda=1$，极限核也有界。可能位于 $\alpha=0$ 的分布不进入这个开图。换取 $\beta$ 为法向得到对称的描述。

在实图 $0<\alpha<2\pi$、$-2\pi<\beta<0$，令 $\alpha=4\arctan(e^X)$、$\beta=-4\arctan(e^Y)$。将 $\gamma_{\rm e}$ 的该开图限制推到实 $(X,Y)$，再乘 $e^{-X^2-Y^2}$ 得有限测度 $\lambda_G$。对任意 $0<\theta<\pi/2$，其 Fourier 变换满足

$$
         |\widehat{\lambda_G}(\xi,\eta)|
            \le C_{\theta,A}\exp[-\theta\max(|\xi|,|\eta|)] .     \tag{3}
$$

证明时先以 $\beta$ 的有界测试 $e^{-Y^2-i\eta Y}$ 配 (2)，在图的端点赋零。此测试对所有实 $\eta$ 都至多一。对 $\alpha(X)$ 移 Fourier 轮廓至 $\operatorname{Im}X=\pm\theta$，要一并乘 Jacobian $2/\cosh X$。在该闭子条带，$e^{\pm i\alpha(X)}$ 一致有界，而 $(1-\lambda e^{\pm i\alpha(X)})^{-1}$ 对所有 $0\le\lambda\le1$ 至多 $C_\theta e^{|\operatorname{Re}X|}$。确实在任一有限实区间分母无零，在两个远端 $\alpha(X)=4e^X+O(e^{3\operatorname{Re}X})$ 或 $2\pi-4e^{-X}+O(e^{-3\operatorname{Re}X})$，与端点的偏移幅角离 $\pm\pi/2$ 有余量。高斯因子吸收这些增长及有限项，复测度的总变差给与 $\eta$ 无关的常数。于是可取 $e^{-\theta|\xi|}$；改用另一法向取 $e^{-\theta|\eta|}$ 即证 (3)。这一步未把方向交叉谱假设为正测度。

Fourier 反演给 $\lambda_G$ 在 $|\operatorname{Im}X|+|\operatorname{Im}Y|<\pi/2$ 内的联合全纯密度。除去高斯权及两个非零 Jacobian，得到 $\gamma_{\rm e}$ 在此图内相对于实 $d\alpha\,d\beta$ 的全纯密度代表。在 $\tau=ih$、$k>0$ 的线上，两幅角模均为 $\arctan(\sinh(h/2)/\sin(k/2))$。于是，对任意空间频率紧区 $I\Subset(0,2\pi)$，只要

$$
               \sinh(h_0/2)<\inf_{k\in I}\sin(k/2),
$$

这个折叠密度就在 $\tau=i[0,h_0]$ 的共同邻域解析，对 $k\in I$ 一致。这里取固定实提升，$\alpha=\tau+k,\ \beta=\tau-k$。这与单磁化的条带几何相同。

## 去角点以及稠密性

现在取任一非负光滑 $\phi(k)$ 支撑于 $I$。对 $\gamma_A$ 的空间动量乘 $\phi$ 后积掉所得时间 Bochner 测度，由**原时间方向**的正谱给出：物理 $(h,k)$ 测度为 $\mathsf E$ 关于 $A\Omega$ 的谱，时间 Fourier 核为 $\sinh h/(\cosh h-\cos\tau)$。$h=0$ 若有质量，另给 $\tau=0$ 的原子。这一表示不要求空间谱本来有密度。

把上述折叠全纯密度在空间 $k$ 上乘 $\phi$ 积掉，再减去角点项。局部群变换的两条原像是 $(\tau,k)$ 和 $(\tau+\pi,k+\pi)$，故这里只差固定 Haar 因子。角点项的两个平移都在积分中保留；它本身对 $\tau=i[0,h_0]$ 的邻域全纯，因为 $\pi+\tau$ 的实部离零模有余量，Poisson 核可直接对有限原联合谱积分。若有角点的零能原子，其时间频率 $\pi$ 不在此邻域。于是 $\phi$ 的原时间 Fourier 密度也解析横穿这条虚线段，并且在零的局部不含原子。由于时间零 $A$ 在原时间反射下不变，原时间谱核又实偶，虚轴延拓为实值。用 $w=1-\cos\tau$ 作原 Stieltjes 反演，如[磁化证明式 (5)–(6)](lattice-magnetic-cone.md)，得到

$$
     \int \phi(k)\,{\bf1}_{0\le h<h_0}\,
                         d\langle A\Omega,\mathsf E(h,k)A\Omega\rangle=0 .
$$

取可数个这样的区间、测试与阈值，得到 $A\Omega$ 的谱上 $\sinh(h/2)\ge|\sin(k_1/2)|$；对另一个空间方向重复。$\sin(k_1/2)=0$ 时该方向的结论本来就成立。全证以正空间测试作局部化，亦覆盖可能奇异的空间谱。

时间零局部函数的真空向量在最近邻原 OS Hilbert 空间稠密。具体可从有限加号盒证明无限分离平面的条件分解。将嵌套有限加号盒的配置以单调耦合取成随盒递减；极限为临界唯一态。固定分离平面配置 $\eta$，对一侧递增柱事件 $B$，有限盒中该侧的条件概率 $f_N(\eta)$ 随盒增大而递减（外部加号被自由自旋或固定的 $\eta\le+$ 替代），且是依赖有限平面坐标的递增函数。在耦合中 $\eta_N\downarrow\eta$，故 $f_N(\eta_N)\to\inf_M f_M(\eta)$：下界用 $f_N(\eta)$，上界先固定 $M$ 用 $f_M(\eta_N)$、再送 $M\to\infty$。对两侧递增柱事件，有限条件概率为两项之积；乘平面任意柱测试、取共同极限再用单调类，即得原态给定全平面的条件独立。这一论证也适用于前面的对角切面。于是任意未来柱函数的 OS 向量由其对时间零切片的条件期望在切片 $L^2$ 中表示，时间零柱函数在后者稠密。因此 (1) 中的正交投影在整个原空间为零。
