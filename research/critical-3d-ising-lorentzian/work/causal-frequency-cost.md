# 非负欧氏核给真实三阶施场频率的必要条件

考虑四枚磁源的 Matsubara 频率 $\omega_1+\omega_2+\omega_3+\omega_4=0$。用三个输入率 $\eta=(\omega_1,\omega_2,\omega_3)$ 作坐标，第四枚为读出。对真实因果实验，三个指数开启率同为正；对其复共轭实验，三者同为负。以有限非负测度 $m$ 混合这些实验。将两种符号成对后，$\widehat m(t)$ 是整数欧氏四点在三个独立时间差上的实权。若要仅凭铁磁负四点的逐实格点正号取得下界，就希望该权也非负。下面的限制直接对整数时间成立，与临界指数无关。[单份原模型的三阶因果测量](critical-causal-cubic.md)

设 $m$ 质量为一、支撑在 $|\eta|_1\le M$，$M$ 固定。只假设 $\widehat m(k/R)\ge0$ 对每个 $k\in\mathbb Z^3$ 成立；允许每个格尺度选不同的 $m$。当实验始终在同一枚磁盘读出时，对 $R\ge C_M$、$0<\delta\le1$、$T\ge1$ 有
$$
 \begin{split}
  m\{|\eta|_1\le\delta\}&\ge c_M\delta,\\
  R^{-3}\sum_{|k|_\infty\le TR}\widehat m(k/R)&\ge c_M T^2 .
 \end{split}                                                       \tag{1}
$$
因此将三个实际开启率改作连续的独立选择，也不能一面保留全时域非负的欧氏核，一面按光滑三维体积的 $\delta^3$ 费用舍去小频率。

## 同一物理读出只需投影一次

用 $s=\eta_1+\eta_2+\eta_3$ 推前 $m$ 得 $\lambda$。在正、负同号两锥，$|s|=|\eta|_1$。$\widehat\lambda(n/R)=\widehat m(n{\bf1}/R)$ 在全部整数 $n$ 非负；在 $|n|\le c_MR$ 更至少为 $1/2$，由质量一和频率支撑可见。将 $(1-|s|/\delta)_+$ 作 $2\pi R$ 周期延拓。因 $\lambda$ 支撑于固定区间，没有另一份周期像贡献。以 $\operatorname{sinc}x=\sin(x)/x$ 记其 Fourier 系数，得
$$
 \int(1-|s|/\delta)_+\,d\lambda(s)
   =\frac{\delta}{2\pi R}\sum_{n\in\mathbb Z}
       \operatorname{sinc}^2(n\delta/(2R))\,\widehat\lambda(n/R)
   \ge c_M\delta .                                                  \tag{2}
$$
只保留 $|n|\le c'_MR$ 即足够。这一证明甚至适用于整个带宽内混合率只在原格时间给非负权的情况。

对第二式，取非负、非零、光滑且紧支撑在 $(-1/4,1/4)^3$ 的 $\psi$，$\Psi=\psi*\widetilde\psi$，$\widetilde\psi(t)=\psi(-t)$。则 $\Psi$ 非负、支撑在单位立方内，$\widehat\Psi=|\widehat\psi|^2$ 在小原点邻域有严格正下界。Poisson 求和给
$$
 R^{-3}\sum_{k\in\mathbb Z^3}\Psi(k/(RT))\widehat m(k/R)
    =T^3\int \sum_{j\in\mathbb Z^3}
             \widehat\Psi(T(\eta+2\pi Rj))\,dm(\eta)
    \ge c T^3 m\{|\eta|_1\le c'/T\}.
$$
$\Psi$ 的 Fourier 号约定对这个偶函数无影响。用 (2) 并去掉有界时间权 $\Psi$ 即得 (1)。若只知道核的绝对值由两个 $C/(1+|t|)$ 阶长磁腿的乘积上盖，作为统一包络的 $(1+|t|_\infty)^{-2}$ 并不可直接对这个时间权绝对积分。把 (1) 的立方累计和对半径求分部即得下界 $c_M\log(2+T)$。实际临界磁四点可以更小，(1) 不为它给反向模型不等式。把 $m$ 取成一条固定正向直线上的平滑非负自相关频率密度可同时达到 $O(\delta)$ 和 $O(T^2)$；对时间和先沿一个非零方向求其快降一维 Fourier 权即可。

## 允许改变物理读出的情形

即使允许任意一枚磁盘作为输出并求正平均，只要各次实验都要求其余三率同号，三维中仍须有
$$
             m\{|\eta|_1\le\delta\}\ge c_M\delta^2,\qquad
             R^{-3}\sum_{|k|_\infty\le TR}\widehat m(k/R)
                                             \ge c_MT .             \tag{3}
$$
在和零的四元频率空间令 $P\omega=(\omega_1-\omega_2,\omega_3-\omega_4)$。其核由 $(1,1,-1,-1)$ 张成，单位方向和四个可能输出的闭因果锥及其负锥均分离。由紧性，在这些锥上 $|P\omega|_\infty\ge c|\eta|_1$。$P$ 对输入三坐标为整数矩阵，故推前测度在 $(n_1,n_2)/R$ 的所有 Fourier 取样仍非负。在两个坐标分别用 (2) 的三角核，保留 $|n_i|\le c_MR$，得推前在半径 $c\delta$ 的质量至少 $c'_M\delta^2$。再用同一个三维 Poisson 求和得到 (3)。闭锥允许一枚零频时可见阶数二确实出现，例如在 $\omega_4=0$ 平面取紧支撑的二维光滑自相关密度。此例有静态插入，未用它代替严格正的实际开启率。

对一般混合测度，上述二维投影仍有 $m\{|P\omega|_\infty\le\delta\}\ge c_M\delta^2$。若 $m$ 在三个频率坐标有一致有界的密度，则这个量除去 $O_M(\delta^3)$ 必来自不能用任何一枚固定输出的全迟滞开启率表示的区域，也就是四个频率中两个为正、两个为负的内部扇区（零频超平面质量为零）。因此只要希望采用有界三维频率密度和真正快降的非负欧氏时间权，就需要解释这些混合符号扇区的原实时间观测及算符顺序。
