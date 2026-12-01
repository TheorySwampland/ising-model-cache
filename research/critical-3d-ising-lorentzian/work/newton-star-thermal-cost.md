# Newton 接触星在原单磁热谱中的三粒子费用

考虑 $p_*=6/5$、全部磁切向高斯的等号分支。用 $h_R$ 表边长 $R$ 的概率立方平均自旋的方差，$d_R$ 表同一平均的负四阶累积量除以 $h_R^2$，$a_R=Rh_R$。在补偿记录的实际前缀中，时间份额 $3/5$ 给出

$$
 C(x)=c/|x|,\qquad
 U(f_1,\ldots,f_4)=g\int\prod_{i=1}^4(C*f_i)(z)\,dz,\qquad
 a_{DR}/a_R\longrightarrow1,\quad d_{DR}/d_R\longrightarrow D
 \quad(D=2^m).
$$

这里 $C(F,F)=U(F^4)=1$，$F$ 是单位概率立方，$U$ 是以实际 $d_R$ 除过的负四点。下文的实现列指向这一联合轨道收敛的原二幂，先固定每个 $m$。写 $Z=4\pi c$。在这些尺度，一枚原单磁波包的热谱要承接系数 $(gZ/6)^2$ 的三粒子谱。原零横动量的真实振子谱在正质量处也有可逐壳相加的费用。在同一前缀占时 $3/5$ 的 Newton 星部分，前后两段纪录共同迫使 $d_R=R^{1+o(1)}a_R^5$，从而可在原谱费用中消去格距误差。[等号、时间份额及共同星的归一 (4)](compensated-scale-gap-profile.md#等号时真实-newton-星所占的时间)

## 首阶相容性

在全异位置，$\Delta_i\Delta_j U=0$。一次截肢只使一条 Newton 线在星心产生 $Z\delta$；两条同时截肢才支撑在 $x_i=x_j$。星核按四个位置同时伸缩的密度次数为 $-1$。原谱累加后排除的次数 $-2$ 来自将连续尺度的四点总质量作无权平移平均。本轨道每步的 $d$ 增益为二。对一段这样的尺度，区间内各 $d$ 的和已由末尺度的固定倍数支付，运行振幅界中的端点常数可以容纳它。[原一磁的反射线性化](linearized-magnetic-equation.md#跨反射面的两处-laplacian) · [二进次数的接触项分类](linearized-fourpoint-spectrum.md) · [真实运行振幅的区间界 (1)](running-magnetic-amplitude.md)

一个有限模型也可直接核对这两个导数。取镜像对称有限盒上的零边 Gaussian 近邻自由场，以 $C_0(z,z)$ 正规序，在其律上乘 $\exp[-\lambda\sum_z:\phi_z^4:/4!]$ 后归一。对 $\lambda\ge0$ 可积；单站正因子在镜面两侧分解，保留反射正性。有限图上对 $\lambda=0$ 取右导，Gaussian 配对给 $\partial_\lambda C_\lambda|_0=0$、$\partial_\lambda(-\kappa_{4,\lambda})|_0=\sum_z\prod_i(C_0*f_i)(z)$。一站 Wick 多项式的下界及 Gaussian 矩给所需的支配。由此可以在局部铁磁标量作用量上同时实现原二点的零首导与给定符号的接触星。以下估计进一步使用原 Ising 转移和它的四点读数。

## 原单磁波包的三粒子部分

取坐标面为真实反射面。$\Psi_R(f)=R^{-3}h_R^{-1/2}\sum_x f(x/R)\sigma_x$，$[\,\cdot\,]_R$ 为正时间 OS 向量。所有体源紧光滑、离镜面有正余量。写

$$
 Y_R(f)=[\Psi_R(-\Delta f)]_R,\qquad
 Q_R(\mathbf b)=\left[\prod_{i=1}^3\Psi_R(b_i)
     -\sum_{i<j} E_R[\Psi_R(b_i)\Psi_R(b_j)]\Psi_R(b_k)\right]_R ,
 \qquad \{k\}=\{1,2,3\}\setminus\{i,j\}.
$$

同侧使用实际二点，故 $\langle Y_R(f),Q_R(\mathbf b)\rangle$ 准确等于相应原四阶累积量。星极限给

$$
 \frac{\langle Y_R(f),Q_R(\mathbf b)\rangle}{d_R}
       \longrightarrow -gZ\int (\vartheta f)(z)
                              \prod_i(C*b_i)(z)\,dz.                \tag{1}
$$

三磁态的任一有限 Gram 矩阵则按未放大的原六矩收敛到 Gaussian Wick 三磁态的矩阵。定义 $J(f)=[:\!\Phi^3\!:(f)]$ 为这份 Gaussian OS 空间中的向量。在每个正时 $z$ 把三枚独立槽的磁源都平滑逼近 $\delta_z$，再按 $f(z)$ 积分。不同反射侧始终有固定间隔，六个全跨面配对在此积分中光滑有界，给出范数收敛。也可先对 $z$ 作有限 Riemann 和。因此 $J(f)$ 在上述固定三磁态的线性闭包内，且与三磁态的内积等于 (1) 右端积分的 $3!$ 倍（去掉 $-gZ$）。这个构造只使用跨面的二矩。

对每个固定有限线性组合 $Q_R$ 用原反射 Cauchy–Schwarz，然后在极限中向 $J(f)$ 取上确界，得

$$
 \liminf_R \frac{\|Y_R(f)\|^2}{d_R^2}
       \ \ge\ \left(\frac{gZ}{6}\right)^2\|J(f)\|^2,\qquad
 \|J(f)\|^2=12\pi c^3\int_0^\infty\|f\|_{u,+}^2\,du .              \tag{2}
$$

这里 $\|f\|_{u,+}$ 是协方差 $e^{-\sqrt u|x|}/(4\pi |x|)$ 的反射范数。系数直接由 $6c^3/r^3=12\pi c^3\int_0^\infty e^{-\sqrt u r}\,du/(4\pi r)$ 得到。对每个 $k\ge1$，以 $(-\Delta)^{k-1}f$ 代 $f$，右边积分内多出 $u^{2k-2}$，对固定非零非负 $f$ 仍严格为正。两边都通过真实体源制备，普通欧氏同点三次量的二矩无需作紫外延拓。

若取实际热及横向平移的有限线性组合 $P$，可以把它直接作用于制备 $Y_R$ 的体源，再施 (1)–(2)。平移取最近格点；固定源的平移误差在首阶由 $U_R$ 的局部质量界支付。故结论也包括每枚 $P$ 的联合能量及横动量谱测试 $|P|^2$。具体地，设 $E=RH$、$p=Rk_\parallel$，$\rho_R^f$ 是 $Y_R(f)$ 在这两个实际生成元下的对角谱。若 $\|\rho_R^f\|/d_R^2$ 沿子列有界，则其任一局部弱聚点（测度先除 $d_R^2$）满足

$$
 \rho^f(dE\,d^2p)\ \ge\
  \left(\frac{gZ}{6}\right)^2
  12\pi c^3\,{\bf1}_{E>|p|}
  \left|\int_0^\infty e^{-sE}\widehat f(s,p)\,ds\right|^2
             \frac{dE\,d^2p}{(2\pi)^2}.                             \tag{3}
$$

确实，$\|f\|_{u,+}^2$ 的横动量权为 $d^2p/[(2\pi)^2\,2E]$，$E=\sqrt{|p|^2+u}$，所以 $du/(2E)=dE$。原磁硬锥 $|p|\le C E$ 给每个有限能窗有界横动量。由 $e^{-sE+ix\cdot p}$、$s>0$ 生成的自伴代数能分点，在锥上属于 $C_0$ 且处处有一枚非零，故在 $C_0$ 中一致稠密。取整的乘子在紧能窗上一致收敛，远处用固定正热距离和所假设的总质量界支付。用平方根逼近非负紧支撑测试即得 (3)。任一开类时窗的右侧正，因为非零紧源的 Laplace–Fourier 变换实解析。若固定包的总质量比趋于无穷，它已经付出超过任一固定倍数 $d_R^2$ 的原热费用。一般未给该比的有界性时，(2) 本身是逐测试的下极限。[真实横动量硬锥 (1)](lattice-magnetic-cone.md)

## 零横动量热谱的逐壳预算

令 $\nu_0$ 为原零横动量磁振子的 Stieltjes 测度，质量平方变量 $t=2(\cosh H-1)$，$v_R=\int(1+R^2t)^{-1}\nu_0(dt)$。取上述固定非零非负 $f$。原三动量比较和留有热间隔的分部积分给

$$
 \left|a_R\|[\Psi_R((-\Delta)^k f)]\|^2
     -\int (R^2t)^{2k}\|f\|_{R^2t,+}^2\,\nu_0(dt)\right|
       \le C_{f,k}/R,\qquad
 W_k(u)=u^{2k}\|f\|_{u,+}^2\le C_k u^{2k} e^{-c_f\sqrt u}.          \tag{4}
$$

这一步仍用实际振子谱，并保留把有限动量换到径向参照的绝对费用。[原三动量误差 (1)](spectral-binder-sum.md) · [反射波包的正质量计算 (3)](linearized-magnetic-equation.md#原一磁-laplacian-的反射范数平方可和)

写 $B(u)=(1+u)^{-1}-(1+4u)^{-1}$。以下两个逐质量界的常数与截断层数无关：

$$
 \sum_{l\ge0}4^{-l}W_1(4^l u)\le C B(u),\qquad
 \sum_{l\ge0}2^{-l}W_1(4^l u)\le C J_b(u).                         \tag{5}
$$

这里 $b\ge0$ 是固定非零紧光滑体源，$J_b(u)$ 为 $b(x)b(y)$ 对 $[e^{-\sqrt u r}-e^{-2\sqrt u r}]/(4\pi r)$ 的积分，$r=|x-y|$。在 $0<u\le1$，$B(u)\asymp u$、$J_b(u)\asymp\sqrt u$，于 $4^l u\asymp1$ 拆开几何级数即得。在 $u\ge1$ 两者均与 $1/u$ 相当，$J_b$ 的下界可在 $b>0$ 的内球取 $r\asymp u^{-1/2}$；左边指数衰减。$u=0$ 时全为零。

设一次真实 Newton 星实现还在 $l=0,\ldots,L$ 都有 (2) 中固定包的下界一半，以及 $a_{2^lR}\asymp a_R$、$d_{2^lR}\asymp 2^l d_R$，比较因子可固定为二。对每个这样的尺度用 (4)，按 (5) 的两列权相加。写 $V_b(R)=\operatorname{Var}[R^{-5/2}\sum_x b(x/R)\sigma_x]$，则

$$
 \begin{aligned}
 v_R-v_{2R}+C/R&\ \ge c(L+1)a_R d_R^2,\\
 V_b(R)-V_b(2R)+C_b/R&\ \ge c_b\,2^L a_R d_R^2 .                  \tag{6}
 \end{aligned}
$$

第二行的径向参照差准确为 $\int J_b(R^2t)\nu_0(dt)$，两端原格误差合计 $O_b(R^{-1})$。两式在求和时所有格距误差的权均几何可和。对任一实现列先取固定 $L$ 再任意增大，两行左侧除以 $a_Rd_R^2$ 都趋于无穷。原正时单磁包 (2) 无格距附项。

还有直接可用的谱窗。若 $R a_R d_R^2\to\infty$，任给 $\epsilon>0$，则对足够大 $R$

$$
 \nu_0\!\left\{c_\epsilon d_R^\epsilon\le R\sqrt t
                \le C_\epsilon\log(1/d_R)\right\}
                      \ge c'_\epsilon a_R d_R^2.                    \tag{7}
$$

实际紧体源方差及 (4) 所用的二点比较给 $\int(1+R^2t)^{-1}\nu_0(dt)\le C a_R+C/R$。可在穿孔紧环上用一枚 Fourier 变换非零的紧体源得此上盖。选择 $k$ 使 $4k\epsilon>2$；低于 (7) 下端时 $W_k\le C d_R^{4k\epsilon}$，高于上端时 $(1+u)W_k(u)\le c d_R^2$ 且前置常数可任意小。中段 $W_k$ 一致有界。(2)、(4) 遂给 (7)。

## 同一前缀两侧的纪录

写 $x_j=3j/2+\log_2 h_{2^j}$、$y_j=\log_2 d_{2^j}$、$w_j=y_j-5x_j+3j/2$。取等号稿使用的同一列前缀末端 $N$，它们都是某个固定正参数的纪录，且 $x_N/N\to3/10$、$y_N/N\to0$。用 $\mathcal G_\delta$ 表 $x_j-\delta j$ 的真前缀纪录。任一固定 $\delta>0$，在它的任意两枚纪录 $t<s$ 之间有

$$
 \liminf_{\substack{t,s\in\mathcal G_\delta\\s-t\to\infty}}
                    \frac{w_s-w_t}{s-t}\ge-4\delta .                \tag{7a}
$$

为证，将有界的逐步增量及实际二元纪录标记在所取区间上作时间平均。对相邻两枚纪录，原小盒比较给 $y_s-y_t\ge x_s-x_t-3(s-t)/2-C_\delta$，且 $x_s-x_t\le\delta(s-t)+C$。故间距超过 $M$ 的每段对 $w$ 至少贡献 $-4\delta(s-t)-C'_\delta$，这些段的个数至多为区间长度除以 $M$。间距至多 $M$ 的段可由一个有限标记窗识别。先取时间极限，再令 $M\to\infty$，其增量积分趋向在能复返纪录的平稳部分上对 $\Delta w$ 的积分。这个部分每个遍历分量均有 $\mathbb E[\Delta y-2\Delta x]\ge0$，来自真实记录的向后或向前四点界；并且 $\mathbb E\Delta x\le1/2$。所以 $\mathbb E\Delta w\ge0$。两端原本都是真纪录，不切断整条长段，证明 (7a)。[真实长纪录间的小盒下界](traceless-small-box-recursion.md#原四点的全尺度比较与空间支撑) · [复返部分的原四点漂移 (2)–(3a)](compensated-scale-gap-profile.md#所有严格指数下的顶点相对维数)

固定 $\delta_0>0$。每枚 $\delta_0$ 纪录也属于所有更小正参数的纪录。因 $w_N=o(N)$，对 $j\in\mathcal G_{\delta_0}\cap[0,N]$ 分别将 (7a) 用于 $[0,j]$ 和 $[j,N]$，取同时低于 $\delta_0$ 与末端参数的任意 $\delta\downarrow0$，得到

$$
                \max_{j\in\mathcal G_{\delta_0}\cap[0,N]}
                         |w_j|=o_{\delta_0}(N).                      \tag{7b}
$$

确实，若某一侧子区间的长度为 $o(N)$，用有界单步增量及其已知端点值即可；若与 $N$ 可比，则 (7a) 的误差先除 $N$ 后至多为 $4\delta+o_\delta(1)$。因此任意反例子列都被排除。取纪录的任一固定整数平移也保留结论。

在 $j\ge\eta N$ 的 Newton 星实现上，只要距某份固定正参数纪录有界，就有 $y_j=5x_j-3j/2+o(j)$。MMS、固定环的正磁质量使预定小窗中所需的分离磁腿与 $h_R$ 可比。在四个小窗内用单条红路径的一访、二访下界，因为 $p_*>1$ 有 $\sum_{n\ge1}q(n)<\infty$，遂得 $d_R\ge c a_R$。即 $y_j\ge x_j-j/2-O(1)$。与 (7b) 相合，在这里得到

$$
 d_R=R^{1+o(1)}a_R^5,\quad x_j/j\ge1/4-o(1),\quad
 a_R\ge R^{-1/4-o(1)},\quad
 R a_Rd_R^2\ge R^{1/4-o(1)} .                                      \tag{7c}
$$

等号事件正是可数个固定参数纪录的有限平移的并。先限制参数和位移、排除前 $\eta N$ 步，再放开限制和令 $\eta\downarrow0$，即覆盖同一前缀中 Newton 星的整份 $3/5$ 时间。因此这份实际占时可在 (6) 中舍去格距附项，且享有 (7) 的正质量谱窗。任意抽取但没有前缀历时信息的 Newton 实现列仍有 (2)、(4)、(6) 的含附项版本。[原路径的逐端下界 (2)–(3)](first-order-binder-input.md#固定四个实际磁端) · [真实纪录的单步红外界](strict-record-gap-drift.md#原尺度上的两种增量)

## 相邻壳的共同热空间

对任意二幂区间 $[2^m,2^n]$，在其中取满足同一枚固定包 $\|Y_{2^j}(f)\|^2\ge c\,d_{2^j}^2$ 的所有时标 $I$。即使相邻窗口重叠，在同一份 $\nu_0$ 上仍有

$$
 \sum_{j\in I} a_{2^j}d_{2^j}^2
          \le C(v_{2^m}-v_{2^{n+1}})+C\,2^{-m}.                    \tag{8}
$$

逐尺度 (4) 及 $W_1\le C B$ 给右侧的望远镜和。对实际三动量，若进一步把各包投到不相交的原能窗，这些投影严格正交。对同一原磁 $Y_R(f)$，在接触星上还能算出相距 $D=2^l$ 倍的三磁包所占系数。用 $\Psi_{DR}(b)=\sqrt{h_R/h_{DR}}\Psi_R(b_D)$、$b_D=D^{-3}b(\cdot/D)$ 代入 (1)，得到

$$
 \lim_R\frac{\langle Y_R(f),Q_{DR}(\mathbf b)\rangle}{d_R}
   =-gZ\,D^{-3/2}\int(\vartheta f)(z)\prod_i(C*b_i)(z/D)\,dz .
$$

其绝对值至多为 $C\min(D^{3/2},D^{-3/2})$：$D$ 大时三枚平滑势有界，$D$ 小时 $\vartheta f$ 的支撑离原点有固定时间间隔，三枚势各为 $O(D)$。这些共同 Gram 极限都在同一 Gaussian 三粒子空间内，(2) 的上确界已经容许全部有限组的倍率。在相同总能动量处，磁端对三粒子相对动量的波函数为常数。真平段 $a_{2^lR}\asymp a_R$、$d_{2^lR}\asymp 2^l d_R$ 上，(8) 的左侧由末层的固定倍数支付。

对倍率随格距发散的实际区间，也有统一的原 Hilbert 空间估计。记 $A_r=[\Psi_r(b)]$ 是一枚固定形状的普通正时磁源，$Q_r$ 是固定三枚源按真实同侧二点制成的上述三磁态。对 $r=2^i\le R=2^j$，

$$
 |\langle Q_r,Q_R\rangle|+
 |\langle A_r,A_R\rangle|+
 |\langle A_r,Q_R\rangle|+
 |\langle Q_r,A_R\rangle|
                \le C\sqrt{h_R/h_r}\le C\,2^{-(j-i)/2}.             \tag{8a}
$$

把每个系数换为绝对包络后用铁磁 Wick 矩上界。在正规序三磁展开的每一项里，镜面两侧各有一枚或三枚实际磁根，每个配对至少有一条跨腿。跨侧源的时间距离至少 $cR$，MMS 上盖该腿为 $C h_R$，两端的磁规范将其换成 $C\sqrt{h_R/h_r}$。其余腿以各自原方差和 Cauchy–Schwarz 上盖。同侧正规序系数也有共同常数界。末式用实际滑动红外 $\chi_R/\chi_r\le C(R/r)^2$ 及 $h_r\asymp\chi_r/r^3$。因此这些三磁态在同一个原 Hilbert 空间内构成有统一 Bessel 上界的序列。若限于 $\|Q_r\|^2\ge c_0$ 的 Newton 窗，再按固定充分大的二幂步长选取，则每行非对角项总和小于 $c_0/2$，从而同时有下框架界；对普通非负非零单磁态同理。[原红外的跨尺度比较](recurrent-bubble-window.md#一段有界平方和比自改进为严格的幂)

进一步令 $e_J=\sup_{i\ge J}d_{2^i}$。任意两尺度的 $\langle A_r,Q_R\rangle$ 准确等于混合四阶累积量。四槽 Hölder 另给 $|\langle A_r,Q_R\rangle|\le C d_r^{1/4}d_R^{3/4}\le C e_J$，每个形状用有限个本尺度概率立方的平移覆盖即可。因此对任意有限系数族 $\alpha,\beta$，当 $e_J<1/2$ 时，

$$
 \left|\left\langle\sum_{i\ge J}\alpha_i A_{2^i},
                   \sum_{j\ge J}\beta_j Q_{2^j}\right\rangle\right|
 \le C e_J\,[1+\log(1/e_J)]\,\|\alpha\|_{\ell^2}\|\beta\|_{\ell^2}. \tag{8b}
$$

这是对 $\min(e_J,2^{-|i-j|/2})$ 的行和列应用 Schur 界。它对散布于任意多个平台、倍率也可发散的实际制备同时成立。对享有上述下框架界的稀疏星窗，可用两边实际归一态的范数预算支付系数范数。全高斯时 $e_J\to0$，所以跨许多尺度制备这些固定形状的单磁及三磁态仍只给趋零的归一配对。对本身范数趋零而再除以 $d_R$ 的单磁 Laplacian，(2) 则保留有限的三粒子读数。[原四槽 Hölder](linearized-fourpoint-spectrum.md#铁磁二次型给出的四线性-hölder-界)

## 检验带保护层的尺度对照

在[等号正核对照 (5)–(9)](compensated-scale-gap-profile.md#使两种尺度费用分开的正谱)中，$S(j)$ 是质量低于 $2^{-j}$ 的正 Yukawa 尾，$d_0(R)$ 是同一四线性正核的实际宽盒比。在第 $k$ 个 Newton 平段中点 $j$，离两端的层数为 $r+O(1)$、$r\asymp k$，$d_0(2^j)\asymp 2^{-r}/\log(k+2)$。该例的正质量谱在 $2^{-r+O(1)}<R\sqrt t<2^{r-O(1)}$ 整段消失，且 $R a_R d_0(R)^2\to\infty$，因 $j\asymp k^2$、$a_R=R^{-1/5+o(1)}$。所以这份没有中间热粒子的具体对照违反 (7)。

可定量看出补入三粒子费用所需的幅度。保留该例的四线性正核，在其 Yukawa 磁测度上另加正测度

$$
 d\eta=M S(s)d_0(2^s)^2\,ds,\qquad \sqrt t=2^{-s},\qquad M>0 .       \tag{9}
$$

该增加量对各尺度的经典方差是 $o(S(j))$。对于 $s<j$ 用 $S(s)/S(j)\le2^{(j-s)/2}$ 及单质量块方差核的 $O(2^{-2(j-s)})$ 上盖。对于 $s\ge j$，每个 Newton 平段上 $S$ 恒定、$d_0$ 与按 $2^s$ 增长的函数一致可比，故整段 $d_0^2$ 的积分由峰值平方的固定倍数支付；在另一段 $S$ 以斜率 $-1/2$ 作几何下降。完整后段按 $S$ 的峰间几何递减求和，峰值 $d_0$ 趋零。正体源的长短程积分亦给同一估计。于是 $h'_R/h_R\to1$、$d'_R/d_0(R)\to1$，全部原有首阶切核保持。在等号标记给出的 Newton 平段内部，各固定实倍率 $D>0$ 上 $d_0(DR)/d_0(R)\to D$，可由 (9) 所引用稿的星形宽盒读数按连续 $D$ 伸缩直接得到。此时 $S(j)/a_R\to Z$，因为 $e^{-\sqrt t r}/(4\pi r)$ 的全部宏观低质量贡献趋向 Newton 核，高质量贡献退出。故每个穿孔紧质量平方环上，写 $u=R^2t$ 后，

$$
 \frac{d\eta}{a_Rd_0(R)^2}
           \ \longrightarrow\ \frac{M Z}{2\log 2}\,\frac{du}{u^2}.
$$

一次原单磁 Laplacian 的反射谱乘 $u^2$。取 $M$ 足大就能在全部固定环和同一份谱上支付 (2)–(3) 的完整系数，Fatou 也给所有固定波包的相应下界。在该例高斜率段，$\log(v_{2^m}/v_{2^n})$ 与段长成正比；任一 Newton 段的 $\sum d_0$ 均有共同上界。每个完整高斜率段至少支付相邻一段的该常数，首尾两段只需固定端点费用，因此原先的线性区间预算也与这项谱修正相容。此构造比较的是正谱、首阶星和热空间的下界。原 Ising 模型还需利用超出这些联合下界的信息，才能从这一等号分量推出非高斯子列。
