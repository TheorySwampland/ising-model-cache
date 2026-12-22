# 磁化率抽取的 FK 根簇体积

取近临界高温无限自由 FK-Ising 态，$X=|C(0)|$，$d\phi^*=(X/\chi)d\phi$。令 $M=\sqrt{r^3\chi}$，因而 $h_0=z/M$。有绝对常数 $C,c>0$ 使
$$
             \phi^*(X>uM)\le C\exp(-c\sqrt u),\qquad u\ge1.             \tag{1}
$$
特别地 $E X^3\le Cr^3\chi^2$。旧稿在这个三阶矩上付出 $(1+\log r)^3$，它进入了真实场与冻结键图的响应比较。下述估计在每个温度成立，无需规定临界二点指数。[旧稿 (4)–(5) 与 FK 磁化公式](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/fk-field-scale.md)

## 体积尾

给定 $K\ge1$，取 $L=\lceil Kr\rceil$，将根簇体积按 $Q_L$ 内外分为 $X_i+X_o$。原二点指数加权和 $\sum_x e^{c|x|_\infty/r}G_\beta(x)\le C\chi$ 给 $E X_o\le C\chi e^{-cK}$。在 $X>s$ 上，要么 $X_i>s/2$，要么 $X\le2X_o$，故
$$
 E[X;X>s]\le E[X_i;X_i>s/2]+2E X_o .
$$
由平移不变性，可对 $Q_L$ 内的根取平均，每个根周围的内盒都包含于 $B=Q_{2L}$。记 $m_C=|C\cap B|$，$Y=\sum_Cm_C^2$。将同簇的根合并，有
$$
 E[X_i;X_i>s/2]\le |Q_L|^{-1}E\sum_Cm_C^2\mathbf1_{m_C>s/2}
               \le |Q_L|^{-1} E[Y;Y>s^2/4].
$$
给定键图，$S_B=\sum_{x\in B}\sigma_x$ 是独立公平簇颜色之和，每个颜色乘 $m_C$。因此 $Y=E[S_B^2\mid\text{键图}]$。令 $V=EY\le |B|\chi$。条件 Jensen 及 Ising 配对上界给每个整数 $p\ge1$ 以 $EY^p\le E S_B^{2p}\le(2p-1)!!V^p$。配对上界也可用随机流依次把一个标号与其分量内其余标号配对后取并集上界得到。展开指数级数即得 $E[Y e^{cY/V}]\le C V$，常数取 $0<c<1/2$。综合得到
$$
 \phi^*(X>uM)\le C e^{-cK} + C e^{-cu^2/K^3}.
$$
取 $K=\sqrt u$ 即证 (1)。这里远区估计支付的是远区实际占据的质量；根簇即使越出盒子，其全部体积仍计入左端。[原二点指数加权界](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md)

## 几何质量与键图重排

记 $\eta=D/(2EX^3)\in(0,1]$。旧稿的 FK 条件四阶矩公式给
$$
 D=2E X^3-3\lim_{\Lambda\uparrow\mathbb Z^3}
    |\Lambda|^{-1}\operatorname{Var}_{\Lambda}
       \Big(\sum_{C\subset\Lambda}|C|^2\Big).
$$
右侧方差用自由盒中的原零场簇。于是 (1) 给出同温两项结果
$$
 \eta\ge c g,\qquad A=2\eta E^*[(h_0 X)^2].
$$
后一式现在可化为概率判据。沿任意已选温度列，$A$ 有一致正下界，当且仅当存在 $\epsilon>0$ 使 $\eta\ge\epsilon$ 且 $\phi^*(h_0X\ge\epsilon)\ge\epsilon$ 对尾部每个温度成立。确实 $z\le C$ 及 (1) 给 $E^*(h_0X)^4\le C$。二阶矩有统一上界，其正下界由 Cauchy–Schwarz 转化为上述尾概率下界；反向直接在该事件上积分。故要使 $A$ 保持正值，几何质量与抵消后保留的份额必须在同一列温度上同时成立。

令 $L(h)=1-m_\beta(h)/(h\chi)$、$F(h)=E^*[\tanh(hX)/(hX)]$，后者对应给原零场簇上色并冻结键图。在 $h=\lambda h_0$、固定 $\lambda>0$ 时，$1-F(h)\le h^2EX^3/(3\chi)$。原三场强界 (2) 给 $L(h)\ge c_\lambda h^2D/\chi$，从而
$$
 \frac{L(\lambda h_0)}{1-F(\lambda h_0)}\ge c_\lambda\eta\ge c'_\lambda g .
$$
在正则对数分支已有 $g\gtrsim z^2/\log r$，故保留比例的下界从 $c_\lambda z^2/(1+\log r)^4$ 提至 $c_\lambda z^2/\log r$。[真实磁化损失 (2)、反泡界 (8a)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md)

## 从同温单臂读出冻结场强

记 $v(R)=\sum_{Q_R}G_\beta(0,x)$，$\pi_\beta(R)$ 为无限自由 FK 根簇碰到 $Q_R$ 边界的概率。若 $v(R)\le\theta\chi$，其中 $\theta<1/2$ 固定，则 $E[X;\text{碰边}]\ge(1-\theta)\chi$。Hölder 与三阶矩界给 $\pi_\beta(R)\gtrsim_\theta\chi/M$。若在该半径还有匹配上界 $\pi_\beta(R)\le K\chi/M$，则
$$
 \phi^*(X\le xM)\le\theta+xM\pi_\beta(R)/\chi\le\theta+Kx .
$$
固定足够小的 $x>0$，$X\ge xM$ 就承载严格超过半数的磁化率。故使 $F(s_\beta)=1/2$ 的场强满足 $c\le s_\beta M\le C_{\theta,K}$。上界由在 $X\ge xM$ 上取足够大的 $sM$ 得到；下界由 $1-F(s)\le C(sM)^2$ 给出。当 $z$ 有正下界时这才匹配到 $h_0$。单臂的匹配上界及 $\eta$ 的正下界仍待原模型估计。对真实状态方程，另有[直接保留三个外端的四点估计](exterior-source.md)。

## 在相关长度的固定倍数内读取抵消量

取边长 $n$ 的格立方 $B_n=[1,n]^3$，在无限态同一张 FK 图上记
$$
 Z(n)=E\sum_C |C\cap B_n|^4,\qquad
 W(n)=\operatorname{Var}\sum_C |C\cap B_n|^2.
$$
定义 $\mathcal T_L F=[F(4L)-3F(3L)+3F(2L)-F(L)]/(6L^3)$，$L=\lceil Kr\rceil$。则
$$
 \left|\mathcal T_L Z-EX^3\right|
 +\left|3\mathcal T_L W-(2EX^3-D)\right|
 \le C r^3\chi^2 e^{-cK},\qquad K\ge1 .                              \tag{2}
$$
这把冻结贡献和键图重排的抵消量分别定位到四个有限观测窗，外部键仍按真实无限态分布。误差在 $r^3\chi^2$ 单位下对温度一致。

先定位同簇四点。对壳 $E=Q_{2s}\setminus Q_s$、$s\ge r$，写 $N=|C(0)\cap E|$。四个标号同簇的概率不超过对应零场自旋四点矩（包括重合标号）。三种 Wick 配对中，零点的伙伴都在 $E$，故
$$
 EN^3\le 3\sum_{x\in E}G_\beta(x)\sum_{y,z\in E}G_\beta(y-z)
     \le C s^3\chi^2 e^{-cs/r}.
$$
从 $s=L$ 的二幂壳开始用 $L^3$ 三角不等式，得 $\|X-|C(0)\cap Q_L|\|_3\le C(r^3\chi^2)^{1/3}e^{-c'L/r}$。与 (1) 的三阶矩上界合用，$a^3-b^3\le3a^2(a-b)$ 和 Hölder 给
$$
 E[X^3-|C(0)\cap Q_L|^3]\le C r^3\chi^2e^{-c'L/r}.
$$
原四点核 $-u_4$ 在最大端距大于 $L$ 的同量纲尾界已由[热四点式 (5)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md)给出。

在 $Z(n)$ 的四点和中固定相对位移，记 $d_i$ 是第 $i$ 个坐标上的四端跨度。平移计数为 $\prod_{i=1}^3(n-d_i)_+$。当三个跨度均 $\le L$ 时，该计数在 $n=L,2L,3L,4L$ 上取同一首一三次多项式的值，故 $\mathcal T_L$ 给出的权重恰为 1。其余位移的权重绝对值有统一上界，且相对根至少一端距根超过 $L/2$，刚证的尾界适用（$K<2$ 可增大常数）。这就给 (2) 第一项。对每个 $n$，条件着色给 $2Z(n)-3W(n)=-\kappa_4(S_{B_n})$；对后者的核 $-u_4$ 作同一平移计数，得到第二项。若要从 (2) 推出常数缺口，还需在同一列温度上让两个实测贡献之差超过上述误差，并保留 $z$ 的振幅。
