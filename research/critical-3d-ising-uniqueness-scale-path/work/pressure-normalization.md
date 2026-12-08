# 本征磁压的归一化、协方差选择与纯幂子列

在临界零场平移不变态中令
$$
 P(h)=\lim_{N\to\infty}N^{-3}\log\langle e^{h S_N}\rangle,
 \qquad S_N=\sum_{x\in[0,N)^3\cap\mathbb Z^3}\sigma_x .
$$
取固定的非负非零光滑紧支撑窗口 $\psi$，记 $b_R^{-2}=\operatorname{Var}\sum\psi(x/R)\sigma_x$，$K_R=R^3P(b_R)$。以下用到本单元已有的场紧性、矩的一致可积性、切场的旋转不变二点测度、$b_R^{-2}\asymp R^3\chi_R$ 及 $\chi_N/\chi_R\lesssim (N/R)^2$（$N\ge R\ge1$）。磁压与倾斜态均沿实磁场。全文的正则变差、纯幂磁压和有限压力记录均在使用处明确列作假设。

## 两个可测标量怎样选定全部二点函数

使用辅助窗口 $g(x)=e^{-|x|^2/2}$，令 $d_R^{-2}=\operatorname{Var}\sum_x g(x/R)\sigma_x$，$J_R=R^3P(d_R)$。有 $d_R\asymp b_R$。下界来自正窗口内的小立方体，上界可把高斯尾部分成边长 $R$ 的方块，对块磁化用协方差 Cauchy–Schwarz，再求和高斯权重。此论证还使高斯窗口及其各个固定伸缩可以在原有紧支撑切场上取矩极限。$d_R$ 连续严格递减至零，因为各项协方差非负，且有正的对角项严格增加。

考虑三个命题：

1. 按原窗口 $\psi$ 归一化的所有全空间切场具有同一个二点测度。
2. $P(h)$ 在 $h\downarrow0$ 正则变差，指数为 $q$。
3. $J_R$ 在 $R\to\infty$ 正则变差，指数为 $\kappa$。

**任意两个命题推出第三个。** 这时 $d_R$ 正则变差，指数记作 $-y$，且
$$
     qy=3-\kappa,\qquad C(x)=c|x|^{-(6-2y)},\qquad 2y-3\in[3/2,2].
$$
最后一个区间用本单元已接入的 $\chi_R/R^{3/2}\to\infty$ 与红外上界；若只采用 $\chi_R\gtrsim R^{4/3}$，则区间左端为 $4/3$。$c>0$ 由所选择的窗口归一化决定。

首先证明命题 1 等价于 $d_R$ 正则变差。若二点极限唯一，则 $d_{sR}/d_R$ 对每个 $s>0$ 有唯一正极限，因为其平方的倒数是以 $g$ 归一化的场在 $g(\cdot/s)$ 的方差。高斯归一化通过窗口方差的比从原归一化取得，分母有一致正下界。该极限按伸缩参数相乘，可测，故为 $s^{-y}$。反之若 $d_R$ 正则变差，每个高斯归一化的切场在 $g(\cdot/s)$ 的方差均为 $s^{2y}$。平移和旋转不变性给出
$$
 \pi^{3/2}s^3\int_{\mathbb R^3} e^{-|z|^2/(4s^2)}\,dC(z)=s^{2y}.
$$
因此 $|z|^2$ 对二点测度的推前由拉普拉斯变换唯一确定。由于 $2y-3>0$，没有原点原子，逆变换给出所示径向幂律。转换回原窗口仅需除以唯一的窗口方差。指数范围来自 $d_R^{-2}\asymp R^3\chi_R$。

其次，$J_R\gtrsim1$：对原窗口用 $\langle e^X\rangle\ge1+\langle X^2\rangle/2$，并用包含其支撑的立方体的磁压上界，再用 $d_R\asymp b_R$ 及 GHS 的固定倍数比较即可。立方体压力上界由 FKG 拼块给出。另一方面 $P(d_R)\le d_R$ 和 $d_R\lesssim R^{-3/2}$ 保证若命题 3 成立，则 $0\le\kappa\le 3/2<3$。命题 1、2 推命题 3 是复合正则变差。命题 2、3 推出 $d_R=P^{-1}(R^{-3}J_R)$ 正则变差。这里 $1\le q\le2$，来自凸性和 GHS。命题 1、3 则对严格单调的 $R\mapsto d_R$ 取反函数，得 $P(h)=R(h)^{-3}J_{R(h)}$ 正则变差。所用反函数法则可由把固定倍数夹在两个相邻的幂律伸缩值之间并应用单调性直接得到。三种情形均给出所示指数恒等式。

特别地，如果 $J_R$ 缓变（允许趋于无穷），**全部协方差的唯一性等价于实标量 $hP'(h)/P(h)$ 当 $h\downarrow0$ 有极限**。极限存在时等于 $q=3/y$。正向使用磁压凸性，以 $P((1\pm\epsilon)h)$ 的差商夹逼导数，再令 $\epsilon\downarrow0$；逆向在 $[h,th]$ 上积分对数导数。磁压在 $h>0$ 可微。该判据仍须验证缓变与导数极限；它只决定二点测度。

## 用单位磁压刻画纯幂场与极限次序

定义唯一 $H_R>0$ 使 $R^3P(H_R)=1$，并令 $a_R=H_R/b_R$，$Y_R(f)=H_R\sum_x f(x/R)\sigma_x$。由于 $K_R\gtrsim1$，$a_R\lesssim1$。当 $K_R\ge1$ 时，凸性与 GHS 给出
$$
       K_R^{-1}\le a_R\le K_R^{-1/2}.
$$
故 $Y_R$ 紧且沿指定半径序列趋于零场恰当且仅当 $K_R\to\infty$。必要性可用一致可积性测量 $\operatorname{Var}Y_R(\psi)=a_R^2$，充分性来自原归一化场的紧性。有限 $K_R$ 的子列总有非零场聚点。

对整数 $N\ge R$，令
$$
    Q(R,N)=(R/N)^3\log\langle e^{H_RS_N}\rangle.
$$
FKG 拼块给出 $Q(R,N)\le1$，且每个固定 $R$ 下 $\lim_{N\to\infty}Q(R,N)=1$。另一方面零场 Gaussian domination（或沿正源积分 GHS）给出
$$
   Q(R,N)\lesssim R^3H_R^2\chi_N
       \lesssim a_R^2 (N/R)^2 .
$$
因此若 $K_R\to\infty$，所有 $1\le N/R=o(a_R^{-1})$ 的扩大窗口均只给出趋零压力；要见到任意固定正比例，必须 $N/R\gtrsim a_R^{-1}\ge \sqrt{K_R}$。这是热力学极限与切场极限可交换性所需的定量尺度。

若 $P(h)$ 正则变差且 $1<q<2$，则 $H_{sR}/H_R\to s^{-3/q}$。对每个压力归一化切场 $Y$，FKG 立方体上界及自旋矩的 GKS 正性给出
$$
  \log\langle e^{tY(f)}\rangle\le C_f |t|^q,
    \qquad p_Y(t)\le |t|^q,
$$
其中 $f$ 可为实的有符号光滑紧支撑函数，$p_Y$ 为本单元定义的切场恒定源体压力。第一式用包含支撑的方块和 $|f|\le\|f\|_\infty$，第二式对立方体本身取极限，保留其精确体积系数；立方体指标的取极限也可先用带微小外扩支撑的光滑上包络。非零切场的正方差窗口排除高斯场，因为实高斯对数母函数按 $t^2$ 增长。该切场在伸缩窗口的方差 $\le C s^{6/q}$，因 $a_{sR}$ 有统一上界，故也没有二点接触原子。此处只需选定非零压力归一化聚点，无须假设所有半径的 $K_R$ 有上界。

若更强地 $P(h)\sim A h^q$（$0<A<\infty,\ 1<q<2$），则无须重新选取慢变因子，$Z_R(f)=R^{-3/q}\sum f(x/R)\sigma_x$ 满足
$$
 Z_R=(A^{1/q}+o(1))Y_R,\qquad
 \operatorname{Var} Z_R(\psi)\sim (A/K_R)^{2/q}.
$$
于是任意给定 $v>0$，存在原格点场的固定单位系数纯幂子列、其极限窗口方差为 $v$，当且仅当 $Av^{-q/2}$ 是 $K_R$ 的有限聚点。所有这类非零极限均非高斯，且继承原场的 OS 性质。因 $R\mapsto K_R$ 连续，全部可能的窗口方差组成区间（$K_R$ 无界时包括零）。这些标量判据不提供高阶相关函数的唯一性。

## 磁压指数的两个端点

由 $\chi_R/R^{3/2}\to\infty$ 可在全体小磁场加强均场幅度界。事实上 $d_R^{4/3}=o(R^{-3})$，而 $P(d_R)\gtrsim R^{-3}$，并且 $d_R$ 连续遍历所有充分小的正数。因此
$$
       P(h)/h^{4/3}\longrightarrow\infty,\qquad
       P'(h)/h^{1/3}\longrightarrow\infty .
$$
第二式用凸性 $hP'(h)\ge P(h)$。特别地，有限非零纯幂磁压幅度排除 $q=4/3$；若只有正则变差，该端点须带趋于无穷的慢变因子。

另一端不需要纯幂幅度。**若 $P$ 正则变差，且有任何一条趋于无穷的半径子列使 $K_R$ 有界，则 $q>6/5$。** 当 $q<6/5$ 时，$H_R$ 的变差指数为 $-3/q<-5/2$，而红外界给出 $b_R\gtrsim R^{-5/2}$，故 $a_R\to0$。

证明临界情形 $q=6/5$。定义 $V_R=\operatorname{Var}Y_R(g)=(H_R/d_R)^2$，$V_* = \limsup_{R\to\infty}V_R<\infty$。若有所述有界子列，则 $V_*>0$。取达到上极限的子列及其切场 $Y$。令 $W(s)=\operatorname{Var}Y(g(\cdot/s))$。因 $H_R/H_{sR}\to s^{5/2}$，对一切 $s>0$ 有
$$
       W(s)/s^5\le V_*=W(1).
$$
另一方面，写本单元的 OS 二点谱表示为接触项 $c_0\delta_0$ 加上 $(4\pi r)^{-1}\int_{[0,\infty)}e^{-mr}\,d\rho(m)$。于是 $W(s)/s^5$ 为非负的 $c'_0s^{-2}$ 加上 $\int k(sm)\,d\rho(m)$，其中 $k(u)=\mathrm{const}\int_0^\infty v e^{-v^2/4-uv}dv$ 严格递减。这一函数在 $s\le1$ 必等于 $V_*$，故 $c_0=0$ 且谱仅支于 $m=0$。切场的协方差正好是非零无质量自由协方差。

应用无质量 Jost–Schroer–Pohlmeyer 定理，重建后的场为自由场。真空唯一性亦可直接由 $1/r$ 衰减和关联场的 Newman 协方差界验证：相距趋于无穷的两组局部场特征函数的关联趋于零，局部特征函数的有限线性组合稠密。重建给出的 Wick 等式先在互异点成立；零场格点的偶矩测度受二点配对乘积之和控制，传到极限后，各配对乘积的密度局部可积且不带任何碰撞对角线质量，所以等式延及所有窗口。任一正方差光滑正源因此具有高斯母函数，违背以上 $O(|t|^{6/5})$ 磁压上界。矛盾排除 $V_*>0$。综上，若磁压正则变差且有有限压力子列，必有 $6/5<q\le4/3$；若还存在有限非零纯幂磁压幅度，则两个端点均为开端点。

还有一个直接作用于原二点下指数的推论。若 $P$ 正则变差且某列 $K_R$ 有界，由 $K_R\gtrsim1$、$H_R\asymp b_R$ 以及 $H_R=R^{-3/q+o(1)}$，该列上有 $\chi_R=R^{6/q-3+o(1)}$。再用平面删键的 $G(Re_1)\asymp\chi_R/R^3$，得到
$$
                 p_*\le 6-6/q .
$$
因此只要该磁压指数严格小于 $4/3$，一条有界的压强子列就足以推出 $p_*<3/2$。这里只要求正则变差，磁压的慢变振幅可以没有极限。

在全体小场的下界中还可保留既有边际增益的大小。由 $d_R^{-2}\asymp R^3\chi_R$ 有精确的常数倍比较 $P(d_R)/d_R^{4/3}\asymp J_R(\chi_R/R^{3/2})^{2/3}$。若采用[全尺度边际增益](../../critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)中 $\chi_R/[R^{3/2}(\log\log R)^\sigma]\to\infty$ 的版本，则
$$
 \frac{P(h)}{h^{4/3}(\log\log(1/h))^{2\sigma/3}}\longrightarrow\infty .
$$
这里 $J_R\gtrsim1$ 且 $\log(1/d_R)\asymp\log R$，故遍历 $h=d_R$ 即得；对 $P'(h)$ 同样可保留此因子。

无质量自由场刻画可参见 Fernández–Fröhlich–Sokal, *Random Walks, Critical Phenomena, and Triviality in Quantum Field Theory*, Proposition 15.13。[原文](https://webspace.science.uu.nl/~ferna107/papers/root.pdf#page=408)
