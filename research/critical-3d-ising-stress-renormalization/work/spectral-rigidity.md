# 指数质量矩的原格应力分支

取实际三维最近邻临界 Ising 磁矩收敛子列，记极限为 $X$，采用质量（非质量平方）的约定
$$
 C=c_0\delta_0+K,\qquad
 K(x)=\int_{[0,\infty)}\frac{e^{-m|x|}}{4\pi|x|}\,\rho(dm).
 \tag{1}
$$
对某个 $a>0$，设 $\int e^{am}\rho(dm)<\infty$。下列三个条件中任一即足以使整条给定子列的极限磁场为高斯，因而在同一子列上有支撑收缩的原格一次应力，其与任意固定磁阶的混合分布满足含重叠测试的完整平移 Ward 恒等式。

1. $\rho(\{0\})=0$ 且 $\int_{(0,1)}\log(1/m)\rho(dm)<\infty$。
2. 已知去掉 $c_0\delta_0$ 接触后的分离 Schwinger 函数来自满足全部 Gårding–Wightman 公理的标量场。特别地，若本条切向的全磁矩已知欧氏不变，下证的聚类和增长界便给出所需重构。
3. $\rho=A\delta_m$，其中 $m\ge0,A\ge0$。该分支有一个不经 Wightman 重构的四点证明。

[入口新列的全切线旋转定理及采用复核](../input/foundation.md)现已给出每条实际磁切线的全欧氏协变和任意平面反射正性。式 (2) 因而对所有仿射平面成立，$Y$ 的欧氏协变由独立白噪声的特征泛函直接传递。结合下面的式 (4) 和聚类，条件 2 对本模型的每条磁子列均已支付。故只要存在正指数质量矩，上述一次 Ward 就在预给的原子列上成立，允许零质量原子、任意低质量行为与任意 $c_0$。指数质量矩本身仍是谱假设。

第一项容许延伸至无穷大的连续质量谱，第二项容许零质量原子与其他质量共存，第三项包含纯接触。应力结论使用上一轮的[原格谱滤波与接触构造](spectral-contact.md)，仅涉及一次插入。以下给出的新增判断是从**二点谱**推得此前构造所需的**全磁场高斯性**。原临界谱是否满足上述条件仍待确定。

## 去接触后的 OS 空间

原模型的[全部碰撞矩分解](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md)写成对互不相交指标对所作的 $c_0\delta$ 收缩。其余指标上的矩 $s_n$ 是可积于紧集的密度，并等于分离点的原磁矩。特别是 $s_2=K$，而 $0\le s_{2k}\le\mathcal W_{2k}[K]$ 几乎处处。后一个不等式是先在分离点取原 Ising 配对上界，再利用碰撞集 Lebesgue 零测。[Gibbs 接触分裂](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gibbs-contact-splitting.md)给出矩为 $s_n$ 的随机温和分布 $Y$，及独立白噪声 $W$，使 $X\stackrel{\rm law}=Y+W$、$\operatorname{Cov}W=c_0 I$。

对严格位于一个正半空间的实有限测试多项式 $P$，令 $D_cP$ 表示相对于 $c_0 I$ 正规序的多项式，即对有限个场坐标作用 $\exp[-\tfrac12 c_0\sum_{ij}(f_i,f_j)\partial_i\partial_j]$。白噪声的高斯积分给出 $\mathbb E_W[(D_cP)(y+W)]=P(y)$。白噪声在两个严格相反半空间独立，故对原格保留的镜像 $\theta$
$$
 \mathbb E_X[\overline{\theta D_cP(X)}\,D_cQ(X)]
 =\mathbb E_Y[\overline{\theta P(Y)}\,Q(Y)].
 \tag{2}
$$
于是 $Y$ 满足镜面反射正性，且正规序映射在 OS 商及完备化上等距。三角变换在有限多项式上可逆，像含稠密的正时多项式。它与沿镜面平移及许可的正时平移交换，故原坐标 OS 空间的闭圆锥谱约束转移到 $Y$。同样适用于对角镜面。对于相隔充分远的两个紧支多项式，取同一正规序后用白噪声在两支撑之间的独立性，便把 $X$ 的聚类转移给 $Y$。$X$ 的聚类来自实际磁场的关联性及二点函数在平移到无穷远时衰减，见下引原切向聚类论证。Schwartz 情形随后由一致矩界逼近。

## 从欧氏切向场到 Baumann 条件

$\rho$ 有限，故 $K(r)\le \rho([0,\infty))/(4\pi r)$。若 $K\ne0$，它径向单调，紫外可取任一 $1<u<2$ 作 $r^{-u}$ 上界。Tonelli 给出
$$
 4\pi\int_1^\infty K(r)\,dr
 =\int\!\left(\int_1^\infty \frac{e^{-mr}}{r}\,dr\right)\rho(dm).
 \tag{3}
$$
括号在 $m=0$ 为无穷，对 $m\downarrow0$ 是 $\log(1/m)+O(1)$，在 $m\ge1$ 有界。故分支 1 精确给出可和尾。分离解析性、坐标及对角反射、配对支配、圆锥谱保留在刚才构造的层次上。径向 $K$ 于是满足原[可和包络点插入与旋转引理 (17)–(25)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)。该引理给出 $Y$ 的**全阶**欧氏不变性。若本已知 $X$ 的欧氏不变性，部分配对分解或白噪声特征泛函的除法也直接给出 $Y$ 的欧氏不变性。

为检查 OS 增长，取 $w(x)=(1+|x|)^{-5}$ 和 $D=\iint w(x)K(x-y)w(y)\,dxdy<\infty$。固定的 Schwartz 半范数 $p(f)=\sup |f|/w$ 使
$$
 |s_{2k}(f_1\otimes\cdots\otimes f_{2k})|
 \le (2k-1)!!D^k\prod_{j=1}^{2k}p(f_j).
 \tag{4}
$$
这就是 Osterwalder–Schrader II §IV.1 式 (4.2) 的充分增长条件 $E0''$，系数至多阶乘增长。所有 $s_n$ 都是温和分布，奇阶为零。结合置换对称、式 (2)、欧氏不变和聚类，OS 重构给出局域标量 Wightman 场以及唯一平移不变真空。[Osterwalder–Schrader II](https://doi.org/10.1007/BF01608978)

由两点 Yukawa 核的欧氏时间 Laplace 表示，重构的 Wightman 两点谱测度是质量壳 $\theta(p_0)\delta(p^2-m^2)d^3p$ 依 $\rho(dm)$ 的混合，差一无关的正 Fourier 常数，其中 $p^2=p_0^2-|\mathbf p|^2$。接触项没有进入这个式子。每个质量壳对测试的绝对值由同一个 Schwartz 半范数控制，因为对 $N>1$
$$
 \int_{\mathbb R^2}\frac{(1+|\mathbf k|)^{-N}}{2\sqrt{|\mathbf k|^2+m^2}}\,d^2\mathbf k
 \le \pi\int_0^\infty(1+r)^{-N}dr .
$$
因此 $e^{a\sqrt{p^2}}\widetilde W_{2,T}\in\mathcal S'$。Baumann 定理在三时空维给出广义自由场，Wightman 连通矩在阶数大于二时为零。欧氏延拓给出严格有序时刻的 Wick 矩，从而几乎处处给出 $s_{2k}=\mathcal W_{2k}[K]$。由于 $s_n$ 是密度，此等式在全空间分布意义成立。填回全部接触收缩便得 $S_{2k}(X)=\mathcal W_{2k}[C]$，由矩确定性得整条子列的高斯极限律。若分支 2 的重构已知，直接从质量壳论证起步，无须式 (3)。[Baumann, *J. Math. Phys.* **27** (1986), 828–831](https://doi.org/10.1063/1.527188)；[Fernández–Fröhlich–Sokal, §15.1.5, Prop. 15.14](https://webspace.science.uu.nl/~ferna107/papers/root.pdf#page=408)

## 单质量的欧氏证明

设 $A>0$ 且 $K=AG_m$，令 $L=-\Delta+m^2$。严格正半空间的测试 $g$ 满足 $\|Y(Lg)\|^2_{\rm OS}=0$，因为反射后支撑相离且 $L G_m=0$ 于原点外。以 OS Cauchy–Schwarz 对正侧三磁场测试，得到 $L_{x_1}s_4=0$ 于第一点在负侧、其余三点在正侧的分离开集。实解析延拓到三维四个互异有序点的连通构型空间。各协方差配对在此也满足该方程，故 $L_{x_1}u_4=0$，其中 $u_4=s_4-\mathcal W_4[K]$。

固定互异的 $x_2,x_3,x_4$。原电流的四点界给出
$$
 |u_4|\le2\min(K_{12}K_{34},K_{13}K_{24},K_{14}K_{23}).
$$
在 $x_1\to x_i$ 时选取不把这两点配在一起的通道即得有界性。有界的 $L$ 的调和函数在三维的孤立点可去。取半径 $\epsilon$ 的截断，分布分部积分中二阶截断导数的 $L^1$ 范数为 $O(\epsilon)$，一阶项更小。延拓后椭圆正则性给出全空间光滑解。上面的配对也给出 $u_4\to0$ 于无穷远，故由最大值原理（$m=0$ 时也可用 Liouville 定理）得 $u_4=0$。全部碰撞分解使 $X$ 的四阶累积量没有对角余项。由[修订后的正源 Lee–Yang 缺口界 (3.2)、(5.2)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)，任意固定非负包络的四次缺口为零即迫使全部固定偶阶的 Wick 缺口测度在该窗内为零。于是 $S_{2k}(X)=\mathcal W_{2k}[C]$，任意实 Schwartz 混合测试用正包络和矩确定性处理。旧稿引用的逐组高阶表达式已经撤回，此处用的是高斯旁观矩的修正系数。若 $A=0$，配对支配直接使 $Y=0$，只留下白噪声。以上两条实质途径均可带任意 $c_0\ge0$。

得到高斯性后，[谱接触构造](spectral-contact.md)在固定紧支测试集将质量投影、原格条件得分和局部两槽的误差沿同一磁子列对角化。其散度中的接触由 $K$ 部分的各质量场方程与 $c_0\delta_0$ 部分的白噪声收缩共同给出。结论覆盖任意有限磁阶，不要求该支具有尺度唯一性，亦未建立无限质量谱下应力自身的有限反射范数。
