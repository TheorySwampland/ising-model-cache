# 尖锐格层的接触质量与整面预测

在 $p_*=3/2$ 取整数宽 $R$，记 $F_R=F(R^{-2})\asymp\chi_R=R^{3/2+o(1)}$。用 $(R^3F_R)^{-1/2}$ 归一体窗，用 $R(R^3F_R)^{-1/2}$ 归一一层的二维窗。先取任一体场收敛列，再按需抽子列。下文给出整张微观平面的线性预测与完整条件预测之间的**准确极限差**。当尖层涨落有界时，同一列还辨认出格层与体场的联合律，包括非高斯体场。

## 从原轴谱算每一层

以 $m=R\sqrt\tau$ 推送原轴 Stieltjes 测度 $\nu_0(d\tau)/[(R^{-2}+\tau)F_R]$ 得概率 $\pi_R$；设其在 $[0,\infty]$ 的极限为 $\pi$。体切谱为 $\int(1+m^2)/(|\xi|^2+m^2)\,d\pi$，无穷端贡献常数。记 $b_{R,j}(k)$ 为原两点在法向位移 $j$ 的切向 Fourier 变换于 $k/R$ 处乘 $R/F_R$，以下切向 Plancherel 测度取 $dk/(2\pi)^2$。在任一 $0<k_0\le |k|\le k_1<\infty$ 上，一致于所有整数 $j$，
\[
 b_{R,j}(k)=\int\frac{1+m^2}{2s}\,e^{-|j|s/R}\,d\pi_R(m)+o(1),
 \qquad s=\sqrt{|k|^2+m^2}.                                           \tag{1}
\]
这是对物理格层的绝对误差，即使右边发散也成立。原 Fourier 密度与 $F(\widehat{\mathcal L})$ 在原点附近相差至多 $C/|p|$，在其余穿孔区有界。乘法向相位再积分，费用至多 $O(R\log R/F_R)$。设 $a=\tau+2\sum_{i=1}^2(1-\cos(k_i/R))$。一维格预解在第 $j$ 层的系数恰为 $e^{-|j|\gamma}/\sqrt{a(4+a)}$，$\gamma=2\operatorname{arsinh}(\sqrt a/2)$，可由二阶差分方程求得。它与 $e^{-|j|\sqrt a}/(2\sqrt a)$ 之差一致有界：$a\le1$ 时相对速率误差为 $O(a)$，且 $x e^{-x}$ 有界；$a\ge1$ 时两项各自有界。$\nu_0$ 有限，故付 $O(R/F_R)$。最后 $R^2(a-\tau)=|k|^2+O(R^{-2})$，缩放后被积核对 $|k|^2$ 的导数在该环上一致有界，得 (1)。[原谱及格参照的全角误差](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)

固定 $|k_*|=1$，抽取 $b_{R,0}(k_*)\to H\in[0,\infty]$。若 $H<\infty$，则 $\pi(\{\infty\})=0$ 且 $\int\sqrt{1+m^2}\,d\pi<\infty$；这是 (1) 在 $k_*$ 处的一阶矩上界。置
\[
 d\zeta_k(m)=\frac{1+m^2}{2s}\,d\pi(m)\quad(m<\infty),\qquad
 B(k)=\int d\zeta_k,\qquad \lambda=H-B(k_*)\ge0 .
\]
对每个非零紧动量环，$b_{R,0}\to B+\lambda$ 一致成立，因为 (1) 在 $k,k_*$ 的核之差在 $m\to\infty$ 一致为 $O(1/m)$。若 $H=\infty$，同一差仍有界，故全环一致趋于无穷。下文把后一种情况的实际分母直接记作 $H(k)=\infty$，有限时记 $H(k)=B(k)+\lambda$。有限的 $\lambda$ 是阶一质量矩逸向无穷的量的一半，任何有限质量的正体谱在尖层上都另保留自己的 $B$。

这枚常数还可直接用原平面的小圆盘测量。对每个固定 $\epsilon>0$，
\[
 \frac R{F_R}\sum_{|x'|\le\epsilon R}G(x',0)
 =\frac12\int (1+m^2)\frac{1-e^{-\epsilon m}}m\,d\pi_R(m)+o(1).     \tag{2}
\]
$m=0$ 按连续值。用同格参照的 $O_\alpha(|x|^{-2+\alpha})$ 位置误差在二维求和即可换成连续 Yukawa 混合核 $K(r)$。把径向格和换成二维圆盘积分只付 $O(\log R)$ 的未归一误差：圆盘格点计数与面积相差 $O(1+r)$，分部求和后用 $K$ 递减和 $K(r)\le C/r$；原点及单位圆盘单独计入 $O(1)$。取 $0<\alpha<1/2$ 则两项归一后都趋零。将 (2) 与 (1) 在 $k_*$ 的式子相减，其核差在无穷端趋零。于是 $H<\infty$ 时，先令 $R\to\infty$ 后令 $\epsilon\downarrow0$，(2) 的极限恰为 $\lambda$；$H=\infty$ 时每一个固定圆盘的质量都发散。由穿孔位置收敛，有限情形的整张等时位移测度为通常迹协方差加 $\lambda\delta_0$。轴谱、原层 Fourier 及原圆盘在这里采用同一绝对单位。

## 整面非线性残差的极限

取固定非零正乘积体窗 $f(x',t)=h(x')\psi(t)$，$\psi$ 光滑紧支于正深度且远离零，记 $L(s)=\int\psi(t)e^{-ts}dt$。先采用上述 $F_R$ 体单位，令 $X_R=X_R(f)$，若需方差一，将下式除以 $\lim E X_R^2>0$。有
\[
 \lim E r_R^2 =
 \int |\widehat h(k)|^2
 \left[\int L(s)^2\,d\zeta_k -
       \frac{\big(\int L(s)\,d\zeta_k\big)^2}{H(k)}\right]\frac{dk}{(2\pi)^2}.
                                                                         \tag{3}
\]
分母无穷时商为零。反射条件独立给完整面预测的平方范数为镜像协方差；逐切向动量投影到全部单站面自旋时，线性部分的谱密度为体面互谱平方除以 $b_{R,0}$。[原格整面投影式 (3)–(4)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-plane-residual.md)

在每个紧环内对 (1) 按 $\psi$ 的层系数作一次或两次 Riemann 和：实际深度与 $R$ 可比，指数因子使无穷端贡献一致消失。体面互谱及镜像谱分别趋于 $\int L\,d\zeta_k$、$\int L^2d\zeta_k$。原反射谱是正测度且逐纤维支配线性投影谱，这是面条件均值的正交投影收缩，对原窗所有切向平移的线性组合也成立。原反射谱总质量收敛到由体切谱算出的镜像协方差，恰等于上面局部极限密度的全积分。故紧环之外（含切向零频附近）的余额可任意小；经离散 Fourier 周期化的横窗在紧环趋于 $\widehat h$。这证明 (3)，没有截去任何微观横频的预测器。

若 $\pi$ 在有限质量处有质量，则 $\int L^2\,d\zeta_k>0$。有限 $H$ 时 (3) 中的纤维差等于
\[
 B(k)\operatorname{Var}_{\zeta_k/B(k)}L(s)
  +\frac{\lambda}{B(k)(B(k)+\lambda)}
           \big(\int L\,d\zeta_k\big)^2 .
\]
$L$ 严格递减，$\widehat h$ 不恒零。因此残差的极限为零当且仅当体谱纯白，或体谱为一个有限质量极点且原圆盘接触 $\lambda=0$。允许质量为零。一般单质量宽仍可能有正常数整面非线性，即使体场本身高斯；(3) 给出这一部分的大小。

## 介观层的共同磁迹

取 $H<\infty$。体场 $\Phi$ 有均方平面迹 $T$：法向 Fourier 积分给 $B$，在非零紧动量环上有限，且 $B(k)\le C\max(1,|k|^{-1})$；将厚度趋零的平滑体源作均方 Cauchy 比较即可。设有限组层 $j_i/R\to0$。必要时抽子列，其联合极限（连同任意有限组固定光滑体窗）为
\[
       \big(\Phi,\ (T+W_i)_i\big),\qquad
 E W_i(g)W_j(h)=\lambda_{ij}\int gh,\qquad W\ \text{与 }\Phi\text{ 独立}.       \tag{4}
\]
$W$ 是中心高斯族；$\lambda_{ii}=\lambda$。这容许非高斯的 $\Phi$。对每一对，(1) 在 $k_*$ 的有界值给出子列极限，减去 $B(k_*)$ 即 $\lambda_{ij}$。差核在紧环的无穷端受 $C/m$ 支配（微分指数时用 $x e^{-x}\le1$），故 $\lambda_{ij}$ 与切向动量无关。高质量部分是协方差矩阵：对每个 $m$，核 $e^{-|j_i-j_j|s/R}$ 正定；先截 $m>K$，再取双极限，得到半正定的 $(\lambda_{ij})$。剩下的有限质量部分正是所有层共享的 $B$。原层与固定体窗的协方差是普通迹配对；可先对离面紧区用位置收敛，再以有界原尖层方差及薄体带的二阶矩去掉面附近。异层在紧切向位移集合的质量由同层上盖（平移窗的 Cauchy–Schwarz），离开位移零处则由穿孔位置收敛识别连续密度。由此或用一枚 Fourier 紧环测试识别各原点系数，互协方差测度即有上述极限。

为说明完整场律，沿用[原格逐点高阶矩 (2)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)与[磁矩的原格配对递推 (5)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md)。给每个标号以二维层或三维体的计数测度和各自系数，递推与 GKS 逐点有效，乘上这些正因子仍成立。混合偶数矩测度在紧集上受二点 Wick 配对和支配。各二点块的两个边际均在其各自维数中绝对连续；层层的奇异部分仅是 $\lambda_{ij}\,dx'\delta_{x'}(dy')$。若两标号分别属于两个独立的配对块，其物理位置相等的集合为零测。因此在指定两标号相撞的集合上，配对递推将该层对的接触测度准确乘以余下的矩测度；任一三重碰撞都无质量。递归处理不交的碰撞对。全体位置分离处的密度由原格逐点定理确定，正是体场高阶矩密度限制到这些平面。通常迹 $T$ 与体场的联合矩亦有同一离对角密度：先抹平层，在分离紧集使用密度连续性，再令厚度趋零。普通迹的配对核无原子，Wick 上盖保证没有其余碰撞项。均方取迹可借共同的各阶矩界插值到任一有限阶。于是格层与体的全部混合矩正是给通常迹加一份独立高斯族的 Wick 展开。非负包络的磁矩界保证有限维矩确定性，也处理带号测试。此处体场本身给出了通常迹的概率律。

若 $\lambda>0$，可以在同一原宽上选一串渐近重合的层，彼此接触相关为零。先取 $j_i=-i\lfloor\epsilon R\rfloor$、$\epsilon>0$ 固定，异层由 (1) 得到 $e^{-|i-j|\epsilon s}d\zeta_k$ 的积分；再令 $\epsilon\downarrow0$ 得 $B(k)$。慢对角即给 $1\ll n_R\ll R$，对 $j_i=-i n_R$ 的任意固定组均有 $\lambda_{ij}=\lambda\mathbf1_{i=j}$。这与邻单元在单层方差发散时按其自身标准差得到的[介观层族](../../critical-3d-ising-uniqueness-source-flow/work/mesoscopic-plane-stack.md)使用不同的体场单位。

在这串层中取 $i=0,\ldots,N-1$。其全部格点线性自旋对正侧 $X_R$ 的投影，与完整格点中心面预测之间的极限均方差，恰是 (3) 将 $H(k)$ 换成 $B(k)+\lambda/N$ 的结果。中心面屏蔽其余负侧层，故仍在逼近同一条件均值 $M_R$。每条真实纤维的投影用 $N\times N$ 层 Gram 矩阵，紧环极限为 $B(k)\mathbf1\mathbf1^{\mathsf T}+\lambda I$，目标互谱各分量相同；常向量的特征值为 $NB+\lambda$。因 $\lambda>0$ 可直接取逆，环外由原反射谱支配如 (3)。因此对单质量体谱，任意多但先固定的等距层可以把接触造成的差额压到任意小；多质量的第一项仍保留。$N$ 层法向厚度在体单位趋零。该结论说明哪些尖层测得的是原模型的线性可恢复量；单层接触的存在本身尚不足以给固定精度体窗的正常数增益。

## 单质量时残差本身的律

设同一列的体场为质量 $m>0$ 的高斯自由场，尖层的 $\lambda$ 有限。仍取上面的乘积窗，以切向 Fourier 乘子记 $\widehat\ell(k)=\widehat h(k)L(\sqrt{|k|^2+m^2})$、$\widehat g(k)=\widehat\ell(k) B(k)/(B(k)+\lambda)$。在 $F_R$ 单位，连同体场及任意有限组平面磁化，有
\[
        r_R\ \Longrightarrow\ T(\ell-g)-W_0(g).                       \tag{5}
\]
右侧是中心高斯量，与整张极限尖层 $T+W_0$ 独立；其方差正是 (3)。因而一个由原平面全部自旋确定、与原平面线性自旋正交的量，可以在该极限中与每个固定平面磁窗独立，同时仍和对面的体窗相关。确实，在每一原宽有 $E[r_R\,\theta X_R]=E r_R^2$。

为证 (5)，[半空间条件律](halfspace-readout.md)用固定负侧薄体窗的迭代均方逼近给 $M_R\Rightarrow T(\ell)$；由 (4)，同一逼近也可连同格层一起进行。另一方面，$g$ 可在以 $B+\lambda$ 为谱密度的二阶范数中用光滑紧支面源逼近。此处 $m>0$，$\ell$ 光滑快降，紧实截断也可直接使用。对每个固定近似源 $g_a$，$E|P_{\rm lin(\Pi)}X_R-T_R(g_a)|^2$ 可由原投影范数、体面互谱及层方差展开；前两节给其极限为 $\int|\widehat g-\widehat g_a|^2(B+\lambda)\,dk/(2\pi)^2$。令 $a\to\infty$，得线性投影的联合极限 $(T+W_0)(g)$，与条件均值作差即得。该论证使用均方收敛的近似，未要求任意微观带号投影本身有一致高阶矩。若 $H=\infty$ 而体场仍为同一有限正质量自由场，(3) 给线性投影趋零于均方，故 $r_R$ 与体场联合趋于 $T(\ell)$。
