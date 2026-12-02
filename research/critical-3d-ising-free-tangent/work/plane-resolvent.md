# 同一横向动量上的时间转移余量

取三维最近邻、零场、精确临界模型。沿用[三动量择一](three-momentum.md)，若易感率不满足其中的一倍率条件，则有实际尺度 $R_j\to\infty$，在同一横向动量附近，**原自旋的转移谱在一次有界滤波下有至少 $0.0425$ 的方差**。在有限周期截面的无限长圆柱上，这个余量又等于一枚指定的非线性层源滤波后到磁向量的距离。把一倍率条件译为非高斯子列时，仍需该页所引的条件定理。

## 三个法向频率

记 $u_\parallel=(1/4,1/4)$，$|u_\parallel|^2=1/8$。选三个数

$$
 a=1/8,\qquad b=7/8,\qquad c=31/8,
 \qquad \theta_R(s)=2\arcsin(\sqrt{s}/(2R)).
$$

设 $R=2^n$ 取自三动量择一中达到门槛的子列，并抽取共同的径向协方差切向。对于 $s=a,b,c$，动量 $R(u_\parallel/R,\theta_R(s))$ 的极限长度平方依次为 $1/4,1,4$。归一谱在正八分体紧集局部一致收敛。因此三个 $g(s)=\widehat G(u_\parallel/R,\theta_R(s))$ 与三动量定理中的读数，在各自除以 $\chi_R$ 后之差趋零，且三个极限都严格为正。写 $q(s)=g(s)^{-1}$，得到

$$
 \liminf_j D\ \ge\ d_*:=5-3\sqrt2,\qquad
 D=\frac{5q(b)-q(c)-4q(a)}{q(b)}.                         \tag{1}
$$

横向动量也可逐尺度改动 $o(1/R)$，同时避开谱分解的零测例外集。三个法向频率始终共用同一横向读数。[原谱的穿孔连续版本](../../critical-3d-ising-lorentzian/work/microscopic-shell-prediction.md) · [旋转切向及归一](three-momentum.md)

## 有界的磁谱滤波

对一个横向磁态 $v$，写 $T$ 为正的时间转移，$d\mu_v(x)$ 为它在 $[0,1]$ 上的谱测度。有限圆柱取 $v=|\Pi|^{-1/2}\sum_y e^{ik\cdot y}Z_y\Omega$，也可取横向波包。无限体积在几乎处处的横向纤维取相应的磁谱，其总质量是该横向动量的等时结构因子。正时间的相关是 $\int x^n\,d\mu_v(x)$。正法向频率的双侧时间傅里叶核为

$$
 K_s(x)=\frac{1-x^2}{(1-x)^2+x s/R^2},\qquad
 g(s)=\int K_s\,d\mu_v.                                      \tag{2}
$$

无限模型的三维协方差谱有密度，投影到横向动量亦绝对连续；相同的正时间转移给上述分解。对几乎处处的横向动量，法向密度与 (2) 几乎处处相等，两者在正法向频率有连续版本，故可取三个指定点。这只用有限正频率上的连续有界核。端点 $K_s(0)=1$ 保留每个法向频率的接触贡献。[Aizenman–Duminil-Copin，第 5.3 节及附录 A.3](https://arxiv.org/html/1912.07973v4#S5.SS3)

在磁谱空间置

$$
 X(x)=\frac{x}{b x+R^2(1-x)^2},\qquad
 u=K_b(T)^{1/2}v/\sqrt{g(b)},\qquad 0\le X\le1/b .
$$

下文也以 $X$ 表 $X(T)$。逐谱点有 $K_s=K_b/[1+(s-b)X]$。令 $Q=I-uu^*$、$B=QXQ|_{u^\perp}$、$w=QXu$。在 $\mathbb C u\oplus u^\perp$ 上对 $I+(s-b)X$ 作 Schur 补，得到

$$
 \frac{q(s)}{q(b)}=1+(s-b)\langle u,Xu\rangle
     -(s-b)^2\langle w,[I+(s-b)B]^{-1}w\rangle.
$$

由 $c-b=3$、$b-a=3/4$，常数和一次项在 (1) 精确消失，余下

$$
 D=\left\langle w,\frac{45/4}{(I+3B)(I-3B/4)}w\right\rangle,
 \qquad \|w\|^2=\operatorname{Var}_{K_b\,d\mu_v/g(b)} X.             \tag{3}
$$

分母对应的标量二次式在 $[0,8/7]$ 上为正且凹，在端点的最小值为 $31/49$。故 (1) 同一列上的原磁谱满足

$$
 \liminf_j\operatorname{Var}_{K_b\,d\mu_v/g(b)}X
     \ge\frac{124}{2205}(5-3\sqrt2)>0.0425.                         \tag{4}
$$

谱变量 $x=e^{-E}$ 时 $X=[b+2R^2(\cosh E-1)]^{-1}$。谱展宽的读数已经包含高能端点 $X=0$，并且同一横向动量的任意单极点都给零。式 (4) 容许一部分权重向 $RE\to\infty$ 逃逸。

## 最近邻层源与有限能带

先在有限横向圆柱的奇扇区计算。其 $0<T<I$ 可逆。令

$$
 H=R^2(T+T^{-1}-2),\quad W=R(T^{-1}-T)^{1/2},\quad z=Wv,
 \quad e=z/\|z\|,\quad P=I-ee^* .
$$

有 $g(s)=\langle z,(s+H)^{-1}z\rangle$。记 $A=PHP|_{e^\perp}$、$r=PHe$、$d\mu_r(t)=d\langle r,\mathbf1_{(-\infty,t]}(A)r\rangle$。再次用 Schur 补，再将三个有理函数通分，得到

$$
 q(s)=\frac{s+\langle e,He\rangle-\langle r,(s+A)^{-1}r\rangle}{\|z\|^2},
 \qquad D=\frac{45}{4\,\|z\|^2 q(b)}
       \int\frac{d\mu_r(t)}{(a+t)(b+t)(c+t)}.                     \tag{5}
$$

这枚残差只涉及指定的原层源。用[单步最近邻共轭恒等式](cylinder-transfer.md)的记号，置 $\gamma=2\cosh(2\kappa)-2$，令 $j_y(\eta)=-2\sinh(2\kappa)\sinh(\beta\sum_{x\sim_\parallel y}\eta_x)\Omega(\eta^y)$。它是计数测度上的层向量，$j$ 采用与 $v$ 相同的系数叠加。精确地，$Hv=R^2(\gamma v+j)$，于是

$$
 r=\frac{R^2}{\|z\|}P Wj,\qquad
 w=-\frac{1}{(\gamma+b/R^2)\sqrt{g(b)}}\,Q W(b+H)^{-3/2}j .         \tag{6}
$$

第二式用 $u=W(b+H)^{-1/2}v/\sqrt{g(b)}$、$X=(b+H)^{-1}$ 及 $Qu=0$。它把 (4) 译为这枚层源经过同一滤波和正交投影后的归一平方范数下界。有限格上的仿射磁项 $\gamma v$ 已在投影中消去。

这项层源亦可用物理自旋直接制备。令 $h_y(\eta)=\sum_{x\sim_\parallel y}\eta_x$，定义相邻两层上的函数

$$
 J_y(\eta,\xi)=-2\sinh(2\kappa)\sinh(\beta h_y(\eta))
            \exp[-\beta\eta_y h_y(\eta)-2\beta\eta_y\xi_y].
$$

转移矩阵元之比 $T(\eta^y,\xi)/T(\eta,\xi)$ 正好等于上式中的指数因子。将其在条件律 $T(\eta,\xi)\Omega(\xi)/\Omega(\eta)$ 下平均，由 $T\Omega=\Omega$ 得 $j_y(\eta)/\Omega(\eta)=E[J_y(S_0,S_1)\mid S_0=\eta]$。$J_y$ 只读六枚二值自旋，在全自旋翻转下为奇，因而是次数至多五的多重线性式。对每个整数 $n\ge0$ 有

$$
 \langle j_y,T^n j_z\rangle
     = E[J_y(S_0,S_{-1})\,J_z(S_n,S_{n+1})].                       \tag{6a}
$$

这是在两端向外取相邻层的条件独立性和时间反射；$n=0$ 时过去与未来在给定同一整层后仍独立。类似地，去掉左端或右端的一枚 $J$ 并换上该层的原自旋，给 $j,v$ 的混合矩。式 (6) 中 $W(b+H)^{-3/2}$ 的标量乘子为 $Rx\sqrt{1-x^2}/[b x+R^2(1-x)^2]^{3/2}$，在 $[0,1]$ 连续有界。因此固定 $R$ 和磁波包时，滤波范数及其投影可由这些原格有限时刻相关的一致多项式逼近读出。右端复杂度来自六自旋模板的融合及长时间滤波。

还可定位 (5) 的贡献。由 $A>0$ 及 $\langle e,He\rangle-\langle r,A^{-1}r\rangle>0$，测度

$$
 d\pi_b(t)=\frac{b\,d\mu_r(t)}{\|z\|^2 q(b)\,t(b+t)}
$$

的总质量至多一。这由在 (5) 的首式取 $s=b$，并用 $A^{-1}-(b+A)^{-1}$ 展开得到。此时 $D=\int h(t)d\pi_b(t)$，其中 $h(t)=45t/[4b(a+t)(c+t)]$。$h$ 在 $\sqrt{ac}$ 达最大值 $h_*=45/[4b(\sqrt a+\sqrt c)^2]$。带 $I=[1/64,64]$ 外的上确界 $h_0=\max(h(1/64),h(64))<0.368$，故

$$
 \pi_b(I)\ge\frac{D-h_0}{h_*-h_0},\qquad
 \frac{d_*-h_0}{h_*-h_0}>0.193.                                   \tag{7}
$$

这里的 $t$ 属于压缩算子 $A$，式 (4) 的谱变量则属于原时间转移。前者的有限能带下界与后者的方差下界各保留自己的归一化。

## 圆柱逼近的顺序

式 (4) 直接对无限体积成立。为使 (6)–(7) 也有实际圆柱实现，对每个固定 $R$ 先以一枚光滑横向 Fourier 波包逼近 $u_\parallel/R$，取 $\int|\widehat v|^2\,dk/(2\pi)^2=1$、支撑包含于正八分体的横向内部。由三个频率处的局部连续性，可使三个波包谱值相对误差都小于 $1/R$。随后固定波包，令无限长的周期圆柱截面边长 $L\to\infty$，波包系数在截面作周期化。

对每个固定整数时间 $n$，波包两点收敛到无限体积值。其理由是波包系数绝对可和，截去系数尾的误差一致受其 $\ell^1$ 尾控制，剩下的有限点相关由临界 Gibbs 态唯一性收敛。自发磁化为零及加减态单调夹逼给出此唯一性。$T$ 谱在紧区间 $[0,1]$，这些矩连同 $n=0$ 使波包时间谱弱收敛。对每个固定 $R$，(2) 的三个核连续有界，故能选 $L=L(R)$ 使三个圆柱读数再有至多 $1/R$ 的相对误差。沿此对角列 (4)、(6)、(7) 同时有效。此构造没有给出 $L/R$ 固定时的圆柱逼近速率。[临界自发磁化连续性](https://arxiv.org/abs/1311.1937)

若要用这一步推进非高斯性，足够的上界是全高斯反设下，相同波包与极限顺序中 (3) 右边的上极限严格小于 $5-3\sqrt2$。单步共轭给出的格距尺度层源强度，和四个光滑体探针的 Binder 缺口，均还没有给出这个带滤波、带符号投影的上界。
