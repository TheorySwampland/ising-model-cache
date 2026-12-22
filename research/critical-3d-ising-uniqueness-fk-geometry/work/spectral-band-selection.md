# 一枚中间质量谱观测与二点唯一性

固定原三维最近邻临界自由态。用零横动量磁谱的有限正 Stieltjes 测度 $\nu_0(dt)$，其中 $t=2(\cosh H-1)$。令 $s=R^2$，定义
\[
 u(s)=\int\frac{\nu_0(dt)}{1+st},\quad
 d\pi_s(t)=\frac{\nu_0(dt)}{(1+st)u(s)},\quad
 z=\frac{st}{1+st},\quad a(s)=\mathbb E_{\pi_s}z,\quad
 J(s)=\mathbb E_{\pi_s}[z(1-z)]
      =\frac{1}{u(s)}\int\frac{st}{(1+st)^3}\,\nu_0(dt).             \tag{1}
\]
它可由一条真实格动量轴读取。取 $k(s)>0$ 使 $2(1-\cos k(s))=s^{-1}$，则 $u(s)=s^{-1}\widehat G(k(s)e_1)$ 精确成立，而且
\[
 J(s)=\frac{-s u'(s)-\tfrac12s^2u''(s)}{u(s)}.
\]
这是从 (1) 对 $s$ 求导消去谱积分所得，坐标使用原格精确色散。$J$ 的单质量权重在 $st\downarrow0$ 与 $st\uparrow\infty$ 都趋零。全实格距归一化协方差唯一，当且仅当这个原谱数 $J(s)$ 在 $s\to\infty$ 有极限。若极限为 $j$，则
\[
 j=\tfrac12 b(1-b),\qquad 0\le b\le\tfrac14,qquad
 C_*(x)=c_{\psi,b}|x|^{-1-2b}.                                      \tag{2}
\]
常数由窗方差一确定。若另外 $\int_1^\infty |J(s)-j|\,ds/s<\infty$，则 $s^bu(s)$ 趋于有限正数，未除以实际窗方差的二点也得到固定纯幂振幅。下文另给只使用原 FK 原点簇大小的一枚标量判据。

## 原磁谱怎样识别整条协方差

[真实三动量径向比较 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/spectral-binder-sum.md)给 $|\widehat G(k)-\int(|k|^2+t)^{-1}\nu_0(dt)|\le C/|k|$。因此每枚固定光滑紧支测试 $f$ 的经典规范方差 $P_R(f)=R^{-5}\operatorname{Var}\sum_x f(x/R)\sigma_x$ 是相对于 Fourier 密度
\[
       |q|^{-2}u(s/|q|^2)                                             \tag{3}
\]
的连续方差加 $O_f(R^{-1})$，采用逆 Fourier 因子 $(2\pi)^{-3}$。[原格距格误差及其与实际方差的比较 (8)–(9)](spectral-thermal-budget.md)已给 $u(s)\asymp P_R(\psi)\asymp\chi_R/R^2\gtrsim s^{-1/3}$，故除以 $u(s)$ 后的格误差也趋零。以上对实 $R$ 的证明相同；它只用 $q=Rk$ 及固定测试的 Fourier 快降。$u(s)\to0$ 由[原磁振幅的无条件对数上界](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/running-magnetic-amplitude.md)给出。

将 $\pi_s$ 经 $z$ 推到 $[0,1]$，记作 $\theta_s$。对每个 $y>0$，
\[
  \frac{u(sy)}{u(s)}=\int_0^1\frac{d\theta_s(z)}{1+(y-1)z}.            \tag{4}
\]
任一序列都可取 $\theta_s$ 弱收敛子列，其极限按 (3)–(4) 决定协方差。事实上归一前的谱密度除 $u(s)$ 后在 $q\ne0$ 局部一致收敛，并被 $\max(1,|q|^{-2})$ 控制；在任意固定探针方差中可直接取极限。反过来，从方差归一的协方差可识别 $\theta$：将 Fourier 径向密度再除其 $|q|=1$ 处的值，就准确给出 (3) 除 $u(s)$ 的极限，然后 (4) 在 $y=1$ 的全部导数识别紧区间概率的所有矩。因此协方差与紧谱概率的子列极限一一对应，允许 $\theta$ 在两端有原子，且格点归一化没有丢掉相对振幅。

如全协方差唯一，(4) 的每个比率有极限 $F(y)>0$。由 $u(sxy)/u(s)=[u(sxy)/u(sx)][u(sx)/u(s)]$，$F$ 连续且乘法，故 $F(y)=y^{-b}$。又 $0\le b\le1$。当 $0<b<1$，唯一相应的 $\theta$ 是 $\operatorname{Beta}(b,1-b)$，其密度正比 $z^{b-1}(1-z)^{-b}$。可直接将 $w=z/(1-z)$ 代入 (4) 的积分验证；$b=0,1$ 分别给 $\delta_0,\delta_1$。于是 $J\to b(1-b)/2$。由 $u(R^2)\asymp\chi_R/R^2$，若比率指数存在，$\chi_R=R^{2-2b+o(1)}$；[原磁化率上增长指数至少 $3/2$](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/coulomb-scale-selection.md)将 $b$ 限至 $[0,1/4]$。

## 中间谱权重的微分方程

以点表 $d/d\log s$。由 $\dot z=z(1-z)$、$\dot u/u=-a$ 及归一化密度的对数导数 $a-z$，直接得到
\[
  \dot a=2J-a(1-a),\qquad 0\le a\le1,\qquad |\dot a|\le1.             \tag{5}
\]
若 $J\to j$，$a$ 必收敛。否则取在其下、上极限之间且避开 $2j-x(1-x)$ 的有限零点的非退化小区间。充分迟时，在此区间内 $\dot a$ 总为同一符号且远离零，无法在两个方向上反复穿越。得到的极限 $b$ 满足 $2j=b(1-b)$，因为在一个非根的邻域中导数不能趋向同一非零符号而使 $a$ 收敛。由 $-\dot{\log u}=a$，有 $u(s)=s^{-b+o(1)}$，且对所有固定 $y>0$，$u(sy)/u(s)\to y^{-b}$。原模型下界 $u(s)\gtrsim s^{-1/3}$ 事先排除上根，进一步如前得 $b\le1/4$。用 (3)–(4) 取极限即得 (2)，也给出全部 $\theta_s$ 的 Beta 极限。

若 $g=J-j$ 绝对可积而事先没有假设 $J\to j$，同样可先得到收敛：$|\dot J|\le2J$ 来自对 $z(1-z)$ 微分和密度导数，故 $g$ 一致连续；可积性迫使 $g\to0$。现在 $h=a-b$ 服从
\[
 \dot h=-(1-2b-h)h+2g .
\]
充分迟时 $1-2b-h$ 有正下界，由变常数公式，$h$ 的 $L^1(d\log s)$ 范数有限。因此 $\log(s^bu(s))$ 有有限实极限；(3) 的经典方差同样有正有限纯幂振幅。特别地原模型有 $\int_1^\infty J(s)ds/s=\infty$，否则取 $j=0$ 将得 $u(s)\to c>0$。

若 $J(s)\to0$，则 $a(s)\to0$，且 $A(s)=\int_1^sa(v)\,dv/v=\log[u(1)/u(s)]\to\infty$。因 $\int_1^s a^2(v)\,dv/v=o(A(s))$，(5) 给出 $2\int_1^sJ(v)\,dv/v=(1+o(1))A(s)$。原格对数上界 $u(s)\le C(\log s)^{-\epsilon}$ 因而无条件强制
\[
              \limsup_{s\to\infty} (\log s) J(s)\ge\epsilon/2 .
\]
确实若此上极限有限，$J\to0$；积分右端若最终小于 $(\epsilon/2-\delta)/\log s$ 就与 $A(s)\ge\epsilon\log\log s-O(1)$ 矛盾。上极限为无穷时结论直接成立。$J\to0$ 的分支由 (2) 及[已证 Coulomb 协方差强制整场高斯](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)还得到全实格距 Coulomb GFF。

不假设 $J$ 收敛时，记 $j_-=\liminf J,j_+=\limsup J$。若 $j_+<1/8$，令 $b(v)=(1-\sqrt{1-8v})/2$，则
\[
           b(j_-)\le\liminf a\le\limsup a\le b(j_+).                 \tag{5a}
\]
事实上 $u(s)\gtrsim s^{-1/3}$ 使 $\liminf a\le1/3$；取一个充分迟的 $a<0.4$ 时刻。因在 $a=1/2$ 处右端最终严格为负，此后 $a$ 保持在 $1/2$ 以下。在 $[b(j_+)+\delta,1/2]$ 内导数最终严格为负且远离零，遂给上界；在 $[0,b(j_-)-\delta]$ 中类似用正导数给下界。

对每条实际切线，将 Fourier 径向密度在 $|q|=1$ 处归一，所得密度在两条幂 $|q|^{-2+2b(j_-)}$、$|q|^{-2+2b(j_+)}$ 之间（按 $|q|$ 大小排列）。这是在 (3)–(4) 的固定对数区间对 $-a$ 积分并用 (5a) 的结果。大动量界排除任何切线的白噪声接触项；若 $j_->0$，小动量界还排除质量零的 Coulomb 原子。乘回 $\psi$ 的方差归一时，任一固定光滑探针的协方差与 $b(j_-)$ 的齐次核至多相差 $C_f[b(j_+)-b(j_-)]$。对两幂用中值定理，Fourier 积分多出 $2|\log|q||$，它与原点最差 $|q|^{-2}$ 在三维局部可积，远处由测试快降支付；正的固定归一化分母有统一下界。这给原谱壳观测仍有振荡时的整族切线控制。

## 正谱权重的区间恒等式

令 $y=\log s$，取长为 $T$、起点为 $y_0$ 的任一区间 $I$。以横线表该区间平均，$m_I=\overline a=T^{-1}\log[u(e^{y_0})/u(e^{y_0+T})]$。对 (5) 积分得精确的二阶余项
\[
 m_I(1-m_I)-2\overline J
   =\overline{(a-m_I)^2}-\frac{a(e^{y_0+T})-a(e^{y_0})}{T}.           \tag{6}
\]
例如在从 $0$ 开始的一列前缀上 $T\to\infty$、$m_I\to b$。若 $\overline J\to b(1-b)/2$，则存在增长到无穷的窗宽 $w_T$ 及占比趋一的中心集合，使任意入选中心 $y$ 和任意 $|h|\le w_T$，尺度 $R=\exp((y+h)/2)$ 上的原协方差趋于同一归一的 $|x|^{-1-2b}$ 协方差。这里可先对任意有限测试组或协方差紧空间的任一相容度量理解一致性。证明为：由 (6) 的均方误差趋零及 (5) 的统一 Lipschitz 界，在固定长度的窗内上确界误差趋零的中心占比趋一。可先对窗内固定格点平移用 Markov，再用一致 Lipschitz 填满；逐步放大该窗并收紧误差，且去掉两端宽 $2w_T=o(T)$ 的尺度。选入集后，在内半窗的每个中心、每个固定 $y'$，(4) 左边相应的对数比由 $-a$ 的定长积分趋于 $-b\log y'$。任意违反所称协方差收敛的序列就与 (3)–(4) 矛盾。反过来，若协方差在尺度密度一意义下趋于这个齐次核，则由 (4) 识别 $\theta$ 的证明，$a\to b$ 同样在密度一意义下成立；因 $a$ 有界，(6) 又给出饱和。因此该平均谱权重判据对内部二点指数也适用。此处控制二点，内部指数的高阶律仍待选择。

## 原点 FK 簇的一个标量

取 Euclidean 球与原点自由 FK 簇 $C(0)$，令 $M(r)=\mathbb E|C(0)\cap B_r|=\sum_{|x|_2\le r}G(x)$。全实格距协方差唯一也等价于原格点上以下**一个**数存在极限：
\[
       L=\lim_{n\to\infty}\frac{M(2n)+M(3n)}{M(n)}.                   \tag{7}
\]
其中 $n$ 只取正整数。极限满足 $L=2^d+3^d$，解 $d=2-2b$ 唯一。可以用一枚公平硬币选择半径 $2n$ 或 $3n$ 来读分子的一半。无需分辨两个单独尺度比的极限。

说明整半径替换的误差。MMS 的轴向上界与 $M(r)\ge c r^3G(\lceil r\rceil e_1)$ 给大小为 $O(1)$ 的半径变化造成 $O(M(r)/r)$ 的质量变化。下界由球中 $\ell^1$ 距离不大于 $r$ 的固定比例点取得；上界对球壳的点先用 $G(x)\le G(\lfloor c r\rfloor e_1)$，再对半径 $cr$ 使用同一下界，且单位厚壳含 $O(r^2)$ 个格点。因此 (7) 也沿全部实半径成立。在固定半径比内，质量有统一双边比较；取原场收敛子列，$M(Rr)/M(R)$ 收敛于连续正函数 $m(r)$。这是按位移投影的二点测度的球质量比，球面远离零且无质量，由已有径向密度分类保证。各固定 $r>0$ 可用连续逼近球的指示函数，比较常数付清共同归一化。可能的原点接触原子被保留。于是 (7) 对每个这样的极限都给 $m(2r)+m(3r)=L m(r)$。

令 $d$ 是 $2^d+3^d=L$ 的唯一实解，$h(x)=e^{-dx}m(e^x)$，$A=\log2,B=\log3$。以概率 $p=2^d/L$、$1-p$ 取独立步长 $A,B$，则 $h(x)=\mathbb E h(x+S_1)$。$h$ 在整个实线有统一的固定长度比界，因原球质量也有此界。对从 $x$ 出发首次越过 $y>x$ 的随机游走用停时：步数有界，越过量至多 $B$，所以 $h(x)\asymp h(y)$，常数与二者无关；特别地 $h$ 有界。对 $n$ 步调和关系，把 $x$ 和 $x+(B-A)$ 的表达相减，两边对应一个二项分布和它的单位平移。总变差是二项分布的最大点概率 $O_p(n^{-1/2})$，令 $n\to\infty$ 即得 $B-A$ 是周期。单步方程再给周期 $A$。两周期比无理，连续性给出 $h$ 常值，故 $m(r)=r^d$。实际 $M\asymp\chi_R$ 与上述已知指数范围迫使 $3/2\le d\le2$。径向二点测度的球质量为纯幂，直接微分给密度正比 $|x|^{d-3}$，原点无接触，再以 $\psi$ 方差一固定系数。唯一性反向推出固定 $d$ 的齐次协方差，球质量比给 (7)。[二点径向性、接触与归一化流](../input/foundation.md)

## 一种有限质量与接触项的整场选择

原谱还给出非负数
\[
 B(s)=\left(\int(1-z)d\theta_s\right)\left(\int z^2(1-z)d\theta_s\right)
            -\left(\int z(1-z)d\theta_s\right)^2,\qquad 0\le B(s)\le J(s).
                                                                         \tag{8}
\]
任一 $s_n\to\infty$、$B(s_n)\to0$ 的子列，其每个原场聚点是一个有至多一种有限质量的高斯场加独立高斯白噪声，可包括两种纯端点。特别地原窗的 $D_{\sqrt{s_n}}\to0$。等价地，对每个 $\varepsilon>0$，在所有充分大的实 $R$ 上，$D_R\ge\varepsilon$ 强制 $B(R^2)\ge\delta(\varepsilon)>0$。

事实上 (8) 是有限测度 $(1-z)d\theta$ 的二阶矩行列式。除非此测度为零，等号要求其归一化后方差为零。因此任何零点 $\theta$ 支持在 $\{c,1\}$，$c\in[0,1)$；纯 $\delta_1$ 同样允许。由 (3)–(4)，在 $|q|=1$ 归一的极限密度是一项常数加一项 $h/(|q|^2+m^2)$，其中 $m^2=c/(1-c)$、$h\ge0$。乘回 $\psi$ 方差归一后，位移空间的协方差是 $c_1\delta_0+c_2 e^{-m|x|}/|x|$，两系数非负。

这个协方差识别整个 Ising 法则。以下拼合[无接触 Coulomb 证明 (30)–(32)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md#coulomb-covariance-forces-a-gaussian-ising-tangent)和[含接触的四阶测度 (11)–(12)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md#connected-cumulant-and-a-separated-witness)。若 $c_2=0$，已证纯接触场为白噪声。否则令 $L=-\Delta+m^2$。对严格支撑在正半空间的光滑 $g$，$X(Lg)$ 的反射正范数为零：反射后的两个支撑有正距离，接触项在这里为零，Yukawa 项离原点满足 $LC_0=0$。与正半空间内三个磁场的乘积作 OS Cauchy–Schwarz，得 $L_{x_1}S_4=0$ 在一个分离开集上。分离构型实解析且空间连通，故该方程在全部分离构型成立。每个 Wick 配对在此亦满足同一方程。

固定两两相异的 $x_2,x_3,x_4$。含接触版本的实际电流界给 $|u_4|\le 2\min C_{0,ij}C_{0,kl}$，其中只用离对角的 $C_0$。接近任一固定点时选不含该近对的配对，故 $u_4$ 保持有界；在无穷远处趋零。每个穿孔都是 $Lu_4=0$ 的可去奇点。具体地，在小球中将 $m^2u_4$ 的局部有界延拓与 Laplacian 的基本解卷积，减去所得局部有界 Newton 势后即为穿孔球上的有界调和函数，因而可延拓；再由椭圆正则性得经典解。全空间解由最大值原理（$m>0$）或有界调和 Liouville（$m=0$）为零。原稿 (11) 已将整个 $U_4$ 识别为局部可积密度，碰撞处不会添回连通质量。[修复的 Ising 四阶检测](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)遂给全场高斯，包含相应的全部混合矩。

若原序列实际有 $J(s_n)\to0$ 且 $a(s_n)\to p$，则 $\theta_{s_n}\Rightarrow(1-p)\delta_0+p\delta_1$。全子列的场及全部固定混合矩于是收敛到 Fourier 核正比 $(1-p)|q|^{-2}+p$ 的确定高斯场。若 $0<p<1$，对这条切线作原归一化 dilation，长距趋 Coulomb GFF，短距趋高斯白噪声，两者都属于原切线集。$p=0,1$ 各自直接给一个端点。反过来，端点场的定义子列由 (4) 识别 $\theta$，必有 $J\to0$。因此 $\liminf_{s\to\infty}J(s)=0$ 精确等价于原切线集中至少有一个高斯端点。

二点逼近还有直接的原格距误差。令 $p=a(s)$，$Q=|q|^2$，在 $|q|=1$ 归一的 Fourier 密度中，端点混合核对真实正谱核的超额准确为
\[
  (1-p)/Q+p-\int\frac{d\theta_s(z)}{Q+(1-Q)z}
   =\int\frac{(1-Q)^2z(1-z)}{Q[Q+(1-Q)z]}\,d\theta_s(z)\ge0.
\]
在 $|q|\le1$，右端至多 $\min(Q^{-1},J/Q^2)$；按 $|q|=\sqrt J$ 分割三维积分，固定光滑测试的方差误差为 $O_f(\sqrt J)$。远处至多 $C(1+Q)J$，由测试快降支付；若探针零均值，$|\widehat f(q)|^2=O_f(Q)$ 使近端也只花 $O_f(J)$。由 (3) 的相对格误差并比较正的窗分母，实际方差归一后的任一固定测试与该端点混合高斯协方差之差至多 $C_f(\sqrt{J(R^2)}+R^{-1/3})$。零均值探针在共用 $\psi$ 归一化时仍需付分母的 $O(\sqrt J)$，上述线性费用用于 $u(s)$ 归一的分子。

## 长区间平均的两个高斯端点

取任一列 $y=\log s$ 的区间 $I$，起点有共同固定下界，长度 $|I|\to\infty$。以下三条等价：

1. $\overline B_I\to0$。
2. $\overline J_I\to0$。
3. 每个原场对数经验分布聚点都集中在归一 Coulomb GFF $\mathsf G$ 与高斯白噪声 $\mathsf W$ 上。

若沿一条前缀或区间子列有 $m_I\to m$，在以上条件下，其场经验分布准确收敛到 $(1-m)\delta_{\mathsf G}+m\delta_{\mathsf W}$。这是尺度间的概率分布，单个尺度的原自旋场仍按自己的同一标准归一。

证明取原场律及紧谱概率 $\theta_{e^y}$ 的联合经验极限。有限起始格距占比趋零；紧性及 (3)–(4) 说明极限在实际切线及其唯一谱坐标的图上。平移 $y$ 任意固定距离只改变两个有界长的端段，故为归一 dilation 下的不变概率。$B,J,a$ 在该图上连续。若 $\overline B\to0$，概率集中在 (8) 的零点。上述证明已识别这些场律为单质量加接触的高斯场。其正向 dilation 使质量 $m_0>0$ 变成 $r m_0\to\infty$，归一化谱遂趋纯白噪声：在 (4) 的坐标中，每个 $z>0$ 被送到 $r^2z/[1+(r^2-1)z]\to1$，若仅有 $\{c,1\}$ 两个支点且 $c>0$，权重如何再归一都不改变此结论。$m_0=0$ 且有正 Coulomb 分量时，有限质量项相对接触项按 $r^2$ 放大，正向归一化趋纯 Coulomb。除两个纯端点外，这些场律均非正向复现点。不变概率由 Poincaré 复现只能集中在二端点，故得 3。端点上 $J=0$ 给 3 蕴含 2，$B\le J$ 给 2 蕴含 1。$a$ 在两个端点的值分别为 $0,1$，故极限白噪声权重恰为 $m$。

只要 $\liminf B=0$，上述轨道论证已经保证某个端点属于原切线集：先取一条 $B=0$ 的实际切线，再取它正向轨道的端点。连同 (8) 与 $J$ 的子列判据，得
\[
  \liminf B=0\quad\Longleftrightarrow\quad\liminf J=0
    \quad\Longleftrightarrow\quad \mathcal K\cap\{\mathsf G,\mathsf W\}\ne\varnothing .
\]
因此 $\liminf B>0$ 也等价于[已有的原盒磁化率两侧严格倍增判据](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md#strict-upper-growth-is-exactly-the-absence-of-a-coulomb-tangent)：存在 $\delta>0$ 使 $1+\delta\le\chi_{2R}/\chi_R\le4-\delta$ 对充分大的整数 $R$ 成立。

若 $B(s)\to0$ 沿全实格距成立，前缀上 $m_I\le1/3+o(1)$ 由原磁化率全尺度下界给出，故至少一条原切线是 Coulomb GFF；每个前缀经验聚点中的 GFF 权重至少 $2/3$。任一非 Coulomb 的单质量加接触切线在其正向或负向轨道闭包中都有纯白噪声。因此此条件下，要么全原场唯一为 Coulomb GFF，要么两个纯高斯端点都在原切线集中，且全部实际切线仍为上述高斯场。对于任意起点的长区间，权重由 $m_I$ 给出；$2/3$ 的下界此处只用于固定起点前缀。

仅凭正谱与已知增长界可具体看见为何仍有白噪声分支。比较测度 $\sum_{n\ge1}e^{-\gamma n^2}\delta_{e^{-n^2}}$，取 $0<\gamma<1/4$，有 $u(s)=s^{-\gamma+o(1)}$（按 $n\le\sqrt{\log s}$、$n>\sqrt{\log s}$ 求和，两边由靠近分界处的项控制，误差为 $e^{O(\sqrt{\log s})}$）。当 $\log s=n^2+O(1)$，单个第 $n$ 项支配，邻项的相对权重指数衰减；因此在 $s=e^{n^2}$ 选出 $z=1/2$ 的纯 Yukawa 谱。在离所有平方数的距离趋无穷的序列上，每个谱标记到 $\{0,1\}$ 的距离一致趋零。由此每条子列均可再抽到 (8) 的零点，故 $B\to0$。该谱满足 $u(s)\gtrsim s^{-1/3}$ 及任一固定负对数幂上界，却不选择单一协方差。它只用于辨别正谱和增长估计的证明能力；原 Ising 的白噪声端点尚待判定。
