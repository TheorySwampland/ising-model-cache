# 预定隔离壳的正残差来自逆协方差的跳跃

在 $p_*>1$ 的[方差记录](trace-variance-scale.md)上，固定一枚有界立方壳和两枚非负非零的光滑体源 $u,v$，它们分别紧含在内盒与壳外，支撑可以取成两个预先指定的小球。用原临界磁化方差归一化。则对该记录上**每个**场聚点的同协方差高斯参考，给出壳内所有宏观体磁化后，$u,v$ 的残余协方差有同一个严格正下界。甚至只保留两个不相交的小球、给出它们之外的额外观测时，本文的双球下界仍适用。相应地，在原三维最近邻格上，
$$
 \liminf_R E[(m_{u,R}-L_{u,R})(m_{v,R}-L_{v,R})]>0, \tag{1}
$$
这里 $m$ 为知道全部壳自旋后的条件预测，$L$ 为同一批格点的最佳线性预测。壳的内外半径比可以在开始时任取，只需给源留出正的宏观距离。这使[非线性预测差](microscopic-shell-prediction.md)取得指定符号、固定构形及全记录的一致性。原场是否高斯尚不能由 (1) 单独决定。

## 原两点的径向表示

任意盒易感率归一的原二点切向具有连续旋转对称性，也见 Qiu 关于三维立方格反射正模型的预印本。该定理允许各子列的径向函数不同。[Qiu，三维二点的旋转不变性](https://arxiv.org/abs/2611.35889)

使用缓存中关于原最近邻模型的两个数学输入。关于坐标面和格点对角面的反射正性使任何磁化率归一的三维协方差聚点径向。其 Fourier 密度在本题的方差归一化下仍为
$$
 \rho(k)=F(|k|^2),\qquad
 F(s)=c_0+\int_{[0,\infty)}\frac{\nu(d\lambda)}{s+\lambda},\quad c_0\ge0,\quad
 \int(1+\lambda)^{-1}\nu(d\lambda)<\infty . \tag{2}
$$
$\lambda$ 是质量平方，$c_0$ 是可能的原点接触项所对应的常密度。两种归一化只差有正上下界的标量，可先取该标量收敛的子列。对任意原格尺度子列，滑动红外界给位置核的 $O(|x|^{-1})$ 远尾，格差估计给离开原点的紧性，格点镜面条件平方则传递到切向。原证明的式 (39)–(45) 核实这些输入，允许协方差随尺度振荡。[滑动红外界，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) · [任意协方差聚点，原格应用](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md#application-to-arbitrary-ising-tangents)

连续转角来自镜面正性的解析推论。去掉接触项后，每个允许法向的谱切片都是法向动量平方的 Stieltjes 函数，谱密度在高动量一致趋零。固定第三坐标及 $k_1^2+k_2^2=s>0$，令 $w=e^{2i\theta}$。坐标轴给复角函数在 $\mathbb C\setminus\mathbb R$ 上的全纯延拓，转过 $\pi/4$ 的两个面对角法向给在 $\mathbb C\setminus i\mathbb R$ 上的延拓。每个重叠象限都有实物理角的单位圆弧，两者因而拼成 $\mathbb C^\times$ 上的全纯函数。两条法向 Stieltjes 条带的联合估计和高动量衰减给 $o(M^2)$ 的圆周上界，$M=\max(|w|,|w|^{-1})$。Laurent 系数估计排除一切 $|m|\ge2$ 的角模，格子的四分之一转 $w\mapsto-w$ 再去掉 $m=\pm1$。故每个坐标平面的角函数恒定，得到二点的全部旋转。由一条法向的正 Stieltjes 测度在横动量趋零时取紧化弱极限，即得 (2)，可含零质量原子。[条带、双镜延拓与角模消去，式 (24)–(38)](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md#mirror-cancellation) · [正质量表示，式 (3)–(8)](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/radial-mass-representation.md)

非零 Stieltjes 函数的倒数是完全 Bernstein 函数，故忽略统一 Fourier 规范的正常数，
$$
 P(s)=F(s)^{-1}=\alpha+\beta s+\int_{(0,\infty)}\frac{s}{s+r}\,\kappa(dr),
 \qquad \alpha,\beta\ge0,\qquad \int(1+r)^{-1}\kappa(dr)<\infty . \tag{3}
$$
沿所选记录，每个极限的 $\kappa$ 都非零。如果它为零，$\beta=0$ 时是白噪声，与两个分离体源的正二点矛盾。$\beta>0$ 时谱密度至多 $(\beta|k|^2)^{-1}$，小尺度体源方差至多 $C\epsilon^{-1}$；所选记录在 $\epsilon=2^{-m}$ 上有 $c\,\epsilon^{-a}$ 下界，$a>1$。每一项均由同一子列得到。[Schilling–Song–Vondraček，定理 6.2、7.3](https://doi.org/10.1515/9783110269338)

## 一次跨过整个隔离壳的正贡献

以 $P(-\Delta)$ 表示逆协方差算子。它给一个带杀灭项的对称 Markov 半群，由 (3) 的从属 Brown 运动得到；也可先截断 $\kappa$ 用乘积公式再取极限。在两个有正距离的开集之间，它的非对角部分是负的卷积核，其相反数为
$$
 J(z)=\int_{(0,\infty)}\frac{r e^{-\sqrt r|z|}}{4\pi|z|}\,\kappa(dr)>0,
                     \qquad 0<|z|<\infty. \tag{4}
$$
这由 $s/(s+r)=1-r/(s+r)$ 和三维 Yukawa 逆变换给出；在紧正距离上核有界。Brown 部分无法在分开的两球间直接耦合，但 (4) 在任意两枚有正距离的有界球间都有正的下界。

取支撑在两球 $B_-,B_+$ 中的正源；若 $u,v$ 较大，可先在各自正的区域取小球和非零光滑子源。给任意壳 $S$ 施强度 $t\ge0$ 的非负局部势。先加全空间质量 $0<\epsilon\le1$，令 $P_\epsilon=P(-\Delta)+\epsilon$。按 Feynman–Kac，$\langle u,(P_\epsilon+t{\bf1}_S)^{-1}v\rangle$ 从下支配只允许在 $B_-\cup B_+$ 中存活的正传播；两球和观测区不交。可先用有界势，再用递增势得到离开两球即杀灭的形式限制。正性也允许以非负子源作下界。

将这个双球算子再拆成两个各自杀灭的块 $H_-,H_+$ 及负的有界跨球算子 $-T$，其中 $T(z,z')=J(z-z')$。两球距离保证这个扰动有界。由 Duhamel 展开后保留一次跨球，有
$$
 \langle u,(P_\epsilon+t{\bf1}_S)^{-1}v\rangle
 \ \ge\ \int_0^{s_0}\!\int_0^{s_0}
   \langle e^{-sH_-}u,\ T e^{-s'H_+}v\rangle\,ds\,ds'>0 . \tag{5}
$$
其余传播项也具有非负核。$s_0$ 可取任意小的固定正数，两个单球半群强连续，正源的剩余 $L^1$ 质量在短时保有一半。$\epsilon$ 取一所给的下界也适用于更小质量。

(5) 左边在 $\epsilon\downarrow0$ 后就是高斯参考在壳上给出有限强度带白噪声观测后的协方差。确实，记 $C=F(-\Delta)$，限制到有界壳的 $C_S$ 有界，由位置协方差局部有限及 Schur 界。有限质量时预解恒等式给 $C^\epsilon-C^\epsilon {\bf1}_S(t^{-1}+C^\epsilon_S)^{-1}{\bf1}_S C^\epsilon$。原测试上的二次型及 $L^2(S)$ 上的限制算子随质量撤去而单调收敛到对应 $C$，限制算子的共同范数由 $C_S$ 支付。因此在固定 $t>0$ 可传递该式。例如对非对角输入 $\mathbf1_S C^\epsilon v$，用 $(C-C^\epsilon)$ 的正型 Cauchy–Schwarz 及 $C_S$ 的范数即可得强收敛。再令 $t\to\infty$，Hilbert 投影或线性最小二乘的变分式给精确知道所有壳内测试后的残余协方差。所有这些极限共用 (5) 这个正下界。若测量区扩至两球之外，先取任意有界窗再耗尽，仍有同一下界。

## 常数与格点回归

上述正常数对方差记录的协方差聚点一致。其聚点集紧，$F(1)$ 上下有正界；这可由[格点及极限的坐标谱比值](microscopic-shell-prediction.md)在单位动量箱取积分，以及任一进一步极限的谱与 Lebesgue 等价得到。(2) 的同一比值给每个远离原点的紧正 $s$ 区间上 $F$ 的局部一致收敛。把 $P$ 的表示测度写成 $\kappa(dr)/(1+r)$，连同 $\alpha,\beta$ 作为 $r=0,\infty$ 处的端点质量，则总质量是 $P(1)$。在该紧化区间，核 $s(1+r)/(s+r)$ 连续，并在端点取 $1,s$。若找不到一个固定 $[r_0,r_1]\Subset(0,\infty)$ 在所有这些极限中承担至少 $c>0$ 的 $\kappa$ 质量，可取一列使每个紧内区质量都趋零。进一步极限的 $P$ 就只剩仿射项，与上述对每个聚点的排除相矛盾。故 (4) 在预定两球间有统一正下界。又 $P(|k|^2)\le C(1+|k|^2)$，从而对固定光滑紧支撑球内源有 $\langle u,H_-u\rangle\le C_u$，相应地 $\|(e^{-sH_-}-1)u\|_2^2\le C_u s$。两球有限体积把这个误差变为一致的 $L^1$ 误差，所以 (5) 的 $s_0$ 和正下界均可固定。

最后，对任一预定立方壳也可传递所有微观线性系数的投影，无需移动壳面。说明[支撑紧性证明](microscopic-shell-prediction.md)所需的一点。对有固定紧支撑的分布 $h$，其 $\rho$ 范数与权 $\widetilde\rho(k)=F(\max\{1,|k|^2\})$ 所给的 Fourier 范数等价。由 (2)，$\widetilde\rho\ge c/(1+|k|^2)$。因此低频上 $\sup_{|k|\le1}|\widehat h(k)|\le C\|h\|_{H^{-1}}\le C'\|h\|_{\widetilde\rho}$（对固定支撑用平滑截断），再用 $\rho$ 的低频可积性。高频两范数相同。另外 $\widetilde\rho(k)/\widetilde\rho(l)\le C(1+|k-l|)^2$，由 Stieltjes 核的径向比值直接给出。用 Young 不等式可知，乘一个固定空间光滑截断在该加权范数中有界。

故支撑在闭壳的 $h$ 可由有限个光滑分片分解：在每个壳面、棱或角的局部片中沿一个固定方向稍向壳内平移，在内侧凹角则向外脱离内立方体，再以小核抹平。立方壳的 Lipschitz 边界有这样的局部内向锥；选取比平移距离更小的平滑半径。平移在 Fourier 范数中强连续，分片乘法及紧支撑上的范数等价保证诸片可加回。这样得到支撑紧含在开壳的光滑逼近。引入格点线性最优回归的 (2)–(3) 中的紧性和极化，遂使其有符号交叉残余收敛至 (5) 所下盖的参考条件协方差。任一进一步协方差子列都保有共同正下界，即得 (1)。这里所识别的是线性投影和一个原格交叉误差，对整份非线性条件期望的极限仍未直接传递。
