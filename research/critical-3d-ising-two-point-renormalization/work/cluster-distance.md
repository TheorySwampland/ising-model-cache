# 由原 FK 簇的体积和内部距离恢复固定振幅

取临界零场无限自由 FK–Ising 律。记 $C(0)$ 为原点的簇，$N=|C(0)|$。临界磁化为零，所以 $N$ 几乎处处有限。给定这个**按站点抽到的簇**，在其全部站点上均匀取 $Z$，含原点本身。下文给出一个固定振幅充分条件，输入只有一条整数尾分布和一个实随机变量的条件分布。它们在三维原模型上的收敛仍待证明。[Edwards–Sokal 耦合与簇着色](https://ems.press/content/book-chapter-files/33119) · [临界无自发磁化](https://arxiv.org/abs/1311.1937)

设 $1/5\le\alpha\le1/3$，令 $D=3/(1+\alpha)$、$p=3-D(1-\alpha)=6\alpha/(1+\alpha)$。若
$$
 \Pr(N>m)\sim c m^{-\alpha},\qquad
 \mathcal L\!\left(|Z|/N^{1/D}\mid N>m\right)\Longrightarrow\mathcal L(Y),
 \qquad 0<c<\infty,                                                    \tag{1}
$$
其中 $Y$ 几乎处处有限，则接用仓内[原格径向展开 (1)](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)后，
$$
 G(x)\sim A|x|^{-p},\qquad
 A=\frac{c\alpha D}{4\pi}\,E[Y^{-(3-p)}]\in(0,\infty).               \tag{2}
$$
误差对欧氏方向一致。两条输入都使用同一真实根簇，距离取格距一的欧氏长度。所需负矩的有限性也由原 Ising 矩界推出。文末的球窗反演可单独用于其它近似轨迹。端点 $\alpha=1/3$ 的固定前因子已由[体积尾检验](cluster-tail.md)与仓内折叠壳排除。

## 对真实大簇与小簇支付统一费用

设 $D_R=B(0,R)\cap\mathbb Z^3$，$s_C=|C\cap D_R|$，$V_R=E\sum_C s_C^2$。由独立给各簇赋对称磁号，$V_R$ 是原球磁化 $M_R$ 的方差，且
$$
 E\sum_C s_C^4\le E M_R^4\le3V_R^2 .
$$
后一式为零场 Ising 四点配对上界。写 $F(m)=\Pr(N>m)$。对任意 $k\ge1$，用 $s_C\le k$ 部分与其余部分拆和，平移不变性给
$$
 V_R\le |D_R| E(N\wedge k)+3V_R^2/k^2.
$$
取 $k=\sqrt{6V_R}$ 并用 $F(m)\le C(1+m)^{-\alpha}$，有
$$
                    V_R\le C R^{6/(1+\alpha)}=C R^{2D}.              \tag{3}
$$
小簇 $|C|\le\varepsilon R^D$ 对 $V_R$ 的总贡献不超过 $|D_R|E(N\wedge\varepsilon R^D)\le C\varepsilon^{1-\alpha}R^{2D}$（先固定 $\varepsilon$ 再取大 $R$）。对 $|C|>H R^D$，先去掉 $s_C>k$，再在其余部分使用 $s_C^2\le k s_C$，得上界
$$
 3V_R^2/k^2+k|D_R|F(HR^D)\le C H^{-2\alpha/3}R^{2D},
 \qquad k=H^{\alpha/3}R^D,\quad H\ge1 .                              \tag{4}
$$
因此 $N/R^D$ 的小端与大端在原二点的未归一尺度 $R^{2D}$ 上都有一致可去的误差。式 (3)–(4) 只用体积尾上界。

## 从单个簇求出球方差

记球自重叠 $w(r)=\frac{\pi}{12}(4+r)(2-r)^2\mathbf1_{0\le r\le2}$，并记格球重叠 $A_R(z)=|D_R\cap(D_R-z)|$。由平移和均匀抽点，有精确等式
$$
 V_R=E[N A_R(Z)].
$$
逐个单位立方比较，球面厚常数的两层所占体积为 $O(R^2)$，故 $R^{-3}A_R(z)=w(|z|/R)+O(1/R)$ 一致成立。限制在 $\varepsilon R^D<N\le HR^D$ 时，代换的误差为 $o(R^{2D})$。

令 $m=R^D$。乘上 $m^\alpha$ 后，$(N/m,|Z|/N^{1/D})$ 的联合测度在第一坐标的每个紧区间 $[\varepsilon,H]\subset(0,\infty)$ 上，趋于 $c\alpha s^{-1-\alpha}ds\,\mathcal L(Y)(dy)$。确实，对事件 $N>sm$ 和第二坐标的有界连续测试，直接在阈值 $sm$ 用 (1)；阈值之差给区间，再以紧区间上的连续函数逼近。因 $3+D(1-\alpha)=2D$，用 (4) 及小端估计送去截断，得到
$$
 \lim_{R\to\infty}R^{-2D}V_R
 =c\alpha\int_0^\infty s^{-\alpha}E[w(s^{1/D}Y)]\,ds
 = c\alpha D E[Y^{-(3-p)}]\int_0^2 z^{2-p}w(z)\,dz.                 \tag{5}
$$
非负积分容许 Tonelli；若 $Y=0$ 有正概率，第一项将无穷，与 (3) 矛盾。$Y$ 几乎处处有限使极限严格为正。

## 从一个未归一球方差反演逐点振幅

对任意固定 $1\le p<2$，$V_R\sim C_V R^{6-p}$、$0<C_V<\infty$，等价于原格固定振幅渐近，换算为
$$
 A=C_V/I_p,\qquad
 I_p=4\pi\int_0^2 r^{2-p}w(r)\,dr
     =\frac{2^{7-p}\pi^2}{(3-p)(4-p)(6-p)}.                           \tag{6}
$$
为证逆向，原格展开写 $G(z)=L(|z|)/(4\pi |z|)+O(|z|^{-2})$，$L$ 为有限正测度的 Laplace 变换。设 $t=2R$。展开误差在全和中为 $O(R^4)$。格球重叠替换的费用至多 $CR^2\chi_{2R}=O(R^4)$，由红外界。余下径向和换积分的费用同阶：在单位球外 $|L(r)|\le C$、$|L'(r)|\le C/r$，单位格内核误差为 $O(r^{-2})$，重叠体积的 Lipschitz 常数为 $O(R^2)$。原点的费用为 $O(R^3)$。于是
$$
 V_{t/2}=\frac{\pi}{12}H(t)+O(t^4),\qquad
 H(t)=\int_0^t rL(r)(2t^3-3t^2r+r^3)\,dr .
$$
若 $H(t)\sim k t^{6-p}$，则 $H'(t)=6t J(t)$，$J(t)=\int_0^t(t-r)rL(r)dr$。$H'$ 和 $J'$ 都非减。依次用单调密度定理于 $H$ 和 $J$，得
$J'(t)=\int_0^t rL(r)dr\sim k(6-p)(4-p)t^{3-p}/6$。
再以 $u=t^2/2$ 为自变量，后一积分的导数为非增的 $L(\sqrt{2u})$。同一定理给
$L(t)\sim k(6-p)(4-p)(3-p)t^{1-p}/6$。这些单调密度步骤也可直接用 $[t,\lambda t]$ 和 $[t/\lambda,t]$ 上的差商夹逼后令 $\lambda\downarrow1$。代入原格展开即 (6)，正向由球壳积分得到。将 (5) 代入 (6) 给出 (2)。

这条路线将固定振幅的未知量放在单根簇的体积尾常数及其内部一枚均匀点的距离分布上。只掌握体积尾的幂次时，式 (3) 给出场的上界，式 (5) 所需的体积常数与距离读数仍须估计。

## 慢变尾如何进入原二点的振幅

上述轨迹还可保留慢变的体积尾。设 $F(m)=m^{-\alpha}\ell(m)$，$\ell$ 正慢变，定义单调的长度 $r(m)=(m/F(m))^{1/3}$，以 $m_R$ 为 $r$ 在 $R$ 处的广义反函数。可将整数尾作阶梯延拓。由正则变化，$r(m_R)\sim R$、$R^3 F(m_R)\sim m_R$，且 $m_R$ 对 $R$ 的变化指数为 $D$。在这一规范下，假设
$$
     \mathcal L\big(|Z|/r(N)\mid N>m\big)\Longrightarrow\mathcal L(Y_0),
        \qquad Y_0<\infty\text{ 几乎处处}.
$$
则在相同的仓内径向展开下，
$$
 G(x)\sim \frac{\alpha D}{4\pi}
        E[Y_0^{-(3-p)}]\,\frac{m_{|x|}^2}{|x|^6}.                      \tag{7}
$$
于是该分支已选择指数与全部尺度的二点形状。固定振幅恰要求 $\ell(m)$ 有有限正极限。

下面说明截尾不会丢掉慢变因子。写 $m=m_R$。Karamata 求和给 $E(N\wedge k)\le C kF(k)$ 于大 $k$。在球方差不等式中取 $k=\sqrt{6V_R}$，得 $k\le C R^3 F(k)$。若 $k\ge m$，尾的单调性给 $k\le C' m$；另一情形已有同一上界。故 $V_R=O(m^2)$。在 $N\le\varepsilon m$ 上的贡献除以 $m^2$ 后，上极限至多 $C\varepsilon^{1-\alpha}$。在 $N>Hm$ 上按 (4) 取 $k=H^{\alpha/3}m$，上极限至多 $CH^{-2\alpha/3}$。两处均先固定 $\varepsilon,H$ 再送 $R$ 至无穷，使用 $F(sm)/F(m)\to s^{-\alpha}$。

在紧的中间区间，第一坐标的测度改用 $F(m)^{-1}$ 归一化。$r(sm)/R\to s^{1/D}$ 在每个这样的区间上一致，故 (5) 的同一证明给 $V_R/m^2\to\alpha D E[Y_0^{-(3-p)}]\int_0^2 z^{2-p}w(z)\,dz\in(0,\infty)$。球方差现在是指数 $2D=6-p$ 的正则变化函数。反演 (6) 用的每一次单调差商只取固定倍率，故保留同一慢变因子，给 $G(x)\sim V_{|x|}/(I_p |x|^6)$，由此得到 (7)。最后 $(m_R/R^D)^{1+\alpha}\sim\ell(m_R)$，且可在 $R=r(m)$ 处返回给定的大体积（相邻整数的 $r$ 比趋一）。这给固定前因子与尾常数的双向判别。实际模型仍缺该单根距离的分布极限以及尾函数的所需精度。
