# 原转移的正能质量使 Coulomb 振幅严格低于旋转上界

记 $g=G_{\beta_c}(e_1)$，$\gamma=2\coth(2\beta_c)-2g$，$A_c$ 是三维原临界自旋在 $R^{-5/2}$ 规范下的 Coulomb 振幅，允许为零。存在仅依赖该最近邻模型的 $\delta_*>0$，使

$$
                    4\pi A_c\le\gamma-\delta_* . \tag{1}
$$

Qiu 的 $\gamma/\lambda(k)$ 上盖中，$\lambda(k)=2\sum_i(1-\cos k_i)$。其首项同真实二点之间的球内差现在满足

$$
 \lim_{s\downarrow0}\frac1s\int_{|k|\le s}
       \left(\frac{\gamma}{\lambda(k)}-\widehat G_{\beta_c}(k)\right)
          \frac{d^3k}{(2\pi)^3}
   =\frac{\gamma-4\pi A_c}{2\pi^2}>0 . \tag{2}
$$

还有一列仅用有限区域原自旋期望确定的上界，可从 $\gamma$ 开始逐阶降低。证明使用精确临界点的已证上界 $e^{4\beta_c}<51/20$，不使用临界温度的数值估计。[Qiu，定理 1.1、命题 6.1](https://arxiv.org/html/2611.31872v1#S6.SS1) · [既有的幂次排除](rotation-infrared-slack.md) · [经典磁化规范及 $4\pi A_c$ 的轴向识别](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md)

## 旋转系数是时间谱的精确总质量

先在横截面含 $V=N^2$ 格点的周期圆柱中工作，$\beta_c/2\le\beta\le\beta_c$。层自旋用 Pauli 矩阵 $Z_x$ 表示，$X_x$ 翻转本站。正转移 $T=DKD/\lambda_0$ 的最大本征值为一，正的单位真空为 $\Omega$。$D(s)=\exp[\frac\beta2\sum_{\langle x,y\rangle_{\rm sp}}s_xs_y]$，$K(s,t)=\exp[\beta\sum_xs_xt_x]$ 是单点矩阵的张量积。令

$$
 S=\sum_x Z_x,\quad u=\coth(2\beta),\quad v=1/\sinh(2\beta),\quad
       c_0=e^{-2\beta},\quad H_x=\sum_{y\sim_{\rm sp}x} Z_y .
$$

对 $S\Omega$ 的转移谱，设 $0<r<1$ 为奇扇区的本征值，$P_r$ 为相应投影。其 Stieltjes 质量定义为

$$
 t=(1-r)^2/r,\qquad d\nu_{N,\beta}(t)
     =V^{-1}\sum_r(r^{-1}-r)\|P_r S\Omega\|^2\,\delta_{(1-r)^2/r}(dt).
$$

零横动量二点的时间 Fourier 变换为 $\int (\lambda+t)^{-1}d\nu_{N,\beta}(t)$，$\lambda=2(1-\cos k_1)>0$。记 $\omega(O)=\langle\Omega,O\Omega\rangle$。单点矩阵直接给

$$
 K^{-1}Z_x K=u Z_x+v Z_x X_x,\qquad K Z_x K^{-1}=u Z_x-v Z_x X_x.
$$

因此 $[Z_y,T^{-1}Z_xT]=0$ 于 $y\ne x$，而 $[Z_x,T^{-1}Z_xT]=2vD^{-1}X_xD$。最近邻时间键能 $g_{N,\beta}=\omega(Z_x T Z_x)$ 亦等于 $\omega(T^{-1}Z_x T Z_x)=u-v\omega(D^{-1}X_xD)$。于是

$$
 \int d\nu_{N,\beta}=V^{-1}\omega([S,T^{-1}ST])=2(u-g_{N,\beta}). \tag{3}
$$

两次方向合成的离散时间加速度是一个显式平面算符，

$$
 A=T^{-1}ST+TST^{-1}-2S
                =2v\sum_x[c_0 Z_x-\sinh(\beta H_x)X_x]. \tag{4}
$$

这里用了 $D^{-1}X_xD=e^{-\beta Z_x H_x}X_x$ 和 $u-1=vc_0$。作用于真空时 $A\Omega=(T^{-1}+T-2)S\Omega$。因 $t\le r^{-1}-r$，

$$
                 V^{-1}\|A\Omega\|^2\le\int t\,d\nu_{N,\beta}. \tag{5}
$$

## 全正与全负平面块的局部翻转

取固定边长 $M$ 的平面方块 $B$。在该块上取实反对称算符 $U_B=|+\rangle\langle-|-|-\rangle\langle+|$，其中两个基态分别令块内自旋全正、全负，块外张量因子取恒等。对不相交的 $B,C$ 有

$$
       \langle U_B\Omega,U_C\Omega\rangle\le0,\qquad \|U_B\Omega\|\le1. \tag{6}
$$

层边际 $\Omega(s)^2$ 继承铁磁 Ising 的 FKG 格条件，有限边际求和保持对数超模，正平方根 $\Omega$ 也保持它。固定两块之外的配置，(6) 的内积仅留各块单色的四种情形，等于 $2[\Omega(+,-)\Omega(-,+)-\Omega(+,+)\Omega(-,-)]$。这给出所述符号。

写 $h_B=\sum_\xi\Omega(+,\xi)\Omega(-,\xi)$，$\xi$ 为块外配置。下面证明当 $M$ 足够大时，对每个 $N\ge 2M+4$ 及所述温度一致有

$$
                \omega([A,U_B])\ge c\,|B|h_B,
                      \qquad h_B\ge c_M>0 . \tag{7}
$$

核心是正真空的一次单格翻转。设 $s^y$ 是翻转 $y$ 后的层配置。由 $T\Omega=\Omega$，

$$
 \frac{\Omega(s^y)}{\Omega(s)}=e^{-\beta s_y H_y(s)}
          E\!\left[e^{-2\beta s_y\sigma_{1,y}}\mid \sigma_0=s\right]. \tag{8}
$$

若 $s_y$ 与其四枚空间近邻全同号，则右侧满足

$$
 \frac{\Omega(s^y)}{\Omega(s)}\le c_0
           \left[1-\frac{1-e^{-4\beta}}{1+e^{8\beta}}\right]. \tag{9}
$$

因为 $\sigma_{1,y}$ 的六个最近邻中已有一个固定为 $s_y$，其余五个取任意值，单点 Gibbs 条件律仍给 $P(\sigma_{1,y}=s_y\mid\sigma_0=s)\ge(1+e^{8\beta})^{-1}$。任意环境下 (8) 还给 $e^{-6\beta}\le\Omega(s^y)/\Omega(s)\le e^{6\beta}$。

由反对称性，$\omega([A,U_B])=2\langle A\Omega,U_B\Omega\rangle$。在 (4) 中仅保留 $y\in B$ 或 $y$ 与 $B$ 相邻的项，其余逐算符与 $U_B$ 对易。对每个保留项和同一 $\xi$，将 $s^+=(+,\xi)$、$s^-=(-,\xi)$ 之差按 $\Omega(s^+)\Omega(s^-)$ 计费。若 $y$ 及其四枚近邻全在 $B$，(4) 除去 $2v$ 后的差为

$$
 2c_0-\sinh(4\beta)\left[\frac{\Omega((s^+)^y)}{\Omega(s^+)}
                              +\frac{\Omega((s^-)^y)}{\Omega(s^-)}\right].
$$

它有一致正下界。确实，令 $b=e^{4\beta}\le 51/20$，则

$$
 \sinh(4\beta)\left[1-\frac{1-e^{-4\beta}}{1+e^{8\beta}}\right]<1.
$$

化简后是 $b-2-b^{-1}-b^{-2}-b^{-4}<0$，左边严格递增，代入有理数 $51/20$ 仍严格为负。取 $\beta\in[\beta_c/2,\beta_c]$ 给共同余量。其余 $O(M)$ 个边界项由 (8) 的粗界一致上盖绝对值，而内点数为 $(M-2)^2$。先固定足够大的 $M$ 就得到 (7) 第一式。层内指定全正的概率至少 $(1+e^{12\beta_c})^{-|B|}$，因为任一单格的有限能界在给出较少条件时仍成立。再用 (8) 逐格将全正块翻成全负块，给 $h_B\ge e^{-6\beta_c |B|}(1+e^{12\beta_c})^{-|B|}$。

令 $N$ 只取 $M$ 的倍数，用不相交方块铺满平面，把 $U_B$ 求和。由 (6)，其作用于真空的范数至多 $\sqrt{V/|B|}$。另一方面 (7) 的交换子之和至少 $c c_M V$。Cauchy–Schwarz 和 (5) 遂给

$$
                  \int t\,d\nu_{N,\beta}\ge c_1>0. \tag{10}
$$

这项常数可以很小，但固定后不依赖温度逼近、横截面或外部动量尺度。

## 逐阶局部矩与临界极限

每个 $j\ge0$ 的矩 $m_j(N,\beta)=\int t^j d\nu_{N,\beta}$ 都是有限个平面交换子的期望。将反对称 Laurent 多项式 $(r^{-1}-r)(r^{-1}+r-2)^j$ 展为 $\sum_{n=1}^{j+1}c_{j,n}(r^{-n}-r^n)$，即有

$$
 m_j(N,\beta)=\frac1V\sum_{n=1}^{j+1}c_{j,n}\,\omega([S,T^{-n}ST^n]). \tag{11}
$$

在 $T^{-n}Z_x T^n$ 中，$K$ 的共轭只改变已有支撑上的矩阵，$D$ 的对角共轭只添一层空间近邻。每个固定 $n$ 的算符范数在 $\beta\in[\beta_c/2,\beta_c]$ 上亦有共同界。因此 $Z_y$ 与该算符的交换子只有有限多个位移可能非零，(11) 逐阶有与 $V$ 无关的上界 $C_j$。这些量可在普通原自旋上读取。任一有限支撑层矩阵 $O$ 只连接有限多个翻转子集 $F$，对每个这样的 $F$ 有

$$
 \frac{\Omega(s^F)}{\Omega(s)}=\frac{D(s^F)}{D(s)}
       E\!\left[\exp\!\left(-2\beta\sum_{x\in F}s_x\sigma_{1,x}\right)
                                     \middle|\sigma_0=s\right]. \tag{12}
$$

故 $\omega(O)$ 是原相邻两时间层上的有限局部函数期望。由平面平移不变性，(11) 也具有此性质。

固定 $\beta<\beta_c$ 先令 $N\to\infty$。磁轴的 Fourier 和在这个极限收敛到原无限体积的 $S_\beta(\lambda)$。例如取一个射出和小于一的固定亚临界集合。对充分宽的周期圆柱，集合及其所有平移的内部没有绕回，Simon–Lieb 逐次射出给 $C_\beta e^{-c_\beta(|n|+|x|_{\rm per})}$ 的一致上界，故可对层间距与横向位移求和。各个局部矩由 (11)–(12) 同时收敛。再令 $\beta\uparrow\beta_c$，$S_\beta(\lambda)$ 收敛至原热侧确定的轴函数 $S_c(\lambda)$，每个局部矩也收敛至临界局部期望。由于总质量和每一更高阶矩均一致有界，任一次测度弱极限 $\nu_c$ 都保留全部矩。其 Stieltjes 变换为 $S_c$，唯一性确定同一份测度。特别地这里没有无穷端的附加常数项，且

$$
 m_0=\int d\nu_c=\gamma,\qquad m_1\ge c_1,
               \qquad m_2\le C_2,\qquad \nu_c(\{0\})=4\pi A_c .
$$

末项来自原临界轴的振幅识别。由 Cauchy–Schwarz，$\nu_c((0,\infty))\ge m_1^2/m_2>0$，给出 (1)。原经典协方差的 Fourier 收敛将 $R^{-2}\widehat G(p/R)$ 的测度极限确定为 $4\pi A_c|p|^{-2}d^3p$。球面无极限质量，且红外界控制原点，故 (2) 的球积分随之收敛。[原热轴 Stieltjes 表示及完整经典协方差](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md)

对任意正整数 $n$，由同一组已给局部矩定义

$$
 U_n=\inf_{b_0=1,\ b_1,\ldots,b_n\in\mathbb R}
                  \sum_{i,j=0}^n b_i b_j m_{i+j}.
$$

这是 $\int P(t)^2d\nu_c(t)$ 在 $P(0)=1$ 的次数至多 $n$ 多项式上的下确界。因此 $4\pi A_c\le U_n\le U_{n-1}$，$U_0=\gamma$、$U_1=\gamma-m_1^2/m_2<\gamma$。每一阶只需有限近邻转移矩，是否能使 $U_n\to0$ 仍待估计。

## 由有限层差逼近真正的剩余振幅

令 $r(t)\in(0,1]$ 由 $r+r^{-1}-2=t$ 决定。还有一列向 $4\pi A_c$ **确实收敛**的上界。每个 $n\ge1$ 有

$$
 F_n=\int r(t)^n d\nu_c(t)
      =\sum_{z\in\mathbb Z^2}\big[G(n-1,z)-G(n+1,z)\big],
           \qquad F_n\downarrow4\pi A_c. \tag{13}
$$

对 $M\ge Cn$，右侧只保留 $|z|_\infty\le M$ 所得 $F_{n,M}$ 满足 $0\le F_n-F_{n,M}\le C n/M$。特别地，取 $M=n^2$ 后 $F_{n,M}+C/n$ 是由实际有限个原二点构成的收敛上界，亦可对先前各项取最小值使之单调。

为证尾界，在 $\beta_c/2\le\beta\le\beta_c$ 统一使用坐标及面对角反射。记 $D_v=\tau_v+\tau_{-v}-2$，若 $v$ 是坐标或面对角原始法向、$|v\cdot x|\ge c|x|$，则 $|D_vG_\beta(x)|\le C_c(1+|x|)^{-3}$。确实，在该方向用两个有间隔的反射面把端点相隔 $l\asymp|x|$ 步，得到 $[0,1]$ 上的正二乘二矩测度。两个对角反射二点质量由三维红外界上盖为 $C/|x|$。在非对角项取两步差，$\sup_{0\le q\le1}q^{l-1}(1-q)^2\le C/l^2$，即得估计。[允许法向上的高阶差分证明，式 F5](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-energy-spectrum.md)

取时间单位 $e$，对 $|h|\le |z|_\infty/4$ 令 $w$ 为 $z$ 主横向坐标的单位向量。在 $(h,z)$，$w,w+e,w-e$ 都有足够法向投影。恒等式

$$
       2D_e=D_{w+e}+D_{w-e}-2D_w-D_wD_e
$$

中最后一项可用 $D_wG_\beta$ 在三个相邻时间层的界控制。因此 $|D_eG_\beta(h,z)|\le C/(1+|z|_\infty)^3$。关于时间零层的对称性给零处前差等于该二阶差的一半，逐步求和即得 $|G_\beta(n-1,z)-G_\beta(n+1,z)|\le C n/(1+|z|_\infty)^3$ 于 $|z|_\infty\ge Cn$。MMS 关于把较近端反射到较远端的比较给每个层差非负。[原反射比较，式 (5.2)](https://arxiv.org/html/1912.07973v4#S5.SS1)

冷侧 (13) 直接是绝对可和的时间转移谱公式。上述二维可和的统一尾允许在右侧取临界，左侧用 $r(t)^n$ 有界连续及测度弱收敛。最后随 $n\to\infty$ 仅 $t=0$ 留存，证明 (13)。这组有限原二点读数逼近的是否为零，等价于质零原子是否消失。

同一法向估计还能将 (1) 传到整个穿孔动量邻域。经典 Fourier 极限提升为

$$
       \lambda(k)\widehat G_{\beta_c}(k)\longrightarrow4\pi A_c
                    \quad (k\to0),
$$

对方向一致，包括原热侧代表在坐标面上的值。确实，正矩测度的证明对任意固定 $j$ 都给 $|\Delta_v^j G_\beta(x)|\le C_j(1+|x|)^{-1-j}$ 于上述投影锥。将位置分成半径 $s$ 的光滑二进壳。在每壳用有限平滑角分片，令其上有同一个允许法向 $v$ 满足 $|v\cdot x|\ge c s$、$|1-e^{ik\cdot v}|\ge c|k|$。若 $k$ 的主坐标在 $x$ 中也大，取该坐标向量；否则与 $x$ 的主坐标作和或差，使空间投影大，而两种号中可保留大动量投影。常数和分片的放缩导数对小 $k$ 一致。对 Fourier 求一次导数会多乘一个 $x_i$。沿该 $v$ 求和分部 $j$ 次，壳对一阶导数的贡献至多 $C_j s^3\min(1,(s|k|)^{-j})$。取 $j>3$ 后按壳求和，得 $|\nabla\widehat G_\beta(k)|\le C|k|^{-3}$，对 $\beta_c/2\le\beta<\beta_c$ 一致。可在每个指定 $k$ 先选分片，再估带 $x_i$ 的原导数，不对依赖 $k$ 的分片作微分。[频率依赖的有限锥分片，式 F6](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/native-energy-spectrum.md)

逐点热极限保留该 Lipschitz 模。于是 $R^{-2}\widehat G_{\beta_c}(p/R)$ 在避开零的每个紧集等度连续，其分布极限已唯一确定，故局部一致收敛。特别地，对充分小的全部非零 $k$，实际有 $\lambda(k)\widehat G_{\beta_c}(k)\le\gamma-\delta_*/2$。
