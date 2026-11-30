# 四盘迟滞谱的零矩与紫外余项

仍取三维最近邻临界无限自由态及四个横向两两分离的固定非负磁盘，早、晚各两枚。令 $D=RH$，$O_-=X_1X_2,\ O_+=X_3X_4$，各切片使用原方差规范。以下以格点能量 $h$ 记 $\nu_R$：它是两个中心化双磁向量的实际偶交叉谱，减去同一原态两种单磁腿交叉谱的能量卷积。测度实但有符号。于是

$$
W_R(s)=\int e^{-isRh}d\nu_R(h),\qquad
d_R=-\int e^{-Rh}d\nu_R(h)
   =\frac2\pi\int_0^\infty\frac{s}{1+s^2}\Im W_R(s)\,ds.
$$

在正 Coulomb 振幅分支，四盘可取为已证 $d_R\log(2+R)\to\infty$ 的固定形状。此时存在一个由盘间距和 $R$ 确定的显式核，将这同一有符号迟滞读数以 $O(1/\log R)$ 的绝对误差写在**格点能量 $h>a/\sqrt{\log R}$** 上。构造用到原四盘谱的一串精确零矩，数目正比于 $R$。核含高次逆热矩，不能将积分的下界换成裸谱质量的下界。[原四盘下界与正时间尾](logarithmic-retarded-contact.md)

## 接触前的整串奇热矩

固定 $\rho>0$，使每个早盘与每个晚盘的横向 $\ell^1$ 格距在大 $R$ 上超过 $2\rho R+2$。对每个 $1\le n\le\lfloor\rho R\rfloor$ 有

$$
                         \int \sinh(nh)\,d\nu_R(h)=0 .               \tag{1}
$$

先在足够大的自由横截面计算。整数共轭一步只将翻转部分的支撑向相邻格点推进一层，最外空间半层为对角算符。故 $[O_+,T^{-n}O_-T^n]=0$，$T=e^{-H}$。取真空期望并用实结构即得两个中心化偶向量在 $T^{-n}$ 和 $T^n$ 的交叉矩相等。同样结论对任一早盘、晚盘的单自旋腿分别成立。因此对两条奇谱的卷积，正、逆 $n$ 步的矩也分别相等。此处没有把 Wick 配对算入相互作用。固定 $R,n$ 后，所需逆矩有限且与横截面无关，因为局部共轭只用有限邻域的有界可逆因子。连续截断和原欧氏转移多项式给无限态的相同等式。[原整数转移的首触恒等式及局部性](first-spatial-contact.md) · [逆矩的自由耗尽](one-step-bond.md)

由 $\sinh(nh)=\sinh h\,U_{n-1}(\cosh h)$，精确可减去 $\sinh h$ 乘以 $\cosh h-1$ 的任意次数 $<\lfloor\rho R\rfloor$ 的多项式。特别地，$\sinh h\,d\nu_R$ 被推到 $\cosh h$ 后的正负部分有前 $\lfloor\rho R\rfloor$ 个相同的多项式矩。若 $d_R>0$ 且 $\nu_R$ 无零能原子，这份非零符号测度至少有 $\lfloor\rho R\rfloor$ 次符号交替。否则可用次数更小的实多项式在依次的符号区间间换号，与该测度的积分严格为正，违反 (1)。若测度只在各分割点带质量，可用同一次数范围内的插值多项式逐点消去这一例外。对于无穷支撑，交替可用依次位于正、负部分测度密度点的小开区间表述。此结论未规定各符号区间的位置、宽度或质量。

## 只读格点高能的有符号核

选光滑非负 $\chi$，在 $[0,1]$ 为一，支撑于 $[0,2]$。令 $T\ge1,\ N=\lfloor\rho R/2\rfloor$，定义

$$
\begin{split}
K_T(E)&=\frac2\pi\int_0^\infty
     \chi(s/T)\frac{s}{1+s^2}\sin(sE)\,ds,\\
P_{N,\omega}(x)&=\omega\sum_{l=0}^{N-1}(-1)^l x^l
                  \prod_{k=1}^l\frac{k^2+\omega^2}{k(2k+1)},\\
L_{R,T}(h)&=K_T(Rh)-\frac2\pi\int_0^\infty
   \chi(s/T)\frac{s}{1+s^2}\sinh h\,P_{N,Rs}(\cosh h-1)\,ds .
\end{split}                                                        \tag{2}
$$

因 (1)，$\int L_{R,T}\,d\nu_R=\int K_T(Rh)\,d\nu_R$。取 $x=\cosh h-1$，函数 $F(x)=\sin(\omega h)/(\omega\sinh h)$ 满足

$$
x(x+2)F''+3(x+1)F'+(1+\omega^2)F=0,\qquad F(0)=1 .
$$

它在零解析。系数递推恰给 (2) 的有限乘积，$\omega=0$ 取连续值。对 $\omega\le2RT$、$0\le h\le a/T$，有 $x\le C a^2/T^2$。Taylor 级数自第 $N$ 项后的相邻项绝对值比至多 $x[1+(2RT/N)^2]/2$。第 $N$ 项本身的绝对值至多 $[e^2 x(1+(2RT/N)^2)/2]^N$，用 $N!\ge(N/e)^N$ 即得。选充分小但固定的 $a=a(\rho)>0$ 使两界的底数都小于 $1/2$。放回 $\omega\sinh h$ 和 $s$ 积分，在 $1\le T\le R$ 上得到

$$
                 \sup_{0\le h\le a/T}|L_{R,T}(h)|\le C e^{-cR}.   \tag{3}
$$

原四盘的谱总变差有统一上界，正时间截断费用至多 $C/T^2$。结合 (2)–(3) 便有

$$
\left|d_R+\int_{h>a/T}L_{R,T}(h)\,d\nu_R(h)\right|
               \le C T^{-2}+C e^{-cR}.                             \tag{4}
$$

特别取 $T=\sqrt{\log(2+R)}$，积分换号后等于 $d_R+o(d_R)$，适用于每个充分大整数 $R$。若按实际读数选择 $T=C_1/\sqrt{d_R}$，取 $C_1$ 大还可在 $h>c\sqrt{d_R}$ 的区域保住至少一半 $d_R$。谱测量可直接对真实偶交叉测度和两种原奇谱卷积施用同一个核再相减。其在大 $h$ 的多项式部分最高按 $e^{Nh}$ 增长，精度费用随尺度增加。式 (4) 明确了这项紫外试验的符号、带宽和误差。

这项放大在原四盘中确有必要。在正 Coulomb 分支，

$$
\int \sinh h\,d|\nu_R|(h)\le C/R,\qquad
 |\nu_R|\{h>a/\sqrt{\log(2+R)}\}\le C_a\sqrt{\log(2+R)}/R .         \tag{4a}
$$

取同层两枚分离盘 $X,Y$，写 $\widetilde X=T^{-1}XT$，此段 $T=e^{-H}$ 为一步转移。若 $X=\sum_x\theta_x Z_x$，有 $\sum_x|\theta_x|^2=O(R^{-1})$。单步 Pauli 恒等式使 $[Z_x,T^{-1}Z_yT]=0$ 于 $x\ne y$，同站交换子的范数一致有界，故 $\|[X,\widetilde X]\|\le C/R$。$\|X\Omega\|\le C$ 来自平面 Coulomb 预算。$\|\widetilde X\Omega\|^2=\langle X\Omega,T^{-2}X\Omega\rangle$ 也一致有界，因隔两步的逆热矩与正热矩在横距超过固定格数的点对上相同。其余点对按局部共轭范数上界求和，只付 $C\sum_x|\theta_x|^2$。还有 $\|\widetilde X^*\Omega\|=\|TX\Omega\|\le C$。

因 $[Y,\widetilde X]=[X,\widetilde Y]=0$，精确有

$$
[XY,\widetilde X\widetilde Y]
    =X\widetilde X[Y,\widetilde Y]+[X,\widetilde X]\widetilde Y Y .
$$

每个对角交换子都与另一枚盘的两个因子对易。用上段的向量范数取真空期望，得 $2\int\sinh h\,d\rho_{XY}\le C/R$，$\rho_{XY}$ 是实际双磁向量的对角谱，中心化不改这项。匹配参考的双粒子谱也满足该界，因为 $\sinh(h_1+h_2)=\sinh h_1\cosh h_2+\cosh h_1\sinh h_2$，每条磁腿的 $\sinh h$ 质量为 $O(1/R)$，$\cosh h$ 质量为 $O(1)$。交叉收缩可按谱 Cauchy–Schwarz 用两对角项支付。对晚、早双盘的实际与匹配交叉测度再各用一次带权谱 Cauchy–Schwarz，即得 (4a)。[单步同站交换子的原转移系数](rotation-spectral-reserve.md) · [任意固定步的反向定义域](first-spatial-contact.md)

若 $K_R$ 是另外一个希望从 (4a) 中同一区域读出至少 $d_R/2$ 的乘子，则它在该区对 $|\nu_R|$ 的平均绝对值须至少为 $c R d_R/\sqrt{\log R}$。这项必要放大严格超过 $R/(\log R)^{3/2}$ 的常数倍。只用该区裸的一阶谱量，不能达到 (4) 的原四盘读数。

还可让微观矩的阶数增长。进一步缩小固定 $\rho$，使同层两盘也相隔 $>2\rho R+2$。对于 $1\le n\le\rho R$ 有

$$
                   \int\sinh(nh)d|\nu_R|(h)\le e^{C(n+1)^3}/R.     \tag{4b}
$$

整数 $n$ 步共轭单站算符的范数至多 $e^{C(n+1)^3}$，因为第 $l$ 层仅需支付半径 $O(l)$ 的二维邻域。对同盘的 $[X,T^{-n}XT^n]$，只收 $O(n^2)$ 邻格内的点对，系数绝对和至多 $C(n+1)^2\sum_x|\theta_x|^2$。对 $\|T^{-n}X\Omega\|^2$，与正 $2n$ 步的误差只收 $O(n^2)$ 邻格，按相同单站共轭界得 $\|T^{-n}X\Omega\|^2\le C+e^{C(n+1)^3}/R$。两盘之间的异项仍对易，因此 (4a) 的双块交换子展开给 (4b)，乘积中的有限个指数因子均可增大 $C$ 支付。参考场以 $\sinh(nh_1+nh_2)$ 的加法公式及两个单腿的相同预算处理。

特别地，若在 $h>a/\sqrt{\log R}$ 上有 $|K_R(h)|\le B_R[1+\sinh(n_Rh)]$，$B_R=R^{o(1)}$ 且 $n_R=o((\log R)^{1/3})$，则该区域的核读数至多 $R^{-1+o(1)}$。因而只缓慢提高几个低阶逆转移矩、同时保持次幂级系数，仍会遗漏 (4) 中的迟滞质量。

## 固定逆热时间中的两种符号

对每个固定 $\tau>0$，置 $M_R(\tau)=\int e^{\tau Rh}d|\nu_R|(h)$。正 Coulomb 分支还满足

$$
\log M_R(\tau)\ \ge\ c_\tau R\exp[-C_\tau/\sqrt{d_R}],
\qquad
\frac{\log M_R(\tau)}{R e^{-\epsilon\sqrt{\log R}}}
                         \longrightarrow\infty\quad(\epsilon>0).    \tag{5}
$$

固定 $R$ 后上式指数矩有限，由两侧切片源的逆转移矩和谱 Cauchy–Schwarz 得到。考虑条带 $|\Re z|<\tau$ 上以 $M_R(\tau)$ 上盖的 $\Phi_R(z)=\int\sinh(zRh)d\nu_R(h)$。(1) 给它在一个固定正实子区间内至少 $c_\tau R$ 个不同零点。用 $w=\tanh(-i\pi z/(4\tau))$ 将条带映到圆盘，所选零点 $w_j$ 留在某个 $|w|\le r_\tau<1$ 中，而 $z=is$ 映到实数 $w=\tanh(\pi s/(4\tau))$。对各 Blaschke 因子，有

$$
1-\left|\frac{w-w_j}{1-\overline{w_j}w}\right|^2
 =\frac{(1-|w_j|^2)(1-w^2)}{|1-\overline{w_j}w|^2}
 \ \ge\ c_\tau e^{-C_\tau |s|}.
$$

逐一除去有限个零点后用最大模原理，故 $|\Phi_R(is)|\le M_R(\tau)\exp[-c_\tau R e^{-C_\tau|s|}]$。另一方面 $|\Phi_R(is)|=|\Im W_R(s)|$。取 $T=C_1/\sqrt{d_R}$，原正时间读数的截断误差小于 $d_R/2$，而正权积分的核绝对积分至多 $C\log(2+T)$。某个 $0<s<2T$ 必有 $|\Phi_R(is)|\ge c d_R/\log(2+T)$。由于 $d_R\log R\to\infty$，取对数时这一因子的损失可吸收，得到 (5)。

同一结论能分别迫使 Jordan 正、负两部分的紫外指数矩增大。给定 $b>0,\tau>0$，取 $0<\tau_0<\tau_1<\min(\rho,\tau)$。在 $h\le e^{-b\sqrt{\log R}}$，总变差上界使时间参数 $\tau_1$ 的指数矩至多 $C\exp[\tau_1 R e^{-b\sqrt{\log R}}]$，它比 (5) 在 $\tau_0$ 处的下界小。令 $n=\lfloor\tau_1R\rfloor$，在其余区域 $\sinh(nh)\ge e^{\tau_0Rh}/3$。而 (1) 使 $\int\sinh(nh)d\nu_R^+=\int\sinh(nh)d\nu_R^-$。对每一边再扣一次低区上盖，故在 $h>e^{-b\sqrt{\log R}}$，两种符号的 $e^{\tau Rh}$ 加权质量的对数都至少为 $R e^{-o(\sqrt{\log R})}$。这些是同一份**已减 Wick**的符号测度的两部分。均不能由匹配模型的裸偶谱直接替代。

## 一阶角向壳不能单独上盖四盘

下面的比较保留三维最近邻格点运动学，检验仅从二点谱输入推出线性收费的可能性。取该格上的无质量 Gaussian 自由场 $\phi$，协方差 $C=(-\Delta_{\rm lat})^{-1}$，Fourier 规范为 $\widehat C(k)=1/\lambda(k)$，$\lambda(k)=2\sum_i(1-\cos k_i)$。观测一个固定的有界奇局部函数 $Y_z=\sin(b\phi_z)$，$b\ne0$ 固定。它有同一正转移、整套格镜像对称及硬谱锥。确实在磁自由场的 $n$ 粒子层能量相加，对每个坐标 $|\sin((\sum_i p_i)/2)|\le\sum_i|\sin(p_i/2)|\le\sinh(\sum_i h_i/2)$。其二点精确为

$$
G_Y(z)=e^{-b^2 C(0)}\sinh(b^2 C(z))
     =c_1 C(z)+c_3 C(z)^3+O(C(z)^5),\qquad c_1,c_3>0.            \tag{6}
$$

该场也有与横动量无关的有限一步振子和。在单粒子分解中，正一步的空间 Fourier 核为 $e^{-h(p)}/[2\sinh h(p)]$，逆一步为 $e^{h(p)}/[2\sinh h(p)]$，二者在位置上只差 $\mathbf1_{x=0}$。将 $Y$ 在 Wick 奇次幂中展开，其时间系数仍由 (6) 的整函数给出。因此

$$
\langle Y_0\Omega,(e^H-e^{-H})Y_x\Omega\rangle
 =e^{-b^2 C(0)}
   \{\sinh[b^2(C(1,x)+\mathbf1_{x=0})]-\sinh[b^2 C(1,x)]\}.
$$

在 $x=0$ 为有限正常数，其余为零。每个固定逆步的真空矩也有限，因为格点单粒子能量有上界、整函数的混沌系数带阶乘分母。这个例子拥有角向 Stieltjes 正性和局部一步和规则。

令 $x=2(1-\cos k_0),\,y=2(1-\cos k_1)$，固定 $k_2=0$，记 $H_Y(x,y)=(x+y)\widehat G_Y(k_0,k_1,0)$。逐方向用硬锥，Stieltjes 表示的支撑满足 $t\ge y$，故 $\partial_x H_Y=\int(t-y)(x+t)^{-2}d\gamma_y(t)\ge0$，且关于 $x$ 凹。交换两轴给 $y$ 方向的相同结论。取固定 $x_0,y_0>0$，在微观波数约 $2^{-j}$ 的壳上写

$$
\delta_j=H_Y(4^{-j}x_0,4^{-j}y_0)
        -H_Y(4^{-j-1}x_0,4^{-j-1}y_0).
$$

有 $\delta_j\asymp j4^{-j}$。为见此，三维格 Green 核 $C(z)=a_0/|z|+O((1+|z|)^{-2})$，$a_0>0$。这个余项也可由 Fourier 端在零附近扣除 $|k|^{-2}$ 后分壳积分两次得到。故 (6) 在扣除 $c_1C$ 后等于 $c_3a_0^3|z|^{-3}$ 加 $\ell^1$ 函数（原点单计）。$|z|^{-3}$ 的 Fourier 变换在零附近等于 $4\pi\log(1/|k|)+O(1)$：对 $1\le|z|\le1/|k|$ 用格壳比较及 $1-\cos(k\cdot z)\le |k|^2|z|^2/2$，外部光滑二进壳沿最大动量坐标分部求和，绝对费用为 $\sum_{2^l\gtrsim1/|k|}C/(2^l|k|)$。乘回 $x+y$，自由极点为常数，得到所述壳量级。

与此同时，四个格点彼此相距 $\asymp R$ 时有一致展开

$$
-\kappa_4(Y_{z_1},Y_{z_2},Y_{z_3},Y_{z_4})
 =c_b\sum_i\prod_{j\ne i} C(z_i-z_j)+O(R^{-4}),\qquad c_b>0.     \tag{7}
$$

因为 $\sin(b\phi)=e^{-b^2C(0)/2}[b\phi-b^3:\phi^3:/6+\cdots]$，最低连接图必须有三条边。各顶点阶数为奇，三条边只能由一枚三次插入与三枚线性插入收缩，$c_b=e^{-2b^2C(0)}b^6$。其余连接项至少四边。也可直接用四个指数高斯期望的有限带符号和，其对六个跨点协方差解析，在共同小邻域内 Taylor 余项一致。四个固定非负分离磁盘的求和给 $d_R^Y\asymp R^{-1}$：每条腿 $\asymp R^{-1}$，四个切片的格点总数 $\asymp R^8$，四次切片规范 $(b_R^Y R)^4\asymp R^{-6}$ 来自 (6) 的正 Coulomb 主项。该 $d_R^Y$ 也等于此场相同 Wick 减项后的正时间迟滞积分，可先加 Abel 阻尼对能谱积分，再撤去阻尼。原场的 Gaussian 混沌给有限切片四矩，聚类排除非真空的零能原子。

因此任一仅从上述二点单调性、转移支撑与一步和规则推出的统一估计 $|d_{2^j}|^p\le C\delta_j$ 都会在 $p<2$ 时失败，固定宽度的相邻壳之和同样失败。这里的观测是 Gaussian 格场的局部函数。若检验二值性及二点运动学，可另观测 $\sigma_z=\operatorname{sgn}\phi_z$。其二点为 $(2/\pi)\arcsin(C(z)/C(0))$（二维正态象限积分），仍有相同的 $j4^{-j}$ 壳。其标准正态 Hermite 展开的首两项为 $\sqrt{2/\pi}({\rm He}_1-{\rm He}_3/6)$。有限个互距 $\asymp R$ 的点的 Gaussian 密度在六个交叉协方差近零时解析并受可积包络支配，于是同一三边图给 $d_R^\sigma\asymp R^{-1}$。一步逆振子矩的结论使用前面的正弦观测。

这些参照的四盘读数自身按 $R^{-1}$ 衰减。精确临界 Ising 在正 Coulomb 假设下另有 $d_R\log R\to\infty$，这是原随机电流才供给的条件。它在 (4)–(5) 中强迫了实际四盘谱的紫外读数，但目前没有把它线性计入原**单磁腿**的可和角向壳，也没有据此排除正 Coulomb 振幅。
