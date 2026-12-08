# 球参与比趋零时的形状与振幅反演

取临界无限自由态，在欧氏格球置 $H_R=\sum_{|x|\le R}G(x)$、$B_R=\sum_{|x|\le R}G(x)^2$、$c_R=H_R^2/(\omega R^3 B_R)$，$\omega=4\pi/3$。上批正极限公式在 $c_R\to0$ 时有奇性。此处直接计算这个分支，给出对数校正及其振幅。下文 $u=\log R$，半径取实数。$\widehat c_R$ 始终指[原有限自由盒及实际降温的读数 (3)](participation-amplitude.md)，已知 $|\widehat c_R-c_R|\le C(1+u)^{-6}$。

## 端点形状的双向选择

在 $c_R\to0$ 分支，$B_R$ 对空间半径慢变。确实，固定 $a>1$ 时 MMS 给 $B_{aR}-B_R\le C_a H_R^2/R^3$。因此 $B_{aR}/B_R\to1$，而 $R^3q(\lfloor R\rfloor)^2\le C B_R$。由已知 $p_*\le3/2$ 得 $p_*=3/2$。在这一分支有等价性
$$
 c_R\text{ 对 }R\text{ 慢变}
 \quad\Longleftrightarrow\quad
 G(x)\sim |x|^{-3/2}\ell(|x|),\quad \ell\text{ 正慢变，方向一致}.        \tag{1}
$$
正向由精确恒等式 $H_R=(\omega R^3 B_R c_R)^{1/2}$ 得 $H_R\in{\rm RV}_{3/2}$。将球内径向质量 $H_{aR}/H_R\to a^{3/2}$ 传至格点，得到 $G(x)\sim [3/(8\pi)]H_{|x|}/|x|^3$。此步用 Qiu 预印本的定性旋转不变性与已发表的格点梯度界。[球质量到各方向格点](ball-inversion.md) 反向由同一径向渐近求和得到 $H_R\sim(8\pi/3)R^{3/2}\ell(R)$。同时 $B_R$ 是 $\ell(r)^2 dr/r$ 的截断积分乘 $4\pi$ 的渐近等价量（用仓内 $B_R\to\infty$），故慢变且 $\ell(R)^2=o(B_R)$。最后一条可在任意固定数目的末端二倍壳逐层下盖再增加层数。即得 $c_R\to0$ 且慢变。

## 比值的首项决定对数幂

设 $u\widehat c_{e^u}\to k\in(0,\infty)$。此时 $c_R\sim k/\log R$，满足 (1)，而且
$$
     G(x)=|x|^{-3/2}(\log |x|)^{b+o(1)},\qquad b=3k/8-1/2 .            \tag{2}
$$
事实上 (1) 的逐点等价式使每一倍径壳的平方和增量满足
$B_{eR}-B_R\sim4\pi R^3q(\lfloor R\rfloor)^2\sim(3/4)c_R B_R$，
这里 $e$ 为自然对数的底数。壳增量除以 $B_R$ 趋零，因而沿 $R=e^n$ 对 $\log B_R$ 求和，得 $\log B_R=(3k/4+o(1))\log\log R$。以单调性补齐中间半径，再用 $H_R$ 的恒等式便得 (2)。这一步也只用 (1) 的定性输入。

更精确地，设 $\int_{u_0}^\infty|\widehat c_{e^u}-k/u|\,du<\infty$ 且仍有 $u\widehat c_{e^u}\to k$。接用仓内原格径向 Yukawa 展开的余项估计，可恢复常数
$$
                  G(x)\sim A |x|^{-3/2}(\log|x|)^b,\qquad 0<A<\infty. \tag{3}
$$
式 (3) 是带前提的反演；原 Ising 的平方和增长对允许的 $k$ 另有下限，见[真实尺度的参与比超额](participation-gap.md)。

## 有符号漂移与振荡误差

对上述首项 $u\widehat c_{e^u}\to k>0$，定义 $h=u^{-1/3}$ 和
$$
 D(u)=\frac{\log\widehat c_{\exp(u+h)}-\log\widehat c_{\exp(u-h)}}{2h}.
$$
有限盒的差分取两个实际半径。存在常数 $K_0$ 使
$$
 \log\frac{R^{3/2}q(\lfloor R\rfloor)}{(\log R)^b}
 =K_0+\frac38\int_{u_0}^{u}(\widehat c_{e^w}-k/w)\,dw
       +\frac1{24}\int_{u_0}^u\widehat c_{e^w}D(w)^2\,dw+o(1).         \tag{4}
$$
特别地，若一次漂移的有符号积分收敛，固定对数前因子 (3) 成立当且仅当第二个积分有限；若第二个积分发散，(4) 左侧趋于正无穷。这里使用的平方量是比值的**相对**变化，并由趋零的比值自身加权。

为证 (4)，令 $t=e^{3u}$，$f(t)=L(t^{1/3})/(4\pi t^{1/3})$，其中 $L$ 为真实原格 Yukawa 展开所用的正谱 Laplace 变换，写 $F(t)=\int_0^t f$、$U(t)=\int_0^t f^2$、$C(u)=F(t)^2/[tU(t)]$、$y=t f(t)/F(t)$。$0\le y\le1$。原格平方和在本分支有 $B_R=\omega U(R^3)+O(1)$，改善了红外界本身给的对数账差。确实 $G(x)=|x|^{-3/2+o(1)}$，与径向核的点差为 $O(|x|^{-2})$，故平方的点差在三维绝对可和。径向核导数以 $CL(r/2)/r^2$ 控制，平方核的格胞积分误差也绝对可和，球面边层的费用趋零。对应的一阶和满足 $H_R=\omega F(R^3)+O(R)$。[原格径向展开及其输入](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md) 结合 $H_R=R^{3/2+o(1)}$、仓内全尺度 $B_R\ge c\log R$ 及有限盒误差，得到
$$
 C(u)-\widehat c_{e^u}=O(u^{-2}),\qquad
 \log C(u)-\log\widehat c_{e^u}=O(u^{-1}).
$$
$\log C$ 的前三阶导数有界。由 (1) 得 $L(R/2)/L(R)$ 在此分支有界，$\log F,\log U$ 的导数估计可逐次用正谱的 $|(R\partial_R)^j L(R)|\le C_j L(R/2)$ 及上端微分。中心差分的截断误差 $O(h^2)$ 与输入误差 $O(1/(uh))$ 都是 $O(u^{-2/3})$。因此 $D(u)=(\log C)'(u)+O(u^{-2/3})$。因 $C=O(1/u)$，这两个读数的加权平方积分之差有有限极限。

从两个积分的定义直接得 $(\log C)'=3(2y-1-Cy^2)$、$(\log U(e^{3u}))'=3 C y^2$。令 $z=y-1/2$，有精确分解
$$
   (\log U(e^{3u}))'=\tfrac34 C+\tfrac12 C'
                         +\tfrac32 C^2y^2+3 C z^2,\qquad
   z=(\log C)'/6+C y^2/2.                                               \tag{5}
$$
由有界导数及 $\int C^2du<\infty$，$3C z^2-C[(\log C)']^2/12$ 绝对可积。又 $F^2=t C U$，$\log C=-\log u+\log k+o(1)$，(1) 使 $\log[R^{3/2}q(\lfloor R\rfloor)]-\log(F/R^{3/2})$ 趋于常数。对 (5) 积分，代回有限读数即可得到 (4)。

最后若首项误差绝对可积，设 $Z(u)=\log(u C(u)/k)$。则 $Z,Z',Z''$ 有界且 $\int |Z|\,du/u<\infty$。分部积分给 $\int (Z')^2du/u<\infty$：边界项为 $ZZ'/u$，余项由 $\int |Z|(|Z''|/u+|Z'|/u^2)\,du$ 支付。因此 $\int C[(\log C)']^2du<\infty$。在 (4) 中两项漂移均趋于有限值，得到 (3)。
