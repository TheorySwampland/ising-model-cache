# 非零剩余振幅上的热预测扭转与有限角费用

取原三维最近邻临界零场无限自由态，讨论 $G(x)\asymp(1+|x|)^{-1}$ 且经典 Coulomb 振幅 $A_c>0$ 的分支。第三轴为时间。在一个早立方盒 $D$ 中取固定宏观粗宽的时间奇 Haar 磁源，空间对角线远处有一枚固定非负、坐标置换对称的体磁化 $V$，用 $R^{-3}q(R)^{-1/2}$ 规范，$q(R)=G(Re_1)$。在早盒与 $V$ 之间留正的宏观时间隙。格点最小宽 $r=2^{\lfloor\alpha\log_2R\rfloor}$，$1/2<\alpha<1$，$R$ 取二幂。以下给同一次远端实验使用热预测后的时间源，并支付实际单位相位的一步振子。局部一步费用可以降到趋于 $4\pi A_c$ 的原层差；这一结论保留原场曲率的正常数。[纯时间源及远端曲率 (29)](wavelet-domination.md) · [整层扭转及真实振子 (1)–(3)](temporal-rotation-variational.md)

## 热预测替换原时间源

写 $P$ 为平稳层链，$P^\ell Z_x(s)=E(\sigma_{j+\ell,x}\mid\sigma_j=s)$。对任意实有限支撑格源 $h$ 置

$$
 Y=\sum_{j,x}h_{j,x}Z_x(s_j),\qquad
 Y^{(\ell)}=\sum_{j,x}h_{j,x}(P^\ell Z_x)(s_j).
$$

有不依赖各层支撑大小的精确二点预算

$$
 \|Y-Y^{(\ell)}\|_2^2\le \gamma\ell^2\sum_{j,x}h_{j,x}^2,
 \qquad \gamma=2\coth(2\beta_c)-2G_c(e_3). \tag{1}
$$

在有限横截面圆柱，$T$ 的最大本征值规范为一，$P^\ell Z_x\Omega=T^\ell Z_x\Omega$。在时间 Fourier 变量 $\omega$ 令 $g(\omega)=\sum_{j,x}e^{ij\omega} h_{j,x} Z_x\Omega$，$\lambda=2(1-\cos\omega)$。对转移本征值 $a\in(0,1)$，$a^{|j|}$ 的 Fourier 核为 $(a^{-1}-a)/(a^{-1}+a-2+\lambda)$。预测替换的差乘上 $(1-a^\ell)^2\le\ell^2(a^{-1}+a-2)$，故方差至多为 $\ell^2\int\langle g(\omega),(T^{-1}-T)g(\omega)\rangle d\omega/(2\pi)$。单步自旋交换子在不同横坐标精确为零，故被积二次型是 $\gamma_N\sum_x|\sum_j e^{ij\omega}h_{j,x}|^2$，其中 $\gamma_N=2\coth(2\beta_c)-2G_N(e_3)$。用 Parseval 后耗尽圆柱即得 (1)。各时移的两点可先按 $T^\ell$ 的恒等式传到无限自由态；真实层预测亦可由半空间条件核的固定支撑耗尽识别。[单步张量交换子](rotation-spectral-reserve.md) · [条件层预测的自由耗尽](plane-flip-response.md)

将一枚边长 $s$ 的时间奇立方 Haar 读数记为 $X_i$，对应热预测记 $X_i^{(\ell)}$。其格系数为常数倍 $1/(R s^{3/2})$，带张量符号，故格系数的平方和为 $O(R^{-2})$。每个固定 $p\ge2$ 有

$$
 \|X_i-X_i^{(\ell)}\|_2\le C\ell/R,\qquad
 \|X_i\|_p+\|X_i^{(\ell)}\|_p\le C_p s/R . \tag{2}
$$

第二式逐时间层用条件 Jensen。每个 $s\times s$ 空间盒的正磁化二点行和为 $O(s)$，故一层未归一磁化之 $L^p$ 范数至多 $C_p s^{3/2}$，取绝对系数的 Ising 偶矩配对足够。再按 $s$ 层用三角不等式。

令 $Y=\sum_i\epsilon_iX_i$，$\epsilon_i$ 为独立公平符号，仅留时间奇的 Haar 指标。每个支撑宽 $s\ge2r$ 有 $O((R/s)^3)$ 项。于是

$$
 \begin{aligned}
 E_\epsilon\|Y-Y^{(\ell)}\|_2^2&\le C\ell^2 R/r^3,\\
 E_\epsilon\big|\kappa_4(Y,Y,V,V)-\kappa_4(Y^{(\ell)},Y^{(\ell)},V,V)\big|
 &\le C_{D,V}\ell R/r^2 . \tag{3}
 \end{aligned}
$$

在符号与自旋的联合空间，$Y+Y^{(\ell)}$ 的四阶范数由 Rademacher 四矩及 Minkowski 上盖为 $C(\sum_i\|X_i+X_i^{(\ell)}\|_4^2)^{1/2}\le C\sqrt{R/r}$。第一式给差的联合二阶范数 $C\ell\sqrt{R/r^3}$。对乘积与 $V^2$ 用指数 $2,4,4$ 的 Hölder 即得二阶式中四矩部分的界。对被扣的同侧方差及跨组二点平方用相同的 Cauchy–Schwarz；可把 $E_\mu[\cdot]E_\mu[\cdot]$ 写成两个独立自旋副本，仍共享同一份符号。

原格的纯时间曲率定理给 $P_\epsilon[-\kappa_4(Y,Y,V,V)\ge c_\alpha]\ge1/12$。所以每个 $\ell_R=o(r^2/R)$，对于全部充分大的 $R$ 都有

$$
 P_\epsilon\big[-\kappa_4(Y^{(\ell_R)},Y^{(\ell_R)},V,V)\ge c_\alpha/2\big]
                       \ge 1/13 . \tag{4}
$$

这是真实层预测作对角切片函数时，在实际外场倾斜 $e^{tY^{(\ell_R)}}$ 下的远端方差负二阶导数。这里未对非线性预测调用只针对线性自旋磁场的相关不等式。

## 同一源的有限角预测振子

沿每条时间柱取上述有限 Haar 源的离散原函数 $u_{j,x}$，约定 $Y=\sum_j[H_j(s_j)-H_j(s_{j+1})]$，其中 $H_j(s)=\sum_x u_{j,x}s_x$。时间奇性质使每个原函数在自己盒外归零。记 $a_j=\sum_x u_{j,x}^2$。短时 Haar 原函数的逐格界对全部符号实现都给

$$
 \max_j a_j\le C/r,\qquad \sum_j a_j\le CR/r,\qquad
                           \sum_j a_j^2\le CR/r^2 . \tag{5}
$$

确实单层格点至多 $O(R^2)$ 个，$|u_{j,x}|\le C/(R\sqrt r)$，有源时间层仅 $O(R)$ 个。[时间柱原函数 (24)](wavelet-domination.md)

对复函数使用 Hermitian 振子型 $\mathcal E(F)=\langle F\Omega,(T^{-1}-T)F\Omega\rangle$。取 $F_j(s)=e^{iH_j(s)}$ 及 $\ell\ge1$。有

$$
 \left|\sum_j\mathcal E(P^\ell F_j)
                 -\sum_j\mathcal E(P^\ell H_j)\right|
                         \le C\ell^2 R/r^2 . \tag{6}
$$

事实上令 $D_{j,n}=H_j(s_n)-H_j(s_0)$，则 $\mathcal E(P^\ell F_j)=E\cos D_{j,2\ell-1}-E\cos D_{j,2\ell+1}$。这是 $P^\ell F_j\Omega=T^\ell F_j\Omega$ 和两层交换对称性的直接结果。$D_{j,n}$ 是在 $n$ 行时间键上重复相同 $u_{j,x}$ 的散度磁场。经典全指数 Gaussian domination 因而给 $E e^{tD_{j,n}}\le\exp(Ct^2 n a_j)$，从而 $E D_{j,n}^4\le C n^2 a_j^2$。在两项余弦中都保留至二阶后，其差恰是 $\mathcal E(P^\ell H_j)$。全层求和得到 (6)。该步骤控制的是单位相位的真实热预测 $P^\ell(e^{iH_j})$。[全指数 Gaussian domination，定理 2.1](https://math.caltech.edu/SimonPapers/65.pdf)

每个 $j$ 的线性费用由非负位置核精确给出，

$$
 \mathcal E(P^\ell H_j)=\sum_{x,y}u_{j,x}u_{j,y}
            [G(2\ell-1,x-y)-G(2\ell+1,x-y)]\le F_{2\ell}a_j . \tag{7}
$$

层差逐点非负，行和为真实轴谱层差 $F_n=\int z^n\,d\nu_c$，其中 $z=e^{-E}\in(0,1]$，$\nu_c(\{1\})=4\pi A_c$；以 $z$ 为变量时正能谱位于 $[0,1)$。所以任取 $1\ll\ell_R\ll r/\sqrt R$，(4) 在同一列成立，同时有

$$
 \sum_j\mathcal E(P^{\ell_R}F_j)
 \le F_{2\ell_R}\sum_j a_j+o(1),\qquad F_{2\ell_R}\downarrow4\pi A_c . \tag{8}
$$

次序是固定 $R,\ell_R$ 先取自由态的热力学极限，再增大 $R$。该式给系数的收敛。由于 $\sum a_j$ 可以增大，要使相对于 $4\pi A_c\sum a_j$ 的**绝对**误差也趋零，还需余质量的速率。例如，若存在 $\eta>0$ 使 $\nu_c(\{0<E\le u\})\le C u^\eta$，则 $F_{2\ell}-4\pi A_c\le C'\ell^{-\eta}$。这由分部积分或对 $E$ 作二进分组得到。取 $\alpha$ 充分接近一，再选 $(1-\alpha)/\eta<b<\alpha-1/2$，令 $\ell_R=\lfloor R^b\rfloor$，就有 (8) 的右端至多 $4\pi A_c\sum a_j+o(1)$，且 (4) 仍保有正常数。该附加谱假设包括无质量原子以上有正能隙的情形。[精确层差与临界剩余，式 (13)](rotation-spectral-reserve.md)

## 逆一步接触的远端响应

对单层实角度 $\theta_x$ 置 $F=\exp(i\sum_x\theta_x Z_x)$、$a=\sum_x\theta_x^2$，记 $B_x=\sigma_{0,x}\sigma_{1,x}$、$d_x=\sigma_{0,x}-\sigma_{1,x}$、$c=\coth(2\beta_c)$。在一条真实时间键上可读实变量

$$
 L(\theta)=\operatorname{Re}\left\{
  \prod_x[e^{i\theta_x d_x}+2(c-B_x)\sin^2\theta_x]
       -e^{i\sum_x\theta_x d_x}\right\},\qquad E L(\theta)=\mathcal E(F). \tag{9}
$$

验证时，在有限截面 $T=DKD/\lambda_0$ 的真空中将 $\langle F\Omega,T^{-1}F\Omega\rangle$ 写成 $\langle\Omega,T F^*T^{-1}FT\Omega\rangle$。逐站点的核比是 $[Ke^{-i\theta Z}K^{-1}e^{i\theta Z}K]_{st}/K_{st}$。用 $K Z K^{-1}Z K=(c I+X/\sinh(2\beta_c))K$ 及 $K_{-s,t}/K_{s,t}=e^{-2\beta_c st}$，该比为 $e^{i\theta(s-t)}+2(c-st)\sin^2\theta$。直接正一步的期望用时间对称取同向相位，即得 (9)。该乘积只依赖两张真实层上的有限个自旋。

当 $a\le1$，有

$$
 \left|\mathcal E(F)-\gamma a\right|\le C a^2,\qquad
 \left|\operatorname{Cov}(L(\theta),V^2)
             +2\sum_x\theta_x^2\operatorname{Cov}(B_x,V^2)\right|
                    \le C_V a^2 . \tag{10}
$$

展开乘积，含至少两个 $2(c-B_x)\sin^2\theta_x$ 的项逐配置绝对和为 $O(a^2)$。单个 $x$ 的实部是 $2(c-B_x)\sin^2\theta_x\,\cos(\sum_{y\ne x}\theta_y d_y)$。一次时间差上的全指数界给余弦变量的自变量四阶范数至多 $C\sqrt a$；用 $|1-\cos u|\le u^2/2$、$\sum\theta_x^4\le a^2$ 及 $V$ 的固定四矩，在 $L^1$ 和乘 $V^2$ 的期望中都能把该和换成 $2\sum(c-B_x)\theta_x^2$，误差 $O_V(a^2)$。

将 $L_j=L(u_{j,\cdot})$ 放回相应时间键，所有支撑与 $V$ 的时间隙为正。原近根 $p_R$ 表示早键至两个远自旋的最大避让率。由真实热协方差的两种配对，$0\le\operatorname{Cov}(B_x,V^2)\le C_V p_R/R$。式 (5)、(10) 于是给

$$
 \sum_j|\operatorname{Cov}(L_j,V^2)|
 \le C_V[p_R/r+R/r^2]\longrightarrow0 . \tag{11}
$$

因此裸的一步逆振子有限相位接触在远磁化方差上合计也只付小量。与此同时，在 (8) 允许的发散预测长度上，原时间源的跨层曲率仍由 (4) 检出。该推导尚未把整段时间磁场的实指数磁压按各层的预测相位费用相加上盖。$P^\ell e^{iH_j}$ 是收缩，整层正交扭转需要实际正交矩阵；把它直接换成 $e^{iP^\ell H_j}$ 也需要控制逆转移作用下的误差。即便在 (8) 的快谱尾情形，时间振子费用还包含非零横向动量的运动学余量。正 Coulomb 振幅仍未被排除。

若给真正的单位相位 $e^{iP^\ell H_j}$ 在两端各垫一格真实热时间，其费用也可在上述尺度支付。具体地，

$$
 \left|\sum_j\mathcal E(P e^{iP^\ell H_j})
       -\sum_j\mathcal E(P^{\ell+1}H_j)\right|
                \le C(\ell+3)^2 R/r^2 . \tag{12}
$$

条件 Jensen 给 $\|P^\ell H_j-H_j\|_4\le\|H_j(s_\ell)-H_j(s_0)\|_4\le C\sqrt{\ell a_j}$。将预测量的 $n$ 层差分成这两个端部误差和原来的 $n$ 层差，可得其 $L^4$ 范数至多 $C\sqrt{(\ell+n)a_j}$。对 $n=1,3$ 的余弦使用 (6) 的二阶展开即得 (12)。这里两端的热垫使振子只用正时间的层相关。

## 用交替真实界面磁压上盖整段磁源

另一种上盖直接保留物理磁场的实指数。对任意整数 $m\ge1$ 将时间分为宽 $m$ 的区间，取 $\bar u_{b,x}=m^{-1}\sum_{bm\le j<(b+1)m}u_{j,x}$，$B_b(s)=\sum_x\bar u_{b,x}s_x$。改在每段两端施加相反的 $B_b$，得到

$$
 Y_m=\sum_b[B_b(s_{bm})-B_b(s_{(b+1)m})],\qquad
       \log\mu_N e^{Y_m}\le\sum_b\mathscr S_{N,m}(B_b),
 \quad \mathscr S_{N,m}(B)=\log\|e^BT^me^{-B}\|_{\rm op}. \tag{13}
$$

在有限周期横截面的无限时间真空，将相邻区间真实路径依次相乘，左侧配分比是 $\langle\Omega,\prod_b(e^{B_b}T^me^{-B_b})\Omega\rangle$，所以不等式在每一份符号上成立。右侧的每一项都是一个原模型可读的交替磁压。对 $2nm$ 个周期时间格，在每第 $m$ 层交替施加 $+2sB,-2sB$，写其配分比为 $Z_{N,2nm}^{\rm alt}(sB)/Z_{N,2nm}(0)$。则

$$
 \mathscr S_{N,m}(sB)=\lim_{n\to\infty}\frac1{2n}
                \log\frac{Z_{N,2nm}^{\rm alt}(sB)}{Z_{N,2nm}(0)} . \tag{14}
$$

确实，$(e^{sB}T^me^{-sB})^*(e^{sB}T^me^{-sB})$ 的 $n$ 次幂的迹由循环性恰是这个交替配分的分子，零场是 $\operatorname{Tr}T^{2nm}$。该证明允许空间形状任意变号。

压到区间界面仍保留原磁源曲率。对每枚 Haar 原函数，格一维 Poincaré 给 $\sum_{j,x}|u_{j,x}-\bar u_{b(j),x}|^2\le C m^2\sum_{j,x}|u_{j,x}-u_{j-1,x}|^2$。右侧对应 $X_i$ 时是 $O(m^2/R^2)$。把原函数差作时间散度用全指数 Gaussian domination，得 $\|X_i-X_{i,m}\|_2+\|X_i-X_{i,m}\|_4\le C m/R$。当 $m\le r$ 时，它与 (2) 的 $s/R$ 上界相容，故 (3) 的二阶式将 $Y^{(\ell)}$ 换为 $Y_m$、误差换为 $C mR/r^2$ 后仍成立。取 $1\ll m\ll r^2/R$，(4) 的正常数真实远端曲率也已在 (13) 的左端实现。

在每个有限圆柱，(14) 于零的二阶导数精确为

$$
 \left.\partial_s^2\mathscr S_{N,m}(sB)\right|_0
 =4\langle B\Omega,(1-T^m)(1+T^m)^{-1}B\Omega\rangle . \tag{15}
$$

这是 $m$ 步层链在粗时间频率 $\pi$ 的真实磁化协方差，四来自交替场的振幅 $2$。可先用有限矩阵最高简单本征值的解析性在零取二阶导数，再对 $(T^m)^{|k|}$ 的交替级数求和。这里不交换无限横截面与交替界面磁压在零的求导。对固定 $m,B$，(15) 自身可按真实两点传至无限自由态：若 $B$ 偶有真空分量，可先减常数。谱函数 $(1-z^m)/(1+z^m)$ 在 $0\le z\le1$ 连续，用正整数幂的多项式一致逼近即可。

写 $B=\sum_x b_x Z_x$。式 (15) 按 $m$ 除后，对该 $B$ 的振子谱 $d\nu_B$ 所用的乘子正是

$$
 f_m(E)=\frac{2\tanh(mE/2)}{m\sinh E},\qquad f_m(0)=1 . \tag{16}
$$

对 $1\le k\le m$ 有 $0\le f_m(E)\le e^{-2kE}+C\sqrt{k/m}$。事实上 $f_m\le1$，$E\le(km)^{-1/2}$ 时 $1-e^{-2kE}\le2\sqrt{k/m}$，其余时 $f_m\le2/(mE)\le2\sqrt{k/m}$。用 (7) 和裸振子的局部系数 $\gamma$ 得

$$
 \frac1m\lim_{N\to\infty}\left.\partial_s^2\mathscr S_{N,m}(sB)\right|_0
        \le (F_{2k}+C\gamma\sqrt{k/m})\sum_x b_x^2 . \tag{17}
$$

这对所有横向形状一致。在整平面零横动量上按面积除，(16) 自身随 $m\to\infty$ 有界收敛至零能原子，故二阶系数确实趋于 $4\pi A_c$。在 (13) 的原源族用 $k\to\infty$、$k=o(m)$ 及 $m\sum_b\|\bar u_b\|_2^2\le\sum_j a_j$，得到整段真实上盖的二阶系数最多为 $(4\pi A_c+o(1))\sum_j a_j$。

这个界面的二阶运动学损失亦能逐频率计算。在粗时间 Fourier 变量 $\omega$，令 $\lambda=2(1-\cos\omega)$，$z$ 是原 $m$ 步转移本征值。在相应 $\big|\sum_b e^{ib\omega} B_b\Omega\big|^2$ 的谱上，(13) 两侧在零的二阶系数之差乘以的核为

$$
 \frac{4(1-z)}{1+z}-\frac{\lambda(1-z^2)}{(1-z)^2+z\lambda}
   =\frac{(1-z)^3(4-\lambda)}{(1+z)[(1-z)^2+z\lambda]}\ge0 . \tag{18}
$$

粗时间的交替频率 $\pi$ 使该损失对每个横向动量都精确为零。对于一般脉冲，(18) 给可从原两点直接扣算的损失。式 (13) 使有限强度的剩余问题落在交替的物理界面上，尚需约束 (14) 的非线性部分及所选真实源的 (18)；(15)–(17) 的二阶数值本身尚未给出这样的有限强度约束。

## 每个最细时间盒只留一张物理界面

以下换一组源，以便同时保留有限强度的典型磁压、精确的界面上盖和原偶态谱。在这一构造中选二幂 $r=r_R\to\infty$ 为 $R^{o(1)}$，使原近端融合成立，且 $r\mid R$。在立方 Haar 磁源的每个最细时间段，只在首层施加该段的原磁源乘 $r$。选固定二进立方盒 $A$ 及其宏观正时间平移 $B=A+T_0e_3$，二者互距为正。让 $D=A\cup B$ 严格位于时间零层以前，最后的支撑到零层留出固定正宏观热间隔。两盒的相应 Haar 模式使用同一份符号并取相反方向，取足够小的固定强度 $t>0$，所得实际外场读数 $Y$ 已含 $\sqrt{2t}$。每条时间柱精确平衡，且所有源恰在网距 $m=r$ 的界面，故 (13) 成立而无区间替换误差。[连续时间盒中相反磁源的典型磁压、(32)–(33)](wavelet-domination.md)

说明这种格点稀采样为何保留原证明。将几何时间小胞加宽至 $r/R$，其自旋取首层实际格值，横向小胞宽度仍为 $1/R$。位置协方差在离对角紧集的收敛不变。正 Coulomb 分支的穿孔平方核，在半径 $\epsilon$ 内的行积分至多

$$
 C\epsilon+C r\log(2+R)/R . \tag{19}
$$

同一个时间小胞贡献至多 $C(r/R)\sum_{|z_\perp|\le CR}(1+|z_\perp|)^{-2}$。其余格层在径向递减的平方库仑核中按宽 $r$ 的时间段比较到三维积分，靠近所选半径的格段只需把半径放宽 $O(r/R)$。两套时间网格相差一个余数时，最近的至多两层也按同层支付，其余仍用同一积分。这给协方差算子的强 Hilbert–Schmidt 收敛。固定测试因而可与原完整格上的磁化在均方中逼近：两种边际及交叉协方差均趋同一积分。在每个 $s\ge r$ 的 Haar 盒，正系数方差维持 $C(s/R)^2$ 上盖；稀时间增加的同层二点行和只需 $Crs\le Cs^2$。在最小盒平方的方差中，远处仍用原近根接通，近处用 (19)，所以细端中心化仍于 $L^2$ 趋零。两份独立自旋的双线性指数证明照用逐项非负的投影核与新的 Hilbert–Schmidt 界。

正距的两个宏观盒还允许使用相同符号的空间等距复制，只要配对点在需要的三个反射法向上几乎处处投影不同。特别地，关于某个时间平面的镜像也适用。简述离时交叉项：共享符号后，平方和增加的每一项是两个不同盒间的细、粗点对配准之差。细端选取 $x$ 及其等距像，粗端则在对应两个固定盒中独立抽点。对两个独立点对的二阶矩，跨盒磁腿均有 $Ch_R$ 上盖；可能短程的是两个同侧磁腿的乘积。其平方库仑核在 (19) 中一致可积。若需略高于一次的共同矩，对 $1<b<3/2$ 的二点 $2b$ 次幂作同一求和，额外的同层项是 $O(r/R^{3-2b})=o(1)$。沿 $e_3,e_3+e_1,e_3+e_2$ 的三种投影，平移或纯时间镜像的配对点有非零时间差，不同抽样对的投影重合为零测。于是原四点在这些构形处的点态 Wick 极限识别出连续高斯双线性形；去除粗宽后，细粗之差在均方趋零。它的小指数仍由跨盒核有限的线性迹与 Hilbert–Schmidt 界支付。有限多个复制盒可逐对计此量。由原两复制证明，$Y$ 的磁压扣真实二点后仍典型地趋于 $F_D(t)$，其中

$$
 F_D(t)=\operatorname{Tr}\{tT_D-\tfrac12\log(I+2tT_D)\},\qquad
 T_D(x,y)=|x-y|^{-1}\ \text{于 }D\times D . \tag{20}
$$

对 $Y$ 及后方的两个或四个复制盒也是如此；不同正距复制盒之间的线性磁化协方差在符号概率中趋零。其符号均值是上面细粗配准之差的期望，方差至多常数乘全带协方差压缩的 Hilbert–Schmidt 平方，后者趋零。[分离构形的原四点连续、有限强度及典型符号](wavelet-domination.md)

## 实际界面范数丢失的偶谱

在零层制备 $v_R=E(e^Y\mid\sigma_0)/\mu_c e^Y$，以层边际的 $L^2$ 表示，真空为常数 $1$。写 $P_+,P_-$ 为整层翻转的偶、奇投影，$w_R=P_+v_R-1$。令 $\Theta_s(x_\perp,u)=(x_\perp,s-u)$，$s\ge0$。在先定尺度热力学极限、再取上述细粗时间网格的顺序下，对每个固定 $s\ge0$，符号概率中有

$$
 \begin{aligned}
 \langle w_R,T^{\lfloor sR\rfloor}w_R\rangle
     &\longrightarrow e^{\Delta_D(s)}-1,\\
 \|P_-v_R\|^2&\longrightarrow0,\qquad
 \Delta_D(s)=F_{D\cup\Theta_s D}(t)-2F_D(t)>0 .
 \end{aligned} \tag{21}
$$

这里 $T$ 表示与平稳层 Markov 核酉等价的原时间转移。确实，$\langle v_R,T^n v_R\rangle$ 是 $\mu_c e^{Y+\Theta_{n/R}Y}/(\mu_ce^Y)^2$，将第二份状态翻号则在指数中取减号。这是关于时间零平面的 Markov 因子化及平移。两种符号的共享 Haar 指标都满足上节所述正距估计，且跨组真实二点趋零，因此两个配分比均趋 $e^{\Delta_D(s)}$。相加减即得 (21)，奇态范数使用 $s=0$ 时原有的正热间隔。可对可数稠密的 $s$ 及 $s=0$ 作对角选择，得到同一实际格源序列。$\Delta_D(s)>0$ 也可由下式 (23) 的 Schur 补直接看出。

这给 (13) 的真实有限强度损失一个正常数下界。以 $B_b$ 取本组完整时间柱的原函数，恰有 $Y=Y_m$。在有限横截面，$v_R$ 的范数至多 $\exp(\sum_b\mathscr S_{N,m}(B_b))/\mu_Ne^Y$，因为最后至零层的空白转移是收缩。先耗尽横截面，再过格尺度，(21) 给

$$
 \liminf_R\left[\liminf_N\sum_b\mathscr S_{N,r}(B_b)-\log\mu_c e^Y\right]
                 \ge \tfrac12\Delta_D(0)>0 \tag{22}
$$

于上述同时实现典型读数的符号序列。$D$ 离零平面的距离可以任意先固定为正。式 (22) 是把相邻物理界面矩阵逐个取最大奇异值时损失的实际费用。

式 (21) 还确定一份真实的宏观能谱。记 $C_s:L^2(D)\to L^2(D)$ 的核为 $|x-\Theta_s y|^{-1}$，令 $J_s=2t(I+2tT_D)^{-1/2}C_s(I+2tT_D)^{-1/2}$。分块行列式和大距离核的均匀展开给

$$
 \begin{aligned}
 \Delta_D(s)&=-\tfrac12\log\det(I-J_s^*J_s),\\
 e^{\Delta_D(s)}-1&=\frac{2t^2}{s^2}
     \left\langle{\bf1},(I+2tT_D)^{-1}{\bf1}\right\rangle^2
                     +O_{D,t}(s^{-3})\qquad(s\to\infty). \tag{23}
 \end{aligned}
$$

确实 $C_s=s^{-1}{\bf1}\otimes{\bf1}+O_{\rm HS}(s^{-2})$，故对 $J_s^*J_s$ 的对数行列式可保留一次，二次以上为 $O(s^{-4})$。设 $\rho_R$ 是 $w_R$ 在原 $RH$ 上的正谱。其总质量由 (21) 在零的值控制。整数取整改为 $e^{-sRH}$ 时，对 $s>0$ 的算子范数误差为 $O(1/(sR))$。$\Delta_D(s)$ 在 $s=0$ 连续，因两支持已有正距；用 $\rho_R([M,\infty))\le[\rho_R([0,\infty))-\int e^{-E/M}d\rho_R]/(1-e^{-1})$ 排除逃往高能的质量。故沿同时选出的格源，$\rho_R$ 弱收敛于唯一有限正测度 $\rho$，其 Laplace 变换为 (21) 第一式的右端。这同时传递 $\langle w_R,e^{iuRH}w_R\rangle$ 到真实时间，紧 $u$ 区间的一致性由谱紧性给出。

特别地，低能端有精确的累计权重

$$
 \rho([0,E])\sim t^2\left\langle{\bf1},(I+2tT_D)^{-1}{\bf1}\right\rangle^2 E^2
                          \qquad(E\downarrow0). \tag{24}
$$

若把 (23) 中 $s^{-2}$ 的系数记为 $c$，则 $\varepsilon^{-2}\rho(\varepsilon\,du)$ 的各正参数 Laplace 变换趋于 $c/s^2$。这些测度局部有界，指数尾可用半参数的相同界控制，故其局部弱极限由 Laplace 唯一性确定为 $c u\,du$；在 $[0,1]$ 上取值即得 (24)。这里制备算符是随格尺度变化、逐时间柱平衡的实际磁场指数。该偶谱及界面费用给出非零 Coulomb 分支所需的物理机制，固定四枚线性磁源的非高斯子列仍待证明。
