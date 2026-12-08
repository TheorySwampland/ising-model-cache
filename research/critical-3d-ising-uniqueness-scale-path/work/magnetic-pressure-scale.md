# 原生磁化的偏差代价与压强分支

沿用 $X_R(f)=b_R\sum_x f(x/R)\sigma_x$、$D(R)=R^3b_R$、$K_r=r^3P(b_r)$。$P(h)$ 为原格每格点的相对压强，$m(h)=P'(h)$。使用[尺度比较](pressure-window.md)
$$
 c(R/r)^{1/2}\le D(R)/D(r)\le C(R/r)^{3/2},\qquad
 b_R^{-2}\asymp R^3\chi_R\quad(R\ge r\gg1).
$$
以下 $f$ 为固定非零非负光滑紧支窗，也可取单位立方指标。所有概率均在原临界零场自由态中计算。常数可依赖窗及指定的阈值。

## 一个零场偏差概率检验全尺度弱场稳定性

在所有 $r\gg1$、$R/r\gg1$ 上，任取固定 $A>0$，有
$$
 \mathbb P_0\{X_R(f)\ge A D(R)/D(r)\}\ \ge\ \exp[-C_A(R/r)^3]. \tag{1}
$$
若 $M=\sup_{r\gg1}K_r<\infty$，还有
$$
 \mathbb P_0\{X_R(f)\ge A D(R)/D(r)\}\ \le\ \exp[-c_{A,M}(R/r)^3]. \tag{2}
$$
反过来，只对一个单位立方指标和一个固定 $A>0$ 有 (2)，已蕴含 $M<\infty$。结合前篇的弱场稳定性定理，(2) 也等价于所有 $o(b_r)$ 有符号源均保持各起始尺度的零场切线及固定混合矩。

对 (1)，先以边长约 $u$ 的格立方划分支撑，$1\ll u\ll R$。其中至少 $c_f(R/u)^3$ 块落在 $f\ge c_f>0$ 的固定内区。每一内块的加权磁化方差至少为 $c_f b_u^{-2}$：以格胞中一枚固定比例的非负光滑参考窗从下控制，用二点非负和尺度比较。由 Lebowitz 四点界、Paley–Zygmund 及翻转对称性，加权磁化超过 $c_f/b_u$ 的概率一致有正下界。其余各块只要求加权和非负，各自概率至少 $1/2$。这些都是递增事件，FKG 给出联合概率 $\ge \exp[-C_f(R/u)^3]$。事件上 $X_R(f)\ge c_f D(R)/D(u)$。取 $u=r/L$，由 $D(r)/D(u)\gtrsim\sqrt L$，一个与两半径无关的 $L$ 就达到给定的 $A$。

正场下的平铺比较给出
$$
 \log \mathbb E_0\exp(tX_R(f))\le C_f R^3P(\|f\|_\infty b_Rt),\qquad t\ge0 . \tag{3}
$$
在一格立方包住支撑，用非负剩余权和 FKG 将测试增加到包盒内的常磁源。平铺任意多个这样的盒子，再用一次 FKG，最后取外盒热力学极限即可。单位格点压强不受表面阶的边界影响。对 (2) 取物理格场 $b_u/\|f\|_\infty$，$u=Lr$。指数 Chernoff 界为 $-(R/u)^3[A D(u)/(\|f\|_\infty D(r))-C_f M]$。固定足够大的 $L$ 即得。

为证反向，令 $I(z)=\sup_h(hz-P(h))$ 为原格磁化密度速率函数。对 $z\in(0,1)$，零场中立方平均磁化至少为 $z$ 的每格点指数代价为 $I(z)$。这里也可直接用正场 $h$ 倾斜有限盒：临界连续性使 $m(0+)=0$，正场压强解析且磁化严格递增至一；选择 $m(h)>z$ 再从上逼近 $z$，上下界相合。有限程相互作用使自由边界与无限体积边际的对数概率差至多为表面积阶。立方指标的几何体积常数并入 $A$。于是 (2) 意味着所有充分大 $u$ 都有 $I(A/D(u))\ge c/u^3$。取固定大 $L$。对 $z\le A/D(r/L)$ 有 $b_rz\lesssim_{A,L} r^{-3}$。对 $A/D(r/L)\le z\le z_0$，取 $u\le r/L$ 使 $z=A/D(u)$，其中 $z_0=A/D(u_0)$，$u_0$ 足够大。这只用 $D$ 连续及趋于无穷。此时 $b_r z=(A/u^3)b_r/b_u\le CA L^{-3/2}/u^3$，选大 $L$ 后有 $b_r z\le I(z)$。最后 $z\ge z_0$ 时 $I(z)\ge I(z_0)>0$，而 $b_r\to0$。取 $P(b_r)=\sup_{-1\le z\le1}(b_rz-I(z))$ 即得所需上界。

## 有界压强给出的磁化尾部及 Lee–Yang 零点

设 $\mu$ 为任一实际场律切线，$v_\mu(s)=E_\mu X(\psi(\cdot/s))^2$，$t_s=v_\mu(s)^{-1/2}$。对任意充分小的 $s$，
$$
 \log E_\mu e^{t_s X(f)}\ \ge c_f s^{-3},\qquad
 \log E_\mu e^{t_s X(f)}\ \le C_{f,M}s^{-3}\quad\text{若 }M<\infty. \tag{4}
$$
沿实现列，$b_{sR}/b_R\to t_s$。上界由 (3) 在尺度 $sR$ 得到，利用 GHS 使 $P(ch)\le\max(1,c^2)P(h)$。下界可在 $f$ 的正内区放置 $c_fs^{-3}$ 枚不交的 $s$ 倍参考窗，取固定正倍数使其和逐点不超过 $f$。FKG 及零场翻转使对数矩母函数至少是这些窗的对数矩母函数之和；每项由 $\mathbb E\cosh Y\ge1+\mathbb E Y^2/2$ 给出严格正的常数。上述取极限只需每个固定 $s$ 的零场高斯矩界。

对所有正测试的 Lee–Yang 典范乘积，$\lim_{t\to\infty}t^{-2}\log E_\mu e^{tX(f)}=\gamma_f/2$ 是高斯指数因子的二次系数。若接触协方差为 $c_\mu\delta_0$，则 $v_\mu(s)/s^3\to c_\mu\|\psi\|_2^2$，由二点协方差测度在对角线外的局部有限性得出。结合 (4)，在有界分支 $\gamma_f\le C_{f,M}c_\mu$。因此任一无接触切线的每个非零正局部磁化都没有非退化高斯卷积因子，也不可能本身是高斯变量。

若全尺度协方差唯一，[相邻轴点判据](axial-mass-determinant.md) 给出核 $c|x-y|^{-1-a}$，$0\le a\le1/2$。于是任一切线上 $v_\mu(s)=s^{5-a}$。在有界压强分支，置 $q=6/(5-a)$，得到对全体大 $t,x$ 的双边界
$$
 c_f t^q\le\log E_\mu e^{tX(f)}\le C_f t^q,\qquad
 \exp[-C_f x^{6/(1+a)}]\le
 \mathbb P_\mu(X(f)\ge x)\le \exp[-c_f x^{6/(1+a)}].             \tag{5}
$$
常数可一致用于所有切线。上尾由指数 Markov 不等式优化。下尾对 $e^{tX(f)}$ 应用 Paley–Zygmund，用 $t$ 处的下界和 $2t$ 处的上界，得到 $X(f)\ge c t^{q-1}$ 的概率至少 $e^{-Ct^q}$。

更具体地，若 $iy_j$（$y_j>0$）为此磁窗按重数计的正虚轴零点，有固定 $0<\epsilon<1<L$ 使每个充分大 $T$ 均满足
$$
 cT^q\le\#\{j:\epsilon T\le y_j\le L T\}\le CT^q . \tag{6}
$$
由无接触结论，$\log E_\mu e^{tX(f)}=\sum_j\log(1+t^2/y_j^2)$。在 $t=u$ 处看每个 $y_j\le u$ 的贡献，得计数 $N(u)\le C u^q$。把常数增大后对所有 $u>0$ 成立，有限处零点离原点有一致正距离（来自方差的一致上界）。分部积分估计 $y_j\le\epsilon T$ 的总贡献为 $O(\epsilon^q(1+|\log\epsilon|)T^q)$，$y_j\ge LT$ 的总贡献为 $O(L^{q-2}T^q)$。由 $q<2$ 可使两项之和小于 (5) 中下界的一半。中间每项的贡献至多 $\log(1+\epsilon^{-2})$，得到 (6)。从 (5) 及单窗高斯刚性亦知：若相邻轴点斜率趋零，使全族趋于无质量高斯自由场，则 $K_r$ 实际趋于无穷。即使仅有 $K_{r_i}\le M$ 的一列，取固定 $L$、$R=Lr_i$，(3) 给出其极限正态窗在 $t=L^{5/2}$ 处的对数矩母函数至多 $CM L^3$，与 $L^5/2$ 矛盾。相同论证适用于任一非白齐次协方差的全尺度高斯极限。

## 原格 Binder 缺口与磁化方程

记 $B_R=3-E X_R(\psi)^4$。规范化 Lee–Yang 乘积写成
$\log E e^{tX_R}=\gamma t^2/2+\sum_j\log(1+c_jt^2)$，$\gamma+2\sum c_j=1$、$12\sum c_j^2=B_R$。按权 $\gamma$ 在零点、$2c_j$ 在 $c_j$ 放概率质量，用凸函数 $z\mapsto\int_0^1(1+ut^2z)^{-1}du$ 作 Jensen，得到
$$
 \log E e^{tX_R(\psi)}\ge \frac3{B_R}\log(1+B_R t^2/6).           \tag{7}
$$
零缺口时右端为 $t^2/2$。有限 $R$ 的变量有界且方差一，故 $B_R>0$。取 $t=B_R^{-1/2}$，(3)、(7) 及 $P(h)\le h m(h)$ 给出
$$
 D(R)\sqrt{B_R}\,m(\|\psi\|_\infty b_R/\sqrt{B_R})\ge c_\psi .
 \tag{8}
$$
先用 $m\le1$ 得 $D(R)\sqrt{B_R}\gtrsim1$，从而 (8) 中的场强为 $O(R^3b_R^2)=O(\chi_R^{-1})\to0$。再用 $m(0+)=0$ 得原模型无条件的严格增长 $D(R)^2B_R\to\infty$。

对任意 $R\ge r\gg1$，在 (3)、(7) 取 $t=b_r/b_R$ 得
$$
 M_r:=C_\psi K_r\ \ge\
 c_\psi\frac{(r/R)^3}{B_R}
 \log\!\left(1+\frac{B_R}{6}(b_r/b_R)^2\right).              \tag{9}
$$
特别地，若 $\sup K_r\le M$，固定 $L>1$，则对所有充分大 $R$，只要 $\chi_R/\chi_{R/L}>C_\psi(M+1)$，就有 $B_R\ge c_\psi L^{-5}$。确实 $b_{R/L}/b_R\lesssim L^{5/2}$，若 $B_R<c_\psi L^{-5}$，(9) 将控制 $\chi_R/\chi_{R/L}\asymp L^{-3}(b_{R/L}/b_R)^2$。当相邻轴点斜率收敛时，该磁化率比趋于 $L^{2-a}$（轴向正则变化与径向壳层比较），选取固定大 $L$ 就对所有晚尺度给出严格正的 Binder 下界。

若同时存在原生临界磁化指数 $m(h)=h^{1/\delta+o(1)}$（$1<\delta<\infty$）及全尺度轴点斜率极限 $a$，则 (8) 给出
$$
 \limsup_{R\to\infty}\frac{-\log B_R}{\log R}
 \le \frac{(1+a)\delta-(5-a)}{\delta-1}.                      \tag{10}
$$
事实上 $b_R=R^{-(5-a)/2+o(1)}$、$D(R)=R^{(1+a)/2+o(1)}$。又 $B_R\le2$、$B_R\gtrsim D(R)^{-2}$，故取对数时弱场指数中的 $o(1)$ 只产生 $o(\log R)$。当 $\delta=(5-a)/(1+a)$ 时，(10) 排除了哪怕一条多项式快速消失的 Binder 子列。此结论允许 $K_r$ 无界。

## 不假设斜率存在的尺度密度

固定 $M<\infty$ 与 $\theta<2/3$。存在固定 $L>1$ 和 $\epsilon>0$，使所有原尺度中满足
$$
                  K_{R/L}>M\quad\text{或}\quad B_R\ge\epsilon       \tag{11}
$$
的集合有至少 $\theta$ 的下对数密度。特别地，在有界压强分支，Binder 亏损在一个正下对数密度集合上一致离开零。

采用[原格反射电流与壳层估计 (3)](axial-current-window.md) 的 $\chi_R\gtrsim R^{4/3}$。

令 $\ell=\log L$。由滑动尺度比较，$0\le U(s):=\log(\chi_{e^s}/\chi_{e^{s-\ell}})\le 2\ell+C$。将差值在 $s\in[\ell,T]$ 积分，除两端长 $\ell$ 的区间外都抵消。刚证的磁化率下界给出 $\liminf T^{-1}\int_\ell^T U(s)\,ds\ge4\ell/3$。取 $H=\log(C_\psi(M+1))$，增大常数使 $H>0$。于是在 $U>H$ 事件上的下对数密度至少为 $(4\ell/3-H)/(2\ell+C-H)$。取固定大 $\ell$ 使其超过 $\theta$，并在 (9) 使用 $\epsilon=c_\psi L^{-5}$，即得 (11)。这些结论没有判定原模型的压强分支或场律唯一性。

在有界压强分支，临界磁化的均场下界更直接给 $\chi_R\gtrsim_M R^{3/2}$，同一积分将下对数密度加强至任意 $\theta<3/4$。再采用源流单元的平面删键比较，则全部晚尺度的 Binder 缺口一致离开零，见[伸缩端点及磁化率的严格幂界](susceptibility-endpoint.md)。
